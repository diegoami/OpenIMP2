# tcommand.h rollout trial — three consumer modules (2027-01-01)

**Task:** the named integration-debt follow-up to co-link experiment 4 — adopt
`shared/tcommand.h` (the canonical TEvent+TCommand pair, target-proven four ways) into
three FULL-model consumer modules, one at a time, measuring each independently against
its stored canonical evidence. Zero-code-byte was the expected outcome per module.

**Discipline kept:** pinned target sha256 verified before every evidence run (4 runs):
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓. Snapshots of all
three canonical src dirs taken before any edit (md5 manifest:
`snapshots/MANIFEST.md5`; reverts are md5-verifiable from there). Scratch builds into
throwaway tags `tcr-*` only. Canonical `build-a/`/`build-b/` never used as scratch
targets (hunt_drift ran with tag `tcr-udip-drift`/`tcr-uamb-drift`). Stored evidence in
`.local/evidence/modules/` **NOT regenerated** — every verification measurement went to
temp (`{udip,mcc,uamb}-adopt-a.json` here) and was diffed with `evdiff.py`. Canonical
`members.json` untouched. tools/ untouched. No git operations.

**Protocol (per module):** (1) reproduction build of the UNMODIFIED snapshot into
`tcr-<pfx>-pre-a/b` (4 s apart, `/O2 /Ob2`) — compared to the canonical `build-a`
object to prove the trial's build protocol reproduces canonical bytes; (2) adoption on
the scratch copy, build `tcr-<pfx>-adopt-a/b`; (3) whole-object section diff pre vs
adopt; (4) full `module_evidence.py` measurement (`--pad 16`, target + members + object
+ linked build + map) to temp, `evdiff.py` against the stored evidence (per-row
`object.*` and `linked.*` content fields + all summary blocks must match; linked
address jitter reported as warning only); (5) only after a PASS: the same adoption
applied to the canonical src (md5-verified identical to the scratch-verified copy),
canonical `build-a`/`build-b` rebuilt with the module's own `build.sh /O2 /Ob2`, 4 s
apart, and the rebuilt object compared to the measurement-verified scratch object.

**Reproduction result (step 1):** udip pre-a == canonical build-a byte-for-byte
(0 differing bytes modulo timestamp); uamb 0; mcc 1 non-code byte only (the scratch
staging path string in the symbol table — the canonical build compiles straight from
the live src via `Z:\home\…`, the scratch copy cannot; no `__FILE__` use in the TU,
code 0). All three a/b pairs deterministic (0 differing bytes).

---

## 1. udiplomacymgr (`udip`, stored evidence 77/102) — ADOPTED, delta recorded

**Attempts: 2 (budget limit).**
- **Attempt 1 FAILED (compile):** `host.cpp(28): error C2440: cannot convert from
  'class TCommandHandler *' to 'class TEventHandler *' — Types pointed to are
  unrelated`. udip's world has NO TEventHandler class: its `TCommandHandler` is a
  standalone 1-slot stand-in (`{ virtual void PerformCommand(TCommand*); }`), so the
  canonical header's handler-typed +0x0c/+0x10 fields make `context_ = handler` an
  unrelated-pointer conversion. This is a NEW compile-level finding vs colink4 (whose
  four re-base modules all derived TCommandHandler from TEventHandler).
- **Attempt 2 (the fix):** ONE identity cast on the context_ store in host.cpp —
  `context_ = (TEventHandler *)handler;` — colink4's mcappui precedent
  ("one line re-spelled with identity casts — codegen-none"). Verified codegen-none
  here: `host.obj` pre vs adopt **0 differing bytes**; `host.exe` same size. The
  measured TU (UDiplomacyMgr.cpp) needed NO edit (it never names the TEvent/TCommand
  fields; `PostThyself` calls `ICommand(…)` out-of-line, the explicit
  `(TCommandHandler *)gGameApplication` cast already present).
- decls.h edit: the local TEvent+TCommand blocks (the same measured 0x18 model with
  `void* source_` / `TCommandHandler* context_`) → `#include "tcommand.h"`; the local
  `class TCommandHandler {…}` definition KEPT after the include.

**Deltas observed (pre-a vs adopt-a, whole object):**
- **2 code bytes differ, in ONE open member**: `?InitializeTables@TDiplomacyMgr@@QAEXXZ`
  (1088-B COMDAT, the only changed section; 257 sections in both, names and order
  equal, total object size 61333 both). Member-relative +0x60/+0x69: the two 16-bit
  loop-bound compares SWAPPED registers — pre `cmp bp,6 … cmp si,6`
  (`66 83 fd 06 … 66 83 fe 06`) vs adopt `cmp si,6 … cmp bp,6` (`66 83 fe 06 …
  66 83 fd 06`). Target bytes: `cmp bp,6 … cmp di,6` — the target matches NEITHER
  spelling (this member sits at 49/967 equal-unmasked, behind udip's recorded
  this-homing fixed-point wall, r18 note). This is the colink4 field-typing mechanism
  (§3 rule 2) acting in reverse on one udip member: the handler-typed spelling
  re-assigned two registers.
- Everything else identical: every other section byte-identical, no length change
  anywhere, no COMDAT order change, `_$E` labels identity (22 labels `_$E124…$E187`
  unchanged), `members.json` unchanged.

**Measurement (tcr-udip-adopt-a, evdiff vs stored `udip-a.json`):**
`CONTENT IDENTICAL (all 111 rows, summaries equal; 0 jitter warnings)`.
Object 77/102 exact_outside_relocations, 14719 compared, 6692 equal, raw_exact 13,
reloc 1753; linked 13/102, 501 B, 576 padded; gaps 11/11 exact, 2 layout; data 3/9 +
102 B, 196 reloc — all equal to stored. **The tripwire is intact**:
`?CreateObject@TNextDiplomationCommand` exact_outside_relocations TRUE (52/52
unmasked, 7 relocations). InitializeTables' own row is byte-identical
(49/967, exact False, 23 relocations) — the 2 swapped bytes are metrics-neutral (both
spellings wrong at both sites in the same positions).
Drift check (live adopted src vs pre-adoption build-a): `DRIFT (2 code bytes differ,
134 total)` — the 2 code bytes are the adoption delta itself; the 132 non-code bytes
are the frame-record variance hunt_drift's docstring describes.

**Verdict: ADOPTED under the task's gate** (77/102 holds; every one of the 111
rows' window metrics and all summaries byte-identical; no exact member touched; no
length change; tripwire intact). **Zero-code-byte did NOT hold verbatim**: 2 bytes in
one open, walled, non-exact member, metrics-neutral, recorded above. If the owner
prefers strict verbatim zero, the revert is one `cp -r` of
`snapshots/udiplomacymgr-pre/src` + rebuild (md5s in the manifest).

**Canonical state:** src adopted (post-adoption md5 manifest
`CANONICAL-POST.md5`; diff-verified identical to the scratch-verified copy);
`build-a`/`build-b` rebuilt from the adopted src (canon-a == the measured scratch
adopt-a object: **0 differing bytes**; canon a/b deterministic: 0). Stored evidence
left untouched (pre-adoption; valid for the state it measured).

## 2. mcappcommand (`mcc`, stored evidence 13/13 — the measured owner) — ADOPTED

**Attempts: 1 (clean).** decls.h: the local TEvent+TCommand blocks →
`#include "tcommand.h"` (the module IS the measured owner; its model is the canonical
one). command.cpp: the out-of-line empty dtor definition (`TCommand::~TCommand() {}`)
REMOVED — the canonical header spells the dtor inline-empty, the byte-required spelling
for the derived-command modules (colink4 §3, measured byte-neutral there, re-measured
here).

**Deltas observed (pre-a vs adopt-a, whole object):** same 41 sections, same sizes;
**every named symbol's section bytes byte-identical** (per-symbol diff: 0) and the
section-content multiset equal — but the **COMDAT emission order changed**: the dtor
pair `??_GTCommand` + `??1TCommand` now emits EARLIER (right after `?Dump@CObject`,
before `?GetRuntimeClass`/`??0TCommand`), where the out-of-line spelling emitted them
after. Internal static-init label `_$S123$S27127` → `_$S123$S27134`. `_$E` labels
identity (`_$E122…$E134`, 5 labels unchanged), `members.json` unchanged. host.obj grew
4132→5705 (+11 sections): the header's inline dtor instantiates `??1`/`??_G` COMDATs
in the host TU too, which the linker then discards as duplicates — host.exe size
identical (323072), host TU not measured either way.

**Measurement (tcr-mcc-adopt-a, evdiff vs stored `mcappcommand-a.json`):**
`CONTENT IDENTICAL (all 17 rows, summaries equal)` — object **13/13**, 198/198,
reloc 84; linked 2/13, 31 B, 48 padded; all equal to stored. The 4 jitter warnings are
the order swap seen in the linked image: `??0TCommand` 00401260→00401300, `??1TCommand`
004012c0→00401270, `??_GTCommand` 00401290→00401240, `?GetRuntimeClass` 00401240→
004012e0 — same bytes, new addresses.
Drift check (manual, canonical src vs pre-adoption build-a — mcc has no compile.sh, so
hunt_drift's exact logic was replicated with a throwaway tag; per-member by symbol):
code sections byte-identical per member; code content multiset equal; all non-.bss
sections multiset equal (the `.bss` "diff" is the ptr=0 slice artifact + one
uninitialized byte varying between runs — no file content).

**Verdict: ADOPTED.** Zero-code-byte per member VERBATIM; the recorded delta is the
COMDAT order of four members (mechanically caused by the required inline-empty dtor
spelling), which moves their linked addresses. The next udip-style lane or ledger fold
should expect exactly this remap-free but order-shifting signature when rolling
tcommand.h into a TU with an out-of-line TCommand dtor.

**Canonical state:** src adopted; `build-a`/`build-b` rebuilt (canon-a == the
canonical-path control build modulo timestamp + one uninitialized .bss byte; code
multiset == scratch adopt-a); canon a/b deterministic (0).

## 3. uambit (`uamb`, stored evidence 52/52) — ADOPTED, verbatim zero

**Attempts: 1 (clean).** decls.h: TEvent block and TCommand block →
`#include "tcommand.h"` + comments — the same placement colink4 verified in scratch
(this trial's scratch decls.h is token-identical to colink4's except comment wording,
diff-verified). No .cpp edit of any kind.

**Deltas observed:** pre-a vs adopt-a **0 differing bytes in the WHOLE object**
(modulo timestamp) — 157 sections, byte-for-byte. host.obj byte-identical. `_$E`
labels identity (18 labels `_$E132…$E183`), `members.json` unchanged. This module's
TCommandHandler IS TEventHandler-derived, so the canonical field types need no cast.

**Measurement (tcr-uamb-adopt-a, evdiff vs stored `uamb-a.json`):**
`CONTENT IDENTICAL (all 63 rows, summaries equal; 0 jitter warnings)` — not even a
linked-address jitter (the object is byte-identical, so the image resolves
identically). Object 52/52, 3037/3037, reloc 1176; linked 7/52, 34 B, 112 padded.
Drift check: `OK (code identical; 128 non-code bytes differ)` (frame-record variance).

**Verdict: ADOPTED. Zero-code-byte VERBATIM.**

**Canonical state:** src adopted; `build-a`/`build-b` rebuilt (canon-a == scratch
adopt-a: **0 differing bytes**); canon a/b deterministic (0).

---

## 4. The `_$E` remap record

**Identity for all three modules — NO remap needed or applied.** Object symbol tables
pre vs adopt: udip `_$E124/127/130/…/187` (22 labels, identical), uamb
`_$E132/135/…/183` (18, identical), mcc `_$E122/125/128/131/134` (5, identical).
colink4's +1 label shift is a cost of UPGRADING an empty 0x14 stand-in to the full
model (it adds a dynamic-init counter slot); these three modules already carried the
full 0x18 model, so the counter count is unchanged. members.json stayed untouched in
all three canonical dirs. The mcc case has a REMAPPED-LABEL-ADJACENT effect instead:
the internal `_$S123$S27xxx` static-init label renumbers, and the four TCommand
members' COMDAT order (hence linked addresses) changes — the signature a future
rollout into an out-of-line-dtor TU should expect.

## 5. Extrapolation for the remaining 29 stand-in consumers

Confirmed by this trial: the full-model→canonical swap is free for TUs whose
TCommandHandler derives from TEventHandler (uamb verbatim; mcc byte-free per member).
Two cost classes to budget for the 29 pointer-only stand-in modules:
1. **The `_$E` +1 remap** (colink4's known, data-only cost — a TEMP measurement
   members.json remap; canonical members.json stays until the next evidence fold).
2. **The udip class**: any consumer whose TCommandHandler is NOT TEventHandler-derived
   will not compile against the handler-typed fields until its host TU casts the
   context_ store (one identity cast, codegen-none, verified). Pointer-only consumers
   that never name the fields need nothing.

## 6. Hygiene

- Test suite: `python3 -m unittest discover -s tests` — **142 tests, all pass**
  (run once at the end; tools/ untouched).
- Stored evidence, members.json, ledger, docs, shared tools: untouched (git status
  shows only the pre-existing main-session modifications).
- Canonical srcs now carry `tcommand.h` (md5 `70a6b98b…`, identical across all three
  modules) + the adopted decls.h (+udip host.cpp cast, +mcc dtor removal).
  Post-adoption md5 manifest: `CANONICAL-POST.md5`.
- Scratch: `/tmp/opencode/tcommand-rollout/` (snapshots/, scratch srcs, build scripts,
  objdiff.py, evdiff.py, the three temp measurements + public summaries, this report).
  Throwaway build tags left in place: `tcr-{udip,mcc,uamb}-{pre,adopt,canon}-{a,b}`,
  `tcr-mcc-can`, `tcr-{udip,uamb}-drift` under `/mnt/c/Temp/openimp2/build/`.

## 7. Per-module verdict summary

| module | stored | measured after adoption | attempts | object delta vs pre | `_$E` remap | verdict |
|---|---|---|---|---|---|---|
| udiplomacymgr | 77/102 | **77/102**, all 111 rows + summaries identical | 2 | 2 bytes, one open walled member (register swap, metrics-neutral); tripwire intact | identity | **ADOPTED** (delta recorded) |
| mcappcommand | 13/13 | **13/13**, all 17 rows + summaries identical | 1 | 0 bytes per member; COMDAT order of 4 members swapped (linked addresses move) | identity | **ADOPTED** |
| uambit | 52/52 | **52/52**, all 63 rows + summaries identical, 0 jitter | 1 | **0 bytes whole object** | identity | **ADOPTED** |
