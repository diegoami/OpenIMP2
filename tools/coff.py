"""Minimal COFF object reader: symbols and relocations, for relocation-aware comparison.

The object files a compiler writes list every position the linker will fill in: call
targets, addresses of data and functions. Comparing a compiled function with the target
while masking exactly those positions shows whether everything else already matches.
Masks derived here are a diagnostic; only raw equality is an exact match.

Standard library only. Reads the file, never executes anything.
"""

import struct

RELOCATION_SIZES = {0x0006: 4, 0x0007: 4, 0x000B: 4, 0x000D: 4, 0x0014: 4, 0x0015: 4, 0x0016: 4,
                    0x0017: 4, 0x0018: 4, 0x0019: 4, 0x0009: 2, 0x000A: 2, 0x0024: 2}


class CoffError(ValueError):
    """The file is not a readable COFF object."""


class ObjectFile:
    def __init__(self, path):
        with open(path, "rb") as handle:
            data = handle.read()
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
                "relocations": reloc_pointer, "relocation_count": reloc_count, "flags": flags})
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

    def function(self, name, length=None):
        """Return (bytes, relocation masks) of a function symbol, or raise CoffError.

        masks are (offset, size) pairs relative to the function start.
        """
        matches = [symbol for symbol in self.symbols if symbol["name"] in (name, "_" + name) and symbol["section"] > 0
                   and symbol["type"] == 0x20]
        if not matches:
            raise CoffError("Function symbol not found.")
        symbol = matches[0]
        section = self.sections[symbol["section"] - 1]
        start = symbol["value"]
        if length is None:
            following = [other["value"] for other in self.symbols
                         if other["section"] == symbol["section"] and other["value"] > start]
            length = (min(following) if following else section["size"]) - start
        masks = []
        for index in range(section["relocation_count"]):
            address, _, kind = struct.unpack_from("<IIH", self.data, section["relocations"] + 10 * index)
            if start <= address < start + length and kind in RELOCATION_SIZES:
                masks.append((address - start, min(RELOCATION_SIZES[kind], start + length - address)))
        return self.data[section["raw"] + start: section["raw"] + start + length], sorted(masks)
