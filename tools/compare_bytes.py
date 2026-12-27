"""Compare two files byte for byte and report raw differences.

Exact credit comes only from raw equality: same length and zero differing bytes.
Offsets and runs are written to a private report; the console shows aggregate counts.
An optional normalized comparison (--normalize pe-timestamp) ignores the PE TimeDateStamp
field in both files. It explains a difference but never counts as identity.

Exit codes: 0 identical, 1 differ, 2 usage error (including a report path that names an
input file, which is refused before anything is written), 3 an input is missing or unreadable.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import sys

CHUNK = 1 << 20
NORMALIZATIONS = ("pe-timestamp",)


def digest(path):
    value = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK), b""):
            value.update(chunk)
    return value.hexdigest()


def same_file(first, second):
    """True when both paths exist and name one file: the same path spelled differently, a hard link or a link."""
    try:
        return os.path.samefile(first, second)
    except OSError:
        return False


def names_an_input(out, inputs):
    """True when the report path would be one of the inputs.

    File identity covers aliases and links. Resolved paths cover a report path whose parent
    folder does not exist yet and is created before the report is written.
    """
    try:
        resolved = Path(out).resolve()
    except OSError:
        resolved = None
    for path in inputs:
        if same_file(out, path):
            return True
        if resolved is not None:
            try:
                if resolved == Path(path).resolve():
                    return True
            except OSError:
                pass
    return False


def pe_timestamp_range(path):
    """Return the (offset, 4) byte range of the PE TimeDateStamp field, or None."""
    with open(path, "rb") as handle:
        head = handle.read(0x40)
        if len(head) < 0x40 or head[:2] != b"MZ":
            return None
        e_lfanew = struct.unpack_from("<I", head, 0x3C)[0]
        handle.seek(e_lfanew)
        if handle.read(4) != b"PE\0\0":
            return None
        return e_lfanew + 4 + 4, 4


NONZERO = re.compile(rb"[^\x00]+")


def compare(reference, candidate, normalize=None):
    """Stream both files and return the aggregate comparison and the list of differing runs."""
    ignored = []
    if normalize:
        ranges = [pe_timestamp_range(path) for path in (reference, candidate)]
        if None in ranges or ranges[0] != ranges[1]:
            raise ValueError("Both files must be PE images with the same header layout for %s." % normalize)
        ignored = [ranges[0]]
    runs, differing, offset, open_run = [], 0, 0, None
    with open(reference, "rb") as left, open(candidate, "rb") as right:
        while True:
            a, b = left.read(CHUNK), right.read(CHUNK)
            if not a and not b:
                break
            common, length = min(len(a), len(b)), max(len(a), len(b))
            # Differing bytes become non-zero bytes of the XOR; a regex then finds their runs.
            xor = (int.from_bytes(a[:common], "little") ^ int.from_bytes(b[:common], "little")).to_bytes(common, "little")
            for start, size in ignored:
                if start < offset + length and start + size > offset:
                    low, high = max(start, offset) - offset, min(start + size, offset + common) - offset
                    xor = xor[:low] + b"\0" * (high - low) + xor[high:]
            # Every position beyond the shorter input differs, whatever the longer file holds there.
            xor += b"\xff" * (length - common)
            for match in NONZERO.finditer(xor):
                begin, end = offset + match.start(), offset + match.end()
                if open_run is not None and open_run[1] == begin:
                    open_run = (open_run[0], end)
                else:
                    if open_run is not None:
                        runs.append(open_run)
                    open_run = (begin, end)
            offset += length
    if open_run is not None:
        runs.append(open_run)
    differing = sum(end - start for start, end in runs)
    sizes = [Path(reference).stat().st_size, Path(candidate).stat().st_size]
    return {
        "reference": {"size": sizes[0], "sha256": digest(reference)},
        "candidate": {"size": sizes[1], "sha256": digest(candidate)},
        "comparison": "normalized:%s" % normalize if normalize else "raw",
        "same_length": sizes[0] == sizes[1],
        "compared_bytes": offset,
        "differing_bytes": differing,
        "first_difference": runs[0][0] if runs else None,
        "last_difference": runs[-1][1] - 1 if runs else None,
        "differing_runs": len(runs),
        "longest_run": max((end - start for start, end in runs), default=0),
        "identical": sizes[0] == sizes[1] and differing == 0,
        "ignored_ranges": ignored,
    }, runs


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("reference", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--out", type=Path, help="private JSON report including every differing run")
    parser.add_argument("--normalize", choices=NORMALIZATIONS, help="diagnostic comparison only")
    args = parser.parse_args()
    # The report is written after the comparison; refuse a path that is one of the inputs first.
    if args.out and names_an_input(args.out, (args.reference, args.candidate)):
        print("The report path names an input file. Give the report a path of its own.", file=sys.stderr)
        return 2
    for path in (args.reference, args.candidate):
        if not path.is_file():
            print("An input file is missing or is not a regular file.", file=sys.stderr)
            return 3
    try:
        report, runs = compare(args.reference, args.candidate, args.normalize)
    except (OSError, ValueError) as exc:
        print("Comparison failed: %s" % exc, file=sys.stderr)
        return 3
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report | {"runs": runs}, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["identical"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
