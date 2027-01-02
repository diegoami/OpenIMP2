# Co-link Experiment 6B: 11-TU `D:\Epsilon\` Root & Framework-Spine Link & Wine Execution (2027-01-02)

**Goal:** Link **11 unmodified canonical `build-a/*.obj` reconstructed modules** forming the `D:\Epsilon\` root + framework-spine layer (`mcapp`, `mcappcommand`, newly bootstrapped `mcappstream` [80/88], newly bootstrapped `mainfrm` [29/33], newly bootstrapped `uassetmgr` [9/9], `uambit` [52/52], newly bootstrapped `cdib` [40/60], `dibpalette` [16/16], `resourcemgr` [41/41], `splitdialog` [8/8], and `siouxdialog` [8/8]) into one runnable Win32 console `.exe` (`colink6b.exe`) under Wine with a collapsed joint host — using **zero edits** to any canonical module's `src/`, `build-a/`, `build-b/`, `RESULT.md`, or canonical evidence.

**Verdict:** **PASS.** All 11 unmodified canonical `.obj` files (**351/383** exact code members = **91.64%**, **24,200/29,358** unmasked bytes = **82.43%**, **61/81** exact data objects; **9/11** modules 100% object-exact) linked cleanly (`LINK.EXE` exit `0` with `/FORCE:MULTIPLE`, **0 `LNK2001`/`LNK2019`** unresolved externals) into **`colink6b.exe` (`215,552 B`, md5 `8521da6ce286b76e5dc728b8320ebd1f`)** and executed under headless Wine, passing **78/78** live runtime assertions across all 11 linked TUs and all 4 spine call chains with **`failures=0`** and **`WINE_EXIT=0`**.

**11th-TU selection (`siouxdialog` vs `sioux`):** Swapped `sioux` (`Sioux.obj`) for its measured owner **`siouxdialog` (`SiouxDialog.obj`, 8/8 exact)**. Neither `sioux` nor `siouxdialog` has cross-TU symbol dependencies with the other 10 TUs (`sioux` only imports `CSiouxDialog::{CSiouxDialog, AddString}`, and `siouxdialog` only imports `CSiouxDialog::~CSiouxDialog`), so both yield identical non-system unresolved counts (**218**). Selecting `siouxdialog` completely avoids `exp6a` §4.1's runtime C3 `.bss`/dtor layout bug (`Sioux.obj` `0x60 B` + inline `CString` dtor vs `SiouxDialog.obj` `0x9c B` `CListBox`), linking the true owner `CSiouxDialog` constructor, vtable, message map, and methods directly with zero override hacks.

**Evidence-provenance note (`mcappcommand` and `uambit`):** 9 of the 11 canonical `.obj`s match `.local/evidence/modules/*-a.json`'s `identity.object` SHA-256 byte-for-byte. The other 2 (`mcappcommand/build-a/command.obj` and `uambit/build-a/UAmbit.obj`) were rebuilt on `2027-01-01 21:57` during the canonical `tcommand.h` rollout (`exp-rollout-verify.md`), ahead of Experiment 5's `mcas-a.json`/`uamb-a.json` refresh; direct binary comparison of `build-a/*.obj` vs `build-b/*.obj` confirms **0 differing bytes outside the 4-byte COFF `TimeDateStamp` header** (byte offset `4..7`), and both still carry canonical `tcommand.h` (`md5 70a6b98ba625ea89085ca06434ed8507`) with 100%-exact code counts (`13/13` and `52/52`). All 11 `.obj`s were linked strictly verbatim from `.local/m5/modules/<mod>/build-a/` (staged MD5 == canonical MD5 11/11).

---

## 1. Exact 11 Linked Canonical `.obj` Files

| # | Module | Canonical `.obj` (`build-a/`) | Size (B) | MD5 | Code Exact / Total | Unmasked Bytes | Raw Exact | Data Exact / Total | Map Public Syms (`colink6b.map`) | Canonical Evidence & Match |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `mcapp` | `mcapp.obj` | 38,865 | `7673f0063826214db61505aadd935769` | **55 / 55** | 1,266 / 1,266 | 7 | 12 / 17 | 66 (40 code, 26 data) | `mcapp-a.json` (**SHA-exact**) |
| 2 | `mcappcommand` | `command.obj` | 7,052 | `7046aaccb41f04e18007c5b650d9bd06` | **13 / 13** | 198 / 198 | 2 | 3 / 4 | 12 (10 code, 2 data) | `mcappcommand-a.json` (Jan-1 `tcommand.h`; 4-B COFF ts only vs `build-b`) |
| 3 | `mcappstream` | `McAppStream.obj` | 37,500 | `407e8378776eadfeec81e0977f2aa0db` | **80 / 88** | 2,018 / 2,203 | 55 | 11 / 15 | 131 (118 code, 13 data) | `mcas-a.json` (**SHA-exact**) |
| 4 | `mainfrm` | `MainFrm.obj` | 35,479 | `eac12e63f133fd6c6a5b797c78c8214e` | **29 / 33** | 2,308 / 2,623 | 2 | 3 / 6 | 45 (28 code, 17 data) | `mainfrm-a.json` (**SHA-exact**) |
| 5 | `uassetmgr` | `UAssetMgr.obj` | 11,260 | `6d1b9db64e69f006da7aa2c37dbd5d4c` | **9 / 9** | 550 / 550 | 0 | 5 / 6 | 15 (10 code, 5 data) | `uassetmgr-a.json` (**SHA-exact**) |
| 6 | `uambit` | `UAmbit.obj` | 37,901 | `9f53cf7ad2955d14a257855701ae7286` | **52 / 52** | 3,037 / 3,037 | 7 | 9 / 11 | 81 (47 code, 34 data) | `uamb-a.json` (Jan-1 `tcommand.h`; 4-B COFF ts only vs `build-b`) |
| 7 | `cdib` | `CDib.obj` | 40,963 | `3cf6a166c75dbcb09c9a82197e128682` | **40 / 60** | 5,038 / 9,696 | 6 | 5 / 6 | 39 (31 code, 8 data) | `cdib-a.json` (**SHA-exact**) |
| 8 | `dibpalette` | `DibPalette.obj` | 16,511 | `161a3fab79b29f23ff1b62abd54af927` | **16 / 16** | 2,150 / 2,150 | 0 | 3 / 4 | 8 (7 code, 1 data) | `dibpalette-a.json` (**SHA-exact**) |
| 9 | `resourcemgr` | `ResourceMgr.obj` | 32,778 | `3074b9056953bb4207a63338e6c856f2` | **41 / 41** | 6,950 / 6,950 | 8 | 8 / 8 | 30 (26 code, 4 data) | `resm-a.json` (**SHA-exact**) |
| 10 | `splitdialog` | `SplitDialog.obj` | 4,364 | `dd5d140f3728e273c6851d64c6303f6c` | **8 / 8** | 347 / 347 | 0 | — | 8 (8 code, 0 data) | `splitdialog-a.json` (**SHA-exact**) |
| 11 | `siouxdialog` | `SiouxDialog.obj` | 12,771 | `f0b8a30b8db8718741f00f628e9868d0` | **8 / 8** | 338 / 338 | 1 | 2 / 4 | 5 (3 code, 2 data) | `siouxdialog-a.json` (**SHA-exact**) |
| **Total** | **11 TUs** | **11 canonical `.obj`s** | **275,444** | — | **351 / 383 (91.64%)** | **24,200 / 29,358 (82.43%)** | **88** | **61 / 81** | **440** (+614 `joint_host.obj`, +3 `resign_char_bridge.obj`) | **9/11 SHA-exact** (+2 Jan-1 `tcommand.h` ts-only) |

*(Relocations across the 11 canonical `.obj`s total `6,096 B`. Every single one of the 11 canonical `.obj`s contributed live linked public symbols to `colink6b.map`.)*

---

## 2. Build, Diagnostic Link (Without `/FORCE:MULTIPLE`), Final Link & Binary Accounting

### 2.1 Toolchain & Scratch Artifacts
- **Compiler / Linker:** VC 5.0 SP3 (`Z:\home\diego\openimp2-vc\vc5sp3\BIN\{CL.EXE,LINK.EXE}`) under Wine (`WINEPREFIX=$HOME/.local/share/openimp2/wineprefix`, `DISPLAY`/`WAYLAND_DISPLAY`/`WINEARCH` unset, `WINEDEBUG=-all`).
- **Scratch sources (`/tmp/opencode/colink6b/`):**
  - `gvalue_types_ext.h` + `gvalue_globals.h` — extended G-value header (`static` file-local definitions for all 17 G-family globals, staged for future canonical rollout).
  - `joint_host.cpp` — single joint host (`MFC-first` C4 include order, compile-time `sizeof` assertions on 22 classes, unified global aliases, collapsed stubs, and 4-chain headless smoke-test `main()`).
  - `resign_char_bridge.cpp` (**6 lines, 442 B `.obj`**) — pure-C++ ABI bridge emitting COMDAT `?ResignTarget@TEventHandler@@UAEDXZ` (`char`) alongside `joint_host.obj`'s `?ResignTarget@TEventHandler@@UAEXXZ` (`void`), required solely because C++ forbids overloading two member functions on return type alone in one TU while unmodified `mcapp.obj` (`void`) and `UAmbit.obj` (`char`) disagree on slot 32's return type (identical x86 `__thiscall` ABI: `ecx=this`, `ret`).
  - `inspect_objs.py`, `build_and_link.sh`, `verify_stats.py`.
- **VC5 build directory (`/mnt/c/Temp/openimp2/build/colink6b/`):**
  - 11 staged canonical `.obj`s (MD5-verified identical to `.local/m5/modules/*/build-a/`), `joint_host.obj` (`200,515 B`), `resign_char_bridge.obj` (`442 B`), `colink6b.exe` (**`215,552 B`**), `colink6b.map` (`288,611 B`), `cl_host.log`, `cl_bridge.log`, `link_nomf.log`, `link_6b.log`.

### 2.2 Compile & Link Commands + Exact Diagnostic vs `/FORCE:MULTIPLE` Counts

**Compile commands (both exit `0`, zero warnings):**
```bash
wine 'Z:\home\diego\openimp2-vc\vc5sp3\BIN\CL.EXE' \
  /nologo /W3 /GX /MT /O2 /Ob2 /c joint_host.cpp /Fojoint_host.obj
wine 'Z:\home\diego\openimp2-vc\vc5sp3\BIN\CL.EXE' \
  /nologo /W3 /GX /MT /O2 /Ob2 /c resign_char_bridge.cpp /Foresign_char_bridge.obj
```

**Link command (exit `0`):**
```bash
wine 'Z:\home\diego\openimp2-vc\vc5sp3\BIN\LINK.EXE' \
  /NOLOGO /FORCE:MULTIPLE /SUBSYSTEM:CONSOLE /MAP:colink6b.map /OUT:colink6b.exe \
  joint_host.obj resign_char_bridge.obj \
  mcapp.obj command.obj McAppStream.obj MainFrm.obj UAssetMgr.obj UAmbit.obj \
  CDib.obj DibPalette.obj ResourceMgr.obj SplitDialog.obj SiouxDialog.obj \
  nafxcw.lib winmm.lib gdi32.lib user32.lib kernel32.lib \
  advapi32.lib shell32.lib comctl32.lib comdlg32.lib winspool.lib ole32.lib
```

**Diagnostic Link A (identical command WITHOUT `/FORCE:MULTIPLE`):**
- **Exit code:** `145` (`fatal error LNK1169: one or more multiply defined symbols found`)
- **`LNK2019` / `LNK2001` unresolved externals:** **`0`** (down from 218 before `joint_host` + `resign_char_bridge`)
- **Exact `LNK2005` count:** **`20`** — **zero** strong-symbol clashes among the 11 canonical `.obj`s other than the 8 expected C5-data G-value `.bss` globals! Exact breakdown:
  - **18 `LNK2005`s from 8 canonical `.bss` G-value globals (C5-data):**
    - G-five (`?gPoint1@@3VGPoint@@A`, `?gPoint2@@3VGPoint@@A`, `?gRect1@@3VGRect@@A`, `?gRect2@@3VGRect@@A`, `?gFlag@@3VGFlag@@A` × 4 TUs [`mcapp`, `command`, `UAmbit`, `SplitDialog`] = **15** excess defs; `mcapp.obj` kept).
    - G-ext (`?gPeriod1@@3VGPeriod@@A`, `?gPeriod2@@3VGPeriod@@A`, `?gTicks@@3VGTicks@@A` × 2 TUs [`mcapp`, `UAmbit`] = **3** excess defs; `mcapp.obj` kept, so `GTicks::GTicks()` in both TUs initializes from the unified `gPeriod2` = `1.0/64`).
  - **2 `LNK2005`s from VC5 `SELECT_ANY` (sel=1) inline COMDAT selection** (not strong clashes; identical 16-byte bodies in both TUs):
    - `?GetRuntimeClass@TObject@@UBEPAUCRuntimeClass@@XZ` (`joint_host.obj` vs `mcapp.obj`, both `mov eax, &classTObject; ret`, 16 B).
    - `?DoIt@TCommand@@UAEXXZ` (`joint_host.obj` vs `MainFrm.obj`, both `ret`, 16 B).
    *(VC5 SP3 `LINK.EXE` emits `LNK2005`/`LNK4006` whenever two TUs emit `SELECT_ANY` [sel=1] inline COMDATs, whereas `SELECT_EXACT_MATCH` [sel=2] COMDATs deduplicate silently.)*

**Final Link B (WITH `/FORCE:MULTIPLE`):**
- **Exit code:** **`0`**
- **Warnings:** **20 × `LNK4006`** (exact 1:1 counterpart of the 20 `LNK2005`s above), 1 × `LNK4088` (standard `/FORCE` notice), 1 × `LNK4089` (`WINMM.dll` discarded by `/OPT:REF`). **Zero `LNK2019` / `LNK2001` / `LNK4044` / `LNK4099` warnings.**
- **Output artifacts:**
  - `colink6b.exe`: **`215,552` bytes** · MD5 `8521da6ce286b76e5dc728b8320ebd1f` · SHA-256 `0594883179601af6878adef5ab303a3e868aa3537ae0e9fdf1082783c145bae6`
  - `colink6b.map`: **`288,611` bytes** · MD5 `49e24e066ef25932a120fd1dd6546ea9`
  - `joint_host.obj`: **`200,515` bytes** · MD5 `64fc19687d5bb565b700d238d42ab206`
  - `resign_char_bridge.obj`: **`442` bytes** · MD5 `f9e68f39e06fe7f6bdeaad776e881739`

---

## 3. Headless Wine Smoke Test Results (`WINE_EXIT=0`, 78/78 PASS)

Command:
```bash
env -u DISPLAY -u WAYLAND_DISPLAY -u WINEARCH \
  WINEPREFIX=$HOME/.local/share/openimp2/wineprefix WINEDEBUG=-all \
  WINEDLLOVERRIDES='mscoree=;mshtml=;winmenubuilder.exe=d;winedbg.exe=d' \
  wine /mnt/c/Temp/openimp2/build/colink6b/colink6b.exe
```

- **Exit code:** **`0`** (`failures=0`, `passed=78`, `cppBreak=0`, `cBreak=2` from intentional `LookupClassID`/`RegisterClassID` negative checks).
- **stderr:** completely empty (zero errors, zero modal UI, zero hangs).

**Exact stdout:**
```text
======================================================================
OpenIMP2 Co-link Experiment 6B — 11-TU Spine Joint Executable Smoke Test
======================================================================
[INIT] AfxWinInit=1 gResMgr=00435E98 gX759890=00435E98 gSimMgr=00000000 gApplication=00435FA0
  [PASS] MFC AfxWinInit succeeded
  [PASS] Joint-host root pointers initialized (gResMgr == gX759890)

[CHAIN 1] Root & Command: mcapp + mcappcommand + mainfrm
  [PASS] TObject::GetRuntimeClass() -> mcapp.obj classTObject (size=4)
  [PASS] McAppStream classTCountingStream -> classTStream -> bridged const classTObject intact
  [PASS] TObject::Serialize(store) traversed mcapp.obj -> McAppStream.obj::TFileStream cleanly
  [PASS] TNewGameCommand::GetRuntimeClass() == size 0x18 (UAmbit.obj -> command.obj)
  [PASS] TCommand::Process() dispatched virtually to TCommandHandler::PerformCommand (command.obj)
  [PASS] TNewGameCommand::DoIt() -> StartNewGame (UAmbit.obj)
  [PASS] CMainFrame::CreateObject() constructed CMainFrame (MainFrm.obj)
  [PASS] CMainFrame::GetRuntimeClass() == classCMainFrame (size=212, MainFrm.obj)
  [PASS] CMainFrame fields initialized by MainFrm.obj ctor (fc4_=0x1000000, fd0_=1)
  [PASS] RegisterAmbitClass() registered Win32 class and returned "AmbitCadreEgout" (MainFrm.obj)
  [PASS] CMainFrame::SetBackgroundFillColor() cleared fbc_ cleanly (MainFrm.obj)
  [PASS] TGetOnTheScreenCommand inherits real TCommand runtime class (MainFrm.obj + command.obj)
  [PASS] Heap TGetOnTheScreenCommand::Free() resolved to command.obj::TCommand::Free
  [PASS] CMainFrame::~CMainFrame() destroyed cleanly (MainFrm.obj)

[CHAIN 2] Streams: mcappstream (TCountingStream + THandleStream + TFileStream + TFile)
  [PASS] TCountingStream initial pos=0 size=0 AtEnd=1 (McAppStream.obj)
  [PASS] TCountingStream counted WriteLong+Integer+Byte+WordAlign+String -> 21 B
  [PASS] TCountingStream::SetPosition(4) -> AtEnd()==0
  [PASS] TCountingStream::SetPosition(999) clamped to size 21
  [PASS] GlobalAlloc(GPTR, 256) for THandleStream
  [PASS] THandleStream::IHandleStream sets size=256 pos=0
  [PASS] THandleStream::SetPosition(0) clears AtEnd()
  [PASS] THandleStream round-trip primitives (bool/byte/high-byte char/short/long) matched
  [PASS] THandleStream round-trip geometry+ID (Point/VPoint/Rect/VRect/RGBColor/IDType) matched
  [PASS] THandleStream round-trip strings (char* + CString) & WordAlign (pos==82 < size==256 -> AtEnd==0) matched
  [PASS] THandleStream::SetPosition(256)==size -> AtEnd()==1
  [PASS] TStream::WriteValidityCheck() wrote 20-byte SHA-1 digest
  [PASS] TStream::WasValidData() read 4-byte check when gLoadVersion==-1 (< 0x4b)
  [PASS] TStream::WasValidData() read 20-byte SHA-1 check when gLoadVersion==0x61 (>= 0x4b)
  [PASS] THandleStream::Free() + GlobalFree completed cleanly
  [PASS] TFileStream wrote 58 bytes via CArchive -> flushed to CFile on Close (McAppStream.obj)
  [PASS] TFileStream::GetSize()==58 from real CFile on disk (McAppStream.obj)
  [PASS] TFileStream round-trip binary ints + SetPosition(0) seek matched
  [PASS] TFileStream round-trip char* + CArchive CString matched
  [PASS] TFileStream::WasValidData() C2 bridge -> TStream::WasValidData() read 20-byte SHA-1 digest
  [PASS] TFileStream::SetPosition(0) + ReadLong() == 0x414d4249 on fresh CArchive
  [PASS] TStream::LookupClassID + RegisterClassID invoked extern "C" _Break (McAppStream.obj)
  [PASS] mcapp.obj::Break() -> SwapErrorCode + FormatError executed cleanly

[CHAIN 3] Spine Managers & Document: uassetmgr + uambit
  [PASS] TAssetMgr::CreateObject() constructed TAssetMgr (UAssetMgr.obj)
  [PASS] TAssetMgr::GetRuntimeClass() == classTAssetMgr (size=104, base=mcapp.obj classTObject)
  [PASS] TAssetMgr ctor initialized 14 strings from gRsrcDir and fields (UAssetMgr.obj)
  [PASS] TAssetMgr::IAssetMgr opened 3 resource files via OpenRsrcFile (UAssetMgr.obj)
  [PASS] TAssetMgr::IAssetMgr -> TSimMgr::GetString(slot 33) populated gWorkspacePath
  [PASS] TAssetMgr::OpenAdHocSoundRsrcFile stored handle/args (UAssetMgr.obj)
  [PASS] TAssetMgr::CloseRsrcFile + CloseAdHocSoundRsrcFile -> CloseRsrcHelper (UAssetMgr.obj)
  [PASS] TAssetMgr virtual slots 10..13 linked safely
  [PASS] TAssetMgr::~TAssetMgr() destroyed cleanly (UAssetMgr.obj)
  [PASS] UAmbit.obj console helpers linked and returned expected values
  [PASS] TAmbitApplication::CreateObject() constructed size=0x54 (UAmbit.obj)
  [PASS] TAmbitApplication::IAmbitApplication() constructed all 8 managers incl. real TAssetMgr (UAmbit.obj + UAssetMgr.obj)
  [PASS] gAssetMgr created by UAmbit.obj is real UAssetMgr.obj TAssetMgr (size=104)
  [PASS] Allocated scratch MapEntry[0x1950] for TAmbitFileBasedDocument::DoWrite
  [PASS] Opened scratch savegame file for TAmbitFileBasedDocument::DoWrite
  [PASS] TAmbitFileBasedDocument::DoWrite wrote exact 6584-B savegame (UAmbit.obj -> McAppStream.obj)
  [PASS] Re-opened savegame file for TAmbitFileBasedDocument::DoRead
  [PASS] TAmbitFileBasedDocument::DoRead round-tripped header+payload via UAmbit.obj -> McAppStream.obj
  [PASS] TAmbitApplication::WriteTo wrote 4-byte language field (UAmbit.obj -> McAppStream.obj)
  [PASS] TAmbitApplication::ReadFrom restored field50_==0x00656e75 (UAmbit.obj -> McAppStream.obj)
  [PASS] TAmbitApplication::PostNewGameCommand -> TCommand::ICommand + PostCommand (UAmbit.obj + command.obj)
  [PASS] TAmbitApplication::Free() tore down managers cleanly (UAmbit.obj)

[CHAIN 4] Graphics, Resources & Dialogs: cdib + dibpalette + resourcemgr + splitdialog + siouxdialog
  [PASS] CDib(16x12, 8bpp) constructed cleanly (CDib.obj)
  [PASS] CDib::GetDimensions==(16,12), numColors==256, StorageWidth==16, PixelPitch()==-16 (top-down DIB) (CDib.obj)
  [PASS] CDib::LoadResource(missing) returns 0 headless-safely (CDib.obj)
  [PASS] CDib::CreateSection(NULL) allocated pixel buffer (CDib.obj)
  [PASS] CDib::GetPixelAddress(5,7) points to written pixel 0x3C (CDib.obj)
  [PASS] CDibPalette::Create(dib8) built 256-entry GDI palette (DibPalette.obj + CDib.obj)
  [PASS] CResourceMgr::Format("colink6b-[1]-[2]", ...) == "colink6b-spine-11" (ResourceMgr.obj)
  [PASS] CResourceMgr::GetDib(9999) cache miss -> NULL (ResourceMgr.obj)
  [PASS] UAmbit.obj::GetIndString -> ResourceMgr.obj::GetIndString -> CResourceMgr::GetString executed cleanly
  [PASS] CResourceMgr::GetPlaceholderDib(888,8x8,0) -> CDib::CDib + CreateSection (ResourceMgr.obj + CDib.obj)
  [PASS] CDib::FlipVertically() swapped top and bottom scanlines (CDib.obj)
  [PASS] CDib::Empty() released memory cleanly (CDib.obj)
  [PASS] CDib::~CDib() destroyed cleanly (CDib.obj)
  [PASS] CSplitDialog::Preheat/DoModal/WashUp executed headless-safely (SplitDialog.obj)
  [PASS] CSplitDialog destroyed cleanly
  [PASS] CSiouxDialog(NULL) constructed with exact 0x9c-B layout & vtable (SiouxDialog.obj)
  [PASS] CSiouxDialog::~CSiouxDialog() destroyed cleanly (zero C3 faults)

======================================================================
COLINK6B SMOKE TEST COMPLETE: 11 TUs linked; passed=78 failures=0 cppBreak=0 cBreak=2
STATUS: PASS
======================================================================
```

---

## 4. Cross-TU Resolution & Stub Collapse Accounting vs the 11 Canonical Hosts

### 4.1 Cross-TU Peer Resolutions (36 unique symbols, 68 cross-TU import edges)
Linking the 11 canonical `.obj`s together directly resolved **36 unique symbols** (**68 cross-TU import edges**, plus 25 intra-TU COMDAT self-refs) with **zero host stubs** — eliminating **55 exact stub definitions** across the individual canonical `host.obj` files:

| Provider `.obj` (kind) | Unique Syms | Cross-TU Edges | Consumers & Resolved Symbols |
|---|---:|---:|---|
| `mcapp.obj` (strong + comdat) | 9 | 33 | `uassetmgr` (`classTObject@@A`), `uambit` (`classTFileBasedDocument@@B`); 7 COMDATs: `Break` (×4: `cdib`, `mainfrm`, `resourcemgr`, `uambit`), `TObject::{GetRuntimeClass,Serialize,WriteTo,ReadFrom}` (×17), `??_GCObject` (×8), `??_GTObject` (×2) |
| `mcappcommand` (`command.obj`) | 6 | 8 | `mainfrm` (`??0TCommand`, `Free`, `GetRuntimeClass`), `uambit` (`??0TCommand`, `Free`, `ICommand`, `Process`, `classTCommand@@B`) |
| `mcappstream` (`McAppStream.obj`) | 2 | 4 | `mcapp`, `uambit` (`??0TFileStream`, `IFileStream`) |
| `uambit` (`UAmbit.obj`, strong) | 3 | 5 | `mcappstream` (`gLoadVersion`), `cdib`/`mainfrm`/`uassetmgr` (`gSimMgr`), `mainfrm` (`gViewMgr`) |
| `cdib` (`CDib.obj`) | 6 | 6 | `resourcemgr` (`??0CDib`, `??0CDib(CSize,int)`, `AttachMemory`, `CreateSection`, `Preload`), `dibpalette` (`??_GCGdiObject`) |
| `dibpalette` (`DibPalette.obj`) | 3 | 4 | `resourcemgr` (`??0CDibPalette`, `Create`), `cdib` & `mainfrm` (`SelectThyself`) |
| `resourcemgr` (`ResourceMgr.obj`) | 2 | 3 | `cdib`, `mainfrm` (`GamePalette`), `uambit` (`GetIndString(CStr255&,int,int)`) |
| `splitdialog` (`SplitDialog.obj`) | 3 | 3 | `mainfrm` (`Preheat`, `DoModal`, `WashUp`) |
| `uassetmgr` (`UAssetMgr.obj`) | 1 | 1 | `uambit` (`??0TAssetMgr`) |
| `mainfrm` (`MainFrm.obj`) | 1 | 1 | `mcappcommand` (`?DoIt@TCommand@@UAEXXZ`) |
| **Total** | **36** | **68** | **55 per-module `host.obj` stub defs eliminated outright** |

*(Plus **2** direct C-level/cross-TU bridges exposed only at runtime or by `joint_host`: `TObject::Serialize` in `mcapp.obj` dynamically invokes `McAppStream.obj::TFileStream::{??0TFileStream, IFileStream}`; `UAmbit.obj::TAmbitFileBasedDocument::{DoWrite,DoRead}` invokes `McAppStream.obj::TFileStream` + `joint_host`'s C2 bridge `TFileStream::{WasValidData, WriteValidityCheck}` -> `TStream::{WasValidData, WriteValidityCheck}`.)*

### 4.2 Stub Collapse Accounting vs the 11 Separate Canonical `host.cpp`s

Across all 540 unique external symbols imported by the 11 canonical `.obj`s:
- **61** are satisfied inside the 11 canonical `.obj`s (**36** cross-TU across 68 edges + **25** intra-TU COMDATs).
- **261** are standard Win32 / CRT / MFC (`nafxcw.lib`, `gdi32.lib`, `user32.lib`, `kernel32.lib`, `winmm.lib`, `libcmt.lib`) imports.
- **218** are non-system game externals (**180** functions/methods/ctors + **38** data items: **5** `CRuntimeClass` records + **33** globals).

| Category | 11 Canonical `host.obj`s | Joint Host (`colink6b.exe`) | Collapse | Notes |
|---|---:|---:|---:|---|
| **Peer-satisfied stubs** (eliminated completely) | **55** stub defs (covering 36 unique cross-TU syms / 68 edges) | **0** | **100% eliminated** | Resolved directly by `mcapp`, `mcappcommand`, `mcappstream`, `mainfrm`, `uassetmgr`, `uambit`, `cdib`, `dibpalette`, `resourcemgr`, `splitdialog`. |
| **Required non-system externals** (functions + data/RTTI) | **261** exact stub defs across 11 `host.obj`s (**259** import edges; **36** symbols duplicated in ≥2 hosts = **85 → 36** unique, saving 49 duplicate stubs; **479** funcs + **56** data = **535** total game-level host defs incl. unpruned vtable fillers & aliases) | **218** unique required defs (**217** in `joint_host.obj` + **1** in `resign_char_bridge.obj`: **180** funcs + **5** `CRuntimeClass` + **33** globals) | **261 → 218** exact required stubs (**−16.5%**; **535 → 218** = **−59.3%** total game-level host defs; **11 hosts → 1 joint host** + 6-line `ResignTarget` ABI bridge) | **138 of the 218** required externals (**133** funcs + **5** `CRuntimeClass`: `TView` 71, `TEventHandler` 31, `TControl` 9, `TStaticText` 7, `TApplication` 7, `TObject` 4, `TFileStream` 2, `TEvent`/`TCommandHandler`/`GetMcFont`/`CWMgrIterator`) belong to future `mcappui.obj` — once `mcappui.obj` joins (Stage 6B-ii), **only 80 non-UI stubs remain**! |
| **Unified same-VA global aliases** | Separate host globals: `gResMgr` + `gX759890` (`0x759890`), `gMFCGameApplication` + `gAmbitApplication` (`0x75988c`), `gApplication` + `gGameApplication` (`0x759c64`/`0x759888`) | Unified cleanly to shared backing objects (`gResMgr == gX759890`, `gMFCGameApplication == gAmbitApplication`) | 33 globals unified in one TU | Verified live in smoke test (`gResMgr == gX759890`). |
| **Canonical `.obj` strong `.bss` collisions** | 8 G-value globals duplicated across `mcapp`, `command`, `UAmbit`, `SplitDialog` | 18 `LNK2005`/`LNK4006` (cured under `/FORCE:MULTIPLE`; `gvalue_globals.h` staged in scratch for canonical rollout) | 0 strong collisions outside G-family | `mcapp.obj` keeps all 8 unified G-value globals; all `_$E` thunks initialize the single shared instances. |

*(Per-class breakdown of the 218 required non-system externals: `TView` 71, `<globals>` 61 [incl. 33 globals + 5 `CRuntimeClass` + ctors/helpers], `TEventHandler` 31, `TControl` 9, `TApplication` 7, `TAssetMgr` 7, `TStaticText` 7, `TObject` 4, `TSimMgr` 4, `CAmbitApplication` 3, `CWMgrIterator` 3, `TCountry` 2, `TFileStream` 2, `<C>` 1 [`_Break`], `TAmbitApplication` 1, `TCommandHandler` 1, `TEvent` 1, `TLanguageMgr` 1, `TMacViewMgr` 1, `TViewMgr` 1.)*

---

## 5. Verification of All Experiment 5 Stage 6B Prerequisites (COFF + Live Runtime Proof)

Every Stage 6B prerequisite predicted by `exp5-scaffolding-census.md` was explicitly tested against the 11 canonical `.obj`s, plus **3 additional cross-TU findings** discovered live during linking and execution:

| # | Prerequisite / Finding | Observed in 11 Canonical `.obj`s? | Exact Linker Diagnostic / Runtime Evidence | Zero-Edit Stage 6B Handling | Exact Permanent Canonical Header Fix |
|---|---|---|---|---|---|
| **1** | **`mcapp.obj` `ABUTextStyle@@` (`struct`) vs `ABVTextStyle@@` (`class`)** (`exp5` §1.6 #6) | **Confirmed latent (0 clash inside Stage 6B; hard `LNK2019` once `mcappui.obj` joins).** None of the other 10 Stage 6B `.obj`s defines or imports `TextStyle` symbols; `mcapp.obj` is the sole TU importing `?GetMcFont@@YAPAVCFont@@ABUTextStyle@@@Z` and `?InstallTextStyle@TControl@@UAEXABUTextStyle@@D@Z` (and defines `ITEView`/`SetOneStyle` with `ABUTextStyle@@`). | 0 `LNK2019` inside Stage 6B; **will emit 2× `LNK2019`** against `mcappui.obj`'s `ABVTextStyle@@` symbols until fixed. | `joint_host.cpp` declares `struct TextStyle` (`ABU`) to satisfy `mcapp.obj`. | Extract canonical `mactypes.h` using **`class TextStyle`** (`ABV`, matching `mcappui.obj` & 30 consumers), switch `mcapp/src/decls.h:25` from `struct TextStyle` → `class TextStyle`, and re-verify `mcapp` `55/55`. |
| **2** | **`mcappstream` `classTObject` const-flavor (`@@B` vs `@@A` in `mcapp.obj`)** (`exp5` §2.3 C5-cv) | **CONFIRMED LIVE `LNK2001`/`LNK2019`!** `mcapp.obj` strongly defines ONLY non-const `?classTObject@TObject@@2UCRuntimeClass@@A` (`DECLARE_SERIAL`, `.data`, schema `1`). `uassetmgr.obj` imports `@@A` (resolved by `mcapp.obj`!). **`McAppStream.obj` imports const `?classTObject@TObject@@2UCRuntimeClass@@B`** (`DECLARE_DYNAMIC`, schema `0xFFFF`) for `classTStream.m_pBaseClass` → **`LNK2001`** without bridge! | `McAppStream.obj : error LNK2001: unresolved external symbol "const struct CRuntimeClass TObject::classTObject" (?classTObject@TObject@@2UCRuntimeClass@@B)` (confirmed in first diagnostic link). | `joint_host.cpp` defines const `?classTObject@TObject@@2UCRuntimeClass@@B` (satisfies `McAppStream.obj`, zero conflict with `mcapp.obj`'s `@@A`!). Verified live at runtime: `TCountingStream → classTStream (0x4278e0) → bridged const classTObject@@B (0x426488)`. | Switch `mcappstream/src/mcappstream_decls.h:62` from `DECLARE_DYNAMIC(TObject)` → canonical `#include "tobject.h"` (`DECLARE_SERIAL(TObject)`), so `McAppStream.obj` imports `@@A` directly from `mcapp.obj` (and re-verify `80/88`). Same for `usimmgr` (`DECLARE_DYNCREATE` → `tobject.h`). |
| **3** | **`uassetmgr` `CStr255` (`260 B` vs `4 B`)** (`exp5` §1.6 #5) | **Verified harmless at COFF level in Stage 6B, latent C3 ABI bomb for any direct caller!** `UAssetMgr.obj` ONLY references `CStr255` by `const CStr255 &` in its undefined virtual `?OpenMovie@TAssetMgr@@UAEXABVCStr255@@PAVTMovieView@@F@Z` (which passes a pointer/register, never allocating or dereferencing `sizeof(CStr255)`). All 3 `CStr255` by-value/by-ref cross-TU calls in Stage 6B (`uambit` ↔ `resourcemgr`, `mcapp` ↔ `uambit`) use the true `4 B` `: public CString` layout! | 0 `LNK2019`; `uambit.obj::GetIndString(int,int)` → `ResourceMgr.obj::GetIndString(CStr255&,int,int)` → `CResourceMgr::GetString` ran cleanly in Wine (`sizeof(CStr255) == 4`). | `joint_host.cpp` uses canonical 4-B `CStr255` (`typedef char assert_sizeof_CStr255[sizeof(CStr255)==4?1:-1]`) and `TSimMgr::GetString` slot 33 bridges both `CStr255&` (`uambit.obj`) and `CString&` (`UAssetMgr.obj`). | Fix `uassetmgr/src/decls.h:32`: remove `char text[256];` (1-line edit to canonical `cstr255.h`, re-verify `9/9`). |
| **4** | **`mainfrm` `TSimMgr` base mismatch (`: CObject` vs `: TObject`)** (`exp5` §1.6 #10) | **No COFF clash in Stage 6B (latent layout/vtable hazard).** `MainFrm.obj` only accesses `gSimMgr->GetPlayerCountry()` and `[gSimMgr + 6]` (`f06_`) — neither touches `TSimMgr`'s vtable nor imports any `TSimMgr` `TObject`-dependent symbol. `uambit.obj` and `UAssetMgr.obj` both derive `TSimMgr : public TObject` (`0x168`, slot 33 = `GetString` at `+0x84`). | 0 `LNK2019`; `joint_host.cpp` models the full target `0x168` `TSimMgr : public TObject` (`assert_sizeof_TSimMgr == 0x168`), serving `mainfrm`, `uambit`, `uassetmgr`, and `cdib` (`+0x68 m_colorDepth`) simultaneously! | Single unified `0x168`-B `TSimMgr : public TObject` in `joint_host.cpp` satisfies all 4 consumers cleanly. | Re-base `mainfrm/src/decls.h:59` from `class TSimMgr : public CObject` → canonical `tsimmgr.h` (`: public TObject`, `0x168`, re-verify `29/33`). |
| **5** | **`mcapp` `TStream`/`TFileStream` (12 slots) vs `mcappstream` (49/50 slots)** (`exp5` §1.4) | **Verified clean for construction/method calls, PLUS live C2 finding on `TFileStream`!** `mcapp.obj` owns `TFile` (`0x08`, `archive_@+0x04`) and `TObject::Serialize`, constructing stack `TFileStream` (`0x68`, `file_@+0x64`) via `McAppStream.obj::??0TFileStream` (which installs McAppStream's full 49-slot `??_7TFileStream@@6B@`) and calling `IFileStream(&file)` — works seamlessly at runtime! **NEW C2 finding:** `UAmbit.obj` calls `TFileStream::WasValidData()` and `TFileStream::WriteValidityCheck()` directly (`?WasValidData@TFileStream@@QAE_NXZ`, `?WriteValidityCheck@TFileStream@@QAEXXZ`), whereas `McAppStream.obj` defines them ONLY on `TStream` (`?WasValidData@TStream@@QAE_NXZ`, `?WriteValidityCheck@TStream@@QAEXXZ`) → **2× `LNK2019`** without bridge! Also **VC5 overload-hiding note:** declaring `TFileStream::WriteString(const CString&)` hides `TStream::WriteString(char*)` unless qualified (`TStream::WriteString`) or `using`! | 2× `LNK2001` on `TFileStream::{WasValidData, WriteValidityCheck}` if omitted; verified live: `mcapp.obj::TObject::Serialize` + `UAmbit.obj::TAmbitFileBasedDocument::{DoWrite,DoRead}` both executed end-to-end through `McAppStream.obj::TFileStream`! | `joint_host.cpp` forwards `TFileStream::WasValidData()` → `TStream::WasValidData()` and `TFileStream::WriteValidityCheck()` → `TStream::WriteValidityCheck()`. | In canonical `tstream.h`, either define `TFileStream::{WasValidData, WriteValidityCheck}` in `McAppStream.cpp` (or keep them inline in `tstream.h` forwarding to `TStream::...`) and match `uambit`'s declaration; upgrade `mcapp`'s 12-slot `TStream`/`TFileStream` to canonical `tstream.h` (re-verify `55/55`). |
| **6** | **NEW Stage 6B discovery: `TEventHandler::ResignTarget()` return-type split (`mcapp` `void` vs `uambit` `char`)** (`exp5` §1.6 #7) | **CONFIRMED LIVE `LNK2001` in Stage 6B (earlier than expected — does NOT even need `mcappui.obj` to trigger!).** `mcapp.obj`'s `??_7TTEView` & `??_7TDialogView` slot 32 import `?ResignTarget@TEventHandler@@UAEXXZ` (`void`), while `UAmbit.obj`'s `??_7TAmbitApplication` slot 32 imports `?ResignTarget@TEventHandler@@UAEDXZ` (`char`)! Because VC5 SP3 lacks `/ALTERNATENAME` and C++ forbids overloading on return type alone in one class, **a single C++ TU cannot emit both mangled names**. | `LNK2001` on whichever flavor is omitted (`UAmbit.obj` `UAEDXZ` or `mcapp.obj` `UAEXXZ`). | 6-line companion scratch TU `resign_char_bridge.cpp` (`442 B`) emits COMDAT `?ResignTarget@TEventHandler@@UAEDXZ` alongside `joint_host.obj`'s `UAEXXZ`. Both share identical x86 `__thiscall` ABI (`ecx=this`, `ret`). | Reconcile `mcapp`, `mcappcommand`, and `uanimator` to canonical `teventhandler.h` (`virtual char ResignTarget();`, matching `mcappui.obj` & 30 consumers — already proven 0-cost on `mcappcommand` in `exp3`). |
| **7** | **NEW Stage 6B discovery: `Break` linkage split (`mcapp.obj` C++ `?Break@@YAXPBDH@Z` vs `McAppStream.obj` `extern "C"` `_Break`)** | **CONFIRMED LIVE!** `mcapp.obj` defines C++ mangled `?Break@@YAXPBDH@Z` (which satisfies `cdib`, `mainfrm`, `resourcemgr`, `uambit` — 4 peer edges!), while `McAppStream.obj` imports unmangled C symbol `_Break` (`extern "C" void Break(const char*, long)`). | `McAppStream.obj : error LNK2001: unresolved external symbol _Break` without bridge. | `joint_host.cpp` defines `extern "C" void Break(const char *, long)` alongside `mcapp.obj`'s C++ `Break`. Both ran live in Wine (`cBreak=2`, `FormatError` invoked via `mcapp.obj::Break`). | Switch `mcappstream/src/mcappstream_decls.h:228` from `extern "C" void Break(...)` → C++ `void Break(const char *, int);` (matching `mcapp.obj` & corpus). |
| **8** | **NEW Stage 6B discovery: `TCommand::DoIt` dual COMDAT (`MainFrm.obj` vs `command.obj`) & `TFileStream` `GlobalReAlloc(..., 0)` flag** | `MainFrm.obj` emits inline `SELECT_ANY` COMDAT `?DoIt@TCommand@@UAEXXZ` (which resolves `command.obj`'s import), and `joint_host.obj` emits a matching COMDAT (causing 1 of the 2 non-G `LNK2005`/`LNK4006`s). Also noted during live Wine execution: `THandleStream::SetSize` calls `GlobalReAlloc(handle_, size, 0)` (without `GMEM_MOVEABLE`), so `THandleStream` requires a fixed `GPTR` (or pre-sized) `HGLOBAL` when growing/reallocating. | 1 `LNK2005`/`LNK4006` on `?DoIt@TCommand@@UAEXXZ`; verified live with `GlobalAlloc(GPTR, 256)` and `GPTR, 0x4000`. | `joint_host.cpp` provides `TCommand::DoIt()`; smoke test uses `GPTR` for `THandleStream`. | Document `MainFrm.obj`'s `TCommand::DoIt()` inline emission (matches target's empty `ret` at `0x498fc0`; harmless under canonical `tcommand.h` which already declares `virtual ~TCommand() {}` / virtual `DoIt()`). |

---

## 6. Confirmation That Canonical Module Trees Were Untouched

Verified directly by `verify_stats.py` and mtime/MD5 audit across all 11 canonical module directories, canonical evidence, tools, ledger scripts, and docs (zero git commands executed per project policy):

- **All 11 canonical `.obj` files in `.local/m5/modules/<mod>/build-a/`** match their pre-run MD5 hashes and staged copies in `/mnt/c/Temp/openimp2/build/colink6b/` **11/11** (`mcapp`, `command`, `McAppStream`, `MainFrm`, `UAssetMgr`, `UAmbit`, `CDib`, `DibPalette`, `ResourceMgr`, `SplitDialog`, `SiouxDialog`).
- **Latest file mtime inside all 11 canonical module directories** (unchanged from pre-run baseline):
  - `mcapp`: `2026-12-27 11:25:25` (`members.json`)
  - `mcappcommand`: `2027-01-01 21:57:10` (`build-b/link.log`)
  - `mcappstream`: `2027-01-02 10:24:25` (`RESULT.md`)
  - `mainfrm`: `2027-01-02 09:27:11` (`RESULT.md`)
  - `uassetmgr`: `2027-01-01 23:00:38` (`RESULT.md`)
  - `uambit`: `2027-01-01 21:57:28` (`build-b/link.log`)
  - `cdib`: `2027-01-02 09:28:57` (`RESULT.md`)
  - `dibpalette`: `2026-12-28 19:34:47` (`RESULT.md`)
  - `resourcemgr`: `2026-12-29 12:27:23` (`RESULT.md`)
  - `splitdialog`: `2026-12-28 14:11:07` (`members.json`)
  - `siouxdialog`: `2026-12-28 17:23:42` (`RESULT.md`)
- **Canonical evidence for all 11 modules (`.local/evidence/modules/{mcapp,mcappcommand,mcas,mainfrm,uassetmgr,uamb,cdib,dibpalette,resm,splitdialog,siouxdialog}-*.json`), `tools/`, `README.md`, `.local/SESSION.md`, `.local/m5/ledger_build.py`, `.local/m5/rt_inventory.py`:** **untouched** (zero files written or modified).
- **Only permanent file written in the repository:** `.local/evidence/colink/exp6b-11tu-spine-link.md` (this report).
- **All scratch/build artifacts strictly isolated in:** `/tmp/opencode/colink6b/` and `/mnt/c/Temp/openimp2/build/colink6b/`.
