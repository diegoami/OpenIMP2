import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.test_classify import LISTING, UND, image
from tools import classify, ledger as L, reconcile

ROOT = Path(__file__).resolve().parents[1]
FN, ILT = classify.CODE_FUNCTION, classify.CODE_ILT


def classification_of(data, layout):
    part = classify.partition(data, layout, LISTING)
    e_lfanew, fields, sections, entries = layout
    summary = classify.summarize(part["intervals"], data, fields, sections, part["stats"], {"filler_min": 16})
    return {"schema": classify.SCHEMA, "tool": "classify.py", "tool_version": "1",
            "target": {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}, "summary": summary,
            "intervals": [[start, end, cls, None, info] for start, end, cls, info in part["intervals"]]}


# A hand-made ledger over the synthetic image of test_classify: an alias (a verified member on top of
# the analyzer's body), two analyzer bodies that touch, a contained range, a table range that is too
# wide, an exact range in the wrong section, exact bytes outside every body, and an unknown kind.
LEDGER = [
    (0x424, 0x42A, "code", "unknown", "unresolved", "fn:00401024", "listing"),
    (0x424, 0x42A, "code", "authored", "exact", "member", "report"),
    (0x4A0, 0x4C0, "code", "unknown", "unresolved", "fn:004010a0", "listing"),
    (0x4B0, 0x4B8, "code", "unknown", "unresolved", "fn:004010b0", "listing"),
    (0xA00, 0xC00, "import", "linker", "unresolved", "section:.idata", "manifest"),
    (0xA00, 0xA10, "import", "linker", "unresolved", "iat", "manifest"),
    (0x400, 0x414, "stub", "linker", "approximate", "table too wide", "report"),
    (0xA10, 0xA20, "code", "authored", "exact", "in the wrong section", "report"),
    (0x440, 0x446, "code", "authored", "exact", "initializer", "report"),
    (0xC00, 0xE00, "unknown", "unknown", "unresolved", "section:.reloc", "manifest")]


class ReconcileTests(unittest.TestCase):
    def setUp(self):
        self.data, self.layout = image()
        self.classification = classification_of(self.data, self.layout)
        self.ledger = L.Ledger(self.classification["target"], "r1",
                               [(0, 0x400, "headers"), (0x400, 0x600, ".text"), (0x600, len(self.data), "data")])
        for entry in LEDGER:
            self.ledger.add(*entry)

    def test_ranges_are_split_by_class_and_checked_against_their_kind(self):
        result = reconcile.reconcile(self.ledger, self.classification)
        rows = {row["label"]: row for row in result["ranges"]}
        self.assertEqual(rows["table too wide"]["classes"], [["code.pad-int3", 5], [ILT, 15]])
        self.assertEqual((rows["table too wide"]["agree"], rows["in the wrong section"]["agree"]), (False, False))
        self.assertEqual(rows["section:.reloc"]["agree"], True)   # an unknown kind claims nothing about the bytes
        self.assertTrue(all(row["agree"] for label, row in rows.items()
                            if label not in ("table too wide", "in the wrong section")))
        self.assertEqual(rows["fn:004010a0"]["classes"], [[FN, 32]])
        self.assertEqual(rows["initializer"]["classes"], [[UND, 6]])

    def test_bytes_are_counted_once_per_class_and_status(self):
        matrix = reconcile.by_class(self.ledger, self.classification)
        self.assertEqual(matrix[FN], {"bytes": 90, "exact": 6, "approximate": 0, "unresolved": 38,
                                      "exact_by_origin": {"authored": 6}, "gap": 52})
        self.assertEqual(matrix[UND], {"bytes": 12, "exact": 6, "approximate": 0, "unresolved": 0,
                                       "exact_by_origin": {"authored": 6}, "gap": 6})  # exact outside every body
        self.assertEqual(matrix[ILT], {"bytes": 15, "exact": 0, "approximate": 15, "unresolved": 0,
                                       "exact_by_origin": {"authored": 0}, "gap": 0})
        self.assertEqual(matrix[classify.DATA_IMPORTS], {"bytes": 512, "exact": 16, "approximate": 0, "unresolved": 512,
                                                          "exact_by_origin": {"authored": 16}, "gap": 0})
        self.assertEqual(sum(row["bytes"] for row in matrix.values()), len(self.data))

    def test_summary_explains_gaps_overlaps_and_aliases(self):
        result = reconcile.reconcile(self.ledger, self.classification)
        public = reconcile.summarize(self.ledger, self.classification, result, reconcile.by_class(self.ledger, self.classification))
        self.assertEqual(public["ranges"], {
            "total": 10, "one_class": 9, "kind_agrees_with_class": 8,
            "kind_disagrees": {"ranges": 2, "bytes": 36},
            "disagreement_by_kind": {"code": {"ranges": 1, "bytes": 16}, "stub": {"ranges": 1, "bytes": 20}}})
        self.assertEqual(public["gap_bytes_by_class"], {  # this ledger has no header ranges either
            FN: 52, UND: 6, "code.pad-int3": 368, "code.pad-nop": 22, classify.RESOURCE: 1024,
            "headers.dos": 128, "headers.pe": 408, "alignment.headers": 488})
        self.assertEqual(public["gaps"], {"intervals": 6, "bytes": 2496})
        self.assertEqual(public["overlaps"], {"pairs": 4, "bytes": 46,
                                              "by_relation": {"identical": 1, "contains": 3}})   # the wrong-section range lies inside its section
        self.assertEqual(public["alias_groups"], 1)
        self.assertEqual(result["aliases"], [{"start": 0x424, "end": 0x42A, "labels": ["fn:00401024", "member"],
                                              "kinds": ["code"], "statuses": ["authored:exact", "unknown:unresolved"]}])
        self.assertEqual(result["overlaps"][0]["classes"], [[FN, 6]])
        self.assertEqual(public["exact_outside_function_bodies"], 6)
        self.assertEqual(public["ledger"]["unique_bytes_by_status"], {"exact": 28, "approximate": 20, "unresolved": 1062})
        self.assertEqual(public["ledger"]["exact_by_origin"], {"authored": 28})
        self.assertEqual(public["memory_only_bytes"], {"zero_initialized": 0, "fill": 0x4200})
        self.assertNotIn("member", json.dumps(public))

    def test_command_line_writes_private_and_public_outputs_and_refuses_another_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            listing, out, summary = Path(tmp) / "c.json", Path(tmp) / "r.json", Path(tmp) / "s.json"
            listing.write_text(json.dumps(self.classification))
            path = self.ledger.save(Path(tmp))
            run = lambda *more: subprocess.run(  # noqa: E731
                [sys.executable, str(ROOT / "tools" / "reconcile.py"), "--classification", str(listing), *map(str, more)],
                capture_output=True, text=True)
            done = run("--ledger", path, "--out", out, "--summary", summary)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual((json.loads(summary.read_text()), "member" in done.stdout, "member" in out.read_text()),
                             (json.loads(done.stdout), False, True))
            other = L.Ledger({"sha256": "cd" * 32, "size": 1000}, "r1", [(0, 1000, "file")]).save(Path(tmp))
            self.assertEqual(run("--ledger", other).returncode, 2)


if __name__ == "__main__":
    unittest.main()
