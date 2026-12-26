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
| Type and structure evidence | partial | five member signatures of one class fixed by their decorated names and code (all public `__thiscall`; one `virtual` setter takes a `char` stored at object offset 0xC); object layout at offsets 4, 8 and 0xC from constructor and accessor code | map names and disassembly agree |
| Decompiler success | measured | 15 787 of 15 793 eligible functions (99.96%), 5 timeouts, 1 error | `DecompBaseline.java` |
| Compilation | measured | 5 of 5 attempted functions compile (MSVC 14.51 x86, `/O2`) | `check_function.py`, private source |
| Exact function matches | measured | **5 of 5** attempted functions byte-identical to their target ranges, each in two clean builds | `check_function.py` |
| Unique matching code bytes | measured | **37** | `check_function.py` |
| Data coverage | unknown | nothing recovered | — |
| Whole-file identity | not attempted | known obstacles: padding style, incremental-link table, import rename, timestamps | [BUILD.md](BUILD.md) |
| Outstanding regressions | 0 | first ledger revision; nothing to regress yet | `ledger.py` |

## First verified functions (M3, M4)

**Candidates (F1, U1).** One class module with two small classes and 23 function symbols in
the map (10 and 13); 22 are placed by the strict alignment at one shift. The unit has no
static data symbols. Five of its leaf members were attempted first; each is a public
`__thiscall` function whose body only moves a value between the stack and the object:

| Function (behavior) | Target address | Bytes | Result |
| --- | --- | --- | --- |
| stores a `char` argument at object offset 0xC (`virtual`) | `0x49b190` | 10 | exact |
| stores an `unsigned long` argument at offset 4 | `0x49b130` | 10 | exact |
| stores a pointer argument at offset 8 (`virtual`) | `0x49b150` | 10 | exact |
| returns the `char` at offset 0xC (`virtual`) | `0x49b170` | 4 | exact |
| empty `virtual` method taking a constant reference | `0x49b1b0` | 3 | exact |

Boundary evidence for each: it is a target of the incremental-link table and an
analyzer-defined entry, `INT3` padding precedes it, the body ends with a return, and `NOP`
padding follows. None has data references. Their decorated map names fix the signatures,
and the modern build produces the same decorated names: a first attempt that declared the
setter as non-virtual with an `unsigned char` parameter produced the same bytes but a
different symbol, which is how the mistake was caught.

**Comparison and repeat (F2, F3, U3).** Re-implemented from the observed behavior (private
source under `.local/m3/src/`), compiled with Visual Studio 2026's MSVC 14.51.36231 for x86
(`/O2 /EHsc`) into a small host program. Two clean builds from scratch: all five functions
exact in both. The host executables linked with `/Brepro` are byte-identical; without it
they differ only in two timestamp bytes.

**What does not match.**
- The `NOP` padding after each function (`90` in the target, `cc` from the modern toolchain).
- Functions that call other code or load data addresses (constructors, destructors,
  `GetRuntimeClass`, the larger 31–219 byte methods): their bytes depend on link layout and
  cannot be compared in isolation.
- Two placements are contradicted by behavior: the map's destructors of both classes are
  placed on 7-byte functions that load a vtable address differing from the one their own
  constructors load. They stay unresolved in the ledger; the neighboring placements are
  correct.

**Reproducible local check.**

```sh
python3 tools/check_function.py --target "<pinned executable>" --range 49b190:49b19a \
    --build .local/m3/clean-a/host.exe --build-range <address>:<address+10>   # address from the build's map
```

Exit code `0` means the function is still exact. After any change to the shared class
declaration, all five checks are rerun; a function that stops matching is a regression.

## Ledger

The private ledger for this build (`.local/ledger/`) holds one range per discovered
function body (`unresolved` until verified), the incremental-link table (`exact`, linker
origin), the section and header ranges (`unresolved`) and the verified functions (`exact`,
authored origin). Current totals: 15 808 ranges; 39 273 bytes exact (the 7 846 stubs and the
37 verified bytes); 3 047 367 bytes unresolved; 937 982 bytes not yet in any range (the
gaps between and around bodies, mostly padding and unreferenced code); 17 overlapping
ranges (302 bytes) where the analyzer's bodies touch; 7 alias groups. Comparing the last two
revisions lists 4 gains and no regressions.
