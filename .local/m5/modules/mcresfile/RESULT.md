# McResFile.obj module result (private)

Complete: all 14 code members match the pinned image outside relocation sites, all 7 data
objects match outside relocation sites, nothing is missing, and the two clean builds agree
apart from timestamps.

## Files

Module tree (`.local/m5/modules/mcresfile/`):
- `src/McResFile.cpp` — candidate source (VC 5.0 SP3, `/nologo /W3 /GX /MT /c /O2 /Ob2`)
- `src/decls.h` — shared value types (`GPoint`, `GRect`, `GBytes`, `GFlag`)
- `src/host.cpp` — link stand-ins only for `MemFile::Open/Close`, `RsrcFile::Open/Close/GetData`
  and `main`; no candidate code
- `compile.sh`, `build.sh` — isolated toolchain scripts using `D:\mrf`, tags `mrf-a` / `mrf-b`
- `members.py`, `members.json` — member table for `tools/module_evidence.py`
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`McResFile.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, `cl.log`, `cl3.log`, `link.log`)

Evidence (`.local/evidence/modules/`):
- `mcresfile-a.json`, `mcresfile-a-public.json`, `mcresfile-b.json`, `mcresfile-b-public.json`
- `reports-mcresfile-a/` (21 linked reports), `reports-mcresfile-b/` (21 linked reports)
- `input_audit_mcresfile_private.json`, `input_audit_mcresfile_public.json`

Scratch experiments under `.local/m5/exp/mcresfile/` (`variants.cpp`, `variants2.cpp`,
`variants3.cpp`, `compile_exp.sh`) were used to solve `GetRes`; not build inputs.

## Boundaries and ownership

- Owned target code: `0x4aca60` .. `0x4ace34` (`0x4ace30 + 5`), except the foreign QuickDraw
  COMDAT `??1PixMap` at `0x4acb00` (15 bytes, followed by NOP/INT3 filler to `0x4acb20`),
  which sits between the `gRect2` and `gFlag` initializers and is not a member here.
- Neighbouring code outside the module: previous region ends before `0x4aca60`; after the
  last member (`0x4ace30..0x4ace34`) comes NOP/INT3 filler `0x4ace35..0x4ace4f`, and the
  next module (McWindow) begins at `0x4ace50`.
- `GetRes` (`0x4acc90`, 79 bytes) is now solved: the original source has a local count
  (`int count = theResFiles.count_; for (int i = count - 1; ...)`), which makes the optimizer
  emit `mov eax,[data_]; xor edx,edx; lea ecx,[eax+esi]; mov eax,[eax+esi+8]` instead of the
  earlier `mov ecx,[data_]; add ecx,esi; mov eax,[ecx+8]`. It matches 67/67 unmasked bytes
  with 3 relocations; no remaining code mismatch.

## Members (target entries and sizes)

Code (14 rows; `from` locators are relative to `?CloseResFile@@YAXF@Z` in the test host;
target entries are absolute):

| # | name | target entry | size | kind / locator |
|---|------|-------------|------|----------------|
| 1 | `_$E2` | `004aca60` | 13 | code; `from` `?CloseResFile@@YAXF@Z` `-0x140` (gPoint1 init) |
| 2 | `_$E5` | `004aca80` | 13 | code; `from` `-0x120` (gPoint2 init) |
| 3 | `_$E8` | `004acaa0` | 23 | code; `from` `-0x100` (gRect1 init) |
| 4 | `_$E11` | `004acad0` | 23 | code; `from` `-0xd0` (gRect2 init) |
| 5 | `_$E14` | `004acb20` | 30 | code; `from` `-0xa0` (gFlag init) |
| 6 | `_$E19` | `004acb50` | 26 | code; `from` `-0x70` (`theResFiles` init) |
| 7 | `_$E17` | `004acb80` | 41 | code; `from` `-0x40` (`theResFiles` static-destructor wrapper) |
| 8 | `?CloseResFile@@YAXF@Z` | `004acbc0` | 23 | code |
| 9 | `?OpenResFile@@YAFPBD@Z` | `004acbf0` | 123 | code |
| 10 | `?GetRes@@YAPAXKH@Z` | `004acc90` | 79 | code |
| 11 | `??0?$array@VRsrcFile@@@@QAE@H@Z` | `004acd00` | 114 | code |
| 12 | `??0RsrcFile@@QAE@XZ` | `004acda0` | 16 | code |
| 13 | `??_ERsrcFile@@QAEPAXI@Z` | `004acdc0` | 80 | code |
| 14 | `??1RsrcFile@@QAE@XZ` | `004ace30` | 5 | code |

Data (7 rows, all in the pinned image):

| # | name | target entry | size | kind |
|---|------|-------------|------|------|
| 15 | `__CT??_R0PAX@84` | `00728c98` | 28 | data (RTTI rdata, shift +0xf918) |
| 16 | `__CT??_R0PAD@84` | `00728cb8` | 28 | data |
| 17 | `__CTA2PAD` | `00728cd8` | 12 | data |
| 18 | `__TI2PAD` | `00728ce8` | 16 | data |
| 19 | `??_R0PAX@8` | `00747ae8` | 13 | data (type_info + name, shift +0x10148) |
| 20 | `??_R0PAD@8` | `00747af8` | 13 | data |
| 21 | `??_C@_0BE@MAIB@Too?5many?5rsrc?5files?$AA@` | `00747b08` | 20 | data (`"Too many rsrc files"` + NUL) |

Data notes: the four rdata rows are the throw-type RTTI (`void*`/`char*` type descriptors,
base-class array, class hierarchy descriptor) emitted for `throw "Too many rsrc files"`;
the two `.data` type_info descriptors carry the `.PAX`/`.PAD` names and vtable relocation;
the string is the exception literal. All seven are emitted COMDAT symbols of
`McResFile.obj` in the target map. The zero-initialized globals `?theResFiles@@...` (BSS,
`0x75a0f8`, shift class `+0x101d0`) and the file-scope `GPoint`/`GRect`/`GFlag` objects
have no bytes in the image file and are not data rows (matching the mcappui/mcwindow
precedent).

## module_evidence (pad 16)

Both builds (`a` and `b`) report identical summary numbers:

- Functions: 14 (`object`).
  - object compared 14, missing 0, raw_exact 1, exact_outside_relocations 14,
    bytes_compared 421, bytes_equal 421, relocation_bytes 188.
- Linked code: compared 14, missing 0, exact 1 (`??0RsrcFile@@QAE@XZ`, 16 bytes, no relocs),
  exact_bytes 16, exact_with_padding 1, exact_with_padding_bytes 16.
  The other 13 linked code slots are exact outside relocations in the object report but
  not raw-equal in the host image because host addresses differ from target addresses
  (normal for linked code with relocations).
- Gaps: compared 1, exact 1, exact_bytes 16, layout_differences 0 (16-byte alignment gap
  after `??0RsrcFile@@QAE@XZ`).
- Data: objects 7, missing 0, exact 1 (string), exact_outside_relocations 7,
  bytes_compared 102, bytes_equal 102, relocation_bytes 28.
- Relocation sites: code 47 sites (188 bytes: 26 in named functions + 21 in initializers/
  wrapper); data 7 sites (28 bytes); total 54 sites / 216 bytes.
- Identity: module digest `09f1daf8a5c5ae891bb0ee0b1eb75faccf1f913dd63559f88787a92cb7702bb1`
  (same for a and b); target SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.

## Two-build agreement

Builds ran 6 seconds apart (17:23:56 and 17:24:02, 2026-12-28), each from a clean output
directory, with `/O2 /Ob2` and link
`/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe McResFile.obj host.obj nafxcw.lib winmm.lib user32.lib gdi32.lib comctl32.lib advapi32.lib shell32.lib comdlg32.lib ole32.lib winspool.lib`
(extra Windows import libs needed by resolved nafxcw objects; no extra candidate libs).

| file | a size | a sha256 | b size | b sha256 |
|------|--------|----------|--------|----------|
| `McResFile.obj` | 6710 | `133204615e8b58eff103b275b43feb7258c6a73f8722027e708ccea412ca91be` | 6710 | `8f9d7d9c98fabdba65579ed8cb344e0298ff5e438284b898f7628fa988f2c51a` |
| `host.obj` | 1912 | `fdab3988d5eb38b0d162e3fc6cbd4e4c4912e95a4bfdb75ded2613f60a03486d` | 1912 | `fca348769eb9a62dc20b6fb19a23108098254ac0a70d87593d22ae71988fe858` |
| `host.exe` | 323072 | `6a3abba6a999148c4ca3fe57b2f9bd3ac8f305f5435e1f94f023b6b2d8331335` | 323072 | `ba3bce61e5fbb88545b23022f947ac8eefeb9c3cbdee41640742f392f0459ecd` |
| `host.map` | 290219 | `97610a82c2ec866eb1695d6b4870de9f201f2e98bd9aaaf2dedd584e8a97b00a` | 290219 | `0d46500873c974572a6f4d3c4f4692a2f5a2b186a6603a80de64c4e6be35910f` |

Byte comparison of a vs b: `McResFile.obj` and `host.obj` differ only at offset 5 (COFF
timestamp); `host.exe` differs only at offset 185 (PE timestamp); `host.map` differs only
in its 5 timestamp text bytes. All code, data, addresses/layout and summaries agree.

## Input audit

Public summary: 3 source files, 143 lines, 0 binary inputs, 0 byte arrays, 0 hex string
literals, 0 number arrays, 0 inline assembly, 0 placeholder/byte sequences found in
reference, 1 string literal and 1 string literal found in reference (the legitimate
`"Too many rsrc files"` exception literal), 1 placeholder-marker line (host comment
`not compared`), 5 empty bodies and 1 constant-return body (all in stand-ins/inline
constructor spellings):
- `McResFile.cpp` (79 lines): empty bodies lines 13 (`MemFile` inline ctor), 25
  (`RsrcFile` inline ctor); string literal line 59 in reference.
- `decls.h` (25 lines): empty body line 16 (`GBytes() {}`).
- `host.cpp` (39 lines): marker line 1; empty bodies lines 24, 26 (`MemFile::Close`,
  `RsrcFile::Close`); constant return line 27 (`RsrcFile::GetData` returns 0).

## Ledger expectation

Add the 14 code rows with the exact target entries/sizes in the member table above
(7 initializer/wrapper rows + 7 named functions), and the 7 data rows with exact target
entries/sizes above. Initializers/wrappers are unnamed in the link map and use the listed
`from` locators (`?CloseResFile@@YAXF@Z` offsets `-0x140,-0x120,-0x100,-0xd0,-0xa0,-0x70,-0x40`);
all named code and data symbols resolve by map name. Expected ledger statuses: code rows
approximate with exact-outside-relocation object evidence (or exact linked for
`??0RsrcFile@@QAE@XZ`), data rows exact outside relocation slots (string raw exact); 16-byte
alignment gap after `??0RsrcFile@@QAE@XZ` exact. Remaining mismatch: none.
