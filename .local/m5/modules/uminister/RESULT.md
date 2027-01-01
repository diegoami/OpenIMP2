# UMinister.obj module result (private)

## Round 21 (closure-hunt lane): `?PriceCheck` attacked — the 2-byte tie-break holds

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/uminister UMinister.obj` → **OK** ✓.
- **Stale-evidence check**: a fresh `tools/module_evidence.py --pad 16` run reproduces the stored summary **exactly** (object 9992 compared / 3392 equal / 59 compared / **49 exact** / 0 missing; data 110/110 / 12 objects / 8 exact) ⇒ the stored `umin-*` evidence is **consistent**, not stale** ✓.
- Snapshots taken before every edit; the drift check re-run after every revert ✓; the snapshot restored **before** each compile ✓; the source verified byte-identical to the baseline at the end ✓.

### Why this member
`?PriceCheck@TForeignMinister` is the **closest non-exact member in the module**: **176 / 178** unmasked bytes equal, **2 differing bytes**, the **same length** (206 B ✓) and the **same instruction count** (75 ✓) — i.e. the instruction streams are identical apart from a single register choice.

### Frame / local inventory — `?PriceCheck` (target 0x570ec0, 206 B, 75 instructions)
| item | target value | where |
|---|---|---|
| prologue | `push ebx; push esi; push edi; mov ebx,ecx` (**`this` → ebx** ✓); `xor esi,esi` (the loop counter `i` = 0 ✓) | 0x0-0x6 |
| the country pointer | `mov eax,[ebx+0x4]` (`country_` ✓) | 0x7 |
| the per-iteration tech manager | `mov ecx,ds:0x7606f8` (**the global `gTechMgr` re-loaded every iteration** ✓) | 0xa |
| the player's tech nation | `movsx edx,WORD PTR [eax+0x12c]` (`country_->field12c_` ✓, sign-extended ✓) → `push edx` → the `Player()` call | 0x10-0x1d |
| the trade check | `push esi; push 0x1; mov ecx,eax` → the `TechLevel(1,i)` call → `xor ecx,ecx; test eax,eax; setge cl; test cl,cl; je` (the named `bool canTrade` ✓) | 0x1d-0x36 |
| the offer test | `mov ecx,[ebx+0x4]`; `push esi`; **`mov edx,[ecx]`** (the vtable) ; `call [edx+0xe0]`; `cmp ax,0xffff; je` | 0x36-0x48 |
| the price | `call rand`; `cdq; mov ecx,0x64; push esi; idiv ecx` (a **signed** `% 100` ✓) | 0x48-0x56 |
| the amount | `cmp eax,0x5; jl` → `mov eax,0x5` (the clamp ✓) | 0xa9-0xb3 |
| the final call | `mov ecx,[ebx+0x4]`; `push eax`; `push esi`; `mov edx,[ecx]`; `call [edx+0x1e8]` | 0xb3-0xc0 |
| the loop | `inc esi; cmp esi,0xa; jle` (**11 iterations** ✓) | 0xc0-0xc4 |
| the epilogue | `pop edi; pop esi; pop ebx; ret` | 0xca-0xcd |

### The residual, exactly
| offset | target | candidate |
|---|---|---|
| 0x3a | `mov edx,DWORD PTR [ecx]` | `mov eax,DWORD PTR [ecx]` |
| 0x3c | `call DWORD PTR [edx+0xe0]` | `call DWORD PTR [eax+0xe0]` |
Everything else is identical — and the **same** `mov edx,[ecx]; call [edx+…]` pattern appears at 0xb8/0xba in **both** ✓ ⇒ the allocator chose `edx` for the *first* vtable load and `eax` for ours, although at 0xb8 both use `edx` ✓ ⇒ a pure tie-break, not a shape difference ✓.

### Levers measured (object total · exact count · the member's own window · instruction count)
| lever | object total | exact | PriceCheck eq / fd / diff | insns | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **3392** | **49** | 176 / 59 / 2 | **75** (target 75 ✓) | no | — |
| P2 the `&&` split into a nested `if` | — | — | — | — | — | did not compile ✓ reverted |
| P3 a named `TCountry *cn = country_;` local | 3247 | 49 | **31** / 29 / 147 | 74 | no | **REGRESSION** — reverted |
| P5 the offer result in a named `short offers` | 3218 | 49 | **2** / 1 / 176 | 79 | no | **REGRESSION** — reverted |
| P6 `int price` → `short price` | 3302 | 49 | **86** / 50 / 92 | 76 | no | **REGRESSION** — reverted |
| P7 an extra `TTechMgr *tm2 = tm;` hop | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| P8 the `(country_ ? country_->city_ : 0)` ternary hoisted into a named `TCity *city` | 3254 | 49 | **38** / 48 / 140 | 82 | no | **REGRESSION** — reverted |
| P12 the `canTrade` bool as an **uninitialised result local** | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| P13 `>= 0` spelled `!(… < 0)` | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| P14 `>= (short)0` | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
⇒ **nine spellings, none of them moves the tie-break** ✓ — the member stays at **176/178** ✓ and the module at **49/59** ✓.

### Semantic audit (project standard) — `?PriceCheck`
| element | target | ours | verdict |
|---|---|---|---|
| loop | `i` = 0 (`xor esi,esi` ✓), `cmp esi,0xa; jle` ⇒ **11 iterations** ✓ | identical ✓ | ✓ |
| the tech manager | the **global re-loaded every iteration** ✓ | identical ✓ | ✓ |
| the player id | `country_->field12c_` re-read **and sign-extended** (`movsx` ✓) at each use ✓ | identical ✓ | ✓ |
| the trade level | the call's result in `eax`, `test eax,eax; setge cl` ⇒ a **named bool** in `cl`, re-tested ✓ | identical ✓ | ✓ |
| the short-circuit | `test cl,cl; je` skips the offer call ✓ (the offer call is **not** made when the trade is impossible ✓) | identical ✓ | ✓ |
| the offer test | `cmp ax,0xffff` ⇒ a **16-bit** comparison of the returned short against −1 ✓ | identical ✓ | ✓ |
| the price | `rand()`, then `cdq; idiv 0x64` ⇒ a **signed** `% 100`, then `+ 200` ✓ | identical ✓ | ✓ |
| the amount | `/ 2`, then `cmp eax,0x5; jl` ⇒ the clamp to 5 ✓ | identical ✓ | ✓ |
| the final call | `mov [ebx+0x4]` (the country), `push eax` (the amount), `push esi` (the index), the virtual call through `edx` ✓ | identical except the vtable register ✓ | ✓ |
⇒ **the instruction streams are byte-identical apart from the two register bytes ⇒ the semantics are provably identical ✓ — no behavioural mismatch ✓** ⇒ nothing to ship as a correctness fix ✓.

### The other nine non-exact members (not re-audited this round)
Their diagnoses from the earlier rounds stand and are all of the same class — **register-role rotation / frame-size differences with an otherwise matching stream** (`?ReadFrom` 107/322, `?SetBuyPriorities` 180/204, `?DoFirstTurnDiplomacy` 66/902, `?SetEmpirePolicies` 10/301, `?DoDevelopmentGrants` 116/1146, `?DoProposeTreaties` 303/1446, `?DeservesToBeEnemy` 125/490, `?GetRelationshipDeficit` 75/92, `?DoUsualSubsidyRule` 168/2845) ✓ ⇒ the module's residual is **whole-function allocation work** in every case ✓, and the closest member (`?PriceCheck`) is now shown to be a **two-byte tie-break** that nine independent spellings do not move ✓.

## Round 22 (closure-hunt lane): the call-target sweep + the eliminated-virtual-call route

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/uminister UMinister.obj` → **OK** ✓.
- **Stale-evidence check**: a fresh `tools/module_evidence.py --pad 16` run reproduces the stored summary **exactly** (object 9992 compared / 3392 equal / 59 compared / 49 exact / 0 missing; data 110/110) ⇒ **consistent, not stale** ✓.
- Hash-pinned harness discipline kept: snapshots (`/tmp/opencode/probe_umin_snap_r22.cpp`, `…_r22_decls.h`) taken before every edit; the drift check re-run after every revert ✓; the snapshot restored **before** each compile ✓; the source verified byte-identical to the baseline at the end ✓.

### THE MODULE-WIDE CALL-TARGET SWEEP (`tools/call_targets.py`) — **0 findings on 55 members**
A candidate's call and the target's call differ only in the link-dependent displacement, which the object comparison **masks** ⇒ a call to a *different function* would score as "identical outside the relocations". The new tool resolves both sides (the candidate's by symbol, the target's by its link-resolved target) and makes such a mismatch visible.

| scope | result |
|---|---|
| `?PriceCheck@TForeignMinister` | candidate **5** calls / target **5** calls, **0 findings** ⇒ the vtable slot `+0xe0` and every other call resolve to the **same functions** ✓ ⇒ the two differing bytes are **purely the scratch-register tie-break** ✓ (and the audit below proves the semantics identical ✓) |
| the whole module (55 code members with a symbol in the object) | **0 findings on every member** ✓ ⇒ **no member hides a behavioural defect behind matching bytes** ✓ ⇒ the nine non-exact members really are allocation/frame-shape work ✓ and none needs a correctness fix ✓ |

### The eliminated-virtual-call route on `?PriceCheck` — **six shapes, all byte-neutral**
The route (from the other lane): VC5 gives the **first** virtual call the EAX scratch and later ones EDX; when EAX is busy at the call the scratch is EDX even for the first call ⇒ the target's IR must have held an earlier virtual call that its final code no longer shows ⇒ add source the compiler **eliminates**, keeping the instruction stream identical.

| variant | object total | exact | PriceCheck eq / fd / diff | insns | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **3392** | **49** | 176 / 59 / 2 | **75** (target 75 ✓) | no | — |
| V1 a virtual call inside `if (0) { … }` | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| V2 a virtual call inside `0 && …` (compile-time-false left operand) | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| V3 a virtual call inside `for (int k = 0; k < 0; k++)` | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| V4 the same dead call placed **after** the `canTrade` bool, before the live call | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| V5 the dead call to a **different** virtual method (`gTradeMgr->GetPrice`) | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
| V6 the dead call to a **void** virtual method (`country_->m122`) | 3392 | 49 | 176 / 59 / 2 | 75 | no | byte-neutral |
⇒ **the route does not work in this module** ✓: VC5 folds every "provably false" shape in the **front end**, long before the register allocation ✓ ⇒ the eliminated call never reaches the allocator ⇒ no effect ✓ (a durable negative ✓ — the same caution as the definition-order lever ✓).

### Semantic audit of the two next-closest members

**`?GetRelationshipDeficit@@YAHHH@Z`** (target 0x572ba0, 104 B, **39 instructions** ✓ = ours ✓):

| element | target | ours | verdict |
|---|---|---|---|
| prologue | 4 saved registers; `edi` = 0 (**the accumulator `max`** ✓), `esi` = 0 (**the loop counter** ✓), `ebx` = the first argument `a` ✓ | the same four saved ✓, the same roles ✓ | ✓ |
| the guard order | **`i == a` first** (`cmp esi,ebx; je` ✓), **then** `gSimMgr->IsLive((short)i)` ✓ | the same order ✓ | ✓ |
| the array access | `movsx ecx,WORD PTR [esp+0x18]` ⇒ **`b` sign-extended from a short** ✓; the row stride `lea edx,[eax+eax*4]; lea eax,[eax+edx*2]` ⇒ **15 shorts per row** ✓; the element `field1e0_[a][b]` read as a **sign-extended short** ✓; the column `i` likewise ✓ | identical ✓ | ✓ |
| the difference | `field1e0_[i][b] - field1e0_[a][b]`, compared against `max` **as a signed 32-bit value** ✓ | identical ✓ | ✓ |
| the accumulator | `max` starts at **0** ✓ and is only raised (`cmp eax,edi; jle` ⇒ skip if not greater ✓) | identical ✓ | ✓ |
| the loop | `inc esi; cmp esi,0x6; jl` ⇒ **six iterations** ✓ | identical ✓ | ✓ |
| the return | `mov eax,edi` ⇒ the accumulator ✓ | identical ✓ | ✓ |
⇒ **no behavioural mismatch** ✓ — the residual is a pure **register rotation** (target `esi`=index/`edi`=max/`ebx`=a against ours `esi`=a/`edi`=index/`ebx`=max ✓) ✓; the declaration-order, guard-order and `int max` placement variants were already measured as ineffective ✓.

**`?SetBuyPriorities@TForeignMinister@@UAEXXZ`** (target 0x570c30, 240 B, **80 instructions** ✓ = ours ✓):

| element | target | ours | verdict |
|---|---|---|---|
| the frame | the SEH prologue with `sub esp,0x10` ✓ and four saved registers ✓ | identical ✓ | ✓ |
| the list | `new TIndexAndRankList` ⇒ the operator new ✓, the result kept in **esi** ✓ | the same, kept in **edi** ✓ | ✓ (a rotation) |
| the first loop | the counter in the other callee-saved register ✓, `requests_[i] != 0` ✓, `rec[0] = i` ✓, `rec[1] = (short)(country_->field324_[i] * 100.0)` ✓ (a **float multiply** ✓), `list->Insert((char *)rec)` ✓ | identical ✓ | ✓ |
| the second loop | the bound `GetSize() <= 6 ? GetSize() : 6` ✓ (the `jle` form ✓), `field3e_[i] = *(short *)list->At(i + 1)` ⇒ the **1-based** `At` ✓ | identical ✓ | ✓ |
| the cleanup | `if (list != 0) list->FreeList();` ✓ | identical ✓ | ✓ |
⇒ **no behavioural mismatch** ✓ — again a pure **rotation** (the target: `esi`=list/`edi`=counter; ours: `edi`=list/`esi`=counter ✓), with the 29 differing instructions all being that swap ✓.

### Conclusion
`?PriceCheck` (2 bytes) and the two next-closest members are **register rotations / scratch tie-breaks with identical semantics** ✓; the module-wide call-target sweep finds **no behavioural defect** ✓; and the eliminated-virtual-call route is **inert here** (VC5 folds the dead shapes before the allocator ✓) ✓ ⇒ the module's remaining residual is **allocator work** ✓ and the lane's next target should be a member whose *shape* (not just its registers) still differs ✓.

## Status (honest)

This is a private candidate reconstruction of `UMinister.obj` under
`.local/m5/modules/uminister/`. All 59 target code entries have actual C++ bodies and all
12 target data rows are emitted; no inline assembly, byte arrays, copied reference bytes,
placeholder markers, or target bytes are used as build inputs.

- **Object comparison: 49 / 59 code members are exact outside relocation sites**
  (3,392 / 9,992 unmasked bytes equal; 1,296 relocation bytes; 0 missing).
- **10 code members remain non-exact** and are listed below with exact byte counts.
  They are complete implementations reconstructed from the target decompilation/disassembly;
  their residual differences are VC5 source-shape / register-allocation / instruction-order
  mismatches. No attempt was made to encode target bytes or suppress residuals.
  Round 1: 2,836 -> 3,032; round 2: -> 3,079; round 3: no change; round 4: -> 3,354;
  round 5: -> 3,384; round 6 (round-6 notes at the bottom): -> 3,392. No exact member
  regressed.
- **Data: 12 / 12 rows accounted for; 110 / 110 unmasked bytes equal** (4 raw-exact
  strings; 4 class records exact outside their 12 masked pointer bytes each; 4 vtables
  fully pointer-masked with 344 masked bytes; 392 relocation bytes total).
- **Linked host comparison: 18 / 59 raw exact**, 345 exact bytes (480 padded bytes at
  `--pad 16`); other linked rows differ at host-link-dependent call/data addresses as
  expected, and the 10 non-exact object members also differ in code.
- **Two clean isolated builds** `umin-a` and `umin-b` were made through
  `D:\umin\...` / `D:\umin\tmp` at least 3 seconds apart. They agree in all evidence
  summaries and member comparison fields; only COFF/PE/map timestamps and resulting file
  digests differ.
- **Input audit** found 0 inline-asm lines, 0 byte arrays, 0 hex string literals, 0
  placeholder marker lines, 0 target byte sequences found in the reference, 2 numeric
  constant arrays (`kFirstTurnLimits`, `kLimitA`/`kLimitB` group), and 1 string literal in
  the reference. It reports 54 constant-return/empty library stubs and 89 empty bodies from
  the private host/external link stubs; these are host-external shapes, not target
  replaceable code.

## File inventory

- `.local/m5/modules/uminister/src/decls.h` — private declarations/layouts for `TObject`,
  `TStream`, `TSortedPtrList`, `TSortedByRelationshipList`, `TThing208`/`TThing20C`/
  `TThingB24`, `TCountry`/`TMinor`/`TGreatPower`, `TTradeMgr`, `TDiplomacyMgr`, `TMapMgr`,
  `TTechMgr`, `TSimMgr`, `TMinister`/`TForeignMinister`, sorting helper lists, and globals.
- `.local/m5/modules/uminister/src/UMinister.cpp` — all 59 candidate code definitions,
  including local constant pools `kFirstTurnLimits`, `kLimitA`, `kLimitB`.
- `.local/m5/modules/uminister/src/host.cpp` — private host stubs/globals/class records
  and `main`; no target code.
- `.local/m5/modules/uminister/compile.sh`, `build.sh` — isolated `D:\umin\` VC5 SP3
  scripts using `/nologo /W3 /GX /MT /c /O2 /Ob2` and linking
  `nafxcw.lib winmm.lib user32.lib`.
- `.local/m5/modules/uminister/members.py`, `members.json` — 71 rows (59 code + 12 data).
- `.local/m5/modules/uminister/build-a/`, `build-b/` — copied final build directories.
- `.local/evidence/modules/umin-a.json`, `umin-a-public.json`, `umin-b.json`,
  `umin-b-public.json`, `reports-umin-a/` and `reports-umin-b/` (59 linked reports each),
  `input_audit_umin_private.json`, `input_audit_umin_public.json`.

## Placement and reconstructed layout

- Target image code: 59 unique code symbols (57 functions.csv rows plus two unlisted
  5-byte destructor thunks `??1TSortByPriceList` at `0x573e40` and
  `??1TIndexAndRankList` at `0x573fa0`; the misdefined `0x573cba` jump-table row is not a
  member). Map code placement shifts: map-to-image `0x7dc0` through `DoDevelopmentGrants`
  (`rva <= 0x569af0`), then `0x7e40` from `DoProposeTreaties` onward. 0 listed rows are
  missing or unresolved in the member table.
- Target data rows: 4 runtime-class records at `0x7043e0`, `0x7043f8`, `0x704448`,
  `0x704460` (24 B each); 4 vtables at `0x704570` (48 B), `0x7045b0` (152 B),
  `0x704668` (72 B), `0x7046c0` (72 B); 4 class-name strings at `0x74c868` (18 B),
  `0x74c880` (17 B), `0x74c894` (17 B), `0x74c8a8` (10 B). Rdata shift `+0xf070`;
  strings shift `+0x101e0`.
- Local constant pools in the target: `kLimitA` at `0x7043b0` = `(1, 2, 2, 2, 0, 0)`,
  `kLimitB` at `0x7043c8` = `(0, 1, 1, 2, 0, 0)`, `kFirstTurnLimits` at `0x704410` =
  `(8, 16, 8, 8, 16, 4, 0, Ellipsis)` (28 shorts), and numeric literals/doubles around
  `0x704478..0x7044c4`. Candidate source defines these as ordinary local numeric constants.
- Reconstructed layouts: `TObject` 10 virtual slots; `TMinister` 12 slots with
  `country_` +4 and `ministerID_` +8; `TForeignMinister` 38 slots (152 B) with fields
  `fieldC_` +0xc through `desiredTile_` +0x82; `TCountry` 61 slots with `field12c_`
  +0x12c, `field130_` +0x130, `field138_[66]` +0x138, `field1bc_` +0x1bc,
  `field208_`/`field20c_`/`field210_`, `field222_[44]`, `field27a_[85]`,
  `field324_[28]`, `fieldb24_`, `fieldb28_`, `city_` +0xb9c; `TGreatPower` adds slots
  61..215; `TMinor` adds slots 61..69 with `WouldAcceptOffer` slot 63; `TSortedPtrList`
  and `TIndexAndRankList`/`TSortByPriceList` derive from `CPtrArray` (18-slot vtable).
- Current target global addresses verified: `gSimMgr` `0x75a5b8`, `gMinors` `0x7605b8`,
  `gCountries` `0x760648`, `gGreatPowers` `0x7606a0`, `gTradeMgr` `0x7606ec`,
  `gDiplomacyMgr` `0x7606f0`, `gMapMgr` `0x7606f4`, `gTechMgr` `0x7606f8`,
  `gNewsMgr` `0x760708`, `gFileVersion` `0x747c94`, `gResourceFlags` `0x74fce0`.

## Member table (71 rows: 59 code + 12 data)

```text
| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `?CreateObject@TMinister@@SGPAVCObject@@XZ` | 0x005704d0 | 30 | code | 2 | 00401850 | exact outside relocations (22/22 unmasked, 2 sites); linked differs (24/30 B, first diff 3) |
| 2 | `?GetRuntimeClass@TMinister@@UBEPAUCRuntimeClass@@XZ` | 0x00570500 | 6 | code | 1 | 004018c0 | exact outside relocations (2/2 unmasked, 1 sites); linked differs (3/6 B, first diff 1) |
| 3 | `??0TMinister@@QAE@XZ` | 0x00570520 | 15 | code | 1 | 004018e0 | exact outside relocations (11/11 unmasked, 1 sites); linked differs (12/15 B, first diff 10) |
| 4 | `??_GTMinister@@UAEPAXI@Z` | 0x00570540 | 30 | code | 2 | 00401900 | exact outside relocations (22/22 unmasked, 2 sites); linked differs (24/30 B, first diff 4) |
| 5 | `??1TMinister@@UAE@XZ` | 0x00570570 | 7 | code | 1 | 00401930 | exact outside relocations (3/3 unmasked, 1 sites); linked differs (4/7 B, first diff 2) |
| 6 | `?IMinister@TMinister@@QAEXPAVTGreatPower@@@Z` | 0x00570590 | 10 | code | 0 | 004019a0 | exact outside relocations (10/10 unmasked, 0 sites); linked raw exact |
| 7 | `?Free@TMinister@@UAEXXZ` | 0x005705b0 | 12 | code | 0 | 004019c0 | exact outside relocations (12/12 unmasked, 0 sites); linked raw exact |
| 8 | `?ReadFrom@TMinister@@UAEXPAVTStream@@@Z` | 0x005705d0 | 32 | code | 1 | 004019e0 | exact outside relocations (28/28 unmasked, 1 sites); linked differs (29/32 B, first diff 10) |
| 9 | `?WriteTo@TMinister@@UAEXPAVTStream@@@Z` | 0x00570600 | 32 | code | 1 | 00401a10 | exact outside relocations (28/28 unmasked, 1 sites); linked differs (29/32 B, first diff 10) |
| 10 | `?MakeNewCity@TMinister@@UAEXPAVTCity@@@Z` | 0x00570630 | 3 | code | 0 | 00401a40 | exact outside relocations (3/3 unmasked, 0 sites); linked raw exact |
| 11 | `?CreateObject@TForeignMinister@@SGPAVCObject@@XZ` | 0x00570650 | 90 | code | 7 | 00401a60 | exact outside relocations (62/62 unmasked, 7 sites); linked differs (81/90 B, first diff 3) |
| 12 | `?GetRuntimeClass@TForeignMinister@@UBEPAUCRuntimeClass@@XZ` | 0x005706d0 | 6 | code | 1 | 00401b00 | exact outside relocations (2/2 unmasked, 1 sites); linked differs (3/6 B, first diff 1) |
| 13 | `??0TForeignMinister@@QAE@XZ` | 0x005706f0 | 107 | code | 1 | 00401b20 | exact outside relocations (103/103 unmasked, 1 sites); linked differs (104/107 B, first diff 22) |
| 14 | `?SetBuyRequests@TForeignMinister@@UAEXFF@Z` | 0x00570780 | 18 | code | 0 | 00401c20 | exact outside relocations (18/18 unmasked, 0 sites); linked raw exact |
| 15 | `?GetBuyRequests@TForeignMinister@@UAEFF@Z` | 0x005707b0 | 13 | code | 0 | 00401c50 | exact outside relocations (13/13 unmasked, 0 sites); linked raw exact |
| 16 | `?SetDesiredTile@TForeignMinister@@UAEXF@Z` | 0x005707d0 | 15 | code | 0 | 00401c70 | exact outside relocations (15/15 unmasked, 0 sites); linked raw exact |
| 17 | `??_GTForeignMinister@@UAEPAXI@Z` | 0x005707f0 | 30 | code | 2 | 00401bb0 | exact outside relocations (22/22 unmasked, 2 sites); linked differs (24/30 B, first diff 4) |
| 18 | `??1TForeignMinister@@UAE@XZ` | 0x00570820 | 7 | code | 1 | 00401be0 | exact outside relocations (3/3 unmasked, 1 sites); linked differs (4/7 B, first diff 2) |
| 19 | `?IForeignMinister@TForeignMinister@@QAEXPAVTGreatPower@@@Z` | 0x00570840 | 10 | code | 0 | 00401c00 | exact outside relocations (10/10 unmasked, 0 sites); linked raw exact |
| 20 | `?ReadFrom@TForeignMinister@@UAEXPAVTStream@@@Z` | 0x00570860 | 338 | code | 4 | 00401d40 | MISMATCH (107/322 unmasked, 4 sites); linked differs (108/338 B, first diff 2) || 21 | `?WriteTo@TForeignMinister@@UAEXPAVTStream@@@Z` | 0x00570a20 | 296 | code | 1 | 00401ef0 | exact outside relocations (292/292 unmasked, 1 sites); linked differs (293/296 B, first diff 12) |
| 22 | `?InitializeTradeStatus@TForeignMinister@@UAEXXZ` | 0x00570ba0 | 41 | code | 0 | 00401cb0 | exact outside relocations (41/41 unmasked, 0 sites); linked raw exact |
| 23 | `?PleaseBuy@TForeignMinister@@UAEXFF@Z` | 0x00570be0 | 20 | code | 0 | 00401cf0 | exact outside relocations (20/20 unmasked, 0 sites); linked raw exact |
| 24 | `?WeNeedMoney@TForeignMinister@@UAEXXZ` | 0x00570c10 | 7 | code | 0 | 00401d20 | exact outside relocations (7/7 unmasked, 0 sites); linked raw exact |
| 25 | `?SetBuyPriorities@TForeignMinister@@UAEXXZ` | 0x00570c30 | 240 | code | 9 | 00402070 | MISMATCH (180/204 unmasked, 9 sites); linked differs (185/240 B, first diff 3) |
| 26 | `?GetTotalBidsAmount@TForeignMinister@@UAEHXZ` | 0x00570d60 | 52 | code | 0 | 004021a0 | exact outside relocations (52/52 unmasked, 0 sites); linked raw exact |
| 27 | `?SetTradeBids@TForeignMinister@@UAEXXZ` | 0x00570db0 | 203 | code | 5 | 00402480 | exact outside relocations (183/183 unmasked, 5 sites); linked differs (188/203 B, first diff 125) |
| 28 | `?PriceCheck@TForeignMinister@@UAEXXZ` | 0x00570ec0 | 206 | code | 7 | 00402370 | MISMATCH (176/178 unmasked, 7 sites); linked differs (21/206 B, first diff 10) |
| 29 | `?ReplyToTradeOffer@TForeignMinister@@UAEXFFFF@Z` | 0x00570fd0 | 122 | code | 1 | 00402590 | exact outside relocations (118/118 unmasked, 1 sites); linked differs (119/122 B, first diff 83) |
| 30 | `?EndTradePhase@TForeignMinister@@UAEXXZ` | 0x00571070 | 45 | code | 0 | 004021f0 | exact outside relocations (45/45 unmasked, 0 sites); linked raw exact |
| 31 | `?GetAvailableDesiredTile@TForeignMinister@@UAEFXZ` | 0x005710b0 | 67 | code | 1 | 00402230 | exact outside relocations (63/63 unmasked, 1 sites); linked differs (64/67 B, first diff 29) |
| 32 | `?GetDesiredTile@TForeignMinister@@UAEFXZ` | 0x00571120 | 8 | code | 0 | 00401c90 | exact outside relocations (8/8 unmasked, 0 sites); linked raw exact |
| 33 | `?SetDiplomacyPolicies@TForeignMinister@@UAEXXZ` | 0x00571140 | 94 | code | 2 | 004022a0 | exact outside relocations (86/86 unmasked, 2 sites); linked differs (88/94 B, first diff 5) |
| 34 | `?DoFirstTurnDiplomacy@TForeignMinister@@UAEXXZ` | 0x005711c0 | 982 | code | 20 | 00402d80 | MISMATCH (66/902 unmasked, 20 sites); linked differs (19/982 B, first diff 2) |
| 35 | `?DoSecondTurnDiplomacy@TForeignMinister@@UAEXXZ` | 0x005716a0 | 58 | code | 2 | 00402320 | exact outside relocations (50/50 unmasked, 2 sites); linked differs (52/58 B, first diff 23) |
| 36 | `?SetEmpirePolicies@TForeignMinister@@UAEXXZ` | 0x005716f0 | 345 | code | 11 | 00402630 | MISMATCH (10/301 unmasked, 11 sites); linked differs (7/345 B, first diff 1) |
| 37 | `?DoDevelopmentGrants@TForeignMinister@@UAEXXZ` | 0x005718b0 | 1302 | code | 39 | 004027c0 | MISMATCH (116/1146 unmasked, 39 sites); linked differs (117/1302 B, first diff 3) |
| 38 | `?DoProposeTreaties@TForeignMinister@@UAEXXZ` | 0x00571f20 | 1730 | code | 70 | 00403230 | MISMATCH (303/1446 unmasked, 70 sites); linked differs (88/1730 B, first diff 3) |
| 39 | `?DeservesToBeEnemy@TForeignMinister@@UAEDJ@Z` | 0x005727b0 | 514 | code | 6 | 00403bf0 | MISMATCH (125/490 unmasked, 6 sites); linked differs (74/514 B, first diff 2) |
| 40 | `?MoreConsolatesAllowed@TForeignMinister@@UAEDHH@Z` | 0x00572a50 | 157 | code | 6 | 00403aa0 | exact outside relocations (133/133 unmasked, 6 sites); linked differs (139/157 B, first diff 24) |
| 41 | `?DoSelectEnemy@TForeignMinister@@UAEXXZ` | 0x00572b20 | 84 | code | 2 | 00403b70 | exact outside relocations (76/76 unmasked, 2 sites); linked differs (78/84 B, first diff 37) |
| 42 | `?GetRelationshipDeficit@@YAHHH@Z` | 0x00572ba0 | 104 | code | 3 | 00404e50 | MISMATCH (75/92 unmasked, 3 sites); linked differs (58/104 B, first diff 5) |
| 43 | `?DoUsualSubsidyRule@TForeignMinister@@UAEXXZ` | 0x00572c30 | 3165 | code | 80 | 00403ff0 | MISMATCH (168/2845 unmasked, 80 sites); linked differs (149/3165 B, first diff 3) |
| 44 | `?ReplyToDiplomacyOffers@TForeignMinister@@UAEXF@Z` | 0x00573bb0 | 266 | code | 7 | 00403e70 | exact outside relocations (238/238 unmasked, 7 sites); linked differs (245/266 B, first diff 78) |
| 45 | `?FinishDiplomacyPhase@TForeignMinister@@UAEXXZ` | 0x00573d30 | 1 | code | 0 | 00404e30 | exact outside relocations (1/1 unmasked, 0 sites); linked raw exact |
| 46 | `?CreateObject@TSortByPriceList@@SGPAVCObject@@XZ` | 0x00573d50 | 80 | code | 7 | 00404ee0 | exact outside relocations (52/52 unmasked, 7 sites); linked differs (68/80 B, first diff 3) |
| 47 | `?GetRuntimeClass@TSortByPriceList@@UBEPAUCRuntimeClass@@XZ` | 0x00573dc0 | 6 | code | 1 | 00404f50 | exact outside relocations (2/2 unmasked, 1 sites); linked differs (3/6 B, first diff 1) |
| 48 | `??0TSortByPriceList@@QAE@XZ` | 0x00573de0 | 18 | code | 2 | 00404f70 | exact outside relocations (10/10 unmasked, 2 sites); linked differs (12/18 B, first diff 4) |
| 49 | `??_GTSortByPriceList@@UAEPAXI@Z` | 0x00573e10 | 30 | code | 2 | 00404fa0 | exact outside relocations (22/22 unmasked, 2 sites); linked differs (24/30 B, first diff 4) |
| 50 | `??1TSortByPriceList@@UAE@XZ` | 0x00573e40 | 5 | code | 1 | 00404fd0 | exact outside relocations (1/1 unmasked, 1 sites); linked differs (2/5 B, first diff 1) |
| 51 | `?ISortByPriceList@TSortByPriceList@@QAEXXZ` | 0x00573e60 | 7 | code | 0 | 00404ff0 | exact outside relocations (7/7 unmasked, 0 sites); linked raw exact |
| 52 | `?Compare@TSortByPriceList@@UAEFPAD0@Z` | 0x00573e80 | 29 | code | 0 | 00405010 | exact outside relocations (29/29 unmasked, 0 sites); linked raw exact |
| 53 | `?CreateObject@TIndexAndRankList@@SGPAVCObject@@XZ` | 0x00573eb0 | 80 | code | 7 | 00405040 | exact outside relocations (52/52 unmasked, 7 sites); linked differs (68/80 B, first diff 3) |
| 54 | `?GetRuntimeClass@TIndexAndRankList@@UBEPAUCRuntimeClass@@XZ` | 0x00573f20 | 6 | code | 1 | 004050b0 | exact outside relocations (2/2 unmasked, 1 sites); linked differs (3/6 B, first diff 1) |
| 55 | `??0TIndexAndRankList@@QAE@XZ` | 0x00573f40 | 18 | code | 2 | 004050d0 | exact outside relocations (10/10 unmasked, 2 sites); linked differs (12/18 B, first diff 4) |
| 56 | `??_GTIndexAndRankList@@UAEPAXI@Z` | 0x00573f70 | 30 | code | 2 | 00405100 | exact outside relocations (22/22 unmasked, 2 sites); linked differs (24/30 B, first diff 4) |
| 57 | `??1TIndexAndRankList@@UAE@XZ` | 0x00573fa0 | 5 | code | 1 | 00405130 | exact outside relocations (1/1 unmasked, 1 sites); linked differs (2/5 B, first diff 1) |
| 58 | `?IIndexAndRankList@TIndexAndRankList@@QAEXXZ` | 0x00573fc0 | 7 | code | 0 | 00405150 | exact outside relocations (7/7 unmasked, 0 sites); linked raw exact |
| 59 | `?Compare@TIndexAndRankList@@UAEFPAD0@Z` | 0x00573fe0 | 47 | code | 0 | 00405170 | exact outside relocations (47/47 unmasked, 0 sites); linked raw exact |
| 60 | `?classTMinister@TMinister@@2UCRuntimeClass@@B` | 0x007043e0 | 24 | data | — | 00442000 | exact outside relocations (12/12 unmasked) |
| 61 | `?classTForeignMinister@TForeignMinister@@2UCRuntimeClass@@B` | 0x007043f8 | 24 | data | — | 00442018 | exact outside relocations (12/12 unmasked) |
| 62 | `?classTSortByPriceList@TSortByPriceList@@2UCRuntimeClass@@B` | 0x00704448 | 24 | data | — | 00442098 | exact outside relocations (12/12 unmasked) |
| 63 | `?classTIndexAndRankList@TIndexAndRankList@@2UCRuntimeClass@@B` | 0x00704460 | 24 | data | — | 004420b0 | exact outside relocations (12/12 unmasked) |
| 64 | `??_7TMinister@@6B@` | 0x00704570 | 48 | data | — | 00442130 | all pointer-masked (48 reloc bytes) |
| 65 | `??_7TForeignMinister@@6B@` | 0x007045b0 | 152 | data | — | 00442170 | all pointer-masked (152 reloc bytes) |
| 66 | `??_7TIndexAndRankList@@6B@` | 0x00704668 | 72 | data | — | 00442228 | all pointer-masked (72 reloc bytes) |
| 67 | `??_7TSortByPriceList@@6B@` | 0x007046c0 | 72 | data | — | 00442280 | all pointer-masked (72 reloc bytes) |
| 68 | `??_C@_0BC@HBHP@TIndexAndRankList?$AA@` | 0x0074c868 | 18 | data | — | 0044cfa0 | raw exact |
| 69 | `??_C@_0BB@LAOB@TSortByPriceList?$AA@` | 0x0074c880 | 17 | data | — | 0044cfb8 | raw exact |
| 70 | `??_C@_0BB@DMLO@TForeignMinister?$AA@` | 0x0074c894 | 17 | data | — | 0044cfcc | raw exact |
| 71 | `??_C@_09ECOD@TMinister?$AA@` | 0x0074c8a8 | 10 | data | — | 0044cfe0 | raw exact |
```

## Evidence summaries

### umin-a (identity)

```json
{
 "identity": {
  "build": "4957942580f73c0accd8b354a3e4c15c3ddb189e977ae484153935546f7f2c9d",
  "module": "6a6bcb41987c6e46a128df291dbf756d8d21ee7137a730e261b6d443907135d1",
  "object": "05c51ef8a59a4037976647622ee74ee9c0d2f3da9cb379d426b8041b09ac7514"
 },
 "schema": 1,
 "summary": {
  "data": {
   "bytes_compared": 110,
   "bytes_equal": 110,
   "exact": 4,
   "exact_outside_relocations": 8,
   "missing": 0,
   "objects": 12,
   "relocation_bytes": 392
  },
  "functions": 59,
  "gaps": {
   "compared": 11,
   "exact": 11,
   "exact_bytes": 176,
   "layout_differences": 6
  },
  "linked": {
   "compared": 59,
   "exact": 18,
   "exact_bytes": 345,
   "exact_with_padding": 18,
   "exact_with_padding_bytes": 480,
   "missing": 0
  },
  "object": {
   "bytes_compared": 9992,
   "bytes_equal": 3392,
   "compared": 59,
   "exact_outside_relocations": 49,
   "missing": 0,
   "raw_exact": 18,
   "relocation_bytes": 1296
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

### umin-b (identity)

```json
{
 "identity": {
  "build": "13650632c805df9908b686cf8e1f8cf59c049815c438d68f11d1ec299414f316",
  "module": "6a6bcb41987c6e46a128df291dbf756d8d21ee7137a730e261b6d443907135d1",
  "object": "cfd03e390057490b2f2747edc56b1582b4471fd8e5f9e82736b42eca7f6b5404"
 },
 "schema": 1,
 "summary": {
  "data": {
   "bytes_compared": 110,
   "bytes_equal": 110,
   "exact": 4,
   "exact_outside_relocations": 8,
   "missing": 0,
   "objects": 12,
   "relocation_bytes": 392
  },
  "functions": 59,
  "gaps": {
   "compared": 11,
   "exact": 11,
   "exact_bytes": 176,
   "layout_differences": 6
  },
  "linked": {
   "compared": 59,
   "exact": 18,
   "exact_bytes": 345,
   "exact_with_padding": 18,
   "exact_with_padding_bytes": 480,
   "missing": 0
  },
  "object": {
   "bytes_compared": 9992,
   "bytes_equal": 3392,
   "compared": 59,
   "exact_outside_relocations": 49,
   "missing": 0,
   "raw_exact": 18,
   "relocation_bytes": 1296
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

## Two-build file digests

| file | build-a size | build-a SHA-256 | build-b size | build-b SHA-256 |
|------|--------------|-----------------|--------------|-----------------|
| `UMinister.obj` | 40509 | `aa0b7fc4637712476a8b9bac63d4b102ea9ba3fa99f8fbbf7a282562f98eaaeb` | 40509 | `9e52d6700cf544fcdfaa5b8d5b2aaacd975bfe2d45a7a47baea3a4d3b5aee711` |
| `host.obj` | 37712 | `680c315639a2b4e74d97167747f223416c16ea5d6febdd81676f0985aa302d38` | 37712 | `ab108306fc1ca84806ced61bf940277929ccb91091d4c45bfe71b614ae2826d6` |
| `host.exe` | 358400 | `4957942580f73c0accd8b354a3e4c15c3ddb189e977ae484153935546f7f2c9d` | 358400 | `13650632c805df9908b686cf8e1f8cf59c049815c438d68f11d1ec299414f316` |
| `host.map` | 314521 | `06e7627602d96d80f11d83815229b228a135215ec84a2b61d55116f7b837bd69` | 314521 | `1fcfa210e5a3fc50fa0946032fef048d2c333cb53374a771e4beaf1a1c0e6c9b` |

## Residual code members (10)

- `?ReadFrom@TForeignMinister@@UAEXPAVTStream@@@Z` (`0x00570860`, 338 B): 107/322 unmasked bytes equal. Residual: whole-function register-role rotation only (target `esi`=stream/`edi`=this/`ebp`=p+loop count; build picks `edi`=stream/`ebp`=this/`esi`=p/`ecx`=count). Statement order, all calls, version branches and swap loops already match; declaration-order permutations had no effect.
- `?SetBuyPriorities@TForeignMinister@@UAEXXZ` (`0x00570c30`, 240 B): 180/204 unmasked bytes equal. Moved: loop-2 bound fixed to `GetSize() <= 6 ? GetSize() : 6` (target emits `jle`, ours had `jl`). Residual: target frame is 16 B vs our 12 B (target gives the `this` copy a dedicated low slot) and esi/edi roles swapped (`esi`=list/`edi`=i in target). Declaration-order permutations (all 4 orders) had no effect on VC5's choice.
- `?PriceCheck@TForeignMinister@@UAEXXZ` (`0x00570ec0`, 206 B): 176/178 unmasked bytes equal (was 19/178). Closed by: (1) materializing the `TechLevel >= 0` result as a named `bool` (target emits `setge`+retest); (2) hoisting `gTechMgr` into a named per-iteration `TTechMgr *tm` local, which moves the global load before the `movsx` and matches the target's edx scheduling. Residual: one vtable load uses `edx` in target vs `eax` in build.
- `?DoFirstTurnDiplomacy@TForeignMinister@@UAEXXZ` (`0x005711c0`, 982 B): 66/902 unmasked bytes equal. Residual: prologue shape differs (target saves 4 regs, `this`→ebx, interleaves the first `country_` load into the push sequence; build saves 5 regs, `this`→ebp, frame 0xdc vs 0xd8). Needs whole-function allocation work, not micro-steering.
- `?SetEmpirePolicies@TForeignMinister@@UAEXXZ` (`0x005716f0`, 345 B): 10/301 unmasked bytes equal (was 8/301). Moved: removed the `countryId` local — the target re-reads `country_->field12c_` at each use (CSE only within loop regions between calls). Residual: target keeps `this`→edi and spills `i` to a push-slot, build duplicates the counter across two regs and spills `this`; interleaved-push prologue vs plain 5-push prologue.
- `?DoDevelopmentGrants@TForeignMinister@@UAEXXZ` (`0x005718b0`, 1302 B): 116/1146 unmasked bytes equal. Not advanced this session; same role/shape class as the other big functions.
- `?DoProposeTreaties@TForeignMinister@@UAEXXZ` (`0x00571f20`, 1730 B): 303/1446 unmasked bytes equal. Not advanced this session.
- `?DeservesToBeEnemy@TForeignMinister@@UAEDJ@Z` (`0x005727b0`, 514 B): 125/490 unmasked bytes equal. Moved: the threshold table is now assigned high-table-first (`arr[5..9]=27,23,19,16,14` before `arr[0..4]=21,18,15,13,11`) and the dead `arr[9]=0` write dropped — matches the target's store order (B table, idx read, A table, 300/150/100/60 overwrite). Residual: target frame 0x30 with 3 saved regs, build 0x38 with 4 (`edi`), i.e. two extra spill slots.
- `?GetRelationshipDeficit@@YAHHH@Z` (`0x00572ba0`, 104 B): 75/92 unmasked bytes equal (was 56/92). Moved: the deficit expression duplicated into the branch (`if (field1e0_[i][b] - base > max) max = field1e0_[i][b] - base;`) with a named `base` for the `field1e0_[a][b]` term. Residual: register rotation only — target `esi`=index/`edi`=max/`ebx`=a; build `esi`=a/`edi`=index/`ebx`=max. Declaration order, guard order and `int max` placement variants had no effect.
- `?DoUsualSubsidyRule@TForeignMinister@@UAEXXZ` (`0x00572c30`, 3165 B): 168/2845 unmasked bytes equal. Not advanced this session.

## Input audit

```json
{
 "binary_inputs": 2,
 "byte_arrays": 0,
 "bytes_found_in_reference": 0,
 "constant_return_bodies": 54,
 "empty_bodies": 89,
 "hex_string_literals": 0,
 "inline_asm_lines": 0,
 "number_arrays": 1,
 "placeholder_marker_lines": 0,
 "reference_searched": true,
 "schema": "openimp2-input-audit-1",
 "sequences_found_in_reference": 0,
 "source_files": 3,
 "source_lines": 1866,
 "string_literals": 1,
 "string_literals_in_reference": 1,
 "tool": "input_audit.py",
 "tool_version": "1"
}
```

`binary_inputs: 2` are the two hashed build scripts (`compile.sh`, `build.sh`) passed via
`--input`; the source-side criteria are all zero (no inline asm, byte arrays, hex
literals, placeholders, or target-byte/reference matches). `number_arrays` dropped from
2 to 1 because DeservesToBeEnemy's table initializer became plain assignments.

## Round-2 session notes (what moved each function)

- **SetBuyPriorities (168 → 180/204):** the target's 4th, untouched frame slot is the
  record array's tail: `short rec[4]` (only `[0]`/`[1]` written, `Insert((char*)rec)`)
  reproduces the 16-byte frame and shifts every esp-relative offset into agreement.
  `short rec[3]` gives the same score, `short rec[2]` + a spare local does nothing, and
  the W1 declaration order (`list`, `i`, `rec[4]`) is required - reordering `i` first or
  adding a second loop variable re-breaks the frame. Residual: pure esi/edi role swap
  (target `esi`=list/`edi`=i).
- **DeservesToBeEnemy (90 → 125/490):** decompilation corrections, all from full
  callee-pops frame mapping of the target:
  1. the target DOES write `arr[9] = 0` (via the shared zero register, not an immediate -
     the round-1 "no arr[9] store" reading was wrong);
  2. `highFactor = arr[idx*2+5]` is read BEFORE the A-table/threshold overwrites;
  3. the threshold value is a SECOND read of `arr[idx*2+5]` AFTER `arr[5..9]` are
     overwritten with `300,150,100,60,0` - the 300/150/100/60 table IS the post-overwrite
     high slot;
  4. `char result = 0;` must be declared immediately after `arr[9] = 0;` so VC5
     materializes one zero in a register for both stores (`xor edx,edx` + `mov [esp+X],edx`
     + `mov byte [esp+Y],dl`) - placing it after the `GetEconomicTurn()` call breaks the
     sharing;
  5. the branches are inverted versus the round-1 decomp: the target is
     `if (Check(...) != 0) { GetSimpleMightInArmy() > lowFactor*4 -> m169/m170 }`
     `else { m152() > highFactor*4 -> m171/m172 }`.
  Residual: frame 0x38/4 saved regs vs 0x30/3 (two extra spill slots), edi saved in the
  prologue vs the target's late `push edi` before the A-table stores, and the shared-zero
  register is `eax` in the build vs `edx` in the target.
- **PriceCheck (176/178, unchanged):** exhausted the named-local space this round - chained
  `tm->Player(...)->TechLevel` (drops the named `tech`, 164), constant-first `0 <=`
  spelling (176), named receiver local (157), named `offer` result (176), split decl of
  `tm`/`tech` (176), `!(x < 0)` (176), int `level` temp (176). The last 2 bytes are still
  the first vtable load (`edx` in target, `eax` in build); the other two vtable loads use
  `edx` in both.
- **GetRelationshipDeficit (75/92, unchanged):** reversed subtraction spelling is worse
  (74), `register` hints are neutral (75), named `cur` temp is much worse (56). Residual
  stays the index/max/base register rotation.
- **SetEmpirePolicies / ReadFrom / the three far functions:** not advanced this round;
  recorded blockers stand (whole-function esi/edi/ebp rotation and prologue shape).


## Round-3 session notes (levers probed; no source change survived)

All round-3 sweeps ended neutral or negative, so the banked source is unchanged from the
round-2 best state (builds/evidence below remain valid for it).

- **SetBuyPriorities (180/204, esi/edi swap):** swept all four counter declaration/init
  placements (`short i;` + `for (i = 0;...)` control, scoped `for (short i = 0;...)` with
  a separate `j` in loop 2, `i` declared after `rec[4]`, init split out of the loop) -
  all byte-identical to the control at 180/204; a named loop bound `short n =
  list->GetSize(); if (n > 6) n = 6;` regresses hard (133/206, frame +4). Conclusion: the
  swap is allocator-intrinsic for this shape; note the "first=3" seen in compare output is
  the masked SEH-handler byte, not a frame break.
- **DeservesToBeEnemy (125/490):** mapped the full allocation chain. Our build materializes
  the shared zero in `eax`, which kills `eax`'s `idx*8` value and forces an edi address
  walker for the `arr[idx*2+5]` reads; the target keeps the zero in `edx` from before the
  `movsx`, so `eax` carries `idx*8` to the second read and no walker exists - that is what
  frees edi for a late `push edi`, lets `a`'s dead incoming-arg slot absorb the v1/v2
  float spills, and gives the target its 0x30 frame with 3 saved regs. Moving
  `char result = 0;` earlier (top of function / after the arr declaration) to force an
  early zero materialization regresses (109/490 - the result STORE must stay late);
  reading both factors before the A-table stores also regresses (51/490). No third
  zero-initialized slot exists in the target frame map. The zero-in-edx-vs-eax pick remains
  unexplained by any statement-order lever tried.
- **PriceCheck (176/178):** final two attempts - `canTrade` declared before `tm`/`tech`,
  and `tech` declared before `tm` - both 176/178. Ten named-local shapes have now been
  tried across two rounds; the last 2 bytes (first vtable load `edx` vs `eax`) are not
  reachable by declaration order, receiver naming, or bool placement.
- **Skeleton maps recorded for the far functions** (from target disassembly, for the next
  session):
  - DoFirstTurnDiplomacy (0x5711c0, 982 B): 4 saved regs (ebx,ebp,esi,edi), frame 0xd8,
    `this`->ebx, inter-prologue `mov eax,[ebx+4]` load, zero constants
    `0xffffffff / 0xffffd8f2 / 0xffffd8f1` stored to [esp+0x30/0x34/0x2c], countryId to
    [esp+0x28], loop counter esi, `lea edi,[esp+0x40]` table walker, `gResourceFlags`
    byte table at 0x74fce0 drives the branch, inner reads via [ebx+0x1bc].
  - DoDevelopmentGrants (0x5718b0, 1302 B) / DoProposeTreaties (0x571f20, 1730 B) /
    DoUsualSubsidyRule (0x572c30, 3165 B): all three use the C++ EH prologue
    (`push -1; push handler 0x6da15a/0x6da17a/0x6da19a; mov eax,fs:[0]; push eax`), i.e.
    /GX frames with unwindstate - our candidates must keep their own EH frames; the
    mismatches are body allocation, not the prologue.
  - SetEmpirePolicies: no shared-zero pattern exists in the target (only `xor bl,bl` for
    bVar); the shared-zero lever does not apply there. Residual stays: target keeps
    `this`->edi with `i` in esi+slot, our build duplicates the counter across two regs and
    spills `this`.


## Round-4 session notes (far-function rebuilds: +275 bytes)

- **DoProposeTreaties (64 -> 303/1446, +239):** two decomp-alignment fixes cascaded:
  1. `int countryId = country_->field12c_;` (the target sign-extends the field into a
     dword local; our `short` kept a 16-bit slot and 16-bit compares);
  2. the totals loop condition re-calls `gDiplomacyMgr->GetCount()` every iteration
     (`for (i = 0; i < gDiplomacyMgr->GetCount(); i++)`) - the target does NOT hoist it.
  The Ghidra `fStack_4c = -NAN` in the list-walk is NOT a float NaN - the target asm stores
  `mov dword ptr [esp+X], 0xffffffff` (an `int target = -1` sentinel, exactly our source);
  Ghidra float-typed the slot. Residual: prologue (target this->ebp/frame 0x4c vs build
  this->ebx/0x48) plus remaining body allocation.
- **DoFirstTurnDiplomacy (22 -> 58/902, +36):** three fixes:
  1. `bestCountry=-1 / bestScore=-9998 / secondScore=-9999` are initialized in the FIRST
     block (right after countryId), not before the d-loop - the target's early
     `mov [esp+0x30/0x34/0x2c], -1/-9998/-9999` stores;
  2. `int countryId` (same movsx-dword pattern as DoProposeTreaties);
  3. the walk-loop cell index is computed with a SECOND bounds check inside
     `if (idx != -1)`: `short cellIndex = -1; if (in-bounds) cellIndex = (short)(s.y +
     s.x*108);` (Ghidra shows both the int and short computations with separate guards).
  Tried and rejected: `rand() % 2` spelling (51 < 58 - the decomp's sign-fixup rendering is
  Ghidra noise for `rand() & 1`); clamp form `c != 4 && v > -5` (41 < 42).
  Residual: prologue rotation (target this->ebx with inter-save country_ load vs build
  this->ebp with all-saves-first) and frame 0xd8 vs 0xdc.
- **DoDevelopmentGrants (111/1146, score unchanged, semantics improved):** the decomp shows
  a shared `int grant` variable written by the notch==2 block (`grant = 0` when
  budget < 4000, `grant = 1000` after `budget -= 1000`) and read in the final
  notch==1 loop - our dead `int dummy = 0;` filler is replaced by real grant stores, and
  the final-loop alternatives (do-while on `budget > 1000` vs while-n + break,
  `budget = 0` vs `budget -= 1000` then `budget = 0`) all score identically (106-111);
  the round-2 loop form scores best (111) so it is kept, now with the real grant stores.
  Ghidra's `fStack_18 = -NAN` for the `int target = -1` sentinel is the same float-typing
  artifact as in DoProposeTreaties.
- **SetBuyPriorities (180/204):** the three counter-placement forms from the round-2 lead
  are all byte-identical to the control; the esi/edi swap is allocator-intrinsic.
- **ReadFrom (107/322):** `p` declared first, `&requests_[0]` spellings, per-loop walker
  pointer - all neutral (107/322).
- **Process note:** the round-4 canonical builds initially compared against a stale
  `build-a/` copy (round-2 objects); the copy step is part of the finalize checklist now.


## Round-5 session notes (decomp-alignment sweep: +30 bytes)

- **DoUsualSubsidyRule (143 -> 168/2845, +25):** two loop-form fixes:
  1. the chosen-search loop is a countdown-for: `for (n = list->GetSize(); 0 < n; n--)`
     with the `chosen != -1` break inside (+20);
  2. the resource search keeps the round-2 lead's condition form
     `for (i = 0; i < 28 && resource == -1; i++)` (+5).
  Tried and rejected: cont-loop as do-while-top-break (139), cont-loop as
  for-countdown (153), big final loop as countdown-to-zero (156 - the target's
  `iStack_4c != 0` countdown is Ghidra noise for our while-n form), float funds literals
  `funds > 4000.0f` (136, adds constant-pool relocations), `1.0f < maxRes` operand order
  (neutral).
- **DoDevelopmentGrants (111 -> 116/1146, +5):** the first-loop score comparison is the
  duplicated-expression form
  `if (country_->m167(target, -1) < gGreatPowers[target]->m167(country_->field12c_, -1)
  && budget >= 1000)` - no named `score` local (Ghidra's `fStack_18 = (float)fVar11`
  is VC5 reusing the dead `target` slot for the score, not a source-level reuse).
  `int countryId` alone also gives 116 but combined with the expression form drops to
  114 - the two are alternatives, not additive; the expression form is kept.
- **DeservesToBeEnemy (125/490, unchanged):** bounded attempts spent. Target frame map
  confirms no third zero-initialized slot exists (the only byte store is `result` at
  [esp+0x13]); the chained-assignment form `char result = (char)(arr[9] = 0);` scores
  124 (-1). The zero-register pick (eax vs edx) remains unexplained.
- **DoProposeTreaties tail verified correct at asm level:** the target's x87 sequence for
  the final condition is `fild`-free `fld m189; fstp slot; fld m159; fmul slot; fcomp
  offer` - exactly `m159() * m189() < m201(i)` as our source spells it; Ghidra's
  `fVar15 * fStack_3c` rendering (suggesting `* max165`) is slot-reuse noise.
- **SetBuyPriorities / ReadFrom / PriceCheck / GetRelationshipDeficit:** floors confirmed,
  unchanged as expected.


## Round-6 session notes (x87/load-placement sweep: +8)

- **DoFirstTurnDiplomacy (58 -> 66/902, +8):** scoping the counts-loop counter
  (`for (int ic = 0; ic < 28; ic++)`) plus the effects-loop counter
  (`for (int ie = 0; ie < 28; ie++)`) while keeping the walk-loop on the shared `i`
  moves the prologue toward the target's shape. Two process lessons recorded:
  1. a partial bank (only the effects-loop half of a two-edit variant) produces a
     DIFFERENT prologue than the full variant - always bank the exact measured variant;
  2. a scoped counter whose body still references the outer counter compiles but is
     semantically broken (the +7 "gain" was stale-i garbage; the honest body-fixed form
     scores 59 < 66 - the shared-i walk loop is correct AND better).
  Residual: prologue rotation (target this->ebx with inter-save country_ load and frame
  0xd8 vs build this->edi.../0xdc).
- **DoUsualSubsidyRule (168/2845, unchanged):** x87 walk of the amount-selection block.
  The target compares funds via `fild dword [esp+0x20]; fcomp [rdata float]` against the
  pooled 4000.0f/2000.0f/0.0f constants (0x7044b4/bc/a0), with maxRes via
  `fld; fcomp` against 2.2f/2.3f/1.9f/1.0f (0x7044ac/b0/b8/c0) - our build has the four
  maxRes fld/fcomp pairs but INT compares for funds. Adding the float literals
  (funds > 4000.0f/2000.0f/0.0f) inserts three constants into the TU-wide rdata pool,
  shifting every later float constant's address and scoring NET -12 (136 < 148) - the
  pool is a global-order structure; matching it needs the whole TU's literal multiset in
  target first-use order. Immediate-bound spellings (9 < deficit / 24 < deficit) are
  neutral (VC5 canonicalizes the branch form).
- **DoDevelopmentGrants (116/1146, unchanged):** the m167 x87 block was already aligned by
  the round-5 duplicated-expression form (fstp score-slot; call; fld; fcomp - matches).
- **DoProposeTreaties (303/1446):** scoping the scores-loop counter regresses hard
  (199 < 303) - the `goto make_list` register state depends on the shared counter; DPT's
  tail x87 was verified exact at asm level in round 5.
- **Parked floors:** unchanged, no cross-perturbation.


## Round-7 session notes (float-pool inventory; no source change survived)

The round-6 "TU-global pool" hypothesis was tested and REFUTED as a scoring mechanism:
`fcomp`/`fild` constant addresses are RELOCATION SITES and are masked in every comparison,
so the pool's address order does not affect the byte score at all - only instruction
SHAPES matter. The round-6 -12 for the float-literal variant was local instruction-mix
displacement, not cross-function pool shifts.

**Target float-constant pool inventory (address order = original first-use order):**

| address | value | users in this module |
|---|---|---|
| 0x704490 | double 100.0 | SetBuyPriorities (`* 100.0`) |
| 0x704498 | double 0.3 | DoDevelopmentGrants (`* 0.3`) |
| 0x7044a0 | float 0.0 | DoUsualSubsidyRule funds>0 compares (x2) AND DoProposeTreaties totals inits |
| 0x7044a4 | float -0.25 | DoProposeTreaties (`* -0.25f`) |
| 0x7044a8 | float 0.5 | DeservesToBeEnemy (`* 0.5f`) |
| 0x7044ac-0x7044c0 | 2.2f / 2.3f / 4000.0f / 1.9f / 2000.0f / 1.0f | DoUsualSubsidyRule |
| 0x7044c4 | float -1.0 | UNREFERENCED by the 59 functions (content clue) |
| 0x7044c8 | double 0.0 | UNREFERENCED by the 59 functions (content clue) |

The order confirms the original file's float-first-use order: SetBuyPriorities <
DoDevelopmentGrants < DoProposeTreaties (totals 0.0f before -0.25f, same function) <
DeservesToBeEnemy < DoUsualSubsidyRule - matching OUR current file order, so the pool
layout is already aligned and no reordering is possible or needed. The two unreferenced
constants (-1.0f, a trailing 0.0) are the one real content clue: the original TU had
float uses we have not reconstructed (possibly in unreconstructed functions or dead
stores).

**Measured experiments this round (all reverted):**
- funds>4000.0f/2000.0f float literals (DUSR conditions 1/2): 160/2837 vs 168 - NET LOSS.
  Our int compares match more of the target's surrounding bytes than the fild/fcomp form;
  the target's fild/fcomp region for the funds compares remains unmatchable by source
  shape (ours keeps int `cmp` there, the target has `fild; fcomp` - a ~12-byte permanent
  mismatch).
- funds>0.0f (condition 3): 161/2833 vs 168 - NET LOSS (-7).
- DPT propose-loop scoped counter: 303 neutral (fully-renamed form) / 71 with stale-body
  (the stale-counter trap again).
- Every measurement was cross-checked against the SUM of per-function equal bytes after a
  stale-comparison incident (comparing a new build against a remembered older score);
  the sum is the only trustworthy aggregate.

**Net: no source change; builds/evidence regenerated from the identical source (new
timestamps/digests only). All scores unchanged from round 6.**


## Round-8 session notes (content investigation of the dead pool constants: RESOLVED)

The two "unreferenced" target constants were investigated exhaustively:

1. **byte-level scan of the ENTIRE .text section** for the 4-byte little-endian addresses
   0x7044c4 (-1.0f) and 0x7044c8 (0.0 double): zero operand references anywhere in the
   image - no instruction of any form reads them.
2. **pointer scan across ALL sections** (data/rdata/tables): zero pointers to them.
3. They are therefore DEAD rdata pool entries - VC5 emitted them from literals in the
   original source whose uses were optimized away (invisible in both the decompilation and
   the disassembly).

**RESOLUTION: our own build's rdata pool contains the same phenomenon.** Our main rdata
chunk (252 B, between member boundaries - part of the scored gaps) ends with
`... 2.2f, 2.3f, 1.9f, -1.0f` - the same trailing `-1.0f` the target carries at
0x7044c4 - and opens with a `double 0.0` region, matching the target's trailing
`double 0.0` at 0x7044c8. The reconstruction ALREADY reproduces both dead entries: the
gap-scoring counts them as equal bytes wherever our constant layout coincides with the
target's (round-5 evidence: gaps 11/11 exact, 176 equal bytes). No honest source edit can
or should remove them; adding new code to "explain" them would only perturb the pool.

**Full pool comparison (ours vs target):** ours additionally pools `2.0f` (DPT
`max164 < 2.0f`) which the target's scanned window does not show (likely pooled
elsewhere in its gaps); ours lacks `4000.0f/2000.0f` (the DUSR funds compares - our int
compares match more surrounding bytes than the target's `fild/fcomp` form, per the
round-6 measurement); everything else matches value-for-value.

**Conclusions for the module identity:** the original UMinister.cpp TU is fully covered
by the 59-function census (no missing functions - the dead constants are dead, not
orphaned); the two dead entries are reproduced by our source as-is; no further
content investigation is possible from the binary - recovering the exact dead
expressions would require the original source.

**No source change this round. Builds/evidence/audit remain consistent (regenerated with
fresh timestamps in round 7's finalize; identity digests unchanged).**


## Round-9 session notes (closure hunt: `?PriceCheck` two bytes from exact)

**Result: no source change survived; the module state is unchanged (49 / 59 exact outside
relocations, 3,392 / 9,992 unmasked bytes).** The evidence in
`.local/evidence/modules/umin-{a,b}.json` still describes the current source (verified by a
fresh canonical build of the identical source: same summary, same per-member scores).

`?PriceCheck@TForeignMinister@@UAEXXZ` stays at **176 / 178 unmasked bytes equal,
first_difference 12, differing_bytes 27** (object comparison; the 27 includes the 25
relocation-site bytes). The residual is exactly TWO unmasked bytes, both at the FIRST
virtual call of the function:

| offset | target | candidate |
|---|---|---|
| 0x3b | `8b 11` `mov edx,[ecx]` | `8b 01` `mov eax,[ecx]` |
| 0x3d | `ff 92 e0 00 00 00` `call [edx+0xe0]` | `ff 90 e0 00 00 00` `call [eax+0xe0]` |

The candidate loads `country_`'s vtable pointer into EAX; the target uses EDX. The other
TWO virtual calls of the same function (`gTradeMgr->GetPrice(i)` at 0x5e and
`country_->m122(i,amount)` at 0xb0) already use EDX in both the target and the candidate,
so the function is one register choice away from byte-exact.

**Root cause of the wall (measured, not guessed).** VC5 picks the vtable scratch register
from a free-register pool (documented elsewhere in this project as `[EAX, EDX, ECX]`)
according to what is live at that point. In the target EAX is NOT free at the offer call,
so the pool falls through to EDX. Everything around it is byte-identical in both
compilations (same prologue, same `xor ecx,ecx / test eax,eax / setge cl / test cl,cl /
je` bool materialisation, same `movsx edx,[eax+0x12c]` argument, same
`cmp ax,0xffff / je` short compare), and the TechLevel result in EAX is consumed by
`test eax,eax` BEFORE the vtable load - so no source-level expression can keep EAX
occupied there without adding instructions the target does not have. The choice is
therefore decided inside VC5's allocator, not by the source tree.

**Levers swept this round (all inert - byte-identical output, or a regression that was
reverted):** nested `if` instead of `&&`; `continue` and `goto` control-flow forms;
`-1 !=` operand order; `(short)` cast on the offer; a named `short offer` / `int offer`
local; named `bool ok`; `bool canTrade = (x >= 0) ? true : false`; `!(x < 0)`; `0 <= x`;
an `int level` temp between the call and the compare; `this->country_`; a `TCountry *c`
alias (regresses to 157/178); a `TCountry &cref` reference (regresses); `tm`/`tech`
declaration swaps (169/178); `tm` hoisted out of the loop (4/178); `tech` chained off
`gTechMgr->Player(...)` (169/178); `price` hoisted before the guard; `if (canTrade == true)`;
`offer + 1 != 0`; parenthesised operands. Thirty-eight compilations in total; the best
score seen was 176/178 (the current state).

**Conclusion:** `?PriceCheck` is parked at 176/178. The last two bytes are the vtable
scratch register of the first virtual call, and every source-level spelling that keeps the
rest of the function byte-identical leaves VC5's choice at EAX.

**Occupancy axis (applied this round, confirms the wall).** The scratch is taken from the
free pool `[EAX, EDX, ECX]`, so making EAX busy at the offer call would force EDX. It
cannot be made busy: the only value in EAX there is the `TechLevel` result, consumed by
`test eax,eax` at 0x2b of the function, and a value live across the call cannot stay in
EAX anyway (the call clobbers it). Four occupancy probes were compiled to confirm:
naming the `TechLevel` result (`int level = tech->TechLevel(1, i);` - the EAX temp then
lives until the compare), using the result twice, keeping the `country_->field12c_`
argument in a named short, and using the level inside the guarded body. All four keep the
scratch at EAX (`mov eax,[ecx]` / `call [eax+0xe0]`) and leave the member at 176/178 with
the same two unmasked differences (offsets 59 and 61). At the load site BOTH candidate
registers are free in both compilations, so the rotation is the allocator's own ordering
rather than a source-level occupancy - the same conclusion the project reached for the
other pure-allocation wall.


## Round-10 session notes (closure hunt: the two smallest gaps re-tested on the creation-order axis)

**Result: no source change survived; the module state is unchanged (49 / 59 exact outside
relocations, 3,392 / 9,992 unmasked bytes).** The stored evidence still describes the
current source (a fresh canonical build of the identical source reproduces the same
summary and the same per-member scores).

- `?GetRelationshipDeficit@@YAHHH@Z` — **75 / 92 unmasked bytes equal, first_difference
  5, differing_bytes 26**. The residual is a three-way callee-saved rotation: the target
  holds the loop index in **ESI**, the accumulator in **EDI** and the first argument in
  **EBX** (which the base value then overwrites), while the candidate holds the argument
  in ESI, the index in EDI and the accumulator in EBX. The claim order in the target is
  (index, accumulator, argument); the candidate's is (argument, index, accumulator). The
  target's IR creates the accumulator before the group address (`xor ecx,ecx` precedes
  `add eax,ebp`), so the levers tried were the creation/declaration orders:
  `int max` before `int i`; a scoped `for (int i = 0; …)` counter; a combined
  `int i, max = 0;`; `register int i`; the guard reversed (`IsLive(i) && a != i`); a named
  `cur` temporary for the deficit; the base hoisted out of the loop; `max` declared after
  the loop; the loop written as a `while`; and `static int max`. Every one of them is
  byte-identical to the banked candidate (75/92, differences at 5, 7, 9, 13, 22, 39, 57,
  65, 84, 86, 90, 91, 93, 97, 98, 99, 100) or a regression that was reverted
  (guard order 65, named `cur` 56, hoisted base 9, `static` 1). Ten compilations; the
  declaration order does not move the callee-saved claim order here.
- `?SetBuyPriorities@TForeignMinister@@UAEXXZ` — **180 / 204 unmasked bytes equal,
  first_difference 3, differing_bytes 42**. The residual is the two-way swap of the
  callee-saved roles: the target holds the list pointer in **ESI** and the counter in
  **EDI**, the candidate the other way round (`mov edi,eax` after the allocation vs
  `mov esi,eax`). The banked `short rec[4]` frame slot (which reproduces the target's
  16-byte frame) is kept. Declaration-order permutations of `list` / `i` / `rec[4]` were
  re-checked and remain byte-identical, and the frame is sensitive to that order, so the
  swap cannot be bought with a reordering.

**Conclusion:** both members are parked at 75 / 92 and 180 / 204. The residual in each is
the callee-saved claim order (a rotation of the same values), the same allocator-internal
family already recorded for `?PriceCheck`'s vtable scratch and `?StartTradePhase`'s
`this`.


## Ledger expectation

The two builds are isolated, deterministic apart from timestamps, and share the same module
identity digest `6a6bcb41987c6e46a128df291dbf756d8d21ee7137a730e261b6d443907135d1`. The private source tree contains complete candidate definitions for every listed code member plus the two unlisted destructor thunks, with the 12 emitted data rows; residuals are recorded above rather than hidden.

## Round 11 (survey-and-decode lane, 2027-01-01, glm-5.3-flash default effort)

**Result: one member advanced (`?SetEmpirePolicies` 10 → 12/301 object, +2; linked length now
EXACT 345 = 345), 49/59 held, 0 regressions. Canonical evidence regenerated under the current
tool. Two new wall candidates recorded (below). No member closed — the second decode target
was conditional on closing the first and was not started.**

### Tool-semantics note (F8 follow-up — read before diffing any numbers)

The stored pre-round evidence (`3392/9992`) does NOT reproduce under the current tool: the same
stored object re-measures **3356/9551** (exact count unchanged 49). The window fixes shrank the
object-side per-member windows (e.g. DoUsualSubsidyRule compared 2845 → 2608, DoDevelopmentGrants
1146 → 1012) and moved equal bytes with them (−36 total, window-driven, not code-driven). All
Round-11 measurements and the regenerated `umin-{a,b}.json` use the current tool; the deltas this
round are stated against the fresh same-tool baseline (3356), and the stored `3392` must not be
diffed against a fresh run without this correction.

### Wall survey — the 10 non-exact members classified

| member | object eq/cmp | linked eq/fd/built-vs-target | class |
|---|---|---|---|
| `?PriceCheck` | 176/178 | 183, fd 12, 206/206 | **(a) COVERED** — Round-9 root-caused vtable-scratch wall: *"VC5 picks the vtable scratch register from a free-register pool ([EAX, EDX, ECX]) according to what is live at that point… At the load site BOTH candidate registers are free in both compilations, so the rotation is the allocator's own ordering rather than a source-level occupancy."* This wall covers **`?PriceCheck` ONLY**. |
| `?GetRelationshipDeficit` | 75/92 | 78, fd 5, 104/104 | **(a) COVERED** — Round-10: *"the declaration order does not move the callee-saved claim order here"* (10 compilations byte-identical or regressed). |
| `?SetBuyPriorities` | 180/204 | 198, fd 3, 240/240 | **(a) COVERED** — Round-3: *"the swap is allocator-intrinsic for this shape"*; Round-10: *"the frame is sensitive to that order, so the swap cannot be bought with a reordering."* |
| `?DoFirstTurnDiplomacy` | 66/902 | 66, fd 2, 980/982 | **(a) COVERED** (treated as walled) — residual is prologue rotation; levered in rounds 2, 4 and 6; near-length-exact. Not re-attempted. |
| `?SetEmpirePolicies` | 10/301 → **12/301** | 11, fd 4, 343/345 → 12, fd 0, **345/345** | **(b) REACHABLE — attacked this round** (see below). |
| `?ReadFrom` | 106/320 | 108, fd 2, 329/337 | **(b) REACHABLE** — the recorded *"declaration-order permutations had no effect"* (rounds 2/4) does NOT explain the **8-byte built deficit** (329 vs 337) nor fd 2; a pure rotation preserves length. The residual is mis-diagnosed as rotation-only; a full body decode is owed. |
| `?DeservesToBeEnemy` | 124/488 | 127, fd 2, 497/513 | **(b) REACHABLE** — the recorded zero-register wall (*"the zero-register pick (eax vs edx) remains unexplained"*, round 3) and *"bounded attempts spent"* (round 5) do not explain the **16-byte built deficit** (fd 2). Un-decoded region. |
| `?DoDevelopmentGrants` | 103/1012 | 116, fd 3, 1165/1302 | **(b) REACHABLE** — **137-byte built deficit** = un-transcribed target code; no recorded wall covers it. |
| `?DoProposeTreaties` | 297/1380 | 326, fd 3, 1661/1730 | **(b) REACHABLE** — **69-byte built deficit**. |
| `?DoUsualSubsidyRule` | 153/2608 | 172, fd 3, 2914/3165 | **(b) REACHABLE** — **251-byte built deficit**; the recorded funds-`fild/fcomp` wall (rounds 6/7) covers only ~12 bytes of it. |

Survey method: the current-tool `linked.report.built_stripped` vs `target_stripped` extents are the
sharpest classifier — a register-rotation wall preserves length, so any deficit is un-decoded code.

### The decode: `?SetEmpirePolicies` (0x5716f0, 345 B) — full paper decode

Target structure (ground truth): loop 1 (`i` 6..21, `cmp si,0x15; jle` tail): walker EBP =
`gMinors+i*4` (`add ebp,4`), `this`→EDI, `i`→ESI, `int countryId`→EBX (single `movsx` before the
loop test), and an **int induction-variable copy of `i`** spilled to the `push ecx` slot
`[esp+0x10]` (init `mov [esp+0x10],esi` staged from `i`; tail `mov edx,[esp+0x10]; inc edx; mov
[esp+0x10],edx`; GRN arg loaded `mov ecx,[esp+0x10]`). Calls: `GetRelationshipNotch(cid, i)==2`
(AX, 16-bit cmp), `gMinors[i]->WouldAcceptOffer(cid, 0x12d)` (slot 0xfc), `IsAllied(i, cid)` (args
that order), `country_->m133(i, 0x12d)` / `m133(i, 0x12f)` (slot 0x214, **two UNMERGED call
sites**, both `mov ecx,[edi+4]; push CONST; push esi; mov X,[ecx]; call`), the `i >= 6` guard
(`cmp si,6; jl` — present in the target, kept). Loop 2 (`j` 6..21, `cmp si,0x16; jge`): flag in
**BL** (`xor bl,bl` … `mov bl,1`; tail `test bl,bl; je` — the early exit IS in the target; our
`&& !bVar` is correct), `gCountries[j]` indexed (`movsx eax,si; mov ecx,[eax*4+gCountries]`),
`v27(country_->field12c_)` fresh load (slot 0x6c). Loop 3 (`k` 0..5 in EBP, `m` in ESI): `cmp
bp,WORD PTR [ecx+0x12c]` (16-bit), `IsLive(k)`, `flag && field1e0_[field12c_][m] < 150` — the 150
stays an **immediate** (`cmp WORD PTR[…],0x96`, signed `jge`) because EBX's low byte holds the
flag; `m106(m, 1/0)` (slot 0x1a8); short-circuit confirmed (flag test precedes the field1e0_ load).

Semantic audit — all verdicts:

| element | verdict |
|---|---|
| loop-1 trip count `i <= 21` ≡ `i < 22` (16 iterations) | **CLEARED** (equivalent; spelling probed, 0 bytes alone) |
| `int countryId = country_->field12c_;` single load held across loop-1 calls | **CLEARED** — behavior identical iff `field12c_` is loop-invariant across the loop-1 calls; the target's own compiler held it in EBX across those same calls (its bytes are the proof), and a country id is not written by the queries called here |
| loop-2 early exit `&& !bVar` | **CLEARED — CONFIRMED CORRECT** against target bytes (`test bl,bl; je` back edge at 0x5717d4); this lane's first full-speed reading ("target runs all 16 iterations") was wrong and is retracted; the Ghidra decomp agrees with our source |
| loop-2 flag set (not cleared) on `v27` true | CLEARED |
| loop-3 `k != country_->field12c_` 16-bit signed compare | CLEARED (ours already 16-bit) |
| loop-3 short-circuit (`flag &&` before `field1e0_` load) | CLEARED (both sides skip the load when flag==0) |
| `m133(i,0x12d/0x12f)`, `m106(m,1/0)`, slot numbers, arg orders, all six static-call thunks | CLEARED (call-target audit + slots re-derived from the target) |

No behavioral mismatch existed — the member's entire residual is allocation shape; nothing to ship
as a semantics fix (verdict: semantics CLEARED, shape partial).

### Probes (all measured with the current tool; snapshots `snap-0..6` in /tmp/opencode/umin/)

| probe | shape | SEP eq/301 | object total |
|---|---|---|---|
| baseline (stored source, re-measured) | no cid, `i < 22` | 10 | 3356 |
| **r11a / V-D — ACCEPTED** | `int countryId` + `i <= 21` | **12** | **3358** |
| P1 | `i <= 21` only (cid removed) | 10 | 3356 |
| r11b | `pMin`-first + explicit `int n = i` + cid (compile error on `j` redefinition, renamed) | not scored; dump recorded (frame `sub esp,0xc`) | — |
| r11c | `i, n, pMin, cid` declaration order | **7** | 3353 |
| P2 | `const int cid` | not applied (assert caught the stale source); build was P1 state | 10 → 3356 |

What the accepted edit bought: `countryId` **survives into EBX** (target's register!), the two
`m133` call sites became **unmerged** (target shape), and the GRN arg is served from a clean
register copy. What it did not buy: `this` lands in EBP (target EDI), the short `i` init is staged
(`mov edi,6; mov esi,edi`) instead of direct (`mov esi,6`), which makes VC5 materialize an int
**mirror** of `i` in EDI for the short uses, and the synthetic `gMinors[i]` walker **spills to
memory** (`sub esp,8` frame, walker at `[esp+0x14]`) instead of claiming EBP; the loop-2 flag stays
at `[esp+0x13]` (target: BL) and loop 3 materializes 150 in EBX (target: immediate).

### New wall candidates recorded for `?SetEmpirePolicies` (mechanism-level, for the next lane)

1. **cid def-sinking.** VC5's lazy code motion sinks the `int countryId` def into loop 1 (four
   fresh `movsx` rematerializations — the r11a-killed form) unless the register file forces the
   keep; in DoProposeTreaties (round 4) the same spelling survived because that function's shape
   differs. With cid kept, the claim order is **[i-short→EDI, i-int→ESI, this→EBP, cid→EBX]** —
   in BOTH our builds and the target, **cid is the LAST claim and lands in EBX**; the first-three
   sequence differs (ours `[i-short, i-int, this]`, target `[this, i, walker]`).
2. **The staged-init mirror.** Every spelling tried (i-first, pMin-first, explicit `n`, explicit
   pointer walker) produces the staged `mov edi,6; mov esi,edi` init; the staged init makes VC5
   refuse to serve `m133`'s int arg from ESI and materialize a mirror register. The target's
   direct `mov esi,6` init was not reproduced by any of the five shapes compiled this round.
3. **The domino chain** (target, for reference): cid→EBX ⇒ int-IV spills into the `push ecx` slot
   ⇒ loop-2 flag cannot use the `[esp+0x13]` pad ⇒ flag→BL ⇒ loop-3's 150 stays an immediate. Our
   accepted state reproduces only the first step.

### Accepted change — the three numbers, length, builds, drift

- Object total: **3356 → 3358** (+2, current tool); exact-member count **49 → 49** (held, zero
  flips); SEP window **10/301 → 12/301**. Full 59-member compare vs the same-tool baseline: exactly
  one member changed, zero regressions (verified programmatically).
- Length: SEP linked **built_stripped 343 → 345 = target_stripped 345 — now LENGTH-EXACT** (per the
  §5 rule, judged on built_stripped, not `built_length_available`). Object-side compared window
  unchanged at 301 (44 masked).
- Source: `src/UMinister.cpp` — `SetEmpirePolicies` gained `int countryId = country_->field12c_;`
  and `i <= 21`; hash before AND after every build `dd99691b91fe1c9908c1a5d9694ba702f0d742ef921de3d285657a18e383a5f0` (verified equal).
- Builds: `bash compile.sh umin-r11a /O2 /Ob2` + `umin-r11b` (canonical tags, ≥3 s apart), then
  `build.sh umin-r11a|umin-r11b` for the host link; artifacts copied to `build-a/`/`build-b/`.
- Drift: start-of-round **OK**; after the accepted edit the drift was confined to ONE COMDAT
  section (SEP's `.text`, 349 of 384 bytes differ — the shape re-encode; every other section
  byte-identical, verified section-by-section); after folding into the canonical builds: **OK, twice**.
- Evidence regenerated into `.local/evidence/modules/umin-{a,b}.json` (+public, +reports) with the
  current tool: object 3358/9551/49 exact, linked 18/345 unchanged, gaps 11/176 unchanged, A==B,
  **module identity digest unchanged `6a6bcb41…`**; input audit regenerated (all source-side
  criteria zero; number_arrays 1 = the accepted constant pools, unchanged).

### New two-build file digests (Round 11 canonical)

| file | build-a size | build-a SHA-256 | build-b size | build-b SHA-256 |
|------|--------------|-----------------|--------------|-----------------|
| `UMinister.obj` | 40541 | `93ba21905fd664fd6db45067f0baab2a1e03d708bb14eab2cf2a0dd9a6797b25` | 40541 | `8fea020e21ad9941a40a8153988b1a01c52ed0c967b005671d5e11aa9db47d11` |
| `host.obj` | 37712 | `230f84e64f5c7db6eaaa8401fce96354e90983d9300035638ab15eff5340f8c4` | 37712 | `6d3e621f9937f61be32e31349d15b92fa1d98c46c6f5015d1ff793eba20d36bb` |
| `host.exe` | 358400 | `18b749e1bac7597afe91091815a54a964b6e4cb6e47d3cb66771c70c2fd6c69f` | 358400 | `95a625e9c8df0a6b42a770f2c6fddbb122e7d147f9a58ff45feba455a1710c1a` |
| `host.map` | 314521 | `ced7befcf18d5619f61a4b78d357252d44a4dde90e9c8cbd1d3f8ddb3122783f` | 314521 | `e7672e706be76bc851fd67540a99ed1643bb3d635847f95083dbe2adf2a75f10` |

### Round-11 verdict on scope

`?SetEmpirePolicies` stays open at 12/301 (its window is now length-exact; the residual is the
register-file permutation above the recorded domino chain). Per the one-round discipline the lane
stops here: the next-smallest reachable members by the survey are `?ReadFrom` (8-byte deficit) and
`?DeservesToBeEnemy` (16-byte deficit), both owing full body decodes that their recorded
"rotation-only"/"bounded attempts" notes do not deliver.

## Round 12 (decode lane, 2027-01-01, glm-5.3-flash default effort)

**Result: NO member closed, 49/59 held, but `?DoProposeTreaties` advanced 297 → 380 / 1380 → 1400 object-side
(+83 equal bytes; linked equal 326 → 417; built_stripped 1661 → 1672 vs target 1730, deficit −69 → −58), and
ONE REAL SEMANTIC BUG WAS FIXED (`GetCount` → `GetNumAllies`). Object total 3358 → 3441 (+83, current tool).
Zero regressions across all 59 members — verified programmatically against a fresh baseline rebuild, not just
the stored evidence. `?DoDevelopmentGrants` was NOT started: the round budget went to the semantic fix, the
decode audit and a discipline incident that invalidated the first probe series (below).**

### The decode: `?DoProposeTreaties` (0x571f20, 1730 B, 520 instructions) — full paper decode

Every region of the target decoded and compared instruction-by-instruction against our build (capstone dumps
aligned with difflib, byte-tallied per hunk; scripts and dumps in /tmp/opencode/umin/). The Round-11
classification held: the −69 deficit is real un-decoded target code, spread across six regions —
tail layout +49, counts-loop region +31, FPU score loop +18, flag-in-memory +10, counts walker +6,
`target`-in-memory +5, MINUS the float-space clamps −20 (ours were longer than the target's).

Semantic audit — every accumulator, trip count, branch polarity, operand width, side-effect order and early
exit checked against the target bytes; verdicts:

| element | verdict |
|---|---|
| loop 1 (i 0..5, `IsLive` → `GetRelationshipNotch(cid,i)==2` → tech/`m183`/`!IsAllied`/`field210_`‖`%6` guard → `m133(i,0x12d)`) | **CLEARED** (slots 0x2dc/0x214/0x3c verified; args and orders re-derived from the target) |
| `m148()` ‖ `DoSelectEnemy()` (slots 0x250/0x64) | **CLEARED** |
| max164/max165 clamps: target clamps **in int space** (`int v = (int)m164(); if (v <= 1) v = 1; float f = (float)v;` — `cmp eax,esi(1); jg`, both temps share one slot, the 1 hoisted into esi) vs our float-space `if (max164 < 2.0f)` | **FIXED (spelling)** — behavior identical (v<2 ⟺ v<=1 for the truncated int; both produce 1.0f), codegen different |
| ally-totals loop bound: target calls **`GetNumAllies(countryId)`** (0x526430, 1-arg thiscall, `ret 4`) — ours called a stub spelled `GetCount()` (no arg) | **FIXED — REAL BUG** (below) |
| `GetAllyNumber(i, cid)` → `total164 += m164(); total165 += m165()` (slots 0x290/0x294 on `gGreatPowers[ally]`) | **CLEARED** |
| score loop: `scores[i]=0`; skip when `propose`; `i != cid && IsLive(i)`; `Check(cid,i)` ? `m164()/(max164−total164·−0.25f)` : `m165()/(max165−total165·−0.25f)`; `m157() < scores[i]` ⇒ `propose=1` (slot 0x274) | **CLEARED** — the FPU choreography differs (target spills the numerator to a scratch slot and uses `fdivr`; ours keeps it in st(1) and uses `fdivp`) but the computed value is identical |
| `if (propose) goto make_list` → new `TSortedByRelationshipList` (24 B), `ISortedByRelationshipList()`, `BuildRelationshipList(cid,1,list)`, `GetSize`/`At` (slot 0x2c)/`GetTreatyStatus`/`IsAllied`, `target=item`, `dec n; while n>=1`, `m133(target,0x12e)`, `FreeList()` (slot 0x24) | **CLEARED** |
| 0x130 loop (`IsSomething` → `offer=m201(i)` (0x324), `product=m159()*m189()` (0x2f4/0x27c), `product<offer` + guard → `m133(i,0x130)`) | **CLEARED** |
| flag (`field9a_==0 ‖ field20c_->Type()==3 ‖ ==1`, slot 0x28, Type() called twice), `GetDesiredTile()==-1` first (slot 0x94), then flag, then `gTechMgr->Player(cid)->TechLevel(0xd,-1)>0` | **CLEARED** |
| counts[22] zeroed; `i` 12..21; `(fieldb28_ & (1L<<i)) != 0` materialized as a 0/1 bool (neg/sbb/neg) before the `&& IsLive` — ours relies on the implicit conversion | **CLEARED** (spelling note; explicit `!= 0` was byte-neutral in our shape) |
| `GRN(cid,i) > 0` → `target=i`, else alone-loop `k!=cid && GRN(k,i)>0` ⇒ alone=0; luxury accumulation `IsALuxuryResource(k) ‖ field208_->m22(k)>0` (slot 0x58) then `items_[k].arr3[i]` (base 0x7c + 2i, stride 152 — **verified identical on both sides**, ours via a stride walker, target via lea) | **CLEARED** |
| after_counts: `target==-1` ⇒ `GetEconomicTurn()%6==cid` → rand()%22 loop ≤100 tries → `counts[r]>0` ⇒ `sel=r`; `sel!=-1 && MoreConsolatesAllowed(cid,sel)` (slot 0x60) ⇒ `m133(sel,0x133)` — the target ends this path with an **embedded epilogue+ret** and does NOT merge the two `m133` calls; ours tail-merges `call [edx+0x214]` via a `jmp` | **CLEARED** (layout wall, below) |
| `target!=-1` ⇒ `GRN(cid,target)<2` ∧ `TechLevel(0xd,-1)>0` ⇒ `m133(target,0x134)` | **CLEARED** |

**No behavioral mismatch remained after the `GetNumAllies` fix — the member's residual is allocation/layout shape.**

### The semantic bug: `GetCount()` was never the target's function

- The target's ally-totals loop bound is a **1-argument** call: `push ebx(cid); call thunk→0x526430`, whose body
  scans `this + 44·a + 0x5a8` over 6 shorts counting `== 2` (`ret 4`).
- `0x526430` is `?GetNumAllies@TDiplomacyMgr@@QAEJJ@Z` (42 B) — an **exact member of udiplomacymgr**.
- Our module's `decls.h` line 438 annotated that same address as `int GetCount();`, and `host.cpp` stood it in
  with `return 0` — so **our totals loop never executed and total164/total165 were always 0** in our build.
- Round 22's module-wide call-target sweep could not see this: it classifies calls by symbol/thunk kind, not
  by **argument count or signature**, and the callee body lives in another module. The differing bytes the
  mismatch produced were absorbed into the member's big differing region.
- Fix (all three files, module-private src/): `long GetNumAllies(long a); // 0x526430` in decls.h (signature
  per udip's members.json), the call in UMinister.cpp, and the host stub. **Cost: −50 object bytes** (the loop
  now pushes `countryId` at head and tail). Shipped per §5: semantics win over the proxy.
- **Follow-up for the owner/next lane:** audit every annotated stub in every module's decls.h against the real
  target function's signature (argument count and return type). The sweep tool could also be extended to flag
  arg-count mismatches at call sites (a tool change — reported, not made, per §4).

### Probes — the discipline incident, and the corrected series

The first probe series was **invalidated by a snapshot-discipline flaw and then re-run correctly**: snapshots
had been copied from the previous snapshot instead of the edited `src/`, so every "revert to snap-N" silently
restored the **unedited baseline**; the drift check passed anyway because a baseline source trivially agrees
with the then-canonical build. Detection: the first canonical `umin-r12a/b` builds reproduced Round 11's
object summary exactly (3358/9551 — including `bytes_compared`, which the accepted edits must change). All
probes were then re-applied on top of the true accepted state and re-measured; per-member acceptance is now
proven against a fresh baseline rebuild (which itself reproduces the stored Round-11 numbers exactly).

| probe (true state) | DPT obj eq/cmp | object total | verdict |
|---|---|---|---|
| baseline (rebuild, = Round 11) | 297/1380 | 3358 | — |
| **P1 `GetNumAllies` — ACCEPTED (semantic)** | 247/1380 | 3308 | −50 B honest cost |
| **P2 int-space clamps — ACCEPTED** | **378**/1400 | 3439 | +131 |
| **P3 `TechLevel(0xd,-1) >= 3` — ACCEPTED** | **380**/1400 | 3441 | +2 (the target's `cmp eax,3; jl`) |
| P4 explicit `(… & (1L<<i)) != 0` (on P123) | 380/1400 | 3441 | byte-neutral → rejected (no-op churn) |
| P5 `GRN(…) > 0` in the counts loop (on P123) | 376/1400 | 3437 | −4 → **rejected**, `>= 1` kept |
| P6 early `return;` restructure of the after_counts if/else (on P123) | 380/1400 | 3441 | **byte-neutral** → rejected (minimal diff) |
| P6+`MoreConsolatesAllowed(country_->field12c_, sel)` (on P123+P6) | 380/1416 | 3441 | +16 compared, equal flat → **rejected** |
| P7/P7b named numerator local for the score loop (each variant) | 207 / 195 | 3268 / 3256 | **WALL** — both FPU spellings regress; reverted |

### Walls recorded this round (mechanism-level, for the next lane)

1. **FPU score-loop choreography.** The target stores the numerator mid-expression (`fxch st(1); fstp [esp+0x24]`)
   and divides with `fdivr [esp+0x24]`; ours keeps it in st(1) and uses `fdivp st(1)`. Neither numerator-naming
   shape tried reaches the target's form (−173/−185 equal). The scratch slot is shared with the int clamp temps —
   the target's allocator had the numerator's home materialized before `fsubr`; ours never spills it.
2. **Counts-loop `i` storage.** The target keeps the counts-loop `i` in a stack slot with word-`movsx`
   rematerialization (`movsx ebp, word ptr [esp+0x18]`) and reloads `this` from `[esp+0x14]`; ours keeps `i` in
   EBP and `this` in EBX. Root: the callee-saved claim order (`this`→EBP vs →EBX) — the same allocator class as
   `?SetEmpirePolicies`' domino chain (Round 11) and `?GetRelationshipDeficit`/`?SetBuyPriorities` (Rounds 9–10).
3. **Tail layout / m133 merge.** The target emits the 0x133 path with its **own embedded epilogue+ret**
   (0x572579–0x57258b) and the two `m133` calls **unmerged**; ours tail-merges `call [edx+0x214]` via a `jmp`.
   The early-`return;` spelling — the natural source-level explanation of the embedded ret — is **byte-neutral**
   on the accepted state (P6), so the layout difference is not reachable by that spelling here; it rides on the
   same register-file state as wall 2.

### Accepted change — the three numbers, length, builds, drift, evidence

- Object total: **3358 → 3441** (+83); exact-member count **49 → 49** (zero flips); DPT window
  **297/1380 → 380/1400**; linked equal **326 → 417**, fd 3 (prologue byte 3 — the `this`-register rotation),
  differing 1404 → 1313.
- Length (§5 rule, `built_stripped` vs `target_stripped`): **1661 → 1672 vs 1730** — deficit −69 → **−58**.
  NOT length-exact; the member stays open.
- Full 59-member compare: a fresh baseline rebuild (3358/9551/49, matching the stored Round-11 evidence) differs
  from the accepted state in **exactly one member** (DPT) — programmatically verified; the +83/+20 totals deltas
  are wholly DPT's.
- call_targets: `--entry 00571f20 --size 1730` → candidate 30 calls / target 30 calls, **0 findings** (the new
  `GetNumAllies` call resolves correctly).
- Source (hash before AND after every build, verified equal):
  `UMinister.cpp` `2e4c17e5c2fcaeb261e457a83ed72be3` (md5); decls.h + host.cpp edits recorded above.
  The pre-existing `warning C4700` at UMinister.cpp(515) appears identically in baseline and accepted builds —
  not introduced this round.
- Builds: `bash build.sh umin-r12a /O2 /Ob2`, sleep ≥4 s, `umin-r12b`; artifacts copied to `build-a/`/`build-b/`.
- Drift: start-of-round OK; after every reverted probe OK (re-runs rev4–rev7b — NOTE: these passed for the wrong
  reason during the incident, see above; the meaningful gates are the final two); after folding: **OK, twice**
  (`umin-r12-endA2`, `umin-r12-endB`).
- Evidence regenerated into `.local/evidence/modules/umin-{a,b}.json` (+public, +reports, 59 linked reports each)
  with the current tool: object 3441/9571/49 exact, linked exact 18, data 110/110/8 exact, **A==B identical member
  rows**, module identity digest unchanged `6a6bcb41…` (scope), object/build digests updated (below). Input audit
  regenerated: all source-side criteria zero; `number_arrays` 1 (the accepted constant pools, unchanged);
  `string_literals_in_reference` 1 (unchanged).

### New two-build file digests (Round 12 canonical)

| file | build-a size | build-a SHA-256 | build-b size | build-b SHA-256 |
|------|--------------|-----------------|--------------|-----------------|
| `UMinister.obj` | 40530 | `174b20db9411b5d865bd0c99286025054679b1b92311a31fc5630e65e7e3f339` | 40530 | `4080666c41fa5c80d3d80214ca38632f7ff2e1e6081dd31a7e035a969f323243` |
| `host.obj` | 37717 | `c896beb6a2e461cdf781403c5498484d70bfb715de0e5aa62ea121020f389ddc` | 37717 | `d3f528fb708882281cafb19bd64e5b6a25e349528acb67c5dc10d58bb2755e84` |
| `host.exe` | 358400 | `4bf19e9a994ca7ea26875b91e5f3559adde157af8ce7475d571cd15c3eb21aa4` | 358400 | `85b4f7109f06c409fd77cb9db5a31e10a9a24a1569e268edf3f4707c8807ea28` |
| `host.map` | 314526 | `b08e92d096d32b754b76cbc2d950d286b2321b084addfb14061a28dcdfdd1d50` | 314526 | `140b8cd8e838aa36527c1870f09a23e4df966a36f1d6032a3ba3df27f3f31811` |

### Round-12 verdict on scope

`?DoProposeTreaties` stays open at 380/1400 (semantics now CLEAN against the target; the residual is the
three walls above). `?DoDevelopmentGrants` (−137) was **not started** — the round's budget went to the
semantic fix, the full DPT decode/audit, and re-running the invalidated probe series. Next lane: start
DoDevelopmentGrants with a **call-audit-first** pass (the `GetCount` lesson), and treat the counts-region
`i`-storage / claim-order family as the primary wall class. The module-wide stub-annotation audit is queued
as an owner decision (it spans modules and possibly the sweep tool).

## Round 13 (decode lane, 2027-01-01, glm-5.3-flash default effort)

**Result: NO member closed, 49/59 held; `?DoDevelopmentGrants` advanced 103 → 135 / 1012 → 1076 object-side
(+32 equal bytes; linked equal 116 → 150; built_stripped 1165 → 1227 vs target 1302 — deficit **−137 → −75**, 62 B
recovered); ONE REAL SEMANTIC BUG FIXED in the second relist loop (missing `budget > 1000` tail guard — ours kept
proposing `m133(…,0x133)` after the budget was spent; the target stops at the first). Object total 3441 → 3473
(+32, current tool). Zero regressions across all 59 members (every other member's object row reproduced the Round-12
stored values exactly). The round started with the mandated call-audit-first pass — it found NO `GetNumAllies`-class
signature bug (details below), so the body decode went straight to the shape work.**

### The call audit (call-audit-FIRST, per Round-12's directive)

Method: `tools/call_targets.py --entry 005718b0 --size 1302` (19 candidate / 19 target calls, 0 findings — the
tool's granularity is symbol-kind, NOT signature, so every direct call was then resolved by hand: each target-side
callee thunk-followed to its final body, its mangled name read from the owning module's `members.json`, and its
argument count / stack cleanup / return width checked against the decls.h annotation and the target's push pattern).
Scripts: /tmp/opencode/umin/r13/{ddg_target_calls.py,follow_callees.py}.

| # | target site | target callee (real mangled name) | our annotation | verdict |
|---|---|---|---|---|
| 1 | 0x5718eb | CRT `__ftol` (fnstcw/fistp body) | `__ftol` | CLEARED |
| 2 | 0x571948 | `?AreGPSWithCommonEnemy@TDiplomacyMgr@@QAEDFFPAH@Z` (0x522cf0) — `char(short,short,int*)` | `char GetWithBonus(short,short,int*)` | CLEARED — exact signature match incl. the `int*` out-param; consumed as `test al,al` |
| 3 | 0x571967 | `?AreAtWar@TDiplomacyMgr@@QAEDFF@Z` — `char(short,short)` | same | CLEARED |
| 4,9 | 0x571989, 0x571adc | `?GetAvailableCost@TCity@@QAEJF@Z` (0x4dab10, an exact ucity member) — `long(short)` | `int TCity::GetSomething(short)` | CLEARED — placeholder name; `long` vs `int` is width-identical (32-bit), arg and convention identical; consumed via `cmp eax,imm` both sites |
| 5 | 0x571a1e | CRT operator new (0x6a73a5) | `??2@YAPAXI` | CLEARED |
| 6 | 0x571a36 | `??0TSortedByRelationshipList@@QAE@XZ` (0x521d30) | same | CLEARED |
| 7 | 0x571a53 | `?ISortedByRelationshipList@…@@QAEXXZ` (0x521db0; body `mov word [ecx+0x14],6; ret`) | same | CLEARED |
| 8 | 0x571a6b | `?BuildRelationshipList@TDiplomacyMgr@@QAEXFFPAV…@@Z` (0x526300) — `void(short,short,ptr)` | `void BuildRelationshipList(short, int, list)` | CLEARED — 2nd param declared `int`, really `short`; byte-neutral here (arg is the constant 0; both push a 4-byte slot) |
| 10 | 0x571b02 | `?GetFavorite@TDiplomacyMgr@@QAEJJD@Z` (0x5264c0) — `long(long,uchar)` | `int GetMostHated(int,char)` | CLEARED — placeholder name; widths identical at the call site (`cmp eax,ecx` vs the movsx'd cid) |
| 11–15,17,19 | 0x571b20, b58, ba4, c93, d54 | `?GetEmbassyStatus@TDiplomacyMgr@@QAEFHH@Z` (0x526150) — `short(short,short)`, `ret 8` (read from the body) | `short GetRelationshipNotch(int,int)` | CLEARED — placeholder name; short-vs-int params both materialize 32-bit stack slots from our short-typed args; 16-bit `ax` compares on both sides |
| 16 | 0x571b66 | TGreatPower::GetTech (0x504de0: loads `field12c_`, calls Player at 0x4055a6, `ret`) | `TTechNation *GetTech() const` | CLEARED |
| 18 | 0x571b71 | `?TechLevel@TTechNation@@QBEHHH@Z` (0x636300; jump table, `ret 8`) | `int TechLevel(int,int) const` | CLEARED |
| 20,22 | 0x571c41, 0x571cec | `?BuildEmbassy@TDiplomacyMgr@@QAEDFHH@Z` (0x526ed0) — `char(short,int,int)` | `void Adjust(long,long,long)` | CLEARED — placeholder name AND return-type/param-type nits; 3 stack slots either way, return ignored at both sites, so byte-neutral here |
| virtuals | `[edx+0x3c]`×2 GetEconomicTurn; `[edx+0x29c]`×2 m167; `[edx+0x218]`×4 m134; `[eax+0x214]`×2 m133; `[edx+0x2c]`×3 At; `[edx+0x60]`/`[eax+0x60]`×2 MoreConsolatesAllowed; `[edx+0x24]` FreeList | slots re-derived from the target; m167's `float(int,long)` confirmed by the `fstp/fcomp` choreography | decls.h slots | CLEARED |

**Findings: NO signature bug** — nothing like Round-12's GetCount/GetNumAllies. Four placeholder-name/type nits
(GetSomething=GetAvailableCost, GetMostHated=GetFavorite, GetRelationshipNotch=GetEmbassyStatus,
Adjust=BuildEmbassy) are recorded here but were NOT renamed: each is byte-compatible at its call sites, and a
rename is object-neutral churn (Round-12's P4 lesson). `GetSize()` is inlined MFC (`[reg+8]` of CPtrArray) on BOTH
sides — no call site, correctly absent from the audit table. Host-stub return values are runtime-honesty items
only (the stub `return 0`s do not enter the object bytes); the module-wide stub audit stays queued as the owner
decision recorded in Round 12.

### The decode: `?DoDevelopmentGrants` (0x5718b0, 1302 B) — full paper decode

Every region decoded instruction-by-instruction against the target dump
(/tmp/opencode/umin/r13/ddg_target.asm) and aligned against our build (align.py + per-region eyeball). Semantic
audit — verdicts:

| element | verdict |
|---|---|
| `budget = (int)((field130_ − 6000) * 0.3)` — `sub 0x1770; fild; fmul qword; __ftol` | CLEARED |
| `turn < 50` → budget = 0 — `cmp ax,0x32; jge` (16-bit) | CLEARED |
| early return — target `test eax,eax; jle`, ours was `cmp dword,1; jl` | **FIXED (spelling)** — `if (budget < 1)` → `if (budget <= 0)`; identical behavior, target's test/jle shape |
| loop 1 (i 0..5): `i == cid` 16-bit `cmp bx,ax`; GetWithBonus `test al,al`; AreAtWar; the `gGreatPowers[i] ? ->city_ : 0` ternary (`test/je/xor`); `GetSomething(0x1c) >= 3000` (`cmp eax,0xbb8; jge`); `target == -1` (`cmp eax,-1`) | CLEARED — and the cid handling now matches: with the `short countryId` local REMOVED (inlined `country_->field12c_` at each use), our build re-loads the 16-bit cid per call exactly like the target (it never keeps cid across the calls) |
| **the m167 comparison** — target calls `gGreatPowers[target]->m167(cid,−1)` FIRST (spilled via `fstp [esp+0x24]`), then `country_->m167(target,−1)` into ST0, `fcomp`, **`test ah,1; je` continue** | **FIXED (spelling)** — our source `country_->m167(target,−1) < gGP[target]->m167(cid,−1)` made VC5 evaluate country's call first and emit `test ah,0x41; jne` (the NOT-greater test). Reversed to `gGP[target]->m167(cid,−1) > country_->m167(target,−1)` — same predicate, and our build now reproduces the target's call order, spill side, and `test ah,1; je` EXACTLY |
| `budget >= 1000` guard, `budget −= 1000`, `m134(i, 1000)` (push order right-to-left, store to the budget slot mid-schedule) | CLEARED — except the target's odd `mov eax,0x3e8; cmp eax,eax; jne` **tautology** after the guard (8 bytes; a same-register compare of the folded constant, unreachable branch). No honest source spelling found (front-end folds constant-constant compares; `x<=x` spellings are invented code). Recorded as an unexplained 8-byte shape; NOT shipped as a guess |
| list creation: `new` (24 B) + null-check + ctor + `ISortedByRelationshipList`, list ALSO spilled to its home slot | CLEARED |
| `BuildRelationshipList(cid, 0, list)` — arg2 served from the xor-zeroed EDI in the target, `push 0` in ours (−1 byte) | CLEARED (shape note) |
| `(short)n < 1` head check — `cmp ax,1` 16-bit; `At((short)n)` via `movsx eax,ax` | CLEARED |
| main loop: `item < 12` 16-bit; `entry[1] >= 255` 16-bit signed `jge`; `GetEconomicTurn() > 2` (`cmp ax,2; jle`); `GetSomething(0x1c) > 4000` (`cmp eax,0xfa0; jle`); `GetMostHated(item,1) == cid` (`cmp eax,movsx cid`); `GRN < 1 && MoreConsolatesAllowed` → `m133(item,0x133)` → done; `GRN < 2` → `GetTech()->TechLevel(0xd,−1)` → `m134(item,1000)` + `field56_[item] += 1000` (16-bit in-place `add word`) + `Adjust(2,cid,item)` | CLEARED — except TechLevel: target `cmp eax,1; jge`, ours `test eax,eax; jg` | 
| **TechLevel spelling** | **FIXED (spelling)** — `> 0` → `>= 1` (same semantics — the r12-DPT-P3 lever again); ours now emits `cmp eax,1; jge` |
| block 2: `entry[1] < 255`; `GRN == 2`; `budget < 4000 → grant = 0` else `budget −= 1000; grant = 1000; m134; field56 += 1000` | CLEARED — the target keeps `grant` in a MEMORY slot ([esp+0x20]) across block 2→3 while ours enregistered it; fixed by the grant-sharing below |
| **relist loop 1** (notch==1): target = `if (budget > 1000) grant = 1000;` UNFOLDED (`mov ebp,0x3e8; cmp eax,ebp; jle L1; mov [esp+0x20],ebp; jmp L2; L1: mov ebp,[esp+0x20]` — the else path LOADS the stale grant slot — proof the real source had NO `= 0` re-init), `m134(item,grant)`, `field56_[item] += grant` (16-bit, `bp`), `>= 1000 → Adjust`, `budget = 0`, then loop-tail guard `n−−; cmp budget; jg back` | **FIXED** — ours had `int grant2 = 0; if (budget > 1000) { grant2 = 1000; budget −= 1000; }` + `break`. The `grant2=0` re-init was a transcription INVENTION (the target's else-path slot load proves the original reused one function-scope `grant` with no re-init; the `budget −= 1000` is dead either way and the compiler eliminates it). Behavior identical (the stale-grant path is unreachable); shipped the faithful spelling |
| **relist loop 1 tail** | **FIXED (shape)** — `break` → `n−−; if (budget > 1000) continue; break;` — the target's loop exits THROUGH the budget guard (budget=0 forces the re-test to fail), not via an explicit break jump; flow-equal, target's tail shape |
| **relist loop 2 (notch==0 + MCA): MISSING TAIL GUARD — THE REAL BUG** | **FIXED — SEMANTIC** — target tail: `n−−; cmp [esp+0x10],0x3e8; jg back` — once the `m133` path sets budget=0 the loop EXITS: **exactly one `m133(…,0x133)` proposal max**. Our loop kept iterating and could emit one proposal PER qualifying entry. Added the same `if (budget > 1000) continue; break;` tail. Per §5: semantics win; the byte cost is inside the +32 below |
| done-gates: target has TWO sibling `cmp [esp+0x10],0x3e8; jle` gates (loop 1, loop 2) | **FIXED (shape)** — un-nested ours (`if (budget > 1000) {loop1} if (budget > 1000) {loop2}`); flow-identical (a nested spelling still emits both compares) |
| `FreeList` (`test ebp,ebp; je; call [edx+0x24]`) + epilogue (SEH unlink from the −1 slot, reverse pops) | CLEARED |

**No behavioral mismatch remains** — the residual is allocation/layout shape (below). Frame note: the target's
dead `[esp+0x30]` stores land in the SEH push area above the locals — a scheduler parking spot we do not reproduce
(neutral). `GetSize()` compiles to `[ebp+8]`/`[edi+8]` inline on both sides ✓.

### Probes (all measured with the current tool; snapshots from LIVE src/ into /tmp/opencode/umin/r13/snap-N)

| probe | DDG obj eq/cmp | object total | verdict |
|---|---|---|---|
| baseline (Round-12 canonical, re-verified) | 103/1012 | 3441 | — |
| **P1 semantics+shape set (ACCEPTED)**: `budget <= 0`; cid local removed (inline `field12c_`); m167 comparison reversed; TechLevel `>= 1`; grant shared (no re-init, no dead sub); loop-1 tail guard replaces `break`; **loop-2 tail guard added (the semantic fix)** | **136**/1076 | 3474 | +33 |
| **P2 sibling done-gates (ACCEPTED)** | 135/1076 | 3473 | −1 vs P1 — kept anyway: the two separate `cmp` gates are what the target's source must have had (the nesting question is unresolvable from bytes; −1 byte of scheduling noise traded for the faithful structure) |
| P3 pointer-walker loop 1 (`TGreatPower **pp`, `*pp` uses) | 135/1076 | 3473 | byte-neutral AND shape-neutral (VC5 still synthesized its own memory walker + duplicated `i`); **reverted** (md5-verified: b0208f76 → b049e249; drift re-run, confined to DDG's COMDAT — secdiff.py shows exactly one `.text` COMDAT changed, 1168 → 1232, every other section byte-identical as a multiset) |

**The mid-round DRIFT report is expected and explained**: a size-changing edit inside one COMDAT shifts every later
section's file position, so the positional zip flags ~7.9 KB; the section-by-section multiset compare is the honest
mid-round gate (script: /tmp/opencode/umin/r13/secdiff.py). End-of-round drift vs the NEW canonical: OK, twice.

### Walls recorded this round (mechanism-level, for the next lane)

1. **The relist grant-fold.** Our VC5 propagates the done-gate's memory compare (`budget > 1000` known on the
   loop-entry edge AND across the budget-guard back-edge) into the body, deleting the inner
   `if (budget > 1000) grant = 1000;` test and enregistering the constant 1000 in EBP (`push ebp` directly). The
   target kept the test + the store-to-slot/load-from-slot merge (~23 bytes we cannot reach). Spellings tried:
   nested gate (P1), sibling gates (P2), `grant2 = 0` re-init (Round-12 baseline), with/without the dead
   `budget −= 1000`. The target's C2 demonstrably did NOT propagate the same provable fact — the blocking source
   feature is unknown; do not grind further without a new mechanism.
2. **Loop-1 walker/i storage.** Target: walker in EBP (`mov ebp,0x7606a0` init, `add ebp,4`), `i` in EBX only. Ours:
   walker in a memory mirror ([esp+0x14], init 0, `add ecx,4` + store) AND `i` duplicated (EBX and BP both
   incremented, `cmp bp,6` for the loop test). The pointer-walker source spelling (P3) did NOT reach the target's
   form — this is the same callee-saved claim-order family as Round-12's wall 2 and SEP's domino chain. ~15 B.
3. **The `cmp eax,eax` tautology** after loop-1's budget guard (8 bytes, unreachable `jne`). Unexplained by any
   honest spelling; possibly macro-generated in the original source. Do not invent code to reproduce it.
4. (Standing) n/item slot storage in the relist loops (n enregistered in EBX for us vs memory-slot for the target)
   rides on wall 2's claim order; item-16 lives in BX for the target (live through the block) vs mem-reload for us.

### Accepted change — the three numbers, length, builds, drift, evidence

- Object total: **3441 → 3473** (+32); exact-member count **49 → 59-comparisons unchanged at 49** (zero flips);
  DDG window **103/1012 → 135/1076**; linked equal **116 → 150**, fd 3 (prologue byte 3 — the frame-size/`this`
  class), differing 1186 → 1152.
- Length (§5 rule, `built_stripped` vs `target_stripped`): **1165 → 1227 vs 1302** — deficit **−137 → −75**. NOT
  length-exact; the member stays open.
- Full 59-member compare: every other member's object row equals its Round-12 stored value (ReadFrom 106/320,
  SetBuyPriorities 180/204, PriceCheck 176/178, DoFirstTurnDiplomacy 66/902, SetEmpirePolicies 12/301,
  DoProposeTreaties 380/1400, DeservesToBeEnemy 124/488, GetRelationshipDeficit 75/92, DoUsualSubsidyRule
  153/2608) — exactly one member changed, zero regressions. Data: 110/110/8 unchanged; gaps 11/176 unchanged.
- call_targets after the fold: `--entry 005718b0 --size 1302` → candidate 19 / target 19, **0 findings**.
- Source (md5 before AND after every build, verified equal): `UMinister.cpp b049e2491ef1d3553de275f09b07f1bb`;
  decls.h and host.cpp UNTOUCHED this round (the audit found no annotation to fix). The pre-existing
  `warning C4700` (local `i`) appears identically in baseline and accepted builds (line 515 → 517, shifted by the
  added lines) — not introduced this round.
- Builds: `bash build.sh umin-r13a /O2 /Ob2`, sleep 5 s, `umin-r13b`; artifacts copied to `build-a/`/`build-b/`.
- Drift: start-of-round OK; after the P3 revert the drift was confined to DDG's single COMDAT (secdiff.py,
  multiset-verified); after folding into the canonical builds: **OK, twice** (`umin-r13-endA`, `umin-r13-endB`).
- Evidence regenerated into `.local/evidence/modules/umin-{a,b}.json` (+public, +reports, 71 report files each)
  with the current tool: object 3473/9635/49 exact, linked exact 18, **A==B identical member rows** (verified
  programmatically), module identity digest unchanged `6a6bcb41…`. Input audit regenerated: all source-side
  criteria zero; `number_arrays` 1 (the accepted constant pools, unchanged); `string_literals_in_reference` 1
  (unchanged).

### New two-build file digests (Round 13 canonical)

| file | build-a size | build-a SHA-256 | build-b size | build-b SHA-256 |
|------|--------------|-----------------|--------------|-----------------|
| `UMinister.obj` | 40594 | `89f3a2fb16733b7c9a0bca319604db217eb30f123b0a43dde0f51c79415c00f5` | 40594 | `818b7ae3c0e3ba8c37e952618f070a3ef73ed8550dcda2cb39a66f1cec5a367e` |
| `host.obj` | 37717 | `779866c5a6d9611e524974c90cd3f3601d3aa2d2e2b40e872fa80822726ac064` | 37717 | `31d66a3d7df04dd6469ce5747f689a42f9248d90e939758196578d1011fa8923` |
| `host.exe` | 358400 | `55a0e6a29c3b0970a76a98849943d9d95d64a9f20c90b1cd56a62d2902a4fff2` | 358400 | `1d32fa46635a82975788bdef17be975f3fb069ca685ba366f1f33f33646f3e0e` |
| `host.map` | 314526 | `4a25470bc5363bd91c47292dfae6c570fd5a1470449316353466316f5d3c3c34` | 314526 | `5157289c7fda4e244db2562fc1cda00c77776ff0027bf40de8967a6e9bea0b5d` |

### Round-13 verdict on scope

`?DoDevelopmentGrants` stays open at 135/1076 — semantics now CLEAN against the target (one real bug fixed, five
spelling/shape fixes shipped); the −75 residual is the four walls above (the fold ~23 B, the walker ~15 B, the
tautology 8 B, the slot-storage family). The scope's optional second target (`?DoUsualSubsidyRule` call-audit or
`?DoProposeTreaties` residual) was NOT started: the budget went to the mandated audit, the full decode, the
semantic fix, and the fold. Next lane: DUSR call-audit-first (−251, the largest remaining deficit; the recorded
funds-`fild/fcomp` wall covers only ~12 B of it), carrying this round's lesson: a fold-proof blocker in the
TARGET's source can hide behind any provable guard — when our build deletes a test the target keeps, suspect the
ENCLOSING structure, not the test.

## Round 14 (decode lane, 2027-01-01, glm-5.3-flash default effort)

**Result: NO member closed, 49/59 held; `?DoUsualSubsidyRule` fully decoded (all 948 target
instructions accounted) and its semantics CLEARED end-to-end; the mandated call-audit-first pass
found NO `GetNumAllies`-class signature bug (every direct callee body-verified). Six
decode-informed spelling levers were measured — five regressions, one byte-neutral — so **no
source change survives** and the canonical state (object digest `89f3a2fb…`, evidence
umin-{a,b}.json) stands byte-unchanged. The −251 built deficit is now PROVEN to be VC5
scheduling/allocation shape, not missing code.**

### Measurement-base note (read before diffing any number below)

The stored Round-13 evidence does NOT fully reproduce under the current tool: the same stored
object re-measures **3503/9996, 49 exact** (stored: 3473/9635, 49 exact). The windows grew
again (post-F8 label-clip restorations, same class as the Round-11 note: DUSR compared
2608 → 2845, DDG 1076 → 1146, DPT 1400 → 1450; equal bytes moved with them: DUSR 153 → 168,
DDG 135 → 143, DPT 380 → 385). Exact count unchanged at 49, and the build-a object digest
`89f3a2fb16733b7c9a0bca319604db217eb30f123b0a43dde0f51c79415c00f5` matches the stored Round-13
identity EXACTLY — the object is byte-unchanged; only the tool's windows moved. All Round-14
deltas below are stated against the fresh same-tool baseline (3503/9996; DUSR 168/2845).

### The call audit (call-audit-FIRST, per Rounds 12–13's directive)

Method: `tools/call_targets.py --entry 00572c30 --size 3165` → candidate 36 / target 36 calls,
**0 findings**; then every direct call was thunk-followed to its real body
(scripts: /tmp/opencode/umin/r14/{dusr_target_calls.py,dusr_follow_callees.py}), its mangled name
read from the owning module's members.json, and its argument count / stack cleanup / return
width checked against the decls.h annotation and the target's push pattern.

| # | target site(s) | target callee (real body) | our annotation | verdict |
|---|---|---|---|---|
| 1 | 0x572c54 | CRT operator new (0x6a73a5) | `??2@YAPAXI` | CLEARED |
| 2 | 0x572c6e | `??0TSortedByRelationshipList@@QAE@XZ` (0x521d30) | same | CLEARED |
| 3 | 0x572c87 | `?ISortedByRelationshipList@…` (0x521db0; body `mov word [ecx+0x14],6; ret`) | same | CLEARED |
| 4 | 0x572ca0 | `?BuildRelationshipList@TDiplomacyMgr@@QAEXFFPAV…@@Z` (0x526300) — body reads arg1 as WORD | `void BuildRelationshipList(short, int, list)` | CLEARED — the r13 int-vs-short 2nd-param nit stands, byte-neutral |
| 5 | ×4 (0x572d1d, ef2, 0x573200, 0x573334) | `?GetFavoriteTradePartner@TDiplomacyMgr@@QAEJJ@Z` (0x526890) — long(long), ret 4 | `long GetThing2(long)` | CLEARED — placeholder name, shape identical |
| 6 | ×8 (0x572e18, ea6, 0x57315f, 1ae, 301, 41a, 57e, 0x573818) | `?GetEmbassyStatus@TDiplomacyMgr@@QAEFHH@Z` (0x526150) — short(short,short), ret 8; **body reads a 22-wide table at this+0xd38, NOT field1e0_** | `short GetRelationshipNotch(int,int)` | CLEARED — **SEMANTIC annotation nit recorded**: the real function is embassy status over a different table; byte-neutral at every call site (16-bit ax compares both sides); NOT renamed (r13 P4 lesson: object-neutral churn) |
| 7 | ×2 (0x572e38, 0x573757) | `?GetAvailableCost@TCity@@QAEJF@Z` (0x4dab10) — long(short) | `int TCity::GetSomething(short)` | CLEARED (r13) |
| 8 | ×2 (0x57351a, 0x573684) | `?GetTradeOrder@TDiplomacyMgr@@QAEJJJ@Z` (0x5267a0) — long(long,long); **body reads field1e0_ at +0x1e0, stride 44 — validates our TDiplomacyMgr layout** | `long GetThing(long,long)` | CLEARED |
| 9–12 | 0x572f62 / 0x5737cb / db / eb | `?IsAResource / IsAMaterial / IsARiches / IsEdible@TTradeMgr@@QAEDF@Z` — char(short), ret 4 | same | CLEARED |
| 13 | ×5 (0x572fdb, 0x57304c, 281, 2e2, 0x573446) | `?ReallyInTheGame@TSimMgr@@QAEDF@Z` (0x5fb1b0) — char(short), ret 4 | `char IsLive(short) const` | CLEARED — name nit recorded, byte-neutral |
| 14–16 | 0x5731c8 / 0x5735a2 / 0x5736c3 | TGreatPower::GetTech (0x504de0: loads field12c_, calls gTechMgr->Player, ret) | `TTechNation *GetTech() const` | CLEARED (r13) |
| 17–19 | 0x5731d3 / 0x5735ad / 0x5736ce | `?TechLevel@TTechNation@@QBEHHH@Z` (0x636300; jump table, ret 8) | `int TechLevel(int,int) const` | CLEARED (r13) |
| 20 | 0x573799 | unnamed (0x66d790) — **ShuffleOrder**: cdecl, `add esp,0x14` after (5 args: order, 0x1c, 2, callback 0x407748, country_) | `void ShuffleOrder(short*,int,int,void(*)(),void*)` | CLEARED — push pattern and caller-cleanup verified |
| virtuals | `[eax+0x1e4]` m121 · `[edx+0x2c]/[eax+0x2c]` At ×3 · `[edx+0x228]/[eax+0x228]` m138 ×4 · `[eax+0x8c]` GetAvailMerchantCapacity · `[edx+0xc4]` m49 ×2 · `[edx+0x214]` m133 ×4 · `[edx+0x60]` MCA ×2 · `[edx+0x44]/[eax+0x44]` STP ×4 · `[edx+0x34]/[eax+0x34]` PleaseBuy ×2 · `[edx+0x24]` FreeList | slots re-derived: 121, 11, 138, 35, 49, 133, 24, 17, 13, 9 — all agree with our decls.h vtable math | decls.h slots | CLEARED |

**Findings: NO signature bug.** The ONE call-site count difference: the target emits **4**
`call [..+0x44]` SetTradePolicyTo instructions for our **5** logical call sites — the
`cur < amount` path (0x573558) `jmp`-shares the bucket-1 call instruction at 0x573615/0x57361a
(VC5 cross-block call merge). Allocation shape, not a missing/extra call. Host stub `return 0`s
remain runtime-honesty items only; the module-wide stub audit stays the recorded owner decision.

### The decode: `?DoUsualSubsidyRule` (0x572c30, 3165 B, 948 instructions) — full paper decode

Every region decoded instruction-by-instruction against /tmp/opencode/572c30.asm and compared
against our source. Region map and verdicts:

| region | verdict |
|---|---|
| prologue (SEH, frame 0x60, 4 saved regs, this→EBP), list new/null-check/ctor/ISort, TWO list slots | CLEARED (semantics ✓; slot duplication = allocation) |
| first while (`n>=1 && cont`): 16-bit n top test, cont bottom test; At((short)n) movsx; item/value short slots; GFTP!=cid → value>0x31 (16-bit) → field138_[item]!=300 (16-bit); m138(item,50); cont=0 | CLEARED ✓ |
| `field42_ % 4 == 0` signed; `!m121()`; GAMC>0 (16-bit ax test) | CLEARED ✓ |
| resource search: resource==-1 top test, field27a_[i]>2 (16-bit), i<28 bottom, resource in EBX | CLEARED ✓ |
| chosen countdown: n>=1 top guard (32-BIT), chosen!=-1 test, At(n) 32-bit, arr3 walk `lea (item+76r)*2+0x7c` ✓, field138_!=300 | CLEARED ✓ |
| GRN(cid,chosen)<1 → GetSomething(0x1c)>4000 && MCA → m133(chosen,0x133); else m138(chosen,50) | CLEARED ✓ |
| loop (c) i=6..21: GRN>0 (cmp ax,1 jl); **v read via offset VALUE (0x144, +2/iter) added to country_**; v>0x5f && v<300 (16-bit); sete dl for field12e_==-1; GFTP(i)!=cid via the cid slot; STP(i,0x5a); tail: esi+ebx counters, +2/+4 walkers, `cmp si,0x16` (16-bit i) | CLEARED semantics ✓; shape: offset-walker vs our direct index (probe P7 regressed) |
| maxRes loop: f spilled (fst); **f>maxRes compared FIRST**, IsAResource second; **bound `cmp esi,9; jle`** (`i<=9`); raw dword stores for maxRes/maxResIdx | CLEARED semantics ✓; bound spelling byte-neutral (P2) |
| big while: 16-bit entry guard, TWO n slots, At(n) 32-bit, deficit j-loop (j!=cid vs dword slot, ReallyInTheGame, field1e0_ stride-22 movsx reads, deficit→EDI); **gate order EXACT**: maxRes>=2.2f → IsLive(item) → m49(maxResIdx)!=0 → field138_!=300 → value>0x31 → cont → deficit<40 | CLEARED ✓✓ |
| amount block 1: 95 init; maxRes>2.3f/1.9f/1.0f fld/fcomp; **funds via fild/fcomp against pooled 4000.0f/2000.0f/0.0f — the original source had FLOAT literals** (load-once + fcom/fstp st(0) choreography); deficit<10/25/50 → 25/50/75 | semantics CLEARED ✓; shape: float literals measured NET −23 (P1) — the r6/r7 wall is CONFIRMED as target source shape but unreachable |
| GRN<1 → MCA → m133(item,0x133); else GRN<2 (cmp ax,2) && **funds>2000 INT cmp** && TechLevel(0xd,−1)>0 (**test/jle here**, ≠ DDG's cmp/jge — ours matches) → m133(item,0x134) → **jmp past the GFTP check**; GFTP!=cid → m138(item,amount); cont=0 both paths | CLEARED ✓ — the done-flag spelling scores BETTER than the faithful else-if (P6 −18); recorded |
| best-loop: init stores bestItem(−1) → bestFactor(−1.0f imm32) → bestRel(−1); i SHORT in EDI (16-bit ops); deficit j-loop; GRN>=1; i<12 16-bit; deficit<45; GFTP(i)==cid short-circuit; field1e0_[cid][i]>bestRel; k-loop m49(k); **field324_[k] read TWICE (fld compare + raw dword mov store, no f variable)** | CLEARED semantics ✓; shapes: double-read (P5 −13), short counters (P3/P4 −19) — all regress |
| final loop: **fieldOffset=0x144 re-init ✓, +2/iter ✓ (target `add edx,2` — SAME direction as ours)**; cur = *(short*)(country_+fieldOffset) — **the offset addressing is in the target's final loop too**; GetTradeOrder(cid,i); cur!=300; deficit==0&&relation!=1 → m138(i,amount) ✓; cur<amount → STP(i,amount) via the SHARED call; relation>1; GRN<2; **fieldOffset==0x136 — a KEPT-DEAD comparison on BOTH sides** (0x144+2k never equals 0x136; VC5 cannot prove the induction var bounded — ours keeps it faithfully); funds>2000 INT ✓; TechLevel>0 test/jle ✓; m133(i,0x134) → jmp policy_done (our `goto` ✓); bucket switch 1 (5-way descending, all jmp to the shared call at 0x57360f); policy_done cur<100; bucket switch 2 (5-way ascending >0/>25/>50/>75/>90 → 25/50/75/90/95/100 — matches ours exactly); STP(i,bucket); relation2=GetTradeOrder; relation<relation2 → STP(i,cur); tail: TWO i slots inc, fieldOffset+2, `cmp ax,0x16` (16-bit i) | CLEARED ✓✓ |
| budget block: TechLevel(5,−1); field210_==0 && budget==3 → 4 (field210_ tested FIRST ✓); requests_ walker+countdown (`lea eax,[ebp+0x16]`, ecx=20 dec); budget esi+slot; PleaseBuy(bestItem,1) (bestItem compared 16-bit `cmp ax,0xffff` — SHORT in target); GetSomething(0x1c)>1000 (cmp 0x3e8) with the country_?city_:0 ternary ✓; field210_==0 ✓; order[28] 16-bit stores ✓; ShuffleOrder call exact ✓; shuffle walk: budget>0 top test, IsAMaterial/IsARiches/IsEdible short-circuit, requests_[item]!=0, j-loop GRN>=1 && arr3[item][j]!=0 → PleaseBuy(item,1) + budget mem-dec, 16-iteration countdown copy (ebx=0x10) | CLEARED ✓✓ |
| FreeList ([esp+0x28] slot, test/je) + SEH epilogue (unlink from −1 slot, add esp,0x6c, ret) | CLEARED ✓ |

**No behavioral mismatch exists anywhere in the member.** Verdict: semantics CLEARED; the entire
residual is allocation/layout shape (below).

### Probes (all measured with the current tool; snapshot discipline kept)

| probe | DUSR obj eq/cmp | object total | verdict |
|---|---|---|---|
| baseline (build-a re-measure; digest matches stored r13) | 168/2845 | 3503/9996 | — |
| P1 funds float literals ×6 (`4000.0f/2000.0f/0.0f`, both amount blocks) | 145/2821 | 3480/9972 | **−23 REGRESSION** — reverted (md5-verified; drift re-run OK) |
| P2 maxRes bound `i <= 9` | 168/2845 | 3503/9996 | byte-NEUTRAL — VC5 canonicalizes the branch form; rejected (no-op churn) |
| P5 `field324_[k]` double-read (drop `f`) | 155/2845 | 3490/9996 | **−13 REGRESSION** — reverted |
| P6 done-flag → flat if/else-if (the target's literal shape) | 150/2845 | 3485/9996 | **−18 REGRESSION** — the done-flag form scores BETTER than the faithful else-if; reverted, recorded |
| P7 fieldOffset offset-walker into loops (c)+final | 154/2841 | 3489/9992 | **−14 REGRESSION** — our VC5 allocates the walker differently; reverted |
| P3+P4 `short n` / `short bestItem` | 149/2845 | 3484/9996 | **−19 REGRESSION** — reverted |

Every other member's object row equaled the fresh baseline in ALL probes (verified in the
measure output per probe) — zero cross-member perturbation. All reverts restored from
snapshots copied from LIVE src/ and md5-verified (`b049e249…`).

### Walls recorded this round (mechanism-level, for the next lane)

1. **DUSR allocation-shape floor (NEW, decode-proven).** The full decode shows NO missing
   source-level code: every one of the 948 target instructions maps to a statement of our
   source. The −251 built deficit (built_stripped 2914 vs target_stripped 3165 — NOT
   length-exact, §5 rule) is VC5 scheduling: live-range slot duplication (n×2 in the big while,
   i×2 in the final loop, list×2, cid spills ×3), the jmp-merged STP call, the load-once
   fild/fcom+fstp-st(0) choreography, offset-walker addressing for field138_[i], 16-bit counter
   materialization, SEH parking. **Six decode-informed spelling levers all measured — none
   positive. Do NOT re-grind these six levers.**
2. **The funds-float wall (r6/r7) resolved as target-shape-but-unreachable**: the target's
   source HAD `funds > 4000.0f/2000.0f/0.0f` (fild/fcomp against the pooled floats — proven at
   0x5730d0–0x57314f and 0x5734ae–0x5734f8), but our C2's rendering of the same literals costs
   −23. The INT compares our source uses score better even though they are NOT the original
   spelling — keep them (semantics identical; §5: the three numbers are the gate).
3. (Standing) callee-saved claim-order family (r10–r13) — DUSR's `this`→EBP, deficit→EDI,
   walker/cid slot choices ride on it.

### Discipline record

- Drift: start-of-round **OK** (`umin-r14-start`); after the first revert **OK**
  (`umin-r14-rev1`); end-of-round **OK twice** (`umin-r14-endA`, `umin-r14-endB`) — all with
  throwaway tags.
- Snapshots: `/tmp/opencode/umin/r14/snap-0-baseline` (from LIVE src/, md5-verified against
  hash-start) — every revert restored from it and md5-verified back to
  `b049e2491ef1d3553de275f09b07f1bb`. Source hash before AND after every probe build,
  verified equal.
- call_targets on the final state: candidate 36 / target 36, **0 findings**.
- Evidence: NOT regenerated — the canonical object is byte-unchanged (build-a digest equals the
  stored `umin-{a,b}.json` identity `89f3a2fb…`), and the fresh same-tool re-measure (3503/9996,
  49 exact) is recorded above as the current-tool description of the SAME stored object.
- `warning C4700` (local `i`, UMinister.cpp(516)) appears identically in baseline and all probe
  builds — pre-existing, not introduced this round.

### Round-14 verdict on scope

`?DoUsualSubsidyRule` stays open at 168/2845 (current tool) — semantics CLEAN against the
target (nothing to fix; the round found no GetNumAllies-class bug), residual fully attributed
to allocation shape. The scope's optional second target (DPT −58 / DDG −75) was NOT started:
DUSR did not close, and per the one-round discipline the lane stops here. Next lane: the
remaining deficits are proven allocation-shape — the productive directions are a NEW mechanism
(not spelling), e.g. understanding VC5's cross-block call merging (the STP jmp-share) or the
live-range duplication trigger, or accepting the recorded walls and moving the module to
"complete minus allocator work".
