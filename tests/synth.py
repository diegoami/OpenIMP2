"""Synthetic PE32 images for tests. Every byte is invented; no game material is used."""

import struct

FILE_ALIGN = 0x200


def _block(key, value=b"", children=(), kind=0):
    """Return one VERSIONINFO block: 6-byte header, UTF-16 key, value, children, 4-byte aligned."""
    value_length = len(value) // 2 if kind == 1 else len(value)
    body = struct.pack("<HHH", 0, value_length, kind) + key.encode("utf-16-le") + b"\0\0"
    body += b"\0" * (-len(body) % 4) + value
    body += b"\0" * (-len(body) % 4)
    for child in children:
        body += child + b"\0" * (-len(child) % 4)
    return struct.pack("<HHH", len(body), value_length, kind) + body[6:]


def version_blob(strings=None, file_version=(1, 2, 3, 4), product_version=(1, 2, 0, 0), language=0x409, code_page=0x4B0):
    """Return an invented VS_VERSION_INFO resource."""
    strings = {"CompanyName": "Synthetic", "FileVersion": "1.2.3.4"} if strings is None else strings
    table = _block("%04x%04x" % (language, code_page), children=[
        _block(name, value.encode("utf-16-le") + b"\0\0", kind=1) for name, value in strings.items()])
    fixed = struct.pack("<13I", 0xFEEF04BD, 0x10000,
                        file_version[0] << 16 | file_version[1], file_version[2] << 16 | file_version[3],
                        product_version[0] << 16 | product_version[1], product_version[2] << 16 | product_version[3],
                        0x3F, 0, 0x40004, 1, 0, 0, 0)
    # As in many shipped images, the container blocks carry the text type with an empty value.
    return _block("VS_VERSION_INFO", fixed, [
        _block("StringFileInfo", children=[table], kind=1),
        _block("VarFileInfo", children=[_block("Translation", struct.pack("<HH", language, code_page))], kind=1)])


def rich_header(pairs, key=0x1234ABCD, leading_pad=0, trailing_pad=0):
    """Return an invented Rich header: masked DanS, padding, (id, count) pairs, plain Rich and key."""
    words = [struct.unpack("<I", b"DanS")[0]] + [0] * leading_pad
    for product, build, count in pairs:
        words += [product << 16 | build, count]
    words += [0] * trailing_pad
    return b"".join(struct.pack("<I", word ^ key) for word in words) + b"Rich" + struct.pack("<I", key)


def relocation_table(rvas):
    """Return an invented base relocation table patching the given RVAs (HIGHLOW entries)."""
    blocks = b""
    for page in sorted({rva & ~0xFFF for rva in rvas}):
        entries = [struct.pack("<H", 0x3000 | (rva & 0xFFF)) for rva in sorted(rvas) if rva & ~0xFFF == page]
        if len(entries) % 2:
            entries.append(b"\0\0")  # ABSOLUTE entry padding to a 4-byte block size
        blocks += struct.pack("<II", page, 8 + 2 * len(entries)) + b"".join(entries)
    return blocks


def build_pe32(timestamp=0x20000000, linker=(6, 0), image_base=0x400000, machine=0x14C, entry_rva=0x1000,
               rich=None, version=True, import_dlls=0, export_functions=0, subsystem=2, trailing=b"",
               file_version=(1, 2, 3, 4), product_version=(1, 2, 0, 0), text=None, relocations=()):
    """Return a small invented PE32 image with .text, optional .rsrc, optional .idata and
    optional .reloc sections. `relocations` lists the RVAs of 32-bit address fields."""
    sections = [(".text", 0x1000, 0x200, 0x60000020)]
    if version:
        sections.append((".rsrc", 0x2000, 0x400, 0x40000040))
    if import_dlls or export_functions:
        sections.append((".idata", 0x3000, 0x200, 0xC0000040))
    if relocations:
        rva = 0x1000 + sum(0x200 if name != ".rsrc" else 0x400 for name, _, _, _ in sections[1:])
        sections.append((".reloc", rva, 0x200, 0x42000040))
    optional_size = 224
    # The headers end with the section table, rounded up to the file alignment.
    header_size = FILE_ALIGN * ((0x80 + 24 + optional_size + 40 * len(sections) + FILE_ALIGN - 1) // FILE_ALIGN)
    dos = bytearray(0x40)
    dos[:2] = b"MZ"
    struct.pack_into("<I", dos, 0x3C, 0x80)
    image = bytearray(dos)
    image += (rich or b"")[:0x40]
    image += b"\0" * (0x80 - len(image))
    image += b"PE\0\0"
    image += struct.pack("<HHIIIHH", machine, len(sections), timestamp, 0, 0, optional_size, 0x102)
    directories = {2: (0x2000, 0x400)} if version else {}
    if import_dlls:
        directories[1] = (0x3000, 20 * (import_dlls + 1))
    if relocations:
        directories[5] = (sections[-1][1], len(relocation_table(relocations)))
    if export_functions:
        directories[0] = (0x3100, 0x40)
    image += struct.pack("<HBB", 0x10B, linker[0], linker[1])
    image += struct.pack("<6I", 0x200, 0x200 * (len(sections) - 1), 0, entry_rva, 0x1000, 0x2000)
    image += struct.pack("<I", image_base)
    image += struct.pack("<2I", 0x1000, FILE_ALIGN)
    image += struct.pack("<4I", 4, 0, 4, 0)
    image += struct.pack("<3I", 0x1000 * (len(sections) + 1), header_size, 0)
    image += struct.pack("<HH", subsystem, 0)
    image += struct.pack("<6I", 0x100000, 0x1000, 0x100000, 0x1000, 0, 16)
    image += b"".join(struct.pack("<II", *directories.get(index, (0, 0))) for index in range(16))
    assert len(image) == 0x80 + 24 + optional_size
    offset = header_size
    for name, rva, raw_size, flags in sections:
        image += name.encode().ljust(8, b"\0") + struct.pack("<4I", raw_size, rva, raw_size, offset)
        image += b"\0" * 12 + struct.pack("<I", flags)
        offset += raw_size
    image += b"\0" * (header_size - len(image))
    image += (text or b"").ljust(sections[0][2], b"\0")
    if version:
        blob = version_blob(file_version=file_version, product_version=product_version)
        resource = struct.pack("<IIHHHH", 0, 0, 0, 0, 0, 1) + struct.pack("<II", 16, 0x80000018)
        resource += struct.pack("<IIHHHH", 0, 0, 0, 0, 0, 1) + struct.pack("<II", 1, 0x80000030)
        resource += struct.pack("<IIHHHH", 0, 0, 0, 0, 0, 1) + struct.pack("<II", 0x409, 0x48)
        resource += struct.pack("<IIII", 0x2000 + 0x60, len(blob), 0, 0) + b"\0" * (0x60 - len(resource) - 16)
        image += (resource + blob).ljust(0x400, b"\0")
    if import_dlls or export_functions:
        idata = b"".join(struct.pack("<5I", 1, 0, 0, 1, 1) for _ in range(import_dlls)) + b"\0" * 20
        idata = idata.ljust(0x100, b"\0")
        if export_functions:
            idata += struct.pack("<IIHHIIIIIII", 0, 0, 0, 0, 0, export_functions, export_functions, 0, 0, 0, 0)
        image += idata.ljust(0x200, b"\0")
    if relocations:
        image += relocation_table(relocations).ljust(0x200, b"\0")
    return bytes(image) + trailing


def build_coff(text, symbols, relocations):
    """Return an invented COFF object with one .text section.

    symbols: [(name, offset, is_function)]; relocations: [(offset, kind)] or
    [(offset, kind, symbol index)] — the symbol index counts the section symbol as 0.
    """
    section_table = 20
    raw = section_table + 40
    reloc = raw + len(text)
    symbol_table = reloc + 10 * len(relocations)
    header = struct.pack("<HHIIIHH", 0x14C, 1, 0, symbol_table, len(symbols) + 1, 0, 0x0104)
    section = b".text\0\0\0" + struct.pack("<IIIIIIHHI", 0, 0, len(text), raw, reloc, 0, len(relocations), 0, 0x60500020)
    table = struct.pack("<8sIhHBB", b".text", 0, 1, 0, 3, 0)  # section symbol (static, section 1)
    strings = b""  # names longer than 8 bytes live in the string table after the symbol table
    for name, offset, function in symbols:
        encoded = name.encode()
        if len(encoded) <= 8:
            field = encoded
        else:
            field = struct.pack("<II", 0, 4 + len(strings))
            strings += encoded + b"\0"
        table += struct.pack("<8sIhHBB", field, offset, 1, 0x20 if function else 0, 2, 0)
    table += struct.pack("<I", 4 + len(strings)) + strings
    relocs = b"".join(struct.pack("<IIH", item[0], item[2] if len(item) > 2 else 0, item[1])
                      for item in relocations)
    return header + section + text + relocs + table


def build_archive(members):
    """Return an invented static library. members: [(name, bytes)]; names longer than 15 characters
    go to the long-name table, as a librarian stores them."""
    def header(name, size):
        return (name.encode().ljust(16, b" ") + b"0".ljust(12, b" ") + b"0".ljust(6, b" ") + b"0".ljust(6, b" ")
                + b"644".ljust(8, b" ") + str(size).encode().ljust(10, b" ") + b"`\n")

    table, offsets = b"", {}
    for name, _ in members:
        if len(name) > 15 and name not in offsets:
            offsets[name] = len(table)
            table += name.encode() + b"\0"
    out = b"!<arch>\n" + header("/", 4) + struct.pack(">I", 0)  # one empty linker member
    if table:
        out += header("//", len(table)) + table + b"\n" * (len(table) % 2)
    for name, body in members:
        stored = "/%d" % offsets[name] if name in offsets else name + "/"
        out += header(stored, len(body)) + body + b"\n" * (len(body) % 2)
    return out
