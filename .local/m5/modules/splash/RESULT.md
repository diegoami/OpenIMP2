# Splash.obj module result (private)

Complete: all 21 code members (13 map-named functions plus 8 unlisted compiler static
initializer functions) match the pinned image outside relocation sites in the object
(21/21 `exact_outside_relocations`, 1,048/1,048 unmasked bytes equal, 484 relocation
bytes / 121 sites, 0 missing; 0 raw exact because every function has at least one
relocation). All 6 file-backed data rows match outside relocation masks (142/142 unmasked
bytes equal); 3 are raw exact (the 22-byte source-file string, the 12-byte short
`Splash.rsrc` string, and the 24-byte local double constant pool), while the 8-byte
message map and 192-byte/48-slot vtable are entirely relocation-marked pointer dwords.
Both clean builds agree apart from COFF/PE/map timestamps (and linker `.ilk` state).

## Files

Module tree (`.local/m5/modules/splash/`):
- `src/decls.h` — private declarations for the G* file-scope object types
  (`GPoint`, `GRect`, `GBytes`, `GFlag`, `GPeriod`, `GTicks`), the resource/free-function
  declarations (`CDib`, `CResourceMgr`, `gResMgr`, `OpenResFile`, `CloseResFile`,
  `GetDataPathString`, `Break`, `gWaitCursor`, two quiet switches), and `CSplashWnd`.
- `src/Splash.cpp` — candidate definitions of the eight dynamic initializers (implicit
  from file-scope G* objects), the three BSS class-static/global objects, the two
  never-written quiet switches, and the 13 `CSplashWnd` functions.
- `src/host.cpp` — link stand-ins for `CDib::GetDimensions/Draw`,
  `CResourceMgr::GetDib/Release`, `OpenResFile/CloseResFile`, `GetDataPathString`,
  `Break`, `gResMgr`, plus a small `main` calling the public entry points; no candidate
  code.
- `compile.sh`, `build.sh` — isolated `D:\spl` staging, `D:\spl\tmp` temp, VC 5.0 SP3
  flags `/nologo /W3 /GX /MT /c /O2 /Ob2` (no `/Oa`) and link line
  `nafxcw.lib winmm.lib user32.lib gdi32.lib comdlg32.lib winspool.lib advapi32.lib
  shell32.lib comctl32.lib ole32.lib`.
- `members.py`, `members.json` — 27-row member table (8 code initializers + 13 named
  functions + 6 data rows).
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`Splash.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `splash-a.json`, `splash-a-public.json`, `reports-splash-a/` (27 linked reports)
- `splash-b.json`, `splash-b-public.json`, `reports-splash-b/` (27 linked reports)
- `input_audit_splash_private.json`, `input_audit_splash_public.json`

## Placement verification

`units.py Splash.obj` reports code 14 symbols (12 publics + 2 COMDAT, i.e. 13 unique
addresses because `??_E` aliases `??_G`), data 8 symbols, shift `0x4c10` with support 9,
alternative shift votes `0x3f10:8` and `0x7590:8`, apparent image span
`0x4b59c0..0x4b6098` (1,752 B), listed 12 on symbols 9, bodies 1,304 B. That span/vote is
partial: the 13 real map functions run `0x4b59c0..0x4b60f6`, and 8 unlisted initializer
functions precede the constructor at `0x4b5860..0x4b599e`.

- Map code order and target shifts (all 14 map code rows preserved; `??_E` shares the
  `??_G` entry at `0x4b59f0`):
  - `??0CSplashWnd` … `?Create` (9 unique entries) land at `+0x4c10`:
    `0x4b59c0` ctor, `0x4b59f0` `??_G`, `0x4b5a20` dtor, `0x4b5aa0` `GetMessageMap`,
    `0x4b5ac0` `EnableSplashScreen`, `0x4b5ae0` `ShowSplashScreen`, `0x4b5bf0`
    `PreTranslateAppMessage`, `0x4b5c90` `Create`.
  - `?HideSplashScreen` … `?OnTimer` (5 unique entries) land at `+0x4ca0`:
    `0x4b5e60` Hide, `0x4b5eb0` PostNcDestroy, `0x4b5f30` OnCreate, `0x4b6020` OnPaint,
    `0x4b60c0` OnTimer. The extra `0x90` bytes are the target `Create` slot size
    (`0x4b5c90..0x4b5e60` = 0x1d0) versus the earlier map build's slot (0x140). Because
    `units.py` applies one shift, `OnTimer` (`0x4b60c0`) is misfiled inside `OnPaint` and
    its 54 bytes are not in the reported 1,304 B body total.
  - Unlisted initializers: `0x4b5860` (13), `0x4b5880` (13), `0x4b58a0` (23),
    `0x4b58d0` (23), `0x4b5900` (30), `0x4b5930` (21), `0x4b5960` (21), `0x4b5990` (30)
    — 174 bytes; total code 1,358 + 174 = 1,532 bytes. They are the standard file-scope
    objects `GPoint` x2, `GRect` x2, `GFlag`, `GPeriod` x2, `GTicks`, in that source order,
    located by `from` offsets `-0x160`, `-0x140`, `-0x120`, `-0xf0`, `-0xc0`, `-0x90`,
    `-0x60`, `-0x30` from `??0CSplashWnd@@IAE@XZ` in the host map. Target initializer BSS
    targets: `0x75a4a8/4ac` (gPoint1), `0x75a4d8/4dc` (gPoint2), `0x75a4b0..bc`
    (gRect1), `0x75a4c8..d4` (gRect2), `0x75a4a0` (gFlag), `0x75a528/52c` (gPeriod1),
    `0x75a500/504` (gPeriod2), `0x75a548` (gTicks). The GTicks initializer also references
    the unit's local constant pool at `0x6f6a48` (576.0) and `0x6f6a50` (-1.0).
  - Neighbours: the previous unit's `SoundPlayer` `Die` ends at `0x4b583b` (filler to
    `0x4b5860`); after `OnTimer` ends at `0x4b60f6` filler runs to `0x4b6110`, where the
    next unit `SplitDialog`'s five initializers (`0x4b6110..0x4b61ce`) and first function
    `Preheat` (`0x4b61e0`) begin.
- Map data symbols (8): 5 file-backed plus 3 BSS. Target data shifts:
  - rdata (map `0x6e79b0/0x6e79b8/0x6e7a50` -> target `0x6f69d8/0x6f69e0/0x6f6a78`,
    shift `+0xf028`): `?messageMap` (8 B), `?_messageEntries` (96 B = 3 entries + zero
    terminator), `??_7CSplashWnd@@6B@` (192 B = 48 pointer slots).
  - Local `.rdata` constant pool (no map public symbol; located as `from` messageMap
    `+0x68`): `0x6f6a40..0x6f6a58`, 24 B = doubles `1/64`, `576.0`, `-1.0`; raw exact.
    This is the gap between the message-map entries and the vtable (entries end
    `0x6f6a40`, constants end `0x6f6a58`, 32 B padding to vtable at `0x6f6a78`).
  - strings (data, shift `+0x100a0`): `0x747c20` 22 B `"D:\Epsilon\Splash.cpp\0"`,
    `0x747c3c` 12 B `"Splash.rsrc\0"`. The earlier map's second symbol was the longer
    `Data\Splash.rsrc` literal; the pinned image and compiled candidate use the short
    literal, symbol `??_C@_0M@NOMA@Splash?4rsrc?$AA@`.
  - BSS (not data rows): `c_bShowSplashWnd` target `0x75a4f8` (map `0x74a478`, shift
    `+0x10080`), `c_pSplashWnd` `0x75a54c`, `gWaitCursor` `0x75a550`; plus the two
    never-written switches at `0x75a554` and `0x75a558` read before the two `Break`
    calls in `Create` (lines `0x7a`/`0x81`). The file-scope G* objects are also BSS.
- Vtable/layout checks: target vtable slots resolve to inherited `CWnd` methods except
  slot 0 `CWnd::GetRuntimeClass`, slot 1 scalar deleting destructor (`0x4b59f0`), slot 12
  `GetMessageMap` (`0x4b5aa0`) and slot 43 `PostNcDestroy` (`0x4b5eb0`). Message-map
  entries resolve to `WM_CREATE` -> `OnCreate` (`0x4b5f30`), `WM_PAINT` -> `OnPaint`
  (`0x4b6020`), `WM_TIMER` -> `OnTimer` (`0x4b60c0`); base pointer `CWnd::messageMap`
  (`0x719120`).

## Reconstructed source shapes

- `class CSplashWnd : public CWnd` (no `DECLARE_DYNAMIC`; no runtime-class record),
  object size `0x44` (`CWnd` base `0x3c`, `CDib *dib_` at `+0x3c`,
  `short rsrcFile_` at `+0x40`), 48-slot vtable; protected ctor, public virtual dtor and
  `PostNcDestroy`, public static `EnableSplashScreen`/`ShowSplashScreen`/
  `PreTranslateAppMessage`, protected `Create`/`HideSplashScreen` and afx_msg
  `OnCreate`/`OnPaint`/`OnTimer`; `DECLARE_MESSAGE_MAP()` with
  `ON_WM_CREATE()`, `ON_WM_PAINT()`, `ON_WM_TIMER()`.
- `ShowSplashScreen` checks `c_bShowSplashWnd` and `c_pSplashWnd`, allocates 0x44 bytes
  (`new CSplashWnd`, ctor inlined), calls `Create`, deletes + clears on failure, or calls
  inline `UpdateWindow()` on success.
- `Create` builds `CString(GetDataPathString()) + "Splash.rsrc"`, stores
  `OpenResFile(fileName)` in `rsrcFile_`, loads `gResMgr->GetDib(0x3b6)` into `dib_`,
  reports `Break(SPLASH_FILE, 0x7a/0x81)` behind the two quiet switches, takes
  `dib_->GetDimensions()`, and returns
  `CreateEx(WS_EX_TOPMOST, AfxRegisterWndClass(0, AfxGetApp()->LoadStandardCursor(IDC_ARROW)),
  NULL, WS_POPUP|WS_VISIBLE, 400 - size.cx/2, 300 - size.cy/2, size.cx, size.cy,
  pParentWnd->GetSafeHwnd(), NULL, NULL)`.
- Destructor clears `c_pSplashWnd`, closes `rsrcFile_` with `CloseResFile`, then calls
  `CWnd::~CWnd`. `PostNcDestroy` calls `gResMgr->Release(dib_)`, clears `dib_`, `delete
  this`, clears `c_pSplashWnd`, deletes `gWaitCursor` (inlined `CWaitCursor` destructor)
  and nulls it. `HideSplashScreen` is `DestroyWindow(); AfxGetMainWnd()->UpdateWindow();`
  and is inlined into both `PreTranslateAppMessage` (8 message codes) and `OnTimer`.
- `OnCreate` calls inline `CWnd::OnCreate` (`Default()`), `CenterWindow()`,
  `SetTimer(1, 2500, NULL)`, deletes/creates `gWaitCursor` (`new CWaitCursor`, inlined
  begin-wait), returns 0. `OnPaint` builds `CPaintDC dc(this)`, gets `dib_` dimensions
  and calls `dib_->Draw(&dc, CPoint(0, 0), size)`.
- `decls.h` supplies the G* file-scope object types and external declarations;
  `host.cpp` supplies only link stand-ins and a `main` that references the public entry
  points.

## Member table (27 rows: 21 code + 6 data)

| # | symbol | target entry | size | object outside relocs / unmasked / reloc bytes | linked result |
|---|--------|--------------|------|-----------------------------------------------|---------------|
| 1 | `_$E121` | 0x004b5860 | 13 | yes, 5/5, 8 (2 sites) | 0x00401140 non-exact; first diff 3 |
| 2 | `_$E124` | 0x004b5880 | 13 | yes, 5/5, 8 (2 sites) | 0x00401160 non-exact; first diff 3 |
| 3 | `_$E127` | 0x004b58a0 | 23 | yes, 7/7, 16 (4 sites) | 0x00401180 non-exact; first diff 3 |
| 4 | `_$E130` | 0x004b58d0 | 23 | yes, 7/7, 16 (4 sites) | 0x004011b0 non-exact; first diff 3 |
| 5 | `_$E133` | 0x004b5900 | 30 | yes, 26/26, 4 (1 site) | 0x004011e0 non-exact; first diff 24 |
| 6 | `_$E136` | 0x004b5930 | 21 | yes, 13/13, 8 (2 sites) | 0x00401210 non-exact; first diff 2 |
| 7 | `_$E139` | 0x004b5960 | 21 | yes, 13/13, 8 (2 sites) | 0x00401240 non-exact; first diff 2 |
| 8 | `_$E142` | 0x004b5990 | 30 | yes, 10/10, 20 (5 sites) | 0x00401270 non-exact; first diff 2 |
| 9 | `??0CSplashWnd@@IAE@XZ` | 0x004b59c0 | 24 | yes, 16/16, 8 (2 sites) | 0x004012a0 non-exact; first diff 4 |
| 10 | `??_GCSplashWnd@@UAEPAXI@Z` | 0x004b59f0 | 30 | yes, 22/22, 8 (2 sites) | 0x00401390 non-exact; first diff 4 |
| 11 | `??1CSplashWnd@@UAE@XZ` | 0x004b5a20 | 96 | yes, 64/64, 32 (8 sites) | 0x004013c0 non-exact; first diff 3 |
| 12 | `?GetMessageMap@CSplashWnd@@MBEPBUAFX_MSGMAP@@XZ` | 0x004b5aa0 | 6 | yes, 2/2, 4 (1 site) | 0x00401440 non-exact; first diff 1 |
| 13 | `?EnableSplashScreen@CSplashWnd@@SAXH@Z` | 0x004b5ac0 | 10 | yes, 6/6, 4 (1 site) | 0x00401460 non-exact; first diff 5 |
| 14 | `?ShowSplashScreen@CSplashWnd@@SAXPAVCWnd@@@Z` | 0x004b5ae0 | 204 | yes, 140/140, 64 (16 sites) | 0x00401480 non-exact; first diff 3 |
| 15 | `?PreTranslateAppMessage@CSplashWnd@@SAXPAUtagMSG@@@Z` | 0x004b5bf0 | 123 | yes, 103/103, 20 (5 sites) | 0x004015b0 non-exact; first diff 2 |
| 16 | `?Create@CSplashWnd@@IAEHPAVCWnd@@@Z` | 0x004b5c90 | 363 | yes, 267/267, 96 (24 sites) | 0x00401650 non-exact; first diff 3 |
| 17 | `?HideSplashScreen@CSplashWnd@@IAEXXZ` | 0x004b5e60 | 50 | yes, 34/34, 16 (4 sites) | 0x00401820 non-exact; first diff 6 |
| 18 | `?PostNcDestroy@CSplashWnd@@UAEXXZ` | 0x004b5eb0 | 92 | yes, 60/60, 32 (8 sites) | 0x00401870 non-exact; first diff 5 |
| 19 | `?OnCreate@CSplashWnd@@IAEHPAUtagCREATESTRUCTA@@@Z` | 0x004b5f30 | 186 | yes, 122/122, 64 (16 sites) | 0x004018f0 non-exact; first diff 3 |
| 20 | `?OnPaint@CSplashWnd@@IAEXXZ` | 0x004b6020 | 120 | yes, 88/88, 32 (8 sites) | 0x004019e0 non-exact; first diff 3 |
| 21 | `?OnTimer@CSplashWnd@@IAEXI@Z` | 0x004b60c0 | 54 | yes, 38/38, 16 (4 sites) | 0x00401a80 non-exact; first diff 6 |
| 22 | `?messageMap@CSplashWnd@@1UAFX_MSGMAP@@B` | 0x006f69d8 | 8 | data | 0x0043d000; all 8 B pointer-masked, 0/0 unmasked |
| 23 | `?_messageEntries@CSplashWnd@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f69e0 | 96 | data | 0x0043d008; exact outside relocs, 84/84 unmasked, 12 B (3 pfn slots) masked |
| 24 | `constants 1/64, 576, -1 (GTicks)` | 0x006f6a40 | 24 | data (`from` messageMap +0x68) | 0x0043d068; **raw exact 24/24** |
| 25 | `??_7CSplashWnd@@6B@` | 0x006f6a78 | 192 | data | 0x0043d0a0; all 192 B (48 pointer slots) masked, 0/0 unmasked |
| 26 | `??_C@_0BG@KKBG@D?3?2Epsilon?2Splash?4cpp?$AA@` | 0x00747c20 | 22 | data | 0x00447fc0; **raw exact 22/22** |
| 27 | `??_C@_0M@NOMA@Splash?4rsrc?$AA@` | 0x00747c3c | 12 | data | 0x00447fdc; **raw exact 12/12** |

## Evidence summary (`module_evidence.py --pad 16`)

Both builds produce identical counts; target SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (4,024,320 B).

- Functions (21): object compared 21/21, missing 0, raw exact 0, exact outside
  relocations **21/21**, bytes compared 1,048, bytes equal 1,048, relocation bytes 484
  (121 sites: 8 sites/32 B for the two GPoint initializers, 8 sites/32 B for the two
  GRect initializers, 1 site/4 B GFlag, 4 sites/16 B two GPeriod initializers, 5 sites/20 B
  GTicks, plus 95 sites/380 B in the 13 named functions). Linked compared 21/21, missing 0,
  exact 0, exact_with_padding 0 (all linked bytes contain host address/call relocations).
- Gaps: compared 0, exact 0, exact_bytes 0, layout_differences 0.
- Data (6): objects 6, missing 0, bytes compared 142, bytes equal 142, raw exact 3
  (58 B: 22 B file string, 12 B rsrc string, 24 B constants), exact outside relocations
  4 (messageEntries + constants + two strings), relocation bytes 212 (53 pointer dwords:
  messageMap 2, messageEntries 3, vtable 48). The message map and vtable are 100%
  relocation-marked pointer dwords (0 unmasked bytes compared; the tool reports
  `exact_outside_masks: false` by the same rule as previous modules).
- Identity digest (same both): `08754fe2be5aae845cbf0c38086539e864e63a10df44cf650e860ea796cadcf6`.
  Build-a object `772da5f95670c882a19cc002d2e291fcea683f0cd495643b5ebc2bced377b3d5`,
  image `99887f5149adae5e76c0058a44c81f3c6944d35e98b81a771fea8828ef358b0f`.
  Build-b object `dc9bf031c98cd3b0aa8e9f6be5298324384abc46c926cad0d9bbf19e9e9154bf`,
  image `6a130f9babc1634727c0419e4d0bddc6e799ef4ecbb8021960cb31d1f4a89ef3`.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, tags `spl-a` and `spl-b` 4 seconds apart,
in isolated `D:\spl` staging (`D:\spl\tmp`), into clean output directories and copied to
`build-a/` and `build-b/`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `Splash.obj` | 18,066 | `772da5f95670c882a19cc002d2e291fcea683f0cd495643b5ebc2bced377b3d5` | `dc9bf031c98cd3b0aa8e9f6be5298324384abc46c926cad0d9bbf19e9e9154bf` |
| `host.obj` | 1,912 | `77a43040a6368b5fd334805935bd971ab887f6269260a766bfb285f94bf056ed` | `fd33f4ae884978afd75d910036652e924099a6f06dd7a85defd705e8901dc110` |
| `host.exe` | 337,920 | `99887f5149adae5e76c0058a44c81f3c6944d35e98b81a771fea8828ef358b0f` | `6a130f9babc1634727c0419e4d0bddc6e799ef4ecbb8021960cb31d1f4a89ef3` |
| `host.map` | 297,160 | `2a3be4f1eaab40554b1dc003f54bfc60c68d3d63f8cf6cce4154c5e2c35f1e51` | `eb3b81fb4125159f0c5ac587a49754f52a7044b1ee5072ebd242bc36c885401a` |

Byte comparison: `Splash.obj` and `host.obj` differ only at byte 4 (COFF timestamp);
`host.exe` differs only at byte 184 (PE timestamp); `host.map` differs only at timestamp
text offsets 29, 30, 51; `cl.log`, `cl3.log` and `link.log` are identical. `host.ilk`
also differs because it contains incremental-linker state/timestamps (same size).

## Input audit

`tools/input_audit.py` over `.local/m5/modules/splash/src` with the pinned target
searched for copied bytes/strings: 3 source files, 249 lines, 0 binary inputs, 1
placeholder marker line, 4 empty bodies, 3 constant-return bodies, 0 byte arrays, 0 hex
string literals, 0 number arrays, 0 inline assembly lines, 0 sequences/bytes found in the
reference, 11 string literals (2 in the reference). Per file:

- `src/Splash.cpp`: 134 lines, 0 markers, 0 empty bodies, 0 constant returns, 2 string
  literals both in the reference (`D:\Epsilon\Splash.cpp`, `Splash.rsrc`).
- `src/decls.h`: 83 lines, 0 markers, 1 empty inline body (`GBytes()`), 0 constant
  returns, 0 strings.
- `src/host.cpp`: 32 lines, 1 marker (`placeholders, not compared`), 3 empty link stubs,
  3 constant-return stubs, 9 library-name string literals (none in the reference).

Audit files: `.local/evidence/modules/input_audit_splash_private.json` and
`.local/evidence/modules/input_audit_splash_public.json`.

## Ledger expectation

Expected coverage rows (27 rows: 21 code including eight unlisted initializers + 6 data;
`??_E` alias shares the `??_G` entry; the three BSS public symbols and two private quiet
switches are not file-backed data rows):

```
function 0x004b5860 13   _$E121
function 0x004b5880 13   _$E124
function 0x004b58a0 23   _$E127
function 0x004b58d0 23   _$E130
function 0x004b5900 30   _$E133
function 0x004b5930 21   _$E136
function 0x004b5960 21   _$E139
function 0x004b5990 30   _$E142
function 0x004b59c0 24   ??0CSplashWnd@@IAE@XZ
function 0x004b59f0 30   ??_GCSplashWnd@@UAEPAXI@Z
function 0x004b5a20 96   ??1CSplashWnd@@UAE@XZ
function 0x004b5aa0 6    ?GetMessageMap@CSplashWnd@@MBEPBUAFX_MSGMAP@@XZ
function 0x004b5ac0 10   ?EnableSplashScreen@CSplashWnd@@SAXH@Z
function 0x004b5ae0 204  ?ShowSplashScreen@CSplashWnd@@SAXPAVCWnd@@@Z
function 0x004b5bf0 123  ?PreTranslateAppMessage@CSplashWnd@@SAXPAUtagMSG@@@Z
function 0x004b5c90 363  ?Create@CSplashWnd@@IAEHPAVCWnd@@@Z
function 0x004b5e60 50   ?HideSplashScreen@CSplashWnd@@IAEXXZ
function 0x004b5eb0 92   ?PostNcDestroy@CSplashWnd@@UAEXXZ
function 0x004b5f30 186  ?OnCreate@CSplashWnd@@IAEHPAUtagCREATESTRUCTA@@@Z
function 0x004b6020 120  ?OnPaint@CSplashWnd@@IAEXXZ
function 0x004b60c0 54   ?OnTimer@CSplashWnd@@IAEXI@Z
data     0x006f69d8 8    ?messageMap@CSplashWnd@@1UAFX_MSGMAP@@B
data     0x006f69e0 96   ?_messageEntries@CSplashWnd@@0PBUAFX_MSGMAP_ENTRY@@B
data     0x006f6a40 24   local rdata constants (1/64, 576.0, -1.0; from messageMap +0x68)
data     0x006f6a78 192  ??_7CSplashWnd@@6B@
data     0x00747c20 22   ??_C@_0BG@KKBG@D?3?2Epsilon?2Splash?4cpp?$AA@
data     0x00747c3c 12   ??_C@_0M@NOMA@Splash?4rsrc?$AA@
```

Expected status: **complete**. All 21 code members are exact outside relocation sites in
the compiler object; all 6 file-backed data rows are accounted for and equal outside
relocation masks (142/142 unmasked bytes; message map and vtable are relocation-only;
local constant pool and both strings raw exact). BSS globals are not rows because the
target has no file-backed bytes for them.

## Unresolved mismatches

None known within the module scope: 21/21 code members exact outside relocations in the
object (0 missing), 6/6 data rows represented with layouts/values matching outside
relocation masks, and both builds identical apart from timestamps/linker state. Residual
honest notes: the object has 0 raw-exact code functions (every member contains at least
one relocation); linked has 0 raw-exact functions and 0 gap comparisons because all host
function slots differ by address/call relocations (expected host-link effect); the
message map and vtable rows report `exact_outside_masks: false` only because every byte
is relocation-marked with 0 unmasked bytes.
