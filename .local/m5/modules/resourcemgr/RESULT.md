# ResourceMgr.obj module result (private)

Complete: all 41 unique code members (26 public map symbols + 15 `CMap` COMDAT
methods; the 17 COMDAT map rows include two `??_E`/`??_G` alias pairs sharing the
`??_G` entries) match the pinned image outside relocation sites in the compiler object:
41/41 `exact_outside_relocations`, 6,950/6,950 unmasked bytes equal (1,072 relocation
bytes), 8 raw-exact functions. All 8 file-backed data rows are accounted for and match
outside link-dependent pointer fields: 6 strings (119 bytes) are raw exact and both
`CMap` vtables (24 bytes each) match 4/4 unmasked bytes with 20 pointer bytes masked.
No initializers, static wrappers or other map functions belong to the unit. The two
clean builds agree apart from COFF/PE/map timestamps.

## File inventory

- `.local/m5/modules/resourcemgr/src/decls.h` — private declarations: `CStr255` (MFC
  `CString` subclass), `CDib` (0x3c bytes, `CObject` base; `+0x04` palette, `+0x08`
  bitmap, `+0x0c` bits, `+0x10` info, `+0x20` imageSize, `+0x24` bpp), `CDibPalette`
  (0xc bytes, `m_pLogPalette` at `+8`), `ResourceInfo` (`short id; CDib *dib; int count;`
  size 0xc), `CResourceMgr` (`m_palette` +0, `ResourceMapById m_mapById` +4,
  `ResourceMapByPtr m_mapByPtr` +0x20, `HMODULE m_artLib[4]` +0x3c, `HMODULE m_strLib`
  +0x4c), and the two real MFC map typedefs
  `CMap<short,short,ResourceInfo*,ResourceInfo*>` and
  `CMap<const void*,const void*,ResourceInfo*,ResourceInfo*>`
- `.local/m5/modules/resourcemgr/src/ResourceMgr.cpp` — candidate definitions in target
  code order, plus `#define RESM_FILE "D:\\Epsilon\\ResourceMgr.cpp"` for the two
  `Break` calls and the two file-static quiet flags `gPaletteQuiet`, `gPaletteQuiet2`
- `.local/m5/modules/resourcemgr/src/host.cpp` — external link definitions for the host
  link (`CDib`/`CDibPalette` methods, `gResMgr`, `gEmptyString`, `GetDataPath`, `Break`,
  `LoadArtResource`, `LoadRsrcFile`, `UnloadRsrcFile`, `main`); no candidate code
- `.local/m5/modules/resourcemgr/compile.sh`, `build.sh` — isolated `D:\resm\` staging
  (`/mnt/c/Temp/openimp2/src-d/resm/`), `D:\resm\tmp` temp, tags `resm-a` / `resm-b`,
  flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard
  `nafxcw.lib winmm.lib user32.lib gdi32.lib` link line
- `.local/m5/modules/resourcemgr/members.py`, `members.json` — 49 rows: 41 code
  functions + 8 data objects (no initializer rows)
- `.local/m5/modules/resourcemgr/build-a/`, `build-b/` — copied full build output
  directories

Evidence (`.local/evidence/modules/`):
- `resm-a.json`, `resm-a-public.json`, `resm-b.json`, `resm-b-public.json`
- `reports-resm-a/` (49 linked reports), `reports-resm-b/` (49 linked reports)
- `input_audit_resm_private.json`, `input_audit_resm_public.json`

## Placement and reconstructed source shapes

- Target image placement verified from `functions.csv` and map symbols: code spans
  `0x4ae070` (`?GetIndString@@YAHAAVCStr255@@HH@Z`) through `0x4b0a64`
  (`?GetAssocAt@?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@IBEPAUCAssoc@1@PBXAAI@Z`, 52 B);
  the 41 unique function entries are all present and no extra initializer or wrapper
  entry exists in that range. `units.py ResourceMgr.obj` reports the usual 43 map code
  rows (26 public + 17 COMDAT) with two alias pairs and 8 data rows; the heuristic
  `shift 0x4b20`/`support 31` line reflects an early-layout offset and is not used for
  placement because the pinned target starts at `0x4ae070`.
- Data: 2 `CMap` vtables at `0x6f6838` (`PBXPBX`) and `0x6f6850` (`FF`), each 24 B
  (five relocated method/descriptor pointer dwords plus trailing zero dword); six
  `.data` string rows at `0x747b48..0x747bcc`: message literal 50 B, `"MapTiles.rsrc"`
  14 B, `"%d.BMP"` 7 B, `"PALETTE"` 8 B, `"D:\\Epsilon\\ResourceMgr.cpp"` 27 B,
  `"#%lu"` 5 B.
- Library shapes: real MFC `<afxwin.h>` / `<afxtempl.h>` headers are used so the
  `CMap` COMDAT methods, `CMap` vtables and `CString`/`CStr255` helper code are emitted
  directly by the compiler; `CStr255` derives from `CString` and provides only the
  original inline comparison/copy operations. The object also emits the usual MFC
  header CObject COMDAT stubs (`AssertValid`, `Dump`, `Serialize`, `??_GCObject`,
  `??1CObject`, `??3CObject`, `??_7CObject`) that are not map symbols of this unit.
- Key source shapes that reproduce the target bytes: constructor uses
  `ZeroMemory(m_artLib, sizeof(m_artLib));` with mem-initializers
  `m_palette(0), m_mapById(10), m_mapByPtr(10), m_strLib(0)`; destructor drains
  `m_mapById` via `GetCount`/`GetStartPosition`/`GetNextAssoc` and `Release(id)`, frees
  non-null art libs, then `FreeLibrary(m_strLib)` unconditionally; `AddRef`/`Release`
  use uninitialized `ResourceInfo *info;` after `Lookup(key, info);` (matching target
  stack-slot behavior, no extra null check); `GetText`/`GetString` use inline
  `text.GetBuffer(...)`, `LoadStringA`, `ReleaseBuffer(-1)` and `gEmptyString` fallback;
  returning `GetString` overloads compute `(strListID - 2950) * 64 + index` and
  `((id >> 8) - 2950) * 64 + (id & 0xff)`; both `Format` overloads walk `fmt[i]` with
  bracket scanning, numeric argument extraction and `((char **)&fmt)[...]` /
  `((int *)&fmtID)[...]`; `GetDib` stages `void *res = LoadArtResource('PICT', id)`,
  attaches or deletes on failure, creates a reference and preloads; `GetPlaceholderDib`
  declares `WORD *p = (WORD *)dib->bits_;` before `int count = dib->imageSize_ / 2;`
  and fills the two flag branches (source declaration order fixes the target
  `ebx`/`edi` register assignment); `GetPalette(CPalette&, const char*)` allocates
  `LOGPALETTE *lp = (LOGPALETTE *)new char[sizeof(LOGPALETTE)];` and stores the
  `LockResource` pointer through `*(void **)&lp->palPalEntry[0]`; `GetPalette(CPalette&,
  int)` has an early `(id & 0xffff) == id` path and a local `CString name;` `#%lu` path.
- The two `GetPalette` `Break` calls use explicit line constants `0x2cd` and `0x2f0`;
  the file name is the target literal `D:\\Epsilon\\ResourceMgr.cpp` expanded from
  `RESM_FILE` (the compiler cannot produce another path's `__FILE__` under isolated
  staging). `GamePalette` builds `CString(GetDataPath()) + "MapTiles.rsrc"` and uses
  `LoadRsrcFile`/`UnloadRsrcFile`, `GetDib(10000)` and `Release((short)10000)`.
- Source note: `Format(int,...)` declares `int i = 0;` before `CStr255 fmt =
  GetString(fmtID);` and uses `for (; fmt[i]; i++)`; that declaration order reproduces
  the target `[ecx+esi]` SIB addressing exactly (placing `int i` in the `for` header
  produces the same bytes except the swapped codegen SIB). Both `Format` overloads,
  all map methods and all other functions are byte-identical outside relocation masks.

## Member table (49 rows: 41 code + 8 data)

| # | name | entry | size | kind | object result | linked address / result |
|---|------|-------|------|------|---------------|-------------------------|
| 1 | `?GetIndString@@YAHAAVCStr255@@HH@Z` | 0x004ae070 | 27 | code | exact outside reloc (19/19, 8 reloc B) | 0x004012b0 / linked raw differs (reloc-dependent) |
| 2 | `??0CResourceMgr@@QAE@XZ` | 0x004ae0a0 | 87 | code | exact outside reloc (79/79, 8 reloc B) | 0x004012e0 / linked raw differs (reloc-dependent) |
| 3 | `??1CResourceMgr@@QAE@XZ` | 0x004ae120 | 527 | code | exact outside reloc (459/459, 68 reloc B) | 0x004013a0 / linked raw differs (reloc-dependent) |
| 4 | `?AboutToClosePict@@YAXH@Z` | 0x004ae3c0 | 1 | code | exact outside reloc (1/1, 0 reloc B) | 0x004016b0 / raw exact |
| 5 | `?AboutToCloseDib@CResourceMgr@@QAEXH@Z` | 0x004ae3e0 | 3 | code | exact outside reloc (3/3, 0 reloc B) | 0x004016d0 / raw exact |
| 6 | `?TraceCache@CResourceMgr@@QAEXXZ` | 0x004ae400 | 1 | code | exact outside reloc (1/1, 0 reloc B) | 0x004016f0 / raw exact |
| 7 | `?LoadArtLibrary@CResourceMgr@@QAEHPBDH@Z` | 0x004ae420 | 174 | code | exact outside reloc (130/130, 44 reloc B) | 0x00401710 / linked raw differs (reloc-dependent) |
| 8 | `?LoadStrLibrary@CResourceMgr@@QAEHPBD@Z` | 0x004ae500 | 143 | code | exact outside reloc (103/103, 40 reloc B) | 0x004017f0 / linked raw differs (reloc-dependent) |
| 9 | `?GetText@CResourceMgr@@QBEHAAVCString@@H@Z` | 0x004ae5c0 | 91 | code | exact outside reloc (67/67, 24 reloc B) | 0x004018b0 / linked raw differs (reloc-dependent) |
| 10 | `?GetString@CResourceMgr@@QBEHAAVCStr255@@HH@Z` | 0x004ae640 | 173 | code | exact outside reloc (125/125, 48 reloc B) | 0x00401930 / linked raw differs (reloc-dependent) |
| 11 | `?GameClut@CResourceMgr@@QAEPAUtagLOGPALETTE@@XZ` | 0x004ae720 | 9 | code | exact outside reloc (5/5, 4 reloc B) | 0x00401a30 / linked raw differs (reloc-dependent) |
| 12 | `?GamePalette@CResourceMgr@@QAEPAVCDibPalette@@XZ` | 0x004ae740 | 544 | code | exact outside reloc (464/464, 80 reloc B) | 0x00401a50 / linked raw differs (reloc-dependent) |
| 13 | `?GetDib@CResourceMgr@@QAEPAVCDib@@F@Z` | 0x004ae9f0 | 624 | code | exact outside reloc (540/540, 84 reloc B) | 0x00401d00 / linked raw differs (reloc-dependent) |
| 14 | `?GetPlaceholderDib@CResourceMgr@@QAEPAVCDib@@FVCSize@@H@Z` | 0x004aed00 | 614 | code | exact outside reloc (566/566, 48 reloc B) | 0x00402030 / linked raw differs (reloc-dependent) |
| 15 | `?CreateRef@CResourceMgr@@QAEXFPAX@Z` | 0x004af010 | 434 | code | exact outside reloc (414/414, 20 reloc B) | 0x00402340 / linked raw differs (reloc-dependent) |
| 16 | `?AddRef@CResourceMgr@@QAEXF@Z` | 0x004af240 | 70 | code | exact outside reloc (70/70, 0 reloc B) | 0x00402570 / raw exact |
| 17 | `?AddRef@CResourceMgr@@QAEXPBX@Z` | 0x004af2b0 | 67 | code | exact outside reloc (67/67, 0 reloc B) | 0x004025e0 / raw exact |
| 18 | `?Release@CResourceMgr@@QAEXF@Z` | 0x004af320 | 388 | code | exact outside reloc (368/368, 20 reloc B) | 0x00402650 / linked raw differs (reloc-dependent) |
| 19 | `?Release@CResourceMgr@@QAEXPBX@Z` | 0x004af520 | 393 | code | exact outside reloc (373/373, 20 reloc B) | 0x00402850 / linked raw differs (reloc-dependent) |
| 20 | `?GetString@CResourceMgr@@QBE?AVCStr255@@H@Z` | 0x004af720 | 235 | code | exact outside reloc (175/175, 60 reloc B) | 0x00402a50 / linked raw differs (reloc-dependent) |
| 21 | `?GetString@CResourceMgr@@QBE?AVCStr255@@HH@Z` | 0x004af850 | 228 | code | exact outside reloc (168/168, 60 reloc B) | 0x00402b80 / linked raw differs (reloc-dependent) |
| 22 | `?Format@CResourceMgr@@QBA?AVCStr255@@PBDZZ` | 0x004af980 | 220 | code | exact outside reloc (180/180, 40 reloc B) | 0x00402cb0 / linked raw differs (reloc-dependent) |
| 23 | `?Format@CResourceMgr@@QBA?AVCStr255@@HZZ` | 0x004afaa0 | 326 | code | exact outside reloc (270/270, 56 reloc B) | 0x00402dd0 / linked raw differs (reloc-dependent) |
| 24 | `?GetPalette@CResourceMgr@@QBEHAAVCPalette@@PBD@Z` | 0x004afc50 | 205 | code | exact outside reloc (145/145, 60 reloc B) | 0x00402f80 / linked raw differs (reloc-dependent) |
| 25 | `?GetPalette@CResourceMgr@@QBEHAAVCPalette@@H@Z` | 0x004afd60 | 198 | code | exact outside reloc (142/142, 56 reloc B) | 0x00403090 / linked raw differs (reloc-dependent) |
| 26 | `?GetRGBColor@CResourceMgr@@QBEKK@Z` | 0x004afe70 | 69 | code | exact outside reloc (69/69, 0 reloc B) | 0x004031a0 / raw exact |
| 27 | `?RemoveKey@?$CMap@FFPAUResourceInfo@@PAU1@@@QAEHF@Z` | 0x004afee0 | 171 | code | exact outside reloc (163/163, 8 reloc B) | 0x00403210 / linked raw differs (reloc-dependent) |
| 28 | `??1?$CMap@FFPAUResourceInfo@@PAU1@@@UAE@XZ` | 0x004affc0 | 132 | code | exact outside reloc (100/100, 32 reloc B) | 0x004032f0 / linked raw differs (reloc-dependent) |
| 29 | `?Serialize@?$CMap@FFPAUResourceInfo@@PAU1@@@UAEXAAVCArchive@@@Z` | 0x004b0080 | 522 | code | exact outside reloc (474/474, 48 reloc B) | 0x004033b0 / linked raw differs (reloc-dependent) |
| 30 | `??1?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@UAE@XZ` | 0x004b0320 | 132 | code | exact outside reloc (100/100, 32 reloc B) | 0x00403650 / linked raw differs (reloc-dependent) |
| 31 | `?Serialize@?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@UAEXAAVCArchive@@@Z` | 0x004b03e0 | 517 | code | exact outside reloc (469/469, 48 reloc B) | 0x00403710 / linked raw differs (reloc-dependent) |
| 32 | `??_G?$CMap@FFPAUResourceInfo@@PAU1@@@UAEPAXI@Z` | 0x004b0680 | 30 | code | exact outside reloc (22/22, 8 reloc B) | 0x004039b0 / linked raw differs (reloc-dependent) |
| 33 | `??_G?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@UAEPAXI@Z` | 0x004b06b0 | 30 | code | exact outside reloc (22/22, 8 reloc B) | 0x004039e0 / linked raw differs (reloc-dependent) |
| 34 | `?RemoveAll@?$CMap@FFPAUResourceInfo@@PAU1@@@QAEXXZ` | 0x004b06e0 | 76 | code | exact outside reloc (68/68, 8 reloc B) | 0x00403a10 / linked raw differs (reloc-dependent) |
| 35 | `?InitHashTable@?$CMap@FFPAUResourceInfo@@PAU1@@@QAEXIH@Z` | 0x004b0750 | 90 | code | exact outside reloc (82/82, 8 reloc B) | 0x00403a80 / linked raw differs (reloc-dependent) |
| 36 | `?NewAssoc@?$CMap@FFPAUResourceInfo@@PAU1@@@IAEPAUCAssoc@1@XZ` | 0x004b07d0 | 87 | code | exact outside reloc (83/83, 4 reloc B) | 0x00403b00 / linked raw differs (reloc-dependent) |
| 37 | `?GetAssocAt@?$CMap@FFPAUResourceInfo@@PAU1@@@IBEPAUCAssoc@1@FAAI@Z` | 0x004b0850 | 55 | code | exact outside reloc (55/55, 0 reloc B) | 0x00403b80 / raw exact |
| 38 | `?InitHashTable@?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@QAEXIH@Z` | 0x004b08a0 | 90 | code | exact outside reloc (82/82, 8 reloc B) | 0x00403bd0 / linked raw differs (reloc-dependent) |
| 39 | `?NewAssoc@?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@IAEPAUCAssoc@1@XZ` | 0x004b0920 | 88 | code | exact outside reloc (84/84, 4 reloc B) | 0x00403c50 / linked raw differs (reloc-dependent) |
| 40 | `?FreeAssoc@?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@IAEXPAUCAssoc@1@@Z` | 0x004b09a0 | 99 | code | exact outside reloc (91/91, 8 reloc B) | 0x00403cd0 / linked raw differs (reloc-dependent) |
| 41 | `?GetAssocAt@?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@IBEPAUCAssoc@1@PBXAAI@Z` | 0x004b0a30 | 52 | code | exact outside reloc (52/52, 0 reloc B) | 0x00403d60 / raw exact |
| 42 | `??_7?$CMap@PBXPBXPAUResourceInfo@@PAU1@@@6B@` | 0x006f6838 | 24 | data | — | 0x0043f000 / equal outside reloc (4/4 unmasked, 20 reloc B) |
| 43 | `??_7?$CMap@FFPAUResourceInfo@@PAU1@@@6B@` | 0x006f6850 | 24 | data | — | 0x0043f018 / equal outside reloc (4/4 unmasked, 20 reloc B) |
| 44 | `??_C@_0DC@EKFP@A?5file?5required?5by?5the?5program?0?5@` | 0x00747b48 | 50 | data | — | 0x00449fa0 / raw exact (50/50 B) |
| 45 | `??_C@_0O@LMHD@MapTiles?4rsrc?$AA@` | 0x00747b84 | 14 | data | — | 0x00449fdc / raw exact (14/14 B) |
| 46 | `??_C@_06NLLH@?$CFd?4BMP?$AA@` | 0x00747b94 | 7 | data | — | 0x00449fec / raw exact (7/7 B) |
| 47 | `??_C@_07ONI@PALETTE?$AA@` | 0x00747b9c | 8 | data | — | 0x00449ff4 / raw exact (8/8 B) |
| 48 | `??_C@_0BL@IGOA@D?3?2Epsilon?2ResourceMgr?4cpp?$AA@` | 0x00747ba8 | 27 | data | — | 0x0044a000 / raw exact (27/27 B) |
| 49 | `??_C@_04FDLP@?$CD?$CFlu?$AA@` | 0x00747bc8 | 5 | data | — | 0x0044a020 / raw exact (5/5 B) |

Object comparison: 41/41 exact outside relocation masks, 6,950/6,950 unmasked bytes
equal, 1,072 relocation bytes; raw-exact functions are `AboutToClosePict` (1 B),
`AboutToCloseDib` (3 B), `TraceCache` (1 B), `AddRef(F)` (70 B), `AddRef(PBX)` (67 B),
`GetRGBColor` (69 B), `CMap<FF>::GetAssocAt` (55 B) and `CMap<PBX>::GetAssocAt`
(52 B), totaling 318 B. Linked comparison: those same 8/41 functions (318 bytes;
416 bytes with pad-16 padding) are raw exact in the host link; the other 33 contain
link-dependent calls/addresses and are expected to differ only at those linked sites
(the object comparison is the authoritative raw equality check). Gaps: 7/7 compared
gaps exact (160 bytes), 0 layout differences. Data: 8/8 accounted for, 119/119 unmasked
bytes equal, 40 relocation bytes; 6 raw-exact strings (119 B), and both 24-byte
`CMap` vtables equal outside their 20 relocated pointer bytes (4/4 unmasked bytes each,
the trailing null dword).

## Two clean builds and hashes

Builds were made at least 3 seconds apart (tags `resm-a` and `resm-b`; object file
timestamps `2026-12-29 12:26:20` and `12:26:26`). Public identity digests:

| build | object sha256 | host.exe sha256 | module footprint |
|-------|---------------|-----------------|------------------|
| resm-a | `fadb42ce514df5176ae32e4a5f464b175e8136b87efd8d5e65b0cfd2fc8ab58e` | `f4b1d09cc60e8a9ec4494f1324fec13e22f92eba2273419a3784271739853e9f` | `93ecb01394d7c7b6c66802f8354a4ed26fe638379a3c014915139f5780daf4f7` |
| resm-b | `88c05245133734abe1ae8e01ef2f0c20cf1f9dcefa9dbdfe3c0177b462abee11` | `4cd961eea2e6e62ce5ffd084e3d8a19ff43ef9a4c8c4041db764378126c44fbd` | `93ecb01394d7c7b6c66802f8354a4ed26fe638379a3c014915139f5780daf4f7` |

After zeroing the COFF/PE timestamp fields, `ResourceMgr.obj`, `host.obj` and
`host.exe` are byte-identical between builds; `host.map` differs only in its one
`Timestamp is ...` line. The two public summaries are identical.

## Input audit

`input_audit_resm_public.json`: 3 source files, 518 lines, 0 binary inputs, 0 byte
arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences
found in the reference, 4 string literals (all 4 in the reference: the `Break` file
path, two copies of the missing-file message, and `MapTiles.rsrc`), 12 empty bodies
(host stub/class bodies), 0 constant-returning bodies, 3 placeholder-marker lines (all
comments/identifier text: `GetPlaceholderDib` and host/decls comments). The candidate
`ResourceMgr.cpp` itself has 3 empty bodies (`AboutToClosePict`, `AboutToCloseDib`,
`TraceCache`) matching the target's empty functions; no copied byte arrays or inline
assembly.

## Ledger link expectation and residual notes

- Expected ledger statuses once this unit is linked into `ledger_build.py` (not edited
  here): all 41 code rows approximate-or-exact via the object comparison, with the 8
  raw-exact linked functions exact together with their pad-16 padding and the 7 exact
  gaps (160 bytes); the 6 string data rows exact; the two 24-byte `CMap` vtables
  approximate as all-pointer-masked data. The 41 code rows cover 6,950 unmasked code
  bytes and 1,072 relocation bytes; 8 data rows cover 119 unmasked bytes and 40
  relocation bytes. All rows resolve by map symbol in both builds.
- Data symbol-name note: the target map's ResourceMgr public table names the
  `MapTiles` literal `??_C@_0BD@GKLA@Data?1MapTiles?4rsrc?$AA@`, but the pinned image
  bytes at `0x747b84` are the 14-byte string `MapTiles.rsrc\0` (and `GamePalette`
  pushes `0x747b84` directly). The reconstructed source uses the actual target bytes
  with literal `"MapTiles.rsrc"`, so the object/host symbol is the compiler's
  `??_C@_0O@LMHD@MapTiles?4rsrc?$AA@`; the member row uses that defined symbol and
  compares the pinned target bytes at `0x747b84` (raw exact 14/14). All other seven
  data rows use the target map symbol names.
- No unresolved code or data mismatch remains. The only expected non-exact linked
  code rows are reloc-dependent host calls/addresses; no exact object mismatch, gap
  mismatch or data mismatch is present.
