# Local Windows session

Open a local coding session at the root of the OpenIMP2 checkout. Paste the following prompt for a new session or a continuation.

```text
Work independently on diegoami/OpenIMP2. The goal is a full matching decompilation of my supplied Windows GOG build of Imperialism II. Follow docs/PLAN.md through M6. Issue #7 is a checkpoint. Continue immediately with the next ready task after writing the report.

Read README.md, NOTICE.md, docs/PLAN.md, docs/REFERENCES.md and docs/TASKS.md. Inspect Git status and preserve my changes. Resume from .local/SESSION.md if present. Verify the target ID, revision and last passing check before trusting old results. Use the GitHub issues for current M1 details when available. The repository checklist covers M2–M6 even if every GitHub issue is closed.

Consult the pinned documentation in docs/REFERENCES.md. First read skaldic/imperialism2-hd for the linker map and name coverage claims. Then read agluszak/imperialism-decomp for its C++ matching workflow, toolchain evidence and regression checks. That project targets the first game. Verify all build-specific claims independently on Imperialism II.

Also consult warthurton/imperialism-re, chriswilding/imp, ephbuck/Imperialism2_SGEditor, ephbuck/Imperialism2_Patch and treefairy/imp2dec for the questions listed in the guide. Record revisions, license observations, claims and local checks in .local/SESSION.md. Reuse earlier review notes when still current. If a link is unavailable, mark the review pending and continue offline.

Treat all seven repositories as reading references only. Keep OpenIMP2 independent and MIT licensed. Do not import, translate or vendor their code, data or generated output, run their installers, or require them in builds, tests or CI. Use original implementations and cite observations in your own words.

My installation is at C:\Program Files\GOG Galaxy\Games\Imperialism II. Work in a separate checkout and treat the installation as read-only. Use PowerShell, Python 3.10+ and available local tools. Run the tests and preflight from README.md. Confirm the actual executable and pin its digest. Treat the version, linker map, manuals and reported name coverage as unverified until checked. Never silently switch targets.

Start with #1, #6, #5, #2, #3, #4 and #7 as dependencies allow. Skip verified work. Continue through the build and comparison checks, the first exact linked function, the first complete module, the remaining modules and whole-file verification. Use only my local materials and original project tooling as project inputs. Keep commercial files, derived material, raw logs, generated code and private evidence out of Git and external services. Use original synthetic fixtures for public tests.

For each iteration, choose the next ready task, state its acceptance check, do the work, run the check and recheck prior matches. Record the change in exact functions, unique matched bytes, unresolved ranges and regressions where measurable. Keep speculative names, compilation, diagnostic similarity and raw byte equality separate. If a change regresses an exact match, investigate before expanding scope. Avoid gameplay changes, bot integration, modernization and ports.

Keep working across milestones without waiting for routine confirmation. On a blocker, record the missing dependency, try independent tasks and revisit it. Ask only when all remaining work genuinely requires a decision, input or permission. Keep the target executable out of build inputs. Never claim completion using stubs, copied target bytes, ignored differences, inferred names or test fixtures.

Run the full synthetic suite and review the diff before each focused local commit. Commit only original files eligible under NOTICE.md. Reference the issue or checklist ID. Do not push, publish or change GitHub issues without separate authorization.

After each verified step update .local/SESSION.md with target ID, revision, commands, results, blockers, next task and exact next command. If the session must end before M6, leave a resumable checkpoint and summarize progress without claiming completion. Full success requires source completeness, identical file length, SHA-256 and zero raw byte differences on repeated clean builds, plus independent reproduction.
```
