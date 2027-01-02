# Co-link Experiment 6A: 16-TU Zero-Edit Canonical Link & Wine Execution (2027-01-02)

**Goal:** Link **16 unmodified canonical `build-a/*.obj` reconstructed modules** from Stage 6A (`memfile`, `mcresfile`, `wblitmask`, `wave`, `wincd`, `cdplayer`, `soundplayer`, `wsoundplayer`, `dibpalette`, `cdib`, `resourcemgr`, `splash`, `splitdialog`, `disclaimer`, `sioux`, `siouxdialog`) with ONE shared joint host (`joint_host.cpp`) + extended G-value headers (`gvalue_types_ext.h`, `gvalue_globals.h`) into a single runnable Win32 `.exe` under Wine, exercising live cross-TU call chains across all four subsystems — with **zero edits** to any canonical module `src/`, `build-a/`, `build-b/`, `RESULT.md`, or canonical evidence.

**Verdict:** **PASS.** All 16 unmodified canonical `.obj` files (**257/277** exact code members, **22,440/27,098** unmasked bytes; **15/16** modules 100% object-exact) linked cleanly (`LINK.EXE` exit `0` with `/FORCE:MULTIPLE`) into **`colink6a.exe` (`166,400 B`, md5 `398ba3f68ba76d6390e0bea57c3dd1cf`)** and executed under headless Wine, passing **42/42** runtime assertions across all 4 subsystems and exiting cleanly with **exit code `0`** (`failures=0`). Along the way, the run also uncovered a **new runtime C3 `.bss`/dtor bug** in canonical `sioux/src/decls.h` vs `siouxdialog/src/decls.h` (`0x60 B` vs `0x9c B`) and verified exact C2/C3/C4 behaviors needed for Stage 6B and future shared-header rollouts.

---

## 1. Exact List of the 16 Linked Canonical `.obj` Files

All 16 `.obj` files were copied verbatim from `.local/m5/modules/<mod>/build-a/` into `/mnt/c/Temp/openimp2/build/colink6a/` (staged MD5 == canonical MD5 for all 16/16) and verified SHA-256 exact against `.local/evidence/modules/*-a.json`:

| # | Module | Canonical `.obj` (`build-a/`) | Size (B) | MD5 | Code Exact / Total | Unmasked Bytes | Data Exact / Total | Map Public Syms (`colink6a.map`) | Canonical Evidence (SHA-exact) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `memfile` | `MemFile.obj` | 3,058 | `ecb879f13ac32ec98e121f61e0ddf939` | **7 / 7** | 290 / 290 | — | 12 (7 code, 5 data) | `memfile-a.json` |
| 2 | `mcresfile` | `McResFile.obj` | 6,710 | `9ef9506249a6e4aee87f88267995d417` | **14 / 14** | 421 / 421 | 7 / 7 | 21 (13 code, 8 data) | `mcresfile-a.json` |
| 3 | `wblitmask` | `WBlitMask.obj` | 2,941 | `6770ff5e45f27b2b07950b61f656fa1f` | **6 / 6** | 603 / 603 | — | 6 (6 code, 0 data) | `wblitmask-a.json` |
| 4 | `wave` | `Wave.obj` | 6,921 | `43a89781b76c35057b7ece65508469af` | **12 / 12** | 2,068 / 2,068 | — | 3 (3 code, 0 data) | `wave-a.json` |
| 5 | `wincd` | `win_cd.obj` | 6,110 | `a04cf7bd2a24c592a956522f5e9017ed` | **15 / 15** | 978 / 978 | 2 / 2 | 10 (6 code, 4 data) | `wincd-a.json` |
| 6 | `cdplayer` | `CDPlayer.obj` | 3,684 | `36da1ba7a88b6ebcbeab0c56aec22c67` | **12 / 12** | 145 / 145 | — | 6 (6 code, 0 data) | `cdplayer-a.json` |
| 7 | `soundplayer` | `SoundPlayer.obj` | 9,053 | `5aae5a40878878dd256aeec7ba028512` | **18 / 18** | 1,221 / 1,221 | 3 / 3 | 24 (17 code, 7 data) | `soundplayer-a.json` |
| 8 | `wsoundplayer` | `WSoundPlayer.obj` | 7,953 | `e2dc20ee04297892d8b5e3a23bfeffef` | **20 / 20** | 489 / 489 | — | 22 (20 code, 2 data) | `wsoundplayer-a.json` |
| 9 | `dibpalette` | `DibPalette.obj` | 16,511 | `161a3fab79b29f23ff1b62abd54af927` | **16 / 16** | 2,150 / 2,150 | 3 / 4 | 13 (12 code, 1 data) | `dibpalette-a.json` |
| 10 | `cdib` | `CDib.obj` | 40,963 | `3cf6a166c75dbcb09c9a82197e128682` | **40 / 60** | 5,038 / 9,696 | 5 / 6 | 33 (25 code, 8 data) | `cdib-a.json` |
| 11 | `resourcemgr` | `ResourceMgr.obj` | 32,778 | `3074b9056953bb4207a63338e6c856f2` | **41 / 41** | 6,950 / 6,950 | 8 / 8 | 27 (24 code, 3 data) | `resm-a.json` |
| 12 | `splash` | `Splash.obj` | 18,066 | `3f8cc89d5ee4dae49dfbf79d00cf2a69` | **21 / 21** | 1,048 / 1,048 | 4 / 6 | 30 (20 code, 10 data) | `splash-a.json` |
| 13 | `splitdialog` | `SplitDialog.obj` | 4,364 | `dd5d140f3728e273c6851d64c6303f6c` | **8 / 8** | 347 / 347 | — | 8 (8 code, 0 data) | `splitdialog-a.json` |
| 14 | `disclaimer` | `DisclaimerDialog.obj` | 11,227 | `bcdc76dbc164c01aa4f150983c5db26f` | **14 / 14** | 211 / 211 | 1 / 3 | 19 (16 code, 3 data) | `disclaimer-a.json` |
| 15 | `sioux` | `Sioux.obj` | 2,844 | `9fecbce4b74d4c9c673e8f0419f352f1` | **5 / 5** | 143 / 143 | — | 4 (3 code, 1 data) | `sioux-a.json` |
| 16 | `siouxdialog` | `SiouxDialog.obj` | 12,771 | `f0b8a30b8db8718741f00f628e9868d0` | **8 / 8** | 338 / 338 | 2 / 4 | 15 (12 code, 3 data) | `siouxdialog-a.json` |
| **Total** | **16 TUs** | **16 canonical `.obj`s** | **185,954** | — | **257 / 277 (92.78%)** | **22,440 / 27,098 (82.81%)** | **35 / 43** | **253** (+177 `joint_host.obj`) | **16 / 16 SHA-exact** |

*(Note: `splash-a.json` records `21/21` code functions + `4/6` data objects = `25/27` entries; the remaining 2 data items are unreferenced/zero-init statics. Relocations across the 16 `.obj`s total `4,796` bytes; raw-exact code members total `29`.)*

---

## 2. Build, Link Command, Exit Codes, Binary Size & Wine Execution Output

### 2.1 Toolchain & Scratch Artifacts
- **Compiler / Linker:** VC 5.0 SP3 (`Z:\home\diego\openimp2-vc\vc5sp3\BIN\{CL.EXE,LINK.EXE}`) under Wine (`WINEPREFIX=$HOME/.local/share/openimp2/wineprefix`, `DISPLAY`/`WAYLAND_DISPLAY`/`WINEARCH` unset).
- **Scratch sources (`/tmp/opencode/colink6a/`):**
  - `gvalue_types_ext.h` — extended G-value types (`GPoint` with 2-long ctor superset, `GRect`, `GBytes`, `GFlag`, `GPeriod`, `GTicks`, `GZero`).
  - `gvalue_globals.h` — extended 17-global `static` header (`gPoint1..2`, `gRect1..2`, `gFlag`, `gPeriod1..4`, `gTicks`/`gTicks2`, `gZero`/`gZero2`, `gCustom1..4`, ordering `gPeriod2` before `gTicks`).
  - `joint_host.cpp` — single joint host (`MFC-first` C4 include order, unified globals, collapsed stubs, and 4-chain headless smoke-test `main()`).
  - `build_and_link.sh`, `inspect_objs.py`, `verify_stats.py`.
- **VC5 build directory (`/mnt/c/Temp/openimp2/build/colink6a/`):**
  - `joint_host.obj` (`62,106 B`), `colink6a.exe` (**`166,400 B`**), `colink6a.map` (`213,674 B`), `cl_host.log`, `link_nomf.log`, `link_6a.log`.

### 2.2 Compile & Link Commands + Diagnostic vs `/FORCE:MULTIPLE` Link

**Compile `joint_host.cpp` (exit `0`, zero warnings):**
```bash
wine 'Z:\home\diego\openimp2-vc\vc5sp3\BIN\CL.EXE' \
  /nologo /W3 /GX /MT /O2 /Ob2 /c joint_host.cpp /Fojoint_host.obj
```

**Link (exact command, exit `0`):**
```bash
wine 'Z:\home\diego\openimp2-vc\vc5sp3\BIN\LINK.EXE' \
  /NOLOGO /FORCE:MULTIPLE /SUBSYSTEM:CONSOLE /MAP:colink6a.map /OUT:colink6a.exe \
  joint_host.obj \
  MemFile.obj McResFile.obj WBlitMask.obj Wave.obj win_cd.obj \
  CDPlayer.obj SoundPlayer.obj WSoundPlayer.obj DibPalette.obj \
  CDib.obj ResourceMgr.obj Splash.obj SplitDialog.obj DisclaimerDialog.obj \
  SiouxDialog.obj Sioux.obj \
  nafxcw.lib winmm.lib dsound.lib gdi32.lib user32.lib kernel32.lib \
  advapi32.lib shell32.lib comctl32.lib comdlg32.lib winspool.lib ole32.lib
```

**Diagnostic Link A (identical command WITHOUT `/FORCE:MULTIPLE`):**
- **Exit code:** `145` (`fatal error LNK1169: one or more multiply defined symbols found`), with **0 `LNK2019` unresolved externals** and **exact 37 `LNK2005` errors**:
  - **36 `LNK2005`s from the 8 canonical `.bss` G-value globals** (`gPoint1/2`, `gRect1/2`, `gFlag` ×7 TUs = 30; `gPeriod1/2`, `gTicks` ×3 TUs = 6).
  - **1 `LNK2005` on `??1CSiouxDialog@@UAE@XZ`** (`Sioux.obj` inline COMDAT vs `joint_host.obj`'s C3 fix; see §4.1).

**Link B (WITH `/FORCE:MULTIPLE`):**
- **Exit code:** **`0`**
- **Warnings:** 37 × `LNK4006` (exact 1:1 counterpart of the 37 `LNK2005`s above — **zero** other duplicates), 1 × `LNK4088` (standard `/FORCE` notice), 1 × `LNK4089` (`comdlg32.dll` discarded by `/OPT:REF`). **Zero `LNK2019` / `LNK4044` / `LNK4099` warnings.**
- **Output artifacts:**
  - `colink6a.exe`: **`166,400` bytes** · MD5 `398ba3f68ba76d6390e0bea57c3dd1cf` · SHA-256 `cd16500d27d823b1e8f343e7ca86da7a89657e2de3dba96cc562648565686cfb`
  - `colink6a.map`: **`213,674` bytes** · MD5 `f1ee8635cc9dd0a616740176a6c516db`

### 2.3 Wine Execution Output & Exit Code

Command:
```bash
env -u DISPLAY -u WAYLAND_DISPLAY -u WINEARCH \
  WINEPREFIX=$HOME/.local/share/openimp2/wineprefix WINEDEBUG=-all \
  WINEDLLOVERRIDES='mscoree=;mshtml=;winmenubuilder.exe=d;winedbg.exe=d' \
  wine /mnt/c/Temp/openimp2/build/colink6a/colink6a.exe
```

- **Exit code:** **`0`**
- **stderr:** single harmless headless-ALSA notice (`ALSA lib seq_hw.c:540:(snd_seq_hw_open) [error.sequencer] open /dev/snd/seq failed: No such file or directory`).
- **Exact stdout:**
```text
================================================================
OpenIMP2 Co-link Experiment 6A — 16-TU Joint Executable Smoke Test
================================================================
[INIT] AfxWinInit=1 gResMgr=00429F50 gSimMgr=00429E78 gGameApplication=0042A1C8
  [PASS] MFC AfxWinInit succeeded
  [PASS] Joint-host globals initialized

[CHAIN 1] Storage & Blit: memfile + mcresfile + wblitmask + cdib
  [PASS] Create scratch file smoke.dat
  [PASS] MemFile::Open maps smoke.dat (MemFile.obj)
  [PASS] MemFile mapped view bytes match payload
  [PASS] MemFile::Close releases handles
  [PASS] MemFile::Open rejects missing file
  [PASS] McResFile::OpenResFile returns 0 on missing file (calls MemFile::Open)
  [PASS] McResFile::GetRes returns NULL when no resource files open
  [PASS] CDib(8x8, 8bpp) constructed with info_+palette_, bits_==NULL pre-CreateSection (CDib.obj)
  [PASS] CDib::GetDimensions == (8,8), numColors == 256
  [PASS] CDibPalette::Create(dib8) built GDI palette (DibPalette.obj)
  [PASS] CDibPalette::GetNumColors == 256
  [PASS] CResourceMgr::GetDib(9999) cache miss -> LoadArtResource -> NULL (ResourceMgr.obj)
  [PASS] CDib::CreateSection(NULL) allocated 8bpp DIBSection bits
  [PASS] CResourceMgr::GetPlaceholderDib(777,8x8,0) -> CDib::CDib + CDib::CreateSection (ResourceMgr.obj + CDib.obj)
  [PASS] WBlitMask::Fill(8bpp) -> CDib::GetPixelAddress wrote 64x 0x5A (WBlitMask.obj + CDib.obj)
  [PASS] CDib::CreateSection(NULL) allocated 16bpp DIBSection bits
  [PASS] WBlitMask::Fill(16bpp) -> CDib::GetPixelAddress + kSixteenBitPalette/gDib8to16 wrote 64x expected RGB555
  [PASS] CDib destructors ran cleanly

[CHAIN 2] Audio & CD: wave + wincd + cdplayer + soundplayer + wsoundplayer
  [PASS] WaveOpenFile returns WAVE_E_OPEN (0xE100) on missing WAV (Wave.obj)
  [PASS] WaveStartDataRead + WaveCloseReadFile linked and executed cleanly (Wave.obj)
  [PASS] _winCdGetVolume + _winCdStop + cdGetNumTracks linked and returned 0 (win_cd.obj)
  [PASS] TSoundPlayer::IsQuiet() == 1 (WSoundPlayer.obj)
  [PASS] TSoundPlayer::PriorityOverride(0,0) == 0 (WSoundPlayer.obj)
  [PASS] TSoundPlayer::PlaySndSynchChannel == 0 (WSoundPlayer.obj)
  [PASS] TSoundPlayer::PlaySndFileAsynchChannel == 0 (WSoundPlayer.obj)
  [PASS] TSoundPlayer::PlayAiffFile(CStr255) == 0 (WSoundPlayer.obj + CStr255)
  [PASS] TSoundPlayer::ISoundPlayer traversed WSoundPlayer->SoundPlayer->CDPlayer->win_cd->host
  [PASS] TSoundPlayer::PlaySound checks gGameClock->field60_==0 -> returns 0
  [PASS] TSoundPlayer::Free traversed WSoundPlayer->SoundPlayer->CDPlayer->win_cd->host

[CHAIN 3] Resource & Splash: resourcemgr + splash + cdib + dibpalette
  [PASS] CResourceMgr::GetString(0) returns gEmptyString (ResourceMgr.obj)
  [PASS] CResourceMgr::Format("colink6a-[1]-[2]", "ok", "16") == "colink6a-ok-16"
  [PASS] LoadRsrcFile forwards to McResFile::OpenResFile -> returns 0 (joint_host + McResFile.obj)
  [PASS] CSplashWnd::ShowSplashScreen traversed Splash.obj -> McResFile.obj -> MemFile.obj cleanly

[CHAIN 4] MFC Dialogs: splitdialog + disclaimer + sioux + siouxdialog
  [PASS] CDisclaimerDialog constructed cleanly (DisclaimerDialog.obj + CSplitDialog)
  [PASS] CSplitDialog::WashUp() resolved to SplitDialog.obj
  [PASS] CDisclaimerDialog vptr non-null
  [PASS] CDisclaimerDialog destroyed cleanly (~CDisclaimerDialog -> ~CSplitDialog)
  [PASS] theSiouxDialog (Sioux.obj) constructed with distinct CSiouxDialog vtable (SiouxDialog.obj)
  [PASS] theSiouxDialog.initialized_ == 0 before AddString
  [PASS] fSioux (Sioux.obj) -> CSiouxDialog::AddString (SiouxDialog.obj) executed headless-safely

================================================================
COLINK6A SMOKE TEST COMPLETE: 16 TUs linked; failures=0 breakCount=0 assertCount=0
STATUS: PASS
================================================================
```

---

## 3. Joint-Host Stub Collapse, Globals Unified & C5-Data Resolution Accounting

### 3.1 Cross-TU Peer Resolutions (47 unique symbols, 47 import edges)
Linking all 16 canonical `.obj`s together directly resolved **47 unique cross-module symbols** (matching `exp5` §4's exact simulation prediction) with **zero** host stubs:
- `wsoundplayer` → `soundplayer` (6: `Arise`, `Die`, `Load(int,int)`, `Play`, `SetVolume`, `StandBy`, `StandTo` — 7 symbols), `cdplayer` (6: ctor/dtor, `Open`, `Stop`, `GetVolume`, `SetVolume`), `resourcemgr` (1: `??1CStr255@@QAE@XZ` COMDAT).
- `cdplayer` → `wincd` (10: `_winCdOpen/Close/Play/Stop/SetVolume/GetVolume/Status`, `cdIsMediaPresent/GetCurrentTrack/GetNumTracks`).
- `resourcemgr` → `cdib` (5: default & `(CSize,int)` ctors, `AttachMemory`, `Preload`, `CreateSection`), `dibpalette` (2: ctor, `Create`).
- `cdib` → `resourcemgr` (1: `GamePalette`), `dibpalette` (1: `SelectThyself`).
- `splash` → `cdib` (2: `Draw`, `GetDimensions`), `resourcemgr` (2: `GetDib`, `Release`), `mcresfile` (2: `OpenResFile`, `CloseResFile`).
- `wblitmask` → `cdib` (1: `GetPixelAddress`).
- `mcresfile` → `memfile` (1: `Close`; `Open` is called directly in `McResFile` via `MemFile::Open`).
- `disclaimer` → `splitdialog` (3: `Preheat`, `DoModal`, `WashUp`).
- `sioux` ↔ `siouxdialog` (3: `CSiouxDialog(CWnd*)`, `AddString`, `??1CSiouxDialog` [see §4.1]).

*(Plus 11 intra-module COMDAT deduplications across MFC/CObject/CWnd/CMap sections, 0 conflicts.)*

### 3.2 Per-Module Host Stub Collapse Accounting

Counting non-system, non-`main()`, non-`CTest*` stub definitions across the 16 individual `build-a/host.obj` files (measured directly from COFF symbol tables in `verify_stats.py`):

| Category | Sum of Per-Module `host.obj` Refs / Stubs | Unique Joint-Host Defs (`colink6a.exe`) | Collapse | Notes |
|---|---|---|---|---|
| **Peer-satisfied stubs (eliminated completely)** | **37** stubs across 6 hosts (`cdplayer` 10, `wsoundplayer` 20*, `mcresfile` 2*, `wblitmask` 1, `resourcemgr` 7, `splash` 4, `disclaimer` 3, `sioux` 2, `siouxdialog` 1 — *exact COFF undefs resolved by peers = 47 cross-TU edges*) | **0** | **100% eliminated** | Resolved directly by real peer `.obj`s (`cdib`, `dibpalette`, `resourcemgr`, `mcresfile`, `memfile`, `soundplayer`, `cdplayer`, `wincd`, `splitdialog`, `siouxdialog`). |
| **Joint-host functions** (unresolved after 16 `.obj`s) | **17** refs across 7 modules (`Break` ×4, `RsrcFile::{Open,Close,GetData}` ×2, `GetDataPathString` ×2, `ShowAssertDialog` ×1, `GetDataPath` ×1, `LoadArtResource` ×1, `LoadRsrcFile` ×1, `UnloadRsrcFile` ×1, `CLoaf::~CLoaf` ×1, `TEventHandler::{IEventHandler,Free}` ×1, `CSplitDialog::~CSplitDialog` ×1, `DirectSoundCreate` ×1) | **11** required stubs + **1** `TAmbitApplication::InstallCohandler` (smoke test) + **1** `CSiouxDialog::~CSiouxDialog` (C3 fix) = **13** non-`main` host functions in map *(+4 defined in `joint_host.obj` & ICF-folded or `/OPT:REF`-folded: `CLoaf::~CLoaf`, `GetDataPath`, `LoadArtResource`, `UnloadRsrcFile`)* | **17 → 11** unique required function stubs *(15 total incl. `InstallCohandler` + `~CSiouxDialog` override)* | `RsrcFile::Close/Open/GetData`, `Break`, `GetDataPathString` each collapsed 2–4×; `LoadRsrcFile` forwards live to `McResFile::OpenResFile`. |
| **Joint-host global data items** (unresolved after 16 `.obj`s) | **14** refs across 6 modules (`Break`-peers + `gResMgr` ×3, `gEmptyString` ×1, `gDibHeightFlip` ×1, `gUsePaletteQuiet` ×1, `gCompressQuiet` ×1, `gDisplayDepth` ×1, `gDib8to16` ×1, `kSixteenBitPalette` ×1, `gSimMgr` ×1, `gGameApplication` ×1, `gGameClock` ×1) | **12** unique global data definitions | **14 → 12** unique global defs | Note: `gDib8to16[256]` (`CDib.obj`) and `kSixteenBitPalette[256]` (`WBlitMask.obj`) are the same target VA `0x752fd8` (`exp5` §2.1); both remain distinct mangled symbols until `wblitmask` adopts `gDib8to16` (`exp5` §2.1). |
| **Total non-system per-module stubs** (excl. `_main`, MFC/Win32/CRT, `CTest*`, inline `??3CObject`) | **72** stub definitions across the 16 canonical `host.obj`s *(incl. 14 unused host-side `main()` stubs in `wsoundplayer`)* | **24** unique symbols (**25** with C3 `~CSiouxDialog` override; **16** canonical TUs + **1** `joint_host.obj` instead of 16 `host.obj`s) | **66% stub-count reduction** (72 → 25; **16 `host.cpp`s → 1 `joint_host.cpp`**) | `??1CStr255@@QAE@XZ` resolved directly by `ResourceMgr.obj` COMDAT (eliminating all 4 `CStr255` stubs from `wsoundplayer/host.cpp`!). |

### 3.3 C5-Data `.bss` `LNK2005` Resolution & Extended `gvalue_globals.h`

Because the 16 canonical `.obj`s were linked **unmodified** (zero edits to canonical `src/`), the **8** colliding `.bss` globals present in Stage 6A remain strong external definitions in those canonical `.obj`s:
- **G-five (5 symbols × 7 TUs = 30 duplicate `LNK2005`s):** `?gPoint1@@3VGPoint@@A`, `?gPoint2@@3VGPoint@@A`, `?gRect1@@3VGRect@@A`, `?gRect2@@3VGRect@@A`, `?gFlag@@3VGFlag@@A` in `memfile`, `mcresfile`, `wblitmask`, `soundplayer`, `splash`, `splitdialog`, `disclaimer`.
  - Under `/FORCE:MULTIPLE`, `LINK.EXE` retains `MemFile.obj`'s strong definitions (so every TU's `_$E` dynamic-init thunks initialize the exact same 5 globals safely) and ignores the 6 redundant `.bss` copies.
- **G-ext subset present in Stage 6A (3 symbols × 3 TUs = 6 duplicate `LNK2005`s):** `?gPeriod1@@3VGPeriod@@A`, `?gPeriod2@@3VGPeriod@@A`, `?gTicks@@3VGTicks@@A` in `soundplayer`, `splash`, `disclaimer`.
  - Under `/FORCE:MULTIPLE`, `LINK.EXE` retains `SoundPlayer.obj`'s strong definitions (preserving `GTicks::GTicks()`'s `extern GPeriod gPeriod2` reference to the single shared `gPeriod2` object — verified in `colink6a.map`: `SoundPlayer.obj`'s `_$E138` computes `gTicks` from the unified `gPeriod2` initialized to `1.0/64`).
- **Extended `gvalue_types_ext.h` + `gvalue_globals.h` shipped in `/tmp/opencode/colink6a/`:** defines all **17** G-family globals (`gPoint1..2`, `gRect1..2`, `gFlag`, `gPeriod1..4`, `gTicks`/`gTicks2`, `gZero`/`gZero2`, `gCustom1..4`) as file-local `static` instances (compiled and linked cleanly into `joint_host.obj`, emitting `_$E172.._$E220` dynamic-init thunks verified in `colink6a.map`), ready for canonical rollout in future module re-bases (which eliminates all 36 G-family `LNK2005`s without `/FORCE:MULTIPLE`, matching `exp2` §3).

**Summary of all 37 `LNK2005`/`LNK4006` collisions in Stage 6A:**
- **36** = 8 canonical `.bss` G-value globals (C5-data — eliminated once canonical modules adopt `gvalue_globals.h`).
- **1** = `??1CSiouxDialog@@UAE@XZ` (`joint_host.obj` intentionally overriding `Sioux.obj`'s buggy inline COMDAT destructor — see §4.1).

---

## 4. C2 / C3 / C4 / Runtime Findings (for Stage 6B & Future Shared-Header Rollouts)

### 4.1 NEW Runtime C3 Bug Discovered: `CSiouxDialog` Layout & Destructor Mismatch (`sioux` vs `siouxdialog`)
`exp5` §3 classified `sioux` + `siouxdialog` as Tier 0 ("zero C3 blockers") because neither uses `TObject` or `CDib`. **Live execution of `colink6a.exe` under Wine uncovered a genuine C3 layout & ABI contradiction between canonical `Sioux.obj` and `SiouxDialog.obj` that caused a deterministic exit-time page fault (`0xc0000005` writing to `.rdata` `0x0041F840` inside `KERNEL32!InterlockedDecrement` called from `CString::~CString()`):**

1. **Contradictory class sizes (`0x60 B` vs `0x9c B`):**
   - `sioux/src/decls.h:8–13` declares `class CSiouxDialog : public CDialog { CString text_; };` → **`sizeof(CSiouxDialog) == 0x60` (96 B)** (`Sioux.obj` allocates `.bss` of exact size `0x60` for `theSiouxDialog`) and emits an **inline COMDAT `??1CSiouxDialog@@UAE@XZ`** that calls `CString::~CString()` on `[this + 0x5c]`.
   - `siouxdialog/src/decls.h:6–21` (the measured owner, `8/8` exact) declares `class CSiouxDialog : public CDialog { CListBox list_; int initialized_; };` → **`sizeof(CSiouxDialog) == 0x9c` (156 B)**. `SiouxDialog.obj`'s constructor (`0x405150`) writes `??_7CListBox@@6B@` into `[this + 0x5c]` (16-B `CListBox` occupies `+0x5c..+0x6b`) and writes `initialized_ = 0` at `[this + 0x98]`.
2. **Two resulting runtime faults when linking unmodified `Sioux.obj` + `SiouxDialog.obj`:**
   - **Fault A (teardown crash):** Even when `theSiouxDialog` has room, `Sioux.obj`'s startup `_$E119` calls `SiouxDialog.obj`'s constructor (which writes `??_7CListBox@@6B@` at `+0x5c`), and its `atexit` handler `_$E117` calls `Sioux.obj`'s inline `??1CSiouxDialog@@UAE@XZ`, which treats `*(void**)(this + 0x5c) == ??_7CListBox@@6B@` as a `CString` data pointer, subtracts `0x0c` (`sizeof(CStringData)`), landing at `??_7CListBox@@6B@ - 0x0c = 0x0041F840` (read-only `.rdata` `"CStatic\0"` padding!), and calls `InterlockedDecrement((LPLONG)0x0041F840)` → **immediate `EXCEPTION_ACCESS_VIOLATION` on exit**.
   - **Fault B (link-order `.bss` overlap):** When `Sioux.obj` precedes `SiouxDialog.obj` on the `LINK.EXE` command line, `LINK.EXE` packs `SiouxDialog.obj`'s `.bss` (`static CString buffer` + guard byte) directly at `theSiouxDialog + 0x60`, so `SiouxDialog.obj`'s ctor overwrites `SiouxDialog.obj`'s own function-static `CString buffer` with `??_7CListBox@@6B@`!
3. **Zero-edit Stage 6A workaround (pure C++):**
   - Define the true owner `CSiouxDialog::~CSiouxDialog() {}` in `joint_host.cpp` and link `joint_host.obj` first + `SiouxDialog.obj` before `Sioux.obj`. VC 5.0 SP3 keeps `joint_host.obj`'s COMDAT `??1CSiouxDialog@@UAE@XZ` and discards `Sioux.obj`'s buggy inline COMDAT (`LNK4006`), and `SiouxDialog.obj`'s `.bss` lands cleanly before `theSiouxDialog`. Exit code becomes **`0`**.
4. **Permanent fix for future rollout:** Extract canonical **`csiouxdialog.h`** from `siouxdialog/src/decls.h` (`0x9c B`, out-of-line `virtual ~CSiouxDialog();`), re-base `sioux/src/decls.h` to `#include "csiouxdialog.h"` (removing its `CString text_;` and inline `~CSiouxDialog()`), and re-verify `sioux` `5/5` exact. (This also removes the 37th `LNK2005` and lets `siouxdialog` own `??1CSiouxDialog@@UAE@XZ` cleanly.)

### 4.2 Other C2 / C3 / C4 Findings Encountered During Linking & Runtime Testing
1. **`gEmptyString` extern const linkage (`ResourceMgr.obj`, C2):** In C++, `const char gEmptyString[] = "";` has internal linkage and fails with `LNK2001` on `?gEmptyString@@3PBDB`. Must be defined `extern const char gEmptyString[] = "";` (or `extern "C"`-free `extern const char` with initializer).
2. **`PlaySound` Win32 macro collision (`wsoundplayer` + `<mmsystem.h>`, C4):** Including `<windows.h>`/`<mmsystem.h>` before `TSoundPlayer` defines `#define PlaySound PlaySoundA`, silently renaming `TSoundPlayer::PlaySound` to `?PlaySoundA@TSoundPlayer@@UAEHFFFD@Z` and causing `LNK2019` against `WSoundPlayer.obj`'s `?PlaySound@TSoundPlayer@@UAEHFFFD@Z` (VC5 SP3 also lacks `#pragma push_macro` → `warning C4068`). Joint/shared headers that declare `TSoundPlayer` after `<mmsystem.h>` must `#undef PlaySound` after Win32 headers.
3. **VC5 SP3 `LINK.EXE` lacks `/ALTERNATENAME`:** Passing `/ALTERNATENAME:...` produces `warning LNK4044: unrecognized option`. Name aliases across TUs (such as `CDib.obj`'s `gDib8to16` vs `WBlitMask.obj`'s `kSixteenBitPalette`, both at target VA `0x752fd8`) must be unified at the source level (when `wblitmask` re-bases to `cdib.h` / shared globals header) rather than via linker flags.
4. **`CResourceMgr` exact `sizeof == 0x50` (`80 B`) required for static storage (`joint_host.obj`):** Any host allocating a static `CResourceMgr` must match the full 5-field layout (`m_palette@+0x00`, `CMap m_mapById@+0x04` [0x1c B], `CMap m_mapByPtr@+0x20` [0x1c B], `HMODULE m_artLib[4]@+0x3c`, `HMODULE m_strLib@+0x4c`); an underestimated placeholder causes `CResourceMgr::~CResourceMgr()` at `atexit` to call `FreeLibrary()` on adjacent `.bss` globals (`gLoadQuiet`, `theCDPlayer`, `theDXSoundPlayer`, `CSplashWnd` statics). Enforced via compile-time `sizeof` assertions in `joint_host.cpp` (`CResourceMgr == 0x50`, `CDib == 0x3c`, `CSoundPlayer == 0x64`, `CSplitDialog == 0x74`).
5. **`CStr255` cross-TU ABI survival & Stage 6B warning:** In Stage 6A, `WSoundPlayer.obj` (which lacked `<afxwin.h>` and defined a 4-byte `{ void *data_; }` placeholder `CStr255` with out-of-line Big-4) successfully resolved `??1CStr255@@QAE@XZ` against `ResourceMgr.obj`'s inline COMDAT `: public CString` destructor (`4 B`), and `TSoundPlayer::PlayAiffFile(CStr255("none"), 0, 0)` passed a real MFC `CString`-backed `CStr255` through `WSoundPlayer.obj` without leaking or crashing! However, this only works in Stage 6A because `WSoundPlayer.obj` never accesses `CStr255`'s fields — for Stage 6B (and canonical `wsoundplayer` migration), `wsoundplayer` still needs `<afxwin.h>` + canonical `cstr255.h` + `TObject`-derived `TEventHandler`.
6. **`CSoundPlayer` field mismatch (`SoundPlayer.obj` vs `WSoundPlayer.obj`, C2):** Both TUs agree on `sizeof(CSoundPlayer) == 0x64`, `ds_@+0x00`, `buffers_[6]@+0x04..+0x1b`, and `lastResult_@+0x60`, and `WSoundPlayer.obj` emits inline COMDAT `??0CSoundPlayer@@QAE@XZ` / `??1CSoundPlayer@@QAE@XZ` for `theDXSoundPlayer`. However, `SoundPlayer.obj` places `DSBUFFERDESC` (`+0x1c..+0x2f`) + `RsrcFile tac_` (`+0x30..+0x47`) + `RsrcFile sound_` (`+0x48..+0x5f`), whereas `WSoundPlayer.obj` places `CLoaf tac_` (`+0x30..+0x3b`) + `CSoundVolume` (`+0x44`) + `CLoaf sound_` (`+0x48..+0x53`). Because `theDXSoundPlayer` lives in zero-initialized `.bss` and `CLoaf::~CLoaf()` is a no-op, both co-link and run safely in Stage 6A, but a canonical `csoundplayer.h` must adopt `SoundPlayer.obj`'s `DSBUFFERDESC` + `RsrcFile` layout.
7. **`CSplitDialog` truncation in `disclaimer` (`0x68` vs `0x74`, C2) + `??1CSplitDialog` ownership:** `DisclaimerDialog.obj` declares `CSplitDialog` with 3 fields (`0x68`) and imports `??1CSplitDialog@@UAE@XZ` out-of-line (whereas `SplitDialog.obj` uses 6 fields, `0x74`, and relies on an implicit inline dtor). Because `CDisclaimerDialog` adds 0 fields and never accesses `f68_..f70_`, `joint_host.cpp` declaring the full `0x74` layout + defining `CSplitDialog::CSplitDialog` and `CSplitDialog::~CSplitDialog` satisfies both TUs cleanly (and confirms `exp5` §1.4's `csplitdialog.h` unification plan).
8. **`CResourceMgr::Format` custom placeholder syntax:** Confirmed at runtime that `ResourceMgr.obj`'s `CResourceMgr::Format(const char *fmt, ...)` is Imperialism II's custom `[1]`/`[2]` string-placeholder expander (appending `const char *` arguments via `CString::operator+=(const char*)`), **not** a `printf`-style formatter — passing `"colink6a-[1]-[2]", "ok", "16"` returns `"colink6a-ok-16"`, whereas passing `%d` or an `int` fails/crashes.
9. **`CDib(CSize, int)` allocates `info_`+`palette_` with `bits_ == NULL` until `CreateSection()`:** Verified live: `new CDib(CSize(8,8), 8)` sets `info_`, `palette_`, `numColors_ == 256`, and `bits_ == NULL`; calling `CDib::CreateSection(NULL)` allocates the Win32 `CreateDIBSection` pixel buffer into `bits_` so `WBlitMask.obj::BlitMask::Fill` can blit directly through `CDib.obj::GetPixelAddress`.
10. **Headless Wine `AfxWinInit` + `winmm`/`mcicda`:** Calling `AfxWinInit(GetModuleHandle(NULL), NULL, GetCommandLine(), 0)` (instead of full `CWinApp` message loop) initializes static MFC cleanly with zero modal UI and exits cleanly without SIGKILL (solving `exp2` §5's J1 half-image teardown note). Under headless Wine with no CD-ROM/audio hardware, `_winCdOpen()` cleanly invokes `mciSendCommandA(MCI_OPEN, "cdaudio")` → returns `0` (no error dialog, no assert), and `_winCdGetVolume()` / `_winCdStop()` / `_winCdSetVolume()` execute cleanly via `winmm.lib` → `0`.

---

## 5. Confirmation That Canonical Module Trees Were Untouched

Verified directly against all 16 canonical module directories, canonical evidence, tools, ledger scripts, and docs (no git commands executed per project policy):
- **All 16 canonical `.obj` files in `.local/m5/modules/<mod>/build-a/`** match their pre-run MD5s and evidence SHA-256 hashes 16/16 (`verify_stats.py`).
- **Latest file mtime across all 16 canonical module directories** (`src/`, `build-a/`, `build-b/`, `RESULT.md`, `members.json`): `2027-01-02 09:28:57` (`cdib/RESULT.md` from the prior bootstrap lane; all other 15 modules last modified `2026-12-28`–`2026-12-29`) — zero files touched during Experiment 6A.
- **Canonical evidence (`.local/evidence/modules/*`), `tools/`, `README.md`, `.local/SESSION.md`, `.local/m5/ledger_build.py`, `.local/m5/rt_inventory.py`:** untouched.
- **Only permanent file written in the repository:** `.local/evidence/colink/exp6a-16tu-link.md` (this report).
- **All build/probe artifacts isolated in scratch:** `/tmp/opencode/colink6a/` and `/mnt/c/Temp/openimp2/build/colink6a/`.
