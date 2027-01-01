# Re-baseline to the final measurement convention (commit 70da921)

**Date:** 2027-01-01 · **Scope:** all 70 evidence prefixes (140 `<pfx>-{a,b}.json` stems).
**Read-only re-measurement:** no module source, canonical object, stored evidence file, RESULT.md,
ledger, doc or tool was touched. New files only: `.local/evidence/rebaseline/` and the SESSION.md pointer.

**Pinned target verified before use:** `Imperialism II.exe`,
SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓

## 1. Method

1. Mapped every evidence stem to its module dir by object+build SHA-256 digest match —
   **140/140 full digest match**, so the stored evidence measures exactly the canonical objects on disk.
2. Re-ran **only the measurement step** (`tools/module_evidence.py` at `70da921`) per stem against the
   existing canonical `build-a/`+`build-b/` objects, maps and `members.json`, with the stored evidence's
   own `pad`, writing every output to `.local/evidence/rebaseline/<pfx>-{a,b}.json`. **No rebuild, no
   Wine, no overwrites.** 140/140 runs succeeded.
3. Diffed per member (object keys, linked keys, gap keys) and classified per the brief's guide (a)–(d).

## 2. Corrected global headline (final convention)

> **3,023 / 3,282 code members exact outside relocations** (70 modules, build-a; build-b agrees:
> 3,023). Linked-path exact (518) and data exact (421) are unchanged. Gap exact 415 (unchanged).

The stored evidence files **as they sit on disk today** already sum to the same **3,023** — and this
re-run reproduces them **per-member, byte-for-byte on every compared key, in 65 of 70 modules**.
The delta against the post-F8 audit's corrected headline (3,019) is **+4**, fully attributed:

| module | audit-3,019 era | final now | Δ | why |
| --- | --- | --- | --- | --- |
| udiplomacymgr | 70 | 73 | +3 | `?RemoveEmbassiesOf` closed (r13, +1); `?IDiplomacyMgr` + `?GetAttackApproval` closed (r15, +2); evidence regenerated 13:44, after the 13:41:48 convention commit — byte-identical to this re-run (class d, genuine) |
| utechviews (`utvw`) | 62 | 63 | +1 | r3/r4 accepted changes (`UpdateSlot` shipped; 63/66 held); evidence regenerated 13:25 — byte-identical to this re-run (class d, genuine) |

(The audit's 3,019 already folded uocean +3 and usimmgr +1; the 3,015 stored snapshot it started from
gains those plus the four rows above to reach 3,023.)

## 3. Which stored files are current vs clipped-lineage

The final convention (`coff.function(pad_to=target_length)`) reads the **full target window** for every
member. The only stored files that differ from a fresh run are the five modules whose lanes regenerated
evidence **before** the convention landed (tool state `071de9a`: object extent ends at the next function
symbol, clipping multi-chunk VC5 functions):

| module | stored evidence written | member diffs (a/b) | exact count stored→final |
| --- | --- | --- | --- |
| ucdl (ucitydialogs) | 13:34 (before the 13:41 commit) | 5 / 5 | 45 → 45 |
| umin (uminister) | 13:33 (before the 13:41 commit) | 5 / 5 | 49 → 49 |
| uocn (uocean) | 12:17 (before the 13:41 commit) | 26 / 26 | 101 → 101 |
| usim (usimmgr) | 11:41 (before the 13:41 commit) | 13 / 13 | 76 → 76 |
| utrd (utrademgr) | 11:15 (before the 13:41 commit) | 5 / 5 | 47 → 47 |

All **108** differing member rows are **window restorations on members non-exact on both sides** —
zero exactness flips, zero linked/gap changes. The five files remain internally count-consistent;
the `rebaseline/*.json` outputs give them the canonical final windows.

The other **65 modules are `current`**: stored evidence is indistinguishable from the final-convention
measurement. For 64 of them the two conventions do not differ on any member of that module (so any
tool state since the fix reproduces the same rows); `udip` — regenerated 13:44, three minutes after
the convention commit — demonstrably ran the final tool.

## 4. Findings by class

**(a) False-exact withdrawn: NONE.** Zero `exact_outside_masks` changes of any direction across all
3,282 code member rows of 140 stems. The full-window invariant (`compared_unmasked_bytes + masked_bytes
== size`) was verified on **all 6,564 code rows of the 140 re-baseline files: 0 failures** — the final
convention provably measured the full target window on every member, so no exact flag can hide a clipped
window. A positive scan (exact members whose *linked-path* extent diagnostic reads shorter than the target
window) finds **38** — all `_$E…` static initializers, members located by relative offset (not nm-resolvable),
whose linked diagnostic window in `host.exe` strips padding differently; their exactness is decided on the
object path above and is unaffected. List in `summary.json.classification.exact_members_with_built_extent_shorter_than_target`.

**(b) Clipping artifacts under the final rule: NONE.** No member flipped exactness with a window
change. The five ucdl members from the r40 tool report (CFW 516→521, SCI 376→1701, TTP 888→909,
SNP 1212→1265, STV 332→6802) are restored to their full-window values with the count 45/53 held —
this re-baseline resolves the round-40 open question ("the main session should pick the rule and
re-baseline"): the final convention reproduces the pre-F8 full-window numbers while keeping the
honest `built_extent`/`built_stripped` reporting.

**(c) Window shifts: 54 member rows in the a-view (108 across a+b), all on non-exact members — harmless.
Every one is a clipped-lineage stored window restored to the full target window
(ucdl 5, umin 5, uocn 26, usim 13, utrd 5; full list in `summary.json.classification.c_window_restorations`).

**(d) Genuine new exact: the four members of §2** (udip r13/r15, utvw r3) — all lane closures with
canonical regenerations, verified exact in this re-run.

## 5. Corrected per-module table

Stored count == final count for **every** module (exact counts never moved in this re-baseline;
status marks whether the stored file's *windows* are final):

| module (prefix) | dir | functions | exact stored | exact final | status |
| --- | --- | --- | --- | --- | --- |
| cdplayer | cdplayer | 12 | 12 | 12 | current |
| chdl | cheatdialogs | 62 | 62 | 62 | current |
| dcdl | deconsoledlg | 55 | 53 | 53 | current |
| dibpalette | dibpalette | 16 | 16 | 16 | current |
| directplay | directplay | 32 | 32 | 32 | current |
| directshow | directshow | 7 | 7 | 7 | current |
| disclaimer | disclaimer | 14 | 14 | 14 | current |
| fkdl | fakedialogs | 67 | 67 | 67 | current |
| incv | includeview | 69 | 67 | 67 | current |
| mapio | mapio | 11 | 10 | 10 | current |
| mcapp | mcapp | 55 | 55 | 55 | current |
| mcappcommand | mcappcommand | 13 | 13 | 13 | current |
| mcappui | mcappui | 333 | 309 | 309 | current |
| mcos | mcos | 3 | 3 | 3 | current |
| mcresfile | mcresfile | 14 | 14 | 14 | current |
| mcwindow | mcwindow | 32 | 32 | 32 | current |
| memfile | memfile | 7 | 7 | 7 | current |
| resm | resourcemgr | 41 | 41 | 41 | current |
| sioux | sioux | 5 | 5 | 5 | current |
| siouxdialog | siouxdialog | 8 | 8 | 8 | current |
| soundplayer | soundplayer | 18 | 18 | 18 | current |
| splash | splash | 21 | 21 | 21 | current |
| splitdialog | splitdialog | 8 | 8 | 8 | current |
| uamb | uambit | 52 | 52 | 52 | current |
| uavy | uarmyviews | 82 | 82 | 82 | current |
| ubehaviorclasses | ubehaviorclasses | 20 | 20 | 20 | current |
| ubrv | ubattlereportviews | 85 | 77 | 77 | current |
| ucb | ucompiledbitmap | 24 | 20 | 20 | current |
| ucdl | ucitydialogs | 53 | 45 | 45 | stored_windows_clipped_lineage |
| ucgr | ucontrolgroup | 123 | 98 | 98 | current |
| ucityviews | ucityviews | 14 | 13 | 13 | current |
| ucmn | ucountrymission | 31 | 28 | 28 | current |
| ucty | ucity | 108 | 81 | 81 | current |
| udefenseminister | udefenseminister | 50 | 50 | 50 | current |
| udevviews | udevviews | 19 | 19 | 19 | current |
| udip | udiplomacymgr | 102 | 73 | 73 | current |
| udm | udisplaymgr | 38 | 38 | 38 | current |
| ufuzzy | ufuzzy | 17 | 17 | 17 | current |
| ugamewindow | ugamewindow | 37 | 37 | 37 | current |
| uicon | uicon | 18 | 18 | 18 | current |
| ulanguagemgr | ulanguagemgr | 15 | 15 | 15 | current |
| umct | umulticountry | 80 | 80 | 80 | current |
| umdl | umapdlog | 51 | 47 | 47 | current |
| umin | uminister | 59 | 49 | 49 | stored_windows_clipped_lineage |
| umockbattle | umockbattle | 2 | 2 | 2 | current |
| umpv | umultiplayerviews | 32 | 31 | 31 | current |
| umsn | umission | 108 | 106 | 106 | current |
| unws | unewspaper | 75 | 73 | 73 | current |
| uocn | uocean | 139 | 101 | 101 | stored_windows_clipped_lineage |
| upageview | upageview | 47 | 47 | 47 | current |
| upcl | upictureclasses | 49 | 49 | 49 | current |
| uscr | uscrollview | 34 | 31 | 31 | current |
| usim | usimmgr | 111 | 76 | 76 | stored_windows_clipped_lineage |
| usoundplayer | usoundplayer | 16 | 16 | 16 | current |
| ustatusviews | ustatusviews | 15 | 12 | 12 | current |
| utask | utask | 41 | 41 | 41 | current |
| utdl | utestdialogs | 43 | 43 | 43 | current |
| ute | utecheffects | 123 | 123 | 123 | current |
| utrd | utrademgr | 63 | 47 | 47 | stored_windows_clipped_lineage |
| uturnsummary | uturnsummary | 16 | 16 | 16 | current |
| utvw | utechviews | 66 | 63 | 63 | current |
| utxc | utextclasses | 80 | 78 | 78 | current |
| uunit | uunit | 68 | 66 | 66 | current |
| uvmg | uviewmgr | 77 | 74 | 74 | current |
| wam | wassetmgr | 27 | 26 | 26 | current |
| wave | wave | 12 | 12 | 12 | current |
| wblitmask | wblitmask | 6 | 6 | 6 | current |
| wincd | wincd | 15 | 15 | 15 | current |
| wmovie | wmovie | 16 | 16 | 16 | current |
| wsoundplayer | wsoundplayer | 20 | 20 | 20 | current |

## 6. Artifacts

- `summary.json` — global numbers, delta attribution, per-module table with status, per-member diffs and classes,
  the positive short-extent-exact scan.
- `<pfx>-{a,b}.json` (140) — the final-convention measurement of every stem (private reports; byte-comparable
  in schema to the stored evidence).
- Scratch (not in the repo): `/tmp/opencode/rebaseline/` — inventory, run log, comparison.
