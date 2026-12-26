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
| Type and structure evidence | partial | six member signatures of one class fixed by their decorated names and code (public `__thiscall`, one `virtual` setter takes a `char` stored at offset 0xC); object layout at offsets 4, 8 and 0xC from constructor and accessor code; members are assigned in the constructor body | map names, disassembly and the rebuilt constructor agree |
| Decompiler success | measured | 15 787 of 15 793 eligible functions (99.96%), 5 timeouts, 1 error | `DecompBaseline.java` |
| Compilation | measured | 5 of 5 attempted functions compile (VC 5.0 SP3, `/O2 /MT`) | `check_function.py`, private source |
| Exact function matches | measured | **5 of 5** attempted functions byte-identical to their target ranges, each in two clean builds | `check_function.py` |
| Unique matching code bytes | measured | **160** contiguous bytes of the target: five functions plus their padding and fill (37 are code) | `check_function.py` |
| Data coverage | unknown | nothing recovered | — |
| Whole-file identity | not attempted | open: function and jump-table order, link-dependent addresses, library set, import rename, link timestamp | [BUILD.md](BUILD.md) |
| Outstanding regressions | 0 | first ledger revision; nothing to regress yet | `ledger.py` |

## Toolchain (obtained 2026-12-26, after the M1 measurements)

The owner supplied disc images: Visual C++ 5.0 Professional (the base product) and a
Microsoft Select disc carrying Visual Studio 97 Service Pack 3. They were verified
against digests published by two other decompilation projects and against the
archive's checksum list before use; every compiler and linker file matched
([BUILD.md](BUILD.md#reference-toolchain)). The tools run under Wine from a plain
folder; no installer was run. All of it stays outside the repository.

| Component | Version | Role |
| --- | --- | --- |
| `LINK.EXE` | 5.10.7303 | the linker version recorded in the game's PE header |
| `C2.EXE` | 11.00.7303 | code generator |
| `C1XX.DLL` / `C1.DLL` | 11.00.7303 / 11.00.7113 | C++ / C front ends |
| `CL.EXE` | 11.00.7022 | driver (unchanged by SP3) |
| MFC, CRT libraries | RTM and SP3 sets both kept | the game's library set is not yet established |

## First verified functions (M3, M4)

**Candidates (F1, U1).** One class module with two small classes and 23 function symbols in
the map (10 and 13); 22 are placed by the strict alignment at one shift. The unit has no
static data symbols. Five leaf members were attempted first; each is a public `__thiscall`
function whose body only moves a value between the stack and the object:

| Function (behavior) | Target address | Code bytes | Result |
| --- | --- | --- | --- |
| stores an `unsigned long` argument at object offset 4 | `0x49b130` | 10 | exact |
| stores a pointer argument at offset 8 (`virtual`) | `0x49b150` | 10 | exact |
| returns the `char` at offset 0xC (`virtual`) | `0x49b170` | 4 | exact |
| stores a `char` argument at offset 0xC (`virtual`) | `0x49b190` | 10 | exact |
| empty `virtual` method taking a constant reference | `0x49b1b0` | 3 | exact |

Boundary evidence for each: it is a target of the incremental-link table and an
analyzer-defined entry, `INT3` padding precedes it, the body ends with a return, and `NOP`
padding follows. Their decorated map names fix the signatures, and the builds produce the
same decorated names.

**With the original toolchain (F2, F3, U3).** Re-implemented from the observed behavior
(private source under `.local/m3/src/`), compiled with VC 5.0 SP3 (`/O2 /MT /GX /W3`) and
linked with LINK 5.10.7303 under Wine. Two clean builds from scratch: all five functions
exact in both; the two host executables differ in a single byte, the link timestamp.

- Linked without `/INCREMENTAL`, the five functions are exact and each is followed by the
  same six `NOP` padding bytes as in the game.
- Linked with `/INCREMENTAL:YES`, the image gains a jump table of `jmp rel32` stubs at the
  start of `.text`, and each function sits in a 32-byte slot: code, `NOP` padding to 16
  bytes, then `INT3` fill — the game's exact layout. **The five complete slots are
  byte-identical: a contiguous 160-byte region of the target reproduced from source.**
- Three further members are identical outside the bytes the linker fills in: the
  constructor (23 of 23 bytes outside its vtable address), the runtime-class getter (2 of 2
  outside the data address) and the compiler-generated deleting destructor (22 of 22 outside
  its two call targets). These come straight from the compiler's object file with
  `check_function.py --object`, which takes the masked positions from the object's own
  relocation table. They are diagnostics, not exact credit. The constructor's instruction
  order also shows the original assigned its members in the constructor body rather than in
  an initializer list.

**Earlier result with a modern compiler.** MSVC 2026 reproduced the same five code bodies,
but padded with `INT3` instead of `NOP` and produced no jump table or slot gaps. That
difference is what identified the padding as toolchain behaviour and is now resolved.

**What does not match yet.**
- Functions that call other code or load data addresses: their bytes depend on link
  layout (the constructor above is the simplest example).
- Two placements are stale: the map's destructors of both classes land on 7-byte functions
  that load the *base* class's vtable and have no body. The vtables show one shared base
  class; in the newer build the derived destructors were evidently inlined into their
  deleting destructors, which call the base destructor directly through the jump table. The
  functions are recorded as unresolved under their real role, not under the stale names.
- The order of functions inside the image and the contents of the jump table depend on
  the link history of the original build.

**Reproducible local check.**

```sh
python3 tools/check_function.py --target "<pinned executable>" --range 49b190:49b1b0 \
    --build <incremental host.exe> --build-range <address>:<address+32>   # address from the build's map
```

Exit code `0` means the whole slot is still exact. After any change to the shared class
declaration, all five checks are rerun; a slot that stops matching is a regression.

## Ledger

The private ledger for this build (`.local/ledger/`) holds one range per discovered
function body (`unresolved` until verified), the incremental-link table (`exact`, linker
origin), the section and header ranges (`unresolved`), the verified functions (`exact`,
authored origin) and their slot padding (`exact`, linker origin). Current totals: 15 813
ranges; 39 396 bytes exact (the 7 846 stubs and the 160 verified bytes); 27 bytes
approximate (the constructor outside its vtable address); 3 047 361 bytes unresolved;
937 865 bytes not yet in any range (mostly padding and unreferenced code); 18 overlapping
ranges where the analyzer's bodies touch; 8 alias groups. Comparing the last two revisions
lists 5 gains and no regressions.
