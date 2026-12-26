# Contributing: reviewing changes before they are committed

OpenIMP2 commits only original work that can be licensed under [MIT](../LICENSE). Game files, derived listings, decompiler output, symbol tables, manuals, screenshots and machine-specific paths stay local, in `.local/` or outside the checkout. See [NOTICE.md](../NOTICE.md) for the boundaries.

## Routine

1. Keep private evidence under `.local/`. The folder is ignored, but ignoring is not protection: `git add -f` and `git add -A` from the wrong directory still stage it.
2. Stage selectively: `git add <path>` for each reviewed file rather than `git add -A`.
3. Run the audit on what is staged: `python tools/audit_tracked.py`. It reads the Git index, not the working tree, so it checks exactly what a commit would contain, including ignored files that were forced in. It reports a rule and a path for each finding and never prints contents. Fix the cause; do not widen the rules to make a finding disappear.
4. Read the staged diff in full: `git diff --cached --stat`, then `git diff --cached`. Look for anything you did not write yourself.
5. Run the synthetic suite: `python -m unittest discover -s tests -v`. Tests use invented fixtures only and must pass without the game.
6. Commit with a subject that names the issue or checklist ID. Do not push or change GitHub issues without the owner's authorization.

## What the audit checks

| Rule | Meaning |
| --- | --- |
| `private-path` | A path inside `.local`, `private`, `artifacts`, `reports`, `exports`, `decomp`, `game`, `original`, a root-level `ghidra*` folder or an `.env` file |
| `tool-project` | A Ghidra `.rep` folder or project file |
| `game-or-tool-extension` | Executables, libraries, link maps, debug databases, resource containers, manuals, archives and similar extensions, in any letter case |
| `image-extension` | Screenshots and other images |
| `large-file` | More than 256 KiB |
| `binary-content` | A NUL byte or many control characters |
| `machine-specific-path` | User home folders, drive mounts or WSL UNC paths in text |
| `hex-dump-content`, `map-listing-content`, `decorated-symbol-table` | Listings that look like dumps, linker-map rows or symbol lists |
| `decompiler-output-content` | Typical decompiler names and comments |

## What no filter can detect

Generated text saved as `.c`, `.h`, `.py`, `.txt`, `.md` or `.json` is still proprietary when it is derived from the game. Before staging a text file, ask:

- Did I write this, or did a tool produce it from the executable, the map or the manuals?
- Does it contain addresses in the target's range, decorated names such as `?Name@@...`, default decompiler names, long runs of hexadecimal bytes or a line-per-symbol layout?
- Does it quote manual text, show a directory listing of the installation, or name a path on this machine?
- Could it have come from a project with a non-MIT license? Ideas and methods are fine; code, tables, fixtures and output are not.

Write observations in your own words, use aggregate numbers and cite sources by repository, revision and document. When in doubt, leave it out and record it in `.local/SESSION.md` instead.

## Tests and fixtures

Public tests use invented fixtures only. Assemble strings that resemble private material (paths, listings) from pieces inside the test so the test file itself passes the audit. Never add a test that reads the installation, downloads the game or needs a private input.
