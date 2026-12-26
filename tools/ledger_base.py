"""Base ledger of one target: the ranges that need no private evidence.

Builds the mechanical part of the range ledger from the executable and the analyzer's
function listing, through the whole-file classification (tools/classify.py): the jump
table, one range per listed function body, the headers, every section with the kind it
has (import, reloc, resource, data) and the alignment fill and trailing bytes. None of
it is exact. The jump table's stubs hold addresses the linker fills in and were never
compared with a build, so the table is approximate with linker origin; everything else
is unresolved. Verified ranges come on top from the comparison tools and stay private.
Padding and undiscovered bytes are left out on purpose: they are gaps, and
tools/reconcile.py names them by class.

Library functions located in the image by their bytes (tools/libmatch.py) can be passed
in: each becomes a range with library origin and status approximate (equal to the
library's own bytes outside the relocation sites, which is not exact credit), and is cut
out of the function-body range it lies in, so that every byte keeps one base owner.

The ledger's regions are the layout regions of the file, so uncovered bytes are
reported per section. The console prints counts only. Standard library only.

Exit codes: 0 ledger written, 2 usage error or unreadable image.
"""

import argparse
import json
from pathlib import Path

try:
    from tools import classify, coverage, ledger, peinfo
except ImportError:  # run as a script from any working directory
    import classify
    import coverage
    import ledger
    import peinfo

TOOL_VERSION = "1"
HEADER = ("header", "linker", "unresolved")
BASE = {  # class of a byte → (ledger kind, origin, status)
    classify.HEADERS_DOS: HEADER, classify.HEADERS_PE: HEADER,
    classify.HEADERS_PAD: ("alignment", "linker", "unresolved"),
    classify.ALIGN_GAP: ("alignment", "linker", "unresolved"),
    classify.ALIGN_SECTION: ("alignment", "linker", "unresolved"),
    classify.OVERLAY: ("overlay", "unknown", "unresolved"),
    classify.DATA_RDATA: ("data", "unknown", "unresolved"),
    classify.DATA_DATA: ("data", "unknown", "unresolved"),
    classify.DATA_OTHER: ("data", "unknown", "unresolved"),
    classify.DATA_IMPORTS: ("import", "linker", "unresolved"),
    classify.RESOURCE: ("resource", "resource", "unresolved"),
    classify.RELOC: ("reloc", "linker", "unresolved"),
    classify.CODE_ILT: ("stub", "linker", "approximate"),
    classify.CODE_FUNCTION: ("code", "unknown", "unresolved"),
}


def regions(data, layout_pe):
    """Return [(start, end, name)]: the headers, each section's raw range, gaps and the overlay."""
    e_lfanew, fields, sections, entries = layout_pe
    out, pending = [], None
    for start, end, cls, section in classify.layout(data, e_lfanew, fields, sections, entries):
        name = ("headers" if cls in (classify.HEADERS_DOS, classify.HEADERS_PE, classify.HEADERS_PAD)
                else section["name"] if section else "gap" if cls == classify.ALIGN_GAP else "overlay")
        if pending and pending[2] == name and pending[1] == start:
            pending = (pending[0], end, name)
        else:
            if pending:
                out.append(pending)
            pending = (start, end, name)
    out.append(pending)
    return out


def build(data, layout_pe, functions, target, revision, evidence, filler_min=classify.DEFAULT_FILLER_MIN, located=()):
    """Return the base Ledger of one target from the image bytes and the function listing.

    located: [(start, end, label, evidence)] of library functions located in the image. Only
    their bytes that are function or undiscovered code become ranges: the padding a unit
    may carry at its end stays padding.
    """
    part = classify.partition(data, layout_pe, functions, filler_min)
    value = ledger.Ledger(target, revision, regions(data, layout_pe))
    located = sorted(located)
    covers = [(low, high) for low, high, _, _ in located]
    for start, end, cls, info in part["intervals"]:
        if cls not in BASE:
            continue
        kind, origin, status = BASE[cls]
        holder = next((name for (offset, raw), name in sections_of(layout_pe[2]).items() if offset <= start < offset + raw), None)
        if cls == classify.CODE_FUNCTION:
            label = "fn:%s" % info["entry"]
        elif cls == classify.CODE_ILT:
            label = "incremental-link table (%d stubs)" % info["stubs"]
        elif cls == classify.HEADERS_PAD:
            label = "fill:headers"
        elif cls == classify.ALIGN_SECTION:
            label = "fill:%s" % holder
        elif cls == classify.ALIGN_GAP:
            label = "fill:gap"
        elif kind == "header":
            label = "headers"
        elif kind == "overlay":
            label = "overlay"
        else:
            label = "section:%s" % holder
        if cls == classify.CODE_FUNCTION and located:
            for low, high in classify.subtract([(start, end)], covers):
                value.add(low, high, kind, origin, status, label, evidence)
            continue
        value.add(start, end, kind, origin, status, label, evidence)
    code_spans = classify.merge([(start, end) for start, end, cls, _ in part["intervals"]
                                 if cls in (classify.CODE_FUNCTION, classify.CODE_UNDISCOVERED)])
    for low, high, name, reference in located:
        for piece_low, piece_high in classify.intersect([(low, high)], code_spans):
            value.add(piece_low, piece_high, "code", "library", "approximate", name, reference)
    return value


def sections_of(sections):
    """Return {(raw offset, raw size): section name}."""
    return {(section["raw_offset"], section["raw_size"]): section["name"] for section in sections}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--exe", type=Path, required=True, help="the executable the ledger describes (read only)")
    parser.add_argument("--functions", type=Path, required=True, help="functions.csv of the analyzer's baseline listing")
    parser.add_argument("--revision", required=True, help="source revision the ledger describes")
    parser.add_argument("--out", type=Path, required=True, help="folder for the private ledger")
    parser.add_argument("--evidence", default="classify.py partition of the baseline listing",
                        help="evidence reference recorded with every range")
    parser.add_argument("--filler-min", type=int, default=classify.DEFAULT_FILLER_MIN)
    parser.add_argument("--expect-sha256", help="stop unless the image has this digest")
    args = parser.parse_args()
    with open(args.exe, "rb") as handle:
        sha256 = classify.digest_file(handle)
        if args.expect_sha256 and sha256 != args.expect_sha256:
            parser.error("The image has SHA-256 %s, not the expected %s." % (sha256, args.expect_sha256))
        try:
            handle.seek(0)
            layout_pe = peinfo.read_headers(handle)
            handle.seek(0)
            data = handle.read()
            functions = coverage.load_functions(args.functions)
        except (peinfo.PEError, OSError) as exc:
            parser.error(str(exc))
    value = build(data, layout_pe, functions, {"sha256": sha256, "size": len(data)}, args.revision, args.evidence, args.filler_min)
    path = value.save(args.out)
    summary = value.summary()
    print(json.dumps({"ledger": path.name, "ranges": summary["ranges"], "unique_bytes_by_status": summary["unique_bytes_by_status"],
                      "gap_bytes": summary["gap_bytes"], "overlaps": summary["overlaps"], "regions": len(value.regions)},
                     indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
