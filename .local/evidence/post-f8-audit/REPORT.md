# Post-F8 global re-audit — the honest exactness picture

**Date:** 2027-01-01 · **Scope:** all 70 evidence prefixes (140 `<pfx>-{a,b}.json` pairs) in
`.local/evidence/modules/`, mapped to their module dirs by object/build SHA-256 digest match
(140/140 matched — no source drift behind the stored evidence).
**Read-only audit:** no module source, canonical object, stored evidence file, RESULT.md,
ledger, doc or tool was touched. All scratch under `/tmp/opencode/postf8-audit/`.

**Pinned target verified before use:**
`/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe`,
SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓

## 1. Method

1. Inventoried every evidence pair and mapped prefix → module dir via the recorded
   object/build digests (the audit launched while the measurement tool was itself being
   fixed twice — see §2).
2. Re-ran **only the measurement step** (`tools/module_evidence.py`) against each module's
   existing canonical `build-a/`+`build-b/` objects, maps and `members.json`, with the
   stored evidence's own `pad`, writing every output to scratch. **No recompilation, no
   Wine runs, no overwrites.** 140/140 runs succeeded (~3 min wall).
3. Diffed per member: stored evidence vs fix-1-only measurement vs current-tool
   measurement, object-side keys (`exact`, `equal_bytes`, `masked_bytes`,
   `equal_unmasked_bytes`, `compared_unmasked_bytes`, `exact_outside_masks`) and linked keys.
4. Because the tool changed twice mid-audit, an **independent re-measurement of every code
   member** (all 140 stems) was computed from the objects and the target with a scratch
   implementation of the final semantics — extent ends at the next **function** symbol
   (COFF type 0x20) or section end — to arbitrate every disagreement between lineages.
5. Classified every diff per the main session's guide (a/b/c/d).

## 2. Measurement lineages observed (the tool moved twice during the audit)

| lineage | object-side semantics | seen in |
| --- | --- | --- |
| pre-fix-1 (files of 2026-12-27…31, 66 prefixes on disk now) | built bytes sliced to the target's length (`built_length_available` vacuous, review F8) | stored evidence of 66 prefixes |
| post-fix-1-only (2027-01-01 00:19 → 11:05) | extent = next symbol of ANY type → **internal `$L` labels clipped functions short** | ucmn and usimmgr regenerations (10:43–10:46), a transient udip regeneration, and the audit's first measurement pass |
| current (2027-01-01 11:05, coff.function ends at the next type-0x20 symbol) | honest function extent | uocn (11:03, content-verified equivalent to the current tool per-member), udip (11:10) regenerations and the audit's final measurement pass |

**Headline correction.** The corrected global picture, under the current code:

> **3,019 / 3,282 code members exact outside relocations** (70 modules, build-a; build-b
> agrees on every module). Linked-path exact (518) and data exact (421) are unchanged by
> the fixes.

Decomposition against the stored pre-F8 headline (3,016, external review):

| module | pre-F8 stored | current | Δ | why |
| --- | --- | --- | --- | --- |
| uocean | 98 | **101** | +3 | first-time exact under the honest extent: `?NameSeasAtRandom`, `set<TZone*>::Add`, `set<TProvince*>::Add` (their windows were clipped in every earlier lineage). Regenerated externally during the audit (11:03) — folded as "corrected externally". |
| udiplomacymgr | 70 | **70** | 0 | net unchanged (the stored file already held 70); a transient fix-1 regeneration measured 67 mid-audit and the 11:10 regeneration restored 70. "Corrected externally". |
| usimmgr | 76 | **76** | 0 (net) | `?EnterOptionalPhase` was exact pre-F8 (76/111), spurious withdrawn to 75 by the 10:46 fix-1-only regeneration, restored by the current code. Stored file still says 75 — stale, see §4. |

Interim numbers, for the history table only: the audit's first pass (fix-1-only semantics)
measured **2,989** globally — that dip was an artifact of label clipping, not a property of
the reconstruction. The stored snapshot at audit launch summed 3,015 (mixed lineages: usim
already dropped to 75); stored files on disk now sum 3,018 (uocn/udip regenerated, usim
still stale); the current tool measures 3,019.

## 3. Validation

- **Current tool vs independent rule: 0 mismatches** over all 6,564 code-member rows of 140
  stems, on every compared key (flags and windows).
- **A == B:** exact counts and linked exact agree for all 70 prefixes under the current tool.
- Known data points reproduced: ucmn 28/31, uocn 101/139 (stored now), usim 76/111 (current).
- The pipeline itself reproduced the stored post-fix usimmgr evidence byte-for-byte before
  the tool's second fix (`identical: True`).

## 4. Findings by class

**(a) False-exact withdrawn (real F8 class): NONE.** No member exact in any stored evidence
is non-exact under the current code with built extent < target length. The original
"slice-to-target-length" bug produced no false exact flags anywhere in the 70 modules.

**(b) Clipping artifacts: 30 spurious fix-1 withdrawals, all restored.** Under fix-1-only
semantics, 30 members (a-view, 15 modules) lost `exact_outside_masks` — every one because
the extent clipped at an internal `$L` label (type 0x00), not because the function is short.
Under the current code all 30 are exact again with their full windows restored. The full
list with fix-1 vs current windows is in `summary.json`
(`classification.fix1_spurious_withdrawals_restored`). Worst single clip: `mcwindow
??0CMcWindow` fix-1 window 83/83 → current 432/432; `uvmg ?GetColor` 38/38 → 562/562.

**The one residual fix-1 artifact is usimmgr's stored file itself.** The round-45 note
("EnterOptionalPhase false exact, built extent 99 of 123, true state 75/111") reflects
fix-1-only semantics and is **contradicted by the current code**: the member's code runs
through the label at offset 0x73 (its true extent is the 139-byte target window; `ret 4`
ends at byte 138) and measures `exact_outside_masks=true`, window **123/123** (16 masked
bytes). The "99/123" figure is the clipped window: extent 115 cut at `$L30440`, minus 16
masked bytes. Measured three independent ways (current `module_evidence.py` twice, scratch
rule once): **usimmgr is 76/111 under the current code**; `summary.json`
(`modules_needing_regeneration`) carries the row. This is exactly the guide's class (b),
"should NOT exist under the current code" — and it does not exist in the code; it exists
only in the stale file. Per the brief, usimmgr is "known" — but the next lane should
regenerate its evidence with the current tool and record **76**, not 75.

**(c) Window-shifts only: 51 members (a-view), all on already-non-exact members — harmless.**
mcappui 4 · ubrv 4 · ucty 13 · ucdl 5 · ucgr 12 · umin 5 · unws 1 · uscr 1 · utrd 5 · usim 1
(full list in `summary.json.classification.c_window_only_vs_stored_now`). Most are restored
full-length windows for members whose stored windows pre-fix-1 were clipped at labels
(e.g. unewspaper `?ProcessDiplomaticEvent` stored 922/2294 — the wall lead — is confirmed
honest under the current code; the 123/124 seen under fix-1 was the clip at `$L31930`).

**(d) New exact appearing: 1 vs stored-now** — usimmgr `?EnterOptionalPhase` (investigated
above; restoration, not a regression). vs the pre-F8 headline: the 3 uocean members (§2),
also investigated and confirmed by both the current tool and the independent rule.

## 5. Corrected table (modules whose stored count differs from the current measurement)

Only one:

| module | stored now (lineage) | current | action |
| --- | --- | --- | --- |
| usimmgr | 75 (post-fix-1-only, 10:46) | **76** | regenerate evidence with the current tool |

All other 69 modules: stored count == current measurement (68 pre-fix-1-lineage files are
count-wise unaffected — their clipped windows touch only non-exact members; uocn/udip
already regenerated externally).

## 6. Artifacts

- `summary.json` — per-module old/new counts (inventory snapshot, stored-now + lineage,
  fix-1-only measure, current measure, honest rule, A/B), all per-member diffs and classes.
- `REPORT.md` — this file.
- Scratch (not part of the repo): `/tmp/opencode/postf8-audit/` — inventory, runs
  (`new/` fix-1-only, `new2/` current), honest rows, adjudication, enders analysis.

**Headline for the ledger:** the honest global exact-member count is
**3,019 / 3,282**; after usimmgr's evidence is regenerated, stored and current will agree.
No false exact existed; the F8 fix plus its follow-up made the windows honest and added
three members (uocean) that had never been measurable as exact before.
