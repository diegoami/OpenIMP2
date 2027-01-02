# UDisplayMgr.obj module result (private)

Complete: all 38 code members (7 unlisted compiler initializer/static-destructor helpers plus
31 unique map function addresses; the three `??_E`/`??_G` alias pairs share three entries)
match the pinned image outside relocation sites in the object (38/38
`exact_outside_relocations`, 1,782/1,782 unmasked bytes equal, 672 relocation bytes / 168
sites, 0 missing; 2 raw exact). All 13 file-backed data rows match: 6 strings and the
24-byte local double constant pool are raw exact, 3 runtime-class records match outside
relocations (12/12 unmasked bytes each), and 3 vtables are all relocation-marked pointer
dwords (92/68/420 bytes; 0 unmasked bytes, tool `exact_outside_masks: false` as for earlier
modules). The two clean builds agree apart from COFF/PE/map timestamps. No unresolved
reconstruction mismatches remain.

## File inventory

Module tree (`.local/m5/modules/udisplaymgr/`):
- `src/decls.h` — private declarations derived from the existing framework declarations
  (`TObject`, `TEventHandler`, `TApplication`, `TView`, `TWindow`, `TViewServer`,
  `TViewMgr`, `GDevice`, QuickDraw/GWorld helpers), plus `TAdorner`, `TDisplayMgr`,
  `TColorFill`, `TGWorldPeeker`, `TPtrList`/`ListBase`, `CTemporaryRegion`, the QuickDraw
  prototypes, the game `RGBColor`/`SimpleVPoint`/`GPeriod`/`GTicks` shapes and the
  module's data symbols
- `src/UDisplayMgr.cpp` — candidate definitions in target code order, the seven file-scope
  GPeriod/GTicks/CStr255/SimpleVPoint dynamic initializers, the six map data objects' code
  references, and the `TDisplayMgr`/`TColorFill`/`TGWorldPeeker` methods
- `src/host.cpp` — generated link stand-ins (framework base-class virtuals/class records,
  QuickDraw and GWorld helpers, CWMgrIterator/CStr255/TPtrList/TAdorner stubs, globals and
  `main`); no candidate code
- `mkhost.py` — private generator used to produce `host.cpp`
- `compile.sh`, `build.sh` — isolated `D:\udm\` staging (`/mnt/c/Temp/openimp2/src-d/udm/`),
  `D:\udm\tmp` temp, tags `udm-a` / `udm-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`
  and the standard `nafxcw.lib winmm.lib user32.lib` link line
- `members.py`, `members.json` — 51 rows: 7 initializer/helper + 31 named code + 13 data
- `build-a/`, `build-b/` — copied build output directories (`UDisplayMgr.obj`, `host.obj`,
  `host.exe`, `host.map`, `host.ilk`, logs)

Evidence (`.local/evidence/modules/`):
- `udm-a.json`, `udm-a-public.json`, `udm-b.json`, `udm-b-public.json`
- `reports-udm-a/` (51 linked reports), `reports-udm-b/` (51 linked reports)
- `input_audit_udm_private.json`, `input_audit_udm_public.json`

## Placement and reconstructed source shapes

- `units.py UDisplayMgr.obj`: code 34 map symbol rows (25 public + 9 COMDAT; 3
  `??_E`/`??_G` pairs share addresses, giving 31 unique addresses), data 22 map symbols
  (12 file-backed + 10 BSS globals), shift `0x7030` with support 24 (alternative votes
  `0xa6a0:17`, `0x87f0:15`), apparent image span `0x532960..0x5336bb` (3,419 B), listed
  32, on symbols 24, bodies 2,303 B. That aggregate shift is a voting artifact of the older
  map layout: following map order, map-relative function sizes and the byte-matched target
  boundaries shows the unit actually starts at `0x532880` with seven unlisted functions
  (`0x532880` 21 B, `0x5328b0` 21 B, `0x5328e0` 30 B, `0x532910` 44 B, `0x532950` 30 B,
  `0x532980` 21 B, `0x5329b0` 23 B), followed by the 31 named map entries from
  `?CreateObject@TDisplayMgr` at `0x5329e0` through `?Draw@TGWorldPeeker` at `0x533640`
  (123 B, ends `0x5336bb`). All 38 code rows are byte-exact outside relocations; the
  one map function absent from `functions.csv` is the 5-byte tail jump `??1TGWorldPeeker`
  at `0x533600`; `?ExamineGWorld@TDisplayMgr` (1 B) and `?SetBitDepth@TDisplayMgr` (3 B)
  are listed short bodies.
- Map-to-image data shifts: rdata class records/vtables/local constants `+0x10070`
  (target class records `0x700f38/0x700f50/0x700f68`, local constant pool `0x700f80`,
  vtables `0x700fb0/0x701020/0x701078`); strings/data `+0x100a0` (strings
  `0x74b914..0x74b986`). The local 24-byte `.rdata` constant pool is `1/64, 576.0, -1.0`
  (`00 00 00 00 00 00 90 3f ... 82 40 ... f0 bf`), located in `members.json` by
  `from classTGWorldPeeker +0x18`.
- Hierarchy/layouts: `TDisplayMgr : public TObject`, `IMPLEMENT_DYNCREATE(TDisplayMgr,
  TObject)`, size `0x24` (`0x24` in its runtime record; fields: `field4_` main window
  pointer, `field8_` short 8, `fieldA_` short, `fieldC_` char, `fieldE_` resolution mode,
  two 4-byte `RGBColor`s at `+0x10/+0x14`, `field18_` colour table at `+0x18`, short
  `field1C_`, `field20_` TPtrList), vtable 23 slots/92 B (overrides Free slot 7; adds
  IDisplayMgr slot 10, MakeNewGWorld 11, InitializeWindowAndMBarSize 12,
  AboutToLoseControl 13, RegainControl 14, SetBitDepth 15, SetMenuHeight 16,
  CloseFloaters 17, DismissTouchyFloaters 18, ModalMessage 19, UpdateTheGWorld 20,
  SetHiliteColor 21, CloseBooks 22). `TColorFill : public TAdorner`,
  `IMPLEMENT_DYNCREATE(TColorFill, TAdorner)`, size `0xc`, vtable 17 slots/68 B,
  overrides Draw slot 12; its `CreateObject` inlines `TAdorner`'s inline constructor
  (`Break` at line `0x43`, `D:\Epsilon\McAppToys.h`). `TGWorldPeeker : public TView`,
  `IMPLEMENT_DYNCREATE(TGWorldPeeker, TView)`, size `0x68` with `field64_` pointer at
  `+0x64`, vtable 105 slots/420 B, Draw slot 69, implicit destructor tail-jumps to
  `TView::~TView` at `0x533600`.
- `TDisplayMgr::TDisplayMgr` zeroes the two `RGBColor` bytes (eight byte stores) and
  initializes the fields in the target order; `IMPLEMENT_DYNCREATE` emits `CreateObject`
  with the constructor inlined. `IDisplayMgr` allocates a `TPtrList` at `field20_`, sets
  its `+0x14` word to 4, loads `gFancyFont`/`gClearFont`/`gNewsFont` from
  `"Belwe Bd BT"`/`"L Belwe Light"`/`"Palatino"` (numbers 1/3/2), copies the main-device
  bounds, picks mode `0x7d1`/`0x7d2`, calls `SetBitDepth(0)`, creates the main window via
  `gViewServer->NewTemplateWindow`, resizes it to `kGameResolution`, checks for null
  (`MessageBox(0, "Nil Pointer", "Failure", MB_ICONWARNING)` + `Break` line `0xe1`), stores
  `GetCTable(0x80)` and calls `InitializeWindowAndMBarSize`. `Free` detaches
  `g16BitGWorld`/`gTheGWorld`, releases `field20_` (slot 10), and deletes `this`.
  `MakeNewGWorld` calls `NewGWorld` up to three times on failure; `RemoveGWorld` disposes
  and clears the port; `ExamineGWorld` is empty; `InitializeWindowAndMBarSize` creates
  `g16BitGWorld` in `CRect(-64,-64,kGameResolution.x,kGameResolution.y+64)` and copies it
  to `gTheGWorld`; `AboutToLoseControl`/`RegainControl` toggle the (empty) menu-bar
  virtuals of `field4_` and call `HiliteColor` on `field14_`/`field10_`;
  `DismissTouchyFloaters`/`CloseFloaters`/`TColorFill::Draw` assert their quiet globals;
  `ModalMessage` forwards to `gViewMgr->ModalMessage`; `RegainControl` also calls
  `field4_->Update()`; `UpdateTheGWorld` selects `g16BitGWorld` for `0x7d7/0x7d8/0x7de`,
  uses a `CTemporaryRegion`, saves/sets the GWorld/device, locks pixels, finds the
  `'main'` subview, gets its frame, sets the origin to the view offset, clips, draws,
  restores the GWorld/clip and stores `id` at `field1C_`; `SetHiliteColor` copies three
  colour bytes and calls `HiliteColor`; `CloseBooks` walks `CWMgrIterator` windows with
  signature `0x63` and dismisses (`0x6f6b6f6b`, 1) or closes them; `TGWorldPeeker::Draw`
  copies the bounds into two rects and calls `PenNormal`/`CopyBits` when `field64_` is set.
- Data/BSS: map public file-backed data are the 3 runtime-class records, 3 vtables and 6
  strings (listed below). The 10 BSS map symbols are defined in the candidate but are not
  file-backed rows (target has no raw bytes to compare): `gScreenResolution` `0x75bc70`,
  `gClearFont` `0x75bc80`, `kGameResolution` `0x75bc88`, `gNewsFontNum` `0x75bca8`,
  `gNewsFont` `0x75bcac`, `gFancyFont` `0x75bccc`, `gClearFontNum` `0x75bcd0`,
  `gFancyFontNum` `0x75bcd4`, `gTheGWorld` `0x75bcd8`, `g16BitGWorld` `0x75bcdc`.
  Hidden file-scope BSS objects reconstructed: `GPeriod gPeriod1` (target `0x75bca0`),
  `GPeriod gPeriod2` (`0x75bc60`), `GTicks gTicks` (`0x75bcc8`) and the three static
  quiet guards read by `CloseFloaters`/`DismissTouchyFloaters`/`TColorFill::Draw`
  (`0x75bce0/0x75bce4/0x75bce8`). The candidate object also emits the usual MFC-header
  CObject/TObject COMDAT stubs and TAdorner/TPtrList destructor/vtable COMDATs; they are
  not UDisplayMgr map symbols and are not member rows.

## Member table (51 rows: 38 code + 13 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `_$E150` | 0x00532880 | 21 | code | 2 | 0x00401b40 | exact outside relocations; linked raw differs |
| 2 | `_$E153` | 0x005328b0 | 21 | code | 2 | 0x00401b70 | exact outside relocations; linked raw differs |
| 3 | `_$E156` | 0x005328e0 | 30 | code | 5 | 0x00401ba0 | exact outside relocations; linked raw differs |
| 4 | `_$E161` | 0x00532910 | 44 | code | 8 | 0x00401bd0 | exact outside relocations; linked raw differs |
| 5 | `_$E159` | 0x00532950 | 30 | code | 6 | 0x00401c10 | exact outside relocations; linked raw differs |
| 6 | `_$E164` | 0x00532980 | 21 | code | 2 | 0x00401c40 | exact outside relocations; linked raw differs |
| 7 | `_$E167` | 0x005329b0 | 23 | code | 4 | 0x00401c70 | exact outside relocations; linked raw differs |
| 8 | `?CreateObject@TDisplayMgr@@SGPAVCObject@@XZ` | 0x005329e0 | 72 | code | 2 | 0x00401dd0 | exact outside relocations; linked raw differs |
| 9 | `?GetRuntimeClass@TDisplayMgr@@UBEPAUCRuntimeClass@@XZ` | 0x00532a50 | 6 | code | 1 | 0x00401e40 | exact outside relocations; linked raw differs |
| 10 | `??0TDisplayMgr@@QAE@XZ` | 0x00532a70 | 57 | code | 1 | 0x00401ca0 | exact outside relocations; linked raw differs |
| 11 | `??_GTDisplayMgr@@UAEPAXI@Z` | 0x00532ac0 | 30 | code | 2 | 0x00401d30 | exact outside relocations; linked raw differs |
| 12 | `??1TDisplayMgr@@UAE@XZ` | 0x00532af0 | 7 | code | 1 | 0x00401d60 | exact outside relocations; linked raw differs |
| 13 | `?IDisplayMgr@TDisplayMgr@@UAEXXZ` | 0x00532b10 | 482 | code | 37 | 0x004020f0 | exact outside relocations; linked raw differs |
| 14 | `?Free@TDisplayMgr@@UAEXXZ` | 0x00532d80 | 64 | code | 4 | 0x004023b0 | exact outside relocations; linked raw differs |
| 15 | `?MakeNewGWorld@TDisplayMgr@@UAEXAAPAUCGrafPort@@FABVCRect@@@Z` | 0x00532dd0 | 87 | code | 3 | 0x00402400 | exact outside relocations; linked raw differs |
| 16 | `?ExamineGWorld@TDisplayMgr@@QAEXXZ` | 0x00532e50 | 1 | code | 0 | 0x00402480 | exact (raw and linked) |
| 17 | `?RemoveGWorld@TDisplayMgr@@QAEXAAPAUCGrafPort@@@Z` | 0x00532e70 | 30 | code | 1 | 0x004024a0 | exact outside relocations; linked raw differs |
| 18 | `?InitializeWindowAndMBarSize@TDisplayMgr@@UAEXXZ` | 0x00532ea0 | 79 | code | 6 | 0x004024d0 | exact outside relocations; linked raw differs |
| 19 | `?AboutToLoseControl@TDisplayMgr@@UAEXD@Z` | 0x00532f10 | 50 | code | 1 | 0x00402540 | exact outside relocations; linked raw differs |
| 20 | `?CloseFloaters@TDisplayMgr@@UAEXXZ` | 0x00532f60 | 28 | code | 3 | 0x00402590 | exact outside relocations; linked raw differs |
| 21 | `?DismissTouchyFloaters@TDisplayMgr@@UAEXPAVTToolboxEvent@@@Z` | 0x00532f90 | 30 | code | 3 | 0x004025c0 | exact outside relocations; linked raw differs |
| 22 | `?ModalMessage@TDisplayMgr@@UAEXVCStr255@@ABVSimpleVPoint@@@Z` | 0x00532fc0 | 96 | code | 8 | 0x004025f0 | exact outside relocations; linked raw differs |
| 23 | `?RegainControl@TDisplayMgr@@UAEXD@Z` | 0x00533040 | 57 | code | 1 | 0x00402670 | exact outside relocations; linked raw differs |
| 24 | `?SetBitDepth@TDisplayMgr@@UAEXD@Z` | 0x00533090 | 3 | code | 0 | 0x004026c0 | exact (raw and linked) |
| 25 | `?SetMenuHeight@TDisplayMgr@@UAEXD@Z` | 0x005330b0 | 57 | code | 4 | 0x004026e0 | exact outside relocations; linked raw differs |
| 26 | `?UpdateTheGWorld@TDisplayMgr@@UAEXF@Z` | 0x00533100 | 407 | code | 24 | 0x00402730 | exact outside relocations; linked raw differs |
| 27 | `?SetHiliteColor@TDisplayMgr@@UAEXPAURGBColor@@@Z` | 0x00533310 | 37 | code | 1 | 0x00402940 | exact outside relocations; linked raw differs |
| 28 | `?CloseBooks@TDisplayMgr@@UAEXXZ` | 0x00533350 | 141 | code | 5 | 0x00402980 | exact outside relocations; linked raw differs |
| 29 | `?CreateObject@TColorFill@@SGPAVCObject@@XZ` | 0x00533410 | 99 | code | 9 | 0x00401e60 | exact outside relocations; linked raw differs |
| 30 | `??_GTColorFill@@UAEPAXI@Z` | 0x005334a0 | 30 | code | 2 | 0x00401f80 | exact outside relocations; linked raw differs |
| 31 | `??1TColorFill@@UAE@XZ` | 0x005334d0 | 7 | code | 1 | 0x00401fb0 | exact outside relocations; linked raw differs |
| 32 | `?GetRuntimeClass@TColorFill@@UBEPAUCRuntimeClass@@XZ` | 0x005334f0 | 6 | code | 1 | 0x00401fd0 | exact outside relocations; linked raw differs |
| 33 | `?Draw@TColorFill@@UAEXPAVTView@@ABVVRect@@@Z` | 0x00533510 | 30 | code | 3 | 0x00402a40 | exact outside relocations; linked raw differs |
| 34 | `?CreateObject@TGWorldPeeker@@SGPAVCObject@@XZ` | 0x00533540 | 107 | code | 8 | 0x00401ff0 | exact outside relocations; linked raw differs |
| 35 | `??_GTGWorldPeeker@@UAEPAXI@Z` | 0x005335d0 | 30 | code | 2 | 0x00402080 | exact outside relocations; linked raw differs |
| 36 | `??1TGWorldPeeker@@UAE@XZ` | 0x00533600 | 5 | code | 1 | 0x004020b0 | exact outside relocations; linked raw differs |
| 37 | `?GetRuntimeClass@TGWorldPeeker@@UBEPAUCRuntimeClass@@XZ` | 0x00533620 | 6 | code | 1 | 0x004020d0 | exact outside relocations; linked raw differs |
| 38 | `?Draw@TGWorldPeeker@@UAEXABVVRect@@@Z` | 0x00533640 | 123 | code | 3 | 0x00402a70 | exact outside relocations; linked raw differs |
| 39 | `?classTDisplayMgr@TDisplayMgr@@2UCRuntimeClass@@B` | 0x00700f38 | 24 | data | — | 0x00440000 | exact outside relocations (12/12 unmasked) |
| 40 | `?classTColorFill@TColorFill@@2UCRuntimeClass@@B` | 0x00700f50 | 24 | data | — | 0x00440018 | exact outside relocations (12/12 unmasked) |
| 41 | `?classTGWorldPeeker@TGWorldPeeker@@2UCRuntimeClass@@B` | 0x00700f68 | 24 | data | — | 0x00440030 | exact outside relocations (12/12 unmasked) |
| 42 | `constants 1/64, 576, -1 (GTicks)` | 0x00700f80 | 24 | data | — | 0x00440048 | raw exact |
| 43 | `??_7TDisplayMgr@@6B@` | 0x00700fb0 | 92 | data | — | 0x00440078 | all pointer-masked (92 reloc bytes, 0 unmasked) |
| 44 | `??_7TColorFill@@6B@` | 0x00701020 | 68 | data | — | 0x004400e8 | all pointer-masked (68 reloc bytes, 0 unmasked) |
| 45 | `??_7TGWorldPeeker@@6B@` | 0x00701078 | 420 | data | — | 0x00440198 | all pointer-masked (420 reloc bytes, 0 unmasked) |
| 46 | `??_C@_0O@CFMP@TGWorldPeeker?$AA@` | 0x0074b914 | 13 | data | — | 0x0044afb0 | raw exact |
| 47 | `??_C@_0L@CIHE@TColorFill?$AA@` | 0x0074b924 | 11 | data | — | 0x0044afc0 | raw exact |
| 48 | `??_C@_0M@JLDI@TDisplayMgr?$AA@` | 0x0074b934 | 12 | data | — | 0x0044afd0 | raw exact |
| 49 | `??_C@_0CB@EHNE@D?3?2Epsilon?2Cross?2UDisplayMgr?4cpp@` | 0x0074b944 | 33 | data | — | 0x0044affc | raw exact |
| 50 | `??_C@_08CKAB@Palatino?$AA@` | 0x0074b96c | 9 | data | — | 0x0044b040 | raw exact |
| 51 | `??_C@_0O@DLHA@L?5Belwe?5Light?$AA@` | 0x0074b978 | 14 | data | — | 0x0044b04c | raw exact |

Object comparison: 38/38 exact outside relocation masks, 1,782/1,782 unmasked bytes
equal, 672 relocation bytes / 168 sites; raw exact 2 (`?ExamineGWorld@TDisplayMgr` 1 B,
`?SetBitDepth@TDisplayMgr` 3 B). Linked comparison: 2/38 raw exact at the same two
functions (4 bytes; exact with padding 2/2 = 32 padded bytes at pad 16); the other 36
linked functions contain host-link-dependent addresses/calls and are not raw exact.
Gaps: 2/2 compared gaps exact (32 bytes), 0 layout differences. Data: 13/13 accounted
for; 152/152 unmasked bytes equal; 7 raw exact (six strings + local constant pool); 10
exact outside relocation masks (the 3 class records each 12/12 unmasked bytes with 12
pointer bytes masked, the local constants, and six strings); the three vtables are all
relocation-marked pointer dwords (92, 68 and 420 bytes, 0 unmasked bytes; tool reports
`exact_outside_masks: false` for them by the same rule as earlier modules). `missing=0`
everywhere.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest:
  `8fb4e96faec79bbfcdacae940ad6d5a05a601a2969d093fb1c0408ffc6fda884`
- Object (functions): 38 functions, compared 38/38, missing 0, exact outside relocations
  38/38, raw exact 2, bytes compared 1,782, equal 1,782, relocation bytes 672.
- Linked (functions): compared 38/38, missing 0, exact 2/38 exact bytes 4, exact with
  padding 2/38 (32 padded bytes); exact members `?ExamineGWorld@TDisplayMgr@@QAEXXZ`
  `0x00402480` (1 B) and `?SetBitDepth@TDisplayMgr@@UAEXD@Z` `0x004026c0` (3 B).
- Gaps: compared 2/2, exact 2/2, exact bytes 32, layout differences 0.
- Data: 13 objects, missing 0, bytes compared 152, equal 152, raw exact 7, exact outside
  relocations 10, relocation bytes 616; class records at
  `0x00440000/0x00440018/0x00440030`, local constants at `0x00440048`, vtables at
  `0x00440078/0x004400e8/0x00440198`, strings at
  `0x0044afb0/0x0044afc0/0x0044afd0/0x0044affc/0x0044b040/0x0044b04c`.
- Linked member addresses (both builds): initializers `_$E150` `0x401b40`, `_$E153`
  `0x401b70`, `_$E156` `0x401ba0`, `_$E161` `0x401bd0`, `_$E159` `0x401c10`, `_$E164`
  `0x401c40`, `_$E167` `0x401c70`; `CreateObject/TDisplayMgr` `0x401dd0`,
  `GetRuntimeClass/TDisplayMgr` `0x401e40`, ctor/TDisplayMgr `0x401ca0`,
  `??_G/TDisplayMgr` `0x401d30`, dtor/TDisplayMgr `0x401d60`,
  `IDisplayMgr` `0x4020f0`, `Free/TDisplayMgr` `0x4023b0`,
  `MakeNewGWorld` `0x402400`, `ExamineGWorld` `0x402480`, `RemoveGWorld` `0x4024a0`,
  `InitializeWindowAndMBarSize` `0x4024d0`, `AboutToLoseControl` `0x402540`,
  `CloseFloaters` `0x402590`, `DismissTouchyFloaters` `0x4025c0`,
  `ModalMessage/TDisplayMgr` `0x4025f0`, `RegainControl` `0x402670`,
  `SetBitDepth` `0x4026c0`, `SetMenuHeight` `0x4026e0`, `UpdateTheGWorld` `0x402730`,
  `SetHiliteColor` `0x402940`, `CloseBooks` `0x402980`, `CreateObject/TColorFill`
  `0x401e60`, `??_G/TColorFill` `0x401f80`, dtor/TColorFill `0x401fb0`,
  `GetRuntimeClass/TColorFill` `0x401fd0`, `Draw/TColorFill` `0x402a40`,
  `CreateObject/TGWorldPeeker` `0x401ff0`, `??_G/TGWorldPeeker` `0x402080`,
  dtor/TGWorldPeeker `0x4020b0`, `GetRuntimeClass/TGWorldPeeker` `0x4020d0`,
  `Draw/TGWorldPeeker` `0x402a70`.

## Two-build comparison

- `build-a/UDisplayMgr.obj`: 34,171 bytes, SHA-256 `a039be94650b8676ee67c8b3c08de14734958dd4f6df1459d3cdf5f8906655eb`
- `build-b/UDisplayMgr.obj`: 34,171 bytes, SHA-256 `63a86ce972e3b0d5280d86dbdb6a2bb04bc2a7322dda62cbcfa8b633b9966cba`
- `build-a/host.exe`: 353,792 bytes, SHA-256 `509b1a98f5af40ed078d3b966e20a3e169fbb6d6f286afb455138ff6d4364192`
- `build-b/host.exe`: 353,792 bytes, SHA-256 `ab4aa6123f6cdddc76e6a025d846f6e6ad2b256bb8dd0be7052c34ab0fb5b6c5`
- `build-a/host.obj`: 70,994 bytes, SHA-256 `2d354c6f8d14b571086b4d456c7e50d8d9e87640a76724c5221fa7c38e4c8124`
- `build-b/host.obj`: 70,994 bytes, SHA-256 `50eff42b1415e0fb4b2529d3208976fc34e95246c5b777e42f6336d80a719c8a`
- `build-a/host.map`: 321,069 bytes, SHA-256 `cbdf019f6fd8527c1e2af12ac6a12ee5ab135c89be8f5f6986d4ca2833f8f376`
- `build-b/host.map`: 321,069 bytes, SHA-256 `3b50ddce4b27961ac64f75dacb0319448e4e2904e090a14a0da9439b055e33a6`

Verify: build-a/build-b differ only at the COFF timestamp byte (byte 4) in the two object
files, the PE timestamp byte (byte 184) in `host.exe`, byte 4 of `host.obj`, and the map
timestamp text (3 differing bytes in `host.map`).

## Input audit

`input_audit_udm_public.json`: 3 source files (`src/UDisplayMgr.cpp`, `src/decls.h`,
`src/host.cpp`), 2,284 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0
number arrays, 0 inline assembly lines, 0 sequences found in the reference; 12 placeholder
marker lines (all comments: 3 in `decls.h`, 9 generated `host.cpp` stub comments), 183
empty bodies (external stub/class bodies and reviewed inline declarations; candidate
`UDisplayMgr.cpp` has 2 empty bodies: `ExamineGWorld` and `SetBitDepth`), 48
constant-returning bodies (all generated host stubs), and 10 string literals, all 10 in
the reference (`D:\Epsilon\Cross\UDisplayMgr.cpp`, `Belwe Bd BT`, `L Belwe Light`,
`Palatino`, two `Nil Pointer`, plus `D:\Epsilon\McAppToys.h`, `D:\Epsilon\McAppUI.h`,
`TEventHandler`, `TAdorner`).

## Exact ledger expectation

```
function 0x00532880 21 _$E150
function 0x005328b0 21 _$E153
function 0x005328e0 30 _$E156
function 0x00532910 44 _$E161
function 0x00532950 30 _$E159
function 0x00532980 21 _$E164
function 0x005329b0 23 _$E167
function 0x005329e0 72 ?CreateObject@TDisplayMgr@@SGPAVCObject@@XZ
function 0x00532a50 6 ?GetRuntimeClass@TDisplayMgr@@UBEPAUCRuntimeClass@@XZ
function 0x00532a70 57 ??0TDisplayMgr@@QAE@XZ
function 0x00532ac0 30 ??_GTDisplayMgr@@UAEPAXI@Z
function 0x00532af0 7 ??1TDisplayMgr@@UAE@XZ
function 0x00532b10 482 ?IDisplayMgr@TDisplayMgr@@UAEXXZ
function 0x00532d80 64 ?Free@TDisplayMgr@@UAEXXZ
function 0x00532dd0 87 ?MakeNewGWorld@TDisplayMgr@@UAEXAAPAUCGrafPort@@FABVCRect@@@Z
function 0x00532e50 1 ?ExamineGWorld@TDisplayMgr@@QAEXXZ
function 0x00532e70 30 ?RemoveGWorld@TDisplayMgr@@QAEXAAPAUCGrafPort@@@Z
function 0x00532ea0 79 ?InitializeWindowAndMBarSize@TDisplayMgr@@UAEXXZ
function 0x00532f10 50 ?AboutToLoseControl@TDisplayMgr@@UAEXD@Z
function 0x00532f60 28 ?CloseFloaters@TDisplayMgr@@UAEXXZ
function 0x00532f90 30 ?DismissTouchyFloaters@TDisplayMgr@@UAEXPAVTToolboxEvent@@@Z
function 0x00532fc0 96 ?ModalMessage@TDisplayMgr@@UAEXVCStr255@@ABVSimpleVPoint@@@Z
function 0x00533040 57 ?RegainControl@TDisplayMgr@@UAEXD@Z
function 0x00533090 3 ?SetBitDepth@TDisplayMgr@@UAEXD@Z
function 0x005330b0 57 ?SetMenuHeight@TDisplayMgr@@UAEXD@Z
function 0x00533100 407 ?UpdateTheGWorld@TDisplayMgr@@UAEXF@Z
function 0x00533310 37 ?SetHiliteColor@TDisplayMgr@@UAEXPAURGBColor@@@Z
function 0x00533350 141 ?CloseBooks@TDisplayMgr@@UAEXXZ
function 0x00533410 99 ?CreateObject@TColorFill@@SGPAVCObject@@XZ
function 0x005334a0 30 ??_GTColorFill@@UAEPAXI@Z
function 0x005334d0 7 ??1TColorFill@@UAE@XZ
function 0x005334f0 6 ?GetRuntimeClass@TColorFill@@UBEPAUCRuntimeClass@@XZ
function 0x00533510 30 ?Draw@TColorFill@@UAEXPAVTView@@ABVVRect@@@Z
function 0x00533540 107 ?CreateObject@TGWorldPeeker@@SGPAVCObject@@XZ
function 0x005335d0 30 ??_GTGWorldPeeker@@UAEPAXI@Z
function 0x00533600 5 ??1TGWorldPeeker@@UAE@XZ
function 0x00533620 6 ?GetRuntimeClass@TGWorldPeeker@@UBEPAUCRuntimeClass@@XZ
function 0x00533640 123 ?Draw@TGWorldPeeker@@UAEXABVVRect@@@Z
data 0x00700f38 24 ?classTDisplayMgr@TDisplayMgr@@2UCRuntimeClass@@B
data 0x00700f50 24 ?classTColorFill@TColorFill@@2UCRuntimeClass@@B
data 0x00700f68 24 ?classTGWorldPeeker@TGWorldPeeker@@2UCRuntimeClass@@B
data 0x00700f80 24 constants 1/64, 576, -1 (GTicks)
data 0x00700fb0 92 ??_7TDisplayMgr@@6B@
data 0x00701020 68 ??_7TColorFill@@6B@
data 0x00701078 420 ??_7TGWorldPeeker@@6B@
data 0x0074b914 13 ??_C@_0O@CFMP@TGWorldPeeker?$AA@
data 0x0074b924 11 ??_C@_0L@CIHE@TColorFill?$AA@
data 0x0074b934 12 ??_C@_0M@JLDI@TDisplayMgr?$AA@
data 0x0074b944 33 ??_C@_0CB@EHNE@D?3?2Epsilon?2Cross?2UDisplayMgr?4cpp@
data 0x0074b96c 9 ??_C@_08CKAB@Palatino?$AA@
data 0x0074b978 14 ??_C@_0O@DLHA@L?5Belwe?5Light?$AA@
```

No missing rows and no unresolved reconstruction mismatch: all 38 code rows match outside
relocations in the object, all 13 data rows are accounted for and equal outside relocation
masks (with the three vtables fully pointer-masked as expected), the 10 public BSS map
symbols and hidden file-scope BSS objects are present in the candidate source but are not
file-backed rows, and the only residuals are the expected host-link-dependent
pointer/call differences in the 36 non-raw-exact linked functions and the vtable rows that
have 0 unmasked bytes under the tool's mask rule.

## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added local link stand-in `void TEvent::Process() {}` to `src/host.cpp`.
  `src/UDisplayMgr.cpp` untouched (`TToolboxEvent` offsets unchanged).
- All 7 `_$E` labels shifted +1 (`_$E150→151`, `153→154`, `156→157`, `159→160`, `161→162`,
  `164→165`, `167→168`); `members.json` regenerated via `members.py`.
- Before → after (build-a / build-b identical modulo timestamps): object **38/38** exact
  outside relocations (1782/1782 B, 2 raw exact, 672 reloc B), linked **2/38** exact
  (4 B; 2/38 padded, 32 B), gaps **2/2** exact (32 B, 0 layout diffs), data **13/13**
  (10 exact outside relocs, 7 raw exact, 152/152 B, 616 reloc B); 0 object-field diffs and
  0 summary diffs against stored `udm-a.json`, 0 length changes.
- Input audit clean (`source_files=4`, 0 binary inputs, 0 byte/hex/number arrays, 0 inline
  asm, 0 reference sequences/bytes; the single new string literal not in the target binary
  is the `#include "tcommand.h"` header name in `decls.h`). Drift check `hunt_drift.py`
  OK ×2. Canonical evidence regenerated (`udm-{a,b}.json`, `-public.json`,
  `reports-udm-{a,b}/`, `input_audit_udm_{private,public}.json`).
