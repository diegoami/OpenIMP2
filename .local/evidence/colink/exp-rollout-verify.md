# tcommand.h rollout batch 2 — verification after the lane died mid-batch (2027-01-01 22:04–22:18)

**What this is.** The batch-2 rollout lane died on a rate limit after adopting `tcommand.h`
into udevviews, uicon and upageview (canonical src) and while verifying mcwindow /
ubehaviorclasses / ugamewindow in scratch. This main-session verification task re-measured
everything honestly, read-only: no canonical evidence overwritten, no src edits, no git.

**Protocol.** For every module and side: target sha256 verified immediately before each run
(pinned `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` — verified on
**20 runs**, logged in `measurements.log` / `measurements-scratch.log`); fresh
`tools/module_evidence.py` measurement of the **canonical** `build-a`/`build-b` objects with
the module's own `members.json` (`--pad 16`, object + linked + map), outputs to this folder
only; content diff fresh-vs-stored with the rollout's own `evdiff.py` (every `object.*`
field, every `linked.*` content field and all summary blocks must match; linked addresses
may jitter); A==B check fresh-a vs fresh-b. Pre-check: stored-evidence digests vs current
canonical files.

**Digest pre-check (before any fresh run).**
- Scratch modules mcwindow / ubehaviorclasses / ugamewindow: canonical build-a/b `.obj` AND
  `host.exe` digests match their stored evidence **exactly** (6/6 sides); members.json
  footprints match — **canonical state untouched**.
- The six tcommand modules + uvmgmore: digests differ — **expected**: the trial protocol
  rebuilds canonical build-a/b after adopting (new timestamps alone change whole-file
  digests). Content equality is what the fresh measurements decide below.
- All 20 stored evidence files name the pinned target (sha match) and `pad=16`.

## 1. The three batch-2 adoptions — VERIFIED-ZERO (zero-code-byte, verbatim)

| module | fresh vs stored-a | fresh vs stored-b | A==B | adoption edit observed (snapshot diff) |
|---|---|---|---|---|
| udevviews | CONTENT IDENTICAL (28 rows, 0 jitter) | CONTENT IDENTICAL (28 rows, 0 jitter) | IDENTICAL | decls.h only: stand-in TEvent class + `class TCommand : public TEvent {}` → `#include "tcommand.h"`; .cpp/host.cpp untouched; src/tcommand.h added |
| uicon | CONTENT IDENTICAL (24 rows, 0 jitter) | CONTENT IDENTICAL (24 rows, 0 jitter) | IDENTICAL | same single-hunk decls.h edit (token-identical to udevviews') |
| upageview | CONTENT IDENTICAL (63 rows, 0 jitter) | CONTENT IDENTICAL (63 rows, 0 jitter) | IDENTICAL | same single-hunk decls.h edit |

The adoption is zero-code-byte AND the stored evidence matches the current tool: every
`object.*` metric (equal/masked/compared unmasked bytes, relocation counts, exact flags),
every `linked.*` content field (exact, equal_bytes, target_length, first_difference, padded
fields, report internals incl. built_stripped — **no member length changed**) and all
summary blocks are byte-identical to the pre-adoption stored evidence. Not even linked
-address jitter (0 warnings). Members.json untouched (footprints match stored).

**Completeness:** each src carries `tcommand.h` md5 `70a6b98b…` — identical across all six
modules and equal to the rollout's canonical header; decls.h includes it once; the only
leftover TEvent/TCommand mentions are forward declarations (legal before the include); no
dual-definition stand-ins; the canonical builds link (linked rows measured).

Canonical state after adoption (fresh measurement today): udevviews object **19/19** code
members exact outside relocations (3059/3059 B), uicon **18/18** (977/977 B), upageview
**47/47** (2699/2699 B); linked/gap/data summaries all equal to stored. No member regressed,
none changed length.

### Per-member tables (fresh canonical build-a, the shipped state)

#### udevviews (28 members)

| member | size | obj equal/compared (unmasked) | obj relocs | obj exact_outside_reloc | linked exact | linked equal B | 1st diff | linked addr |
|---|---|---|---|---|---|---|---|---|
| `?CreateObject@TDevelopmentRoster@@SGPAVCObject@@XZ` | 92 | 64/64 | 7 | **TRUE** | False | 80 | 3 | 00401cc0 |
| `??_GTDevelopmentRoster@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00401d40 |
| `??1TDevelopmentRoster@@UAE@XZ` | 5 | 1/1 | 1 | **TRUE** | False | 2 | 1 | 00401d70 |
| `?GetRuntimeClass@TDevelopmentRoster@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00401d90 |
| `?IDevelopmentRoster@TDevelopmentRoster@@UAEXPAVTView@@AAVSimpleVPoint@@1@Z` | 728 | 620/620 | 27 | **TRUE** | False | 656 | 3 | 00402bf0 |
| `??_GTDevRosterLine@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00401b00 |
| `??1TDevRosterLine@@UAE@XZ` | 7 | 3/3 | 1 | **TRUE** | False | 4 | 2 | 00401b30 |
| `?CreateObject@TDevRosterLine@@SGPAVCObject@@XZ` | 93 | 65/65 | 7 | **TRUE** | False | 81 | 3 | 00401a20 |
| `?GetRuntimeClass@TDevRosterLine@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00401ba0 |
| `?IDevRosterLine@TDevRosterLine@@UAEXFFAAVSimpleVPoint@@JJ@Z` | 43 | 39/39 | 1 | **TRUE** | False | 40 | 21 | 00401db0 |
| `?InstallViews@TDevRosterLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 651 | 567/567 | 21 | **TRUE** | False | 597 | 3 | 00401df0 |
| `?Hilite@TDevRosterView@@UAEXXZ` | 1 | 1/1 | 0 | **TRUE** | True | 1 | None | 00402bd0 |
| `??_GTDevRosterView@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00401c50 |
| `??1TDevRosterView@@UAE@XZ` | 5 | 1/1 | 1 | **TRUE** | False | 2 | 1 | 00401c80 |
| `?CreateObject@TDevRosterView@@SGPAVCObject@@XZ` | 105 | 77/77 | 7 | **TRUE** | False | 93 | 3 | 00401bc0 |
| `?GetRuntimeClass@TDevRosterView@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00401ca0 |
| `?IDevRosterView@TDevRosterView@@QAEXPAVTView@@ABVSimpleVPoint@@1JJD@Z` | 834 | 670/670 | 41 | **TRUE** | False | 723 | 3 | 00402180 |
| `?Draw@TDevRosterView@@UAEXABVVRect@@@Z` | 1050 | 774/774 | 69 | **TRUE** | False | 855 | 9 | 00402600 |
| `?DoEvent@TDevRosterView@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 113 | 105/105 | 2 | **TRUE** | False | 107 | 43 | 00402b30 |
| `?classTDevelopmentRoster@TDevelopmentRoster@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e030 |
| `?classTDevRosterLine@TDevRosterLine@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e000 |
| `?classTDevRosterView@TDevRosterView@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e018 |
| `??_7TDevelopmentRoster@@6B@` | 452 | –/– | – | – | False | 228 | 0 | 0043e2c0 |
| `??_7TDevRosterLine@@6B@` | 52 | –/– | – | – | False | 28 | 0 | 0043e058 |
| `??_7TDevRosterView@@6B@` | 460 | –/– | – | – | False | 232 | 0 | 0043e098 |
| `??_C@_0P@OAAB@TDevRosterView?$AA@` | 15 | –/– | – | – | True | 15 | None | 0044afb8 |
| `??_C@_0P@KHOB@TDevRosterLine?$AA@` | 15 | –/– | – | – | True | 15 | None | 0044afcc |
| `??_C@_0BD@EENK@TDevelopmentRoster?$AA@` | 19 | –/– | – | – | True | 19 | None | 0044afa0 |

#### uicon (24 members)

| member | size | obj equal/compared (unmasked) | obj relocs | obj exact_outside_reloc | linked exact | linked equal B | 1st diff | linked addr |
|---|---|---|---|---|---|---|---|---|
| `?CreateObject@TIconBar@@SGPAVCObject@@XZ` | 83 | 55/55 | 7 | **TRUE** | False | 71 | 3 | 00401870 |
| `?GetRuntimeClass@TIconBar@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00401950 |
| `??0TIconBar@@QAE@XZ` | 18 | 10/10 | 2 | **TRUE** | False | 12 | 4 | 00401970 |
| `??_GTIconBar@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 004019a0 |
| `??1TIconBar@@UAE@XZ` | 5 | 1/1 | 1 | **TRUE** | False | 2 | 1 | 004019d0 |
| `?IIconBar@TIconBar@@QAEXPAVTView@@ABVSimpleVPoint@@1W4SizeDeterminer@@2FJ@Z` | 59 | 55/55 | 1 | **TRUE** | False | 56 | 36 | 004019f0 |
| `?SetPictureRsrcID@TIconBar@@UAEXFD@Z` | 31 | 27/27 | 1 | **TRUE** | False | 28 | 24 | 00401a40 |
| `?SetNumIcons@TIconBar@@UAEXF@Z` | 15 | 15/15 | 0 | **TRUE** | True | 15 | None | 00401a70 |
| `?SetNumIcons@TIconBar@@UAEXFD@Z` | 40 | 40/40 | 0 | **TRUE** | True | 40 | None | 00401a90 |
| `?Draw@TIconBar@@UAEXABVVRect@@@Z` | 287 | 259/259 | 7 | **TRUE** | False | 266 | 143 | 00401ad0 |
| `?Free@TIconBar@@UAEXXZ` | 5 | 1/1 | 1 | **TRUE** | False | 2 | 1 | 00401c40 |
| `?CreateObject@TNumberedItem@@SGPAVCObject@@XZ` | 121 | 89/89 | 8 | **TRUE** | False | 109 | 3 | 00401c60 |
| `?GetRuntimeClass@TNumberedItem@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00401d00 |
| `??0TNumberedItem@@QAE@XZ` | 34 | 26/26 | 2 | **TRUE** | False | 28 | 4 | 00401d20 |
| `??_GTNumberedItem@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00401d60 |
| `??1TNumberedItem@@UAE@XZ` | 5 | 1/1 | 1 | **TRUE** | False | 2 | 1 | 00401d90 |
| `?INumberedItem@TNumberedItem@@QAEXPAVTView@@ABVSimpleVPoint@@1FF@Z` | 63 | 59/59 | 1 | **TRUE** | False | 60 | 31 | 00401db0 |
| `?Draw@TNumberedItem@@UAEXABVVRect@@@Z` | 363 | 291/291 | 18 | **TRUE** | False | 318 | 3 | 00401e00 |
| `?classTIconBar@TIconBar@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043f000 |
| `?classTNumberedItem@TNumberedItem@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043f018 |
| `??_7TIconBar@@6B@` | 476 | –/– | – | – | False | 240 | 0 | 0043f040 |
| `??_7TNumberedItem@@6B@` | 476 | –/– | – | – | False | 240 | 0 | 0043f280 |
| `??_C@_0O@KAOH@TNumberedItem?$AA@` | 14 | –/– | – | – | True | 14 | None | 0044afa0 |
| `??_C@_08BAHK@TIconBar?$AA@` | 9 | –/– | – | – | True | 9 | None | 0044afb0 |

#### upageview (63 members)

| member | size | obj equal/compared (unmasked) | obj relocs | obj exact_outside_reloc | linked exact | linked equal B | 1st diff | linked addr |
|---|---|---|---|---|---|---|---|---|
| `?CreateObject@TLineData@@SGPAVCObject@@XZ` | 24 | 16/16 | 2 | **TRUE** | False | 18 | 3 | 00401d90 |
| `?GetRuntimeClass@TLineData@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00401e00 |
| `??0TLineData@@QAE@XZ` | 9 | 5/5 | 1 | **TRUE** | False | 6 | 4 | 00401e20 |
| `??_GTLineData@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00401e40 |
| `??1TLineData@@UAE@XZ` | 7 | 3/3 | 1 | **TRUE** | False | 4 | 2 | 00401e70 |
| `?ILineData@TLineData@@QAEXFFAAVSimpleVPoint@@@Z` | 36 | 36/36 | 0 | **TRUE** | True | 36 | None | 00401ee0 |
| `?InstallViews@TLineData@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 3 | 3/3 | 0 | **TRUE** | True | 3 | None | 00401f20 |
| `?RemoveViews@TLineData@@UAEXXZ` | 1 | 1/1 | 0 | **TRUE** | True | 1 | None | 00401f40 |
| `?CreateObject@TBook@@SGPAVCObject@@XZ` | 123 | 91/91 | 8 | **TRUE** | False | 111 | 3 | 00401f60 |
| `?GetRuntimeClass@TBook@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00402070 |
| `?DoPostCreate@TBook@@UAEXPAVTDocument@@@Z` | 95 | 83/83 | 3 | **TRUE** | False | 86 | 9 | 00402090 |
| `?DoEvent@TBook@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 135 | 127/127 | 2 | **TRUE** | False | 129 | 97 | 00402110 |
| `?ShowPage@TBook@@QAEXJ@Z` | 178 | 178/178 | 0 | **TRUE** | True | 178 | None | 004021d0 |
| `?CreateObject@TPageCorner@@SGPAVCObject@@XZ` | 83 | 55/55 | 7 | **TRUE** | False | 71 | 3 | 004022c0 |
| `?GetRuntimeClass@TPageCorner@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00402390 |
| `?HandleMouseDown@TPageCorner@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 98 | 90/90 | 2 | **TRUE** | False | 92 | 41 | 004023b0 |
| `?CreateObject@TPageView@@SGPAVCObject@@XZ` | 135 | 103/103 | 8 | **TRUE** | False | 123 | 3 | 00402440 |
| `?GetRuntimeClass@TPageView@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00402500 |
| `??0TPageView@@QAE@XZ` | 44 | 36/36 | 2 | **TRUE** | False | 38 | 4 | 00402520 |
| `??_GTPageView@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00402560 |
| `??1TPageView@@UAE@XZ` | 5 | 1/1 | 1 | **TRUE** | False | 2 | 1 | 00402590 |
| `?DoPostCreate@TPageView@@UAEXPAVTDocument@@@Z` | 270 | 210/210 | 15 | **TRUE** | False | 233 | 9 | 004025b0 |
| `?AddLine@TPageView@@UAEXPAVTLineData@@@Z` | 19 | 19/19 | 0 | **TRUE** | True | 19 | None | 00402820 |
| `?AddHeader@TPageView@@UAEXPAVTLineData@@@Z` | 16 | 16/16 | 0 | **TRUE** | True | 16 | None | 00402850 |
| `?RemoveViews@TPageView@@UAEXXZ` | 110 | 90/90 | 5 | **TRUE** | False | 95 | 10 | 00402870 |
| `?CalculatePageStarts@TPageView@@UAEXXZ` | 241 | 241/241 | 0 | **TRUE** | True | 241 | None | 00402900 |
| `?ShowPage@TPageView@@UAEXF@Z` | 367 | 367/367 | 0 | **TRUE** | True | 367 | None | 00402a40 |
| `?Clear@TPageView@@UAEXXZ` | 53 | 53/53 | 0 | **TRUE** | True | 53 | None | 00402c10 |
| `?Free@TPageView@@UAEXXZ` | 54 | 50/50 | 1 | **TRUE** | False | 51 | 48 | 00402c60 |
| `?CreateObject@TPictureLine@@SGPAVCObject@@XZ` | 24 | 16/16 | 2 | **TRUE** | False | 18 | 3 | 00402cb0 |
| `?GetRuntimeClass@TPictureLine@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00402ce0 |
| `??0TPictureLine@@QAE@XZ` | 9 | 5/5 | 1 | **TRUE** | False | 6 | 4 | 00402d00 |
| `??_GTPictureLine@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00402d20 |
| `??1TPictureLine@@UAE@XZ` | 7 | 3/3 | 1 | **TRUE** | False | 4 | 2 | 00402d50 |
| `?IPictureLine@TPictureLine@@QAEXFFAAVSimpleVPoint@@F@Z` | 45 | 45/45 | 0 | **TRUE** | True | 45 | None | 00402d70 |
| `?InstallViews@TPictureLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 121 | 93/93 | 7 | **TRUE** | False | 109 | 3 | 00402db0 |
| `?CreateObject@TTextLine@@SGPAVCObject@@XZ` | 125 | 89/89 | 9 | **TRUE** | False | 110 | 3 | 00402e50 |
| `?GetRuntimeClass@TTextLine@@UBEPAUCRuntimeClass@@XZ` | 6 | 2/2 | 1 | **TRUE** | False | 3 | 1 | 00402ef0 |
| `??0TTextLine@@QAE@XZ` | 87 | 59/59 | 7 | **TRUE** | False | 75 | 3 | 00402f10 |
| `??_GTTextLine@@UAEPAXI@Z` | 30 | 22/22 | 2 | **TRUE** | False | 24 | 4 | 00402f90 |
| `??1TTextLine@@UAE@XZ` | 62 | 38/38 | 6 | **TRUE** | False | 53 | 9 | 00402fc0 |
| `?ITextLine@TTextLine@@QAEXFFAAVSimpleVPoint@@FF@Z` | 104 | 96/96 | 2 | **TRUE** | False | 98 | 48 | 00403010 |
| `?SetText@TTextLine@@QAEXAAVCStr255@@@Z` | 16 | 12/12 | 1 | **TRUE** | False | 13 | 9 | 004030a0 |
| `?SetTheTextStyle@TTextLine@@QAEXAAVTextStyle@@@Z` | 28 | 28/28 | 0 | **TRUE** | True | 28 | None | 004030c0 |
| `?SetTheTextStyle@TTextLine@@QAEXFFFFFF@Z` | 74 | 74/74 | 0 | **TRUE** | True | 74 | None | 004030f0 |
| `?SetTheJustification@TTextLine@@QAEXF@Z` | 12 | 12/12 | 0 | **TRUE** | True | 12 | None | 00403160 |
| `?InstallViews@TTextLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 183 | 155/155 | 7 | **TRUE** | False | 171 | 3 | 00403180 |
| `?classTLineData@TLineData@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e000 |
| `?classTBook@TBook@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e018 |
| `?classTPageCorner@TPageCorner@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e030 |
| `?classTPageView@TPageView@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e048 |
| `?classTPictureLine@TPictureLine@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e060 |
| `?classTTextLine@TTextLine@@2UCRuntimeClass@@B` | 24 | –/– | – | – | False | 16 | 0 | 0043e078 |
| `??_7TLineData@@6B@` | 48 | –/– | – | – | False | 25 | 0 | 0043e0b0 |
| `??_7TPageView@@6B@` | 448 | –/– | – | – | False | 226 | 0 | 0043e558 |
| `??_7TPictureLine@@6B@` | 48 | –/– | – | – | False | 25 | 0 | 0043e888 |
| `??_7TTextLine@@6B@` | 48 | –/– | – | – | False | 25 | 0 | 0043e8c8 |
| `??_C@_09PFEG@TTextLine?$AA@` | 10 | –/– | – | – | True | 10 | None | 0044afa0 |
| `??_C@_0N@POCG@TPictureLine?$AA@` | 12 | –/– | – | – | True | 12 | None | 0044afac |
| `??_C@_09JFFJ@TPageView?$AA@` | 9 | –/– | – | – | True | 9 | None | 0044afbc |
| `??_C@_0M@HJND@TPageCorner?$AA@` | 11 | –/– | – | – | True | 11 | None | 0044afc8 |
| `??_C@_05ILMJ@TBook?$AA@` | 6 | –/– | – | – | True | 6 | None | 0044afd8 |
| `??_C@_09JPED@TLineData?$AA@` | 9 | –/– | – | – | True | 9 | None | 0044afe0 |

## 2. The trial modules re-verified under the current tool

| module | fresh vs stored (a and b) | A==B | verdict |
|---|---|---|---|
| udiplomacymgr (`udip`) | CONTENT IDENTICAL, 111 rows, 0 jitter, both sides | IDENTICAL | VERIFIED-ZERO. Object 77/102, InitializeTables row byte-identical to stored — the trial's documented 2-byte register-swap delta is *in* the stored evidence (metrics-neutral); tripwire `?CreateObject@TNextDiplomationCommand` intact |
| mcappcommand (`mcappcommand`) | CONTENT IDENTICAL, 17 rows; exactly the 4 **documented** COMDAT-order jitters (`??0TCommand` 00401260→00401300, `??1TCommand` 004012c0→00401270, `??_GTCommand` 00401290→00401240, `?GetRuntimeClass` 00401240→004012e0) | IDENTICAL | VERIFIED-ZERO (13/13; the order swap is the trial's recorded signature of the inline-empty dtor) |
| uambit (`uamb`) | CONTENT IDENTICAL, 63 rows, 0 jitter, both sides | IDENTICAL | VERIFIED-ZERO (52/52, verbatim) |

## 3. uvmgmore — DELTA-REPORTED (scope change, not an adoption delta)

- `decls.h` does **not** include the header: it spells the canonical model **inline**
  (bootstrap-3's legitimate use). The inline class block is **token-identical** to the
  canonical header's (verified by token-stream comparison, comments stripped).
- **Scope mismatch:** the current `members.json` has **9 rows** (the TModalMessageCommand
  cluster + `?MakeNewTerrainInfoWindow@TViewMgr`); the stored `uvmg-a/b.json` measure the
  **142-row** bootstrap scope (TViewMgr body, strings, `_$E` labels). Row sets differ — a
  per-row diff is meaningless across scopes. The members.json was descoped/re-scoped after
  the stored evidence was generated (as the task briefed: evidence pre-dates the tool fixes).
- Fresh measurement of the CURRENT 9-row scope (build-a/b): A==B IDENTICAL; object
  **6/6** code members exact outside relocations (168/168 B); data 1 exact + 2 outside-mask
  relocations (33/33 B); linked 6 compared, 0 exact (expected: linked layout vs target).
- **NEEDS-DECISION (main session):** the stored uvmg evidence is stale relative to both the
  members.json and the tool generation. Folding a fresh 9-row measurement into
  `.local/evidence/modules/` at the next evidence fold would reconcile it. Nothing forces
  action for the rollout itself.

## 4. Scratch modules (mcwindow, ubehaviorclasses, ugamewindow) — canonical UNTOUCHED

Three-way proof, all six sides: (1) no `tcommand.h` in canonical `src/` (grep + ls);
(2) canonical `build-a/b` `.obj` and `host.exe` digests equal the stored evidence's recorded
digests; (3) fresh canonical measurements: mcwindow and ubehaviorclasses CONTENT IDENTICAL
to stored on both sides (39 and 29 rows); ugamewindow identical except one field (below).

### The one canonical delta found anywhere in this verification

`ugamewindow` stored evidence (a and b): `?DoKeyEvent@TGameWindow@@UAEXPAVTToolboxEvent@@@Z`
object **relocations 32 → 37** under the current tool, same object file (digest-matched to
the stored evidence's recorded object digest). Every byte metric identical (masked 128,
equal_unmasked 890, compared 890, exact flags unchanged). The lane's own reproduction run
(`ugw-canonpre-a.json`, 22:15) hit the same 37 **on the canonical object directly** (its
recorded object digest = canonical build-a). Conclusion: **tool-version delta** in
check_function.py's 2027-01-01 mask-derivation follow-ups (masks now derived over the
padded target window with the revised extent rules — 5 more relocation entries land in the
window; their positions overlap already-masked ranges, so no masked/equal byte moves).
Neither a build delta nor an adoption delta. No other member of any of the ten modules
shows this drift. No action needed; the next evidence fold rewrites the field.

### What the dead lane got through in scratch (all in /tmp/opencode/tcommand-rollout-b2/)

| module | scratch adoption edit | measurement reached (lane's own, verified here read-only) | canonical applied? |
|---|---|---|---|
| mcwindow | decls.h swap **done**; host.cpp got `void TEvent::Process(){}` stand-in (22:18:49, needed because tcommand.h declares Process out-of-line — host link resolves it locally; host TU never compared) | object-side (`mcwindow-adopt-a-objside.json`): 32/32 code members exact outside relocations, 1874/1874 B — **zero-delta modulo the `_$E` +1 remap**: renaming the 10 stored `_$E` rows +1 (`195→196, 198→199, …`) makes all object fields pairwise identical; `members-remapped.json` (39 rows) computed | NO |
| ubehaviorclasses | decls.h swap **done**; measured TU field-name re-spell (`code_→eventNumber_`, `spare04_→identifier_`, `sender_→source_`, `handler_→context_`, offsets unchanged) with one identity cast `(TEventHandler *)view`; host.cpp Process stand-in added **22:18:52 — the lane's last action** | object-side: **all 29 rows object-fields IDENTICAL to stored, no renames needed** (its members.json has no `_$E` rows) | NO |
| ugamewindow | decls.h swap **done**; host.cpp Process stand-in; adopt attempt 2 (`tcb2-ugamewindow-adopt2-a`) | full measurement incl. linked with the remap applied (`ugamewindow-adopt2-a-remapped.json`): vs its canonpre reproduction — only the 8 `_$E` renames (`146→147, 149→150, …`), **all other rows content-identical** (the trial's predicted `_$E` +1 cost class; the linked summary is equal: 4 exact / 56 B, gaps 4/4) | NO |

**Reading:** the lane was executing the trial's §5 playbook correctly and had all three
scratch adoptions staged with object-side zero-delta evidence; the linked-side verification
was complete only for ugamewindow (modula the `_$E` renames evdiff flags by name). The
canonical dirs of all three were never touched. Whatever the main session decides (redo the
linked-side verification and adopt, or re-scratch), the scratch state is sound to build on —
with one caveat for the next lane: ugamewindow's stored evidence carries the stale DoKeyEvent
relocation field, so a future evdiff against stored will flag exactly that one line.

## 5. Verdict summary

| module | verdict |
|---|---|
| udevviews | **VERIFIED-ZERO** (verbatim, 0 jitter) |
| uicon | **VERIFIED-ZERO** (verbatim, 0 jitter) |
| upageview | **VERIFIED-ZERO** (verbatim, 0 jitter) |
| udiplomacymgr | **VERIFIED-ZERO** (trial delta already in stored evidence) |
| mcappcommand | **VERIFIED-ZERO** (4 documented COMDAT-order jitters only) |
| uambit | **VERIFIED-ZERO** (verbatim) |
| uvmgmore | **DELTA-REPORTED / NEEDS-DECISION** — stored evidence scope (142 rows) ≠ current members.json (9 rows); current scope measures clean and deterministic |
| mcwindow / ubehaviorclasses / ugamewindow canonical | **UNTOUCHED — CONFIRMED** (digests + fresh measurements) |
| ugamewindow stored evidence | one stale field (DoKeyEvent relocations 32→37, tool-version) — DELTA-REPORTED |
| mcwindow / ubehaviorclasses / ugamewindow scratch | staged, object-side zero-delta (modula expected `_$E` +1); canonical adoption NOT applied |

Nothing in this verification requires an action on the canonical tree: the three batch-2
adoptions are proven zero-code-byte, the trial modules hold, and the scratch modules'
canonical state is intact.

**Foreign activity observed (not mine, not interfered with):** `cdib` (out of this task's
scope) had its RESULT.md, build-a/b and evidence regenerated at 22:22:07 — one minute
before this verification's first run. A concurrent lane appears to own cdib; none of this
verification's ten modules overlap it.

## 6. Files in this folder

- `*-fresh-{a,b}.json` / `*-fresh-*-public.json` — fresh canonical measurements (7 modules × 2)
- `mcwindow/ubehaviorclasses/ugamewindow-canon-fresh-{a,b}.json` — fresh canonical measurements of the scratch modules
- `measurements.log`, `measurements-scratch.log` — per-run target-sha verification + exit codes
- `evdiff-vs-stored.txt` (superseded by `evdiff-vs-stored2.txt` — first had wrong stored paths for udip/uamb/uvmg), `evdiff-a-vs-b.txt`, `evdiff-scratch-canonical.txt`
- `run_measurements.sh`, `run_scratch_measurements.sh` — the two read-only batch scripts
