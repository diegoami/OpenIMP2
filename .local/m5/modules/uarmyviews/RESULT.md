# UArmyViews.obj module result (private, complete)

Complete reconstruction: all **82 of 82 code members** reproduce the pinned image outside
relocation sites in the compiler object: **82/82 `exact_outside_relocations`**,
**10,709/10,709 unmasked bytes equal**, **2,688 relocation bytes**, 0 missing members,
10 raw exact members. All 36 data rows are accounted for: **27 exact outside
relocations** (17 string literals raw exact, 210 bytes; 10 runtime-class records 12/12
unmasked bytes each) and the **9 vtables** have their complete slot layouts covered by
the 2,988 relocation-masked bytes (none has an unmasked-byte difference, 0 missing).
The two clean builds differ only in COFF/PE/map timestamps.

## File inventory

Module tree (`.local/m5/modules/uarmyviews/`):

- `src/decls.h` — reconstructed declarations for the MFC/game classes used by the unit
  (`TObject`, `TEventHandler`, `TView`, `TControl`, `TLineData`, `TPageView`,
  `TGWorldPartView`, `TUpDownPictureButton`, `TCzechBoxExt`, `TClickZone`, `CStr255`,
  `VRect`, `SimpleVPoint`, `GPoint`, `GRect`, `GFlag`, `GPeriod`, etc.), class layouts
  and vtable slot order, inline constructors, and external helpers/globals.
- `src/UArmyViews.cpp` — pure-C++ candidate definitions in target code order (82 members:
  75 named code functions and 7 file-scope dynamic initializers; no inline assembly,
  `_emit`, byte arrays or reference bytes).
- `src/host.cpp` — link driver defining external base classes, helpers, globals and
  runtime-class records, plus `main`; contains no `UArmyViews` code.
- `compile.sh`, `build.sh` — isolated `D:\uavy` staging (`/mnt/c/Temp/openimp2/src-d/uavy/`,
  `D:\uavy\tmp` temp), VC 5.0 SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2`, link
  `nafxcw.lib winmm.lib user32.lib`.
- `members.py`, `members.json` — 118 rows: 82 code rows (75 named + 7 initializers) and
  36 data rows.
- `build-a/`, `build-b/` — copied clean build outputs for tags `uavy-a` and `uavy-b`
  (`UArmyViews.obj`, `host.obj`, `host.exe`, `host.map`, compile/link logs).
- `decomp/`, `decomp-ext/` — private Ghidra C and logs used during reconstruction.

Evidence (`.local/evidence/modules/`):
- `uavy-a.json`, `uavy-a-public.json`, `uavy-b.json`, `uavy-b-public.json`
- `reports-uavy-a/` (118 linked reports), `reports-uavy-b/` (118 linked reports)
- `input_audit_uavy_private.json`, `input_audit_uavy_public.json`

## Placement and reconstructed source shapes

- Target code span: `0x4c2fb0..0x4c7715` (12,837 bytes of code bodies; map has 83
  segment-1 rows: 53 public + 30 COMDAT, collapsing to 74 map addresses because of
  `??_E`/`??_G` aliases and symbols placed in another COMDAT group). Real code members
  in the span: **82** — 75 named functions and 7 dynamic initializers.
- The seven initializers are `_$E162`..`_$E180` in object code order, at target entries
  `0x4c7610`, `0x4c7630`, `0x4c7650`, `0x4c7680`, `0x4c76b0`, `0x4c76e0`, `0x4c7710`
  (sizes 13, 13, 23, 23, 30, 21, 21): they zero/initialise `gPoint1`, `gPoint2`,
  `gRect1`, `gRect2`, `gFlag`, `gPeriod1`, `gPeriod2` (1/64 double). All seven match the
  target exactly outside relocation sites in the object.
- Two entries in Ghidra's `functions.csv` inside the span are not functions:
  `0x4c700e` (68 bytes) and `0x4c74f8` (79 bytes) are switch jump tables embedded after
  `IMiniCivView` and `GetUnitTypeImageID`; `0x4c7740` belongs to the following unit.
- Class/record and vtable placement: 10 runtime-class records at `0x6f7308..0x6f73e0`
  (24 bytes each); 9 vtables at `0x6f7460`, `0x6f74a0`, `0x6f7698`, `0x6f78d8`,
  `0x6f7af8`, `0x6f7b38`, `0x6f7d60`, `0x6f7f80`, `0x6f7fc0` (sizes 48, 420, 480,
  452, 48, 460, 452, 48, 460).
- Target data discrepancy resolved from the pinned image: the map lists a comma literal
  `??_C@_01KMAE@?0?$AA@` in this unit's string sequence, but the pinned image contains no
  comma bytes there; the following `...`, `\n    ` and file-name strings lie four bytes
  earlier than the map addresses (`0x7480b4`, `0x7480b8`, `0x7480c0`, not
  `b8`/`bc`/`c4`). The pinned image also keeps shared copies of `" "`, `", "`,
  `"Nil Pointer"`, `"Failure"` in other units (`0x748004`, `0x747fd0`, `0x747954`,
  `0x747964`); `members.py` maps their object symbols to those kept copies. The empty
  literal is a zero-initialised BSS byte and is not file-comparable.
- Reconstructed source-shape details that close the former residuals:
  - `TArmyCheckBox::Draw` uses the empty `VRect()` default constructor with
    `VRect lr = bounds; VRect rect(bounds); VRect shifted;`; `VRect` also provides the
    four-integer forwarding constructor required by `TGWorldPartView`.
  - `TGWorldPartView` uses `rect_(0, 0, 0, 0)` for its default constructor. For the
    second `TMiniArmyLine::InstallViews` world only, a `TGWorldPartView(int)` constructor
    overload paired with a zeroing `VRect(bool)` makes VC5 expand the target's inline
    zero-store constructor there while keeping the first world's out-of-line CRect call.
  - `TArmyUnitLine::InstallViews`: the upgrade loop keeps `first` in a register
    (`if (!first) text += ", "; ... first = false;`), the disband checkbox call is
    `SetState(0, 1)` in target push order, `h2` truncates through `short`
    (`(short)(unit_->field38_ / 100) * 0x24 / 4`), and the third world sets
    `rect_`, `cursorID_`, then `flag9d_`.
  - `TMiniArmyLine::InstallViews`: same register-resident `first` loop shape and
    `cursorID_`/`enabled_` store order; the second world uses the constructor overload
    noted above.
  - `TMiniCivView::IMiniCivView`: local field copies `int fieldF`, `int field14`; an
    `int flag` tested as `!(char)flag`; `volatile` `field1C` in `TProvinceRowAw`; and
    `final += composed;` duplicated inside both case-10 branches so VC5 tail-merges the
    append and assigns the target's stack slots to `orderText` (0x10) and `composed`
    (0x28).
  - All `IMPLEMENT_DYNCREATE` records, `TGarrisonView`, `TArmyUnitView`,
    `TSuperArmyRoster`, `TSuperCivRoster`, `TMiniCivLine`, and every other member match
    the target outside relocation sites.

## Member table (118 rows: 82 code + 36 data)

| # | kind | name | target entry | size | object/linked result | bytes |
|---|------|------|--------------|------|----------------------|-------|
| 1 | code | `?CreateObject@TGarrisonView@@SGPAVCObject@@XZ` | 0x004c2fb0 | 92 | exact outside relocs | 64/64; 28 reloc B |
| 2 | code | `?GetRuntimeClass@TGarrisonView@@UBEPAUCRuntimeClass@@XZ` | 0x004c3030 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 3 | code | `?StuffValues@TGarrisonView@@QAEXF@Z` | 0x004c3050 | 228 | exact outside relocs | 188/188; 40 reloc B |
| 4 | code | `??_GTArmyUnitLine@@UAEPAXI@Z` | 0x004c3180 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 5 | code | `??1TArmyUnitLine@@UAE@XZ` | 0x004c31b0 | 7 | exact outside relocs | 3/3; 4 reloc B |
| 6 | code | `?Close@TGarrisonView@@UAEXXZ` | 0x004c31d0 | 220 | exact outside relocs | 180/180; 40 reloc B |
| 7 | code | `?CreateObject@TArmyUnitLine@@SGPAVCObject@@XZ` | 0x004c32f0 | 111 | exact outside relocs | 79/79; 32 reloc B |
| 8 | code | `?GetRuntimeClass@TArmyUnitLine@@UBEPAUCRuntimeClass@@XZ` | 0x004c3380 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 9 | code | `?IArmyUnitLine@TArmyUnitLine@@QAEXFFAAVSimpleVPoint@@PAVTMilitaryUnit@@@Z` | 0x004c33a0 | 36 | exact outside relocs | 32/32; 4 reloc B |
| 10 | code | `?InstallViews@TArmyUnitLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 0x004c33e0 | 2385 | exact outside relocs | 2033/2033; 352 reloc B |
| 11 | code | `??_GTArmyUnitView@@UAEPAXI@Z` | 0x004c3fa0 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 12 | code | `??1TArmyUnitView@@UAE@XZ` | 0x004c3fd0 | 5 | exact outside relocs | 1/1; 4 reloc B |
| 13 | code | `?CreateObject@TArmyUnitView@@SGPAVCObject@@XZ` | 0x004c3ff0 | 110 | exact outside relocs | 78/78; 32 reloc B |
| 14 | code | `?GetRuntimeClass@TArmyUnitView@@UBEPAUCRuntimeClass@@XZ` | 0x004c4080 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 15 | code | `?IArmyUnitView@TArmyUnitView@@QAEXPAVTView@@ABVSimpleVPoint@@1W4SizeDeterminer@@2PAVTMilitaryUnit@@PAVTArmyUnitLine@@@Z` | 0x004c40a0 | 57 | exact outside relocs | 53/53; 4 reloc B |
| 16 | code | `?Draw@TArmyUnitView@@UAEXABVVRect@@@Z` | 0x004c40f0 | 488 | exact outside relocs | 352/352; 136 reloc B |
| 17 | code | `?DoEvent@TArmyUnitView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x004c4360 | 1071 | exact outside relocs | 887/887; 184 reloc B |
| 18 | code | `?RenameUnit@TArmyUnitView@@QAEXXZ` | 0x004c48a0 | 275 | exact outside relocs | 203/203; 72 reloc B |
| 19 | code | `?GetName@TUnit@@QBE?AVCStr255@@XZ` | 0x004c4a10 | 32 | exact outside relocs | 28/28; 4 reloc B |
| 20 | code | `?DisbandUnitDialog@TGarrisonView@@IAEDABJ@Z` | 0x004c4a40 | 748 | exact outside relocs | 640/640; 108 reloc B |
| 21 | code | `?CreateObject@TArmyCheckBox@@SGPAVCObject@@XZ` | 0x004c4df0 | 128 | exact outside relocs | 96/96; 32 reloc B |
| 22 | code | `??_GTArmyCheckBox@@UAEPAXI@Z` | 0x004c4e90 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 23 | code | `??1TArmyCheckBox@@UAE@XZ` | 0x004c4ec0 | 5 | exact outside relocs | 1/1; 4 reloc B |
| 24 | code | `?GetRuntimeClass@TArmyCheckBox@@UBEPAUCRuntimeClass@@XZ` | 0x004c4ee0 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 25 | code | `?IArmyCheckBox@TArmyCheckBox@@QAEXPAVTView@@ABVSimpleVPoint@@1W4SizeDeterminer@@2PAUCGrafPort@@J@Z` | 0x004c4f00 | 57 | exact outside relocs | 53/53; 4 reloc B |
| 26 | code | `?CheckTheLook@TArmyCheckBox@@UAEXD@Z` | 0x004c4f50 | 158 | exact outside relocs (raw exact) | 158/158; 0 reloc B |
| 27 | code | `?Draw@TArmyCheckBox@@UAEXABVVRect@@@Z` | 0x004c5020 | 200 | exact outside relocs | 176/176; 24 reloc B |
| 28 | code | `?DoEvent@TArmyCheckBox@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x004c5130 | 71 | exact outside relocs | 63/63; 8 reloc B |
| 29 | code | `?DoPostCreate@TArmyCheckBox@@UAEXPAVTDocument@@@Z` | 0x004c51a0 | 10 | exact outside relocs (raw exact) | 10/10; 0 reloc B |
| 30 | code | `?HiliteState@TArmyCheckBox@@UAEXDD@Z` | 0x004c51c0 | 30 | exact outside relocs (raw exact) | 30/30; 0 reloc B |
| 31 | code | `?IsOn@TArmyCheckBox@@UAEDXZ` | 0x004c51f0 | 7 | exact outside relocs (raw exact) | 7/7; 0 reloc B |
| 32 | code | `?SetState@TArmyCheckBox@@UAEXDD@Z` | 0x004c5210 | 36 | exact outside relocs (raw exact) | 36/36; 0 reloc B |
| 33 | code | `?Toggle@TArmyCheckBox@@UAEXD@Z` | 0x004c5250 | 36 | exact outside relocs (raw exact) | 36/36; 0 reloc B |
| 34 | code | `?ToggleIf@TArmyCheckBox@@UAEXDD@Z` | 0x004c5290 | 52 | exact outside relocs (raw exact) | 52/52; 0 reloc B |
| 35 | code | `?DrawImmediate@TArmyCheckBox@@UAEXXZ` | 0x004c52e0 | 15 | exact outside relocs (raw exact) | 15/15; 0 reloc B |
| 36 | code | `?CreateObject@TSuperArmyRoster@@SGPAVCObject@@XZ` | 0x004c5300 | 92 | exact outside relocs | 64/64; 28 reloc B |
| 37 | code | `??_GTSuperArmyRoster@@UAEPAXI@Z` | 0x004c5380 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 38 | code | `??1TSuperArmyRoster@@UAE@XZ` | 0x004c53b0 | 5 | exact outside relocs | 1/1; 4 reloc B |
| 39 | code | `?GetRuntimeClass@TSuperArmyRoster@@UBEPAUCRuntimeClass@@XZ` | 0x004c53d0 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 40 | code | `?ISuperArmyRoster@TSuperArmyRoster@@UAEXPAVTView@@AAVSimpleVPoint@@1@Z` | 0x004c53f0 | 693 | exact outside relocs | 549/549; 144 reloc B |
| 41 | code | `??_GTMiniArmyLine@@UAEPAXI@Z` | 0x004c5760 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 42 | code | `??1TMiniArmyLine@@UAE@XZ` | 0x004c5790 | 7 | exact outside relocs | 3/3; 4 reloc B |
| 43 | code | `?CreateObject@TMiniArmyLine@@SGPAVCObject@@XZ` | 0x004c57b0 | 107 | exact outside relocs | 75/75; 32 reloc B |
| 44 | code | `?GetRuntimeClass@TMiniArmyLine@@UBEPAUCRuntimeClass@@XZ` | 0x004c5840 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 45 | code | `?IMiniArmyLine@TMiniArmyLine@@QAEXFFAAVSimpleVPoint@@PAVTMilitaryUnit@@@Z` | 0x004c5860 | 36 | exact outside relocs | 32/32; 4 reloc B |
| 46 | code | `?InstallViews@TMiniArmyLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 0x004c58a0 | 1373 | exact outside relocs | 1141/1141; 232 reloc B |
| 47 | code | `?Hilite@TMiniArmyView@@UAEXXZ` | 0x004c5f60 | 1 | exact outside relocs (raw exact) | 1/1; 0 reloc B |
| 48 | code | `??_GTMiniArmyView@@UAEPAXI@Z` | 0x004c5f80 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 49 | code | `??1TMiniArmyView@@UAE@XZ` | 0x004c5fb0 | 5 | exact outside relocs | 1/1; 4 reloc B |
| 50 | code | `?CreateObject@TMiniArmyView@@SGPAVCObject@@XZ` | 0x004c5fd0 | 113 | exact outside relocs | 81/81; 32 reloc B |
| 51 | code | `?GetRuntimeClass@TMiniArmyView@@UBEPAUCRuntimeClass@@XZ` | 0x004c6070 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 52 | code | `?IMiniArmyView@TMiniArmyView@@QAEXPAVTView@@ABVSimpleVPoint@@1PAVTMilitaryUnit@@@Z` | 0x004c6090 | 88 | exact outside relocs | 72/72; 16 reloc B |
| 53 | code | `?Draw@TMiniArmyView@@UAEXABVVRect@@@Z` | 0x004c6110 | 359 | exact outside relocs | 259/259; 100 reloc B |
| 54 | code | `?DoEvent@TMiniArmyView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x004c62e0 | 675 | exact outside relocs | 519/519; 156 reloc B |
| 55 | code | `?CreateObject@TSuperCivRoster@@SGPAVCObject@@XZ` | 0x004c6640 | 92 | exact outside relocs | 64/64; 28 reloc B |
| 56 | code | `??_GTSuperCivRoster@@UAEPAXI@Z` | 0x004c66c0 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 57 | code | `??1TSuperCivRoster@@UAE@XZ` | 0x004c66f0 | 5 | exact outside relocs | 1/1; 4 reloc B |
| 58 | code | `?GetRuntimeClass@TSuperCivRoster@@UBEPAUCRuntimeClass@@XZ` | 0x004c6710 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 59 | code | `?ISuperCivRoster@TSuperCivRoster@@UAEXPAVTView@@AAVSimpleVPoint@@1@Z` | 0x004c6730 | 324 | exact outside relocs | 252/252; 72 reloc B |
| 60 | code | `??_GTMiniCivLine@@UAEPAXI@Z` | 0x004c68e0 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 61 | code | `??1TMiniCivLine@@UAE@XZ` | 0x004c6910 | 7 | exact outside relocs | 3/3; 4 reloc B |
| 62 | code | `?CreateObject@TMiniCivLine@@SGPAVCObject@@XZ` | 0x004c6930 | 107 | exact outside relocs | 75/75; 32 reloc B |
| 63 | code | `?GetRuntimeClass@TMiniCivLine@@UBEPAUCRuntimeClass@@XZ` | 0x004c69c0 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 64 | code | `?IMiniCivLine@TMiniCivLine@@QAEXFFAAVSimpleVPoint@@PAVTCivUnit@@@Z` | 0x004c69e0 | 36 | exact outside relocs | 32/32; 4 reloc B |
| 65 | code | `?InstallViews@TMiniCivLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 0x004c6a20 | 157 | exact outside relocs | 117/117; 40 reloc B |
| 66 | code | `?Hilite@TMiniCivView@@UAEXXZ` | 0x004c6af0 | 1 | exact outside relocs (raw exact) | 1/1; 0 reloc B |
| 67 | code | `??_GTMiniCivView@@UAEPAXI@Z` | 0x004c6b10 | 30 | exact outside relocs | 22/22; 8 reloc B |
| 68 | code | `??1TMiniCivView@@UAE@XZ` | 0x004c6b40 | 74 | exact outside relocs | 50/50; 24 reloc B |
| 69 | code | `?CreateObject@TMiniCivView@@SGPAVCObject@@XZ` | 0x004c6bb0 | 134 | exact outside relocs | 94/94; 40 reloc B |
| 70 | code | `?GetRuntimeClass@TMiniCivView@@UBEPAUCRuntimeClass@@XZ` | 0x004c6c70 | 6 | exact outside relocs | 2/2; 4 reloc B |
| 71 | code | `?IMiniCivView@TMiniCivView@@QAEXPAVTView@@ABVSimpleVPoint@@1PAVTCivUnit@@@Z` | 0x004c6c90 | 894 | exact outside relocs | 706/706; 188 reloc B |
| 72 | code | `?Draw@TMiniCivView@@UAEXABVVRect@@@Z` | 0x004c7140 | 634 | exact outside relocs | 474/474; 160 reloc B |
| 73 | code | `?DoEvent@TMiniCivView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x004c7460 | 49 | exact outside relocs | 45/45; 4 reloc B |
| 74 | code | `?GetUnitTypeImageID@@YAFFD@Z` | 0x004c74b0 | 71 | exact outside relocs | 63/63; 8 reloc B |
| 75 | code | `?Copy@CStr255@@QBE?AV1@HH@Z` | 0x004c7570 | 114 | exact outside relocs | 86/86; 28 reloc B |
| 76 | code | `_$E162` | 0x004c7610 | 13 | exact outside relocs | 5/5; 8 reloc B |
| 77 | code | `_$E165` | 0x004c7630 | 13 | exact outside relocs | 5/5; 8 reloc B |
| 78 | code | `_$E168` | 0x004c7650 | 23 | exact outside relocs | 7/7; 16 reloc B |
| 79 | code | `_$E171` | 0x004c7680 | 23 | exact outside relocs | 7/7; 16 reloc B |
| 80 | code | `_$E174` | 0x004c76b0 | 30 | exact outside relocs | 26/26; 4 reloc B |
| 81 | code | `_$E177` | 0x004c76e0 | 21 | exact outside relocs | 13/13; 8 reloc B |
| 82 | code | `_$E180` | 0x004c7710 | 21 | exact outside relocs | 13/13; 8 reloc B |
| 83 | data | `?classTGarrisonView@TGarrisonView@@2UCRuntimeClass@@B` | 0x006f7308 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 84 | data | `?classTArmyUnitLine@TArmyUnitLine@@2UCRuntimeClass@@B` | 0x006f7320 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 85 | data | `?classTArmyUnitView@TArmyUnitView@@2UCRuntimeClass@@B` | 0x006f7338 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 86 | data | `?classTArmyCheckBox@TArmyCheckBox@@2UCRuntimeClass@@B` | 0x006f7350 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 87 | data | `?classTSuperArmyRoster@TSuperArmyRoster@@2UCRuntimeClass@@B` | 0x006f7368 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 88 | data | `?classTMiniArmyLine@TMiniArmyLine@@2UCRuntimeClass@@B` | 0x006f7380 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 89 | data | `?classTMiniArmyView@TMiniArmyView@@2UCRuntimeClass@@B` | 0x006f7398 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 90 | data | `?classTSuperCivRoster@TSuperCivRoster@@2UCRuntimeClass@@B` | 0x006f73b0 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 91 | data | `?classTMiniCivLine@TMiniCivLine@@2UCRuntimeClass@@B` | 0x006f73c8 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 92 | data | `?classTMiniCivView@TMiniCivView@@2UCRuntimeClass@@B` | 0x006f73e0 | 24 | exact outside relocs | 12/12; 12 reloc B |
| 93 | data | `??_7TArmyUnitLine@@6B@` | 0x006f7460 | 48 | all bytes relocation-covered | 0 unmasked; 48 reloc B |
| 94 | data | `??_7TArmyUnitView@@6B@` | 0x006f74a0 | 420 | all bytes relocation-covered | 0 unmasked; 420 reloc B |
| 95 | data | `??_7TArmyCheckBox@@6B@` | 0x006f7698 | 480 | all bytes relocation-covered | 0 unmasked; 480 reloc B |
| 96 | data | `??_7TSuperArmyRoster@@6B@` | 0x006f78d8 | 452 | all bytes relocation-covered | 0 unmasked; 452 reloc B |
| 97 | data | `??_7TMiniArmyLine@@6B@` | 0x006f7af8 | 48 | all bytes relocation-covered | 0 unmasked; 48 reloc B |
| 98 | data | `??_7TMiniArmyView@@6B@` | 0x006f7b38 | 460 | all bytes relocation-covered | 0 unmasked; 460 reloc B |
| 99 | data | `??_7TSuperCivRoster@@6B@` | 0x006f7d60 | 452 | all bytes relocation-covered | 0 unmasked; 452 reloc B |
| 100 | data | `??_7TMiniCivLine@@6B@` | 0x006f7f80 | 48 | all bytes relocation-covered | 0 unmasked; 48 reloc B |
| 101 | data | `??_7TMiniCivView@@6B@` | 0x006f7fc0 | 460 | all bytes relocation-covered | 0 unmasked; 460 reloc B |
| 102 | data | `??_C@_0N@JO@TMiniCivView?$AA@` | 0x0074800c | 13 | raw exact | 13/13 |
| 103 | data | `??_C@_0N@EHHO@TMiniCivLine?$AA@` | 0x0074801c | 13 | raw exact | 13/13 |
| 104 | data | `??_C@_0BA@MAMC@TSuperCivRoster?$AA@` | 0x0074802c | 16 | raw exact | 16/16 |
| 105 | data | `??_C@_0O@KJGG@TMiniArmyView?$AA@` | 0x00748040 | 14 | raw exact | 14/14 |
| 106 | data | `??_C@_0O@OOIG@TMiniArmyLine?$AA@` | 0x00748050 | 14 | raw exact | 14/14 |
| 107 | data | `??_C@_0BB@CGJL@TSuperArmyRoster?$AA@` | 0x00748060 | 17 | raw exact | 17/17 |
| 108 | data | `??_C@_0O@GABF@TArmyCheckBox?$AA@` | 0x00748074 | 14 | raw exact | 14/14 |
| 109 | data | `??_C@_0O@PEKG@TArmyUnitView?$AA@` | 0x00748084 | 14 | raw exact | 14/14 |
| 110 | data | `??_C@_0O@LDEG@TArmyUnitLine?$AA@` | 0x00748094 | 14 | raw exact | 14/14 |
| 111 | data | `??_C@_0O@KHGB@TGarrisonView?$AA@` | 0x007480a4 | 14 | raw exact | 14/14 |
| 112 | data | `??_C@_03NAME@?4?4?4?$AA@` | 0x007480b4 | 4 | raw exact | 4/4 |
| 113 | data | `??_C@_05COEF@?6?5?5?5?5?$AA@` | 0x007480b8 | 6 | raw exact | 6/6 |
| 114 | data | `??_C@_0CA@HCKM@D?3?2Epsilon?2Cross?2UArmyViews?4cpp?$AA@` | 0x007480c0 | 32 | raw exact | 32/32 |
| 115 | data | `??_C@_01FCOA@?5?$AA@` | 0x00748004 | 2 | raw exact | 2/2 |
| 116 | data | `??_C@_02GIEM@?0?5?$AA@` | 0x00747fd0 | 3 | raw exact | 3/3 |
| 117 | data | `??_C@_0M@FAMK@Nil?5Pointer?$AA@` | 0x00747954 | 12 | raw exact | 12/12 |
| 118 | data | `??_C@_07NFOP@Failure?$AA@` | 0x00747964 | 8 | raw exact | 8/8 |

## Evidence summary (`module_evidence.py`)

Builds a and b have identical summaries (identity differs by build/object timestamp):

- Code: **82** members, 82 compared, 0 missing.
  - Object: `exact_outside_relocations` **82/82**, raw exact **10**, bytes compared
    **10,709**, bytes equal **10,709**, relocation bytes **2,688**.
  - Linked image: compared **82**, exact **10/82** (346 bytes), exact with padding
    **10** (346 bytes); 10 exact raw because link-dependent address bytes differ
    elsewhere.
  - Gaps: compared 5, exact 5 (121 bytes), layout differences 5.
- Data: **36** members, 36 linked, 0 missing, bytes compared **330**, bytes equal
  **330**, relocation bytes **2,988**, raw exact **17**, exact outside relocations
  **27**. Records: 10 × 12/12 unmasked bytes equal (12 reloc bytes each). Strings:
  17 raw exact (210 bytes total). Vtables: 9 rows, full bytes relocation-masked
  (48+420+480+452+48+460+452+48+460 = 2,868 bytes), no unmasked-byte differences.

## Builds and hashes

Both built with VC 5.0 SP3 (`/O2 /Ob2`), tags `uavy-a` and `uavy-b` at least four seconds
apart in `D:\uavy` staging (`/mnt/c/Temp/openimp2/src-d/uavy/`, `D:\uavy\tmp` temp),
and copied to `build-a/` and `build-b/`. Both link cleanly with
`nafxcw.lib winmm.lib user32.lib`. The build emits one `C4800` warning at
`UArmyViews.cpp:392`.

| Artifact | build-a SHA-256 | build-b SHA-256 |
|----------|-----------------|-----------------|
| `UArmyViews.obj` (89,233 B) | `033f70ae28e34bd7731f862ab594d57b38ef2acd20e59503152fc17d818631f0` | `c045678315c0bcf1dd080eddc5a993873a0a7981b3602473eb4e730955346604` |
| `host.obj` (184,808 B) | `1dd119746f645fc01b43f7a9c36d842523d2d4e6349d48f0185fcb14737b6df2` | `02b47cb5c1e02d3797cfc8c79cbdabc021a97e105e7bf6eea16efd3b21b70244` |
| `host.exe` (421,376 B) | `a20f6046607d3ae142f55698dbc758e871c84ff439bb110060380fb92dea8dcf` | `01f2f64faa5da8f1fbd8ad29664ab5a35e2660341329270a9b0923342402ad47` |
| `host.map` (356,009 B) | `58c4e4c4c895d11e1f43a7b8e1b42da29d76068857d6d472581d806b07a1bf99` | `586b6171c9d4cf16207a962eeda077692e80f516bc228706eb2284aefc911686` |

`cmp` confirms build-a vs build-b differ only at the COFF timestamp bytes (offset 4) of
`UArmyViews.obj` and `host.obj`, the PE timestamp field of `host.exe` (offset 184), and
the timestamp line of `host.map`; all other bytes are identical.

## Input audit

`tools/input_audit.py` over `.local/m5/modules/uarmyviews/src` with the pinned target:

- source files 3, source lines 3,625; binary inputs 0.
- inline asm lines 0, byte arrays 0, number arrays 0, hex string literals 0;
  `sequences_found_in_reference` 0, `bytes_found_in_reference` 0.
- placeholder marker lines 10 (private comments/declarations in `decls.h` and `host.cpp`;
  no placeholder bodies in `UArmyViews.cpp`).
- string literals 12, 11 found in reference (module identifiers, file paths, error
  strings; the one host-only label `UPageView-host-embedded.cpp` in `host.cpp` is not in
  the target).
- Empty/constant-return bodies are host stub definitions in `host.cpp`/`decls.h`
  (371 empty bodies total, 63 constant-return bodies are host stubs); `UArmyViews.cpp`
  has 2 empty bodies (`TMiniArmyView::Hilite`, `TMiniCivView::Hilite`), matching empty
  target methods.

Audit files:
`.local/evidence/modules/input_audit_uavy_private.json` and
`.local/evidence/modules/input_audit_uavy_public.json`.

## Evidence files

- `.local/evidence/modules/uavy-a.json` / `uavy-b.json` (private member reports)
- `.local/evidence/modules/uavy-a-public.json` / `uavy-b-public.json` (public summaries)
- `.local/evidence/modules/reports-uavy-a/` / `reports-uavy-b/` (118 linked reports each)
- Target SHA-256: `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
