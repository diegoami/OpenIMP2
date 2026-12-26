import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.preflight import inventory


class PreflightTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "Example Install"
        self.root.mkdir()

    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, str(Path(__file__).resolve().parents[1] / "tools/preflight.py"),
             "--root", str(path)], capture_output=True, text=True, check=False
        )

    def test_inventory(self):
        data = self.root / "Data"
        data.mkdir()
        for name in ("Test.EXE", "dummy.map", "Manual.pdf", "A.RsRc", "ignored.txt"):
            (data / name).write_bytes(b"synthetic")
        before = {p: p.read_bytes() for p in data.iterdir()}
        result = self.run_cli(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "counts": {"executables": 1, "linker_map_candidates": 1,
                       "manual_candidates": 1, "resource_candidates": 1},
            "skipped_links": 0,
        })
        self.assertEqual(before, {p: p.read_bytes() for p in data.iterdir()})
        self.assertNotIn(str(self.root), result.stdout)

    def test_empty_and_missing(self):
        self.assertEqual(self.run_cli(self.root).returncode, 1)
        result = self.run_cli(self.root / "absent")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn(str(self.root), result.stderr)

    def test_no_link_traversal(self):
        try:
            (self.root / "loop").symlink_to(self.root, target_is_directory=True)
        except OSError as exc:
            self.skipTest(str(exc))
        self.assertEqual(inventory(self.root)["skipped_links"], 1)
