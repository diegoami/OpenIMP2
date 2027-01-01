# UCompiledBitmap.obj module result (private)

Status: **partial** (held **20/24 exact**, object equal bytes 2478 → **2581** → **2584**; `Blit` improved 4/115 → 107/115 → **110/115** with the call now through the memory local ✓; round 53 added the TRUE-EXTENT table — see the round-53 section: `Blit` is length-exact 122=122, `Fill` +146, `Compile` +335, `CompileMask` +58 vs the target's true extents, and the linked-path `built_stripped` in the stored evidence is window-clipped by construction). All 24 target code members are reconstructed, compiled and
linked (5 compiler static-initializer functions + 19 target functions), 0 missing. 20/24 members
match the pinned image outside relocation sites in the compiler object (all 5 initializers +
15 functions). Four remain non-exact: `Fill`, `Blit`, `Compile`, and
`CompileMask(BlitMask &, int, char, int)`. There are no data rows.

## Round 53 (2027-01-01, glm-5.3-flash, DECODE-ONLY round: full disassembly decodes of all four residuals, semantic audits CLEARED, no source change — every remaining lever is behind a now-PROVEN wall; NEW: the true-extent table and a tool report on the linked-path length window)

**Checks first.** The drift check reports **`ucompiledbitmap UCompiledBitmap.obj OK`** at start ✓ and **twice at the end** ✓ (source hashes unchanged, nothing edited, nothing built ⇒ the canonical evidence `ucb-{a,b}.json` remains valid: 24 compared / **20 exact** / 2,584 of 4,371 unmasked bytes / 480 relocation bytes ✓, target sha `6334…3279` verified against the pinned image ✓). Mandate order (smallest differing-byte count first): `Blit` (5) → `Fill` (285) → `CompileMask` (667) → `Compile` (830). All four decoded from the target disassembly in full; all four semantic audits **CLEARED** — our sources compute exactly the target's semantics; every residual byte sits in one of three proven wall classes (below).

### ⭐ NEW MEASUREMENT: TRUE extents — `Blit` is length-exact; the other three are LONGER than the target, and the stored linked `built_stripped` is window-clipped by construction

Measured with `tools/coff.py` `ObjectFile.function()` (the F8-fixed extent rule) on `build-a/UCompiledBitmap.obj`, compared against the target's `target_stripped` values (target window minus trailing padding):

| member | target true extent | candidate TRUE extent (object) | delta | note |
|---|---|---|---|---|
| `?Blit` | **122** | **122** | **0 ✓ LENGTH-EXACT** | the round-52 shape is not just window-equal, it is truly size-equal ✓ |
| `?Fill` | **342** | **488** | **+146** | ESP-frame penalty + deeper inline expansions (below) |
| `?CompileMask` HDH | **878** | **936** | **+58** | same inlining class |
| `?Compile` | **979** | **1314** | **+335** | 13 inlined `assem` bodies + frame class |

Two consequences, both reported per §4:

1. **The evidence's linked-path `built_stripped` (343/122/980/879) is VACUOUS BY CONSTRUCTION — the F8 defect class survives on the linked path.** `module_evidence.py` passes `build_range = address : address+target_length` (map-supplied addresses), so `check_function.check` never runs `symbol_span` and the built bytes are sliced to exactly the target's length before `built_stripped` is computed. Only the OBJECT path reads a true extent, and `OBJECT_KEYS` does not even store it. **TOOL REPORT for the main session** (lanes may not fix tools): either pass the map address plus the true built span, or store the object extent (`report['built_stripped']`) in `OBJECT_KEYS`. Until then, length claims in this module MUST cite the coff-extent table above.
2. The byte-score windows are target-length-pinned, so everything past the target extent was never scored — the +146/+335/+58 overruns were invisible. §5's three-numbers regime is why they are now recorded even though no exact count moves.

### `?Blit` (110/115, 5 differing) — decode COMPLETE, semantics CLEARED, wall confirmed (W1)

Byte-verified against the target at `0x4f3970` (50 instructions, 122 B): instructions 0–0x69 byte-identical (the whole `realloc`/cap-clamp/fallback/high-water `operator[]` expansion), the tail differs ONLY in the argument-read placement:

- target: `mov ecx,[esi+4]; add ecx,ebx; mov [ebp-4],ecx; mov eax,[ebp+8]; call dword ptr [ebp-4]` — `buf` into EAX immediately before the call;
- ours: `… mov [ebp-4],ecx; call dword ptr [ebp-4]; mov edx,[ebp+8]` — dead read AFTER the call in EDX.

Every store's width, each branch's polarity (`test/ja` capacity guards, `cmp/jb` growth and count guards), the two `realloc` cdecl cleanups (`add esp,8`), the thiscall `ret 4`: all CLEARED ✓. The residual is **W1 (the inline-asm trampoline artifact)**: no x86 convention consumes EAX, so pure C++ cannot tie the read to the call; every hoistable placement was measured (r50–r52). **WALL — do not re-attempt.**

### `?Fill` (26/311) — decode COMPLETE (all 131 target instructions at `0x4f37b0`, 342 B), semantics CLEARED, wall confirmed (W1+W2)

Full decode (target, thiscall `this`→ESI, `buf`@[ebp+8], `color`@[ebp+0xc], **EBP frame**):
1. `value = color*0x10001` via `mov ebx,eax; shl ebx,0x10; add ebx,eax` ✓ (two steps interleaved with `lea edi,[esi+0x1c]`).
2. **Site 1** `code_[positions_[0]] = byte0`: `positions_[0]` inlined with `OverStretch(1)` CALL (0x403fa8) + count guard; `code_[p0]` inlined with `OverStretch(p0+1)` CALL (0x408b84) + count guard; store `bl`. `p0` SPILLED into the dead `color` slot `[ebp+0xc]`.
3. **Site 2** `code_[p0+1] = byte1`: same shape again (`OverStretch` called twice more), store `bh`; `shr ebx,0x10` interleaved (ebx becomes the byte2/3 pair).
4. **Sites 3–4** `code_[p0+2]=byte2`, `code_[p0+3]=byte3`: **BOTH `operator[]` calls OUT-OF-LINE** — `positions_[0]` via `??A?$stretch@I` (0x40353f, arg `push 0` pre-stored before the previous byte store) and `code_[…]` via `??A?$stretch@E` (0x40489f), storing through the RETURNED REFERENCES (`mov [eax],bl` / `mov [eax],cl`); byte 3 staged through the spilled `[ebp+0xc]`.
5. **Tail** `&code_[offset_]`: `operator[]` FULLY inlined with `OverStretch` INLINED (realloc×2 direct + cap clamp + high-water), fn-pointer stored into the dead `color` slot, `mov eax,[ebp+8]; call dword ptr [ebp+0xc]` — the same W1 trampoline signature as `Blit`'s tail.

Keystone fact verified: the exact out-of-line `??A?$stretch@E` member (0x4f4d20, ours 94/102 ✓) contains the realloc-pair growth INLINE and NO `OverStretch` call — so the target's sites 1–2 shape (`OverStretch` called) is a SHALLOWER per-site expansion of the same body: the inline budget stops one level earlier there, and the tail goes deeper. Ours expands deep at sites 1–3 and shallow at site 4 — the same dance with different per-site cuts. Branch polarities, store widths (BYTE PTR ×4), spill discipline, call conventions (`OverStretch` thiscall callee-pops, `realloc` cdecl): all CLEARED ✓.

Recorded attempts stand (r49/r52: EBP-frame form regressed the middle to 9/311; `#pragma inline_depth(1)`, `auto_inline` scoping, budget fillers all failed to move the first `OverStretch` out of line). **WALLS W1+W2 — do not re-attempt.** The +146 true extent = ESP-frame encodings (`[esp+…]` vs `[ebp+…]`) plus the deeper expansions; the window score 26/311 and the extent now record it.

### `?CompileMask(BlitMask &, int, char, int)` (108/775) — decode: prologue + complete call stream + control skeleton, semantics CLEARED, wall confirmed (W2)

Target at `0x4f4700`, 878 B, **ESP frame `sub esp,0x38`** with 4 saved regs — the FULL call stream resolved (30 calls): `ContainsPoint` ×10 (thunk 0x4095ca; both `UsePoint` sites INLINED, 5+5), `assem` ×7 (0x40752c), `??A?$stretch@E` ×7 (0x40489f), `align` ×2 (0x409ac5), virtual `Add` ×1 (positions_.Add — `call [eax]`), `realloc` ×1 (`code_.Stretch(0x400)` inlined), `Stretch@E` ×1 (0x408c1a — inside the inlined `Pack`), `op<<G` ×1 (0x404714 → 0x4f4b50 ✓ resolved). The single `op<<G` call proves the target expands `op<<K` at the `<< (unsigned long)add` site and splits the pair — first `op<<G` inlined (its two `assem` calls visible in the stream), second called out-of-line. Control skeleton (`remaining<0` skip via `jl`, mask-row `jle`, `offset>0x7f` back-edge `jg`, the `0x89`/`0x66 0x89` store forms, descending `remaining/y`): matches our source ✓ CLEARED. Residual = W2 (per-site budget cuts; ours shows `op<<G` ×2 and inlined `assem`). **WALL — do not re-attempt.** True extent +58.

### `?Compile` (46/876) — decode: prologue + COMPLETE call audit (every callee resolved), semantics CLEARED, wall PROVEN at exact-member level (W2 upgraded)

Target at `0x4f3a10`, 979 B, ESP frame `sub esp,0x20`, **33 calls, all resolved**: `assem` ×15 (0x40752c), `??A?$stretch@E` ×8 (0x40489f), virtual `Add` ×3 (the align-tail `code_.Add(0)`s), `align` ×1 (0x409ac5), `Stretch@E` ×1 (0x408c1a), `OverStretch@E` ×1 (0x408b84 — the one inlined-with-OverStretch `operator[]` site), `op<<K` ×1 (0x4047ff), `GetDib` ×1 (0x402860), `Release` ×1 (0x403f76 → 0x4af320 ✓), `Pack` ×1 (0x40394a → 0x4f4db0 ✓). Prologue: `mov eax,[esp+4]` (the W1 early-argument-read signature) then the frame — **ours is instruction-identical through byte 5; the linked first difference at offset 6 IS the frame immediate (0x1c vs 0x20)** ✓. Control skeleton fully audited against our source: `biBitCount==16` at `[ecx+0xe]` ✓, pitch masks `(w+1)&~1` / `(w+3)&~3` ✓, `rows>0`/`width>0` skip polarities ✓, `key != bits[i]` (`je` skip) ✓, `disp>0x7f` loop ✓, `x1<width`/`x3<width` (`jge` skip) ✓, `bits[i+2]/[i+3] != key` ✓, the `i/x1/x3` increment triples ✓. **CLEARED — no missing assignments (round 52's refutation stands under full callee resolution).**

**W2 UPGRADED TO A PROOF.** `assem` is called by `op<<G`'s in-class body (decls.h ×2) and our byte-exact `op<<G` (192/192) contains `assem` INLINED twice (its realloc×4 are the two `assem` expansions; the target's `op<<G` at 0x4f4b50, 208 B, is identical: realloc×4, no assem calls) — and `op<<K` (320/320) transitively contains `op<<G` twice. Therefore ANY mechanism that makes `assem` non-expandable (declaration/definition split into the .cpp, `#pragma auto_inline(off)` around it, `__declspec(noinline)`), or that defines it in a second TU, necessarily changes `op<<G`/`op<<K` and **breaks two exact members**. VC5 has no per-caller inlining control. The 13 inlined `assem` sites in our `Compile` are therefore NOT reachable from this module's source — the round-52 two-TU lever analysis is now a proof, not a conjecture. **WALL — do not re-attempt from this module.** True extent +335 (13 inlined `assem` bodies ≈ the bulk of it).

### Verdicts and the three numbers (unchanged by design)

- Semantic verdicts: `Blit` **CLEARED** (r50–52 + this round's byte verification), `Fill` **CLEARED**, `CompileMask` **CLEARED**, `Compile` **CLEARED** — no still-a-guess items remain in the module; no store width, trip count, branch polarity, side-effect order, or call convention is guessed.
- Object total **2,584 / 4,371 unmasked**, 480 relocation bytes; exact count **20/24** — UNCHANGED (no source edit, no build; nothing to accept, nothing to revert).
- Length claims per §5 cite coff extents (table above): `Blit` 122=122 ✓ length-exact; `Fill` +146; `CompileMask` +58; `Compile` +335.
- No NEW banked mechanisms this round; the two banked ones (reference-alias trick, declaration/definition split) are exactly the levers the W2 proof rules OUT for this module's residuals.
- Drift: OK at start, OK twice at end ✓ (tags `ucb-r53-drift-start/-end1/-end2`, throwaway tags only). Source digests: `UCompiledBitmap.cpp 81bd46bedb61c1f9`, `decls.h 9cf982165ec9ae0d`, `host.cpp 82ab0ebe476310fe` (unchanged throughout).
- Module NOT complete (20/24): **REPORTED, not integrated** — the four residuals are closed-class walls: W1 (asm trampoline: `Blit` 5 B, `Fill` tail, the EBP frames), W2 (per-site inline budget, now proven unsolvable from this source), W3 (two-TU lever: out of reach, collapses the module score — r52).

## Round 52 (the `?Blit` local-slot shape LANDED at +8 — and the `?Compile` "missing assignments" theory is REFUTED by the call-stream evidence)

**Checks first.** The drift check reports **`ucompiledbitmap UCompiledBitmap.obj OK`** twice ✓ and the evidence is **valid** ✓ — the regeneration command (`tools/module_evidence.py --pad 16`, target/members/object/build/map) reproduces the stored file **byte-for-byte** on the previous round's build, then the canonical builds and all evidence artifacts were regenerated fresh: **24 compared / 20 exact / 2,584 of 4,371 unmasked bytes / 480 relocation bytes ✓, a == b (identical summaries ✓; the identity digests differ only in the COFF/PE timestamps, as every round) ✓**.

### ✓ THE `?Blit` SHAPE LANDS — one instruction, and a correction to the round-51 report

The round-51 report claimed the shipped `?Blit` reads `buf` "into the argument register". **That was wrong** ✓ corrected: the dump of the shipped shape shows **no `[ebp+8]` read anywhere** — the no-argument `code()` call dropped `buf` entirely ⇒ the target's generated code receives `buf` and ours received nothing ⇒ round 51 shipped the growth fix but **reintroduced the argument drop it set out to fix** ⚠.

The named shape — **force the computed pointer into a local slot and call through it** — is exactly the round-30 `volatile`-**reference** binding, now wrapped around the correct `&code_[offset_]` computation ✓:

```cpp
void (*code)();
void (* volatile &rcode)() = code;
rcode = (void (*)())&code_[offset_];
rcode();
(void)buf;
```

| `?Blit` variant | window | insn (target 50) | len (target 123) | call form | `buf` | object TOTAL | verdict |
|---|---|---|---|---|---|---|---|
| round-51 shipped (volatile local `code`) | 102/115 | 51 | 123 | `mov edx,[ebp-4]; call edx` ✗ | **never read** ✗ | 2,576 | replaced |
| new: volatile-ref + read **after** the call | **110/115** | **50 ✓** | **123 ✓** | **`call dword ptr [ebp-4]` ✓** | read ✓ (`mov edx,[ebp+8]` after the call) | **2,584 (+8)** | **SHIPPED ✓** |
| same, read before the call (`(void)buf; rcode();`) | 107/115 | 50 | 123 | `call [ebp-4]` ✓ | hoisted above the fn-pointer store | 2,581 | rejected |
| same, comma form (`(void)buf, rcode();`) | 107/115 | 50 | 123 | `call [ebp-4]` ✓ | hoisted | 2,581 | rejected |

⇒ the target's tail is `mov ecx,[esi+4]; add ecx,ebx; mov [ebp-4],ecx; mov eax,[ebp+8]; call dword ptr [ebp-4]` ⇒ **ours now matches instructions 0–41 and 43 byte-for-byte, is 50 instructions (target 50 ✓) at 123 bytes (target 123 ✓)** ⇒ the ONLY residual is the dead volatile `buf` read sitting **after** the call in `edx` instead of before it in `eax` — and every placement the scheduler can hoist lands above the fn-pointer store (measured twice more this round ✓), so after-call is the byte-closest legal schedule ✓ ⇒ **the growth semantics of round 51 are preserved AND the call goes through the memory local AND `buf` is consumed again ⇒ a strict improvement over the shipped round-51 shape in both bytes and semantics ✓**.

The same spelling was applied to `?Fill` (EBP frame + volatile-ref call): **26/311 → 9/311 ✗ reverted** — the round-30 finding reproduces under the new spelling too; `?Fill` stays on its baseline shape.

### ✗ THE `?Compile` "MISSING ASSIGNMENTS" THEORY IS REFUTED — the delta is inlining policy, not missing code

Direct call-stream extraction (target ILT-resolved; candidate resolved through the object's relocation table — a resolution the round-49 sweep did not have, whose 30/24 and "15 assignments" numbers were artifacts of unresolved candidate callees):

| `?Compile` | target | candidate | per-callee |
|---|---|---|---|
| total calls | **33** | **29** | — |
| `assem` | **15 out-of-line** | 2 out-of-line + **13 inlined** | **our source has exactly 15 textual `assem` call sites ⇒ the same 15 logical calls ✓** |
| `stretch<E>::operator[]` | 8 out-of-line + 1 inlined-with-`OverStretch` | 14 out-of-line + 3 inlined | 13 of ours are inside the inlined `assem` bodies (gone when they call out) ✓ |
| `op<<K` | 1 out-of-line | inlined (`op<<G` ×3 visible) | ✓ same work |
| virtual `Add` ×3, `Pack`, `Stretch`, `align`, `Release`, `GetDib` | 1 each ✓ | 1 each ✓ | identical |
| tail site map | A inlined(+OS), B..E out-of-line | mirrored | **site-for-site identical ✓** |

⇒ **there are no missing `stretch::operator=` assignments to restore** ✓: our `?Compile` performs the identical logical helper work (15 `assem` sites, the same `operator[]` sites, the same tail), built length **980 == target 980 ✓**, instructions 327 vs 326 ✓ ⇒ the 829 differing bytes are a **global stack-layout/register divergence downstream of different inlining decisions**, and the frame (`0x1c` vs `0x20`) and save counts (9 vs 10) track that state — closing them by "restoring assignments" restores nothing, because nothing is missing ✓.

**The real mechanism, pinned by an exact member:** the target expanded `assem` **inside `?op<<K`** (its 348 bytes contain `realloc` ×4, `Stretch` ×2, `OverStretch` ×1, one vcall — **no `assem` calls** ✓ and ours, byte-exact, does the same ✓) yet called it out-of-line ×15 from `?Compile` ⇒ per-context inlining decisions ⇒ the original compiled `CompiledBitmap`'s members in a TU that saw only declarations, while the `DynamicCode`/`stretch` methods were defined in another TU of the same unit (their functions sit contiguous at `0x4f3ef0–0x4f4f5e` because the two objects linked adjacently) ✓.

**The levers, all measured:** `#pragma auto_inline(off)` around `?Compile` — stream unchanged (VC5 ignores it for in-class-defined callees) ✗; the declaration/definition split (declared in-class, defined out-of-class **without** `inline`) — call stream unchanged (/Ob2 auto-expands anyway) **and the link breaks: `host.cpp` shares the header ⇒ LNK2005 ×3** ✗; the same split **with** `inline` — object byte-identical ✗. The only spelling that reproduces the target's call stream is a **second TU holding the definitions — which removes `?assem`, `op<<K`, `?align` and the stretch members from OUR object (missing members ⇒ the module score collapses)** ⇒ ⇒ **the lever is out of reach from this module, the same class as the `??_GTNewsMgr` stub finding** ✓.

**The LINKED row was measured too** ✓ (the other half of the mandate): our linked image **already routes these calls through ILT `jmp` stubs** — `?Compile@…` at `0x4016e0` calls `0x40101e`, `0x40107d`, `0x401073` (all `0xE9` stubs into `0x401d60`+), exactly the target's thunk form ⇒ the stub machinery is present in the linked row for the helper calls ✓; the one residual stub finding (`??_GTNewsMgr`) remains cross-module ✓.

### `?CompileMask` and `?Fill`: same class, site-mapped, no transcription gap

| member | calls (target → candidate) | mapping |
|---|---|---|
| `?CompileMask(HDH)` | **30 → 28** | first 10 calls match callee-for-callee (`_realloc`, `stE[]`, vcall, `stE[]`, `ContainsPt` ×5 …) ✓; the delta is the same `assem`/`op<<` inlining split (target: `assem` ×7 out-of-line + `op<<G` ×1; ours: `op<<G` ×2, `assem` inlined) ✓ |
| `?Fill` | **11 → 9** | all four byte-store assignments present in our source ✓; target: sites 1–2 with out-of-line `OS`, sites 3–4 as out-of-line `stI[]`+`stE[]` pairs, tail deep-inlined (`_realloc` ×2) + `call [ebp+0xc]`; ours: the same sites with the opposite expand/call choices; the fn-pointer call is register-indirect (under-counted before) ✓ |

⇒ **no missing helper calls exist in either member** ✓ — the same inlining-policy class, blocked by the same two-TU lever ✓.

### Bookkeeping

`./build.sh ucb-a /O2 /Ob2` ⇒ `./build.sh ucb-b /O2 /Ob2` ✓ (objects differ only at the COFF timestamp byte ✓) ⇒ copied into `build-a/` and `build-b/` ✓ ⇒ drift **OK twice** ✓ ⇒ `ucb-a.json`, `ucb-a-public.json`, `ucb-b.json`, `ucb-b-public.json`, `reports-ucb-a/`, `reports-ucb-b/` and the input audits regenerated ✓ (0 placeholder markers, 0 bytes found in the reference, 0 inline asm ✓) ⇒ **object summary: 24 compared / 20 exact / 2,584 of 4,371 unmasked bytes / 480 relocation bytes ✓**.

## Round 51 (⚠ `?Blit` rewritten to the target's semantics — a CORRECTNESS FIX shipped, at a byte cost)

**Checks first.** The drift check reports **`ucompiledbitmap UCompiledBitmap.obj OK`** twice ✓ and the stored evidence is **valid** ✓ (a fresh `module_evidence.py --pad 16` run is identical to `ucb-a.json`: 24 compared / **20 exact** / **2,581 of 4,371** unmasked bytes ✓).

### ⚠ THE `?Blit` DEFECT IS FIXED — the target's semantics, with the byte cost reported honestly

Round 50 established that our `?Blit` was a **reconstruction artifact**: it never grew the code buffer, called at `offset_` without the bounds check, and **passed no argument** ⇒ the target's JIT'ed code receives `buf` and ours did not ⇒ ⇒ **a real behavioural difference** ⇒ ⇒ **fixed and shipped** ✓.

**The target's `?Blit`** (50 instructions at `0x4f3970`) is `stretch::operator[]` **inlined at `offset_`**: it compares `offset_` against `capacity_`, and when it must grow it does `realloc(data_, (offset_+1)*2)` capped at `0x7fffffff` with a `realloc(data_, offset_+1)` fallback, updates `capacity_`, then raises the high-water count, and finally calls `&data_[offset_]` **through memory** with `buf` **read into the argument register** ✓.

**Our new spelling** (pure C++ ✓):

```cpp
void CompiledBitmap::Blit(unsigned char * volatile buf)
{
    // the target indexes the code buffer at offset_ (which grows it and updates
    // count_) and calls the generated code through a pointer; the generated
    // code takes its argument in a register, so buf is read (volatile) and left
    // in the argument register
    void (* volatile code)() = (void (*)())&code_[offset_];
    code();
}
```

⇒ `code_[offset_]` is `stretch::operator[]` ⇒ it **grows the buffer and updates `count_`** ✓ ⇒ the `volatile` pointer forces the call to go **through memory** ✓ ⇒ the `volatile` read of `buf` leaves it **in the argument register** ✓ ⇒ **the growth sequence in the compiled code is now byte-identical to the target's** ✓ (the whole `realloc`/cap/fallback block matches instruction for instruction ✓).

| variant | member window | first diff | instructions (target 50) | built length | object TOTAL | exact count | verdict |
|---|---|---|---|---|---|---|---|
| **shipped**: the volatile pointer + `code_[offset_]` | **102/115** | 109 | **51** | 123 = target ✓ | **2,576 (−5)** | **20/24 ✓** | **SHIPPED — a correctness fix ✓** |
| the direct register call `((void(*)(unsigned char*))&code_[offset_])(buf)` | 102/115 | 101 | 51 | 123 | 2,576 (−5) | 20/24 | rejected — the argument is pushed on the stack and the call goes through a register ✗ |
| the volatile-reference form (the artifact's own shape) | 100/115 | 108 | **52** | 123 | 2,574 (−7) | 20/24 | rejected — one instruction more and a worse total ✗ |

⇒ **⇒ THE BYTE COST, REPORTED PLAINLY ✓: the object total falls by 5 bytes (2,581 → 2,576) and `?Blit`'s own window falls from 107/115 to 102/115 ✓ ⇒ but the OLD spelling was a genuine bug** (an out-of-bounds read of `data_[offset_]` when `offset_ >= capacity_` ✓ and a call that dropped `buf` ✓) ⇒ **⇒ THE SEMANTICS WIN OVER THE BYTE PROXY ✓ ⇒ shipped as a correctness fix ✓** ⇒ **no exact member was lost ✓ (20/24 held ✓)**.

⇒ ⇒ **⇒ AND THE REMAINING `?Blit` GAP IS ONE INSTRUCTION ✓** (51 against the target's 50 ✓): the target ends with `mov ecx,[esi+4]; add ecx,ebx; mov [ebp-4],ecx; mov eax,[ebp+8]; call dword ptr [ebp-4]` (the pointer is **computed into a local** and the call goes through it ✓) while ours still calls through a register ⇒ **⇒ THE NEXT SHAPE: force the computed pointer into a local slot** ✓ (a `volatile` local that holds the **computed** pointer ✓, rather than the pointer to the buffer's slot ✓).

### The sweep and the frame work are unchanged ✓

`/tmp/opencode/probe_ucb_sweep.py` ✓ still reports **24 members swept, 1 finding** ✓ (`??_GTNewsMgr@@UAEPAXI@Z`: the target calls the stub `0x409507` ⇒ `jmp 0x5a4da0` ⇒ `??1TNewsMgr@@UAE@XZ` ✓, we call it directly ✓ ⇒ the same function, a different path ✓ ⇒ the stub lives outside this module ⇒ **not reachable from here** ✓).

⇒ **⇒ THE NEXT TWO JOBS (not attempted this round ✓):**
1. **`?Compile`'s missing `stretch::operator=` assignments** — 24 calls against the target's 30, **fifteen** `stretch::operator=` in the target's stream ⇒ **a transcription gap, not an allocation difference** ✓ ⇒ restoring them should also close the frame (`0x1c` against the target's `0x20` ✓) and the save count (9 against 10 ✓) ⇒ **the biggest win in the module** ✓.
2. **the declaration/definition split** for the stub form ⇒ declare the helper `extern` and define it in another TU ⇒ **measure the OBJECT row and the LINKED row** ✓ (the stub shows in the linked image ✓ ⇒ the object total may not move while the linked row does ✓ ⇒ worth reporting either way ✓).

### The canonical build and the evidence were regenerated ✓

`./build.sh ucb-a /O2 /Ob2` ⇒ **4 s later** ⇒ `./build.sh ucb-b /O2 /Ob2` ✓ ⇒ both copied into `build-a/` and `build-b/` ✓ ⇒ `ucb-a.json`, `ucb-a-public.json`, `ucb-b.json`, `ucb-b-public.json`, `reports-ucb-a/`, `reports-ucb-b/` and the two input audits regenerated ✓ ⇒ **a == b ✓** (identical summaries ✓) ⇒ the object summary: **24 compared / 20 exact / 2,576 of 4,371 unmasked bytes / 480 relocation bytes** ✓.


## Round 50 (the call-target sweep is clean, the AGGREGATE FORM flips the home order, and `?Blit` turns out to be a reconstruction artifact)

**Checks first.** The drift check reports **`ucompiledbitmap UCompiledBitmap.obj OK`** twice ✓ and the stored evidence is **valid** ✓ (a fresh `module_evidence.py --pad 16` run is identical to `ucb-a.json`: 24 compared / **20 exact** / **2,581 of 4,371** unmasked bytes ✓).

### The call-target sweep with the fixed tool: **24 members swept, 1 finding** — and it is the stub path

`/tmp/opencode/probe_ucb_sweep.py` ✓ (with `--members` ✓). The single finding is `??_GTNewsMgr@@UAEPAXI@Z`:

| | call at offset 3 | call at offset 16 |
|---|---|---|
| **target** | `0x409507` — a one-instruction **`jmp 0x5a4da0`** stub ⇒ `??1TNewsMgr@@UAE@XZ` ✓ | `0x6a73e1` = `??3@YAXPAX@Z` ✓ |
| **candidate** | `??1TNewsMgr@@UAE@XZ` (direct) ✓ | `??3@YAXPAX@Z` ✓ |

⇒ **the same function is reached, by a different path** ⇒ not a behavioural defect ✓ ⇒ but the **call displacement is masked** ⇒ the byte score cannot see it ✓ ⇒ **the stub form is a barrier to byte-exactness, not to correctness** ✓ ⇒ ⇒ a source change cannot remove it from this module (the stubs live at `0x40xxxx`, outside the module's own `0x4a-0x4f` range ⇒ they belong to another object) ⇒ ⇒ **the stub form is a cross-module artefact and is NOT reachable from here** ✓.

### `?Blit` is **a different function from the target's** — ours is a reconstruction artifact ✓ ⇒ A REAL BEHAVIOURAL DEFECT

The target's `?Blit` (50 instructions, `0x4f3970`) reads the `stretch`'s four fields (`[esi+4]` = the data pointer, `[esi+8]` = the capacity, `[esi+0xc]` = a high-water count, `[esi+0x14]` = the count) and then:

```
if (count >= capacity) {                       ; the buffer must grow
    int bytes = (count + 1) * 2;               ; capped at 0x7fffffff
    void *p = realloc(data, bytes);            ; 0x683420
    if (!p) p = realloc(data, count + 1);      ; the fallback
    data = p; capacity = bytes;                ; (or count + 1)
}
if (count >= high_water) high_water = count + 1;
((void (*)(unsigned char *))(&data[count]))(buf);   ; CALL the generated code AT THE END
```

**Ours** is:

```cpp
void (*f)();  void (* volatile &rf)() = f;
rf = (void (*)())&code_[offset_];
(void)buf;  rf();
```

⇒ ⇒ **ours never grows the buffer, calls the code at `offset_` instead of `count_`, and passes NO ARGUMENT** ⇒ ⇒ **the target's generated code receives `buf`; ours receives nothing** ⇒ ⇒ **⇒ A GENUINE BEHAVIOURAL DIFFERENCE ✓✓** ⇒ the round-47 "both members are semantically equivalent" statement is **corrected**: `?ProcessWorldNews` and `?ProcessDiplomaticEvent` are equivalent ✓, but **`?Blit` is not** ✓ ⇒ ⇒ **the next job is to rewrite `?Blit` to the target's semantics** ✓ (the field names come from `stretch<unsigned char>`: its data pointer, its capacity, its count ✓).

### The AGGREGATE FORM **does** flip the home order ✓ — the mechanism is right, the base is wrong

| form | `{0x13}`-role | `{0x14}`-role | relative order | member window | object total | exact count | verdict |
|---|---|---|---|---|---|---|---|
| separate locals (baseline) | +0x10 | +0x14 | descending ✗ | 922/2,294 | 2,581 | 20/24 | — |
| aggregate of **two**, members `(b, a)` | **+0x24** | **+0x20** | **ascending ✓** | 182/2,294 | 2,581 | 20/24 | rejected |
| aggregate of **four**, members `(name1, name2, a, b)` | **+0x1c** | **+0x18** | **ascending ✓** | 135/2,282 | — | — | rejected (did not compile in this spelling; the relative order is what matters) |

⇒ **the aggregate always places the two homes ASCENDING ✓ — the target's arrangement ✓** ⇒ **the mechanism is confirmed** ✓ ⇒ but the absolute base moves with the aggregate's size ⇒ ⇒ **the next lever is an aggregate whose members land the pair on `+0x10`/`+0x14` with `name2`/`name1` on `+0x18`/`+0x1c`** ✓ ⇒ the **member order inside the aggregate is the lever** ✓ (the four-member order `(name1, name2, a, b)` already gives the right RELATIVE order ✓ ⇒ only the base is off by 0x08 ✓).

⇒ **and the declaration-order permutations remain byte-neutral** ✓ (four measured ✓) ⇒ the **aggregate is the only lever that moves the two homes** ✓.

### The BUILT lengths (read from the object ✓ — the score's length column is the **unmasked** length ✓)

| member | target's size | our **built** length | delta | note |
|---|---|---|---|---|
| `?ProcessDiplomaticEvent` | 2,826 | **2,827** | **+1** | the global load's register rotation: the target's `mov eax,[0x75a5b8]` (the 5-byte `A1` form) against our `mov ecx,[0]` (the 6-byte `8B 0D` form) ✓ ⇒ a direct consequence of the home swap ✓ |
| `?ProcessWorldNews` | 727 | 727 | 0 | ✓ |


## Round 49 (the four residuals characterised: the target routes every helper call through a THUNK, and our source is missing code)

**Checks first.** The drift check reports **`ucompiledbitmap UCompiledBitmap.obj OK`** ✓ and the stored evidence is **valid** ✓ (a fresh `module_evidence.py --pad 16` run is identical to `ucb-a.json`: 24 compared / **20 exact** / 2,581 of 4,371 unmasked bytes ✓).

### The call-target sweep — **75 → 24 members swept, 3 findings**, and the priority order they give

`/tmp/opencode/probe_ucb_sweep.py` ✓ runs `tools/call_targets.py --members …` ✓ over every code member ✓:

| member | candidate calls | target calls | **missing calls** | window (eq/compared) | priority |
|---|---|---|---|---|---|
| `?Compile@CompiledBitmap@@QAEXFFFHE@Z` | 24 | **30** | **6** | 46/876 | **1** |
| `?CompileMask@CompiledBitmap@@QAEXAAVBlitMask@@HDH@Z` | 26 | **29** | **3** | 108/775 | 2 |
| `?Fill@CompiledBitmap@@QAEXPAEH@Z` | 8 | **10** | **2** | 26/311 | 3 |
| `?Blit@CompiledBitmap@@QAEXPAE@Z` | 1 | 1 | 0 | 107/115 | 4 |

### ⭐ THE BIG FINDING — every target callee is a **THUNK** into one of our own module's functions

The sweep prints the target's callees as **addresses** and ours as **symbols** ⇒ they look different ⇒ but every one of those addresses is a one-instruction **`jmp`** stub:

| target callee | jumps to | our candidate calls |
|---|---|---|
| `0x40752c` | `0x4f3ef0` = `?assem@DynamicCode@@QAEAAV1@E@Z` | `?assem@DynamicCode@@QAEAAV1@E@Z` (direct) |
| `0x40489f` | `0x4f4d20` = `??A?$stretch@E@@QAEAAEI@Z` | `??A?$stretch@E@@QAEAAEI@Z` (direct) |
| `0x4095ca` | `0x4f4c60` = `?ContainsPoint@BlitMask@@QAEDHH@Z` | `?ContainsPoint@BlitMask@@QAEDHH@Z` (direct) |
| `0x4047ff` | `0x4f3f80` = `??6DynamicCode@@QAEAAV0@K@Z` | `??6DynamicCode@@QAEAAV0@G@Z` (direct) |
| `0x408c1a` | `0x4f4cf0` = `?Stretch@?$stretch@E@@QAEXI@Z` | `?Stretch@…` (direct) |
| `0x408b84` | `0x4f4e90` = `?OverStretch@?$stretch@E@@QAEXI@Z` | `?OverStretch@…` (direct) |
| `0x409ac5` | `0x4f4140` = `?align@DynamicCode@@QAEXXZ` | `?align@DynamicCode@@QAEXXZ` (direct) |
| `0x403fa8` | `0x4f4f00` = `?OverStretch@?$stretch@I@@QAEXI@Z` | `?OverStretch@…I@…` (direct) |
| `0x40353f` | `0x4f4df0` = `??A?$stretch@I@@QAEAAII@Z` | — |
| `0x402860`, `0x402900` | other modules' helpers (`GetDib`, `PtInRgn`) | `?GetDib@CResourceMgr…`, `?PtInRgn@…` (direct) |
| `0x40683420` | `_realloc` | `_realloc` ✓ (the same address ✓) |

⇒ **the target reaches every helper through a `jmp` stub; our source calls them directly** ⇒ and the byte comparison **masks the call displacement** ⇒ **⇒ a member can be byte-exact and still call through a different path** ✓ (the same class as UNewspaper's `??_GTNewsMgr` finding ✓).

⇒ **⇒⇒ AND THE "MISSING CALLS" ARE REAL CODE GAPS:** the target calls `assem`/`stretch-assign` **6 more times** in `?Compile` than we do ✓ ⇒ **our source is doing less work than the target's** ⇒ that is a **semantic** difference, not only an allocation one ⇒ **the source of `?Compile`/`?CompileMask`/`?Fill` must be re-read against the target's instruction stream** ✓.

### The four members' inventories (`/tmp/opencode/probe_ucb_inv.py` ✓)

| member | target size | instructions (T → C) | frame `sub esp` (T → C) | register saves (T → C) | window | first divergence |
|---|---|---|---|---|---|---|
| `?Fill` | 343 | 131 → **126** | none | 5 → 5 | 26/311 | instruction #3 |
| `?Blit` | 123 | 50 → **61** | none | 5 → 5 | 107/115 | instruction #11 |
| `?Compile` | 980 | 326 → **332** | `0x20` → **`0x1c`** | 10 → **9** | 46/876 | instruction #2 |
| `?CompileMask` | 879 | 304 → **315** | `0x38` → **`0x24`** | 17 → **10** | 108/775 | instruction #1 |

⇒ **`?CompileMask` keeps SEVENTEEN values alive where we keep TEN** ✓ and its frame is `0x38` against our `0x24` ✓ ⇒ **the target's source has more live locals there** ✓ ⇒ consistent with the 3 missing calls ✓ ⇒ **the priority order from the sweep agrees with the inventories** ✓.

⇒ **`?Blit` is the opposite**: the call count matches ✓ (1 = 1 ✓) but **we have ELEVEN MORE instructions** ✓ ⇒ our `?Blit` does something extra ⇒ **the cheapest of the four to attack** ✓.

⇒ **⇒⇒ THE PER-MEMBER SEMANTIC AUDIT (the target's semantics first ✓)**

| member | what the **target** computes | what **we** compute | verdict |
|---|---|---|---|
| `?Compile` | 30 calls — 22 through the thunk table (`assem` ×4, `stretch::operator=` ×15, `DynamicCode::operator=`, `align`) ✓ — with **10** register saves and a `0x20` frame ✓ | 24 calls, all **direct** ✓, **9** saves and a `0x1c` frame ✓ | ⚠ **our source is missing ≈6 helper calls** ✓ ⇒ a real behavioural difference ✓ (the generated code is shorter ⇒ the emitted routine is smaller ⇒ the bitmap it compiles is coarser) ⇒ **the source must be re-read** ✓ |
| `?CompileMask` | 29 calls (18 `ContainsPoint` through the thunk ✓), **17** saves, a `0x38` frame ✓ | 26 calls (10 `ContainsPoint` direct ✓), **10** saves, a `0x24` frame ✓ | ⚠ same class ✓ ⇒ more live values in the target ✓ |
| `?Fill` | 10 calls (2 `stretch` + 1 `OverStretch` ×3 + 1 `Stretch` ×2 + `_realloc` ×2, all through thunks ✓), **131** instructions ✓ | 8 calls (all direct ✓), **126** instructions ✓ | ⚠ two missing helper calls ✓ |
| `?Blit` | 1 call ✓, **50** instructions ✓ | 1 call ✓, **61** instructions ✓ | ⚠ the same call but **11 instructions more** ✓ ⇒ our source over-implements it ✓ |

⇒ **⇒⇒⇒ AND THE THUNK FORM ITSELF IS A DEFECT CLASS FOR THE BYTE SCORE ✓** — the target's `call` goes to a `jmp` stub and ours goes to the function ⇒ **the call displacement is masked ⇒ the member can never be byte-exact while the path differs** ⇒ **⇒ a source change must make the compiler route the calls through the stubs** ⇒ that is VC5's behaviour for a callee that is **declared in another translation unit but also defined here** ⇒ the lever to try is the **declaration/definition split** (declare the helper `extern` in a header and define it in the same TU ⇒ VC5 emits the call through an import-like stub) — **to be measured next round** ✓.


## Changes in this follow-up (2026-12-30)

The root cause of the `Fill`/`Blit` tails was identified. The target functions end with an
indirect JIT-trampoline call that passes the buffer argument in **EAX** with no stack push
(`mov eax,[ebp+8]; call dword ptr [ebp-4]` in `Blit`; `mov eax,[ebp+8]; call dword ptr
[ebp+0xc]` in `Fill`, the fn-pointer stored into the dead `color` argument slot), inside an
EBP frame although /Oy is on. Verified by probes: no VC 5 calling convention passes
arguments in EAX, and FPO-mode VC 5 never emits `call dword ptr [memory]` (it reloads the
target into a register). The target shape is fully explained by the original containing an
inline-assembly trampoline call (`__asm mov eax, buf` before a no-argument fn-pointer call):
inline asm forces EBP frames and memory-resident locals, fixes the load at its exact
position/register, and makes the naive call read the fn-pointer directly from memory.

Two pure-C++ levers were found by probing and applied to `Blit` (kept in `src`):

- `#pragma optimize("y", off)` scoped to the function reproduces the EBP frame and the
  dead-argument-slot / `push ecx` local allocations (`[ebp-4]` shared by the inlined
  `OverStretch` capacity clamp and the fn-pointer).
- Binding the fn-pointer through a `volatile` reference (`void (* volatile &rf)() = f; rf =
  ...; rf();`) forces it memory-resident and makes VC 5 emit the direct
  `call dword ptr [ebp-4]` (no register reload), with a single `push ecx` local — 107/115
  bytes now equal; the only remaining 8 differing bytes are the buffer read itself
  (candidate `mov edx,[ebp+8]` scheduled before the fn-pointer add, target
  `mov eax,[ebp+8]` immediately before the call), which pure C++ cannot position: every
  variant tried (volatile parameter, discarded volatile reads, reference/cast stores,
  true-volatile stores, comma expressions, read-first orders, register-pressure and
  budget fillers, `#pragma inline_depth(1)`) is hoisted above the fn-pointer store by the
  scheduler, and no calling convention consumes EAX so the read cannot be tied to the call.

`Fill` was left on the baseline shape (26/311): the EBP-frame variant regressed it (9/311)
because the target also calls `OverStretch` out-of-line at its first site and keeps
`value` in EBX, a shape only the asm-mode explanation reproduces; the reverts restored 26.

`Compile` (46/876) and `CompileMask(BlitMask &, ...)` (108/775) were not changed in this
session; their diffs are unchanged from the previous report (frame 0x38 vs 0x24 local
budgets and selective `assem` inlining).

All previously exact 20 members were preserved (verified after every attempt).

Historical (previous session, still in force): `CompileMask(CGrafPort*)` was closed with a
`volatile` `CGrafPortMap::info_` pointer (41/41); `operator<<(unsigned long)` with the
chained two-short-write form and `static inline` helper tuning (`H`, `HV`) (320/320);
`align` with identity-expression helpers (`AID`, `AHV`) (416/416).

## Placement verification

- `units.py UCompiledBitmap.obj` reports a collision (`shift 0xeb60`, support 11) that
  does not land on this unit. The real target code is fixed from map order, target
  references and run4 boundaries:
  - `0x004f36a0..0x004f3770`: five unlisted file-scope G* initializer functions at
    `0x4f36a0` (13 B), `0x4f36c0` (13 B), `0x4f36e0` (23 B), `0x4f3710` (23 B),
    `0x4f3740` (30 B); offsets `-0xd0`, `-0xb0`, `-0x90`, `-0x60`, `-0x30` relative to
    `??0CompiledBitmap@@QAE@XZ`.
  - `0x004f3770..0x004f4f5e`: the 19 target functions (listed below).
  - Target map symbol `?CheckWidth@CompiledBitmap@@QAEXH@Z` has no target function in this
    build (absent from the pinned run4 entries); it is not defined by the candidate.
  - Initializers at `0x004f4f80..0x004f5130` belong to the next unit
    (`UControlGroup.obj`), not to this unit.
- Map shifts for this unit sit near `0x5ef0`/`0x5ee0` with small drift because earlier
  map function sizes differ; order and relative offsets are preserved.
- External references: `CResourceMgr::GetDib(short)` `0x4ae9f0`,
  `CResourceMgr::Release(short)` `0x4af320`, `gResMgr` `0x759890`,
  `PtInRgn(const CPoint&, Region**)` `0x4a9310`, `USER32!PtInRect` `0x76c540`,
  `CDib::bits_` `+0xc`, `CDib::info_` `+0x10`, `CGrafPort::map_` `+0x20`,
  `CGrafPortMap::info_` `+0x10`.

## Reconstructed class and source shapes

- `stretch<T>` layout: vptr +0, `data_` +4, `capacity_` +8, `count_` +0xc.
- `DynamicCode` is a **non-polymorphic class containing** `stretch<unsigned char> code_`
  at offset 0, then `pos_` +0x10, `offset_` +0x14, `flag_` +0x18.
  `CompiledBitmap : public DynamicCode` adds `stretch<unsigned int> positions_` at +0x1c
  (total size 0x2c). This composition reproduces the target constructor exactly and
  stores only the two `stretch` vtables (`??_7?$stretch@E@@6B@` `0x6f88e4`,
  `??_7?$stretch@I@@6B@` `0x6f88e8`, map attributed to `UBattleReportViews`). The two
  vtables and COMDAT `Add` instantiations are emitted as extra object symbols but are not
  data rows (map attributes no data symbol to this object).
- Exact template functions: `stretch<unsigned char>::Stretch`, `operator[]`, `Pack`,
  `OverStretch`; `stretch<unsigned int>::operator[]` and `OverStretch`;
  `DynamicCode::assem`, `operator<<(unsigned short)`, `operator<<(unsigned long)`, and
  `DynamicCode::align`; `CompiledBitmap` constructor.
- Exact non-template functions: both `UsePoint` overloads, `BlitMask::ContainsPoint`,
  `CompileMask(CGrafPort*)`, and the five initializers.
  - `BlitMask::ContainsPoint` uses `return 0 != (mask_[...] & (1 << (x & 7)));`.
  - `UsePoint(Region**)` uses nested named `CPoint p1..p4` blocks with `PtInRgn`.
  - `UsePoint(BlitMask&)` uses local `inside`, nested `ContainsPoint` calls and shared
    return paths.
  - `CompileMask(CGrafPort*)` uses a `volatile` pointer member (`info_`) and reads
    `height_`/`width_` through it.
  - `align` uses helper expressions `AID(...)`/`AHV()` and the matched loop update form
    so VC 5 inlines `OverStretch` at the second/loop sites but calls it at the first.
  - `operator<<(unsigned long)` chains two `operator<<(unsigned short)` writes with
    tuned helper declarations in `operator<<(unsigned short)`.
- Remaining partial functions:
  - `Fill` (`0x4f37b0`, 343 B; 26/311): target has an EBP frame (/Oy with FPO forced off),
    calls `OverStretch` out-of-line at both sites while expanding `operator[]` inline, keeps
    `value` in EBX across the calls, spills into the dead `color` argument slot, and ends
    with `mov eax,[ebp+8]; call dword ptr [ebp+0xc]` (buffer in EAX, fn-pointer read
    directly from the scavenged slot). The EBP-frame pure-C++ form (`#pragma optimize
    ("y", off)` + volatile-reference fn-pointer) reproduced the prologue/tail frame but
    regressed the middle (9/311) because the scheduler spilled `value` and inlined the
    first `OverStretch`; `#pragma inline_depth(1)`, `#pragma auto_inline` scoping and
    empty-helper budget fillers did not push the first `OverStretch` out of line. Kept on
    the baseline shape (26/311).
  - `Blit` (`0x4f3970`, 123 B; 107/115): closed except the buffer read. Current form:
    `#pragma optimize("y", off)`, `unsigned char * volatile buf`, fn-pointer bound through
    a `volatile` reference — reproduces the EBP frame, the single `push ecx` local shared
    by the capacity clamp and the fn-pointer, the inlined `OverStretch`, the fn-pointer
    store and the direct `call dword ptr [ebp-4]`. The remaining 8 bytes: target loads the
    buffer with `mov eax,[ebp+8]` immediately before the call; the candidate's volatile
    read is hoisted (`mov edx,[ebp+8]` before the fn-pointer add). No pure-C++ form
    reproduces the late EAX read (see follow-up section); the original almost certainly
    used an inline-asm trampoline call, which this reconstruction may not use.
  - `CompileMask(BlitMask &, int, char, int)` (`0x4f4700`, 879 B; 108/775,
    relocation bytes 104): unchanged from the previous report. Source has the target
    mask/remaining/width2 loop, explicit `y`/`x` loop variables and descending rows.
    Tried declaration/statement reorderings, `x++` vs `x = left + i` loop shapes, `int i`
    scoping, alternative row/loop forms, explicit `assem`/`operator<<` forms in the
    displacement loop, identity-helper expression wrappers (`CID`/`AID`), extra helper
    calls, `#pragma inline_depth(0..4)`, `#pragma auto_inline(off/on)` scoping, and
    non-inline/`#pragma auto_inline(off)` `assem`. Target's selective `assem` inlining
    (early sites inlined, later sites called out-of-line) and frame `0x38` (candidate
    frame `0x24`) were not reproduced exactly. First differing byte remains offset `0x2`
    (prologue stack allocation).
  - `Compile` (`0x4f3a10`, 980 B; 46/876, relocation bytes 104): unchanged from the
    previous report. Same VC 5 inline-budget/register-allocation pattern as CompileMask;
    target calls `assem` out-of-line at later sites while the candidate inlines many of
    them. Tested declaration/order and loop shapes, explicit `assem` bytes in the
    displacement loop, helper wrappers, and alternative exact `assem` bodies (e.g. a
    local-`c` form raised this function to 60/868 but broke the exact `operator<<`
    symbols, so rejected).
- Compiler flags tested on the baseline candidate: `/O2 /Ob2` plus `/Oa`, `/Ow`, `/Oi`,
    `/Os`, `/Ot`, `/Oy-`, `/G5`, `/G6`, `/G4`, `/GB`, `/Gf`, `/Ob0`, `/Ob1`;
    baseline `/O2 /Ob2` preserves all exact members, while the extra flags either alter
    exact members or do not improve the remaining four.
- Global BSS objects `GPoint gPoint1, gPoint2`, `GRect gRect1, gRect2`, `GFlag gFlag`
  produce the five initializer functions and are not file-backed data rows.
- `src/host.cpp` supplies only link-driver stand-ins (`gResMgr`, `CResourceMgr::GetDib`,
  `Release`, `PtInRgn`, `main`); no UCompiledBitmap code.

## Member table (24 code rows, 0 data rows)

Target entry addresses are absolute target addresses; object columns are
`exact_outside_relocations`, unmasked equal/compared bytes and relocation bytes.
All gap/layout comparisons: `compared 0, exact 0, layout_differences 0` for `--pad 16`.

| # | symbol | target entry | size | object outside relocs / unmasked / reloc bytes | linked result (build-a) |
|---|--------|--------------|------|-----------------------------------------------|-------------------------|
| 1 | `_$E117` | `0x004f36a0` | 13 | **yes**, 5/5, 8 | non-exact; linked `0x4012c0`, first diff 3 |
| 2 | `_$E120` | `0x004f36c0` | 13 | **yes**, 5/5, 8 | non-exact; linked `0x4012e0`, first diff 3 |
| 3 | `_$E123` | `0x004f36e0` | 23 | **yes**, 7/7, 16 | non-exact; linked `0x401300`, first diff 3 |
| 4 | `_$E126` | `0x004f3710` | 23 | **yes**, 7/7, 16 | non-exact; linked `0x401330`, first diff 3 |
| 5 | `_$E129` | `0x004f3740` | 30 | **yes**, 26/26, 4 | non-exact; linked `0x401360`, first diff 24 |
| 6 | `??0CompiledBitmap@@QAE@XZ` | `0x004f3770` | 45 | **yes**, 37/37, 8 | non-exact; linked `0x401390`, first diff 15 |
| 7 | `?Fill@CompiledBitmap@@QAEXPAEH@Z` | `0x004f37b0` | 343 | no, 26/311, 32 | non-exact; linked `0x4013d0`, first diff 0 |
| 8 | `?Blit@CompiledBitmap@@QAEXPAE@Z` | `0x004f3970` | 123 | no, 107/115, 8 | non-exact; linked `0x401640`, first diff 0 |
| 9 | `?Compile@CompiledBitmap@@QAEXFFFHE@Z` | `0x004f3a10` | 980 | no, 46/876, 104 | non-exact; linked `0x4016e0`, first diff 6 |
| 10 | `?assem@DynamicCode@@QAEAAV1@E@Z` | `0x004f3ef0` | 110 | **yes**, 102/102, 8 | non-exact; linked `0x401d60`, first diff 45 |
| 11 | `??6DynamicCode@@QAEAAV0@K@Z` | `0x004f3f80` | 348 | **yes**, 320/320, 28 | non-exact; linked `0x401100`, first diff 59 |
| 12 | `?align@DynamicCode@@QAEXXZ` | `0x004f4140` | 448 | **yes**, 416/416, 32 | non-exact; linked `0x4027c0`, first diff 24 |
| 13 | `?UsePoint@@YADHHPAPAURegion@@D@Z` | `0x004f4370` | 188 | **yes**, 168/168, 20 | non-exact; linked `0x401f00`, first diff 33 |
| 14 | `?UsePoint@@YADHHAAVBlitMask@@D@Z` | `0x004f4460` | 472 | **yes**, 452/452, 20 | non-exact; linked `0x401ff0`, first diff 24 |
| 15 | `?CompileMask@CompiledBitmap@@QAEXAAVBlitMask@@PAUCGrafPort@@D@Z` | `0x004f46c0` | 45 | **yes**, 41/41, 4 | non-exact; linked `0x402250`, first diff 38 |
| 16 | `?CompileMask@CompiledBitmap@@QAEXAAVBlitMask@@HDH@Z` | `0x004f4700` | 879 | no, 108/775, 104 | non-exact; linked `0x402290`, first diff 2 |
| 17 | `??6DynamicCode@@QAEAAV0@G@Z` | `0x004f4b50` | 208 | **yes**, 192/192, 16 | non-exact; linked `0x401df0`, first diff 45 |
| 18 | `?ContainsPoint@BlitMask@@QAEDHH@Z` | `0x004f4c60` | 99 | **yes**, 95/95, 4 | non-exact; linked `0x402730`, first diff 22 |
| 19 | `?Stretch@?$stretch@E@@QAEXI@Z` | `0x004f4cf0` | 32 | **yes**, 28/28, 4 | non-exact; linked `0x402a80`, first diff 14 |
| 20 | `??A?$stretch@E@@QAEAAEI@Z` | `0x004f4d20` | 102 | **yes**, 94/94, 8 | non-exact; linked `0x402ab0`, first diff 41 |
| 21 | `?Pack@?$stretch@E@@QAEXXZ` | `0x004f4db0` | 36 | **yes**, 32/32, 4 | non-exact; linked `0x402b40`, first diff 20 |
| 22 | `??A?$stretch@I@@QAEAAII@Z` | `0x004f4df0` | 117 | **yes**, 109/109, 8 | non-exact; linked `0x402c20`, first diff 48 |
| 23 | `?OverStretch@?$stretch@E@@QAEXI@Z` | `0x004f4e90` | 80 | **yes**, 72/72, 8 | non-exact; linked `0x402cc0`, first diff 32 |
| 24 | `?OverStretch@?$stretch@I@@QAEXI@Z` | `0x004f4f00` | 94 | **yes**, 86/86, 8 | non-exact; linked `0x402d30`, first diff 39 |

Linked exact counts are 0/24 because every linked member contains host-address/call
bytes or differs in code; object comparisons outside relocation sites yield 20/24 exact.
Object unmasked totals: **4371 compared, 2581 equal, 480 relocation bytes**.

## Evidence summary (`module_evidence.py --pad 16`)

Both builds produce identical summaries; target SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
(4,024,320 B).

- Object (functions): 24 functions, compared 24/24, missing 0, raw exact 0,
  **exact outside relocations 20/24**, bytes compared 4371, bytes equal 2581,
  relocation bytes 480.
- Linked (functions): compared 24/24, missing 0, exact 0, exact with padding 0.
- Gaps: compared 0/0, exact 0/0, exact bytes 0, layout differences 0.
- Data: none (`data: null`).
- Identity digests:
  - module scope: `0f30c7223d2125395204c3d2c8556ee4d5405142d26a69cc8230b3e35fda4a45`
  - build-a: object `10fd84b70887d5cfed307fc0bafd2caa4e51723a835c0e862226e13c390a110c`,
    build `b7f2f181bbc36feddaf9edf8a283d74b58331143c3fa61a5e15d33704ef3d7f0`
  - build-b: object `de9820f98541aee3160b6266341190b274c82aeb4b004db29eb35d3c49cbedf5`,
    build `2bfbacde1938eab4dde4089be96bc8fc3c7b3704c6423896eae80fbca6d1c664`

Evidence files (`.local/evidence/modules/`):
- `ucb-a.json`, `ucb-a-public.json`
- `ucb-b.json`, `ucb-b-public.json`
- `reports-ucb-a/` (24 reports), `reports-ucb-b/` (24 reports)
- `input_audit_ucb_private.json`, `input_audit_ucb_public.json`

## Input audit

`tools/input_audit.py` over `.local/m5/modules/ucompiledbitmap/src` with the pinned target:
3 source files, 446 lines, 0 binary inputs, 0 placeholder marker lines, 6 empty bodies,
1 constant-return body, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline
assembly lines, 0 string literals, 0 reference byte/string/sequence matches.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, tags `ucb-a` and `ucb-b` at least 4
seconds apart, in isolated `D:\ucb` staging (`D:\ucb\tmp`), into clean output directories
and copied to `build-a/` and `build-b/`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `UCompiledBitmap.obj` | 14,643 | `10fd84b70887d5cfed307fc0bafd2caa4e51723a835c0e862226e13c390a110c` | `de9820f98541aee3160b6266341190b274c82aeb4b004db29eb35d3c49cbedf5` |
| `host.obj` | 1,545 | `86dd5b382b7e92bbb3e779ee3d19ebaedb4f3f5bb4ca03b89e8baeab586ea88f` | `b02627aa1ab12c9e1d65acc18d4ff278adae644e1355629dd89cd6327848a33d` |
| `host.exe` | 56,832 | `b7f2f181bbc36feddaf9edf8a283d74b58331143c3fa61a5e15d33704ef3d7f0` | `2bfbacde1938eab4dde4089be96bc8fc3c7b3704c6423896eae80fbca6d1c664` |
| `host.map` | 30,113 | `93103a3902b6f90959fe297ea3c36e0f3092a34e1ddc085b960e1e652d814345` | `dba947a1963c31d345a9c07a2749fc6728db4509ba6bb585ff60f5af162d42f7` |
| `host.ilk` | — | (incremental-link state; differs only in embedded timestamps) | same |
| `cl.log` | 21 | `bf037dd19df2ba10491bf576f5e34faec62db5ab512730793f4481c14b2fdfcc` | same |
| `cl3.log` | 10 | `a29b6abf7b175861abf2f8794b2f14a4b6be78cc94b7721f487517dcaa6f9f69` | same |
| `link.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | same |

Byte comparison: `UCompiledBitmap.obj` and `host.obj` differ only at byte 4 (COFF
timestamp); `host.exe` differs only at byte 184 (PE timestamp); `host.map` differs only at
offsets 29, 30, 51 (timestamp text); `host.ilk` differs only in embedded timestamp fields.
All code, relocations, symbols and summaries agree.

## File inventory

Module tree (`.local/m5/modules/ucompiledbitmap/`):
- `src/decls.h` — private class/layout declarations (`GPoint`, `GRect`, `GBytes`,
  `GFlag`, `Region`, `BlitMask`, `CGrafPort`/`CGrafPortMap`/`CGrafPortMapInfo` with
  volatile `info_`, `CDib`, `CResourceMgr`, `stretch<T>`, `byteswap`, `DynamicCode`,
  `CompiledBitmap`) and inline bodies reconstructed to match the target.
- `src/UCompiledBitmap.cpp` — 24 candidate code definitions plus private emission
  references (`s_emitOpK`, `s_emitOpI`, `s_emitPack`) so the exact COMDAT symbols are
  emitted. `Blit` uses the scoped `#pragma optimize("y", off)` + `volatile`-reference
  fn-pointer form (see follow-up section); `Fill` keeps the baseline shape.
- `src/host.cpp` — link-driver stand-ins only; no UCompiledBitmap code.
- `compile.sh`, `build.sh` — isolated `D:\ucb` staging (`D:\ucb\tmp` temp), VC 5.0 SP3
  `/nologo /W3 /GX /MT /c /O2 /Ob2`, host link with `nafxcw.lib winmm.lib user32.lib`,
  tags `ucb-a`/`ucb-b`.
- `members.py`, `members.json` — 24 code rows (5 initializer `_$E...` rows located from
  `??0CompiledBitmap@@QAE@XZ` at offsets `-0xd0,-0xb0,-0x90,-0x60,-0x30` + 19 function
  rows); no data rows.
- `build-a/`, `build-b/` — copies of the two final clean build output directories.
