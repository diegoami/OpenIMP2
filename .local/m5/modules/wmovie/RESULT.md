# WMovie.obj module result (private)

Complete: all 16 code members (11 map-named functions plus 5 compiler static-initializer
functions) match the pinned image outside relocation sites in the object (16/16
`exact_outside_relocations`, 753/753 unmasked bytes equal, 336 relocation bytes, 0 missing;
1 raw exact `Draw` at 3 bytes). All 3 data rows match outside relocation masks: the
24-byte runtime-class record has 12/12 unmasked bytes equal, the 11-byte class-name
string is raw exact, and the 464-byte/116-slot vtable is entirely relocation-marked
pointer dwords. Both clean builds agree apart from COFF/PE/map timestamps.

## Placement verification

- `units.py WMovie.obj` reports shift `0xf110` with support 8/12 and an apparent image span
  `0x67bee0..0x67c317`; that vote is a collision (it lands on unrelated functions). The
  real target code was fixed from the target RTTI/vtable/string references and map order:
  - class record `0x007169a8` (map `?classTMovieView` `0x7077b0`), vtable `0x007169c8`
    (map `??_7TMovieView` `0x7077d0`) and name string `0x00753704` (map string
    `0x743350`) all resolve the target `TMovieView`; vtable slot 0 `mov eax, 0x7169a8; ret`
    is at `0x67c740` and slots 56/69/71 point to `0x67c980` / `0x67ca20` / `0x67cb20`.
  - real target code: `0x0067c530..0x0067c5ee` (five unlisted G* initializers) and
    `0x0067c600..0x0067cb51` (the 11 map functions), 1,089 bytes of code in total
    (102 initializer bytes + 987 function bytes). Neighbours: the previous WListExtra
    function ends at `0x67c511`; the next WNetMgr initializer cluster starts at `0x67cb70`.
  - map symbol -> target entry shifts vary from `0xf830` (CreateObject) to `0xf930`
    (HandleMouseDown) because the earlier map build differs in function sizes; order and
    all 12 map code rows (11 unique addresses, `??_E` alias at the `??_G` entry) are
    preserved.
- Map data symbols (3): class record, vtable, string. Target data shifts are `+0xf1f8`
  for the runtime-class record/vtable (rdata) and `+0x103b4` for the string.
- The five initializer functions immediately before `CreateObject` are the standard
  file-scope G* objects (`GPoint` x2, `GRect` x2, `GFlag`); they zero the target BSS
  addresses `0x766b98`, `0x766ba0/4`, `0x766bc8/cc`, `0x766ba8..b4`, `0x766bb8..c4`.
  These BSS globals are defined in the candidate source (56-byte `.bss` in the object)
  and, under the established BSS policy (no file-backed target bytes), are not data rows.
- No other initializers, static wrappers, unlisted stubs, or BSS globals belong to this
  unit.

## Reconstructed source shapes

- `TMovieView : public TPicture`, `IMPLEMENT_DYNCREATE(TMovieView, TPicture)`, object
  size `0x9c`, 116-slot vtable; overrides `GetRuntimeClass` (slot 0), deleting destructor
  (slot 1), `DoPostCreate` (56), `Draw` (69), `HandleMouseDown` (71); non-virtual
  `OpenMovie`, `PlayTheMovie`, `StopMovie`; members `CStr255 field94_` at `+0x94` and
  `CMCIWnd *movie_` at `+0x98`.
- `CreateObject` inlines the constructor (`new 0x9c` + body); ctor calls
  `gSoundPlayer->SoundDisable()`, `gSoundPlayer->StopMusic(1)`, inline
  `AfxGetMainWnd()` cast to `CMainFrame` and `SetBackgroundFillColor(0x1000000)`, then
  `movie_ = 0; field94_ = "";`.
- Destructor writes the `TMovieView` vtable, deletes `movie_` (CMCIWnd dtor + operator
  delete), restores `SetBackgroundFillColor(0x100005f)`, calls
  `gSoundPlayer->SoundEnable()`, then destroys `field94_` and calls `TPicture::~TPicture`.
- `DoPostCreate` calls `TView::DoPostCreate(document)`, obtains
  `GetWindow()->window_` and its `m_hWnd`, then `new CMCIWnd(hwnd)`.
- `Draw` is the 3-byte empty `ret 4`; `OpenMovie` assigns `field94_ = name` (CStr255
  conversion), then returns `movie_ ? movie_->Open(name) : 0` via a local result in `ebx`;
  `PlayTheMovie`/`StopMovie` tail-jump to `CMCIWnd::Play`/`Stop` when `movie_` is set;
  `HandleMouseDown` calls `movie_->Stop()` then forwards to `TView::HandleMouseDown`.
- `decls.h` reuses the established `TPicture`/`TControl`/`TView`/`TEventHandler` layout
  declarations, adds `GPoint`/`GRect`/`GFlag`, the `TSoundPlayer` class (slots 41/42 =
  `SoundEnable`/`SoundDisable`, `StopMusic`), `CMCIWnd` (8 bytes), `CMainFrame`, and
  `TMovieView`.
- `host.cpp` supplies stand-ins for the base classes, `TSoundPlayer`, `CMCIWnd`,
  `CMainFrame` and `gSoundPlayer`; no candidate code.

## Member table (19 rows: 16 code + 3 data)

| # | symbol | target entry | size | object outside relocs / unmasked / reloc bytes | linked result |
|---|--------|--------------|------|-----------------------------------------------|---------------|
| 1 | `_$E145` | 0x0067c530 | 13 | yes, 5/5, 8 | non-exact (address bytes); first diff 3 |
| 2 | `_$E148` | 0x0067c550 | 13 | yes, 5/5, 8 | non-exact; first diff 3 |
| 3 | `_$E151` | 0x0067c570 | 23 | yes, 7/7, 16 | non-exact; first diff 3 |
| 4 | `_$E154` | 0x0067c5a0 | 23 | yes, 7/7, 16 | non-exact; first diff 3 |
| 5 | `_$E157` | 0x0067c5d0 | 30 | yes, 26/26, 4 | non-exact; first diff 24 |
| 6 | `?CreateObject@TMovieView@@SGPAVCObject@@XZ` | 0x0067c600 | 253 | yes, 177/177, 76 | non-exact; first diff 3 |
| 7 | `?GetRuntimeClass@TMovieView@@UBEPAUCRuntimeClass@@XZ` | 0x0067c740 | 6 | yes, 2/2, 4 | non-exact; first diff 1 |
| 8 | `??0TMovieView@@QAE@XZ` | 0x0067c760 | 207 | yes, 139/139, 68 | non-exact; first diff 3 |
| 9 | `??_GTMovieView@@UAEPAXI@Z` | 0x0067c870 | 30 | yes, 22/22, 8 | non-exact; first diff 4 |
| 10 | `??1TMovieView@@UAE@XZ` | 0x0067c8a0 | 169 | yes, 117/117, 52 | non-exact; first diff 3 |
| 11 | `?DoPostCreate@TMovieView@@UAEXPAVTDocument@@@Z` | 0x0067c980 | 119 | yes, 91/91, 28 | non-exact; first diff 9 |
| 12 | `?Draw@TMovieView@@UAEXABVVRect@@@Z` | 0x0067ca20 | 3 | yes, 3/3, 0 | **exact** 3 B (16 B padded) |
| 13 | `?OpenMovie@TMovieView@@QAEDPBD@Z` | 0x0067ca40 | 119 | yes, 87/87, 32 | non-exact; first diff 9 |
| 14 | `?PlayTheMovie@TMovieView@@QAEXXZ` | 0x0067cae0 | 16 | yes, 12/12, 4 | non-exact; first diff 11 |
| 15 | `?StopMovie@TMovieView@@QAEXXZ` | 0x0067cb00 | 16 | yes, 12/12, 4 | non-exact; first diff 11 |
| 16 | `?HandleMouseDown@TMovieView@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 0x0067cb20 | 49 | yes, 41/41, 8 | non-exact; first diff 14 |
| D1 | `?classTMovieView@TMovieView@@2UCRuntimeClass@@B` | 0x007169a8 | 24 | data | linked 0x0043c000; 12/12 unmasked bytes, 12 masked |
| D2 | `??_7TMovieView@@6B@` | 0x007169c8 | 464 | data | linked 0x0043c020; 116 pointer dwords, all 464 bytes masked |
| D3 | `??_C@_0L@JMJI@TMovieView?$AA@` | 0x00753704 | 11 | data | linked 0x00447fb0; raw exact 11/11 |

### Data layouts verified

- `classTMovieView` (`0x7169a8`, 24 B): name `"TMovieView"`, object size `0x9c`,
  schema `0xffff`, create pointer `CreateObject`, base `TPicture::classTPicture`,
  extra 0.
- `TMovieView` vtable (`0x7169c8`, 464 B): 116 slots (0..115), `GetRuntimeClass` slot 0,
  scalar deleting destructor slot 1, `DoPostCreate` slot 56, `Draw` slot 69,
  `HandleMouseDown` slot 71, inherited `TPicture`/`TControl`/`TView`/`TEventHandler`
  slots otherwise.
- Class-name string (`0x753704`, 11 B): `"TMovieView\0"`.

## Evidence summary (`module_evidence.py --pad 16`)

Both builds produce identical counts; target SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (4,024,320 B).

- Object (functions): 16 functions, compared 16/16, missing 0, raw exact 1 (`Draw`),
  exact outside relocations **16/16**, bytes compared 753, bytes equal 753, relocation
  bytes 336.
- Linked (functions): compared 16/16, missing 0, exact 1 (`Draw`, 3 bytes at
  `0x00401d50`), exact with padding 1 (16 padded bytes). All other linked rows contain
  host address/call bytes and are non-exact; first differences are in the table.
- Gaps: compared 1/1, exact 1/1, exact bytes 16, layout differences 0 (gap after `Draw`).
- Data: 3 objects, missing 0, bytes compared 23, bytes equal 23, raw exact 1 (string),
  exact outside relocations 2 (class record + string), relocation bytes 476. The
  464-byte vtable is 100% relocation-marked pointer dwords (0 unmasked bytes compared;
  tool reports `exact_outside_masks: false` by the same rule as previous modules).
- Linked member addresses (both builds): code initializers `0x4017e0`, `0x401800`,
  `0x401820`, `0x401850`, `0x401880`; `CreateObject` `0x4018b0`, `GetRuntimeClass`
  `0x401a70`, ctor `0x401a90`, `??_G` `0x401ba0`, dtor `0x401bd0`, `DoPostCreate`
  `0x401cb0`, `Draw` `0x401d50`, `OpenMovie` `0x401d70`, `PlayTheMovie` `0x401e10`,
  `StopMovie` `0x401e30`, `HandleMouseDown` `0x401e50`; data class record `0x43c000`,
  vtable `0x43c020`, string `0x447fb0`.
- Module identity digest (same both):
  `4f7ffe24592e476f85a2bb69c789956a087ec52c517909dad24766756f9cb086`.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, tags `wmv-a` and `wmv-b` at least 4
seconds apart, in isolated `D:\wmv` staging (`D:\wmv\tmp`), into clean output directories
and copied to `build-a/` and `build-b/`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `WMovie.obj` | 19,233 | `c246acc0af65690e421374bf09e265720033cb1c9775a9424fb36ce9ef521bac` | `20c6591aae6b82df2cb5595d1983dd2b582ad979d167d532510558c34e6ae0bd` |
| `host.obj` | 58,754 | `0cfceb640dc7b89a484ff806a2fbe3058ab5488033d981559592f4a2ae115683` | `e0e9218b19655aaf4461edb66e472d9a56f24f0717f75e35bea76d7837a55de3` |
| `host.exe` | 337,408 | `1293b8df4b03b4d39cd4ca85e1d8d3069e883ecfca04e1591b6401202af08b28` | `b4213ee23f3b3a1f652d80a780d408c8946219e7986ac5f4cab4e0d6d16bcb64` |
| `host.map` | 306,333 | `00f302fca78363da1608e311e9522a1e26d6d2daf314eeb62bf5019d05e85cfe` | `992ab60fb0260ecaf66deb316684a871254832b4a90079494d0c38039761ba87` |

Byte comparison: `WMovie.obj` and `host.obj` differ only at byte 4 (COFF timestamp);
`host.exe` differs only at byte 184 (PE timestamp); `host.map` differs only at offsets
30, 50, 51 (timestamp text); `cl.log`, `cl3.log` and `link.log` are identical.

Build-a identity object `c246acc0af65690e421374bf09e265720033cb1c9775a9424fb36ce9ef521bac`,
build/image `1293b8df4b03b4d39cd4ca85e1d8d3069e883ecfca04e1591b6401202af08b28`;
build-b identity object `20c6591aae6b82df2cb5595d1983dd2b582ad979d167d532510558c34e6ae0bd`,
build/image `b4213ee23f3b3a1f652d80a780d408c8946219e7986ac5f4cab4e0d6d16bcb64`.

## Input audit

`tools/input_audit.py` over `.local/m5/modules/wmovie/src` with the pinned target searched
for copied bytes/strings: 3 source files, 1,787 lines, 0 binary inputs, 11 placeholder
marker lines, 135 empty bodies, 47 constant-return bodies, 0 byte arrays, 0 hex string
literals, 0 number arrays, 0 inline assembly lines, 0 sequences/bytes found in the
reference, 5 string literals (all in the reference: 2 header-path strings in `decls.h`,
3 class-name strings in generated `host.cpp`; `WMovie.cpp` has 0 literals). Per file:

- `src/WMovie.cpp`: 71 lines, 0 markers, 1 empty body (`Draw`, target is a 3-byte ret),
  0 constant returns, 0 strings.
- `src/decls.h`: 963 lines, 3 markers, 17 empty inline bodies, 0 constant returns, 2
  header-path string literals (both in the reference).
- `src/host.cpp`: 753 lines, 8 markers, 117 empty link stubs, 47 constant-return stubs,
  3 class-name string literals (all in the reference).

Audit files: `.local/evidence/modules/input_audit_wmovie_private.json` and
`.local/evidence/modules/input_audit_wmovie_public.json`.

## Ledger expectation

Expected coverage rows (16 code rows including five unlisted initializers, 3 data rows;
`??_E` alias shares the `??_G` entry, and the five initializers precede the first map
function in the target):

```
function 0x0067c530 13   _$E145
function 0x0067c550 13   _$E148
function 0x0067c570 23   _$E151
function 0x0067c5a0 23   _$E154
function 0x0067c5d0 30   _$E157
function 0x0067c600 253  ?CreateObject@TMovieView@@SGPAVCObject@@XZ
function 0x0067c740 6    ?GetRuntimeClass@TMovieView@@UBEPAUCRuntimeClass@@XZ
function 0x0067c760 207  ??0TMovieView@@QAE@XZ
function 0x0067c870 30   ??_GTMovieView@@UAEPAXI@Z
function 0x0067c8a0 169  ??1TMovieView@@UAE@XZ
function 0x0067c980 119  ?DoPostCreate@TMovieView@@UAEXPAVTDocument@@@Z
function 0x0067ca20 3    ?Draw@TMovieView@@UAEXABVVRect@@@Z
function 0x0067ca40 119  ?OpenMovie@TMovieView@@QAEDPBD@Z
function 0x0067cae0 16   ?PlayTheMovie@TMovieView@@QAEXXZ
function 0x0067cb00 16   ?StopMovie@TMovieView@@QAEXXZ
function 0x0067cb20 49   ?HandleMouseDown@TMovieView@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z
data     0x007169a8 24   ?classTMovieView@TMovieView@@2UCRuntimeClass@@B
data     0x007169c8 464  ??_7TMovieView@@6B@
data     0x00753704 11   ??_C@_0L@JMJI@TMovieView?$AA@
```

Expected status: **complete**. All 16 code members are exact outside relocation sites in
the compiler object; all 3 data rows are accounted for and equal outside relocation masks
(23/23 unmasked bytes; the vtable is relocation-only). The BSS globals are not data rows
because the target has no file-backed bytes for them.

## Unresolved mismatches

None known for the module scope: 16/16 code members exact outside relocations in the
object (0 missing), 3/3 data rows represented with layouts/values matching outside
relocation masks, and both builds identical apart from timestamps. The only non-exact
linked bytes are expected host-link address relocations; the single linked gap after
`Draw` is exact (16/16 bytes).

## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added local link stand-in `void TEvent::Process() {}` to `src/host.cpp`.
  `src/WMovie.cpp` untouched.
- All 5 `_$E` labels shifted +1 (`_$E145→146`, `148→149`, `151→152`, `154→155`, `157→158`);
  `members.json` regenerated via `members.py`.
- Before → after (build-a / build-b identical modulo timestamps): object **16/16** exact
  outside relocations (753/753 B, 1 raw exact, 336 reloc B), linked **1/16** exact
  (3 B; 1/16 padded, 16 B), gaps **1/1** exact (16 B, 0 layout diffs), data **3/3**
  (2 exact outside relocs, 1 raw exact, 23/23 B, 476 reloc B); 0 object-field diffs and
  0 summary diffs against stored `wmovie-a.json`, 0 length changes.
- Input audit clean (`source_files=4`, 0 binary inputs, 0 byte/hex/number arrays, 0 inline
  asm, 0 reference sequences/bytes; the single new string literal not in the target binary
  is the `#include "tcommand.h"` header name in `decls.h`). Drift check `hunt_drift.py`
  OK ×2. Canonical evidence regenerated (`wmovie-{a,b}.json`, `-public.json`,
  `reports-wmovie-{a,b}/`, `input_audit_wmovie_{private,public}.json`).
