# M1 report: decompilation feasibility for one pinned build

Build-specific assessment of the Windows GOG release of *Imperialism II: Age of Exploration*
installed locally. Everything below was measured with the tools in `tools/` on the
pinned executable; private artifacts (listings, names, pseudocode, paths) stay under
`.local/`. External statements are marked as such. Measures follow the
[evidence schema](../schema/evidence-1.json) and are kept separate.

## 1. Reference build

| Property | Value | Method |
| --- | --- | --- |
| SHA-256 | `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` | `fingerprint.py` (streamed, Windows and Linux runs identical) |
| Size | 4 024 320 bytes | `fingerprint.py` |
| Format | PE32, x86, image base 0x400000, GUI subsystem 4.0, entry RVA 0x2844c0 | `peinfo.py` |
| Version resource | FileVersion 1.0.0.0, ProductVersion **1.0.0.3** | `peinfo.py` |
| Link date (TimeDateStamp) | 1999-06-04 16:08:38 UTC | `peinfo.py` |
| Linker version in header | 5.10 | `peinfo.py` |
| Rich header | 10 objects stamped product 0x13 build 8034, 903 objects unstamped; no compiler stamps | `peinfo.py` |
| Incremental-link table | 7 846 `jmp rel32` stubs at the start of `.text` (39 230 bytes) | `coverage.py` |
| Sections | `.text` 3 043 407 B, `.rdata`, `.data`, `.idata`, `.rsrc` (9 resource types), `.reloc` | `peinfo.py` |

The documented default installation folder did not exist on the measurement machine; the
installation was found under `Program Files (x86)\GOG Galaxy\Games\Imperialism II`. The
uninstaller in the same folder is a separate executable and was rejected. The digest equals
the one published by a third-party patch project for the unmodified v1.03 GOG executable
(external statement, confirmed locally).

Installation inventory (`inspect_inputs.py`, 93 files): 2 executables (game and
uninstaller), 6 files with a `.map` extension of which exactly **one is a linker map**
(the other five are binary map layers), 2 PDF manuals, 26 resource archives, 4 language or
configuration modules that are PE images, and GOG add-on DLLs. The manuals were not needed
for this milestone and were not transcribed.

Toolchain hypothesis at the time of this report (not yet a fact): the linker version, the
absence of VC6 compiler stamps and the map's library names pointed to Visual C++ 5.0 with
the Visual Studio 97 SP3 linker, MFC and CRT linked statically. It was confirmed the same
day once the owner supplied that toolchain; see [STATUS.md](STATUS.md#toolchain-obtained-2026-12-26-after-the-m1-measurements).

## 2. Linker map provenance

The shipped linker map is a Microsoft-style map dated **1999-01-26** (header timestamp),
128.76 days older than the executable. It lists 15 862 symbols in 15 864 rows (none
rejected), of which 10 343 lie in the code segment and 10 312 are flagged as functions.
Every name is unique; **526 addresses carry two different names** (identical code folded
under two names, mostly scalar and vector deleting destructors).

| Comparison with the executable | Map | Image | Difference |
| --- | --- | --- | --- |
| `.text` bytes | 2 982 619 | 3 045 455 | +62 836 |
| `.rdata` bytes | 368 535 | 370 685 | +2 150 |
| `.data` bytes | 156 721 | 157 508 | +787 |
| Entry point (RVA) | 0x2750a0 | 0x2844c0 | +62 496 |

No section agrees and the entry point differs, so the map describes an **earlier build**.
Its names cannot be used by address; they can only be realigned by assuming that both
builds share link order. This confirms the external report of a January map with a June
executable.

## 3. Decompiler baseline

Tool: Ghidra 12.2 PUBLIC on Temurin 25.0.5.1, language `x86:LE:32:default`, compiler spec
`windows`, default auto-analysis, 30 s decompiler timeout per function, run headless with
`tools/ghidra/run_baseline.py` in a disposable project.

Definitions. *Internal* functions are those the analyzer defined that are neither thunks
nor external; they are the eligible population. *Thunks* are functions that only jump to
another function (including the incremental-link stubs). *Jump-table entries* are the
distinct targets of the `jmp rel32` stubs at the start of `.text`. *Eligible entries* are
internal functions outside the stub area plus jump-table entries, counted once. *OK* means
the decompiler returned a result within the timeout; it says nothing about correctness.

The procedure was validated on an original toy program (three C units, 32-bit PE): the
analyzer found 121 functions, every one exactly at a symbol-table address, and missed 20
unreferenced library functions; two runs were identical.

| Configuration | Eligible | Thunks | OK | Timeouts | Errors | Body bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A: default analysis (two runs) | 13 581 internal | 3 213 | 13 580 | 1 | 0 | 1 587 428 |
| B: default plus jump-table seeding | 15 793 internal | 8 083 | 15 787 | 5 | 1 | 2 068 915 |

- Repeat in a fresh project (A): identical counts and a per-function listing identical in
  address, size and outcome.
- Why B exists: default analysis defines functions for only part of the jump-table targets.
  Seeding adds 2 212 functions and 481 KB of code inside function bodies.
- Code coverage: about 725 KB of `.text` is alignment padding (runs of `NOP`/`INT3`), leaving
  about 2 319 000 non-padding bytes. Function bodies cover 68% (A) and 89% (B); the rest is
  code no discovered function owns, mostly unreferenced library routines.
- The 5 timeouts are bodies of 29–68 KB, runs of unreferenced functions the analyzer merged;
  the one error is a decompiler fault. Half of all bodies are 16 bytes or fewer.
- Combined eligible entries used for naming: **16 027** (7 162 found by both methods, 8 631
  by the decompiler only, 234 by the jump table only).

## 4. Symbol attribution

Method (`tools/coverage.py`): map symbols in the code segment are realigned to the 16 027
eligible entries by a global alignment that maximizes symbols landing on entries minus a
cost of 3 for every change of shift; shifts only grow along link order. A shuffled-address
null model gives the chance level. Results for the game's own objects (7 753 function
symbols) and for libraries:

| Group | Symbols | Strict (tolerance 0) | Tolerance 16 |
| --- | --- | --- | --- |
| Game-owned objects | 7 753 | 5 528 (71.3%) | 6 226 (80.3%) |
| MFC | 1 336 | 724 (54.2%) | 1 141 (85.4%) |
| CRT | 569 | 75 (13.2%) | 401 (70.5%) |
| Import libraries | 482 | 1 (0.2%) | 454 (94.2%) |
| Other libraries | 203 | 73 (36.0%) | 179 (88.2%) |
| All symbols | 10 343 | 6 401 (61.9%) | 8 408 (81.3%) |
| Entries with a name | of 16 027 | 5 986 (37.3%) | 6 837 (42.7%) |
| Null model, mean matches | | 261 | 3 070 |
| Ambiguous entries (several names) | | 415 | 1 216 |

- **Strict is the defensible figure.** Its chance level is about 4% of the matches. The
  tolerant alignment reaches a chance level of 36% because entries are dense (one per
  ~190 bytes), so its numbers are an upper bound only.
- **Sensitivity to the shift-change cost.** Lower costs let the alignment break more often:
  cost 3 gives 6 401 matches with 213 changes and a chance level of 261; cost 1 gives 6 698,
  363 changes, chance 477; cost 0.5 gives 6 945, 655 changes, chance 719. Matches minus
  chance stays near 6 200 throughout, so the extra matches at lower costs are mostly chance.
- **Name confidence is lower than attribution.** In a seeded manual sample of 12 strict
  placements, reviewed against decompiled behavior, 8 were consistent with their names and
  4 were not. All four errors sit where the newer build inserted or changed code near the
  predicted address (three were folded destructor pairs placed onto new functions, one a
  method placed onto a new setter). At cost 1 two of the four move and one is no longer
  placed; one stays wrong. A 12-item sample cannot pin a rate; it shows that individual
  names are hints and that a single inserted function misplaces its neighbours.
- Automatic corroboration against strings referenced by function bodies (assertion file
  names) covered 2 of 60 sampled functions; both agreed, none contradicted, 58 were
  undecidable.
- Of the 5 986 named entries, 415 carry more than one candidate name.

**Comparison with the external estimate of about 93%.** Not reproduced. On this
installation, 71% (strict) to 80% (tolerant) of the map's game-owned function symbols could
be placed on an entry of the shipped build, and about a third of the eligible entries have
any name. The external figure may use a different denominator ("game functions" of the
image rather than symbols of the map), a different search for shifts, or count folded pairs
differently; without their listing the gap cannot be closed. Both agree that names are
hints, not facts.

## 5. Evidence summary

Generated by `tools/m1_evidence.py`, which validates every record against the schema. The
compilation rows describe attempts with a modern compiler at the time of the report; the
reference toolchain reproduces the same functions plus their padding
([STATUS.md](STATUS.md)).

| Measure | Status | Result |
| --- | --- | --- |
| Function discovery | verified measurement | 2 068 915 of about 2 318 900 non-padding code bytes in function bodies (89%); 16 027 eligible entries |
| Name attribution | verified measurement | 5 986 of 16 027 entries named (37.3%); 5 528 of 7 753 game function symbols placed |
| Name confidence | verified measurement | 8 of 12 manual checks consistent; 2 of 60 automatic checks corroborated |
| Type evidence | unknown | nothing attempted |
| Decompiler success | verified measurement | 15 787 of 15 793 eligible functions (99.96%), 5 timeouts, 1 error |
| Compilation | verified measurement | 5 of 5 attempted functions compile (MSVC 2026 x86, `/O2`); the rest untested |
| Exact function matches | verified measurement | 5 of 5 attempted functions byte-identical to their target ranges, each in two clean builds |
| Matching code bytes | verified measurement | 37 of 37 bytes of those functions; the padding after them differs (`NOP` against `INT3`) |
| Data coverage | unknown | nothing attempted |
| Binary identity | untested | no build exists |
| Regressions | untested | no previous ledger |

## 6. Reproduction

From the repository root with the installation folder in `$G` (Windows: `%G%`) and Ghidra
12.2 with a JDK 25:

```sh
python3 tools/fingerprint.py --exe "$G/Imperialism II.exe" --compare .local/fingerprints/63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279.json
python3 tools/inspect_inputs.py --root "$G" --out .local
python3 tools/mapsum.py "$G/Imperialism II.map" --exe "$G/Imperialism II.exe" --symbols .local/map-symbols.jsonl
python3 tools/ghidra/run_baseline.py --exe "$G/Imperialism II.exe" --project-dir "$HOME/openimp2-ghidra/run1" --out .local/ghidra/run1 --ghidra "$GHIDRA_INSTALL_DIR" --timeout 30 --seed-ilt
python3 tools/coverage.py --symbols .local/map-symbols.jsonl --functions .local/ghidra/run1/functions.csv --exe "$G/Imperialism II.exe" --null-runs 2 --sample 60 --out .local/sample
python3 -m unittest discover -s tests -v && python3 tools/audit_tracked.py
```

Ghidra project folders must not contain a path element starting with `.`. Repeat runs into
fresh project folders produced identical counts; differences between runs would indicate
different tool versions or inputs.

## 7. Unresolved questions, in priority order

1. **Which compiler produced the game's own code?** Answered after the report: Visual C++
   5.0 with the Visual Studio 97 SP3 linker reproduces five functions, their padding and the
   link layout byte for byte. The compiler's service-pack level for the game's own objects
   (SP3 or RTM) is still open because the game's objects carry no stamp.
2. **Can the incremental-link table be reproduced?** Its order follows the developer's link
   history. Needed: a clean `/INCREMENTAL` link with the original toolchain to compare stub
   order.
3. **What share of code is game-owned?** 9 190 of 16 027 eligible entries have no name.
   Needed: a recovered object-to-address mapping for the shipped build (for example a
   link-order reconstruction or library matching against original `.lib` files).
   *Later measurement:* library matching against the toolchain's own `.lib` files locates
   2 984 MFC and run-time functions (182 213 bytes, 6.0% of the code section) and settles
   the library set ([STATUS.md](STATUS.md#libraries-run-time-imports-resources-and-build-inputs-m5-c2));
   the remaining code is not yet told apart.
4. **How accurate are realigned names locally?** Needed: a larger reviewed sample, and an
   alignment that models single inserted functions without paying a full breakpoint.
5. **What is in the 250 KB of non-padding code outside function bodies even after seeding?**
   Needed: a disassembly survey of those regions. *Later measurement:* the whole-file
   classification puts it at 134 339 bytes in 4 147 stretches, mostly whole functions the
   analyzer did not define ([STATUS.md](STATUS.md#whole-file-classification-m5-c1)); what
   they are is still open.
6. **Types.** Nothing is known about structures or signatures; vtables in `.rdata` are the
   obvious next evidence.

## 8. Verdict

Decompilation is technically feasible for nearly all discovered functions (99.96% produce
output) and the shipped map names about a third of the eligible entries when realigned,
with individual names reliable only as hints. Five small leaf functions of one class have
been re-implemented and reproduced byte for byte with a modern compiler in two clean builds
(see [STATUS.md](STATUS.md)), so exact matching is possible in principle. A full matching
decompilation was **not yet shown to be feasible** when this report was measured: the
modern toolchain got the padding wrong and the original one was absent. Both changed the
same day: with the reference toolchain the padding, the slot layout and a miniature jump
table are reproduced, and a contiguous 160-byte region of the target matches. What remains
open is the link history of the real build (function order and the 7 846-entry jump table),
link-dependent addresses, the library set and timestamps.
