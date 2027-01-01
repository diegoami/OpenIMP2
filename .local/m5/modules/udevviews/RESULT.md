# UDevViews.obj module result (private, complete)

Complete reconstruction: all 19 unique code members (17 listed entries plus the two
5-byte destructor tail-jump stubs) reproduce the pinned image outside relocation sites
exactly in the compiler object: 19/19 `exact_outside_relocations`, 3,059/3,059
unmasked bytes equal, 776 relocation bytes, 0 missing members. All 9 data rows match
their target layouts/values outside relocation masks: 85/85 unmasked bytes equal;
the three runtime-class records match outside 12 masked pointer bytes each, the three
length strings are raw exact, and the 452-, 52- and 460-byte vtables have their full
slot layouts with all bytes relocation-masked in the linked test host.

## Placement verification

- Map placement: `units.py UDevViews.obj` reports shift `0x6ff0` (28,656),
  support 19/22 map rows on listed entries, 22 code symbols (12 public, 10 COMDAT,
  3 `??_E`/`??_G` alias pairs), 9 data symbols, 17 listed entries, 3,825 B bodies.
- Real target code range: `0x00520690..0x00521a81` (neighbors: previous object ends
  before `0x00520690`; next UDiplomacyMgr code starts after `0x00521a81`).
- Boundaries verified per entry (run4 `functions.csv` sizes plus relocation sites and
  map order):
  - `0x00520690` 92 `?CreateObject@TDevelopmentRoster@@SGPAVCObject@@XZ`
  - `0x00520710` 30 `??_GTDevelopmentRoster@@UAEPAXI@Z` (alias `??_E` at same entry)
  - `0x00520740` 5 `??1TDevelopmentRoster@@UAE@XZ` (5-byte tail jump to TView destructor; not in run4 entries)
  - `0x00520760` 6 `?GetRuntimeClass@TDevelopmentRoster@@UBEPAUCRuntimeClass@@XZ`
  - `0x00520780` 728 `?IDevelopmentRoster@TDevelopmentRoster@@UAEXPAVTView@@AAVSimpleVPoint@@1@Z`
  - `0x00520b20` 30 `??_GTDevRosterLine@@UAEPAXI@Z` (alias `??_E` at same entry)
  - `0x00520b50` 7 `??1TDevRosterLine@@UAE@XZ`
  - `0x00520b70` 93 `?CreateObject@TDevRosterLine@@SGPAVCObject@@XZ`
  - `0x00520bf0` 6 `?GetRuntimeClass@TDevRosterLine@@UBEPAUCRuntimeClass@@XZ`
  - `0x00520c10` 43 `?IDevRosterLine@TDevRosterLine@@UAEXFFAAVSimpleVPoint@@JJ@Z`
  - `0x00520c50` 651 `?InstallViews@TDevRosterLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z`
  - `0x00520f90` 1 `?Hilite@TDevRosterView@@UAEXXZ`
  - `0x00520fb0` 30 `??_ETDevRosterView@@UAEPAXI@Z` / `??_G...` alias
  - `0x00520fe0` 5 `??1TDevRosterView@@UAE@XZ` (5-byte tail jump; not in run4 entries)
  - `0x00521000` 105 `?CreateObject@TDevRosterView@@SGPAVCObject@@XZ`
  - `0x00521090` 6 `?GetRuntimeClass@TDevRosterView@@UBEPAUCRuntimeClass@@XZ`
  - `0x005210b0` 834 `?IDevRosterView@TDevRosterView@@QAEXPAVTView@@ABVSimpleVPoint@@1JJD@Z`
  - `0x005214e0` 1050 `?Draw@TDevRosterView@@UAEXABVVRect@@@Z`
  - `0x00521a10` 113 `?DoEvent@TDevRosterView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z`
- Note on DoEvent: the January map symbol is at `0x0051aa30` (+`0x6ff0` =
  `0x00521a20`, 16 bytes into the target function); the real target entry is
  `0x00521a10` (run4 entry, size 113, ending at `0x00521a81`). All other mapped
  code symbols land on their run4 entries at `0x6ff0`.
- Map code symbols = 17 listed entries + 2 unlisted 5-byte destructor stubs
  (19 unique addresses; 22 map rows including 3 COMDAT aliases).
- Target data addresses (map data shifts determined from references/RTTI):
  - runtime-class records: `0x006ff250`, `0x006ff268`, `0x006ff280`
  - vtables: `0x006ff2c8`, `0x006ff4e8`, `0x006ff528`
  - name strings: `0x0074b6c4` (`TDevRosterView`, 15 B), `0x0074b6d8`
    (`TDevRosterLine`, 15 B), `0x0074b6ec` (`TDevelopmentRoster`, 19 B)

## File inventory

Module tree (`.local/m5/modules/udevviews/`):

- `src/decls.h` — private declarations for the game class hierarchy used by this
  unit (TObject/TEventHandler/TView/TControl/TLineData/TPageView, TPicture/
  TNoHilitePicture/TColorKeyPicture/TUpDownPictureButton/TGWorldPartView, TMapMgr,
  TViewMgr, TGreatPower, CLongintIterator, TBook, CStr255/VRect/SimpleVPoint) and the
  referenced globals/helpers. It restores the class layouts, vtable slot order and
  inline constructor/member shapes (including the zero-initialising `VRect` default
  constructor and `TGWorldPartView` member order) that make the object code and
  vtables match the pinned image.
- `src/UDevViews.cpp` — all 19 code definitions:
  - `TDevelopmentRoster`: inline constructor (`field88_ = -1`), `IDevelopmentRoster`
    (IView/DoPostCreate, gSimMgr player -> gGreatPowers list -> CLongintIterator loop
    building main/sub/empty `TDevRosterLine` rows and updating the page view, then
    `pageLines_ = 2`, `CalculatePageStarts`, `ShowPage(1)` and `TBook::ShowPage`).
  - `TDevRosterLine`: inline constructor, `IDevRosterLine` (calls `ILineData` then
    stores the two longs), `InstallViews` (creates `TDevRosterView`, optional
    `TGWorldPartView` with centred/located bounds and `TColorKeyPicture`, setting
    ids/cursor/styles/info-bar behavior).
  - `TDevRosterView`: inline constructor, `IDevRosterView` (creates the button
    view in both minor/subline and province-header branches, with `FormatSummary` /
    `FormatInt` / `StringWidth` centring), `Draw` (minor vs province-header draw
    paths and extra strings), `DoEvent` (handles `'ntca'`/`'mooz'` sender ids and
    forwards to `TControl::DoEvent`), empty `Hilite`.
- `src/host.cpp` — link driver defining external base-class methods/records, stubs
  for external helpers/globals and `main`; contains no `UDevViews` code.
- `compile.sh`, `build.sh` — isolated `D:\udv` staging (`D:\udv\tmp` temp), VC 5.0
  SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2`, host link
  `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe UDevViews.obj host.obj
  nafxcw.lib winmm.lib user32.lib`, tags `udv-a` / `udv-b`.
- `mkhost.py` — private generator used to produce `src/host.cpp` from `decls.h`.
- `members.py`, `members.json` — 28 rows: 19 code rows (including separate `??1`
  rows and canonical `??_G` rows for the alias pairs) and 9 data rows.
- `build-a/`, `build-b/` — copies of the two final clean build output directories
  (`UDevViews.obj`, `cl.log`, `cl3.log`, `host.exe`, `host.map`, `host.obj`,
  `link.log`).

Evidence (`.local/evidence/modules/`):

- `udevviews-a.json`, `udevviews-a-public.json`
- `udevviews-b.json`, `udevviews-b-public.json`
- `reports-udevviews-a/`, `reports-udevviews-b/` (28 linked reports each)
- `input_audit_udevviews_private.json`, `input_audit_udevviews_public.json`

## Member table (19 code rows, 9 data rows)

| # | symbol | target entry | size | object outside relocs / reloc sites | linked result |
|---|--------|--------------|------|-------------------------------------|---------------|
| 1 | `?CreateObject@TDevelopmentRoster@@SGPAVCObject@@XZ` | `0x00520690` | 92 | 64/64, 7 | non-exact (address bytes); first diff 3 |
| 2 | `??_GTDevelopmentRoster@@UAEPAXI@Z` | `0x00520710` | 30 | 22/22, 2 | non-exact; first diff 4 |
| 3 | `??1TDevelopmentRoster@@UAE@XZ` | `0x00520740` | 5 | 1/1, 1 | non-exact; first diff 1 |
| 4 | `?GetRuntimeClass@TDevelopmentRoster@@UBEPAUCRuntimeClass@@XZ` | `0x00520760` | 6 | 2/2, 1 | non-exact; first diff 1 |
| 5 | `?IDevelopmentRoster@TDevelopmentRoster@@UAEXPAVTView@@AAVSimpleVPoint@@1@Z` | `0x00520780` | 728 | 620/620, 27 | non-exact; first diff 3 |
| 6 | `??_GTDevRosterLine@@UAEPAXI@Z` | `0x00520b20` | 30 | 22/22, 2 | non-exact; first diff 4 |
| 7 | `??1TDevRosterLine@@UAE@XZ` | `0x00520b50` | 7 | 3/3, 1 | non-exact; first diff 2 |
| 8 | `?CreateObject@TDevRosterLine@@SGPAVCObject@@XZ` | `0x00520b70` | 93 | 65/65, 7 | non-exact; first diff 3 |
| 9 | `?GetRuntimeClass@TDevRosterLine@@UBEPAUCRuntimeClass@@XZ` | `0x00520bf0` | 6 | 2/2, 1 | non-exact; first diff 1 |
| 10 | `?IDevRosterLine@TDevRosterLine@@UAEXFFAAVSimpleVPoint@@JJ@Z` | `0x00520c10` | 43 | 39/39, 1 | non-exact; first diff 21 |
| 11 | `?InstallViews@TDevRosterLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | `0x00520c50` | 651 | 567/567, 21 | non-exact; first diff 3 |
| 12 | `?Hilite@TDevRosterView@@UAEXXZ` | `0x00520f90` | 1 | 1/1, 0 | **exact linked** 1 byte |
| 13 | `??_GTDevRosterView@@UAEPAXI@Z` | `0x00520fb0` | 30 | 22/22, 2 | non-exact; first diff 4 |
| 14 | `??1TDevRosterView@@UAE@XZ` | `0x00520fe0` | 5 | 1/1, 1 | non-exact; first diff 1 |
| 15 | `?CreateObject@TDevRosterView@@SGPAVCObject@@XZ` | `0x00521000` | 105 | 77/77, 7 | non-exact; first diff 3 |
| 16 | `?GetRuntimeClass@TDevRosterView@@UBEPAUCRuntimeClass@@XZ` | `0x00521090` | 6 | 2/2, 1 | non-exact; first diff 1 |
| 17 | `?IDevRosterView@TDevRosterView@@QAEXPAVTView@@ABVSimpleVPoint@@1JJD@Z` | `0x005210b0` | 834 | 670/670, 41 | non-exact; first diff 3 |
| 18 | `?Draw@TDevRosterView@@UAEXABVVRect@@@Z` | `0x005214e0` | 1050 | 774/774, 69 | non-exact; first diff 9 |
| 19 | `?DoEvent@TDevRosterView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x00521a10` | 113 | 105/105, 2 | non-exact; first diff 43 |
| D1 | `?classTDevelopmentRoster@TDevelopmentRoster@@2UCRuntimeClass@@B` | `0x006ff250` | 24 | data | exact outside 12 masked pointer bytes |
| D2 | `?classTDevRosterLine@TDevRosterLine@@2UCRuntimeClass@@B` | `0x006ff268` | 24 | data | exact outside 12 masked pointer bytes |
| D3 | `?classTDevRosterView@TDevRosterView@@2UCRuntimeClass@@B` | `0x006ff280` | 24 | data | exact outside 12 masked pointer bytes |
| D4 | `??_7TDevelopmentRoster@@6B@` | `0x006ff2c8` | 452 | data | 113 slots, all 452 bytes relocation-masked |
| D5 | `??_7TDevRosterLine@@6B@` | `0x006ff4e8` | 52 | data | 13 slots, all 52 bytes relocation-masked |
| D6 | `??_7TDevRosterView@@6B@` | `0x006ff528` | 460 | data | 115 slots, all 460 bytes relocation-masked |
| D7 | `??_C@_0P@OAAB@TDevRosterView?$AA@` | `0x0074b6c4` | 15 | data | exact 15/15 |
| D8 | `??_C@_0P@KHOB@TDevRosterLine?$AA@` | `0x0074b6d8` | 15 | data | exact 15/15 |
| D9 | `??_C@_0BD@EENK@TDevelopmentRoster?$AA@` | `0x0074b6ec` | 19 | data | exact 19/19 |

### Data layouts verified

- `classTDevelopmentRoster` (`0x006ff250`, 24 B): name `"TDevelopmentRoster"`,
  object size `0x8c`, schema `0xffff`, create pointer, base record `TPageView`
  (`0x709900`), extra 0.
- `classTDevRosterLine` (`0x006ff268`, 24 B): name `"TDevRosterLine"`, object size
  `0x1c`, schema `0xffff`, create pointer, base record `TLineData` (`0x7098b8`),
  extra 0.
- `classTDevRosterView` (`0x006ff280`, 24 B): name `"TDevRosterView"`, object size
  `0x94`, schema `0xffff`, create pointer, base record `TControl` (`0x6f44d0`),
  extra 0.
- `TDevelopmentRoster` vtable: 113 slots (0..112), `IDevelopmentRoster` at slot 112;
  inherited TPageView slots 105..111 (`AddLine`, `GetLineData`, `AddHeader`,
  `RemoveViews`, `CalculatePageStarts`, `ShowPage`, `Clear`) and TView/TControl/
  TEventHandler/TObject base slots.
- `TDevRosterLine` vtable: 13 slots (0..12), `InstallViews` slot 10,
  `IDevRosterLine` slot 12 (inherited `TLineData` `RemoveViews` slot 11).
- `TDevRosterView` vtable: 115 slots (0..114), `DoEvent` slot 15, `Draw` slot 69,
  `Hilite` slot 114, TControl slots 105..113 inherited.

## Evidence summary (`module_evidence.py --pad 16`)

Both builds have identical counts; target SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (4,024,320 B).

- Object (functions): 19 functions, compared 19, missing 0, raw exact 1,
  exact outside relocations **19/19**, bytes compared 3,059, bytes equal 3,059,
  relocation bytes 776.
- Linked (functions): compared 19, missing 0, exact 1 (`Hilite`, 1 byte),
  exact_with_padding 1 (16 bytes), 0 missing. All other linked rows contain host
  address/call bytes (non-exact; first differences listed in the member table).
- Data: 9 objects, missing 0, bytes compared 85, bytes equal 85, raw exact 3
  (strings), exact outside relocations 6 (3 records + 3 strings), relocation bytes
  1,000. The three vtables have every byte relocation-masked in the linked host, so
  `check_function` reports `exact_outside_masks = false` with 0 unmasked bytes; their
  slot layouts are accounted for above.
- Gaps: compared 0, exact 0, layout_differences 1 (gap after `Hilite` — build link
  layout differs because the linked map places the next symbol before it).

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, tags `udv-a` and `udv-b` at least 3
seconds apart, in isolated `D:\udv` staging (`D:\udv\tmp`), into clean output
directories and copied to `build-a/` and `build-b/`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `UDevViews.obj` | 33,047 | `f908088e58d93ed4215ced4f9f5d4300a8457ffc4828e27a3cc224a49260d287` | `c478a221099607cc90843792811657d8db9d58e4edd05215e634a590e7d1ac1d` |
| `host.obj` | 90,644 | `4dc31556e75f237ff226f4f35c8b57bc242aa962661dc1d41940ec8b6e284975` | `47f35dc1b27092dfe5237f73bc08702a0520d01d0ffd0739c81faa16d354002c` |
| `host.exe` | 350,720 | `e2b368403c3b24899cfcb2a03031d7924647bb14b021aa5f1bd21a3973a558e6` | `7d1aee93c544908801e773b8f96a4144edbf57c6db9dbe6f35e34c58e40c6668` |
| `host.map` | 313,336 | `dec5e53781eca53a6f9af0a8616d92815fc2a2d6086ad06a73f94080c25d7601` | `86d01aa126213c675ac515b92f4a5a2c62aea3e3b405ea8e340a14b9c500a4f7` |

Byte comparison: `UDevViews.obj` and `host.obj` differ only at byte 4 (COFF
timestamp); `host.exe` differs only at byte 184 (PE timestamp); `host.map` differs
only at offsets 29, 30, 48, 50, 51 (timestamp text); `cl.log`, `cl3.log`, `link.log`
are identical between builds. All code, relocations, symbols and summaries agree.

Module identity digest (same both): `a7b43de5aea9ab2bfb3948799dfd6019bae9ded1c62aafa3fd59b2524b423e4a`.
Build-a identity object `f908088e58d93ed4215ced4f9f5d4300a8457ffc4828e27a3cc224a49260d287`,
build/image `e2b368403c3b24899cfcb2a03031d7924647bb14b021aa5f1bd21a3973a558e6`;
build-b identity object `c478a221099607cc90843792811657d8db9d58e4edd05215e634a590e7d1ac1d`,
build/image `7d1aee93c544908801e773b8f96a4144edbf57c6db9dbe6f35e34c58e40c6668`.

## Input audit

`tools/input_audit.py` over `.local/m5/modules/udevviews/src` with the pinned target
searched for copied bytes/strings: 3 source files, 2,193 lines, 0 binary inputs,
14 placeholder marker lines, 161 empty bodies, 43 constant-return bodies, 0 byte
arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines,
0 sequences/bytes found in the reference, 11 string literals (9 class-name strings
in host.cpp plus 2 header-path strings in decls.h, all in the reference;
`UDevViews.cpp` itself has 0 literals). The marker lines
are the declaration/host stand-in comments inherited from the shared template plus
the generated host comments; `UDevViews.cpp` has 0 placeholder markers. Per-file
private listing:

- `src/UDevViews.cpp`: 199 lines, 0 markers, 1 empty body (`Hilite`, whose target
  body is a single `ret` byte), 0 constant returns, 0 strings.
- `src/decls.h`: 1,192 lines, 3 markers, 22 empty inline bodies, 0 constant
  returns, 2 header-path string literals (both in the reference).
- `src/host.cpp`: 802 lines, 11 markers, 138 empty bodies (link stubs), 43
  constant-return stubs, 9 class-name string literals (all in the reference).

Audit files:
`.local/evidence/modules/input_audit_udevviews_private.json` and
`.local/evidence/modules/input_audit_udevviews_public.json`.

## Ledger expectation

Expected coverage rows (19 code rows, 9 data rows; `??_E` aliases share entries with
the listed canonical `??_G` rows and the two `??1` tail-jump stubs are unlisted by
run4):

```
function 0x00520690 92   ?CreateObject@TDevelopmentRoster@@SGPAVCObject@@XZ
function 0x00520710 30   ??_GTDevelopmentRoster@@UAEPAXI@Z
function 0x00520740 5    ??1TDevelopmentRoster@@UAE@XZ
function 0x00520760 6    ?GetRuntimeClass@TDevelopmentRoster@@UBEPAUCRuntimeClass@@XZ
function 0x00520780 728  ?IDevelopmentRoster@TDevelopmentRoster@@UAEXPAVTView@@AAVSimpleVPoint@@1@Z
function 0x00520b20 30   ??_GTDevRosterLine@@UAEPAXI@Z
function 0x00520b50 7    ??1TDevRosterLine@@UAE@XZ
function 0x00520b70 93   ?CreateObject@TDevRosterLine@@SGPAVCObject@@XZ
function 0x00520bf0 6    ?GetRuntimeClass@TDevRosterLine@@UBEPAUCRuntimeClass@@XZ
function 0x00520c10 43   ?IDevRosterLine@TDevRosterLine@@UAEXFFAAVSimpleVPoint@@JJ@Z
function 0x00520c50 651  ?InstallViews@TDevRosterLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z
function 0x00520f90 1    ?Hilite@TDevRosterView@@UAEXXZ
function 0x00520fb0 30   ??_GTDevRosterView@@UAEPAXI@Z
function 0x00520fe0 5    ??1TDevRosterView@@UAE@XZ
function 0x00521000 105  ?CreateObject@TDevRosterView@@SGPAVCObject@@XZ
function 0x00521090 6    ?GetRuntimeClass@TDevRosterView@@UBEPAUCRuntimeClass@@XZ
function 0x005210b0 834  ?IDevRosterView@TDevRosterView@@QAEXPAVTView@@ABVSimpleVPoint@@1JJD@Z
function 0x005214e0 1050 ?Draw@TDevRosterView@@UAEXABVVRect@@@Z
function 0x00521a10 113  ?DoEvent@TDevRosterView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
data     0x006ff250 24   ?classTDevelopmentRoster@TDevelopmentRoster@@2UCRuntimeClass@@B
data     0x006ff268 24   ?classTDevRosterLine@TDevRosterLine@@2UCRuntimeClass@@B
data     0x006ff280 24   ?classTDevRosterView@TDevRosterView@@2UCRuntimeClass@@B
data     0x006ff2c8 452  ??_7TDevelopmentRoster@@6B@
data     0x006ff4e8 52   ??_7TDevRosterLine@@6B@
data     0x006ff528 460  ??_7TDevRosterView@@6B@
data     0x0074b6c4 15   ??_C@_0P@OAAB@TDevRosterView?$AA@
data     0x0074b6d8 15   ??_C@_0P@KHOB@TDevRosterLine?$AA@
data     0x0074b6ec 19   ??_C@_0BD@EENK@TDevelopmentRoster?$AA@
```

Expected status: **complete**. All 19 code members are exact outside relocation
sites in the compiler object; `DoEvent` uses its verified real entry `0x00521a10`
(the map symbol + shift is 16 bytes into the function), and the two unlisted
5-byte destructor stubs are covered. All 9 data rows match layouts/values outside
relocation masks (vtables relocation-only in the linked report). In the host-linked
module evidence only `Hilite` is raw exact because all other linked rows contain
host-address relocations, as in the project precedents.

## Unresolved mismatches

None known for the module scope: 19/19 code members exact outside relocations in the
object (0 missing), 9/9 data rows represented with layouts/values matching outside
relocation masks (85/85 unmasked bytes equal), and both builds identical apart from
timestamps. The only non-exact linked bytes are the expected host-link address
relocations; one linked gap layout difference after `Hilite` is recorded rather than
compared because the host link map places the following symbol before it.
