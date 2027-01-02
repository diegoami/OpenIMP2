# tcommand.h canonical rollout — batch 4 (2027-01-02)

**Task:** adopt canonical `tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`,
sha256 `318957e41df2a48c533b6441949eb5c5eb3b1a603236a06fcd70eec745645eee`) across the next 10
standalone-staging consumers (`includeview`, `uarmyviews`, `ubattlereportviews`, `ucitydialogs`,
`ucontrolgroup`, `umultiplayerviews`, `unewspaper`, `uocean`, `upictureclasses`, `uscrollview`)
under a strict zero-regression gate, verifying zero regressions and updating canonical evidence +
`RESULT.md`.

**Outcome:** **6 modules canonically adopted** (`ucitydialogs`, `ucontrolgroup`, `umultiplayerviews`,
`unewspaper`, `uocean`, `upictureclasses`), **4 candidates rejected & cleanly restored**
(`includeview`, `uarmyviews`, `ubattlereportviews`, `uscrollview` — each regressed exact-object
members under VC 5.0's codegen/inliner when `TEvent` gained virtual `Process()` in `tcommand.h`;
see §3). Total modules carrying canonical `tcommand.h`: **19** (13 prior + 6 adopted here), all
verified md5 `70a6b98ba625ea89085ca06434ed8507`. Remaining `class TCommand : public TEvent`
stand-in consumers across `.local/m5/modules/*/src/decls.h`: **15** (down from 21; plus 5
`TEvent`-only stand-ins without `TCommand` noted in §4).

**Hygiene & verification discipline:**
- Pinned target `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe`
  verified before every measurement pass: sha256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓.
- Pre-adoption snapshots taken under `/tmp/opencode/tcommand-b4/snap-<mod>-pre/` + `members-<mod>-pre.json`
  (md5 manifest `/tmp/opencode/tcommand-b4/snapshots.md5`, 41 files) before any edit.
- Fresh pre-adoption baseline evidence measured under current `tools/module_evidence.py --pad 16`
  (`70da921`) into `/tmp/opencode/tcommand-b4/pre-ev/<pfx>-pre.json` and compared against stored
  `<pfx>-a.json` BEFORE any edit (4 stored files already matched `70da921` identically; 6 predated
  `70da921` — see §1a).
- Every build ran canonical `/O2 /Ob2`, 4 s apart (`build-a`, `build-b`), isolated per-module
  staging (`D:\incv\`, `D:\uavy\`, `D:\ubrv\`, `D:\ucdl\`, `D:\ucgr\`, `D:\umpv\`, `D:\unws\`,
  `D:\uocn\`, `D:\upcl\`, `D:\uscr\` — zero overlap with `D:\Epsilon\`), with source SHA-256
  verified identical before and after every build.
- Canonical `build-{a,b}/`, `.local/evidence/modules/<pfx>-{a,b}.json` (+ `-public.json`,
  `reports-<pfx>-{a,b}/`, `input_audit_<pfx>_{private,public}.json`), and module `RESULT.md`
  updated **only** after passing zero-regression checks.
- No git commands, no edits to `SESSION.md`, `docs/`, ledger scripts, or `tools/`.

---

## 1. Summary table (all 10 batch-4 candidates)

| module (`pfx`) | object exact / total (unmasked B) | linked exact / total (B; padded-window B) | gaps exact / cmp (B; ldiff) | data exact-out / total (B; raw) | `_$E` remap | A==B | drift ×2 | verdict |
|---|---|---|---|---|---|---|---|---|
| `includeview` (`incv`) | 67/69 → 66/69 (4226/4230 → 4089/4230) **[−137 B, −1 exact]** | 6/69 (135 B; 208 B) | 6/6 (96 B; 0) | 8/12 (511/511; 6) | +1 (19 tested) | 0 diff | restored OK ×2 | **REJECTED & RESTORED** |
| `uarmyviews` (`uavy`) | 82/82 → 80/82 (10709/10709 → 10705/10709) **[−4 B, −2 exact]** | 10/82 (346 B; 432 B) | 5/5 (80 B; 5) | 27/36 (330/330; 17) | +1 (7 tested) | 0 diff | restored OK ×2 | **REJECTED & RESTORED** |
| `ubattlereportviews` (`ubrv`) | 77/85 → 76/85 (7196/14114 → 6961/14114) **[−235 B, −1 exact]** | 0/85 (0 B; 0 B) | 0/0 | 27/42 (360/360; 14) | none (0 rows) | 0 diff | restored OK ×2 | **REJECTED & RESTORED** |
| `ucitydialogs` (`ucdl`) | 45/53 → **45/53** (5489/16920 → **5489/16920**) | 3/53 → **3/53** (36 B; 80 B) | 1/1 → **1/1** (16 B; 2) | 21/27 → **21/27** (577/577; 18) | +1 (13 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `ucontrolgroup` (`ucgr`) | 98/123 → **98/123** (9565/18914 → **9565/18914**) | 13/123 → **13/123** (537 B; 624 B) | 6/6 → **6/6** (144 B; 7) | 21/31 → **21/31** (308/308; 11) | +1 (11 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `umultiplayerviews` (`umpv`) | 31/32 → **31/32** (5060/5256 → **5060/5256**) | 1/32 → **1/32** (20 B; 32 B) | 1/1 → **1/1** (16 B; 0) | 12/17 → **12/17** (187/187; 7) | +1 (4 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `unewspaper` (`unws`) | 73/75 → **73/75** (14036/15802 → **14036/15802**) | 9/75 → **9/75** (155 B; 256 B) | 6/6 → **6/6** (96 B; 3) | 5/8 → **5/8** (80/80; 3) | +1 (12 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `uocean` (`uocn`) | 109/139 → **109/139** (9628/17725 → **9628/17725**) | 21/139 → **21/139** (475 B; 688 B) | 18/18 → **18/18** (336 B; 3) | 9/16 → **9/16** (95/95; 6) | +1 (12 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `upictureclasses` (`upcl`) | 49/49 → **49/49** (2498/2498 → **2498/2498**) | 3/49 → **3/49** (85 B; 112 B) | 3/3 → **3/3** (48 B; 0) | 12/18 → **12/18** (176/176; 6) | none (0 rows) | 0 diff | OK ×2 | **ADOPTED** |
| `uscrollview` (`uscr`) | 31/34 → 30/34 (3549/3730 → 3547/3730) **[−2 B, −1 exact]** | 1/34 (84 B; 96 B) | 1/1 (32 B; 0) | 7/9 (103/103; 4) | +1 (3 tested) | 0 diff | restored OK ×2 | **REJECTED & RESTORED** |

Every adopted module preserved all three numbers identically (0 delta):
1. **OBJECT TOTAL** (`bytes_equal` / `bytes_compared` / `relocation_bytes` / `raw_exact`): unchanged (0 delta).
2. **EXACT-MEMBER COUNT** (`object.exact_outside_relocations`, `linked.exact`, `linked.exact_with_padding`): unchanged (0 delta).
3. **Every member's own window** (`equal_unmasked_bytes`, `first_difference`, `differing_bytes`, and `built_stripped` vs `target_stripped` — 0 length changes across all code members; identical `.text` section counts and sizes).

### 1a. Stored evidence vs fresh pre-adoption baseline (`70da921`)

Before editing any module, a fresh baseline run of current `tools/module_evidence.py --pad 16`
(`70da921`) was diffed against stored `.local/evidence/modules/<pfx>-a.json` via `evdiff.py`
(all 10 stored digests matched canonical `build-a` on disk):

- **Matched stored evidence identically (`evdiff.py` exit 0, 0 jitter):**
  `includeview` (`incv`, Dec 31), `umultiplayerviews` (`umpv`, Dec 31), `uocean` (`uocn`, Jan 1),
  `upictureclasses` (`upcl`, Dec 29), plus `ucitydialogs` (`ucdl`, Jan 1 — already post-`70da921`).
- **Predated `70da921` (all byte metrics unchanged on the identical pre-adoption object; tool-window / mask-derivation updates only):**
  - `uarmyviews` (`uavy`, Dec 29): `071de9a`/`70da921` expanded `padded_length` on 81 linked rows to full 16-byte padded windows (`exact_with_padding_bytes` `346→432`, `gaps.exact_bytes` `121→80`; 0 object diffs).
  - `ubattlereportviews` (`ubrv`, Dec 31): `071de9a`/`70da921` expanded `padded_length` on linked rows (0 object diffs).
  - `ucontrolgroup` (`ucgr`, Dec 31): 1 diagnostic relocation count update (`TTechControlGroup::DoPostCreate` `relocations` `10→11`; 0 byte diffs).
  - `unewspaper` (`unws`, Dec 30): diagnostic relocation count updates on 5 rows (`PostImportantEvent` `28→53`, `PostROREvent` `79→97`, `PostRejectionEvent` `33→39`, `ProcessDiplomaticEvent` `133→149`, `_$E177` `0→1`, updating `summary.object.raw_exact` `10→9`; 0 byte diffs).
  - `uscrollview` (`uscr`, Dec 31): diagnostic relocation count updates on 2 rows (`ScrollOnce` `5→9`, `ScrollPage` `5→9`; 0 byte diffs).

All zero-regression comparisons were gated strictly against the same-tool fresh pre-adoption
baseline (`/tmp/opencode/tcommand-b4/pre-ev/<pfx>-pre.json`).

---

## 2. Per-module details (6 adopted)

### 2.1 `ucitydialogs` (`UCityDialogs.obj`, `pfx=ucdl`, staging `D:\ucdl\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  local link stand-in `void TEvent::Process() {}` to `src/host.cpp`. `src/UCityDialogs.cpp` and
  `src/UCiDialogs.cpp` untouched (no field renames needed).
- **`_$E` remap:** all 13 `_$E` rows shifted +1 in `members.json`
  (`_$E154→155`, `157→158`, `160→161`, `163→164`, `166→167`, `169→170`, `172→173`, `175→176`,
  `178→179`, `181→182`, `184→185`, `187→188`, `190→191`).
- **Three numbers (before → after):**
  - Object: **45/53** → **45/53** (`5489/16920` B → **`5489/16920` B**, raw exact `3`, reloc `2188` B).
  - Linked: **3/53** → **3/53** (`36` B; padded `3/53`, `80` B).
  - Data / gaps: **21/27** → **21/27** (`577/577` B, `18` raw, `848` reloc B), gaps **1/1** (`16` B, `2` layout diffs).
  - COFF `.text` sections: `79` sections (`12536` B) identical before & after; 0 object diffs,
    0 linked/data content diffs, 0 length changes across all 80 rows.
- **A==B:** `objdiff` 0 non-timestamp byte diffs (1 B COFF timestamp at offset 4); `evdiff.py`
  `CONTENT IDENTICAL (all 80 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`ucdl-{a,b}-public.json`):**
  - `identity.module`: `8dd6fcbc43c68e8ab806f22e22fb40b4c2317448ca4649483341818980d487f6` (unchanged)
  - `build-a`: object `8ea54fb992d0ec1fd88206f4eaf08e82c397675f58efd552bb1287fbafea4446`, exe `60d3beb38696f1127242cd2790fb5211efdfb6b1e9ae3813f9bb1d3861e1f3b1`
  - `build-b`: object `20933e6c57537a583a3bd2febce7f55b18528e01ca072d045b2199035b7f46c1`, exe `f103b236d57ffcc249133e60af952c867510216a938f6a2c69b51f671f7107f7`
- **Input audit:** regenerated `input_audit_ucdl_{private,public}.json` matching module convention
  (`source_files=5`, `source_lines=4881`, `binary_inputs=2` (`compile.sh`, `build.sh`),
  0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes, same 2 constant
  tables, 14/15 strings in reference — only `#include "tcommand.h"` new; `empty_bodies` 388→390).
- **Drift ×2:** `ucitydialogs UCityDialogs.obj OK` ×2.

### 2.2 `ucontrolgroup` (`UControlGroup.obj`, `pfx=ucgr`, staging `D:\ucgr\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  `void TEvent::Process() {}` to `src/host.cpp`. `src/UControlGroup.cpp` untouched.
- **`_$E` remap:** all 11 `_$E` rows shifted +1 in `members.json`
  (`_$E180→181`, `183→184`, `186→187`, `189→190`, `192→193`, `195→196`, `198→199`, `201→202`,
  `204→205`, `207→208`, `210→211`).
- **Three numbers (before → after):**
  - Object: **98/123** → **98/123** (`9565/18914` B → **`9565/18914` B**, raw exact `13`, reloc `2360` B).
  - Linked: **13/123** → **13/123** (`537` B; padded `13/123`, `624` B).
  - Data / gaps: **21/31** → **21/31** (`308/308` B, `11` raw, `1500` reloc B), gaps **6/6** (`144` B, `7` layout diffs).
  - COFF `.text` sections: `149` sections (`16587` B) identical before & after; 0 object diffs,
    0 exact-linked or unmasked-data regressions, 0 length changes across all 154 rows (host-link
    address shift moved ±1 B relocation pointer-byte coincidences on 6 non-exact linked rows and
    10 pointer-masked vtables).
- **A==B:** `objdiff` 0 non-timestamp byte diffs; `evdiff.py`
  `CONTENT IDENTICAL (all 154 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`ucgr-{a,b}-public.json`):**
  - `identity.module`: `7d62fcfb59e7e312698d421597395f679e0488bfd6d2184e6306a676428e4d08` (unchanged)
  - `build-a`: object `fc99343b68705dd80f0ecbe0c723fdf9d2a6bbb65b4e36f21c312c48f5bd6588`, exe `5f6d7f9f52dcbffc70e035ca13a3477d3a89a3e29e545ff6f88dd61691079f78`
  - `build-b`: object `85db0c8536ca5719c6211a6ed17ec71625c1eb8f0deb3d0bbdb83c61312ddfad`, exe `5de9ab52a698c426358df66a6e9a82a1e56407d9b692e6abec95fa1a34790e87`
- **Input audit:** regenerated `input_audit_ucgr_{private,public}.json` (`source_files=4`,
  `source_lines=5352`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex/number arrays,
  0 inline asm, 0 reference sequences/bytes, 16/17 strings in reference — only
  `#include "tcommand.h"` new; `empty_bodies` 342→351 including prior Dec 31 edits + `TEvent::Process()`).
- **Drift ×2:** `ucontrolgroup UControlGroup.obj OK` ×2.

### 2.3 `umultiplayerviews` (`UMultiplayerViews.obj`, `pfx=umpv`, staging `D:\umpv\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  `void TEvent::Process() {}` to `src/host.cpp`. `src/UMultiplayerViews.cpp` untouched.
- **`_$E` remap:** all 4 `_$E` rows shifted +1 in `members.json`
  (`_$E165→166`, `168→169`, `171→172`, `174→175`).
- **Three numbers (before → after):**
  - Object: **31/32** → **31/32** (`5060/5256` B → **`5060/5256` B**, raw exact `1`, reloc `1276` B).
  - Linked: **1/32** → **1/32** (`20` B; padded `1/32`, `32` B).
  - Data / gaps: **12/17** → **12/17** (`187/187` B, `7` raw, `592` reloc B), gaps **1/1** (`16` B, `0` layout diffs).
  - COFF `.text` sections: `63` sections (`7570` B) identical before & after; 0 object diffs,
    0 summary diffs, 0 exact-linked or unmasked-data regressions, 0 length changes across all 49 rows
    (±1 B host-link pointer-byte coincidences on 2 non-exact `CreateObject` rows and 5 pointer-masked vtables).
- **A==B:** `objdiff` 0 non-timestamp byte diffs; `evdiff.py`
  `CONTENT IDENTICAL (all 49 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`umpv-{a,b}-public.json`):**
  - `identity.module`: `fee595477e4ec6a8266c0026709926d30e664b78f2aba6c79c4d297925d755e6` (unchanged)
  - `build-a`: object `46a93c076cec6f9247d2636f91fded1b32bb4bd932b47da8f353dd6be9ab6d3f`, exe `da2707b344f534a9ad1745965c1a771da4a5130c4c95476cb71ffb8e8bb683ca`
  - `build-b`: object `6f4f3934d27f94b70afcce0edb65e21bcf15d281ec74937b325ed128d822fa3a`, exe `828ab4f8887898ad48c47ac8f94df8b2f148b9b2636492a3ed782c8db3b95363`
- **Input audit:** regenerated `input_audit_umpv_{private,public}.json` (`source_files=4`,
  `source_lines=2947`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex/number arrays,
  0 inline asm, 0 reference sequences/bytes, 12/13 strings in reference — only
  `#include "tcommand.h"` new; `empty_bodies` 204→206).
- **Drift ×2:** `umultiplayerviews UMultiplayerViews.obj OK` ×2.

### 2.4 `unewspaper` (`UNewspaper.obj`, `pfx=unws`, staging `D:\unws\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  host-link `TEvent`/`TCommand` runtime-class stubs (`DECLARE_DYNCREATE` in `tcommand.h`, with
  base pointer `0` matching sibling records) + `void TEvent::Process() {}` to `src/host.cpp`.
  `src/UNewspaper.cpp` untouched.
- **`_$E` remap:** all 12 `_$E` rows shifted +1 in `members.json`
  (`_$E153→154`, `156→157`, `159→160`, `162→163`, `165→166`, `168→169`, `171→172`, `174→175`,
  `177→178`, `180→181`, `183→184`, `186→187`).
- **Three numbers (before → after):**
  - Object: **73/75** → **73/75** (`14036/15802` B → **`14036/15802` B**, raw exact `9`, reloc `4860` B).
  - Linked: **9/75** → **9/75** (`155` B; padded `9/75`, `256` B).
  - Data / gaps: **5/8** → **5/8** (`80/80` B, `3` raw, `944` reloc B), gaps **6/6** (`96` B, `3` layout diffs).
  - COFF `.text` sections: `178` sections (`25553` B) identical before & after; 0 object diffs,
    0 summary diffs, 0 data diffs, 0 length changes vs fresh pre-adoption baseline (±1 B host-link
    coincidences on 3 non-exact linked rows).
- **A==B:** `objdiff` 0 non-timestamp byte diffs; `evdiff.py`
  `CONTENT IDENTICAL (all 83 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`unws-{a,b}-public.json`):**
  - `identity.module`: `8d7468aae7ed782b8a4ad805ba7e1c1dddc428bfb13dfff91fcd1134b38f7702` (unchanged)
  - `build-a`: object `e53f7200b8d1069f793cd7436e957100717adf2fd9eda3564cbac3e91020c27d`, exe `f8c71673e9421ca6c236c31939a9084eea7e6c56504eb086931b9a5936c3efc6`
  - `build-b`: object `8ded13cfb15bc9b5471d2340806bd497b40241e71de5b0a5bb0380895402ee19`, exe `8626a81e4ac17691cd0ae991c5b9092532742b7e1ddb1de75d4cdf363112635b`
- **Input audit:** regenerated `input_audit_unws_{private,public}.json` (`source_files=4`,
  `source_lines=3189`, `binary_inputs=2` (`compile.sh`, `build.sh`), 0 byte/hex/number arrays,
  0 inline asm, 0 reference sequences/bytes, 14/15 strings in reference — only
  `#include "tcommand.h"` new; `empty_bodies` 264→266).
- **Drift ×2:** `unewspaper UNewspaper.obj OK` ×2.

### 2.5 `uocean` (`UOcean.obj`, `pfx=uocn`, staging `D:\uocn\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  host-link `TEvent`/`TCommand` runtime-class stubs (`DECLARE_DYNCREATE` in `tcommand.h`, with
  base pointer `0` matching sibling records) + `void TEvent::Process() {}` to `src/host.cpp`.
  `src/UOcean.cpp` untouched.
- **`_$E` remap:** all 12 `_$E` rows shifted +1 in `members.json`
  (`_$E157→158`, `160→161`, `163→164`, `168→169`, `171→172`, `174→175`, `177→178`, `180→181`,
  `183→184`, `186→187`, `189→190`, `192→193`).
- **Three numbers (before → after):**
  - Object: **109/139** → **109/139** (`9628/17725` B → **`9628/17725` B**, raw exact `21`, reloc `2738` B).
  - Linked: **21/139** → **21/139** (`475` B; padded `21/139`, `688` B).
  - Data / gaps: **9/16** → **9/16** (`95/95` B, `6` raw, `2064` reloc B), gaps **18/18** (`336` B, `3` layout diffs).
  - COFF `.text` sections: `163` sections (`20501` B) identical before & after; 0 object diffs,
    0 summary diffs, 0 data diffs, 0 length changes across all 155 rows (±1 B host-link
    coincidences on 5 non-exact `TZone` linked rows).
- **A==B:** `objdiff` 0 non-timestamp byte diffs; `evdiff.py`
  `CONTENT IDENTICAL (all 155 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`uocn-{a,b}-public.json`):**
  - `identity.module`: `376d40c1dad858203a658c5d37f3269fd198a96ceed33476249d885c7b811b92` (unchanged)
  - `build-a`: object `07525c597fe232cf569572d6a1dad3b75b3dad7e632b0d1ed313571d7ad609ac`, exe `72f8f4d7db5f80ab19ce8dfb28087f65e6f1f61e54f3833354064763f54e1854`
  - `build-b`: object `280981744d474fb03a57d142d371cec48fbd1b451eeb1765a76d66f7b32bc61f`, exe `8d29657de2192b656de299d9043027346b0755b1c29ce6533bc988649939302b`
- **Input audit:** regenerated `input_audit_uocn_{private,public}.json` (`source_files=4`,
  `source_lines=4569`, `binary_inputs=1` (`members.json`), 0 byte/hex/number arrays, 0 inline asm,
  0 reference sequences/bytes, 10/11 strings in reference — only `#include "tcommand.h"` new;
  `empty_bodies` 302→304).
- **Drift ×2:** `uocean UOcean.obj OK` ×2.

### 2.6 `upictureclasses` (`UPictureClasses.obj`, `pfx=upcl`, staging `D:\upcl\`)

- **Edits:** added canonical `src/tcommand.h` (`70a6b98b…`); replaced local `TEvent` + empty
  `class TCommand : public TEvent {}` in `src/decls.h` with `#include "tcommand.h"`; added
  `void TEvent::Process() {}` to `src/host.cpp`. `src/UPictureClasses.cpp` untouched.
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- **Three numbers (before → after):**
  - Object: **49/49** → **49/49** (`2498/2498` B → **`2498/2498` B**, raw exact `3`, reloc `656` B).
  - Linked: **3/49** → **3/49** (`85` B; padded `3/49`, `112` B).
  - Data / gaps: **12/18** → **12/18** (`176/176` B, `6` raw, `696` reloc B), gaps **3/3** (`48` B, `0` layout diffs).
  - COFF `.text` sections: `59` sections (`3698` B) identical before & after; 0 object diffs,
    0 summary diffs, 0 exact-linked or unmasked-data regressions, 0 length changes across all 67 rows
    (±1–2 B host-link coincidences on 7 non-exact linked rows and 5 pointer-masked vtables).
- **A==B:** `objdiff` 0 non-timestamp byte diffs; `evdiff.py`
  `CONTENT IDENTICAL (all 67 rows, summaries equal; 0 jitter warnings)`.
- **Canonical digests (`upcl-{a,b}-public.json`):**
  - `identity.module`: `7a9735b09918481175e73c321dae55fdfa5ccead99580aab28bdfe4b64620b4a` (unchanged)
  - `build-a`: object `3045e36bb80f829ba8a99fb73036fc41661320838e6e77848d5c5b2f4b08d45a`, exe `ac11615ce084fa814c90991eca2ea89ba4d0d30d8b5720caa665d91221971adb`
  - `build-b`: object `f14010d38e4d236d7233a6c628024db61f1e03cf482d3e3562a150f75d4191dc`, exe `981bf4bdf81749b3afe95a8d0fd97ff4da6cebfbc59a053da9d196eb3152b3a8`
- **Input audit:** regenerated `input_audit_upcl_{private,public}.json` (`source_files=4`,
  `source_lines=2094`, `binary_inputs=0`, 0 byte/hex/number arrays, 0 inline asm,
  0 reference sequences/bytes, 5/6 strings in reference — only `#include "tcommand.h"` new;
  `empty_bodies` 147→149).
- **Drift ×2:** `upictureclasses UPictureClasses.obj OK` ×2.

---

## 3. Rejected candidates (4 regressed & cleanly restored)

In all four modules below, swapping the local `TEvent` (0 virtual methods) + empty `TCommand`
stand-in for canonical `tcommand.h` (where `TEvent` adds `virtual void Process();`) caused VC 5.0
`/Ob2` to perturb codegen in a small number of exact (or near-exact) members — the same class of
VC5 TU-wide codegen/inliner sensitivity seen on `ucityviews` in batch 3, even though none of the
affected `.cpp` functions directly reference `TEvent` or `TCommand` fields.

Each module failed the strict zero-regression gate, was immediately restored from
`/tmp/opencode/tcommand-b4/snap-<mod>-pre/` + `members-<mod>-pre.json` (verified SHA-256 identical
to pre-edit snapshot), rebuilt into canonical `build-{a,b}/` (verified `.text` bytes identical to
pre-adoption `build-a` and `build-a == build-b` modulo COFF timestamp), and verified via
`hunt_drift.py` **OK ×2**. No canonical evidence or `members.json` was overwritten.

1. **`includeview` (`incv`, `IncludeView.obj`):**
   - `?McCharacterEvent@CIncludeView@@QAEXIII@Z`: **EXACT LOSS** (`exact_outside_masks` `True→False`,
     `equal_unmasked_bytes` `479/479 → 342/479` **[−137 B]**, `equal_bytes` `516 → 373`,
     `built_stripped` `638 → 639` **[+1 B]** vs `target_stripped` `638`).
   - Module object total: **67/69 → 66/69 (−1 exact)**, **4226/4230 → 4089/4230 (−137 B)**.
   - Restored: snapshot hashes identical, `.text` identical to pre-adoption `build-a`, `hunt_drift.py` OK ×2.

2. **`uarmyviews` (`uavy`, `UArmyViews.obj`):**
   - `?InstallViews@TArmyUnitLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z`: **EXACT LOSS**
     (`exact_outside_masks` `True→False`, `equal_unmasked_bytes` `2033/2033 → 2031/2033` **[−2 B]**,
     `equal_bytes` `2090 → 2088`; length unchanged `built_stripped 2384 == target_stripped 2384`).
   - `?InstallViews@TMiniArmyLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z`: **EXACT LOSS**
     (`exact_outside_masks` `True→False`, `equal_unmasked_bytes` `1141/1141 → 1139/1141` **[−2 B]**,
     `equal_bytes` `1187 → 1185`; length unchanged `built_stripped 1372 == target_stripped 1372`).
   - Module object total: **82/82 → 80/82 (−2 exact)**, **10709/10709 → 10705/10709 (−4 B)**.
   - Restored: snapshot hashes identical, `.text` identical to pre-adoption `build-a`, `hunt_drift.py` OK ×2.

3. **`ubattlereportviews` (`ubrv`, `UBattleReportViews.obj`):**
   - `?DrawBattleNuggets@TBattleReportView@@QBEXABVVRect@@@Z`: **EXACT LOSS**
     (`exact_outside_masks` `True→False`, `equal_unmasked_bytes` `331/331 → 153/331` **[−178 B]**,
     `equal_bytes` `348 → 168`, `built_stripped` `398 → 396` **[−2 B]** vs `target_stripped` `398`).
   - `?Draw@TSOWView@@UAEXABVVRect@@@Z` (open member): `equal_unmasked_bytes` `542/563 → 485/563`
     **[−57 B]**, `equal_bytes` `573 → 513`, `built_stripped` `686 → 687` **[+1 B]** vs `target_stripped` `686`.
   - Module object total: **77/85 → 76/85 (−1 exact)**, **7196/14114 → 6961/14114 (−235 B)**.
   - Restored: snapshot hashes identical, `.text` identical to pre-adoption `build-a`, `hunt_drift.py` OK ×2.

4. **`uscrollview` (`uscr`, `UScrollView.obj`):**
   - `?SetThumb@TScrollBarView@@QAEXHD@Z`: **EXACT LOSS** (`exact_outside_masks` `True→False`,
     `equal_unmasked_bytes` `90/90 → 88/90` **[−2 B]**, `equal_bytes` `90 → 88`; length unchanged
     `built_stripped 93 == target_stripped 93`).
   - Module object total: **31/34 → 30/34 (−1 exact)**, **3549/3730 → 3547/3730 (−2 B)**.
   - Restored: snapshot hashes identical, `.text` identical to pre-adoption `build-a`, `hunt_drift.py` OK ×2.

---

## 4. Rollout status & updated remaining stand-in inventory

- **19 modules now carry canonical `tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507` verified
  across all 19):**
  `mainfrm`, `mcappcommand`, `mcwindow`, `uambit`, `ubehaviorclasses`, `ucitydialogs`,
  `ucontrolgroup`, `udevviews`, `udiplomacymgr`, `udisplaymgr`, `ugamewindow`, `uicon`,
  `umapdlog`, `umultiplayerviews`, `unewspaper`, `uocean`, `upageview`, `upictureclasses`,
  `wmovie`.
- **15 modules still carry local `class TCommand : public TEvent` stand-ins** (down from 21):
  - **Clean standalone-staging candidates not yet tested (7):**
    `ustatusviews`, `utechviews`, `utestdialogs`, `utextclasses`, `utrademgr`, `uturnsummary`,
    `uviewmgr`.
  - **Shared `D:\Epsilon\` staging (3 — require staging coordination):**
    `mcappui`, `utacviews`, `uvmgmore` (already has inline canonical model; scope reconciliation
    pending main-session decision).
  - **Known plain-swap regressions (5 — do NOT re-attempt with plain swap):**
    `includeview` (−137 B, −1 exact), `uarmyviews` (−4 B, −2 exact), `ubattlereportviews`
    (−235 B, −1 exact), `ucityviews` (−331 B, inliner drop), `uscrollview` (−2 B, −1 exact).
- **Note — 5 additional modules define local `TEvent` only (no `TCommand`):**
  `mcapp`, `uanimator`, `umulticountry`, `usoundplayer`, `wsoundplayer` (outside the `TCommand`
  stand-in count, tracked separately if `TEvent` unification is ever pursued).
