# Offline issue checklist

Use this initial snapshot if GitHub is unavailable. Track local progress separately in `.local/SESSION.md`.

## [#1](https://github.com/diegoami/OpenIMP2/issues/1) Identify the installed GOG build and inventory its research inputs

Establish which build is actually installed before interpreting any third-party claim.

Ready to start independently.

### Acceptance criteria

- [ ] Run the preflight on Windows. Inspect candidates locally, distinguishing the game from launchers and uninstallers. If ambiguous, report the candidates privately and leave the selection unresolved.
- [ ] Add a read-only fingerprint command for an explicitly selected executable. Stream SHA-256, record byte size and version metadata where present, and keep the manifest under .local/. Do not execute the binary.
- [ ] Record presence or absence of resources, manuals and potential linker maps. Check file types before classifying. No manual text or directory listings in Git.
- [ ] Test against synthetic files, including a changed file, a missing path and multiple executable candidates. Verify an unchanged installation produces identical identifiers twice.

## [#2](https://github.com/diegoami/OpenIMP2/issues/2) Measure what the local linker map can establish

Test the reported existence and vintage of a linker map against this installation.

Depends on #1.

### Acceptance criteria

- [ ] Identify the candidate format locally. Classify it as a linker map, unrelated data, absent or unresolved. Document the evidence and any date or version disagreement with the executable.
- [ ] For a recognized format, implement an original summary tool that counts rows, sections, duplicate addresses, rejected lines and ambiguous entries. Keep names and raw rows private.
- [ ] Test a miniature invented map with a duplicate, a malformed row and no symbols. Report totals and exclusions with an explicit denominator.
- [ ] If absent, document the negative result and test the no-map path. Do not fetch a replacement or infer function names.

## [#3](https://github.com/diegoami/OpenIMP2/issues/3) Establish a repeatable local decompiler baseline

Measure static analysis coverage for one build and record the conditions required to repeat it.

Depends on #1.

### Acceptance criteria

- [ ] Document the analysis tool, version, runtime, configuration and executable fingerprint reference. Use a disposable private analysis project under .local/ or outside the checkout.
- [ ] Validate the measurement procedure on a tiny self-authored test program first. Keep generated binaries and tool databases out of Git.
- [ ] On the selected build, record aggregate discovered functions, excluded imports and thunks, successful analyses, timeouts and failures. Give each count a precise definition. Keep all generated listings and pseudocode private.
- [ ] Repeat in a fresh project. Explain count changes or mark them unresolved. If required tools are missing, document the blocker and finish independent tests.

## [#4](https://github.com/diegoami/OpenIMP2/issues/4) Audit the reported symbol coverage against the measured build

Determine whether the external estimate of approximately 93% is comparable to this installation. A negative result is useful.

Depends on #2, #3.

### Acceptance criteria

- [ ] Define distinct sets for eligible functions, estimated name matches, ambiguous candidates, rejected matches and independently checked names. Record whether duplicates or exclusions overlap.
- [ ] Document the provenance of any estimates and check a reproducible sample across several sections or modules. Record sample size, uncertainty and counterexamples in aggregate.
- [ ] Use synthetic input to show how duplicate addresses, missing maps and zero denominators affect the report. Unknown must never appear as zero or as a verified percentage.
- [ ] Publish only a concise original assessment for the selected build. If the estimate cannot be reproduced, state why and which data would be needed.

## [#5](https://github.com/diegoami/OpenIMP2/issues/5) Separate evidence for names, types, compilation and binary comparison

Define progress measures before entering any claims about the commercial build.

Ready to start independently.

### Acceptance criteria

- [ ] Create a small versioned evidence schema with build ID, tool versions, method, scope, denominator, result, confidence and limitations. Keep private source references local.
- [ ] Track name attribution, type evidence, decompiler success, compilation and binary comparison separately. Distinguish unknown, untested, failed and verified.
- [ ] Exercise the report on an original toy program with a known named function and a deliberately different build. Confirm a known name alone never credits compilation or binary identity.
- [ ] Reject impossible counts, conflicting build IDs and unsupported claims. Document a repeatable test command.

## [#6](https://github.com/diegoami/OpenIMP2/issues/6) Check that research artifacts stay private on Windows and Linux

Make accidental publication harder without requiring anyone to install the game for tests.

Ready to start independently.

### Acceptance criteria

- [ ] Add a tracked-file audit for disallowed paths, mixed-case game extensions, tool projects, large binary payloads and private generated reports. Include actionable failures that avoid echoing file contents.
- [ ] Use only invented fixtures to test safe files, unsafe files and ignored files forcibly added to a temporary index.
- [ ] Run the preflight tests and audit on Windows and Linux in CI with read-only permissions. No game downloads, external uploads or private inputs.
- [ ] Document how contributors review staged changes, including generated text that extension filters cannot detect.

## [#7](https://github.com/diegoami/OpenIMP2/issues/7) Produce the first reproducible decompilation feasibility report

Consolidate the measurements into a short, build-specific report that a second owner can check.

Depends on #1, #2, #3, #4, #5, #6.

### Acceptance criteria

- [ ] From a fresh private workspace, repeat the inventory, tool baseline and applicable map checks. Compare with the first run and explain differences.
- [ ] Document the smallest repeatable commands, tool versions, build identifier, aggregate results, exclusions and unresolved questions. Use manual edition and page references only where relevant.
- [ ] Link each claim to its method and distinguish local observations from external reports. Keep unmeasured categories explicitly unknown.
- [ ] Run the full synthetic suite and tracked-file audit. Review the public diff manually. Summarize the next research questions in priority order with evidence required to resolve them.

## Verification for every issue

Record commands, test outcomes and remaining uncertainties. Use synthetic fixtures for public tests. Keep all commercial files, generated listings, manual content and machine-specific paths local.
