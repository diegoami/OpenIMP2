# UIcon.obj module result (private)

Complete: all 18 code members (15 listed entries plus the three unlisted real functions
`??1TIconBar`, `?Free@TIconBar`, `??1TNumberedItem`) match the pinned image outside
relocation sites in the object (977/977 unmasked bytes equal; 224 relocation bytes), all 6
map data objects are accounted for and match outside their link-dependent pointer fields
(class records 12/12 unmasked bytes each, strings raw exact 14/14 and 9/9, vtables are
100% relocation-marked pointer dwords, 119 pointers each), nothing is missing, and the
two clean builds agree apart from COFF/PE timestamps.

## File inventory

- `.local/m5/modules/uicon/src/decls.h` — declarations for the game's class hierarchy up
  through `TView`, `TControl`, `TPicture`, plus the stand-in `TNoHilitePicture` (0x98 B,
  flag at +0x94), `TMegaPicture` (0xb0 B), `TIconBar` (0xa0 B: three shorts at +0x98/+0x9a/
  +0x9c) and `TNumberedItem` (0xb4 B: two shorts at +0xb0/+0xb2); QuickDraw declarations
- `.local/m5/modules/uicon/src/UIcon.cpp` — candidate definitions in target code order
- `.local/m5/modules/uicon/src/host.cpp` — generated host link stand-ins for the external
  base-class virtuals/functions, runtime-class records and QuickDraw functions/globals,
  plus a `main` exercising both classes; no candidate code
- `.local/m5/modules/uicon/mkhost.py` — private generator used to produce `host.cpp` from
  the base declarations
- `.local/m5/modules/uicon/compile.sh`, `build.sh` — isolated `D:\ui` staging,
  `D:\ui\tmp` temp, tags `ui-a` / `ui-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the
  standard `nafxcw.lib winmm.lib user32.lib` link line
- `.local/m5/modules/uicon/members.py`, `members.json` — 18 function rows + 6 data rows
- `.local/m5/modules/uicon/build-a/`, `build-b/` — copied build output directories

Evidence (`.local/evidence/modules/`):
- `uicon-a.json`, `uicon-a-public.json`, `uicon-b.json`, `uicon-b-public.json`
- `reports-uicon-a/` (24 linked reports), `reports-uicon-b/` (24 linked reports)
- `input_audit_uicon_private.json`, `input_audit_uicon_public.json`

## Placement and reconstructed source shapes

- `units.py UIcon.obj`: map-to-image code shift `29536` = `0x7360`, support 17/17 on
  listed entries; image `0x5456e0..0x545d7b` (1691 bytes), 15 listed entries, listed body
  bytes 1186; 20 code symbols (14 publics + 6 COMDAT aliases, 18 unique addresses) and 6
  data symbols.
- No initializers or static-destructor wrappers belong to this unit. The first entry is
  `?CreateObject@TIconBar@@SGPAVCObject@@XZ` at `0x5456e0`; the three functions the map
  lists but `functions.csv` does not list are the two 5-byte destructor tail-jumps and
  `TIconBar::Free`'s 5-byte tail-jump:
  `??1TIconBar` at `0x5457e0`, `?Free@TIconBar` at `0x545a50`, and `??1TNumberedItem` at
  `0x545ba0`. They are five bytes each (the remaining 15 listed bodies total 1186 bytes;
  all 18 bodies total 1201 bytes).
- Data shifts (map -> image): rdata `+0xf070` for both runtime-class records and both
  vtables; strings `+0x101e0` (map `0x73bc20..` -> image `0x74be00..`). Actual target
  addresses are in the member table.
- `TIconBar : public TNoHilitePicture`, `IMPLEMENT_DYNCREATE(TIconBar, TNoHilitePicture)`;
  target runtime record base pointer is `TNoHilitePicture` (`0x70b648`), vtable has 119
  slots (`TNoHilitePicture`'s 117 plus the two `SetNumIcons` overloads), and the
  constructor only calls the base constructor and writes the vtable pointer.
- `TNumberedItem : public TMegaPicture` (`0xb4` bytes, vtable has `TMegaPicture`'s 119
  slots, constructor calls `TMegaPicture`'s constructor at `0x5c80e0`, `Draw` slot 69,
  destructor tail-jumps to `TMegaPicture`'s destructor). However the target's runtime
  class record's base pointer is `TView`'s record (`0x6f4470`), not `TMegaPicture`'s
  (`0x70b690`). This is reproduced by writing the macro as
  `IMPLEMENT_DYNCREATE(TNumberedItem, TView)` while the class derives from
  `TMegaPicture`; the target record bytes (size `0xb4`, schema `0xFFFF`, base
  `TView::classTView`) then match.
- Both destructors are implicit (no user-declared destructor) so the compiler emits the
  5-byte tail jump to the base destructor rather than a vtable-write body.
- `TIconBar::SetPictureRsrcID` stores `id - 700` at `+0x98` before calling the base
  implementation; `SetNumIcons(short, char)` calls the other overload and, when the flag
  is set, `ForceRedraw()` (slot 58).
- `TIconBar::Draw` gets `ControlArea` (slot 106), computes the short icon step from
  `(short)(area.right - area.left) / (numIcons_ + 1)` clamped to 32, stores it at
  `+0x9c`, builds source/destination rectangles (32x24 icon), calls
  `PenNormal`, `PmBackColor(0xfd)`, `ForeColor(0)` and repeats `CopyBits` advancing the
  destination horizontally, then `PmBackColor(0xff)`.
- `TNumberedItem::INumberedItem` calls `TView::IView(view->document_, view, location,
  extent, (SizeDeterminer)5, (SizeDeterminer)5, 0)` and stores the two shorts at
  `+0xb0/+0xb2`.
- `TNumberedItem::Draw` constructs a local `CStr255`, builds its 32x24 source tile from
  `fieldB0_ * 32` and fixed destination rect, draws with `CopyBits`, sets the
  background/text style, issues `MoveTo(extent_.x - 8/16/24, extent_.y - 5)` by value
  range (`< 10`, `< 100`, else), formats `fieldB2_` with `"%d"`, calls `DrawString`, and
  destroys the string under SEH.
- `RGBColor()`/`RGBColor(unsigned long)` zero/store the 4-byte colour as one dword; the
  target calls `ForeColor(0)`, relying on the implicit conversion to `RGBColor`.

## Member table (24 rows: 18 code + 6 data)

| # | name | entry | size | kind | object reloc bytes |
|---|------|-------|------|------|--------------------|
| 1 | `?CreateObject@TIconBar@@SGPAVCObject@@XZ` | 0x005456e0 | 83 | code | 28 |
| 2 | `?GetRuntimeClass@TIconBar@@UBEPAUCRuntimeClass@@XZ` | 0x00545760 | 6 | code | 4 |
| 3 | `??0TIconBar@@QAE@XZ` | 0x00545780 | 18 | code | 8 |
| 4 | `??_GTIconBar@@UAEPAXI@Z` | 0x005457b0 | 30 | code | 8 |
| 5 | `??1TIconBar@@UAE@XZ` | 0x005457e0 | 5 | code | 4 |
| 6 | `?IIconBar@TIconBar@@QAEXPAVTView@@ABVSimpleVPoint@@1W4SizeDeterminer@@2FJ@Z` | 0x00545800 | 59 | code | 4 |
| 7 | `?SetPictureRsrcID@TIconBar@@UAEXFD@Z` | 0x00545850 | 31 | code | 4 |
| 8 | `?SetNumIcons@TIconBar@@UAEXF@Z` | 0x00545880 | 15 | code | 0 |
| 9 | `?SetNumIcons@TIconBar@@UAEXFD@Z` | 0x005458a0 | 40 | code | 0 |
| 10 | `?Draw@TIconBar@@UAEXABVVRect@@@Z` | 0x005458e0 | 287 | code | 28 |
| 11 | `?Free@TIconBar@@UAEXXZ` | 0x00545a50 | 5 | code | 4 |
| 12 | `?CreateObject@TNumberedItem@@SGPAVCObject@@XZ` | 0x00545a70 | 121 | code | 32 |
| 13 | `?GetRuntimeClass@TNumberedItem@@UBEPAUCRuntimeClass@@XZ` | 0x00545b10 | 6 | code | 4 |
| 14 | `??0TNumberedItem@@QAE@XZ` | 0x00545b30 | 34 | code | 8 |
| 15 | `??_GTNumberedItem@@UAEPAXI@Z` | 0x00545b70 | 30 | code | 8 |
| 16 | `??1TNumberedItem@@UAE@XZ` | 0x00545ba0 | 5 | code | 4 |
| 17 | `?INumberedItem@TNumberedItem@@QAEXPAVTView@@ABVSimpleVPoint@@1FF@Z` | 0x00545bc0 | 63 | code | 4 |
| 18 | `?Draw@TNumberedItem@@UAEXABVVRect@@@Z` | 0x00545c10 | 363 | code | 72 |
| 19 | `?classTIconBar@TIconBar@@2UCRuntimeClass@@B` | 0x00702f30 | 24 | data | — |
| 20 | `?classTNumberedItem@TNumberedItem@@2UCRuntimeClass@@B` | 0x00702f48 | 24 | data | — |
| 21 | `??_7TIconBar@@6B@` | 0x00702f90 | 476 | data | — |
| 22 | `??_7TNumberedItem@@6B@` | 0x007031d0 | 476 | data | — |
| 23 | `??_C@_0O@KAOH@TNumberedItem?$AA@` | 0x0074be00 | 14 | data | — |
| 24 | `??_C@_08BAHK@TIconBar?$AA@` | 0x0074be10 | 9 | data | — |

Object comparison: 18/18 exact outside relocation masks, 977/977 unmasked bytes equal,
224 relocation bytes; raw exact 2 (`?SetNumIcons@TIconBar@@UAEXF@Z` 15 bytes and
`?SetNumIcons@TIconBar@@UAEXFD@Z` 40 bytes). Linked comparison: 2/18 raw exact (same two
functions, 55 bytes at `0x00401a70` and `0x00401a90`), 2 exact gaps of 16 bytes each
(32 exact gap bytes) after those two functions. The other 16 linked functions contain
link-dependent addresses/calls in the host link and are not raw exact. Data: 6/6
accounted; 4/6 exact outside relocation masks (2 class records 12/12 unmasked each; 2
strings raw exact 14/14 and 9/9); the two 476-byte vtables have 119 relocated pointer
dwords each (0 unmasked bytes compared, so the tool reports `exact_outside_masks: false`
by the same rule as the earlier modules' vtables).

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): 18 functions, compared 18/18, missing 0, exact outside
  relocations 18/18, raw exact 2, bytes compared 977, equal 977, relocation bytes 224.
- Linked (functions): compared 18/18, missing 0, exact 2/2 (`?SetNumIcons@TIconBar@@UAEXF@Z`
  15 bytes at `0x00401a70`, `?SetNumIcons@TIconBar@@UAEXFD@Z` 40 bytes at `0x00401a90`),
  exact bytes 55, exact with padding 2/2 (64 padded bytes).
- Gaps: compared 2/2, exact 2/2, exact bytes 32, layout differences 0.
- Data: 6 objects, missing 0, bytes compared 47, equal 47, raw exact 2 (the two class-name
  strings), exact outside relocations 4, relocation bytes 976.
- Linked member addresses (both builds): code
  `CreateObject/TIconBar` 0x401870, `GetRuntimeClass/TIconBar` 0x401950,
  ctor/TIconBar 0x401970, `??_G/TIconBar` 0x4019a0, `??1/TIconBar` 0x4019d0,
  `IIconBar` 0x4019f0, `SetPictureRsrcID` 0x401a40, `SetNumIcons(short)` 0x401a70,
  `SetNumIcons(short,char)` 0x401a90, `Draw/TIconBar` 0x401ad0, `Free/TIconBar` 0x401c40,
  `CreateObject/TNumberedItem` 0x401c60, `GetRuntimeClass/TNumberedItem` 0x401d00,
  ctor/TNumberedItem 0x401d20, `??_G/TNumberedItem` 0x401d60, `??1/TNumberedItem` 0x401d90,
  `INumberedItem` 0x401db0, `Draw/TNumberedItem` 0x401e00;
  data `classTIconBar` 0x43f000, `classTNumberedItem` 0x43f018, vtable TIconBar 0x43f040,
  vtable TNumberedItem 0x43f280, `"TNumberedItem"` 0x44afa0, `"TIconBar"` 0x44afb0.
- Module identity digest:
  `5287dd1fa7c37f340cef743b07c6a7b84b655351b56b0c9e01edb46b2b98de80`.

## Two-build comparison

- `build-a/UIcon.obj`: 20,866 bytes, SHA-256
  `85537a94cf0af75f96ca325c92c0fbad76acb0e4a6aa2c19654e7d60ff56b155`
- `build-b/UIcon.obj`: 20,866 bytes, SHA-256
  `975561d7d8b961b2b69f27445c3a57138d0dc66dd18a9f71885420d4bee8d1c1`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 350,720 bytes, SHA-256
  `e1096be45853b1f8c5209b428bab475cc66d25746ceb614624eae1adc25d89b2`
- `build-b/host.exe`: 350,720 bytes, SHA-256
  `657fa57b951a4cdd25905281a1790969e2a2e3813b48497e554540632343b19a`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.obj`: 67,363 bytes, SHA-256
  `801028479da9133ff793b816648d1d9c5a90dd60775fcd2a5b9cc08901be110b`
- `build-b/host.obj`: 67,363 bytes, SHA-256
  `c2c44ed192c20db2282d96ffccfe96a452c23d050272ad6b2334bdebbae45b0e`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.map`: 311,837 bytes, SHA-256
  `00c30f50a5e9b914ed200efe534c4e178879676cf3132a4e03e2d3a9c6535feb`
- `build-b/host.map`: 311,837 bytes, SHA-256
  `1cff29497527c1c2311e71fb3e8612ca267f9aa52d8ad036f724ad40811fac1a`
  (differs only in map timestamp text bytes 30, 50, 51)
- Builds were run with `/O2 /Ob2` and separated by 4 seconds.

## Input audit

3 source files, 1730 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0
number arrays, 0 inline assembly lines, 0 byte sequences found in the reference; 140
empty bodies, 35 constant-returning bodies, and 10 placeholder marker lines (all in the
generated host/declarations comments or stand-ins); 7 string literals, all 7 in the
reference (the two `__FILE__` include file names in the declarations and five
base-class name literals in the host's runtime-class records; the 2-character `"%d"`
format in the candidate is below the audit's minimum length). The candidate's own file
has 1 empty body (`TIconBar::TIconBar`, a compared member) and no string literal reported.

## Exact ledger expectation

Expected coverage rows, all in this unit's scope (no missing rows, no remaining object
mismatch; first differing offset in object comparison is `None` for every compared member):

```
function 0x005456e0 83   ?CreateObject@TIconBar@@SGPAVCObject@@XZ
function 0x00545760 6    ?GetRuntimeClass@TIconBar@@UBEPAUCRuntimeClass@@XZ
function 0x00545780 18   ??0TIconBar@@QAE@XZ
function 0x005457b0 30   ??_GTIconBar@@UAEPAXI@Z
function 0x005457e0 5    ??1TIconBar@@UAE@XZ
function 0x00545800 59   ?IIconBar@TIconBar@@QAEXPAVTView@@ABVSimpleVPoint@@1W4SizeDeterminer@@2FJ@Z
function 0x00545850 31   ?SetPictureRsrcID@TIconBar@@UAEXFD@Z
function 0x00545880 15   ?SetNumIcons@TIconBar@@UAEXF@Z
function 0x005458a0 40   ?SetNumIcons@TIconBar@@UAEXFD@Z
function 0x005458e0 287  ?Draw@TIconBar@@UAEXABVVRect@@@Z
function 0x00545a50 5    ?Free@TIconBar@@UAEXXZ
function 0x00545a70 121  ?CreateObject@TNumberedItem@@SGPAVCObject@@XZ
function 0x00545b10 6    ?GetRuntimeClass@TNumberedItem@@UBEPAUCRuntimeClass@@XZ
function 0x00545b30 34   ??0TNumberedItem@@QAE@XZ
function 0x00545b70 30   ??_GTNumberedItem@@UAEPAXI@Z
function 0x00545ba0 5    ??1TNumberedItem@@UAE@XZ
function 0x00545bc0 63   ?INumberedItem@TNumberedItem@@QAEXPAVTView@@ABVSimpleVPoint@@1FF@Z
function 0x00545c10 363  ?Draw@TNumberedItem@@UAEXABVVRect@@@Z
data     0x00702f30 24   ?classTIconBar@TIconBar@@2UCRuntimeClass@@B
data     0x00702f48 24   ?classTNumberedItem@TNumberedItem@@2UCRuntimeClass@@B
data     0x00702f90 476  ??_7TIconBar@@6B@
data     0x007031d0 476  ??_7TNumberedItem@@6B@
data     0x0074be00 14   ??_C@_0O@KAOH@TNumberedItem?$AA@
data     0x0074be10 9    ??_C@_08BAHK@TIconBar?$AA@
```

There are no initializer/static-destructor rows in this unit. Object comparison is 18/18
exact outside relocations (2 raw exact); linked comparison is 2/18 raw exact, 2 gaps exact
of 16 bytes each; all 6 data rows are accounted for and equal outside relocation masks.
The only residuals are the expected link-dependent pointer relocations in the host build
(16 non-raw-exact linked functions) and the two vtable data rows whose 476 bytes each are
all relocation-marked pointer dwords (0 unmasked bytes, tool `exact_outside_masks: false`
by the same rule as previous modules' vtables).
