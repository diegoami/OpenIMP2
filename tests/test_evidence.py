import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from tools import build_fixture, compare_bytes, evidence, toy_evidence

TOOLS = Path(__file__).resolve().parents[1] / "tools"
DIGEST = "ab" * 32
BUILD = {"sha256": DIGEST, "size": 1000}
OTHER = {"sha256": "cd" * 32, "size": 1000}
METHOD = {"tool": "synthetic", "tool_version": "1", "reference": ".local/synthetic"}


def good(status="verified", **changes):
    value = evidence.record(BUILD, "name_attribution", status, method=dict(METHOD), scope="synthetic functions",
                            denominator={"count": 4, "unit": "functions"}, numerator=3, confidence="high",
                            limitations=["Synthetic fixture."])
    if status == "failed":
        value["detail"] = "one function missing"
    value.update(changes)
    return value


class ValidationTests(unittest.TestCase):
    def test_valid_records_pass(self):
        self.assertEqual(evidence.validate(good())["status"], "verified")
        self.assertEqual(evidence.fraction(good()), 0.75)
        self.assertEqual(evidence.fraction(good(status="failed")), 0.75)
        unknown = evidence.record(BUILD, "type_evidence", "unknown", scope="none", detail="no type data")
        self.assertEqual(evidence.validate(unknown)["status"], "unknown")
        self.assertIsNone(evidence.fraction(unknown))

    def test_impossible_counts_are_rejected(self):
        cases = {"numerator": 5, "denominator": {"count": -1, "unit": "functions"},
                 "numerator": -1, "numerator": 1.5, "denominator": 0}
        for field, bad in cases.items():
            with self.assertRaises(evidence.EvidenceError, msg=(field, bad)):
                evidence.validate(good(**{field: bad}))

    def test_zero_denominator_is_never_verified_or_zero_percent(self):
        with self.assertRaises(evidence.EvidenceError):
            evidence.validate(good(numerator=0, denominator={"count": 0, "unit": "functions"}))
        zero = evidence.record(BUILD, "name_attribution", "unknown", scope="no map", method=dict(METHOD),
                               denominator={"count": 0, "unit": "functions"}, detail="the map is absent")
        self.assertIsNone(evidence.fraction(evidence.validate(zero)))

    def test_unsupported_claims_are_rejected(self):
        broken = [good(method={"tool": "", "tool_version": "1", "reference": "x"}),
                  good(method={"tool": "t", "tool_version": "", "reference": "x"}),
                  good(method={"tool": "t", "tool_version": "1", "reference": ""}),
                  good(confidence="none"), good(limitations=[]), good(status="failed", detail=None),
                  good(status="unknown", numerator=3), good(status="unknown", numerator=None, detail=None),
                  good(status="untested", numerator=None), good(denominator=None), good(numerator=None)]
        for value in broken:
            with self.assertRaises(evidence.EvidenceError, msg=value.get("status")):
                evidence.validate(value)

    def test_structure_is_checked(self):
        for value in (good(build={"sha256": "zz", "size": 1}), good(build=dict(BUILD, extra=1)), good(measure="fun"),
                      good(status="probably"), good(schema="other"), good(confidence="sure"), good(scope=""),
                      {"schema": evidence.SCHEMA}, good(unknown_field=1)):
            with self.assertRaises(evidence.EvidenceError, msg=str(value)[:60]):
                evidence.validate(value)

    def test_report_rejects_conflicting_build_and_round_trips(self):
        report = evidence.Report(BUILD, revision="abc")
        report.add(good())
        with self.assertRaises(evidence.EvidenceError):
            report.add(good(build=OTHER))
        summary = report.summary()
        self.assertEqual(summary["name_attribution"], {"status": "verified", "numerator": 3, "denominator": 4,
                                                       "fraction": 0.75})
        self.assertEqual(summary["compilation"], {"status": "untested", "numerator": None, "denominator": None,
                                                  "fraction": None})
        self.assertEqual(set(summary), set(evidence.MEASURES))
        self.assertEqual(evidence.Report.from_dict(report.to_dict()).to_dict(), report.to_dict())
        public = report.public_summary()
        self.assertNotIn(".local", json.dumps(public))

    def test_report_load_rejects_conflicting_records_for_one_measure(self):
        """R8: two records of one measure that differ make the report invalid in either order; identical repeats are one record."""
        report = evidence.Report(BUILD, revision="abc")
        report.add(good())
        data = report.to_dict()
        failed = good(status="failed")
        for records in ([good(), failed], [failed, good()], [good(), good(build=OTHER)], [good(), good(numerator=2)],
                        [good(), good(confidence="low")]):
            with self.assertRaises(evidence.EvidenceError, msg=str(records[1])[:60]) as caught:
                evidence.Report.from_dict(dict(data, records=records))
            self.assertIn("name_attribution", str(caught.exception))
        twice = evidence.Report.from_dict(dict(data, records=[good(), good(), good()]))
        self.assertEqual(twice.to_dict(), report.to_dict())              # one record, the first
        self.assertEqual(twice.summary()["name_attribution"]["status"], "verified")
        several = evidence.Report(BUILD, revision="abc")
        several.add(good())
        several.add(evidence.record(BUILD, "compilation", "untested", scope="none"))
        several.add(evidence.record(BUILD, "type_evidence", "unknown", scope="none", detail="no type data"))
        self.assertEqual(evidence.Report.from_dict(several.to_dict()).to_dict(), several.to_dict())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.json"
            several.write(path)
            self.assertEqual(evidence.Report.load(path).to_dict(), several.to_dict())
            path.write_text(json.dumps(dict(several.to_dict(), records=[good(), failed, good()])), encoding="utf-8")
            with self.assertRaises(evidence.EvidenceError):
                evidence.Report.load(path)

    def test_report_load_rejects_malformed_reports(self):
        data = evidence.Report(BUILD, revision="abc").to_dict()
        for broken in ({"records": []}, dict(data, schema="other"), dict(data, records={"a": 1}), dict(data, records=[good(), "text"]),
                       dict(data, build={"sha256": "zz", "size": 1}), dict(data, revision=7)):
            with self.assertRaises(evidence.EvidenceError, msg=str(broken)[:70]):
                evidence.Report.from_dict(broken)


class CompareBytesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.base = bytes(range(256)) * 40 + b"END"
        self.reference = self.write("reference.bin", self.base)

    def write(self, name, data):
        path = self.dir / name
        path.write_bytes(data)
        return path

    def test_raw_comparison_detects_every_change(self):
        same, runs = compare_bytes.compare(self.reference, self.write("same.bin", self.base))
        self.assertTrue(same["identical"])
        self.assertEqual((same["differing_bytes"], runs, same["comparison"]), (0, [], "raw"))
        changed = self.base[:1000] + b"\x7f" + self.base[1001:]
        report, runs = compare_bytes.compare(self.reference, self.write("changed.bin", changed))
        self.assertEqual((report["identical"], report["differing_bytes"], runs, report["first_difference"]),
                         (False, 1, [(1000, 1001)], 1000))
        shifted = self.base[:500] + b"\x00" + self.base[500:]
        report, _ = compare_bytes.compare(self.reference, self.write("shifted.bin", shifted))
        self.assertEqual((report["same_length"], report["first_difference"]), (False, 500))
        self.assertEqual(report["last_difference"], len(shifted) - 1)
        truncated = self.base[:-3]
        report, _ = compare_bytes.compare(self.reference, self.write("truncated.bin", truncated))
        self.assertEqual((report["same_length"], report["differing_bytes"], report["last_difference"]),
                         (False, 3, len(self.base) - 1))
        extended = self.base + b"EXTRA"
        report, _ = compare_bytes.compare(self.reference, self.write("extended.bin", extended))
        self.assertEqual((report["same_length"], report["differing_bytes"], report["compared_bytes"]),
                         (False, 5, len(extended)))

    def test_normalization_is_separate_from_raw_identity(self):
        first = self.write("one.exe", synth_exe(0x20000000))
        second = self.write("two.exe", synth_exe(0x20000001))
        raw, _ = compare_bytes.compare(first, second)
        normalized, _ = compare_bytes.compare(first, second, "pe-timestamp")
        self.assertFalse(raw["identical"])
        self.assertTrue(normalized["identical"])
        self.assertEqual(normalized["comparison"], "normalized:pe-timestamp")
        self.assertNotEqual(raw["identical"], normalized["identical"])
        with self.assertRaises(ValueError):
            compare_bytes.compare(first, self.reference, "pe-timestamp")

    def link(self, kind, name, target):
        """Create a symlink or hard link, or return None where the filesystem does not allow it."""
        path = self.dir / name
        try:
            (getattr(os, "symlink") if kind == "symlink" else os.link)(target, path)
        except (OSError, NotImplementedError, AttributeError):
            return None
        return path

    def test_report_path_may_not_name_an_input(self):
        """The report is refused while its path is an input, through a relative alias or a file link."""
        candidate = self.write("candidate.bin", b"x" + self.base[1:])
        before = (self.reference.read_bytes(), candidate.read_bytes())
        aliases = [self.reference, candidate, Path("reference.bin"), Path("reports/../candidate.bin")]
        links = [self.link(kind, "%s-%s" % (kind, target.name), target)
                 for target in (self.reference, candidate) for kind in ("symlink", "hardlink")]
        aliases += [link for link in links if link is not None]
        for alias in aliases:
            result = subprocess.run([sys.executable, str(TOOLS / "compare_bytes.py"), str(self.reference),
                                     str(candidate), "--out", str(alias)], cwd=self.dir, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2, (alias, result.stderr))
            self.assertEqual((self.reference.read_bytes(), candidate.read_bytes()), before, alias)
            self.assertNotIn("runs", result.stdout)
        self.assertGreaterEqual(len([link for link in links if link is not None]), 1, "no filesystem link could be made")
        report = self.dir / "reports" / "report.json"
        result = subprocess.run([sys.executable, str(TOOLS / "compare_bytes.py"), str(self.reference),
                                 str(candidate), "--out", str(report)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(report.read_text())["runs"], [[0, 1]])

    def test_unmatched_bytes_count_as_differences(self):
        """Every position beyond the shorter input differs, whatever the longer file holds there."""
        short, longer = self.write("short.bin", b"A"), self.write("longer.bin", b"A\0\0")
        for reference, candidate in ((short, longer), (longer, short)):
            report, runs = compare_bytes.compare(reference, candidate)
            self.assertEqual((report["identical"], report["differing_bytes"], runs, report["first_difference"],
                              report["last_difference"], report["differing_runs"], report["compared_bytes"]),
                             (False, 2, [(1, 3)], 1, 2, 1, 3), (reference, candidate))
            result = subprocess.run([sys.executable, str(TOOLS / "compare_bytes.py"), str(reference), str(candidate)],
                                    capture_output=True, text=True)
            self.assertEqual((result.returncode, json.loads(result.stdout)["differing_bytes"]), (1, 2))
        empty = self.write("empty.bin", b"")
        report, runs = compare_bytes.compare(empty, longer)
        self.assertEqual((report["identical"], report["differing_bytes"], runs), (False, 3, [(0, 3)]))
        report, runs = compare_bytes.compare(longer, empty)
        self.assertEqual((report["differing_bytes"], runs), (3, [(0, 3)]))
        report, _ = compare_bytes.compare(empty, self.write("also-empty.bin", b""))
        self.assertTrue(report["identical"])
        # a run that crosses the read buffer boundary and continues into the unmatched tail
        size = compare_bytes.CHUNK
        reference = self.write("buffered.bin", bytes(size + 100))
        changed = bytes(size - 10) + b"\xff" * 110 + b"\0" * 50
        report, runs = compare_bytes.compare(reference, self.write("crossing.bin", changed))
        self.assertEqual((report["differing_bytes"], runs, report["last_difference"]), (160, [(size - 10, size + 150)], size + 149))
        report, runs = compare_bytes.compare(self.write("crossing.bin", changed), reference)
        self.assertEqual((report["differing_bytes"], runs), (160, [(size - 10, size + 150)]))

    def test_cli_exit_codes(self):
        result = subprocess.run([sys.executable, str(TOOLS / "compare_bytes.py"), str(self.reference),
                                 str(self.write("copy.bin", self.base))], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        differ = subprocess.run([sys.executable, str(TOOLS / "compare_bytes.py"), str(self.reference),
                                 str(self.write("diff.bin", b"x" + self.base[1:]))], capture_output=True, text=True)
        self.assertEqual((differ.returncode, json.loads(differ.stdout)["differing_bytes"]), (1, 1))
        missing = subprocess.run([sys.executable, str(TOOLS / "compare_bytes.py"), str(self.reference),
                                  str(self.dir / "absent.bin")], capture_output=True, text=True)
        self.assertEqual((missing.returncode, str(self.dir) in missing.stderr), (3, False))


def synth_exe(timestamp):
    """A minimal invented PE32 image whose only difference is the TimeDateStamp field."""
    from tests import synth
    return synth.build_pe32(timestamp=timestamp)


class ToyEvidenceTests(unittest.TestCase):
    def test_toy_report_never_credits_names_as_compilation_or_identity(self):
        compiler = shutil.which("gcc")
        if not compiler:
            self.skipTest("no C compiler available")
        with tempfile.TemporaryDirectory() as tmp:
            full, names, different = toy_evidence.run(tmp, compiler)
        summary = names.summary()
        self.assertEqual(summary["name_attribution"]["status"], "verified")
        self.assertEqual(summary["name_attribution"]["fraction"], 1.0)
        for measure in ("compilation", "binary_identity", "exact_function_match", "decompiler_success"):
            self.assertEqual(summary[measure], {"status": "untested", "numerator": None, "denominator": None,
                                                "fraction": None}, measure)
        full_summary = full.summary()
        self.assertEqual(full_summary["binary_identity"]["status"], "verified")
        self.assertEqual(full_summary["binary_identity"]["fraction"], 1.0)
        self.assertEqual((different["status"], different["subject"]["sha256"] != full.build["sha256"]),
                         ("failed", True))
        self.assertLess(different["numerator"], different["denominator"]["count"])
        self.assertEqual(full_summary["exact_function_match"]["status"], "untested")
        self.assertEqual(json.loads(json.dumps(full.to_dict())), full.to_dict())


class BuildFixtureTests(unittest.TestCase):
    def test_manifest_records_inputs_and_output(self):
        compiler = shutil.which("gcc")
        if not compiler:
            self.skipTest("no C compiler available")
        with tempfile.TemporaryDirectory() as tmp:
            first = build_fixture.build(Path(tmp) / "one", compiler)
            second = build_fixture.build(Path(tmp) / "two", compiler)
        self.assertEqual(first["output"], second["output"])
        self.assertEqual(len(first["sources"]), 3)
        self.assertTrue(all(item["sha256"] and item["object_sha256"] for item in first["sources"]))
        self.assertNotIn(str(tmp), json.dumps(first))


if __name__ == "__main__":
    unittest.main()
