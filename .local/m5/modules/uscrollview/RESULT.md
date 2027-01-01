# UScrollView.obj module result (private, partial)

Partial reconstruction of `UScrollView.obj` (`TScrollView`, `TScrollBarView`,
`TScrollerButton`) as pure C++ under `.local/m5/modules/uscrollview/`.

31 of the 34 code rows (3 initializers plus 28 of 31 named functions) reproduce the
pinned target image outside relocation sites exactly in the VC 5.0 SP3 object
(3,549/3,730 unmasked bytes equal, 548 relocation bytes, 0 missing members).
This follow-up recovered the source's `QDClipRgn` guard used by `HandleDraw`, which
raises that member from 77/196 to 124/196 unmasked bytes and restores the target's
three-state EH frame/unwind map (states 0/1 for `CRgn`, state 2 for `QDClipRgn`);
it also retuned the unused-declaration population (to 79 names) so all 28 exact
named functions, including `ScrollRelative` and `SetThumb`, remain exact.

A second follow-up session (2026-12-30) re-verified the state, rebuilt `uscr-a` /
`uscr-b` cleanly from the unchanged source (row-for-row identical counts, data rows
unchanged, evidence and input audit regenerated) and made one further scheduling
discovery while failing to close the residuals: declaring `QDClipRgn clip(dc)`
*before* the inner `CRgn` block makes VC 5.0 SP3 emit exactly the target's early
`mov edi,[esp+0x34]` / `mov [esp+0x34],edi` pair (the `dc` load and guard
construction store hoisted above the `CRgn` initialisation) — but it also gives the
guard its own EH state transition (an extra state store and different state
numbering), so the frame no longer matches; the target's unwind map (state 0/1 →
`??1CRgn`, state 2 → `??1QDClipRgn`, extracted from both FuncInfos) confirms the
original declares the guard *after* the block, EH-wise, while its back end still
schedules the store early. No source shape tried produced both at once.

## Round 2 (2026-12-30, second pass)

State re-verified and rebuilt; counts unchanged (31/34, 0 missing, data rows
103/103 unmasked-equal, 7/9 data rows exact outside relocations, both vtables
masked). Cross-module input: the UTextClasses effort hit the same `QDClipRgn`
paradox in `TDropShadowText::Draw` and proved from the scope table that the guard
is EH-declared after the `CRgn` block while the constructor store is scheduled
early, and that VC 5.0's DSE keeps constructor stores but eliminates dead
non-constructor stores. Round-2 experiments, all rejected (the best state remains
the round-1 source, untouched):

- `HandleDraw`: guard declared before the block **in the same scope, no braces**
  (`QDClipRgn clip(dc); CRgn rgn; ...`) — VC 5.0 still gives the guard its own EH
  state store (`mov dword [esp+0x28],0` right after the guard store) plus byte-wide
  state stores, 84/196, rejected; the destruction order (rgn then clip) is correct
  in this shape, so the blocker is purely the extra arming transition. Nested block
  around clip + base call (81/200, rejected); `QDClipRgn` constructor moved
  out-of-line into the .cpp (perturbs `ScrollRelative`/`SetThumb` file-wide,
  29/34, rejected — class-level file-scope state is load-bearing like the gD
  population). Working notes: the target's early pair is `mov edi,[esp+0x34]`
  (dc load) immediately after `GetQDExtent` followed by the guard store interleaved
  between the `CRgn` constructor's two stores — a latency-fill scheduling pattern
  that our compilation does not reproduce for any guard-after-block source.
- `DoMouseCommand`: named per-branch `short dy` extent locals (DoMouseCommand
  unchanged 234/244 but breaks `SetThumb` unit-wide, 88/90, rejected);
  `0 - (short)...` subtraction form for the negated branch (identical code, no
  change). Confirmed the two visible differences are one allocator decision (the
  extent-temporary register at 0x91 sets the scratch cycle that the base-call
  argument loads then follow).
- `TrackMouse`: computing `now` first and `y` second (the target's allocator
  gives `now`→`edi` and our build matches that flip, but the build then keeps `y`
  in a volatile `ax` because its definition no longer crosses the `TickCount`
  calls — the target's `y`→`ebx` requires the load to be hoisted above the calls,
  which VC 5.0 does not do for this shape, 448/570, rejected); the same with the
  `(short)c.y - 8` split form (identical to the previous, rejected); `long now = 0`
  first-reference trick (the init is DSE-eliminated as UTextClasses predicted, but
  the assignment order does not flip, no change); an 80th differently-named
  declaration and two extra leading declarations (break `SetThumb` /
  `ScrollRelative`, rejected — 79 `int` names stays the only known-good
  population). New working theory recorded for the next pass: the target's
  callee-saved pool order (`ebx` before `edi` for this function) is the
  "scheduler-state trigger" — the same source yields `y`→`ebx`/`now`→`edi` in the
  target and `y`→`edi`/`now`→`ebx` in our build, and no file-scope or in-function
  knob tried so far flips the pool.

Three named functions remain partial with semantic matches that differ only in
compiler instruction scheduling / register allocation / EH code motion:

- `?HandleDraw@TScrollView@@UAEXABVVRect@@PAVCDC@@@Z` (`0x005eb420`, 256 B) —
  124/196 unmasked bytes equal, 15 relocation sites, first unmasked difference at
  offset 0x5c (target **92**); the target has the same instruction sequence and
  the same three unwind actions/states, but schedules the `QDClipRgn clip(dc)`
  construction store and `dc` load earlier (before the `CRgn` block) and places
  `mov ecx,edi` before `push eax` at the `SelectClipRgn` call. Scoped/unscoped
  `CRgn`, local pointer/reference/assignment forms, `QDClipRgn` constructor forms,
  guard placements, alias/inline-helper forms and declaration/flag variants were
  tried; none changed the target compiler's scheduling of this straight-line block.
  A second targeted pass also tried early local `CDC *` copies, `const`/reference and
  `__fastcall` inline setup helpers, `QDClipRgn` constructor forms, and reordering /
  re-declaring class members; every variant canonicalized back to the same 124/196
  scheduling state. The 2026-12-30 pass added: guard-before-block (the exact target
  store scheduling appears, but the EH state map changes — 88/196, rejected),
  guard-declared-before-block with a default constructor and a post-block `clip = dc`
  assignment (EH liveness follows the declaration — 88/196), and a `QDClipRgn`
  constructor rewritten from mem-initialiser to body assignment (no change, 124/196).
- `?DoMouseCommand@TScrollBarView@@UAEXAAVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z`
  (`0x005eba80`, 264 B) — 234/244 unmasked bytes equal, 5 relocation sites, first
  unmasked difference at offset 0x93 (147, target `ax` vs build `dx`); the two
  short extent temporaries use `dx` instead of target `ax`, and the base-call
  `where` copy uses a rotated scratch-register order (`eax/ecx/edx` vs target
  `ecx/edx/eax`). Source-shape variants (locals, aliases, references, casts,
  statement order/scope, `CRect` forms, inline helpers, declaration types and
  compiler flags/toolchains) left this register allocation unchanged. A second pass
  added inline wrappers around `ScrollRelative`/the base call, empty inline probes
  with `point`/`event`/`where`, and class member-order variations; the DMC register
  coloring remained identically at 234/244. The 2026-12-30 pass confirmed the two
  differences are one allocator decision: the extent load at 0x91 picks `eax` when
  the whole scratch cycle starts one register earlier, and the base-call loads then
  follow cyclically (`eax,ecx,edx` vs target `ecx,edx,eax`); per-branch
  `TScrollView *view` locals and redundant-cast forms were tried and rejected
  (per-branch locals also perturb `SetThumb` unit-wide — 88/90).
- `?TrackMouse@TScrollBarView@@UAEXW4TrackPhase@@AAVSimpleVPoint@@11D@Z`
  (`0x005ebe10`, 610 B including the in-function jump-table block) —
  470/570 unmasked bytes equal, 10 relocation sites, first unmasked difference at
  offset 0x08; the phase-1/phase-2 ratio/range/Locate blocks match target register
  use with local `TView *content` and the declaration population below, while the
  prologue register assignment for `y`/`now` and the case-0/1/3/4 tail
  register/reload scheduling (target receiver in `ecx`, short in `ax`, common
  merged `ScrollRelative`/`Update` tail) still differ. Repeated-call, common-tail,
  local-delta, single/local view, reference/pointer, declaration-order, and
  loop/switch shapes were tried without reaching the target coloring. The second
  pass additionally tested per-case local-view masks, inline `ScrollRelative`/`Update`
  helper wrappers, pointer/reference helper accessors, and alias/declaration
  variants; the best retained shape remains the 470/570 per-branch local-view tail.
  The 2026-12-30 pass pinned the root down to one prologue assignment: the target
  allocates `y`→`ebx` (its load lands between `push ebx` and `push ebp`) and
  `now`→`edi`, while the build allocates `y`→`edi`/`now`→`ebx`; the case tails
  (target reloads `field88_` into `ecx` after the `ScrollRelative` call, the build
  keeps the local in `edi` across it) cascade from that swap. Tried and rejected:
  declaring `now` before `y` (no change), `unsigned long now` (466/570), splitting
  `short y = c.y; y -= 8;` (no change), hoisting `SimpleVPoint point` to function
  scope (no change), inline `field88_->` instead of per-case locals in the four
  tails (405/576 — the merged tail is lost), and moving the `DoMouseCommand`
  definition later in the file (no change; function order does not affect
  per-function codegen). The file-scope declaration population is a live axis:
  +1 `extern int` breaks `SetThumb` (88/90), −1 breaks `ScrollRelative` (235/243),
  +3 `extern void` functions break both — 79 `int` names remains the only value
  found that keeps all 28 exact members.

The 9 data rows match their target layouts/values: all 103 unmasked compared bytes
are equal (7/9 rows exact outside relocation masks; both vtables are fully
relocation-masked in the linked host), and the three runtime-class records, local
GTicks constant pool, both vtables and all three class-name strings have the
target entries and sizes.

## File inventory

Module tree (`.local/m5/modules/uscrollview/`):

- `src/decls.h` — private declarations for the classes used by the unit (`TObject`
  through `TView`, `TControl`, `TPicture`, `TDisplayMgr`, `TAppTask`, `QDClientDC`,
  `QDClipRgn`, `TPictureButton`-derived `TScrollerButton`, `TScrollView`,
  `TScrollBarView`, `GPeriod`/`GTicks`/`GZero`, and globals/helpers)
- `src/UScrollView.cpp` — pure-C++ candidate definitions in target order (3
  file-scope initializers and 31 named functions; no `__asm`, `_emit`, byte arrays
  or copied byte data). Includes 79 unused `extern int gD0..gD78;` declarations
  needed to restore the VC5 declaration-population state that keeps the exact
  members and the target `ScrollRelative`/`SetThumb`/`TrackMouse` phase state
  (they emit no code or symbols).
- `src/host.cpp` — link definitions for external base classes, MFC-imported
  classes, globals and helpers (`gDisplayMgr`, `TDisplayMgr`, `gAppTask`,
  `QDClientDC`, `TPictureButton`, `AreMacElementsEnabled`, `TickCount`, colour/QD
  helpers), runtime-class records, plus a small `main` touching the module classes
- `compile.sh`, `build.sh` — isolated `D:\uscr` staging
  (`/mnt/c/Temp/openimp2/src-d/uscr/`), `D:\uscr\tmp` temp, VC 5.0 SP3
  `/nologo /W3 /GX /MT /c /O2 /Ob2`; host link
  `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe UScrollView.obj host.obj
  nafxcw.lib winmm.lib user32.lib`
- `members.py`, `members.json` — 43 rows: 3 initializers (`from` offsets -0x80,
  -0x50, -0x20 relative to `?CreateObject@TScrollView`), 31 named functions, 9 data
  rows
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`UScrollView.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs); tags
  `uscr-a` / `uscr-b` were rebuilt 2026-12-31 (round 3, build tags `uscr-r1a` /
  `uscr-r1b`) from the round-3 source four seconds apart and differ only in the
  timestamps (1 byte in each obj/exe, 4 bytes in the map, 6 in the ilk; logs
  identical); before round 3 they were the 2026-12-30 builds

Evidence (`.local/evidence/modules/`):

- `uscr-a.json`, `uscr-a-public.json`, `uscr-b.json`, `uscr-b-public.json`
- `reports-uscr-a/` (43 linked reports), `reports-uscr-b/` (43 linked reports)
- `input_audit_uscr_private.json`, `input_audit_uscr_public.json`

## Placement and reconstructed source shapes

- Target image code span `0x5eac10..0x5ec31c` (3 initializers at
  `0x5eac10`/`0x5eac40`/`0x5eac70`, first public function at `0x5eac90`, last
  `TrackMouse@TScrollerButton` at `0x5ec2b0`); data at `0x70c4a0..` and
  `0x74f3cc..`.
- Class shapes: `TScrollView : TView` size `0x6c` (`field64_` content, `field68_`
  bar); `TScrollBarView : TControl` size `0xa8`; `TPictureButton : TPicture` size
  `0x98`; `TScrollerButton : TPictureButton` size `0x98`. `TScrollView`'s vtable
  lives in `AmbitDoc.obj`, so it is not a row of this module. `QDClipRgn` is the
  four-byte RAII guard (`CDC *dc_`, constructor stores `dc`, destructor calls
  `dc_->SelectClipRgn(0)`); `HandleDraw` declares it after the inner `CRgn` block.
- The source patterns recovered for exact members include the `ScrollRelative`
  local `long q` quotient (fixes target `movsx` order), scoped `CRgn`/`MakeNewGWorld`
  in `IScrollBarView`, first-block `VRect src,dst` assignment in `Draw`, local
  `bar` in `Reset`, and `TScrollerButton()` defined before `IMPLEMENT_DYNCREATE`
  so the out-of-line constructor symbol matches.
- `input_audit_uscr_public.json`: 3 source files, 2,436 lines, 0 byte arrays,
  0 hex string literals, 0 inline asm, 0 numeric byte arrays, 0 reference byte
  sequences found (the audit's `binary_inputs` field lists the two build scripts
  themselves, passed as `--input`); 11 marker lines / 291 empty bodies / 46
  constant-return bodies are confined to inherited declaration comments and host
  link stubs; 10 string literals (class names and the two game header paths) are
  all present in the target.

## Round 3 (2026-12-31, uscr lane) — one byte gained, one real build defect fixed

Baseline re-verified from scratch: a fresh `uscr-r1a` build of the unchanged
source reproduced the stored evidence byte-for-byte in every metric
(31/34 exact, 3548/3730 object bytes, data 103/103), i.e. the recorded state was
the true state. One accepted source change was found; no member closed and the
module is still 31/34, three members from complete.

**Accepted change (`TrackMouse`, +1 byte).** In the four "repeat while the
timer runs" cases (cases 0, 1, 3, 4) the two statements

```cpp
view->Update();
fielda4_ = now;
```

were swapped to

```cpp
fielda4_ = now;
view->Update();
```

This is the only ordering of those three statements that the target's
instruction schedule tolerates. `TrackMouse` moves from 470/570 to **471/570**
unmasked bytes equal, differing bytes 130 → **129**, first difference unchanged
at offset 0x08; object total 3548/3730 → **3549/3730**. All 31 exact members and
all 9 data rows are unchanged. Per-case variants of the swap (any proper subset
of the four cases) all regress to 383–393/582–586, and moving the store *before*
`ScrollRelative` as well collapses to 22/582 — so only the all-four swap is the
target's shape.

**Rejected, with measured reasons (all re-measured this round):**

- `TrackMouse`, per-case `TScrollView *view` local replaced by direct
  `field88_->` calls: **the prologue becomes byte-identical to the target**
  (`mov bx,[eax+4] / sub bx,8` before `push ebp`, `now` in `edi`, `mov esi,ecx`
  before the `test ebp,ebp`) — i.e. the earlier rounds' "y→ebx/now→edi is
  unreachable" theory is **wrong**, the allocation is reachable — but the
  case tails then lose the shared receiver local: 405/576, first difference moves
  **backwards** 8 → 30 (0x3a). Under the project's regression rule this shape was
  reverted. Removing the `view` local for only some cases regresses to
  381–425/576–590. So the target's prologue and the target's merged case tails
  are each reachable, but not by the same source shape: with the `view` local
  the tails are right and the prologue is wrong, without it the prologue is
  right and the tails are wrong. This is the sharpest remaining lead for this
  member.
- `TrackMouse`, other inert/regressive axes measured this round: `register`
  qualifiers on `y`/`now`/`view`/`ratio` (identical), `this->` qualification
  (identical), `(short)(c.y-8)` split forms (identical), `unsigned int now`
  (467/570), `now - fielda4_ > 10` (369/570), `!(now <= fielda4_+10)` (identical),
  uncached `TickCount()` inside the repeat cases (363–384/580–582), `((TView*)view)->Update()`
  (identical), `view->TView::Update()` (378/566), braces/`!phase` spellings
  (identical), `point.y` assigned before `point.x` (434/570), `NoFlashDraw()`
  before the `field90_` store (128/570), clamp written as two independent `if`s
  (127/570).
- `HandleDraw`, the AGGREGATE FORM (never tried before this round): file-scope
  named aggregates `struct { CRect rect; CRgn rgn; QDClipRgn clip; }` and its
  other two member orders give 61–64/196 with the first difference moved backwards
  0x5c → 0x17. **The mechanism works as the toolkit says**: the aggregate form
  *does* produce the target's early `mov edi,[esp+0x34]` (the `dc` load) and the
  early guard store — but it necessarily emits *two* extra arming stores
  (`mov [esp+0x1c],0` for the aggregate and `mov [esp+0x30],0` for the first
  object member) before `GetQDExtent`, which the target does not have. The same
  EH contradiction therefore stands: the target schedules the guard's store early
  while arming state 0 only once. Also tried and rejected: `CDC *d = dc` locals
  (124/196 unchanged but `SetThumb` breaks unit-wide), `qdQuickDC()` as the DC
  source (69/192, first difference 0x17), an extern `qdClipDC(dc)` helper
  (69–70/196 and `ScrollRelative` 235/243 — extra declarations perturb the unit),
  guard-before-block in the same scope without braces (84/196, fd 0x24),
  `CRgn` at function scope (78/200), dropping `DeleteObject` (81/200), testing the
  `CreateRectRgnIndirect` result (110/196 but fd backwards 0x5c → 0x24),
  `QDClipRgn clip(dc)` before `GetQDExtent` (69/196), and `clip.dc_` in the base
  call (unchanged).
- `DoMouseCommand`, still exactly ten bytes from exact. New measured facts:
  moving `fielda0_ = …` after the `ScrollRelative` call regresses to 136/240, so
  the target's statement order is confirmed correct. A **scratch unit** showed
  the real rule behind the one remaining allocator decision: VC 5.0 chooses
  `mov ax,word [ecx+56]` for the short argument when the guarding condition is a
  SINGLE term (`if (y >= field8c_)`) or when a virtual call follows the branch,
  and `mov dx,…` for the two-term conjunction the source has — the target has
  `ax` in *both* branches. Reproducing that in this function, however, is not
  possible by any local shape tried: single-term conditions destroy the control
  flow (100–146/244), nesting the conjunction (233/244, fd backwards 0x93 → 0x69),
  and `this->TControl::DoMouseCommand(…)` (the shape that flipped the scratch
  unit to `ax`) is inert here (234/244 unchanged). Also inert: per-branch
  `TScrollView *view` (234/244 but `SetThumb` breaks unit-wide), `int top =
  field90_` (same), `CPoint w = where` (same), nested `else` chain (same),
  negated conjunctions (same).

**Build defect found and fixed (not a source change, but it broke the module's
drift check).** `compile.sh` had been written on 2026-12-29 with DOUBLE
backslashes inside single quotes (`'D:\\uscr\\UScrollView.cpp'`,
`TMP='D:\\uscr\\tmp'`, `T="Z:\\home\\…\\vc5sp3"`). `build.sh` (used for the
canonical a/b builds) uses the correct single-backslash spelling, and every other
module's `compile.sh` does too. The consequence: the object's COFF `.file`
auxiliary record read `D:\\uscr\\UScrollView.cpp` (23 characters, doubled
separators) instead of `D:\uscr\UScrollView.cpp` (22 characters), so **every**
fresh `compile.sh` build differed from `build-a/UScrollView.obj` in exactly 22
bytes (offset 0x4 timestamp plus the 22-byte `.file` record) and
`hunt_drift.py` reported `DRIFT (22 bytes differ)` for a source that had not
changed. The 22 bytes are outside every compared code/data span, so no
measurement in any round was affected — but the drift check was permanently red.
Fixed by normalising the four quoted paths in `compile.sh` to single backslashes
(the same spelling `build.sh` and all 67 other modules already use). After the
fix `hunt_drift.py` reports `OK` for both `uscr-r1a` and `uscr-r1b`, and a
`compile.sh` object is byte-identical to `build-a` apart from the COFF timestamp.
Note for the main session: the same defect class should be audited in any module
whose `compile.sh` was hand-written with escaped backslashes; a scan of all 68
modules found this one only.

**Environment note (shared, not this module's).** While this round ran, other
lanes re-initialised the shared Wine prefix
(`~/.local/share/openimp2/wineprefix`) every few seconds and compiled
concurrently; `wine`'s first client after a prefix re-init / wineserver restart
behaves differently for a few seconds. A fresh `uscr-r1a` build always
reproduced every measured metric, so no number above is affected, but canonical
a/b builds should be regenerated when the prefix is quiet if byte-identity with
`build-a` is required.

## Round 4 (2026-12-31, uscr lane) — the prologue/tails coupling is now fully diagnosed; no source change

Round 3's accepted change (the four `fielda4_ = now; view->Update();` swaps,
`TrackMouse` 471/570, object 3549/3730) was kept and re-verified first: the source
on disk is byte-identical to the round-3 accepted file (md5
`ede75113c9b48797af16b51208560380`), a fresh `uscr-r2a` build reproduces the
stored `uscr-a.json` member rows and summary exactly, and `hunt_drift.py` reports
`OK` for both `uscr-r2a` and `uscr-r2b`. **No source change was made this round, so
the evidence, audit and canonical builds of round 3 remain current.**

The round answered the question "what single source shape gives both the target's
prologue and the target's tails?" with a measured **no, and here is the exact
reason**. The full instruction-level diagnosis is in
`/tmp/opencode/uscr/MECHANISM_r4.txt`; the essentials:

**What the `view` local changes in the prologue (the named thing).** `view->Update();`
is a VIRTUAL CALL whose receiver is the local. The local is therefore LIVE ACROSS
the virtual call, so VC 5.0 must reserve a callee-saved register for it from the
first instruction, and all four pushes are emitted up front; `y` (defined before
the switch) is then scheduled after them. Without the local (`field88_->Update();`)
nothing is live across a call in the prologue window, so the scheduler interleaves
`mov bx,[eax+4]` between `push ebx` and `push ebp` — which is the target's form.
Measured instruction by instruction:

- shape A (`view->Update()`, accepted): `push ebx / push ebp / mov ebp,[esp+14] /
  push esi / push edi / mov di,[eax+4] / sub di,8 / mov esi,ecx / test ebp,ebp /
  … / mov ebx,eax` (`now`→ebx). Prologue WRONG, tails RIGHT.
- shape B (`field88_->Update()`): `push ebx / mov bx,[eax+4] / push ebp /
  mov ebp,[esp+14] / sub bx,8 / push esi / test ebp,ebp / push edi / mov esi,ecx /
  … / mov edi,eax` (`now`→edi). Prologue RIGHT (byte-identical to target), tails WRONG.

**`view->Update()` is the SOLE trigger — proved byte-exactly.** These are all
byte-identical to the accepted baseline (same object hash `a666854a16c7…`):
`view->ScrollRelative(…)` written `field88_->ScrollRelative(…)`; `view->extent_.y`
written `field88_->extent_.y`; the local used for `Update()` only with
`ScrollRelative`/extent direct; the local retyped as `TScrollView * const`, as a
reference, as `void *` (with casts), as a different name; `register` qualifiers;
`this->` qualification; an extra dead `long keep = now;` live across the call;
a second local `upd = view; upd->Update()`; `TScrollView **pv = &view; (*pv)->Update()`;
`TView *bv = view; bv->Update()`; `static_cast<TView*>(view)->Update()`; a nested
block around the three statements; a different case-label order; a different
local name per case. Every one of those is inert (471/570) or regresses.
Removing `view->Update()` from even ONE of cases 1/3 flips the prologue to the
target's form (414–407/582) — and dropping it from all four does the same. So the
prologue flip is governed by cases 1 and 3 (the ones that also read
`view->extent_.y`), and `view->Update()` is the one statement that causes it.

**And the tails are caused by the same thing.** With `view->Update()` the receiver
is loaded once per case into `edi` and used twice, so all four cases share one tail
label and `now` stays in `ebx`. With `field88_->Update()` the receiver is reloaded
twice per case, the tail is not shared, and `now` moves to `edi`. The target has
**C's register allocation with A's tail merging**: its receiver sits in `ecx`
(reloaded after the call) and `now` is in `edi`, yet all four cases share one tail.

**The decisive new measurement — the member is the SAME CODE, different register
names.** Normalising register names and jump displacements away, the accepted build
matches the target instruction for instruction in the whole case-2 block
(**90 instructions identical, 0 different**) and in 34 of the 45 tail
instructions; the 11 that differ are all the receiver living in `ecx` in the target
and in `edi` in our build (`mov ecx,[esi+88]/mov ax,[ecx+38]/neg ax/push eax` vs
`mov edi,[esi+88]/mov cx,[edi+38]/neg cx/push ecx`, and `mov ecx,[esi+88]/
mov edx,[ecx]/call [edx+140]` vs `mov edx,[edi]/mov ecx,edi/call [edx+140]`).
So the residual is not scheduling at all — it is one register-allocation
decision (`y` and the receiver in `bx`/`ecx` in the target, in `di`/`edi` in ours),
and the instruction sequence is already identical.

**Walls confirmed this round, each with a measured root cause:**

- *TrackMouse — the prologue/tails coupling.* A source shape that keeps the tails
  necessarily has a receiver local live across a virtual call, which forces the
  receiver into a callee-saved register (`edi`) and `y` into `di`; the target has
  the receiver in caller-saved `ecx` and `y` in `bx`. Every shape that removes the
  liveness removes the tail merge. Exhaustively measured this round and inert or
  regressive: different local types, reference/`const`/`void *`/`TView *`/
  `static_cast`, second local for `Update`, `TScrollView **`, member-function
  pointer, `register`, `this->`, nested/`for`/`if`-condition scopes, comma
  operators, reloading the local immediately before `Update`, two locals
  (`v1` for ScrollRelative/extent, `v2` fresh for Update), `goto` shared tail,
  `do{}while(0)` shared tail, an inline member `ScrollAndUpdate(short)`,
  `switch` → `if/else` chain, `goto` out of a case, case-label reorderings, dummy
  values live across the call, `fielda4_ = TickCount()` instead of `now`, `now`
  in a 1-element array, `now` stored through a pointer, `y` as a separate `z`
  local (collapses to 92/570), an extra callee-saved value (inert, breaks
  `SetThumb`). **Conclusion: not reachable by any honest C++ shape tried; the
  blocker is VC 5.0's decision to keep a receiver that is the target of a virtual
  call in a callee-saved register, and the target's compiler did not.**
- *TrackMouse — `now` must stay live.* `fielda4_ = TickCount()` inside the tail
  (removing `now` from the tail) collapses to 24/578; `y` computed after the
  `phase == 0` if collapses the prologue and gives 454/570; `now` before `y`
  449/570. The target's `now` in `edi` is part of the same single allocation.
- *HandleDraw — WHY the target can hoist the `QDClipRgn` store (new finding).* The
  target's slot map (steady `esp` after `push edi` at 0x52) is: `CRgn rgn` at
  `[esp+0x08]`, `CRect rect` at `[esp+0x10]`, EH state at `[esp+0x28]`, `bounds`
  (arg 1) at `[esp+0x30]`, and **`QDClipRgn clip.dc_` at `[esp+0x34]` — the same
  slot as the incoming `dc` parameter**. So the target's guard store
  `mov [esp+0x34],edi` overwrites a slot that already holds `dc`; it is a dead
  store into a parameter slot, which is exactly why the scheduler hoists it into
  the `::CreateRectRgnIndirect` argument window (0x68, before `CRgn`'s constructor
  at 0x6c). Our candidate emits the identical store at 0xc3 (after `??1CRgn`),
  because the parameter `dc` is still live there (used for `dc->SelectClipRgn(&rgn)`
  and for the base-call argument), so VC 5.0 gives `clip` its own slot. Every shape
  that kills the parameter early (`QDClipRgn clip(dc)` first / inside the block /
  before `rect`; using `clip` everywhere after the construction, so `dc` is dead)
  changes the whole schedule and regresses (69–87/196). A `CDC *pdc = dc` alias is
  inert (124/196, but breaks `SetThumb`). **Cross-module reading:** in
  UTextClasses' `TDropShadowText::Draw` the same thing holds — their target's
  `edi` is `dc` from `qdQuickDC()` and the guard's own store again goes to the
  same slot as the value it copies. Both modules' targets schedule the guard
  store into a slot whose current value is already `dc`; in both candidates the
  parameter/result is live afterwards so the store lands late. The "EH state vs
  early store" paradox is the same in both, and the slot-identity fact is the
  same too — that is the concrete, measurable statement of the paradox, and it
  shows it is a frame-layout/allocation decision, not a statement ordering.
- *DoMouseCommand — the three shapes requested.* The receiver-local analogue of
  the TrackMouse shapes is inert for this member (234/244 unchanged in every form:
  per-branch local, no local, function-scope local) and only breaks `SetThumb`
  unit-wide. Its ten remaining bytes remain the single `ax`-vs-`dx` allocator
  decision diagnosed in round 3.

## Round 5 (2026-12-31, uscr lane) — the three new levers measured; nothing moved, no source change

Round 3's accepted state was re-verified first: source byte-identical to the
round-3 accepted file, `hunt_drift.py` OK for `uscr-r3a` and `uscr-r3b`, and the
metrics reproduce exactly (`TrackMouse` 471/570 fd=8 db=129, `DoMouseCommand`
234/244 fd=58 db=25, `HandleDraw` 124/196 fd=9 db=115, 31/34 exact, 3549/3730).
The new call-target check (`tools/call_targets.py`) was run on all three residuals
and is **clean for every one of them**:

- `?DoMouseCommand@TScrollBarView@@UAEXAAVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z`
  entry `5eba80` size `264`: `{"candidate_calls": 2, "findings": 0, "target_calls": 2}`, exit 0.
- `?HandleDraw@TScrollView@@UAEXABVVRect@@PAVCDC@@@Z`
  entry `5eb420` size `256`: `{"candidate_calls": 7, "findings": 0, "target_calls": 7}`, exit 0.
- `?TrackMouse@TScrollBarView@@UAEXW4TrackPhase@@AAVSimpleVPoint@@11D@Z`
  entry `5ebe10` size `610`: `{"candidate_calls": 4, "findings": 0, "target_calls": 4}`, exit 0.

So no residual is a wrong-callee difference hidden by the relocation mask. **No
source change was made this round, so the round-3 evidence, audit and canonical
builds remain current.**

**Lever 1 — the global-pointer-as-local lever. Measured, and it does not apply
here.** The lever's named globals are absent from this module: `gMapMgr`,
`gResMgr` and `gSimMgr` are used **zero times** in `UScrollView.cpp` (and `gMapMgr`
is not even declared in `decls.h`; `gSimMgr` is defined in `host.cpp` but never
referenced by this unit). The globals actually in play in the three residual
members are only `gAppTask` (in `DoMouseCommand`) and none at all in `HandleDraw`
or `TrackMouse`. Applying the lever to every access that does exist:

- `DoMouseCommand`: `TAppTask *task = gAppTask` at function scope — **39/248,
  fd=3, db=209** (regresses, and breaks `SetThumb`); per-branch `task = gAppTask`
  — inert 234/244 but breaks `SetThumb`; `TScrollView *view = field88_` per branch
  — inert 234/244, breaks `SetThumb`; `task` + `view` locals together — inert
  234/244, 31/34 exact (no `SetThumb` break); value copies of
  `field8c_`/`field8e_`/`field90_` — **13/245, fd=2, db=232** (regresses).
- `TrackMouse`: function-scope `TScrollView *g88 = field88_` — **58/570**;
  `long la4 = fielda4_` value copy at the top — **30/582**; case-2
  `TScrollView *sv = field88_` — **104/570**; `long a0 = fielda0_; switch (a0)`
  — inert 471/570 (breaks `SetThumb`); case-2 `short lo/hi/th` value copies —
  **99/570**. Every member copy regresses; only the switch-selector copy is inert,
  and it costs `SetThumb`.

**Lever 2 — the AGGREGATE FORM on HandleDraw's frame layout. Measured, regresses
in every member order and in the "parameter must not be live" variant.** File-scope
named aggregates (an unnamed/local class is rejected by VC 5.0, C2639):
`{CRgn, CRect, QDClipRgn}` (the target's own ascending slot order) **61/196**,
`{CRect, CRgn, QDClipRgn}` **63/200**, `{CRgn, QDClipRgn, CRect}` **61/196**,
`{QDClipRgn, CRgn, CRect}` **64/196** — all with the first difference moved
backwards 0x5c → 0x17. The brief's specific requirement was also tested: "the
aggregate must not make the parameter live", i.e. construct the guard from `dc`
and then use `clip.dc_` everywhere so the parameter is dead afterwards —
`{CRgn, QDClipRgn}` with `clip = dc` first and `clip.dc_` used later **59/200**;
`{CRect, QDClipRgn}` the same **82/196**; `{CRgn, QDClipRgn}` with a separate
`rect` and `clip` first **61/200**; `{CRgn, CRect}` ascending with a separate
`QDClipRgn clip(dc)` **66/200**. All regress (and several break `ScrollRelative`
and `SetThumb`). The instruction-level reason is recorded in
`/tmp/opencode/uscr3/MECHANISM_r5.txt`: the whole member differs in exactly two
scheduling decisions — the target loads `dc` into `edi` at 0x5c (before the `CRgn`
initialisation) and stores `clip.dc_` at 0x68 (interleaved between `CRgn`'s two
stores, into the incoming `dc` parameter's own slot `[esp+0x34]`), while our
candidate loads `dc` at 0x89 and stores `clip.dc_` at 0xc3 (after `??1CRgn`).
Every instruction, slot, vtable constant and EH state is otherwise byte-identical
and merely shifted. Reproducing the early store requires the parameter to be dead
*and* the object to occupy the parameter's slot, and every shape that does that
regresses the whole schedule.

**Lever 3 — the NARROWING-COUPLING RULE for `DoMouseCommand`'s last ten bytes.
Measured, regresses in every form.** The narrowing copy of the extent written
before the guard with every wide use removed: `short ext = (short)field88_->extent_.y`
before the guard — **33/244, fd=3, db=211**; per-branch `short ext` — **34/244,
fd=3, db=210**; `short py = (short)point.y` before the guard — **34/244, fd=3,
db=210**; all-narrow (`py`/`lo`/`hi`/`th`/`ext`) — **16/248, fd=2, db=232**;
`short dy` before the guard used as `dy`/`-dy` — **33/244, fd=3, db=211**; `short
th` for the rect fields — **30/244, fd=0xb, db=214**. In `TrackMouse` the same
narrowing of the extent in cases 1 and 3 is **inert** (471/570, identical object
bytes). The narrowing rule's premise — that the narrowing frees the register the
narrowing needs — does not hold here: in this function the register in question
is chosen by the *guarding condition's shape* (round 3's scratch-unit finding:
single term → `mov ax`, two-term conjunction → `mov dx`), not by the argument's
width, so narrowing the argument changes the whole expression tree and costs the
function 200+ bytes.

**Conclusion: all three new levers move nothing.** Every applicable instance was
measured; the levers either do not apply to this module (lever 1's named globals
are unused here) or regress. The three residuals each keep the root cause already
measured in rounds 3 and 4, and the call-target check rules out the one class of
difference it can see. **The module stays walled at 31/34 with 3549/3730 bytes.**

## Build identities (regenerated 2026-12-31, round 3)

- Object `UScrollView.obj`, `uscr-a` (build tag `uscr-r1a`): SHA-256
  `353ff954a5353ffe8b0f444cf483c41184bb02dbfa55c2d96592ca4bf68831bd`;
  `uscr-b` (build tag `uscr-r1b`): SHA-256
  `1a35b2a9bd6aa777fd461188f8c7dbd970b243bba49cc9c1e5a3ae4995ae9c1f`
  (only the 4-byte COFF timestamp at offset 4 differs).
- Linked `host.exe`, `uscr-a`: SHA-256
  `3164fce9155d4058ca70bb202c7c66122adba50bd0a3d3ac895ffd229d34d08b`;
  `uscr-b`: SHA-256
  `864fe14335928e9b85b52cdab9e27e2af4e09c8b85a2ec3cd7a77873ff69e6d5`
  (only the 4-byte PE timestamp at offset 184 differs).
- Module footprint digest: `6f2c57d1e90275b96e2680e357006652f1bdb1bec6f98eebd0741e871e3d33f4`
  (unchanged — the member set is unchanged).
- Source digests: `src/UScrollView.cpp`
  `8b71b515c4bc2abb943f6d00993499e8bcf36cf7a9409bbfd78859e3165e6619`
  (round 3, +4/-4 lines in `TrackMouse`), `src/decls.h`
  `e4d4a3a7060bba8b599c36f80b4bc759343a5ccecaf7521daac9e68103b9eb11`
  and `src/host.cpp`
  `a044b0e69018616cd113a260b91a1a319bb6e31c99e064dd11d00c0891fe5870`
  (both unchanged from the previous round), `compile.sh`
  `a605d5747dbcf6b03c367379065460cffbcaa33d6eb5ad2c08f9421ddc2aa365`
  (round 3, path-spelling fix only), `build.sh`
  `3b7a76394b11e884572da264cf4cea2c4d5e00adf9123f7a9004e78e78e1da4c`
  (unchanged).
- `a == b`: the two canonical builds produce identical member rows and identical
  summaries in `uscr-a.json` / `uscr-b.json`.

Previous identities (round 2, 2026-12-30, for the record): `uscr-a` object
`871ddaef9ce8d72e16a42cdc118c100fdb7f7c3496746cd3fab0d6369bc672ea`,
`uscr-b` `94474bbec72a69984606694c68fbd1381a9ad81f1b22175a8e15fd2061d37303`,
host `0cca6db6…` / `50c0f2e1…`. Those objects are 22 bytes different from a
`compile.sh` build only because of the `.file` spelling defect described above;
their measured content is otherwise identical to round 2's.

## Member table (43 rows: 34 code + 9 data)

Object-column values are equal unmasked bytes / compared unmasked bytes and
relocation sites; `SAME` means exact outside object relocations. Data values are
linked equal unmasked bytes / compared bytes (`MASKED` = all bytes relocation-masked).

| # | name | entry | size | kind | object/linked | status |
|---|------|-------|------|------|---------------|--------|
| 1 | `_$E156` | 0x005eac10 | 21 | code | 13/13, rel 2 | SAME |
| 2 | `_$E159` | 0x005eac40 | 30 | code | 10/10, rel 5 | SAME |
| 3 | `_$E162` | 0x005eac70 | 11 | code | 7/7, rel 1 | SAME |
| 4 | `?CreateObject@TScrollView@@SGPAVCObject@@XZ` | 0x005eac90 | 80 | code | 52/52, rel 7 | SAME |
| 5 | `?GetRuntimeClass@TScrollView@@UBEPAUCRuntimeClass@@XZ` | 0x005ead00 | 6 | code | 2/2, rel 1 | SAME |
| 6 | `?IScrollView@TScrollView@@QAEXPAVTView@@ABVSimpleVPoint@@1@Z` | 0x005ead20 | 31 | code | 27/27, rel 1 | SAME |
| 7 | `?DoPostCreate@TScrollView@@UAEXPAVTDocument@@@Z` | 0x005ead50 | 209 | code | 173/173, rel 9 | SAME |
| 8 | `??_GTScrollBarView@@UAEPAXI@Z` | 0x005eae70 | 30 | code | 22/22, rel 2 | SAME |
| 9 | `??1TScrollBarView@@UAE@XZ` | 0x005eaea0 | 5 | code | 1/1, rel 1 | SAME |
| 10 | `?Show@TScrollView@@QAEXDD@Z` | 0x005eaec0 | 104 | code | 96/96, rel 2 | SAME |
| 11 | `?ScrollOnce@TScrollView@@QAEXH@Z` | 0x005eaf50 | 85 | code | 65/65, rel 5 | SAME |
| 12 | `?ScrollPage@TScrollView@@QAEXH@Z` | 0x005eafe0 | 86 | code | 66/66, rel 5 | SAME |
| 13 | `?ScrollRelative@TScrollView@@QAEXFF@Z` | 0x005eb070 | 251 | code | 243/243, rel 2 | SAME |
| 14 | `?NoFlashDraw@TScrollBarView@@QAEXXZ` | 0x005eb1b0 | 143 | code | 119/119, rel 6 | SAME |
| 15 | `?ScrollToPercent@TScrollView@@QAEXH@Z` | 0x005eb270 | 84 | code | 84/84, rel 0 | SAME |
| 16 | `?Reset@TScrollView@@QAEXXZ` | 0x005eb2f0 | 240 | code | 232/232, rel 2 | SAME |
| 17 | `?HandleDraw@TScrollView@@UAEXABVVRect@@PAVCDC@@@Z` | 0x005eb420 | 256 | code | 124/196, rel 15 | PART |
| 18 | `?CreateObject@TScrollBarView@@SGPAVCObject@@XZ` | 0x005eb560 | 132 | code | 100/100, rel 8 | SAME |
| 19 | `?GetRuntimeClass@TScrollBarView@@UBEPAUCRuntimeClass@@XZ` | 0x005eb620 | 6 | code | 2/2, rel 1 | SAME |
| 20 | `?IScrollBarView@TScrollBarView@@QAEXPAVTView@@ABVSimpleVPoint@@1@Z` | 0x005eb640 | 544 | code | 488/488, rel 14 | SAME |
| 21 | `?Show@TScrollBarView@@QAEXDD@Z` | 0x005eb8f0 | 86 | code | 82/82, rel 1 | SAME |
| 22 | `?Free@TScrollBarView@@UAEXXZ` | 0x005eb970 | 40 | code | 28/28, rel 3 | SAME |
| 23 | `?DoPostCreate@TScrollBarView@@UAEXPAVTDocument@@@Z` | 0x005eb9b0 | 115 | code | 107/107, rel 2 | SAME |
| 24 | `?DoEvent@TScrollBarView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x005eba50 | 23 | code | 19/19, rel 1 | SAME |
| 25 | `?DoMouseCommand@TScrollBarView@@UAEXAAVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 0x005eba80 | 264 | code | 234/244, rel 5 | PART |
| 26 | `?Draw@TScrollBarView@@UAEXABVVRect@@@Z` | 0x005ebbe0 | 442 | code | 398/398, rel 11 | SAME |
| 27 | `?TrackMouse@TScrollBarView@@UAEXW4TrackPhase@@AAVSimpleVPoint@@11D@Z` | 0x005ebe10 | 610 | code | 471/570, rel 10 | PART |
| 28 | `?SetThumb@TScrollBarView@@QAEXHD@Z` | 0x005ec110 | 94 | code | 90/90, rel 1 | SAME |
| 29 | `?CreateObject@TScrollerButton@@SGPAVCObject@@XZ` | 0x005ec190 | 83 | code | 55/55, rel 7 | SAME |
| 30 | `?GetRuntimeClass@TScrollerButton@@UBEPAUCRuntimeClass@@XZ` | 0x005ec210 | 6 | code | 2/2, rel 1 | SAME |
| 31 | `??0TScrollerButton@@QAE@XZ` | 0x005ec230 | 18 | code | 10/10, rel 2 | SAME |
| 32 | `??_GTScrollerButton@@UAEPAXI@Z` | 0x005ec260 | 30 | code | 22/22, rel 2 | SAME |
| 33 | `??1TScrollerButton@@UAE@XZ` | 0x005ec290 | 5 | code | 1/1, rel 1 | SAME |
| 34 | `?TrackMouse@TScrollerButton@@UAEXW4TrackPhase@@AAVSimpleVPoint@@11D@Z` | 0x005ec2b0 | 108 | code | 104/104, rel 1 | SAME |
| 35 | `?classTScrollView@TScrollView@@2UCRuntimeClass@@B` | 0x0070c4a0 | 24 | data | 12/12 | SAME |
| 36 | `?classTScrollBarView@TScrollBarView@@2UCRuntimeClass@@B` | 0x0070c4b8 | 24 | data | 12/12 | SAME |
| 37 | `?classTScrollerButton@TScrollerButton@@2UCRuntimeClass@@B` | 0x0070c4d0 | 24 | data | 12/12 | SAME |
| 38 | `constants 1/64, 576, -1 (GTicks)` | 0x0070c4e8 | 24 | data | 24/24 | SAME |
| 39 | `??_7TScrollBarView@@6B@` | 0x0070c518 | 456 | data | 0/0 | MASKED |
| 40 | `??_7TScrollerButton@@6B@` | 0x0070c740 | 468 | data | 0/0 | MASKED |
| 41 | `??_C@_0BA@CKEH@TScrollerButton?$AA@` | 0x0074f3cc | 16 | data | 16/16 | SAME |
| 42 | `??_C@_0P@LLLF@TScrollBarView?$AA@` | 0x0074f3e0 | 15 | data | 15/15 | SAME |
| 43 | `??_C@_0M@DOFE@TScrollView?$AA@` | 0x0074f3f4 | 12 | data | 12/12 | SAME |
