# Co-link experiment 2: the shared-header convention + dibpalette/wblitmask (2027-01-01)

**Question:** (1) can the C2 class (token-identical shared value types) be fixed once,
image-wide, with objects preserved? (2) can the C3 class (same name, different layout —
`CDib`) be reconciled end-to-end, and what exactly has to give?

**Pair for part 2:** `dibpalette` (16/16) + `wblitmask` (6/6) — exercises C2 **and** C3
in one joint image. Part 1 additionally re-based `memfile` (7/7), `disclaimer` (14/14),
`mcresfile` (14/14).

**Discipline:** canonical modules untouched (copies in scratch); all builds from scratch
copies with /O2 /Ob2; target sha256 verified before every evidence run:
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓ (re-checked 6×).
Object convention: `exact_outside_relocations` per member (these modules are object-verified;
their canonical evidence records linked-exact = 0 by design).

## 1. The convention (four scratch headers, /tmp/opencode/colink2/shared/)

| header | content | contract it fixes |
|---|---|---|
| `pre.h` | include-guard; STRICT **opt-in** via `OIMP2_IMAGE_STRICT`; documented C1 entry-point rule | C4: pre-header state fixed once; C1: one `main` per image |
| `gvalue_types.h` | `GPoint`/`GRect`/`GBytes`/`GFlag` — the ONE definition | C2 |
| `gvalue_globals.h` | the five image globals **file-local (`static`)**, one set per TU | C5-data (new class, see §3) |
| `cdib.h` | canonical `CDib : public CObject` + `GetPixelAddress` member | C3 |

Re-basing rule: each module's `decls.h` includes `pre.h` first (before any system/MFC
header), then `gvalue_types.h`/`gvalue_globals.h` at the position of its former private
G-block, and `cdib.h` at the position of its former private CDib block. `mcresfile`'s
include guard was renamed (`MEMFILE_DECLS_H` → `MCRESFILE_DECLS_H`): the former guard was
byte-identical to memfile's — in a joint TU the second decls.h would be silently
**skipped** by the shared guard (a C2-adjacent footgun the convention removes).

## 2. C2: token identity of the shared value types

Diffed the 20-line G-type block across the four modules (extracted at the correct line
offsets — disclaimer's block sits 2 lines lower because of its `<afxwin.h>` include):

| module | block md5 | verdict |
|---|---|---|
| memfile | `0a895a808a55935417e7ef31a6b04c4e` | identical |
| wblitmask | `0a895a808a55935417e7ef31a6b04c4e` | identical |
| disclaimer | `0a895a808a55935417e7ef31a6b04c4e` | identical |
| mcresfile | `0a895a808a55935417e7ef31a6b04c4e` | identical |

**No non-identical member exists** — all four copies are token-identical down to
whitespace (mcresfile's whole decls.h was even byte-identical to memfile's, comment and
guard included). `gvalue_types.h` is that block verbatim. Proof of the C2 fix: a host TU
including the four **original** decls.h fails with `C2011 'GPoint'/'GRect'/'GBytes'/
'GFlag' : type redefinition` ×8 (mcresfile's copy is silently swallowed by the shared
guard); the same TU with the four **re-based** decls.h compiles clean.

## 3. NEW conflict class discovered: C5-data (duplicate strong DATA globals)

Every one of the four G-modules **defines** `gPoint1/gPoint2/gRect1/gRect2/gFlag` in its
.cpp (not just the types). The naive four-module link fails:

```
WBlitMask.obj : error LNK2005: ?gPoint1@@3VGPoint@@A already defined in MemFile.obj
  (×5 symbols × 3 objects = 15 errors) → fatal error LNK1169
```

The inline ctors dedup silently (COMDAT); only the five data objects collide. Two
mechanisms were tried and **rejected by evidence** before the working fix (attempt log):

| attempt | mechanism | result |
|---|---|---|
| 1 | `__declspec(selectany)` on the definitions | `C2496: selectany can only be applied to statically initialized data items` — VC5 rejects dynamic-init selectany |
| 2 | template static members + explicit instantiation (C++17-inline-variable emulation) | compiles, **but VC5 emits no per-TU init thunks** — memfile regressed 7/7 → 2/2 (the `_$E` thunks are measured members!) |
| 3 | **file-local (`static`) definitions in `gvalue_globals.h`** | **works** — every module keeps its own measured thunks; internal symbols never collide |

Why file-local is the evidence-consistent reading: each module's measured window carries
its own five initializer thunks (`_$E2/_$E5/_$E8/_$E11/_$E14`, sizes 13/13/23/23/30), so
the target's original TUs each initialized their own objects; and no module function
reads any of the five (their only references are masked data relocations). One shared
strong definition contradicts the thunks' existence; file-local matches the evidence and
links. Semantics: four unreferenced zero-init sets ≡ one shared set (idempotent stores,
no readers).

**Measurement side-effect (documented, mechanical):** moving the definitions from .cpp
into a header shifted VC5's local `_$E` label counter by 2 **in disclaimer's TU only**
(`_$E119..131` → `_$E117..129`; the .text bytes are identical). The evidence tool
resolves object members by NAME (the `from` anchor applies to linked builds only), so
the re-based disclaimer measures with a remapped members file
(`colink2/disclaimer/members-loc.json`, anchors/sizes untouched — mechanical rename of
five labels). memfile/wblitmask/mcresfile needed no remap. *(Not a tool bug — the tool
behaves as designed; the remap is part of the convention's re-basing checklist.)*

## 4. C3: the CDib reconciliation — outcome

The two declarations and the target facts they encode:

| | wblitmask (raw stand-in) | dibpalette (CObject-rooted) |
|---|---|---|
| base | none | `: public CObject` |
| fields | `pad0[0xc]`, `base_`, `info_` (as `CDibInfo*`) | `palette_`, `bitmap_`, `bits_`, `info_` (`BITMAPINFOHEADER*`), 10 spares, `numColors_` |
| members | `GetPixelAddress(int,int)` | none |

Offset arithmetic proves they model the SAME bytes: `base_`@0x0c ≡ `bits_`@0x0c,
`info_`@0x10 ≡ `info_`@0x10; wblitmask's `CDibInfo{pad0[4];width;height;short pad2;ushort depth}`
is `BITMAPINFOHEADER`'s `biWidth`@4/`biHeight`@8/`biPlanes`@12/`biBitCount`@14 — identical
offsets and signedness for every field wblitmask reads. Provenance: the CObject-rooted
layout is proven by dibpalette's 16/16 window; the `GetPixelAddress` member (non-virtual
thiscall, `?GetPixelAddress@CDib@@QAEPAXHH@Z`) is proven by wblitmask's 6/6 call sites.

**Canonical `cdib.h`** = dibpalette's field list + the `GetPixelAddress` declaration +
`#include <windows.h>` (for `RGBQUAD`/`BITMAPINFOHEADER`) + a 4-byte `CObject` stand-in
(`virtual ~CObject();`) guarded by `#ifndef __AFXWIN_H__` for TUs without MFC.
Declaring `GetPixelAddress` in dibpalette's TU emits nothing (never called there);
constructing nothing means the stand-in emits nothing in wblitmask's TU.

**What had to give (complete list):**
1. wblitmask re-spells three field accesses (`depth`→`biBitCount`, plus `width`/`height`
   → `biWidth`/`biHeight`) and the local pointer type (`CDibInfo*` → `BITMAPINFOHEADER*`)
   — 18 tokens in its .cpp; `base_` was never referenced and disappears; its private
   `CDibInfo` struct is deleted. Codegen identical (same offsets, same signedness).
2. wblitmask's TU parses `windows.h` for the first time (macro state: `STRICT`,
   `min`/`max`, `TRUE`/`FALSE` — no identifier collisions in that TU) and gains the
   `CObject` stand-in. Measured: zero effect (see §6).
3. A mixed TU must include MFC headers **before** any cdib.h consumer. The flip probe
   fails LOUDLY, not silently: `fatal error C1189: WINDOWS.H already included. MFC apps
   must not #include <windows.h>` (afxv_w32.h) — the stand-in would also redefinition-hit
   `CObject` right after. Ordering violations are compile errors; no corruption risk.

**Nothing had to give on exactness** — see §6. C3 is RECONCILABLE; the "two load-bearing
layouts" fear from experiment 1 is resolved: the layouts were two partial models of one
target class, and the union of their proven parts is self-consistent.

## 5. Joint links

| image | objects | link | run |
|---|---|---|---|
| `colink2-j1` (4 G-modules) | MemFile, WBlitMask, DisclaimerDialog, McResFile + one host (C1) | exit 0, **zero conflicts**; 15 member symbols in map | image loads; host main is trivial — process SIGKILLed under Wine (footnote: half-image, MFC pieces without the app framework; not a link or exactness issue) |
| `colink2-j2` (the C3 pair) | DibPalette, WBlitMask + one host (MFC-first include order) | exit 0, **zero conflicts** — the canonical CDib serves both TUs | **runs: exit=132 = 0x84**, exactly the designed value: `BlitMask::Fill` wrote `0x42` twice through the linked chain (`pix->dib_->info_` offsets + host-defined `GetPixelAddress`), the five CDibPalette calls returned 0 (`Create` with `numColors_==0`, `GetNumColors` with `m_hObject==0`, `SelectThyself(HDC 0)`, `Load(HMMIO 0)`, `Save(HMMIO 0)`) |

The J2 host also demonstrated real cross-module resolution (memfile-style):
`WBlitMask.obj`'s `Fill` calls `?GetPixelAddress@CDib@@QAEPAXHH@Z`, defined in the host
as the stand-in for its real (other-module) owner, and resolves at the linked address.

## 6. Exactness survival (the proof standard)

Baseline sanity first: all five scratch baseline objects are **byte-identical to the
canonical `build-a` objects modulo the COFF timestamp**; their evidence reproduces the
canonical numbers exactly. All evidence runs re-verified the target hash first.

| module | canonical | re-based verdict | object classification |
|---|---|---|---|
| memfile | 7/7 (290/290) | **7/7 (290/290)** | .text diffs **0**; non-code 6 bytes = COFF strtab `$S` inline-instance labels shifted by a constant (+2) |
| wblitmask (part 1) | 6/6 (603/603) | **6/6 (603/603)** | .text diffs **0**; non-code 6 bytes, same `$S` label shift |
| disclaimer | 14/14 (211/211) | **14/14 (211/211)** | .text diffs **0**; non-code 17 bytes, `$S`/`$L` label shifts |
| mcresfile | 14/14 (421/421) | **14/14 (421/421)** | .text diffs **0**; non-code 12 bytes, `$S`/`$L` label shifts |
| wblitmask (part 2, cdib) | 6/6 (603/603) | **6/6 (603/603)** | .text bytes 704→704, diffs **0**; 474 non-code bytes (CObject-rooted symbol bookkeeping, `CDibInfo` gone) |
| dibpalette (part 2, cdib) | 16/16 (2150/2150) | **16/16 (2150/2150)** | .text bytes 3040→3040, diffs **0**; 223 non-code bytes (new `GetPixelAddress` declaration bookkeeping) |

Honest note on the proof standard: the re-based objects are **not** byte-identical
modulo the timestamp alone — including a header shifts VC5's internal `$S`/`$L` label
strings in the COFF string table (constant renumbering, symbol records unchanged). They
ARE code-identical (zero `.text` differences in every comparison) and every member stays
`exact_outside_relocations` with identical byte counts — the project's documented PASS
("code identical; N non-code bytes differ IS A PASS"). The objects linked into J1/J2 are
hash-identical to the measured module objects, so the verdicts apply verbatim to the
linked images.

## 7. C4 probe: is the image-wide STRICT pick safe?

VC5 SP3's windows.h/afxwin.h never define STRICT themselves (grep-verified); the corpus
was built mixed (wave defines it; disclaimer/dibpalette never saw it). Rebuilt
disclaimer (re-based) and wblitmask (cdib variant) with `/DSTRICT`:

| module | object vs non-STRICT build |
|---|---|
| disclaimer | **IDENTICAL modulo timestamp** |
| wblitmask (cdib) | **IDENTICAL modulo timestamp** |

STRICT is byte-neutral for both — no prototype they use changes. `pre.h` therefore ships
with STRICT opt-in (`OIMP2_IMAGE_STRICT`) rather than always-on until the full set is
probed, and wave's explicit `#define STRICT` stays compatible (guard-idempotent). The
image-wide pick is now DEMONSTRATED safe on the sampled modules instead of assumed.

## 8. Extrapolation update (~70 modules)

- **C2 is a solved, repeatable fix**: one shared header per token-identical type family;
  the four G-types collapse into `gvalue_types.h`; cost = 6–17 strtab label bytes per
  module, zero code impact. Covers every module sampled (4/4 were identical).
- **C3 is reconcilable in the hardest sampled case**: canonical proven layout + per-TU
  re-spelling; zero .text impact in both directions. The CDib pair was the sampled worst
  case (raw stand-in vs full MFC-rooted model) — reconciled with NO exactness loss.
- **C5-data is the one genuinely new linker class**: duplicate strong data globals across
  modules. Expect one instance per shared-global family (the five G-globals are the
  proven one). Fix: file-local per TU; mechanical; requires the members-label remap on
  modules whose `_$E` numbering shifts (check after re-basing; disclaimer was the only
  one of four).
- **C1** (one entry point) and the **MFC-before-cdib ordering contract** (violations are
  loud C1189/C2011) are the two structural rules an app-level host must enforce.
- **C4**: STRICT proven byte-neutral on the new sample; opt-in until the full set is
  probed.
- Linker-level conflicts beyond C5-data: still zero observed across both experiments
  (member helpers are file-static or uniquely mangled; ctors dedup as COMDAT).
- **Convention coverage:** proven end-to-end on 6 complete modules (memfile, wave from
  experiment 1, wblitmask, disclaimer, mcresfile, dibpalette = 59/59 exact members
  across the five measured here + wave's 12/12). The remaining unknown for the full
  image is the framework-root discipline (CObject slot calibration families, dialog
  chains) — explicitly out of this experiment's scope; the census's 5–15-name prediction
  stands but every class seen so far now has a proven, mechanical fix path.

## 9. Attempt log (fix budget: 4; used 3)

1. `selectany` on the five globals → `C2496` (VC5 refuses dynamic-init selectany). Recorded.
2. template-static members + explicit instantiation → compiles, kills the measured `_$E`
   thunks (memfile 7/7→2/2). REVERTED.
3. file-local (`static`) globals → all four modules N/N; J1 links clean. ADOPTED.
4. (unused)

## 10. Artifacts

- Convention: `/tmp/opencode/colink2/shared/{pre.h,gvalue_types.h,gvalue_globals.h,cdib.h}`
- Scratch copies (re-based): `/tmp/opencode/colink2/{memfile,wblitmask,disclaimer,mcresfile,dibpalette}/`
- Joint staging + hosts: `/tmp/opencode/colink2/joint/{orig,reb,j2,j2flip}/`, `joint_compile.sh`, `joint_link.sh`
- Evidence (private+public per stage): `/tmp/opencode/colink2/joint/evidence/*.json`
- Builds (scratch tags, never canonical `-a`/`-b`): `/mnt/c/Temp/openimp2/build/colink2-*-{base,reb,tpl,loc,cdib,strict,j1,j2}`
- Canonical modules, ledger, docs, shared tools: untouched. No git operations.
- `disclaimer/members-loc.json` — the documented label remap (scratch measurement copy).
