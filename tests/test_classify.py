import hashlib
import io
import json
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import classify, peinfo

ROOT = Path(__file__).resolve().parents[1]
HEADER = "address,size,block,execute,flags,outcome,ms\n"
# Where the section table starts, where directory 12 (the IAT) sits and where the .idata row is
# in the synthetic image.
SECTION_TABLE = 0x80 + 24 + 224
TABLE_END = SECTION_TABLE + 40 * 4
IAT_DIRECTORY = 0xF8 + 8 * 12
IDATA_ROW = SECTION_TABLE + 2 * 40


def code_blob():
    """Return an invented .text of 0x200 bytes: filler, a jump table, bodies, padding and undiscovered code."""
    blob = bytearray(b"\xcc" * 0x200)

    def put(offset, payload):
        blob[offset:offset + len(payload)] = payload

    put(0x05, b"\xe9\x10\x00\x00\x00" * 3)          # three jump stubs
    put(0x24, b"\xb8\x00\x00\x00\x00\xc3")           # function A, 6 bytes
    put(0x2a, b"\x90" * 6)                           # its slot padding
    put(0x30, b"\xcc" * 16)                          # filler
    put(0x40, b"\x68\x00\x00\x00\x00\xc3")           # an undiscovered function holding zero bytes
    put(0x46, b"\x90" * 10)                          # its slot padding, followed by filler
    put(0x50, b"\xcc" * 16)                          # filler
    put(0x60, b"\x33\xc0\xcc\xcc\xcc\xc3")           # undiscovered code with a short INT3 run inside it
    put(0x66, b"\xcc" * 16)                          # filler
    put(0x76, b"\x8b\x44\x24\x04\xc3")               # function B, 5 bytes
    put(0x7b, b"\x90" * 5)                           # its slot padding, followed directly by C
    put(0x80, b"\x89\x44\x24\x04\xc3" * 3)           # function C, 15 bytes
    put(0x8f, b"\x90")                               # one padding byte the listing leaves outside C
    put(0x90, b"\xcc" * 16)                          # filler
    put(0xa0, b"\x83\xc4\x04\xc3" * 12)              # function X, 48 bytes
    put(0xb0, b"\x33\xc0\xc3\x90\x90\x90\x90\x90")   # function Y, listed inside X
    return bytes(blob)


LISTING = [(0x401005, 5, "ok"),       # a body inside the jump table: not a function of its own
           (0x401024, 6, "ok"),       # A
           (0x401076, 5, "ok"),       # B
           (0x401080, 15, "ok"),      # C
           (0x4010a0, 48, "ok"),      # X
           (0x4010b0, 8, "timeout"),  # Y: owns its bytes although the analyzer timed out on it
           (0x4011b0, 0, "ok"),       # an empty body claims nothing
           (0x4011F0, 32, "ok"),      # runs past the section: clipped to its last 16 bytes
           (0x402000, 4, "ok")]       # outside every code section
PAD3, NOP, FN, UND, ILT, UNC = ("code.pad-int3", "code.pad-nop", "code.function", "code.undiscovered", "code.ilt",
                                 "code.unclassified")
TEXT = 0x400   # where the four-section synthetic image lays out .text (headers rounded to 0x400)
CODE = [(0x000, 0x005, PAD3), (0x005, 0x014, ILT), (0x014, 0x024, PAD3),
        (0x024, 0x02A, FN), (0x02A, 0x030, NOP), (0x030, 0x040, PAD3),
        (0x040, 0x046, UND), (0x046, 0x050, NOP), (0x050, 0x060, PAD3),
        (0x060, 0x066, UND), (0x066, 0x076, PAD3),
        (0x076, 0x07B, FN), (0x07B, 0x080, NOP),
        (0x080, 0x08F, FN), (0x08F, 0x090, NOP), (0x090, 0x0A0, PAD3),
        (0x0A0, 0x0B0, FN), (0x0B0, 0x0B8, FN), (0x0B8, 0x0D0, FN),
        (0x0D0, 0x1F0, PAD3), (0x1F0, 0x200, FN)]
CODE = [(TEXT + low, TEXT + high, cls) for low, high, cls in CODE]


def image(**options):
    return build(code_blob(), **options)


def spans(intervals, low, high):
    return [(start, end, cls) for start, end, cls, _ in intervals if low <= start < high]


def build(blob, **options):
    """Return an invented image whose .text is blob, and its headers."""
    data = synth.build_pe32(text=blob, import_dlls=2, relocations=(0x401025,), **options)
    return data, peinfo.read_headers(io.BytesIO(data))


class PartitionTests(unittest.TestCase):
    def test_every_byte_of_the_file_gets_exactly_one_class(self):
        data, layout_pe = image(trailing=b"\xaa\xbb")
        intervals = classify.partition(data, layout_pe, LISTING)["intervals"]
        self.assertEqual(intervals[0][0], 0)
        self.assertEqual(intervals[-1][1], len(data))
        self.assertTrue(all(first[1] == second[0] for first, second in zip(intervals, intervals[1:])))
        self.assertEqual(spans(intervals, 0, TEXT + 0x200), [
            (0, 0x80, "headers.dos"), (0x80, TABLE_END, "headers.pe"), (TABLE_END, TEXT, "alignment.headers")]
            + CODE)
        self.assertEqual(spans(intervals, TEXT + 0x200, len(data)), [
            (0x600, 0xA00, "resource"), (0xA00, 0xC00, "data.imports"), (0xC00, 0xE00, "reloc"),
            (0xE00, 0xE02, "overlay")])

    def test_function_ownership_padding_and_undiscovered_bytes(self):
        data, layout_pe = image()
        result = classify.partition(data, layout_pe, LISTING)
        self.assertEqual([(start, end, info) for start, end, cls, info in result["intervals"] if cls == FN], [
            (0x424, 0x42A, {"entry": "00401024", "outcome": "ok"}), (0x476, 0x47B, {"entry": "00401076", "outcome": "ok"}),
            (0x480, 0x48F, {"entry": "00401080", "outcome": "ok"}), (0x4A0, 0x4B0, {"entry": "004010a0", "outcome": "ok"}),
            (0x4B0, 0x4B8, {"entry": "004010b0", "outcome": "timeout"}), (0x4B8, 0x4D0, {"entry": "004010a0", "outcome": "ok"}),
            (0x5F0, 0x600, {"entry": "004011f0", "outcome": "ok"})])
        self.assertEqual([(start, end, info) for start, end, cls, info in result["intervals"] if cls == ILT],
                         [(0x405, 0x414, {"stubs": 3})])
        self.assertEqual(result["stats"]["overlaps"], [[0x4B0, 0x4B8, [0x4010A0, 0x4010B0]]])
        self.assertEqual(result["stats"]["functions"], {
            "listed": 9, "in_code_sections": 8, "inside_jump_table": 1, "outside_code_sections": 1,
            "clipped_bytes": 16, "overlap_pairs": 1, "overlapped_bytes": 8})
        self.assertEqual(result["stats"]["jump_table"], {"stubs": 3, "bytes": 15})

    def test_short_int3_runs_are_filler_only_at_the_end_of_a_stretch(self):
        blob = bytearray(code_blob())
        blob[0x1B0:0x1BA] = b"\xc3\xc3\xc3\xcc\xcc\xcc\xc3\xc3\xc3\xc3"   # a short INT3 run inside undiscovered code
        blob[0x1F0:0x1FD] = b"\xc3" * 13                                  # code, then a short INT3 run that ends the section
        blob[0x1FD:0x200] = b"\xcc" * 3
        data, layout_pe = build(bytes(blob))
        intervals = classify.partition(data, layout_pe, [])["intervals"]
        self.assertEqual(spans(intervals, TEXT + 0x1B0, TEXT + 0x200), [
            (0x5B0, 0x5BA, UND), (0x5BA, 0x5F0, PAD3), (0x5F0, 0x5FD, UND), (0x5FD, 0x600, PAD3)])
        longer = classify.partition(data, layout_pe, [], filler_min=64)["intervals"]   # 54 bytes no longer count
        self.assertEqual(spans(longer, TEXT + 0x1B0, TEXT + 0x200), [(0x5B0, 0x5FD, UND), (0x5FD, 0x600, PAD3)])

    def test_import_thunks_are_counted_where_the_code_jumps_through_the_iat(self):
        blob = bytearray(code_blob())
        struct.pack_into("<6s", blob, 0x1C0, b"\xff\x25" + struct.pack("<I", 0x402100))  # a thunk inside a listed body
        struct.pack_into("<6s", blob, 0x1D0, b"\xff\x25" + struct.pack("<I", 0x402104))  # a thunk in undiscovered code
        struct.pack_into("<6s", blob, 0x1B0, b"\xff\x25" + struct.pack("<I", 0x402200))  # jumps outside the IAT
        struct.pack_into("<6s", blob, 0x1A0, b"\xff\x15" + struct.pack("<I", 0x402100))  # a call, not a thunk
        data = bytearray(synth.build_pe32(text=bytes(blob), import_dlls=2))
        struct.pack_into("<II", data, IAT_DIRECTORY, 0x2100, 8)                         # two IAT slots
        data = bytes(data)
        layout_pe = peinfo.read_headers(io.BytesIO(data))
        result = classify.partition(data, layout_pe, LISTING + [(0x4011C0, 6, "ok")])
        self.assertEqual(result["stats"]["import_thunks"], {"code.function": 1, "code.undiscovered": 1})
        summary = classify.summarize(result["intervals"], data, *layout_pe[1:3], result["stats"], {"filler_min": 16})
        self.assertEqual(summary["import_thunks"], {"count": 2, "bytes": 12, "by_class": {"code.function": 1, "code.undiscovered": 1}})
        without = classify.partition(data, layout_pe, [])
        self.assertEqual(classify.import_thunks(without["intervals"], data, 0x400000, [(0, 0)] * 13), {})

    def test_without_a_listing_code_bytes_stay_unclassified(self):
        data, layout_pe = image()
        result = classify.partition(data, layout_pe, None)
        self.assertEqual(spans(result["intervals"], TEXT, TEXT + 0x200),
                         [(0x400, 0x405, UNC), (0x405, 0x414, ILT), (0x414, 0x600, UNC)])
        self.assertEqual(result["stats"]["function_listing"], False)

    def test_section_fill_zero_initialized_tail_and_import_directory(self):
        data = bytearray(synth.build_pe32(text=code_blob(), import_dlls=2))
        struct.pack_into("<I", data, SECTION_TABLE + 8, 0x1F0)         # .text: 16 bytes of fill beyond its virtual size
        struct.pack_into("<I", data, IDATA_ROW + 8, 0x300)             # .idata: a zero-initialized tail of 0x100 bytes
        struct.pack_into("<II", data, IAT_DIRECTORY, 0x2100, 0x40)     # an IAT inside the resource section
        data = bytes(data)
        layout_pe = peinfo.read_headers(io.BytesIO(data))
        result = classify.partition(data, layout_pe, LISTING)
        self.assertEqual(spans(result["intervals"], 0x2D0, 0xA00), [
            (0x2D0, 0x3F0, PAD3), (0x3F0, 0x400, "alignment.section"), (0x400, 0x500, "resource"),
            (0x500, 0x540, "data.imports"), (0x540, 0x800, "resource"), (0x800, 0xA00, "data.imports")])
        memory = classify.memory_regions(layout_pe[1], layout_pe[2])
        self.assertEqual([(row["name"], row["disk_bytes"], row["zero_initialized_bytes"], row["fill_bytes"]) for row in memory], [
            ("headers", 0x200, 0, 0xE00), (".text", 0x200, 0, 0xE00), (".rsrc", 0x400, 0, 0xC00),
            (".idata", 0x200, 0x100, 0xD00)])
        self.assertTrue(all(row["fill_before_bytes"] == 0 for row in memory))

    def test_summary_counts_and_memory_only_bytes(self):
        data, (e_lfanew, fields, sections, entries) = image()
        result = classify.partition(data, (e_lfanew, fields, sections, entries), LISTING)
        summary = classify.summarize(result["intervals"], data, fields, sections, result["stats"], {"filler_min": 16})
        by_class = summary["bytes_by_class"]
        self.assertEqual(sum(by_class.values()), len(data))
        self.assertEqual((by_class[FN], by_class[UND], by_class[NOP], by_class[PAD3]), (90, 12, 22, 373))
        self.assertEqual(summary["zero_bytes_by_class"][UND], 4)  # the zero bytes inside the undiscovered function
        self.assertEqual(summary["code_section"], {
            "sections": 1, "jump_table_bytes": 15, "function_bytes": 90, "padding_bytes": 395, "undiscovered_bytes": 12,
            "undiscovered_intervals": 2, "longest_undiscovered_interval": 6, "unclassified_bytes": 0})
        self.assertEqual(summary["functions"], {
            "listed": 9, "in_code_sections": 8, "inside_jump_table": 1, "outside_code_sections": 1, "clipped_bytes": 16,
            "overlap_pairs": 1, "overlapped_bytes": 8, "jump_table_stubs": 3})
        self.assertEqual(summary["memory_only"]["zero_initialized_bytes"], 0)
        self.assertEqual(summary["memory_only"]["matches_size_of_image"], True)
        self.assertEqual(summary["on_disk_only_bytes"], TEXT - TABLE_END)   # header fill only: no slack, no overlay
        self.assertEqual(summary["checks"], {"covers_file": True, "unassigned_bytes": 0, "overlapping_body_bytes": 8})
        self.assertNotIn("entry", json.dumps(summary))

    def test_gap_between_sections_is_alignment_and_malformed_layout_is_rejected(self):
        data, (e_lfanew, fields, sections, entries) = image(trailing=b"\0" * 0x10)   # room to move the last section
        sections[-1]["raw_offset"] += 0x10  # a hole before the last section
        base = classify.layout(data, e_lfanew, fields, sections, entries)
        self.assertEqual([(start, end, cls) for start, end, cls, _ in base][-2:],
                         [(0xC00, 0xC10, "alignment.gap"), (0xC10, 0xE10, "reloc")])
        sections[-1]["raw_offset"] = 0x9F0  # now it overlaps the section before it
        with self.assertRaises(peinfo.PEError):
            classify.layout(data, e_lfanew, fields, sections, entries)

    def test_interval_helpers(self):
        self.assertEqual(classify.merge([(5, 8), (1, 3), (3, 4), (10, 12)]), [(1, 4), (5, 8), (10, 12)])
        self.assertEqual(classify.subtract([(0, 10), (12, 20)], [(2, 3), (8, 14), (19, 25)]),
                         [(0, 2), (3, 8), (14, 19)])
        self.assertEqual(classify.intersect([(0, 10), (12, 20)], [(5, 13), (18, 30)]), [(5, 10), (12, 13), (18, 20)])


class CommandLineTests(unittest.TestCase):
    def run_tool(self, *arguments):
        return subprocess.run([sys.executable, str(ROOT / "tools" / "classify.py"), *map(str, arguments)],
                              capture_output=True, text=True)

    def test_listing_and_summary_are_written_and_the_digest_is_checked(self):
        data, _ = image(trailing=b"\xaa")
        digest = hashlib.sha256(data).hexdigest()
        with tempfile.TemporaryDirectory() as tmp:
            exe, functions, out, summary = (Path(tmp) / name for name in ("toy.exe", "functions.csv", "private.json", "public.json"))
            exe.write_bytes(data)
            functions.write_text(HEADER + "".join("%08x,%d,.text,1,,%s,1,\n" % row for row in LISTING))
            done = self.run_tool("--exe", exe, "--functions", functions, "--expect-sha256", digest, "--out", out, "--summary", summary)
            self.assertEqual(done.returncode, 0, done.stderr)
            listing = json.loads(out.read_text())
            self.assertEqual(listing["target"], {"sha256": digest, "size": len(data)})
            self.assertEqual(listing["intervals"][4], [0x405, 0x414, ILT, 0x401005, {"stubs": 3}])
            self.assertEqual(listing["intervals"][5][3], 0x401014)   # filler is mapped like any other code byte
            self.assertEqual(listing["intervals"][-1], [0xE00, 0xE01, "overlay", None, {}])   # trailing bytes load nowhere
            self.assertEqual(json.loads(summary.read_text())["bytes_by_class"], listing["summary"]["bytes_by_class"])
            self.assertEqual(json.loads(done.stdout)["function_listing"], "supplied")
            refused = self.run_tool("--exe", exe, "--expect-sha256", "0" * 64)
            self.assertEqual((refused.returncode, json.loads(done.stdout)["target"]["sha256"]), (2, digest))
            missing = self.run_tool("--exe", exe, "--summary", summary)
            self.assertEqual((missing.returncode, json.loads(missing.stdout)["function_listing"]), (0, "missing"))
            self.assertEqual(json.loads(summary.read_text())["bytes_by_class"][UNC], 0x200 - 15)


if __name__ == "__main__":
    unittest.main()
