# UAmbit.obj module result (private)

Status: **complete**. All 52 code members (18 compiler static-initializer helpers plus 34 named functions, including the unlisted `TAmbitApplication::DismissAllWindows` virtual at `0x4b6e10`) match the pinned image outside relocation sites in the object: 52/52 `exact_outside_relocations`, 3,037/3,037 unmasked bytes equal, 1,176 relocation bytes. All 11 file-backed data rows are accounted for and equal outside relocation masks (142/142 unmasked bytes; six strings/global rows raw exact, three runtime-class records match outside relocations, and the two vtables are fully relocation-marked pointer arrays). No unresolved reconstruction mismatches remain.

## File inventory

Module tree (`.local/m5/modules/uambit/`):
- `src/decls.h` — private declarations reconstructed from map names, mangled signatures and the pinned image: the game file-scope `GPoint`/`GRect`/`GFlag`/`GPeriod`/`GTicks`/`GZero` objects, `TObject`/`TStream`/`TFileStream`/`TFile`, the event/command/application/document/view/window hierarchy (`TAmbitApplication`, `TAmbitFileBasedDocument`), `CStr255`, manager stand-ins and global objects
- `src/UAmbit.cpp` — candidate definitions in target code order: the 13 leading file-scope initializers, console helpers, `TNewGameCommand`, `TAmbitApplication` methods (including `DismissAllWindows`), `TAmbitFileBasedDocument` methods (`DoRead`, `DoWrite`, `ModalMessage`, `CStr255` constructors, `GetIndString`, `SaveDocument`), and the five trailing file-scope initializers
- `src/host.cpp` — host link definitions for external base classes, managers, class records and globals, plus `main`; no candidate code
- `compile.sh`, `build.sh` — isolated `D:\uamb\` staging (`/mnt/c/Temp/openimp2/src-d/uamb/`), `D:\uamb\tmp` temp, tags `uamb-a` / `uamb-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard `nafxcw.lib winmm.lib user32.lib` link line
- `members.py`, `members.json` — 63 rows: 18 initializer + 34 named function + 11 data
- `build-a/`, `build-b/` — copied build output directories (`UAmbit.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs)

Evidence (`.local/evidence/modules/`):
- `uamb-a.json`, `uamb-a-public.json`, `uamb-b.json`, `uamb-b-public.json`
- `reports-uamb-a/` (63 linked reports), `reports-uamb-b/` (63 linked reports)
- `input_audit_uamb_private.json`, `input_audit_uamb_public.json`

## Placement and reconstructed source shapes

- Actual `UAmbit.obj` code starts immediately after `SplitDialog` (`0x4b61e0/62d0/6390`, initializers `0x6110..61b0`) with the 13 leading initializers at `0x4b63d0..0x4b65e0`; the listed body begins at `?InstallConsole@@YAFF@Z` (`0x4b6600`). The five trailing initializers at `0x4b7a30/7a50/7a70/7aa0/7ad0` belong to this unit after `SaveDocument` and before the `CStr255`/`GetIndString` helpers at `0x4b7b00/7b30`.
- Hierarchy/layouts: `TAmbitApplication : TApplication : TCommandHandler : TEventHandler : TObject : CObject` (size `0x54`, fields at `+0x48/+0x4c/+0x50`); `TObject` has virtuals `Serialize`, `WriteTo`, `ReadFrom`, `Free`, `Clone`, `ShallowClone` (10 vtable slots). `TAmbitFileBasedDocument` derives `TFileBasedDocument : TDocument`, adding `IAmbitDocument`, `DoMakeViews`, `SaveDocument` for a 15-slot vtable. `TFileStream` size `0x68` with `file_` at `+0x64`; manager stand-ins are padded to target allocation sizes.
- Data rows: three runtime-class records (`?classTNewGameCommand`, `?classTAmbitApplication`, `?classTAmbitFileBasedDocument`), vtables `??_7TNewGameCommand@@6B@` (48 bytes) and `??_7TAmbitFileBasedDocument@@6B@` (60 bytes), the three DYNCREATE class-name strings, the `Bogus Save File` and `D:\Epsilon\Cross\UAmbit.cpp` literals, and `gLoadVersion` (`-1`). The BSS globals `gSimMgr`, `gSearchDesc`, `gAssetMgr`, `gDisplayMgr`, `gFileTitle`, `gMacViewMgr`, `gHelpMgr`, `gViewMgr`, and internal `gLastCursorTime`/`gSavedObject` are defined in the candidate but are not file-backed member rows. Compiler-emitted constants (`IBMA`, save version `0x61`, double constant pool `1/64`, `576.0`, `-1.0`) arise from source and are not rows. The COMDAT `??_7TAmbitApplication@@6B@`/`??_GTAmbitApplication`/`??1TAmbitApplication` emissions are linker COMDAT duplicates, not member rows.
- `DoRead` uses an outer `saved` pointer, a `try` block covering stream creation through the six-player cleanup, explicit `(bool)` normalization in the short-circuit checks, the 0x1950 temporary buffer read/delete pair, `throw "Bogus Save File"` on invalid stream data, and a catch handler with a local `TViewMgr *vm = gViewMgr` pointer; its main body, exception functor and epilogue match the target 1023-byte span (including EH state bytes).
- `DoWrite` writes the header (`IBMA`, version `0x61`, multiplayer field, `gFileTitle`), builds the 0x1950-byte map-filter buffer in the loop (with the inline `(MapEntry *)((char *)gMapMgr->table_ + offset)` expression and `(bool)!` condition), writes the adjusted short value via the inline `Adjust` helper, the `long tmp`/`char c` truncation, player name and manager streams, then frees the stream. The unlisted target virtual at `0x4b6e10` iterates `CWMgrIterator(1)`, skips `gDisplayMgr->field4_`, and dismisses remaining shown/dismissed windows with immediate command `0x636e636c`; it is reconstructed as `TAmbitApplication::DismissAllWindows()`.

## Member table (63 rows: 52 code + 11 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `_$E132` | 0x004b63d0 | 13 | code | 2 | 0x00401be0 | exact outside relocations; linked raw differs |
| 2 | `_$E135` | 0x004b63f0 | 13 | code | 2 | 0x00401c00 | exact outside relocations; linked raw differs |
| 3 | `_$E138` | 0x004b6410 | 23 | code | 4 | 0x00401c20 | exact outside relocations; linked raw differs |
| 4 | `_$E141` | 0x004b6440 | 23 | code | 4 | 0x00401c50 | exact outside relocations; linked raw differs |
| 5 | `_$E144` | 0x004b6470 | 30 | code | 1 | 0x00401c80 | exact outside relocations; linked raw differs |
| 6 | `_$E147` | 0x004b64a0 | 21 | code | 2 | 0x00401cb0 | exact outside relocations; linked raw differs |
| 7 | `_$E150` | 0x004b64d0 | 21 | code | 2 | 0x00401ce0 | exact outside relocations; linked raw differs |
| 8 | `_$E153` | 0x004b6500 | 30 | code | 5 | 0x00401d10 | exact outside relocations; linked raw differs |
| 9 | `_$E156` | 0x004b6530 | 11 | code | 1 | 0x00401d40 | exact outside relocations; linked raw differs |
| 10 | `_$E159` | 0x004b6550 | 21 | code | 2 | 0x00401d60 | exact outside relocations; linked raw differs |
| 11 | `_$E162` | 0x004b6580 | 21 | code | 2 | 0x00401d90 | exact outside relocations; linked raw differs |
| 12 | `_$E165` | 0x004b65b0 | 21 | code | 3 | 0x00401dc0 | exact outside relocations; linked raw differs |
| 13 | `_$E168` | 0x004b65e0 | 16 | code | 2 | 0x00401df0 | exact outside relocations; linked raw differs |
| 14 | `?InstallConsole@@YAFF@Z` | 0x004b6600 | 4 | code | 0 | 0x00401e10 | exact (raw and linked) |
| 15 | `?RemoveConsole@@YAXXZ` | 0x004b6620 | 1 | code | 0 | 0x00401e30 | exact (raw and linked) |
| 16 | `?WriteCharsToConsole@@YAJPADJ@Z` | 0x004b6640 | 5 | code | 0 | 0x00401e50 | exact (raw and linked) |
| 17 | `?ReadCharsFromConsole@@YAJPADJ@Z` | 0x004b6660 | 3 | code | 0 | 0x00401e70 | exact (raw and linked) |
| 18 | `?CreateObject@TNewGameCommand@@SGPAVCObject@@XZ` | 0x004b6680 | 80 | code | 7 | 0x00401e90 | exact outside relocations; linked raw differs |
| 19 | `?DoIt@TNewGameCommand@@UAEXXZ` | 0x004b66f0 | 11 | code | 1 | 0x00402020 | exact outside relocations; linked raw differs |
| 20 | `??_GTNewGameCommand@@UAEPAXI@Z` | 0x004b6710 | 30 | code | 2 | 0x00401f60 | exact outside relocations; linked raw differs |
| 21 | `??1TNewGameCommand@@UAE@XZ` | 0x004b6740 | 7 | code | 1 | 0x00401f90 | exact outside relocations; linked raw differs |
| 22 | `?GetRuntimeClass@TNewGameCommand@@UBEPAUCRuntimeClass@@XZ` | 0x004b6760 | 6 | code | 1 | 0x00402000 | exact outside relocations; linked raw differs |
| 23 | `?CreateObject@TAmbitApplication@@SGPAVCObject@@XZ` | 0x004b6780 | 80 | code | 7 | 0x00402040 | exact outside relocations; linked raw differs |
| 24 | `?GetRuntimeClass@TAmbitApplication@@UBEPAUCRuntimeClass@@XZ` | 0x004b67f0 | 6 | code | 1 | 0x00402100 | exact outside relocations; linked raw differs |
| 25 | `?IAmbitApplication@TAmbitApplication@@QAEXXZ` | 0x004b6810 | 569 | code | 36 | 0x00402120 | exact outside relocations; linked raw differs |
| 26 | `?Free@TAmbitApplication@@UAEXXZ` | 0x004b6ae0 | 174 | code | 16 | 0x004023f0 | exact outside relocations; linked raw differs |
| 27 | `?ReadFrom@TAmbitApplication@@UAEXPAVTStream@@@Z` | 0x004b6bc0 | 65 | code | 2 | 0x004024d0 | exact outside relocations; linked raw differs |
| 28 | `?WriteTo@TAmbitApplication@@UAEXPAVTStream@@@Z` | 0x004b6c30 | 32 | code | 1 | 0x00402540 | exact outside relocations; linked raw differs |
| 29 | `?HandleCursor@TAmbitApplication@@UAEXVCPoint@@PAPAURegion@@@Z` | 0x004b6c60 | 333 | code | 10 | 0x00402570 | exact outside relocations; linked raw differs |
| 30 | `?DismissAllWindows@TAmbitApplication@@UAEXXZ` | 0x004b6e10 | 127 | code | 6 | 0x00402750 | exact outside relocations; linked raw differs |
| 31 | `?DoKeyEvent@TAmbitApplication@@UAEXPAVTToolboxEvent@@@Z` | 0x004b6eb0 | 29 | code | 1 | 0x00402720 | exact outside relocations; linked raw differs |
| 32 | `?CloseAndFreeWindow@TAmbitApplication@@UAEXPAVTWindow@@@Z` | 0x004b6ee0 | 15 | code | 0 | 0x004027f0 | exact (raw and linked) |
| 33 | `?PostNewGameCommand@TAmbitApplication@@QAEXXZ` | 0x004b6f00 | 128 | code | 10 | 0x00402810 | exact outside relocations; linked raw differs |
| 34 | `?CreateObject@TAmbitFileBasedDocument@@SGPAVCObject@@XZ` | 0x004b6fa0 | 24 | code | 2 | 0x004028b0 | exact outside relocations; linked raw differs |
| 35 | `?GetRuntimeClass@TAmbitFileBasedDocument@@UBEPAUCRuntimeClass@@XZ` | 0x004b6fd0 | 6 | code | 1 | 0x004028e0 | exact outside relocations; linked raw differs |
| 36 | `??0TAmbitFileBasedDocument@@QAE@XZ` | 0x004b6ff0 | 9 | code | 1 | 0x00402900 | exact outside relocations; linked raw differs |
| 37 | `??_GTAmbitFileBasedDocument@@UAEPAXI@Z` | 0x004b7010 | 30 | code | 2 | 0x00402920 | exact outside relocations; linked raw differs |
| 38 | `??1TAmbitFileBasedDocument@@UAE@XZ` | 0x004b7040 | 7 | code | 1 | 0x00402950 | exact outside relocations; linked raw differs |
| 39 | `?IAmbitDocument@TAmbitFileBasedDocument@@UAEXPAVTFile@@K@Z` | 0x004b7060 | 3 | code | 0 | 0x00402970 | exact (raw and linked) |
| 40 | `?DoMakeViews@TAmbitFileBasedDocument@@UAEXD@Z` | 0x004b7080 | 3 | code | 0 | 0x00402990 | exact (raw and linked) |
| 41 | `?DoRead@TAmbitFileBasedDocument@@UAEXPAVTFile@@D@Z` | 0x004b70a0 | 1023 | code | 72 | 0x004029b0 | exact outside relocations; linked raw differs |
| 42 | `?ModalMessage@TViewMgr@@QAEXVCStr255@@@Z` | 0x004b75a0 | 123 | code | 9 | 0x004033c0 | exact outside relocations; linked raw differs |
| 43 | `??0CStr255@@QAE@PBD@Z` | 0x004b7640 | 19 | code | 1 | 0x00403360 | exact outside relocations; linked raw differs |
| 44 | `?DoWrite@TAmbitFileBasedDocument@@UAEXPAVTFile@@D@Z` | 0x004b7670 | 717 | code | 46 | 0x00402ed0 | exact outside relocations; linked raw differs |
| 45 | `?SaveDocument@TAmbitFileBasedDocument@@UAEXJ@Z` | 0x004b7a00 | 30 | code | 3 | 0x00403260 | exact outside relocations; linked raw differs |
| 46 | `_$E171` | 0x004b7a30 | 13 | code | 2 | 0x00403360 | exact outside relocations; linked raw differs |
| 47 | `_$E174` | 0x004b7a50 | 13 | code | 2 | 0x00403380 | exact outside relocations; linked raw differs |
| 48 | `_$E177` | 0x004b7a70 | 23 | code | 4 | 0x004033a0 | exact outside relocations; linked raw differs |
| 49 | `_$E180` | 0x004b7aa0 | 23 | code | 4 | 0x004033d0 | exact outside relocations; linked raw differs |
| 50 | `_$E183` | 0x004b7ad0 | 30 | code | 1 | 0x00403400 | exact outside relocations; linked raw differs |
| 51 | `??0CStr255@@QAE@ABV0@@Z` | 0x004b7b00 | 19 | code | 1 | 0x00403390 | exact outside relocations; linked raw differs |
| 52 | `?GetIndString@@YA?AVCStr255@@HH@Z` | 0x004b7b30 | 129 | code | 8 | 0x00403460 | exact outside relocations; linked raw differs |
| 53 | `?classTNewGameCommand@TNewGameCommand@@2UCRuntimeClass@@B` | 0x006f6b78 | 24 | data | — | 0x00440008 | exact outside relocations; linked raw differs |
| 54 | `?classTAmbitApplication@TAmbitApplication@@2UCRuntimeClass@@B` | 0x006f6b90 | 24 | data | — | 0x00440020 | exact outside relocations; linked raw differs |
| 55 | `?classTAmbitFileBasedDocument@TAmbitFileBasedDocument@@2UCRuntimeClass@@B` | 0x006f6ba8 | 24 | data | — | 0x00440038 | exact outside relocations; linked raw differs |
| 56 | `??_7TNewGameCommand@@6B@` | 0x006f6bf0 | 48 | data | — | 0x00440080 | all bytes relocation-masked (0 unmasked) |
| 57 | `??_7TAmbitFileBasedDocument@@6B@` | 0x006f6c30 | 60 | data | — | 0x004401a8 | all bytes relocation-masked (0 unmasked) |
| 58 | `??_C@_0BI@HPDF@TAmbitFileBasedDocument?$AA@` | 0x00747c4c | 24 | data | — | 0x0044aff0 | raw exact |
| 59 | `??_C@_0BC@LFFE@TAmbitApplication?$AA@` | 0x00747c68 | 18 | data | — | 0x0044b00c | raw exact |
| 60 | `??_C@_0BA@ICCN@TNewGameCommand?$AA@` | 0x00747c80 | 16 | data | — | 0x0044b024 | raw exact |
| 61 | `?gLoadVersion@@3JA` | 0x00747c94 | 4 | data | — | 0x0044b038 | raw exact |
| 62 | `??_C@_0BA@PDMN@Bogus?5Save?5File?$AA@` | 0x00747c98 | 16 | data | — | 0x0044b060 | raw exact |
| 63 | `??_C@_0BM@MPFF@D?3?2Epsilon?2Cross?2UAmbit?4cpp?$AA@` | 0x00747cac | 28 | data | — | 0x0044b074 | raw exact |

Object comparison: 52/52 code members exact outside relocation masks, 3,037/3,037 unmasked bytes equal, 1,176 relocation bytes; raw exact 7 (the functions with no relocation sites). Linked comparison: 7/52 raw exact (34 bytes; 7/52 exact with padding, 112 padded bytes); the other 45 contain host-link-dependent addresses/calls and are not raw exact. Gaps: 7/7 compared gaps exact (112 bytes), 0 layout differences. Data: 11/11 accounted for; 142/142 unmasked bytes equal; 6 raw exact rows (three class-name strings, `gLoadVersion`, `Bogus Save File`, `D:\Epsilon\Cross\UAmbit.cpp`); 9 exact outside relocation masks (three runtime-class records at 12/12 unmasked bytes each plus the six raw-exact rows); the two vtables are fully pointer-masked (48 and 60 bytes, 0 unmasked bytes). `missing=0` everywhere.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest (both builds): `6b0a5c8729432f68331e42e61c5472381a79b31342ad3840056a7549e8c23570`
- Object (code): 52 functions, compared 52/52, missing 0, exact outside relocations 52/52, raw exact 7, bytes compared 3,037, equal 3,037, relocation bytes 1,176.
- Linked (code): compared 52/52, missing 0, exact 7/52, exact bytes 34, exact with padding 7/52 (112 padded bytes).
- Gaps: compared 7/7, exact 7/7, exact bytes 112, layout differences 0.
- Data: 11 objects, missing 0, bytes compared 142, equal 142, raw exact 6, exact outside relocations 9, relocation bytes 144; class records at `0x006f6b78/0x006f6b90/0x006f6ba8`, vtables at `0x006f6bf0/0x006f6c30`, strings/global at `0x00747c4c..0x00747cac`.
- Linked member addresses (both builds): see the table above.

## Two-build comparison

- `build-a/UAmbit.obj`: 37,901 bytes, SHA-256 `a112f82673d064276ac7879baa12b07174d5162b5f7ed1dde7f34877ef10e127`
- `build-b/UAmbit.obj`: 37,901 bytes, SHA-256 `078492ddf0e8ddefb61fe6354c3761d0ee3c7734b4a21aaaa8640700d8e68433`
- `build-a/host.exe`: 356,864 bytes, SHA-256 `6976aed3c3c6bcad68a71d30b080fa4db2491fb6954efa91a6f8d79ffba19d3b`
- `build-b/host.exe`: 356,864 bytes, SHA-256 `e7107e5c3ed59201dea7aabff21a8fe1115d2ac0c42fd4df018eb71251d0ae5f`
- `build-a/host.obj`: 71,875 bytes, SHA-256 `68a3fcbdd51b4f155c398e25b549be399c6498cc12c6b49c15755fa2ee926100`
- `build-b/host.obj`: 71,875 bytes, SHA-256 `9820e0eb775785572134b5a3857c0bd70f69b42931749bd493026048c2386b6c`
- `build-a/host.map`: 323,681 bytes, SHA-256 `d0cc8052a83380b8f9972976b5901982e62232c2c5e9b42f651af6feb8264d2a`
- `build-b/host.map`: 323,681 bytes, SHA-256 `809454125b936ce5e236537229e21c13139e619858d7354c3e88cd7bc5dd3d09`

Verify: `cmp` shows `build-a`/`build-b` differ only at the COFF timestamp byte (byte 4) in `UAmbit.obj` and `host.obj`, the PE timestamp byte (byte 184) in `host.exe`, and the two timestamp characters in `host.map` line 2; `host.ilk` (incremental link state, not used in evidence) also differs in timestamp/incremental fields. The evidence member rows and summaries are identical between the two builds.

## Input audit

`input_audit_uamb_public.json`: 3 source files (`src/decls.h`, `src/UAmbit.cpp`, `src/host.cpp`), 1,332 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in the reference; 0 placeholder marker lines; 194 empty bodies (mostly external/host stubs and inline declarations), 28 constant-returning bodies (all host stubs), and 12 string literals, 12 found in the reference. The target binary was used read-only as the comparison oracle only; no inline assembly, `_emit`, numeric byte arrays, or copied reference bytes were used.

## Exact ledger expectation

```
function 0x004b63d0 13 _$E132
function 0x004b63f0 13 _$E135
function 0x004b6410 23 _$E138
function 0x004b6440 23 _$E141
function 0x004b6470 30 _$E144
function 0x004b64a0 21 _$E147
function 0x004b64d0 21 _$E150
function 0x004b6500 30 _$E153
function 0x004b6530 11 _$E156
function 0x004b6550 21 _$E159
function 0x004b6580 21 _$E162
function 0x004b65b0 21 _$E165
function 0x004b65e0 16 _$E168
function 0x004b6600 4 ?InstallConsole@@YAFF@Z
function 0x004b6620 1 ?RemoveConsole@@YAXXZ
function 0x004b6640 5 ?WriteCharsToConsole@@YAJPADJ@Z
function 0x004b6660 3 ?ReadCharsFromConsole@@YAJPADJ@Z
function 0x004b6680 80 ?CreateObject@TNewGameCommand@@SGPAVCObject@@XZ
function 0x004b66f0 11 ?DoIt@TNewGameCommand@@UAEXXZ
function 0x004b6710 30 ??_GTNewGameCommand@@UAEPAXI@Z
function 0x004b6740 7 ??1TNewGameCommand@@UAE@XZ
function 0x004b6760 6 ?GetRuntimeClass@TNewGameCommand@@UBEPAUCRuntimeClass@@XZ
function 0x004b6780 80 ?CreateObject@TAmbitApplication@@SGPAVCObject@@XZ
function 0x004b67f0 6 ?GetRuntimeClass@TAmbitApplication@@UBEPAUCRuntimeClass@@XZ
function 0x004b6810 569 ?IAmbitApplication@TAmbitApplication@@QAEXXZ
function 0x004b6ae0 174 ?Free@TAmbitApplication@@UAEXXZ
function 0x004b6bc0 65 ?ReadFrom@TAmbitApplication@@UAEXPAVTStream@@@Z
function 0x004b6c30 32 ?WriteTo@TAmbitApplication@@UAEXPAVTStream@@@Z
function 0x004b6c60 333 ?HandleCursor@TAmbitApplication@@UAEXVCPoint@@PAPAURegion@@@Z
function 0x004b6e10 127 ?DismissAllWindows@TAmbitApplication@@UAEXXZ
function 0x004b6eb0 29 ?DoKeyEvent@TAmbitApplication@@UAEXPAVTToolboxEvent@@@Z
function 0x004b6ee0 15 ?CloseAndFreeWindow@TAmbitApplication@@UAEXPAVTWindow@@@Z
function 0x004b6f00 128 ?PostNewGameCommand@TAmbitApplication@@QAEXXZ
function 0x004b6fa0 24 ?CreateObject@TAmbitFileBasedDocument@@SGPAVCObject@@XZ
function 0x004b6fd0 6 ?GetRuntimeClass@TAmbitFileBasedDocument@@UBEPAUCRuntimeClass@@XZ
function 0x004b6ff0 9 ??0TAmbitFileBasedDocument@@QAE@XZ
function 0x004b7010 30 ??_GTAmbitFileBasedDocument@@UAEPAXI@Z
function 0x004b7040 7 ??1TAmbitFileBasedDocument@@UAE@XZ
function 0x004b7060 3 ?IAmbitDocument@TAmbitFileBasedDocument@@UAEXPAVTFile@@K@Z
function 0x004b7080 3 ?DoMakeViews@TAmbitFileBasedDocument@@UAEXD@Z
function 0x004b70a0 1023 ?DoRead@TAmbitFileBasedDocument@@UAEXPAVTFile@@D@Z
function 0x004b75a0 123 ?ModalMessage@TViewMgr@@QAEXVCStr255@@@Z
function 0x004b7640 19 ??0CStr255@@QAE@PBD@Z
function 0x004b7670 717 ?DoWrite@TAmbitFileBasedDocument@@UAEXPAVTFile@@D@Z
function 0x004b7a00 30 ?SaveDocument@TAmbitFileBasedDocument@@UAEXJ@Z
function 0x004b7a30 13 _$E171
function 0x004b7a50 13 _$E174
function 0x004b7a70 23 _$E177
function 0x004b7aa0 23 _$E180
function 0x004b7ad0 30 _$E183
function 0x004b7b00 19 ??0CStr255@@QAE@ABV0@@Z
function 0x004b7b30 129 ?GetIndString@@YA?AVCStr255@@HH@Z
data 0x006f6b78 24 ?classTNewGameCommand@TNewGameCommand@@2UCRuntimeClass@@B
data 0x006f6b90 24 ?classTAmbitApplication@TAmbitApplication@@2UCRuntimeClass@@B
data 0x006f6ba8 24 ?classTAmbitFileBasedDocument@TAmbitFileBasedDocument@@2UCRuntimeClass@@B
data 0x006f6bf0 48 ??_7TNewGameCommand@@6B@
data 0x006f6c30 60 ??_7TAmbitFileBasedDocument@@6B@
data 0x00747c4c 24 ??_C@_0BI@HPDF@TAmbitFileBasedDocument?$AA@
data 0x00747c68 18 ??_C@_0BC@LFFE@TAmbitApplication?$AA@
data 0x00747c80 16 ??_C@_0BA@ICCN@TNewGameCommand?$AA@
data 0x00747c94 4 ?gLoadVersion@@3JA
data 0x00747c98 16 ??_C@_0BA@PDMN@Bogus?5Save?5File?$AA@
data 0x00747cac 28 ??_C@_0BM@MPFF@D?3?2Epsilon?2Cross?2UAmbit?4cpp?$AA@
```

No missing rows and no unresolved reconstruction mismatch: all 52 code rows match outside relocations in the object, all 11 data rows are accounted for and equal outside relocation masks (with the two vtables fully pointer-masked as expected), and the only residuals are the expected host-link-dependent pointer/call differences in the 45 non-raw-exact linked functions and the vtable rows that have 0 unmasked bytes under the tool's mask rule.
