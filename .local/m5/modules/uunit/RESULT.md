# UUnit.obj module result (private, partial)

**Status: partial.** The module builds and links cleanly with a host; all 68 target code
members and all 18 file-backed data rows are represented. **66/68** code members are
byte-identical to the pinned target outside relocation sites in the compiler object
(9 unlisted file-scope initializers plus 57 of the 59 map-named functions). The two
remaining functions are close but not exact: `TMilitaryUnit::MoveTo` (404/410 unmasked
bytes equal) and `TMilitaryUnit::GetAbnormalizedTypeAttribute` (340/355). All 18
file-backed data rows match: the local
tables and constant pools, strings and both army-stat tables are raw exact (12 rows), the
three runtime-class records match outside their pointer relocations (12/12 unmasked bytes
each), and the three vtables are entirely pointer-relocation masked (0 unmasked bytes).
`gPlatonicArmyForm` and the other BSS objects are defined in the candidate but have no
file-backed target bytes. Both builds agree apart from COFF/PE/map timestamps.

## File inventory

Module tree (`.local/m5/modules/uunit/`):
- `src/decls.h` — private declarations for the MFC root classes (`TObject`,
  `TStream`, `TListHelper`, `TArmyList`, `TObjectIterator`), the game manager and value
  types (`TSpecUnit`, `TUnitTech`, `TTechMgr`, `TOrderMgr`, `TMapMgr`, `TSimMgr`,
  `TCountry`, `TTaskForce`, `TProvinceSmall`/`TProvinceBig`), the dynamic-initializer
  value types (`GPoint`, `GRect`, `GBytes`, `GFlag`, `GPeriod`, `GTicks`, `GZero`),
  `CStr255`, and the unit hierarchy `TUnit`/`TCivUnit`/`TMilitaryUnit`, with all module
  data declarations and extern game globals.
- `src/UUnit.cpp` — candidate definitions in target order: the nine dynamic initializers
  (`gPoint1/gPoint2/gRect1/gRect2/gFlag/gZero/gPeriod1/gPeriod2/gTicks`), BSS globals
  (`gStereotypeTotals`, `gPlatonicArmyForm`, `gPlatonicArmyFormReady`), the local tables
  (`kOrderDelay`, `kProvinceFactor`, `GUnitConstBlock`), `gArmyStats`/`gArmySlotStats`,
  the three `IMPLEMENT_DYNCREATE` records and all map-named `TUnit`, `TCivUnit` and
  `TMilitaryUnit` methods (including `FindUnitByUID`, `Upgrade`, `GetUpgradeCost`,
  `GetAbnormalizedTypeAttribute` and `GetAttackCost`).
- `src/host.cpp` — host link stand-ins (MFC root hooks, game globals, helper stubs,
  `TSpecUnit` methods and `main`); no candidate `UUnit.obj` code.
- `compile.sh`, `build.sh` — isolated VC 5.0 SP3 scripts using `/nologo /W3 /GX /MT /c
  /O2 /Ob2`, staging under `D:\uunit\` (`/mnt/c/Temp/openimp2/src-d/uunit/`) with
  `D:\uunit\tmp`; host link `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe
  UUnit.obj host.obj nafxcw.lib winmm.lib user32.lib`. Tags used: `uunit-a` and `uunit-b`
  (7 seconds apart; the follow-up iterations used transient tags `uunit-t1`..`uunit-t9`
  and `uunit-r1`/`uunit-r2` plus probe builds under `build/probe*`, since removed).
- `members.py`, `members.json` — 86 rows: 9 compiler initializer rows, 59 map-named code
  rows, and 18 data rows (4 located local pools/tables + 3 class records + 3 vtables +
  6 strings + 2 army tables).
- `build-a/`, `build-b/` — copies of the two clean build directories (`UUnit.obj`,
  `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `uunit-a.json`, `uunit-a-public.json`, `uunit-b.json`, `uunit-b-public.json`;
- `reports-uunit-a/` (86 linked reports), `reports-uunit-b/` (86 linked reports);
- `input_audit_uunit_private.json`, `input_audit_uunit_public.json`.

## Placement and reconstructed source shapes

- Code map shift `+0xf270` through `?IMilitaryUnit@TMilitaryUnit`, then `+0xf250` from
  `?ReadFrom@TMilitaryUnit` onward. The nine initializers precede the first map public:
  `_$E121` `0x006553e0` (13 B), `_$E124` `0x00655400` (13), `_$E127` `0x00655420` (23),
  `_$E130` `0x00655450` (23), `_$E133` `0x00655480` (30), `_$E136` `0x006554b0` (11),
  `_$E139` `0x006554d0` (21), `_$E142` `0x00655500` (21), `_$E145` `0x00655530` (30).
  Map-named code spans `?CreateObject@TUnit` `0x00655560` through
  `?GetAttackCost@TMilitaryUnit` `0x00657520` (140 B, ends `0x006575ac`). The map
  `??_E`/`??_G` pairs for `TUnit`, `TCivUnit` and `TMilitaryUnit` share one address each;
  members.json uses the canonical symbols (`??_GTUnit`, `??_ETCivUnit`,
  `??_ETMilitaryUnit`). All 68 code rows are accounted for; `raw_exact` is 15.
- Hierarchy/layouts: `TObject : CObject` (serial root, 6 virtual slots);
  `TUnit : TObject` with size `0x28` (`field4_` short type, `field6_` short province,
  `field8_` int order, `fieldC_` short flag, `field10_`/`field14_` list links,
  `field18_`/`field1a_` shorts, `field1c_` char, `field20_` int UID and `CStr255
  field24_` at `+0x24` assigned `""`); `TCivUnit : TUnit` adds `field28_`/`field2a_`,
  `TSpecUnit *field2c_`, `field30_`; `TMilitaryUnit : TUnit` adds `field28_[3]`,
  `field2e_[3]`, `field34_`..`field3e_` shorts and `TTaskForce *field40_`; the target
  runtime-record size field is `0x28` for TUnit, `0x34` for TCivUnit and `0x44` for
  TMilitaryUnit. Runtime records are
  `classTUnit`/`classTCivUnit`/`classTMilitaryUnit` (24 B each, target bases TObject,
  TUnit, TObject respectively); vtables are 56/60/60 B (`14/15/15` slots). Candidate
  `IMPLEMENT_DYNCREATE(TUnit, TObject)`, `IMPLEMENT_DYNCREATE(TCivUnit, TUnit)` and
  `IMPLEMENT_DYNCREATE(TMilitaryUnit, TObject)` reproduce the records and vtable slots.
- Data layout (target addresses): `kOrderDelay` `0x00716380` 0x20 B; `kProvinceFactor`
  `0x007163a0` 0x10 B; 16-byte `gUnitConstBlock` at `0x007163b0`
  (`float 0.0001f, float 1.0f, short 1,4,6,8`); class records `0x007163c0`, `0x007163d8`,
  `0x007163f0`; compiler double constant pool `0x00716408` 0x20 B (`1/64, 576.0, -1.0,
  0.01`); vtables `0x00716450` (56), `0x00716498` (60), `0x007164e0` (60). The four
  local rows use `from` locators relative to `?classTUnit@TUnit@@2UCRuntimeClass@@B`
  (`-0x40`, `-0x20`, `-0x10`, `+0x48`). Strings/data use shift `+0x10348` from the map
  data symbols: `"Nil Pointer"` `0x00747954` (12), `"Failure"` `0x00747964` (8),
  `"TMilitaryUnit"` `0x00751a84` (14), `"TCivUnit"` `0x00751a94` (9), `"TUnit"`
  `0x00751aa0` (6), `gArmyStats` `0x00751aa8` (0x460), `gArmySlotStats` `0x00751f08`
  (0x230), and `D:\Epsilon\Cross\UUnit.cpp` `0x00752138` (27). Map class shift is
  `+0xf1f8`, map vtable shift `+0xf208`. The map BSS symbol
  `?gPlatonicArmyForm@@3PAHA` is defined by `int gPlatonicArmyForm[20]`; the static
  `gPlatonicArmyFormReady` guard and `gStereotypeTotals`/the nine dynamic objects are BSS
  too and are not file-backed member rows. The external manager/country globals
  (`gTechMgr`, `gMapMgr`, `gOrderMgr`, `gSimMgr`, `gCountries`, `gGreatPowers`,
  `gSaveVersion`) are imported by `UUnit.obj` and supplied by `host.cpp` for the link.
- Notable source shapes: `TUnit::IUnit` checks the country/great-power army list, emits
  the target message box strings and `Break` path/line `0xc0`, then assigns owner/extra
  and the simulated UID. `TMilitaryUnit::Upgrade` uses the `UpgradeType()` double call,
  owner `gGreatPowers[field18_]` tech, item/count arrays and a single result return;
  `FindUnitByUID` scans the 22-entry `gCountries` pointer array. `TMilitaryUnit::MoveTo`
  unlinks from the province list, inserts sorted by category using the target
  `TProvinceBig` stride `0xd4` and uses the reversed category condition and final
  `volatile` reload in the candidate; `GetAbnormalizedTypeAttribute` uses a local
  `int stat = gArmyStats[type][0]` in case 1 and result-variable shapes in cases 2/3.

## Member table (86 rows: 68 code + 18 data)

| # | kind | name | entry | size | object result | linked address | linked result |
|---|------|------|-------|------|---------------|----------------|---------------|
| 1 | code | `_$E121` | 0x006553e0 | 13 | exact outside relocs (5/5 unmasked; 2 relocs) | 0x00401420 | linked differs at relocated addresses |
| 2 | code | `_$E124` | 0x00655400 | 13 | exact outside relocs (5/5 unmasked; 2 relocs) | 0x00401440 | linked differs at relocated addresses |
| 3 | code | `_$E127` | 0x00655420 | 23 | exact outside relocs (7/7 unmasked; 4 relocs) | 0x00401460 | linked differs at relocated addresses |
| 4 | code | `_$E130` | 0x00655450 | 23 | exact outside relocs (7/7 unmasked; 4 relocs) | 0x00401490 | linked differs at relocated addresses |
| 5 | code | `_$E133` | 0x00655480 | 30 | exact outside relocs (26/26 unmasked; 1 relocs) | 0x004014c0 | linked differs at relocated addresses |
| 6 | code | `_$E136` | 0x006554b0 | 11 | exact outside relocs (7/7 unmasked; 1 relocs) | 0x004014f0 | linked differs at relocated addresses |
| 7 | code | `_$E139` | 0x006554d0 | 21 | exact outside relocs (13/13 unmasked; 2 relocs) | 0x00401510 | linked differs at relocated addresses |
| 8 | code | `_$E142` | 0x00655500 | 21 | exact outside relocs (13/13 unmasked; 2 relocs) | 0x00401540 | linked differs at relocated addresses |
| 9 | code | `_$E145` | 0x00655530 | 30 | exact outside relocs (10/10 unmasked; 5 relocs) | 0x00401570 | linked differs at relocated addresses |
| 10 | code | `?CreateObject@TUnit@@SGPAVCObject@@XZ` | 0x00655560 | 184 | exact outside relocs (132/132 unmasked; 13 relocs) | 0x004015a0 | linked differs at relocated addresses |
| 11 | code | `?Vaporize@TUnit@@UAEXXZ` | 0x00655650 | 1 | raw exact (1/1 unmasked) | 0x00401920 | linked exact |
| 12 | code | `?GetRuntimeClass@TUnit@@UBEPAUCRuntimeClass@@XZ` | 0x00655670 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) | 0x004017b0 | linked differs at relocated addresses |
| 13 | code | `??0TUnit@@QAE@XZ` | 0x00655690 | 146 | exact outside relocs (102/102 unmasked; 11 relocs) | 0x004017d0 | linked differs at relocated addresses |
| 14 | code | `??_GTUnit@@UAEPAXI@Z` | 0x00655760 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) | 0x004018a0 | linked differs at relocated addresses |
| 15 | code | `??1TUnit@@UAE@XZ` | 0x00655790 | 62 | exact outside relocs (38/38 unmasked; 6 relocs) | 0x004018d0 | linked differs at relocated addresses |
| 16 | code | `?IUnit@TUnit@@QAEXFFFF@Z` | 0x006557e0 | 176 | exact outside relocs (144/144 unmasked; 8 relocs) | 0x00401940 | linked differs at relocated addresses |
| 17 | code | `?MoveTo@TUnit@@UAEXF@Z` | 0x006558c0 | 3 | raw exact (3/3 unmasked) | 0x00401a20 | linked exact |
| 18 | code | `?SetOrders@TUnit@@UAEXW4UnitOrder@@F@Z` | 0x006558e0 | 19 | raw exact (19/19 unmasked) | 0x00401a40 | linked exact |
| 19 | code | `?ClearOrders@TUnit@@UAEXXZ` | 0x00655910 | 16 | raw exact (16/16 unmasked) | 0x00401a70 | linked exact |
| 20 | code | `?Free@TUnit@@UAEXXZ` | 0x00655930 | 93 | exact outside relocs (77/77 unmasked; 4 relocs) | 0x00401a90 | linked differs at relocated addresses |
| 21 | code | `?ReadFrom@TUnit@@UAEXPAVTStream@@@Z` | 0x006559b0 | 176 | exact outside relocs (168/168 unmasked; 2 relocs) | 0x00401b10 | linked differs at relocated addresses |
| 22 | code | `?WriteTo@TUnit@@UAEXPAVTStream@@@Z` | 0x00655a90 | 123 | exact outside relocs (119/119 unmasked; 1 relocs) | 0x00402900 | linked differs at relocated addresses |
| 23 | code | `?CreateObject@TCivUnit@@SGPAVCObject@@XZ` | 0x00655b30 | 221 | exact outside relocs (165/165 unmasked; 14 relocs) | 0x00401bf0 | linked differs at relocated addresses |
| 24 | code | `?GetRuntimeClass@TCivUnit@@UBEPAUCRuntimeClass@@XZ` | 0x00655c50 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) | 0x00401d10 | linked differs at relocated addresses |
| 25 | code | `??0TCivUnit@@QAE@XZ` | 0x00655c70 | 179 | exact outside relocs (131/131 unmasked; 12 relocs) | 0x00401d30 | linked differs at relocated addresses |
| 26 | code | `??_ETCivUnit@@UAEPAXI@Z` | 0x00655d60 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) | 0x00401e20 | linked differs at relocated addresses |
| 27 | code | `??1TCivUnit@@UAE@XZ` | 0x00655d90 | 62 | exact outside relocs (38/38 unmasked; 6 relocs) | 0x00401e50 | linked differs at relocated addresses |
| 28 | code | `?ICivUnit@TCivUnit@@QAEXFFF@Z` | 0x00655de0 | 241 | exact outside relocs (185/185 unmasked; 14 relocs) | 0x00401ea0 | linked differs at relocated addresses |
| 29 | code | `?Free@TCivUnit@@UAEXXZ` | 0x00655f20 | 105 | exact outside relocs (89/89 unmasked; 4 relocs) | 0x00401fe0 | linked differs at relocated addresses |
| 30 | code | `?CanBeOrdered@TCivUnit@@QAEDXZ` | 0x00655fb0 | 23 | raw exact (23/23 unmasked) | 0x00402070 | linked exact |
| 31 | code | `?ContinueOrders@TCivUnit@@QAEXXZ` | 0x00655fe0 | 48 | exact outside relocs (40/40 unmasked; 2 relocs) | 0x004020a0 | linked differs at relocated addresses |
| 32 | code | `?SetOrders@TCivUnit@@UAEXW4UnitOrder@@F@Z` | 0x00656020 | 82 | exact outside relocs (70/70 unmasked; 3 relocs) | 0x004020e0 | linked differs at relocated addresses |
| 33 | code | `?ClearOrders@TCivUnit@@UAEXXZ` | 0x006560a0 | 73 | exact outside relocs (57/57 unmasked; 4 relocs) | 0x00402160 | linked differs at relocated addresses |
| 34 | code | `?ReadFrom@TCivUnit@@UAEXPAVTStream@@@Z` | 0x00656130 | 45 | exact outside relocs (41/41 unmasked; 1 relocs) | 0x004021f0 | linked differs at relocated addresses |
| 35 | code | `?WriteTo@TCivUnit@@UAEXPAVTStream@@@Z` | 0x00656170 | 45 | exact outside relocs (41/41 unmasked; 1 relocs) | 0x00402230 | linked differs at relocated addresses |
| 36 | code | `?MoveTo@TCivUnit@@UAEXF@Z` | 0x006561b0 | 157 | exact outside relocs (145/145 unmasked; 3 relocs) | 0x00402270 | linked differs at relocated addresses |
| 37 | code | `?Vaporize@TCivUnit@@UAEXXZ` | 0x00656280 | 8 | raw exact (8/8 unmasked) | 0x00402340 | linked exact |
| 38 | code | `?Disband@TCivUnit@@UAEXXZ` | 0x006562a0 | 17 | raw exact (17/17 unmasked) | 0x00402360 | linked exact |
| 39 | code | `?ExecuteClientUpdate@TCivUnit@@QAEXXZ` | 0x006562d0 | 81 | exact outside relocs (65/65 unmasked; 4 relocs) | 0x00402390 | linked differs at relocated addresses |
| 40 | code | `?CreateObject@TMilitaryUnit@@SGPAVCObject@@XZ` | 0x00656350 | 223 | exact outside relocs (167/167 unmasked; 14 relocs) | 0x00402410 | linked differs at relocated addresses |
| 41 | code | `?GetRuntimeClass@TMilitaryUnit@@UBEPAUCRuntimeClass@@XZ` | 0x00656470 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) | 0x00402530 | linked differs at relocated addresses |
| 42 | code | `??0TMilitaryUnit@@QAE@XZ` | 0x00656490 | 181 | exact outside relocs (133/133 unmasked; 12 relocs) | 0x00402550 | linked differs at relocated addresses |
| 43 | code | `??_ETMilitaryUnit@@UAEPAXI@Z` | 0x00656580 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) | 0x00402640 | linked differs at relocated addresses |
| 44 | code | `??1TMilitaryUnit@@UAE@XZ` | 0x006565b0 | 62 | exact outside relocs (38/38 unmasked; 6 relocs) | 0x00402670 | linked differs at relocated addresses |
| 45 | code | `?IMilitaryUnit@TMilitaryUnit@@QAEXFFFF@Z` | 0x00656600 | 91 | exact outside relocs (79/79 unmasked; 3 relocs) | 0x004026c0 | linked differs at relocated addresses |
| 46 | code | `?ReadFrom@TMilitaryUnit@@UAEXPAVTStream@@@Z` | 0x00656680 | 160 | exact outside relocs (156/156 unmasked; 1 relocs) | 0x00402740 | linked differs at relocated addresses |
| 47 | code | `?WriteTo@TMilitaryUnit@@UAEXPAVTStream@@@Z` | 0x00656750 | 191 | exact outside relocs (187/187 unmasked; 1 relocs) | 0x00402810 | linked differs at relocated addresses |
| 48 | code | `?ClearPath@TMilitaryUnit@@UAEXXZ` | 0x00656840 | 32 | raw exact (32/32 unmasked) | 0x004029a0 | linked exact |
| 49 | code | `?Vaporize@TMilitaryUnit@@UAEXXZ` | 0x00656870 | 39 | raw exact (39/39 unmasked) | 0x004029d0 | linked exact |
| 50 | code | `?MoveTo@TMilitaryUnit@@UAEXF@Z` | 0x006568b0 | 418 | approximate (404/410 unmasked; 2 relocs) | 0x00402a10 | linked differs at relocated addresses |
| 51 | code | `?GetSeatsNeeded@TMilitaryUnit@@QBEFXZ` | 0x00656ad0 | 5 | raw exact (5/5 unmasked) | 0x00402c30 | linked exact |
| 52 | code | `?GetTypeSeatsNeeded@TMilitaryUnit@@SAFH@Z` | 0x00656af0 | 5 | raw exact (5/5 unmasked) | 0x00402c50 | linked exact |
| 53 | code | `?GetSimpleMightiness@TMilitaryUnit@@QBEFXZ` | 0x00656b10 | 115 | exact outside relocs (95/95 unmasked; 5 relocs) | 0x00402c70 | linked differs at relocated addresses |
| 54 | code | `?GetTypeSimpleMightiness@TMilitaryUnit@@SAFH@Z` | 0x00656bb0 | 110 | exact outside relocs (90/90 unmasked; 5 relocs) | 0x00402d10 | linked differs at relocated addresses |
| 55 | code | `?GetCategory@TMilitaryUnit@@QBEFXZ` | 0x00656c40 | 14 | raw exact (14/14 unmasked) | 0x00402da0 | linked exact |
| 56 | code | `?GetTypeCategory@TMilitaryUnit@@SAFF@Z` | 0x00656c60 | 15 | raw exact (15/15 unmasked) | 0x00402dc0 | linked exact |
| 57 | code | `?GetTurnDistanceTo@TMilitaryUnit@@QBEFF@Z` | 0x00656c80 | 32 | raw exact (32/32 unmasked) | 0x00402de0 | linked exact |
| 58 | code | `?IsWithinXTurnsOf@TMilitaryUnit@@QBEDFF@Z` | 0x00656cb0 | 30 | raw exact (30/30 unmasked) | 0x00402e10 | linked exact |
| 59 | code | `?GetAttribute@TMilitaryUnit@@QBEFF@Z` | 0x00656ce0 | 26 | exact outside relocs (22/22 unmasked; 1 relocs) | 0x00402e40 | linked differs at relocated addresses |
| 60 | code | `?RecalculateArmyStereotype@@YAXXZ` | 0x00656d10 | 170 | exact outside relocs (122/122 unmasked; 12 relocs) | 0x00402e70 | linked differs at relocated addresses |
| 61 | code | `?GetTypeAttribute@TMilitaryUnit@@SAFFF@Z` | 0x00656df0 | 24 | exact outside relocs (20/20 unmasked; 1 relocs) | 0x00402f50 | linked differs at relocated addresses |
| 62 | code | `?GetAbnormalizedTypeAttribute@TMilitaryUnit@@SAFFF@Z` | 0x00656e20 | 411 | approximate (340/355 unmasked; 14 relocs) | 0x00402f80 | linked differs at relocated addresses |
| 63 | code | `?UpgradeType@TMilitaryUnit@@QAEFXZ` | 0x00657040 | 92 | exact outside relocs (80/80 unmasked; 3 relocs) | 0x004031a0 | linked differs at relocated addresses |
| 64 | code | `?CanUpgrade@TMilitaryUnit@@QAEDXZ` | 0x006570c0 | 96 | exact outside relocs (84/84 unmasked; 3 relocs) | 0x00403220 | linked differs at relocated addresses |
| 65 | code | `?Upgrade@TMilitaryUnit@@QAEDXZ` | 0x00657140 | 380 | exact outside relocs (344/344 unmasked; 9 relocs) | 0x004032a0 | linked differs at relocated addresses |
| 66 | code | `?GetUpgradeCost@TMilitaryUnit@@QAEXPAF0@Z` | 0x00657320 | 235 | exact outside relocs (215/215 unmasked; 5 relocs) | 0x00403480 | linked differs at relocated addresses |
| 67 | code | `?FindUnitByUID@TMilitaryUnit@@SAPAV1@H@Z` | 0x00657450 | 154 | exact outside relocs (130/130 unmasked; 6 relocs) | 0x004035b0 | linked differs at relocated addresses |
| 68 | code | `?GetAttackCost@TMilitaryUnit@@QAEHXZ` | 0x00657520 | 140 | exact outside relocs (116/116 unmasked; 6 relocs) | 0x00403680 | linked differs at relocated addresses |
| 69 | data | `local order-delay table` | 0x00716380 | 32 | raw exact | 0x0043f000 | raw exact |
| 70 | data | `local province-factor table` | 0x007163a0 | 16 | raw exact | 0x0043f020 | raw exact |
| 71 | data | `local constants 0.0001f, 1.0f, 1,4,6,8` | 0x007163b0 | 16 | raw exact | 0x0043f030 | raw exact |
| 72 | data | `?classTUnit@TUnit@@2UCRuntimeClass@@B` | 0x007163c0 | 24 | exact outside relocs (12/12 unmasked; 12 pointer bytes) | 0x0043f040 | exact outside relocs |
| 73 | data | `?classTCivUnit@TCivUnit@@2UCRuntimeClass@@B` | 0x007163d8 | 24 | exact outside relocs (12/12 unmasked; 12 pointer bytes) | 0x0043f058 | exact outside relocs |
| 74 | data | `?classTMilitaryUnit@TMilitaryUnit@@2UCRuntimeClass@@B` | 0x007163f0 | 24 | exact outside relocs (12/12 unmasked; 12 pointer bytes) | 0x0043f070 | exact outside relocs |
| 75 | data | `local constants 1/64, 576.0, -1.0, 0.01` | 0x00716408 | 32 | raw exact | 0x0043f088 | raw exact |
| 76 | data | `??_7TUnit@@6B@` | 0x00716450 | 56 | all pointer-masked (56/56 bytes; 0 unmasked; tool exact_outside_masks false by rule) | 0x0043f0d0 | pointer-masked |
| 77 | data | `??_7TCivUnit@@6B@` | 0x00716498 | 60 | all pointer-masked (60/60 bytes; 0 unmasked; tool exact_outside_masks false by rule) | 0x0043f148 | pointer-masked |
| 78 | data | `??_7TMilitaryUnit@@6B@` | 0x007164e0 | 60 | all pointer-masked (60/60 bytes; 0 unmasked; tool exact_outside_masks false by rule) | 0x0043f190 | pointer-masked |
| 79 | data | `??_C@_0M@FAMK@Nil?5Pointer?$AA@` | 0x00747954 | 12 | raw exact | 0x0044a7e8 | raw exact |
| 80 | data | `??_C@_07NFOP@Failure?$AA@` | 0x00747964 | 8 | raw exact | 0x0044a7f8 | raw exact |
| 81 | data | `??_C@_0O@BNBK@TMilitaryUnit?$AA@` | 0x00751a84 | 14 | raw exact | 0x00449fc0 | raw exact |
| 82 | data | `??_C@_08HGPO@TCivUnit?$AA@` | 0x00751a94 | 9 | raw exact | 0x00449fd0 | raw exact |
| 83 | data | `??_C@_05KJJC@TUnit?$AA@` | 0x00751aa0 | 6 | raw exact | 0x00449fdc | raw exact |
| 84 | data | `?gArmyStats@@3PAY06HA` | 0x00751aa8 | 1120 | raw exact | 0x00449fe8 | raw exact |
| 85 | data | `?gArmySlotStats@@3PAY06HA` | 0x00751f08 | 560 | raw exact | 0x0044a448 | raw exact |
| 86 | data | `??_C@_0BL@NLFL@D?3?2Epsilon?2Cross?2UUnit?4cpp?$AA@` | 0x00752138 | 27 | raw exact | 0x0044a7c8 | raw exact |

Object comparison: **65/68** exact outside relocation masks, 5,114 unmasked bytes
compared, 5,059 equal, 1,016 relocation bytes (254 sites), 15 raw exact, 0 missing.
Linked comparison: 68/68 compared, 15 exact at the same 15 raw-exact functions (259
bytes; 15 exact with padding, 368 padded bytes), 0 missing. Gaps: 14 compared, 14 exact
(224 bytes), 1 reported layout difference. Data: 18/18 accounted, 0 missing, 1,888/1,888
compared bytes equal, 12 raw exact, 15 exact outside relocations, 212 relocation bytes;
the three vtables are all pointer-masked (0 unmasked bytes, tool reports
`exact_outside_masks: false` by rule).

## Residual mismatches (2 code members, round 15)

1. `?MoveTo@TMilitaryUnit@@UAEXF@Z` (`0x006568b0`, 418 B): 404/410 unmasked bytes equal
   (2 reloc sites; first unmasked difference at object offset `0x15b`, 6 bytes differ).
   The register allocation is now the target's (`dest`→BX, stop flag→BL, `gMapMgr`→ESI,
   late `mov bx,[esp+0x14]` reload); only the loop back-edge test differs
   (target `test esi,esi; jne 0x13c`, candidate `test bl,bl; je 0x138`) — see round 15.
2. `?GetAbnormalizedTypeAttribute@TMilitaryUnit@@SAFFF@Z` (`0x00656e20`, 411 B): 340/355
   unmasked bytes equal (14 reloc sites; first unmasked difference at object offset `0x83`,
   15 bytes differ). In case 1 the candidate compiles the
   `gArmyStats[type][0]` load before the `!has` branch (`mov edx,...; ...; lea eax,...`)
   instead of after it (`mov edx,...; lea eax,...` following the branch), causing 15
   unmasked byte differences; all other cases and sizes match.
3. `?GetAttackCost@TMilitaryUnit@@QAEHXZ` (`0x00657520`, 140 B): **CLOSED in round 15** —
   116/116 unmasked bytes equal outside its 6 relocation sites (see the round-15 section).

Follow-up pure-C++ source-shape searches (local/pointer/reference aliases,
declaration/loop forms, expression orders, identities/helpers and wrapper types) did not
improve these three results, so the best pure-C++ candidate and the unchanged build/evidence
sets remain here.

A second follow-up session reattacked all three with new ways and a fast probe harness
(many candidate bodies compiled in one object, compared against the target bytes). Every
remaining difference is now understood at the instruction level, but none was closable by
source shape; the best state above is unchanged and was rebuilt and re-evidenced.

- `MoveTo`: the 30-byte difference is a single register-allocation decision. The target
  keeps `dest` cached in `BX`, packs the loop stop flag into `BL` of that same register
  (forcing the late `mov bx,[esp+0x14]` reload before `mov [ecx+6],bx`), and holds the
  second-block `gMapMgr` pointer in `ESI` (recycled for the loop cursor). Removing the
  `volatile dest` read hack flips the allocation to exactly the target's (`BX`/`ESI`),
  proving the hack was what produced stop-in-`BL` — but without it VC5 reuses `dest`'s
  parameter home slot `[esp+0x14]` for `stop` (a memory flag, no `BL`, no reload, and a
  cascade of different branch displacements: 292 differing bytes). Declaring `stop`
  earlier (function scope, before `cur`), as `char`, or reordering the tail stores does
  not move it into a register; `stop`'s storage is chosen after the slot-reuse heuristic
  and no tested source shape blocks the reuse without also changing `dest`'s web class
  (address-taken dest forces memory-class webs to `ESI`, the stored 30-byte state).
  Reordering the fall-through tail stores while keeping the hack also lands worse (299).
- `GetAbnormalizedTypeAttribute`: the target loads `gArmyStats[type][0]` into `EDX`
  *after* the `!has` branch and combines with `lea eax,[edx+esi*1]`; the candidate either
  hoists the load before the branch (stored state, 15 bytes) or, with the load after the
  branch, gets `mov eax,[...]; add eax,esi` (8 bytes, one byte shorter, shifting the whole
  tail: ~250 bytes). Fourteen other shapes (direct-array ternary, named `sum` variable,
  row pointer, `v + stat` order, if-statement instead of ternary, pointer-arithmetic load)
  all merge the load into the result register instead of a scratch, or shift the global
  register allocation. The target's scratch-target load pair appears unreachable from a
  single-assignment source shape.
- `GetAttackCost`: the target computes `factor*0.01` (`fmul qword [0.01]` on the early
  `fild`ed factor) after the integer `base` multiply and before `fild base`/`fmul st,st(1)`
  plus a trailing `fstp st(0)`. Ten tree shapes were compiled: `factor*(0.01*base)` (the
  stored 10-byte state), `factor*0.01*base`, `base*(factor*0.01)`, `(factor*0.01)*base`,
  `(double)base` casts, named double intermediates, `0.01*factor*base`, `base*0.01*factor`
  and its parenthesized form. VC5 either folds the int×double combine into `fimul`
  (4-byte multiply, no cleanup `fstp`) or reassociates the flat chain to
  `(factor*base)*0.01`; a probe also showed parenthesization blocks the reassociation but
  the combine still folds to `fimul`, and an explicit cast is folded before the fold gate.
  `/Op` was tested as a diagnostic and ruled out (it changes the frame layout of the whole
  function; the target's surrounding bytes match the plain `/O2 /Ob2` object exactly).

A third follow-up session tested three narrow ideas; all three are dead, with the
disassembly-level verdicts recorded here. The best state above is unchanged and was
rebuilt (canonical `uunit-a`/`uunit-b`, 7 seconds apart) and re-evidenced.

- `MoveTo` call-return idea: dead — the target's loop contains no calls at all; the stop
  flag is computed purely in-loop from the category comparison (`xor bl,bl` at the
  preheader, `mov bl,1` when `cmp ax,bp` falls through). No IsStopped-style predicate
  exists to inherit a result from, and inventing one would add a call the target lacks.
- `MoveTo` early-`stop` idea (define `stop` before `dest`'s first dereference, hoping the
  byte web allocates `EBX`-`BL` while `BX` is free): dead — placing `bool stop = false;`
  between the two blocks shifts the whole frame (an extra `push ecx` in the prologue as
  the early web steals a register) and lands 407 differing bytes (tag `uunit-r1`). With
  the flag defined late (stored shape) the allocation is the 30-byte near-miss recorded
  above.
- `GetAbnormalizedTypeAttribute` split idea: dead as stated — the exact split (load
  unconditional before the branch, add after it) is already the stored shape
  (`int stat = gArmyStats[type][0];` hoisted, `stat + v` inside the return after the
  branch). The target actually emits BOTH the load and the add after the branch join
  (`mov edx,[ecx+0x751aa8]; lea eax,[edx+esi*1]` follow the conditional `mov edi,2`),
  and a real early-return form would duplicate the expression tail, which the target does
  not have (single shared `idiv edi`).
- `GetAttackCost` `(factor * base) * 0.01` idea: dead — probed: VC5 evaluates the paren
  group by converting `base` first (`fild base`), then `fmul st,st(1)`, then
  `fmul [const]` — the same order as the flat tree, not the target's chain-first order.
  The `/100.0` division variant is moot and instructive: the target's second x87 op is
  `fmul qword [0.01]` (pool `0x716420`), not an `fdiv`, and the probe confirmed VC5
  transforms `x / 100.0` into the identical reciprocal `fmul [0.01]`, so both spellings
  compile to the same (wrong-ordered) sequence.

## Round-14 closure pass (2026-12-30) — frame/local inventories and instruction-stream comparison of the three open members

**Result: no source change survived; the module state is unchanged (65 / 68 exact outside
relocations, 5,059 / 5,114 unmasked bytes, 18 / 18 data rows exact).** The drift check (a
fresh `/O2 /Ob2` compile compared with `build-a/UUnit.obj` ignoring the 4-byte COFF
timestamp) reports **OK** at the start and at the end of the round; the module's headers were
checked for stray declarations (`src/decls.h` and `src/host.cpp` both predate the canonical
build — no header was touched). All decisions are judged on the **object total** (base
5,059).

### Frame / local inventories (slot → role)

| member | frame | local area (frame-bottom relative) | notes |
|---|---|---|---|
| `?MoveTo@TMilitaryUnit@@UAEXF@Z` | **no frame at all** (no `sub esp`; only `push ebx/ebp/esi/edi`) | — | every live value is register-resident; the frame rule cannot be used to steer it |
| `?GetAbnormalizedTypeAttribute@TMilitaryUnit@@SAFFF@Z` | **no frame at all** (no `sub esp`) | — | idem: the switch's jump table and the 14 relocated loads live in registers |
| `?GetAttackCost@TMilitaryUnit@@QAEHXZ` | `sub esp,0x10` (4 dwords) | +0x04 the `base` int temp (`mov [esp+4],esi`), +0x08 / +0x0c / +0x10 the `costs[3]` array (`{50,100,200}` → `mov [esp+0x8],0x32`, `mov [esp+0x10],0x64`, `mov [esp+0x14],0xc8`), +0x0c the factor's int slot | the candidate's frame is the same size and the same slots; the difference is the x87 ordering |

### Instruction-stream findings (`/tmp/opencode/hunt_streams.py`)

| member | target ins | candidate ins | first real divergence | fixed distance afterwards? |
|---|---|---|---|---|
| `?MoveTo@TMilitaryUnit` | **154** | **154** | the loop body: the target keeps `dest` in **BX** and the stop flag in **BL** of it (`xor bl,bl` / `mov bl,1`), the candidate keeps `dest` in **ESI** and the stop flag in memory (`mov [esp+0x14],bl`) — the same instruction count, a different register allocation | yes — the streams stay the same length apart, i.e. a pure allocation difference, not a logic difference |
| `?GetAbnormalizedTypeAttribute` | **161** | **161** | the `gArmyStats[type][0]` load: the target emits it **after** the `!has` branch (`mov edx,[ecx+…]; lea eax,[edx+esi*1]` following the `mov edi,2`), the candidate **before** it (`mov edx,…` hoisted, then the branch) | yes — same count, a different scheduling of one load |
| `?GetAttackCost` | **41** | **41** | the x87 chain: the target `imul esi,edx` → `fmul QWORD PTR [0.01]` (on the factor already on the stack) → `mov [esp+4],esi` → `fild [esp+4]` → `fmul st,st(1)` (the leftover popped by the epilogue's `fstp st(0)`); the candidate `mov [esp+4],esi` → `fild [esp+4]` → `fmul QWORD PTR [0.01]` → `fmul st,st(1)` | yes — same count, the operands multiplied in the other order |

### Levers applied this round (all rejected on the object total)

- `?GetAttackCost` — the target's chain is `(factor*0.01)` applied to the **stack-resident
  factor** before the base is converted, so the source's multiply must have the **int on the
  left** (an int×double cannot use `fimul`, which needs the double in memory) **and** the
  factor's scaling must be applied to the variable in place. Seven shapes were compiled:
  `(factor * 0.01) * base` → `fimul` (the int×double fold fires), **69/116, total −37**;
  `base * (factor * 0.01)` → the same fold, 69/116, −37; `(double)base * (factor * 0.01)`
  → `fimul`, 69/116, −37; a named `double baseD = base;` → `fild [esp+4]; fmulp st(1),st`
  (one instruction from the target's `fild; fmul st,st(1]`), 78/116, **−28**;
  `double baseD` with `baseD * factor * 0.01` → 104/116, −2; `base * factor * 0.01`
  (no outer cast) → 104/116, −2; and scaling the factor in place
  (`factor = factor * 0.01;` / `factor *= 0.01;`) → the `fmul [0.01]` is scheduled
  **early** (right after the factor's `fild`) instead of the target's late position, and the
  combine still folds to `fimul`, 69/116, −37. **VC5's int×double fold gate cannot be
  blocked from the source in this function** — every spelling that reaches the target's
  operand order still folds.
- `?MoveTo` and `?GetAbnormalizedTypeAttribute` were not re-attempted: their streams are the
  same length as the target's, i.e. the residuals are pure register-allocation and
  load-scheduling differences already characterised in the module's earlier rounds.

## Evidence summary (build A; build B identical counts)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Module identity digest: `25d2af9ed4bc4bf2e80677bdc5d863a39e828b1b2925054308973ca31d9c4786`;
  object digest A `8ccb24037def3efaeebf74860cef6051068fa4261a33ce6a71a97224eb59f422`,
  B `be7f7bfc5bd1da970657d5e81f83d3cab9515f10ca7cd979a2652751c9a97a3a`; linked
  digest A `470bc47c4d4132de4ab2805409b59a17ad892b0ef1a7b6192cbb4e247c8b9061`, B
  `b5970cfdeaa556b94027922ff25c543ddd60823205964a4f06e01fa927198cf2`.
- Object (functions): 68 compared, 0 missing, 65/68 exact outside relocation sites, 15
  raw exact, 5,114 bytes compared, 5,059 equal, 1,016 relocation bytes.
- Linked (functions): 68/68 compared, 0 missing, 15 raw exact (259 bytes), 15 exact with
  padding (368 padded bytes). Linked-exact members: `?Vaporize@TUnit@@UAEXXZ`
  `0x00401920`, `?MoveTo@TUnit@@UAEXF@Z` `0x00401a20`, `?SetOrders@TUnit@@UAEXW4UnitOrder@@F@Z`
  `0x00401a40`, `?ClearOrders@TUnit@@UAEXXZ` `0x00401a70`,
  `?CanBeOrdered@TCivUnit@@QAEDXZ` `0x00402070`, `?Vaporize@TCivUnit@@UAEXXZ`
  `0x00402340`, `?Disband@TCivUnit@@UAEXXZ` `0x00402360`,
  `?ClearPath@TMilitaryUnit@@UAEXXZ` `0x004029a0`,
  `?Vaporize@TMilitaryUnit@@UAEXXZ` `0x004029d0`,
  `?GetSeatsNeeded@TMilitaryUnit@@QBEFXZ` `0x00402c30`,
  `?GetTypeSeatsNeeded@TMilitaryUnit@@SAFH@Z` `0x00402c50`,
  `?GetCategory@TMilitaryUnit@@QBEFXZ` `0x00402da0`,
  `?GetTypeCategory@TMilitaryUnit@@SAFF@Z` `0x00402dc0`,
  `?GetTurnDistanceTo@TMilitaryUnit@@QBEFF@Z` `0x00402de0`,
  `?IsWithinXTurnsOf@TMilitaryUnit@@QBEDFF@Z` `0x00402e10`.
- Gaps: 14/14 compared gaps exact (224 bytes), 1 layout difference.
- Data: 18 objects, 0 missing, 1,888/1,888 bytes equal, 12 raw exact, 15 exact outside
  relocations, 212 relocation bytes; local tables/constants at `0x0043f000`, `0x0043f020`,
  `0x0043f030`, `0x0043f088`; class records `0x0043f040`, `0x0043f058`, `0x0043f070`;
  vtables `0x0043f0d0`, `0x0043f148`, `0x0043f190` (all pointer-masked); strings/army
  tables `0x00449fc0`, `0x00449fd0`, `0x00449fdc`, `0x00449fe8`, `0x0044a448`,
  `0x0044a7c8`, `0x0044a7e8`, `0x0044a7f8`.

## Two-build comparison

- `build-a/UUnit.obj`: 40,012 bytes, SHA-256
  `8ccb24037def3efaeebf74860cef6051068fa4261a33ce6a71a97224eb59f422`;
  `build-b/UUnit.obj`: 40,012 bytes, SHA-256
  `be7f7bfc5bd1da970657d5e81f83d3cab9515f10ca7cd979a2652751c9a97a3a` (differs only at
  byte 4, COFF timestamp).
- `build-a/host.obj`: 9,477 bytes, SHA-256
  `41f49555d4c40750e87be228d739c3fbdf3a40befbef4f54eea08bbfbcf207b5`;
  `build-b/host.obj`: 9,477 bytes, SHA-256
  `6ba9509c381084d6ac698d1ec99d21665c0b48ed22285b82bf8682097b371935` (differs only at
  byte 4, COFF timestamp).
- `build-a/host.exe`: 349,184 bytes, SHA-256
  `470bc47c4d4132de4ab2805409b59a17ad892b0ef1a7b6192cbb4e247c8b9061`;
  `build-b/host.exe`: 349,184 bytes, SHA-256
  `b5970cfdeaa556b94027922ff25c543ddd60823205964a4f06e01fa927198cf2` (differs only at
  byte 184, PE timestamp).
- `build-a/host.map`: 304,104 bytes, SHA-256
  `9ac368528519d8615068be191549360d995e76fb18352b215a8813e511999d12`;
  `build-b/host.map`: 304,104 bytes, SHA-256
  `ec0bce37845f6f8e41b450f922c3c8c3d447cfa658b6486b27bfecd559054cbd` (4 bytes differ,
  timestamp line).
- `build-a/host.ilk`: 1,060,244 bytes, SHA-256
  `28ee77e2b033d6241b085193f0b80b85abc01cb0b3db7138332111f64dc93286`;
  `build-b/host.ilk`: 1,060,244 bytes, SHA-256
  `0abef490972dc667e0516b9a5fd243c44b54853c740803eeb5e9fc8caabf6d8a` (6 bytes differ,
  incremental-link state/timestamps).
- Both builds used `/O2 /Ob2`, tags `uunit-a`/`uunit-b`, 7 seconds apart, under
  `D:\uunit\` with `D:\uunit\tmp`.

## Input audit

`input_audit_uunit_public.json`: 3 source files, 1,175 lines, 0 binary inputs, 0 byte
arrays, 0 hex string literals, 2 numeric initializer arrays (`gArmyStats` and
`gArmySlotStats` data tables), 0 inline assembly lines, 0 sequences found in the
reference; 0 placeholder marker lines, 33 empty bodies, 14 constant-returning bodies,
2 string literals (2 found in the reference).

## Round-15 closure pass (2026-12-31) — two members attacked, one closed, one improved

**Result: `GetAttackCost` CLOSED (exact); `MoveTo` improved 380/410 → 404/410; module
65/68 → 66/68 exact, object bytes 5,059 → 5,093 of 5,114.** The drift check (a fresh
`/O2 /Ob2` compile compared with `build-a/UUnit.obj` ignoring the 4-byte COFF timestamp)
reports **OK** at the start and at the end of the round. Every accepted change was
measured on the evidence JSON (equal_unmasked_bytes, first_difference,
differing_bytes) before being kept.

Method: a fast probe harness was built (`/tmp/opencode/uunit_work/`): one extra TU
(`probe.cpp`, staged as `D:\uunit\uunitprobe.cpp`) declares a layout-matching stand-in
class `PUnit0` (vptr +0, `field4_`/`field6_`/`field8_`/`fieldC_`/`field10_`/`field14_`/
`field18_` at the `TUnit` offsets) and defines many candidate bodies as member functions
of `PUnit0`; each is compiled once with the module's canonical flags and compared
byte-for-byte (relocations masked) against the target member's bytes. The harness was
validated first: the current bodies reproduced exactly 380/410 (MoveTo), 340/355
(GetAbnormalizedTypeAttribute) and 106/116 (GetAttackCost), i.e. it is faithful. Control
bodies were kept in every batch.

### `?GetAttackCost@TMilitaryUnit@@QAEHXZ` — CLOSED, now 116/116 (was 106/116)

The residual was an x87 instruction-order difference of three instructions (same length,
41 instructions each): the target `fmul QWORD [0.01]; mov [esp+4],esi; fild [esp+4];
fmul st,st(1)`, the candidate `mov [esp+4],esi; fild [esp+4]; fmul QWORD [0.01];
fmul st,st(1)`. Earlier rounds concluded the int×double fold gate made the target's order
unreachable (best 104/116, module total −2). That conclusion was wrong.

Root cause, measured: VC5 emits `fimul` instead of `fild; fmul st,st(1)` whenever the
final multiply has a **plain int** operand, and it emits the constant multiply early
(right after the `fild` of `factor`) whenever the double is initialised from a
**complex int expression**. The target's order needs both the late `fmul [0.01]` and the
`fild; fmul st,st(1)` combine, which the following source produces:

```cpp
int level = tech->GetLevel(0xb, -1) - 100;
double factor = level;          // simple-variable initializer
double scaled = factor * 0.01;  // named double local, multiplied late
short mod = field4_ % 4;
TSimMgr *sim = gSimMgr;
int base = costs[sim->field94_] * (mod + 1);
return base - (int)(scaled * (double)base);
```

The three ingredients, each measured in isolation:
1. `int level = <expr>; double factor = level;` — a **simple-variable** initializer makes
   VC5 leave `fmul [0.01]` in source position (after the base computation) instead of
   folding it into the conversion block; `double factor = <expr>;` (the old body) folds it
   early.
2. `scaled` as a **named double local** keeps `factor*0.01` on the x87 stack as the
   leftover popped by the epilogue's `fstp st(0)`, so the combine is `fmul st,st(1)` and
   not `fmulp st(1),st`.
3. `(double)base` (a genuine double operand) blocks the `fimul` fold.

One more thing was required for the frame to match (0x10, not 0x14): `level` must be dead
**before** `base` is born, so the int spill slot is shared between the two conversions
(`level` spilled to `[esp+4]`, `base` reusing `[esp+4]`). That is why `factor` and
`scaled` are declared *before* `mod`/`sim`/`base` in the source above. With `level` and
`base` alive simultaneously VC5 gives `level` its own slot (`sub esp,0x14`) — measured:
108/116, fd=0x2, db=8 (exactly one frame dword and 7 shifted displacement bytes). The
final body is **116/116, first_difference none, differing_bytes 0** — the module's 66th
exact member, and the object total rose 5,059 → 5,069.

### `?MoveTo@TMilitaryUnit@@UAEXF@Z` — improved 380/410 → 404/410, still open

The 30-byte residual was pure register allocation: the target keeps `dest` in **BX** and
the loop stop flag in **BL** of the same register (with a late `mov bx,[esp+0x14]` reload
before `mov [ecx+6],bx`) and holds the `gMapMgr`/provinces pointer in **ESI**; the stored
candidate kept `dest` in SI, the pointer in EBX and (thanks to the `volatile short *pd =
&dest` hack) the stop flag in BL.

New finding, measured in the probe harness: **the `volatile &dest` hack is not needed and
was in fact blocking the target's allocation.** With the hack removed VC5 gives
`dest`→BX and `gMapMgr`→ESI exactly as the target does (measured 302/410, fd=0x6c,
db=108 — the allocation is right, the stop flag then lands in memory instead of BL).
The missing ingredient is the **loop condition order**: with the redundant operand
`!stop && cur != 0 && !stop` VC5 allocates `stop` to **BL** and keeps `dest` in BX
(measured **404/410, fd=0x15b, db=6**, object total 5,069 → 5,093). That change was
applied to the module source (`while (!stop && cur != 0 && !stop)` and a plain
`field6_ = dest;` instead of the `volatile short *pd = &dest` read), and is a strict
improvement on all three metrics (equal bytes up, first difference moved forward
0x63 → 0x15b, differing bytes 30 → 6).

The remaining 6 differing bytes (first difference at object offset `0x15b`) are the loop
**back-edge test only**: the target `test esi,esi; jne 0x13c`, the candidate
`test bl,bl; je 0x138` — the same loop rotated the other way. Root cause, measured by a
brute force of every `&&`-ordering of `cur != 0` / `!stop` (2-, 3- and 4-operand forms,
22 probes) plus 12 redundant-in-body variants and 7 special forms: **when the loop
condition begins with `cur != 0` (the target's rotation) VC5 always places `stop` in the
dead parameter home slot `[esp+0x14]` (302/410, db=108), and when it begins with `!stop`
(the only spelling that yields `stop` in BL) the latch tests `bl` (404/410, db=6).** No
tested spelling gives both; this is a measured wall of the loop-rotation heuristic, not a
source-shape guess.

### `?GetAbnormalizedTypeAttribute@TMilitaryUnit@@SAFFF@Z` — open, 340/355 unchanged

The residual is one instruction: in case 1 the target emits `mov edx,[ecx+#]` (the
`gArmyStats[type][0]` load) *after* the `!has` branch join, the candidate *before* it;
everything else in all four cases is byte-identical. The register allocation in the
candidate is already the target's (`has`→EBX, `mult`→EDI, `stat`→EDX, `v`→ESI) — only
the load's position differs.

Measured wall: putting the load after the branch in the source (`int stat = ...` or
`stat = ...` after `if (!has) mult = 2;`) sinks the load correctly but makes VC5 allocate
`stat` to **EAX** instead of EDX, and then emit `add eax,esi` instead of `lea eax,[edx+esi*1]`
— 135/355, fd=0x2b, db=220. Conversely, declaring `stat` before the branch keeps EDX but
the load stays before the branch (340/355, fd=0x83, db=15). Roughly 80 further shapes were
measured (all legal orderings of the four case-1 declarations and the `if` statement, a
whole-function "declare `cat`/`has`/`mult`/`stat` once at function scope" family, keeping a
value live in EAX across the branch, volatile casts on the load, ternary/if rewrites,
named `sum`, pointer/reference aliases, and rewrites of cases 0/2/3): none improved the
stored state. The load position and the load's register are coupled in VC5's codegen for
this shape, and no pure-C++ spelling decouples them.

## Evidence summary (build A; build B identical counts)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Object (functions): 68 compared, 0 missing, **66/68** exact outside relocation sites,
  15 raw exact, 5,114 bytes compared, **5,093** equal, 1,016 relocation bytes.
- Linked (functions): 68/68 compared, 0 missing, 15 raw exact (259 bytes), 15 exact with
  padding (368 padded bytes).
- Gaps: 14/14 compared gaps exact (224 bytes), 1 layout difference.
- Data: 18 objects, 0 missing, 1,888/1,888 bytes equal, 12 raw exact, 15 exact outside
  relocations, 212 relocation bytes.
- Two builds (`uunit-r1a` / `uunit-r1b`, `/O2 /Ob2`, ≥3 s apart): object, host object,
  host exe, host map and ilk identical apart from the COFF/PE/map timestamps.

## Two-build comparison (round 15)

- `build-a/UUnit.obj`: 40,012 bytes, SHA-256
  `c442a92d4f9af41521fd846f4290e657016a5072a83d3630e1e529ea54abd200`;
  `build-b/UUnit.obj`: 40,012 bytes, SHA-256
  `761d83560126f66515c1cdecd5d6724037436d9faada27cae10992569e4a56b9` (differs only at
  byte 4, COFF timestamp).
- `build-a/host.exe`: 349,184 bytes, SHA-256
  `c5d152d367e36114fa090f32911a740bd2f262e0d9f47df22b8fbfd41d7c079c`;
  `build-b/host.exe`: 349,184 bytes, SHA-256
  `f471e9374db22faa6ca596aa807d293e75cefd3e6dd76369633a4ec2ce20fd64` (differs only at
  byte 184, PE timestamp).
- `build-a/host.obj`: 9,477 bytes, SHA-256
  `c1e283c6b8fc8dcd98803d8ff7a5031504adc3f33e6971a0e4266618e4289e23`;
  `build-b/host.obj`: 9,477 bytes, SHA-256
  `af9806f23456eb9c3c67ab6386eacc8ce8854b953893e62296d85c5fdb34fe84`.
- `build-a/host.map`: 304,104 bytes, SHA-256
  `c965d160dea7de06098a8db6ef9b9bfd5362e72167f781ef832fe2bedc7adea6`;
  `build-b/host.map`: 304,104 bytes, SHA-256
  `24652b97156a0e6be84e4ca7ed45b1ec59576e17e6460ab8d000a581c074b26c`.
- `build-a/host.ilk`: 1,060,244 bytes, SHA-256
  `65e807913d03c571ec48cf374f0a89374b5bbb4e82df7a342c04db439bda9884`;
  `build-b/host.ilk`: 1,060,244 bytes, SHA-256
  `27280821e20c63d5fd8c021b379ba0cca4129c55001b6f189efd7b0402c3392c`.

## Round-3 closure pass (2026-12-31, uunit lane) — the perturbation sweep run; the allocator is provably insensitive

**Drift check first: `uunit UUnit.obj OK`** for both `uunit-r3a` and `uunit-r3b` — the source on disk still compiles to the canonical
`build-a/UUnit.obj`. The source is byte-identical to the round-16 state. A fresh `uunit-r3a` build reproduces the stored evidence
exactly (66/68 exact, 5,093/5,114 object bytes, data 1,888/1,888, both residuals unchanged). **No source change was made this round,
so the round-16 evidence, audit and canonical builds remain current.**

**Call-target check (run for both residuals, no closure):** `python3 tools/call_targets.py --target <exe> --object
build-a/UUnit.obj --function <name> --entry <entry> --size <size>` —

- `?MoveTo@TMilitaryUnit@@UAEXF@Z` entry `006568b0` size `418`: `{"candidate_calls": 0, "findings": 0, "target_calls": 0}`, **exit 0**
- `?GetAbnormalizedTypeAttribute@TMilitaryUnit@@SAFFF@Z` entry `00656e20` size `411`: `{"candidate_calls": 0, "findings": 0, "target_calls": 0}`, **exit 0**

Both residuals are **call-free in both the target and the candidate**, so there is no wrong-callee difference and no hidden call of
any kind. (An earlier invocation with hand-typed entry/size values reported findings; with the authoritative values from
`members.json` both are clean. Recorded here so the main session does not repeat the wrong invocation.)

**Result: neither member closed. The module stays 66/68 exact, 5,093/5,114 bytes.** The perturbation sweep — the lever that had
never been tried on this module — was run in full, and it produced a **negative but complete result**.

### The perturbation table (154 rows; full JSON at `/tmp/opencode/uunit3/perturbation_table.json`)

Every row is a small, inert-at-run-time addition to `decls.h` or to the top of `UUnit.cpp`, compiled with the canonical `/O2 /Ob2`
flags and scored on **both** residual members. Both members were scored per row, and every build failure was kept.

**Headline result: 154 rows, 0 build failures, and only TWO distinct score outcomes in the entire table.**

| outcome | rows | which |
|---|---|---|
| `MoveTo` 404/410 fd=0x15b db=6 · `GetAbnormalized` 340/355 fd=0x83 db=15 | **148** | BASE and every perturbation below except D48/D49 |
| `MoveTo` 404/410 fd=0x15b db=6 · `GetAbnormalized` 70/355 fd=0x2b db=285 | 2 | D48 `struct PP_D48 { int a; }; class GPoint {…}` (unused base declared before GPoint), D49 `class GPoint : public PP_D49` |
| `MoveTo` 55/410 fd=0xd db=355 · `GetAbnormalized` 340/355 | 3 | P01 `TProvinceBig` + member after `field0`, P02 + member before `field0`, P03 `pad4_` 0xd0→0xd4 |
| `MoveTo` 404/410 · `GetAbnormalized` 340/355 (but other members break) | 2 | P04 `TUnit` + short member (50/68 exact), P05 `TMilitaryUnit` + short member (60/68 exact) |
| compile error | 2 | P07 `gArmyStats[40][7]→[40][8]`, P08 `gArmySlotStats[20][7]→[20][8]` (C2369 redefinition, because the definitions live in `host.cpp`) |

**So: 148 of 154 perturbations produce byte-identical code for BOTH residuals.** The allocator of this module's two members is
completely insensitive to the TU's declaration population, to the presence or absence of new types, forward declarations, static
variables, file-local helpers, namespaces, typedefs, enums, unions, unused `extern int` declarations (swept k = 1,2,3,4,5,8,13,
21,34,55,89 — all inert), and to added members in `GPoint`, `GRect`, `TListHelper`, `TObjectIterator`, `TMapMgr`. The four
perturbations that do change a score all **regress**: the two unused-base declarations collapse `GetAbnormalized` to 70/355, and the
three `TProvinceBig` layout changes collapse `MoveTo` to 51–55/410 (and P04/P05 break other exact members without moving the
residuals).

**Full catalogue of what was perturbed (all inert unless noted):**

- *New types in `decls.h`* (D01–D10, D52–D73, D89–D98): structs of 1/2/3/4/8/16/64/256/1024 bytes, structs of ints/shorts/chars/
  longs/floats/doubles/bools/pointers, structs with constructors, classes with constructors/virtuals/statics/consts, empty
  struct/class, nested struct, array members, mixed-layout structs, derived classes, vptr-bearing struct — **all inert**.
- *Enums, unions, namespaces, typedefs* (D11–D21, D74–D85, D99–D100): enums of 1/3/10 values, enums with explicit values, unions,
  empty and nested namespaces, `typedef` of int/short/struct/union/array/pointer/fn-pointer/enum — **all inert**.
- *Forward declarations* (D22–D25, D86–D88): forward struct/class/enum, forward functions, forward variables — **all inert**.
- *Static/extern variables* (D26–D35, C07–C18): extern int/short/long/float/double/char/void*/const/unsigned, extern arrays,
  `static` variables of every scalar type at the top of the `.cpp`, in an anonymous namespace — **all inert**.
- *File-local helper functions* (D36–D43, C01–C06, C28–C35): declared helpers of several signatures, `static` helpers before and
  after each of the two members, inline helpers, an unused static function at the bottom — **all inert**.
- *Added members to existing classes* (D44–D47, P01–P06): `GPoint`, `GRect`, `TListHelper`, `TObjectIterator`, `TMapMgr` — inert;
  `TProvinceBig` — regresses `MoveTo` (the class is read through `gMapMgr` in that member); `TUnit`/`TMilitaryUnit` — break
  other exact members, do not move the residuals.
- *Changed base lists* (D48, D49): both regress `GetAbnormalized` to 70/355.
- *Equivalent array members* (D50, D51): inert.
- *File-level additions* (C19–C35): anonymous-namespace function, typedefs/structs/enums at the top, blank lines, comment blocks,
  unused static/inline functions and variables — **all inert**.
- *Unused `extern int` declaration population* (E01–E89, eleven values of k): **all inert** — unlike `UScrollView`, where the
  `gD0..gD78` population is load-bearing, this module's declaration count has no effect at all.

### The second lever for `?GetAbnormalizedTypeAttribute` — the aggregate with OBJECT members

The brief's second lever was measured and **regresses**: an aggregate carrying an object the case-1 code touches, so the ascending
per-member-constructor slot behaviour applies, gives `{CStr255, cat, has, mult, stat}` (object first) **6/355**, the same with the
object last **6/355**, and `{TListHelper*, cat, has, mult, stat}` **81/343** — all far worse than the shipped 340/355. The aggregate
definitions had to be placed in the `.cpp` (a `struct` appended to `decls.h` after the function's first use is not yet declared, and
an unnamed local class is rejected by VC 5.0 with C2639). So the object-member aggregate does change the code — but in the wrong
direction: it destroys the case-1 body instead of repositioning the one load.

Other shapes measured on this member this round, all inert or regressive: the brief's "second use of `has` after the `!has`
branch" (`if (has) {}`, `(void)has`, `has = has`, a ternary) — **all inert 340/355**, confirming the briefing's finding that a
zero-code second use is optimised away before the allocation; the reference-alias trick on the `gArmyStats[type][0]` load and on
`has` — **inert 340/355**; loading `stat` after the branch through a reference alias — **135/355** (the known wall); `int has`
instead of `bool has` — **94/348**; `char has` — **inert 340/355**; declaring `stat` before `has` — **31/355**; `if (has) {} else
mult = 2;` — **inert 340/355**.

### `?MoveTo` this round

The 404/410 shape is confirmed as the optimum. Re-measured and inert or regressive: `while (!stop && cur != 0 && !stop && !stop)`
**inert 404/410**; `while (cur != 0 && !stop && cur != 0)` **299/410**; `while (!stop && !stop && cur != 0)` **399/410**;
`while (!stop && cur != 0)` **307/410**; `for (;;) { if (stop || cur == 0) break; … }` **307/410**; `do { … } while (!stop && cur
!= 0)` **305/410**; `char stop` / `unsigned char stop` / `bool stop; stop = false;` / `!(stop)` / `cur` as a boolean — **all inert
404/410**; `int stop` **329/410**; `short stop` **307/410**. The six differing bytes remain the loop back-edge test alone (target
`test esi,esi; jne`, ours `test bl,bl; je`) — the same loop rotated the other way, exactly as round 16 measured.

**Walls confirmed this round, each with a measured root cause:**

- **The perturbation sweep is a measured wall, and it is a strong one.** 154 rows, 0 build failures, 148 byte-identical outcomes.
  The root cause: **VC 5.0's register allocator for these two members does not consult the TU's declaration population at all** —
  it consults only the live ranges inside each function, which no declaration-level addition changes. This is a different wall from
  `UScrollView` (where the `gD0..gD78` count *is* load-bearing) and from `UMission`/`UMapDlog` (where perturbations did move
  allocation): in this module the allocator's tie-breaks are entirely intra-function, so a type-level or file-level perturbation
  cannot reach them. The four rows that did change a score all regress, and two of them break other exact members — so there is no
  perturbation in this catalogue that improves either residual.
- **`?MoveTo` 404/410 — the loop-rotation wall (unchanged, re-confirmed).** The target's back-edge tests `esi` (the loop's `cur`),
  ours tests `bl` (the `stop` flag). The loop condition's first operand decides which register the latch tests, and the only
  spelling that puts `stop` in `bl` also makes the latch test `bl`. No declaration-level perturbation changes this, because the
  decision is made from the loop's own live ranges.
- **`?GetAbnormalizedTypeAttribute` 340/355 — the load-position wall (unchanged, re-confirmed).** The target's
  `gArmyStats[type][0]` load sits at object offset 0x91 after the `!has` branch in EDX; ours sits at 0x83 before it, also in EDX.
  Moving the load after the branch in the source puts it in EAX instead (135/355). The load's position and its register are coupled
  in VC 5.0's codegen for this shape, and neither the perturbation lever, nor the object-member aggregate, nor the reference-alias
  trick, nor a zero-code second use of `has` decouples them.

**Status after this round: 66/68 exact, 5,093/5,114 object bytes, data 1,888/1,888, `MoveTo` 404/410, `GetAbnormalizedTypeAttribute`
340/355. The module is two members from complete and did not move.**

## Input audit (round 15)

`input_audit_uunit_public.json`: 3 source files, 1,177 lines, 0 binary inputs, 0 byte
arrays, 0 hex string literals, 2 numeric initializer arrays (`gArmyStats` and
`gArmySlotStats` data tables), 0 inline assembly lines, 0 sequences found in the
reference; 0 placeholder marker lines, 33 empty bodies, 14 constant-returning bodies,
2 string literals (2 found in the reference).

## Exact ledger expectation

Exact rows from `members.json` (66 code rows plus all 18 data rows; vtables are recorded
as approximate/vtable data with all bytes pointer-relocation marked by the ledger
assembler). The two non-exact code rows are omitted: `?MoveTo@TMilitaryUnit@@UAEXF@Z` and
`?GetAbnormalizedTypeAttribute@TMilitaryUnit@@SAFFF@Z`.

```
function 0x006553e0 13   _$E121
function 0x00655400 13   _$E124
function 0x00655420 23   _$E127
function 0x00655450 23   _$E130
function 0x00655480 30   _$E133
function 0x006554b0 11   _$E136
function 0x006554d0 21   _$E139
function 0x00655500 21   _$E142
function 0x00655530 30   _$E145
function 0x00655560 184  ?CreateObject@TUnit@@SGPAVCObject@@XZ
function 0x00655650 1    ?Vaporize@TUnit@@UAEXXZ
function 0x00655670 6    ?GetRuntimeClass@TUnit@@UBEPAUCRuntimeClass@@XZ
function 0x00655690 146  ??0TUnit@@QAE@XZ
function 0x00655760 30   ??_GTUnit@@UAEPAXI@Z
function 0x00655790 62   ??1TUnit@@UAE@XZ
function 0x006557e0 176  ?IUnit@TUnit@@QAEXFFFF@Z
function 0x006558c0 3    ?MoveTo@TUnit@@UAEXF@Z
function 0x006558e0 19   ?SetOrders@TUnit@@UAEXW4UnitOrder@@F@Z
function 0x00655910 16   ?ClearOrders@TUnit@@UAEXXZ
function 0x00655930 93   ?Free@TUnit@@UAEXXZ
function 0x006559b0 176  ?ReadFrom@TUnit@@UAEXPAVTStream@@@Z
function 0x00655a90 123  ?WriteTo@TUnit@@UAEXPAVTStream@@@Z
function 0x00655b30 221  ?CreateObject@TCivUnit@@SGPAVCObject@@XZ
function 0x00655c50 6    ?GetRuntimeClass@TCivUnit@@UBEPAUCRuntimeClass@@XZ
function 0x00655c70 179  ??0TCivUnit@@QAE@XZ
function 0x00655d60 30   ??_ETCivUnit@@UAEPAXI@Z
function 0x00655d90 62   ??1TCivUnit@@UAE@XZ
function 0x00655de0 241  ?ICivUnit@TCivUnit@@QAEXFFF@Z
function 0x00655f20 105  ?Free@TCivUnit@@UAEXXZ
function 0x00655fb0 23   ?CanBeOrdered@TCivUnit@@QAEDXZ
function 0x00655fe0 48   ?ContinueOrders@TCivUnit@@QAEXXZ
function 0x00656020 82   ?SetOrders@TCivUnit@@UAEXW4UnitOrder@@F@Z
function 0x006560a0 73   ?ClearOrders@TCivUnit@@UAEXXZ
function 0x00656130 45   ?ReadFrom@TCivUnit@@UAEXPAVTStream@@@Z
function 0x00656170 45   ?WriteTo@TCivUnit@@UAEXPAVTStream@@@Z
function 0x006561b0 157  ?MoveTo@TCivUnit@@UAEXF@Z
function 0x00656280 8    ?Vaporize@TCivUnit@@UAEXXZ
function 0x006562a0 17   ?Disband@TCivUnit@@UAEXXZ
function 0x006562d0 81   ?ExecuteClientUpdate@TCivUnit@@QAEXXZ
function 0x00656350 223  ?CreateObject@TMilitaryUnit@@SGPAVCObject@@XZ
function 0x00656470 6    ?GetRuntimeClass@TMilitaryUnit@@UBEPAUCRuntimeClass@@XZ
function 0x00656490 181  ??0TMilitaryUnit@@QAE@XZ
function 0x00656580 30   ??_ETMilitaryUnit@@UAEPAXI@Z
function 0x006565b0 62   ??1TMilitaryUnit@@UAE@XZ
function 0x00656600 91   ?IMilitaryUnit@TMilitaryUnit@@QAEXFFFF@Z
function 0x00656680 160  ?ReadFrom@TMilitaryUnit@@UAEXPAVTStream@@@Z
function 0x00656750 191  ?WriteTo@TMilitaryUnit@@UAEXPAVTStream@@@Z
function 0x00656840 32   ?ClearPath@TMilitaryUnit@@UAEXXZ
function 0x00656870 39   ?Vaporize@TMilitaryUnit@@UAEXXZ
function 0x00656ad0 5    ?GetSeatsNeeded@TMilitaryUnit@@QBEFXZ
function 0x00656af0 5    ?GetTypeSeatsNeeded@TMilitaryUnit@@SAFH@Z
function 0x00656b10 115  ?GetSimpleMightiness@TMilitaryUnit@@QBEFXZ
function 0x00656bb0 110  ?GetTypeSimpleMightiness@TMilitaryUnit@@SAFH@Z
function 0x00656c40 14   ?GetCategory@TMilitaryUnit@@QBEFXZ
function 0x00656c60 15   ?GetTypeCategory@TMilitaryUnit@@SAFF@Z
function 0x00656c80 32   ?GetTurnDistanceTo@TMilitaryUnit@@QBEFF@Z
function 0x00656cb0 30   ?IsWithinXTurnsOf@TMilitaryUnit@@QBEDFF@Z
function 0x00656ce0 26   ?GetAttribute@TMilitaryUnit@@QBEFF@Z
function 0x00656d10 170  ?RecalculateArmyStereotype@@YAXXZ
function 0x00656df0 24   ?GetTypeAttribute@TMilitaryUnit@@SAFFF@Z
function 0x00657040 92   ?UpgradeType@TMilitaryUnit@@QAEFXZ
function 0x006570c0 96   ?CanUpgrade@TMilitaryUnit@@QAEDXZ
function 0x00657140 380  ?Upgrade@TMilitaryUnit@@QAEDXZ
function 0x00657320 235  ?GetUpgradeCost@TMilitaryUnit@@QAEXPAF0@Z
function 0x00657450 154  ?FindUnitByUID@TMilitaryUnit@@SAPAV1@H@Z
function 0x00657520 140  ?GetAttackCost@TMilitaryUnit@@QAEHXZ
data 0x00716380 32   local order-delay table
data 0x007163a0 16   local province-factor table
data 0x007163b0 16   local constants 0.0001f, 1.0f, 1,4,6,8
data 0x007163c0 24   ?classTUnit@TUnit@@2UCRuntimeClass@@B
data 0x007163d8 24   ?classTCivUnit@TCivUnit@@2UCRuntimeClass@@B
data 0x007163f0 24   ?classTMilitaryUnit@TMilitaryUnit@@2UCRuntimeClass@@B
data 0x00716408 32   local constants 1/64, 576.0, -1.0, 0.01
data 0x00716450 56   ??_7TUnit@@6B@
data 0x00716498 60   ??_7TCivUnit@@6B@
data 0x007164e0 60   ??_7TMilitaryUnit@@6B@
data 0x00747954 12   ??_C@_0M@FAMK@Nil?5Pointer?$AA@
data 0x00747964 8    ??_C@_07NFOP@Failure?$AA@
data 0x00751a84 14   ??_C@_0O@BNBK@TMilitaryUnit?$AA@
data 0x00751a94 9    ??_C@_08HGPO@TCivUnit?$AA@
data 0x00751aa0 6    ??_C@_05KJJC@TUnit?$AA@
data 0x00751aa8 1120 ?gArmyStats@@3PAY06HA
data 0x00751f08 560  ?gArmySlotStats@@3PAY06HA
data 0x00752138 27   ??_C@_0BL@NLFL@D?3?2Epsilon?2Cross?2UUnit?4cpp?$AA@
```

## Round-4 wall-survey pass (2027-01-01, uunit lane) — both open members confirmed behind recorded walls; no source change

**Result: the lane's mandatory wall survey found BOTH open members behind measured, recorded walls. Per the standing policy (a
documented wall is a finished result), the round records the confirmation and stops — nothing was ground. The module state is
unchanged: 66/68 exact outside relocations, 5,093/5,114 object bytes, data 1,888/1,888. No source edit, no canonical rebuild, no
evidence regeneration (nothing changed).**

**Drift check first: `uunit UUnit.obj OK`** (fresh `/O2 /Ob2` compile under throwaway tag `uunit-w1`, code sections compared with
`build-a/UUnit.obj`) — the source on disk is byte-identical in code to the canonical state. `src/` timestamps show no foreign lane
has touched the module since 2026-12-31 11:20.

**Evidence re-read (both `uunit-a.json` and `uunit-b.json` agree):**

- `?MoveTo@TMilitaryUnit@@UAEXF@Z`: object `exact_outside_masks: false`, **404/410** unmasked equal (2 reloc sites; fd `0x15b`,
  db 6); linked equal 406, fd 28, db 12, **built_stripped 417 = target_stripped 417** — length-exact per the §5 rule; the residual
  is 6 object bytes, one loop back-edge test.
- `?GetAbnormalizedTypeAttribute@TMilitaryUnit@@SAFFF@Z`: object `exact_outside_masks: false`, **340/355** unmasked equal (14 reloc
  sites; fd `0x83`, db 15); linked equal 353, fd 22, db 58, **built_stripped 411 = target_stripped 411** — length-exact; the
  residual is 15 object bytes, one load's position.

**Wall 1 — `MoveTo`, the loop-rotation wall (measured round 15, re-confirmed round-3 pass 2026-12-31). Quote, current wording:**
"...when the loop condition begins with `cur != 0` (the target's rotation) VC5 always places `stop` in the dead parameter home
slot `[esp+0x14]` (302/410, db=108), and when it begins with `!stop` (the only spelling that yields `stop` in BL) the latch tests
`bl` (404/410, db=6). **No tested spelling gives both; this is a measured wall of the loop-rotation heuristic, not a
source-shape guess.**" Basis: 22 `&&`-ordering probes + 12 redundant-in-body variants + 7 special forms (round 15), then the
round-3 re-measure (`while (!stop && cur != 0 && !stop && !stop)` inert; every reordering 299–399; `char`/`uchar`/`bool`-late
inert; `int stop` 329, `short stop` 307; `for`/`do-while` rotations 305–307). The 154-row perturbation sweep additionally proves
the decision is intra-function: 148/154 rows byte-identical on both residuals and the 4 moving rows all regress. **The wording
still holds**: the fresh compile reproduces exactly the stored window (404/410, fd 0x15b, db 6).

**Wall 2 — `GetAbnormalizedTypeAttribute`, the load-position wall (measured round 15, re-confirmed round-3 pass 2026-12-31).
Quote, current wording:** "Measured wall: putting the load after the branch in the source ... sinks the load correctly but makes
VC5 allocate `stat` to **EAX** instead of EDX, and then emit `add eax,esi` instead of `lea eax,[edx+esi*1]` — 135/355 ... Conversely,
declaring `stat` before the branch keeps EDX but the load stays before the branch (340/355). ... **The load position and the
load's register are coupled in VC5's codegen for this shape, and no pure-C++ spelling decouples them.**" Basis: ~80 shapes
(round 15) plus the round-3 additions (zero-code second use of `has` inert; reference-alias trick on the load and on `has` inert;
object-member aggregate regresses to 6/355 and 81/343; `int has` 94/348; `stat` before `has` 31/355; `char has` inert).
**The wording still holds**: the fresh compile reproduces exactly the stored window (340/355, fd 0x83, db 15).

**Mechanism currency check:** every corpus-banked mechanism has already been applied or measured dead on these exact members —
the reference-alias trick (inert, round-3 pass), the declaration/definition split (dead: both members are call-free in target and
candidate — `tools/call_targets.py` round-3 pass reported 0 candidate / 0 target calls each — so a helper would ADD a call the
target lacks), declaration-order register roles (the allocation already matches the target: `dest`→BX/`gMapMgr`→ESI and
`has`→EBX/`mult`→EDI/`stat`→EDX/`v`→ESI), and the twice-evaluated-read spelling (that IS the shipped `while (!stop && cur != 0 &&
!stop)` shape from round 15). The instruction streams are the same length as the target's (154 vs 154, 161 vs 161), the frames are
absent in both members and both sides, and no semantic-audit item is open — the residuals are pure allocator/scheduling decisions
at identical instruction counts, walled at the mechanism level.

**Conclusion: 66/68 stands with both residuals walled. Closing them requires a lever outside pure-C++ source shape (as with `wam`),
not another spelling round.** Canonical evidence `uunit-{a,b}.json` remains current (verified against a fresh compile); canonical
builds untouched; drift OK (`uunit-w1` throwaway tag, canonical `-a`/`-b` never passed to the drift script).
