import hashlib
import json
import unittest

from tests.test_classify import LISTING, UND, image
from tools import classify, ledger_base, reconcile


def classification_of(data, layout):
    part = classify.partition(data, layout, LISTING)
    e_lfanew, fields, sections, entries = layout
    summary = classify.summarize(part["intervals"], data, fields, sections, part["stats"], {"filler_min": 16})
    return {"target": {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}, "summary": summary,
            "intervals": [[start, end, cls, None, info] for start, end, cls, info in part["intervals"]]}


class BaseLedgerTests(unittest.TestCase):
    def test_base_ledger_holds_layout_table_and_bodies_and_nothing_exact(self):
        data, layout = image(trailing=b"\xaa\xbb")
        target = {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}
        value = ledger_base.build(data, layout, LISTING, target, "r1", "test evidence")
        self.assertEqual(ledger_base.regions(data, layout), [
            (0, 0x400, "headers"), (0x400, 0x600, ".text"), (0x600, 0xA00, ".rsrc"),
            (0xA00, 0xC00, ".idata"), (0xC00, 0xE00, ".reloc"), (0xE00, 0xE02, "overlay")])
        self.assertEqual(sorted((entry["label"], entry["kind"], entry["origin"], entry["status"], entry["start"], entry["end"])
                                for entry in value.ranges if not entry["label"].startswith("fn:")), [
            ("fill:headers", "alignment", "linker", "unresolved", 0x218, 0x400),
            ("headers", "header", "linker", "unresolved", 0, 0x80),
            ("headers", "header", "linker", "unresolved", 0x80, 0x218),
            ("incremental-link table (3 stubs)", "stub", "linker", "approximate", 0x405, 0x414),
            ("overlay", "overlay", "unknown", "unresolved", 0xE00, 0xE02),
            ("section:.idata", "import", "linker", "unresolved", 0xA00, 0xC00),
            ("section:.reloc", "reloc", "linker", "unresolved", 0xC00, 0xE00),
            ("section:.rsrc", "resource", "resource", "unresolved", 0x600, 0xA00)])
        self.assertEqual(len([entry for entry in value.ranges if entry["label"].startswith("fn:")]), 7)
        self.assertTrue(all(entry["evidence"] == "test evidence" for entry in value.ranges))
        summary = value.summary()
        self.assertEqual(summary["unique_bytes_by_status"], {"exact": 0, "approximate": 15, "unresolved": 3164})
        self.assertEqual((summary["overlaps"], summary["gap_bytes"]), (0, 407))

    def test_located_library_code_is_cut_out_of_the_function_bodies(self):
        data, layout = image()
        target = {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}
        located = [(0x4A0, 0x4B0, "lib:x", "libmatch"),        # exactly the first part of function X
                   (0x442, 0x446, "lib:und", "libmatch"),      # inside undiscovered code
                   (0x4D8, 0x4E0, "lib:pad", "libmatch")]      # INT3 filler: claims nothing
        value = ledger_base.build(data, layout, LISTING, target, "r1", "listing", located=located)
        library = [(entry["start"], entry["end"], entry["label"], entry["status"], entry["origin"], entry["evidence"])
                   for entry in value.ranges if entry["origin"] == "library"]
        self.assertEqual(library, [(0x442, 0x446, "lib:und", "approximate", "library", "libmatch"),
                                   (0x4A0, 0x4B0, "lib:x", "approximate", "library", "libmatch")])
        self.assertEqual(sorted((entry["start"], entry["end"]) for entry in value.ranges if entry["label"] == "fn:004010a0"),
                         [(0x4B8, 0x4D0)])
        self.assertEqual(value.summary()["overlaps"], 0)
        result = reconcile.reconcile(value, classification_of(data, layout))
        self.assertTrue(all(row["agree"] for row in result["ranges"]))

    def test_base_ranges_agree_with_the_classes_and_gaps_are_padding_and_undiscovered(self):
        data, layout = image()
        target = {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}
        value = ledger_base.build(data, layout, LISTING, target, "r1", "test evidence")
        result = reconcile.reconcile(value, classification_of(data, layout))
        self.assertTrue(all(row["agree"] for row in result["ranges"]))
        self.assertEqual((result["overlaps"], result["aliases"]), ([], []))
        gaps = {}
        for gap in result["gaps"]:
            for cls, count in gap["classes"]:
                gaps[cls] = gaps.get(cls, 0) + count
        self.assertEqual(gaps, {"code.pad-int3": 373, "code.pad-nop": 22, UND: 12})


if __name__ == "__main__":
    unittest.main()
