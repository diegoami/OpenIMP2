"""Reconcile the private range ledger with the whole-file classification.

Every ledger range is split by the classes its bytes fall into and checked against
them: a range's kind should agree with what its bytes are (a code range lies inside
function bodies or undiscovered code, a stub range inside the jump table, a data range
in data). Every byte is then counted once per class by ledger status and, for exact
bytes, by origin, so shared ranges are not counted twice. Uncovered bytes (ledger gaps)
are listed by class, so each has a name for what it is; overlapping ranges and alias
groups are listed with their relation. The bytes that exist only in memory are repeated
from the classification: no ledger range can own them.

The console and --summary output hold counts and byte totals only; --out receives the
private listing with labels. Standard library only.

Exit codes: 0 written, 2 usage error.
"""

import argparse
import bisect
import json
from pathlib import Path

try:
    from tools import classify, ledger
except ImportError:  # run as a script from any working directory
    import classify
    import ledger

TOOL_VERSION = "1"
SCHEMA = "openimp2-reconciliation-1"
C = classify  # shorthand for the class names
# The classes a range of each ledger kind may legitimately cover. None accepts every class.
FAMILY = {
    "code": (C.CODE_FUNCTION, C.CODE_UNDISCOVERED, C.CODE_UNCLASSIFIED),
    "stub": (C.CODE_ILT,),
    "padding": (C.PAD_NOP, C.PAD_INT3),
    "data": (C.DATA_RDATA, C.DATA_DATA, C.DATA_OTHER, C.DATA_IMPORTS),
    "import": (C.DATA_IMPORTS,),
    "resource": (C.RESOURCE,),
    "reloc": (C.RELOC,),
    "header": (C.HEADERS_DOS, C.HEADERS_PE, C.HEADERS_PAD),
    "alignment": (C.HEADERS_PAD, C.ALIGN_GAP, C.ALIGN_SECTION),
    "overlay": (C.OVERLAY,),
    "unknown": None,
}


def size(spans):
    return sum(high - low for low, high in spans)


def classes_in(intervals, starts, low, high):
    """Return [[class, bytes], ...] for [low, high), adjacent pieces of one class joined."""
    pieces, index = [], max(bisect.bisect_right(starts, low) - 1, 0)
    while index < len(intervals) and intervals[index][0] < high:
        start, end, cls = intervals[index][:3]
        if max(start, low) < min(end, high):
            if pieces and pieces[-1][0] == cls:
                pieces[-1][1] += min(end, high) - max(start, low)
            else:
                pieces.append([cls, min(end, high) - max(start, low)])
        index += 1
    return pieces


def reconcile(led, classification):
    """Return the private reconciliation of one ledger with one classification."""
    if led.target != classification["target"]:
        raise ledger.LedgerError("The ledger and the classification describe different targets.")
    intervals = sorted((row[0], row[1], row[2]) for row in classification["intervals"])
    starts = [row[0] for row in intervals]
    ranges = []
    for entry in led.ranges:
        pieces = classes_in(intervals, starts, entry["start"], entry["end"])
        family = FAMILY.get(entry["kind"])
        agree = family is None or all(cls in family for cls, _ in pieces)
        ranges.append({"start": entry["start"], "end": entry["end"], "label": entry["label"], "kind": entry["kind"],
                       "origin": entry["origin"], "status": entry["status"], "classes": pieces, "agree": agree})
    gaps = [{"start": low, "end": high, "classes": classes_in(intervals, starts, low, high)}
            for low, high, _ in led.gaps()]
    ordered = sorted(led.ranges, key=lambda entry: (entry["start"], entry["end"]))
    overlaps = []
    for index, first in enumerate(ordered):
        for second in ordered[index + 1:]:
            if second["start"] >= first["end"]:
                break
            low, high = max(first["start"], second["start"]), min(first["end"], second["end"])
            spans = ((first["start"], first["end"]), (second["start"], second["end"]))
            relation = ("identical" if spans[0] == spans[1]
                        else "contains" if any(a <= c and d <= b for (a, b), (c, d) in ((spans[0], spans[1]), (spans[1], spans[0])))
                        else "partial")
            overlaps.append({"a": first["label"], "b": second["label"], "relation": relation,
                             "bytes": high - low, "classes": classes_in(intervals, starts, low, high)})
    groups = {}
    for entry in led.ranges:
        groups.setdefault((entry["start"], entry["end"]), []).append(entry)
    aliases = [{"start": low, "end": high, "labels": sorted({entry["label"] for entry in group}),
                "kinds": sorted({entry["kind"] for entry in group}),
                "statuses": sorted({entry["origin"] + ":" + entry["status"] for entry in group})}
               for (low, high), group in sorted(groups.items()) if len({entry["label"] for entry in group}) > 1]
    return {"ranges": ranges, "gaps": gaps, "overlaps": overlaps, "aliases": aliases}


def by_class(led, classification):
    """Return {class: bytes by ledger status}: each byte counted once, exact bytes also by origin.

    A byte can carry several statuses where ranges alias (a function body recorded
    unresolved underneath the same range recorded exact), so the statuses of a class
    may sum to more than its bytes. Gap bytes lie in no range at all.
    """
    spans = {}
    for row in classification["intervals"]:
        spans.setdefault(row[2], []).append((row[0], row[1]))
    status = {name: classify.merge([(r["start"], r["end"]) for r in led.ranges if r["status"] == name])
              for name in ledger.STATUSES}
    origin = {(r["status"], r["origin"]) for r in led.ranges}
    exact_origin = {name: classify.merge([(r["start"], r["end"]) for r in led.ranges
                                          if r["status"] == "exact" and r["origin"] == name])
                    for name in sorted({o for s, o in origin if s == "exact"})}
    any_range = classify.merge([(r["start"], r["end"]) for r in led.ranges])
    result = {}
    for cls in sorted(spans):
        own = classify.merge(spans[cls])
        row = {"bytes": size(own)}
        for name in ledger.STATUSES:
            row[name] = size(classify.intersect(own, status[name]))
        row["exact_by_origin"] = {name: size(classify.intersect(own, spans_)) for name, spans_ in exact_origin.items()}
        row["gap"] = size(classify.subtract(own, any_range))
        result[cls] = row
    return result


def summarize(led, classification, result, matrix):
    """Return the public aggregate: counts and byte totals only."""
    gaps_by_class, gaps_count = {}, {}
    for gap in result["gaps"]:
        for cls, count in gap["classes"]:
            gaps_by_class[cls] = gaps_by_class.get(cls, 0) + count
            gaps_count[cls] = gaps_count.get(cls, 0) + 1
    inconsistent = [row for row in result["ranges"] if not row["agree"]]
    by_kind = {}
    for row in inconsistent:
        item = by_kind.setdefault(row["kind"], {"ranges": 0, "bytes": 0})
        item["ranges"], item["bytes"] = item["ranges"] + 1, item["bytes"] + row["end"] - row["start"]
    relations = {}
    for item in result["overlaps"]:
        relations[item["relation"]] = relations.get(item["relation"], 0) + 1
    summary = led.summary()
    return {
        "schema": SCHEMA, "tool": "reconcile.py", "tool_version": TOOL_VERSION,
        "target": dict(led.target), "revision": led.revision,
        "function_listing": classification["summary"]["function_listing"],
        "ledger": {"ranges": len(led.ranges), "unique_bytes_by_status": summary["unique_bytes_by_status"],
                   "exact_by_origin": {cls: sum(row["exact_by_origin"].get(cls, 0) for row in matrix.values())
                                       for cls in summary["exact_origins"]},
                   "reclassifications_declared": len(led.reclassifications)},
        "ranges": {"total": len(result["ranges"]), "one_class": sum(1 for row in result["ranges"] if len(row["classes"]) == 1),
                   "kind_agrees_with_class": len(result["ranges"]) - len(inconsistent),
                   "kind_disagrees": {"ranges": len(inconsistent), "bytes": sum(row["end"] - row["start"] for row in inconsistent)},
                   "disagreement_by_kind": by_kind},
        "classes": matrix,
        "gap_bytes_by_class": gaps_by_class, "gap_intervals_by_class": gaps_count,
        "gaps": {"intervals": len(result["gaps"]), "bytes": sum(high - low for low, high, _ in led.gaps())},
        "overlaps": {"pairs": len(result["overlaps"]), "bytes": sum(item["bytes"] for item in result["overlaps"]),
                     "by_relation": relations},
        "alias_groups": len(result["aliases"]),
        "exact_outside_function_bodies": matrix.get(classify.CODE_UNDISCOVERED, {}).get("exact", 0),
        "memory_only_bytes": {"zero_initialized": classification["summary"]["memory_only"]["zero_initialized_bytes"],
                              "fill": classification["summary"]["memory_only"]["fill_bytes"]},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--classification", type=Path, required=True, help="private listing from classify.py")
    parser.add_argument("--ledger", type=Path, required=True, help="range ledger of the same target")
    parser.add_argument("--out", type=Path, help="private reconciliation with labels")
    parser.add_argument("--summary", type=Path, help="public aggregate (counts and byte totals)")
    args = parser.parse_args()
    try:
        led = ledger.Ledger.load(args.ledger)
        classification = json.loads(args.classification.read_text(encoding="utf-8"))
        result = reconcile(led, classification)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
    matrix = by_class(led, classification)
    public = summarize(led, classification, result, matrix)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"schema": SCHEMA, "tool": "reconcile.py", "tool_version": TOOL_VERSION,
                                        "target": dict(led.target), "revision": led.revision, **result,
                                        "summary": public}, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(public, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(public, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
