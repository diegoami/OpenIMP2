# UPictureClasses.obj module result (private)

Complete: all 49 code members are reconstructed and all 18 data rows are accounted for.
All 49 unique code functions reproduce the target outside relocation sites in the
compiler object (49/49 `exact_outside_relocations`, 2,498/2,498 unmasked bytes equal, 656
relocation bytes, 0 missing; 3 functions are raw exact). All 6 data strings are raw exact;
the 6 runtime-class records match outside relocations (12/12 unmasked bytes each); the
6 vtables have the reconstructed slot layouts, with every dword relocation-masked in the
object (468/472/468/476/468/468 bytes; tool `exact_outside_masks: false` because there
are 0 unmasked bytes, as for earlier modules). The two clean builds agree apart from
COFF/PE/map timestamps. No unresolved reconstruction mismatches remain.

## File inventory

Module tree (`.local/m5/modules/upictureclasses/`):
- `src/decls.h` — private declarations for the game framework, QuickDraw/GWorld helpers,
  regions, `TDisplayMgr`, `Picture`, and the six classes of this unit. Includes the
  `Picture` layout (vtable at +0, `flag_` byte at +4, `RECT bounds_` at +8, `CDib *dib_`
  at +0x18, `short id_` at +0x1c, size 0x20) and the unit class declarations.
- `src/UPictureClasses.cpp` — candidate definitions of all 49 code members in target code
  order and the six `IMPLEMENT_DYNCREATE` runtime-class/vtable/string objects.
- `src/host.cpp` — link definitions for external base classes, runtime records, globals,
  QuickDraw/region/GWorld helpers, `Picture` methods and `TBackgroundPicture`'s
  out-of-line destructor; contains no candidate UPictureClasses code.
- `compile.sh` — isolated `D:\upcl` staging compile (`/O2 /Ob2`).
- `build.sh` — isolated `D:\upcl` staging compile+link (`D:\upcl\tmp` temp, `/O2 /Ob2`,
  `nafxcw.lib winmm.lib user32.lib`, host.exe/map output).
- `members.py`, `members.json` — 67 rows: 49 code rows + 18 data rows.
- `build-a/`, `build-b/` — copies of the two final clean build output directories
  (`UPictureClasses.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `upcl-a.json`, `upcl-a-public.json`, `upcl-b.json`, `upcl-b-public.json`
- `reports-upcl-a/` (67 linked reports), `reports-upcl-b/` (67 linked reports)
- `input_audit_upcl_private.json`, `input_audit_upcl_public.json`

## Placement and reconstructed shapes

- Target code range `0x005c77f0..0x005c8a4a` (4,442 bytes). The target map and
  `functions.csv` identify 43 listed function rows; six additional 5-byte tail jumps are
  included in the 49 unique code members: `??1TNoHilitePicture` at `0x5c7900`,
  `?Update@TBackgroundPicture` at `0x5c7d80`, `??1TColorKeyPicture` at `0x5c7ec0`,
  `??1TMegaPicture` at `0x5c8150`, `??1TOffLimitsPicture` at `0x5c87a0`, and
  `??1TClickClosePicture` at `0x5c89f0`.
- Class hierarchy/layouts: `TNoHilitePicture : TPicture` (`flag94_` at +0x94, size 0x98);
  `TBackgroundPicture : TNoHilitePicture` (`flag98_`, `flag99_`, size 0x9c);
  `TColorKeyPicture : TNoHilitePicture` (`CGrafPort *field98_` at +0x98, size 0x9c);
  `TMegaPicture : TNoHilitePicture` (`field98_` at +0x98, `short field9c_` at +0x9c,
  `VRect fieldA0_` at +0xa0, size 0xb0); `TOffLimitsPicture : TPicture`
  (`Region **field94_` at +0x94, size 0x98); `TClickClosePicture : TNoHilitePicture`
  (size 0x98). `TBackgroundPicture::~TBackgroundPicture` is declared but intentionally
  not defined in the candidate TU: the target deleting destructor calls the external
  symbol whose COMDAT is selected from `AmbitDoc.obj`, and `host.cpp` supplies it only
  for linking. The other five implicit destructors are 5-byte tail jumps to their base
  destructors.
- `TMegaPicture::SetPictureRsrcID` reproduces the full target sequence: remove/release
  the old GWorld, `GetPicture`/`LoadResource`, `CopyRect` from the picture bounds to both
  a local `area` and `fieldA0_`, `GetGWorld`/`MakeNewGWorld(field98_, 8, area)`/
  `SetGWorld`, `LockPixels`, second `LoadResource`, inner handle load and guarded
  `Load`/flag/draw/unload/flag/delete/unlock/restore, then
  `TNoHilitePicture::SetPictureRsrcID(id, flag)` only when the resource ID changes.
- `TMegaPicture::Draw` reproduces the target QD-rect/optional foreground fill/`CopyBits`
  path with mode `0x24` and `PmBackColor(0xfd/0xff)`. `TBackgroundPicture::ConsiderClipping`
  reproduces the 502-byte target loop, including the `flag98_` vs `GetHelpIndex() !=
  (short)0x10237` condition and region clipping/diff path. All 49 code members match
  outside relocation sites; the only raw-exact functions are the 1-byte
  `TNoHilitePicture::Hilite` and the two `TMegaPicture::SetMode` overloads.
- Data rows: runtime-class records at `0x70b648`, `0x70b660`, `0x70b678`, `0x70b690`,
  `0x70b6a8`, `0x70b6c0` (24 bytes each); vtables at `0x70b718` (TNoHilite, 117 slots),
  `0x70b950` (TBackground, 118 slots), `0x70bb88` (TColorKey, 117 slots), `0x70bdc0`
  (TMega, 119 slots), `0x70c000` (TOffLimits, 117 slots), `0x70c238` (TClickClose, 117
  slots); strings at `0x74dbb0` TClickClosePicture (19), `0x74dbc8` TOffLimitsPicture
  (18), `0x74dbe0` TMegaPicture (13), `0x74dbf0` TColorKeyPicture (17), `0x74dc04`
  TBackgroundPicture (20), `0x74dc1c` TNoHilitePicture (17).
- Object/evidence checks: 49/49 code rows exact outside relocations, 2,498/2,498 unmasked
  bytes equal; data 18/18 objects, 176/176 compared unmasked bytes equal, 6 raw-exact
  strings, 6 records exact outside relocations, 6 vtables fully pointer-masked, and 2,892
  relocation bytes. Linked host comparisons show 3 exact functions (the three raw-exact
  members), 49 compared, 0 missing; the remaining linked raw differences are the expected
  relocated call/vtable/class-record addresses. Gap checks: 3 compared, 3 exact, 48 bytes.

## Member table (67 rows: 49 code + 18 data)

| # | name | entry | size | kind | object (unmasked bytes, reloc sites) / data note | linked result |
|---|------|-------|------|------|-------------------------------------------------|---------------|
| 1 | `?CreateObject@TNoHilitePicture@@SGPAVCObject@@XZ` | `0x005C77F0` | 110 | code | 78/78, 8 | non-exact (relocation/address bytes); first diff 3 |
| 2 | `?GetRuntimeClass@TNoHilitePicture@@UBEPAUCRuntimeClass@@XZ` | `0x005C7880` | 6 | code | 2/2, 1 | non-exact (relocation/address bytes); first diff 1 |
| 3 | `??0TNoHilitePicture@@QAE@XZ` | `0x005C78A0` | 25 | code | 17/17, 2 | non-exact (relocation/address bytes); first diff 4 |
| 4 | `??_GTNoHilitePicture@@UAEPAXI@Z` | `0x005C78D0` | 30 | code | 22/22, 2 | non-exact (relocation/address bytes); first diff 4 |
| 5 | `??1TNoHilitePicture@@UAE@XZ` | `0x005C7900` | 5 | code | 1/1, 1 | non-exact (relocation/address bytes); first diff 1 |
| 6 | `?SetPictureRsrcID@TNoHilitePicture@@UAEXFD@Z` | `0x005C7920` | 27 | code | 23/23, 1 | non-exact (relocation/address bytes); first diff 20 |
| 7 | `?HiliteState@TNoHilitePicture@@UAEXDD@Z` | `0x005C7950` | 40 | code | 32/32, 2 | non-exact (relocation/address bytes); first diff 21 |
| 8 | `?Hilite@TNoHilitePicture@@UAEXXZ` | `0x005C7990` | 1 | code | 1/1, 0 (raw exact) | exact (raw and linked) |
| 9 | `?CreateObject@TBackgroundPicture@@SGPAVCObject@@XZ` | `0x005C79B0` | 122 | code | 90/90, 8 | non-exact (relocation/address bytes); first diff 3 |
| 10 | `?GetRuntimeClass@TBackgroundPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005C7A50` | 6 | code | 2/2, 1 | non-exact (relocation/address bytes); first diff 1 |
| 11 | `??0TBackgroundPicture@@QAE@XZ` | `0x005C7A70` | 38 | code | 30/30, 2 | non-exact (relocation/address bytes); first diff 4 |
| 12 | `??_GTBackgroundPicture@@UAEPAXI@Z` | `0x005C7AB0` | 30 | code | 22/22, 2 | non-exact (relocation/address bytes); first diff 4 |
| 13 | `?ConsiderClipping@TBackgroundPicture@@UAEXPAVTView@@@Z` | `0x005C7AE0` | 502 | code | 426/426, 19 | non-exact (relocation/address bytes); first diff 3 |
| 14 | `?Draw@TBackgroundPicture@@UAEXABVVRect@@@Z` | `0x005C7D60` | 13 | code | 9/9, 1 | non-exact (relocation/address bytes); first diff 6 |
| 15 | `?Update@TBackgroundPicture@@UAEXXZ` | `0x005C7D80` | 5 | code | 1/1, 1 | non-exact (relocation/address bytes); first diff 1 |
| 16 | `?CreateObject@TColorKeyPicture@@SGPAVCObject@@XZ` | `0x005C7DA0` | 120 | code | 88/88, 8 | non-exact (relocation/address bytes); first diff 3 |
| 17 | `?GetRuntimeClass@TColorKeyPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005C7E40` | 6 | code | 2/2, 1 | non-exact (relocation/address bytes); first diff 1 |
| 18 | `??0TColorKeyPicture@@QAE@XZ` | `0x005C7E60` | 32 | code | 24/24, 2 | non-exact (relocation/address bytes); first diff 4 |
| 19 | `??_GTColorKeyPicture@@UAEPAXI@Z` | `0x005C7E90` | 30 | code | 22/22, 2 | non-exact (relocation/address bytes); first diff 4 |
| 20 | `??1TColorKeyPicture@@UAE@XZ` | `0x005C7EC0` | 5 | code | 1/1, 1 | non-exact (relocation/address bytes); first diff 1 |
| 21 | `?Draw@TColorKeyPicture@@UAEXABVVRect@@@Z` | `0x005C7EE0` | 112 | code | 88/88, 6 | non-exact (relocation/address bytes); first diff 9 |
| 22 | `?SetPictureRsrcID@TColorKeyPicture@@UAEXFD@Z` | `0x005C7F70` | 69 | code | 57/57, 3 | non-exact (relocation/address bytes); first diff 22 |
| 23 | `?Free@TColorKeyPicture@@UAEXXZ` | `0x005C7FE0` | 48 | code | 36/36, 3 | non-exact (relocation/address bytes); first diff 22 |
| 24 | `?CreateObject@TMegaPicture@@SGPAVCObject@@XZ` | `0x005C8020` | 123 | code | 91/91, 8 | non-exact (relocation/address bytes); first diff 3 |
| 25 | `?GetRuntimeClass@TMegaPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005C80C0` | 6 | code | 2/2, 1 | non-exact (relocation/address bytes); first diff 1 |
| 26 | `??0TMegaPicture@@QAE@XZ` | `0x005C80E0` | 39 | code | 31/31, 2 | non-exact (relocation/address bytes); first diff 4 |
| 27 | `??_GTMegaPicture@@UAEPAXI@Z` | `0x005C8120` | 30 | code | 22/22, 2 | non-exact (relocation/address bytes); first diff 4 |
| 28 | `??1TMegaPicture@@UAE@XZ` | `0x005C8150` | 5 | code | 1/1, 1 | non-exact (relocation/address bytes); first diff 1 |
| 29 | `?IMegaPicture@TMegaPicture@@QAEXPAVTView@@ABVSimpleVPoint@@1W4SizeDeterminer@@2FJ@Z` | `0x005C8170` | 61 | code | 57/57, 1 | non-exact (relocation/address bytes); first diff 36 |
| 30 | `?Draw@TMegaPicture@@UAEXABVVRect@@@Z` | `0x005C81C0` | 354 | code | 322/322, 8 | non-exact (relocation/address bytes); first diff 73 |
| 31 | `?SetPictureRsrcID@TMegaPicture@@UAEXFD@Z` | `0x005C8390` | 440 | code | 356/356, 21 | non-exact (relocation/address bytes); first diff 27 |
| 32 | `?Free@TMegaPicture@@UAEXXZ` | `0x005C85C0` | 48 | code | 36/36, 3 | non-exact (relocation/address bytes); first diff 22 |
| 33 | `?SetMode@TMegaPicture@@UAEXGD@Z` | `0x005C8600` | 31 | code | 31/31, 0 (raw exact) | exact (raw and linked) |
| 34 | `?SetMode@TMegaPicture@@UAEXGDD@Z` | `0x005C8630` | 53 | code | 53/53, 0 (raw exact) | exact (raw and linked) |
| 35 | `?CreateObject@TOffLimitsPicture@@SGPAVCObject@@XZ` | `0x005C8680` | 113 | code | 81/81, 8 | non-exact (relocation/address bytes); first diff 3 |
| 36 | `?GetRuntimeClass@TOffLimitsPicture@@UBEPAUCRuntimeClass@@XZ` | `0x005C8720` | 6 | code | 2/2, 1 | non-exact (relocation/address bytes); first diff 1 |
| 37 | `??0TOffLimitsPicture@@QAE@XZ` | `0x005C8740` | 28 | code | 20/20, 2 | non-exact (relocation/address bytes); first diff 4 |
| 38 | `??_GTOffLimitsPicture@@UAEPAXI@Z` | `0x005C8770` | 30 | code | 22/22, 2 | non-exact (relocation/address bytes); first diff 4 |
| 39 | `??1TOffLimitsPicture@@UAE@XZ` | `0x005C87A0` | 5 | code | 1/1, 1 | non-exact (relocation/address bytes); first diff 1 |
| 40 | `?DoPostCreate@TOffLimitsPicture@@UAEXPAVTDocument@@@Z` | `0x005C87C0` | 37 | code | 25/25, 3 | non-exact (relocation/address bytes); first diff 9 |
| 41 | `?Draw@TOffLimitsPicture@@UAEXABVVRect@@@Z` | `0x005C8800` | 65 | code | 45/45, 5 | non-exact (relocation/address bytes); first diff 22 |
| 42 | `?Free@TOffLimitsPicture@@UAEXXZ` | `0x005C8870` | 41 | code | 33/33, 2 | non-exact (relocation/address bytes); first diff 15 |
| 43 | `?SetRgn@TOffLimitsPicture@@UAEXPAPAURegion@@@Z` | `0x005C88B0` | 23 | code | 19/19, 1 | non-exact (relocation/address bytes); first diff 13 |
| 44 | `?CreateObject@TClickClosePicture@@SGPAVCObject@@XZ` | `0x005C88E0` | 110 | code | 78/78, 8 | non-exact (relocation/address bytes); first diff 3 |
| 45 | `?GetRuntimeClass@TClickClosePicture@@UBEPAUCRuntimeClass@@XZ` | `0x005C8970` | 6 | code | 2/2, 1 | non-exact (relocation/address bytes); first diff 1 |
| 46 | `??0TClickClosePicture@@QAE@XZ` | `0x005C8990` | 25 | code | 17/17, 2 | non-exact (relocation/address bytes); first diff 4 |
| 47 | `??_GTClickClosePicture@@UAEPAXI@Z` | `0x005C89C0` | 30 | code | 22/22, 2 | non-exact (relocation/address bytes); first diff 4 |
| 48 | `??1TClickClosePicture@@UAE@XZ` | `0x005C89F0` | 5 | code | 1/1, 1 | non-exact (relocation/address bytes); first diff 1 |
| 49 | `?DoEvent@TClickClosePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x005C8A10` | 58 | code | 54/54, 1 | non-exact (relocation/address bytes); first diff 49 |
| 50 | `?classTNoHilitePicture@TNoHilitePicture@@2UCRuntimeClass@@B` | `0x0070B648` | 24 | data | exact outside relocations (12/12 unmasked) | exact outside masks (12/12 record bytes); linked raw differs by pointers |
| 51 | `?classTBackgroundPicture@TBackgroundPicture@@2UCRuntimeClass@@B` | `0x0070B660` | 24 | data | exact outside relocations (12/12 unmasked) | exact outside masks (12/12 record bytes); linked raw differs by pointers |
| 52 | `?classTColorKeyPicture@TColorKeyPicture@@2UCRuntimeClass@@B` | `0x0070B678` | 24 | data | exact outside relocations (12/12 unmasked) | exact outside masks (12/12 record bytes); linked raw differs by pointers |
| 53 | `?classTMegaPicture@TMegaPicture@@2UCRuntimeClass@@B` | `0x0070B690` | 24 | data | exact outside relocations (12/12 unmasked) | exact outside masks (12/12 record bytes); linked raw differs by pointers |
| 54 | `?classTOffLimitsPicture@TOffLimitsPicture@@2UCRuntimeClass@@B` | `0x0070B6A8` | 24 | data | exact outside relocations (12/12 unmasked) | exact outside masks (12/12 record bytes); linked raw differs by pointers |
| 55 | `?classTClickClosePicture@TClickClosePicture@@2UCRuntimeClass@@B` | `0x0070B6C0` | 24 | data | exact outside relocations (12/12 unmasked) | exact outside masks (12/12 record bytes); linked raw differs by pointers |
| 56 | `??_7TNoHilitePicture@@6B@` | `0x0070B718` | 468 | data | all 468 bytes pointer-masked (0 unmasked) | all bytes pointer-masked (0 unmasked; tool `exact_outside_masks: false`; slot table reconstructed) |
| 57 | `??_7TBackgroundPicture@@6B@` | `0x0070B950` | 472 | data | all 472 bytes pointer-masked (0 unmasked) | all bytes pointer-masked (0 unmasked; tool `exact_outside_masks: false`; slot table reconstructed) |
| 58 | `??_7TColorKeyPicture@@6B@` | `0x0070BB88` | 468 | data | all 468 bytes pointer-masked (0 unmasked) | all bytes pointer-masked (0 unmasked; tool `exact_outside_masks: false`; slot table reconstructed) |
| 59 | `??_7TMegaPicture@@6B@` | `0x0070BDC0` | 476 | data | all 476 bytes pointer-masked (0 unmasked) | all bytes pointer-masked (0 unmasked; tool `exact_outside_masks: false`; slot table reconstructed) |
| 60 | `??_7TOffLimitsPicture@@6B@` | `0x0070C000` | 468 | data | all 468 bytes pointer-masked (0 unmasked) | all bytes pointer-masked (0 unmasked; tool `exact_outside_masks: false`; slot table reconstructed) |
| 61 | `??_7TClickClosePicture@@6B@` | `0x0070C238` | 468 | data | all 468 bytes pointer-masked (0 unmasked) | all bytes pointer-masked (0 unmasked; tool `exact_outside_masks: false`; slot table reconstructed) |
| 62 | `??_C@_0BD@PFLA@TClickClosePicture?$AA@` | `0x0074DBB0` | 19 | data | - | exact (raw and linked) |
| 63 | `??_C@_0BC@ICP@TOffLimitsPicture?$AA@` | `0x0074DBC8` | 18 | data | - | exact (raw and linked) |
| 64 | `??_C@_0N@IGDI@TMegaPicture?$AA@` | `0x0074DBE0` | 13 | data | - | exact (raw and linked) |
| 65 | `??_C@_0BB@CEIM@TColorKeyPicture?$AA@` | `0x0074DBF0` | 17 | data | - | exact (raw and linked) |
| 66 | `??_C@_0BD@OMOJ@TBackgroundPicture?$AA@` | `0x0074DC04` | 20 | data | - | exact (raw and linked) |
| 67 | `??_C@_0BB@JMFI@TNoHilitePicture?$AA@` | `0x0074DC1C` | 17 | data | - | exact (raw and linked) |


## Two-build comparison

- `build-a/UPictureClasses.obj`: 42,643 bytes, SHA-256
  `7b15ff49b22066155ed4682cbeded1b36733ed36bd40d527e3566ca2d8280700`
- `build-b/UPictureClasses.obj`: 42,643 bytes, SHA-256
  `b2e823b99721f37d5f472c8e5149608616de21b098f69b2101441dd60f4d13a8`
- `build-a/host.exe`: 346,624 bytes, SHA-256
  `49ea8389e219ce7da7c5f11bd71fa81da2685bd3e5f5471d86a0db08412aaa58`
- `build-b/host.exe`: 346,624 bytes, SHA-256
  `8093ef6af3f504137008b71a70f2fe6da797f32467f93e6a6d1c14852fc53522`
- `build-a/host.obj`: 65,017 bytes, SHA-256
  `38f5b57ce9885ced6341a0612d956abdbb4fa375a619f2d49d62a67ab7610727`
- `build-b/host.obj`: 65,017 bytes, SHA-256
  `b5ead6c058e8113f0c8b26e800ac163ca5cb7cf5788eac59e402222370e01404`
- `build-a/host.map`: 313,646 bytes, SHA-256
  `97ecd60fd0113bf4b16a34d174b1051742c07c11bfdcd7961b17a86806498655`
- `build-b/host.map`: 313,646 bytes, SHA-256
  `75260c010d25925b6213fb8f96b67db3d3592743be289fb528b997218c7f0330`

Verify: `a` and `b` differ only in the COFF timestamp byte (byte 4) of
`UPictureClasses.obj` and `host.obj`, the PE timestamp byte (byte 184) of `host.exe`, and
three timestamp bytes in `host.map` (offsets 30, 50, 51). The normalized module identity
hash agrees in both evidence files (`7a9735b09918481175e73c321dae55fdfa5ccead99580aab28bdfe4b64620b4a`).
Both evidence summaries report identical object/data/linked counts and byte totals.

## Input audit

`input_audit_upcl_public.json`: 3 source files (`src/decls.h`, `src/UPictureClasses.cpp`,
`src/host.cpp`), 2,017 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0
number arrays, 0 inline assembly lines, 0 sequences found in the reference, 0 placeholder
marker lines. Candidate `UPictureClasses.cpp` has 0 empty bodies and 0 constant-return
bodies. The shared declaration/link files carry 16 + 131 empty bodies and 0 + 47
constant-return bodies (external declarations and link definitions); none are candidate
unit code. There are 5 string literals, all in the reference: the two source-path strings
in `decls.h` and the three runtime-class name literals `TEventHandler`, `TControl`,
`TPicture` in `host.cpp` (class names used in link records). No marker words, byte arrays,
or inline assembly appear in the module sources.

## Ledger expectation

```
function 0x005c77f0 110 ?CreateObject@TNoHilitePicture@@SGPAVCObject@@XZ
function 0x005c7880 6 ?GetRuntimeClass@TNoHilitePicture@@UBEPAUCRuntimeClass@@XZ
function 0x005c78a0 25 ??0TNoHilitePicture@@QAE@XZ
function 0x005c78d0 30 ??_GTNoHilitePicture@@UAEPAXI@Z
function 0x005c7900 5 ??1TNoHilitePicture@@UAE@XZ
function 0x005c7920 27 ?SetPictureRsrcID@TNoHilitePicture@@UAEXFD@Z
function 0x005c7950 40 ?HiliteState@TNoHilitePicture@@UAEXDD@Z
function 0x005c7990 1 ?Hilite@TNoHilitePicture@@UAEXXZ
function 0x005c79b0 122 ?CreateObject@TBackgroundPicture@@SGPAVCObject@@XZ
function 0x005c7a50 6 ?GetRuntimeClass@TBackgroundPicture@@UBEPAUCRuntimeClass@@XZ
function 0x005c7a70 38 ??0TBackgroundPicture@@QAE@XZ
function 0x005c7ab0 30 ??_GTBackgroundPicture@@UAEPAXI@Z
function 0x005c7ae0 502 ?ConsiderClipping@TBackgroundPicture@@UAEXPAVTView@@@Z
function 0x005c7d60 13 ?Draw@TBackgroundPicture@@UAEXABVVRect@@@Z
function 0x005c7d80 5 ?Update@TBackgroundPicture@@UAEXXZ
function 0x005c7da0 120 ?CreateObject@TColorKeyPicture@@SGPAVCObject@@XZ
function 0x005c7e40 6 ?GetRuntimeClass@TColorKeyPicture@@UBEPAUCRuntimeClass@@XZ
function 0x005c7e60 32 ??0TColorKeyPicture@@QAE@XZ
function 0x005c7e90 30 ??_GTColorKeyPicture@@UAEPAXI@Z
function 0x005c7ec0 5 ??1TColorKeyPicture@@UAE@XZ
function 0x005c7ee0 112 ?Draw@TColorKeyPicture@@UAEXABVVRect@@@Z
function 0x005c7f70 69 ?SetPictureRsrcID@TColorKeyPicture@@UAEXFD@Z
function 0x005c7fe0 48 ?Free@TColorKeyPicture@@UAEXXZ
function 0x005c8020 123 ?CreateObject@TMegaPicture@@SGPAVCObject@@XZ
function 0x005c80c0 6 ?GetRuntimeClass@TMegaPicture@@UBEPAUCRuntimeClass@@XZ
function 0x005c80e0 39 ??0TMegaPicture@@QAE@XZ
function 0x005c8120 30 ??_GTMegaPicture@@UAEPAXI@Z
function 0x005c8150 5 ??1TMegaPicture@@UAE@XZ
function 0x005c8170 61 ?IMegaPicture@TMegaPicture@@QAEXPAVTView@@ABVSimpleVPoint@@1W4SizeDeterminer@@2FJ@Z
function 0x005c81c0 354 ?Draw@TMegaPicture@@UAEXABVVRect@@@Z
function 0x005c8390 440 ?SetPictureRsrcID@TMegaPicture@@UAEXFD@Z
function 0x005c85c0 48 ?Free@TMegaPicture@@UAEXXZ
function 0x005c8600 31 ?SetMode@TMegaPicture@@UAEXGD@Z
function 0x005c8630 53 ?SetMode@TMegaPicture@@UAEXGDD@Z
function 0x005c8680 113 ?CreateObject@TOffLimitsPicture@@SGPAVCObject@@XZ
function 0x005c8720 6 ?GetRuntimeClass@TOffLimitsPicture@@UBEPAUCRuntimeClass@@XZ
function 0x005c8740 28 ??0TOffLimitsPicture@@QAE@XZ
function 0x005c8770 30 ??_GTOffLimitsPicture@@UAEPAXI@Z
function 0x005c87a0 5 ??1TOffLimitsPicture@@UAE@XZ
function 0x005c87c0 37 ?DoPostCreate@TOffLimitsPicture@@UAEXPAVTDocument@@@Z
function 0x005c8800 65 ?Draw@TOffLimitsPicture@@UAEXABVVRect@@@Z
function 0x005c8870 41 ?Free@TOffLimitsPicture@@UAEXXZ
function 0x005c88b0 23 ?SetRgn@TOffLimitsPicture@@UAEXPAPAURegion@@@Z
function 0x005c88e0 110 ?CreateObject@TClickClosePicture@@SGPAVCObject@@XZ
function 0x005c8970 6 ?GetRuntimeClass@TClickClosePicture@@UBEPAUCRuntimeClass@@XZ
function 0x005c8990 25 ??0TClickClosePicture@@QAE@XZ
function 0x005c89c0 30 ??_GTClickClosePicture@@UAEPAXI@Z
function 0x005c89f0 5 ??1TClickClosePicture@@UAE@XZ
function 0x005c8a10 58 ?DoEvent@TClickClosePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
data 0x0070b648 24 ?classTNoHilitePicture@TNoHilitePicture@@2UCRuntimeClass@@B
data 0x0070b660 24 ?classTBackgroundPicture@TBackgroundPicture@@2UCRuntimeClass@@B
data 0x0070b678 24 ?classTColorKeyPicture@TColorKeyPicture@@2UCRuntimeClass@@B
data 0x0070b690 24 ?classTMegaPicture@TMegaPicture@@2UCRuntimeClass@@B
data 0x0070b6a8 24 ?classTOffLimitsPicture@TOffLimitsPicture@@2UCRuntimeClass@@B
data 0x0070b6c0 24 ?classTClickClosePicture@TClickClosePicture@@2UCRuntimeClass@@B
data 0x0070b718 468 ??_7TNoHilitePicture@@6B@
data 0x0070b950 472 ??_7TBackgroundPicture@@6B@
data 0x0070bb88 468 ??_7TColorKeyPicture@@6B@
data 0x0070bdc0 476 ??_7TMegaPicture@@6B@
data 0x0070c000 468 ??_7TOffLimitsPicture@@6B@
data 0x0070c238 468 ??_7TClickClosePicture@@6B@
data 0x0074dbb0 19 ??_C@_0BD@PFLA@TClickClosePicture?$AA@
data 0x0074dbc8 18 ??_C@_0BC@ICP@TOffLimitsPicture?$AA@
data 0x0074dbe0 13 ??_C@_0N@IGDI@TMegaPicture?$AA@
data 0x0074dbf0 17 ??_C@_0BB@CEIM@TColorKeyPicture?$AA@
data 0x0074dc04 20 ??_C@_0BD@OMOJ@TBackgroundPicture?$AA@
data 0x0074dc1c 17 ??_C@_0BB@JMFI@TNoHilitePicture?$AA@
```

No missing rows and no unresolved reconstruction mismatch: all 49 code rows reproduce the
pinned image outside relocation sites in the compiler object; the six data strings are raw
exact and the six runtime-class records are exact outside relocations; the six vtable rows
are fully pointer-masked (0 unmasked bytes) with the reconstructed slot layouts and the
tool's `exact_outside_masks: false` result, as in earlier modules; and the only residuals
are the expected host-link-dependent pointer/call differences in the 46 non-raw-exact
linked functions.


## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added local link stand-in `void TEvent::Process() {}` to `src/host.cpp`. `src/UPictureClasses.cpp` untouched.
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- Before → after (build-a / build-b identical modulo COFF timestamp): object **49/49**
  exact outside relocations (**2498/2498** B, 3 raw exact, 656 reloc B),
  linked **3/49** exact (**85** B; **3/49** padded, **112** B),
  gaps **3/3** exact (48 B, 0 layout diffs),
  data **12/18** exact outside relocs (6 raw exact, 176/176 B, 2892 reloc B);
  0 object-field diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline. Host-link address jitter shifted ±1 byte coincidences on non-exact linked rows (0 exact-linked or unmasked-data regressions).
- Input audit regenerated (`source_files=4`, `source_lines=2094`, `binary_inputs=0`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=5/6` in reference — only `#include "tcommand.h"` new; `empty_bodies` +2 from `TEvent::Process()`). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated
  (`upcl-{a,b}.json`, `-public.json`, `reports-upcl-{a,b}/`, `input_audit_upcl_{private,public}.json`).
- Canonical digests (`upcl-{a,b}-public.json`): `identity.module` `7a9735b09918481175e73c321dae55fdfa5ccead99580aab28bdfe4b64620b4a` (unchanged);
  `build-a` object `3045e36bb80f829ba8a99fb73036fc41661320838e6e77848d5c5b2f4b08d45a`, exe `ac11615ce084fa814c90991eca2ea89ba4d0d30d8b5720caa665d91221971adb`;
  `build-b` object `f14010d38e4d236d7233a6c628024db61f1e03cf482d3e3562a150f75d4191dc`, exe `981bf4bdf81749b3afe95a8d0fd97ff4da6cebfbc59a053da9d196eb3152b3a8`.
