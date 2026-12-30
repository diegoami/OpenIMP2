# Build and comparison infrastructure

This page records what is known about how the reference executable was built, which tools
are available locally, and how OpenIMP2 builds and compares fixtures. Numbers for the
pinned build live in [the M1 report](REPORT-M1.md); evidence rules in
[the schema](../schema/evidence-1.json).

## Reference build: observations and hypotheses

Observed facts come from the pinned executable and its linker map, read with the tools in
`tools/`. Hypotheses interpret them and are labelled with a confidence.

| Observation | Source | Tool |
| --- | --- | --- |
| PE32, x86, image base 0x400000, subsystem 4.0 GUI, checksum 0 | PE header | `fingerprint.py` |
| Linker version 5.10 | PE optional header | `fingerprint.py` |
| TimeDateStamp 1999-06-04 (UTC) | PE header | `fingerprint.py` |
| Rich header: 10 objects stamped product 0x13 build 8034, 903 objects unstamped | DOS stub area | `peinfo.py` |
| `.text` begins with five `INT3` bytes and then 7 846 five-byte `jmp rel32` stubs (incremental-link table); 39 245 `INT3` bytes follow the table | code bytes | `coverage.py`, `classify.py` |
| The file ends with the `.reloc` section's raw data (no trailing bytes); five sections carry 1 722 bytes of file-alignment fill beyond their virtual sizes, all zero; `.data` declares 70 468 zero-initialized bytes beyond its raw data | section table | `classify.py` |
| Sections `.text .rdata .data .idata .rsrc .reloc`; 16-byte function alignment with `CC`/`90` padding | section table, disassembly | `peinfo.py` |
| Map lists `nafxcw` (MFC), `libcmt`/`libcimt` (CRT) as static libraries, plus `dxguid`, `strmbase` and system import libraries | linker map | `mapsum.py` |
| Map segments named `.text$AFX_*`, `.text$x`, `.rdata$r`, `.xdata$x`, `.CRT$XC*` | linker map | `mapsum.py` |
| Imports `WINMM` in the January map; the shipped image imports `_INMM` instead | map, image | `mapsum.py`, `inspect_inputs.py` |
| The import address table holds 483 imports (478 by name with hint values, 5 by ordinal), 14 terminators and 230 zero padding slots (727 in all); after every DLL's imports the padding is `10 + floor(entries / 5)` slots; the descriptor table is not in memory order | import section | `imports.py` |
| 490 thunks and 1 896 call sites in the code go through the import table, and every one resolves to one import | code bytes, import section | `imports.py` |
| The hint values and ordinal imports of the ten system DLLs equal those of the VC 5 import libraries (458 of 458, 3 of 3); those of the three DirectX DLLs equal the DirectX 6 SDK libraries only; `_INMM.dll` carries the 18 hints of the VC 5 `WINMM` library | import section, import libraries | `imports.py` |

| Hypothesis | Confidence | Basis | What would confirm it |
| --- | --- | --- | --- |
| Compiled with Visual C++ 5.0 (Visual Studio 97), linked with LINK 5.10.7303 (VS97 SP3) | **high** | linker 5.10 in the header; with this toolchain all 1 291 functions of forty-three complete modules are identical outside their relocation sites and the 150 that hold no address are byte-identical with their padding and slot layout (the sixteenth additionally with `/Oa`) | none needed for the code tried; library code is still open |
| Service pack level of the compiler | low | none | comparison builds with each SP level |
| MFC 4.2x and CRT linked statically from the VC5 CD libraries, the RTM set | **high** | `nafxcw:`/`libcmt:` object names in the map. The MFC *headers* of the toolchain match the game: a compiled `CDialog` vtable has the game's 56 slots and `CRuntimeClass` its six fields. 2 984 library functions are located in the image by their bytes, and where the RTM and SP3 libraries differ the image always holds the RTM bytes (104 of 104 such functions present) | none for the library set ([STATUS.md](STATUS.md#libraries-run-time-imports-resources-and-build-inputs-m5-c2)); the service pack level of the *compiler* is still open |
| Final link used `/INCREMENTAL` | **high** | contiguous stub run at the start of `.text`; the same table, `NOP` padding and 32-byte slots appear when linking with `/INCREMENTAL:YES` | none needed |
| Optimizations `/O2` with inlining of functions not marked `inline` (`/Ob2`, or `/Ox`) | **high** | with `/Ob2` all 29 functions of one module are identical outside their relocation sites; with the `/Ob1` that `/O2` implies, four members differ and the compiler emits no standalone constructor, which the game's object has | none needed for this module |
| Linked with the import libraries of Visual C++ 5.0 and of the DirectX 6 SDK | **high** | 458 of 458 named hints and 3 of 3 ordinals of the system DLLs equal the VC 5 libraries; the three DirectX DLLs equal the DirectX 6 libraries and differ from the DirectX 5 and the VC 5 ones | a link with these libraries that reproduces the import section (`imports.py`) |
| GOG renamed the `WINMM` import to `_INMM` in the shipped file | **high** for the library: all 18 hint values equal the VC 5 `WINMM` library's and the image holds no `WINMM` string. Who renamed it is inferred from the equal-length names and the January map | `imports.py`, `mapsum.py` | a publisher-original 1.0.3 executable (not available) |

## Available tools (observed 2026-12-26)

| Tool | Version | Targets | Role |
| --- | --- | --- | --- |
| i686-w64-mingw32-gcc | 13-win32 | 32-bit PE | fixture builds; deterministic with `-Wl,--no-insert-timestamp` |
| gcc | 15.2.0 | x86-64 ELF | fixture builds where no PE compiler exists |
| Visual Studio 2026 Community | 18.11.12306, MSVC 14.51.36231, Windows SDK 10.0.26100.0 | x86 and x64 PE (`vcvars32.bat`), MFC available | modern-compiler comparisons; reproduces simple function bodies but not padding or link layout |
| Ghidra | 12.2 PUBLIC on JDK 25.0.5.1 | analysis | [decompiler baseline](REPORT-M1.md#3-decompiler-baseline); function entries can be seeded before the analysis (`--seed-ilt`, `--seed-file`) |
| GNU binutils | 2.46 | PE32 (objdump) | cross-checks |
| Visual C++ 5.0 + VS97 SP3 | `LINK` 5.10.7303, `C2` 11.00.7303, `C1XX` 11.00.7303, `C1` 11.00.7113, `CL` 11.00.7022 | x86 PE, run under Wine 10 from a private folder | **the reference toolchain** (see below) |

## Reference toolchain

The reference toolchain is proprietary software and is not part of this repository. It was
obtained by the owner from disc images of Visual C++ 5.0 Professional and of a Microsoft
Select disc carrying Visual Studio 97 Service Pack 3, and it lives in a private folder
outside the checkout. Nothing was installed; the compiler runs from a plain folder.

**Integrity.** Before use, the disc images were checked against the checksum lists the
archives publish, and the tools against SHA-256 digests that two other decompilation
projects publish for the same files ([tr03](https://github.com/LostArtefacts/tr03) for the
SP3 compiler and linker, [sdk-decomps](https://github.com/FWGS/sdk-decomps) for the disc
image). Every compared file matched:

| File | Version | SHA-256 (first 16) |
| --- | --- | --- |
| `LINK.EXE` | 5.10.7303 | `04c892989f4cc807` |
| `C2.EXE` | 11.00.7303 | `e75aecaf4073b081` |
| `C1XX.DLL` | 11.00.7303 | `e27df3bb9a37058c` |
| `C1.DLL` | 11.00.7113 | `7f12a4a889c5a027` |
| `CL.EXE` | 11.00.7022 | `bf9f9c74f756fed9` |
| `MSPDB50.DLL` | 5.00.7113 | `730497a2cc447ad0` |

**Assembly.** The base product supplies headers, MFC and CRT libraries and the run-time
tools; the service pack's compiler front ends, code generator, linker, headers and libraries
are laid over it, as an installed system would have them. `MSVCP50.DLL` must sit next to the
linker because its disassembler module imports it. Both the RTM and the SP3 library sets are
kept. The game was linked with the RTM set (the libraries of the base product) by the SP3
linker: `tools/libmatch.py` locates the functions of both sets in the image, and wherever
their bytes differ the image holds the RTM bytes ([STATUS.md](STATUS.md#libraries-run-time-imports-resources-and-build-inputs-m5-c2)).
A raw disc image in Media
Descriptor format is converted with `tools/mdf_to_iso.py`, which copies only the 2048 data
bytes of each Mode 1 sector.

**Running it.** Under Wine, from the toolchain folder, with `INCLUDE` and `LIB` pointing at
its header and library folders:

```sh
wine BIN/CL.EXE /nologo /W3 /GX /O2 /Ob2 /MT /c candidate.cpp host.cpp   # INCLUDE and LIB also cover MFC
wine BIN/LINK.EXE /NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe candidate.obj host.obj nafxcw.lib
```

Two clean builds differ in one byte, the link timestamp written by the linker; a fixed
clock (`libfaketime`, not yet installed) will be needed to pin it for whole-file identity.
The linker's output also depends on the C run-time it runs on (it sorts import names and
folds identical functions with a library `qsort`), so final links must use the period
`MSVCRT.DLL` rather than Wine's built-in one.

**Repeated on a second site.** The procedure was repeated in an isolated cloud machine with
another Linux distribution and another Wine version. The toolchain was assembled again from
the original packages and checked file by file against recorded digests (2 116 files, no
difference), and the same module gave the same results: its linked image differs from the
local one in two bytes of 337 408, both in the timestamp field. Two facts came with it:

- The object file embeds the path of its source. Objects built from different paths differ
  in their symbol and string tables and grow with the length of that path, while the bytes
  of every function stay the same. So objects are compared function by function; the linked
  image is the stable output.
- At that site the link failed under the NT-flavoured Windows versions of Wine and succeeded
  with the Windows version set to `win98` (observed there with Wine 9.0; the local
  environment, Wine 10, did not need it).

**Facts about this compiler and linker, observed while reproducing one module.**

- Functions are emitted in source order, each in its own COMDAT section, and the linker
  keeps that order inside an object's block. The initializers of a unit's global objects
  come first; they are static, so no map and no jump-table stub names them.
- A unit's class records, named constants and floating-point literals are written to one
  read-only data section ahead of its code; its vtables follow the first function that
  needs them. An unused file-scope `const` is not emitted.
- With `/INCREMENTAL:YES` every function is padded with `NOP` to a multiple of 16 bytes and
  followed by at least 16 bytes of `INT3`; each also gets a five-byte jump-table stub.
- A class with a virtual destructor gets one scalar deleting destructor; the vector deleting
  destructor is emitted as an alias of it, so both names share one address.
- A constructor or destructor defined outside the class is still inlined at every use under
  `/Ob2`, but its standalone copy is emitted as well. A member function defined inside the
  class is not emitted at all when every use is inlined.
- Identical branches are merged but the comparison that selected them is left behind as a
  dead flag-setting instruction.
- The linker places zero bytes before a vtable. They are in no section of any object file
  and appear in the linked output only, so they are of linker origin; by what rule their
  number is chosen (8, 16, 20, 24 or 32 were observed) is not established.
- An implicitly declared destructor is emitted as a jump to the base class's destructor;
  a destructor with a user-written empty body stores the vtable pointer first. Where the
  base destructors are inline, only the last such store survives.
- A virtual function new to a derived class takes the slot where its *name* is first
  declared in that class, and overloads of one virtual name take their slots in reverse
  declaration order. A virtual call made through an object rather than a pointer or a
  reference is bound to the function directly.
- Under `/Ob2` a function defined later in the unit is inlined into its callers as well,
  and arguments of the callee that it never reads leave no trace in the caller.
- The optimizer may place a local object in the slot of a parameter that is no longer
  used: such a function reads its argument once and then works on the slot. A class
  parameter passed by value is constructed by the caller in the callee's argument slot
  and destroyed by the callee.
- A structure that a function returns through its hidden result pointer is written
  directly into a local initialised from the call; a local assigned from the call is
  copied from a temporary.
- A constructor that initialises its members in an initializer list emits the surviving
  vtable pointer store *after* the member stores; with assignments in the body it comes
  first. A copy constructor written with an initializer list keeps both stores, the base
  class's and its own, its own last; with assignments in the body the base class's store
  is eliminated and its own is moved to the top. The fourth unit shows the
  initializer-list form throughout. The original's copy constructors take a non-constant
  reference and its assignment operators return `void` (decorated names
  `??0…@AAV0@@Z` and `??4…@QAEXABV0@@Z`); any other form is a different symbol.
- `if (f()) f()->g();` calls the virtual function twice. Where the image calls it once,
  the source kept the result in a local.
- The order of the generated blocks follows the nesting of the conditions, not their
  meaning: which branch is laid out after which and which `return` blocks are duplicated
  identify the written form (a condition nested inside `if (a != this) { … } return 1;`
  gives one return block shared with the end, and two jumps into one `return 0`). The
  operands of a comparison keep the order in which they were written.
- A value type with a converting constructor from the library's point type and a
  conversion operator back to it reproduces every copy in the fourth unit's
  mouse-tracking code: a copy goes through a temporary and loads both words before
  storing them. An assignment operator for the same conversion gives interleaved loads
  and stores instead.
- An aggregate `{0, 0}` declared ahead of an `if` whose body constructs an object from it
  gives two zero registers set up before the test and the two stores inside, in reverse
  order.
- Loops over the library's list template follow its `GetNext(POSITION&)` idiom:
  `node = pos; pos = node->pNext; value = node->data`, which compiles to
  `mov eax,ecx; mov ecx,[ecx]; mov eax,[eax+8]`. A list class modelled on the template
  keeps the template's element loop although it has no effect; an inline function with
  an empty body reproduces it.
- `delete this` is a null test, then `push 1; call [vtable+4]`.
- A function that is defined *before* its caller is inlined by the front end only when it
  is declared `inline`; otherwise the call stays. A function defined *after* its caller
  is inlined by the back end under `/Ob2`. The fourth unit's two removal functions report
  one source line and share one loop: a single inline helper defined ahead of both
  reproduces both functions exactly, which no flag-carrying single function did.
- The back end of the original release was tried on the fourth unit: it reproduces six
  fewer of its functions than the service pack's back end at the same source and fixes
  none, so the game's back end is the service pack's (`C2` 11.00.7303) for this unit. The
  release back end is kept for reference only.
- An explicit null test in front of a call to an inline getter (`p && p->get()`) keeps the
  getter's own conditional unmerged (`test; je exit; jne +4; xor; jmp +3; load; test; je
  exit`); written as the call alone (`p->get()`), the compiler folds the two exits into
  one. The fourth unit's drawing functions show the unmerged form.
- An inline member that the image calls only through the vtable, with its standalone copy
  in another unit, must not be given a body in the unit being rebuilt: the back end expands
  a body it can see, where the original did not. Such members are defined in a second
  translation unit and compared with the copies other units hold.
- The back end expands functions defined later in the file in rounds: small callees first,
  and nested calls inside an expanded body are expanded only in small callers. In a large
  caller the nested library calls stay real calls, which is visible in the image (the unit
  keeps standalone copies of exactly those library functions). An iterator object is kept
  in memory by a caller with many live values and moved to registers by a small one.
- The game's point type converts to a plain size structure as well as to the library's
  point; a conversion to the library's size class instead makes the library's
  point-and-size rectangle constructor ambiguous. With two conversion operators, the
  compiler cannot choose between them in a copy-initialisation, a cast or a return
  value (`C2668`, `C2440`): such conversions are written as two-argument constructions,
  and function arguments resolve on their own. The point's own operators run vertical
  first. A type deriving from the library's point, or from the point structure, breaks
  the functions that matched with the conversion operator, so it stands alone.
- The game's rectangle type derives from the library's rectangle, is constructed from
  a library rectangle through the API copy and assigns through the library's own
  copy-assignment (a block copy that keeps two register pairs). Its two constructors
  differ in what the optimizer folds: point-and-size folds a constant point into
  immediate stores when the size is an explicit object, and keeps it in two zero
  registers when the size comes through the implicit conversion.
- The compare tree the back end makes of a `switch` depends on the *set* of its case
  values, not on their order in the source (swapping whole `case` blocks changes
  nothing). Labels stacked on `default:` leave the tree. Up to three sparse values become
  a chain — subtractions when the values lie close together, compares otherwise — and a
  sub-tree of four or more values takes its lower median as pivot. A pivot that leads to
  the default body, with nothing but default on its left, becomes one `compare; jle
  default`. The tree decides the layout: a case body and a sub-tree can follow the
  epilogue. Case values that only the default body handles are therefore invisible in
  the image except through that shape, and any set that gives the same shape reproduces
  the bytes.
- Which callee-saved register a value receives follows the order of the declarations
  that first use it: in the fifth unit's constructor, with the extended-style local
  declared after the style local, `this` is kept in `edi` and the argument in `esi`;
  declared before it, `this` is in `esi` and the argument in `edi`, with no other byte
  changed. The parameter's name, the order of the member-initializer list and `register`
  change nothing. An `int` local in place of a `short` one that receives a 16-bit member
  moves the sign extension to the load and compares 32 bits. A rectangle built from a
  point and a size that arrive through conversion operators loads the size first, sums
  both pairs and stores last; built from explicit point and size constructions it loads
  point first, keeps each sum in the point's register and stores as it computes.
- The order in which two related locals are evaluated decides whether the back end keeps
  a rectangle's extremes in registers. In the fifth unit's paint handler, declaring
  `int height = rect.Height(), width = rect.Width();` before the `BitBlt` call (the same
  two declarations in that order give the same bytes, as does computing bottom minus top
  before right minus left) makes the compiler compute both and load the origin once
  before pushing the call's arguments; with width first it keeps the constant-zero
  register to the end of the function and computes the extents lazily from memory (14 of
  374 compared bytes differ; reading them at the call differs in 123).
- A nested `if` around a `while` over a list that may be absent gives two separate null
  tests that both leave the loop; a conditional expression in a `for` gives one merged
  test. An object released explicitly before its scope ends runs the cleanup copy
  again at scope end; the normal path flows into the unwind copy of the destructor.
- The front end expands no inline function at all (`/Ob0` keeps even `inline`
  functions as calls); the back end does all of it (`/Ob1` marked functions only,
  `/Ob2` any suitable), in rounds with a budget per caller. A helper defined later in
  the file is expanded first and its own inline calls afterwards, so the helper's
  return value stays in the return register and is copied where it is used as `this`,
  a conditional around a call cannot merge, and in a large caller the nested library
  calls stay real calls — the unit keeps standalone copies of exactly those. A helper
  that calls another helper (`return Next();`) is expanded where a helper with the
  same code duplicated is not. A class derived from the library's list template, with
  no constructor of its own, runs the library constructor's body and then stores its
  own vtable pointer, last; the plain template's constructor stores it in the middle.
- The class-key a type is first declared with decides its decorated name throughout the
  unit: `class X;` followed by `struct X { … }` mangles `X` as a class (`VX`) and warns
  `C4099`; a definition alone mangles by its own class-key. The decorated names in the
  map are therefore evidence of how the original headers declare a type, and the candidate
  must declare it the same way or the symbol differs. (`D` is `char`, `F` `short`,
  `H` `int`, `J` `long`, `K` `unsigned long`, `N` `double`; `U` a struct, `V` a class.)
- A constructor that assigns its scalar members in its body keeps immediate stores
  (`mov [this+k],0`). The same members in a member-initializer list make the compiler hold
  the constant in a callee-saved register (an extra `push`/`pop` of `ebp`, or `ebx` when
  a zero register is already needed), and a class member with a constructor is then
  constructed first with the vtable pointer store placed after the initializer-list stores.
  Which form the original used is read from the image: a store from a zero register means
  the list, an immediate store means the body.
- A static data member with a destructor gets a guarded destructor wrapper: the `atexit`
  callback tests a flag byte (`test al,cl; jne; or cl,al; mov flag,cl`) before running the
  destructor, and the compiler also emits a guard-check stub (`mov al,[flag]; and al,1`)
  that nothing calls. A plain global gets a plain wrapper (`mov ecx,object; jmp dtor`) and
  no stub. Both register with `atexit` from the dynamic initializer.
- The service pack's library list template (`CList`) frees its node blocks when the last
  element goes: `FreeNode` ends with `if (m_nCount == 0) RemoveAll();`. A removal that
  walks the nodes and then calls the block-chain free is therefore the stock template
  expanded, not custom code. `CPlex::Create` is the out-of-line helper `(head-slot, count,
  element size)` that chains the previous block at offset 0; `CPlex::FreeDataChain`
  walks that chain.
- Two calls in an `if`/`else` that differ only in one immediate (`SendMessage(…,2,…)`
  against `SendMessage(…,3,…)`) merge into one call with a conditional push
  (`test; je L3; push 2; jmp M; L3: push 3; M:`); a conditional expression as the
  argument instead computes the value branchlessly (`neg; sbb; add`) before the pushes.
- A guard whose body ends in `return` is laid out with the body as the fall-through when
  the condition is written `if (x != k) { …; return; }` (`je` to the tail) and with the
  tail as the fall-through when written `if (x == k) { …; return; }` (`jne` to the tail).
- `return a == b;` in a function returning `char` is `xor ecx,ecx; cmp; sete cl; mov al,cl`;
  `return 0;` after it is `xor al,al`. A conditional expression with an `int` zero
  (`c ? member : 0`) gives `xor eax,eax` instead; casting the zero to the member's type
  (`(unsigned char)0`) gives the byte form.
- The operands of a comparison keep the order written (`cmp` reads its second operand as
  the left one in the source): `target != target_` is `cmp target,target_`, and a
  rectangle field compared with a member reloads the member into the register the
  source names second. A pointer that is stored through and then deleted is loaded once
  when it is a local (`mov ecx,[member]; cmp; mov [ecx+k],0; je; … call [edx+4]`) and
  reloaded for the `delete` when the expression names the member twice.
- The back end's per-caller inlining budget in the image is tighter than the candidate's
  in three places of the fourth unit: the library list's `RemoveAll` stays a real call
  inside an expanded `RemoveAt` in two functions where the candidate's back end expands
  it; in one large function the image keeps a recursive member and one iterator call
  real that the candidate expands; and the iterator's result-register copy. Placement
  (top, before, after the caller), `inline` marking, `#pragma inline_depth`,
  `#pragma auto_inline`, `/Ob1` and the loop's written form were all tried without
  change; this remains the one open compiler question of the unit.
- The compiler writes `__FILE__` exactly as the path is given to it. A unit that passes
  its own file name to a function carries a literal that depends on the build's drive
  letter and folder; compiling the source under the original's drive letter and folder,
  which a drive mapping in the Wine prefix provides, reproduces the literal and its
  symbol name.
- A file-scope object initialized from a function that returns its type by value and
  is inlined is built through a temporary on the stack: `push ecx`, the function's
  stores into `[esp+n]`, then a copy of the whole object into the variable
  (`mov eax,[esp]; mov [var],eax; pop ecx`). Initialized by a constructor — directly,
  or copy-initialized from `T()` — the same object is filled in place and the
  temporary is elided; the return value of a function is not.
- A class's vtable in the image is a check of the class's declarations: every slot
  leads through the jump table to a function that the map, the library match or the
  candidate names, and the slot of an inline member of a header leads to the
  standalone copy the link kept, in whichever unit it is. Overloads of one virtual
  name take their slots in reverse declaration order (above). On the fourth unit
  this swapped two virtuals of a base class that had been declared the other way
  round and revealed four inline members of a base class that stood as placeholders.
- Open observation: the map of the earlier build names the game's three
  function-local static variables with the scope `?2` (`?name@?2??function…`), while
  both front ends of the reference toolchain (the base product's and the service
  pack's) name a function-local static `?1` in every source form tried (inline and
  non-inline members, in-class and out-of-class definitions, static and free
  functions, `extern "C"`). The three variables are zero-initialized and never
  written, so no compared byte depends on them; whether the difference marks a
  front end other than the two tried is not established.
- Comparing a function in the object file masks exactly the positions in its relocation
  table (`check_function.py --object`, `tools/coff.py`); comparing a data object in a
  linked image masks the fields the target's base relocation table lists
  (`tools/peinfo.py`, used by `module_evidence.py`). Both are diagnostics, never exact credit.

## Versioned build manifest

`tools/build_fixture.py` writes `build.json` next to every fixture build. It records the
compiler and its version line, the flags, the SHA-256 of every source and object file and
the size and SHA-256 of the output. A manifest is a claim about one build; two builds with
equal manifests and equal output digests are reproducible.

```sh
python3 tools/build_fixture.py --out .local/fixtures/a    # or: py -3 tools\build_fixture.py --out .local\fixtures\a
python3 tools/build_fixture.py --out .local/fixtures/b
python3 tools/compare_bytes.py .local/fixtures/a/toy.exe .local/fixtures/b/toy.exe --out .local/fixtures/compare.json
```

`compare_bytes.py` streams both files and reports sizes, digests, differing byte counts,
the first and last differing offset and the number and length of differing runs. Runs with
offsets go to the private report; the console shows aggregates. Exit code `0` means raw
identity. `--normalize pe-timestamp` ignores the PE TimeDateStamp in both files; it explains a
difference but is never exact credit. A missing input exits with `3`.

### Results on the toy fixture (original code, no game material)

| Check | Result |
| --- | --- |
| Two clean builds, mingw 13, `-std=c99 -O2 -fno-ident` | identical length and SHA-256 (`74454baa02dc…f4276`) |
| Same sources with `-O0` instead of `-O2` | different length; about 13% of compared bytes equal |
| One changed byte, an inserted byte, a truncated tail, extra trailing bytes, a missing file | each detected with the expected offset or exit code |

## Range ledger

`tools/ledger.py` keeps a private ledger per target digest and source revision. Every range
of the image is recorded with a kind (code, data, stub, padding, header, resource, import,
reloc, alignment, overlay), an origin (authored source, library, runtime, linker, resource),
a status (`exact`, `approximate`, `unresolved`), a label and an evidence reference. Overlaps
and aliases are reported, never merged; uncovered bytes stay visible as gaps; comparing two
revisions lists regressions and gains per label. Ledgers and their evidence live under
`.local/`.

`exact` means raw equality with a source-built output, established by a comparison tool.
Nothing else earns it: the linker-produced jump table is `approximate`, because its stubs
hold addresses that depend on the link. A status that is lowered deliberately is declared in
the ledger with its reason (`reclassify`); a comparison then reports those bytes as
reclassified, apart from regressions, so an accounting correction never passes for a build
change nor hides one.

`tools/ledger_base.py` builds the part of a ledger that needs no private evidence from the
executable and the function listing (layout, jump table, function bodies), and
`tools/reconcile.py` checks a ledger against the whole-file classification of
`tools/classify.py`: each range's kind against the classes of its bytes, each byte counted
once by status and origin, uncovered bytes by class.

`tools/libmatch.py` locates the functions of static libraries in an image by their bytes
outside the relocation sites (a masked comparison: evidence of origin, never exact credit),
with two rules against false attributions: a located function may not overlap a longer
located one, and it must start where a function or an undiscovered stretch starts. Two
versions of one library can be compared through labels. `tools/input_audit.py` scans
candidate sources for placeholder markers, empty or constant-returning bodies, literal
bytes and strings copied from the reference.

## Constraints on exact matching

- **Compiler.** Resolved for the code tried so far, with open differences in the fourth
  unit: with the reference toolchain and `/O2 /Ob2`, all 1 291 functions of the first,
  second, third, fifth, sixth, seventh, eighth, ninth, tenth, eleventh, twelfth, thirteenth, fourteenth, fifteenth, sixteenth, seventeenth, eighteenth, nineteenth, twentieth, twenty-first, twenty-second, twenty-third, twenty-fourth, twenty-fifth, twenty-sixth, twenty-seventh, twenty-eighth, twenty-ninth, thirtieth, thirty-first, thirty-second, thirty-third, thirty-fourth, thirty-fifth, thirty-sixth, thirty-seventh, thirty-eighth, thirty-ninth, fortieth, forty-first, forty-second, forty-third and forty-fourth modules and 308 of the fourth unit's 333 are
  identical outside their relocation sites; the 247 that contain no address are
  byte-identical in the linked images with their padding and filler. Functions that call other code or load
  data addresses carry
  link-dependent bytes and can only be verified inside a link that places those targets
  at the game's addresses. The fourth unit's 25 differing functions fall into four
  shapes: the iteration over a view's subviews (13), the order of loads and stores
  around a call (6), inlining decisions (4) and register spills in two large functions
  (2); the source shape of each is still being sought, and 3 of its functions are not
  emitted by the candidate ([the breakdown](STATUS.md#fourth-module-m5-in-progress)).
- **Link order and jump table.** The image keeps 7 846 jump stubs and orders functions by
  the original build's link history. A small incremental link reproduces the *structure*;
  reproducing the *order* of the real build is the next research question.
- **Library set.** MFC and CRT code comes from binary libraries: the RTM set, now
  established. Matching it needs exactly those library files as link inputs, kept as
  library origin; their code is located in the image outside its relocation sites and can
  only be exact inside a link at the game's addresses. The game's Rich header records no
  SP3 resource converter although the linker is the SP3 one: a mixed installation.
- **Timestamps.** The PE time stamp and other link times must be fixed to the original's.
- **Import libraries.** The import section carries the hint values and ordinal imports of
  the libraries it was linked from: the Visual C++ 5.0 system import libraries and, for the
  three DirectX DLLs, the DirectX 6 SDK libraries (`tools/imports.py`). A matching link
  needs exactly those. The import address table follows the incremental link's layout:
  `10 + floor(entries / 5)` zero slots after each DLL's imports, and a descriptor order
  that is the linker's own sort.
- **GOG modification.** The pinned file imports `_INMM.dll`, which is the `WINMM` import
  under another name (all 18 hint values equal the VC 5 `WINMM` library's). A build must
  use that import name to match the pinned file.
