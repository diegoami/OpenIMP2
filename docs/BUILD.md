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
| `.text` begins with 7 846 five-byte `jmp rel32` stubs (incremental-link table) | code bytes | `coverage.py` |
| Sections `.text .rdata .data .idata .rsrc .reloc`; 16-byte function alignment with `CC`/`90` padding | section table, disassembly | `peinfo.py` |
| Map lists `nafxcw` (MFC), `libcmt`/`libcimt` (CRT) as static libraries, plus `dxguid`, `strmbase` and system import libraries | linker map | `mapsum.py` |
| Map segments named `.text$AFX_*`, `.text$x`, `.rdata$r`, `.xdata$x`, `.CRT$XC*` | linker map | `mapsum.py` |
| Imports `WINMM` in the January map; the shipped image imports `_INMM` instead | map, image | `mapsum.py`, `inspect_inputs.py` |

| Hypothesis | Confidence | Basis | What would confirm it |
| --- | --- | --- | --- |
| Compiled with Visual C++ 5.0 (Visual Studio 97), linked with LINK 5.10.7303 (VS97 SP3) | moderate | linker 5.10 in the header; no VC6 compiler stamps in the Rich header; public toolchain histories | a byte-identical recompilation of any function with that toolchain |
| Service pack level of the compiler | low | none | comparison builds with each SP level |
| MFC 4.2x and CRT linked statically from the VC5 CD libraries | moderate | `nafxcw:`/`libcmt:` object names in the map | matching MFC function bodies against the library objects |
| Final link used `/INCREMENTAL` (jump table left in the image) | high | contiguous stub run at the start of `.text` | none needed; affects only how a match could be reproduced |
| Optimizations `/O2` or similar with `/Ob1`-style inlining | low | typical for the era; many 13-byte accessors exist | comparison builds |
| GOG renamed the `WINMM` import to `_INMM` in the shipped file | moderate | equal-length names, map lists `WINMM`, no `WINMM` string in the image | a publisher-original 1.0.3 executable (not available) |

## Available tools (observed 2026-12-26)

| Tool | Version | Targets | Role |
| --- | --- | --- | --- |
| i686-w64-mingw32-gcc | 13-win32 | 32-bit PE | fixture builds; deterministic with `-Wl,--no-insert-timestamp` |
| gcc | 15.2.0 | x86-64 ELF | fixture builds where no PE compiler exists |
| Visual Studio 2026 Community | 18.11.12306, MSVC 14.51.36231, Windows SDK 10.0.26100.0 | x86 and x64 PE (`vcvars32.bat`), MFC available | modern-compiler experiments; **not** the reference toolchain |
| Ghidra | 12.2 PUBLIC on JDK 25.0.5.1 | analysis | [decompiler baseline](REPORT-M1.md#3-decompiler-baseline) |
| GNU binutils | 2.46 | PE32 (objdump) | cross-checks |
| Visual C++ 5.0 / VS97 SP3 | **not installed** | — | required for exact matching (M3 onward) |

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
of the image is recorded with a kind (code, data, stub, padding, header, resource), an origin
(authored source, library, runtime, linker, resource), a status (`exact`, `approximate`,
`unresolved`), a label and an evidence reference. Overlaps and aliases are reported, never
merged; uncovered bytes stay visible as gaps; comparing two revisions lists regressions and
gains per label. Ledgers and their evidence live under `.local/`.

## Constraints on exact matching

- **Compiler.** The reference code was produced by a 1999 compiler. A modern compiler emits
  different code for the same source, so exact function matches require the original
  toolchain, which is not installed. Until it is available, compilation results are
  reported as failed matches, never as progress toward identity.
- **Incremental link table.** The image keeps 7 846 jump stubs whose order follows the
  developer's incremental link history. A clean link cannot recreate that history; whether
  a fresh `/INCREMENTAL` link reproduces the same order is an open research question.
- **Library code.** MFC and CRT code is linked from binary libraries. Matching it needs the
  same library files, not reconstructed source; it is tracked as library origin.
- **GOG modification.** The pinned file imports `_INMM.dll`. A build must use that import
  name to match the pinned file, which differs from a publisher-original executable.
