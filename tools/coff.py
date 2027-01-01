"""Minimal COFF object reader: symbols and relocations, for relocation-aware comparison.

The object files a compiler writes list every position the linker will fill in: call
targets, addresses of data and functions. Comparing a compiled function with the target
while masking exactly those positions shows whether everything else already matches.
Masks derived here are a diagnostic; only raw equality is an exact match.

A static library (an archive) is read member by member; every member that is an object
can then be parsed like an object file. Standard library only. Reads bytes, never
executes anything.
"""

import struct

RELOCATION_SIZES = {0x0006: 4, 0x0007: 4, 0x000B: 4, 0x000D: 4, 0x0014: 4, 0x0015: 4, 0x0016: 4,
                    0x0017: 4, 0x0018: 4, 0x0019: 4, 0x0009: 2, 0x000A: 2, 0x0024: 2}


class CoffError(ValueError):
    """The file is not a readable COFF object."""


ARCHIVE_MAGIC = b"!<arch>\n"
IMPORT_OBJECT = b"\x00\x00\xff\xff"  # signature of an import-library member, which is not a COFF object


def read_library(data, keep_import_objects=False):
    """Return [(name, bytes)] of the members of a static library that could be objects.

    Linker members and the long-name table are consumed. Import objects, the short records
    of an import library, are skipped unless keep_import_objects is set.
    """
    if data[:8] != ARCHIVE_MAGIC:
        raise CoffError("Not a static library: missing the archive signature.")
    members, long_names, position = [], b"", 8
    while position + 60 <= len(data):
        header = data[position:position + 60]
        if header[58:60] != b"`\n":
            raise CoffError("Not a static library: bad member header at %d." % position)
        name = header[:16].rstrip(b" ").decode("latin-1")
        try:
            size = int(header[48:58])
        except ValueError:
            raise CoffError("Not a static library: member size at %d is not decimal." % position) from None
        if position + 60 + size > len(data):
            raise CoffError("Not a static library: member at %d runs past the end." % position)
        body = data[position + 60:position + 60 + size]
        if name == "//":
            long_names = body
        elif name != "/":
            if name.startswith("/"):
                start = int(name[1:])
                end = min([index for index in (long_names.find(b"\0", start), long_names.find(b"\n", start)) if index >= 0] or [len(long_names)])
                name = long_names[start:end].rstrip(b"/").decode("latin-1")
            else:
                name = name.rstrip("/")
            if keep_import_objects or body[:4] != IMPORT_OBJECT:
                members.append((name, body))
        position += 60 + size + size % 2
    return members


class ObjectFile:
    def __init__(self, path):
        with open(path, "rb") as handle:
            self._load(handle.read())

    @classmethod
    def from_bytes(cls, data):
        """Return the ObjectFile described by bytes, for example one member of a library."""
        value = cls.__new__(cls)
        value._load(data)
        return value

    def _load(self, data):
        if len(data) < 20:
            raise CoffError("Not a COFF object: too short.")
        (self.machine, count, self.timestamp, symbol_table, symbol_count, optional_size,
         self.characteristics) = struct.unpack_from("<HHIIIHH", data, 0)
        if self.machine not in (0x014C, 0x8664) or not count:
            raise CoffError("Not a COFF object for x86 or x64, or without sections.")
        self.sections = []
        offset = 20 + optional_size
        for index in range(count):
            name, virtual_size, virtual_address, raw_size, raw_pointer, reloc_pointer, _, reloc_count, _, flags = \
                struct.unpack_from("<8sIIIIIIHHI", data, offset + 40 * index)
            self.sections.append({
                "name": name.rstrip(b"\0").decode("latin-1"), "size": raw_size, "raw": raw_pointer,
                "relocations": reloc_pointer, "relocation_count": reloc_count, "flags": flags,
                "relocation_list": [struct.unpack_from("<IIH", data, reloc_pointer + 10 * item) for item in range(reloc_count)]})
        self.data = data
        self.symbols = self._symbols(symbol_table, symbol_count)

    def _symbols(self, table, count):
        string_table = table + 18 * count
        strings = self.data[string_table:]
        result = []
        index = 0
        while index < count:
            record = self.data[table + 18 * index: table + 18 * index + 18]
            if record[:4] == b"\0\0\0\0":
                start = struct.unpack_from("<I", record, 4)[0]
                name = strings[start:strings.find(b"\0", start)].decode("latin-1")
            else:
                name = record[:8].rstrip(b"\0").decode("latin-1")
            value, section, kind, storage, auxiliary = struct.unpack("<IhHBB", record[8:])
            result.append({"name": name, "value": value, "section": section, "type": kind, "storage": storage})
            index += 1 + auxiliary  # skip the auxiliary records that follow some symbols
        return result

    def function(self, name, length=None, pad_to=None):
        """Return (bytes, masks, extent) of a function symbol, or raise CoffError.

        masks are (offset, size) pairs relative to the function start. extent is the
        symbol's true content end (the next function symbol or the section end).
        When pad_to is given, the read covers max(extent, pad_to) bytes so the caller
        can compare the full target window positionally (the reconstruction's objects
        reproduce the target's layout) while still knowing the true extent.
        """
        matches = [symbol for symbol in self.symbols if symbol["name"] in (name, "_" + name) and symbol["section"] > 0
                   and symbol["type"] == 0x20]
        if not matches:
            raise CoffError("Function symbol not found.")
        symbol = matches[0]
        section = self.sections[symbol["section"] - 1]
        start = symbol["value"]
        if length is None:
            # The extent ends at the next FUNCTION symbol: taking any following symbol
            # clips at VC5's internal $L/$T labels, which share the section with far
            # smaller values than the function's real end (review follow-up, 2027-01-01).
            following = [other["value"] for other in self.symbols
                         if other["section"] == symbol["section"] and other["type"] == 0x20
                         and other["value"] > start]
            length = (min(following) if following else section["size"]) - start
        read_end = max(length, pad_to or 0)
        masks = []
        for index in range(section["relocation_count"]):
            address, _, kind = struct.unpack_from("<IIH", self.data, section["relocations"] + 10 * index)
            if start <= address < start + read_end and kind in RELOCATION_SIZES:
                masks.append((address - start, min(RELOCATION_SIZES[kind], start + read_end - address)))
        return self.data[section["raw"] + start: section["raw"] + start + read_end], sorted(masks), length
