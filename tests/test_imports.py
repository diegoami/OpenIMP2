"""Synthetic unit tests for tools/imports.py on invented images and libraries: no game material."""

import io
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

from tools import coff, peinfo

try:
    from tools import imports
except ImportError:
    import imports


def _archive(members):
    """Build a minimal COFF archive (!<arch>\\n) from [(name, bytes)]."""
    out = bytearray(b"!<arch>\n")
    for name, body in members:
        label = (name + "/").encode("latin-1").ljust(16, b" ")[:16]
        header = label + b"0           0     0     100644  " + ("%d" % len(body)).encode("latin-1").ljust(10, b" ") + b"`\n"
        assert len(header) == 60
        out += header + body
        if len(body) % 2:
            out += b"\n"
    return bytes(out)


def _short_import_member(symbol, dll, ord_or_hint, name_type=imports.IMPORT_NAME_UNDECORATE):
    body = symbol.encode("latin-1") + b"\0" + dll.encode("latin-1") + b"\0"
    flags = (name_type & 0x7) << 2
    hdr = struct.pack("<HHHHIIHH", 0, 0xFFFF, 0, 0x14C, 0, len(body), ord_or_hint, flags)
    return hdr + body


def _coff_obj(sections, symbols=()):
    """Build a minimal x86 COFF object with raw sections and optional symbols."""
    sec_count = len(sections)
    raw_cursor = 20 + 40 * sec_count
    sec_headers = bytearray()
    raw_data = bytearray()
    for name, payload in sections:
        sec_headers += struct.pack(
            "<8sIIIIIIHHI",
            name.encode("latin-1").ljust(8, b"\0")[:8],
            0, 0, len(payload), raw_cursor if payload else 0,
            0, 0, 0, 0, 0x40000040,
        )
        raw_data += payload
        raw_cursor += len(payload)
    sym_table_off = raw_cursor if symbols else 0
    sym_bytes = bytearray()
    str_table = bytearray(4)
    for sym_name, value, sec_idx in symbols:
        enc = sym_name.encode("latin-1")
        if len(enc) <= 8:
            name_field = enc.ljust(8, b"\0")
        else:
            off = len(str_table)
            str_table += enc + b"\0"
            name_field = struct.pack("<II", 0, off)
        sym_bytes += name_field + struct.pack("<IhHBB", value, sec_idx, 0, 2, 0)
    struct.pack_into("<I", str_table, 0, len(str_table))
    hdr = struct.pack("<HHIIIHH", 0x14C, sec_count, 0, sym_table_off, len(symbols), 0, 0)
    return hdr + bytes(sec_headers) + bytes(raw_data) + (bytes(sym_bytes) + bytes(str_table) if symbols else b"")


def _classic_import_lib(dll, named_hints, ordinals=()):
    """Build a classic VC5-style COFF import library with .idata$2/.idata$4/.idata$6."""
    members = [
        (dll, _coff_obj([(".idata$2", b"\0" * 20), (".idata$6", dll.encode("latin-1") + b"\0\0")])),
    ]
    for name, hint in named_hints.items():
        idata6 = struct.pack("<H", hint) + name.encode("latin-1") + b"\0"
        if len(idata6) % 2:
            idata6 += b"\0"
        members.append((dll, _coff_obj([(".idata$4", b"\0\0\0\0"), (".idata$5", b"\0\0\0\0"), (".idata$6", idata6)])))
    for ordinal, sym in ordinals:
        val = struct.pack("<I", 0x80000000 | ordinal)
        members.append((dll, _coff_obj([(".idata$4", val), (".idata$5", val)], symbols=[(sym, 0, 2)])))
    return _archive(members)


def _synthetic_pe(pad_alpha=2, pad_beta=1):
    """Build a synthetic PE32 image with 2 DLLs, 3 active imports, IAT padding, 3 FF 25 thunks, 1 FF 15 call.

    pad_alpha and pad_beta are the zero slots after each DLL's terminator.
    """
    image_base = 0x00400000
    text_rva, text_raw = 0x1000, 0x200
    idata_rva, idata_raw = 0x2000, 0x400

    # Layout inside .idata (RVA 0x2000):
    #   0x000..0x03B : 3 descriptors (2 DLLs + null terminator = 60 bytes)
    #   0x040..       : IAT directory: AlphaA, AlphaOrd#7, term, pad_alpha zeros, BetaB, term, pad_beta zeros
    #   then          : INT (OriginalFirstThunk) mirrors
    #   then          : DLL names and Hint/Name entries
    iat_rva = idata_rva + 0x40
    iat_size = (3 + pad_alpha + 2 + pad_beta) * 4
    alpha_iat = iat_rva + 0
    beta_iat = iat_rva + (3 + pad_alpha) * 4
    alpha_int = iat_rva + iat_size                 # the lookup tables follow the IAT directory
    beta_int = alpha_int + 3 * 4

    idata = bytearray(0x200)
    cursor = (beta_int + 2 * 4 - idata_rva + 1) & ~1

    def put_bytes(blob):
        nonlocal cursor
        rva = idata_rva + cursor
        idata[cursor:cursor + len(blob)] = blob
        cursor += len(blob)
        if cursor % 2:
            cursor += 1
        return rva

    alpha_dll_rva = put_bytes(b"ALPHA.dll\0")
    beta_dll_rva = put_bytes(b"BETA.dll\0")
    hn_alpha_a = put_bytes(struct.pack("<H", 12) + b"AlphaFunc\0")
    hn_beta_b = put_bytes(struct.pack("<H", 3) + b"BetaCall\0")

    # Descriptors
    struct.pack_into("<5I", idata, 0x00, alpha_int, 0, 0, alpha_dll_rva, alpha_iat)
    struct.pack_into("<5I", idata, 0x14, beta_int, 0, 0, beta_dll_rva, beta_iat)
    # INT & IAT values
    struct.pack_into("<3I", idata, 0x40, hn_alpha_a, 0x80000007, 0)
    struct.pack_into("<2I", idata, beta_iat - idata_rva, hn_beta_b, 0)
    struct.pack_into("<3I", idata, alpha_int - idata_rva, hn_alpha_a, 0x80000007, 0)
    struct.pack_into("<2I", idata, beta_int - idata_rva, hn_beta_b, 0)

    # .text: function at 0x401000 (size 16) containing 1 FF 25 thunk + 1 FF 15 call;
    #        2 standalone FF 25 thunks at 0x401020 and 0x401026 (including duplicate to AlphaFunc).
    text = bytearray(b"\xCC" * 0x200)
    slot0_va = image_base + alpha_iat
    slot1_va = image_base + alpha_iat + 4
    slot5_va = image_base + beta_iat
    # Inside function [0x401000, 0x401010): FF 15 [slot0] (6B), FF 25 [slot1] (6B), NOPs (4B)
    text[0:6] = b"\xff\x15" + struct.pack("<I", slot0_va)
    text[6:12] = b"\xff\x25" + struct.pack("<I", slot1_va)
    text[12:16] = b"\x90" * 4
    # Outside function: two FF 25 thunks (slot0 twice? slot0 and slot5, plus second slot0 at +0x30)
    text[0x20:0x26] = b"\xff\x25" + struct.pack("<I", slot0_va)
    text[0x26:0x2C] = b"\xff\x25" + struct.pack("<I", slot5_va)
    text[0x30:0x36] = b"\xff\x25" + struct.pack("<I", slot0_va)

    # Assemble minimal PE32
    pe = bytearray(0x600)
    pe[0:2] = b"MZ"
    e_lfanew = 0x80
    struct.pack_into("<I", pe, 0x3C, e_lfanew)
    pe[e_lfanew:e_lfanew + 4] = b"PE\0\0"
    optional_size = 224
    struct.pack_into("<HHIIIHH", pe, e_lfanew + 4, 0x14C, 2, 0, 0, 0, optional_size, 0x0102)
    opt = e_lfanew + 24
    struct.pack_into("<H", pe, opt, 0x10B)
    struct.pack_into("<I", pe, opt + 28, image_base)
    struct.pack_into("<II", pe, opt + 32, 0x1000, 0x200)
    struct.pack_into("<II", pe, opt + 56, 0x3000, 0x200)
    struct.pack_into("<I", pe, opt + 92, 16)
    # Data directory 1 (import) and 12 (IAT)
    struct.pack_into("<II", pe, opt + 96 + 8 * 1, idata_rva, 60)
    struct.pack_into("<II", pe, opt + 96 + 8 * 12, iat_rva, iat_size)
    # Sections: .text and .idata
    sec_off = opt + optional_size
    struct.pack_into("<8sIIIIIIHHI", pe, sec_off, b".text\0\0\0", 0x40, text_rva, 0x200, text_raw, 0, 0, 0, 0, 0x60000020)
    struct.pack_into("<8sIIIIIIHHI", pe, sec_off + 40, b".idata\0\0", 0x100, idata_rva, 0x200, idata_raw, 0, 0, 0, 0, 0xC0000040)
    pe[text_raw:text_raw + 0x200] = text
    pe[idata_raw:idata_raw + 0x200] = idata
    return bytes(pe)


class ImportsTests(unittest.TestCase):
    def test_iat_slots_and_thunks_accounting(self):
        pe = _synthetic_pe()
        layout_pe = peinfo.read_headers(io.BytesIO(pe))
        parsed = imports.read_imports(pe, layout_pe)
        self.assertEqual(len(parsed["dlls"]), 2)
        self.assertEqual(len(parsed["iat_slots"]), 8)
        kinds = [slot["kind"] for slot in parsed["iat_slots"]]
        self.assertEqual(kinds, ["import", "import", "terminator", "padding", "padding", "import", "terminator", "padding"])

        functions = [(0x00401000, 16, "ok")]
        thunks = imports.find_import_thunks(pe, layout_pe, parsed, functions)
        self.assertEqual(len(thunks["thunks"]), 4)
        self.assertEqual(len(thunks["indirect_calls"]), 1)
        by_class = {}
        for row in thunks["thunks"]:
            by_class[row["code_class"]] = by_class.get(row["code_class"], 0) + 1
        self.assertEqual(by_class, {"code.function": 1, "code.undiscovered": 3})
        fn_thunk = next(r for r in thunks["thunks"] if r["code_class"] == "code.function")
        self.assertEqual((fn_thunk["dll"], fn_thunk["by_ordinal"], fn_thunk["ordinal"]), ("ALPHA.dll", True, 7))

        summary = imports.summarize(parsed, thunks)
        self.assertEqual(summary["iat"]["slots_total"], 8)
        self.assertEqual(summary["iat"]["slots_by_kind"], {"import": 3, "padding": 3, "terminator": 2})
        self.assertEqual([(entry["dll"], entry["slots"], entry["expected"], entry["follows_rule"]) for entry in parsed["padding"]],
                         [("ALPHA.dll", 2, 10, False), ("BETA.dll", 1, 10, False)])
        self.assertEqual((summary["iat"]["dlls_following_padding_rule"], summary["iat"]["dlls_checked_for_padding"]), (0, 2))
        self.assertTrue(summary["iat"]["descriptors_in_memory_order"])
        self.assertEqual(summary["import_thunks"]["count"], 4)
        self.assertEqual(summary["import_thunks"]["distinct_import_slots"], 3)
        self.assertEqual(summary["import_thunks"]["slots_with_multiple_thunks"], 1)
        # Public summary must not leak DLL or function names
        text = json.dumps(summary)
        for secret in ("ALPHA", "BETA", "AlphaFunc", "BetaCall"):
            self.assertNotIn(secret, text)

    def test_short_and_classic_import_libraries_and_sdk_comparison(self):
        pe = _synthetic_pe()
        layout_pe = peinfo.read_headers(io.BytesIO(pe))
        parsed = imports.read_imports(pe, layout_pe)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sdk_match = root / "sdk_match"
            sdk_diff = root / "sdk_diff"
            sdk_match.mkdir()
            sdk_diff.mkdir()

            # Classic COFF import library for ALPHA.dll (exact match: hint 12 + ordinal 7)
            (sdk_match / "alpha.lib").write_bytes(_classic_import_lib("ALPHA.dll", {"AlphaFunc": 12}, [(7, "__imp__OrdSeven@0")]))
            # Short import library for BETA.dll (exact match: hint 3, undecorated from _BetaCall@4)
            (sdk_match / "beta.lib").write_bytes(_archive([
                ("BETA.dll", _short_import_member("_BetaCall@4", "BETA.dll", 3, imports.IMPORT_NAME_UNDECORATE)),
            ]))
            # Differing SDK: ALPHA hint is 99 instead of 12; BETA not provided
            (sdk_diff / "alpha.lib").write_bytes(_classic_import_lib("ALPHA.dll", {"AlphaFunc": 99}, [(7, "__imp__OrdSeven@0")]))

            sdks = {"match": imports.scan_sdk(sdk_match), "diff": imports.scan_sdk(sdk_diff)}
            matrix = imports.compare_sdks(parsed["dlls"], sdks)
            by_dll = {row["dll"]: row["sdks"] for row in matrix}
            self.assertEqual(by_dll["ALPHA.dll"]["match"]["status"], "equal")
            self.assertEqual(by_dll["ALPHA.dll"]["match"]["hints_equal"], 1)
            self.assertEqual(by_dll["ALPHA.dll"]["match"]["ordinals_equal"], 1)
            self.assertEqual(by_dll["BETA.dll"]["match"]["status"], "equal")
            self.assertEqual(by_dll["ALPHA.dll"]["diff"]["status"], "different")
            self.assertEqual(by_dll["ALPHA.dll"]["diff"]["hints_different"], 1)
            self.assertEqual(by_dll["BETA.dll"]["diff"]["status"], "not_provided")

    def test_padding_rule_renamed_import_and_one_library_file(self):
        laid_out = _synthetic_pe(pad_alpha=10, pad_beta=10)
        parsed = imports.read_imports(laid_out, peinfo.read_headers(io.BytesIO(laid_out)))
        self.assertEqual([entry["follows_rule"] for entry in parsed["padding"]], [True, True])
        self.assertEqual((sum(d["padding_slots_after"] for d in parsed["dlls"]), len(parsed["iat_slots"])), (20, 25))
        # three entries in one DLL: 10 + floor(3 / 5) = 10, so a run of three also needs ten
        pe = _synthetic_pe()
        parsed = imports.read_imports(pe, peinfo.read_headers(io.BytesIO(pe)))
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp) / "gamma.lib"
            lib.write_bytes(_classic_import_lib("GAMMA.dll", {"AlphaFunc": 12}, [(7, "__imp__OrdSeven@0")]))
            self.assertEqual(imports.scan_sdk(lib)["import_libs"], 1)              # one library file instead of a folder
            # next to it: a library that is not an archive, and one with a malformed member header
            (Path(tmp) / "plain.lib").write_bytes(b"not a library")
            broken = (b"!<arch>\n" + b"member/".ljust(16) + b"0".ljust(12) + b"0".ljust(6) + b"0".ljust(6)
                      + b"100644".ljust(8) + b"forty-two".ljust(10) + b"`\n")
            self.assertEqual(len(broken), 8 + 60)
            (Path(tmp) / "broken.lib").write_bytes(broken)
            folder = imports.scan_sdk(tmp)
            self.assertEqual({key: folder[key] for key in ("scanned_libs", "import_libs", "unreadable_libs", "other_libs")},
                             {"scanned_libs": 3, "import_libs": 1, "unreadable_libs": 1, "other_libs": 1})
            with self.assertRaises(coff.CoffError):
                coff.read_library(broken)
            sdk = {"g": imports.scan_sdk(lib)}
            plain = {row["dll"]: row["sdks"]["g"]["status"] for row in imports.compare_sdks(parsed["dlls"], sdk)}
            self.assertEqual(plain, {"ALPHA.dll": "not_provided", "BETA.dll": "not_provided"})
            renamed = {row["dll"]: row for row in imports.compare_sdks(parsed["dlls"], sdk, {"alpha.dll": "GAMMA.dll"})}
            self.assertEqual((renamed["ALPHA.dll"]["sdks"]["g"]["status"], renamed["ALPHA.dll"]["compared_as"]), ("equal", "GAMMA.dll"))
            self.assertNotIn("compared_as", renamed["BETA.dll"])
            text = json.dumps(imports.summarize(parsed, {"thunks": [], "indirect_calls": []},
                                                imports.compare_sdks(parsed["dlls"], sdk, {"alpha.dll": "GAMMA.dll"})))
            self.assertNotIn("GAMMA", text)
            exe = Path(tmp) / "sample.exe"
            exe.write_bytes(pe)
            script = Path(imports.__file__).resolve()
            bad = subprocess.run([sys.executable, str(script), "--exe", str(exe), "--renamed", "no-separator"],
                                 capture_output=True, text=True, check=False)
            self.assertEqual(bad.returncode, 2)

    def test_cli_outputs_and_digest_guard(self):
        pe = _synthetic_pe()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            exe = root / "sample.exe"
            exe.write_bytes(pe)
            out_priv = root / "imports.json"
            out_pub = root / "summary.json"
            script = Path(imports.__file__).resolve()
            env = None
            res = subprocess.run(
                [sys.executable, str(script), "--exe", str(exe), "--out", str(out_priv), "--summary", str(out_pub)],
                capture_output=True, text=True, check=False, env=env,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            pub = json.loads(out_pub.read_text(encoding="utf-8"))
            priv = json.loads(out_priv.read_text(encoding="utf-8"))
            self.assertEqual(pub["iat"]["slots_total"], 8)
            self.assertEqual(len(priv["thunks"]), 4)
            bad = subprocess.run(
                [sys.executable, str(script), "--exe", str(exe), "--expect-sha256", "0" * 64],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(bad.returncode, 2)


if __name__ == "__main__":
    unittest.main()
