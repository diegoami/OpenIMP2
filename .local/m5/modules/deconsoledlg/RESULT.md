# DeConsoleDlg.obj module result (private, partial)

Pure-C++ reconstruction of `DeConsoleDlg.obj` under `.local/m5/modules/deconsoledlg/`,
verified against the pinned target exe (SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`).

Status: **partial**. 53 of 55 code members reproduce the target outside relocation sites in
the compiler object (7,180 / 7,312 unmasked bytes equal; 2,024 relocation bytes; 0 missing
code members); 5 of 55 are raw object exact. The two residuals are codegen-only differences
in `?RenameCallback@@YAXPBD@Z` (5 SIB encoding bytes) and
`?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` (shift-loop SIB order, the inlined copy loop's
three-term address association and the post-loop compare/store shape, 245 unmasked bytes;
both functions have the same target length and all call/branch structure differs only
downstream of the one-byte loop differences). No other code member differs.

Data: all 36 file-backed rows are accounted for; 646 / 646 unmasked bytes equal, 692
relocation bytes, 25 rows raw exact and 29 exact outside relocation masks. The remaining
three `messageMap` rows and four vtable rows are fully pointer-masked in the linked host
(no unmasked bytes; the tool reports `exact_outside_masks: false` for fully masked rows,
the same rule as earlier modules). `gDeDe` and `gDePage` are BSS map symbols defined in
source; `gDescription`, `gScope` and the filter pointer `0x6f1450 -> 0x7471d0` are static
objects present in source/object and not file-backed public data rows.

## Evidence summaries

- `.local/evidence/modules/dcdl-a.json`, `.local/evidence/modules/dcdl-a-public.json`
- `.local/evidence/modules/dcdl-b.json`, `.local/evidence/modules/dcdl-b-public.json`
- `.local/evidence/reports-dcdl-a/` (53 linked reports), `.local/evidence/reports-dcdl-b/` (53 linked reports)
- `.local/evidence/modules/input_audit_dcdl_private.json`, `.local/evidence/modules/input_audit_dcdl_public.json`

Public summary (both builds identical counts):
```json
{
 "data": {
  "bytes_compared": 646,
  "bytes_equal": 646,
  "exact": 25,
  "exact_outside_relocations": 29,
  "missing": 0,
  "objects": 36,
  "relocation_bytes": 692
 },
 "functions": 55,
 "gaps": {
  "compared": 2,
  "exact": 2,
  "exact_bytes": 32,
  "layout_differences": 2
 },
 "linked": {
  "compared": 53,
  "exact": 5,
  "exact_bytes": 28,
  "exact_with_padding": 5,
  "exact_with_padding_bytes": 80,
  "missing": 2
 },
 "object": {
  "bytes_compared": 7312,
  "bytes_equal": 7180,
  "compared": 55,
  "exact_outside_relocations": 53,
  "missing": 0,
  "raw_exact": 5,
  "relocation_bytes": 2024
 }
}
```

## Member table (91 rows: 55 code + 36 data)

Object-column result is `exact outside relocations` unless noted; linked result is for `host.exe` at the symbol address from `host.map` (the two static wrappers `_$E168`/`_$E166` are not public map names, hence `missing` for linked only). Data rows show raw/linked mask status.

| # | name | entry | size | kind | object reloc sites | linked / data result |
|---|------|-------|------|------|--------------------|----------------------|
| 1 | `?OnQueryDragIcon@CWnd@@IAEPAUHICON__@@XZ` | 0x0048bb10 | 5 | code | 1 | linked raw differs (relocated calls) |
| 2 | `?GleanFileTitle@@YA?AVCString@@PBD@Z` | 0x0048bb30 | 163 | code | 10 | linked raw differs (relocated calls) |
| 3 | `?PoseNovaConsole@@YAXPAVScope@@@Z` | 0x0048bc10 | 113 | code | 7 | linked raw differs (relocated calls) |
| 4 | `_$E168` | 0x0048bcb0 | 32 | code | 4 | missing (static wrapper, not in public map) |
| 5 | `_$E166` | 0x0048bce0 | 16 | code | 2 | missing (static wrapper, not in public map) |
| 6 | `?AddDescCallback@@YAXPBD@Z` | 0x0048bd00 | 16 | code | 2 | linked raw differs (relocated calls) |
| 7 | `??0CDeConsoleDlg@@QAE@PAVCWnd@@@Z` | 0x0048bd20 | 190 | code | 13 | linked raw differs (relocated calls) |
| 8 | `??_GCFont@@UAEPAXI@Z` | 0x0048be10 | 30 | code | 2 | linked raw differs (relocated calls) |
| 9 | `??1CFont@@UAE@XZ` | 0x0048be40 | 70 | code | 7 | linked raw differs (relocated calls) |
| 10 | `??_GCDialogicalEdit@@UAEPAXI@Z` | 0x0048beb0 | 30 | code | 2 | linked raw differs (relocated calls) |
| 11 | `??1CDialogicalEdit@@UAE@XZ` | 0x0048bee0 | 5 | code | 1 | linked raw differs (relocated calls) |
| 12 | `??_GCDeConsoleDlg@@UAEPAXI@Z` | 0x0048bf00 | 30 | code | 2 | linked raw differs (relocated calls) |
| 13 | `?DoDataExchange@CDeConsoleDlg@@MAEXPAVCDataExchange@@@Z` | 0x0048bf30 | 3 | code | 0 | exact raw |
| 14 | `?GetMessageMap@CDeConsoleDlg@@MBEPBUAFX_MSGMAP@@XZ` | 0x0048bf50 | 6 | code | 1 | linked raw differs (relocated calls) |
| 15 | `?OnInitDialog@CDeConsoleDlg@@MAEHXZ` | 0x0048bf70 | 376 | code | 23 | linked raw differs (relocated calls) |
| 16 | `?RenameCallback@@YAXPBD@Z` | 0x0048c150 | 395 | code | 22 | **DIFF** linked raw differs (relocated calls) |
| 17 | `?OnCommand@CDeConsoleDlg@@MAEHIJ@Z` | 0x0048c350 | 91 | code | 4 | linked raw differs (relocated calls) |
| 18 | `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` | 0x0048c430 | 1305 | code | 43 | **DIFF** linked raw differs (relocated calls) |
| 19 | `??1CFileDialog@@UAE@XZ` | 0x0048caa0 | 74 | code | 6 | linked raw differs (relocated calls) |
| 20 | `?OnPaint@CDeConsoleDlg@@IAEXXZ` | 0x0048cb10 | 26 | code | 2 | linked raw differs (relocated calls) |
| 21 | `?LoadSave@CDeConsoleDlg@@QAEX_N@Z` | 0x0048cb40 | 2653 | code | 181 | linked raw differs (relocated calls) |
| 22 | `??_GCEdit@@UAEPAXI@Z` | 0x0048d840 | 30 | code | 2 | linked raw differs (relocated calls) |
| 23 | `??1CDeConsoleDlg@@UAE@XZ` | 0x0048d870 | 273 | code | 18 | linked raw differs (relocated calls) |
| 24 | `??0CLoudEdit@@QAE@XZ` | 0x0048d9e0 | 25 | code | 2 | linked raw differs (relocated calls) |
| 25 | `??_GCLoudEdit@@UAEPAXI@Z` | 0x0048da10 | 30 | code | 2 | linked raw differs (relocated calls) |
| 26 | `??1CLoudEdit@@UAE@XZ` | 0x0048da40 | 5 | code | 1 | linked raw differs (relocated calls) |
| 27 | `?GetMessageMap@CLoudEdit@@MBEPBUAFX_MSGMAP@@XZ` | 0x0048da60 | 6 | code | 1 | linked raw differs (relocated calls) |
| 28 | `?OnChar@CLoudEdit@@IAEXIII@Z` | 0x0048da80 | 810 | code | 44 | linked raw differs (relocated calls) |
| 29 | `?OnGetDlgCode@CLoudEdit@@IAEIXZ` | 0x0048de80 | 6 | code | 0 | exact raw |
| 30 | `?OnSize@CDeConsoleDlg@@IAEXIHH@Z` | 0x0048dea0 | 19 | code | 2 | linked raw differs (relocated calls) |
| 31 | `?HandleResize@CDeConsoleDlg@@QAEXXZ` | 0x0048ded0 | 372 | code | 7 | linked raw differs (relocated calls) |
| 32 | `?OnDestroy@CDeConsoleDlg@@IAEXXZ` | 0x0048e0b0 | 19 | code | 2 | linked raw differs (relocated calls) |
| 33 | `?OnFileExit@CDeConsoleDlg@@IAEXXZ` | 0x0048e0e0 | 5 | code | 0 | exact raw |
| 34 | `?OnEditCopy@CDeConsoleDlg@@IAEXXZ` | 0x0048e100 | 32 | code | 1 | linked raw differs (relocated calls) |
| 35 | `?OnEditCut@CDeConsoleDlg@@IAEXXZ` | 0x0048e130 | 32 | code | 1 | linked raw differs (relocated calls) |
| 36 | `?OnEditDelete@CDeConsoleDlg@@IAEXXZ` | 0x0048e160 | 32 | code | 1 | linked raw differs (relocated calls) |
| 37 | `?OnEditPaste@CDeConsoleDlg@@IAEXXZ` | 0x0048e190 | 32 | code | 1 | linked raw differs (relocated calls) |
| 38 | `?CreatePage@CDeConsoleDlg@@QAEXHHPBD@Z` | 0x0048e1c0 | 958 | code | 43 | linked raw differs (relocated calls) |
| 39 | `??0CEdit@@QAE@XZ` | 0x0048e670 | 18 | code | 2 | linked raw differs (relocated calls) |
| 40 | `?SelectPage@CDeConsoleDlg@@QAEXH@Z` | 0x0048e6a0 | 131 | code | 3 | linked raw differs (relocated calls) |
| 41 | `?OnNotify@CDeConsoleDlg@@MAEHIJPAJ@Z` | 0x0048e760 | 185 | code | 3 | linked raw differs (relocated calls) |
| 42 | `?GetTabName@CDeConsoleDlg@@QAEXAAVCString@@H@Z` | 0x0048e850 | 87 | code | 2 | linked raw differs (relocated calls) |
| 43 | `??1CCommonDialog@@UAE@XZ` | 0x0048e8d0 | 5 | code | 1 | linked raw differs (relocated calls) |
| 44 | `?SetTabName@CDeConsoleDlg@@QAEXPBDH@Z` | 0x0048e8f0 | 53 | code | 1 | linked raw differs (relocated calls) |
| 45 | `?GetMessageMap@CDialogicalEdit@@MBEPBUAFX_MSGMAP@@XZ` | 0x0048e940 | 6 | code | 1 | linked raw differs (relocated calls) |
| 46 | `?OnChar@CDialogicalEdit@@IAEXIII@Z` | 0x0048e960 | 190 | code | 10 | linked raw differs (relocated calls) |
| 47 | `?OnGetDlgCode@CDialogicalEdit@@IAEIXZ` | 0x0048ea50 | 6 | code | 0 | exact raw |
| 48 | `?OnKillFocus@CDialogicalEdit@@IAEXPAVCWnd@@@Z` | 0x0048ea70 | 114 | code | 7 | linked raw differs (relocated calls) |
| 49 | `??1?$array@UPage@CDeConsoleDlg@@@@QAE@XZ` | 0x0048eb10 | 38 | code | 3 | linked raw differs (relocated calls) |
| 50 | `??_EPage@CDeConsoleDlg@@QAEPAXI@Z` | 0x0048eb50 | 80 | code | 5 | linked raw differs (relocated calls) |
| 51 | `??0Page@CDeConsoleDlg@@QAE@XZ` | 0x0048ebc0 | 15 | code | 1 | linked raw differs (relocated calls) |
| 52 | `??1Page@CDeConsoleDlg@@QAE@XZ` | 0x0048ebe0 | 8 | code | 1 | linked raw differs (relocated calls) |
| 53 | `??4Page@CDeConsoleDlg@@QAEAAU01@ABU01@@Z` | 0x0048ec00 | 47 | code | 1 | linked raw differs (relocated calls) |
| 54 | `??_GCTabCtrl@@UAEPAXI@Z` | 0x0048ec40 | 30 | code | 2 | linked raw differs (relocated calls) |
| 55 | `??_9@$BIE@AE` | 0x0048ec70 | 8 | code | 0 | exact raw |
| 56 | `?messageMap@CDeConsoleDlg@@1UAFX_MSGMAP@@B` | 0x006f1458 | 8 | data | - | all bytes pointer-masked (accounted) |
| 57 | `?_messageEntries@CDeConsoleDlg@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1460 | 168 | data | - | exact outside relocation masks |
| 58 | `?messageMap@CLoudEdit@@1UAFX_MSGMAP@@B` | 0x006f1508 | 8 | data | - | all bytes pointer-masked (accounted) |
| 59 | `?_messageEntries@CLoudEdit@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1510 | 72 | data | - | exact outside relocation masks |
| 60 | `?messageMap@CDialogicalEdit@@1UAFX_MSGMAP@@B` | 0x006f1558 | 8 | data | - | all bytes pointer-masked (accounted) |
| 61 | `?_messageEntries@CDialogicalEdit@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f1560 | 96 | data | - | exact outside relocation masks |
| 62 | `??_7CDeConsoleDlg@@6B@` | 0x006f1630 | 216 | data | - | all bytes pointer-masked (accounted) |
| 63 | `??_7CDialogicalEdit@@6B@` | 0x006f1738 | 192 | data | - | all bytes pointer-masked (accounted) |
| 64 | `??_7CFont@@6B@` | 0x006f1820 | 20 | data | - | all bytes pointer-masked (accounted) |
| 65 | `??_7CLoudEdit@@6B@` | 0x006f1838 | 192 | data | - | all bytes pointer-masked (accounted) |
| 66 | `??_C@_0HG@NDFL@Nova?5Console?5Scripts?5?$CI?$CK?4ncs?$CJ?$HM?$CK?4n@` | 0x007471d0 | 118 | data | - | raw exact |
| 67 | `??_C@_0O@JHLN@MS?5Sans?5Serif?$AA@` | 0x00747260 | 14 | data | - | raw exact |
| 68 | `??_C@_0M@HLIB@Courier?5New?$AA@` | 0x00747270 | 12 | data | - | raw exact |
| 69 | `??_C@_0M@LCJC@?$CGClose?5Page?$AA@` | 0x00747280 | 12 | data | - | raw exact |
| 70 | `??_C@_0N@EEDK@?$CGRename?5Page?$AA@` | 0x00747290 | 13 | data | - | raw exact |
| 71 | `??_C@_0O@ILPI@?$CGOpen?5Page?4?4?4?$AA@` | 0x007472a0 | 14 | data | - | raw exact |
| 72 | `??_C@_09EJJB@Ne?$CGw?5Page?$AA@` | 0x007472b0 | 10 | data | - | raw exact |
| 73 | `??_C@_03FOFM@ncs?$AA@` | 0x007472bc | 4 | data | - | raw exact |
| 74 | `??_C@_05EEKI@?$CK?4ncs?$AA@` | 0x007472c0 | 6 | data | - | raw exact |
| 75 | `??_R0PAVESyntaxError@@@8` | 0x007472c8 | 27 | data | - | exact outside relocation masks |
| 76 | `??_C@_02PIMC@?$AN?6?$AA@` | 0x007472e8 | 3 | data | - | raw exact |
| 77 | `??_C@_0BB@NDNA@?$CK?5SYNTAX?5ERROR?3?5?$AA@` | 0x007472ec | 17 | data | - | raw exact |
| 78 | `??_C@_0N@HNEB@AUTOEXEC?4NCS?$AA@` | 0x00747300 | 13 | data | - | raw exact |
| 79 | `??_C@_03DOOP@?1?1?1?$AA@` | 0x00747310 | 4 | data | - | raw exact |
| 80 | `??_C@_08HOOL@SelTo_?$CFd?$AA@` | 0x00747314 | 9 | data | - | raw exact |
| 81 | `??_C@_0L@EKCM@SelFrom_?$CFd?$AA@` | 0x00747320 | 11 | data | - | raw exact |
| 82 | `??_C@_07CKBP@File_?$CFd?$AA@` | 0x00747330 | 8 | data | - | raw exact |
| 83 | `??_C@_04BGC@?4ncs?$AA@` | 0x0074733c | 5 | data | - | raw exact |
| 84 | `??_C@_03FPDD@?5As?$AA@` | 0x00747344 | 4 | data | - | raw exact |
| 85 | `??_C@_05FLIO@Save?5?$AA@` | 0x00747348 | 6 | data | - | raw exact |
| 86 | `??_C@_06FOPC@Height?$AA@` | 0x00747350 | 7 | data | - | raw exact |
| 87 | `??_C@_05PJLH@Width?$AA@` | 0x00747358 | 6 | data | - | raw exact |
| 88 | `??_C@_06BFCF@DefTab?$AA@` | 0x00747360 | 7 | data | - | raw exact |
| 89 | `??_C@_07KNDN@NumTabs?$AA@` | 0x00747368 | 8 | data | - | raw exact |
| 90 | `??_C@_0M@KMKF@NovaConsole?$AA@` | 0x00747374 | 12 | data | - | raw exact |
| 91 | `??_C@_07LDMM@?$CINew?$CFd?$CJ?$AA@` | 0x00747384 | 8 | data | - | raw exact |

## Two clean builds

Built sequentially in isolated staging `D:\dcdl\` (`/mnt/c/Temp/openimp2/src-d/dcdl/`), TMP `D:\dcdl\tmp`, tags `dcdl-a`/`dcdl-b` at least 3 s apart, with `/nologo /W3 /GX /MT /c /O2 /Ob2`; copied to `build-a/` and `build-b/`.

| artifact | build-a SHA-256 | build-b SHA-256 |
|---|---|---|
| `DeConsoleDlg.obj` | `95e4b57b80941451e16a772ee6dfc65177613cf0746199693fe776b807fbd2ee` | `b957e6f62ec28ab46106bf110f7f0aedfe4a8b070101086df84ae1dc70dc31ec` |
| `host.exe` | `ce06b473093d95e5f22799a4b5595bf5603597e80a841d999becb0c6826eefc1` | `28338694d7cd6cbad52095af8efd67a73cfe0bec4c02760de6f94579aa02f9ba` |

The two builds differ only in COFF/PE/map metadata timestamps (verified 2026-12-30: after
masking the COFF header timestamp and the PE header timestamp the .obj/.exe images are
byte-identical); both evidence summaries are byte-for-byte identical. Module footprint
identity: `d173ebf89583ed58aae165229adfbd431af6644d29cbc6cb9363721bcdb63a90`.

The round-20 rebuild (2026-12-31, after the post-loop change) re-made both canonical
builds with the same recipe, ≥ 3 s apart: `DeConsoleDlg.obj` a `95e4b57b…`, b `b957e6f6…`
(the code sections are identical; the digests differ in the COFF timestamp only), and the
drift check against `build-a/DeConsoleDlg.obj` reports **OK**.

## Input audit

- Source files: 3 (775 lines: `src/DeConsoleDlg.cpp`, `src/decls.h`, `src/host.cpp`)
- Binary inputs: 2 (`compile.sh`, `build.sh`)
- Byte arrays: 0; hex string literals: 0; number arrays: 0; inline asm lines: 0
- Reference byte/sequence matches: 0 / 0
- String literals: 29 (29 also in reference; expected target strings)
- Placeholder marker lines: 0; empty bodies: 6 (host stand-ins/MFC inline class definitions); constant-return bodies: 3 (link driver)
- No inline assembly, byte arrays, hex escapes or copied reference bytes are embedded in the candidate source; all candidate inputs are C++ text plus the two build scripts.

## Round-16 closure pass (2026-12-30) — frame/local inventories and instruction-stream comparison

**Result: no source change survived; the module state is unchanged (53 / 55 exact outside
relocations, 7,064 / 7,312 unmasked bytes, 36 / 36 data rows accounted for).** The drift
check (a fresh `/O2 /Ob2` compile compared with `build-a/DeConsoleDlg.obj` ignoring the
4-byte COFF timestamp) reports **OK** at the start and at the end of the round, and the
module's headers were swept for stray declarations (`src/decls.h` and `src/host.cpp` both
predate the canonical build).

### Frame / local inventories (frame-bottom relative)

| member | frame | local slots | notes |
|---|---|---|---|
| `?RenameCallback@@YAXPBD@Z` | `sub esp,0x88` (34 dwords) — **the target and the candidate have the SAME frame** | 9 in both: +0x00 (a `CString`/object address), +0x04 (a second object address), +0x10 / +0x014 (a dword each), +0x020 (an object address), +0x044 / +0x04c (dwords), +0x084 / +0x090 (dwords) | the candidate's slot COUNT and frame size already match; the residual is not a frame problem |
| `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` | `sub esp,0x298` (166 dwords) — **identical in both** | 13 in both | same conclusion |

### Instruction-stream findings

| member | target ins | candidate ins | first real divergence | fixed distance afterwards? |
|---|---|---|---|---|
| `?RenameCallback` | **104** | **104** | the five `m_pages.data_[m_currentTab]` address computations: the target encodes the sum with the **base = the index register** (`lea ecx,[ecx+edx*1+0x8]`, `mov byte [ecx+edx*1+0xc],1`, `mov eax,[ecx+edx*1]`, SIB bytes `11`/`0a`), the candidate with the **base = the data_ register** (`lea ecx,[edx+ecx*1+0x8]`, …, SIB byte `0a`) | **yes** — the streams are the same length; only the SIB base/index slot assignment differs (that is the whole 5-byte residual) |
| `?OnSysCommand` | **402** | **405** | the EH prologue (relocation noise) and then the shift-loop's `&m_pages.data_[n]` materialisation: the target `lea eax,[..]` with base = data_ / index = the walk pointer, the candidate with base = the walk pointer / index = data_ | **no** — the candidate is **three instructions longer**, and the module's earlier notes already localised the rest (the inlined `operator=` copy loop's three-term sum order, the loop-top reload the candidate hoists away, the loop-exit `mov edi,eax` the candidate hoists above the `jl`, and the post-loop compare order) |

### Levers applied this round (all rejected)

- **`?RenameCallback` — the SIB base/index assignment.** The module's own oracle bisect
  showed that the target's encoding is produced by a class that declares only its data
  members plus `GetTabName`/`SetTabName`, and that adding the `protected:` block (or only
  the four virtuals, or only the `afx_msg` handler declarations) flips all five sites to the
  candidate's encoding. The five `afx_msg` handlers that the message map does not use
  (`OnFileExit`, `OnEditCopy`, `OnEditCut`, `OnEditDelete`, `OnEditPaste`) are class members
  in the candidate (their definitions are `CDeConsoleDlg::…`), so they cannot be dropped.
  Four declaration-order shapes were compiled and are **byte-identical** to the banked
  candidate (302/307): the `afx_msg` block before the virtual block, the virtuals after the
  `afx_msg` block, and the `afx_msg` block in the public section. The method ORDER does not
  move the encoding; only the declared-function SET does, and that set is fixed by the
  target's vtable and message map.
- **`?OnSysCommand`** was not advanced beyond the analysis above: its three micro-shapes
  were already characterised in the module's earlier closure pass, and the load-scheduling
  levers (a volatile read, an opaque call) do not apply to an `lea` whose base/index
  assignment is decided by the frontend canonicalisation of the pointer sum.

**Conclusion:** the two residuals stay where they were — `?RenameCallback` at 302/307 (the
SIB base/index assignment, five bytes, controlled by the class's declared-function set,
which the target's vtable and message map fix) and `?OnSysCommand` at 890/1,133 (the
candidate is three instructions longer and the difference is the address-formation and
copy-loop shapes already recorded above).

### Round-17 session: the `?RenameCallback` "declared-function set" hypothesis REFUTED

**Result: no source change survived; the module state is unchanged (53 / 55 exact outside
relocations, 7,064 / 7,312 unmasked bytes).** The drift check and the header sweep are
**OK** at the start and at the end of the round.

The round-16 conclusion was that the five SIB bytes are decided by the class's
**declared-function set**. That was challenged directly: the five `afx_msg` handlers the
message map does not use (`OnFileExit`, `OnEditCopy`, `OnEditCut`, `OnEditDelete`,
`OnEditPaste`) are target code members (`?OnFileExit@CDeConsoleDlg@@IAEXXZ` is 5 bytes in
the target object), so they cannot be dropped from a bankable candidate — but they CAN be
dropped in a **diagnostic**, and the diagnostic is conclusive:

- the class was reduced to the target-fixed members (the four virtuals and the
  message-map handlers) by removing the five unused handler **declarations** from
  `src/decls.h` **and** their definitions from `src/DeConsoleDlg.cpp`;
- the module then compiles cleanly, and the five sites still emit the candidate's encoding
  (`lea ecx,[edx+ecx*1+0x8]`, SIB byte `0a` — base = `data_`, index = the shifted
  `cur`), with the member's score **unchanged at 302 / 307** and the same five differing
  bytes (241, 268, 287, 314, 345).

**So the declared-function set is NOT the cause** — the encoding survives even with the
class reduced to the members the target's vtable and message map force. The residual is a
frontend canonicalisation of the pointer sum `cur*16 + data_ + 8` that none of the
reachable source shapes (operand order, named intermediates, integer arithmetic with casts,
page pointers, helper functions) changes: the candidate always canonicalises to
base = `data_`, the target keeps base = the shifted index.

Three further shapes were compiled this round and are all worse (the member's own window):
a named index intermediate **187 / 307**, the reversed integer sum with explicit casts
**144 / 331**, and a named `Page *` pointer **145 / 323** — each changes the body's shape
far beyond the five SIB bytes, so they were reverted.

**`?OnSysCommand`** (890 / 1,133; the candidate is **three instructions longer**, 405 against
the target's 402) was not advanced: its four micro-shapes — the shift-loop's
`&m_pages.data_[n]` materialisation (the target's `lea` has base = `data_`, the candidate's
base = the walk pointer), the inlined `operator=` copy loop's three-term sum order (the
target `mov edi,[esi+0x5c]; add edi,eax; add edi,ebx` — data_ first — against the
candidate's `mov ecx,[esi+0x5c]; lea edi,[eax+ebx]; add edi,ecx` — data_ last), the
loop-top `mov edi,[esp+0x10]` reload the candidate hoists away, and the loop-exit
`mov edi,eax` the candidate hoists above the `jl` — are already localised in the earlier
closure pass, and the load-scheduling levers (a volatile read, an opaque call) do not
change an `lea`'s base/index assignment, which the frontend decides.

## Round-19 closure pass (2026-12-31) — the definition-order lever characterised and SATURATED; no source change

**Result: no source change; the module stays at 7,081 / 7,312 unmasked bytes equal, 53 / 55
exact, data 646 / 646.** The drift check is **OK** at the start and at the end of the
round, and `src/decls.h` / `src/host.cpp` / `src/DeConsoleDlg.cpp` were swept for stray
declarations (none).

### 0. A mid-round incident and its repair (worth recording)

Round 19's harness restored `src/` from `/tmp/opencode/dcdl-src-backup/`, which still held
the **round-17** source. The first sweeps therefore measured against the wrong baseline, and
one restore overwrote `src/` with that stale file — the drift check caught it
(`DRIFT (8579 code bytes differ)`). The banked source was **regenerated from scratch** and
verified by hash to be byte-identical to the round-18 bank (`d1329d84…`), then restored;
the drift check returned **OK** again and the canonical a/b objects were left untouched.
The harness now (a) pins the three source hashes it restores to, (b) refuses to run if the
backup is not the canonical source, and (c) asserts the hash after every restore. All the
numbers below are from the **corrected** baseline.

### 1. The round-19 lead — moving `?RenameCallback`'s OWN definition — is INERT

The target's link order puts `?RenameCallback` (a GLOBAL function) at 0x48c150, between
`?OnInitDialog` (0x48bf70) and `?OnCommand` (0x48c350) — i.e. among the class members,
not with the other globals. Swept: `?RenameCallback` moved before and after every one of
the file's 27 other definitions (~54 placements), each measured with the full module
accounting.

**Every placement gives `?RenameCallback` 302 / 307, first difference 241, 62 differing
bytes, length unchanged.** Its own position does not move it. (On the *stale* baseline
these placements also moved `?OnSysCommand`; on the correct baseline they do not — the
banked file already sits in the optimum configuration.)

### 2. The definition-order lever, re-characterised and SATURATED

With the corrected baseline, the sweep over the four `OnEdit*` definitions' positions
reproduces round 18's rule exactly, and the banked placement is the optimum:

| placement of the four `OnEdit*` definitions | object TOTAL | exact | `?OnSysCommand` | `?OnEditCopy` |
|---|---|---|---|---|
| before `?GleanFileTitle` / `?PoseNovaConsole` / `?AddDescCallback` / `?DoDataExchange` / `?OnInitDialog` / `?OnCommand` / `?OnSysCommand` | 7,064 | 53 / 55 | 890 / 1,133 | 28 / 28 exact |
| before `?OnPaint` / `?LoadSave` / `?HandleResize` / `?OnDestroy` / `?OnFileExit` / `?CreatePage` | 7,077 | **49 / 55** | 907 / 1,133 | **27 / 28 — four exact members LOST** |
| **before `?SelectPage` (the BANKED position)** | **7,081** | **53 / 55** | **907 / 1,133** | 28 / 28 exact |
| before `?OnNotify` / `?GetTabName` / `?SetTabName` / `?CDialogicalEdit::OnChar` / `?CDialogicalEdit::OnKillFocus` / `?Page::~Page` / `?Page::operator=` | 7,081 | 53 / 55 | 907 / 1,133 | 28 / 28 exact |
| after `?CreatePage` … after `?Page::operator=` (same set, other side) | 7,081 | 53 / 55 | 907 / 1,133 | 28 / 28 exact |

**No placement beats the banked 7,081 / 53-of-55.** The rule is confirmed: `?OnSysCommand`
reaches 907 / 1,133 iff the four `OnEdit*` definitions come **after** `?OnSysCommand`, and
they must not sit between `?OnFileExit` and `?CreatePage` (the target's own link position),
where their own `data_[i]` SIB polarity flips and four exact members are lost.

The **general** sweep — every one of the module's 27 other definitions moved to the very
top and to the very end of the file (54 placements) — confirms the lever is real but
**saturated**: the best total any placement reaches is 7,081 with 53 / 55 exact, i.e. the
banked state. Every other placement is 7,024–7,081 and none of them moves
`?RenameCallback` off 302 / 307. Moving `?OnSysCommand` itself to the end, or
`?CreatePage` to the top, costs exact members (7,077 / 49 and 7,052 / 51).

### 3. Spelling battery on the corrected baseline — `?RenameCallback` does not move

Re-run on the banked baseline (the round-18 spelling negatives were measured on the
stale file):

| spelling of the five `data_[cur]` sites | `?RenameCallback` | `?OnSysCommand` | total | exact |
|---|---|---|---|---|
| integer sum, scaled index first (`cur*16 + (int)data_`) | 302 / 307 | 890 / 1,133 | 7,064 | 53 / 55 |
| integer sum, base first (`(int)data_ + cur*16`) | 302 / 307 | 890 / 1,133 | 7,064 | 53 / 55 |
| integer sum with a shift (`(cur<<4) + (int)data_`) | 302 / 307 | 890 / 1,133 | 7,064 | 53 / 55 |
| `sizeof`-scaled index first | 302 / 307 | 890 / 1,133 | 7,064 | 53 / 55 |
| plain pointer arithmetic (control) | 302 / 307 | 895 / 1,133 | 7,069 | 53 / 55 |
| the base named first (`Page *base = …; base[cur].…`) | **186 / 307** | 907 / 1,133 | 6,965 | 53 / 55 |
| the index named first (`int cur = …; data_[cur].…`) | **187 / 307** | 907 / 1,133 | 6,966 | 53 / 55 |
| the page pointer named (`Page *pg = &data_[cur]`) | **144 / 323** | 907 / 1,133 | 6,923 | 53 / 55 |

Naming an intermediate collapses the five sites into one (the five separate address
computations disappear), so the member's window collapses with it — much worse. Every
inline spelling that keeps the five sites separate is inert: the first difference stays at
241 and the 62 differing bytes stay identical.

The copy-loop and post-loop spellings were also re-run on the corrected baseline:

| spelling | `?OnSysCommand` | total | exact |
|---|---|---|---|
| copy loop as an integer sum, `data_` term first | 907 / 1,133 | 7,081 | 53 / 55 |
| copy loop as an integer sum, index term first | 907 / 1,133 | 7,081 | 53 / 55 |
| the copy loop's source pointer hoisted into a local | **869 / 1,133** | 7,043 | 53 / 55 |
| the destination walked explicitly (`*dst++ = …`) | **850 / 1,133** | 7,024 | 53 / 55 |
| the post-loop compare reading `m_pages.count_` back | **902 / 1,133** | 7,076 | 53 / 55 |
| the post-loop compare moved before the stores | **906 / 1,133** | 7,080 | 53 / 55 |
| the post-loop compare against a copy of `newCount` | **902 / 1,133** | 7,076 | 53 / 55 |

The two copy-loop integer-sum spellings reproduce the banked 907 / 1,133 exactly (7,081 /
53-of-55) — a second, independent route to the same shape, which confirms the shape is a
property of the expression's canonical form rather than of the loop's syntax. Nothing
reaches past 907.

### 4. Where `?OnSysCommand`'s remaining bytes stand

The banked build has **226** unmasked differing bytes (was 243), first difference 204,
351 differing bytes, length unchanged (1305 = 1305). The shift-loop SIB (shape a) is
**FIXED** — bytes 863, 882, 886, 895 and 899 are no longer in the diff set. What remains:

| shape | bytes | status |
|---|---|---|
| (a) the shift-loop `&m_pages.data_[n]` materialisation | 863, 882, 886, 895, 899 | **FIXED** by round 18's bank |
| (b) the inlined `operator=` copy loop's three-term sum | 1039–1071 | **open** — the target `mov edi,[esi+0x5c]; add edi,eax; add edi,ebx` (data_ first) against the candidate `mov ecx,[esi+0x5c]; lea edi,[eax+ebx*1]; add edi,ecx` (data_ last) |
| (c) the post-loop compare / store order | 1268–1304 | **open** — the target stores count_/data_ first, then `mov eax,[esi+0x64]; mov ecx,edi; cmp eax,ecx`; the candidate compares first |
| (d) downstream displacement shifts | 204, 477, 759, 770, 780, 1006, 1039, … | consequences of (b) |
| (3) the loop-top reload `mov edi,[esp+0x10]` | — | **FIXED** by round 18's bank |
| (4) the loop-exit `mov edi,eax` placement | — | **FIXED** by round 18's bank |

`?RenameCallback` is unchanged at **302 / 307**, first difference 241, 62 differing bytes,
length unchanged — the same five unmasked bytes (241, 268, 287, 314, 345), all SIB
base/index swaps of the `data_[cur]` sites.

### 5. Walls confirmed

- **The declared-function SET is not the cause** of the `?RenameCallback` SIB polarity
  (round 18): reducing the class to the target-fixed members does not flip it, and the five
  handlers are exact target members.
- **The expression's SPELLING is not the cause** (this round, re-verified on the corrected
  baseline): integer sums in either order, a shift, `sizeof`, pointer arithmetic and named
  intermediates are all inert or collapse the member.
- **The definition ORDER is the lever, but it is saturated**: ~110 placements across
  round 18 and round 19 (the four `OnEdit*` block, `?RenameCallback` itself, and every
  other definition moved to the top and to the end) never lift `?RenameCallback` off
  302 / 307, and never beat the banked 7,081 / 53-of-55. `?RenameCallback`'s polarity is
  decided by TU state that this family of placements cannot reach.
- **`?OnSysCommand`'s copy-loop sum order (b)** is reachable only through the copy loop's
  own spelling, and the two integer-sum spellings land exactly on the banked 907 / 1,133 —
  they do not go past it.

## Round-20 closure pass (2026-12-31) — the post-loop spelling banks +99 bytes; the call-target hypothesis is REFUTED; both SIB polarities characterised and left OPEN

**Result: one new banked change — the post-loop decrement written as a conditional
expression — lifts the object total from 7,081 to 7,180 (+99 bytes) and
`?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` from 907 / 1,133 to 1,006 / 1,133, with the
exact-member count unchanged at 53 / 55 and no member regressed and no member length
changed.** The drift check was **OK** at the start of the round, after the banked change
and at the end; `src/decls.h` and `src/host.cpp` were swept for stray declarations (none —
both still hash to the round-18 values `65e4818e…` / `40457287…`).

### 1. The round-20 lead — "a masked relocation hides a wrong call" — is REFUTED

A new read-only checker (`tools/call_targets.py`, added in this round) resolves every
direct call in a member to the function it lands on, on both sides, ignoring relocation
masks. Run on the two open members:

| member | candidate calls | target calls | findings |
|---|---|---|---|
| `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` | 25 | 25 | **0** |
| `?RenameCallback@@YAXPBD@Z` | 6 | 6 | **0** |

Every call resolves to the same function on both sides, so neither residual is a
mismatched call target: both are pure *encoding* differences. (The per-member probe
reports are `/tmp/opencode/probe_dcdl_calls_OnSysCommand.txt` and
`/tmp/opencode/probe_dcdl_calls_RenameCallback.txt`; the checker itself is
`tools/call_targets.py`, read-only.)

The stale-evidence check was run first: a fresh `module_evidence.py` run with `--pad 16`
reproduced the stored summary exactly (`EVIDENCE FRESH == STORED: True`), so the round
worked from a trustworthy baseline.

### 2. BANKED: the post-loop decrement as a conditional expression (+99 bytes)

`?OnSysCommand`'s close-page branch ends with

```cpp
delete[] m_pages.data_;
m_pages.count_ = newCount;
m_pages.data_ = newPages;
if (m_currentTab >= newCount)
    m_currentTab--;
SelectPage(m_currentTab);
```

The target encodes the tail as

```
046a  mov edx,[esp+0x14]
046e  mov [esi+0x60],edi        ; count_ = newCount
0471  mov [esi+0x5c],edx        ; data_  = newPages
0474  mov eax,[esi+0x64]        ; m_currentTab
0477  mov ecx,edi               ; a copy of the count
0479  cmp eax,ecx
047b  jl 0x481
047d  dec eax
047e  mov [esi+0x64],eax        ; the store happens only in the taken branch
```

while the candidate's `if` form hoists the load of `m_currentTab` above the two stores and
sinks the compare below them:

```
046b  mov eax,[esi+0x64]
046e  mov edx,[esp+0x14]
0472  cmp eax,edi
0474  mov [esi+0x60],edi
0477  mov [esi+0x5c],edx
047a  jl 0x480
047c  dec eax
047d  mov [esi+0x64],eax
```

Writing the same semantics as a **conditional expression** makes VC5 keep the two stores
in source order, keep the load of `m_currentTab` after them, and compare through a copy of
the count — i.e. it lands on the target's shape:

```cpp
m_currentTab = (m_currentTab >= newCount) ? m_currentTab - 1 : m_currentTab;
```

Measured (full module accounting, every variant compiled from the banked source):

| variant | object TOTAL | exact | `?OnSysCommand` | `?RenameCallback` |
|---|---|---|---|---|
| banked `if` form (round 18) | 7,081 / 7,312 | 53 / 55 | 907 / 1,133 | 302 / 307 |
| **conditional expression (BANKED)** | **7,180 / 7,312** | **53 / 55** | **1,006 / 1,133** | 302 / 307 |
| conditional, branches swapped | 7,180 | 53 / 55 | 1,006 / 1,133 | 302 / 307 |
| conditional, count in a local | 7,180 | 53 / 55 | 1,006 / 1,133 | 302 / 307 |
| `m_currentTab -= (m_currentTab >= newCount)` | 6,875 | 53 / 55 | 701 / 1,133 | 302 / 307 |
| `? (--m_currentTab) : m_currentTab` | 7,071 | 53 / 55 | 897 / 1,133 | 302 / 307 |
| `if (m_currentTab >= m_pages.count_)` (read-back) | 7,076 | 53 / 55 | 902 / 1,133 | 302 / 307 |
| `if` moved **before** the two stores | 7,080 | 53 / 55 | 906 / 1,133 | 302 / 307 |

The banked change is a pure spelling change: the value written to `m_currentTab` is
identical (`m_currentTab >= newCount ? m_currentTab - 1 : m_currentTab` ≡
`if (m_currentTab >= newCount) m_currentTab--;`), the comparison is the same signed
comparison, and the only difference in the emitted code is that the candidate now stores
`m_currentTab` unconditionally (with the same value it already holds) instead of only on
the decrementing path.

Per-member report for every member touched this round:

| member | equal / compared unmasked | first difference | differing bytes | length changed |
|---|---|---|---|---|
| `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` | **1,006 / 1,133** | 863 | **245** | no |
| `?RenameCallback@@YAXPBD@Z` | 302 / 307 (unchanged) | 241 | 62 (unchanged) | no |
| all other 53 code members | unchanged, still exact outside relocations | — | — | no |
| data rows (36) | 646 / 646 (unchanged) | — | — | — |

Object TOTAL 7,081 → **7,180**; EXACT-MEMBER COUNT **53 / 55** (unchanged); no member
regressed; no member length changed.

### 3. The two SIB polarities are characterised (both still OPEN)

With the round-18 mechanism (definition order) and the round-20 spelling battery both
exhausted, the polarity was mapped over the whole module (`/tmp/opencode/hunt_r20_sibmap.py`
lists every SIB-encoded access of every member on both sides):

| member | target's `data_[i]` accesses | candidate's | agreement |
|---|---|---|---|
| `?OnEditCopy/Cut/Delete/Paste` (exact) | base = `data_`, index = offset | same | ✓ |
| `?SelectPage` (exact) | base = `data_`, index = offset | same | ✓ |
| `?LoadSave` (exact) | base = `data_`, index = offset | same | ✓ |
| `?CreatePage` (exact) | base = offset, index = `data_` | same | ✓ |
| `?OnEditCopy` vs. the target's `?RenameCallback` | base = `data_` vs. base = offset | base = `data_` | ✗ |
| `?OnSysCommand` shift loop | pEdit statement base = offset, the other three base = `data_` | all four base = offset | ✗ |

So VC5's choice is **per statement and per function**, and the same source construct
(`data_[i]`) is encoded with either polarity in the same translation unit — the target
itself contains both (e.g. `?CreatePage` uses the offset as base while `?SelectPage` uses
the pointer). The candidate matches the target in the two members it gets right and is
opposite in the two it does not, and the "wrong" direction differs between them
(`?RenameCallback` wants offset-as-base, the shift loop wants pointer-as-base) — i.e. the
two residuals are anti-correlated, exactly as in round 19.

Levers tried this round on the new baseline, **all inert** (identical object bytes):

- *expression spelling*: pointer arithmetic (`*(m_pages.data_ + k)`, `*(newPages + k)`),
  a `Page *` local for the element, `->` instead of `.`, `&x` forms, the index written
  first (`cur[data_]`), an explicit integer sum (`(int)data_ + cur * 16`), a named
  intermediate for the offset, a `char *` cast with an explicit multiply, a temporary
  copy, references to the elements, a parenthesised array base — VC5 canonicalises all
  of them to the identical object;
- *loop structure*: `do`/`while` vs. `for`, the induction variable declared in the
  `for`-init vs. outside, the counter's type, the `break` spelled as a negated test or as
  a guard `if`, the loop condition merged (`k < newCount && k < m_pages.count_`);
- *definition order* (the round-18 mechanism) re-swept on the new baseline: every
  definition moved to the top of the file drops `?OnSysCommand` to 893, every definition
  moved to the end keeps it at 1,006 (or loses exact members) — **no placement beats the
  banked state**, and `?RenameCallback` stays at 302 / 307 in every one of the ~54
  placements, as in round 19's ~110-placement sweep.

### 4. Per-member semantic audit (mandatory for this round)

Both open members were audited instruction-by-instruction against the target: every
accumulator's initial value, every loop's trip count and start, every branch's condition
and polarity, every operand and store width, the side-effect order and every early exit.

**`?RenameCallback@@YAXPBD@Z` — CLEARED (the semantics are correct; the residual is
encoding-only).**

| aspect | target | candidate source | verdict |
|---|---|---|---|
| entry | `CString title` constructed empty (ctor call at 0x0021) | `CString title;` | ✓ |
| first call | `GetTabName(title, gDeDe->m_currentTab)` **inlined**: `TC_ITEM` on the stack (`mask = TCIF_TEXT`), a 104-byte buffer, `m_tab.GetItem(index,&item)` = `SendMessage(hWnd, 0x1305, m_currentTab, &item)`, then `name = buf` (CString copy call at 0x0074) | `gDeDe->GetTabName(title, gDeDe->m_currentTab);` (inlined by VC5) | ✓ |
| early exit 1 | `test edi,edi; je` — `text == 0` → exit (0x0080) | `text != 0 && …` | ✓ (same test, same order) |
| early exit 2 | `test eax,eax; je` — `gDeDe == 0` → exit (0x008f) | `&& gDeDe != 0` | ✓ (same order) |
| flag | `strcmp(title,text)`; `neg/sbb/neg` → 1 when different; `test al,al; je` → exit when equal | `bool different = strcmp(title, text) != 0; if (different)` | ✓ |
| `SetTabName` | `SendMessage(hWnd, 0x1306, gDePage, &item)` with `item.pszText = text` | `gDeDe->SetTabName(text, gDePage);` | ✓ |
| array | **`m_pages.data_` of `gDeDe`** — the page array of the console dialog | the same | ✓ |
| element | **`data_[gDeDe->m_currentTab]`** — the current tab's `Page` (element size 0x10) | the same | ✓ |
| store 1 | `&data_[cur].name` (CString at +0x8) = `""` → `CString::operator=` call | `…data_[…].name = "";` | ✓ |
| store 2 | `data_[cur].modified` = 1 — a **byte** store at +0xc (`c6 44 11 0c 01`) | `…modified = 1;` (a `char` field) | ✓ |
| store 3 | `data_[cur].pEdit` (+0) → `InvalidateRect(0, TRUE)` | `…pEdit->InvalidateRect(0, TRUE);` | ✓ |
| store 4 | `data_[cur].pEdit` → `SetFocus()` | `…pEdit->SetFocus();` | ✓ |
| store 5 | `data_[cur].pEdit` → `SendMessage(EM_SETREADONLY, 0, 0)` | `…pEdit->SendMessage(EM_SETREADONLY, 0, 0);` | ✓ |
| side-effect order | SetTabName → name → modified → InvalidateRect → SetFocus → SendMessage | the same | ✓ |
| residual | the five `data_[cur]` addresses are computed with the **scaled index in the SIB base slot** (`8d 4c 11 08`, `c6 44 11 0c`, `8b 04 11`, `8b 0c 02`, `8b 04 11`) | the same five addresses with the **pointer in the base slot** (`… 0a …`, `8b 0c 10`) | ✗ encoding only — all five compute the identical address `data_ + cur*16` |

**`?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` — CLEARED (semantics correct; the residual is
encoding-only).**

| aspect | target | candidate source | verdict |
|---|---|---|---|
| entry | `nID &= 0xfff0` | `nID &= 0xfff0;` | ✓ |
| dispatch | four compares against `0xef10`, `0xef40`, `0xef30`, `0xef20` in that order, else `Default()` | the same chain | ✓ |
| `0xef10` | `CreatePage(count_, 0x65646974, 0)`; `SelectPage(count_-1)`; `data_[currentTab].modified = 0` (byte store) | the same | ✓ |
| `0xef40` | `CFileDialog dlg(TRUE,"ncs","*.ncs",OFN_HIDEREADONLY,gFilter,0)`; `if (dlg.DoModal() == IDOK) { CreatePage(…); SelectPage(count_-1); }` | the same | ✓ |
| `0xef30` | `GetItemRect`/`Create`/`SetFont`/`GetTabName`/`SetWindowText`/`SetFocus`/`SetSel`/`gDeDe = this; gDePage = m_currentTab; m_dlgEdit.m_callback = RenameCallback` | the same | ✓ |
| `0xef20` guard | `if (m_pages.count_ > 1)` | `if (m_pages.count_ > 1)` | ✓ |
| `0xef20` head | `delete m_pages.data_[m_currentTab].pEdit; m_tab.DeleteItem(m_currentTab);` | the same | ✓ |
| shift loop | start = `m_currentTab`, trip count = `count_-1-m_currentTab`, one iteration per surviving page, each iteration copies the **next** page's four fields down one slot (`pEdit` dword at +0, `name` CString at +8, `modified` byte at +0xc, `type` dword at +4); the induction variable is the **byte offset** (`edi = n*16`, `edi += 0x10`) | the same four assignments in the same order | ✓ |
| `newCount` | `count_ - 1` | `int newCount = m_pages.count_ - 1;` | ✓ |
| allocation | `new Page[newCount]` (`operator new[]`, the 4-byte cookie at −4, the block size `count*16+4`) | the same | ✓ |
| copy loop | trip count = `min(newCount, count_)`, one 16-byte `Page` copy per iteration through the **inlined** `Page::operator=` (pEdit, pBase, type, name, modified in that order); the source address is `data_ + 16k`, the destination `newPages + 16k`; the early exit is `k >= count_` → `jge` to the delete | `for (k = 0; k < newCount; k++) { if (k >= m_pages.count_) break; newPages[k] = m_pages.data_[k]; }` | ✓ (same trip count, same early exit, same field order) |
| free | `delete[] m_pages.data_` (the cookie read at −4, `operator delete[]`, then `operator delete`) | `delete[] m_pages.data_;` | ✓ |
| stores | `count_ = newCount` then `data_ = newPages`, in that order | the same | ✓ |
| tab fix-up | `if (m_currentTab >= newCount) m_currentTab--;` — a **signed** compare, the store only on the decrementing path | the conditional expression (banked this round) — same value, same signed compare | ✓ (FIXED shape this round) |
| tail | `SelectPage(m_currentTab)` | the same | ✓ |
| residual | (a) the shift loop's `&data_[n]` materialisation uses the pointer in the SIB base slot for the `name`/`modified`/`type` statements; (b) the copy loop's three-term sum is `((data_ + eax) + ebx)` (two adds) where the candidate forms `data_ + (eax + ebx)` (one LEA + one add); (c) the post-loop compare/store order (see §2) | the same values, three different association/order choices | ✗ encoding only |

Verdict per member: `?RenameCallback` **CLEARED** (semantics known and correct; the five
residual bytes are the SIB base/index swap only). `?OnSysCommand` **CLEARED** for
semantics, **FIXED** this round for the post-loop shape (the conditional-expression
spelling, +99 bytes), and **still open** for the two SIB/association residuals.

### 5. Walls confirmed

- **A masked relocation does not hide a wrong call** (§1): 25/25 and 6/6 call targets match.
- **The post-loop's `if` spelling cannot reach the target's block** — every `if`/`else`
  variant hoists the load of `m_currentTab` above the two stores and sinks the compare
  below them; only the conditional expression moves the load after the stores, and even
  then the candidate's block still differs from the target's (the target keeps the
  conditional store, the candidate's ternary form stores unconditionally).
- **The SIB polarity is not steerable by the expression's spelling** (≈30 distinct
  spellings tried this round for the two sites) nor by the loop's structure, nor by the
  definition order (re-swept on the new baseline; the banked placement remains optimal).

## Round-18 closure pass (2026-12-31) — the lead REFUTED, and a NEW MECHANISM that banks +17 bytes

**Result: the round-18 lead is refuted, but the round found and banked a new mechanism
that lifts the object total from 7,064 to 7,081 with the exact-member count unchanged at
53 / 55.** The drift check was **OK** at the start and at the end of the round, and
`src/decls.h` / `src/host.cpp` were swept for stray declarations (none).

### 1. The lead — removing the five unused `afx_msg` handlers — is REFUTED

The round-18 hypothesis was that the five handlers the message map does not use
(`OnFileExit`, `OnEditCopy`, `OnEditCut`, `OnEditDelete`, `OnEditPaste`) are declared in
the candidate's class but NOT in the target's, and that the extra declarations drive the
SIB canonicalisation. Measured directly:

| variant | object TOTAL | exact | `?RenameCallback` | `?OnSysCommand` |
|---|---|---|---|---|
| canonical (baseline) | **7,064 / 7,312** | **53 / 55** | 302 / 307 (5 SIB bytes) | 890 / 1,133 |
| A: the five declarations **and** definitions removed | 6,964 / 7,195 | **48 / 50** | 302 / 307 (**unchanged — no flip**) | 907 / 1,133 |

Two independent reasons to reject it:

- **The encoding does NOT flip.** With the five handlers gone the class is reduced to the
  target-fixed members (four virtuals + the message-map handlers), yet all five sites still
  emit the candidate's encoding (`lea ecx,[edx+ecx*1+0x8]`, SIB byte `0a`) and the member
  stays at **302 / 307** with the same five differing bytes (241, 268, 287, 314, 345).
  The declared-function SET is therefore **not** the cause of the SIB polarity.
- **It is a regression.** The five handlers are **exact target members**
  (`?OnFileExit@CDeConsoleDlg@@IAEXXZ` 5 B, `?OnEditCopy@CDeConsoleDlg@@IAEXXZ` 32 B, and
  the three siblings, all `IAEXXZ` = public `__thiscall` void()), currently exact at
  5/5 and 28/28 each. Removing them drops the exact count 53 → 48 and the total
  7,064 → 6,964. The hypothesis' premise was wrong: the target *does* declare them.

Also refuted this round (all measured, all inert): the five handler definitions removed but
the declarations kept (identical to the A variant's OnSysCommand result); adding 1–8 dummy
member **declarations** to the class; adding 1–8 dummy **free** function definitions before
/ after `?OnSysCommand` / at the TU end; adding externally visible helpers whose bodies
have the same `m_pages.data_[m_currentTab].pEdit->SendMessage(...)` shape (1–8 of them);
and rewriting the five `?RenameCallback` sites as an integer sum
(`cur*16 + (int)data_`, `data_ + cur*16`, `cur<<4 + (int)data_`, `cur*sizeof(Page) + (int)data_`)
— VC5 canonicalises every one of them back to the identical object.

### 2. NEW MECHANISM (banked): the SIB polarity is steered by the MODULE's DEFINITION ORDER

The A-variant above moved `?OnSysCommand` from 890 → 907 / 1,133 **without touching the
declarations** — isolating the trigger to the `.cpp` side. A decomposition battery then
showed:

- removing only the five **definitions** (declarations kept) → also 907: the trigger is in
  the source file, not in the class's member-function table;
- **adding** functions (free or member, any body, any position) → inert;
- **moving** the four `OnEdit*` definitions → moves the shape.

So VC5's canonicalisation of the pointer sum `data_[i]` (whether the scaled index or the
base pointer lands in the SIB base slot) depends on **where the enclosing function
definitions sit in the translation unit** — i.e. on TU-level optimiser state, not on the
expression's spelling or on the class's declaration set.

A full placement sweep (the four `OnEdit*` definitions moved to every anchor in the file)
gives a clean rule:

| placement of the four `OnEdit*` definitions | `?OnSysCommand` | `?OnEditCopy` | total | exact |
|---|---|---|---|---|
| before `?GleanFileTitle` / `?PoseNovaConsole` / `?AddDescCallback` / `?RenameCallback` / `?OnCommand` / `?OnSysCommand` | 890 / 1,133 | 28 / 28 exact | 7,064 | 53 / 55 |
| before `?OnPaint` / `?LoadSave` / `?HandleResize` / `?OnDestroy` / `?OnFileExit` / `?CreatePage` | **907 / 1,133** | **27 / 28 (regressed)** | 7,077 | **49 / 55** |
| before `?SelectPage` / `?OnNotify` / `?GetTabName` / `?SetTabName` | **907 / 1,133** | 28 / 28 exact | **7,081** | **53 / 55** |

**Rule:** `?OnSysCommand` reaches the target's shape iff the four `OnEdit*` definitions come
**after** `?OnSysCommand` in the file; but they must not sit between `?OnFileExit` and
`?CreatePage` (the target's own link position), because there the four `OnEdit*` handlers
lose their last exact byte as well — the same `data_[i]` SIB polarity flips inside them.

**Banked change:** the four `OnEdit*` definitions moved to just before
`CDeConsoleDlg::SelectPage` (their bodies byte-for-byte unchanged). Measured:

| | before | after |
|---|---|---|
| object TOTAL (equal / compared) | 7,064 / 7,312 | **7,081 / 7,312** (+17) |
| EXACT-MEMBER COUNT | 53 / 55 | **53 / 55** (unchanged) |
| `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` | 890 / 1,133, 371 differing, first diff 9 | **907 / 1,133**, 351 differing, first diff 9 |
| `?RenameCallback@@YAXPBD@Z` | 302 / 307, 62 differing, first diff 3 | 302 / 307 (unchanged) |
| data rows | 646 / 646 | 646 / 646 (unchanged) |
| members regressed | — | **0** |
| member lengths changed | — | **0** |

The change also makes the reconstruction **more faithful**: the target's own link order is
`?OnDestroy` 0x48e0b0, `?OnFileExit` 0x48e0e0, `?OnEditCopy` 0x48e100, `?OnEditCut`
0x48e130, `?OnEditDelete` 0x48e160, `?OnEditPaste` 0x48e190, `?CreatePage` 0x48e1c0,
`?SelectPage` 0x48e6a0 — i.e. the five handlers are contiguous and `?OnSysCommand`
(0x48c430) sits far earlier. The reconstruction had them split (four at the top of the
file, `?OnFileExit` next to `?OnDestroy`); the banked order matches the target's.

### 3. Which of `?OnSysCommand`'s four micro-shapes each byte belongs to

After the banked change `?OnSysCommand` has **226** unmasked differing bytes (was 243),
first difference at offset 9, 351 differing bytes total:

| shape | bytes | target | candidate (after the banked change) | state |
|---|---|---|---|---|
| (1) shift-loop `&m_pages.data_[n]` materialisation (5 SIB bytes) | 863, 882, 886, 895, 899 | `lea eax,[edx+edi*1]` (base = `data_`) | `lea eax,[edi+edx*1]` (base = the walk pointer) | **open** — the same polarity question, in the opposite direction to `?RenameCallback` |
| (2) the inlined `operator=` copy loop's three-term sum | 1041–1046 (+ the whole 1043–1070 block that follows) | `mov edi,[esi+0x5c]; add edi,eax; add edi,ebx` (data_ **first**) | `mov ecx,[esi+0x5c]; lea edi,[eax+ebx*1]; add edi,ecx` (data_ **last**) | **open** — the copy loop's three-term association |
| (3) the loop-top reload the candidate hoists away | — | `mov edi,[esp+0x10]` at the loop top | **now present** | **FIXED** by the banked change |
| (4) the loop-exit `mov edi,eax` placement | — | after the `jl` (0x0444) | **now after the `jl`** | **FIXED** by the banked change |
| (5) the post-loop compare / store order | 1268–1304 | stores count_/data_ first, then `mov eax,[esi+0x64]; mov ecx,edi; cmp eax,ecx` | `cmp eax,edi` first, then the stores | **open** |
| (6) downstream displacement shifts | 204, 477, 759, 770, 780, 1006, 1039, … | jump displacements | shifted by the one-byte loop difference | consequence of (2) |

`?RenameCallback` is unchanged at **302 / 307** with the same five unmasked differing bytes
(241, 268, 287, 314, 345 — the SIB base/index swap of the five `data_[cur]` sites) and the
same 62 differing bytes (the other 57 are inside relocation masks).

### 4. Walls confirmed

- **The declared-function SET is not the cause of the `?RenameCallback` SIB polarity.**
  Reducing the class to the target-fixed members does not flip it (302 / 307, unchanged),
  and the five handlers are exact target members, so the set cannot be reduced anyway.
- **Expression spelling cannot flip it.** Every source shape tried (integer sum with the
  index first / the base first, a shift, `sizeof`, a named intermediate, a `Page *` local,
  a helper function) compiles to the byte-identical object — VC5 canonicalises the pointer
  sum regardless of the spelling.
- **The remaining lever is TU-level definition order**, now characterised: `?OnSysCommand`
  is FIXED by placing the four `OnEdit*` definitions after it; `?RenameCallback` did not
  respond to any of the ~60 placements tried (it stays at 302 / 307 in every one), so its
  SIB polarity is driven by something else in the TU state that this round did not find.

## Closure attempts (2026-12-30 pass — both residuals remain open)

A dedicated iteration pass (~35 compile+compare cycles, fresh tags `dcdl-t1`..`dcdl-tz`)
attacked both residuals. Nothing reduced the diff counts; `src/` was left at the best
state (the original reconstruction, byte-identical to the previous one) and builds a/b,
evidence and this file were regenerated from it.

What the disassembly shows (per-function compare + capstone on both sides):

- `RenameCallback` (5 bytes): every site is the same 4-instruction shape
  `mov eax,[gDeDe]; mov ecx,[eax+0x64] (cur); mov edx,[eax+0x5c] (data_); shl ecx,4;
  <lea|mov> reg,[..+disp]`. Target encodes the sum as base=cur*16/index=data_
  (`8d 4c 11 08`, `c6 44 11 0c`, `8b 04 11`, `8b 0c 02`); the build encodes
  base=data_/index=cur*16 (`0a`/`10` SIB bytes). Same registers, same loads, same
  scheduling — only the SIB base/index slot assignment differs.
- `OnSysCommand` close branch (243 bytes, all downstream of three micro-shapes):
  (1) shift-loop statements 2–4 materialize `&m_pages.data_[n]` via
  `lea eax,[..]` — target `8d 04 3a` (base=data_, index=walk) vs built `8d 04 17`
  (base=walk, index=data_); statement 1 (folded into `mov` operands, SIB 0x07) matches
  in both. (2) the `operator=`-inlined copy loop computes `&m_pages.data_[k]` as a
  three-term sum — target `mov edi,[esi+5c]; add edi,eax; add edi,ebx` (data_ first)
  vs built `mov ecx,[esi+5c]; lea edi,[eax+ebx]; add edi,ecx` (data_ last), plus the
  loop-top `mov edi,[esp+0x10]` reload the built hoists away, and the loop-exit
  `mov edi,eax` the built hoists above the `jl`. (3) the post-loop compare: target
  stores count/data_ first, then `mov eax,[esi+64]; mov ecx,edi; cmp eax,ecx` vs built
  `cmp eax,edi` before the stores. The inlined `SelectPage` tail of the same function is
  byte-exact in the build and uses the target's base=cur encoding — the built compiler
  produces both encodings in the same function.

Experiment families tried (each verified per-function, and against the other members
before any acceptance; none changed a single non-timestamp byte):

1. Source shapes for the five `RenameCallback` accesses: pointer-add `*(p + i)`,
   address-of `&p[i].m`, `p + i ->`, explicit integer arithmetic
   `(cur * 16) + (int)data_` with casts, an inline member helper `Page *PageAt(int)`,
   free-function helpers with both argument orders — all compile to the byte-identical
   object (VC5 canonicalizes pointer sums regardless of source order).
2. `OnSysCommand` loop variables: `int n; for (n = ...)` vs `for (int n = ...)`, and the
   same for `k` — byte-identical objects (same AST after parsing; unlike the resourcemgr
   case there is no early-initialized store to reschedule).
3. Definition order: moving the `GetTabName`/`SetTabName` definitions before
   `RenameCallback`/after the message maps — byte-identical. Truncating the TU after
   RenameCallback/OnSysCommand/LoadSave/OnChar changes RCB's code (92 vs 88 relocation
   bytes — the later definitions enable the inlining), but never to the target shape.
4. Union alias `pBase` for the three `pEdit` accesses — byte-identical.
5. Oracle bisect (separate small TU reproducing the 5-site pattern): with a class
   declaring only data members + `GetTabName`/`SetTabName`, the compiler naturally emits
   the target's base=cur encoding at all five sites; adding the class's
   `protected: virtual ...` block (or even only the four virtuals, or only the afx_msg
   handler declarations) flips all five sites to the built's base=data_ encoding.
   The flip is independent of: declaration order, public vs protected access, an
   intermediate base class holding the virtuals, member order, extra/unused member
   declarations (count sweep 0..4), trivial vs real `GetTabName`/`SetTabName` bodies
   inlined ahead of the sites, per-statement scoped index locals, and an `unsigned`
   index. Since the real class must keep its virtuals (the vtable rows and the four
   virtual members are target-fixed), this isolates the residual to a frontend
   canonicalization effect of the class's member-function table that none of the legal
   source shapes tried here can neutralize.

For a future attempt: the oracle shows the target encoding is reachable from the same
body when the class's declared-function set changes, so the lever is in decls.h/class
declaration shape, not in the function bodies; finding which property of the original
class declaration (beyond those reproduced here) restores the base=cur encoding is the
open question. The `OnSysCommand` loop shapes likely fall out of the same mechanism,
given the built/target role reversal matches `RenameCallback` exactly.

## Round-2 bisection (2026-12-30, second pass — trigger identified, no closure)

Using the round-1 oracle (small probe TU, transient builds only; canonical a/b untouched
while probing), the flip was bisected to a minimal, precisely-characterised trigger:

- **Trigger.** Declaring member functions with the four CDialog/CWnd override signatures
  (`DoDataExchange(CDataExchange *)`, `OnInitDialog()`, `OnCommand(WPARAM, LPARAM)`,
  `OnNotify(WPARAM, LPARAM, LRESULT *)`) **and** declaring member functions with three
  parameterless `void()` signatures (or one of the module's own `LoadSave`/`CreatePage`/
  `SelectPage`/`HandleResize` signatures, or the twelve `afx_msg` handlers — any ≥3
  additional member functions) flips all five `RenameCallback` sites. The `virtual`
  keyword is **not** required (hiding the base virtuals with plain declarations flips
  identically); the name of every member is irrelevant (renamed members flip the same).
- **Independence.** Either half alone does nothing: the four override signatures without
  the extra functions → target encoding; ≥8 plain functions without the override
  signatures → target encoding. No access-section effect survives once this composition
  is fixed (public/protected labels, section order, virtual-block-first/last, extras
  first/last all flip identically).
- **Monotone.** Beyond the threshold the flip never reverts: padding the class with
  16–64 additional dummy member declarations keeps the wrong encoding.
- **Exhausted counter-shapes** (all keep the flip): declaration order variants, access
  variants, an empty second base class, `friend` declarations, declared-but-undefined
  static members, nested enum/struct, renaming every invisible data member
  (`m_pages`, `m_currentTab`, the `array` and `Page` member names), dropping the
  `virtual` keyword, and declaring a sibling message-map class before or after.

For the real class the trigger is unavoidable by construction: the four override
signatures are pinned by the exact members
`?DoDataExchange@CDeConsoleDlg@@MAEXPAVCDataExchange@@@Z`, `?OnInitDialog@…`,
`?OnCommand@…`, `?OnNotify@…`, and the member-function count (≥23 declared, before
counting the message map's `GetMessageMap`) is pinned by the exact members and the
message-map data rows. Moving data members into an intermediate base is moreover
structurally impossible: the `??0/??1/??4Page@CDeConsoleDlg@@…` symbols pin `Page`'s
nesting inside `CDeConsoleDlg`, while `m_pages` must stay the first data member at
+0x5c — a base holding `array<Page>` could neither see the nested type nor preserve the
symbols.

Conclusion: the wrong-encoding state is a frontend canonicalization that any faithful
declaration of this class necessarily reaches in an isolated TU, so the original's
target encoding must have depended on TU-level state the probes cannot reproduce (for
example the original source may have expressed these accesses through an inlined callee
whose trees were built before the class table reached its final state). The probe TUs
remain in `/tmp/opencode` (`dcdl_r2_probe*.py`) for further passes; `src/`, canonical
builds `dcdl-a`/`dcdl-b`, evidence and audit are unchanged and consistent with round 1.

## Round-3 pass (2026-12-30, inlined-callee hypothesis — negative)

Round 3 tested the recorded hypothesis ("the target's encoding depends on these accesses
being expressed through an inlined callee whose trees were built before the class table
reached its final state") directly, one variable at a time, in probe TUs built from the
real `decls.h` (which is in the flipped state):

- **In-class accessor path.** An inline member accessor
  `array<Page> *Pages() { return &m_pages; }` declared before the protected block, with
  the five accesses rewritten as `gDeDe->Pages()->data_[gDeDe->m_currentTab]…`, and the
  round-1-style `Page *PageAt(int)` variant — both compile to the identical flipped
  stream (still 5 SIB diffs, same shape).
- **Early-free-function path.** A `static inline void *DePageAt(void *pages, int i)`
  helper performing the address computation, defined *before* the `gDeDe` definition and
  called as `((CDeConsoleDlg::Page *)DePageAt(&gDeDe->m_pages, …))->field` — flipped
  identically; defining the same helper *after* the class (control) is also flipped.
- **Message-map pre-state.** The probe previously lacked the three
  `BEGIN_MESSAGE_MAP`/`END_MESSAGE_MAP` implementations (with their member-pointer
  casts) that the real TU parses immediately before `RenameCallback`; adding them first
  in the probe TU changes nothing.
- **TU-prefix state.** Compiling the real TU truncated immediately after
  `RenameCallback` with `GetTabName`/`SetTabName` definitions appended at the end (so the
  backend still inlines them — same 88-relocation-byte stream and 5 diffs as the full TU)
  shows the flip is already present when `RenameCallback` is the first defined function.
  The truncation *without* the two definitions produces a genuinely different stream
  (92 relocation bytes, calls instead of the inlined bodies), confirming the inlining is
  order-independent.

Every variant reproduces the wrong encoding with the same instruction shape; none moves
toward the target's `base=cur*16 / index=data_` pairing. The negative result strengthens
the round-2 conclusion: in any isolated TU constructible from this reconstruction, the
flip is a pure function of the class declaration composition, is monotone once past the
trigger, and is insensitive to expression path, callee construction order, message-map
state, and TU prefix. The distinguishing state of the original translation unit remains
unidentified; probe scripts are kept in `/tmp/opencode/dcdl_r3_probe*.py`.

`src/`, canonical builds `dcdl-a`/`dcdl-b`, evidence and audit are unchanged and remain
consistent (53/55, data 25 + 29 + 0).

## Unresolved mismatches

- `?RenameCallback@@YAXPBD@Z`: 302/307 unmasked bytes equal; 5 bytes are SIB base/index encodings only (offsets 241, 268, 287, 345 are `8d 4c 11 08` vs built `8d 4c 0a 08`; offset 314 is `8b 0c 02` vs built `8b 0c 10`; all accesses compute the same `m_pages.data_[cur]` address; register order/loads and all other bytes match). Every spelling of the access tried in rounds 19 and 20 compiles to the identical object, and no definition-order placement changes it.
- `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z`: 1,006/1,133 unmasked bytes equal, length 1305/1305; the differences are (i) the close-branch shift-loop `&data_[n]` SIB order at three statements (target `8d 04 3a` vs built `8d 04 17`, five SIB bytes with the stores/loads that reuse them), (ii) the `operator=`-inlined copy loop's three-term address sum association (`mov edi,[esi+5c]; add edi,eax; add edi,ebx` vs built `mov ecx,[esi+5c]; lea edi,[eax+ebx]; add edi,ecx`), and (iii) the post-loop compare/store order — the target loads `m_currentTab` after the two stores and compares through a copy of the count (`mov eax,[esi+64]; mov ecx,edi; cmp eax,ecx`), the candidate's conditional-expression form loads it before the stores and compares in place (`cmp eax,edi`) — plus the downstream displacement shifts that follow from those one-byte differences. No missing/extra code path.
- Linked code comparison is raw-only and therefore differs for functions with relocated calls (5 linked raw exact of 53 located, 2 static wrappers missing from public map); object comparison outside relocations is the reconstruction bar, as in sibling modules.

## Ledger expectation (no ledger edited here)

Expected coverage rows (91 rows: 55 code unique addresses + 36 data):

```
function 0x0048bb10 5     ?OnQueryDragIcon@CWnd@@IAEPAUHICON__@@XZ
function 0x0048bb30 163   ?GleanFileTitle@@YA?AVCString@@PBD@Z
function 0x0048bc10 113   ?PoseNovaConsole@@YAXPAVScope@@@Z
function 0x0048bcb0 32    _$E168
function 0x0048bce0 16    _$E166
function 0x0048bd00 16    ?AddDescCallback@@YAXPBD@Z
function 0x0048bd20 190   ??0CDeConsoleDlg@@QAE@PAVCWnd@@@Z
function 0x0048be10 30    ??_GCFont@@UAEPAXI@Z
function 0x0048be40 70    ??1CFont@@UAE@XZ
function 0x0048beb0 30    ??_GCDialogicalEdit@@UAEPAXI@Z
function 0x0048bee0 5     ??1CDialogicalEdit@@UAE@XZ
function 0x0048bf00 30    ??_GCDeConsoleDlg@@UAEPAXI@Z
function 0x0048bf30 3     ?DoDataExchange@CDeConsoleDlg@@MAEXPAVCDataExchange@@@Z
function 0x0048bf50 6     ?GetMessageMap@CDeConsoleDlg@@MBEPBUAFX_MSGMAP@@XZ
function 0x0048bf70 376   ?OnInitDialog@CDeConsoleDlg@@MAEHXZ
function 0x0048c150 395   ?RenameCallback@@YAXPBD@Z
function 0x0048c350 91    ?OnCommand@CDeConsoleDlg@@MAEHIJ@Z
function 0x0048c430 1305  ?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z
function 0x0048caa0 74    ??1CFileDialog@@UAE@XZ
function 0x0048cb10 26    ?OnPaint@CDeConsoleDlg@@IAEXXZ
function 0x0048cb40 2653  ?LoadSave@CDeConsoleDlg@@QAEX_N@Z
function 0x0048d840 30    ??_GCEdit@@UAEPAXI@Z
function 0x0048d870 273   ??1CDeConsoleDlg@@UAE@XZ
function 0x0048d9e0 25    ??0CLoudEdit@@QAE@XZ
function 0x0048da10 30    ??_GCLoudEdit@@UAEPAXI@Z
function 0x0048da40 5     ??1CLoudEdit@@UAE@XZ
function 0x0048da60 6     ?GetMessageMap@CLoudEdit@@MBEPBUAFX_MSGMAP@@XZ
function 0x0048da80 810   ?OnChar@CLoudEdit@@IAEXIII@Z
function 0x0048de80 6     ?OnGetDlgCode@CLoudEdit@@IAEIXZ
function 0x0048dea0 19    ?OnSize@CDeConsoleDlg@@IAEXIHH@Z
function 0x0048ded0 372   ?HandleResize@CDeConsoleDlg@@QAEXXZ
function 0x0048e0b0 19    ?OnDestroy@CDeConsoleDlg@@IAEXXZ
function 0x0048e0e0 5     ?OnFileExit@CDeConsoleDlg@@IAEXXZ
function 0x0048e100 32    ?OnEditCopy@CDeConsoleDlg@@IAEXXZ
function 0x0048e130 32    ?OnEditCut@CDeConsoleDlg@@IAEXXZ
function 0x0048e160 32    ?OnEditDelete@CDeConsoleDlg@@IAEXXZ
function 0x0048e190 32    ?OnEditPaste@CDeConsoleDlg@@IAEXXZ
function 0x0048e1c0 958   ?CreatePage@CDeConsoleDlg@@QAEXHHPBD@Z
function 0x0048e670 18    ??0CEdit@@QAE@XZ
function 0x0048e6a0 131   ?SelectPage@CDeConsoleDlg@@QAEXH@Z
function 0x0048e760 185   ?OnNotify@CDeConsoleDlg@@MAEHIJPAJ@Z
function 0x0048e850 87    ?GetTabName@CDeConsoleDlg@@QAEXAAVCString@@H@Z
function 0x0048e8d0 5     ??1CCommonDialog@@UAE@XZ
function 0x0048e8f0 53    ?SetTabName@CDeConsoleDlg@@QAEXPBDH@Z
function 0x0048e940 6     ?GetMessageMap@CDialogicalEdit@@MBEPBUAFX_MSGMAP@@XZ
function 0x0048e960 190   ?OnChar@CDialogicalEdit@@IAEXIII@Z
function 0x0048ea50 6     ?OnGetDlgCode@CDialogicalEdit@@IAEIXZ
function 0x0048ea70 114   ?OnKillFocus@CDialogicalEdit@@IAEXPAVCWnd@@@Z
function 0x0048eb10 38    ??1?$array@UPage@CDeConsoleDlg@@@@QAE@XZ
function 0x0048eb50 80    ??_EPage@CDeConsoleDlg@@QAEPAXI@Z
function 0x0048ebc0 15    ??0Page@CDeConsoleDlg@@QAE@XZ
function 0x0048ebe0 8     ??1Page@CDeConsoleDlg@@QAE@XZ
function 0x0048ec00 47    ??4Page@CDeConsoleDlg@@QAEAAU01@ABU01@@Z
function 0x0048ec40 30    ??_GCTabCtrl@@UAEPAXI@Z
function 0x0048ec70 8     ??_9@$BIE@AE
data     0x006f1458 8     ?messageMap@CDeConsoleDlg@@1UAFX_MSGMAP@@B
data     0x006f1460 168   ?_messageEntries@CDeConsoleDlg@@0PBUAFX_MSGMAP_ENTRY@@B
data     0x006f1508 8     ?messageMap@CLoudEdit@@1UAFX_MSGMAP@@B
data     0x006f1510 72    ?_messageEntries@CLoudEdit@@0PBUAFX_MSGMAP_ENTRY@@B
data     0x006f1558 8     ?messageMap@CDialogicalEdit@@1UAFX_MSGMAP@@B
data     0x006f1560 96    ?_messageEntries@CDialogicalEdit@@0PBUAFX_MSGMAP_ENTRY@@B
data     0x006f1630 216   ??_7CDeConsoleDlg@@6B@
data     0x006f1738 192   ??_7CDialogicalEdit@@6B@
data     0x006f1820 20    ??_7CFont@@6B@
data     0x006f1838 192   ??_7CLoudEdit@@6B@
data     0x007471d0 118   ??_C@_0HG@NDFL@Nova?5Console?5Scripts?5?$CI?$CK?4ncs?$CJ?$HM?$CK?4n@
data     0x00747260 14    ??_C@_0O@JHLN@MS?5Sans?5Serif?$AA@
data     0x00747270 12    ??_C@_0M@HLIB@Courier?5New?$AA@
data     0x00747280 12    ??_C@_0M@LCJC@?$CGClose?5Page?$AA@
data     0x00747290 13    ??_C@_0N@EEDK@?$CGRename?5Page?$AA@
data     0x007472a0 14    ??_C@_0O@ILPI@?$CGOpen?5Page?4?4?4?$AA@
data     0x007472b0 10    ??_C@_09EJJB@Ne?$CGw?5Page?$AA@
data     0x007472bc 4     ??_C@_03FOFM@ncs?$AA@
data     0x007472c0 6     ??_C@_05EEKI@?$CK?4ncs?$AA@
data     0x007472c8 27    ??_R0PAVESyntaxError@@@8
data     0x007472e8 3     ??_C@_02PIMC@?$AN?6?$AA@
data     0x007472ec 17    ??_C@_0BB@NDNA@?$CK?5SYNTAX?5ERROR?3?5?$AA@
data     0x00747300 13    ??_C@_0N@HNEB@AUTOEXEC?4NCS?$AA@
data     0x00747310 4     ??_C@_03DOOP@?1?1?1?$AA@
data     0x00747314 9     ??_C@_08HOOL@SelTo_?$CFd?$AA@
data     0x00747320 11    ??_C@_0L@EKCM@SelFrom_?$CFd?$AA@
data     0x00747330 8     ??_C@_07CKBP@File_?$CFd?$AA@
data     0x0074733c 5     ??_C@_04BGC@?4ncs?$AA@
data     0x00747344 4     ??_C@_03FPDD@?5As?$AA@
data     0x00747348 6     ??_C@_05FLIO@Save?5?$AA@
data     0x00747350 7     ??_C@_06FOPC@Height?$AA@
data     0x00747358 6     ??_C@_05PJLH@Width?$AA@
data     0x00747360 7     ??_C@_06BFCF@DefTab?$AA@
data     0x00747368 8     ??_C@_07KNDN@NumTabs?$AA@
data     0x00747374 12    ??_C@_0M@KMKF@NovaConsole?$AA@
data     0x00747384 8     ??_C@_07LDMM@?$CINew?$CFd?$CJ?$AA@
```

All code rows resolve in the object; 53/55 resolve linked by map name and the two static C-string wrappers `_$E168`/`_$E166` are object-only static symbols. All 36 data rows resolve by map name in the linked host; 7 fully pointer-masked rows and 29 exact/outside-relocation rows account for every byte. No ledger, public doc, `.local/SESSION.md` or build file outside this module/evidence was modified.

## Round-21 (2027-01-01) — the `_$E168`/`_$E166` premise resolved DEFINITIVELY: they were never open; module final at 53/55

**Result: no source change, none possible, none needed.** The round was commissioned on the
premise that the module's two open members are the static C-string wrappers `_$E168`/`_$E166`
and that closing them could reach 55/55. **That premise is false**, and the round's
disassembly evidence settles it in both directions:

### 1. The wrappers are NOT open members — they are already exact outside relocations

The canonical evidence (`.local/evidence/modules/dcdl-{a,b}.json`) scores exactly two code
members `exact_outside_masks: false`, in both builds:

| member | equal/compared unmasked |
|---|---|
| `?RenameCallback@@YAXPBD@Z` | 302/307 |
| `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` | 1,006/1,133 |

`_$E168` and `_$E166` are **inside the 53**: `_$E168` 16/16 unmasked equal (4 relocations ×
4 B masked), `_$E166` 8/8 (2 relocations × 4 B masked). They are "missing" only in the
**linked** comparison, because they are internal (file-scope) symbols and `LINK /MAP` never
lists internal symbols — the candidate's own `host.map` contains zero `_$E` entries (checked).
The reconstruction bar for this module is the object comparison outside relocations (recorded
since the first rounds); under that bar the wrappers are closed and have been all along.

### 2. Full characterization — what the wrappers ARE (target bytes + candidate relocations)

Target `_$E168` @ 0x48bcb0, 32 B (`built_stripped` extent 32 = `target_stripped` 32):

```
b9 f8 95 75 00   mov ecx, 0x7595f8      ; this = gDescription
e8 38 b7 21 00   call 0x6a73f2          ; CString::CString(void)
68 e0 bc 48 00   push 0x48bce0          ; &_$E166 — its own dtor wrapper
e8 ac 5a 1f 00   call 0x681770          ; _atexit
83 c4 04         add esp, 4
c3               ret
90 ×8            (padding to the section's 32-B extent)
```

Target `_$E166` @ 0x48bce0, 16 B (`built_stripped` 16 = `target_stripped` 16):

```
b9 f8 95 75 00   mov ecx, 0x7595f8      ; this = gDescription
e9 53 b8 21 00   jmp 0x6a753d           ; tail-call CString::~CString
90 ×6            (padding)
```

This is the VC5 **dynamic-initializer / exit-destructor pair** for a file-scope object with a
non-trivial constructor — not CRT-internal dynamic-initializer stubs dependent on the CRT
build, and not linker-generated: they are the compiler's own output for the module's source
line `static CString gDescription;` (`src/DeConsoleDlg.cpp:5`). The candidate object carries
the same two symbols with byte-identical opcode skeletons and relocations resolving to the
exactly analogous symbols (read with the project's `tools/coff.py`):

| `_$E168` reloc | resolves to | | `_$E166` reloc | resolves to |
|---|---|---|---|---|
| @+0x1 (addr32) | `_gDescription$S30819` | | @+0x1 (addr32) | `_gDescription$S30819` |
| @+0x6 (call32) | `??0CString@@QAE@XZ` | | @+0x6 (jmp32) | `??1CString@@QAE@XZ` |
| @+0xb (addr32) | `_$E166` | | | |
| @+0x10 (call32) | `_atexit` | | | |

Cross-check that the target's `0x7595f8` really is `gDescription`: the **exact** member
`?AddDescCallback@@YAXPBD@Z` (@0x48bd00, `mov eax,[esp+4]; mov ecx,0x7595f8; push eax; call
<CString::operator+=>; ret`) uses the same `this` for `gDescription += text;`. And `gScope`
is a plain `Scope *` (zero-initialised, no dynamic init), which is why exactly one `_$E` pair
exists. The compiler generated the identical internal names `_$E168`/`_$E166` from the same
parse state — the candidate never spells them; the input audit remains clean.

### 3. Verdicts

| member | verdict |
|---|---|
| `_$E168` | **CLOSED** in the object bar (16/16 unmasked, no first difference); structurally unresolvable in the linked bar (internal symbol; `/MAP` omission is by construction — the only source-level alternative, external linkage, would emit a public `??__E…` initializer and *break* the exact object match against the target's `_$E` names). Nothing to close by source. |
| `_$E166` | **CLOSED** in the object bar (8/8 unmasked); same linked-bar status. |
| `?RenameCallback@@YAXPBD@Z` | wall STANDS (302/307; the 5 SIB bytes; rounds 1–20 saturation, semantics CLEARED r20) — not re-attempted per the documented-wall rule |
| `?OnSysCommand@CDeConsoleDlg@@IAEXIJ@Z` | wall STANDS (1,006/1,133; shift-loop SIB + copy-loop association + post-loop order; semantics CLEARED r20) — not re-attempted per the documented-wall rule |

### 4. The three numbers (unchanged — nothing accepted, nothing rejected)

- OBJECT TOTAL: 7,180 / 7,312 unmasked bytes equal (unchanged);
- EXACT-MEMBER COUNT: **53 / 55** (unchanged);
- the wrappers' own windows: `_$E168` first difference **none** (16/16), `_$E166` first
  difference **none** (8/8); built_stripped = target_stripped = 32 B and 16 B;
  no member length changed.

### 5. Module completion status — FINAL

**53/55 exact outside relocation sites**, with the two residuals being the long-documented
encoding-only walls in `?RenameCallback` and `?OnSysCommand` (not CRT-origin, not
wrappers). 55/55 is not reachable by any source spelling found across rounds 1–21; the
round-21 premise (wrappers = the open members) is disproven by the evidence above.

### 6. Bookkeeping

- No source edit occurred: no snapshot/revert cycle was needed; the only compiles were the
  drift check's own (throwaway tags `dcdl-wall-probe0`, `dcdl-wall-final1`, `dcdl-wall-final2`).
- Drift check: **OK** at round start, **OK** twice at round end.
- Canonical artifacts re-verified by digest against the evidence identity:
  `build-a/DeConsoleDlg.obj` `95e4b57b…`, `build-b/DeConsoleDlg.obj` `b957e6f6…` — unchanged,
  so the stored evidence (`dcdl-{a,b}.json`, tool 1, pad 16, target sha `63346490…` verified
  on read) is current and was NOT regenerated (nothing accepted).
- Target binary re-verified on read: SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.

