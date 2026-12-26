"""Minimal read-only PE image reader. Standard library only.

Reads headers, sections, the Rich header and the version resource by seeking
into an open binary file. It never loads or executes the image.
"""

import struct

PE32, PE32PLUS = 0x10B, 0x20B
RT_VERSION = 16
MACHINES = {0x14C: "x86", 0x8664: "x64", 0x1C0: "arm", 0xAA64: "arm64"}
SUBSYSTEMS = {1: "native", 2: "windows-gui", 3: "windows-cui", 7: "posix-cui", 9: "windows-ce-gui",
              10: "efi-application", 11: "efi-boot-service", 12: "efi-runtime", 14: "xbox"}
SECTION_FLAGS = [(0x00000020, "code"), (0x00000040, "initialized-data"), (0x00000080, "uninitialized-data"),
                 (0x02000000, "discardable"), (0x04000000, "not-cached"), (0x10000000, "shared"),
                 (0x20000000, "executable"), (0x40000000, "readable"), (0x80000000, "writable")]
DANS, RICH = struct.unpack("<II", b"DanSRich")


class PEError(ValueError):
    """The file is not a readable PE image."""


def _u16(buf, offset):
    return struct.unpack_from("<H", buf, offset)[0]


def _u32(buf, offset):
    return struct.unpack_from("<I", buf, offset)[0]


def _read(f, offset, size):
    f.seek(offset)
    data = f.read(size)
    if len(data) != size:
        raise PEError("Truncated PE image.")
    return data


def read_headers(f):
    """Return the DOS location, COFF, optional-header fields and section table."""
    dos = _read(f, 0, 0x40)
    if dos[:2] != b"MZ":
        raise PEError("Missing MZ signature.")
    e_lfanew = _u32(dos, 0x3C)
    if _read(f, e_lfanew, 4) != b"PE\0\0":
        raise PEError("Missing PE signature.")
    machine, count, timestamp, _, _, optional_size, characteristics = struct.unpack(
        "<HHIIIHH", _read(f, e_lfanew + 4, 20))
    optional = _read(f, e_lfanew + 24, optional_size) if optional_size else b""
    magic = _u16(optional, 0) if len(optional) >= 2 else 0
    if magic not in (PE32, PE32PLUS):
        raise PEError("Unknown optional header magic.")
    if magic == PE32:
        base, directories, directory_count = struct.unpack_from("<7I", optional, 4)[6], 96, _u32(optional, 92)
    else:
        base, directories, directory_count = struct.unpack_from("<Q", optional, 24)[0], 112, _u32(optional, 108)
    fields = {
        "format": "PE32" if magic == PE32 else "PE32+",
        "machine": MACHINES.get(machine, "unknown-%x" % machine),
        "timestamp": timestamp,
        "linker_version": "%d.%d" % (optional[2], optional[3]),
        "size_of_code": _u32(optional, 4),
        "entry_rva": _u32(optional, 16),
        "image_base": base,
        "section_alignment": _u32(optional, 32),
        "file_alignment": _u32(optional, 36),
        "os_version": "%d.%d" % struct.unpack_from("<2H", optional, 40),
        "subsystem_version": "%d.%d" % struct.unpack_from("<2H", optional, 48),
        "size_of_image": _u32(optional, 56),
        "size_of_headers": _u32(optional, 60),
        "checksum": _u32(optional, 64),
        "subsystem": SUBSYSTEMS.get(_u16(optional, 68), "unknown-%d" % _u16(optional, 68)),
        "dll_characteristics": _u16(optional, 70),
        "characteristics": characteristics,
    }
    table = _read(f, e_lfanew + 24 + optional_size, 40 * count)
    sections = []
    for index in range(count):
        row = table[40 * index:40 * index + 40]
        flags = _u32(row, 36)
        sections.append({
            "name": row[:8].rstrip(b"\0").decode("latin-1"),
            "rva": _u32(row, 12),
            "virtual_size": _u32(row, 8),
            "raw_offset": _u32(row, 20),
            "raw_size": _u32(row, 16),
            "flags": [name for bit, name in SECTION_FLAGS if flags & bit],
        })
    entries = [struct.unpack_from("<II", optional, directories + 8 * i)
               for i in range(min(directory_count, 16))]
    return e_lfanew, fields, sections, entries


def relocated_addresses(f):
    """Return the sorted RVAs of the address fields the loader patches (base relocation table).

    These are the absolute addresses in the image: pointers in data and address operands in
    code. Everything else is position-independent. An image without a table returns [].
    """
    _, fields, sections, entries = read_headers(f)
    if len(entries) < 6 or not entries[5][0]:
        return []
    table = _read(f, rva_to_offset(sections, fields["size_of_headers"], entries[5][0]), entries[5][1])
    found, position = [], 0
    while position + 8 <= len(table):
        page, block_size = struct.unpack_from("<II", table, position)
        if block_size < 8 or position + block_size > len(table):
            break
        for offset in range(position + 8, position + block_size, 2):
            kind, delta = divmod(_u16(table, offset), 0x1000)
            if kind in (1, 2, 3, 10):  # HIGH, LOW, HIGHLOW, DIR64: the kinds that carry addresses
                found.append(page + delta)
        position += block_size
    return sorted(found)


def rva_to_offset(sections, size_of_headers, rva):
    for section in sections:
        span = max(section["virtual_size"], section["raw_size"])
        if section["rva"] <= rva < section["rva"] + span:
            delta = rva - section["rva"]
            if delta < section["raw_size"]:
                return section["raw_offset"] + delta
    return rva if rva < size_of_headers else None


def read_rich_header(f, e_lfanew):
    """Return decoded (product id, build, count) entries, or None without a Rich header."""
    f.seek(0)
    stub = f.read(e_lfanew)
    rich = stub.rfind(b"Rich")
    if rich < 0 or rich + 8 > len(stub):
        return None
    key = _u32(stub, rich + 4)
    for start in range(rich - 4, 0x3F, -4):
        if _u32(stub, start) ^ key != DANS:
            continue
        words = [_u32(stub, offset) ^ key for offset in range(start + 4, rich, 4)]
        while words and words[0] == 0:
            words.pop(0)
        while words and words[-1] == 0:
            words.pop()
        if len(words) % 2 == 0:
            entries = {}
            for identifier, count in zip(words[0::2], words[1::2]):
                entry = (identifier >> 16, identifier & 0xFFFF)
                entries[entry] = entries.get(entry, 0) + count
            return {"key": key, "offset": start, "entries": [
                {"product_id": product, "build": build, "count": count}
                for (product, build), count in entries.items()]}
    return {"key": key, "offset": None, "entries": None}


def _version_block(buf, pos, end):
    if pos + 6 > end:
        return None
    length, value_length, kind = struct.unpack_from("<HHH", buf, pos)
    cursor, chars = pos + 6, []
    while cursor + 2 <= end:
        char = _u16(buf, cursor)
        cursor += 2
        if char == 0:
            break
        chars.append(chr(char))
    cursor = (cursor + 3) & ~3
    if kind == 1 and value_length:
        # Text values are UTF-16. Some producers write wValueLength in bytes, others in words, so
        # read at most that many words and stop at the first NUL.
        value_chars = []
        for _ in range(value_length):
            if cursor + 2 > end:
                break
            char = _u16(buf, cursor)
            cursor += 2
            if char == 0:
                break
            value_chars.append(chr(char))
        value = "".join(value_chars)
    elif value_length:
        size = min(value_length, max(end - cursor, 0))
        value = buf[cursor:cursor + size]
        cursor += size
    else:
        value = b""
    cursor = (cursor + 3) & ~3
    children = []
    limit = min(end, pos + length) if length else end
    while cursor + 6 <= limit:
        child = _version_block(buf, cursor, limit)
        if not child or child["length"] <= 0:
            break
        children.append(child)
        cursor = (cursor + child["length"] + 3) & ~3
    return {"length": length, "kind": kind, "key": "".join(chars), "value": value, "children": children}


def read_version_info(f, sections, size_of_headers, entries):
    """Return fixed and string version information from the RT_VERSION resource, or None."""
    if len(entries) < 3 or not entries[2][0]:
        return None
    base = rva_to_offset(sections, size_of_headers, entries[2][0])
    if base is None:
        return None

    def directory(offset):
        head = _read(f, base + offset, 16)
        count = struct.unpack_from("<2H", head, 12)
        rows = _read(f, base + offset + 16, 8 * sum(count))
        return struct.unpack_from("<%dI" % (2 * sum(count)), rows)

    def descend(items, wanted):
        for name, child in zip(items[0::2], items[1::2]):
            if name == wanted:
                return child
        return None

    try:
        child = descend(directory(0), RT_VERSION)
        if child is None:
            return None
        for _ in range(2):
            if not child & 0x80000000:
                break
            items = directory(child & 0x7FFFFFFF)
            child = items[1] if items else None
        if child is None or child & 0x80000000:
            return None
        data_rva, size = struct.unpack("<II", _read(f, base + child, 8))
        offset = rva_to_offset(sections, size_of_headers, data_rva)
        if offset is None:
            return None
        root = _version_block(_read(f, offset, size), 0, size)
        if not root or root["key"] != "VS_VERSION_INFO":
            return None
    except (PEError, struct.error):
        return None
    result = {"strings": {}, "translations": []}
    fixed = root["value"]
    if len(fixed) >= 24 and _u32(fixed, 0) == 0xFEEF04BD:
        file_ms, file_ls, product_ms, product_ls = struct.unpack_from("<4I", fixed, 8)
        result["file_version"] = "%d.%d.%d.%d" % (file_ms >> 16, file_ms & 0xFFFF, file_ls >> 16, file_ls & 0xFFFF)
        result["product_version"] = "%d.%d.%d.%d" % (product_ms >> 16, product_ms & 0xFFFF,
                                                     product_ls >> 16, product_ls & 0xFFFF)

    def walk(node):
        for item in node["children"]:
            key = item["key"]
            if isinstance(item["value"], str):
                result["strings"][key] = item["value"]
            elif key == "Translation" and item["value"] and len(item["value"]) % 4 == 0:
                result["translations"] = [list(pair) for pair in struct.iter_unpack("<HH", item["value"])]
            walk(item)

    walk(root)
    return result


def summarize(f):
    """Return a dict describing the PE image in the open binary file.

    Names of imports, exports and resources are deliberately not read: only counts
    and numeric resource type ids are recorded.
    """
    e_lfanew, fields, sections, entries = read_headers(f)
    fields["entry_va"] = fields["image_base"] + fields["entry_rva"]
    fields["sections"] = [{k: section[k] for k in ("name", "rva", "virtual_size", "raw_offset", "raw_size", "flags")}
                          for section in sections]
    fields["rich_header"] = read_rich_header(f, e_lfanew)
    fields["version_info"] = read_version_info(f, sections, fields["size_of_headers"], entries)
    counts, resource_types = {}, {}
    imp = entries[1] if len(entries) > 1 else (0, 0)
    counts["import_dlls"] = 0
    if imp[0]:
        start = rva_to_offset(sections, fields["size_of_headers"], imp[0])
        if start is not None:
            for offset in range(start, start + imp[1], 20):
                if _read(f, offset, 20) == b"\0" * 20:
                    break
                counts["import_dlls"] += 1
    exp = entries[0] if entries else (0, 0)
    counts["export_functions"] = 0
    if exp[0]:
        start = rva_to_offset(sections, fields["size_of_headers"], exp[0])
        if start is not None:
            counts["export_functions"] = _u32(_read(f, start + 20, 4), 0)
    res = entries[2] if len(entries) > 2 else (0, 0)
    if res[0]:
        base = rva_to_offset(sections, fields["size_of_headers"], res[0])
        if base is not None:
            head = _read(f, base, 16)
            named, ids = struct.unpack_from("<2H", head, 12)
            rows = _read(f, base + 16, 8 * (named + ids))
            for name, child in struct.iter_unpack("<II", rows):
                key = "named" if name & 0x80000000 else str(name)
                sub = _read(f, base + (child & 0x7FFFFFFF), 16)
                sub_named, sub_ids = struct.unpack_from("<2H", sub, 12)
                resource_types[key] = sub_named + sub_ids
    counts["resource_types"] = resource_types
    fields["counts"] = counts
    return fields
