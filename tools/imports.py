"""PE import table, IAT slot, import-thunk accounting and import-library hint comparison.

Reads a PE32/PE32+ image without executing it and accounts for:
  1. Every slot in the Import Address Table (IAT) data directory: active imports (named or
     by ordinal, with hint values), per-DLL null terminators, and zero-filled padding slots
     (such as MSVC incremental-link IAT padding).
  2. Every 6-byte import thunk (FF 25 <slot_va>, jmp dword ptr [IAT]) in executable sections,
     attributed to its DLL and imported function or ordinal, plus a separate count of direct
     indirect calls (FF 15 <slot_va>).
  3. Import-library (.lib) hint comparison against one or more labelled sets of import libraries
     (a folder, searched recursively, or one file), in both record formats: COFF short import
     objects and classic .idata$6 import members. A DLL the image imports under another name
     can be compared with the libraries of its original name.

The incremental links of this linker leave a known number of zero slots after each DLL's
imports (10 + floor(entries / 5)); the tool reports how many DLLs follow that rule.

The console and --summary outputs hold counts only (no DLL names, symbol names or paths);
--out receives the private full listing. Standard library only (Python 3.10+).

Exit codes: 0 completed, 2 usage error or unreadable input.
"""

import argparse
import hashlib
import json
from pathlib import Path
import struct

try:
    from tools import classify, coff, coverage, peinfo
except ImportError:  # run as a script from any working directory
    import classify
    import coff
    import coverage
    import peinfo

TOOL_VERSION = "1"
SCHEMA = "openimp2-imports-1"
IMPORT_NAME_ORDINAL = 0
IMPORT_NAME = 1
IMPORT_NAME_NOPREFIX = 2
IMPORT_NAME_UNDECORATE = 3
PADDING_RULE = "10 + floor(entries / 5) zero slots after each DLL's terminator"


class ImportsError(ValueError):
    """The PE import table or import library cannot be read."""


def _cstr(data, offset):
    if offset is None or offset < 0 or offset >= len(data):
        raise ImportsError("String offset out of range.")
    end = data.find(b"\0", offset)
    if end < 0:
        raise ImportsError("Unterminated string in PE image.")
    return data[offset:end].decode("latin-1")


def _rva_to_offset(sections, headers, rva):
    offset = peinfo.rva_to_offset(sections, headers, rva)
    if offset is None:
        raise ImportsError("RVA 0x%x does not map to file data." % rva)
    return offset


def _export_name_from_short(symbol_name, name_type):
    if name_type == IMPORT_NAME:
        return symbol_name
    trimmed = symbol_name[1:] if symbol_name[:1] in ("?", "@", "_") else symbol_name
    if name_type == IMPORT_NAME_NOPREFIX:
        return trimmed
    if name_type == IMPORT_NAME_UNDECORATE:
        at = trimmed.find("@")
        return trimmed[:at] if at >= 0 else trimmed
    return symbol_name


def read_imports(data, layout_pe):
    """Parse the PE import directory and account for every slot in the IAT directory."""
    _, fields, sections, entries = layout_pe
    base, headers = fields["image_base"], fields["size_of_headers"]
    is_pe64 = fields["format"] == "PE32+"
    slot_size = 8 if is_pe64 else 4
    slot_fmt = "<Q" if is_pe64 else "<I"
    ord_mask = (1 << 63) if is_pe64 else (1 << 31)

    imp_dir = entries[1] if len(entries) > 1 else (0, 0)
    iat_dir = entries[12] if len(entries) > 12 else (0, 0)

    dlls = []
    slot_info = {}  # slot_rva -> dict

    if imp_dir[0]:
        desc_off = _rva_to_offset(sections, headers, imp_dir[0])
        desc_index = 0
        while desc_off + 20 <= len(data):
            oft, timestamp, forwarder, name_rva, first_thunk = struct.unpack_from("<5I", data, desc_off)
            if (oft, timestamp, forwarder, name_rva, first_thunk) == (0, 0, 0, 0, 0):
                break
            dll_name = _cstr(data, _rva_to_offset(sections, headers, name_rva))
            lookup_rva = oft if oft else first_thunk
            lookup_off = _rva_to_offset(sections, headers, lookup_rva)
            iat_off = _rva_to_offset(sections, headers, first_thunk)
            items = []
            idx = 0
            while lookup_off + slot_size * (idx + 1) <= len(data):
                entry = struct.unpack_from(slot_fmt, data, lookup_off + slot_size * idx)[0]
                slot_rva = first_thunk + slot_size * idx
                slot_va = base + slot_rva
                slot_file_off = iat_off + slot_size * idx
                if entry == 0:
                    slot_info[slot_rva] = {
                        "kind": "terminator",
                        "dll": dll_name,
                        "descriptor_index": desc_index,
                    }
                    break
                if entry & ord_mask:
                    item = {
                        "slot_rva": slot_rva,
                        "slot_va": slot_va,
                        "slot_offset": slot_file_off,
                        "dll": dll_name,
                        "descriptor_index": desc_index,
                        "index_in_dll": idx,
                        "by_ordinal": True,
                        "ordinal": entry & 0xFFFF,
                        "hint": None,
                        "name": None,
                        "hint_name_rva": None,
                    }
                else:
                    hn_rva = entry & 0x7FFFFFFF
                    hn_off = _rva_to_offset(sections, headers, hn_rva)
                    hint = struct.unpack_from("<H", data, hn_off)[0]
                    sym_name = _cstr(data, hn_off + 2)
                    item = {
                        "slot_rva": slot_rva,
                        "slot_va": slot_va,
                        "slot_offset": slot_file_off,
                        "dll": dll_name,
                        "descriptor_index": desc_index,
                        "index_in_dll": idx,
                        "by_ordinal": False,
                        "ordinal": None,
                        "hint": hint,
                        "name": sym_name,
                        "hint_name_rva": hn_rva,
                    }
                items.append(item)
                slot_info[slot_rva] = {"kind": "import", **item}
                idx += 1
            dlls.append({
                "index": desc_index,
                "dll": dll_name,
                "original_first_thunk_rva": oft,
                "first_thunk_rva": first_thunk,
                "timestamp": timestamp,
                "forwarder_chain": forwarder,
                "imports_total": len(items),
                "by_name": sum(1 for it in items if not it["by_ordinal"]),
                "by_ordinal": sum(1 for it in items if it["by_ordinal"]),
                "imports": items,
            })
            desc_off += 20
            desc_index += 1

    iat_slots = []
    if iat_dir[0] and iat_dir[1]:
        iat_rva, iat_size = iat_dir
        iat_file_off = _rva_to_offset(sections, headers, iat_rva)
        slot_count = iat_size // slot_size
        # Track the preceding DLL for zero-filled padding between/after DLL IAT blocks.
        last_dll = None
        for idx in range(slot_count):
            rva = iat_rva + slot_size * idx
            va = base + rva
            foff = iat_file_off + slot_size * idx
            raw_val = struct.unpack_from(slot_fmt, data, foff)[0]
            info = slot_info.get(rva)
            if info is not None:
                last_dll = info["dll"]
                row = {"slot_index": idx, "slot_rva": rva, "slot_va": va, "slot_offset": foff,
                       "raw_value": raw_val, **info}
            elif raw_val == 0:
                row = {"slot_index": idx, "slot_rva": rva, "slot_va": va, "slot_offset": foff,
                       "raw_value": 0, "kind": "padding", "after_dll": last_dll}
            else:
                row = {"slot_index": idx, "slot_rva": rva, "slot_va": va, "slot_offset": foff,
                       "raw_value": raw_val, "kind": "unmapped"}
            iat_slots.append(row)
    else:
        # Fallback if the IAT data directory (12) is absent: enumerate descriptor slots only.
        for idx, rva in enumerate(sorted(slot_info)):
            info = slot_info[rva]
            foff = _rva_to_offset(sections, headers, rva)
            raw_val = struct.unpack_from(slot_fmt, data, foff)[0]
            iat_slots.append({"slot_index": idx, "slot_rva": rva, "slot_va": base + rva,
                              "slot_offset": foff, "raw_value": raw_val, **info})

    # padding after each run in memory order: up to the next run's first slot or the end of the directory
    by_address = sorted(dlls, key=lambda dll: dll["first_thunk_rva"])
    directory_end = iat_dir[0] + iat_dir[1]
    padding = []
    for position, dll in enumerate(by_address):
        first = dll["first_thunk_rva"]
        end = first + slot_size * (dll["imports_total"] + 1)
        following = by_address[position + 1]["first_thunk_rva"] if position + 1 < len(by_address) else directory_end
        slots = [row for row in iat_slots if end <= row["slot_rva"] < following] if iat_dir[0] and iat_dir[1] else []
        padding.append({
            "descriptor_index": dll["index"], "dll": dll["dll"], "slots": len(slots), "expected": 10 + dll["imports_total"] // 5,
            "all_zero": bool(slots) and all(row["kind"] == "padding" and row["raw_value"] == 0 for row in slots),
            "runs_in_descriptor_order": following >= end,      # the next run (or the directory end) does not precede this one
        })
        dll["padding_slots_after"] = len(slots)
    for entry in padding:
        entry["follows_rule"] = entry["slots"] == entry["expected"] and entry["all_zero"] and entry["runs_in_descriptor_order"]

    return {
        "slot_size": slot_size,
        "padding_rule": PADDING_RULE,
        "padding": padding,
        "descriptors_in_memory_order": [dll["index"] for dll in by_address] == list(range(len(by_address))),
        "import_directory": {"rva": imp_dir[0], "size": imp_dir[1]},
        "iat_directory": {"rva": iat_dir[0], "size": iat_dir[1],
                          "slot_count": iat_dir[1] // slot_size if iat_dir[0] and iat_dir[1] else len(iat_slots)},
        "dlls": dlls,
        "iat_slots": iat_slots,
    }


def find_import_thunks(data, layout_pe, parsed_imports, functions=None):
    """Find every 6-byte FF 25 import thunk (and separately FF 15 indirect calls) into the IAT."""
    _, fields, sections, entries = layout_pe
    base, headers = fields["image_base"], fields["size_of_headers"]
    iat_dir = entries[12] if len(entries) > 12 else (0, 0)
    by_slot_va = {slot["slot_va"]: slot for slot in parsed_imports["iat_slots"]}

    if iat_dir[0] and iat_dir[1]:
        low, high = base + iat_dir[0], base + iat_dir[0] + iat_dir[1]
    elif by_slot_va:
        low, high = min(by_slot_va), max(by_slot_va) + parsed_imports["slot_size"]
    else:
        return {"thunks": [], "indirect_calls": []}

    part = classify.partition(data, layout_pe, functions)
    code_intervals = [
        (start, end, cls, info) for start, end, cls, info in part["intervals"]
        if cls in (classify.CODE_ILT, classify.CODE_FUNCTION, classify.CODE_UNDISCOVERED, classify.CODE_UNCLASSIFIED)
    ]

    thunks = []
    indirect_calls = []
    for opcode, target_list in ((b"\xff\x25", thunks), (b"\xff\x15", indirect_calls)):
        for start, end, cls, info in code_intervals:
            pos = data.find(opcode, start, end - 4)
            while pos >= 0:
                slot_va = struct.unpack_from("<I", data, pos + 2)[0]
                if low <= slot_va < high:
                    va = classify.offset_to_va(sections, headers, base, pos)
                    slot = by_slot_va.get(slot_va)
                    row = {
                        "va": va,
                        "rva": va - base if va is not None else None,
                        "offset": pos,
                        "target_slot_va": slot_va,
                        "code_class": cls,
                        "function_entry": info.get("entry") if cls == classify.CODE_FUNCTION else None,
                        "slot_kind": slot["kind"] if slot else "outside",
                        "dll": slot.get("dll") if slot else None,
                        "by_ordinal": slot.get("by_ordinal") if slot and slot["kind"] == "import" else None,
                        "ordinal": slot.get("ordinal") if slot and slot["kind"] == "import" else None,
                        "hint": slot.get("hint") if slot and slot["kind"] == "import" else None,
                        "name": slot.get("name") if slot and slot["kind"] == "import" else None,
                    }
                    target_list.append(row)
                pos = data.find(opcode, pos + 1, end - 4)

    return {"thunks": thunks, "indirect_calls": indirect_calls}


def read_import_library(path):
    """Parse one COFF .lib file and return {dll_lower: {dll, by_name, by_ordinal, format}}."""
    data = Path(path).read_bytes()
    if data[:8] != coff.ARCHIVE_MAGIC:
        return {}
    members = coff.read_library(data, keep_import_objects=True)
    dll_map = {}

    def entry_for(dll_name, fmt):
        key = dll_name.lower()
        if key not in dll_map:
            dll_map[key] = {"dll": dll_name, "libraries": set(), "formats": set(),
                            "by_name": {}, "by_ordinal": {}}
        dll_map[key]["libraries"].add(Path(path).name)
        dll_map[key]["formats"].add(fmt)
        return dll_map[key]

    # First pass collects descriptor DLL names for classic COFF import libraries.
    descriptor_dlls = {}
    for member_name, body in members:
        if body[:4] == coff.IMPORT_OBJECT:
            continue
        try:
            obj = coff.ObjectFile.from_bytes(body)
        except coff.CoffError:
            continue
        sec_by_name = {sec["name"]: sec for sec in obj.sections}
        if ".idata$2" in sec_by_name and ".idata$6" in sec_by_name:
            sec6 = sec_by_name[".idata$6"]
            raw = body[sec6["raw"]:sec6["raw"] + sec6["size"]]
            dll_name = raw.split(b"\0", 1)[0].decode("latin-1")
            if dll_name:
                descriptor_dlls[member_name.lower()] = dll_name
                entry_for(dll_name, "coff")

    for member_name, body in members:
        if body[:4] == coff.IMPORT_OBJECT and len(body) >= 20:
            ord_or_hint, flags = struct.unpack_from("<HH", body, 16)
            name_type = (flags >> 2) & 0x7
            parts = body[20:].split(b"\0")
            if len(parts) < 2:
                continue
            sym_name = parts[0].decode("latin-1")
            dll_name = parts[1].decode("latin-1")
            if not dll_name:
                continue
            bucket = entry_for(dll_name, "short")
            if name_type == IMPORT_NAME_ORDINAL:
                bucket["by_ordinal"][ord_or_hint] = sym_name
            else:
                export_name = _export_name_from_short(sym_name, name_type)
                bucket["by_name"][export_name] = ord_or_hint
            continue

        try:
            obj = coff.ObjectFile.from_bytes(body)
        except coff.CoffError:
            continue
        sec_by_name = {sec["name"]: sec for sec in obj.sections}
        if ".idata$2" in sec_by_name:
            continue  # descriptor member, not an imported symbol
        if ".idata$4" not in sec_by_name and ".idata$5" not in sec_by_name:
            continue
        dll_name = descriptor_dlls.get(member_name.lower())
        if not dll_name and member_name.lower().endswith((".dll", ".drv", ".ocx", ".exe")):
            dll_name = member_name
        if not dll_name and len(descriptor_dlls) == 1:
            dll_name = next(iter(descriptor_dlls.values()))
        if not dll_name:
            continue
        bucket = entry_for(dll_name, "coff")
        if ".idata$6" in sec_by_name and sec_by_name[".idata$6"]["size"] >= 3:
            sec6 = sec_by_name[".idata$6"]
            raw = body[sec6["raw"]:sec6["raw"] + sec6["size"]]
            hint = struct.unpack_from("<H", raw, 0)[0]
            export_name = raw[2:].split(b"\0", 1)[0].decode("latin-1")
            if export_name:
                bucket["by_name"][export_name] = hint
        else:
            # Classic COFF import-by-ordinal: .idata$4 / .idata$5 holds 0x80000000 | ordinal.
            thunk_sec = sec_by_name.get(".idata$4") or sec_by_name.get(".idata$5")
            if thunk_sec and thunk_sec["size"] >= 4:
                val = struct.unpack_from("<I", body, thunk_sec["raw"])[0]
                if val & 0x80000000:
                    ordinal = val & 0xFFFF
                    imp_syms = [s["name"] for s in obj.symbols if s["name"].startswith("__imp_")]
                    bucket["by_ordinal"][ordinal] = imp_syms[0] if imp_syms else ("#%d" % ordinal)

    return {
        key: {
            "dll": val["dll"],
            "libraries": sorted(val["libraries"]),
            "formats": sorted(val["formats"]),
            "by_name": val["by_name"],
            "by_ordinal": val["by_ordinal"],
        }
        for key, val in dll_map.items()
    }


def scan_sdk(root):
    """Scan a folder of .lib files (recursively) or one library and merge the per-DLL import tables."""
    root = Path(root)
    merged = {}
    scanned_libs = 0
    import_libs = 0
    unreadable = 0
    other = 0
    for lib_path in ([root] if root.is_file() else sorted(root.rglob("*"))):
        if not lib_path.is_file() or lib_path.suffix.lower() != ".lib":
            continue
        # Skip non-MSVC Borland/Watcom OMF subdirectories when scanning an SDK tree.
        parts_lower = {part.lower() for part in lib_path.relative_to(root).parts}
        if parts_lower & {"borland", "watcom"}:
            continue
        scanned_libs += 1
        try:
            parsed = read_import_library(lib_path)
        except (coff.CoffError, ImportsError):
            unreadable += 1          # not an archive of this kind, or a malformed one: skipped, and counted
            continue
        if not parsed:
            other += 1                 # an archive without import records, or not an archive at all
            continue
        import_libs += 1
        for key, info in parsed.items():
            if key not in merged:
                merged[key] = {
                    "dll": info["dll"],
                    "libraries": list(info["libraries"]),
                    "formats": list(info["formats"]),
                    "by_name": dict(info["by_name"]),
                    "by_ordinal": dict(info["by_ordinal"]),
                }
            else:
                merged[key]["libraries"] = sorted(set(merged[key]["libraries"]) | set(info["libraries"]))
                merged[key]["formats"] = sorted(set(merged[key]["formats"]) | set(info["formats"]))
                merged[key]["by_name"].update(info["by_name"])
                merged[key]["by_ordinal"].update(info["by_ordinal"])
    return {"scanned_libs": scanned_libs, "import_libs": import_libs, "unreadable_libs": unreadable,
            "other_libs": other, "dlls": merged}


def compare_sdks(dll_entries, sdks, renamed=None):
    """Compare the executable's hints and ordinals against each labelled set of import libraries.

    `renamed` maps a DLL name as imported by the image to the name its libraries use, for an
    import that was renamed in place; the row records the name it was compared as.
    """
    renamed = {name.lower(): other for name, other in (renamed or {}).items()}
    matrix = []
    for dll_info in dll_entries:
        dll = dll_info["dll"]
        key = dll.lower()
        row = {"dll": dll, "imports_total": dll_info["imports_total"],
               "by_name": dll_info["by_name"], "by_ordinal": dll_info["by_ordinal"], "sdks": {}}
        for label, sdk in sdks.items():
            lib_info = sdk["dlls"].get(renamed.get(key, key).lower())
            if lib_info is not None and key in renamed:
                row["compared_as"] = renamed[key]
            if lib_info is None:
                row["sdks"][label] = {"status": "not_provided"}
                continue
            hints_equal = 0
            hints_different = 0
            ordinals_equal = 0
            missing = 0
            details = []
            for item in dll_info["imports"]:
                if item["by_ordinal"]:
                    ord_num = item["ordinal"]
                    if ord_num in lib_info["by_ordinal"]:
                        ordinals_equal += 1
                        details.append({"ordinal": ord_num, "status": "ordinal_equal",
                                        "sdk_symbol": lib_info["by_ordinal"][ord_num]})
                    else:
                        missing += 1
                        details.append({"ordinal": ord_num, "status": "ordinal_missing"})
                else:
                    sym = item["name"]
                    if sym not in lib_info["by_name"]:
                        missing += 1
                        details.append({"name": sym, "exe_hint": item["hint"], "sdk_hint": None, "status": "missing"})
                    else:
                        sdk_hint = lib_info["by_name"][sym]
                        if sdk_hint == item["hint"]:
                            hints_equal += 1
                            details.append({"name": sym, "exe_hint": item["hint"], "sdk_hint": sdk_hint, "status": "equal"})
                        else:
                            hints_different += 1
                            details.append({"name": sym, "exe_hint": item["hint"], "sdk_hint": sdk_hint, "status": "different"})
            status = "equal" if (hints_different == 0 and missing == 0) else "different"
            row["sdks"][label] = {
                "status": status,
                "libraries": lib_info["libraries"],
                "formats": lib_info["formats"],
                "named_compared": hints_equal + hints_different,
                "hints_equal": hints_equal,
                "hints_different": hints_different,
                "ordinals_equal": ordinals_equal,
                "missing_in_sdk": missing,
                "details": details,
            }
        matrix.append(row)
    return matrix


def summarize(parsed_imports, thunk_data, sdk_matrix=None, sets=None):
    """Return a counts-only public summary (no DLL names, symbol names or paths).

    `sets` are the scanned library sets behind `sdk_matrix`; only their counts are published.
    """
    slot_kinds = {}
    for slot in parsed_imports["iat_slots"]:
        slot_kinds[slot["kind"]] = slot_kinds.get(slot["kind"], 0) + 1

    thunk_by_class = {}
    thunk_by_slot = {}
    resolved_thunks = 0
    for thunk in thunk_data["thunks"]:
        thunk_by_class[thunk["code_class"]] = thunk_by_class.get(thunk["code_class"], 0) + 1
        if thunk["slot_kind"] == "import":
            resolved_thunks += 1
            thunk_by_slot[thunk["target_slot_va"]] = thunk_by_slot.get(thunk["target_slot_va"], 0) + 1

    call_by_class = {}
    resolved_calls = 0
    for call in thunk_data["indirect_calls"]:
        call_by_class[call["code_class"]] = call_by_class.get(call["code_class"], 0) + 1
        if call["slot_kind"] == "import":
            resolved_calls += 1

    result = {
        "schema": SCHEMA,
        "tool": "imports.py",
        "tool_version": TOOL_VERSION,
        "import_dlls": len(parsed_imports["dlls"]),
        "imports_by_name": sum(d["by_name"] for d in parsed_imports["dlls"]),
        "imports_by_ordinal": sum(d["by_ordinal"] for d in parsed_imports["dlls"]),
        "imports_total": sum(d["imports_total"] for d in parsed_imports["dlls"]),
        "iat": {
            "directory_bytes": parsed_imports["iat_directory"]["size"],
            "slot_size": parsed_imports["slot_size"],
            "slots_total": len(parsed_imports["iat_slots"]),
            "slots_by_kind": dict(sorted(slot_kinds.items())),
            "padding_rule": PADDING_RULE,
            "dlls_following_padding_rule": sum(1 for entry in parsed_imports.get("padding", []) if entry["follows_rule"]),
            "dlls_checked_for_padding": len(parsed_imports.get("padding", [])),
            "descriptors_in_memory_order": parsed_imports.get("descriptors_in_memory_order"),
        },
        "import_thunks": {
            "count": len(thunk_data["thunks"]),
            "resolved_to_import_slot": resolved_thunks,
            "distinct_import_slots": len(thunk_by_slot),
            "slots_with_multiple_thunks": sum(1 for n in thunk_by_slot.values() if n > 1),
            "bytes": 6 * len(thunk_data["thunks"]),
            "by_class": dict(sorted(thunk_by_class.items())),
        },
        "indirect_iat_calls": {
            "count": len(thunk_data["indirect_calls"]),
            "resolved_to_import_slot": resolved_calls,
            "by_class": dict(sorted(call_by_class.items())),
        },
    }
    if sdk_matrix is not None and sets:
        result["library_sets"] = {label: {"libraries_scanned": sdk["scanned_libs"], "import_libraries": sdk["import_libs"],
                                          "unreadable_libraries": sdk["unreadable_libs"],
                                          "libraries_without_imports": sdk["other_libs"]}
                                  for label, sdk in sorted(sets.items())}
        sdk_counts = {}
        for row in sdk_matrix:
            for label, info in row["sdks"].items():
                bucket = sdk_counts.setdefault(label, {"equal": 0, "different": 0, "not_provided": 0,
                                                       "hints_equal": 0, "hints_different": 0,
                                                       "ordinals_equal": 0, "missing_in_sdk": 0})
                bucket[info["status"]] += 1
                if info["status"] != "not_provided":
                    bucket["hints_equal"] += info["hints_equal"]
                    bucket["hints_different"] += info["hints_different"]
                    bucket["ordinals_equal"] += info["ordinals_equal"]
                    bucket["missing_in_sdk"] += info["missing_in_sdk"]
        result["sdk_comparison_counts"] = sdk_counts
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--exe", type=Path, required=True, help="PE executable to inspect (read only)")
    parser.add_argument("--expect-sha256", help="stop unless the image has this SHA-256")
    parser.add_argument("--functions", type=Path, help="optional functions.csv to classify thunk locations")
    parser.add_argument("--sdk", action="append", default=[], metavar="LABEL=PATH",
                        help="labelled folder of import libraries, searched recursively, or one .lib file to compare "
                             "the hints against (repeatable)")
    parser.add_argument("--renamed", action="append", default=[], metavar="IMPORTED=LIBRARY",
                        help="the image imports a DLL under another name: compare it with the libraries of LIBRARY")
    parser.add_argument("--out", type=Path, help="private full listing JSON")
    parser.add_argument("--summary", type=Path, help="public counts-only summary JSON")
    args = parser.parse_args()

    try:
        data = args.exe.read_bytes()
        sha256 = hashlib.sha256(data).hexdigest()
        if args.expect_sha256 and sha256 != args.expect_sha256:
            parser.error("The image has SHA-256 %s, not the expected %s." % (sha256, args.expect_sha256))
        with open(args.exe, "rb") as handle:
            layout_pe = peinfo.read_headers(handle)
        parsed = read_imports(data, layout_pe)
        functions = coverage.load_functions(args.functions) if args.functions else None
        thunks = find_import_thunks(data, layout_pe, parsed, functions)
        sdks = {}
        for spec in args.sdk:
            if "=" not in spec:
                parser.error("--sdk expects LABEL=DIR, got %r." % spec)
            label, folder = spec.split("=", 1)
            if not Path(folder).is_dir():
                parser.error("SDK directory does not exist: %s" % folder)
            sdks[label] = scan_sdk(Path(folder))
        renamed = {}
        for spec in args.renamed:
            if "=" not in spec:
                parser.error("--renamed expects IMPORTED=LIBRARY, got %r." % spec)
            imported, library = spec.split("=", 1)
            renamed[imported] = library
        matrix = compare_sdks(parsed["dlls"], sdks, renamed) if sdks else None
    except (peinfo.PEError, coff.CoffError, ImportsError, OSError) as exc:
        parser.error(str(exc))

    target = {"sha256": sha256, "size": len(data)}
    public = {"target": target, **summarize(parsed, thunks, matrix, sdks)}
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "schema": SCHEMA,
            "tool": "imports.py",
            "tool_version": TOOL_VERSION,
            "target": target,
            "summary": public,
            "imports": parsed,
            "thunks": thunks["thunks"],
            "indirect_calls": thunks["indirect_calls"],
        }
        if matrix is not None:
            payload["sdk_comparison"] = matrix
        args.out.write_text(json.dumps(payload, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(public, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(public, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
