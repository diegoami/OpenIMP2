# UGameWindow.obj module result (private)

Complete: all 37 code members (27 map-named functions including the `llisT<KeyHandler>::AddTail` COMDAT, plus 10 compiler static-initializer functions) match the pinned image outside relocation sites in the object (1,807/1,807 unmasked bytes equal; 440 relocation bytes); all 7 file-backed data rows match outside relocation masks (80/80 unmasked bytes), the two BSS globals are defined in the candidate but are not file-backed in the target, and the two clean builds agree apart from COFF/PE/map timestamps.

## File inventory

- `.local/m5/modules/ugamewindow/src/decls.h` — private declarations copied/adapted from the framework declarations (`TObject` through `TWindow`), keyboard list and window classes, external manager pointers/field shapes used by this unit, and the game QuickDraw/G-global helpers; no candidate function bodies live here except the inline template/G-value class bodies required for the original code shape
- `.local/m5/modules/ugamewindow/src/UGameWindow.cpp` — candidate definitions in target code order, including the ten file-scope initializers, `Keyboard`, `TGameWindow`, `TDlgWindow`, and the explicit `AddTail<KeyHandler>` specialization
- `.local/m5/modules/ugamewindow/src/host.cpp` — generated external link stand-ins (framework base virtuals, class records, external globals/functions, `main`); no candidate code
- `.local/m5/modules/ugamewindow/mkhost.py` — private host generator
- `.local/m5/modules/ugamewindow/compile.sh`, `build.sh` — isolated `D:\ugw\` staging (`/mnt/c/Temp/openimp2/src-d/ugw/`), `D:\ugw\tmp` temp, tags `ugw-a` / `ugw-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard `nafxcw.lib winmm.lib user32.lib` link line
- `.local/m5/modules/ugamewindow/members.py`, `members.json` — 44 rows: 10 initializer + 27 named function + 7 data rows
- `.local/m5/modules/ugamewindow/build-a/`, `build-b/` — copied build output directories
- Evidence (`.local/evidence/modules/`): `ugamewindow-a.json`, `ugamewindow-a-public.json`, `ugamewindow-b.json`, `ugamewindow-b-public.json`, `reports-ugamewindow-a/` (44 linked reports), `reports-ugamewindow-b/` (44 linked reports), `input_audit_ugamewindow_private.json`, `input_audit_ugamewindow_public.json`

## Placement and reconstructed source shapes

- `units.py UGameWindow.obj` (verified): map-to-image code shift `0x7060`, support 26/26 on listed entries; image `0x536cc0..0x5378e0` (3,104 bytes), 26 listed entries, listed bodies 2,072 bytes; 29 map code symbol rows (22 public + 7 COMDAT rows; two `??_E`/`??_G` alias pairs reduce them to 27 unique addresses) and 9 map data symbols.
- The 26 listed entries include one Ghidra false positive at `0x53740a` (the 2-byte `mov edi,edi` and 20-byte switch jump table that follow `DoKeyEvent`, not a function) and one unlisted-map initializer `_$E173` at `0x536db0`; three map functions absent from `functions.csv` are included from the map addresses with 5-byte sizes: `??1TGameWindow` at `0x536f30`, `Update@TGameWindow` at `0x536f90`, and `??1TDlgWindow` at `0x537830` (all implicit 5-byte destructor/`TView::Update` tail jumps).
- Real code layout: ten static initializers: the eight standard G... file-scope objects (`_$E146`..`_$E167`), an extra `GZero` at `0x75bdb4` (`_$E170`), and `theKeyboard` (`_$E173` at `0x536db0` between `HandleKey` and `TGameWindow::CreateObject`). Initializer rows are located in the build with `from` offsets relative to `?AddHandler@Keyboard...`; all 10 object comparisons are exact outside their relocations.
- `Keyboard` is two pointers (`llisT<KeyHandler>` head/tail = 8 bytes); `theKeyboard` is BSS at `0x75bdf0`, `gSavedView` at `0x75bdfc` (map data rows 8 and 9; the two BSS globals are defined in the candidate source but, as in earlier modules with BSS map rows such as WSoundPlayer, are not placed in `members.json` because the target has no file-backed bytes to compare).
- `TGameWindow : public TWindow`, `IMPLEMENT_DYNCREATE(TGameWindow, TWindow)`, size `0xb4`: base `0xa4` plus `char` at `+0xa4`, `short` at `+0xa6` (0x14), and dwords at `+0xa8/+0xac/+0xb0`. Vtable has 124 slots (TWindow's 121 plus `SetFullSize` slot 121, `HideMenuBar` 122, `ShowMenuBar` 123). `TDlgWindow : public TWindow`, `IMPLEMENT_DYNCREATE(TDlgWindow, TWindow)`, size `0xa4`, vtable 121 slots with `Activate` override at slot 115; both class records use `TWindow::classTWindow` as base.
- `TGameWindow::DoKeyEvent` reconstructs the `FindSubView('main')`/`InModalState`/`CheckGameState` guard, keyboard handler loop, `h/H`/query help branch, key `0x27/0x22` branch, `0x03/0x0d/0x1b/0x20` end-view branch, `gSimMgr` country check, five-key `'1'..'5'` switch with the exact help/view/monitor thresholds, and both `view->DoKeyEvent(event)` tail copies (default path `edx` and shared forward path `eax`).
- The `llisT<KeyHandler>::AddTail` specialization is emitted out-of-line (forced by an explicit template specialization plus `#pragma auto_inline(off)`) so `Keyboard::AddHandler` and `TGameWindow::AddKeyHandler` call it, with the target's Node-constructor allocation shape. `Keyboard::RemoveHandler` / `RemoveKeyHandler` and `HandleKey` use the target bool-cast (`(bool)node`) forms. `SetFullSize` uses the main-device bounds rect plus two-local copy shape; `Free` restores the menu bar, calls `TWindow::Free`, and clears `gDisplayMgr->field4_;` `Activate` calls `TWindow::Activate`, then `Break` at lines `0x31e` / `0x323` with the literal `D:\Epsilon\Cross\UGameWindow.cpp`.

## Member table (44 rows: 37 code + 7 data)

| # | name | entry | size | kind | object reloc bytes | linked |
|---|------|-------|------|------|--------------------|--------|
| 1 | `_$E146` | 0x00536b40 | 13 | code | 2 | not raw exact |
| 2 | `_$E149` | 0x00536b60 | 13 | code | 2 | not raw exact |
| 3 | `_$E152` | 0x00536b80 | 23 | code | 4 | not raw exact |
| 4 | `_$E155` | 0x00536bb0 | 23 | code | 4 | not raw exact |
| 5 | `_$E158` | 0x00536be0 | 30 | code | 1 | not raw exact |
| 6 | `_$E161` | 0x00536c10 | 21 | code | 2 | not raw exact |
| 7 | `_$E164` | 0x00536c40 | 21 | code | 2 | not raw exact |
| 8 | `_$E167` | 0x00536c70 | 30 | code | 5 | not raw exact |
| 9 | `_$E170` | 0x00536ca0 | 11 | code | 1 | not raw exact |
| 10 | `?AddHandler@Keyboard@@QAEXP6AXDH@Z@Z` | 0x00536cc0 | 13 | code | 1 | not raw exact |
| 11 | `?RemoveHandler@Keyboard@@QAE_NP6AXDH@Z@Z` | 0x00536ce0 | 96 | code | 1 | not raw exact |
| 12 | `?HandleKey@Keyboard@@QAEXHH@Z` | 0x00536d60 | 51 | code | 0 | exact |
| 13 | `_$E173` | 0x00536db0 | 13 | code | 2 | not raw exact |
| 14 | `?CreateObject@TGameWindow@@SGPAVCObject@@XZ` | 0x00536dd0 | 137 | code | 8 | not raw exact |
| 15 | `?GetRuntimeClass@TGameWindow@@UBEPAUCRuntimeClass@@XZ` | 0x00536e90 | 6 | code | 1 | not raw exact |
| 16 | `??0TGameWindow@@QAE@XZ` | 0x00536eb0 | 53 | code | 2 | not raw exact |
| 17 | `??_GTGameWindow@@UAEPAXI@Z` | 0x00536f00 | 30 | code | 2 | not raw exact |
| 18 | `??1TGameWindow@@UAE@XZ` | 0x00536f30 | 5 | code | 1 | not raw exact |
| 19 | `?Open@TGameWindow@@UAEXXZ` | 0x00536f50 | 34 | code | 1 | not raw exact |
| 20 | `?Update@TGameWindow@@UAEXXZ` | 0x00536f90 | 5 | code | 1 | not raw exact |
| 21 | `?HandleMouseDown@TGameWindow@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 0x00536fb0 | 28 | code | 1 | not raw exact |
| 22 | `?HandleMouseUp@TGameWindow@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 0x00536fe0 | 28 | code | 1 | not raw exact |
| 23 | `?DoKeyEvent@TGameWindow@@UAEXPAVTToolboxEvent@@@Z` | 0x00537010 | 1018 | code | 32 | not raw exact |
| 24 | `?Draw@TGameWindow@@UAEXABVVRect@@@Z` | 0x00537530 | 3 | code | 0 | exact |
| 25 | `?SetFullSize@TGameWindow@@UAEXXZ` | 0x00537550 | 118 | code | 3 | not raw exact |
| 26 | `?HideMenuBar@TGameWindow@@UAEXXZ` | 0x005375f0 | 1 | code | 0 | exact |
| 27 | `?ShowMenuBar@TGameWindow@@UAEXXZ` | 0x00537610 | 1 | code | 0 | exact |
| 28 | `?Free@TGameWindow@@UAEXXZ` | 0x00537630 | 33 | code | 2 | not raw exact |
| 29 | `?AddKeyHandler@TGameWindow@@QAEXP6AXDH@Z@Z` | 0x00537670 | 18 | code | 2 | not raw exact |
| 30 | `?RemoveKeyHandler@TGameWindow@@QAEXP6AXDH@Z@Z` | 0x005376a0 | 103 | code | 6 | not raw exact |
| 31 | `?CreateObject@TDlgWindow@@SGPAVCObject@@XZ` | 0x00537730 | 83 | code | 7 | not raw exact |
| 32 | `?GetRuntimeClass@TDlgWindow@@UBEPAUCRuntimeClass@@XZ` | 0x005377b0 | 6 | code | 1 | not raw exact |
| 33 | `??0TDlgWindow@@QAE@XZ` | 0x005377d0 | 18 | code | 2 | not raw exact |
| 34 | `??_GTDlgWindow@@UAEPAXI@Z` | 0x00537800 | 30 | code | 2 | not raw exact |
| 35 | `??1TDlgWindow@@UAE@XZ` | 0x00537830 | 5 | code | 1 | not raw exact |
| 36 | `?Activate@TDlgWindow@@UAEXD@Z` | 0x00537850 | 62 | code | 6 | not raw exact |
| 37 | `?AddTail@?$llisT@P6AXDH@Z@@QAEXP6AXDH@Z@Z` | 0x005378a0 | 64 | code | 1 | not raw exact |
| 38 | `?classTGameWindow@TGameWindow@@2UCRuntimeClass@@B` | 0x00701b98 | 24 | data | — | outside masks |
| 39 | `?classTDlgWindow@TDlgWindow@@2UCRuntimeClass@@B` | 0x00701bb0 | 24 | data | — | outside masks |
| 40 | `??_7TGameWindow@@6B@` | 0x00701bf8 | 496 | data | — | all pointer-masked |
| 41 | `??_7TDlgWindow@@6B@` | 0x00701e50 | 484 | data | — | all pointer-masked |
| 42 | `??_C@_0L@CLFO@TDlgWindow?$AA@` | 0x0074bbb0 | 11 | data | — | exact |
| 43 | `??_C@_0M@HBGH@TGameWindow?$AA@` | 0x0074bbc0 | 12 | data | — | exact |
| 44 | `??_C@_0CB@JOOC@D?3?2Epsilon?2Cross?2UGameWindow?4cpp@` | 0x0074bbd0 | 33 | data | — | exact |

Object comparison: 37/37 exact outside relocation masks, 1,807/1,807 unmasked bytes equal, 440 relocation bytes; raw exact 4 (`?HandleKey@Keyboard@@QAEXHH@Z` 51 B, `?Draw@TGameWindow@@UAEXABVVRect@@@Z` 3 B, `?HideMenuBar@TGameWindow@@UAEXXZ` 1 B, `?ShowMenuBar@TGameWindow@@UAEXXZ` 1 B). Linked comparison: 4/37 raw exact at the same four functions (56 bytes total, all with padding: 64, 16, 16, 16 bytes = 112 padded bytes); the other 33 linked functions contain link-dependent addresses/calls in the host link and are not raw exact. Gaps: 4/4 compared gaps exact (64 bytes; `HandleKey` 16 B after padding, `Draw` 16 B, `HideMenuBar` 16 B, `ShowMenuBar` 16 B), 0 layout differences. Data: 7/7 accounted for; 80/80 unmasked bytes equal; 3 strings raw exact (11, 12, 33 bytes); 5/7 exact outside relocation masks (the 2 class records each 12/12 unmasked bytes with 12 pointer bytes masked, plus the 3 strings); the two vtables are entirely relocation-marked pointer dwords (496 and 484 bytes, 0 unmasked bytes, tool `exact_outside_masks: false` by the same rule as earlier modules' vtables).

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest: `36a46d8f5a1494d98c568632c083be7ecc97904fa13f3b0fd3b093e2bdc09986`
- Object (functions): 37 functions, compared 37/37, missing 0, exact outside relocations 37/37, raw exact 4, bytes compared 1,807, equal 1,807, relocation bytes 440.
- Linked (functions): compared 37/37, missing 0, exact 4/37, exact bytes 56, exact with padding 4/37 (112 padded bytes); exact members `?HandleKey@Keyboard@@QAEXHH@Z` 0x401b80 (51 B), `?Draw@TGameWindow@@UAEXABVVRect@@@Z` 0x4023b0 (3 B), `?HideMenuBar@TGameWindow@@UAEXXZ` 0x402470 (1 B), `?ShowMenuBar@TGameWindow@@UAEXXZ` 0x402490 (1 B).
- Gaps: compared 4/4, exact 4/4, exact bytes 64, layout differences 0.
- Data: 7 objects, missing 0, bytes compared 80, equal 80, raw exact 3 (strings at 0x44afd0, 0x44afe0, 0x44aff0), exact outside relocations 5, relocation bytes 1,004; class records at 0x43f000/0x43f018, vtables at 0x43f058/0x43f2b0.
- Linked member addresses (both builds): code `_$E146` 0x401910, `_$E149` 0x401930, `_$E152` 0x401950, `_$E155` 0x401980, `_$E158` 0x4019b0, `_$E161` 0x4019e0, `_$E164` 0x401a10, `_$E167` 0x401a40, `_$E170` 0x401a70, `AddTail` 0x401a90, `AddHandler` 0x401ae0, `RemoveHandler` 0x401b00, `HandleKey` 0x401b80, `_$E173` 0x401bd0, `CreateObject/TGameWindow` 0x401bf0, `GetRuntimeClass/TGameWindow` 0x401d10, ctor/TGameWindow 0x401d30, `??_G/TGameWindow` 0x401d80, `??1/TGameWindow` 0x401db0, `Open` 0x401dd0, `Update` 0x401e10, `HandleMouseDown` 0x401e30, `HandleMouseUp` 0x401e60, `DoKeyEvent` 0x401e90, `Draw` 0x4023b0, `SetFullSize` 0x4023d0, `HideMenuBar` 0x402470, `ShowMenuBar` 0x402490, `Free` 0x4024b0, `AddKeyHandler` 0x4024f0, `RemoveKeyHandler` 0x402520, `CreateObject/TDlgWindow` 0x4025b0, `GetRuntimeClass/TDlgWindow` 0x402630, ctor/TDlgWindow 0x402650, `??_G/TDlgWindow` 0x402680, `??1/TDlgWindow` 0x4026b0, `Activate` 0x4026d0.

## Two-build comparison

- `build-a/UGameWindow.obj`: 27,550 bytes, SHA-256 `6c8595ec6a11ad7823f9a4b268106cd57316c7e31d9ad61c457b25950608aac4`
- `build-b/UGameWindow.obj`: 27,550 bytes, SHA-256 `464752e55e1004b97c8d56665fba6551d5bab1417c493b241730c208b11e2058` (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 352,256 bytes, SHA-256 `2e41094169e2d649acef9a9c606e3ba9a6b1cbac2f6c4ebd15c96f2be0809ad6`
- `build-b/host.exe`: 352,256 bytes, SHA-256 `759c7ea844e69da8be31ad9ba948af94210b156a0aacf853f89185a844d6afce` (differs only at byte 184, the PE timestamp)
- `build-a/host.obj`: 61,014 bytes, SHA-256 `00c9462b69c9b0aeba7228f53750b5f1e33114658a34987898d720ee8a84538e`
- `build-b/host.obj`: 61,014 bytes, SHA-256 `798654e12cb7a98982ac5ef0844e45c4a31980332663122b5611b929739c5d51` (differs only at byte 4, the COFF timestamp)
- `build-a/host.map`: 315,631 bytes, SHA-256 `5c760b89e2e657fe62a7856650ab89d8edd8290c8a72277e0f723a8195e385d3`
- `build-b/host.map`: 315,631 bytes, SHA-256 `cfedc1a7b74a031a290810c982285e236522617214c9ba4eeba0a6d12e095185` (differs only in the map timestamp text)
- Builds were run with `/O2 /Ob2` and separated by 4 seconds under the required `D:\ugw\` staging and `D:\ugw\tmp` temp directories.

## Input audit

`input_audit_ugamewindow_public.json`: 3 source files, 2,172 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in the reference; 10 placeholder marker lines (all comments: 3 in `decls.h`, 7 generated `host.cpp` stub comments), 154 empty bodies (all external stub/class bodies in `host.cpp` and the reviewed inline bodies in `decls.h`, plus the 4 candidate empty bodies `TGameWindow::Draw`, `HideMenuBar`, `ShowMenuBar`, `TDlgWindow::TDlgWindow`), 40 constant-returning bodies (all generated host stubs), and 5 string literals, all 5 in the reference (`D:\Epsilon\McAppToys.h`, `D:\Epsilon\McAppUI.h`, two copies of `D:\Epsilon\Cross\UGameWindow.cpp`, and `TEventHandler` in the host class record). The candidate `UGameWindow.cpp` itself has 254 lines, 0 marker lines, 4 empty bodies, 0 constant-return bodies, 0 inline asm/arrays/hex literals, and its 2 file-path string literals are both in the reference.

## Exact ledger expectation

```
function 0x00536b40 13   _$E146
function 0x00536b60 13   _$E149
function 0x00536b80 23   _$E152
function 0x00536bb0 23   _$E155
function 0x00536be0 30   _$E158
function 0x00536c10 21   _$E161
function 0x00536c40 21   _$E164
function 0x00536c70 30   _$E167
function 0x00536ca0 11   _$E170
function 0x00536cc0 13   ?AddHandler@Keyboard@@QAEXP6AXDH@Z@Z
function 0x00536ce0 96   ?RemoveHandler@Keyboard@@QAE_NP6AXDH@Z@Z
function 0x00536d60 51   ?HandleKey@Keyboard@@QAEXHH@Z
function 0x00536db0 13   _$E173
function 0x00536dd0 137  ?CreateObject@TGameWindow@@SGPAVCObject@@XZ
function 0x00536e90 6    ?GetRuntimeClass@TGameWindow@@UBEPAUCRuntimeClass@@XZ
function 0x00536eb0 53   ??0TGameWindow@@QAE@XZ
function 0x00536f00 30   ??_GTGameWindow@@UAEPAXI@Z
function 0x00536f30 5    ??1TGameWindow@@UAE@XZ
function 0x00536f50 34   ?Open@TGameWindow@@UAEXXZ
function 0x00536f90 5    ?Update@TGameWindow@@UAEXXZ
function 0x00536fb0 28   ?HandleMouseDown@TGameWindow@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z
function 0x00536fe0 28   ?HandleMouseUp@TGameWindow@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z
function 0x00537010 1018 ?DoKeyEvent@TGameWindow@@UAEXPAVTToolboxEvent@@@Z
function 0x00537530 3    ?Draw@TGameWindow@@UAEXABVVRect@@@Z
function 0x00537550 118  ?SetFullSize@TGameWindow@@UAEXXZ
function 0x005375f0 1    ?HideMenuBar@TGameWindow@@UAEXXZ
function 0x00537610 1    ?ShowMenuBar@TGameWindow@@UAEXXZ
function 0x00537630 33   ?Free@TGameWindow@@UAEXXZ
function 0x00537670 18   ?AddKeyHandler@TGameWindow@@QAEXP6AXDH@Z@Z
function 0x005376a0 103  ?RemoveKeyHandler@TGameWindow@@QAEXP6AXDH@Z@Z
function 0x00537730 83   ?CreateObject@TDlgWindow@@SGPAVCObject@@XZ
function 0x005377b0 6    ?GetRuntimeClass@TDlgWindow@@UBEPAUCRuntimeClass@@XZ
function 0x005377d0 18   ??0TDlgWindow@@QAE@XZ
function 0x00537800 30   ??_GTDlgWindow@@UAEPAXI@Z
function 0x00537830 5    ??1TDlgWindow@@UAE@XZ
function 0x00537850 62   ?Activate@TDlgWindow@@UAEXD@Z
function 0x005378a0 64   ?AddTail@?$llisT@P6AXDH@Z@@QAEXP6AXDH@Z@Z
data     0x00701b98 24   ?classTGameWindow@TGameWindow@@2UCRuntimeClass@@B
data     0x00701bb0 24   ?classTDlgWindow@TDlgWindow@@2UCRuntimeClass@@B
data     0x00701bf8 496  ??_7TGameWindow@@6B@
data     0x00701e50 484  ??_7TDlgWindow@@6B@
data     0x0074bbb0 11   ??_C@_0L@CLFO@TDlgWindow?$AA@
data     0x0074bbc0 12   ??_C@_0M@HBGH@TGameWindow?$AA@
data     0x0074bbd0 33   ??_C@_0CB@JOOC@D?3?2Epsilon?2Cross?2UGameWindow?4cpp@
```

All 44 rows are in scope; there are no missing rows and no remaining object mismatch (`first_difference` is masked/None for every compared member; no unmasked byte differences). The only residuals are the expected link-dependent pointers/calls in the host build (33 non-raw-exact linked functions), the two all-pointer-masked vtables, the two BSS data globals (`?theKeyboard`, `?gSavedView`) that are defined in the candidate but have no file-backed target bytes to compare, and the raw-byte gap note (reported as 4/4 exact after ordering members by target address).

## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added local link stand-in `void TEvent::Process() {}` to `src/host.cpp`.
  `src/UGameWindow.cpp` untouched (`TToolboxEvent` offsets unchanged).
- Because `tcommand.h` declares `TEvent::Process()` out-of-line (adding one compiler
  dynamic-init counter slot), all 10 `_$E` labels shifted +1 (`_$E146→147`, `149→150`,
  `152→153`, `155→156`, `158→159`, `161→162`, `164→165`, `167→168`, `170→171`, `173→174`);
  `members.json` regenerated via `members.py`.
- Before → after (build-a / build-b identical modulo timestamps): object **37/37** exact
  outside relocations (1807/1807 B, 4 raw exact, 440 reloc B), linked **4/37** exact
  (56 B; 4/37 padded, 112 B), gaps **4/4** exact (64 B, 0 layout diffs), data **7/7**
  (5 exact outside relocs, 3 raw exact, 80/80 B, 1004 reloc B). All 40 code functions in
  `UGameWindow.obj` have identical code bytes to pre-adoption modulo the `_$E` +1 rename;
  fresh measurement matches the pre-adoption canonical reproduction (`ugw-canonpre-a.json`)
  with 0 content diffs on all 44 rows modulo the 10 `_$E` renames. Note: `DoKeyEvent`'s
  diagnostic `object.relocations` field updates from 32 (Dec 28 stored evidence) to 37
  under the 2027-01-01 `check_function.py` mask-derivation update (tool-version delta,
  identical on the unmodified canonical object; all byte metrics unchanged).
- Input audit clean (`source_files=4`, 0 binary inputs, 0 byte/hex/number arrays, 0 inline
  asm, 0 reference sequences/bytes; the single new string literal not in the target binary
  is the `#include "tcommand.h"` header name in `decls.h`). Drift check `hunt_drift.py`
  OK ×2. Canonical evidence regenerated (`ugamewindow-{a,b}.json`, `-public.json`,
  `reports-ugamewindow-{a,b}/`, `input_audit_ugamewindow_{private,public}.json`).
