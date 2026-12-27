import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import synth
from tools import peinfo
from tools.fingerprint import PinError, differences, load_pin, manifest, store
from tools.inspect_inputs import classify, inspect, listing_id, summary

TOOLS = Path(__file__).resolve().parents[1] / "tools"
STAMP = 0x20000000
MAP_TEXT = (" Toy(DB)\n\n Timestamp is 11111111 (Mon Jan 01 00:00:00 2035)\n\n"
            " Preferred load address is 00400000\n\n Start         Length     Name                   Class\n"
            " 0001:00000000 00000100H .text                  CODE\n\n"
            " Address         Publics by Value              Rva+Base               Lib:Object\n\n"
            " 0001:00000000       _main                     00401000 f   main.obj\n").encode()


def image(**options):
    return synth.build_pe32(**options)


class PEInfoTests(unittest.TestCase):
    def read(self, data):
        return peinfo.summarize(io.BytesIO(data))

    def test_headers_sections_and_counts(self):
        info = self.read(image(timestamp=STAMP, linker=(5, 10), import_dlls=3, export_functions=2))
        self.assertEqual((info["format"], info["machine"], info["linker_version"]), ("PE32", "x86", "5.10"))
        self.assertEqual((info["timestamp"], info["image_base"], info["entry_rva"], info["entry_va"]),
                         (STAMP, 0x400000, 0x1000, 0x401000))
        self.assertEqual([s["name"] for s in info["sections"]], [".text", ".rsrc", ".idata"])
        self.assertIn("executable", info["sections"][0]["flags"])
        self.assertEqual(info["counts"], {"import_dlls": 3, "export_functions": 2, "resource_types": {"16": 1}})
        self.assertIsNone(info["rich_header"])

    def test_version_info_quirks(self):
        info = self.read(image(file_version=(5, 6, 7, 8), product_version=(1, 0, 0, 3)))
        version = info["version_info"]
        self.assertEqual((version["file_version"], version["product_version"]), ("5.6.7.8", "1.0.0.3"))
        self.assertEqual(version["strings"]["CompanyName"], "Synthetic")
        self.assertEqual(version["translations"], [[0x409, 0x4B0]])
        self.assertIsNone(self.read(image(version=False))["version_info"])

    def test_rich_header_decoding_and_padding(self):
        rich = synth.rich_header([(0x0B, 8168, 7), (0, 0, 42)], leading_pad=3)
        info = self.read(image(rich=rich))
        entries = [(e["product_id"], e["build"], e["count"]) for e in info["rich_header"]["entries"]]
        self.assertEqual(entries, [(0x0B, 8168, 7), (0, 0, 42)])
        merged = synth.rich_header([(4, 8168, 2), (4, 8168, 3)])
        self.assertEqual([(e["count"]) for e in self.read(image(rich=merged))["rich_header"]["entries"]], [5])

    def test_rejects_non_pe_and_truncated(self):
        for data in (b"", b"MZ" + b"\0" * 100, b"RIFF....", image()[:0x80]):
            with self.assertRaises(peinfo.PEError, msg=data[:8]):
                self.read(data)


class Workspace(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.install = self.home / "Example Install"
        (self.install / "Data").mkdir(parents=True)
        self.out = self.home / "private"

    def run_cli(self, tool, *args):
        return subprocess.run([sys.executable, str(TOOLS / tool), *map(str, args)],
                              capture_output=True, text=True, check=False, cwd=self.home)

    def write(self, relative, data):
        path = self.install / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path


class FingerprintTests(Workspace):
    def test_identical_file_gives_identical_manifest(self):
        game = self.write("Game.exe", image(timestamp=STAMP, linker=(5, 10)))
        first = manifest(game, "game")
        self.assertEqual(first, manifest(game, "game"))
        self.assertEqual(first["size"], game.stat().st_size)
        self.assertEqual(first["pe"]["timestamp"], STAMP)
        self.assertNotIn(str(game), json.dumps(first))
        target = store(first, self.out)
        stored = target.read_bytes()
        store(manifest(game, "game"), self.out)
        self.assertEqual(target.read_bytes(), stored)
        self.assertEqual(target.name, first["sha256"] + ".json")
        store(manifest(game, "another label"), self.out)      # a stored manifest is never modified
        self.assertEqual(target.read_bytes(), stored)
        self.assertEqual(load_pin(target), first)

    def test_changed_file_changes_identity(self):
        game = self.write("Game.exe", image())
        before = manifest(game)
        game.write_bytes(image(timestamp=STAMP + 1))
        after = manifest(game)
        self.assertNotEqual(before["sha256"], after["sha256"])
        self.assertEqual(differences(after, before), ["pe", "sha256"])
        self.assertEqual(differences(manifest(game, "other label"), after), [])

    def test_cli_exit_codes_and_quiet_path_handling(self):
        self.write("Game.exe", image())
        self.write("Notes.txt", b"not an image")
        result = self.run_cli("fingerprint.py", "--exe", self.install / "Game.exe", "--out", self.out)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["size"], (self.install / "Game.exe").stat().st_size)
        self.assertEqual(self.run_cli("fingerprint.py", "--exe", self.install / "Notes.txt", "--out", self.out,
                                      "--quiet").returncode, 1)
        missing = self.run_cli("fingerprint.py", "--exe", self.install / "absent.exe", "--out", self.out)
        self.assertEqual(missing.returncode, 2)
        self.assertNotIn(str(self.install), missing.stderr)
        directory = self.run_cli("fingerprint.py", "--exe", self.install, "--out", self.out)
        self.assertEqual(directory.returncode, 2)

    def test_compare_detects_a_switched_target(self):
        game = self.write("Game.exe", image())
        pinned = store(manifest(game, "pinned"), self.out)
        pinned_bytes = pinned.read_bytes()
        same = self.run_cli("fingerprint.py", "--exe", game, "--out", self.out, "--compare", pinned)
        self.assertEqual((same.returncode, "IDENTICAL" in same.stdout), (0, True))
        game.write_bytes(image(linker=(5, 10)))
        switched = self.run_cli("fingerprint.py", "--exe", game, "--out", self.out, "--compare", pinned)
        self.assertEqual((switched.returncode, "DIFFERS" in switched.stdout), (3, True))
        self.assertEqual(pinned.read_bytes(), pinned_bytes)

    def test_compare_with_a_missing_pin_stores_nothing(self):
        game = self.write("Game.exe", image())
        derived = self.out / "fingerprints" / (manifest(game)["sha256"] + ".json")
        for pin in (derived, self.out / "pins" / "absent.json"):
            result = self.run_cli("fingerprint.py", "--exe", game, "--out", self.out, "--compare", pin)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertNotIn(str(self.out), result.stderr)
            self.assertFalse(pin.exists(), pin)
        self.assertFalse((self.out / "fingerprints").exists())

    def test_compare_with_a_malformed_pin_changes_nothing(self):
        game = self.write("Game.exe", image())
        good = json.dumps(manifest(game, "pinned"))
        broken = ["", "not json", "[]", '"a string"',
                  json.dumps({"sha256": "ab" * 32, "size": -1}),
                  json.dumps({"sha256": "AB" * 32, "size": 10}),
                  json.dumps({"sha256": "ab" * 32}),
                  json.dumps({"size": 10})]
        for index, text in enumerate(broken):
            pin = self.out / "pins" / ("broken%d.json" % index)
            pin.parent.mkdir(parents=True, exist_ok=True)
            pin.write_text(text, encoding="utf-8")
            before = pin.read_bytes()
            result = self.run_cli("fingerprint.py", "--exe", game, "--out", self.out, "--compare", pin)
            self.assertEqual(result.returncode, 2, (text, result.stderr))
            self.assertEqual(pin.read_bytes(), before, text)
        self.assertTrue(json.loads(good))   # the reference record itself is well formed
        self.assertFalse((self.out / "fingerprints").exists())

    def test_compare_keeps_a_labeled_pin_byte_for_byte(self):
        game = self.write("Game.exe", image())
        pinned = store(manifest(game, "pinned"), self.out)
        before = pinned.read_bytes()
        self.assertIn('"pinned"', before.decode())
        for extra in ([], ["--label", "other"], ["--quiet"]):
            result = self.run_cli("fingerprint.py", "--exe", game, "--out", self.out, "--compare", pinned, *extra)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(pinned.read_bytes(), before, extra)
        elsewhere = self.out / "pins" / "game.json"
        elsewhere.parent.mkdir(parents=True, exist_ok=True)
        elsewhere.write_bytes(before)
        result = self.run_cli("fingerprint.py", "--exe", game, "--label", "other", "--out", self.out, "--compare", elsewhere)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(elsewhere.read_bytes(), before)
        self.assertEqual(pinned.read_bytes(), before)

    def test_compare_with_a_conflicting_pin_keeps_the_pin(self):
        game = self.write("Game.exe", image())
        pin = self.out / "pins" / "other.json"
        pin.parent.mkdir(parents=True, exist_ok=True)
        stored = store(manifest(self.write("Other.exe", image(timestamp=STAMP + 9)), "other"), self.out)
        pin.write_bytes(stored.read_bytes())
        before = pin.read_bytes()
        result = self.run_cli("fingerprint.py", "--exe", game, "--out", self.out, "--compare", pin)
        self.assertEqual((result.returncode, "DIFFERS" in result.stdout), (3, True))
        self.assertEqual(pin.read_bytes(), before)
        self.assertEqual(stored.read_bytes(), before)


class InspectInputsTests(Workspace):
    def populate(self):
        self.write("Game.exe", image(timestamp=1))
        self.write("uninstall.exe", image(timestamp=2, version=False))
        self.write("Data/Region/layer.map", b"\xff" * 4096)
        self.write("Data/Game.map", MAP_TEXT)
        self.write("Manual.pdf", b"%PDF-1.2\n%synthetic\n")
        self.write("Readme.txt", b"synthetic readme\n")
        self.write("Data/Art.rsrc", b"rsrc\x03\0\0\0" + b"\0" * 64)
        self.write("Zebra.txt", b"z\n")
        self.write("apple.txt", b"a\n")

    def test_summary_hides_names_and_listing_is_stable(self):
        self.populate()
        listing = inspect(self.install)
        report = summary(listing)
        self.assertEqual(report["files"], 9)
        self.assertEqual(report["by_category"]["executables"], {"pe-image": 2})
        self.assertEqual(report["by_category"]["linker_map_candidates"], {"binary": 1, "linker-map": 1})
        self.assertEqual(report["by_category"]["manual_candidates"], {"pdf": 1})
        self.assertEqual(report["by_category"]["resource_candidates"], {"resource-archive": 1})
        paths = [record["path"] for record in listing["files"]]
        self.assertEqual(paths, sorted(paths))
        self.assertLess(paths.index("Zebra.txt"), paths.index("apple.txt"))
        self.assertEqual(listing_id(listing), listing_id(inspect(self.install)))
        result = self.run_cli("inspect_inputs.py", "--root", self.install, "--out", self.out)
        self.assertEqual(result.returncode, 0, result.stderr)
        printed = json.loads(result.stdout)
        for name in ("Game.exe", "layer.map", "Game.map", "Manual.pdf", "Example Install"):
            self.assertNotIn(name, result.stdout)
        self.assertEqual(printed["listing_id"], listing_id(listing))
        stored = json.loads(Path(printed["listing"]).read_text(encoding="utf-8"))
        self.assertEqual(sorted(r["path"] for r in stored["files"])[-1], "uninstall.exe")
        self.write("Readme.txt", b"synthetic readme, edited\n")
        self.assertNotEqual(listing_id(inspect(self.install)), printed["listing_id"])

    def test_errors(self):
        self.populate()
        self.assertEqual(self.run_cli("inspect_inputs.py", "--root", self.install / "absent", "--out",
                                      self.out).returncode, 2)
        inside = self.run_cli("inspect_inputs.py", "--root", self.install, "--out", self.install / "private")
        self.assertEqual((inside.returncode, inside.stderr.strip() == ""), (2, False))
        self.assertFalse((self.install / "private").exists())
        empty = self.home / "empty"
        empty.mkdir()
        self.assertEqual(self.run_cli("inspect_inputs.py", "--root", empty, "--out", self.out).returncode, 1)

    def test_classify_kinds(self):
        cases = {"a.exe": image(), "b.txt": b"plain text\n", "c.map": MAP_TEXT, "d.bin": b"\0\1\2",
                 "e.pdf": b"%PDF-1.4\n", "f.wav": b"RIFF\0\0\0\0WAVE", "g.old": b"MZ" + b"\0" * 64}
        kinds = {}
        for name, data in cases.items():
            kinds[name] = classify(self.write(name, data))
        self.assertEqual(kinds, {"a.exe": "pe-image", "b.txt": "text", "c.map": "linker-map", "d.bin": "binary",
                                 "e.pdf": "pdf", "f.wav": "riff", "g.old": "mz-unknown"})


if __name__ == "__main__":
    unittest.main()
