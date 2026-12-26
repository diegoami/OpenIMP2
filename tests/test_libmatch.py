import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import classify, coff, libmatch

ROOT = Path(__file__).resolve().parents[1]
F1 = bytes.fromhex("8b44240483c001c3")                        # mov eax,[esp+4]; add eax,1; ret: no relocation
F2 = bytes.fromhex("b9070000008b44240403c8e800000000c3")      # mov ecx,7; ...; call rel32 (relocated); ret
F2_NEW = bytes.fromhex("b9090000008b44240403c8e800000000c3")  # the other version: mov ecx,9
F3 = bytes.fromhex("8b4c24048b44240803c8c3")                  # mov ecx,[esp+4]; mov eax,[esp+8]; add ecx,eax; ret
TINY = b"\xc3"


def unit_object(second, extra=()):
    """Return an invented object: f1 at 0, a version of f2 at 8, a one-byte function after them, then `extra`."""
    text = F1 + second + TINY
    symbols = [("?f1@@YAXXZ", 0, True), ("?f2@@YAXXZ", len(F1), True), ("?tiny@@YAXXZ", len(F1) + len(second), True)]
    start = len(text)
    for name, body in extra:
        symbols.append((name, len(text), True))
        text += body
    return synth.build_coff(text, symbols, [(len(F1) + 12, 0x14)])


def code_section():
    """Return an invented .text: the new version of f2 once, f1 twice, f3 once, a one-byte function, filler."""
    def slot(body):
        return body.ljust(32, b"\x90")
    text = b"\xcc" * 0x20 + slot(F2_NEW[:12] + b"\x40\x30\x20\x10" + F2_NEW[16:]) + slot(F1) + slot(F1)
    text += slot(F3) + slot(TINY)
    return text.ljust(0x200, b"\xcc")


# Two versions of one library hold the same members; a second member repeats f1, f2 and tiny under g2.
LONG = "a_member_with_a_long_name.obj"
RTM = synth.build_archive([("unit.obj", unit_object(F2, [("?g1@@YAXXZ", F3)])), (LONG, unit_object(F2, [("?g2@@YAXXZ", F3)]))])
SP3 = synth.build_archive([("unit.obj", unit_object(F2_NEW))])


class LibraryMatchTests(unittest.TestCase):
    def test_library_members_are_read_and_parsed(self):
        members = coff.read_library(RTM)
        self.assertEqual([name for name, _ in members], ["unit.obj", LONG])
        self.assertEqual([name for name, _ in coff.read_library(RTM)], ["unit.obj", LONG])
        self.assertEqual([name for name, _ in coff.read_library(SP3)], ["unit.obj"])
        obj = coff.ObjectFile.from_bytes(members[0][1])
        units = libmatch.code_units(obj)
        self.assertEqual([(unit["name"], unit["size"], unit["function"], unit["masks"]) for unit in units], [
            ("?f1@@YAXXZ", 8, True, []), ("?f2@@YAXXZ", 17, True, [(12, 4)]), ("?tiny@@YAXXZ", 1, True, []),
            ("?g1@@YAXXZ", 11, True, [])])
        with self.assertRaises(coff.CoffError):
            coff.read_library(b"not a library at all")
        self.assertEqual(coff.ObjectFile.from_bytes(synth.build_coff(b"\xc3", [("f", 0, True)], [])).symbols[1]["name"], "f")

    def test_units_are_located_ambiguous_unmatched_or_too_short(self):
        report = libmatch.match([("RTM:RTM.LIB", RTM), ("SP3:SP3.LIB", SP3)], code_section())
        rows = {(unit["library"], unit["member"], unit["name"]): (unit["status"], unit["hits"]) for unit in report["units"]}
        self.assertEqual(rows[("SP3:SP3.LIB", "unit.obj", "?f2@@YAXXZ")], ("unique", [0x20]))
        self.assertEqual(rows[("RTM:RTM.LIB", "unit.obj", "?f2@@YAXXZ")], ("unmatched", []))
        self.assertEqual(rows[("RTM:RTM.LIB", "unit.obj", "?f1@@YAXXZ")], ("ambiguous", [0x40, 0x60]))
        self.assertEqual(rows[("RTM:RTM.LIB", "unit.obj", "?tiny@@YAXXZ")], ("too_short", []))
        # the same bytes under two names: both are located, at the one place the image holds them
        self.assertEqual((rows[("RTM:RTM.LIB", "unit.obj", "?g1@@YAXXZ")], rows[("RTM:RTM.LIB", LONG, "?g2@@YAXXZ")]),
                         (("shared", [0x80]), ("shared", [0x80])))
        self.assertEqual(report["patterns"], 5)   # f1, tiny and f3 are the same bytes in several places; f2 twice
        self.assertEqual(libmatch.locate(F2, [(12, 4)], b"\x90" * 0x20 + F2_NEW), ("unmatched", []))  # the old version is absent
        self.assertEqual(libmatch.locate(b"\x90" * 40, [(0, 4), (8, 4), (16, 4), (24, 4), (32, 4)], b"\x90" * 64)[0], "too_short")

    def test_a_short_function_inside_a_longer_one_is_not_located(self):
        long = F1 + F3   # the bytes of the short function occur inside this longer function
        library = synth.build_archive([("long.obj", synth.build_coff(long, [("?long@@YAXXZ", 0, True)], [])),
                                       ("short.obj", synth.build_coff(F3, [("?short@@YAXXZ", 0, True)], []))])
        code = b"\xcc" * 0x20 + long.ljust(0x20, b"\x90")
        self.assertEqual([unit["status"] for unit in libmatch.match([("L.LIB", library)], code)["units"]], ["unique", "nested"])
        self.assertEqual([unit["status"] for unit in libmatch.match([("L.LIB", library)], code, starts=[0x20])["units"]],
                         ["unique", "inside"])
        self.assertEqual([unit["status"] for unit in libmatch.match([("L.LIB", library)], code, starts=[0x28])["units"]],
                         ["inside", "unique"])

    def test_versions_summary_and_classes(self):
        report = libmatch.match([("RTM:RTM.LIB", RTM), ("SP3:SP3.LIB", SP3)], code_section())
        # offsets are relative to the code here: the command line adds the section's file offset
        public = libmatch.summarize({"sha256": "ab" * 32, "size": 1}, report, {"intervals": [[0, 0x40, "code.undiscovered"], [0x40, 0x200, "code.function"]]})
        self.assertEqual(public["total"], {"units": 11, "patterns": 5, "unique": 1, "shared": 2, "ambiguous": 3, "unmatched": 2,
                                           "too_short": 3, "nested": 0, "inside": 0, "image_bytes_located": 28})
        self.assertEqual(public["libraries"]["SP3:SP3.LIB"], {"members": 1, "objects": 1, "units": 3, "unique": 1, "shared": 0,
                                                               "ambiguous": 1, "unmatched": 0, "too_short": 1, "nested": 0, "inside": 0,
                                                               "located_bytes": 17})
        self.assertEqual(public["libraries"]["RTM:RTM.LIB"]["located_bytes"], 22)
        self.assertEqual(public["versions"], {"compared": 3, "identical": 2, "different": 1, "decisive": {"SP3:SP3.LIB": 1},
                                              "both": 0, "undecidable": 0})
        self.assertEqual(public["located_bytes_by_class"], {"code.undiscovered": 17, "code.function": 11})
        self.assertNotIn("located_bytes_by_class", libmatch.summarize({"sha256": "ab" * 32, "size": 1}, report))
        self.assertNotIn("?f2", json.dumps(public))

    def test_command_line(self):
        image = synth.build_pe32(text=code_section())
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            exe, out, summary, listing = root / "toy.exe", root / "match.json", root / "summary.json", root / "classes.json"
            exe.write_bytes(image)
            (root / "rtm.lib").write_bytes(RTM)
            (root / "sp3.lib").write_bytes(SP3)
            run = lambda *more: subprocess.run(  # noqa: E731
                [sys.executable, str(ROOT / "tools" / "libmatch.py"), "--exe", str(exe), *map(str, more)], capture_output=True, text=True)
            import hashlib
            digest = hashlib.sha256(image).hexdigest()
            classified = subprocess.run([sys.executable, str(ROOT / "tools" / "classify.py"), "--exe", str(exe), "--out", str(listing)],
                                        capture_output=True, text=True)
            self.assertEqual(classified.returncode, 0, classified.stderr)
            done = run("--library", "rtm=" + str(root / "rtm.lib"), "--library", str(root / "sp3.lib"), "--expect-sha256", digest,
                       "--classification", listing, "--out", out, "--summary", summary)
            self.assertEqual(done.returncode, 0, done.stderr)
            public = json.loads(done.stdout)
            self.assertEqual(public, json.loads(summary.read_text()))
            self.assertEqual((public["target"], public["located_bytes_by_class"]), ({"sha256": digest, "size": len(image)},
                                                                                     {"code.unclassified": 28}))
            self.assertEqual(sorted(public["libraries"]), ["RTM:RTM.LIB", "SP3.LIB"])
            private = json.loads(out.read_text())
            located = next(unit for unit in private["units"] if unit["status"] == "unique")
            self.assertEqual((located["hits"], located["addresses"], located["member"]), ([0x220], ["00401020"], "unit.obj"))
            self.assertEqual(run("--library", str(root / "rtm.lib"), "--expect-sha256", "0" * 64).returncode, 2)
            self.assertEqual(run("--library", str(root / "absent.lib")).returncode, 2)


if __name__ == "__main__":
    unittest.main()
