import json
from pathlib import Path
import tempfile
import unittest

from tools import ledger as L

TARGET = {"sha256": "ab" * 32, "size": 1000}
REGIONS = [(0, 400, ".text"), (400, 1000, ".rdata")]


def build(revision, ranges):
    value = L.Ledger(TARGET, revision, REGIONS)
    for entry in ranges:
        value.add(*entry)
    return value


class LedgerTests(unittest.TestCase):
    def test_gaps_overlaps_and_aliases_are_reported(self):
        value = build("r1", [(0, 100, "code", "authored", "exact", "f1"),
                             (0, 100, "code", "authored", "exact", "f1_alias"),
                             (100, 160, "code", "authored", "approximate", "f2"),
                             (150, 170, "code", "library", "exact", "mfc1"),
                             (200, 260, "code", "runtime", "unresolved", "crt1"),
                             (500, 560, "data", "authored", "exact", "table")])
        summary = value.summary()
        self.assertEqual(summary["bytes_by_status"], {"approximate": 60, "exact": 280, "unresolved": 60})
        self.assertEqual((summary["covered_bytes"], summary["target_bytes"]), (290, 1000))
        self.assertEqual(value.gaps(), [(170, 200, ".text"), (260, 400, ".text"), (400, 500, ".rdata"),
                                        (560, 1000, ".rdata")])
        self.assertEqual((summary["gap_bytes"], summary["gaps"]), (710, 4))
        self.assertEqual((summary["overlaps"], summary["overlap_bytes"], summary["alias_groups"]), (2, 110, 1))
        self.assertEqual(value.exact_cover("f1"), [(0, 100)])
        # bytes, not ranges: the alias counts once and the overlap is not charged twice
        self.assertEqual(summary["unique_bytes_by_status"], {"exact": 180, "approximate": 60, "unresolved": 60})
        self.assertEqual(summary["exact_origins"], ["authored", "library"])

    def test_comparison_lists_regressions_and_gains(self):
        old = build("r0", [(0, 100, "code", "authored", "exact", "f1"), (300, 400, "code", "authored", "exact", "f1"),
                           (600, 640, "data", "authored", "exact", "gone")])
        new = build("r1", [(0, 100, "code", "authored", "exact", "f1"), (500, 560, "data", "authored", "exact", "new")])
        result = new.compare(old)
        self.assertEqual(result["regressions"], [{"label": "f1", "bytes": [(300, 400)]},
                                                 {"label": "gone", "bytes": [(600, 640)]}])
        self.assertEqual(result["gains"], [{"label": "new", "bytes": [(500, 560)]}])
        self.assertEqual(old.compare(old), {"revision": ["r0", "r0"], "regressions": [], "reclassified": [], "gains": []})
        renamed = build("r1", [(0, 100, "code", "authored", "exact", "renamed"), (600, 640, "data", "authored", "exact", "gone")])
        result = renamed.compare(old)  # same bytes under another label: neither a regression nor a gain
        self.assertEqual(result, {"revision": ["r0", "r1"], "regressions": [{"label": "f1", "bytes": [(300, 400)]}],
                                  "reclassified": [], "gains": []})
        regressed = build("r1", [(300, 400, "code", "authored", "approximate", "f1")]).compare(old)["regressions"]
        self.assertEqual(regressed, [{"label": "f1", "bytes": [(0, 100), (300, 400)]},
                                     {"label": "gone", "bytes": [(600, 640)]}])

    def test_declared_reclassification_is_not_a_regression(self):
        old = build("r0", [(0, 100, "stub", "linker", "exact", "table"), (200, 260, "code", "authored", "exact", "f1")])
        new = L.Ledger.from_dict(old.to_dict())
        new.revision = "r1"
        with self.assertRaises(L.LedgerError):
            new.reclassify("table", "exact", "nothing changes")
        new.reclassify("table", "approximate", "never compared with a build")
        new.declare("f1", "exact", "unresolved", "range was wrong", [(200, 210)])   # only part of it is declared
        for entry in new.ranges:
            if entry["label"] == "f1" and entry["start"] == 200:
                entry["status"] = "unresolved"
        self.assertEqual(new.ranges[0]["status"], "approximate")
        self.assertEqual(new.compare(old), {
            "revision": ["r0", "r1"],
            "regressions": [{"label": "f1", "bytes": [(210, 260)]}],
            "reclassified": [{"label": "f1", "bytes": [(200, 210)]}, {"label": "table", "bytes": [(0, 100)]}], "gains": []})
        self.assertEqual(new.summary()["reclassifications"], 2)
        loaded = L.Ledger.from_dict(json.loads(json.dumps(new.to_dict())))
        self.assertEqual(loaded.reclassifications, new.reclassifications)
        self.assertEqual(loaded.compare(old)["reclassified"], new.compare(old)["reclassified"])
        with self.assertRaises(L.LedgerError):
            new.declare("f2", "exact", "unresolved", "", [(0, 10)])

    def test_round_trip_and_validation(self):
        value = build("r1", [(0, 100, "code", "authored", "exact", "f1", ".local/x.json")])
        value.add(0, 100, "code", "authored", "exact", "f1", ".local/x.json")  # duplicate is ignored
        for kind in ("import", "reloc", "alignment", "overlay"):
            value.add(700, 720, kind, "linker", "unresolved", kind)
        self.assertEqual(L.Ledger.from_dict(json.loads(json.dumps(value.to_dict()))).to_dict(), value.to_dict())
        with tempfile.TemporaryDirectory() as tmp:
            path = value.save(Path(tmp) / "ledgers")
            self.assertEqual(L.Ledger.load(path).to_dict(), value.to_dict())
            self.assertTrue(path.name.startswith("abababababab_r1"))
        for bad in ({**TARGET, "sha256": "zz"}, {**TARGET, "extra": 1}):
            with self.assertRaises(L.LedgerError):
                L.Ledger(bad, "r1", REGIONS)
        for ranges in ([(0, 0, "code", "authored", "exact", "f")], [(10, 5, "code", "authored", "exact", "f")],
                       [(0, 1001, "code", "authored", "exact", "f")], [(0, 10, "bytes", "authored", "exact", "f")],
                       [(0, 10, "code", "someone", "exact", "f")], [(0, 10, "code", "authored", "perfect", "f")],
                       [(0, 10, "code", "authored", "exact", "")]):
            with self.assertRaises(L.LedgerError, msg=ranges):
                build("r1", ranges)
        with self.assertRaises(L.LedgerError):
            L.Ledger(TARGET, "r1", [(0, 1001, "file")])
        other_target = L.Ledger({"sha256": "cd" * 32, "size": 1000}, "r1", REGIONS)
        with self.assertRaises(L.LedgerError):
            other_target.compare(build("r1", []))
        with self.assertRaises(L.LedgerError):
            L.Ledger.from_dict({"schema": "other"})


if __name__ == "__main__":
    unittest.main()
