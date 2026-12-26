import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tests import synth
from tools import mapsum

TOOLS = Path(__file__).resolve().parents[1] / "tools"

HEAD = (" Toy(DB)\n\n Timestamp is 11111111 (Mon Jan 01 00:00:00 2035)\n\n Preferred load address is 00400000\n\n"
        " Start         Length     Name                   Class\n"
        " 0001:00000000 00000200H .text                  CODE\n"
        " 0002:00000000 00000400H .rsrc                  DATA\n\n"
        " Address         Publics by Value              Rva+Base               Lib:Object\n\n")
SYMBOLS = (
    " 0001:00000000       _main                     00401000 f   main.obj\n"
    " 0001:00000040       ?Add@@YAHHH@Z             00401040 f   math.obj\n"
    " 0001:00000040       ?Sum@@YAHHH@Z             00401040 f   math.obj\n"
    " 0001:00000080       _same                     00401080 f   a.obj\n"
    " 0001:00000080       _same                     00401080 f   b.obj\n"
    " 0001:000000c0       _unflagged                004010c0     c.obj\n"
    " 0002:00000010       _data                     00402010 i   data.obj\n"
    " 0001:000000d0\n"
    " this line is malformed\n"
    "\n entry point at        0001:00000000\n")
EMPTY = HEAD + " Static symbols\n\n entry point at        0001:00000000\n"


class MapSumTests(unittest.TestCase):
    def test_miniature_map_with_duplicate_malformed_row_and_flags(self):
        parsed = mapsum.parse(HEAD + SYMBOLS)
        report = mapsum.summarize(parsed)
        self.assertEqual(report["rows"], {"total": 9, "accepted": 7, "rejected": 2, "rejected_fraction": 2 / 9})
        self.assertEqual(report["header"]["entry"], [1, 0])
        self.assertEqual(report["header"]["timestamp"], 0x11111111)
        self.assertTrue(report["header"]["has_title"])
        self.assertEqual(report["symbols"], {"total": 7, "unique_names": 6, "unique_addresses": 5, "flagged_functions": 5,
                                            "in_code_segments": 6, "in_code_segments_and_flagged": 5})
        self.assertEqual(report["duplicates"], {"addresses_with_multiple_rows": 2, "rows_involved": 4,
                                                "ambiguous_addresses_with_different_names": 1, "exact_duplicate_rows": 1})
        self.assertEqual(report["names_at_multiple_addresses"], 0)
        self.assertEqual(report["tables"], ["publics"])
        self.assertEqual(report["segments"], [
            {"segment": 1, "class": "CODE", "segments": 1, "bytes": 0x200, "symbols": 6},
            {"segment": 2, "class": "DATA", "segments": 1, "bytes": 0x400, "symbols": 1}])
        self.assertEqual(parsed["rejected"], [HEAD.count("\n") + 8, HEAD.count("\n") + 9])

    def test_no_symbols_reports_zero_with_explicit_denominator(self):
        report = mapsum.summarize(mapsum.parse(EMPTY))
        self.assertEqual(report["rows"], {"total": 0, "accepted": 0, "rejected": 0, "rejected_fraction": None})
        self.assertEqual(report["symbols"]["total"], 0)
        self.assertEqual(report["symbols"]["unique_addresses"], 0)
        self.assertEqual(report["duplicates"]["addresses_with_multiple_rows"], 0)
        self.assertEqual(report["tables"], ["publics", "static"])

    def test_not_a_map_is_unrecognised(self):
        parsed = mapsum.parse("hello\nworld\n")
        self.assertEqual((parsed["timestamp"], parsed["segments"], parsed["tables"]), (None, [], []))
        self.assertEqual(parsed["rejected"], [2])

    def test_provenance_against_synthetic_image(self):
        image = synth.build_pe32(version=True)  # .text 0x200 at 0x1000, .rsrc 0x400 at 0x2000
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "toy.exe"
            exe.write_bytes(image)
            same = mapsum.provenance(mapsum.parse(EMPTY), exe)
            self.assertTrue(same["layout_agrees"])
            self.assertTrue(same["preferred_load_address_matches"])
            self.assertEqual(same["entry"], {"map_rva": 0x1000, "image_rva": 0x1000, "delta": 0})
            self.assertIsNotNone(same["image_minus_map_days"])
            shorter = HEAD.replace("00000200H", "00000100H") + SYMBOLS
            other = mapsum.provenance(mapsum.parse(shorter), exe)
            self.assertFalse(other["layout_agrees"])
            self.assertEqual(other["sections"][0]["delta"], 0x100)
            self.assertEqual(other["entry"]["delta"], 0)

    def test_cli_writes_names_only_to_the_private_symbols_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "Toy.map").write_text(HEAD + SYMBOLS, encoding="ascii")
            symbols = root / "private" / "symbols.jsonl"
            result = subprocess.run([sys.executable, str(TOOLS / "mapsum.py"), str(root / "Toy.map"),
                                     "--symbols", str(symbols)], capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            for private in ("_main", "?Add@@", "math.obj", "Toy(DB)"):
                self.assertNotIn(private, result.stdout)
            rows = [json.loads(line) for line in symbols.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows), 7)
            self.assertEqual(rows[1]["name"], "?Add@@YAHHH@Z")
            self.assertEqual((rows[2]["object"], rows[5]["flag"], rows[6]["flag"]), ("math.obj", None, "i"))
            missing = subprocess.run([sys.executable, str(TOOLS / "mapsum.py"), str(root / "absent.map")],
                                     capture_output=True, text=True, check=False)
            self.assertEqual(missing.returncode, 2)
            plain = subprocess.run([sys.executable, str(TOOLS / "mapsum.py"), str(root / "Toy.map")],
                                   capture_output=True, text=True, check=False)
            self.assertEqual(json.loads(plain.stdout)["symbols"]["total"], 7)


if __name__ == "__main__":
    unittest.main()
