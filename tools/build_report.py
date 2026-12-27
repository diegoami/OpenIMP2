"""Build report: the coverage measures of one revision, each with the origin of its denominator.

Assembles the public aggregates of the other tools into one public report: exact functions
over known functions, exact code bytes over target code bytes (authored origin apart from
linker-produced padding), library code located (approximate, never exact), data bytes exact,
modules complete, import thunks attributed and import-table slots accounted, unresolved
bytes and uncovered bytes by class, regressions between two ledger revisions, and the file
bytes that differ from a build of the whole image, which is unknown until such a build
exists. Bytes are counted once. Nothing is inferred: a measure
whose input is not supplied is reported as unknown with the reason, never as zero.

Every input is a public summary (counts and byte totals), so the report can be published.
Module summaries carry a label (LABEL=PATH): the clean builds of one module share it, must
agree, and are counted once.

Exit codes: 0 report written, 2 usage error or inconsistent inputs.

Regression evidence is bound to the report: the two ledgers must describe the reported
executable (digest and size), the current ledger must be the reported revision, and the
previous ledger must be another revision. Anything else is refused before a report is written.
"""

import argparse
import json
from pathlib import Path

try:
    from tools import classify, ledger
except ImportError:  # run as a script from any working directory
    import classify
    import ledger

TOOL_VERSION = "1"
SCHEMA = "openimp2-build-report-1"
UNKNOWN = {"status": "unknown", "numerator": None, "denominator": None}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8")) if path else None


def modules_of(pairs):
    """Return {label: summary} of the complete modules; the clean builds of one label must agree."""
    groups = {}
    for label, summary in pairs:
        groups.setdefault(label, []).append(summary)
    for label, summaries in groups.items():
        if any(summary["summary"] != summaries[0]["summary"] for summary in summaries):
            raise ValueError("The clean builds of module %s disagree; resolve the regression before reporting." % label)
    return {label: summaries[0] for label, summaries in groups.items()}


def code_bytes(classification):
    """Return the byte totals of the code section from the classification summary."""
    section = classification["code_section"]
    mapped = sum(section[key] for key in ("jump_table_bytes", "function_bytes", "padding_bytes", "undiscovered_bytes",
                                          "unclassified_bytes"))
    return {"mapped": mapped, "not_padding": mapped - section["padding_bytes"]}


def report(args):
    """Return the public build report from the loaded inputs."""
    classification, reconciliation = args.classification, args.reconciliation
    if not classification or not reconciliation:
        raise ValueError("A classification summary and a reconciliation summary are required.")
    target = classification["target"]
    if reconciliation.get("target") != target or any(
            other and other.get("target") != target
            for other in [summary for _, summary in args.module] + [args.library_match, args.imports]):
        raise ValueError("Every input must describe the same executable.")
    if args.coverage and classification["functions"]["listed"] != args.coverage["function_discovery"]["decompiler_entries"]:
        raise ValueError("The coverage report and the classification do not describe the same function listing.")
    code = code_bytes(classification)
    classes = reconciliation["classes"]

    def exact(cls, origin=None):
        row = classes.get(cls, {})
        return row.get("exact_by_origin", {}).get(origin, 0) if origin else row.get("exact", 0)

    def unresolved(cls):
        return classes.get(cls, {}).get("unresolved", 0)

    builds = {}
    for label, _ in args.module:
        builds[label] = builds.get(label, 0) + 1
    modules = list(modules_of(args.module).values())
    measures = {
        "exact_functions": {
            "status": "measured" if modules else "unknown",
            "numerator": sum(item["summary"]["linked"]["exact"] for item in modules) if modules else None,
            "denominator": args.coverage["function_discovery"]["eligible_entries"] if args.coverage else None,
            "module_scope": {"exact": sum(item["summary"]["linked"]["exact"] for item in modules),
                             "compared": sum(item["summary"]["linked"]["compared"] for item in modules)} if modules else None,
            "identical_outside_relocations": sum(item["summary"]["object"]["exact_outside_relocations"] for item in modules)
            if modules else None,
            "how": "numerator: functions byte-identical to their target ranges in the linked images of the clean builds, "
                   "summed over the module summaries; denominator: eligible function entries, the jump-table targets and "
                   "the entries the analyzer defined, from the coverage report (which carries no digest; its function "
                   "count is checked against the classification). Functions the analyzer never defined, such as static "
                   "initializers, are in no denominator",
        },
        "exact_code_bytes": {
            "status": "measured",
            "numerator": {"authored_function_bytes": exact("code.function", "authored"),
                          "linker_origin_padding_and_filler": exact("code.pad-nop", "linker") + exact("code.pad-int3", "linker")},
            "denominator": {"mapped_code_bytes": code["mapped"], "code_bytes_that_are_not_padding": code["not_padding"]},
            "how": "numerator: bytes with status exact in the ledger, counted once, by origin; denominator: the code "
                   "section's mapped bytes from the classification, with and without NOP and INT3 padding",
        },
        "library_code_bytes": {
            "status": "measured" if args.library_match else "unknown",
            "numerator": args.library_match["total"]["image_bytes_located"] if args.library_match else None,
            "denominator": code["mapped"],
            "ledger_status": "approximate (equal to the library bytes outside the relocation sites; never exact)",
            "how": "numerator: bytes of functions of the libraries searched, located by tools/libmatch.py; denominator: "
                   "the mapped bytes of the code section",
        },
        "exact_data_bytes": {
            "status": "measured",
            "numerator": {"authored": sum(exact(cls, "authored") for cls in ("data.rdata", "data.data", "data.other"))},
            "denominator": {"data_bytes_on_disk": sum(classes.get(cls, {}).get("bytes", 0)
                                                      for cls in ("data.rdata", "data.data", "data.other"))},
            "how": "numerator: data bytes with status exact and authored origin in the ledger; denominator: the read-only "
                   "and writable data bytes of the file",
        },
        "modules_complete": {
            "status": "measured" if modules else "unknown",
            "numerator": len(modules) if modules else None,
            "denominator": None,
            "clean_builds_per_module": dict(sorted(builds.items())),
            "how": "numerator: module summaries supplied, one per unit whose every function and data object was compared; "
                   "denominator: unknown, the number of the game's translation units in the shipped build is not established",
        },
        "unresolved_bytes": {
            "status": "measured", "numerator": reconciliation["ledger"]["unique_bytes_by_status"]["unresolved"],
            "denominator": target["size"],
            "by_class": {cls: row["unresolved"] for cls, row in sorted(classes.items()) if row["unresolved"]},
            "how": "numerator: bytes in no exact or approximate ledger range, counted once; by class of the classification",
        },
        "uncovered_bytes": {
            "status": "measured", "numerator": reconciliation["gaps"]["bytes"], "denominator": target["size"],
            "by_class": reconciliation["gap_bytes_by_class"],
            "how": "numerator: file bytes in no ledger range at all, named by class; a lower bound on what is unaccounted for",
        },
        "differing_file_bytes": {
            **UNKNOWN, "reason": "no build of the whole image exists",
            "how": "would be the number of file bytes that differ between the pinned executable and a clean whole build",
        },
    }
    if args.library_match and "versions" in args.library_match:
        measures["library_versions"] = args.library_match["versions"]
    thunks, iat = (args.imports or {}).get("import_thunks"), (args.imports or {}).get("iat")
    if thunks and iat:
        kinds = iat["slots_by_kind"]
        measures["import_thunks_attributed"] = {
            "status": "measured", "numerator": thunks["resolved_to_import_slot"], "denominator": thunks["count"],
            "distinct_import_slots": thunks["distinct_import_slots"],
            "how": "numerator: thunks in the code section that jump through an import slot, so that the imported DLL and "
                   "its function or ordinal is known; denominator: such thunks found; tools/imports.py",
        }
        measures["iat_slots_accounted"] = {
            "status": "measured",
            "numerator": kinds.get("import", 0) + kinds.get("terminator", 0) + kinds.get("padding", 0),
            "denominator": iat["slots_total"],
            "imports": kinds.get("import", 0), "imports_by_name": args.imports["imports_by_name"],
            "imports_by_ordinal": args.imports["imports_by_ordinal"], "terminators": kinds.get("terminator", 0),
            "padding_slots": kinds.get("padding", 0),
            "padding_rule": {"rule": iat["padding_rule"], "dlls_following_it": iat["dlls_following_padding_rule"],
                             "dlls_checked": iat["dlls_checked_for_padding"]},
            "how": "numerator: slots of the import address table that are an import, a DLL's terminator or zero padding; "
                   "denominator: slots of the directory; tools/imports.py",
        }
    else:
        measures["import_thunks_attributed"] = {**UNKNOWN, "reason": "no imports summary supplied"}
        measures["iat_slots_accounted"] = {**UNKNOWN, "reason": "no imports summary supplied"}
    if args.ledger_before and args.ledger_after:
        before, after = ledger.Ledger.load(args.ledger_before), ledger.Ledger.load(args.ledger_after)
        # Regression evidence is bound to this report: both ledgers must describe the reported
        # executable, the current ledger the reported revision, and the two must be different revisions.
        identity = {"sha256": target.get("sha256"), "size": target.get("size")}
        for name, item in (("previous", before), ("current", after)):
            if item.target != identity:
                raise ValueError("The %s ledger describes another executable (sha256 %s, size %s), so it is no evidence "
                                 "for this report." % (name, item.target["sha256"], item.target["size"]))
        if args.revision is None:
            raise ValueError("Name the revision the report describes (--revision) when ledger revisions are compared.")
        if after.revision != args.revision:
            raise ValueError("The current ledger is revision %r, but the report describes revision %r."
                             % (after.revision, args.revision))
        if before.revision == after.revision:
            raise ValueError("The previous ledger is revision %r, the same as the current one; a regression is measured "
                             "between two revisions." % before.revision)
        compared = after.compare(before)
        size = lambda spans: sum(high - low for low, high in spans)  # noqa: E731
        measures["regressions"] = {
            "status": "measured",
            "numerator": size([span for item in compared["regressions"] for span in item["bytes"]]),
            "denominator": sum(high - low for low, high in before.exact_cover()),
            "reclassified_bytes": size([span for item in compared["reclassified"] for span in item["bytes"]]),
            "gained_bytes": size([span for item in compared["gains"] for span in item["bytes"]]),
            "revision": compared["revision"],
            "how": "numerator: bytes exact in the previous ledger revision that lost exact coverage without a declared "
                   "reclassification; denominator: bytes exact in that revision, counted once. Both ledgers describe the "
                   "reported executable, the current ledger is the reported revision, and the previous one is another "
                   "revision; anything else is refused",
        }
    else:
        measures["regressions"] = {**UNKNOWN, "reason": "no pair of ledger revisions supplied"}
    return {"schema": SCHEMA, "tool": "build_report.py", "tool_version": TOOL_VERSION, "target": dict(target),
            "revision": args.revision, "measures": measures}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--classification", type=Path, help="public summary of classify.py")
    parser.add_argument("--reconciliation", type=Path, help="public summary of reconcile.py")
    parser.add_argument("--module", action="append", default=[], metavar="[LABEL=]PATH",
                        help="public summary of module_evidence.py, one label per module (repeatable)")
    parser.add_argument("--library-match", type=Path, help="public summary of libmatch.py")
    parser.add_argument("--imports", type=Path, help="public summary of imports.py")
    parser.add_argument("--coverage", type=Path, help="report of coverage.py (function discovery)")
    parser.add_argument("--ledger-before", type=Path, help="ledger of the previous revision")
    parser.add_argument("--ledger-after", type=Path, help="ledger of the current revision")
    parser.add_argument("--revision", help="source revision the report describes")
    parser.add_argument("--out", type=Path, help="public report")
    args = parser.parse_args()
    if bool(args.ledger_before) != bool(args.ledger_after):
        parser.error("Give both ledgers or neither.")
    try:
        for name in ("classification", "reconciliation", "library_match", "coverage", "imports"):
            setattr(args, name, load(getattr(args, name)))
        pairs = []
        for item in args.module:
            label, _, path = item.rpartition("=")
            pairs.append((label or Path(path).stem, load(path)))
        args.module = pairs
        result = report(args)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    text = json.dumps(result, indent=1, sort_keys=True) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
