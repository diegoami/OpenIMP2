# UBehaviorClasses.obj module result (private)

Complete: all 20 code members match the pinned image outside relocation sites in the
object (20/20, 981/981 unmasked bytes equal), all 9 map data objects are accounted for
(6 exact outside relocation sites, 3 vtable rows fully relocation-covered), nothing is
missing, and the two clean builds agree apart from timestamps.

## File inventory

- `.local/m5/modules/ubehaviorclasses/src/decls.h` — private class models and link
  declarations (TObject/TEventHandler/TEvent/TBehavior/TView/TControl/TStaticText/
  TCursorView/CStr255/VRect/RGBColor/SimpleVPoint plus the three unit classes)
- `.local/m5/modules/ubehaviorclasses/src/UBehaviorClasses.cpp` — candidate definitions
  in target object order
- `.local/m5/modules/ubehaviorclasses/src/host.cpp` — link stand-ins for other modules'
  classes, virtuals, globals and functions, plus a small main; no candidate code
- `.local/m5/modules/ubehaviorclasses/compile.sh`, `build.sh` — isolated `D:\ub`
  staging, `D:\ub\tmp` temp, tags `ub-a`/`ub-b`, flags `/nologo /W3 /GX /MT /c` plus
  `/O2 /Ob2`, standard `nafxcw.lib winmm.lib user32.lib` link line
- `.local/m5/modules/ubehaviorclasses/members.py`, `members.json` — 20 function rows +
  9 data rows
- `.local/m5/modules/ubehaviorclasses/build-a/`, `build-b/` — copied build outputs

Evidence (`.local/evidence/modules/`):
- `ubehaviorclasses-a.json`, `ubehaviorclasses-a-public.json`, `ubehaviorclasses-b.json`,
  `ubehaviorclasses-b-public.json`
- `reports-ubehaviorclasses-a/` (20 linked reports), `reports-ubehaviorclasses-b/`
- `input_audit_ubehaviorclasses_private.json`, `input_audit_ubehaviorclasses_public.json`

## Placement and reconstructed source shapes

- `units.py UBehaviorClasses.obj`: map-to-image code shift `0x5450`, support 23/23; image
  `0x4cf0f0..0x4cf84e` (1886 B), 20 listed entries, bodies 1301 B; 23 code symbols
  (14 public + 9 COMDAT: `??_G`/`??_E`/`??1` for each class) and 9 data symbols.
- No initializers or static-destructor wrappers belong to this unit: the first entry is
  `?CreateObject@THotspotBehavior@@SGPAVCObject@@XZ` at `0x4cf0f0`; the preceding entries
  (`0x4cf000..0x4cf0de`) belong to the previous unit and the first following entry
  (`0x4cf880`) to the next unit.
- Three classes derive directly from `TBehavior` (class records base `TBehavior`; schema
  `0xFFFF`):
  - `THotspotBehavior`, sizeof `0x10`, 15-slot vtable (slot 14 `DoSetCursor`). Its
    `DoSetCursor` picks the owner when its id is `GOLD`/`main` and otherwise its
    `superview_`, allocates a `TEvent` (0x14 B) setting both +4 and +8 to `0x6b`, sender
    to `owner_`, handler to that view, and calls `view->PostAnEvent` (slot 13).
  - `TInfoBarBehavior`, sizeof `0x28`, 16-slot vtable (`IInfoBarBehavior` slot 14,
    `DoSetCursor` slot 15): `CStr255 text_` at +0x10, `VRect bounds_` at +0x14,
    `unsigned long id_` at +0x24. The ctor initializes `id_(0)`. `IInfoBarBehavior` sets
    `ident_ = 'infB'`, obtains the frame into `bounds_`, stores `text_ = text`, and when
    `view->HandlesCursor()` (slot 52) is false creates a new `TView` child via
    `IView(0, view, gZeroVPoint, view->extent_, 0, 0, 0)`, sets `id_ = 'dumy'`,
    `ViewEnable(1, 0)`, `Show(0, 0)`, then adds this behavior to the view. `DoSetCursor`
    uses `gCursorView` (`ShowHotText(text_, bounds_)`, `SetHotTextId(id_)`), focuses the
    owner, and when `EmptyRgn(region)` calls
    `SetRectRgn(region, 0, 0, gGameResolution.x, gGameResolution.y)`.
  - `TDropShadowTextBehavior`, sizeof `0x14`, 14-slot vtable (`Draw` overrides slot 13):
    `RGBColor color_` at +0x10. `IDropShadowTextBehavior` stores `color_` and sets
    `IBehavior('drop')`. `Draw` sets `SetIfColor(color_)`, reads the owner view's text via
    slot 117 into a local `CStr255`, then in a nested block takes `ControlArea` (slot 106)
    into a local `VRect rect`, decrements `top`, `bottom`, `left`, `right`, and calls
    `ImageText((char *)(const char *)text, text.GetLength(), rect, view->just_)` (slot
    118). The nested block is required to reproduce the target instruction schedule.
- All three destructors are implicit (`??1` COMDAT bodies write only the final base vtable
  store; `TInfoBarBehavior`'s has an EH frame destroying `text_` at +0x10).
- Data rows (actual image addresses; map-section shifts are not uniform across units):
  records `?classTHotspotBehavior` `0x6f9550`, `?classTInfoBarBehavior` `0x6f9568`,
  `?classTDropShadowTextBehavior` `0x6f9580` (24 B each); vtables `??_7THotspotBehavior`
  `0x6f95c8` (60 B), `??_7TInfoBarBehavior` `0x6f9610` (64 B),
  `??_7TDropShadowTextBehavior` `0x6f9660` (56 B); strings
  `"TDropShadowTextBehavior"` `0x748350` (24 B), `"TInfoBarBehavior"` `0x74836c` (17 B),
  `"THotspotBehavior"` `0x748380` (17 B).

## Member table (29 rows: 20 code + 9 data)

| # | name | entry | size | kind | object relocs / unmasked comparison |
|---|------|-------|------|------|------------------------------------|
| 1 | `?CreateObject@THotspotBehavior@@SGPAVCObject@@XZ` | 0x004cf0f0 | 80 | code | 7 relocs, 52/52 B equal |
| 2 | `?GetRuntimeClass@THotspotBehavior@@UBEPAUCRuntimeClass@@XZ` | 0x004cf160 | 6 | code | 1 reloc, 2/2 B equal |
| 3 | `??0THotspotBehavior@@QAE@XZ` | 0x004cf180 | 18 | code | 2 relocs, 10/10 B equal |
| 4 | `??_GTHotspotBehavior@@UAEPAXI@Z` | 0x004cf1b0 | 30 | code | 2 relocs, 22/22 B equal |
| 5 | `??1THotspotBehavior@@UAE@XZ` | 0x004cf1e0 | 7 | code | 1 reloc, 3/3 B equal |
| 6 | `?DoSetCursor@THotspotBehavior@@UAEDABVSimpleVPoint@@PAPAURegion@@@Z` | 0x004cf200 | 100 | code | 2 relocs, 92/92 B equal |
| 7 | `?CreateObject@TInfoBarBehavior@@SGPAVCObject@@XZ` | 0x004cf290 | 120 | code | 9 relocs, 84/84 B equal |
| 8 | `?GetRuntimeClass@TInfoBarBehavior@@UBEPAUCRuntimeClass@@XZ` | 0x004cf330 | 6 | code | 1 reloc, 2/2 B equal |
| 9 | `??0TInfoBarBehavior@@QAE@XZ` | 0x004cf350 | 81 | code | 7 relocs, 53/53 B equal |
| 10 | `??_GTInfoBarBehavior@@UAEPAXI@Z` | 0x004cf3d0 | 30 | code | 2 relocs, 22/22 B equal |
| 11 | `??1TInfoBarBehavior@@UAE@XZ` | 0x004cf400 | 62 | code | 6 relocs, 38/38 B equal |
| 12 | `?IInfoBarBehavior@TInfoBarBehavior@@UAEXVCStr255@@PAVTView@@@Z` | 0x004cf450 | 235 | code | 10 relocs, 195/195 B equal |
| 13 | `?DoSetCursor@TInfoBarBehavior@@UAEDABVSimpleVPoint@@PAPAURegion@@@Z` | 0x004cf580 | 128 | code | 8 relocs, 96/96 B equal |
| 14 | `?CreateObject@TDropShadowTextBehavior@@SGPAVCObject@@XZ` | 0x004cf620 | 113 | code | 8 relocs, 81/81 B equal |
| 15 | `?GetRuntimeClass@TDropShadowTextBehavior@@UBEPAUCRuntimeClass@@XZ` | 0x004cf6c0 | 6 | code | 1 reloc, 2/2 B equal |
| 16 | `??0TDropShadowTextBehavior@@QAE@XZ` | 0x004cf6e0 | 32 | code | 2 relocs, 24/24 B equal |
| 17 | `??_GTDropShadowTextBehavior@@UAEPAXI@Z` | 0x004cf710 | 30 | code | 2 relocs, 22/22 B equal |
| 18 | `??1TDropShadowTextBehavior@@UAE@XZ` | 0x004cf740 | 7 | code | 1 reloc, 3/3 B equal |
| 19 | `?IDropShadowTextBehavior@TDropShadowTextBehavior@@QAEXURGBColor@@@Z` | 0x004cf760 | 20 | code | 1 reloc, 16/16 B equal |
| 20 | `?Draw@TDropShadowTextBehavior@@UAEXABVVRect@@@Z` | 0x004cf790 | 190 | code | 7 relocs, 162/162 B equal |
| 21 | `?classTHotspotBehavior@THotspotBehavior@@2UCRuntimeClass@@B` | 0x006f9550 | 24 | data | 3 relocs, 12/12 unmasked B equal |
| 22 | `?classTInfoBarBehavior@TInfoBarBehavior@@2UCRuntimeClass@@B` | 0x006f9568 | 24 | data | 3 relocs, 12/12 unmasked B equal |
| 23 | `?classTDropShadowTextBehavior@TDropShadowTextBehavior@@2UCRuntimeClass@@B` | 0x006f9580 | 24 | data | 3 relocs, 12/12 unmasked B equal |
| 24 | `??_7THotspotBehavior@@6B@` | 0x006f95c8 | 60 | data | 15 pointer slots, all link-dependent |
| 25 | `??_7TInfoBarBehavior@@6B@` | 0x006f9610 | 64 | data | 16 pointer slots, all link-dependent |
| 26 | `??_7TDropShadowTextBehavior@@6B@` | 0x006f9660 | 56 | data | 14 pointer slots, all link-dependent |
| 27 | `??_C@_0BI@OJAL@TDropShadowTextBehavior?$AA@` | 0x00748350 | 24 | data | raw exact |
| 28 | `??_C@_0BB@IODI@TInfoBarBehavior?$AA@` | 0x0074836c | 17 | data | raw exact |
| 29 | `??_C@_0BB@KBKO@THotspotBehavior?$AA@` | 0x00748380 | 17 | data | raw exact |

Relocation totals for the 20 functions: 320 bytes over 80 relocation sites
(per-function counts 7,1,2,2,1,2,9,1,7,2,6,10,8,8,1,2,2,1,1,7).

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest:
  `df24fa5870471fa08d1bd316a8979d2c5a251e40596b2ed6088717aa59b973ee`
- Object (functions): 20 functions, compared 20/20, missing 0, exact outside
  relocations 20/20, raw exact 0, bytes compared 981, equal 981, relocation bytes 320.
- Linked (functions): compared 20/20, missing 0, exact 0/20, exact bytes 0, exact with
  padding 0/20. Every function contains at least one link-dependent address relocation,
  so no linked function is raw exact in the host link (expected).
- Gaps: compared 0, exact 0, exact bytes 0, layout differences 0 (no linked-exact slots
  to carry padding/filler comparison).
- Data: 9 objects, missing 0, bytes compared 94, equal 94, raw exact 3 (the three strings),
  exact outside relocations 6 (3 class records + 3 strings), relocation bytes 216.
  The 3 vtables are entirely relocation-marked pointer dwords (180 B masked, 0 unmasked
  bytes compared), so the tool reports `exact_outside_masks: false` for them by definition;
  their slot counts/order and all pointer targets outside relocations match the target
  class/vtable layout, matching the Disclaimer/McWindow/McAppUI/UFuzzy vtable precedent.
- Linked member addresses (both builds): code
  `CreateObject/THotspotBehavior` 0x402020, `GetRuntimeClass/THotspotBehavior` 0x4020f0,
  ctor 0x402110, `??_G` 0x402140, dtor 0x402170, `DoSetCursor` 0x4021e0,
  `CreateObject/TInfoBarBehavior` 0x4022c0, `GetRuntimeClass/TInfoBarBehavior` 0x402380,
  ctor 0x4023a0, `??_G` 0x402420, dtor 0x402450, `IInfoBarBehavior` 0x4024a0,
  `DoSetCursor/TInfoBarBehavior` 0x4025f0, `CreateObject/TDropShadowTextBehavior` 0x402690,
  `GetRuntimeClass/TDropShadowTextBehavior` 0x402730, ctor 0x402750, `??_G` 0x402780,
  dtor 0x4027b0, `IDropShadowTextBehavior` 0x4027d0, `Draw` 0x402800;
  data `classTHotspotBehavior` 0x43f000, `classTInfoBarBehavior` 0x43f018,
  `classTDropShadowTextBehavior` 0x43f030, vtable Hotspot 0x43f058, vtable InfoBar
  0x43f0d0, vtable DropShadow 0x43f120, `"TDropShadowTextBehavior"` 0x44bfb0,
  `"TInfoBarBehavior"` 0x44bfcc, `"THotspotBehavior"` 0x44bfe0.

## Two-build comparison

- `build-a/UBehaviorClasses.obj`: 16,758 bytes, SHA-256
  `e727003248b99355404717886bd38f6478253267ed5618e40cc50d44ed4da81d`
- `build-b/UBehaviorClasses.obj`: 16,758 bytes, SHA-256
  `069cf90b928613bffe0154b8addb0168c571d4844bb9abcadf57738a10950adb`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 355,840 bytes, SHA-256
  `2aa406f7b8849c3de38025129d81a8380df0c07244bceef9cb7f21c1f0007d4c`
- `build-b/host.exe`: 355,840 bytes, SHA-256
  `daed3a6f675e47f40e5476f3461f6ebfa5f2b2d1fa3101e3c09cded90dadd543`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.obj` 132,803 bytes SHA-256
  `01330346c1f3ab6caa4d41e262c066731a108bb31fb9645d3f596f4eb6acf29c`;
  `build-b/host.obj` SHA-256
  `9622ae7411358ac0b38e6067a273e64c497d1638af17732c6dfd17be9413fb3e`
  (differs only at byte 4 timestamp)
- `build-a/host.map` 328,004 bytes SHA-256
  `191727700826ebb99e3fb285119ca7a77d722baed57661aedbafc6f1d9a2b95f`;
  `build-b/host.map` SHA-256
  `9fc6885d14ba19f5d645f931d72af72e62e9543d46f1a400d5068cba2600d454`
  (differs only at map timestamp text bytes 30 and 51)
- Builds were run with /O2 /Ob2 and separated by 4 seconds.

## Input audit

Public summary (`input_audit_ubehaviorclasses_public.json`): 3 source files, 2,439 lines,
0 binary inputs, 0 placeholder marker lines, 0 byte arrays, 0 hex string literals, 0
number arrays, 0 inline assembly lines, 0 sequences/bytes found in the reference; 253
empty bodies and 75 constant-return bodies (all stand-ins in the generated host/class
declarations); 13 string literals, all 13 in the reference (the 2 tool-header paths in
`decls.h` and the 11 base-class name literals in `host.cpp`'s runtime-class records).
Per-file private listing: `src/UBehaviorClasses.cpp` 87 lines (0 markers, 3 empty class
ctor bodies, 0 constant returns, 0 strings, no reference sequences),
`src/decls.h` 891 lines (0 markers, 16 empty inline bodies, 2 header path strings),
`src/host.cpp` 1,461 lines (0 markers, 234 empty stub bodies, 75 constant-returning
stand-ins, 11 class-name strings). No reference bytes or string literals are embedded in
the candidate.

## Exact ledger expectation

Expected coverage rows, all in this unit's scope (no missing rows; every compared object
member has first difference `None`):

```
function 0x004cf0f0 80  ?CreateObject@THotspotBehavior@@SGPAVCObject@@XZ
function 0x004cf160 6   ?GetRuntimeClass@THotspotBehavior@@UBEPAUCRuntimeClass@@XZ
function 0x004cf180 18  ??0THotspotBehavior@@QAE@XZ
function 0x004cf1b0 30  ??_GTHotspotBehavior@@UAEPAXI@Z
function 0x004cf1e0 7   ??1THotspotBehavior@@UAE@XZ
function 0x004cf200 100 ?DoSetCursor@THotspotBehavior@@UAEDABVSimpleVPoint@@PAPAURegion@@@Z
function 0x004cf290 120 ?CreateObject@TInfoBarBehavior@@SGPAVCObject@@XZ
function 0x004cf330 6   ?GetRuntimeClass@TInfoBarBehavior@@UBEPAUCRuntimeClass@@XZ
function 0x004cf350 81  ??0TInfoBarBehavior@@QAE@XZ
function 0x004cf3d0 30  ??_GTInfoBarBehavior@@UAEPAXI@Z
function 0x004cf400 62  ??1TInfoBarBehavior@@UAE@XZ
function 0x004cf450 235 ?IInfoBarBehavior@TInfoBarBehavior@@UAEXVCStr255@@PAVTView@@@Z
function 0x004cf580 128 ?DoSetCursor@TInfoBarBehavior@@UAEDABVSimpleVPoint@@PAPAURegion@@@Z
function 0x004cf620 113 ?CreateObject@TDropShadowTextBehavior@@SGPAVCObject@@XZ
function 0x004cf6c0 6   ?GetRuntimeClass@TDropShadowTextBehavior@@UBEPAUCRuntimeClass@@XZ
function 0x004cf6e0 32  ??0TDropShadowTextBehavior@@QAE@XZ
function 0x004cf710 30  ??_GTDropShadowTextBehavior@@UAEPAXI@Z
function 0x004cf740 7   ??1TDropShadowTextBehavior@@UAE@XZ
function 0x004cf760 20  ?IDropShadowTextBehavior@TDropShadowTextBehavior@@QAEXURGBColor@@@Z
function 0x004cf790 190 ?Draw@TDropShadowTextBehavior@@UAEXABVVRect@@@Z
data     0x006f9550 24  ?classTHotspotBehavior@THotspotBehavior@@2UCRuntimeClass@@B
data     0x006f9568 24  ?classTInfoBarBehavior@TInfoBarBehavior@@2UCRuntimeClass@@B
data     0x006f9580 24  ?classTDropShadowTextBehavior@TDropShadowTextBehavior@@2UCRuntimeClass@@B
data     0x006f95c8 60  ??_7THotspotBehavior@@6B@
data     0x006f9610 64  ??_7TInfoBarBehavior@@6B@
data     0x006f9660 56  ??_7TDropShadowTextBehavior@@6B@
data     0x00748350 24  ??_C@_0BI@OJAL@TDropShadowTextBehavior?$AA@
data     0x0074836c 17  ??_C@_0BB@IODI@TInfoBarBehavior?$AA@
data     0x00748380 17  ??_C@_0BB@KBKO@THotspotBehavior?$AA@
```

Ledger build expectation (no ledger edited here): 20 code rows total 1,301 bytes, all
`approximate` because none is linked-raw-exact in the host link (each has link-dependent
relocations; labels carry the object comparison counts above); 3 string data rows exact
(58 B); 3 class records approximate data (12/12 outside 3 relocs each, 72 B total); 3
vtables approximate data (15/16/14 slots all link-dependent, 180 B total); total scope
1,611 B. No gap/padding rows are emitted because linked-exact code is 0 and gap
comparison is 0. There are no unresolved member mismatches; the only residuals are the
expected link-dependent host addresses (linked raw exact 0/20) and the fully masked
vtable data rows (`exact_outside_masks: false` with 0 unmasked bytes by definition).

## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Re-spelled `THotspotBehavior::DoSetCursor` in `src/UBehaviorClasses.cpp`
  to the canonical `TEvent` field names (`eventNumber_`, `identifier_`, `source_`, `context_`,
  identical offsets, no cast needed since `TView : public TEventHandler`). Added local link
  stand-in `void TEvent::Process() {}` to `src/host.cpp`.
- No `_$E` rows in `members.json` (unchanged).
- Before → after (build-a / build-b identical modulo timestamps): object **20/20** exact
  outside relocations (981/981 B, 0 raw exact, 320 reloc B), linked **0/20** exact (0 B,
  0 padded), gaps **0/0**, data **9/9** (6 exact outside relocs, 3 raw exact, 94/94 B,
  216 reloc B); all 29 code functions in `UBehaviorClasses.obj` have identical code bytes
  and identical real relocation targets modulo internal `$L*` label numbering (adding
  `TEvent::Process()` shifted host-linked vtable addresses by +8 B in `.rdata`, causing
  expected 1-byte host-relocation pointer-byte coincidences in 3 dtors and 3 vtables).
- Input audit clean (`source_files=4`, 0 placeholder markers, 0 binary inputs, 0 byte/hex/
  number arrays, 0 inline asm, 0 reference sequences/bytes; the single new string literal
  not in the target binary is the `#include "tcommand.h"` header name in `decls.h`). Drift
  check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`ubehaviorclasses-{a,b}.json`,
  `-public.json`, `reports-ubehaviorclasses-{a,b}/`,
  `input_audit_ubehaviorclasses_{private,public}.json`).
