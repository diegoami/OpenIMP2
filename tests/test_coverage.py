import array
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

from tests import synth
from tools import coverage, peinfo

TOOLS = Path(__file__).resolve().parents[1] / "tools"


def two_builds():
    """Return (symbol addresses of an older build, entry addresses of a newer build, truth)."""
    starts, address = [], 0x401000
    for index in range(60):
        starts.append(address)
        address += 0x80 + 0x10 * (index % 7)
    labels = [start + 0x30 for start in starts[:8]]  # non-function symbols inside code
    symbols = sorted(starts + labels)
    truth = {start: start + 0x40 * (index > 20) + 0x30 * (index > 40)
             for index, start in enumerate(starts) if index not in (5, 33)}
    entries = sorted(list(truth.values()) + [0x40F000 + 0x100 * k for k in range(10)])
    return symbols, entries, truth


class AlignmentTests(unittest.TestCase):
    def test_realignment_recovers_shifted_functions_and_rejects_labels(self):
        symbols, entries, truth = two_builds()
        shifts = coverage.candidate_shifts(symbols, entries, -4096, 262144, 10)
        matches, chosen, breakpoints, _ = coverage.align(symbols, entries, shifts, 3.0)
        correct = sum(1 for s, e in matches if symbols[s] in truth and entries[e] == truth[symbols[s]])
        self.assertEqual((len(matches), correct, breakpoints), (len(truth), len(truth), 2))
        self.assertEqual(sorted(shifts[chosen[i]] for i in range(len(symbols)))[-1], 0x70)

    def test_null_model_finds_almost_nothing(self):
        symbols, entries, _ = two_builds()
        shifts = coverage.candidate_shifts(symbols, entries, -4096, 262144, 10)
        null = coverage.null_model(symbols, entries, shifts, 3.0, 3, 7)
        self.assertLessEqual(null["max_matches"], 3)
        self.assertEqual(null, coverage.null_model(symbols, entries, shifts, 3.0, 3, 7))

    def test_assess_reports_distinct_sets(self):
        symbols, entries, truth = two_builds()
        shifts = coverage.candidate_shifts(symbols, entries, -4096, 262144, 10)
        result = coverage.assess(symbols, entries, shifts, 3.0)
        result.pop("matches")
        self.assertEqual(result["status"], "measured")
        self.assertEqual(result["exact_address_matches"], sum(1 for s in symbols if s in entries))
        self.assertEqual((result["aligned_matches"], result["matched_entries"]), (len(truth), len(truth)))
        self.assertEqual(result["ambiguous_entries_with_several_symbols"], 0)
        self.assertEqual(result["rejected_symbols_not_on_an_entry"], len(symbols) - len(truth))
        self.assertEqual(result["unmatched_entries"], len(entries) - len(truth))

    def test_duplicate_addresses_are_counted_once_and_flagged_ambiguous(self):
        symbols = [0x1000, 0x1000, 0x1100, 0x1200]  # two names share one address
        entries = [0x1000, 0x1100, 0x1200, 0x1300]
        result = coverage.assess(symbols, entries, [0], 3.0)
        self.assertEqual((result["aligned_matches"], result["matched_entries"],
                          result["ambiguous_entries_with_several_symbols"], result["unmatched_entries"]), (4, 3, 1, 1))

    def test_missing_inputs_are_unknown_never_zero(self):
        symbols, entries, _ = two_builds()
        for case in (coverage.assess([], entries, [0], 3.0), coverage.assess(symbols, [], [64], 3.0),
                     coverage.assess(symbols, entries, [], 3.0)):
            self.assertEqual(case["status"], "unknown", case)
            self.assertNotIn("fraction_of_symbols_matched", case)

    def test_jump_table_targets_are_parsed_from_the_image(self):
        # one padding byte, then three 5-byte stubs targeting 0x40, 0x80, 0xc0 inside .text
        stubs = b"".join(b"\xe9" + struct.pack("<i", 0x40 * (k + 1) - (6 + 5 * k)) for k in range(3))
        image = synth.build_pe32(text=b"\xcc" + stubs + b"\x90" * 8)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "toy.exe"
            path.write_bytes(image)
            with open(path, "rb") as handle:
                info = peinfo.summarize(handle)
                handle.seek(0)
                data = handle.read()
            targets, table_end = coverage.ilt_targets(data, info["sections"], info["image_base"])
            self.assertEqual(targets, [0x401000 + 0x40 * (k + 1) for k in range(3)])
            self.assertEqual(table_end, 0x401000 + 1 + 15)
            self.assertEqual(coverage.ilt_targets(synth.build_pe32(), info["sections"], info["image_base"]), ([], 0x401000))


class CorroborationTests(unittest.TestCase):
    strings = {0x5000: b"D:\\Src\\Thing.cpp".decode(), 0x5020: "_toy_do", 0x5040: "Other.cpp"}

    def body(self, *references):
        return b"".join(struct.pack("<I", value) for value in references) + b"\xc3"

    def test_verdicts_from_referenced_strings(self):
        self.assertEqual(coverage.corroborate(self.body(0x5020), "_toy_do", "Thing.obj", self.strings), "name_string")
        self.assertEqual(coverage.corroborate(self.body(0x5000), "?Do@CFoo@@QAEXXZ", "lib:Thing.obj", self.strings),
                         "own_source_file")
        self.assertEqual(coverage.corroborate(self.body(0x5040), "_x", "Else.obj", self.strings), "other_source_file")
        self.assertEqual(coverage.corroborate(self.body(0x6000), "_x", "Thing.obj", self.strings), "undetermined")
        self.assertEqual(coverage.corroborate(self.body(0x5020), "?Do@CFoo@@QAEXXZ", "Thing.obj", self.strings), "undetermined")

    def test_undecorate(self):
        self.assertIn("CFoo::Do", coverage.undecorate("?Do@CFoo@@QAEXXZ"))
        self.assertIn("main", coverage.undecorate("_main"))
        self.assertEqual(coverage.undecorate("__imp__f")[1], "imp__f")

    def test_sample_is_seeded_and_spread_over_objects(self):
        matches = [(index, index) for index in range(20)]
        objects = ["a.obj"] * 12 + ["b.obj"] * 5 + ["c.obj"] * 3
        first = coverage.sample(matches, objects, 6, 1)
        self.assertEqual(first, coverage.sample(matches, objects, 6, 1))
        self.assertEqual(len(first), 6)
        self.assertEqual(len({objects[matches[index][0]] for index in first}), 3)
        self.assertEqual(len(coverage.sample(matches, objects, 100, 1)), 20)


class BreakdownTests(unittest.TestCase):
    def test_object_groups_and_breakdown(self):
        groups = {"UMap.obj": "game", "nafxcw:wincore.obj": "mfc", "libcmt:cvt.obj": "crt",
                  "kernel32:KERNEL32.dll": "imports", "dxguid:dxguid.obj": "other_library",
                  "<common>": "common", None: "unassigned"}
        for name, group in groups.items():
            self.assertEqual(coverage.object_group(name), group, name)
        meta = [{"object": "a.obj", "flag": "f"}, {"object": "nafxcw:x.obj", "flag": "f"},
                {"object": "b.obj", "flag": None}]
        report = coverage.breakdown(meta, [(0, 0), (2, 1)], array.array("i", [0, 0, 0]), [0], [0x1000, 0x1100])
        self.assertEqual(report["game"], {"symbols": 2, "flagged_functions": 1, "matched": 2, "matched_flagged": 1,
                                          "matched_fraction": 1.0})
        self.assertEqual((report["mfc"]["matched"], report["mfc"]["matched_fraction"]), (0, 0.0))


class CliTests(unittest.TestCase):
    def test_missing_map_reports_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            exe = root / "toy.exe"
            exe.write_bytes(synth.build_pe32())
            listing = root / "functions.csv"
            listing.write_text("address,size,block,execute,flags,outcome,ms,detail\n00401000,16,.text,1,,ok,1,\n")
            result = subprocess.run([sys.executable, str(TOOLS / "coverage.py"), "--functions", str(listing),
                                     "--exe", str(exe)], capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1)
            report = json.loads(result.stdout)
            self.assertEqual(report["name_attribution"]["status"], "unknown")
            self.assertIsNone(report["name_attribution"]["numerator"])
            self.assertEqual(report["function_discovery"]["eligible_entries"], 1)
            nothing = subprocess.run([sys.executable, str(TOOLS / "coverage.py")], capture_output=True, text=True)
            self.assertEqual((nothing.returncode, json.loads(nothing.stdout)["function_discovery"]["status"]), (1, "unknown"))


if __name__ == "__main__":
    unittest.main()
