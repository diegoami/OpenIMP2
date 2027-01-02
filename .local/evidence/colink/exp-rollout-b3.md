# tcommand.h canonical rollout — batch 3 (2027-01-02)

**Task:** complete the canonical adoption of `tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`,
sha256 `318957e41df2a48c533b6441949eb5c5eb3b1a603236a06fcd70eec745645eee`) for the three
staged modules (`mcwindow`, `ubehaviorclasses`, `ugamewindow`) and adopt 1–3 additional
standalone `TCommand` stand-in consumers under the exact same zero-regression gate.

**Outcome:** **6 modules canonically adopted** (all 3 staged modules + 3 additional standalone
consumers: `udisplaymgr`, `wmovie`, `umapdlog`), **1 candidate rejected & cleanly restored**
(`ucityviews`, see §3). Total modules carrying canonical `tcommand.h`: **13** (7 prior +
6 adopted here), all verified md5 `70a6b98ba625ea89085ca06434ed8507`. Remaining stand-in
consumers across `.local/m5/modules/*/src/decls.h`: **21** (down from 24).

**Hygiene & verification discipline:**
- Pinned target `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe`
  verified before every measurement pass: sha256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓.
- Pre-adoption snapshots taken under `/tmp/opencode/tcommand-b3/snap-<mod>-pre/` (md5
  manifest `/tmp/opencode/tcommand-b3/snapshots.md5`) before any edit.
- Every build ran canonical `/O2 /Ob2`, 4 s apart (`build-a`, `build-b`), isolated per-module
  staging (`D:\Epsilon\`, `D:\ub\`, `D:\ugw\`, `D:\udm\`, `D:\wmv\`, `D:\ucv\`, `D:\umdl\`),
  with source SHA-256 verified identical before and after every build.
- Canonical `build-{a,b}/`, `.local/evidence/modules/<pfx>-{a,b}.json` (+ `-public.json`,
  `reports-<pfx>-{a,b}/`, `input_audit_<pfx>_{private,public}.json` or module's exact naming
  convention), and module `RESULT.md` updated **only** after passing zero-regression checks.
- No git commands, no edits to `SESSION.md`, `docs/`, ledger scripts, or `tools/`.

---

## 1. Summary table (6 adopted modules)

| module (`pfx`) | object exact / total (unmasked B) | linked exact / total (B; padded B) | gaps exact / cmp (B; ldiff) | data exact-out / total (B; raw) | `_$E` remap | A==B | drift ×2 | verdict |
|---|---|---|---|---|---|---|---|---|
| `mcwindow` (`mcwindow`) | 32/32 → **32/32** (1874/1874 → **1874/1874**) | 1/32 → **1/32** (3 B; 16 B pad) | 1/1 → **1/1** (16 B; 0) | 5/7 → **5/7** (360/360; 3) | +1 (10 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `ubehaviorclasses` (`ubehaviorclasses`) | 20/20 → **20/20** (981/981 → **981/981**) | 0/20 → **0/20** (0 B; 0 B) | 0/0 → **0/0** (0 B; 0) | 6/9 → **6/9** (94/94; 3) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `ugamewindow` (`ugamewindow`) | 37/37 → **37/37** (1807/1807 → **1807/1807**) | 4/37 → **4/37** (56 B; 112 B pad) | 4/4 → **4/4** (64 B; 0) | 5/7 → **5/7** (80/80; 3) | +1 (10 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `udisplaymgr` (`udm`) | 38/38 → **38/38** (1782/1782 → **1782/1782**) | 2/38 → **2/38** (4 B; 32 B pad) | 2/2 → **2/2** (32 B; 0) | 10/13 → **10/13** (152/152; 7) | +1 (7 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `wmovie` (`wmovie`) | 16/16 → **16/16** (753/753 → **753/753**) | 1/16 → **1/16** (3 B; 16 B pad) | 1/1 → **1/1** (16 B; 0) | 2/3 → **2/3** (23/23; 1) | +1 (5 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `umapdlog` (`umdl`) | 47/51 → **47/51** (8821/9064 → **8821/9064**) | 3/51 → **3/51** (51 B; 80 B pad) | 2/2 → **2/2** (32 B; 1) | 9/12 → **9/12** (106/106; 6) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `ucityviews` (`ucityviews`) | 13/14 (2534/2688) → 13/14 (2203/2688) **[−331 B]** | 0/14 (0 B) | 0/0 | 4/6 (57/57; 2) | none | — | restored OK ×2 | **SKIPPED / RESTORED** |

Every adopted module preserved:
1. **OBJECT TOTAL** (`bytes_equal` / `bytes_compared` / `relocation_bytes`): unchanged (0 delta).
2. **EXACT-MEMBER COUNT** (`object.exact_outside_relocations`, `linked.exact`, `linked.exact_with_padding`): unchanged (0 delta).
3. **Every member's own window** (`equal_unmasked_bytes`, `first_difference`, `differing_bytes`, and `built_stripped` vs `target_stripped` — 0 length changes across all code members).

---

## 2. Per-module details (adopted)

### 2.1 `mcwindow` (staged #1 — `McWindow.obj`, `pfx=mcwindow`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  local host-link stand-in `void TEvent::Process() {}` in `src/host.cpp`. `src/mcwindow.cpp`
  untouched.
- **`_$E` remap:** regenerated `members.json` via `members.py`: all 10 `_$E` rows shifted +1
  (`_$E195→196`, `198→199`, `201→202`, `204→205`, `207→208`, `210→211`, `213→214`, `216→217`,
  `219→220`, `221→222`).
- **Three numbers (before → after):**
  - Object: **32/32** → **32/32** (`1874/1874` B → **`1874/1874` B**, raw exact `1`, reloc `612` B).
  - Linked: **1/32** → **1/32** (`3` B, padded `1/32` `16` B).
  - Data / gaps: **5/7** exact-out (`360/360` B, `3` raw, `268` reloc B), gaps **1/1** (`16` B, `0` layout diffs).
  - Code-level object verification: all 47 code functions in `McWindow.obj` are byte-for-byte
    identical to pre-adoption (`tcb2-mcwindow-pre-a/McWindow.obj`) modulo the 10 `_$E` +1 renames
    and internal `$L*`/`$T*`/`$S*` numbering.
  - Length check: 0 members changed length (`built_stripped == target_stripped` unchanged on all rows).
- **A==B:** `objdiff.py` **0 differing bytes** modulo COFF timestamp (117/117 sections identical);
  `evdiff.py` fresh-a vs fresh-b: `CONTENT IDENTICAL (all 39 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`mcwindow-{a,b}-public.json`):**
  - `identity.module`: `5eea259182093819eebb37a8745a3f8741ec77ffef974236a16b676fb2c26a98` (unchanged)
  - `build-a`: object `09b88c6c535b36aa6ad2fa68a943585fb7e02363209800dfaf66a3c4444c055e`, exe `90106d98e128dcb1ca4b985bed5ccbf10d1e2b4d177ac0d93ee4eac716280973`
  - `build-b`: object `509270285fdeca84a11995c4ad115ab0e2d578f3e73e6edf931e7e7eeca713b5`, exe `34512f852bdd75b3a3a3f787a09cfafabf8a46ea25d2325fae93451d0f4281e8`
- **Input audit:** clean (`source_files=4`, `source_lines=2672`, 0 binary inputs, 0 byte/hex/number
  arrays, 0 inline asm, 0 reference sequences/bytes; 14/15 strings in reference — the single new
  non-reference literal is `#include "tcommand.h"` in `decls.h`). Regenerated
  `mcwindow-input_audit_{private,public}.json`.
- **Drift ×2:** `mcwindow McWindow.obj OK` ×2 (`tcb3-mcw-drift{1,2}` and final `tcb3-final{1,2}-mcwindow`).

### 2.2 `ubehaviorclasses` (staged #2 — `UBehaviorClasses.obj`, `pfx=ubehaviorclasses`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; re-spelled
  `THotspotBehavior::DoSetCursor` in `src/UBehaviorClasses.cpp` to canonical `TEvent` field
  names (`eventNumber_`, `identifier_`, `source_`, `context_`, identical offsets — no cast needed
  since `TView : public TEventHandler`); added `void TEvent::Process() {}` to `src/host.cpp`.
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- **Three numbers (before → after):**
  - Object: **20/20** → **20/20** (`981/981` B → **`981/981` B**, raw exact `0`, reloc `320` B).
  - Linked: **0/20** → **0/20** (`0` B, padded `0/20` `0` B).
  - Data / gaps: **6/9** exact-out (`94/94` B, `3` raw, `216` reloc B), gaps **0/0**.
  - Code-level object verification: all 29 code functions in `UBehaviorClasses.obj` have
    byte-for-byte identical code bytes and identical real relocation targets vs pre-adoption
    (`tcb2-ubehaviorclasses-pre-a/UBehaviorClasses.obj`), differing only in internal `$L*`
    label numbering (+23 from `TEvent::Process()`).
  - Note on host-linked non-exact rows: adding `TEvent::Process()` shifted `.rdata` vtables
    by +8 B in `host.exe` (`??_7TInfoBarBehavior` `0043f0d0→0043f0d8`, `??_7TDropShadowTextBehavior`
    `0043f120→0043f128`), causing expected ±1-byte host-relocation pointer-byte coincidences in
    3 non-exact dtors and 3 pointer-masked vtables. Every `object.*` metric, every summary block,
    and every `target_length`/`target_stripped`/`built_stripped` is identical.
- **A==B:** `objdiff.py` **0 differing bytes** modulo COFF timestamp; `evdiff.py` fresh-a vs
  fresh-b: `CONTENT IDENTICAL (all 29 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`ubehaviorclasses-{a,b}-public.json`):**
  - `identity.module`: `df24fa5870471fa08d1bd316a8979d2c5a251e40596b2ed6088717aa59b973ee` (unchanged)
  - `build-a`: object `ac72f55b2a433e067178969534e05684fe6e41a0945692dc1b8bf9998ecc2fc9`, exe `6af0ced89cb77baa54739352cac0c36ec11b4eeea51374b2c18015d43abe8a03`
  - `build-b`: object `77f2191344060f45686a01b559682d837ae4e85c2f925239e15341e223a69cac`, exe `460b9cf51e9b3272f5a80fd45974203aeec5dee561b45153eb5ee346a0bb96b7`
- **Input audit:** clean (`source_files=4`, `source_lines=2528`, 0 placeholder markers, 0 binary
  inputs, 0 byte/hex/number arrays, 0 inline asm, 0 reference sequences/bytes; 13/14 strings in
  reference — only `#include "tcommand.h"` new). Regenerated
  `input_audit_ubehaviorclasses_{private,public}.json`.
- **Drift ×2:** `ubehaviorclasses UBehaviorClasses.obj OK` ×2.

### 2.3 `ugamewindow` (staged #3 — `UGameWindow.obj`, `pfx=ugamewindow`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  `void TEvent::Process() {}` to `src/host.cpp`. `src/UGameWindow.cpp` untouched (`TToolboxEvent`
  offsets unchanged).
- **`_$E` remap:** regenerated `members.json` via `members.py`: all 10 `_$E` rows shifted +1
  (`_$E146→147`, `149→150`, `152→153`, `155→156`, `158→159`, `161→162`, `164→165`, `167→168`,
  `170→171`, `173→174`).
- **Three numbers (before → after):**
  - Object: **37/37** → **37/37** (`1807/1807` B → **`1807/1807` B**, raw exact `4`, reloc `440` B).
  - Linked: **4/37** → **4/37** (`56` B, padded `4/37` `112` B).
  - Data / gaps: **5/7** exact-out (`80/80` B, `3` raw, `1004` reloc B), gaps **4/4** (`64` B, `0` layout diffs).
  - Code-level object verification: all 40 code functions in `UGameWindow.obj` have 0 differing
    code bytes vs pre-adoption (`tcb2-ugamewindow-pre-a/UGameWindow.obj`) modulo the 10 `_$E` +1
    renames.
  - Note on `DoKeyEvent`: as documented in `exp-rollout-verify.md` §4, `DoKeyEvent`'s diagnostic
    `object.relocations` count updates from `32` (Dec 28 stored evidence) to `37` under the
    2027-01-01 `check_function.py` mask-derivation update (identical to `ugw-canonpre-a.json` on
    the unmodified canonical object; all byte metrics unchanged). Against `ugw-canonpre-a.json`,
    all 44 rows have **0 object diffs and 0 linked content diffs** modulo the 10 `_$E` renames.
- **A==B:** `objdiff.py` **0 differing bytes** modulo COFF timestamp; `evdiff.py` fresh-a vs
  fresh-b: `CONTENT IDENTICAL (all 44 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`ugamewindow-{a,b}-public.json`):**
  - `identity.module`: `36a46d8f5a1494d98c568632c083be7ecc97904fa13f3b0fd3b093e2bdc09986` (unchanged)
  - `build-a`: object `d1914f4ae86622fdeb17764e2c32e37c77787102927340b322c138617bd3fe91`, exe `723f25dde5609b3022c9053c0eda98313c460efc34426dedbd945d20dfe64333`
  - `build-b`: object `65d1202395ad1687aa4aedb91150e209096a7730510c0bc0097bb2b21e36b27e`, exe `71f44be9a24236da0f9ee4724a287a6b57f1e6b428152de5620f961fd7eff4ec`
- **Input audit:** clean (`source_files=4`, `source_lines=2259`, 0 binary inputs, 0 byte/hex/number
  arrays, 0 inline asm, 0 reference sequences/bytes; 5/6 strings in reference — only
  `#include "tcommand.h"` new). Regenerated `input_audit_ugamewindow_{private,public}.json`.
- **Drift ×2:** `ugamewindow UGameWindow.obj OK` ×2.

### 2.4 `udisplaymgr` (additional #1 — `UDisplayMgr.obj`, `pfx=udm`)

- **Selection:** standalone complete module (38/38), 0 `TEvent`/`TCommand` references in
  `UDisplayMgr.cpp`, untouched for >4 days, isolated `D:\udm\` staging, stored digests matched
  canonical `build-a`.
- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  `void TEvent::Process() {}` to `src/host.cpp`. `src/UDisplayMgr.cpp` untouched.
- **`_$E` remap:** regenerated `members.json` via `members.py`: all 7 `_$E` rows shifted +1
  (`_$E150→151`, `153→154`, `156→157`, `159→160`, `161→162`, `164→165`, `167→168`).
- **Three numbers (before → after):**
  - Object: **38/38** → **38/38** (`1782/1782` B → **`1782/1782` B**, raw exact `2`, reloc `672` B).
  - Linked: **2/38** → **2/38** (`4` B, padded `2/38` `32` B).
  - Data / gaps: **10/13** exact-out (`152/152` B, `7` raw, `616` reloc B), gaps **2/2** (`32` B, `0` layout diffs).
  - Per-row object metrics vs stored `udm-a.json`: **0 diffs** on all 38 code rows, **0 summary diffs**,
    **0 length changes**.
- **A==B:** `objdiff.py` **0 differing bytes** modulo COFF timestamp; `evdiff.py` fresh-a vs
  fresh-b: `CONTENT IDENTICAL (all 51 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`udm-{a,b}-public.json`):**
  - `identity.module`: `8fb4e96faec79bbfcdacae940ad6d5a05a601a2969d093fb1c0408ffc6fda884` (unchanged)
  - `build-a`: object `1e4c2b0b56de1f1bb71f0a102560fcd1a7c76f7d584a899af5984bb8d69c1e4d`, exe `5b5970428f28d07a898f23f4795a179b9795736e213284ccc8b16c7a2557cc95`
  - `build-b`: object `f4c47abc7400bfdf0d7d2bc7a839549380e4094339cca485048d3c4d9fc871f0`, exe `0d4998d84923c5672dab58a9627555ec7f387fc9cafbd362d1ef095404598134`
- **Input audit:** clean (`source_files=4`, `source_lines=2371`, 0 binary inputs, 0 byte/hex/number
  arrays, 0 inline asm, 0 reference sequences/bytes; 10/11 strings in reference — only
  `#include "tcommand.h"` new). Regenerated `input_audit_udm_{private,public}.json`.
- **Drift ×2:** `udisplaymgr UDisplayMgr.obj OK` ×2.

### 2.5 `wmovie` (additional #2 — `WMovie.obj`, `pfx=wmovie`)

- **Selection:** standalone complete module (16/16), 0 `TEvent`/`TCommand` references in
  `WMovie.cpp`, untouched for >4 days, isolated `D:\wmv\` staging, stored digests matched
  canonical `build-a`.
- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  `void TEvent::Process() {}` to `src/host.cpp`. `src/WMovie.cpp` untouched.
- **`_$E` remap:** regenerated `members.json` via `members.py`: all 5 `_$E` rows shifted +1
  (`_$E145→146`, `148→149`, `151→152`, `154→155`, `157→158`).
- **Three numbers (before → after):**
  - Object: **16/16** → **16/16** (`753/753` B → **`753/753` B**, raw exact `1`, reloc `336` B).
  - Linked: **1/16** → **1/16** (`3` B, padded `1/16` `16` B).
  - Data / gaps: **2/3** exact-out (`23/23` B, `1` raw, `476` reloc B), gaps **1/1** (`16` B, `0` layout diffs).
  - Per-row object metrics vs stored `wmovie-a.json`: **0 diffs** on all 16 code rows, **0 summary diffs**,
    **0 length changes**.
- **A==B:** `objdiff.py` **0 differing bytes** modulo COFF timestamp; `evdiff.py` fresh-a vs
  fresh-b: `CONTENT IDENTICAL (all 19 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`wmovie-{a,b}-public.json`):**
  - `identity.module`: `4f7ffe24592e476f85a2bb69c789956a087ec52c517909dad24766756f9cb086` (unchanged)
  - `build-a`: object `6d15d2776058fd159b62170f7fdb09b98d5f688b67af5b1fc605c322afabbdcc`, exe `f575f64a491999575b0355ceca8eae9afcd156444620f410d7fc6671d79d8bed`
  - `build-b`: object `e26592e0b9ff415dafdebef246c41d88b1fcc8022c1f5ab8c3014937875e7752`, exe `6ffa863bb93c42223d7a73cfba00d16290b682daac1d2d613c6b5ac5628baad3`
- **Input audit:** clean (`source_files=4`, `source_lines=1874`, 0 binary inputs, 0 byte/hex/number
  arrays, 0 inline asm, 0 reference sequences/bytes; 5/6 strings in reference — only
  `#include "tcommand.h"` new). Regenerated `input_audit_wmovie_{private,public}.json`.
- **Drift ×2:** `wmovie WMovie.obj OK` ×2.

### 2.6 `umapdlog` (additional #3 — `UMapDlog.obj`, `pfx=umdl`)

- **Selection:** standalone module (47/51, 0 `_$E` rows), 0 `TEvent`/`TCommand` references in
  `UMapDlog.cpp`, untouched since round 6, isolated `D:\umdl\` staging, stored digests matched
  canonical `build-a`. (Note: `build.sh` already passes `/O2 /Ob2`; calling it with `/O2 /Ob2`
  triggered no CL warnings and compiled cleanly.)
- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  `void TEvent::Process() {}` to `src/host.cpp`. `src/UMapDlog.cpp` untouched.
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- **Three numbers (before → after):**
  - Object: **47/51** → **47/51** (`8821/9064` B → **`8821/9064` B**, raw exact `3`, reloc `1704` B).
  - Linked: **3/51** → **3/51** (`51` B, padded `3/51` `80` B).
  - Data / gaps: **9/12** exact-out (`106/106` B, `6` raw, `1668` reloc B), gaps **2/2** (`32` B, `1` layout diff).
  - Per-row object metrics vs stored `umdl-a.json`: **0 object diffs** across all 51 code rows,
    **0 summary diffs**, **0 length changes** (the 2 non-exact linked rows with ±1–2 byte
    differences — `FrameCursorArea` 736→738 and `NormalClick` 504→503 — are host-link address
    relocation coincidences).
- **A==B:** `objdiff.py` **0 differing bytes** modulo COFF timestamp; `evdiff.py` fresh-a vs
  fresh-b: `CONTENT IDENTICAL (all 63 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`umdl-{a,b}-public.json`):**
  - `identity.module`: `b92931aeb6f0e8fafd8e540bf1a6cf27f64ceeee64f4ff1bc2a513fe97d53a68` (unchanged)
  - `build-a`: object `c261af11539483cbfe4d730f14cd868bb8ed874a665751360700eba24ce15df4`, exe `5a649f0224dca91671099ecf6af1e9e2c7186db2a6c01c0f9a4a76dca083f583`
  - `build-b`: object `4c1618a74414f36d1c4859c0e5ba8935611dc89429b257b38a4ea74cb8573222`, exe `8e802888a277d921a8c64edafee1f61ea9fd36626e422164c3e4525865ef1e98`
- **Input audit:** identical profile to round 6 (`source_files=4`, `source_lines=2897`, 0 binary
  inputs, 0 byte arrays, 0 hex strings, 0 inline asm, 0 reference sequences/bytes, same 4
  reconstructed constant tables; 6/7 strings in reference — only `#include "tcommand.h"` new).
  Regenerated `input_audit_umdl_{private,public}.json`.
- **Drift ×2:** `umapdlog UMapDlog.obj OK` ×2.

---

## 3. Rejected candidate — `ucityviews` (regressed & cleanly restored)

- **Why tested:** standalone `D:\ucv\` staging, 0 `_$E` rows, 0 `TEvent`/`TCommand` mentions in
  `ucityviews.cpp`, stored digests matched `build-a`.
- **Regression observed:** replacing the local `TEvent` + empty `TCommand` with `#include "tcommand.h"`
  caused VC 5.0's `/Ob2` inliner to stop inlining the local `__inline int BuildLevel(int tile)`
  helper inside the open walled member `?StuffValues@TEngineerDialog@@UAEXF@Z` (the added
  out-of-line member declarations in `tcommand.h` shifted VC5's inlining budget/heuristic):
  - `?StuffValues@TEngineerDialog@@UAEXF@Z`: `equal_unmasked_bytes` **854 → 523 (−331 B)**,
    `built_stripped` **1087 → 1086 (−1 B)**.
  - Module object total: **2534/2688 → 2203/2688 (−331 B)** (exact count stayed 13/14).
- **Action taken:** immediately restored `src/` (`decls.h`, `host.cpp`, `ucityviews.cpp`) and
  `members.json` from `/tmp/opencode/tcommand-b3/snap-ucityviews-pre/`, removed `src/tcommand.h`
  (verified identical SHA-256 hashes to pre-edit snapshot), rebuilt canonical `build-a`/`build-b`,
  re-ran `module_evidence.py` (`CONTENT IDENTICAL` on all 20 rows and summaries against stored
  `ucityviews-a.json`, `evdiff.py` exit 0, 0 jitter), and verified `hunt_drift.py` **OK ×2**.
  No `ucityviews` evidence was overwritten with regressed numbers.

---

## 4. Rollout status & remaining stand-in inventory

- **13 modules now carry canonical `tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507` verified
  across all 13):** `mainfrm`, `mcappcommand`, `mcwindow`, `uambit`, `ubehaviorclasses`,
  `udevviews`, `udiplomacymgr`, `udisplaymgr`, `ugamewindow`, `uicon`, `umapdlog`, `upageview`,
  `wmovie`.
- **21 modules still carry local `class TCommand : public TEvent` stand-ins:**
  - Clean standalone-staging candidates (not on `D:\Epsilon\`, untouched >11 h):
    `includeview`, `uarmyviews`, `ubattlereportviews`, `ucitydialogs`, `ucontrolgroup`,
    `umultiplayerviews`, `unewspaper`, `uocean`, `upictureclasses`, `uscrollview`,
    `ustatusviews`, `utechviews`, `utestdialogs`, `utextclasses`, `utrademgr`, `uturnsummary`,
    `uviewmgr`.
  - Shared `D:\Epsilon\` staging (require staging care while concurrent `D:\Epsilon\` lanes run):
    `mcappui`, `utacviews`, `uvmgmore` (already has inline canonical model; scope reconciliation
    pending main-session decision).
  - Known regression under plain swap (documented above): `ucityviews` (inliner heuristic drops
    `BuildLevel` inline inside `TEngineerDialog::StuffValues`, −331 B).
