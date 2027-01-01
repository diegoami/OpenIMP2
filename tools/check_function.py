"""Compare one linked function in a built image against a range of the target executable.

The target range is given as START:END (virtual addresses in the target). The built
function is located through its symbol table with an nm-style command, or given as its
own START:END. Raw bytes are compared over the target range length. Only full equality
is an exact match; similarity and the first differing offset are diagnostic. Offsets and
bytes stay in a private report (--out); the console prints aggregates.

Exit codes: 0 exact, 1 differs, 2 usage error, 3 target, build or symbol not found.
"""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

try:
    from tools import coff, peinfo
except ImportError:  # run as a script from any working directory
    import coff
    import peinfo

PADDING = {0x90, 0xCC, 0x00}


def file_offset(image, address):
    return peinfo.rva_to_offset(image["sections"], image["size_of_headers"], address - image["image_base"])


def read_range(path, start, end):
    """Return (bytes, image summary) for the virtual address range start:end of a PE file."""
    with open(path, "rb") as handle:
        image = peinfo.summarize(handle)
        first, last = file_offset(image, start), file_offset(image, end - 1)
        if first is None or last is None:
            raise ValueError("The range lies outside the image's sections.")
        handle.seek(first)
        return handle.read(end - start), image


def symbol_address(nm, build, symbol):
    """Return the address of a text symbol from an nm-style listing, or None."""
    try:
        result = subprocess.run([nm, "--numeric-sort", str(build)], capture_output=True, text=True, check=False)
    except OSError:
        return None
    if result.returncode:
        return None
    # C symbols carry a leading underscore on 32-bit Windows; try both spellings.
    pattern = re.compile(r"^([0-9a-fA-F]+)\s+([TtWw])\s+(?:%s|%s)$" % (re.escape(symbol), re.escape("_" + symbol)), re.M)
    found = pattern.search(result.stdout)
    return int(found.group(1), 16) if found else None


def symbol_span(nm, build, symbol):
    """Return (start, end) of a text symbol, ending at the next text symbol's address.

    Returns (None, None) when the symbol cannot be resolved (no nm, no symbol).
    """
    start = symbol_address(nm, build, symbol)
    if start is None:
        return None, None
    try:
        result = subprocess.run([nm, "--numeric-sort", str(build)], capture_output=True, text=True, check=False)
    except OSError:
        return None, None
    if result.returncode:
        return None, None
    addresses = sorted({int(match.group(1), 16) for match in
                        re.finditer(r"^([0-9a-fA-F]+)\s+[TtWw]\s+\S+$", result.stdout, re.M)})
    following = [address for address in addresses if address > start]
    return start, following[0] if following else start + 1


def compare(target_bytes, built_bytes, masks=()):
    """Return aggregate and diagnostic comparison over the target length.

    Masks are (offset, length) ranges holding addresses that depend on the final link; they are
    reported separately as a diagnostic and never count toward exact credit.
    """
    length = len(target_bytes)
    built = built_bytes[:length]
    equal = sum(1 for index in range(min(length, len(built))) if target_bytes[index] == built[index])
    first = next((index for index in range(min(length, len(built))) if target_bytes[index] != built[index]), None)
    masked = {index for offset, count in masks for index in range(offset, offset + count) if index < length}
    unmasked = [index for index in range(min(length, len(built))) if index not in masked]
    equal_unmasked = sum(1 for index in unmasked if target_bytes[index] == built[index])
    return {"target_length": length, "built_length_available": len(built_bytes), "equal_bytes": equal,
            "differing_bytes": length - equal, "similarity": equal / length if length else None,
            "first_difference": first, "exact": length > 0 and len(built) == length and equal == length,
            "masked_bytes": len(masked), "equal_unmasked_bytes": equal_unmasked, "compared_unmasked_bytes": len(unmasked),
            "exact_outside_masks": bool(unmasked) and len(built) == length and equal_unmasked == len(unmasked)}


def check(target, start, end, build, symbol=None, nm=None, build_range=None, masks=(), object_file=None):
    """Compare target[start:end] with the built function; return the report and the bytes.

    With object_file, the built side comes from the compiler's object file and the masks are
    the linker relocations of that function.
    """
    target_bytes, target_image = read_range(target, start, end)
    if object_file:
        # Read covers the full target window (positional compare — the reconstruction's
        # objects reproduce the target's layout) while built_extent carries the symbol's
        # TRUE content end, so honest length reporting survives (review F8 + follow-ups,
        # 2027-01-01). built_stripped is computed from the extent slice only.
        built_bytes, masks, built_extent = coff.ObjectFile(object_file).function(symbol, pad_to=end - start)
        built_start = 0
        report = compare(target_bytes, built_bytes, masks)
        report["built_extent"] = built_extent
        report.update({"target": {"start": "%08x" % start, "end": "%08x" % end, "sha256": None},
                       "build": {"object": "yes", "symbol": symbol, "relocations": len(masks)},
                       "target_stripped": len(target_bytes.rstrip(bytes(PADDING))),
                       "built_stripped": len(built_bytes[:built_extent].rstrip(bytes(PADDING)))})
        return report, target_bytes, built_bytes
    if build_range:
        built_start, built_end = (int(part, 16) for part in build_range.split(":"))
    else:
        if not symbol:
            raise ValueError("No way to locate the function in the build: need a symbol or a build range.")
        # The symbol's true extent (to the next text symbol), never the target's length.
        built_start, built_end = symbol_span(nm, build, symbol)
        if built_start is None:
            raise LookupError("Symbol not found in the build.")
    built_bytes, built_image = read_range(build, built_start, max(built_end, built_start + 1))
    report = compare(target_bytes, built_bytes, masks)
    report.update({
        "target": {"start": "%08x" % start, "end": "%08x" % end, "sha256": None},
        "build": {"start": "%08x" % built_start, "symbol": symbol},
        "target_stripped": len(target_bytes.rstrip(bytes(PADDING))), "built_stripped": len(built_bytes.rstrip(bytes(PADDING))),
    })
    return report, target_bytes, built_bytes


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--range", required=True, help="START:END virtual addresses in the target")
    parser.add_argument("--build", type=Path, help="built PE image (not needed with --object)")
    parser.add_argument("--symbol", help="function symbol to locate in the build")
    parser.add_argument("--nm", default="i686-w64-mingw32-nm", help="nm-style command for the build")
    parser.add_argument("--build-range", help="START:END in the build instead of a symbol")
    parser.add_argument("--out", type=Path, help="private JSON report including both byte strings")
    parser.add_argument("--mask", action="append", default=[], help="OFFSET:LEN of link-dependent bytes (diagnostic only)")
    parser.add_argument("--object", type=Path, help="compiler object file holding the function (masks = its relocations)")
    parser.add_argument("--object-symbol", help="symbol of the function in the object (default: --symbol)")
    args = parser.parse_args()
    if not (args.symbol or args.build_range or args.object) or not (args.build or args.object):
        parser.error("Give --symbol, --build-range or --object, plus --build or --object.")
    try:
        masks = [tuple(int(part, 16) for part in item.split(":")) for item in args.mask]
    except ValueError:
        parser.error("--mask takes OFFSET:LEN pairs.")
    try:
        start, end = (int(part, 16) for part in args.range.split(":"))
        report, target_bytes, built_bytes = check(args.target, start, end, args.build,
                                                  args.object_symbol or args.symbol, args.nm, args.build_range, masks,
                                                  args.object)
    except ValueError as exc:
        parser.error(str(exc))
    except (OSError, LookupError):
        print("Target range, build or symbol not found.", file=sys.stderr)
        return 3
    except peinfo.PEError:
        parser.error("Both files must be PE images.")
    except coff.CoffError as exc:
        print("Object file: %s" % exc, file=sys.stderr)
        return 3
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report | {"target_bytes": target_bytes.hex(), "built_bytes": built_bytes.hex()},
                                       indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["exact"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
