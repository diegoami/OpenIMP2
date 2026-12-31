# OpenIMP2 matching roadmap

The goal is a **full matching decompilation** of one pinned Windows GOG executable of *Imperialism II*. Keep the original target fixed. A port, a bot, a playable approximation and a successful launch each answer different questions. None establishes a match.

## Definition of done

1. **Source completeness.** Every game-owned code and data region has a documented source or build origin. Account for startup code, libraries, resources and linker output separately. No unknown ranges, placeholders, linked slices of the reference executable or disguised byte copies remain.
2. **Exact output.** A clean build produces an executable of the same length and SHA-256 as the reference. An unfiltered byte comparison finds zero differences across the entire file, including headers, padding, resources and any trailing data. Keep the reference executable out of the build inputs. It is the comparison oracle.
3. **Independent reproduction.** Repeat from a separate clean checkout with declared inputs and a pinned toolchain. Record both results and the exact revision. An independent verifier must be able to repeat the procedure.

Report source coverage and whole-file identity separately. Even a single unexplained byte keeps the exact-match goal open. If a proprietary input is unavailable or a difference is unavoidable, state the limitation and retain the failing result. Never redefine the target to make it pass.

## Sequence

| Stage | Deliverable | Evidence to advance |
| --- | --- | --- |
| M1 | Reference build and baseline | Reproducible inventory and analysis report, issues #1–#7 |
| M2 | Reproducible build and comparison tools | Two clean fixture builds agree and a deliberate change fails |
| M3 | First verified match | A complete source-built function matches its target bytes twice |
| M4 | First complete module | All its functions and data are accounted for in the linked output |
| M5 | Whole-program coverage | Every region is classified and all game code is source-built |
| M6 | Full matching decompilation | Two clean builds meet every condition above |

Work on independent tasks whenever their inputs are ready. **Continue past issue #7 automatically.** The [execution checklist](TASKS.md) covers every stage. Reuse verified results across sessions.

## M1 · Decompilation feasibility

The first deliverable is a reproducible assessment for one identified Windows build. The installation can differ by release, language or local patches. Treat the assumed GOG location, presence of the map and any version numbers as hypotheses until checked.

### Execution order

Start with #1. The table gives a suggested sequence. If a tool or input is missing, work on the next ready issue. The [offline checklist](TASKS.md) mirrors the initial acceptance criteria. GitHub holds subsequent changes.

| Issue | Outcome | Requires |
| --- | --- | --- |
| [#1](https://github.com/diegoami/OpenIMP2/issues/1) | Identify the installed GOG build and inventory its research inputs | Ready |
| [#6](https://github.com/diegoami/OpenIMP2/issues/6) | Check that research artifacts stay private on Windows and Linux | Ready |
| [#5](https://github.com/diegoami/OpenIMP2/issues/5) | Separate evidence for names, types, compilation and binary comparison | Ready |
| [#2](https://github.com/diegoami/OpenIMP2/issues/2) | Measure what the local linker map can establish | 1 |
| [#3](https://github.com/diegoami/OpenIMP2/issues/3) | Establish a repeatable local decompiler baseline | 1 |
| [#4](https://github.com/diegoami/OpenIMP2/issues/4) | Audit the reported symbol coverage against the measured build | 2, 3 |
| [#7](https://github.com/diegoami/OpenIMP2/issues/7) | Produce the first reproducible decompilation feasibility report | 1, 2, 3, 4, 5, 6 |

### How to interpret evidence

**Build identity.** Select the actual game executable explicitly. Keep the installation read-only. Link local observations to its digest and byte size. A change of digest starts a new record. Date fields and filenames alone are weak evidence.

**Map provenance.** [The HD project's report](https://github.com/skaldic/imperialism2-hd#decompilation-tooling) describes a January 1999 map and a June 1999 executable. Check whether the installed pair supports that account. A map entry may refer to a different build or share an address with another label. Without a usable map, report that finding and continue with the independent analysis baseline.

**Measurement.** Define the population before reporting a fraction. Record the tool version, settings, exclusions and how imports, thunks, aliases, errors and timeouts are handled. Count unique eligible functions once. Keep the raw data private.

| Measure | Evidence required | Initial result |
| --- | --- | --- |
| Analysis coverage | Successful decompiler results over eligible inputs, plus failure counts | Unknown |
| Name attribution | Unique candidates over eligible functions, with ambiguous cases separate | Unknown |
| Name confidence | Independently corroborated candidates over the sample checked, with sampling method | Unknown |
| Type evidence | Observations supporting each proposed type, plus unresolved conflicts | Unknown |
| Compilation | Reproducible compiler result for a declared scope | Untested |
| Binary comparison | Defined comparison scope, build settings and difference report | Untested |

Each row stands alone. A percentage of proposed names says nothing about the share of code that compiles or matches. Avoid a combined completion percentage. Use a self-authored toy example to validate reporting machinery. Keep its results separate from commercial build observations.

### M1 checkpoint

A second owner can repeat the checks with their own copy and identify whether differences come from input versions, tools or unresolved assumptions. The report states what is known, what could not be measured and what evidence would change the conclusion. Missing evidence is a valid result. No target percentage is required.

Record the report, remaining uncertainties and the next ready task. Proceed to M2 in the same session. An absent map affects name attribution, not the ability to test the build and comparison tools.

## M2 · Reproducible build and comparison tools

Record the executable format, architecture, toolchain hypotheses and confidence in each assumption. Pin the compiler, linker, SDK, libraries, options, environment and build commands used for each experiment. Keep separate records for each configuration. Confirm the tools are available under appropriate terms.

Use a self-authored multi-file fixture to demonstrate repeatable clean builds and a comparator that detects a changed byte, a length change and a missing input. The report should show raw offsets and counts privately and emit a small aggregate summary for review. A relocation-aware or normalized comparison can help explain a difference. Only raw equality earns exact credit.

## M3 · First verified function

Choose a bounded, well-identified function from the supplied local target. Require evidence for its boundaries, calling convention, types and data dependencies. Track source revision, target range, build configuration, actual size and comparison outcome together. Validate the entire range in the linked image. A promising disassembly or an object-file similarity score is intermediate evidence.

A clean repeat must confirm the same exact bytes. Keep failed attempts and unresolved dependencies in the private work log. Turn the successful check into a regression test that runs locally against the pinned target.

## M4 · First complete module

Use a coherent group of functions with well-supported boundaries. Record shared declarations, global data, ownership of constants, references and dependencies between units. Where boundaries are inferred, mark the inference and record the evidence. Include difficult functions and anonymous ranges in the denominator.

Compare the linked module as a whole. Recheck every previously verified range whenever a shared declaration, compiler setting or link input changes. Record the first regressing change and resolve it before expanding the scope. Keep a module open while any code or data in its scope is unaccounted for.

## M5 · Whole-program coverage

Repeat the module cycle, prioritizing shared dependencies that block several units. Maintain an interval map covering the complete on-disk executable. Account separately for executable code, read-only and writable data, imports, startup, runtime libraries, relocation records, resources, headers, alignment and trailing bytes. Track zero-initialized memory separately from on-disk bytes.

For each build, report exact functions over known functions, exact unique code bytes over target code bytes, modules complete, unresolved ranges, regressions and total differing file bytes. State how each denominator was obtained. Count shared ranges once. Unknown bytes remain visible even if every named function matches. Keep generated and vendor inputs separate from game-owned source coverage.

### Runtime readiness

Maintain a [runtime assessment](STATUS.md#runtime-readiness) alongside
the M5 coverage report. Answer two questions separately. Is there one
integrated executable? What has someone observed that exact build do?
Start with [RT1–RT4](TASKS.md#runtime-readiness) and update the assessment
when the candidate or the available evidence changes.

Distinguish a module test host, an integrated test host and a standalone
application candidate. Record which provides the entry point and which
behaviors depend on placeholders. A host that creates its own window
demonstrates only the host's behavior. Record startup, window response,
menu interaction, a gameplay action and clean exit separately.

Use **unverified** for missing observations, **blocked** for a documented
prerequisite, **failed** for an attempted check that missed its expected
result and **observed** for a recorded success. Mark a result **independently
verified** only after a second person repeats the check on the identified
build. Retain prior results under their own build IDs. Runtime observations
do not confer exact-match credit or change the M6 criteria.

### Open review issues for M5

Review baseline `1e3de5b` (2026-12-27). These are local issue IDs.
The initial fixes left published totals unchanged. The review at
`b604bb2` reopened R2 (tracked as R9) and asked for the fourth module's
counts to be reconciled (R10); both are verified in the
[follow-up review](#follow-up-review), together with a completeness rule for
the module count that reporting the fourth unit brought to light (R11).

- [x] **R1 · High · Bind regression evidence to the report.**
  In `tools/build_report.py`, two ledgers for the same *other* executable
  passed comparison and returned measured regressions for a report on the
  fixture target. Even the current ledger revision could differ from the
  requested revision. Check both ledger targets against the classification
  (digest and size). Define the relationship between source and ledger
  revisions and reject unexplained mismatches. In `tests/test_build_report.py`,
  cover a foreign pair of equal size, a stale current revision and a valid
  pair. Invalid CLI inputs must exit 2 without publishing a report. With
  neither ledger, regressions must remain unknown.
  Verified 2026-12-27: both ledgers must carry the classification's digest
  and size; the current ledger must be the revision named by `--revision`,
  which is required with a pair; the previous ledger must be another
  revision. Each violation exits 2 before a report is written.

- [x] **R2 · High · Count distinct modules and independent builds.**
  Giving the same synthetic summary two labels changed 10/29 exact functions
  to 20/58 and one module to two. The CLI test also counts one file supplied
  twice under one label as two clean builds. Separate module identity, build
  identity and display label. Reject or deduplicate repeated evidence, flag
  conflicting summaries and report unverified independence when identifiers
  are missing. Test repeated paths, aliases, two independent builds of one
  module and distinct modules with identical counts. Equal totals alone
  establish neither identity nor independence. Recheck earlier reports
  after R1 and R2 and document any changes in [status](STATUS.md).
  Verified 2026-12-27, first fix: the label is the module's identity and
  unlabeled summaries form one module; one file is one build through any
  path, alias or link, and a repeated file or build identifier is refused,
  as is one module identifier under two labels. `tools/module_evidence.py`
  now writes an identity block (digests of the module's scope, the object and
  the linked image); with it the report states distinct build identifiers,
  without it `unverified` and that identity rests on the labels.
  **Reopened** by the independent review through `b604bb2` as [R9](#follow-up-review):
  those tests covered repeated files, aliases, links and a module identifier
  under two labels, but missed repeated evidence when several modules share a
  linked image: the registry of build identifiers kept the first label an
  identifier had been seen under, so three files sharing one identifier under
  the labels A, B, B passed as two builds of B while B, B, A was refused.
  Verified 2026-12-27, second fix: an identifier is registered per label and
  every rule is checked against all items, so the outcome does not depend on
  the order of the inputs. `test_the_result_does_not_depend_on_the_order_of_the_inputs`
  runs every rejection rule (a repeated identifier, a file under two labels,
  a module under two labels, two modules under one label, disagreeing builds)
  and two valid sets through every permutation; the CLI test supplies three
  files in three orders and expects exit 2 without a report. The three
  published build reports (`m5-c2`, `m5-mod3`, `m5-mod4`) were produced again
  with the corrected tool: identical apart from the tool version, because no
  published report repeats an identifier under one label.

- [x] **R3 · High · Cover nested environment files in the index audit.**
  Git ignores `nested/.env`, but `tools/audit_tracked.py` returns no path
  finding for it. Match the basename at any depth. Force-add an invented
  plain-text example in the temporary repository in `tests/test_audit.py`.
  Require exit 1 and a path-only finding in text and JSON, with a clean
  control. Close the fixture's append handle before invoking Git to clear
  the observed `ResourceWarning`.
  Verified 2026-12-27: the basenames `.env` and `.env.*` are private at any
  depth, as the `.gitignore` patterns are; the fixture closes its handle and
  the test records `ResourceWarning`s to keep it so.

- [x] **R4 · Medium · Align contributor guidance with measured status.**
  The README still describes one modern-compiler match and an unavailable
  original toolchain. [Status](STATUS.md) records three modules built with
  VC 5.0 SP3. Update the introduction, distinguish historical results from
  current tool availability and link to the live counts. Scope the C2
  checklist's seven stand-ins to the first two modules and point to the
  separate third-host audit. Keep module accounting distinct from exact
  matches and whole-file verification.
  Verified 2026-12-27: the README's introduction states the current tool
  (VC 5.0 with the SP3 linker, available since December 2026), the three
  complete modules and their exact matches as separate counts with a link
  to the live figures, and marks the modern-compiler match as historical;
  the C2 checklist scopes its seven stand-ins to the first two modules and
  points to the third module's own input audit in the status page.

### Additional review issues for comparison and evidence

Reproduced with temporary synthetic inputs at `1e3de5b`. Prioritize R5
and R6 before running comparisons on retained inputs. R7 and R8 can be
tested independently of the M5 module work.

- [x] **R5 · High · Preserve both comparator inputs.**
  In `tools/compare_bytes.py`, setting `--out` to the reference path
  replaced the reference with JSON and returned the ordinary difference
  code 1. Reject output paths that refer to either input before writing.
  In `tests/test_evidence.py`, exercise both paths, relative aliases and
  filesystem links where supported. Expect exit 2 and unchanged input
  bytes in every rejected case. A separate report path must still work.
  Verified 2026-12-27: the report path is compared with both inputs by file
  identity (aliases, symbolic and hard links) and by resolved path (a parent
  folder that does not exist yet), before anything is read or written.

- [x] **R6 · High · Read the pinned fingerprint before storing results.**
  In `tools/fingerprint.py`, when `--compare` names the digest-derived
  output path, a missing pin was created and reported as IDENTICAL.
  Comparing against an existing labeled pin also erased its label.
  Load and validate the pin before writing anything. Preserve it byte
  for byte even if the output resolves to the same file. Extend
  `tests/test_inputs.py` with missing and malformed pins (exit 2),
  an unchanged labeled pin (0) and a conflicting pin (3). Assert that
  a missing pin stays absent and existing pins remain unchanged.
  Verified 2026-12-27: `--compare` loads and validates the manifest before the
  executable is read or anything is stored; a missing, unreadable or malformed
  manifest exits 2 and nothing is written. A stored manifest is never modified
  by a later run: a first record is written once, and a run whose label differs
  says so instead of replacing it. Retained inputs: the pinned executable is
  byte-identical to its manifest; that manifest's free-text label is `null` and
  no earlier copy exists, so a label lost to the former behaviour cannot be
  restored or ruled out. Its identity fields depend only on the file bytes and
  are unaffected.

- [x] **R7 · Medium · Count unmatched zero bytes in raw comparisons.**
  Comparing one byte with the same byte followed by two zeros returned
  `identical=false` but zero differing bytes and no offsets. In
  `tools/compare_bytes.py`, count every position beyond the shorter
  input as different. Test both directions in `tests/test_evidence.py`.
  Expect two differences at offsets 1 and 2, one half-open run [1, 3)
  and exit 1. Also cover an empty input and a run that crosses the
  read buffer boundary and continues into the unmatched tail.
  Verified 2026-12-27: every position beyond the shorter input is a
  difference, whatever the longer file holds there, merged into one run with
  a difference that reaches the end of the shorter input. No published
  measurement compares files of different lengths; the fixture comparison
  of M2 compares equal lengths.

- [x] **R8 · Medium · Reject conflicting evidence on report load.**
  In `tools/evidence.py`, reversing two records for the same measure
  changed the loaded result from failed to verified. `Report.from_dict`
  silently keeps the last record. Reject conflicting duplicates with
  `EvidenceError` in either order. Define how identical repeats are
  handled and test both cases in `tests/test_evidence.py`. Preserve
  round trips for reports with distinct measures.
  Verified 2026-12-27: `Report.from_dict` validates the report's schema,
  build, revision and record list, keeps one of several identical records
  of a measure and drops the repeats, and raises `EvidenceError` for
  records of one measure that differ, in either order. The six stored
  evidence reports load and round-trip.

### Follow-up review

- [x] **R9 · High · Make duplicate detection independent of input order (R2).**
  At `b604bb2`, three distinct summary files for modules A, B and B
  shared one linked image digest. `tools/build_report.py` accepted A,B,B
  and credited B with two distinct builds. B,B,A raised an error.
  The lookup remembers only the first label for each digest.
  In `tests/test_build_report.py`, require rejection in every permutation
  of the three files. Accept A and B sharing the image once each, and
  accept a second B build with a different digest. Retain the global
  check for repeated files. Recheck published reports and record any
  changes or confirm that totals are unchanged.
  Verified 2026-12-27: `tests/test_build_report.py` rejects all six
  permutations of the A, B, B files and every permutation of each other
  rejection rule, and reports the same measures for every permutation of two
  valid sets (A and B sharing an image once each; B with a second build of
  another digest); the repeated-file check is global. The three published
  reports were produced again with tool version 3: identical apart from the
  tool version.

- [x] **R10 · Medium · Reconcile the fourth module's progress counts.**
  At `b604bb2`, the C3 checklist listed 178 reproducing,
  16 differing and four unwritten functions. These figures total 198
  against 326 listed. Confirm the scope of each count and whether the
  four entries were unwritten or simply absent from compiler output.
  Check for overlaps and publish mutually exclusive counts summing to
  326 in [status](STATUS.md#fourth-module-m5-in-progress). Keep unknown
  entries explicit. The arithmetic alone cannot classify the remaining
  128. Link C3 to that breakdown so the figures have one source.
  Verified 2026-12-27: the 326 were the analyzer's 318 entries of the range
  taken at the time plus eight initializers found by their code; the earlier
  figures (178, 16, 4) were a snapshot taken while the unit was being
  written, and the 128 were functions not yet compared, not unknowns.
  Against one snapshot (the analyzer's listing of the unit's whole extent)
  the breakdown in status is mutually exclusive and complete: of the 326,
  298 reproduce in the object file outside their relocation sites, 25
  differ and 3 are not emitted by the candidate; the three are written in
  the source but absent from the compiler's output (two file-scope helpers
  whose every caller is expanded, one library constructor the image kept as
  a real call). No two entries share an address. The same snapshot gives
  the whole unit: 336 own functions (308, 25, 3) and 16 inline members of
  its header kept by other units (all reproduce). C3 and the checklist
  point at that table.

- [x] **R11 · Medium · Count a module as complete only when its functions all
  match.** Found while reporting the fourth unit, not by the reviewer:
  `tools/build_report.py` counted every module label whose clean builds agree
  as a complete module, so a unit with 24 differing functions and 3 not emitted
  would have raised the count from 3 to 4. Verified 2026-12-27: a module is
  complete when its builds agree, every compared function is identical to the
  target outside its relocation sites and nothing is missing from its object
  or linked image; otherwise it is listed under `compared_with_open_differences`
  with its counts (functions compared, identical outside relocations,
  byte-identical in the link) and not counted. The test compares three
  defective summaries (a differing function, a missing member, missing data)
  without counting them. The earlier reports are unchanged — modules complete
  1, 2 and 3 at `m5-c2`, `m5-mod3` and `m5-mod4`; at `m5-mod5` three are
  complete and the fourth is listed with 333, 308 and 97; at `m5-mod6` the fifth is
  listed with 24, 23 and 1. On 2026-12-28 the fifth module's paint handler was closed,
  and at `m5-mod7` the rule counts **four** complete modules and lists only the fourth
  (333, 308 and 97); a sixth module (three free functions, no data object) followed in
  `m5-mod8` and brings the complete count to **five**, the fourth still the only one
  listed; `m5-mod9` adds the fifth module's eight file-scope initializers, leaving the
  count at five with 32 functions in that module; a seventh module (`MemFile`, 7
  functions) followed in `m5-mod10` and brings the count to **six**, the fourth still the
  only one listed; an eighth module (`CDPlayer`, 12 functions, no data object) followed in
  `m5-mod11` and brings the count to **seven**, the fourth still the only one listed; a
  ninth module (`DisclaimerDialog`, 14 functions, three data objects) followed in
  `m5-mod12` and brings the count to **eight**, the fourth still the only one listed;
  a tenth module (`SplitDialog`, 8 functions, no data object) followed in `m5-mod13`
  and brings the count to **nine**, the fourth still the only one listed. An eleventh
  module (`Sioux`, 5 functions, one zero-initialised object) followed in `m5-mod14`
  and brings the count to **ten**, the fourth still the only one listed. A twelfth
  module (`SiouxDialog`, 8 functions, four data objects) followed in `m5-mod15`
  and brings the count to **eleven**, the fourth still the only one listed. A thirteenth
  module (`McResFile`, 14 functions, seven data objects) followed in `m5-mod16`
  and brings the count to **twelve**, the fourth still the only one listed. A fourteenth
  module (`UMockBattle`, 2 functions, no data object) followed in `m5-mod17`
  and brings the count to **thirteen**, the fourth still the only one listed. A fifteenth
  module (`UFuzzy`, 17 functions, six data objects) followed in `m5-mod18`
  and brings the count to **fourteen**, the fourth still the only one listed. A sixteenth
  module (`WSoundPlayer`, 20 functions, no data object) followed in `m5-mod19`
  and brings the count to **fifteen**, the fourth still the only one listed. A seventeenth
  module (`Wave`, 12 functions, no data object) followed in `m5-mod20` and
  brings the count to **sixteen**, the fourth still the only one listed. An eighteenth
  module (`UIcon`, 18 functions, six data objects) followed in `m5-mod21` and
  brings the count to **seventeen**, the fourth still the only one listed. A nineteenth
  module (`UBehaviorClasses`, 20 functions, nine data objects) followed in
  `m5-mod22` and brings the count to **eighteen**, the fourth still the only one listed. A twentieth
  module (`UGameWindow`, 37 functions, seven data objects) followed in
  `m5-mod23` and brings the count to **nineteen**, the fourth still the only one listed. A twenty-first
  module (`WBlitMask`, 6 functions, no data object) followed in `m5-mod24`
  and brings the count to **twenty**, the fourth still the only one listed. A twenty-second
  module (`DibPalette`, 16 functions, four data objects) followed in `m5-mod25`
  and brings the count to **twenty-one**, the fourth still the only one listed. A twenty-third
  module (`UDefenseMinister`, 50 functions, 18 data objects) followed in
  `m5-mod26` and brings the count to **twenty-two**, the fourth still the only one listed. A twenty-fourth
  module (`USoundPlayer`, 16 functions, six data objects) followed in
  `m5-mod27` and brings the count to **twenty-three**, the fourth still the only one listed. A twenty-fifth
  module (`SoundPlayer`, 18 functions, three data objects) followed in
  `m5-mod28` and brings the count to **twenty-four**, the fourth still the only one listed. A twenty-sixth
  module (`UTask`, 41 functions, 13 data objects) followed in `m5-mod29` and
  brings the count to **25**, the fourth still the only one listed. A twenty-seventh
  module (`UTurnSummary`, 16 functions, six data objects) followed in `m5-mod30`
  and brings the count to **26**, the fourth still the only one listed. A twenty-eighth
  module (`UDevViews`, 19 functions, nine data objects) followed in `m5-mod31`
  and brings the count to **27**, the fourth still the only one listed. A twenty-ninth
  module (`DirectPlay`, 32 functions, three data objects) followed in `m5-mod32`
  and brings the count to **28**, the fourth still the only one listed. A thirtieth
  module (`ULanguageMgr`, 15 functions, seven data objects) followed in `m5-mod33`
  and brings the count to **29**, the fourth still the only one listed. A thirty-first
  module (`WMovie`, 16 functions, three data objects) followed in `m5-mod34`
  and brings the count to **30**, the fourth still the only one listed. A thirty-second
  module (`win_cd`, 15 functions, two data objects) followed in `m5-mod35`
  and brings the count to **31**, the fourth still the only one listed. A thirty-third
  module (`Splash`, 21 functions, six data objects) followed in `m5-mod36`
  and brings the count to **32**, the fourth still the only one listed. A thirty-fourth
  module (`UTechEffects`, 123 functions, no file-backed data object) followed in
  `m5-mod37` and brings the count to **33**, the fourth still the only one listed. A thirty-fifth
  module (`UDisplayMgr`, 38 functions, 13 data objects) followed in `m5-mod38`
  and brings the count to **34**, the fourth still the only one listed. A thirty-sixth
  module (`FakeDialogs`, 67 functions, 36 data objects) followed in `m5-mod39`
  and brings the count to **35**, the fourth still the only one listed. A thirty-seventh
  module (`UPictureClasses`, 49 functions, 18 data objects) followed in `m5-mod40`
  and brings the count to **36**, the fourth still the only one listed. A thirty-eighth
  module (`CheatDialogs`, 62 functions, 28 data objects) followed in `m5-mod41`
  and brings the count to **37**, the fourth still the only one listed. A thirty-ninth
  module (`UTestDialogs`, 43 functions, 25 data objects) followed in `m5-mod42`
  and brings the count to **38**, the fourth still the only one listed. A fortieth
  module (`UMultiCountry`, 80 functions, 15 data objects) followed in `m5-mod43`
  and brings the count to **39**, the fourth still the only one listed. A forty-first
  module (`ResourceMgr`, 41 functions, 8 data objects) followed in `m5-mod44`
  and brings the count to **40**, the fourth still the only one listed. A forty-second
  module (`UAmbit`, 52 functions, 11 data objects) followed in `m5-mod45`
  and brings the count to **41**, the fourth still the only one listed. A forty-third
  module (`UArmyViews`, 82 functions, 36 data objects) followed in `m5-mod46`
  and brings the count to **42**, the fourth still the only one listed. A forty-fourth
  module (`UPageView`, 47 functions, 16 data objects) followed in `m5-mod47`
  and brings the count to **43**, the fourth still the only one listed.

Run the synthetic suite and tracked-file audit for each change. Keep the
report fixes separate from ongoing module work so their effects can be
reviewed independently.

## M6 · Independent verification

Freeze a candidate revision, build manifest and list of required local inputs. Verify the source and build provenance before comparing outputs. Run a clean build without using the target executable as an input. Compare against the pinned reference and repeat from a fresh checkout. Record lengths, digests, raw difference counts and the independent verification result.

Investigate the first remaining difference and return to the relevant earlier stage whenever a check fails. For example, an otherwise identical file with a differing timestamp still fails whole-file identity. Publish a concise verification record only after review. Keep binaries and private evidence local.

## Ongoing work

At each checkpoint, save the current target ID, revision, tool versions, last exact result, next unresolved range or dependency, and the next command in `.local/SESSION.md`. A typical session closes one or more verified tasks and leaves a reproducible starting point for the next. Revisit blockers after completing independent tasks.

Follow [the rights notice](../NOTICE.md) throughout. Keep commercial material, derived listings and private analysis outside public history. Review provenance before committing original work. The MIT grant covers only material contributors can license. Defer feature development, bots, ports and modernization until matching is verified.
