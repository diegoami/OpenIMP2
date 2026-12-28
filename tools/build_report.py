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
Module summaries are supplied as LABEL=PATH. The label is the module's identity; every
summary of one label is one claimed clean build of that module and they must agree. A
summary may carry identifiers (tools/module_evidence.py writes them): a module identifier,
which must agree within a label and differ between labels, and a build identifier, which
must differ between the builds of a label. Without identifiers the report says that module
identity rests on the labels and that the independence of the builds is unverified.

Exit codes: 0 report written, 2 usage error or inconsistent inputs.

Regression evidence is bound to the report: the two ledgers must describe the reported
executable (digest and size), the current ledger must be the reported revision, and the
previous ledger must be another revision. Anything else is refused before a report is written.
"""

import argparse
import json
import os
from pathlib import Path
import re

try:
    from tools import classify, ledger
except ImportError:  # run as a script from any working directory
    import classify
    import ledger

TOOL_VERSION = "4"
SCHEMA = "openimp2-build-report-1"
UNKNOWN = {"status": "unknown", "numerator": None, "denominator": None}
UNLABELLED = "module"
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8")) if path else None


def file_identity(path):
    """Identity of an existing file: device and inode, so that a relative path, an alias or a link is one file."""
    if path is None:
        return None
    try:
        stat = os.stat(path)
        if stat.st_ino:
            return ("file", stat.st_dev, stat.st_ino)
    except OSError:
        pass
    return ("path", os.path.normcase(os.path.abspath(path)))


def identifier(value, name):
    """Return a 64-hex identifier or None; anything else is not an identifier."""
    if value is None:
        return None
    if not isinstance(value, str) or not HEX64.match(value):
        raise ValueError("A module summary carries a %s identifier that is not 64 lowercase hex digits." % name)
    return value


class Build:
    """One supplied summary file: a claimed clean build of one module."""

    def __init__(self, label, path, summary):
        self.label, self.path, self.summary = label, path, summary
        self.file = file_identity(path)
        identity = summary.get("identity") if isinstance(summary, dict) else None
        identity = identity if isinstance(identity, dict) else {}
        self.module_id = identifier(identity.get("module"), "module")
        self.build_id = identifier(identity.get("build") or identity.get("object"), "build")

    def where(self):
        return str(self.path) if self.path is not None else "an unnamed summary"


def module_builds(pairs):
    """Return {label: [Build, ...]} of the supplied (label, path, summary) items, rejecting repeated evidence.

    One file is one build whatever path or link names it: a file may be supplied once only.
    One build identifier names one linked image, which may hold several modules, so it may be
    supplied once under each label: a second file with that identifier under the same label
    is the same build again. A module identifier may be supplied under one label only, and
    the builds of one label that carry one must carry the same. Every rule is checked against
    all the items whatever order they come in: each keeps its own registry, keyed by what
    makes a repeat, never by the first item seen.
    """
    groups = {}
    by_file, by_build, by_module = {}, {}, {}
    for label, path, summary in pairs:
        build = Build(label, path, summary)
        if build.file is not None:                    # a summary given without a file has no file identity
            if build.file in by_file:
                raise ValueError("The build summary %s is supplied more than once; one file is one build, not two."
                                 % build.where())
            by_file[build.file] = build
        if build.build_id is not None:
            if (build.build_id, label) in by_build:
                raise ValueError("The build identifier %s is supplied more than once for module %s; one build is "
                                 "one build, not two." % (build.build_id, label))
            by_build[(build.build_id, label)] = build
        if build.module_id is not None:
            if build.module_id in by_module and by_module[build.module_id].label != label:
                raise ValueError("Modules %s and %s carry the same module identifier: one module counted twice."
                                 % (by_module[build.module_id].label, label))
            by_module[build.module_id] = build
        group = groups.setdefault(label, [])
        identified = [item.module_id for item in group if item.module_id is not None]
        if build.module_id is not None and identified and build.module_id not in identified:
            raise ValueError("The builds of module %s carry different module identifiers: one label, two modules." % label)
        group.append(build)
    return groups


def modules_of(groups):
    """Return {label: summary} of the modules; the clean builds of one label must agree."""
    modules = {}
    for label, builds in groups.items():
        summaries = [build.summary for build in builds]
        if any(summary["summary"] != summaries[0]["summary"] for summary in summaries):
            raise ValueError("The clean builds of module %s disagree; resolve the regression before reporting." % label)
        modules[label] = summaries[0]
    return modules


def module_complete(summary):
    """True when every function of the module is identical outside its relocation sites and nothing is missing.

    Agreement between the clean builds is checked before (modules_of); a unit whose builds agree while
    some of its functions differ from the target, or whose object lacks a member, is compared with open
    differences and is not complete. A missing count that the summary does not carry, or a
    section the summary holds as null (a unit with no data object), reads as zero.
    """
    def part(section, field):
        return (summary.get(section) or {}).get(field, 0)

    return (part("object", "exact_outside_relocations") == part("object", "compared")
            and not (part("linked", "missing") or part("object", "missing") or part("data", "missing")))


def module_facts(groups):
    """Return (builds per label, independence per label, identity basis, notes) for the module measure."""
    builds = {label: len(items) for label, items in groups.items()}
    independence = {label: "distinct build identifiers" if all(item.build_id for item in items) else "unverified"
                    for label, items in groups.items()}
    every = [item for items in groups.values() for item in items]
    identity = "module identifier" if every and all(item.module_id for item in every) else "label"
    notes = []
    labels = sorted(groups)
    for index, first in enumerate(labels):
        for second in labels[index + 1:]:
            if (not any(item.module_id for item in groups[first] + groups[second])
                    and groups[first][0].summary["summary"] == groups[second][0].summary["summary"]):
                notes.append("Modules %s and %s have equal summaries and no module identifier; they are counted as "
                             "distinct because their labels differ, which equal totals alone do not establish."
                             % (first, second))
    return builds, independence, identity, notes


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
            for other in [item[2] for item in args.module] + [args.library_match, args.imports]):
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

    groups = module_builds(args.module)
    by_label = modules_of(groups)
    modules = list(by_label.values())
    builds, independence, identity, notes = module_facts(groups)
    complete = sum(1 for item in modules if module_complete(item["summary"]))
    open_differences = {label: {"functions_compared": item["summary"]["object"]["compared"],
                                "identical_outside_relocations": item["summary"]["object"]["exact_outside_relocations"],
                                "byte_identical_in_the_link": item["summary"]["linked"]["exact"]}
                        for label, item in sorted(by_label.items()) if not module_complete(item["summary"])}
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
            "numerator": complete if modules else None,
            "denominator": None,
            "compared_with_open_differences": open_differences,
            "clean_builds_per_module": dict(sorted(builds.items())),
            "build_independence": dict(sorted(independence.items())),
            "module_identity": identity,
            "notes": notes,
            "how": "numerator: one per module label whose summaries agree and whose every function is identical to the "
                   "target outside its relocation sites with no member missing from its object or linked image; a module "
                   "whose builds agree but which falls short of that is listed in compared_with_open_differences with its "
                   "counts, not counted; module_identity: 'module identifier' when every summary carries one (a digest of "
                   "the module's scope, equal within a label and different between labels), else 'label', the identity "
                   "the caller declared; clean_builds_per_module: distinct summary files per module, one per clean build, "
                   "a file supplied twice through any path or link and a repeated build identifier being refused; "
                   "build_independence: 'distinct build identifiers' when every build of the module carries one, else "
                   "'unverified', because equal totals alone establish neither identity nor independence; denominator: "
                   "unknown, the number of the game's translation units in the shipped build is not established",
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
                        help="public summary of module_evidence.py, one file per clean build and one label per module "
                             "(repeatable); summaries without a label form one module")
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
            pairs.append((label or UNLABELLED, Path(path), load(path)))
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
