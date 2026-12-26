"""Summarise a Microsoft-style linker map without printing names or raw rows.

Parses the header (timestamp, preferred load address), the segment table and the
symbol tables. The console output holds counts only: rows accepted and rejected,
symbols per segment, duplicate addresses, ambiguous entries and names seen at several
addresses. With --exe, the map's layout and dates are compared with a PE image to show
whether the map can describe that build. Names and rows are written only when
--symbols PATH is given; keep that file private.

Exit codes: 0 recognised linker map, 1 not recognised, 2 usage or access error.
"""

import argparse
import datetime
import json
from pathlib import Path
import re
import sys

try:
    from tools import peinfo
except ImportError:  # run as a script from any working directory
    import peinfo

TIMESTAMP = re.compile(r"Timestamp is ([0-9A-Fa-f]+) \(([^)]*)\)")
LOAD_ADDRESS = re.compile(r"Preferred load address is ([0-9A-Fa-f]+)")
SEGMENT_HEAD = re.compile(r"^\s*Start\s+Length\s+Name\s+Class\s*$", re.I)
SEGMENT_ROW = re.compile(r"^ ([0-9A-Fa-f]{4}):([0-9A-Fa-f]{8}) ([0-9A-Fa-f]{8})H (\S+)\s+(\S+)\s*$")
SYMBOL_HEAD = re.compile(r"^\s*Address\s+Publics by Value.*$|^\s*Static symbols\s*$|^\s*Address\s+Publics by Name.*$", re.I)
ENTRY = re.compile(r"entry point at\s+([0-9A-Fa-f]{4}):([0-9A-Fa-f]{8})", re.I)
ADDRESS = re.compile(r"^ ([0-9A-Fa-f]{4}):([0-9A-Fa-f]{8})(?:\s+(.*))?$")
HEX8 = re.compile(r"^[0-9A-Fa-f]{8}$")
TABLES = {"publics": "Address         Publics by Value", "static": "Static symbols"}


def parse(text):
    """Return a structure describing the map: header, segments, symbols and rejects."""
    lines = text.splitlines()
    result = {"title": None, "timestamp": None, "timestamp_date": None, "load_address": None,
              "segments": [], "entry": None, "symbols": [], "rejected": [], "tables": [], "header_lines": 0}
    table, in_segments, parsed_title = None, False, None
    for number, raw in enumerate(lines, 1):
        line = raw.rstrip()
        if not line.strip():
            in_segments = False
            continue
        match = TIMESTAMP.search(line) or LOAD_ADDRESS.search(line)
        if match:
            if match.re is TIMESTAMP:
                result["timestamp"] = int(match.group(1), 16)
                result["timestamp_date"] = match.group(2).strip()
            else:
                result["load_address"] = int(match.group(1), 16)
            result["header_lines"] += 1
            continue
        if SEGMENT_HEAD.match(line):
            in_segments = True
            result["header_lines"] += 1
            continue
        entry = ENTRY.search(line)
        if entry:
            result["entry"] = (int(entry.group(1), 16), int(entry.group(2), 16))
            result["header_lines"] += 1
            continue
        if number == 1 and parsed_title is None:
            parsed_title = line.strip()  # the image title stays private; only its presence is reported
            continue
        if SYMBOL_HEAD.match(line):
            table = "static" if line.strip().lower().startswith("static") else "publics"
            result["tables"].append(table)
            result["header_lines"] += 1
            continue
        if in_segments:
            segment = SEGMENT_ROW.match(line)
            if segment:
                result["segments"].append({"segment": int(segment.group(1), 16), "offset": int(segment.group(2), 16),
                                           "length": int(segment.group(3), 16), "class": segment.group(5).upper()})
                continue
        address = ADDRESS.match(line)
        if address and table is not None and address.group(3):
            tokens = address.group(3).split()
            symbol = {"segment": int(address.group(1), 16), "offset": int(address.group(2), 16),
                      "name": tokens[0], "flag": None, "object": None, "rva_base": None, "table": table, "line": number}
            rest = tokens[1:]
            if rest and HEX8.match(rest[0]):
                symbol["rva_base"] = int(rest[0], 16)
                rest = rest[1:]
            if rest and rest[0] in ("f", "i"):
                symbol["flag"] = rest[0]
                rest = rest[1:]
            symbol["object"] = " ".join(rest) if rest else None
            result["symbols"].append(symbol)
            continue
        result["rejected"].append(number)
    result["title"] = parsed_title
    return result


def summarize(parsed):
    """Return counts with explicit denominators; no names."""
    code_segments = {segment["segment"] for segment in parsed["segments"] if segment["class"] == "CODE"}
    symbols = parsed["symbols"]
    by_address, by_name = {}, {}
    for symbol in symbols:
        by_address.setdefault((symbol["segment"], symbol["offset"]), []).append(symbol)
        by_name.setdefault(symbol["name"], set()).add((symbol["segment"], symbol["offset"]))
    duplicated = {key: rows for key, rows in by_address.items() if len(rows) > 1}
    rows_total = len(symbols) + len(parsed["rejected"])
    per_segment = {}
    for segment in parsed["segments"]:
        entry = per_segment.setdefault(segment["segment"], {"class": segment["class"], "segments": 0, "bytes": 0, "symbols": 0})
        entry["segments"] += 1
        entry["bytes"] += segment["length"]
    for symbol in symbols:
        per_segment.setdefault(symbol["segment"], {"class": None, "segments": 0, "bytes": 0, "symbols": 0})["symbols"] += 1
    return {
        "header": {"timestamp": parsed["timestamp"], "timestamp_date": parsed["timestamp_date"],
                   "load_address": parsed["load_address"], "entry": list(parsed["entry"]) if parsed["entry"] else None,
                   "has_title": parsed["title"] is not None or parsed["header_lines"] > 0},
        "rows": {"total": rows_total, "accepted": len(symbols), "rejected": len(parsed["rejected"]),
                 "rejected_fraction": len(parsed["rejected"]) / rows_total if rows_total else None},
        "symbols": {
            "total": len(symbols),
            "unique_names": len(by_name),
            "unique_addresses": len(by_address),
            "flagged_functions": sum(1 for symbol in symbols if symbol["flag"] == "f"),
            "in_code_segments": sum(1 for symbol in symbols if symbol["segment"] in code_segments),
            "in_code_segments_and_flagged": sum(1 for symbol in symbols if symbol["segment"] in code_segments and symbol["flag"] == "f"),
        },
        "duplicates": {
            "addresses_with_multiple_rows": len(duplicated),
            "rows_involved": sum(len(rows) for rows in duplicated.values()),
            "ambiguous_addresses_with_different_names": sum(1 for rows in duplicated.values() if len({row["name"] for row in rows}) > 1),
            "exact_duplicate_rows": sum(len(rows) - 1 for rows in duplicated.values() if len({row["name"] for row in rows}) == 1),
        },
        "names_at_multiple_addresses": sum(1 for addresses in by_name.values() if len(addresses) > 1),
        "tables": parsed["tables"],
        "segments": [{"segment": key, **value} for key, value in sorted(per_segment.items())],
    }


def provenance(parsed, exe):
    """Compare the map's dates, segment sizes and entry point with a PE image."""
    with open(exe, "rb") as handle:
        image = peinfo.summarize(handle)
    sections = image["sections"]
    groups = {}
    for segment in parsed["segments"]:
        groups.setdefault(segment["segment"], 0)
        groups[segment["segment"]] += segment["length"]
    comparison = []
    for index, section in enumerate(sections, 1):
        map_bytes = groups.get(index)
        comparison.append({"section": section["name"], "map_bytes": map_bytes, "image_bytes": section["virtual_size"],
                           "delta": None if map_bytes is None else section["virtual_size"] - map_bytes})
    entry = None
    if parsed["entry"] and sections:
        segment, offset = parsed["entry"]
        entry = {"map_rva": sections[segment - 1]["rva"] + offset if segment <= len(sections) else None,
                 "image_rva": image["entry_rva"]}
        if entry["map_rva"] is not None:
            entry["delta"] = image["entry_rva"] - entry["map_rva"]
    map_date = datetime.datetime.fromtimestamp(parsed["timestamp"], datetime.timezone.utc) if parsed["timestamp"] else None
    pe_date = datetime.datetime.fromtimestamp(image["timestamp"], datetime.timezone.utc)
    return {
        "map_timestamp_date": map_date.isoformat() if map_date else None,
        "image_timestamp_date": pe_date.isoformat(),
        "image_minus_map_days": round((pe_date - map_date).total_seconds() / 86400, 2) if map_date else None,
        "preferred_load_address_matches": parsed["load_address"] == image["image_base"] if parsed["load_address"] else None,
        "sections": comparison,
        "entry": entry,
        "layout_agrees": all(row["delta"] == 0 for row in comparison) and bool(comparison)
        and (entry is None or entry.get("delta") == 0) and len(groups) <= len(sections),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("map", type=Path)
    parser.add_argument("--exe", type=Path, help="PE image to compare the map against (read only)")
    parser.add_argument("--symbols", type=Path, help="private JSON Lines file with every accepted row")
    args = parser.parse_args()
    try:
        parsed = parse(args.map.read_text(encoding="latin-1"))
    except OSError:
        parser.error("Cannot read the map file. Check the path and read permissions.")
    recognised = parsed["timestamp"] is not None and bool(parsed["segments"]) and "publics" in parsed["tables"]
    report = summarize(parsed) if recognised else {"recognised": False, "header_lines": parsed["header_lines"],
                                                   "segments": len(parsed["segments"]), "tables": parsed["tables"]}
    report["recognised"] = recognised
    if recognised and args.exe:
        try:
            report["provenance"] = provenance(parsed, args.exe)
        except OSError:
            parser.error("Cannot read the executable. Check the path and read permissions.")
        except peinfo.PEError:
            parser.error("The file given with --exe is not a PE image.")
    if recognised and args.symbols:
        try:
            args.symbols.parent.mkdir(parents=True, exist_ok=True)
            with open(args.symbols, "w", encoding="utf-8") as handle:
                for symbol in parsed["symbols"]:
                    handle.write(json.dumps(symbol, sort_keys=True) + "\n")
        except OSError:
            parser.error("Cannot write the symbols file. Check the output folder.")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if recognised else 1


if __name__ == "__main__":
    raise SystemExit(main())
