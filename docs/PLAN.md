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

## M6 · Independent verification

Freeze a candidate revision, build manifest and list of required local inputs. Verify the source and build provenance before comparing outputs. Run a clean build without using the target executable as an input. Compare against the pinned reference and repeat from a fresh checkout. Record lengths, digests, raw difference counts and the independent verification result.

Investigate the first remaining difference and return to the relevant earlier stage whenever a check fails. For example, an otherwise identical file with a differing timestamp still fails whole-file identity. Publish a concise verification record only after review. Keep binaries and private evidence local.

## Ongoing work

At each checkpoint, save the current target ID, revision, tool versions, last exact result, next unresolved range or dependency, and the next command in `.local/SESSION.md`. A typical session closes one or more verified tasks and leaves a reproducible starting point for the next. Revisit blockers after completing independent tasks.

Follow [the rights notice](../NOTICE.md) throughout. Keep commercial material, derived listings and private analysis outside public history. Review provenance before committing original work. The MIT grant covers only material contributors can license. Defer feature development, bots, ports and modernization until matching is verified.
