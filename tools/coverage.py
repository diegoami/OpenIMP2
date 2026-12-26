"""Audit map names against the function entries of one executable.

The map describes an earlier build, so symbol addresses are realigned: a global
alignment maximizes the number of map symbols that land on function entries while
penalizing every change of shift (the shift may only grow along link order). A null
model with shuffled symbol addresses shows how much the method can fit by chance.
A seeded sample of matches is corroborated independently against strings referenced
by the sampled function bodies. All counts have explicit denominators; a missing map
or an empty population yields unknown, never zero.

Inputs are private artifacts produced by mapsum.py, the Ghidra baseline and the
executable itself. The console output holds counts only; sampled names go to
--sample-out, which must stay private.

Exit codes: 0 report produced, 1 inputs missing (unknown reported), 2 usage error.
"""

import argparse
import array
import bisect
from collections import Counter, defaultdict
import json
from pathlib import Path
import random
import re
import struct
import sys

try:
    from tools import peinfo
except ImportError:  # run as a script from any working directory
    import peinfo

DEFAULT_RANGE = (-4096, 262144)
SOURCE_FILE = re.compile(r"(?:^|[\\/])([A-Za-z0-9_]+)\.(?:cpp|c|h|hpp)\b", re.I)


def parse_ilv(entries_path):
    rows = []
    with open(entries_path, newline="", encoding="utf-8") as handle:
        for index, line in enumerate(handle):
            if index == 0 and line.startswith("address,"):
                continue
            rows.append(line.split(","))
    return rows


def load_functions(path):
    """Return [(entry, size, outcome)] from a DecompBaseline listing."""
    functions = []
    with open(path, newline="", encoding="utf-8") as handle:
        first = True
        for line in handle:
            fields = line.rstrip("\n").split(",")
            if first or len(fields) < 6 or not fields[0].isalnum():
                first = False
                continue
            functions.append((int(fields[0], 16), int(fields[1]), fields[5]))
    return functions


def load_symbols(path):
    """Return map symbols in code segments: dicts with segment, offset, name, flag, object."""
    symbols = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            if row["segment"] == 1:
                symbols.append(row)
    return symbols


def image_addresses(symbols, sections, image_base):
    """Map segment:offset to the address it would have in the image's section layout."""
    result = []
    for symbol in symbols:
        index = symbol["segment"] - 1
        if index < len(sections):
            result.append(image_base + sections[index]["rva"] + symbol["offset"])
    return result


def ilt_targets(data, sections, image_base):
    """Return (targets, table_end) for a run of 5-byte jmp stubs at the start of the code."""
    code = next((section for section in sections if "executable" in section["flags"]), None)
    if code is None:
        return [], None
    start = code["raw_offset"]
    offset = start
    while offset < start + 16 and data[offset] in (0x90, 0xCC):
        offset += 1
    targets = []
    while offset + 5 <= len(data) and data[offset] == 0xE9:
        relative = struct.unpack_from("<i", data, offset + 1)[0]
        va = image_base + code["rva"] + (offset - start)
        target = va + 5 + relative
        if not image_base + code["rva"] <= target < image_base + code["rva"] + code["virtual_size"]:
            break
        targets.append(target)
        offset += 5
    return targets, image_base + code["rva"] + (offset - start)


def candidate_shifts(symbols, entries, low, high, min_support=10, min_fraction=0.25):
    """Return sorted shifts d supported by many symbols (an entry lies within tolerance of s + d).

    Entries are dense, so every shift collects some support by chance. A shift is kept only
    when its support reaches the larger of min_support and min_fraction of the best support.
    """
    counts = Counter()
    for symbol in symbols:
        lo = bisect.bisect_left(entries, symbol + low)
        hi = bisect.bisect_left(entries, symbol + high + 1)
        for entry in entries[lo:hi]:
            counts[entry - symbol] += 1
    threshold = max(min_support, min_fraction * max(counts.values(), default=0))
    return sorted(shift for shift, count in counts.items() if count >= threshold)


def hit_rows(symbols, entries, shifts, tolerance):
    """Return one row per symbol: 1 where an entry lies within tolerance of symbol + shift."""
    width = len(shifts)
    rows = []
    for symbol in symbols:
        row = bytearray(width)
        lo = bisect.bisect_left(entries, symbol + shifts[0] - tolerance)
        hi = bisect.bisect_left(entries, symbol + shifts[-1] + tolerance + 1)
        for entry in entries[lo:hi]:
            delta = entry - symbol
            first = bisect.bisect_left(shifts, delta - tolerance)
            last = bisect.bisect_left(shifts, delta + tolerance + 1)
            if last > first:
                row[first:last] = b"\x01" * (last - first)
        rows.append(row)
    return rows


def align(symbols, entries, shifts, cost, tolerance=0):
    """Global alignment of sorted symbols to sorted entries with piecewise, non-decreasing shifts.

    A symbol matches when an entry lies within tolerance of symbol + shift. The score is
    matches minus cost per shift change. Returns the matches as (symbol index, entry index)
    pairs, the shift index chosen for each symbol, the number of shift changes and the score.
    """
    if not symbols or not entries or not shifts:
        return [], array.array("i"), 0, 0.0
    width, count = len(shifts), len(symbols)
    rows = hit_rows(symbols, entries, shifts, tolerance)
    best = [0] * width
    flag = bytearray(count * width)
    jump = array.array("i", [-1]) * (count * width)
    for index, symbol in enumerate(symbols):
        base, hits = index * width, rows[index]
        updated = [0] * width
        prefix, prefix_index = float("-inf"), -1
        for d in range(width):
            if best[d] - cost > prefix:
                prefix, prefix_index = best[d] - cost, d
            continuing = best[d] + hits[d]
            switched = prefix + hits[d]
            if switched > continuing:
                updated[d], jump[base + d] = switched, prefix_index
            else:
                updated[d], jump[base + d] = continuing, -1
            flag[base + d] = hits[d]
        best = updated
    shift_index = max(range(width), key=lambda d: best[d])
    score = best[shift_index]
    matches, chosen = [], array.array("i", [-1]) * count
    breakpoints = 0
    for index in range(count - 1, -1, -1):
        base = index * width
        chosen[index] = shift_index
        if flag[base + shift_index]:
            predicted = symbols[index] + shifts[shift_index]
            near = bisect.bisect_left(entries, predicted - tolerance)
            candidates = [entry for entry in entries[near:near + 2] if abs(entry - predicted) <= tolerance]
            if candidates:
                matches.append((index, near + (1 if len(candidates) == 2 and abs(candidates[1] - predicted) < abs(candidates[0] - predicted) else 0)))
        source = jump[base + shift_index]
        if source >= 0:
            breakpoints += 1
            shift_index = source
    matches.reverse()
    return matches, chosen, breakpoints, score


def assess(symbols, entries, shifts, cost, tolerance=0):
    """Return the distinct sets and their sizes for one alignment."""
    symbols, entries = sorted(symbols), sorted(entries)
    if not symbols or not entries or not shifts:
        reason = ("no symbols" if not symbols else "no function entries" if not entries
                  else "no supported shift candidate")
        return {"status": "unknown", "reason": reason, "symbols": len(symbols), "entries": len(entries)}
    matches, chosen, breakpoints, score = align(symbols, entries, shifts, cost, tolerance)
    by_entry = defaultdict(list)
    for symbol_index, entry_index in matches:
        by_entry[entry_index].append(symbol_index)
    return {
        "status": "measured",
        "symbols": len(symbols), "entries": len(entries),
        "exact_address_matches": sum(1 for symbol in symbols if symbol in set(entries)),
        "aligned_matches": len(matches),
        "matched_entries": len(by_entry),
        "ambiguous_entries_with_several_symbols": sum(1 for group in by_entry.values() if len(group) > 1),
        "rejected_symbols_not_on_an_entry": len(symbols) - len(matches),
        "unmatched_entries": len(entries) - len(by_entry),
        "breakpoints": breakpoints, "score": score, "matches": matches,
    }


def object_group(object_name):
    """Classify a map symbol's object column: game source, MFC, CRT, import library or other."""
    if not object_name:
        return "unassigned"
    if object_name == "<common>":
        return "common"
    if ":" in object_name:
        library, _, member = object_name.rpartition(":")
        if member.lower().endswith((".dll", ".drv")):  # import library: "kernel32:KERNEL32.dll"
            return "imports"
        library = library.lower()
        if library.startswith("nafx") or library.startswith("mfc"):
            return "mfc"
        if library.startswith("libc") or library.startswith("libci"):
            return "crt"
        return "other_library"
    return "game"


def breakdown(meta, matches, chosen, shifts, entries):
    """Return matched and total symbols per object group for one alignment."""
    groups = defaultdict(lambda: {"symbols": 0, "flagged_functions": 0, "matched": 0, "matched_flagged": 0})
    matched = {symbol_index for symbol_index, _ in matches}
    for index, row in enumerate(meta):
        group = groups[object_group(row["object"])]
        group["symbols"] += 1
        group["flagged_functions"] += row["flag"] == "f"
        if index in matched:
            group["matched"] += 1
            group["matched_flagged"] += row["flag"] == "f"
    for group in groups.values():
        group["matched_fraction"] = group["matched"] / group["symbols"] if group["symbols"] else None
    return {name: dict(group) for name, group in sorted(groups.items())}


def null_model(symbols, entries, shifts, cost, runs, seed, tolerance=0):
    """Mean and maximum matches for shuffled symbol addresses drawn from the map's range."""
    generator = random.Random(seed)
    low, high = min(symbols), max(symbols)
    results = []
    for _ in range(runs):
        shuffled = sorted(generator.randint(low, high) for _ in symbols)
        results.append(len(align(shuffled, entries, shifts, cost, tolerance)[0]))
    return {"runs": runs, "seed": seed, "mean_matches": sum(results) / len(results) if results else None,
            "max_matches": max(results) if results else None, "min_matches": min(results) if results else None}


def undecorate(name):
    """Return plain-text candidates for a decorated symbol name."""
    candidates = [name]
    if name.startswith("?"):
        parts = name[1:].split("@")
        parts = [part for part in parts if part]
        if len(parts) >= 2:
            candidates.append(parts[1] + "::" + parts[0])
        candidates.append(parts[0])
    elif name.startswith("_"):
        candidates.append(name.lstrip("_"))
    return candidates


def read_strings(data, sections, image_base):
    """Return {address: text} for printable strings in data sections."""
    strings = {}
    for section in sections:
        if "executable" in section["flags"]:
            continue
        blob = data[section["raw_offset"]:section["raw_offset"] + section["raw_size"]]
        for match in re.finditer(rb"[\x20-\x7e]{4,}", blob):
            strings[image_base + section["rva"] + match.start()] = match.group(0).decode("ascii")
    return strings


def corroborate(body, symbol_name, object_name, strings):
    """Classify one sampled function by the strings its body references."""
    referenced = set()
    for offset in range(0, max(len(body) - 3, 0)):
        value = struct.unpack_from("<I", body, offset)[0]
        if value in strings:
            referenced.add(strings[value])
    names = set(undecorate(symbol_name))
    strong = any(text in names or any(text.endswith("::" + candidate) for candidate in names) for text in referenced)
    own = Path(object_name.rsplit(":", 1)[-1]).stem if object_name else None  # strip "lib:" prefixes
    files = {match.group(1) for text in referenced for match in [SOURCE_FILE.search(text)] if match}
    if strong:
        return "name_string"
    if own and own in files:
        return "own_source_file"
    if files:
        return "other_source_file"
    return "undetermined"


def sample(matches, objects, size, seed):
    """Pick up to size matches spread over object files; return indexes into matches."""
    generator = random.Random(seed)
    groups = defaultdict(list)
    for index, (symbol_index, _) in enumerate(matches):
        groups[objects[symbol_index]].append(index)
    picked = []
    keys = sorted(groups)
    generator.shuffle(keys)
    while len(picked) < size and any(groups.values()):
        for key in keys:
            if groups[key] and len(picked) < size:
                picked.append(groups[key].pop(generator.randrange(len(groups[key]))))
    return sorted(picked)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--symbols", type=Path, help="private map symbols from mapsum.py --symbols")
    parser.add_argument("--functions", type=Path, help="functions.csv from the baseline")
    parser.add_argument("--exe", type=Path, help="the executable the entries come from")
    parser.add_argument("--out", type=Path, help="private folder for the sample listing")
    parser.add_argument("--cost", type=float, default=3.0, help="score cost of one shift change")
    parser.add_argument("--shift-min", type=int, default=DEFAULT_RANGE[0])
    parser.add_argument("--shift-max", type=int, default=DEFAULT_RANGE[1])
    parser.add_argument("--min-support", type=int, default=10, help="minimum support for a shift to be considered")
    parser.add_argument("--min-fraction", type=float, default=0.25,
                        help="support threshold as a fraction of the best-supported shift")
    parser.add_argument("--tolerance", type=int, nargs="+", default=[0, 16],
                        help="allowed distance between predicted address and entry, in bytes")
    parser.add_argument("--null-runs", type=int, default=0, help="shuffled-address control runs per tolerance")
    parser.add_argument("--sample", type=int, default=0, help="matches to corroborate against strings")
    parser.add_argument("--seed", type=int, default=20261226)
    args = parser.parse_args()
    report = {"schema": 1, "tool": "coverage.py", "parameters": {
        "cost": args.cost, "shift_range": [args.shift_min, args.shift_max], "min_support": args.min_support,
        "min_fraction": args.min_fraction, "tolerances": args.tolerance, "seed": args.seed}}
    if args.functions is None or args.exe is None:
        report["function_discovery"] = {"status": "unknown", "reason": "function listing or executable not supplied",
                                        "numerator": None}
        if args.symbols is None:
            report["name_attribution"] = {"status": "unknown", "reason": "no map symbols supplied", "numerator": None}
        print(json.dumps(report, indent=2, sort_keys=True))
        return 1
    functions = load_functions(args.functions)
    with open(args.exe, "rb") as handle:
        image = peinfo.summarize(handle)
        handle.seek(0)
        data = handle.read()
    sections, image_base = image["sections"], image["image_base"]
    targets, table_end = ilt_targets(data, sections, image_base)
    decompiler = {entry for entry, _, _ in functions if table_end is None or entry >= table_end}
    jump_table = set(targets)
    entries = sorted(decompiler | jump_table)
    sizes = {entry: size for entry, size, _ in functions}
    report["function_discovery"] = {
        "status": "measured", "eligible_entries": len(entries), "decompiler_entries": len(decompiler),
        "jump_table_entries": len(jump_table), "both": len(decompiler & jump_table),
        "decompiler_only": len(decompiler - jump_table), "jump_table_only": len(jump_table - decompiler),
        "decompiler_entries_inside_jump_table": len(functions) - len(decompiler)}
    if args.symbols is None:
        report["name_attribution"] = {"status": "unknown", "reason": "no map symbols supplied", "numerator": None}
        print(json.dumps(report, indent=2, sort_keys=True))
        return 1
    meta = load_symbols(args.symbols)
    symbols = image_addresses(meta, sections, image_base)
    shifts = candidate_shifts(symbols, entries, args.shift_min, args.shift_max, args.min_support, args.min_fraction)
    report["candidate_shifts"] = len(shifts)
    report["map_code_symbols"] = len(symbols)
    report["name_attribution"], report["null_model"] = {}, {}
    for tolerance in sorted(set(args.tolerance)):
        result = assess(symbols, entries, shifts, args.cost, tolerance)
        matches, chosen, _, _ = align(symbols, entries, shifts, args.cost, tolerance)
        assert len(matches) == result["aligned_matches"]
        result.pop("matches")
        result["by_object_group"] = breakdown(meta, matches, chosen, shifts, entries)
        result["tolerance"] = tolerance
        result["fraction_of_symbols_matched"] = (result["aligned_matches"] / result["symbols"]
                                                 if result["symbols"] else None)
        result["fraction_of_entries_named"] = (result["matched_entries"] / result["entries"]
                                               if result["entries"] else None)
        report["name_attribution"][str(tolerance)] = result
        if args.null_runs and result["status"] == "measured":
            report["null_model"][str(tolerance)] = null_model(symbols, entries, shifts, args.cost, args.null_runs,
                                                              args.seed, tolerance)
    if args.sample and args.out:
        tolerance = min(args.tolerance)
        matches, chosen, _, _ = align(symbols, entries, shifts, args.cost, tolerance)
        objects = [row["object"] for row in meta]
        picked = sample(matches, objects, args.sample, args.seed)
        strings = read_strings(data, sections, image_base)
        verdicts = Counter()
        args.out.mkdir(parents=True, exist_ok=True)
        with open(args.out / "sample.jsonl", "w", encoding="utf-8") as handle:
            for index in picked:
                symbol_index, entry_index = matches[index]
                entry = entries[entry_index]
                offset = peinfo.rva_to_offset(sections, image["size_of_headers"], entry - image_base)
                size = sizes.get(entry, 0)
                body = data[offset:offset + size] if offset is not None and size else b""
                verdict = corroborate(body, meta[symbol_index]["name"], meta[symbol_index]["object"], strings)
                verdicts[verdict] += 1
                handle.write(json.dumps({"entry": "%08x" % entry, "map_symbol": "%08x" % symbols[symbol_index],
                                         "shift": shifts[chosen[symbol_index]], "name": meta[symbol_index]["name"],
                                         "object": meta[symbol_index]["object"], "verdict": verdict},
                                        sort_keys=True) + "\n")
        report["sample"] = {"size": len(picked), "seed": args.seed, "tolerance": tolerance, "verdicts": dict(verdicts)}
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
