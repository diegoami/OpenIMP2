# tcommand.h canonical rollout — batch 5 (final standalone sweep + mcappui, 2027-01-02)

**Task:** adopt canonical `tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`,
sha256 `318957e41df2a48c533b6441949eb5c5eb3b1a603236a06fcd70eec745645eee`) across the remaining
7 standalone-staging consumers (`ustatusviews`, `utechviews`, `utestdialogs`, `utextclasses`,
`utrademgr`, `uturnsummary`, `uviewmgr`) plus `mcappui` under a strict zero-regression gate,
verifying zero regressions and updating canonical evidence + `RESULT.md`.

**Outcome:** **8 of 8 modules canonically adopted** (`ustatusviews`, `utechviews`, `utestdialogs`,
`utextclasses`, `utrademgr`, `uturnsummary`, `uviewmgr`, `mcappui` — **0 regressions, 0 rejections**).
Total modules carrying canonical `tcommand.h` across `.local/m5/modules/`: **27** (19 prior + 8
adopted here; all 27 verified md5 `70a6b98ba625ea89085ca06434ed8507`). Remaining `class TCommand :
public TEvent` stand-ins across the entire corpus: **7** (down from 15):
- **2 unattempted shared/subdir-staging modules:** `utacviews` (actively edited on `D:\Epsilon\Cross\`),
  `uvmgmore` (already carries inline canonical model in `D:\Epsilon\Cross\uvmgmore\`; scope
  reconciliation pending main-session decision).
- **5 documented plain-swap regressions (untouched per policy):** `includeview`, `uarmyviews`,
  `ubattlereportviews`, `ucityviews`, `uscrollview`.
- **All 4 original colink4 target-proving modules** (`mcappcommand`, `uambit`, `utrademgr`,
  `udiplomacymgr`, plus `mcappui`) now share the identical canonical `tcommand.h`.

**Hygiene & verification discipline:**
- Pinned target `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe`
  verified before every baseline, pre-commit, and canonical evidence pass: sha256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓.
- Pre-adoption snapshots taken under `/tmp/opencode/tcommand-b5/snap-<mod>-pre/` +
  `members-<mod>-pre.json` (md5 manifest `/tmp/opencode/tcommand-b5/snapshots.md5`, 36 entries
  including pre-state snapshot of `D:\Epsilon\{decls.h,host.cpp,tcommand.h}`) before any edit.
- Fresh pre-adoption baselines measured under current `tools/module_evidence.py --pad 16`
  (md5 `d46541823d4ca953e797dbc2f4103c52`) into `/tmp/opencode/tcommand-b5/baseline-<mod>-a.json`
  and diffed against stored `<pfx>-a.json` before any edit (§1a).
- Every build ran canonical `/O2 /Ob2`, 4 s apart (`tcb5-*-t-a`, `tcb5-*-t-b`), isolated staging
  (`D:\usv\`, `D:\utvw\`, `D:\utdl\`, `D:\utxc\`, `D:\utrd\`, `D:\uts\`, `D:\uvmg\`, and `D:\Epsilon\`
  for `mcappui` after verifying 0 active Wine/cl.exe processes), with source SHA-256 verified
  identical before and after every build. For `mcappui`, `compile.sh`/`build.sh` copied only its 5
  source files (`mcappui.cpp`, `header.cpp`, `host.cpp`, `decls.h`, `tcommand.h`); `CDib.*`,
  `MainFrm.*`, `mcwindow.cpp`, and `McAppStream.*` in `D:\Epsilon\` were verified untouched by
  timestamp and md5.
- Minimal-edit discipline: none of the 6 standard modules (`ustatusviews`, `utechviews`,
  `utestdialogs`, `utextclasses`, `uturnsummary`, `uviewmgr`) required any edit to `host.cpp` or
  their main `.cpp`; `utrademgr` required only the single identity cast `context_ = (TEventHandler *)handler;`
  in `host.cpp` (matching `udiplomacymgr`/exp4); `mcappui` required canonical field renaming on one
  line of `mcappui.cpp` (`PostAnEvent`) plus `void TEvent::Process() {}` in `host.cpp` for linking
  (`header.cpp` untouched).
- No git commands, no edits to `SESSION.md`, `docs/`, ledger scripts, or `tools/`.

---

## 1. Summary table (all 8 batch-5 candidates)

| module (`pfx`) | object exact / total (unmasked B) | linked exact / total (B; padded-window B) | gaps exact / cmp (B; ldiff) | data exact-out / total (B; raw) | `_$E` remap | A==B | drift ×2 | verdict |
|---|---|---|---|---|---|---|---|---|
| `ustatusviews` (`ustatusviews`) | 12/15 → **12/15** (1622/2301 → **1622/2301**) | 1/15 → **1/15** (139 B; 144 B) | 1/1 → **1/1** (48 B; 0) | 7/8 → **7/8** (37/37; 6) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `utechviews` (`utvw`) | 63/66 → **63/66** (10432/11112 → **10432/11112**) | 13/66 → **13/66** (576 B; 672 B) | 10/10 → **10/10** (192 B; 3) | 16/19 → **16/19** (240/240; 9) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `utestdialogs` (`utdl`) | 43/43 → **43/43** (4141/4141 → **4141/4141**) | 1/43 → **1/43** (1 B; 16 B) | 1/1 → **1/1** (16 B; 0) | 17/25 → **17/25** (286/286; 9) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `utextclasses` (`utxc`) | 78/80 → **78/80** (4569/4618 → **4569/4618**) | 3/80 → **3/80** (191 B; 224 B) | 3/3 → **3/3** (80 B; 0) | 20/28 → **20/28** (277/277; 10) | +1 (10 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `utrademgr` (`utrd`) | 47/63 → **47/63** (5043/8659 → **5043/8659**) | 22/63 → **22/63** (1052 B; 1248 B) | 19/19 → **19/19** (400 B; 3) | 6/9 → **6/9** (74/74; 3) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `uturnsummary` (`uturnsummary`) | 16/16 → **16/16** (3069/3069 → **3069/3069**) | 1/16 → **1/16** (106 B; 112 B) | 1/1 → **1/1** (32 B; 0) | 6/6 → **6/6** (92/92; 3) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `uviewmgr` (`uvmg`) | 74/77 → **74/77** (15728/19583 → **15728/19583**) | 8/77 → **8/77** (50 B; 128 B) | 6/6 → **6/6** (96 B; 2) | 63/65 → **63/65** (1502/1502; 60) | +1 (13 rows*) | 0 diff | OK ×2 | **ADOPTED** |
| `mcappui` (`mcappui`) | 309/333 → **309/333** (19597/22563 → **19597/22563**) | 97/333 → **97/333** (3009 B; 3792 B) | 83/83 → **83/83** (1504 B; 13) | 37/59 → **37/59** (428/428; 20) | +1 (11 rows) | 0 diff | OK ×2 | **ADOPTED** |

\*`uviewmgr` required a collision-aware two-pass byte-exact COFF `_$E` remap because pre-adoption
`members.json` carried `_$E169` (5 B thunk) ahead of `_$E168` (6,496 B static initializer); both
shifted +1 (`_$E168→_$E169`, `_$E169→_$E170`), verified byte-identical to pre-adoption `build-a`.

Every adopted module preserved all three numbers identically (**0 delta**):
1. **OBJECT TOTAL** (`bytes_equal` / `bytes_compared` / `relocation_bytes` / `raw_exact`): unchanged (0 delta).
2. **EXACT-MEMBER COUNT** (`object.exact_outside_relocations`, `linked.exact`, `linked.exact_with_padding`): unchanged (0 delta).
3. **Every member's own window** (`equal_unmasked_bytes`, `first_difference`, `differing_bytes`, and `built_stripped` vs `target_stripped` — 0 length changes across all code members; identical `.text` section counts, sizes, and code bytes).

### 1a. Stored evidence vs fresh pre-adoption baseline (`d4654182`)

Before editing any module, a fresh baseline run of current `tools/module_evidence.py --pad 16`
was diffed against stored `.local/evidence/modules/<pfx>-a.json` via `evdiff.py`:

- **Matched stored evidence identically (`evdiff.py` exit 0, 0 jitter):** 6 of 8 modules —
  `ustatusviews` (23 rows), `utechviews` (85 rows), `utestdialogs` (68 rows), `utextclasses`
  (108 rows), `utrademgr` (72 rows), `uturnsummary` (22 rows).
- **Predated current relocation-count diagnostics (0 byte diffs on identical pre-adoption object):**
  - `uviewmgr` (`uvmg`, Dec 31): diagnostic relocation count updates on 4 rows (`?GetColor` `4→75`,
    `?SelectMinister` `3→15`, `?ShowScreen` `63→90`, `?ShowTerrainMap` `180→276`; all byte counts
    and summaries unchanged).
  - `mcappui` (`mcappui`, Dec 31): diagnostic relocation count updates on 3 open rows
    (`?DemodalizeWindow` `12→18`, `?ImmodalizeWindow` `11→18`, `?Open@TWindow` `13→14`; all byte
    counts and summaries unchanged).

All zero-regression comparisons were gated strictly against the same-tool fresh pre-adoption
baseline (`/tmp/opencode/tcommand-b5/baseline-<mod>-a.json`).

---

## 2. Per-module details (8 adopted)

### 2.1 `ustatusviews` (`UStatusViews.obj`, `pfx=ustatusviews`, staging `D:\usv\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`.
  `src/UStatusViews.cpp` and `src/host.cpp` untouched.
- **`_$E` remap:** none (0 `_$E` rows; `members.json` untouched).
- **Three numbers (before → after):**
  - Object: **12/15** → **12/15** (`1622/2301` B → **`1622/2301` B**, raw exact `1`, reloc `440` B).
  - Linked: **1/15** → **1/15** (`139` B; padded `1/15`, `144` B).
  - Data / gaps: **7/8** → **7/8** (`37/37` B, `6` raw), gaps **1/1** (`48` B, `0` layout diffs).
  - COFF `.text` sections: `21` sections (`2942` B) identical before & after; 0 object diffs,
    0 linked/data diffs, 0 summary diffs, 0 length changes across all 23 rows.
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 23 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`ustatusviews-{a,b}-public.json`):**
  - `identity.module`: `51d677a0dea56c05c56a75c6782f262d30eb17730beda0c5deb181122468e226` (unchanged)
  - `build-a`: object `51bf74c87defc20720d335b25bc289eafb9cc86e8543db4906527d7cfb7ab3c8`, exe `ce6b71ee8ff528da29a44cc7ec7fe859bbfee75a4dc2678a6e7969cd764ae0e9`
  - `build-b`: object `4058cb0e691e0357bd12f004ac947f5b653db4f14c142af267c6f8c597d280e8`, exe `93e4f724752ebcaf7f3b1536e59a7caf2f14c92cc7df9142990a1074acbbbdb0`
- **Input audit:** regenerated `input_audit_ustatusviews_{private,public}.json` (`source_files=4`,
  `source_lines=1791`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex/number arrays,
  0 inline asm, 0 reference sequences/bytes, 7/8 strings in reference — only `#include "tcommand.h"`
  new; `empty_bodies` 142→143).
- **Drift ×2:** `ustatusviews UStatusViews.obj OK` ×2.

### 2.2 `utechviews` (`UTechViews.obj`, `pfx=utvw`, staging `D:\utvw\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`.
  `src/UTechViews.cpp` and `src/host.cpp` untouched.
- **`_$E` remap:** none (0 `_$E` rows; `members.json` untouched).
- **Three numbers (before → after):**
  - Object: **63/66** → **63/66** (`10432/11112` B → **`10432/11112` B**, raw exact `13`, reloc `2246` B).
  - Linked: **13/66** → **13/66** (`576` B; padded `13/66`, `672` B).
  - Data / gaps: **16/19** → **16/19** (`240/240` B, `9` raw), gaps **10/10** (`192` B, `3` layout diffs).
  - COFF `.text` sections: `109` sections (`14956` B) identical before & after; 0 object diffs,
    0 linked/data diffs, 0 summary diffs, 0 length changes across all 85 rows.
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 85 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`utvw-{a,b}-public.json`):**
  - `identity.module`: `6b14b747491e98e7f9b4e1a7cd9997e2746bade44f3897e2078de01940783766` (unchanged)
  - `build-a`: object `dd37e57017709519ff65055de6c2a8c4581fd2c3e0b0e94ebf68ce07bc7abc82`, exe `31da30f621e91fa8642459535243da1d094c3c7d04f38794787a5d4d6054d42a`
  - `build-b`: object `ad80344abb628e56f7e42faa195939a08d0494ef74d162027346c1a6feb75c29`, exe `b5d942599f831787381fd3f2eb471fe181e5c2a2e6faf8e5df3f13a8af3ec392`
- **Input audit:** regenerated `input_audit_utvw_{private,public}.json` (`source_files=4`,
  `source_lines=3843`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex/number arrays,
  0 inline asm, 0 reference sequences/bytes, 15/16 strings in reference — only `#include "tcommand.h"`
  new; `empty_bodies` 284→285).
- **Drift ×2:** `utechviews UTechViews.obj OK` ×2.

### 2.3 `utestdialogs` (`UTestDialogs.obj`, `pfx=utdl`, staging `D:\utdl\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`.
  `src/UTestDialogs.cpp` and `src/host.cpp` untouched.
- **`_$E` remap:** none (0 `_$E` rows; `members.json` untouched).
- **Three numbers (before → after):**
  - Object: **43/43** → **43/43** (`4141/4141` B → **`4141/4141` B**, raw exact `1`, reloc `1468` B).
  - Linked: **1/43** → **1/43** (`1` B; padded `1/43`, `16` B).
  - Data / gaps: **17/25** → **17/25** (`286/286` B, `9` raw), gaps **1/1** (`16` B, `0` layout diffs).
  - COFF `.text` sections: `63` sections (`6400` B) identical before & after; 0 object diffs,
    0 linked/data diffs, 0 summary diffs, 0 length changes across all 68 rows.
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 68 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`utdl-{a,b}-public.json`):**
  - `identity.module`: `286f18916da321512c1713e719e43ba737481e639858e95436cda0e691839c11` (unchanged)
  - `build-a`: object `28bca9c8d629d60ea2337cbbb254491bb4dcca861749392f5aefb66a49739f43`, exe `99448c3e2e2417075814b5fe2c4fcde9a3463095cd68525b7cfd652739bb6a72`
  - `build-b`: object `4d5bd8b614eecc36992795b84dc6b6f6253c10ae8aa3486386fb12489cec7674`, exe `a4e37d8ebf8e59f4e53ead0dfc143fd909723a650ac2c2c6d3c0388becf1ba6c`
- **Input audit:** regenerated `input_audit_utdl_{private,public}.json` (`source_files=4`,
  `source_lines=2905`, `binary_inputs=0`, 0 byte/hex/number arrays, 0 inline asm, 0 reference
  sequences/bytes, 53/54 strings in reference — only `#include "tcommand.h"` new; `empty_bodies`
  251→252).
- **Drift ×2:** `utestdialogs UTestDialogs.obj OK` ×2.

### 2.4 `utextclasses` (`UTextClasses.obj`, `pfx=utxc`, staging `D:\utxc\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`.
  `src/UTextClasses.cpp` and `src/host.cpp` untouched.
- **`_$E` remap:** all 10 `_$E` rows shifted +1 in `members.json`
  (`_$E156→157`, `159→160`, `162→163`, `165→166`, `168→169`, `171→172`, `174→175`, `177→178`,
  `180→181`, `183→184`).
- **Three numbers (before → after):**
  - Object: **78/80** → **78/80** (`4569/4618` B → **`4569/4618` B**, raw exact `3`, reloc `1288` B).
  - Linked: **3/80** → **3/80** (`191` B; padded `3/80`, `224` B).
  - Data / gaps: **20/28** → **20/28** (`277/277` B, `10` raw), gaps **3/3** (`80` B, `0` layout diffs).
  - COFF `.text` sections: `121` sections (`7486` B) identical before & after; 0 object diffs,
    0 summary diffs, 0 exact-linked or unmasked-data regressions, 0 length changes across all 108
    rows (host-link address shift moved ±3 B relocation pointer-byte coincidences on open non-exact
    linked row `?DoIdle@TInfoBarText@@UAEDW4IdlePhase@@@Z`: `218→215`, padded `222→219`).
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 108 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`utxc-{a,b}-public.json`):**
  - `identity.module`: `9f16c0ab27c993cf397968781fdecda3a2e9aed0791c6a5f61d10d1b91e5806a` (unchanged)
  - `build-a`: object `05c219517cdc25c3f56be7fd43632aefce55a8f83f4b259934272f58b038cb12`, exe `f82b98dcb96c2e8f70e7159f7849ce565e53b06e036b5ab3371895fe5b304f14`
  - `build-b`: object `6882c4d1c77e86a00b3becc4e3edce730a7146e7698fc4972306777a4c338af0`, exe `399007aadc9979ed0705a3ec4a95b78a63543b257eb9e2fb50d1325465914789`
- **Input audit:** regenerated `input_audit_utxc_{private,public}.json` (`source_files=4`,
  `source_lines=2683`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex/number arrays,
  0 inline asm, 0 reference sequences/bytes, 10/11 strings in reference — only `#include "tcommand.h"`
  new; `empty_bodies` 201→202).
- **Drift ×2:** `utextclasses UTextClasses.obj OK` ×2.

### 2.5 `utrademgr` (`UTradeMgr.obj`, `pfx=utrd`, staging `D:\utrd\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + `TCommand`
  block in `src/decls.h` with `#include "tcommand.h"` (keeping `class TCommandHandler` after the
  include); added single identity cast `context_ = (TEventHandler *)handler;` in `src/host.cpp`
  (`TCommand::ICommand`, colink4/exp4 precedent). `src/UTradeMgr.cpp` untouched (exact derived
  command class `TNextTradeCommand` preserved byte-for-byte).
- **`_$E` remap:** none (0 `_$E` rows; `members.json` untouched).
- **Three numbers (before → after):**
  - Object: **47/63** → **47/63** (`5043/8659` B → **`5043/8659` B**, raw exact `22`, reloc `870` B).
  - Linked: **22/63** → **22/63** (`1052` B; padded `22/63`, `1248` B).
  - Data / gaps: **6/9** → **6/9** (`74/74` B, `3` raw), gaps **19/19** (`400` B, `3` layout diffs).
  - COFF `.text` sections: `73` sections (`9990` B) identical before & after; 0 object diffs,
    0 linked/data diffs, 0 summary diffs, 0 length changes across all 72 rows.
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 72 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`utrd-{a,b}-public.json`):**
  - `identity.module`: `ecd55afeb04671644496f59aa32901db1b2758d5248c127f57b0257184836cbd` (unchanged)
  - `build-a`: object `484e959271a484b5029da24ce473aa8fe1b48a92801d96ae76938c951f47d0e7`, exe `e73954df83a4d69d2f0e5541253c7b35666c5a90623077ff3f05e840fe4e05b3`
  - `build-b`: object `4f4baf61f5f0a3b9d7a8ccea1e6e8579d87ab89060429a07b3136c8ba76dff0a`, exe `c9d4220a656b4e9c8b892e2b833e8872788fd60e4c0e3e4aa8b94c12ac7626ea`
- **Input audit:** regenerated `input_audit_utrd_{private,public}.json` (`source_files=4`,
  `source_lines=1822`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex arrays, same 2
  number arrays, 0 inline asm, 0 reference sequences/bytes, 2/3 strings in reference — only
  `#include "tcommand.h"` new; `empty_bodies` 167 unchanged).
- **Drift ×2:** `utrademgr UTradeMgr.obj OK` ×2.

### 2.6 `uturnsummary` (`UTurnSummary.obj`, `pfx=uturnsummary`, staging `D:\uts\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`.
  `src/UTurnSummary.cpp` and `src/host.cpp` untouched.
- **`_$E` remap:** none (0 `_$E` rows; `members.json` untouched).
- **Three numbers (before → after):**
  - Object: **16/16** → **16/16** (`3069/3069` B → **`3069/3069` B**, raw exact `1`, reloc `492` B).
  - Linked: **1/16** → **1/16** (`106` B; padded `1/16`, `112` B).
  - Data / gaps: **6/6** → **6/6** (`92/92` B, `3` raw), gaps **1/1** (`32` B, `0` layout diffs).
  - COFF `.text` sections: `56` sections (`4712` B) identical before & after; 0 object diffs,
    0 linked/data diffs, 0 summary diffs, 0 length changes across all 22 rows.
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 22 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`uturnsummary-{a,b}-public.json`):**
  - `identity.module`: `4e8a0b9e862a8c8283918382fb116c3b8715969c1bac36e2bf990459896ba7d3` (unchanged)
  - `build-a`: object `645121b85aba12c141335f0d0071aaae4119f3ef8ad82d5ed4ca884386647bfa`, exe `b48569e78f855f25d30a749833cbb8d8ff640d4fd7d09f16dfaa4461c2f085c8`
  - `build-b`: object `1834cb3c6fa5c48b5403ac5c41ef2063e348b315ea3dac3d4fa8cc5d8b862032`, exe `4b22ad8b7e4054b1f09a324c554042f3dbcccf4600b53935e32c71c34503e026`
- **Input audit:** regenerated `input_audit_uturnsummary_{private,public}.json` (`source_files=4`,
  `source_lines=2653`, `binary_inputs=0`, 0 byte/hex/number arrays, 0 inline asm, 0 reference
  sequences/bytes, 7/8 strings in reference — only `#include "tcommand.h"` new; `empty_bodies`
  218→219).
- **Drift ×2:** `uturnsummary UTurnSummary.obj OK` ×2.

### 2.7 `uviewmgr` (`UViewMgr.obj`, `pfx=uvmg`, staging `D:\uvmg\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`.
  `src/UViewMgr.cpp` and `src/host.cpp` untouched.
- **`_$E` remap:** all 13 `_$E` rows shifted +1 in `members.json`
  (`_$E151→152`, `154→155`, `157→158`, `160→161`, `163→164`, `166→167`, `168→169`, `169→170`,
  `172→173`, `175→176`, `178→179`, `181→182`, `184→185`), verified byte-exact per COFF section
  against pre-adoption `build-a` (avoiding collision between 6,496 B `_$E168→169` and 5 B `_$E169→170`).
- **Three numbers (before → after):**
  - Object: **74/77** → **74/77** (`15728/19583` B → **`15728/19583` B**, raw exact `7`, reloc `6858` B).
  - Linked: **8/77** → **8/77** (`50` B; padded `8/77`, `128` B).
  - Data / gaps: **63/65** → **63/65** (`1502/1502` B, `60` raw), gaps **6/6** (`96` B, `2` layout diffs).
  - COFF `.text` sections: `106` sections (`30907` B) identical before & after; 0 object diffs,
    0 linked/data diffs, 0 summary diffs, 0 length changes across all 142 rows.
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 142 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`uvmg-{a,b}-public.json`):**
  - `identity.module`: `65ec5591ac4d6e9319db5eb2e5408e95162f092607ee2cc34b7445c8f7d1e1b4` (unchanged)
  - `build-a`: object `1e63a82842fe21e743b3ccc774ec366821f021fb4b2d2380b302fe645d1b351b`, exe `66034900ff4512ee64642b6065436d80f76ff1961fddab6811064105e2593332`
  - `build-b`: object `e4423217db44b0fabf9855abb027c274054277f90debcabf1578170131fab45a`, exe `7abb1878bf1f62c1e310d1052cc6f1e46e185bc0ef686bcf65ecef8471c8cf3b`
- **Input audit:** regenerated `input_audit_uvmg_{private,public}.json` (`source_files=4`,
  `source_lines=4420`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex arrays, same 3
  number arrays, 0 inline asm, 0 reference sequences/bytes, 56/57 strings in reference — only
  `#include "tcommand.h"` new; `empty_bodies` 245→246).
- **Drift ×2:** `uviewmgr UViewMgr.obj OK` ×2.

### 2.8 `mcappui` (`McAppUI.obj`, `pfx=mcappui`, staging `D:\Epsilon\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; re-spelled
  the single `TEvent` field reference in `src/mcappui.cpp` (`TEventHandler::PostAnEvent`:
  `event->context_->HandleEvent(event->eventNumber_, event->source_, event);`); added link stub
  `void TEvent::Process() {}` to `src/host.cpp` (required by `??_7TEvent@@6B@`). `src/header.cpp`
  untouched.
- **Shared-staging safety (`D:\Epsilon\`):** verified 0 active Wine/cl.exe processes before
  building; `compile.sh`/`build.sh` copied only `mcappui`'s 5 source files (`mcappui.cpp`,
  `header.cpp`, `host.cpp`, `decls.h`, `tcommand.h`). Verified `CDib.cpp`, `cdib.h`, `MainFrm.cpp`,
  `mcwindow.cpp`, `McAppStream.cpp`, `mcappstream_decls.h`, `mcappstream_host.h`, and
  `mcappstream_host.cpp` untouched by timestamp & md5.
- **`_$E` remap:** all 11 `_$E` rows shifted +1 in `members.json`
  (`_$E140→141`, `142→143`, `145→146`, `147→148`, `150→151`, `153→154`, `156→157`, `159→160`,
  `162→163`, `165→166`, `168→169`).
- **Three numbers (before → after):**
  - Object: **309/333** → **309/333** (`19597/22563` B → **`19597/22563` B**, raw exact `97`, reloc `4365` B).
  - Linked: **97/333** → **97/333** (`3009` B; padded `97/333`, `3792` B).
  - Data / gaps: **37/59** → **37/59** (`428/428` B, `20` raw), gaps **83/83** (`1504` B, `13` layout diffs).
  - COFF `.text` sections: `412` sections (`32104` B) identical before & after; 0 object diffs,
    0 summary diffs, 0 exact-linked or unmasked-data regressions, 0 length changes across all 392
    rows (host-link address shift moved ±1 B pointer-byte coincidences on 8 non-exact linked rows
    and added +1 masked pointer byte on `??_7TEvent@@6B@` for virtual `Process()`).
- **A==B:** `objdiff` 0 non-timestamp byte diffs on both `McAppUI.obj` and `header.obj` (1 B COFF
  timestamp at offset 4 each); `evdiff.py` `CONTENT IDENTICAL (all 392 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`mcappui-{a,b}-public.json`):**
  - `identity.module`: `0779960b0d1564876cbc0270551c77fb94c48d4afafae01160661de8fa5dac0d` (unchanged)
  - `build-a`: object `9bdb736a9709910e00560bdca078b2a6b885bcc0f848c0f1c06854f0119c4077`, exe `cb62776b245d8613ff9ec6b42cd46d5f81d6b572aef3d7de25741b33c5c86558`
  - `build-b`: object `93f4954aebd88f9ef56cc1d5c2ed9842e1c016954e56ca0558db0c6d67b37c70`, exe `b88480877465f5357bf465a2204706481acc106581ab9f3b7b3de351bc5fb8ad`
- **Input audit:** regenerated `input_audit_mcappui_{private,public}.json` (`source_files=5`,
  `source_lines=3788`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex/number arrays,
  0 inline asm, 0 reference sequences/bytes, 5/6 strings in reference — only `#include "tcommand.h"`
  new; `empty_bodies` 106→108).
- **Drift ×2:** `mcappui McAppUI.obj OK` ×2.

---

## 3. Final corpus `tcommand.h` adoption inventory

Verified across all `.local/m5/modules/*/src/` directories after batch 5:

- **27 modules carry canonical `tcommand.h` (all 27 verified md5 `70a6b98ba625ea89085ca06434ed8507`,
  0 mismatches):**
  - Prior (19): `mainfrm`, `mcappcommand`, `mcwindow`, `uambit`, `ubehaviorclasses`,
    `ucitydialogs`, `ucontrolgroup`, `udevviews`, `udiplomacymgr`, `udisplaymgr`, `ugamewindow`,
    `uicon`, `umapdlog`, `umultiplayerviews`, `unewspaper`, `uocean`, `upageview`,
    `upictureclasses`, `wmovie`.
  - Adopted in batch 5 (8): `mcappui`, `ustatusviews`, `utechviews`, `utestdialogs`,
    `utextclasses`, `utrademgr`, `uturnsummary`, `uviewmgr`.
- **7 modules still define local `class TEvent` / `class TCommand : public TEvent` in `src/decls.h`
  (down from 15 after batch 4 and 24 originally):**
  - **2 unattempted shared/subdir-staging modules (out of batch-5 scope):**
    `utacviews` (active on `D:\Epsilon\Cross\`), `uvmgmore` (already has inline canonical model in
    `D:\Epsilon\Cross\uvmgmore\`; scope reconciliation pending main-session decision).
  - **5 documented plain-swap regressions (do NOT re-attempt with plain swap):**
    `includeview` (−137 B, −1 exact), `uarmyviews` (−4 B, −2 exact), `ubattlereportviews`
    (−235 B, −1 exact), `ucityviews` (−331 B, inliner drop), `uscrollview` (−2 B, −1 exact).
- **0 standalone-staging `class TCommand : public TEvent` consumers remain.**
