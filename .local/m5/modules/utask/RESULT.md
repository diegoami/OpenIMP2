# UTask.obj module result (private)

Complete: all 41 map-named code members (all 41 listed function entries; the four
`??_E`/`??_G` alias pairs share four entries, leaving 41 unique addresses) match the pinned
image outside relocation sites in the object (2,666/2,666 unmasked bytes equal; 340
relocation bytes), all 13 map data objects are accounted for and match outside their
link-dependent pointer fields (class records 12/12 unmasked bytes each, strings and
`gTaskName` raw exact, four vtables 100% relocation-marked pointer dwords), the local
`kShipWeights` constant pool matches the target bytes at `0x712458`, no initializers or
static wrappers belong to the unit, and the two clean builds agree apart from
COFF/PE/map timestamps.

## File inventory

- `.local/m5/modules/utask/src/decls.h` — private declarations: `TObject`, `TStream`
  (Read slot 15/0x3c, Write slot 30/0x78), the external `TList`/`TListImpl` base used by
  `TTaskList` (31 base virtual slots; `TListImpl` at +4 with a 0x1c-byte member), the task
  hierarchy `TTask` (8 bytes), `TCityTask` (0x14 bytes), `TShipBuildingTask` (0x18 bytes),
  `TTaskList` (0x20 bytes), and stand-in shapes for the city helpers (`TCity`,
  `TCityType`, `TCityProd`, `TCitySub`, `TCityExtra`, `TCityCounts`, `TTaskField`)
- `.local/m5/modules/utask/src/UTask.cpp` — candidate definitions in target code order,
  including `char gTaskName[55][30]` (46 named entries, remainder zero) and
  `static const short kShipWeights[4] = { 1, 4, 6, 8 }`
- `.local/m5/modules/utask/src/host.cpp` — generated external link definitions (framework
  base virtuals, class records, city/TList/TStream helper stubs, `main`); no candidate code
- `.local/m5/modules/utask/compile.sh`, `build.sh` — isolated `D:\utk\` staging
  (`/mnt/c/Temp/openimp2/src-d/utk/`), `D:\utk\tmp` temp, tags `utk-a` / `utk-b`, flags
  `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard `nafxcw.lib winmm.lib user32.lib`
  link line
- `.local/m5/modules/utask/members.py`, `members.json` — 54 rows: 41 code functions + 13
  data objects (no initializer rows)
- `.local/m5/modules/utask/build-a/`, `build-b/` — copied build output directories

Evidence (`.local/evidence/modules/`):
- `utask-a.json`, `utask-a-public.json`, `utask-b.json`, `utask-b-public.json`
- `reports-utask-a/` (54 linked reports), `reports-utask-b/` (54 linked reports)
- `input_audit_utask_private.json`, `input_audit_utask_public.json`

## Placement and reconstructed source shapes

- `units.py UTask.obj` (verified): map-to-image code shift `0xf280`, support 45/45 on
  listed entries; image `0x62a3c0..0x62b4f3` (4,403 bytes), 41 listed entries, bodies
  3,006 bytes; 45 map code rows (33 public + 12 COMDAT; four `??_E`/`??_G` alias pairs
  reduce them to 41 unique addresses) and 13 map data symbols. No initializers, static
  destructor wrappers, or unlisted map functions belong to the unit. The object also
  emits the usual MFC-header CObject/TObject COMDAT stubs (`AssertValid`, `Dump`,
  `Serialize`, `??3CObject`, `??_GCObject`, `??_GTObject`, `??1TObject`, `??7CObject`,
  `??7TObject`), the same pattern as earlier modules; they are not map symbols of this
  unit.
- Data shifts (map -> image): rdata `+0xf1f8` for the four runtime-class records and four
  vtables; data/strings `+0x10348` for the four class-name literals and `gTaskName`.
  Target addresses are in the member table below. The local `kShipWeights` constant pool
  (eight bytes `01 00 04 00 06 00 08 00`) matches target `0x712458..0x71245f`.
- Hierarchy and layouts: `TTask : public TObject` adds `short field4_` (+4), `short
  field6_` (+6), and `virtual char Execute(TTaskList*)` slot 10 (vtable 11 slots/44 B);
  `TCityTask : public TTask` adds `TCity *city_` (+8), `short fieldC_` (+0xc), `short
  fieldE_` (+0xe), `char field10_` (+0x10), and virtuals in slot order IncompleteTraining
  (11), IncompleteMaterials (12), IncompleteCapacity (13), IncompleteLandUnit (14),
  IncompleteGoods (15) (vtable 16 slots/64 B); `TShipBuildingTask : public TCityTask` adds
  `short field14_` (+0x14), `short field16_` (+0x16), overrides WriteTo/ReadFrom/Execute
  (same 16-slot vtable). `TTaskList : public TList` adds `virtual char
  ContainsTask(short)` at slot 31 (vtable 32 slots/128 B); `TList` has 31 virtuals
  (TObject's 10 plus 21 external list virtuals: InsertLast slot 12, GetSize slot 18, At
  slot 19, AtDelete slot 20), and an inline constructor constructing `TListImpl` with 10
  at +4. All class records carry schema `0xffff`; bases are `TObject` for TTask,
  `TTask` for TCityTask, `TCityTask` for TShipBuildingTask, and external `TList` for
  TTaskList. `gTaskName` is `char[55][30]` (`?gTaskName@@3PAY0BO@DA`, 1650 bytes): 46
  populated task/unit/profession/building names followed by zero rows; it matches target
  bytes `0x750f80..0x7515f2`.
- Repeated task construction is written through `new TCityTask` followed by the
  inlined/out-of-line `ICityTask(id, city_, count)` helper. `IncompleteTraining` caches
  `field10_` in `short kind`, computes the doubled/multiplied count with a ternary
  `(field4_ == 11) ? fieldC_ : (short)(fieldC_ << 1)`, and resolves the `field10_ == 2`
  refresh through a local `TCitySub *sub`. `IncompleteCapacity`/`IncompleteLandUnit`
  subtract `fieldC_` in place (`short a = GetStock(...); short b = ...; a -= fieldC_; b
  -= fieldC_;`) and spill the `short made` flag; `IncompleteGoods` and the capacity/land
  unit branches add repeated tasks via the virtual list insertion (inlined `AddTask`).
  `TCityTask::Execute` uses a 48-short requirements buffer and a `short` loop index; its
  task-type dispatch matches the target's range tests (including the redundant
  `id >= 15 && id <= 15 || id == 15` shape and the `int` assignment sign-extension for
  the training range), and the overload branch adds `fieldC_` and `field8_` into a short
  temporary before `SetAmount`. `TShipBuildingTask::Execute` starts with the dead
  `short total` weighted-count loop over the nested city counts/`kShipWeights`, zeroes a
  28-short requirements buffer with `memset`, drains city stock through a local `TCity
  *c` update and `c->Refresh()`, and creates follow-up city tasks via inlined
  `ICityTask` after checking the shared `field16_`/`fieldE_` return paths.
  `TTaskList::AddTask` is the virtual `InsertLast` forwarder, `ExecuteAll` walks the
  1-based list with `GetSize`/`At`/`AtDelete` and calls `task->Execute(this)` and
  `task->Free()`, and `ContainsTask` scans with a `short` index and returns 1 on a
  `field4_` match.

## Member table (54 rows: 41 code + 13 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `?CreateObject@TTask@@SGPAVCObject@@XZ` | 0x0062a3c0 | 24 | code | 2 | 004014f0 | exact outside relocations; linked raw differs |
| 2 | `?GetRuntimeClass@TTask@@UBEPAUCRuntimeClass@@XZ` | 0x0062a3f0 | 6 | code | 1 | 00401560 | exact outside relocations; linked raw differs |
| 3 | `??0TTask@@QAE@XZ` | 0x0062a410 | 9 | code | 1 | 00401580 | exact outside relocations; linked raw differs |
| 4 | `??_GTTask@@UAEPAXI@Z` | 0x0062a430 | 30 | code | 2 | 004015a0 | exact outside relocations; linked raw differs |
| 5 | `??1TTask@@UAE@XZ` | 0x0062a460 | 7 | code | 1 | 004015d0 | exact outside relocations; linked raw differs |
| 6 | `?ITask@TTask@@QAEXF@Z` | 0x0062a480 | 18 | code | 0 | 00401640 | exact |
| 7 | `?Execute@TTask@@UAEDPAVTTaskList@@@Z` | 0x0062a4b0 | 15 | code | 0 | 00401670 | exact |
| 8 | `?WriteTo@TTask@@UAEXPAVTStream@@@Z` | 0x0062a4d0 | 45 | code | 1 | 00401690 | exact outside relocations; linked raw differs |
| 9 | `?ReadFrom@TTask@@UAEXPAVTStream@@@Z` | 0x0062a510 | 45 | code | 1 | 004016d0 | exact outside relocations; linked raw differs |
| 10 | `?CreateObject@TCityTask@@SGPAVCObject@@XZ` | 0x0062a550 | 24 | code | 2 | 00401710 | exact outside relocations; linked raw differs |
| 11 | `?GetRuntimeClass@TCityTask@@UBEPAUCRuntimeClass@@XZ` | 0x0062a580 | 6 | code | 1 | 00401740 | exact outside relocations; linked raw differs |
| 12 | `??0TCityTask@@QAE@XZ` | 0x0062a5a0 | 9 | code | 1 | 00401760 | exact outside relocations; linked raw differs |
| 13 | `??_GTCityTask@@UAEPAXI@Z` | 0x0062a5c0 | 30 | code | 2 | 00401780 | exact outside relocations; linked raw differs |
| 14 | `??1TCityTask@@UAE@XZ` | 0x0062a5f0 | 7 | code | 1 | 004017b0 | exact outside relocations; linked raw differs |
| 15 | `?ICityTask@TCityTask@@QAEXFPAVTCity@@F@Z` | 0x0062a610 | 56 | code | 0 | 004017d0 | exact |
| 16 | `?Execute@TCityTask@@UAEDPAVTTaskList@@@Z` | 0x0062a660 | 383 | code | 5 | 00401820 | exact outside relocations; linked raw differs |
| 17 | `?IncompleteTraining@TCityTask@@UAEXPAVTTaskList@@@Z` | 0x0062a840 | 155 | code | 3 | 00401a00 | exact outside relocations; linked raw differs |
| 18 | `?IncompleteCapacity@TCityTask@@UAEXPAVTTaskList@@@Z` | 0x0062a910 | 294 | code | 7 | 00401ad0 | exact outside relocations; linked raw differs |
| 19 | `?IncompleteLandUnit@TCityTask@@UAEXPAVTTaskList@@@Z` | 0x0062aa90 | 276 | code | 7 | 00401c50 | exact outside relocations; linked raw differs |
| 20 | `?IncompleteMaterials@TCityTask@@UAEXXZ` | 0x0062ac00 | 103 | code | 1 | 00401dc0 | exact outside relocations; linked raw differs |
| 21 | `?IncompleteGoods@TCityTask@@UAEXPAVTTaskList@@@Z` | 0x0062ac90 | 125 | code | 3 | 00401e50 | exact outside relocations; linked raw differs |
| 22 | `?WriteTo@TCityTask@@UAEXPAVTStream@@@Z` | 0x0062ad30 | 86 | code | 1 | 00401ef0 | exact outside relocations; linked raw differs |
| 23 | `?ReadFrom@TCityTask@@UAEXPAVTStream@@@Z` | 0x0062adb0 | 71 | code | 1 | 00401f70 | exact outside relocations; linked raw differs |
| 24 | `?CreateObject@TShipBuildingTask@@SGPAVCObject@@XZ` | 0x0062ae20 | 24 | code | 2 | 00401fe0 | exact outside relocations; linked raw differs |
| 25 | `?GetRuntimeClass@TShipBuildingTask@@UBEPAUCRuntimeClass@@XZ` | 0x0062ae50 | 6 | code | 1 | 00402010 | exact outside relocations; linked raw differs |
| 26 | `??0TShipBuildingTask@@QAE@XZ` | 0x0062ae70 | 9 | code | 1 | 00402030 | exact outside relocations; linked raw differs |
| 27 | `??_GTShipBuildingTask@@UAEPAXI@Z` | 0x0062ae90 | 30 | code | 2 | 00402050 | exact outside relocations; linked raw differs |
| 28 | `??1TShipBuildingTask@@UAE@XZ` | 0x0062aec0 | 7 | code | 1 | 00402080 | exact outside relocations; linked raw differs |
| 29 | `?IShipBuildingTask@TShipBuildingTask@@QAEXFPAVTCity@@F@Z` | 0x0062aee0 | 74 | code | 0 | 004020a0 | exact |
| 30 | `?Execute@TShipBuildingTask@@UAEDPAVTTaskList@@@Z` | 0x0062af50 | 376 | code | 8 | 00402110 | exact outside relocations; linked raw differs |
| 31 | `?WriteTo@TShipBuildingTask@@UAEXPAVTStream@@@Z` | 0x0062b130 | 112 | code | 1 | 004022f0 | exact outside relocations; linked raw differs |
| 32 | `?ReadFrom@TShipBuildingTask@@UAEXPAVTStream@@@Z` | 0x0062b1c0 | 97 | code | 1 | 00402380 | exact outside relocations; linked raw differs |
| 33 | `?CreateObject@TTaskList@@SGPAVCObject@@XZ` | 0x0062b250 | 94 | code | 8 | 00402410 | exact outside relocations; linked raw differs |
| 34 | `?GetRuntimeClass@TTaskList@@UBEPAUCRuntimeClass@@XZ` | 0x0062b2d0 | 6 | code | 1 | 00402500 | exact outside relocations; linked raw differs |
| 35 | `??0TTaskList@@QAE@XZ` | 0x0062b2f0 | 77 | code | 7 | 00402520 | exact outside relocations; linked raw differs |
| 36 | `??_GTTaskList@@UAEPAXI@Z` | 0x0062b360 | 30 | code | 2 | 00402590 | exact outside relocations; linked raw differs |
| 37 | `??1TTaskList@@UAE@XZ` | 0x0062b390 | 62 | code | 6 | 004025c0 | exact outside relocations; linked raw differs |
| 38 | `?ITaskList@TTaskList@@QAEXXZ` | 0x0062b3e0 | 1 | code | 0 | 00402610 | exact |
| 39 | `?AddTask@TTaskList@@QAEXPAVTTask@@@Z` | 0x0062b400 | 13 | code | 0 | 00402630 | exact |
| 40 | `?ExecuteAll@TTaskList@@QAEXXZ` | 0x0062b420 | 81 | code | 0 | 00402650 | exact |
| 41 | `?ContainsTask@TTaskList@@UAEDF@Z` | 0x0062b4a0 | 83 | code | 0 | 004026d0 | exact |
| 42 | `?classTTask@TTask@@2UCRuntimeClass@@B` | 0x00712500 | 24 | data | — | 0043c000 | exact outside relocations (12/12 unmasked) |
| 43 | `?classTCityTask@TCityTask@@2UCRuntimeClass@@B` | 0x00712518 | 24 | data | — | 0043c018 | exact outside relocations (12/12 unmasked) |
| 44 | `?classTShipBuildingTask@TShipBuildingTask@@2UCRuntimeClass@@B` | 0x00712530 | 24 | data | — | 0043c030 | exact outside relocations (12/12 unmasked) |
| 45 | `?classTTaskList@TTaskList@@2UCRuntimeClass@@B` | 0x00712548 | 24 | data | — | 0043c050 | exact outside relocations (12/12 unmasked) |
| 46 | `??_7TTask@@6B@` | 0x007125b8 | 44 | data | — | 0043c080 | all pointer-masked (44 reloc bytes) |
| 47 | `??_7TCityTask@@6B@` | 0x007125f0 | 64 | data | — | 0043c0b8 | all pointer-masked (64 reloc bytes) |
| 48 | `??_7TShipBuildingTask@@6B@` | 0x00712640 | 64 | data | — | 0043c108 | all pointer-masked (64 reloc bytes) |
| 49 | `??_7TTaskList@@6B@` | 0x00712690 | 128 | data | — | 0043c158 | all pointer-masked (128 reloc bytes) |
| 50 | `??_C@_09KPGO@TTaskList?$AA@` | 0x00750f44 | 10 | data | — | 00446fa0 | raw exact |
| 51 | `??_C@_0BC@DCDF@TShipBuildingTask?$AA@` | 0x00750f50 | 18 | data | — | 00446fac | raw exact |
| 52 | `??_C@_09EMLF@TCityTask?$AA@` | 0x00750f68 | 10 | data | — | 00446fc4 | raw exact |
| 53 | `??_C@_05PIJB@TTask?$AA@` | 0x00750f74 | 6 | data | — | 00446fd0 | raw exact |
| 54 | `?gTaskName@@3PAY0BO@DA` | 0x00750f80 | 1650 | data | — | 00446fd8 | raw exact |

Object comparison: 41/41 exact outside relocation masks, 2,666/2,666 unmasked bytes
equal, 340 relocation bytes; raw exact 8 (`ITask@TTask` 18 B, `Execute@TTask` 15 B,
`ICityTask@TCityTask` 56 B, `IShipBuildingTask@TShipBuildingTask` 74 B,
`ITaskList@TTaskList` 1 B, `AddTask@TTaskList` 13 B, `ExecuteAll@TTaskList` 81 B,
`ContainsTask@TTaskList` 83 B). Linked comparison: 8/41 raw exact at the same eight
functions (341 bytes; 416 padded bytes at pad 16); the other 33 linked functions contain
link-dependent addresses/calls in the host link and are not raw exact. Gaps: 7/7 compared
gaps exact (144 bytes), 0 layout differences. Data: 13/13 accounted for; 1,742/1,742
unmasked bytes equal; 5 raw exact (four strings and `gTaskName`); 9 exact outside
relocation masks (four class records each 12/12 unmasked bytes with 12 pointer bytes
masked, plus four strings and `gTaskName`); the four vtables are all relocation-marked
pointer dwords (44, 64, 64 and 128 bytes; 0 unmasked bytes) and the tool reports
`exact_outside_masks: false` for them by the same rule as earlier modules' vtables, while
all their pointer fields are covered by the target relocation masks.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest:
  `c70309717d3cb112eda239d332a0f0f910950c0dd51e406110ff858966b5746d`
- Object (functions): 41 functions, compared 41/41, missing 0, exact outside relocations
  41/41, raw exact 8, bytes compared 2,666, equal 2,666, relocation bytes 340.
- Linked (functions): compared 41/41, missing 0, exact 8/41, exact bytes 341, exact with
  padding 8/41 (416 padded bytes); exact members as listed above.
- Gaps: compared 7/7, exact 7/7, exact bytes 144, layout differences 0.
- Data: 13 objects, missing 0, bytes compared 1,742, equal 1,742, raw exact 5, exact
  outside relocations 9, relocation bytes 348; class records at `0x43c000/0x43c018/0x43c030/0x43c050`,
  vtables at `0x43c080/0x43c0b8/0x43c108/0x43c158`, strings at `0x446fa0/0x446fac/0x446fc4/0x446fd0`,
  `gTaskName` at `0x446fd8`.
- Linked member addresses (both builds): `CreateObject/TTask` 0x4014f0,
  `GetRuntimeClass/TTask` 0x401560, ctor/TTask 0x401580, `??_G/TTask` 0x4015a0,
  dtor/TTask 0x4015d0, `ITask` 0x401640, `Execute/TTask` 0x401670,
  `WriteTo/TTask` 0x401690, `ReadFrom/TTask` 0x4016d0, `CreateObject/TCityTask`
  0x401710, `GetRuntimeClass/TCityTask` 0x401740, ctor/TCityTask 0x401760,
  `??_G/TCityTask` 0x401780, dtor/TCityTask 0x4017b0, `ICityTask` 0x4017d0,
  `Execute/TCityTask` 0x401820, `IncompleteTraining` 0x401a00,
  `IncompleteCapacity` 0x401ad0, `IncompleteLandUnit` 0x401c50,
  `IncompleteMaterials` 0x401dc0, `IncompleteGoods` 0x401e50,
  `WriteTo/TCityTask` 0x401ef0, `ReadFrom/TCityTask` 0x401f70,
  `CreateObject/TShipBuildingTask` 0x401fe0, `GetRuntimeClass/TShipBuildingTask`
  0x402010, ctor/TShipBuildingTask 0x402030, `??_G/TShipBuildingTask` 0x402050,
  dtor/TShipBuildingTask 0x402080, `IShipBuildingTask` 0x4020a0,
  `Execute/TShipBuildingTask` 0x402110, `WriteTo/TShipBuildingTask` 0x4022f0,
  `ReadFrom/TShipBuildingTask` 0x402380, `CreateObject/TTaskList` 0x402410,
  `GetRuntimeClass/TTaskList` 0x402500, ctor/TTaskList 0x402520,
  `??_G/TTaskList` 0x402590, dtor/TTaskList 0x4025c0, `ITaskList` 0x402610,
  `AddTask` 0x402630, `ExecuteAll` 0x402650, `ContainsTask` 0x4026d0.

## Two-build comparison

- `build-a/UTask.obj`: 24,389 bytes, SHA-256
  `96c0a2ef9a107da4ba200a04187fb2c0a30ba6d36ed59ffe0191d4fe70269b18`
- `build-b/UTask.obj`: 24,389 bytes, SHA-256
  `4667f154e3ab991e3d842b3882b12a55b8204eb54f175fdd4fd054117c7d859b`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 333,824 bytes, SHA-256
  `e9afc4d7b3b330307731d8b443c180c8213835776cf58424de1caa5c7453837d`
- `build-b/host.exe`: 333,824 bytes, SHA-256
  `7bfb76299317af47cdd44ac325526fa9f6ee9a96b13c302e832e73bfb2591c00`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.obj`: 19,917 bytes, SHA-256
  `ea42e4ad316e27195218d18a52dc991cb3df1f01d928e389ea5bfd049edd634e`;
  `build-b/host.obj` SHA-256
  `82674bdbf8889c127030c32c8c1eea878ae45e7c072027640a88029eaa4a9f25`
  (differs only at byte 4 timestamp)
- `build-a/host.map`: 298,920 bytes, SHA-256
  `4237f5810b390cf64512538b2a02b5ab2866c9112d78c889348f0e7ffbc4570d`;
  `build-b/host.map` SHA-256
  `fe9f53706ffe24cbc61659db7e9581c9806ac8d366c2e80b443fc8074f7d95ac`
  (differs only in map timestamp text bytes 30, 50, 51)
- Builds were run with `/O2 /Ob2` under the required `D:\utk\` staging and
  `D:\utk\tmp` temp directories, separated by 4 seconds.

## Input audit

`input_audit_utask_public.json`: 3 source files, 678 lines (audit count), 0 binary
inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines,
0 sequences found in the reference; 1 placeholder marker line (the generated `host.cpp`
header comment "placeholders, not compared"), 70 empty bodies (external link/class stubs
in `host.cpp` and reviewed inline constructors/destructors in `decls.h`, plus candidate
empty constructors/destructors and `TTaskList::ITaskList`), 10 constant-returning bodies
(generated host stubs), and 19 string literals, all 19 present in the reference (the
length>=8 subset of the `gTaskName` name table). No reference bytes, byte arrays, hex
escapes, or inline assembly are embedded in the candidate sources.

## Exact ledger expectation

```
function 0x0062a3c0 24 ?CreateObject@TTask@@SGPAVCObject@@XZ
function 0x0062a3f0 6 ?GetRuntimeClass@TTask@@UBEPAUCRuntimeClass@@XZ
function 0x0062a410 9 ??0TTask@@QAE@XZ
function 0x0062a430 30 ??_GTTask@@UAEPAXI@Z
function 0x0062a460 7 ??1TTask@@UAE@XZ
function 0x0062a480 18 ?ITask@TTask@@QAEXF@Z
function 0x0062a4b0 15 ?Execute@TTask@@UAEDPAVTTaskList@@@Z
function 0x0062a4d0 45 ?WriteTo@TTask@@UAEXPAVTStream@@@Z
function 0x0062a510 45 ?ReadFrom@TTask@@UAEXPAVTStream@@@Z
function 0x0062a550 24 ?CreateObject@TCityTask@@SGPAVCObject@@XZ
function 0x0062a580 6 ?GetRuntimeClass@TCityTask@@UBEPAUCRuntimeClass@@XZ
function 0x0062a5a0 9 ??0TCityTask@@QAE@XZ
function 0x0062a5c0 30 ??_GTCityTask@@UAEPAXI@Z
function 0x0062a5f0 7 ??1TCityTask@@UAE@XZ
function 0x0062a610 56 ?ICityTask@TCityTask@@QAEXFPAVTCity@@F@Z
function 0x0062a660 383 ?Execute@TCityTask@@UAEDPAVTTaskList@@@Z
function 0x0062a840 155 ?IncompleteTraining@TCityTask@@UAEXPAVTTaskList@@@Z
function 0x0062a910 294 ?IncompleteCapacity@TCityTask@@UAEXPAVTTaskList@@@Z
function 0x0062aa90 276 ?IncompleteLandUnit@TCityTask@@UAEXPAVTTaskList@@@Z
function 0x0062ac00 103 ?IncompleteMaterials@TCityTask@@UAEXXZ
function 0x0062ac90 125 ?IncompleteGoods@TCityTask@@UAEXPAVTTaskList@@@Z
function 0x0062ad30 86 ?WriteTo@TCityTask@@UAEXPAVTStream@@@Z
function 0x0062adb0 71 ?ReadFrom@TCityTask@@UAEXPAVTStream@@@Z
function 0x0062ae20 24 ?CreateObject@TShipBuildingTask@@SGPAVCObject@@XZ
function 0x0062ae50 6 ?GetRuntimeClass@TShipBuildingTask@@UBEPAUCRuntimeClass@@XZ
function 0x0062ae70 9 ??0TShipBuildingTask@@QAE@XZ
function 0x0062ae90 30 ??_GTShipBuildingTask@@UAEPAXI@Z
function 0x0062aec0 7 ??1TShipBuildingTask@@UAE@XZ
function 0x0062aee0 74 ?IShipBuildingTask@TShipBuildingTask@@QAEXFPAVTCity@@F@Z
function 0x0062af50 376 ?Execute@TShipBuildingTask@@UAEDPAVTTaskList@@@Z
function 0x0062b130 112 ?WriteTo@TShipBuildingTask@@UAEXPAVTStream@@@Z
function 0x0062b1c0 97 ?ReadFrom@TShipBuildingTask@@UAEXPAVTStream@@@Z
function 0x0062b250 94 ?CreateObject@TTaskList@@SGPAVCObject@@XZ
function 0x0062b2d0 6 ?GetRuntimeClass@TTaskList@@UBEPAUCRuntimeClass@@XZ
function 0x0062b2f0 77 ??0TTaskList@@QAE@XZ
function 0x0062b360 30 ??_GTTaskList@@UAEPAXI@Z
function 0x0062b390 62 ??1TTaskList@@UAE@XZ
function 0x0062b3e0 1 ?ITaskList@TTaskList@@QAEXXZ
function 0x0062b400 13 ?AddTask@TTaskList@@QAEXPAVTTask@@@Z
function 0x0062b420 81 ?ExecuteAll@TTaskList@@QAEXXZ
function 0x0062b4a0 83 ?ContainsTask@TTaskList@@UAEDF@Z
data 0x00712500 24 ?classTTask@TTask@@2UCRuntimeClass@@B
data 0x00712518 24 ?classTCityTask@TCityTask@@2UCRuntimeClass@@B
data 0x00712530 24 ?classTShipBuildingTask@TShipBuildingTask@@2UCRuntimeClass@@B
data 0x00712548 24 ?classTTaskList@TTaskList@@2UCRuntimeClass@@B
data 0x007125b8 44 ??_7TTask@@6B@
data 0x007125f0 64 ??_7TCityTask@@6B@
data 0x00712640 64 ??_7TShipBuildingTask@@6B@
data 0x00712690 128 ??_7TTaskList@@6B@
data 0x00750f44 10 ??_C@_09KPGO@TTaskList?$AA@
data 0x00750f50 18 ??_C@_0BC@DCDF@TShipBuildingTask?$AA@
data 0x00750f68 10 ??_C@_09EMLF@TCityTask?$AA@
data 0x00750f74 6 ??_C@_05PIJB@TTask?$AA@
data 0x00750f80 1650 ?gTaskName@@3PAY0BO@DA
```

No missing rows and no unresolved reconstruction mismatch: all 41 code rows match outside
relocations in the object, all 13 data rows are equal outside relocation masks (with the
four vtables fully pointer-masked as expected), and the only residuals are the expected
host-link-dependent pointer/call differences in the 33 non-raw-exact linked functions and
the vtable rows that have 0 unmasked bytes under the tool's mask rule.
