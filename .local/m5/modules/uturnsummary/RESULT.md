# UTurnSummary.obj module result (private)

Complete: all 16 code members match the pinned image outside relocation sites in the
compiler object (3,069/3,069 unmasked bytes equal; 492 relocation bytes; 1 raw-exact member
`CalculatePages`, 106 bytes), and all 6 file-backed data rows match (92/92 unmasked bytes
equal; 3 class records exact outside their 12 pointer-mask bytes each, 3 strings raw exact).
The 7th map data symbol, `?fSavedDate@TTurnSummaryPicture@@1JA`, is zero-initialised BSS
beyond the target's raw `.data` image; it is defined in the candidate but, under the
established BSS policy, is not a file-backed data row. The two clean builds agree apart
from COFF/PE/map timestamps. There are no unresolved object mismatches.

## File inventory

Module tree (`.local/m5/modules/uturnsummary/`):

- `src/decls.h` — private declarations for the game class hierarchy through `TView`,
  `TWindow`, `TControl`, `TPicture`, `TStaticText`, `TFloatWindow`, plus the unit's classes
  and stand-in external classes (`TTurnSummaryWindow`, `TTurnSummaryPicture`,
  `TTurnSummaryItem`, `TTurnSummaryItemList`/`TTurnSummaryListBase`,
  `TTurnSummaryInfoText`, `TTurnSummaryPager`/`TTurnSummaryPagerBase`) and the referenced
  globals/helpers (`gSimMgr`, `gNullChars`, `gTextColor`, `gSummaryGlobal`,
  `MakeTextStyle`, `FormatInt`, `FormatSummary`). The RGBColor default constructor is
  member-wise (four byte stores), matching the target's colour initialisation.
- `src/UTurnSummary.cpp` — candidate definitions in target code order: the three
  `IMPLEMENT_DYNCREATE` macros, `Close`, `Free`, `DoPostCreate`, `DoEvent`, `ShowTopic`,
  `ShowPage`, `CalculatePages`, `InitHeadline`, `ProcessHeadline`,
  `ITurnSummaryItem`, and the BSS definition `long TTurnSummaryPicture::fSavedDate;`.
- `src/host.cpp` — generated link driver (via `mkhost.py`) defining external base-class
  methods, base runtime-class records, stand-in globals/functions and `main`; contains no
  candidate `UTurnSummary.obj` code.
- `mkhost.py` — private host generator.
- `compile.sh`, `build.sh` — isolated `D:\uts\` staging (`/mnt/c/Temp/openimp2/src-d/uts/`),
  `D:\uts\tmp` temp, tags `uts-a` / `uts-b`, VC 5.0 SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2`
  and host link `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe UTurnSummary.obj
  host.obj nafxcw.lib winmm.lib user32.lib`.
- `members.py`, `members.json` — 22 rows: 16 function rows + 6 file-backed data rows.
- `build-a/`, `build-b/` — copies of the two final clean build output directories
  (`UTurnSummary.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/`):

- `modules/uturnsummary-a.json`, `modules/uturnsummary-a-public.json`
- `modules/uturnsummary-b.json`, `modules/uturnsummary-b-public.json`
- `modules/reports-uturnsummary-a/` (22 linked reports)
- `modules/reports-uturnsummary-b/` (22 linked reports)
- `input_audit_uturnsummary_private.json`,
  `input_audit_uturnsummary_public.json`

## Placement verification

- `units.py UTurnSummary.obj` reports shift `0xf2c0` with support 12/16 on listed entries
  (other votes `0x104f0:8`, `0x3720:8`), a nominal image `0x654150..0x6553ed`, 17 listed
  entries and 3,574 body bytes. That nominal span is explained by a constant map-to-image
  shift change inside the unit: the first 12 symbols land at shift `0xf2c0` and the last 4
  (`ProcessHeadline`, `CreateObject@Item`, `GetRuntimeClass@Item`, `ITurnSummaryItem`) at
  shift `0xf270` (80 bytes less: the target has 0x50 fewer bytes between `InitHeadline` and
  `ProcessHeadline` than the map build).
- Verified real code range: `0x00654150..0x006553ca`; all 16 map functions land on listed
  `functions.csv` entries with the sizes below, summing to **3,561 body bytes** (the extra
  13 bytes in units.py's 3,574 is the UUnit.obj static initializer at `0x006553e0`, included
  only because the last symbol was shifted by `0xf2c0`). No map code symbol is missing.
- The nine small functions at `0x006553e0..0x00655530` between this unit and
  `UUnit.obj::CreateObject@TUnit` (`0x00655560`) are UUnit.obj's static initializers: they
  write the UUnit BSS block `0x007661d0..0x00766280` used by
  `UUnit.obj::RecalculateArmyStereotype` (`0x00656d10`), whose object boundary and map order
  place them in UUnit. UTurnSummary.obj has no initializers or static wrappers (the
  candidate object emits none).
- Target code layout and sizes:
  - `0x00654150` 83 `?CreateObject@TTurnSummaryWindow@@SGPAVCObject@@XZ`
  - `0x006541d0` 6 `?GetRuntimeClass@TTurnSummaryWindow@@UBEPAUCRuntimeClass@@XZ`
  - `0x006541f0` 18 `?Close@TTurnSummaryWindow@@UAEXXZ`
  - `0x00654220` 179 `?CreateObject@TTurnSummaryPicture@@SGPAVCObject@@XZ`
  - `0x00654310` 6 `?GetRuntimeClass@TTurnSummaryPicture@@UBEPAUCRuntimeClass@@XZ`
  - `0x00654330` 88 `?Free@TTurnSummaryPicture@@UAEXXZ`
  - `0x006543b0` 842 `?DoPostCreate@TTurnSummaryPicture@@UAEXPAVTDocument@@@Z`
  - `0x006547e0` 144 `?DoEvent@TTurnSummaryPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z`
  - `0x006548a0` 482 `?ShowTopic@TTurnSummaryPicture@@UAEXF@Z`
  - `0x00654b10` 674 `?ShowPage@TTurnSummaryPicture@@UAEXF@Z`
  - `0x00654e70` 106 `?CalculatePages@TTurnSummaryPicture@@QAEXXZ`
  - `0x00654f00` 435 `?InitHeadline@TTurnSummaryPicture@@QAEXXZ`
  - `0x00655130` 309 `?ProcessHeadline@TTurnSummaryPicture@@IAEXAAVCStr255@@0@Z`
  - `0x006552c0` 141 `?CreateObject@TTurnSummaryItem@@SGPAVCObject@@XZ`
  - `0x00655380` 6 `?GetRuntimeClass@TTurnSummaryItem@@UBEPAUCRuntimeClass@@XZ`
  - `0x006553a0` 42 `?ITurnSummaryItem@TTurnSummaryItem@@QAEXABVCStr255@@0F@Z`
- Data rows (6 file-backed; all map symbols of UTurnSummary.obj's data segments
  accounted for):
  - `0x00716308` 24 `?classTTurnSummaryWindow@TTurnSummaryWindow@@2UCRuntimeClass@@B`
  - `0x00716320` 24 `?classTTurnSummaryPicture@TTurnSummaryPicture@@2UCRuntimeClass@@B`
  - `0x00716338` 24 `?classTTurnSummaryItem@TTurnSummaryItem@@2UCRuntimeClass@@B`
  - `0x00751a40` 17 `??_C@_0BB@DFGB@TTurnSummaryItem?$AA@`
  - `0x00751a54` 20 `??_C@_0BE@FCBH@TTurnSummaryPicture?$AA@`
  - `0x00751a6c` 19 `??_C@_0BD@FNJO@TTurnSummaryWindow?$AA@`
  - `?fSavedDate@TTurnSummaryPicture@@1JA` — BSS, zero-initialised beyond the file image
    (map symbol `UTurnSummary.obj` segment 3; defined in candidate source, not a data row).
- Class records: base pointers are `TFloatWindow` (`0x6f45a8`), `TPicture` (`0x6f4530`) and
  `TObject` (`0x747828`), sizes `0xa4`, `0xd8`, `0x10`, schema `0xffff`; class name strings
  are at their target addresses. The vtables (`??_7TTurnSummaryWindow`, `??_7TTurnSummaryPicture`
  in map `AmbitDoc.obj`, `??_7TTurnSummaryItem` in `UNewspaper.obj`) and the constructors/
  destructors attributed to those other objects are not UTurnSummary.obj members; the
  candidate reproduces the inlined construction shapes in the three CreateObject functions.

## Reconstructed source shapes

- `TTurnSummaryWindow : TFloatWindow` (`IMPLEMENT_DYNCREATE`): `Close` calls
  `TFloatWindow::Close()` then clears `gSummaryGlobal->field10_`. Size `0xa4`.
- `TTurnSummaryPicture : TPicture` (`IMPLEMENT_DYNCREATE`): layout after base `0x94` is
  `TStaticText *headlineView_` (`0x94`), `TTurnSummaryInfoText *infoView_` (`0x98`),
  `TStaticText *lineViews_[5]` (`0x9c..0xac`), `TView *clickViews_[5]` (`0xb0..0xc0`),
  `TPicture *topPicture_` (`0xc4`), `TTurnSummaryItemList *items_` (`0xc8`),
  `TTurnSummaryPager *pager_` (`0xcc`), `long currentKey_` (`0xd0`), `short currentPage_`
  (`0xd4`), `short pageCount_` (`0xd6`), total size `0xd8`. Its constructor initializer
  list reproduces the target's inlined scalar stores and 5x2 pointer-array zero loop.
  `Free` frees `items_` (slots 21/22 with the target's second null check), frees `pager_`
  (slots 12/14) and calls `TControl::Free`.
- `DoPostCreate` constructs `new TTurnSummaryItemList(10)` (TObject primary plus
  `TTurnSummaryListBase` member at +4 with only the TObject-derived vtable store), `new TTurnSummaryPager`
  (base constructor writes `0x4..0x14` zero stores in the target order, derived initializer
  writes `+0x18=10`, vtable last, size `0x1c`), builds a 5x2 table of `'hln0'..`/
  `'clk0'..` subviews with cursor id `0x425`, sets the `'clos'`, `'tpre'`, `'tnxt'` texts via
  `gSimMgr->GetString(0xdbb,0x12/0x11/..)` and two `MakeTextStyle(...,0x2b67,...)` calls,
  binds `'tpic'`, `'hdln'`, `'info'` and finishes with `TView::DoPostCreate(document)`.
- `DoEvent` is a switch on `sender->id_` (`'next'`, `'prev'`, `'clk0'..'clk6'`) inside
  `code == 0x14`, then calls `TControl::DoEvent`.
- `ShowTopic` validates `currentPage_`/topic key, fetches
  `items_->GetItem(currentPage_*5 + topic + 1)`, sets picture resource and headline/info
  texts from `GetHeadline`/`GetInfo`, calls `ForceRedraw` on the three views, applies
  `0x2b6d` to the previous and `0x2b69` to the new line view, and stores `currentKey_`.
- `ShowPage` validates page bounds, gets the pager start and `items_->Count() - page*5`,
  loops five rows (`CStr255(gNullChars)` temporary in the empty branch,
  `ProcessHeadline(item->GetHeadline(), text)` in the filled branch), applies row styles,
  stores `currentPage_`, and updates `'prev'`/`'tpre'` and `'next'`/`'tnxt'` with
  `ViewEnable`/`Show`/`ForceRedraw`.
- `CalculatePages` counts items, initialises the pager to 1, steps `pos` by 5 for
  `(count-1)/5` iterations with unsigned division, increments `pageCount_`, and calls
  `pager_->Reset()`. It is raw byte-exact (no relocations).
- `InitHeadline` builds the date header via `gSimMgr->GetDate()` (ternary `x<100 ? 2x+1500 :
  x+1600`), `GetString(0xdbb,0x55)` plus `FormatInt`/`FormatSummary`, and selects info
  strings `0x1c` (format with count), `0x1f` (count 1) or `0x1d` (count 0).
- `ProcessHeadline` copies headline to out, checks `short len > 50` and
  `strcmp(out, gNullChars)` through a bool local, copies `out.GetBuffer(0xff)` into a
  0xff-byte `memset` buffer, truncates at 47 with `memset` using `int n = len`, assigns
  `CStr255(buffer)` and appends the `"..."` dots string.
- `TTurnSummaryItem : TObject` (`IMPLEMENT_DYNCREATE`), size `0x10`, fields
  `CStr255 headline_` (+4), `CStr255 info_` (+8), `short page_` (+0xc), inline constructor
  initialises both strings from `gNullChars`; `ITurnSummaryItem` assigns both strings and
  stores `page_`.

## Member table (16 code rows, 6 data rows)

| # | symbol | target entry | size | object outside relocs / reloc sites | linked result |
|---|--------|--------------|------|-------------------------------------|---------------|
| 1 | `?CreateObject@TTurnSummaryWindow@@SGPAVCObject@@XZ` | `0x00654150` | 83 | 55/55, 7 | non-exact (host address bytes); first diff 3 |
| 2 | `?GetRuntimeClass@TTurnSummaryWindow@@UBEPAUCRuntimeClass@@XZ` | `0x006541d0` | 6 | 2/2, 1 | non-exact (address byte); first diff 1 |
| 3 | `?Close@TTurnSummaryWindow@@UAEXXZ` | `0x006541f0` | 18 | 10/10, 2 | non-exact (call/data address bytes); first diff 1 |
| 4 | `?CreateObject@TTurnSummaryPicture@@SGPAVCObject@@XZ` | `0x00654220` | 179 | 147/147, 8 | non-exact (host address bytes); first diff 3 |
| 5 | `?GetRuntimeClass@TTurnSummaryPicture@@UBEPAUCRuntimeClass@@XZ` | `0x00654310` | 6 | 2/2, 1 | non-exact (address byte); first diff 1 |
| 6 | `?Free@TTurnSummaryPicture@@UAEXXZ` | `0x00654330` | 88 | 84/84, 1 | non-exact (host call address); first diff 82 |
| 7 | `?DoPostCreate@TTurnSummaryPicture@@UAEXPAVTDocument@@@Z` | `0x006543b0` | 842 | 754/754, 22 | non-exact (host address bytes); first diff 3 |
| 8 | `?DoEvent@TTurnSummaryPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x006547e0` | 144 | 136/136, 2 | non-exact (host call address); first diff 74 |
| 9 | `?ShowTopic@TTurnSummaryPicture@@UAEXF@Z` | `0x006548a0` | 482 | 434/434, 12 | non-exact (host address bytes); first diff 3 |
| 10 | `?ShowPage@TTurnSummaryPicture@@UAEXF@Z` | `0x00654b10` | 674 | 614/614, 15 | non-exact (host address bytes); first diff 9 |
| 11 | `?CalculatePages@TTurnSummaryPicture@@QAEXXZ` | `0x00654e70` | 106 | 106/106, 0 | **exact linked** 106 bytes |
| 12 | `?InitHeadline@TTurnSummaryPicture@@QAEXXZ` | `0x00654f00` | 435 | 347/347, 22 | non-exact (host address bytes); first diff 3 |
| 13 | `?ProcessHeadline@TTurnSummaryPicture@@IAEXAAVCStr255@@0@Z` | `0x00655130` | 309 | 249/249, 15 | non-exact (host address bytes); first diff 9 |
| 14 | `?CreateObject@TTurnSummaryItem@@SGPAVCObject@@XZ` | `0x006552c0` | 141 | 93/93, 12 | non-exact (host address bytes); first diff 3 |
| 15 | `?GetRuntimeClass@TTurnSummaryItem@@UBEPAUCRuntimeClass@@XZ` | `0x00655380` | 6 | 2/2, 1 | non-exact (address byte); first diff 1 |
| 16 | `?ITurnSummaryItem@TTurnSummaryItem@@QAEXABVCStr255@@0F@Z` | `0x006553a0` | 42 | 34/34, 2 | non-exact (host address bytes); first diff 12 |
| D1 | `?classTTurnSummaryWindow@TTurnSummaryWindow@@2UCRuntimeClass@@B` | `0x00716308` | 24 | data | exact outside 12 masked pointer bytes (12/12) |
| D2 | `?classTTurnSummaryPicture@TTurnSummaryPicture@@2UCRuntimeClass@@B` | `0x00716320` | 24 | data | exact outside 12 masked pointer bytes (12/12) |
| D3 | `?classTTurnSummaryItem@TTurnSummaryItem@@2UCRuntimeClass@@B` | `0x00716338` | 24 | data | exact outside 12 masked pointer bytes (12/12) |
| D4 | `??_C@_0BB@DFGB@TTurnSummaryItem?$AA@` | `0x00751a40` | 17 | data | **raw exact** 17 bytes |
| D5 | `??_C@_0BE@FCBH@TTurnSummaryPicture?$AA@` | `0x00751a54` | 20 | data | **raw exact** 20 bytes |
| D6 | `??_C@_0BD@FNJO@TTurnSummaryWindow?$AA@` | `0x00751a6c` | 19 | data | **raw exact** 19 bytes |
| D7 | `?fSavedDate@TTurnSummaryPicture@@1JA` | BSS | 4 | data | BSS beyond file image; defined in candidate, not a member row |

Object comparison: 16/16 functions compared, 16/16 exact outside relocation sites,
1 raw exact (`CalculatePages`, 106 bytes), 0 missing, 3,069 unmasked bytes equal out of
3,069, 492 relocation bytes. Gaps: 1 compared (after `CalculatePages`, 32 bytes) exact,
0 layout differences. Linked comparison: 1/16 raw exact (`CalculatePages`, 106 bytes,
112 bytes with padding), 0 missing; all other linked code contains host-link address/call
bytes and is non-exact at linked addresses (the object comparison is the meaningful source
equality measure). Data: 6/6 objects compared, 92/92 unmasked bytes equal, 3 raw exact
(strings), 6 exact outside relocation masks, 36 masked pointer bytes, 0 missing.

## module_evidence summary (builds a and b identical apart from timestamps)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest:
  `4e8a0b9e862a8c8283918382fb116c3b8715969c1bac36e2bf990459896ba7d3`
- Object (functions): 16 functions, compared 16/16, missing 0, raw_exact 1,
  exact_outside_relocations 16/16, bytes_compared 3,069, bytes_equal 3,069,
  relocation_bytes 492.
- Linked (functions): compared 16/16, missing 0, exact 1/16 (`CalculatePages`, 106 bytes;
  exact with padding 1, 112 bytes).
- Gaps: compared 1/1, exact 1/1, exact_bytes 32, layout_differences 0.
- Data: 6 objects, missing 0, bytes_compared 92, bytes_equal 92, exact 3,
  exact_outside_relocations 6, relocation_bytes 36.
- Identity/digests: build a object
  `4b36675617c5805ba110c61f14578f193841da55eba7002774e6811c3edf19b0`, build/image
  `d7aa3032e6451dfc3b6af5f4b5d864b869277e1d9a48c08408b59f9f042ca632`; build b object
  `03a2bc751b21708e24b3c1b828b37d0d3c4e97f42f70144c3a5e2bb0db787a56`, build/image
  `09804da0beed0168683688558d6f37feb5cb638acf30902a593577b5a8105ac7`. Both builds have
  identical summary JSON.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, 4 seconds apart, into clean `uts-a` / `uts-b`
output directories and copied to `build-a` / `build-b`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `UTurnSummary.obj` | 41,072 | `4b36675617c5805ba110c61f14578f193841da55eba7002774e6811c3edf19b0` | `03a2bc751b21708e24b3c1b828b37d0d3c4e97f42f70144c3a5e2bb0db787a56` |
| `host.obj` | 92,467 | `6d702993fdf19a7627b500937779bf9c249502a632c70142ea77b633b3b7f8f1` | `f322264f8abb160c9148522204039c8ac033572346059c699524dcc76f153b77` |
| `host.exe` | 352,256 | `d7aa3032e6451dfc3b6af5f4b5d864b869277e1d9a48c08408b59f9f042ca632` | `09804da0beed0168683688558d6f37feb5cb638acf30902a593577b5a8105ac7` |
| `host.map` | 318,201 | `b5d9a3d14965f25dc6dd5513799ed412fcbdeb710c76e4aac2484229e4be1cd9` | `55a496d1948a984b6e5645688e4f6c1131d783e355775731f2e1ffd6b1070e94` |
| `cl.log` | 18 | `9afbc7cd708808ee5bbb5dcdb6c35d6aaf1f799cbd661ccc484797c57c556923` | same |
| `cl3.log` | 10 | `a29b6abf7b175861abf2f8794b2f14a4b6be78cc94b7721f487517dcaa6f9f69` | same |
| `link.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | same |

Byte comparison: `UTurnSummary.obj` and `host.obj` differ only at byte 4 (COFF
timestamp); `host.exe` differs only at byte 184 (PE timestamp); `host.map` differs only at
offsets 29, 30, 50, 51 (timestamp text). All code, relocations, symbols and summaries agree.

## Input audit

Public summary (`input_audit_uturnsummary_public.json`): 3 source files, 2,577 lines,
0 binary inputs, 0 placeholder marker lines, 0 byte arrays, 0 hex string literals,
0 number arrays, 0 inline assembly lines, 0 sequences/bytes found in the reference,
7 string literals (all 7 in the reference). Per-file private listing:

- `src/UTurnSummary.cpp`: 225 lines, 0 markers, 0 empty bodies, 0 constant returns,
  0 arrays/hex/inline asm/strings.
- `src/decls.h`: 1,287 lines, 0 markers, 34 empty inline bodies, 0 constant returns,
  2 string literals (`D:\Epsilon\McAppToys.h`, `D:\Epsilon\McAppUI.h`, both in the
  reference).
- `src/host.cpp`: 1,065 lines, 0 markers, 184 empty bodies, 47 constant-return bodies,
  5 string literals (`TEventHandler`, `TControl`, `TPicture`, `TStaticText`,
  `TFloatWindow`; all in the reference). All empty/constant bodies are link-driver stubs
  in `host.cpp` and reviewed inline bodies in `decls.h`, not candidate UTurnSummary code.

## Ledger expectation

Expected coverage rows (16 functions + 6 data rows; `fSavedDate` BSS is not a file-backed
row):

```
function 0x00654150 83   ?CreateObject@TTurnSummaryWindow@@SGPAVCObject@@XZ
function 0x006541d0 6    ?GetRuntimeClass@TTurnSummaryWindow@@UBEPAUCRuntimeClass@@XZ
function 0x006541f0 18   ?Close@TTurnSummaryWindow@@UAEXXZ
function 0x00654220 179  ?CreateObject@TTurnSummaryPicture@@SGPAVCObject@@XZ
function 0x00654310 6    ?GetRuntimeClass@TTurnSummaryPicture@@UBEPAUCRuntimeClass@@XZ
function 0x00654330 88   ?Free@TTurnSummaryPicture@@UAEXXZ
function 0x006543b0 842  ?DoPostCreate@TTurnSummaryPicture@@UAEXPAVTDocument@@@Z
function 0x006547e0 144  ?DoEvent@TTurnSummaryPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
function 0x006548a0 482  ?ShowTopic@TTurnSummaryPicture@@UAEXF@Z
function 0x00654b10 674  ?ShowPage@TTurnSummaryPicture@@UAEXF@Z
function 0x00654e70 106  ?CalculatePages@TTurnSummaryPicture@@QAEXXZ
function 0x00654f00 435  ?InitHeadline@TTurnSummaryPicture@@QAEXXZ
function 0x00655130 309  ?ProcessHeadline@TTurnSummaryPicture@@IAEXAAVCStr255@@0@Z
function 0x006552c0 141  ?CreateObject@TTurnSummaryItem@@SGPAVCObject@@XZ
function 0x00655380 6    ?GetRuntimeClass@TTurnSummaryItem@@UBEPAUCRuntimeClass@@XZ
function 0x006553a0 42   ?ITurnSummaryItem@TTurnSummaryItem@@QAEXABVCStr255@@0F@Z
data     0x00716308 24   ?classTTurnSummaryWindow@TTurnSummaryWindow@@2UCRuntimeClass@@B
data     0x00716320 24   ?classTTurnSummaryPicture@TTurnSummaryPicture@@2UCRuntimeClass@@B
data     0x00716338 24   ?classTTurnSummaryItem@TTurnSummaryItem@@2UCRuntimeClass@@B
data     0x00751a40 17   ??_C@_0BB@DFGB@TTurnSummaryItem?$AA@
data     0x00751a54 20   ??_C@_0BE@FCBH@TTurnSummaryPicture?$AA@
data     0x00751a6c 19   ??_C@_0BD@FNJO@TTurnSummaryWindow?$AA@
```

Expected status: **complete**. All 16 code rows are exact outside relocation sites in the
object; `CalculatePages` is raw exact and linked raw exact (with 6 bytes of NOP padding,
112 bytes); all 6 file-backed data rows are exact outside relocation masks (class records)
or raw exact (strings). The only linked non-exact rows are the expected host-relocation
cases (15/16 code rows contain test-host address/call bytes), the same as the project
precedents. No unresolved source mismatches remain.

## Unresolved mismatches

None in the object or file-backed data. Residual notes only: (1) 15/16 linked code rows
are non-exact at host-link addresses by construction; (2) class-record pointer fields
(constructor/base pointers, 12 bytes per record) are relocation-masked; (3) the map's
seventh data symbol `fSavedDate` is BSS with no target file bytes, so it is defined in the
candidate but not a data row; (4) vtables/constructors/destructors of these classes are
attributed to `AmbitDoc.obj`/`UNewspaper.obj` in the map, not to UTurnSummary.obj, so they
are outside this unit's member scope.

## Round r1 (2027-01-01) — verification only, NO-OP (full-decode premise incorrect)

A decode lane was dispatched with the premise "only 1 of 16 code members exact outside
relocation sites; ~15 members unreconstructed or partial". **That premise is false** — it
conflates the LINKED raw-exact count (`linked.exact` = 1/16, equality including
relocation bytes) with the OBJECT exact-outside-masks count. The module's true state:

- **Object: 16/16 code members exact outside relocation sites** (3,069/3,069 unmasked
  bytes equal; 492 relocation bytes) — canonical evidence `uturnsummary-{a,b}.json`,
  A==B summaries.
- **Post-F8 global re-audit (2027-01-01) independently confirms 16/16** under the
  current tool: `current_measure` 16, `honest_rule` 16, `diffs_vs_stored_now` empty
  (`.local/evidence/post-f8-audit/summary.json`, prefix `uturnsummary`).
- All 6 data rows exact outside relocation masks; 3 strings raw exact; `CalculatePages`
  raw exact AND linked raw exact (106 bytes).
- The 15 linked-non-exact rows differ ONLY at host-link absolute address/call bytes
  (first_difference 1/3/9/12/74/82; differing_bytes 3–58), the documented
  ledger-accepted precedent for this module (see "Unresolved mismatches" note 1). Those
  bytes are produced by the test host's link address map, not by the member
  reconstruction; no source decode can change them.

Verification performed (no source edits): src snapshot `/tmp/opencode/uturnsummary/snap-0`;
source hashes before/after identical (`6152bd94…` cpp, `33fb7390…` decls.h, `6c129339…`
host.cpp); drift check `hunt_drift.py … UTurnSummary.obj uts-drift-rv1` (throwaway tag)
= **OK** — current source compiles code-identical to canonical `build-a/UTurnSummary.obj`.

Verdict per member: **no open members; nothing to decode; 0 edits; 0 byte changes; no
regression risk taken.** Re-decoding exact members would be pure regression risk against
§4/§5 for guaranteed zero gain on all three numbers. WALL RECORDED: this module's only
conceivable future work is host-address matching (making the test host reproduce the
target's address map so linked raw-exact rises above 1/16) — a host-engineering decision
at owner level, not a decode lane, and not needed for the ledger. Evidence NOT
regenerated (no accepted changes; stored evidence current per post-F8 audit).
## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`) and
  replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"`. `src/UTurnSummary.cpp` and `src/host.cpp` untouched
  (no field renames or link stubs needed).
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp): object **16/16** exact outside relocations (**3069/3069** B, 1 raw exact, 492 reloc B), linked **1/16** exact (**106** B; **1/16** padded, **112** B), gaps **1/1** exact (32 B, 0 layout diffs), data **6/6** exact outside relocs (3 raw exact, 92/92 B, 36 reloc B);
  0 object-field diffs, 0 linked/data diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline (56 `.text` sections, 4712 B identical).
- Input audit regenerated (`source_files=4`, `source_lines=2653`, `binary_inputs=0`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=7/8` in reference — only `#include "tcommand.h"` new; `empty_bodies` 218→219). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`uturnsummary-{a,b}.json`, `-public.json`, `reports-uturnsummary-{a,b}/`, `input_audit_uturnsummary_{private,public}.json`).
- Canonical digests (`uturnsummary-{a,b}-public.json`): `identity.module` `4e8a0b9e862a8c8283918382fb116c3b8715969c1bac36e2bf990459896ba7d3` (unchanged);
  `build-a` object `645121b85aba12c141335f0d0071aaae4119f3ef8ad82d5ed4ca884386647bfa`, exe `b48569e78f855f25d30a749833cbb8d8ff640d4fd7d09f16dfaa4461c2f085c8`;
  `build-b` object `1834cb3c6fa5c48b5403ac5c41ef2063e348b315ea3dac3d4fa8cc5d8b862032`, exe `4b22ad8b7e4054b1f09a324c554042f3dbcccf4600b53935e32c71c34503e026`.
