"""Audit the files tracked in a Git index for material that must stay private.

Reads blobs through Git rather than the working tree, so ignored files forced into
the index are checked too. Every finding names a rule and a path, never file contents.
Nothing is read from the game installation and nothing is modified.

Exit codes: 0 clean, 1 findings, 2 usage or Git error.
"""

import argparse
import fnmatch
import json
from pathlib import PurePosixPath
import re
import subprocess

PRIVATE_DIRS = {".env", ".local", ".venv", "__pycache__", "artifacts", "decomp", "exports", "game",
                "original", "private", "reports"}
PRIVATE_DIR_GLOBS = ("ghidra*",)
# Environment files by basename at any depth, as the .gitignore patterns .env and .env.* match them.
PRIVATE_FILE_GLOBS = (".env", ".env.*")
EXTENSIONS = {
    "game-or-tool-extension": {
        "7z", "bin", "bndb", "chm", "daw", "dll", "exe", "gob", "gpr", "gzf", "hlp", "i64", "idb", "imp",
        "iso", "lib", "map", "mp3", "nam", "o", "obj", "pdb", "pcx", "pdf", "rep", "rsrc", "sav", "til",
        "wav", "zip",
    },
    "image-extension": {"bmp", "gif", "ico", "jpeg", "jpg", "pcx", "png", "tga", "tif", "tiff", "webp"},
}
LARGE_BYTES = 256 * 1024
SNIFF_BYTES = 65536
# Content heuristics for text that extension filters cannot classify: (rule, regex, minimum
# matches). Matches are counted, never printed. Thresholds keep ordinary prose and small
# synthetic fixtures from triggering. Literal path fragments are split so this file does not
# match its own rule; public tests must assemble their fixtures the same way.
CONTENT_RULES = (
    ("machine-specific-path", re.compile(
        r"(/ho" r"me/[^/\s\"']+/|/m" r"nt/[a-z]/|/Us" r"ers/[^/\s\"']+/|[A-Za-z]:\\Us" r"ers\\[^\\\s\"']+\\"
        r"|\\\\w" r"sl(?:\.localhost|\$)\\)"), 1),
    ("hex-dump-content", re.compile(
        r"^\s*(?:[0-9a-f]{4,8}:?\s+)?(?:[0-9a-f]{2} ){7,}[0-9a-f]{2}(?:\s|$)", re.M | re.I), 8),
    ("map-listing-content", re.compile(r"^ [0-9a-f]{4}:[0-9a-f]{8}\s+\S+\s+[0-9a-f]{8}(?:\s+[fi])?\s+\S+", re.M), 8),
    ("decompiler-output-content", re.compile(
        r"\b(?:FUN|LAB|DAT|OFF|ORM2|UNK|PTR)_[0-9a-f]{8}\b|\bunaff_[0-9A-F]{5,}\b|WARNING: Unknown"
        r"|\(undefined[1248] \*\)|// WARNING: (?:Could not|Globals|Unknown|Treating|Load address)"), 3),
    ("decorated-symbol-table", re.compile(
        r"^\s*(?:\?[A-Za-z_?][\w@$?<>]*@@[\w@$?<>]*|\_{1,2}[A-Za-z_]\w*)\s*$", re.M), 40),
)


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args],
                            capture_output=True, check=False)
    if result.returncode:
        first = result.stderr.decode("utf-8", "replace").strip().splitlines()[:1]
        message = first[0] if first else "exit %d" % result.returncode
        if "dubious ownership" in message:
            message = ("Git refuses this folder because of its owner. Run "
                       "'git config --global --add safe.directory <folder>' or audit a native checkout.")
        raise ValueError("Git failed: %s" % message)
    return result.stdout


def tracked(repo):
    """Return [(path, blob id)] for the index. Paths use forward slashes."""
    entries = []
    for record in git(repo, "ls-files", "-s", "-z").split(b"\0"):
        if record:
            meta, path = record.split(b"\t", 1)
            mode, blob, stage = meta.decode().split()
            if stage == "0":  # unmerged paths are reviewed by hand
                entries.append((path.decode("utf-8", "surrogateescape"), blob))
    return entries


def path_findings(path):
    """Return rule names triggered by the path alone."""
    pure = PurePosixPath(path)
    parts, findings = pure.parts, []
    # As in .gitignore, these name top-level folders only.
    private = parts and (parts[0].lower() in PRIVATE_DIRS
                         or any(fnmatch.fnmatch(parts[0].lower(), pattern) for pattern in PRIVATE_DIR_GLOBS)
                         or any(part.lower() in PRIVATE_DIRS for part in parts[1:-1]))
    if private or any(fnmatch.fnmatch(pure.name.lower(), pattern) for pattern in PRIVATE_FILE_GLOBS):
        findings.append("private-path")
    if any(part.lower().endswith(".rep") for part in parts):  # Ghidra project file or its folder
        findings.append("tool-project")
    for rule, suffixes in EXTENSIONS.items():
        if pure.suffix.lower().lstrip(".") in suffixes:
            findings.append(rule)
    return findings


def content_findings(data):
    """Return rule names triggered by the blob's bytes: size, binary content, text heuristics."""
    findings = ["large-file"] if len(data) > LARGE_BYTES else []
    if b"\0" in data[:SNIFF_BYTES]:
        return findings + ["binary-content"]
    text = data.decode("utf-8", errors="replace")
    controls = sum(1 for char in text[:SNIFF_BYTES] if ord(char) < 32 and char not in "\t\n\r\f")
    if controls > 16:
        return findings + ["binary-content"]
    if len(data) > LARGE_BYTES * 4:
        return findings
    for rule, pattern, minimum in CONTENT_RULES:
        if len(pattern.findall(text)) >= minimum:
            findings.append(rule)
    return findings


def audit(repo):
    """Return sorted [(rule, path)] findings for every blob in the index of repo."""
    findings = []
    for path, blob in tracked(repo):
        rules = path_findings(path)
        for rule in content_findings(git(repo, "cat-file", "blob", blob)):
            if rule not in rules:
                rules.append(rule)
        findings += [(rule, path) for rule in rules]
    return sorted(findings)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", type=PurePosixPath, default=PurePosixPath("."), help="repository to audit")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    args = parser.parse_args()
    try:
        findings = audit(args.repo)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps([{"rule": rule, "path": path} for rule, path in findings], indent=1))
    else:
        for rule, path in findings:
            print("%-26s %s" % (rule, path))
        print("%d finding(s)" % len(findings))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
