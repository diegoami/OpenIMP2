"""Compare the call sequence of one candidate object function with the target's.

The object comparison masks the relocation sites, so a call to a DIFFERENT function is
"identical outside the relocations": the two calls differ only in the link-dependent
displacement, which the mask hides. This lists the calls of both sides — the candidate's
by symbol, the target's by the address it calls and what that callee does — so that such
a difference is visible before a member is counted as exact.

The target's callees are classified by what they do: a constructor stores a vtable
pointer, an empty body is a single `ret`, a thunk jumps to another function. The
candidate's are classified by their symbol: `??0` is a constructor, `??1` a destructor,
`??2` the allocation operator, `??3` the release operator.

Exit codes: 0 the call sequences agree, 1 a difference was found, 2 usage error,
3 the target, the object or the function was not found.
"""

import argparse
import json
import struct
import sys
from pathlib import Path

try:
    from tools import coff, peinfo
except ImportError:  # run as a script from any working directory
    import coff
    import peinfo

try:
    import capstone
except ImportError:  # the disassembler is optional: without it only the counts are reported
    capstone = None

SCHEMA = "openimp2-call-targets-1"
TOOL_VERSION = "1"


def symbol_table(obj):
    """Return the symbol names indexed as the relocation records index them."""
    data = obj.data
    _, _, _, table, count, optional_size, _ = struct.unpack_from("<HHIIIHH", data, 0)
    strings = data[table + 18 * count:]
    names = []
    index = 0
    while index < count:
        record = data[table + 18 * index: table + 18 * index + 18]
        if record[:4] == b"\0\0\0\0":
            start = struct.unpack_from("<I", record, 4)[0]
            name = strings[start:strings.find(b"\0", start)].decode("latin-1")
        else:
            name = record[:8].rstrip(b"\0").decode("latin-1")
        _, _, _, _, auxiliary = struct.unpack("<IhHBB", record[8:])
        names.append(name)
        names.extend("" for _ in range(auxiliary))
        index += 1 + auxiliary
    return names


def candidate_class(name):
    """Classify a call by the symbol it names."""
    if name.startswith("??0"):
        return "constructor"
    if name.startswith("??_G"):
        # A deleting destructor stores the vtable too, so the target's callee is
        # classified "constructor" by target_class; keep the two distinguishable.
        return "deleting destructor"
    if name.startswith("??1"):
        return "destructor"
    if name.startswith("??2"):
        return "allocation"
    if name.startswith("??3"):
        return "release"
    if name.startswith("??_7"):
        return "vtable"
    return "call"


def disassemble(code):
    if capstone is None:
        return []
    engine = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    engine.detail = True
    return list(engine.disasm(code, 0))


def target_class(code, data_ranges, image_base):
    """Classify a callee: a vtable store means a constructor, a single ret an empty body."""
    instructions = disassemble(code)
    if not instructions:
        return "unknown"
    if instructions[0].mnemonic == "jmp":
        return "thunk"
    for instruction in instructions[:4]:
        if instruction.mnemonic == "mov" and instruction.op_str.startswith("dword ptr ["):
            immediate = instruction.op_str.rsplit(", ", 1)[-1]
            try:
                value = int(immediate, 16)
            except ValueError:
                continue
            if any(low <= value < high for low, high in data_ranges):
                return "constructor"
    if len(instructions) == 1 and instructions[0].mnemonic == "ret":
        return "empty"
    return "call"


def image_ranges(image):
    """Return the (low, high) virtual ranges of the image's sections."""
    ranges = []
    for section in image["sections"]:
        low = image["image_base"] + section["rva"]
        ranges.append((low, low + max(section["virtual_size"], section["raw_size"])))
    return ranges


def calls_of_object(obj, name, size):
    """Return the candidate's calls: [(offset, symbol name, class)]."""
    body, _, _ = obj.function(name, size)
    names = symbol_table(obj)
    symbols = [s for s in obj.symbols if s["name"] in (name, "_" + name) and s["section"] > 0 and s["type"] == 0x20]
    if not symbols:
        raise LookupError("Function symbol not found in the object.")
    symbol = symbols[0]
    section = obj.sections[symbol["section"] - 1]
    start = symbol["value"]
    calls = []
    for index in range(section["relocation_count"]):
        address, symbol_index, kind = struct.unpack_from("<IIH", obj.data, section["relocations"] + 10 * index)
        if not (start <= address < start + size):
            continue
        at = address - start
        if at == 0 or body[at - 1] != 0xE8:
            continue
        called = names[symbol_index] if symbol_index < len(names) else "?"
        calls.append((at - 1, called, candidate_class(called)))
    return calls


def member_names(path):
    """Return the (start, end, name) of the target's functions, from a module's members.json.

    With the names, a callee that stores the vtable can be told apart from the
    constructor: the deleting destructor calls the destructor, and both store the
    vtable, so the bytes alone cannot say which one was called.
    """
    entries = json.loads(Path(path).read_text())
    if isinstance(entries, dict):
        entries = entries.get("members", entries.get("functions", []))
    out = []
    for entry in entries:
        name = entry.get("name") or entry.get("symbol")
        start = entry.get("entry", entry.get("address"))
        size = entry.get("size")
        if name is None or start is None or size is None:
            continue
        out.append((int(str(start), 16), int(str(start), 16) + int(size), name))
    return out


def classify_by_name(address, names):
    """Classify a target callee by the name of the function it falls in."""
    for start, end, name in names:
        if start <= address < end:
            if name.startswith("??_G") or name.startswith("??1"):
                return "destructor"
            if name.startswith("??0"):
                return "constructor"
    return None


def calls_of_target(path, entry, size, image, names=None):
    """Return the target's calls: [(offset, address, class)]."""
    with open(path, "rb") as handle:
        _, fields, sections, _ = peinfo.read_headers(handle)
        base = fields["image_base"]

        def read(address, count):
            offset = peinfo.rva_to_offset(sections, fields["size_of_headers"], address - base)
            if offset is None:
                return b""
            handle.seek(offset)
            return handle.read(count)

        body = read(entry, size)
        ranges = [(low, high) for low, high in image_ranges(image)]
        calls = []
        for instruction in disassemble(body):
            if instruction.mnemonic != "call" or not instruction.operands:
                continue
            if instruction.operands[0].type != capstone.x86.X86_OP_IMM:
                continue
            displacement = instruction.operands[0].imm
            if displacement >= 0x80000000:
                displacement -= 0x100000000
            address = entry + displacement
            kind = None
            if names:
                kind = classify_by_name(address, names)
            if kind is None:
                kind = target_class(read(address, 24), ranges, base)
                if kind == "thunk":
                    jump = read(address, 6)
                    if jump[:1] == b"\xe9":
                        # The call goes through a thunk: classify the function it jumps to.
                        target = address + 5 + struct.unpack_from("<i", jump, 1)[0]
                        kind = None
                        if names:
                            kind = classify_by_name(target, names)
                        if kind is None:
                            kind = target_class(read(target, 24), ranges, base)
            calls.append((instruction.address, address, kind))
    return calls


def compare(target_calls, candidate_calls):
    """Return the findings: the call sites where the two sides answer different things."""
    findings = []
    if len(target_calls) != len(candidate_calls):
        findings.append({"kind": "count", "target_calls": len(target_calls), "candidate_calls": len(candidate_calls)})
        return findings
    for (target_offset, address, target_kind), (candidate_offset, symbol, candidate_kind) in zip(target_calls, candidate_calls):
        if target_kind == "constructor" and candidate_kind not in ("constructor", "deleting destructor"):
            findings.append({"kind": "callee", "offset": target_offset, "target_address": address,
                             "target_kind": target_kind, "candidate_symbol": symbol, "candidate_kind": candidate_kind})
        elif target_kind == "empty" and candidate_kind in ("constructor", "destructor"):
            findings.append({"kind": "callee", "offset": target_offset, "target_address": address,
                             "target_kind": target_kind, "candidate_symbol": symbol, "candidate_kind": candidate_kind})
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--target", type=Path, required=True, help="the target executable")
    parser.add_argument("--object", type=Path, required=True, help="the candidate object file")
    parser.add_argument("--function", required=True, help="the decorated name of the function")
    parser.add_argument("--entry", required=True, help="the function's virtual address in the target")
    parser.add_argument("--size", type=int, required=True, help="the function's size in the target")
    parser.add_argument("--members", type=Path, help="the module's members.json, to tell the target's callees apart by name")
    parser.add_argument("--out", type=Path, help="private report")
    args = parser.parse_args()
    try:
        entry = int(args.entry, 16)
    except ValueError:
        parser.error("--entry is a hexadecimal virtual address")
    if args.size <= 0:
        parser.error("--size must be positive")
    try:
        obj = coff.ObjectFile(str(args.object))
        with open(args.target, "rb") as handle:
            image = peinfo.summarize(handle)
        candidate_calls = calls_of_object(obj, args.function, args.size)
        names = member_names(args.members) if args.members else None
        target_calls = calls_of_target(str(args.target), entry, args.size, image, names)
    except (OSError, ValueError, coff.CoffError) as exc:
        print(str(exc), file=sys.stderr)
        return 3
    except LookupError as exc:
        print(str(exc), file=sys.stderr)
        return 3
    findings = compare(target_calls, candidate_calls)
    report = {"schema": SCHEMA, "tool": "call_targets.py", "tool_version": TOOL_VERSION,
              "function": args.function, "target_entry": "0x%08x" % entry, "size": args.size,
              "target_calls": [{"offset": off, "address": "0x%08x" % address, "kind": kind}
                               for off, address, kind in target_calls],
              "candidate_calls": [{"offset": off, "symbol": symbol, "kind": kind}
                                  for off, symbol, kind in candidate_calls],
              "findings": findings}
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"function": args.function, "target_calls": len(target_calls),
                      "candidate_calls": len(candidate_calls), "findings": len(findings)}, sort_keys=True))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
