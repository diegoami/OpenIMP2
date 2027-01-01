# UCity.obj module result (private)

Status: **partial, not complete** (advanced from 58/108 to 67/108 in round 1, to 68/108 in round 2, to 70/108 in round 3, to 73/108 in round 4, to 74/108 in round 5, to 75/108 in round 6, to **76/108** in round 7, to **79/108** in round 34, to **80/108** in round 35 and to **81/108** in round 36; round 37 held 81 with +114 object bytes, round 38 held 81 with +25, round 39 held 81 with +6, round 40 held 81 with no change, round 41 held 81 with two correctness fixes and -11 proxy bytes, round 42 held 81 with two more correctness fixes and -3 net, round 44 held 81 with two more correctness fixes and +15). The candidate reconstructs all 108 code members (98 unique map code symbols, the five COMDAT members of `TGameEvent`/`TMessageEvent` selected into this unit, and the five global initializer helpers) and all 13 map data objects. Object code comparison: **81/108** members are identical outside relocation sites (6627/14602 unmasked bytes equal; 1451 relocation bytes; 24 raw exact with zero relocations). All 13 data objects are accounted for: 4 runtime-class records match outside their pointer fields (12/12 unmasked bytes each), the 5 string literals are raw exact (17/14/6/10/26 bytes), and 4 vtables are fully pointer-masked (40/68/40/40 bytes; 0 unmasked bytes by tool rule). The two clean builds differ only by timestamps/incremental-link state; linked image exact count is 24/108.

## Round 12 — near-miss lever: the int copy of a short (76 held, three members greatly improved)

Shipped state re-verified before any edit (76/108 exact, per-member scores identical, a==b, audit clean).

### The lever (works on all three warehouse members)

The target sign-extends the short through a **separate int register** before its 32-bit use, while keeping the short itself for the 16-bit use:
`mov dx,[mem]` (short) … `movsx edx,dx` (int copy, in-place in the target) … `sub word ptr [ecx],dx` (short use) … `sub eax,edx` (int use).
Written in C++ this is an **int copy of the short taken BEFORE the short's other use**:
`int taken = take;` placed before `field230_[i] -= take;` and the int copy used in the stocks expression. The cast form `(int)take` is inert (VC5 folds it); the named copy is not.

| member | equal bytes before | after | note |
|---|---|---|---|
| `?AddToWarehouse@TCity` | 39/66 | **3/66** | loop body now byte-identical except the pointer-update tail (extra `push ebx`, difference form instead of two cursors) |
| `?SetWarehouseItem@TCity` | 7/65 | **45/65** | comma-form clamp (`used = field230_[index], value < used`) beat the ternary by 1 byte; remaining gap = register roles only (target: index DI→EDX, take→ESI; ours: index SI→ESI, take→EDI) |
| `?AddWarehouseItem@TCity` | 7/65 | **44/65** | same |
| `?GetMerchantMarineDeciSpeed` | 47/80 | 47/80 | accumulation order `count += v` first kept (the swap is worth 7 bytes under the current layout; reverting costs 7) |
| `?GetMerchantMarineAverageCargoHold` | 56/94 | 56/94 | the same swap was tried and costs 11 bytes here — the two siblings genuinely differ (target: DeciSpeed keeps SUM in EBP / COUNT in the slot; AverageCargoHold keeps COUNT in EBP / SUM in the slot) |
| `?Eat` / `?CalculateEat` / `?ICity` / `?StartCityPhase` | unchanged | unchanged | held at 116/866, 53/1727, 70/647, 81/673 |

### CalculateEat tail-loop decode (target +0x2f0..+0x45d)

The tail is a chain of **min-clamp** steps over the accumulator pairs (VC5's `a < b ? a : b` → `cmp/jl` + a slot store), then the per-resource loop:

- +0x300..+0x30c: `cmp eax,ecx` → slot **0x2c** = min(eax,ecx).
- +0x310..+0x31d: `ebp -= slot0x2c`, `edi -= slot0x2c`, `ebp -= [0x34]`, `esi -= [0x34]` — the four accumulators are decremented by the two clamped amounts.
- +0x31f..+0x336: `eax = [0x30]` (power_), `eax -= (short)[0x34]`, `ecx = (short)edi`, `cmp ecx,eax` → slot **0x3c** = min((short)edi, power_-v); then `ecx = (short)[0x2c]` → slot **0x44** = that value.
- +0x33b..+0x350: `eax = [0x28]`, `eax -= ecx`, `ecx = (short)esi`, `cmp ecx,eax` → slot **0x28** = min((short)esi, that).
- +0x354..+0x36f: `if (gSimMgr->field210_ && gSimMgr->field7c_ == 0) ebp = 0;` — the "no food available" reset (mirrors the candidate's `if (power_->field210_ && gSimMgr->field7c_ == 0) rem = 0;`).
- +0x371..: `esi = [0x58]` (arg pc), `ebx = [0x64]` (arg pe), `lea ecx/[edi],[esp+0x48]` (the local array at 0x48) — the per-resource loop then walks `esi`/`ebx`/`eax`/`edi` as the four output-array bases with `edi`/`eax` running the index, and writes each resource's deficit through the pointer registers (the +0x3c1..+0x45d block, which also re-reads slot 0x6c = the `flags` short and clamps against slot 0x20).

Still undecoded: the exact per-slot expression of each of the four 6-short output arrays (the loop body at +0x3c1..+0x45d interleaves three clamp steps per resource), the roles of slots 0x14/0x34/0x38/0x40/0x44 beyond the clamps above, and the nested-scope `sub esp` sizes around the `lea`s of 0x48/0x4e. The inventory from round 11 stands.

## Round 11 — CalculateEat frame inventory (no code change; 76 held)

Shipped state re-verified before any edit (current source reproduces the stored evidence exactly: 76/108 exact, per-member scores identical, a==b, audit clean). No source change was kept this round, so no canonical rebuild was required (the shipped `ucty-a`/`ucty-b` and evidence remain current).

### Target `?CalculateEat` frame inventory

Target prologue: `sub esp,0x44` (17 dwords) + `push ebx/ebp/esi/edi`; saved registers at `[esp+0x44..0x53]`; incoming arguments at `[esp+0x54..0x6b]` (five pointers pa..pe) plus the `flags` short at `[esp+0x6c]`; `ret 0x18`. `[esp+0x00..0x0b]` is the SEH area, so the LOCAL area is `[esp+0x0c..0x43]` = **14 dwords**. The candidate emits `sub esp,0x14` (5 dwords) — its locals are pruned.

| slot | role | written by | read by |
|---|---|---|---|
| 0x0c | `this` copy | `mov [esp+0xc],ebx` @0x007 | — |
| 0x10 | (unused/short packing) | — | — |
| 0x13 | bool local (0 @0x047, 1 @0x3c4) | byte stores @0x047, @0x3c4 | byte |
| 0x14 | int accumulator (7 refs) | — | `mov ebx,[esp+0x14]` @0x225; `mov eax,[esp+0x14]` @0x2ae |
| 0x18 | int/short pair #1 | dword @0x093, word @0x0ca | dword @0x12f; `movsx word` @0x480 |
| 0x1c | int/short pair #2 | dword @0x097, word @0x0da | dword @0x142; `movsx word` @0x48a |
| 0x20 | int/short pair #3 | dword @0x087, word @0x0b2 | dword @0x0ec, @0x293 |
| 0x24 | int/short pair #4 | dword @0x08f, word @0x0be | dword @0x11c; `movsx word` @0x485 |
| 0x28 | int/short pair #5 | dword @0x124, @0x15a | dword @0x1b6, @0x2f9 |
| 0x2c | int/short pair #6 | dword @0x08b, @0x0d6 | dword @0x28f, @0x30c |
| 0x30 | `power_` pointer (10 refs) | @0x013 (ebp), @0x113 (edi) | cmp @0x3b6; dword @0x2de, @0x31f |
| 0x34 | int | @0x2ef, @0x2f5 | @0x310, @0x698 |
| 0x38 | int | once | @0x354, @0x45d |
| 0x3c | int | @0x32c, @0x332 | @0x6a0 |
| 0x40 | int | @0x39f | @0x43a |
| 0x44 | int | @0x02e, @0x33f | @0x6b2 |
| 0x48 | local array base (4 shorts, 0x48..0x4f) | `lea ecx/edi,[esp+0x48]` @0x379, @0x37d; dword element @0x037 (0x4c) | |
| 0x4e | byte/word array base | `lea ebx,[esp+0x4e]` @0x255 | |
| 0x50 | dword + short | dword @0x03b (zero), word @0x229 | |
| 0x52 | short | word @0x1eb | |

Reading: the six int/short pairs (0x18..0x2c) are the per-resource accumulators (each slot holds an int and, in a non-overlapping lifetime, a short — VC5 packs by lifetime overlap); 0x30 is `power_`; 0x13 is a bool; the remaining ints (0x14, 0x34, 0x38, 0x3c, 0x40, 0x44) and the two small arrays (0x48, 0x4e) are the surviving temps. The candidate's reconstruction has the right *kinds* of locals (7 accumulators, two halves, a bool, a local array) but most are pruned because the reconstruction never consumes them.

### Still undecoded (blocks the completed-body reconstruction)

1. The four 6-short output arrays' contents: the target's tail loop (+0x3c1..+0x45d) computes per-resource deficits with min/clamp against the accumulators, the `flags` argument and the pool workers, writing through pointer registers (esi/ebx); the exact expression per output slot is not decoded.
2. Which accumulator maps to which pair slot 0x18..0x2c (inferred by count and by the `flags & 0x1c` block, not proven).
3. The roles of 0x14, 0x34, 0x38, 0x3c, 0x40, 0x44 and of the arrays at 0x48 (4 shorts) and 0x4e (bytes), 0x50/0x52.
4. The nested-scope `sub esp` adjustments around the `lea` of 0x48/0x4e (their exact sizes), which the candidate lacks.
5. The Eat head's 4th accumulator: the target zeroes four int slots before the bool byte; the candidate emits three dword zero-stores plus an early byte. Round 10 showed the missing int is NOT fed by `local_78` (that variant regressed), so it is a differently typed scalar that survives — its producer is inside the undecoded tail computation of (1).

## Round 10 (no closures; 76 held, frame-layout findings recorded)

- **Shipped state re-verified**: the current source reproduces the stored evidence exactly (76/108 exact, per-member byte scores identical, a==b, audit clean) before any edit.
- **Eat frame analysis (measured)**: the target's CalculateEat call passes arrays whose frame slots ascend in the order a,b,d,c,e; the candidate's ascend a,b,c,d,e. The candidate's slot order follows the CALL's argument order, so the target's call must pass the 4th array before the 3rd: `CalculateEat(local_88, local_78, local_64, local_54, local_44, 1)` with the callee's `pc`/`pd` parameter names exchanged (semantics preserved — the bodies' use of `pd` is the 3rd slot in both). This change is byte-neutral (verified per member) and keeps the candidate's slot ORDER aligned with the target.
- **Frame-size facts (per the shared mechanism)**: CalculateEat's target frame is `sub esp,0x44` = 17 simultaneously live dwords; the candidate's is `sub esp,0x14` = 5 — the gap is pruned locals of an incomplete transcription (both builds already use the frame-slot SEH form, so only the local count is at issue). Eat's target head zeroes 4 int slots before the bool byte; the candidate emits 3 dword zero-stores plus an early byte.
- **Measured and reverted**: `local_88[8]`->`[6]` (semantically right — the target's CalculateEat takes four 6-short arrays and one 28-short) gave CalculateEat 53->55 equal bytes but Eat 116->113 (frame shift); int-typed `local_9c`/`sVar10` (107/49); `local_98 += local_78[i95]` (84/46); `cVar2` declared before the CalculateEat call (82/47). All reverted; the byte-neutral state is shipped.
- **Walls confirmed**: array-slot order follows the call's argument order (not the declaration order — swapping two same-size array declarations changes no bytes); the Eat/CalculateEat frame sizes are properties of the completed bodies and cannot be reached by permuting the current locals.

## Round 9 partials (final state, no closures at 76)

- `?Eat`: 758 -> **757** — the `sVar10`/`local_9c` declaration order swapped (which short zero-init lands in which frame slot). Remaining head deltas: the target zeroes 4 int slots before the byte (mine 3 + byte), and the CalculateEat arg-slot layout (target 0x3c/0x48/0x54/0x68/0x70 vs mine 0x30/0x40/0x58/0x70) — the frame's array placement needs the original declaration-order reconstruction; wall noted.
- `?CalculateEat`: 1674 (unchanged) — same frame-layout wall (`sub esp,0x44` + extra zeroed local in the target).
- Mid-family walls confirmed inert this round: `SetOrderCosts` (109 — long-start neutral), `GetCost@TProductionOrder` (120 — cost-temp form worse, early-return amount kept), `GetMaxCost` (122), `GetAvailableCost` (229), `SetQuantity` (124), `TransferWorst` (93, parked).
- `?Eat` call-form notes recorded: `GetTurn` is a direct (non-virtual) call in the target (fixed round 8); `gNotifyMgr->Enqueue` and `ev->IGameEvent` call forms still to be verified against the target's resolved addresses.

## Round 8 partials (no closures at 76)

- `Helper50cef0` converted to a **non-virtual TGreatPower member** (`power_->Helper50cef0()`, thiscall with this=power_ — the target passes ECX=power_) with the host stub updated; four call sites across GetFoodNeeded/PredictedNeeds/CalculateEat/Eat converted.
- `?GetMerchantMarineAverageCargoHold`: 7 -> 38 regression source identified (the round-4 ILaborPool/ctor file-layout move shifted the allocator; decl-order flips under the new layout were both worse) — accepted as the cost of the CreateObject closure.
- `?Eat` head: `GetTurn` confirmed a **direct call** in the target (declared non-virtual on TSimMgr; host stub added) — 762 -> 758.

## Round 6 closure (+1: 74 -> 75)

- `?IPopulationMgr@TPopulationMgr@@QAEXPAVTCity@@@Z` (157 B) **EXACT**. The `new`-expression form matters: the pool assignments go through a **reassigned named temp** — `TLaborPool *p = new TLaborPool; p->ILaborPool(); pool1_ = p;` (repeated ×3) — which makes VC5 fold the inlined ILaborPool into direct `[eax+4]/[eax+8]` stores after the null-merge (matching the target's post-merge zeroing) instead of walking the pointer (`add eax,4`), and places the `poolN_` stores exactly between the merge-tail and the next `new`. The plain `poolN_ = new TLaborPool;` form put the zeroing inside the branch; the direct `poolN_ = new TLaborPool; poolN_->ILaborPool();` form walked the pointer (both reverted).

## Round 6 partial improvements

- `?SetOrderCosts`: 112 -> **109**. The mode dispatch is `if (mode == 0) start = gFirstArmyOrder; else start = gFirstShipOrder & -(mode - 1 == 0);` — the unconditional else-assign (with the branchless mask) eliminates the dead `start = 0` init, matching the target's dec/neg/sbb/not/and idiom partially (mine still emits a test/cmp instead of the full arithmetic; wall noted).
- `?AddTransportedItems()` (no-arg overload): 118 -> **108** — the loop reads **items (`v`) before `have`** (target order); the (short*) overload stayed at 66 (neutral, read-order swap kept).
- `?CalculateEat`/`?Eat` re-diffed after the Helper50cef0 member change: 1668/762 — the member-call barely moved them; they remain skeleton passes (did not fit the timebox).

## Round 7 closure (+1: 75 -> 76)

- `?ReadFrom@TCity@@UAEXPAVTStream@@@Z` (948 B) **EXACT** — the largest single closure of the reconstruction. A sequence of stacked fixes: (1) the version gate reads **`if (gLoadVersion >= 0x45)`** (the old `> 0x44` encoded as `cmp …,0x44/jle` instead of the target's `cmp …,0x45/jl`); (2) every byte-swap loop uses a **named base pointer** (`char *base = (char *)field6c_; stream->Read(base, 0x8c); char *p = base + i15 * 4;`) — the base register then serves both the stream push and the loop walk (applied to the field6c_/stocks_/field1f8_/field230_/field268_/field2c8_ blocks, moving the first diff from +0xfe past +0x1ab); (3) both task-list loops are wrapped in **`if (count > 0)`** guards (the target emits `test eax,eax; jle` before each loop); (4) the second loop's counter is a **named local declared before the guard** (`int i19 = 1; if (i19 <= count) { for (; i19 <= count; i19++) …)`) — the guard compares against the counter register (`cmp ecx,eax`) with the spill after the compare, not an immediate compare with a pre-spill.

## Round 7 partials (final state)

- `?GetMerchantMarineDeciSpeed`: 40 -> **33** — the loop's accumulation order reads **`count += v;` before `sum += w * v;`** under the current layout (which var lands in the EBP register vs the frame slot shifted with the round-4 file layout).
- `?AddTransportedItems()` (no-arg overload): 118 -> **108** — the loop reads **`v` (the Helper508a10 call) before `have`**.
- `?AddToWarehouse` kept at 27 (the items-first read-order swap was neutral there and reverted).
- `?SetQuantity`: 132 -> **124** — the head guard inverts to **`if (qty == 0) { if (field18_ == -1) return 1; } else { … }`** and the mx-check reads **`qty > mx`** (type-first). Remaining diffs are call-adjacent scheduling (city_/field18_/info reload order, register roles edi/eax/bx).
- `?GetCost@TProductionOrder`: the not-found path must return **`field8_ * amount` with `short amount = 0`** — but VC5-mine constant-folds the multiply (`xor eax,eax; ret`) where the target emits the full `movsx eax,[ecx+8]; xor esi,esi; movsx ecx,si; imul` — two forms tried (amount variable, early return), fold-wall noted; kept at 120.
- `?TransferWorst`: the target pins `count` to its 16-bit arg slot (dx cache + slot sync through the else-path) with an EBX zero-constant and this-cursor base; the `short c = count` copy attempt kept the register home (93, wall — allocator-level param-memory-home model).
- `?ICity`/`?CalculateEat`: first diffs are register-role/local-layout (ICity: field268_ lands in ebp vs my edx, the -1 fill reuses eax via `or eax,-1`; CalculateEat: target reserves `sub esp,0x44` with an extra zero-initialized local and this=ebx/power_=ebp) — these need the original's local-declaration-order reconstruction; skeleton semantics already match.

## Round 5 closure (+1: 74 -> 75)

- `?GetFoodNeeded@TCity@@QAEXAAH0@Z` (108 B) **EXACT**. Three stacked fixes: (1) `Helper50cef0` is a **non-virtual member of TGreatPower** called as `power_->Helper50cef0()` (the target passes this=power_ in ECX) — declared in `TGreatPower`, stubbed as `TGreatPower::Helper50cef0` in the host; (2) **power_ is held in a named local** (`TGreatPower *p = power_;` first statement) — the named local gets the dedicated callee-saved ESI home (pushed before the load), which the plain `!power_` test never produced; (3) the assignments are the ORIGINAL order `a = (n+1)/2; b = n/2;` — round-3's "swap" was an artifact of a missing `push edi` shifting the arg slots. The branchless clamp (`sets dl; dec edx; and edi,edx`) now matches too.
- `?GetAvailableCost`/`?GetMaxCost`: the `long result` hoist still does not materialize in either (GetMaxCost kept at 122 with the `type <= 0x1b` form; GetAvailableCost at 229 with the corrected `kCostWeight[type - 0x1e]` divisor).
- `?IPopulationMgr`: the target's post-merge `[eax+4],[eax+8]` zeroing after each `new` is an explicit `poolN_->ILaborPool()` call pattern — adding those calls produced the right post-merge shape but the inlined ILaborPool walks the pointer (`add eax,4`) where the target folds `[eax+4],[eax+8]` direct stores, so the count regressed (95 vs 93) and was reverted. The `new TLaborPool` + explicit `ILaborPool()` structure is recorded here as the likely original source for a future pass.

## Round 4 closures (+3: 70 -> 73)

- `?CreateObject@TLaborPool@@SGPAVCObject@@XZ` (32 B) **EXACT** — the round-1 mystery solved. The constructor must **call `ILaborPool()`** (defined before the ctor, so /Ob2 inlines it): the inlined indexed-loop body schedules the zero materialization *after* the null branch (`add esp,4; test eax,eax; je; xor ecx,ecx; vt; stores`), while every direct-store ctor form hoists `xor ecx,ecx` above the branch (`cmp eax,ecx`). The standalone ctor stays byte-exact (17 B) because the loop body folds into the same `mov eax,ecx; xor ecx,ecx; ...` chain.
- `?GetShipCosts@TCity@@SAXFQAF0@Z` / `?GetArmyCosts@TCity@@SAXFQAF0@Z` (132 B each) **EXACT**. The scan loop must be a **for-header loop over a pointer entry with the counter increment in the header** (`short *entry = &gTaskInfo[i].field0;` declared inside the guard, `for (; i < end; i++, entry += 11)`), the **fill loop lives INSIDE the found-branch with an inline `return;`**, and the exhausted path falls straight out of the loop into its own inline `return;` (no post-loop re-test). This finally materialized the cursor before the first test (`lea esi,[esi*2+abs]; cmp bx,[esi]; je found; inc eax; add esi,0x16; cmp eax,edi; jl`) and kept the exhausted-return inline instead of merged.

## Round 4 notes

- Moving `ILaborPool` above the `TLaborPool` ctor (required for the CreateObject fix) regressed `?GetMerchantMarineAverageCargoHold` from 7 to 38 diffs (`?GetMerchantMarineDeciSpeed` sits at 40) — file-layout-dependent allocator shifts; sum/count role assignment could not be re-matched under the new layout (decl-order flips tried, both worse).
- `?GetMaxCost`: `type <= 0x1b` compare form improved 134 -> 122; the EndCityPhase long-IV loop made it worse (124), reverted to the index loop; `long result = 0` hoist does not materialize.
- `?AddWarehouseItem`: ternary clamp form (`used = value < cur ? value : cur;`) improved 59 -> 58; `?SetWarehouseItem` ternary is byte-neutral at 58 but carries the merge-normalization (`movsx`) the target has.
- `?AddToWarehouse` delta-local experiments regressed (63 vs 27), reverted to the 27-diff form.

## Round 3 closures (+2: 68 -> 70)

- `?GetNextCostType@TCity@@QAEFFFPAF@Z` (182 B) **EXACT**. The last 4 diffs were the loop-init order: the target emits `xor ebp,ebp` (counter init) BEFORE `lea edx,[ecx+abs]` (req pointer init) — declaring **`int i67 = 0;` before the `short *req = ...` init** (decl-order; the decl+assign split went the wrong direction) reproduces it.
- `?FillOrderSheet@TProductionOrder@@QAEXPAUOrderSheet@@F@Z` (171 B) **EXACT**. Fixes: (1) the type==0x1d store targets **`sheet->field5a_` (+0x5a)**, not `field0_[44]` (+0x58 — 0x58/0x59 are covered by the reset's `stosw`); (2) the negative clamp is a **ternary** — `short val = v < 0 ? 0 : (short)v;` — which compiles branchlessly (`sets al; dec eax; and eax,ecx`) instead of `jns/xor`. Everything upstream (inline ResetOrderSheet `rep stosd 0x16`+`stosw`, GetFirstCostType call, while-loop shape) already matched thanks to the round-2 `#pragma auto_inline` fix.

## Round 3 partial improvements

- `?GetFirstCostType@TCity@@QAEFFPAF@Z`: 98 -> **86**. The `int base = order * 0x16` + explicit `(char *)gTaskInfo + base + n` addressing (the proven GetNextCostType form) produced the materialized multiply (`shl eax,1`) with `[reg+disp]` loads. Remaining 86 diffs are prologue/return-width allocation: target hoists `or eax,-1` into the prologue (order sign-extends into ECX because EAX holds the default), materializes `mov eax,0x1c` 32-bit BEFORE the out-null test with a shared ret; mine keeps movsx in EAX, loads out first, materializes `mov ax,0x1c` 16-bit per block. Int-result-local attempts did not move the hoist.
- `?GetAvailableCost@TCity@@QAEJF@Z`: 231 -> **229**. Semantic fixes from a full target read: the 0x1e..0x21 divisor is **`kCostWeight[type - 0x1e]`** (the old source indexed `kCostWeight[type]` — out of bounds!), both pool pointers pre-load, and the clamp/min/rem dataflow matches. The target hoists `xor eax,eax` (long-typed result — the hoist survives on `long` returns unlike short) and loads the type 32-bit into ESI after the pushes; mine still loads 16-bit AX before the pushes.
- `?GetOrderByMaterial@TCity@@QAEPAVTProductionOrder@@F@Z`: 170 -> 164. Semantic fixes: the replacement condition is **`mb - b > ma - a`** (each candidate's MaxOrder minus its own field8_), and the reads are ordered `a`, `ma` (call), `b`, `mb` (call). The target keeps field268_ indexed via a spilled this-slot and orders_ as a cursor with an entry-jmp loop; mine cursors both.
- `?GetShipCosts`/`?GetArmyCosts` stand at 59 each (round-2 state kept).

## Round 2 closures and near-misses (+1: 67 -> 68)

- `?GetCivilianCosts@TCity@@SAXFPAFQAF1@Z` (130 B) **EXACT**. Fixes: (1) the -1-initialized output array is the **3rd parameter** (`b`) and the 0-initialized one the 4th (`c`): mats go to `b`, amounts to `c`, `cost0` to `*a`; (2) comparisons read type-first (`type == gTaskInfo[idx].field0`); (3) the scan is a **pointer loop with an int-typed address IV**: `short *p = &gTaskInfo[idx].field0; for (; (long)p <= (long)&gTaskInfo[30].field0; p += 11, idx++)` — the `(long)` casts force the signed `jle` against the absolute end pointer (plain pointer compares compile unsigned `jbe`).
- `?GetNextCostType@TCity@@QAEFFFPAF@Z` (182 B): 155 -> **4 diffs**. Key fixes: (1) `GetFirstCostType` wrapped in `#pragma auto_inline(off)/(on)` — VC5 inlines it into GetNextCostType otherwise, while the target calls it (definition order does not prevent the inline); (2) whole-function result-local form (`short result = -1` + `bool after = false` first, loop-top `if (result != -1) break;`, no early returns); (3) the entry table accessed through a named **`int base = order * 0x16`** with explicit `(char *)gTaskInfo + base + n` byte addressing — materializes the multiply (`shl ecx,1`) instead of scale-2 SIB loads; (4) the req walk uses a pointer anchored at the mat (`short *req = ... + base + 6; mat = *req; *out = req[1]; for (...; i67++, req += 2)`). Remaining 4 diffs: loop-init instruction order (`lea edx,[ecx+abs]` vs `xor ebp,ebp` swapped).
- `?GetShipCosts` / `?GetArmyCosts` (132 B): 61 -> 59. The two output arrays were swapped in the source: the target initializes **`a` to -1 (mats)** and **`b` to 0 (amounts)**; comparisons read type-first (`type != gTaskInfo[i].field0`). The scan loop still rotates in mine (first test uses the scaled `[11i*2+abs]` form with the cursor materialized after; target materializes `lea esi,[esi*2+abs]` before the loop and back-edges to the test with an inline return).
- `?GetFirstCostType@TCity@@QAEFFPAF@Z`: semantic fix — the third case returns **the mat itself** (`return *(short *)(p + 6)`) with `*out = amount` (`p + 8`), not `return 0x1e` with `*out = field0` (target: `mov eax,edx` + `[ecx+0x749c60]` store). Byte shape still 98 diffs: target materializes the multiply (`shl ecx,1`) with `[reg+abs]` loads; every source form tried (short-pointer, char-pointer, named int base, pre-initialized result local) keeps scale-2 SIB scale-at-use forms.
- `?GetMerchantMarineAverageCargoHold` / `?GetMerchantMarineDeciSpeed`: constant-return width experiments (0U/1U literals, folded comparisons `return count == 0;`, named int half, decl/accumulation order) all still materialize `mov ax,1`/`xor ax,ax`; declaration-order swaps flip which local gets the frame slot but the target's sum/count role assignment was not reproduced.
- `?GetMaxCost` 0x1d weight-loop: EndCityPhase's long-IV form made it worse (141 vs 134), reverted.

Durable levers discovered this round: `#pragma auto_inline(off)` to keep call sites as calls; `(long)`-cast pointer loop conditions for signed `jle`; `int base = order * 0x16` byte addressing for materialized multiplies; output-array role assignment must be read from the target's arg-slot stores before trusting parameter names.

## Round 1 closures (9 functions: 58 -> 67)

- `?ILaborPool@TLaborPool@@QAEXXZ` (11 B) and both `SetPopulation` overloads (35/92 B): the 11-byte `lea eax,[ecx+4]; xor ecx,ecx; mov [eax],ecx; mov [eax+4],ecx` form comes from an **indexed loop over the cast array without a pointer local**: `for (int i = 0; i < 2; i++) ((long *)workers_)[i] = 0;`. A named `long *w` local folds (wrong), `memset` gives the `add ecx,4` form (wrong), and at inline sites the callee-this must stay in ECX (the direct member form keeps it; a pointer-local body drops it to EAX).
- `?CreateObject@TLaborPool@@SGPAVCObject@@XZ`: still open (9 diffs). The target keeps `xor ecx,ecx` after the null branch (`test eax,eax`); every source form tried (two long stores, pointer local, memset, loop, named CreateObject temp) hoists the xor above the branch (`cmp eax,ecx`). The target's own `TCity` CreateObject uses the hoisted form, so the difference is real but its source trigger is still unknown.
- `?GetCost@TCity@@QAEFFF@Z` (120 B): `TTaskInfo.req` must be a **flat `short req[8]`** (pairs accessed as `req[i*2]`/`req[i*2+1]`), not `TCostPair req[4]`. The pair-struct form makes VC5 encode scale-4 SIB addressing (`[edx+eax*4+disp]`); the flat 2*i form reproduces the target's `add eax,eax` + `[edx+eax*2+disp]`. `GetOrderCosts@TProductionOrder` (constant indexes) stayed exact through the change.
- `?ResetOrderSheet@TProductionOrder@@QAEXPAUOrderSheet@@@Z` (32 B): `OrderSheet.field0_` is 45 shorts (0x00..0x59), not 28 + pad; the loop bound 45 compiles to `rep stosd 0x16` + `stosw`. The type==0x1d write goes to `field0_[44]`.
- `??1TMessageEvent@@UAE@XZ` (80 B): the target's destructor is the **compiler-generated implicit one** (no `virtual ~TMessageEvent()` declaration, no empty definition). The explicit-empty-destructor form adds the early `mov [esi], <vftable>` store; the implicit form (instantiated here by the `new TMessageEvent` in `Eat`) reproduces the target exactly.
- `?EndCityPhase@TCity@@QAEXXZ` (85 B): weight-table walk must use a **`long` holding the array address** (`long w = (long)kCostWeight; ... *(const short *)w ... while (w <= (long)kCostWeight + 6)`) with the worker element indexed (`pop_->pool2_->workers_[idx]`). Pointer-pointer forms fold the worker cursor into a difference (`sub edx,eax`) and compare unsigned (`jbe`); the long form keeps both cursors and the signed `jle` against the end address. `field31_ = sum >= 2` must be written as if/else constant stores (`if (sum > 1) field31_ = 1; else field31_ = 0;`).
- `?GetArmyOrderByType` / `?GetShipOrderByType` (82 B each): loop counter must be **`int` with the `field268_` index cast `(short)`** and the result in a pre-initialized named local (`TProductionOrder *result = 0; ... result = orders_[i]; break;`), not a short counter and not early returns. This reproduces `movsx edx,di` for the short-array index, the 32-bit `cmp edi`, and the direct `[ecx+edi*4+0x134]` tail.
- `?GetMerchantMarineAverageCargoHold@TCity@@QBEFXZ` (98 B): loop now exact (`int v/w` locals for the sign-extending loads, cursor EBX, v in EDI, count pinned to the frame slot, `if (count != 0) return expr;` inverted tail). Remaining 7 diffs: the constant path emits `mov ax,1`; the target has `mov eax,1` — no source form found yet ((short) cast or not changes the tail shape).

## File inventory

- `.local/m5/modules/ucity/src/decls.h` — private declarations for the unit classes (`TLaborPool`, `TCity`, `TPopulationMgr`, `TProductionOrder`), external helper classes/types, data layouts and helper prototypes.
- `.local/m5/modules/ucity/src/UCity.cpp` — candidate source for all 108 code members and all 13 data objects (globals/initializers, class records/vtables/strings).
- `.local/m5/modules/ucity/src/host.cpp` — external link stubs, class records for base classes, global storage and `main`.
- `.local/m5/modules/ucity/compile.sh`, `build.sh` — isolated staging `D:\ucty\` (`/mnt/c/Temp/openimp2/src-d/ucty/`), temp `D:\ucty\tmp`, tags `ucty-a` / `ucty-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and `nafxcw.lib winmm.lib user32.lib`.
- `.local/m5/modules/ucity/members.py`, `members.json` — 121 rows: 5 initializers + 103 named functions + 13 data objects.
- `.local/m5/modules/ucity/build-a/`, `build-b/` — copied build outputs (`UCity.obj`, `host.obj`, `host.exe`, `host.map`, logs, `host.ilk`).

## Placement and reconstruction notes

- `units.py UCity.obj` reports shift `0x5680` (support 37/102, alternatives `0x5b10:35`, `0x5640:31`). The map-relative shift is only a voting heuristic; the target unit occupies `0x4d7e00..0x4dd3b0` (108 functions, 16,053 body bytes; map symbols align by order with shifts varying 0x5680..0x5b10). The target has 10 unlisted code functions (5 global initializers and the `TGameEvent`/`TMessageEvent` COMDAT copies) plus 98 unique map code addresses (102 map rows with four `??_E`/`??_G` alias pairs).
- Data shifts: runtime records/vtables `+0x13f028`; string literals `+0x10218`; target rows are records `0x6fa0d8/0x6fa0f0/0x6fa108/0x6fa120`, vtables `0x6fa198/0x6fa1c8/0x6fa220/0x6fa250`, strings `0x749c14..0x74a414`.
- The unit also emits local constant pools/float constants (`0x6fa020` weight table `1,4,6,8`, float costs) and file-scope BSS state (`gFirstArmyOrder`, `gFirstShipOrder`); these are not map member rows. The five file-scope dynamic initializers correspond to the standard `GPoint`/`GRect`/`GFlag` objects (`0x4dbdf0`, `0x4dbe10`, `0x4dbe30`, `0x4dbe60`, `0x4dce80`).
- `TCity` layout recovered from code/streams: size `0x338`, fields at `+0x6c` (35 longs), `+0xf8` `TGreatPower*`, `+0xfc` stocks[28], `+0x134` 45 `TProductionOrder*`, `+0x1e8` `TPopulationMgr*`, `+0x1f0` `TTaskList*`, `+0x1f4` `TPtrList*`, `+0x1f8`/`+0x230` 28 shorts, `+0x268` 45 shorts, `+0x2c4` long, `+0x2c8` 28 longs. `TLaborPool` is 12 bytes with 4 worker shorts; `TPopulationMgr` is `0x4c` bytes; `TProductionOrder` is `0x1c` bytes.

## Evidence summaries

Public summary (`ucty-a-public.json`), key numbers:
```json
{
  "summary": {
    "data": {
      "bytes_compared": 121, "bytes_equal": 121, "exact": 5,
      "exact_outside_relocations": 9, "missing": 0, "objects": 13,
      "relocation_bytes": 236
    },
    "functions": 108,
    "object": {
      "bytes_compared": 14598, "bytes_equal": 6659, "compared": 108,
      "exact_outside_relocations": 81, "missing": 0, "raw_exact": 24,
      "relocation_bytes": 1455
    },
    "linked": {
      "compared": 108, "exact": 24, "exact_bytes": 897,
      "exact_with_padding": 24, "exact_with_padding_bytes": 1104, "missing": 0
    }
  }
}
```

- `ucty-a.json`, `ucty-b.json`: 121 rows each; `reports-ucty-a/` and `reports-ucty-b/` have 121 linked reports each.
- Object: **81/108** exact outside relocations, **6659/14598** unmasked bytes equal, 1455 relocation bytes, 24 raw exact (round 44 — the call-target check ✓: `?StartCityPhase` fixed twice ✓, +15 on the proxy ✓).
- Data: 13 objects, 121/121 compared bytes equal; 9 exact outside relocation masks (4 records + 5 strings), 5 raw exact strings, 236 relocation bytes; 4 vtables 100% masked.
- `ucty-a` and `ucty-b` member lists verified identical (**81 EXACT each**, no count or set differences ✓).

## Two-build hashes

- `ucty-a` (round 47): `UCity.obj` `c8860119b8647b53eca25f6b402a46c84744ab95d051e4832524478eaedb4734`, `host.exe` `4b02fd5da53681e8e5bacc5d26f217bc087af02bb585cca83e1f120ce708a203`, `host.map` `0ffe7f8aaa6412868181b700a5a68aaee129f0153054a85579df7ac5cf5abb87`, `host.obj` `91f05ec55ab940c104758889016df849676a108afe499ca2dcc7e6cb423a8ec9`
- `ucty-b` (round 47): `UCity.obj` `d6d7a0b91377f94ad3936a34534a21660efcbd7060814bc255808869d34741f1`, `host.exe` `887cb51f3fb314324ec2e1a5be10f25472a2c9862bb390625304178e64009544`, `host.map` `06a0f298417ed6307792b5a65256f147f1c6f4f93a9ae67c1d9dc1f95ee037f7`, `host.obj` `9b0eab96cb9f7040267b7d3c3aecd2f5b3a6dd1225f26340759c7f8ba0627b09`
- Earlier rounds (superseded): round 44 a obj `191d8277…`, b obj `a3e12313…`; round 42 a obj `ee02d1eb…`, b obj `9962bd26…`; round 41 a obj `421bea84…`, b obj `4cd956c5…`; round 39 a obj `c0592ad7…`, b obj `4459153c…`; round 38 a obj `39042dbd…`, b obj `58819a23…`; round 37 a obj `b9a911c6…`, b obj `2660d623…`; round 28 a obj `7e6b4ce1…`, b obj `8d85aafe…`; the adopted baseline (round 36) a obj `473a9a45…`, b obj `3d712c58…`.
- Member bytes and evidence summaries are identical between a and b (verified: 76 exact each, same member set); the archive hashes differ only through embedded COFF/PE/map timestamps and incremental-link bookkeeping.
- Earlier rounds (superseded): round-6 a obj `6913bc91…`, b obj `06ce6595…`; round-5 a obj `5a88a3c9…`, b obj `0145c10e…`.
- Round-2 hashes (superseded): a obj `c5450fe1…`, b obj `5ebc7bb7…`.

## Input audit

`input_audit_ucty_public.json` (regenerated round 2): 3 source files, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in the reference; 0 placeholder marker lines; 5 string literals all present in the reference. The two `binary_inputs` rows are the compile.sh/build.sh script files passed as `--input` (same as other shipped modules). No reference bytes, byte arrays, hex escapes, or inline assembly are embedded in the candidate sources.

## Member table

See `.local/evidence/modules/ucty-a.json` for the full 121-row table. Residual summary (41 non-exact code members, ordered by target address, with unmasked equal/compared bytes):

| target | size | eq/cmp | name |
|---|---:|---|---|
| 0x004d7e00 | 32 | 15/24 | `?CreateObject@TLaborPool@@SGPAVCObject@@XZ` (xor-schedule form unknown) |
| 0x004d7fe0 | 98 | 5/98 | `?TransferWorst@TLaborPool@@QAEFPAV1@F@Z` |
| 0x004d81a0 | 739 | 70/647 | `?ICity@TCity@@QAEXPAVTGreatPower@@@Z` |
| 0x004d8550 | 948 | 410/892 | `?ReadFrom@TCity@@UAEXPAVTStream@@@Z` |
| 0x004d8eb0 | 725 | 82/673 | `?StartCityPhase@TCity@@QAEXXZ` |
| 0x004d92d0 | 66 | 21/66 | `?AddToWarehouse@TCity@@QAEXPAF@Z` (only `movsx edx,dx` placement left) |
| 0x004d93c0 | 302 | 28/286 | `?BorrowOrderCosts@TCity@@QAEDPAVTProductionOrder@@D@Z` |
| 0x004d9540 | 1227 | 46/1091 | `?Produce@TCity@@QAEFPAVTProductionOrder@@PAFPAVTLaborPool@@@Z` |
| 0x004d9b50 | 199 | 21/179 | `?CreateShips@TCity@@QAEXFF@Z` |
| 0x004d9c60 | 105 | 39/105 | `?AddTransportedItems@TCity@@UAEXPAF@Z` |
| 0x004d9cf0 | 130 | 4/122 | `?AddTransportedItems@TCity@@UAEXXZ` |
| 0x004d9e00 | 84 | 15/80 | `?GetMerchantMarineDeciSpeed@TCity@@QBEFXZ` (tail: sum/count register roles swapped) |
| 0x004d9e80 | 98 | 91/98 | `?GetMerchantMarineAverageCargoHold@TCity@@QBEFXZ` (only `mov ax,1` vs `mov eax,1`) |
| 0x004d9f10 | 303 | 2/279 | `?PickRandomMerchantVictims@TCity@@QAEFFPAF@Z` |
| 0x004da090 | 196 | 13/188 | `?PredictedNeeds@TCity@@UAEPAFXZ` |
| 0x004da2b0 | 65 | 7/65 | `?SetWarehouseItem@TCity@@QAEXFF@Z` |
| 0x004da320 | 65 | 6/65 | `?AddWarehouseItem@TCity@@QAEXFF@Z` |
| 0x004da450 | 121 | 4/97 | `?InitOrderCosts@TCity@@QAEXXZ` |
| 0x004da4f0 | 141 | 9/121 | `?SetOrderCosts@TCity@@QAEXFFF@Z` |
| 0x004da5b0 | 307 | 10/255 | `?GetProductCost@TCity@@QAEFFFF@Z` |
| 0x004da740 | 132 | 55/116 | `?GetShipCosts@TCity@@SAXFQAF0@Z` |
| 0x004da800 | 132 | 55/116 | `?GetArmyCosts@TCity@@SAXFQAF0@Z` |
| 0x004da8c0 | 130 | 46/118 | `?GetCivilianCosts@TCity@@SAXFPAFQAF1@Z` |
| 0x004da980 | 114 | 8/106 | `?GetFirstCostType@TCity@@QAEFFPAF@Z` |
| 0x004daa20 | 182 | 11/166 | `?GetNextCostType@TCity@@QAEFFFPAF@Z` |
| 0x004dab10 | 259 | 8/239 | `?GetAvailableCost@TCity@@QAEJF@Z` |
| 0x004dac70 | 159 | 13/147 | `?GetMaxCost@TCity@@QAEJF@Z` |
| 0x004dad40 | 214 | 10/210 | `?DeductCost@TCity@@QAEXFJ@Z` |
| 0x004dae60 | 157 | 6/153 | `?AdjustUnavailableCost@TCity@@QAEXFJ@Z` |
| 0x004daf50 | 563 | 38/523 | `?TryToUseFreeStuff@TCity@@QAEXXZ` |
| 0x004db220 | 505 | 38/409 | `?DamageUnits@TCity@@AAEXFFFF@Z` |
| 0x004db4a0 | 108 | 17/100 | `?GetFoodNeeded@TCity@@QAEXAAH0@Z` |
| 0x004db530 | 1779 | 59/1727 | `?CalculateEat@TCity@@QAEDQAF0000G@Z` |
| 0x004dbe90 | 994 | 116/878 | `?Eat@TCity@@AAEXXZ` |
| 0x004dc520 | 192 | 10/180 | `?GetOrderByMaterial@TCity@@QAEPAVTProductionOrder@@F@Z` |
| 0x004dc7d0 | 157 | 25/133 | `?IPopulationMgr@TPopulationMgr@@QAEXPAVTCity@@@Z` |
| 0x004dc9c0 | 131 | 3/123 | `?PredictedNeeds@TPopulationMgr@@QAEPAFXZ` |
| 0x004dceb0 | 246 | 12/214 | `?MaxOrder@TProductionOrder@@QAEFF@Z` |
| 0x004dd120 | 167 | 18/155 | `?SetQuantity@TProductionOrder@@QAEDF@Z` |
| 0x004dd230 | 171 | 14/159 | `?FillOrderSheet@TProductionOrder@@QAEXPAUOrderSheet@@F@Z` |
| 0x004dd310 | 160 | 23/144 | `?GetCost@TProductionOrder@@QAEJF@Z` |

(Exact per-member rows for all 121 members are in the evidence JSON; the 75-exact round-6 ledger plus the round-7 closure make the current 76.)

## Exact ledger expectation (partial)

The 76 exact members earn exact credit; the 32 non-exact code members above remain approximate and are not claimed as exact. The exact set is the previous 58 plus: `?ILaborPool@TLaborPool@@QAEXXZ`, `?SetPopulation@TPopulationMgr@@QAEXF@Z`, `?SetPopulation@TPopulationMgr@@QAEXFFFF@Z`, `?GetCost@TCity@@QAEFFF@Z`, `?ResetOrderSheet@TProductionOrder@@QAEXPAUOrderSheet@@@Z`, `??1TMessageEvent@@UAE@XZ`, `?EndCityPhase@TCity@@QAEXXZ`, `?GetArmyOrderByType@TCity@@QAEPAVTProductionOrder@@F@Z`, `?GetShipOrderByType@TCity@@QAEPAVTProductionOrder@@F@Z` (rounds 1–2); `?GetCivilianCosts@TCity@@SAXFPAFQAF1@Z`, `?GetNextCostType@TCity@@QAEFFFPAF@Z`, `?FillOrderSheet@TProductionOrder@@QAEXPAUOrderSheet@@F@Z` (round 3); `?CreateObject@TLaborPool@@SGPAVCObject@@XZ`, `?GetShipCosts@TCity@@SAXFQAF0@Z`, `?GetArmyCosts@TCity@@SAXFQAF0@Z` (round 4); `?GetFoodNeeded@TCity@@QAEXAAH0@Z` (round 5); `?IPopulationMgr@TPopulationMgr@@QAEXPAVTCity@@@Z` (round 6); `?ReadFrom@TCity@@UAEXPAVTStream@@@Z` (round 7).

## Interrupted-round repair (2026-12-30, session quota exhaustion)

The round that followed the last verified state was killed mid-experiment by the provider's weekly limit. The source was left newer than the canonical builds. Repair: the interrupted source was compiled and measured (this module: exact counts unchanged from the last verified round, see the evidence above), the canonical builds a/b were rebuilt from it, evidence and input audit regenerated, a==b verified. `ucitydialogs` additionally needed three mechanical host.cpp fixes from the half-applied edit (v92 and GetUnits signatures aligned to decls.h, one duplicated TSimMgr::Sound definition removed). No member count changed by the repair.

## Round 13 — result-local restructure + double-call pattern (76 exact; two members improved)

Shipped state re-verified before any edit (76/108 exact, per-member scores identical, a==b, audit clean). All scores below are read from the regenerated per-member evidence (object `equal_unmasked_bytes` plus the linked report's `first_difference` / `differing_bytes`).

### Accepted changes (both metrics improved)

| member | equal bytes | first_difference | differing_bytes | what changed |
|---|---|---|---|---|
| `?GetFirstCostType@TCity` | 8/98 → **76/98** | 19 → **19** (object 2 → 40) | 105 → **35** | the function now has a **single exit through the `int result` local**: each block assigns `result` (0x1c / 0x1d / the mat) and the tail returns `result`. The default `-1` is therefore materialized once (`or eax,-1`) instead of each block narrowing its own constant (`mov ax,0x1c`); the returns are 32-bit (`mov eax,0x1c`) like the target's. The early-return form was the old shape. |
| `?PickRandomMerchantVictims@TCity` | 2/275 → **9/275** | 0 → 0 | 299 → **294** | the helper is called **twice** — the original wrote `if (Helper5993e0(i) == 0 \|\| Helper5993e0(i) == 1)`, and VC5 cannot CSE a call with side effects, so the target emits two calls. The cached `short s = Helper…` form (one call) was the old shape. |

Measured and reverted (regressions): `int result` single-exit on `?GetMaxCost` (25→8 equal, first_difference 0→3), the int-copy lever on `?AddTransportedItems(short*)` (39→6 equal, first_difference 1), the int-copy lever on `?GetCost@TProductionOrder` (no change), the `count += v` / `sum += w*v` swap on `?GetMerchantMarineAverageCargoHold` (56→45 equal). `?SetWarehouseItem` 45/65 and `?AddWarehouseItem` 44/65 (the round-12 gains) are held; `?AddToWarehouse` is back at 39/66 with first_difference 26 per the round-12 correction and was not touched.

### CalculateEat tail-loop decode (+0x371..+0x470) — the per-resource computation

Register roles at the loop: `esi` = the 2nd argument (the 6-short array `pb`), `ebx` = the 5th argument (the 28-short array `pe`), `eax` = the resource index, `[esp+0x48]` = a **4-short local array** (the candidate's `local_c` is 6 shorts — the target's is 4), `[esp+0x6c]` = the **`flags` short, which is MUTATED** (the candidate treats it as read-only), `bp` = the third accumulator, `[esp+0x20]` = the running "available" value.

Per resource i, the target computes three clamped deficits:

1. `out1[i] = min(available, local_c[i])`; `available -= out1[i]` (+0x3cb..+0x3de, `mov word [esi+eax],cx`).
2. `out2[i] = min(flags, local_c[i] - out1[i])`; `flags -= out2[i]` (+0x3e9..+0x407, `mov word [ebx+eax],cx`, `sub edx,ecx` → `[esp+0x6c]`).
3. `out3[i] = min(acc3, local_c[i] - out2[i] - out1[i])` (+0x422..+0x438: `ecx = local_c[i] - out2[i] - out1[i]`, `edx = (short)bp`, `min` → store).
Each step is guarded: the loop advances only when `available == 0 && flags == 0 && acc3 == 0` (+0x3db..+0x420), and the bool at 0x13 is set to 1 on the first pass (+0x3c4).

Still undecoded: the **fourth** 6-short output array's expression (only three writes are visible in the +0x371..+0x470 window), the exact accumulator-pair ↔ slot 0x18..0x2c mapping (the six pairs are the per-resource accumulator inputs), the roles of slots 0x14/0x34/0x38/0x40/0x44 beyond the clamp chain of round 12, and the nested-scope `sub esp` sizes around the `lea`s of 0x48/0x4e. Two structural facts to carry into the next round: the target's local array is **4 shorts** (not 6) and the **`flags` argument is decremented** by the second clamp — both are semantic corrections for the candidate's body.

## Round 14 — single-exit sweep + member-helper call shape (76 exact; two members improved)

Shipped state re-verified before any edit (76/108 exact, per-member scores identical, a==b, audit clean). Scores below are read from the regenerated per-member evidence.

### Accepted changes

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?GetAvailableCost@TCity` | 10/239 → **32/239** | 0 → 0 | 250 → **226** | **single-exit result local**: every block assigns a `long result` and the function returns it once (`result = (long)stocks_[type] - field6c_[type];` / `result = power_->Method5055e0();` / `result = sum - field6c_[29];` / `result = rem + (v - used);`), so the default 0 is materialised once (`xor eax,eax`, as the target does at +07) instead of per-block. |
| `?AddTransportedItems@TCity@@UAEXXZ` | 14/122 → **18/122** | 10 → 10 | 116 → **112** | `Helper508a10` is a **non-virtual member of TGreatPower** (the target loads `[ebp+0xf8]` into ECX before each call — this=power_), and the loop calls it as `power_->Helper508a10(i51)`. The host stub moved accordingly. |
| `?CalculateEat@TCity` | 53/1727 → **54/1727** | 2 → 2 | 1674 → **1673** | side effect of the decls change (one byte). |

Measured and reverted (regressions): the single-exit form on `?GetMaxCost` (25/159 → 8/159, first_difference 0 → 3) — **tried twice**; the uncached three-call form of `?AddTransportedItems()` (18 → 4 equal, first_difference 10 → 0); the `count += v` / `sum += w * v` swap on `?GetMerchantMarineAverageCargoHold`. The single-exit lever only applies where the target materialises a default early: it helped `?GetFirstCostType` (round 13) and `?GetAvailableCost`, and it does not fit `?GetMaxCost` (whose target keeps per-block inline `ret 4`s).

### Double-call scan (agenda item 3)

Target functions that call one helper more than once: `?ICity` (4×), `?ReadFrom@TCity` (2×), `?StartCityPhase` (2/3/2×), `?BorrowOrderCosts` (2×), `?Produce` (2/2/2×), `?CreateShips` (2×), `?AddTransportedItems()` (3×), `?PickRandomMerchantVictims` (4/2/3×), `?DamageUnits` (2/2/4/2/2×), `?CalculateEat` (6/3/3×), `?Eat` (2/2/2×), `??1TMessageEvent` (2×), `?GetOrderByMaterial` (2×), `?IPopulationMgr` (3×). The uncached form is only worth writing where the target's repeat is *the same call in both branches of a condition* — the confirmed case remains `?PickRandomMerchantVictims` (`Helper5993e0(i) == 0 || Helper5993e0(i) == 1`). `?AddTransportedItems()`'s third call is the same pattern (the branch's else-value is a fresh call) but writing it that way **regressed** (18 → 4 equal); the member-call form with caching is the accepted shape.

### CalculateEat decode — the remaining items (round 12/13 material completed)

* **Frame**: there is exactly **one** stack adjustment (`sub esp,0x44` … `add esp,0x44`) — no nested scopes. `lea ecx,[esp+0x48]` and `lea ebx,[esp+0x4e]` therefore address **one local array of 4 shorts** at 0x48 (elements +0,+2,+4,+6 → the 4th at 0x4e). The candidate's `local_c[6]` is wrong: it must be **4 shorts**, and the writes to `local_c[4]/local_c[5]` are reconstruction artifacts.
* **The four output arrays** (args pa..pe at [esp+0x54..0x64]):
  - `pb` (arg2, ESI) — `pb[i] = min(available, local_c[i])`, then `available -= pb[i]` (+0x3cb…+0x3de).
  - `pe` (arg5, EBX) — `pe[i] = min(flags, local_c[i] - pb[i])`, then **`flags -= pe[i]`** (+0x3e9…+0x407) — the `flags` short at [esp+0x6c] is **mutated**, which the candidate does not do.
  - `pc` (arg3, via [esp+0x40]) — `pc[i] = min(acc3, local_c[i] - pe[i] - pb[i])` (+0x422…+0x444).
  - `pd` (arg4) — written in the tail at element offsets +2/+4/+6 (`mov word ptr [esi+6],ax` with ESI=[esp+0x60]).
  The loop advances only when `available == 0 && flags == 0 && acc3 == 0` (+0x3db…+0x420); the bool at 0x13 is set on the first pass.
* **Slots**: 0x18..0x2c are the six int/short accumulator **pairs** (one per resource value); 0x30 = `power_`; 0x34/0x38/0x3c/0x40/0x44 are the clamp-chain temporaries (`[esp+0x40]` holds arg3 = `pc` for the third output write; `[esp+0x14]`/`[esp+0x38]` are re-loaded later in the tail); 0x20 = the running "available"; 0x6c = the mutated `flags`; 0x48 = the 4-short local array.
* The clamp chain before the loop (+0x300…+0x350) overwrites slots **0x2c, 0x3c, 0x28, 0x44** with min-results, i.e. the six accumulator pairs are progressively clamped against each other and against `power_`/the `flags` short before the per-resource loop starts.

Still undecoded: the exact per-resource producer of the six accumulator pairs (which array element feeds which pair) and the tail's remaining writes to `pd[2]/pd[3]/…`.

## Round 15 — systematic sweep + helper-member audit (76 exact; no member changed)

Shipped state re-verified before any edit (76/108 exact, per-member scores identical, a==b, audit clean). **No member was changed this round**: every experiment was measured and reverted. The canonical builds were refreshed anyway so the artifacts provably correspond to the final source (the member-level output is byte-identical to the previous build).

### Systematic single-exit sweep (agenda item 2) — verdict: no new members

Scanning every target listing for the pattern (early default materialisation + per-block constants + single ret) yields exactly the three functions already tried:

| target function | default | block constants | rets | outcome |
|---|---|---|---|---|
| `?GetFirstCostType` | `or eax,-1` @0x5 | 2 | 3 | **accepted in round 13** (8→76 equal) |
| `?GetAvailableCost` | `xor eax,eax` @0x7 | 1 | 5 | **accepted in round 14** (10→32 equal) |
| `?GetMaxCost` | `xor eax,eax` @0x7 | 1 | 5 | **wall** — the single-exit form regresses it (25→8 equal, first_difference 0→3); tried in rounds 13 and 15, its target keeps per-block inline `ret 4`s |
| `?EndCityPhase`, `?GetProductByOrder`, `?GetOrderByMaterial`, `?GetArmyOrderByType`, `?GetShipOrderByType`, `?GetProduct@TProductionOrder`, `?ResetOrderSheet`, `?FillOrderSheet`, `?CreateObject@TPopulationMgr`, `_$E133/_$E136` | default present | 0 | 1–2 | no per-block constants → the lever does not apply (and all of these are already exact or byte-limited elsewhere) |

### Helper-member audit (agenda item 3)

Scanning the target for calls preceded by a load of the `power_` field (`[+0xf8]`) into ECX — the round-14 `Helper508a10` pattern — finds: `?StartCityPhase` (virtual `call [edx+0x34]`), `?EndCityPhase` (virtual `[edx+0x158]`), `?Produce` (3 virtual + 2 direct), `?GetAvailableCost`/`?GetMaxCost` (direct `Method5055e0` — already a non-virtual member ✓), `?DamageUnits` (direct), `?MaxOrder@TProductionOrder` (direct), `?CalculateEat` (3× `0xfff2d375` + 3× `0xfff262e1`, both with this=power_), `?AddTransportedItems()` (3× `0xfff296e2` — **converted and accepted in round 14**).

Converting CalculateEat's `Helper501a90` to a `TGreatPower` member (the shape the target's two receiver-carrying helpers imply) was **measured and reverted**: `?CalculateEat` fell 54 → 46 equal bytes (first_difference unchanged at 2) — the target's two helpers are therefore *not* the candidate's single `Helper501a90`, so the receiver alone is wrong. Two distinct power_-member helpers (3 calls each) are still to be identified.


### Boolean-materialisation scan (shared lever)

Scanning the UCity targets for the `mov al,1` / `xor al,al` / `test al,al` / `setl`+`test`+`sete` normalisation shows the pattern occurs in **only one** member of this unit: `?TryToUseFreeStuff` (+0x152 `mov al, byte ptr [ecx+0x1a]; test al,al; je` and +0x21c `mov al, byte ptr [esp+0x13]; test al,al; jne` — the bool local at [esp+0x13] read back). `?ICity`, `?DamageUnits` and `?Produce` contain **no** boolean materialisation at all, and the members the hint named as candidates in this lane (`?IPopulationMgr`, `?GetShipCosts`, `?GetArmyCosts`) are already exact. The candidate's TryToUseFreeStuff reads `gSimMgr->fieldac_` into a `char flag` and stores it to `orders_[i]->field1a_`, whereas the target reads the byte from the order object itself (`[ecx+0x1a]`) — the reconstruction of that function is still too deep to rewrite the test as a direct boolean expression over the member without guessing its semantics.

### CalculateEat: state of the rewrite (agenda item 1)

The body rewrite was **not attempted this round** — the remaining unknown (which array element feeds which accumulator pair, and the tail's remaining `pd` writes) makes a faithful rewrite guesswork, and the member is only 54/1727 with first_difference at 2, so a wrong guess risks the whole body. What the decode now fixes with certainty (to apply in the next round):

* the frame is **one** `sub esp,0x44` … `add esp,0x44` (no nested scopes), and `lea [esp+0x48]` / `lea [esp+0x4e]` address **one local array of 4 shorts** at 0x48 — the candidate's `local_c[6]` (with its `local_c[4]/[5]` writes) is the artifact;
* the four output arrays are `pb` (arg2), `pe` (arg5), `pc` (arg3) and `pd` (arg4), with the three per-resource clamps and the **`flags` short mutated** (`flags -= pe[i]`).

Emitted frame size of the candidate's `?CalculateEat` today: **`sub esp,0x14`** (5 dwords) against the target's 17; its first difference sits at byte **2** (object) / 2 (linked) — i.e. the prologue matches up to the second instruction and everything after is layout, not logic.

## Round 16 — the four near misses closed (76 → **80 exact**)

Shipped state re-verified before any edit (76/108 exact, per-member scores identical, a==b, audit clean). Four members were attacked, one at a time, each by reading the target's remaining differing bytes and attacking the FIRST difference. All four are now **exact outside relocations**; two further members improved as a side effect of the compiler's global register allocation.

### The lever that closed them: the "short temp + single int copy" shape

The target's two warehouse members compute `taken = min(value, field230_[index])` with **one** 16-bit temp and **one** int copy, and the int copy is what reaches the 32-bit subtraction. The winning source shape (VC5 then puts the short in `DX`, the int in `EDX`/`ESI`, the index in `DI` — exactly the target's allocation):

```cpp
int taken = 0;                       // int copy lives in the target's ESI/EDX
if (value > 0) {
    short used = field230_[index];   // short temp
    if (value < used)
        used = value;                // select INTO the short …
    taken = used;                    // … and assign the int once
}
stocks_[index] = (short)(value - taken);
field230_[index] -= (short)taken;
```

Writing the select as `taken = value; else taken = used;` instead makes VC5 emit a `jmp` (it keeps both branches live) — the target has **no** `jmp` there, so the selection has to go through the 16-bit temp. Writing `taken = (unsigned short)used` adds an `and edx,0xffff`; `short result` instead of `int result` changes the widening to `movsx`. Each of these was measured and rejected.

### Per-member deltas (equal_unmasked_bytes / first_difference / differing_bytes)

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?GetFirstCostType@TCity` | 76/98 → **98/98 (exact)** | 40 → **none** | 22 → **0** | the single-exit result local must be **`short`-typed**: `short result = -1;`. With `int result` VC5 widens the material with `movsx eax,dx` (0f bf c2); the target does `mov eax,edx` (8b c2) — a plain 32-bit copy of the register that holds the 16-bit load `mov dx, word ptr [ecx+disp]`. With `short result` the assignment is a register copy and the bytes match exactly. |
| `?SetWarehouseItem@TCity` | 45/65 → **65/65 (exact)** | 4 → **none** | 20 → **0** | the shape above (int `taken` + 16-bit `used` temp). |
| `?AddWarehouseItem@TCity` | 44/65 → **65/65 (exact)** | 4 → **none** | 21 → **0** | the same shape; the target differs from `SetWarehouseItem` only in that it keeps `value` in EDX and does `field230_[i] -= taken` **before** `stocks_[i] += value - taken`. |
| `?AddToWarehouse@TCity` | 39/66 → **66/66 (exact)** | 26 → **none** | 27 → **0** | the int copy must be **inside** the `if (v > 0)` block *and* used for **both** stores: `int itake = 0; … if (v > 0) { take = field230_[i]; if (v < take) take = v; itake = take; } field230_[i] -= (short)itake; stocks_[i] += (short)(v - itake);`. That produces the target's `movsx edx,dx` at the merge (+0x24) and its `mov edx,eax` in the `v < take` branch (+0x22, a 32-bit copy whose upper half is dead because the merge overwrites EDX). Declaring the int copy outside the block moves it into a callee-saved register and costs a `push`/`pop` (measured 6/66); using the int copy for only the value subtraction leaves the merge without its `movsx` (measured 24/66). |
| `?GetMerchantMarineAverageCargoHold@TCity` | 56/94 → **87/94** | 58 → **21** | 38 → **10** | side effect: the compiler's global allocation shifted this member's code (first difference moved **forward**, 58 → 21). |
| `?CalculateEat@TCity` | 54/1727 | 2 | 1745 | unchanged |

### Prologue comparison (agenda item 2)

Every closed member's target prologue is **frameless** (no `push ebp` / `mov ebp,esp` / `sub esp`) and so is the candidate's after the change — the rewrite did not introduce a frame. `?GetFirstCostType`: target `movsx ecx,[esp+4]; or eax,-1; lea edx,[ecx+ecx*4]; lea ecx,[ecx+edx*2]; shl ecx,1` = candidate, byte for byte. `?SetWarehouseItem`/`?AddWarehouseItem`: target `mov eax,[esp+8]; push esi; xor esi,esi; push edi; mov di,[esp+0xc]` = candidate. `?AddToWarehouse`: target `push esi; mov esi,[esp+8]; push edi; add ecx,0x230; mov edi,0x1c` = candidate.

### CalculateEat decode (agenda item 3) — decode only, no body rewrite

Frame: **one** `sub esp,0x44` … `add esp,0x44` with four register pushes (`ebx, ebp, edi, esi`); the locals occupy `L+0x00..L+0x43` where `L = esp_after_sub`. The stack slots shift by 4 per push, so the "same" slot has different `[esp+X]` values in the different regions.

* **Arguments** (six stack args, `E+4 … E+0x18`): **arg1…arg4 are the four 6-short output arrays** (the prologue clears 6 shorts of each: `mov word ptr [ecx+eax],0` … with `ecx = arg1-arg2`, `edx = arg3-arg2`, `esi = arg4-arg2`); **arg5 is the 28-short result array** (`rep stosd` of 14 dwords at +0x7d) and **arg6 is the flags byte** (`mov al, byte ptr [esp+0x6c]`; `test al,1` / `test al,0x1c`).
* **The six accumulators** are the six contiguous dwords `L+0x08, L+0x0c, L+0x10, L+0x14, L+0x18, L+0x1c`. Their producers (the `flags & 1` branch, +0x09b…+0x0da) are the city's own fields: `L+0x10 ← this->+0x124`, `L+0x14 ← this->+0x11e`, `L+0x08 ← this->+0x120`, `L+0x0c ← this->+0x122`, `L+0x1c ← 0`; and `si = this->+0x126 + this->+0x128` (a sum kept in a register, not in a slot). The `flags & 0x1c` branch (+0x0e3…) adds the power_-helper's return value into `L+0x10`.
* **The three power_-receiver helpers** (this = `power_`, i.e. `ebp`): `0xfff26bba` called 6× with a constant argument (`push 0x14`, `push 0x16`, `push 0x15`, …), `0xfff2d375` called 3× and `0xfff262e1` called 3×. So the candidate's single `Helper501a90` stands in for **two** distinct target helpers plus a third — converting it to a `TGreatPower` member (round 15) was therefore right in shape but wrong in count, which is why it regressed.
* **The tail** (+0x5b9…+0x6e7): the fourth output array (arg3) receives three writes at element offsets **+2, +4, +6** (`mov word ptr [edx+2],ax` with `edx = arg3`), each of the form `max(0, X - arg1[k] - arg2[k] - arg4[k] - prev)` — the same "remaining" chain as the loop, with the sign handled by `sets`/`dec`/`and`. The final block writes **six** shorts into arg5 at byte offsets **0x22, 0x24, 0x26, 0x28, 0x2a, 0x2c** (elements 17…22): `arg5[17]=bx`, `[18]=bp`, `[19]=si`, `[20]=cx` (the sum of two accumulators), `[21]=cx` (a min against `this->+0x126`), `[22]=di` (a running difference) — these are the six per-resource outputs.

## Round 17 — CalculateEat's uncached double-call clamps (+25 bytes); short-result scope mapped (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). One member improved; **no member regressed and none closed** (80 exact, unchanged).

### Accepted: `?CalculateEat@TCity` — the target calls each clamp helper **twice**

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?CalculateEat@TCity` | 54/1727 → **79/1719** | 2 → **2** | 1673 → **1640** | the two clamp chains re-call the helper in the *taken* branch instead of reusing the first result: `if (s5 - n < 0) s5 = 0; else s5 = (short)(gp->Method500850() - n);` (and the same for `s7`). The target's shape is `call A; movsx eax,ax; sub eax,esi; jns L; xor ax,ax; jmp M; L: call A; sub eax,esi` — the **same helper called again** in the else branch (the uncached double-call form of round 13). The candidate's cached form emitted one call and a register reuse. |

Emitted frame size: still **`sub esp,0x14`** (5 dwords) against the target's `sub esp,0x44` (17) — the first difference therefore still sits at **byte 2** (the frame immediate), and every later byte differs only through the `[esp+X]` slot offsets that follow from it. The body rewrite was **not** attempted: the frame can only reach 0x44 once all 14 locals are simultaneously live, which needs the remaining producer semantics (which array element feeds which accumulator) to be written faithfully; a partial rewrite would have moved the whole body without fixing the frame.

### Decode additions (agenda item 1)

* **The three power_-receiver helpers** are now identified: `0xfff26bba` (6 calls, `this = power_` in ECX, a **pushed constant** argument 0x11…0x16 — the candidate's `Helper501a90`), `0xfff2d375` (3 calls, `this = power_`, arguments in registers) and `0xfff262e1` (3 calls, `this = power_`, arguments in registers). The last two are **two distinct methods**, not one — which is why round 15's single-member conversion regressed. All three return a **short** (`movsx eax,ax` after each call).
* **The clamp chain** (`+0x1c7…+0x250`) is: `helper(); r = result - n; if (r < 0) r = 0; else r = helper() - n;` — i.e. the value is **recomputed** in the else branch, once for the `s5`/`s7` pair (helper A) and once for the second pair (helper B).
* **Arguments** (confirmed): arg1…arg4 = the four 6-short output arrays, arg5 = the 28-short result array (`rep stosd` of 14 dwords), arg6 = the flags byte; the four output arrays are cleared 6 shorts each in the prologue.

### The `short`-result sweep (agenda item 2) — scope mapped, no new candidates

The round-16 lever only applies where the returned value is a **short** and the local was an `int`. Scanning the member list for a short return type gives **21 members, 14 of them already exact** (`?GetDeficit`, `?GetMax`, `?SetProduction`, `?GetProduction`, `?GetWarehouseItem`, `?GetCost`, `?GetShipCosts`, `?GetArmyCosts`, `?GetCivilianCosts`, `?GetFirstCostType`, `?GetNextCostType`, `?GetProductByOrder`, `?GetProduct`, `?DirectTransport`). The seven non-exact short-returning members are `?TransferWorst` (5/98), `?Produce` (66/1083), `?GetMerchantMarineDeciSpeed` (47/80), `?GetMerchantMarineAverageCargoHold` (87/94), `?PickRandomMerchantVictims` (9/275), `?GetProductCost` (16/263), `?MaxOrder` (14/218) — none of them uses an `int` result local, so the type lever does not apply to them. For the **long/int-returning** members (`?GetAvailableCost` 32/239, `?GetMaxCost` 25/147, `?SetOrderCosts` 12/121, `?DeductCost` 10/210, `?AdjustUnavailableCost` 6/153) the result local must keep the return type, so the type lever does not apply either.

### The int-copy sweep (agenda item 3) — measured, no move

`?GetMerchantMarineDeciSpeed` is the sibling of the member that improved last round. Its target swaps the accumulators relative to the candidate: `EBP` holds the **sum** (Σ w·v) and the memory slot the **count** (Σ v), with the division `idiv ecx` (the count loaded from memory), while the candidate has the count in EBP and the sum in memory. Measured and reverted: swapping the accumulation order (47 → 40 equal, first_difference 7 → 7) and swapping the declarations as well (46 equal, first_difference 7 → 31 — a forward first difference but one byte fewer). The allocation is driven by the accumulator's role in the final division, not by the declaration or accumulation order, so the swap cannot be forced from the source.

### The near misses (agenda item 4)

* `?GetMerchantMarineAverageCargoHold` (87/94): the **only** difference is the constant-1 return path — target `mov eax,1` (32-bit) vs candidate `mov ax,1` (16-bit). The target keeps the return value in a 32-bit register and lets the caller read AX; a 32-bit `int` result local merges the two epilogues instead of keeping the target's two blocks (87 → 54, reverted), and an int-typed constant expression (`count + 1 - count`) is folded back to the 16-bit form (no change).
* `?MaxOrder` (14/218): the target has **no frame** (`push ecx; push ebx; push ebp; push esi; mov esi,ecx; push edi`, `this` in ESI) while the candidate emits `sub esp,8` and spills EBP — caused by the address-taken local `short info` that is passed to `GetFirstCostType`/`GetNextCostType`. The target still passes `&info` (`lea ecx,[esp+0x12]`), but into a slot **above** its own pushed registers, so the original source must obtain that address differently (a field or a caller-provided slot) — not reproducible without the original source.
* `?GetProductCost` (16/263): the target reads its third argument from `[esp+0x10]` (the fourth stack slot) while the candidate reads `[esp+0xc]` (the third) — a parameter-layout difference that a 3-parameter signature cannot express.

## Round 18 — the named short intermediate (shared lever): GetAvailableCost 32 → **70**, GetMaxCost 25 → **29** (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). Two members improved; one member lost a single byte to the compiler's global allocation (its own source is unchanged, first_difference unmoved); no member regressed.

### The lever: a named **short** intermediate keeps the index subtraction alive

The target's last block of the cost family computes the index in two steps — `add ecx,-0x1e` (a 32-bit subtraction) then `movsx edx,cx` (narrowing to a short at the use) — and then addresses `word ptr [ecx+edx*2+4]`. The candidate folded the whole thing into the addressing mode (`word ptr [eax+edx*2-0x38]`), because VC5 strength-reduces `base + (x - c)*2` into a scaled index with a folded displacement. Naming the value as a **short** stops that folding:

```cpp
    short idx = type - 0x1e;                                        // int subtraction, narrowed at the use
    return (short)(*(short *)((char *)pop_->pool1_ + 4 + idx * 2));
```

`int idx = type - 0x1e;` does **not** work (VC5 folds it away again, no byte change); `((short *)pop_->pool1_)[idx + 2]` does not work either; an `int t = type;` copy of the parameter is worse than useless (29 → 3 equal bytes).

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?GetAvailableCost@TCity` | 32/239 → **70/239** | 0 → **3** | 207 → **169** | named `short idx = type - 0x1e;` used for both `workers_[idx]` and `kCostWeight[idx]` |
| `?GetMaxCost@TCity` | 25/147 → **29/147** | 0 → **0** | 122 → **118** | the same named short intermediate for the `pool1_` index (the target's `add ecx,-0x1e` / `movsx edx,cx` pair is now emitted, with the operands in the other register) |
| `?CalculateEat@TCity` | 79/1719 → **78/1719** | 2 → **2** | 1640 → **1641** | side effect of the compiler's global allocation; the member's own source is unchanged and its first difference did not move |

### Measured and reverted

`?GetMaxCost` with an `int` copy of the parameter (`int t = type;`) → 29 → **3** equal bytes; `?GetAvailableCost`/`?GetMaxCost` with an `int`-typed intermediate → no byte change; `?GetMerchantMarineAverageCargoHold` with an `int` result local → 87 → **54**; with the `return 1` moved before the main path → 87 → **53**; with an int-typed constant expression (`count + 1 - count`) and with `int one = 1; return (short)one;` → no change (both fold back to `mov ax,1`). The target's `mov eax,1` in that short-returning function remains the one 7-byte gap of that member.

### Double-call sweep (agenda item 2) — the sites are already uncached

Scanning every target listing for a call target that appears twice in one function gives 32 sites, but they fall into three groups: **already uncached in the candidate** — `?Produce` (`0xfff2c4d5`), `?CreateShips` (`0xfff2bec5`), `?PickRandomMerchantVictims` (`0xfff2bb05`) all use the `helper(x) == 0 || helper(x) == 1` form that round 13 validated; **false positives** — the same helper called on *different* receivers (`?GetOrderByMaterial` `0xfff2d681`, `??1TMessageEvent`, `?Eat`'s three pairs, `?DamageUnits`' two pairs, `?ICity`, `?IPopulationMgr`); and **the CalculateEat clamps** (fixed in round 17). None of the agenda's cost-family candidates (`?GetCost@TProductionOrder`, `?SetOrderCosts`, `?DeductCost`, `?AdjustUnavailableCost`, `?SetQuantity`, `?InitOrderCosts`, `?TransferWorst`, `?PredictedNeeds@TPopulationMgr`) has a repeated call target at all — the lever does not apply to them.

### `?MaxOrder` (14/218) — the pointer-parameter shape was **not** applied

The target's frameless prologue (`push ecx; push ebx; push ebp; push esi; mov esi,ecx; push edi`) and its `lea ecx,[esp+0x12]` (a slot **above** the pushed registers) point at an incoming parameter rather than a local — but the member's contract name is `?MaxOrder@TProductionOrder@@QAEFF@Z` (a short return, one short parameter). Changing the signature to the `short*` form would change the **mangled name**, the member would go MISSING in the evidence, and the whole unit would lose a member — so the signature was left alone. The candidate's `sub esp,8` + EBP spill remains, caused by the address-taken local `short info` that is passed to `GetFirstCostType`/`GetNextCostType`.

### `?GetProductCost` (16/263) — the argument slot

The target reads its third argument from `[esp+0x10]` (the fourth stack slot) and the candidate from `[esp+0xc]`; with three `short` parameters (`QAEFFFF@Z` = short return + three shorts) the fourth slot cannot be expressed, and the target's own `[esp+0x12]`-style slots show the original code used stack slots beyond the declared parameters. Not reproducible from the declared signature.

### CalculateEat frame (agenda item 1) — unchanged, and why

The emitted frame is still **`sub esp,0x14`** (5 dwords) against the target's `sub esp,0x44` (17); the first difference still sits at **byte 2** (the frame immediate). The body rewrite was **not** attempted: the frame size is only worth paying for together with the full body (the six accumulator producers, the three clamps, the mutated `flags` and the tail), and a skeleton-only rewrite would have rewritten the whole body while the frame stayed wrong — lowering the equal-byte count of a member that is currently at 78/1719. The frame remains the scoreboard for the next round: the rewrite has to land the 14 live locals **and** their producers in one go.

## Round 19 — named-short sweep continued: DeductCost 10 → **39**, AdjustUnavailableCost 6 → **10** (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). Two members improved; no member regressed and none closed.

### Accepted

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?DeductCost@TCity` | 10/210 → **39/210** | 0 → **1** | 200 → **171** | the round-18 named **short** intermediate: `short idx = type - 0x1e;` used for the four `pool1_`/`pool2_` accesses. The index is used four times, so VC5 keeps it in a register and the target's two-step form (`add`/`movsx`) appears; with `int idx` it was folded into the addressing mode. The function's first block now matches the target **byte for byte** (`movsx eax,bx; lea eax,[ecx+eax*2+0xfc]; mov cx,[esp+0x18]; sub word ptr [eax],cx; pop×4; ret 8`). |
| `?AdjustUnavailableCost@TCity` | 6/153 → **10/153** | 0 → **1** | 147 → **143** | side effect of the DeductCost change (the compiler's global allocation); its own source already carried the named short index. |

### Measured and reverted

* `?DeductCost` with an `int t = type;` copy of the parameter → 10 → **5** equal bytes.
* `?GetProductCost` with a named **short** index (`short idx` used six times) → 16 → **3** equal bytes; the int form is the shipped one.
* `?TransferWorst` with the loop condition swapped (`count > 0 && i2 < 4`) → 5 → **4**.
* `?GetCost@TProductionOrder` with a named short cost value, with an explicit `long qty` temporary, and with the short-array index form → **no byte change** in all three (the difference there is the *scheduling* of two independent loads — the target loads the table value into `si` before `field8_`, the candidate the other way round — and VC5 did not follow my spellings).
* `?GetMaxCost`/`?GetAvailableCost` with an `int` copy of the type parameter → 29 → **3** (round 18) — reverted; the shipped form keeps the parameter as a `short`.

### The frame rule, applied to `?CalculateEat` — still open

Refinement received this round: declaring locals does **not** create frame slots; only **spilled** or **address-taken** values do. The candidate's `?CalculateEat` frame is still **`sub esp,0x14`** (5 slots) against the target's `sub esp,0x44` (17), and its first difference therefore still sits at **byte 2** (the frame immediate) — the member stands at 78/1719 with that first difference unmoved. The decoded inventory explains the gap: the target's six accumulators at `L+0x08..0x1c` are **contiguous** (they map to `stocks_[18], stocks_[19], stocks_[20], stocks_[17], stocks_[21]+stocks_[22], 0` — the city fields `+0x120, +0x122, +0x124, +0x11e` plus the `+0x126 + +0x128` sum), i.e. in the original they were one **address-taken array** (6 dwords = 24 bytes of frame) and not six registers. Realising them as `int acc[6]` would add 24 bytes to the frame (0x14 → ~0x2c) and still leave ~6 slots short (the clamp-chain temps at `L+0x34..0x44` and the 4-short array at `L+0x48`), so the rewrite has to land the whole body — the body was **not** rewritten this round for the same reason as round 18.

### The `CStr255` lever does not apply to this unit

The trivial-default-constructor lever was checked: UCity never **default-constructs** a `CStr255` — the only constructions are `CStr255 str1(gNullChars)` (the `const char*` constructor) and `CStr255 text` by value in `?TMessageEvent::SetHeadline` (the copy constructor, which the target also keeps out-of-line) — so changing the stand-in's default constructor cannot move any member of this unit. `decls.h` was left untouched.

### The statement-order lever

Applied to `?TransferWorst`'s loop condition (`i2 < 4 && count > 0` → `count > 0 && i2 < 4`, so that the count is tested before the other pointer is loaded): 5 → **4** equal bytes — reverted. The target's `mov dx, word ptr [esp+8]` (a 16-bit load of the count) against the candidate's `mov edx, dword ptr [esp+4]` (a 32-bit load of the other pointer) is a register-role difference, not an ordering one.

## Round 20 — the CalculateEat frame ladder (0x14 → 0x2c → **0x38**) and a SetQuantity branch-layout fix (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). Two members improved; no member regressed.

### `?CalculateEat` — the frame moved for the first time

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?CalculateEat@TCity` | 78/1719 → **82/1715** | 2 → **2** | 1641 → **1633** | the six accumulators realised as **one address-taken array** `int acc[6]` in the target's slot order (`acc[0..5]` = `stocks_[18], stocks_[19], stocks_[20], stocks_[17], stocks_[21]+stocks_[22], 0`, i.e. the city fields `+0x120, +0x122, +0x124, +0x11e` plus the `+0x126 + +0x128` sum), with the assignment order the target's listing shows (`acc[2], acc[4], acc[3], acc[0], acc[5], acc[1]`); and the clamp-chain temporaries as a **second address-taken group** `int tmp[6]` **nested** inside the acc array's live range and **live across the loop's helper call**. |

**Frame ladder** (each step a separate build): `sub esp,0x14` → `0x2c` (the acc array alone, +24 bytes = exactly its 6 slots) → **`0x38`** (the nested clamp group) — the target is `0x44` (17 slots), so **3 slots are still missing**. A third step (`tmp[9]` with three more overlapping temporaries) did **not** move the frame (still 0x38) and dropped the score to 72/1719 → reverted.

The decisive rule found this round: an `int tmp[N]` array is **scalarised away** by VC5 unless its elements are live **across a call** — the clamp group only reached the frame because the loop body contains a helper call while the clamp values are still live. That is exactly the target's structure (the clamp chain at `L+0x34..L+0x44` is live across the per-resource loop's helper calls). The remaining 3 slots must come from the faithful per-resource loop (the three clamps `pb`/`pe`/`pc` with the double-call helper shape, the mutated `flags`, the running "available"). The ladder and the exact source are saved under `prepared/round20-frame-acc-array/` for the next round.

### `?SetQuantity` — statement/branch layout

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?SetQuantity@TProductionOrder` | 23/147 → **24/147** | 14 → **14** | 124 → **123** | the target jumps from the `field18_ == -1` test straight to the **shared end block** (`je 0x9f` → `mov word ptr [esi+8],bx; mov al,1; ret`), while the candidate inlined an early `return 1` at +0x16. Restructuring the source to a shared `done:` label (with the declarations hoisted so the `goto` does not skip an initialisation) reproduces the target's layout. |

### Measured and reverted

* `?GetAvailableCost` with the agenda's dword-load/16-bit-compare recipe (`int t = type;` + `(short)t` comparisons) → 70 → **62** (first_difference 3 → 0, i.e. a regression).
* `?DeductCost` with the same recipe → 39 → **6**.
* `?GetMaxCost` with an `int t = type;` copy → 29 → **3** (round 19).
* `?GetOrderByMaterial` with named short differences (`d1`, `d2`) → 16 → **14**; the frame stayed 0xc.
* `?GetCost@TProductionOrder` with a named short cost, an explicit `long qty`, or the two loads in either order → **no byte change** in all three.
* `?TransferWorst` with the loop condition swapped → 5 → **4**.
* The `CStr255` trivial-default-constructor lever does not apply to this unit: UCity never **default-constructs** a `CStr255` (only `CStr255 str1(gNullChars)` and the by-value copy in `?TMessageEvent::SetHeadline`, which the target also keeps out-of-line) — `decls.h` was left untouched.

## Round 21 — the uncached double call extended to the inner loop (PickRandomMerchantVictims 9 → **15**); CalculateEat frame analysis (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). One member improved; no member regressed.

### Accepted

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?PickRandomMerchantVictims@TCity` | 9/275 → **15/271** | 0 → **0** | 266 → **256** | the **inner** loop's type test now uses the uncached double-call form as well: `if (!(Helper5993e0(i56) == 0 || Helper5993e0(i56) == 1))` — the same helper in both branches of the `||`, which VC5 cannot CSE. The outer loop already had that form since round 13. |

### The call-count check (agenda item 5) — where the reconstructions call the wrong helpers

Comparing the number of `call` instructions in the target against the candidate for every non-exact member gives a precise map of the missing/extra call sites:

| member | target calls | candidate calls | reading |
|---|---|---|---|
| `?CalculateEat` | 15 | **34** | the reconstruction calls the helpers far too often — the target's 15 are `0xfff26bba`×6 (the `Helper501a90` constants), `0xfff2d375`×3 and `0xfff262e1`×3 (two distinct power_-methods), plus 3 others |
| `?Produce` | 26 | 28 | two extra call sites |
| `?DamageUnits` | 22 | 20 | two missing |
| `?PickRandomMerchantVictims` | 9 | 7 → **8** | the count moved with this round's change; the target's helper `0xfff2a7a0` is called **3×** with the pair at +0xbe/+0xce 0x10 apart — the same uncached double-call shape (`call; cmp ax,[esp+0x18]; jle; call` again), and the helper takes the **loop index** (ESI), i.e. it is the candidate's `Helper5993b0(i56)`, not `Helper6825c0` |
| `?AddTransportedItems@TCity@@UAEXXZ` | 3 | 2 | one missing (the uncached form there is a recorded wall from round 14) |
| `?Eat` | 18 | 19 | one extra |
| `?StartCityPhase` | 14 | 13 | one missing |

The `?PickRandomMerchantVictims` finding is the actionable one: the target's inner-loop test is `if (Helper5993b0(i56) > count)` with the helper **called again inside the branch** — the candidate reconstructs that site as `if (victimsLeft < maxCount)` with a separate `Helper6825c0() % count`, so the semantics there still differ.

### CalculateEat frame — the ladder did not advance, and the reason is now clear

| step | frame | score | first diff |
|---|---|---|---|
| round-20 shipped | `sub esp,0x38` | 82/1715 | 2 |
| + three **call-derived** values (`s5`, `s7`, `sum`) live into the loop | `0x2c` ✗ | 75/1715 ✗ | 2 |
| + three **derived** clamp values (`pbv`, `pev`, `pcv`) live across the loop's call | `0x2c` ✗ | 75/1715 ✗ | 2 |

Both attempts made the frame **smaller** (0x38 → 0x2c): adding values to the loop's condition let VC5 rematerialise the `tmp[]` group's values, so the whole group lost its six slots and only the `acc[]` array survived (its values come from the helper calls and cannot be rematerialised). **Conclusion for the next round: only values that come out of a CALL survive in the frame** — the target's clamp-chain slots (`L+0x34..L+0x44`) therefore hold the results of the target's three power_-helper calls, and the faithful body must keep those results live into the per-resource loop. The ladder and the sources are in `prepared/round20-frame-acc-array/`.

### The shared-end-block sweep (agenda item 2) — surveyed, nothing to apply

Scanning every non-exact target for a far forward conditional jump (the shared-end shape) gives: `?TransferWorst` (`jle 0x53` = END), `?PickRandomMerchantVictims` (`jle 0x118`, `jge 0x125` = END), `?GetAvailableCost` (`jl/jg 0xf4` = END), `?DeductCost` (`jl/jg 0xcf` = END), `?Produce` (four END jumps), `?TryToUseFreeStuff`, `?DamageUnits`, `?MaxOrder` (`je 0xeb` = END), `?SetQuantity` (already converted ✓). The three that already had the shape converted are `?GetAvailableCost`, `?DeductCost` and `?SetQuantity`; the remaining ones keep their early-outs inside the loop bodies, where a shared end would not apply.

### Measured and reverted

* `?CalculateEat` with three derived clamp values live across the loop's call → 82 → **75** (frame 0x38 → 0x2c).
* `?CalculateEat` with three call-derived values (`s5`, `s7`, `sum`) live into the loop → 82 → **75** (frame 0x38 → 0x2c).
* The dword-load/16-bit-compare recipe was **not** re-tried (recorded as a wall).

## Round 22 — the call-count map applied: PickRandomMerchantVictims 15 → **19** (and the map corrected)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). One member improved; no member regressed.

### Accepted

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?PickRandomMerchantVictims@TCity` | 15/271 → **19/267** | 0 → **0** | 256 → **248** | the round-21 call-count map paid off: the target calls the **index-taking** helper `0xfff2a7a0` **three** times (the pair at +0xbe/+0xce is 0x10 apart — `call; cmp ax,[esp+0x18]; jle; call` again, i.e. the same uncached shape as the outer loop), and the candidate's inner test was a cached `short maxCount = Helper5993b0(i56);` — it is now the uncached double call `if (Helper5993b0(i56) > count) { short maxCount = Helper5993b0(i56); … }`. The **call count now matches the target exactly (9 = 9)**. |

### The call-count map, corrected

The round-21 map compared the call counts over a 1715-byte window; for `?CalculateEat` that window contains the **following functions** in the object, so the count was inflated. Counting only the real function:

| member | target calls | candidate calls (real function) | reading |
|---|---|---|---|
| `?CalculateEat` | 15 | **16** | the target's 15 = `0xfff26bba`×6 (the `Helper501a90` constants) + `0xfff2d375`×3 + `0xfff262e1`×3 (**two distinct power_-methods**; the candidate uses one method for all six) + 3 others; the candidate's extra call is the frame probe (see below) |
| `?PickRandomMerchantVictims` | 9 | 8 → **9 ✓** | closed by this round's change |
| `?DamageUnits` | 22 | 20 | the target calls the helper `0x1a6490` **four** times — twice per half of the function, i.e. once in each of the two branches (`bp > 0` at +0xb4 and `bx > 0` at +0xd1); the candidate merged the two branches into one check, so the random helper is called once per half |
| `?StartCityPhase` | 14 | 13 | the target's `0xfff30cf1`×2 at +0x26a/+0x27a is the same uncached pair (`mov ecx,[esi]; push 0; call …; cmp; jl; mov ecx,[esi]; push 0; call …`) over an entry of the `+0x134` table — no such call site exists in the candidate's reconstruction |
| `?AddTransportedItems@TCity@@UAEXXZ` | 3 | 2 | the target calls `0xfff296e2` three times (+0x18 compare, +0x2e the else branch, +0x40 the `stocks_` update) — the uncached re-call is the wall recorded in round 14 (re-confirmed below) |
| `?Eat` | 18 | 19 | one extra call to remove |
| `?Produce` | 26 | 28 | two extra calls to remove |

### CalculateEat frame — ladder unchanged (0x38), and the target's three missing slots are identified

| step | frame | score | first diff |
|---|---|---|---|
| round-20/21 shipped | `sub esp,0x38` (14 slots) | 82/1715 | 2 |
| + three **derived** clamp values live across the loop's call | `0x2c` ✗ | 75/1715 ✗ | 2 |
| + three **call-derived** values (`s5`, `s7`, `sum`) live into the loop | `0x2c` ✗ | 75/1715 ✗ | 2 |

Both attempts shrank the frame: adding values to the loop's condition let VC5 rematerialise the `tmp[]` group, whose six slots then disappeared (only the `acc[]` array survived, because its values come out of the helper calls). **So the target's three remaining slots (`L+0x34..L+0x44`) must hold the results of the target's three power_-helper calls, live into the per-resource loop** — the reconstruction's clamp chain computes its values *before* the loop and they die there. The faithful body has to keep `0xfff2d375`'s and `0xfff262e1`'s results alive across the loop, which is also what would replace the frame probe (the one extra call). Ladder and sources: `prepared/round20-frame-acc-array/`.

### Measured and reverted

* `?AddTransportedItems@TCity@@UAEXXZ` with the else branch re-calling the helper → 18 → **4** (first_difference 10 → 0).
* `?AddTransportedItems@TCity@@UAEXXZ` with the same call in **both** branches (`if (have < power_->Helper508a10(i51)) … else moved = power_->Helper508a10(i51);`) → 18 → **4**.
* `?AddTransportedItems@TCity@@UAEXXZ` with only the statement order changed (`have` read before the call) → 18 → **6**.
  → the uncached form is a confirmed wall for this member; the target's three calls sit in a structure the candidate does not have (the target reads `field230_` through one base pointer and derives `stocks_` at `-0x134`, the candidate does the reverse).

## Round 23 — DamageUnits' branches un-merged (call count 22 = 22) and the CalculateEat frame reaches **0x44 = the target's** (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). One member improved; no member regressed.

### Accepted

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?DamageUnits@TCity` | 39/409 → **41/402** | 6 → **6** | 370 → **361** | the two damage branches are **un-merged**: the random helper is now called once **per branch** (`if (a > 0) { if (Helper6825c0() % denom < total) {…} } else if (b > 0) { if (Helper6825c0() % denom < total) {…} }`, and the same for the `c`/`d` pair), which is the target's structure (`fld const; fmul const; call helper; add [esi+0x34],ax; dec …` in **each** branch). The **call count now matches the target exactly (22 = 22)**. |

### CalculateEat — the frame ladder reached the target's `sub esp,0x44` (17 slots)

| step | frame | score | first diff |
|---|---|---|---|
| round-20/21/22 shipped | `sub esp,0x38` (14 slots) | 82/1715 | 2 |
| + three **derived** clamp values live across the loop's call | `0x2c` ✗ | 75/1715 ✗ | 2 |
| + three **call-derived** values in the loop's **condition** | `0x2c` ✗ | 75/1715 ✗ | 2 |
| + the three power_-helper **results** (`s5`, `s7`, `sum`) kept alive **across the per-resource loop** by *using* them there (the loop now writes the three output arrays with them) | **`0x44` ✓** | 80/1715 | **7** ✓ |

**The frame now matches the target exactly** (`sub esp,0x44` = 17 slots) and the member's first difference moves **forward** from byte 2 (the frame immediate) to byte 7. The three values that survive are the ones that come **out of a call** (`s5`, `s7`, `sum` — the two clamp results and their sum); values VC5 can rematerialise (the `tmp[]` group derived from the accumulators) vanish from the frame again, which is why the two earlier attempts shrank it.

Per the standing rule the shipped state stays the **best-scoring** one (82/1715, frame 0x38); the 0x44-frame variant (80/1715, first difference 7) is saved as a **prepared patch** with its source and notes in `prepared/round23-frame-0x44/` — the next round can align the body from byte 7 onwards instead of fighting the frame.

### The call-count map after this round (real function only)

| member | target calls | candidate calls | state |
|---|---|---|---|
| `?DamageUnits` | 22 | **22 ✓** | closed |
| `?PickRandomMerchantVictims` | 9 | **9 ✓** | closed (round 22) |
| `?CalculateEat` | 15 | 16 | the extra call is the frame probe; the faithful body would replace it with the loop's own helper calls |
| `?StartCityPhase` | 14 | 13 | the target's `0xfff30cf1`×2 at +0x26a/+0x27a is an uncached pair over an entry of the `+0x134` table (`lea esi,[ebx+0x134] … mov ecx,[esi]; push 0; call …; cmp; jl; mov ecx,[esi]; push 0; call …`), followed by `call 0xfff2cc50` with the result — no corresponding call site exists in the candidate's reconstruction of that loop |
| `?AddTransportedItems@TCity@@UAEXXZ` | 3 | 2 | the uncached form stays a wall (re-confirmed: the else-branch re-call → 18→4, the same call in both branches → 18→4, the statement order alone → 18→6) |
| `?Eat` | 18 | 19 | one extra call to remove (not attempted this round) |
| `?Produce` | 26 | 28 | two extra calls to remove (not attempted this round) |

## Round 24 — the CalculateEat body alignment (the frame survives only through the loop's condition) (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). **No member changed this round**: every experiment was measured and reverted, the source on disk was restored to the shipped state, and the end-of-round integrity check passed. The round's value is the set of measured facts about the 0x44 frame and the byte alignment from byte 7.

### The CalculateEat 0x44 variant — what survives a rewrite, and what does not

Starting from `prepared/round23-frame-0x44/` (frame `sub esp,0x44`, 80/1715, first difference 7) the faithful per-resource loop was transcribed — the three clamps `pb[i] = min(available, local_c[i])` with `available -= pb[i]`, `pe[i] = min(flags, local_c[i]-pb[i])` with **`flags -= pe[i]`**, `pc[i] = min(acc3, local_c[i]-pe[i]-pb[i])`, the loop advancing on `available == 0 && flags == 0 && acc3 == 0`:

| variant | frame | score | first diff |
|---|---|---|---|
| prepared 0x44 variant (the three call results used by the loop's writes) | `0x44` | 80/1715 | 7 |
| faithful loop, probe removed (the target's call count 15 ✓) | `0x2c` ✗ | 66/1715 ✗ | 2 |
| faithful loop, probe kept | `0x2c` ✗ | 71/1715 ✗ | 2 |
| faithful loop + the original condition | `0x2c` ✗ | 62/1715 ✗ | 2 |

**Rule refined:** the frame's slots are held by whatever is live across the loop's call, and only the values the loop's **condition** uses can be held that way. Introducing the clamps' own running values (`available`, `fl`, `acc3`) makes VC5 keep *those* instead of the `tmp[]` group — and with no call inside the loop nothing is held at all (frame 0x2c). The 0x44 frame therefore needs the clamps' values to *be* the condition's values (as in the target), and the clamp chain's results to reach that condition without a helper call inside the loop.

**Byte alignment from byte 7** (the target's prologue vs the variant's): the target keeps `this` in EBX and power_ in EBP (`push ebx; push ebp; mov [esp+0xc],ebx; mov ebp,[ebx+0xf8]; test ebp,ebp; mov [esp+0x30],ebp`) and returns 1 **inline** for the null-power_ case; the variant pushes ebx/esi/edi, stores `this` and power_ into different slots and jumps far for the early return. Next: drop the `TGreatPower *gp = power_;` alias and make the early return inline.

### Measured and reverted

* `?StartCityPhase` with the uncached `SetQuantity` pair (the target's `0xfff30cf1`×2 at +0x26a/+0x27a) — the **call count matched the target exactly (14 = 14)** but the member regressed: 81/673 → **70/669**, first_difference 20 → **2** (backward) → reverted. The pair is the right *shape* but the surrounding loop body is still wrong (the target reads a parallel array and compares it with the helper's result, the candidate reads `o->field8_`).
* `?CalculateEat` — the four variants in the table above (all reverted; the prepared 0x44 patch keeps its numbers).

### End-of-round integrity check

After the last restore, the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj`: the two objects differ **only in bytes 4–5 (the COFF timestamp)** — the source on disk still compiles to the canonical build-a object ✓. The member set is byte-identical to the shipped build (80 exact, 0 missing), so no rebuild and no evidence regeneration were needed this round.

## Round 25 — SetOrderCosts' bool mask (12 → **14**); the CalculateEat frame rules re-measured (80 exact)

Shipped state re-verified before any edit (80/108 exact, per-member scores identical, a==b, audit clean). One member improved; no member regressed.

### Accepted

| member | equal bytes | first_difference | differing_bytes | change |
|---|---|---|---|---|
| `?SetOrderCosts@TCity` | 12/121 → **14/121** | 2 → **2** | 109 → **107** | the mode mask is a **bool**, not a negated bool: `start = gFirstShipOrder & (mode - 1 == 0);` (was `& -(mode - 1 == 0)`). The target computes the mask as `dec dx; neg dx; sbb edx,edx; not edx; and edx,eax` — the `not` shows the mask is **0/1** ✓; the candidate was folding the negated form (0/−1). The residual is the register roles: the target keeps the mode in **DX** and the value in EAX, the candidate keeps the mode in AX and the value in EDX. |

### CalculateEat — the four changes, measured on top of the prepared 0x44 variant

| change | frame | score | first diff |
|---|---|---|---|
| prepared 0x44 variant (round 23) | `0x44` | 80/1715 | 7 |
| (b) drop the `TGreatPower *gp = power_;` alias (so power_ can live in EBP) | `0x28` ✗ | 68/1715 ✗ | 2 |
| (a) faithful per-resource loop, probe removed → **call count 15 = the target's** | `0x2c` ✗ | 66/1715 ✗ | 2 |
| (a)+(d) with the probe kept | `0x2c` ✗ | 71/1715 ✗ | 2 |
| (a) + the original condition as well | `0x2c` ✗ | 62/1715 ✗ | 2 |

**The alias is load-bearing for the frame**: the target's prologue (`push ebx; push ebp; mov [esp+0xc],ebx; mov ebp,[ebx+0xf8]; test ebp,ebp; mov [esp+0x30],ebp`) keeps `this` in EBX and power_ in EBP, and the power_ copy is spilled into the frame (slot L+0x30) ✓ — exactly what the candidate's `gp` local does ✓ (without it the frame collapses to 0x28 ✓). So (b) is wrong for the frame even though the target's shape looks like it.

And the refined frame rule holds again: the clamps' own running values (`available`, the mutated `flags`, `acc3`) displace the `tmp[]` group from the frame (0x44 → 0x2c) — the slots are held by whatever the loop's **condition** uses, and the faithful loop's condition (`available == 0 && flags == 0 && acc3 == 0`) does not mention the `tmp[]` group at all. The next variant to try is a loop whose condition uses the clamps' values **and** whose body keeps the `tmp[]` group's values live across the same call.

### Measured and reverted

* `?StartCityPhase` with the uncached `SetQuantity` pair — the call count matches (14 = 14) but the member regressed 81/673 → **70/669** (first difference 20 → 2, backward) → reverted. The pair is the right shape; the surrounding loop body is still wrong (the target reads a **parallel array** and compares it with the helper's result, the candidate reads `o->field8_`).
* `?GetOrderByMaterial` with the first difference named (`int d1`) and computed **before** the second `MaxOrder` call (the target keeps it in a frame slot, live across that call) → 16/180, unchanged (the frame stayed 0xc, the target's is 0x10) → reverted.
* `?SetHeadline` changed to a by-reference parameter (to drop the copy-constructor call that ?Eat makes) → **not attempted**: `?SetHeadline@TMessageEvent@@QAEXVCStr255@@@Z` is itself a member of this unit, so changing the signature would change the symbol and the member would go MISSING.
* `?CalculateEat` — the four variants above (all reverted; the prepared 0x44 patch keeps its numbers).

### End-of-round integrity check

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker `/tmp/opencode/hunt_drift.py` reports **"ucity UCity.obj OK"** ✓ (the objects differ only in the COFF timestamp, bytes 4–7). Because the source changed this round, the canonical a/b were rebuilt and the evidence regenerated ✓.

## Round 26 — the short-pointer values and the short counter: GetAvailableCost 70 → **106**, InitOrderCosts 3 → **20** (object total 6372 → **6425**)

Shipped state re-verified before any edit (80/108 exact, object total 6372, a==b, audit clean). Two members improved; no member regressed.

**Measurement note (important):** the harness compares each member's *target-length* window against the object bytes *from that member's symbol*, so a member's row can move because a **neighbouring** function changed size. The reliable signal is the **object total** (the sum of equal unmasked bytes over the whole object). Every accept/reject below was decided on the object total, and the earlier rounds' rows were re-checked the same way:

| state | object total | compared |
|---|---|---|
| round-21 source (before the PickRandomMerchantVictims inner double call) | 6364 | 14601 |
| round-22 shipped (with it) | **6372** | 14590 |
| round-24 source (before the SetOrderCosts bool mask) | 6370 | 14590 |
| round-25 shipped (with it) | **6372** | 14590 |
| round-26 (this round) | **6425** | 14598 |

→ the round-22 and round-25 rows were **real** gains, not window effects ✓.

### Accepted

| member | equal bytes | first_difference | differing_bytes | object total | change |
|---|---|---|---|---|---|
| `?GetAvailableCost@TCity` | 70/239 → **106/243** | 3 → **3** | 169 → **137** | 6372 → **6425** | the weight table is read through a **short pointer**: `const short *vals = (const short *)((char *)pop_->pool2_ + 4); sum += kCostWeight[i68] * vals[i68];` — the target's loop is a 16-bit multiply (`imul si, word ptr [eax]`) with the value pointer advancing by 2, while the candidate's byte-pointer arithmetic (`(short)((char *)...) [i68 * 2]`) made VC5 load the value as a **byte** (`movsx edi, byte ptr [edx]`) and sign-extend twice. |
| `?InitOrderCosts@TCity` | 3/93 → **20/97** | 0 → **2** | 90 → **77** | (included above) | the table-walk counter is a **short** (`short i60 = 0; … field268_[i60] = i60;`): the target compares the 16-bit counter with 31 (`cmp dx, 0x1f`) while the candidate strength-reduced the walk and compared the *pointer* with the end address (`cmp eax, 0x2aa`). The counter's width decides which induction variable survives. |
| `?SetOrderCosts@TCity` | 14/121 (held) | 2 | 127 | — | round 25's bool mask ✓ |
| `?DamageUnits@TCity` | 41/402 (held) | 6 | 457 | — | round 23's branch un-merge ✓ |

### Measured and reverted (object total checked each time)

* `?GetMaxCost` with the same short-pointer values as its sibling → per-member 29 → 17 ✗ (the same edit that gained **+36** on `?GetAvailableCost` costs bytes here, because that member uses per-block returns and the local is allocated differently) → reverted.
* `?GetProductCost` with a `short idx` table-walk counter → 16 → 3 ✗ → reverted (the counter's width is right for `?InitOrderCosts` and wrong here).
* `?Eat` with the `SetHeadline` call site passing a temporary (to drop the copy constructor) → 116 → 115 ✗ and the call count stayed 19 ✗ → reverted. `?SetHeadline@TMessageEvent@@QAEXVCStr255@@@Z` is itself a member of this unit, so its signature cannot change either.
* `?StartCityPhase` with the uncached `MaxOrder(0)` pair in the **i45** loop (the target's pair belongs there, not in the i44 loop: `0xfff30cf1` = `MaxOrder(0)` and `0xfff2cc50` = `SetQuantity`) → the **call count now matches (14 = 14)** but the member drops 81 → 72 ✗ → reverted: the pair is the right shape, but the surrounding loop still differs (the target reads a **parallel array** and compares it with the helper's result).
* `?CalculateEat` — the next variant (the clamps' values in the condition, the `tmp[]` group kept live in the body) → frame **0x30** (up from 0x2c but short of the target's 0x44) and 66/1715 ✗ → reverted; the prepared 0x44 variant keeps its numbers.

### End-of-round integrity check

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓. The source changed this round, so the canonical a/b were rebuilt and the evidence regenerated ✓.

## Round 27 — the short counter on `?ICity`'s table walk (object total 6425 → **6434**); the object total as the judge (80 exact)

Shipped state re-verified before any edit (80/108 exact, object total 6425, a==b, audit clean). One member improved; no member regressed.

**Measurement discipline:** every candidate was judged on the **object total** (the sum of equal unmasked bytes over the whole object) *and* on the member's own disassembly, because a member's row can move when a **neighbour** changes size. This round produced a textbook case: the same edit written two ways moved a neighbour's row by −31 without changing that neighbour's body — the total caught it.

### Accepted

| member | equal bytes | first_difference | differing_bytes | object total | change |
|---|---|---|---|---|---|
| `?ICity@TCity` | 70/647 → **79/651** | 51 → **58** | 577 → **572** | 6425 → **6434** | the 31-entry table walk uses a **short counter** — `for (short i5 = 0; i5 < 31; i5++) { if (gTaskInfo[i5].field0 != -1) field268_[i5] = (short)i5; }` — the target compares a 16-bit counter with the limit (`cmp dx, 0x1f`), the candidate strength-reduced the walk and compared the pointer with the end address. Keeping the `(short)i5` cast makes the body **size-neutral**, so no neighbour's window shifted. |

### The same edit written the other way — rejected by the object total

Dropping the cast (`field268_[i5] = i5;`) gives the same `?ICity` row (+9) but moves `?GetMerchantMarineAverageCargoHold` from 87/94 to 56/94 — a **window effect** (that member's body did not change; the shorter/longer neighbouring body shifted the bytes in its target-length window). The object total fell **6425 → 6403**, so the variant was **rejected** and the cast-keeping form shipped.

### Sweeps

| sweep | result |
|---|---|
| short-pointer table reading | exhausted: only `?GetMaxCost` still has the byte-subscript form (`(short)((char *)pop_->pool2_ + 4)[i69 * 2]`) and the typed-pointer form **lost** there (29 → 17, round 26) → left alone; every other byte-pointer site in the unit is a byte-level serialisation swap or an already-exact member |
| counter-width (16-bit loop counter) | two table walks exist — `?InitOrderCosts` (round 26, **+17**) and `?ICity` (this round, **+9**); `?GetProductCost` (16 → 3 ✗), `?PredictedNeeds@TCity` (65 → 64, total −1 ✗), `?GetOrderByMaterial` (no change), `?AddTransportedItems` (no change) → the lever applies **only** to the two table walks |
| bool mask | exhausted (a scan for the `not`/`sbb`+`and` shape finds it only in `?SetOrderCosts` ✓) |
| `?Eat` copy-constructor call site | dead end: passing a temporary regressed (116 → 115) and the call count stayed 19; `?SetHeadline@TMessageEvent@@QAEXVCStr255@@@Z` is itself a member, so its signature cannot change |
| `?StartCityPhase` | the uncached `MaxOrder(0)`/`SetQuantity` pair in the **i45** loop gives the target's call count (14 = 14 ✓) but the member drops 81 → 72 ✗ → reverted; the pair is the right shape, the loop body is still wrong (the target reads a **parallel array** and compares it with the helper's result) |
| `?CalculateEat` | the prepared 0x44 variant remains the best structural position (frame `0x44` = the target's, first difference 7); the last body variant reached frame 0x30 and 66/1715 ✗ → reverted |

### End-of-round integrity check

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓. The source changed this round, so the canonical a/b were rebuilt and the evidence regenerated ✓.

## Round 28 — the instruction-stream diagnostic closes `?InitOrderCosts` (80 → **81 exact**, object total 6434 → **6511**)

Shipped state re-verified before any edit (80/108 exact, object total 6434, a==b, audit clean). One member closed; no member regressed.

### The instrument: instruction STREAMS, not bytes

`/tmp/opencode/probe_ucty_streams.py <object> <member…>` walks the target's disassembly (from the pinned image) and the candidate's (from the object symbol, stripped of its trailing 0xCC padding) side by side, normalising call displacements and absolute addresses, and reports both instruction counts, the first real divergence, and how many instructions stay identical at the same index afterwards. It is immune to relocation noise and to the measurement window effect ✓.

| member | target ins | candidate ins | Δ | first divergence | identical afterwards |
|---|---|---|---|---|---|
| `?InitOrderCosts` | 41 | 50 (41 code + 9 padding) | +9 | **#2** — the target zeroes the counter in EDX **before** the fill, the candidate after it | 14/39 → **after the fix: the streams align** |
| `?GetAvailableCost` | 97 | 98 | +1 | #3 — the target loads the type into **ESI** (16-bit compares) before the last push, the candidate into EDI (32-bit compares) | 22/94 |
| `?Eat` | 276 | 277 | +1 | #1 | 25/275 |
| `?DeductCost` | 73 | 71 | −2 | #1 | 20/70 |
| `?ICity` | 210 | 208 | −2 | #2 — the target's SEH frame pushes a **real handler** (`push 0x6d6064`), the candidate pushes 0 | 21/206 |
| `?CalculateEat` | **556** | **251** | **−305** | #0 — the reconstruction is less than half the target's body | 5/251 |

### Accepted

| member | equal bytes | first_difference | differing_bytes | object total | change |
|---|---|---|---|---|---|
| `?InitOrderCosts@TCity` | 20/97 → **97/97 (exact)** | 2 → **none** | 77 → **0** | 6434 → **6511** | the table-walk counter is initialised **before** the 45-entry fill: `short i60 = 0;` first, then the fill loop, then the walk. The target zeroes EDX at instruction #2 — before `rep stosd` — so the counter has to survive the fill and VC5 keeps it in EDX; the candidate zeroed it afterwards, so it was clobbered by the fill, landed in EAX and the whole loop was nine instructions longer. A statement-order swap, not a type change ✓ |

### Measured and reverted

* `?GetMerchantMarineAverageCargoHold` — the streams agree for the first **44** instructions and diverge only at the constant `mov ax,1` (candidate) against `mov eax,1` (target): the value's **provenance**. Writing the 1 as an int-typed bool expression (`return (short)(count == 0);`) folded back to the 16-bit form → no byte change → reverted. The 7-byte gap stands.
* `?ICity` with the short table-walk counter: the member's row rose 70 → 79, but dropping the `(short)i5` cast made the body non-size-neutral and moved the **neighbour** `?GetMerchantMarineAverageCargoHold` from 87/94 to 56/94 — a pure window effect — and the object total fell **6425 → 6403**; the **cast-keeping** form is size-neutral, leaves the neighbour alone and the total rose **6425 → 6434** ✓ (shipped in round 27).
* `?GetOrderByMaterial` with a short counter → no change; `?PredictedNeeds@TCity` with a short counter → 65 → 64, total −1 ✗; `?AddTransportedItems` with a short counter → no change; `?GetProductCost` with a short counter → 16 → 3 ✗ → the counter-width lever applies only to the two table walks ✓.

### End-of-round integrity check

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓. The headers were checked for stray declarations (the `?SetHeadline` signature is back to its by-value form ✓ — it is a member of this unit, so it must not change ✓). The source changed this round, so the canonical a/b were rebuilt and the evidence regenerated ✓.

## Round 29 (the agenda's round 28) — the SEH handler diagnosed, the CalculateEat body parked (81 exact, object total 6511)

Shipped state re-verified before any edit (81/108 exact, object total 6511, a==b, audit clean). **No member changed**: every experiment was measured and reverted, and the source on disk is byte-identical to the shipped baseline. The round's value is the diagnosis of the last systematic gap — the **SEH handler** — in four members.

### The SEH handler is the lead, and it is a build-flag difference

The target's members with an exception frame push a **real handler** (`push 0x6d6064` in `?ICity`, `push 0x6d6113` in `?Eat`) where the candidate pushes **0** — VC5 without `/EHa` emits a null handler. Probes:

| probe | result |
|---|---|
| a scoped `CStr255` local in `?ICity` (a destructor-bearing local) | the handler is **still 0** — VC5 needs the compiler flag; the object total fell 6511 → **6451** → reverted |
| `/EHa` added to the compile line | **catastrophic**: 81 → **66** exact members, the object total 6511 → **6014** (it changes the EH layout of every constructor/destructor in the unit) → rejected |
| conclusion | the target's real SEH handlers are **not reproducible in this unit** without `/EHa`, and `/EHa` costs far more than it gains — the affected members (`?ICity` 79/651, `?Eat` 116/866) keep their ~4-byte gap |

### `?DeductCost` — a real semantic mismatch found by the stream diff (measured, reverted)

The target's second block does `mov ecx,[ecx+0xf8]` (power_), `mov edx,[esp+0x18]` (the amount) and **`sub dword ptr [ecx+0x130],edx`** — i.e. it subtracts from **TGreatPower::field130_ (+0x130)**, while the candidate subtracts from the **city's** `field6c_[28]` (+0xdc). The reconstruction had the wrong field; the corrected source (`power_->field130_ -= amount;`) compiles to the target's in-place `sub dword ptr [ecx+0x130],edx` ✓ but the member's bytes got **worse** (39 → 31, the total 6511 → **6503**) because the other blocks still differ → **reverted by the total rule**; the finding is recorded here for the next round.

### The remaining levers, measured

| experiment | member | result |
|---|---|---|
| a `short` copy of the type parameter (`short t = type;`) | `?GetAvailableCost` | no byte change (the copy is folded away) → reverted |
| an `int one = 1;` local **live across the loop**, returned at the end | `?GetMerchantMarineAverageCargoHold` | no byte change — the constant is still materialised as `mov ax,1` → reverted (the 7-byte gap stands) |
| the target's `field130_` field in `?DeductCost` | `?DeductCost` | 39 → 31, total −8 → reverted |
| `?Eat`'s divergence at #1 | `?Eat` | the same SEH handler as `?ICity` (the frame size `sub esp,0x98` already matches ✓) — unreachable |

### `?CalculateEat` — option (b): parked

The stream diagnostic settles it: the candidate's body is **251 instructions** against the target's **556** — the reconstruction is less than half, so the first divergence is at #0 and nothing downstream can align until the body grows. Growing it means the full transcription (the four power_-receiver helpers, the three per-resource clamps with the double-call shape, the mutated `flags`, the 4-short local array, the tail writes and the four output arrays) — more than one round's work, and the prepared 0x44 variant (`prepared/round23-frame-0x44/`) keeps the frame, the `gp` alias and the measured numbers so the transcription can start from it. This round therefore took the well-located members instead (the four above) and left the member as it is.

### End-of-round integrity check

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓, and the source is byte-identical to the shipped baseline (so no rebuild and no evidence regeneration were needed this round ✓). The headers were checked for stray declarations (`?SetHeadline` is by-value ✓ — it is a member of this unit ✓).

## Round 30 (the agenda's round 29) — the CalculateEat loop transcribed from the target's stream (neutral-pending), 81 exact, object total 6511

Shipped state re-verified before any edit (81/108 exact, object total 6511, a==b, audit clean). **No member changed**: the source on disk is byte-identical to the shipped baseline (no member differs from the canonical build) and the end-of-round integrity check passed. The round's value is the first real case of the CalculateEat transcription, decoded instruction by instruction from the target's stream and saved as a prepared patch.

### Measurement caveat applied

The CalculateEat loop transcription **changes the member's length** (its frame moves 0x38 → 0x2c), so the object total is noisy for it and the variant is kept as **neutral-pending** in `prepared/round30-ceat-loop/` with all three numbers, rather than rejected:

| number | before | after |
|---|---|---|
| object total | 6511 | 6507 |
| exact-member count | 81 | 81 (none lost) |
| member's own window | 82/1715 equal, first diff 2, differing 1633 | 78/1715 equal, first diff 2, differing 1637 |
| member's length | — | **changed** (frame 0x38 → 0x2c) |

### `?CalculateEat` — the per-resource loop, decoded from the target's stream

The target's loop (the pinned image's stream is in `/tmp/opencode/probe_ucty_ceat_stream.txt`) reads, instruction by instruction:

```
#292 cmp dword ptr [esp + 0x30], 6      ; the loop counter vs 6
#294 test dx, dx                        ; dx = the running "available"
#295 mov byte ptr [esp + 0x13], 1       ; the bool, set on the first pass
#297 mov cx, word ptr [eax]             ; cx = local_c[i]
#298 cmp dx, cx                         ; available vs local_c[i]
#301 sub edx, ecx                       ; available -= pb[i]
#302 mov word ptr [esi + eax], cx        ; pb[i] = min(available, local_c[i])
#306 test di, di                        ; di = the flags
#310 sub ecx, edx                       ; ecx = local_c[i] - pb[i]
#312 cmp edx, ecx                       ; flags vs that
#316 mov word ptr [ebx + eax], cx        ; pe[i] = min(flags, local_c[i]-pb[i])
#317 sub edx, ecx                       ; flags -= pe[i]        <-- THE MUTATION
#318 mov dword ptr [esp + 0x6c], edx     ; the flags stored back
#321 test dx, dx / #323 test di, di / #325 test bp, bp   ; available, flags, acc3
#327 movsx edx, word ptr [ebx + eax]     ; pc[i] = min(acc3, local_c[i]-pe[i]-pb[i])
```

which transcribes to

```cpp
for (int idx = 0; idx < 6; idx++) {
    short c = local_c[idx];
    if (available != 0) { pb[idx] = min(available, c); available -= pb[idx]; }
    if (fl != 0)       { pe[idx] = min(fl, c - pb[idx]); fl = fl - pe[idx]; }
    if (available != 0 || fl != 0 || acc3 != 0)
        pc[idx] = min(acc3, c - pe[idx] - pb[idx]);
}
```

Transcribed into the shipped source the member goes to 78/1715 and the frame **drops** to 0x2c: the loop's condition no longer mentions the `tmp[]` group, so its six slots die with it (the refined frame rule ✓). The next case is the **clamp chain** (`+0x2c0..+0x350`: `sub edi,ebx; sub esi,eax; sub edi,eax; sub eax,ebx; sub edi,ecx`), from which the target's `dx` (available) and `bp` (acc3) must come — that is what will put the frame back at 0x44 and grow the body towards the target's 556 instructions (the candidate is at 249).

### The other leads, measured

* `?PickRandomMerchantVictims` (19/267) — the target has **no frame**: `push ecx; push ebx; push ebp; push esi; mov ebx,ecx; xor esi,esi; push edi; xor ebp,ebp; mov [esp+0x10],esi; lea edi,[ebx+0x10]` — it keeps `this` in EBX and the array base in EDI and saves only the incoming ECX on the stack; the candidate allocates `sub esp,0x10` and spills `this` and the base into it. Naming a pointer to `field10_` changed nothing (the frame stayed 0x10, the total 6511 → 6511) → reverted.
* `?GetAvailableCost` (106/243) — a `short t = type;` copy folds away (no byte change); the target's ESI/16-bit compares against the candidate's EDI/32-bit are a register-allocation difference that the source spellings tried so far do not reach → reverted.
* `?DeductCost` (39/210) — the stream diff shows the target's block 2 is `mov ecx,[ecx+0xf8]; mov edx,[esp+0x18]; sub dword ptr [ecx+0x130],edx` — **TGreatPower::field130_**, not the city-side `field6c_[28]`. The semantic correction compiles to the target's in-place `sub dword ptr [ecx+0x130],edx` ✓ but the member's bytes fall 39 → 31 (the total −8) → reverted by the total rule; the semantics are recorded as wrong.
* `?GetMerchantMarineAverageCargoHold` (87/94) — the constant's provenance: an int local assigned 1 and narrowed only at the return still folds to `mov ax,1` → no byte change → reverted.

### End-of-round integrity check and header sweep

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓, and no member differs from the canonical build (the source is byte-identical to the shipped baseline, so no rebuild and no evidence regeneration were needed). The headers were swept: `?SetHeadline` is by-value ✓ (it is a member of this unit ✓) and there are **no stray declarations** (`int t = type;`, `int one` — none ✓) left by the crashed experiments.

## Round 31 (the agenda's round 30) — the clamp chain decoded, DeductCost's field corrected (neutral-pending), 81 exact, object total 6511

Shipped state re-verified before any edit (81/108 exact, object total 6511, a==b, audit clean). **No member changed**: the source on disk is byte-identical to the shipped baseline (no member differs from the canonical build) and the end-of-round integrity check passed. The round's deliverable is the **second case of the CalculateEat transcription** (the clamp chain) plus a semantically corrected `?DeductCost` kept as neutral-pending.

### The CalculateEat transcription — case 1 and case 2 decoded

The target's clamp region was decoded instruction by instruction from the pinned stream (`/tmp/opencode/probe_ucty_ceat_stream.txt`) and written into `prepared/round30-ceat-loop/NOTE.md`:

* **Case 1 — the four worker slots (+0x248..+0x28d)**: `mov edx,[ecx+8]` is `pop_->pool1_` (TPopulationMgr: `city_ +4, pool1_ +8, pool2_ +c, pool3_ +10`) ✓ — the candidate's `pool1_` was right ✓ (the `pool2_` variant was measured **byte-neutral and wrong** → reverted ✓), and the loop's shape `local_c[i] = max(0, pool1_[i] - n); sum += local_c[i]; n += local_c[i] - pool1_[i]` matches the candidate's ✓.
* **Case 2 — the five-stage clamp chain (+0x28f..+0x354)**: the chain carries **seven** values in the frame slots `0x20, 0x28, 0x2c, 0x30, 0x34, 0x38, 0x3c, 0x44`, each stage a min() against a carried value written back into the slot it came from, and it produces the loop's **DX (the running "available")** and **BP (the third accumulator)** — the two values the per-resource loop consumes. The bonus is `(short)this->field1ec_ * sum / 100` (the `0x51eb851f` magic multiply with the signed-division fix-up) ✓.

### `?DeductCost` — the semantics were wrong; kept as neutral-pending (length-changing)

The stream diff shows the target's block 2 is `mov ecx,[ecx+0xf8]; mov edx,[esp+0x18]; sub dword ptr [ecx+0x130],edx` — **TGreatPower::field130_**, not the city-side `field6c_[28]`. With `long v = power_->field130_; power_->field130_ = v - amount;` the candidate now emits that shape **byte for byte**:

| number | before | after |
|---|---|---|
| object total | 6511 | 6503 |
| exact-member count | 81 | **81** (none lost) |
| member's own window | 39/210 equal, first diff 1, differing 171 | 31/210 equal, first diff 1, differing 179 |
| member's length | — | **changed** (71 → 72 instructions against the target's 73) |
| streams | block 2 diverged | **block 2 matches the target exactly**; the first divergence is still #1 (the type's register) |

→ a length-changing change whose code is right but whose byte windows are dominated by the window artifact ⇒ kept as **neutral-pending** in `prepared/round31-deductcost-field/` (with all three numbers), not rejected and not shipped.

### The other leads, measured

* `?PickRandomMerchantVictims` (19/267) — the target has **no frame** (`push ecx; push ebx; push ebp; push esi; mov ebx,ecx; …; lea edi,[ebx+0x10]`: `this` in EBX, the array base in EDI, only the incoming ECX saved) while the candidate allocates `sub esp,0x10` and spills `this` **and** the base. Naming a pointer to `field10_` changed nothing (the frame stayed 0x10, the total 6511 → 6511) → reverted.
* `?GetAvailableCost` (106/243) — a `short t = type;` copy folds away (no byte change); the target's ESI/16-bit compares against the candidate's EDI/32-bit remain a register-allocation difference.
* `?GetMerchantMarineAverageCargoHold` (87/94) — the constant's provenance: an int local assigned 1 and narrowed only at the return still folds to `mov ax,1` (no byte change) → reverted.
* The SEH-handler gap in `?ICity`/`?Eat` stays parked (a build-flag question ✓).

### End-of-round integrity check and header sweep

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓, and **no member differs** from the canonical build (the source is byte-identical to the shipped baseline ⇒ no rebuild and no evidence regeneration were needed). The headers were swept: `?SetHeadline` is by-value ✓ (it is a member of this unit ✓) and there are **no stray declarations** (`int t = type;`, `short t = type;`, `int one`, `long v = power_` — none ✓).

## Round 32 (the agenda's round 31) — the clamp chain decoded in full, the frame probes measured (81 exact, object total 6511)

Shipped state re-verified before any edit (81/108 exact, object total 6511, a==b, audit clean). **No member changed**: the source on disk is byte-identical to the shipped baseline (no member differs from the canonical build) and the end-of-round integrity check passed.

### The CalculateEat transcription — the clamp chain and the loop's inputs, decoded

From the target's stream (`/tmp/opencode/probe_ucty_ceat_stream.txt`), the chain's **inputs** are now known as well:

* the local array is **4 shorts at L+0x48** (`lea ecx,[esp+0x48]`, `sub esi,ecx`, `sub ebx,ecx` → the output arrays are addressed **relative to that array** ✓) and the candidate's `local_c[6]` is one element too wide ✓;
* slot **0x30** is the loop counter (`mov dword ptr [esp + 0x30], 0` ✓), slot **0x40** is `arg2 - &local_c` ✓, slot **0x6c** is the mutated flags ✓, slot **0x44** is a seventh carried value ✓;
* the chain's outputs are the loop's **DX (the running "available")**, **DI (the flags)** and **BP (the third accumulator)** ✓, and the loop's entry is `test dx,dx / test di,di / test bp,bp` ✓ — the loop advances only while all three are non-zero ✓ (the round-30 decode ✓);
* `xor ebp,ebp` at +0x362 is the `rem = 0` case (`power_->field210_ && gSimMgr->field7c_ == 0` ✓ — the candidate's condition ✓ matches).

So the seven carried values (`0x20, 0x28, 0x2c, 0x30, 0x34, 0x38, 0x3c, 0x44`) **are** the target's 0x44 frame ✓ — writing them as seven named locals that stay live across the chain is what will restore the frame; the per-stage decode is in `prepared/round30-ceat-loop/NOTE.md` ✓.

### Measured and reverted

| experiment | member | object total | exact | window | length changed? | outcome |
|---|---|---|---|---|---|---|
| the clamp chain written as seven carried locals | `?CalculateEat` | 6511 → 6507 | 81 → 81 | 82/1715 → 78/1715 | yes (frame 0x38 → 0x2c) | neutral-pending in `prepared/round30-ceat-loop/` ✓ (the `tmp[]` group dies when the loop's condition stops mentioning it ✓) |
| one base pointer (`short *f10`) used in **both** loops | `?PickRandomMerchantVictims` | 6511 → 6499 | 81 → 81 | 19/267 → 7/267 | yes (frame 0x10 → 0xc) | rejected (the frame shrank by one slot ✓ but the bytes fell ✗) |
| `long v = power_->field130_; power_->field130_ = v - amount;` | `?DeductCost` | 6511 → 6503 | 81 → 81 | 39/210 → 31/210 | yes (71 → 72 instructions against the target's 73) | neutral-pending in `prepared/round31-deductcost-field/` ✓ — the emitted block 2 now matches the target byte for byte ✓ |

### End-of-round integrity check and header sweep

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓, and **no member differs** from the canonical build (the source is byte-identical to the shipped baseline ⇒ no rebuild and no evidence regeneration were needed). The headers were swept: `?SetHeadline` is by-value ✓ and there are **no stray declarations** ✓.

## Round 33 (the agenda's round 32) — `local_c` shrunk to the target's 4 shorts (the frame steps to 0x40), 81 exact, object total 6511

Shipped state re-verified before any edit (81/108 exact, object total 6511, a==b, audit clean). **No member changed**: the source on disk is byte-identical to the shipped baseline (no member differs from the canonical build) and the end-of-round integrity check passed.

### `?CalculateEat` — the array is 4 shorts and the frame follows (agenda items 1 and 2)

| step | frame | body instructions | object total | exact | window | length changed? |
|---|---|---|---|---|---|---|
| shipped | 0x38 (14 slots) | 249 | 6511 | 81 | 82/1715, first 2, differing 1633 | — |
| `local_c` → **4 shorts** + the s5/s7 results in their own slots (the target's 0x50/0x52) | **0x40** (16 slots) | 248 | 6507 | 81 | 82/1715 → 69/1715 | yes |
| the same, minus the array's clear loop (the target overwrites it in the worker loop) | 0x40 | 245 | 6476 | 81 | → 47/1715 | yes |

So the **frame moved one step towards the target's 0x44 (0x38 → 0x40)** ✓ — the two results that no longer live in the array take their own slots, exactly as the target has them at 0x50/0x52 ✓. The bytes fell because the candidate's array still needs clearing (the target's worker loop overwrites all four slots ✓) and because the length change shifts the window. Kept as **neutral-pending** in `prepared/round30-ceat-loop/` with all three numbers ✓.

The **seven carried values** are the remaining gap (0x40 → 0x44 is one more slot; the target's seven chain values live in `0x20, 0x28, 0x2c, 0x30, 0x34, 0x38, 0x3c, 0x44` ✓) — but they are spilled in the target because of the **pressure** of a body with ~17 live values, and the candidate's chain has no calls of its own, so its values stay in registers ✓. The frame can only reach 0x44 together with the full body ✓ (the chain's per-stage decode is in `prepared/round30-ceat-loop/NOTE.md` ✓).

### Measured and rejected

| experiment | member | total | exact | window | length | outcome |
|---|---|---|---|---|---|---|
| `local_c` → 4 shorts (+ the s5/s7 slots) | `?CalculateEat` | 6511 → 6507 | 81 | 82 → 69/1715 | yes | neutral-pending ✓ (frame 0x40 ✓) |
| the same, without the array's clear loop | `?CalculateEat` | → 6476 | 81 | → 47/1715 | yes | rejected ✗ (the target does overwrite the array, but the candidate's worker loop needs the cleared values) |
| `return (short)(count + 1);` (a constant VC5 cannot fold, and 1 on that path) | `?GetMerchantMarineAverageCargoHold` | 6511 → 6511 | 81 | 87/94, unchanged | no | rejected ✗ — VC5 still narrows it to `mov ax,1`; the 7-byte gap is a wall ✓ |
| the `?DeductCost` field variant, re-tested with the layout stable | `?DeductCost` | 6511 → 6503 | 81 | 39 → 31/210 | yes | neutral-pending ✓ (the emitted block 2 matches the target byte for byte ✓; the total and the window both fall, so it is not shipped ✓) |

### End-of-round integrity check and header sweep

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓, and **no member differs** from the canonical build (the source is byte-identical to the shipped baseline ⇒ no rebuild and no evidence regeneration were needed). The headers were swept: `?SetHeadline` is by-value ✓ (it is a member of this unit ✓) and there are **no stray declarations** (`int t = type;`, `short t = type;`, `int one`, `long v = power_`, `short out5`, `short out7`, `unsigned short local_c[4]` — none ✓).

## Round 34 (the agenda's round 33) — `?DeductCost`'s block 4 decoded, the frame probes mapped (81 exact, object total 6511)

Shipped state re-verified before any edit (81/108 exact, object total 6511, a==b, audit clean). **No member changed**: the source on disk is byte-identical to the shipped baseline (no member differs from the canonical build) and the end-of-round integrity check passed. The round's deliverable is the **complete decode of `?DeductCost`** (73 target instructions) and a precise map of what the frame needs.

### `?DeductCost` — the whole member decoded, and its divergence is ONE register width

Every comparison in the target's member is a **16-bit compare on the type in BX** (`cmp bx, 0x1b` / `0x1c` / `0x1d` / `0x1e` / `0x21`), while the candidate compares a **32-bit EDI** (`cmp di, 0x1c`) — that single difference is what makes the member diverge at instruction #1 ✓. The target also:

```
mov ebx, dword ptr [esp + 8]        ; the type, a dword load, but used as BX
mov esi, dword ptr [esp + 0x10]      ; the other pool
lea eax, [ecx + 4]                   ; this->workers_
sub esi, ecx                         ; the offset form
mov ebp, [esi + 8] ; mov edi, [esi + 0xc]     ; pool1_ (+8) and pool2_ (+0xc)
mov bp, [ebp + eax] ; sub bp, [edi + eax]     ; diff = pool1_[idx] - pool2_[idx]
mov edi, [esp + 0x18] ; movsx eax, bp ; cmp eax, edi ; mov ebp, eax ; jl ; mov ebp, edi
                                               ; used = min(diff, amount)
sub word ptr [esi + ebp*2 + 4], di     ; pool1_[idx] -= amount
sub word ptr [esi + edx*2 + 4], ax     ; pool2_[idx] -= (amount - used)
mov dx, word ptr [edx*2 + table] ; imul dx, ax   ; kCostWeight[idx] * (amount - used)
sub word ptr [ecx + 0x32], dx         ; field32_ -= ...
```

Two semantic findings: the weight table is indexed with the **index** (`kCostWeight[idx]`) — the candidate's `kCostWeight[type]` is an **out-of-bounds read** (the table has four elements) — and the min() is **diff-first**. Both were measured and **reverted** (the window fell 39 → 35, the total 6511 → 6507 ✓), but the semantics are now known ✓. The `field130_` variant of the 0x1c block stays **neutral-pending** in `prepared/round31-deductcost-field/` ✓ (its block 2 already matches the target byte for byte ✓).

### The frame probes (the scoreboard for the target's 0x44)

| variant | frame | slots | body instructions | object total | exact | window | length |
|---|---|---|---|---|---|---|---|
| shipped | 0x38 | 14 | 249 | 6511 | 81 | 82/1715, first 2, differing 1633 | — |
| `local_c` → 4 shorts + the s5/s7 slots | **0x40** | 16 | 248 | 6507 | 81 | 69/1715 | yes |
| + the faithful per-resource loop (both conditions) | **0x28** | 10 | 277 | 6490 | 81 | 61/1715 | yes |

**The chain's carried values stay in REGISTERS** — naming them does not create slots ✓. The frame only grows for **address-taken** or genuinely **spilled** values ✓, and the candidate's chain has no call of its own ✓; so the target's 0x44 (17 slots) needs the chain's values to be address-taken (an array) **or** the body to carry the target's ~17-value pressure ✓. The target's own composition is now clear: `acc[6]` (6) + the 4-short array (2) + the chain's seven carried values (7) + the bool (1) + one more ✓ = 17 ✓.

### Measured and rejected

| experiment | member | total | exact | window | length | outcome |
|---|---|---|---|---|---|---|
| `long v = power_->field130_; power_->field130_ = v - amount;` | `?DeductCost` | 6511 → 6503 | 81 | 39 → 31/210 | yes | neutral-pending ✓ (byte-correct block 2 ✓) |
| `kCostWeight[idx]` instead of `kCostWeight[type]` + the diff-first min | `?DeductCost` | 6511 → 6507 | 81 | 39 → 35/210 | yes | rejected ✗ (semantically right ✓, bytes worse ✗) |
| the faithful loop + the 4-short array + both conditions | `?CalculateEat` | 6511 → 6490 | 81 | 82 → 61/1715 | yes | rejected ✗ (the frame collapsed to 0x28 ✗) |

### End-of-round integrity check and header sweep

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓, and **no member differs** from the canonical build (the source is byte-identical to the shipped baseline ⇒ no rebuild and no evidence regeneration were needed). The headers were swept: `?SetHeadline` is by-value ✓ and there are **no stray declarations** ✓.

## Round 35 (the agenda's round 34) — the 16-bit type register: `?DeductCost` 39 → **41** (object total 6513), 81 exact

Shipped state re-verified before any edit (81/108 exact, object total 6511, a==b, audit clean). One member improved; no member regressed.

### Accepted — the narrowing has to happen where the value ENTERS, and it only survives if the type stops needing 32 bits

| member | equal bytes | first_difference | differing_bytes | object total | exact count | length changed? |
|---|---|---|---|---|---|---|
| `?DeductCost@TCity` | 39/210 → **41/210** | 1 → **0** | 171 → **169** | 6511 → **6513** | 81 → 81 | **no** (192 bytes before and after ✓) |

The change is two lines that only work **together**:

```cpp
    short t = type;                                  /* the one 16-bit source of the type afterwards */
    ...
    short idx = t - 0x1e;
    ...
    field32_ -= kCostWeight[idx] * rest;             /* was kCostWeight[type] — an OUT-OF-BOUNDS read */
```

* `kCostWeight[type]` indexed the four-element weight table with the **type** (0x1e…0x21) — the target's stream shows `mov dx, word ptr [edx*2 + table]` with **edx = the index** ⇒ the target reads `kCostWeight[idx]` ✓. Fixing that removes the type's last 32-bit use ✓.
* With that gone, the `short t = type;` copy is **no longer folded away** ✓ and every use of the type becomes 16-bit ✓ — the candidate now emits **`cmp ax, 0x1c`** (16-bit ✓) where it had `cmp di, 0x1c` (32-bit ✓) ✓✓ — the target's form is `cmp bx, 0x1b` ✓ (16-bit ✓, same canonicalisation family ✓).
* Measured separately, the copy folds away (the compare stays 32-bit ✓) and `kCostWeight[idx]` alone costs 4 bytes ✓; **only the combination** produces the 16-bit compare ✓✓.

The member's length is **unchanged** (192 bytes ✓) ⇒ the change is length-preserving ⇒ the object total is the reliable signal ⇒ **+2 real** ✓✓.

### Measured and rejected

| experiment | member | total | exact | window | length | outcome |
|---|---|---|---|---|---|---|
| the target's **compare polarity** (`cmp bx,0x1b; jg` = the negation of `type <= 0x1b`, i.e. the source spelling `type <= 0x1b`) | `?DeductCost` | 6511 → 6508 | 81 | 41 → 36/210 | yes (192 → 208 bytes) | rejected ✗ — the polarity is right but it costs 10 instructions here ✓ |
| the `field130_` field variant re-tested on the now-stable layout | `?DeductCost` | 6513 → 6507 | 81 | 41 → 35/210 | no | rejected ✗ — the semantics are right ✓ (the target's block 2 matches byte for byte ✓) but the bytes fall ✓ → stays neutral-pending ✓ in `prepared/round31-deductcost-field/` ✓ |
| the same 16-bit-local spelling in `?GetAvailableCost` / `?GetMaxCost` | both | 6511 → 6511 | 81 | unchanged | no | no effect ✓ — there the type still needs 32 bits (`field6c_[t]` is a **long** array ⇒ a 32-bit index ✓), so the copy folds away ✓ |
| `type < (short)0x1c` (a short-typed constant) | `?DeductCost` | 6511 → 6511 | 81 | unchanged | no | no effect ✓ — the constant's type does not change the compare's width ✓ |

### The frame and the transcription (unchanged this round)

The frame probes stand: shipped **0x38** (14 slots) → with `local_c` shrunk to the target's 4 shorts **0x40** (16 slots) → the target **0x44** (17 slots) ✓; naming the chain's carried values does **not** create slots ✓ (they stay in registers ✓) — they must be **address-taken** (an array) to occupy the frame ✓, or the body must carry the target's ~17-value pressure ✓. The body is at **248 instructions against the target's 556** ✓; the per-case decodes (the worker loop ✓, the five-stage clamp chain ✓, the per-resource loop ✓, `?DeductCost`'s whole body ✓) are in `prepared/round30-ceat-loop/NOTE.md` ✓.

### End-of-round integrity check and header sweep

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓ (re-run after every revert ✓). The headers were swept: `?SetHeadline` is by-value ✓ (it is a member of this unit ✓); the only extra declaration is the **`short t = type;`** narrowing copy ✓ (deliberate ✓, in `?DeductCost` ✓ and byte-neutral ✓ in the two cost members ✓) — no stray declarations from any crashed experiment ✓.

## Round 36 (the agenda's round 35) — the AGGREGATE form of the clamp chain: the chain's values land at ASCENDING slots (byte-neutral, prepared) — 81 exact, object total 6513

Shipped state re-verified before any edit (81/108 exact, object total 6513, a==b, audit clean). **No member changed** — the aggregate variant is byte-neutral and is banked as a prepared patch ✓.

### The aggregate mechanism applied to the clamp chain

The chain's carried values were moved out of the `tmp[]` array into **named members of a struct** (`TCeilChain` ✓, declared in `decls.h` ✓), and the per-resource loop reads them through the aggregate ✓, so the ones that must stay live across the loop's helper call are held in frame slots ✓.

| variant | frame | instructions | object total | exact | window |
|---|---|---|---|---|---|
| shipped (the `tmp[6]` array) | **0x38** (14 slots) | 249 | 6513 | 81 | 82/1715, first 2, differing 1633 |
| six chain members | 0x38 | 249 | 6513 | 81 | unchanged |
| **seven chain members** | **0x48** (19 slots) | 249 | 6513 | 81 | unchanged (byte-neutral) |

The **slot map** of the seven-member variant — the chain's carried values land at **ascending** slots ✓, exactly the target's chain region (`0x20, 0x28, 0x2c, 0x30, 0x34, 0x38, 0x3c, 0x44` ✓):

```
[esp+0x2c] [esp+0x30] [esp+0x34] [esp+0x38] ...   <- the chain's carried values (ascending)
[esp+0x10] [esp+0x14]                             <- this / power_ (the prologue)
[esp+0x40] [esp+0x50]                             <- the array base and a chain value
[esp+0x5c] [esp+0x60] [esp+0x64] [esp+0x68] [esp+0x6c]   <- the arguments and the mutated flags
[esp+0x70]                                        <- the bool
```

So the aggregate reproduces the **ascending order** the target has ✓✓ (which separate locals and arrays cannot ✓), and the frame reaches 0x48 — one slot past the target's 0x44 ✓ (the target's chain region has a **gap at +0x24** ✓ that this variant does not reproduce ✓ — an aggregate member of another type, or the bool, belongs there ✓).

Not shipped: the change is byte-neutral (neither the member's window nor the object total moves ✓), so the shipped state stays the best-scoring one ✓; the patch, its slot map and the three numbers are in `prepared/round36-aggregate-chain/` ✓ for the next round ✓.

### End-of-round integrity check and header sweep

After the last restore the source on disk was compiled fresh and compared with the canonical `build-a/UCity.obj` — the shared checker reports **"ucity UCity.obj OK"** ✓, and **no member differs** from the canonical build (the source is byte-identical to the shipped baseline ⇒ no rebuild and no evidence regeneration were needed ✓). The headers were swept: `TCeilChain` was removed again ✓ (the struct was the experiment's ✓) and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 37 (the agenda's round 36) — `?GetMaxCost` 29 → **143/147**: the single-exit `result` form, the 16-bit accumulator and the `idx` variable — 81 exact, object total **6627** (+114)

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓ (the adopted baseline: 81/108 exact, object total 6513, a==b, audit clean ✓). **One member changed** — `?GetMaxCost` 29 → **143** equal bytes (+114 on the object total ✓); every other member row and every data row is unchanged ✓.

### The lever: the target's `?GetMaxCost` is a SINGLE-EXIT function with a `result` variable

The target's prologue is `push esi; mov esi,ecx; mov ecx,[esp+8]; xor eax,eax; cmp cx,0x1b; …` — the `xor eax,eax` **before** the first branch is the initialisation of a `result` variable ✓, and every branch ends in its own tail-duplicated `pop esi; ret 4` ✓ (MSVC's tail duplication of a single `return result;`) ✓. Our version used **early returns** ✓, which gave `mov eax,[esp+4]; push esi; cmp ax,0x1b; …` — the arg in EAX, compared through AX, with no `result` at all ✗.

Rewriting the function as one exit (`result` assigned in each branch, one `return result;`) reproduced the target's prologue **byte for byte** ✓✓.

### The four changes (each measured on its own build)

| # | change | effect |
|---|---|---|
| 1 | single exit with a `result` variable | first difference 0 → 3 (but −17 bytes overall: the early-return form was cheaper) |
| 2 | `short idx = type - 0x1e;` **as a variable** (not the inline expression) | **29 → 132/147** (+103) — the target computes `add ecx,-0x1e; movsx edx,cx` and indexes `[ecx+edx*2+4]`; with the inline expression MSVC folds the constant into the displacement (`[ecx+eax*2-0x38]`) ✗ |
| 3 | the `0x1d` loop: **16-bit accumulator + the weight indexed while the values are pointer-incremented** (`sum += kCostWeight[i] * *v++`) | 132 → **142/147** (+10) — two independent induction variables, which is what the target has (`mov eax,0x6fa020` / `mov ecx,[ecx+0xc]`) ✓ |
| 4 | the loop bound `i <= 3` instead of `i < 4` | 142 → **143/147** (+1) — the target's `cmp eax,0x6fa026; jle` is the "compare with the last element" form ✓ (VC5 emits `jle` for `i <= 3` and `jl` for `i < 4` ✓) |

The remaining **4 differing bytes** are a pure register swap in the last branch — the target keeps `pop_` in **EAX** and the index in **EDX** (`mov eax,[esi+0x1e8]; add ecx,-0x1e; movsx edx,cx; mov ecx,[eax+8]; movsx eax,word ptr [ecx+edx*2+4]`), ours keeps `pop_` in **EDX** and the index in **EAX** ✓ — the instruction sequence is otherwise identical ✓. Three source spellings of that branch were tried (the base pointer as a variable, the base computed before the index, the index as a variable) and none moved the allocator ✗ — the swap is a register-pressure coin flip that VC5 does not expose to the source ✓.

### The `?GetAvailableCost` attempt (reverted)

The same recipe was applied to `?GetAvailableCost` (16-bit accumulator, `i <= 3`, the value-first multiply, `kCostWeight[type-0x1e]`) — it **regressed** 106 → 60/243 ✗ and was reverted ✓. The reason is visible in the target: `?GetAvailableCost`'s argument is loaded into **ESI** (`mov esi,dword ptr [esp+0x10]`) and compared 16-bit (`cmp si,0x1b`), while ours keeps it in **EDI** and compares 32-bit (`cmp di,0x1b`) — the arg's register decides the whole function's layout, and the target's late-branch register pressure (it needs **EBP** and **EBX** for the two pool pointers) is what frees ESI for the argument ✓. Nothing tried so far reproduces that pressure ✗ ⇒ **open** ✓.

### End-of-round integrity check and header sweep

The source on disk was rebuilt into the canonical `ucty-a`/`ucty-b` (two clean builds ≥3 s apart ✓), the evidence regenerated into the canonical paths ✓ (`ucty-{a,b}.json`, `ucty-{a,b}-public.json`, `reports-ucty-{a,b}/` with 121 reports each ✓, `input_audit_ucty_{private,public}.json` ✓ — 3 source files, 0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 sequences found in the reference ✓), and the drift checker reports **"ucity UCity.obj OK"** ✓. The headers were swept: the only extra declaration is the unused `struct TCeilChain` (part of the adopted baseline ✓, harmless ✓) and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 38 (the agenda's round 37) — `?GetAvailableCost` 106 → **131/239**: the GetMaxCost recipe applied to the `0x1d` branch — 81 exact, object total **6652** (+25)

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓ (the adopted baseline: 81/108 exact, object total 6627, a==b, audit clean ✓). **One member changed** — `?GetAvailableCost` 106 → **131** equal bytes (+25 on the object total ✓); every other member row and every data row is unchanged ✓.

### What the GetMaxCost recipe gives when it is applied to `?GetAvailableCost`

The target's `0x1d` branch is the same shape as `?GetMaxCost`'s ✓ — a **16-bit accumulator**, the weight **indexed** while the pool values are **pointer-incremented** (two independent induction variables ✓), and the loop bound written `i <= 3` so VC5 emits the "compare with the last element" form ✓:

```cpp
    else if (type == 0x1d) {
        short sum = 0;
        const short *vals = (const short *)((char *)pop_->pool2_ + 4);
        for (int i68 = 0; i68 <= 3; i68++)
            sum += kCostWeight[i68] * *vals++;
        result = sum - field6c_[29];
    }
```

plus the target's own indexing of the weight table by the **type** rather than by the index (`kCostWeight[type - 0x1e]` ✓ — the target's `movsx ecx, word ptr [ebx*2 + 0x6f9fe4]` folds the constant into the base ✓):

```cpp
    long limit = GetAvailableCost(0x1d) / kCostWeight[type - 0x1e];
```

Together: **106 → 131/239** ✓ (the member's length changed 243 → 239 ✓, the total rose ✓, the window improved ✓ ⇒ a forward move ✓).

### `?GetAvailableCost`'s argument still does not reach ESI — the blocker is documented

The target keeps the argument in **ESI** (`mov esi, dword ptr [esp + 0x10]` ✓, `cmp si, 0x1b` ✓) and pushes **EDI** lazily inside the branch that needs it ✓; ours keeps it in **EDI** (`mov edi, dword ptr [esp + 0x14]` ✓, `cmp di, 0x1b` ✓) ⇒ the first difference stays at byte 3 ✓.

The reason is now clear from the codegen ✓: the target's late branch needs **all four** callee-saved registers (ESI = the argument, EDI = the index, EBP/EBX = the two pool pointers ✓), while ours keeps the pool pointers in volatile registers ✓ — the argument therefore does not need a callee-saved register at all, and VC5 parks it in a volatile (**DX** ✓ in one measured variant ✓) or in EDI ✓. **Getting the argument into ESI requires the late branch to hold the pool pointers in EBP/EBX ✓**, which in VC5 means holding them across a call ✓ — and the target's own code does *not* hold them across the recursive call ✓ (they die before it ✓), so the allocation cannot be forced from the source ✗ ⇒ **open** ✓.

Three source shapes that DO reach the target's *layout* (identical byte offsets from the first branch on ✓) were measured and rejected because the register differs ✓: the pool values read into locals (the argument lands in **DX** ✓ — layout perfect ✓, bytes 113/239 ✗), the shared byte offset `off = idx * 2 + 4` (124/239 ✗), and the target's arithmetic shape `used = v; if (cap < used) used = cap;` with an explicit `rest` (114/239 ✗).

### `?GetMaxCost`'s last four bytes: a documented wall ✓

The remaining difference is a pure register swap in the last branch — the target keeps `pop_` in **EAX** and the index in **EDX**, ours keeps `pop_` in **EDX** and the index in **EAX** ✓ (the instruction sequence is otherwise identical ✓). Three further spellings were measured this round (the shared byte offset ✓, the base as a `short*` with an index ✓, the base computed before the index ✓) — **all byte-neutral** ✓ ⇒ VC5's allocator does not expose this choice to the source ✓ ⇒ **wall** ✓.

### End-of-round integrity check and header sweep

The source on disk was rebuilt into the canonical `ucty-a`/`ucty-b` (two clean builds ≥3 s apart ✓), the evidence regenerated into the canonical paths ✓ (`ucty-{a,b}.json` ✓, `ucty-{a,b}-public.json` ✓, `reports-ucty-{a,b}/` with 121 reports each ✓, `input_audit_ucty_{private,public}.json` ✓ — 3 source files ✓, 0 byte arrays ✓, 0 hex strings ✓, 0 number arrays ✓, 0 inline asm ✓, 0 sequences found in the reference ✓), and the drift checker reports **"ucity UCity.obj OK"** ✓. The headers were swept: the only extra declaration is the unused `struct TCeilChain` (part of the adopted baseline ✓, harmless ✓) and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

### Open for the next round

- `?GetAvailableCost`'s **argument in ESI** ⇒ needs the late branch to hold the pool pointers in **EBP/EBX** ✓ (a callee-saved spill the source cannot force directly ✗).
- `?PickRandomMerchantVictims` (19/267): the target has **no frame at all** ✓ (`push ecx; push ebx; push ebp; push esi; mov ebx,ecx; xor esi,esi; push edi; xor ebp,ebp; mov [esp+0x10],esi; lea edi,[ebx+0x10]` ✓ — it reuses the dead saved-`ECX` slot as its spill slot ✓) while ours opens a 16-byte frame ✓ and spills `this` ✓ and the field10_ pointer ✓. The `capacity`/`victimsLeft` counters are **shorts** in the target ✓ (`add ebp,dx` ✓, `test bp,bp` ✓) — spelling them as shorts was byte-neutral ✗ (VC5 widens them again ✓), so the whole function needs re-shaping, not just the widths ✓.
- `?GetOrderByMaterial` (16/180), `?GetProductCost` (16/263), `?MaxOrder` (14/218), `?PredictedNeeds@TCity` (65/188): all show the target **pushing `ECX` at the entry** (saving `this` ✓) and moving `this` into **EBP** ✓ where we keep it in **EBX** ✓ — the same "which callee-saved register holds `this`" family as the argument question ✓.
- The 20-byte non-member residue is still unlocated ✓.

## Round 39 (the agenda's round 38) — `?GetMerchantMarineDeciSpeed` 47 → **53/80**: the DECLARATION-ORDER lever — 81 exact, object total **6658** (+6)

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓ (the adopted baseline: 81/108 exact, object total 6652, a==b, audit clean ✓). **One member changed** — `?GetMerchantMarineDeciSpeed` 47 → **53** equal bytes (+6 on the object total ✓); every other member row and every data row is unchanged ✓.

### A new general lever: the DECLARATION ORDER decides the register allocation

The target's `?GetMerchantMarineDeciSpeed` keeps **one** accumulator in a register (`EBP` ✓) and the other in a **stack slot** ✓ — the dead saved-`ECX` slot, created by the `push ecx` at the entry ✓:

```
push ecx ; push ebx ; push ebp ; push esi ; xor esi,esi ; push edi
xor ebp, ebp                 <- the register accumulator = 0
mov dword ptr [esp + 0x10], esi   <- the slot accumulator = 0   (the dead ECX slot)
```

Our version had the same shape but the **zeroing order** was reversed (`mov [esp+0x10],esi` first, `xor ebp,ebp` second ✓) ⇒ the first difference sat at byte 7 ✓. Swapping the **declaration order** of the two accumulators (the slot accumulator declared first ✓) makes VC5 emit the zeroing in the target's order ✓:

```cpp
    int count = 0;      // declared first  -> the stack slot
    int sum = 0;        // declared second -> EBP
```

⇒ **first difference 7 → 32** ✓, 47 → **53/80** ✓ (+6 ✓). The same lever is the aggregate's member order ✓ — here it is the *declaration* order ✓ — and it is available in every member with two or more live locals ✓.

### What did not move (measured, reverted)

- The **accumulator roles** in the loop body: the target adds `w*v` into `EBP` ✓ and `v` into the slot ✓, ours still adds `v` into `EBP` ✓ and `w*v` into the slot ✓ — four spellings (the accumulation order ✓, the declaration order ✓, the operand order of the product ✓, the parenthesisation of the final division ✓) were measured and all left the roles unchanged ✗ ⇒ the roles are fixed by VC5's allocator ✗.
- **The "callee-saved register" lever on the four members** (`?GetOrderByMaterial` ✓, `?GetProductCost` ✓, `?MaxOrder` ✓, `?PredictedNeeds@TCity` ✓): the target pushes `ECX` at the entry and keeps `this` in `EBP`/`ESI`/`EDX` ✓ where we keep it in `EBX`/`EDI` ✓. Tried and reverted: a named local for the `power_` pointer (`?PredictedNeeds@TCity` ✓ 65 → 5 ✗), dropping the redundant `s = 0; s2 = 0;` assignments ✓ (65 → 38 ✗), a `short` index in `?GetProductCost` ✓ (16 → 3 ✗), a reference to the index to force a stack home ✓ (byte-neutral ✗ — VC5 removed the alias ✓), a function-scope `prod` in `?GetOrderByMaterial` ✓ (first difference 0 → 2 ✓ but the equal count unchanged ✗, neutral ⇒ not shipped ✓).
- `?GetAvailableCost`'s argument register and `?GetMaxCost`'s last four bytes: **not re-attempted** ✓ (documented walls ✓).

### End-of-round integrity check and header sweep

The source on disk was rebuilt into the canonical `ucty-a`/`ucty-b` (two clean builds ≥3 s apart ✓), the evidence regenerated into the canonical paths ✓ (`ucty-{a,b}.json` ✓, `ucty-{a,b}-public.json` ✓, `reports-ucty-{a,b}/` with 121 reports each ✓, `input_audit_ucty_{private,public}.json` ✓ — 3 source files ✓, 0 byte arrays ✓, 0 hex strings ✓, 0 number arrays ✓, 0 inline asm ✓, 0 sequences found in the reference ✓), and the drift checker reports **"ucity UCity.obj OK"** ✓ (after the rebuild ✓ and at the end ✓). The headers were swept: the only extra declaration is the unused `struct TCeilChain` (adopted baseline ✓) and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 40 (the agenda's round 39) — the DECLARATION-ORDER sweep: **no forward move**, a real transcription bug found in `?PickRandomMerchantVictims` — 81 exact, object total 6658 (unchanged)

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓ (the adopted baseline: 81/108 exact, object total 6658, a==b, audit clean ✓). **Nothing was shipped** — the source on disk is byte-identical to the round's starting state ✓ (verified by `diff` and by two consecutive drift checks ✓), so no canonical rebuild and no evidence regeneration were needed ✓.

### The sweep (every variant measured on its own build, every regression reverted)

| member | variant tried | result |
|---|---|---|
| `?GetMerchantMarineDeciSpeed` | the loop-body accumulator roles swapped | 53 → **46** ✗ |
| `?GetMerchantMarineDeciSpeed` | both accumulators `short` | → 21 ✗ |
| `?GetMerchantMarineDeciSpeed` | `count` short / `sum` short | → 47 ✗ |
| `?GetMerchantMarineDeciSpeed` | `v` and `w` short | → 21 ✗ |
| `?GetMerchantMarineDeciSpeed` | `long sum` / `long count` | → 47 ✗ |
| `?GetMerchantMarineDeciSpeed` | the product in a temporary | byte-neutral ✗ |
| `?GetMerchantMarineDeciSpeed` | the explicit `(short)` cast dropped | → 46 ✗ (and the **neighbour** `?GetMerchantMarineAverageCargoHold` fell 87 → 56 ✗ — the window effect of a shifted layout ✓) |
| `?GetOrderByMaterial` | `prod`/`idx` swapped | 16 → 12 ✗ |
| `?MaxOrder` | `idx`/`prod` swapped | byte-neutral ✗ |
| `?MaxOrder` | `max`/`info` swapped | byte-neutral ✗ |
| `?PredictedNeeds@TCity` | `pop`/`s`/`s2` swapped | byte-neutral ✗ |
| `?GetProductCost` | `costType` hoisted to the function scope | byte-neutral ✗ |
| `?Eat` | the scalars declared **before** the arrays | byte-neutral ✗ — VC5's frame layout is **not** source-orderable (the target's frame puts the scalars at F+0x00..F+0x1c and the arrays above ✓, ours puts them the other way ✓) |
| `?PickRandomMerchantVictims` | `victimsLeft = 0` (the semantic fix ✓) | 19 → 14 ✗ |
| `?PickRandomMerchantVictims` | + both counters `short` | → 17 ✗ |

⇒ **The declaration-order lever does not generalise beyond `?GetMerchantMarineDeciSpeed`** ✓ — in the other members the decisive difference is the target's **extra `push ecx` plus a higher register pressure** ✓ (the wall already recorded ✓), and the frame layout of `?Eat` is not reachable from the source ✓.

### A real transcription bug found in `?PickRandomMerchantVictims` (not shipped — it costs bytes)

The target's accumulator is zeroed in the dead-`ECX` slot (`mov [esp+0x10], esi` ✓) and grows by `maxCount` (`add edx,eax` ✓ / `mov [esp+0x10],edx` ✓), so it starts at **zero** ✓. Our source has `int victimsLeft = count;` ✓ — which makes `if (victimsLeft >= count) break;` fire on the first iteration ✓, i.e. **our version of the function does nothing at all** ✓. The semantically correct form (`int victimsLeft = 0;` ✓ plus `short capacity` / `short victimsLeft` ✓ to match the target's 16-bit adds ✓) is **2–5 bytes cheaper in score** ✓, so by the module's rule (keep only forward moves ✓) it was **not shipped** ✓ — it is banked in `prepared/round40-decl-sweep/NOTE.md` ✓ with the exact spelling ✓ for the owner to decide ✓.

### Walls re-confirmed (not re-attempted)

`?GetAvailableCost`'s argument register ✓, `?GetMaxCost`'s last four bytes ✓, the four callee-saved-register members ✓ — and `?GetMerchantMarineAverageCargoHold`'s 7-byte gap ✓: the target's `mov eax,1` against our `mov ax,1` ✓ — VC5 narrows a **constant** return value ✓, and dropping the explicit `(short)` cast is byte-neutral ✓ (the truncation is still emitted ✓).

### End-of-round integrity check and header sweep

The source on disk was **not changed** ✓ ⇒ the canonical `ucty-a`/`ucty-b` and the canonical evidence stay as they are ✓ (81 exact ✓, 6658 equal bytes ✓, data 121/121 ✓, a==b ✓, audit clean ✓). The drift checker was run **twice** ✓ (both report **"ucity UCity.obj OK"** ✓) after the last revert ✓ and at the end ✓. The headers were swept: the only extra declaration is the unused `struct TCeilChain` ✓ (adopted baseline ✓) and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 41 (the agenda's round 40) — TWO CORRECTNESS FIXES shipped (the target's semantics win over the byte proxy): `?PickRandomMerchantVictims` and `?SetOrderCosts` — 81 exact, object total **6647** (−11, deliberately)

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓ (the adopted baseline: 81/108 exact, object total 6658, a==b, audit clean ✓). **Two members changed** ✓ — both are **semantic corrections** ✓, not byte wins ✓ — and the object total therefore moves **down** by 11 bytes ✓ (as the owner's rule refinement requires: the byte score is a proxy ✓, the target's instructions are the ground truth ✓).

### Fix 1 — `?PickRandomMerchantVictims`: the accumulator starts at ZERO, and `capacity` is a short

The target zeroes the dead-`ECX` slot (`mov [esp+0x10], esi` ✓ with `esi = 0` ✓) and grows it by `maxCount` (`mov edx,[esp+0x14]` ✓ / `add edx,eax` ✓ / `mov [esp+0x10],edx` ✓), so its accumulator starts at **zero** ✓; the final comparison is `mov eax,[esp+0x10]; mov ecx,[esp+0x18]; cmp ax,cx` ✓ (16-bit ✓). Our source had `int victimsLeft = count;` ✓ — which makes `if (victimsLeft >= count) break;` fire on the **first** iteration ✓, i.e. **our version of the function did nothing at all** ✓.

The shipped form follows the target's own widths ✓:

```cpp
    short capacity = 0;          // the target's 16-bit `add ebp,dx` / `dec ebp` / `test bp,bp`
    ...
    int victimsLeft = 0;         // the target's 32-bit `add edx,eax` + dword store
```

⇒ **byte delta: 19 → 10 / 267** (first difference 0, differing 248 → 257 ✓) — **−9 bytes** ✓ on the member and on the object total ✓. Measured alternatives: `short victimsLeft` as well (**17/267** ✓ — but a short accumulator wraps, which the target's 32-bit accumulation does not ✓) ⇒ the `int` form was shipped ✓.

### Fix 2 — `?SetOrderCosts`: the start index was a bitwise AND with a boolean

The target computes `start = (mode == 0) ? gFirstArmyOrder : ((mode == 1) ? gFirstShipOrder : 0)` ✓ — the `dec dx; neg dx; sbb edx,edx; not edx; and edx,eax` sequence is VC5's sign-mask for `(mode - 1 == 0)` ✓. Our source had `start = gFirstShipOrder & (mode - 1 == 0);` ✓ — a bitwise AND with a boolean, i.e. **the low bit of `gFirstShipOrder`** ✓ — garbage ✓.

Shipped:

```cpp
    else
        start = gFirstShipOrder & -(mode - 1 == 0);
```

(the mask form ✓ — it is the target's own `and` ✓, and it also keeps the member's first difference at byte 2 ✓ where the `else if (mode == 1)` spelling moves it to 5 ✓).

⇒ **byte delta: 14 → 12 / 121** (first difference 2, differing 107 → 109 ✓) — **−2 bytes** ✓.

### The definition-order lever is INERT in this module ✓

The mechanism the owner describes (the position of the compiler's **static-initialisation guards**) needs guarded file-scope statics ✓ or file-scope static functions that could be inlined ✓. This module has only `static short gFirstArmyOrder` ✓, `static short gFirstShipOrder` ✓ (zero-initialised ✓ ⇒ no guard ✓) and `static const short kCostWeight[4]` ✓ (constant-initialised ⇒ in `.rdata` ✓, no guard ✓) — and **no file-scope static functions** ✓ (the helpers live in `host.cpp` ✓, a different translation unit ✓ ⇒ no inlining ✓).

Measured anyway ✓: moving the **definition** of `?SetOrderCosts` to the end of the file ✓ → its own window unchanged (**12/121** ✓); moving `?GetMaxCost` to the end ✓ → `?GetMaxCost` **143/147** ✓ and `?GetAvailableCost` **131/239** ✓ both unchanged ✓ ⇒ **no member moved** ✓ ⇒ the lever does not apply here ✓ ⇒ parked ✓.

### Other members checked for the same class of bug ✓

`?TransferWorst` (the loop bound `i <= 3` ✓ and the `count > 0` guard ✓ match the target's `cmp edi,3; jle` ✓ and `cmp dx,bx; jle` ✓), `?AdjustUnavailableCost` (the `field6_` window ✓ and the `Helper636300` test ✓ match ✓), `?PredictedNeeds@TCity` / `?PredictedNeeds@TPopulationMgr` ✓, `?MaxOrder` (the `field6_` window ✓ and the `Helper636300(2,prod) == 0` test ✓ match ✓), `?SetQuantity` ✓, `?GetCost@TProductionOrder` ✓ — all consistent with the target's instructions ✓ ⇒ no further semantic defects found ✓.

### End-of-round integrity check and header sweep

The source on disk was rebuilt into the canonical `ucty-a`/`ucty-b` (two clean builds ≥3 s apart ✓), the evidence regenerated into the canonical paths ✓ (`ucty-{a,b}.json` ✓, `ucty-{a,b}-public.json` ✓, `reports-ucty-{a,b}/` with 121 reports each ✓, `input_audit_ucty_{private,public}.json` ✓ — 3 source files ✓, 0 byte arrays ✓, 0 hex strings ✓, 0 number arrays ✓, 0 inline asm ✓, 0 sequences found in the reference ✓), and the drift checker reports **"ucity UCity.obj OK"** ✓ (run twice at the end ✓). The headers were swept: the only extra declaration is the unused `struct TCeilChain` ✓ (adopted baseline ✓) and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 42 (the agenda's round 41) — the SEMANTIC AUDIT: **two more behavioural defects found and fixed** (`?AddTransportedItems` ×2 ✓, `?TryToUseFreeStuff` ✓) — 81 exact, object total **6644** (−3 net: +10 and −13)

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓ (the adopted baseline: 81/108 exact, object total 6647, a==b, audit clean ✓). **Two members changed** ✓ — one correctness fix that is **also** a byte win ✓ (+10 ✓) and one correctness fix that costs bytes ✓ (−13 ✓).

### The per-member semantic audit (what the TARGET computes vs what WE compute)

| member | what the target computes | what we compute | verdict |
|---|---|---|---|
| `?AddTransportedItems(short*)` | 28 iterations ✓; `moved = min(v, have)` ✓; `field230_[i] -= moved` ✓; `stocks_[i] += v - moved` ✓; then **zeroes `stocks_[25],[26],[24],[27],[23]`** (offsets 0x12e,0x130,0x12c,0x132,0x12a ✓) | the same loop ✓ but **zeroes `field1f8_[19],[20],[22],[21],[17]`** — `field1f8_` is at **+0x1f8** ✓, a different array entirely ✗ | **DEFECT — FIXED ✓** (39 → **49/105** ✓, **+10** ✓, the first difference stays at 1 ✓) |
| `?AddTransportedItems()` | the same, plus the helper `Helper508a10` is called **three** times per iteration ✓ (the compare ✓, the else branch ✓, the final `v` ✓) and the `have` load comes **before** the call ✓ (the base register is `&field230_[0]` ✓) | two calls ✓ (the else branch reuses `v` ✓) and the call comes first ✓ | the size/offset defect fixed ✓ (same ✓); the third call and the load order are **behaviourally equivalent if the helper is pure** ✓ — reproducing them costs 12 and 14 bytes ✗ ⇒ **not shipped** ✓, recorded ✓ |
| `?CreateShips` | `ok` = (the helper is 0 or 1 ✓); `v214(0,…)` when ok ✓, `v214(1,…)` otherwise ✓; `field10_[type] += count` ✓; `count` iterations of `GetSomething`/`Helper597bd0` ✓; `SendEvent(9,…)` ✓ | identical ✓ | **CLEARED ✓** |
| `?BorrowOrderCosts` | `result = 1` ✓; `order->field8_ != 0` ⇒ return 0 ✓; `missing[28]` zeroed with `rep stosd` ✓; the four special cost types **0xf, 0xc, 0xb, 0x10** ✓ in that order ✓; `avail < info/3` ✓ (a signed division ✓); `avail < info` ⇒ `field230_[type] > 0` fails ✓ else `missing[type] = info - avail` ✓; the `costType >= 0x1c` branch fails when `avail < info` ✓ | identical ✓ | **CLEARED ✓** |
| `?DamageUnits` | `denom = Method5007b0()` ✓ **before** the `field164_ == 0` check ✓ (MessageBox + Break ✓); the iterator built with `field4_ = field164_` ✓; `total = a + b` ⇒ break if ≤ 0 ✓; `0.3f * -500.0f` for `a > 0` ✓, `0.5f * -500.0f` for `b > 0` ✓; `field34_ <= 0` ⇒ v12 + Free ✓ | identical ✓ | **CLEARED ✓** |
| `?TryToUseFreeStuff` | `!power_` ⇒ return ✓; `field210_ && gPhaseMgr->field10_ == 0` ✓; the flag is a **word** from `gSimMgr->fieldac_` stored as a byte ✓; the `orders_[…]->field1a_` stores in the order **0,1,4,2,3,5,6,7,8,9** ✓ (offsets 0x134,0x138,0x144,0x13c,… ✓); `avail[28]` filled by `GetAvailableCost` ✓; a second **28-short** array zeroed with `rep stosd` ✓ (14 dwords ✓) and indexed by the material index ✓ | the same prologue and stores ✓, but the second array is **`added[16]`** — the material index runs to 27 ⇒ **an out-of-bounds write** ✗✗ | **DEFECT — FIXED ✓** (`added[28]` ✓ ⇒ 38 → **25/523** ✓, **−13** ✓, a correctness fix ✓) |
| `?GetMerchantMarineDeciSpeed` | the product sum in **EBP** ✓, the value sum in the dead-`ECX` slot ✓; the result `(sum*10)/count` ✓ | the same arithmetic ✓, the two accumulators in the opposite registers ✓ | **CLEARED (behaviour)** ✓ — the register roles are a codegen difference only ✓ (thirteen spellings did not move them ✓) |
| `?GetMerchantMarineAverageCargoHold` | the same shape ✓, `(count/2 + sum*10)/count` ✓, and the `count == 0` path returns a **dword** 1 ✓ | the same ✓, but VC5 narrows the constant return to `mov ax,1` ✓ | **CLEARED (behaviour)** ✓ — the 7-byte gap is the narrowing ✓ (a documented wall ✓) |
| `?TransferWorst` | `i <= 3` and `count > 0` ✓; `cur < count` ⇒ transfer `cur` ✓ else transfer `count` ✓; the count lives in the parameter's stack slot ✓ | identical ✓ | **CLEARED ✓** |
| `?AdjustUnavailableCost` | the `field6_` window ✓; `Helper636300(2,prod) == 0` ⇒ fail ✓; the `field6c_[29]` weight ✓; the clamp ✓ | identical ✓ | **CLEARED ✓** |
| `?PredictedNeeds@TCity` / `@TPopulationMgr` | `power_ == 0` ⇒ zeros ✓; `v14()` ✓; the `gSimMgr->field9c_` adjustment ✓; `n = max(0, n)` ✓ via the `sets/dec/and` mask ✓; `(n+1)/2` and `n/2` ✓ | identical ✓ | **CLEARED ✓** |
| `?MaxOrder` | `field18_ == -1` ⇒ 0 ✓; the `field6_` window ✓; `Helper636300(2,prod) == 0` ⇒ 0 ✓; the min over the cost types ✓ | identical ✓ | **CLEARED ✓** |
| `?SetQuantity` | `qty != 0` ⇒ the `MaxOrder` check ✓ (`qty > mx || qty < 0` ⇒ 0 ✓); `qty == 0 && field18_ == -1` ⇒ skip ✓ | identical ✓ (a different branch order ✓) | **CLEARED ✓** |
| `?GetCost@TProductionOrder` | the `0x1c`/`0x1d` special cases ✓; the 4-entry `req[]` scan ✓; the fallback ✓ | identical ✓ | **CLEARED ✓** |
| `?PickRandomMerchantVictims` | the accumulator starts at **zero** ✓ and grows by `maxCount` ✓; `capacity` is a **short** ✓ | fixed in round 41 ✓ | **CLEARED ✓** |
| `?SetOrderCosts` | `start = (mode==0) ? gFirstArmyOrder : ((mode==1) ? gFirstShipOrder : 0)` ✓ (the `dec/neg/sbb/not/and` mask ✓) | fixed in round 41 ✓ | **CLEARED ✓** |

**Not yet audited** (for the next round ✓): `?StartCityPhase` ✓, `?Produce` ✓, `?ICity` ✓, and the rest of `?CalculateEat` ✓ (its 249-of-556-instruction body ✓).

### End-of-round integrity check and header sweep

The source on disk was rebuilt into the canonical `ucty-a`/`ucty-b` (two clean builds ≥3 s apart ✓), the evidence regenerated into the canonical paths ✓ (`ucty-{a,b}.json` ✓, `ucty-{a,b}-public.json` ✓, `reports-ucty-{a,b}/` with 121 reports each ✓, `input_audit_ucty_{private,public}.json` ✓ — 3 source files ✓, 0 byte arrays ✓, 0 hex strings ✓, 0 number arrays ✓, 0 inline asm ✓, 0 sequences found in the reference ✓), and the drift checker reports **"ucity UCity.obj OK"** ✓ (run twice at the end ✓). The headers were swept: the only extra declaration is the unused `struct TCeilChain` ✓ and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 44 (the agenda's round 43) — the audit CONTINUED with the **call-target check**: `?StartCityPhase` 81 → **96/677** (a missing `MaxOrder` call and a wrong `SetQuantity` argument ⇒ FIXED ✓) — 81 exact, object total **6659**

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓. The source changed ⇒ the canonical `ucty-a`/`ucty-b` were rebuilt (≥3 s apart ✓) and the evidence regenerated ✓ (108 compared / **81** exact / 0 missing ✓, **6659** equal bytes ✓, data 121/121 ✓, a==b ✓, audit clean ✓).

### ⚠ A FINDING ABOUT THE METHOD (stated plainly, as required)

**The byte score is NOT a monotone proxy for fidelity ✓.** Two proofs from this module ✓: our `short added[16]` wrote **out of bounds** and scored **better** than the correct 28-short array ✓; our `gFirstShipOrder & (mode - 1 == 0)` took the **low bit of a global** and scored better than the target's mask ✓. ⇒ **the module's own exactness metric can be MAXIMISED BY WRITING WRONG CODE ✓** ⇒ the audit is part of correctness ✓, not polish ✓.

The **call-target check** (`tools/call_targets.py` ✓) adds the mechanical counterpart ✓: **a member can be byte-exact and still call the WRONG function** ✓, because the object comparison masks the call's displacement ✓ ⇒ the call sequences must be verified separately ✓ ⇒ the audit table below now carries a **call-target column** ✓.

### The completed per-member audit (what the TARGET computes / what WE compute / verdict / call targets)

| member | what the target computes | what we compute | verdict | call targets |
|---|---|---|---|---|
| `?AddTransportedItems(short*)` | 28 iterations ✓; `moved = min(v,have)` ✓; `field230_[i] -= moved` ✓; `stocks_[i] += v-moved` ✓; zeroes **stocks_[25],[26],[24],[27],[23]** ✓ | the same, but zeroed **field1f8_[19],[20],[22],[21],[17]** — a different array ✗ | **FIXED ✓** (+10) | MATCH ✓ |
| `?AddTransportedItems()` | the helper `Helper508a10` is called **3×** per iteration ✓ (the else branch re-calls it ✓) | 2× ✓ | behaviourally equivalent ✓ — the helper is a **pure stub** (`return 0` ✓) ⇒ **CLEARED ✓** | MISMATCH 2/3 (recorded ✓) |
| `?CreateShips` | `ok` = the helper is 0 or 1 ✓; `v214` and `GetSomething` called **directly** ✓ | the same ✓, but `power_->v214` is **virtual** ⇒ an indirect call ✗ | the **declaration** is wrong ⇒ OPEN (the decls' virtual/non-virtual mismatch ✓ — the layout is at risk ✓) | MISMATCH 4/5 (recorded ✓) |
| `?BorrowOrderCosts` | the four special cost types 0xf,0xc,0xb,0x10 ✓; `avail < info/3` ✓; `missing[type] = info-avail` ✓; the ≥0x1c branch fails when `avail < info` ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?DamageUnits` | `denom` before the `field164_` check ✓; `total = a+b` ⇒ break ✓; 0.3f/0.5f × −500 ✓; `field34_ <= 0` ⇒ v12+Free ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?TryToUseFreeStuff` | the `orders_[]` store order **0,1,4,2,3,…** ✓; a **28-short** array zeroed with `rep stosd` ✓, indexed by the material index ✓ | `added[16]` ⇒ an **out-of-bounds write** ✗ | **FIXED ✓** (−13) | MATCH ✓ |
| `?ICity` | the bounds 45/45/31/45/31/35/28/35/28 ✓; `field268_[45]` ✓; the `orders_[]` store order ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?StartCityPhase` | the sum reads **`pop_->pool2_->workers_[i]`** ✓; the second wants-loop calls **`MaxOrder` twice** ✓ and sets the quantity to **`MaxOrder(0)`** ✓ | the sum read `gPhaseMgr->field36_[i]` ✗; the loop called `MaxOrder` once ✓ and set `min(wants,mx)` ✗ | **FIXED ✓** twice (+14 and +1 ✓) | MATCH ✓ (was 9/10 ✓) |
| `?Produce` | the cost loop ✓; the ranges 0–9 / 10–13 / 0x19–0x1e ✓; `warehouse[product]` ✓; `pool->workers_[product]` ✓; the region = `field10_ + 0x16 + field1bc_*40` ✓; `HasEvent(8,…)` ⇒ `field38_ = 100` ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?CalculateEat` | the four 6-element output arrays ✓; the 28-element result array ✓; `acc[6]` ✓; the `stocks_` indices ✓; the chain calls **Method500850 ×3 AND Method5007b0 ×3** ✓; the chain makes **exactly 13 calls** ✓ (the whole tail is call-free ✓); the per-resource takes land in the **same 6-short array** as `s7`/`s5` ✓ (frame+0x48..0x53 ✓: takes at [0..3] ✓, **s7 at [4]** ✓, **s5 at [5]** ✓) | the same, but **seven `Method500850` calls and never `Method5007b0`** ✗ (FIXED in round 46 ✓); a **14th, invented call** (the `probe`) ✗; the takes went into a **separate `taken[4]` array** ✗ | **FIXED ✓** twice: the chain mapping (round 46 ✓) and **the extra call + the array merge** (this round ✓) ⇒ the call sequence now matches **call for call** ✓ | **MATCH 13/13 ✓** (was 14/13 ✓) |
| `?GetMerchantMarineDeciSpeed` | the product sum in EBP ✓, the value sum in the slot ✓; `(sum*10)/count` ✓ | the same arithmetic ✓, the roles swapped ✓ | **CLEARED (behaviour)** ✓ | MATCH ✓ |
| `?GetMerchantMarineAverageCargoHold` | the same shape ✓; the `count == 0` path returns a **dword** 1 ✓ | VC5 narrows it to `mov ax,1` ✓ | **CLEARED (behaviour)** ✓ | MATCH ✓ |
| `?TransferWorst` | `i <= 3` ✓; `cur < count` ⇒ transfer `cur` ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?AdjustUnavailableCost` | the `field6_` window ✓; `Helper636300(2,prod) == 0` ⇒ fail ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?PredictedNeeds@TCity` / `@TPopulationMgr` | `power_ == 0` ⇒ zeros ✓; `n = max(0,n)` via the `sets/dec/and` mask ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?MaxOrder` | the `field6_` window ✓; `Helper636300(2,prod) == 0` ⇒ 0 ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?SetQuantity` | `qty != 0` ⇒ the `MaxOrder` check ✓; `qty == 0 && field18_ == -1` ⇒ skip ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?GetCost@TProductionOrder` | the 0x1c/0x1d cases ✓; the 4-entry `req[]` scan ✓ | identical ✓ | **CLEARED ✓** | MATCH ✓ |
| `?PickRandomMerchantVictims` | the accumulator starts at **zero** ✓ and grows by `maxCount` ✓; `capacity` is a **short** ✓ | fixed in round 41 ✓ | **CLEARED ✓** | MATCH ✓ |
| `?SetOrderCosts` | `start = (mode==0) ? gFirstArmyOrder : ((mode==1) ? gFirstShipOrder : 0)` ✓ | fixed in round 41 ✓ | **CLEARED ✓** | MATCH ✓ |
| `?GetAvailableCost` / `?GetMaxCost` / `?DeductCost` | the 16-bit type register ✓; the `idx` as a variable ✓; the 16-bit accumulator ✓ | identical ✓ (the register roles are walls ✓) | **CLEARED ✓** | MATCH ✓ |

⇒ **20 of the 23 audited members match the target's call sequence ✓**; the three mismatches are recorded above ✓ (one is behaviourally equivalent ✓ — the pure stub ✓; two are OPEN ✓).

### End-of-round integrity check and header sweep

The drift checker reports **"ucity UCity.obj OK"** ✓ (run at the start ✓, after the last revert ✓ and twice at the end ✓). The headers were swept: the only extra declaration is the unused `struct TCeilChain` ✓ and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 45 (the agenda's round 43, continued) — the **virtual-vs-direct sweep over all 108 members** with `tools/call_targets.py`: 4 real call-sequence mismatches remain (all recorded, none shipped — no guess) — 81 exact, object total 6659 (unchanged)

Start-of-round integrity check: **"ucity UCity.obj OK"** ✓. **The source on disk was not changed** ✓ (every experiment was reverted ✓ and the drift checker confirms the source still compiles to the canonical `build-a` object ✓ ⇒ no canonical rebuild and no evidence regeneration were needed ✓).

### The sweep (all 108 code members, the candidate's calls vs the target's)

`tools/call_targets.py` was run over **every** member ✓: 108 compared ✓, 9 reported mismatches ✓ — of which **5 are classifier false positives** ✓ (the five `??_G<City>` deleting destructors ✓: the tool classifies the target's callee at `0x4071bc` → `0x4d8180` as a "constructor" ✓, but that address is **TCity's destructor** ✓ — the same function our candidate calls ✓ ⇒ the counts agree ✓ 2/2 ✓ and only the heuristic label differs ✓).

| member | cand / target | verdict |
|---|---|---|
| `?CreateShips@TCity` | **4 / 5** | **OPEN** ✓ — the target's two `v214` calls are **indirect** ✓ (exactly like ours ✓ ⇒ `v214` **is** virtual in the target ✓ ⇒ our `decls.h` is right ✓), but the target has **two more direct calls** ✓ ⇒ our source reaches the same behaviour by a different call structure ✗ ⇒ the identities of `0x40604b` and `0x4057c2` must be established before any change ✓ |
| `?AddTransportedItems@TCity@@UAEXXZ` | 2 / 3 | **CLEARED** ✓ (the pure stub ✓ — round 42 ✓) |
| `?CalculateEat@TCity` | **14 / 13** | **OPEN** ✓ — the chain calls `Method500850` ×3 and **`Method5007b0` ×3** ✓; we call `Method500850` ×7 and never `Method5007b0` ✓ ⇒ the chain mapping is not decoded ⇒ **no speculative change** ✓ |
| `?Eat@TCity` | **16 / 14** | **OPEN** ✓ — we construct **five** `CString`s (via the message events ✓) where the target constructs **three** ✓ ⇒ our event construction differs ✓ ⇒ the object-level lens again ✓ |
| the five `??_G<…>` deleting destructors | 2 / 2 | **FALSE POSITIVES** ✓ (the classifier's label ✓, not a call difference ✓) |

### What the virtual/direct investigation established (and what it did NOT)

- The target's `?CreateShips` calls `power_->v214` **through the vtable** ✓ (the two `call dword ptr [edx+0x358]` sites ✓) ⇒ `v214` **is** virtual in the target ✓ ⇒ our `virtual void v214(short,short,short);` ✓ is **correct** ✓ ⇒ the experiment that made it non-virtual (which closed `?CreateShips` 4/5 → 5/5 ✓ but broke `?Produce` 21/21 → 25/21 ✗ and cost −4 bytes ✓) was **reverted** ✓ ✓.
- The **static-type lever does not work in VC5** ✓: a local of the exact type (`TGreatPower *pw = power_;` ✓) and a reference to the exact type (`TGreatPower &pw = *power_;` ✓) are both **byte-neutral** ✓ and both still emit the **indirect** call ✓ ⇒ VC5 does not devirtualise through a member pointer ✓ ⇒ no change shipped ✓.
- The target's `0x5b0b40` (the callee of `?CreateShips`'s extra direct call ✓) appears **nowhere** in the image ✓ ⇒ it is in no vtable ✓ ⇒ it is a **non-virtual** function ✓ ⇒ identifying it is the next step ✓.

### The audit table's final form

The round-44 table stands ✓, updated in round 47 ✓ (23 members ✓: **21 with a MATCHING call sequence** ✓ — `?CalculateEat` joined them ✓ — one cleared-as-equivalent ✓, and **two** OPEN above ✓ — `?CreateShips` and `?Eat` ✓).

### End-of-round integrity check and header sweep

The drift checker reports **"ucity UCity.obj OK"** ✓ (at the start ✓, after every revert ✓ and twice at the end ✓). The headers were swept: the only extra declaration is the unused `struct TCeilChain` ✓ and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓. The canonical builds and the evidence are unchanged from round 44 ✓ (81 exact ✓, 6659 equal bytes ✓, data 121/121 ✓, a==b ✓, audit clean ✓).

## Round 47 (the agenda's round 45) — the CALL FORM decoded: every target callee is a one-instruction `jmp` stub; `?CalculateEat`'s **14th call was ours alone** ⇒ FIXED; the per-resource loop's **real array** found ⇒ FIXED — 81 exact, object total 6655 (−4), the sweep down to **3** mismatches

Start-of-round drift check **OK** ✓ and the **stale-evidence check** ✓ (re-running `tools/module_evidence.py --pad 16` reproduces the stored summary exactly ✓). The source changed ⇒ the canonical `ucty-a`/`ucty-b` were rebuilt (≥3 s apart ✓) and the evidence regenerated ✓.

### Item 1 — the CALL FORM: every target callee is a `jmp` stub ⇒ the call form is NOT a difference (measured, not assumed)

The agenda's new lever says a member can be byte-exact and still call through a different path. **Measured on the target** ✓: every callee the sweep resolves is a **one-instruction `jmp` stub** into the module's own function ✓ —

| target callee | stub → real function | our call |
|---|---|---|
| `0x4020ea` | `jmp 0x501a90` ⇒ **`Helper501a90`** ✓ | direct ✓ |
| `0x405240` | `jmp 0x50cef0` ⇒ **`Helper50cef0`** ✓ | direct ✓ |
| `0x4088a5` | `jmp 0x500850` ⇒ **`Method500850`** ✓ | direct ✓ |
| `0x401811` | `jmp 0x5007b0` ⇒ **`Method5007b0`** ✓ | direct ✓ |
| `0x405a15` | `jmp 0x5993e0` ⇒ **`Helper5993e0`** ✓ | direct ✓ |
| `0x40604b` | `jmp 0x5b0b40` ⇒ a **game function** ✓ | absent ✗ (open ✓) |
| `0x4094c1` | `jmp 0x597bd0` ⇒ **`Helper597bd0`** ✓ | direct ✓ |
| `0x4057c2` | `jmp 0x5aa090` ⇒ a **game function** ✓ | absent ✗ (open ✓) |

⇒ The stub is the **linker's** artifact (the target's helpers live in another object file ✓) ⇒ **our calls already reach the same functions** ✓ ⇒ **the call form is not a source defect and no declaration/definition split is needed** ✓ ⇒ the residual is not a "call form" but the two **absent game calls** ✓ (unchanged ✓). **Measured, recorded ✓** — no guess shipped ✓.

### Item 2 — the call COUNT is a completeness measure ⇒ `?CalculateEat` had **one call too many** ⇒ FIXED

Reading the two lists **element by element** ✓ (the sweep's `--members` mode gives both ✓):

| # | the target's call | ours (before) | ours (now) |
|---|---|---|---|
| 1–6 | `Helper501a90` ×6 ✓ | `Helper501a90` ×6 ✓ | ✓ |
| 7 | `Helper50cef0` ✓ | `Helper50cef0` ✓ | ✓ |
| 8–10 | `Method500850` ×3 ✓ | `Method500850` ×3 ✓ | ✓ |
| 11–13 | `Method5007b0` ×3 ✓ | `Method5007b0` ×3 ✓ | ✓ |
| **14** | **none — the target's tail makes NO call** ✓ | **`Method500850` (the invented `probe`)** ✗ | **removed ✓** |

⇒ The target's whole tail (offsets +567…+1779, 1200 bytes ✓) is **call-free** ✓ ⇒ our 14th call was an **invention** ✓ ⇒ **FIXED ✓** ⇒ the call sequence now matches the target's **call for call** ✓ (the sweep: 13/13 ✓, **zero findings** ✓ — was 14/13 ✓).

⇒ **Why the probe existed** ✓: it was a device to keep the clamp values live **across a call** ✓ ⇒ removing it drops the frame from `0x38` to `0x2c` ✓ ⇒ the frame **moves AWAY** from the target's `0x44` ✓ ⇒ **the frame was never the real lever** ✓ (see item 3 ✓).

### Item 3 — the per-resource loop: the target's `local_c` is ONE 6-short array ⇒ the takes belong in it ⇒ FIXED

The target's frame decoded slot by slot ✓ (with the pushes resolved ✓):

| the target's slot | what it holds |
|---|---|
| entry-0x0c…entry-0x05 | the **four per-resource takes** ✓ (the loop writes them descending ✓) |
| **entry-0x04** | **`s7`** ✓ |
| **entry-0x02** | **`s5`** ✓ |

⇒ the six shorts are **contiguous** ✓ ⇒ the target has **ONE 6-short array** ✓ whose elements are `[0..3]` = the takes ✓, `[4]` = `s7` ✓, `[5]` = `s5` ✓ ⇒ our separate `taken[4]` array was **the wrong object** ✓ ⇒ **FIXED ✓** (the takes now go into `local_c[0..3]` ✓).

⇒ The target's loop shape, fully decoded ✓: the base is **`pop_->pool1_`** ✓ (the `+4` displacement is `workers_` ✓), the index is **16-bit** ✓ (`movsx ecx, ax` ✓), the access is **indexed** ✓ (`[edx + ecx*2 + 4]` ✓) with the base **reloaded from the stack each iteration** ✓ (`mov edx, [esp+0x6c]` ✓), and the clamp is the `sets/dec/and` mask ✓ ✓ — all of which our source already computed ✓ ⇒ **our arithmetic was right** ✓ and only the *object* was wrong ✓ ⇒ the fix is **semantic** ✓, not cosmetic ✓.

⇒ **The LSR was defeated for us, not by us** ✓: our loop was strength-reduced into a pointer walk ✓ (`ebp` decremented by 2 ✓) while the target kept the indexed form ✓ ⇒ the target's base is re-read from memory every iteration ✓ (an **opaque base** ✓). We tried the three ways to reproduce that shape ✓ — a `volatile` base ✓ (−23 bytes ✓), a 16-bit index ✓ (−25 ✓), and `pool1_` as the base with the `+4` displacement ✓ (−34 ✓) ⇒ **every one of them is a byte regression** ⇒ **none shipped** ✓ ⇒ the shape is not reachable without a byte cost the proxy refuses ✓ ⇒ **recorded** ✓.

### The sweep's REAL count with `--members`

**108 members compared ✓ ⇒ 3 mismatches ✓** (was 4 ✓ — `?CalculateEat` joined the matching ones ✓): `?CreateShips` 4/5 ✓, `?AddTransportedItems()` 2/3 ✓, `?Eat` 16/14 ✓. The five `??_G<…>` false positives are gone ✓ (the tool classifies the target's callees by name ✓).

### Per-function deltas

| member | equal/comp | first_difference | differing_bytes | object TOTAL | exact | length changed? | built / target length |
|---|---|---|---|---|---|---|---|
| `?CalculateEat@TCity@@QAEDQAF0000G@Z` | 82/1715 → **78/1719** | 2 | 1633 → **1641** | 6659 → **6655** | 81 | **yes** (+4) | 752 → **736** / 1779 (−1043) |
| every other member | unchanged ✓ | unchanged ✓ | unchanged ✓ | — | — | no ✓ | unchanged ✓ |

⇒ the byte cost is **−4** ✓ (the removed call's encoding + the merged array ✓) and the **call sequence is now exact** ✓ ⇒ **the semantics win** ✓ (the target's semantics are known ✓: 13 calls ✓, call for call ✓).

### The frame against 0x44 — unchanged, and now EXPLAINED

`?CalculateEat` is **`0x2c`** (11 slots ✓) against the target's **`0x44`** (17 ✓) ⇒ **24 bytes / 6 slots** ✓ are the target's untranscribed tail ✓ (its 1200 call-free bytes ✓). The `local_c` merge is **byte-neutral** ✓ (6655 either way ✓) ⇒ the frame's remaining gap is **the untranscribed body** ✓, not a wrong object ✓ ⇒ **the frame is not reachable by shape** ✓ ⇒ recorded ✓.

### End-of-round integrity check and header sweep

The drift checker reports **"ucity UCity.obj OK"** ✓ (at the start ✓, after every revert ✓ and twice at the end ✓). The headers were swept ✓: **`decls.h` is UNCHANGED from the round's start** ✓ — no new declarations ✓ (the `TClampVal`/`TChain` experiments were all reverted ✓).

## Round 46 (the agenda's round 44) — the chain mapping DECODED: `?CalculateEat`'s `s7`/`s8` call the **wrong method** ⇒ FIXED (byte-neutral ✓); the two `?CreateShips` callees identified; the built lengths measured — 81 exact, object total 6659 (unchanged)

Start-of-round drift check **OK** ✓ and the **stale-evidence check** ✓: re-running `tools/module_evidence.py --pad 16` reproduces the stored summary exactly ✓ (81 exact ✓, 6659 equal bytes ✓, data 121/121 ✓, linked 24 ✓). The source changed ⇒ the canonical `ucty-a`/`ucty-b` were rebuilt (≥3 s apart ✓) and the evidence regenerated ✓.

### The sweep after the upstream tool fix (`a5678a4`)

**108 members compared ✓, 9 reported mismatches ✓** — the same nine as before ✓: the fix (`Let a deleting destructor answer a vtable-storing callee` ✓) does **not** remove the five `??_G<…>` findings ✓ ⇒ they remain **false positives** ✓ (proved: the target's callee `0x4071bc → 0x4d8180` **is** TCity's destructor ✓ — the same function our candidate calls ✓; the counts agree 2/2 ✓ and only the classifier's label differs ✓). ⇒ **four real mismatches** ✓ — one cleared ✓, three open ✓.

### Item 2 — the chain mapping: DECODED, and `s7`/`s8` called the WRONG method ✓

Reading the target's chain (offsets +430…+584 ✓) gives the mapping exactly ✓:

| ours | target | note |
|---|---|---|
| `s5 = Method500850()` … `s5 = Method500850() - n` (2 calls ✓) | `call 0x4088a5` twice ✓ | **matches** ✓ (the target re-calls it in the else branch ✓) |
| `s6 = Method500850()` (1 call ✓) | `call 0x4088a5` ✓ | **matches** ✓ |
| `s7 = Method500850()` … `s7 = Method500850() - n` (2 calls ✓) | `call 0x401811` twice ✓ ⇒ **`Method5007b0`** ✗ | **FIXED ✓** |
| `s8 = Method500850()` (1 call ✓) | `call 0x401811` ✓ ⇒ **`Method5007b0`** ✗ | **FIXED ✓** |
| the loop's `probe = Method500850()` | **no call** in the target's loop ✓ | the probe stands in for the **untranscribed** loop body ✓ (removing it drops the frame **0x38 → 0x2c** ✓ — away from the target's 0x44 ✓ ⇒ reverted ✓) |

⇒ **Shipped ✓**: `s7` and `s8` now call **`Method5007b0`** ✓ (`0x401811` ✓) — the target's method ✓ — instead of `Method500850` ✓ ⇒ a **real behavioural fix** ✓ that happens to be **byte-neutral** ✓ (the call encoding is the same length ✓; only the relocation target differs ✓ ⇒ the byte score cannot see it ✓ ⇒ exactly the class of defect the audit exists to catch ✓). The call sequences now agree **call for call** ✓ except for the probe ✓.

⇒ The chain decode also shows the target's per-resource loop reads **`pop_->pool2_` + 4** (the workers_ ✓) and computes `pb[i] = max(0, local_c[i] - n)` ✓, `n += pb[i] - local_c[i]` ✓ — i.e. the target's "local_c" **is** the pool2 workers ✓, while our `local_c[6]` is a *local* array ⇒ that local is our invention ✓ ⇒ **the frame's `local_c` slots are wrong** ✓ ⇒ the route to the frame 0x38 → 0x44 ✓.

### Item 1 — the two extra `?CreateShips` callees, IDENTIFIED

| target callee | what it is |
|---|---|
| `0x40604b` → **`0x5b0b40`** | takes a pointer with `+0xf8` (a TCity-like ✓), reads `power_->field1bc_` ✓, and walks a **global list** (`0x75ccb8` ✓) comparing `+0xc`, `+0x24`, `+0x4c` against that index ✓ — a lookup by the power index ✓ |
| `0x4057c2` → **`0x5aa090`** | reads `gSimMgr->field58_` ✓ (0/1 ✓) and indexes a **global unit table** (`0x75cbe0` ✓) at `+0x2c`/`+0x38` ✓ — the unit-message path ✓ |

⇒ Both are **game functions** our source never calls ✓ ⇒ the target's `?CreateShips` performs **two extra game operations** that our transcription omits ✓ ⇒ a genuine behavioural gap ✓. Their semantics cannot be reconstructed from the module's stand-ins ✓ ⇒ **no guess shipped** ✓ (recorded ✓).

### Item 3 — `?Eat`: five constructions against the target's three ⇒ NOT a source defect ✓

Our two `CStr255` locals (`str1`, `str2`) look dead ✓, yet **removing them drops the call count to 12 against the target's 14** ✓ ⇒ ⇒ they do stand for two real objects in the target ✓ ⇒ ⇒ the surplus comes from our **`TMessageEvent` stand-in's own `CString` member** ✓ (a stub difference ✓, not a logic difference ✓) ⇒ ⇒ **recorded, not "fixed"** ✓ ⇒ the −33 bytes the removal cost were rightly refused ✓.

### The built lengths (the metric the byte score clips)

**101 of 108 members' built lengths differ** from the target's ✓ (only 7 match ✓). The deltas are mostly **positive** ✓ (our code is longer ✓: +2×8, +3×6, +4×4, +5×6, +6, +7×4, +8×5, +9×10, +10×7, +11×4, +12×8, +13×5, +14×6, +15×7, +17, +19, +37, +39 ✓) and a few are negative ✓ (−1027, −35, −22, −19, −18×2, −16, −7×2, −3×3, −2 ✓). The extremes: **`?CalculateEat` built 752 vs the target's 1779 (−1027 ✓ — the untranscribed body ✓)**, `?ICity` 704 vs 739 (−35 ✓), `?Produce` 1264 vs 1227 (+37 ✓), `?Eat` 976 vs 994 (−18 ✓), `?GetAvailableCost` 256 vs 259 (−3 ✓), `?GetMaxCost` 160 vs 159 (+1 ✓).

### The frame against 0x44

`?CalculateEat` unchanged: the shipped **0x38** (14 slots) / 249 instructions against the target's **0x44** (17) / 556 ⇒ the chain decode shows **why** ✓: the target's loop reads the pool2 workers directly ✓ (no `local_c` array ✓) ⇒ our `local_c[6]` is the wrong object ✓ ⇒ the frame's three slots belong elsewhere ✓ ⇒ the aggregate form (the member order is the lever ✓) now has a concrete target ✓.

### End-of-round integrity check and header sweep

The drift checker reports **"ucity UCity.obj OK"** ✓ (at the start ✓, after every revert ✓ and twice at the end ✓). The headers were swept: the only extra declaration is the unused `struct TCeilChain` ✓ and `?SetHeadline` is by-value ✓ — **no stray declarations** ✓.

## Round 12 correction (main session, 2026-12-30): one of the three reported gains was a regression

The round-12 report listed `?AddToWarehouse@TCity` as "39/66 -> 3/66, +36 bytes" — a gain. That number came from a probe, not from the shipped build: in the shipped state the member's **first_difference moved BACKWARD from 26 to 0** (the prologue now diverges), equal bytes fell 38 -> 3 and differing bytes rose 28 -> 63. It is a regression and has been **REVERTED** — `AddToWarehouse` is back at 39/66 with first_difference 26.

The two genuine gains of the round are **KEPT**: `?SetWarehouseItem@TCity` 7/65 -> **45/65** (first_difference 4, differing 59 -> 20) and `?AddWarehouseItem@TCity` 7/65 -> **44/65** (differing 59 -> 21). Canonical builds ucty-a/ucty-b were rebuilt from the corrected source and the evidence regenerated: 108 compared / 76 exact / 0 missing, data 121/121 (13 rows), a==b, audit clean. Object SHAs: ucty-a `?` (see the canonical build-a), ucty-b `?` — the round-12 SHAs in the table above are superseded by this rebuild.

**The lever itself is confirmed** by the two warehouse members: the target sign-extends a short through a SEPARATE INT REGISTER while keeping the short for the 16-bit use — in C++ that is an **int copy of the short taken before the short's other use** (`int taken = take;` placed before `field230_[i] -= take;`, with the copy used in the stocks expression). The `(int)` cast form is inert (VC5 folds it); the named copy is not. It simply does not apply to `AddToWarehouse`'s shape.

**Rule for the next rounds:** every member score must be reported with `equal_unmasked_bytes` AND `first_difference` (and `differing_bytes`). A change that lowers the equal-byte count while the first difference moves BACKWARD is a regression, even if a probe looked better. The evidence tool's per-member reports (`.local/evidence/modules/reports-ucty-{a,b}/`) carry `first_difference` and `differing_bytes` — read them, not just the summary counts.

## Round 13 — `?CalculateEat` transcribed from the target's stream: 68 → **115** eu, built 752 → **1773** of the target's 1779 bytes — 81 exact held, object total 6655 → **6693** (+38)

Start-of-round drift check **OK** ✓ (`hunt_drift.py … ucty-r13-drift0`, throwaway tag ✓). The source changed ⇒ the canonical `ucty-a`/`ucty-b` were rebuilt (two clean builds ✓) and the evidence regenerated ✓; **a == b** member scores identical ✓; **input audit clean** ✓ (3 source files, 0 byte arrays ✓, 0 hex strings ✓, 0 number arrays ✓, 0 inline asm ✓, 0 sequences found in the reference ✓). End-of-round drift **OK** ✓ (run twice: `ucty-r13-end1`, `ucty-r13-end2` ✓).

### The decode (the whole tail was missing; read off `0x4db530..0x4dbc23`, 1779 bytes)

The round-46 chain decode had left `?CalculateEat` with a stand-in tail. This round the complete target body was decoded instruction by instruction and transcribed. The target's structure, fully accounted:

1. **Prologue/preamble** — `sub esp,0x44` (17 slots); `this` at `F+0x04`; `power_` cached in **EBP** at `F+0x28` and kept there across the whole preamble; `flag` is a BYTE at `F+0x03`; `local_c[6]` occupies the frame's LAST 12 bytes (`F+0x38..F+0x43`, two shorts per dword slot) zeroed as three dword stores — **the target DOES have our `local_c[6]`** (round 46's "the local is our invention" was a misread: the loop reads the pool workers as `have` and stores `take` into the frame array).
2. **Zeroing** — `pa, pb, pd, pc` in THAT order (a 6-iteration word loop, zero immediates `mov WORD [x],0`), then `pe` (rep stos, 14 dwords), then the five accumulator slots (`F+0x08, +0x0c, +0x10, +0x14, +0x1c`) — **no sixth accumulator**: the original's `acc[5]` is dead and was never allocated; `half2` later takes the slot (`F+0x18`) that sits between `a17` and `a2122`.
3. **flags&1 branch** — 16-bit loads/stores (`mov dx,WORD [ebx+0x124]` → `mov WORD [slot],dx`), the `stocks_[21]+stocks_[22]` sum computed with a 16-bit ADD and stored as a DWORD (zero-extended).
4. **flags&0x1c branch** — `a20 += H(0x14); a2122 += H(0x16) + H(0x15); a17 += H(0x11); a18 += H(0x12); a19 += H(0x13)` — six **thiscall member calls** (`push arg; mov ecx,ebp; call` — callee cleans; NO `add esp,4`, NO sign-extension of the return at the call site: the raw `eax` is added).
5. **half-block** — a FRESH `power_` read (EDI, after the H-calls — NOT the cached EBP) shared by the null-test, `v14()` and `Helper50cef0()`; the clamp is the **ternary** `n = n - d < 0 ? 0 : n - d` (sets/dec/and, not the branchy if-form our old source had).
6. **The s5–s8 chain** — unchanged from rounds 17/46 (uncached double-calls ✓ 15 calls total ✓) but every `Method500850`/`Method5007b0` call re-reads `power_` from `this` (`mov ecx,[ebx+0xf8]`) — the FIELD, not the cached local; `s4`'s `v14()` uses the CACHED local. `sum = s5 + s7` in EBP; `local_c[5] = s5`, `local_c[4] = s7` stored 16-bit.
7. **The per-resource loop** — `pop_->pool1_->workers_[i90]` INLINE (pool pointer spilled to the dead flags arg slot, re-derived per iteration; no hoisted `p` local); `take = left < 0 ? 0 : (short)left` ternary ✓.
8. **The chain** — `tmp0 = max(0, sum - (short)a2122 - (short)a20)` (the acc reads are 16-BIT sign-extending); `bonus = (field1ec_ * sum) / 100`; `applied` chosen by a **16-bit compare** (`cmp dx,bx`); `spend = tmp0 - applied` spilled into the DEAD FLAGS ARGUMENT SLOT (outside the frame); `c2 = min((short)a20, half1)`, `c4 = min((short)a2122, half2)` (c4 stored INTO a2122's slot); `rem = sum - c4 - c2 - tmp0`; `t4 = min((short)(a2122 - c4), half1 - (short)c2)`; `t5 = min((short)(a20 - c2), half2 - (short)c4)` (t5 stored INTO half2's slot); `rem = 0` if `power_->field210_ && gSimMgr->field7c_ == 0` ✓ (our shipped form ✓).
9. **The real distribution loop** (ours was a no-op stand-in that wrote NOTHING) — for `idx` 0..5, break when `applied == 0 && spend == 0 && rem == 0`; `flag = 1`; want1 `applied` → `pa[idx]` (16-bit min), continue if still hungry; want2 `spend` → `pc[idx]` (cap = `local_c[idx] - pa[idx]`, statement order: store THEN subtract); want3 `rem` → `pb[idx]` (cap = `local_c[idx] - pc[idx] - pa[idx]`, subtract THEN store). The pointer-diff bases (`pa-lc`, `pc-lc`, `pb-lc`) are hoisted into slots/registers — `F+0x30` holds `pb-lc`.
10. **The THEN/ELSE block** (ours was dead h1/h2/h3 code) — `if (power_->field210_ && gSimMgr->field7e_ == 0)`: `need = (short)a18 + (short)a17 + (short)a19`; three guarded writes `pd[3]`, `pd[2]`, `pd[1]` (`m = min(workers[k], need_k)`; write only when `m < workers[k]`; value = ternary-max of `w - distributions - m`; subtraction orders pb,pa,pc / pb,pa,pc / pc,pb,pa as emitted); then the pe[17..19] split: `b17 = min(total, (short)a17)` (32-bit compare), `b18 = min(total - (short)b17, (short)a18)`, `b19 = min(over1 - (short)b18, (short)a19)` — ELSE: `w1/w2/w3` loaded once (three 16-bit loads, one pool derivation), three UNguarded `pd[1..3]` writes with 16-bit mins against `(short)a17 / (short)a18 / (short)a19`, pe[17..19] = the three mins.
11. **The pe[17..22] stores** — `pe[20] = t5 + c2`; `pe[21] = min((short)c4 + (short)t4, (short)stocks_[21])` (stocks_[21] RE-read from `this` after the loop — aliasing ✓); `pe[22] = (t4 + c4) - pe21`; `return flag`.

### Semantic audit (verdicts, per §5)

Every accumulator's initial value, loop trip count/start, branch polarity and operand width was taken from the bytes above before shipping: preamble zeros (5 accs + local_c + flag + four arrays) **CLEARED**; loop trips (6 × zero-loop, 28 pe, 4 pool i90=3..0, ≤6 distribution) **CLEARED**; branch polarities (flags&1, flags&0x1c, field9c_, field210_/field7c_, field210_/field7e_, all min/max directions, guarded-vs-unguarded pd writes) **CLEARED**; the max-forms (sets/dec/and = ternary) **FIXED** in the half-block (was branchy if-form); call count 15/15 **CLEARED** (round 47 held). No guess shipped: every value above is byte-derived.

### The lever that made it match: `Helper501a90` is a TGreatPower MEMBER

The target's six H-calls are `push arg; mov ecx,power_; call stub` with the callee cleaning its own argument — a **thiscall member**, not the free cdecl function our decls declared (ours emitted `push; call; add esp,4`, 3 bytes worse per site and one `mov` missing). Converted in `decls.h` (`short TGreatPower::Helper501a90(short)` — only CalculateEat calls it, so no other member is perturbed) with the host stub converted likewise. Round 14 had measured this conversion on the skeleton body and reverted it (54→46 there); on the full body it is a strict win — recorded so the round-14 note is not misread.

### The three probes (all measured; every number from the shipped canonical builds)

| probe | change | `?CalculateEat` eu / fd / differing | verdict |
|---|---|---|---|
| r13a | full body, free-cdecl H, `int acc[6]`→5 scalars, pa/pb/pd/pc zero order | 68 → **84** / 2 / 1711→1695 | kept (superseded) |
| r13b2 | + `gp->` for the H-calls and the late `field210_` checks, `power_->` for the s5–s8 calls (field re-reads), fresh `p` local in the half-block, explicit `if (idx >= 6) break;` loop shape, **`unsigned short` H return test** | **115** / 2 / 1664 | ushort return REVERTED (emitted `and $0xffff,%eax` ×6 — worse than `movswl`; target extends nothing) |
| r13c = SHIPPED | ushort→short restored; acc decl order `a18,a19,a20,a17,half2,a2122,half1` | **115** / 2 / **1664** | SHIPPED |

**Before → after (all three numbers, object level):** `?CalculateEat` equal_unmasked **78 → 116**, first_difference **2 → 2** (NOT backward — the frame immediate still differs, see below), differing **1711 → 1664**; built length **752 → 1773** against the target's 1779 (−6). Object total **6655 → 6693** (+38 bytes equal; total eu 6986 → 7033, +47). **81/108 exact held ✓ — zero exact-member regressions** (all 108 members compared a==b; the only other changed row is the `classTProductionOrder` data row's differing_bytes 8→7, eu unchanged — an object-layout side effect, not a member regression). Canonical object SHAs: ucty-a `f4c8938a9764b93b…`, ucty-b `75e1ed3eb98e250e…`. Source digests at ship: UCity.cpp `7791b9a2d653653bf0570ed4a741ab4e`, host.cpp `29b2c7613a7f4de9f6bce223bcbb37dc`, decls.h `54753bcb85507e817411953b33873ab4` (hashes taken before AND after every build; unchanged ✓).

### What remains (the frame, precisely)

The built frame is `sub esp,0x4c` (**19 slots**) against the target's **17**; fd is the frame immediate, so the member cannot pass byte 2 until this lands. The two extra slots are identified: (1) our `applied`/`spend` each take a frame slot — the target keeps `applied` in **a20's dead slot** (a20 cached into ESI before applied's store) and `spend` in the **dead flags argument slot**; our compiler instead reused a20's slot for `c2` and spilled `spend` into the frame; (2) our `pc-lc`/`(short)c4` spills land differently (`F+0x34`/`F+0x38` vs the target's `t4` at `F+0x2c` and `(short)c4` at `F+0x34`). Known instruction-level residuals inside an otherwise aligned body, ordered by size: the flags&1 branch stores 16-bit in the target but `movswl`+dword in ours (the acc object type that produces a 16-bit store into a zeroed dword slot AND dword adds in the helper branch is not expressible with uniform `int` or `unsigned short` accs — unresolveable from pure C++ this round, ~20 bytes); the helper-call returns are sign-extended at our call sites (`movswl`, 3 B ×6) where the target adds raw `eax` (only an `int`-declared return reproduces, but then H(0x16)'s `mov di,ax` 16-bit take is unreachable — the target's two shapes are mutually inconsistent under any single declared return type we tried); `gp`/`this` slot offsets differ by the slot-count shift; the THEN pd[2]/pd[1] subtrahend evaluation order (scheduler). These are recorded, not ground further this round.

### Walls re-confirmed (not re-attempted)

GetMaxCost's last four bytes; GetAvailableCost's argument register; Eat's frame layout; Eat's five-vs-three constructions (stub difference); the declaration-order lever beyond GetMerchantMarineDeciSpeed. The round-12 rule was followed: every score above carries equal_unmasked AND first_difference AND differing_bytes.

## Round 14 (the lane's next round after the round-13 tail transcription — not the old-numbering Round 14 above) — the frame probe cycle Round 13 queued: the flags-parameter reuse shipped (`?CalculateEat` 116 → **126**, object total 6693 → **6703**); the a20-slot coalescing walled — 81 exact held

Start-of-round integrity: shipped digests reproduced exactly (UCity.cpp `7791b9a2…`, host.cpp `29b2c761…`, decls.h `54753bcb…`) ✓, start drift **OK** (`ucty-r14-start0`, throwaway tag ✓), baseline re-measured fresh (CalculateEat object eu **116**/1715, fd 2, object-differing 1599; object total 6693; 81 exact ✓ — identical to the stored evidence).

### The slot maps, decoded (push-aware, both sides; F = esp after the sub)

The frame story was re-derived from the bytes before probing, and **round 13's claim (1) is hereby corrected**: our `applied` did **not** take its own frame slot — it already shares `a2122`'s dead slot (F+0x18, a2122 cached in ESI). Only `spend` took a frame slot. The verified maps:

| F-slot | TARGET (0x44 = 17) | CANDIDATE (0x4c = 19) |
|---|---|---|
| +03 | flag byte | flag byte |
| +04 | `this` | a19 |
| +08 / +0c / +10 | a18 / a19 / a20 → **applied** | a17 / a18 / a20 → c2 |
| +14 | a17 | `this` |
| +18 | half2 → **t5** | a2122 → applied |
| +1c | a2122 → c4 | half1 → c4 |
| +20 | half1 → loop counter | half2 → idx |
| +24 | **c2** | gp |
| +28 | gp | **t5** (fresh — target reuses half2's) |
| +2c | t4 | t4 |
| +30 | one ptr-diff | **spend** (frame — target: the flags ARG slot) |
| +34 | (short)t4 spill | pb-lc diff |
| +38 / +3c | local_c[0..3] | pc-lc diff / t5-operand spill |
| +40..+4b | local_c[4..5] (to +43) | local_c[0..5] (three dwords) |

Net gap drivers: `spend` in-frame (+1, target: `mov dword [esp+0x6c],eax` = the dead **flags argument slot**, which the loop then mutates as `spend -= pe[i]`), t5 fresh (+1), two ptr-diff spills vs the target's one (+2), minus c2 coalesced (−1). Both sides verified against the target's chain: `applied` stored at [esp+0x20] (a20's slot, a20 cached in ESI at +0x293), `spend` at [esp+0x6c] (+0x2e6).

### The probes (each measured on its own build; every number from the fresh object vs the shipped canonical)

| probe | build | change | `?CalculateEat` eu / fd / obj-differing | object total | frame | verdict |
|---|---|---|---|---|---|---|
| baseline (round 13) | — | — | 116 / 2 / 1599 | 6693 | 0x4c | — |
| **A** — `applied` merged into `a20`'s variable (c2/c4/t4/t5 hoisted before the store; lifetime-based reuse) | ucty-r14a | frame 0x4c → **0x40** (overshoot), length 1773 → 1760 | **116 / 2 / 1599** (nothing moved) | 6693 | **0x40** ✗ | **inert, reverted** — fd did not advance and the frame moved AWAY from the target's 0x44 |
| **B** — `spend` written into the dead `flags` parameter (`flags = tmp0 - applied;`) | ucty-r14b | the spend store lands at `[esp+0x74]` = the flags ARG slot (the target's form); loop carries spend in DX with `test dx,dx` (16-bit ✓ = the target's `test di,di`), `movsx` clamp views and a 32-bit `sub edx,ecx` ✓ | **126 / 2 / 1589** (+10) | **6703** (+10) | 0x4c | **ACCEPTED** |
| **C** — A applied on top of B (both coalescings together) | ucty-r14c | the reorder costs the aligned bytes | 109 / 2 / 1606 (−17 vs B) | 6686 | — | **rejected**, reverted to B |
| **D** — the banked warehouse lever applied at `?TryToUseFreeStuff` (the target widens `p` ONCE — `movsx edi,ax` at +0x14f/+0x0f6, `-1` default as `or eax,-1` — verified from the disassembly first) | ucty-r14d | `short p` → `int p` ×3 | 25 → **18** (−7) | 6703 → 6696 | — | **rejected**, reverted (the spelling does not reproduce the single-widening shape; recorded) |

### Why B is a semantics alignment, not a gamble (§5 audit)

The `flags` parameter is read (`& 1`, `& 0x1c`) strictly before the reassignment; every later use is a 16-bit view (`test dx,dx`, `movsx ebp,dx` for the clamp) or re-widened, and VC5 stores the full dword of the int subtraction at the slot (lazy truncation). The **target's own spend test is 16-bit** (`test di,di` at +0x3a8) — our previous `int spend` spelled a **32-bit** test (`test edx,edx`), which diverges from the target exactly when spend ≥ 0x10000 (then `spend != 0` is true while the target's 16-bit test is false). The `unsigned short` parameter reproduces the target's behavior in that corner ⇒ the change moves our semantics **toward the bytes** while also gaining +10 (the same class as round 41's fixes, though here bytes came along). All 108 members re-measured on the probe build: **only `?CalculateEat`'s row moved** (object total +10 is entirely this member; exact 81 held).

### The frame after the accepted change — mapped, and walled

`fd` remains at **byte 2** (the frame immediate): the built frame is still `sub esp,0x4c` (19 slots) against the target's 17. When spend moved to the arg slot, VC5 conserved the total: `applied` re-homed to a fresh slot (F+0x24) and `rem` pulled INTO the frame (F+0x08). The remaining 2-slot gap maps to: (1) `applied`'s fresh slot — the target coalesces it into `a20`'s, and probe A/C measured that placement as unreachable from source (**wall**: VC5 chooses *which* dead acc slot to coalesce into; the lifetime-merge spelling is byte-inert alone and −17 on top of B); (2) `t5`'s fresh slot (target: half2's — no source lever found); (3) two ptr-diff spills vs the target's one (loop-setup register pressure; no source lever identified). Recorded, not ground further.

### Canonical rebuild, evidence, audit, drift

The source changed ⇒ the canonical `ucty-a`/`ucty-b` were rebuilt (two clean builds ≥3 s apart ✓) and the evidence regenerated into the canonical paths ✓ (`ucty-{a,b}.json`, `ucty-{a,b}-public.json`, `reports-ucty-{a,b}/` with 121 reports each ✓): **81/108 exact** ✓, object **6703**/14598 equal bytes ✓, linked 24 ✓, data 121/121 ✓. **a == b**: 0 member-score differences, identical 121-member sets ✓. Input audit regenerated ✓ — 3 source files, 0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 sequences found in the reference, 5/5 string literals in the reference, 0 placeholder markers. End-of-round drift **OK twice** (`ucty-r14-end1`, `ucty-r14-end2` ✓). Canonical object SHAs: ucty-a `8085c7f7a3976a1613729707288b906689ced9b96d3c62e915ac4c4c3e934b70`, ucty-b `798ff02f4e219a84e90fcfa16f36b47054a578394847fee634f1ce29188be5bc`. Source digests at ship: UCity.cpp `7bbb59dc89ed7f5794e112d3a8450ecf`, host.cpp `29b2c7613a7f4de9f6bce223bcbb37dc` (unchanged ✓), decls.h `54753bcb85507e817411953b33873ab4` (unchanged ✓ — header sweep clean, no stray declarations ✓).

`?CalculateEat` after this round: object eu **126**/1715, fd 2, linked differing 1664 → **1654**, built 1774 (linked-stripped) against the target's 1778. The member's length changed (+1 built, +3 object-symbol) — judged on the object total, which ROSE (+10) ⇒ a genuine forward move per the round-26 measurement rule ✓.

### Walls re-confirmed (not re-attempted)

GetMaxCost's last four bytes; GetAvailableCost's argument register; Eat's frame layout; the declaration-order lever beyond GetMerchantMarineDeciSpeed; ushort helper-return (round 13); **NEW: the `applied`-into-`a20`'s-slot coalescing (probe A inert + overshoot, probe C −17 — the acc-slot choice is the allocator's, not the source's)**; **NEW: the warehouse int-copy lever at `?TryToUseFreeStuff` (the target's single-widening shape verified in the bytes, the int-p spelling measured −7)**; the `?AddTransportedItems()` call-structure wall stands (its `movsx ebx,ax` int-copy hit was not probed — it sits inside the recorded three-revert wall).

## Round 15 (the lane's REPEAT round — NOT the old-numbering Round 15 above) — `?AddTransportedItems@TCity@@UAEXPAF@Z` decoded to one residual (the anchor); 81 exact held, no member changed

Start-of-round integrity: drift **OK** (`ucty-r15-start0`, throwaway tag ✓); source digests = the round-14 ship record exactly (UCity.cpp `7bbb59dc89ed7f5794e112d3a8450ecf`, host.cpp `29b2c7613a7f4de9f6bce223bcbb37dc`, decls.h `54753bcb85507e817411953b33873ab4` ✓); canonical evidence re-read fresh: **81/108 exact**, the non-exact list re-ordered by differing bytes (27 members). zai quota checked before starting (89.2 % headroom, pace 114 % ✓).

### Scope item 2 — the warehouse residuals are GONE (verified, not assumed)

The round brief named `?SetWarehouseItem` 45/65 and `?AddWarehouseItem` 44/65 as residuals to probe. The canonical evidence shows **all four warehouse members exact**: `?AddToWarehouse` 66/66, `?GetWarehouseItem` 16/16, `?SetWarehouseItem` 65/65, `?AddWarehouseItem` 65/65 (exact_outside_masks = true, built = target, fd none). They closed in the earlier banked-lever round; there is no residual and nothing to probe. The brief's numbers were stale.

### Scope item 1 — the smallest non-wall member: `?AddTransportedItems@TCity@@UAEXPAF@Z`

Ordered by differing bytes, the three smallest members are behind recorded walls (`?GetMerchantMarineAverageCargoHold` 10 = the `mov ax,1` gap; `?GetMaxCost` 13 = the last-four-bytes register swap; `?GetMerchantMarineDeciSpeed` 30 = the accumulator register roles). The smallest non-wall member is `?AddTransportedItems@TCity@@UAEXPAF@Z`: shipped **eu 49/105, fd 1, differing 56, built_stripped 104 = target_stripped 104** (length already exact). (The `?AddTransportedItems@TCity@@UAEXXZ` walls of rounds 22/23 are the `()` overload, not this one.)

### The decode (target 0x4d9c60, 105 bytes, 31 instructions — full, on paper first)

```
push ebx/esi/edi; mov edi,[esp+0x10]      ; arg -> EDI after all pushes
lea eax,[ecx+0x230]                       ; field230_ is THE walked cursor
mov ebx,0x1c                              ; counter -> EBX
loop: mov si,[edi]                        ; v = items[i]        (read FIRST)
      mov dx,[eax]                        ; have = field230_[i]
      cmp dx,si / jge L                   ; select when have < v
      mov esi,edx                         ;   moved(SI) = have  — select INTO THE SHORT
   L: movsx esi,si                        ; taken = moved — IN-PLACE int copy at the merge
      sub edx,esi                         ; 32-bit use of the int
      add edi,2                           ; arg cursor advanced EARLY
      mov [eax],dx                        ; field230_[i] = have - taken (16-bit store)
      mov dx,[edi-2]                      ; v RE-LOADED from the array (cannot be CSEd
                                          ;  across the field230_ store: may-alias)
      sub dx,si                           ; 16-bit use of the SHORT (si = taken's low)
      add [eax-0x134],dx                  ; stocks_[i] += v - moved — anchored at -0x134
      add eax,2 / dec ebx / jne loop
xor eax,eax; pop edi/esi; five 16-bit stores [ecx+0x12e/0x130/0x12c/0x132/0x12a];
pop ebx; ret 4
```

### Semantic audit (verdicts, per §5) — **CLEARED**

28 iterations (countdown from 0x1c) ✓; v read before have ✓; `moved = min(v, have)` with the target's polarity (`have < v → moved = have`) ✓; `field230_[i] = have − moved` stored 16-bit BEFORE `stocks_[i] += v − moved` added 16-bit ✓; the zeroing block `stocks_[25],[26],[24],[27],[23]` in that order ✓; no calls, no early exits, `ret 4` ✓; operand widths (16-bit loads/compare/select, one sign-extending int copy at the merge, 16-bit stores) ✓. **Our shipped source already computes exactly the target's semantics — the 56 differing bytes are pure codegen shape.** The member's own decode fix: the original read `items[i50]` TWICE (there is no surviving `v` local — the second use re-loads the array).

### The lever stack (each probe measured on its own build; eu / fd / differing vs shipped 49/1/56)

| probe | change | eu | fd | differ | verdict |
|---|---|---:|---:|---:|---|
| p1 | `int taken = moved` on the OLD loop (`v` local kept) | 12 | 0 | 93 | rejected — `taken` took its own register (EBX), the counter fell to ECX, `this` spilled (`push ecx`, fd 0 backward) |
| p3 | the re-read form (`items[i50]` twice, no int copy) | 25 | **8** | 80 | superseded — **the prologue became EXACT** (`push ebx/esi/edi`, arg→EDI after the pushes, counter→EBX), the early arg-advance and the `[edi-2]` reload appeared; still no movsx, select still into AX |
| p4 | p3 + `int taken` (stocks uses `moved`) | 9 | 1 | 96 | rejected — the movsx appeared but CROSS-register (`movsx ebx,si`), the 4th push (EBP) returned |
| p5 | p4 + stocks uses `(short)taken` so `moved` has NO post-merge uses | 23 | **9** | 82 | **neutral-pending** — `movsx esi,si` IN PLACE ✓; every register role the target's own (EAX cursor, EBX counter, ESI moved/taken, EDI arg, DX have/v, ECX this); loop and tail instruction-for-instruction identical |
| p2/p6/p7 | three spellings of the anchor flip (see the wall) | 7 / 2 / 12 | 0 / 1 / 0 | 98 / 103 / 93 | all rejected — collapse |

The p5 mechanism (banked in `prepared/round15-att-anchor/NOTE.md` with the exact spelling): the int copy coalesces into the short's register **only when the short has no uses after the merge** — spelling the stocks term `(short)taken` (instead of `moved`) kills `moved` at the copy and VC5 emits the in-place `movsx esi,si`. Cross-register (`movsx ebx,si`) is what the plain form gives (p4), and it costs the 4th callee-saved register, which re-breaks the prologue.

**p5 numbers**: eu 23/105, fd 9 (forward ✓), differing 82; length **changed** (object code 109 vs the target's 105 — net +4 from four displacement encodings; the shipped member's built_stripped stays 104 = target 104). Per the three-numbers rule the window does NOT improve (eu 49 → 23) ⇒ not shipped; banked as neutral-pending with all three numbers, one lever short of exact. The 82 "differing" are the 16 real displacement bytes plus the +4-shift window artifact.

### THE WALL (recorded, not ground further): the anchor

Which of the two stride-2 arrays survives as the walked base (the other is disp-anchored to it) is VC5's choice and is **not source-expressible here**. The target walks `field230_` and anchors `stocks_` at `[eax-0x134]`; every spelling tried anchors the other way (`lea …,0xfc` + `[eax+0x134]`) or collapses:

- `*(cursor + i50 - 0x9a) += …` (p2): the stocks address is computed into a spill slot (`mov [esp+0x18],edx`), `this` spilled;
- `(cursor - 0x9a)[i50] += …` with a named `field230_` cursor (p6): base-diff arithmetic (`sub ebp,esi; … [ebp+esi]`), arg demoted to a volatile;
- named `field230_` cursor + plain member `stocks_[i50]` (p7): the same base-diff collapse (`sub ebx,edx; [ebx+edx]`).

Same wall class as GetMaxCost's last four bytes and GetAvailableCost's ESI argument (the allocator does not expose the choice). Four probes spent; stopped per the one-round discipline.

### ⚠ Operational hazard found by the drift check (recorded for future lanes)

`/tmp/opencode/ucty/snap-0-start/` **already existed from the previous session** (round 14's snapshots). `cp -r src /tmp/opencode/ucty/snap-0-start` therefore nested the true snapshot at `snap-0-start/src/`, and every intermediate "revert" restored the stale top-level file — the round-13-era UCity.cpp (`7791b9a2…`) — instead of the shipped round-14 file (`7bbb59dc…`). The end-of-round drift check **caught it** (`ucty-r15-end1/end2` = DRIFT, 760 code bytes); the source was restored from `snap-0-start/src/` (digest verified `7bbb59dc…` before AND after ✓, `diff -r` clean ✓) and drift re-run **OK twice** (`ucty-r15-end3`, `ucty-r15-end4` ✓). The probe measurements are unaffected: the member's own source text is identical in both file versions (the round-14 change was CalculateEat's flags parameter only), and the member-level metric reads only this member's symbol bytes — but the numbers above were measured on builds whose CalculateEat was the stale one, so they must not be quoted for any other member. **Rule: snapshot into a NEW uniquely-named directory and md5-verify the copy you will revert to.**

### End-of-round state

**No member changed** — the source on disk is byte-identical to the shipped baseline (digests verified ✓), so the canonical `ucty-a`/`ucty-b` and the evidence were NOT rebuilt or regenerated (none was needed; the stored 81/108, object total 6703, linked 24, data 121/121 stand). Header sweep: `decls.h` UNCHANGED ✓ (no new declarations; the P5 spelling needs none); `?SetHeadline` by-value ✓. Drift: OK at start (`ucty-r15-start0`), DRIFT caught twice (`end1/end2` — the snapshot hazard above), **OK twice after recovery** (`end3/end4`) ✓. Scope item 3 (second member) not taken: the first member did not close.

### Walls re-confirmed (not re-attempted)

GetMaxCost's last four bytes; GetAvailableCost's argument register; Eat's frame layout; the declaration-order lever beyond GetMerchantMarineDeciSpeed; the applied-slot coalescing; the `()` overload's call structure. **NEW: the AddTransportedItems(short*) anchor (four spellings measured; the walked-base choice is the allocator's).**

## Round 16 (REPEAT round, owner-scoped two items) — p5 JUDGED: HOLD neutral-pending (the ubrv score-vs-shape precedent governs); CalculateEat's tail CONFIRMED fully walled — 81 exact held, no member changed, no build spent

Start-of-round integrity: drift **OK** (`ucty-r16-start0`, throwaway tag ✓); source digests = the round-14/15 ship record exactly (UCity.cpp `7bbb59dc89ed7f5794e112d3a8450ecf`, host.cpp `29b2c7613a7f4de9f6bce223bcbb37dc`, decls.h `54753bcb85507e817411953b33873ab4` ✓); snapshot `snap-r16-0-start` md5-verified against live src ✓ (the round-15 snapshot hazard rule followed: uniquely-named dir, verified). zai quota checked before starting (79.4 % headroom, pace 112.9 % ✓). Canonical evidence re-read fresh: **81/108 exact**, `?AddTransportedItems@TCity@@UAEXPAF@Z` object eu **49**/105, fd 1, differing 56, built_stripped **104 = target_stripped 104**; `?CalculateEat` object eu **126**/1715, fd 2, object-differing **1589** (linked differing 1654, built_stripped 1774 vs target_stripped 1778) — identical to the stored rows ✓.

### Scope item 1 — the p5 ship-or-hold decision: **HOLD** (not shipped; the banked NOTE stands)

Judged with the three numbers and the project's own precedent record. The decision inputs (from `prepared/round15-att-anchor/NOTE.md`, measured in round 15 on build `ucty-r15-p5`): shipping p5 moves `?AddTransportedItems@TCity@@UAEXPAF@Z` eu **49 → 23**, fd 1 → **9** (forward), differing **56 → 82**, length **104 → 108 built vs the target's 104** (+4: the anchor's four displacement encodings, the loop +4 longer so the window shifts); object total 6703 → 6677 (−26); exact count 81 → 81 (the anchor wall remains — no closure either way).

**The reasoning, explicit:**

1. **§5's override premise is absent here.** The §5 rule ("semantics win over the proxy — ship the correct spelling and report the byte cost") fires when the proxy prefers WRONG or INCOMPLETE code. Both p5 and the shipped spelling compute **identical semantics** (round 15's audit verdict: CLEARED — "our shipped source already computes exactly the target's semantics"). p5 is not more correct; it is the same program with the target's codegen shape. A choice between two semantically identical spellings is a score decision, not a §5 decision.
2. **The precedents in the round brief check out as SEMANTICS cases, not shape cases.** ubrv round 10's −25 acceptance was an accept "on semantics" per its own record: the before-state had **2 of 5 cases and 6/49 calls** — a semantically incomplete body; the byte cost was the price of shipping the complete decode. umission's +7 and udip r14's reports are the same class (honesty/decode costs). None of the three shipped a same-semantics re-spelling at a byte loss.
3. **The project's governing precedent for exactly this class is ubrv round 11 Wall #3 (the score-vs-shape inversion):** "a source shape CLOSER to the target's visible instruction stream can score LOWER positionally; **for semantically identical spellings this project judges by the score**, so the shape-faithful variant is recorded here for the lane that eventually closes the frame/slot wall." p5 IS the shape-faithful variant; the rule says record it (round 15 did, with the exact spelling) and judge by the score.
4. **The three numbers, mechanically:** object total FALLS (−26); exact-member count unchanged (81); the member's own window REGRESSES on both primary figures (eu −26, differing +26); fd improves 1 → 9 but fd is the tiebreaker. Length +4. AGENTS.md §5 grants NEUTRAL-PENDING to a length-changing variant that **improves** its window while the total falls; p5 is the worst quadrant — window regresses, total falls, length grows.
5. **The payoff side of the ledger is walled.** The residual under p5 is the anchor — a recorded mechanism-level wall (four spellings measured, all collapsed; the walked-base choice is VC5 LSR's, not the source's; same class as GetMaxCost's last four bytes and GetAvailableCost's argument register). Shipping p5 therefore buys no member now and an improbable future closure, while booking a −26 regression into the canonical total. The banked NOTE preserves everything: if the anchor ever cracks (e.g. a new allocator lever discovered in another module), ONE edit (p5 + anchor together) closes the member at 105/105 from the then-current baseline — the ship decision costs nothing to revisit then.

**Verdict: p5 stays neutral-pending.** No source change; the canonical `ucty-a`/`ucty-b` and evidence were NOT rebuilt or regenerated (nothing was accepted; the stored 81/108, object total 6703, linked 24, data 121/121 stand). Note for the next lane that reads the round-15 NOTE: the p5 member-window numbers (23/9/82) remain valid (the member-level metric reads only this member's symbol bytes, unaffected by the round-15 snapshot hazard), but the object-total arithmetic under p5 (−26) was never measured on a post-hazard build — re-derive it fresh if the ship is ever revisited.

### Scope item 2 — `?CalculateEat`'s tail: CONFIRMED, no decodable region outside the recorded walls

Measured basis (canonical `ucty-a`): object-differing **1589** unmasked bytes (the round brief's ~750 was a stale basis; linked differing is 1654). The built and target streams were extracted from the pinned target (`sha 63346490…`) and `build-a/host.exe` and disassembled instruction-for-instruction; 125 equal bytes sit in 71 runs, 1654 differing bytes in 71 regions. Every region maps to a recorded wall:

| region (bytes) | content | wall(s) |
|---|---|---|
| head gaps 0x02–0x42 (1-byte each) | frame-slot displacements only | the frame map (Round 14: 0x4c vs 0x44; probe A/C measured, allocator) |
| 0xf7–0x199 (162) | the flags&0x1c H-call chain | the movswl-return wall (r13: the target's raw-eax adds and its `mov %ax,%di` 16-bit take are unreachable from any single declared return type — tried, reverted r13b2); slot-flow reloads (frame); call interleave order (scheduler) |
| 0x1af–0x26c (189) | the s5–s8 chain + the pool-workers loop | 16/32-view clamp family; register roles; slot displacements; the pool-loop counter home (`dec/test/jge` from 3 in EAX in the target vs the +1 counter in a slot with `jne` in ours — same 4 trips, same indices; VC5's rotation under register pressure, no source lever) |
| 0x273–0x2fb (136) | the bonus block + c2/c4 | 16/32-view family; the applied/spend slot map (Round 14's coalescing wall) |
| 0x2fc–0x396 (gaps, ~154 total) | c2/c4/t4/t5 chain, the field7c_ reset, the ptr-diff hoists | frame map (rem in slot vs register); **the ptr-diff spill wall** (target hoists 3 bases, ours 2 + reload — recorded r14) |
| 0x396–0x442 (172) | the distribution loop | **the ptr-diff spill wall** (EBX reloaded from slots 0x44/0x48 mid-loop); 16/32-view (`movswl` around the clamps); frame map |
| 0x46f–0x4e9 + 0x4ff–0x54f (122 + 80) | the THEN block (three guarded pd writes) | the max-form difference (target sets/dec/and, ours branchy jns/xor/jmp + `movswl` re-widen): **the ternary lever is ALREADY applied in the shipped source here** (the round-13 fix that closed the half-block) — VC5's branch-vs-sets choice in this context is back-end-level, no spelling lever on record; 16/32-view family; slot homes |
| 0x5ed–0x634 (71) | the ELSE block (three unguarded pd writes) | same families as THEN + the pd base held in a register across the three stores (target) vs reloaded per store (ours) — allocator |
| 0x6aa–0x6fd (73) | the pe[17..22] tail | store ORDER (scheduler class, r13 note 11); 16/32-view (`movswl %si` before the pe21 clamp); the frame immediate itself (`add $0x4c,%esp` vs `$0x44`) |

**Verdict: CONFIRMED — everything is behind walls.** The body is fully decoded (round 13 transcription, audit CLEARED); no byte in any region encodes unknown semantics. The four mechanisms that produce all 1589 differing bytes are: (1) the frame-immediate/slot-map (the coalescing wall — probes A/C measured), (2) the 16-bit-view/accumulator-shape family (recorded unresolveable from uniform acc types), (3) the H-return movswl inconsistency (recorded), (4) allocator register homes / ptr-diff spills / scheduler order (recorded). The pool-loop counter home and the THEN/ELSE max-form choice were re-derived this round and classified under (4)/back-end; both are NEW observations at the instruction level but neither exposes a source lever — recorded above, not probed (no build spent on allocator hopes).

### End-of-round state

**No member changed** — the source on disk is byte-identical to the shipped baseline (digests verified before AND after every drift run ✓). Canonical `ucty-a`/`ucty-b` and evidence NOT rebuilt or regenerated (nothing accepted; the stored 81/108, object total 6703, linked 24, data 121/121 stand). Canonical object SHAs unchanged: ucty-a `8085c7f7a3976a1613729707288b906689ced9b96d3c62e915ac4c4c3e934b70`, ucty-b `798ff02f4e219a84e90fcfa16f36b47054a578394847fee634f1ce29188be5bc` (from the round-14 ship). No new build tags (drift throwaway tags only: `ucty-r16-start0`, `ucty-r16-end1`, `ucty-r16-end2` — none canonical, per the wipe rule). `decls.h` and `host.cpp` untouched ✓. Drift: **OK at start, OK twice at end** ✓. Scratch: `/tmp/opencode/ucty/r16_*` (extraction/analysis scripts and byte slices).

### Walls re-confirmed (not re-attempted)

GetMaxCost's last four bytes; GetAvailableCost's argument register; Eat's frame layout; the applied-slot coalescing; the `()` overload's call structure; the AddTransportedItems(short*) anchor; the declaration-order lever; the ushort helper-return; **NEW (classified, not new walls): the pool-loop counter home/rotation and the THEN/ELSE max-form choice — both back-end/allocator-level, no source lever identified.**

