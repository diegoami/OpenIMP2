import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import build_fixture, check_function

TOOLS = Path(__file__).resolve().parents[1] / "tools"
CC = shutil.which("i686-w64-mingw32-gcc")
NM = shutil.which("i686-w64-mingw32-nm")


@unittest.skipUnless(CC and NM, "no 32-bit PE compiler toolchain available")
class CheckFunctionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.tmp.name)
        build_fixture.build(cls.root / "a", CC)
        build_fixture.build(cls.root / "a2", CC)
        build_fixture.build(cls.root / "b", CC, ["-std=c99", "-O0", "-fno-ident"])
        cls.a, cls.a2, cls.b = (cls.root / name / "toy.exe" for name in ("a", "a2", "b"))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_identical_build_is_exact_and_changed_build_differs(self):
        start, end = check_function.symbol_span(NM, self.a, "toy_clamp")
        self.assertGreater(end, start)
        same, target_bytes, _ = check_function.check(self.a, start, end, self.a2, "toy_clamp", NM)
        self.assertTrue(same["exact"])
        self.assertEqual((same["differing_bytes"], same["first_difference"]), (0, None))
        other, _, _ = check_function.check(self.a, start, end, self.b, "toy_clamp", NM)
        self.assertFalse(other["exact"])
        self.assertGreater(other["differing_bytes"], 0)
        self.assertIsNotNone(other["first_difference"])
        self.assertLess(other["similarity"], 1.0)

    def test_compare_reports_offsets_and_missing_symbol(self):
        report = check_function.compare(b"\x90\xc3\xcc\xcc", b"\x90\xc3\x90\xcc\xcc")
        self.assertEqual((report["equal_bytes"], report["differing_bytes"], report["first_difference"],
                          report["similarity"], report["exact"]), (3, 1, 2, 0.75, False))
        self.assertTrue(check_function.compare(b"\xc3", b"\xc3\x90")["exact"])
        masked = check_function.compare(b"\xb8\x11\x22\x33\x00\xc3", b"\xb8\xaa\xbb\xcc\xdd\xc3", masks=[(1, 4)])
        self.assertEqual((masked["exact"], masked["exact_outside_masks"], masked["equal_unmasked_bytes"],
                          masked["compared_unmasked_bytes"], masked["masked_bytes"]), (False, True, 2, 2, 4))
        self.assertFalse(check_function.compare(b"\xb8\x00\xc3", b"\xb8\x00\x90", masks=[(1, 1)])["exact_outside_masks"])
        with self.assertRaises(LookupError):
            check_function.check(self.a, *check_function.symbol_span(NM, self.a, "toy_clamp"), self.a, "nope", NM)

    def test_cli_exit_codes(self):
        start, end = check_function.symbol_span(NM, self.a, "toy_hash")
        run = lambda *extra: subprocess.run([sys.executable, str(TOOLS / "check_function.py"), *map(str, extra)],
                                            capture_output=True, text=True, check=False)
        same = run("--target", self.a, "--range", "%x:%x" % (start, end), "--build", self.a2, "--symbol", "toy_hash", "--nm", NM)
        self.assertEqual((same.returncode, "exact" in same.stdout), (0, True))
        differ = run("--target", self.a, "--range", "%x:%x" % (start, end), "--build", self.b, "--symbol", "toy_hash", "--nm", NM)
        self.assertEqual(differ.returncode, 1)
        missing = run("--target", self.a, "--range", "%x:%x" % (start, end), "--build", self.b, "--symbol", "absent", "--nm", NM)
        self.assertEqual(missing.returncode, 3)
        usage = run("--target", self.a, "--range", "0:1", "--build", self.b)
        self.assertEqual(usage.returncode, 2)


if __name__ == "__main__":
    unittest.main()
