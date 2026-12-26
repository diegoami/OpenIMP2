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
| Type and structure evidence | measured for one module | both classes of the module typed from decorated names and code: 21 signatures, member layouts (16 and 36 bytes), the base classes and the vtable slot counts (14 and 19); eight file-scope objects of the unit known by size and initializer only; two classes reached from it typed in part (38 and at least 121 slots) | map names, runtime-class records, vtables, disassembly and the recompiled code agree |
| Decompiler success | measured | 15 787 of 15 793 eligible functions (99.96%), 5 timeouts, 1 error | `DecompBaseline.java` |
| Compilation | measured | **29 of 29** functions of the first module compile with the reference toolchain (VC 5.0 SP3, `/O2 /Ob2 /MT /GX`) into one object with the same symbols and the same layout | `module_evidence.py`, private source |
| Exact function matches | measured, not complete | **10 of 29** byte-identical to their target ranges in two clean linked builds. The other 19 are identical too outside 43 relocation sites (1 048 of 1 048 compared bytes over all 29), a diagnostic that is not exact credit | `module_evidence.py` |
| Unique matching bytes | measured, not complete | **768** contiguous code bytes of the target in two blocks (473 code, 71 `NOP` padding, 224 `INT3` filler) and **58** data bytes; 1 046 of the module's 1 220 code bytes are equal | `module_evidence.py` |
| Data coverage | measured for one module | 8 of 8 data objects of the module are in the linked output with a documented origin: two string literals, three floating-point constants and eight filler bytes byte-exact (58 bytes), two runtime-class records exact in their plain fields, two vtables of the expected size. Whole-program data: unknown | `module_evidence.py` |
| Whole-file identity | not attempted | open: function and jump-table order, link-dependent addresses, library set, import rename, link timestamp | [BUILD.md](BUILD.md) |
| Outstanding regressions | 0 | re-check after the shared declarations and compiler options changed: no previously exact byte lost coverage (39 396 bytes compared) | `ledger.py` |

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
- `check_function.py --object` compares a function straight from the compiler's object file,
  masking exactly the positions the object's own relocation table marks as link-dependent.
  The constructor is identical in all 23 bytes outside its vtable address, which shows the
  original assigned its members in the constructor body rather than in an initializer list.
  This comparison is a diagnostic and never exact credit.

**Earlier result with a modern compiler.** MSVC 2026 reproduced the same five code bodies,
but padded with `INT3` instead of `NOP` and produced no jump table or slot gaps. That
difference is what identified the padding as toolchain behaviour and is now resolved.

## First complete module (M4)

The module is one translation unit of the game's user-interface framework with two classes
(23 map symbols: 21 functions and two aliases) plus eight file-scope objects whose
initializers the compiler generates. Everything the unit puts into the image is now
re-implemented and compared; the source, class names and member names stay private.

**Hierarchy, from the image itself.** Each class carries a runtime-class record that names
the class, gives its size and points to its base's record. Following them shows that both
classes derive from the game's root class, which derives from MFC's `CObject`. The root
class adds five virtual functions and overrides one; 1 618 vtables in the image share those
slots. The two module vtables have 14 and 19 slots. The constructors assign the base-class
members in the body, the deleting destructors call the destructors through the jump table,
and one helper is inlined at each of its three uses (the object has no copy of it).

**Compiled against the MFC of the reference toolchain.** The module's code calls into MFC
(`DECLARE_DYNCREATE`, a non-virtual window method that ends a modal loop, one that enables a
window), so the candidate is compiled against the MFC headers that ship with the toolchain.
They are the right version: a compiled `CDialog` vtable has the same 56 slots as the game's
and `CRuntimeClass` the same six fields.

**What a unit contains, read from the image.** The compiler emits the initializers of a
unit's global objects ahead of every other function, and the linker lists none of them. The
eight short functions directly before the module's first function are such initializers:
two 8-byte and two 16-byte objects zeroed member by member, one 4-byte object, two periods
of one sixty-fourth of a second and a `short` computed from one of them. Their constants sit
in the unit's read-only data right after the class records. The January map leaves the same
496 bytes between the preceding unit's last listed function and this unit's first, which
fits the same initializers in that build; its image is not available to confirm it. By the
same rule, the 16-byte function directly after the module's last function is the next
unit's first initializer.

**Compiler options.** `/O2` alone does not reproduce the module. The option that matters is
inlining of functions *not* marked `inline` (`/Ob2`, also part of `/Ox`): both constructors
exist as standalone functions in the object although every use in the unit is inlined, and
with the `/Ob1` that `/O2` implies the compiler emits no standalone constructor at all. With
`/O2 /Ob2` all 29 functions come out identical outside their relocation sites.

**Results.**

| Comparison | Result |
| --- | --- |
| Object file, outside the relocation sites (diagnostic) | 29 of 29 functions, 1 048 of 1 048 compared bytes; 43 relocation sites of 172 bytes |
| Linked with `/INCREMENTAL:YES`, two clean builds | 10 of 29 functions byte-identical; 768 contiguous bytes in two blocks of 160 and 608 bytes |
| Function set and order in the object | the same 29 functions in the same order as the target (21 listed symbols and 8 initializers) |
| Distances between consecutive functions | equal for all but two, where the test link places MFC inline functions that came from other objects in the real build |
| Data: two runtime-class records | present, 0x18 apart, exact in size, schema and terminator fields (24 of 24 compared bytes); pointers link-dependent |
| Data: three floating-point constants after the records | byte-identical (24 bytes), in the same order: the period, 576 and −1 |
| Data: eight zero bytes before the first vtable | byte-identical |
| Data: two vtables | present, 0x48 apart as in the target, 14 and 19 slots in the target's order; every entry a link-dependent address |
| Data: two name literals | byte-identical (26 bytes) |

**What is determined and what is not.** The bytes fix behaviour, member offsets, argument
types and calling conventions. They do not uniquely fix the source text: four spellings of
one small member compile to the same bytes, and one branch in it survives only as a dead
test. The eight file-scope objects are known by size and initializer only; their types are
modelled by shape. Four functions reached from the module are known only by shape; their
names are placeholders in the private source. The target carries eight more zero bytes
between the constants and the first vtable than the rebuild does: an unidentified
zero-valued object or linker padding. The objects' own storage is zero-initialized and
not on disk; it is tracked separately.

**Earlier correction.** An earlier note called the map's two destructor placements "stale".
That was wrong: the 7-byte functions *are* the two destructors. Their bodies are empty, the
base-class destructors are empty and inline, so each compiles to a single store of the root
base class's vtable. They reproduce like the other members.

**What does not match yet.**

- Nineteen functions contain addresses the linker fills in (vtable addresses, call targets,
  global variables, class records). They can only match inside a link that places those at
  the game's addresses.
- The order of functions inside the image and the contents of the jump table depend on
  the link history of the original build.

**Reproducible local check.**

```sh
python3 tools/module_evidence.py --target "<pinned executable>" --members <private members.json> \
    --object <module.obj> --build <incremental host.exe> --map <host.map> --pad 16 \
    --out <private report.json> --summary <public summary.json>
```

The summary holds counts and byte totals only. After any change to a shared declaration, a
compiler option or a link input, the module is rebuilt twice and compared again; the ledger
diff between revisions lists any exact byte that lost coverage.

## Ledger

The private ledger for this build (`.local/ledger/`) holds one range per discovered
function body (`unresolved` until verified), the incremental-link table (`exact`, linker
origin), the section and header ranges (`unresolved`), the verified functions (`exact`,
authored origin), their padding and filler (`exact`, linker origin), and the first module's
data objects. Current totals: 15 856 ranges; 40 062 bytes exact (the 7 846 stubs, 768
bytes of the module's code, padding and filler, 58 bytes of its data); 927 bytes
approximate (19 functions outside their relocation sites and 4 data objects outside their
pointer fields); 3 047 347 bytes unresolved; 937 519 bytes not yet in any range (mostly
padding and unreferenced code); 39 overlapping ranges where the analyzer's bodies touch; 21
alias groups. Comparing the last two revisions lists 18 gains (666 bytes) and no
regressions.
