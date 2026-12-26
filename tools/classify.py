"""Whole-file classification: what every byte of a PE image is.

Partitions [0, file size) into disjoint labelled intervals from the image's own layout
(headers, sections, import and relocation directories, alignment fill, trailing bytes),
the incremental-link table and the analyzer's function listing. What is left in a code
section is padding (runs of NOP or INT3 bytes) or undiscovered: bytes that no listed
function claims, code or data. A class says what a byte is in the file, not who wrote it
or whether a build reproduces it. The private range ledger holds that, and
tools/reconcile.py compares the two.

Bytes that exist only once the image is loaded (the zero-initialized tail of a section,
the fill between sections) have no file offset and are accounted separately.

The console and --summary output hold counts and byte totals only; --out receives the
private per-interval listing. Standard library only.

Exit codes: 0 partition written, 2 usage error or unreadable image.
"""

import argparse
import hashlib
import json
from pathlib import Path
import struct

try:
    from tools import coverage, peinfo
except ImportError:  # run as a script from any working directory
    import coverage
    import peinfo

TOOL_VERSION = "1"
SCHEMA = "openimp2-classification-1"

HEADERS_DOS, HEADERS_PE, HEADERS_PAD = "headers.dos", "headers.pe", "alignment.headers"
ALIGN_GAP, ALIGN_SECTION, OVERLAY = "alignment.gap", "alignment.section", "overlay"
CODE_ILT, CODE_FUNCTION, CODE_UNDISCOVERED, CODE_UNCLASSIFIED = (
    "code.ilt", "code.function", "code.undiscovered", "code.unclassified")
PAD_NOP, PAD_INT3 = "code.pad-nop", "code.pad-int3"
DATA_RDATA, DATA_DATA, DATA_IMPORTS, DATA_OTHER = "data.rdata", "data.data", "data.imports", "data.other"
RESOURCE, RELOC, UNKNOWN = "resource", "reloc", "unknown"

CLASSES = (HEADERS_DOS, HEADERS_PE, HEADERS_PAD, ALIGN_GAP, ALIGN_SECTION, OVERLAY, CODE_ILT, CODE_FUNCTION,
           CODE_UNDISCOVERED, CODE_UNCLASSIFIED, PAD_NOP, PAD_INT3, DATA_RDATA, DATA_DATA, DATA_IMPORTS,
           DATA_OTHER, RESOURCE, RELOC, UNKNOWN)
CODE_CLASSES = (CODE_ILT, CODE_FUNCTION, CODE_UNDISCOVERED, CODE_UNCLASSIFIED, PAD_NOP, PAD_INT3)
IMPORT_DIRECTORIES = (1, 11, 12, 13)  # import table, bound imports, IAT, delay-load imports
NOP, INT3 = 0x90, 0xCC
DEFAULT_FILLER_MIN = 16  # the shortest INT3 filler the linker leaves between two function slots


class ClassificationError(ValueError):
    """The image cannot be partitioned."""


def merge(spans):
    """Return the sorted union of (start, end) spans."""
    result = []
    for start, end in sorted(spans):
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], end))
        else:
            result.append((start, end))
    return result


def subtract(spans, remove):
    """Return the parts of sorted disjoint spans that remove (sorted, disjoint) does not cover."""
    result, index = [], 0
    for start, end in spans:
        cursor = start
        while index < len(remove) and remove[index][1] <= cursor:
            index += 1
        scan = index
        while scan < len(remove) and remove[scan][0] < end:
            if remove[scan][0] > cursor:
                result.append((cursor, remove[scan][0]))
            cursor = max(cursor, remove[scan][1])
            if cursor >= end:
                break
            scan += 1
        if cursor < end:
            result.append((cursor, end))
    return result


def intersect(spans, other):
    """Return the parts covered by both of two sorted disjoint span lists."""
    result, i, j = [], 0, 0
    while i < len(spans) and j < len(other):
        low, high = max(spans[i][0], other[j][0]), min(spans[i][1], other[j][1])
        if low < high:
            result.append((low, high))
        if spans[i][1] <= other[j][1]:
            i += 1
        else:
            j += 1
    return result


def header_table_end(data, e_lfanew):
    """File offset just past the section table: where the PE headers end and their fill begins."""
    if e_lfanew + 24 > len(data) or data[e_lfanew:e_lfanew + 4] != b"PE\0\0":
        raise peinfo.PEError("Missing PE signature.")
    count = struct.unpack_from("<H", data, e_lfanew + 6)[0]
    optional_size = struct.unpack_from("<H", data, e_lfanew + 20)[0]
    return e_lfanew + 24 + optional_size + 40 * count


def _holds(section, entries, index):
    """Return whether data directory index starts inside the section."""
    return (len(entries) > index and entries[index][0] and entries[index][1]
            and section["rva"] <= entries[index][0] < section["rva"] + max(section["virtual_size"], section["raw_size"]))


def section_class(section, entries):
    """Return the class of a section's mapped bytes from its name, flags and directories."""
    if "executable" in section["flags"]:
        return CODE_UNCLASSIFIED
    name = section["name"].lower()
    if name == ".idata" or _holds(section, entries, 1):
        return DATA_IMPORTS
    if name == ".reloc" or _holds(section, entries, 5):
        return RELOC
    if name == ".rsrc" or _holds(section, entries, 2):
        return RESOURCE
    if "writable" in section["flags"]:
        return DATA_DATA
    if "initialized-data" in section["flags"]:
        return DATA_RDATA
    return DATA_OTHER


def layout(data, e_lfanew, fields, sections, entries):
    """Return [(start, end, class, section or None)]: the whole file from the PE layout alone.

    The headers end where the section table ends; the rest of SizeOfHeaders is fill. Each
    section's raw range is split into the bytes the loader maps and the file-alignment fill
    beyond its virtual size. Bytes before, between and after the raw ranges are gaps and
    the overlay. A code section is left in one piece (code.unclassified) for code_intervals.
    """
    size, table_end = len(data), header_table_end(data, e_lfanew)
    headers_end = fields["size_of_headers"]
    if table_end > headers_end:
        raise peinfo.PEError("The section table ends at %d, beyond SizeOfHeaders %d." % (table_end, headers_end))
    if headers_end > size:
        raise peinfo.PEError("The headers exceed the file.")
    out = [(0, e_lfanew, HEADERS_DOS, None), (e_lfanew, table_end, HEADERS_PE, None)]
    if headers_end > table_end:
        out.append((table_end, headers_end, HEADERS_PAD, None))
    cursor = headers_end
    for section in sections:
        start, raw = section["raw_offset"], section["raw_size"]
        if not raw:
            continue
        if start < cursor or start + raw > size:
            raise peinfo.PEError("Section %s overlaps earlier data or exceeds the file." % section["name"])
        if start > cursor:
            out.append((cursor, start, ALIGN_GAP, None))
        mapped = min(raw, section["virtual_size"]) if section["virtual_size"] else raw
        out.append((start, start + mapped, section_class(section, entries), section))
        if raw > mapped:
            out.append((start + mapped, start + raw, ALIGN_SECTION, section))
        cursor = start + raw
    if cursor < size:
        out.append((cursor, size, OVERLAY, None))
    return out


def apply_import_directories(base, sections, size_of_headers, entries, size):
    """Return base with the bytes of the import directories (table, bound, IAT, delay) marked as imports."""
    ranges = []
    for index in IMPORT_DIRECTORIES:
        if len(entries) > index and entries[index][0] and entries[index][1]:
            start = peinfo.rva_to_offset(sections, size_of_headers, entries[index][0])
            if start is not None:
                ranges.append((start, min(start + entries[index][1], size)))
    ranges = merge(ranges)
    out = []
    for start, end, cls, section in base:
        out.extend((low, high, cls, section) for low, high in subtract([(start, end)], ranges))
        out.extend((low, high, DATA_IMPORTS, section) for low, high in intersect([(start, end)], ranges))
    return sorted(out, key=lambda item: item[0])


def region_intervals(data, start, end, filler_min):
    """Classify one stretch of a code section that neither a function body nor the jump table claims.

    A run of NOP bytes directly after a body is that function's slot padding, and so is
    the NOP run that ends a stretch of undiscovered bytes. A run of INT3 bytes is filler
    when it has filler_min bytes or more, or when it reaches the end of the stretch; a
    shorter run inside a stretch stays undiscovered. Everything else is undiscovered:
    code or data that no listed function claims. Zero bytes are never padding here.
    """
    out = []
    cursor = start
    while cursor < end and data[cursor] == NOP:
        cursor += 1
    if cursor > start:
        out.append((start, cursor, PAD_NOP, {}))
    fillers, position = [], cursor
    while position < end:
        if data[position] == INT3:
            stop = position
            while stop < end and data[stop] == INT3:
                stop += 1
            if stop - position >= filler_min or stop == end:
                fillers.append((position, stop))
            position = stop
        else:
            position += 1
    low = cursor
    for filler in fillers + [(end, end)]:
        piece_end = filler[0]
        pad = piece_end
        while pad > low and data[pad - 1] == NOP:
            pad -= 1
        if low < pad:
            out.append((low, pad, CODE_UNDISCOVERED, {}))
        if pad < piece_end:
            out.append((pad, piece_end, PAD_NOP, {}))
        low = filler[1]
    out.extend((low, high, PAD_INT3, {}) for low, high in fillers)
    return sorted(out, key=lambda item: item[0])


def function_intervals(bodies):
    """Return (intervals, overlaps): every body byte owned by exactly one function.

    Where bodies overlap, the byte belongs to the body that starts last: the analyzer's
    body of one function often runs into the next function's entry, never the other way
    round. bodies: [(start, end, entry, outcome)].
    """
    bodies = sorted(bodies)
    boundaries = sorted({span for start, end, _, _ in bodies for span in (start, end)})
    intervals, overlaps, active, index = [], [], [], 0
    for low, high in zip(boundaries, boundaries[1:]):
        while index < len(bodies) and bodies[index][0] <= low:
            active.append(bodies[index])
            index += 1
        active = [body for body in active if body[1] > low]
        if not active:
            continue
        owner = max(active, key=lambda body: (body[0], body[3] == "ok", body[1] - body[0]))
        if intervals and intervals[-1][1] == low and intervals[-1][2:] == owner[2:]:
            intervals[-1] = (intervals[-1][0], high) + owner[2:]
        else:
            intervals.append((low, high) + owner[2:])
        if len(active) > 1:
            entries = tuple(sorted(body[2] for body in active))
            if overlaps and overlaps[-1][1] == low and overlaps[-1][2] == entries:
                overlaps[-1] = (overlaps[-1][0], high, entries)
            else:
                overlaps.append((low, high, entries))
    return intervals, overlaps


def code_intervals(data, start, end, ilt, bodies, filler_min, listed):
    """Return the intervals of one code section's mapped bytes [start, end).

    ilt: (start, end) of the jump table or None. bodies: [(start, end, entry, outcome)]
    of the listed functions inside the section. Without a listing (listed False) every
    byte outside the table is code.unclassified.
    """
    owned, overlaps = function_intervals(bodies)
    barriers = ([ilt] if ilt else []) + merge([(body[0], body[1]) for body in bodies])
    out = [(ilt[0], ilt[1], CODE_ILT, {})] if ilt else []
    cursor = start
    for low, high in barriers + [(end, end)]:
        if low > cursor:
            if listed:
                out.extend(region_intervals(data, cursor, low, filler_min))
            else:
                out.append((cursor, low, CODE_UNCLASSIFIED, {}))
        cursor = high
    out.extend((low, high, CODE_FUNCTION, {"entry": "%08x" % entry, "outcome": outcome})
               for low, high, entry, outcome in owned)
    return sorted(out, key=lambda item: item[0]), overlaps


def jump_table(data, sections, size_of_headers, image_base):
    """Return (start, end, stubs) of the incremental-link table at the start of the code, or None."""
    targets, table_end = coverage.ilt_targets(data, sections, image_base)
    if not targets:
        return None
    start = peinfo.rva_to_offset(sections, size_of_headers, table_end - image_base - 5 * len(targets))
    end = peinfo.rva_to_offset(sections, size_of_headers, table_end - image_base)
    return start, end, len(targets)


def import_thunks(intervals, data, image_base, entries):
    """Return {class: count} of the import thunks in the code: jmp [IAT slot] (FF 25, six bytes).

    The IAT directory (12) names the slots the loader fills with imported addresses. A
    thunk that jumps through one of them is the linker's stand-in for an imported
    function; it counts as code and is not told apart from other code by the classes.
    """
    if len(entries) <= 12 or not entries[12][0] or not entries[12][1]:
        return {}
    low, high = image_base + entries[12][0], image_base + entries[12][0] + entries[12][1]
    found = {}
    for start, end, cls, info in intervals:
        if cls not in (CODE_ILT, CODE_FUNCTION, CODE_UNDISCOVERED, CODE_UNCLASSIFIED):
            continue
        position = data.find(b"\xff\x25", start, end - 4)   # the whole six-byte instruction must lie inside
        while position >= 0:
            if low <= struct.unpack_from("<I", data, position + 2)[0] < high:
                found[cls] = found.get(cls, 0) + 1
            position = data.find(b"\xff\x25", position + 1, end - 4)
    return found


def partition(data, layout_pe, functions=None, filler_min=DEFAULT_FILLER_MIN):
    """Return {"intervals": [(start, end, class, info)], "stats": {...}} covering the file exactly.

    layout_pe is what peinfo.read_headers returns; functions is the analyzer's listing
    [(entry, size, outcome)] or None when no listing is available.
    """
    e_lfanew, fields, sections, entries = layout_pe
    size, base, headers = len(data), fields["image_base"], fields["size_of_headers"]
    code = [section for section in sections if "executable" in section["flags"]]
    table = jump_table(data, sections, headers, base) if code else None
    placed = {id(section): [] for section in code}
    stats = {"function_listing": functions is not None, "unassigned_bytes": 0, "overlaps": [],
             "functions": {"listed": 0, "in_code_sections": 0, "inside_jump_table": 0,
                           "outside_code_sections": 0, "clipped_bytes": 0, "overlap_pairs": 0, "overlapped_bytes": 0},
             "jump_table": {"stubs": table[2] if table else 0, "bytes": table[1] - table[0] if table else 0}}
    for entry, length, outcome in functions or ():
        stats["functions"]["listed"] += 1
        start = peinfo.rva_to_offset(sections, headers, entry - base)
        owner = next((section for section in code if start is not None
                      and section["raw_offset"] <= start < section["raw_offset"] + min(
                          section["raw_size"], section["virtual_size"] or section["raw_size"])), None)
        if owner is None:
            stats["functions"]["outside_code_sections"] += 1
            continue
        stats["functions"]["in_code_sections"] += 1
        stop = start + length
        if table and owner is code[0] and start < table[1] and stop > table[0]:
            if start >= table[0]:
                stats["functions"]["inside_jump_table"] += 1
                continue
            stop = table[0]  # a body that runs from before the table into it ends at the table
        limit = owner["raw_offset"] + min(owner["raw_size"], owner["virtual_size"] or owner["raw_size"])
        stats["functions"]["clipped_bytes"] += max(stop - limit, 0)
        stop = min(stop, limit)
        if stop > start:
            placed[id(owner)].append((start, stop, entry, outcome))
    intervals = []
    base_intervals = apply_import_directories(layout(data, e_lfanew, fields, sections, entries),
                                              sections, headers, entries, size)
    for start, end, cls, section in base_intervals:
        if cls != CODE_UNCLASSIFIED:
            intervals.append((start, end, cls, {}))
            continue
        ilt = (table[0], table[1]) if table and section is code[0] else None
        pieces, overlaps = code_intervals(data, start, end, ilt, placed[id(section)], filler_min, functions is not None)
        intervals.extend((low, high, cls, {"stubs": table[2]} if cls == CODE_ILT else info) for low, high, cls, info in pieces)
        stats["overlaps"].extend([low, high, list(entries)] for low, high, entries in overlaps)
    stats["functions"]["overlap_pairs"] = len(stats["overlaps"])
    stats["functions"]["overlapped_bytes"] = sum(high - low for low, high, _ in stats["overlaps"])
    intervals = assemble(intervals, size, stats)
    stats["import_thunks"] = import_thunks(intervals, data, base, entries)
    return {"intervals": intervals, "stats": stats}


def assemble(intervals, size, stats):
    """Sort, merge equal neighbours and check the cover; a hole is marked unknown, never dropped."""
    merged, cursor = [], 0
    for start, end, cls, info in sorted(intervals, key=lambda item: (item[0], item[1])):
        if start < cursor:
            raise ClassificationError("Intervals overlap at file offset %d." % start)
        if start > cursor:
            merged.append((cursor, start, UNKNOWN, {}))
            stats["unassigned_bytes"] += start - cursor
        if merged and merged[-1][1] == start and merged[-1][2:] == (cls, info):
            merged[-1] = (merged[-1][0], end, cls, info)
        else:
            merged.append((start, end, cls, info))
        cursor = end
    if cursor < size:
        merged.append((cursor, size, UNKNOWN, {}))
        stats["unassigned_bytes"] += size - cursor
    return merged


def memory_regions(fields, sections):
    """Return how the image occupies memory once loaded: the headers and one row per section.

    disk_bytes lie in the file; zero_initialized_bytes are the section's tail beyond its
    raw data, zero-filled by the loader; fill_bytes pad the section to the section
    alignment and fill_before_bytes fill a gap before it. None of the last three kinds
    has a file offset.
    """
    align = fields["section_alignment"] or 1
    headers = fields["size_of_headers"]
    rows = [{"name": "headers", "rva": [0, headers], "disk_bytes": headers, "zero_initialized_bytes": 0,
             "fill_before_bytes": 0, "fill_bytes": -headers % align}]
    cursor = headers + rows[0]["fill_bytes"]
    for section in sections:
        span = max(section["virtual_size"], section["raw_size"])
        rows.append({"name": section["name"], "rva": [section["rva"], section["rva"] + span],
                     "disk_bytes": section["raw_size"],
                     "zero_initialized_bytes": max(section["virtual_size"] - section["raw_size"], 0),
                     "fill_before_bytes": max(section["rva"] - cursor, 0), "fill_bytes": -span % align})
        cursor = section["rva"] + span + rows[-1]["fill_bytes"]
    return rows


def summarize(intervals, data, fields, sections, stats, parameters):
    """Return the public aggregate: bytes and intervals per class, the code section, memory-only bytes."""
    by_class, count, zero, longest = {}, {}, {}, {}
    for start, end, cls, info in intervals:
        by_class[cls] = by_class.get(cls, 0) + end - start
        count[cls] = count.get(cls, 0) + 1
        zero[cls] = zero.get(cls, 0) + data.count(0, start, end)
        longest[cls] = max(longest.get(cls, 0), end - start)
    memory = memory_regions(fields, sections)
    accounted = sum(row[key] for row in memory for key in ("disk_bytes", "zero_initialized_bytes", "fill_before_bytes", "fill_bytes"))
    return {
        "schema": SCHEMA, "tool": "classify.py", "tool_version": TOOL_VERSION,
        "file_bytes": len(data), "parameters": parameters,
        "function_listing": "supplied" if stats["function_listing"] else "missing",
        "bytes_by_class": by_class, "intervals_by_class": count, "zero_bytes_by_class": zero,
        "longest_interval_by_class": longest,
        "code_section": {
            "sections": sum(1 for section in sections if "executable" in section["flags"]),
            "jump_table_bytes": by_class.get(CODE_ILT, 0), "function_bytes": by_class.get(CODE_FUNCTION, 0),
            "padding_bytes": by_class.get(PAD_NOP, 0) + by_class.get(PAD_INT3, 0),
            "undiscovered_bytes": by_class.get(CODE_UNDISCOVERED, 0),
            "undiscovered_intervals": count.get(CODE_UNDISCOVERED, 0),
            "longest_undiscovered_interval": longest.get(CODE_UNDISCOVERED, 0),
            "unclassified_bytes": by_class.get(CODE_UNCLASSIFIED, 0)},
        "functions": {key: value for key, value in stats["functions"].items() if key != "listed"} | {
            "listed": stats["functions"]["listed"], "jump_table_stubs": stats["jump_table"]["stubs"]},
        "memory_only": {
            "zero_initialized_bytes": sum(row["zero_initialized_bytes"] for row in memory),
            "fill_bytes": sum(row["fill_bytes"] + row["fill_before_bytes"] for row in memory),
            "by_section": [{"name": row["name"], "zero_initialized_bytes": row["zero_initialized_bytes"],
                            "fill_bytes": row["fill_bytes"] + row["fill_before_bytes"]} for row in memory],
            "size_of_image": fields["size_of_image"], "accounted_image_bytes": accounted,
            "matches_size_of_image": accounted == fields["size_of_image"]},
        "import_thunks": {"count": sum(stats["import_thunks"].values()), "bytes": 6 * sum(stats["import_thunks"].values()),
                          "by_class": dict(sorted(stats["import_thunks"].items()))},
        "on_disk_only_bytes": sum(by_class.get(cls, 0) for cls in (HEADERS_PAD, ALIGN_GAP, ALIGN_SECTION, OVERLAY)),
        "checks": {"covers_file": sum(by_class.values()) == len(data), "unassigned_bytes": stats["unassigned_bytes"],
                   "overlapping_body_bytes": stats["functions"]["overlapped_bytes"]},
    }


def offset_to_va(sections, size_of_headers, image_base, offset):
    """Return the virtual address a file offset is loaded at, or None when the loader does not map it."""
    if offset < size_of_headers:
        return image_base + offset
    for section in sections:
        if section["raw_offset"] <= offset < section["raw_offset"] + min(section["raw_size"], section["virtual_size"] or section["raw_size"]):
            return image_base + section["rva"] + offset - section["raw_offset"]
    return None


def digest_file(handle):
    """Return the SHA-256 of an open binary file; the position is left at its end."""
    sha = hashlib.sha256()
    for chunk in iter(lambda: handle.read(1 << 20), b""):
        sha.update(chunk)
    return sha.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--exe", type=Path, required=True, help="the executable to classify (read only)")
    parser.add_argument("--functions", type=Path, help="functions.csv of the analyzer's baseline listing")
    parser.add_argument("--filler-min", type=int, default=DEFAULT_FILLER_MIN,
                        help="shortest INT3 run inside a stretch of code that counts as filler (default 16)")
    parser.add_argument("--expect-sha256", help="stop unless the image has this digest")
    parser.add_argument("--out", type=Path, help="private per-interval listing")
    parser.add_argument("--summary", type=Path, help="public aggregate (counts and byte totals)")
    args = parser.parse_args()
    with open(args.exe, "rb") as handle:
        sha256 = digest_file(handle)
        if args.expect_sha256 and sha256 != args.expect_sha256:
            parser.error("The image has SHA-256 %s, not the expected %s." % (sha256, args.expect_sha256))
        handle.seek(0)
        try:
            layout_pe = peinfo.read_headers(handle)
            handle.seek(0)
            data = handle.read()
            functions = coverage.load_functions(args.functions) if args.functions else None
            result = partition(data, layout_pe, functions, args.filler_min)
        except (peinfo.PEError, ClassificationError, OSError) as exc:
            parser.error(str(exc))
    target = {"sha256": sha256, "size": len(data)}
    parameters = {"filler_min": args.filler_min}
    summary = summarize(result["intervals"], data, layout_pe[1], layout_pe[2], result["stats"], parameters)
    public = {"target": target, **summary}
    if args.out:
        base, headers, sections = layout_pe[1]["image_base"], layout_pe[1]["size_of_headers"], layout_pe[2]
        listing = [[start, end, cls, offset_to_va(sections, headers, base, start), info]
                   for start, end, cls, info in result["intervals"]]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"schema": SCHEMA, "tool": "classify.py", "tool_version": TOOL_VERSION,
                                        "target": target, "parameters": parameters, "summary": summary,
                                        "intervals": listing}) + "\n", encoding="utf-8")
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(public, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(public, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
