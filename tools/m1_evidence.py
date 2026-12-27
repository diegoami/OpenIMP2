"""Assemble the M1 evidence records for one build from private measurement artifacts.

Every record is validated by tools/evidence.py before it is written, so impossible
counts, conflicting build identities and unsupported claims stop the assembly. The
console prints the public summary only: build identity, revision and one status line
per measure. Method references (private paths) stay in the full report under --out.

Exit codes: 0 written, 2 usage error or inconsistent evidence.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

try:
    from tools import evidence, ledger, peinfo
except ImportError:  # run as a script from any working directory
    import evidence
    import ledger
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


def module_labels(items):
    """Return [(label, path)] for --module items of the form [LABEL=]PATH.

    The clean builds of one module share a label. Without labels every item is one build of
    a single module; a mixture of labelled and unlabelled items is a usage error, because
    an unlabelled build could then be counted as a module of its own. One file is one build:
    a report supplied twice, through any path or link, is a usage error.
    """
    labelled = ["=" in item for item in items]
    if any(labelled) and not all(labelled):
        raise ValueError("Label every --module (LABEL=PATH) or none.")
    pairs = [(item.rpartition("=")[0], item.rpartition("=")[2]) if labelled[0] else ("", item) for item in items]
    seen = {}
    for _, path in pairs:
        try:
            stat = os.stat(path)
            key = ("file", stat.st_dev, stat.st_ino) if stat.st_ino else ("path", os.path.normcase(os.path.abspath(path)))
        except OSError:
            key = ("path", os.path.normcase(os.path.abspath(path)))
        if key in seen:
            raise ValueError("The module report %s is supplied more than once; one file is one build." % path)
        seen[key] = path
    return pairs


def labelled(modules):
    """Return [(label, report)]; a bare report is a build of one unlabelled module."""
    return [item if isinstance(item, tuple) else ("", item) for item in modules]


def scope_of(report):
    """Return (identifier, footprint) of the module a report describes.

    The identifier is the one tools/module_evidence.py writes, or None. The footprint is a
    digest of the kinds, target entries and sizes of the members, never of their names, so it
    is there for every report. Two reports describe one module when their identifiers are
    equal, or, when one carries none, when their footprints are equal.
    """
    identity = report.get("identity")
    identifier = identity.get("module") if isinstance(identity, dict) else None
    lines = sorted("%s:%x:%d" % (row["kind"], int(str(row["target"]["start"]), 16), row["size"]) for row in report["members"])
    return identifier, hashlib.sha256("\n".join(lines).encode("ascii")).hexdigest()


def same_scope(first, second):
    if first[0] and second[0]:
        return first[0] == second[0]
    return first[1] == second[1]


def m4_records(build, modules):
    """Return module-level records from module_evidence.py reports of the clean builds.

    `modules` is a list of (label, report) or of bare reports (one unlabelled module). All
    reports must describe the compared target.
    A module is identified by the scope it covers and may be counted once: the same scope
    under two labels is an error. A linked image identifies a build; the same build is
    supplied once per module, and the reports of one label must describe one module.
    The linked comparisons of the builds of one label must agree; otherwise a failed
    regressions record is returned instead of the module records. Every module record then
    sums all modules, and its detail states each module apart; the clean builds of one
    module are counted once. The object-file diagnostic (identical outside relocations) is
    reported in the detail and never as exact credit.
    """
    method = {"tool": "module_evidence.py", "tool_version": "1", "reference": "module evidence reports",
              "configuration": "object file: relocation sites masked (diagnostic); linked image: raw comparison"}
    groups, order, scopes, builds = {}, [], {}, {}
    for label, report in labelled(modules):
        if report["target"]["sha256"] != build["sha256"]:
            raise evidence.EvidenceError("A module report was measured on a different executable.")
        name = label or "module"
        scope = scope_of(report)
        for other_scope, other_name in scopes.items():
            if same_scope(scope, other_scope) and other_name != name:
                raise evidence.EvidenceError("Modules %s and %s cover the same scope: one module counted twice."
                                             % (other_name, name))
        if any(not same_scope(scope, scope_of(other)) for other in groups.get(name, [])):
            raise evidence.EvidenceError("The reports of module %s cover different scopes: one label, two modules." % name)
        scopes[scope] = name
        linked = report.get("build")
        if linked and linked.get("sha256"):
            if (name, linked["sha256"]) in builds:
                raise evidence.EvidenceError("The build %s is supplied more than once for module %s; one build is one build, "
                                             "not two." % (linked["sha256"], name))
            builds[(name, linked["sha256"])] = report
        if name not in groups:
            groups[name] = []
            order.append(name)
        groups[name].append(report)
    parts = []
    for name in order:
        reports = groups[name]
        summary = reports[0]["summary"]
        if len({json.dumps(report["summary"], sort_keys=True) for report in reports}) != 1:
            return [evidence.record(build, "regressions", "failed", method=method, scope="clean builds of one module",
                                    denominator={"count": summary["functions"], "unit": "functions"},
                                    numerator=abs(reports[0]["summary"]["linked"]["exact"] - reports[-1]["summary"]["linked"]["exact"]),
                                    detail="The clean builds of %s do not produce the same linked comparisons." % name,
                                    confidence="high", limitations=["Only the linked exact counts are compared."])]
        parts.append((name, summary, reports[0]["members"]))
    count = len(parts)
    word = "modules" if count > 1 else "module"
    obj = [part[1]["object"] for part in parts]
    linked = [part[1]["linked"] for part in parts]
    data = [part[1]["data"] for part in parts if part[1]["data"]]
    total = lambda values: sum(values)  # noqa: E731
    compilation_detail = "; ".join(
        "%s: %d of %d compiled functions identical outside their relocation sites (%d of %d compared bytes over %d "
        "relocation sites)" % (name, part[1]["object"]["exact_outside_relocations"], part[1]["object"]["compared"],
                               part[1]["object"]["bytes_equal"], part[1]["object"]["bytes_compared"],
                               part[1]["object"]["relocation_bytes"] // 4) for name, part in zip((p[0] for p in parts), parts))
    exact, compared = total(item["exact"] for item in linked), total(item["compared"] for item in linked)
    exact_detail = "; ".join("%s: %d of %d exact" % (part[0], item["exact"], item["compared"]) for part, item in zip(parts, linked))
    if exact != compared:
        exact_detail = ("%d of %d functions contain addresses the linker fills in (vtable addresses, call targets); they "
                        "cannot match before the whole image is linked at the original addresses. %d functions are exact "
                        "including their NOP padding (%d bytes). Per module: %s." % (
                            compared - exact, compared, total(item["exact_with_padding"] for item in linked),
                            total(item["exact_with_padding_bytes"] for item in linked), exact_detail))
    else:
        exact_detail = "All compared functions are exact; %d including their NOP padding (%d bytes). Per module: %s." % (
            total(item["exact_with_padding"] for item in linked), total(item["exact_with_padding_bytes"] for item in linked),
            exact_detail)
    equal = sum(row["linked"]["equal_bytes"] for name, _, members in parts for row in members
                if row["kind"] == "code" and row["linked"])
    sizes = sum(row["size"] for name, _, members in parts for row in members if row["kind"] == "code")
    records = [
        evidence.record(build, "compilation", "verified", method=method,
                        scope="functions of %d %s compiled with the reference toolchain, one object per module" % (count, word),
                        denominator={"count": total(item["functions"] for item in (p[1] for p in parts)), "unit": "functions"},
                        numerator=total(item["compared"] for item in obj), confidence="high",
                        detail=compilation_detail + "; a diagnostic that is not exact credit",
                        limitations=["Identical outside relocations does not mean the linked function will match.",
                                     "Member types are reconstructed from observed code; they are not recovered from debug information."]),
        evidence.record(build, "exact_function_match", "verified" if exact == compared else "failed",
                        method=method, scope="functions of %d %s compared in the linked images of the clean builds" % (count, word),
                        denominator={"count": compared, "unit": "functions"}, numerator=exact,
                        detail=exact_detail, confidence="high",
                        limitations=["Exact means raw byte equality of the function's target range.",
                                     "INT3 filler between functions and all link-dependent bytes are outside the match."]),
        evidence.record(build, "matching_code_bytes", "verified" if equal == sizes else "failed", method=method,
                        scope="bytes of the target ranges of the functions of %d %s" % (count, word),
                        denominator={"count": sizes, "unit": "bytes"}, numerator=equal, confidence="high",
                        detail="equal bytes include those inside functions that are not exact",
                        limitations=["Bytes inside link-dependent addresses count only when they happen to be equal."])]
    if data:
        records.append(evidence.record(
            build, "data_coverage", "verified", method=method,
            scope="data objects owned by %d %s (runtime-class records, vtables, string literals)" % (count, word),
            denominator={"count": total(item["objects"] for item in data), "unit": "data objects"},
            numerator=total(item["objects"] - item["missing"] for item in data),
            detail="; ".join("%s: %d byte-exact; %d exact outside their pointer fields (%d of %d compared bytes); the rest "
                             "are present with every entry a link-dependent address" % (
                                 part[0], part[1]["data"]["exact"], part[1]["data"]["exact_outside_relocations"],
                                 part[1]["data"]["bytes_equal"], part[1]["data"]["bytes_compared"])
                             for part in parts if part[1]["data"]),
            confidence="medium",
            limitations=["Whole-program data coverage is not measured.",
                         "Pointer fields are compared only structurally; their values depend on the final link."]))
    return records


def classification_record(build, classification):
    """Return the record of the whole-file classification from a classify.py summary.

    Verified when the intervals cover the file and every byte has a class. Without a
    summary the record is untested; with a summary that lacks the function listing it
    needs, unknown.
    """
    method = {"tool": "classify.py", "tool_version": "1", "reference": "whole-file classification summary"}
    scope = "bytes of the executable file, each assigned to exactly one class by the image layout and the function listing"
    if not classification:
        return evidence.record(build, "file_classification", "untested", scope=scope,
                               method={"tool": "", "tool_version": "", "reference": ""})
    if classification.get("target") != build:
        raise evidence.EvidenceError("The classification was measured on a different executable.")
    if classification.get("function_listing") != "supplied":
        return evidence.record(build, "file_classification", "unknown", scope=scope, method=method,
                               detail="No function listing supplied: the bytes of the code section are not classified.")
    by_class, code, memory = classification["bytes_by_class"], classification["code_section"], classification["memory_only"]
    file_bytes, checks = classification["file_bytes"], classification["checks"]
    assigned = file_bytes - by_class.get("unknown", 0)
    complete = file_bytes == build["size"] and checks["covers_file"] and assigned == file_bytes
    return evidence.record(
        build, "file_classification", "verified" if complete else "failed", method=method, scope=scope,
        denominator={"count": file_bytes, "unit": "bytes"}, numerator=assigned, confidence="high",
        detail=("code section: %d jump-table bytes, %d in function bodies, %d padding, %d undiscovered; "
                "read-only and writable data %d; imports %d; resources %d; relocation records %d; headers %d; "
                "alignment fill %d; trailing bytes %d. Zero-initialized memory beyond the file: %d bytes. "
                "Function bodies overlapping: %d pairs, %d bytes." % (
                    code["jump_table_bytes"], code["function_bytes"], code["padding_bytes"], code["undiscovered_bytes"],
                    by_class.get("data.rdata", 0) + by_class.get("data.data", 0) + by_class.get("data.other", 0),
                    by_class.get("data.imports", 0), by_class.get("resource", 0), by_class.get("reloc", 0),
                    by_class.get("headers.dos", 0) + by_class.get("headers.pe", 0),
                    classification["on_disk_only_bytes"] - by_class.get("overlay", 0), by_class.get("overlay", 0),
                    memory["zero_initialized_bytes"], classification["functions"]["overlap_pairs"],
                    checks["overlapping_body_bytes"])),
        limitations=["A class says what a byte is in the file, not who produced it or whether a build reproduces it.",
                     "Function bodies are those the analyzer defined; code it did not define, and any data inside the "
                     "code section, is counted as undiscovered.",
                     "Padding is recognised by runs of NOP and INT3 bytes; an INT3 run shorter than the filler minimum "
                     "inside a stretch of code is counted as undiscovered.",
                     "Bytes that exist only in memory have no file offset; they are reported apart from the file bytes."])


def library_record(build, library, classification):
    """Return the record of library code located in the image, from a libmatch.py summary.

    The numerator is the number of code bytes that are functions of the libraries
    searched, equal to the library's bytes outside their relocation sites; the
    denominator is the size of the code section from the whole-file classification. It
    is a lower bound: functions too short to attribute are not counted.
    """
    method = {"tool": "libmatch.py", "tool_version": "1", "reference": "library match summary"}
    scope = "bytes of the code section that are functions of the static libraries searched, located by their bytes outside the relocation sites"
    if not library:
        return evidence.record(build, "library_code", "untested", scope=scope, method={"tool": "", "tool_version": "", "reference": ""})
    if library.get("target") != build:
        raise evidence.EvidenceError("The library match was measured on a different executable.")
    code = classification["code_section"] if classification and classification.get("target") == build else None
    if not code or library["total"]["units"] is None:
        return evidence.record(build, "library_code", "unknown", scope=scope, method=method,
                               detail="No whole-file classification of this executable supplied for the size of the code section.")
    total, by_class = library["total"], library.get("located_bytes_by_class", {})
    located = total["unique"] + total["shared"]
    detail = ("%d library functions located (%d at one place, %d shared by several names) out of %d compared: %d too short "
              "to attribute, %d ambiguous, %d found only inside other functions, %d not found; %d bytes located" % (
                  located, total["unique"], total["shared"], total["units"], total["too_short"], total["ambiguous"],
                  total.get("nested", 0) + total.get("inside", 0), total["unmatched"], total["image_bytes_located"]))
    if by_class:
        detail += ", of which %d inside analyzed function bodies and %d in undiscovered code" % (
            by_class.get("code.function", 0), by_class.get("code.undiscovered", 0))
    versions = library.get("versions")
    if versions and versions["different"]:
        detail += ". Of %d functions that differ between the library versions compared, the image holds exactly one " \
                  "version for %d: %s" % (versions["different"], sum(versions["decisive"].values()),
                                          ", ".join("%s %d" % (name, count) for name, count in sorted(versions["decisive"].items())) or "none")
    return evidence.record(
        build, "library_code", "verified", method=dict(method, configuration=json.dumps(library.get("parameters", {}), sort_keys=True)),
        scope=scope, denominator={"count": sum(code[key] for key in ("jump_table_bytes", "function_bytes", "padding_bytes",
                                                                     "undiscovered_bytes", "unclassified_bytes")),
                                  "unit": "bytes"},
        numerator=total["image_bytes_located"], confidence="medium", detail=detail,
        limitations=["A function is attributed only when at least the minimum number of its comparable bytes is equal and it "
                     "is found at one place; shorter and repeated functions stay unattributed, so the count is a lower bound.",
                     "Equality is outside the bytes the linker fills in; it is not exact credit and does not show the "
                     "link-dependent bytes are right.",
                     "Only the libraries supplied are searched; other libraries are not told from the game's own code.",
                     "Code the analyzer defined as part of a function is counted as inside function bodies even when the "
                     "library function is longer than that body."])


def regression_record(build, before, after):
    """Return the record of exact ranges lost between two ledger revisions of the target.

    Exact bytes whose lower status the new revision declares with a reason (a
    reclassification) are reported in the detail and never counted as a regression.
    """
    result = after.compare(before)
    lost = sum(high - low for item in result["regressions"] for low, high in item["bytes"])
    reclassified = sum(high - low for item in result["reclassified"] for low, high in item["bytes"])
    kept = sum(high - low for low, high in before.exact_cover())
    if not kept:
        return evidence.record(build, "regressions", "unknown", scope="exact ranges of the previous ledger revision",
                               method={"tool": "ledger.py", "tool_version": "1", "reference": "range ledgers of two revisions"},
                               detail="The previous revision has no exact range to lose.")
    return evidence.record(build, "regressions", "verified" if not lost else "failed",
                           method={"tool": "ledger.py", "tool_version": "1", "reference": "range ledgers of two revisions"},
                           scope="bytes exact in the previous ledger revision, re-checked in the current one",
                           denominator={"count": kept, "unit": "bytes"}, numerator=lost, confidence="high",
                           detail=("no exact range lost coverage" if not lost else "%d ranges lost exact coverage" % len(result["regressions"]))
                           + ("; %d bytes under %d labels were reclassified deliberately" % (reclassified, len(result["reclassified"]))
                              if reclassified else ""),
                           limitations=["A range dropped from both ledgers without re-check is not detected.",
                                        "A reclassification lowers a status on declaration; it is not a re-check of the bytes.",
                                        "The comparison is by range and label, not by re-running every check."])


def assemble(fingerprint, baseline, mapsum, coverage, exe, revision, review=None, compares=None, modules=None, ledger_pair=None,
             classification=None, library=None):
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
    table = coverage["function_discovery"]["jump_table_entries"] if coverage else 0
    if classification_record(build, classification)["status"] == "verified":
        # The classification partitions the code section exactly: its function bytes are unique bytes
        # (overlapping bodies counted once) and its padding follows stated rules.
        section_bytes = classification["code_section"]
        padding, denominator = section_bytes["padding_bytes"], section_bytes["jump_table_bytes"] + section_bytes["function_bytes"] + section_bytes["undiscovered_bytes"]
        bodies, how, limitation = section_bytes["function_bytes"], "padding by the rules of classify.py", (
            "Padding is recognised by runs of NOP and INT3 bytes; an INT3 run shorter than 16 bytes inside a "
            "stretch of code is counted as undiscovered, not as padding.")
    else:
        padding = padding_bytes(data, code, image["image_base"])
        denominator = code["virtual_size"] - padding
        bodies, how, limitation = baseline["bytes"]["eligible_body_bytes"] if baseline else None, "padding estimated", (
            "Padding is estimated from runs of NOP/INT3 of 8 bytes or more; overlapping bodies are counted twice.")
    report.add(evidence.record(
        build, "function_discovery", "verified" if baseline else "unknown",
        method={"tool": "run_baseline.py + coverage.py + classify.py", "tool_version": "1",
                "reference": "baseline, coverage and classification artifacts",
                "configuration": json.dumps(baseline.get("configuration", {}), sort_keys=True) + "; " + how,
                "runtime": runtime},
        scope="bytes of the code section outside padding (jump table, function bodies, undiscovered bytes), covered by discovered function bodies",
        denominator={"count": denominator, "unit": "bytes"} if baseline else None,
        numerator=bodies if baseline else None,
        detail="jump table: %s stubs, %d distinct targets; padding bytes: %d; unique body bytes: %s" % (
            classification["functions"]["jump_table_stubs"] if classification else "unknown count of", table, padding, bodies)
        if baseline else "no baseline artifact supplied",
        confidence="medium" if classification else "low",
        limitations=["Discovered functions are those the analyzer defined; unreferenced code it did not "
                     "define is outside every body and counted as undiscovered.", limitation]))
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
    report.add(evidence.record(build, "binary_identity", "untested", scope="whole file",
                               method={"tool": "", "tool_version": "", "reference": ""}))
    report.add(classification_record(build, classification))
    report.add(library_record(build, library, classification))
    if ledger_pair:
        report.add(regression_record(build, *ledger_pair))
    else:
        report.add(evidence.record(build, "regressions", "untested", scope="ledger comparisons",
                                   method={"tool": "", "tool_version": "", "reference": ""}))
    if not any(report_["summary"]["data"] for _, report_ in labelled(modules or [])):
        report.add(evidence.record(build, "data_coverage", "unknown", scope="data sections",
                                   method={"tool": "", "tool_version": "", "reference": ""},
                                   detail="No data layout has been recovered."))
    # last: a module whose clean builds disagree replaces the ledger's regression record
    for value in (m4_records(build, modules) if modules else m3_records(build, compares)):
        report.add(value)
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
    parser.add_argument("--module", action="append", default=[], metavar="[LABEL=]PATH",
                        help="module_evidence.py report of one clean build (repeatable); the clean builds of one module "
                             "share LABEL; replaces --m3-compare")
    parser.add_argument("--ledger-before", type=Path, help="ledger of the previous revision")
    parser.add_argument("--ledger-after", type=Path, help="ledger of the current revision")
    parser.add_argument("--classification", type=Path, help="public summary of classify.py for the same executable")
    parser.add_argument("--library-match", type=Path, help="public summary of libmatch.py for the same executable")
    parser.add_argument("--revision", required=True, help="source revision the records describe")
    args = parser.parse_args()
    if bool(args.ledger_before) != bool(args.ledger_after):
        parser.error("Give both ledgers or neither.")
    try:
        ledger_pair = None
        if args.ledger_before:
            ledger_pair = (ledger.Ledger.load(args.ledger_before), ledger.Ledger.load(args.ledger_after))
        report = assemble(load(args.fingerprint), load(args.baseline), load(args.mapsum), load(args.coverage),
                          args.exe, args.revision, load(args.review), [load(path) for path in args.m3_compare],
                          [(label, load(path)) for label, path in module_labels(args.module)], ledger_pair,
                          load(args.classification), load(args.library_match))
    except (OSError, KeyError, ValueError) as exc:
        parser.error(str(exc))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    report.write(args.out)
    print(json.dumps(report.public_summary(), indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
