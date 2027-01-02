# UTestDialogs.obj module result (private, complete)

Complete reconstruction: all 43 unique code members (51 map code rows: 27 public + 24 COMDAT; 8 `??_E`/`??_G` alias pairs share addresses, leaving 43 starts) reproduce the pinned image outside relocation sites in the compiler object: 43/43 `exact_outside_relocations`, 4,141/4,141 unmasked bytes equal (5,609 target code bytes total), 1,468 relocation bytes, 0 missing members; 1 function is raw exact (`?StuffValues@TGameSetupDialog@@UAEXXZ`, 1 B). The 34 run4-listed functions total 5,564 body bytes; the 9 unlisted entries are nine 5-byte tail jumps: the eight `??1T*` destructors plus `?Close@TGameSetupDialog@@UAEXXZ` at `0x641220` (all absent from run4). All 25 file-backed data rows are accounted for and match outside relocation masks: 286/286 unmasked bytes equal; the 9 class-name/source strings are raw exact (190 bytes), the 8 `CRuntimeClass` records match outside their 3 pointer fields (96/96 unmasked bytes), and the 8 vtables (six of 424 B, TMapEditCluster 464 B, TAutomatedPlayDialog 420 B; 3,428 bytes total) are fully pointer-masked in the linked host (0 unmasked bytes each; tool `exact_outside_masks: false` by the same rule as earlier modules). There are no BSS map symbols, initializers or static destructor wrappers in this unit. The two clean builds agree apart from COFF/PE/map timestamps. No unresolved reconstruction mismatches remain.

## Placement verification

- `units.py UTestDialogs.obj`: code 51 rows (pubs 27, comdat 24), data 25 rows, shift `0xf030` support 42 (alternatives `0xc190:43`, `0x4950:38`), apparent image `0x641120..0x642f61` (7,745 B), listed 34, on symbols 42, bodies 5,564 B.
- The code shift `0xf030` is exact for all 43 unique map code starts: 34 are run4-listed entries at `0x641120..0x642ef0` (bodies 5,564 B), and the 9 unlisted starts are 5-byte tail-jump stubs (`0x6411e0`, `0x641220`, `0x641310`, `0x641440`, `0x641720`, `0x641d10`, `0x642470`, `0x6428d0`, `0x642eb0`). The eight `??1T*` destructors jump to `TView::~TView`; `TGameSetupDialog::Close` jumps to `TView::Close`. Module bodies total 5,609 B inside the 7,745 B span; all gaps are padding (`0x90`/`0xCC`/`0x00`), no hidden code, and the following unit starts after `0x642f61` (the 16-byte aligned gap after the last function matches in the linked build).
- Map data shifts (map -> image): rdata `+0xf1f8` puts the 8 `CRuntimeClass` records at `0x712ce8..0x712da8` (24 B each: name pointer, size 100 except TMapEditCluster 140, schema 0xffff, `CreateObject` pointer via ILT, base `?classTDialogView`/`?classTCluster`, next null) and the 8 vtables at `0x712e10` (TGameSetupDialog, 106 slots/424 B), `0x713010` (TMapEditCluster, 116 slots/464 B), `0x713240`, `0x713440`, `0x713640`, `0x713840`, `0x713a40` (each 106 slots/424 B), and `0x713c40` (TAutomatedPlayDialog, 105 slots/420 B). Segment-3 data shift `+0x10348` puts the 9 strings at `0x7516bc..0x7517a2` (lengths 21, 19, 16, 25, 20, 22, 16, 17, 34 B). All 16 segment-2 and 9 segment-3 map symbols are the module's data rows; no BSS rows.
- The object also emits compiler/MFC COMDAT definitions (the usual `TDialogView`/`TView`/`TCluster` helper COMDATs and MFC inline destructors) and the string literal pool (`Nil Pointer`, `Failure`, source path); they are not map symbols of this unit, same pattern as earlier modules.

## File inventory

Module tree (`.local/m5/modules/utestdialogs/`):

- `src/decls.h` — private declarations: copied base declarations for `TObject`/`TEventHandler`/`TView`/`TControl`/`TStaticText`/`TEditText`/`TNumberText`/`TCluster`, plus `TDialogView` (inline constructor `TView::TView()` + `Break(McAppToys.h,34)`, inline `CreateDrawingEnvironment`), the eight `T*Dialog` classes with `DECLARE_DYNCREATE`, the external stand-ins `TCountry`, `TDiplomacyMgr` (relationship/treaty tables at +0x1e0/+0x5a8, direct `SetRelationship(short,short,short)`/`GetStatus(short,short)`), `TTradeMgr` (virtual slot 0x54 `GetCost(short)`), `TMinorSource` (virtual slot 0xe0 `GetValue(short)`), `TSimMgr` (slot 0x44 `s17()`, field +8), global arrays/pointers and the `UDLG_FILE` source-path literal.
- `src/UTestDialogs.cpp` — all 43 code definitions in target order, the 8 runtime-class `IMPLEMENT_DYNCREATE` pairs and the 8 class vtables, `TGameSetupDialog::Close/StuffValues`, `TMapEditCluster::DoEvent`, `TMinorTradeBidsDialog::StuffValues`, `TRelationshipDialog::Close/StuffValues`, `TMinorRelationshipDialog::Close/StuffValues`, `TGPTreatyDialog::StuffValues`, `TMinorTreatyDialog::StuffValues`, `TAutomatedPlayDialog::Close`.
- `src/host.cpp` — link driver with external base-class/vtable/class-record stubs plus the dialog external globals/helper method stubs and `main`; no candidate module code.
- `compile.sh`, `build.sh` — isolated `D:\utdl\` staging (`/mnt/c/Temp/openimp2/src-d/utdl/`), `D:\utdl\tmp` temp, tags `utdl-a`/`utdl-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and link line `LINK /NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe UTestDialogs.obj host.obj nafxcw.lib winmm.lib user32.lib`.
- `members.py`, `members.json` — 68 rows: 43 code + 25 data.
- `build-a/`, `build-b/` — copied build directories (`UTestDialogs.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `utdl-a.json`, `utdl-a-public.json`, `utdl-b.json`, `utdl-b-public.json`
- `reports-utdl-a/` (68 linked reports), `reports-utdl-b/` (68 linked reports)
- `input_audit_utdl_private.json`, `input_audit_utdl_public.json`

## Reconstructed source shapes

- Seven dialog classes derive from `TDialogView`; `TMapEditCluster` derives from `TCluster`. `TDialogView` inherits the 105-slot `TView` vtable (420 B) and adds no new slots; each dialog with `StuffValues` appends it as slot 105 (106 slots/424 B). `TAutomatedPlayDialog` only overrides `Close`, remaining 105 slots/420 B. `TMapEditCluster` inherits the `TCluster` 116-slot/464 B vtable and adds no new slots (overrides `DoEvent` at slot 15). Class sizes are 0x64 for the `TDialogView` dialogs and 0x8c for `TMapEditCluster`.
- `TGameSetupDialog`: `Close()` tail-jumps to `TView::Close`; `StuffValues()` is an empty 1-byte `ret`. `TMapEditCluster::DoEvent` forwards `(code,sender,event)` to `TCluster::DoEvent`.
- `TMinorTradeBidsDialog::StuffValues`: finds the `'Cost'` subview (`0x436f7374`), errors at line 377, loops 28 resource IDs from `gResourceIDs[]` (`0x74a568`) and sets each `TNumberText` via `gTradeMgr->GetCost(short)` (`SetValue(value,0)`), then loops 16 `gMinors[]` rows keyed by `gMinorIDs[]` (`0x712c78`, `'m7  '..'m22 '`) with error line 393; for each 28 resource cell it calls `SetEnable(0)`, writes `TNumberText::min_ = -1` (+0xa8), and `SetValue(gMinorSources[i]->GetValue(short),0)`. The `gMinorSources` pointer loop (`TMinorSource **`) reproduces the target's separate pointer induction.
- `TRelationshipDialog::Close/StuffValues`, `TMinorRelationshipDialog::Close/StuffValues`, `TGPTreatyDialog::StuffValues`, `TMinorTreatyDialog::StuffValues`: fill 6x6 great-power / 16x6 minor matrices from `gGreatPowers[6]` (`0x760648`) and `gMinors[16]` (`0x760660`), calling `FindSubView` with IDs `gGPIDs[]` (`0x712c40`, `'GP0 '..'GP5 '`), `gRGPIDs[]` (`0x712cb8`, `'rGP0'..'rGP5'`), `gMinorIDs[]` and child IDs `'nam0'+i` (`0x6e616d30`) on containers `'hori'/'vert'` (GP treaty/relationship) or `'wor1'/'wor2'` and `'loc1'/'loc2'` (minor relationship/treaty: 6 GP names and 8+8 minor names). Direct relationship table reads use `gDiplomacyMgr->relationships[j][i]` at +0x1e0 (minor index +6); treaty-status lookups call the out-of-line `gDiplomacyMgr->GetStatus(j,i)` (target `0x525cc0`). Matrix branches use `cell->Show(0,1)` outside the lower triangle, otherwise `SetValue(...,0)` and `ViewEnable(gFlag610/0,0)`; labels use `CStr255 text` + `TCountry::GetName`. All `Break` line immediates and error checks (`MessageBox(0,"Nil Pointer","Failure",MB_ICONWARNING)`) match target source lines 444..846.
- `TAutomatedPlayDialog::Close`: finds `'num '` (`0x6e756d20`), error line 846, reads `short value = (short)num->GetValue()`, stores it in the global short at target `0x7606e4`, copies `gSimMgr->field8_` into the global short at target `0x74fd1c`, calls virtual slot 0x44 on `gSimMgr` when `value > 0`, then `TView::Close`.
- External globals stand-ins in host: `gGreatPowers[6]`, `gMinors[16]`, `gMinorSources[16]`, `gDiplomacyMgr`, `gTradeMgr`, `gSimMgr`, `gResourceIDs[28]`, ID arrays `gGPIDs[6]`/`gMinorIDs[16]`/`gRGPIDs[6]`, `gFlag610`, `gShort6e4`, `gShortFD1C`.

## Evidence summaries (builds a and b identical counts)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Object (functions): 43 functions, compared 43/43, missing 0, exact outside relocations **43/43**, raw exact 1/43, bytes compared 4,141, bytes equal 4,141, relocation bytes 1,468 (5,609 total target code bytes; 43/43 equal unmasked bytes).
- Linked (functions, `--pad 16`): compared 43/43, missing 0, raw exact 1/43 (`?StuffValues@TGameSetupDialog@@UAEXXZ`, 1 byte), exact bytes 1, exact with padding 1/43 (16 bytes), gaps compared 1, exact 1, layout differences 0. All other linked rows differ only at host-relocated call/address immediates as in project precedents.
- Data (linked): 25 objects, missing 0, bytes compared 286, bytes equal 286, raw exact 9/25 (the 9 strings), exact outside relocations **17/25** (8 `CRuntimeClass` records + 9 strings), relocation bytes 3,524 (8 vtables fully pointer-masked, 0 unmasked bytes each; 286/286 unmasked bytes equal).
- Identity hashes: module scope `286f18916da321512c1713e719e43ba737481e639858e95436cda0e691839c11`; build-a object `5c143d5d2f4780a6cfb3c67291e5a1f2967a6758b2a85fe4585e80adbc030315` / build `bd49f5711d5c1c9f864d162b601cbf505790d3608aba500a57e3c01896a4c1b0`; build-b object `00dff469682157e3ea6e24f0e2fda1fe5dd101888c6db1c21b2f451b1bcb7bb0` / build `7f41f58b66466f3402e322d755c097da3dc55bca3b577e5343233ee8a70d0758`.

## Builds and hashes

Both built with VC 5.0 SP3 (`/O2 /Ob2`), tags `utdl-a` and `utdl-b` 4 s apart, in isolated `D:\utdl` scratch with `D:\utdl\tmp`; copied to `build-a/` and `build-b/`.

| Artifact | SHA-256 |
|----------|---------|
| `build-a/UTestDialogs.obj` | `5c143d5d2f4780a6cfb3c67291e5a1f2967a6758b2a85fe4585e80adbc030315` |
| `build-b/UTestDialogs.obj` | `00dff469682157e3ea6e24f0e2fda1fe5dd101888c6db1c21b2f451b1bcb7bb0` |
| `build-a/host.exe` | `bd49f5711d5c1c9f864d162b601cbf505790d3608aba500a57e3c01896a4c1b0` |
| `build-b/host.exe` | `7f41f58b66466f3402e322d755c097da3dc55bca3b577e5343233ee8a70d0758` |
| `build-a/host.obj` | `bc44346ede0d9b57e2f7d2333e3bb067abb2ddbd31d8cc8b9cf954676e1d4914` |
| `build-b/host.obj` | `68cfc7d55770f23bd4c09df94fe341b443257dc16172b7ff34cbfec7eb4093a2` |
| `build-a/host.map` | `2bcb22a0ac8e8f68d3c91444a5bdf2a7f7ddd8e19100ac01471b9bef603f6bb4` |
| `build-b/host.map` | `a13ecd82781f7360eaabae68e20d25cd4bbb4734b628762edc3774907cbc1c33` |

`build-a` vs `build-b` differ only at the COFF timestamp fields (UTestDialogs.obj/host.obj offset 4, host.exe offset 184), the linker map timestamp text (bytes 31, 51) and host.ilk timestamp/checksum bytes; `cl.log`, `cl3.log` and `link.log` are byte-identical.

## Input audit

`input_audit_utdl_public.json`: 3 source files, 2,829 audit lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences/bytes found in the reference, 53 string literals all 53 present in the reference, 53 placeholder marker lines (the copied base-class/host comments and header notes; `UTestDialogs.cpp` has 0 marker lines), 251 empty bodies and 79 constant-returning bodies (the external base-class/declaration stubs in `host.cpp`/`decls.h` plus the candidate `TGameSetupDialog::StuffValues` empty body and host stubs). No reference bytes, byte arrays, hex escapes or inline assembly are embedded in the candidate sources.

## Exact ledger expectation

No ledger was edited here (private track). Expected coverage rows (68 rows: 43 code unique addresses + 25 data; `??_E` aliases share entries with canonical `??_G` rows; the 9 unlisted 5-byte stubs are listed below):

```
function 0x00641120 106 ?CreateObject@TGameSetupDialog@@SGPAVCObject@@XZ
function 0x006411b0 30 ??_GTGameSetupDialog@@UAEPAXI@Z
function 0x006411e0 5 ??1TGameSetupDialog@@UAE@XZ
function 0x00641200 6 ?GetRuntimeClass@TGameSetupDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00641220 5 ?Close@TGameSetupDialog@@UAEXXZ
function 0x00641240 1 ?StuffValues@TGameSetupDialog@@UAEXXZ
function 0x00641260 83 ?CreateObject@TMapEditCluster@@SGPAVCObject@@XZ
function 0x006412e0 30 ??_GTMapEditCluster@@UAEPAXI@Z
function 0x00641310 5 ??1TMapEditCluster@@UAE@XZ
function 0x00641330 6 ?GetRuntimeClass@TMapEditCluster@@UBEPAUCRuntimeClass@@XZ
function 0x00641350 23 ?DoEvent@TMapEditCluster@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
function 0x00641380 106 ?CreateObject@TMinorTradeBidsDialog@@SGPAVCObject@@XZ
function 0x00641410 30 ??_GTMinorTradeBidsDialog@@UAEPAXI@Z
function 0x00641440 5 ??1TMinorTradeBidsDialog@@UAE@XZ
function 0x00641460 6 ?GetRuntimeClass@TMinorTradeBidsDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00641480 378 ?StuffValues@TMinorTradeBidsDialog@@UAEXXZ
function 0x00641660 106 ?CreateObject@TRelationshipDialog@@SGPAVCObject@@XZ
function 0x006416f0 30 ??_GTRelationshipDialog@@UAEPAXI@Z
function 0x00641720 5 ??1TRelationshipDialog@@UAE@XZ
function 0x00641740 6 ?GetRuntimeClass@TRelationshipDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00641760 260 ?Close@TRelationshipDialog@@UAEXXZ
function 0x006418c0 716 ?StuffValues@TRelationshipDialog@@UAEXXZ
function 0x00641c50 106 ?CreateObject@TMinorRelationshipDialog@@SGPAVCObject@@XZ
function 0x00641ce0 30 ??_GTMinorRelationshipDialog@@UAEPAXI@Z
function 0x00641d10 5 ??1TMinorRelationshipDialog@@UAE@XZ
function 0x00641d30 6 ?GetRuntimeClass@TMinorRelationshipDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00641d50 263 ?Close@TMinorRelationshipDialog@@UAEXXZ
function 0x00641eb0 1020 ?StuffValues@TMinorRelationshipDialog@@UAEXXZ
function 0x006423b0 106 ?CreateObject@TGPTreatyDialog@@SGPAVCObject@@XZ
function 0x00642440 30 ??_GTGPTreatyDialog@@UAEPAXI@Z
function 0x00642470 5 ??1TGPTreatyDialog@@UAE@XZ
function 0x00642490 6 ?GetRuntimeClass@TGPTreatyDialog@@UBEPAUCRuntimeClass@@XZ
function 0x006424b0 685 ?StuffValues@TGPTreatyDialog@@UAEXXZ
function 0x00642810 106 ?CreateObject@TMinorTreatyDialog@@SGPAVCObject@@XZ
function 0x006428a0 30 ??_GTMinorTreatyDialog@@UAEPAXI@Z
function 0x006428d0 5 ??1TMinorTreatyDialog@@UAE@XZ
function 0x006428f0 6 ?GetRuntimeClass@TMinorTreatyDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00642910 992 ?StuffValues@TMinorTreatyDialog@@UAEXXZ
function 0x00642df0 106 ?CreateObject@TAutomatedPlayDialog@@SGPAVCObject@@XZ
function 0x00642e80 30 ??_GTAutomatedPlayDialog@@UAEPAXI@Z
function 0x00642eb0 5 ??1TAutomatedPlayDialog@@UAE@XZ
function 0x00642ed0 6 ?GetRuntimeClass@TAutomatedPlayDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00642ef0 113 ?Close@TAutomatedPlayDialog@@UAEXXZ
data 0x00712ce8 24 ?classTGameSetupDialog@TGameSetupDialog@@2UCRuntimeClass@@B
data 0x00712d00 24 ?classTMapEditCluster@TMapEditCluster@@2UCRuntimeClass@@B
data 0x00712d18 24 ?classTMinorTradeBidsDialog@TMinorTradeBidsDialog@@2UCRuntimeClass@@B
data 0x00712d30 24 ?classTRelationshipDialog@TRelationshipDialog@@2UCRuntimeClass@@B
data 0x00712d48 24 ?classTMinorRelationshipDialog@TMinorRelationshipDialog@@2UCRuntimeClass@@B
data 0x00712d60 24 ?classTGPTreatyDialog@TGPTreatyDialog@@2UCRuntimeClass@@B
data 0x00712d78 24 ?classTMinorTreatyDialog@TMinorTreatyDialog@@2UCRuntimeClass@@B
data 0x00712d90 24 ?classTAutomatedPlayDialog@TAutomatedPlayDialog@@2UCRuntimeClass@@B
data 0x00712e10 424 ??_7TGameSetupDialog@@6B@
data 0x00713010 464 ??_7TMapEditCluster@@6B@
data 0x00713240 424 ??_7TMinorTradeBidsDialog@@6B@
data 0x00713440 424 ??_7TRelationshipDialog@@6B@
data 0x00713640 424 ??_7TMinorRelationshipDialog@@6B@
data 0x00713840 424 ??_7TGPTreatyDialog@@6B@
data 0x00713a40 424 ??_7TMinorTreatyDialog@@6B@
data 0x00713c40 420 ??_7TAutomatedPlayDialog@@6B@
data 0x007516bc 21 ??_C@_0BF@DJCI@TAutomatedPlayDialog?$AA@
data 0x007516d8 19 ??_C@_0BD@EMPF@TMinorTreatyDialog?$AA@
data 0x007516f0 16 ??_C@_0BA@LKBB@TGPTreatyDialog?$AA@
data 0x00751704 25 ??_C@_0BJ@CHOE@TMinorRelationshipDialog?$AA@
data 0x00751724 20 ??_C@_0BE@OPPC@TRelationshipDialog?$AA@
data 0x0075173c 22 ??_C@_0BG@BIJC@TMinorTradeBidsDialog?$AA@
data 0x00751758 16 ??_C@_0BA@HOIC@TMapEditCluster?$AA@
data 0x0075176c 17 ??_C@_0BB@BLPI@TGameSetupDialog?$AA@
data 0x00751780 34 ??_C@_0CC@KEJH@D?3?2Epsilon?2Cross?2UTestDialogs?4cp@
```

Expected status: **complete** — all 43 code members exact outside relocation sites in the compiler object; all 25 data rows represented and matching outside relocation masks (9 strings raw exact, 8 class records 96/96 unmasked, 8 vtables fully pointer-masked); the host-linked raw-exact count is 1/43 only because the other functions contain host-address relocations, as in project precedents.

## Member table (68 rows: 43 code + 25 data)

| # | name | entry | size | kind | object outside relocs | reloc sites | linked (host) |
|---|------|-------|------|------|-----------------------|-------------|---------------|
| 1 | `?CreateObject@TGameSetupDialog@@SGPAVCObject@@XZ` | 0x00641120 | 106 | code | 66/66 | 10 | 00402130, raw diff (reloc) |
| 2 | `??_GTGameSetupDialog@@UAEPAXI@Z` | 0x006411b0 | 30 | code | 22/22 | 2 | 004022d0, raw diff (reloc) |
| 3 | `??1TGameSetupDialog@@UAE@XZ` | 0x006411e0 | 5 | code | 1/1 | 1 | 00402300, raw diff (reloc) |
| 4 | `?GetRuntimeClass@TGameSetupDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00641200 | 6 | code | 2/2 | 1 | 00402320, raw diff (reloc) |
| 5 | `?Close@TGameSetupDialog@@UAEXXZ` | 0x00641220 | 5 | code | 1/1 | 1 | 00402340, raw diff (reloc) |
| 6 | `?StuffValues@TGameSetupDialog@@UAEXXZ` | 0x00641240 | 1 | code | 1/1 | 0 | 00402360, raw exact |
| 7 | `?CreateObject@TMapEditCluster@@SGPAVCObject@@XZ` | 0x00641260 | 83 | code | 55/55 | 7 | 00402380, raw diff (reloc) |
| 8 | `??_GTMapEditCluster@@UAEPAXI@Z` | 0x006412e0 | 30 | code | 22/22 | 2 | 00402400, raw diff (reloc) |
| 9 | `??1TMapEditCluster@@UAE@XZ` | 0x00641310 | 5 | code | 1/1 | 1 | 00402430, raw diff (reloc) |
| 10 | `?GetRuntimeClass@TMapEditCluster@@UBEPAUCRuntimeClass@@XZ` | 0x00641330 | 6 | code | 2/2 | 1 | 00402450, raw diff (reloc) |
| 11 | `?DoEvent@TMapEditCluster@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x00641350 | 23 | code | 19/19 | 1 | 00402470, raw diff (reloc) |
| 12 | `?CreateObject@TMinorTradeBidsDialog@@SGPAVCObject@@XZ` | 0x00641380 | 106 | code | 66/66 | 10 | 004024a0, raw diff (reloc) |
| 13 | `??_GTMinorTradeBidsDialog@@UAEPAXI@Z` | 0x00641410 | 30 | code | 22/22 | 2 | 00402530, raw diff (reloc) |
| 14 | `??1TMinorTradeBidsDialog@@UAE@XZ` | 0x00641440 | 5 | code | 1/1 | 1 | 00402560, raw diff (reloc) |
| 15 | `?GetRuntimeClass@TMinorTradeBidsDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00641460 | 6 | code | 2/2 | 1 | 00402580, raw diff (reloc) |
| 16 | `?StuffValues@TMinorTradeBidsDialog@@UAEXXZ` | 0x00641480 | 378 | code | 314/314 | 16 | 004025a0, raw diff (reloc) |
| 17 | `?CreateObject@TRelationshipDialog@@SGPAVCObject@@XZ` | 0x00641660 | 106 | code | 66/66 | 10 | 00402780, raw diff (reloc) |
| 18 | `??_GTRelationshipDialog@@UAEPAXI@Z` | 0x006416f0 | 30 | code | 22/22 | 2 | 00402810, raw diff (reloc) |
| 19 | `??1TRelationshipDialog@@UAE@XZ` | 0x00641720 | 5 | code | 1/1 | 1 | 00402840, raw diff (reloc) |
| 20 | `?GetRuntimeClass@TRelationshipDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00641740 | 6 | code | 2/2 | 1 | 00402860, raw diff (reloc) |
| 21 | `?Close@TRelationshipDialog@@UAEXXZ` | 0x00641760 | 260 | code | 192/192 | 17 | 00402880, raw diff (reloc) |
| 22 | `?StuffValues@TRelationshipDialog@@UAEXXZ` | 0x006418c0 | 716 | code | 548/548 | 42 | 004029e0, raw diff (reloc) |
| 23 | `?CreateObject@TMinorRelationshipDialog@@SGPAVCObject@@XZ` | 0x00641c50 | 106 | code | 66/66 | 10 | 00402d90, raw diff (reloc) |
| 24 | `??_GTMinorRelationshipDialog@@UAEPAXI@Z` | 0x00641ce0 | 30 | code | 22/22 | 2 | 00402e20, raw diff (reloc) |
| 25 | `??1TMinorRelationshipDialog@@UAE@XZ` | 0x00641d10 | 5 | code | 1/1 | 1 | 00402e50, raw diff (reloc) |
| 26 | `?GetRuntimeClass@TMinorRelationshipDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00641d30 | 6 | code | 2/2 | 1 | 00402e70, raw diff (reloc) |
| 27 | `?Close@TMinorRelationshipDialog@@UAEXXZ` | 0x00641d50 | 263 | code | 195/195 | 17 | 00402e90, raw diff (reloc) |
| 28 | `?StuffValues@TMinorRelationshipDialog@@UAEXXZ` | 0x00641eb0 | 1020 | code | 788/788 | 58 | 00402ff0, raw diff (reloc) |
| 29 | `?CreateObject@TGPTreatyDialog@@SGPAVCObject@@XZ` | 0x006423b0 | 106 | code | 66/66 | 10 | 004034f0, raw diff (reloc) |
| 30 | `??_GTGPTreatyDialog@@UAEPAXI@Z` | 0x00642440 | 30 | code | 22/22 | 2 | 00403580, raw diff (reloc) |
| 31 | `??1TGPTreatyDialog@@UAE@XZ` | 0x00642470 | 5 | code | 1/1 | 1 | 004035b0, raw diff (reloc) |
| 32 | `?GetRuntimeClass@TGPTreatyDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00642490 | 6 | code | 2/2 | 1 | 004035d0, raw diff (reloc) |
| 33 | `?StuffValues@TGPTreatyDialog@@UAEXXZ` | 0x006424b0 | 685 | code | 529/529 | 39 | 004035f0, raw diff (reloc) |
| 34 | `?CreateObject@TMinorTreatyDialog@@SGPAVCObject@@XZ` | 0x00642810 | 106 | code | 66/66 | 10 | 00403950, raw diff (reloc) |
| 35 | `??_GTMinorTreatyDialog@@UAEPAXI@Z` | 0x006428a0 | 30 | code | 22/22 | 2 | 004039e0, raw diff (reloc) |
| 36 | `??1TMinorTreatyDialog@@UAE@XZ` | 0x006428d0 | 5 | code | 1/1 | 1 | 00403a10, raw diff (reloc) |
| 37 | `?GetRuntimeClass@TMinorTreatyDialog@@UBEPAUCRuntimeClass@@XZ` | 0x006428f0 | 6 | code | 2/2 | 1 | 00403a30, raw diff (reloc) |
| 38 | `?StuffValues@TMinorTreatyDialog@@UAEXXZ` | 0x00642910 | 992 | code | 760/760 | 58 | 00403a50, raw diff (reloc) |
| 39 | `?CreateObject@TAutomatedPlayDialog@@SGPAVCObject@@XZ` | 0x00642df0 | 106 | code | 66/66 | 10 | 00403f30, raw diff (reloc) |
| 40 | `??_GTAutomatedPlayDialog@@UAEPAXI@Z` | 0x00642e80 | 30 | code | 22/22 | 2 | 00403fc0, raw diff (reloc) |
| 41 | `??1TAutomatedPlayDialog@@UAE@XZ` | 0x00642eb0 | 5 | code | 1/1 | 1 | 00403ff0, raw diff (reloc) |
| 42 | `?GetRuntimeClass@TAutomatedPlayDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00642ed0 | 6 | code | 2/2 | 1 | 00404010, raw diff (reloc) |
| 43 | `?Close@TAutomatedPlayDialog@@UAEXXZ` | 0x00642ef0 | 113 | code | 77/77 | 9 | 00404030, raw diff (reloc) |
| 44 | `?classTGameSetupDialog@TGameSetupDialog@@2UCRuntimeClass@@B` | 0x00712ce8 | 24 | data | - | - | 00440000, exact outside relocs (12/12 unmasked) |
| 45 | `?classTMapEditCluster@TMapEditCluster@@2UCRuntimeClass@@B` | 0x00712d00 | 24 | data | - | - | 00440018, exact outside relocs (12/12 unmasked) |
| 46 | `?classTMinorTradeBidsDialog@TMinorTradeBidsDialog@@2UCRuntimeClass@@B` | 0x00712d18 | 24 | data | - | - | 00440030, exact outside relocs (12/12 unmasked) |
| 47 | `?classTRelationshipDialog@TRelationshipDialog@@2UCRuntimeClass@@B` | 0x00712d30 | 24 | data | - | - | 00440048, exact outside relocs (12/12 unmasked) |
| 48 | `?classTMinorRelationshipDialog@TMinorRelationshipDialog@@2UCRuntimeClass@@B` | 0x00712d48 | 24 | data | - | - | 00440060, exact outside relocs (12/12 unmasked) |
| 49 | `?classTGPTreatyDialog@TGPTreatyDialog@@2UCRuntimeClass@@B` | 0x00712d60 | 24 | data | - | - | 00440078, exact outside relocs (12/12 unmasked) |
| 50 | `?classTMinorTreatyDialog@TMinorTreatyDialog@@2UCRuntimeClass@@B` | 0x00712d78 | 24 | data | - | - | 00440090, exact outside relocs (12/12 unmasked) |
| 51 | `?classTAutomatedPlayDialog@TAutomatedPlayDialog@@2UCRuntimeClass@@B` | 0x00712d90 | 24 | data | - | - | 004400a8, exact outside relocs (12/12 unmasked) |
| 52 | `??_7TGameSetupDialog@@6B@` | 0x00712e10 | 424 | data | - | - | 004400e8, all 424 B relocation-masked |
| 53 | `??_7TMapEditCluster@@6B@` | 0x00713010 | 464 | data | - | - | 004404e0, all 464 B relocation-masked |
| 54 | `??_7TMinorTradeBidsDialog@@6B@` | 0x00713240 | 424 | data | - | - | 00440710, all 424 B relocation-masked |
| 55 | `??_7TRelationshipDialog@@6B@` | 0x00713440 | 424 | data | - | - | 00440910, all 424 B relocation-masked |
| 56 | `??_7TMinorRelationshipDialog@@6B@` | 0x00713640 | 424 | data | - | - | 00440b10, all 424 B relocation-masked |
| 57 | `??_7TGPTreatyDialog@@6B@` | 0x00713840 | 424 | data | - | - | 00440d10, all 424 B relocation-masked |
| 58 | `??_7TMinorTreatyDialog@@6B@` | 0x00713a40 | 424 | data | - | - | 00440f10, all 424 B relocation-masked |
| 59 | `??_7TAutomatedPlayDialog@@6B@` | 0x00713c40 | 420 | data | - | - | 00441110, all 420 B relocation-masked |
| 60 | `??_C@_0BF@DJCI@TAutomatedPlayDialog?$AA@` | 0x007516bc | 21 | data | - | - | 0044dfa0, raw exact 21/21 |
| 61 | `??_C@_0BD@EMPF@TMinorTreatyDialog?$AA@` | 0x007516d8 | 19 | data | - | - | 0044dfbc, raw exact 19/19 |
| 62 | `??_C@_0BA@LKBB@TGPTreatyDialog?$AA@` | 0x007516f0 | 16 | data | - | - | 0044dfd4, raw exact 16/16 |
| 63 | `??_C@_0BJ@CHOE@TMinorRelationshipDialog?$AA@` | 0x00751704 | 25 | data | - | - | 0044dfe8, raw exact 25/25 |
| 64 | `??_C@_0BE@OPPC@TRelationshipDialog?$AA@` | 0x00751724 | 20 | data | - | - | 0044e008, raw exact 20/20 |
| 65 | `??_C@_0BG@BIJC@TMinorTradeBidsDialog?$AA@` | 0x0075173c | 22 | data | - | - | 0044e020, raw exact 22/22 |
| 66 | `??_C@_0BA@HOIC@TMapEditCluster?$AA@` | 0x00751758 | 16 | data | - | - | 0044e03c, raw exact 16/16 |
| 67 | `??_C@_0BB@BLPI@TGameSetupDialog?$AA@` | 0x0075176c | 17 | data | - | - | 0044e050, raw exact 17/17 |
| 68 | `??_C@_0CC@KEJH@D?3?2Epsilon?2Cross?2UTestDialogs?4cp@` | 0x00751780 | 34 | data | - | - | 0044e080, raw exact 34/34 |

## Unresolved mismatches

None known for the module scope: 43/43 code members exact outside relocations in the object (0 missing), 25/25 data rows represented with layouts/values matching outside relocation masks (286/286 unmasked bytes equal), and both builds identical apart from timestamps. The only non-exact linked code bytes are the expected host-link address/call relocations; the single linked gap after the last function matches exactly (16 B).

## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`) and
  replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"`. `src/UTestDialogs.cpp` and `src/host.cpp` untouched
  (no field renames or link stubs needed).
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp): object **43/43** exact outside relocations (**4141/4141** B, 1 raw exact, 1468 reloc B), linked **1/43** exact (**1** B; **1/43** padded, **16** B), gaps **1/1** exact (16 B, 0 layout diffs), data **17/25** exact outside relocs (9 raw exact, 286/286 B, 3524 reloc B);
  0 object-field diffs, 0 linked/data diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline (63 `.text` sections, 6400 B identical).
- Input audit regenerated (`source_files=4`, `source_lines=2905`, `binary_inputs=0`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=53/54` in reference — only `#include "tcommand.h"` new; `empty_bodies` 251→252). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`utdl-{a,b}.json`, `-public.json`, `reports-utdl-{a,b}/`, `input_audit_utdl_{private,public}.json`).
- Canonical digests (`utdl-{a,b}-public.json`): `identity.module` `286f18916da321512c1713e719e43ba737481e639858e95436cda0e691839c11` (unchanged);
  `build-a` object `28bca9c8d629d60ea2337cbbb254491bb4dcca861749392f5aefb66a49739f43`, exe `99448c3e2e2417075814b5fe2c4fcde9a3463095cd68525b7cfd652739bb6a72`;
  `build-b` object `4d5bd8b614eecc36992795b84dc6b6f6253c10ae8aa3486386fb12489cec7674`, exe `a4e37d8ebf8e59f4e53ead0dfc143fd909723a650ac2c2c6d3c0388becf1ba6c`.
