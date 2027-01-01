# MapIO.obj module result (private, partial)

Partial reconstruction: all 8 file-scope initializers and 2 of the 3 public functions
reproduce the pinned image outside relocation sites exactly (10/11 code members, 469/469
checked bytes on those 10 members). `?MakeMapIODibSection` and `?CreateMapDrawing` are
complete; `?CreateMapFromDrawing` is a 318-byte semantic match that still differs in
register allocation/spill scheduling: 260/290 unmasked bytes equal, 7 relocations, first
unmasked differing offset `0x55` (raw first difference `0x08`, the first call relocation).
There are no MapIO data rows, both clean builds agree apart from timestamps, and the
input audit is clean of copied reference bytes.

## Residual attack log (2026-12-30 session)

The residual was classified with an instruction-aligned diff: the entire difference is
the scheduling of the `sh`/`sw`/`dw`/`wh` evaluation and the `StretchDIBits` argument
block (member offsets `0x51..0x82` plus knock-on register roles at `0x87..0x91`); the
prologue, all GDI calls, the stride block, the loop and the epilogue agree byte-for-byte.
The target computes, after `sh` (spilled to its local): the `work->info_` load into `edx`
(kept live to the call), the spill, `sw` (`dib->info_->biWidth`) into the recycled `ecx`,
then `wh` into `edi`; inside the push block it reloads `dib` for `bits_` at `bits`'
argument position, reloads `sh`, pushes `sw` from `ecx`, and evaluates `dw` late at its
argument position via `mov ecx,[edx+4]` (CSE against the live `work->info_`).

Every source shape tried lands in exactly one of three emissions (scored 260/243/232
unmasked bytes):

- `(sh, dw-stmt, wh)` with `sw` inline — 260/290 (best; shipped). Emits `[winfo->edx]
  [spill][dw->edi][wh->edx]`, hoists the `dib` reload before the pushes, evaluates `sw`
  late via the live `sinfo` in `eax`. All 30 differing unmasked bytes stay inside
  `0x51..0x97`.
- `(sh, sw-stmt, wh)` with `dw` inline (plus every alias/qualifier variant: plain
  `winfo` alias before/after `sw`, `const`, `register`, assignment-forms, multi-
  declarator declarations) — 243/290. Emits `[sw->edi][spill][winfo->ecx][wh->edx]`,
  `dw` late via CSE — the exact mirror of the target's register roles.
- `(sh, wh, sw)` with `dw` inline — 232/290. The walker *sinks* the simple single-use
  `sw` local into the call (evaluated at push position in `eax`), and the sinking poisons
  the later allocation (diffs reach the stride/loop region at `0x86..0x134`).

Also probed without effect: `const`/`register` on the parameters and locals, if-form
`wh`, three-declarator and two-declarator groups, pointer-alias orderings, `&work->info_[0]`
and cast spellings. The target's interleave (`winfo` load, spill, `sw` load, `wh` load,
with `sw` from `dib`) was not produced by any statement order, declarator grouping,
qualifier or alias placement: VC5 either emits the `sw` load first (when its statement
precedes `wh`), sinks it to the call (when it is last/simple), or replaces it with the
`work`-width load (the 260 shape). `src` is left at the 260 shape; the timebox ended with
10/11 members exact and all evidence/audit regenerated.

### Round-2 closure pass (2026-12-30) — the residual's three emissions reproduced; the allocation/schedule circularity isolated

**Result: no source change survived; the module state is unchanged (10 / 11 exact outside relocations, 969 / 999 unmasked bytes equal
on the ten exact members, `?CreateMapFromDrawing` at 260 / 290).** The drift check passed at the start of the round
(`mapio MapIO.obj OK`) and again after the last restore (`mapio MapIO.obj OK`), so the stored evidence describes the source on disk and
the canonical a/b builds, the evidence and the input audit stand unchanged. Every accept/reject below was decided on the **object
total** (the `object` section of the public evidence summary: **969 / 999** for the shipped source), not on the per-member window.

**Shapes measured this round** (all reverted):

| source shape | member | object total |
|---|---|---|
| shipped: `(sh, dw-stmt, wh)` with `sw` inline | 260 / 290 | **969 / 999** |
| `(sh, winfo alias, sw statement, wh via the alias, dw inline via the alias)` | 243 / 290 | 952 / 999 |
| `(sh, winfo alias, wh via the alias, dw AND sw inline)` | 232 / 290 | 941 / 999 |
| `(sh, winfo alias, wh via the alias, sw statement last)` | 232 / 290 | 941 / 999 |

The three scores reproduce the earlier session's three emissions exactly (260 / 243 / 232), so the classification stands: **no statement
order, alias placement or declarator grouping reaches the target's emission.**

**Instruction-level finding (the first real divergence and its cause).** The two streams agree byte-for-byte through the prologue, all
GDI calls, the `sh` computation and the spill at +0x50; they first diverge at **+0x4d**, and the divergence is a **cyclic rotation of
three allocations**:

| | target | candidate (shipped) | candidate (winfo shape) |
|---|---|---|---|
| +0x4d | `mov edx,[ebp+0x10]` — `work->info_` → EDX (live to the call) | `mov edi,[edx+4]` — `dw` → EDI | `mov edi,[eax+4]` — `sw` → EDI |
| +0x50 | the spill of `sh` | the spill of `sh` | the spill of `sh` |
| +0x54 | `mov ecx,[eax+4]` — `sw` → ECX (**the recycled `sh` register**) | `mov edx,[edx+8]` — `wh` → EDX | `mov ecx,[ebp+0x10]` — `winfo` → ECX |
| +0x57 | `mov edi,[edx+8]` — `wh` → EDI | — | `mov edx,[ecx+8]` — `wh` → EDX |
| +0x76 | `mov ecx,[edx+4]` — `dw` evaluated LATE, CSE against the live `winfo` | `dw` already in EDI | `dw` late, CSE against the live `winfo` |

The mechanism is a **circularity between the allocation and the schedule**: in the target the `sw` load sits at +0x54 because its
destination register (ECX) is still busy with `sh` until the spill at +0x50, so VC5 cannot hoist it; in the candidate the `sw`/`dw`
value lands in a *fresh* register that is already free at +0x4d, so VC5 hoists the load there — and the hoisted load then claims the
first free register, which rotates the whole triple. Every statement order resolves the circularity the other way round, which is why the
three emissions are the only ones reachable.

**Walls confirmed.** The statement-order / alias / declarator lever is exhausted (three emissions, 260 / 243 / 232); what remains is the
allocator's choice among three interchangeable allocations plus the load-hoisting decision — an allocator-internal residual, not a
source-shape one. The module therefore stays at 10 / 11 and its ceiling is the same 30 bytes.

### Round-3 closure pass (2026-12-30) — the four anti-hoisting levers, and the ceiling

**Result: no source change survived; the module state is unchanged (10 / 11 exact outside relocations, 969 / 999 unmasked bytes equal).
The drift check passed at the start of the round (`mapio MapIO.obj OK`) and again after the last restore (`mapio MapIO.obj OK`), so the
stored evidence describes the source on disk and the canonical a/b builds, the evidence and the input audit stand unchanged. Every
accept/reject was decided on the **object total** (969 / 999 for the shipped source).

| lever | shape measured | member | object total |
|---|---|---|---|
| shipped | `(sh, dw-stmt, wh)` with `sw` inline | 260 / 290 | **969 / 999** |
| 2 — anti-hoist the `dw` value | `(sh, winfo alias, sw statement, wh via the alias, dw` **volatile** read via the alias`) | 243 / 290 | 952 / 999 |
| 1+2 — anti-hoist the `sw` too | the same with `sw` also a volatile read | 243 / 290 | 952 / 999 |
| 1 — make the load's destination busy | `(winfo alias, sh computed later, sw statement, wh)` | 17 / 290 | 726 / 995 |
| 4 — the `winfo` live to the call | `(sh, winfo alias, sw statement, wh via the alias, dw` inline via the alias`)` | 243 / 290 | 952 / 999 |
| 3 — an opaque call in the argument block | **not attempted** | — | the target has **no call** between the spill at +0x50 and the `StretchDIBits` argument block, so any inserted call would break the byte match by construction |

**Why the levers cannot move it (the circularity, now with the anti-hoist evidence).** The four levers were aimed at the hoisting
decision, and the measurements show the hoisting is not the lever either:

- the volatile treatment does **not** even block VC5's hoist through a cast — the `sw` read is still hoisted to +0x4d in the
  volatile builds (`mov edi,[eax+4]`), so the encoding is unchanged and the same 243 / 952 result follows;
- making the `sh` later (so its register is free earlier) is a large regression (726 / 995) because it changes the `sh` computation and
  the whole argument block;
- with the `winfo` alias live (lever 4) the candidate's third allocation still lands on the fresh register and the target's on the
  recycled one.

The residual is therefore a **mutual dependency between the register allocation and the load schedule** — the target allocates the
`sw` after the `sh` spill (so it takes the recycled ECX and the load cannot be hoisted past +0x50), while the candidate allocates it
before (so it takes a fresh register and the load is hoisted to +0x4d, which in turn rotates the `winfo`/`wh` pair). Every source
shape resolves that circularity the other way round, which is exactly the three emissions (260 / 243 / 232) the earlier session
enumerated.

**Conclusion: MapIO's ceiling is 10 / 11.** The residual is allocator-internal — the choice among three interchangeable allocations plus
the load-hoisting decision — and is not reachable from the source with the levers available (statement order, alias placement,
declarator grouping, qualifiers, anti-hoisting treatments, and the allocation/schedule circularity have all been measured). The module
stays partial; the single non-exact member remains `?CreateMapFromDrawing` at 260 / 290 with first unmasked difference +0x55.

### Round-4 closure pass (2026-12-31) — the four anti-hoisting levers, and the byte-level identification of the residual

**Drift check first: `mapio MapIO.obj OK`** — the source on disk still compiles to the canonical `build-a/MapIO.obj`, so the stored evidence still describes the source and no repair was needed. The header sweep found **no stray declarations** (`DoMapIOOpaque`, `volatile`, `__pragma`, `_emit` — all absent); the opaque-call stub used by lever 3 lived only in a `/tmp/opencode` copy of `decls.h`, never in the module. The module source is byte-identical to the canonical state (`src/MapIO.cpp` verified against the round-3 backup).

**Result: no source change survived; the module state is unchanged (10 / 11 exact outside relocations, 969 / 999 unmasked bytes equal, 10 of 11 members exact).** Every accept/reject below was decided on the **object total** (the `object` section of the public evidence summary), not on the per-member window. The member's length never changed (318 bytes in every build).

| # | lever (source shape) | member equal / 318 | first diff | differing | object total |
|---|---|---|---|---|---|
| — | shipped: `(sh, dw-stmt, wh)` with `sw` inline | **260** | +0x55 | 30 | **969 / 999** |
| 1 | keep a value live across the spill (`const int keep = dw;` used as the `cxDest` argument) | 260 | +0x55 | 30 | 969 / 999 |
| 2 | `volatile` read of the `dw` value (`*(volatile int *)&work->info_->biWidth`) | 260 | +0x55 | 30 | 969 / 999 |
| 3 | an opaque call between the spill and the argument block (`::DoMapIOOpaque();`) | 27 | +0x13 | 255 | 736 / 991 |
| 4 | `work->info_` live to the call via a named alias (`const BITMAPINFOHEADER *winfo = work->info_;`) | 232 | +0x55 | 58 | 941 / 999 |

**Levers 1 and 2 are exactly neutral** — the object is byte-identical to the shipped build, so neither the extra live value nor the `volatile` read changed a single byte of the emission. Lever 3 is catastrophic (the opaque call forces every value to be reloaded from its home, destroying the whole prologue) and lever 4 is a regression. **All four levers fail.**

**The byte-level identification (the new finding this round).** The raw bytes at the first divergence are unambiguous:

```
target 0x40: 24 8b 41 10 8b 48 08 85 c9 7f 02 f7 d9 8b 55 10 89 4c 24 10 8b 48 04 8b 7a 08 85 ff 7f 02 f7 df
built  0x40: 24 8b 41 10 8b 48 08 85 c9 7f 02 f7 d9 8b 55 10 89 4c 24 10 8b 7a 04 8b 52 08 85 d2 7f 02 f7 da
```

The two streams agree byte-for-byte through the `sh` computation and its spill at +0x50, and then diverge at **+0x54** in the *choice of which value is loaded into the recycled register*:

| | target | built |
|---|---|---|
| +0x54 | `8b 48 04` — `mov ecx,[eax+4]` — **`sw`** (dib's width) into the **recycled ECX** | `8b 7a 04` — `mov edi,[edx+4]` — **`dw`** (work's width) into a **fresh EDI** |
| +0x57 | `8b 7a 08` — `mov edi,[edx+8]` — `wh` | `8b 52 08` — `mov edx,[edx+8]` — `wh` |
| +0x76 | `8b 0c 11` — `mov ecx,[edx+4]` — **`dw` LATE**, CSE against the live `edx` = `work->info_` | (no late `dw`; `dw` already in EDI) |

So the target's schedule is: `sh` (spilled) → **`sw` early** → `wh` → and **`dw` evaluated LATE at its own argument position** (+0x76), CSE'd against `work->info_` which stays live in **EDX** from +0x4d all the way to +0x76. Our candidate instead hoists **`dw`** early into a fresh register and leaves `sw` late.

**This inverts the round-2 conclusion about which operand is "hoisted".** The residual is not a hoisting decision at all: in the target, `dw` is *never* hoisted — it is a **late, argument-position expression** — while `sw` is the early one. The source shape that expresses this is "`dw` INLINE at the argument, `sw` a named local". That shape was measured (round 3, and again this round) and it lands at **243 / 952**, i.e. it changes the emission but not to the target's:

| shape | member | object total |
|---|---|---|
| shipped `(sh, dw-stmt, wh)`, `sw` inline | 260 / 290 | 969 / 999 |
| `sw` local, `dw` inline, `wh` local | 243 / 290 | 952 / 999 |
| `sw` local, `dw` inline, `wh` inline | 232 / 290 | 941 / 999 |
| `sw` local, `dw` inline, `wh` local, `work->info_` aliased | 17 / 290 | 726 / 995 |
| `sh`/`sw`/`wh`/`dw` all named locals | 232 / 290 | 941 / 999 |

The full local/inline × order space was enumerated this round (all 2³ combinations of {`sw`,`dw`,`wh`} as local-vs-inline, each in two declaration orders, plus the `sh`-first/`sh`-last variants): the reachable emissions are **260 / 243 / 232 / 19**, and **none** reproduces the target's byte pattern. The `sw`-early/`dw`-late shape does produce the target's *ordering* (late `dw` at the argument position, `work->info_` live in EDX) but lands on the wrong registers at +0x54/+0x57 — the rotation that round 2 identified.

**Conclusion: MapIO's ceiling is 10 / 11.** The residual is the allocator's choice of which of two interchangeable register allocations serves the +0x54 slot (`sw` vs `dw`) — a circularity between the source-level local/inline choice and the register assignment, with the source-level lever demonstrably exhausted (the four agenda levers, the 2³×2 local/inline enumeration, the `volatile` treatment, the named-alias treatment and the opaque-call treatment all measured, none reaching the target). The canonical source, the canonical a/b builds, the evidence and the input audit are unchanged and remain consistent with the source on disk.

### Round-5 closure pass (2026-12-31, mapio lane) — the two untried levers measured; the circularity's exact trigger isolated

**Drift check first: `mapio MapIO.obj OK`** for both `mapio-r2a` and `mapio-r2b` — the source on disk still compiles to the canonical
`build-a/MapIO.obj`, so the stored evidence describes the source and no repair was needed. The module source is byte-identical to the
round-4 state (`src/MapIO.cpp` verified against the saved baseline). **The new call-target check was run on the residual and is
clean:** `python3 tools/call_targets.py --target <exe> --object build-a/MapIO.obj --function "?CreateMapFromDrawing@@YAXPAUTileStruct@@PAVCDib@@@Z" --entry 4993c0 --size 318` → `{"candidate_calls": 3, "findings": 0, "function": "?CreateMapFromDrawing@@YAXPAUTileStruct@@PAVCDib@@@Z", "target_calls": 3}`, exit 0. So no residual is a wrong-callee difference hidden by the relocation mask.

**Result: no source change survived; the module state is unchanged (10 / 11 exact outside relocations, 969 / 999 unmasked bytes equal,
`?CreateMapFromDrawing` at 260 / 290, first unmasked difference 0x55, 30 differing bytes).** No data rows exist. Every accept/reject
below was decided on the object total.

**Lever 1 — the global-pointer-as-local lever (and its member variant). Measured, and it either folds away or is catastrophic.**

| shape | member | fd | db | object total |
|---|---|---|---|---|
| shipped: `(sh, dw-stmt, wh)` with `sw` inline | **260 / 290** | 0x55 | 30 | **969 / 999** |
| `CDib *w = work;` used everywhere (the pointer copy itself) | 260 / 290 | 0x55 | 30 | 969 / 999 |
| `BITMAPINFOHEADER *winfo = work->info_;` used only for `dw` | 260 / 290 | 0x55 | 30 | 969 / 999 |
| `winfo` used only for `wh` | 260 / 290 | 0x55 | 30 | 969 / 999 |
| `winfo` after `sh`, used for both `dw` and `wh` | 260 / 290 | 0x55 | 30 | 969 / 999 |
| `winfo` taken at each use site (fresh load each time) | 260 / 290 | 0x55 | 30 | 969 / 999 |
| `winfo` declared once, used everywhere `work->info_` was | 38 / 290 | 0x1b | 252 | 747 / 999 |
| `winfo` + `sinfo` aliases | 38 / 290 | 0x1b | 252 | 747 / 999 |
| `winfo` + `sinfo` + `sbits` aliases | 15 / 290 | 0x0 | 275 | 724 / 999 |

So the lever's premise — that a named local copy changes what the allocator holds live — is **confirmed but does not help**: a local
that is used once or twice folds away completely (byte-identical to the shipped build, VC 5.0 value-tracks it into the same register),
while a local used *everywhere* adds a live value and collapses the whole schedule to 15–38 / 290. The reverse form (the copy taken
at each use site) is also byte-identical. There is no intermediate regime.

**Lever 2 — the target's evaluation order. Measured; it reproduces the *ordering* but not the register roles, and lands on the known
243 / 232 emissions.** The brief's literal prescription ("`int dw = ...` as a separate statement immediately before the call, and
the same for `sh` and `sw`") and every ordering of it was measured:

| shape | member | fd | db | object total |
|---|---|---|---|---|
| `sh, wh, sw, dw` all separate statements, `dw` immediately before the call | 232 / 290 | 0x55 | 58 | 941 / 999 |
| `sh, sw, wh` separate, `dw` inline at its argument position | 243 / 290 | 0x4e | 47 | 952 / 999 |
| `sh, sw, wh` separate, `dw = work->info_->biWidth` immediately before the call | 243 / 290 | 0x4e | 47 | 952 / 999 |
| `sh, sw, dw, wh` (target's live order), `dw` last | 19 / 286 | 0x2 | 267 | 728 / 995 |
| `sh, wh, dw` with `sw` inline (shipped order, `dw` moved last) | 232 / 290 | 0x55 | 58 | 941 / 999 |
| `dw` separate immediately before the call, `sh`/`sw`/`wh` inline | 40 / 290 | 0x2 | 250 | 749 / 999 |

All land in the previously known set {260, 243, 232, 19, 40}. **A full re-enumeration of the local/inline × statement-order space was
run this round** (all 2⁴ local selections × every permutation of the named statements — 35 distinct shapes, including the ones round 4
enumerated): the reachable scores are 260, 232, 211, 129, 62, 47, 43, 41, 40, 39, 35, 29, 27 — **260 / 290 remains the ceiling** and is
reached only by the shipped shape (`locals={sh,dw}`, order `sh,dw`, `sw` and `wh` inline) and its `sw`-early sibling.

**The circularity's exact trigger, isolated this round (the new finding).** The residual reduces to one question: *what makes VC 5.0
spill `sh` BEFORE it allocates `sw`?* The instruction streams show it precisely:

```
TARGET                                     243-shape (best sw-early build)
 004d mov edx,[ebp+0x10]  winfo             004d mov edi,[eax+4]     sw   <-- loaded FIRST
 0050 mov [esp+0x10],ecx  spill sh          0050 mov [esp+0x10],ecx  spill sh  <-- AFTER
 0054 mov ecx,[eax+4]     sw (recycled ECX) 0054 mov ecx,[ebp+0x10]  winfo
 0057 mov edi,[edx+8]     wh                0057 mov edx,[ecx+8]     wh
```

In the 243 shape the `sw` load is scheduled *before* the `sh` spill, so `sh` still occupies ECX and `sw` must take EDI. In the
target the `sh` spill is scheduled *first*, so ECX is free and `sw` recycles it. **The target's source therefore had `sh`'s register
lifetime complete before `sw` was allocated** — and since `sh`'s last register use is the spill itself (it is pushed from its home
slot `mov eax,[esp+0x20]; push eax`, never from a register), the spill is scheduled at the first point after `sh`'s computation
where the register is needed. Every attempt to force that earlier point was measured and failed:

- `if (sh < 0) sh = -sh;` between `sh` and `sw` — **31 / 286**;
- `int shv = sh;` / `int shp[1]; shp[0] = sh;` / `int *shp = &sh; *shp = sh;` before `sw` — **243 / 290**, no change;
- `sh` used after the call (`(void)sh;`, `if (sh > 0) sh = 0;`) — **260 / 290**, byte-identical;
- an extra live value forcing register pressure (`int keep = sh;`, three `long` copies) — **243 / 290**, no change;
- `sw` as a `volatile` read (`*(volatile int *)&dib->info_->biWidth`) — **243 / 290**, no change (same as round 3's finding
  that `volatile` does not block VC 5.0's hoist through a cast);
- `sw` through a pointer computed after `sh` — compile error (`biWidth` is `long`, not `int`);
- `sw` via the comma expression `(sh, dib->info_->biWidth)` — **243 / 290**, no change.

**Why the two new levers cannot move it.** Lever 1 changes liveness, but the only liveness that matters is `sh`'s register lifetime,
and every source shape that completes `sh`'s lifetime earlier either folds away (no change) or adds a live value that destroys the
schedule. Lever 2 reproduces the target's *evaluation order* — `sw` early, `dw` late, `work->info_` live in EDX, CSE against the live
`sinfo` in EAX — but VC 5.0 still allocates the `sw` destination before the `sh` spill, so `sw` lands in EDI instead of the recycled
ECX, and the triple rotates. **The blocker is VC 5.0's own order of operations inside the back end: it allocates the destination of
a hoisted load before it performs the spill that would free the register that destination wants.** That is an allocator-internal
ordering, and neither new lever reaches it.

**Conclusion: MapIO's ceiling is 10 / 11.** Both levers that had never been tried here have now been measured exhaustively, together
with a fresh enumeration of the whole local/inline × order space; the ceiling is unchanged at 260 / 290 with first unmasked difference
0x55 and 30 differing bytes. The canonical source, the canonical a/b builds, the evidence and the input audit are unchanged and
remain consistent with the source on disk.

### Round-6 closure pass (2026-12-31, mapio lane) — the reference-alias trick and the declaration-order lever measured; the wall re-confirmed

**Drift check first: `mapio MapIO.obj OK`** (tag `probe6`, both runs). The source on disk was verified byte-identical to the round-5
canonical state at every step (SHA-256 of `src/MapIO.cpp` after every restore: `c9c2f061…`), and the canonical a/b object hashes still
match the table below (`d12dc812…` / `fd0e7845…`), so the stored evidence and the input audit describe the source unchanged.
**The call-target check was re-run fresh and is clean:** `{"candidate_calls": 3, "target_calls": 3, "findings": 0}` — no wrong-callee
residual hides behind the relocation mask. The member's report keys confirm the shipped state: 260/290 unmasked equal, 30 differing
unmasked bytes, 7 relocations, built length 318 = target length 318.

**Result: no source change survived; the module state is unchanged (10 / 11 exact outside relocations, 969 / 999 unmasked bytes equal).**
Four shapes were measured this round — one build each, judged on the object total — and every one landed in the **known 243 mirror
emission**, verified by disassembly of the probe object (sw→EDI at +0x4d *before* the spill, spill, winfo→ECX, wh→EDX, dw late via
`mov ecx,[ecx+4]`; first unmasked difference +0x4e, exactly as round 5 recorded for this emission):

| # | lever (source shape) | member | object total | mechanism result |
|---|---|---|---|---|
| — | shipped: `(sh, dw-stmt, wh)` with `sw` inline | **260** / 290 | **969 / 999** | first unmasked diff +0x55, 30 differing |
| A | **the reference-alias trick** on the `sw` load: `long &swr = dib->info_->biWidth; int sw = (int)swr;` in the `(sh, sw, wh)` base with `dw` inline | 243 / 290 | 952 / 999 | **the reference folded** (as it did in UCityViews) — the emission is byte-identical to the plain 243 shape |
| B1 | **declaration/assignment decoupling**: declarations `(sh, wh, sw)` at the top, assignments `(sh, sw, wh)` | 243 / 290 | 952 / 999 | inert — the allocator follows the *assignment* (statement) order, not the declaration order |
| B2 | a discarded-value statement `(void)work->info_;` between `sh` and `sw` (forces the winfo load into the +0x4d slot) | 243 / 290 | 952 / 999 | **the dead pointer load is eliminated before scheduling** — VC 5.0 does not fill slots with dead loads |
| C | the "sw-early sibling" of round 5's note, disassembled for the first time: locals `{sh, sw}`, `dw` and `wh` inline at the argument | 243 / 290 | 952 / 999 | `sw` still hoists pre-spill into a fresh register — the same mirror emission, not a second 260 emission |

**Why these close the brief's remaining levers.** The reference-alias trick was the last named lever never measured on this member; it
folds. The conditional-expression form is already present where it can exist (`sh` and `wh` are ternaries; that IS the abs spelling the
target emits), and a conditional spelling of the `sw`/`dw` loads would emit branch bytes the target does not have between the spill and
the +0x54 load — rejected by construction. The frame-first/value-shape-first ordering was respected: one shape per build, the whole
module measured each time, neighbours confirmed unperturbed (all ten exact members stayed exact in every probe). The thunk form cannot
apply (its only internal callee, `MakeMapIODibSection`, is one of the 11 evidence members of this object and must not leave it; the call
site is a masked relocation either way).

**The wall, restated with this round's evidence.** The +0x4d slot goes to whichever of {winfo, sw} the in-order scheduler meets first.
Statement order `(sh, sw, wh)` meets sw first ⇒ sw hoists pre-spill into a fresh register (243). Statement order `(sh, wh, sw)` meets
winfo first but then wh's value quads precede sw (232, and sw sinks when last). The target's emission — winfo pre-spill, *then* the
spill, *then* sw into the recycled ECX, *then* wh — requires an interleave no source spelling produces: 39 shapes are now measured in
total across rounds 1–6 (35 + 4), the reachable set is {260, 243, 232, 19, 40, …}, and none reproduces the target's byte pattern. The
residual remains the allocator's choice of which interchangeable allocation serves the +0x54 slot, circular with the load schedule and
not reachable from the source. **MapIO's ceiling is 10 / 11.**

## File inventory

Module tree (`.local/m5/modules/mapio/`):

- `src/decls.h` — private declarations for `CDib` (0x3c bytes, `bitmap_` +0x08,
  `bits_` +0x0c, `info_` +0x10, spare fields through +0x38, `CObject` base and
  `DECLARE_DYNCREATE`), `TileStruct` (40 bytes, `visual` at +21), `MapPalette`, API
  declarations, and the `GPoint`/`GRect`/`GFlag`/`GPeriod`/`GTicks` initializer classes.
- `src/MapIO.cpp` — candidate definitions: eight file-scope objects with constructors,
  `MakeMapIODibSection`, `CreateMapDrawing`, `CreateMapFromDrawing`.
- `src/host.cpp` — link stand-ins for the `CDib` methods and `GetRuntimeClass`, plus a
  `main` touching the three MapIO functions; no candidate MapIO code.
- `compile.sh`, `build.sh` — isolated `D:\mio` staging and `D:\mio\tmp` temp, tags
  `mio-a` / `mio-b`, VC 5.0 SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2`, host link
  `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe MapIO.obj host.obj nafxcw.lib
  winmm.lib user32.lib gdi32.lib` (gdi32 for the MapIO API imports).
- `members.py`, `members.json` — 11 code rows (8 initializers located with `before`
  relative to `?MakeMapIODibSection`, 3 public functions), 0 data rows.
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`MapIO.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).
- `compare.py`, `scratch/` — private quick comparison and private source-shape search
  records (not build inputs).

Evidence (`.local/evidence/modules/`):

- `mapio-a.json`, `mapio-a-public.json`, `mapio-b.json`, `mapio-b-public.json`
- `reports-mapio-a/` (11 linked reports), `reports-mapio-b/` (11 linked reports)
- `input_audit_mapio_private.json`, `input_audit_mapio_public.json`

## Placement and reconstructed source shapes

- MapIO's true code range is `0x499070..0x49953e` (three public functions, 981 bytes),
  preceded by its eight initializers at `0x498ef0..0x499040`. The guessed initializer
  range `0x499550..0x4996a0` belongs to `McApp.obj`; `0x4996b0` is McApp's first function.
  `0x498fc0` is a three-byte `TCommand::DoIt` in `MainFrm.obj`, not MapIO.
- Initializers (8): the two `GPoint` objects, two `GRect` objects, `GFlag`, two
  `GPeriod` objects and `GTicks`; all eight reproduce exactly outside 1–5 relocation
  sites each (`13/23/30/21 B` bodies).
- `MakeMapIODibSection` (`0x499070`, 430 B): `new CDib(CSize(217, 120), 8)` with the
  `MapPalette` `LOGPALETTE`-layout stack local; palette values assigned in the target's
  observed store order reproduce 394/394 outside its 9 relocation sites.
- `CreateMapDrawing` (`0x499290`, 233 B): uses the local `BITMAPINFOHEADER *info`, the
  boolean 16-bit stride alignment, 60x108 row loop, and the edge-copy `o` temporary
  form; 229/229 outside its 1 relocation site.
- `CreateMapFromDrawing` (`0x4993c0`, 318 B): source reconstructs the semantics
  (`MakeMapIODibSection`, compatible DC, `SelectObject`, `UsePalette`, source/dest
  height abs values, `StretchDIBits`, `SelectObject`, `DeleteDC`, stride alignment based
  on `biBitCount == 16`, 60x108 pixel conversion loop with `0xff -> 9` and
  `v < 0 || v >= 19 -> 7`, `delete work`). The target's exact control flow and loop tail
  match, and the build is the same 318-byte size, but its register allocation differs.
  Current source uses the closest shape found:
  `int sh = (dib->info_->biHeight <= 0 ? -... : ...); int dw = work->info_->biWidth;
  int wh = (work->info_->biHeight <= 0 ? -... : ...);` with `bool b16` before
  `int stride` and the `base`/`odd` loop. Object compare: 260/290 unmasked bytes equal,
  30 differing unmasked bytes; first unmasked difference offset `0x55` (target at `0x54`
  loads `dib` width into `ecx`; build loads `dw` into `edi` and later schedules the
  spill/width/height block in a different register order). The differing region is
  offsets `0x55..0x91`; after offset `0x95` the stride/loop/delete sequence agrees.

Attempted shapes for `CreateMapFromDrawing` (none produced the target's exact
`ecx`/`edi`/`edx` coloring at `0x4d..0x60`): all permutations of local
`sh`/`sw`/`wh`/`dw` declarations and definitions; point-of-use vs function-top and
mixed declaration/assignment forms; `sinfo`/`winfo`/`sbits` pointer aliases and direct
field access; abs via `if (<=0)`, `if (<0)`, ternary `<=0`/`>0`/`<0`/`>=0`, inline
helper functions, and CRT `abs`/`labs`; `register`/`const`/`volatile`/type variants;
scopes/braces; alternate stride source orders and loop/pointer forms; flag variants
(`/Oa`, `/Ow`, `/Oi`, `/Oy-`, `/G5`, `/G6`, `/Os`, `/Ot`, etc.); and the SP3/RTM/mix
compiler binaries (identical output for the tested source).

## Member table (11 rows: 11 code, 0 data)

| # | name | entry | size | kind | object outside relocs | reloc sites | status |
|---|------|-------|------|------|------------------------|-------------|--------|
| 1 | `_$E118` | 0x00498ef0 | 13 | code | 5/5 | 2 | SAME |
| 2 | `_$E121` | 0x00498f10 | 13 | code | 5/5 | 2 | SAME |
| 3 | `_$E124` | 0x00498f30 | 23 | code | 7/7 | 4 | SAME |
| 4 | `_$E127` | 0x00498f60 | 23 | code | 7/7 | 4 | SAME |
| 5 | `_$E130` | 0x00498f90 | 30 | code | 26/26 | 1 | SAME |
| 6 | `_$E133` | 0x00498fe0 | 21 | code | 13/13 | 2 | SAME |
| 7 | `_$E136` | 0x00499010 | 21 | code | 13/13 | 2 | SAME |
| 8 | `_$E139` | 0x00499040 | 30 | code | 10/10 | 5 | SAME |
| 9 | `?MakeMapIODibSection@@YAPAVCDib@@XZ` | 0x00499070 | 430 | code | 394/394 | 9 | SAME |
| 10 | `?CreateMapDrawing@@YAPAVCDib@@PAUTileStruct@@@Z` | 0x00499290 | 233 | code | 229/229 | 1 | SAME |
| 11 | `?CreateMapFromDrawing@@YAXPAUTileStruct@@PAVCDib@@@Z` | 0x004993c0 | 318 | code | 260/290 | 7 | DIFF |

Total relocation sites: 39 across 11 functions, 156 bytes. Object compare: 999 bytes
compared, 969 equal, 10/11 exact outside relocations, 0 missing, raw exact 0.

## module_evidence summary (builds a and b are identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Module identity digest (both builds):
  `1b509aa473f6e153893feb7c8ba12cd4029fd9879e3cfbfc571f4991e9aadd08`.
- Object (functions): 11 functions, compared 11/11, missing 0, exact outside
  relocations 10/11, raw exact 0, bytes compared 999, bytes equal 969, relocation
  bytes 156.
- Linked (functions): compared 11/11, missing 0, exact 0/11, exact bytes 0 (all linked
  rows in the private host contain link-dependent call/address bytes; the object result
  is the meaningful comparison for this partial module). No gaps compared (`gaps` all 0).
- Data: `null` (no MapIO data rows).
- `CreateMapFromDrawing` remains the single incomplete member: object 260/290 outside
  7 relocs, first unmasked difference offset `0x55`; linked report first difference
  offset `0x08` (relocation site).

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, at least 3 seconds apart, into clean
`mio-a` and `mio-b` output directories, then copied to `build-a` and `build-b`
(refreshed 2026-12-30).

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `MapIO.obj` | 6,593 | `d12dc8121c74d14843acf56432ff448e6396f8e519cee5bc95abaf7e2c7fff87` | `fd0e78453ebd85b2c07a6d5df9c9b717b7ad268058add193148cbcc57c15d0d0` |
| `host.obj` | 4,697 | `f2f95dbee99ede9b5a4552604c6319740b75199d0f675ce252c026e22edc4b59` | `e111459a0235da42b28439bde597a49e955b7c51c4b03dc7e27faa3e1212c804` |
| `host.exe` | 336,384 | `29e668173361683c6fba775cb13ceaa216fa0158bd857cb3eb267e619b711daa` | `df8c0064e9fee9547c05e5c467e6e67e51b22d7a982e2d960ac0081ef87cf1aa` |
| `host.map` | 295,621 | `9634be8433630178095e6106ff4db3bc192acf0d112a58ab2432b74aeeb03e36` | `9f8118a58e2e481b30505a5035b4cc193377a261d0b3c43ad7e3b209da95baeb` |

Byte comparison: `MapIO.obj` and `host.obj` differ only at byte 4 (COFF timestamp);
`host.exe` differs only at byte 184 (PE timestamp); `host.map` differs only in its
timestamp-text bytes (offsets 29, 30, 50, 51). All code, relocations, symbols and
summaries agree.

## Input audit

Public summary (`input_audit_mapio_public.json`, regenerated 2026-12-30): 3 source files,
284 lines, 2 recorded build inputs (`compile.sh`, `build.sh` — the `--input` scripts,
listed with size and digest as the tool records them), 0 byte arrays, 0 hex string
literals, 0 number arrays, 0 inline assembly lines, 0 placeholder markers, 0 string
literals in the reference, 0 sequences/bytes found in the reference; 3 empty bodies and
4 constant-return bodies (all link stand-ins in `host.cpp`/`decls.h`, no MapIO candidate
bodies). Per-file private listing: `src/MapIO.cpp` 154 lines (0 markers, 0 empty, 0
constant returns), `src/decls.h` 80 lines (1 empty inline body), and `src/host.cpp` 50
lines (2 empty, 4 constant returns).

## Ledger expectation

No data rows. Add the 11 code rows above at their target entries/sizes; the eight
initializers are located with `before: {"symbol": "?MakeMapIODibSection@@YAPAVCDib@@XZ",
"index": 8..1}` in target order. Expected status: 10 code members exact outside
relocation sites in the object (`?MakeMapIODibSection` and `?CreateMapDrawing` included);
`?CreateMapFromDrawing` at `0x4993c0` size 318 is partial/approximate with 260/290
unmasked bytes equal outside 7 relocations and first unmasked differing offset `0x55`
(raw first difference offset `0x08`). In the host-linked module evidence all 11 linked
rows are non-exact because of host relocation/address bytes; the module is therefore
reported partial rather than complete.
