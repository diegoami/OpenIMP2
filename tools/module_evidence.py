"""Compare the functions of one module between the target and a build; write the evidence.

A module is a list of functions, each with its symbol, its address in the target and its
length. Every function is compared

* with its code in the compiler's object file, masking exactly the positions that the
  object's relocation table marks as link-dependent. This is a diagnostic and never earns
  exact credit;
* when a linked image is given, with the image at the address that an MSVC linker map
  (--map) or an nm-style listing (--nm) gives for the symbol. Only raw equality there is an
  exact match. --pad also compares the alignment padding that follows the function, and the
  filler between two consecutive functions when the build has a gap of the same length.

A member with "kind": "data" is a data object. It is compared with the linked image only,
and the dwords the target's base relocation table marks as addresses (link-dependent
pointers) are masked as a diagnostic, in the same way as the object's relocations for code.

A member that the map does not list (a static function, an unnamed constant) locates itself
in the build relative to a symbol that is listed: "from": {"symbol": ..., "offset": N} gives
its address, and "before": {"symbol": ..., "index": N} names the N-th function that precedes
the symbol in the build's code (functions are delimited by INT3 filler).

The private report (--out) holds names, addresses and bytes. The public summary
(--summary) holds counts and byte totals only, and an identity block of three digests: of
the module's scope (kinds, entries and sizes of its members, never their names), of the
object file and of the linked image. The build report uses them to count distinct modules
and distinct builds. With --reports every linked comparison is also written as a
check_function.py report, for the evidence assembler.

Members file: [{"name": "<symbol>", "entry": "<hex target address>", "size": <bytes>, "kind": "data"}, ...]

Exit codes: 0 written, 2 usage error, 3 target, object or build not found.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

try:
    from tools import check_function, coff, peinfo
except ImportError:  # run as a script from any working directory
    import check_function
    import coff
    import peinfo

TOOL_VERSION = "1"
MAP_LINE = re.compile(r"^\s*[0-9A-Fa-f]{4}:[0-9A-Fa-f]{8}\s+(\S+)\s+([0-9A-Fa-f]{8})\s+(?:f\s+i?\s+)?\S", re.M)
OBJECT_KEYS = ("exact", "equal_bytes", "masked_bytes", "equal_unmasked_bytes", "compared_unmasked_bytes",
               "exact_outside_masks")
LINKED_KEYS = ("exact", "equal_bytes", "target_length", "first_difference")


def digest(path):
    data = Path(path).read_bytes()
    return {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}


def footprint(members):
    """Digest of a module's scope: the kinds, target entries and sizes of its members, never their names."""
    lines = sorted("%s:%x:%d" % (row["kind"], row["entry"], row["size"]) for row in members)
    return hashlib.sha256("\n".join(lines).encode("ascii")).hexdigest()


def load_members(path):
    """Return the module's functions in file order; several rows may share one address."""
    members, seen = [], set()
    for row in json.loads(Path(path).read_text(encoding="utf-8")):
        if not row.get("entry"):
            continue
        entry = int(str(row["entry"]), 16)
        if entry not in seen:
            seen.add(entry)
            members.append({"name": row["name"], "entry": entry, "size": int(row["size"]), "kind": row.get("kind", "code"),
                            "locate": row.get("from") or row.get("before")})
    return members


def object_symbol(obj, name):
    """Return the symbol the object defines for `name`.

    MSVC 5 emits one scalar deleting destructor and makes the vector deleting destructor
    (??_E...) an alias of it (??_G...), so the alias is accepted when it is the one defined.
    """
    defined = {symbol["name"] for symbol in obj.symbols if symbol["section"] > 0 and symbol["type"] == 0x20}
    if name in defined:
        return name
    alias = name[:3] + "G" + name[4:] if name.startswith("??_E") else None
    return alias if alias in defined else name


def map_addresses(path):
    """Return {symbol: address} from the publics of an MSVC linker map.

    A line carries "f" for functions and nothing for data; the first occurrence of a symbol
    wins, so aliases (two names at one address) both resolve.
    """
    return {name: int(address, 16)
            for name, address in MAP_LINE.findall(Path(path).read_text(encoding="latin-1"))}


def functions_before(build, address, count):
    """Return the start addresses of the `count` functions that precede `address` in a linked image.

    The linker separates functions with INT3 filler and pads each with NOPs, so walking back
    over filler and then to the preceding INT3 byte finds function starts. A function whose
    code contains the INT3 opcode byte would be mis-delimited.
    """
    with open(build, "rb") as handle:
        image = peinfo.summarize(handle)
        handle.seek(0)
        data = handle.read()
    headers = image["size_of_headers"]

    def byte(va):
        offset = peinfo.rva_to_offset(image["sections"], headers, va - image["image_base"])
        return data[offset] if offset is not None else None

    starts, cursor = [], address
    for _ in range(count):
        while byte(cursor - 1) in (0xCC, 0x90):
            cursor -= 1
        while byte(cursor - 1) not in (0xCC, None):
            cursor -= 1
        starts.append(cursor)
    return list(reversed(starts))


def compare_module(target, members, object_file=None, build=None, addresses=None, pad=0, nm=None):
    """Compare every member with the object and (when a build is given) the linked image."""
    obj = coff.ObjectFile(object_file) if object_file else None
    with open(target, "rb") as handle:
        image = peinfo.summarize(handle)
        handle.seek(0)
        pointer_fields = peinfo.relocated_addresses(handle) if any(m["kind"] == "data" for m in members) else []
    rows = []
    for member in members:
        start, length = member["entry"], member["size"]
        padded = length + (-length % pad) if pad else length
        row = {"name": member["name"], "kind": member["kind"],
               "target": {"start": "%08x" % start, "end": "%08x" % (start + length)},
               "size": length, "object": None, "linked": None}
        names = [member["name"]]
        if member["name"].startswith("??_E"):  # the object or the map may list only the ??_G original
            names.append(member["name"][:3] + "G" + member["name"][4:])
        if obj is not None and member["kind"] == "code":
            symbol = object_symbol(obj, member["name"])
            names.append(symbol)
            try:
                report, _, _ = check_function.check(target, start, start + length, None, symbol, None, None, (), object_file)
                row["object"] = {key: report[key] for key in OBJECT_KEYS}
                row["object"]["relocations"] = report["build"]["relocations"]
            except coff.CoffError:
                row["object"] = None
        if build is not None:
            address = next((addresses[name] for name in names if name in addresses), None)
            locate = member.get("locate")
            if address is None and isinstance(locate, dict) and "symbol" in locate and locate["symbol"] in addresses:
                if "offset" in locate:
                    address = addresses[locate["symbol"]] + locate["offset"]
                elif "index" in locate:
                    found = functions_before(build, addresses[locate["symbol"]], locate["index"])
                    address = found[0] if found else None
            if address is None and nm:
                address = next((found for found in (check_function.symbol_address(nm, build, name) for name in names)
                                if found is not None), None)
            if address is not None and member["kind"] == "data":
                # the loader patches the address fields; everything else must already be final
                masks = [(rva - (start - image["image_base"]), 4) for rva in pointer_fields
                         if start - image["image_base"] <= rva and rva + 4 <= start - image["image_base"] + length]
                report, _, _ = check_function.check(target, start, start + length, build, None, None,
                                                    "%x:%x" % (address, address + length), masks)
                row["linked"] = {key: report[key] for key in ("exact", "equal_bytes", "masked_bytes", "equal_unmasked_bytes",
                                                              "compared_unmasked_bytes", "exact_outside_masks", "first_difference")}
                row["linked"].update({"address": "%08x" % address, "report": report})
            elif address is not None:
                # Pass the symbol so the linked read covers the symbol's TRUE extent
                # (to the next text symbol); the address+target-length window clipped
                # built_stripped for functions longer than the target (review F8
                # follow-up, ucb round 53 tool report, 2027-01-01). When the symbol
                # cannot be resolved through nm, fall back to the address window.
                symbol_name = next((name for name in names
                                    if nm and check_function.symbol_address(nm, build, name) is not None), None)
                if symbol_name:
                    report, _, _ = check_function.check(target, start, start + length, build, symbol_name, nm, None)
                else:
                    report, _, _ = check_function.check(target, start, start + length, build, None, None,
                                                        "%x:%x" % (address, address + length))
                row["linked"] = {key: report[key] for key in LINKED_KEYS}
                row["linked"].update({"address": "%08x" % address, "report": report, "padded_length": padded,
                                      "exact_with_padding": report["exact"], "equal_padded_bytes": report["equal_bytes"]})
                if padded != length:
                    padding, _, _ = check_function.check(target, start, start + padded, build, None, None,
                                                         "%x:%x" % (address, address + padded))
                    row["linked"].update({"exact_with_padding": padding["exact"], "equal_padded_bytes": padding["equal_bytes"],
                                          "padding_report": padding})
        rows.append(row)
    compare_gaps(target, rows, build)
    return rows


def compare_gaps(target, rows, build):
    """Compare the filler between consecutive functions when the build has the same gap.

    Incremental links separate functions with INT3 filler. When other code was linked
    between the two functions in the build, the gap has another length and nothing is
    compared; the row records the layout difference.
    """
    if build is None:
        return
    code = [row for row in rows if row["kind"] == "code"]
    for row, following in zip(code, code[1:]):
        row["gap_after"] = None
        if not row["linked"] or not following["linked"] or row["linked"]["exact"] is False:
            continue
        end = int(following["target"]["start"], 16)
        target_start = int(row["target"]["start"], 16) + row["linked"]["padded_length"]
        if target_start >= end:
            continue
        build_start = int(row["linked"]["address"], 16) + row["linked"]["padded_length"]
        build_end = int(following["linked"]["address"], 16)
        gap = {"length": end - target_start, "build_length": build_end - build_start, "exact": None, "equal_bytes": None}
        if gap["length"] == gap["build_length"]:
            report, _, _ = check_function.check(target, target_start, end, build, None, None, "%x:%x" % (build_start, build_end))
            gap.update({"exact": report["exact"], "equal_bytes": report["equal_bytes"], "report": report})
        row["gap_after"] = gap


def summarize(rows, linked_requested):
    """Return the aggregates of one comparison; counts and byte totals only."""
    compared = [row["object"] for row in rows if row["object"]]
    linked_rows = [row for row in rows if row["kind"] == "code" and row["linked"]]
    code_rows = [row for row in rows if row["kind"] == "code"]
    summary = {"functions": len(code_rows)}
    summary["object"] = {
        "compared": len(compared), "missing": len(code_rows) - len(compared),
        "raw_exact": sum(1 for item in compared if item["exact"] and item["relocations"] == 0),
        "exact_outside_relocations": sum(1 for item in compared if item["exact_outside_masks"]),
        "bytes_compared": sum(item["compared_unmasked_bytes"] for item in compared),
        "bytes_equal": sum(item["equal_unmasked_bytes"] for item in compared),
        "relocation_bytes": sum(item["masked_bytes"] for item in compared)}
    data = [row["linked"] for row in rows if row["kind"] == "data"]
    summary["data"] = None
    if data:
        compared = [item for item in data if item]
        summary["data"] = {
            "objects": len(data), "missing": len(data) - len(compared),
            "exact": sum(1 for item in compared if item["exact"]),
            "exact_outside_relocations": sum(1 for item in compared if item["exact_outside_masks"]),
            "bytes_compared": sum(item["compared_unmasked_bytes"] for item in compared),
            "bytes_equal": sum(item["equal_unmasked_bytes"] for item in compared),
            "relocation_bytes": sum(item["masked_bytes"] for item in compared)}
    gaps = [row["gap_after"] for row in code_rows if row.get("gap_after")]
    summary["gaps"] = summary["linked"] = None
    if linked_requested:
        summary["gaps"] = {
            "compared": sum(1 for gap in gaps if gap["exact"] is not None),
            "exact": sum(1 for gap in gaps if gap["exact"]), "exact_bytes": sum(gap["length"] for gap in gaps if gap["exact"]),
            "layout_differences": sum(1 for gap in gaps if gap["exact"] is None)}
        summary["linked"] = {
            "compared": len(linked_rows), "missing": len(code_rows) - len(linked_rows),
            "exact": sum(1 for row in linked_rows if row["linked"]["exact"]),
            "exact_bytes": sum(row["size"] for row in linked_rows if row["linked"]["exact"]),
            "exact_with_padding": sum(1 for row in linked_rows if row["linked"].get("exact_with_padding")),
            "exact_with_padding_bytes": sum(row["linked"].get("padded_length", 0) for row in linked_rows
                                            if row["linked"].get("exact_with_padding"))}
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--target", type=Path, required=True, help="the pinned executable")
    parser.add_argument("--members", type=Path, required=True, help="private list of the module's functions")
    parser.add_argument("--object", type=Path, help="compiler object file holding the functions")
    parser.add_argument("--build", type=Path, help="linked image holding the functions")
    parser.add_argument("--map", type=Path, help="MSVC linker map of the linked image")
    parser.add_argument("--nm", help="nm-style command listing the symbols of the linked image")
    parser.add_argument("--pad", type=int, default=0, help="alignment of the padding compared after each function")
    parser.add_argument("--out", type=Path, required=True, help="private report with names, addresses and bytes")
    parser.add_argument("--summary", type=Path, help="public summary with counts and byte totals only")
    parser.add_argument("--reports", type=Path, help="folder receiving one check_function.py report per linked comparison")
    args = parser.parse_args()
    if not args.object and not args.build:
        parser.error("Give --object or --build.")
    if args.build and not (args.map or args.nm):
        parser.error("--build needs --map or --nm to locate the symbols.")
    if not 0 <= args.pad <= 4096:
        parser.error("--pad must be between 0 and 4096.")
    try:
        members = load_members(args.members)
        addresses = map_addresses(args.map) if args.map else {}
        rows = compare_module(args.target, members, args.object, args.build, addresses, args.pad, args.nm)
    except peinfo.PEError as exc:  # both derive from ValueError: test them first
        print("Not a PE image: %s" % exc, file=sys.stderr)
        return 3
    except coff.CoffError as exc:
        print("Object file: %s" % exc, file=sys.stderr)
        return 3
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    summary = summarize(rows, args.build is not None)
    # Identity for the build report: the module's scope, the object file and the linked image, by digest only.
    object_id, build_id = (digest(args.object) if args.object else None), (digest(args.build) if args.build else None)
    identity = {"module": footprint(members), "object": object_id["sha256"] if object_id else None,
                "build": build_id["sha256"] if build_id else None}
    report = {"schema": 1, "tool": "module_evidence.py", "tool_version": TOOL_VERSION, "target": digest(args.target),
              "object": object_id, "build": build_id, "pad": args.pad, "members": rows, "summary": summary,
              "identity": identity}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    if args.reports:
        args.reports.mkdir(parents=True, exist_ok=True)
        for index, row in enumerate(rows):
            if row["linked"]:
                (args.reports / ("%02d-linked.json" % index)).write_text(
                    json.dumps(row["linked"]["report"] | {"member": row["name"]}, indent=1, sort_keys=True) + "\n",
                    encoding="utf-8")
    public = {"schema": 1, "tool": "module_evidence.py", "tool_version": TOOL_VERSION, "target": report["target"],
              "summary": summary, "identity": identity}
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(public, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(public, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
