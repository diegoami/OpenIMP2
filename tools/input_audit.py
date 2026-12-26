"""Audit the inputs of a candidate build: placeholders and copied reference bytes.

Scans C and C++ source text for what a reconstruction must not hide: placeholders (comment
markers such as "placeholder" or "by shape", empty function bodies, bodies that only return
a constant), literal bytes (numeric arrays, string literals written in hex escapes, inline
assembly) and, against the reference image, any of those byte sequences and every string
literal long enough to be data. A string of the reference that a source repeats can be
legitimate (a class name in a runtime-class record) or a copy; the audit lists them so that
each can be judged. Binary files given as inputs are listed with size and digest.

The tool reads text and never judges correctness. The console and --summary output hold
counts only; --out receives the private listing with file names, lines and offsets.

Exit codes: 0 report written, 2 usage error, 3 a file cannot be read.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

TOOL_VERSION = "1"
SCHEMA = "openimp2-input-audit-1"
SOURCE_SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx", ".inc", ".rc", ".asm", ".s"}
DEFAULT_MARKERS = r"place-?holder|by shape|modelled|modeled|stands? in for|\bstubs?\b|not compared|TODO|FIXME|XXX"
INLINE_ASM = re.compile(r"\b__asm\b|\b_asm\b|\b_emit\b|\b__emit\b|\bDB\b\s+0x|\bDD\b\s+0x", re.I)
NUMBER = r"-?(?:0[xX][0-9a-fA-F]+|\d+)"
NUMERIC_LIST = re.compile(r"\{((?:\s*%s\s*,)*\s*%s\s*,?\s*)\}" % (NUMBER, NUMBER), re.S)
EMPTY_BODY = re.compile(r"\)\s*(?:const\s*)?\{\s*\}")
TRIVIAL_BODY = re.compile(r"\)\s*(?:const\s*)?\{\s*return\s+(?:0|0[xX][0-9a-fA-F]+|\d+)\s*;\s*\}")
ESCAPES = {"n": 10, "t": 9, "r": 13, "0": 0, "\\": 92, '"': 34, "'": 39, "a": 7, "b": 8, "f": 12, "v": 11}
MIN_ARRAY, MIN_STRING, MIN_SEQUENCE = 8, 8, 8


def split_text(text):
    """Return [(kind, content, line)] in reading order; kind is code, comment, string or char."""
    tokens, index, line, size = [], 0, 1, len(text)
    while index < size:
        start, kind = index, "code"
        if text.startswith("//", index):
            end = text.find("\n", index)
            kind, end = "comment", size if end < 0 else end
        elif text.startswith("/*", index):
            end = text.find("*/", index + 2)
            kind, end = "comment", size if end < 0 else end + 2
        elif text[index] in "\"'":
            kind, quote, end = ("string" if text[index] == '"' else "char"), text[index], index + 1
            while end < size and text[end] != quote and text[end] != "\n":
                end += 2 if text[end] == "\\" else 1
            end = min(end + 1, size)
        else:
            end = index
            while end < size and not text.startswith("//", end) and not text.startswith("/*", end) and text[end] not in "\"'":
                end += 1
        tokens.append((kind, text[start:end], line))
        line += text.count("\n", start, end)
        index = end
    return tokens


def unescape(literal):
    """Return the bytes of one string literal (without its quotes), or None when it cannot be decoded."""
    body, out, index = literal[1:-1], [], 0
    while index < len(body):
        char = body[index]
        if char != "\\":
            out.append(ord(char) if ord(char) < 128 else 0x3F)
            index += 1
            continue
        index += 1
        if index >= len(body):
            return None
        if body[index] in ESCAPES:
            out.append(ESCAPES[body[index]])
            index += 1
        elif body[index] in "xX":
            digits = re.match(r"[0-9a-fA-F]+", body[index + 1:])
            if not digits:
                return None
            out.append(int(digits.group(0), 16) & 0xFF)
            index += 1 + len(digits.group(0))
        elif body[index] in "01234567":
            digits = re.match(r"[0-7]{1,3}", body[index:])
            out.append(int(digits.group(0), 8) & 0xFF)
            index += len(digits.group(0))
        else:
            return None
    return bytes(out)


def occurrences(data, needle):
    """Return the offsets of every occurrence of needle in data."""
    found, position = [], data.find(needle)
    while position >= 0:
        found.append(position)
        position = data.find(needle, position + 1)
    return found


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def scan(name, text, data, markers):
    """Return the findings of one source file: placeholders, literal bytes and what the reference holds.

    Byte sequences are reported in hex, with the offsets where the reference holds them.
    """
    tokens = split_text(text)
    # comments and literals blanked out, so that a function body is matched across them
    code = "".join(re.sub(r"[^\n]", " ", content) if kind in ("comment", "string", "char") else content
                   for kind, content, _ in tokens)
    found = {"file": name, "lines": text.count("\n") + 1, "markers": [], "empty_bodies": [], "constant_return_bodies": [],
             "inline_asm": [], "byte_arrays": [], "number_arrays": 0, "hex_strings": [], "strings": []}
    lines = {}
    for kind, content, line in tokens:
        for match in re.finditer(markers, content, re.I):
            lines.setdefault(line + content.count("\n", 0, match.start()), []).append(match.group(0))
    found["markers"] = [{"line": number, "markers": words} for number, words in sorted(lines.items())]
    for pattern, key in ((EMPTY_BODY, "empty_bodies"), (TRIVIAL_BODY, "constant_return_bodies")):
        for match in pattern.finditer(code):
            found[key].append(line_of(code, match.start()))
    for kind, content, line in tokens:
        if kind == "code":
            for match in INLINE_ASM.finditer(content):
                found["inline_asm"].append(line + content.count("\n", 0, match.start()))
            for match in NUMERIC_LIST.finditer(content):
                items = re.findall(NUMBER, match.group(1))
                values = [int(item, 0) for item in items]
                if len(values) < MIN_ARRAY:
                    continue
                if (all(0 <= value <= 255 for value in values)
                        and sum(bool(re.match(r"0[xX]", item)) for item in items) * 2 >= len(values)):
                    found["byte_arrays"].append({"line": line + content.count("\n", 0, match.start()),
                                                 "hex": bytes(values).hex(), "in_reference": occurrences(data, bytes(values))})
                else:
                    found["number_arrays"] += 1
        elif kind in ("string", "char"):
            decoded = unescape(content)
            if decoded is None:
                continue
            if len(re.findall(r"\\[xX]", content)) >= 4 and len(decoded) >= MIN_SEQUENCE:
                found["hex_strings"].append({"line": line, "hex": decoded.hex(), "in_reference": occurrences(data, decoded)})
            if kind == "string" and len(decoded) >= MIN_STRING and all(32 <= value < 127 for value in decoded):
                found["strings"].append({"line": line, "text": decoded.decode("ascii"),
                                         "in_reference": bool(occurrences(data, decoded))})
    return found


def summarize(results, binaries):
    """Return the public aggregate: counts only."""
    sequences = [item for result in results for item in result["byte_arrays"] + result["hex_strings"]]
    return {
        "schema": SCHEMA, "tool": "input_audit.py", "tool_version": TOOL_VERSION,
        "source_files": len(results), "source_lines": sum(result["lines"] for result in results),
        "binary_inputs": len(binaries),
        "placeholder_marker_lines": sum(len(result["markers"]) for result in results),
        "empty_bodies": sum(len(result["empty_bodies"]) for result in results),
        "constant_return_bodies": sum(len(result["constant_return_bodies"]) for result in results),
        "byte_arrays": sum(len(result["byte_arrays"]) for result in results),
        "hex_string_literals": sum(len(result["hex_strings"]) for result in results),
        "number_arrays": sum(result["number_arrays"] for result in results),
        "inline_asm_lines": sum(len(result["inline_asm"]) for result in results),
        "sequences_found_in_reference": sum(1 for item in sequences if item["in_reference"]),
        "bytes_found_in_reference": sum(len(item["hex"]) // 2 for item in sequences if item["in_reference"]),
        "string_literals": sum(len(result["strings"]) for result in results),
        "string_literals_in_reference": sum(1 for result in results for item in result["strings"] if item["in_reference"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, action="append", default=[], help="source file or folder of sources (repeatable)")
    parser.add_argument("--input", type=Path, action="append", default=[], help="any other build input: recorded with size and digest")
    parser.add_argument("--target", type=Path, help="the reference image, searched for copied bytes and strings")
    parser.add_argument("--markers", default=DEFAULT_MARKERS, help="regular expression of placeholder markers")
    parser.add_argument("--out", type=Path, help="private listing")
    parser.add_argument("--summary", type=Path, help="public aggregate (counts only)")
    args = parser.parse_args()
    paths = sorted({path for root in args.source for path in (root.rglob("*") if root.is_dir() else [path])})
    sources = [path for path in paths if path.is_file() and path.suffix.lower() in SOURCE_SUFFIXES]
    others = [path for path in paths if path.is_file() and path.suffix.lower() not in SOURCE_SUFFIXES]
    try:
        data = args.target.read_bytes() if args.target else b""
        binaries = [{"file": str(path), "bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                    for path in others + args.input]
        results = [scan(str(path), path.read_text(encoding="utf-8", errors="replace"), data, args.markers) for path in sources]
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 3
    public = summarize(results, binaries)
    public["reference_searched"] = bool(args.target)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"schema": SCHEMA, "tool": "input_audit.py", "tool_version": TOOL_VERSION,
                                        "parameters": {"markers": args.markers}, "sources": results,
                                        "binary_inputs": binaries, "summary": public}, indent=1, sort_keys=True) + "\n",
                            encoding="utf-8")
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(public, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(public, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
