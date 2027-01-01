# Co-link experiment 3: the framework-root calibration test (2027-01-01)

**Question:** (1) can modules from BOTH TObject calibration families ("+5 own
virtuals": umission, mcappcommand; "+6": ~30 other modules) co-exist in one image,
and what exactly conflicts? (2) does the experiment-2 shared-header convention
(pre.h / gvalue_types.h / cdib.h) scale to the framework roots, or do they need
per-family variants? (3) does exactness survive the joint build?

**Trio:** `sioux` (5/5, MFC CDialog chain, NO TObject stand-in — calibration-neutral) +
`mcappcommand` (13/13, the "+5" family, and the only module that MEASURES members on
TCommand/TEvent) + `wmovie` (16/16, the "+6" family — also carries the G-types and its
own CDib/CDibPalette block, so it exercises every prior conflict class plus the
calibration split in one module).

**Discipline:** canonical modules untouched (scratch copies under
/tmp/opencode/colink3/); all builds from scratch with /O2 /Ob2; scratch build tags
`colink3-*` only; target sha256 verified before every evidence run (6 runs):
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓.
Object convention: `exact_outside_relocations` per member (all three modules are
object-verified; canonical linked-exact = 0 by design).

## 1. The census, sharpened (what the families actually are)

| datum | value |
|---|---|
| decls.h annotating the game root "MFC CObject + 5 virtuals" | 2 (umission, mcappcommand) |
| annotating "+6" | 30 of 32 root-carrying decls.h (the scan's "25" counted non-fork lineage; forks like wmovie's MCAPPUI-inherited decls are counted separately there) |
| `ResignTarget` return type | **28 modules `char` vs 2 `void`** — the same two "+5" modules dissent on a SIGNATURE, not just a comment (NEW census datum) |
| wmovie's decls.h include guard | `MCAPPUI_DECLS_H` — a fork artifact that silently collides with the mcappui module (the experiment-2 guard lesson, second instance) |

**The decisive measurement — what the two families actually compile to.** The real
MFC `CObject` (vc5sp3/MFC/INCLUDE/AFX.H) has **5 vtable slots**: GetRuntimeClass 0,
~CObject 1, Serialize 2, AssertValid 3, Dump 4. Dumping the linked vtables from the
two families' objects (vtdump.py):

```
mcappcommand ??_7TCommand@@6B@  ("+5" family)      wmovie ??_7TMovieView@@6B@  ("+6" family)
 0 GetRuntimeClass@TCommand                         0 GetRuntimeClass@TMovieView
 1 ??_ETCommand                                     1 ??_ETMovieView
 2 Serialize@TObject                                2 Serialize@TObject
 3 AssertValid@CObject                              3 AssertValid@CObject
 4 Dump@CObject                                     4 Dump@CObject
 5 WriteTo@TObject        ┐                         5 WriteTo@TObject       ┐
 6 ReadFrom@TObject       │ identical               6 ReadFrom@TObject      │ identical
 7 Free@TCommand/Control  │ prefix                  7 Free@TControl         │ prefix
 8 Clone@TObject/TPicture │                         8 Clone@TPicture        │
 9 ShallowClone@TObject   ┘                         9 ShallowClone@TObject  ┘
10 Process@TCommand                                  10 IsEnabled@TEventHandler
11 DoIt@TCommand                                     ...
```

**The two complete representatives share a byte-identical TObject prefix (slots
0..9; own virtuals at Serialize 2, WriteTo 5, ReadFrom 6, Free 7, Clone 8,
ShallowClone 9; framework virtuals from 10).** The "+5 vs +6" split is a
COMMENT-LEVEL annotation split, not a binary-layout split. The one true layout
outlier is **umission**: its TObject omits ShallowClone (9 entries → its own
classes shift down one slot), and the module is open (106/108) — its slot
annotations are mid-calibration, consistent with the scan's "module-local, never
cross-port" rule.

## 2. Conflict catalogs

### 2a. Compile level — naive joint TU including all three decls.h verbatim

Either include order: **9 × C2011 type redefinitions** (symmetric flip verified):

| name | class | detail |
|---|---|---|
| `TObject` | framework-root duplicate (FS-root) | layout-equal (see §1), token-different (dtor/copy-ctor present in wmv, absent in mcc; DECLARE_SERIAL vs DECLARE_DYNCREATE) |
| `TEventHandler` | layout-equal, token-different | wmv adds Free/Clone overrides (fills the same slots — no slot change) + non-virtuals; **plus the `ResignTarget` signature split (mcc `void`, wmv `char`)** |
| `TEvent` | same size (0x14), different spellings | fields `identifier_/eventNumber_/source_/context_` (mcc, with zeroing inline ctor) vs `spare04_/code_/sender_/handler_` (wmv); offset-compatible |
| `TCommand` | **C3-hard: different size** | mcc's full measured class (0x18, 12-slot vtable) vs wmv's empty pointer-only stand-in (`class TCommand : public TEvent {};`, 0x14) |
| `TApplication` | C3: different models | mcc: `TCommandHandler`-derived, empty; wmv: `TEventHandler`-derived with 6 virtuals at 38..43 |
| `GPoint/GRect/GBytes/GFlag` | C2 (token-identical) | md5 `b042172d…` — the experiment-2 identity extends to a THIRD spelling source (mcc, wmv) |

Not colliding: `TStream` (mcc forward-declares it; wmv defines it fully — the
forward-then-define pattern that also reconciles `TCommand` for pointer-only
consumers), `TBehavior`/`TToolboxEvent` (forward in mcc, full in wmv), `TCommandHandler`
(wmv never declares it), sioux's names (unique).

### 2b. Link level — naive 6-object link (3 module objects + 3 private hosts)

`LNK1169` + **13 × LNK2005**, cleanly split:

| class | count | symbols | whose content |
|---|---|---|---|
| C1 (entry point + private-host scaffolding) | 8 | `_main` (×3-way) + the 5 TObject stubs (`Serialize/WriteTo/ReadFrom/Free→Clone/ShallowClone`… each host defines its own set) | host scaffolding only — never module content |
| **C5-data** | 5 | `gPoint1 gPoint2 gRect1 gRect2 gFlag` | **MODULE CONTENT**: both command.obj and WMovie.obj define them strongly |

Silently deduped (pick-any COMDAT, NO diagnostic): `?AssertValid@CObject`,
`?Dump@CObject` (and in the naive build `CObject::Serialize` + `??_7CObject@@6B@`).
Content equality verified byte-level on the re-based objects (both `c3`/`c2 04 00`
+ identical padding) — **the silent pick-any dedup is provably harmless** for these.
Per-class vtables (`??_7TCommand`, `??_7TMovieView`) and runtime records
(`classTCommand`, `classTMovieView`, `classTPicture`…) are unique per class — never
collide. **No ??_7TObject@@6B@ is emitted by ANY module TU** — the root's vtable is
host-side only, which is why the two families' root layouts never even meet the linker.

### 2c. NEW micro-class discovered: cv-flavored runtime records

`DECLARE_DYNCREATE(T)` declares `static const CRuntimeClass class##T;` while
`DECLARE_SERIAL(T)` (via `_DECLARE_DYNAMIC`) declares it **non-const** — different
mangled names (`…2UCRuntimeClass@@B` vs unqualified). command.obj (DYNCREATE
TEvent) references `?classTEvent@TEvent@@2UCRuntimeClass@@B`; a SERIAL-family TU
referencing TEvent would want the non-const record. These are not collisions — the
image may need BOTH records of the same class, or the owner module re-measured
after a macro-flavor switch. Observed as the sole unresolved symbol in the first
cured-link attempt.

## 3. The convention (fix attempt 2): one new header, re-basing rule holds

New in `/tmp/opencode/colink3/shared/` (colink2's four headers + one):

| header | content | contract |
|---|---|---|
| **`tobject.h`** (NEW) | the canonical TObject, **+6 IMPLEMENT_SERIAL spelling** (member-list superset of "+5"), with the slot-map provenance documented in the header | FS-root: ONE root for both families |
| `gvalue_types.h` / `gvalue_globals.h` | as experiment 2 (file-local statics) | C2 + C5-data |
| `cdib.h` | as experiment 2 **+ a new extension hook `OIMP2_CDIB_EXTRA_METHODS`** — wmovie is the first consumer with its own proven methods (`Draw`, `CopyPixels`) declared on the canonical field list | C3 |
| `pre.h` | as experiment 2 | C4, C1 |

Re-basing applied (scratch copies only):
- **mcappcommand** (the "+5" module): private TObject block → `#include "tobject.h"`;
  private G-block → `#include "gvalue_types.h"`; the five .cpp globals →
  `#include "gvalue_globals.h"` (the proven C5-data file-local fix).
- **wmovie**: TObject → `tobject.h` (its spelling WAS the canonical one — verbatim
  token-equal); G-block → `gvalue_types.h`; .cpp globals → `gvalue_globals.h`;
  CDib block → `cdib.h` + the method hook; guard `MCAPPUI_DECLS_H` →
  **`WMOVIE_DECLS_H`** (fork-artifact collision removed).
- **sioux**: `#include "pre.h"` first; nothing else (no TObject, no G-types).

**Result: all three compile clean and measure N/N with byte counts identical to the
canonical stored evidence** (see §5). Code sections identical everywhere except the
documented, evidence-neutral G-thunk container shuffle: in mcc/wmv the five
initializers moved .text(16 B)↔.bss(56 B) between section containers (same thunk
bytes; the evidence resolves members by name and passed unchanged — **no
members.json remap needed this time**), plus sioux's 2-byte .bss tail artifact.

**Verdict on per-family variants: NOT NEEDED for the root.** The +5-family module
adopted the canonical +6 spelling with zero codegen impact — the extra inline-empty
ctor/copy/dtor declarations are parse-only for a TU that never copies a TObject,
and the DYNCREATE→SERIAL switch on TObject changes no module-referenced symbol
(classTObject is host-side). The command-family stand-ins are the next layer, not a
per-family variant: they need their own canonical header (see §6).

## 4. The cured joint image (fix attempt 3)

One merged host TU (link scaffolding, "never compared"):
- declaration world = wmovie's re-based decls (the superset), **patched with
  mcc's canonical TCommand/TCommandHandler** (the measured owner's model replaces
  wmv's empty stand-in — pointer-only consumers are unaffected; wmv's TU is a
  separate compilation and keeps its own decls);
- scaffolding: wmovie's ~130 stand-in stubs + the runtime-record chain
  (classTObject/classTEventHandler/classTView/classTControl/classTPicture…) wmovie's
  host already defines, + mcc's `gApplication`, `TCommand::DoIt`, and the
  **const** `classTEvent` (§2c); + sioux's CSiouxDialog ctor/AddString;
- one `main`: Sioux/fSioux + the full TCommand path
  (CreateObject→ctor→ICommand→Process→GetRuntimeClass()->m_nObjectSize→Free).

| stage | result |
|---|---|
| link (Sioux.obj command.obj WMovie.obj probe.obj + nafxcw/winmm/user32) | **exit 0, zero conflicts, zero warnings** |
| map | all three modules' members present from their own objects; the five G-globals gone from the symbol surface (file-local) |
| **run under Wine** | **exit = 24 — exactly the designed value** (`sizeof(TCommand)` = 0x18 read through the linked chain) — first image to execute both calibration families |

## 5. Exactness survival (the proof standard)

Baseline sanity: scratch baseline objects are code-identical to canonical
`build-a` objects (sioux/wmovie byte-identical modulo COFF timestamp; mcc's 36-byte
whole-file delta = the embedded compiland path string — non-code; evidence
reproduces canonical numbers exactly). All evidence runs re-verified the target
hash first (6×).

| module | canonical | re-based verdict | joint-linked verdict |
|---|---|---|---|
| sioux | 5/5 (143/143) | **5/5 (143/143)** | **5/5 (143/143)** |
| wmovie | 16/16 (753/753) | **16/16 (753/753)** | **16/16 (753/753)** |
| mcappcommand | 13/13 (198/198) | **13/13 (198/198)** | **13/13 (198/198)** |

34/34 members `exact_outside_relocations` in the joint image, byte counts identical
to the stored canonical evidence. **Exactness survival: YES — including the +5-family
module rebuilt against the canonical +6 root.**

## 6. The calibration-family verdict + what remains unknown

**Verdict: one image CAN hold both families, and the cost is zero code bytes.**
Demonstrated end-to-end (link + run + N/N). The mechanism is NOT
namespaces/renames — mangled names are the cross-module contract (stubs, vtable
content and runtime records are keyed by them; renaming stand-ins breaks every
cross-module reference). The working mechanism is:

1. **one canonical root header** (`tobject.h`) — possible because the families'
   compiled layouts are IDENTICAL (the split was comments, not bytes);
2. **file-local data globals** (C5-data, experiment 2's fix);
3. **unique include guards** (wmv's fork artifact was live);
4. **one host TU** with the union scaffolding; host-private declarations may model
   per-need variants (inert at link level as long as nothing emits their
   vtables/objects).

**Reconciliation debt before a full-image attempt** (updated extrapolation):

1. **The command-family canonical header** (`TEventHandler/TEvent/TCommand/
   TCommandHandler/TApplication` + the remaining stand-in names): 4 names still
   collide in a joint TU. Policy proven here: the module that MEASURES members on
   a class owns its canonical model (mcc owns TCommand/TEvent/TCommandHandler);
   pointer-only consumers adopt it (wmv's TU never touches TCommand — verified);
   contested signatures go to the corpus majority (`ResignTarget`: `char`, 28 vs 2)
   with the dissenting modules re-measured. `TEventHandler` is measured by nobody
   in this trio — its canonical = the union spelling, to be proven by measurement.
2. **umission's 9-entry TObject** (missing ShallowClone): must be re-derived to the
   10-entry truth before it shares an image with the canonical root; the module is
   open (106/108), so its next rounds absorb this. Slot annotations are module-local
   comments, NOT ground truth — umission's `TStream` annotation (Read at 15) does
   not even match its own declared layout.
3. **usoundplayer's dtor-first local CObject** (scan Part F, complete 16/16): a
   1-slot-shift family of its own; annotate, re-derive before it joins an image.
4. **The scaffolding scale problem**: wmovie's host needed ~130 stub definitions; a
   ~70-module image needs the per-module undefined-external census unioned and
   de-duplicated per name (objsyms.py-style tooling, mechanical but voluminous).
5. **Runtime-record models**: hosts model CRuntimeClass contents differently
   (mcc: schema 0xFFFF, no base; wmv: chains to classCObject; the +6 comment says
   the target's TObject record carries schema 1 + registration object + extractor).
   Host-side and unmeasured today — but a full image must carry ONE target-proven
   record per class, in BOTH cv-flavors where both macro flavors reference it (§2c).
6. **Data globals beyond the G-family**: the census of other shared data globals is
   open; only the G-five were sampled (twice now, both cured the same way).
7. **C4 (STRICT)**: unchanged — opt-in; the trio ran STRICT-less; nothing new.
8. **C1/MFC-first ordering**: held automatically (all three include afxwin.h first).

**Extrapolation in one line:** the framework-root layer is SOLVED and demonstrated;
the remaining unknowns are one canonical header for the command family (same
methodology, expected zero byte cost), two per-module re-derivations (umission,
usoundplayer), and the voluminous-but-mechanical scaffolding union — the bottleneck
stays evidence reconciliation, not linking.

## 7. Attempt log (fix budget: 4; used 3)

1. **Naive diagnosis** (not a fix): joint TU → 9 × C2011 (catalog §2a); naive
   6-object link → LNK1169 + 13 × LNK2005 (catalog §2b). Recorded.
2. **Convention re-base** (tobject.h + gvalue_types/globals + cdib hook + guards +
   pre.h): all three modules N/N, byte counts unchanged, code identical. ADOPTED.
3. **Merged-host joint image v2**: two sub-iterations on host mechanics
   (classTObject const-modifier under SERIAL — dropped in favor of wmv's existing
   runtime-record chain; classTEvent const-flavor unresolved — added the const
   record; TCommand spliced to mcc's canonical model): links clean, runs exit=24,
   all joint-linked objects N/N. ADOPTED.
4. (unused)

## 8. Artifacts

- Convention: `/tmp/opencode/colink3/shared/{pre.h,tobject.h,gvalue_types.h,gvalue_globals.h,cdib.h}`
- Scratch copies (re-based + `src.orig` snapshots): `/tmp/opencode/colink3/{sioux,mcappcommand,wmovie}/`
- Joint staging + merged host: `/mnt/c/Temp/openimp2/src-d/colink3joint/{host_joint.cpp,wmv_decls_host.h,sioux_decls.h}`
- Builds (scratch tags, never canonical `-a`/`-b`): `/mnt/c/Temp/openimp2/build/colink3-{six,wmv,mcc}-{a,reb}`, `colink3-joint-{naive,flip,link,v2}`, `colink3-host-{six,wmv,mcc}`
- Evidence (per stage): `/tmp/opencode/colink3/evidence/*.json` (+ `objsyms.json`)
- Tooling written for this experiment: `vtdump.py` (COFF vtable/reloc dump), `objsyms.py` (defined/undefined inventory), `secdiff.py` (per-section diff)
- Canonical modules, ledger, docs, shared tools: untouched. No git operations.
