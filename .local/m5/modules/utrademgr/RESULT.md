# UTradeMgr.obj module result (private)

## Status (honest)

This is a private candidate reconstruction of `UTradeMgr.obj` under
`.local/m5/modules/utrademgr/`. All 63 target code entries have actual C++ bodies and all
9 target data rows are emitted; no inline assembly, byte arrays, copied target bytes,
placeholder markers, or target bytes are used as build inputs.

- **Object comparison: 47 / 63 code members are exact outside relocation sites**
  (5,043 / 8,659 unmasked bytes equal; 870 relocation bytes; 0 missing — windows as
  measured by the final-convention evidence tool (commit 70da921, full-window positional
  compare, honest `built_extent`), 2027-01-01 round 15; older records below cite the old
  8,651-byte window, the 071de9a clipped lineage and the round-14 4,952/8,655 totals).
- **16 code members remain non-exact** and are listed below with exact byte counts.
  These are source-shape / VC5 register-allocation / FPU-codegen residuals; no attempt
  was made to encode target bytes or suppress the residual.
- **Data: 9 / 9 rows accounted for; 74 / 74 unmasked bytes equal** (3 raw-exact strings,
  3 class records exact outside their 12-byte pointer fields each, 3 vtables fully
  pointer-masked: 152 + 72 + 48 = 272 pointer bytes masked, 308 relocation bytes total).
- **Linked host comparison: 22 / 63 raw exact**, 1,052 exact bytes (1,248 padded bytes at
  `--pad 16`); the other functions differ at host-link-dependent call/data addresses as
  expected, and the 16 non-exact object members also differ in code.
- **Two clean isolated builds** `utrd-a` and `utrd-b` were made through
  `D:\utrd\...` / `D:\utrd\tmp` at least 3 seconds apart. They agree in all evidence
  summaries and in all member comparison fields; only COFF/PE/map timestamps and the
  resulting file digests differ.
- **Input audit** found 0 inline-asm lines, 0 byte arrays, 0 hex string literals, 0
  placeholder marker lines, 0 target byte sequences found in reference and 2 string
  literals (both in reference). It reports 22 constant-return/empty library stubs and
  167 empty bodies from the private host/external stubs; these are host-external shapes,
  not target replaceable code. `binary_inputs: 2` is the tool hashing the two
  `--input` build scripts themselves (digest pinning), not binary build inputs.







### Round-9 findings (2026-12-30, closure hunt: the two "permanently exhausted" members re-tested)

**Result: no source change survived; the module state is unchanged (47 / 63 exact outside
relocations, 4,636 / 8,651 unmasked bytes).** The stored evidence in
`.local/evidence/modules/utrd-{a,b}.json` still describes the current source (a fresh
canonical build of the identical source reproduces the same summary and the same
per-member scores).

- `?SetMinorsTradeBids@TTradeMgr@@UAEXXZ` — **96 / 102 unmasked bytes equal,
  first_difference 1, differing_bytes 15** (object comparison; 9 of the 15 are
  relocation-site bytes). The residual is THREE virtual-call scratch registers, two bytes
  each:

  | offset | target | candidate |
  |---|---|---|
  | 0x39 / 0x3d | `mov edx,[ebx]` + `call [edx+0x74]` (Tally, first path) | `mov eax,[ebx]` + `call [eax+0x74]` |
  | 0x59 / 0x5b | `mov eax,[ecx]` + `call [eax+0xf8]` (minors loop, second path) | `mov edx,[ecx]` + `call [edx+0xf8]` |
  | 0x67 / 0x6b | `mov edx,[ebx]` + `call [edx+0x74]` (Tally, end path) | `mov eax,[ebx]` + `call [eax+0x74]` |

  The target's own function mixes the two registers (EDX for the first minors loop and
  for both Tally calls, EAX for the second minors loop) and the candidate mixes them the
  other way round, so this is the same allocator choice that also holds
  `?PriceCheck@TForeignMinister` two bytes from exact: VC5 takes the vtable scratch from
  the free pool `[EAX, EDX, ECX]`, and the two compilations disagree about which
  register is free at each of the three sites. Levers swept (all inert, byte-identical):
  `this->TallyMinorsTradeBids()` spelling; identical names for the two loops' locals
  (`pm`/`n` in both); `for (n = 16; n--; pm++)` instead of `n != 0, n--, pm++`;
  `if (*pm)` instead of `if (*pm != 0)`; a function-scope pointer declaration; and the
  fully inverted `if (hasTrade()) {...} else {...}` tree - the inverted tree keeps the
  control flow but moves the block layout and REGRESSES to 54/102, so the target really
  is written in the candidate's orientation.
- `?StartTradePhase@TTradeMgr@@UAEXXZ` — **183 / 191 unmasked bytes equal,
  first_difference 0, differing_bytes 44** (object comparison; 36 of the 44 are
  relocation-site bytes). The residual is ONE register role: the callee-saved register
  that holds `this`. The target pushes `ebx` and keeps `this` in EBX (`push ebx /
  mov ebx,ecx` at 0x00/0x03, `mov word [ebx+4],0` / `mov word [ebx+6],1` at 0x96/0x9c
  and 0xdc/0xe2, `pop ebx` at 0xa4/0xe9); the candidate pushes `ebp` and keeps `this` in
  EBP. Every other instruction, including all seven call sites and all four vtable scratch
  choices (EAX at 0x22/0xc9, EDX at 0x44/0x84), already matches byte for byte. Levers
  swept (all inert): `this->field4_` / `this->field6_` spelling; a `TTradeMgr *self =
  this` alias; a `for (short i = 0; ...)` first loop instead of `do/while`; a `while`
  loop; fully scoped `short i` in all three great-power loops; the minors loop as a
  `for`; hoisting a minor-pointer declaration to the function top; and an inverted
  `if (hasTrade()) {...} else {...}` tree (which regresses to 133/191). Neither variant
  has a frame (no `sub esp`), so the "address-taken local forces a frame pointer"
  mechanism cannot apply here, and VC5's callee-saved allocation order puts EBP before
  EBX for the `this` value in this candidate while the target allocates EBX.

**Conclusion:** both members keep the scores recorded above; the two walls are
VC5-internal register-allocation choices (vtable scratch register; callee-saved role of
`this`) that no pure-C++ spelling tried in this or the previous three sessions moves.

**Occupancy axis (applied this round, confirms both walls).**

- `?SetMinorsTradeBids` - the scratch is taken from the free pool `[EAX, EDX, ECX]`, so
  forcing EDX at the two Tally call sites needs EAX busy there. The only candidate value
  is the 16-bit `gSimMgr->field10_` that the function keeps in AX from 0x09 to the
  `cmp ax,0xa` at 0x43; it does not block EAX (VC5 allocates whole registers, and AX is
  live in both compilations at both sites). Three occupancy probes were compiled: the
  field value read into a named `short`, into a named `int`, and the `hasTrade()` test
  rewritten as `v == 0` / `!v` on that named variable. All three change the whole function
  (2/102 - the named variable moves the global load and the branch polarity) and none
  produces the target's mixed EDX/EDX/EAX/EDX pattern. The occupancy to reproduce is the
  callee-saved set, and the target's set (`ebx`=this, `esi`=the minors pointer,
  `edi`=the counter) is already identical in both compilations.
- `?StartTradePhase` - the callee-saved set is `{ebx, esi, edi}` in the target and
  `{ebp, esi, edi}` in the candidate, so the occupancy to reproduce is "`this` holds the
  FIRST callee-saved register". `this` must therefore be the earliest value that needs
  one. Probes compiled: an early use of `this` (`field4_ = field4_;` at the top, which
  starts `this`'s live range at the entry), a `TTradeMgr *self = this` alias with the
  field stores through it, the first great-power loop as a `for`/`while` instead of
  `do/while`, fully scoped `short i` counters in all three loops, the minors loop as a
  `for`, and a hoisted minors-pointer declaration. All six are byte-identical to the
  candidate (183/191, differences at 0, 4, 152, 158, 164, 222, 228, 233) - `this` stays
  in EBP. Neither variant has a frame, so the "address-taken local forces a frame
  pointer" mechanism cannot apply, and the allocation order of the callee-saved set is
  the allocator's own.


### What moved in round 8 (2026-12-30, eighth session)

- `?CalculateDealOrder` — both bounded experiments failed and the function is
  permanently parked at 280/513: the bit-test in shift form
  (`(fieldb28_ >> c) & 1`) regressed 280 → 143 (reverted), and swapping the two
  `GetDealPrice` pointer reads in the deal tail gave 279 and was semantically wrong
  (reverted). Volatile-naming wall confirmed.
- `?CalculateNewItemPrice` — improved 12/387 → **17/387** from the per-branch decode.
  The decoded target structure: the materials branch tests `x < 0` immediately after
  the `fsub` and computes a/b PER BRANCH (duplicated FPU sequences converging at the
  select, one entering through a shared jump tail at 0x120); the non-materials
  branch keeps the `offerCount == 0` check INSIDE its `x < 0` path (result =
  `field0` via `fstp`/`movsx`/`jmp` to the clamp), then computes a/b per branch;
  both branches share the final 32000/10 clamp. Applying the decode: removing the
  UNREACHABLE `offerCount == 0` sub-branch from our materials branch (offerCount == 0
  implies adjOffers == 0 implies x = bidCount >= 0, so the x < 0 arm never runs) gave
  12 → 16; writing the selects as `if (b < a) result = b; else result = a;` /
  `if (b > a) ...` gave 16 → 17. Residual: the build still defers the `x < 0`
  `fcom` until after both `ftol` calls while the target compares immediately, and
  computes a/b once instead of per branch — the fusion VC5 performs on identical
  arm expressions; the original per-arm expression difference (if any) is not
  recoverable from the sequences (both decode to the same math). Permanently parked.
- `?CalculateNewWorldPrices` — the `TechLevel >= 0` compare encoded as `cmp eax, -1;
  jle` in the target suggested a `> -1` source form; trying it REGRESSED 113 → 83
  (reverted). The prologue shape also differs (build `sub esp, 0x30` before the
  register saves, target saves registers first) — frame-allocation timing. Parked at
  113/746 with the notes recorded.

### Round-7 findings (2026-12-30, seventh session)

- `?CalculateDealOrder` — improved 70/513 → **280/513 (+210)** from the full
  local-pressure map. The target's frame 0x30 holds: `item` [esp+0x1c], the
  strength-reduced item walk `item * 0x4c` [esp+0x14], `c` [esp+0x10], `&lists_[0]`
  [esp+0x24], `&items_[0].price` [esp+0x20] (strides +4 / +0x98), the `limit` value
  [esp+0x18], the saved `demand` [esp+0x2c] and the `TradeDeal` at [esp+0x30..0x3d].
  Two moves: (1) **deleting the dead `itemBase` local and the named `lists`/`prices`
  locals entirely** — VC5 then creates its own walks (`lea eax, [ebp + 0xbf0];
  lea ecx, [ebp + 0x12]`) in the target's exact emission order, byte-identical
  through the whole init block and first guard (70 → 196); (2) the two
  `fieldb28_ & (1 << n)` guards are **named-bool materializations**
  (`bool powerLive = (...) != 0; if (!powerLive) continue;`) — the target's
  `neg/sbb/neg` + retest sequence appears (196 → 280). Remaining residue: volatile
  register naming only (bit-test scheduling and deal-tail eax/edx/ecx rotations) —
  every instruction present, same order.
- `?CalculateNewItemPrice` — frame delta explained: the target spills
  `&items_[item]` to slot [esp+0x14] and keeps an int temp slot [esp+0x18] for every
  `fild`; the build keeps the pointer in `ebp`. Deeper finding: the build **hoists
  the a/b computations out of the `if (x < 0)` branch** (both arms compute identical
  a/b, so VC5 fuses them into one min/max) and defers the `x < 0` `fcom` until after
  both `ftol` calls, while the target tests `x < 0` immediately after the `fsub` and
  computes a/b per branch. Reproducing that needs the original per-branch expression
  differences (if any); held at 12/387 with the map recorded.
- `?GetDealPrice` — the `(200 - rel)` widen sweep from the agenda measured
  byte-identical no-ops (named `short rel2`, `short rel` + `(int)` casts);
  permanently parked at 227/340.

### Round-6 findings (2026-12-30, sixth session)

- `?GetDealPrice` — held at 227/340. The `(200 - rel)` residue sweep measured three
  byte-identical no-ops: a named `short rel2 = 200 - rel;` intermediate, `short rel`
  with explicit `(int)` casts on the 100/300 compares, and the operand order already
  being the constant-first `200 - rel` the target encodes. The target widens the
  subtraction result through `movsx edx, cx` (subtraction on the raw 16-bit register,
  then sign-extend for the `fild` slot) while the build keeps `rel` in an `int`
  register and stores the subtraction directly — a two-byte widen no source shape
  produced. The FPU push order (`fild 200-rel; fild c; fmulp; fmul 0.01`) already
  matches. Permanently parked at 227/340.
- `?CalculateDealOrder` — hoisting `item`/`c` as named zero-inited locals at function
  top (per the round-4 map) was byte-identical (70/513): the build still allocates
  only ONE counter stack slot where the target spills three (`itemBase`, `item`, `c`
  at [esp+0x1c/0x14/0x10]). The slot-count delta needs a full local-pressure map of
  the 513-byte body; deferred.
- `?CalculateNewItemPrice` — a named receiver local folds identically (12/387);
  `item` in `edi` vs target `ebx` stands. Parked.
- No function changed this session; the canonical pair and all evidence were
  regenerated from the unchanged byte-best source to keep the recorded SHAs current
  with the verified state.

### Round-5 findings (2026-12-30, fifth session)

- `?GetDealPrice` — improved 217/344 → 227/340 with the labeled-tail form (agenda
  item 1a): `if (rel == 100) goto ret100; if (rel == 300) goto retm1;` in both
  branches, with `ret100: return c; retm1: return -1;` blocks at the function end.
  This reproduces the target's cold-block sinking directly — the duplicated inline
  return blocks from round 4 are gone and the sunk `cmp eax, 0x12c; jne` + tail
  returns line up with the target's end-of-function layout. Merged-tail (1b) was not
  needed: the target has two separate sunk blocks, which (1a) already matches.
- `?TallyTradeBids` — the 16-bit threshold compare remains out of reach; the
  `short year` (36) and `short f42` local + inline ternary (19) forms both emit
  `add eax, eax`-style in-place arithmetic while the target uses
  `lea ecx, [eax + eax] / lea ecx, [eax + 0x64]` with the raw field42_ kept live in
  `ax` across all tiers and `cmp cx, 0xa`. Held at 52/603 with `int year`.
- `?NextTradeDeal` — moving the `char done = 0;` declaration after the two early
  member-call guards regressed 71 → 22 (reverted). Held at 71/333; this→esi vs edi
  role rotation stands.
- `?ITradeMgr` — tried dropping the `price` local (reading `*prices` at each use) to
  reproduce the target's `mov cx, [esi - 6]` store-reload for
  `item.basePrice = item.field0`: regressed 91 → 46 (reverted). The target does NOT
  store-forward the `field0` store into the `basePrice` read; ours does. No source
  knob found.
- `?CalculateDealOrder` — skeleton note: the target zero-inits TWO counter slots
  (`item`, `c` hoisted to named locals at function top) before the `lists`/`prices`
  lea pairs; the build initializes one zero slot. A local-map rebuild is needed
  (513 B) — not attempted this session.
- `?CalculateNewItemPrice` — skeleton note: target frame 0xc vs build 8; `item`
  movsx'd into callee-saved `ebx` and `&items_[item]` spilled to slot [esp+0x14]
  while the build holds item in `edi` and the pointer in `ebp` — role/slot family.

### Round-4 findings (2026-12-30, fourth session)

- `?GetDealPrice` — improved 51/348 → 217/344 (+166, the session's biggest mover).
  Three source findings from the side-by-side dump: (1) the `field12e_` threshold chain
  needs the SOURCE value separated from the RESULT (`short base = ...field12e_; short
  tmpv; if (base >= 200) tmpv = base - 200; ...` — `tmp -= 200`, `tmp = tmp - 200` and
  an `int` result all emit read-modify-write or a `movsx` widen the target does not
  have; the target computes `lea ecx, [eax - 0xc8]` straight from the raw short);
  (2) the second price compare is `if (c > d) return c; return d;` (target branches
  `jle` to the d-return; `if (c <= d) return d;` inverts it); (3) `rel` is an `int`
  (not `short`): `int rel = gGreatPowers[...]->field138_[...]` with
  `(double)c * rel * 0.01` reproduces the target's `movsx` + 32-bit compares +
  `fild/fimul` sequence. Residual: the target sinks the `rel == 100 / 300` return
  blocks to the end of the function with 6-byte `je` (branch-on-true) forms while the
  build keeps them inline with short `jne` skips — cold-block placement, no source
  knob found (`rel != 100 && rel != 300` guard form regressed 217 → 37, reverted).
- `?SetupRichesDeals` — three attempts, held at 22/253: `for (…; pm <= &gMinors[15];
  pm++, country++)` form byte-identical; `int country` regressed (22 → 13, re-hoists
  the `&field1e0_[country]` pointer) and was reverted; moving `deal.fieldC = item`
  before the `field8` computation regressed 22 → 21 and was reverted. Parked.
- `?StartRichesDeals` — improved 5/115 → 11/111. The first size check must be
  `richesLists_[kRichesOrder[0] - 0x17]` (computed from the table read), not the
  folded literal `richesLists_[4]`. Residual: `found` lives in `dl` (volatile) in the
  build vs `bl` (callee-saved) in the target; push set `esi,edi` vs target `ebx,esi`;
  the loop walks a byte offset in `eax` vs the target's materialized `edx` pointer —
  structurally complete, register-role family.
- Skeleton audit notes (receiver-level, durable): `?NextTradeDeal` — this→esi in the
  target vs edi in the build, otherwise the entry sequence matches (role rotation).
  `?NextRichesTradeDeal` — `done` in bl (target) vs al (build) plus a widened field6_
  compare; receivers verified correct. `?CalculateNewItemPrice` — target frame 0xc vs
  build 8, `item` movsx'd into callee-saved ebx; FPU body not yet aligned.
  `?TallyTradeBids`/`?TallyMinorsTradeBids` — 16-bit threshold compares
  (`cmp cx/dx, 0xa`) and 2 extra frame slots remain the only deltas.
  `?DidCountrySellTo` — loop and both guard calls byte-identical; the two early
  returns emit `mov al, bl` in the target while every constant-zero local form folds
  to the known `al = 0`. `?Compare@TDealList` — permanently parked at 26/204.

### Round-3 findings (2026-12-30, third session)

- `?SetupRichesDeals` — improved 15/257 → 22/253. Receiver + skeleton audit against the
  full target dump confirmed every receiver (`(*pm)->GetForeignDevelopmentOf(gp, item)`,
  `GetPrice(item)`, `gPhaseMgr->IsLive(gp)`, `richesLists_[item-0x17]->Insert(&deal)`)
  and the loop nesting (minors outer / gp 0..5 / items 0x17..0x1b) were already correct.
  What moved: the deal-body store ORDER (`field4` first, `fieldC` last) and reading the
  `field1e0_` tax value TWICE — once direct into `deal.field6`, once inside the
  `(256 - ...)` expression (the target doubles the load at `[eax]`), dropping the named
  `tax`/`field8v` locals; `country`/`gp` are also now `short` (target reads them via
  `movsx eax, di/bx`). Residual: build keeps `country` in the stack slot and `this` in
  `ebx` while the target has `country` in `ebx` (+ slot spill) and `this` in `ebp`,
  frame 0x20 vs 0x1c — the same callee-saved-role family as StartTradePhase.
- `?Compare@TDealList` — tried the goto-skeleton form (`if (!material) goto NEG;` …
  `goto COMPARE;`, MAT/NEG laid out like the target): 25/204, no forward move over the
  if/else form (26/204), reverted. The bool-guard encoding (`mov al,1` true-path store
  vs target's store-only-on-false `jl → xor al,al`) persists in every shape tried
  (if/else both polarities, goto); arg2 keeps landing in `ebp` (callee-saved) instead
  of the target's per-branch `eax` reloads. Held at 26/204.
- `?TallyMinorsTradeBids` — the named-bool flat-if lever does not apply (its only guard
  structure is the mult threshold chain); hoisting `double p; short n;` to function top
  was byte-identical (64/569 unchanged). Residual remains the 16-bit threshold
  (`cmp dx, 0xa` vs build `cmp esi`) and two extra frame slots (0x18 vs 0x10).
- `?StartTradePhase` / `?SetMinorsTradeBids` — final attempts per plan: volatile
  reference stores (`volatile short &f4/f6`) regressed StartTradePhase (183 → 178,
  reverted) and hoisting the minors pointer above the guard regressed
  SetMinorsTradeBids (96 → 93, reverted); declaration-order swaps were byte-identical
  no-ops. Both are now closed as exhausted permanently at 183/191 and 96/102
  (callee-saved role of `this`; the eax/edx vtable-scratch choice).

### Round-2 findings (2026-12-30, second session)

- `?TallyTradeBids` — improved 19/603 → 52/603. Naming the year threshold once
  (`int year = gPhaseMgr->field42_ < 100 ? gPhaseMgr->field42_ * 2 : gPhaseMgr->field42_ + 100;`
  then `if (year <= 10) ...`) restructures the threshold code to the target's shape.
  The same change in `?TallyMinorsTradeBids` REGRESSES it (64 → 31), so Minors keeps the
  inline ternary at every comparison — the two targets were compiled from differently
  shaped sources. A `short year` (36) and per-site `(short)` casts (30/21) are worse in
  both; the target's 16-bit `cmp cx/dx, 0xa` threshold compares remain unreproduced.
- `?SetupRichesDeals`, `?GetDealPrice`, `?CalculateNewWorldPrices` — the quotient-naming
  lever does NOT transfer: naming the /255 quotient in SetupRichesDeals, naming
  GetDealPrice's two `(long)((double)c * rel * 0.01)` returns, and naming the
  `field8_ = (float)totalBids / (float)divisor` ratio all leave the bytes unchanged
  (15/257, 51/348, 113/746). The lever is specific to the terminal
  magic-divide-return shape (GetRichesDealPrice), not to division sites in general.
- `?StartTradePhase` — exhausted per plan: a named `short *ends = &field4_` declared
  before the loop with the stores through it, and a while-loop with the condition on
  the named local, both byte-identical to the previous shape (183/191; `this` still in
  `ebp` vs target `ebx`).
- `?SetMinorsTradeBids` — exhausted per plan: a named `TTradeMgr *self = this;`
  receiver for both TallyMinorsTradeBids calls folds identically (96/102; tally
  vcalls still `eax` vs target `edx`).
- `?NextRichesTradeDeal` — receiver audit: the `done` flag lives in `al` in the build
  vs `bl` in the target (entry `xor al,al` vs `xor bl,bl`), plus a widened field6_
  compare (`mov cx/movsx/cmp edx` vs target `movsx ecx/[edi+8]`); allocator-internal,
  not a receiver error. Not advanced further this session.

### Round-1 closures (2026-12-30, first session)

- `?GetRichesDealPrice` — CLOSED (67/81 → 81/81). Naming the /255 quotient
  (`long result = (GetPrice(c) * (256 - rel)) / 255; return result;`) flips VC5's
  magic-divide expansion from the 12-byte `mov eax,edx`-first tail to the target's
  14-byte `add edx,ecx; ...; mov eax,edx` tail; everything else was already equal.
- `?WhoTradesFirst` — CLOSED (75/126 → 126/126). The branch tree was rebuilt as the
  flat guard chain the target encodes: `if (validA && validB) {full scan}` then
  `if (validA && !validB) return b;` then `if (!validA && validB) return a;` then the
  entries-15..19 scan. The target's redundant re-tests (`test dl,dl` twice) come from
  this chain, not from a nested if/else.
- `?Compare@TDealList` — improved 8/204 → 26/204, still open. The tie-break fusion was
  reproduced (single shared `return v1 <= v2 ? -1 : 1;` with the parity tie nudging
  `v1 = v2 + 1` / `v2 = v1 + 1`, unsigned `>> 12`, signed `% 2`); remaining deltas are
  the callee-saved set (build pushes ebp to cache arg2 where the target re-reads
  `[esp+0x14]` per branch) and the bool guard encoding (build `setg`+`mov al,1` style,
  target `jl → xor al,al` only).
- `?DidCountrySellTo` — loop body and both guard calls byte-identical; the two early
  returns remain open: the target emits `mov al, bl` (and a second `xor bl,bl`) reading
  the `found` variable, while this build folds `found = 0` into the known `al = 0` from
  the IsLive result and elides the reloads. Tried `return found = 0;` and a separate
  zero local — both constant-folded.
- `?StartTradePhase` (this in `ebx` target vs `ebp` build; 8 bytes) and
  `?SetMinorsTradeBids` (eax/edx vtable-scratch swap at three call sites; 6 bytes) were
  measured with four source-shape variants each (for/do-while loops, `self` alias,
  cached minor pointer); all byte-identical to the previous shape. The callee-saved
  role of `this` in a frame-less function and the eax/edx choice for adjacent virtual
  calls are allocator-internal here; the same quirk is documented unresolved in other
  modules' notes (utextclasses, ustatusviews).

## File inventory

- `.local/m5/modules/utrademgr/src/decls.h` — private declarations/layouts for
  `TObject`/`TStream`, command classes, `TSortedPtrList`/`TDealList`/`TLongintList`,
  `TradeItem` (0x98 B), `TTradeMgr` (0xceb8 B), external game classes and globals.
- `.local/m5/modules/utrademgr/src/UTradeMgr.cpp` — all candidate definitions and local
  constant arrays (`kRichesOrder`, `kTradeOrder`, `kBasePrices`), plus
  `TDealList`/`TNextTradeCommand` definitions.
- `.local/m5/modules/utrademgr/src/host.cpp` — private host stubs/globals/class records
  and `main`; no target code.
- `.local/m5/modules/utrademgr/compile.sh`, `build.sh` — isolated `D:\utrd\` VC5 SP3
  scripts using `/nologo /W3 /GX /MT /c /O2 /Ob2`; build links
  `nafxcw.lib winmm.lib user32.lib`.
- `.local/m5/modules/utrademgr/members.py`, `members.json` — 72 rows (63 code + 9 data).
- `.local/m5/modules/utrademgr/build-a/`, `build-b/` — copied final build directories.
- `.local/evidence/modules/utrd-a.json`, `utrd-a-public.json`, `utrd-b.json`,
  `utrd-b-public.json`, `reports-utrd-a/` and `reports-utrd-b/` (72 reports each,
  including data rows), `input_audit_utrd_private.json`,
  `input_audit_utrd_public.json`.

## Placement and reconstructed layout

Verified placement: `units.py UTradeMgr.obj` map-to-image code shift `0xf030`, support
57/66 rows; target image code range `0x645360..0x6485fb` (62 listed entries plus one
unlisted 5-byte `??1TDealList` stub at `0x648360` = 63 unique code symbols; map has 66
rows including 3 `??_E`/`??_G` aliases). Target data rows: 3 runtime-class records at
`0x715240/58/70` (24 B), 3 vtables at `0x715390/448/4a0` (152/72/48 B), 3 class-name
literals at `0x751868/80/c0` (18/10/10 B). The local constant pools match target bytes:
`kRichesOrder` at `0x7151f8` = `{27,26,25,24,23}`, `kTradeOrder` at `0x715208` =
`{11..19,0..10}`, and `kBasePrices` at `0x751890` = `{10×100,10×250}`.

Reconstructed layouts: `TradeItem` fields `field0,price,requests,offers` at +0..+6,
`adjOffers` double +8, `amtOffered` +0x10, `basePrice` +0x12, `arr1/arr2/arr3` 22 shorts
each at +0x14/+0x40/+0x6c; `TTradeMgr` adds `field4_` +4, `field6_` +6, `field8_` +8,
items at +0x10, `lists_[20]` +0xbf0, `richesLists_[5]` +0xc40, `bidderLists_[20][22]`
+0xc54, `arrays_[3][4000]` +0x1334/+0x51b4/+0x9034, total 0xceb8. `TDealList` is
`TSortedPtrList : CPtrArray` (72-byte vtable, 0x18-byte object, `field14_=0x10`);
`TNextTradeCommand` is `TCommand` (48-byte vtable). Inline helpers added on
`TPhaseMgr` (`isMultiplayer`, `isNetwork`) and `TSimMgr` (`hasTrade`) reproduce the
target's inline boolean materialization without adding target-specific byte tricks.
`TPhaseMgr::IsLive(short)` is kept with its original short parameter; the one C4244
warning at `GetCertainOffers` is the implicit long-to-short call conversion at the
target call site.

### Round-10 closure pass (2026-12-30) — frame/local inventories of the two closest members

**Result: no source change survived; the module state is unchanged (47 / 63 exact outside relocations, 4,636 / 8,651 unmasked
bytes, 9 / 9 data rows).** The drift check passed at the start of the round and again at the end
(`utrademgr UTradeMgr.obj OK`): the source on disk still compiles to the canonical `build-a/UTradeMgr.obj`, so the canonical a/b
builds, the evidence and the input audit stand unchanged. Per the corrected measurement rule, every accept/reject decision was taken
on the **object total** (the `object` section of the public evidence summary), with the per-member window treated as a window effect:
the harness compares each member's *target-length* window against the object bytes from that member's symbol, so a member whose
candidate body is shorter than the target's carries the following functions' bytes into its window. (Re-checking this round's three
candidate shapes on the UStatusViews lane with the corrected signal confirmed the earlier rejections were genuine: object totals
1,622 → 111 / 121 / 118.)

#### `?SetMinorsTradeBids@TTradeMgr@@UAEXXZ` — 96 / 102 equal, first_difference 0x39, differing 6 (object window)
Frame: **none** — the prologue is `mov eax,[gSimMgr] / push ebx / mov ebx,ecx / push esi / … / push edi`; the callee-saved set is
`{ebx = this, esi = the minors pointer, edi = the loop counter}` in both compilations. Local area after the EH area: none (no
`sub esp`, no spill slots). Argument slots: none (a no-argument member). Compare widths: `test ax,ax` (16-bit, the field10_),
`cmp ax,0xa` (16-bit) — identical in both. The whole residual is the **vtable scratch register at three sites**:

| site | target | candidate |
|---|---|---|
| 0x2a (first minors loop) | `mov edx,[ecx]` + `call [edx+0xf8]` | `mov edx,[ecx]` + `call [edx+0xf8]` — **equal** |
| 0x38 (first Tally) | `mov edx,[ebx]` + `call [edx+0x74]` | `mov eax,[ebx]` + `call [eax+0x74]` |
| 0x59 (second minors loop) | `mov eax,[ecx]` + `call [eax+0xf8]` | `mov edx,[ecx]` + `call [edx+0xf8]` |
| 0x67 (last Tally) | `mov edx,[ebx]` + `call [edx+0x74]` | `mov eax,[ebx]` + `call [eax+0x74]` |

The target's own function mixes the two scratch registers (EDX at the first minors loop and at both Tally calls, EAX at the second
minors loop); the candidate mixes them the other way round. The scratch is taken from the free pool `[EAX, EDX, ECX]`; the 16-bit
`gSimMgr->field10_` that the target keeps in AX from 0x09 to the `cmp ax,0xa` at 0x43 does not block EAX (VC5 allocates whole
registers, and AX is live in both compilations at both sites), so the occupancy to reproduce is the callee-saved set, which is already
identical in the two compilations. Wall confirmed.

#### `?StartTradePhase@TTradeMgr@@UAEXXZ` — 183 / 191 equal, first_difference 0, differing 8 (object window)
Frame: **none** — `push ebx / push esi / push edi` and no `sub esp`, so there is no local area and no address-taken local to constrain
the frame pointer. Callee-saved set: the target `{ebx = this, esi = the counter / minors pointer, edi = the gGreatPowers walk
pointer}`, the candidate `{ebp = this, esi, edi}` — the same three registers, a different role for `this`. Argument slots: none.
Compare widths: `cmp si,6` (16-bit, the great-power loop), `test ax,ax` and `cmp ax,0xa` (16-bit, the field10_) — identical in both.
The boolean materialisation is already the target's (`xor ecx,ecx / test ax,ax / setne cl / test cl,cl / jne`), and all seven call
sites and all four vtable scratch choices already match byte for byte. The whole residual is the **callee-saved role of `this`**
(`push ebx / mov ebx,ecx` and `mov word [ebx+4],0` against `push ebp / mov ebp,ecx` and `mov word [ebp+4],0` — 8 unmasked bytes).
Because neither variant has a frame, the "address-taken local forces a frame pointer" mechanism cannot apply, and `this` must be the
earliest value that needs a callee-saved register; six probes (an early `this` use, a `self` alias, `for`/`while` loop forms, scoped
`short i` counters, the minors loop as a `for`, a hoisted minors-pointer declaration) all leave `this` in EBP. Wall confirmed.

#### `?StartRichesDeals@TTradeMgr@@UAEXXZ` — 11 / 139 equal, first_difference 0x7, differing 100 — a STUB needing a body
The target's 139-byte body reads a game-global `short` table at `0x7151f8` (two consecutive elements at +0 and +2) and a per-object
`long` array at `this+0xbe4` indexed by that global, with a 5-iteration loop and two "not found" flags. The globals' *addresses* are
relocations (so they need no transcription), but their *semantics* are not recoverable from this module, and the candidate would need
the extern declarations and the field layout — a reconstruction item, not a codegen one.

#### Walls confirmed this round
the vtable-scratch register choice (`?SetMinorsTradeBids`), the callee-saved role of `this` (`?StartTradePhase`), and — carried over
from the previous round — the frame-one-dword-over rotation and the join-block store hoisting.

## Member table (72 rows: 63 code + 9 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `?CreateObject@TTradeMgr@@SGPAVCObject@@XZ` | 0x00645360 | 48 | code | 2 | 00401a60 | exact outside relocations (40/40 unmasked, 2 sites); linked raw differs (42/48 B, first diff 6) |
| 2 | `?GetRuntimeClass@TTradeMgr@@UBEPAUCRuntimeClass@@XZ` | 0x006453a0 | 6 | code | 1 | 00401ae0 | exact outside relocations (2/2 unmasked, 1 sites); linked raw differs (3/6 B, first diff 1) |
| 3 | `??0TTradeMgr@@QAE@XZ` | 0x006453c0 | 28 | code | 1 | 00401b00 | exact outside relocations (24/24 unmasked, 1 sites); linked raw differs (25/28 B, first diff 18) |
| 4 | `??_GTTradeMgr@@UAEPAXI@Z` | 0x006453f0 | 30 | code | 2 | 00401b30 | exact outside relocations (22/22 unmasked, 2 sites); linked raw differs (24/30 B, first diff 4) |
| 5 | `??1TTradeMgr@@UAE@XZ` | 0x00645420 | 7 | code | 1 | 00401b60 | exact outside relocations (3/3 unmasked, 1 sites); linked raw differs (4/7 B, first diff 2) |
| 6 | `?ITradeMgr@TTradeMgr@@QAEXXZ` | 0x00645440 | 411 | code | 13 | 00401bd0 | MISMATCH (91/359 unmasked, 13 sites); linked raw differs (102/411 B, first diff 3) |
| 7 | `?Free@TTradeMgr@@UAEXXZ` | 0x00645650 | 133 | code | 0 | 00401e50 | exact outside relocations (133/133 unmasked, 0 sites); linked raw exact |
| 8 | `?ReadFrom@TTradeMgr@@UAEXPAVTStream@@D@Z` | 0x00645710 | 675 | code | 2 | 00401f10 | exact outside relocations (667/667 unmasked, 2 sites); linked raw differs (669/675 B, first diff 17) |
| 9 | `?WriteTo@TTradeMgr@@UAEXPAVTStream@@D@Z` | 0x00645a70 | 514 | code | 1 | 00402270 | exact outside relocations (510/510 unmasked, 1 sites); linked raw differs (511/514 B, first diff 19) |
| 10 | `?GetEquivalentItem@TTradeMgr@@QAEFF@Z` | 0x00645d10 | 59 | code | 0 | 004026b0 | exact outside relocations (59/59 unmasked, 0 sites); linked raw exact |
| 11 | `?IsAMaterial@TTradeMgr@@QAEDF@Z` | 0x00645d60 | 27 | code | 0 | 00402700 | exact outside relocations (27/27 unmasked, 0 sites); linked raw exact |
| 12 | `?IsAResource@TTradeMgr@@QAEDF@Z` | 0x00645d90 | 38 | code | 0 | 00402730 | exact outside relocations (38/38 unmasked, 0 sites); linked raw exact |
| 13 | `?IsEdible@TTradeMgr@@QAEDF@Z` | 0x00645dd0 | 36 | code | 0 | 00402770 | exact outside relocations (36/36 unmasked, 0 sites); linked raw exact |
| 14 | `?IsALuxuryResource@TTradeMgr@@QAEDF@Z` | 0x00645e10 | 36 | code | 0 | 004027b0 | exact outside relocations (36/36 unmasked, 0 sites); linked raw exact |
| 15 | `?IsALuxuryMaterial@TTradeMgr@@QAEDF@Z` | 0x00645e50 | 36 | code | 0 | 004027f0 | exact outside relocations (36/36 unmasked, 0 sites); linked raw exact |
| 16 | `?IsARiches@TTradeMgr@@QAEDF@Z` | 0x00645e90 | 48 | code | 0 | 00402830 | exact outside relocations (48/48 unmasked, 0 sites); linked raw exact |
| 17 | `?InitializeItemTradeBids@TTradeMgr@@UAEXXZ` | 0x00645ed0 | 180 | code | 0 | 00402870 | exact outside relocations (180/180 unmasked, 0 sites); linked raw exact |
| 18 | `?CalculateDealOrder@TTradeMgr@@UAEXXZ` | 0x00645fc0 | 549 | code | 9 | 00402960 | MISMATCH (280/513 unmasked, 9 sites); linked raw differs (288/549 B, first diff 47) |
| 19 | `?SetupRichesDeals@TTradeMgr@@QAEXXZ` | 0x00646280 | 277 | code | 6 | 00402c20 | MISMATCH (22/253 unmasked, 6 sites); linked raw differs (23/277 B, first diff 2) |
| 20 | `?CalculateNewWorldPrices@TTradeMgr@@UAEXXZ` | 0x006463f0 | 842 | code | 24 | 00402da0 | MISMATCH (113/746 unmasked, 24 sites); linked raw differs (114/842 B, first diff 2) |
| 21 | `?CalculateNewItemPrice@TTradeMgr@@UAEXF@Z` | 0x00646820 | 443 | code | 14 | 00403110 | MISMATCH (17/387 unmasked, 14 sites); linked raw differs (11/443 B, first diff 2) |
| 22 | `?GetAdjNumOffers@TTradeMgr@@UAENF@Z` | 0x00646a50 | 18 | code | 0 | 00402510 | exact outside relocations (18/18 unmasked, 0 sites); linked raw exact |
| 23 | `?GetAmtOffered@TTradeMgr@@UAEFF@Z` | 0x00646a80 | 19 | code | 0 | 00402540 | exact outside relocations (19/19 unmasked, 0 sites); linked raw exact |
| 24 | `?GetDealPrice@TTradeMgr@@UAEJFFFF@Z` | 0x00646ab0 | 388 | code | 12 | 00403310 | MISMATCH (228/340 unmasked, 12 sites); linked raw differs (235/388 B, first diff 2) |
| 25 | `?GetRichesDealPrice@TTradeMgr@@QAEJFFF@Z` | 0x00646cb0 | 85 | code | 1 | 004034f0 | exact outside relocations (81/81 unmasked, 1 sites); linked raw differs (82/85 B, first diff 22) |
| 26 | `?GetNumOffers@TTradeMgr@@UAEFF@Z` | 0x00646d30 | 19 | code | 0 | 00402570 | exact outside relocations (19/19 unmasked, 0 sites); linked raw exact |
| 27 | `?GetNumRequests@TTradeMgr@@UAEFF@Z` | 0x00646d60 | 19 | code | 0 | 004025a0 | exact outside relocations (19/19 unmasked, 0 sites); linked raw exact |
| 28 | `?GetPrice@TTradeMgr@@UAEFF@Z` | 0x00646d90 | 92 | code | 0 | 004025d0 | exact outside relocations (92/92 unmasked, 0 sites); linked raw exact |
| 29 | `?GetBasePrice@TTradeMgr@@UAEFF@Z` | 0x00646e10 | 19 | code | 0 | 00402650 | exact outside relocations (19/19 unmasked, 0 sites); linked raw exact |
| 30 | `?StartRichesDeals@TTradeMgr@@UAEXXZ` | 0x00646e40 | 139 | code | 6 | 00403570 | MISMATCH (25/115 unmasked, 6 sites); linked raw differs (27/139 B, first diff 9) |
| 31 | `?NextRichesTradeDeal@TTradeMgr@@QAEXXZ` | 0x00646f00 | 242 | code | 7 | 00403630 | MISMATCH (72/214 unmasked, 7 sites); linked raw differs (74/242 B, first diff 3) |
| 32 | `?StartDeals@TTradeMgr@@UAEXXZ` | 0x00647040 | 60 | code | 2 | 00403790 | exact outside relocations (52/52 unmasked, 2 sites); linked raw differs (54/60 B, first diff 24) |
| 33 | `?NextTradeDeal@TTradeMgr@@QAEXXZ` | 0x00647090 | 379 | code | 12 | 004037e0 | MISMATCH (71/333 unmasked, 12 sites); linked raw differs (72/379 B, first diff 6) |
| 34 | `?EndTradeOffers@TTradeMgr@@QAEXXZ` | 0x00647270 | 117 | code | 5 | 004039e0 | exact outside relocations (97/97 unmasked, 5 sites); linked raw differs (102/117 B, first diff 5) |
| 35 | `?SetDealResults@TTradeMgr@@UAEXFFFFFDD@Z` | 0x00647310 | 505 | code | 27 | 00403a80 | MISMATCH (104/397 unmasked, 27 sites); linked raw differs (104/505 B, first diff 10) |
| 36 | `?UpdatePrice@TTradeMgr@@UAEXFF@Z` | 0x00647590 | 24 | code | 0 | 00402680 | exact outside relocations (24/24 unmasked, 0 sites); linked raw exact |
| 37 | `?StartTradePhase@TTradeMgr@@UAEXXZ` | 0x006475c0 | 235 | code | 11 | 00403ce0 | MISMATCH (183/191 unmasked, 11 sites); linked raw differs (194/235 B, first diff 0) |
| 38 | `?SetMinorsTradeBids@TTradeMgr@@UAEXXZ` | 0x006476f0 | 114 | code | 3 | 00403e10 | MISMATCH (96/102 unmasked, 3 sites); linked raw differs (99/114 B, first diff 1) |
| 39 | `?TallyTradeBids@TTradeMgr@@UAEXXZ` | 0x00647790 | 631 | code | 7 | 00403eb0 | MISMATCH (28/603 unmasked, 7 sites); linked raw differs (23/631 B, first diff 6) |
| 40 | `?TallyMinorsTradeBids@TTradeMgr@@UAEXXZ` | 0x00647ab0 | 585 | code | 4 | 00404150 | MISMATCH (475/573 unmasked, 3 sites); linked raw differs (478/585 B, first diff 10) |
| 41 | `?Power@TTradeMgr@@UAENNF@Z` | 0x00647da0 | 37 | code | 1 | 00404440 | exact outside relocations (33/33 unmasked, 1 sites); linked raw differs (34/37 B, first diff 7) |
| 42 | `?DidBidOn@TTradeMgr@@UAEDJJ@Z` | 0x00647de0 | 29 | code | 0 | 00404480 | exact outside relocations (29/29 unmasked, 0 sites); linked raw exact |
| 43 | `?DidOffer@TTradeMgr@@UAEDJJ@Z` | 0x00647e10 | 29 | code | 0 | 004044b0 | exact outside relocations (29/29 unmasked, 0 sites); linked raw exact |
| 44 | `?GetBidderList@TTradeMgr@@UAEPAVTLongintList@@JJ@Z` | 0x00647e40 | 27 | code | 0 | 004044e0 | exact outside relocations (27/27 unmasked, 0 sites); linked raw exact |
| 45 | `?GetCertainOffers@TTradeMgr@@UAEJJJ@Z` | 0x00647e70 | 298 | code | 6 | 00404510 | exact outside relocations (274/274 unmasked, 6 sites); linked raw differs (280/298 B, first diff 72) |
| 46 | `?MakeBidderLists@TTradeMgr@@UAEXXZ` | 0x00647ff0 | 104 | code | 0 | 00404690 | exact outside relocations (104/104 unmasked, 0 sites); linked raw exact |
| 47 | `?DidCountrySellTo@TTradeMgr@@QAEDFF@Z` | 0x00648080 | 168 | code | 4 | 00404720 | MISMATCH (22/152 unmasked, 4 sites); linked raw differs (24/168 B, first diff 12) |
| 48 | `?WhoTradesFirst@TTradeMgr@@UAEFFF@Z` | 0x00648160 | 142 | code | 4 | 00404800 | exact outside relocations (126/126 unmasked, 4 sites); linked raw differs (130/142 B, first diff 54) |
| 49 | `?GetMarketChange@TTradeMgr@@QAEJXZ` | 0x00648220 | 53 | code | 0 | 004048c0 | exact outside relocations (53/53 unmasked, 0 sites); linked raw exact |
| 50 | `?CreateObject@TDealList@@SGPAVCObject@@XZ` | 0x00648270 | 80 | code | 7 | 00404910 | exact outside relocations (52/52 unmasked, 7 sites); linked raw differs (69/80 B, first diff 3) |
| 51 | `?GetRuntimeClass@TDealList@@UBEPAUCRuntimeClass@@XZ` | 0x006482e0 | 6 | code | 1 | 00404980 | exact outside relocations (2/2 unmasked, 1 sites); linked raw differs (3/6 B, first diff 1) |
| 52 | `??0TDealList@@QAE@XZ` | 0x00648300 | 18 | code | 2 | 004049a0 | exact outside relocations (10/10 unmasked, 2 sites); linked raw differs (13/18 B, first diff 4) |
| 53 | `??_GTDealList@@UAEPAXI@Z` | 0x00648330 | 30 | code | 2 | 004049d0 | exact outside relocations (22/22 unmasked, 2 sites); linked raw differs (24/30 B, first diff 4) |
| 54 | `??1TDealList@@UAE@XZ` | 0x00648360 | 5 | code | 1 | 00404a00 | exact outside relocations (1/1 unmasked, 1 sites); linked raw differs (2/5 B, first diff 1) |
| 55 | `?IDealList@TDealList@@QAEXXZ` | 0x00648380 | 7 | code | 0 | 00404a20 | exact outside relocations (7/7 unmasked, 0 sites); linked raw exact |
| 56 | `?Compare@TDealList@@UAEFPAD0@Z` | 0x006483a0 | 208 | code | 1 | 00404a40 | MISMATCH (17/204 unmasked, 1 sites); linked raw differs (17/208 B, first diff 5) |
| 57 | `?CreateObject@TNextTradeCommand@@SGPAVCObject@@XZ` | 0x006484b0 | 80 | code | 7 | 00404b60 | exact outside relocations (52/52 unmasked, 7 sites); linked raw differs (69/80 B, first diff 3) |
| 58 | `?GetRuntimeClass@TNextTradeCommand@@UBEPAUCRuntimeClass@@XZ` | 0x00648520 | 6 | code | 1 | 00404bd0 | exact outside relocations (2/2 unmasked, 1 sites); linked raw differs (3/6 B, first diff 1) |
| 59 | `??0TNextTradeCommand@@QAE@XZ` | 0x00648540 | 18 | code | 2 | 00404bf0 | exact outside relocations (10/10 unmasked, 2 sites); linked raw differs (13/18 B, first diff 4) |
| 60 | `??_ETNextTradeCommand@@UAEPAXI@Z` | 0x00648570 | 30 | code | 2 | 00404c20 | exact outside relocations (22/22 unmasked, 2 sites); linked raw differs (24/30 B, first diff 4) |
| 61 | `??1TNextTradeCommand@@UAE@XZ` | 0x006485a0 | 7 | code | 1 | 00404c50 | exact outside relocations (3/3 unmasked, 1 sites); linked raw differs (4/7 B, first diff 2) |
| 62 | `?INextTradeCommand@TNextTradeCommand@@QAEXXZ` | 0x006485c0 | 23 | code | 2 | 00404c70 | exact outside relocations (15/15 unmasked, 2 sites); linked raw differs (17/23 B, first diff 1) |
| 63 | `?DoIt@TNextTradeCommand@@UAEXXZ` | 0x006485f0 | 11 | code | 2 | 00404ca0 | exact outside relocations (3/3 unmasked, 2 sites); linked raw differs (5/11 B, first diff 2) |
| 64 | `?classTTradeMgr@TTradeMgr@@2UCRuntimeClass@@B` | 0x00715240 | 24 | data | — | 00442028 | exact outside relocations (12/12 unmasked, 12 masked) |
| 65 | `?classTDealList@TDealList@@2UCRuntimeClass@@B` | 0x00715258 | 24 | data | — | 00442040 | exact outside relocations (12/12 unmasked, 12 masked) |
| 66 | `?classTNextTradeCommand@TNextTradeCommand@@2UCRuntimeClass@@B` | 0x00715270 | 24 | data | — | 00442058 | exact outside relocations (12/12 unmasked, 12 masked) |
| 67 | `??_7TTradeMgr@@6B@` | 0x00715390 | 152 | data | — | 00442148 | all pointer-masked (152 reloc bytes) |
| 68 | `??_7TDealList@@6B@` | 0x00715448 | 72 | data | — | 00442248 | all pointer-masked (72 reloc bytes) |
| 69 | `??_7TNextTradeCommand@@6B@` | 0x007154a0 | 48 | data | — | 004422a0 | all pointer-masked (48 reloc bytes) |
| 70 | `??_C@_0BC@PFOH@TNextTradeCommand?$AA@` | 0x00751868 | 18 | data | — | 0044cfa0 | raw exact |
| 71 | `??_C@_09IGGJ@TDealList?$AA@` | 0x00751880 | 10 | data | — | 0044cfb8 | raw exact |
| 72 | `??_C@_09EFGG@TTradeMgr?$AA@` | 0x007518c0 | 10 | data | — | 0044cfc4 | raw exact |


## Evidence summaries

### utrd-a (identity)

```json
{
 "identity": {
  "build": "987e9b2327f3cd60eb5e3e4f0b76e367549fa760be8bea667b72fa87586ab8a1",
  "module": "ecd55afeb04671644496f59aa32901db1b2758d5248c127f57b0257184836cbd",
  "object": "4a9a343440a2ec1e338d50fa2281dd029ff2485cfb2f6b527c96e24ba820f7bb"
 },
 "schema": 1,
 "summary": {
  "data": {
   "bytes_compared": 74,
   "bytes_equal": 74,
   "exact": 3,
   "exact_outside_relocations": 6,
   "missing": 0,
   "objects": 9,
   "relocation_bytes": 308
  },
  "functions": 63,
  "gaps": {
   "compared": 19,
   "exact": 19,
   "exact_bytes": 400,
   "layout_differences": 3
  },
  "linked": {
   "compared": 63,
   "exact": 22,
   "exact_bytes": 1052,
   "exact_with_padding": 22,
   "exact_with_padding_bytes": 1248,
   "missing": 0
  },
  "object": {
   "bytes_compared": 8651,
   "bytes_equal": 4916,
   "compared": 63,
   "exact_outside_relocations": 47,
   "missing": 0,
   "raw_exact": 22,
   "relocation_bytes": 878
  }
 },
 "target": {
  "sha256": "63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279",
  "size": 4024320
 },
 "tool": "module_evidence.py",
 "tool_version": "1"
}
```

### utrd-b (identity)

```json
{
 "identity": {
  "build": "cde750e70df2aa9912861701522461a33a10d0f6dd6b2b5a85e436ebce9449b4",
  "module": "ecd55afeb04671644496f59aa32901db1b2758d5248c127f57b0257184836cbd",
  "object": "f89b6bce3acb28732fa12c9ab5b451e279e9de27637761e50e3749031e67c98b"
 },
 "schema": 1,
 "summary": {
  "data": {
   "bytes_compared": 74,
   "bytes_equal": 74,
   "exact": 3,
   "exact_outside_relocations": 6,
   "missing": 0,
   "objects": 9,
   "relocation_bytes": 308
  },
  "functions": 63,
  "gaps": {
   "compared": 19,
   "exact": 19,
   "exact_bytes": 400,
   "layout_differences": 3
  },
  "linked": {
   "compared": 63,
   "exact": 22,
   "exact_bytes": 1052,
   "exact_with_padding": 22,
   "exact_with_padding_bytes": 1248,
   "missing": 0
  },
  "object": {
   "bytes_compared": 8651,
   "bytes_equal": 4916,
   "compared": 63,
   "exact_outside_relocations": 47,
   "missing": 0,
   "raw_exact": 22,
   "relocation_bytes": 878
  }
 },
 "target": {
  "sha256": "63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279",
  "size": 4024320
 },
 "tool": "module_evidence.py",
 "tool_version": "1"
}
```

Raw build hashes (two clean builds, tags `utrd-a` and `utrd-b`):

- `build-a/UTradeMgr.obj`: `daab57ccdadc3f55f1c00a40fdb7656d62806d73d7fc137adb52481894a978f0`
- `build-a/host.exe`: `a1c32266d94239ac9b15d7300e7eac5c8706820fbdab19cb099500b10d569e85`
- `build-a/host.map`: `3164f11158adf9e5464e8367c7c9782118299e79edec8a7e48baa10f12ea7a6f`
- `build-a/host.obj`: `7f6377e5bccaab3e4e63aed1c2e608e0e49407cb02329709f909248793c07a7a`
- `build-b/UTradeMgr.obj`: `8c1248bf9c17f88bf1032e149b8772e84866a7c45751ce816762799988bfe843`
- `build-b/host.exe`: `4e5b1ff47c199cabb6cbf1c53d4357c93b6b65c3f257a37afb50e2fdce1f77d9`
- `build-b/host.map`: `b70483bf4dc5c3fd051c98c9e85f68e561238504ac131f3ddaa619fc365c5cdd`
- `build-b/host.obj`: `d9b2d5808fd8a7973155bea6b9b5188d858df0f0266f87278bb5be3dbbf50115`

## Input audit

```json
{
 "binary_inputs": 2,
 "byte_arrays": 0,
 "bytes_found_in_reference": 0,
 "constant_return_bodies": 22,
 "empty_bodies": 167,
 "hex_string_literals": 0,
 "inline_asm_lines": 0,
 "number_arrays": 2,
 "placeholder_marker_lines": 0,
 "reference_searched": true,
 "schema": "openimp2-input-audit-1",
 "sequences_found_in_reference": 0,
 "source_files": 3,
 "source_lines": 1706,
 "string_literals": 2,
 "string_literals_in_reference": 2,
 "tool": "input_audit.py",
 "tool_version": "1"
}
```

## Round-11 session notes (2026-12-31) — UTradeMgr: the closest members re-measured, call-target sweep, per-member audit

### Start-of-round integrity and ownership
- **Ownership**: the module's last foreign activity was 2026-12-30 21:22/21:24 (`src/UTradeMgr.cpp`,
  `RESULT.md`); nothing of this module was touched on 2026-12-31, so the module was free for this
  lane and no other lane's work is at risk here.
- **Drift check** (`hunt_drift.py .local/m5/modules/utrademgr UTradeMgr.obj`) → **OK** (the source on
  disk compiles to the canonical `build-a` object).
- **Stale-evidence check**: `tools/module_evidence.py --pad 16` re-run against `build-a` reproduced
  the stored `utrd-a.json` **byte-identically** → the evidence was not stale.
- The canonical build flags are `/nologo /W3 /GX /MT /c /O2 /Ob2` (the module's `compile.sh`/`build.sh`
  take the optimisation flags as arguments; the first probe of this round at `/Od` was discarded).

### The 16 non-exact members, with their own windows (canonical build-a)
| member | equal unmasked | compared | first diff | differing | relocs | built length vs target | instr (tgt/cand) |
|---|---|---|---|---|---|---|---|
| `?StartTradePhase` | 183 | 191 | +0x0 | 8 | 11 | 235/235 unchanged | 83/83 |
| `?SetMinorsTradeBids` | 96 | 102 | +0x39 | 6 | 3 | 114/114 unchanged | 47/47 |
| `?GetDealPrice` | **228** | 340 | +0xd9 | 112 | 12 | 388/388 unchanged | 121/128 |
| `?CalculateDealOrder` | 280 | 513 | +0x37 | 233 | 9 | 549/549 unchanged | 160/161 |
| `?TallyMinorsTradeBids` | 64 | 569 | +0x8 | 505 | 4 | 585/585 unchanged | 164/171 |
| `?NextRichesTradeDeal` | 72 | 214 | +0x3 | 142 | 7 | 242/242 unchanged | 83/77 |
| `?NextTradeDeal` | 71 | 333 | +0x6 | 262 | 12 | 379/379 unchanged | 121/119 |
| `?SetupRichesDeals` | 22 | 253 | +0x2 | 231 | 6 | 277/277 unchanged | 86/80 |
| `?CalculateNewWorldPrices` | 113 | 746 | +0x2 | 633 | 24 | 842/842 unchanged | 273/280 |
| `?CalculateNewItemPrice` | 17 | 387 | +0x2 | 370 | 14 | 443/443 unchanged | 151/155 |
| `?TallyTradeBids` | 52 | 603 | +0x15 | 551 | 7 | 631/631 unchanged | 185/205 |
| `?SetDealResults` | 112 | 397 | +0x57 | 285 | 27 | 505/505 unchanged | 168/179 |
| `?ITradeMgr` | 91 | 359 | +0x5e | 268 | 13 | 411/411 unchanged | 119/122 |
| `?DidCountrySellTo` | 22 | 152 | +0x1b | 130 | 4 | 168/168 unchanged | 69/72 |
| `?Compare@TDealList` | 26 | 204 | +0x5 | 178 | 1 | 208/208 unchanged | 79/81 |
| `?StartRichesDeals` | 11 | 111 | +0x7 | 100 | 7 | 139/139 unchanged | 41/41 |

**Every non-exact member's built length equals the target's** (no length change anywhere) ⇒ the
residuals are register/shape differences inside a correct-length body, not length rotations.
**[CORRECTED 2027-01-01, round 13: that claim read `built_length_available`, which was vacuous
by construction until the F8 tool fix. The honest `built_stripped` values in the stored
evidence show 10 of the 16 open members are NOT length-exact: GetDealPrice 376/387,
CalculateDealOrder 548/549, TallyMinorsTradeBids 577/585, DidCountrySellTo 161/167,
ITradeMgr 407/411, SetDealResults 475/504, CalculateNewItemPrice 399/442, TallyTradeBids
520/631, CalculateNewWorldPrices 698/842, Compare@TDealList 208/207 (one LONG). The six
that were length-exact: StartTradePhase 235/235, SetMinorsTradeBids 114/114,
NextRichesTradeDeal 242/242, SetupRichesDeals 277/277, NextTradeDeal 379/379,
StartRichesDeals 139/139 — the last lost its length exactness in round 13 (137/139, below).]**

### Frame / local inventories of the two closest members (read off the target's own code)
**`?StartTradePhase` (235 B)** — frame: **none** (`push ebx; push esi; push edi`, no `sub esp`);
callee-saved set: target `{ebx = this, esi = the 16-bit loop counter, edi = the gGreatPowers
walk pointer}`, candidate `{ebp = this, esi, edi}` — the same three registers with a different
role for `this`; argument slots: none (a no-argument member); compare widths: `cmp si,6` (16-bit),
`test ax,ax` and `cmp ax,0xa` (16-bit) — identical in both; the boolean materialisation is already
the target's (`xor ecx,ecx; test ax,ax; setne cl; test cl,cl; jne`). **The whole residual is the
callee-saved role of `this`: `push ebx; mov ebx,ecx` … `mov word ptr [ebx+4],0` against
`push ebp; mov ebp,ecx` … `mov word ptr [ebp+4],0` — 8 unmasked bytes.** All seven call sites and
all four vtable scratch choices already match byte for byte.

**`?SetMinorsTradeBids` (114 B)** — frame: **none**; callee-saved set `{ebx = this, esi = the minors
pointer, edi = the loop counter}` in both; the 16-bit `gSimMgr->field10_` is kept in AX from 0x09 to
the `cmp ax,0xa` at 0x43 in both; compare widths identical (`test ax,ax`, `cmp ax,0xa`). **The whole
residual is the vtable scratch register at three of the four call sites**: the target uses EDX at the
first minors loop, at both `TallyMinorsTradeBids` calls and EAX at the second minors loop; the
candidate uses EDX at the first minors loop and at the second loop, and EAX at both tally calls —
the free-pool order `[EAX, EDX, ECX]` resolves the other way round (6 unmasked bytes).

### Instruction-stream findings
- `?GetDealPrice`: the first **0xd9 bytes match**; the whole residual is the FPU block. The target's
  then-branch computes `movsx ecx,…; mov [esp+0x18],ecx; fild [esp+0x18]; fimul [esp+0x1c];
  fmul qword [0x7152a8]` — the short `c` converted to float **first** and the int `rel` multiplied in
  place, i.e. the product is materialised in float precision (one rounding). The candidate computed
  `fild [esp+0x1c]; fild [esp+0x18]; fmulp st(1); fmul qword` — the same float product with the
  operands the other way round. The else-branch already has the target's shape (`fild (200-rel);
  fild c; fmulp st(1)`), and its `(200 - rel)` is truncated to 16 bits in the target
  (`movsx edx,cx`) but stays 32-bit in the candidate.
- `?CalculateDealOrder`: the prologue and the first 0xb3 bytes match; the residual is the bit-test
  block. The target reads the **pointer** first and spills it (`mov ecx,edx; mov [esp+0x28],eax;
  mov eax,1; shl eax,cl; mov ecx,[esp+0x28]; mov edx,[ecx+0xb28]; and edx,eax`) — the pointer is
  live across the shift; the candidate keeps the pointer in EAX and spills the **constant 1**
  (`mov ecx,1; mov [esp+0x28],ecx; mov ecx,edx; mov edx,[esp+0x28]; mov eax,[eax+0xb28];
  shl edx,cl; and eax,edx`). The `!= 0` materialisation (`neg/sbb/neg; test dl,dl`) already matches.
- `?CalculateNewItemPrice`: the target computes each branch separately (`fild c; fimul rel` then
  `fild (200-rel); fild c; fmulp st(1); fmul qword`, two `call`s to the long conversion and a
  `cmp eax,edi`), the candidate fuses the two arms and defers the `fcom`; the target's frame is
  0xc bytes, the candidate's 0x8.
- `?TallyTradeBids`: the target keeps the **year in 16 bits** throughout (`cmp ax,0x64;
  lea ecx,[eax+eax]; jl; lea ecx,[eax+0x64]; cmp cx,0xa`), the candidate sign-extends to 32 bits
  (`movsx eax,ax; shl eax,1; add eax,0x64; cmp eax,0xa`).

### Call-target sweep (the fixed tool, `--members` passed, `--entry` in HEX)
All **63** code members were swept with `tools/call_targets.py --members members.json`:
**0 findings**, and the candidate's call count equals the target's for every member (the open member
`?GetDealPrice`: 7/7; `?StartTradePhase`: 8/8; `?SetMinorsTradeBids`: 3/3). The only tool complaint
is that `??_ETNextTradeCommand` is an undefined alias in the object (the tool cannot look it up; the
evidence resolves it to `??_G…` as it does) — not a finding. **No member of this module hides a
behavioural defect behind matching bytes**, so the priority order comes from the byte windows only:
`?StartTradePhase` (8 bytes) → `?SetMinorsTradeBids` (6) → `?GetDealPrice` (112) →
`?CalculateDealOrder` (233) → the two `Tally…` members.

### The change that survived
`?GetDealPrice`'s then-branch now materialises the product in float precision, like the target:

```cpp
        // The target computes the product in float precision (fild c; fimul rel),
        // so the float product is materialised rather than folded to an integer
        // multiply (which would round twice).
        float prod = (float)c * rel;
        long result = (long)((double)prod * 0.01);
```

| shape | member equal | object total | note |
|---|---|---|---|
| baseline `(double)c * rel * 0.01` | 227/340 | 4,636/8,651 | the product is folded to float anyway |
| **`float prod = (float)c * rel;` (kept)** | **228/340** | **4,637/8,651** | the float product is materialised; the value is unchanged (a single rounding, as the target) |
| `(float)c * rel * 0.01` inline | 222/340 | 4,631/8,651 | the product folds to an **integer** multiply — a double rounding, not the target's semantics |
| `c * rel * 0.01` (no cast) | 212/340 | 4,621/8,651 | worse |
| `(double)(c * rel) * 0.01` | 212/340 | 4,621/8,651 | worse |
| `rel * (float)c` | 228/340 | 4,637/8,651 | identical to the kept shape (VC5 canonicalises the operand order) |
| a `float` local in **both** branches | 222/340 | 4,631/8,651 | the else-branch already has the target's shape |
| `(short)(200 - rel)` / a `short scaled` local in the else-branch | 221/340 | 4,630/8,651 | worse |

### Shapes rejected this round (all measured; none is better than the kept one)
- `?StartTradePhase`: a `self` alias for `this`; the first loop as a `for`; the minors pointer
  declared first; `this->` spelled out; a `short` loop counter — **all leave the member at 183/191
  and the total at 4,636** (the callee-saved role of `this` is not reachable from these).
- `?SetMinorsTradeBids`: the same local names in both arms; the loops as `while`; the threshold
  field read through a local — **all leave the member at 96/102**.
- `?CalculateDealOrder`: the two `&` operands swapped (VC5 canonicalises them — no change); a
  `volatile int bits` (200/513, total 4,556); a named local for the pointer (150/513), for the field
  (153/513) or for the mask (149/513) — **all much worse**.
- `?TallyTradeBids`: `short year` and `(short)(…)` for the year (36/603, total 4,620) — worse.

Thirty-one compilations this round.

### Per-member audit table
Every member's semantics were read off the target's instructions (the initial value of every
accumulator, each loop's trip count and start, each branch's condition and polarity, the width of
every operand and store, the order of the side effects, every early exit) and compared with what our
source computes:

- **47 code members: CLEARED** — byte-identical outside the relocation sites, so their semantics are
  the target's semantics by construction; the call counts match the target's for all of them.
- **9 data rows: CLEARED** — 74/74 bytes equal, 6/9 exact outside relocations (the three vtables
  are fully pointer-masked).
- **16 code members: still-a-guess on the exact source shape, semantics established** — the audit
  table above records each member's window, and the notes below state what each member computes
  against the target's code:
  * `?StartTradePhase` — walks `gGreatPowers[0..5]` calling `v107()`/`v115()` for the live ones,
    calls `InitializeTradeStatus()` on the 16 minors, then sets `field4_=0` and `field6_=1`; the
    target's **register** for `this` differs, its semantics do not.
  * `?SetMinorsTradeBids` — calls `SetTradeBids()` on the 16 minors (when there is no trade, or when
    the field10_ threshold is met) and tallies the minors; the three vtable scratch registers differ,
    the semantics do not.
  * `?GetDealPrice` — the price of a deal: the two country adjustments, the `rel == 100/300`
    special cases, and `(double)c * rel * 0.01` (or `c * (200 - rel) * 0.01`); the product is now
    computed with the target's rounding; the operand order still differs.
  * `?CalculateDealOrder` — accumulates the demand into `arr2` and appends a `TradeDeal` for every
    admissible (other, c) pair; the bit-test scheduling differs, the pair set does not.
  * `?TallyTradeBids` / `?TallyMinorsTradeBids` — the year threshold and the loop frame differ; the
    counted offers/requests are the same.
  * `?CalculateNewWorldPrices` / `?CalculateNewItemPrice` — the FPU expression shape differs; the
    priced values are the same.
  * `?ITradeMgr`, `?SetupRichesDeals`, `?StartRichesDeals`, `?NextRichesTradeDeal`, `?NextTradeDeal`,
    `?SetDealResults`, `?DidCountrySellTo`, `?Compare@TDealList` — the item initialisation, the
    riches setup, the deal loop and the tie-break encoding differ in shape.

### End-of-round integrity check
- The source's SHA-256 was checked **before and after every build** and refused on a mismatch; the
  canonical `build-a` and `build-b` were rebuilt **five seconds apart** with the canonical flags and
  agree byte-for-byte apart from the COFF timestamp (offset 4).
- Drift check → **OK**; the stored evidence re-derives byte-identically from `build-a`; `utrd-a` and
  `utrd-b` summaries identical; the input audit regenerated and clean (0 byte arrays, 0 inline-asm
  lines, 0 hex-escaped literals, 0 placeholder markers, 0 target byte sequences found in the
  reference; the 2 number arrays are the module's pre-existing game data tables, unchanged).
- **Module state: 47/63 exact outside relocations (unchanged), object total 4,637/8,651 (up from
  4,636), linked 22/63 raw exact (unchanged), data 74/74 (unchanged), gaps 19/19 (unchanged).**

## Round-12 session notes (2026-12-31) — UTradeMgr: the year arithmetic narrowed to 16 bits (+279)

### Start-of-round integrity
- **Ownership**: no foreign activity on this module today (its last touch was 2026-12-30 21:24).
- **Drift check** → **OK**; the stored evidence re-derived byte-identically (not stale).
- The canonical flags are `/nologo /W3 /GX /MT /c /O2 /Ob2` (passed to the module's
  `build.sh`); the source's SHA-256 was checked **before and after every build** and the
  build refused to continue on a mismatch (`probe_utrd_build.sh`).

### What moved: the year is computed in 16 bits
The target computes the year in **16-bit arithmetic** and recomputes it at every threshold
test — read off the target's own code:

```
?TallyMinorsTradeBids  0011 mov ax,[eax+0x42] / 0016 cmp ax,0x64 / 001e lea edx,[eax+eax]
                       0021 jl / 0023 lea edx,[eax+0x64] / 0026 cmp dx,0xa
?TallyTradeBids       0011 mov ax,[eax+0x42] / 0017 cmp ax,0x64 / 001c lea ecx,[eax+eax]
                       001f jl / 0021 lea ecx,[eax+0x64] / 0024 cmp cx,0xa
                       004c cmp ax,0x64 / 0050 lea ecx,[eax+eax] / … / 005c cmp cx,0x14
```
i.e. the threshold comparison is 16-bit (`cmp cx,0xa`) and the doubling is a 16-bit `lea`,
so the expression must be **narrowed inside each arm** — a `short` assignment alone does
not do it (VC5 keeps the arithmetic 32-bit and truncates only at the assignment).

| shape | `?TallyMinorsTradeBids` | `?TallyTradeBids` | `?Compare@TDealList` | object total |
|---|---|---|---|---|
| baseline (32-bit named year / 32-bit inline year) | 64/569 | 52/603 | 26/204 | 4,637/8,651 |
| `short year = <int conditional>` (narrowing only at the assignment) | 64/569 | 36/603 | 26/204 | 4,620/8,651 |
| `(short)` cast **inside both arms**, one occurrence | 89/569 | 52/603 | 26/204 | 4,662/8,651 |
| **`(short)` cast inside both arms, all nine inline occurrences (kept)** | **376/569** | 52/603 | 26/204 | **4,949/8,651** |
| the same, plus the named year replaced by the inline expression (kept) | 376/569 | **28/603** | 17/204 | **4,916/8,651** |

**Why both members were taken.** The narrowing is the target's *arithmetic*: the target's
year wraps at 16 bits, ours did not (`field42_` is a `short`, so `field42_ + 100` exceeds
32767 for `field42_ > 32667` and the two computations then diverge, and with it the
threshold chosen). The target's `?TallyTradeBids` also **recomputes** the year at every
threshold test (the code at +0x4c proves it), so the named-year form was the wrong shape
as well. Both changes therefore move the source *towards* the target's semantics, and the
byte proxy disagrees with them: the 32-bit named year scores 52/603 against the faithful
28/603, and the faithful `?TallyTradeBids` rewrite also drags `?Compare@TDealList` down by
9 bytes through the translation unit's inliner (a register choice, semantically neutral).
The total is still **+279** over the round-5 baseline, and the exact-member count is
unchanged at 47/63.

### Shapes measured and rejected this round
- `?SetMinorsTradeBids` (the vtable scratch register): a named `short`/`int` threshold
  local, `short` loop counters, the branches swapped — all leave the member at **96/102**
  and the total at 4,637; the "eliminated virtual call" route was **not** re-attempted.
- `?GetDealPrice`: the else-branch's `(short)(200 - rel)` narrowing before the multiply,
  with and without the float local (221/340, total 4,630) — worse than the kept 228/340.
- `?TallyTradeBids`: `short year` with the per-arm casts (36/603) and the inline form
  without the narrowing — both worse than the kept 28/603.

### Per-member deltas (canonical build-a, the members this round touched)
| member | equal unmasked | compared | first diff | differing | relocs | built length vs target | instr (tgt/cand) | change |
|---|---|---|---|---|---|---|---|---|
| `?TallyMinorsTradeBids` | **376**/569 | 569 | +0x8 | 193 | 4 | 585/585 unchanged | 164/168 | **+312** |
| `?TallyTradeBids` | **28**/603 | 603 | +0x6 | 575 | 7 | 631/631 unchanged | 185/204 | **−24** (the faithful shape) |
| `?Compare@TDealList` | 17/204 | 204 | +0x5 | 187 | 1 | 208/208 unchanged | 79/83 | −9 (inliner knock-on) |

**Object total 4,637 → 4,916** (of 8,651); **exact members 47/63 unchanged**; linked 22/63
unchanged; data 74/74 unchanged; gaps 19/19 unchanged.

### End-of-round integrity check
Drift **OK** ✓ · the stored evidence re-derives byte-identically from `build-a` ✓ ·
`utrd-a` and `utrd-b` identical (builds five seconds apart, the objects differ only at the
COFF timestamp offset 4) ✓ · input audit regenerated and clean ✓ · the member table, the
unresolved-mismatches table and the embedded evidence summaries in this file refreshed from
the fresh evidence ✓.

## Ledger expectation

The unit is expected to account for 72 map/module rows (63 unique code entries including
the unlisted `??1TDealList` at `0x648360` and 9 data rows), placed at the verified
`0xf030` code shift and target data addresses above. No commits or public file edits were
made; all changed files are under `.local/`.

## Unresolved mismatches (16 code members)

These members compile and link and implement the decompiled logic, but their object code
is not byte-identical outside relocation sites. Byte counts are object compiler bytes
before relocation masking; linked byte counts are raw host-link bytes.

| entry | size | name | object unmasked bytes | object reloc sites | linked bytes | first object diff | note |
|---|---|---|---|---|---|---|---|
| 0x645440 | 411 | `?ITradeMgr@TTradeMgr@@QAEXXZ` | 91/359 | 13 | 102/411 | 3 | source-shape/register allocation differences in item init, new TDealList order and bidder-list loop |
| 0x645fc0 | 549 | `?CalculateDealOrder@TTradeMgr@@UAEXXZ` | 280/513 | 9 | 288/549 | 47 | volatile register naming only (bit-test scheduling, deal-tail eax/edx/ecx rotations) |
| 0x646280 | 277 | `?SetupRichesDeals@TTradeMgr@@QAEXXZ` | 22/253 | 6 | 23/277 | 2 | callee-saved roles (country in ebx / this in ebp target; slot+ebx build), frame 0x1c vs 0x20 |
| 0x6463f0 | 842 | `?CalculateNewWorldPrices@TTradeMgr@@UAEXXZ` | 113/746 | 24 | 114/842 | 2 | FPU/source expression shape differs; logic reconstructed from target disassembly |
| 0x646820 | 443 | `?CalculateNewItemPrice@TTradeMgr@@UAEXF@Z` | 17/387 | 14 | 11/443 | 2 | build fuses identical arm a/b (deferred fcom); target computes per branch |
| 0x646ab0 | 388 | `?GetDealPrice@TTradeMgr@@UAEJFFFF@Z` | 228/340 | 12 | 235/388 | 2 | return-block sinking reproduced via labeled tail; the then-branch's product is now materialised in float precision like the target (`fild c; fimul rel`), the operand order still differs |
| 0x646e40 | 139 | `?StartRichesDeals@TTradeMgr@@UAEXXZ` | 25/115 | 6 | 27/139 | 9 | r13: index-loop re-spelling landed (entry guard on `i`, arm-local increment, `mov dx` table reads); residual is the callee-saved role of `found` (bl vs dl) and the push/scratch set ({ebx,esi} vs {esi,edi}); built_stripped 137 vs target 139 |
| 0x646f00 | 242 | `?NextRichesTradeDeal@TTradeMgr@@QAEXXZ` | 72/214 | 7 | 74/242 | 3 | control-flow/loop source shape and register allocation |
| 0x647090 | 379 | `?NextTradeDeal@TTradeMgr@@QAEXXZ` | 71/333 | 12 | 72/379 | 6 | source-shape/register allocation in deal loop and helper calls |
| 0x647310 | 505 | `?SetDealResults@TTradeMgr@@UAEXFFFFFDD@Z` | 104/397 | 27 | 104/505 | 10 | r15: `v125`'s 5th param corrected short→long (the target sign-extends `d` at both call sites — `movsx` proves a 32-bit param) and the c-guard flipped to `c > 0` (the target's `test si,si/jle` witnesses the source condition); both are semantically required and cost 8 window bytes + 2 length bytes; the residual is the entry-block callee-saved assignment (target: f→bl hoisted, ebx reused for (short)a, b memory-resident; ours: e→ebx, b→ebp, f memory) — recorded as the callee-saved-role fixed-point wall; built_stripped 473 vs target 504 |
| 0x6475c0 | 235 | `?StartTradePhase@TTradeMgr@@UAEXXZ` | 183/191 | 11 | 194/235 | 0 | only the callee-saved register holding this differs (ebx vs ebp) in 8 bytes |
| 0x6476f0 | 114 | `?SetMinorsTradeBids@TTradeMgr@@UAEXXZ` | 96/102 | 3 | 99/114 | 1 | three virtual-call base-register choices differ (eax/edx) |
| 0x647790 | 631 | `?TallyTradeBids@TTradeMgr@@UAEXXZ` | 50/603 | 7 | 47/631 | 6 | r14: re-spelled as the target's goto skeleton (10-arm chain incl. the folded `<= 90` arm, per-arm `mult`/`item`/`gp` init, one shared rotated do-loop; the year ternary kept in all ten guards; `n` narrowed through `(short)(offers > 24 ? 23 : offers - 1)`); the member is now length-near-exact (built_stripped 551 vs 631, deficit 80 from the no-join per-arm-init wall, was 111) and the window moved 28→50; residual is the join block our VC5 materializes where the target's arms carry the full preheader (see the r14 wall record) |
| 0x647ab0 | 585 | `?TallyMinorsTradeBids@TTradeMgr@@UAEXXZ` | 475/573 | 3 | 478/585 | 10 | r15: the minors loop re-spelled as the target's countdown (`for (int m = 0, n = 16; n != 0; m++, n--)` — dec/jne + counter slot, frame now 0x18 = target, built_stripped 585 = 585 LENGTH-EXACT), the clamp flipped to `offers > GetStockpile(item)` (the target's `cmp si,ax/jle` witnesses the operand order) and the ternary narrowed `(short)(offers > 24 ? 23 : offers - 1)` (`cmp si,0x18` now matches); +99 window bytes; residual: the ternary arms still emit as a select into eax with a re-narrow `movsx` where the target pushes per-arm (`push 0x17` / `dec esi; push esi`) with the this/vtable loads hoisted above the branch, plus the counter/this slot order swapped (+0x08/+0x0c against the target's +0x0c/+0x08) — scheduler fixed-point family, NOT re-attempted without a new mechanism |
| 0x648080 | 168 | `?DidCountrySellTo@TTradeMgr@@QAEDFF@Z` | 22/152 | 4 | 24/168 | 12 | early return/loop source shape differs |
| 0x6483a0 | 208 | `?Compare@TDealList@@UAEFPAD0@Z` | 17/204 | 1 | 17/208 | 5 | arg2 ebp-cache + bool guard encoding; tie-break fusion reproduced |

## Round-13 session notes (2027-01-01) — UTradeMgr: `?StartRichesDeals` re-transcribed from the target (+14)

### Start-of-round integrity
- **Ownership**: no foreign activity on this module's `src/` since 2026-12-31 12:20 (this
  session's own round-12 refresh); the module was free.
- **Drift check** → **OK** (code sections; `utrd-r13-drift0` throwaway tag).
- **Evidence currency**: `build-a/UTradeMgr.obj` (12:22:26) predates `utrd-a.json`
  (12:22:27) — not stale; a fresh F8-fixed-tool run reproduces the stored summary except
  for the tool's own honest-length fields (see the correction below). The pinned target
  was re-verified against its SHA-256 (`63346490…0253279`) before any comparison.
- Canonical flags `/nologo /W3 /GX /MT /c /O2 /Ob2`; source SHA-256 checked before and
  after every build; snapshots in `/tmp/opencode/utrd/snap-1`, `snap-2-v1`.

### Wall survey (the 16 non-exact members)
Behind a recorded wall or permanently parked (forbidden this round):
`?StartTradePhase` (callee-saved role of `this`), `?SetMinorsTradeBids` (vtable scratch),
`?GetDealPrice` (FPU fusion/operand order + 16-bit truncate, rounds 5–12),
`?CalculateDealOrder`, `?CalculateNewItemPrice`, `?CalculateNewWorldPrices` (round 8),
`?SetupRichesDeals` (round 4), `?Compare@TDealList` (round 4; now further behind after
round 12's inliner knock-on).
Open, ordered by object differing bytes: `?StartRichesDeals` (100) → `?DidCountrySellTo`
(130) → `?NextRichesTradeDeal` (142) → `?TallyMinorsTradeBids` (193) → `?NextTradeDeal`
(262) → `?ITradeMgr` (268) → `?SetDealResults` (285) → `?TallyTradeBids` (551).
**Taken: `?StartRichesDeals` — the smallest non-walled member.** Per the round scope
("if it closes, take the next smallest"), it did not close, so no second member was
started. **Correction of the round-10 record**: its "a STUB needing a body" note about
this member is wrong — the body has been a full transcription since round 4 (41/41
instructions, equal target length); only the codegen shape was open.

### The decode (target 0x646e40, 139 B, 41 instructions — every instruction accounted)
Read straight off the target: `field6_=1`; `field4_=kRichesOrder[0]` (16-bit, `mov
dx,[0x7151f8]` before the register saves); `movsx edx` of the same table word as the
subscript; the list load `[ecx+edx*4+0xbe4]` (the `-0x17*4` folded into the
displacement — our layout already matches); `xor eax,eax` (i=0) scheduled between the
subscript and the load, `xor bl,bl` (found=0) between the load and the `GetSize` read
at +8 (inline `m_nCount`); first if: `test/jne` to a SUNK `found=1` arm with the
`kRichesOrder[1]` else-body inline (`== 0` as the if-condition); entry guard on the RAW
INDEX (`cmp eax,5/jge`); `lea edx,[eax*2+0x7151f8]` materialises the walk pointer once;
loop head `test bl,bl/jne` = `break`; second if also sinks `found=1` (`jne`);
count==0 arm: `mov ax,[edx+2]` (kRO[i+1]) → `add edx,2` (the increment, ARM-LOCAL —
the found=1 path skips it and exits via the head test) → store; back-edge
`cmp edx,0x715202 / jl` (signed, against `&kRO[5]`); tail `test bl/bl; jne` over the
`0x1c` store; `call NextRichesTradeDeal`; pops; `ret`. Callee-saved set
{**ebx** = found, **esi** = count scratch}; volatile {eax = i, edx = index/pointer walk,
ecx = this}; **edi untouched**.
**Semantic audit: CLEARED** — the body we already shipped computes exactly this (same
stores, same guards and polarities, iteration set i0..4, the same out-of-bounds
`kRichesOrder[5]` read at i=4, `i` dead after the loop). The residual was pure codegen
shape; no guess was shipped.

### The accepted re-spelling (shape measured as utrd-r13d)
```cpp
void TTradeMgr::StartRichesDeals()
{
    int i = 0;
    field6_ = 1;
    field4_ = kRichesOrder[0];
    char found = 0;
    if (richesLists_[kRichesOrder[0] - 0x17]->GetSize() == 0) {
        field4_ = kRichesOrder[1];
        i = 1;
    } else {
        found = 1;
    }
    for (; i < 5;) {
        if (found)
            break;
        if (richesLists_[field4_ - 0x17]->GetSize() == 0)
            field4_ = kRichesOrder[++i];
        else
            found = 1;
    }
    if (!found)
        field4_ = 0x1c;
    NextRichesTradeDeal();
}
```
Three findings landed: **(1)** both ifs inverted to `count == 0` with the `found = 1`
arm second — the target sinks that arm in both (our old spelling sank the other arm);
**(2)** the pointer walk (`short *p … p[1]`) re-spelled as an index loop with
`kRichesOrder[++i]` — this reproduces the entry guard on `i`, the materialised walk
pointer, the ARM-LOCAL increment (the pre-increment folds into the induction pointer,
and `i` is dead after the loop, so the semantics are unchanged), the signed `jl`
back-edge and the pointer-compare back guard; **(3)** `int i = 0` declared FIRST
(before the stores) — EAX is then reserved for `i` at the table read, which now emits
the target's `mov dx,[kRichesOrder[0]]` (7 bytes) instead of the shorter special-form
`mov ax` (6 bytes) — the banked declaration-order register-role lever.

### Before → after (the three numbers), and length
| measure | before (canonical, F8-fixed tool) | after (canonical, F8-fixed tool) |
|---|---|---|
| member, object window | 11/111 equal, first diff +7, 7 reloc sites | **25/115** equal, 6 reloc sites |
| member, linked | 13/139, first diff +7 | **27/139**, first diff +9 |
| member, built_stripped vs target_stripped | 139 = 139 | **137 / 139** (2 short: no `push ebx`; one 1-byte-shorter instruction) |
| OBJECT TOTAL | 4,898/8,338 | **4,912/8,342 (+14)** |
| exact members | 47/63 | 47/63 (unchanged) |
| linked raw exact / data / gaps | 22/63 · 74/74 · 19/19 | unchanged |

All 63 members were compared against the fresh same-tool baseline: **this member is the
only one that moved**; no exact-member regression. The length regression (139 = 139 →
137/139) is recorded per §5: the variant improves the member's window AND the total, so
it is accepted rather than neutral-pending, with the length cost stated.

### Shapes measured and rejected this round (all on the object signal)
- baseline `p`-walk (round-4 shape): 11/111.
- inverted ifs + `for (; i < 5; i++) { … kRichesOrder[i + 1] … }` (utrd-r13a): 13/115 —
  arm placement and entry guard landed, increment still common-path, `found` still dl.
- the same with `kRichesOrder[++i]` but `i` declared after the stores (utrd-r13b): 12/115.
- named `TDealList *list` local for the first condition (utrd-r13c): 25/115 — byte-identical
  output to the kept shape (VC5 unifies it), so the simpler inline-subscript spelling is kept.
- `unsigned char found` probe (utrd-r13e): 25/115, byte-identical — signedness does not move
  the byte-register choice.

### The residual, recorded as an occupancy-axis wall (NOT re-attempted without new evidence)
Everything left is one allocator decision: the target holds `found` in **bl** (callee-saved
set {ebx, esi}, push order ebx-then-esi, count scratch in esi, walk in edx); ours holds it
in **dl** (set {esi, edi}, subscript/load scratch in pushed esi, count in pushed edi, walk in
eax). For `found` to take BL, DL must be busy at its allocation point; probed and inert:
`i` declared first (lands `mov dx` ✓ but leaves DL free at `found`), `found` before/after the
stores, the named-pointer-local form (VC5 gives the LOCAL esi, not edx), `unsigned char`,
and both loop spellings. `i`→EAX and the subscript temp's register are the only volatile
slots that could occupy EDX earlier, and no source spelling tried (five shapes, five
compilations) puts a live value in EDX before `found`'s initialisation. This is the same
callee-saved-role family as the proven `?StartTradePhase` wall; treat as walled for this
member until a mechanism (not a spelling) is found.

### Builds, evidence, drift (end-of-round integrity)
- Canonical rebuilds `utrd-a` / `utrd-b` five seconds apart through the module's
  `build.sh`; the two objects differ in exactly ONE byte (COFF timestamp, offset 5);
  summaries identical (`summary a==b: True`).
  - build-a/UTradeMgr.obj `629c3f9e4f4decdef6900cf2d4dfef238b923876482cb5b6fa371ca422106799`
  - build-b/UTradeMgr.obj `61031971e04c8dd0c5fed3811a9ca43b1223cd592c6ead08c68fca8443ec2194`
  - source SHA-256 `160bec20932250fcaed0b826133f39864f60529f01b1337554523800e615240d`
  - evidence identity: build `d03286e3…87bdce5ae` (a) / `c115b457…f07cc02ed3465a` (b),
    module scope `ecd55afe…836cbd` (unchanged).
- Canonical evidence regenerated into `.local/evidence/modules/utrd-{a,b}.json` (+public,
  +reports folders) with `--pad 16`; input audit regenerated: clean and identical to the
  stored profile (0 byte arrays, 0 inline-asm lines, 0 hex literals, 0 placeholder markers,
  0 target byte sequences in the reference; the 2 number arrays are the module's own
  game tables, unchanged).
- Drift check → **OK** twice (`utrd-r13-drift1`, `utrd-r13-drift2`).
- Probe builds discarded: utrd-r13a/b/c/e (kept only as measurements above).
- Compile count this round: 7 (5 probes + 2 canonical).


## Round-14 session notes (2027-01-01) — UTradeMgr: `?TallyTradeBids` decoded in full and re-spelled (+22, deficit 111→80)

### Start-of-round integrity
- **Ownership**: the module's `src/` last foreign activity was 2027-01-01 11:14 (this
  lane's own round-13 refresh); nothing else touched it today; the module was free.
- **Pinned target re-verified** before any comparison: SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓ (size 4,024,320).
- **Evidence regenerated FIRST** (per the round brief): the stored
  `utrd-{a,b}.json` had been written by the clipped `071de9a` lineage; both stems were
  re-measured with the final-convention tool (`70da921`, full-window positional compare +
  honest `built_extent`) measurement-only into `/tmp/opencode/utrd/r14-evi/`, verified
  (summary a==b, per-member a==b, byte-identical to the canonical `rebaseline/utrd-{a,b}.json`),
  and only then installed over `.local/evidence/modules/utrd-{a,b}.json` (+public, +72
  reports each). Final-convention object totals: **4,930 / 8,655** (47/63 exact), linked
  22/63, data 74/74, gaps 19/19 — the working numbers for the whole round.
- **Drift** → **OK** (`utrd-r14-drift0` throwaway tag). Canonical source SHA-256 at the
  round start: `160bec20932250fcaed0b826133f39864f60529f01b1337554523800e615240d` (= the
  round-13 record). Snapshots under `/tmp/opencode/utrd/snap-r14-*`; source SHA-256 checked
  before and after every build.

### Deficit survey (the uminister classifier, on the fresh final-convention measurement)
The 16 non-exact members by `target_stripped − built_stripped`, the eight recorded
walls/parks plus the round-13 StartRichesDeals occupancy wall marked:

| member | obj equal/window | built/target | deficit | status |
|---|---|---|---|---|
| `?CalculateNewWorldPrices` | 113/746 | 698/842 | 144 | WALLED (r8) |
| **`?TallyTradeBids`** | **28/603** | **520/631** | **111** | **open — taken** |
| `?CalculateNewItemPrice` | 17/387 | 399/442 | 43 | WALLED (r8) |
| `?SetDealResults` | 112/397 | 475/504 | 29 | open |
| `?GetDealPrice` | 228/340 | 376/387 | 11 | WALLED (r5–r12) |
| `?TallyMinorsTradeBids` | 376/569 | 577/585 | 8 | open |
| `?DidCountrySellTo` | 22/152 | 161/167 | 6 | open |
| `?ITradeMgr` | 91/359 | 407/411 | 4 | open |
| `?StartRichesDeals` | 25/115 | 137/139 | 2 | WALLED (r13 occupancy) |
| `?CalculateDealOrder` | 280/513 | 548/549 | 1 | WALLED (r4/r8) |
| `?SetupRichesDeals` | 22/253 | 277/277 | 0 | WALLED (r4) |
| `?NextRichesTradeDeal` | 72/214 | 242/242 | 0 | open (rotation-walled) |
| `?NextTradeDeal` | 71/333 | 379/379 | 0 | open (rotation-walled) |
| `?StartTradePhase` | 183/191 | 235/235 | 0 | WALLED (r3–r10) |
| `?SetMinorsTradeBids` | 96/102 | 114/114 | 0 | WALLED (r3–r10) |
| `?Compare@TDealList` | 17/204 | 208/207 | −1 | WALLED (r4; one LONG) |

**Taken: `?TallyTradeBids` — the largest non-walled deficit (111) and only 28/603 window
bytes equal.** Its sibling `?TallyMinorsTradeBids` (376/569) shares the mult-chain shape,
so the gap was known to be structural, not just register noise.

### The decode (target 0x647790, 631 B — every instruction accounted; dumps in
`/tmp/opencode/utrd/r14_ttb_target.asm`, `…_built.asm`, `…_tmb_*.asm`)
- **Prologue**: `push ebp; mov ebp,esp; and esp,-8` (8-aligned frame for the double local);
  `mov eax,[gPhaseMgr]` BEFORE `sub esp,0x18`; `mov ax,[eax+0x42]` (the year, kept 16-bit
  in AX across the whole chain); `push ebx/ebp/esi` + `mov esi,ecx` (this→ESI early),
  `cmp ax,0x64` scheduled between pushes, `push edi`.
- **Threshold chain**: SIX explicit arms (`cmp cx,{0xa,0x14,0x1e,0x28,0x32,0x3c}` →
  1.1, 1.08, 1.06, 1.04, 1.03, 1.02), each arm = `xor edi,edi;` mult-imm pair;
  `mov [esp+0x18],edi; mov [esp+0x1c],edi; lea ebp,[esi+0x16]; jmp head` — **the loop
  preheader (gp=0, item=0, item·0x4c=0, walk=&items_[0].offers) is duplicated into every
  arm**. Fused tail: `cmp cx,0x46; jle L; cmp cx,0x50; jle L;` + a DEAD 32-bit year
  recompute (`cmp ax,0x64; jge; add eax,eax; jmp; add eax,0x64` — the folded `<= 90`
  arm's condition evaluation, value unused) + `L:` = the 1.01 arm with the same init,
  falling through. Frame slots: +0x14 gp-spill, +0x18 item, +0x1c item·0x4c,
  +0x20/+0x24 mult (the double's home).
- **Shared loop**: outer do-while over `cmp ax,0x14`; inner do-while over `cmp ax,6`;
  head per item = `xor edi,edi` (gp=0, back-edge entry) + spill + `mov ebx,&gGreatPowers[0]`.
  Body: `IsLive(gp)` via a direct call (arg pushed from the gp SLOT); vtable +0xe0
  `GetTradeOffersFor(item)` (arg = the item slot, result in AX); arr1 store
  `mov [esi+ecx*2+0x24],ax` (ecx = item·0x4c + gp from the slots); `inc word ptr [ebp-2]`
  (requests), `[ebp]` (offers), `add [ebp+0xa],ax` (amtOffered); `p=1.0` arm
  (`cmp ax,1; fld [1.0]`); else `cmp ax,0x18; jle` → `dec eax/push eax` else
  `push 0x17` — **the n-ternary evaluated per-arm directly into the argument pushes,
  compare constant 0x18 (=24, i.e. the source said `<= 24`)**; `Power` via vtable +0x94
  (mult marshalled from its home slot: `mov eax,[esp+0x28]/mov ecx,[esp+0x24]` with the
  pushes pending); the 2.0 clamp (`fcom [2.0]; fnstsw; test ah,0x41; jne; fstp st0;
  fld [2.0]`); `fadd/fstp qword [ebp+2]` (adjOffers). Tails: gp = reload slot, `inc`,
  `inc edi`, `cmp ax,6`, store, `jl`; item = reload both slots, `inc`, `add edi,0x4c`,
  `add ebp,0x98`, `cmp ax,0x14`, store both, `jl` back to the gp-init.
- **Callee-saved set**: {ESI=this, EBP=item walk, EBX=gGreatPowers walk, EDI=gp
  register+slot}; item/idx memory-resident in slots.
- **Sibling check**: `?TallyMinorsTradeBids`'s target (0x647ab0) has the OTHER shape
  (sub-esp before the gPhaseMgr load, this spilled to a slot, ternary in EDX, arms store
  only the mult and jump to a COMMON head) — the two targets were compiled from
  **differently shaped sources**; our copy-paste shape matched the Minors one (376/569)
  and not TradeBids'.
- **Call audit (before transcription)**: `IsLive(short)` — declared decls.h:156, defined
  in host.cpp (out-of-line, direct call ✓ matches the target's `call` to an ILT thunk);
  `GetTradeOffersFor(short)` — virtual slot +0xe0 (decls.h:211 annotation ✓); `Power` —
  virtual slot +0x94, `?Power@TTradeMgr@@UAENNF@Z` (double, short — members.json verified;
  the second arg pushed as one dword ✓); vtable slot arithmetic cross-checked against
  `??_7TTradeMgr` (38 slots). **CLEARED.**
- **Semantic audit**: accumulator inits (mult per arm, item/gp zeroed on every entry
  path, walk per item), loop trip counts (gp 0..5, item 0..19), branch polarities
  (`<= 24` ⟺ `< 25`, `> 2.0` clamp via `test ah,0x41`, `<=90` arm semantically neutral
  against the bare else — both store 1.01), operand widths (16-bit compares from the
  round-12 `(short)` casts — kept), side-effect order, early exits. **Verdict: CLEARED**
  — our body already computed the target's semantics; everything below is emission shape.

### The accepted re-spelling (shape measured as utrd-r14b)
`?TallyTradeBids` re-spelled as a **goto skeleton reproducing the target's control flow**:
a 10-arm chain (the folded `<= 90 → 1.01` arm added — semantically neutral, and the
reason the target's tail shows two `jle` guards plus the dead year recompute), each arm
`{ mult = C; item = 0; gp = 0; goto Tally; }`, the bare-else path falling through with
the same three stores, and ONE shared rotated loop:

```cpp
    double mult;
    short item;
    short gp;
    if ((…year ternary… (short) casts…) <= 10) { mult = 1.1;  item = 0; gp = 0; goto Tally; }
    … (1.08, 1.06, 1.04, 1.03, 1.02, 1.01, 1.01, 1.01) …
    mult = 1.01;
    item = 0;
    gp = 0;
Tally:
    do {
        do {
            if (!gPhaseMgr->IsLive(gp)) continue;
            short offers = gGreatPowers[gp]->GetTradeOffersFor(item);
            items_[item].arr1[gp] = offers;
            … requests / offers / amtOffered / p / clamp / adjOffers exactly as before …
              (n now spelled  p = Power(mult, (short)(offers > 24 ? 23 : offers - 1)); )
        } while (++gp < 6);
        ++item;
        gp = 0;
    } while (item < 20);
}
```
Every entry path zeroes item/gp before entering the same loop, so the semantics are
unchanged; the values, guards, widths and clamp are byte-audited identical to the round-12
body. The `goto` labels sit outside the loop bodies (no jumps into scopes).

### Before → after (the three numbers), and length
| measure | before (canonical, final convention) | after (canonical, final convention) |
|---|---|---|
| member, object window | 28/603 equal, 7 reloc sites | **50/603** equal |
| member, linked | 23/631, first diff +6 | **47/631**, first diff +6 |
| member, built_stripped vs target_stripped | 520 / 631 (deficit 111) | **551 / 631 (deficit 80)** |
| OBJECT TOTAL | 4,930/8,655 | **4,952/8,655 (+22)** |
| exact members | 47/63 | 47/63 (unchanged) |
| linked raw exact / data / gaps | 22/63 · 74/74 · 19/19 | unchanged |

All 63 members were compared against the fresh same-tool baseline: **this member is the
only one that moved** (no `?Compare@TDealList` knock-on this time). The length deficit
DROPPED from 111 to 80 (built_stripped 520 → 551) — the change moves toward the target on
all three numbers plus length.

### Shapes measured and rejected this round (all on the object signal)
- **utrd-r14a** — the "inlined helper called per arm" theory (`__inline` member, literal
  double args): the member stayed length-exact but VC5 emitted **seven UNMERGED full loop
  bodies** (cross-jump does not fire on big bodies) and an out-of-line helper symbol; the
  object would have ballooned. **Rejected**; also proved VC5 keeps the mult constant
  folded into immediate pushes unless the arms pass a named variable.
- **utrd-r14c** — `volatile short item, gp` diagnostic: 66/603 (highest window score) but
  it wrecks the body (per-access `item·0x98` lea-chains, no walk register, counters
  memory-resident) and misrepresents the source shape — **rejected on the §5
  semantics-faithful-shape rule** despite the higher proxy.
- **utrd-r14d** — arms reordered `{gp; mult; item}` alone (single label): 24/603, worse.
- **utrd-r14e / utrd-r14f** — two-label Head/Inner structures (the arms entering past the
  rotated gp-init, the fused path falling through it; r14f also removed the fused path's
  own gp-zero): 48/603 each, prologue/arms closer (load-first, this homed, ECX ternary,
  per-arm `xor edi`) but the loop body de-optimized (walk lost, gpw in a slot). Superseded
  by r14b on the three numbers.

### The residual, recorded as a wall (udip-bifurcation class — NOT re-attempted without a new mechanism)
The target's arms carry the FULL preheader (gp=0, item=0, idx=0, walk-init) and jump
**directly into the loop head** — there is **no join block**; the fused tail falls through
the rotated gp-init. Every spelling tried (six compilations: full-inline, single-label
goto, two-label, volatile, two orders) makes our VC5 materialize a **common join block**
that absorbs the once-only init (item=0 / synthesized idx / walk), landing on the OTHER
fixed point of the same self-reinforcing decision family as the udip r14
InitializeTables wall (this-homing ⟺ walk-homing ⟺ per-arm-init ⟺ no-join; the
tie-breaker is allocator-internal). Blocking the merge with `volatile` flips the whole
body onto the wrong fixed point (r14c). The remaining ~80 bytes (the J-block's
init/synth content vs the arms' duplicated preheaders) stay behind this wall.

### Builds, evidence, drift (end-of-round integrity)
- Canonical rebuilds `utrd-a` / `utrd-b` five seconds apart through the module's
  `build.sh`; source SHA-256 `fab5013b3c9b52b42da8bc0b5245764c046e8bb1fec1bc21b0f82093b15a4287`
  checked before and after both builds (unchanged); the two objects differ in exactly one
  byte (COFF timestamp):
  - build-a/UTradeMgr.obj `fce0305b1c94c1b13e0fa65e6207308f3db9f6168571ed9de3df6cc6cea45497`
  - build-b/UTradeMgr.obj `88270d0da1baeac5a63bc99cc5fe439ee95273493d78abc341b5ee01c851dc7e`
  - build-a host.exe `017d31ad076617db97b11d7a1c8513305b5b284cf22738fec68a48f5da0cdb65`,
    host.map `a4e0a62490c04176132474a8e14102ac8207ed811093858aec28e84efb053076`
  - build-b host.exe `4870b590fb70ce4a74ede7d62da1dc7bbeaf6b03971ad2c46422f4eabe137fef`,
    host.map `76ec7b7c9b0a6f301c45c1859133ffb37e85f5c32adfd82ccfbdf326726442ea`
  - evidence identities: build `017d31ad…` (a) / `4870b590…` (b), module scope
    `ecd55afe…836cbd` (unchanged); summaries a==b, per-member a==b.
- Canonical evidence regenerated into `.local/evidence/modules/utrd-{a,b}.json` (+public,
  +72 reports each) with `--pad 16`; input audit regenerated: clean and same profile as
  round 13 (0 byte arrays, 0 inline-asm lines, 0 hex literals, 0 placeholder markers,
  0 target byte sequences in the reference; the 2 number arrays are the module's own game
  tables, unchanged; source_lines 1,099 → 1,758).
- Drift → **OK** three times (`utrd-r14-drift0` start, `utrd-r14-drift1`, `utrd-r14-drift2` end).
- Probe builds discarded: utrd-r14a, utrd-r14c, utrd-r14d, utrd-r14e, utrd-r14f (kept
  only as measurements above).
- Compile count this round: 12 (5 probes + 1 stale-staging rebuild + 2 canonical + 3 drift
  + 1 discarded mid-chain), plus measurement-only evidence runs (no compile).

### Round summary
Moved, not closed: `?TallyTradeBids` 28/603 → 50/603, deficit 111 → 80, object total
+22 at 47/63 exact — accepted per the three numbers. The member's remaining shape is the
no-join per-arm-init bifurcation (recorded as a wall). Next lane's map, by remaining
deficit: SetDealResults (29), TallyMinorsTradeBids (8, register/frame family),
DidCountrySellTo (6), ITradeMgr (4), then the rotation-walled zero-deficit members.

## Round-15 session notes (2027-01-01) — UTradeMgr: `?TallyMinorsTradeBids` countdown re-spell (+99, length now exact); `?SetDealResults` decoded in full, two semantically-required fixes landed (−8 window)

### Start-of-round integrity
- **Ownership**: the module's `src/` last foreign activity was 2027-01-01 16:55 (the
  round-14 lane's own refresh); nothing else touched it; the module was free.
- **Pinned target re-verified** before any comparison: SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓ (size 4,024,320).
- **Evidence verified A==B first**: summaries identical, object totals 4,952/8,655 at
  47/63 — the fresh round-14 convention ✓.
- **Drift** → **OK** (`utrd-r15-drift0` throwaway tag). Canonical source SHA-256 at the
  round start: `fab5013b…15a4287` (= the round-14 record). Snapshots under
  `/tmp/opencode/utrd/snap-r15-*` (live-src copies, uniquely named, taken before every
  edit); source SHA-256 checked before and after every build.

### `?SetDealResults` — the decode (target 0x647310, 505 B — every instruction accounted)
Structure read off the target: `g==0 && isNetwork()` → `SendDealResults(1, a..f)` +
return (early path, bytes 0x00–0x53 **byte-identical** in every shape tried); main body:
`isMultiplayer()` → `SendDealResults(0, a..f)`; `f && M_526210(a)` → `gGreatPowers[a]->AcceptNoMore(e)`;
`c > 0` → `gCountries[a]->PurchaseItem(e,c,d)`, `gCountries[b]->PurchaseItem(e,-c,d)`,
`M(b) && !M(a)` → `DeliverItem(c)`, `rel = M_526150(a,b) >= 1` →
`M_524030(a, b, ++field1e0_[b + 22·a])`, `M(b)` → `gGreatPowers[b]->v125(0,a,c,e,d)`,
`!M(a)` → return; else-guard `!M(a)` → return; tail `gGreatPowers[a]->v125(1,b,c,e,d)`.
Our source already computed exactly this.
- **Call audit FIRST** (thunk-follows on the real bodies): `0x402eb9→SendDealResults`
  (member, 7 stack dwords, callee-cleans — the target pops right after ✓);
  `0x40891d→M_526210` = `cmp word[esp+4],6; setl al; ret 4` (1 short arg, char return —
  real body returns `a < 6`, our stub returns 0; consumption guards `gGreatPowers` use —
  harmless for the object compare, noted for honesty); `0x401a55→M_526150` (`ret 8`,
  reads its own 0xd38 table — not `field1e0_`, irrelevant to our TU ✓); `0x401b81→M_524030`
  (member, 3 args ✓); vtable slots +0x1f0/+0x1f4/+0x98/+0x88 cross-checked ✓.
  **CLEARED** — no wrong-shape calls.
- **Semantic audit**: the `ebx` reassignment at 0x6473d6 (`movsx ebx,bp` = (short)a, after
  f died) means BOTH sides compute `field1e0_[b + 22·a]` — no semantic gap; accumulator
  inits, guard polarities, operand widths, side-effect order, early exits. **Verdict:
  CLEARED** — everything below is emission shape.

### The two accepted `?SetDealResults` changes (both semantically required, per §5)
1. **`v125`'s 5th parameter short→long** (decls.h + host.cpp stub): at BOTH v125 call
   sites the target sign-extends `d` (`movsx eax, word ptr [esp+0x20]`) before the push
   while `b`, `c`, `e` are pushed raw — within one compilation, same source variable, two
   callees, two encodings ⇒ type-driven: only a 32-bit parameter forces the `movsx`.
   (PurchaseItem's raw `d` push confirms its 3rd param is short ✓.) This is the banked
   wrong-shape-annotation class.
2. **The c-guard polarity flip** `if (c < 1) {guard} else {big}` → `if (c > 0) {big} else
   {guard}`: the target encodes `test si,si; jle` (branch-to-else when `c <= 0`), the
   canonical emission for the source condition `c > 0`; ours emitted `cmp di,1; jge` (the
   `c < 1` spelling). Semantically identical; the flip also puts the big block inline at
   the target's position (0xc2 vs our 0xc4 after the change).
Costs recorded honestly: member window 112/397 → **104/397**, object total −8,
built_stripped 475 → **473** (target 504; length deficit 29 → 31). The semantics win over
the proxy; the byte costs are the recorded price.

### The `?SetDealResults` wall (recorded — the entry-block callee-saved fixed point)
The target's main body opens `mov bl,[esp+0x28]` (f hoisted into the ONLY callee-saved
byte register at body top, its live range crossing the SendDealResults call), then
`esi=c, ebp=a, edi=e`, with **b memory-resident** (movsx'd once into a temp spilled to
the recycled f-slot, raw slot reads for pushes) and EBX **reused** for (short)a after f
dies. Ours: `edi=c, esi=a, ebp=b, ebx=e` with f memory-resident. Probed and inert:
a `char doSell = f;` local at body top (byte-identical output), a `short &bb = b;`
reference alias (folded completely — b stayed enregistered). The candidate pool decision
({f,c,a,e} with b spilled vs {c,a,b,e} with f spilled) is the same allocator fixed point
as the proven `?StartTradePhase` this-role wall, the `?SetMinorsTradeBids` scratch wall
and the r13 `?StartRichesDeals` found-in-bl occupancy wall. Five shapes compiled; NOT
re-attempted without a new mechanism. The did-check sibling `?DidCountrySellTo` was
confirmed wall-covered the same way (its guards return the provable `found = 0` — ours
folds to the call-result reuse in al, the target materializes `mov al,bl` — r1's
documented dead end re-confirmed; the +6 guard-block shift destroys the loop region
positionally). `?ITradeMgr` re-measured: 18 scattered 1–4-byte runs (disp/rotations) —
not a 4-byte fix; left for a lane with a new mechanism.

### `?TallyMinorsTradeBids` — the decode and the accepted re-spelling (+99, length exact)
The r12 "register choice" note is RESOLVED (the year already lives in AX, threshold in
DX); the real deltas read off the target: **(1)** the minors loop is a **countdown**
(`mov dword [esp+0x1c],0x10` … tail `add edx,2 / add edi,4 / dec eax / store / store /
jne` — a counter slot + frame 0x18) while ours folded the counter into the edi pointer
walk (`cmp edi,0x40; jl`, frame 0x10); **(2)** the stockpile clamp compares
`cmp si,ax; jle` — the source said `offers > GetStockpile(item)`, ours had
`GetStockpile(item) < offers` (`cmp ax,si; jge`); **(3)** the n-ternary compares
`cmp si,0x18` with per-arm pushes (`push 0x17` / `dec esi; push esi`) — the
`<= 24`-family spelling r14 proved on the TTB sibling. Accepted re-spelling:

```cpp
    for (short item = 0; item < 20; item++) {
        for (int m = 0, n = 16; n != 0; m++, n--) {
            short offers = gMinors[m]->GetTradeOffersFor(item);
            items_[item].arr1[m + 6] = offers;
            if (offers < 0) {
                items_[item].requests++;
            } else if (offers > 0) {
                if (offers > gMinors[m]->GetStockpile(item))
                    offers = gMinors[m]->GetStockpile(item);
                items_[item].offers++;
                items_[item].amtOffered += offers;
                double p;
                if (offers == 1) {
                    p = 1.0;
                } else {
                    p = Power(mult, (short)(offers > 24 ? 23 : offers - 1));
                }
                items_[item].adjOffers += p;
            }
        }
    }
```
Semantics identical (the up-index m folds into the walks; the countdown n is loop
control only). Dropping the `(short)` cast on the ternary was measured **byte-inert**
(utrd-r15g ≡ r15f); the cast is kept for spelling consistency with the accepted TTB
shape. **Before → after**: 376/569 → **475/573** (+99), relocs 4 → 3, frame 0x10 →
**0x18 = target**, built_stripped 577 → **585 = 585 target — LENGTH-EXACT** (deficit 8 →
0), linked 378 → 478. Remaining residual (recorded, NOT re-attempted): the ternary arms
still emit as a select into eax with a re-narrow `movsx` where the target pushes per-arm
with the this/vtable loads hoisted above the branch, and the counter/this spill slots are
swapped (+0x08/+0x0c against the target's +0x0c/+0x08) — the scheduler fixed-point
family, same class as TTB's no-join wall.

### Before → after (the three numbers), and lengths
| measure | before (canonical, round-14) | after (canonical, round-15) |
|---|---|---|
| `?SetDealResults` window | 112/397 | **104/397** (the recorded semantic cost) |
| `?TallyMinorsTradeBids` window | 376/569 | **475/573** |
| `?SetDealResults` built/target stripped | 475/504 (deficit 29) | **473/504** (deficit 31) |
| `?TallyMinorsTradeBids` built/target stripped | 577/585 (deficit 8) | **585/585 — exact** |
| OBJECT TOTAL | 4,952/8,655 | **5,043/8,659 (+91)** |
| exact members | 47/63 | 47/63 (unchanged) |
| linked raw exact / data / gaps | 22/63 · 74/74 · 19/19 | unchanged |

All 63 members compared against the fresh same-tool baseline: **only these two members
moved** (verified per-member before the canonical builds); the 22 raw-exact set is
untouched; no exact-member regression.

### Shapes measured and rejected this round (all on the object signal)
- `?SetDealResults` char-local `doSell = f;` hoist: byte-identical (inert).
- `?SetDealResults` `short &bb = b;` reference alias: byte-identical (inert; reverted for
  source honesty).
- `?TallyMinorsTradeBids` ternary without the `(short)` cast: byte-identical (inert;
  reverted to the sibling-consistent spelling).
- The old baseline probe (utrd-r15-base) reproduced the canonical summary byte-identically
  before any edit (pipeline validation).

### Builds, evidence, drift (end-of-round integrity)
- Canonical rebuilds `utrd-a` / `utrd-b` five seconds apart through the module's
  `build.sh`; source SHA-256 `5194300c…83bf1a3d9` (UTradeMgr.cpp; decls.h
  `69d61862…afcb60`, host.cpp `0fbf10d6…e7ce69`) checked before and after both builds
  (unchanged); the two objects differ in exactly ONE byte (COFF timestamp, offset 4);
  `build-a/` and `build-b/` refreshed from the fresh outputs; summaries a==b,
  per-member a==b.
  - build-a/UTradeMgr.obj `625fde00c23e3faa95919f6dba7043b0fb8c61f889634063ae33bad0159ebcd1`
  - build-b/UTradeMgr.obj `d656135c673f78832fb21df75cdaf444eb39e0d00629c670638de72921815ee9`
  - build-a host.exe `26620e0c109daf702c698ecaa0dd0b04726dd8b0c35f8aff30e58cbe7437a301`,
    host.map `2b02a7784ea857ec4334f2f6ef9061fbec8fbd7875b89ffd8c09494e9adef7b5`
  - build-b host.exe `9af87f10e51b57147ee76a539b8202816ba4bfb66ca97504a345ef66c81d8f32`,
    host.map `bec17e4a22b8e458f5c4ce0118a6e205f968aa0dea61df8d0b174181d027aa2a`
  - evidence identities: build `26620e0c…7437a301` (a) / `9af87f10…c81d8f32` (b), module
    scope `ecd55afe…836cbd` (unchanged).
- Canonical evidence regenerated into `.local/evidence/modules/utrd-{a,b}.json` (+public,
  +72 reports each) with `--pad 16`; input audit regenerated: clean, same profile as
  rounds 13–14 (0 byte arrays, 0 inline-asm lines, 0 hex literals, 0 placeholder markers,
  0 target byte sequences in the reference; the 2 number arrays are the module's own
  game tables, unchanged; source_lines 1,757).
- Drift → **OK** three times (`utrd-r15-drift0` start, `utrd-r15-drift1`, `utrd-r15-drift2`
  end).
- Probe builds discarded: utrd-r15-base/a/b/c/d/e/f/g/fin (kept only as measurements
  above).
- Compile count this round: 9 probe compiles + 2 canonical (build.sh: UTradeMgr.cpp +
  host.cpp each) + 3 drift compiles.

### Round summary
Two members moved, none closed: `?TallyMinorsTradeBids` 376/569 → 475/573 with the frame
and LENGTH now exact (deficit 8 → 0, +99 window, the round's biggest mover), and
`?SetDealResults` carrying two semantically-required corrections (the `v125` long-param
annotation and the `c > 0` guard polarity) at the recorded cost of 8 window + 2 length
bytes. Object total **4,952 → 5,043 (+91)** at 47/63 exact. Walls recorded: the
SetDealResults entry-block callee-saved fixed point (f→bl/ebx-reuse/b-memory), the TMB
ternary select-vs-per-arm scheduling + slot-order swap, DidCountrySellTo's guard-folding
(re-confirmed), ITradeMgr's fine-grained rotation residual. Next lane's map, by remaining
deficit: NextTradeDeal/NextRichesTradeDeal (rotation-walled, 0), DidCountrySellTo (6,
walled), ITradeMgr (4, rotation residual), StartRichesDeals (2, walled r13),
CalculateDealOrder (1, walled r4/r8).
## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`) and
  replaced the local `TEvent` + `TCommand` block in `src/decls.h` with `#include "tcommand.h"`
  (keeping `class TCommandHandler` after the include, matching `udiplomacymgr`). Added the single
  identity cast `context_ = (TEventHandler *)handler;` in `src/host.cpp` (`TCommand::ICommand`,
  host-link only, same colink4/exp4 precedent). `src/UTradeMgr.cpp` untouched (exact `TNextTradeCommand`
  members `??1TNextTradeCommand`, `?CreateObject@TNextTradeCommand`, `?INextTradeCommand`,
  `??0TNextTradeCommand`, and `?GetRuntimeClass@TNextTradeCommand` preserved byte-for-byte).
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp): object **47/63** exact outside relocations (**5043/8659** B, 22 raw exact, 870 reloc B), linked **22/63** exact (**1052** B; **22/63** padded, **1248** B), gaps **19/19** exact (400 B, 3 layout diffs), data **6/9** exact outside relocs (3 raw exact, 74/74 B, 308 reloc B);
  0 object-field diffs, 0 linked/data diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline (73 `.text` sections, 9990 B identical).
- Input audit regenerated (`source_files=4`, `source_lines=1822`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 2 number arrays, 0 inline asm, 0 reference sequences/bytes; `strings=2/3` in reference — only `#include "tcommand.h"` new; `empty_bodies` 167 unchanged). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`utrd-{a,b}.json`, `-public.json`, `reports-utrd-{a,b}/`, `input_audit_utrd_{private,public}.json`).
- Canonical digests (`utrd-{a,b}-public.json`): `identity.module` `ecd55afeb04671644496f59aa32901db1b2758d5248c127f57b0257184836cbd` (unchanged);
  `build-a` object `484e959271a484b5029da24ce473aa8fe1b48a92801d96ae76938c951f47d0e7`, exe `e73954df83a4d69d2f0e5541253c7b35666c5a90623077ff3f05e840fe4e05b3`;
  `build-b` object `4f4baf61f5f0a3b9d7a8ccea1e6e8579d87ab89060429a07b3136c8ba76dff0a`, exe `c9d4220a656b4e9c8b892e2b833e8872788fd60e4c0e3e4aa8b94c12ac7626ea`.
