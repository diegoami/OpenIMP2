import io
import json
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import evidence, m1_evidence, peinfo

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

    def test_conflicting_build_identity_is_rejected(self):
        image, _, baseline, _, mapsum = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            with self.assertRaises(Exception):
                m1_evidence.assemble({"sha256": "cd" * 32, "size": len(image)}, baseline, mapsum, None, exe, "rev1")


if __name__ == "__main__":
    unittest.main()
