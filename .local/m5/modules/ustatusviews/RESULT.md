# UStatusViews.obj module result (private, partial)

Partial reconstruction: 12 of the 15 code members reproduce the pinned image outside
relocation sites exactly in the compiler object (12/15 `exact_outside_relocations`,
1,622/2,301 unmasked bytes equal, 440 relocation bytes, 0 missing members). The 8 data
rows match their target layouts/values: the `TStatusPicture` runtime-class record, the
five `short` constants and the `"TStatusPicture"` string match outside masks, and the
472-byte 118-slot vtable has the reconstructed slot layout (all 472 bytes are
relocation-masked in the linked test host; see the data note below).

Three functions remain semantically reconstructed but still differ in compiler
register allocation/scheduling. Two closure passes moved them forward: the second pass
named `TStatusGroup *g` in both council loops (Switch 214→215, Council 49→51; total
1,559), and the round-3 pass added one live named alias in `CalcStandardGraph`
(`long *bar = bars_;`, used in case 1), which re-aligned its loop pseudos
(i→`ebx`, gp→`edi` matching the target) and moved Standard 67→130 equal bytes
(total 1,559→1,622). The retained candidate keeps all 12 exact members:

- `?SwitchStatusMode@TStatusPicture@@QAEXH@Z` — 215/365 unmasked bytes equal (8
  relocation sites, 32 masked bytes); target size 397, compiled code ends at offset 401
  in a 416-byte object section (4 bytes longer than target, including padding);
  first difference at offset `0x2` (prologue/branch register allocation). The retained
  loop uses a `short` induction variable, inverted `ReallyInTheGame` branch and
  redundant `bars_[i] = 0; barIds_[i] = 0;` initialization before recomputation, plus
  the named `TStatusGroup *g = &gDiplomacyMgr->groups_[i];` before `sum` (this pass;
  gives the inner walk the target `eax` and raised 214→215). Still differs in the
  callee-saved coloring of the prologue pair (`this`/`mode`: target `ebx`/`edi`,
  build `edi`/`ebx`) and in the emitted zero stores; this improves the target-prefix
  match from 43/365 (first direct form) to 215/365 without changing semantics or
  losing any exact member.
- `?CalcCouncilGraph@TStatusPicture@@QAEXXZ` — 51/126 unmasked bytes equal (7
  relocation sites, 28 masked bytes); target size 154, compiled code 154 (160-byte
  object section including padding); first difference at offset `0x3` (target keeps
  `this`/bars in `edi`, ids in `esi`, group offset in `ebp`, `i` in `ebx`, sum in
  `ecx`; build uses `ebp`/`edi`/`esi`/`ebx` and swaps `eax`/`ecx`). This pass named the
  group pointer (`TStatusGroup *g = &gDiplomacyMgr->groups_[i];` before `sum`),
  which moves the walk load to the target `eax` and improves 49→51 equal bytes; the
  retained source still carries the redundant `barIds_[i] = -1;` before the `sum`
  computation in the true branch (the final value is still overwritten by
  `barIds_[i] = (short)i`).
- `?CalcStandardGraph@TStatusPicture@@QAEXXZ` — 130/584 unmasked bytes equal (25
  relocation sites, 100 masked bytes); target size 684 includes the 9-pointer jump
  table at `0x00607be8` (36 bytes, source-order cases 1,2,3,4,5,8,6,7,9); the build's
  code body keeps the same 684-byte section but its prologue is one stack slot larger
  (`sub esp, 0x1c` vs `0x18`) and its first difference is now the prologue
  register assignment (offset `0x2`). The round-3 named alias
  (`long *bar = bars_;` at function top, used in case 1's store) re-aligned the loop
  pseudos to the target for `i` (`ebx`) and the `gGreatPowers` walk pointer (`edi`),
  improving 67→130 equal bytes; the residual is the remaining three-register
  transposition (`this`/bar/ids: target `esi`/`ebp`/`eax` vs build `ebp`/`esi`/`ecx`)
  plus the extra spill slot.

The remaining 12 functions are exact outside relocation sites: `CreateObject`,
`GetRuntimeClass`, the constructor, scalar deleting destructor, destructor, `Free`,
`DoPostCreate`, `DoEvent`, `Draw`, `DrawBar`, `SortByBarLength` and
`NormalizeAsNeeded`.

## File inventory

Module tree (`.local/m5/modules/ustatusviews/`):

- `src/decls.h` — private declarations for `TObject`, `TEventHandler`, `TView`,
  `TControl`, `TPicture`, `TNoHilitePicture`, `TBackgroundPicture`,
  `TStatusPicture` (layout `0x9c` base + `mode_` at `0x9c`, `bars_[6]` at `0xa0`,
  `barIds_[6]` at `0xb8`, size `0xc4`), the external game classes
  (`TSimMgr`, `TTradeMgr`, `TTechMgr`, `TDiplomacyMgr`, `TGreatPower`, `TViewMgr`,
  `TSoundPlayer`, `TInfoBarText`) and the referenced globals/functions. It is written
  in the style of the project's headers so the VC 5.0 SP3 code generator matches the
  surviving target functions.
- `src/UStatusViews.cpp` — candidate definitions of the 15 members, the five
  `short` constants and the `IMPLEMENT_DYNCREATE` data. It contains an unused
  238-name `extern int` declaration statement; these declarations emit no code or
  symbols in the object (confirmed: no such symbols in `UStatusViews.obj`) and restore
  the declaration population that the VC 5.0 SP3 register allocator/scheduler needs
  for the target 100/100 `DrawBar` body. Without them `DrawBar` differs in 39 unmasked
  bytes (register/schedule state 39/23/22/0 depending on declaration count).
- `src/host.cpp` — link driver defining the external base classes' virtual/nonvirtual
  methods, runtime-class records, stand-in globals and `main`; contains no candidate
  `UStatusViews` code.
- `compile.sh`, `build.sh` — isolated `D:\usv` staging (`D:\usv\tmp` temp), VC 5.0 SP3
  `/nologo /W3 /GX /MT /c /O2 /Ob2`, host link
  `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe UStatusViews.obj host.obj
  nafxcw.lib winmm.lib user32.lib`, final tags `usv-a2` / `usv-b2` (with `/O2 /Ob2`
  passed to both compiles).
- `members.py`, `members.json` — 23 rows: 15 code rows, 8 data rows.
- `build-a/`, `build-b/` — copies of the two final clean build output directories
  from `usv-a2` / `usv-b2` (`UStatusViews.obj`, `host.obj`, `host.exe`, `host.map`,
  logs).

Evidence (`.local/evidence/`):

- `modules/ustatusviews-a.json`, `modules/ustatusviews-a-public.json`
- `modules/ustatusviews-b.json`, `modules/ustatusviews-b-public.json`
- `modules/reports-ustatusviews-a/` (23 linked reports)
- `modules/reports-ustatusviews-b/` (23 linked reports)
- `input_audit_ustatusviews_private.json`,
  `input_audit_ustatusviews_public.json`

## Placement verification

- Code real range: `0x00606fb0..0x00607dcd` (the target function sequence plus the
  inline jump table of `CalcStandardGraph`). All 15 unique real functions (plus the
  `??_E` COMDAT alias of `??_G`) are covered by `members.json`; no bogus
  `functions.csv` row is used.
- Target entries and sizes:
  - `0x00606fb0` 93 `?CreateObject@TStatusPicture@@SGPAVCObject@@XZ`
  - `0x00607030` 6 `?GetRuntimeClass@TStatusPicture@@UBEPAUCRuntimeClass@@XZ`
  - `0x00607050` 28 `??0TStatusPicture@@QAE@XZ`
  - `0x00607080` 30 `??_GTStatusPicture@@UAEPAXI@Z` (alias `??_E` at same entry)
  - `0x006070b0` 5 `??1TStatusPicture@@UAE@XZ`
  - `0x006070d0` 5 `?Free@TStatusPicture@@UAEXXZ`
  - `0x006070f0` 351 `?DoPostCreate@TStatusPicture@@UAEXPAVTDocument@@@Z`
  - `0x006072b0` 397 `?SwitchStatusMode@TStatusPicture@@QAEXH@Z`
  - `0x006074b0` 151 `?DoEvent@TStatusPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z`
  - `0x00607580` 493 `?Draw@TStatusPicture@@UAEXABVVRect@@@Z`
  - `0x006077f0` 128 `?DrawBar@TStatusPicture@@QAEXFFF@Z`
  - `0x00607890` 154 `?CalcCouncilGraph@TStatusPicture@@QAEXXZ`
  - `0x00607960` 684 `?CalcStandardGraph@TStatusPicture@@QAEXXZ` (648 code bytes +
    36-byte 9-entry jump table at `0x00607be8`, offset `0x288`)
  - `0x00607cc0` 139 `?SortByBarLength@TStatusPicture@@QAEXXZ`
  - `0x00607d80` 77 `?NormalizeAsNeeded@TStatusPicture@@QAEXXZ`
- Data rows:
  - `0x00710f70` 24 `?classTStatusPicture@TStatusPicture@@2UCRuntimeClass@@B`
  - `0x00710fb0` 472 `??_7TStatusPicture@@6B@` (118 slots; inherited
    `TBackgroundPicture` base and slot 117 `ConsiderClipping`)
  - `0x00750134` 2 `?kBarLeft@@3FA` = `0x0098`
  - `0x00750138` 2 `?kBarHeight@@3FA` = `0x000c`
  - `0x0075013c` 2 `?kMaxBarLength@@3FA` = `0x0190`
  - `0x00750140` 2 `?kFirstSlotY@@3FA` = `0x0050`
  - `0x00750144` 2 `?kSlotHeight@@3FA` = `0x0037`
  - `0x0075014c` 15 `??_C@_0P@HLIK@TStatusPicture?$AA@`

## Reconstructed source shapes

- `CreateObject` (`0x00606fb0`, 93 B): exact outside 7 relocation sites (65/65
  unmasked bytes). It is `new TStatusPicture` plus the runtime-class check/assert path.
- `GetRuntimeClass` (`0x00607030`, 6 B): 2/2 outside 1 relocation.
- Constructor (`0x00607050`, 28 B): base constructor `TBackgroundPicture` then
  `mode_ = -1` in the body; 20/20 outside 2 relocations.
- `??_G` (`0x00607080`, 30 B) and `??1` (`0x006070b0`, 5 B): 22/22 and 1/1 outside
  2 and 1 relocation sites.
- `Free` (`0x006070d0`, 5 B): calls `TControl::Free()`; 1/1 outside 1 relocation.
- `DoPostCreate` (`0x006070f0`, 351 B): uses the inlined `FindSubView` forms as
  arguments to `FrogAddInfoBarBehavior`, `gInfoBarText`, `SetCursorStyle`; 299/299
  outside 13 relocations.
- `SwitchStatusMode` (`0x006072b0`, 397 B): the inlined council loop sits in
  `if (mode == 0) { ... } else { CalcStandardGraph(); }`, matching the target's
  branch layout (`jne` to the tail call at `0x17e`). The retained follow-up loop uses
  `for (short i = 0; i < 6; i++)`, the inverted `if (!gSimMgr->ReallyInTheGame((short)i))`
  branch and redundant `bars_[i] = 0; barIds_[i] = 0;` zero stores in its true branch
  before the final sum/store, and (second closure pass) names the group pointer
  `TStatusGroup *g = &gDiplomacyMgr->groups_[i];` before `long sum = 0;` so the inner
  walk uses the target `eax`. It produces 215/365 unmasked bytes equal (43/365 for the
  earliest direct `int` loop, 214/365 before this pass) but still differs in the
  callee-saved register coloring of the prologue pair (`this`/`mode`: target
  `ebx`/`edi`, build `edi`/`ebx`), in the emitted zero stores and in the walk/sum
  split (build lea-copies the walker into `ecx`, `sum` in `eax`; target walks in
  `eax` with `sum` in `ecx`) and runs 4 code bytes longer than target (code ends at
  offset 401; object section 416 with padding). The pre-loop register swap remains
  the first difference at offset `0x2`.
- `DoEvent` (`0x006074b0`, 151 B): exact outside 3 relocations (139/139).
- `Draw` (`0x00607580`, 493 B): exact outside 31 relocation sites (369/369); the
  compiler inlines `DrawBar` in the target shape and `short y = kFirstSlotY` loop
  order matches.
- `DrawBar` (`0x006077f0`, 128 B): exact 100/100 outside 7 relocation sites with the
  238-name declaration environment described above (`left/top/bottom/right` field
  assignments, `ForeColor(0)`, `PaintRect`, `OffsetRect(&rect,-1,-1)`,
  `gViewMgr->SetBar(c)`, `PaintRect`).
- `CalcCouncilGraph` (`0x00607890`, 154 B): direct indexed source (`for i 0..5`,
  `ReallyInTheGame((short)i)`, inner sum over `groups_[i].v_[j]`,
  `(short)sum * kMaxBarLength / 400`, `barIds_[i] = (short)i` / `-1`,
  `SortByBarLength()`) produces the target instruction sequence but not its
  register coloring. The retained source keeps the redundant `barIds_[i] = -1;`
  before the (now named) group pointer and the `sum` initialization in the true
  branch, improving from 34/126 (plain form) to 51/126 outside 7 relocations while
  preserving code length 154; the remaining differences are the `this|bars`/offset
  transposition (`edi`/`ebp` target vs `ebp`/`edi` build), the merged top-of-loop
  `-1` store versus the target's else-at-end if/else shape, and the same walker/sum
  `eax`/`ecx` split as SwitchStatusMode.
- `CalcStandardGraph` (`0x00607960`, 684 B): switch cases ordered 1,2,3,4,5,8,6,7,9
  with direct `bars_[i]` assignments, common `barIds_[i] = (short)i`, else
  `barIds_[i] = -1`, `SortByBarLength()` and inlined `NormalizeAsNeeded()` tail.
  It matches the target control-flow/jump-table structure and case blocks. The
  round-3 pass added the live named alias `long *bar = bars_;` at function top (used
  in case 1's store, `bar[i] = sum / 5;`), which re-aligned the loop pseudos for `i`
  (`ebx`) and the `gGreatPowers` walking pointer (`edi`) to the target and improved
  67→130 outside 25 relocations; the residual is the `this`/bar/ids register
  transposition (`esi`/`ebp`/`eax` target vs `ebp`/`esi`/`ecx` build) and one extra
  spill slot (`sub esp, 0x1c` vs `0x18`).
- `SortByBarLength` (`0x00607cc0`, 139 B): exact raw and unmasked 139/139, no
  relocations; `i=0..4`, `j=i+1..5`, `long tmp`, `long tmp2` shape matches.
- `NormalizeAsNeeded` (`0x00607d80`, 77 B): exact outside 2 relocations (69/69).

Search record for the three residual functions (including the follow-up exhaustive
pass, the second closure pass of 2026-12-30, and the round-2 pass of 2026-12-30):
permutations of local declarations, loop/index types, pointer/reference aliases,
branch forms, redundant/default stores, condition temporaries, formula spellings,
store order, cast wording, jump-table case order, block/local scope, function
definition order, class/global/method declaration order and counts, volatile/const
global pointer declarations, manual pointer/offset cast forms, unused/inlined static
helper bodies, header/global order and path-length changes, ~5,000+ random valid
bodies plus targeted grids, and VC 5.0 SP3 flags (`/Oa`, `/Ow`, `/Ob0..2`, `/Oy`,
`/Os`, `/Ot`, `/Od`, `/O1`, `/Ox`, `/Og`, `/Oi`, `/G1..G6`, `/Gz`, `/Gr`, `/Gd`,
`/Gi`, `/Gy`, `/Gp`, `/Gs`, `/Gf`, `/GA`, `/GD`, `/GE`, `/GR`, `/Op`, `/GX-`, `/Zi`,
`/Z7`, `/MD`, `/MTd`, `#pragma optimize` letter combinations, and RTM/mixed SP3
toolchains) all produced semantic matches with non-target register allocation/spill
behavior for these three functions. The second closure pass added measured mechanism
findings:

- Register coloring is a function of the expression-tree pseudo set, not of source
  spelling: renaming locals and renaming all 238 dummy declarations changes no byte of
  any member; `long t = ...; sum += t;`, `sum = expr + sum`, `const`/`register`
  qualifiers and commuted operand orders all fold to identical code.
- Staggering fresh `extern int` declaration populations between the function
  definitions (0..236 extra names immediately before `CalcCouncilGraph`, i.e. an
  independent per-function count axis) changes nothing — unlike uscrollview's
  knife-edge population, this unit's population axis is saturated at 238.
- The single strongest lever found is an early real store to `bars_[i]` (e.g.
  `bars_[i] = 0;` before the sum loop): it flips `this`/bars to the target `edi` and
  `ids` to `esi`, but VC 5.0 SP3 then emits the store (it cannot prove the
  `gDiplomacyMgr`-based reads do not alias `bars_`, under any flag tried including
  `/Oa`, which leaves Council untouched while breaking NormalizeAsNeeded), and the
  extra store plus re-branching nets a loss (36/126). Dead loads, dead references,
  `&bars_[i]` locals and `bars_[i] * 0` folded spellings create no allocator-visible
  pseudo — all fold to the plain form.
- Naming the group pointer (`TStatusGroup *g = &gDiplomacyMgr->groups_[i];` before
  `long sum = 0;`) is the one change that reaches the target coloring: the walk base
  load moves to `eax` in both SwitchStatusMode's and CalcCouncilGraph's inner loops
  (215/365 and 51/126). The residual is now a single transposition pair per function:
  SwitchStatusMode prologue `this`/`mode` (target `ebx`/`edi` vs build `edi`/`ebx`),
  CalcCouncilGraph `this|bars`/offset (target `edi`/`ebp` vs build `ebp`/`edi`), and
  in both inner loops the walker is lea-copied into `ecx` with `sum` in `eax` (target:
  in-place `add` walk in `eax`, `sum` in `ecx`). CalcStandardGraph's four loop
  pseudos are the same set rotated by one pool slot (target `i`=ebx, gp=edi,
  this=esi, bars=ebp vs build gp=ebx, i=edi, bars=esi, this=ebp); naming the walking
  `&gGreatPowers[i]` address as `TGreatPower **gpp` regressed it (64/584) and was
  reverted. In particular the target roles for `CalcCouncilGraph` (`this`/bars=`edi`,
  ids=`esi`, offset=`ebp`, `i`=`ebx`, sum=`ecx`, gptr=`eax`) were not fully induced by
  any source shape. `DrawBar` was the one function whose coloring did respond to
  declaration population, and that state is fixed by the 238 unused declarations; all
  retained candidates were filtered to keep all 12 exact members (for example, the
  highest equal-byte `SwitchStatusMode` exploratory form with `short_dummy_stores_pre`,
  215/365, disturbed `DrawBar` to 23 differing bytes and was rejected).

## Round-2 closure pass (2026-12-30) — no change to `src`

The round-2 pass attacked the remaining transposition pairs with zero-code alias
forms (~25 further compile+compare cycles, tags `usv-r0`..`usv-r8`); nothing moved,
and `src/`, builds a/b, evidence and audit stand unchanged from the second closure
pass (1,559/2,301; Switch 215/365, Council 51/126, Standard 67/584). Measured
negative results, all byte-identical folds unless noted:

- `TStatusPicture *self = this;` at function top (plain, or with `self->` member
  use), an early `int m = mode;` parameter copy used for the first writes, and both
  combined: identical objects — the front end folds `this` aliases before
  allocation, so they cannot steer the prologue `this`/`mode` register choice.
- In-place walkers (`long *g = &gDiplomacyMgr->groups_[i].v_[0]; for (j, ++g)
  sum += *g;` vs the indexing form): identical code — VC 5.0 SP3 still lea-copies
  the walker into `ecx` and reuses `eax` for `sum`; advancing the named pointer in
  the loop does not coalesce the base load with the walk, and `int sum`,
  `register long sum`, `long sum; sum = 0;`, `*g`-deferred declaration and
  `long *g; g = ...;` all fold as well.
- `for (i = 0; i != 6; ...)` (50/126), function-scope `int i;` (fold), `long i` in
  CalcStandardGraph (fold), `short k` in the case-7 weights loop (4 extra compared
  bytes, same equal count): no gains.
- Named `long *bar`/`short *id` aliases declared *outside* the council if/else
  flipped `this`/bars to the target `edi` (as the early real store did in the second
  pass) but scrambled the remaining roles (8/126); dead `bars_[i] = 0;` in the cold
  else branch re-rotated everything (29/127); the same aliases inside SwitchStatusMode's
  loop cost 14 bytes (201/365); full `bar[i]`/`id[i]` substitution across
  CalcStandardGraph's cases regressed it to 33/588. All reverted.
- Branch-polarity check: writing SwitchStatusMode's loop as direct
  `if (in) { ... } else { -1 }` produces byte-identical output to the inverted
  spelling — VC 5.0 SP3 normalizes the branch order itself, so the target's
  true-branch-first layout cannot be selected from the source.

The transposition pairs therefore stand as documented: SwitchStatusMode
`this`/`mode` = `ebx`/`edi` target vs `edi`/`ebx` build; CalcCouncilGraph
`this|bars`/offset = `edi`/`ebp` target vs `ebp`/`edi` build; and in both council
loops the walker lea-copy with `sum` in `eax` versus the target's in-place `eax` walk
with `sum` in `ecx`.

## Round-3 closure pass (2026-12-30) — CalcStandardGraph moved 67→130

The round-2 report predicted Standard's four loop pseudos were one pool slot off;
the bounded experiment confirmed it and produced a forward move
(~20 further compile+compare cycles, tags `usv-s1`..`usv-s6`). The accepted change:
one live named alias at function top, `long *bar = bars_;`, whose single use is
case 1's store (`bar[i] = sum / 5;` — every other case keeps `bars_[i]`). The alias
is live across the whole loop (not a dead local, which folds away), shifts the
allocator's early pseudo set, and re-aligns `i`→`ebx` and the `gGreatPowers` walk
pointer→`edi` to the target. 130/584 (was 67/584), total 1,622/2,301 (was
1,559/2,301); Switch 215/365 and Council 51/126 unchanged; all 12 exact members and
the 8 data rows unchanged (NormalizeAsNeeded and DrawBar verified exact after every
accepted step). Measured negatives around it:

- The case hosting the single use matters enormously: case 1 gives 130/584, case 5
  82, case 8 80, case 2 73, case 3 72, case 6 55, case 7 49, case 9 49, case 4 59;
  two uses (cases 1+2, 1+3, 2+3, 2+9) all fall to 46–50.
- Adding `short *id = barIds_;` with a single tail use (43/604), single else use
  (43/604), or both uses (121/584) all sit below the accepted form and were
  reverted.
- The same named-base trick in the council loops regressed: `long *bar` (45/126) or
  `short *id` (8/130) at CalcCouncilGraph's top, and `bar` (39/372) or `id` (18/369)
  in SwitchStatusMode's loop — reverted, leaving those two functions untouched.

After the change `src/` was rebuilt canonically (`usv-a2` / `usv-b2`), the builds
copied to `build-a` / `build-b`, evidence, reports and the input audit regenerated,
and this file updated. Object is now 20,648 bytes; identity digests refreshed below.

## Round-4 closure pass (2026-12-30) — no further move; `src` re-verified

The round-4 pass swept alias use-positions and explicit-receiver forms around the
accepted Standard change and in the council loops (~16 further compile+compare
cycles, tags `usv-r0`(recheck)/`usv-s1`..`usv-s6`/`usv-t1`..`usv-t5`). No forward
move; the accepted round-3 state stands (1,622/2,301; Switch 215/365, Council
51/126, Standard 130/584). Measured negatives:

- Standard: explicit `this->` receiver forms (switch dispatch, both ids tails, case 2
  store) all fold to byte-identical objects; moving the `bar` definition out of
  function top (into the loop, or into the if before the switch) falls to 33/600 —
  the early definition is load-bearing; a named `short *id` base used once at the
  else branch or at the common tail falls to 43/604. The ids-alias direction is
  negative at every position tried.
- Council: named `id` used only at the final store or only at the else store:
  9/130 both ✗. Switch: named `id` at the final store 35/371, at the zero store
  17/369, named `bar` at the zero store 32/369 ✗.

One process incident, fixed in-pass: the batch restore scripts wrote the round-2
baseline over `src/UStatusViews.cpp`, dropping the accepted round-3 `bar` change
after the sweeps. The canonical `build-a`/`build-b` objects were never affected; the
identical edit was re-applied and verified — a fresh compile reproduces
`build-a/UStatusViews.obj` exactly except the 4-byte COFF timestamp (20,648 bytes,
SHA-256 `cffc1c59…` for build a as listed below).

## Round-5 closure pass (2026-12-30) — the two open members re-tested on the register-occupancy / creation-order axis

**Result: no source change survived; the module state is unchanged (12 / 15 exact outside
relocations, 1,622 / 2,301 unmasked bytes, 8 / 8 data rows exact).** The stored evidence in
`.local/evidence/modules/ustatusviews-{a,b}.json` still describes the current source (a
fresh canonical build of the identical source reproduces the same summary and the same
per-member scores).

- `?CalcCouncilGraph@TStatusPicture@@QAEXXZ` — **51 / 126 unmasked bytes equal,
  first_difference 3, differing_bytes 99**. The residual decomposes into
  (a) a callee-saved rotation — the target holds `this` in **EDI** and the group offset
  (`0x1100 + i*0x10`) in **EBP**, the candidate holds `this` in **EBP** and the offset in
  **EDI**; (b) a 2-way rotation inside the sum loop — the target accumulates the sum in
  **ECX** and walks the four `v_` dwords with **EAX** (`mov eax,[gDiplomacyMgr]; xor
  ecx,ecx; add eax,ebp; add ecx,[eax]; add eax,4`), the candidate walks with **ECX**
  (`lea ecx,[eax+edi*1]; xor eax,eax; add eax,[ecx]; add ecx,4`); (c) the block layout —
  the target's `else` arm (`barIds_[i] = -1`) is out of line at +0x74 while the candidate
  hoists that store into the join and executes it before the branch (the candidate's source
  stores `barIds_[i] = -1` in BOTH arms, the target's source only in the else arm).
  Levers swept (all reverted): removing the dead store from the `if` arm (51 → 33, the
  layout then diverges further), declaring the sum before the group pointer (51 → 49),
  `int` instead of `long` for the sum (51, unchanged), the sum/pointer creation order with
  and without the dead store (49/34), the group expression written without the named
  pointer `g` (49), the pointer written as `long *vp = …v_` (51) and as `long *vp` before
  the sum (49), `register int i` (51, unchanged), a scoped `for (int i = 0; …)` counter
  (51, unchanged), a `while` loop instead of `for` (51, unchanged), a `static int max`
  (1, reverted), the base hoisted out of the loop (9, reverted), explicit `this->` member
  accesses (51, unchanged), and a `short` loop counter (29, reverted). Twenty-one
  compilations; the best score stayed at the banked 51/126.
- `?SwitchStatusMode@TStatusPicture@@QAEXH@Z` — **215 / 365 unmasked bytes equal,
  first_difference 2, differing_bytes 179**. The residual is the `this` callee-saved role
  (target **EBX**, candidate **EDI**) plus the matching rotation of the incoming argument
  (target EDI, candidate EBX) and the prologue push order (the target pushes all four
  callee-saved registers before the first use of `this`; the candidate interleaves the
  pushes with the `this` copy). This is the same allocator-internal family already
  recorded for `?StartTradePhase` in UTradeMgr, so no source-shape sweep was spent on it.

## Round-6 closure pass (2026-12-30) — `?CalcStandardGraph` frame / local inventory decoded

**Result: no source change survived; the module state is unchanged (12 / 15 exact outside
relocations, 1,622 / 2,301 unmasked bytes, 8 / 8 data rows exact).** The stored evidence
in `.local/evidence/modules/ustatusviews-{a,b}.json` still describes the current source.

`?CalcStandardGraph@TStatusPicture@@QAEXXZ` stays at **130 / 584 unmasked bytes equal,
first_difference 2, differing_bytes 481**. The frame / local inventory, decoded from the
target's disassembly (offsets relative to the frame bottom = the esp after `sub esp,0x18`):

| slot | target | candidate |
|---|---|---|
| — | frame `sub esp,0x18` (6 dwords) | frame `sub esp,0x1c` (7 dwords) — **one dword too big** |
| — | prologue `push ebx/ebp/esi/edi`, `mov esi,ecx` (`this` in ESI), `xor ebx,ebx`, `mov edi,0x7606a0` | `mov ebp,ecx` (`this` in EBP), `xor edi,edi` |
| +0x00 | `lea eax,[esi+0xb8]` — the `barIds_` pointer | `lea ecx,[ebp+0xb8]` — the same pointer |
| +0x04 | 0 | 0 |
| +0x08 | `mov edi,0x7606a0` — the `gGreatPowers` base | the `this` copy |
| +0x0c | the `this` copy (`mov [esp+0x1c],esi`) | 0 |
| +0x10 | 0 | the `barIds_` pointer |
| +0x14 | `lea ebp,[esi+0xa0]` — the `bars_` pointer | `sub eax,ebx` — the `bar` pointer (bars_ - 0) |
| +0x18 | (not used — the frame is 6 dwords) | the `bars_` pointer — **the extra dword** |

Both compilations already agree on the switch shape: the target lowers `mode_` to a
jump table (`mov eax,[esi+0x9c]; dec eax; cmp eax,8; ja; jmp DWORD PTR [eax*4+…]`,
9 cases) and so does the candidate. The remaining differences are the frame size (one
dword), the `this`/offset callee-saved roles (ESI/EBP), the loop induction (the target
walks four pointers — the `bars_`, `barIds_`, `gGreatPowers` and `groups_` bases — plus an
`inc`-ed counter and the `cmp edi,0x7606b8` end test, while the candidate uses a scaled
int counter `add ebx,0x4` / `cmp ebx,0x18`), and the flag store at the end of the loop
body (the target `mov word [eax],bx` / `mov word [eax],0xffff` in the two arms against the
candidate's `mov word [eax],di` / `mov word [ecx],0xffff` — the same two-branch shape, so
the new "store the flag twice" lever does NOT apply here).

Levers swept (all reverted, none better than the banked 130/584): removing the
`long *bar = bars_;` local (67/584 — a regression: the frame is not what makes the
difference); walking `gGreatPowers` by hand with an extra pointer (`TGreatPower **gp` in
the for-increment — byte-identical to the baseline, the unused pointer changes nothing);
and the same walk with the `bar` local kept (also byte-identical).

## Round-7 closure pass (2026-12-30) — the new levers tried against the three residual members (no source change)

**Result: no source change survived; the module state is unchanged (12 / 15 exact outside relocations, 1,622 / 2,301 unmasked
bytes, 8 / 8 data rows exact).** The drift check at the start of the round passed (`ustatusviews UStatusViews.obj OK`) and the
end-of-round check passes again after the last restore (`ustatusviews UStatusViews.obj OK`): the source on disk still compiles to
the canonical `build-a` object, so the canonical a/b builds, the evidence and the input audit stand unchanged.

### The three residual members, with the new levers
- **`?CalcCouncilGraph@TStatusPicture@@QAEXXZ` — 51 / 126 equal, first_difference 3, differing 75.** The residual is
  (a) the callee-saved rotation (`this`/`bars`/offset: target `edi`/`edi`/`ebp` vs build `ebp`/`ebp`/`edi`), (b) the sum/walk
  split (target: the walk in `eax` with `add eax,ebp` and the sum in `ecx`; build: a lea-copy into `ecx` with the sum in `eax`),
  and (c) the block layout — the target's `else` arm (`barIds_[i] = -1`) is **out of line** at +0x74, while the candidate hoists that
  store into the join and executes it *before* the branch (+0x37), because the candidate's source stores it in **both** arms.
  Removing the redundant true-arm store — the exact change (c) calls for — was measured again and is **catastrophic**:
  **51 → 1 equal** (first_difference 0, differing 129). The store's removal changes the loop's live-value set and VC5 then drops the
  `ReallyInTheGame` call's argument setup entirely; the wall recorded in round 5 (51 → 33) still holds, and the join-block store
  hoisting is confirmed as allocator-internal for this module.
- **`?CalcStandardGraph@TStatusPicture@@QAEXXZ` — 130 / 584 equal, first_difference 2, differing 454.** The **call-chain shape**
  (the two case-1 calls written as one chain, `sum += gGreatPowers[i]->GetSlot49((short)j) * (gTradeMgr->IsAMaterial((short)j) ? 3 : 1);`,
  which removes the live `v` and should move the callee-save set and the frame together) was measured: **130 → 35 equal**
  (first_difference 0, differing 572) — the chain changes the frame and the whole prologue. Scoping the load-bearing `long *bar = bars_;`
  alias to the case-1 block (to shorten its live range and drop the extra frame dword) was measured too: **130 → 32 equal**
  (first_difference 0). The alias must stay at function top (round 3's finding) — it is what re-aligns `i`→`ebx` and the
  `gGreatPowers` walker→`edi` — and it is also the value that costs the extra frame dword.
- **`?SwitchStatusMode@TStatusPicture@@QAEXH@Z` — 215 / 365 equal, first_difference 2, differing 150.** The prologue differs in one
  register role only: the target copies `this` into `ebx` **before** the `push ebp/esi/edi` (`mov ebx,ecx` at +0x02) and loads the
  incoming `mode` into `edi` at +0x42; the candidate copies `this` into `edi` after all four pushes (+0x05) and loads `mode` into `ebx`.
  The two members' remaining bytes are identical in shape (`mov [ebx+0x9c],edi` vs `mov [edi+0x9c],ebx`) — a pure callee-saved
  claim-order rotation, the wall already recorded for this module.

### The frame / slot inventory for `?CalcStandardGraph` (re-verified from the target's disassembly)
The target's frame is `sub esp,0x18` (6 dwords); the candidate's is `sub esp,0x1c` (7 dwords). Slot map (offsets from the frame
bottom, i.e. after `sub esp`):

| slot | target | candidate |
|---|---|---|
| +0x00 | the `barIds_` pointer (`lea eax,[esi+0xb8]`) | — |
| +0x04 | 0 | 0 |
| +0x08 | the `gGreatPowers` base (`mov edi,0x7606a0`) | the `this` copy |
| +0x0c | the `this` copy (`mov [esp+0x1c],esi`) | 0 |
| +0x10 | 0 | the `barIds_` pointer |
| +0x14 | the `bars_` pointer (`lea ebp,[esi+0xa0]`) | the case-1 address (`sub eax,ebx`) |
| +0x18 | (unused — the frame is 6 dwords) | the `bars_` pointer — **the extra dword** |

Both compilations hold the same **four** live values (the `barIds_` base, the `gGreatPowers` base, the `this` copy and the `bars_`
base); the candidate additionally keeps the case-1 address live across the switch (the `bar` alias's contribution) and therefore needs
a seventh dword. Since the alias cannot be removed (it is what aligns the loop pseudos) nor scoped (measured: 130 → 32), the extra
dword stands with the current source.

### Walls confirmed (not to be re-attempted here)
The callee-saved claim order, the join-block store hoisting and the frame-one-dword-over rotation — each re-measured this round and
each still allocator-internal.

## Round-8 closure pass (2027-01-01) — the three residuals decoded IN FULL; no source change survived

**Result: no source change survived; the module state is unchanged (12 / 15 exact outside
relocations, 1,622 / 2,301 unmasked bytes, 8 / 8 data rows exact; Switch 215/365, Council
51/126, Standard 130/584).** The round decoded all three residual bodies instruction-by-instruction
against the pinned target (disassembly of both sides, relocations annotated) and measured six
probes (tags `usv-r8a`..`usv-r8e`, throwaway drift tags only; ~7 compile+compare cycles). The
stored evidence in `.local/evidence/modules/ustatusviews-{a,b}.json` still describes the current
source: the drift check passed at round start, after every revert, and twice at round end
(`ustatusviews UStatusViews.obj OK` ×4; snapshot `snap-0` restored before every build, source
hashes verified before and after).

### Semantic audit — all three functions CLEARED (no guess remains)

- `CalcCouncilGraph` — trip counts 6 outer (offset walker 0x1100→0x1160 step 0x10, `jl`) and
  4 inner (`mov edx,4` down-counter `dec/jne`); `(short)sum` (`movsx ecx,cx/ecx,ax`) ×
  `kMaxBarLength` (`movsx`) / 400 verified (magic `0x51eb851f`, `sar 7`, sign-corrected — both
  sides identical). Every call (`Reset`, `ReallyInTheGame`, `SortByBarLength`) resolves to a real
  member or thunk; nothing to invent. CLEARED.
- `SwitchStatusMode` — the target's loop is the **same codegen family as the target's Council
  loop**: identical walker set (i=EBX, offset=EBP, ids=ESI, bars=EDI), identical increment order
  (bars→ids→offset→counter), identical walk/sum rotation (walk EAX `add eax,ebp`, sum ECX), else
  arm out of line at the end. The build's retained loop already matches ALL FOUR target loop
  roles; its extra `bars_[i]=0; barIds_[i]=0;` stores are dead but emitted (semantically
  equivalent), and the build's induction free-ride is verified sound: `i` inherits the incoming
  `mode`'s EBX through the `mode==0` branch (EBX==0 is guaranteed on the loop path), where the
  target spends an explicit `xor ebx,ebx`. CLEARED.
- `CalcStandardGraph` — all 9 cases verified against the jump table (source order
  1,2,3,4,5,8,6,7,9): case-1 j-loop 28 (`cmp esi,0x1c/jl`, `/5` magic `0x66666667 sar 1`),
  case-7 k-loop 4 (both sides iterate gWeights[0..3]), case-8 `/10` (`0x66666667 sar 2`),
  NormalizeAsNeeded tail inlined with the exact 5-iteration down-counter. The case-6/7 null
  guards reproduce the target **including the UB path** (`xor eax,eax; mov edx,[eax+0x2c]` —
  the target really reads [0x2c] from null when `gGreatPowers[i]==0`, matching the `(p ? p->x :
  0)->y` spelling). CLEARED.

### Decode findings (new, measured)

- **Claim-position rule**: in every one of the six prologues (both compilers, all three
  functions), `this` is claimed (`mov reg,ecx`) immediately after the push of its own register,
  and all other prologue initialisations follow the same rule. The entire Switch/Council
  "claim-order" residual therefore reduces to WHICH callee-saved slot the allocator gives `this`
  (target: Switch EBX/slot 1, Council EDI/slot 4, Standard ESI/slot 3 vs build: EDI/4, EBP/2,
  EBP/2); the interleaved pushes/loads and the spill positions are all downstream of that
  choice. Re-confirms the rounds-5..7 wall at mechanism level.
- **The induction trade-off is real and exclusive**: the target's Switch loop end test is
  `cmp ebp,0x1160/jl` — a strength-reduced group-offset compare, i.e. the original induction was
  `int` width (as in Council), NOT the build's `short i` (`cmp bx,6`). Measured: switching the
  retained Switch loop to `int i` fixes the end-test shape (`cmp ebx,0x1160` — 2-byte-for-2-byte
  target shape) but rotates the counter/offset roles (i→EBP, offset→EBX — the same transposition
  family as Council), 215→208 (−7; totals 1,622→1,615). The `short` form keeps all four target
  loop roles and the free-ride; `int` keeps the end test. The two cannot be had from the
  induction type alone — wall.
- **`k <= 3` ≡ `k < 4`** under VC 5.0 SP3: the target's case-7 trip test walks the weight
  pointer to `gWeights+6` with `jle` (a `<=`-flavoured form) while the build walks to
  `gWeights+8` with `jl`; spelling the source `k <= 3` measured byte-identical (the backend
  normalizes the bound). Not a source lever.
- **`sum`-init sinking is scheduler-controlled**: declaring case-7's `short sum = 0;` after the
  `arr` chain (matching the target's emitted `xor edx,edx` position, which comes after the
  `field_1e8_` load) measured byte-identical — the front end/scheduler places the init, not the
  declaration order.
- **The council `-1` store spelling is a fold class**: spelling the dead store as a common
  statement before the `if` (removing the else arm entirely — one web instead of two identical
  stores) produced a byte-identical object (51/126). Together with round 2's polarity fold
  (re-measured this round on the current Switch body: byte-identical 215), every branch/store
  arrangement of the semantically-equivalent `-1` store lowers to the same two objects; the
  target's else-at-end shape is unreachable from any of them (rounds 5/7: removing the true-arm
  store collapses allocation to 33/1). Wall confirmed.

### Probe ledger (all reverted; canonical source = `snap-0`, md5s in `/tmp/opencode/ustatusviews/hash-0.txt`)

| probe | member | before→after | verdict |
|---|---|---|---|
| `usv-r8a` Switch `short i`→`int i` | SwitchStatusMode | 215→208 (−7; total 1,622→1,615) | negative — end-test shape fixed, roles rotated (wall above) |
| `usv-r8b` Switch branch polarity flip (direct form) | SwitchStatusMode | 215→215 byte-identical | fold (re-confirms round 2 on the current body) |
| `usv-r8c` `long * const bar = bars_;` | CalcStandardGraph | 130→130 byte-identical | fold |
| `usv-r8d` case-7 `k<4`→`k<=3` + `sum` declared after `arr` | CalcStandardGraph | 130→130 byte-identical | fold (two decode facts banked above) |
| `usv-r8e` Council `-1` store as common statement (else arm removed) | CalcCouncilGraph | 51→51 byte-identical | fold |

The 12 exact members and the 8 data rows were re-verified against the canonical evidence after
every build; none regressed in any probe. Built vs target lengths (§5, `built_stripped` vs
`target_stripped`, canonical evidence, unchanged): SwitchStatusMode 397 vs 396 (+1), Council
154 = 154, Standard 683 = 683 (section 684 incl. padding/jump table).

### Standing walls after round 8 (do not re-attempt without a new mechanism)

1. Callee-saved slot assignment for `this` (all three members; now reduced to the claim-position
   rule above) — allocator-internal.
2. The walk/sum EAX/ECX rotation in both council loops — allocator-internal (in-place named
   walkers, deferred declarations and commuted spellings all fold, rounds 2/5/7).
3. The Council else-at-end block shape (requires the target's else-only source, whose spelling
   collapses allocation: 33/126 and 1/129) and the one-extra-frame-dword / four-pseudo rotation
   in CalcStandardGraph (the case-1 `bar` alias is load-bearing: removal 67/584, scoping 32/584,
   chain 35/584, rounds 3/6/7) — re-confirmed from the fresh decode.

## Member table (15 code rows, 8 data rows)

| # | symbol | target entry | size | object outside relocs / reloc sites | linked result |
|---|--------|--------------|------|-------------------------------------|---------------|
| 1 | `?CreateObject@TStatusPicture@@SGPAVCObject@@XZ` | `0x00606fb0` | 93 | 65/65, 7 | exact outside address bytes; first diff 3 |
| 2 | `?GetRuntimeClass@TStatusPicture@@UBEPAUCRuntimeClass@@XZ` | `0x00607030` | 6 | 2/2, 1 | non-exact (reloc/address); first diff 1 |
| 3 | `??0TStatusPicture@@QAE@XZ` | `0x00607050` | 28 | 20/20, 2 | non-exact (reloc/address); first diff 4 |
| 4 | `??_GTStatusPicture@@UAEPAXI@Z` | `0x00607080` | 30 | 22/22, 2 | non-exact (reloc/address); first diff 4 |
| 5 | `??1TStatusPicture@@UAE@XZ` | `0x006070b0` | 5 | 1/1, 1 | non-exact (reloc/address); first diff 1 |
| 6 | `?Free@TStatusPicture@@UAEXXZ` | `0x006070d0` | 5 | 1/1, 1 | non-exact (reloc/address); first diff 1 |
| 7 | `?DoPostCreate@TStatusPicture@@UAEXPAVTDocument@@@Z` | `0x006070f0` | 351 | 299/299, 13 | non-exact (calls/data address bytes); first diff 11 |
| 8 | `?SwitchStatusMode@TStatusPicture@@QAEXH@Z` | `0x006072b0` | 397 | 215/365, 8 | partial; first diff 2; compiled body ends at 401 |
| 9 | `?DoEvent@TStatusPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0x006074b0` | 151 | 139/139, 3 | non-exact (call address bytes); first diff 101 |
| 10 | `?Draw@TStatusPicture@@UAEXABVVRect@@@Z` | `0x00607580` | 493 | 369/369, 31 | non-exact (address bytes); first diff 3 |
| 11 | `?DrawBar@TStatusPicture@@QAEXFFF@Z` | `0x006077f0` | 128 | 100/100, 7 | non-exact (address bytes); first diff 11 |
| 12 | `?CalcCouncilGraph@TStatusPicture@@QAEXXZ` | `0x00607890` | 154 | 51/126, 7 | partial; first diff 3 |
| 13 | `?CalcStandardGraph@TStatusPicture@@QAEXXZ` | `0x00607960` | 684 | 130/584, 25 | partial; first diff 2 |
| 14 | `?SortByBarLength@TStatusPicture@@QAEXXZ` | `0x00607cc0` | 139 | 139/139, 0 | **exact linked** 139 bytes |
| 15 | `?NormalizeAsNeeded@TStatusPicture@@QAEXXZ` | `0x00607d80` | 77 | 69/69, 2 | non-exact (data address bytes); first diff 3 |
| D1 | `?classTStatusPicture@TStatusPicture@@2UCRuntimeClass@@B` | `0x00710f70` | 24 | data | exact outside 12 masked pointer bytes |
| D2 | `??_7TStatusPicture@@6B@` | `0x00710fb0` | 472 | data | all 472 bytes relocation-masked (118 slots) |
| D3 | `?kBarLeft@@3FA` | `0x00750134` | 2 | data | exact 2/2 |
| D4 | `?kBarHeight@@3FA` | `0x00750138` | 2 | data | exact 2/2 |
| D5 | `?kMaxBarLength@@3FA` | `0x0075013c` | 2 | data | exact 2/2 |
| D6 | `?kFirstSlotY@@3FA` | `0x00750140` | 2 | data | exact 2/2 |
| D7 | `?kSlotHeight@@3FA` | `0x00750144` | 2 | data | exact 2/2 |
| D8 | `??_C@_0P@HLIK@TStatusPicture?$AA@` | `0x0075014c` | 15 | data | exact 15/15 |

Total object code comparison: 15 functions compared, 12 exact outside relocations,
1 raw exact (`SortByBarLength`), 0 missing, 2,301 unmasked bytes compared, 1,622 equal,
440 relocation bytes. Gaps: 1 compared, 1 exact, 48 exact bytes, 0 layout differences.

## module_evidence summary (build a and build b identical apart from timestamps)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (`build-a` and `build-b`): 20,648 bytes.
- Module identity digest: `51d677a0dea56c05c56a75c6782f262d30eb17730beda0c5deb181122468e226`
- Build a identity: object
  `cffc1c59b578ce71e972f20cd3ac62b353367052f59ff1a1dd16a4968ed22d72`,
  build/image `25edf13de7afef126ee518ad21de3a7fc3077441617c4010142e672423ee792d`
- Build b identity: object
  `91cf1cbce4091971faf76d83b18f530a9fc7c2b54c2418773befb9d7eaa139bc`,
  build/image `21f12d8cbf92a9c6d10355025ca176471569c5a389190039759608ebd4987781`
- Functions: 15; object compared 15, missing 0, raw_exact 1,
  exact_outside_relocations 12, bytes_compared 2,301, bytes_equal 1,622,
  relocation_bytes 440.
- Linked: compared 15, missing 0, exact 1 (`SortByBarLength`), exact_bytes 139,
  exact_with_padding 1 (144 bytes). All other linked functions contain test-host
  relocation/address bytes and therefore are non-exact at linked addresses; the object
  report is the meaningful measure for source equality.
- Data: 8 objects; bytes_compared 37, bytes_equal 37, exact 6,
  exact_outside_relocations 7, missing 0, relocation_bytes 484. Note:
  `??_7TStatusPicture@@6B@` has all 472 bytes covered by the linked relocation mask
  (118 pointers), so `check_function` reports `exact_outside_masks = false` because it
  requires at least one unmasked byte even though no unmasked byte differs; the vtable
  slot structure is the reconstructed 118-slot `TBackgroundPicture` layout ending in
  `ConsiderClipping` slot 117.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, at least 3 seconds apart, into clean
`usv-a2` and `usv-b2` output directories and copied to `build-a` / `build-b`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `UStatusViews.obj` | 20,648 | `cffc1c59b578ce71e972f20cd3ac62b353367052f59ff1a1dd16a4968ed22d72` | `91cf1cbce4091971faf76d83b18f530a9fc7c2b54c2418773befb9d7eaa139bc` |
| `host.obj` | 70,669 | `43c915cf23db5f00b09e33de2b9783dcc06e3c95b6a076bc5e71e50a66939e1c` | `f7fd9ed5e97db89979f5c87599deadfdd4c563422806b2aec57c5013d887aced` |
| `host.exe` | 342,016 | `25edf13de7afef126ee518ad21de3a7fc3077441617c4010142e672423ee792d` | `21f12d8cbf92a9c6d10355025ca176471569c5a389190039759608ebd4987781` |
| `host.map` | 309,846 | `b7d6b1e8733f2531884c104b9beecd6c58c5011b467cc42a056a95d30bd93bc7` | `5146cc1125c2208ea2f0a924a255d685ffa60cfe224f798523f10c9480fc4e51` |

Byte comparison: `UStatusViews.obj` and `host.obj` differ only at byte 5 (COFF
timestamp); `host.exe` differs only at byte 185 (PE timestamp); `host.map` differs
only at offsets 30, 31, 52 (timestamp text); `cl.log`, `cl3.log`, `link.log` are
identical between builds. All code, relocations, symbols and summaries agree.

## Input audit

Public summary (`input_audit_ustatusviews_public.json`): 3 source files, 1,715 lines,
0 binary inputs, 0 placeholder marker lines, 0 byte arrays, 0 hex string literals,
0 number arrays, 0 inline assembly lines, 7 string literals (all class names present in
the reference), 0 sequences/bytes found in the reference. The 142 empty bodies and 42
constant-return bodies are link driver/declaration shapes in `host.cpp` and
`decls.h`, not candidate `UStatusViews.cpp` code. Per-file private listing:

- `src/UStatusViews.cpp`: 258 lines, 0 markers, 0 empty bodies, 0 constant returns,
  0 arrays/hex/inline asm/strings.
- `src/decls.h`: 689 lines, 0 markers, 12 empty inline bodies, 0 constant returns,
  2 class-name string literals (both in the reference).
- `src/host.cpp`: 765 lines, 0 markers, 130 empty bodies, 42 constant returns,
  5 class-name string literals (all in the reference).

## Ledger expectation

Expected coverage rows (15 functions + 8 data rows):

```
function 0x00606fb0 93   ?CreateObject@TStatusPicture@@SGPAVCObject@@XZ
function 0x00607030 6    ?GetRuntimeClass@TStatusPicture@@UBEPAUCRuntimeClass@@XZ
function 0x00607050 28   ??0TStatusPicture@@QAE@XZ
function 0x00607080 30   ??_GTStatusPicture@@UAEPAXI@Z
function 0x006070b0 5    ??1TStatusPicture@@UAE@XZ
function 0x006070d0 5    ?Free@TStatusPicture@@UAEXXZ
function 0x006070f0 351  ?DoPostCreate@TStatusPicture@@UAEXPAVTDocument@@@Z
function 0x006072b0 397  ?SwitchStatusMode@TStatusPicture@@QAEXH@Z
function 0x006074b0 151  ?DoEvent@TStatusPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
function 0x00607580 493  ?Draw@TStatusPicture@@UAEXABVVRect@@@Z
function 0x006077f0 128  ?DrawBar@TStatusPicture@@QAEXFFF@Z
function 0x00607890 154  ?CalcCouncilGraph@TStatusPicture@@QAEXXZ
function 0x00607960 684  ?CalcStandardGraph@TStatusPicture@@QAEXXZ
function 0x00607cc0 139  ?SortByBarLength@TStatusPicture@@QAEXXZ
function 0x00607d80 77   ?NormalizeAsNeeded@TStatusPicture@@QAEXXZ
data     0x00710f70 24   ?classTStatusPicture@TStatusPicture@@2UCRuntimeClass@@B
data     0x00710fb0 472  ??_7TStatusPicture@@6B@
data     0x00750134 2    ?kBarLeft@@3FA
data     0x00750138 2    ?kBarHeight@@3FA
data     0x0075013c 2    ?kMaxBarLength@@3FA
data     0x00750140 2    ?kFirstSlotY@@3FA
data     0x00750144 2    ?kSlotHeight@@3FA
data     0x0075014c 15   ??_C@_0P@HLIK@TStatusPicture?$AA@
```

Expected status: **partial**. In the compiler object 12 of 15 functions are exact
outside relocation sites (including `DrawBar` when built with the recorded declaration
environment); `SortByBarLength` is raw exact; `SwitchStatusMode`, `CalcCouncilGraph`
and `CalcStandardGraph` are semantic/structural matches with documented
register-allocation/spill residual. The closure passes moved the object prefix match
to 1,622/2,301 equal unmasked bytes (Switch 215/365, Council 51/126, Standard
130/584 after round 3's live named alias) while preserving all 12 exact members; none
of the three residual functions is byte-identical outside relocations yet. The 8 data
rows are represented with their target layouts and values; the vtable is
relocation-only in the linked report. In the host-linked module evidence 1/15 rows
(`SortByBarLength`) are raw exact because all other linked rows contain host-address
relocations, as in the project precedents.
## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`) and
  replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"`. `src/UStatusViews.cpp` and `src/host.cpp` untouched
  (no field renames or link stubs needed).
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp): object **12/15** exact outside relocations (**1622/2301** B, 1 raw exact, 440 reloc B), linked **1/15** exact (**139** B; **1/15** padded, **144** B), gaps **1/1** exact (48 B, 0 layout diffs), data **7/8** exact outside relocs (6 raw exact, 37/37 B, 484 reloc B);
  0 object-field diffs, 0 linked/data diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline (21 `.text` sections, 2942 B identical).
- Input audit regenerated (`source_files=4`, `source_lines=1791`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=7/8` in reference — only `#include "tcommand.h"` new; `empty_bodies` 142→143). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`ustatusviews-{a,b}.json`, `-public.json`, `reports-ustatusviews-{a,b}/`, `input_audit_ustatusviews_{private,public}.json`).
- Canonical digests (`ustatusviews-{a,b}-public.json`): `identity.module` `51d677a0dea56c05c56a75c6782f262d30eb17730beda0c5deb181122468e226` (unchanged);
  `build-a` object `51bf74c87defc20720d335b25bc289eafb9cc86e8543db4906527d7cfb7ab3c8`, exe `ce6b71ee8ff528da29a44cc7ec7fe859bbfee75a4dc2678a6e7969cd764ae0e9`;
  `build-b` object `4058cb0e691e0357bd12f004ac947f5b653db4f14c142af267c6f8c597d280e8`, exe `93e4f724752ebcaf7f3b1536e59a7caf2f14c92cc7df9142990a1074acbbbdb0`.
