# OpenIMP2

OpenIMP2 aims for a **full matching decompilation** of one identified Windows GOG release of *Imperialism II: Age of Exploration*. The goal is a reproducible build from source whose executable matches the reference byte for byte. The feasibility report in issue #7 is the first checkpoint. Work continues through matching and independent verification.

[M1 report](docs/REPORT-M1.md) · [Status](docs/STATUS.md) · [Matching roadmap](docs/PLAN.md) · [Research references](docs/REFERENCES.md) · [Build and comparison](docs/BUILD.md) · [Issue queue](https://github.com/diegoami/OpenIMP2/issues) · [Local session prompt](docs/LOCAL_SESSION.md) · [Contributing and review](docs/CONTRIBUTING.md) · [Rights and provenance](NOTICE.md)

## State of the project

Milestone 1 is complete for one pinned build (SHA-256 `63346490…0253279`, 4 024 320 bytes): the build is identified, the shipped linker map is shown to describe an earlier build, the decompiler baseline is reproducible, and realigned map names cover about a third of the discovered function entries. See [the report](docs/REPORT-M1.md).

The matching work has since moved to the original toolchain. Visual C++ 5.0 with the Service Pack 3 linker, obtained in December 2026 and verified file by file against published digests, builds under Wine on Linux. With it **forty-three modules** of the game's own code are complete: all 1 291 of their functions compile, 150 are byte-identical to the reference in clean linked builds, and the other 1 141 are identical apart from the addresses the linker fills in. One further module, with 333 functions, is compared in clean builds but is not complete (97 of its functions are byte-identical and 25 differ). The first function match of milestone 3, made with a modern compiler before the original toolchain was available, is a historical result. The live counts, with the origin of every denominator, are in [status](docs/STATUS.md); they are far from complete, since the number of the game's translation units is not established.

A full match remains open. The image carries an incremental-link table, the link order and the link-dependent addresses are not reproduced, and whole-file identity has not been attempted; a module that is complete is not a verified executable. No engine, game files or playable build are included. Gameplay changes, ports and bot integration are outside the matching project.

All tools are Python 3.10+ standard library only, except the Ghidra scripts, which need Ghidra 12.2 and a JDK 25.

## First run on Windows

Use your own installation and a separate writable checkout. From the repository root in PowerShell, with Python 3.10 or later installed, run

```powershell
$env:OPENIMP2_GAME_DIR = 'C:\Program Files\GOG Galaxy\Games\Imperialism II'
py -3 -m unittest discover -s tests -v
py -3 tools\preflight.py
py -3 tools\audit_tracked.py
```

The path above is the Windows default. An explicit `--root` takes precedence over the environment variable. If your Python installation has no `py` launcher, substitute `python` for `py -3` after checking its version. GOG Galaxy may be installed under `Program Files (x86)` instead; confirm the folder with `Test-Path` before relying on the default.

The preflight counts filename extensions recursively and skips links and junctions. It never opens a game file, runs the game or writes to the installation. Exit codes are `0` for at least one EXE candidate, `1` for none and `2` for a path or access error. An installer can also match. Confirm the game executable in [issue #1](https://github.com/diegoami/OpenIMP2/issues/1). A zero count for a category only means no recognized extension was found.

Three more read-only commands write only under `.local/`:

```powershell
py -3 tools\inspect_inputs.py                                  # classify candidates by content
py -3 tools\fingerprint.py --exe "$env:OPENIMP2_GAME_DIR\Imperialism II.exe" --label game
py -3 tools\fingerprint.py --exe "$env:OPENIMP2_GAME_DIR\Imperialism II.exe" --compare .local\fingerprints\<sha256>.json
```

`inspect_inputs.py` sniffs each candidate (PE image, linker map, PDF, archive, other binary or text), writes a private listing with relative names and digests to `.local\inventory\<listing id>.json`, and prints aggregate counts only. The listing id is identical for an unchanged installation on Windows and Linux. `fingerprint.py` records one explicitly selected executable: streamed SHA-256, byte size, PE header fields, sections, the Rich header and version metadata, without running it. The manifest depends only on the file bytes and is written once; a later run never modifies a stored manifest. `--compare` reports `IDENTICAL` (exit `0`) or `DIFFERS` (exit `3`) against a pinned record that must already exist; `1` means the file is not a PE image and `2` a usage or access error, including a missing or malformed comparison manifest.

Further tools: `mapsum.py` summarises a linker map and compares its layout with an executable; `ghidra\run_baseline.py` runs the headless decompiler baseline; `coverage.py` audits map names against function entries; `imports.py` accounts for the import section and compares hint values with import libraries; `compare_bytes.py` compares two files byte for byte and never writes its report over an input; `build_fixture.py` builds the original toy program with a manifest; `check_function.py` compares one linked function with a target range; `module_evidence.py` compares the functions and data of one module with a build; `ledger.py` keeps the private range ledger; `evidence.py` validates evidence records; `build_report.py` assembles the public summaries into one report and refuses evidence that does not belong to the reported executable, revision or module. Each prints its options with `--help`; [the M1 report](docs/REPORT-M1.md#6-reproduction) lists the smallest repeatable commands.

Keep private work in `.local/` or outside the checkout. The tests use temporary synthetic files and also run on Linux with `python3 -m unittest discover -s tests -v`.

Before committing, run `audit_tracked.py`. It checks the Git index — what a commit would actually contain, including ignored files forced in with `git add -f` — for private paths, game and tool extensions in any letter case, large or binary payloads and text that looks like listings, dumps or decompiler output. It prints a rule and a path per finding, never file contents, and exits `1` when there is something to remove. Generated text can still slip through any filter, so read the staged diff as described in [the review guide](docs/CONTRIBUTING.md). Both the suite and the audit run on Windows and Linux in CI with read-only permissions.

## License

The [MIT license](LICENSE) covers original OpenIMP2 tools and documentation. The game, its data, manuals and third-party projects retain their own rights. See [NOTICE.md](NOTICE.md) before contributing.
