# UCityViews.obj reconstruction (private module)

Status: **partial** (round 6, 2026-12-31). The ledger revision closed
`TPlaceCityDialog::StuffValues` (13/14 code members exact outside relocation
sites; object total 2,534/2,688 equal bytes, a==b, data 6 objects 57/57
unchanged). The single open member is `TEngineerDialog::StuffValues`
(854/1008 unmasked-equal, first difference 0x30, 223 differing bytes, built
length 1088 = target 1088, 337 instructions vs the target's 334). Round 6 ran
the call-target sweep (clean, 8/8, 0 findings) and the semantic audit (no
semantic divergence — see below), then swept the volatile-lvalue/reference/
lifetime seed levers; none moved the rotation. The source is unchanged from
the ledger state and the shipped artifacts were re-verified by drift checks
(fresh builds differ from `build-a` only in the COFF timestamp bytes 4–5).

## Members

| # | Kind | Name | Entry | Size | Result |
|---|------|------|-------|------|--------|
| 1 | code | `?CreateObject@TEngineerDialog@@SGPAVCObject@@XZ` | 0x004eed50 | 83 | exact outside relocs |
| 2 | code | `?GetRuntimeClass@TEngineerDialog@@UBEPAUCRuntimeClass@@XZ` | 0x004eedd0 | 6 | exact outside relocs |
| 3 | code | `??0TEngineerDialog@@QAE@XZ` | 0x004eedf0 | 18 | exact outside relocs |
| 4 | code | `??_GTEngineerDialog@@UAEPAXI@Z` | 0x004eee20 | 30 | exact outside relocs |
| 5 | code | `??1TEngineerDialog@@UAE@XZ` | 0x004eee50 | 5 | exact outside relocs |
| 6 | code | `?StuffValues@TEngineerDialog@@UAEXF@Z` | 0x004eee70 | 1088 | approximate |
| 7 | code | `?IsThereAughtToBuildAtAll@TEngineerDialog@@SA_NH@Z` | 0x004ef3c0 | 366 | exact outside relocs |
| 8 | code | `?FortUpgradeLevel@TEngineerDialog@@KAHH@Z` | 0x004ef590 | 145 | exact outside relocs |
| 9 | code | `?CreateObject@TPlaceCityDialog@@SGPAVCObject@@XZ` | 0x004ef660 | 83 | exact outside relocs |
| 10 | code | `?GetRuntimeClass@TPlaceCityDialog@@UBEPAUCRuntimeClass@@XZ` | 0x004ef6e0 | 6 | exact outside relocs |
| 11 | code | `??0TPlaceCityDialog@@QAE@XZ` | 0x004ef700 | 18 | exact outside relocs |
| 12 | code | `??_GTPlaceCityDialog@@UAEPAXI@Z` | 0x004ef730 | 30 | exact outside relocs |
| 13 | code | `??1TPlaceCityDialog@@UAE@XZ` | 0x004ef760 | 5 | exact outside relocs |
| 14 | code | `?StuffValues@TPlaceCityDialog@@UAEXF@Z` | 0x004ef780 | 1189 | approximate |
| 15 | data | `?classTEngineerDialog@TEngineerDialog@@2UCRuntimeClass@@B` | 0x006fb260 | 24 | exact outside relocs (12/12 unmasked; 12 reloc bytes) |
| 16 | data | `?classTPlaceCityDialog@TPlaceCityDialog@@2UCRuntimeClass@@B` | 0x006fb278 | 24 | exact outside relocs (12/12 unmasked; 12 reloc bytes) |
| 17 | data | `??_7TEngineerDialog@@6B@` | 0x006fb2c0 | 468 | all 468 bytes relocation-covered |
| 18 | data | `??_7TPlaceCityDialog@@6B@` | 0x006fb4f8 | 468 | all 468 bytes relocation-covered |
| 19 | data | `??_C@_0BB@EMPJ@TPlaceCityDialog?$AA@` | 0x0074a8a4 | 17 | raw exact 17/17 |
| 20 | data | `??_C@_0BA@JBKH@TEngineerDialog?$AA@` | 0x0074a8b8 | 16 | raw exact 16/16 |

`members.py` generates `members.json` (14 code + 6 data rows); the alias
`??_E...` COMDAT symbols share entries with `??_G...` and canonical
`??_G` rows are listed, with separate `??1` rows.

## Evidence (build a; build b identical counts)

- Object (functions): compared 14, missing 0, exact outside relocations
  **12/14**, raw exact 0, bytes compared 2688, bytes equal **1677**,
  relocation bytes 384.
- Linked (functions): compared 14, missing 0, exact 0/14, exact bytes 0
  (every code member contains at least one link-dependent relocation site).
- Data: objects 6, missing 0, bytes compared 57, bytes equal 57, raw exact
  2 (the strings), exact outside relocations 4 (class records + strings);
  the two 468-byte vtables have all 468 bytes masked as relocations.
- Gaps: compared 0, layout differences 0.
- Unresolved object mismatches:
  - `?StuffValues@TEngineerDialog@@UAEXF@Z`: 850/1008 unmasked bytes equal,
    20 relocations, first difference offset 0x30 (unchanged from round 1;
    all divergences are register/addrmode colours, see findings below).
  - `?StuffValues@TPlaceCityDialog@@UAEXF@Z`: **219/1069** unmasked bytes
    equal (round 1: 161, round 2: 216), 30 relocations, first difference
    offset 0x03. The dead 75-byte special-check loop is retained at the
    exact target offset 0x7f, slot `[esp+0x18]`, countdown latch
    (`mov edx,0x1c` / `dec edx; jne`), pointer walk `add ecx,2`,
    `cmp word [ecx],bx`, and the target's register colours. Remaining
    loop-1 delta: the store chain is materialized
    (`xor ecx,ecx; jmp; mov ecx,1; mov [esp+0x18],ecx`) instead of the
    target's per-branch inline stores
    (`cmp eax,0x1b; mov [esp+0x18],ebx; jne; mov dword [esp+0x18],1`),
    same 13-byte length, different bytes. Tail deltas: the countdown-loop
    latch compares `cmp ebp,ebx; jl` against `total` widened into `ebx`
    (`movsx ebx,ax`) instead of the target's spilled countdown copy
    (`mov eax,[esp+0x14]; inc ebp; dec eax; mov [esp+0x14],eax; jne` with
    `total` kept 16-bit in `bx`).

### Findings from the round-6 pass (tags ucv-e1..e5 + ucv-y-drift, transient only)

- **Call-target sweep (mechanical audit): CLEAN.** `tools/call_targets.py` on
  `?StuffValues@TEngineerDialog@@UAEXF@Z`: candidate 8 calls = target 8 calls,
  **0 findings**, all eight call offsets identical
  (`FrogSetTextStyle`, `FrogInstallText`, `GetNeighborTileIDArray`,
  `GetPlayerCountry` ×3, `GuideLevel`, `Portable`). No missing callee, no
  stub-path divergence — the declaration/definition-split lever is not needed.
- **Semantic audit (target vs candidate): NO SEMANTIC DIVERGENCE.**
  - accumulators: `stats[28]` cleared to 0 on both sides (rep stosd, 14 dwords,
    EAX=0 fill) — CLEARED;
  - loop trip counts/starts: i1 0..6, j 11..19, i2 0..6 on both sides — CLEARED;
  - branch conditions/polarity: `id == -1`, `field15 == 0`, the own/player
    compare, `statIndex != -1`, `field5c != id`, the `v <= 0 ? 0 : v - arrB`
    split, and the i2 `stats[21]++` disjunction all match the target's
    compares byte-for-byte in the aligned regions — CLEARED;
  - operand widths/stores: word stats adds, byte arrA/arrB loads with
    signed-char views, the dword EH-state stores — CLEARED;
  - side-effect order: verified by the call sweep — CLEARED;
  - early exits: none on either side — CLEARED;
  - the counter's seed VALUE is 0 on both sides (the target copies the
    known-zero EAX, the candidate materialises a fresh 0) — semantically
    identical; the 223 differing bytes are the register rotation only.
  ⇒ the byte proxy is not hiding a semantic guess; the open member's residual
  is codegen colour.
- Retention/seed levers measured this round (all byte-identical to the ledger
  build, i.e. folded or normalised, and reverted): the reference-alias trick
  on the seed and the clear (`int fillZero; int &rf = fillZero;` with
  `stats[zi] = (short)rf;` and `short i1 = (short)rf;` — `ucv-e1`, 854); the
  clear's store through `short &rs = stats[zi];` (`ucv-e2`, 854); the counter
  hoisted to function scope for a wider lifetime (`ucv-e3`, 854); a do-while
  clear (`ucv-e4`, 854). The `int i1` + `(short)`-use near-miss re-measured on
  the current source (`ucv-e5`): **503/1008** — regression, reverted.
- Conclusion: the counter's seed is decided by VC5's allocator after all
  source-level seed shapes are folded; no spelling tried in rounds 5–6 keeps
  the fill as a general temporary that the seed can copy. The 854 state
  (source unchanged from the ledger) remains the best.

### Findings from the round-5 pass (tags ucv-z1..ucv-z9, transient only)

All variants below were measured on the whole module and reverted; the source
is byte-identical to the ledger state (`ucityviews.cpp` sha256
`6c5e298af31d323b5413ef85dcbfe261538bf06e3c0c6c027492fe9f29cc1554`).

- The open member's residual is the documented 3-cycle: target
  (`i1`=EAX seeded from the clear's `xor eax,eax` via `mov [esp+0x14],eax`,
  index copy `movsx ecx,ax`, row base `mov edx,[ebp+0x10]`), candidate
  (`i1`=ECX via a fresh `xor ecx,ecx`, index copy `movsx edx,cx`, row base
  `mov eax,[ebp+0x10]`). Everything after it (the folded
  `sub dl,[eax+0x21]`, `lea ecx` vs `lea edx` for the region index, the
  inner-loop address forms, the counter reload `mov eax/ecx,[esp+0x14]`)
  follows from that one rotation.
- Variants that did NOT move the rotation (identical object bytes to the
  ledger build): `short zi` as the clear's counter (`ucv-z2`, 854); a named
  `int zero` seeding both the clear and the counter (`ucv-z3`, 854 — VC5
  folds the named zero away); the clear's counter sharing the `i1` variable
  (`ucv-z4`, 854 — the two zeros are not CSE'd); a pointer-walk clear
  (`ucv-z5`, 854); `short i1 = 0;` as a separate statement before
  `for (; i1 < 7; i1++)` (`ucv-z7`, 854). In every case VC5 still emits a
  fresh `xor ecx,ecx` for the counter's seed instead of copying the clear's
  zero out of EAX, so the counter never becomes the EAX temp.
- Variants that regressed and were reverted: `short stats[28] = {0};`
  (`ucv-z1`, 472 — the aggregate initialiser expands to 13 dwords plus a
  separate word store, +16 bytes, length-changed); the file-local
  `__inline MapRow *EngineerRows()` accessor on the current source
  (`ucv-z6`, 564, +16 bytes) — the call boundaries change the CSE regions of
  every rows access.
- Conclusion for the next round: the rotation is decided by the allocator's
  choice for the counter's seed quad, not by the source-level zero. It is
  reached only when the counter's seed is the SAME quad as the `rep stosd`
  fill; every attempt to make the two zeros share a value number (named
  variable, shared counter, pointer-walk clear) is folded away by VC5
  before the allocator runs. A shape that keeps the fill as a general
  temporary (so the counter's seed can copy it out of EAX) is still
  missing.

### Findings from the round-4 pass (tags ucv-y1..y8, transient only)

- The UOcean exit-block/goto lever does NOT transfer to this loop: the
  goto-as-continue form (`if (resources[si] == 0) goto inc;` — `ucv-y1`)
  is still eliminated (161); the literal uninitialized-local + `if (count
  == 0) goto placed` exit + constant `special = 0` store in the exit block
  (`ucv-y2`, 142) collapses the loop to a bare `mov eax,0x1c; dec eax;
  jne` countdown with both stores removed — the target's loop has no
  early-exit branch and no post-loop store, so the UOcean shape cannot
  match its bytes even if it retained.
- A multi-`return` IsSpecialIdx helper (one `return` per constant, so a
  volatile target gets per-return stores instead of a materialized chain,
  `ucv-y3`-`y6`) also LOSES the retention: the per-return volatile stores
  are individually eliminated (140-161). The chain-form helper's retention
  is specific to its single-assignment expansion.
- Engineer: the named-intermediate/ordering sweep regressed — hoisting
  `int region = gWorld->data.hdr.rows[id].field16;` ahead of the `field5c`
  check (`ucv-y7`, 509), the loop-local `MapRow *rows` (round 2, 472),
  `stats[28] = {0}` (round 2, 468), the `EngineerRows()` accessor
  (round 3, 560) — all reverted; the 850 state's colouring tolerates no
  source change tried so far.

### Findings from the round-3 pass (tags ucv-w1..w8, transient only)

- **Volatile-qualified lvalues ARE respected by VC5** when written as a
  `volatile int &vs = special;` reference alias (round 2's pointer-helper
  form folded, but the reference does not): the dead loop is retained with
  the plain non-volatile `int special` (`ucv-w1`, 193/1069) and per-branch
  if/else stores land per-branch (not materialized). Aliasing `xpos`
  instead (`ucv-w2`) also works but moves the packed slot to `[esp+0x10]`
  (early first use) vs the target's `[esp+0x18]` — rejected.
- The per-branch if/else arrangement under the volatile alias reproduces
  the target's exact loop colours but arranges the stores as
  `jne → 0-block` after a `jmp`-joined `1-block` (+1 byte) — the target's
  inline-false-store arrangement remains the assignment-expansion of a
  non-volatile target, which DCE then kills. The materialized
  direct-assignment form (`volatile int special; special =
  IsSpecialIdx(si);`) stays the count champion: **216 → 219 with the
  countdown-condition shapes applied**.
- Forward moves shipped in round 3: `if (res2122)` / `if (res20)` (`test
  cx,cx; je` / `cmp word [esp+0x18],0; je`) and `k % 2 == 1`
  (`cmp ax,1; jne`) — the recorded round-1 shapes, now applied on top of
  the retained loop (216 → 219). `loc.y = (short)xpos` confirmed shipped
  (round 2). `res2122 = resources[22] + resources[21]` operand swap is
  count-neutral (VC5 normalizes the add; kept).
- The countdown-copy latch (`mov eax,[esp+0x14]; inc ebp; dec eax; ...
  jne`) was NOT reproduced by the `while (k < total) { ...; k++; }` form
  (`ucv-w6`, count-neutral); the target keeps `total` 16-bit in `bx`
  (`test bx,bx` pre-check, `movsx edx,bx` into the copy) while the
  candidate widens it (`movsx ebx,ax`, direct `cmp ebp,ebx; jl`).
- Engineer accessor experiment (`ucv-w7`): a file-local
  `__inline MapRow *EngineerRows() { return gWorld->data.hdr.rows; }` used
  per statement pins the `rows` load before `movsx id` as hoped but
  regressed overall (560/1008) — the call boundaries change CSE regions
  elsewhere. Reverted; the engineer remains at the 850 state.

### Findings from the round-2 pass (tags ucv-u1..u11, transient only)

- Two-helper split (`ucv-u1`): an `int`-returning `IsSpecialIdx` for the
  scan loop and a separate `bool`-returning `IsSpecialRes` for the
  placement loop make the placement set-block
  (`xor eax,eax; jmp; mov eax,1; test al,al; jne`) byte-exact; one helper
  cannot produce both shapes (int helper folds the placement test to direct
  branches; bool helper inserts `setne` for int targets). This is now the
  shipped shape and is required for any further place-city work.
- Dead-loop retention, honest attempts: address-taken via an unused
  `int *specialp = &special;` (`ucv-u2`) folds away and the loop is still
  eliminated; a store through an inlined pointer-to-volatile helper
  (`ucv-u3`, `SetSpecial(&special, si)`) also folds — VC5 resolves the
  local pointer, drops the volatile semantics and eliminates the loop.
- Retention that worked (`ucv-u4`/`u5`): `volatile int special;` with a
  DIRECT assignment `special = IsSpecialIdx(si);` and the source-level
  countdown `int si = 0; int count = 28; do { ...; si++; } while
  (--count != 0);` — the loop is retained at the target's exact offset
  0x7f and slot, with the countdown counter in a register (do-while form;
  the `for (si != 28)` form keeps a forward `cmp eax,0x1c/jne` latch
  instead, `ucv-u4` 171; an explicit `for (count...)` forward form folds
  back to `si < 28`, `ucv-t10`). The plain `for (si < 28)` form emits the
  same retained loop without the countdown copy.
- Chain form vs colours deadlock (`ucv-u5` vs `u6`/`u7`): the direct
  volatile assignment materializes the chain (13 bytes, count 216) and
  colours the walker/countdown `edx`/`edi`; the explicit
  `if (IsSpecialIdx(si)) special = 1; else special = 0;` per-branch form
  reproduces the target's exact loop colours (`lea ecx`, walker `ecx`,
  countdown `edx`, `cmp word [ecx],bx`) but arranges the stores as two
  blocks (`jne` to a 0-block after a `jmp`-joined 1-block, +1 byte,
  count 193). The target's inline-false-store arrangement is the
  assignment-expansion of a NON-volatile target, which VC5 then eliminates;
  ternary (`? 1 : 0`) regresses further (`ucv-u8` 83). Shipped: the u5
  form (216).
- `loc.y = (short)xpos;` adopted (`ucv-u4`): the target reads the packed
  `[esp+0x18]` slot with `movsx word`, confirming the short cast.
- Engineer experiments all regressed and were reverted: `short stats[28] =
  {0};` init fusion (468/1008), `MapRow *rows = gWorld->data.hdr.rows;`
  loop-local hoist (472/1008) — the target reloads `rows` per statement
  (`mov edx,[ebp+0x10]`) and interleaves it with the `movsx id`, which no
  tried source shape produces together with the 850-state colours. The
  `(short)` index casts remain load-bearing.

### Round-1 findings (tags ucv-t1..t11; still current)

- `TPlaceCityDialog::StuffValues`: the target retains a 75-byte
  special-check loop after `CalculateCityResources`
  (`xor eax,eax; lea ecx,[esp+0x50]; mov edx,0x1c; cmp word [ecx],bx; je;
  `cmp eax,k; je` x8; per-branch dword stores to `[esp+0x18]`; latch
  `inc eax; add ecx,2; dec edx; jne`) whose result is never read (slot
  `[esp+0x18]` is reused by `xpos` and later `res20`). Candidate compiles
  eliminate it as a dead store; confirmed `ucv-t2/t3/t7/t8`.
  - `volatile int special;` RETAINS the loop at the right offset and slot
    (`ucv-t9`, store `mov dword [esp+0x18],ecx`; `=100` still lands at
    `[esp+0x18]` offset 0x1c8, +5 after the target's 0x1bb; 1200 vs 1189
    bytes, 69/1069 equal). Not shipped: volatile is not the original
    qualifier, and the +11-byte shift (materialized chain form, forward
    latch `cmp eax,0x1c/jl` vs the target's countdown, four `push 0`
    immediates where the target reuses the zeroed `ebx`) breaks positional
    equality for the whole tail (69 < 161).
  - With `xpos = 100` moved before the loop (`ucv-t5/t6`) the loop is also
    retained (the stores then reach the placement-loop reads), but the
    `=100` store is emitted before the loop (+8 positional shift; 105/1069).
  - The target's per-branch store chain needs the `int`-returning helper
    (`ucv-t6/t10`: exact chain shape `cmp eax,0x1b; mov [esp+0x18],ebx;
    jne; mov dword [esp+0x18],1`), while the placement loop's
    set-block form (`xor eax,eax; jmp; mov eax,1; test al,al; jne`) needs a
    `bool`-returning helper (`ucv-t4`, byte-exact there). One helper cannot
    produce both; the shipped source keeps the single `int` helper.
  - The placement loop's `bool sp = IsSpecial(pi)` with an `int` helper
    inserts a `setne` conversion (ucv-t1); with the `bool` helper it is
    byte-exact (ucv-t4). Shipped state keeps the original direct-branch
    form.
  - Countdown loop: the target's `if (res20)`/`if (res2122)` tests are
    `je` forms (`test cx,cx; je`), the candidate's `> 0` gave `jle`; `k % 2`
    needs `cmp ax,1/jne` (`k % 2 == 1` shape) and the latch is a countdown
    copy (`mov eax,[esp+0x14]; inc ebp; dec eax; mov [esp+0x14],eax; jne`)
    with `total` kept in `ebx` for the later `Format`, not `cmp ebp,ebx`.
    All three shapes are recorded; none are in the shipped source (they were
    only reached together with the unretained loop).
  - The countdown setup matches already: `res20` at `[esp+0x18]` reads
    `cmp word` and decrements `dec dword`; `res2122` enregisters in `cx`;
    `shown` in `edi` with the two `shown++` tail-merged.

- `TEngineerDialog::StuffValues`: the `(short)` index casts on
  `regions[...].arrA/arrB` in the `j` loop are load-bearing for byte counts:
  removing them (`ucv-t1`) removes the per-iteration `movsx` and lets VC5
  fold `gWorld+212*region` into one pointer with the loop walker in a
  different register, shortening the block and shifting every following jump
  displacement (505/1008, worse than the 850 baseline; reverted). The
  target's loop uses no `movsx`, keeps `212*region` in `edx`, `gWorld` in
  `ebp` and the `stats` walker in `edi`, and computes the address with two
  `lea`s per iteration; no pure-C++ shape tried reproduced that factoring
  together with the surrounding register colours.
- Also confirmed unchanged: the `stats[28]` zero loop emits the same
  `rep stosd` in both; `i1`'s spill slot `[esp+0x14]`, `neighbors` at
  `[esp+0x28]`, `stats` at `[esp+0x34]`, `own` at `[esp+0x13]` and the whole
  frame match; all divergences are register colours or encodings of the same
  operations.

## Builds and hashes

Both rebuilt with VC 5.0 SP3 (`/O2 /Ob2`), canonical tags `ucv-a` and `ucv-b`
4 s apart, in parallel-isolated `D:\ucv` (`/mnt/c/Temp/openimp2/src-d/ucv`)
scratch with `D:\ucv\tmp`; copied to `build-a/` and `build-b/`:

| Artifact | SHA-256 |
|----------|---------|
| build-a/UCityViews.obj | `e59e30306226afc126b515e2738c57ecc803be019385856102fecb65aa460b07` |
| build-b/UCityViews.obj | `e60dcea1e5a25d016057beafe903180fa5b5b785e313b06e5992c9869e34f714` |
| build-a/host.exe | `2ea5db9fd8d991c04d08055d21cb83b3cde52924af7a1a54deb48d7f427f5869` |
| build-b/host.exe | `a320c26aa726122155e8d57fbde7df76402968906f84108ecff201cdef431187` |

`build-a` vs `build-b` differ only at the COFF timestamp byte (offset 4) of
`UCityViews.obj`/`host.obj` and the PE timestamp field (offset 184) of
`host.exe`; all other bytes are identical. Both link cleanly with `nafxcw.lib`,
`winmm.lib`, `user32.lib`.

## Round: the two `StuffValues` members re-measured (frame/local inventories + stream comparison)

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/ucityviews UCityViews.obj` → **OK** (the source on disk compiles to the canonical `build-a/UCityViews.obj`, ignoring the 4-byte COFF timestamp) — no repair needed.
- **Stale-evidence check**: a fresh `tools/module_evidence.py` run reproduces the stored summary **exactly** (object 2688 compared / 2402 equal / 14 compared / 12 exact / 0 missing; data 57/57 equal / 6 objects / 4 exact) ⇒ the stored `ucityviews-*` evidence is **consistent**, not stale.
- Header sweep: `src/host.cpp` has no inline definitions; `src/decls.h`'s inline hits are the module's own.

### Non-exact members
| member | eq / compared | first divergence | differing bytes |
|---|---|---|---|
| `?StuffValues@TEngineerDialog@@UAEXF@Z` | 850 / 1008 | 110 | 158 |
| `?StuffValues@TPlaceCityDialog@@UAEXF@Z` | 941 / 1069 | ~706 (the modulo loop) | 128 |

### Frame / local inventory — `?StuffValues@TPlaceCityDialog` (target 0x4ef780, 1189 B, 358 instructions)
| item | target value | where |
|---|---|---|
| SEH prologue | `push -1; push handler(0x6d6add); mov eax,fs:0; push eax; mov fs:0,esp` | 0x4ef780-0x4ef794 |
| frame | **`sub esp,0x78`** (120 B) + `push ebx; push ebp; push esi; mov esi,ecx; push edi` ⇒ 0x88 total | 0x4ef795-0x4ef79d |
| local A | the **CStr255** at `[esp+0x24]` (`lea ecx,[esp+0x24]`) | 0x4ef79e |
| local B | a **short copy** of the loop counter at `[esp+0x14]` (`movsx edx,bx; mov [esp+0x14],edx`) | 0x4efa4e-0x4efa53 |
| local C | a **dword** at `[esp+0x18]` (`mov DWORD PTR [esp+0x18],eax`, read as `cmp WORD PTR [esp+0x18],0x0`) | 0x4efa42, 0x4efa73 |
| locals D/E/F | the loop bound and totals at `[esp+0x78]`, `[esp+0x7a]`, `[esp+0x7c]` (three dwords at the frame top) | 0x4efa32-0x4efa3a |
| compare widths | **16-bit** `cmp ax,0x1`; `test bx,bx` (a zero test, not a compare against a bound register); 16-bit `cmp WORD PTR [esp+0x18],0x0` | 0x4efa65, 0x4efa49, 0x4efa73 |
| the modulo | the signed expansion `cdq; xor eax,edx; sub eax,edx; and eax,0x1; xor eax,edx; sub eax,edx` — a **signed** `% 2` on the short copy | 0x4efa59-0x4efa63 |

### Frame / local inventory — `?StuffValues@TEngineerDialog` (target 0x4eee70, 1088 B)
| item | target value | where |
|---|---|---|
| prologue | **no SEH frame**: `sub esp,0x5c` + `push ebx; push ebp; push esi; push edi` ⇒ 0x6c total | 0x4eee70-0x4eee76 |
| the zero-fill | `mov ecx,0xe; xor eax,eax; lea edi,[esp+0x34]; rep stosd` — 14 dwords (56 B) at `[esp+0x34]` | 0x4ef073-0x4ef07e |
| the zeroed local | `mov DWORD PTR [esp+0x14],eax` — a **named dword** zeroed from the same register that feeds the compare | 0x4ef080 |
| the compare | **16-bit** `cmp ax,0x6` (the candidate uses `cmp cx,6` — a register difference) | 0x4ef084 |
| the array read | `mov di,WORD PTR [esp+ecx*2+0x28]` — a **word** read from the stats array | 0x4ef093 |

### Instruction-stream comparison (`hunt_streams.py`)
| member | target | candidate | first real divergence | fixed distance? |
|---|---|---|---|---|
| `TPlaceCityDialog::StuffValues` | 358 instructions (1189 B) | 359 (1189 B) | after the prologue (only the handler relocation differs) the streams match until the modulo loop at ~706, where the target's `test bx,bx` / `movsx edx,bx` / `xor ebp,ebp` / `mov [esp+0x14],edx` become the candidate's `cmp bx,di` / `mov ebp,eax` / `mov [edi+0x41c2],edx` | **no** — the later clusters carry the same shape difference |
| `TEngineerDialog::StuffValues` | — | — | the same shape at 528 (`mov [esp+0x14],eax` vs `xor ecx,ecx`; `cmp ax,6` vs `cmp cx,6`) | — |

**Levers measured this round (all measured by object total + exact count + the member's own window):**
| lever | result | verdict |
|---|---|---|
| **named short intermediate** for the modulo (`short kk = k; if (kk % 2 == 1)`) | total 2402, exact 12, member rows unchanged (941 / 850) | inert — VC5 folds the copy away (the original `k` is still used by the increment), so the copy never survives |
| **memset instead of the explicit zeroing loop** (both members) | total 2402, exact 12, rows unchanged | inert — VC5 already lowers the zero-fill loop to `rep stosd` ✓ (the target's form) |
The measured difference is therefore **not** the zero-fill but the **width/provenance** of the loop's bound test: the target keeps a **named dword** (zeroed into `[esp+0x14]`) and compares it **16-bit** (`cmp ax,6`), while the candidate zeroes a register (`xor ecx,ecx`) and compares `cx` — the named-intermediate + width combination is the next probe ✓.

## Round 2: the named-dword / 16-bit bound lever probed in both members

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/ucityviews UCityViews.obj` → **OK** (the source on disk compiles to the canonical `build-a/UCityViews.obj`, ignoring the 4-byte COFF timestamp) — no repair needed; the header sweep found no stray inline declarations (`src/host.cpp` has none).
- **Stale-evidence check**: a fresh `tools/module_evidence.py` run reproduces the stored summary **exactly** (object 2688 compared / 2402 equal / 14 compared / 12 exact / 0 missing; data 57/57) ⇒ the stored `ucityviews-*` evidence is **consistent**, not stale ✓.
- A source snapshot was taken before every edit this round ✓.

### The lever, measured per member
The target's `TEngineerDialog::StuffValues` keeps a **named dword** zeroed into a frame slot and compares it **16-bit**:
```
target   89442414 663d0600 7506 8b7c2470 eb08      mov [esp+0x14],eax ; cmp ax,6 ; jne ; mov edi,[esp+0x70] ; jmp
candidate 33c9 894c2414 6683f906 7506 8b7c2470 eb08  xor ecx,ecx ; mov [esp+0x14],ecx ; cmp cx,6 ; jne ; mov edi,[esp+0x70] ; jmp
```
The two streams are otherwise **identical** — the difference is only *which register* holds the zeroed dword and the compare's **width** (cx/32-bit vs ax/16-bit). Probes measured:

| lever | object total | exact count | engineer row | place-city row | verdict |
|---|---|---|---|---|---|
| baseline | 2402 | 12 | 850 | 941 | — |
| `(i1 == (short)6)` / `(i2 == (short)6)` — short-vs-short compare | 2402 | 12 | 850 | 941 | **byte-neutral** — VC5 folds the cast back to an int and still widens the compare |
| `(i1 == (short)6)` only | 2402 | 12 | 850 | 941 | byte-neutral |
| (round 1) named short intermediate for the modulo | 2402 | 12 | 850 | 941 | inert — the copy is folded away while the original counter is still used by the increment |
| (round 1) memset instead of the explicit zero-fill loop | 2402 | 12 | 850 | 941 | inert — VC5 already lowers the loop to `rep stosd`, the target's own form |

**Finding**: with the zero-fill, the array index and the branch structure already matching byte-for-byte, what remains in the engineer member is the **register choice and the compare width** of one zeroed dword — an allocator decision that no semantics-preserving source spelling moved (two spellings tried). The candidate's `xor ecx,ecx` vs the target's `xor eax,eax` is the same class as the UCityDialogs naming family: the *shape* is right, the *register* is not.

### The single-exit `result` form — does it apply here?
**No.** The target's engineer prologue has **no SEH frame** (`sub esp,0x5c` + four register pushes) and its `xor eax,eax` appears at offset 0x208 — deep inside the function, as the **zero-fill** operand (`rep stosd`), not as a result initialisation before the first branch. The place-city member's `xor` occurrences are likewise inside the modulo expansion (`cdq; xor eax,edx; sub eax,edx; and eax,1; …`) — the signed-modulo idiom, not a result slot. So the "single-exit result with `xor` before the first branch" recipe **does not apply** to either member ✓.

### Frame / local inventories (round-1 work, extended here)
`?StuffValues@TPlaceCityDialog` (target 0x4ef780, 1189 B, 358 instructions): SEH prologue `push -1; push handler(0x6d6add); mov eax,fs:0; push eax; mov fs:0,esp` ✓; frame **`sub esp,0x78`** + `push ebx/ebp/esi` (+`mov esi,ecx`) + `push edi` ⇒ 0x88 ✓; locals: the **CStr255** at `[esp+0x24]` ✓, the **short copy** of the counter at `[esp+0x14]` (`movsx edx,bx; mov [esp+0x14],edx`) ✓, a **dword** at `[esp+0x18]` (read as a word) ✓, and the three loop-bound dwords at `[esp+0x78]/[0x7a]/[0x7c]` ✓; compare widths **16-bit** (`cmp ax,0x1` ✓, `cmp WORD PTR [esp+0x18],0x0` ✓) with a **zero test** `test bx,bx` ✓ (a countdown-style bound) where the candidate compares `cmp bx,di` ✓; the modulo is the **signed** expansion on the short copy ✓.
`?StuffValues@TEngineerDialog` (target 0x4eee70, 1088 B): **no SEH frame** (`sub esp,0x5c` + four pushes ⇒ 0x6c ✓); zero-fill `mov ecx,0xe; xor eax,eax; lea edi,[esp+0x34]; rep stosd` ✓ (14 dwords = 56 B ✓); the **named dword** at `[esp+0x14]` ✓; the **16-bit** `cmp ax,0x6` ✓; the word read `mov di,WORD PTR [esp+ecx*2+0x28]` ✓.

### Per-function deltas
| member | eq | first_diff | differing | object total | exact count | length changed |
|---|---|---|---|---|---|---|
| `?StuffValues@TEngineerDialog` | 850 | 110 | 158 | **2402** | **12/14** | no |
| `?StuffValues@TPlaceCityDialog` | 941 | ~706 | 128 | — | — | no |
| the other 12 code members | exact | — | — | — | exact | no |
| data rows (6) | 57/57 bytes equal | — | — | — | 4 exact outside relocations | no |

No member was touched: every probe was reverted ✓, the source is unchanged ✓, so the canonical a/b stand ✓ (not rebuilt ✓); the evidence was regenerated into the canonical paths and re-verified ✓ (14 compared / 12 exact / 0 missing, data 57/57, a==b true, audit clean ✓).

## Round 3: the two bounded probes (named-int/short-copy; the countdown) and the place-city tail

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/ucityviews UCityViews.obj` → **OK** (the source on disk compiles to the canonical `build-a/UCityViews.obj`, timestamp ignored); the header sweep found no stray inline declarations.
- **Stale-evidence check**: a fresh `tools/module_evidence.py` run reproduces the stored summary **exactly** (object 2688 compared / 2402 equal / 14 compared / 12 exact / 0 missing; data 57/57) ⇒ the stored `ucityviews-*` evidence is **consistent**, not stale.
- A **source snapshot** was taken before every edit (`/tmp/opencode/probe_ucv_snapshot_r3.cpp`); the drift check was re-run **after every revert** (all OK) and the batch verified at the end that the source on disk is byte-identical to the round's baseline.

### PROBE 1 (engineer member) — the combined named-int + named-short-copy lever: **byte-neutral**
Three spellings, each measured by object total · exact count · member windows:

| variant | object total | exact | engineer eq / fd / diff | place-city eq / fd / diff | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **2402** | **12** | 850 / 110 / 158 | 941 / 706 / 128 | no | — |
| E1 `for (int i1 = 0; (short)i1 < 7; i1++) { short s1 = (short)i1; ... }` | 2402 | 12 | 850 / 110 / 158 | 941 / 706 / 128 | no | **byte-neutral** — the int counter and its short copy produce the same stream as the plain short counter |
| E2 `for (short i1 = 0; i1 < 7; i1++) { short s1 = i1; ... }` (copy used only by the ternary) | 2402 | 12 | 850 / 110 / 158 | 941 / 706 / 128 | no | **byte-neutral** — the copy folds into the original again |
| E3 the `flag7e04` byte as a named `char` local | 2402 | 12 | 850 / 110 / 158 | 941 / 706 / 128 | no | **byte-neutral** |
The engineer's residual is therefore **not** a width/provenance problem: with the zero-fill, the array index and the branch structure already matching byte-for-byte, what is left is only *which register* holds the loop counter (target `eax`/`ax`, candidate `ecx`/`cx`) — an allocator decision that none of the three spellings moves.

### PROBE 2 (place-city member) — the countdown: **the semantics allow it, and the candidate already has it**
The target's loop tail is a **countdown on the bound** (`mov eax,[esp+0x14]; dec eax; mov [esp+0x14],eax; jne`) with an **ascending parity counter** (`inc ebp`) — and the candidate emits exactly the same countdown (`dec eax` + `jne`) plus an ascending counter ✓. So the countdown **is** semantically equivalent here (VC5 strength-reduces `k < total` into it) and the zero test `test bx,bx; jle` vs the candidate's `cmp bx,di; jle` is only the *register* that happens to hold the zero, not a different iteration order. The parity (`k % 2`) and the `res2122--` / `res20--` ordering are **identical** in both streams ✓ ⇒ the countdown is not the gap; the gap is the **home of the two variables**:

| variable | target | candidate |
|---|---|---|
| `res20` | the frame slot `[esp+0x18]` (tested as WORD `cmp WORD PTR [esp+0x18],0`, decremented as DWORD `dec DWORD PTR [esp+0x18]`) | the register `ebp` (`test bp,bp` / `dec ebp`) |
| the parity counter `k` | the register `ebp` (`inc ebp`, parity compared 16-bit `cmp ax,1`) | the frame slot `[esp+0x18]` (`mov [esp+0x18],edx`, parity compared 32-bit `cmp eax,1`) |
| the bound copy | `[esp+0x14]` (int copy of the short bound, `movsx edx,bx`) | `[esp+0x14]` ✓ (identical) |
| `res2122` | `ecx` (`test cx,cx` / `dec ecx`) | `ecx` ✓ (identical) |
The two variables are **swapped** between a register and a slot ⇒ the residual is a spill decision, not a source shape.

### The place-city tail — the `movsx eax,di` finding (and why every spelling of it regresses)
The target passes the shown count to `Format` as a **sign-extended 16-bit** value (`movsx eax,di; push eax`); the candidate passes the 32-bit register (`push edi`). MFC's `CString::Format` is declared `void AFX_CDECL Format(LPCTSTR, ...)` (`AFX.H`), i.e. **`__cdecl` with `this` on the stack** ✓ — which is why the candidate's `lea eax,[esp+0x28]; push eax` and the target's `lea ecx,[esp+0x28]; push ecx` differ only in the scratch register. The format literal itself is fine: the target's `push 0x747610` is the address of the string **`"%d"`** in `.data` ✓ and our `push 0x0` is the *relocated* literal (masked by its relocation ✓).

Every spelling that makes the shown count 16-bit **regresses** the member, because it changes the frame layout and shifts every later `[esp+X]`:

| variant | object total | exact | engineer | place-city eq / fd / diff | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **2402** | **12** | 850 / 110 / 158 | 941 / 706 / 128 | no | — |
| PC1 `int shown` → `short shown` | 2129 | 12 | 850 / 110 / 158 | **668** / 706 / 401 | no | **REGRESSION** — the total falls 273 and the member's window collapses |
| PC2 PC1 + `k` declared before the other locals | 2129 | 12 | 850 / 110 / 158 | 668 / 706 / 401 | no | REGRESSION |
| PC3 PC1 + `int res20` | 2134 | 12 | 850 / 110 / 158 | 673 / 695 / 396 | no | REGRESSION |
| PC4 a named `short shownCopy` passed to `Format` | 2129 | 12 | 850 / 110 / 158 | 668 / 706 / 401 | no | REGRESSION |
| PC5 the copy declared before the `CStr255 sA, sB;` block | 2129 | 12 | 850 / 110 / 158 | 668 / 706 / 401 | no | REGRESSION |
| PC6 PC4 + `int total` | 2125 | 12 | 850 / 110 / 158 | 664 / 704 / 405 | no | REGRESSION |
| PC7 the cast at the call site `Format("%d", (short)shown)` | 2129 | 12 | 850 / 110 / 158 | 668 / 706 / 401 | no | REGRESSION |
| PC8 the cast at both call sites | 2129 | 12 | 850 / 110 / 158 | 668 / 706 / 401 | no | REGRESSION |
All eight were **reverted** ✓ (the drift check was OK after each) ✓.

### Why the place-city member keeps 128 differing bytes at a matching length
The two streams are the **same length** (1189 B ✓) but differ by a **3-byte shift** in two places: the candidate's tail is 3 bytes longer before the `Format` call and 3 bytes shorter after it, so the bytes match only in patches. The three-number summary is therefore stable but the member is *not* converging: every change to the tail re-shuffles it.

### Instructions for a future round (durable)
1. The engineer's residual is a **register-allocation** difference only (counter in `eax` vs `ecx`, the `neighbors[]` pointer in `ecx` vs `edx`, the flag byte in `al` vs `cl`); the shape is already right. Try levers that change the *pressure* around the call (an extra live local, the declaration order of `neighbors[]`/`style`/`title`), not the compare width.
2. The place-city member needs `res20` **in a slot** and the parity counter **in a register**; the slot for `res20` must be a *4-byte* slot holding a short value (WORD test, DWORD decrement) ⇒ the source must keep `res20` as a short promoted to int **and** force it to memory without adding a local (a new local shifts the whole frame). Candidate levers: make `res20` the target of a `volatile`-free but address-taken use, or reorder the declarations so `res20` lands in the slot the target uses.
3. The `movsx eax,di` in the tail means the value handed to `Format` is 16-bit **while the counter stays 32-bit**; the spellings that achieve it locally still move the frame — the fix has to come with the slot layout of (2).

## Round-5 closure pass (2026-12-30) — `?StuffValues@TPlaceCityDialog` **219 → 941 / 1,069**

**Result: the source changed and the evidence was regenerated.** The module is now
**12 / 14 exact outside relocations, 2,402 / 2,688 unmasked bytes** (was 1,680 / 2,688),
6 / 6 data rows exact. `?StuffValues@TPlaceCityDialog@@UAEXF@Z` improved from
**219 / 1,069 to 941 / 1,069** (+722 bytes), first_difference 3, differing_bytes 211.
`?StuffValues@TEngineerDialog@@UAEXF@Z` is unchanged at **850 / 1,008** (first_difference
48, differing_bytes 219).

Two source changes, both measured:

1. **The `special` flag is stored TWICE, in two branches (the "volatile + two-branch
   store" shape).** The target's first loop ends with `mov [esp+0x18],ebx` (the store of
   0, the fall-through of the compare chain) and `mov [esp+0x18],1` (the store of 1, out
   of line); the candidate computed a ternary in a register and stored once. The winning
   source is
   ```c
   volatile int special;
   ...
   if (resources[si] != 0) {
       if (!IsSpecialIdx(si))
           special = 0;
       else
           special = 1;
   }
   ```
   (the tests INVERTED so the early-out is the THEN-branch). Measured ladder:
   one ternary store **219** → `special = 0; if (…) special = 1;` **633** →
   the inverted if/else **672** → the same with `short k` **941**.
2. **The third loop's counter is a `short` (the WIDTH lever).** The target compares the
   parity in 16 bits (`cmp ax,0x1`) and the candidate in 32 bits (`cmp eax,0x1`); changing
   `for (int k = 0; k < total; k++)` to `for (short k = 0; k < total; k++)` was worth
   +269 bytes. Measured with the alternatives: `int total` 663, `short shown` 668,
   `volatile short res20` 667, `volatile short res2122` 669, both volatile 661,
   `total = res2122 + res20` (the other operand order) 941 (unchanged).

**Frame / local inventory of `?StuffValues@TPlaceCityDialog` (target == candidate):**
frame `sub esp,0x78` (30 dwords) with the EH area above it; the prologue
(`push ebx/ebp/esi/edi`, `mov esi,ecx`) is byte-identical in both compilations, and the
whole slot map matches slot-for-slot (the two `CStr255` objects at the frame top, the
`TextStyle`, the `resources[28]` array at +0x50 cleared by `mov ecx,0xe; rep stos DWORD`
= 14 dwords = 28 shorts, the `special` flag at +0x18, the loop bound at +0x14, the
`SimpleVPoint`s and the iterator slots, and the argument area above the frame). The
compare widths already agree (16-bit `cmp word [ecx],bx` for the resources, 16-bit
`cmp di,0xffff` for the neighbour ids).

**Remaining residual in the member (128 bytes), recorded for the next pass:** the third
loop. The target keeps `res20` in a stack slot and decrements it in memory
(`cmp word [esp+0x18],0` / `dec dword [esp+0x18]`) and runs the loop as a COUNTDOWN with
the bound in the slot +0x14 (`mov eax,[esp+0x14]; inc ebp; dec eax; mov [esp+0x14],eax`),
while the candidate promotes `res20` to EBP and compares the counter against a register
(`cmp ebx,ebp`). The target also forms the total with `lea ebx,[eax+ecx*1]` (base =
`res20`, index = `res2122`) against the candidate's `lea ebx,[ecx+eax*1]`.

## Input audit

- source files 3, source lines 2014.
- binary inputs 2, inline asm lines 0, byte arrays 0, number arrays 0,
  hex string literals 0; `bytes_found_in_reference` 0,
  `sequences_found_in_reference` 0.
- Placeholder markers are the usual host stub/declaration placeholders
  (10 marker lines); string literals 7/7 correspond to module identifiers and
  format string required by `IMPLEMENT_DYNCREATE`/PlaceCity (`"%d"`).
- Audit files:
  `.local/evidence/modules/input_audit_ucityviews_private.json` and
  `.local/evidence/modules/input_audit_ucityviews_public.json`.

## Evidence files

- `.local/evidence/modules/ucityviews-a.json` / `-b.json`
- `.local/evidence/modules/ucityviews-a-public.json` / `-b-public.json`
- `.local/evidence/modules/reports-ucityviews-a/` / `-b/`

## Round-3 closure pass (2026-12-30) — `?StuffValues@TEngineerDialog` frame / local inventory decoded

**Result: no source change survived; the module state is unchanged (12 / 14 exact outside
relocations, 1,680 / 2,688 unmasked bytes, 6 / 6 data rows exact).** The stored evidence in
`.local/evidence/modules/ucityviews-{a,b}.json` still describes the current source.

`?StuffValues@TEngineerDialog@@UAEXF@Z` stays at **850 / 1,008 unmasked bytes equal,
first_difference 48, differing_bytes 219** (object comparison; 20 relocations, 80 masked
bytes). The frame inventory was decoded from the target's disassembly and compared with
the candidate's, frame slot by frame slot:

- The frame size matches exactly (`sub esp,0x5c` = 23 dwords) and so does the whole
  local-slot map: the `TextStyle` at +0x0c, the `this` copy at +0x10, the byte flags at
  +0x12..+0x15, the `neighbors[6]` array at +0x24, the `stats[28]` array at +0x34 (the
  target clears it with `mov ecx,0xe; rep stos DWORD PTR es:[edi],eax` — 14 dwords, i.e.
  28 shorts), and the argument area above the frame. The candidate's slot map is
  byte-for-byte the same, so the frame and the live-local inventory are already right.
- What is left is register rotation only, in three places:
  1. the flag byte passed to `GetNeighborTileIDArray`: the target loads it into **AL**
     (`mov al,BYTE PTR [eax+0x7e04]`, the same register that holds `gWorld`) and keeps the
     array address in **ECX**; the candidate loads it into **CL** and keeps the address in
     **EDX**;
  2. the stats loop counter: the target keeps it in **AX** (`xor eax,eax; cmp ax,0x6;
     movsx ecx,ax`) and the candidate in **CX** (`xor ecx,ecx; cmp cx,0x6; movsx edx,cx`);
  3. the row base: the target keeps it in **EDX** and forms the row address with
     `lea eax,[edx+esi*1]`, the candidate in **EAX** with `add eax,esi`.
- The narrowing widths are already right: the target compares the counter in 16 bits
  (`cmp ax,0x6`), the neighbour id in 16 bits (`cmp di,0xffff`) and the row fields as
  sign-extended bytes (`movsx cx,BYTE PTR [edx+esi*1+0x14]`), exactly as the candidate
  does — so the WIDTH lever does not apply here, and the candidate's `(short)` casts on the
  indices are already the target's narrowing.

`?StuffValues@TPlaceCityDialog@@UAEXF@Z` stays at **219 / 1,069** (first_difference 3,
differing_bytes 953); it was not touched this round.

## Round-6 closure pass (2026-12-30) — the last 128 bytes of `?StuffValues@TPlaceCityDialog` re-tested

**Result: no source change survived; the module state is unchanged (12 / 14 exact outside
relocations, 2,402 / 2,688 unmasked bytes, 6 / 6 data rows exact).** The stored evidence
in `.local/evidence/modules/ucityviews-{a,b}.json` still describes the current source.

`?StuffValues@TPlaceCityDialog@@UAEXF@Z` stays at **941 / 1,069 unmasked bytes equal,
first_difference 3, differing_bytes 211** — the residual is the third loop only (the first
unmasked difference is at offset 706, everything before it matches). The target's third
loop keeps `res20` in a stack slot and decrements it in memory (`cmp word [esp+0x18],0` /
`dec dword [esp+0x18]`), runs as a COUNTDOWN with the bound in the slot +0x14
(`mov eax,[esp+0x14]; inc ebp; dec eax; mov [esp+0x14],eax; jne`) and forms the total
with `lea ebx,[eax+ecx*1]` (base = `res20`, index = `res2122`), while the candidate
promotes `res20` to EBP, compares the counter against a register and forms the total with
`lea ebx,[ecx+eax*1]`.

Levers swept (all reverted, none better than the banked 941/1,069): the countdown written
by hand with an `int` bound (666/1,069) and with a `short` bound (718/1,069); `volatile
short res20` so the decrement happens in memory (667/1,069 — a `volatile short` narrows the
decrement to 16 bits, which the target does not do: the target's `dec` is 32-bit); the
total's operand order swapped (`res2122 + res20` — 941/1,069, byte-identical: the lea's
base/index roles are chosen by the allocator, not by the source order); and the earlier
round-5 alternatives (`int total` 663, `short shown` 668, `volatile short res2122` 669,
both volatile 661).

**Conclusion:** the member stays at 941/1,069. The last 128 bytes are the third loop's
induction-variable bookkeeping (an in-memory countdown bound and a memory-resident
`res20`), which no source shape tried in this or the previous round produces.

## Round-9 closure pass (2026-12-30) — **source drift found and repaired** (the round-5 changes were gone from disk)

**Drift check (first action of the round).** The module's source on disk did **NOT**
compile to the canonical `build-a` object: a fresh `/O2 /Ob2` compile of `src/ucityviews.cpp`
produced a 22,432-byte object against the canonical 22,448-byte one, and the fresh
`?StuffValues@TPlaceCityDialog` scored **219 / 1,069** where the stored evidence said
**941 / 1,069**. The cause: `src/ucityviews.cpp` had been reverted on disk to the
pre-round-5 form (`special = IsSpecialIdx(si);` and `for (int k = 0; k < total; k++)`),
while the stored evidence, the two report folders and `build-a`/`build-b` still described
the round-5 source. The evidence therefore did **not** describe the shipped source.

**Repair.** The two round-5 changes were re-applied verbatim —
(1) the two-branch volatile store of the `special` flag (the tests inverted so the early-out
is the THEN-branch) and (2) the `short k` loop counter (the 16-bit parity compare) — the
fresh compile was verified to score 941/1,069 again, the canonical `build-a`/`build-b` were
rebuilt 4 s apart, and the evidence (`ucityviews-{a,b}.json`, `-public.json`,
`reports-ucityviews-{a,b}/`) and the input audit were regenerated. The module is again
**12 / 14 exact outside relocations, 2,402 / 2,688 unmasked bytes, 6 / 6 data rows exact**,
with `?StuffValues@TPlaceCityDialog` at **941 / 1,069** (first_difference 3,
differing_bytes 211) and `?StuffValues@TEngineerDialog` at **850 / 1,008**
(first_difference 48, differing_bytes 219).

**Main-session action requested.** Something restores a pre-round-5 copy of
`src/ucityviews.cpp` (and, in round 8, a pre-round-7 copy of
`unewspaper/src/UNewspaper.cpp`) after a hunt round finalizes. The round-9 drift check —
"compile the source on disk and compare with `build-a/<obj>` ignoring the COFF timestamp"
— should be run by the main session after every integration, so that a reverted source is
caught before the evidence is trusted.

The frame / local inventories of both members are unchanged from the round-3 and round-5
sections (EngineerDialog: frame `sub esp,0x5c` = 23 dwords, TextStyle +0x0c, `this` copy
+0x10, byte flags +0x12..+0x15, `neighbors[6]` +0x24, `stats[28]` +0x34, cleared by
`mov ecx,0xe; rep stos DWORD` = 14 dwords = 28 shorts; PlaceCityDialog: frame
`sub esp,0x78` = 30 dwords with the slot map matching slot-for-slot). The three register
rotations left in EngineerDialog (the flag byte AL/ECX vs CL/EDX, the stats counter AX vs
CX, the row base EDX+`lea` vs EAX+`add`) are unchanged.

## Round-10 closure pass (2026-12-30) — `?StuffValues@TEngineerDialog`: the scaled-index form does not move the rotations

**Result: no source change survived; the module state is unchanged (12 / 14 exact outside
relocations, 2,402 / 2,688 unmasked bytes, 6 / 6 data rows exact).** The drift check (a
fresh `/O2 /Ob2` compile compared with `build-a/UCityViews.obj` ignoring the COFF
timestamp) reports **OK** at the start and at the end of the round.

`?StuffValues@TEngineerDialog@@UAEXF@Z` stays at **850 / 1,008 unmasked bytes equal,
first_difference 48, differing_bytes 219**. The three residual rotations were re-tested
against the target's exact instruction forms:

- the **flag byte** (target `mov al,[eax+0x7e04]` with the array in ECX, candidate
  `mov cl,[eax+0x7e04]` with the array in EDX): the target could reuse EAX because the
  `gWorld` pointer is dead after the flag load, while in the candidate `gWorld` is still
  live for `gWorld->Portable(tile)` — the occupancy cannot be created from the source
  without dropping that later use.
- the **row base** (target `mov edx,[ebp+0x10]` + `lea eax,[edx+esi*1]` + the folded
  `movsx cx,byte [edx+esi*1+0x14]`, candidate `mov eax,[ebp+0x10]` + `add eax,esi` +
  `movsx cx,byte [eax+0x14]`): the target mixes a folded array read with a separately
  materialised row pointer, the candidate materialises the address once and uses it for
  all four field reads. **Five source shapes were tried for this** — a `MapRow *row =
  &gWorld->data.hdr.rows[id];` placed after the `statIndex` read, before it, before the
  whole block, and inside the `if (statIndex != -1)` guard — and **all five compile to
  byte-identical code** (850/1,008): VC5's copy propagation folds the row pointer back
  into the array expression, so the `lea`/`add` form cannot be reached from the source.
- the **stats counter** (target AX, candidate CX): both are 16-bit (`cmp ax,0x6` vs
  `cmp cx,0x6`), so the counter's width is already right and only the register differs.

**Conclusion:** the three rotations stay; the row-base form difference is unreachable from
the source because the copy propagation normalises it.

## Round-11 closure pass (2026-12-30) — the `gWorld` occupancy attempt and the TOTAL-based re-check

**Result: no source change survived; the module state is unchanged (12 / 14 exact outside
relocations, 2,402 / 2,688 unmasked bytes, 6 / 6 data rows exact).** The drift check (a
fresh `/O2 /Ob2` compile compared with `build-a/UCityViews.obj` ignoring the COFF
timestamp) reports **OK** at the start and at the end of the round. **All accept/reject
decisions in this section use the OBJECT TOTAL (the sum of equal unmasked bytes over the
whole object), not the member row** — the member windows are target-length, so a shorter
candidate body carries the following function's bytes into the row.

- **`?StuffValues@TEngineerDialog` — the flag byte's register (target AL + array ECX,
  candidate CL + array EDX).** The hypothesis was that the target can reuse EAX for the
  flag because `gWorld` is DEAD after the flag load there, while in the candidate `gWorld`
  stays live (for `gWorld->Portable(tile)`) and the flag needs another register. The
  target indeed re-loads `gWorld` nine times (0x5e, 0x82, 0xe0, 0x19e, 0x1e9, 0x1fd, 0x265,
  0x332) while the candidate keeps it in one register. **The occupancy was created by
  hoisting the `Portable(tile)` query to the top of the function**
  (`bool portable = gWorld->Portable(tile);` before the `GetNeighborTileIDArray` call, so
  `gWorld` is dead at the flag load). Measured: the member row fell 850 → 125 and the
  **object total fell 2,402 → 1,677** — a genuine regression (the hoisted call changes the
  whole prologue and the frame), so it was **reverted**. The same shape without the
  `(char)` cast on the flag: row 125, total 1,677 — the same verdict.
- **`?StuffValues@TPlaceCityDialog` — the residual re-checked on the total.** The shapes
  rejected in round 6 on their rows were re-measured on the total and the verdicts hold:
  the hand-written countdown bound (row 941 → 718, **total 2,402 → 2,179**) and
  `volatile short res20` (row 941 → 667, **total 2,402 → 2,128**) are both regressions; the
  banked shape (row 941, total 2,402) is the best. The row of a short candidate body is
  therefore a misleading signal here, which is why the totals are recorded from now on.

## Round-12 pass (2026-12-31): `?StuffValues@TPlaceCityDialog` CLOSED; 13/14

**Result: the source changed and the evidence was regenerated.** The module is
**13/14 exact outside relocations, 2,530/2,688 unmasked bytes** (was 2,402), data unchanged
(57/57 bytes, 4/6 rows exact outside relocations, 2/6 raw exact; the two vtables are
fully pointer-masked as before). `?StuffValues@TPlaceCityDialog@@UAEXF@Z`
**941/1069 -> 1069/1069, exact outside relocations** (first_difference 3 and differing_bytes
211 -> 81 are now linked-relocation bytes only). `?StuffValues@TEngineerDialog` unchanged at
850/1008 (fd 48, db 219). Builds a and b are identical apart from the COFF timestamp. Input
audit: 0 number arrays, 0 byte arrays, 0 inline asm, 0 hex strings, 0 sequences found in
the reference; the 10 marker lines are the existing ones in `decls.h`/`host.cpp`.
**Call-target check** (`tools/call_targets.py`, entry `0x4ef780`, size 1189): 19 target
calls, 19 candidate calls, **0 findings, exit 0**.

The third loop, three source changes (measured with an instruction-sequence match against
the 358 target instructions; baseline 313):
1. `short shown = 0;` (was `int`): the target's `movsx eax,di` at `Format`. Alone it realigns
   the tail (313 -> 349) without changing the loop. This is why round 3 measured it as a
   regression in isolation: the byte window was positional.
2. **The parity through a named short copy**: `short p = k % 2; if (p == 1)` (was
   `if (k % 2 == 1)`). This is the narrowing lever: the narrowed copy gives the target's
   16-bit `cmp ax,1`, and with it the allocator swaps the two homes. `k` goes to `ebp`
   (`xor ebp,ebp` / `inc ebp`) and `res20` to the stack slot +0x18, tested and decremented in
   memory (`cmp word [esp+0x18],0` / `dec dword [esp+0x18]`), with the zero test
   `test bx,bx`: 349 -> **357**. An `int k` with the short copy (333) and `(short)(k % 2)`
   inline (339) do not do it.
3. **The total from the array elements**: `short total = resources[22] + resources[21] +
   resources[20];` (was `res20 + res2122`). This gives the target's `lea ebx,[eax+ecx]`
   (base `res20`, index `res2122`): 357 -> **358/358**. Inert or worse: `res2122 + res20`,
   `total = res2122; total += res20;`, `resources[20] + res2122`, `(short)(...)`,
   `resources[21] + resources[22]` for `res2122` (355), and declaring `res2122` first (354).

**`?StuffValues@TEngineerDialog`: wall (850/1008, instruction match 301/334).** Three sites,
all of the same class: the target reuses the register that has JUST died where the
candidate takes the next free one.
- The `GetNeighborTileIDArray` flag argument: the target loads the byte into the dying
  `gWorld` base (`mov al,[eax+0x7e04]; push eax`, neighbours `lea ecx`); the candidate uses
  `mov cl,[eax+0x7e04]` with `lea edx`. Inert: no cast, a named `char` local,
  `(unsigned char)`, the field declared `char`/`signed char`/`bool`, and an inline
  `World::WrapFlag()` accessor. `!= 0` adds a `setne`.
- The first stats loop counter: the target reuses the `rep stosd` zero in `eax` for `i1 = 0`
  (`mov [esp+0x14],eax; cmp ax,6`); the candidate does `xor ecx,ecx`. Inert: `memset`
  for the clear, `i1` declared outside the loop, `i1` seeded from the clear loop's counter.
- The row address: the target reads `field15`/`field14` through `[edx+esi+X]` and only then
  materialises `lea eax,[edx+esi]`; the candidate does `add eax,esi` first. Inert: a named
  `MapRow *row` declared after the `field15` test, after the `field14` read, and both.

## Round-13 pass (2026-12-31): `?StuffValues@TEngineerDialog` 850 -> 854; still 13/14

**Result: the source changed and the evidence was regenerated.** Module: 13/14 exact outside
relocations, **2,534/2,688** unmasked bytes (was 2,530), data unchanged (57/57 bytes, 4/6
rows exact outside relocations). `?StuffValues@TEngineerDialog` **850 -> 854/1008**,
first_difference 48 (unchanged), differing_bytes 219 -> 215; instruction match against the
334 target instructions **301 -> 304**. `?StuffValues@TPlaceCityDialog` stays exact
(1069/1069). Builds a and b are identical apart from the COFF timestamp. Call-target checks
on build-a (entry and size from `members.json`): TPlaceCityDialog 19/19 calls, 0 findings,
exit 0; TEngineerDialog 8/8 calls, 0 findings, exit 0. Input audit unchanged (0 number/byte
arrays, 0 inline asm, 0 hex strings; the 10 existing header/host marker lines).

**Banked: the global-pointer-as-local lever, block-scoped.**
```c
    {
        World *w = gWorld;
        GetNeighborTileIDArray(tile, neighbors, (char)w->data.hdr.flag7e04);
    }
```
This reproduces the target's `lea ecx,[esp+0x28]; mov al,[eax+0x7e04]; push eax; push ecx`:
the byte lands in the register of the dying `gWorld` copy. The same result comes from a
statement-scoped copy, a copy before `neighbors[]`, and `WorldHeader &h = gWorld->data.hdr;`.
A function-wide copy at the top regresses (302, an extra early load).

**Measured but not banked:**
- `MapRow &row = gWorld->data.hdr.rows[id];` before the `field15` test fixes the `own` read
  order. Instruction match 304 -> **311**, but the body is 2 bytes longer and the byte score
  falls 854 -> 585 (positional shift; object 2,534 -> 2,269). The reference declared after
  the test is inert (304). A hoisted `MapRow *rows` gives 309.
- The first stats loop counter (target reuses the `rep stosd` zero in `eax` for `i1`;
  candidate `xor ecx,ecx`). All of these leave it at `ecx`:
  - the clear seeded from `i1` (`stats[zi] = i1`): 306, an extra `xor edx,edx`;
  - a `short` clear counter, a shared counter for both loops (`short` and `int`), a named
    `short zero`, `i1 = stats[0]`, `memset`, `= {0}` (308, adds a `stosw`), `++i1`;
  - the narrowing couplings `int i1` with `(short)i1` compares and a `short s1` copy for
    every use.
  An `int i1` with `(short)` compares (314) moves the row-address site toward the target but
  loses the target's 16-bit index `movsx ecx,ax`.
- Removing the `(short)j` casts in the inner region loop: 302 (worse).

**Wall (root cause).** All remaining differences in this member are one rotation that starts
at the counter. The target keeps `i1` in `eax` (seeded from the clear's zero), the neighbour
index in `ecx`, and the row base in `edx` with `[edx+esi+X]` then `lea eax`. The candidate
keeps `i1` in `ecx`, the index in `edx`, and the row base in `eax`. Every later difference
(the stat add's folded `sub dl,[eax+0x21]`, `lea ecx` vs `lea edx` in the region index, the
inner-loop address forms, the counter reload `mov eax/ecx,[esp+0x14]`) is that rotation.
No spelling of the counter, its seed or its width moves `i1` into `eax`.

## Notes / module layout

- Module code range target `0x4eed50..0x4efc25`; object code member sizes total
  3072 bytes (14 functions: 83+6+18+30+5+1088+366+145+83+6+18+30+5+1189).
- Target classes derive from `TPicture`; vtables are 468 bytes (117 slots),
  `StuffValues(short)` slot 116; class records size 0x94, create pointer and
  base `TPicture::classTPicture`.
- `FortUpgradeLevel` is `protected: static int` (`K` access code) matching
  `?FortUpgradeLevel@TEngineerDialog@@KAHH@Z`.
- Target SHA-256:
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
