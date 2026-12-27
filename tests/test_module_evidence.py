import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tests import synth
from tools import check_function, coff, module_evidence

TOOLS = Path(__file__).resolve().parents[1] / "tools"
DESTRUCTOR = "??_GExample@@UAEPAXI@Z"
ALIAS = "??_EExample@@UAEPAXI@Z"
LINKED = b"\xe8\x00\x10\x00\x00\xb8\x00\x10\x40\x00\xc3"  # call rel32; mov eax, imm32; ret
UNLINKED = b"\xe8\x00\x00\x00\x00\xb8\x00\x00\x00\x00\xc3"  # the same code before linking
SECOND, CHANGED = b"\x33\xc0\xc3", b"\x33\xc9\xc3"  # xor eax,eax; ret


def image(code, rva, second=SECOND, second_rva=0x1040, extra=(), relocations=(), first=None):
    """Return an invented PE32 whose .text holds `code` at `rva` (NOP-padded to 16 bytes),
    an optional `first` (bytes, rva) function ahead of it, a second function and further
    `extra` (rva, bytes) blobs."""
    text = bytearray(b"\xcc" * 0x200)
    for blob, at in ((code, rva), (second, second_rva), first or (code, rva)):
        start = at - 0x1000
        text[start:start + 16] = blob.ljust(16, b"\x90")
    for blob, at in extra:
        text[at - 0x1000:at - 0x1000 + len(blob)] = blob
    return synth.build_pe32(text=bytes(text), relocations=relocations)


def record(name, create, base):
    """Return an invented 24-byte class record: three pointers and three plain fields."""
    import struct
    return struct.pack("<IIIIII", name, 0x10, 0xFFFF, create, base, 0)


POINTER_FIELDS = (0x1080, 0x108C, 0x1090, 0x10A0, 0x10AC, 0x10B0)  # the three pointers of each record


class ModuleEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.target = self.root / "target.exe"
        self.build = self.root / "build.exe"
        self.target.write_bytes(image(LINKED, 0x1010, second_rva=0x1030, first=(SECOND, 0x1000),
                                      extra=[(record(0x700004, 0x401010, 0x700000), 0x1080), (b"Example\0", 0x1070)],
                                      relocations=POINTER_FIELDS))
        self.build.write_bytes(image(LINKED, 0x1030, second=CHANGED, second_rva=0x1050, first=(SECOND, 0x1010),
                                     extra=[(record(0x441104, 0x401030, 0x441100), 0x10A0), (b"Example\0", 0x1090)],
                                     relocations=POINTER_FIELDS))
        self.obj = self.root / "module.obj"
        self.obj.write_bytes(synth.build_coff(UNLINKED + SECOND, [(DESTRUCTOR, 0, True), ("??0Example@@QAE@XZ", 11, True)],
                                              relocations=[(1, 0x14), (6, 0x06)]))
        self.map = self.root / "build.map"
        self.map.write_text(" Address         Publics by Value\n\n 0001:00000030       %s  00401030 f i   module.obj\n"
                            " 0001:00000050       ??0Example@@QAE@XZ  00401050 f i   module.obj\n"
                            " 0002:000000a0       ?classExample@@2UCRuntimeClass@@B  004010a0     module.obj\n"
                            " 0003:00000090       ??_C@_07Example?$AA@  00401090     module.obj\n" % DESTRUCTOR, encoding="latin-1")
        self.members = self.root / "members.json"
        self.members.write_text(json.dumps([
            {"name": ALIAS, "entry": "00401010", "size": 11}, {"name": "??0Example@@QAE@XZ", "entry": "00401030", "size": 3},
            {"name": "?Absent@@YAXXZ", "entry": "00401028", "size": 2},
            {"name": "?classExample@@2UCRuntimeClass@@B", "entry": "00401080", "size": 24, "kind": "data"},
            {"name": "??_C@_07Example?$AA@", "entry": "00401070", "size": 8, "kind": "data"},
            # not listed in any map: the function before the second one, and data 0x18 after the record
            {"name": "$E9", "entry": "00401000", "size": 3, "before": {"symbol": DESTRUCTOR, "index": 1}},
            {"name": "__real", "entry": "00401098", "size": 8, "kind": "data", "from": {"symbol": "?classExample@@2UCRuntimeClass@@B", "offset": 24}}]),
            encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def run_tool(self, *extra):
        return subprocess.run([sys.executable, str(TOOLS / "module_evidence.py"), *map(str, extra)],
                              capture_output=True, text=True, check=False)

    def test_object_diagnostic_and_linked_exact_credit_are_separate(self):
        rows = module_evidence.compare_module(self.target, module_evidence.load_members(self.members), self.obj,
                                              self.build, module_evidence.map_addresses(self.map), pad=16)
        first, second, absent = rows[:3]
        self.assertEqual([row["name"] for row in rows[:3]], [ALIAS, "??0Example@@QAE@XZ", "?Absent@@YAXXZ"])
        self.assertEqual(module_evidence.load_members(self.members)[3]["kind"], "data")
        # the alias names the destructor the object defines; both relocations are masked, the rest is equal
        self.assertEqual((first["object"]["exact"], first["object"]["exact_outside_masks"], first["object"]["masked_bytes"],
                          first["object"]["equal_unmasked_bytes"], first["object"]["compared_unmasked_bytes"],
                          first["object"]["relocations"]), (False, True, 8, 3, 3, 2))
        self.assertEqual((second["object"]["exact"], second["object"]["relocations"]), (True, 0))
        self.assertIsNone(absent["object"])
        # linked: the first function is exact, padding included; the changed one is not
        self.assertEqual((first["linked"]["exact"], first["linked"]["exact_with_padding"], first["linked"]["padded_length"],
                          first["linked"]["equal_padded_bytes"]), (True, True, 16, 16))
        self.assertEqual((second["linked"]["exact"], second["linked"]["equal_bytes"], second["linked"]["first_difference"]), (False, 2, 1))
        self.assertEqual(rows[2]["kind"], "code")
        self.assertEqual(module_evidence.functions_before(self.build, 0x401050, 1), [0x401030])
        self.assertEqual(module_evidence.functions_before(self.build, 0x401050, 2), [0x401010, 0x401030])
        self.assertEqual(module_evidence.functions_before(self.build, 0x401050, 3), [0x401000, 0x401010, 0x401030])
        # members without a map entry locate themselves relative to listed symbols
        self.assertEqual((rows[5]["linked"]["address"], rows[5]["linked"]["exact"]), ("00401010", True))
        self.assertEqual((rows[6]["linked"]["address"], rows[6]["linked"]["exact"]), ("004010b8", True))  # record + 24
        unlisted = module_evidence.compare_module(self.target, module_evidence.load_members(self.members), None,
                                                  self.build, {DESTRUCTOR: 0x401030}, pad=16)
        self.assertEqual((unlisted[5]["linked"]["address"], unlisted[6]["linked"]), ("00401010", None))
        self.assertIsNone(absent["linked"])
        # data: the string is exact; in the record only the three plain fields are compared
        cls, string = rows[3]["linked"], rows[4]["linked"]
        self.assertEqual((rows[3]["kind"], cls["exact"], cls["exact_outside_masks"], cls["masked_bytes"],
                          cls["equal_unmasked_bytes"], cls["compared_unmasked_bytes"]), ("data", False, True, 12, 12, 12))
        self.assertEqual((string["exact"], string["masked_bytes"], string["exact_outside_masks"]), (True, 0, True))
        summary = module_evidence.summarize(rows, True)
        self.assertEqual(summary["data"], {"objects": 3, "missing": 0, "exact": 2, "exact_outside_relocations": 3,
                                           "bytes_compared": 28, "bytes_equal": 28, "relocation_bytes": 12})
        self.assertEqual(summary["functions"], 4)
        # the 16 bytes of filler between the two functions are compared when the build has the same gap
        self.assertEqual(tuple(first["gap_after"][key] for key in ("length", "build_length", "exact", "equal_bytes")),
                         (16, 16, True, 16))
        self.assertIsNone(second["gap_after"])
        self.assertEqual(summary["gaps"], {"compared": 1, "exact": 1, "exact_bytes": 16, "layout_differences": 0})
        wider = self.root / "wider.exe"
        wider.write_bytes(image(LINKED, 0x1030, second=CHANGED, second_rva=0x1070))
        rows = module_evidence.compare_module(self.target, module_evidence.load_members(self.members), None, wider,
                                              module_evidence.map_addresses(self.map) | {"??0Example@@QAE@XZ": 0x401070}, pad=16)
        self.assertEqual(rows[0]["gap_after"]["exact"], None)
        self.assertEqual(module_evidence.summarize(rows, True)["gaps"], {"compared": 0, "exact": 0, "exact_bytes": 0,
                                                                        "layout_differences": 1})
        self.assertEqual(summary["object"], {"compared": 2, "missing": 2, "raw_exact": 1, "exact_outside_relocations": 2,
                                             "bytes_compared": 6, "bytes_equal": 6, "relocation_bytes": 8})
        self.assertEqual(summary["linked"], {"compared": 3, "missing": 1, "exact": 2, "exact_bytes": 14,
                                             "exact_with_padding": 2, "exact_with_padding_bytes": 32})
        self.assertIsNone(module_evidence.summarize(rows, False)["linked"])

    def test_public_summary_holds_counts_only_and_private_report_the_rest(self):
        out, public, reports = (self.root / name for name in ("private.json", "public.json", "reports"))
        run = self.run_tool("--target", self.target, "--members", self.members, "--object", self.obj, "--build", self.build,
                            "--map", self.map, "--pad", "16", "--out", out, "--summary", public, "--reports", reports)
        self.assertEqual(run.returncode, 0, run.stderr)
        public_text = public.read_text(encoding="utf-8")
        for private in ("Example", "00401010", "401030", "target_bytes"):
            self.assertNotIn(private, public_text)
        self.assertEqual(json.loads(public_text)["summary"]["object"]["exact_outside_relocations"], 2)
        private = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual([row["name"] for row in private["members"]][0], ALIAS)
        self.assertEqual(private["target"]["size"], self.target.stat().st_size)
        self.assertEqual(private["object"]["size"], self.obj.stat().st_size)
        written = sorted(reports.iterdir())
        self.assertEqual([path.name for path in written], ["00-linked.json", "01-linked.json", "03-linked.json", "04-linked.json",
                                                           "05-linked.json", "06-linked.json"])
        report = json.loads(written[0].read_text(encoding="utf-8"))
        self.assertEqual((report["member"], report["exact"], report["target"]["start"]), (ALIAS, True, "00401010"))
        # the identity block carries digests only: the module's scope, the object and the linked image
        members = module_evidence.load_members(self.members)
        identity = json.loads(public_text)["identity"]
        self.assertEqual(identity, {"module": module_evidence.footprint(members),
                                    "object": module_evidence.digest(self.obj)["sha256"],
                                    "build": module_evidence.digest(self.build)["sha256"]})
        self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["identity"], identity)
        self.assertEqual(module_evidence.footprint([dict(row, name="renamed") for row in members]), identity["module"])
        for changed in (dict(row, size=row["size"] + 1) for row in members):
            self.assertNotEqual(module_evidence.footprint([changed]), identity["module"])
        self.assertNotEqual(module_evidence.footprint(members[1:]), identity["module"])

    def test_relocation_table_reader(self):
        from tools import peinfo
        with open(self.target, "rb") as handle:
            self.assertEqual(peinfo.relocated_addresses(handle), list(POINTER_FIELDS))
        plain = self.root / "plain.exe"
        plain.write_bytes(image(LINKED, 0x1010))
        with open(plain, "rb") as handle:
            self.assertEqual(peinfo.relocated_addresses(handle), [])

    def test_object_only_and_usage_errors(self):
        out = self.root / "object-only.json"
        run = self.run_tool("--target", self.target, "--members", self.members, "--object", self.obj, "--out", out)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIsNone(json.loads(out.read_text(encoding="utf-8"))["summary"]["linked"])
        identity = json.loads(out.read_text(encoding="utf-8"))["identity"]
        self.assertEqual((identity["build"], identity["object"]), (None, module_evidence.digest(self.obj)["sha256"]))
        self.assertEqual(self.run_tool("--target", self.target, "--members", self.members).returncode, 2)
        self.assertEqual(self.run_tool("--target", self.target, "--members", self.members, "--object", self.obj,
                                       "--build", self.build).returncode, 2)
        self.assertEqual(self.run_tool("--target", self.members, "--members", self.members, "--object", self.obj,
                                       "--out", out).returncode, 3)
        self.assertEqual(self.run_tool("--target", self.target, "--members", self.members, "--object", self.map,
                                       "--out", out).returncode, 3)


if __name__ == "__main__":
    unittest.main()
