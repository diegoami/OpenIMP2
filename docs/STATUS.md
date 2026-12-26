# Status

Measured progress for the pinned build (SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`, 4 024 320 bytes).
Measures are kept separate; none implies another. Method references name the tool that
produced a number; raw evidence stays in the private ledger under `.local/`.

| Measure | Status | Result | Method |
| --- | --- | --- | --- |
| Function discovery | measured | 16 027 eligible entries; bodies cover 2 068 915 of about 2 318 900 non-padding code bytes (89%) | [REPORT-M1 §3](REPORT-M1.md#3-decompiler-baseline) |
| Symbol attribution | measured | 5 986 of 16 027 entries named (37.3%); 415 of them carry several candidate names | [REPORT-M1 §4](REPORT-M1.md#4-symbol-attribution) |
| Symbol confidence | measured | 8 of 12 reviewed placements consistent with behavior; 2 of 60 automatic string checks corroborated | manual review, seeded sample |
| Type and structure evidence | partial | one signature fixed by its decorated name and code: public `__thiscall`, returns `void`, takes an `unsigned char`, stores it at object offset 0xC | map name and disassembly agree |
| Decompiler success | measured | 15 787 of 15 793 eligible functions (99.96%), 5 timeouts, 1 error | `DecompBaseline.java` |
| Compilation | measured | 1 of 1 attempted functions compiles (MSVC 14.51 x86, `/O2`) | `check_function.py`, private source |
| Exact function matches | measured | **1 of 1** attempted functions byte-identical to its target range, in two clean builds | `check_function.py` |
| Unique matching code bytes | measured | **10** | `check_function.py` |
| Data coverage | unknown | nothing recovered | — |
| Whole-file identity | not attempted | known obstacles: padding style, incremental-link table, import rename, timestamps | [BUILD.md](BUILD.md) |
| Outstanding regressions | 0 | first ledger revision; nothing to regress yet | `ledger.py` |

## First verified function (M3)

**Candidate (F1).** A 10-byte function at virtual address `0x49b190`: a public `__thiscall`
member function that takes an `unsigned char` and stores it into the object at offset 0xC,
ending in `ret 4`. Boundary evidence: it is a target of the incremental-link table and an
analyzer-defined entry; `INT3` padding precedes it; the body ends with a return; six `NOP`
bytes and then `INT3` padding follow. It is a leaf with no data references. Its realigned
map name was corroborated by behavior in the manual review; the decorated name fixes the
parameter type, which a first attempt with `bool` got wrong (`_N` against `E`).

**Comparison (F2).** Re-implemented from the observed behavior (private source under
`.local/m3/src/`), compiled with Visual Studio 2026's MSVC 14.51.36231 for x86 (`/O2 /EHsc`)
and linked into a small host program with `/Brepro`. The linked function's 10 bytes equal
the target range exactly: no differing byte. The decorated symbol in the new build equals
the map's symbol.

**Repeat (F3).** Two clean builds from scratch: both exact (10 of 10 bytes), and the two host
executables are byte-identical (SHA-256 `19f5c97591a1ba3e…`). Without `/Brepro` the two host
executables differed only in two timestamp bytes.

**First difference after the match.** The six padding bytes that follow the function are
`NOP` (`90`) in the target and `INT3` (`cc`) in the modern build. They are recorded in the
ledger as an unresolved linker-produced range, not as part of the function.

**Reproducible local check.**

```sh
python3 tools/check_function.py --target "<pinned executable>" --range 49b190:49b19a \
    --build .local/m3/clean-a/host.exe --build-range <address>:<address+10>   # address from the build's map
```

Exit code `0` means the function is still exact.

## Ledger

The private ledger for this build (`.local/ledger/`) holds one range per discovered
function body (`unresolved` until verified), the incremental-link table (`exact`, linker
origin), the section and header ranges (`unresolved`) and the verified function (`exact`,
authored origin). Current totals: 15 802 ranges; 39 246 bytes exact (the 7 846 stubs and the
10 verified bytes); 3 047 353 bytes unresolved; 937 982 bytes not yet in any range (the
gaps between and around bodies, mostly padding and unreferenced code); 11 overlapping
ranges (261 bytes) where the analyzer's bodies touch; 1 alias group.
