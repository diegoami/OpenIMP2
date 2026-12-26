"""Locate the members of static libraries inside an executable.

Every function of every object in the given libraries is searched for in the code of the
image, with the positions its own relocations mark as link-dependent left open. A unit
(a function, or a code section without function symbols) is located when exactly one
place in the code holds its other bytes; it is ambiguous when several places do; it is
shared when several differently named library functions have the same bytes and one place
holds them; unmatched when no place does; and too short to attribute when it has fewer
comparable bytes than the minimum. Two rules keep false attributions out, because the
comparable bytes of a short function can occur inside the code of a longer one: a located
unit may not overlap a longer located unit (otherwise it is nested), and, when the
classification of the image is given, it must start where a function body or an
undiscovered stretch starts (otherwise it is inside). A located unit is evidence that
this code came from that library. It says nothing about the link-dependent bytes, so it
is never exact credit.

Libraries can carry labels (LABEL=PATH), so that two versions of one library can be
compared: for every function whose bytes differ between the versions, the image shows
which version was linked, unless the function is too short or ambiguous to tell.

The console and --summary output hold counts and byte totals; --out receives the private
listing with member names, symbol names and offsets. Standard library only. Reads files,
never executes anything.

Exit codes: 0 report written, 2 usage error or unreadable input.
"""

import argparse
import hashlib
import json
from pathlib import Path

try:
    from tools import coff, peinfo
except ImportError:  # run as a script from any working directory
    import coff
    import peinfo

TOOL_VERSION = "1"
SCHEMA = "openimp2-library-match-1"
CODE_FLAG, FUNCTION_TYPE, DEFINED = 0x00000020, 0x20, (2, 3)  # section flag; symbol type; external or static storage
MIN_COMPARABLE, MIN_ANCHOR = 8, 6
STATUSES = ("unique", "shared", "ambiguous", "unmatched", "too_short", "nested", "inside")
LOCATED = ("unique", "shared")


def code_units(obj):
    """Return the code an object contributes: [{name, aliases, function, size, bytes, masks}].

    One unit per function symbol (from its value to the next symbol in the section), or
    the whole section when it has none. Masks are (offset, size) of the bytes a relocation
    fills in; a relocation of unknown kind masks four bytes, so nothing link-dependent is
    ever required to be equal.
    """
    units = []
    for index, section in enumerate(obj.sections):
        if not section["flags"] & CODE_FLAG or not section["size"] or not section["raw"]:
            continue
        raw = obj.data[section["raw"]:section["raw"] + section["size"]]
        relocations = [(address, coff.RELOCATION_SIZES.get(kind, 4)) for address, _, kind in section["relocation_list"]]
        bounds = []
        for value, name in sorted((symbol["value"], symbol["name"]) for symbol in obj.symbols
                                  if symbol["section"] == index + 1 and symbol["type"] == FUNCTION_TYPE
                                  and symbol["storage"] in DEFINED and symbol["value"] < section["size"]):
            if bounds and bounds[-1][0] == value:
                bounds[-1][2] += 1
            else:
                bounds.append([value, name, 1])
        named = bool(bounds)
        bounds = bounds or [[0, section["name"], 1]]
        for position, (start, name, names) in enumerate(bounds):
            end = bounds[position + 1][0] if position + 1 < len(bounds) else section["size"]
            if end <= start:
                continue
            units.append({"name": name, "aliases": names - 1, "function": named, "size": end - start, "bytes": raw[start:end],
                          "masks": sorted((address - start, min(size, end - address)) for address, size in relocations
                                          if start <= address < end)})
    return units


def open_mask(size, masks):
    """Return a bytearray with 1 at every link-dependent position of a unit."""
    mask = bytearray(size)
    for offset, length in masks:
        mask[max(offset, 0):min(offset + length, size)] = b"\1" * (min(offset + length, size) - max(offset, 0))
    return mask


def longest_open_run(mask):
    """Return (start, length) of the longest run of comparable bytes."""
    best, start, run = (0, 0), 0, 0
    for position, value in enumerate(mask):
        if value:
            run = 0
        else:
            if not run:
                start = position
            run += 1
            if run > best[1]:
                best = (start, run)
    return best


def locate(data, masks, code, min_comparable=MIN_COMPARABLE, min_anchor=MIN_ANCHOR):
    """Return (status, [offset in code]) of the places where the comparable bytes of a unit fit."""
    mask = open_mask(len(data), masks)
    if len(data) - sum(mask) < min_comparable:
        return "too_short", []
    anchor_start, anchor_length = longest_open_run(mask)
    if anchor_length < min_anchor:
        return "too_short", []
    anchor = data[anchor_start:anchor_start + anchor_length]
    hits, position = [], code.find(anchor)
    while position >= 0:
        start = position - anchor_start
        if 0 <= start and start + len(data) <= len(code) and all(
                mask[i] or code[start + i] == data[i] for i in range(len(data))):
            hits.append(start)
        position = code.find(anchor, position + 1)
    return ("unique" if len(hits) == 1 else "ambiguous" if hits else "unmatched"), hits


def match(libraries, code, min_comparable=MIN_COMPARABLE, min_anchor=MIN_ANCHOR, starts=()):
    """Return the private report: every unit of every library with its status and places.

    libraries: [(key, bytes of the library)]. Units with equal bytes and masks form one
    pattern and are located once for all of them. starts: offsets in code where a function
    or an undiscovered stretch begins; when given, a unit found elsewhere is not located.
    """
    units, objects = [], {}
    for key, data in libraries:
        members = coff.read_library(data)
        objects[key] = {"members": len(members), "objects": 0, "units": 0}
        for member, body in members:
            try:
                obj = coff.ObjectFile.from_bytes(body)
            except coff.CoffError:
                continue
            objects[key]["objects"] += 1
            for unit in code_units(obj):
                units.append({"library": key, "member": member, **unit})
                objects[key]["units"] += 1
    patterns = {}
    for unit in units:
        patterns.setdefault((unit["bytes"], tuple(unit["masks"])), []).append(unit)
    located, starts = [], set(starts)
    for index, ((data, masks), group) in enumerate(patterns.items()):
        status, hits = locate(data, masks, code, min_comparable, min_anchor)
        if status == "unique" and starts and hits[0] not in starts:
            status = "inside"
        elif status == "unique" and len({unit["name"] for unit in group}) > 1:
            status = "shared"
        for unit in group:
            unit.update(status=status, hits=hits, pattern=index)
            del unit["bytes"]
        if status in LOCATED:
            located.append([hits[0], hits[0] + len(data), index])
    # the longest functions first: a shorter one that overlaps them is a false attribution
    kept = []
    for start, end, index in sorted(located, key=lambda item: (item[0] - item[1], item[0])):
        if any(low < end and start < high and (low, high) != (start, end) for low, high, _ in kept):
            for unit in units:
                if unit["pattern"] == index:
                    unit["status"] = "nested"
        else:
            kept.append((start, end, index))
    return {"units": units, "objects": objects, "patterns": len(patterns)}


def versions(report):
    """Compare libraries that hold the same member and function: which version the image holds.

    identical: every version has the same bytes. Otherwise: decisive when exactly one
    version is located (the others are unmatched), both when more than one is, and
    undecidable when a version is too short or ambiguous.
    """
    groups = {}
    for unit in report["units"]:
        groups.setdefault((unit["member"], unit["name"]), {})[unit["library"]] = unit
    result = {"compared": 0, "identical": 0, "different": 0, "decisive": {}, "both": 0, "undecidable": 0}
    for variants in groups.values():
        if len(variants) < 2:
            continue
        result["compared"] += 1
        if len({unit["pattern"] for unit in variants.values()}) == 1:
            result["identical"] += 1
            continue
        result["different"] += 1
        located = {key for key, unit in variants.items() if unit["status"] in LOCATED}
        undecided = any(unit["status"] in ("too_short", "ambiguous") for unit in variants.values())
        if undecided:
            result["undecidable"] += 1
        elif len(located) == 1:
            key = next(iter(located))
            result["decisive"][key] = result["decisive"].get(key, 0) + 1
        elif len(located) > 1:
            result["both"] += 1
    return result


def by_class(spans, classification):
    """Return {class: bytes} of the file spans, from the private classification listing."""
    intervals = sorted((row[0], row[1], row[2]) for row in classification["intervals"])
    covered = {}
    for start, end in spans:
        for low, high, cls in intervals:
            if low >= end:
                break
            if high > start and low < end:
                covered[cls] = covered.get(cls, 0) + min(high, end) - max(low, start)
    return covered


def located_spans(report):
    """Return the sorted union of the file spans of the located units, each counted once."""
    spans = sorted((unit["hits"][0], unit["hits"][0] + unit["size"]) for unit in report["units"] if unit["status"] in LOCATED)
    union = []
    for low, high in spans:
        if union and low <= union[-1][1]:
            union[-1] = (union[-1][0], max(union[-1][1], high))
        else:
            union.append((low, high))
    return union


def summarize(target, report, classification=None):
    """Return the public aggregate: counts and byte totals per library."""
    libraries = {}
    for key, counts in report["objects"].items():
        rows = [unit for unit in report["units"] if unit["library"] == key]
        libraries[key] = {**counts, **{status: sum(1 for unit in rows if unit["status"] == status) for status in STATUSES},
                          "located_bytes": sum(unit["size"] for unit in rows if unit["status"] in LOCATED)}
    public = {
        "schema": SCHEMA, "tool": "libmatch.py", "tool_version": TOOL_VERSION, "target": dict(target),
        "parameters": {"min_comparable": MIN_COMPARABLE, "min_anchor": MIN_ANCHOR},
        "libraries": libraries,
        "total": {"units": len(report["units"]), "patterns": report["patterns"],
                  **{status: sum(1 for unit in report["units"] if unit["status"] == status) for status in STATUSES},
                  "image_bytes_located": sum(high - low for low, high in located_spans(report))},
    }
    if len(report["objects"]) > 1:
        public["versions"] = versions(report)
    if classification:
        public["located_bytes_by_class"] = by_class(located_spans(report), classification)
    return public


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--exe", type=Path, required=True, help="the executable to search (read only)")
    parser.add_argument("--library", action="append", required=True, metavar="[LABEL=]PATH", help="static library (repeatable)")
    parser.add_argument("--classification", type=Path, help="private listing of classify.py, to place located code by class")
    parser.add_argument("--expect-sha256", help="stop unless the image has this digest")
    parser.add_argument("--out", type=Path, help="private listing")
    parser.add_argument("--summary", type=Path, help="public aggregate (counts and byte totals)")
    args = parser.parse_args()
    try:
        with open(args.exe, "rb") as handle:
            sha256 = hashlib.sha256()
            for chunk in iter(lambda: handle.read(1 << 20), b""):
                sha256.update(chunk)
            digest = sha256.hexdigest()
            if args.expect_sha256 and digest != args.expect_sha256:
                parser.error("The image has SHA-256 %s, not the expected %s." % (digest, args.expect_sha256))
            handle.seek(0)
            _, fields, sections, _ = peinfo.read_headers(handle)
            handle.seek(0)
            image = handle.read()
        libraries = []
        for item in args.library:
            label, _, path = item.rpartition("=")
            path = Path(path)
            libraries.append(("%s:%s" % (label.upper(), path.name.upper()) if label else path.name.upper(), path.read_bytes()))
        classification = json.loads(args.classification.read_text(encoding="utf-8")) if args.classification else None
        if classification and classification["target"] != {"sha256": digest, "size": len(image)}:
            parser.error("The classification describes another executable.")
    except (OSError, coff.CoffError, peinfo.PEError, KeyError, ValueError) as exc:
        parser.error(str(exc))
    code = next((section for section in sections if "executable" in section["flags"]), None)
    base = code["raw_offset"] if code else 0
    blob = image[base:base + min(code["virtual_size"] or code["raw_size"], code["raw_size"])] if code else b""
    starts = [row[0] - base for row in (classification or {}).get("intervals", [])
              if row[2] in ("code.function", "code.undiscovered") and base <= row[0] < base + len(blob)]
    report = match(libraries, blob, starts=starts)
    for unit in report["units"]:
        unit["addresses"] = ["%08x" % (fields["image_base"] + code["rva"] + hit) for hit in unit["hits"]] if code else []
        unit["hits"] = [base + hit for hit in unit["hits"]]
    public = summarize({"sha256": digest, "size": len(image)}, report, classification)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"schema": SCHEMA, "tool": "libmatch.py", "tool_version": TOOL_VERSION,
                                        "target": {"sha256": digest, "size": len(image)}, **report,
                                        "summary": public}, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(public, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(public, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
