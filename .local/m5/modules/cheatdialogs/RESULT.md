# CheatDialogs.obj module result (private, complete)

Complete reconstruction: all 62 unique code members (76 map code rows including 14
`??_E`/`??_G` alias pairs; 61 listed run4 entries plus the unlisted 5-byte
`??1CPickAPeekDialog` tail-jump stub at `0x48a220`) reproduce the pinned image outside
relocation sites in the compiler object: 62/62 `exact_outside_relocations`,
3,032/3,032 unmasked bytes equal, 1,124 relocation bytes, 0 missing members; 3 functions
are raw exact (`?DoDataExchange@CPeekAtDibDialog` 3 B, `?OnLButtonDblClk` 3 B,
`?DoDataExchange@CWnd` 3 B). All 28 file-backed data rows are accounted for and match
their target layouts/values outside relocation masks: 256/256 unmasked bytes equal; the
9 `_messageEntries` rows match (8 empty 24-byte sentinel arrays raw exact and the
`CPeekAtDibDialog` 72-byte array matches outside its two pfn pointer dwords), while the
9 `messageMap` rows (8 B each) and 10 vtable rows (224 B for the 9 CSplitDialog-derived
classes, 216 B for CPickAPeekDialog, 54/56 slots) are fully pointer-masked in the linked
host (0 unmasked bytes each; tool `exact_outside_masks: false` by the same rule as
earlier modules). There are no initializers or static destructor wrappers in the map and
no BSS map symbols for this unit. The two clean builds agree apart from COFF/PE/map
timestamps. No unresolved reconstruction mismatches remain.

## Placement verification

- `units.py CheatDialogs.obj`: code 76 rows (32 public, 44 COMDAT; 14 `??_E`/`??_G`
  alias pairs share addresses -> 62 unique starts), data 28 rows, shift `0x39d0` support
  75, image `0x489040..0x48a85e` (6,174 B), listed 61, on symbols 75, bodies 4,151 B.
- The code shift `0x39d0` is exact for every unique map code address: all 62 starts land
  on target entries; 61 are run4 entries at `0x489040..0x48a840` (bodies 4,151 B) and
  the one stubbed entry `0x48a220` is a 5-byte `jmp CDialog::~CDialog` tail jump
  (`??1CPickAPeekDialog`) absent from run4. The module body span is 4,156 B over
  `0x489040..0x48a85e`; padding/int3 between functions accounts for the rest; no hidden
  code, and the following unit starts after `0x48a85e`. Earlier functions
  (`0x488fb0..0x48902e` from the preceding unit) are outside the module.
- Map data shift is `+0xf000`: 9 message maps at `0x6f07f0..0x6f0920` (8 B each), 9
  message-entry arrays at `0x6f07f8..0x6f093f` (8 empty 24-B sentinels, plus the 72-B
  `CPeekAtDibDialog` array at `0x6f0878` with `WM_PAINT` `AfxSig_vv` and
  `WM_LBUTTONDBLCLK` `AfxSig_vwii`), and 10 vtables at `0x6f09a8..0x6f140f`. Target
  relocation tables mark 56 contiguous pointer slots (224 B) in each CSplit-derived
  vtable and 54 slots (216 B) in CPickAPeekDialog's direct-CDialog vtable; the `0x110`
  or `0x108` spacing includes 48 bytes of linker/alignment padding not part of the
  symbols.
- All 28 map data rows are segment 2 file-backed; segment 3 has 0 symbols. No initializer
  (`_$E`) or static-wrapper functions belong to this unit. The object also emits the
  usual MFC-header CObject/CGdiObject COMDAT stubs; they are not map symbols of this
  unit (same pattern as earlier modules).

## File inventory

Module tree (`.local/m5/modules/cheatdialogs/`):

- `src/decls.h` — private declarations: the `CDib` stand-in (CObject layout with
  `HBITMAP` at +8, bits at +0xc, `BITMAPINFO*` at +0x10, +0x20 palette field and the
  target's inline width/absolute-height accessors), helper globals, `CSplitDialog`
  (0x74 bytes: `CDialog` 0x5c plus six dwords at +0x5c..+0x70; inline constructor
  initializes +0x5c/+0x60/+0x64, inline destructor calls `WashUp` when f64_ is set) and
  the nine dialog classes with their field layouts and `DECLARE_MESSAGE_MAP` macros.
- `src/CheatDialogs.cpp` — all 62 code definitions in target order, the 9 message maps
  and 10 class vtables (implicit/emitted through class declarations), constructors,
  destructors, `DoDataExchange`, `GetMessageMap`, `OnPaint`, `OnInitDialog` and the
  `OnLButtonDblClk` empty handler.
- `src/host.cpp` — link driver defining external `CDib`, `THelperA/B`, `CSplitDialog`
  methods, `GetDialogString`, the two globals and `main`; no candidate module code.
- `compile.sh`, `build.sh` — isolated `D:\chdl\` staging
  (`/mnt/c/Temp/openimp2/src-d/chdl/`), `D:\chdl\tmp` temp, tags `chdl-a`/`chdl-b`,
  flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard
  `nafxcw.lib winmm.lib user32.lib` link line.
- `members.py`, `members.json` — 90 rows: 62 code + 28 data.
- `build-a/`, `build-b/` — copied build directories (`CheatDialogs.obj`, `host.obj`,
  `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `chdl-a.json`, `chdl-a-public.json`, `chdl-b.json`, `chdl-b-public.json`
- `reports-chdl-a/` (90 linked reports), `reports-chdl-b/` (90 linked reports)
- `input_audit_chdl_private.json`, `input_audit_chdl_public.json`

## Reconstructed source shapes

- `CSplitDialog` derives `CDialog` and adds 0x18 bytes of fields; its explicit virtuals
  `Preheat`, inherited override `DoModal` and `WashUp` append two vtable slots (56 slots
  total vs CDialog's 54). Derived classes use template IDs:
  `CWarpToPhaseDialog` 0xc2 (`CSliderCtrl` at +0x74, `CListBox` at +0xb0, size 0xec;
  `DDX_Control` IDs 0x3fc/0x40a), `CConductDiplomacyDialog` 0xd2 (`CListBox` at +0x74,
  size 0xb0, ID 0x41e), `CSwitchGPsDialog` 0xdb (`CSliderCtrl` at +0x74, size 0xb0, ID
  0x3f8), `CRunOffTurnsDialog` 0xdc (`UINT` at +0x74, size 0x78; `DDX_Text` 0x421 and
  `DDV_MinMaxUInt(0, 0x3e7)`), `CPenniesFromHeavenDialog` 0xde (`CSliderCtrl` at +0x74,
  two ints at +0xb0/+0xb4, size 0xb8; `DDX_Control` 0x3f8 and `DDX_Text(int)` 0x422,
  0x421), `CPeekAtGWorld1Dialog` 0xfa (`CListBox` at +0x74, size 0xb0, ID 0x429) and
  `CLanguageDialog` 0xfb (`CButton` at +0x74, `CListBox` at +0xb0, int at +0xec, size
  0xf0; `DDX_Control` and `DDX_Check` both ID 0x434; `OnInitDialog` loads
  `GetDialogString` at 0xdff with 0x11 onto the button and 0x13 onto the dialog, then
  `UpdateData(FALSE)`).
- `CPickAPeekDialog` derives directly from `CDialog` (54-slot vtable, ID 0xdf), has a
  `long` at +0x5c and five `int` check fields at +0x60..+0x70 (size 0x74),
  `DDX_Text(long)` 0x421, `DDX_Check` IDs 0x3f5/0x422/0x423/0x424/0x427, and
  `OnInitDialog` calls `UpdateData(FALSE)`; its destructor is the 5-byte tail jump.
- `CPeekAtDibDialog` (CSplitDialog, ID 0xdd, size 0x98): fields at +0x74 `CDib*`, +0x78
  `HBITMAP`, +0x7c/+0x80/+0x84/+0x88 flags, +0x8c flag (left for caller), +0x90 outline
  pointer, +0x94 text pointer. The constructor zeroes all initialized fields in the
  target store order; the destructor deletes the +0x90 outline. The message map has
  `ON_WM_PAINT()` (0xf, sig 0x0c) and `ON_WM_LBUTTONDBLCLK()` (0x203, sig 0x31).
  `OnPaint` builds a `CPaintDC`; draws either the bitmap via `GetObjectA`/compatible DC/
  `BitBlt`/`DeleteDC` and returns, or the `CDib` via `CreateSection`/`UsePalette`/
  `DrawTransparent` (with duplicate width/height expressions and arg 0xfd) / palette
  fallback `BitBlt` / `DrawThyself(&dc, CPoint(0,0))`, conditionally deletes the
  temporary bitmap, then draws the outline with `CPen(PS_SOLID,1,RGB(255,0,0))` and
  `Polyline` or fills it with `CRgn::CreatePolygonRgn` + `CBrush(RGB(255,0,0))` +
  `FillRgn` and an explicit `rgn.DeleteObject()` (needed for the target tail). In
  `OnInitDialog`, the target's dimension arithmetic keeps `cx = size.cx + 30`,
  `cy = size.cy + 50` before the argument pushes; a fold-away `if (cx == cx) {}`
  (emitting no instructions) reproduces the VC 5.0 SP3 schedule, followed by
  `MoveWindow(0,0,cx,cy,TRUE)`, `CenterWindow()`, `SetWindowText(m_strText)`,
  `m_flag88 = m_flag8c & 1` and conditional `CreateOutline(-1)`.
- `CDib` inline `GetWidth`/`GetHeight` use the target repeated-field ternary form
  (`m_pInfo->bmiHeader.biHeight > 0 ? ... : -...`) so OnPaint's width/height sequence
  matches exactly. Constructors for `CPeekAtDibDialog`, `CPenniesFromHeavenDialog` and
  `CLanguageDialog` assign scalar fields in the body to preserve the target member/vtable
  store schedule; `CPennies` and `CLanguage` have inline CButton/CListBox/CSliderCtrl
  members whose COMDAT deleting destructors appear in this object.

## Member table (90 rows: 62 code + 28 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `??0CWarpToPhaseDialog@@QAE@PAVCWnd@@@Z` | 0x00489040 | 133 | code | 11 | 00401410 | exact outside relocations; linked raw differs |
| 2 | `??1CSplitDialog@@UAE@XZ` | 0x00489100 | 86 | code | 7 | 004015f0 | exact outside relocations; linked raw differs |
| 3 | `??_GCSplitDialog@@UAEPAXI@Z` | 0x00489180 | 30 | code | 2 | 00401670 | exact outside relocations; linked raw differs |
| 4 | `??_GCWarpToPhaseDialog@@UAEPAXI@Z` | 0x004891b0 | 30 | code | 2 | 004016a0 | exact outside relocations; linked raw differs |
| 5 | `??1CWarpToPhaseDialog@@UAE@XZ` | 0x004891e0 | 120 | code | 9 | 004016d0 | exact outside relocations; linked raw differs |
| 6 | `?DoDataExchange@CWarpToPhaseDialog@@MAEXPAVCDataExchange@@@Z` | 0x00489280 | 46 | code | 2 | 00401770 | exact outside relocations; linked raw differs |
| 7 | `?GetMessageMap@CWarpToPhaseDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x004892c0 | 6 | code | 1 | 004017b0 | exact outside relocations; linked raw differs |
| 8 | `??0CConductDiplomacyDialog@@QAE@PAVCWnd@@@Z` | 0x004892e0 | 109 | code | 9 | 004017d0 | exact outside relocations; linked raw differs |
| 9 | `??_GCConductDiplomacyDialog@@UAEPAXI@Z` | 0x00489370 | 30 | code | 2 | 00401860 | exact outside relocations; linked raw differs |
| 10 | `??1CConductDiplomacyDialog@@UAE@XZ` | 0x004893a0 | 104 | code | 8 | 00401890 | exact outside relocations; linked raw differs |
| 11 | `?DoDataExchange@CConductDiplomacyDialog@@MAEXPAVCDataExchange@@@Z` | 0x00489430 | 22 | code | 1 | 00401920 | exact outside relocations; linked raw differs |
| 12 | `?GetMessageMap@CConductDiplomacyDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00489460 | 6 | code | 1 | 00401950 | exact outside relocations; linked raw differs |
| 13 | `??0CSwitchGPsDialog@@QAE@PAVCWnd@@@Z` | 0x00489480 | 109 | code | 9 | 00401970 | exact outside relocations; linked raw differs |
| 14 | `??_GCSwitchGPsDialog@@UAEPAXI@Z` | 0x00489510 | 30 | code | 2 | 00401a00 | exact outside relocations; linked raw differs |
| 15 | `??1CSwitchGPsDialog@@UAE@XZ` | 0x00489540 | 104 | code | 8 | 00401a30 | exact outside relocations; linked raw differs |
| 16 | `?DoDataExchange@CSwitchGPsDialog@@MAEXPAVCDataExchange@@@Z` | 0x004895d0 | 22 | code | 1 | 00401ac0 | exact outside relocations; linked raw differs |
| 17 | `?GetMessageMap@CSwitchGPsDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00489600 | 6 | code | 1 | 00401af0 | exact outside relocations; linked raw differs |
| 18 | `??0CRunOffTurnsDialog@@QAE@PAVCWnd@@@Z` | 0x00489620 | 44 | code | 2 | 00401b10 | exact outside relocations; linked raw differs |
| 19 | `??_GCRunOffTurnsDialog@@UAEPAXI@Z` | 0x00489660 | 30 | code | 2 | 00401b50 | exact outside relocations; linked raw differs |
| 20 | `??1CRunOffTurnsDialog@@UAE@XZ` | 0x00489690 | 86 | code | 7 | 00401b80 | exact outside relocations; linked raw differs |
| 21 | `?DoDataExchange@CRunOffTurnsDialog@@MAEXPAVCDataExchange@@@Z` | 0x00489710 | 42 | code | 2 | 00401c00 | exact outside relocations; linked raw differs |
| 22 | `?GetMessageMap@CRunOffTurnsDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x00489750 | 6 | code | 1 | 00401c40 | exact outside relocations; linked raw differs |
| 23 | `??0CPeekAtDibDialog@@QAE@PAVCWnd@@@Z` | 0x00489770 | 74 | code | 2 | 00401c60 | exact outside relocations; linked raw differs |
| 24 | `??_GCPeekAtDibDialog@@UAEPAXI@Z` | 0x004897e0 | 30 | code | 2 | 00401cd0 | exact outside relocations; linked raw differs |
| 25 | `??1CPeekAtDibDialog@@UAE@XZ` | 0x00489810 | 117 | code | 9 | 00401d00 | exact outside relocations; linked raw differs |
| 26 | `?DoDataExchange@CPeekAtDibDialog@@MAEXPAVCDataExchange@@@Z` | 0x004898b0 | 3 | code | 0 | 00401da0 | exact raw (object and linked) |
| 27 | `?GetMessageMap@CPeekAtDibDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x004898d0 | 6 | code | 1 | 00401ea0 | exact outside relocations; linked raw differs |
| 28 | `?OnPaint@CPeekAtDibDialog@@IAEXXZ` | 0x004898f0 | 881 | code | 44 | 00401ec0 | exact outside relocations; linked raw differs |
| 29 | `??1CPen@@UAE@XZ` | 0x00489d50 | 70 | code | 7 | 00402410 | exact outside relocations; linked raw differs |
| 30 | `??1CBrush@@UAE@XZ` | 0x00489dc0 | 70 | code | 7 | 00402480 | exact outside relocations; linked raw differs |
| 31 | `??_GCRgn@@UAEPAXI@Z` | 0x00489e30 | 30 | code | 2 | 004024f0 | exact outside relocations; linked raw differs |
| 32 | `??1CRgn@@UAE@XZ` | 0x00489e60 | 70 | code | 7 | 00402520 | exact outside relocations; linked raw differs |
| 33 | `?OnInitDialog@CPeekAtDibDialog@@MAEHXZ` | 0x00489ed0 | 164 | code | 7 | 00401dc0 | exact outside relocations; linked raw differs |
| 34 | `?OnLButtonDblClk@CPeekAtDibDialog@@IAEXIVCPoint@@@Z` | 0x00489fb0 | 3 | code | 0 | 00402590 | exact raw (object and linked) |
| 35 | `??0CPenniesFromHeavenDialog@@QAE@PAVCWnd@@@Z` | 0x00489fd0 | 123 | code | 9 | 004025b0 | exact outside relocations; linked raw differs |
| 36 | `??_GCPenniesFromHeavenDialog@@UAEPAXI@Z` | 0x0048a070 | 30 | code | 2 | 00402650 | exact outside relocations; linked raw differs |
| 37 | `??1CPenniesFromHeavenDialog@@UAE@XZ` | 0x0048a0a0 | 104 | code | 8 | 00402680 | exact outside relocations; linked raw differs |
| 38 | `?DoDataExchange@CPenniesFromHeavenDialog@@MAEXPAVCDataExchange@@@Z` | 0x0048a130 | 64 | code | 3 | 00402710 | exact outside relocations; linked raw differs |
| 39 | `?GetMessageMap@CPenniesFromHeavenDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x0048a180 | 6 | code | 1 | 00402760 | exact outside relocations; linked raw differs |
| 40 | `??0CPickAPeekDialog@@QAE@PAVCWnd@@@Z` | 0x0048a1a0 | 50 | code | 2 | 00402780 | exact outside relocations; linked raw differs |
| 41 | `??_GCPickAPeekDialog@@UAEPAXI@Z` | 0x0048a1f0 | 30 | code | 2 | 004027d0 | exact outside relocations; linked raw differs |
| 42 | `??1CPickAPeekDialog@@UAE@XZ` | 0x0048a220 | 5 | code | 1 | 00402800 | exact outside relocations; linked raw differs |
| 43 | `?DoDataExchange@CPickAPeekDialog@@MAEXPAVCDataExchange@@@Z` | 0x0048a240 | 103 | code | 6 | 00402820 | exact outside relocations; linked raw differs |
| 44 | `?GetMessageMap@CPickAPeekDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x0048a2d0 | 6 | code | 1 | 004028b0 | exact outside relocations; linked raw differs |
| 45 | `?OnInitDialog@CPickAPeekDialog@@MAEHXZ` | 0x0048a2f0 | 24 | code | 2 | 004028d0 | exact outside relocations; linked raw differs |
| 46 | `??0CPeekAtGWorld1Dialog@@QAE@PAVCWnd@@@Z` | 0x0048a320 | 109 | code | 9 | 00402900 | exact outside relocations; linked raw differs |
| 47 | `??_GCPeekAtGWorld1Dialog@@UAEPAXI@Z` | 0x0048a3b0 | 30 | code | 2 | 00402990 | exact outside relocations; linked raw differs |
| 48 | `??1CPeekAtGWorld1Dialog@@UAE@XZ` | 0x0048a3e0 | 104 | code | 8 | 004029c0 | exact outside relocations; linked raw differs |
| 49 | `?DoDataExchange@CPeekAtGWorld1Dialog@@MAEXPAVCDataExchange@@@Z` | 0x0048a470 | 22 | code | 1 | 00402a50 | exact outside relocations; linked raw differs |
| 50 | `?GetMessageMap@CPeekAtGWorld1Dialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x0048a4a0 | 6 | code | 1 | 00402a80 | exact outside relocations; linked raw differs |
| 51 | `??0CLanguageDialog@@QAE@PAVCWnd@@@Z` | 0x0048a4c0 | 141 | code | 11 | 00402aa0 | exact outside relocations; linked raw differs |
| 52 | `??_GCLanguageDialog@@UAEPAXI@Z` | 0x0048a580 | 30 | code | 2 | 00402b90 | exact outside relocations; linked raw differs |
| 53 | `??1CLanguageDialog@@UAE@XZ` | 0x0048a5b0 | 120 | code | 9 | 00402bc0 | exact outside relocations; linked raw differs |
| 54 | `?DoDataExchange@CLanguageDialog@@MAEXPAVCDataExchange@@@Z` | 0x0048a650 | 46 | code | 2 | 00402c60 | exact outside relocations; linked raw differs |
| 55 | `?GetMessageMap@CLanguageDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x0048a690 | 6 | code | 1 | 00402ca0 | exact outside relocations; linked raw differs |
| 56 | `?OnInitDialog@CLanguageDialog@@MAEHXZ` | 0x0048a6b0 | 159 | code | 12 | 00402cc0 | exact outside relocations; linked raw differs |
| 57 | `?DoDataExchange@CWnd@@MAEXPAVCDataExchange@@@Z` | 0x0048a780 | 3 | code | 0 | 00401530 | exact raw (object and linked) |
| 58 | `?BeginModalState@CWnd@@UAEXXZ` | 0x0048a7a0 | 13 | code | 1 | 00401550 | exact outside relocations; linked raw differs |
| 59 | `?EndModalState@CWnd@@UAEXXZ` | 0x0048a7c0 | 13 | code | 1 | 00401570 | exact outside relocations; linked raw differs |
| 60 | `??_GCButton@@UAEPAXI@Z` | 0x0048a7e0 | 30 | code | 2 | 00402b60 | exact outside relocations; linked raw differs |
| 61 | `??_GCListBox@@UAEPAXI@Z` | 0x0048a810 | 30 | code | 2 | 00401590 | exact outside relocations; linked raw differs |
| 62 | `??_GCSliderCtrl@@UAEPAXI@Z` | 0x0048a840 | 30 | code | 2 | 004015c0 | exact outside relocations; linked raw differs |
| 63 | `?messageMap@CWarpToPhaseDialog@@1UAFX_MSGMAP@@B` | 0x006f07f0 | 8 | data | — | 0043c000 | all pointer-masked (8 reloc bytes) |
| 64 | `?_messageEntries@CWarpToPhaseDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f07f8 | 24 | data | — | 0043c008 | raw exact |
| 65 | `?messageMap@CConductDiplomacyDialog@@1UAFX_MSGMAP@@B` | 0x006f0810 | 8 | data | — | 0043c020 | all pointer-masked (8 reloc bytes) |
| 66 | `?_messageEntries@CConductDiplomacyDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f0818 | 24 | data | — | 0043c028 | raw exact |
| 67 | `?messageMap@CSwitchGPsDialog@@1UAFX_MSGMAP@@B` | 0x006f0830 | 8 | data | — | 0043c040 | all pointer-masked (8 reloc bytes) |
| 68 | `?_messageEntries@CSwitchGPsDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f0838 | 24 | data | — | 0043c048 | raw exact |
| 69 | `?messageMap@CRunOffTurnsDialog@@1UAFX_MSGMAP@@B` | 0x006f0850 | 8 | data | — | 0043c060 | all pointer-masked (8 reloc bytes) |
| 70 | `?_messageEntries@CRunOffTurnsDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f0858 | 24 | data | — | 0043c068 | raw exact |
| 71 | `?messageMap@CPeekAtDibDialog@@1UAFX_MSGMAP@@B` | 0x006f0870 | 8 | data | — | 0043c080 | all pointer-masked (8 reloc bytes) |
| 72 | `?_messageEntries@CPeekAtDibDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f0878 | 72 | data | — | 0043c088 | exact outside relocations (64/64 unmasked) |
| 73 | `?messageMap@CPenniesFromHeavenDialog@@1UAFX_MSGMAP@@B` | 0x006f08c0 | 8 | data | — | 0043c0d0 | all pointer-masked (8 reloc bytes) |
| 74 | `?_messageEntries@CPenniesFromHeavenDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f08c8 | 24 | data | — | 0043c0d8 | raw exact |
| 75 | `?messageMap@CPickAPeekDialog@@1UAFX_MSGMAP@@B` | 0x006f08e0 | 8 | data | — | 0043c0f0 | all pointer-masked (8 reloc bytes) |
| 76 | `?_messageEntries@CPickAPeekDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f08e8 | 24 | data | — | 0043c0f8 | raw exact |
| 77 | `?messageMap@CPeekAtGWorld1Dialog@@1UAFX_MSGMAP@@B` | 0x006f0900 | 8 | data | — | 0043c110 | all pointer-masked (8 reloc bytes) |
| 78 | `?_messageEntries@CPeekAtGWorld1Dialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f0908 | 24 | data | — | 0043c118 | raw exact |
| 79 | `?messageMap@CLanguageDialog@@1UAFX_MSGMAP@@B` | 0x006f0920 | 8 | data | — | 0043c130 | all pointer-masked (8 reloc bytes) |
| 80 | `?_messageEntries@CLanguageDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f0928 | 24 | data | — | 0043c138 | raw exact |
| 81 | `??_7CWarpToPhaseDialog@@6B@` | 0x006f09a8 | 224 | data | — | 0043c198 | all pointer-masked (224 reloc bytes) |
| 82 | `??_7CSplitDialog@@6B@` | 0x006f0ab8 | 224 | data | — | 0043c2a8 | all pointer-masked (224 reloc bytes) |
| 83 | `??_7CConductDiplomacyDialog@@6B@` | 0x006f0bc8 | 224 | data | — | 0043c3b8 | all pointer-masked (224 reloc bytes) |
| 84 | `??_7CSwitchGPsDialog@@6B@` | 0x006f0cd8 | 224 | data | — | 0043c4c8 | all pointer-masked (224 reloc bytes) |
| 85 | `??_7CRunOffTurnsDialog@@6B@` | 0x006f0de8 | 224 | data | — | 0043c5d8 | all pointer-masked (224 reloc bytes) |
| 86 | `??_7CPeekAtDibDialog@@6B@` | 0x006f0ef8 | 224 | data | — | 0043c6e8 | all pointer-masked (224 reloc bytes) |
| 87 | `??_7CPenniesFromHeavenDialog@@6B@` | 0x006f1008 | 224 | data | — | 0043c7f8 | all pointer-masked (224 reloc bytes) |
| 88 | `??_7CPickAPeekDialog@@6B@` | 0x006f1118 | 216 | data | — | 0043c908 | all pointer-masked (216 reloc bytes) |
| 89 | `??_7CPeekAtGWorld1Dialog@@6B@` | 0x006f1220 | 224 | data | — | 0043ca10 | all pointer-masked (224 reloc bytes) |
| 90 | `??_7CLanguageDialog@@6B@` | 0x006f1330 | 224 | data | — | 0043cb20 | all pointer-masked (224 reloc bytes) |

Object comparison: 62/62 exact outside relocation masks, 3,032/3,032 unmasked bytes
equal, 1,124 relocation bytes; raw exact 3 (3-byte empty `DoDataExchange` for
CPeekAtDibDialog, `OnLButtonDblClk`, and `CWnd::DoDataExchange`). Linked comparison:
3/62 raw exact at the same three 3-byte functions (9 bytes; exact with padding 3/3 = 48
padded bytes at pad 16); the other 59 linked functions contain host-link-dependent
addresses/calls and are not raw exact. Gaps: 2/2 compared gaps exact (32 bytes);
1 layout difference (the gap after `DoDataExchange@CPeekAtDibDialog` is 16 bytes in the
target but 240 in the host map because the host link places the next COMDAT/helper
differently). Data: 28/28 accounted for; 256/256 unmasked bytes equal; 9/28 exact
outside relocation masks (8 empty message-entry sentinels raw exact + CPeekAtDibDialog
entries 64/64 unmasked with 8 masked pfn bytes), 19/28 fully pointer-masked (9 message
maps 8 B each + 10 vtables 224/216 B each, 0 unmasked bytes); no missing data rows.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest (both builds):
  `49c2d61435e068800f63bc4ba81249177f94eba75192eb032ea3c52b9617fc90`
- Object (functions): 62 functions, compared 62/62, missing 0, exact outside relocations
  62/62, raw exact 3, bytes compared 3,032, equal 3,032, relocation bytes 1,124.
- Linked (functions): compared 62/62, missing 0, exact 3/62, exact bytes 9, exact with
  padding 3/62 (48 padded bytes). Non-raw-exact linked rows differ only in
  link-dependent addresses/call relocations where applicable.
- Gaps: compared 2/2, exact 2/2, exact bytes 32, layout differences 1.
- Data: 28 objects, missing 0, bytes compared 256, equal 256, raw exact 8, exact outside
  relocations 9, relocation bytes 2,312; linked data addresses in build-a:
  message maps `0x43c000..0x43c130`, entries `0x43c008..0x43c138`, vtables
  `0x43c198..0x43cb20`.

## Two-build comparison

Builds were run sequentially with `/O2 /Ob2`, tags `chdl-a` and `chdl-b` at least 4
seconds apart, into clean output directories, with `D:\chdl\` staging and `D:\chdl\tmp`
temp, then copied to `build-a/` and `build-b/`.

- `build-a/CheatDialogs.obj`: 54,710 bytes, SHA-256
  `b506e9ff8f5970a3f2fcc7e17526f3b7f4e36a2d38cb7783c74493fc4b52b759`
- `build-b/CheatDialogs.obj`: 54,710 bytes, SHA-256
  `0031b1e69b4a10082b8f2685f6958ba9b9c70292c3f0b0f8da34a89ed480d64a`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 341,504 bytes, SHA-256
  `c9dc681c09662af986a1a6d0bf1f4cb98838d3f973d7f76ff02430017f669e6d`
- `build-b/host.exe`: 341,504 bytes, SHA-256
  `cfdbcbb8f947d6fadd93071e6fca564239c0756b51aba94aae7a54d9b18ed8ae`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.obj`: 19,093 bytes, SHA-256
  `cae644fcf603205ad0c3e2d81f109d88aca13b218b300853d22b8910d22a2907`;
  `build-b/host.obj` SHA-256
  `7ea5e8ff5821fa6c7ce045c0d9d6d6dfad1b24a50920fd2ef973c92da876ecd4`
  (differs only at byte 4 timestamp)
- `build-a/host.map`: 302,716 bytes, SHA-256
  `07bc4e9b845ba169e399788629d91e31e2aa34509cbadf35aa80750a1807368d`;
  `build-b/host.map` SHA-256
  `dd2b6a119c2b01571367c0e4f432a8333e197a91a38e4800564b7847aeacbd0a`
  (differs only in map timestamp text bytes 30, 31, 51, 52)
- `cl.log`, `cl3.log` and the empty `link.log` are byte-identical between builds.

## Input audit

`input_audit_chdl_public.json`: 3 source files, 453 lines (audit count), 0 binary inputs,
0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0
sequences/bytes found in the reference, 0 string literals; 1 placeholder marker line
(the generated `host.cpp` header comment "placeholders, not compared"), 12 empty bodies
(candidate `DoDataExchange` bodies, `OnLButtonDblClk`, `CPeekAtDibDialog::DoDataExchange`,
`host.cpp` link stubs and inline class constructors/destructors in `decls.h`), and 7
constant-returning bodies (generated `CDib`/`CSplitDialog` host stubs). No reference
bytes, byte arrays, hex escapes, or inline assembly are embedded in the candidate
sources. No placeholder markers occur in `CheatDialogs.cpp` or `decls.h`.

## Exact ledger expectation

Expected coverage rows (90 rows: 62 code unique addresses + 28 data; `??_E` aliases
share entries with the listed canonical `??_G` rows; `??1CPickAPeekDialog` is the one
unlisted 5-byte tail-jump stub):

```
function 0x00489040 133 ??0CWarpToPhaseDialog@@QAE@PAVCWnd@@@Z
function 0x00489100 86 ??1CSplitDialog@@UAE@XZ
function 0x00489180 30 ??_GCSplitDialog@@UAEPAXI@Z
function 0x004891b0 30 ??_GCWarpToPhaseDialog@@UAEPAXI@Z
function 0x004891e0 120 ??1CWarpToPhaseDialog@@UAE@XZ
function 0x00489280 46 ?DoDataExchange@CWarpToPhaseDialog@@MAEXPAVCDataExchange@@@Z
function 0x004892c0 6 ?GetMessageMap@CWarpToPhaseDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x004892e0 109 ??0CConductDiplomacyDialog@@QAE@PAVCWnd@@@Z
function 0x00489370 30 ??_GCConductDiplomacyDialog@@UAEPAXI@Z
function 0x004893a0 104 ??1CConductDiplomacyDialog@@UAE@XZ
function 0x00489430 22 ?DoDataExchange@CConductDiplomacyDialog@@MAEXPAVCDataExchange@@@Z
function 0x00489460 6 ?GetMessageMap@CConductDiplomacyDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00489480 109 ??0CSwitchGPsDialog@@QAE@PAVCWnd@@@Z
function 0x00489510 30 ??_GCSwitchGPsDialog@@UAEPAXI@Z
function 0x00489540 104 ??1CSwitchGPsDialog@@UAE@XZ
function 0x004895d0 22 ?DoDataExchange@CSwitchGPsDialog@@MAEXPAVCDataExchange@@@Z
function 0x00489600 6 ?GetMessageMap@CSwitchGPsDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00489620 44 ??0CRunOffTurnsDialog@@QAE@PAVCWnd@@@Z
function 0x00489660 30 ??_GCRunOffTurnsDialog@@UAEPAXI@Z
function 0x00489690 86 ??1CRunOffTurnsDialog@@UAE@XZ
function 0x00489710 42 ?DoDataExchange@CRunOffTurnsDialog@@MAEXPAVCDataExchange@@@Z
function 0x00489750 6 ?GetMessageMap@CRunOffTurnsDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x00489770 74 ??0CPeekAtDibDialog@@QAE@PAVCWnd@@@Z
function 0x004897e0 30 ??_GCPeekAtDibDialog@@UAEPAXI@Z
function 0x00489810 117 ??1CPeekAtDibDialog@@UAE@XZ
function 0x004898b0 3 ?DoDataExchange@CPeekAtDibDialog@@MAEXPAVCDataExchange@@@Z
function 0x004898d0 6 ?GetMessageMap@CPeekAtDibDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x004898f0 881 ?OnPaint@CPeekAtDibDialog@@IAEXXZ
function 0x00489d50 70 ??1CPen@@UAE@XZ
function 0x00489dc0 70 ??1CBrush@@UAE@XZ
function 0x00489e30 30 ??_GCRgn@@UAEPAXI@Z
function 0x00489e60 70 ??1CRgn@@UAE@XZ
function 0x00489ed0 164 ?OnInitDialog@CPeekAtDibDialog@@MAEHXZ
function 0x00489fb0 3 ?OnLButtonDblClk@CPeekAtDibDialog@@IAEXIVCPoint@@@Z
function 0x00489fd0 123 ??0CPenniesFromHeavenDialog@@QAE@PAVCWnd@@@Z
function 0x0048a070 30 ??_GCPenniesFromHeavenDialog@@UAEPAXI@Z
function 0x0048a0a0 104 ??1CPenniesFromHeavenDialog@@UAE@XZ
function 0x0048a130 64 ?DoDataExchange@CPenniesFromHeavenDialog@@MAEXPAVCDataExchange@@@Z
function 0x0048a180 6 ?GetMessageMap@CPenniesFromHeavenDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x0048a1a0 50 ??0CPickAPeekDialog@@QAE@PAVCWnd@@@Z
function 0x0048a1f0 30 ??_GCPickAPeekDialog@@UAEPAXI@Z
function 0x0048a220 5 ??1CPickAPeekDialog@@UAE@XZ
function 0x0048a240 103 ?DoDataExchange@CPickAPeekDialog@@MAEXPAVCDataExchange@@@Z
function 0x0048a2d0 6 ?GetMessageMap@CPickAPeekDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x0048a2f0 24 ?OnInitDialog@CPickAPeekDialog@@MAEHXZ
function 0x0048a320 109 ??0CPeekAtGWorld1Dialog@@QAE@PAVCWnd@@@Z
function 0x0048a3b0 30 ??_GCPeekAtGWorld1Dialog@@UAEPAXI@Z
function 0x0048a3e0 104 ??1CPeekAtGWorld1Dialog@@UAE@XZ
function 0x0048a470 22 ?DoDataExchange@CPeekAtGWorld1Dialog@@MAEXPAVCDataExchange@@@Z
function 0x0048a4a0 6 ?GetMessageMap@CPeekAtGWorld1Dialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x0048a4c0 141 ??0CLanguageDialog@@QAE@PAVCWnd@@@Z
function 0x0048a580 30 ??_GCLanguageDialog@@UAEPAXI@Z
function 0x0048a5b0 120 ??1CLanguageDialog@@UAE@XZ
function 0x0048a650 46 ?DoDataExchange@CLanguageDialog@@MAEXPAVCDataExchange@@@Z
function 0x0048a690 6 ?GetMessageMap@CLanguageDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x0048a6b0 159 ?OnInitDialog@CLanguageDialog@@MAEHXZ
function 0x0048a780 3 ?DoDataExchange@CWnd@@MAEXPAVCDataExchange@@@Z
function 0x0048a7a0 13 ?BeginModalState@CWnd@@UAEXXZ
function 0x0048a7c0 13 ?EndModalState@CWnd@@UAEXXZ
function 0x0048a7e0 30 ??_GCButton@@UAEPAXI@Z
function 0x0048a810 30 ??_GCListBox@@UAEPAXI@Z
function 0x0048a840 30 ??_GCSliderCtrl@@UAEPAXI@Z
data 0x006f07f0 8 ?messageMap@CWarpToPhaseDialog@@1UAFX_MSGMAP@@B
data 0x006f07f8 24 ?_messageEntries@CWarpToPhaseDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f0810 8 ?messageMap@CConductDiplomacyDialog@@1UAFX_MSGMAP@@B
data 0x006f0818 24 ?_messageEntries@CConductDiplomacyDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f0830 8 ?messageMap@CSwitchGPsDialog@@1UAFX_MSGMAP@@B
data 0x006f0838 24 ?_messageEntries@CSwitchGPsDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f0850 8 ?messageMap@CRunOffTurnsDialog@@1UAFX_MSGMAP@@B
data 0x006f0858 24 ?_messageEntries@CRunOffTurnsDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f0870 8 ?messageMap@CPeekAtDibDialog@@1UAFX_MSGMAP@@B
data 0x006f0878 72 ?_messageEntries@CPeekAtDibDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f08c0 8 ?messageMap@CPenniesFromHeavenDialog@@1UAFX_MSGMAP@@B
data 0x006f08c8 24 ?_messageEntries@CPenniesFromHeavenDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f08e0 8 ?messageMap@CPickAPeekDialog@@1UAFX_MSGMAP@@B
data 0x006f08e8 24 ?_messageEntries@CPickAPeekDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f0900 8 ?messageMap@CPeekAtGWorld1Dialog@@1UAFX_MSGMAP@@B
data 0x006f0908 24 ?_messageEntries@CPeekAtGWorld1Dialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f0920 8 ?messageMap@CLanguageDialog@@1UAFX_MSGMAP@@B
data 0x006f0928 24 ?_messageEntries@CLanguageDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data 0x006f09a8 224 ??_7CWarpToPhaseDialog@@6B@
data 0x006f0ab8 224 ??_7CSplitDialog@@6B@
data 0x006f0bc8 224 ??_7CConductDiplomacyDialog@@6B@
data 0x006f0cd8 224 ??_7CSwitchGPsDialog@@6B@
data 0x006f0de8 224 ??_7CRunOffTurnsDialog@@6B@
data 0x006f0ef8 224 ??_7CPeekAtDibDialog@@6B@
data 0x006f1008 224 ??_7CPenniesFromHeavenDialog@@6B@
data 0x006f1118 216 ??_7CPickAPeekDialog@@6B@
data 0x006f1220 224 ??_7CPeekAtGWorld1Dialog@@6B@
data 0x006f1330 224 ??_7CLanguageDialog@@6B@
```

Expected status: **complete**. All 62 code members are exact outside relocation sites
in the compiler object; all 28 data rows are represented and match outside relocation
masks (8 empty sentinels raw exact, CPeekAtDibDialog entries 64/64 unmasked, message
maps and vtables fully pointer-masked as expected). In the host-linked evidence only the
three 3-byte raw-exact functions are raw exact because all other linked rows contain
host-address relocations, as in project precedents.

## Unresolved mismatches

None known for the module scope: 62/62 code members exact outside relocations in the
object (0 missing), 28/28 data rows represented with layouts/values matching outside
relocation masks (256/256 unmasked bytes equal), and both builds identical apart from
timestamps. The only non-exact linked bytes are the expected host-link address/call
relocations; the one recorded linked gap layout difference after
`DoDataExchange@CPeekAtDibDialog` is due to host COMDAT ordering and is not compared.
