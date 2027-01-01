# DibPalette.obj module result (private)

Complete: all 16 unique code members (15 public symbols plus the COMDAT alias pair
`??_GCDibPalette@@UAEPAXI@Z` / `??_ECDibPalette@@UAEPAXI@Z` at one entry) match the pinned
image outside relocation sites in the object (2150/2150 unmasked bytes equal; 420
relocation bytes), all 4 map data objects are accounted for and match outside their
link-dependent pointer fields (20/20/20/50 bytes; the vtable's 5 pointer dwords are all
relocation-marked), nothing is missing, and the two clean builds agree apart from COFF/PE/map
timestamps. There are no initializers, static wrappers or unlisted functions in this unit.

## File inventory

Module tree (`.local/m5/modules/dibpalette/`):

- `src/decls.h` — private declarations for `CDib` (0x3c bytes, `palette_` at +0x04,
  `numColors_` at +0x24, `CObject` base) and `CDibPalette : public CPalette` (0x0c
  bytes, `m_pLogPalette` at +0x08), plus the methods used from MFC (`CFileDialog`,
  `CFile`, `CString`, `CBrush`, `CDC`, `MMIOINFO`, `MMCKINFO`).
- `src/DibPalette.cpp` — candidate definitions in target code order: constructor,
  destructor, `Create`, `GetNumColors`, `Draw`, `SetSysPalColors`, the two
  `SelectThyself` overloads, the four `Load` overloads and the three `Save` overloads.
- `src/host.cpp` — link driver referencing every member; no candidate DibPalette code.
- `compile.sh`, `build.sh` — isolated `D:\dp` staging, `D:\dp\tmp` temp, tags
  `dp-a` / `dp-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and link line
  `LINK /NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe DibPalette.obj host.obj
  nafxcw.lib winmm.lib user32.lib gdi32.lib`.
- `members.py`, `members.json` — 16 function rows + 4 data rows.
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`DibPalette.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).
- `compare.py` — private quick comparison helper (not a build input).

Evidence (`.local/evidence/modules/`):

- `dibpalette-a.json`, `dibpalette-a-public.json`, `dibpalette-b.json`,
  `dibpalette-b-public.json`
- `reports-dibpalette-a/` (20 linked reports), `reports-dibpalette-b/` (20 linked reports)
- `input_audit_dibpalette_private.json`, `input_audit_dibpalette_public.json`

## Placement and reconstructed source shapes

- `units.py DibPalette.obj`: code shift `19216` = `0x4b10`, support 17/17 on listed
  entries; image range `0x48ed50..0x48fa6b` (3355 bytes), 16 listed entries, listed body
  bytes 2570; 17 code symbols (15 publics + 2 COMDAT aliases / 16 unique entries) and
  4 data symbols. The first entry is `??0CDibPalette@@QAE@XZ` at `0x48ed50`; padding
  before and after the unit leaves no initializer or static wrapper in this range.
- Data shifts (map -> image): rdata `+0xf000` for the vtable
  (`0x6e2920 -> 0x6f1920`); strings `+0x100d8` (`0x7372b8 -> 0x747390`,
  `0x7372d0 -> 0x7473a8`, `0x7372e8 -> 0x7473c0`).
- `CDibPalette : public CPalette`; constructor initializes `m_hObject` (base) and
  `m_pLogPalette`, then writes the class vtable; the virtual destructor frees
  `m_pLogPalette` with `free` and then runs the inline `CGdiObject`/`CObject` base
  destructor sequence. `Create` copies `CDib::palette_` RGBQUAD entries with `| 7`
  into a `malloc`'d `LOGPALETTE` (size `sizeof(LOGPALETTE) + nColors*4`) and calls
  `CreatePalette` (inline `Attach`). `Draw` selects/realizes the palette and paints a
  16x16 palette swatch grid with `CBrush(PALETTEINDEX(...))`, using two nested loops
  (the inner `CBrush` scope closes before `x = w` and the outer `while` updates `row`
  before `y = h`). `SetSysPalColors` queries `RASTERCAPS`/`NUMCOLORS`/`SIZEPALETTE`,
  saves and restores the active palette, builds a 256-entry `PALETTEENTRY` array with
  `PC_NOCOLLAPSE`/`PC_RESERVED` flags (including `entries[253].peFlags = PC_RESERVED`),
  and resizes/sets the palette. `Load(char *)` uses `strlen`, `CFileDialog` with
  `OFN_FILEMUSTEXIST|OFN_HIDEREADONLY` (0x1004) and the palette filter, `CFile::Open`
  with `modeRead|shareDenyWrite` (0x20), `MMIOINFO`/`mmioOpenA(..., MMIO_ALLOCBUF)`,
  and reports `"Failed to open file"` / `"Failed to load file"` through
  `AfxMessageBox`. The `Load(CFile*)`/`Load(unsigned int)`/`Save(CFile*)`/`Save(unsigned
  int)` wrappers use `MMIOINFO.adwInfo[0]` for the file handle/id and
  `MMIO_FHOPEN` on `mmioClose`; `Save(unsigned int)` opens with
  `MMIO_ALLOCBUF|MMIO_CREATE|MMIO_WRITE` (0x11001). `Load(HMMIO)` descends the
  `'PAL '` RIFF and `'data'` chunks, reads a `LOGPALETTE` with a local size variable,
  frees on failure, and calls `CreatePalette` only when `palNumEntries > 0`
  (source condition `<= 0` for failure). `Save(HMMIO)` creates the RIFF/`data` chunks,
  writes `GetPaletteEntries` into a `malloc`d `LOGPALETTE` (size `4 + nColors*4`),
  frees it, and ascends both chunks.
- The object also contains compiler-emitted MFC inline-destructor COMDATs shared with
  the library/other units (`??_GCObject`, `??1CObject`, `??_GCGdiObject`,
  `??1CGdiObject`, `??1CBrush`, `??1CCommonDialog`, `??1CFileDialog`); they are not
  listed in the shipping map for `DibPalette.obj` and are not separate module members.
  `??_ECDibPalette@@UAEPAXI@Z` is the same address/symbol alias as
  `??_GCDibPalette@@UAEPAXI@Z` (`0x48ed80`).

## Member table (20 rows: 16 code + 4 data)

| # | name | entry | size | kind | object outside relocs | reloc sites | linked (host) |
|---|------|-------|------|------|------------------------|-------------|---------------|
| 1 | `??0CDibPalette@@QAE@XZ` | 0x0048ed50 | 17 | code | 13/13 | 1 | 0x401140, raw diff (reloc) |
| 2 | `??_GCDibPalette@@UAEPAXI@Z` | 0x0048ed80 | 30 | code | 22/22 | 2 | 0x4011d0, raw diff (reloc) |
| 3 | `??1CDibPalette@@UAE@XZ` | 0x0048edb0 | 94 | code | 58/58 | 9 | 0x401200, raw diff (reloc) |
| 4 | `?Create@CDibPalette@@QAEHPAVCDib@@@Z` | 0x0048ee30 | 208 | code | 192/192 | 4 | 0x401370, raw diff (reloc) |
| 5 | `?GetNumColors@CDibPalette@@QAEHXZ` | 0x0048ef40 | 38 | code | 34/34 | 1 | 0x401480, raw diff (reloc) |
| 6 | `?Draw@CDibPalette@@QAEXPAVCDC@@PAVCRect@@H@Z` | 0x0048ef80 | 406 | code | 346/346 | 15 | 0x4014c0, raw diff (reloc) |
| 7 | `?SetSysPalColors@CDibPalette@@QAEHXZ` | 0x0048f190 | 308 | code | 268/268 | 10 | 0x401740, raw diff (reloc) |
| 8 | `?SelectThyself@CDibPalette@@QBEIPAVCDC@@H@Z` | 0x0048f320 | 32 | code | 24/24 | 2 | 0x4018d0, raw diff (reloc) |
| 9 | `?SelectThyself@CDibPalette@@QBEIPAUHDC__@@H@Z` | 0x0048f350 | 40 | code | 32/32 | 2 | 0x401900, raw diff (reloc) |
| 10 | `?Load@CDibPalette@@QAEHPAD@Z` | 0x0048f390 | 519 | code | 399/399 | 30 | 0x401940, raw diff (reloc) |
| 11 | `?Load@CDibPalette@@QAEHPAVCFile@@@Z` | 0x0048f630 | 95 | code | 83/83 | 3 | 0x401c70, raw diff (reloc) |
| 12 | `?Load@CDibPalette@@QAEHI@Z` | 0x0048f6b0 | 92 | code | 80/80 | 3 | 0x401cf0, raw diff (reloc) |
| 13 | `?Load@CDibPalette@@QAEHPAUHMMIO__@@@Z` | 0x0048f730 | 237 | code | 205/205 | 8 | 0x401d70, raw diff (reloc) |
| 14 | `?Save@CDibPalette@@QAEHPAVCFile@@@Z` | 0x0048f860 | 95 | code | 83/83 | 3 | 0x401ea0, raw diff (reloc) |
| 15 | `?Save@CDibPalette@@QAEHI@Z` | 0x0048f8e0 | 92 | code | 80/80 | 3 | 0x401f20, raw diff (reloc) |
| 16 | `?Save@CDibPalette@@QAEHPAUHMMIO__@@@Z` | 0x0048f960 | 267 | code | 231/231 | 9 | 0x401fa0, raw diff (reloc) |
| 17 | `??_7CDibPalette@@6B@` | 0x006f1920 | 20 | data | — | 5 pointer dwords (20 B masked) | 0x43e000, all 20 B masked |
| 18 | `??_C@_0BE@EPPC@Failed?5to?5load?5file?$AA@` | 0x00747390 | 20 | data | — | 0 | 0x448fb0, raw exact 20/20 |
| 19 | `??_C@_0BE@OGJ@Failed?5to?5open?5file?$AA@` | 0x007473a8 | 20 | data | — | 0 | 0x448fc8, raw exact 20/20 |
| 20 | `??_C@_0DC@ILPE@Palette?5files?5?$CI?$CK?4PAL?$CJ?$HM?$CK?4PAL?$HMAll?5@` | 0x007473c0 | 50 | data | — | 0 | 0x448fe0, raw exact 50/50 |

Total relocation sites: 105 across 16 functions, 420 bytes (2570 total body bytes). Object compare: 2150 bytes
compared, 2150 equal, 16/16 exact outside relocations, missing 0, raw exact 0 (all code
members contain relocation bytes).

## module_evidence summary (builds a and b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): 16 functions, compared 16/16, missing 0, exact outside
  relocations 16/16, raw exact 0, bytes compared 2150, bytes equal 2150, relocation
  bytes 420.
- Linked (functions): compared 16/16, missing 0, exact 0/16, exact bytes 0, exact with
  padding 0/16 (host link contains link-dependent absolute/call addresses; object
  comparison is the exact credit).
- Gaps: compared 0/0 (no linked function is raw exact, so no gaps compared), layout
  differences 0.
- Data: 4 objects, missing 0, bytes compared 90, equal 90, raw exact 3 (the three
  strings), exact outside relocations 3, relocation bytes 20 (the vtable's five pointer
  dwords; 0 unmasked bytes, so the tool reports `exact_outside_masks: false` for the
  vtable by the same rule as earlier modules' vtables). Total data bytes 110.
- Linked member addresses (both builds): code
  `??0CDibPalette` 0x401140, `??_G` 0x4011d0, `??1` 0x401200, `Create` 0x401370,
  `GetNumColors` 0x401480, `Draw` 0x4014c0, `SetSysPalColors` 0x401740,
  `SelectThyself(CDC*)` 0x4018d0, `SelectThyself(HDC)` 0x401900, `Load(char*)`
  0x401940, `Load(CFile*)` 0x401c70, `Load(unsigned)` 0x401cf0, `Load(HMMIO)`
  0x401d70, `Save(CFile*)` 0x401ea0, `Save(unsigned)` 0x401f20, `Save(HMMIO)`
  0x401fa0; data vtable 0x43e000, strings 0x448fb0, 0x448fc8, 0x448fe0.
- Module identity digest: `29092b09f4ec32ffd1bb16e5ffb8fbf3654318cb65392aeb03794551b0074ca4`.

## Two-build comparison

- `build-a/DibPalette.obj`: 16,511 bytes, SHA-256
  `f187c66853e4e05f5520775e7f664b2050f903db1711e76112d7e4c80103706f`
- `build-b/DibPalette.obj`: 16,511 bytes, SHA-256
  `aa95cd8106df6e1502607fcc2ca7c732a8f7dd210fb1915ca197a56f30153c53`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.obj`: 2,265 bytes, SHA-256
  `5a52209b9bc04291940c8010877766ab46d75ef16093fd7b49599c7e418d3179`
- `build-b/host.obj`: 2,265 bytes, SHA-256
  `ff5a58d7f8638858667c0343aa1c6d2a01d51e288c668a29623f2a8c45d2327e`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 344,064 bytes, SHA-256
  `5da302887fa9f227f053332754be0480ad49bada39809ad361ebe2ba98786033`
- `build-b/host.exe`: 344,064 bytes, SHA-256
  `612fe0d606624fc43defce8f6e1a3bb5e6f4865766cef44a38797de73d649708`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.map`: 302,062 bytes, SHA-256
  `490b00ef8ebe35118cd022a3dc982e86ee3f4ec403b66d46c25b0ee2cbe25eca`
- `build-b/host.map`: 302,062 bytes, SHA-256
  `a669abaf0f953fa23e9ec5ecc9ede211cc4a03ee656b6b6a2705928c8d0ad1bf`
  (differs only in two timestamp-text bytes at offsets 30 and 51)
- `cl.log`, `cl3.log`, `link.log` are identical across the two builds; builds were run
  with `/O2 /Ob2` and separated by 4 seconds.

## Input audit

Public summary (`input_audit_dibpalette_public.json`): 3 source files, 326 lines,
0 binary inputs, 0 placeholder marker lines, 0 byte arrays, 0 hex string literals,
0 number arrays, 0 inline assembly lines, 0 sequences/bytes found in the reference;
3 string literals, all 3 in the reference (the target's own palette filter and two
message strings); 1 empty body (the `CDibPalette` constructor, which has an initializer
list and is a compared 17-byte member); 0 constant-return bodies. Per-file private
listing: `src/DibPalette.cpp` 258 lines (3 strings, 1 empty body at line 3),
`src/decls.h` 46 lines (clean), `src/host.cpp` 22 lines (clean).

## Exact ledger expectation

Expected coverage rows, all in this unit's scope (no missing rows, no remaining object
mismatch; first unmasked object difference is `None` for every compared member):

```
function 0x0048ed50 17   ??0CDibPalette@@QAE@XZ
function 0x0048ed80 30   ??_GCDibPalette@@UAEPAXI@Z
function 0x0048edb0 94   ??1CDibPalette@@UAE@XZ
function 0x0048ee30 208  ?Create@CDibPalette@@QAEHPAVCDib@@@Z
function 0x0048ef40 38   ?GetNumColors@CDibPalette@@QAEHXZ
function 0x0048ef80 406  ?Draw@CDibPalette@@QAEXPAVCDC@@PAVCRect@@H@Z
function 0x0048f190 308  ?SetSysPalColors@CDibPalette@@QAEHXZ
function 0x0048f320 32   ?SelectThyself@CDibPalette@@QBEIPAVCDC@@H@Z
function 0x0048f350 40   ?SelectThyself@CDibPalette@@QBEIPAUHDC__@@H@Z
function 0x0048f390 519  ?Load@CDibPalette@@QAEHPAD@Z
function 0x0048f630 95   ?Load@CDibPalette@@QAEHPAVCFile@@@Z
function 0x0048f6b0 92   ?Load@CDibPalette@@QAEHI@Z
function 0x0048f730 237  ?Load@CDibPalette@@QAEHPAUHMMIO__@@@Z
function 0x0048f860 95   ?Save@CDibPalette@@QAEHPAVCFile@@@Z
function 0x0048f8e0 92   ?Save@CDibPalette@@QAEHI@Z
function 0x0048f960 267  ?Save@CDibPalette@@QAEHPAUHMMIO__@@@Z
data     0x006f1920 20   ??_7CDibPalette@@6B@
data     0x00747390 20   ??_C@_0BE@EPPC@Failed?5to?5load?5file?$AA@
data     0x007473a8 20   ??_C@_0BE@OGJ@Failed?5to?5open?5file?$AA@
data     0x007473c0 50   ??_C@_0DC@ILPE@Palette?5files?5?$CI?$CK?4PAL?$CJ?$HM?$CK?4PAL?$HMAll?5@
```

No initializer/static-destructor rows or unlisted functions belong to this unit;
`??_ECDibPalette@@UAEPAXI@Z` is the COMDAT alias of `??_GCDibPalette@@UAEPAXI@Z` at
`0x0048ed80` (one member row). Object comparison is 16/16 exact outside relocations
(raw exact 0 due to relocation bytes); linked comparison in the small host link is
0/16 raw exact because every code member contains link-dependent call/absolute address
bytes, and the vtable's five pointer dwords are all relocation-masked. All 4 data rows
are accounted for and equal outside relocation masks; the three strings are raw exact.
No unresolved mismatch remains outside the expected host-link relocation sites.
