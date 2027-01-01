# ULanguageMgr.obj module result (private)

Complete: all 15 unique real code members match the pinned image's target bytes outside the object's relocation sites (2,838/2,838 unmasked bytes equal; 143 relocation entries covering 572 bytes), and all 7 file-backed data members are accounted for (54/54 unmasked bytes equal; 52 relocation bytes). The one raw-exact object member is the 29-byte `IsWhite`; the other 14 contain link-dependent addresses/branches and are exact outside their relocation masks. `gLanguageMgr` is defined as BSS in the candidate source but, like earlier modules' BSS globals, is not placed in `members.json` because the target has no file-backed bytes for it. Both isolated builds agree except for COFF/PE/map timestamps.

## File inventory

- `.local/m5/modules/ulanguagemgr/src/decls.h` — private declarations: `TObject`, `CString`/`CStr255`, minimal external class stand-ins (`TAssetMgr`, `TSimMgr`, `TWindow`, `TForm`, `TChild`, `TDialogBehavior`) matching target vtable slots/offsets, external helper declarations, and `TLanguageMgr` with the reconstructed member layout.
- `.local/m5/modules/ulanguagemgr/src/ULanguageMgr.cpp` — candidate definitions: `IMPLEMENT_DYNCREATE(TLanguageMgr, TObject)`, `gLanguageMgr`, all 15 member functions, and `IsWhite`.
- `.local/m5/modules/ulanguagemgr/src/host.cpp` — link-only host stand-ins and a small `main` (placeholder/not compared; no candidate code).
- `.local/m5/modules/ulanguagemgr/compile.sh` — isolated VC 5.0 SP3 `/O2 /Ob2` compile under `D:\ulm\` (`/mnt/c/Temp/openimp2/src-d/ulm/`), output to `/mnt/c/Temp/openimp2/build/<tag>/ULanguageMgr.obj`.
- `.local/m5/modules/ulanguagemgr/build.sh` — isolated build/link with the same staging and `D:\ulm\tmp`, output `ULanguageMgr.obj`, `host.obj`, `host.exe`, `host.map`.
- `.local/m5/modules/ulanguagemgr/members.py`, `members.json` — 22-row table: 15 function rows + 7 data rows.
- `.local/m5/modules/ulanguagemgr/build-a/`, `build-b/` — copied build outputs (`ULanguageMgr.obj`, `host.obj`, `host.exe`, `host.map`, logs/ilk).
- Evidence (`.local/evidence/modules/`):
  - `ulanguagemgr-a.json`, `ulanguagemgr-a-public.json`
  - `ulanguagemgr-b.json`, `ulanguagemgr-b-public.json`
  - `reports-ulanguagemgr-a/` (22 linked member reports), `reports-ulanguagemgr-b/` (22 reports)
  - `input_audit_ulanguagemgr_private.json`, `input_audit_ulanguagemgr_public.json`

## Placement and reconstructed source shapes

- `python3 .local/m5/units.py ULanguageMgr.obj` (verified): map code shift `0x7370`, support 16/16; image range `0x545f40..0x5470de` (4,510 bytes), 16 listed entries, listed bodies 3,411 bytes; 16 code map rows (13 public + 3 COMDAT rows) and 8 data map rows.
- The 15 unique real function addresses are the 15 entries in `members.json`; the extra listed entry at `0x5464ec` is the 1-byte Ghidra false positive on the switch jump table that follows `ReadPrepLUT` (the table begins immediately after the function end at `0x5461d0 + 796 = 0x5464ec`). The map has both `??_E` and `??_G` aliases for the scalar deleting destructor; the object defines the `??_G` symbol, which is the one listed.
- Reconstructed code notes:
  - No file-scope initializer/wrapper functions exist for this unit; entries are `CreateObject` through `StripCodeStr` plus `IsWhite`.
  - `ReadPrepLUT` uses `CString filename; CString path(GetGamePath()); filename = CStr255(path + suffix);`; resets `field2c_`/`field28_`/`field25_`; loops `frogfgets`/`feof`; parses `%G/%N/%R/%[` with the `>` optional skip, `#` break, `.` `ParseRow`, and `N` CR/LF cleanup guarded by `if (*p)` around a `for` cleanup loop; the `[` case uses two `int` locals and one shared `Allocate` call; `X`/`B` are two separate `if` statements.
  - `Localize` reuses the `language`/`code` parameters in the lookup path after the range validation, with the outer comparisons ordered so the target's `cmp` operands and branch direction match.
  - `PickGender` uses `CStr255 question`, `field24_ == 0` early return of `field25_`, `GetDialog(0x3c6)`, `GetString(0xdd3, 0x34, question)`, `FindSubView('ques')` inside `ShowGenderDialog`, `FindSubView('form')`, form fields `0x94=0x2b6b`/`0x96=2`, a `for` over `field10_ + field18_`, an outer-loop-scoped `int offset`, key construction (`key += (char)(i + offset); key += text;`), `Localize(key, field24_)`, `MakeItem('frm0' + i, i, localized, 0xf, -1)`, `StyleChild`, `Finish(1, 0)`, selected-child tracking, then `SetSelected`, `SetModality(1)`, `'okay'` dialog behavior id, `PoseModally`, result conversion, `Close`, and `Free`.
- Data rows are placed at their actual target addresses:
  - class record `?classTLanguageMgr...` at `0x703420`, 24 B (target record size `0x34`, schema `0xffff`, base `0x747828`);
  - vtable `??_7TLanguageMgr@@6B@` at `0x703460`, 40 B (10 vtable slots);
  - strings at `0x74be1c` (13 B `TLanguageMgr`), `0x74be2c` (9 B `news.tex`), `0x74be38` (9 B `news.tab`), `0x74be44` (2 B `r`), `0x74be48` (9 B `preplut.`).
- `gLanguageMgr` BSS target address `0x75bf2c` (map image `0x74be8c` + BSS shift `0x100a0`); the candidate defines `TLanguageMgr *gLanguageMgr;` but excludes it from `members.json` because the target has no file-backed bytes.

## Member table (22 rows: 15 code + 7 data)

| # | name | entry | size | kind | object reloc entries / bytes | linked host address and status |
|---|------|-------|------|------|------------------------------|--------------------------------|
| 1 | `?CreateObject@TLanguageMgr@@SGPAVCObject@@XZ` | 0x00545f40 | 87 | code | 7 / 28 B | `004011a0` not raw exact |
| 2 | `?GetRuntimeClass@TLanguageMgr@@UBEPAUCRuntimeClass@@XZ` | 0x00545fc0 | 6 | code | 1 / 4 B | `00401240` not raw exact |
| 3 | `??0TLanguageMgr@@QAE@XZ` | 0x00545fe0 | 219 | code | 16 / 64 B | `00401260` not raw exact |
| 4 | `??_GTLanguageMgr@@UAEPAXI@Z` | 0x00546100 | 30 | code | 2 / 8 B | `00401480` not raw exact |
| 5 | `??1TLanguageMgr@@UAE@XZ` | 0x00546130 | 80 | code | 7 / 28 B | `004014b0` not raw exact |
| 6 | `?Free@TLanguageMgr@@UAEXXZ` | 0x005461a0 | 23 | code | 1 / 4 B | `00401520` not raw exact |
| 7 | `?ReadPrepLUT@TLanguageMgr@@IAEDPBDK@Z` | 0x005461d0 | 796 | code | 41 / 164 B | `00401550` not raw exact |
| 8 | `?IsWhite@@YADD@Z` | 0x00546600 | 29 | code | 0 / 0 B | `00401980` raw exact |
| 9 | `?ParseRow@TLanguageMgr@@IAEXPBD@Z` | 0x00546630 | 246 | code | 1 / 4 B | `004019b0` not raw exact |
| 10 | `?Localize@TLanguageMgr@@QBE?AVCStr255@@PBDE@Z` | 0x00546770 | 532 | code | 16 / 64 B | `00401af0` not raw exact |
| 11 | `?SetLanguage@TLanguageMgr@@QAEDK@Z` | 0x00546a20 | 130 | code | 11 / 44 B | `00401da0` not raw exact |
| 12 | `?FlushToilet@TLanguageMgr@@IAEXXZ` | 0x00546ae0 | 119 | code | 3 / 12 B | `00401e60` not raw exact |
| 13 | `?Allocate@TLanguageMgr@@IAEXEEEEEE@Z` | 0x00546b80 | 195 | code | 3 / 12 B | `00401f00` not raw exact |
| 14 | `?PickGender@TLanguageMgr@@QBEEPBD@Z` | 0x00546c90 | 648 | code | 20 / 80 B | `00402010` not raw exact |
| 15 | `?StripCodeStr@TLanguageMgr@@QBE?AVCStr255@@ABVCString@@@Z` | 0x00546fd0 | 270 | code | 14 / 56 B | `00402350` not raw exact |
| 16 | `?classTLanguageMgr@TLanguageMgr@@2UCRuntimeClass@@B` | 0x00703420 | 24 | data | — | `0043c000` exact outside masks (12 pointer bytes masked, 12 equal) |
| 17 | `??_7TLanguageMgr@@6B@` | 0x00703460 | 40 | data | — | `0043c020` all pointer-masked (10 dwords) |
| 18 | `??_C@_0N@BPG@TLanguageMgr?$AA@` | 0x0074be1c | 13 | data | — | `00446fa0` exact |
| 19 | `??_C@_08FFDO@news?4tex?$AA@` | 0x0074be2c | 9 | data | — | `00446fb0` exact |
| 20 | `??_C@_08KHHC@news?4tab?$AA@` | 0x0074be38 | 9 | data | — | `00446fbc` exact |
| 21 | `??_C@_01LHO@r?$AA@` | 0x0074be44 | 2 | data | — | `00446fc8` exact |
| 22 | `??_C@_08FECN@preplut?4?$AA@` | 0x0074be48 | 9 | data | — | `00446fcc` exact |

Object comparison: 15/15 compared, 15/15 exact outside relocation masks, 0 missing, 1 raw exact (`IsWhite`, 29 B), 2,838/2,838 unmasked bytes equal, 143 relocation entries / 572 masked bytes. Linked comparison: 15/15 compared, 1/15 raw exact (`IsWhite`, 29 bytes; 1/15 exact with 16-byte padding = 32 bytes), 0 missing; 1 gap compared/exact (16 bytes after `IsWhite`), 0 layout differences. Data: 7/7 objects, 0 missing, 54/54 unmasked bytes equal, 52 relocation bytes; 5 raw-exact strings, 6/7 exact outside relocation masks (5 strings + class record); the vtable is entirely relocation-marked pointer dwords and has 0 unmasked bytes.

## module_evidence summary (build a and build b)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest: `1ecca479c9faf9acf17c21de56ad39d77e46f6847fb5ea2bcbc758a9b446cbb6` (same for both builds)
- Build a identity: object `5f8f1c30c6ff2496498a2eb4fbb2c4243bbf035402a7e6842f4335bd1628af42`, build `3be6b1f2c213566d5f3aaeb2dae0fbf15e487170512a8fae2a9ddd8476e292eb`
- Build b identity: object `7ec9a8151a3e534a3fb421d1cd7d1f83361457786b58f9c2af70df867c88adf7`, build `665a26573ca856cd71d48fefa9428bb444918c9b81e2c0fd1ce1831408b464cf`
- Object (functions): 15 functions, compared 15/15, missing 0, exact outside relocations 15/15, raw exact 1, bytes compared 2,838, equal 2,838, relocation bytes 572.
- Linked (functions): compared 15/15, missing 0, exact 1/15 (`?IsWhite@@YADD@Z` 0x401980, 29 B; exact bytes 29, exact with padding 1/15 = 32 bytes).
- Gaps: compared 1/1, exact 1/1, exact bytes 16, layout differences 0.
- Data: 7 objects, missing 0, bytes compared 54, equal 54, raw exact 5, exact outside relocations 6, relocation bytes 52; class record at 0x43c000, vtable at 0x43c020, strings at 0x446fa0/0x446fb0/0x446fbc/0x446fc8/0x446fcc.
- Linked code addresses (both builds): CreateObject 0x4011a0, GetRuntimeClass 0x401240, ctor 0x401260, `??_G` 0x401480, `??1` 0x4014b0, Free 0x401520, ReadPrepLUT 0x401550, IsWhite 0x401980, ParseRow 0x4019b0, Localize 0x401af0, SetLanguage 0x401da0, FlushToilet 0x401e60, Allocate 0x401f00, PickGender 0x402010, StripCodeStr 0x402350.

## Two-build comparison

- `build-a/ULanguageMgr.obj`: 18,440 bytes, SHA-256 `5f8f1c30c6ff2496498a2eb4fbb2c4243bbf035402a7e6842f4335bd1628af42`
- `build-b/ULanguageMgr.obj`: 18,440 bytes, SHA-256 `7ec9a8151a3e534a3fb421d1cd7d1f83361457786b58f9c2af70df867c88adf7` (differs only at byte 4, COFF timestamp)
- `build-a/host.obj`: 6,166 bytes, SHA-256 `18e90521106e94f9ca123fdc652396c60f32726ade521535c4118da00ff8217c`
- `build-b/host.obj`: 6,166 bytes, SHA-256 `280bbf26ca0face67b8393c3e9757b2534855e9265ebcb63411d33f3a79ff0ad` (differs only at byte 4, COFF timestamp)
- `build-a/host.exe`: 333,312 bytes, SHA-256 `3be6b1f2c213566d5f3aaeb2dae0fbf15e487170512a8fae2a9ddd8476e292eb`
- `build-b/host.exe`: 333,312 bytes, SHA-256 `665a26573ca856cd71d48fefa9428bb444918c9b81e2c0fd1ce1831408b464cf` (differs only at byte 184, PE timestamp)
- `build-a/host.map`: 293,386 bytes, SHA-256 `013c6801cb4ab64616c38879ae517a34f83da719248c60754d72b564fec9ba11`
- `build-b/host.map`: 293,386 bytes, SHA-256 `3cdbfcc31f36cb569d73216b5f3ec40d6b346abeb91def086face6b2ecb873fd` (differs only in map timestamp text)
- Both builds ran under the required `D:\ulm\` staging and `D:\ulm\tmp` temp directories with `/nologo /W3 /GX /MT /c /O2 /Ob2`, separated by ≥3 seconds.

## Input audit

`input_audit_ulanguagemgr_public.json`: 3 source files, 684 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in the reference; 1 placeholder marker line (comment in `host.cpp`: placeholders, not compared), 15 empty bodies (8 in `decls.h`, 7 in `host.cpp`, 0 in the candidate `.cpp`), 3 constant-returning bodies (all host stubs), and 5 string literals, all 5 in the reference (`news.tab`, `news.tex` twice each, `preplut.`). No marker lines, byte arrays, or copied reference byte sequences occur in the candidate `ULanguageMgr.cpp`; its 258 lines contain the 5 reference-present strings and no empty candidate bodies.

## Exact ledger expectation

```
function 0x00545f40 87   ?CreateObject@TLanguageMgr@@SGPAVCObject@@XZ
function 0x00545fc0 6    ?GetRuntimeClass@TLanguageMgr@@UBEPAUCRuntimeClass@@XZ
function 0x00545fe0 219  ??0TLanguageMgr@@QAE@XZ
function 0x00546100 30   ??_GTLanguageMgr@@UAEPAXI@Z
function 0x00546130 80   ??1TLanguageMgr@@UAE@XZ
function 0x005461a0 23   ?Free@TLanguageMgr@@UAEXXZ
function 0x005461d0 796  ?ReadPrepLUT@TLanguageMgr@@IAEDPBDK@Z
function 0x00546600 29   ?IsWhite@@YADD@Z
function 0x00546630 246  ?ParseRow@TLanguageMgr@@IAEXPBD@Z
function 0x00546770 532  ?Localize@TLanguageMgr@@QBE?AVCStr255@@PBDE@Z
function 0x00546a20 130  ?SetLanguage@TLanguageMgr@@QAEDK@Z
function 0x00546ae0 119  ?FlushToilet@TLanguageMgr@@IAEXXZ
function 0x00546b80 195  ?Allocate@TLanguageMgr@@IAEXEEEEEE@Z
function 0x00546c90 648  ?PickGender@TLanguageMgr@@QBEEPBD@Z
function 0x00546fd0 270  ?StripCodeStr@TLanguageMgr@@QBE?AVCStr255@@ABVCString@@@Z
data     0x00703420 24   ?classTLanguageMgr@TLanguageMgr@@2UCRuntimeClass@@B
data     0x00703460 40   ??_7TLanguageMgr@@6B@
data     0x0074be1c 13   ??_C@_0N@BPG@TLanguageMgr?$AA@
data     0x0074be2c 9    ??_C@_08FFDO@news?4tex?$AA@
data     0x0074be38 9    ??_C@_08KHHC@news?4tab?$AA@
data     0x0074be44 2    ??_C@_01LHO@r?$AA@
data     0x0074be48 9    ??_C@_08FECN@preplut?4?$AA@
```

All 22 rows are in scope; there are no missing rows and no unmasked object/data mismatches. Residuals are the expected link-dependent addresses/calls in the host build (14 non-raw-exact linked functions; only `IsWhite` is raw exact), the all-pointer-masked vtable (40 bytes), the BSS `gLanguageMgr` global (defined in source, not file-backed in target), and the single harmless compiler warning C4800 in `StripCodeStr` (matching the original bool-cast shape).
