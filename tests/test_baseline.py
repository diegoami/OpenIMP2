import csv
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from tools.ghidra import run_baseline as rb
from tests import synth

GHIDRA = Path("/synthetic/Ghidra")
HEAP_ENV = {"JAVA_HOME": "/synthetic/jdk"}


def report(rows, **overrides):
    """Build a baseline_full.json-style report that agrees with the listing rows."""
    value = {
        "schema": 1, "tool": "DecompBaseline.java",
        "ghidra": {"version": "12.2", "release": "PUBLIC", "java": "25"},
        "configuration": {"analysis": "Ghidra default auto-analysis", "pre_script": None},
        "program": {"name": "toy.exe", "language": "x86:LE:32:default", "compiler_spec": "windows",
                    "image_base": "0x00400000", "md5": "md5", "sha256": "sha", "path": "/synthetic/private/toy.exe"},
        "timeout_seconds": 20,
        "functions": {"internal": len(rows), "import_thunk": 15, "thunk": 1, "external": 0},
        "outcomes": {name: sum(row["outcome"] == name for row in rows)
                     for name in ("ok", "timeout", "error", "not_attempted")},
        "internal_by_block": {".text": len(rows)},
        "bytes": {"eligible_body_bytes": sum(row["size"] for row in rows),
                  "ok_body_bytes": sum(row["size"] for row in rows if row["outcome"] == "ok"),
                  "largest_eligible_body": max([row["size"] for row in rows], default=0)},
        "decompile_seconds": 1.5, "elapsed_seconds": 2.0, "cancelled": False,
    }
    value.update(overrides)
    return value


def rows(*outcomes):
    return [{"address": "%08x" % (0x401000 + 16 * index), "size": 16 + index, "block": ".text", "execute": "1",
             "flags": "", "outcome": outcome, "ms": "1", "detail": ""} for index, outcome in enumerate(outcomes)]


def listing(data):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(data[0]))
    writer.writeheader()
    writer.writerows(data)
    return buffer.getvalue()


class VerifyTests(unittest.TestCase):
    def test_consistent_report_passes(self):
        for outcomes in (("ok", "ok", "ok"), ("ok", "timeout", "error"), ("ok",)):
            self.assertEqual(rb.verify(report(rows(*outcomes)), rows(*outcomes)), [])

    def test_each_disagreement_is_named(self):
        good = rows("ok", "timeout", "ok")
        base = report(good)
        cases = {
            "rows": (base, rows("ok", "timeout")),
            "outcomes": (report(good, outcomes={name: 3 for name in ("ok", "timeout", "error", "not_attempted")}), good),
            "eligible": (report(good, bytes={"eligible_body_bytes": 1, "ok_body_bytes": 1, "largest_eligible_body": 1}), good),
            "duplicate": (base, rows("ok") + rows("ok")),
            "block": (report(good, internal_by_block={".text": 1, ".rdata": 2}), good),
        }
        for name, (value, data) in cases.items():
            problems = rb.verify(value, data)
            self.assertTrue(problems, name)
        mismatched = rows("ok", "ok")
        value = report(mismatched)
        value["bytes"]["ok_body_bytes"] += 1
        self.assertTrue(any("ok body" in problem for problem in rb.verify(value, mismatched)))

    def test_aggregate_hides_private_path_and_compare_reports_changes(self):
        good = rows("ok", "ok")
        value = report(good)
        self.assertNotIn("path", rb.aggregate(value)["program"])
        self.assertEqual(rb.compare(report(rows("ok", "ok")), value), {})
        changed = report(rows("ok", "timeout"))
        changes = rb.compare(changed, value)
        self.assertEqual(changes["outcomes"]["ok"], [2, 1])
        self.assertEqual(changes["outcomes"]["timeout"], [0, 1])
        other = dict(value, program=dict(value["program"], sha256="other"))
        self.assertEqual(rb.compare(other, value), {"program": "different executable digest"})

    def test_read_rows(self):
        data = rows("ok", "error")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "functions.csv"
            path.write_text(listing(data), encoding="utf-8")
            parsed = rb.read_rows(path)
        self.assertEqual([row["size"] for row in parsed], [16, 17])
        self.assertEqual([row["outcome"] for row in parsed], ["ok", "error"])


class CommandTests(unittest.TestCase):
    def test_invocation_and_heap(self):
        with mock.patch.dict(rb.os.environ, HEAP_ENV, clear=True):
            args, environment = rb.command(GHIDRA, Path("/p"), "Proj", Path("/e/game.exe"), Path("/o"), 30, "3G", 4)
        launcher = "analyzeHeadless.bat" if rb.os.name == "nt" else "analyzeHeadless"
        self.assertEqual(args[:4], [str(GHIDRA / "support" / launcher), str(Path("/p")), "Proj", "-import"])
        self.assertIn("DecompBaseline.java", args)
        self.assertEqual(args[args.index("DecompBaseline.java") + 1: args.index("DecompBaseline.java") + 3],
                         [str(Path("/o")), "30"])
        self.assertEqual(args[-2:], ["-max-cpu", "4"])
        self.assertEqual(environment["JAVA_TOOL_OPTIONS"], "-Xmx3G")
        self.assertNotIn("SeedIlt.java", args)
        with mock.patch.dict(rb.os.environ, HEAP_ENV, clear=True):
            seeded, _ = rb.command(GHIDRA, Path("/p"), "Proj", Path("/e/game.exe"), Path("/o"), 30, "3G", 4, True)
        self.assertEqual(seeded[seeded.index("-preScript") + 1], "SeedIlt.java")
        self.assertLess(seeded.index("-preScript"), seeded.index("DecompBaseline.java"))
        with tempfile.TemporaryDirectory() as tmp:
            seeds = Path(tmp) / "seeds.txt"
            seeds.write_text("# comment\n004996b0\n\n0x49b6c0 # trailing comment\n499770\n", encoding="utf-8")
            self.assertEqual(rb.count_seeds(seeds), 3)
            seeds.write_text("not an address\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                rb.count_seeds(seeds)
            with mock.patch.dict(rb.os.environ, HEAP_ENV, clear=True):
                both, _ = rb.command(GHIDRA, Path("/p"), "Proj", Path("/e/game.exe"), Path("/o"), 30, "3G", 4, True, seeds)
                only, _ = rb.command(GHIDRA, Path("/p"), "Proj", Path("/e/game.exe"), Path("/o"), 30, "3G", 4, False, seeds)
        scripts = [both[index + 1] for index, item in enumerate(both) if item == "-preScript"]
        self.assertEqual(scripts, ["SeedIlt.java", "SeedAddresses.java"])
        self.assertEqual(both[both.index("SeedAddresses.java") + 1], str(seeds))
        self.assertLess(both.index("SeedAddresses.java"), both.index("DecompBaseline.java"))
        self.assertEqual([only[index + 1] for index, item in enumerate(only) if item == "-preScript"], ["SeedAddresses.java"])

    def test_requires_java(self):
        with mock.patch.dict(rb.os.environ, {}, clear=True), mock.patch.object(rb.shutil, "which", lambda name: None):
            self.assertEqual(rb.command(GHIDRA, Path("/p"), "P", Path("/e"), Path("/o"), 30, "1G", None)[0], None)


if __name__ == "__main__":
    unittest.main()
