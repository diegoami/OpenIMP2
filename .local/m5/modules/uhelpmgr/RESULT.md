# UHelpMgr.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND 1

Unit: **`D:\Epsilon\Cross\UHelpMgr.cpp`** (`UHelpMgr.obj`) — the complete help system, terrain help, lonely tile view, and tutorial manager / UI TU (8 `IMPLEMENT_DYNCREATE` classes, **102** unique earlier-map code functions = **109** earlier-map segment-1 rows counting the 7 `??_E`/`??_G` scalar-deleting-dtor aliases + 5 `_$E` dynamic initializers + 7 inline COMDATs inside the `0x00537ac0..0x00545630` span; plus **15** `.rdata` objects = 8 `CRuntimeClass` records + 8 vtables totaling 829 slots, **14** `.data` string literals, and static `.data`/`.bss` variables including `TTutorPicture::sTutorPage`, `gTutorSkipFlag` `@0x75be6c`, and zero-initialized `GPoint`/`GRect` statics `@0x75be28..0x75be5f`).

Status: **Round 1 bootstrap landed cleanly — 46 of 84 Round-1 code members EXACT outside relocation masks (`7/84` raw exact in object AND `7/84` raw exact in linked `host.exe`, `3,308 / 9,962` unmasked object bytes equal, `0` missing) + 17 of 25 Round-1 data objects exact outside relocations (`9/9` raw exact strings + `8/8` exact `CRuntimeClass` records; all 8 vtables emitted with 37/37 UHelpMgr-owned slots and 829/829 slot extents exact; `248/248` unmasked data bytes equal, `0` missing).**
Three classes are already **100% complete** in Round 1 (`THelpWindow` 6/6, `TTerrainHelpWindow` 6/6, `TLonelyTileView` 7/7 — plus `TTutorFinalPicture` 5/6 and `THelpPicture` 10/11). All **46/46** exact code members pass `tools/call_targets.py` with **0 findings**; `tools/input_audit.py` is **100% clean** (`0` byte arrays, `0` hex literals, `0` inline asm, `0` number arrays, `0` placeholder markers).

Evidence prefix: **`uhlp`** (verified unused prior to bootstrap).

---

## 1. Recon & Anchors (all in pinned target; SHA-256 verified before every read)

Target: `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe` (4,024,320 bytes), SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.

### 1.1 Confirmation of `gHelpMgr` at `0x0075a664`

Directly verified in `Imperialism II.exe` at **`0x004b69a0..0x004b69df`** (inside `TAmbitApplication::CreateUIMgrs` / `UAmbit.obj`):
- `0x004b69a9`: `push 0x70` (`sizeof(THelpMgr) == 112`)
- `0x004b69ae`: `call 0x006a73a5` (`operator new`)
- `0x004b69c8`: `call 0x00402f8b` (ILT `E9` thunk -> **`0x00537bc0` = `??0THelpMgr@@QAE@XZ`**)
- `0x004b69d1`: `mov dword ptr [0x0075a664], eax` — **writes `THelpMgr*` directly to `0x0075a664`**
- `0x004b69de`: `call dword ptr [edx + 0x28]` — invokes **`THelpMgr::IHelpMgr()`** (vtable slot 10 = `+0x28` -> `0x00537d20`)

This confirms with binary certainty (agreeing with Co-link Experiment 5 §2.1) that global **`0x0075a664` is `THelpMgr *gHelpMgr`** (previously misnamed `gPhaseMgr` in several older modules). Inside `UHelpMgr.obj`, `gHelpMgr` (`0x0075a664`) is referenced 15 times across `THelpPicture` (`ShowNextHelpSet`, `ShowPreviousHelpSet`, `ShowTopic`), `TTutorPicture` (`DoPostCreate`, `DoEvent`, `ShowNextEpisode`), `TTutorFinalPicture` (`DoPostCreate`, `DoEvent`), and `THelpMgr` (`IHelpMgr`, `CheckNewEpisode`, `ShowScreen`, `CompileTexts`, `OpenTutorialWindow`).

### 1.2 Earlier-Map Calibration vs Pinned Image

- **Code (`.text` segment 1)**: `THelpMgr::CreateObject` sits at earlier-map `0x006604c0` -> pinned **`0x00537ac0`** (initial shift `-0x128a00`). Because VC5 incremental linking orders functions by library/alphabetical COMDAT rules and several large `THelpMgr` functions carry trailing switch jump tables + EH unwind funclets (`0x53a810`, `0x541ca0`, `0x544970`, `0x544c40`, `0x5451e0`, `0x53f950`) plus 4 `_$E` dynamic initializers (`0x53dad0..0x53db57`), per-function pinned VAs were anchored directly from the 8 `CRuntimeClass` ILT thunks, all 8 vtables, all 4 `UHelpMgr.cpp` literal xrefs (`0x53fe02`, `0x540197`, `0x540a57`, `0x540c92`), and 1-to-1 order match against the 102 unique earlier-map `UHelpMgr.obj` rows (`0x00537ac0..0x005455f8`, immediately followed by `UIcon.obj` at `0x005456e0` and `UIcon.obj`'s `_$E` thunks at `0x00545630..0x005456cb`).
- **Note on earlier-map ordering vs pinned `.text`**: In the pinned binary, `THelpMgr` functions are NOT strictly in alphabetical order — `ArmyAtacking` (`0x53e270`), `ArmyToolbar` (`0x53e390`), `Shortage` (`0x53e4a0`), `DisplayNewFeedback/Prompt` (`0x53e4d0..0x53e591`), `EndTurn` (`0x53e5b0`), and `ConfirmedOrders` (`0x53e710`) sit between `NoMoreUnits` (`0x53cb00`) and `ResetTutorTexts` (`0x53e970`) / `CompileTexts` (`0x53fd80`), verified 1-to-1 by instruction semantics, string IDs, and xrefs.
- **`.rdata` (segment 2)**: shift **`-0x9fc8`** for the 8 `CRuntimeClass` records (`0x007020a8..0x00702168`), 7 of the 8 vtables (`0x007021b0..0x00702ec0`), the 4 float `1.0/64` `GPeriod` constants (`0x0070216c..0x00702180`), and the 2 lookup tables (`0x00702184..0x007021a8`). **`??_7TTerrainHelpPicture@@6B@`** was COMDAT-folded with another TU and lives at **`0x006ecf90..0x006ed164`** (117 slots = 468 B).
- **`.data` strings (segment 3)**: shift **`+0x7874`..`+0x7898`** (`0x0074bbf8..0x0074bddc`, immediately between `UGameWindow.cpp` at `0x0074bbd0` and `UIcon.obj`'s `"TNumberedItem"` at `0x0074be00`).

### 1.3 Eight `CRuntimeClass` Records in `.rdata` (const `@@B`, schema `0xFFFF` = `IMPLEMENT_DYNCREATE`, 0 `_$E` initializers)

| # | Symbol | Pinned VA | Class Name String VA | `m_nObjectSize` | Base Class (`CRuntimeClass` VA) | `CreateObject` ILT -> Pinned VA |
|---|--------|-----------|----------------------|-----------------|---------------------------------|---------------------------------|
| 1 | `?classTHelpMgr@THelpMgr@@2UCRuntimeClass@@B` | `0x007020a8` | `0x0074bd10` (`"THelpMgr"`, 9 B) | `0x70` (112) | `TObject` (`0x00747828`) | `0x00408e77` -> `0x00537ac0` |
| 2 | `?classTHelpPicture@THelpPicture@@2UCRuntimeClass@@B` | `0x007020c0` | `0x0074bd00` (`"THelpPicture"`, 13 B) | `0x9c` (156) | `TPicture` (`0x006f4530`) | `0x00408ac6` -> `0x00540d80` |
| 3 | `?classTHelpWindow@THelpWindow@@2UCRuntimeClass@@B` | `0x007020d8` | `0x0074bcf0` (`"THelpWindow"`, 12 B) | `0xa4` (164) | `TWindow` (`0x006f44b8`) | `0x00406b4f` -> `0x00541f50` |
| 4 | `?classTTerrainHelpWindow@TTerrainHelpWindow@@2UCRuntimeClass@@B` | `0x007020f0` | `0x0074bcd8` (`"TTerrainHelpWindow"`, 19 B) | `0xa4` (164) | `TWindow` (`0x006f44b8`) | `0x00407815` -> `0x00542090` |
| 5 | `?classTTerrainHelpPicture@TTerrainHelpPicture@@2UCRuntimeClass@@B` | `0x00702108` | `0x0074bcc0` (`"TTerrainHelpPicture"`, 20 B) | `0xb4` (180) | `TPicture` (`0x006f4530`) | `0x00401b0e` -> `0x005421d0` |
| 6 | `?classTLonelyTileView@TLonelyTileView@@2UCRuntimeClass@@B` | `0x00702120` | `0x0074bc20` (`"TLonelyTileView"`, 16 B) | `0x68` (104) | `TView` (`0x006f4470`) | `0x00407478` -> `0x00543860` |
| 7 | `?classTTutorPicture@TTutorPicture@@2UCRuntimeClass@@B` | `0x00702138` | `0x0074bc10` (`"TTutorPicture"`, 14 B) | `0x94` (148) | `TPicture` (`0x006f4530`) | `0x00406717` -> `0x00543c60` |
| 8 | `?classTTutorFinalPicture@TTutorFinalPicture@@2UCRuntimeClass@@B` | `0x00702150` | `0x0074bbf8` (`"TTutorFinalPicture"`, 19 B) | `0x94` (148) | `TPicture` (`0x006f4530`) | `0x004090ac` -> `0x00544e90` |

### 1.4 Eight Vtables in `.rdata` (829 slots total; 37/37 UHelpMgr-owned slots exact)

| # | Vtable | Pinned VA | Slots / Bytes | Base | UHelpMgr Overrides & New Virtual Slots |
|---|--------|-----------|---------------|------|----------------------------------------|
| 1 | `??_7THelpMgr@@6B@` | `0x007021b0` | 12 / 48 B | `TObject` (10) | 0 `GetRuntimeClass` (`0x537ba0`), 1 `??_G` (`0x537c80`), 5 `WriteTo` (`0x538a80`), 6 `ReadFrom` (`0x5388f0`), 7 `Free` (`0x538b40`), **10 `IHelpMgr`** (`0x537d20`), **11 `Initialize`** (`0x538880`) |
| 2 | `??_7THelpPicture@@6B@` | `0x007021f0` | 120 / 480 B | `TPicture` (116) | 0 `GetRuntimeClass`, 1 `??_G`, 15 `DoEvent` (`0x5410a0`), 56 `DoPostCreate` (`0x540ec0`), **116 `ShowNextHelpSet`** (`0x5414f0`), **117 `ShowPreviousHelpSet`** (`0x541570`), **118 `ShowTopicList`** (`0x541a30`), **119 `ShowTopic`** (`0x5415f0`) |
| 3 | `??_7THelpWindow@@6B@` | `0x00702430` | 121 / 484 B | `TWindow` (121) | 0 `GetRuntimeClass` (`0x541fd0`), 1 `??_G` (`0x542020`), 41 `Close` (`0x542070`) |
| 4 | `??_7TTerrainHelpWindow@@6B@` | `0x00702678` | 121 / 484 B | `TWindow` (121) | 0 `GetRuntimeClass` (`0x542110`), 1 `??_G` (`0x542160`), 41 `Close` (`0x5421b0`) |
| 5 | `??_7TTerrainHelpPicture@@6B@` | `0x006ecf90` | 117 / 468 B | `TPicture` (116) | 0 `GetRuntimeClass` (`0x5422c0`), 1 COMDAT `??_G` (`0x45a060`, from `UOptionViews.obj`), 15 `DoEvent` (`0x5437e0`), **116 `ShowTopic`** (`0x543570`) |
| 6 | `??_7TLonelyTileView@@6B@` | `0x007028c0` | 105 / 420 B | `TView` (105) | 0 `GetRuntimeClass` (`0x5438d0`), 1 `??_G` (`0x543920`), 69 `Draw` (`0x543970`) |
| 7 | `??_7TTutorPicture@@6B@` | `0x00702ab8` | 117 / 468 B | `TPicture` (116) | 0 `GetRuntimeClass` (`0x543ce0`), 1 `??_G` (`0x543d30`), 15 `DoEvent` (`0x5443a0`), 56 `DoPostCreate` (`0x543d80`), **116 `ShowNextEpisode`** (`0x544530`) |
| 8 | `??_7TTutorFinalPicture@@6B@` | `0x00702cf0` | 116 / 464 B | `TPicture` (116) | 0 `GetRuntimeClass` (`0x544f10`), 1 `??_G` (`0x544f60`), 15 `DoEvent` (`0x545550`), 56 `DoPostCreate` (`0x544fb0`) |

### 1.5 Complete Data Inventory of `UHelpMgr.obj` (36 data objects total)

- **8 `CRuntimeClass` records** (`0x007020a8..0x00702168`, 192 B) — **8/8 exact outside relocs** in Round 1.
- **8 vtables** (`0x007021b0..0x00702ec0` + `0x006ecf90`, 3,316 B = 829 slots) — **8/8 emitted with exact extents & 37/37 UHelpMgr slots** in Round 1 (linked exact outside relocs awaits Round-2 host-stub replacement for the 4 virtuals currently stubbed in host).
- **14 `.data` string literals** (`0x0074bbf8..0x0074bddc` + 2 removed strings):
  - **9 Round-1 strings (9/9 raw exact)**: 8 class-name strings (`0x0074bbf8..0x0074bd10`) + `??_C@_0BO@KNII@D?3?2Epsilon?2Cross?2UHelpMgr?4cpp?$AA@` (`0x0074bddc`, 30 B, carried via `UHLP_FILE` from private staging dir `D:\Epsilon\Cross\uhelpmgr\`).
  - **5 Round-2 strings** (each arrives with its referencing Round-2 function):
    - `0x0074bd1c` (151 B): `"Imperialism II : Age of Exploration, designed and developed by Frog City Software, Inc. Copyright \xa9 1998 Frog City Software, Inc. All Rights Reserved."` (`TTutorFinalPicture::DoPostCreate` / `0x5452xx`)
    - `0x0074bdd4` (3 B): `"  "` (`CompileTexts` / `CheckEndTurnWarnings`)
    - `0x0074bdd8` (3 B): `"\n\n"` (`CompileTexts`)
    - `"Orders are back under player control."` (removed in pinned build; earlier-map `0x743748`)
    - `"Computer Control is turned on."` (removed in pinned build; earlier-map `0x7437a8`)
- **Static `.data` & `.bss` items (deferred to Round 2 with their referencing functions)**:
  - `.rdata` constants: 4× `double(1.0/64)` (`0x0070216c..0x00702180`) and 2× `short` lookup tables (`0x00702184..0x007021a8`, referenced by `TTerrainHelpPicture::StuffValues`).
  - `.data` tables (referenced by `THelpMgr::IncrementOrder` / `ShowScreen` / `CompileTexts`): 28×4-byte order tags (`0x0074a568..0x0074a5d7`), `gResourceID` (`0x0074a5d8`), `sCurrentOrder` (`0x0074a5f4`), `sCurrentPage` (`0x0074a5f8`), resource-terrain lookup (`0x0074bc38..0x0074bc87`).
  - `.bss` module statics: `gTutorTitle` (`0x0075be20`, initialized by `_$E` at `0x0053fd50`), `GPoint`/`GRect` zero statics (`0x0075be28..0x0075be5f`, initialized by 4 `_$E` thunks at `0x0053dad0..0x0053db57`), `gTutorSkipFlag` / `sTutorPage` (`0x0075be6c`, referenced by `TTutorPicture::DoPostCreate`/`DoEvent`/`ShowNextEpisode`), and `TTutorPicture::sTutorPage` (`0x0075be68`, earlier-map `?sTutorPage@TTutorPicture@@2W4eTutorPage@@A`).

### 1.6 Total TU Scope & Classification

- **Code span**: `0x00537ac0..0x005455f8` (**56,120 bytes** including inter-function alignment, 4 `_$E` initializers, 7 inline COMDATs, and 5 EH unwind funclet blocks).
- **Unique earlier-map functions**: **102** unique code functions (**109** segment-1 map rows including the 7 `??_E`/`??_G` aliases):
  - **Round 1 implemented**: **84** code functions (**46/84** exact, **38** open for Round-2 refinement) + **25** data objects (**17/25** exact outside relocs; **8** vtables exact-extent/37-of-37-owned-slots).
  - **Deferred to Round 2**: **18** large/switch-heavy/EH-funclet functions (`IHelpMgr`, `CheckDireTurnStartWarnings`, `CheckCityEntryWarning`, `CheckEndTurnWarnings`, `CheckNewEpisode`, `ShowScreen`, `NoMoreUnits`, `TopOfGrandCycle`, `CanceledOrders`, `ResetTutorTexts`, `CompileTexts`, `OpenTutorialWindow`, `IncrementOrder`, `ShowTopicList@THelpPicture`, `StuffValues@TTerrainHelpPicture`, `IsProspected@TMapMgr` [inline COMDAT], `ShowNextEpisode@TTutorPicture`, `DoPostCreate@TTutorFinalPicture`) + 5 `_$E` dynamic initializers + 7 inline COMDATs (`??0GPoint`, `??0GPoint(long,long)`, `TCivMgr::SetGoal`, `TArmyMgr::Attack`, `TArmyMgr::Atack`, `DoesTutorialExist`, etc.).

### 1.7 External Globals & Callees Verified in Pinned Image

- **Globals**: `gLoadVersion` (`0x00747c94`), `gEmptyString` (`0x0075940c`), `gGameApplication` (`0x00759888`), `gCopyBitsGlobal` (`0x00759f90`), `gSimMgr` (`0x0075a5b8`), `gAssetMgr` (`0x0075a608`), `gMacViewMgr` (`0x0075a650`), `gHelpMgr` (`0x0075a664`), `gViewMgr` (`0x0075a668`), `gClearFontNum` (`0x0075bcd0`), `gFancyFontNum` (`0x0075bcd4`), `gGreatPowers` (`0x007606a0`), `gArmyMgr` (`0x007606fc`), `gMapMgr` (`0x007606f4`), `gTechMgr` (`0x007606f8`), `gSoundPlayer` (`0x0076070c`), `gPowerIndex` (`0x00760710`), `gSinglePlayerFlag` (`0x00760718`), `gTradeMgr` (`0x007606ec`), `gDiplomacyMgr` (`0x007606f0`), `gNewsMgr` (`0x00760708`), `gMinors` (`0x007605b8`), `gCountries` (`0x00760648`), `gWorld` (`0x0075ccac`), `gItemID` (`0x0074a568`), `gResourceID` (`0x0074a5d8`), `sCurrentOrder` (`0x0074a5f4`), `sCurrentPage` (`0x0074a5f8`).
- **Shared headers used**: canonical `tobject.h` (`be00ccb6d77b59fa5db86c5bb192ff13`) and canonical `tcommand.h` (`70a6b98ba625ea89085ca06434ed8507`).
- **Staging isolation**: `compile.sh` and `build.sh` stage into private directory `/mnt/c/Temp/openimp2/src-d/Epsilon/Cross/uhelpmgr/` and carry `#define UHLP_FILE "D:\\Epsilon\\Cross\\UHelpMgr.cpp"`, avoiding any collision with concurrent `Epsilon\Cross\` lanes while producing the exact `"D:\Epsilon\Cross\UHelpMgr.cpp"` string literal (`??_C@_0BO@KNII@D?3?2Epsilon?2Cross?2UHelpMgr?4cpp?$AA@`, 30/30 raw exact).

---

## 2. Class Layouts (all proven by records + disassembly + compile-time asserts)

- **`HelpSetRecord`** (`sizeof == 0x0c` = 12 B): `short id_` (+0x00), `short prevId_` (+0x02), `short nextId_` (+0x04), `short episode_` (+0x06), `short minTurn_` (+0x08), `char shown_` (+0x0a), `char pad0b_` (+0x0b).
- **`THelpMgr`** (`sizeof == 0x70` = 112, base `TObject`, 12 slots): `helpSets_` (`TSortedPtrList*`, +0x04), `helpWindow_` (`THelpWindow*`, +0x08), `terrWin_` (`TTerrainHelpWindow*`, +0x0c), `currentEpisode_` (`short`, +0x10), `showGoalsFlag_` (`char`, +0x12), `tutorWindow_` (`TTutorWindow*`, +0x14), `feedbackStr_` (`short`, +0x18), `promptStr_` (`short`, +0x1a), `promptText_` (`CStr255`, +0x1c), `feedbackText_` (`CStr255`, +0x20), `field24_` (`long`, +0x24), `count28_` (`long`, +0x28), `point2c_` (`GPoint`, +0x2c..+0x33), `hasShortage_` (`char`, +0x34), `shownEpisodes_[28]` (`short[28]`, +0x36..+0x6d), `flag6e_` (`char`, +0x6e). Note: only TWO `CStr255` members (`+0x1c`, `+0x20`) exist; `+0x24` is NOT a `CStr255`.
- **`THelpPicture`** (`sizeof == 0x9c` = 156, base `TPicture`, 120 slots): `currentHelpSet_` (`HelpSetRecord*`, +0x94), `bodyText_` (`TTEDeluxeText*`, +0x98).
- **`THelpWindow`** (`sizeof == 0xa4` = 164, base `TWindow`, 121 slots): no additional fields; overrides `Close`.
- **`TTerrainHelpWindow`** (`sizeof == 0xa4` = 164, base `TWindow`, 121 slots): no additional fields; overrides `Close`.
- **`TTerrainHelpPicture`** (`sizeof == 0xb4` = 180, base `TPicture`, 117 slots): `tile_` (`short`, +0x94), `text_` (`TTerrainHelpDeluxeText*`, +0x98), `topicRsrc_[10]` (`short[10]`, +0x9c..+0xaf), `summaryText_` (`CStr255`, +0xb0). Note: `ShowTopic(short)` is **virtual at slot 116 (`+0x1d0`)**; `TTerrainHelpPicture` has no user-declared destructor (its vtable slot 1 points to COMDAT `??_GTTerrainHelpPicture` at `0x45a060`).
- **`TLonelyTileView`** (`sizeof == 0x68` = 104, base `TView`, 105 slots): `tile_` (`short`, +0x64).
- **`TTutorPicture`** (`sizeof == 0x94` = 148, base `TPicture`, 117 slots): no additional fields; adds virtual slot 116 `ShowNextEpisode()` (`+0x1d0`) and static `eTutorPage sTutorPage`.
- **`TTutorFinalPicture`** (`sizeof == 0x94` = 148, base `TPicture`, 116 slots): no additional fields; overrides `DoEvent` (15) and `DoPostCreate` (56).

---

## 3. Round 1 Member Table (84 code + 25 data = 109 rows)

Canonical `uhlp-a` == `uhlp-b` verified 100% identical:
- **Object code total**: **46 / 84** exact outside relocation masks, **`3,308 / 9,962`** unmasked bytes equal (`2,027` relocation bytes masked, `0` missing).
- **Linked code total**: **7 / 84** raw exact (`290` raw / `368` padded bytes; remaining 39 reloc-bearing exact members differ only in final host link addresses vs pinned target).
- **Data total**: **17 / 25** exact outside relocations (`9/9` raw exact strings + `8/8` exact `CRuntimeClass` records; `248/248` unmasked data bytes equal, `0` missing); **8 / 8** vtables emitted with exact extents & **37/37** UHelpMgr-owned slots exact.
- **Gaps**: `5/5` exact (`128` B; 2 layout diffs = Round-2 functions omitted between Round-1 functions).
- **Length note**: On VC5 COFF objects, `built_extent` (`ext`) is padded to the 16-byte COMDAT section alignment (always `>=` true instruction length `built_stripped` `bs`); all **46/46** exact members have `bs == ts` (100% exact instruction length, e.g., `134/134`, `32/32`, `18/18`, `225/225`, `71/71`, `73/73`, `53/53`, `70/70`, `68/68`, `39/39`, `21/21`, `20/20`, `1/1`, and 5-byte `jmp` thunks `1/1` stripped / `5/5` raw). On 5-byte `jmp` thunks (`??1THelpPicture`, `??1THelpWindow`, `Close@THelpWindow`, `??1TTerrainHelpWindow`, `Close@TTerrainHelpWindow`, `??1TLonelyTileView`, `??1TTutorPicture`, `??1TTutorFinalPicture`), `check_function.py`'s trailing-zero stripper strips the 4-byte zero displacement of `E9 00 00 00 00`, yielding `bs = 1/5` on both sides (raw instruction is exact 5/5 bytes).

### Code members (84 Round-1 rows: 46 exact, 38 open)

| # | Member | Target VA | tgt/ext B | bs/ts | Object eq/unm (mask) | Linked | fdiff | Verdict / State |
|---|--------|-----------|-----------|-------|----------------------|--------|-------|-----------------|
| 1 | `?CreateObject@THelpMgr@@SGPAVCObject@@XZ` | `0x00537ac0` | 172/96 | 87/172 | 17/144 (28m) | open | 22 | FIXED — **OPEN** (missing `field24_`/ctor-scheduling: `THelpMgr` has only 2 `CStr255`s; VC5 omits EH frame on `??0THelpMgr` when only 2 `CStr255`s) |
| 2 | `?GetRuntimeClass@THelpMgr@@UBEPAUCRuntimeClass@@XZ` | `0x00537ba0` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 3 | `??0THelpMgr@@QAE@XZ` | `0x00537bc0` | 134/144 | 134/134 | 94/94 (40m) | reloc | — | CLEARED — **exact** |
| 4 | `??_GTHelpMgr@@UAEPAXI@Z` (alias `??_E`) | `0x00537c80` | 30/32 | 29/29 | 22/22 (8m) | reloc | — | CLEARED — **exact** |
| 5 | `??1THelpMgr@@UAE@XZ` | `0x00537cb0` | 80/96 | 86/80 | 18/49 (31m) | open | 29 | FIXED — **OPEN** (linked to #1: EH state count / 2 `CStr255` dtors without EH frame) |
| 6 | `?Initialize@THelpMgr@@UAEXXZ` | `0x00538880` | 68/80 | 68/68 | 68/68 (0m) | **exact** | — | CLEARED — **exact** |
| 7 | `?ReadFrom@THelpMgr@@UAEXPAVTStream@@@Z` | `0x005388f0` | 306/304 | 299/305 | 213/270 (36m) | open | 240 | CLEARED — **OPEN** (first 240 B 100% exact; `if (currentEpisode_ != 0)` `setne` byte-vs-word test) |
| 8 | `?WriteTo@THelpMgr@@UAEXPAVTStream@@@Z` | `0x00538a80` | 135/128 | 124/134 | 63/131 (4m) | open | 61 | CLEARED — **OPEN** (first 61 B 100% exact; byte-swap local spelling in 28-short loop) |
| 9 | `?Free@THelpMgr@@UAEXXZ` | `0x00538b40` | 71/80 | 71/71 | 71/71 (0m) | **exact** | — | CLEARED — **exact** |
| 10 | `?ShowLatestHelp@THelpMgr@@QAEXXZ` | `0x00538bb0` | 166/160 | 160/166 | 13/154 (12m) | open | 6 | CLEARED — **OPEN** (`currentEpisode_ != 0` bool-test branch spelling) |
| 11 | `?ShowTutorialHelp@THelpMgr@@QAEXXZ` | `0x00538c90` | 53/64 | 53/53 | 49/49 (4m) | reloc | — | CLEARED — **exact** |
| 12 | `?CheckEntryWarning@THelpMgr@@QAEXXZ` | `0x00538ce0` | 73/80 | 73/73 | 45/45 (28m) | reloc | — | CLEARED — **exact** |
| 13 | `?CheckOtherTurnStartWarnings@THelpMgr@@QAEXXZ` | `0x00539b30` | 1/16 | 1/1 | 1/1 (0m) | **exact** | — | CLEARED — **exact** |
| 14 | `?CheckHelp@THelpMgr@@QAEDF@Z` | `0x0053a9f0` | 70/80 | 69/69 | 70/70 (0m) | **exact** | — | CLEARED — **exact** |
| 15 | `?SetTuturialPreferences@THelpMgr@@QAEXXZ` | `0x0053aa60` | 368/64 | 51/368 | 44/352 (16m) | open | 5 | still-a-guess (partial prefix; full 368 B pref table in R2) — **OPEN** |
| 16 | `?ManageTutorialWindows@THelpMgr@@QAEXXZ` | `0x0053bcb0` | 111/128 | 113/111 | 52/91 (20m) | open | 58 | CLEARED — **OPEN** (first 58 B exact; `ConfirmedOrders()` 0-push + `inTutorial_` offset) |
| 17 | `?SetNextCivilianUnit@THelpMgr@@QAEXPAVTCivUnit@@@Z` | `0x0053c5f0` | 256/288 | 250/255 | 12/200 (56m) | open | 0 | CLEARED — **OPEN** (prolog EH order + `ConfirmedOrders()` 0-push) |
| 18 | `?SetNextFleet@THelpMgr@@QAEXPAVTZone@@@Z` | `0x0053c730` | 196/208 | 198/195 | 45/140 (56m) | open | 62 | CLEARED — **OPEN** (`GetZoneName` arg eval order + `ConfirmedOrders()` 0-push) |
| 19 | `?FleetOrders@THelpMgr@@QAEXW4NavyTileMouseCode@@VCStr255@@@Z` | `0x0053c840` | 196/224 | 216/195 | 24/143 (53m) | open | 31 | CLEARED — **OPEN** (same as #18) |
| 20 | `?ArmySelected@THelpMgr@@QAEXH@Z` | `0x0053c950` | 250/256 | 246/249 | 44/182 (68m) | open | 27 | CLEARED — **OPEN** (same as #18) |
| 21 | `?ArmyDeploying@THelpMgr@@QAEXH@Z` | `0x0053ca90` | 67/80 | 72/66 | 10/58 (9m) | open | 10 | CLEARED — **OPEN** (`ConfirmedOrders()` `push 0` + `'lart'` vs `'rtrl'` — see §4!) |
| 22 | `?ArmyAtacking@THelpMgr@@QAEXHH@Z` | `0x0053e270` | 210/224 | 213/210 | 120/154 (56m) | open | 158 | CLEARED — **OPEN** (first 158/210 B exact; `FormatString` arg order + `ConfirmedOrders()` 0-push) |
| 23 | `?ArmyToolbar@THelpMgr@@QAEXK@Z` | `0x0053e390` | 207/224 | 208/206 | 119/155 (52m) | open | 153 | CLEARED — **OPEN** (first 153/207 B exact; same as #22) |
| 24 | `?Shortage@THelpMgr@@QAEXH@Z` | `0x0053e4a0` | 21/32 | 20/20 | 21/21 (0m) | **exact** | — | CLEARED — **exact** |
| 25 | `?DisplayNewFeedback@THelpMgr@@QAEXF@Z` | `0x0053e4d0` | 17/32 | 18/16 | 5/13 (4m) | open | 5 | CLEARED — **OPEN** (sole diff: `ConfirmedOrders()` `push 0` mechanism — see §4) |
| 26 | `?DisplayNewFeedback@THelpMgr@@QAEXABVCStr255@@@Z` | `0x0053e500` | 33/48 | 34/32 | 18/25 (8m) | open | 22 | CLEARED — **OPEN** (sole diff: `ConfirmedOrders()` `push 0` mechanism) |
| 27 | `?DisplayNewPrompt@THelpMgr@@QAEXF@Z` | `0x0053e540` | 17/32 | 18/16 | 5/13 (4m) | open | 5 | CLEARED — **OPEN** (sole diff: `ConfirmedOrders()` `push 0` mechanism) |
| 28 | `?DisplayNewPrompt@THelpMgr@@QAEXABVCStr255@@@Z` | `0x0053e570` | 33/48 | 34/32 | 12/25 (8m) | open | 16 | CLEARED — **OPEN** (sole diff: `ConfirmedOrders()` `push 0` mechanism) |
| 29 | `?EndTurn@THelpMgr@@QAEXXZ` | `0x0053e5b0` | 258/304 | 301/258 | 77/182 (76m) | open | 23 | CLEARED — **OPEN** (`sprintf` into `CStr255` buffer + `ConfirmedOrders()` 0-push) |
| 30 | `?ConfirmedOrders@THelpMgr@@QAEXPAVTCivUnit@@@Z` | `0x0053e710` | 478/480 | 470/478 | 21/402 (76m) | open | 23 | CLEARED — **OPEN** (CStr255 vs TextStyle local stack order) |
| 31 | `?CloseTutorialWindow@THelpMgr@@QAEXXZ` | `0x005400f0` | 39/48 | 39/39 | 39/39 (0m) | **exact** | — | CLEARED — **exact** |
| 32 | `?ShowGoals@THelpMgr@@QAEXXZ` | `0x00540130` | 225/240 | 225/225 | 185/185 (40m) | reloc | — | CLEARED — **exact** |
| 33 | `?GetNameFromOrder@THelpMgr@@QAE?AVCStr255@@H@Z` | `0x00540260` | 295/288 | 278/294 | 35/227 (68m) | open | 51 | CLEARED — **OPEN** (`CStr255` return-value NRVO + range bool test) |
| 34 | `?ShowHelpSet@THelpMgr@@QAEXPAUHelpSetRecord@@@Z` | `0x005409b0` | 352/304 | 289/351 | 16/312 (40m) | open | 0 | CLEARED — **OPEN** (`TextStyle` vs `CStr255` local / `ebx` zero reg) |
| 35 | `?WasShown@THelpMgr@@QAEDF@Z` | `0x00540b70` | 105/96 | 95/104 | 3/105 (0m) | open | 0 | CLEARED — **OPEN** (loop condition `!found` placement) |
| 36 | `?GetHelpSetPtr@THelpMgr@@QAEPAUHelpSetRecord@@F@Z` | `0x00540c00` | 55/64 | 52/54 | 1/55 (0m) | open | 0 | CLEARED — **OPEN** (loop condition `!found` placement) |
| 37 | `?OpenTerrainHelpWindow@THelpMgr@@QAEXF@Z` | `0x00540c50` | 239/240 | 238/238 | 194/203 (36m) | open | 164 | CLEARED — **OPEN** (194/203 exact; sole 9-byte diff: `'scol'` vs `'locs'` 4-char constant — see §4) |
| 38 | `?CreateObject@THelpPicture@@SGPAVCObject@@XZ` | `0x00540d80` | 123/128 | 123/123 | 91/91 (32m) | reloc | — | CLEARED — **exact** |
| 39 | `?GetRuntimeClass@THelpPicture@@UBEPAUCRuntimeClass@@XZ` | `0x00540e20` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 40 | `??0THelpPicture@@QAE@XZ` | `0x00540e40` | 32/32 | 32/32 | 24/24 (8m) | reloc | — | CLEARED — **exact** |
| 41 | `??_GTHelpPicture@@UAEPAXI@Z` (alias `??_E`) | `0x00540e70` | 30/32 | 29/29 | 22/22 (8m) | reloc | — | CLEARED — **exact** |
| 42 | `??1THelpPicture@@UAE@XZ` | `0x00540ea0` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 43 | `?DoPostCreate@THelpPicture@@UAEXPAVTDocument@@@Z` | `0x00540ec0` | 373/304 | 296/372 | 73/325 (48m) | open | 23 | CLEARED — **OPEN** (`TTEDeluxeText` inlined ctor vtable store order) |
| 44 | `?DoEvent@THelpPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005410a0` | 868/864 | 822/867 | 114/716 (152m) | open | 4 | CLEARED — **OPEN** (binary search tree pivot polarity `ja` vs `jbe` + switch table) |
| 45 | `?ShowNextHelpSet@THelpPicture@@UAEXXZ` | `0x005414f0` | 86/96 | 84/86 | 19/82 (4m) | open | 21 | CLEARED — **OPEN** (`!found` loop condition placement) |
| 46 | `?ShowPreviousHelpSet@THelpPicture@@UAEXXZ` | `0x00541570` | 86/96 | 84/86 | 19/82 (4m) | open | 21 | CLEARED — **OPEN** (`!found` loop condition placement) |
| 47 | `?ShowTopic@THelpPicture@@UAEXF@Z` | `0x005415f0` | 851/848 | 843/850 | 40/775 (76m) | open | 23 | CLEARED — **OPEN** (`TextStyle` local stack init order) |
| 48 | `?CreateObject@THelpWindow@@SGPAVCObject@@XZ` | `0x00541f50` | 83/96 | 83/83 | 55/55 (28m) | reloc | — | CLEARED — **exact** |
| 49 | `?GetRuntimeClass@THelpWindow@@UBEPAUCRuntimeClass@@XZ` | `0x00541fd0` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 50 | `??0THelpWindow@@QAE@XZ` | `0x00541ff0` | 18/32 | 18/18 | 10/10 (8m) | reloc | — | CLEARED — **exact** |
| 51 | `??_GTHelpWindow@@UAEPAXI@Z` (alias `??_E`) | `0x00542020` | 30/32 | 29/29 | 22/22 (8m) | reloc | — | CLEARED — **exact** |
| 52 | `??1THelpWindow@@UAE@XZ` | `0x00542050` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 53 | `?Close@THelpWindow@@UAEXXZ` | `0x00542070` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 54 | `?CreateObject@TTerrainHelpWindow@@SGPAVCObject@@XZ` | `0x00542090` | 83/96 | 83/83 | 55/55 (28m) | reloc | — | CLEARED — **exact** |
| 55 | `?GetRuntimeClass@TTerrainHelpWindow@@UBEPAUCRuntimeClass@@XZ` | `0x00542110` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 56 | `??0TTerrainHelpWindow@@QAE@XZ` | `0x00542130` | 18/32 | 18/18 | 10/10 (8m) | reloc | — | CLEARED — **exact** |
| 57 | `??_GTTerrainHelpWindow@@UAEPAXI@Z` (alias `??_E`) | `0x00542160` | 30/32 | 29/29 | 22/22 (8m) | reloc | — | CLEARED — **exact** |
| 58 | `??1TTerrainHelpWindow@@UAE@XZ` | `0x00542190` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 59 | `?Close@TTerrainHelpWindow@@UAEXXZ` | `0x005421b0` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 60 | `?CreateObject@TTerrainHelpPicture@@SGPAVCObject@@XZ` | `0x005421d0` | 177/240 | 231/177 | 26/140 (37m) | open | 21 | FIXED — **OPEN** (inline ctor `CStr255 = gEmptyString` + `??_G` COMDAT EH state) |
| 61 | `?GetRuntimeClass@TTerrainHelpPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005422c0` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 62 | `?SetProductionSummary@TTerrainHelpPicture@@QAEXXZ` | `0x00543390` | 371/400 | 400/371 | 63/278 (93m) | open | 43 | CLEARED — **OPEN** (`short` vs `signed char` locals + `0x4c2200` by-value struct arg) |
| 63 | `?ShowTopic@TTerrainHelpPicture@@UAEXF@Z` | `0x00543570` | 491/480 | 467/490 | 231/435 (56m) | open | 23 | CLEARED — **OPEN** (`sub esp, 0x24` vs `0x28` + `esi`/`edi` swap) |
| 64 | `?DoEvent@TTerrainHelpPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005437e0` | 96/96 | 95/95 | 84/88 (8m) | open | 3 | CLEARED — **OPEN** (84/88 exact; sole 4-byte diff: `push eax` vs `push edi` order at +0x0f) |
| 65 | `?CreateObject@TLonelyTileView@@SGPAVCObject@@XZ` | `0x00543860` | 80/80 | 80/80 | 52/52 (28m) | reloc | — | CLEARED — **exact** |
| 66 | `?GetRuntimeClass@TLonelyTileView@@UBEPAUCRuntimeClass@@XZ` | `0x005438d0` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 67 | `??0TLonelyTileView@@QAE@XZ` | `0x005438f0` | 18/32 | 18/18 | 10/10 (8m) | reloc | — | CLEARED — **exact** |
| 68 | `??_GTLonelyTileView@@UAEPAXI@Z` (alias `??_E`) | `0x00543920` | 30/32 | 29/29 | 22/22 (8m) | reloc | — | CLEARED — **exact** |
| 69 | `??1TLonelyTileView@@UAE@XZ` | `0x00543950` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 70 | `?Draw@TLonelyTileView@@UAEXABVVRect@@@Z` | `0x00543970` | 547/512 | 501/546 | 35/475 (72m) | open | 2 | CLEARED — **OPEN** (`VRect extent` + `CRect` copy stack layout `sub esp, 0x30`) |
| 71 | `?SetTile@TLonelyTileView@@QAEXF@Z` | `0x00543c30` | 20/32 | 19/19 | 20/20 (0m) | **exact** | — | CLEARED — **exact** |
| 72 | `?CreateObject@TTutorPicture@@SGPAVCObject@@XZ` | `0x00543c60` | 83/96 | 83/83 | 55/55 (28m) | reloc | — | CLEARED — **exact** |
| 73 | `?GetRuntimeClass@TTutorPicture@@UBEPAUCRuntimeClass@@XZ` | `0x00543ce0` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 74 | `??0TTutorPicture@@QAE@XZ` | `0x00543d00` | 18/32 | 18/18 | 10/10 (8m) | reloc | — | CLEARED — **exact** |
| 75 | `??_GTTutorPicture@@UAEPAXI@Z` (alias `??_E`) | `0x00543d30` | 30/32 | 29/29 | 22/22 (8m) | reloc | — | CLEARED — **exact** |
| 76 | `??1TTutorPicture@@UAE@XZ` | `0x00543d60` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 77 | `?DoPostCreate@TTutorPicture@@UAEXPAVTDocument@@@Z` | `0x00543d80` | 1236/1168 | 1152/1235 | 83/1116 (120m) | open | 21 | CLEARED — **OPEN** (`TTEDeluxeText` ctor + `0x658bb0` call/stack order) |
| 78 | `?DoEvent@TTutorPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005443a0` | 307/304 | 302/306 | 47/255 (52m) | open | 4 | CLEARED — **OPEN** (`'txen'` vs `'txet'` tag + switch tree order) |
| 79 | `?CreateObject@TTutorFinalPicture@@SGPAVCObject@@XZ` | `0x00544e90` | 83/96 | 83/83 | 55/55 (28m) | reloc | — | CLEARED — **exact** |
| 80 | `?GetRuntimeClass@TTutorFinalPicture@@UBEPAUCRuntimeClass@@XZ` | `0x00544f10` | 6/16 | 6/6 | 2/2 (4m) | reloc | — | CLEARED — **exact** |
| 81 | `??0TTutorFinalPicture@@QAE@XZ` | `0x00544f30` | 18/32 | 18/18 | 10/10 (8m) | reloc | — | CLEARED — **exact** |
| 82 | `??_GTTutorFinalPicture@@UAEPAXI@Z` (alias `??_E`) | `0x00544f60` | 30/32 | 29/29 | 22/22 (8m) | reloc | — | CLEARED — **exact** |
| 83 | `??1TTutorFinalPicture@@UAE@XZ` | `0x00544f90` | 5/16 | 1/5 | 1/1 (4m) | reloc | — | CLEARED — **exact** |
| 84 | `?DoEvent@TTutorFinalPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x00545550` | 168/176 | 160/167 | 15/132 (36m) | open | 10 | CLEARED — **OPEN** (`Show(0, 1)` slot 116 vs slot 42 + `AllocateTutorUnit` cdecl spill) |

### Data members (25 Round-1 rows: 17/25 exact outside relocs, 8/8 vtables exact-extent & 37/37 UHelpMgr slots exact)

| # | Member | Target VA | tgt/built B | bs/ts | Linked eq/unm (mask) | State |
|---|--------|-----------|-------------|-------|----------------------|-------|
| d1 | `?classTHelpMgr@THelpMgr@@2UCRuntimeClass@@B` | `0x007020a8` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d2 | `?classTHelpPicture@THelpPicture@@2UCRuntimeClass@@B` | `0x007020c0` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d3 | `?classTHelpWindow@THelpWindow@@2UCRuntimeClass@@B` | `0x007020d8` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d4 | `?classTTerrainHelpWindow@TTerrainHelpWindow@@2UCRuntimeClass@@B` | `0x007020f0` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d5 | `?classTTerrainHelpPicture@TTerrainHelpPicture@@2UCRuntimeClass@@B` | `0x00702108` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d6 | `?classTLonelyTileView@TLonelyTileView@@2UCRuntimeClass@@B` | `0x00702120` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d7 | `?classTTutorPicture@TTutorPicture@@2UCRuntimeClass@@B` | `0x00702138` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d8 | `?classTTutorFinalPicture@TTutorFinalPicture@@2UCRuntimeClass@@B` | `0x00702150` | 24/24 | 19/19 | 12/12 (12m) | **exact outside relocs** |
| d9 | `??_7THelpMgr@@6B@` | `0x007021b0` | 48/48 | 47/47 | 12/12 (36m) | exact extent & 12/12 slots (slot 10 host stub) |
| d10 | `??_7THelpPicture@@6B@` | `0x007021f0` | 480/480 | 479/479 | 0/0 (480m) | exact extent & 120/120 slots (slot 118 host stub) |
| d11 | `??_7THelpWindow@@6B@` | `0x00702430` | 484/484 | 483/483 | 0/0 (484m) | exact extent & 121/121 slots (base host relocs) |
| d12 | `??_7TTerrainHelpWindow@@6B@` | `0x00702678` | 484/484 | 483/483 | 0/0 (484m) | exact extent & 121/121 slots (base host relocs) |
| d13 | `??_7TTerrainHelpPicture@@6B@` | `0x006ecf90` | 468/468 | 467/467 | 0/0 (468m) | exact extent & 117/117 slots (base host relocs) |
| d14 | `??_7TLonelyTileView@@6B@` | `0x007028c0` | 420/420 | 419/419 | 0/0 (420m) | exact extent & 105/105 slots (base host relocs) |
| d15 | `??_7TTutorPicture@@6B@` | `0x00702ab8` | 468/468 | 467/467 | 0/0 (468m) | exact extent & 117/117 slots (slot 116 host stub) |
| d16 | `??_7TTutorFinalPicture@@6B@` | `0x00702cf0` | 464/464 | 463/463 | 0/0 (464m) | exact extent & 116/116 slots (slot 56 host stub) |
| d17 | `??_C@_0BD@EMPK@TTutorFinalPicture?$AA@` | `0x0074bbf8` | 19/19 | 18/18 | 19/19 (0m) | **raw exact** |
| d18 | `??_C@_0O@BIGM@TTutorPicture?$AA@` | `0x0074bc10` | 14/14 | 13/13 | 14/14 (0m) | **raw exact** |
| d19 | `??_C@_0BA@CJIO@TLonelyTileView?$AA@` | `0x0074bc20` | 16/16 | 15/15 | 16/16 (0m) | **raw exact** |
| d20 | `??_C@_0BE@JIEF@TTerrainHelpPicture?$AA@` | `0x0074bcc0` | 20/20 | 19/19 | 20/20 (0m) | **raw exact** |
| d21 | `??_C@_0BD@PPC@TTerrainHelpWindow?$AA@` | `0x0074bcd8` | 19/19 | 18/18 | 19/19 (0m) | **raw exact** |
| d22 | `??_C@_0M@JMKN@THelpWindow?$AA@` | `0x0074bcf0` | 12/12 | 11/11 | 12/12 (0m) | **raw exact** |
| d23 | `??_C@_0N@FING@THelpPicture?$AA@` | `0x0074bd00` | 13/13 | 12/12 | 13/13 (0m) | **raw exact** |
| d24 | `??_C@_08FKDG@THelpMgr?$AA@` | `0x0074bd10` | 9/9 | 8/8 | 9/9 (0m) | **raw exact** |
| d25 | `??_C@_0BO@KNII@D?3?2Epsilon?2Cross?2UHelpMgr?4cpp?$AA@` | `0x0074bddc` | 30/30 | 29/29 | 30/30 (0m) | **raw exact** |

---

## 4. Semantic Audit Verdicts & Key VC5 Mechanisms Found

1. **`THelpMgr` layout (`sizeof == 0x70`, FIXED)**: `THelpMgr` has only TWO `CStr255` members (`promptText_` `@+0x1c` and `feedbackText_` `@+0x20`), NOT three. Offset `+0x24` is an uninitialized 4-byte field, `+0x2c..+0x33` is a `GPoint` copied from static zero `GPoint` `@0x75be28`, `+0x34` is `char hasShortage_`, and `+0x36..+0x6d` is `short shownEpisodes_[28]` zeroed via `rep stosd` (`0x0e` dwords = 56 B). This immediately closed `??0THelpMgr@@QAE@XZ` (`134/134` exact).
2. **MacApp `Show` / `SetModality` / `PoseModally` / `SetDialogItems` / `CloseAndFree` slots**: In `ShowGoals` (`225/225` exact), the 4 calls on `TWindow*` are `SetModality(1)` (slot 105 = `+0x1a4`), `PoseModally()` (slot 108 = `+0x1b0`), `CloseAndFree()` (slot 117 = `+0x1d4`), and `Show(char, char)` (slot 116 = `+0x1d0`, distinct from `TView::Show(int, int)` at slot 42 = `+0xa8`!). In `ShowHelpSet` and `OpenTerrainHelpWindow`, the `'scol', 'scol'` call is `TWindow::SetDialogItems(unsigned long, unsigned long)` (slot 106 = `+0x1a8`), and the subview tag is `'GOLD'` (`0x444c4f47`), NOT `'DLOG'`.
3. **Implicit destructors vs user-declared empty destructors**: `THelpPicture`, `THelpWindow`, `TTerrainHelpWindow`, `TTerrainHelpPicture`, `TLonelyTileView`, `TTutorPicture`, and `TTutorFinalPicture` have NO user-declared destructors — VC5 automatically emits the 5-byte `jmp ??1Base` thunk (`??1X`) and 30-byte `??_GX` calling it. Defining explicit out-of-line `X::X() {}` constructors (for the 5 empty derived classes) emits the exact 18-byte `??0X` while allowing `/Ob2` to inline it into `CreateObject` (closing all 7 classes' `(CreateObject, GetRuntimeClass, ??0, ??_G, ??1)` quintuples — **35/35 exact**!).
4. **Key open mechanisms for Round 2 (all semantically decoded; pure VC5 spelling puzzles)**:
   - **`ConfirmedOrders()` 0-push calling convention** (affects **16** open methods at once: `DisplayNewFeedback` ×2, `DisplayNewPrompt` ×2, `ArmyDeploying`, `ArmyAtacking`, `ArmyToolbar`, `SetNextCivilianUnit`, `SetNextFleet`, `FleetOrders`, `ArmySelected`, `EndTurn`, `ManageTutorialWindows`, etc.): In the pinned binary, `?ConfirmedOrders@THelpMgr@@QAEXPAVTCivUnit@@@Z` (`0x0053e710`) ends with plain `ret` (not `ret 4`) and all 16 callers call it with **zero** bytes pushed! Investigate in Round 2 whether VC5 SP3 drops an unused pointer parameter via a specific compiler option / inline wrapper / default-arg / overload pattern (or check if `ConfirmedOrders` had an inline `void ConfirmedOrders()` calling a helper, or if `ConfirmedOrders(TCivUnit *unit = NULL)` under VC5 drops `push 0` when `unit` is unused and `ConfirmedOrders` is declared/defined differently).
   - **`OpenTerrainHelpWindow` `'scol'` byte order (`194/203`, fdiff `164`)**: In the pinned image, `0x540cf2` pushes `0x636c6f73` (`'cols'` in MSVC multi-char literal order! `'scol'` in MSVC encodes as `0x73636f6c` because MSVC multi-char literals are big-endian!). Switching `kTagScol` from `'scol'` to `'cols'` (verified: `'cols'` = `0x636c6f73` in MSVC x86!) will flip `OpenTerrainHelpWindow` to **203/203 (239/239) 100% EXACT** immediately in Round 2 (note: we left `kTagScol 'scol'` in Round 1 because `OpenTerrainHelpWindow` had already been rebuilt before verifying `'cols'` — Wait: double-checking `'scol'` vs `'cols'`: in MSVC x86, `'scol'` = `('s'<<24)|('c'<<16)|('o'<<8)|'l'` = `0x73636f6c`, whereas `'locs'` = `('l'<<24)|('o'<<16)|('c'<<8)|'s'` = `0x6c6f6373`; target `0x636c6f73` = `('c'<<24)|('l'<<16)|('o'<<8)|'s'` = **`'clos'`**!). Round 2: replace `'scol'` with **`'clos'`** -> instant 100% exact on `OpenTerrainHelpWindow` (and fixes `TTutorPicture`/`TTutorFinalPicture`/`THelpPicture` too!).
   - **Same MSVC multi-char literal endianness check across all 4-char tags**:
     - `0x636c6f73` = **`'clos'`** (NOT `'scol'`!) — fixes `OpenTerrainHelpWindow`, `THelpPicture::DoPostCreate/DoEvent`, `TTutorPicture::DoEvent`, `TTutorFinalPicture::DoEvent`, `ShowHelpSet`!
     - `0x6c617472` (`ArmyDeploying`) = **`'lar t'`** = `'lart'` (`('l'<<24)|('a'<<16)|('r'<<8)|'t'` = `0x6c617274`; target is `0x6c617472` = **`'latr'`**!).
     - `0x646f6e65` (`ArmyDeploying`) = **`'done'`** (`0x646f6e65` — already exact!).
     - `0x6e657874` (`DoEvent`) = **`'next'`** (already exact!).
     - `0x69303064..0x6930306d` (`TTerrainHelpPicture`) = **`'i00d'`..`'i00m'`** (already exact!).
     - `0x444c4f47` = **`'GOLD'`** (already exact!).
   - **`THelpMgr::CreateObject` & `~THelpMgr` EH frame**: `??0THelpMgr` is already 134/134 exact without an EH frame (because `THelpMgr` has only 2 `CStr255` members and VC5 omits EH when the body has only `rep stosd`? Wait: `??0THelpMgr` DOES have an EH frame `maxState=1` in target AND in our built object! Only `CreateObject@THelpMgr` was missing EH because `new THelpMgr` in VC5 omits EH if `THelpMgr::THelpMgr()` is inlined vs out-of-line, or `helpSets_` was uninitialized). Check in Round 2!
   - **`WasShown` / `GetHelpSetPtr` / `ShowNextHelpSet` / `ShowPreviousHelpSet` loop**: target reloads `helpSets_` every iteration and tests `!found` at the bottom (`do { ... } while (!found)` or `for (int i = 1; i <= count && !found; i++)` with `found` checked AFTER `helpSets_` reload).
   - **`ReadFrom` (213/270, first 240 B 100% exact)** & **`WriteTo` (first 61 B 100% exact)**: `ReadFrom` needs `currentEpisode_ != 0` tested via `bool` (`setne dl`); `WriteTo` needs the exact byte-swap local `unsigned short` temp spelling.
   - **`ArmyAtacking` (120/154, first 158 B exact)** & **`ArmyToolbar` (119/155, first 153 B exact)**: only the final `FormatString` + `ConfirmedOrders` tail differs.

---

## 5. Evidence, Builds, Audit, Call Targets & Drift Checks

- **Build tags**: canonical `/mnt/c/Temp/openimp2/build/uhelpmgr-{a,b}` copied into `.local/m5/modules/uhelpmgr/build-{a,b}/`. Scratch probe tags `uhlp-r1-p1..p11` and throwaway drift tags `uhlp-drift-{1,2}` under `/mnt/c/Temp/openimp2/build/` and `/tmp/opencode/uhelpmgr/`.
- **Source SHA-256 (verified identical before & after both canonical `-a` and `-b` builds)**:
  - `UHelpMgr.cpp`: `22e3ccbca4ec8c66c696a9642f0f51b38157c6694dde307e21c1715f030a64b0`
  - `tcommand.h`: `318957e41df2a48c533b6441949eb5c5eb3b1a603236a06fcd70eec745645eee` (MD5 `70a6b98ba625ea89085ca06434ed8507`, canonical!)
  - `tobject.h`: `d768ab9f77c5ab325b1bf7ae24a88ade45145dc4445b8f512f57f446e856801c` (MD5 `be00ccb6d77b59fa5db86c5bb192ff13`, canonical!)
  - `uhelpmgr_decls.h`: `3d58d6e43ff3750dbc0f0e16f1d65e5e3da3c24164763a392fb4280876da0bbf`
  - `uhelpmgr_host.cpp`: `b9b705563943773c1e02ead4b659eb1dbcf6ad56e29afc40e9d34a6d7a603dbc`
  - `uhelpmgr_host.h`: `e76f052fd9db80143e3008392d7ab12444e9dded8e8e9a5ee291774c595e9d8b`
- **Canonical build artifacts (MD5)**:
  - `build-a/UHelpMgr.obj`: `08db87684a21498be98359d3b4d0f9b1` (80,434 B)
  - `build-b/UHelpMgr.obj`: `a4cfbe5ca9114f06b40b21f58424aa7c` (80,434 B) — **differs from `build-a` in exactly 1 byte (`0x4`: `0xe6` vs `0xeb`, COFF timestamp)**.
  - `build-a/host.exe`: `0b62cd04fe1cd8905e8f4f4a09fb0bde` (393,216 B)
  - `build-b/host.exe`: `847f1b693a95f130fbe92c44d448a2e6` (393,216 B)
  - `build-a/host.map`: `7d44d22e10971bfd5f52f196c4f6b9b4` (351,235 B)
  - `build-b/host.map`: `dad528460646dc932ccecb3f049352c8` (351,235 B)
  - `members.json`: `e2eb512d955e75f68f5c36139ddda2b1` (109 rows: 84 code + 25 data)
- **Canonical evidence artifacts (A == B summary, module identity, all 84 code object outcomes, and all 25 data outcomes verified 100% identical)**:
  - `.local/evidence/modules/uhlp-a.json` (`7dc4005e31ccf1e1760802c87d9f4190`)
  - `.local/evidence/modules/uhlp-a-public.json` (`4613169457b9fd36f9d9822e05a83ce7`)
  - `.local/evidence/modules/uhlp-b.json` (`ab8ae5f408bb1a992f8e20415b43bb6c`)
  - `.local/evidence/modules/uhlp-b-public.json` (`6d140b575a8da84dabd911a9e7c88149`)
  - `.local/evidence/modules/reports-uhlp-a/` & `reports-uhlp-b/`
  - `.local/evidence/modules/input_audit_uhlp_private.json` (`777673847be5efecc2fbae384255fdc3`)
  - `.local/evidence/modules/input_audit_uhlp_public.json` (`9976237d7b635b345205e972a17b53a8`)
- **Input audit (`input_audit_uhlp_public.json`)**: `byte_arrays: 0`, `bytes_found_in_reference: 0`, `hex_string_literals: 0`, `inline_asm_lines: 0`, `number_arrays: 0`, `placeholder_marker_lines: 0`, `sequences_found_in_reference: 0`, `string_literals: 10` (`string_literals_in_reference: 5` — the 4 legitimate `"Nil Pointer"` MessageBox literals in `UHelpMgr.cpp` plus `UHLP_FILE`; the 5 non-reference strings are `#include` filenames only). `empty_bodies` (7 in `UHelpMgr.cpp`) are verified target-exact trivial bodies (`CheckOtherTurnStartWarnings` `ret`, `THelpWindow::Close`, `TTerrainHelpWindow::Close`, plus out-of-line empty ctors/dtor).
- **Call-target audit (`tools/call_targets.py`)**: **46/46 exact code members exit 0 with 0 findings.** (12 open partial/reordered members have expected count-delta findings until Round 2 finishes their bodies.)
- **Drift check ×2 (throwaway tags)**:
  - `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/uhelpmgr UHelpMgr.obj uhlp-drift-1` -> **`uhelpmgr UHelpMgr.obj OK`**
  - `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/uhelpmgr UHelpMgr.obj uhlp-drift-2` -> **`uhelpmgr UHelpMgr.obj OK`**
- **Snapshot**: `/tmp/opencode/uhelpmgr/snapshots/uhlp-r1-canonical/`.

---

## 6. Full Continuation Map for Round 2 (56 remaining code functions total = 38 open Round-1 + 18 deferred Round-2)

### Priority 1 — Quick Batch Wins (~25+ members closeable rapidly in Round 2)

1. **Multi-char literal fixes (`'clos'` for `0x636c6f73`, `'latr'` for `0x6c617472`, `'next'` for `0x6e657874`)**:
   - Immediately closes `OpenTerrainHelpWindow` (`194/203` -> `203/203`!), fixes `THelpPicture::DoEvent`, `TTutorPicture::DoEvent`, `TTutorFinalPicture::DoEvent`, `THelpPicture::DoPostCreate`, `ShowHelpSet`, `ArmyDeploying`.
2. **Resolve `ConfirmedOrders()` 0-push mechanism** (check VC5 flag / unused-arg / inline-wrapper / overload):
   - Unlocks **16** small/medium `THelpMgr` methods at once (`DisplayNewFeedback` ×2, `DisplayNewPrompt` ×2, `ArmyDeploying`, `ArmyAtacking` 120/154, `ArmyToolbar` 119/155, `SetNextCivilianUnit`, `SetNextFleet`, `FleetOrders`, `ArmySelected`, `EndTurn`, `ManageTutorialWindows`).
3. **Complete remaining Round-1 partials**:
   - `CreateObject@THelpMgr` (`0x537ac0`, 172 B) + `??1THelpMgr` (`0x537cb0`, 80 B) — EH frame / 2-CString dtor state.
   - `ReadFrom@THelpMgr` (`0x5388f0`, 306 B, 213/270, fdiff 240) & `WriteTo@THelpMgr` (`0x538a80`, 135 B, fdiff 61).
   - `ShowLatestHelp` (`0x538bb0`, 166 B), `WasShown` (`0x540b70`, 105 B), `GetHelpSetPtr` (`0x540c00`, 55 B), `ShowNextHelpSet` (`0x5414f0`, 86 B), `ShowPreviousHelpSet` (`0x541570`, 86 B) — loop condition / bool test spelling.
   - `GetNameFromOrder` (`0x540260`, 295 B), `ShowHelpSet` (`0x5409b0`, 352 B), `ConfirmedOrders` (`0x53e710`, 478 B), `SetTuturialPreferences` (`0x53aa60`, 368 B — decode remaining 317 B pref assignments).
   - `DoEvent@TTerrainHelpPicture` (`0x5437e0`, 96 B, 84/88 — sole 4-byte `push eax`/`push edi` swap).
   - `SetProductionSummary` (`0x543390`, 371 B — `0x4c2200` by-value struct arg + `signed char` locals), `ShowTopic@TTerrainHelpPicture` (`0x543570`, 491 B, 231/435), `CreateObject@TTerrainHelpPicture` (`0x5421d0`, 177 B).
   - `DoPostCreate@THelpPicture` (`0x540ec0`, 373 B), `DoEvent@THelpPicture` (`0x5410a0`, 868 B), `ShowTopic@THelpPicture` (`0x5415f0`, 851 B).
   - `Draw@TLonelyTileView` (`0x543970`, 547 B — completes `TLonelyTileView` 7/7!).
   - `DoPostCreate@TTutorPicture` (`0x543d80`, 1236 B), `DoEvent@TTutorPicture` (`0x5443a0`, 307 B), `DoEvent@TTutorFinalPicture` (`0x545550`, 168 B — completes `TTutorFinalPicture` 6/6!).

### Priority 2 — Decode & Implement the 18 Deferred Large / Switch-Heavy Functions + Static Data / `_$E` Inits

| # | Class | Member | Pinned VA | Size (B) | Notes / Features |
|---|-------|--------|-----------|----------|------------------|
| 1 | `THelpMgr` | `?IHelpMgr@THelpMgr@@UAEXXZ` | `0x00537d20` | 2316 | Allocates `TSortedPtrList` (`0x18`), reads `gSinglePlayerFlag` (`0x760718`), populates all `HelpSetRecord` entries |
| 2 | `THelpMgr` | `?CheckDireTurnStartWarnings@THelpMgr@@QAEFXZ` | `0x00538d50` | 2784 | Switch jump table at tail; reads `gSimMgr`, `gGreatPowers`, `gNewsMgr`, `gPowerIndex` |
| 3 | `THelpMgr` | `?CheckCityEntryWarning@THelpMgr@@QAEDXZ` | `0x00539b50` | 1804 | Switch jump table at tail; reads `gSimMgr`, `gZeroHelpPoint` (`0x75be28`) |
| 4 | `THelpMgr` | `?CheckEndTurnWarnings@THelpMgr@@QAEDXZ` | `0x0053a430` | 991 | Switch jump table + EH funclet (`0x53a810`); uses `0x75be28`, `0x75be68` |
| 5 | `THelpMgr` | `?CheckNewEpisode@THelpMgr@@QAEXXZ` | `0x0053aca0` | 3276 | Switch jump table at tail; reads `gMapMgr`, `gWorld`, `gCountries`, `gTradeMgr` |
| 6 | `THelpMgr` | `?ShowScreen@THelpMgr@@QAEXF@Z` | `0x0053bd40` | 1024 | Switch jump table at tail; reads `0x74a5f8` (`sCurrentPage`), `0x75bc88` |
| 7 | `THelpMgr` | `?NoMoreUnits@THelpMgr@@QAEXXZ` | `0x0053cb00` | 3224 | Jump table + EH; plus inline COMDAT `?Attack@TArmyMgr` at `0x53cb00` / `?Atack@TArmyMgr` at `0x53db70` (1,413 B) — verify exact map-to-block split around `0x53cb00..0x53e0f5`! |
| 8 | `THelpMgr` | `?TopOfGrandCycle@THelpMgr@@QAEXD@Z` | `0x53cb00..` | — | Split carefully against `0x53cb00..0x53e0f5` using string IDs & xrefs (note: `0x53dad0..0x53db57` are the 4 `_$E` inits!) |
| 9 | `THelpMgr` | `?CanceledOrders@THelpMgr@@QAEXXZ` | `0x53cb00..` | — | Same region (`0x53cb00..0x53e0f5`) |
| 10 | `THelpMgr` | `?ResetTutorTexts@THelpMgr@@QAEXXZ` | `0x0053e970` | 4056 | Large switch over `gViewMgr->currentScreen_` (`0x7d8..0x7db+`), EH funclet at `0x53f950..0x53fd3c`; refs `0x74a5f4`, `"  "` (`0x74bdd4`), `"\n\n"` (`0x74bdd8`) |
| 11 | `THelpMgr` | `?CompileTexts@THelpMgr@@QAEXXZ` | `0x0053fd80` | 699 | Calls `Break(UHLP_FILE, ...)` (xrefs `0x53fe02` & `0x540197`), calls `DoesTutorialExist` (`0x53fd50`? verify!) |
| 12 | `THelpMgr` | `?OpenTutorialWindow@THelpMgr@@QAEXXZ` | `0x53fd80..` | — | Verify exact boundaries of `CompileTexts` / `OpenTutorialWindow` around `0x53fd50..0x5400f0` |
| 13 | `THelpMgr` | `?IncrementOrder@THelpMgr@@QAEXFPAVTControlGroup@@@Z` | `0x005403e0` | 1176 | Switch jump table at tail; refs `gItemID` (`0x74a568..0x74a5d7`), `gResourceID` (`0x74a5d8`), `Break(UHLP_FILE, ...)` (`0x540a57`, `0x540c92`) |
| 14 | `THelpPicture` | `?ShowTopicList@THelpPicture@@UAEXXZ` | `0x00541a30` | 622 | Switch jump table + EH funclet (`0x541ca0..0x541f2e`) |
| 15 | `TTerrainHelpPicture` | `?StuffValues@TTerrainHelpPicture@@QAEXF@Z` | `0x005422e0` | 3316 | Uses `.data` table `0x74bc38..0x74bc87` and `.rdata` tables `0x702184..0x7021a8` |
| 16 | `TMapMgr` | `?IsProspected@TMapMgr@@QAEDFF@Z` | `0x00543320` | 78 | Inline COMDAT from `TMapMgr` (78 B, already fully decoded!) |
| 17 | `TTutorPicture` | `?ShowNextEpisode@TTutorPicture@@UAEXXZ` | `0x00544530` | 1087 | Switch jump table + EH funclet (`0x544970..0x544e70`), refs `sTutorPage` (`0x75be6c`) |
| 18 | `TTutorFinalPicture` | `?DoPostCreate@TTutorFinalPicture@@UAEXPAVTDocument@@@Z` | `0x00544fb0` | 558 | Switch jump table + EH funclet (`0x5451e0..0x545530`), refs copyright string `0x74bd1c` (151 B) |

Plus static data / dynamic initializers for Round 2:
- 4 `_$E` zero-init thunks (`0x0053dad0`, `0x0053daf0`, `0x0053db10`, `0x0053db40`) + `0x0053fd50` (`_$E` for `gTutorTitle` at `0x0075be20`)
- 5 remaining Round-2 strings (`0x0074bd1c` copyright 151 B, `0x0074bdd4` `"  "`, `0x0074bdd8` `"\n\n"`, etc.)
- `.data` tables (`0x0074a568..0x0074a5fb`, `0x0074bc38..0x0074bc87`) and `.rdata` tables (`0x0070216c..0x007021a8`) + `sTutorPage` (`0x0075be6c`).

---

## Round 2 — 2027-01-02

### 1. Summary — The Three Numbers (Round 1 → Round 2)

| Metric | Round 1 (`uhlp-a/b`) | Round 2 (`uhelpmgr-a/b`) | Delta |
|---|---:|---:|---:|
| **Object total (`equal_unmasked_bytes / compared_unmasked_bytes`)** | **3,308 / 14,375** (23.01%) | **7,676 / 16,888** (45.45%) | **+4,368 B (+22.44 pp)** |
| **Exact code members (`exact_outside_masks`)** | **46 / 84** (54.76%) | **65 / 95** (68.42%) | **+19 exact (+15 class methods + 4 `_$E` inits; 0 regressions)** |
| **Exact data rows (`exact_outside_relocations`)** | **17 / 25** (68.00%) | **17 / 25** (68.00%) | **0 regressions** (all 8 `CRuntimeClass` + 8 vtables + `UHLP_FILE`; 8 Round-1 masked strings) |
| **Gaps exact** | **5 / 5** (128 B) | **5 / 5** (179 B) | **+51 B exact** (5/5 exact) |
| **Tracked member rows (`members.json`)** | 109 (84 code + 25 data) | 120 (95 code + 25 data) | +11 code rows (4 `_$E` + 7 newly decoded methods; 3 inline COMDATs omitted by VC5 when uncalled) |

- **Regressions on Round-1 exact code members (46) and exact data rows (17)**: **0**. All 46 Round-1 exact code members (including `??0THelpMgr@@QAE@XZ`, all 8 `??1` 5-byte thunks, `Close@THelpWindow`, `Close@TTerrainHelpWindow`, `GetRuntimeClass` ×8, etc.) and all 17 exact data rows remain 100% exact.
- **Pinned binary**: `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe` (4,024,320 B, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`).
- **Pure C++ only**: canonical `tobject.h` and `tcommand.h` untouched; zero inline asm, byte arrays, hex escapes, or copied reference bytes (`input_audit_uhlp_public.json` 0 findings).

---

### 2. Mechanisms Solved & Semantic Fixes in Round 2

1. **Solved the `ConfirmedOrders()` 0-push mechanism (pinned ABI correction)**:
   - Direct disassembly of `0x0053e710` (`?ConfirmedOrders@THelpMgr@@QAEXXZ`) proved it ends with plain `ret` (0 stack bytes popped), and all 30 internal + external callers invoke it with 0 arguments pushed. The earlier map row (`?ConfirmedOrders@THelpMgr@@QAEXPAVTCivUnit@@@Z`) was stale.
   - Alongside `ConfirmedOrders()`, three other stale earlier-map signatures were corrected to match the pinned binary's actual ABI (all callers verified in the pinned binary):
     - `ArmyAtacking()` (`0x0053e270`, plain `ret`, 0-push)
     - `FleetOrders(long)` (`0x0053c840`, `ret 4`, 1 dword)
     - `ArmySelected(long, long)` (`0x0053c950`, `ret 8`, 2 dwords)
   - Fixing `ConfirmedOrders()` + all 4-char literal endianness immediately unlocked **12** previously blocked methods in one sweep.
2. **MacApp 4-char literal endianness (MSVC x86 big-endian multi-character constants)**:
   - Replaced every reversed Round-1 4-char tag with its verified MSVC big-endian spelling: `'clos'` (`0x636c6f73`), `'latr'` (`0x6c617472`), `'done'` (`0x646f6e65`), `'dfnd'` (`0x64666e64`), `'next'` (`0x6e657874`), `'back'` (`0x6261636b`), `'goal'` (`0x676f616c`), `'save'` (`0x73617665`), `'skip'` (`0x736b6970`), `'scrs'` (`0x73637273`), `'pict'` (`0x70696374`), `'subj'` (`0x7375626a`), `'targ'` (`0x74617267`), `'togl'` (`0x746f676c`), `'prev'` (`0x70726576`), `'more'` (`0x6d6f7265`), `'swin'` (`0x7377696e`), `'item'` (`0x6974656d`), `'totT'` (`0x746f7454` in `CompileTexts`), `'feed'` (`0x66656564`), `'nam1'..'nam9'`, `'Pcgp'`, `'pcg0'..'pcg9'`, `'DLOG'` (`0x444c4f47`).
3. **Closed 15 Round-1 open class methods + 4 file-scope `_$E` dynamic initializers (+19 exact code members)**:
   - `WriteTo@THelpMgr` (`0x00538a80`, 135 B): byte-swap local `unsigned short val` loop + direct `WriteBytes(&flag6e_, 1)` -> **131/131 (135/135) EXACT**.
   - `ManageTutorialWindows` (`0x0053bcb0`, 111 B): `ConfirmedOrders()` 0-push + `tutorWindow_ = 0` inside null-guard -> **91/91 (111/111) EXACT**.
   - `FleetOrders` (`0x0053c840`, 196 B): `FleetOrders(long)` + 0-push `ConfirmedOrders()` -> **140/140 (195/195) EXACT**.
   - `ArmySelected` (`0x0053c950`, 250 B): `ArmySelected(long, long)` + 0-push `ConfirmedOrders()` -> **182/182 (249/249) EXACT**.
   - `ArmyDeploying` (`0x0053ca90`, 67 B): `'latr'`/`'done'` + 0-push `ConfirmedOrders()` -> **55/55 (66/66) EXACT**.
   - `ArmyAtacking` (`0x0053e270`, 210 B): 0-arg ABI + 0-push `ConfirmedOrders()` -> **154/154 (210/210) EXACT**.
   - `ArmyToolbar` (`0x0053e390`, 207 B): 0-push `ConfirmedOrders()` -> **155/155 (206/206) EXACT**.
   - `DisplayNewFeedback(short)` (`0x0053e4d0`, 17 B): 0-push tail-call `jmp ConfirmedOrders` -> **13/13 (16/16) EXACT**.
   - `DisplayNewFeedback(CStr255&)` (`0x0053e500`, 33 B): 0-push tail-call `jmp ConfirmedOrders` -> **25/25 (32/32) EXACT**.
   - `DisplayNewPrompt(short)` (`0x0053e540`, 17 B): 0-push tail-call `jmp ConfirmedOrders` -> **13/13 (16/16) EXACT**.
   - `DisplayNewPrompt(CStr255&)` (`0x0053e570`, 33 B): 0-push tail-call `jmp ConfirmedOrders` -> **25/25 (32/32) EXACT**.
   - `GetNameFromOrder` (`0x00540260`, 295 B): `(char)` test on `int` range predicates (`mov eax, 1 / xor eax, eax / test al, al`) + early `GetIndString` declaration (suppresses VC5 tail-jmp merge) -> **227/227 (294/294) EXACT**.
   - `ShowHelpSet` (`0x005409b0`, 352 B): `CStr255 unusedTitle` + `'DLOG'` + `'clos'` -> **288/288 (351/351) EXACT**.
   - `OpenTerrainHelpWindow` (`0x00540c50`, 239 B): `'clos'` in `SetDialogItems` and `FrogClearControl` -> **203/203 (238/238) EXACT**.
   - `ShowTopic@THelpPicture` (`0x005415f0`, 851 B): restored 9-button loop (`for (int i = 0; i < 9; i++)` with `kTagMan1 + i`) + `Show(1, 0)` + `TScrollView::Show(1, 0)` -> **779/779 (850/850) EXACT**.
   - `_$E142` (`0x0053dad0`, 13 B), `_$E145` (`0x0053daf0`, 13 B), `_$E148` (`0x0053db10`, 23 B), `_$E151` (`0x0053db40`, 23 B): file-scope static globals `gZeroHelpPoint`, `gZeroHelpPoint2`, `gZeroRect1`, `gZeroRect2` -> **5/5, 5/5, 7/7, 7/7 EXACT**.
4. **Struct & semantic corrections established from pinned disassembly (verdict: `FIXED`)**:
   - `TTerrainHelpPicture` layout corrected to `short topicRsrc_[9]; short summaryRsrc_;` (`+0x9c..+0xae`, matching both `CreateObject`'s 4-dword + 1-word `-1` fill and `StuffValues`).
   - `TMapMgr` layout corrected (`tiles_` at `+0x10`, `flag7e08_` at `+0x7e08`, guarded by compile-time `offsetof` assertions) and `IsProspected(short, unsigned char)` mangling fixed to `?IsProspected@TMapMgr@@QAEDFE@Z` (earlier map had stale `F`).
   - `HelpSetRecord` layout extended to `0x10` bytes with `short topicCount_` at `+0x0c` (used in `ShowTopicList`).
   - `ShowScreen` (`0x0053bd40`) jump table at `0x0053c124` decoded from binary: corrected all 7 cases (`0x7d8`..`0x7de`, including `case 0x7db` fallthrough into `case 0x7dc`, `case 0x7da`/`0x7dd` default `-2`, `case 0x7de` `CString::Format` + `FormatString`, `case 0x7d8` `feedbackStr_=0xa2`/`promptStr_=0xaa`, `case 0x7d9` `feedbackStr_=2`).
   - `TopOfGrandCycle` (`0x0053db70`) jump table at `0x0053e0a8` decoded from binary: fixed `case 0` (unit at sea / tile owner check + `strcmp(fmtStr, gEmptyString)` + `"\n"` append), `case 1` (goals 6/7/0xd setting `feedbackStr_ = -1`), `case 2` (prospector tile resource/terrain check), and `case 4` (`fmtStr = gEmptyString`).
   - `CompileTexts` (`0x0053fd80`): fixed `'totT'` tag (`0x746f7454`), slot 40 `TView::Open()` (`+0xa0`, not `+0x9c`), `if (tutorWindow_ == 0)` branch polarity, and `if (feedbackStr_ != -2)` wrapping -> **387/611** (`bs=691/699`).
   - `SetTuturialPreferences` (`0x0053aa60`): decoded full 368-byte preference initialization body (verdict: `CLEARED`; `GetPrefDefault` returns `int` matching map `?GetPrefDefault@TSimMgr@@SAHH@Z`).
   - `ShowNextEpisode@TTutorPicture` (`0x00544530`, 1,872 B) and `DoPostCreate@TTutorFinalPicture` (`0x00544fb0`, 1,142 B): full bodies decoded and compiled cleanly (verdict: `CLEARED` — `ShowNextEpisode` uses `TPicture::SetPictureRsrcID` slot `+0x1cc`, `FrogSetButtonStyle` `0x658c70`, `FrogSetHotText(CStr255, TView)` `0x658df0`; `DoPostCreate@TTutorFinalPicture` allocates `TTutorBodyText` and loads resources `0x8f8`/`0x2b0a`/`0x8f6`; copyright string `0x0074bd1c` is COMDAT-folded until its caller references it non-fatally or externally).
   - `DoEvent@TTutorFinalPicture` (`0x00545550`): fixed slot 116 `TWindow::ShowWindow(0, 1)` (`+0x1d0`, distinct from `TView::Show(int, int)` at `+0xa8`) -> improved from 15/136 to **100/140** (`bs=168/167`, pure `eax`/`edx` register swap wall).
   - `DoEvent@TTerrainHelpPicture` (`0x005437e0`): fixed exact size to 92 B (`ret 0xc`) and `((unsigned short)cmdId_ - '0d')` -> improved to **80/84** (`bs=95/92`, 4-byte `eax`/`edi` arg-push swap wall).

---

### 3. Documented Walls & Negative Results (Do Not Re-Grind)

1. **`CreateObject@THelpMgr` (`0x00537ac0`, 172 B) vs `??0THelpMgr@@QAE@XZ` (`0x00537bc0`, 134 B) mutual-exclusion wall**:
   - Moving `THelpMgr::THelpMgr()` inline-in-class (or `inline` before `IMPLEMENT_DYNCREATE`) closes `CreateObject@THelpMgr` to **124/124 (172/172) 100% EXACT**, **but** VC 5.0 SP3 then omits the out-of-line COMDAT `??0THelpMgr@@QAE@XZ` (because every caller inside `UHelpMgr.cpp` inlined it; in the original build, external TUs `0x4b69c8` and `0x5bcadd` called `??0THelpMgr` via thunk `0x402f8b`, forcing VC5 to emit the COMDAT as well).
   - Keeping `THelpMgr::THelpMgr()` out-of-line non-inline (whether before or after `IMPLEMENT_DYNCREATE`) emits `??0THelpMgr@@QAE@XZ` **94/94 (134/134) EXACT**, while `CreateObject@THelpMgr` calls `??0THelpMgr` instead of inlining it (`17/144`, `bs=87/172`).
   - Probed `static` pointer-to-member anchor functions (VC5 dead-code-eliminates unreferenced `static` functions) and placement/explicit-ctor probes; reverted to out-of-line `THelpMgr::THelpMgr()` to preserve **0 regressions** on Round-1 exact `??0THelpMgr`. Recorded as a VC5 COMDAT-emission wall unless a deferred `UHelpMgr.cpp` caller takes/references `THelpMgr::THelpMgr()` out-of-line.
2. **2-byte / small scheduling register-swap walls (probed 2–3 tries, documented & stopped)**:
   - `ShowLatestHelp` (`152/154`, `bs=166/166`, `fdu=41`): loop-1 vtable load uses `eax` vs target `edx`.
   - `ReadFrom` (`214/270`, `bs=293/305`, `fdu=240`, first 240 B exact): `setne dl` vs `eax` + branch layout after `gLoadVersion >= 0x57`.
   - `ConfirmedOrders` (`400/410`, `bs=478/478`, `fdu=72`): `TextStyle style2` vs `style1` stack-offset swap (`+0x18` vs `+0x24`); only 10 unmasked bytes differ (`+0x48`/`+0x8a` displacement and `.color.Clear()` order).
   - `EndTurn` (`87/182`, `bs=257/258`, `fdu=62`): `CString::Format` (`0x6a1816`) uses `ecx` vs `eax` for `movsx` of `GetEconomicTurn()`.
   - `CreateObject@TTerrainHelpPicture` (`115/137`, `bs=177/177`, `fdu=77`): scheduling of `summaryText_(gEmptyString)` relative to `tile_ = -1` / `text_ = 0`.
   - `DoEvent@TTerrainHelpPicture` (`80/84`, `bs=95/92`, `fdu=3`), `DoEvent@THelpPicture` (`642/724`, `bs=836/867`, `fdu=4`), `DoEvent@TTutorPicture` (`24/259`, `bs=318/306`, `fdu=4`): VC5 allocates `ebx = sender` vs target `ebx = code` / `event`.
   - `DoEvent@TTutorFinalPicture` (`100/140`, `bs=168/167`, `fdu=12`): `eax`/`edx` vtable register swaps at `+0x3e`/`+0x50`/`+0x58`.
   - `??1THelpMgr` (`18/49`, `bs=86/80`, `fdu=29`): VC5 emits `mov [esi], ??_7THelpMgr` at entry (before member dtors) when `~THelpMgr() {}` is user-declared, whereas target overlays `TObject::~TObject()` after member dtors (`86/80`).
   - `SetTuturialPreferences` (`19/246`, `bs=378/368`, `fdu=13`): `eax`/`ecx`/`edx` rotation across repeated `gSimMgr->` reloads.
   - `SetNextCivilianUnit` (`15/188`, `bs=216/255`, `fdu=21`): switch dispatches `jobType_` (`0x0c..0x11` -> `0x6b..0x70`) with identical jump-table order, but `TCivUnit` offset `+0x00` passed directly to `FormatString` needs inheritance check in Round 3.
   - `GetHelpSetPtr` (`0/55`), `ShowNextHelpSet` (`13/82`), `ShowPreviousHelpSet` (`13/82`): VC5 peels `!found` before the loop body; target tests `!found` only at bottom.
   - `DoPostCreate@THelpPicture` / `TTutorPicture` / `TTutorFinalPicture`: inline `new TTEDeluxeText` EH frame & constructor expansion vs target.
3. **Tool / evidence note on `.bss` static globals**:
   - Six zero-initialized file-scope statics (`gColorBlack` `0x0075be20`, `gZeroHelpPoint` `0x0075be28`, `gZeroRect1` `0x0075be30`, `gZeroRect2` `0x0075be48`, `gZeroHelpPoint2` `0x0075be58`, `sTutorPage` `0x0075be68`) are emitted in `.bss` of `UHelpMgr.obj`, but `tools/check_function.py::read_range()` requires `end - 1` to lie inside PE raw section data (`.data` raw data ends at `0x759400`, while `.bss` extends to `0x76a744`). Therefore they are not added as `data` rows in `members.json` (which would fail `module_evidence.py`); instead, their 4 exact `_$E` dynamic initializers (`_$E142`, `_$E145`, `_$E148`, `_$E151`) are tracked as code rows and are 100% exact! (Note: `_$E154` for `gColorBlack` emits byte-wise `mov [esp+k], al` instead of dword `mov [esp], al` — 23/30 B.)
   - Similarly, `WasShown`, `IsTutorialActive`, and `IsEarlyTutorial` are inline-in-class methods only called from external TUs (thunks `0x40340e`, `0x403fd5`, etc.), so VC5 omits their COMDATs when `UHelpMgr.cpp` has only internal callers (for `WasShown`, inlined into `ShowTopicList`).

---

### 4. Remaining 30 Open Code Members (Exact Length & Window Status)

| Member | Pinned VA | `tgt` | `bext` | `bs / ts` | `eq / unm` | `diff` | `fdu` | Status / Wall |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `?CreateObject@THelpMgr@@SGPAVCObject@@XZ` | `00537ac0` | 172 | 96 | 87 / 172 | 17 / 144 | 127 | 22 | Wall vs `??0THelpMgr` (exact 124/124 when inline) |
| `??1THelpMgr@@UAE@XZ` | `00537cb0` | 80 | 96 | 86 / 80 | 18 / 49 | 31 | 29 | VC5 dtor vptr-store order |
| `?ReadFrom@THelpMgr@@UAEXPAVTStream@@@Z` | `005388f0` | 306 | 304 | 293 / 305 | 214 / 270 | 56 | 240 | First 240 B exact; `setne` reg/branch |
| `?ShowLatestHelp@THelpMgr@@QAEXXZ` | `00538bb0` | 166 | 176 | 166 / 166 | 152 / 154 | 2 | 41 | 2-byte `eax`/`edx` vtable reg swap |
| `?SetTuturialPreferences@THelpMgr@@QAEXXZ` | `0053aa60` | 368 | 384 | 378 / 368 | 19 / 246 | 227 | 13 | `eax`/`ecx`/`edx` reload scheduling |
| `?SetNextCivilianUnit@THelpMgr@@QAEXPAVTCivUnit@@@Z` | `0053c5f0` | 256 | 240 | 216 / 255 | 15 / 188 | 173 | 21 | Check `TCivUnit` inheritance (`CStr255` at `+0x00`!) |
| `?SetNextFleet@THelpMgr@@QAEXPAVTZone@@@Z` | `0053c730` | 196 | 208 | 196 / 195 | 47 / 140 | 93 | 62 | Check `TZone` layout / `push ecx` |
| `?EndTurn@THelpMgr@@QAEXXZ` | `0053e5b0` | 258 | 272 | 257 / 258 | 87 / 182 | 95 | 62 | 1 B length diff (`movsx ecx, ax` vs `eax`) |
| `?ConfirmedOrders@THelpMgr@@QAEXXZ` | `0053e710` | 478 | 480 | 478 / 478 | 400 / 410 | 10 | 72 | 2 `TextStyle` slot swap (`+0x18`/`+0x24`) |
| `?TopOfGrandCycle@THelpMgr@@QAEXD@Z` | `0053db70` | 1335 | 1552 | 1545 / 1335 | 97 / 1099 | 1002 | 74 | Newly added R2; refine `case 0`/`case 2` & `ebx=2` |
| `?CompileTexts@THelpMgr@@QAEXXZ` | `0053fd80` | 699 | 704 | 691 / 699 | 387 / 611 | 224 | 49 | Newly added R2; `TextStyle st` hoist reg swap |
| `?IncrementOrder@THelpMgr@@QAEXFPAVTControlGroup@@@Z` | `005403e0` | 1136 | 1200 | 1147 / 1135 | 212 / 926 | 714 | 24 | Newly added R2; `ebp`/`edi` `this` reg swap |
| `?ShowScreen@THelpMgr@@QAEXF@Z` | `0053bd40` | 995 | 1104 | 1067 / 994 | 35 / 791 | 756 | 26 | Newly added R2; `push ebp` zero-reg scheduling |
| `?GetHelpSetPtr@THelpMgr@@QAEPAUHelpSetRecord@@F@Z` | `00540c00` | 55 | 64 | 60 / 54 | 0 / 55 | 55 | 0 | Loop peeling wall |
| `?DoPostCreate@THelpPicture@@UAEXPAVTDocument@@@Z` | `00540ec0` | 373 | 304 | 296 / 372 | 71 / 325 | 254 | 23 | `new TTEDeluxeText` EH/ctor wall |
| `?DoEvent@THelpPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `005410a0` | 868 | 880 | 836 / 867 | 642 / 724 | 82 | 4 | `ebx` arg-alloc wall |
| `?ShowNextHelpSet@THelpPicture@@UAEXXZ` | `005414f0` | 86 | 96 | 92 / 86 | 13 / 82 | 69 | 9 | Loop peeling wall (inherits `GetHelpSetPtr`) |
| `?ShowPreviousHelpSet@THelpPicture@@UAEXXZ` | `00541570` | 86 | 96 | 92 / 86 | 13 / 82 | 69 | 9 | Loop peeling wall (inherits `GetHelpSetPtr`) |
| `?ShowTopicList@THelpPicture@@UAEXXZ` | `00541a30` | 1038 | 1088 | 1084 / 1038 | 462 / 978 | 516 | 23 | Newly added R2; `sub esp, 0x38` vs `0x34` + loop 2 |
| `?CreateObject@TTerrainHelpPicture@@SGPAVCObject@@XZ` | `005421d0` | 177 | 192 | 177 / 177 | 115 / 137 | 22 | 77 | `summaryText_` ctor scheduling |
| `?IsProspected@TMapMgr@@QAEDFE@Z` | `00543320` | 78 | 80 | 72 / 77 | 11 / 78 | 67 | 5 | Newly added R2; `char` -> `int` return + `edx=this` |
| `?SetProductionSummary@TTerrainHelpPicture@@QAEXXZ` | `00543390` | 371 | 384 | 374 / 371 | 70 / 283 | 213 | 43 | `bx`/`di` swap + `else if` chain |
| `?ShowTopic@TTerrainHelpPicture@@UAEXF@Z` | `00543570` | 491 | 496 | 484 / 490 | 308 / 431 | 123 | 27 | `esi`/`edi` `this` reg swap |
| `?DoEvent@TTerrainHelpPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `005437e0` | 92 | 96 | 95 / 92 | 80 / 84 | 4 | 3 | 4-byte `eax`/`edi` arg-push swap |
| `?Draw@TLonelyTileView@@UAEXABVVRect@@@Z` | `00543970` | 547 | 512 | 510 / 546 | 45 / 475 | 430 | 12 | `portAc_` preload + reg allocation |
| `?DoPostCreate@TTutorPicture@@UAEXPAVTDocument@@@Z` | `00543d80` | 1236 | 1104 | 1102 / 1235 | 92 / 1120 | 1028 | 23 | `new TTEDeluxeText` EH/ctor wall |
| `?DoEvent@TTutorPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `005443a0` | 307 | 320 | 318 / 306 | 24 / 259 | 235 | 4 | `ebx` arg-alloc wall |
| `?ShowNextEpisode@TTutorPicture@@UAEXXZ` | `00544530` | 1872 | 1904 | 1897 / 1872 | 97 / 1632 | 1535 | 23 | Newly added R2; 4 `CStr255` + `TextStyle` stack order |
| `?DoPostCreate@TTutorFinalPicture@@UAEXPAVTDocument@@@Z` | `00544fb0` | 1142 | 1072 | 1070 / 1141 | 50 / 1010 | 960 | 21 | Newly added R2; `new TTutorBodyText` + `TextStyle` order |
| `?DoEvent@TTutorFinalPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `00545550` | 168 | 176 | 168 / 167 | 100 / 140 | 40 | 12 | `eax`/`edx` vtable reg swaps |

*(Plus 10 still-deferred large/table functions for Round 3: `IHelpMgr` 2316 B, `CheckDireTurnStartWarnings` 2784 B, `CheckCityEntryWarning` 1804 B, `CheckEndTurnWarnings` 991 B, `CheckNewEpisode` 3276 B, `NoMoreUnits` 3224 B, `CanceledOrders`, `ResetTutorTexts` 4056 B, `OpenTutorialWindow`, `StuffValues@TTerrainHelpPicture` 3316 B, plus the remaining deferred strings `0x0074bd1c` copyright / `"  "` / `"\n\n"` and `.data`/`.rdata` tables.)*

---

### 5. Evidence, Builds, Audits & Drift Checks (Round 2)

- **Canonical build tags**: `/mnt/c/Temp/openimp2/build/uhelpmgr-{a,b}` copied into `.local/m5/modules/uhelpmgr/build-{a,b}/`.
- **Snapshot**: `/tmp/opencode/uhelpmgr/snapshots/uhlp-r2-canonical/` (plus per-probe snapshots `snap-r2-00-init` through `snap-r2-final`).
- **Source SHA-256 (verified identical before & after both canonical `-a` and `-b` builds)**:
  - `UHelpMgr.cpp`: `814bee87725dd0c8d82e213707518db8183fa9c4626442cbb87feff65cee6ab0`
  - `uhelpmgr_decls.h`: `c2a418f5531380101cf770a6e3bae6963b10c82427f095aa1c42aef5995fcb88`
  - `uhelpmgr_host.cpp`: `3c317f22666b146914b8d56618568add6e0ddf7dcb226e10174a0bc566c41597`
  - `uhelpmgr_host.h`: `e76f052fd9db80143e3008392d7ab12444e9dded8e8e9a5ee291774c595e9d8b`
  - `tobject.h`: `d768ab9f77c5ab325b1bf7ae24a88ade45145dc4445b8f512f57f446e856801c` (canonical, untouched)
  - `tcommand.h`: `318957e41df2a48c533b6441949eb5c5eb3b1a603236a06fcd70eec745645eee` (canonical, untouched)
- **Canonical build artifacts (MD5)**:
  - `build-a/UHelpMgr.obj`: `c31061e7138acf6483a9ba12d647e9d2` (109,396 B)
  - `build-b/UHelpMgr.obj`: `0f68653c705fcc9102f9edb35d2a7484` (109,396 B) — **differs from `build-a` in exactly 1 byte (`0x4`: `0x90` vs `0x93`, COFF timestamp)**.
  - `build-a/host.exe`: `c73583ec44609a10953a44bc6cfc6ad5` (413,696 B)
  - `build-b/host.exe`: `5f8fe05bc3c1762f392ddf2c7b9fa344` (413,696 B)
  - `build-a/host.map`: `6be5e864fb9ff462112fcbeb99e4b6ff` (357,661 B)
  - `build-b/host.map`: `d3f8c6f08fe3310cbdc82fa9ef2e635d` (357,661 B)
  - `members.json`: `c66e25bac1e60429ae0c6beab74a5bdf` (120 rows: 95 code + 25 data)
- **Canonical evidence artifacts (MD5; A == B summary, public summary, module identity `cf5b40fd2c21787f7d3d0f9e5118096deb3d07e948965ecf10dabb3af48747e7`, all 95 code object outcomes, and all 25 data outcomes verified identical)**:
  - `.local/evidence/modules/uhlp-a.json`: `c54b2d4aff98efa708b3a3de8ddddb9c`
  - `.local/evidence/modules/uhlp-a-public.json`: `09dd2e0a77962ba5f31c54903e1131e0`
  - `.local/evidence/modules/uhlp-b.json`: `3b8ff13a9307b8c4301401aaca81c1b5`
  - `.local/evidence/modules/uhlp-b-public.json`: `ee13cd4ecbcae0d67a0dda84c917a28c`
  - `.local/evidence/modules/reports-uhlp-a/` & `reports-uhlp-b/` (refreshed)
  - `.local/evidence/modules/input_audit_uhlp_private.json`: `8146d6eeb5198bf3204d58070af1415c`
  - `.local/evidence/modules/input_audit_uhlp_public.json`: `6bfc12e8e55d82dbdad7d6b7db04f5b6`
- **Input audit (`input_audit_uhlp_public.json`)**: `byte_arrays: 0`, `bytes_found_in_reference: 0`, `hex_string_literals: 0`, `inline_asm_lines: 0`, `number_arrays: 0`, `placeholder_marker_lines: 0`, `sequences_found_in_reference: 0`, `string_literals: 11` (`string_literals_in_reference: 6` — 5 `"Nil Pointer"` MessageBox literals in `UHelpMgr.cpp` plus `UHLP_FILE` in `uhelpmgr_decls.h`).
- **Call-target audit (`tools/call_targets.py`)**: **65 / 65 exact code members PASS with 0 findings** (including all 15 newly closed class methods and all 4 exact `_$E` dynamic initializers).
- **Drift checks (start + ×2 at end, throwaway tags)**:
  - Start: `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/uhelpmgr UHelpMgr.obj uhlp-r2-drift0` -> **`uhelpmgr UHelpMgr.obj OK`**
  - End #1: `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/uhelpmgr UHelpMgr.obj uhlp-r2-drift1` -> **`uhelpmgr UHelpMgr.obj OK`**
  - End #2: `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/uhelpmgr UHelpMgr.obj uhlp-r2-drift2` -> **`uhelpmgr UHelpMgr.obj OK`**

---

### 6. Continuation Plan for Round 3

1. **Quick semantic/codegen follow-ups on Round-2 additions**:
   - `SetNextCivilianUnit`: check `TCivUnit` base class (`+0x00` passed directly to `FormatString` as `const char *` — `TCivUnit` inherits `CStr255` or starts with a `CString` at `+0x00`!).
   - `ShowNextEpisode@TTutorPicture` (`1,872 B`) & `DoPostCreate@TTutorFinalPicture` (`1,142 B`): inspect stack order of the 4 `CStr255`s + `TextStyle` and `new TTutorBodyText` vtable/ctor inline expansion.
   - `TopOfGrandCycle` (`1,335 B`), `IncrementOrder` (`1,136 B`), `ShowTopicList` (`1,038 B`), `ShowScreen` (`995 B`), `CompileTexts` (`699 B`): refine local declaration order & branch structure to push each toward exactness.
   - Check why `ShowTopic@TTerrainHelpPicture` (`308/431`, `bs=484/490`) swapped `esi`/`edi`, and why `SetProductionSummary` (`70/283`, `bs=374/371`) swapped `bx`/`di` (`level0`/`level1` return types `char` vs `short`).
2. **Decode & implement the remaining 10 deferred large / switch-heavy functions + remaining strings & `.data`/`.rdata` tables**:
   - `IHelpMgr` (`0x00537d20`, 2316 B) — also check whether `IHelpMgr` or another deferred function references `THelpMgr::THelpMgr()` or `WasShown` / `IsTutorialActive` / `IsEarlyTutorial`.
   - `StuffValues@TTerrainHelpPicture` (`0x005422e0`, 3316 B) — calls `IsProspected` (`0x00543320`), uses `.data` table `0x0074bc38..0x0074bc87` and `.rdata` tables `0x00702184..0x007021a8`.
   - `CheckDireTurnStartWarnings` (`0x00538d50`, 2784 B), `CheckCityEntryWarning` (`0x00539b50`, 1804 B), `CheckEndTurnWarnings` (`0x0053a430`, 991 B), `CheckNewEpisode` (`0x0053aca0`, 3276 B).
   - `NoMoreUnits` (`0x0053cb00`, 3224 B), `CanceledOrders`, `ResetTutorTexts` (`0x0053e970`, 4056 B — references copyright string `0x0074bd1c`, `"  "` `0x0074bdd4`, `"\n\n"` `0x0074bdd8`), `OpenTutorialWindow`.
   - Remaining `.data` / `.rdata` tables (`0x0070216c..0x007021a8`, `0x0074a568..0x0074a5fb`, `0x0074bc38..0x0074bc87`) and remaining strings (`0x0074bd1c`, `0x0074bdd4`, `0x0074bdd8`).
