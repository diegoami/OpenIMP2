"""Assemble the M1 evidence records for one build from private measurement artifacts.

Every record is validated by tools/evidence.py before it is written, so impossible
counts, conflicting build identities and unsupported claims stop the assembly. The
console prints the public summary only: build identity, revision and one status line
per measure. Method references (private paths) stay in the full report under --out.

Exit codes: 0 written, 2 usage error or inconsistent evidence.
"""

import argparse
import json
from pathlib import Path
import sys

try:
    from tools import evidence, peinfo
except ImportError:  # run as a script from any working directory
    import evidence
    import peinfo

TOOL_VERSION = "1"


def padding_bytes(data, section, base):
    """Count bytes in runs of at least 8 NOP or INT3 instructions inside a section."""
    blob = data[section["raw_offset"]:section["raw_offset"] + section["raw_size"]]
    total = run = 0
    for byte in blob:
        run = run + 1 if byte in (0x90, 0xCC) else 0
        if run >= 8:
            total += 1
    return total


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8")) if path else None


def m3_records(build, compares):
    """Return compilation, exact-function and matching-byte records from function comparisons.

    Each comparison (check_function.py output) must name the same target digest; an exact
    comparison credits its bytes, a non-exact one is recorded as failed.
    """
    method = {"tool": "check_function.py", "tool_version": "1", "reference": "function comparison artifacts"}
    if not compares:
        return [evidence.record(build, "compilation", "untested", scope="recovered source", method={"tool": "", "tool_version": "", "reference": ""}),
                evidence.record(build, "exact_function_match", "untested", scope="recovered functions", method={"tool": "", "tool_version": "", "reference": ""}),
                evidence.record(build, "matching_code_bytes", "untested", scope="code bytes", method={"tool": "", "tool_version": "", "reference": ""})]
    exact = [report for report in compares if report.get("exact")]
    total_bytes = sum(report["target_length"] for report in compares)
    equal_bytes = sum(report["equal_bytes"] for report in compares)
    return [evidence.record(build, "compilation", "verified", method=method, scope="recovered functions built in the compared host programs",
                            denominator={"count": len(compares), "unit": "functions"}, numerator=len(compares), confidence="high",
                            limitations=["Compilation of a host program that contains the function; not a build of the game."]),
            evidence.record(build, "exact_function_match", "verified" if len(exact) == len(compares) else "failed", method=method,
                            scope="recovered functions compared with their target ranges", denominator={"count": len(compares), "unit": "functions"},
                            numerator=len(exact), detail="only full byte equality counts",
                            confidence="high", limitations=["Each function is compared over its target range length only.",
                                                            "Padding after a function is not part of the match."]),
            evidence.record(build, "matching_code_bytes", "verified" if equal_bytes == total_bytes else "failed", method=method,
                            scope="bytes of the compared target ranges", denominator={"count": total_bytes, "unit": "bytes"},
                            numerator=equal_bytes, confidence="high", limitations=["Unique bytes of the compared functions only."])]


def assemble(fingerprint, baseline, mapsum, coverage, exe, revision, review=None, compares=None):
    """Return a validated Report for the build described by the fingerprint manifest."""
    with open(exe, "rb") as handle:
        image = peinfo.summarize(handle)
        handle.seek(0)
        data = handle.read()
    build = {"sha256": fingerprint["sha256"], "size": fingerprint["size"]}
    baseline, coverage = baseline or {}, coverage or {}
    if baseline and baseline["program"]["sha256"] != build["sha256"]:
        raise evidence.EvidenceError("Baseline was measured on a different executable.")
    runtime = "Ghidra %s PUBLIC, Java %s" % (baseline.get("ghidra", {}).get("version"),
                                            baseline.get("ghidra", {}).get("java"))
    report = evidence.Report(build, revision)
    code = next(section for section in image["sections"] if "executable" in section["flags"])
    padding = padding_bytes(data, code, image["image_base"])
    table = coverage["function_discovery"]["jump_table_entries"] if coverage else 0
    report.add(evidence.record(
        build, "function_discovery", "verified" if baseline else "unknown",
        method={"tool": "run_baseline.py + coverage.py", "tool_version": "1",
                "reference": "baseline and coverage artifacts",
                "configuration": json.dumps(baseline.get("configuration", {}), sort_keys=True),
                "runtime": runtime},
        scope="bytes of the code section outside alignment padding, covered by discovered function bodies",
        denominator={"count": code["virtual_size"] - padding, "unit": "bytes"} if baseline else None,
        numerator=baseline["bytes"]["eligible_body_bytes"] if baseline else None,
        detail="jump table stubs: %d; padding bytes: %d" % (table, padding) if baseline
        else "no baseline artifact supplied",
        confidence="medium",
        limitations=["Discovered functions are those the analyzer defined; unreferenced code it did not "
                     "define is outside every body and counted as undiscovered.",
                     "Padding is estimated from runs of NOP/INT3 of 8 bytes or more."]))
    report.add(evidence.record(
        build, "decompiler_success", "verified" if baseline else "unknown",
        method={"tool": "DecompBaseline.java", "tool_version": "1", "reference": "baseline functions listing",
                "configuration": "timeout %ss" % baseline.get("timeout_seconds"), "runtime": runtime},
        scope="eligible (internal, non-thunk) functions defined by the analyzer",
        denominator={"count": baseline["functions"]["internal"], "unit": "functions"} if baseline else None,
        numerator=baseline.get("outcomes", {}).get("ok", 0) if baseline else None,
        detail="timeouts %d, errors %d" % (baseline.get("outcomes", {}).get("timeout", 0),
                                           baseline.get("outcomes", {}).get("error", 0)) if baseline
        else "no baseline artifact supplied",
        confidence="high",
        limitations=["Success means the decompiler returned a result; it says nothing about correctness of "
                     "types or names.", "Very large merged bodies time out at 30 seconds."]))
    if coverage and mapsum:
        attribution = coverage["name_attribution"]["0"]
        game = attribution.get("by_object_group", {}).get("game", {})
        tolerant = coverage["name_attribution"].get("16", {})
        report.add(evidence.record(
            build, "name_attribution", "verified",
            method={"tool": "coverage.py", "tool_version": "1", "reference": "coverage artifact",
                    "configuration": json.dumps(coverage["parameters"], sort_keys=True)},
            scope="eligible function entries named by realigned map symbols (strict, tolerance 0)",
            denominator={"count": attribution["entries"], "unit": "functions"},
            numerator=attribution["matched_entries"],
            detail="game-owned function symbols placed: %d of %d (%.1f%%); tolerance 16: %d entries; "
                   "ambiguous entries: %d; strict null model mean matches: %s; manual review of a seeded "
                   "sample: %s" % (
                game.get("matched", 0), game.get("symbols", 0), 100 * (game.get("matched_fraction") or 0),
                tolerant.get("matched_entries", 0), attribution["ambiguous_entries_with_several_symbols"],
                coverage.get("null_model", {}).get("0", {}).get("mean_matches"),
                ("%d consistent, %d inconsistent, %d undetermined of %d" % (
                    review["consistent"], review["inconsistent"], review["undetermined"], review["sample_size"])
                 if review else "not reviewed")),
            confidence="medium",
            limitations=["The map describes an earlier build (128.76 days older); names are realigned by "
                         "assumed shared link order, not by address.", "Ambiguous entries carry several "
                         "candidate names.", "Only the sampled subset was corroborated against strings."]))
    else:
        report.add(evidence.record(build, "name_attribution", "unknown", scope="no coverage measurement",
                                   detail="coverage or map artifact missing", method={"tool": "", "tool_version": "", "reference": ""}))
    report.add(evidence.record(build, "type_evidence", "unknown", scope="no type recovery attempted",
                               method={"tool": "", "tool_version": "", "reference": ""},
                               detail="No parameter, return or structure types have been proposed or checked."))
    for value in m3_records(build, compares):
        report.add(value)
    report.add(evidence.record(build, "data_coverage", "unknown", scope="data sections",
                               method={"tool": "", "tool_version": "", "reference": ""},
                               detail="No data layout has been recovered."))
    report.add(evidence.record(build, "binary_identity", "untested", scope="whole file",
                               method={"tool": "", "tool_version": "", "reference": ""}))
    report.add(evidence.record(build, "regressions", "untested", scope="ledger comparisons",
                               method={"tool": "", "tool_version": "", "reference": ""}))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for name in ("fingerprint", "baseline", "exe", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--mapsum", type=Path)
    parser.add_argument("--coverage", type=Path)
    parser.add_argument("--review", type=Path, help="verdicts of a manually reviewed sample")
    parser.add_argument("--m3-compare", type=Path, action="append", default=[],
                        help="check_function.py report of one clean build (repeatable)")
    parser.add_argument("--revision", required=True, help="source revision the records describe")
    args = parser.parse_args()
    try:
        report = assemble(load(args.fingerprint), load(args.baseline), load(args.mapsum), load(args.coverage),
                          args.exe, args.revision, load(args.review), [load(path) for path in args.m3_compare])
    except (OSError, KeyError, ValueError) as exc:
        parser.error(str(exc))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    report.write(args.out)
    print(json.dumps(report.public_summary(), indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
