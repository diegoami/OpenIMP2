# FakeDialogs.obj module result (private, complete)

Complete reconstruction: all 67 unique code members (59 listed run4 entries plus the 8
5-byte destructor tail-jump stubs; the 79 map code rows include the 12 `??_E`/`??_G`
alias pairs) match the pinned image outside relocation sites in the object: 67/67
`exact_outside_relocations`, 1,643/1,643 unmasked bytes equal, 648 relocation bytes,
0 missing; 10 functions are raw exact (the 8 empty 3-byte `DoDataExchange` bodies,
`StuffValues` 13 B and `OnDoubleclickedOk` 1 B). All 36 file-backed data rows are
accounted for and match outside relocation masks: 368/368 unmasked bytes equal; the 10
empty message-entry sentinel arrays (24 B each) are raw exact, the `CGameSetupDialog`
(48 B, 44/44 unmasked) and `CFlagButtonDialog` (96 B, 84/84 unmasked) message-entry
arrays match outside their pfn pointer dwords, and the 12 message maps (8 B) and 12
vtables (216 B) are all pointer-masked in the linked host (0 unmasked bytes; tool
`exact_outside_masks: false` by the same rule as earlier modules). There are no BSS
map symbols for this unit. The two clean builds agree apart from COFF/PE/map
timestamps. No unresolved reconstruction mismatches remain.

## Placement verification

- `units.py FakeDialogs.obj`: code 79 rows (43 public, 36 COMDAT; 12 `??_E`/`??_G`
  pairs share addresses -> 67 unique starts), data 36 rows, shift `0x4a10` support 71
  (alternatives `0xc190:43`, `0x4950:38`), apparent image `0x494b10..0x495b07`
  (4,087 B), listed 59, on symbols 71, bodies 2,251 B.
- The shift `0x4a10` is exact: all 67 unique map code starts land on target entries
  (59 run4 entries at `0x494b10..0x495ad0`, plus 8 destructor entries at `0x494dc0`,
  `0x494e80`, `0x4950c0`, `0x495180`, `0x495240`, `0x4954d0`, `0x495760`, `0x4959f0`
  that are 5-byte `jmp CDialog::~CDialog` stubs absent from run4). The module body
  bytes total 2,291 (2,251 listed + 8*5) and cover the span with 1,796 padding bytes
  (all `0x90`/`0xCC`/`0x00`), no overlaps and no hidden code in gaps. Neighbours:
  earlier functions `0x494a20..0x494b10` belong to the preceding unit; the next unit
  begins after `0x495b07`.
- Map data shift is `+0xeff8`: 12 message maps at `0x6f1ed8..0x6f2050`, 12
  message-entry arrays at `0x6f1ee0..0x6f20b8`, and 12 vtables at
  `0x6f2138..0x6f2d68` (each 216 B = 54 `CDialog` slots). Map symbol spacing between
  vtables is `0x108`; the 48 trailing zero bytes between vtables are linker/alignment
  padding, not part of the vtable symbol rows (same convention as UDevViews).
- All 36 map data symbols are segment 2 file-backed rows; segment 3 has 0 symbols.

## File inventory

Module tree (`.local/m5/modules/fakedialogs/`):

- `src/decls.h` — private declarations for the 12 `CDialog`-derived classes,
  `GameSetup` field layout and the external `CAmbitApplication`/`TAmbitApplication`
  global `gGameApplication`; uses the VC5 SP3 MFC headers `<afxwin.h>` and
  `<afxcmn.h>` (real MFC declarations for `CDialog`, `CSliderCtrl`, `CString`,
  `DDX_*`, message-map macros).
- `src/FakeDialogs.cpp` — all 67 code members in target order, the 12
  `BEGIN_MESSAGE_MAP`/`END_MESSAGE_MAP` pairs and the 12 implicit destructors.
- `src/host.cpp` — link driver defining the external `CAmbitApplication::PostQuit`
  stub and `gGameApplication`, instantiating all 12 dialogs and touching
  `StuffValues`; contains no candidate code.
- `compile.sh`, `build.sh` — isolated `D:\fkdl\` staging
  (`/mnt/c/Temp/openimp2/src-d/fkdl/`), `D:\fkdl\tmp` temp, tags `fkdl-a`/`fkdl-b`,
  flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard
  `nafxcw.lib winmm.lib user32.lib` link line.
- `members.py`, `members.json` — 103 rows: 67 code + 36 data.
- `build-a/`, `build-b/` — copied build directories (`FakeDialogs.obj`, `host.obj`,
  `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `fkdl-a.json`, `fkdl-a-public.json`, `fkdl-b.json`, `fkdl-b-public.json`
- `reports-fkdl-a/` (103 linked reports), `reports-fkdl-b/` (103 linked reports)
- `input_audit_fkdl_private.json`, `input_audit_fkdl_public.json`

## Reconstructed source shapes

- All 12 classes derive directly from MFC `CDialog` (no runtime-class records or
  `DECLARE_DYNAMIC`; vtable slot 0 stays `CDialog::GetRuntimeClass`). Each has
  protected virtual `DoDataExchange`, protected `DECLARE_MESSAGE_MAP()` and implicit
  destructor; vtables are 54 slots/216 B with overrides at slot 1 (deleting
  destructor), slot 12 (`GetMessageMap`) and slot 35 (`DoDataExchange`).
- `CGameSetupDialog`: constructor ID `0xa1`; three `CSliderCtrl` members at
  `+0x5c/+0x98/+0xd4`, `int` fields at `+0x110/+0x114`, `GameSetup*` at `+0x118`.
  `DoDataExchange` uses `DDX_Control` IDs `0x3fa/0x406/0x3f9` and `DDX_Check` IDs
  `0x404/0x405`. Message map has `ON_CONTROL(BN_DOUBLECLICKED, IDOK,
  OnDoubleclickedOk)` (entry `WM_COMMAND,5,1,1,AfxSig_vv` + sentinel). `StuffValues`
  stores the pointer; `OnInitDialog` calls base, sets field110 from
  `setup_->field02_ == 1`, calls `SetRange(0,5,FALSE)` and `SetPos(...)` on the three
  sliders from words `+0x0e/+0x1a/+0x26`, then `UpdateData(FALSE)` and returns TRUE;
  `OnOK` calls `CDialog::OnOK`, writes `field02_ = field110_ ? 1 : 2` and stores the
  three `GetPos()` results into the same words. `OnDoubleclickedOk` is an empty
  `ret`.
- `CDealBookDialog` (ID `0xa7`): one `CString` at `+0x5c` assigned `""` in the ctor,
  `DDX_Text` ID `0x3fc`. `CClientDiplomacyDialog` (ID `0xab`): two `CString`s at
  `+0x5c/+0x60` assigned `""`, `DDX_Text` IDs `0x3fd/0x3fe`.
  `CBuildingExpansionDialog` (ID `0xae`): same two-string shape, `DDX_Text` IDs
  `0x400/0x401`. Their destructors are compiler-generated member/base destructors.
- `CMinorTradeBidsDialog` (`0xa5`), `CMinorRelationshipDialog` (`0xa6`),
  `CRelationshipDialog` (`0xa8`), `CGPTreatyDialog` (`0xa9`), `CMinorTreatyDialog`
  (`0xaa`), `CMinorStockpileDialog` (`0xac`), `CMinisterAdviceDialog` (`0xaf`):
  no members, empty `DoDataExchange` (`ret 4`), empty message map (one zero sentinel
  entry), 5-byte tail-jump destructors.
- `CFlagButtonDialog` (ID `0xf7`): no members; message map has three
  `ON_BN_CLICKED` entries for IDs `0x428`, `3`, `4` -> `OnGameLoad`, `OnGameQuit`,
  `OnGameSave` (`WM_COMMAND,0,id,id,AfxSig_vv` + sentinel). `OnGameLoad` calls
  `EndDialog(0x428)` then `AfxGetMainWnd()->PostMessage(WM_COMMAND, 0xe101, 0)`;
  `OnGameSave` does `EndDialog(4)` then `PostMessage(..., 0xe104, 0)`; `OnGameQuit`
  does `EndDialog(3)` then `gGameApplication->PostQuit()` (tail call).

## Member table (103 rows: 67 code + 36 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `??0CGameSetupDialog@@QAE@PAVCWnd@@@Z` | 0x00494b10 | 164 | code | 12 | 00401390 | exact outside relocations; linked raw differs |
| 2 | `??_GCGameSetupDialog@@UAEPAXI@Z` | 0x00494bf0 | 30 | code | 2 | 00401560 | exact outside relocations; linked raw differs |
| 3 | `??1CGameSetupDialog@@UAE@XZ` | 0x00494c20 | 108 | code | 8 | 00401590 | exact outside relocations; linked raw differs |
| 4 | `?DoDataExchange@CGameSetupDialog@@MAEXPAVCDataExchange@@@Z` | 0x00494cb0 | 100 | code | 5 | 00401620 | exact outside relocations; linked raw differs |
| 5 | `?GetMessageMap@CGameSetupDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00494d40 | 6 | code | 1 | 004016b0 | exact outside relocations; linked raw differs |
| 6 | `??0CMinorTradeBidsDialog@@QAE@PAVCWnd@@@Z` | 0x00494d60 | 30 | code | 2 | 004018a0 | exact outside relocations; linked raw differs |
| 7 | `??_GCMinorTradeBidsDialog@@UAEPAXI@Z` | 0x00494d90 | 30 | code | 2 | 004018d0 | exact outside relocations; linked raw differs |
| 8 | `??1CMinorTradeBidsDialog@@UAE@XZ` | 0x00494dc0 | 5 | code | 1 | 00401900 | exact outside relocations; linked raw differs |
| 9 | `?DoDataExchange@CMinorTradeBidsDialog@@MAEXPAVCDataExchange@@@Z` | 0x00494de0 | 3 | code | 0 | 00401920 | exact (raw and linked) |
| 10 | `?GetMessageMap@CMinorTradeBidsDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00494e00 | 6 | code | 1 | 00401940 | exact outside relocations; linked raw differs |
| 11 | `??0CMinorRelationshipDialog@@QAE@PAVCWnd@@@Z` | 0x00494e20 | 30 | code | 2 | 00401960 | exact outside relocations; linked raw differs |
| 12 | `??_GCMinorRelationshipDialog@@UAEPAXI@Z` | 0x00494e50 | 30 | code | 2 | 00401990 | exact outside relocations; linked raw differs |
| 13 | `??1CMinorRelationshipDialog@@UAE@XZ` | 0x00494e80 | 5 | code | 1 | 004019c0 | exact outside relocations; linked raw differs |
| 14 | `?DoDataExchange@CMinorRelationshipDialog@@MAEXPAVCDataExchange@@@Z` | 0x00494ea0 | 3 | code | 0 | 004019e0 | exact (raw and linked) |
| 15 | `?GetMessageMap@CMinorRelationshipDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00494ec0 | 6 | code | 1 | 00401a00 | exact outside relocations; linked raw differs |
| 16 | `??0CDealBookDialog@@QAE@PAVCWnd@@@Z` | 0x00494ee0 | 107 | code | 9 | 00401a20 | exact outside relocations; linked raw differs |
| 17 | `??_GCDealBookDialog@@UAEPAXI@Z` | 0x00494f70 | 30 | code | 2 | 00401ab0 | exact outside relocations; linked raw differs |
| 18 | `??1CDealBookDialog@@UAE@XZ` | 0x00494fa0 | 71 | code | 6 | 00401ae0 | exact outside relocations; linked raw differs |
| 19 | `?DoDataExchange@CDealBookDialog@@MAEXPAVCDataExchange@@@Z` | 0x00495010 | 22 | code | 1 | 00401b50 | exact outside relocations; linked raw differs |
| 20 | `?GetMessageMap@CDealBookDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00495040 | 6 | code | 1 | 00401b80 | exact outside relocations; linked raw differs |
| 21 | `??0CRelationshipDialog@@QAE@PAVCWnd@@@Z` | 0x00495060 | 30 | code | 2 | 00401ba0 | exact outside relocations; linked raw differs |
| 22 | `??_GCRelationshipDialog@@UAEPAXI@Z` | 0x00495090 | 30 | code | 2 | 00401bd0 | exact outside relocations; linked raw differs |
| 23 | `??1CRelationshipDialog@@UAE@XZ` | 0x004950c0 | 5 | code | 1 | 00401c00 | exact outside relocations; linked raw differs |
| 24 | `?DoDataExchange@CRelationshipDialog@@MAEXPAVCDataExchange@@@Z` | 0x004950e0 | 3 | code | 0 | 00401c20 | exact (raw and linked) |
| 25 | `?GetMessageMap@CRelationshipDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00495100 | 6 | code | 1 | 00401c40 | exact outside relocations; linked raw differs |
| 26 | `??0CGPTreatyDialog@@QAE@PAVCWnd@@@Z` | 0x00495120 | 30 | code | 2 | 00401c60 | exact outside relocations; linked raw differs |
| 27 | `??_GCGPTreatyDialog@@UAEPAXI@Z` | 0x00495150 | 30 | code | 2 | 00401c90 | exact outside relocations; linked raw differs |
| 28 | `??1CGPTreatyDialog@@UAE@XZ` | 0x00495180 | 5 | code | 1 | 00401cc0 | exact outside relocations; linked raw differs |
| 29 | `?DoDataExchange@CGPTreatyDialog@@MAEXPAVCDataExchange@@@Z` | 0x004951a0 | 3 | code | 0 | 00401ce0 | exact (raw and linked) |
| 30 | `?GetMessageMap@CGPTreatyDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x004951c0 | 6 | code | 1 | 00401d00 | exact outside relocations; linked raw differs |
| 31 | `??0CMinorTreatyDialog@@QAE@PAVCWnd@@@Z` | 0x004951e0 | 30 | code | 2 | 00401d20 | exact outside relocations; linked raw differs |
| 32 | `??_GCMinorTreatyDialog@@UAEPAXI@Z` | 0x00495210 | 30 | code | 2 | 00401d50 | exact outside relocations; linked raw differs |
| 33 | `??1CMinorTreatyDialog@@UAE@XZ` | 0x00495240 | 5 | code | 1 | 00401d80 | exact outside relocations; linked raw differs |
| 34 | `?DoDataExchange@CMinorTreatyDialog@@MAEXPAVCDataExchange@@@Z` | 0x00495260 | 3 | code | 0 | 00401da0 | exact (raw and linked) |
| 35 | `?GetMessageMap@CMinorTreatyDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00495280 | 6 | code | 1 | 00401dc0 | exact outside relocations; linked raw differs |
| 36 | `??0CClientDiplomacyDialog@@QAE@PAVCWnd@@@Z` | 0x004952a0 | 136 | code | 12 | 00401de0 | exact outside relocations; linked raw differs |
| 37 | `??_GCClientDiplomacyDialog@@UAEPAXI@Z` | 0x00495360 | 30 | code | 2 | 00401ea0 | exact outside relocations; linked raw differs |
| 38 | `??1CClientDiplomacyDialog@@UAE@XZ` | 0x00495390 | 89 | code | 7 | 00401ed0 | exact outside relocations; linked raw differs |
| 39 | `?DoDataExchange@CClientDiplomacyDialog@@MAEXPAVCDataExchange@@@Z` | 0x00495410 | 43 | code | 2 | 00401f50 | exact outside relocations; linked raw differs |
| 40 | `?GetMessageMap@CClientDiplomacyDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00495450 | 6 | code | 1 | 00401f90 | exact outside relocations; linked raw differs |
| 41 | `??0CMinorStockpileDialog@@QAE@PAVCWnd@@@Z` | 0x00495470 | 30 | code | 2 | 00401fb0 | exact outside relocations; linked raw differs |
| 42 | `??_GCMinorStockpileDialog@@UAEPAXI@Z` | 0x004954a0 | 30 | code | 2 | 00401fe0 | exact outside relocations; linked raw differs |
| 43 | `??1CMinorStockpileDialog@@UAE@XZ` | 0x004954d0 | 5 | code | 1 | 00402010 | exact outside relocations; linked raw differs |
| 44 | `?DoDataExchange@CMinorStockpileDialog@@MAEXPAVCDataExchange@@@Z` | 0x004954f0 | 3 | code | 0 | 00402030 | exact (raw and linked) |
| 45 | `?GetMessageMap@CMinorStockpileDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00495510 | 6 | code | 1 | 00402050 | exact outside relocations; linked raw differs |
| 46 | `??0CBuildingExpansionDialog@@QAE@PAVCWnd@@@Z` | 0x00495530 | 136 | code | 12 | 00402070 | exact outside relocations; linked raw differs |
| 47 | `??_GCBuildingExpansionDialog@@UAEPAXI@Z` | 0x004955f0 | 30 | code | 2 | 00402130 | exact outside relocations; linked raw differs |
| 48 | `??1CBuildingExpansionDialog@@UAE@XZ` | 0x00495620 | 89 | code | 7 | 00402160 | exact outside relocations; linked raw differs |
| 49 | `?DoDataExchange@CBuildingExpansionDialog@@MAEXPAVCDataExchange@@@Z` | 0x004956a0 | 43 | code | 2 | 004021e0 | exact outside relocations; linked raw differs |
| 50 | `?GetMessageMap@CBuildingExpansionDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x004956e0 | 6 | code | 1 | 00402220 | exact outside relocations; linked raw differs |
| 51 | `??0CMinisterAdviceDialog@@QAE@PAVCWnd@@@Z` | 0x00495700 | 30 | code | 2 | 00402240 | exact outside relocations; linked raw differs |
| 52 | `??_GCMinisterAdviceDialog@@UAEPAXI@Z` | 0x00495730 | 30 | code | 2 | 00402270 | exact outside relocations; linked raw differs |
| 53 | `??1CMinisterAdviceDialog@@UAE@XZ` | 0x00495760 | 5 | code | 1 | 004022a0 | exact outside relocations; linked raw differs |
| 54 | `?DoDataExchange@CMinisterAdviceDialog@@MAEXPAVCDataExchange@@@Z` | 0x00495780 | 3 | code | 0 | 004022c0 | exact (raw and linked) |
| 55 | `?GetMessageMap@CMinisterAdviceDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x004957a0 | 6 | code | 1 | 004022e0 | exact outside relocations; linked raw differs |
| 56 | `?StuffValues@CGameSetupDialog@@QAEXPAUGameSetup@@@Z` | 0x004957c0 | 13 | code | 0 | 004016d0 | exact (raw and linked) |
| 57 | `?OnInitDialog@CGameSetupDialog@@UAEHXZ` | 0x004957e0 | 180 | code | 6 | 004016f0 | exact outside relocations; linked raw differs |
| 58 | `?OnDoubleclickedOk@CGameSetupDialog@@IAEXXZ` | 0x004958d0 | 1 | code | 0 | 004017e0 | exact (raw and linked) |
| 59 | `?OnOK@CGameSetupDialog@@MAEXXZ` | 0x004958f0 | 122 | code | 2 | 00401800 | exact outside relocations; linked raw differs |
| 60 | `??0CFlagButtonDialog@@QAE@PAVCWnd@@@Z` | 0x00495990 | 30 | code | 2 | 00402300 | exact outside relocations; linked raw differs |
| 61 | `??_GCFlagButtonDialog@@UAEPAXI@Z` | 0x004959c0 | 30 | code | 2 | 00402330 | exact outside relocations; linked raw differs |
| 62 | `??1CFlagButtonDialog@@UAE@XZ` | 0x004959f0 | 5 | code | 1 | 00402360 | exact outside relocations; linked raw differs |
| 63 | `?DoDataExchange@CFlagButtonDialog@@MAEXPAVCDataExchange@@@Z` | 0x00495a10 | 3 | code | 0 | 00402380 | exact (raw and linked) |
| 64 | `?GetMessageMap@CFlagButtonDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00495a30 | 6 | code | 1 | 004023a0 | exact outside relocations; linked raw differs |
| 65 | `?OnGameLoad@CFlagButtonDialog@@IAEXXZ` | 0x00495a50 | 58 | code | 4 | 004023c0 | exact outside relocations; linked raw differs |
| 66 | `?OnGameQuit@CFlagButtonDialog@@IAEXXZ` | 0x00495aa0 | 18 | code | 3 | 00402410 | exact outside relocations; linked raw differs |
| 67 | `?OnGameSave@CFlagButtonDialog@@IAEXXZ` | 0x00495ad0 | 55 | code | 4 | 00402440 | exact outside relocations; linked raw differs |
| 68 | `?messageMap@CGameSetupDialog@@1UAFX_MSGMAP@@B` | 0x006f1ed8 | 8 | data | — | 0043c000 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 69 | `?_messageEntries@CGameSetupDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1ee0 | 48 | data | — | 0043c008 | exact outside relocations (44/44 unmasked) |
| 70 | `?messageMap@CMinorTradeBidsDialog@@1UAFX_MSGMAP@@B` | 0x006f1f10 | 8 | data | — | 0043c038 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 71 | `?_messageEntries@CMinorTradeBidsDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1f18 | 24 | data | — | 0043c040 | raw exact |
| 72 | `?messageMap@CMinorRelationshipDialog@@1UAFX_MSGMAP@@B` | 0x006f1f30 | 8 | data | — | 0043c058 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 73 | `?_messageEntries@CMinorRelationshipDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1f38 | 24 | data | — | 0043c060 | raw exact |
| 74 | `?messageMap@CDealBookDialog@@1UAFX_MSGMAP@@B` | 0x006f1f50 | 8 | data | — | 0043c078 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 75 | `?_messageEntries@CDealBookDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1f58 | 24 | data | — | 0043c080 | raw exact |
| 76 | `?messageMap@CRelationshipDialog@@1UAFX_MSGMAP@@B` | 0x006f1f70 | 8 | data | — | 0043c098 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 77 | `?_messageEntries@CRelationshipDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1f78 | 24 | data | — | 0043c0a0 | raw exact |
| 78 | `?messageMap@CGPTreatyDialog@@1UAFX_MSGMAP@@B` | 0x006f1f90 | 8 | data | — | 0043c0b8 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 79 | `?_messageEntries@CGPTreatyDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1f98 | 24 | data | — | 0043c0c0 | raw exact |
| 80 | `?messageMap@CMinorTreatyDialog@@1UAFX_MSGMAP@@B` | 0x006f1fb0 | 8 | data | — | 0043c0d8 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 81 | `?_messageEntries@CMinorTreatyDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1fb8 | 24 | data | — | 0043c0e0 | raw exact |
| 82 | `?messageMap@CClientDiplomacyDialog@@1UAFX_MSGMAP@@B` | 0x006f1fd0 | 8 | data | — | 0043c0f8 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 83 | `?_messageEntries@CClientDiplomacyDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1fd8 | 24 | data | — | 0043c100 | raw exact |
| 84 | `?messageMap@CMinorStockpileDialog@@1UAFX_MSGMAP@@B` | 0x006f1ff0 | 8 | data | — | 0043c118 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 85 | `?_messageEntries@CMinorStockpileDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1ff8 | 24 | data | — | 0043c120 | raw exact |
| 86 | `?messageMap@CBuildingExpansionDialog@@1UAFX_MSGMAP@@B` | 0x006f2010 | 8 | data | — | 0043c138 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 87 | `?_messageEntries@CBuildingExpansionDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f2018 | 24 | data | — | 0043c140 | raw exact |
| 88 | `?messageMap@CMinisterAdviceDialog@@1UAFX_MSGMAP@@B` | 0x006f2030 | 8 | data | — | 0043c158 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 89 | `?_messageEntries@CMinisterAdviceDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f2038 | 24 | data | — | 0043c160 | raw exact |
| 90 | `?messageMap@CFlagButtonDialog@@1UAFX_MSGMAP@@B` | 0x006f2050 | 8 | data | — | 0043c178 | all pointer-masked (8 reloc bytes, 0 unmasked) |
| 91 | `?_messageEntries@CFlagButtonDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f2058 | 96 | data | — | 0043c180 | exact outside relocations (84/84 unmasked) |
| 92 | `??_7CGameSetupDialog@@6B@` | 0x006f2138 | 216 | data | — | 0043c240 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 93 | `??_7CMinorTradeBidsDialog@@6B@` | 0x006f2240 | 216 | data | — | 0043c348 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 94 | `??_7CMinorRelationshipDialog@@6B@` | 0x006f2348 | 216 | data | — | 0043c450 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 95 | `??_7CDealBookDialog@@6B@` | 0x006f2450 | 216 | data | — | 0043c558 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 96 | `??_7CRelationshipDialog@@6B@` | 0x006f2558 | 216 | data | — | 0043c660 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 97 | `??_7CGPTreatyDialog@@6B@` | 0x006f2660 | 216 | data | — | 0043c768 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 98 | `??_7CMinorTreatyDialog@@6B@` | 0x006f2768 | 216 | data | — | 0043c870 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 99 | `??_7CClientDiplomacyDialog@@6B@` | 0x006f2870 | 216 | data | — | 0043c978 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 100 | `??_7CMinorStockpileDialog@@6B@` | 0x006f2978 | 216 | data | — | 0043ca80 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 101 | `??_7CBuildingExpansionDialog@@6B@` | 0x006f2a80 | 216 | data | — | 0043cb88 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 102 | `??_7CMinisterAdviceDialog@@6B@` | 0x006f2b88 | 216 | data | — | 0043cc90 | all pointer-masked (216 reloc bytes, 0 unmasked) |
| 103 | `??_7CFlagButtonDialog@@6B@` | 0x006f2c90 | 216 | data | — | 0043cd98 | all pointer-masked (216 reloc bytes, 0 unmasked) |

Object comparison: 67/67 exact outside relocation masks, 1,643/1,643 unmasked bytes
equal, 648 relocation bytes; raw exact 10 (8 empty `DoDataExchange` 3 B each,
`StuffValues` 13 B, `OnDoubleclickedOk` 1 B). Linked comparison: 10/67 raw exact at
the same ten functions (38 bytes; exact with padding 10/10 = 160 padded bytes at pad
16); the other 57 linked functions contain host-link-dependent addresses/calls and
are not raw exact. Gaps: 10/10 compared gaps exact (160 bytes), 0 layout differences.
Data: 36/36 accounted for; 368/368 unmasked bytes equal; 10 raw exact (empty
message-entry sentinels), 12 exact outside relocation masks (the 10 sentinels plus
the two non-empty message-entry arrays), 24 all-pointer-masked (12 message maps of
8 bytes and 12 vtables of 216 bytes; 0 unmasked bytes each); `missing=0` everywhere.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest:
  `92cf1fcb079cd1ef86e93f3cef5b625e783b8241412ba77b1deb714ea3177a24`
- Object (functions): 67 functions, compared 67/67, missing 0, exact outside
  relocations 67/67, raw exact 10, bytes compared 1,643, equal 1,643, relocation
  bytes 648.
- Linked (functions): compared 67/67, missing 0, exact 10/67, exact bytes 38, exact
  with padding 10/67 (160 padded bytes). Exact members: the 8 empty `DoDataExchange`
  functions at `0x00494de0`, `0x00494ea0`, `0x004950e0`, `0x004951a0`,
  `0x00495260`, `0x004954f0`, `0x00495780`, `0x00495a10`; `StuffValues` at
  `0x004957c0`; `OnDoubleclickedOk` at `0x004958d0`.
- Gaps: compared 10/10, exact 10/10, exact bytes 160, layout differences 0.
- Data: 36 objects, missing 0, bytes compared 368, equal 368, raw exact 10, exact
  outside relocations 12, relocation bytes 2,704.
- Identity digests: build a object `337a0f1c90c4d7e51e6294abdfc0492705d4724aa1268eec3bc2bac02a8455b3`, build a image
  `fdf61b3648d683595f7d137a6ff7e439b3d6e96736f51de3620faeac6c29896a`; build b object `d757afd4f53a517f11f17805becf74c8df1fd54717eb4b6b1e1216a9ee1b262d`, build b
  image `70db4566089b33431eebf1669d12efc9dced9a73d3f634f8d0ef459548c51b90`; module digest identical in both
  (`92cf1fcb079cd1ef86e93f3cef5b625e783b8241412ba77b1deb714ea3177a24`).

## Two-build comparison

- `build-a/FakeDialogs.obj`: 45950 bytes, SHA-256 `337a0f1c90c4d7e51e6294abdfc0492705d4724aa1268eec3bc2bac02a8455b3`
- `build-a/host.obj`: 3985 bytes, SHA-256 `eeba69ab24b78c912772c0e449100828a8c8caf59a76322d747af7620db04532`
- `build-a/host.exe`: 337920 bytes, SHA-256 `fdf61b3648d683595f7d137a6ff7e439b3d6e96736f51de3620faeac6c29896a`
- `build-a/host.map`: 302937 bytes, SHA-256 `8ac8100196a3fbcade6439c35380891714efdb388b6c350e62cdfcf9b46505d2`
- `build-b/FakeDialogs.obj`: 45950 bytes, SHA-256 `d757afd4f53a517f11f17805becf74c8df1fd54717eb4b6b1e1216a9ee1b262d`
- `build-b/host.obj`: 3985 bytes, SHA-256 `b38c4bfcbc9533d8c6bcbc6d05da8429ce4a5c63a0087a2da60fe080580e96a3`
- `build-b/host.exe`: 337920 bytes, SHA-256 `70db4566089b33431eebf1669d12efc9dced9a73d3f634f8d0ef459548c51b90`
- `build-b/host.map`: 302937 bytes, SHA-256 `99fca39fc8c507637aa1ee24f4e5e209fcd149142a06cfb6c0a8ca84e44cac88`

Verify: build-a/build-b differ only at the COFF timestamp bytes (bytes 4-5) in
`FakeDialogs.obj` and `host.obj`, the PE timestamp bytes (bytes 184-185) in
`host.exe`, and the map timestamp text (4 differing bytes in `host.map`). Both
evidence summaries and all linked addresses are identical.

## Input audit

`input_audit_fkdl_public.json`: 3 source files (`src/FakeDialogs.cpp`,
`src/decls.h`, `src/host.cpp`), 394 lines, 0 binary inputs, 0 placeholder marker
lines, 18 empty bodies (17 in `FakeDialogs.cpp`: 8 empty constructors, 8 empty
`DoDataExchange` bodies and `OnDoubleclickedOk`; 1 in `host.cpp`: the external
`CAmbitApplication::PostQuit` stub), 0 constant-return bodies, 0 byte arrays, 0 hex
string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in the
reference, 0 string literals. Per-file private listing: `FakeDialogs.cpp` 218 lines,
0 markers, 17 empty bodies, 0 constant returns, 0 strings; `decls.h` 147 lines, 0
markers, 0 empty bodies, 0 strings; `host.cpp` 29 lines, 0 markers, 1 empty body, 0
strings.

## Exact ledger expectation

```
function 0x00494b10 164 ??0CGameSetupDialog@@QAE@PAVCWnd@@@Z
function 0x00494bf0 30 ??_GCGameSetupDialog@@UAEPAXI@Z
function 0x00494c20 108 ??1CGameSetupDialog@@UAE@XZ
function 0x00494cb0 100 ?DoDataExchange@CGameSetupDialog@@MAEXPAVCDataExchange@@@Z
function 0x00494d40 6 ?GetMessageMap@CGameSetupDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00494d60 30 ??0CMinorTradeBidsDialog@@QAE@PAVCWnd@@@Z
function 0x00494d90 30 ??_GCMinorTradeBidsDialog@@UAEPAXI@Z
function 0x00494dc0 5 ??1CMinorTradeBidsDialog@@UAE@XZ
function 0x00494de0 3 ?DoDataExchange@CMinorTradeBidsDialog@@MAEXPAVCDataExchange@@@Z
function 0x00494e00 6 ?GetMessageMap@CMinorTradeBidsDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00494e20 30 ??0CMinorRelationshipDialog@@QAE@PAVCWnd@@@Z
function 0x00494e50 30 ??_GCMinorRelationshipDialog@@UAEPAXI@Z
function 0x00494e80 5 ??1CMinorRelationshipDialog@@UAE@XZ
function 0x00494ea0 3 ?DoDataExchange@CMinorRelationshipDialog@@MAEXPAVCDataExchange@@@Z
function 0x00494ec0 6 ?GetMessageMap@CMinorRelationshipDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00494ee0 107 ??0CDealBookDialog@@QAE@PAVCWnd@@@Z
function 0x00494f70 30 ??_GCDealBookDialog@@UAEPAXI@Z
function 0x00494fa0 71 ??1CDealBookDialog@@UAE@XZ
function 0x00495010 22 ?DoDataExchange@CDealBookDialog@@MAEXPAVCDataExchange@@@Z
function 0x00495040 6 ?GetMessageMap@CDealBookDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00495060 30 ??0CRelationshipDialog@@QAE@PAVCWnd@@@Z
function 0x00495090 30 ??_GCRelationshipDialog@@UAEPAXI@Z
function 0x004950c0 5 ??1CRelationshipDialog@@UAE@XZ
function 0x004950e0 3 ?DoDataExchange@CRelationshipDialog@@MAEXPAVCDataExchange@@@Z
function 0x00495100 6 ?GetMessageMap@CRelationshipDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00495120 30 ??0CGPTreatyDialog@@QAE@PAVCWnd@@@Z
function 0x00495150 30 ??_GCGPTreatyDialog@@UAEPAXI@Z
function 0x00495180 5 ??1CGPTreatyDialog@@UAE@XZ
function 0x004951a0 3 ?DoDataExchange@CGPTreatyDialog@@MAEXPAVCDataExchange@@@Z
function 0x004951c0 6 ?GetMessageMap@CGPTreatyDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x004951e0 30 ??0CMinorTreatyDialog@@QAE@PAVCWnd@@@Z
function 0x00495210 30 ??_GCMinorTreatyDialog@@UAEPAXI@Z
function 0x00495240 5 ??1CMinorTreatyDialog@@UAE@XZ
function 0x00495260 3 ?DoDataExchange@CMinorTreatyDialog@@MAEXPAVCDataExchange@@@Z
function 0x00495280 6 ?GetMessageMap@CMinorTreatyDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x004952a0 136 ??0CClientDiplomacyDialog@@QAE@PAVCWnd@@@Z
function 0x00495360 30 ??_GCClientDiplomacyDialog@@UAEPAXI@Z
function 0x00495390 89 ??1CClientDiplomacyDialog@@UAE@XZ
function 0x00495410 43 ?DoDataExchange@CClientDiplomacyDialog@@MAEXPAVCDataExchange@@@Z
function 0x00495450 6 ?GetMessageMap@CClientDiplomacyDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00495470 30 ??0CMinorStockpileDialog@@QAE@PAVCWnd@@@Z
function 0x004954a0 30 ??_GCMinorStockpileDialog@@UAEPAXI@Z
function 0x004954d0 5 ??1CMinorStockpileDialog@@UAE@XZ
function 0x004954f0 3 ?DoDataExchange@CMinorStockpileDialog@@MAEXPAVCDataExchange@@@Z
function 0x00495510 6 ?GetMessageMap@CMinorStockpileDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00495530 136 ??0CBuildingExpansionDialog@@QAE@PAVCWnd@@@Z
function 0x004955f0 30 ??_GCBuildingExpansionDialog@@UAEPAXI@Z
function 0x00495620 89 ??1CBuildingExpansionDialog@@UAE@XZ
function 0x004956a0 43 ?DoDataExchange@CBuildingExpansionDialog@@MAEXPAVCDataExchange@@@Z
function 0x004956e0 6 ?GetMessageMap@CBuildingExpansionDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00495700 30 ??0CMinisterAdviceDialog@@QAE@PAVCWnd@@@Z
function 0x00495730 30 ??_GCMinisterAdviceDialog@@UAEPAXI@Z
function 0x00495760 5 ??1CMinisterAdviceDialog@@UAE@XZ
function 0x00495780 3 ?DoDataExchange@CMinisterAdviceDialog@@MAEXPAVCDataExchange@@@Z
function 0x004957a0 6 ?GetMessageMap@CMinisterAdviceDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x004957c0 13 ?StuffValues@CGameSetupDialog@@QAEXPAUGameSetup@@@Z
function 0x004957e0 180 ?OnInitDialog@CGameSetupDialog@@UAEHXZ
function 0x004958d0 1 ?OnDoubleclickedOk@CGameSetupDialog@@IAEXXZ
function 0x004958f0 122 ?OnOK@CGameSetupDialog@@MAEXXZ
function 0x00495990 30 ??0CFlagButtonDialog@@QAE@PAVCWnd@@@Z
function 0x004959c0 30 ??_GCFlagButtonDialog@@UAEPAXI@Z
function 0x004959f0 5 ??1CFlagButtonDialog@@UAE@XZ
function 0x00495a10 3 ?DoDataExchange@CFlagButtonDialog@@MAEXPAVCDataExchange@@@Z
function 0x00495a30 6 ?GetMessageMap@CFlagButtonDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00495a50 58 ?OnGameLoad@CFlagButtonDialog@@IAEXXZ
function 0x00495aa0 18 ?OnGameQuit@CFlagButtonDialog@@IAEXXZ
function 0x00495ad0 55 ?OnGameSave@CFlagButtonDialog@@IAEXXZ
data 0x006f1ed8 8 ?messageMap@CGameSetupDialog@@1UAFX_MSGMAP@@B
data 0x006f1ee0 48 ?_messageEntries@CGameSetupDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1f10 8 ?messageMap@CMinorTradeBidsDialog@@1UAFX_MSGMAP@@B
data 0x006f1f18 24 ?_messageEntries@CMinorTradeBidsDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1f30 8 ?messageMap@CMinorRelationshipDialog@@1UAFX_MSGMAP@@B
data 0x006f1f38 24 ?_messageEntries@CMinorRelationshipDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1f50 8 ?messageMap@CDealBookDialog@@1UAFX_MSGMAP@@B
data 0x006f1f58 24 ?_messageEntries@CDealBookDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1f70 8 ?messageMap@CRelationshipDialog@@1UAFX_MSGMAP@@B
data 0x006f1f78 24 ?_messageEntries@CRelationshipDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1f90 8 ?messageMap@CGPTreatyDialog@@1UAFX_MSGMAP@@B
data 0x006f1f98 24 ?_messageEntries@CGPTreatyDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1fb0 8 ?messageMap@CMinorTreatyDialog@@1UAFX_MSGMAP@@B
data 0x006f1fb8 24 ?_messageEntries@CMinorTreatyDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1fd0 8 ?messageMap@CClientDiplomacyDialog@@1UAFX_MSGMAP@@B
data 0x006f1fd8 24 ?_messageEntries@CClientDiplomacyDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f1ff0 8 ?messageMap@CMinorStockpileDialog@@1UAFX_MSGMAP@@B
data 0x006f1ff8 24 ?_messageEntries@CMinorStockpileDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f2010 8 ?messageMap@CBuildingExpansionDialog@@1UAFX_MSGMAP@@B
data 0x006f2018 24 ?_messageEntries@CBuildingExpansionDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f2030 8 ?messageMap@CMinisterAdviceDialog@@1UAFX_MSGMAP@@B
data 0x006f2038 24 ?_messageEntries@CMinisterAdviceDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f2050 8 ?messageMap@CFlagButtonDialog@@1UAFX_MSGMAP@@B
data 0x006f2058 96 ?_messageEntries@CFlagButtonDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f2138 216 ??_7CGameSetupDialog@@6B@
data 0x006f2240 216 ??_7CMinorTradeBidsDialog@@6B@
data 0x006f2348 216 ??_7CMinorRelationshipDialog@@6B@
data 0x006f2450 216 ??_7CDealBookDialog@@6B@
data 0x006f2558 216 ??_7CRelationshipDialog@@6B@
data 0x006f2660 216 ??_7CGPTreatyDialog@@6B@
data 0x006f2768 216 ??_7CMinorTreatyDialog@@6B@
data 0x006f2870 216 ??_7CClientDiplomacyDialog@@6B@
data 0x006f2978 216 ??_7CMinorStockpileDialog@@6B@
data 0x006f2a80 216 ??_7CBuildingExpansionDialog@@6B@
data 0x006f2b88 216 ??_7CMinisterAdviceDialog@@6B@
data 0x006f2c90 216 ??_7CFlagButtonDialog@@6B@
```

No missing rows and no unresolved reconstruction mismatch: all 67 code rows match
outside relocations in the object, all 36 data rows are accounted for and equal
outside relocation masks (with the message maps and vtables fully pointer-masked as
expected), and the only residuals are the expected host-link-dependent pointer/call
differences in the 57 non-raw-exact linked functions and the all-pointer-masked
message-map/vtable rows (0 unmasked bytes under the tool's mask rule).
