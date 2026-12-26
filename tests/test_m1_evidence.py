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
        for measure in ("compilation", "exact_function_match", "matching_code_bytes", "binary_identity", "regressions"):
            self.assertEqual(summary[measure]["status"], "untested", measure)
        self.assertEqual(summary["type_evidence"]["status"], "unknown")
        self.assertNotIn(str(tmp), json.dumps(report.public_summary()))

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
    def module_report(exact=True):
        """Return an invented module_evidence.py report: two functions, one data object."""
        def code(name, size, linked, padding):
            return {"name": name, "kind": "code", "size": size, "target": {"start": "00401000", "end": "00401000"},
                    "object": {"exact": linked, "equal_bytes": size, "masked_bytes": 4, "equal_unmasked_bytes": size - 4,
                               "compared_unmasked_bytes": size - 4, "exact_outside_masks": True, "relocations": 1},
                    "linked": {"exact": linked, "equal_bytes": size if linked else size - 5, "padded_length": padding,
                               "exact_with_padding": linked, "target_length": size, "first_difference": None}}
        rows = [code("f1", 10, True, 16), code("f2", 20, exact, 32),
                {"name": "s1", "kind": "data", "size": 8, "target": {"start": "00402000", "end": "00402008"}, "object": None,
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

    def test_conflicting_build_identity_is_rejected(self):
        image, _, baseline, _, mapsum = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            with self.assertRaises(Exception):
                m1_evidence.assemble({"sha256": "cd" * 32, "size": len(image)}, baseline, mapsum, None, exe, "rev1")


if __name__ == "__main__":
    unittest.main()
