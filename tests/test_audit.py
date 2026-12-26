import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.audit_tracked import audit, content_findings, path_findings

TOOLS = Path(__file__).resolve().parents[1] / "tools"


def hex_dump():
    return "".join("%08x  %s\n" % (offset, " ".join("%02x" % ((offset + i) & 255) for i in range(16)))
                   for offset in range(0, 16 * 10, 16))


def map_rows():
    return "".join(" 0001:%08x       sym%d                     %08x f   unit%d.obj\n" % (i * 16, i, 0x401000 + i * 16, i)
                   for i in range(10))


def pseudocode():
    body = "void %s%08x(void) {\n  undefined4 local = 1;\n  %s%08x(local);\n}\n"
    return "".join(body % ("FUN_", 0x401000 + i * 16, "FUN_", 0x401000 + ((i + 1) % 4) * 16) for i in range(4))


def decorated():
    return "\n".join("?Name%d@@YAHH@Z" % i for i in range(50)) + "\n"


def machine_paths():
    return "see " + "/ho" + "me/alice/x, " + "/m" + "nt/c/y and " + "\\\\w" + "sl.localhost\\z\n"


class ContentRuleTests(unittest.TestCase):
    def test_rules_fire_on_invented_content_only(self):
        self.assertEqual(content_findings(hex_dump().encode()), ["hex-dump-content"])
        self.assertEqual(content_findings(map_rows().encode()), ["map-listing-content"])
        self.assertEqual(content_findings(pseudocode().encode()), ["decompiler-output-content"])
        self.assertEqual(content_findings(decorated().encode()), ["decorated-symbol-table"])
        self.assertEqual(content_findings(machine_paths().encode()), ["machine-specific-path"])
        self.assertEqual(content_findings(b"text\x00text"), ["binary-content"])
        self.assertEqual(content_findings(b"x" * (256 * 1024 + 1)), ["large-file"])

    def test_prose_and_small_fixtures_stay_clean(self):
        prose = (b"# Notes\n\nKeep output in `.local/` (private). Default path on Windows is\n"
                 b"`C:\\Program Files\\GOG Galaxy\\Games\\Example`. Run `py -3 tools\\preflight.py`.\n"
                 b"Compare with `.local\\fingerprints\\<sha256>.json`.\n\n"
                 b"| digest |\n| --- |\n| 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef |\n")
        self.assertEqual(content_findings(prose), [])
        self.assertEqual(content_findings(map_rows()[:80].encode()), [])  # one row is not a listing
        self.assertEqual(content_findings(decorated().splitlines()[0].encode()), [])

    def test_path_rules(self):
        self.assertEqual(path_findings("Game.EXE"), ["game-or-tool-extension"])
        self.assertEqual(path_findings("docs/Manual.Pdf"), ["game-or-tool-extension"])
        self.assertEqual(path_findings(".local/SESSION.md"), ["private-path"])
        self.assertEqual(path_findings("ghidra_proj/project.gpr"), ["private-path", "game-or-tool-extension"])
        self.assertEqual(path_findings("analysis.rep/data"), ["tool-project"])
        self.assertEqual(path_findings("shot.PNG"), ["image-extension"])
        for safe in ("tools/ghidra/run.py", "README.md", "tests/test_audit.py", "docs/notes.md"):
            self.assertEqual(path_findings(safe), [], safe)


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "repo"
        (self.repo / "tools" / "ghidra").mkdir(parents=True)
        self.git("init", "-q")
        self.git("config", "core.autocrlf", "false")

    def git(self, *args, check=True):
        result = subprocess.run(["git", "-C", str(self.repo), *args], capture_output=True, text=True, check=False)
        if check and result.returncode:
            self.fail(result.stderr)
        return result

    def write(self, relative, data, ignored=False):
        path = self.repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode())
        if ignored:
            (self.repo / ".gitignore").open("a").write(relative + "\n")
        self.git("add", "-f", "--", relative)
        return relative

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(TOOLS / "audit_tracked.py"), *args],
                              capture_output=True, text=True, check=False)

    def test_safe_files_pass(self):
        self.write(".gitignore", "")
        self.write("README.md", "Keep private work in `.local/` or outside the checkout.\n")
        self.write("tools/ghidra/run.py", "print('synthetic')\n")
        self.write("tests/sample.txt", map_rows()[:80])
        self.assertEqual(audit(self.repo), [])
        result = self.run_cli("--repo", self.repo)
        self.assertEqual((result.returncode, result.stdout.strip()), (0, "0 finding(s)"))

    def test_unsafe_and_ignored_files_are_reported_without_content(self):
        self.write(".gitignore", "")
        expected = {}
        unsafe = {
            "Game.EXE": (b"MZ" + b"\0" * 64, ["game-or-tool-extension", "binary-content"]),
            ".local/SESSION.md": ("# private log\nsecret row\n", ["private-path"]),
            "ghidra_proj/notes.txt": ("plain text\n", ["private-path"]),
            "analysis.rep/data": (b"tool database\n", ["tool-project"]),
            "docs/Manual.PDF": (b"%PDF-1.4\n", ["game-or-tool-extension"]),
            "shot.png": (b"\x89PNG" + b"\0" * 32, ["image-extension", "binary-content"]),
            "big.dat": (b"\0" * (256 * 1024 + 1), ["large-file", "binary-content"]),
            "fake.txt": (b"looks textual\x00but is not\n", ["binary-content"]),
            "dump.md": (hex_dump(), ["hex-dump-content"]),
            "map.txt": (map_rows(), ["map-listing-content"]),
            "pseudo.c": (pseudocode(), ["decompiler-output-content"]),
            "names.txt": (decorated(), ["decorated-symbol-table"]),
            "paths.md": (machine_paths(), ["machine-specific-path"]),
        }
        for relative, (data, rules) in unsafe.items():
            self.write(relative, data, ignored=True)
            expected[relative] = rules
        self.write("README.md", "Safe prose stays clean.\n")
        findings = audit(self.repo)
        self.assertEqual(sorted(findings), sorted((rule, path) for path, rules in expected.items() for rule in rules))
        result = self.run_cli("--repo", self.repo, "--json")
        self.assertEqual(result.returncode, 1)
        listed = json.loads(result.stdout)
        self.assertEqual(len(listed), sum(len(rules) for rules in expected.values()))
        self.assertNotIn("secret row", result.stdout)
        self.assertNotIn("README.md", [item["path"] for item in listed])

    def test_usage_error_outside_a_repository(self):
        with tempfile.TemporaryDirectory() as elsewhere:
            result = self.run_cli("--repo", Path(elsewhere) / "missing")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
