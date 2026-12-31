import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import input_audit as audit

ROOT = Path(__file__).resolve().parents[1]
CODE = bytes.fromhex("8b44240488410cc2") + b"\x90" * 8 + b"SyntheticDialog"
SOURCE = r'''// Private stubs for other modules: placeholders, not compared.
#include "decls.h"
void Root::Serialize(CArchive &) {}
Root *Root::Clone() { return 0; }
/* modelled by shape */
short table[8] = {0x8b, 0x44, 0x24, 0x04, 0x88, 0x41, 0x0c, 0xc2};
char filler[] = "\x90\x90\x90\x90\x90\x90\x90\x90";
const char *name = "SyntheticDialog";
const char *shortName = "tiny";
long periods[8] = {1, 64, 576, 5, 6, 7, 8, 99999};
int small[3] = {1, 2, 3};
void trap() { __asm int 3 }
'''
NAMES = ("empty_bodies", "constant_return_bodies", "inline_asm")


class InputAuditTests(unittest.TestCase):
    def test_text_is_split_into_code_comments_and_literals_with_line_numbers(self):
        tokens = audit.split_text('int a = 1; // one\n/* two\nthree */ char c = \'"\'; char *s = "a\\"b";\n')
        self.assertEqual([(kind, line) for kind, _, line in tokens], [
            ("code", 1), ("comment", 1), ("code", 1), ("comment", 2), ("code", 3), ("char", 3), ("code", 3), ("string", 3), ("code", 3)])
        self.assertEqual(audit.unescape('"\\x41\\102\\n\\\\\\"z"'), b"A" + bytes([0o102, 10, 92, 34]) + b"z")
        self.assertIsNone(audit.unescape(r'"\q"'))

    def test_scan_finds_placeholders_literal_bytes_and_copied_sequences(self):
        found = audit.scan("unit.cpp", SOURCE, CODE, audit.DEFAULT_MARKERS)
        self.assertEqual(found["markers"], [{"line": 1, "markers": ["stubs", "placeholder", "not compared"]},
                                            {"line": 5, "markers": ["modelled", "by shape"]}])
        self.assertEqual((found["empty_bodies"], found["constant_return_bodies"]), ([3], [4]))
        self.assertEqual(found["inline_asm"], [12])
        self.assertEqual(found["byte_arrays"], [{"line": 6, "hex": "8b44240488410cc2", "in_reference": [0]}])
        self.assertEqual(found["hex_strings"], [{"line": 7, "hex": "90" * 8, "in_reference": [8]}])
        self.assertEqual(found["number_arrays"], 1)                                   # {1, 64, 576, ...}: constants, not bytes
        self.assertEqual(found["strings"], [{"line": 8, "text": "SyntheticDialog", "in_reference": True}])   # "tiny" is too short to be data
        self.assertEqual(audit.occurrences(b"abab", b"ab"), [0, 2])

    def test_without_a_reference_nothing_is_reported_as_copied(self):
        found = audit.scan("unit.cpp", SOURCE, b"", audit.DEFAULT_MARKERS)
        self.assertEqual((found["byte_arrays"][0]["in_reference"], found["hex_strings"][0]["in_reference"],
                          found["strings"][0]["in_reference"]), ([], [], False))

    def test_command_line_audits_a_folder_and_records_binary_inputs(self):
        image = synth.build_pe32(text=CODE.ljust(0x200, b"\xcc"))   # the reference holds the planted bytes
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src" / "ui").mkdir(parents=True)
            (root / "src" / "ui" / "unit.cpp").write_text(SOURCE)
            (root / "src" / "notes.txt").write_text("not a source")
            (root / "vendor.lib").write_bytes(b"!<arch>\n" + bytes(64))
            (root / "toy.exe").write_bytes(image)
            out, summary = root / "audit.json", root / "summary.json"
            done = subprocess.run([sys.executable, str(ROOT / "tools" / "input_audit.py"), "--source", str(root / "src"),
                                   "--input", str(root / "vendor.lib"), "--target", str(root / "toy.exe"),
                                   "--out", str(out), "--summary", str(summary)], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            public = json.loads(summary.read_text())
            self.assertEqual(public, json.loads(done.stdout))
            self.assertEqual((public["source_files"], public["source_lines"], public["binary_inputs"]), (1, 13, 2))
            self.assertEqual(public["placeholder_marker_lines"], 2)
            self.assertEqual((public["sequences_found_in_reference"], public["bytes_found_in_reference"]), (2, 16))
            self.assertEqual((public["string_literals"], public["string_literals_in_reference"]), (1, 1))
            self.assertTrue(public["reference_searched"])
            report = json.loads(out.read_text())
            self.assertEqual(sorted(item["file"] for item in report["binary_inputs"]), [str(root / "src" / "notes.txt"), str(root / "vendor.lib")])
            self.assertEqual(report["binary_inputs"][1]["sha256"], hashlib.sha256(b"!<arch>\n" + bytes(64)).hexdigest())
            self.assertEqual(report["sources"][0]["markers"][0]["line"], 1)
            for private in ("unit.cpp", "vendor.lib", "SyntheticDialog", str(tmp)):
                self.assertNotIn(private, done.stdout)
            missing = subprocess.run([sys.executable, str(ROOT / "tools" / "input_audit.py"), "--source", str(root / "src"),
                                      "--target", str(root / "absent.exe")], capture_output=True, text=True)
            self.assertEqual(missing.returncode, 3)

    def test_command_line_audits_a_single_source_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            unit = root / "unit.cpp"
            unit.write_text(SOURCE)
            done = subprocess.run([sys.executable, str(ROOT / "tools" / "input_audit.py"), "--source", str(unit)],
                                  capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            public = json.loads(done.stdout)
            self.assertEqual((public["source_files"], public["source_lines"]), (1, 13))
            self.assertEqual(public["placeholder_marker_lines"], 2)
            self.assertEqual(public["inline_asm_lines"], 1)
            for private in ("unit.cpp", "SyntheticDialog", str(tmp)):
                self.assertNotIn(private, done.stdout)


if __name__ == "__main__":
    unittest.main()
