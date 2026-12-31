import json
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import call_targets

TOOLS = Path(__file__).resolve().parents[1] / "tools"

CALLER = 0x10
CONSTRUCTOR = 0x00
TEXT_SIZE = 0x200


def build_target():
    """An image whose first function stores a vtable pointer (a constructor) and whose
    second function calls it."""
    text = bytearray(b"\x90" * TEXT_SIZE)
    text[CONSTRUCTOR:CONSTRUCTOR + 2] = b"\x89\xc1"                       # mov eax, ecx
    text[CONSTRUCTOR + 2:CONSTRUCTOR + 8] = b"\xc7\x00" + struct.pack("<I", 0x401030)  # mov [eax], 0x401030
    text[CONSTRUCTOR + 8] = 0xC3                                           # ret
    text[CALLER:CALLER + 5] = b"\xe8" + struct.pack("<i", CONSTRUCTOR - (CALLER + 5))  # call
    text[CALLER + 5] = 0xC3                                               # ret
    return synth.build_pe32(text=bytes(text))


def build_object(called):
    """An object whose only function calls the named symbol."""
    text = b"\xe8\x00\x00\x00\x00\xc3"
    return synth.build_coff(text, [(called, 0, False), ("caller", 0, True)], [(1, 0x14, 1)])


class CallTargetsTests(unittest.TestCase):
    def test_a_constructor_answered_by_another_function_is_found(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.exe"
            target.write_bytes(build_target())
            obj = root / "candidate.obj"
            obj.write_bytes(build_object("??1TObject@@UAE@XZ"))
            with open(target, "rb") as handle:
                image = call_targets.peinfo.summarize(handle)
            report = call_targets.compare(
                call_targets.calls_of_target(str(target), 0x401000 + CALLER, 6, image),
                call_targets.calls_of_object(call_targets.coff.ObjectFile(str(obj)), "caller", 6))
        self.assertEqual(len(report), 1)
        self.assertEqual(report[0]["kind"], "callee")
        self.assertEqual((report[0]["target_kind"], report[0]["candidate_kind"]), ("constructor", "destructor"))

    def test_a_constructor_answered_by_a_constructor_is_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.exe"
            target.write_bytes(build_target())
            obj = root / "candidate.obj"
            obj.write_bytes(build_object("??0TObject@@QAE@XZ"))
            with open(target, "rb") as handle:
                image = call_targets.peinfo.summarize(handle)
            report = call_targets.compare(
                call_targets.calls_of_target(str(target), 0x401000 + CALLER, 6, image),
                call_targets.calls_of_object(call_targets.coff.ObjectFile(str(obj)), "caller", 6))
        self.assertEqual(report, [])

    def test_the_target_names_tell_a_destructor_from_a_constructor(self):
        """A callee that stores the vtable is a constructor or a destructor; the bytes
        cannot say which, but the target's own function names can."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.exe"
            target.write_bytes(build_target())
            obj = root / "candidate.obj"
            obj.write_bytes(build_object("??1TObject@@UAE@XZ"))
            with open(target, "rb") as handle:
                image = call_targets.peinfo.summarize(handle)
            candidate = call_targets.calls_of_object(call_targets.coff.ObjectFile(str(obj)), "caller", 6)
            members = root / "members.json"
            members.write_text(json.dumps([{"name": "??1TObject@@UAE@XZ", "entry": "00401000", "size": 16}]))
            named = call_targets.calls_of_target(str(target), 0x401000 + CALLER, 6, image,
                                                 call_targets.member_names(members))
            unnamed = call_targets.calls_of_target(str(target), 0x401000 + CALLER, 6, image)
        self.assertEqual([kind for _, _, kind in named], ["destructor"])
        self.assertEqual([kind for _, _, kind in unnamed], ["constructor"])
        self.assertEqual(call_targets.compare(named, candidate), [])
        self.assertEqual(len(call_targets.compare(unnamed, candidate)), 1)

    def test_the_symbol_classes_follow_the_mangled_name(self):
        self.assertEqual(call_targets.candidate_class("??0TObject@@QAE@XZ"), "constructor")
        self.assertEqual(call_targets.candidate_class("??1TObject@@UAE@XZ"), "destructor")
        self.assertEqual(call_targets.candidate_class("??2@YAPAXI@Z"), "allocation")
        self.assertEqual(call_targets.candidate_class("??3@YAXAX@Z"), "release")
        self.assertEqual(call_targets.candidate_class("?Free@TObject@@UAEXXZ"), "call")

    def test_a_deleting_destructor_answers_a_vtable_storing_callee(self):
        """A deleting destructor (??_G) stores the vtable too, so it answers the target's
        vtable-storing callee just as a constructor does."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.exe"
            target.write_bytes(build_target())
            obj = root / "candidate.obj"
            obj.write_bytes(build_object("??_GClass@@UAE@XZ"))
            with open(target, "rb") as handle:
                image = call_targets.peinfo.summarize(handle)
            report = call_targets.compare(
                call_targets.calls_of_target(str(target), 0x401000 + CALLER, 6, image),
                call_targets.calls_of_object(call_targets.coff.ObjectFile(str(obj)), "caller", 6))
        self.assertEqual(report, [])
        self.assertEqual(call_targets.candidate_class("??_GClass@@UAE@XZ"), "deleting destructor")

    def test_a_different_number_of_calls_is_a_finding(self):
        findings = call_targets.compare([(0, 0x401030, "call"), (6, 0x401040, "call")],
                                        [(0, "?a@@YAXXZ", "call")])
        self.assertEqual([item["kind"] for item in findings], ["count"])
        self.assertEqual((findings[0]["target_calls"], findings[0]["candidate_calls"]), (2, 1))

    def test_the_command_line_reports_the_difference_and_its_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.exe"
            target.write_bytes(build_target())
            obj = root / "candidate.obj"
            obj.write_bytes(build_object("??1TObject@@UAE@XZ"))
            good = root / "good.obj"
            good.write_bytes(build_object("??0TObject@@QAE@XZ"))
            report = root / "report.json"
            run = lambda *extra: subprocess.run(
                [sys.executable, str(TOOLS / "call_targets.py"), "--target", str(target), "--object", str(obj),
                 "--function", "caller", "--entry", "%x" % (0x401000 + CALLER), "--size", "6", *map(str, extra)],
                capture_output=True, text=True, check=False)
            differing = run("--out", report)
            self.assertEqual(differing.returncode, 1)
            self.assertEqual(json.loads(differing.stdout)["findings"], 1)
            self.assertEqual(json.loads(report.read_text())["findings"][0]["kind"], "callee")
            agreeing = subprocess.run(
                [sys.executable, str(TOOLS / "call_targets.py"), "--target", str(target), "--object", str(good),
                 "--function", "caller", "--entry", "%x" % (0x401000 + CALLER), "--size", "6"],
                capture_output=True, text=True, check=False)
            self.assertEqual(agreeing.returncode, 0)
            missing = subprocess.run(
                [sys.executable, str(TOOLS / "call_targets.py"), "--target", str(target), "--object", str(root / "absent.obj"),
                 "--function", "caller", "--entry", "%x" % (0x401000 + CALLER), "--size", "6"],
                capture_output=True, text=True, check=False)
            self.assertEqual(missing.returncode, 3)
            usage = subprocess.run([sys.executable, str(TOOLS / "call_targets.py"), "--target", str(target)],
                                   capture_output=True, text=True, check=False)
            self.assertEqual(usage.returncode, 2)


if __name__ == "__main__":
    unittest.main()
