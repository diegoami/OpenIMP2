# Unit census — how many translation units did the original compilation have?

**Date:** 2027-01-01 · **Target:** `Imperialism II.exe`, sha256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before reading)
**Raw data:** `units.json` (same directory) · scratch: `/tmp/opencode/census/` · this file and `units.json` are the only writes made.

## Answer

**The image hard-evidences 103 translation units (70 reconstructed + 33 unreconstructed); the full compilation was approximately 120 units (estimate 115–125, medium confidence).** 32 of the 33 unreconstructed units are identified by their original source file names.

The image carries a COFF symbol-table stub but **no symbols** (PointerToSymbolTable = 0), so the census rests on two independent per-TU traces and their link-order merge:

1. **Source-path literals** — VC5 emits `__FILE__` strings that survive NDEBUG (these are non-assert uses: error paths, custom checks). A whole-image byte scan finds **57 hits of ".cpp"**: 55 belong to one file-dialog filter string ("…C/C++ Sources (*.h,*.c,*.cpp)…", ×2), leaving **54 unique source-path literals**, each occurring exactly once. No `.cxx`/`.inl` literals exist. The scan is exhaustive (every byte position checked).
2. **Runtime-class records** — the game's MFC-style framework registers every dynamic class in a 24-byte record `{LPCSTR name; int size; UINT schema; void* create; CRuntimeClass* base; CRuntimeClass* next}`. **500 records** validate; clustered by `.rdata`/`.data` locality (gap > 64 B) they form **156 clusters = 84 game clusters + 72 statically-linked-MFC-library clusters** (the C* / X7u families).

## 1. The 54 literal TUs

The literal pool sits in `.data` (0x74567f–0x745d4e). Matching each literal against every reconstructed module's **own built object** (`.local/m5/modules/*/build-a/*.obj` — byte-exact units carry their unit's literals): **22 of 54 map 1:1 to reconstructed units; 32 have no owner in any module** (not even the shared host) and therefore belong to units the project has not reconstructed.

- 22 covered: UAmbit, UArmyViews, UCity, UCityDialogs, UDisplayMgr, UGameWindow, UNewspaper, UOcean, USimMgr, USoundPlayer, UTechViews, UTestDialogs, UUnit, UViewMgr, DirectPlay, IncludeView, McAppUI, McWindow, ResourceMgr, SoundPlayer, Splash, WAssetMgr.
- 32 uncovered: the list in §3.

Four header literals also survive (`McAppUI.h`, `McAppToys.h`, `MCQuickDraw.h`, `UOcean.h`) plus `NovaInit.h` under three spellings (`NovaInit.h`, `../NovaInit.h`, `::NovaInit.h` — at least two distinct TU-relative include paths), all from `__FILE__` uses in header inline code.

## 2. Cross-check: runtime-record clustering and the link-order merge

The .rdata record order and the .data literal-pool order are **the same link order**, verified TU-for-TU on every adjacent pair with both artifacts (e.g. IncludeView lit 0x745c66 ↔ record 0x6f2da8; MainFrm 0x745d9a ↔ CMainFrame 0x6f3200; UAmbit 0x7462c3 ↔ 0x6f6b78; UAnimator 0x746402 ↔ TAnimation family 0x6f6c88; UArmyMgr ↔ 0x6f7090; UArmyViews ↔ 0x6f7308; UAssetMgr ↔ 0x6f8200; UCheaters 0x7469e2 ↔ TCheater family 0x6f9920; USimMgr ↔ 0x70e288; USmallViews-window ↔ toolbar cluster 0x70e6b8; USuperMap ↔ 0x7111f8; UTacPlayer ↔ 0x711a48+0x711e28; UTacViews ↔ 0x712130; UTradeViews ↔ 0x7155b8; WNetMgr 0x751d4e ↔ TNetMgr 0x716c18). Record-only TUs (mcapp, mcappcommand, ucityviews, utask, uminister, …) slot monotonically between them. The merge is consistent along the whole sequence — no ordering contradiction was found.

Attribution outcome (after fixing the `IMPLEMENT_RUNTIMECLASS` miss and verifying mcwindow/umission by hand):

| clusters | attributed to | reading |
|---|---|---|
| 45 | 43 reconstructed modules | every class registered by a unit's main source |
| 39 | — | game units with no reconstructed owner (§3) |
| 72 | MFC static library | not game TUs |

## 3. The un-reconstructed units

**32 named units** (original source paths, with their runtime records where they have them):

| D:\Epsilon (7) | records |
|---|---|
| CDib.cpp | CDib (writable record in .data) |
| DDObject.cpp | — |
| Epsilon.cpp | CAmbitDocument (probable: first TU in .rdata) |
| MainFrm.cpp | CMainFrame |
| McAppStream.cpp | TStream, TFileStream, TCountingStream, THandleStream |
| McQuickdraw.cpp | — |
| WNetMgr.cpp | TNetMgr |

| D:\Epsilon\Cross (25) | records |
|---|---|
| UAnimator.cpp | TAnimation family (7 classes) |
| UArmyMgr.cpp | TArmyMgr, TArmyStack, TArmyStackList |
| UAssetMgr.cpp | TAssetMgr |
| UCheaters.cpp | TCheater, TTechCheater, TGPCheater |
| UCityMinister.cpp | TInteriorMinister |
| UCountry.cpp | TProvinceDesirabilityList, TCountry (+ TGreatPower, TMinor probable) |
| UCountryAuto.cpp | TAutoGreatPower, TTurnStartEvent/TLandSaleEvent/TPort (probable), TCivMgr (possible) |
| UDiplomacyViews.cpp | 14 diplomacy-view classes |
| UHelpMgr.cpp | 8 help/tutorial classes |
| UMacViewMgr.cpp | TMacViewMgr |
| UMap.cpp | Dxt record (possible; may be its own TU) |
| UMapper.cpp | TMapMaker |
| UMissionSubs.cpp | 12 mission subclasses (the TNavyMission family — confirms the UMission/UMissionSubs split) |
| UMultiplayerMgr.cpp | TMultiplayerMgr, TCancelGameOptionsCommand, TPoseMessageDialog |
| UNavy.cpp | TShip, TAdmiral, TTaskForce, TNavyMgr |
| UOceanViews.cpp | 13 fleet/ocean-view classes |
| UOptionViews.cpp | 10 option/preferences picture classes |
| UPictureButton.cpp | 11 picture-button/cluster classes |
| USetupScreens.cpp | 17 setup/high-score/net-select classes |
| USmallViews.cpp | 19 toolbar/panel-view classes |
| USuperMap.cpp | TWorldView, TMapUberUberPicture, TMapUberPicture, TMiniMapView |
| UTacPlayer.cpp | TTacticalPlayer family + TTacticalBattle family (two clusters, one TU) |
| UTacViews.cpp | 6 tactical-view classes |
| UTradeViews.cpp | 14 trade-page classes |
| UViewMgr.more.cpp | TModalMessageCommand (the original authors literally named a second TU "UViewMgr.more.cpp") |

**Record-only un-reconstructed TU (1 definite):** a unit registering **24 game-event classes** (TGameEvent, TMessageEvent, TDiplomaticEvent, TShortageEvent, TRandomOrRewardEvent+generator, the 20 TROR* random-event classes, …) at 0x701288–0x7014b0, sitting monotonically between UDisplayMgr and UGameWindow, with **no literal in that window** — a TU whose original file name the image does not record. Two further clusters (Dxt @0x703690; TCommandHandler/TApplication + TBehavior/TDialogBehavior + the TSortedList family between the mcapp/mcappcommand records) may be further record-only TUs or cluster splits of existing ones — counting them as own TUs gives the **evidenced ceiling of 106**; counting them inside neighbours gives the **hard floor of 103**.

## 4. Secondary check: function-address clustering

`baseline_full.json` holds only per-run aggregates, so the per-function rows came from `.local/ghidra/game-run1/functions.csv` (13,581 internal `.text` functions). Gap-threshold clustering gives 6,566 runs (gap > 16 B) → 4,153 (> 32) → 2,695 (> 64) → 1,507 (> 128) → 776 (> 256) → 119 (> 1 KiB) → 29 (> 4 KiB). VC5 emits TUs back-to-back without inter-TU padding, so no threshold isolates TU boundaries; the largest gaps (85 KB at 0x44512e, 61 KB at 0x41454e, …) separate library blobs, not units. **Verdict: consistent with any total in the 100–130 range; not discriminating.** The two-probe merge above is the load-bearing evidence.

## 5. The estimate

Both probes miss any TU that neither uses `__FILE__` in surviving code nor registers a runtime class. Among the **70 reconstructed units, 48 are visible** (22 via literals, 43 via records, overlap 17) and **22 — 31.4 % — are doubly invisible** (cdplayer, cheatdialogs, deconsoledlg, dibpalette, directshow, disclaimer, fakedialogs, mapio, mcos, mcresfile, memfile, sioux, siouxdialog, splitdialog, ucompiledbitmap, ucountrymission, umockbattle, utecheffects, wave, wblitmask, wincd, wsoundplayer — the message-map-only dialog TUs and the class-less infra/algorithmic TUs). The 33–36 evidenced un-reconstructed units are drawn from the *visible* population; correcting them by the same visibility profile (33–36 ÷ 0.686) gives **≈ 48–52 un-reconstructed units**, hence:

| quantity | value |
|---|---|
| reconstructed units | 70 (measured) |
| un-reconstructed, evidenced | 33 definite (32 named + 1 record-only), ≤ 36 |
| un-reconstructed, corrected for invisibility | ≈ 48–52 |
| **total original units** | **hard floor 103 · point estimate ≈ 120 (range 115–125)** |
| confidence | medium on the total; high on the 103-evidenced split and on every named unit above |

Sanity checks that agree: reconstructed units average ≈ 43 members (3,011/70) versus ≈ 27 implied for the remainder (3,282/120) — the reconstructed set is the heavy class-bearing code, and the un-recovered tail is the dialog/infra/algorithmic TUs, exactly the population the probes cannot see. The link-order merge shows the literal-bearing sequence ends at WNetMgr with only ~0x1800 bytes of game `.rdata` after it, leaving room for a handful of trailing class-less TUs, not tens.

**Caveat (honest bounds):** the floor 103 is as hard as this image can make it. The point estimate rests on one proportionality assumption (un-reconstructed TUs leave traces at the same rate as reconstructed ones). A different mix — e.g. more message-map-only dialog units among the un-reconstructed — pushes the total toward 125+; a leaner tail toward 110.
