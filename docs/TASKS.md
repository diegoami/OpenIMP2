# Offline issue checklist

Use this initial snapshot if GitHub is unavailable. Track local progress separately in `.local/SESSION.md`. Checked items were verified on 2026-12-26; see [the M1 report](REPORT-M1.md) and [STATUS.md](STATUS.md). The CI workflow runs on the next push.

## [#1](https://github.com/diegoami/OpenIMP2/issues/1) Identify the installed GOG build and inventory its research inputs

Establish which build is actually installed before interpreting any third-party claim.

Ready to start independently.

### Acceptance criteria

- [x] Run the preflight on Windows. Inspect candidates locally, distinguishing the game from launchers and uninstallers. If ambiguous, report the candidates privately and leave the selection unresolved.
- [x] Add a read-only fingerprint command for an explicitly selected executable. Stream SHA-256, record byte size and version metadata where present, and keep the manifest under .local/. Do not execute the binary.
- [x] Record presence or absence of resources, manuals and potential linker maps. Check file types before classifying. No manual text or directory listings in Git.
- [x] Test against synthetic files, including a changed file, a missing path and multiple executable candidates. Verify an unchanged installation produces identical identifiers twice.

## [#2](https://github.com/diegoami/OpenIMP2/issues/2) Measure what the local linker map can establish

Test the reported existence and vintage of a linker map against this installation.

Depends on #1.

### Acceptance criteria

- [x] Identify the candidate format locally. Classify it as a linker map, unrelated data, absent or unresolved. Document the evidence and any date or version disagreement with the executable.
- [x] For a recognized format, implement an original summary tool that counts rows, sections, duplicate addresses, rejected lines and ambiguous entries. Keep names and raw rows private.
- [x] Test a miniature invented map with a duplicate, a malformed row and no symbols. Report totals and exclusions with an explicit denominator.
- [x] If absent, document the negative result and test the no-map path. Do not fetch a replacement or infer function names.

## [#3](https://github.com/diegoami/OpenIMP2/issues/3) Establish a repeatable local decompiler baseline

Measure static analysis coverage for one build and record the conditions required to repeat it.

Depends on #1.

### Acceptance criteria

- [x] Document the analysis tool, version, runtime, configuration and executable fingerprint reference. Use a disposable private analysis project under .local/ or outside the checkout.
- [x] Validate the measurement procedure on a tiny self-authored test program first. Keep generated binaries and tool databases out of Git.
- [x] On the selected build, record aggregate discovered functions, excluded imports and thunks, successful analyses, timeouts and failures. Give each count a precise definition. Keep all generated listings and pseudocode private.
- [x] Repeat in a fresh project. Explain count changes or mark them unresolved. If required tools are missing, document the blocker and finish independent tests.

## [#4](https://github.com/diegoami/OpenIMP2/issues/4) Audit the reported symbol coverage against the measured build

Determine whether the external estimate of approximately 93% is comparable to this installation. A negative result is useful.

Depends on #2, #3.

### Acceptance criteria

- [x] Define distinct sets for eligible functions, estimated name matches, ambiguous candidates, rejected matches and independently checked names. Record whether duplicates or exclusions overlap.
- [x] Document the provenance of any estimates and check a reproducible sample across several sections or modules. Record sample size, uncertainty and counterexamples in aggregate.
- [x] Use synthetic input to show how duplicate addresses, missing maps and zero denominators affect the report. Unknown must never appear as zero or as a verified percentage.
- [x] Publish only a concise original assessment for the selected build. If the estimate cannot be reproduced, state why and which data would be needed.

## [#5](https://github.com/diegoami/OpenIMP2/issues/5) Separate evidence for names, types, compilation and binary comparison

Define progress measures before entering any claims about the commercial build.

Ready to start independently.

### Acceptance criteria

- [x] Create a small versioned evidence schema with build ID, tool versions, method, scope, denominator, result, confidence and limitations. Keep private source references local.
- [x] Track name attribution, type evidence, decompiler success, compilation and binary comparison separately. Distinguish unknown, untested, failed and verified.
- [x] Exercise the report on an original toy program with a known named function and a deliberately different build. Confirm a known name alone never credits compilation or binary identity.
- [x] Reject impossible counts, conflicting build IDs and unsupported claims. Document a repeatable test command.

## [#6](https://github.com/diegoami/OpenIMP2/issues/6) Check that research artifacts stay private on Windows and Linux

Make accidental publication harder without requiring anyone to install the game for tests.

Ready to start independently.

### Acceptance criteria

- [x] Add a tracked-file audit for disallowed paths, mixed-case game extensions, tool projects, large binary payloads and private generated reports. Include actionable failures that avoid echoing file contents.
- [x] Use only invented fixtures to test safe files, unsafe files and ignored files forcibly added to a temporary index.
- [x] Run the preflight tests and audit on Windows and Linux in CI with read-only permissions. No game downloads, external uploads or private inputs.
- [x] Document how contributors review staged changes, including generated text that extension filters cannot detect.

## [#7](https://github.com/diegoami/OpenIMP2/issues/7) Produce the first reproducible decompilation feasibility report

Consolidate the measurements into a short, build-specific report that a second owner can check.

Depends on #1, #2, #3, #4, #5, #6.

### Acceptance criteria

- [x] From a fresh private workspace, repeat the inventory, tool baseline and applicable map checks. Compare with the first run and explain differences.
- [x] Document the smallest repeatable commands, tool versions, build identifier, aggregate results, exclusions and unresolved questions. Use manual edition and page references only where relevant.
- [x] Link each claim to its method and distinguish local observations from external reports. Keep unmeasured categories explicitly unknown.
- [x] Run the full synthetic suite and tracked-file audit. Review the public diff manually. Summarize the next research questions in priority order with evidence required to resolve them.

## Verification for every issue

Record commands, test outcomes and remaining uncertainties. Use synthetic fixtures for public tests. Keep all commercial files, generated listings, manual content and machine-specific paths local.

## Continuing after issue #7

The following IDs are repository tasks. Use them in the private session log and local commit subjects. The [roadmap](PLAN.md) defines the acceptance criteria for each stage. Start independent tasks early when their inputs are ready.

### M2 · Build and comparison

- [x] **B1** Record available tools and a versioned build manifest. Distinguish observed settings from guesses.
- [x] **B2** Demonstrate two identical clean builds of an original multi-file fixture. Document the command and inputs.
- [x] **B3** Verify that raw comparisons detect byte changes, shifted or truncated data, extra bytes and missing files. Keep diagnostic normalization separate.
- [x] **B4** Define a private range ledger keyed by target ID and revision. Test it with aliases, gaps, overlaps and a deliberately regressing fixture.

### M3 · First exact function

- [x] **F1** Record one candidate range, evidence for its boundaries, dependencies and unresolved assumptions.
- [x] **F2** Compare the complete linked function from source against the pinned target and retain a reproducible local check.
- [x] **F3** Repeat from a clean build. Record pass or first difference, then update the ledger. Only exact results count.

### M4 · Module cycle

- [x] **U1** Select one module and enumerate all known code, data, cross-references and uncertain ranges.
- [x] **U2** Track the source and build origin of each range. Resolve dependencies and recheck all previous exact results after shared changes.
- [x] **U3** Verify the complete linked module. Reopen any regressed ranges. Done for the first module ([STATUS.md](STATUS.md#first-complete-module-m4)): 29 functions and 8 data objects accounted for, 10 functions byte-identical in two clean builds, no regression. The cycle continues module by module under M5.

### M5 · Complete coverage

- [x] **C1** Reconcile the module ledger with every section and the full file length. Explain gaps, overlapping ownership and zero-filled memory. Done ([STATUS.md](STATUS.md#whole-file-classification-m5-c1)): every file byte is classified; the ledger's 937 092 uncovered bytes are padding and undiscovered code, named by class; all overlaps are layered or contained ranges; 70 468 bytes of zero-initialized memory are accounted apart from the file. A third analysis configuration, seeded also at the start of every undiscovered stretch, is reported beside the second: 97.1% ([STATUS.md](STATUS.md#a-third-analysis-configuration)).
- [x] **C2** Account for runtime, libraries, resources and linker-produced regions. Audit build inputs for placeholders and copied reference bytes. Done ([STATUS.md](STATUS.md#libraries-run-time-imports-resources-and-build-inputs-m5-c2)): the image holds the RTM versions of the MFC and run-time libraries (104 of 104 differing functions present); 2 984 library functions located (182 213 bytes); start-up, imports, resources and linker regions listed; the candidate sources of the first two modules hold no literal bytes, and their hosts carry 7 marked stand-ins. The third module's host is generated from its declarations and was audited apart ([STATUS.md](STATUS.md#third-complete-module-m5)).
- [ ] **C3** Confirm source coverage, exact byte counts and regressions independently. Track residual differences by region until resolved. Started ([STATUS.md](STATUS.md#build-report-m5-c3)): the build report states every measure with the origin of its denominator and lists the residual bytes by class; the first module's numbers were re-derived from the stored clean builds and are identical to the record. Resolving the residual bytes is the work of the module cycle. A second module is complete and the procedure was repeated on a second site ([STATUS.md](STATUS.md#second-complete-module-m5)); a third one, the unit that holds the root of the framework's class hierarchy, followed ([STATUS.md](STATUS.md#third-complete-module-m5)): 55 functions, 7 byte-identical, 0 regressions. The [fourth module](STATUS.md#fourth-module-m5-in-progress) is in progress and remains outside linked totals. Its whole population is written and accounted against one snapshot (the [breakdown](STATUS.md#fourth-module-m5-in-progress) is the single source, R10), and it is compared in two clean linked builds that agree (re-run 2026-12-28 with the declarations shared with the fifth module): 333 functions (the unit's own with its 11 initializers), 97 byte-identical, 309 identical outside their relocation sites, 24 differ and 3 are not emitted by the candidate; 59 data objects, 20 byte-identical and 17 more exact outside relocations; its 20 vtables agree slot by slot. It is not complete: the build report lists it under `compared_with_open_differences`, and its exact bytes (5 488) are in ledger revision `m5-mod5` with no regression; its re-run in `m5-mod7` raised the equal object bytes from 19 469 to 19 521 without moving an exact byte, and the `m5-mod48` round closed `?SetFrame@TView` (245/250 to 250/250 outside its relocation sites) and raised `?ImageText@TStaticText` from 133/215 to 198/215, giving 19 591 equal bytes over 22 563. A [fifth module](STATUS.md#fifth-module-m5-complete) (22 functions, 2 wrappers and 8 dynamic initializers, 7 data objects), rebuilt and measured on the second site with the same counts and recorded in ledger revision `m5-mod6` (76 exact bytes gained, no regression), is **complete** in ledger revisions `m5-mod7` and `m5-mod9`: all 32 functions are identical outside their relocation sites (1 byte-identical in the link), and 5 of its 7 data objects are exact outside relocation sites (3 byte-identical). Its sole open function, the paint handler, was closed on 2026-12-28 by holding the two extents in locals with height evaluated before width; reading the neighbouring units then showed that the fifth module's eight file-scope dynamic initializers (174 bytes) had been left in the uncovered gap, and `m5-mod9` adds them: all 32 functions are identical outside their relocation sites. A sixth module, [McOS.obj](STATUS.md#sixth-complete-module-m5) (3 free functions, no data object), is complete in ledger revision `m5-mod8`: all 3 functions are identical outside their one relocation site each, 0 byte-identical in the small link; 69 approximate bytes added, no exact byte, no regression. A seventh module, [MemFile.obj](STATUS.md#seventh-complete-module-m5) (one 12-byte class, 2 functions, 5 initializers, no data object), is complete in ledger revision `m5-mod10`: all 7 functions identical outside their relocation sites, 0 byte-identical; 374 approximate bytes added, no exact byte, no regression, 102 bytes leaving the uncovered gap. An eighth module, [CDPlayer.obj](STATUS.md#eighth-complete-module-m5) (one 4-byte class, 12 functions, no data object), is complete in ledger revision `m5-mod11`: all 12 functions identical outside their relocation sites, 0 byte-identical; 193 approximate bytes added, no exact byte, no regression, the uncovered gap unchanged. A ninth module, [DisclaimerDialog.obj](STATUS.md#ninth-complete-module-m5) (one 116-byte dialog class, 6 functions, 8 initializers, 3 data objects), is complete in ledger revision `m5-mod12`: all 14 functions identical outside their relocation sites, 1 byte-identical, 56 exact bytes gained, 580 approximate bytes added, no regression, the uncovered gap down by 203 bytes. A tenth module, [SplitDialog.obj](STATUS.md#tenth-complete-module-m5) (5 initializers, 3 virtual methods, no data object), is complete in ledger revision `m5-mod13`: all 8 functions identical outside their relocation sites, 0 byte-identical; 475 approximate bytes added, no exact byte, no regression, the uncovered gap down by 102 bytes. An eleventh module, [Sioux.obj](STATUS.md#eleventh-complete-module-m5) (one dialog class, 2 named log functions, 1 initializer, 1 destructor wrapper, 1 zero-initialised BSS object), is complete in ledger revision `m5-mod14`: all 5 functions identical outside their relocation sites, 0 byte-identical; 215 approximate bytes added, no exact byte, no regression, the uncovered gap down by 36 bytes. A twelfth module, [SiouxDialog.obj](STATUS.md#twelfth-complete-module-m5) (one dialog class with a CListBox member, 8 functions, 4 data objects), is complete in ledger revision `m5-mod15`: all 8 functions identical outside their relocation sites, 1 byte-identical (`OnOK`), 59 exact bytes gained (1 code, 27 authored data, 31 padding/filler), 733 approximate bytes added, no regression, the uncovered gap down by 41 bytes. A thirteenth module, [McResFile.obj](STATUS.md#thirteenth-complete-module-m5) (a resource-file class, 14 functions, 7 data objects), is complete in ledger revision `m5-mod16`: all 14 functions identical outside their relocation sites, 1 byte-identical (the 16-byte constructor), 52 exact bytes gained (16 code, 16 padding/filler, 20 data), 703 approximate bytes added, no regression, the uncovered gap down by 190 bytes. A fourteenth module, [UMockBattle.obj](STATUS.md#fourteenth-complete-module-m5) (two free stubs, no data object), is complete in ledger revision `m5-mod17`: both functions byte-identical (4 bytes), 48 exact bytes gained (4 code, 44 padding/filler), no approximate byte, no regression, the uncovered gap down by 44 bytes. A fifteenth module, [UFuzzy.obj](STATUS.md#fifteenth-complete-module-m5) (two serializable fuzzy-logic classes, 17 functions, 6 data objects), is complete in ledger revision `m5-mod18`: all 17 functions identical outside their relocation sites, 3 byte-identical, 196 exact bytes gained (105 code, 20 data, 71 padding/filler), 908 approximate bytes added, no regression, the uncovered gap down by 71 bytes. A sixteenth module, [WSoundPlayer.obj](STATUS.md#sixteenth-complete-module-m5) (sound-player methods, 20 functions, no on-disk data object), is complete in ledger revision `m5-mod19`: all 20 functions identical outside their relocation sites, 7 byte-identical (96 bytes), 240 exact bytes gained (96 code, 144 padding/filler), 601 approximate bytes added, no regression, the uncovered gap down by 212 bytes. A seventeenth module, [Wave.obj](STATUS.md#seventeenth-complete-module-m5) (12 wave-file helper functions, no data object), is complete in ledger revision `m5-mod20`: all 12 functions identical outside their relocation sites, 0 byte-identical (every function carries a relocation-dependent call or import address), no exact byte, 2,316 approximate bytes added, no regression, the uncovered gap unchanged. An eighteenth module, [UIcon.obj](STATUS.md#eighteenth-complete-module-m5) (two picture-derived classes, 18 functions, 6 data objects), is complete in ledger revision `m5-mod21`: all 18 functions identical outside their relocation sites, 2 byte-identical (55 bytes), 119 exact bytes gained (55 code, 41 padding/filler, 23 data), 2,146 approximate bytes added, no regression, the uncovered gap down by 56 bytes. A nineteenth module, [UBehaviorClasses.obj](STATUS.md#nineteenth-complete-module-m5) (three behavior classes, 20 functions, 9 data objects), is complete in ledger revision `m5-mod22`: all 20 functions identical outside their relocation sites, 0 byte-identical (every function has a relocation-dependent address), 58 exact data bytes gained (the three class-name strings), 1,553 approximate bytes added, no regression, the uncovered gap unchanged. A twentieth module, [UGameWindow.obj](STATUS.md#twentieth-complete-module-m5) (two window classes and a keyboard helper, 37 functions, 7 file-backed data objects), is complete in ledger revision `m5-mod23`: all 37 functions identical outside their relocation sites, 4 byte-identical (56 bytes), 232 exact bytes gained (56 code, 120 padding/filler, 56 data), 3,219 approximate bytes added, no regression, the uncovered gap down by 333 bytes. A twenty-first module, [WBlitMask.obj](STATUS.md#twenty-first-complete-module-m5) (one mask class, 6 functions, no data object), is complete in ledger revision `m5-mod24`: all 6 functions identical outside their relocation sites, 0 byte-identical, no exact byte, 663 approximate bytes added, no regression, the uncovered gap down by 102 bytes. A twenty-second module, [DibPalette.obj](STATUS.md#twenty-second-complete-module-m5) (one palette class, 16 functions, 4 data objects), is complete in ledger revision `m5-mod25`: all 16 functions identical outside their relocation sites, 0 byte-identical, 90 exact data bytes gained (the three strings), 2,590 approximate bytes added, no regression, the uncovered gap unchanged. A twenty-third module, [UDefenseMinister.obj](STATUS.md#twenty-third-complete-module-m5) (six minister classes, 50 functions, 18 data objects), is complete in ledger revision `m5-mod26`: all 50 functions identical outside their relocation sites, 0 byte-identical, 102 exact data bytes gained (six class-name strings), 3,844 approximate bytes added, no regression, the uncovered gap unchanged. A twenty-fourth module, [USoundPlayer.obj](STATUS.md#twenty-fourth-complete-module-m5) (sound-player core, 16 functions, 6 data objects), is complete in ledger revision `m5-mod27`: all 16 functions identical outside their relocation sites, 0 byte-identical, 111 exact data bytes gained (priority table and two strings), 1,974 approximate bytes added, no regression, the uncovered gap down by 24 bytes. A twenty-fifth module, [SoundPlayer.obj](STATUS.md#twenty-fifth-complete-module-m5) (concrete sound-player methods, 18 functions, 3 string data objects), is complete in ledger revision `m5-mod28`: all 18 functions identical outside their relocation sites, 4 byte-identical (344 bytes), 499 exact bytes gained (344 code, 104 padding/filler, 51 data), 1,109 approximate bytes added, no regression, the uncovered gap down by 283 bytes. A twenty-sixth module, [UTask.obj](STATUS.md#twenty-sixth-complete-module-m5) (four task classes, 41 functions, 13 data objects), is complete in ledger revision `m5-mod29`: all 41 functions identical outside their relocation sites, 8 byte-identical (341 bytes), 2,254 exact bytes gained (341 code, 219 padding/filler, 1,694 data), 3,061 approximate bytes added, no regression, the uncovered gap down by 219 bytes. A twenty-seventh module, [UTurnSummary.obj](STATUS.md#twenty-seventh-complete-module-m5) (three summary classes, 16 functions, six data objects), is complete in ledger revision `m5-mod30`: all 16 functions identical outside their relocation sites, 1 byte-identical (106 bytes), 200 exact bytes gained (106 code, 38 padding/filler, 56 data), 3,527 approximate bytes added, no regression, the uncovered gap down by 38 bytes. A twenty-eighth module, [UDevViews.obj](STATUS.md#twenty-eighth-complete-module-m5) (three development-view classes, 19 functions, nine data objects), is complete in ledger revision `m5-mod31`: all 19 functions identical outside their relocation sites, 1 byte-identical (the 1-byte `Hilite`), 65 exact bytes gained (1 code, 15 padding/filler, 49 data), 4,870 approximate bytes added, no regression, the uncovered gap down by 25 bytes. A twenty-ninth module, [DirectPlay.obj](STATUS.md#twenty-ninth-complete-module-m5) (DirectPlay wrapper, 32 functions, three data objects), is complete in ledger revision `m5-mod32`: all 32 functions identical outside their relocation sites, 6 byte-identical (157 bytes), 363 exact bytes gained (157 code, 115 padding/filler, 91 data), 4,244 approximate bytes added, no regression, the uncovered gap down by 115 bytes. A thirtieth module, [ULanguageMgr.obj](STATUS.md#thirtieth-complete-module-m5) (language manager, 15 functions, seven data objects), is complete in ledger revision `m5-mod33`: all 15 functions identical outside their relocation sites, 1 byte-identical (29 bytes), 90 exact bytes gained (29 code, 19 padding/filler, 42 data), 3,445 approximate bytes added, no regression, the uncovered gap down by 19 bytes. A thirty-first module, [WMovie.obj](STATUS.md#thirty-first-complete-module-m5) (movie-view class, 16 functions, three data objects), is complete in ledger revision `m5-mod34`: all 16 functions identical outside their relocation sites, 1 byte-identical (3 bytes), 43 exact bytes gained (3 code, 29 padding/filler, 11 data), 1,574 approximate bytes added, no regression, the uncovered gap down by 131 bytes. A thirty-second module, [win_cd.obj](STATUS.md#thirty-second-complete-module-m5) (Windows CD-audio wrapper, 15 functions, two data objects), is complete in ledger revision `m5-mod35`: all 15 functions identical outside their relocation sites, 1 byte-identical (3 bytes), 28 exact bytes gained (3 code, 13 padding/filler, 12 data), 1,115 approximate bytes added, no regression, the uncovered gap down by 13 bytes. A thirty-third module, [Splash.obj](STATUS.md#thirty-third-complete-module-m5) (splash-window class, 21 functions, six data objects), is complete in ledger revision `m5-mod36`: all 21 functions identical outside their relocation sites, 0 byte-identical in the link, 58 exact data bytes gained (two strings and a constant pool), 1,828 approximate bytes added, no regression, the uncovered gap down by 174 bytes. A thirty-fourth module, [UTechEffects.obj](STATUS.md#thirty-fourth-complete-module-m5) (Tech effect lookup and table initializer, 123 functions, no file-backed data object), is complete in ledger revision `m5-mod37`: all 123 functions identical outside their relocation sites, 1 byte-identical (5 bytes), 32 exact bytes gained (5 code, 27 padding/filler), 23,383 approximate bytes added, no regression, the uncovered gap down by 23,382 bytes. A thirty-fifth module, [UDisplayMgr.obj](STATUS.md#thirty-fifth-complete-module-m5) (three display classes, 38 functions, 13 data objects), is complete in ledger revision `m5-mod38`: all 38 functions identical outside their relocation sites, 2 byte-identical (4 bytes), 180 exact bytes gained (4 code, 60 padding/filler, 116 data), 3,102 approximate bytes added, no regression, the uncovered gap down by 255 bytes. A thirty-sixth module, [FakeDialogs.obj](STATUS.md#thirty-sixth-complete-module-m5) (twelve dialog classes, 67 functions, 36 data objects), is complete in ledger revision `m5-mod39`: all 67 functions identical outside their relocation sites, 10 byte-identical (38 bytes), 560 exact bytes gained (38 code, 282 padding/filler, 240 data), 5,085 approximate bytes added, no regression, the uncovered gap down by 322 bytes. A thirty-seventh module, [UPictureClasses.obj](STATUS.md#thirty-seventh-complete-module-m5) (six picture classes, 49 functions, 18 data objects), is complete in ledger revision `m5-mod40`: all 49 functions identical outside their relocation sites, 3 byte-identical (85 bytes), 264 exact bytes gained (85 code, 75 padding/filler, 104 data), 6,033 approximate bytes added, no regression, the uncovered gap down by 105 bytes. A thirty-eighth module, [CheatDialogs.obj](STATUS.md#thirty-eighth-complete-module-m5) (ten dialog classes, 62 functions, 28 data objects), is complete in ledger revision `m5-mod41`: all 62 functions identical outside their relocation sites, 3 byte-identical (9 bytes), 272 exact bytes gained (9 code, 71 padding/filler, 192 data), 6,523 approximate bytes added, no regression, the uncovered gap down by 76 bytes. A thirty-ninth module, [UTestDialogs.obj](STATUS.md#thirty-ninth-complete-module-m5) (eight dialog/cluster classes, 43 functions, 25 data objects), is complete in ledger revision `m5-mod42`: all 43 functions identical outside their relocation sites, 1 byte-identical (1 byte), 222 exact bytes gained (1 code, 31 padding/filler, 190 data), 9,228 approximate bytes added, no regression, the uncovered gap down by 76 bytes. A fortieth module, [UMultiCountry.obj](STATUS.md#fortieth-complete-module-m5) (five proxy classes, 80 functions, 15 data objects), is complete in ledger revision `m5-mod43`: all 80 functions identical outside their relocation sites, 28 byte-identical (70 bytes), 898 exact bytes gained (70 code, 746 padding/filler, 82 data), 7,483 approximate bytes added, no regression, the uncovered gap down by 931 bytes. A forty-first module, [ResourceMgr.obj](STATUS.md#forty-first-complete-module-m5) (resource manager and `CMap` methods, 41 functions, 8 data objects), is complete in ledger revision `m5-mod44`: all 41 functions identical outside their relocation sites, 8 byte-identical (318 bytes), 687 exact bytes gained (318 code, 258 padding/filler, 111 data), 7,752 approximate bytes added, no regression, the uncovered gap down by 258 bytes. A forty-second module, [UAmbit.obj](STATUS.md#forty-second-complete-module-m5) (application/document/command classes, 52 functions, 11 data objects), is complete in ledger revision `m5-mod45`: all 52 functions identical outside their relocation sites, 7 byte-identical (34 bytes), 330 exact bytes gained (34 code, 190 padding/filler, 106 data), 4,359 approximate bytes added, no regression, the uncovered gap down by 585 bytes. A forty-third module, [UArmyViews.obj](STATUS.md#forty-third-complete-module-m5) (army/civilization roster views, 82 functions, 36 data objects), is complete in ledger revision `m5-mod46`: all 82 functions identical outside their relocation sites, 10 byte-identical (346 bytes), 677 exact bytes gained (346 code, 121 padding/filler, 210 data), 16,159 approximate bytes added, no regression, the uncovered gap down by 290 bytes. A forty-fourth module, [UPageView.obj](STATUS.md#forty-fourth-complete-module-m5) (page views and text lines, 47 functions, 16 data objects), is complete in ledger revision `m5-mod47`: all 47 functions identical outside their relocation sites, 13 byte-identical (1,073 bytes), 1,625 exact bytes gained (1,073 code, 495 padding/filler, 57 data), 2,822 approximate bytes added, no regression, the uncovered gap down by 500 bytes. The second site's remeasurement corrected two readings of the maintainer's (the inclusive data count and the order of two entries in the message map, since fixed).
- [x] **R1, R3–R8** The [initial review](PLAN.md#open-review-issues-for-m5) fixes were verified. The first rerun of the three published build reports and the evidence reports left totals unchanged ([STATUS.md](STATUS.md#build-report-m5-c3)).
- [x] **R2 / R9** Reopened at `b604bb2` and closed 2026-12-27: duplicate detection no longer depends on the order of the inputs ([acceptance tests](PLAN.md#follow-up-review) pass for every permutation); the three published build reports were produced again and are identical apart from the tool version.
- [x] **R10** Done 2026-12-27: the fourth module's counts are reconciled against the analyzer's listing of its whole extent and published as one mutually exclusive [breakdown](STATUS.md#fourth-module-m5-in-progress) (no unknowns left in it; the unit's functions are all written).
- [x] **R11** Done 2026-12-27: the build report counts a module as complete only when every compared function is identical to the target outside its relocation sites and nothing is missing; a module that falls short is listed with its counts ([PLAN.md](PLAN.md#follow-up-review)).

### Runtime readiness

Use the [assessment rules](PLAN.md#runtime-readiness) and update
[status](STATUS.md#runtime-readiness). Keep paths, logs and binaries private.

- [x] **RT1** Inventory available builds by source revision, artifact digest,
  entry point owner and included modules. Identify the most integrated
  artifact. If there are only separate hosts, record that finding and the
  missing prerequisite for an application check. Done 2026-12-27 from the kept
  artifacts ([status](STATUS.md#runtime-readiness)): seventy-two module test hosts
  exist (the fifth, sixth, seventh, eighth, ninth, tenth, eleventh, twelfth, thirteenth, fourteenth, fifteenth, sixteenth, seventeenth, eighteenth, nineteenth, twentieth, twenty-first, twenty-second, twenty-third, twenty-fourth, twenty-fifth, twenty-sixth, twenty-seventh, twenty-eighth, twenty-ninth, thirtieth, thirty-first, thirty-second, thirty-third, thirty-fourth and thirty-fifth modules' pairs added on 2026-12-28, the thirty-sixth on 2026-12-29, the thirty-seventh on 2026-12-29, the thirty-eighth on 2026-12-29, the thirty-ninth on 2026-12-29, the fortieth on 2026-12-29, the forty-first on 2026-12-29, the forty-second on 2026-12-29, the forty-third on 2026-12-29, the forty-fourth on 2026-12-30), two clean builds for each of the forty-four
  compared modules, each
  linking one candidate unit (the fourth also a unit of header members), one
  host unit that provides the entry function, the static class library and
  the run-time. Their digests equal the build
  digests recorded in the module summaries. There is no integrated host and
  no application candidate; the entry function is the host's own in every
  build. Missing prerequisite for an application check: a candidate whose
  entry function is the program's own.
- [x] **RT2** Reconcile placeholder counts by host and candidate. Separate
  generated bodies from marked stand-ins and record whether each tested
  behavior reached a placeholder. Leave reachability unknown without
  evidence. Done 2026-12-27 ([status](STATUS.md#runtime-readiness)): the
  published count for the third host was the total over three source files;
  the host itself holds 122 empty or constant-returning bodies (96 and 26)
  and 7 functions with bodies, 15 further empty bodies are inline
  declarations of the shared header (2 of them compared members) and 4 are
  the candidate's own verified members; the fourth host holds 94. The first
  and second hosts hold 7 and 8 stand-ins, the fifth 305, the sixth, seventh, eighth, ninth, tenth, eleventh, twelfth, thirteenth, fourteenth, fifteenth, sixteenth, seventeenth, eighteenth, nineteenth, twentieth, twenty-first, twenty-second, twenty-third, twenty-fourth, twenty-fifth, twenty-sixth, twenty-seventh, twenty-eighth, twenty-ninth, thirtieth, thirty-first, thirty-second, thirty-third, thirty-fourth, thirty-fifth, thirty-sixth, thirty-seventh, thirty-eighth, thirty-ninth, fortieth, forty-first, forty-second, forty-third and forty-fourth 0, 0, 10, 4, 0, 2, 1, 3, 0, 6, 18, 0, 158, 309, 171, 0, 0, 18, 45, 1, 68, 231, 181, 5, 10, 163, 1, 6, 0, 213, 1, 178, 10, 312, 286, 4, 205, 400 and 243. Whether a tested
  behavior reached a placeholder at run time is unknown: no host was run.
  Statically, the candidate's code refers to 2, 0, 10, 30, 13, 0, 0, 10, 2, 0, 2, 1, 4, 0, 0, 17, 0, 15, 8, 16, 1, 0, 12, 10, 6, 9, 15, 27, 2, 6, 11, 1, 8, 0, 30, 1, 44, 10, 9, 29, 12, 37, 55 and 20 stand-ins,
  and 12 of 38, 6 of 17, 224 of 290, 112 of 1 766, 7 of 68, 0 of 0, 0 of 0, 0 of 0, 3 of 56, 0 of 0, 0 of 0, 0 of 108, 0 of 0, 0 of 0, 11 of 25, 0 of 0, 0 of 0, 224 of 238, 37 of 61, 226 of 245, 0 of 0, 0 of 15, 31 of 89, 46 of 56, 0 of 0, 46 of 90, 383 of 427, 334 of 360, 0 of 0, 12 of 25, 109 of 116, 0 of 0, 0 of 48, 0 of 0, 144 of 185, 0 of 696, 655 of 708, 27 of 724, 899 of 962, 844 of 920, 0 of 15, 49 of 79, 876 of 948 and 385 of 442 vtable
  slots of its classes hold stand-ins; the twelfth's, sixteenth's and twenty-eighth's entry functions each call one stand-in directly and the forty-third's entry function calls six stand-ins directly (the forty-fourth's calls none directly), no other entry function calls one directly.
- [ ] **RT3** For an identified candidate, record environment, scenario,
  expected result, observed result and first blocker for each runtime check.
  Distinguish application behavior from host behavior. Leave unattempted
  checks unverified and retain failures. Blocked: no candidate is
  identified (RT1). Running a module host would observe the host's own
  behavior, not the application's.
- [ ] **RT4** Have a second person repeat each claimed success using the
  same artifact digest and scenario. Record the environment and any
  disagreement before marking that behavior independently verified.

### M6 · Final verification

- [ ] **V1** Freeze the revision, toolchain, local input manifest and clean-build procedure. Confirm the reference is only used for comparison.
- [ ] **V2** Verify identical lengths, SHA-256 digests and raw bytes in two clean builds from separate checkouts.
- [ ] **V3** Obtain independent reproduction and record the evidence. Keep this item pending until verified. Return any mismatch to its owning stage.
