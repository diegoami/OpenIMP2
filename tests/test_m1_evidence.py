import io
import json
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import evidence, ledger, m1_evidence, peinfo

DIGEST = "ab" * 32


def synthetic():
    image = synth.build_pe32()
    info = peinfo.summarize(io.BytesIO(image))
    baseline = {
        "program": {"sha256": DIGEST}, "ghidra": {"version": "12.2", "java": "25"},
        "configuration": {"pre_script": None}, "timeout_seconds": 20,
        "functions": {"internal": 10}, "outcomes": {"ok": 9, "timeout": 1, "error": 0},
        "bytes": {"eligible_body_bytes": 100}}
    coverage = {"parameters": {"cost": 3.0}, "function_discovery": {"jump_table_entries": 0},
                "name_attribution": {"0": {"entries": 12, "matched_entries": 5, "ambiguous_entries_with_several_symbols": 1,
                                           "by_object_group": {"game": {"symbols": 8, "matched": 4, "matched_fraction": 0.5}}},
                                     "16": {"matched_entries": 6}},
                "null_model": {"0": {"mean_matches": 1.0}}}
    return image, info, baseline, coverage, {"recognised": True}


class AssembleTests(unittest.TestCase):
    def test_records_validate_and_summary_has_every_measure(self):
        image, _, baseline, coverage, mapsum = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            report = m1_evidence.assemble({"sha256": DIGEST, "size": len(image)}, baseline, mapsum, coverage, exe, "rev1")
            report.write(Path(tmp) / "full.json")
            loaded = type(report).load(Path(tmp) / "full.json")
        self.assertEqual(loaded.to_dict(), report.to_dict())
        summary = report.summary()
        self.assertEqual(set(summary), set(__import__("tools.evidence", fromlist=["MEASURES"]).MEASURES))
        self.assertEqual(summary["decompiler_success"], {"status": "verified", "numerator": 9, "denominator": 10,
                                                        "fraction": 0.9})
        self.assertEqual(summary["function_discovery"]["numerator"], 100)
        self.assertEqual(summary["name_attribution"], {"status": "verified", "numerator": 5, "denominator": 12,
                                                      "fraction": 5 / 12})
        for measure in ("compilation", "exact_function_match", "matching_code_bytes", "file_classification", "library_code",
                        "binary_identity", "regressions"):
            self.assertEqual(summary[measure]["status"], "untested", measure)
        self.assertEqual(summary["type_evidence"]["status"], "unknown")
        self.assertNotIn(str(tmp), json.dumps(report.public_summary()))

    def test_a_classification_supplies_the_denominator_of_function_discovery(self):
        image, _, baseline, coverage, mapsum = synthetic()
        build = {"sha256": DIGEST, "size": len(image)}
        classes = {"headers.dos": 0x200, "code.ilt": 20, "code.function": 400, "code.pad-int3": 60, "code.pad-nop": 20,
                   "code.undiscovered": 12, "resource": 1024}
        summary = {"target": build, "function_listing": "supplied", "file_bytes": len(image), "bytes_by_class": classes,
                   "code_section": {"jump_table_bytes": 20, "function_bytes": 400, "padding_bytes": 80, "undiscovered_bytes": 12},
                   "memory_only": {"zero_initialized_bytes": 0}, "on_disk_only_bytes": 0,
                   "functions": {"overlap_pairs": 0, "jump_table_stubs": 3},
                   "checks": {"covers_file": True, "overlapping_body_bytes": 0}}
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            estimated = m1_evidence.assemble(build, baseline, mapsum, coverage, exe, "rev1")
            exact = m1_evidence.assemble(build, baseline, mapsum, coverage, exe, "rev1", classification=summary)
        self.assertEqual((estimated.summary()["function_discovery"]["denominator"], estimated.summary()["function_discovery"]["fraction"]),
                         (0x200, 100 / 0x200))
        record = exact.records["function_discovery"]
        self.assertEqual((record["numerator"], record["denominator"]), (400, {"count": 432, "unit": "bytes"}))
        self.assertIn("padding by the rules of classify.py", record["method"]["configuration"])
        self.assertIn("jump table: 3 stubs, 0 distinct targets; padding bytes: 80; unique body bytes: 400", record["detail"])

    def test_library_record_counts_located_bytes_over_the_code_section(self):
        build = {"sha256": DIGEST, "size": 1000}
        self.assertEqual(m1_evidence.library_record(build, None, None)["status"], "untested")
        library = {"target": build, "parameters": {"min_comparable": 8, "min_anchor": 6},
                   "total": {"units": 40, "unique": 12, "shared": 3, "ambiguous": 5, "unmatched": 15, "too_short": 5,
                             "nested": 2, "inside": 3, "image_bytes_located": 400},
                   "located_bytes_by_class": {"code.function": 300, "code.undiscovered": 100},
                   "versions": {"compared": 30, "identical": 25, "different": 5, "decisive": {"RTM:X.LIB": 4}, "both": 0, "undecidable": 1}}
        code = {"jump_table_bytes": 50, "function_bytes": 900, "padding_bytes": 50, "undiscovered_bytes": 100, "unclassified_bytes": 0}
        self.assertIn("No whole-file classification", m1_evidence.library_record(build, library, None)["detail"])
        record = evidence.validate(m1_evidence.library_record(build, library, {"target": build, "code_section": code}))
        self.assertEqual((record["status"], record["numerator"], record["denominator"]), ("verified", 400, {"count": 1100, "unit": "bytes"}))
        self.assertIn("15 library functions located (12 at one place, 3 shared by several names) out of 40 compared", record["detail"])
        self.assertIn("300 inside analyzed function bodies and 100 in undiscovered code", record["detail"])
        self.assertIn("holds exactly one version for 4: RTM:X.LIB 4", record["detail"])
        with self.assertRaises(evidence.EvidenceError):
            m1_evidence.library_record(build, dict(library, target={"sha256": "cd" * 32, "size": 1000}), None)

    def test_missing_artifacts_degrade_to_unknown(self):
        image, _, baseline, _, _ = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            report = m1_evidence.assemble({"sha256": DIGEST, "size": len(image)}, baseline, None, None, exe, "rev1")
            self.assertEqual(report.summary()["name_attribution"]["status"], "unknown")
            empty = m1_evidence.assemble({"sha256": DIGEST, "size": len(image)}, None, None, None, exe, "rev1")
            self.assertEqual(empty.summary()["decompiler_success"], {"status": "unknown", "numerator": None,
                                                                     "denominator": None, "fraction": None})

    def test_m3_records_follow_the_comparisons(self):
        build = {"sha256": DIGEST, "size": 100}
        untested = m1_evidence.m3_records(build, [])
        self.assertEqual([r["status"] for r in untested], ["untested"] * 3)
        exact = [{"exact": True, "target_length": 10, "equal_bytes": 10}, {"exact": True, "target_length": 4, "equal_bytes": 4}]
        records = [evidence.validate(r) for r in m1_evidence.m3_records(build, exact)]
        self.assertEqual([(r["measure"], r["status"], r["numerator"], r["denominator"]["count"]) for r in records],
                         [("compilation", "verified", 2, 2), ("exact_function_match", "verified", 2, 2),
                          ("matching_code_bytes", "verified", 14, 14)])
        failed = m1_evidence.m3_records(build, exact + [{"exact": False, "target_length": 10, "equal_bytes": 7}])
        self.assertEqual([(r["measure"], r["status"], r["numerator"]) for r in failed][1:],
                         [("exact_function_match", "failed", 2), ("matching_code_bytes", "failed", 21)])

    @staticmethod
    def module_report(exact=True, base=0x401000):
        """Return an invented module_evidence.py report: two functions, one data object, at target addresses from base."""
        def code(name, size, linked, padding):
            return {"name": name, "kind": "code", "size": size,
                    "target": {"start": "%08x" % base, "end": "%08x" % (base + 16)},
                    "object": {"exact": linked, "equal_bytes": size, "masked_bytes": 4, "equal_unmasked_bytes": size - 4,
                               "compared_unmasked_bytes": size - 4, "exact_outside_masks": True, "relocations": 1},
                    "linked": {"exact": linked, "equal_bytes": size if linked else size - 5, "padded_length": padding,
                               "exact_with_padding": linked, "target_length": size, "first_difference": None}}
        rows = [code("f1", 10, True, 16), code("f2", 20, exact, 32),
                {"name": "s1", "kind": "data", "size": 8, "target": {"start": "%08x" % (base + 0x1000), "end": "%08x" % (base + 0x1008)},
                 "object": None,
                 "linked": {"exact": True, "equal_bytes": 8, "masked_bytes": 0, "equal_unmasked_bytes": 8,
                            "compared_unmasked_bytes": 8, "exact_outside_masks": True}}]
        linked = {"compared": 2, "missing": 0, "exact": 2 if exact else 1, "exact_bytes": 30 if exact else 10,
                  "exact_with_padding": 2 if exact else 1, "exact_with_padding_bytes": 48 if exact else 16}
        return {"target": {"sha256": DIGEST, "size": 100}, "members": rows,
                "summary": {"functions": 2, "linked": linked, "gaps": {"compared": 0, "exact": 0, "exact_bytes": 0,
                                                                         "layout_differences": 0},
                            "object": {"compared": 2, "missing": 0, "raw_exact": 1, "exact_outside_relocations": 2,
                                       "bytes_compared": 22, "bytes_equal": 22, "relocation_bytes": 8},
                            "data": {"objects": 1, "missing": 0, "exact": 1, "exact_outside_relocations": 1,
                                     "bytes_compared": 8, "bytes_equal": 8, "relocation_bytes": 0}}}

    def test_module_records_keep_the_diagnostic_out_of_exact_credit(self):
        build = {"sha256": DIGEST, "size": 100}
        records = [evidence.validate(r) for r in m1_evidence.m4_records(build, [self.module_report(False)] * 2)]
        self.assertEqual([(r["measure"], r["status"], r["numerator"], r["denominator"]["count"]) for r in records],
                         [("compilation", "verified", 2, 2), ("exact_function_match", "failed", 1, 2),
                          ("matching_code_bytes", "failed", 25, 30), ("data_coverage", "verified", 1, 1)])
        self.assertIn("not exact credit", records[0]["detail"])
        self.assertIn("cannot match before the whole image is linked", records[1]["detail"])
        complete = m1_evidence.m4_records(build, [self.module_report(True)])
        self.assertEqual([(r["measure"], r["status"]) for r in complete][:3],
                         [("compilation", "verified"), ("exact_function_match", "verified"), ("matching_code_bytes", "verified")])
        disagree = m1_evidence.m4_records(build, [self.module_report(True), self.module_report(False)])
        self.assertEqual([(r["measure"], r["status"], r["numerator"]) for r in disagree], [("regressions", "failed", 1)])
        other = self.module_report()
        other["target"]["sha256"] = "cd" * 32
        with self.assertRaises(evidence.EvidenceError):
            m1_evidence.m4_records(build, [other])

    def test_several_modules_are_summed_and_stated_apart(self):
        build = {"sha256": DIGEST, "size": 100}
        complete, partial = self.module_report(True), self.module_report(False)
        self.assertEqual(m1_evidence.module_labels(["a.json", "b.json"]), [("", "a.json"), ("", "b.json")])
        self.assertEqual(m1_evidence.module_labels(["m=x/a.json", "n=y/b.json"]), [("m", "x/a.json"), ("n", "y/b.json")])
        with self.assertRaises(ValueError):
            m1_evidence.module_labels(["m=x/a.json", "b.json"])
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.json"
            report.write_text("{}", encoding="utf-8")
            for again in (report, Path(tmp) / "." / "report.json"):
                with self.assertRaises(ValueError):
                    m1_evidence.module_labels(["m=%s" % report, "m=%s" % again])
        far = self.module_report(True, 0x403000)                                     # another module: other addresses
        modules = [("first", partial), ("first", self.module_report(False)), ("second", far), ("second", self.module_report(True, 0x403000))]
        records = [evidence.validate(r) for r in m1_evidence.m4_records(build, modules)]
        # two builds of each module: every module is counted once, both are summed
        self.assertEqual([(r["measure"], r["status"], r["numerator"], r["denominator"]["count"]) for r in records],
                         [("compilation", "verified", 4, 4), ("exact_function_match", "failed", 3, 4),
                          ("matching_code_bytes", "failed", 55, 60), ("data_coverage", "verified", 2, 2)])
        self.assertIn("2 modules", records[0]["scope"])
        self.assertIn("first: 1 of 2 exact", records[1]["detail"])
        self.assertIn("second: 2 of 2 exact", records[1]["detail"])
        self.assertIn("second: 1 byte-exact", records[3]["detail"])
        one = m1_evidence.m4_records(build, [("only", complete), ("only", self.module_report(True))])
        self.assertEqual([(r["measure"], r["numerator"], r["denominator"]["count"]) for r in one][:2],
                         [("compilation", 2, 2), ("exact_function_match", 2, 2)])
        self.assertIn("1 module", one[0]["scope"])
        # the clean builds of one module that disagree stop the module records for all of them
        disagree = m1_evidence.m4_records(build, [("first", complete), ("first", partial), ("second", far)])
        self.assertEqual([(r["measure"], r["status"], r["numerator"]) for r in disagree], [("regressions", "failed", 1)])
        self.assertIn("first", disagree[0]["detail"])

    def test_a_module_or_a_build_is_never_counted_twice(self):
        build = {"sha256": DIGEST, "size": 100}

        def built(module_at, linked, exact=True):
            """A report placed by its scope (target addresses) and identified by its linked image."""
            value = self.module_report(exact, module_at)
            value["build"] = {"sha256": linked * 32, "size": 20}
            return value

        here, there = 0x401000, 0x403000
        modules = m1_evidence.m4_records(build, [("one", built(here, "a")), ("one", built(here, "b")),
                                                 ("two", built(there, "a"))])
        self.assertIn("2 modules", modules[0]["scope"])            # one linked image may hold two modules
        for repeated, message in (([("one", built(here, "a")), ("two", built(here, "b"))], "counted twice"),
                                  ([("one", built(here, "a")), ("two", dict(built(here, "b"), identity={"module": "11" * 32}))], "counted twice"),
                                  ([("one", built(here, "a")), ("one", built(there, "b"))], "one label"),
                                  ([("one", built(here, "a")), ("one", built(here, "a"))], "supplied more than once")):
            with self.assertRaises(evidence.EvidenceError, msg=message) as caught:
                m1_evidence.m4_records(build, repeated)
            self.assertIn(message, str(caught.exception))
        self.assertEqual(len(m1_evidence.m4_records(build, [("one", built(here, "a")), ("one", built(here, "b"))])), 4)

    def test_a_disagreeing_module_replaces_the_ledger_regression_record(self):
        image, _, baseline, coverage, mapsum = synthetic()
        target = {"sha256": DIGEST, "size": len(image)}
        def ledger_with(revision):
            value = ledger.Ledger(target, revision, [(0, len(image), "file")])
            value.add(0, 16, "code", "authored", "exact", "f1")
            return value
        same, later = ledger_with("rev0"), ledger_with("rev1")
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            report = m1_evidence.assemble(target, baseline, mapsum, coverage, exe, "rev1", None, [],
                                          [("m", self.module_report(True)), ("m", self.module_report(False))], (same, later))
            self.assertEqual((report.records["regressions"]["status"], report.summary()["compilation"]["status"]),
                             ("failed", "untested"))
            quiet = m1_evidence.assemble(target, baseline, mapsum, coverage, exe, "rev1", None, [],
                                         [("m", self.module_report(True)), ("m", self.module_report(True))], (same, later))
            self.assertEqual((quiet.records["regressions"]["status"], quiet.records["exact_function_match"]["numerator"]),
                             ("verified", 2))

    def test_regression_record_counts_exact_bytes_lost(self):
        build, target = {"sha256": DIGEST, "size": 1000}, {"sha256": "ef" * 32, "size": 1000}
        def ledger_with(ranges):
            value = ledger.Ledger(target, "rev", [(0, 1000, "file")])
            for start, end, label in ranges:
                value.add(start, end, "code", "authored", "exact", label)
            return value
        before = ledger_with([(0, 100, "f1"), (200, 300, "f2")])
        record = evidence.validate(m1_evidence.regression_record(build, before, ledger_with([(0, 60, "f1"), (400, 500, "new")])))
        self.assertEqual((record["status"], record["numerator"], record["denominator"]), ("failed", 140, {"count": 200, "unit": "bytes"}))
        kept = m1_evidence.regression_record(build, before, ledger_with([(0, 100, "renamed"), (200, 300, "f2")]))
        self.assertEqual((kept["status"], kept["numerator"]), ("verified", 0))
        empty = m1_evidence.regression_record(build, ledger_with([]), before)
        self.assertEqual((empty["status"], empty["numerator"]), ("unknown", None))
        # a status lowered on declaration is reported, not counted as a regression
        after = ledger_with([(0, 60, "f1"), (200, 300, "f2")])
        after.declare("f1", "exact", "approximate", "the range was never compared", [(60, 100)])
        record = m1_evidence.regression_record(build, before, after)
        self.assertEqual((record["status"], record["numerator"], record["detail"]),
                         ("verified", 0, "no exact range lost coverage; 40 bytes under 1 labels were reclassified deliberately"))

    def test_classification_record_needs_a_complete_partition_of_the_same_build(self):
        build = {"sha256": DIGEST, "size": 1000}
        self.assertEqual(m1_evidence.classification_record(build, None)["status"], "untested")
        self.assertIn("listing", m1_evidence.classification_record(
            build, {"target": build, "function_listing": "missing"})["detail"])
        classes = {"headers.dos": 100, "code.ilt": 10, "code.function": 500, "code.pad-int3": 100, "code.undiscovered": 20,
                   "data.rdata": 200, "data.imports": 30, "resource": 30, "reloc": 10}
        summary = {"target": build, "function_listing": "supplied", "file_bytes": 1000, "bytes_by_class": classes,
                   "code_section": {"jump_table_bytes": 10, "function_bytes": 500, "padding_bytes": 100, "undiscovered_bytes": 20},
                   "memory_only": {"zero_initialized_bytes": 500}, "on_disk_only_bytes": 100, "functions": {"overlap_pairs": 2},
                   "checks": {"covers_file": True, "overlapping_body_bytes": 8}}
        record = evidence.validate(m1_evidence.classification_record(build, summary))
        self.assertEqual((record["status"], record["numerator"], record["denominator"]), ("verified", 1000, {"count": 1000, "unit": "bytes"}))
        self.assertIn("Zero-initialized memory beyond the file: 500 bytes", record["detail"])
        self.assertIn("Function bodies overlapping: 2 pairs, 8 bytes", record["detail"])
        self.assertNotIn("verified", m1_evidence.classification_record(build, {**summary, "bytes_by_class": {**classes, "unknown": 1}})["status"])
        self.assertEqual(m1_evidence.classification_record(build, {**summary, "file_bytes": 999})["status"], "failed")
        with self.assertRaises(evidence.EvidenceError):
            m1_evidence.classification_record(build, {**summary, "target": {"sha256": "cd" * 32, "size": 1000}})

    def test_conflicting_build_identity_is_rejected(self):
        image, _, baseline, _, mapsum = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            with self.assertRaises(Exception):
                m1_evidence.assemble({"sha256": "cd" * 32, "size": len(image)}, baseline, mapsum, None, exe, "rev1")


if __name__ == "__main__":
    unittest.main()
