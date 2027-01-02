# UOptionViews.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND 1

Unit: **`D:\Epsilon\Cross\UOptionViews.cpp`** — the Preferences, Flag Options, Game Info, Load/Save, Artist Credits slider, Two-Pic Slider, Query Floater, Credits, and Difficulty selection views TU (`UOptionViews.obj`).

Pinned-image scope (`0x005bbf70..0x005c4630`): **92 code blocks** = **78 unique named non-CRT functions + 1 inlined `TrackMouse` copy (`0x005c2350`) = 79 non-CRT code blocks (`26,044` target code bytes)** plus **13 CRT `_$E`/atexit helpers**; **20 string literals (`330` raw bytes / `360` 4-byte-aligned slot bytes)** in `.data` (`0x0074d8c0..0x0074da5e`); **10 `CRuntimeClass` records** (`0x00708ea0..0x00708f90`), **10 MFC-string-pooled vtables** (1,170 total slots), and **20 B `.rdata` constants** (`0x00708e88..0x00708e9c`, `0x00708f90..0x00708fa8`); **5 `.data`/`.bss` globals** (`0x75cd38..0x75ec44`, `0x75f280..0x75f2c8`, including `thePrefItems[98]` = 7,840 B).

Status (Round 1 bootstrap — zero undecoded stub bodies shipped in `UOptionViews.obj`):
- **Code (`49` of `79` non-CRT members = `49` code rows, `4,646` target bytes)**:
  - **OBJECT TOTAL**: **`3,382 / 3,861` unmasked bytes equal (`87.6%`)**, `785` relocation bytes masked, `0` missing (`4,646` target bytes vs `4,651` built bytes across all 49 rows; 46/49 length-exact).
  - **EXACT-MEMBER COUNT**: **`36 / 49` exact outside relocation masks (`73.5%`)** (`10/10` `CreateObject`, `10/10` `GetRuntimeClass`, `3/3` UOptionViews-owned `??_G`, `2/2` out-of-line `??0`, `11` additional decoded methods).
  - **Remaining `13 / 49` open rows**: `3` shared VC5 empty-dtor wall (`??1TGamePreferencesPicture`, `??1TGameInfoPicture`, `??1TTwoPicSlider`: 11 B vs 5 B) + `10` semantically cleared decoded candidates (`SeparateString`, `TurnToPage`, `ExitScreen`, `FindSlotWithSeed`, `RefreshSubs`, `TrackMouse`, `SetPicture`, `TCreditsPicture::DoPostCreate`, `TCreditsPicture::DoEvent`, `TDifficultyPicture::DoEvent` — 3 length-exact, 1 within -2 B, 2 within ±3 B, 3 small scheduling spills).
  - **`call_targets.py`**: **`49 / 49` zero-finding matches** across all accepted code members.
- **Data (`32 / 32` rows exact)**:
  - `10 / 10` `CRuntimeClass` records exact outside relocations (`12/12` unmasked B each = `120/120` B, verified field-by-field: name, `sizeof`, `0xFFFF` schema, `CreateObject`, base class, `next == 0`).
  - `12 / 12` string literals raw exact (`236 / 236` B: all 10 class-name strings + `"rb"` + `"D:\\Epsilon\\Cross\\UOptionViews.cpp"`).
  - `10 / 10` vtables extent-exact (`4,636 / 4,636` B, `built_stripped == target_stripped` on all 10) and verified **100% slot-for-slot and 100% all-slots-relocated** (`1,170 / 1,170` relocations, `0` slot mismatches; see §5 note on `tools/check_function.py:94` reporting `exact_outside_masks: false` on all-pointer vtables).
- **`input_audit.py`**: `0` binary inputs, `0` byte arrays, `0` number arrays, `0` hex strings, `0` inline asm, `0` bytes/sequences found in reference, `0` placeholder markers in `UOptionViews.cpp` (1 comment hit on the word `placeholders` in header line 8; see §6).
- **Drift checks (`hunt_drift.py` ×2)**: **PASS (`OK` ×2)** against canonical `build-a/UOptionViews.obj`.

Evidence prefix: **`uopt`** (verified no `.local/evidence/modules/uopt-*` existed prior to bootstrap).
Staging isolation: private directory `/mnt/c/Temp/openimp2/src-d/Epsilon/Cross/uoptionviews/` with `UOPT_FILE` = `"D:\\Epsilon\\Cross\\UOptionViews.cpp"` and canonical `tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`).

---

## 1. Recon & Anchors (pinned target verified)

Target: `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe` (4,024,320 bytes), SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.

### 1.1 Ten `CRuntimeClass` records in `.rdata` (`0x00708ea0..0x00708f90`, const `@@B`, schema `0xFFFF` = `IMPLEMENT_DYNCREATE`, 0 `_$E` initializers)

| # | Class | Record VA | Name String VA | `sizeof` | Base Class | `CreateObject` ILT → VA | `??0`/`??_G`/`??1` COMDAT owner |
|---|-------|-----------|----------------|----------|------------|-------------------------|----------------------------------|
| 1 | `TGamePreferencesPicture` | `0x00708ea0` | `0x0074d998` (24 B) | `0xa8` (168) | `TPicture` (`0x006f4530`) | `0x0040754a` → `0x005bc8b0` | **`UOptionViews.obj`** (`0x5bc950`/`0x5bc980`/`0x5bc9b0`) |
| 2 | `TFlagOptionsPicture` | `0x00708eb8` | `0x0074d980` (20 B) | `0x94` (148) | `TPicture` (`0x006f4530`) | `0x0040a394` → `0x005be370` | `AmbitDoc.obj` (implicit inline) |
| 3 | `TGameInfoPicture` | `0x00708ed0` | `0x0074d96c` (17 B) | `0x94` (148) | `TPicture` (`0x006f4530`) | `0x00402f9a` → `0x005bea00` | `??0` inline; `??_G`/`??1` in **`UOptionViews.obj`** (`0x5bea80`/`0x5beab0`) |
| 4 | `TLoadSavePicture` | `0x00708ee8` | `0x0074d958` (17 B) | `0xac` (172) | `TPicture` (`0x006f4530`) | `0x00407ea0` → `0x005bee80` | `AmbitDoc.obj` (`??0` inline-in-class) |
| 5 | `TTheWorldRevolvesAroundTheArtistsSlider` | `0x00708f00` | `0x0074d924` (40 B) | `0xac` (172) | `TBackgroundPicture` (`0x0070b660`) | `0x00407879` → `0x005c2040` | `??0` inline; `??_G`/`??1` in **`UOptionViews.obj`** (`0x5bdd90`/`0x5bddc0`) |
| 6 | `TTwoPicSlider` | `0x00708f18` | `0x0074d914` (14 B) | `0x9c` (156) | `TControl` (`0x006f44d0`) | `0x00409868` → `0x005c2400` | `??0` inline-in-class; `??_G`/`??1` in **`UOptionViews.obj`** (`0x5c24c0`/`0x5c24f0`) |
| 7 | `TQueryFloater` | `0x00708f30` | `0x0074d904` (14 B) | `0x94` (148) | `TPicture` (`0x006f4530`) | `0x00403f1c` → `0x005c2c30` | `AmbitDoc.obj` (implicit inline) |
| 8 | `TCreditsPicture` | `0x00708f48` | `0x0074d8f0` (16 B) | `0x94` (148) | `TPicture` (`0x006f4530`) | `0x00409a70` → `0x005c33c0` | `AmbitDoc.obj` (`??0`/`??_G`/`??1`/`Hilite`) |
| 9 | `TDifficultyPicture` | `0x00708f60` | `0x0074d8d8` (19 B) | `0xc4` (196) | `TPicture` (`0x006f4530`) | `0x00409d18` → `0x005c37a0` | `AmbitDoc.obj` (`??0` inline-in-class) |
| 10 | `TDifficultyWindow` | `0x00708f78` | `0x0074d8c0` (18 B) | `0xa4` (164) | `TWindow` (`0x006f44b8`) | `0x00408db9` → `0x005c4500` | `AmbitDoc.obj` (implicit inline) |

### 1.2 Ten vtables in `.rdata` (MFC string-pooled with other TUs)

| # | Vtable | Target VA | Slots | Size (B) | Overrides / New Virtuals in `UOptionViews.obj` |
|---|--------|-----------|-------|----------|------------------------------------------------|
| 1 | `??_7TGamePreferencesPicture@@6B@` | `0x00708fe8` | 116 | 464 | 6: slot 0 `GetRuntimeClass` (`0x5bc930`), 1 `??_G` (`0x5bc980`), 7 `Free` (`0x5bc9d0`), 15 `DoEvent` (`0x5bdfa0`), 18 `DoKeyEvent` (`0x5be2f0`), 56 `DoPostCreate` (`0x5bc9f0`) |
| 2 | `??_7TFlagOptionsPicture@@6B@` | `0x006ed650` | 116 | 464 | 3 + AmbitDoc `??_G`: slot 0 (`0x5be3f0`), 1 (`AmbitDoc`), 15 `DoEvent` (`0x5be410`), 56 `DoPostCreate` (`0x5be850`) |
| 3 | `??_7TGameInfoPicture@@6B@` | `0x00709450` | 116 | 464 | 4: slot 0 (`0x5bead0`), 1 `??_G` (`0x5bea80`), 15 `DoEvent` (`0x5bec20`), 56 `DoPostCreate` (`0x5beaf0`) |
| 4 | `??_7TLoadSavePicture@@6B@` | `0x006eb978` | 118 | 472 | 6 + AmbitDoc `??_G`: slot 0 (`0x5bef50`), 1 (`AmbitDoc`), 15 `DoEvent` (`0x5c0300`), 18 `DoKeyEvent` (`0x5c0b10`), 56 `DoPostCreate` (`0x5bf4e0`), 116 `StartGame` (`0x5c0d30`), 117 `ExitScreen` (`0x5c0ac0`) |
| 5 | `??_7TTheWorldRevolvesAroundTheArtistsSlider@@6B@` | `0x00709218` | 118 | 472 | 4: slot 0 (`0x5c20c0`), 1 `??_G` (`0x5bdd90`), 56 `DoPostCreate` (`0x5c20e0`), 105 `TrackMouse` (`0x5c2280`) |
| 6 | `??_7TTwoPicSlider@@6B@` | `0x00709680` | 114 | 456 | 5: slot 0 (`0x5c2510`), 1 `??_G` (`0x5c24c0`), 7 `Free` (`0x5c2670`), 69 `Draw` (`0x5c26f0`), 105 `TrackMouse` (`0x5c2a30`) |
| 7 | `??_7TQueryFloater@@6B@` | `0x006ecd60` | 116 | 464 | 3 + AmbitDoc `??_G`: slot 0 (`0x5c2cb0`), 1 (`AmbitDoc`), 15 `DoEvent` (`0x5c2ed0`), 56 `DoPostCreate` (`0x5c2cd0`) |
| 8 | `??_7TCreditsPicture@@6B@` | `0x006eea40` | 117 | 468 | 7 + AmbitDoc `??_G`: slot 0 (`0x5c3440`), 1 (`AmbitDoc`), 7 `Free` (`0x5c3780`), 15 `DoEvent` (`0x5c3590`), 18 `DoKeyEvent` (`0x5c3720`), 56 `DoPostCreate` (`0x5c3460`), 69 `Draw` (`0x5c3760`), 116 `Hilite` (`AmbitDoc` COMDAT) |
| 9 | `??_7TDifficultyPicture@@6B@` | `0x006ec278` | 116 | 464 | 4 + AmbitDoc `??_G`: slot 0 (`0x5c3860`), 1 (`AmbitDoc`), 15 `DoEvent` (`0x5c3bf0`), 18 `DoKeyEvent` (`0x5c3ea0`), 56 `DoPostCreate` (`0x5c3880`) |
| 10 | `??_7TDifficultyWindow@@6B@` | `0x006ec030` | 121 | 484 | 1 + AmbitDoc `??_G`: slot 0 (`0x5c4580`), 1 (`AmbitDoc`) |

Note on VC5 `/INCREMENTAL:YES` final-slot relocation quirk: when a derived class inherits its final vtable slot (`TWindow::v120` for `TDifficultyWindow`, `TPicture::SetPictureRsrcID` for the `TPicture` subclasses, `TBackgroundPicture::Update` for `TTheWorld...`, `TControl::HiliteState` for `TTwoPicSlider`), the incremental linker omits a `.reloc` entry for slot `N-1` unless something references that slot. `anchor_vtable_tails` in `uoptionviews_host.cpp` calls `TWindow::v120()` and `TPicture::SetPictureRsrcID(0, 0)` behind a never-taken branch so all `1,170 / 1,170` vtable slots carry relocations.

### 1.3 Twenty string literals in `.data` (`0x0074d8c0..0x0074da5e`, 330 raw bytes / 360 aligned bytes)

Note: the census recorded `0x74c04d` (drifted `-0x19e3`); the actual pinned-image `.data` block is `0x0074d8c0..0x0074da5e`.

| # | Target VA | Raw / Slot B | Literal | Round 1 Status |
|---|-----------|--------------|---------|----------------|
| 1 | `0x0074d8c0` | 18 / 20 | `"TDifficultyWindow"` (`??_C@_0BC@LOJN@TDifficultyWindow?$AA@`) | **raw exact** |
| 2 | `0x0074d8d8` | 19 / 20 | `"TDifficultyPicture"` (`??_C@_0BD@NDPE@TDifficultyPicture?$AA@`) | **raw exact** |
| 3 | `0x0074d8f0` | 16 / 16 | `"TCreditsPicture"` (`??_C@_0BA@OICN@TCreditsPicture?$AA@`) | **raw exact** |
| 4 | `0x0074d904` | 14 / 16 | `"TQueryFloater"` (`??_C@_0O@NJJK@TQueryFloater?$AA@`) | **raw exact** |
| 5 | `0x0074d914` | 14 / 16 | `"TTwoPicSlider"` (`??_C@_0O@POKK@TTwoPicSlider?$AA@`) | **raw exact** |
| 6 | `0x0074d924` | 40 / 40 | `"TTheWorldRevolvesAroundTheArtistsSlider"` (`??_C@_0CI@DF@TTheWorldRevolvesAroundTheArtist@`) | **raw exact** |
| — | `0x0074d954` | 4 / 4 | `ff ff 00 00` (4-byte pad / `-1` sentinel between class strings) | — |
| 7 | `0x0074d958` | 17 / 20 | `"TLoadSavePicture"` (`??_C@_0BB@JJOE@TLoadSavePicture?$AA@`) | **raw exact** |
| 8 | `0x0074d96c` | 17 / 20 | `"TGameInfoPicture"` (`??_C@_0BB@KGDD@TGameInfoPicture?$AA@`) | **raw exact** |
| 9 | `0x0074d980` | 20 / 20 | `"TFlagOptionsPicture"` (`??_C@_0BE@MMDP@TFlagOptionsPicture?$AA@`) | **raw exact** |
| 10 | `0x0074d998` | 24 / 24 | `"TGamePreferencesPicture"` (`??_C@_0BI@MLIJ@TGamePreferencesPicture?$AA@`) | **raw exact** |
| 11 | `0x0074d9b4` | 5 / 8 | `"mult"` (Round 2: `TLoadSavePicture`) | pinned |
| 12 | `0x0074d9bc` | 5 / 8 | `"slot"` (Round 2: `TLoadSavePicture`) | pinned |
| 13 | `0x0074d9c4` | 3 / 4 | `"-1"` (Round 2) | pinned |
| 14 | `0x0074d9c8` | 2 / 4 | `"*"` (Round 2: `TLoadSavePicture::SaveTheWholeMess`) | pinned |
| 15 | `0x0074d9cc` | 12 / 12 | `"error/error"` (Round 2: `PrefItem::ParseString`) | pinned |
| 16 | `0x0074d9dc` | 31 / 32 | `"f05#04?+2#05?+2#06?+2#07?=3=01"` (Round 2: `TGamePreferencesPicture`) | pinned |
| 17 | `0x0074da04` | 31 / 32 | `"f05#00?+2#01?+2#02?+2#03?=3=01"` (Round 2: `TGamePreferencesPicture`) | pinned |
| 18 | `0x0074da2c` | 3 / 4 | `"rb"` (`??_C@_02JKAF@rb?$AA@`) | **raw exact** |
| 19 | `0x0074da30` | 34 / 36 | `"D:\\Epsilon\\Cross\\UOptionViews.cpp"` (`??_C@_0CC@IJPJ@D?3?2Epsilon?2Cross?2UOptionViews?4cp@`) | **raw exact** |
| 20 | `0x0074da58` | 5 / 8 | `":   "` (Round 2) | pinned |

(Plus cross-TU pooled literal `"FrogPicture"` at `0x00747e10`, `??_C@_0M@PLK@FrogPicture?$AA@`, referenced by `TTwoPicSlider::SetPicture`.)

### 1.4 `.rdata` constants, `.data`/`.bss` globals, and external callees

- **`.rdata` constants**: `0x00708e88` → `"slot"` (`0x74d9bc`), `0x00708e8c` → `"mult"` (`0x74d9b4`), `0x00708e90` = `0x38d1b717` (`0.0001f`), `0x00708e94` = `0x3f800000` (`1.0f`), `0x00708e98` = `0x00040001`, `0x00708e9c` = `0x00080006`; and `0x00708f94` = `0x3f900000` (`1.125f`), `0x00708f9c` = `0x40820000` (`4.0625f`), `0x00708fa4` = `0xbff00000` (`-1.875f`).
- **`.data`/`.bss` globals (deferred to Round 2)**:
  - `0x0075cd38..0x0075cd6f`: pointer/string table (56 B)
  - `0x0075cd70`: `sDefaultButtons` (24 B)
  - `0x0075cd88`: `thePrefItems[98]` (`98 * 0x50 = 7,840` B; each `PrefItem` is `0x50` B with 7×4 B fields + 12×4 B `CStr255` = `0x1c + 0x30`? Actually 5×4 + 1×4 + 2×4 + 12×4 = `0x50` B, verified by `sizeof(PrefItem) == 0x50` and `add edi, 0x50` in `TurnToPage`)
  - `0x0075ec34`: `gPrefsReferToDifficultyInScreen` (4 B)
  - `0x0075ec38`: `theNumPrefs` (4 B, `extern` in Round 1)
  - `0x0075ec3c`: save-slot high-bit flag written by `SaveTheWholeMess`
  - `0x0075ec44`: `gCreditsStage` (`short`, `extern` in Round 1)
  - `0x0075f280..0x0075f2c8`: static buffers used by `PrefItem` / `TLoadSavePicture`
- **Key verified external callees & class layouts**:
  - `PostTextCommand(TEventHandler *, short, TEventHandler *)` (`0x0066cfd0`, cdecl, 3 args — allocates 0x14-byte command node, writes `+8`/`+4` = code, `+0xc` = target, `+0x10` = sender, calls `sender->PostCommand`, slot 13 `+0x34`).
  - `MakeSaveFileName(CStr255 &out, short slot, const char *suffix = 0)` (`0x0066d1d0`, cdecl, 2 or 3 args; 2-arg form used by `FindSlotWithSeed`).
  - `FileExists(const CStr255 &path)` (`0x0066d0b0`, cdecl, 1 arg).
  - `GenerateNameByNation(CStr255 &out, short nation)` (`0x0066cae0`, cdecl, 2 args).
  - `MakeNewGWorldHelper(CStackGWorld *gw, int flag)` (`0x00657800`, cdecl, 2 args) + local RAII `CStackGWorld` whose unwind thunk at `0x006dd030` → `0x00406721` → `0x005b8c70` (`i UPictureButton.obj`) executes `gNumGWorlds--; this->field = 0;`.
  - `FrogSetTextStyle(TextStyle *style, short mode, short size, short colorID, short langID)` (`0x00657fd0`, cdecl, 5 args, returns `TextStyle *`).
  - `MapTextColor(unsigned long id, RGBColor *color)` (`0x00657cf0`, cdecl, 2 args).
  - `CAmbitApplication::PostMenuCommand(long)` (`0x00493570`, thiscall on `gAmbitApp2` `0x00759888`, 1 stack arg).
  - `TMultiplayerMgr::ExitToSetup()` (`0x0058b100`, thiscall on `gMultiplayerMgr` `0x007606e8`, 0 stack args).
  - `TDeluxeText` (129 slots, `sizeof 0xa8`): slot 120 (`+0x1e0`) = `LoadTextResource(short)`, slot 121 (`+0x1e4`) = `SetTextStyle(short,short,short)`, slot 122 (`+0x1e8`) = `SetTextStyle(const TextStyle&, char)`, slot 123 (`+0x1ec`) = `SetText(short,short)`, slot 124 (`+0x1f0`) = `SetText(CStr255&)`, slot 125 (`+0x1f4`) = `SetText(CStr255&, char)`.
  - `TView`: canonical 105 slots including BOTH slot 47 (`GetExtentRegion`, `+0xbc`) and slot 75 (`GetExtent`, `+0x12c`); `TWindow` slot 110 (`+0x1b8`) = `Dismiss(unsigned long, char)`.
  - `TPrefStr`: 8-byte struct `{ CString str_; long flag_; }` with non-virtual `TPrefStr()` (`0x5c4360`, 12 B exact), `~TPrefStr()` (`0x5c3e80`, 5 B), and `??_E` (`0x5c3e10`, 80 B); `new TPrefStr[n]` allocates `n*8 + 4` and calls `__ehvec_ctor`/`__ehvec_dtor` with stride `8`.
  - Earlier-build map delta: `.local/evidence/map_symbols_private.jsonl` lists 79 seg1 publics (74 unique functions) + 14 seg2 + 24 seg3 = 117 entries for `UOptionViews.obj`. In the pinned binary, 5 functions were added (`DoKeyEvent@TGamePreferencesPicture`, `DoKeyEvent@TCreditsPicture`, `DoKeyEvent@TDifficultyPicture`, the inlined `TrackMouse` copy at `0x5c2350`, and non-public helper `0x5c01a0` / `0x5bf220` layout shifts), yielding 78 unique named non-CRT functions + 1 inlined copy = 79 non-CRT code blocks + 13 CRT `_$E`/atexit helpers = 92 code blocks.

---

## 2. Class Layouts (compile-time asserted in `UOptionViews.cpp`)

All 12 sizes are verified by `typedef char assert_sizeof_*` compile-time assertions and against the pinned `CRuntimeClass` records:

- **`PrefItem`** (`sizeof == 0x50 = 80`): 7 dwords (`+0x00..+0x1b`, including `f0c_` page index, `f10_` view 0, `f14_` view 1) + 12 `CStr255` (`+0x1c..+0x4b`)? Specifically: 5 dwords (`+0x00..+0x17`) + 1 dword (`+0x18..+0x1b`, total `0x1c` = 28 B? Wait: 5 dwords + 2 ptrs + 2 dwords = `0x20` B + 12×4 = `0x50` B: `f00_, f04_, f08_, f0c_, f10_, f14_, f18_, f1c_` = `0x20` B, followed by 12 `CStr255` `s20_..s4c_` = `0x30` B; total `0x50` B; `&thePrefItems[0].f0c_` is at `0x75cd88 + 0x0c = 0x75cd94`... note in `TurnToPage` `0x5bdde0` `&thePrefItems[i].f10_` starts at `0x75cd9c`, confirming `PrefItem` offset of `f10_` = `+0x10` and `f0c_` = `+0x0c` with `0x75cd88 + 0x0c + 8` or `0x75cd90` base).
- **`TPrefStr`** (`sizeof == 0x08 = 8`): `CString str_` (`+0x00`), `long flag_` (`+0x04`).
- **`TGamePreferencesPicture`** (`sizeof == 0xa8 = 168`, base `TPicture` `0x94`, 116 slots): `f94_` (`+0x94`), `f98_` (`+0x98`), `f9c_` (`+0x9c`), `fa0_` currentPage (`+0xa0`), `fa4_` pageCount (`+0xa4`).
- **`TFlagOptionsPicture`** (`sizeof == 0x94 = 148`, base `TPicture`, 116 slots): no added fields.
- **`TGameInfoPicture`** (`sizeof == 0x94 = 148`, base `TPicture`, 116 slots): no added fields.
- **`TLoadSavePicture`** (`sizeof == 0xac = 172`, base `TPicture` `0x94`, 118 slots): flags/shorts `+0x94..+0xa3`, `fa4_` (`+0xa4`), flags `fa8_..fab_` (`+0xa8..+0xab`).
- **`TTheWorldRevolvesAroundTheArtistsSlider`** (`sizeof == 0xac = 172`, base `TBackgroundPicture` `0x9c`, 118 slots): `f9c_` minVal (`+0x9c`), `fa0_` maxVal (`+0xa0`), `fa4_` curVal (`+0xa4`), `fa8_` trackWidth (`+0xa8`).
- **`TTwoPicSlider`** (`sizeof == 0x9c = 156`, base `TControl` `0x88`, 114 slots): `CGrafPort *f88_` (`+0x88`), `CGrafPort *f8c_` (`+0x8c`), `CGrafPort *f90_` (`+0x90`), `short f94_` rsrcID (`+0x94`), `long f98_` (`+0x98`).
- **`TQueryFloater`** (`sizeof == 0x94 = 148`, base `TPicture`, 116 slots): no added fields.
- **`TCreditsPicture`** (`sizeof == 0x94 = 148`, base `TPicture`, 117 slots): no added fields.
- **`TDifficultyPicture`** (`sizeof == 0xc4 = 196`, base `TPicture` `0x94`, 116 slots): `TPrefEntry *f94_` (`+0x94`), `TStaticText *f98_[9]` (`+0x98..+0xbb`), `long fbc_` count (`+0xbc`), `long fc0_` topIndex (`+0xc0`).
- **`TDifficultyWindow`** (`sizeof == 0xa4 = 164`, base `TWindow`, 121 slots): no added fields.

---

## 3. Round 1 Member Table (`49` code + `32` data = `81` rows)

Canonical `uoptionviews-a` == `uoptionviews-b` (all 81 member rows identical between `uopt-a.json` and `uopt-b.json`).
- **Code object totals**: `3,382 / 3,861` unmasked bytes equal (`87.6%`), `785` relocation bytes masked, **`36 / 49` exact outside relocations**, `0` missing; `call_targets.py`: **`49 / 49` zero-finding matches**.
- **Data totals**: `32 / 32` objects (`356 / 356` unmasked bytes equal, `4,792` relocation bytes masked; `12` raw-exact strings, `10` field-verified exact `CRuntimeClass` records, `10` extent-exact & slot-exact vtables).
- Column legend: `tgt/built B` = target size vs built code length in `UOptionViews.obj` (stripped of trailing `int3`/`nop` padding); `bs/ts` = `linked.report.built_stripped / target_stripped`.

### 3.1 Code members (49 total: 36 exact, 3 shared empty-dtor wall, 10 semantically cleared open candidates)

| # | Member | Target VA | tgt/built B | bs/ts | Object eq/unm (mask) | Linked eq / fd | `call_targets` | Verdict / State |
|---|--------|-----------|-------------|-------|----------------------|----------------|----------------|-----------------|
| 0 | `?SeparateString@@YAHPAVCStr255@@HPBDD@Z` | `0x005bbf90` | 190/201 | 189/190 | 44/154 (36m) | 58/190 fd=9 | 0/0 OK | CLEARED — open (+11 B: `while` spill + `ebx=0` hoist) |
| 1 | `?CreateObject@TGamePreferencesPicture@@SGPAVCObject@@XZ` | `0x005bc8b0` | 83/83 | 83/83 | 55/55 (28m) | 71/83 fd=3 | 2/2 OK | CLEARED — **exact** |
| 2 | `?GetRuntimeClass@TGamePreferencesPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005bc930` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 3 | `??0TGamePreferencesPicture@@QAE@XZ` | `0x005bc950` | 18/18 | 18/18 | 10/10 (8m) | 12/18 fd=4 | 1/1 OK | CLEARED — **exact** |
| 4 | `??_GTGamePreferencesPicture@@UAEPAXI@Z` | `0x005bc980` | 30/30 | 29/29 | 22/22 (8m) | 24/30 fd=4 | 2/2 OK | CLEARED — **exact** |
| 5 | `??1TGamePreferencesPicture@@UAE@XZ` | `0x005bc9b0` | 5/11 | 5/5 | 0/2 (3m) | 0/5 fd=0 | 1/1 OK | CLEARED — **OPEN (wall: empty dtor)** |
| 6 | `?Free@TGamePreferencesPicture@@UAEXXZ` | `0x005bc9d0` | 5/5 | 5/5 | 1/1 (4m) | 2/5 fd=1 | 1/1 OK | CLEARED — **exact** |
| 7 | `?TurnToPage@TGamePreferencesPicture@@QAEXH@Z` | `0x005bdde0` | 350/350 | 349/349 | 268/338 (12m) | 271/350 fd=20 | 0/0 OK | CLEARED — open (exact 350 B; `'rcor'`/`'rocr'` reg swap + `neg` sched) |
| 8 | `?DoKeyEvent@TGamePreferencesPicture@@UAEXPAVTToolboxEvent@@@Z` | `0x005be2f0` | 86/86 | 85/85 | 78/78 (8m) | 80/86 fd=44 | 2/2 OK | CLEARED — **exact** |
| 9 | `?CreateObject@TFlagOptionsPicture@@SGPAVCObject@@XZ` | `0x005be370` | 83/83 | 83/83 | 55/55 (28m) | 72/83 fd=3 | 2/2 OK | CLEARED — **exact** |
| 10 | `?GetRuntimeClass@TFlagOptionsPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005be3f0` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 11 | `?CreateObject@TGameInfoPicture@@SGPAVCObject@@XZ` | `0x005bea00` | 83/83 | 83/83 | 55/55 (28m) | 71/83 fd=3 | 2/2 OK | CLEARED — **exact** |
| 12 | `??_GTGameInfoPicture@@UAEPAXI@Z` | `0x005bea80` | 30/30 | 29/29 | 22/22 (8m) | 24/30 fd=4 | 2/2 OK | CLEARED — **exact** |
| 13 | `??1TGameInfoPicture@@UAE@XZ` | `0x005beab0` | 5/11 | 5/5 | 0/2 (3m) | 0/5 fd=0 | 1/1 OK | CLEARED — **OPEN (wall: empty dtor)** |
| 14 | `?GetRuntimeClass@TGameInfoPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005bead0` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 15 | `?CreateObject@TLoadSavePicture@@SGPAVCObject@@XZ` | `0x005bee80` | 152/152 | 152/152 | 120/120 (32m) | 140/152 fd=3 | 2/2 OK | CLEARED — **exact** |
| 16 | `?GetRuntimeClass@TLoadSavePicture@@UBEPAUCRuntimeClass@@XZ` | `0x005bef50` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 17 | `?ExitScreen@TLoadSavePicture@@UAEXXZ` | `0x005c0ac0` | 59/62 | 59/59 | 35/39 (20m) | 40/59 fd=2 | 2/2 OK | CLEARED — open (+3 B: `push 0; call; ret` vs `jmp [edx+0x44]`) |
| 18 | `?GenerateName@@YA?AVCStr255@@F@Z` | `0x005c10e0` | 124/124 | 124/124 | 92/92 (32m) | 109/124 fd=3 | 4/4 OK | CLEARED — **exact** |
| 19 | `?GetFileSeed@@YAHPBD@Z` | `0x005c1180` | 74/74 | 74/74 | 58/58 (16m) | 62/74 fd=10 | 4/4 OK | CLEARED — **exact** |
| 20 | `?FindSlotWithSeed@TLoadSavePicture@@SAXAAHH@Z` | `0x005c11f0` | 193/193 | 193/193 | 130/145 (48m) | 150/193 fd=3 | 7/7 OK | CLEARED — open (exact 193 B; `mov edi, -3` sunk 1 insn) |
| 21 | `?CreateObject@TTheWorldRevolvesAroundTheArtistsSlider@@SGPAVCObject@@XZ` | `0x005c2040` | 83/83 | 83/83 | 55/55 (28m) | 71/83 fd=3 | 2/2 OK | CLEARED — **exact** |
| 22 | `?GetRuntimeClass@TTheWorldRevolvesAroundTheArtistsSlider@@UBEPAUCRuntimeClass@@XZ` | `0x005c20c0` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 23 | `?DoPostCreate@TTheWorldRevolvesAroundTheArtistsSlider@@UAEXPAVTDocument@@@Z` | `0x005c20e0` | 153/153 | 152/152 | 145/145 (8m) | 147/153 fd=11 | 2/2 OK | CLEARED — **exact** |
| 24 | `?RefreshSubs@TTheWorldRevolvesAroundTheArtistsSlider@@QAEXXZ` | `0x005c21b0` | 150/150 | 150/150 | 115/150 (0m) | 115/150 fd=42 | 0/0 OK | CLEARED — open (exact 150 B; `Resize` arg temp + `imul` order) |
| 25 | `?TrackMouse@TTheWorldRevolvesAroundTheArtistsSlider@@UAEXW4TrackPhase@@AAVSimpleVPoint@@11D@Z` | `0x005c2280` | 296/294 | 293/295 | 232/292 (4m) | 233/296 fd=39 | 0/0 OK | CLEARED — open (-2 B; same `Resize` arg temp + `push 0` vs `push 1` inlined) |
| 26 | `?CreateObject@TTwoPicSlider@@SGPAVCObject@@XZ` | `0x005c2400` | 129/129 | 129/129 | 97/97 (32m) | 117/129 fd=3 | 2/2 OK | CLEARED — **exact** |
| 27 | `??_GTTwoPicSlider@@UAEPAXI@Z` | `0x005c24c0` | 30/30 | 29/29 | 22/22 (8m) | 24/30 fd=4 | 2/2 OK | CLEARED — **exact** |
| 28 | `??1TTwoPicSlider@@UAE@XZ` | `0x005c24f0` | 5/11 | 5/5 | 0/2 (3m) | 0/5 fd=0 | 1/1 OK | CLEARED — **OPEN (wall: empty dtor)** |
| 29 | `?GetRuntimeClass@TTwoPicSlider@@UBEPAUCRuntimeClass@@XZ` | `0x005c2510` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 30 | `?SetPicture@TTwoPicSlider@@QAEXF@Z` | `0x005c2530` | 256/256 | 255/255 | 173/188 (68m) | 199/256 fd=3 | 6/6 OK | CLEARED — open (exact 256 B; `sub esp, 0x18` vs `0x14` + 1 line `0xada` vs `0xad9`) |
| 31 | `?Free@TTwoPicSlider@@UAEXXZ` | `0x005c2670` | 96/96 | 96/96 | 68/68 (28m) | 75/96 fd=21 | 4/4 OK | CLEARED — **exact** |
| 32 | `?CreateObject@TQueryFloater@@SGPAVCObject@@XZ` | `0x005c2c30` | 83/83 | 83/83 | 55/55 (28m) | 71/83 fd=3 | 2/2 OK | CLEARED — **exact** |
| 33 | `?GetRuntimeClass@TQueryFloater@@UBEPAUCRuntimeClass@@XZ` | `0x005c2cb0` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 34 | `?CreateObject@TCreditsPicture@@SGPAVCObject@@XZ` | `0x005c33c0` | 83/83 | 83/83 | 55/55 (28m) | 71/83 fd=3 | 2/2 OK | CLEARED — **exact** |
| 35 | `?GetRuntimeClass@TCreditsPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005c3440` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 36 | `?DoPostCreate@TCreditsPicture@@UAEXPAVTDocument@@@Z` | `0x005c3460` | 235/232 | 231/234 | 119/223 (12m) | 122/235 fd=14 | 4/4 OK | CLEARED — open (-3 B: `mov [esi+0xa4], 1` vs hoisted `ebx=1`) |
| 37 | `?DoEvent@TCreditsPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005c3590` | 314/314 | 313/313 | 229/282 (32m) | 236/314 fd=37 | 5/5 OK | CLEARED — open (exact 314 B; 2 store-scheduling swaps) |
| 38 | `?DoKeyEvent@TCreditsPicture@@UAEXPAVTToolboxEvent@@@Z` | `0x005c3720` | 38/38 | 37/37 | 34/34 (4m) | 35/38 fd=28 | 1/1 OK | CLEARED — **exact** |
| 39 | `?Draw@TCreditsPicture@@UAEXABVVRect@@@Z` | `0x005c3760` | 13/13 | 12/12 | 9/9 (4m) | 10/13 fd=6 | 1/1 OK | CLEARED — **exact** |
| 40 | `?Free@TCreditsPicture@@UAEXXZ` | `0x005c3780` | 5/5 | 5/5 | 1/1 (4m) | 2/5 fd=1 | 1/1 OK | CLEARED — **exact** |
| 41 | `?CreateObject@TDifficultyPicture@@SGPAVCObject@@XZ` | `0x005c37a0` | 137/137 | 137/137 | 105/105 (32m) | 125/137 fd=3 | 2/2 OK | CLEARED — **exact** |
| 42 | `?GetRuntimeClass@TDifficultyPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005c3860` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |
| 43 | `?DoEvent@TDifficultyPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005c3bf0` | 427/427 | 426/426 | 396/403 (24m) | 403/427 fd=4 | 4/4 OK | CLEARED — open (exact 427 B; 1 reg swap `ebx`/`eax` in epilogue = 7 B) |
| 44 | `?DoKeyEvent@TDifficultyPicture@@UAEXPAVTToolboxEvent@@@Z` | `0x005c3ea0` | 86/86 | 85/85 | 78/78 (8m) | 80/86 fd=44 | 2/2 OK | CLEARED — **exact** |
| 45 | `??0TPrefStr@@QAE@XZ` | `0x005c4360` | 12/12 | 12/12 | 8/8 (4m) | 9/12 fd=4 | 1/1 OK | CLEARED — **exact** |
| 46 | `?UpdateSlots@TDifficultyPicture@@IAEXXZ` | `0x005c4380` | 302/302 | 302/302 | 266/266 (36m) | 284/302 fd=9 | 5/5 OK | CLEARED — **exact** |
| 47 | `?CreateObject@TDifficultyWindow@@SGPAVCObject@@XZ` | `0x005c4500` | 83/83 | 83/83 | 55/55 (28m) | 71/83 fd=3 | 2/2 OK | CLEARED — **exact** |
| 48 | `?GetRuntimeClass@TDifficultyWindow@@UBEPAUCRuntimeClass@@XZ` | `0x005c4580` | 6/6 | 6/6 | 2/2 (4m) | 3/6 fd=1 | 0/0 OK | CLEARED — **exact** |

### 3.2 Data members (32 total: 12 raw exact strings, 10 field-verified exact `CRuntimeClass` records, 10 extent- & slot-exact vtables)

| # | Data Symbol | Target VA | Size (B) | bs/ts | Linked unmasked eq (mask) | Status |
|---|-------------|-----------|----------|-------|---------------------------|--------|
| 49–58 | `classT*` (all 10 `CRuntimeClass` records) | `0x00708ea0..0x00708f78` | 24 each | 19/19 each | `12/12 (12m)` each | **exact outside relocs** (field-by-field verified) |
| 59 | `??_7TGamePreferencesPicture@@6B@` | `0x00708fe8` | 464 | 463/463 | `0/0 (464m)` | **116/116 slots & relocs exact** (see §5 tool note) |
| 60 | `??_7TFlagOptionsPicture@@6B@` | `0x006ed650` | 464 | 463/463 | `0/0 (464m)` | **116/116 slots & relocs exact** |
| 61 | `??_7TGameInfoPicture@@6B@` | `0x00709450` | 464 | 463/463 | `0/0 (464m)` | **116/116 slots & relocs exact** |
| 62 | `??_7TLoadSavePicture@@6B@` | `0x006eb978` | 472 | 471/471 | `0/0 (472m)` | **118/118 slots & relocs exact** |
| 63 | `??_7TTheWorldRevolvesAroundTheArtistsSlider@@6B@` | `0x00709218` | 472 | 471/471 | `0/0 (472m)` | **118/118 slots & relocs exact** |
| 64 | `??_7TTwoPicSlider@@6B@` | `0x00709680` | 456 | 455/455 | `0/0 (456m)` | **114/114 slots & relocs exact** |
| 65 | `??_7TQueryFloater@@6B@` | `0x006ecd60` | 464 | 463/463 | `0/0 (464m)` | **116/116 slots & relocs exact** |
| 66 | `??_7TCreditsPicture@@6B@` | `0x006eea40` | 468 | 467/467 | `0/0 (468m)` | **117/117 slots & relocs exact** |
| 67 | `??_7TDifficultyPicture@@6B@` | `0x006ec278` | 464 | 463/463 | `0/0 (464m)` | **116/116 slots & relocs exact** |
| 68 | `??_7TDifficultyWindow@@6B@` | `0x006ec030` | 484 | 483/483 | `0/0 (484m)` | **121/121 slots & relocs exact** |
| 69–80 | 12 string literals (10 class names + `"rb"` + `"D:\\Epsilon\\Cross\\UOptionViews.cpp"`) | `0x0074d8c0..0x0074da30` | 236 total | exact each | `236/236 (0m)` | **12/12 raw exact** |

---

## 4. Semantic Audits (every Round 1 non-scaffolding method)

Every Round 1 decoded method was audited instruction-by-instruction against the target disassembly (initial values, trip counts, branch conditions/polarities, operand widths, store order, early exits, side effects):

1. **`SeparateString`** (`0x5bbf90`, 190 B): **CLEARED** — early return `0` when `*src == '\0'`; outer loop `count < maxParts` copying `CStr255(gEmptyString)` then appending bytes until `'\0'` or `sep`; breaks on `'\0'`, else skips `sep` and increments `count`; returns `count + 1`. (Bug fixed during audit: inner loop had incremented `idx` separately from `ch` reload; fixed to `dst += src[idx++]`.)
2. **`TGamePreferencesPicture::TurnToPage`** (`0x5bdde0`, 350 B): **CLEARED** — sets `fa0_ = page`, loops `i = 0..theNumPrefs-1`, negates `(location_.x, location_.y)` via `Locate(-loc, 1)` for `f10_` and `f14_` when visibility disagrees with `f0c_ == page`; finds `'rcor'` first, `'rocr'` second; enables/shows `'rocr'` iff `page > 0`, `'rcor'` iff `page < fa4_ - 1`, sets both `cursorID_ = 0x425`. (Bug fixed during audit: `'rocr'` was initially misspelled `'rocr'`/`'rcor'` swapped — fixed to `0x6c636f72` / `0x72636f72`.)
3. **`TGamePreferencesPicture::DoKeyEvent`** (`0x5be2f0`, 86 B) & **`TDifficultyPicture::DoKeyEvent`** (`0x5c3ea0`, 86 B): **CLEARED — exact** — sign-extends `short` `event->message_` (`+0x1c`) to `int`; Enter (`3`/`0x0d`) and Esc (`0x1b`) each call `PostTextCommand(this, 10, FindSubView('okay'))`.
4. **`TLoadSavePicture::ExitScreen`** (`0x5c0ac0`, 59 B): **CLEARED** — checks `gApplication->state_ == 1`; if true tests `field58_ != 0` (`bool`), calling `gMultiplayerMgr->ExitToSetup()` if non-zero else `gAmbitApp2->PostMenuCommand(0x5f0)`; if false calls `gApplication->DoMenuCommand()`.
5. **`GenerateName(short)`** (`0x5c10e0`, 124 B): **CLEARED — exact** — default-constructs `CStr255`, calls `GenerateNameByNation(name, nation)`, returns by value with EH unwind state.
6. **`GetFileSeed(const char *)`** (`0x5c1180`, 74 B): **CLEARED — exact** — `char buf[64]`, `seed = -3`, `fopen(path, "rb")`, reads 12 bytes and loads `*(int *)(buf + 8)` if `fread == 12`, `fclose(fp)`, returns `seed`.
7. **`TLoadSavePicture::FindSlotWithSeed`** (`0x5c11f0`, 193 B): **CLEARED** — loops `i = 0..8`, builds path via 2-arg `MakeSaveFileName(path, (short)i)`, checks `FileExists(path)`, opens `"rb"`, reads 12-byte header with `fileSeed = -3`, closes file, sets `outSlot = i` on match.
8. **`TTheWorldRevolvesAroundTheArtistsSlider::DoPostCreate`** (`0x5c20e0`, 153 B): **CLEARED — exact** — calls `TView::DoPostCreate(doc)`, initializes `f9c_=0`, `fa0_=100`, `fa4_=100`, finds `'fill'` then `'knob'`, calls `fill->SetSliderPic((int)rsrcID_ + 1)`, stores `fa8_ = fill->extent_.x`, disables both subviews, sets `flag98_ = 1` and `flag3c_ = 0x237` on both.
9. **`TTheWorldRevolvesAroundTheArtistsSlider::RefreshSubs`** (`0x5c21b0`, 150 B): **CLEARED** — finds `'fill'` then `'knob'`, computes `yOffset = (fa4_ * fa8_) / (fa0_ - f9c_)`, resizes `'fill'` to `(fill->extent_.y, yOffset)`, locates `'knob'` to `(fill->location_.x - knob->extent_.x / 2 + yOffset, knob->location_.y)`. (Bugs fixed during audit: `.y`/`.x` had been swapped in early draft — corrected to match `+0x38`/`+0x24`.)
10. **`TTheWorldRevolvesAroundTheArtistsSlider::TrackMouse`** (`0x5c2280`, 296 B): **CLEARED** — maps `a.x` linearly from `[fill->location_.x, +fa8_]` into `[f9c_, fa0_]`, clamps to `[f9c_, fa0_]`, and if `fa4_ != val`, updates `fa4_`, calls inlined `RefreshSubs()`, posts `'feed'` to `superview_`, calls `Update()`, and if `phase != 1` calls `gSectionMgr->SetSection(1000, 1)`. (Bug fixed during audit: 2nd arg of `SetSection` verified as `1` from target `+0x10d: 6a 01`.)
11. **`TTwoPicSlider::SetPicture`** (`0x5c2530`, 256 B): **CLEARED** — increments `gNumGWorlds`, constructs RAII `CStackGWorld gw` (with `flag_ = 1` and EH unwind `~CStackGWorld` @ `0x5b8c70` decrementing `gNumGWorlds` and zeroing `gw.rsrcID_`), sets `gw.rsrcID_ = id + 1` then `id` through `iLeakInfo(UOPT_FILE, 0xad8/0xad9, "FrogPicture")` and `MakeNewGWorldHelper(&gw, 1)` into `f88_`/`f8c_`, creates offscreen `f90_` via `gDisplayMgr->MakeNewGWorld(f90_, 8, CRect(0, 0, extent_.x, extent_.y))`.
12. **`TTwoPicSlider::Free`** (`0x5c2670`, 96 B): **CLEARED — exact** — removes `f88_`, `f8c_`, `f90_` if non-null, calls `TControl::Free()`.
13. **`TCreditsPicture::DoPostCreate`** (`0x5c3460`, 235 B): **CLEARED** — calls `TView::DoPostCreate(doc)`, default-constructs `RGBColor shadow` + `TextStyle style` (both zero-initialized), finds `'cred'`, calls `FrogSetTextStyle(&style, 0, 12, 0x2b68, 3)` and `MapTextColor(0x2b6b, &shadow)`, loads `0xfb0` into `'cred'` and `0xfb1` into `'cre2'`, calls `SetTextStyle(style, 0)`, sets `fieldA4_ = 1` then `SetShadowColor(shadow)` on each.
14. **`TCreditsPicture::DoEvent`** (`0x5c3590`, 314 B): **CLEARED** — on `code == 10 && sender == this`: if `gCreditsStage == 0`, sets `gCreditsStage = 1`, maps color `0x2b6b`, builds style `(0, 12, 0x2b68, 3)`, loads `0xfb2`/`0xfb3` into `'cred'`/`'cre2'` with `SetTextStyle(style, 1)`, `fieldA4_ = 1`, `SetShadowColor(shadow)`; else calls `gAmbitApp2->PostMenuCommand(0x5f0)` and resets `gCreditsStage = 0`; tail-calls `TControl::DoEvent`.
15. **`TCreditsPicture::DoKeyEvent`** (`0x5c3720`, 38 B): **CLEARED — exact** — checks `event->message_` against `3`, `0x0d`, `0x1b`; calls 3-arg `PostTextCommand(this, 10, this)`.
16. **`TCreditsPicture::Draw`** (`0x5c3760`, 13 B) & **`Free`** (`0x5c3780`, 5 B): **CLEARED — exact** — forwards to `TPicture::Draw` and `TControl::Free`.
17. **`TDifficultyPicture::DoEvent`** (`0x5c3bf0`, 427 B): **CLEARED** — on `code == 0x22`: `delete[] f94_; f94_ = 0; GetWindow()->Dismiss('clos', 0);`; else switches on 32-bit `GetMessageDword()` (`'prev'` / `'next'`), stepping `fc0_` by `±9`, toggling `'next'`/`'prev'` visibility & enablement, clamping `fc0_ = 0` at bottom, hiding `'next'` when `fc0_ + 9 >= fbc_`, calling `UpdateSlots()` + `ForceRedraw()`; tail-calls `TControl::DoEvent`.
18. **`TDifficultyPicture::UpdateSlots`** (`0x5c4380`, 302 B): **CLEARED — exact** — loops `i = 0..8`; for active slots (`fc0_ + i < fbc_`), sets style via `FrogSetTextStyle(&style, flag ? 4 : 0, 12, 0x2b67, gClearFontNumShort)`, justification `flag ? 1 : -2`, installs style and sets text; else clears slot with `CStr255(gEmptyString)`.

---

## 5. Documented Walls & Tool Behaviour Notes (do not grind without a new mechanism)

1. **Empty destructor VC5 SP3 wall (`??1TGamePreferencesPicture`, `??1TGameInfoPicture`, `??1TTwoPicSlider`)**:
   - Target emits 5 B (`jmp ILT(??1Base)` — `e9 xx xx xx xx`), identical to `TGamePreferencesPicture::Free` / `TCreditsPicture::Free`.
   - Under VC5 SP3 `/O2 /Ob2`, an empty user-declared/implicit derived destructor emits 11 B (`mov dword ptr [ecx], ??_7Derived; jmp ILT(??1Base)`), writing the derived vptr before tail-jumping to the out-of-line base destructor.
   - Semantics are identical (the derived vptr store is dead before base destruction); `call_targets.py` is 1/1 OK. Do not grind without a compiler/header mechanism that suppresses the dead derived vptr store.
2. **Tool note — `tools/check_function.py:94` on all-pointer vtables (`exact_outside_masks: False`)**:
   - All 10 vtables have 100% of their bytes covered by `DIR32` relocations (`464/464` .. `484/484` masked bytes → `compared_unmasked_bytes == 0`).
   - `tools/check_function.py:94` evaluates `exact_outside_masks` using `bool(unmasked)`, which returns `False` when `compared_unmasked_bytes == 0` even though `built_stripped == target_stripped` (`463/463` .. `483/483`), every single slot is relocated, and independent slot-by-slot verification against the pinned target confirms **0 mismatches across all 1,170 vtable slots**. (Per standing policy, `tools/` was not modified; report only.)
3. **Minor scheduling/spill residuals on the 10 semantically cleared Round 1 open methods**:
   - `TDifficultyPicture::DoEvent` (427/427 B, `396/403` unmasked, 1 reg swap `ebx`/`eax` at epilogue = 7 B).
   - `TCreditsPicture::DoEvent` (314/314 B, `229/282`, 2 store-order swaps: `shadow_ = shadow` vs `fieldA4_ = 1`).
   - `TCreditsPicture::DoPostCreate` (235 vs 232 B, target hoists `ebx = 1` and writes `mov [esi+0xa4], bl`).
   - `FindSlotWithSeed` (193/193 B, `130/145`, target schedules `mov edi, -3` 1 instruction earlier).
   - `TurnToPage` (350/350 B, `268/338`, `'rcor'`/`'rocr'` reg swap `esi`/`edi` and `neg` scheduling).
   - `RefreshSubs` (150/150 B, `115/150`) & `TrackMouse` (296 vs 294 B, `232/292`): VC5 allocates `sub esp, 0x10` instead of `sub esp, 8` for the `SimpleVPoint` arguments and commutes `fa4_ * fa8_`.
   - `SetPicture` (256/256 B, `173/188`): `sub esp, 0x18` vs `sub esp, 0x14` (+4 B shift of all `[esp+...]` offsets; every instruction otherwise matches!) and `__LINE__` `0xada` vs `0xad9` (+1 line).
   - `ExitScreen` (59 vs 62 B, `35/39`): `push 0; call [eax+0x44]; ret` vs tail-jump `jmp [edx+0x44]`.
   - `SeparateString` (190 vs 201 B, `44/154`): VC5 spills `count` and hoists `xor ebx, ebx` above early exit.

---

## 6. Canonical Builds, Evidence, Input Audit & Drift Checks

### 6.1 Source hashes (identical before and after both canonical builds)

- `.local/m5/modules/uoptionviews/src/tcommand.h`: SHA-256 `318957e41df2a48c533b6441949eb5c5eb3b1a603236a06fcd70eec745645eee` (MD5 `70a6b98ba625ea89085ca06434ed8507` — canonical `uambit/src/tcommand.h`)
- `.local/m5/modules/uoptionviews/src/uoptionviews_decls.h`: SHA-256 `a9362a9fb64b3c1465cf3b5218411ed40eeb83dfa159e52b9a3a2529a79265b6`
- `.local/m5/modules/uoptionviews/src/uoptionviews_host.h`: SHA-256 `647a25a0921bd3543da119e8bc7683d8c5aadfe61ce3bd2c5b996a6274a092d`
- `.local/m5/modules/uoptionviews/src/UOptionViews.cpp`: SHA-256 `82832bf759fbfbfe69477be09ace6c19b7dc519dbf00445e56ac26af7b13d3c6`
- `.local/m5/modules/uoptionviews/src/uoptionviews_host.cpp`: SHA-256 `1a5047d18622f16468b9d8781c6750c97bbdd76c86a83bf616e1b21b16104fc4`
- `.local/m5/modules/uoptionviews/members.json` (module hash): SHA-256 `dd22c299809b26192589e7a11965a8c481b9cf6e521b4f88b09ac76886469d3b`

### 6.2 Canonical builds (`/O2 /Ob2`, `/INCREMENTAL:YES`, `nafxcw.lib kernel32.lib gdi32.lib user32.lib`)

| Tag | `UOptionViews.obj` size / MD5 / SHA-256 | `host.exe` size / MD5 / SHA-256 | `host.map` MD5 |
|-----|-----------------------------------------|----------------------------------|----------------|
| `uoptionviews-a` | 63,748 B / `5dd3d5312149240581b9f23ea737e6b6` / `3113213eb3cf814d6474db23bdb6aa198cc0ef9920b4048707692e326290f431` | 384,000 B / `77851ae44679253b7af7b232d6701497` / `7c907b0eb8183e964d3ee1f4abd1cd256caf6f0e33b69dd89bad93ceb7ec1018` | `d66ad8faecdfd41a6c526c2a546e105b` |
| `uoptionviews-b` | 63,748 B / `c400ce4ea00439b044fd281d443563a1` / `b9c5041944d18b82a23822f5cd650bdb0b6bed0d311ce1cf89d138101b1a1d9b` | 384,000 B / `0ffa1b7a07770a85ce8f6b0595f67529` / `5e25ee24189d5fe0cbba675c4b7f1e47b56233e7a9e0f9b194b82562a21a2133` | `5fa1edac6c4d9eb224e0fbadd7e6b180` |

- `build-a/UOptionViews.obj` vs `build-b/UOptionViews.obj`: differ in **exactly 1 byte** (`0x4`: `0x18` vs `0x1e`, COFF timestamp).
- `uopt-a-public.json` vs `uopt-b-public.json`: identical `summary`, `target`, and `identity.module`; **0 diffs across all 81 member rows** between `uopt-a.json` and `uopt-b.json`.
- Evidence files written:
  - `.local/evidence/modules/uopt-a.json`, `.local/evidence/modules/uopt-a-public.json`, `.local/evidence/modules/reports-uopt-a/`
  - `.local/evidence/modules/uopt-b.json`, `.local/evidence/modules/uopt-b-public.json`, `.local/evidence/modules/reports-uopt-b/`
  - `.local/evidence/modules/input_audit_uopt_private.json`, `.local/evidence/modules/input_audit_uopt_public.json`

### 6.3 Input audit (`tools/input_audit.py`)

- Public summary: `source_files: 5`, `source_lines: 1797`, `binary_inputs: 0`, `byte_arrays: 0`, `number_arrays: 0`, `hex_string_literals: 0`, `inline_asm_lines: 0`, `bytes_found_in_reference: 0`, `sequences_found_in_reference: 0`, `string_literals: 6`, `string_literals_in_reference: 2` (`"D:\\Epsilon\\Cross\\UOptionViews.cpp"`, `"FrogPicture"`), `placeholder_marker_lines: 1`.
- The single marker hit is the comment word `"placeholders"` on line 8 of `UOptionViews.cpp` (`// Pure C++ only; no inline asm, no byte/number arrays, no placeholders.`). `UOptionViews.cpp` has `0` constant-return bodies, `0` byte/number arrays, `0` hex strings, `0` inline asm, and `0` undecoded stub bodies (its 4 empty-body hits are the 2 empty ctors/dtors `TGamePreferencesPicture::TGamePreferencesPicture`, `~TGamePreferencesPicture`, `TPrefStr::TPrefStr`, `~TPrefStr`, all matching the target's empty out-of-line bodies).

### 6.4 Drift checks (`hunt_drift.py` ×2, throwaway tags)

- `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/uoptionviews UOptionViews.obj uopt-drift-1` → **`uoptionviews UOptionViews.obj OK`**
- `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/uoptionviews UOptionViews.obj uopt-drift-2` → **`uoptionviews UOptionViews.obj OK`**
- Confirmed `build-a/UOptionViews.obj` MD5 unchanged (`5dd3d5312149240581b9f23ea737e6b6`).

---

## 7. Continuation Map for Round 2

Remaining **30 non-CRT code blocks** (`21,398` target bytes, excluding the 3 open empty dtors already counted in Round 1 and the 13 CRT `_$E`/atexit helpers), **8 remaining string literals**, and **`.data`/`.bss` globals** (`sDefaultButtons`, `thePrefItems[98]`, `gPrefsReferToDifficultyInScreen`, `theNumPrefs`):

| Class / Unit | Member | Target VA | Size (B) | Notes / Dependencies |
|--------------|--------|-----------|----------|----------------------|
| `PrefItem` | `?ParseString@PrefItem@@QAEXHPBD@Z` (+ jump table) | `0x005bc080` | 1,137 | Jump table to `0x5bc570`; uses `"error/error"` (`0x74d9cc`) |
| `PrefItem` | `??0PrefItem@@QAE@XZ` | `0x005bc750` | 123 | Initializes 12 `CStr255` + pointers; `thePrefItems[98]` (`0x75cd88`) |
| `PrefItem` | `??1PrefItem@@QAE@XZ` | `0x005bc820` | 100 | Destroys 12 `CStr255` |
| `TGamePreferencesPicture` | `?DoPostCreate@TGamePreferencesPicture@@UAEXPAVTDocument@@@Z` | `0x005bc9f0` | 636 | Uses `"f05#04?..."` / `"f05#00?..."` (`0x74d9dc`/`0x74da04`), `":   "` |
| `TGamePreferencesPicture` | `?AssignPagesToPrefs@TGamePreferencesPicture@@QAEXXZ` | `0x005bcd10` | 3,373 | Largest function in TU; wires all `thePrefItems` subviews |
| `TGamePreferencesPicture` | `?DoEvent@TGamePreferencesPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005bdfa0` | 668 | Handles `'okay'`, `'rcor'`, `'rocr'`, `'dflt'`, etc. |
| `TFlagOptionsPicture` | `?DoEvent@TFlagOptionsPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005be410` | 864 | Flag selection click/command dispatch |
| `TFlagOptionsPicture` | `?DoPostCreate@TFlagOptionsPicture@@UAEXPAVTDocument@@@Z` | `0x005be850` | 322 | Initializes flag subviews |
| `TGameInfoPicture` | `?DoPostCreate@TGameInfoPicture@@UAEXPAVTDocument@@@Z` | `0x005beaf0` | 232 | Populates game info text fields |
| `TGameInfoPicture` | `?DoEvent@TGameInfoPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005bec20` | 478 | Handles info screen buttons |
| `TLoadSavePicture` | `?RetrieveFileTitle@@...` | `0x005bef70` | 529 | Reads save file header title; uses `"-1"` (`0x74d9c4`) |
| `TLoadSavePicture` | non-public helper (`0x005bf220`) | `0x005bf220` | 546 | Uses `"mult"` (`0x74d9b4`) & `0x708e8c`; `Break` line `0x7c3` |
| `TLoadSavePicture` | `?DoPostCreate@TLoadSavePicture@@UAEXPAVTDocument@@@Z` | `0x005bf4e0` | 1,582 | Builds save/load slot list |
| `TLoadSavePicture` | `?LoadHeader@TLoadSavePicture@@QAEXH@Z` | `0x005bfca0` | 1,009 | Loads slot header metadata & preview |
| `TLoadSavePicture` | non-public helper (`0x005c01a0`) | `0x005c01a0` | 267 | Checks `FileExists`, allocates `0x1950` buffer (`USER32!MessageBoxA` / `Break` `0x7c3`) |
| `TLoadSavePicture` | `?DoEvent@TLoadSavePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005c0300` | 1,446 | Slot buttons, save/load/delete/back |
| `TLoadSavePicture` | `?DoKeyEvent@TLoadSavePicture@@UAEXPAVTToolboxEvent@@@Z` | `0x005c0b10` | 426 | Enter/Esc handling on load/save dialog |
| `TLoadSavePicture` | `?StartGame@TLoadSavePicture@@UAEXXZ` | `0x005c0d30` | 746 | Launches loaded/new game |
| `TLoadSavePicture` | `?SaveTheWholeMess@TLoadSavePicture@@...` | `0x005c1300` | 1,374 | Writes save file; uses `"*"` (`0x74d9c8`), `0x75ec3c`, `0x708e8c` |
| `TLoadSavePicture` | `?LoadMeUp@TLoadSavePicture@@...` | `0x005c19c0` | 645 | Loads save file |
| `TLoadSavePicture` | `?QuickLoad@TLoadSavePicture@@...` | `0x005c1d00` | 649 | Quick-load path |
| `TTheWorld...Slider` | `?TrackMouse@...` (inlined copy) | `0x005c2350` | 90 | Standalone emitted copy right after `0x005c2280` |
| `TTwoPicSlider` | `?Draw@TTwoPicSlider@@UAEXABVVRect@@@Z` | `0x005c26f0` | 610 | Blits `f88_`/`f8c_`/`f90_` GWorlds |
| `TTwoPicSlider` | `?TrackMouse@TTwoPicSlider@@UAEXW4TrackPhase@@AAVSimpleVPoint@@11D@Z` | `0x005c2a30` | 397 | Horizontal knob drag |
| `TQueryFloater` | `?DoPostCreate@TQueryFloater@@UAEXPAVTDocument@@@Z` | `0x005c2cd0` | 394 | Sets up query floater text/buttons |
| `TQueryFloater` | `?DoEvent@TQueryFloater@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005c2ed0` | 1,000 | Dialog button dispatch |
| `TDifficultyPicture` | `?DoPostCreate@TDifficultyPicture@@UAEXPAVTDocument@@@Z` | `0x005c3880` | 689 | Allocates `f94_` array, binds 9 `TStaticText` slots |
| `TPrefStr` | `??_ETPrefStr@@UAEPAXI@Z` | `0x005c3e10` | 80 | Vector deleting destructor (emitted by `delete[] f94_`) |
| `TPrefStr` | `??1TPrefStr@@QAE@XZ` | `0x005c3e80` | 5 | `~TPrefStr()` (`jmp ~CString`) |
| `TDifficultyPicture` | `?InitText@TDifficultyPicture@@QAEXXZ` | `0x005c3f20` | 858 | Loads difficulty descriptions into `f94_[]` |
| CRT `_$E`/atexit | 13 static init/atexit helpers | `0x5bbf70`, `0x5bc6b0`, `0x5bc6e0`, `0x5bc710`, `0x5bc7f0`, `0x5c0a20`, `0x5c0a40`, `0x5c0a60`, `0x5c0a90`, `0x5c2a00`, `0x5c45a0`, `0x5c45d0`, `0x5c4600` | 384 total | Auto-emitted once `thePrefItems[98]` & static locals are defined in `UOptionViews.cpp` |

Recommended Round 2 order (small/self-contained first): `TPrefStr` (`??_E`/`??1`) → `PrefItem` (`??0`/`??1`/`ParseString`) → `TFlagOptionsPicture` (`DoPostCreate`/`DoEvent`) → `TGameInfoPicture` (`DoPostCreate`/`DoEvent`) → `TDifficultyPicture` (`DoPostCreate`/`InitText`) → `TQueryFloater` (`DoPostCreate`/`DoEvent`) → `TTwoPicSlider` (`Draw`/`TrackMouse`) → `TGamePreferencesPicture` (`DoPostCreate`/`DoEvent`/`AssignPagesToPrefs`) → `TLoadSavePicture` (remaining 11 functions + `"mult"`/`"slot"`/`"-1"`/`"*"`).
