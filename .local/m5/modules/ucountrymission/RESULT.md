# UCountryMission.obj module result (private, partial functions)

**Status: partial (three code functions), complete data and file accounting.**
The module source builds two clean copies with VC 5.0 SP3 and links against the private
host. All 31 target code members (13 dynamic initializers, the unlisted 39-byte
`TStretch::Resize` helper, and 17 map functions) are covered. **28/31 code members** are
byte-identical to the target outside compiler relocation sites (3,518/5,916 unmasked bytes
equal; 900 relocation bytes; 2 raw exact 1-byte empty methods; 0 missing). All
**9/9 file-backed data rows** match the target raw (288/288 bytes), including both local
constant pools and the five land-mission tables plus the two cached leader shorts.
Three functions remain non-exact: `CalculateDefensiveNeeds` (536/774 unmasked equal),
`MBuild` (788/1172), and `MReassign` (169/1945; latest per the round-18 pass below). They
are pure C++ candidates with no inline asm, `_emit`, byte arrays, or copied reference
bytes.

Follow-up changes closed two of the five residuals while preserving the previous 26 exact
code members and all 9 data rows:
- `CompareMissionPriDemandRev` is now **exact** (156/156 bytes outside relocations):
  parenthesizing the first branch as `((va) / (ma->fieldC_))` and
  `((ma->fieldC_) * (va))` made VC5 keep `fieldC_` on the x87 stack and merge the result
  store exactly as the target does.
- `MHold` is now **exact** (440/440 bytes outside relocations): clearing `slots` with
  `memset(slots, 0, sizeof(slots))`, declaring the first-loop type once, using
  `(type & mask) == type`, writing the direct relation-check if/else, flipping the 1.1
  comparison to `rOther * 1.1 > rThis`, and using the `else`/`mask` control flow produced
  the target `0x34` frame, single iterator stack slot, three float temporaries, register
  roles and inlined memset stores. The `memset` `extern "C"` declaration is placed
  immediately before `MHold` so adding it does not perturb earlier functions' x87
  operand scheduling.
- `CalculateDefensiveNeeds` was improved from 56/770 to **532/774** unmasked bytes by
  aligning comparison orientations (`val > maxD`, `val > maxVal2`, `f4 > maxF`,
  `corr > maxVal2`), the direct relation-check if/else (which also moved `this` into
  `ebx`), changing the holding-test layout, and testing scopes/declaration orders. A
  volatile local `aVal = gCalcA[m]` before the minimum checks gave the best byte match;
  it remains non-exact because its stack-slot rotation (f4 temp slot `0x18` vs `0x34`)
  and minimum/factor scheduling differ from the target.

A second bounded follow-up improved `MBuild` from 84/1176 to **748/1172** unmasked
bytes without disturbing any of the 28 exact code members or the 9 data rows:
- Wrapping the five local arrays in a local `BuildArrays` struct in target field order
  (`needs`, `shipCount`, `shipBest`, `unitCount`, `unitBest`) forced the exact target
  array stack offsets (`0x40/0x60/0x94/0xc8/0x168`) and clear order (`rep stosd`).
- Truncated signed-short rating locals (`int urating = (short)(...)`) plus cast-to-short
  on the stored best rating reproduced the target unit/ship loop arithmetic; reversing
  the compare order to `score * 10.0f < (float)bestB` matched the x87 branch shape.
- The `WhatIfBestUnit` prototype was corrected to return `char` (target tests `al`),
  the min-need loop was shaped as `for (i = 4; i < 8; i++)` with `i != 7`, and the
  ship-cost flag argument was aligned to `useNavy`, which raised the match to 748/1172.
- Remaining `MBuild` differences are scalar stack-slot rotation (`this` at `0x3c` vs
  target `0x24`, iterator at `0x28..0x34` vs `0x2c..0x38`, allowance `0x24` vs `0x28`,
  best variables `0x10/0x38` vs `0x14/0x3c`) and the later build-loop register/branch
  scheduling. Attempts with scope braces, declaration hoists, single/shared iterators,
  and local aliases either reverted the array order or added stack-frame bytes.

A third bounded follow-up (transient side-by-side disassembly of the target vs the object)
improved `CalculateDefensiveNeeds` from 532/774 to **535/774** unmasked bytes without
disturbing any of the 28 exact code members or the 9 data rows:- The enemy-powers loop is walked with `TGreatPower **pp` but the loop condition is
  written as `(int)pp < (int)(gGreatPowersCalc + 16)`, which makes VC5 emit the target's
  signed `jl` instead of `jb` while keeping the exact target register roles (walker in
  `esi`, power in `ecx`, no index spills). An explicit `long` walker or an int-indexed
  loop both flip the register allocation and were rejected.
- `TGreatPower::IsAtWarWith` is declared with an `int` parameter (the vtable slot is
  unchanged), which forces the target's `movsx` sign-extension of `field12C_` at the
  argument push instead of a 16-bit `mov ax`.
- The transient disassembly also confirmed the target's remaining `CalculateDefensiveNeeds`
  shape: `fcom`-keep on the `gCalcE` minimum check with the update stored straight from the
  x87 stack, an integer `mov`/`mov` spill of `gCalcA[m]` into one shared temp slot that is
  later reused for `f4` (`0x18`), a `movsx ecx, si` (16-bit `m`) in the `gWorldRaw` index,
  and `totalProvinces`' slot reused for `maxF`. The volatile `aVal` form still gives the
  closest byte match; replacing it with a plain local (or hoisting/sharing `f4`, or making
  `m` a `short`) regressed the match to 306/770 and was reverted. `MBuild` and `MReassign`
  kept their previous best bodies; the same experiment round showed no retained gain for
  them.

A fourth bounded follow-up (round 2) improved `MBuild` from 748/1172 to **782/1172**
unmasked bytes, again without disturbing any of the 28 exact code members or the 9 data
rows:
- The `TShip` layout gained a 4-byte pad after `field28_`, moving `field30_` to `+0x30`
  and the ship rating to `+0x34` as the target reads them (`MBuild` rating loads and the
  `MReassign` phase-3 `ship->field30_ == 0` check both hit the target offsets now).
- `float factor = 1.0f;` is declared before `maxNeed`/`allZero` in the land-need block,
  which makes VC5 load the pool 1.0f before the needs-count loop exactly like the target
  (`fld` at the `GetLandMissionNeedPercent` call site) instead of after the loop.
- Attempted and rejected (each measured, none retained): a two-statement `if (useArmy)`
  shape for the build loop tail (782 -> 482; the target's converged `test bl,bl` re-test
  at the notify point is NOT two source-level if/else statements), a `j`-based repair
  loop (byte-identical output, reverted for source simplicity).
- `MReassign` stayed at 105/1973. Both round-2 candidate changes regressed and were
  reverted: moving `bool flag = false;` after the `Sort` call (105 -> 88) and rewriting
  the army do-while without the `stop` flag using break paths plus a separate
  `if (unit != 0)` accept guard (105 -> 103).

A fifth bounded follow-up (round 3) improved `MBuild` from 782/1172 to **788/1172**
unmasked bytes, without disturbing any of the 28 exact code members or the 9 data rows:
- **The prologue register-role lever was found**: writing the first guard as
  `if (0 == this || fieldB9C_ == 0)` makes VC5 evaluate the constant side first and
  assign the dedicated zero to `ebx` and `this` to `ebp`, reproducing the target's
  `mov ebp,ecx; xor ebx,ebx; cmp ebp,ebx` prologue exactly. (Earlier attempts that did
  NOT move it, each measured: splitting the guard into two `if` statements,
  hoisting `BuildArrays a;` above the guards — both byte-identical.)
- Declaring `bool allZero = true;` before `int maxNeed = 0;` swapped the two init-store
  emissions into the target order (`mov al,1` before the `maxNeed` slot store).
- The remaining `MBuild` differences after this round: the `this` spill slot (target
  `0x24`, candidate `0x3c`; the `{this, allowance, bestB}` slots are rotated between the
  two builds), the repair loop (target materializes the index in `ebp` with
  `lea edx,[ebp-4]; cmp edx,3` and reads the table via a byte offset
  `movsx eax,[esi+base]`; candidate walks the address in `esi` and tests
  `cmp esi,base+14`), and the `WhatIfBestUnit` argument-init ordering.
- Round-3 attempts that regressed and were reverted: the repair-loop test written as
  `i - 4 != 3` (788 -> 720; VC5 re-emits a different, larger shape than the target's),
  `short m` in `CalculateDefensiveNeeds` under the new TShip layout (535 -> 270,
  confirming the round-1 result), `MReassign` first-pass branch shapes
  (`flag && m->GetArmyMission() == 0` as the `SmokeEmIfYouGotEm` argument and a plain
  `m->Hold(m->IsMissionImpossible())` — 105 -> 103 and 105 -> 86 respectively; the
  accepted body keeps the round-1 ternary forms).

Round 4 probed the three characterized `MBuild` remainders one lever at a time; the
byte count stayed at **788/1172** (no lever moved it, nothing regressed, and the two
neutral source changes were kept):

Round 4b attempted the full skeleton-literal rebuild of `MReassign` (the one agenda item
never yet tried as a complete pass). Every skeleton-faithful direction measured worse
than the round-1 body, which remains the local optimum at **105/1973**:
- *Full rebuild* (`goto`-structured decision phase with the increment-shortcut path, the
  break-style army do-while with the second `unit != 0` accept guard, the navy loop
  without `foundZone` gating, flag init after `Sort`, no `stop` flags, the dead
  `GetArmyMission` call kept in phase 3, and a skeleton-faithful phase 4): the object
  SHRANK to 2192 B (target 2117 B) but aligned to only **75/1953**, and the prologue
  register roles flipped (`this` into `ebx`, no early `push ebp`) against the target's
  `mov ebp,ecx; xor esi,esi` — the `goto` structure itself drives VC5's register
  assignment. Prefix-exact length stayed at 2 bytes (the frame-size byte: target
  `sub esp,0x100` vs candidate `0xcc`).
- *Phase-4 rewrite alone* (the skeleton's shape: no persistent `army` variable, the
  `AcceptReenforcement` inside the mission loop guarded by `bestUnit != 0`, outer repeat
  breaking on `bestUnit == 0`): **90/1973**, worse than the round-1 army-tracked form;
  reverted.
- Skeleton facts verified against the target bytes during the rebuild (durable): the navy
  loop's `foundZone` local is written once (`[esp+0x17]=0`) and NEVER read — the loop is
  `PickBestShip -> Accept (ship != 0) | zone-fixup (ship == 0)` with the `flag` gate on
  the fixup only; phase 3 keeps the dead `GetArmyMission()` call; the three iterator
  slots are `0x24..0x30` (first pass, reused by phase 4's mission loop), `0x3c..0x48`
  (second pass, reused by phase 4's unit list) and `0x58..0x64` (the navy zone-scan
  `it2`); the four prologue zero-stores before the `Sort` call (`0x58/0x28/0x54/0x3c`)
  correspond to those slots and `armyPtr`, not to the strike/good counters.
- The conclusion across rounds 2-4b stands: the remaining ~1868-byte gap in
  `MReassign` is VC5 register/slot allocation and x87 scheduling, not control flow —
  every control-flow-level spelling difference has been tried and measured.
- *Arg-init order*: declaring the `WhatIfBestUnit` call-site locals in the target's init
  order (`int unit = -1; char useArmy = 0; char useNavy = 0; float score = 0.0f;`) —
  byte-identical output; VC5 schedules the argument-area stores itself, so the source
  declaration order does not steer them.
- *Repair-loop spellings*: a `do { ... } while (i < 8)` form and a fresh per-loop counter
  (`for (int n = 4; n < 8; n++)`) both produced byte-identical output to the accepted
  `for (i = 4; i < 8; i++)` shape — VC5 normalizes all of them. The target's materialized
  index (`mov ebp,4; inc ebp`) with the byte-offset table read (`movsx eax,[esi+base]`,
  `cmp esi,0x10`) therefore depends on the surrounding register-pressure context, not on
  the loop spelling. (Together with round 3's `i - 4 != 3` and the round-2 `j`-form, five
  honest spellings of that decode have now been tried.)
- *This-spill slot rotation*: `this` (slot `0x24` in the target, `0x3c` in the candidate,
  with `{this, allowance, bestB}` rotated) does not follow first-body-use order in EITHER
  build — the target's own map violates it too (the mission iterator's first use at ~
  offset 40 sits above `allowance`'s first use at 877 yet gets the higher slot `0x2c`).
  Both builds instead pack the mission iterator at the same anchor slot `0x2c..0x38` with
  one long-lived value directly below (target: `this`, `allowance`) and one directly
  above (candidate: `this`; target: `bestB`). No source-level reorder of the guard, the
  struct declaration, or the locals moved it in round 3; round 4 adds the observation
  that the two `WhatIfBestUnit` argument-local slots (`score`/`useArmy`-bytes at
  `0x1c`/`0x1f` candidate vs `0x20`/`0x13` target) rotate the same way as the
  `{this, allowance, bestB}` triple, suggesting a single global slot-permutation offset
  rather than three independent choices.
- `MReassign` was left at 105/1973: the ~52-byte frame difference (target `0x100` vs
  candidate `0xcc`) corresponds to ~13 mid-frame slots (`0x4c`-`0x6f` region: strike/good
  counters, saved pointers, fit temporaries) whose lifetimes are visible in the skeleton
  but whose source identities cannot be pinned down honestly enough to declare new
  variables for; inventing locals with guessed roles was rejected.

### MReassign target skeleton (mapped in round 2; durable reference)

Full linear map of the target `?MReassign@TAutoGreatPower@@QAEXPAD@Z`
(`0051e510..0051ed55`, 2117 B, 664 instructions, 36 relocation sites; no EH funclets,
every call resolves to a declared vtable slot or an existing helper). Offsets in bytes:

- `0x00-0x30`: prologue `sub esp,0x100`; `this` in `ebp`; `Sort(CompareMissionPriDemandRev,
  this)` on `fieldDEC_` (vtable slot `0x68`, compare passed as the literal `0x403d23`);
  `flag=false` stored to `[esp+0x13]` after the Sort.
- `0x33-0x56`: `cur=GetSlot314()` (`+0x314`), `other=GetSlot30C()` (`+0x30c`); equal -> the
  war-leader walk, else `flag=true`.
- `0x58-0x9b`: war-leader walk with `ebx`=i (0..5, `cmp ebx,edi` for `i != id`),
  `esi`=22*i byte offset (`add esi,0x16`, `cmp esi,0x84`), `GetLeader()` called inside the
  loop, `field970[esi/2 + id*2]` compare, sets `[esp+0x13]=1`.
- `0x9f-0x135`: first pass over `fieldDEC_` (iterator at `[esp+0x24..0x30]`): `flag` ->
  `SmokeEmIfYouGotEm(GetArmyMission()==0)`, `field14_=0`, `Hold(IsMissionImpossible())`.
- `0x139-0x27f`: second pass, army side: `army=GetArmyMission()` (kept in `ebx`),
  `navy=GetNavyMission()` (`ebp`), `armyPtr` slot `[esp+0x54]`, `armyChoice`
  `[esp+0x18]=0`, `navyChoice` `[esp+0x14]=0`; `army->field10_` and
  `ProjectSatisfaction(100) < kSeparatePool[0]` gates; `lack[8]` cleared with
  `rep stosd` at `[esp+0x70]`, `AccumulateLack(lack,1)` (+0x34), x87 ratio loop
  (`fild total` once, `fild lack[k]`, `fdiv st(1)`, `fstp ratio[k]`,
  `[esp+0xac]`); `GetNonLeaderCount()+1 < GetStackingLimit()` (+0x88/+0x98);
  `PickBestLandUnitForMissionLack` (+0x74) -> `esi`; `test esi,esi` a SECOND time after
  `AcceptReenforcement(unit,1)` (+0xb4); `CanAffordMission()` (+0x64); loop back-edge is
  the bottom `ProjectSatisfaction(100)` re-test (`jne` -> `0x1c1`, exit `jmp 0x27f`);
  common fail block at `0x26c` = `IsAllOrNothingMission()` (+0x2c) ->
  `armyChoice=army; navyChoice=navy`.
- `0x27f-0x335`: navy side gates: `navy`, `field10_`, `DontEquipDueToPeace()` (vtable
  `+0x30`), `armyChoice == 0`; `field14_=1`; `foundZone=false` at `[esp+0x17]`;
  `nlack` cleared at `[esp+0x90]`; ratio loop WITHOUT division (`fild/fstp`,
  `[esp+0xcc]`).
- `0x310-0x3c0`: navy equip loop: `PickBestShipForMissionLack` (+0x70) with fit at
  `[esp+0x68]`; ship != 0 -> `AcceptReenforcement(ship,1)` (+0xb8) -> bottom
  `ProjectSatisfaction` re-test; else `GetZone18()` (+0xe8), `flag` re-read;
  `!flag` fixup block: `gManagerThing->GetResult(gp)` (global `0x75ccac`), stretch at
  `+0x28`, `count_` `+0x30` (`ja` skip), `Realloc(data_,8)` (direct `0x10164f10`),
  `Resize(1)` (direct `0x10164f10`-pair) / `data_=p; count_=2`, `fieldC_ <= 0 -> 1`;
  `zone != *(void**)data_`, `armyPtr != 0`, `SomeRatio(gp,zone) <= 0.0f` (fcomp
  `0x6febb0`) -> fail; success sets `flag=true` (`[esp+0x13]=1`), builds the second
  iterator at the REUSED `[esp+0x24]` slot, walks `fieldDEC_`: `n2=GetNavyMission()`,
  `n2 != 0`, `n2->GetZone18() != zone`, `GetArmyMission()==0` ->
  `SmokeEmIfYouGotEm(1)`, `field14_=0`.
- `0x48a-0x4a0`: navy fail path: `IsAllOrNothingMission()` -> `navyChoice=navy
  ([esp+0x14]); armyChoice=army ([esp+0x18])`; bottom `ProjectSatisfaction` re-test
  (`jne` -> `0x30f`).
- `0x4a6-0x4f8`: decision phase entry: `armyChoice != 0` -> `0x4ba`; else
  `navyChoice == 0` -> skip everything (`0x631`); the `armyStrikes` slot is
  `[esp+0x4c]`, `navyStrikes` `[esp+0x34]`; with `armyChoice != 0`:
  `armyStrikes < 2` -> straight to the increments (`0x4d8`); else
  `navyChoice == 0 || navyStrikes >= 2` -> complex (`0x4ed`), otherwise increments
  too; with `armyChoice == 0 && navyChoice != 0`: `navyStrikes >= 2` -> complex,
  otherwise increments. NOTE: this is NOT the two-goto `check_simple` shape of the
  candidate and not two separate if/else statements; the increments block is
  `if (armyChoice) armyStrikes++; if (navyChoice) navyStrikes++;` shared.
- `0x4ed-0x5c8`: complex block: `minPrio = 3` (`esi`), `anyEternal = 0` (`bl`);
  `armyChoice->field8_` (signed char at +8), `IsEternal()` (+0xd0); navy
  `field8_ <= minPrio` -> take, `or bl,IsEternal()`; `minPrio == 0` -> clear only;
  `anyEternal` -> HOLD path (`0x5c8`); free-vs-hold tests `armyGood > 4`
  (`[esp+0x50]`, `jg`) / `navyGood > 4` (`[esp+0x20]`, `jle` -> hold); free path:
  `list_.Find/RemoveAt` (direct `0x10186408`/`0x101863af` = Find/RemoveAt helpers on
  `fieldDEC_->list_` at `+4`), `Free()` (+0x1c), `armyChoice=0`; navy free only when
  `armyPtr ([esp+0x54]) == 0`; hold path increments the good counters and
  `Hold(1)` for both.
- `0x5fb-0x64d`: clear flags: `SmokeEmIfYouGotEm(0)` (+0xcc) and `field14_=0` for
  whichever choice is set; loop tail (`NextObject`/`More`).
- `0x64d-0x6xx`: phase 3 (`IsPlaceForExtraUnits` +0xd4, ship walk `field18_==gp &&
  field30_==0`, `AcceptReenforcement(ship,1)`) and phase 4 (fitness scan with
  `FitnessOf(unit,&fit)` +0xac, `s != -1000.0f` pool compare,
  `AcceptReenforcement(unit,1)`, repeat while any army mission got a unit).

The remaining 1868-byte mismatch is the accumulated codegen difference inside these
blocks (slot map: candidate `this` at `0x3c` vs target `0x24`-style layout, iterator
and choice slots shifted, x87 scheduling, register roles `this`/zero between
`ebp`/`ebx`), not missing control flow.

## Round-4 closure pass (2026-12-30) — `?CalculateDefensiveNeeds` frame / local inventory decoded

**Result: no source change survived; the module state is unchanged (28 / 31 exact outside
relocations, 3,453 / 5,944 unmasked bytes, 9 / 9 data rows exact).** The stored evidence in
`.local/evidence/modules/ucmn-{a,b}.json` still describes the current source (a fresh
canonical build of the identical source reproduces the same summary and the same
per-member scores).

`?CalculateDefensiveNeeds@TAutoGreatPower@@UAEXXZ` stays at **535 / 774 unmasked bytes
equal, first_difference 22, differing_bytes 349**. The frame / local inventory, decoded
from the target's disassembly (frame bottom = the esp after `sub esp,0x38`; the offsets
below are relative to it):

| slot | target | candidate |
|---|---|---|
| +0x00 … +0x18 | the float work area (`baseDiff` division temp, `maxD`/`maxVal2`/`maxF`/`minE`/`minA`, the `aVal` temp) | the same float area, one dword LOWER |
| +0x1c | the `CObjectIterator` slot (4 dwords: `field0_`, `list_`, `field8_`, `fieldC_`; built in place by `lea ecx,[esp+0x38]` + 4 stores) | the `CObjectIterator` slot **and one of the three int counters** |
| +0x20, +0x24, +0x28 | the three int counters (`holding`, `vulnerable`, `totalProvinces`), initialised in the order +0x20 (EDI), +0x28 (EBP), +0x24 (EBP) | the three int counters at +0x1c (EDI), +0x20 (EBP), +0x24 (EBP) — one dword lower, and one of them shares the iterator's slot |

Everything else in the function already matches: the prologue (`sub esp,0x38` + `push
ebx/ebp/esi/edi` + `xor ebp,ebp` + `xor edi,edi` — the same save set and the same zero
register), the three loops (the `field200_` loop, the `gGreatPowersCalc` walk with the
`0x760610` end compare, and the `CObjectIterator` loop), the x87 compare sequences
(`fcom` + `fnstsw ax` + `test ah,0x1` / `test ah,0x40` + the `mov eax,[esp+X]` / `mov
[esp+X],eax` merge), the `test ah,0x41` strictly-greater test, the 16-bit index compare
(`cmp WORD PTR [eax+edx*2+0x1e0],0x64`) and the `fieldDF8_` store.

**Levers swept (all reverted, none better than the banked 535/774):** the three int
counters declared in their use order (`vulnerable`, `totalProvinces`, `holding`); `int i`
declared before the counters; the `CObjectIterator` declared before the counters; the
float block declared before the counters; the `CObjectIterator` declared after the float
block; and an extra live int local before the counters. The declaration-order moves that
compile are byte-identical to the banked candidate (535/774) or move the first difference
backward (the use-order variant: 535/774 with first_difference 24 instead of 22 — a
regression by the reporting rule, reverted). The iterator-first and floats-first shapes do
not compile (the `it` redefinition / the float block's use of `field12C_` before the
first loop), so they were not measurable.

**Conclusion:** the member is parked at 535/774. The residual is the ORDER in which the
spilled int counters are given frame slots (the target keeps all three above the
iterator's slot, the candidate lets one of them share it) — the same allocator-internal
class already recorded for the callee-saved claim order, with the frame size itself
already correct. `?MBuild` (788/1,172) and `?MReassign` (105/1,973) were not touched.

## Round-9 closure pass (2026-12-30) — `?MBuild` frame / local inventory decoded

**Result: no source change survived; the module state is unchanged (28 / 31 exact outside
relocations, 3,453 / 5,944 unmasked bytes, 9 / 9 data rows exact).** The stored evidence in
`.local/evidence/modules/ucmn-{a,b}.json` still describes the current source (the drift
check — a fresh `/O2 /Ob2` compile compared with `build-a/UCountryMission.obj` ignoring the
COFF timestamp — reports **OK**).

`?MBuild@TAutoGreatPower@@QAEXPAD@Z` stays at **788 / 1,172 unmasked bytes equal,
first_difference 19, differing_bytes 487**. The frame / local inventory, decoded from the
target's disassembly (offsets relative to the frame bottom = the esp after `sub esp,0x1f8`):

- **The frame size matches exactly**: `sub esp,0x1f8` (504 bytes = 126 dwords) in both
  compilations, and the prologue is byte-identical up to the `this`-copy store:
  `push ebx; push ebp; mov ebp,ecx; xor ebx,ebx; push esi; cmp ebp,ebx; push edi`.
- **The slot map matches slot-for-slot**: the `this` copy at +0x14 (target) against +0x2c
  (candidate) — the one slot the round-4 note had already recorded as "the `this` spill
  slot (target 0x24, candidate 0x3c)" in raw `[esp+X]` terms; the float work area at
  -0x10..+0x00; the `needs[8]` array cleared at +0x0c (`mov ecx,0x8; rep stos DWORD`),
  the `unitCount[40]`/`unitBest[40]` arrays at +0x158/+0x148 (`mov ecx,0x28; rep stos
  DWORD` twice) and the `shipCount[13]`/`shipBest[13]` arrays at +0x0b8/+0x0a8; the
  address temporaries at +0x024, +0x030, +0x034, +0x040, +0x050, +0x074, +0x084, +0x0a8,
  +0x0b8, +0x148, +0x158; and the argument area above the frame.
- **The only differences are register choices for the address temporaries**: the target
  materialises `&array[i]` in EAX at +0x024/+0x040/+0x074/+0x148 and in ECX at +0x020/
  +0x014/+0x074, the candidate in EDI/EDX/EDX/ECX at the same slots — the same
  allocator-internal rotation already recorded for this member in the module's round-4
  note, together with the repair-loop index materialisation and the
  `WhatIfBestUnit` argument-init ordering.

**Levers swept this round:** none moved the count (the three characterised remainders were
already exhausted in the module's round-4 pass); the newer levers do not apply here —
MBuild's loop counters are already 32-bit (`cmp ebx,0x5`, `cmp eax,0x14`), there is no
flag stored in both arms (the `found`/`moved` flags are single stores), and the call count
matches the target's (6 calls in both compilations).

**Conclusion:** `?MBuild` stays at 788/1,172 and `?MReassign` at 105/1,973. The residual
is the callee-saved/address-temporary rotation plus the two shapes the module's round-4
note already characterised.

## Round-10 closure pass (2026-12-30) — `?MReassign` frame / local inventory decoded

**Result: no source change survived; the module state is unchanged (28 / 31 exact outside
relocations, 3,453 / 5,944 unmasked bytes, 9 / 9 data rows exact).** The drift check (a
fresh `/O2 /Ob2` compile compared with `build-a/UCountryMission.obj` ignoring the COFF
timestamp) reports **OK** at the start and at the end of the round.

`?MReassign@TAutoGreatPower@@QAEXPAD@Z` stays at **105 / 1,973 unmasked bytes equal,
first_difference 2, differing_bytes 2,009**. The frame / local inventory, decoded from the
target's disassembly:

- **The frame size differs — this member is a reconstruction job, not a rotation:**
  the target reserves `sub esp,0x100` (256 bytes = 64 dwords), the candidate
  `sub esp,0xcc` (204 bytes = 51 dwords) — the target has **13 more dwords** of
  spilled/address-taken locals.
- The prologue shows the same shape (`push ebx/ebp/esi/edi`, `mov ebp,ecx`, the
  `this` copy to a slot, the `fieldDEC_` list load, the `Sort` call with the compare
  callback and `this`), but the target **zeroes four dword slots** in its prologue
  (`mov [esp+0x58],esi`, `mov [esp+0x28],esi`, `mov [esp+0x54],esi`,
  `mov [esp+0x3c],esi` — the `esi` register holds 0), while the candidate zeroes a single
  **byte** slot (`mov BYTE PTR [esp+0x1a],bl`). The candidate's `bool flag` is therefore
  a byte in the candidate and one of four dword counters in the target, and the
  candidate keeps the persistent counters (`armyStrikes`, `navyStrikes`, `armyGood`,
  `navyGood`) in registers where the target keeps them in slots.
- The candidate's locals that are not in the target's shape are the `bool flag` (a byte)
  and the four persistent `int` counters; the target's inventory shows them as dword
  slots that are zeroed in the prologue, i.e. the original source declared them as
  wider (or spill-resident) values.
- The call count matches the target's (both compilations emit the same `Sort`, the same
  `GetSlot314`/`GetSlot30C` pair and the same virtual calls), so the difference is the
  local inventory, not the call structure.

**Conclusion:** `?MReassign` is a reconstruction task (the candidate's local inventory is
13 dwords short and its `flag` is a byte where the target has four zeroed dword slots);
closing it needs the original source's local declarations rather than a lever sweep.

## Round-11 closure pass (2026-12-30) — `?MReassign` **105 → 117 / 1,969** (the frame inventory moved the code)

**Result: the source changed and the evidence was regenerated.** The module is
**28 / 31 exact outside relocations, 3,465 / 5,940 unmasked bytes, 9 / 9 data rows exact**
(was 3,453 / 5,944). `?MReassign@TAutoGreatPower@@QAEXPAD@Z` improved from
**105 / 1,973 to 117 / 1,969** (first_difference 2, differing_bytes 1,994);
`?MBuild` is unchanged at **788 / 1,172** (first_difference 19, differing_bytes 486) and
`?CalculateDefensiveNeeds` at **535 / 774** (first_difference 22, differing_bytes 349).

**The change that was banked.** The four persistent counters (`armyStrikes`, `navyStrikes`,
`armyGood`, `navyGood`) were declared *after* the first pass, in the block that needs them;
they are now declared at the **top of the function**, initialised to 0 there:

```c
    bool flag = false;
    int armyStrikes = 0;
    int navyStrikes = 0;
    int armyGood = 0;
    int navyGood = 0;
```

This reproduces the target's prologue, which zeroes **four dword slots** with the zero
register (`mov [esp+0x58],esi`, `+0x28`, `+0x54`, `+0x3c` with `esi`=0) where the
candidate used to zero a single **byte** slot (`mov BYTE PTR [esp+0x1a],bl`) — the target's
prologue shape is now matched by the candidate's counters rather than by the flag.
Measured ladder: the byte flag alone **105**; the flag widened to an `int` **85** (a
regression — the byte flag is right); the counters moved to the top with the byte flag
**117**; the flag widened to an `int` *and* the counters moved to the top **89** (a
regression); the counters moved to the top plus the `armyChoice`/`navyChoice` pointers,
plus `cur`/`other`, plus `gp`, and the counters widened to `long` — all byte-identical to
the accepted 117 (VC5 keeps those values in registers either way).

**The frame gap that remains.** The frame is still `sub esp,0xcc` (51 dwords) against the
target's `sub esp,0x100` (64 dwords) — the candidate is **13 dwords short**. The target's
local area reaches +0x80 and beyond, the candidate's +0x70, and the target's inventory shows
more slot-resident values in the high part of the frame. The `lack[8]`/`ratio[8]` arrays of
the inner `do` loop are the largest address-taken values in the candidate and both are
already slot-resident (the `ratio` array is passed by address as `(short *)ratio`), so the
missing 13 dwords are values the candidate keeps in registers or does not have at all.

## Round-12 closure pass (2026-12-30) — the `?MReassign` body transcription: the two array pairs

**Result: no source change survived; the module state is unchanged (28 / 31 exact outside
relocations, 3,465 / 5,940 unmasked bytes, 9 / 9 data rows exact).** The drift check (a
fresh `/O2 /Ob2` compile compared with `build-a/UCountryMission.obj` ignoring the COFF
timestamp) reports **OK** at the start and at the end of the round. All decisions are
judged on the **object total** (the base is 3,465).

**What the target's body shows that the candidate does not.** The target zeroes **two**
eight-element int arrays with `rep stos DWORD` — the army block at `lea edi,[esp+0x70]`
and the navy block at `lea edi,[esp+0x90]` — and computes **two** eight-element float
arrays from them (`lea ecx,[esp+0x74]` / `lea ecx,[esp+0x94]`, indexed by
`[esp+eax*1+0x70]` and `[esp+eax*1+0xac]`). The two pairs are **32 bytes apart** in the
target, i.e. they do **not** share slots; in the candidate the same two pairs are in
disjoint scopes and VC5 reuses one slot pair for both, which is where the **13 missing
dwords** of the frame go.

**The transcription attempt (rejected on the object total).** Hoisting the army block's
`int lack[8]` / `float ratio[8]` to the mission-loop scope (so that they stay live across
the navy block and cannot share the navy pair's slots) leaves the frame at `sub esp,0xcc`
— VC5 still gives the two pairs the same slot because the army's values are dead by then —
and the object total falls **3,465 → 3,422 (−43)** with the `?MReassign` row moving
117 → 74. Reverted.

**Conclusion:** growing the frame needs the two pairs to be *simultaneously* live, which no
scope placement in the candidate achieves (the army's arrays are dead before the navy
block starts). The original source must have kept both pairs alive across the whole
mission loop — for instance by declaring them once at the loop level and re-zeroing the
army pair per iteration, which the candidate's structure (a separate `do` block per
mission) does not express.

## Round-13 closure pass (2026-12-30) — instruction-level comparison of `?MReassign`, `?CalculateDefensiveNeeds` and `?MBuild`

**Result: no source change survived; the module state is unchanged (28 / 31 exact outside
relocations, 3,465 / 5,940 unmasked bytes, 9 / 9 data rows exact).** The drift check (a
fresh `/O2 /Ob2` compile compared with `build-a/UCountryMission.obj` ignoring the COFF
timestamp) reports **OK** at the start and at the end of the round, and the module's
headers were checked for stray declarations (all `decls.h` mtimes predate the canonical
build — no header was touched). All decisions use the **object total** (base 3,465).

**Instruction-level findings (the streams are compared as instruction sequences, so
relocation noise and the target-length window cannot distort them):**

- **`?MReassign`** — the target is **664 instructions**, the candidate **651**: the candidate
  is exactly **13 instructions short**, which matches the **13 missing dwords** of the frame
  (`sub esp,0x100` vs `sub esp,0xcc`) one-for-one — the missing instructions are the
  per-slot zeroing/initialisation stores of the slots the target has and the candidate
  does not. The first divergence is the prologue: the target `sub esp,0x100 / push ebx /
  push ebp / mov ebp,ecx / push esi / push edi / xor esi,esi / mov ecx,[ebp+0xdec]` against
  the candidate `sub esp,0xcc / … / xor ebx,ebx / mov ecx,[ebp+0xdec]` — the frame size and
  the zero register both differ. The body then diverges in blocks of −13/+1/−1/+2/+10
  instructions, i.e. the candidate's body is structurally the same but **missing the 13
  stores** that correspond to the 13 missing slots.
  The reconstruction attempt (hoisting the army block's `int lack[8]` / `float ratio[8]` to
  the mission-loop scope so that the army and navy pairs cannot share slots) left the frame
  at `sub esp,0xcc` — VC5 still reuses the slots because the army's values are dead
  before the navy block starts — and the total fell **3,465 → 3,422 (−43)**. Reverted.
- **`?CalculateDefensiveNeeds`** — the target is **272 instructions**, the candidate **270**
  (2 short). The first divergence is the prologue's slot stores — the target
  `mov [esp+0x20],edi / mov [esp+0x28],ebp / mov [esp+0x24],ebp` against the candidate
  `mov [esp+0x20],ebp / mov [esp+0x1c],edi / mov [esp+0x24],ebp` — the known slot
  rotation. The float work area that follows is **instruction-for-instruction identical**
  (the same `fld / fcom / fcomi / fnstsw / test ah,0x1 / jne / fld / fstp / mov` sequence);
  only the slot *numbers* differ (the target's +0x1c/+0x2c against the candidate's
  +0x18/+0x28 — the same 4-byte rotation). The block deltas are −13/+1/−1/+2/+10, all
  consequences of that rotation.
- **`?MBuild`** — the frame and the slot map match exactly (frame `sub esp,0x1f8` = 126
  dwords); the stream comparison confirms the divergence is confined to the register
  choices for the address temporaries (the allocator-internal rotation already
  characterised).

## Round-15 closure pass (2026-12-30) — the declaration-order lever on `?CalculateDefensiveNeeds` (+1 byte banked)

**Result: the source changed (a declaration order) and the evidence was regenerated.**
The module is **28 / 31 exact outside relocations, 3,466 / 5,940 unmasked bytes, 9 / 9 data
rows exact** (was 3,465 / 5,940). `?CalculateDefensiveNeeds@TAutoGreatPower@@UAEXXZ`
improved from **535 / 774 to 536 / 774** (first_difference 22 → 24, differing_bytes
349 → 348); `?MBuild` is unchanged at **788 / 1,172** and `?MReassign` at **117 / 1,969**.

**The change that was banked.** The three int counters are declared in the order
`vulnerable`, `holding`, `totalProvinces`, with `int i;` first:

```c
    int i;
    int vulnerable = 0;
    int holding = 0;
    int totalProvinces = 0;
```

The residual of this member is a uniform **4-byte slot rotation** (the target stores the
three counters at +0x20/+0x24/+0x28, the candidate at +0x1c/+0x20/+0x24 — the frame size
`sub esp,0x38` and every other slot already match), and the slot order follows the
declaration order, so the declaration order is the lever. All seven orders were measured
(`int i;` first, then the six permutations of the three counters): **+1** for
(vulnerable, holding, totalProvinces), 0 for three orders, and −2/−5/−5 for the other three.
The winning order is banked; the others were reverted.

**Accept/reject record for the banked change (the three numbers).** Object total
**3,465 → 3,466 (+1)**; exact-member count **28 / 31 → 28 / 31** (no exact member lost);
the member's own window **535 / 774 → 536 / 774** (first_difference 22 → 24,
differing_bytes 349 → 348). The candidate body length is **unchanged** (912 bytes before and
after), so the change is length-preserving and the object total is a reliable signal for it.

**The frame gap that remains.** The three counters still sit one dword lower than the
target's, so the target has one more slot-resident value before them; the candidate's
`int i;` is register-promoted (no slot), and the frame size itself already matches
(`sub esp,0x38` in both), so the difference is the local ORDER, not the local COUNT.

**`?MReassign`** was not advanced this round: the instruction-stream comparison (13
candidate instructions short, one-for-one with the 13 missing frame dwords) is unchanged, and
the restructure that would keep both array pairs simultaneously live still leaves the frame
at `sub esp,0xcc`.

## Round-16 pass (2026-12-31): `?MReassign` frame, the array blocks and the aggregate lever (no change banked)

**Result: no source change survived; the module state is unchanged (28/31 exact outside
relocations, 3,466/5,940 unmasked bytes, 9/9 data rows exact).** The drift check reports
**OK** at the start and the end. Every variant below was measured with the full evidence
run (object total). Structure was also scored with an instruction-sequence similarity
(difflib over the normalised instruction list, raw and with `[esp+X]` offsets abstracted;
the target has 664 instructions), because the byte score of `?MReassign` is positional:
the frame-size byte at offset 2 (`sub esp,0x100` vs `0xcc`) shifts everything after it.

Target layout decoded (offsets are raw `[esp+X]` after the four pushes):
- army `lack[8]` at +0x70, navy `nlack[8]` at +0x90, army `ratio[8]` at +0xb0, navy
  `nratio[8]` at +0xd0: ascending in the order lack, nlack, ratio, nratio, 0x40 apart per
  pair.
- The `PickBest...` fit floats are at +0x6c (army) and +0x68 (navy), with NO zero store
  (they are uninitialised in the original).
- The phase-4 `FitnessOf` out-parameter is at +0xf0, directly ABOVE the arrays. The region
  +0xf0..+0x10f (8 dwords) is referenced ONLY through that base address.
- Three distinct iterator slots: +0x24, +0x3c, +0x58. Only two byte flags: `flag` at +0x13
  and `foundZone` at +0x17.

Measured (object total; `MReassign` row; similarity raw/slot-free):

| variant | total | MReassign | sim |
|---|---|---|---|
| banked source | 3,466 | 117/1969 | 279/349 |
| struct `{lack,nlack,ratio,nratio}` + `memset` per block | 3,459 | 110/1962 | 352/425 |
| four separate arrays, reverse declaration order, `memset` | 3,465 | 116/1961 | 231/381 |
| previous row + uninitialised fit floats | 3,457 | 108/1961 | 316/382 |
| struct at function scope (same as at loop scope) | — | — | 352/425 |
| struct + phase-4 `float fit[8]` | 3,458 | 109/1961 | 356/426 |

Durable findings:
- **`memset(x, 0, sizeof(x))` on the arrays reproduces the target's zeroing block
  instruction-for-instruction**: `mov ecx,8; xor eax,eax; lea edi,[..]; push 1; rep stosd;
  mov eax,[ebx]; lea ecx,[..]; push ecx; mov ecx,ebx; call [eax+34]`. The banked
  `= {0,0,...}` initialiser instead emits eight `mov [esp+X],ebx` stores.
- **The struct (aggregate) form gives the target's register roles**: `army` in `ebx`,
  `navy` in `ebp`, which the banked source and separate arrays swap. It also gives the
  ascending lack/nlack/ratio/nratio layout. But it turns the army ratio loop into a
  pointer walk (`fild [eax-0x40]; dec ecx`) where the target has the indexed form
  (`fild [esp+eax+0x70]; cmp eax,0x20`), which separate arrays reproduce. The order of
  separate arrays is NOT steered by declaration order alone: removing the fit-float
  initialisers swapped lack and nlack.
- **Scope does not move the struct**: at function scope and at the second-pass loop scope
  it gets the same slots, at the top of the frame.
- **`float fit[8]` as the phase-4 `FitnessOf` out-parameter grows the frame by exactly
  8 dwords (`0xcc` -> `0xec`) and places it directly above the arrays**, matching the
  target's 8-dword, base-address-only region at +0xf0. Not banked: it is byte-negative while
  the frame is still short, and the element type/count of `FitnessOf`'s parameter is
  inferred from the frame only.
- **The remaining 5 dwords are below the arrays.** The candidate has two iterator slots
  (+0x2c, +0x3c) where the target has three distinct ones (+0x24, +0x3c, +0x58), so the
  navy zone-scan `it2` shares a slot. The candidate also packs four extra byte flags
  (`stop`, `stopNavy` and the others at +0x11/+0x12/+0x19..+0x1b) that the target does not
  have (target bytes: +0x13 and +0x17 only). Removing the `stop`/`stopNavy` flags (the
  skeleton-faithful form) plus an unshared `it2` is the next step toward `sub esp,0x100`.
  Only when the frame matches will the byte score of this member start to reflect
  structural gains.

Probe sources kept: `/tmp/opencode/ucmn_try_{struct,sep,c3,fnstruct,fit8}.cpp`.

## Round-17 pass (2026-12-31): `?MReassign` frame closed at `sub esp,0x100`, 117 -> 172

**Result: the source changed and the evidence was regenerated.** Module: **28/31 exact
outside relocations, 3,521/5,916 unmasked bytes, 9/9 data rows exact** (was 3,466/5,940;
the compared count changed because `MReassign`'s candidate length changed).
`?MReassign` **117/1969 -> 172/1945**, first_difference **2 -> 7**, differing_bytes
**1994 -> 1942**. `CalculateDefensiveNeeds` (536/774, fd 24, db 348) and `MBuild`
(788/1172, fd 19; linked db 486 -> 487, a relocation-site effect) are unchanged. Builds a
and b are identical apart from the COFF timestamp. Input audit: 0 number arrays (was 2: the
two `{0,...}` initialiser lists are gone), 0 byte arrays, 0 inline asm, 0 hex strings,
0 markers, 0 sequences found in the reference.

**The frame is now the target's: `sub esp,0x100`, every array at its target slot**
(`lack` +0x70, `nlack` +0x90, `ratio` +0xb0, `nratio` +0xd0, phase-4 fit +0xf0, fit floats
+0x6c/+0x68). Instruction match against the 664 target instructions: 349 -> **467**
(**529** with stack offsets abstracted). The full target slot inventory, decoded this round
(raw `[esp+X]`): flag byte +0x13, `navyChoice` +0x14, `armyChoice` +0x18, `this` spill
+0x1c, `navyGood` +0x20, iterator +0x24, `navyStrikes` +0x34, the `total`/`zone` temp
+0x38, iterator +0x3c, `armyStrikes` +0x4c, `armyGood` +0x50, the `army` spill +0x54,
phase-3 iterator +0x58, fit floats, arrays, fit region; 64 dwords. The prologue zero stores
`[esp+0x58/0x28/0x54/0x3c]` are the four counters seen through two pending pushes.

The changes (each measured by frame size and instruction match; accepted together on the
evidence run):
1. **Arrays at function scope, declared `nratio, ratio, nlack, lack`** (separate locals take
   DESCENDING slots, so this gives the target's ascending lack < nlack < ratio < nratio)
   and zeroed with `memset` per block. This gives the target's `rep stosd` blocks and the
   INDEXED ratio loops (`[esp+eax+0x70]`, `cmp eax,0x20`). The aggregate (struct) gives the
   same slots and the target register roles in the second pass, but turns both ratio loops
   into pointer walks (`[eax-0x40]`, `dec ecx`): accessing `s.lack[k]` through a struct
   member is strength-reduced, so the aggregate cannot keep the indexed form. Answer to the
   round's question: **no**.
2. **Fit floats uninitialised** (`float dummy;`, `float dummy2;`), as in the target.
3. **Phase-4 `FitnessOf` out-parameter as `float fit[8]`** (8 dwords above the arrays,
   +0xf0). It is not a number array: there is no initialiser list, and the audit stays at 0.
4. **Second pass in the target's shape, no `stop`/`stopNavy` flags.** The army loop does
   `if (unit) Accept; if (unit == 0 || !CanAfford) { all-or-nothing; break; }`. The navy
   loop is `ship ? Accept : zone fix-up`; success continues the loop, failure (`flag` set or
   a failed zone check) records all-or-nothing and breaks. The zone check tests `army`
   (register `ebx` in the target). `foundZone` is written once and never read.
5. **Phase-3 iterator at function scope** (braces removed). It gets its own slot as in the
   target (+0x58), while phase 4 reuses the first/second-pass slots: 0xec -> 0xfc.
6. **`int minPrio`** (was `char`): the target's `movsx esi, byte [edi+8]` / `cmp esi,eax;
   jl`. That frees `bl` for `anyEternal`, which spills `army` to +0x54, the last dword:
   0xfc -> **0x100**.
7. War-leader walk with the hoisted `gp` for both the compare and the index, and
   `bool flag = false;` after the `Sort` call (both measured: 524 -> 529 slot-free).

**What remains in `?MReassign`** (from the instruction diff):
- **Prologue register roles:** the target has `this` in `ebp` and the zero in `esi`; the
  candidate has `this` in `ebx` and the zero in `ebp`. This is the first difference (offset 7),
  and declaration order does not move it.
- **War-leader walk:** the target keeps `i` in `ebx`, `22*i` in `esi` and reloads
  `field12C_` into `edi` in the body. Spelling both uses as `field12C_` regressed
  (529 -> 522).
- **First pass:** the target calls `SmokeEmIfYouGotEm(flag && GetArmyMission() == 0)`
  unconditionally, with `flag` in `bl`, and uses `if (IsMissionImpossible()) Hold(1);
  else Hold(0);`.
- **Zone fix-up:** the target calls `TStretch::Resize(1)` out of line (the candidate inlines
  it) and uses unsigned `ja` tests on `count_`/`fieldC_`.

Probe and stage sources: `/tmp/opencode/ucmn_r2_v{1..7}.cpp`; accepted:
`/tmp/opencode/ucmn_r2_accepted1.cpp`.

## Round-18 pass (2027-01-01): two semantics fixes banked; `?CalculateDefensiveNeeds` fully decoded; the `?MReassign` first pass and zone fix-up corrected

**Result: the source changed and the evidence was regenerated.** The module stays
**28/31 exact outside relocations, 9/9 data rows exact**, with the object total
**3,521 -> 3,518 (-3)** — the honest cost of a §5 semantics fix (below). No exact member
regressed; gaps 2/2, linked 2/31, data 288/288 unchanged; module identity digest
unchanged (`7f4d8079…`). Drift: OK at the start (source untouched by other lanes),
**OK twice at the end** against the regenerated `build-a`. Input audit re-run: 0 number
arrays, 0 byte arrays, 0 inline asm, 0 hex strings, 0 markers, 0 sequences found in the
reference. Builds: `bash build.sh ucmn-r18a|ucmn-r18b /O2 /Ob2` — `UCountryMission.obj`
a `7bcf864bed6b58867ef55aa7c99b261a371d6b4d85daa0d25b4f5f43e82fd660`,
b `62811c52c0f8e0ab6ca6a8ef145fa7dcc99edeffe98053ee5d7573f18830fc15` (COFF timestamp
only); `host.exe` a `0f131e7fbd399a51532c1e3b25626e275e9383c7fbf03e0c1881acacd70ba34f`,
b `d30000fd71ba0e0a1b07f466e3ba0d0e1920a06a8c8a8508e1c604b18bd6c92a`. Evidence
regenerated into `.local/evidence/modules/ucmn-{a,b}.json` (+public, +reports) with
`tools/module_evidence.py --pad 16`.

### THE SEMANTICS BUG (found by decoding `?CalculateDefensiveNeeds` in full)

The candidate initialized **`minE = -1.0f` and `maxVal2 = 0.0f`; the target's bytes say
`minE = 0.0f` and `maxVal2 = -1.0f`** — the two initializers were swapped in the
reconstruction. Both verdicts are CLEARED from the target's disassembly (five uses each,
all consistent; the compiler literal pool decodes `[0x6febb0]=0.0f`, `[0x6febc0]=-1.0f`):

- `minE` (target slot +0x1c): init store `fstp [esp+0x1c]` pops the x87 value loaded from
  `[0x6febb0]` = **0.0f**; its four uses are the `gCalcE[m]` `fcom`, the `== -1.0`
  (double) test, the update `fstp [esp+0x1c]`, and `corr *= [esp+0x1c]`. With 0.0f, the
  `|| minE == -1.0` clause is vestigial and `corr` collapses to 0 unless some enemy's
  `gCalcE` is negative — materially different AI behaviour from the -1.0f spelling.
- `maxVal2` (target slot +0x14): init `fstp [esp+0x14]` pops `[0x6febc0]` = **-1.0f**; its
  uses are the scaled-val compare/store, the `corr > maxVal2` compare/store, and
  `maxVal2 - baseDiff`. With -1.0f, the first loop value always wins.

The fix is byte-neutral on the member (536/774 -> 536/774, fd 24, db 348 kept; the pool
`fld` relocations are masked and the surrounding schedule did not move) and is banked on
the §5 rule alone. `?MReassign`'s two first-pass fixes (below) cost -3 object bytes;
nothing else moved.

### `?CalculateDefensiveNeeds` — full decode (272 target instructions mapped; durable facts for the next lane)

Frame map (target, raw `[esp+X]` after the four pushes; frame `sub esp,0x38`):
val +0x10; maxVal2 +0x14 (init -1.0f; the scaled-val temp shares it); **aVal/f4 SHARED at
+0x18** (aVal dies at the minA check, f4 is born at `fld [ebp]` and stored with `fst
[esp+0x18]`); minE +0x1c (init 0.0f); counters vulnerable +0x20 (EDI), holding +0x24,
totalProvinces +0x28 (reused by maxF later); minA +0x2c (init -1.0f, x87); maxD +0x30
(**initialised by `mov [esp+0x30],esi`** — the esi zero, not the pool); baseDiff division
temp +0x34; CObjectIterator +0x38..+0x44. Register roles: esi = m (indexed loads
`[esi*4+gCalcE]`, `[esi*4+gCalcF/D]`, `gCalcPresent`), **edi = gCalcA byte-walker** (the
aVal copy is `mov edx,[edi]; mov [esp+0x18],edx` — a dword copy, not fld/fstp), ebp =
gCalcB walker (`fld [ebp]`, `add ebp,4`). Pool-load order for the five inits:
0.0f, 0.0f, -1.0f, -1.0f (maxD goes the esi route) — the candidate emits (0,-1,0,0) in
the old order or (0,0,0,-1) with the target-like order; the load order follows the
declaration order but the ROUTE choice (esi vs pool vs immediate) does not follow
declaration order.

Remaining gap (349 -> 348 differing bytes is unchanged — the record stands at 536/774):
the m-loop's minE check. Target: `fld gCalcE[m]; fcom minE` (KEEP), the aVal dword copy
scheduled into the compare latency, the update stored `fstp minE` straight from the kept
x87 value. Candidate: `fcomp` (pop), a float `fld/fstp` spill of aVal, and the update
re-read with `mov edx,[edi]; mov minE,edx`. The `fcom`-keep is interlocked with the aVal
dword copy (no x87 traffic between fcom and fnstsw), and the f4/aVal slot sharing (which
removes the candidate's extra f4 slot and the whole -4 rotation below minE) follows in the
same schedule. Six spellings measured this round: volatile aVal before the check (536,
banked), plain aVal (339), volatile-cast read into plain local (339), volatile-global
`gCalcA` (339), duplicate-expression with no local (311 — this one DID reproduce the
target's register roles, edi=gCalcA walker + indexed gCalcE, but lost the
volatile-slot shape), volatile aVal after the check (303, fd 2). WALL: the exact
`fcom`-keep + dword-copy + slot-sharing schedule was not reached by any honest spelling.

### `?MReassign` — first pass and zone fix-up corrected (-3 equal bytes, instruction match 471 -> 506)

- **First pass: `SmokeEmIfYouGotEm` is UNCONDITIONAL in the target** — single call site at
  `t ec`, with `flag && GetArmyMission() == 0` fused as the argument (`test bl,bl; je
  arg0; call GetArmyMission; test eax,eax; jne arg0; mov eax,1`). The candidate's
  `if (flag) { ... }` guard SKIPPED the call when !flag — a side-effecting call the target
  makes. Fixed to `m->SmokeEmIfYouGotEm(flag && m->GetArmyMission() == 0);`.
- **First pass: the Hold is a two-call-site if/else** (`call IsMissionImpossible; test
  al,al; je -> Hold(0) site; Hold(1) site; jmp merge`), not the candidate's ternary with
  one Hold site. Fixed to `if (m->IsMissionImpossible()) m->Hold(1); else m->Hold(0);`.
- Together: equal_unmasked **172 -> 169** (fd 7, differing 1,942 -> 1,934;
  built_stripped 2,117 vs target 2,116 — the +1 length remains); instruction-sequence
  match against the 664 target instructions **471 -> 506** (slot-free 533 -> 550) — the
  body is materially closer; the byte count is positional noise from the prologue.
  (Round-3's rejection of the fused-argument form measured 105 -> 86 at the pre-round-17
  body state; under the current body it is the correct shape.)
- **Zone fix-up: `count_` and `fieldC_` are UNSIGNED in the original** — the target tests
  both with `test eax,eax; ja` (ja != jg for negative values). `TStretch::count_` and
  `TStretch::fieldC_` changed `int` -> `unsigned int` in decls.h; the candidate now emits
  the target's `mov eax,[count_]; test eax,eax; ja` shape and also its `test eax,eax`
  realloc-result test (was `cmp eax,ebx`). Semantics of `count_ <= 0` are unchanged for
  every value the fix-up can observe; CLEARED from bytes.
- **Zone fix-up: the target calls `TStretch::Resize(1)` OUT OF LINE**
  (`push 1; mov ecx,esi; call 0x…51efa0`) and materialises `&res->stretch` in esi for the
  this-pointer; the candidate still inlines Resize (a second `realloc(data_,4)` call +
  stores) and keeps res in esi with +0x2c/+0x30/+0x34 displacements. No honest source
  spelling found this round that makes VC5 5.0 /Ob2 refuse this inline while the body
  stays in this TU (the body is byte-exact and must stay a member; `#pragma auto_inline`
  stays forbidden per the mcappui ruling; declaration/definition split would remove
  member 22). The esi materialisation is an interlock of the out-of-line call (the
  this-pointer argument). WALL recorded; re-test after any future MReassign body shrink.
- **Prologue register roles stand as the first difference (offset 7)**: target
  `this -> ebp, zero -> esi`; candidate `this -> ebx, zero -> ebp`. The MBuild
  constant-first guard trick has no equivalent here (the target has no `this`-compare in
  the prologue); declaration order does not move it (rounds 11/17). WALL stands.

### `?MBuild` — untouched; no new lever

788/1172 (fd 19, db 487, built_stripped 1,295 = target 1,295) unchanged. The three
characterised remainders (this-spill slot rotation, repair-loop index shape,
WhatIfBestUnit argument-init scheduling) were re-checked against this round's decode
notes; no untried honest spelling was found, and the round's CD/MReassign findings do not
apply to them.

### Per-member state after this round (canonical evidence `ucmn-{a,b}.json`)

| member | object equal/compared | fd | differing | built_stripped vs target |
|---|---|---|---|---|
| `?CalculateDefensiveNeeds@TAutoGreatPower@@UAEXXZ` | 536/774 | 24 | 348 | 910 = 910 |
| `?MBuild@TAutoGreatPower@@QAEXPAD@Z` | 788/1172 | 19 | 487 | 1,295 = 1,295 |
| `?MReassign@TAutoGreatPower@@QAEXPAD@Z` | 169/1945 | 7 | 1,934 | 2,117 vs 2,116 (+1) |

Probe tags used (all throwaway, all wiped by the drift script): `ucmn-r18p1..p9`,
`ucmn-r18pa..pc`, drift tags `ucmn-r18-d0..d3`. Probe sources kept:
`/tmp/opencode/ucmn/probe_A.cpp` (p2 decl order), snapshots `/tmp/opencode/ucmn/snap-0`
(pre-round) and `snap-1` (post-round). Accept/reject record: CD init swap ACCEPTED
(byte-neutral, §5); decls.h unsigned TStretch fields ACCEPTED (shape- and semantics-
grounded); first-pass unconditional Smoke + if/else Hold ACCEPTED (-3 bytes, §5-mandated
call sequence + target shape); plain/volatile-cast/volatile-global/dup-expr/after-check
aVal variants REJECTED (339/339/339/311/303); probe-A init declaration order REJECTED as
neutral (536, kept the original order in the banked source); f4-before-val REJECTED
(303, fd 2, +16 length).

## File inventory

Module tree (`.local/m5/modules/ucountrymission/`):
- `src/decls.h` — private class layouts and prototypes: `TObject`/`TMission` (55-slot
  vtable), `TArmyMission`, `TNavyMission`, `TGreatPower` (200 virtual slots + fields at
  `0x12c`, `0x164`, `0x200`, `0x208`, `0x20c`, `0x324[28]`, `0x3aa`, `0xb9c`, `0xdec`,
  `0xdf0..0xdfc`), `TAutoGreatPower`, `TArmyList`/`CObjectIterator`/`TListHelper`,
  `TShip`, `TMilitaryUnit`, `TTradeObj`, `TRelationCheck`, `TInteriorMinister`,
  `TProvinceList`, `TObjectList`, `TCatalog`, `TTechNation`, `TTechMgr`,
  `TGameSomething`, `TWorldRaw`, `TStretch`/`TZoneResult`/`TManagerThing`, and the
  `GPoint`/`GRect`/`GFlag`/`GPeriod`/`GTicks`/`GZero` initializer classes
- `src/UCountryMission.cpp` — candidate definitions in target code order, the 13
  file-scope initializer objects, `kSeparatePool`, the five 4×4 `short` land-mission
  tables, the two `short` leader caches, all 17 map functions, `TStretch::Resize`, and
  the BSS globals
- `src/host.cpp` — link stand-ins for external game/MFC helpers and `main`; no candidate
  code
- `compile.sh`, `build.sh` — isolated `D:\ucmn\` staging
  (`/mnt/c/Temp/openimp2/src-d/ucmn/`), `D:\ucmn\tmp` temp, tags `ucmn-a` / `ucmn-b`,
  flags `/nologo /W3 /GX /MT /c /O2 /Ob2`, link line `nafxcw.lib winmm.lib user32.lib`
- `members.py`, `members.json` — 40 rows: 13 initializers + 18 named/helper code +
  9 data
- `build-a/`, `build-b/` — copied build output directories

Evidence:
- `.local/evidence/modules/ucmn-a.json`, `ucmn-a-public.json`,
  `ucmn-b.json`, `ucmn-b-public.json`
- `.local/evidence/modules/reports-ucmn-a/` and `reports-ucmn-b/` (40 linked reports
  each)
- `.local/evidence/input_audit_ucmn_private.json`,
  `.local/evidence/input_audit_ucmn_public.json`

## Placement and source shapes

- Target image region: four initializers at `0x51cdf0` (GPeriod, GPeriod, GTicks, GZero;
  21/21/30/11 B); 17 map entries from `?IndustrialCostToBuildShip@TGreatPower` at
  `0x51cea0` through `?ForgetSomeMissions@TAutoGreatPower` at `0x51ef80` (5 B); the
  unlisted `?Resize@TStretch@@QAEXH@Z` at `0x51efa0` (39 B); nine trailing initializers
  at `0x51efe0..0x51f14b` (13/13/23/23/30/21/21/30/13 B). `UDefenseMinister` starts at
  `0x51f160`.
- Source definitions are in target code order so local constant emission and linked
  relative layout line up. `kSeparatePool[3] = {1.0f, 1.1f, -1000.0f}` reproduces the
  target 12-byte pool at `0x6fe920`; the compiler literal pool reproduces the target
  112-byte pool at `0x6feb98` byte-for-byte. Both linked pools are raw exact at
  `0x415000` and `0x415010`.
- File-backed data: five `short kLandMissionTable0..4[4][4]` at
  `0x74b578..0x74b617`, `gCachedLeaderGP` `0x74b618`, `gCachedLeaderID` `0x74b61c`.
  Candidate BSS globals (not file-backed rows) include the initializer objects, manager
  pointers, `gIndustrialImpact`, and calculation arrays.

## Member table (40 rows: 31 code + 9 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `_$E2` | 0x0051cdf0 | 21 | code | 2 | 0x004011b0 | exact outside relocations; linked raw differs |
| 2 | `_$E5` | 0x0051ce20 | 21 | code | 2 | 0x004011e0 | exact outside relocations; linked raw differs |
| 3 | `_$E8` | 0x0051ce50 | 30 | code | 5 | 0x00401210 | exact outside relocations; linked raw differs |
| 4 | `_$E11` | 0x0051ce80 | 11 | code | 1 | 0x00401240 | exact outside relocations; linked raw differs |
| 5 | `?IndustrialCostToBuildShip@TGreatPower@@QBEMFD@Z` | 0x0051cea0 | 313 | code | 12 | 0x00401260 | exact outside relocations; linked raw differs |
| 6 | `?IndustrialCostToBuildArmyUnit@TGreatPower@@QBEMFD@Z` | 0x0051d030 | 364 | code | 13 | 0x004013f0 | exact outside relocations; linked raw differs |
| 7 | `?IndustrialImpactOfLostLabor@TGreatPower@@QBEMF@Z` | 0x0051d200 | 141 | code | 10 | 0x004015c0 | exact outside relocations; linked raw differs |
| 8 | `?KillMissions@TAutoGreatPower@@UAEXXZ` | 0x0051d2c0 | 111 | code | 4 | 0x00401680 | exact outside relocations; linked raw differs |
| 9 | `?CalculateDefensiveNeeds@TAutoGreatPower@@UAEXXZ` | 0x0051d350 | 910 | code | 34 | 0x00401710 | residual 535/774 unmasked; linked raw differs |
| 10 | `?ReassessMissions@TAutoGreatPower@@UAEXF@Z` | 0x0051d7d0 | 147 | code | 7 | 0x00401b90 | exact outside relocations; linked raw differs |
| 11 | `?MGatherLostSheep@TAutoGreatPower@@QAEXXZ` | 0x0051d8a0 | 1 | code | 0 | 0x00401c60 | exact (raw and linked) |
| 12 | `?MPlan@TAutoGreatPower@@QAEXXZ` | 0x0051d8c0 | 98 | code | 4 | 0x00401c80 | exact outside relocations; linked raw differs |
| 13 | `?MHospitalize@TAutoGreatPower@@QAEXXZ` | 0x0051d950 | 1 | code | 0 | 0x00401d10 | exact (raw and linked) |
| 14 | `?MReassess@TAutoGreatPower@@QAEXXZ` | 0x0051d970 | 145 | code | 5 | 0x00401d30 | exact outside relocations; linked raw differs |
| 15 | `?GetLandMissionNeedPercent@TGreatPower@@UAEPAFH@Z` | 0x0051da40 | 147 | code | 8 | 0x00401e00 | exact outside relocations; linked raw differs |
| 16 | `?GetUnitCategoryCount@TGreatPower@@QAEHH@Z` | 0x0051db10 | 115 | code | 5 | 0x00401ed0 | exact outside relocations; linked raw differs |
| 17 | `?MBuild@TAutoGreatPower@@QAEXPAD@Z` | 0x0051dbb0 | 1296 | code | 31 | 0x00401f70 | residual 788/1172 unmasked; linked raw differs |
| 18 | `?CompareMissionPriDemandRev@@YAFPAVTObject@@0PAX@Z` | 0x0051e210 | 156 | code | 4 | 0x004025d0 | exact outside relocations; linked raw differs |
| 19 | `?MHold@TAutoGreatPower@@QAEXPAD@Z` | 0x0051e2e0 | 440 | code | 10 | 0x004026a0 | exact outside relocations; linked raw differs |
| 20 | `?MReassign@TAutoGreatPower@@QAEXPAD@Z` | 0x0051e510 | 2117 | code | 36 | 0x004028d0 | residual 105/1973 unmasked; linked raw differs |
| 21 | `?ForgetSomeMissions@TAutoGreatPower@@UAEXXZ` | 0x0051ef80 | 5 | code | 1 | 0x00403430 | exact outside relocations; linked raw differs |
| 22 | `?Resize@TStretch@@QAEXH@Z` | 0x0051efa0 | 39 | code | 1 | 0x00403450 | exact outside relocations; linked raw differs |
| 23 | `_$E14` | 0x0051efe0 | 13 | code | 2 | 0x00403490 | exact outside relocations; linked raw differs |
| 24 | `_$E17` | 0x0051f000 | 13 | code | 2 | 0x004034b0 | exact outside relocations; linked raw differs |
| 25 | `_$E20` | 0x0051f020 | 23 | code | 4 | 0x004034d0 | exact outside relocations; linked raw differs |
| 26 | `_$E23` | 0x0051f050 | 23 | code | 4 | 0x00403500 | exact outside relocations; linked raw differs |
| 27 | `_$E26` | 0x0051f080 | 30 | code | 1 | 0x00403530 | exact outside relocations; linked raw differs |
| 28 | `_$E29` | 0x0051f0b0 | 21 | code | 2 | 0x00403560 | exact outside relocations; linked raw differs |
| 29 | `_$E32` | 0x0051f0e0 | 21 | code | 2 | 0x00403590 | exact outside relocations; linked raw differs |
| 30 | `_$E35` | 0x0051f110 | 30 | code | 5 | 0x004035c0 | exact outside relocations; linked raw differs |
| 31 | `_$E38` | 0x0051f140 | 13 | code | 1 | 0x004035f0 | exact outside relocations; linked raw differs |
| 32 | `local-constants-0` | 0x006fe920 | 12 | data | — | 0x00415000 | raw exact |
| 33 | `local-constants-1` | 0x006feb98 | 112 | data | — | 0x00415010 | raw exact |
| 34 | `?kLandMissionTable0@@3PAY03FA` | 0x0074b578 | 32 | data | — | 0x00417b70 | raw exact |
| 35 | `?kLandMissionTable1@@3PAY03FA` | 0x0074b598 | 32 | data | — | 0x00417b90 | raw exact |
| 36 | `?kLandMissionTable2@@3PAY03FA` | 0x0074b5b8 | 32 | data | — | 0x00417bb0 | raw exact |
| 37 | `?kLandMissionTable3@@3PAY03FA` | 0x0074b5d8 | 32 | data | — | 0x00417bd0 | raw exact |
| 38 | `?kLandMissionTable4@@3PAY03FA` | 0x0074b5f8 | 32 | data | — | 0x00417bf0 | raw exact |
| 39 | `?gCachedLeaderGP@@3FA` | 0x0074b618 | 2 | data | — | 0x00417c10 | raw exact |
| 40 | `?gCachedLeaderID@@3FA` | 0x0074b61c | 2 | data | — | 0x00417c14 | raw exact |

Object comparison: 28/31 exact outside relocation masks, 3,453/5,944 unmasked bytes
equal, 872 relocation bytes, 2 raw exact (`MGatherLostSheep` and `MHospitalize`, 1 B
each). Linked comparison: 2/31 raw exact at the same two 1-byte methods (2 bytes;
exact with padding 2 = 32 padded bytes at pad 16); other linked functions contain
host-dependent addresses/calls. Gaps: 2/2 compared gaps exact (32 bytes), 0 layout
differences. Data: 9/9 raw exact, 288/288 bytes.

### Residual non-exact code functions (object comparison outside relocation masks)

| symbol | target range | size | equal/compared unmasked | reloc bytes | first difference |
|---|---|---:|---:|---:|---:|
| `?CalculateDefensiveNeeds@TAutoGreatPower@@UAEXXZ` | `0051d350..0051d6de` | 910 | 535/774 | 136 | 22 |
| `?MBuild@TAutoGreatPower@@QAEXPAD@Z` | `0051dbb0..0051e0c0` | 1296 | 788/1172 | 124 | 19 |
| `?MReassign@TAutoGreatPower@@QAEXPAD@Z` | `0051e510..0051ed55` | 2117 | 105/1973 | 144 | 2 |

- `CalculateDefensiveNeeds`: frame `0x38` and register allocation now match target
  (`this` in `ebx`); the enemy-powers walk now uses the target's signed `jl` pointer
  compare and the `movsx` argument load. The remaining mismatch is the stack-slot
  rotation (target uses a shared temp slot `0x18` for the `gCalcA` spill and `f4`
  before the min variables; candidate uses `0x34` for `f4`) and the target's early
  integer `gCalcA[m]` spill/minimum/factor scheduling. Attempts included
  declaration/scope permutations, explicit numerator locals, condition reorderings,
  parenthesization, `volatile` and `this->` forms, plain-local `aVal`, `short m`, and
  `f4` declaration hoists; the best pure-C++ candidate is left at 535/774.
- `MBuild`: the struct-forced array offsets/clear order, frame `0x1f8`, unit/ship loops,
  scaling, min-need and allowance phases now largely match; the round-2 TShip layout fix
  (`field30_` at `+0x30`, rating at `+0x34`), the round-3 prologue role match
  (`0 == this` giving `this` in `ebp`, zero in `ebx`) and the pre-loop `factor = 1.0f`
  pool init raised it to 788/1172. Remaining: the `this` spill slot (target `0x24`,
  candidate `0x3c`, with `{this, allowance, bestB}` rotated), the repair-loop index
  shape (`mov ebp,4; inc ebp` with `lea edx,[ebp-4]; cmp edx,3` and a byte-offset table
  read vs the candidate's address walk), and the `WhatIfBestUnit` argument-init order.
- `MReassign`: first difference at offset 2; the 2.1 KB body's register allocation,
  control flow and exception paths still diverge beyond the outer phase structure. No
  source-shape change was retained here.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest:
  `7f4d8079a52bdbb2d3df572e114348849430dc00c28ad73fee0a66d91faa4db7`
- Object (functions): 31 functions, compared 31/31, missing 0, exact outside relocations
  28/31, raw exact 2, bytes compared 5,944, equal 3,453, relocation bytes 872.
- Linked (functions): compared 31/31, missing 0, exact 2/31, exact bytes 2, exact with
  padding 2/31 (32 padded bytes).
- Gaps: compared 2/2, exact 2/2, exact bytes 32, layout differences 0.
- Data: 9 objects, missing 0, exact 9/9, bytes compared 288, equal 288, relocation bytes 0.
  Linked data: local pools `0x00415000`/`0x00415010`; tables `0x00417b70..0x00417bf0`;
  cached shorts `0x00417c10`/`0x00417c14`.

## Two-build comparison (round 17)

Round-17 builds: tags `ucmn-r2a` / `ucmn-r2b`.
- `UCountryMission.obj`: a `f82f9bcad182f99096eb1884bdce7fc66deb26511a709b8312184b483d6226a0`,
  b `68f1dab0ea8efc7f0bce0c8496d70b172eb17b655b878e270b3b17db1acc649e` (they differ only in the COFF timestamp).
- `host.exe`: a `4c7e7feb6a8a986308fb913aee9b6e6d279fea95ae085b8297416eab34388bad`,
  b `c82653083ff064901e7b6659191e2b85b1480f22de58f4e70aae614637424d9d`.
- Module identity digest: `7f4d8079a52bdbb2d3df572e114348849430dc00c28ad73fee0a66d91faa4db7`.

## Two-build comparison (earlier rounds)

Builds were run with `/O2 /Ob2`, tags `ucmn-a` then `ucmn-b` separated by about 3
seconds, under `D:\ucmn\` staging and `D:\ucmn\tmp` temp directories. They agree
except for COFF/PE/map timestamps. Both build directories hold the same file set:
`UCountryMission.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, `cl.log`,
`cl3.log`, `link.log`.

Build `a` (`ucmn-a`):
- `UCountryMission.obj`: `7b11f83dcc91ee8c577b81fd4e0c86995667980157a15185ea8aa84a03a8ad01`
- `host.obj`: `300e840f96914bf5a0226660d8df0ac193798e0e1309573d9599017f759ab919`
- `host.exe`: `1a4eb56e128c9686710cbeba40a3fd0e086adcc8f8352a036a0e60a266ea4324`
- `host.map`: `cb12689ef1254925939aabd1ee410b143fa6d835224b13e937fc2a14aa6bdd2f`

Build `b` (`ucmn-b`):
- `UCountryMission.obj`: `917c699d1afb98d1849d9d1f40ac548ec425366bd5f8f630e7ca9dc9b72c320b`
- `host.obj`: `12951ca29890b03ba58748a18e121e56ee8f9394a2d68c38e9bab59db7807226`
- `host.exe`: `b57e670842e28dfff9cb79d11d556afe678e08a1ba29d1879945c82697ba5042`
- `host.map`: `fd0e9a19f2abf32034118d1a6fa93ccabf17496158db13d2035a55d5df4bd4d9`

## Input audit

`tools/input_audit.py` scanned the three source files (1,574 lines) against the pinned
target: 0 placeholder-marker lines, 0 inline-asm lines, 0 byte arrays, 0 hex-string
literals, 0 number/byte sequences found in the reference; 2 numeric arrays (the
land-mission tables counted by the scanner), 17 constant-return bodies and 8 empty
bodies (host/declarations stand-ins plus the two target 1-byte methods). No binary
inputs beyond the two audited shell scripts; no copied reference bytes or strings.
Private audit:
`.local/evidence/input_audit_ucmn_private.json`.

## Ledger expectation

Private module track only: no shared docs, `ledger_build.py`, `rt_inventory.py`,
`SESSION.md` or git history were modified, and no commit/push was made. Still **partial**
(three residual functions), so it should not be integrated as a complete module. Its
measured contribution is 28/31 exact code members plus 9 raw-exact data rows (288 bytes),
with `CalculateDefensiveNeeds`, `MBuild`, and `MReassign` reported as non-exact.
