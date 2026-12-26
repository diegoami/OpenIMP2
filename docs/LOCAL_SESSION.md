# Local Windows session

Paste the following prompt into a local coding session opened at the root of the OpenIMP2 checkout.

```text
Work independently on milestone 1 of diegoami/OpenIMP2. Read README.md, NOTICE.md, docs/PLAN.md and docs/TASKS.md. Check Git status and preserve my existing changes. If GitHub is available, check issues #1–#7 for updates. Otherwise use the offline checklist. Resume from .local/SESSION.md if present.

My local GOG installation is at C:\Program Files\GOG Galaxy\Games\Imperialism II. Treat the entire installation as read-only. Work from a separate checkout. Use Windows PowerShell, Python 3.10+ and existing local tools. Run the tests and tools\preflight.py as described in README.md. Confirm the actual executable before measuring anything. Treat the map, manual editions, build version and reported 93% name coverage as unverified. Keep all raw evidence and generated output in .local/ or another private directory. Do not copy game material into Git or upload it anywhere.

Start with #1, then work through #6, #5, #2, #3, #4 and #7 as their dependencies allow. Implement and test original research tools, run the applicable local measurements, and write concise findings. Stay focused on decompilation feasibility. Leave gameplay, ports, bots and engine implementation out of this milestone. Use synthetic fixtures for all public tests. Do not incorporate third-party code or material that cannot be licensed under MIT.

For each issue, check its acceptance criteria, run relevant tests and the full synthetic suite, inspect the diff and record evidence in .local/SESSION.md. Track completed criteria, commands, results, uncertainties, blockers and the next ready task. Make focused local commits of reviewed original files only, referencing the issue number. Leave unrelated edits untouched. Do not push, post issues, or close tickets without separate authorization.

Proceed without waiting between tasks. If a dependency is missing, record the exact blocker, complete independent work and revisit it. Ask only when a necessary decision, installation or permission genuinely blocks all remaining work. Never fill gaps with invented results. Finish with the feasibility report if supported, otherwise a partial report. Summarize commits, test results, issue status, remaining work and the next command to run.
```
