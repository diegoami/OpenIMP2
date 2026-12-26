# Milestone 1 · Decompilation feasibility

The first deliverable is a reproducible assessment for one identified Windows build. The installation can differ by release, language or local patches. Treat the assumed GOG location, presence of the map and any version numbers as hypotheses until checked.

## Execution order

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

## How to interpret evidence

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

## Exit criteria

A second owner can repeat the checks with their own copy and identify whether differences come from input versions, tools or unresolved assumptions. The report states what is known, what could not be measured and what evidence would change the conclusion. Missing evidence is a valid result. No target percentage is required.

Publish only reviewed, original tooling, synthetic tests and concise findings consistent with [the rights notice](../NOTICE.md). Defer gameplay implementation, AI work, modernization and distribution decisions. The milestone ends with the report and a ranked list of remaining research questions.
