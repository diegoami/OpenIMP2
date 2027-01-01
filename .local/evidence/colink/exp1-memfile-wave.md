# Co-link experiment 1: memfile + wave in ONE image (2027-01-01)

**Question:** can two independently-reconstructed modules compile and link into one
image without conflicts? Today every module is verified in isolation against its own
host stand-ins; cross-module declaration conflicts are invisible to the per-module
evidence loop. This is the biggest unknown on the road to a standalone binary.

**Pair:** `memfile` (7/7) + `wave` (12/12) — memory-file wrapper + wave-audio RIFF
helpers; small, self-contained, disjoint domains (the cleanest corner of the complete
set: memfile, wblitmask 6/6, mcos 3/3, sioux 5/5, wave 12/12, dibpalette 16/16,
disclaimer 14/14, mcresfile 14/14).

**Discipline:** canonical modules under `.local/m5/modules/` untouched (copies only);
all builds in scratch tags (`colink-*`, never canonical `-a`/`-b`); target sha256
verified before every evidence run:
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓

**Verification convention for this pair:** these modules have no data members and are
verified at OBJECT level — `exact_outside_relocations` on every member (their canonical
RESULT.md records linked-exact = 0 by design: a host link can never reproduce the
target's addresses). Co-linkage "survives" iff the joint build's objects are still
byte-exact outside relocations **and no source change was needed to achieve the link**.

## 1. Baseline (scratch copies, canonical flags /O2 /Ob2)

| module | build | object verdict |
|---|---|---|
| memfile | colink-mf-a | 7/7 exact outside relocations, 290/290 unmasked bytes — identical to stored canonical evidence |
| wave | colink-wv-a | 12/12 exact outside relocations, 2068/2068 unmasked bytes — identical to stored canonical evidence |

(Object-file *hashes* differ from canonical builds — COFF header timestamp + non-code
metadata; code sections compare byte-identical. The project's pass rule: "OK (code
identical; N non-code bytes differ) IS A PASS.")

## 2. Attempt log

### Attempt 1 — naive union joint host: SUCCESS (zero conflicts)
A single host TU including **both** modules' `decls.h` verbatim (wave's first, memfile's
second), defining the MemFile class exactly as the module's private host does,
instantiating a MemFile and calling a wave member. Staged per-module exactly as the
canonical compile.sh scripts do (separate staging dirs), compiled with `/O2 /Ob2`,
linked `MemFile.obj Wave.obj host.obj nafxcw.lib winmm.lib user32.lib` (the union of the
two canonical link lines).

- cl exit 0 on all three TUs. Only diagnostic: wave's pre-existing canonical
  `Wave.cpp(209): warning C4018 signed/unsigned mismatch`.
- Link exit 0. **Zero duplicate symbols, zero unresolved, zero warnings.**
- Map contains all members: `?Open@MemFile` @00401170, `?Close@MemFile` @00401280,
  all 12 `?Wave*` members @004012f0..00401d90, memfile's 5 globals
  (gPoint1/gPoint2/gRect1/gRect2/gFlag) @0040db50..0040db80.

### Attempt 2 — make the joint image actually RUN: SUCCESS
Wave's real members dereference their pointer args (its canonical host calls
`WaveStartDataRead(NULL,NULL,NULL)` and is link-only by design). Fixed host: valid
addresses holding NULL (`WaveCloseReadFile(&hmmio,&pwfx)` with both NULL-valued →
returns 0 without deref). Rebuilt (`colink-joint-b`), linked clean, **ran under Wine:
exit code 2** = memfile's `Open("missing")` returned false (as designed, exercising
Open+Close) AND wave's member returned 0. Both modules executed in one process.

(Bonus datum from the first host's crash: the page fault landed at 0040151A — exactly
`?WaveStartDataRead` @00401510 +0xA — the NULL deref at the wave member's *linked*
address. The linked joint code is the real code.)

### Attempt 3 — conflict probes (the taxonomy work)
- **Probe A — host include-order flip** (memfile_decls BEFORE wave_decls): cl exit 0.
  Order-independent for this pair: memfile's decls.h includes nothing (self-contained
  value types); wave's defines `STRICT` then windows.h/mmsystem.h. No macro or
  declaration collision either order.
- **Probe B — `STRICT` leaked into MemFile.cpp's TU** (`/DSTRICT`, simulating a
  full-image shared pre-header defining it once before every windows.h): cl exit 0 and
  **MemFile.obj still 7/7 exact, 290/290 unmasked bytes** — STRICT changes no prototype
  this TU uses, so codegen is unchanged. Harmless *for this pair*.
- **Probe C — naively link BOTH modules' private hosts** (four objects): compile fine,
  link fails with the one true conflict demonstrated in this experiment:
  `host_wv.obj : error LNK2005: _main already defined in host_mf.obj` →
  `fatal error LNK1169`. Fix (already embodied by attempts 1–2): an image has exactly
  ONE entry point; module-private hosts are link scaffolding and must not ship.

## 3. Conflict taxonomy (memfile + wave)

| # | class | observed? | detail |
|---|---|---|---|
| C1 | entry point duplication | **demonstrated** (LNK2005/LNK1169) | private hosts collide on `_main`; fix = one app-level host |
| C2 | duplicate type declarations, identical tokens | **0 in pair; observed latent in 4 other modules** | see §4 |
| C3 | duplicate type declarations, differing layout | **0 in pair; observed latent (CDib)** | see §4 |
| C4 | macro / pre-header conflicts | **harmless in pair** (STRICT probe B) | must be defined exactly once image-wide |
| C5 | link-level duplicate strong symbols | **0** | module helpers are file-static or uniquely mangled; memfile's `_$E`-style init thunks unique |
| C6 | missing stand-ins / CRT flavor clash | **0** | both /MT, nafxcw; `___xc_a..z` absorbed both objects' ctor thunks |
| C7 | non-code object divergence | **observed, PASS** | joint Wave.obj +18 bytes = header timestamp + one unnamed aux record; all sections, all 54 named symbols, string table identical; code 2068/2068 |

**Joint-link status: SUCCESS** — first attempt, no fixes to either module needed.

**Exactness survival: YES** — joint-built objects re-measured against the pinned
target: memfile 7/7 (290/290), wave 12/12 (2068/2068), all `exact_outside_relocations`,
byte counts identical to the stored canonical evidence. No declaration was touched.

## 4. Extrapolation to ~70 modules (read-only decls.h census, complete modules)

The pair was the clean corner. The census over the other complete modules' private
`decls.h` shows the two latent classes are already live in the set:

- **C2 (token-identical duplicates):** `GPoint`, `GRect`, `GBytes`, `GFlag` are
  declared **token-identical** (md5-verified per definition) in at least FOUR modules:
  `memfile`, `wblitmask`, `disclaimer`, `mcresfile`. Any single app-level TU that
  includes two such headers hits C++ redefinition errors — even though every copy
  agrees. Fix path: one shared value-types header; replacing each module's private copy
  with an include of it leaves the TU's parse identical → object provably unchanged
  (and verifiable per module with the standard object-exact re-check).
- **C3 (same name, different layout):** `CDib` exists as `class CDib` (raw stand-in:
  `pad0[0xc]; base_; info_`) in wblitmask and as `class CDib : public CObject` (full
  MFC-rooted layout, 15 fields) in dibpalette. Both modules are complete (6/6, 16/16):
  each is object-exact *in its own windows* — neither is "wrong"; they model different
  extents of the same target class. Reconciliation needs one canonical target-proven
  layout per class name, then re-verification of BOTH modules' windows against it.
- **Framework roots:** the MFC-derived chains (`CSiouxDialog : public CDialog`,
  `CDisclaimerDialog : public CSplitDialog : public CDialog`,
  `CDibPalette : public CPalette`) make the app TU's CObject/CDialog/CPalette stand-ins
  a global-layout contract. The 2027-01-01 corpus scan already recorded the hazard:
  `CObject=5 slots` consistent except usoundplayer's local CObject stand-in (~CObject
  FIRST, slot 0 — latent 1-slot shift); the "+5 own virtuals" vs "+6" TObject
  calibration families must never be cross-ported.
- **Prediction arithmetic:** the joint link needed ZERO reconciliations for a disjoint
  pair. Per the census density (≥4/8 sampled small modules sharing the 4 G-types;
  ≥1 name-class CDib-layout conflict in 2; MFC roots in every dialog module), a naive
  ~70-module union faces roughly **one redefinition conflict class per duplicated type
  name** (on the order of 5–15 names judging from the small-module sample: GPoint,
  GRect, GBytes, GFlag, CDib, plus the framework roots) — but each has a mechanical,
  per-module-provable fix (shared header / canonical layout), while **true linker-level
  conflicts are expected near zero** (VC5 only rejects duplicate strong symbols; module
  helpers are file-static or uniquely mangled, and init thunks are per-object). The
  bottleneck is evidence reconciliation, not linking. The two real global contracts the
  image must fix once: STRICT/windows pre-header (C4) and the entry point (C1).

## 5. Recommendation for the next pair / next step

1. **Next step (cheapest, highest value): prototype the shared-header convention.**
   Extract `gvalue_types.h` (the four G-types) + a `pre.h` (`STRICT`, windows,
   mmsystem) in scratch; rebuild memfile + wave + disclaimer + mcresfile objects
   against them; re-verify object-exactness unchanged. That converts C2 from a
   prediction into a proven, repeatable fix before any bigger pair is attempted.
2. **Next pair: dibpalette + wblitmask** — same domain (DIB handling), and it contains
   BOTH latent classes (token-identical G-types AND the CDib layout conflict), so it
   exercises the canonical-layout reconciliation methodology end to end. Alternative
   clean pair: disclaimer + mcresfile (shares G-types only).
3. Then a three-module link (add sioux, the CDialog chain) to bring the framework-root
   contract (CObject slot discipline) into the experiment.

## 6. Artifacts

- Scratch copies: `/tmp/opencode/colink/{memfile,wave}/` (src + compile.sh + members.json)
- Joint host + build script: `/tmp/opencode/colink/joint/{host.cpp,joint.sh,probe.sh}`
- Evidence (private+public, baseline/joint/probeB): `/tmp/opencode/colink/joint/*.json`
- Builds (scratch tags): `/mnt/c/Temp/openimp2/build/colink-{mf,wv}-a`, `colink-joint-{a,b}`, `colink-probe`
- Canonical modules, ledger, docs, shared tools: untouched. No git operations.

**Joint-link verdict: SUCCESS on the first attempt. Exactness survived intact. The
conflict surface lives in declarations shared across modules, not in the linker.**
