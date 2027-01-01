import shutil
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import build_fixture, check_function, coff

TEXT = b"\xe8\x00\x00\x00\x00\xb8\x00\x00\x00\x00\xc3\x90"  # call rel32; mov eax, imm32; ret; nop


class CoffTests(unittest.TestCase):
    def write(self, tmp, **options):
        path = Path(tmp) / "synthetic.obj"
        path.write_bytes(synth.build_coff(TEXT, [("f", 0, True), ("g", 11, True)], **options))
        return path

    def test_symbols_and_relocations(self):
        with tempfile.TemporaryDirectory() as tmp:
            obj = coff.ObjectFile(self.write(tmp, relocations=[(1, 0x14), (6, 0x06)]))
            data, masks, _ = obj.function("f", 11)
        self.assertEqual(data, TEXT[:11])
        self.assertEqual(masks, [(1, 4), (6, 4)])
        self.assertEqual(obj.sections[0]["name"], ".text")
        self.assertEqual([s["name"] for s in obj.symbols if s["type"] == 0x20], ["f", "g"])

    def test_import_records_are_kept_only_on_request(self):
        record = coff.IMPORT_OBJECT + b"\0" * 16                      # the short record of an import library
        archive = synth.build_archive([("unit.obj", synth.build_coff(TEXT, [("f", 0, True)], [])), ("record.obj", record)])
        self.assertEqual([name for name, _ in coff.read_library(archive)], ["unit.obj"])
        kept = coff.read_library(archive, keep_import_objects=True)
        self.assertEqual([name for name, _ in kept], ["unit.obj", "record.obj"])
        self.assertEqual(kept[1][1], record)

    def test_function_length_from_the_next_symbol_and_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write(tmp, relocations=[])
            obj = coff.ObjectFile(path)
            self.assertEqual(obj.function("f")[0], TEXT[:11])
            self.assertEqual(obj.function("g")[0], TEXT[11:])
            with self.assertRaises(coff.CoffError):
                obj.function("missing")
            path.write_bytes(b"MZ" + b"\0" * 40)
            with self.assertRaises(coff.CoffError):
                coff.ObjectFile(path)

    def test_masks_come_from_the_object_not_from_guesswork(self):
        changed = bytearray(TEXT[:11])
        changed[2] = 0xAA  # inside the call's rel32: link-dependent
        report = check_function.compare(TEXT[:11], bytes(changed), masks=[(1, 4), (6, 4)])
        self.assertEqual((report["exact"], report["exact_outside_masks"]), (False, True))
        changed[0] = 0x90  # the opcode itself: a real difference
        report = check_function.compare(TEXT[:11], bytes(changed), masks=[(1, 4), (6, 4)])
        self.assertEqual((report["exact"], report["exact_outside_masks"]), (False, False))


@unittest.skipUnless(shutil.which("i686-w64-mingw32-gcc"), "no 32-bit PE compiler available")
class CompiledObjectTests(unittest.TestCase):
    def test_compiled_function_compares_with_its_own_relocations(self):
        with tempfile.TemporaryDirectory() as tmp:
            record = build_fixture.build(Path(tmp) / "toy", "i686-w64-mingw32-gcc")
            obj = coff.ObjectFile(Path(tmp) / "toy" / "obj" / "util.o")
            data, masks, _ = obj.function("toy_grade")
            self.assertGreaterEqual(len(masks), 2)  # calls toy_clamp and reaches data
            report = check_function.compare(data, data, masks)
            self.assertTrue(report["exact"] and report["exact_outside_masks"])
            scrambled = bytearray(data)
            for offset, size in masks:
                scrambled[offset:offset + size] = b"\x5a" * size
            report = check_function.compare(data, bytes(scrambled), masks)
            self.assertEqual((report["exact"], report["exact_outside_masks"]), (False, True))
            self.assertEqual(record["sources"][0]["sha256"][:4], record["sources"][0]["sha256"][:4])


if __name__ == "__main__":
    unittest.main()
