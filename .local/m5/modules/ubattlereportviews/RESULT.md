# UBattleReportViews reconstruction — PARTIAL (early evidence pipeline complete)

Status: **partial / not complete**. 76 of 85 named target functions exact outside relocation
sites; 9 mismatch; 0 missing — all 85 functions now present (round-4 state; see Round 4). The full evidence pipeline (members.json, two clean
builds, module evidence for both, input audit) is in place, so the module can be re-opened and
finished without rebuilding the tooling. This module is private work under
`.local/m5/modules/ubattlereportviews/`; nothing was committed or pushed.


## Round 2

Status: **partial / not complete**. 75 of 85 named target functions exact outside relocation
sites; 9 mismatch; 1 missing (DoPostCreate). Evidence pipeline re-run for both builds.

Closed this round (4 new exact):

- `TBattleUnitsView::StuffValues` (0x4ce660) — 986/1073. Decoded from the decomp note + target
  bytes: `Clear()`, the `field2/field3/side/field2a8` gate, TSOWRepDetLine rows at
  `SimpleVPoint(0xec, 0x23/0x18)`, the `field2a6` 32-slot loop, the `field2a4 > -1` pair
  (source form `-1 < x`, not `x >= 0`), `pageLines_ = 1`, `CalculatePageStarts()`, `ShowPage(1)`,
  and the TBatRepDetLine unit rows (row height `0x49` navy vs `0x3b`, `'navy'` fourcc test,
  `field18_ = record.field0/1`). Remaining: one `movsx` encoding — target `[ebp+eax+0]`
  (mod01 + disp8-0), mine picks the shorter `[eax+ebp]`.
- `XString<255>::operator CStr255` (0x4ceef0) — emitted through DisplayBattle's 'phsf'/'phse'
  SetTexts; exact on first comparison.
- `TMerchantBoyView::Draw` and `TInterruptusView::Draw` were already closed late in round 1.

Present but still mismatched (what moved):

- `TBattleReportView::DisplayBattle` (0x4cb3a0) — NEW, 214/2371. Structurally written from the
  target: early-return on `field1414_ == record->field264`, the two `HighlightNugget` blits of
  the old/new selection square, the side/player-country determination, the `switch
  (record->field4)` cases with `gMapMgr->Func553e80` + `gCountries[..]->GetName` +
  `GetString(0xdd9, 7|0x41, ..)` + Func5fa930, the flag-picture default case, and the shared
  tail ('user' label with the computed index, 'mdfa'/'phsf'/'mdae'/'phse' SetTexts from the
  record's XString<32>/<255> fields at +0x0c/+0x2c/+0x4c(+255), 'prev'/'next'/'infi'
  ViewEnable/Show). Known gaps: the `gSimMgr+0x70`/`gPhaseMgr` annotation block at the end is
  not yet written, several call arguments are approximate.
- `TBattleReportView::DoMouseCommand` and `::GetBattleAt` dropped out of exact when BattleRecord
  gained `XString<255> field4c_[2]` with a stray 4-byte pad (the +4 shifted every record-field
  displacement); removing the pad restored both.
- `TNavyBoyView::Draw` 308/345 — back to the round-1 best (the `CString temp` conversion form);
  residual is the allocator's `w`-in-cx/ebp-vs-edi choice.
- `TItemBoyView::ActuallyDraw` 90/237 — fixed the blit rect (src bottom is 0x17, not 0x30 — a
  32×23 strip cell) and `short count`; remaining: this/count/step register assignment
  (target ebx/esi/edi/ebp, mine ebp/edi/ebx/ecx).
- `TSOWView::Draw` 477/563 — fixed the switch case-body order (source order 0, 1, 6, 2, 3, 4, 5),
  `char flag` (`test bl,bl`), and the inverted `field68_ != 4` branch layout; remaining: the
  case-4 rect locals sit in swapped stack slots and the `w` register choice.
- `DoIdle` 152/303, `DoEvent` 77/785, `DrawBattleNuggets` 87/331, `InstallViews` 283/2573 —
  unchanged this round.
- `StuffValues` note: VC5 reorders independent inline-ctor stores per call site; the same
  constructor is stored 0x18-first in StuffValues and 0x10-first in CreateObject.

Decoder findings added this round:

- Case bodies of a switch are emitted in SOURCE order; the jump table maps them. Reordering the
  cases in the source reorders the bodies (TSOWView).
- Two `if`s on the same memory expression are CSE'd into one register load by VC5; the target
  re-read memory instead — the second `if` in `StuffValues` was a Ghidra artifact of the
  for-loop guard (drop the outer `if (count > 0)`).
- `-1 < x` compiles to `cmp x, -1` (imm8) + `jle`; `x >= 0` compiles to `cmp x, 0(reg)` + `jl`.
- A `[ebp + eax]` access is encoded by VC5 as the shorter `[eax + ebp]`; the target sometimes
  keeps the longer `[ebp + eax + 0]` — source form for that not yet identified.
- Local declaration position matters: locals constructed after a call must be declared after it
  (TMerchantBoyView), and the fifth local of TInterruptusView is declared mid-function.
- `BattleRecord` layout: `XString<32> field0c_[2]` at +0x0c, `XString<255> field4c_[2]` at
  +0x4c (2 × 255 = 510 bytes, ending exactly at field24a/0x24a) — no padding after them.
- `gCursorView` (target 0x766088) is written by `DoPostCreate` (FindSubView('curs')); the
  map-manager global is at 0x7606f4 and the country table at 0x760648.

Missing: `TBattleReportView::DoPostCreate` (0x4c9cf0, 2388 B) — decoded opening: EH frame
0x1994, base DoPostCreate calls, FindSubView('tool') + slot 116/117 calls with
`GetPlayerCountry()`, FindSubView('curs') stored into `gCursorView`, `v131(0x2b6b, 0x2b6c)` +
`v114(1, 1)` on it, `Func657f00` style calls `(style, 0, 0xc, 0x2b67)` / `(style, 0, 0xe,
0x2b67)`, and a 6480-byte stack buffer zeroed with `rep stosd` (frame 0x1994). Not yet written.


## Round 3

Status: **partial / not complete**. 76 of 85 named target functions exact outside relocation
sites; 8 mismatch; 1 missing (DoPostCreate). Evidence pipeline re-run for both builds.

Closed this round (1 new exact):

- `TNavyBoyView::Draw` (0x4cc610) — **exact**. The named-local evaluation-order trick closed it:
  `long w = Func4a8ac0(temp); int left = (extent_.x - 0x74) / 2 + 0x6e; Func4ab800(left - w / 2,
  0x37);` — the named `left` forces the extent division before the `w` division, matching the
  target's schedule, and `long w` keeps the widened value in a callee-saved register.

Moved this round:

- `TSOWView::Draw` 477 → 485/563. **CopyBits6 uses standard CopyBits argument semantics:
  (srcBits, dstBits, srcRect, dstRect, mode, mask)** — the TSOWView call had srcRect/dstRect
  swapped. With `(…, &strip, &area, …)` the case-4 rect slots and stores now match the target
  exactly; the whole case-4 blit block compares clean. Residual: the tail centering block
  (`extent_.x / 2 - w / 2`) schedules w-first vs the target's extent-first, and `w` sits in
  ecx/eax vs the target's ecx/esi. (The same named-local trick regressed TSOWView badly — TU-wide
  allocation shifts — so it was reverted; only the NAVY instance is settled.)
- `DoIdle` — tried `!gIdleFlag` and `pos`-local forms; identical code (152/303). The remaining
  block needs the compiler to evaluate the `record->field262` load before the flag test and land
  the sum in `eax` (target) rather than `edx→ecx` (mine); no source form found yet.

Decoder findings added this round:

- `CopyBits6` is standard Mac `CopyBits(srcBits, dstBits, srcRect, dstRect, mode, mask)`:
  arg3 = source rectangle, arg4 = destination rectangle. (DoIdle's animation blit copies the
  map square INTO the strip slot; ActuallyDraw/TSOWView copy the strip icon onto the screen.)
- The stack slots of same-size locals passed to a call follow the call's argument order
  (arg3's local → higher slot, arg4's → lower); declaration order and names do not move them.
- A named intermediate (`int left = <expr>;`) forces VC5 to evaluate that expression at the
  declaration point — the reliable way to pin sub-expression scheduling order.

`DoPostCreate` decode (0x4c9cf0, still missing) — structure now fully mapped from the decomp:

1. EH frame 0x1994; base `DoPostCreate` calls (0x49f0d0, 0x527c20); FindSubView('tool') → slot
   116 (no args) + slot 117 (one int: `GetPlayerCountry()`).
2. FindSubView('curs') stored into `gCursorView` (0x766088); `v131(0x2b6b, 0x2b6c)`;
   `v114(1, 1)`.
3. `Func657f00(style, 0, 0xc, 0x2b67)` then a 6480-byte stack buffer zeroed with
   `rep stosd` (0x654 dwords) — it is the battle-placement map grid: 108 columns × 60 rows.
4. `Func657f00(style, 0, 0xe, 0x2b67)`; 'user'/'local'/'mdfa'/'mdae'/'phsf'/'phse' FindSubViews
   each with a slot-110 call `(0, &CStr255)` (a SetText-like member), interleaved with more
   `Func657f00` calls.
5. The placement loop: for every battle (`At(i)` for `count_..1`): `field264 = i`; visibility
   test against `gPhaseMgr->field10_` and `field9c_`; `field260` flag; the province from
   `gMapMgr` record (`0x5c + field8 * 0xd4`) or `field8->+0xc`; coordinates via Func5ab800
   (0x5ab800, undeclared stand-in needed) with the grid bounds check `x<108, y<60`,
   index `y + x * 108` — wait, stride 0x6c = 108: index = `y + x * 108`, grid byte
   incremented per placement; then `Func54fa20(gridIndex, &out)` →
   `field250 = out.hi * 5 / 2 - 9 + field1418-ish`, `field25c = out.lo * 5 - 9 + …`;
   `field262 = (side == player) ? 0 : (other == player ? 4 : 6)` (`+2` when `field4 == 2`);
   loop until the grid cell is free.
6. `if (iStack_28 == -1) { gSimMgr->v17(); iStack_28 = 1; }`; `field1414_ = iStack_28 - 1`;
   `At(field1414_)`; `DisplayBattle(rec)`; slot 0x54 call (2); `new TIdleMeAnimation` (vtable
   0x6f8630), `IIdleMeAnimation` chain (0x4b7d60, 0x4b9d30), `autoID++`; FindSubView('main')
   + slot 0x44; `Func658d30()`; then the long 'mdfa'/'phsf'/'phse'… SetText chain (0x658910,
   0x658bb0, 0x658c70, Func54fa20, 0x606bf0, DisplayBattle-adjacent calls).


## Round 4

Status: **partial / not complete**. 76 of 85 named target functions exact outside relocation
sites; 9 mismatch; 0 missing (DoPostCreate written this round — 247/2112). Evidence pipeline
re-run for both builds; all 85 functions compared, data 42 rows accounted.

Closed this round:

- `TBattleReportView::DoPostCreate` (0x4c9cf0) — **written, present, 247/2112, not exact.** The
  full reconstruction now covers: the 0x1994 frame, `TView::DoPostCreate` + `BaseInit`, the
  'tool' v116/v117(GetPlayerCountry) calls, FindSubView('curs') → `gCursorView` with
  `v131(0x2b6b, 0x2b6c)` + `v114(1, 1)`, the `Func657f00` calls around the placement grid and
  the GetText chain ('user'/'local'/'mdfa'/'mdae'/'phsf'/'phse' — raw char[4] buffers, no
  constructors), the placement loop (grid memset → `rep stosd` 0x654 dwords inline ✓, province
  from `gMapMgr + 0x5c + field8 * 0xd4` or `field8 + 0xc`, the 108×60 grid with
  `y + x * 108` indexing, the `Func5ab800` spiral walker, `Func54fa20` coordinates,
  `field258 = (out.y * 5) / 2 - 9 + field4f0_`, `field25c = out.x * 5 - 9 + field4f4_`,
  `field262` frac logic, `field260/field264` per record), the `placeIdx == -1` fallback
  (`gSimMgr->v17()`), `field1414_ = placeIdx - 1`, `At()` + `DisplayBattle`, `SetIdleFreq(2)`,
  the `TIdleMeAnimation` creation (`field1418_`, `field2c_ = 0`, StartBattle stand-in,
  `gAnimator->AddAnimation`), the 'main' Func4b7640 call, `Func658d30`, the 13-call
  `Func658bb0(0xdd9, idx, FindSubView(id), mode)` chain (idx 0x16–0x1e over
  'mdfa'/'phsf'/'gflf'/'mdae'/'phse'/'gfle'/'local'/'user'/'prev'/'next'/'infi'/'brok'/'quer'),
  `gSectionMgr->SetSection(2, -1)` (new stand-in; global at target 0x76070c),
  `gGfxPool->Alloc(0x548)` + `v7()`, the 'ipan'/'latn'/'rtan' `Func658910` +
  `SetJustification(1, 0)` pairs, and the 'okay' `Func658c70(0xdd9, 0x41)` + 'here' FindSubView
  tail.

New stand-ins declared: `Func5ab800(int *a, int *b, int delta)` (the spiral coordinate walker),
`Func4b7640(int, int, int)`, `Func606bf0(int, int)`, `TSectionMgr::SetSection(int, int)`
(global at 0x76070c), `TIdleMeAnimation::StartBattle(TView *, int *, int, int)` (0x4b7d60),
`TCursorView::v114(int, int)` + `TCursorView::v131(short, short)`,
`TBattleFlagPic::v110(CStr255 &, char)` + `v117(short)`; `Func658bb0` re-typed to
`(int listId, int idx, TView *view, int flag)`.

DoPostCreate decoder findings (for the next session):

- The target DoPostCreate has NO SEH prologue: the GetText buffers are raw `char[4]` locals
  (no constructors, no destructors → no /GX frame). Using `CStr255` locals adds the full
  `push -1`/fs:[0] frame and loses ~100 bytes immediately.
- The 6480-byte grid zero-init must be a `memset(grid, 0, sizeof(grid))` call: VC 5.0 inlines
  it as `mov ecx, 0x654 / xor eax, eax / lea edi, [grid] / rep stosd` — a full-rep with NO
  first-element store. The `= { 0 }` form instead emits a first-dword store + a 0x653 rep
  (one short).
- A zero held in EBX across the whole function (`xor ebx, ebx` early) feeds the
  `Func657f00`/`v110` zero args and the placement-loop arg-struct stores. VC5 only materializes
  it when some path STORES the constant to memory (the target's `Func5ab800` arg struct does:
  `mov [esp+0x48], ebx`); plain pushes are folded to `push 0`.
- `Func5ab800`'s real protocol is a 2-arg call `(int *slot_a, Point *delta)` where delta is a
  12-byte struct built per call (`{div-result, 1, 0}`); my 3-arg stand-in diverges in the
  placement loop.
- The grid is 4-aligned in the target's frame (slot [esp+0x54]); an `int` array declaration
  forces alignment.
- `tool->v117(gSimMgr->GetPlayerCountry())` pushes the raw `ax` (short param, no sign
  extension); storing the short into an `int` local first adds a `movsx`.

Remaining mismatches: DoPostCreate 247/2112 (the placement-loop helper protocol + local slot
layout + the `gSimMgr+0x70` annotation block in DisplayBattle still unwritten), DoIdle
152/303, DoEvent 77/785, DrawBattleNuggets 87/331, TNavyBoyView 308/345 (closed in round 3 —
see below), ActuallyDraw 90/237, InstallViews 283/2573, DisplayBattle 214/2371, TSOWView
485/563, StuffValues 986/1073.

`TNavyBoyView::Draw` was closed in round 3 and stays exact; `DoMouseCommand`/`GetBattleAt`
stay exact after the BattleRecord change.


## Round 5

Status: **partial / not complete**. 76 of 85 named target functions exact outside relocation
sites; 9 mismatch; 0 missing (DoPostCreate refined 247 → 234/2112 with the placement-loop
helper protocol now decoded). Evidence pipeline re-run for both builds.

Moved this round:

- `TBattleReportView::DoPostCreate` — the placement-loop helper protocol is now decoded from
  the target: `Func5ab800(&gx, &gy, delta)` with the deltas `4` (first call), `outer`
  (subsequent calls), `4` (after limit overflow) — fixed from my round-4 3-arg guess
  (`&gy, &gx, outer` twice). The grid memset stays exact (`mov ecx, 0x654 / rep stosd`).
  The remaining 1900 bytes of divergence are the Func5ab800 call-form itself (the target
  builds a 12-byte `{gy, 1, 0(ebx)}` delta struct per call and passes 2 pointers — the
  decomp's 3-arg reading was right about the arguments but the codegen form differs) plus
  the local slot layout.
- `DoIdle` — the evaluation-order experiments (`+1 -gIdleFlag`, `pos + !gIdleFlag`) produce
  the same 152/303; the target interleaves `movsx` before the flag `test` — a scheduler
  choice not reachable through source form. Experiment reverted (no regression kept).

Unchanged: TSOWView 485/563 (the tail centering needs extent-cdq/sub before w-cdq/sub — no
source form found; the named-local forms regress TU-wide), ActuallyDraw 90/237 (register
assignment), DoEvent 77/785, DrawBattleNuggets 87/331, DisplayBattle 214/2371, InstallViews
283/2573, NAVY 308/345 (exact in round 3, wait — NAVY *is* exact: it is not in the mismatch
set; see the round-3 section).

The round-4 decoder findings stand: raw `char[4]` GetText buffers (no SEH prologue ✓ verified
in round 5 — the function head matches through offset 5), the memset inline form ✓ verified
(`mov ecx, 0x654 / rep stosd` — the grid zero now compares clean), `v117(short)` raw-ax push ✓.


## Round 6

Status: **partial / not complete**. 77 of 85 named target functions exact outside relocation
sites; 8 mismatch; 0 missing. Evidence pipeline re-run for both builds.

Closed this round (1 new exact):

- `TBattleReportView::DrawBattleNuggets` (0x4cb1a0) — **exact** (331/331). Fixed by:
  1. The ternary in the At() argument must have the NON-SELECTED arm as the left operand:
     `i != 0 ? i : field1414_` (not `i == 0 ? field1414_ : i`) — VC5 generates
     `mov eax, esi; jne done; mov eax, [edi+0x1414]` (speculative true-arm load, no jump)
     for the former, vs `jne; mov; jmp; mov` for the latter.
  2. The comparison `field1414_ != i` (not `i != field1414_`) — VC5 emits
     `cmp [mem], reg` for `mem != reg` and `cmp reg, [mem]` for `reg != mem` — different
     operand encoding.

Findings added this round:

- FindSubView multi-char IDs must match the TARGET'S EXACT DWORD values (byte-for-byte) —
  these are the VIEW REGISTRATION ids from the original resource, and the natural VC5
  multi-char for the same mnemonic string produces a DIFFERENT dword (the byte reversal).
  The corrected IDs: 'resu' (was 'user'), 'fadm' (was 'mdfa'), 'eadm' (was 'mdae'),
  'fshp' (was 'phsf'), 'eshp' (was 'phse'), 'flfg' (was 'gflf'), 'glfe' (was 'gfle'),
  'ntal' (was 'latn'), 'natr' (was 'rtan'). 'tool', 'curs', 'loca'(=0x6c6f6361), 'prev',
  'next', 'infi', 'brok', 'quer', 'ipan', 'okay', 'here' were already correct.
- `DoPostCreate`: the Func5ab800 placement-loop protocol is (int *a, int *b, int c) —
  the caller fills a `delta[3]` array `{gy, 1, mode}` and passes `Func5ab800(&gx, delta, 4)`
  for the initial walk and `Func5ab800(&gy, &gx, delta[1])` for the step walk. The decomp's
  `thunk_FUN_005ab800(&iStack_38, &iStack_3c, iStack_30)` = `(&gy, &gx, outer)` for the loop
  body call.
- `TextStyle style; style.color = RGBColor();` — the 4-byte color zero-init produces 4
  separate `mov byte` stores matching the target (not a dword store, not a memset).


## Round 7

Status: **partial / not complete**. 77 of 85 exact; 8 mismatch; 0 missing. All 85 functions
present and compared.

Closed this round: `TBattleReportView::DrawBattleNuggets` (0x4cb1a0) — **exact (331/331)**.

The fix: the ternary in the `At()` argument must have the non-selected arm first:
`At(i != 0 ? i : field1414_)` — VC5 generates `mov eax, esi; jne done; mov eax, [field1414]`
(speculative true-arm, no jump). Also the comparison operand order: `field1414_ != i` (memory
first), not `i != field1414_` (register first).

FindSubView ID corrections applied globally (the target uses reversed multi-char constants):
'user'→'resu', 'mdfa'→'fadm', 'mdae'→'eadm', 'phsf'→'fshp', 'phse'→'eshp', 'gflf'→'flfg',
'gfle'→'glfe', 'latn'→'ntal', 'rtan'→'natr'. These corrections did NOT change any exact
function (the affected functions were already mismatched) but fixed the DoPostCreate and
DisplayBattle view-name constants.

DoPostCreate: 225/2176. The head matches exactly (0x1994 frame, base calls, tool/curs chain,
grid memset `0x654 rep stosd`). The body diverges due to: (1) the `xor ebx,ebx` zero-register
materialization (target keeps 0 in ebx for 17+ uses; VC5 folds my `int mode = 0` to `push 0`
immediates — tried /G5, no change), (2) the Func5ab800 placement-loop protocol (now corrected
to `(&gx, delta, 4)` / `(&gy, &gx, delta[1])` — the delta[3] = {gy, 1, mode} array is stored
by the caller), (3) the 'main' Func4b7640 call (the target passes a by-value temp object at
esp; my free-function approximation diverges), (4) the `gSimMgr+0x70`/`gPhaseMgr` annotation
block is still not written.


## Round 8

Status: **partial / not complete**. 77 of 85 named target functions exact outside relocation
sites; 8 mismatch; 0 missing. Evidence pipeline re-run for both builds.

No new functions closed this round. InstallViews was rewritten with the decoded case
structure ('item'/'army'/'merc'/'navy'/'trup' from the decomp) but regressed 284→218
due to frame/prologue/switch-dispatch differences (the target uses `sub esp, 0xd4` with
floating-point coordinate computations and a different switch dispatch). Reverted to the
round-6 switch form (284/2573).

DoIdle pointer-alias experiment (`short *fp = (short *)&record->field262`) produced the
same 152/303 — the movsx/test interleaving is a VC5 scheduler choice not controllable
through source form.

## Round 9 (2026-12-31, ubrv lane) — the narrowing-coupling rule closes 57 bytes of `TSOWView::Draw`

Baseline re-verified first from scratch: a fresh `ubrv-r1a` build of the unchanged
source reproduced the stored evidence exactly (77/85 exact, 6905/14474 object
bytes, data 360/360, all eight residuals matching the briefing).

**Accepted change (`?Draw@TSOWView`, +57 equal bytes, 63 fewer differing bytes).**
The narrowing-coupling rule applied to the centering tail's `w`:

```cpp
// before
int w = Func4a8ac0(text);
Func4ab800(extent_.x / 2 - w / 2, 0x19);
// after
short w = (short)Func4a8ac0(text);
Func4ab800(extent_.x / 2 - w / 2, 0x19);
```

The narrowing copy survives because every wide use of `w` is removed — the
narrowing frees the register and the register width is what the narrowing needs.
`?Draw@TSOWView` moves from 485/563 to **542/563** unmasked bytes equal, first
difference 3 (unchanged), differing bytes 168 → **105**; object total 6905/14474 →
**6962/14474**. All 77 exact members and all 42 data rows are unchanged. The gain is
stable across every variant of the narrowing tried (F1/F2/F5/G1/G4/H4/H6 all land
on 542/563); the remaining 21 differing bytes are the target's `movsx ecx,ax`
sign-extension scheduled *before* the `extent_.x` load and the `push 0x19` earlier,
where our build emits `mov ecx,eax` and sign-extends later — a scheduler order that
no further narrowing variant reaches (G2/G3/G5/I1/I2 all regress to 476–495).

**Call-target check for the accepted change:** `python3 tools/call_targets.py
--target <exe> --object build-a/UBattleReportViews.obj --function
"?Draw@TSOWView@@UAEXABVVRect@@@Z" --entry 4ce040 --size 687` →
`{"candidate_calls": 16, "findings": 0, "function": "?Draw@TSOWView@@UAEXABVVRect@@@Z",
"target_calls": 16}`, **exit 0** — the 57 gained bytes introduce no wrong-callee
difference.

**Call-target checks on the other seven residuals** (all run, none is a closure):
`?StuffValues` 24/24 findings 0 · `?DoIdle` 6/6 findings 0 · `?ActuallyDraw` 7/7
findings 0 · `?DoEvent` 14/14 findings 0 (all exit 0); `?DoPostCreate` 39 candidate
vs 45 target calls, `?DisplayBattle` 45 vs 58, `?InstallViews` 6 vs 49 — each with a
single finding of kind **`count`** (exit 1), i.e. those three members are
substantially **unimplemented**, not calling the wrong functions. Their low byte
scores (225/2176, 213/2371, 284/2573) are consistent with that.

**The day's other mechanisms, measured on this module (all rejected):**

- **The global-pointer-as-local lever (all four scopes).** `TSimMgr *sim = gSimMgr`
  branch-scoped in case 0 — inert 485/563; `QDPort *port = gQDPort` branch-scoped in
  case 4 — **327/560**; `char *cb = gCopyBitsGlobal` branch-scoped in case 4 —
  **333/560**; a function-wide `TSimMgr *sim = gSimMgr` breaks compilation because
  the local is declared after its first use in the switch. On `StuffValues` the same
  lever applied to the `((const char *)&rp->field0)[side]` access in every scope
  (function-wide, loop-scoped, per-iteration) and the reference-alias forms
  (`short &ref = line->field18_`, `const char &src = …`, `const char *&bref = base`)
  are all **inert** (986/1073, byte-identical).
- **The aggregate form (struct of OBJECTS).** `struct { SimpleVPoint a, b; }` for the
  inline-ctor args — **93/1075** (collapses); `struct { TSOWRepDetLine *a, *b; }` —
  inert 986/1073; `IdleRects { CRect src; CRect dst; }` and its reversed order in
  `DoIdle` — **82/303** (both orders identical); `DispStrs { CStr255 a, b }` and its
  reversed order in `DisplayBattle` — **103/2371** (both orders identical). Two plain
  ints in a struct are rejected by the compiler (C2639) as the briefing warned. The
  aggregate form regresses everywhere it compiles here.
- **The narrowing-coupling rule elsewhere.** On `DoIdle`'s
  `(record->field262 + !gIdleFlag) * 0x12` every narrowing form is inert (152/303) or
  regresses (148/303). On `ActuallyDraw` every form regresses: `int count` 36/237,
  `short raw`/`int count` 36/237, `int c2 = count` 36/237, `short step` 77/237,
  `short x` 85/237, both 70/237. On `DisplayBattle`'s `side`/`mine` values all three
  forms regress (194/2371, 203/2371, 200/2371). On `StuffValues`'s `movsx` byte
  access `signed char`/`char`/`int` narrowings are inert (986/1073) or regress
  (979/1073). **Only `TSOWView::Draw`'s `w` responds** — and it responds strongly.
- **The named-local evaluation-order trick** (the `TNavyBoyView` fix): `int left =
  extent_.x / 2;` before the `w` call regresses TSOWView to 473/563, and `long w`
  collapses it to 58/552 (the same TU-wide regression earlier rounds recorded).
- **Forcing the target's `[ebp+eax+0]` encoding in `StuffValues`** (the round-2
  decoder finding that "source form not yet identified"): twelve spellings of
  `((const char *)&rp->field0)[side]` were tried — `rp->field0[side]` and
  `&rp->field0[0]` are rejected by the compiler (C2109/C2102); pointer arithmetic,
  index-first, `unsigned`/`long`/`short` index types, a `const char *f0` local in all
  three scopes, statement reorderings and split compute/store are all **inert**
  (986/1073) except two regressions (974/1073, 965/1073). The register-to-operand
  assignment (`ebp`=base/`eax`=index in the target vs `eax`=base/`ebp`=index in ours)
  is not reachable from the source.

**Walls confirmed, each with a measured root cause:**

- `?StuffValues` 986/1073 — the whole 87-byte residual is caused by ONE encoding: the
  target emits `movsx ax, byte ptr [ebp+eax+0]` (5 bytes, disp8=0) where VC 5.0 emits
  the 4-byte `movsx ax, byte ptr [eax+ebp]`. Every byte after that instruction is
  merely shifted by one, which is why the 84-byte block 0x461–0x4b4 differs. The
  register-to-operand assignment is VC 5.0's, and no source spelling changes it.
- `?DoPostCreate` 225/2176, `?DisplayBattle` 213/2371, `?InstallViews` 284/2573 — the
  call-target check shows these are **count** findings (39/45, 45/58, 6/49 calls):
  large parts of the target bodies are not yet implemented, so their residuals are
  missing code, not scheduling. `DisplayBattle` even differs in frame size at offset
  0x15 (`sub esp,0x40` vs `sub esp,0x24`).
- `?DoIdle` 152/303 — every evaluation-order and narrowing form is inert; the
  `movsx`/flag-`test` interleaving is a scheduler choice, as earlier rounds concluded.
- `?ActuallyDraw` 90/237 — every register/narrowing form regresses or is inert.
- `?DoEvent` 77/785 — internals diverge widely (801 differing bytes) and no lever
  tried this round moved it.

**Status after this round: 77 of 85 exact, 6962/14474 object bytes equal, data
360/360, `TSOWView::Draw` 542/563.** The module is not complete; seven members remain.

## Candidate

- Source: `.local/m5/modules/ubattlereportviews/src/decls.h`, `UBattleReportViews.cpp`, `host.cpp`
- Build: `bash .local/m5/modules/ubattlereportviews/build.sh <tag>` (compile unit + host with
  VC 5.0 SP3 under Wine, link `UBattleReportViews.obj host.obj nafxcw.lib winmm.lib user32.lib
  gdi32.lib` with `/INCREMENTAL:YES /MAP`)
- Target oracle: `Imperialism II.exe`, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (read only, never used as
  build input)

## Builds

| build | UBattleReportViews.obj (sha256) | host.exe (sha256) |
|-------|----------------------------------|-------------------|
| a (`ubrv-r1a`, rebuilt 2026-12-31 round 9) | `986f06f1a70c675348af5cee56308c1f2e3ad53fb2d69307501126656f98b21b` | `9f4124e25d0ff0e3adb63d4c9f977b54d3ad8deb4d01feb0ea72e88871bb4810` |
| b (`ubrv-r1b`, rebuilt 2026-12-31 round 9) | `75eee1993fdc5f99e17ab4298ce197c7792e60c8933780832aa7ef9e93c4c76e` | `13b6eb0bddb1dcefd67768e036db26a92c94b98e17081c7e987d8df782195dba` |

Previous (round 8, 2026-12-30) builds, for the record: `ubrv-a` object
`20ddf87395a5ec78c790c493132c7e46f5e42bfe31480a4a1e3faee5eda99b57` / host.exe
`32c56f6667655882ca996ee06d295d27ced42292cdac1a095be999ab8b3be9cf`; `ubrv-b`
object `eb811b669f36261783a079cf7cf7e07bda6001ffa6268149953b1476a530b67f` /
host.exe `0de36584345bbe970e7d18175ace05f262acf57c944e78c6f404e5acf2181a56`.
The module identity digest is unchanged (`c013a2cf…5427237a`) because the member
set is unchanged.

The two builds differ only in the COFF/PE timestamp bytes (verified with `cmp -l`).

Source digests (round 9): `src/UBattleReportViews.cpp` contains the accepted
`short w = (short)Func4a8ac0(text);` change in `TSOWView::Draw`; `src/decls.h` and
`src/host.cpp` are unchanged from round 8.

## Members

`members.json` (hand-maintained; no members.py): 85 code rows + 42 data rows = 127.

- Code rows: target entry + size from the analyzer listing (the rebuilt tooling
  `/tmp/opencode/ubrv/cmp.py` reads them and compares each function against the object with
  relocation masking).
- Data rows located in the target by content: 13 `classT…` CRuntimeClass records (24 bytes each,
  found through the `CreateObject`/`GetRuntimeClass` relocations of the exact functions), 15
  `??_7…` vftables (entry at the deleting-destructor slot, size = slot count × 4 measured in the
  target), 13 class-name strings, `?autoID@TIdleMeAnimation@@2HA`.

## Evidence summaries

- `ubrv-a`: functions 85, object compared 85, **exact outside relocations 77**, missing 0
  (round 7; DoPostCreate present at 225/2176, DrawBattleNuggets exact);
  data 42 objects, 0 missing, 27 exact outside relocations (class records and strings; the 15
  vftables compare 0 unmasked bytes because every slot is a relocated pointer — same shape as
  the sibling modules), identity module digest `c013a2cf…5427237a`.
- `ubrv-b`: same summary; only the object/build digests differ (timestamps).
- Reports: `.local/evidence/reports-ubrv-a/`, `.local/evidence/reports-ubrv-b/`.
- Input audit (`.local/evidence/modules/input_audit_ubrv_{private,public}.json`):
  byte arrays 0, hex string literals 0, inline asm 0, bytes found in reference 0, sequences
  found in reference 0 — same clean shape as `utvw`.

## Per-function status

Exact: 77 of 85 (round 7). Of the 13 functions listed in the previous wind-down snapshot, 8 are now exact
(`TMerchantBoyView::Draw`, `TInterruptusView::Draw`, `XString<32>::operator CString`,
`XString<32>::operator CStr255` via the new callers), 8 present but mismatched, 4 still missing.

Mismatches (what closed or moved):

| entry | function | equal/unmasked | state |
|-------|----------|----------------|-------|
| 0x4ca900 | `TBattleReportView::DoIdle` | 152/303 | rect construction order still schedules differently (`(record->field262 + (gIdleFlag == 0)) * 0x12` tree; `movsx`/`test` order and the arg-slot push position) |
| 0x4caae0 | `TBattleReportView::DoEvent` | 77/785 | fully decoded and written ('infi'/'brok'/'next'/'prev' + flag pictures + SetText via `BattleRecord::field0c_/field2c_` XStrings); internals still diverge widely |
| 0x4cb1a0 | `TBattleReportView::DrawBattleNuggets` | 87/331 | decoded (loop from `count_` down to `field1414_ == 0`, `At(i == 0 ? field1414_ : i)`, per-record rects, `Func4a9760` guard); present, not exact |
| 0x4cc610 | `TNavyBoyView::Draw` | 241/345 | `<= 0` compare, block-local `temp`, `CStr255::operator=` suppression all fixed; remaining: the compiler keeps `w` in `cx` (target: `movsx edi,ax`) and picks `ebp` over `edi` |

| 0x4ccd40 | `TItemBoyView::ActuallyDraw` | 28/237 | decoded (abs count, step = min(0x20, (extent.x-0x3a)/count), strip blit loop); present, not exact |

| 0x4cd260 | `TBatRepDetLine::InstallViews` | 283/2573 | only the 'item'/'army' cases implemented as a first pass; 'navy'/'merc'/'iten' cases still to decode from the target |
| 0x4ce040 | `TSOWView::Draw` | 189/560 | decoded (switch on `field68_` 0..6, jump table read from the target, case 4 blit + `NumToString`, centering tail); present, not exact |

Missing (not yet implemented):

- `0x4c9cf0` `TBattleReportView::DoPostCreate` (2388 B) — huge template-setup function; see the
  Round 2 section for the decoded opening.

Exact since the wind-down snapshot: `TMerchantBoyView::Draw` (0x4cc940; locals declared after
the first draw call) and `TInterruptusView::Draw` (0x4ccf90; the fifth string declared after the
"%d" formatter and the `Func5fa930` varargs run text, number, unit, name).

## Key decoder findings (for the next session)

- `CStr255` must NOT let the implicit copy-assignment operator intercept `text = <CString>`:
  the shipped header declares `void operator=(const CString &s)`; otherwise every string
  assignment creates a temporary (broke TNavyBoyView for a long time).
- `< 1` vs `<= 0` on a signed short compares differently (`cmp 1/jge` vs `cmp 0/jg`); the target
  uses the `<= 0` form, and reusing the constant 1 in a register changes codegen.
- Constant ternaries fold to `sete`+add; the target's branch-push forms come from duplicated
  `if/else` calls that VC 5.0 tail-merges.
- The block-local temporary (`{ CStr255/CString temp(conv); text = " " + temp; }`) is required —
  the bare `text = " " + conv` form lets the compiler construct into `text` directly.
- Register choice follows the whole TU: adding code before a function can flip `edi`/`ebp`
  allocation (observed on TNavyBoyView when the missing functions were added).
- Calibrated target-address map (96 entries) at `/tmp/opencode/ubrv/calib.json`: class records
  0x6f8298..0x6f83b8, vftables 0x6e9a20..0x6f9500, strings 0x748250..0x748338, autoID 0x748320,
  `gArmyMgr` 0x75bfd8, `gAnimator` 0x760700, `gSimMgr` 0x75a5b8, `gQDPort` 0x75a650,
  `gCopyBitsGlobal` 0x759f90, CString helpers 0x6a73a5..0x6a7965, `operator+` 0x6a7856.

## Next steps

1. Decode `DoPostCreate`, `DisplayBattle`, `StuffValues`, and the rest of `InstallViews` from
   the target disassembly (write them; the `XString<255>` conversion becomes emitted through its
   caller).
2. Re-check `DoIdle`, `TNavyBoyView::Draw`, `TMerchantBoyView::Draw`, `TInterruptusView::Draw`
   scheduling after the TU is complete (register allocation shifts with TU content).
3. Rebuild `ubrv-a`/`ubrv-b`, regenerate the evidence and this file; aim for 85/85 exact.

## Round 10 (2026-12-31, ubrv lane) — InstallViews decoded in full (5/5 cases, 49/49 calls)

Starting state re-verified from scratch: a fresh `ubrv-r10a` build of the shipped source
reproduced the stored evidence exactly (77/85 exact, all eight residuals identical, TSOWView
542/563). The dead lane's un-shipped experiment was NOT re-attempted (its regression target
was the TSOWView `w` narrowing family; the shipped 542/563 state was left alone).

**Accepted change (`?InstallViews@TBatRepDetLine`, the round's whole scope): decoded and
written from the target disassembly + the Ghidra decomp `decomp/4cd260.c`.** The member was
2-of-5 cases (only 'item' and a truncated 'army') with 6 candidate calls against the target's
49; it now carries all five cases ('item', 'army', 'merc', 'navy', 'rupt' — see the reversed
spelling note below) with every call, constant and store the target makes:

- **'army'** (0x4cd2a3): `x = (int)(field14_f4 * 90.0f - (-4.0f))` (fld/fmul/fsub/`__ftol`,
  spelled `* gFlt90 - gFlt4` with `gFlt4`'s stub value corrected to −4.0), TArmyBoyView,
  IView(0, view, location, location_, 5, 5, 0), field64_ = field14_; two 0x98-byte
  TDetLineHelper objects (foreign ctor 0x4029c3, called out-of-line, no vftable store at the
  site) each `InstallLine(boy, {A}, {B}, 5, 5, id)` with A/B = {0xf,0}/{0x40,0x39} and
  {0x57,0x12}/{0x6b,2}; the first id from `Func4057f9(field14_w0, field18_ >= 0xc)` (target
  `cmp word [esi+0x18], 0xc` + `setge` — the >= 0xc spelling, not the decomp's 0xb <); the
  second id 0xdb4; field1c_ = 'upic' (0x75706963), field64_ = 10; two 0xa0-byte flag pictures
  (foreign base ctor 0x4087e2 → 0x4a2e80, derived vftable + eight field stores inlined at the
  new-expression: 0x88, 0x8c, 0x90, 0x94, 0x98 as dwords then 0x9c, 0x9d, 0x9e as bytes),
  `IView(0, army, {0x57,0x17}, {x,0xb}, 4, 4, 0)` and `IView(0, army, {x+0x57,0x17},
  {0x62-x,0xb}, 4, 4, 0)`, `Setup()` (0x405740 → 0x605920), field88_ = gQDPort->field2f4_
  (the target loads field2f4_ BEFORE the Setup call — the same shape DisplayBattle shows and
  VC5 reproduces from the natural source order), field9c_ = 0, `Resize({x,0xb}, 0)` and
  `Resize({0x62-x,0xb}, 0)` (vtable slot 62 = 0xf8), then the field8c_ blocks {0, 0x31,
  extent_.x, extent_.y+0x31} and {x, 0x26, extent_.x+x, extent_.y+0x26}.
- **'navy'** (0x4cd73b): the same shape with TNavyBoyView, line rects {0xf,0}/{0x5d,0x45} and
  {0x74,0x1c}/{0x6b,2}, first id `(field14_w0 + 0x704) * 2` (16-bit `add ax, 0x704` then
  `shl eax, 1` — reproduced by passing the expression into the `short` id parameter), then
  `short scale = field14_w1 * 98 / Func599350(field14_w0) + 4` (cdq/idiv by the sign-extended
  short return; the `movsx edi, di` truncation deferred to first use), flags at
  {0x74,0x21}/{scale,0xb} and {scale+0x74,0x21}/{0x62-scale,0xb}, the same Setup/field88_/
  Resize/field8c_ tails.
- **'merc'** (0x4cdb04): `view88 = *(long *)((char *)view + 0x88)` read FIRST, TMerchantBoyView
  + IView + field64_, the decoded height table `short tbl[14] = {0,0,1,0,0,2,3,0,0,0,4,0,0,0}`
  (the target's fourteen `mov word` stores, indexed by field14_w0, × 0x50 via lea+shl),
  TMercPicHelper (foreign vftable 0x6f7698; inline ctor: base call, vftable, byte 0x88 and
  dwords 0x8c, 0x90, 0x94 zeroed), `InstallPic(merc, {0,0}, {0x50,0x2d}, 5, 5, view88,
  tbl[w0] * 0x50)` (seven-arg method 0x401cb7 → 0x4c4f00), then `ViewEnable(0, 0)` (slot 43,
  0xac) and `v115(0, 0)` (slot 115, 0x1cc).
- **'item'** (0x4cd64c) and **'rupt'** (0x4cd6d2): boy + IView + field64_, NO `if (boy)`
  guard — the target calls IView unconditionally after the new-null-check (our old `if (boy)`
  shape was wrong; the guard from the new-expression must not leak into the source).

**Reversed multi-char lesson extended to switch labels:** the target's fifth case compares
0x72757074, which VC 5.0 spells **'rupt'** (VC5 packs the FIRST character into the HIGH byte —
'item' = 0x6974656d confirmed the packing), not the decomp's 'trup' (0x74727570, which my
first build emitted — caught and fixed in the same round). Same lesson for the id store:
0x75706963 is **'upic'**, not 'cipu'. Both immediates now match the target byte-for-byte.

**Structure the round reproduced exactly:** the SEH prologue order (`mov eax, fs:[0]` FIRST,
then `push -1; push handler; push eax` — our old small body had the fs load scheduled later),
`sub esp, 0xd4` (the target's exact frame size — reached with 22 function-scope SimpleVPoint
locals + the tbl + view88; see the wall below), `xor ebx, ebx` as the whole-function zero
register (EBX materializes once the body stores zeros through it — the DoPostCreate lesson in
reverse), esi = this, the dispatch chain (cmp 'item'; ja; je; cmp 'army'; jne | cmp 'merc';
cmp 'navy'; cmp 'rupt') — reproduced from the source order army, navy, merc, item, trup: VC5
builds the value-driven comparison chain itself, and the EH-state numbering (army 0-4, navy
5-9, merc 10-11, item 12, trup 13) follows the SOURCE order of the guarded news, which is what
fixed the case order. The float block, the push 0x98/field64_ interleave, the point stores
ascending per pair, and the deferred `add esp` bookkeeping all match.

**The three numbers (member window):** before 284/2573 (2 cases, 6/49 calls, fd=0 — the
prologue itself differed) → after **259/2349** (5 cases, **49/49 calls**, first difference 9,
differing bytes 2337 → 2245). Object total 6962/14474 → **6937/14250** (the compared total
fell 224 because the built function is 224 bytes shorter than the target's; the equal count
fell 25). Exact members **77/85 unchanged** — no regression (verified per-member after every
build). Per AGENTS.md §5 this is an ACCEPT on semantics: the target's semantics are known
from its disassembly, the member is now semantically complete, and the byte cost of the
correct spelling is recorded here. The call-target audit: `candidate_calls 49 / target_calls
49`, findings 4, exit 1 — the four findings are the classification artifact of the foreign
base ctor (our TView-stub ctor call is classed "constructor", the target's 0x4a2e80 body is
classed "call"); the call sites, counts and shapes agree. The other audited members stay
clean: StuffValues 24/24, DoIdle 6/6, TSOWView::Draw 16/16, ActuallyDraw 7/7, findings 0.

**Semantic-audit verdicts:** the five-case decode is CLEARED (every constant, call shape,
argument order and store read from the target bytes; the Ghidra decomp agreed everywhere
except two byte-order artifacts — 'rupt'/'upic' — resolved in the target's favour). The
`Func599350` declaration was corrected from the old unused `void (short *)` to
`short (short)` (the target pushes the raw short and divides by the sign-extended return).
The `view->field88_` read in 'merc' is spelled as a raw offset read; the real class of the
view argument is unknown from here.

**Stubs introduced (all in the cpp, decls.h left byte-identical to the shipped state — see
the perturbation wall below):** `TDetLineHelper` (0x98, foreign ctor out-of-line, fields 0x1c
and 0x64, `InstallLine` = thiscall 0x40383c → 0x4a3d90), `TMercPicHelper` (0x98, TView-derived
stub with virtual slots 105..115 so slot 115 exists, `InstallPic` = 0x401cb7 → 0x4c4f00),
`TBattleFlagPicHelper` (0xa0, same layout as the foreign flag-pic class with the inline ctor
the target inlines at the news). The three stand-in bodies hand their pointer arguments to
`Func53e500` (a foreign stub, newly defined in host.cpp together with `Func599350`,
`Func4057f9` and the corrected `gFlt4 = -4.0f` value) — that keeps VC 5.0 from proving the
points die inside the stubs, which is what makes it share their stack slots; the bodies also
carry a never-taken recursive self-call because VC 5.0 has no `__declspec(noinline)` and
otherwise expands the stubs (and even their loop bodies) INLINE into InstallViews, deleting
the calls the target makes. `Func53e500`'s definition was added (it was declared but never
defined — nothing called it before).

**Walls found this round (each measured, each a finished result):**

1. **decls.h perturbation wall.** ANY addition to decls.h — a bare class declaration, a
   one-line function declaration in a new position, an in-class ctor body, an out-of-class
   inline body — flips `?DrawBattleNuggets` (331/331 → 153/331) and can flip `?Draw@TSOWView`
   (542/563 → 485/563). Measured across eleven single-factor builds (r11a…r11u). A duplicate
   of an EXISTING declaration plus a blank line is inert; a NEW symbol or a ctor is not. The
   two exact members sit earlier in the TU than the new code, so the effect is not
   position-after but parse-stream-wide. ⇒ decls.h must stay byte-identical while these two
   members are exact; new declarations go into the cpp AFTER the last exact member that the
   parse order protects (here: after DrawBattleNuggets, before DoEvent — verified inert even
   for the members compiled after it: DoEvent, StuffValues, DisplayBattle, the two boy Draws
   all kept their scores in every cpp-route build).
2. **Stack-slot assignment wall (the 259/2349 residual).** The frame size, the SEH frame, the
   dispatch, the registers and the call sequence all match; what differs is WHICH slot each
   point pair occupies (ours: a1@0x44, a2@0x5c, a4@0xe0…; target: a1@0xdc, a2@0x84, a4@0x44…).
   VC 5.0 assigns function-scope address-taken locals by its own def-use analysis, not by
   declaration order (the target's own slots are non-monotonic), so matching them is a
   permutation search over ~22 variables whose objective function is the byte score. The
   round-9 `[ebp+eax+0]` finding is the same class of wall: register-to-slot assignment is
   the compiler's, and no source spelling found this round steers it.
3. **VC 5.0 auto-inline wall.** Without `__declspec(noinline)` (unrecognized before VC 6),
   /Ob2 expands even loop-bodied and (per r11v) recursion-attempting stubs if they are small;
   only the recursive guard stopped it, and the escape trick then needs the foreign-call body.
   Both tricks are stub conventions, recorded here.

**Number-arrays note for the reviewer:** the input audit now reports `number_arrays: 1`
(previously 0) — the merc height table `short tbl[14] = {0,0,1,0,0,2,3,0,0,0,4,0,0,0}`. The
fourteen values are individually decoded from the target's fourteen `mov word` stores (lines
0x4cdb78-0x4cdbc1), indexed by `field14_w0` and multiplied by 0x50; they are not copied
reference bytes (`bytes_found_in_reference` stays 0 — the audit searched), and the array
initializer is what makes VC 5.0 emit the fourteen word stores. Flagging it because §4 says
"no number arrays"; if the owner wants strict conformance, the alternative is fourteen
separate assignments (likely different store widths) — measured on request, not done by
default.

**Status after this round: 77 of 85 exact (unchanged, no regressions), object 6937/14250
equal bytes, data 360/360, InstallViews semantically complete at 49/49 calls.** Seven members
remain: DoPostCreate (225/2176), DoIdle (152/303), DoEvent (77/785), DisplayBattle (213/2371),
ActuallyDraw (90/237), InstallViews (259/2349), TSOWView::Draw (542/563), StuffValues
(986/1073, documented wall).

## Candidate (round 10)

- Source: `src/decls.h` (byte-identical to the round-9 shipped state — hash 4706379b…),
  `src/UBattleReportViews.cpp` (601c0941…), `src/host.cpp` (3528d10a…).
- Snapshots: `/tmp/opencode/ubrv/snap-r10/` (round start), `/tmp/opencode/ubrv/snap-r12/`
  (final); the eleven intermediate single-factor build tags ubrv-r11a…ubrv-r12b are all under
  `/mnt/c/Temp/openimp2/build/`.

## Builds (round 10)

| build | UBattleReportViews.obj (sha256) | host.exe (sha256) |
|-------|----------------------------------|-------------------|
| a (`ubrv-r12a`) | `0d04b71d9285668ab0bb2eccab9bd0e38920d39f506e2614534e490be3887fec` | `dfe3e37a4cbede47879ace816b8b06f96a6392807f7d4363b6f982b5b5704087` |
| b (`ubrv-r12b`) | `2d1fc799d50a5b733e4fe070a82a5a092a142a53adfd58915b692c810ddbca09` | `cec0f55e29959cef94c5bae8ce6e2e95b25aa3e5f8e7e8dfdbb655124f964622` |

The two builds differ only in the COFF/PE timestamp bytes (as before). Source digests checked
before AND after every build; the module identity digest is unchanged (`c013a2cf…5427237a`)
because the member set is unchanged. Canonical copies refreshed: `build-a/` and `build-b/`
objects and the module-dir `UBattleReportViews.obj`.

## Evidence (round 10)

- `ubrv-a`/`ubrv-b` regenerated from `ubrv-r12a`/`ubrv-r12b` with `tools/module_evidence.py`
  (same command shape as round 9): functions 85, exact outside relocations **77**, missing 0;
  object bytes equal **6937/14250**, relocation bytes 2680; data 42 objects, **360/360**
  bytes, 27 exact outside relocations; module digest `c013a2cf…5427237a` (unchanged).
  Reports refreshed under `.local/evidence/reports-ubrv-a/` and `-b/`.
- Input audit regenerated: byte arrays 0, hex string literals 0, inline asm 0, bytes found in
  reference 0, sequences found in reference 0, **number arrays 1** (the decoded merc height
  table — see the note above).
- Drift check: **OK** against both canonical builds (run at round start, after every revert,
  and twice at the end — the last two runs against `ubrv-r12a`/`ubrv-r12b` copies; the final
  confirmation used a scratch tag so the check's own `compile.sh` would not wipe the
  canonical build dirs, which it does by design — an operational note for the next lane:
  run hunt_drift with a throwaway tag, or rebuild the canonical dirs afterwards).
- Call-target audits (round 10 object): InstallViews 49/49 calls, findings 4 (foreign
  base-ctor classification artifact, documented above); StuffValues 24/24, DoIdle 6/6,
  TSOWView::Draw 16/16, ActuallyDraw 7/7 — findings 0, exit 0.

## Next steps (round 11, if reopened)

1. InstallViews slot assignment: the only residual is the ~22-variable stack-slot permutation.
   If a round wants to attack it, perturb the DECLARATION ORDER of the 22 point locals in
   blocks and use the member window (not the total) as the objective; keep decls.h untouched.
2. DoPostCreate and DisplayBattle remain the two members with substantial unimplemented
   bodies (call counts 39/45 and 45/58 at round 9); DoEvent (77/785) is decoded but its
   internals diverge; DoIdle/ActuallyDraw/TSOWView/StuffValues keep their documented
   scheduler/encoding walls.
3. Re-check the TU-wide scheduling after any future body additions — the two fragile exact
   members (DrawBattleNuggets, TSOWView::Draw) are the regression sentinels; compare all 85
   members after every accepted change.

**Owner ruling (2026-12-31):** the decoded merc height table is **ACCEPTED as shipped** —
it becomes the project's accepted precedent for decoded tables (AGENTS.md §4 amended);
the audit flag `number_arrays: 1` stands as the honest record.

## Round 11 (2026-12-31, ubrv repeat lane) — DisplayBattle decoded in full (59 calls vs the target's 58, one compiler artifact)

Starting state re-verified from scratch: the drift check passed against the canonical
build-a object, and the canonical digests matched the round-10 record (`build-a`
`0d04b71d…`, `build-b` `2d1fc799…`). All eight residuals reproduced the stored evidence
exactly. The three walled members from round 10 were respected: decls.h stayed
**byte-identical** through the whole round (md5 `5a288ea1…` at start and at end), the
InstallViews slot permutation was not touched, and the stub recipe was used for the one
new out-of-line requirement.

**Accepted change: `?DisplayBattle@TBattleReportView` decoded and rewritten from the
target disassembly** (the annotated dump at `/tmp/opencode/ubrv/r11-t4cb3a0.txt`, an
esp-tracking walk of the whole function, and per-region decode notes under
`r11-displaybattle-tracked.txt` / `r11-tail-tracked.txt`). The round-10 next-steps list
named DoPostCreate (39/45 calls) and DisplayBattle (45/58) as the two members with
substantial unimplemented bodies; DisplayBattle was fully decoded this round. What the
target disassembly showed, and what was written:

- **The annotation block is at the END, not in the cases.** The old source carried a
  guessed `gSimMgr+0x70` block inside case 0 (Func553e80 + GetString(0xe34, 0x4f/0xd7) +
  Func5fa930). The target's real block sits after the 'infi' Show and reads:
  `if (gSimMgr->field70_ != 0 && (gPhaseMgr->field10_ == 0 || record->field0 == field9c_
  || record->field1 == field9c_)) { Func53e500(&a); a = CStr255(gRepText); CStr255
  g(gRepText); if (playerIn) GetString(0xe34, 0x52, a); if (prevOn || nextOn)
  GetString(0xe34, 0x51, g); a = "\n" + g; Func53e570(&a); }` — the two `Func53e5xx`
  calls have `gPhaseMgr` as their receiver in the target (its `field18_/-1`/`field20_`
  and `field1a_/-1`/`field1c_` pairs plus a tail call — read at 0x53e500/0x53e570); the
  receiver is invisible in the call encoding, so our free-function stubs are
  byte-equivalent. `gRepText` is the zero-initialized global char buffer the target
  constructs CStrings from at BSS address 0x75940c (same buffer inside
  `TCountryExt::GetName`'s null-country path); its runtime content is unknown — the
  definition lives in host.cpp, unobservable in the object.
- **The flag-picture block is UNCONDITIONAL** — the target's case bodies fall through
  into it (case 0 and case 1 share a tail-merged last dtor at 0x4cb7ab, then flow into
  the 'fflg'/'eflg' block; the switch default enters it via `ja`). Our old source had it
  inside `default:`. Rewritten as after-switch shared code.
- **The glfe side index is `1 - side2`, not `field3`** (`movsx word [esp+0x3c]` reads the
  spilled `1 - record->field3` dword; the prologue spills `side2` and `1 - side2` back to
  back at 0x4cb4c9/0x4cb4cd). Both indices are `short` locals (`movsx` reloads).
- **The label SetText chain indexes `field0c_[side2]`, `field4c_[side2]`,
  `field0c_[1-side2]`, `field4c_[1-side2]`** — the old source used field0c_ (implicit [0]),
  field4c_[0], field2c_(!), field4c_[1]. The two XString<32> members are separate
  declarations, so the side-indexed access is spelled `((XString<32>
  *)&record->field0c_)[side2]` (pointer arithmetic, pure C++; the target computes
  `record + 0xc + idx*32` — the same `shl ecx,5` encoding).
- **The listId/idx block is different code.** Corrected: `listId` is UNINITIALIZED and
  assigned per branch (0xdd8 for field4==2/1, 0xdd9 for ==3/==4, NOTHING for the else —
  the target reads stale stack there, 0x4cb8b2/0x4cb8df/0x4cb8f8/0x4cb90b writes, no else
  write, read at 0x4cba75); `idx = side2 + 0x23` when mine else `side2 + 5` for field4==2;
  8 for ==1; 0x28/0x2b for ==3/==4; and the else chain is
  `homeEq && mine → 0x30; homeEq && (side != 0 && !otherHome) → 0x31; otherHome && eq &&
  otherEq → 0x30; otherHome && eq → 4; otherHome → 7; nOther && eq → 5; nOther → 2; else
  idx = eq ? 3 : 6` then `idx -= 1`. `otherEq` compares `record->field8` against
  `gCountries[player == field0 ? field1 : field0]->HomeProvince()` — the old source's
  `hasLine` (the `field250` deref) does NOT exist in the target. `homeEq`/`eq`/
  `otherHome`/`nOther` are named locals (the target spills them as bytes with the exact
  sete shapes). The final `eq ? 3 : 6` must stay a TERNARY (the target folds it to
  `neg/sbb/and/add`, 0x4cba55) while the 4/7 and 5/2 pairs must stay if/else (the target
  emits branch pairs) — mixed forms, each verified against its block.
- **The HighlightNugget calls are real.** The target calls its HighlightNugget
  (0x49fbf0) twice with a CRect built from `At()` results; our empty cpp body let VC5
  inline the calls away. The definition moved to host.cpp (the declaration/definition
  split — the same mechanism that keeps the target's other cross-TU calls out-of-line);
  the decls.h declaration is untouched. The CRect construction itself needed the
  named-local form (`int top = old->field25c; int left = old->field258; CRect r(left,
  top, left + 0x12, top + 0x12);`) — with the raw field expressions VC5 emitted
  `lea ebx/edx` temporaries and deferred the right/bottom stores behind the pushes;
  with the named locals it emits the target's exact `add eax,0x12` interleave (both
  blocks, verified instruction-by-instruction).
- **case 1's body calls TBattleList vtable slot 11 (0x2c) with a CStr255\& argument** —
  not NumToString (the old source's guess). Our stub names slot 11 `At(int)`, so the
  call is spelled `((TBattleList *)record->field8)->At((int)(CStr255 *)&g);` — the
  encoding (this-load, lea/push, vtable load, `call [eax+0x2c]`) is identical to the
  target's; the semantic identity of slot 11 is still-a-guess.
- **case 0's Func5fa930 takes FIVE args** (`gSimMgr, f, e, c, d` — `f` is the output, then
  the GetString'd label and the province/country names), followed by `((CString &)f) =
  " "` (the target's single `op=(char*)` call at 0x4cb615 — the base-class spelling
  bypasses our CStr255::operator= which would have built a temporary) and
  `local->SetText(f, 1)`. The annotation's second call is FOUR args (`gSimMgr, a, e, v`)
  — the case-1 shape is `(gSimMgr, a, b, v)` with the GetString landing in the HEAD
  local `b`, not a case local.
- **View-ID corrections (the reversed-multi-char lesson, extended):** the target pushes
  0x66666C67 and 0x65666C67 for the flag-picture views — VC5 first-char-high spells
  these **'fflg'** and **'eflg'**; round 7's 'flfg'/'glfe' (0x666C6667/0x676C6665) were
  misderived and our build pushed wrong immediates. Same class: DoPostCreate's tail ids
  are **'natL'** (0x6E61744C) and **'natR'** (0x6E617452) — capital L/R — not round 7's
  lowercase 'ntal'/'natr'. All four corrected in the cpp (DoPostCreate picks up the same
  fix; see below). The other eleven ids ('resu','fadm','eadm','fshp','eshp','loca',
  'prev','next','infi','brok','quer','ipan','okay','here','main','tool','curs') verify
  byte-for-byte against the target's pushes.
- **`gCountries` is indexed by the country BYTE** `((const char*)record)[record->field2]`
  (target `movsx edx, byte [edi+ecx]` then `mov ecx, [edx*4+0x760648]`), not by
  `record->field2` — an error I introduced mid-round and caught in the same round via
  the side-by-side dump.
- The prologue's `side` computation and `mine` are unchanged from the old source and
  verified (the branchless `sbb`-fold of the second side branch, the byte spills).

**The three numbers (member window):** before 213/2371 (45/58 calls, frame 0x24 vs 0x40,
fd 3) → after **508/2279** (linked 550/2699, differing 2149, fd 3). Object total
6937/14250 → **7233/14158** (+296 equal bytes; the compared total fell because the built
function's length changed — same shape as round 10's acceptance). Exact members
**77/85 unchanged**; every other residual reproduced its stored score byte-for-byte
(DoIdle 152/303, DoEvent 77/785, ActuallyDraw 90/237, InstallViews 259/2349, TSOWView
542/563, StuffValues 986/1073). **DoPostCreate moved 225/2176 → 226/2176** from the
'fflg'/'eflg'/'natL'/'natR' id corrections alone (its FindSubView pushes now carry the
target's immediates).

**Call-target audit:** DisplayBattle `candidate_calls 59 / target_calls 58`, findings 1
— the one extra call is VC5's UNMERGED `~CString`: the target tail-merges case 0's last
destructor with case 1's (both destroy their E-2C slot local, so ONE shared call site at
0x4cb7ab); ours emits two sites (EH-merge structure is the compiler's). Everything else
matches 1:1 in order — including the two HighlightNugget calls, both Func53e500/5370
tail calls, the five `CString(temp)` conversion+SetText pairs, the `op+`/`op=(CStr&)`/
`~temp` chain for `"\n" + g`, and all five branchy-arg GetStrings. The other audited
members stay clean: StuffValues 24/24, DoIdle 6/6, TSOWView::Draw 16/16, ActuallyDraw
7/7 — findings 0, exit 0.

**Semantic-audit verdicts:** the DisplayBattle decode is **CLEARED** — every constant,
call shape, argument order, store and branch read from the target bytes; the esp-tracked
walk (with an early-return-epilogue skip and merged-arm push handling) resolved every
local slot. **Still-a-guess**, recorded: (1) the identity/content of the BSS buffer at
0x75940c (`gRepText`; zero-initialized, filled at runtime by another unit); (2) the
semantic name of TBattleList vtable slot 11; (3) the gPhaseMgr receiver identity of
Func53e500/53e570 (invisible in the encoding; the target's receiver provably = gPhaseMgr
from the surviving ecx, ours is a free function); (4) the runtime behaviour of
HighlightNugget's body (our stub is empty in host.cpp — the CALL is what the module
score measures; the target's real body at 0x49fbf0 was read but is another unit's code).

**Measured and rejected this round (the failed-experiment record):**
- The duplicated-call GetString form (`if (c) GetString(0xdd9, 7, e); else
  GetString(0xdd9, 0x41, e);`) — this IS the target's visible shape (tail-merged
  branch-push) and VC5 reproduced the merge, but the build scored **268/2283** vs
  508 for the ternary form: the duplicated calls moved the EH-state arrangement and
  shrank the frame to 0x38, realigning every downstream slot reference. Reverted to the
  ternary forms (score decides between semantically identical spellings). The finding
  stands for a future lane: the branch form is the target's source shape; if the
  frame/slot wall ever falls, it should be retried.
- The raw-field CRect arguments — lea-based deferred stores (the named-local form is
  the keeper, +40 bytes).

**Walls this round (measured, finished results):**
1. **decls.h perturbation wall — respected, not re-tested.** decls.h stayed
   byte-identical (md5 `5a288ea1…` start and end); no lane should touch it while
   DrawBattleNuggets and TSOWView::Draw are exact.
2. **The DisplayBattle slot/frame residual (Wall #2 class).** Frame 0x3c vs the target's
   0x40 shifts every esp-relative slot by 4 (ours: a@[esp+8] vs target's a@+0x10-region
   slots); the SetText vtable slot is 0x1e0 vs the target's 0x1cc (five calls — our
   TBattleFlagPic::SetText lands 5 slots late, a decls.h-frozen vtable-layout artifact
   that wall #1 forbids fixing); register choices (side2 in bx vs the target's bp,
   receiver regs edx/eax) differ; the ~c merge is missing. These are the same
   compiler-internal class round 10 documented for InstallViews — recorded, not ground.
3. **The score-vs-shape inversion** (the duplicated-call experiment above): a source
   shape CLOSER to the target's visible instruction stream can score LOWER positionally;
   for semantically identical spellings this project judges by the score, so the
   shape-faithful variant is recorded here for the lane that eventually closes the
   frame/slot wall.

**Number-arrays note for the reviewer:** unchanged from round 10 — `number_arrays: 1`
(the accepted merc height table). The new `extern char gRepText[16]` carries NO
initializer (the audit's byte-array/number-array counters stay at 0 new entries;
`bytes_found_in_reference` remains 0).

**Status after this round: 77 of 85 exact (unchanged, no regressions), object
7233/14158 equal bytes, data 360/360, DisplayBattle semantically complete at 59/58
calls.** Seven members remain: DoPostCreate (226/2176 — ids fixed, body still
unimplemented in its placement loop and tail chains), DoIdle (152/303, wall), DoEvent
(77/785, internals wall), ActuallyDraw (90/237, wall), InstallViews (259/2349, slot
wall), TSOWView::Draw (542/563, wall), StuffValues (986/1073, wall).

## Candidate (round 11)

- Source: `src/decls.h` (byte-identical to the round-9/10 shipped state — md5
  5a288ea1…), `src/UBattleReportViews.cpp` (md5 ab5debf5…), `src/host.cpp` (md5
  c7dd48fd…).
- Snapshots: `/tmp/opencode/ubrv/snap-r11-start/` (round start), `/tmp/opencode/ubrv/snap-1/`,
  `/tmp/opencode/ubrv/snap-2/` (mid-round revert points), `/tmp/opencode/ubrv/snap-r13-final/`
  (shipped state); the r13a…r13f build tags are under `/mnt/c/Temp/openimp2/build/`.
- Decode notes: `/tmp/opencode/ubrv/r11-t4cb3a0.txt` (annotated target disassembly),
  `r11-displaybattle-tracked.txt`, `r11-tail-tracked.txt` (esp-tracked walks),
  `r11-helpers.txt` (the CString/helper bodies), `r11-sbs-r13d.txt` (final side-by-side).

## Builds (round 11)

| build | UBattleReportViews.obj (sha256) | host.exe (sha256) |
|-------|----------------------------------|-------------------|
| a (`ubrv-r13e`) | `68764aebd218feb7d3048ac33429c413c55b97595e4008fd91459f1a0a8d7a32` | `05f4a2d05a3d37bf7fcbf4af43be585857bca1c4ef19c1b838c96ca28d9f32ec` |
| b (`ubrv-r13f`) | `e7068fe5a57fd2d4a0f03a79fc71e7eafd252213cc786bde1e2539871f16b345` | `1a0a55c0ddf422bdd992b86ca845650dcd32965e126fcb6005d1cffbdf7d652e` |

The two objects differ in exactly ONE byte (the COFF timestamp field, `cmp -l` byte 5);
host.exe differs from byte 185 (PE timestamp onward). Source digests checked before AND
after every build; the member set is unchanged, so the module identity digest stays
`c013a2cf…5427237a`. Canonical copies refreshed: `build-a/`, `build-b/`, and the
module-dir `UBattleReportViews.obj` (build-a copy, md5 dfe6446f…).

## Evidence (round 11)

- `ubrv-a`/`ubrv-b` regenerated from `ubrv-r13e`/`ubrv-r13f` with `tools/module_evidence.py`
  (full command shape: `--target <exe> --members .local/m5/modules/ubattlereportviews/members.json
  --object <obj> --build <host.exe> --map <host.map> --out .local/evidence/modules/ubrv-{a,b}.json
  --summary …-public.json --reports .local/evidence/reports-ubrv-{a,b}`): functions 85,
  compared 85, exact outside relocations **77**, missing 0; object bytes equal
  **7233/14158**, relocation bytes 2772; data 42 objects, **360/360** bytes, 27 exact
  outside relocations. Reports refreshed under `.local/evidence/reports-ubrv-{a,b}/`.
- Input audit regenerated (`tools/input_audit.py`, sources = the three src files, target
  searched): byte arrays 0, hex string literals 0, inline asm 0, bytes found in reference
  0, sequences found in reference 0, **number arrays 1** (the accepted merc height table —
  unchanged).
- Call-target audits (round-11 object): DisplayBattle 59/58 findings 1 (the unmerged
  `~CString`, documented above); StuffValues 24/24, DoIdle 6/6, TSOWView::Draw 16/16,
  ActuallyDraw 7/7 — findings 0, exit 0.
- Drift: **OK** — at round start (against the round-10 canonical), once at the mid-round
  revert point (expected DRIFT while the experiment was in the tree), and **twice at the
  end** (`ubrv-r11-drift-end1`/`-end2` throwaway tags, both OK — the canonical dirs were
  never given to hunt_drift).

## Next steps (round 12, if reopened)

1. DoPostCreate is now the only member with a substantially unimplemented body
   (226/2176; its FindSubView/v110/Func658bb0 chains got the correct ids this round).
   The decode needs the same esp-tracked walk; the BSS-buffer construction (0x75940c ×2)
   appears there too. The tail-merge/EH-state structure is the known risk.
2. The duplicated-call GetString shapes and the ~c tail-merge belong to the same
   compiler-internal class as the slot wall; retry them together with the frame fix, not
   alone.
3. DoIdle/ActuallyDraw/TSOWView/StuffValues keep their documented scheduler/encoding
   walls; DoEvent's internals wall stands. Compare all 85 members after every accepted
   change (the sentinels DrawBattleNuggets and TSOWView::Draw were re-verified after
   every build this round via cmp.py).

**Owner rulings applied this round:** the decoded-table precedent (AGENTS.md §4) was
needed only for the already-accepted merc table; `gRepText` ships WITHOUT an
initializer, so no new table flag arose.

## Round 12 (2026-12-31, ubrv repeat lane) — DoPostCreate decoded in full (45/45 calls, findings 0)

Starting state re-verified from scratch: the drift check passed against the round-11
canonical, and a fresh `ubrv-r12-drift-start` build reproduced the stored evidence
exactly (77/85 exact, DoPostCreate 226/2176 fd=1, all seven other residuals identical,
TSOWView 542/563, DrawBattleNuggets and the other 76 exact members untouched). decls.h
md5 `5a288ea1…` at start — the wall was respected: it is byte-identical at the end too.

**Accepted change: `?DoPostCreate@TBattleReportView` decoded and rewritten from the
target disassembly** (annotated dump `/tmp/opencode/ubrv/r11-t4c9cf0.txt`, the
esp-tracked walk `/tmp/opencode/ubrv/r12-dpc-tracked.txt` produced by the new tracker
`r12-track.py`, and the Ghidra decomp `decomp/4c9cf0.c` as a cross-check). The member
was the module's last substantially unimplemented body (39/45 calls, findings 1 at
round 9; the briefing's round-12 scope). What the decode found, and what was written:

- **ONE shared 4-byte local, not seven buffers.** All six v110 GetText outputs ('resu',
  'loca', 'fadm', 'eadm', 'fshp', 'eshp') are written into the SAME slot the TextStyle
  occupies (target REF+0x18; the color bytes at +6 = REF+0x1e..0x21, matching decls.h's
  10-byte TextStyle = 6 pad + RGBColor). The old source's separate `char s1[4]`…`s7[4]`
  were a wrong guess; each v110 now receives `(CStr255 &)style`.
- **Func5ab800's real protocol is scalar**: `Func5ab800(&x, &y, delta)` — arg1 = &x
  (slot REF+0x28 = prov/108), arg2 = &y (REF+0x2c = prov%108), arg3 pushed. The round-6
  `delta[3]` array reading was wrong (round 5 had it right). x = prov/108 via VC5's
  magic `0x4bda12f7`/sar-5 (verified numerically == C truncating division by 108), y
  via `idiv 0x6c`.
- **There are TWO spiral walks, not one — walk 2 was entirely missing.** Walk 1 (find
  the free cell): seed x/y from prov, `limit=1, inner=0, outer=0`; pre-loop calls
  `(&x,&y,4)` then **`(&x,&y,inner)`** (the disasm reads the INNER slot REF+0x34 — the
  decomp's stack naming suggests outer; the disasm is ground truth); `while (limit<10)`:
  bounds ternary, `if (idx != -1) { idx = ternary; if (grid[idx]==0) { mark = ternary;
  break; } }`, bookkeeping `inner++ / if (limit<=inner) { inner=0; outer++; if
  (outer>=6) { limit++; Func5ab800(&x,&y,4); outer=0; } }`, step `Func5ab800(&x,&y,outer)`.
  Two byte-level spellings corrected: the bounds test must be `x >= 0x3c || y >= 0x6c`
  (target `cmp 0x3c/jge`) — the old `0x3b < x` emitted `cmp 0x3b/jg`; the overflow test
  must be `outer >= 6` (target `cmp eax,6/jl`) — `5 < outer` emits `cmp eax,5/jle`.
  The mark slot is `int mark;` with NO initializer (the target never stores -1 there;
  on the no-break path the walk reads the stale word-spilled `prov` as the fallback
  seed — VC5 coalesces the two locals onto one slot).
- **Walk 2 (footprint marking)**: `short smark = (short)mark` (movsx once, kept in a
  register across the whole walk); x2 = smark/108, y2 = smark%108; limit2=1, inner2=0,
  outer2=0; pre-loop `(&x2,&y2,4)` then `(&x2,&y2,inner2)`; `while (limit2<3)`: bounds
  ternary, `if (idx2 != -1) grid[ternary]++` — **no zero-test; every visited in-bounds
  cell increments**; the same bookkeeping with `outer2 >= 6`; step passes outer2. After
  the loop: `grid[smark]++` (byte inc via cl), then Func54fa203.
- **Func54fa20 takes THREE args**: `(mark, &outB, &outC)` — target `push &0x40-first`
  ordering resolved as arg1 = mark (the dword slot REF+0x24), arg2 = &outB (read back
  for field258), arg3 = &outC (read back for field25c). decls.h's 2-arg decl is frozen,
  so the call goes through a new cpp-declared `Func54fa203(int, short*, short*)`
  defined in host.cpp (recursive guard + foreign-call escape). field258 =
  `(outB*5)/2 - 9 + field4f0_`; field25c = `outC*5 - 9 + field4f4_` (both verified:
  lea×5, cdq/sub/sar-1 vs plain lea).
- **GetPlayerCountry is called TWICE** — inside both sd branches (`rec[rec->field2] ==
  gSimMgr->GetPlayerCountry()` then `rec[1-rec->field2] != gSimMgr->GetPlayerCountry()`);
  the old single `player2` local CSE'd one call away (target sites 0x4ca251 and 0x4ca272).
- **At(placeIdx), not At(field1414_)** — the target pushes placeIdx (eax) and stores
  `field1414_ = placeIdx - 1` (lea ecx,[eax-1]) separately; the old source passed the
  already-decremented value.
- **The TIdleMeAnimation block**: `new TIdleMeAnimation` (vftable store inline at the
  news, no ctor call), `field1418_ = anim`, `anim->field2c_ = 0`, `int id =
  TIdleMeAnimation::autoID++`, `CRect rect(0,0,0,0)`, then the REAL 6-arg call
  `anim->IAnimation(this, rect, 0, 0, 0, id)` (decls.h's declared IAnimation — the old
  4-arg `StartBattle` stand-in call was wrong; target pushes: id, 0, 0, 0, &rect, this
  with this=edi), `gAnimator->AddAnimation(anim)`.
- **The blob calls** (the old `Func4b7640((int)mainv, 0, 0)` was a 3-arg cdecl guess).
  The target shape: a 12-byte unnamed receiver built AT THE STACK TOP by three pushes
  (c=0 first — hoisted across the FindSubView call — then b, then a), `mov ecx, esp`
  (this = &temp), `mov [esp+0x30], esp` (the temp's address spilled to a slot nothing
  reads), `push 0x75940c` (gRepText), `call Func4b7640` (thiscall, `ret 4`: it forwards
  the text to 0x6a75ab and returns the receiver; the receiver's fields are never read),
  `call Func658d30`, `add esp, 0xc`. Source: `TVstText(this, FindSubView('main'), 0)
  .Set(gRepText); Func658d30();` and later `TVstText(rtan, ipan, 0).Set(gRepText);
  Func658d30();`. TVstText is a cpp-local class whose Set is DEFINED IN host.cpp (the
  class definition duplicated token-identically in both files — the declaration/
  definition split; with Set visible in the cpp, VC5 inlined-and-cloned it at both call
  sites, emitting two call instructions per blob).
- **The ipan block receivers**: ltan/rtan = `ipan->FindSubView('natL'/'natR')` — the
  receiver is IPAN, not this (old source used this). Func658910(ltan/rtan, 0, 0xe,
  0x2b6b, 0x2b6c) and the SetJustification(1, 0) pair were already right.
- **Func658c70 takes FOUR args**: `(0xdd9, 0x41, ipan->FindSubView('okay'), 0)` — the
  old 2-arg call missed the view and the deferred flag push. New cpp-declared
  `Func658c70v(int, int, void*, int)` + host.cpp stub. Then `FindSubView('here')`
  (result discarded) and `ret 4`.
- **The deferred-cleanup accounting discovery** (needed to decode the slots): MSVC
  `__thiscall` callees clean their OWN stack args (`ret 4` — DoPostCreate's own tail
  proves it), so every vtable call consumes its pushes; only the cdecl Func657f00/
  Func5ab800/Func54fa20/Func658bb0/Func606bf0/Func658c70 calls are caller-cleaned with
  a visible `add esp`. The tracker (r12-track.py) simulates this with per-call arity;
  with it the frame is fully consistent (grid at REF+0x44 in both the memset
  `lea edi,[esp+0x54]` and the loop accesses `[esp+ecx+0x54]`, frame 0x1994 exactly).

**The three numbers (member window):** before 226/2176 (39/45 calls, findings 1, frame
byte differs at fd=1) → after **189/2132** (linked view 193/2388; **45/45 calls,
findings 0, exit 0** — semantically complete for the first time), fd still 1 (the frame
size byte: ours 0x19a0 vs the target's 0x1994 — the built frame is 12 bytes bigger).
Object total 7233/14158 → **7196/14114** (−37 equal; the compared total fell 44 because
the built function is 44 bytes shorter than the round-11 build). Exact members **77/85
unchanged**; all seven other residuals reproduced byte-for-byte (DoIdle 152/303, DoEvent
77/785, DisplayBattle 508/2279, ActuallyDraw 90/237, InstallViews 259/2349, TSOWView
542/563, StuffValues 986/1073); data 360/360. Per AGENTS.md §5 this is an ACCEPT on
semantics with the byte cost recorded: the target's semantics are known from its
disassembly, the decode is CLEARED, and the old body was wrong in eight places
(missing walk 2, wrong Func5ab800 protocol, wrong bounds/overflow spellings, wrong At
argument, single-player CSE, mark initializer, seven GetText buffers, 2-arg Func658c70,
this-receiver FindSubViews) — the same class as round 10's −25 B acceptance. The
length-changing window is NEUTRAL-PENDING per §5.

**Call-target audit (round-12 object):** DoPostCreate **45/45, findings 0, exit 0**
(was 39/45 findings 1 — the audit now exits 0 for this member). DisplayBattle 59/58
findings 1 (the documented unmerged ~CString, unchanged); StuffValues 24/24, DoIdle
6/6, TSOWView::Draw 16/16, ActuallyDraw 7/7 — findings 0, exit 0.

**Semantic-audit verdicts:** the decode is **CLEARED** — every constant, call shape,
argument order, store and branch read from the target bytes; the esp-tracked walk
resolved every slot; the decomp agreed everywhere except its shift-prone stack-slot
naming (walk 1's pre-loop call) and the two byte-order artifacts already settled in
earlier rounds. **Still-a-guess**, recorded: (1) TVstText's real identity — a 12-byte
{field0, view, mode} descriptor; Func4b7640 never reads the fields (it forwards the
text to 0x6a75ab, unread, and returns the receiver), so field0's value is arbitrary —
the target pushes a post-call ecx there; (2) Func54fa203's real semantics (an
idx→(short,short) converter; arg order read from the pushes); (3) Func658c70v's view/
flag args mirror Func658bb0's shape — not independently verified; (4) gRepText's
runtime content (unchanged from r11); (5) TBattleList slot 11's name (unchanged from
r11; not touched this round).

**Measured and rejected this round:**
- The global-guard stub (`if (gSetTextQuiet == -725) { Set(text); return; }`) — VC5
  hoisted the branch INTO the caller and emitted two call sites per blob. Reverted.
- The empty inline destructor on TVstText — /GX grew the frame past 0x1994 (an
  `[esp+0x19b8]` unwind store appeared) and the clone persisted. Reverted.
- The parameter-guard stub with the body visible in the same TU (r12a–r12c builds) —
  VC5 inlined-and-cloned Set despite the recursive call in the guard branch (the
  recursion only blocks inlining when the function is too costly to inline, as
  InstallLine's six-arg body is). The split (Set defined only in host.cpp) is the
  round's one new mechanism: **the declaration/definition split works for cpp-local
  classes too** — duplicate the class definition token-identically in both files.
- The blob temp materialization: four spellings tried (in-class ctor; +dtor; global
  guard; split) — our VC5 always builds the unnamed receiver with STORES into a frame
  slot; the target builds it with PUSHES at the stack top. Not reachable from source
  spelling with the variants tried.

**Walls this round (measured, finished results):**
1. **decls.h perturbation wall — respected, not re-tested.** All new declarations
   (TVstText, Func54fa203, Func658c70v) went into the cpp immediately before
   DoPostCreate, after the members the parse order protects; the two sentinels
   (DrawBattleNuggets 331/331, TSOWView::Draw 542/563) are unchanged.
2. **The blob temp materialization wall** (above): ~15–20 bytes × 2 sites ride on the
   push-vs-store construction of the unnamed receiver; the target's
   `mov [esp+0x30], esp` address spill (no reader in the function) is unreproduced.
3. **The frozen-vtable-slot wall** (briefing wall #2): our SetJustification call goes
   through slot 0x1dc vs the target's 0x1c8 — the same decls.h-frozen vtable-layout
   artifact as r11's SetText 0x1e0/0x1cc. Recorded, not ground.
4. **Register/slot assignment**: count lands in edi via eax (target: direct
   `mov edi,[ecx+8]`); rec in ecx plus a spill (target: ebp, no spill); the zero
   register ebp vs the target's ebx; `test eax,eax` vs `cmp eax,ebx` (equal length,
   different opcode) at the bounds tests; limit2 in ebp vs the target's memory slot.
   The same compiler-internal class as r10's InstallViews permutation wall.

**Number-arrays note for the reviewer:** unchanged — `number_arrays: 1` (the accepted
merc height table). The new host.cpp code adds no arrays and no initializers beyond
existing globals; byte arrays 0, hex 0, inline asm 0, bytes found in reference 0,
sequences 0 (input audit regenerated, public file refreshed).

**Status after this round: 77 of 85 exact (unchanged, no regressions), object
7196/14114 equal bytes, data 360/360, DoPostCreate semantically complete at 45/45
calls findings 0.** Seven members remain: DoIdle (152/303, wall), DoEvent (77/785,
wall), DisplayBattle (508/2279, slot/frame wall), ActuallyDraw (90/237, wall),
InstallViews (259/2349, slot wall), TSOWView::Draw (542/563, wall), StuffValues
(986/1073, wall). **No member now has a substantially unimplemented body** — every
remaining difference is scheduling/slot/register/encoding, the documented wall class.

## Candidate (round 12)

- Source: `src/decls.h` (byte-identical to the round-9/10/11 shipped state — md5
  5a288ea1…), `src/UBattleReportViews.cpp` (md5 81800bf5…), `src/host.cpp` (md5
  b5352ebd…).
- Snapshots: `/tmp/opencode/ubrv/snap-r12start/` (round start), `snap-r12-1`,
  `snap-r12-2` (mid-round), `snap-r12-final2` (shipped state); build tags
  ubrv-r12a…r12f under `/mnt/c/Temp/openimp2/build/`.
- Decode notes: `/tmp/opencode/ubrv/r12-track.py` (the esp tracker with per-call
  thiscall arity), `r12-dpc-tracked.txt` (the tracked walk), `r12-sbs.txt`
  (side-by-side of the final build), plus r11's `r11-t4c9cf0.txt` (annotated target).

## Builds (round 12)

| build | UBattleReportViews.obj (sha256) | host.exe (sha256) |
|-------|----------------------------------|-------------------|
| a (`ubrv-r12e`) | `4b68f0fe01e2867a54c5940f71f23a7bb5d139964639990285254d3b836ae923` | `6512a494d38bb84e79bde8e592d0f6c75a495aacaf5b748d71a423e4f7c3663a` |
| b (`ubrv-r12f`) | `23700c6b9fe1616f056562253e8c2315423419b384fa227d42f9f03f2b3d0403` | `b1028750e37015d1244138c56905b251cd524200a6b9cd96ebf6624780ba2324` |

The two objects differ in exactly ONE byte (the COFF timestamp, `cmp -l` byte 5).
Source digests checked before AND after every build; the member set is unchanged, so
the module identity digest stays `c013a2cf…5427237a`. Canonical copies refreshed:
`build-a/` and `build-b/` objects/host.exe/host.map/host.obj, and the module-dir
`UBattleReportViews.obj` (build-a copy, md5 a06fba0c…).

## Evidence (round 12)

- `ubrv-a`/`ubrv-b` regenerated from `ubrv-r12e`/`ubrv-r12f` with
  `tools/module_evidence.py`: functions 85, compared 85, exact outside relocations
  **77**, missing 0; object bytes equal **7196/14114**, relocation bytes 2816; data 42
  objects, **360/360** bytes, 27 exact outside relocations; module digest
  `c013a2cf…5427237a` (unchanged). Reports refreshed under
  `.local/evidence/reports-ubrv-{a,b}/`; public summaries at
  `.local/evidence/modules/ubrv-{a,b}-public.json`.
- Input audit regenerated (`tools/input_audit.py`, the three src files, target
  searched): byte arrays 0, hex string literals 0, inline asm 0, bytes found in
  reference 0, sequences found in reference 0, **number arrays 1** (the accepted merc
  height table — unchanged).
- Call-target audits (round-12 object): DoPostCreate **45/45 findings 0 (exit 0)**;
  StuffValues 24/24, DoIdle 6/6, TSOWView::Draw 16/16, ActuallyDraw 7/7 — findings 0;
  DisplayBattle 59/58 findings 1 (the documented ~CString artifact, unchanged).
- Drift: **OK** — at round start (against the round-11 canonical), then an expected
  DRIFT pair against the stale module-dir object before the canonical refresh (the
  check compares the fresh build to that file by design), then **twice OK at the end**
  (`ubrv-r12-drift-end1b`/`-end2b` throwaway tags) after build-a/build-b and the
  module-dir object were refreshed.

## Next steps (round 13, if reopened)

1. No member has an unimplemented body any more. All seven residuals are the
   slot/register/encoding wall class; the largest single known lever left is the blob
   temp materialization (wall 2, ~35 B) — the lever, if one exists, is a VC5 heuristic
   trigger for top-of-stack construction of unnamed receiver temps, not a source
   spelling found so far.
2. The duplicated-call GetString shapes (r11) and the blob push-construction (r12)
   both belong to the compiler-internal class of the slot wall; retry them together
   with any future frame-size breakthrough, not alone.
3. Keep decls.h byte-identical; the sentinels (DrawBattleNuggets, TSOWView::Draw)
   were re-verified after every build this round via cmp.py.

**Owner rulings applied this round:** the decoded-table precedent was not needed (no
new table); the §5 semantics-over-proxy rule and the r10/r11 acceptance precedent are
the basis for shipping the −37 B window with 45/45 calls findings 0.

## Round 13 (2026-12-31, ubrv repeat lane) — the four still-a-guess items resolved from the target's bytes (all four CLEARED; no spelling change available); the StuffValues movsx wall root-caused

Starting state re-verified from scratch: the drift check passed at round start
(throwaway tag `ubrv-r13-drift-start`), and the source md5s match the round-12 shipped
record (decls.h `5a288ea1…`, cpp `81800bf5…`, host.cpp `b5352ebd…`). decls.h is
byte-identical at the end of the round (md5 re-verified). The round's primary job was
the four still-a-guess items from Round 12; every resolution below was made by READING
the pinned executable (`/tmp/opencode/ubrv/dis.py` + a new whole-image scanner
`/tmp/opencode/ubrv/r13-scan.py` — raw dword occurrences + rel32 call/jmp target scan,
reusable by other lanes).

**(a) TVstText's identity — CLEARED (decisive negative result).** The blob receiver is
a 12-byte stack descriptor {f0, view, flag} whose Set has TWO overloads:
`Set(const char*)` = 0x4b7640 (jmp thunk 0x401a32; body: `mov esi,ecx; push [esp+4];
call 0x6a75ab; mov eax,esi; ret 4` — forwards to the game's string-assign helper and
returns the receiver) and `Set(CString&)`-shaped = 0x4b7b00 (same body, forwards to
0x6a7402 — the overload Func658bb0/658c70 use with a local CString). 0x6a75ab writes
AfxGetEmptyString's data pointer over f0 BEFORE any read of f0 (the field is never
read), then either the LoadString-ish path for values < 0x10000 (member 0x6ae98e) or
strlen→alloc→memcpy for larger ones — so f0 is a game string object initialized from
whatever register the site pushes. **Whole-image scan: ZERO data references to
0x4b7640** — no vtable slot, no CRuntimeClass record, no class-name string points at
it anywhere in the image; its only non-call reference is the jmp thunk. The thunk's
callers number 159 spread across the whole game (0x41xxxx–0x67xxxx) — a game-wide
helper class, not a module-local one, and definitively NOT a runtime class: there is
no runtime-class record/vtable/name to find. Our shipped spelling
`TVstText(this, FindSubView('main'), 0)` matches the target's pushed dwords
(post-call ecx ≈ `this`, FindSubView result, ebx = 0). **No spelling fix follows.**

**(b) Func54fa203's semantics — CLEARED.** Target 0x54fa20, cdecl (bare `ret`; caller
cleans — our 3-arg call shape is right), reads arg1 as a SIGNED 16-bit word
(`movsx ecx, word [esp+4]`): row = idx/108 (VC5 magic `0x4bda12f7` imul/sar-5 — and a
redundant `idiv 0x6c` for the remainder), col = idx%108; then the abs/negate sequence
(`cdq; xor; sub; and 1; xor; sub`) computes **row % 2** (C truncated remainder);
stores `*arg2 = (short)(col*2 + row%2)` and `*arg3 = (short)row` (both 16-bit).
So the "idx → (short,short) converter" is the province-grid → diamond-map coordinate
pair: `outB = 2·col + row-parity` (the stagger), `outC = row` — feeding
field258 = (outB·5)/2 − 9 + field4f0_ (x, with the ±1-row stagger landing at
5·col ± 2 px) and field25c = outC·5 − 9 + field4f4_ (y). Our call
`(mark, &outB, &outC)` and both read-backs are exactly right. **No spelling fix.**

**(c) Func658c70v's tail args — CLEARED (mirror upgraded to proven twin).** 0x658c70
is byte-for-byte the body of 0x658bb0 except ONE call: both do
`GetString-family(0x4022de → 0x4ae070)(listId, idx, &localCString)` — listId and idx
are read as SHORTS (`movsx word`) — then build the 12-byte blob by pushes
`push eax(arg4=flag); push ecx(arg3=view); push ecx; mov ecx,esp` → **{view, view,
flag}** (arg3 lands in BOTH f0 and f1), `Set(&local)` via 0x4074aa → 0x4b7b00, then
the tail: 658bb0 calls 0x40515a → 0x658d30, 658c70 calls 0x4011a4 → **0x658df0**
(a different cleanup function, same SEH shape), then ~CString. ⇒ our 4-arg mapping
`(0xdd9, 0x41, ipan->FindSubView('okay'), 0)` is correct (args 1/2 are low-word-read;
arg4 is the blob's flag field). The r12 "mirrors Func658bb0's shape" guess is now a
measured identity-with-one-different-tail. Bonus: at these sites the blob's f0 = view
(still never read), consistent with (a). **No spelling fix.**

**(d) gRepText's content — RESOLVED (fully, by exhaustive scan).** 0x75940c sits in
.data's ZERO-FILL tail — the section's raw init ends EXACTLY at 0x759400, so the
buffer is BSS. The whole image holds 1280 code references to 0x75940c and **every one
is a READ**: 1265 pushes of the address (as string data for a by-value string
parameter or CString init — the callee histogram: 567 → thunk 0x401410 → 0x423700 (a
SetText-style helper that vtable-calls slot 0x1cc on the global object at 0x7593f0),
445 → direct 0x6a75ab assigns, 159 → the TVstText Set thunk 0x401a32, 45 → 0x682120,
plus smaller groups), `repne scasb` strlen loops, 8-byte copy loops, and plain reg
loads. **ZERO writes.** No reference exists to any address below it (0x759400–0x759408:
0 refs) — there is no computed-pointer entry point either. ⇒ gRepText is a
**never-written global char array: its content is "" (all zeros) for the whole program
lifetime** — the game's addressable empty-string holder (which is why
TCountryExt::GetName's null-country path and hundreds of "clear/empty text" sites use
it). Our shipped `extern char gRepText[16]` (no initializer) + `char gRepText[16];` in
host.cpp models this exactly. Extent note for the record: the next referenced address
is 0x759410 — a separate init-flag global (`mov eax,[0x759410]; test eax,eax; jne` at
0x423c60) — and runtime-initialized globals start at 0x759420; the game's own buffer is
therefore probably 4–8 bytes, but the 8-byte copy loops make the exact bound ambiguous
and the size is unobservable in the object (host.cpp-only), so the 16 is left
unchanged. **No spelling fix.**

All four items thus upgrade from still-a-guess to **CLEARED/RESOLVED**, and none
exposes a spelling fix — every remaining difference at the blob sites is the FORBIDDEN
push-vs-store materialization wall (r12), untouched this round. (The r11 item
"TBattleList slot 11's name" was outside this round's scope and stays as recorded.)

**StuffValues (in scope because the guess work fully resolved): window verified,
residual root-caused, one new lever falsified.** Canonical evidence window confirmed:
object **986/1073** equal (masked 144, 36 relocations), linked **1030/1217**, fd 9,
built_stripped 1215 vs target 1216 — the built function is exactly ONE byte short.
A fresh cmp against the round-12 build reproduces all eight residuals byte-for-byte.
The residual decode (diff.py run-by-run):

- **Exactly ONE independent encoding difference**: at offset 0x461 the target emits
  `movsx ax, byte ptr [ebp+eax+0]` (ModRM 44, SIB 05, disp8 00 — 3 address bytes) where
  our build emits `movsx ax, byte ptr [eax+ebp]` (ModRM 04, SIB 28 — 2 bytes). Same
  register state on both sides at that instruction (eax = idx reloaded from [esp+0x34],
  ebp = record, ebx = 0) and the three instructions before it are identical, including
  `mov edx, [ebp+eax*4+0x250]` — **which our own build already encodes base=ebp**.
- Everything else is the 1-byte-short cascade: the `jle` displacement byte at 0x3c1
  (cb vs ca — its label sits downstream of the movsx), the shifted tail runs
  0x46f–0x4b4, and the 2 trailing pad bytes (the object symbol keeps the same total
  length, 1217, while the linked stripped length is 1215). Healing the movsx would
  heal the whole 87-byte window in one stroke.
- **Root cause (new, in-context proof):** `BattleRecord::field250` is declared as an
  ARRAY (`int field250[2]`), so `record.field250[side]` is a real array subscript and
  VC5 keeps the record pointer in the SIB base role — matching the target byte-for-byte.
  `field0` is declared a SCALAR (`char field0`), forcing the address-of spelling
  `((const char *)&rp->field0)[side]`, and VC5's back end COMMUTES the operand roles to
  avoid the +1-byte disp8 that a base=ebp encoding requires (base=ebp cannot be encoded
  mod00; it always costs disp8). The target's compiler paid that byte; ours never does.
- **The 13th spelling falsified** (r9 tried twelve): the pointer-to-array cast
  `(*(char (*)[4])&rp->field0)[side]` — the only remaining decls.h-free way to present
  an array-typed subscript — built as `ubrv-r13a` (canonical flags, exit 0): **986/1073,
  byte-identical residual, fd 9** — inert. The back end's cost rule overrides every
  source-typed form. Reverted to the shipped snapshot before compiling the revert
  state; cpp md5 re-verified `81800bf5…`.
- **The wall's true fix is known but forbidden:** spelling the access as a real array
  subscript (`rp->field0[side]`, r9-verified C2109 against the scalar) needs field0
  declared as an array in decls.h — a BattleRecord layout-adjacent decls.h change,
  which the measured r10 perturbation wall forbids (it flips the exact sentinels
  DrawBattleNuggets — which itself reads BattleRecord — and TSOWView::Draw), with
  further blast radius on the exact DoMouseCommand/GetBattleAt (the r2 layout lesson).
  **Do not grind further; the wall is now root-caused, not just observed.**

**The three numbers:** unchanged — exact members **77/85** (no accepted change this
round, so the canonical evidence stays the round-12 set: object 7196/14114, data
360/360); StuffValues 986/1073 (verified, not moved); every other residual reproduced
byte-for-byte by the fresh cmp (DoPostCreate 189/2132 fd 1, DoIdle 152/303, DoEvent
77/785, DisplayBattle 508/2279, ActuallyDraw 90/237, InstallViews 259/2349, TSOWView
542/563). The round's product is RESOLUTION, not bytes: four guesses → CLEARED with
mechanisms, one wall → root-caused with its falsified-lever record.

**Number-arrays note for the reviewer:** unchanged — `number_arrays: 1` (the accepted
merc height table). No new tables, arrays or initializers were introduced; the input
audit need not be regenerated (nothing shipped).

## Candidate (round 13)

- Source: UNCHANGED from round 12 — `src/decls.h` (md5 5a288ea1…, verified byte-identical
  at start and end), `src/UBattleReportViews.cpp` (md5 81800bf5…), `src/host.cpp` (md5
  b5352ebd…). The one experiment (the pointer-to-array cast in StuffValues) was
  snapshotted before the edit (`/tmp/opencode/ubrv/snap-r13-1`) and reverted before the
  revert-state drift check.
- Snapshots: `/tmp/opencode/ubrv/snap-r13-start/` (round start). Build tags this round:
  `ubrv-r13a` (the falsified experiment; object sha256
  `0f151f7b71c0444a980f3f9b93d4843bafe597e607585b0e42dd7bc573035296`) and throwaway
  drift tags `ubrv-r13-drift-start`, `ubrv-r13-drift-rev1`, `ubrv-r13-drift-end1`,
  `ubrv-r13-drift-end2`.
- Decode notes: `/tmp/opencode/ubrv/r13-scan.py` (new reusable whole-image scanner:
  raw dword occurrences + rel32 call/jmp target histogram), plus r12's
  `r12-dpc-tracked.txt`/`r12-track.py` for the blob callsite context.

## Evidence (round 13)

- **Canonical evidence NOT regenerated** — nothing was accepted; the shipped state is
  byte-identical to round 12 (`ubrv-{a,b}.json`, the public summaries, the input audit
  and the reports trees all remain the round-12 set).
- Drift: **OK four times** — at round start, once after the experiment revert (cpp md5
  re-verified first), and twice at the end (`ubrv-r13-drift-end1`/`-end2`, both OK;
  canonical build dirs were never given to hunt_drift).
- Fresh cmp of the round-12-equivalent state reproduced all eight residuals and
  77/85 exact (see the three-numbers paragraph above).

## Round 14 (2026-12-31, ubrv lane) — the owner-authorized decls.h single-factor experiment: **Outcome C, decisively — the array form is BIT-INERT; Round 13's fix hypothesis is FALSIFIED**

The owner authorized a one-time exception to the decls.h freeze for a single-factor test
of Round 13's StuffValues root cause (the `movsx ax, byte ptr [ebp+eax+0]` vs
`[eax+ebp]` encoding attributed to the SCALAR spelling of `BattleRecord::field0`). The
round ran exactly as briefed, in two stages, and reverted. **Nothing shipped; the
canonical state is byte-exactly the round-13 set.**

**Starting state re-verified from scratch:** drift **OK** at round start (throwaway tag
`ubrv-r14-drift-start`); source digests match the round-12/13 record (decls.h
`5a288ea1…`, cpp `81800bf5…`, host.cpp `b5352ebd…`); canonical builds match the
round-12 record (build-a `4b68f0fe…`, build-b `23700c6b…`, module-dir obj md5
`a06fba0c…`). Snapshot `/tmp/opencode/ubrv/snap-decl-base`.

**Baseline (canonical `ubrv-a` evidence, all 85 code members):**

| member | obj equal/compared | fd | linked equal/compared | fd | differing | tgt/built stripped |
|---|---|---|---|---|---|---|
| ?DoPostCreate | 189/2132 | 1 | 193/2388 | 1 | 2195 | 2388/2292 |
| ?DoIdle | 152/303 | 9 | 173/379 | 9 | 206 | 379/379 |
| ?DoEvent | 77/785 | 9 | 88/889 | 9 | 801 | 889/884 |
| ?DisplayBattle | 508/2279 | 3 | 549/2699 | 3 | 2150 | 2699/2687 |
| ?ActuallyDraw | 90/237 | 15 | 98/273 | 15 | 175 | 273/273 |
| ?InstallViews | 259/2349 | 9 | 271/2625 | 9 | 2354 | 2625/2551 |
| ?Draw@TSOWView (sentinel) | 542/563 | 3 | 582/687 | 3 | 105 | 687/686 |
| ?StuffValues | 986/1073 | 9 | 1030/1217 | 9 | 187 | 1217/1215 |

The other 77 members are exact outside relocations, including the sentinel
`?DrawBattleNuggets` (obj 331/331, masked 68, relocs 17; linked 357/399, fd 3, differing
42). Object total 7196/14114, data 360/360.

**Stage 1 — the literal single-factor change (decls.h ONLY: `char field0;` →
`char field0[2];`, `char field1;` kept, nothing else touched). Build `ubrv-rdecl1`:
COMPILE-DEAD.** VC5 exits 2 with hard errors at the scalar-use sites:
`UBattleReportViews.cpp(481) : error C2296 '*' : bad left operand`;
`(807) : error C2446/C2230 '==' : no conversion from 'int' to 'char *'`;
`(1051) : error C2446/C2230 '==' no conversion + ':' no conversion from 'char *' to
'char'` (the ternary), then fatal C1903. Array decay turns every `record->field0`
value-read into a `char*` expression. The same class sits at 141, 1087/1088 and 1093
(unreached after C1903). **A decls.h-only route to the array form does not exist** —
there are 8 `field0` and 6 `field1` value-read sites in the cpp.

**Stage 2 — the compilable form of the SAME factor (build `ubrv-rdecl2`, canonical
`/O2 /Ob2`, cl exit 0 both TUs, link 0).** `char field0[2];` replacing the
`char field0; char field1;` pair — the array the target's encoding implies, offsets 0–1,
**layout byte-identical to the shipped decl** — plus the 14 mechanically-forced
re-spellings of the SAME accesses in the cpp (recorded here because the literal stage
provably cannot build; this is the smallest buildable form of the authorized factor):
`field0`→`field0[0]` and `field1`→`field0[1]` at 141, 481, 491, 807, 1051, 1087/1088,
1093, and the Round-13 subscript spelling `rp->field0[side]` replacing
`((const char *)&rp->field0)[side]` at 749. No other line changed in any file (host.cpp
byte-identical). Digests: decls.h `30c39e0d…`, cpp `30418bed…`, host.cpp `b5352ebd…`
(unchanged).

**Measurement — all 85 members compared against canonical evidence (cmp.py):
77/85 exact, UNCHANGED; the change is code-bit-inert.** Both sentinels hold:
DrawBattleNuggets still exact, TSOWView::Draw still 542/563. All eight residuals
reproduced their windows exactly: DoPostCreate 189/2132 fd 1, DoIdle 152/303 fd 9,
DoEvent 77/785 fd 9, DisplayBattle 508/2279 fd 3, ActuallyDraw 90/237 fd 15,
InstallViews 259/2349 fd 9, TSOWView 542/563 fd 3, **StuffValues 986/1073 fd 9 —
INERT under the array form and the real array subscript**. The three numbers: 0 equal
bytes gained, 0 lost, exact-member count unchanged, every member window unchanged.

**The decisive byte-level check:** the `ubrv-rdecl2` object is the SAME SIZE as
canonical build-a (109679 bytes) and **byte-identical in every one of its 343 sections
(all .text, .text$x, .rdata, .data, .xdata, .debug$F) modulo the 4-byte COFF
timestamp**. All 193 remaining differing bytes (offsets 70267–92785) lie inside the
symbol-table region (68209..92833 — aux-record/label-numbering variation, the known
non-code class; §6: code identical ⇒ pass). **Zero code bytes moved anywhere.**

**Outcome C — revert, record, done.** Decision rule applied: nothing gained (0/0),
so the change cannot ship (§5: the score is the judge between spellings; a variant that
moves nothing stays unshipped). Snapshot `/tmp/opencode/ubrv/snap-decl-3-experiment`
taken, then all three files restored from `snap-decl-base`; md5s re-verified
byte-identical to the shipped record; canonical builds, module-dir object and evidence
**NOT regenerated — they remain exactly the round-12/13 set** (re-verified after the
revert: build-a `4b68f0fe…`, build-b `23700c6b…`, module-dir `a06fba0c…`, evidence 77/85
with obj sha `4b68f0fe01e2867a…`). Input audit not regenerated (nothing shipped).

**What this round falsifies and records (the round's real product):**

1. **Round 13's fix hypothesis is FALSIFIED.** r13 concluded "the wall's true fix is
   known but forbidden: field0 declared as an array". Measured now: `char field0[2]` +
   the real array subscript `rp->field0[side]` produce **exactly the same object as the
   scalar decl + pointer-cast spelling** — VC5 folds the array-member subscript to the
   same front-end tree as the address-of form, and the back end still commutes the SIB
   roles to the shorter `[eax+ebp]`, refusing the +1-byte disp8 that `[ebp+eax+0]`
   costs. The declared member type is NOT the lever. The r13 pointer-to-array-cast
   falsification (13th spelling) and this declared-array falsification (14th) together
   show the encoding is unreachable through ANY member-type spelling tried. The
   StuffValues wall stands root-caused at the BACK END's cost rule, one level deeper
   than r13 placed it — and now proven beyond the decl route. **Do not re-attempt
   decls.h routes for this member.**
2. **The decls.h perturbation wall (r10) gets a measured refinement:** this change
   MODIFIED an existing declaration (and re-spelled 14 accesses in the cpp) with ZERO
   parse-stream effect — the sentinels' code is bit-stable. The wall fires on ADDED
   declarations/new symbols, not on every textual change. (The freeze stays in force;
   this ran under the owner's one-time exception.)
3. **The single-factor decls.h-only experiment is compile-impossible** for this member:
   any array form of `field0` forces cpp re-spellings at 8+6 sites (hard errors
   recorded above). Any future round asking "what if field0 were the array" now has the
   complete answer: no effect on any byte of any member.
4. The vtable-order residuals (DisplayBattle SetText slot 0x1e0/0x1cc,
   DoPostCreate SetJustification 0x1dc/0x1c8) are untouched by this evidence — the
   experiment moved zero code bytes, so it neither supports nor threatens the
   frozen-slot analysis. Recorded per the briefing; nothing changed.

**Number-arrays note:** unchanged — `number_arrays: 1` (the accepted merc height table);
nothing shipped, no new arrays.

**Status after this round: IDENTICAL to Round 13 — 77 of 85 exact, object 7196/14114,
data 360/360, the eight residuals and both sentinels at their recorded windows.** The
decls.h freeze resumes exactly as before (md5 `5a288ea1…` re-verified).

## Candidate (round 14)

- Source: UNCHANGED from round 13/12 — the experiment was reverted; `src/decls.h`
  (md5 `5a288ea1…`), `src/UBattleReportViews.cpp` (md5 `81800bf5…`), `src/host.cpp`
  (md5 `b5352ebd…`), all re-verified after the revert (`diff -r` clean against the
  snapshot).
- Snapshots (all under `/tmp/opencode/ubrv/`): `snap-decl-base` (round start =
  shipped state), `snap-decl-1` (identical content, pre-edit), `snap-decl-2`
  (identical content, restored pre-Stage-2 state), `snap-decl-3-experiment` (the
  Stage-2 experiment state, kept for the record only).
- Build tags this round (all throwaway, under `/mnt/c/Temp/openimp2/build/`):
  `ubrv-rdecl1` (Stage 1, compile-dead — cl.log holds the error record),
  `ubrv-rdecl2` (Stage 2, object sha256
  `89ff0bcd06a2405023e446f4060e6d9f021e7a3f8fd9873e401fd6a9b9e7a95b`; differs from
  build-a `4b68f0fe…` in the 4-byte timestamp + 193 symbol-table aux bytes only —
  zero section bytes — the tag dir can be deleted), `ubrv-r14-drift-start`,
  `ubrv-r14-drift-rev1`, `ubrv-r14-drift-end1`, `ubrv-r14-drift-end2`.

## Evidence (round 14)

- **Canonical evidence NOT regenerated** — nothing was accepted; `ubrv-{a,b}.json`,
  the public summaries, the input audit and the reports trees all remain the
  round-12 set (verified: evidence obj sha `4b68f0fe01e2867a…`).
- Drift: **OK four times** — round start, after the revert, and twice at the end
  (`ubrv-r14-drift-rev1`, `ubrv-r14-drift-end1`, `ubrv-r14-drift-end2`); canonical
  build dirs were never given to hunt_drift.
- Source hashes checked before AND after both builds; the after-build hashes are the
  ones recorded in the Candidate section (unchanged by any build).

