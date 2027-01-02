# UOcean.obj module result (private)

Status: **partial** — module is structurally complete (all 139 code members and all 16 file-backed data rows present and accounted for; 12 BSS symbols defined in source but not byte rows), and every data row matches the pinned image outside relocation masks (95/95 unmasked bytes equal; 9/16 exact outside relocations, 6 raw exact, vtables fully pointer-masked). Code: **107/139** members are identical outside object relocation sites (`exact_outside_relocations`; 8,468/17,774 unmasked bytes equal, 2,689 relocation bytes, the 2027-01-01 final-convention semantics — full target window per member). 32 code members remain byte-different in the object. Round 35 **closed `?CalculateYourGeometry@TZone` and `?NameThyself@TPortZone`** (see the round 35 section): the decoded CalculateYourGeometry assigns the zone's sea-code (`field4_ = (Rand76634C()&3) + class*4`, class from neighbour count/mutual adjacency/provinces with clamps — the old `field48_` writes were a wrong guess), the shared `Rand76634C` shift is logical (`(int)((unsigned)g >> 12)`), and the TPortZone NameThyself names the port from its owner-country record (`table_[field4c_].field16` → record at `gMapMgr + idx*212 + 0x18`, name at +0xd0) through the round-11 CGameStr machinery with a 4-arg `H_5fa930` (both target sites clean 0x10; TZone's "count byte 3" is a frame slot, not a fifth push). Earlier: Round 34 closed `?GetZoneAt` and `?Free@TOcean`, Round 33 **closed `?ForgetForce@TOcean` and `?CommitForce@TOcean`** (see the round 33 section): the shared decode is the ReconsiderFocusIngot scan-and-show idiom (`int c` + `(char)(1 << (short)c)` byte mask + `goto call` tail), a named-short cross-call compare spelled getter-first (`cmp ax,di`), and — for CommitForce — the `TOcean *o = this;` pad-spill prologue and the semantic correction that the node scan compares the force's ZONE, not `this`. Earlier: Round 28 closed `?LightUp@TZone` (the "game helper" was CRT realloc; the neighbour element is read twice), Round 29 closed `?AssembleUIForce@TOcean` and `?SetNumSeaZones@TOcean`, Round 31 closed `?NameSeasAtRandom` and both `Add@?$set@` members, Round 32 moved `?BuildPort` (five semantic fixes; walled W-BP1..W-BP4).

## File inventory

Module tree `.local/m5/modules/uocean/`:
- `src/decls.h` — private declarations: shared base/event/manager declarations (from the project UNewspaper template) plus UOcean's `stretch<T>`, `set<T>`, `TZone`, `TPortZone`, `TOcean`, `Province`/`MapEntry`/`TMapMgr`, `TNode`, and external helper/class stand-ins
- `src/UOcean.cpp` — candidate definitions in target code order: 3 leading file-scope initializers, all 127 mapped/extra functions in UOcean order, and 9 trailing file-scope initializers; defines file-backed `seaDistCount`/`fixer` and BSS `gOceanMgr`/`seaCount`/`seaDistances`/`TZone::fFirst`
- `src/host.cpp` — private host-link definitions/stubs for external classes/helpers and `main`; no candidate code compared
- `compile.sh`, `build.sh` — isolated `D:\uocn\` staging (`/mnt/c/Temp/openimp2/src-d/uocn/`), `D:\uocn\tmp` temp, tags `uocn-a` / `uocn-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`, host link `nafxcw.lib winmm.lib user32.lib`
- `members.py`, `members.json` — 155 rows: 3 leading + 9 trailing initializer helpers (with `from` locators), 127 code functions (including the unlisted virtual helper `?PickAdjacentFreeTile@TZone@@UAEFF@Z` at `0x5ad820`), and 16 data rows
- `build-a/`, `build-b/` — copied build outputs (`UOcean.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs)

Evidence (`.local/evidence/`):
- `modules/uocn-a.json`, `modules/uocn-a-public.json`, `modules/uocn-b.json`, `modules/uocn-b-public.json`
- `.local/evidence/modules/reports-uocn-a/` (155 reports), `.local/evidence/modules/reports-uocn-b/` (155 reports)
- `modules/input_audit_uocn_private.json`, `modules/input_audit_uocn_public.json`

## Placement and reconstructed source shapes

- UOcean code follows the UNewspaper region: first UOcean code is `0x5ab570` (first of three leading compiler initializers), first named function `?AdjacentTile@@YAFFF@Z` at `0x5ab600`; last mapped named code is `?OverStretch@?$stretch@PAUProvince@@@@QAEXI@Z` at `0x5b2070` (94 B), followed by the nine trailing initializers `0x5b20f0..0x5b2250`. `units.py`'s `shift 0xb270` is a mixture of earlier/later layout clusters and is not a constant placement for this unit; actual names were aligned in source order against the `functions.csv` entries (`0x5ab600..0x5b20ce`), including the target-only unlisted helper `0x5ad820` (`PickAdjacentFreeTile`, virtual slot 22) not present in the January map.
- TZone layout (0x4c): `TObject` base, `+0x04 short`, `CStr255` at `+0x08`, fields through `+0x18`, linked-list pointers `+0x1c/+0x20`, `set<TZone*>` at `+0x28`, `set<Province*>` at `+0x38`, light distance at `+0x48`. TPortZone (0x50) adds `+0x4c short tile`. TOcean (0x18): count `+0x04`, zone array `+0x08`, force count `+0x0c`, force-data array `+0x10`, current force `+0x14`.
- Templates: `stretch<T>` has vptr + `data_`/`capacity_`/`count_` at +4/+8/+0xc, virtual `Add`, and `OverStretch`; `set<T> : stretch<T>` overrides `Add` with duplicate check. `set`/`stretch` COMDAT destructors, `stretch::Add` (both pointer types), and `OverStretch<Province*>` match exactly; `set::Add` for both types differs in loop/allocator codegen.
- Data rows: 3 runtime-class records (`0x7076a0/0x7076b8/0x7076d0`), 7 vtables (`0x707770..0x707870`: TZone 100 B, four 4-byte template vtables, TPortZone 100 B, TOcean 40 B), strings/ints (`TOcean` @ `0x74d6f0`, `TPortZone` @ `0x74d6f8`, `seaDistCount` = -1 @ `0x74d704`, `fixer` = -1 @ `0x74d708`, `TZone` @ `0x74d714`, `D:\Epsilon\Cross\UOcean.cpp` @ `0x74d71c`). `gOceanMgr`, `seaCount`, `seaDistances`, `TZone::fFirst` are BSS (defined, not data rows); target `0x74d70c` holds the unnamed file-backed static step 7.
- Source note: the current candidate is a substantially aligned reconstruction; many large methods use simplified external helper stand-ins and source shapes that differ from target scheduling/register allocation. The 54 residual code mismatches are listed by name below; data is complete.

## Member table (155 rows: 139 code + 16 data)

| # | name | entry | size | kind | object result | linked address / result |
|---|------|-------|------|------|---------------|-------------------------|
| 1 | `_$E157` | 0x005ab570 | 21 | code | exact outside reloc | 004021a0 / diff |
| 2 | `_$E160` | 0x005ab5a0 | 21 | code | exact outside reloc | 004021d0 / diff |
| 3 | `_$E163` | 0x005ab5d0 | 30 | code | exact outside reloc | 00402200 / diff |
| 4 | `?AdjacentTile@@YAFFF@Z` | 0x005ab600 | 205 | code | exact outside reloc | 00402230 / diff |
| 5 | `?IndiscriminateAdjacentTile@@YAFFF@Z` | 0x005ab710 | 178 | code | exact outside reloc | 00402340 / diff |
| 6 | `?AdjacentRowCol@@YADAAH0H@Z` | 0x005ab800 | 171 | code | exact outside reloc | 00402430 / diff |
| 7 | `?IsLegalTile@@YADF@Z` | 0x005ab8e0 | 25 | code | raw exact | 00402510 / exact |
| 8 | `?CreateObject@TZone@@SGPAVCObject@@XZ` | 0x005ab910 | 87 | code | exact outside reloc | 00402540 / diff |
| 9 | `?GetRuntimeClass@TZone@@UBEPAUCRuntimeClass@@XZ` | 0x005ab990 | 6 | code | exact outside reloc | 004025e0 / diff |
| 10 | `??0TZone@@QAE@XZ` | 0x005ab9b0 | 225 | code | diff (96/157 unmasked) | 00402600 / diff |
| 11 | `?IsSeaZone@TZone@@UBEDXZ` | 0x005abae0 | 3 | code | raw exact | 00402880 / exact |
| 12 | `?IsPortZone@TZone@@UBEDXZ` | 0x005abb00 | 3 | code | raw exact | 004028a0 / exact |
| 13 | `?IsProvincial@TZone@@UBEDXZ` | 0x005abb20 | 3 | code | raw exact | 004028c0 / exact |
| 14 | `?IsFriendlyWith@TZone@@UBEDF@Z` | 0x005abb40 | 5 | code | raw exact | 004028e0 / exact |
| 15 | `?IsEnemyOf@TZone@@UBEDF@Z` | 0x005abb60 | 5 | code | raw exact | 00402900 / exact |
| 16 | `?CanBeTargetOf@TZone@@UBEDPAVTTaskForce@@@Z` | 0x005abb80 | 12 | code | raw exact | 00402920 / exact |
| 17 | `??1?$set@PAVTZone@@@@QAE@XZ` | 0x005abba0 | 23 | code | exact outside reloc | 00402820 / diff |
| 18 | `??1?$set@PAUProvince@@@@QAE@XZ` | 0x005abbd0 | 23 | code | exact outside reloc | 00402850 / diff |
| 19 | `?IZone@TZone@@QAEXXZ` | 0x005abc00 | 1 | code | raw exact | 00402940 / exact |
| 20 | `?Free@TZone@@UAEXXZ` | 0x005abc20 | 65 | code | exact outside reloc | 00402960 / diff |
| 21 | `?Vanish@TZone@@QAEXXZ` | 0x005abc90 | 54 | code | exact outside reloc | 004029d0 / diff |
| 22 | `?ReadFrom@TZone@@UAEXPAVTStream@@@Z` | 0x005abce0 | 240 | code | exact outside reloc | 00402a20 / diff |
| 23 | `?WriteTo@TZone@@UAEXPAVTStream@@@Z` | 0x005abe10 | 137 | code | exact outside reloc | 00402b50 / diff |
| 24 | `?GetName@TZone@@UBEXAAVCStr255@@@Z` | 0x005abed0 | 16 | code | exact outside reloc | 00402c10 / diff |
| 25 | `?GetNameWithCode@TZone@@UBEXAAVCStr255@@@Z` | 0x005abef0 | 16 | code | exact outside reloc | 00402c30 / diff |
| 26 | `?GetIndex@TZone@@QBEFXZ` | 0x005abf10 | 14 | code | raw exact | 00402c50 / exact |
| 27 | `?GetLast@TZone@@SAPAV1@XZ` | 0x005abf30 | 23 | code | exact outside reloc | 00402c70 / diff |
| 28 | `?GetNth@TZone@@SAPAV1@F@Z` | 0x005abf60 | 47 | code | exact outside reloc | 00402ca0 / diff |
| 29 | `?ExposeTo@TZone@@QAEXHVCStr255@@@Z` | 0x005abfa0 | 309 | code | diff (6/261 unmasked) | 004030a0 / diff |
| 30 | `?ExposeNeighborsTo@TZone@@QAEXHVCStr255@@@Z` | 0x005ac130 | 466 | code | diff (21/398 unmasked) | 00403260 / diff |
| 31 | `?GetStrategicValue@TZone@@QAEJXZ` | 0x005ac390 | 325 | code | diff (4/301 unmasked) | 00403480 / diff |
| 32 | `?AddNeighbor@TZone@@QAEXPAV1@@Z` | 0x005ac540 | 16 | code | raw exact | 00402ce0 / exact |
| 33 | `?HasNeighbor@TZone@@QAEDPAV1@@Z` | 0x005ac560 | 81 | code | raw exact | 00402d00 / exact |
| 34 | `?AddNeighbor@TZone@@QAEXPAUProvince@@@Z` | 0x005ac5e0 | 16 | code | raw exact | 00402d80 / exact |
| 35 | `?HasNeighbor@TZone@@QAEDPAUProvince@@@Z` | 0x005ac600 | 81 | code | raw exact | 00402da0 / exact |
| 36 | `?HasNeighbor@TZone@@QAEDF@Z` | 0x005ac680 | 102 | code | exact outside reloc | 00402e20 / diff |
| 37 | `?IsAdjacentToCountry@TZone@@QBEDF@Z` | 0x005ac710 | 73 | code | raw exact | 00402eb0 / exact |
| 38 | `?IsAdjacentToOldWorld@TZone@@QBEDXZ` | 0x005ac780 | 96 | code | exact outside reloc | 00402f20 / diff |
| 39 | `?IsAdjacentToNewWorld@TZone@@QBEDXZ` | 0x005ac800 | 96 | code | exact outside reloc | 00402fa0 / diff |
| 40 | `?IsVisibleToCountry@TZone@@QBEHF@Z` | 0x005ac880 | 84 | code | exact outside reloc | 00403020 / diff |
| 41 | `?CalculateYourGeometry@TZone@@QAEXXZ` | 0x005ac900 | 217 | code | diff (12/217 unmasked) | 00403560 / diff |
| 42 | `?NameThyself@TZone@@UAEXPADPBD@Z` | 0x005aca20 | 681 | code | diff (47/549 unmasked) | 00403650 / diff |
| 43 | `?SetPoliticalIndex@TZone@@QAEXFF@Z` | 0x005acd80 | 140 | code | exact outside reloc | 004039e0 / diff |
| 44 | `?OccupyBy@TZone@@QAEXF@Z` | 0x005ace40 | 411 | code | diff (12/359 unmasked) | 00403aa0 / diff |
| 45 | `?PickIngotTileRadially@TZone@@UBEFXZ` | 0x005ad050 | 369 | code | diff (32/345 unmasked) | 00403c80 / diff |
| 46 | `?PickIngotTile@TZone@@UAEFXZ` | 0x005ad230 | 416 | code | diff (34/388 unmasked) | 00403e10 / diff |
| 47 | `?PickPennantIngotTile@TZone@@UBEFXZ` | 0x005ad440 | 417 | code | diff (15/389 unmasked) | 00403f40 / diff |
| 48 | `?ITScore@@YAHHPAVTZone@@PAUProvince@@@Z` | 0x005ad660 | 343 | code | diff (7/303 unmasked) | 00404060 / diff |
| 49 | `?PickAdjacentFreeTile@TZone@@UAEFF@Z` | 0x005ad820 | 382 | code | diff (4/358 unmasked) | 00404240 / diff |
| 50 | `?PickInvasionIngotTile@TZone@@UAEFPAUProvince@@@Z` | 0x005ada00 | 558 | code | diff (9/510 unmasked) | 004043b0 / diff |
| 51 | `?ReconsiderFocusIngot@TZone@@QAEXXZ` | 0x005adcc0 | 128 | code | exact outside reloc | 00407720 / diff |
| 52 | `?ShowFocusIngot@TZone@@UAEXD@Z` | 0x005add60 | 328 | code | diff (7/280 unmasked) | 004077c0 / diff |
| 53 | `?GetNavalAuthority@TZone@@QAEXAAVCStr255@@F@Z` | 0x005adf10 | 502 | code | diff (25/438 unmasked) | 00407970 / diff |
| 54 | `?GetSeniorOfficerOf@TZone@@QBEPAVTAdmiral@@H@Z` | 0x005ae190 | 78 | code | exact outside reloc | 00407af0 / diff |
| 55 | `?AssembleTaskForce@TZone@@QAEPAVTTaskForce@@F@Z` | 0x005ae200 | 216 | code | exact outside reloc | 00407b60 / diff |
| 56 | `?HasFreeShipsOfPlayer@TZone@@QBEDHD@Z` | 0x005ae320 | 122 | code | diff (101/110 unmasked) | 00407c90 / diff |
| 57 | `?LightUp@TZone@@QAEXFD@Z` | 0x005ae3c0 | 280 | code | diff (13/276 unmasked) | 00407d30 / diff |
| 58 | `?DimAll@TZone@@SAXXZ` | 0x005ae530 | 47 | code | diff (38/39 unmasked) | 004050c0 / diff |
| 59 | `?GetSafestNearbyZoneFor@TZone@@QBEPAV1@F@Z` | 0x005ae570 | 199 | code | diff (182/183 unmasked) | 00405100 / diff |
| 60 | `?LightDistanceRecursive@TZone@@QAEXF@Z` | 0x005ae680 | 93 | code | exact outside reloc | 00405210 / diff |
| 61 | `?GetDistanceTo@TZone@@QAEFPAV1@@Z` | 0x005ae700 | 432 | code | diff (10/352 unmasked) | 00405290 / diff |
| 62 | `?GetEnemyStrengthAssessmentVs@TZone@@QBEHF@Z` | 0x005ae920 | 84 | code | exact outside reloc | 00405470 / diff |
| 63 | `?IsPatrolledBy@TZone@@QBEDH@Z` | 0x005ae9a0 | 97 | code | exact outside reloc | 004054f0 / diff |
| 64 | `?GetPatrolMask@TZone@@QBEHXZ` | 0x005aea30 | 84 | code | exact outside reloc | 00405580 / diff |
| 65 | `?IsEnemyControlled@TZone@@QBEDH@Z` | 0x005aeab0 | 159 | code | exact outside reloc | 00405600 / diff |
| 66 | `?CreateObject@TPortZone@@SGPAVCObject@@XZ` | 0x005aeb80 | 86 | code | exact outside reloc | 00404610 / diff |
| 67 | `?IsSeaZone@TPortZone@@UBEDXZ` | 0x005aec00 | 3 | code | raw exact | 00404840 / exact |
| 68 | `?IsPortZone@TPortZone@@UBEDXZ` | 0x005aec20 | 3 | code | raw exact | 00404860 / exact |
| 69 | `?IsProvincial@TPortZone@@UBEDXZ` | 0x005aec40 | 3 | code | raw exact | 00404880 / exact |
| 70 | `?GetRuntimeClass@TPortZone@@UBEPAUCRuntimeClass@@XZ` | 0x005aec60 | 6 | code | exact outside reloc | 004047a0 / diff |
| 71 | `??0TPortZone@@QAE@XZ` | 0x005aec80 | 24 | code | exact outside reloc | 004047c0 / diff |
| 72 | `??_GTPortZone@@UAEPAXI@Z` | 0x005aecb0 | 30 | code | exact outside reloc | 00404690 / diff |
| 73 | `??1TPortZone@@UAE@XZ` | 0x005aece0 | 171 | code | exact outside reloc | 004046c0 / diff |
| 74 | `??0TPortZone@@QAE@H@Z` | 0x005aedc0 | 62 | code | exact outside reloc | 004047f0 / diff |
| 75 | `?ReadFrom@TPortZone@@UAEXPAVTStream@@@Z` | 0x005aee10 | 32 | code | exact outside reloc | 004048a0 / diff |
| 76 | `?WriteTo@TPortZone@@UAEXPAVTStream@@@Z` | 0x005aee40 | 32 | code | exact outside reloc | 004048d0 / diff |
| 77 | `?NameThyself@TPortZone@@UAEXPADPBD@Z` | 0x005aee70 | 231 | code | diff (10/227 unmasked) | 00404900 / diff |
| 78 | `?AttachNeighbors@TPortZone@@QAEXXZ` | 0x005aefa0 | 74 | code | diff (20/66 unmasked) | 00404930 / diff |
| 79 | `?DetachNeighbors@TPortZone@@QAEXXZ` | 0x005af010 | 1 | code | raw exact | 004049a0 / exact |
| 80 | `?Free@TPortZone@@UAEXXZ` | 0x005af030 | 127 | code | exact outside reloc | 004049c0 / diff |
| 81 | `?IsFriendlyWith@TPortZone@@UBEDF@Z` | 0x005af0d0 | 37 | code | exact outside reloc | 00404a60 / diff |
| 82 | `?IsEnemyOf@TPortZone@@UBEDF@Z` | 0x005af110 | 42 | code | exact outside reloc | 00404aa0 / diff |
| 83 | `?GetOwner@TPortZone@@QBEFXZ` | 0x005af150 | 23 | code | exact outside reloc | 00404ae0 / diff |
| 84 | `?GetOriginalOwner@TPortZone@@QBEFXZ` | 0x005af180 | 23 | code | exact outside reloc | 00404b10 / diff |
| 85 | `?GetPortAt@TPortZone@@SAPAV1@F@Z` | 0x005af1b0 | 105 | code | exact outside reloc | 00404b40 / diff |
| 86 | `?GetFirstPort@TPortZone@@SAPAV1@XZ` | 0x005af240 | 38 | code | exact outside reloc | 00404bd0 / diff |
| 87 | `?GetLastPort@TPortZone@@SAPAV1@XZ` | 0x005af280 | 84 | code | exact outside reloc | 00404c10 / diff |
| 88 | `?GetNextPort@TPortZone@@QBEPAV1@XZ` | 0x005af300 | 35 | code | exact outside reloc | 00404c90 / diff |
| 89 | `?GetPrevPort@TPortZone@@QBEPAV1@XZ` | 0x005af340 | 35 | code | exact outside reloc | 00404cd0 / diff |
| 90 | `?CanBeTargetOf@TPortZone@@UBEDPAVTTaskForce@@@Z` | 0x005af380 | 82 | code | diff (25/70 unmasked) | 00404d10 / diff |
| 91 | `?PickIngotTile@TPortZone@@UAEFXZ` | 0x005af400 | 525 | code | diff (32/481 unmasked) | 00404d80 / diff |
| 92 | `?CreateObject@TOcean@@SGPAVCObject@@XZ` | 0x005af6a0 | 43 | code | exact outside reloc | 00404fb0 / diff |
| 93 | `??_GTOcean@@UAEPAXI@Z` | 0x005af6e0 | 30 | code | exact outside reloc | 00405040 / diff |
| 94 | `??1TOcean@@UAE@XZ` | 0x005af710 | 7 | code | exact outside reloc | 00405070 / diff |
| 95 | `?GetRuntimeClass@TOcean@@UBEPAUCRuntimeClass@@XZ` | 0x005af730 | 6 | code | exact outside reloc | 00404ff0 / diff |
| 96 | `?IOcean@TOcean@@QAEXXZ` | 0x005af750 | 21 | code | exact outside reloc | 00405090 / diff |
| 97 | `?Free@TOcean@@UAEXXZ` | 0x005af780 | 264 | code | diff (14/200 unmasked) | 004056d0 / diff |
| 98 | `?ReadFrom@TOcean@@UAEXPAVTStream@@@Z` | 0x005af8e0 | 798 | code | diff (26/686 unmasked) | 00405850 / diff |
| 99 | `??1TZone@@UAE@XZ` | 0x005afcd0 | 171 | code | exact outside reloc | 00405c00 / diff |
| 100 | `??_ETZone@@UAEPAXI@Z` | 0x005afdb0 | 80 | code | exact outside reloc | 00405ce0 / diff |
| 101 | `?WriteTo@TOcean@@UAEXPAVTStream@@@Z` | 0x005afe20 | 432 | code | diff (18/388 unmasked) | 00405d50 / diff |
| 102 | `?depthfill@@YAHPAF@Z` | 0x005b0040 | 211 | code | exact outside reloc | 00405f60 / diff |
| 103 | `?bestcenter@@YAHPAFF@Z` | 0x005b0160 | 306 | code | diff (36/290 unmasked) | 00406080 / diff |
| 104 | `?SetNumSeaZones@TOcean@@QAEXF@Z` | 0x005b02f0 | 453 | code | exact outside reloc | 004061e0 / diff |
| 105 | `?UpdateOccupants@TOcean@@QAEXXZ` | 0x005b0540 | 668 | code | diff (27/576 unmasked) | 00406430 / diff |
| 106 | `?NameSeasAtRandom@TOcean@@QAEXXZ` | 0x005b0890 | 169 | code | diff (14/145 unmasked) | 00406700 / diff |
| 107 | `?Sea@TOcean@@QAEPAVTZone@@F@Z` | 0x005b0970 | 23 | code | raw exact | 00406880 / exact |
| 108 | `?Seath@TOcean@@QAEPAVTZone@@F@Z` | 0x005b09a0 | 20 | code | raw exact | 004068b0 / exact |
| 109 | `?GetProvinceAt@TOcean@@QBEPAUProvince@@F@Z` | 0x005b09d0 | 53 | code | exact outside reloc | 004068e0 / diff |
| 110 | `?GetZoneAt@TOcean@@QAEPAVTZone@@F_N@Z` | 0x005b0a20 | 213 | code | diff (7/189 unmasked) | 00406930 / diff |
| 111 | `?GetPortZone@TOcean@@QBEPAVTPortZone@@PAVTCity@@@Z` | 0x005b0b40 | 118 | code | exact outside reloc | 00406a20 / diff |
| 112 | `?GetPortZone@TOcean@@QBEPAVTPortZone@@F@Z` | 0x005b0be0 | 114 | code | exact outside reloc | 00406ac0 / diff |
| 113 | `?BuildPort@TOcean@@QAEXF@Z` | 0x005b0c80 | 700 | code | diff (38/576 unmasked) | 00406b60 / diff |
| 114 | `?GetRiverExit@TOcean@@QBEFFPAH@Z` | 0x005b0ff0 | 393 | code | diff (21/393 unmasked) | 00406f70 / diff |
| 115 | `?RiverFlowsThroughForeigner@TOcean@@QBEDF@Z` | 0x005b11f0 | 436 | code | diff (17/436 unmasked) | 00406f90 / diff |
| 116 | `?EnumerateBeaches@TOcean@@QAEXXZ` | 0x005b1420 | 331 | code | diff (10/319 unmasked) | 00406fb0 / diff |
| 117 | `?EnumerateConnections@TOcean@@QAEXXZ` | 0x005b15d0 | 580 | code | diff (21/552 unmasked) | 00407110 / diff |
| 118 | `?NukePort@TOcean@@QAEXF@Z` | 0x005b18c0 | 114 | code | diff (72/94 unmasked) | 004072c0 / diff |
| 119 | `?CommitForce@TOcean@@QAEXPAVTTaskForce@@@Z` | 0x005b1960 | 209 | code | diff (7/173 unmasked) | 00407350 / diff |
| 120 | `?ForgetForce@TOcean@@QAEXPAVTTaskForce@@@Z` | 0x005b1a80 | 187 | code | diff (28/171 unmasked) | 00407460 / diff |
| 121 | `?GetDialog@TOcean@@QAEPAVTOceanDialog@@XZ` | 0x005b1b70 | 22 | code | exact outside reloc | 00407530 / diff |
| 122 | `?GetAverageSeaZoneValue@TOcean@@QAEJXZ` | 0x005b1ba0 | 43 | code | exact outside reloc | 00407560 / diff |
| 123 | `?GetSeaZoneAdjacentTo@TOcean@@QAEPAVTZone@@J@Z` | 0x005b1be0 | 95 | code | exact outside reloc | 004075a0 / diff |
| 124 | `?AssembleUIForce@TOcean@@QAEPAVTTaskForce@@PAVTZone@@@Z` | 0x005b1c60 | 116 | code | exact outside reloc | 00407620 / diff |
| 125 | `?GetLandPortAt@TOcean@@QBEPAVTPort@@H@Z` | 0x005b1d00 | 75 | code | diff (24/63 unmasked) | 004076b0 / diff |
| 126 | `?Add@?$set@PAVTZone@@@@UAEABQAVTZone@@PAV2@@Z` | 0x005b1d70 | 167 | code | diff (14/159 unmasked) | 00407f70 / diff |
| 127 | `?Add@?$stretch@PAVTZone@@@@UAEABQAVTZone@@PAV2@@Z` | 0x005b1e50 | 124 | code | exact outside reloc | 00408060 / diff |
| 128 | `?Add@?$set@PAUProvince@@@@UAEABQAUProvince@@PAU2@@Z` | 0x005b1ef0 | 167 | code | diff (14/159 unmasked) | 00408150 / diff |
| 129 | `?Add@?$stretch@PAUProvince@@@@UAEABQAUProvince@@PAU2@@Z` | 0x005b1fd0 | 124 | code | exact outside reloc | 00408240 / diff |
| 130 | `?OverStretch@?$stretch@PAUProvince@@@@QAEXI@Z` | 0x005b2070 | 94 | code | exact outside reloc | 004082e0 / diff |
| 131 | `_$E168` | 0x005b20f0 | 13 | code | exact outside reloc | 00408360 / diff |
| 132 | `_$E171` | 0x005b2110 | 13 | code | exact outside reloc | 00408380 / diff |
| 133 | `_$E174` | 0x005b2130 | 23 | code | exact outside reloc | 004083a0 / diff |
| 134 | `_$E177` | 0x005b2160 | 23 | code | exact outside reloc | 004083d0 / diff |
| 135 | `_$E180` | 0x005b2190 | 30 | code | exact outside reloc | 00408400 / diff |
| 136 | `_$E183` | 0x005b21c0 | 21 | code | exact outside reloc | 00408430 / diff |
| 137 | `_$E186` | 0x005b21f0 | 21 | code | exact outside reloc | 00408460 / diff |
| 138 | `_$E189` | 0x005b2220 | 30 | code | exact outside reloc | 00408490 / diff |
| 139 | `_$E192` | 0x005b2250 | 11 | code | exact outside reloc | 004084c0 / diff |
| 140 | `?classTZone@TZone@@2UCRuntimeClass@@B` | 0x007076a0 | 24 | data | — | 00446000 / exact outside reloc |
| 141 | `?classTPortZone@TPortZone@@2UCRuntimeClass@@B` | 0x007076b8 | 24 | data | — | 00446018 / exact outside reloc |
| 142 | `?classTOcean@TOcean@@2UCRuntimeClass@@B` | 0x007076d0 | 24 | data | — | 00446030 / exact outside reloc |
| 143 | `??_7TZone@@6B@` | 0x00707770 | 100 | data | — | 00446078 / diff |
| 144 | `??_7?$set@PAUProvince@@@@6B@` | 0x007077e8 | 4 | data | — | 004460f0 / diff |
| 145 | `??_7?$set@PAVTZone@@@@6B@` | 0x007077ec | 4 | data | — | 004460f4 / diff |
| 146 | `??_7?$stretch@PAVTZone@@@@6B@` | 0x007077f0 | 4 | data | — | 00446128 / diff |
| 147 | `??_7?$stretch@PAUProvince@@@@6B@` | 0x007077f4 | 4 | data | — | 0044612c / diff |
| 148 | `??_7TPortZone@@6B@` | 0x007077f8 | 100 | data | — | 00446130 / diff |
| 149 | `??_7TOcean@@6B@` | 0x00707870 | 40 | data | — | 004461a8 / diff |
| 150 | `??_C@_06HFLK@TOcean?$AA@` | 0x0074d6f0 | 7 | data | — | 00450ff4 / exact |
| 151 | `??_C@_09BMIB@TPortZone?$AA@` | 0x0074d6f8 | 10 | data | — | 00450ffc / exact |
| 152 | `?seaDistCount@@3HA` | 0x0074d704 | 4 | data | — | 00450fe0 / exact |
| 153 | `?fixer@@3HA` | 0x0074d708 | 4 | data | — | 00450fe4 / exact |
| 154 | `??_C@_05EJBI@TZone?$AA@` | 0x0074d714 | 6 | data | — | 00451008 / exact |
| 155 | `??_C@_0BM@IGOL@D?3?2Epsilon?2Cross?2UOcean?4cpp?$AA@` | 0x0074d71c | 28 | data | — | 00451010 / exact |

## Round 3: restoration attempts and the unit-state boundary

- `?GetSafestNearbyZoneFor@TZone@@QBEPAV1@F@Z` — **still 1 byte off; restoration failed.** Six compiles tried: two `TTaskForce` declaration variations (unused member declaration, pad-array split), re-swapping the `&` operand order in the new context, swapping the `cnt`/`c` declaration order (this DID rotate `cnt`/`c` registers, +2 diffs, reverted), hoisting `bestZone` before `best` (+13 diffs, reverted), and dropping the `(unsigned char)` cast on `field10_`. The `test dl,al`/`test al,dl` choice does not respond to source order or harmless declaration changes; it sits in the back end's canonical form for a register-register `test`. Kept the round-1 spelling (`field10_ & mask`) so the function returns to exact if a future TU change re-flips the state.
- `?AssembleTaskForce@TZone` — unchanged at 40 bytes. The target allocates the raw `country` param to ebx and `c` to esi; ours swaps them. No source order tried moved the rotation.
- `?GetLastPort@TPortZone` (11), `?IsVisibleToCountry@TZone` (9) — no forward move; the alias-read register and the full-vs-byte return stores do not respond to the levers tried in round 2.
- `?LightUp@TZone` — target mapped from its own disassembly: the recursion passes a constant `flag = 0`, the filter is `z->IsSeaZone()` (slot 13), and the province loop writes through the growing `provinces_.operator[]` (inline OverStretch + count update), not `Get`. A source restructure on those lines improved 263→241 but shifted six round-1-exact members (`AdjacentTile`, `AdjacentRowCol`, `IndiscriminateAdjacentTile`, `GetProvinceAt`, `GetSeaZoneAdjacentTo`, `HasNeighbor(short)`) — the same unit-state perturbation mechanism — so the change was reverted. Future passes: attempt this restructure together with re-verification of the six, and budget for re-flipping them.
- Probed TU state with harmless member declarations on `TZone` and `TSimMgr` — both inert for the GetSafest encoding.

## Round 4: the thiscall-member wave

Seven more helpers were called with `this` in the target and are now members; every call site in eleven residual functions was
converted, closing `Free@TPortZone` (99→0) with zero perturbation of the other 86 exact members:
- `TMapMgr::H_553dc0(short, int)` — the map-marker setter (18 sites: SetPoliticalIndex, OccupyBy, UpdateOccupants, BuildPort, SetNumSeaZones, ShowFocusIngot, TPortZone::Free); prologue reads `[ecx+0x10]` (table_).
- `TMapMgr::H_555cc0(short, int)` — the political-index lookup (3 sites); same prologue proof.
- `TMapMgr::H_552d30()` — the tile-iterator step (6 sites); `mov esi,ecx; ... inc [esi+0x10]`.
- `TMapMgr::H_558e90(int, int)` — the expose-tile helper (2 sites); call site has `mov ecx,[gMapMgr]`.
- `void *__stdcall H_4fe730(int)` — kept as a free function but with `__stdcall` (target call is `push; call; pop` with no caller cleanup); GetLandPortAt 43→39.
- `set<T>::H_4d7790(int)` — a set member called on `neighbors_` (`mov ecx,esi` where esi = this+0x28), defined out-of-line with `#pragma auto_inline(off)` so /Ob2 keeps the call.
- `TSimMgr::H_5fb1b0(short)` (GetStrategicValue), `Province::H_54ad00()` (GetStrategicValue; the target loads the province into ecx), `TGlobalA704::H_5a03c0(int)` — TOcean::Free calls it with `this = gGlobalA704` and a `0` argument, `TTaskForce::H_59fa20` reverted — in our build ForgetForce's `this` home made the member form +21 bytes, kept the free cdecl form.
- `TTaskForce::H_59b210(TZone*, short)` / `H_59b2d0()` / `H_59c9a0(int)` / `H_59d870()` / `H_59b4a0(short)` — AssembleTaskForce's tail calls are all member calls on the freshly constructed `f` (unconditionally — the target has no `if (f)`: new-failure skips the block), and AssembleUIForce calls `field14_->H_59b4a0(short)` / `field14_->H_59c9a0(0)`.

Other results:
- `?CanBeTargetOf@TPortZone` 57→45 — the nested `bool ok` form with a single `||` condition (`fc == own || gSimMgr->H_5231e0(own, fc)`) reproduces the target's shared return blocks; remaining: eax/ecx role swap in the table access and `mov eax,1`/`xor eax,eax` full-width return stores.
- `?AssembleTaskForce` 40→30 — the tail now matches (thiscall chain on `f`); remaining: ebx/esi register homes for `country`/`c`.
- `?SetNumSeaZones` 134→107, `?ShowFocusIngot` 286→273, `?BuildPort` 595→578, `?UpdateOccupants` 600→588, `?PickIngotTileRadially` 322→312, `?PickIngotTile@TPortZone` 454→449, `?OccupyBy` 351→347, `?ExposeTo` 259→255, `?ExposeNeighborsTo` 381→377, `?GetLandPortAt` 43→39.
- `?GetSafestNearbyZoneFor` restoration re-probed (TTaskForce field-list restore keeping sizeof 0x34) — inert; state unchanged at 1 byte.
- `?GetStrategicValue` +3 (the `Province::H_54ad00` member call), `?SetPoliticalIndex` stays 20 (a named-local form for the `AdjacentTile` arguments gave 28, reverted), `?ForgetForce` stays 143 (member-call form +21, reverted to the free cdecl call).

## Round 5: systematic thiscall audit + CommitForce reconstruction

Audited every direct call in all 52 residual functions (target bytes: preceding `mov ecx,<receiver>`, callee `ret N` cleanup,
callee prologues). Findings:
- Every helper already converted in rounds 2-4 is confirmed __thiscall/member; `GetPlayerCountry` is called directly (non-virtual)
  at 19 sites and our build already matches (declared non-virtual).
- `CommitForce` was wrong beyond conventions: the target has **no force-null check and no early `force == field14_` return** — the
  equality test is the **tail** (`if (field14_ == force) field14_ = 0;`); it calls a new **`TTaskForce::H_59f8e0()`** member
  (marker cleanup reading `field30_` and `gMapMgr`), takes `z = force->zone_`, uses the double-`GetPlayerCountry` `int c` idiom,
  a byte mask, and a **this-comparing** node scan (`n->owner_ == this`, i.e. the ocean — not the zone), with the exit-block
  `show` store and a `goto` into `z->ShowFocusIngot(show)`. Rewritten: 179→166. Remaining: the `[esp+4]` this-spill slot,
  register homes, and member-call offsets.
- `TTaskForce` now has named fields (`zone_` 0x18, `field1c_` 0x1c, `field30_` 0x30) and `H_59f8e0()`; sizeof stays 0x34.
- Simplified bodies confirmed missing target calls (structural work for future rounds): `NameThyself` needs `H_553e80` +
  `H_66caa0` (the naming-table lookups), `NameSeasAtRandom` needs `H_6832c0` twice, `UpdateOccupants` needs `H_54ad00` and
  `TZone::H_59d9d0`, `GetNavalAuthority` needs `0x51efa0`/`0x4fd8d0`/`H_553e80`-family calls, `CommitForce`'s
  `0x6a72b0`-class wrappers are absent from our `BuildPort`. These are body reconstructions, not convention fixes.
- `H_5fb1b0` member call in GetStrategicValue and the Province::H_54ad00 member call are +3 net bytes in GetStrategicValue
  (kept: semantically correct, targets the right receivers).

## Round 6: structural reconstructions (NameSeasAtRandom, UpdateOccupants) + decode notes

- `?NameSeasAtRandom@TOcean@@QAEXXZ` (157→131): the target hashes the string pointer at `TMapMgr+0x7e00` (declared
  `char *pad7e00_`) with seed constant `0x6e616461` and step `hash = (hash >> 16) + hash*2 + (signed char)*p`, stores it in the
  unnamed RNG state `gRand76634C` (BSS 0x76634c, new module global), reseeds via `H_6832c0(0)` only when the hash is zero, sets
  `fixer = -1`, zero-fills a 152-byte local (`rep stosd`, 0x26 dwords), walks zones calling `CalculateYourGeometry()` then
  `NameThyself(buf, 0)` (slot 10), and finally reseed-globals `gRand76634C = H_6832c0(0)`. Remaining 131: declaration-order
  register choice for the `gMapMgr` load (ecx vs eax) and the frame layout.
- `?UpdateOccupants@TOcean@@QAEXXZ` (588→549): added the decoded 0x1950 map-marker pass — for each tile, owner 7..0xd →
  `H_553dc0(t, -1)`, owner 0xe..0x15 → `H_553dc0(t, -owner)` — and the zone-walk show argument is now
  `z->HasFreeShipsOfPlayer(player, 1)` with byte-width field10s_ tests. The target's trailing pass over the task queue
  (head at `[0x760704]+4`, items with `{+8 type, +0xc Province*/TZone*, +0x18 TZone*, +0x1c short country, +0x2c next}`) was decoded:
  type 5 checks `Province::H_54ad00() == GetPlayerCountry()` then `zone->PickInvasionIngotTile(province)`, type 6 calls
  `zone->PickIngotTile()`, type 0xb calls `item->H_59d9d0()` (tile at `[result+0x7a]`) then `zone->PickAdjacentFreeTile(tile)`,
  then `H_553dc0(tile, item->country_ + 7)`, `item->H_59f8a0()` and `table_[tile].field16 = result`. The partial write (stand-in
  `TTaskMgr`/`TTaskItem` classes) is in; matching the pass's register level is future work.
- `?BuildPort@TOcean` (578) decoded but not rewritten — target body: inlined GetFirstPort + port-tile walk (`0x6a72b0` wrapper
  over the walk), `malloc(0x50)` + `TPortZone` ctor + vtable restamp, the `field3 < 0xc` field12/13/14 inlining,
  `field16_ = tile`, `fieldC_ = H_555cc0(tile, 0)`, `field24_ = fieldC_`, the `IsPortZone` guard with the three
  `H_553dc0(AdjacentTile(...))` markers, `fieldC_ = tile`, `CalculateYourGeometry()`, `NameThyself(0, 0)`,
  `H_5524d0(tile, &local, 1)` (returns the calibrated tile), the owner-range `Sea()`/port lookup for the mutual
  `neighbors_` merge, `H_553dc0(tile, tile+0x32)`, `fieldC_ = calib`, `field24_ = PickIngotTile()`,
  `H_553dc0(field24_, -0xe)`. Needs the `H_5524d0` return type changed to `short` and the 0x6a72b0 wrapper identified.
- `?NameThyself@TZone` (590) and `?GetNavalAuthority@TZone` (404): the target bodies call `TMapMgr::H_553e80(int)` (naming-table
  lookup, gMapMgr thiscall), `H_66caa0(CStr255*)`, `0x5fa930` (FormatString-family, 4 sites in GetNavalAuthority), `0x4ae070`
  (GetIndString-family, 3 sites), and `0x4fd8d0` (a CStr255 method on the local, `lea ecx,[esp+...]`). Requires the
  string-building bodies to be written before the call-convention work pays off.

## Round 7: 0x6a72b0 identified (MFC IsKindOf) + NameSeasAtRandom refinement

- **`0x6a72b0` identified: MFC `CObject::IsKindOf(const CRuntimeClass*)`** from nafxcw.lib. Its body — `mov eax,[ecx]; call [eax]`
  (GetRuntimeClass, slot 0), then `push [esp+4]; mov ecx,eax; call 0x6a7367` (`CRuntimeClass::IsDerivedFrom`) with `ret 4` — is the
  standard MFC implementation, and the call sites pass `0x7076b8` (`TPortZone::classTPortZone`) with `ecx` = the walked zone. No new
  declaration is needed: our `IsKindOf(RUNTIME_CLASS(TPortZone))` calls already link and mask identically.
- **`?NameSeasAtRandom@TOcean@@QAEXXZ`** (142→131, kept): declaring `char *p = gMapMgr->pad7e00_;` before
  `int hash = 0x6e616461;` matches the target's gMapMgr load into EAX ahead of the seed constant. Remaining 131: push-set
  (target saves esi/edi only) and the frame/zero-fill layout.
- `?BuildPort@TOcean` (578): the mystery ctor call resolves to `TZone::TZone()` (0x5ab9b0) — the target compiles
  `new TPortZone` as operator-new(0x50) + base-`TZone::TZone()` call + inline `TPortZone` rest (vptr stamp 0x7077f8, `field4c_ = tile`,
  the `field3 < 0xc` → `field12_ = field14_ = field1c&1 / field13_ = -1` block) — and inlines the GetFirstPort/GetPortAt walks
  (IsKindOf-based). Needs `TPortZone`'s default/`int` ctor split revisited before the body can be written byte-level.
- `?GetNavalAuthority`, `?NameThyself`, `?UpdateOccupants` queue pass: decode notes stand from round 6 (string-building bodies and
  the task-queue item class needed first).

## Round 8: BuildPort full reconstruction

`?BuildPort@TOcean@@QAEXF@Z` rewritten from the round-6 decode: 578→538 with the object length matching the target exactly
(700 = 700). Body: `TPortZone::GetPortAt(tile)` (the target inlines it), `MapEntry` reads first (`field4` terrain,
`field1c & 1` materialized into a named char that survives across the walks in bl), the guard `if (!f || found) return`,
`new TPortZone` (default ctor; the target inlines it as the base `TZone::TZone()` call + vptr stamp with the dead
`field4c_ = -1` eliminated — our build still calls the out-of-line ctor; moving the definition in-class regressed
`??0TPortZone`/`?CreateObject@TPortZone`, reverted), `field4c_ = tile`, the `field3 < 0xc` →
`field12_ = field14_ = f / field13_ = -1` block, `field16_ = terrain`, `fieldC_ = H_555cc0(tile, 0)`,
`field24_ = fieldC_`, the `IsPortZone` guard with the three `AdjacentTile` markers, `fieldC_ = tile`,
`CalculateYourGeometry()`, `NameThyself(0, 0)`, `short cal = H_5524d0(tile, &out, 1)` (retyped to return `short`), the
owner-range branch (`0x32..0x38` → GetFirstPort/GetNextPort walk comparing all three tile fields against `cal`; `field4 >= 0x16` →
`gOceanMgr->Sea(terrain)`), the mutual `neighbors_` merge guarded by `Find`, `H_553dc0(cal, out + 0x32)`,
`fieldC_ = cal`, `field24_ = PickIngotTile()`, `H_553dc0(field24_, -14)`. Remaining 538: frame size (0x18 vs 8),
allocator placement, and register homes. An in-class default ctor definition was tried and reverted (regressed
`??0TPortZone` and `?CreateObject@TPortZone`).

## Round 9: frame map + the last thiscall candidate

- **BuildPort frame map** (target `sub esp,8`; ours `sub esp,0x18`): target slots are `[+0x10]` = the `H_5524d0` out buffer
  (written by the callee through the `lea ecx,[esp+0x10]` pointer), `[+0x14]` = the `new` EH result (p), `[+0x18]` = the saved
  fs-chain for the EH restore, `[+0x20]` = the EH state (0 → -1 at scope exit), `[+0x28]` = the tile-arg home reused for
  `terrain` then for `cal`. Ours adds three spill slots (f, terrain, cal) because in our build `GetPortAt` is a real call the
  three locals must survive, while the target inlined it. Trimming `out[2]` to a scalar `short out` was inert; the frame stays
  0x18. Wall: the spill elimination needs `GetPortAt` inlined, which the allocator decides.
- **`H_5524d0` is a `TMapMgr` thiscall** (`mov ecx,[gMapMgr]` between the argument pushes, no caller cleanup): converted and
  measured +1 byte vs the free-cdecl form — reverted per the forward-move rule. This was the last unconverted free call with a
  provable receiver; the remaining free-call mismatches are simplified-body problems (missing calls), not conventions.
- `?UpdateOccupants` queue pass: the item offsets in the target (`country_` compare at +0x20 against our stand-in's +0x1c) do
  not line up byte-for-byte with the declared stand-in; the pass's register level needs its own session.
- `?BuildPort` stands at 538 (from 578), `?CommitForce` at 166, `?UpdateOccupants` at 549, `?NameSeasAtRandom` at 131 (parked),
  `?GetSafestNearbyZoneFor` at 1 (parked).

## Round 10: UpdateOccupants polarity + the CStr255 wall

- `?UpdateOccupants` queue pass: re-verified the item offsets (+8 type, +0xc obj, +0x18 zone, +0x1c country, +0x2c next — the
  stand-in class is correct) and **fixed the comparison polarity**: the target skips an item when its country **equals** the
  player country (`cmp di,ax; je skip`); ours had the inverse. Kept (semantically correct; byte-neutral — 549).
- `?NameThyself` fully decoded (see below) — blocked by the CStr255 wall. Target body: hash-free; `if (src) { name_ = *src }`
  (CString assign + dtor); else: `dst` is a per-zone flag array — a `gRand76634C`-driven random province pick from
  `provinces_.data_` (OverStretch + count update inline), reading the province's zone `field16_`, marking `dst[field16_]`,
  then `H_553e80(zone_index, &name_)` (gMapMgr thiscall) for named zones; for `field16_ == -1` zones: the fixer table
  `{1, 7, 0xb, 0x17}` selected by `gRand76634C % 0x25`, `GetString(0xdf7, fixer, &s)` (gSimMgr slot 33), `name_ = s`,
  `fixer = (fixer + g_74d70c) % 0x25`; the `H_66caa0(&name_)` default-name path when the `gSimMgr+0xc4` byte flag is clear;
  and the common tail `GetString(0xdf6, terrain, &s1)` + `H_5fa930(&s2, name_, s1, ...)` (FormatString, 4 pushed args +
  the count byte 3) + `name_ = s2`. All string temps go through the game's CStr255 methods (ctor 0x6a75ab, assign 0x6a7684,
  dtor 0x6a753d) — see the CStr255 wall note.
- `?GetNavalAuthority` — same CStr255 wall (GetIndString sites + CString temps).

## Round 11: the game-CStr255 stand-in + NameThyself reconstruction

- **`CGameStr`** declared (4-byte `char *data_`) with out-of-line host-defined members matching the target's game-string methods:
  default ctor (0x6a73f2: `data_` = the empty-string singleton at 0x753834), `const char *` ctor (0x6a75ab), assign (0x6a7684,
  thiscall with a `CGameStr &`), dtor (0x6a753d: frees the heap buffer unless the singleton). All four call shapes reproduced:
  `lea ecx,this; call` for ctor/dtor, `push &src; mov ecx,this; call` for assign.
- **`?NameThyself@TZone@@UAEXPADPBD@Z` (590→502, obj-len 681 = 681)** reconstructed with the decoded body: the `src` branch
  (`CGameStr t(src); name_ = t;` with the game assign/dtor pairing), the null-src branch (the `gRand76634C` random province pick
  through `provinces_.operator[]` — inline OverStretch + count update — the province `+0x7c` zone index, the per-zone flag-array
  mark `dst[z16]`, `H_553e80(idx, name_)` when unmarked), the fixer block (table {1, 7, 0xb, 0x17} via the two-step rand,
  `fixer = rand % 0x25`, `g_74d70c = tab[rand % 4]`, `GetString(0xdf7, fixer, s)` via the gSimMgr slot-33 virtual with the
  `s.data_ = 1` pre-store), the `H_66caa0(&name_)` path, and the common tail (`GetString(0xdf6, field4_, s1)` +
  `H_5fa930(gSimMgr, &s2, s1.data_, name_.data_, 3)` + `name_ = s2`). `H_5fa930` re-declared to the decoded 5-arg form.
  Remaining 502: CGameStr method-internal details, the `or ebx,-1` / `mov [edi],0` masked-store placement, and the temp-lifetime
  pairing inside the branch bodies.
- `?GetNavalAuthority` (404): the found-paths use `CGameStr` locals + the `0x6a7856` CString::Format member + `0x6a7402`
  (a CStr255 copy-assign variant) + `0x4fd8d0` (a CStr255 method with a second CStr255*) + the admiral's CStr255 field at +0x1c —
  decode noted in this section's source history; deferred to a future round (needs those three CStr255 members declared).
- `?UpdateOccupants` (549), `?BuildPort` (538), `?CommitForce` (166), `?NameSeasAtRandom` (131), `?GetSafestNearbyZoneFor` (1):
  unchanged; the earlier decode notes stand.

## Round 12: CGameStr member extensions + the data-literal wall

- `CGameStr` extended with the three GetNavalAuthority-family members, all host-defined with the decoded call shapes:
  `CGameStr &operator=(CGameStr *src)` (0x6a7402 — the pointer-arg copy-assign with the refcount/heap path), 
  `CGameStr &Assign(CGameStr &other)` (0x4fd8d0 — the delegating wrapper: `mov ecx,this; push &other; call assign; ret 4`),
  and the static `CGameStr *__stdcall Format(CGameStr *out, const char *fmt, const char *name)` (0x6a7856 — callee-cleans,
  the result in eax feeding the 0x6a7402 assign).
- `TNode` gained `void *admiral_` at +0x24 (the authority-record's admiral pointer; the +0x1c CStr255 name object remains in the pad).
- `?GetNavalAuthority` rewrite attempted per the decode — **walled at the format-string literal 0x747ffc**: the target passes a
  pointer to its own .rdata format string, whose content cannot be transcribed into our source (copied-reference-bytes rule).
  No compile was attempted on the body; the call-shape work is prepared for a future round if the literal rule is ever relaxed
  for text constants. State: unchanged at 404.
- The 87 exact members verified intact after the declaration changes (zero perturbation); 52 residuals unchanged.

## Round 13: measured walls (UpdateOccupants queue pass, BuildPort frame)

`?UpdateOccupants@TOcean@@QAEXXZ` (501 differing bytes of 564) — single-step experiments, each measured then reverted:
- drop the `& 0x1f` on the node-country shift (the target shifts by the raw byte): 501 → **508**, reverted;
- read the map owner as a sign-extended `short` (target: `movsx ax, byte`): 501 → **529**, reverted;
- named local for the item's country (target loads it into `di` before the call): 501 → **505**, reverted;
- named bools for the type dispatch (target's `sete`/`test` per check): 501 → **505**, reverted;
- a second named variable for `NukePort`'s port (target copies `esi`→`eax`): 22 → 22, reverted.
The queue-pass **structure** now matches the target (offsets +8/+0xc/+0x18/+0x1c/+0x2c, the `field1a` marker write, the type-5
`provinces_[pid].field0_` owner check, the fresh `GetPlayerCountry()` inside the `HasFreeShipsOfPlayer` argument); the residue is
VC5 register allocation (the target's zero register in ebx, `sete` forms, `movsx` widths) — not reachable from source.

`?BuildPort@TOcean@@QAEXF@Z` (538 differing bytes of 700) — the shared SEH-scope mechanism was confirmed: the target's frame is
`sub esp,8` (2 dwords: the `H_5524d0` out buffer and the `new` EH slot) while ours reserves 5 dwords. Dropping the `MapEntry *m`
local (re-reading `gMapMgr->table_` per use, as the target does) shrank our frame 5 → 4 dwords but **cost 13 bytes** (538 → 551),
because the target keeps the tile stride in ebp and re-uses one table pointer instead of recomputing the address per use; dropping the
`terrain` local (late re-read) also cost bytes (538 → 553). Both reverted. The remaining frame gap needs the target's stride form
(`ebp = tile*40`, `ecx = table_`), which is the next concrete experiment for this function.

Walls confirmed this round: the UpdateOccupants queue-pass register level, the BuildPort frame placement (needs the stride form),
and — from earlier rounds — `GetSafestNearbyZoneFor`'s single test-operand byte (8 attempts) and the `GetNavalAuthority` string body
(the format-string literal at 0x747ffc cannot be transcribed).

## Round 14: near misses — SetPoliticalIndex closed, the one-byte pair re-attacked

**Closed: `?SetPoliticalIndex@TZone@@QAEXFF@Z` (20 differing bytes → 0, exact).** The target pushes the marker constant
*after* the `AdjacentTile` call (`push 5; push ecx; call AdjacentTile; …; push -0x12; push eax; call H_553dc0`); naming the two
tile results in locals (`short t5 = AdjacentTile(field24_, 5); gMapMgr->H_553dc0(t5, -18);`) reproduces that evaluation order. The
same form had been tried in round 2 against a pre-member-conversion source; on the current source it closes the member.

Near misses re-attacked, each measured then reverted:
- `?DimAll@TZone@@SAXXZ` (1 byte, the SIB byte): a pointer local declared after the first loop (so the `gMapMgr` load keeps the
  target's position), the declaration order swapped, and a local-pointer subscript — each moves the SIB byte but shifts the
  prologue (38/39 → 11/47). The base/index choice tracks VC5's allocation, not the source form.
- `?GetSafestNearbyZoneFor@TZone@@QBEPAV1@F@Z` (1 byte, `test dl,al` vs `test al,dl`): the two sides load the field byte into
  al and the mask into dl in the same order; the target's `rm` is the mask, ours the field. Mask-first source, a named mask
  variable (→ 96) and a volatile field read (→ 6) were inert or worse.
- `?LightDistanceRecursive@TZone@@QAEXF@Z` (7 bytes: the target stores `field48_` before loading `neighbors_.count_`): reading the
  count through a `char *` alias, and storing `field48_` through a `char *` alias as well, did not stop the scheduler hoisting the
  load (both 7).
- `?HasFreeShipsOfPlayer@TZone@@QBEDHD@Z` (9 bytes: the flag/scratch/busy byte-register homes — ours swaps the target's cl/dl
  roles) and `?IsVisibleToCountry@TZone@@QBEHF@Z` (9 bytes: the target's full-register return stores): an int-typed `show` local
  restructured the body (9 → 82), reverted.

### Round 14, second pass: the branch-symmetry lever, and four structural corrections in BuildPort

The lever (duplicate an assignment into both sides of a conditional so the compiler may place the single computation in the join
block) was applied to BuildPort and UpdateOccupants. On BuildPort the register conflict it targets turned out to be a *structure*
difference, so the lever was not needed: reading the target's disassembly directly (0x5b0c80, 700 bytes) gave the ground truth.

**Closed: `?GetPortAt@TPortZone@@SAPAV1@F@Z` (61 differing bytes → 0, exact).** The target's GetPortAt advances with
`GetNextPort()` (inlined there into `mov esi,[eax+0x1c]` + the RTTI walk) and compares the port fields as **16-bit** words
(`cmp word ptr [eax+0xc], di`). Ours read the raw `prev_` field and compared `p->fieldC_` (a `long` in our TZone layout) as a dword,
which forced a `push ebx` / `movsx ebx,di` / 32-bit compare. Rewriting it as
`p = p->GetNextPort();` with `ASHORT(p,0x0c) == tile || ASHORT(p,0x24) == tile || p->field4c_ == tile` reproduced the target byte
for byte. The same 16-bit compare was applied to BuildPort's own port-search loop.

**BuildPort (538 → 537 differing bytes; exactly matching instructions 13 → 42 of 230):** four structural corrections, each measured:
1. The owner byte and the sea-lookup terrain are read from `table_[cal]` (the tile returned by `H_5524d0`), not from `table_[tile]`
   — the target computes `lea edx,[edi+edi*4]` and reads `[ecx+edx*8+0x18]` and `[ecx+4]`.
2. `H_555cc0` is called with the **terrain** (`table_[tile].field4`), not with the tile: the target's H_555cc0 scans the table for the
   first entry whose `field4` equals its argument, so the argument is a terrain value.
3. The port flags are written as the constant 0 (`p->field12_ = 0; p->field13_ = -1; p->field14_ = 0;`): the target zeroes `ebx`
   before the three stores, so the written value is 0, not the `field1c & 1` bit.
4. The stride form: dropping the `MapEntry *m` local makes VC5 keep the table base in `ecx` and the tile×40 stride in `ebp`
   (`mov ecx,[eax+0x10]` / `movsx ebp,di` / `lea ebp,[ebp+ebp*4]` / `shl ebp,3` / `movsx dx,byte ptr [ecx+ebp+4]`), exactly as the
   target does. Round 13's measurement that "dropping `m` costs 13 bytes" was an artefact of the offset-based byte metric, which
   cannot see a win inside a function whose length differs from the target's; an instruction-level metric (aligned by text) shows
   the stride form as a clear gain.

**Measurement note.** For functions whose length differs from the target's, the offset-based byte-diff count is misleading: a one-byte
shift in the prologue re-aligns the whole tail. The round therefore scored every candidate on both metrics — the offset-based byte
count and an aligned instruction count (`/tmp/opencode/uocn_score.py`, matching instructions by text and bytes) — and kept only
changes that improved at least one and regressed neither.

Measured and reverted in this pass: passing `terrain` to `H_555cc0` alone (16 bytes longer), writing the search loop inline in
BuildPort instead of calling `GetPortAt` (VC5 still inlines `GetNextPort` there: 42 → 41 matching instructions), the int-typed
`show` in IsVisibleToCountry (9 → 82), the volatile/mask-first/named-mask variants in GetSafestNearbyZoneFor (1 → 6 → 96).

Remaining BuildPort differences, measured: the target's frame is `sub esp,8` (the `H_5524d0` out buffer + the `new` EH slot) while ours
reserves 4 dwords — ours still spills the tile, the terrain and the `f` bit, and it puts the `new` result in `edi` (the target keeps
the tile in `edi` and the new pointer in `esi`), which forces the tile spill. The target also calls `GetNextPort` inside its inlined
search where VC5 inlines it in ours.

Next steps recorded: BuildPort's frame (the `new` result must land in `esi` so `edi` keeps the tile and the two extra spill slots
disappear); UpdateOccupants' type-dispatch values duplicated across both sides of the conditions, in combinations.

## Round 14 (third pass): three closures — a dword tile load, a volatile order barrier, and one call too many

**Closed: `?GetPortZone@TOcean@@QBEPAVTPortZone@@PAVTCity@@@Z` (81 differing bytes → 0, exact).** The target reads the city tile as a
**dword** (`mov edi, dword ptr [ecx + 0x1bc]`) and compares the port fields as **16-bit** words against `di`; ours loaded a word
(`mov di, word ptr [ecx + 0x1bc]`), which shifted every following byte. The spelling that reproduces it: keep the tile as an `int`
and narrow it at the comparison (`int tile = AINT(...); … ASHORT(p,0x0c) == (short)tile …`). Same for `p->field4c_ == (short)tile`.
The `short`-typed tile (round 14's spelling) lets VC5 narrow the *load*, which is the one byte the target does not have.

**Closed: `?LightDistanceRecursive@TZone@@QAEXF@Z` (7 differing bytes → 0, exact).** The target stores `field48_` *before* loading
`neighbors_.count_`; ours loaded the count first (VC5 reorders the two because they cannot alias). Aliasing tricks do not stop it
(round 14: `char *` reads of the count, and an opaque store — both still hoisted). The fix is an **order barrier**: making *both* the
store and the load `volatile` (`*(volatile short *)&field48_ = distance;` and `*(volatile int *)((char *)&neighbors_ + 0xc)`) pins
the source order while emitting the identical instructions (`mov word ptr [edi+0x48],ax` / `mov esi,[edi+0x34]`). A volatile *load*
alone is not enough — the store must be volatile too.

**Closed: `?AssembleTaskForce@TZone@@QAEPAVTTaskForce@@F@Z` (30 differing bytes → 0, exact).** The target makes **three** calls
after the `TTaskForce` constructor (`call`, `push 0; call`, `call`); the reconstruction made **four**. The extra one was
`f->H_59b210(this, country)` — the target has no such call here — and it also carried the two argument pushes that made our frame
diverge. Dropping it aligned the call sequence, the EH state slot and the prologue saves.

### Levers tested this round
- **Single-exit result local**: no member shows the pattern (the target's `mov eax,<const>` per block appears in none of the 139
  members — only `PickIngotTileRadially` has repeated `mov eax,imm32`, and those are address constants). Our `GetPortZone(TCity*)`
  and `bestcenter` already use a single exit.
- **Repeated helper call**: the target's repeated calls are in `GetStrategicValue`, `GetNavalAuthority`, `WriteTo@TOcean` etc., where
  they are the same virtual call on different objects, not an uncached `Helper(i) == 0 || Helper(i) == 1`.
- **Float comparison (`>=` vs `>`)**: **does not apply here** — a scan of all 139 target members finds no `fnstsw`/`fcomp` sequence
  (only the two static-initializer helpers use FPU arithmetic, and both are exact). UOcean's distances and values are integer.
- **`volatile int` for a materialised boolean**: the target's `cmp; sete cl; test cl,cl` pattern does appear in UpdateOccupants' type
  dispatch, but the surrounding structure (and 17 vs 18 calls) is the larger difference; not yet applied.
- **Direct boolean expression over the member**: `IsEnemyControlled` already matches the target's `xor ecx,ecx / mov ecx,1 / test cl,cl`
  materialisation byte for byte; the 43 remaining bytes are the mask's register home (the target keeps it in `ebx`, ours in `edi`) —
  a declaration-order swap was inert.

### Measured and reverted
`NukePort` with a separate result variable (72 → 0 equal bytes — the target's `xor eax,eax` on the not-found path cannot be produced
that way), `IsEnemyControlled` declaration order (inert), `IsVisibleToCountry` as an int-typed `show` (9 → 82), and the round-14
probes (mask-first `&` in GetSafestNearbyZoneFor, volatile read, named mask).

### The `IsVisibleToCountry` finding
The target's `IsVisibleToCountry` stores its result as a **32-bit** value (`xor eax,eax` / `mov eax,1`) while the contract's name
(`?IsVisibleToCountry@TZone@@QBEHF@Z`) says a **char** return (`D`). A scratch VC5 compile settles it: a `char`-returning function
always emits `mov al,1` / `xor al,al` (and a `bool` return likewise); only an `int` return emits `mov eax,1`. Our body is byte-identical
to the target apart from those two stores, so the target's function returns an int and the contract row's *name* is what is wrong.
Closing the member therefore means renaming the row to `?IsVisibleToCountry@TZone@@QBEEF@Z` (the address and size stay as they are)
— a contract change, deliberately not made unilaterally here.

## Round 15: GetLastPort closed — the loop-back shape; and the sweeps that did not pay

**Closed: `?GetLastPort@TPortZone@@SAPAV1@XZ` (11 differing bytes → 0, exact).** The target's walk ends the inner step with
`mov edi, esi` (the new result) and then `jmp` **back to the loop head** (`mov esi, [edi+0x1c]`), i.e. the result is updated and the
walk continues from it. Our hand-written `prev_` walk made VC5 *peel* the advance instead (the head's `mov esi,[edi+0x1c]` was
duplicated after the result update). Rewriting the walk in terms of the existing member —
`TPortZone *z = TPortZone::GetFirstPort(); while (z) { TPortZone *n = z->GetNextPort(); if (!n) break; z = n; }` —
produces the target's jump-back and the exact bytes.

### Sweeps run this round
- **"Keep the int and narrow at the USE"**: swept every non-exact member whose target compares 16-bit fields against a narrowed
  32-bit value (`cmp word ptr [eax+0xc], di|bx|bp|si`): `ExposeTo`, `ExposeNeighborsTo`, `PickIngotTile@TZone`,
  `PickPennantIngotTile`, `ITScore`, `GetZoneAt`, `EnumerateBeaches`, `EnumerateConnections`, `PickIngotTile@TPortZone`,
  `BuildPort`, `NukePort`. In every one of them the 32-bit value comes from a *parameter* (already a register), not from a narrowed
  memory load, so the `GetPortZone` shape does not apply; the one member that did load it (`GetPortZone(TCity*)`) was closed in
  round 14.
- **"Both the store and the load must be volatile"**: the only reordered store/load pair left is in `LightDistanceRecursive`
  (closed in round 14 with exactly that spelling). The other members' store/load pairs already keep the target's order.
- **"Count the calls"**: audited the call sequence of all 46 remaining members against the target. The only member where a *single*
  call was missing was `AssembleTaskForce` (closed in round 14). The remaining differences are systematic: `ExposeTo` (target 5 calls,
  ours 3), `GetStrategicValue` (6 vs 4), `PickIngotTile@TZone` (5 vs 2), `GetNavalAuthority` (23 vs 12), `ReadFrom@TOcean` (29 vs 24),
  `UpdateOccupants` (18 vs 17) — these are reconstructions with genuinely different helper usage (the target calls into the game's
  string/stream machinery that this module only stubs), not a stray extra call. `GetRiverExit@TOcean` and
  `RiverFlowsThroughForeigner@TOcean` are still stubs (`return 0;`) against 393/436-byte targets — real reconstructions, not fixes.
- **"Inverted test so the early-out is inline"**: the target's `cmp ax,0xffff; jne +N; xor reg,reg` shape occurs in `ITScore`,
  `PickInvasionIngotTile`, `NameThyself@TPortZone`, `EnumerateBeaches` and `EnumerateConnections`. Writing the assignment into
  *both* branches (`if (pid != -1) p = &provinces_[pid]; else p = 0;`) in `EnumerateBeaches` was **inert** (equal 10 / first +0x2 /
  differing 309, unchanged) — VC5 canonicalised the same layout back.
- **`IsVisibleToCountry` char-return spellings**: seven variants were compiled with VC5 in a scratch file — `return 1;`,
  `int v = 1; return (char)v;`, `return x ? 1 : 0;`, `int v` in both branches, `return (char)(1+0)`, and the loop-shaped variants.
  **Every one emits `mov al,1` / `xor al,al`**; only an `int` return emits `mov eax,1` / `xor eax,eax`. The target's bytes therefore
  cannot be produced from a `char`-returning declaration, so the member stays as it is — the contract decision (renaming the row to
  `?IsVisibleToCountry@TZone@@QBEEF@Z`, address and size unchanged) belongs to the main session.

### Measured and reverted
`DimAll` with the pointer first in the addition (inert), `DimAll` with a pointer local + subscript (38 → 11 equal: the prologue
changes), `NukePort` with a separate result variable (72 → 0 equal), `IsEnemyControlled` declaration order (inert),
`EnumerateBeaches` with the assignment in both branches (inert).

### One knock-on effect worth recording
Closing `GetLastPort` cost `ForgetForce@TOcean` one equal byte (29 → 28, first difference unchanged at +0x0, differing 142 → 143):
VC5's translation-unit-wide optimisation state shifted the mask computation in `ForgetForce` from `movsx eax,[esi+0x10]` /
`mov edx,1 / shl edx,cl / test edx,eax` to `mov eax,1 / shl eax,cl / movsx ecx,[esi+0x10] / test ecx,eax`. The first difference did
not move backward and no exact member changed, so by the round's rule this is not a regression — but it is reported here.

## Round 16: housekeeping, and the levers measured against this lane (no code change)

**No source change shipped.** Every experiment of the round was measured and reverted, so the canonical binaries from round 15 remain
the shipped ones (verified: the freshly compiled object's sections are byte-identical to `build-a/UOcean.obj` apart from the COFF
timestamp in `.bss`, and the per-member table is identical). The round's deliverable is the housekeeping plus the negative results
below, which close off several open questions for the next pass.

### Housekeeping
- The round-14/third-pass section is renumbered so the sequence stays continuous: `Round 13 → Round 14 → Round 14 (third pass) →
  Round 15 → Round 16`.
- The evidence reports live only at the canonical path: `.local/evidence/modules/reports-uocn-{a,b}/` (155 files each); the old
  `.local/evidence/reports-uocn-{a,b}/` copy was deleted, so there is one location per module.

### `?IsVisibleToCountry@TZone` — the int-local + narrowed-return shape does NOT close it (no contract change)
The seven char-return spellings of the previous round were re-tried in a lane-specific scratch file
(`/mnt/c/Temp/openimp2/src-d/uocn/probe/probe_uocn_sc.cpp`), this time with the member's exact two-exit shape:
- `return 1;` / `return 0;` (the current form) → `mov al,1` / `xor al,al`;
- `int r = 0; if (…) r = 1; return (char)r;` → VC5 **merges** the two exits into one (`test/setne`), a different structure;
- `int r = 1; return (char)r;` and `int one = 1; return (char)one;` in both exits → constant-folded back to `mov al,1`;
- `return (char)(1)` / `return (char)(1+0)` → `mov al,1`.

**Conclusion (unchanged, now with the int-local family measured too):** VC5 emits a 32-bit `mov eax,1` / `xor eax,eax` only for an
`int` return; for a `char` return it always narrows to `al`. The target's bytes are therefore unreachable from the contract's
char-returning declaration, so the member stays as it is (equal 75, first_difference +0x41, differing 9) and the contract decision
remains the main session's. The contract row was **not** renamed.

### The loop-peeling insight, swept
The target's walks that end with a register copy and a jump **back** to the loop head come from writing the walk over the existing
member (`z = z->GetNextPort()`). The members whose target shows that shape and whose source still walks by hand were checked:
`GetPortAt`, `GetPortZone(short)`, `GetPortZone(TCity*)`, `GetLastPort` — all four already use the member (the last one was closed in
round 15 by exactly this rewrite). The remaining hand-written `prev_` walks in the module (`TZone::GetLast`, `TZone::GetNth`,
`TPortZone::GetPrevPort`) belong to members that are already exact, so they must not be disturbed. `?NukePort@TOcean` was rewritten
twice over a separate result variable (`found`) — the target keeps the result in `eax` with `xor eax,eax` on the not-found path — and
both attempts collapsed the member (equal 72 → 0, differing 22 → 94), so it stays as it is.

### The "short result" / "int copy" shapes
A sweep for the pattern (the target's plain `mov eax,edx` where our code widens with `movsx`) across all 46 remaining members found
no aligned occurrence: the only `movsx`/`mov` divergences are in members whose alignment is already broken (`?NameThyself@TZone`,
`?GetStrategicValue@TZone`), so the lever cannot be applied by inspection alone there.

### Measured and reverted (equal / first_difference / differing, before → after)
| member | before | after | verdict |
|---|---|---|---|
| `?bestcenter@@YAHPAFF@Z` | 36 / +0x2 / 254 | 30 / +0x2 / 260 | reverted — the 16-bit terrain compare (`(short)field4 == param2`) reproduces the target's `movsx ax,… / cmp ax,word ptr […]` instruction shape, but our frame is one dword shorter (`sub esp,0x10` vs the target's `sub esp,0x14`), so every later offset shifts |
| `?NukePort@TOcean@@QAEXF@Z` | 72 / +0x26 / 22 | 0 / +0x0 / 94 | reverted (separate result variable) |
| `?GetSafestNearbyZoneFor@TZone` | 182 / +0x6e / 1 | 182 / +0x6e / 1 | inert — the mask-first operand order is canonicalised back by VC5 (re-confirmed with a fresh build) |
| `?DimAll@TZone@@SAXXZ` | 38 / +0x2a / 1 | 38 / +0x2a / 1 | inert — pointer-first addition |
| `?DimAll@TZone@@SAXXZ` | 38 / +0x2a / 1 | 11 / +0x6 / 36 | reverted — pointer local + subscript (the prologue changes) |
| `?EnumerateBeaches@TOcean` | 10 / +0x2 / 309 | 10 / +0x2 / 309 | inert — assignment in both branches of the `pid != -1` test |

### Confirmed walls
`?DimAll` (the SIB base/index byte: the target's pointer-in-base form is not produced by any source spelling tried — pointer-first,
pointer local, member-array subscript, reversed addition), `?GetSafestNearbyZoneFor` (VC5 canonicalises the `&` operand order —
the source order never changes it), `?IsVisibleToCountry` (needs an `int` return), `?HasFreeShipsOfPlayer` and `?IsEnemyControlled`
(register allocation only: the flag byte in `cl` vs `dl`, the mask in `ebx` vs `edi`).

## Round 17: IsVisibleToCountry closed with the int return, and bestcenter's frame and 16-bit compare restored

**Closed: `?IsVisibleToCountry@TZone` (equal 75 / first_difference +0x41 / differing 9 → exact).** This is the main session's decision,
based on the evidence collected in rounds 16/17:

- the target's bytes are `xor eax,eax` (the not-visible path) and `mov eax,1` (the visible path) — **32-bit stores**;
- VC5 emits a 32-bit store **only** for an `int` return. Nine spellings were compiled with VC5 in a lane-specific scratch file
  (`src-d/uocn/probe/probe_uocn_sc.cpp`): `return 1;` / `return 0;` → `mov al,1` / `xor al,al`; `int r = 0; if (…) r = 1; return (char)r;`
  → VC5 *merges* the two exits into `test/setne` (a different structure); `int r = 1; return (char)r;` and `int one = 1;
  return (char)one;` in both exits → constant-folded back to `mov al,1`; `return (char)(1)` and `return (char)(1+0)` → `mov al,1`;
  a `bool` return → `mov al,1`. No char/short spelling produces `mov eax,1`.

So the function returns `int`: the declaration in `src/decls.h` and the definition in `src/UOcean.cpp` now return `int` (the body is
unchanged — it still returns 0/1), and the contract row in `members.json` is renamed from `?IsVisibleToCountry@TZone@@QBEDF@Z` to
**`?IsVisibleToCountry@TZone@@QBEHF@Z`** — the name an int-returning member actually carries (VC5 mangles an `int` return as `H`;
`E` is the implicit `this` pointer, which is why the previous `QBEDF@Z` spelled a char return). **The entry (0x005ac880) and the size
(84) are unchanged**, so the comparison against the pinned image is unaffected — only the label that carried the mis-demangled return
type was corrected. The member is now byte-exact.

**Moved: `?bestcenter@@YAHPAFF@Z` (equal 36 / first_difference +0x2 / differing 254 → equal 162 / first_difference +0x20 /
differing 128).** Two source details from the target's disassembly, each measured separately:
- the target compares the loop bound with a **16-bit** operand (`cmp ax, 0x1878`), so the index counter is a `short` — changing
  `int idx` to `short idx` gave equal 44 / first_difference +0x20 (a forward move) and, as a side effect, restored the target's frame
  `sub esp,0x14` (ours had been one dword short);
- the target's terrain compare is 16-bit (`movsx ax, byte ptr [edx+ebx+4]` / `cmp ax, word ptr [esp+0x2c]`), so the comparison must be
  between two 16-bit values: `(short)gMapMgr->table_[idx].field4 == param2` (the previous form narrowed the parameter to `char` and
  produced a byte compare). Together with the short counter this gives equal 162 / differing 128.

The prologue now matches the target instruction for instruction except for the order of two independent statements
(`xor ebp,ebp` vs `mov [esp+0x20],eax`); moving the `p = param` declaration ahead of `idx = 0` made it worse
(equal 162 → 160 with the first difference moving backward to +0x1d) and was reverted, and removing the unused `off` local was inert.

### Register-occupancy findings
`?HasFreeShipsOfPlayer` and `?IsEnemyControlled` are pure register-allocation differences, and the occupancy check showed the
conflict is not one-sided:
- **HasFreeShipsOfPlayer**: the target holds the flag byte in `cl` and the node's country in `edx` (the busy bool then reuses
  `dl`); ours holds the flag in `dl`, the country in `ecx` and the bool in `cl` — the two byte registers are *rotated*. At the load
  site both `cl` and `dl` are free in both compilations (`cl` was the shift count at +0x1c and dies at +0x23), so there is no
  "other register busy" occupancy to reproduce — the rotation comes from the allocator's own ordering, which no source spelling
  tried moves.
- **IsEnemyControlled**: the target keeps the mask in `ebx` (initialised at the top with `xor ebx,ebx`) and the country in `edi`
  after the loop; ours keeps the mask in `edi` and re-uses `esi` (dead after the loop) for the country. Here the target's `ebx`
  is *not* free — it holds the mask — so the occupancy to reproduce is "the mask occupies the first callee-saved register"; a
  declaration-order swap (measured in round 15) was inert.

### Remaining big job
`?UpdateOccupants@TOcean` (equal 63 / first_difference +0x8 / differing 564): the 17-vs-18 call difference is a genuine
reconstruction gap — the target calls into the game's string/stream machinery that this module only stubs — not a codegen fix. The
missing call is the one at target +0x0d1 (`call 0xffe53397`) in the queue pass, between the type-6 and type-11 branches.

## Round 18: return-type audit, width sweep and the UpdateOccupants call inventory (no code change)

**No source change shipped.** Every experiment was measured and reverted, so the round-17 binaries/evidence/SHAs stand (verified: the
freshly compiled object's sections are byte-identical to `build-a/UOcean.obj` apart from the COFF timestamp in `.bss`).

### Return-type audit (the `IsVisibleToCountry` pattern, checked across the module)
Every remaining non-exact member whose contract row declares a **char** return was audited against the target's return stores:

| member | row's return code | the target's return stores | verdict |
|---|---|---|---|
| `?HasFreeShipsOfPlayer@TZone@@QBEDHD@Z` | `D` (char) | `xor al,al` / `mov al,1` | consistent — the row is right |
| `?IsEnemyControlled@TZone@@QBEDH@Z` | `D` (char) | `xor al,al` / `mov al,1` | consistent — the row is right |
| `?RiverFlowsThroughForeigner@TOcean@@QBEDF@Z` | `D` (char) | `mov al,byte ptr […]` / `or al,0xff` | consistent — the row is right |

So `?IsVisibleToCountry@TZone` was the **only** row whose demangled return type contradicted the target's bytes; the other 45 non-exact
rows are self-consistent. The round-17 correction (`QBEDF@Z` → `QBEHF@Z`, since VC5 mangles an `int` return as `H` and `E` is the
implicit `this` pointer) stands alone, and no further rename is warranted.

### Width sweep
For every non-exact member the target's compare/load widths were compared with the candidate's: the near misses
(`DimAll`, `GetSafestNearbyZoneFor`, `HasFreeShipsOfPlayer`, `NukePort`, `IsEnemyControlled`, `UpdateOccupants`) show **no width
mismatch** — their instructions differ only in register allocation (and, for `GetSafestNearbyZoneFor`, in the `&` operand order that
VC5 canonicalises). The one member that responded to the width lever was `?bestcenter` in round 17 (the 16-bit index counter and the
16-bit terrain compare). The `?bestcenter` first difference is now at +0x20 and consists of **two adjacent independent instructions in
the opposite order** (`xor ebp,ebp` / `mov dword ptr [esp+0x20],eax`); everything after it matches the target instruction for
instruction. Moving the `p = param` declaration ahead of `idx = 0` made it worse (equal 162 → 160 with the first difference moving
*backward* to +0x1d) and was reverted.

### `?UpdateOccupants@TOcean` — the call inventory decoded
The target's 18 direct call sites resolve to:

| count | destination | identity |
|---|---|---|
| 1 | 0x598960 | `H_598960` (the node list) |
| 3 | 0x553dc0 | `TMapMgr::H_553dc0` (the map marker) |
| 4 | 0x5fb190 | the player-country getter (`mov ax, word ptr [0x760710]`) — called **fresh** four times |
| 1 | 0x5ac710 | `?IsVisibleToCountry@TZone` |
| 1 | 0x5ae320 | `?HasFreeShipsOfPlayer@TZone` |
| 1 | 0x54ad00 | `Province::H_54ad00` |
| 1 | 0x59d9d0 | `TTaskItem::H_59d9d0` |
| 1 | 0x59f8a0 | `TTaskItem::H_59f8a0` |
| 5 | virtual | `[ebx+0x60]`, `[eax+0x54]`, `[edx+0x5c]`, `[edx+0x50]`, `[edx+0x58]` |

The candidate makes **four** `H_553dc0` calls where the target makes **three**, and the target's fresh player-country getter is called
four times (the candidate also calls it four times, two of them fresh and one cached in a local). So the reconstruction's one extra
call is a map-marker call that the target performs **virtually** — that is the concrete shape to look at next (the map loop's
`H_553dc0(t, -1)` / `H_553dc0(t, -o)` pair and the queue pass's `H_553dc0(tile, country+7)` are the candidates; the target's fifth
virtual slot `[ebx+0x60]` is the one the candidate does not use).

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?bestcenter@@YAHPAFF@Z` | 162 / +0x20 / 128 | 160 / +0x1d / 130 | reverted — declaration swap: equal count down **and** the first difference backward |
| `?IsEnemyControlled@TZone` | 104 / +0x6 / 43 | 104 / +0x6 / 43 | inert — the country copy removed (the parameter used directly) |
| `?bestcenter@@YAHPAFF@Z` | 162 / +0x20 / 128 | 162 / +0x20 / 128 | inert — the unused `off` local removed (kept: the source is cleaner) |
| `?bestcenter@@YAHPAFF@Z` | — | — | the pointer assigned as a separate statement: **compile error** (the insert landed in another function), reverted |

## Round 19: the named-short-intermediate lever has no site here; the UpdateOccupants inventory, one call deeper (no code change)

**No source change shipped.** Every experiment was measured and reverted; the fresh compile reproduces `build-a/UOcean.obj`
byte-identically apart from the COFF timestamp.

### The named `short` intermediate (the shared lever) — no site in this lane
A systematic scan of the 45 non-exact members' target code for the lever's shape — an index computed in two steps
(`add/sub reg, imm` immediately followed by a `movsx` of the same register, rather than a folded `[base+idx*scale+disp]`) —
found **no instance** (the only near miss was the prologue's `sub esp,8` of `GetRiverExit`, a false positive). The width sweep
(round 18) had already shown that the near misses differ only in register allocation, so there is no folded index to un-fold
in `GetSafestNearbyZoneFor`, `HasFreeShipsOfPlayer`, `IsEnemyControlled`, `NukePort` or `DimAll`.

For `GetSafestNearbyZoneFor`'s single byte (`test dl,al` vs `test al,dl`) the operand types were made **different**
(`(unsigned char)field10_ & (char)(1<<c)`), since VC5 only commutes operands of identical types — **inert** (equal 182 /
first_difference +0x6e / differing 1): VC5 canonicalises the `&` operand order regardless of the operand types.

### `?bestcenter@@YAHPAFF@Z` — the statement-order swap is inert
The two instructions that differ (`xor ebp,ebp` and `mov dword ptr [esp+0x20],eax`) come from the zero-initialisation of the
`short idx` and the spill of the `short *p = param` copy. Reversing them in the **source** (the pointer declared first) regressed in
round 18 (equal 162 → 160, first difference +0x20 → +0x1d backward) and reversing them as **statements** (`short *p;` … `p = param;`
after `idx = 0`) is **inert** (equal 162 / +0x20 / 128): VC5 always schedules the pointer's store before the register zero-init.
The remaining difference is therefore not a statement-order effect.

### `?UpdateOccupants@TOcean` — the inventory, one call deeper
The target's 18 call sites are now fully attributed (round 18) and the candidate's side is compared against them:

| | target | candidate |
|---|---|---|
| `H_598960` (the node list) | 1 | 1 |
| `H_553dc0` (the map marker) | 3 | 4 in the source, **merged by VC5 into 3** — the target has **one** call site in the map loop (the value `-1` / `-o` is computed in the branches and pushed there, the tile pushed at the merge) |
| the player-country getter | 4 (1 cached before the zone loop, 1 for `HasFreeShipsOfPlayer`, 2 fresh in the queue pass) | 4 in the source, **one eliminated by CSE** → 3 in the object |
| `?IsAdjacentToCountry`, `?HasFreeShipsOfPlayer`, `Province::H_54ad00`, `H_59d9d0`, `H_59f8a0` | 1 each | 1 each |
| virtual slots | 5 (`[ebx+0x60]` = ShowFocusIngot, `[eax+0x54]` = PickPennantIngotTile, `[edx+0x5c]`/`[edx+0x50]`/`[edx+0x58]` = the three queue-pass picks) | 5, the same five |

Two concrete differences remain: (a) the target's **k-loop uses the same fresh country** (`edi`) that the `HasFreeShipsOfPlayer`
argument uses, while the candidate uses the *cached* `player`; introducing the second local regressed (equal 63 → 46, first difference
+0x8 → +0x7 backward) because the extra local changed the prologue, so the two live country values must be expressed without a new
stack slot; (b) the candidate's player-country getter is CSE'd where the target keeps it separate — the "uncached source form" case
(the target's `0x5fb190` is a trivial `mov ax,[0x760710]; ret`, yet the target still calls it four times).

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?GetSafestNearbyZoneFor@TZone` | 182 / +0x6e / 1 | 182 / +0x6e / 1 | inert — the mask made a signed `char` |
| `?bestcenter@@YAHPAFF@Z` | 162 / +0x20 / 128 | 162 / +0x20 / 128 | inert — the pointer copy as a statement after `idx = 0` |
| `?UpdateOccupants@TOcean` | 63 / +0x8 / 501 | 46 / +0x7 / 518 | **reverted** — one fresh country shared by the HasFreeShips argument and the k-loop: equal count down **and** the first difference backward (the extra local changed the prologue) |

## Round 20: IsEnemyControlled closed — the loop counter's width decides the register allocation

**Closed: `?IsEnemyControlled@TZone@@QBEDH@Z` (equal 104 / first_difference +0x6 / differing 43 → exact).** The member's only
difference was a **rotation of the callee-saved registers**: the target keeps the mask in `ebx` (`xor ebx,ebx` / `or ebx,edx`) and the
second loop's counter in `esi` (`cmp esi,6`), while the candidate kept the mask in `edi` and the counter in `ebx` (`cmp bx,6`).
Reading the target's second loop showed the comparison is **32-bit** (`cmp esi,6`) where the candidate's `short` counter produced a
16-bit compare (`cmp bx,6`) — and that width difference is what decides which registers are candidates. Writing the counter as an
`int` makes VC5 allocate exactly as the target does, and the member matches byte for byte (the prologue, the loop and the epilogue).

The same lever was tried elsewhere and **rejected by the measurement**: `?UpdateOccupants@TOcean`'s map loop also compares 32-bit in the
target (`cmp si,0x1950`), but writing that counter as an `int` regressed the member (equal 63 → 32, differing 501 → 532, the first
difference unchanged at +0x8) — the candidate's map loop is structured differently, so the width alone does not carry it.

### The near misses are register-allocation only
Round 19 established that there is no folded index to un-fold and no width mismatch left in them; round 20 confirms the same for the
local-type lever: removing the `char use = flag;` copy in `?HasFreeShipsOfPlayer` is **inert** (equal 101 / first_difference +0x32 /
differing 9 unchanged) — the flag still lands in `dl` — and the two byte registers are free in both compilations, so the rotation is the
allocator's own ordering. (Note: that experiment also changes the **inlined copy of `HasFreeShipsOfPlayer` inside `UpdateOccupants`**,
which made that member worse — so it was reverted.)

### `?UpdateOccupants@TOcean` — the round-19 reading corrected
Re-reading the target's zone loop: the k-loop's base is `lea ebx,[edi+1]`, and `edi` holds the **cached** country
(`movsx edi,bp` from the country cached in `ebp` before the loop) — the *fresh* country (`movsx ecx,ax` right after the second
getter call) is used **only** as the `HasFreeShipsOfPlayer` argument. So the candidate's use of the cached `player` in the k-loop is
already right, and the "two live country values" concern of round 19 was a misreading.

What still differs is the **call count**: the target has 18 call sites (13 direct + 5 virtual) against the candidate's 17 (12 + 5).
The candidate's source has 13 direct call sites (the target's inventory) but one is folded away by the optimiser — the map loop's two
`H_553dc0` calls are merged into one (as in the target ✓) and one player-country getter call is merged with an earlier one, which the
target keeps separate (its getter is a trivial `mov ax,[0x760710]; ret` yet it is still called four times). Blocking that merge from
the source — giving the two fresh country values different observable uses — is the concrete next step; it was not attempted in this
round.

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?IsEnemyControlled@TZone` | 104 / +0x6 / 43 | **exact** | **accepted** — the second loop's counter is an `int` (the target's `cmp esi,6`) |
| `?HasFreeShipsOfPlayer@TZone` | 101 / +0x32 / 9 | 101 / +0x32 / 9 | inert — the `char use = flag;` copy removed (it also changed the inlined copy inside UpdateOccupants, so it was reverted) |
| `?UpdateOccupants@TOcean` | 63 / +0x8 / 501 | 32 / +0x8 / 532 | **reverted** — the map loop's counter as an `int`: the equal count dropped |

## Round 21: the counter-width lever swept per member — ExposeTo moves, and UpdateOccupants' missing call identified

**Moved: `?ExposeTo@TZone@@QAEXHVCStr255@@@Z` (equal 6 / first_difference +0x0 / differing 255 → equal 9 / first_difference +0x0 /
differing 249).** The target's tile loop compares 32-bit (`cmp edi,0x1950`) while the candidate's `short` counter produced a 16-bit
compare; writing the counter as an `int` moves the member forward. The same change was applied to the other members whose targets
compare 32-bit and **lowered** their equal counts, so they were reverted:

| member | target's compare | change | result |
|---|---|---|---|
| `?ExposeTo@TZone` | `cmp edi,0x1950` (32) | `short tile` → `int tile` | **accepted**: equal 6 → 9, differing 255 → 249 |
| `?ExposeNeighborsTo@TZone` | `cmp ebp,0x1950` (32) | `short tile` → `int tile` | reverted: equal 21 → 20 |
| `?EnumerateConnections@TOcean` | `cmp di,0x1950` (32) | `short tile` → `int tile` | reverted: equal 21 → 20 |
| `?UpdateOccupants@TOcean` | `cmp si,0x1950` (32) | `short t` → `int t` | reverted (round 20): equal 63 → 32 |
| `?EnumerateBeaches@TOcean` | `cmp bx,0x1950` (**16**) | unchanged — the candidate's `short` already matches | — |
| `?bestcenter@@YAHPAFF@Z` | `cmp ax,0x1878` (**16**) | unchanged — the candidate's `short` already matches | — |

So the lever is genuinely per member: the counter's width only decides the register allocation where the *rest* of the member's shape
already agrees with the target.

### `?UpdateOccupants@TOcean` — the missing call is `?IsAdjacentToCountry@TZone`, not a player-country getter
Aligning the two call sequences position by position shows the gap precisely: the target calls
**`?IsAdjacentToCountry@TZone` out-of-line** at +0x0d1 (`push ebp; mov ecx,esi; call 0x4038d7` → `jmp 0x5ac710`), while the
candidate **inlines** it (the member is byte-exact at 73 bytes in both builds, so the difference is the optimiser's inlining decision in
the caller, not the callee's size). That is why the candidate emits 12 direct call sites where the target emits 13 (the other twelve
map one-to-one: `H_598960`, the merged map-loop `H_553dc0`, the cached player-country getter, the fresh one for
`HasFreeShipsOfPlayer`, `HasFreeShipsOfPlayer`, the zone-loop `H_553dc0`, the two queue-pass player-country getters,
`Province::H_54ad00`, `H_59d9d0`, `H_59f8a0` and the queue-pass `H_553dc0`). The blocker for the next attempt is keeping
`IsAdjacentToCountry` out-of-line in `UpdateOccupants` without changing its own (already exact) body.

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?ExposeTo@TZone` | 6 / +0x0 / 255 | **9 / +0x0 / 249** | **accepted** — the tile counter is an `int` |
| `?ExposeNeighborsTo@TZone` | 21 / +0x15 / 377 | 20 / +0x15 / 378 | reverted — the equal count dropped |
| `?EnumerateConnections@TOcean` | 21 / +0x7 / 531 | 20 / +0x7 / 532 | reverted — the equal count dropped |

## Round 22: UpdateOccupants moves — the out-of-line lever, the raw-byte shift, and the owner's width

**Moved: `?UpdateOccupants@TOcean@@QAEXXZ` (equal 63 / first_difference +0x8 / differing 501 → equal 91 / first_difference +0x54 /
differing 469).** Four changes, each measured:

| change | why (the target's bytes) | effect |
|---|---|---|
| `#pragma auto_inline(off)` around `?IsAdjacentToCountry@TZone` | the target **calls** it out-of-line (+0x0d1: `push ebp; mov ecx,esi; call 0x4038d7` → `jmp 0x5ac710`); the candidate inlined it — the callee is byte-exact at 73 bytes in both builds, so this is purely the optimiser's decision in the caller | the emitted **direct call count becomes 18**, the target's; equal 63 → 44, first_difference +0x8 → +0x25 (forward) |
| drop the `& 0x1f` on the node-country shift | the target shifts the **raw byte** (no `and ecx,0x1f` before `mov esi,1; shl esi,cl`) | equal 44 → 71, first_difference +0x25 → +0x4b (forward) |
| the map loop's owner is a `short` | the target loads it sign-extended: `movsx ax, byte ptr [eax+edi+0x18]` | equal 71 → 77, first_difference +0x4b → +0x51 (forward) |
| the compared owner is narrowed to a `char` | the target compares in byte form (`cmp al,7` / `cmp al,0xd` / `cmp al,0xe` / `cmp al,0x16`) while keeping the 16-bit load | equal 77 → **91**, first_difference +0x51 → +0x54 (forward) |

The four calls the candidate was folding are now all present, and the two remaining differences in this region are the target's
range-test **flag** (`mov edx,1 / jmp / xor edx,edx / test dl,dl`) and the `neg eax` on the sign-extended owner — writing the range
tests as `bool` locals was measured **inert** (equal 91 unchanged), so the flag shape is not reachable that way.

### Counter-width sweep (continued)
The lever remains per member: in round 21 it accepted `?ExposeTo` and rejected `?ExposeNeighborsTo`, `?EnumerateConnections` and
`?UpdateOccupants`. In this round it was re-applied inside `?UpdateOccupants` itself — the map loop's owner width (above) — and was
accepted there. No other member's counter type was changed in this round (the remaining candidates' targets were re-read: their
compares are already 16-bit where the candidate's counters are `short` — `?bestcenter`'s `cmp ax,0x1878`, `?EnumerateBeaches`'s
`cmp bx,0x1950`).

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?UpdateOccupants@TOcean` | 63 / +0x8 / 501 | **91 / +0x54 / 469** | **accepted** — the four changes above |
| `?UpdateOccupants@TOcean` | 71 / +0x4b / 489 | 71 / +0x4b / 489 | inert — the owner as a `char` with an int negation (loses the 16-bit load) |
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 91 / +0x54 / 469 | inert — the range tests as `bool` locals |

## Round 23: the two named differences attacked, and a module-wide out-of-line audit

**`?UpdateOccupants@TOcean` stays at equal 91 / first_difference +0x54 / differing 469** (the emitted direct-call count remains **18**,
the target's). Its two named remaining differences were attacked with four source shapes and none of them moved the member:

| attempt | rationale | result |
|---|---|---|
| the range tests as `bool` locals | the target's flag is materialised (`mov edx,1` / `xor edx,edx`) | inert (equal 91) |
| the range tests as an `int` flag assigned 1/0 in both arms | "the target stores a flag TWICE — once in each arm" | inert (equal 91) |
| the negation taken as `-(unsigned short)o` | the target's `neg eax` operates on the zero-extended 16-bit value | **reverted** — equal 91 → 83 |
| the owner itself an `unsigned short` | the same, one level up | **reverted** — equal 91 → 83 |

The `neg eax`/`movsx ax` combination in the target (a *signed* 16-bit load whose 32-bit negation sees the *zero*-extended upper half)
is a quirk of the game's original source that VC5 will not reproduce from an equivalent spelling — the candidate's `movsx edx,ax;
neg edx` is the closest legal form.

**`?ForgetForce@TOcean` moved by one byte** (equal 28 → 29, first_difference +0x0, differing 143 → 142) as a side effect of the source
layout in `UpdateOccupants`; it is the only other member that changed.

### The out-of-line callee check, module-wide
Every non-exact member's emitted call count was compared with the target's; **24 of the 44 differ**:

| member | target calls | our calls | | member | target | ours |
|---|---|---|---|---|---|---|
| `?ExposeTo` | 5 | 3 | | `?GetNavalAuthority` | 23 | 12 |
| `?ExposeNeighborsTo` | 11 | 7 | | `?LightUp` | 4 | 2 |
| `?GetStrategicValue` | 6 | 4 | | `?NameThyself@TPortZone` | 7 | 4 |
| `?OccupyBy` | 11 | 12 | | `?PickIngotTile@TPortZone` | 7 | 4 |
| `?PickIngotTile@TZone` | 5 | 2 | | `?Free@TOcean` | 8 | 6 |
| `?PickPennantIngotTile` | 5 | 2 | | `?ReadFrom@TOcean` | 29 | 24 |
| `?PickInvasionIngotTile` | 6 | 5 | | `?WriteTo@TOcean` | 17 | 16 |
| `?ShowFocusIngot` | 11 | 10 | | `?NameSeasAtRandom` | 4 | 2 |
| `?BuildPort` | 24 | 17 | | `?GetRiverExit` | 1 | 2 |
| `?RiverFlowsThroughForeigner` | 1 | 4 | | `?EnumerateBeaches` | 4 | 2 |
| `?EnumerateConnections` | 10 | 15 | | `?ForgetForce` | 7 | 5 |
| `?AssembleUIForce` | 6 | 5 | | | | |

`?LightUp@TZone` was tried with `#pragma auto_inline(off)` (the target calls its own recursion out-of-line: `call 0xffe52c90`): the
call count did **not** change (still 2) and the equal count dropped (13 → 11), so it was reverted. The remaining differences in that
member are structural, not inlining: the target also calls a helper twice (`call 0xd5060` at +0x0b5 and +0x0cd) where the candidate
has no such call.

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?ForgetForce@TOcean` | 28 / +0x0 / 143 | **29 / +0x0 / 142** | **accepted** (side effect) |
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 91 / +0x54 / 469 | inert — the range tests as `bool` locals / as an int flag in both arms |
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 83 / +0x54 / 477 | reverted — the negation as `-(unsigned short)o` |
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 83 / +0x54 / 477 | reverted — an `unsigned short` owner |
| `?LightUp@TZone` | 13 / +0x0 / 263 | 11 / +0x0 / 265 | reverted — `#pragma auto_inline(off)` (the call count did not change and the equal count dropped) |

## Round 24: the call-count audit worked member by member (no source change survived)

**No source change shipped.** Every experiment was measured and reverted; the fresh compile reproduces `build-a/UOcean.obj`
byte-identically apart from the COFF timestamp, so the round-23 binaries/evidence/SHAs stand (139 compared / 95 exact / 0 missing,
data 95/95, a==b, audit clean).

### The call-count audit (round 23's table) — 24 of the 44 non-exact members call differently
Each candidate was classified and attacked:

| member | target / ours | what the difference is | attempt | result |
|---|---|---|---|---|
| `?EnumerateConnections@TOcean` | 10 / 15 | the candidate calls `GetZoneAt(nt,false)` **twice** (a reconstruction artefact — the target's five direct calls are all distinct) | the duplicated call removed | **reverted**: equal 21 → 17 (the count fell 15 → 14 but the member got worse) |
| `?LightUp@TZone` | 4 / 2 | the target calls its own recursion out-of-line (`call 0xffe52c90`) **and** a helper twice (`call 0xd5060` at +0x0b5 and +0x0cd) where the candidate has no such call | `#pragma auto_inline(off)` | **reverted**: the call count did not change (still 2) and equal 13 → 11 |
| `?RiverFlowsThroughForeigner@TOcean` | 1 / 4 | the candidate is a **stub** (`return 0xff;`) against a 436-byte target — a reconstruction, not a codegen fix | — | not attempted (needs the real body) |
| `?OccupyBy@TZone` | 11 / 12 | the candidate has one virtual call more; the target's two `PickPennantIngotTile` sites use **different** vtable bases (`[eax+0x54]` and `[edx+0x54]`) while ours uses `[eax+0x54]` twice | — | analysed, not yet attempted |
| `?GetNavalAuthority`, `?BuildPort`, `?ReadFrom@TOcean`, `?ExposeNeighborsTo` | 23/12, 24/17, 29/24, 11/7 | the target calls into the game's string/stream machinery that this module stubs — reconstruction work, not codegen | — | out of scope for a measured round |
| `?UpdateOccupants@TOcean` | 18 / 18 | **already matching** since round 22 | — | — |

### `?UpdateOccupants@TOcean` — the materialised range-test flag, one more shape
The target's flag is `mov edx,1` (the true value) / `jmp` over `xor edx,edx` (the false value) / `test dl,dl` — a register-resident flag
assigned in both arms and tested separately. Four spellings were tried:

| spelling | result |
|---|---|
| the range tests as `bool` locals | inert (equal 91) |
| an `int` flag assigned 1/0 in both arms | inert (equal 91) |
| the flag initialised to 0 and assigned in one arm, then tested separately | **reverted**: equal 91 → 85, first_difference +0x54 → +0x4b (backward) |
| a `volatile int` flag | not attempted — the target keeps the flag in a **register** (`edx`), and a volatile local would force a memory round-trip |

The `movsx ax` + `neg eax` pair (a signed 16-bit load whose 32-bit negation sees the zero-extended upper half) is a quirk of the
game's original source; `-(unsigned short)o` and an `unsigned short` owner both regressed (91 → 83), so this is recorded as a wall.

### The single-byte members
`?DimAll@TZone` was tried with a `char *` local and a subscript (`p[i - 0x79]`, the target's base/index shape): **reverted** — equal
38 → 28 with the first difference moving backward from +0x2a to +0x6 (the same result as round 14's attempt).
`?GetSafestNearbyZoneFor@TZone`'s single byte is the `&` operand order, which VC5 canonicalises (re-confirmed in rounds 19/20 with
mask-first and differently typed operands).

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?EnumerateConnections@TOcean` | 21 / +0x7 / 531 | 17 / +0x7 / 539 | reverted — the duplicated `GetZoneAt` call removed |
| `?LightUp@TZone` | 13 / +0x0 / 263 | 11 / +0x0 / 265 | reverted — `#pragma auto_inline(off)` |
| `?DimAll@TZone` | 38 / +0x2a / 1 | 28 / +0x6 / 11 | reverted — a `char *` local + subscript |
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 85 / +0x4b / 475 | reverted — the flag initialised to 0 and assigned in one arm |

## Round 25: the reconstruction front measured against the game's data tables (no source change survived)

**No source change shipped.** Every experiment was measured and reverted; the fresh compile reproduces `build-a/UOcean.obj`
byte-identically apart from the COFF timestamp, so the round-23 binaries/evidence/SHAs stand (139 compared / 95 exact / 0 missing,
data 95/95, a==b, audit clean).

### `?RiverFlowsThroughForeigner@TOcean` and `?GetRiverExit` — why the stubs cannot be transcribed faithfully
Both candidates are stubs (`return 0xff;` and `return 0;`) against 436- and 393-byte targets. Reading the targets shows why the
reconstruction front is **blocked on the game's data tables**, not on the code shape:

- `?RiverFlowsThroughForeigner` (0x5b11f0) reads two game tables: `mov ax, word ptr [edx*2 + 0x7076d2]` (a terrain → value table) and
  `mov si, word ptr [edx*2 + 0x707708]` (a per-tile table), plus the tile's stride (`tile*40` ✓) and `table_[tile].field4` / `+2`.
- `?GetRiverExit` (0x5b0ff0) reads **the same two tables** (0x7076d2 and 0x707708) and makes exactly **one** call
  (`call 0xffe51e95`) — the candidate's stub makes none, and the target's single call is a game helper the module only stubs.

The module has no equivalent of those word tables (`seaDistances` is a *byte* table built at runtime by `depthfill`, and the target's
0x707708 table is a *word* table of different content), and transcribing a table's contents into the source would mean a number array
in the candidate — which the input audit counts (`number_arrays`, currently 0) and the round's rules forbid as copied reference bytes.
So both stubs stay as they are until the table semantics can be derived rather than transcribed.

### `?OccupyBy@TZone` — the two `PickPennantIngotTile` receivers
The target's two sites are `mov eax,[esi]; mov ecx,esi; call [eax+0x54]` (+0x0ad/+0x0b1) and `mov ecx,esi; call [edx+0x54]`
(+0x0eb/+0x0ed) — **both on `this`**, only the vtable base register differs (eax vs edx), so the agenda's "a different receiver"
restructuring does not apply: the difference is the allocator's, and the candidate's extra call is elsewhere (the candidate emits four
slot-0x60 virtual calls where the target emits three). Two attempts were made and both regressed: `#pragma auto_inline(off)` on
`?LightUp` (the count did not change and equal 13 → 11) and the byte-form mask test (the target's `mov al,byte ptr [esi+0x10]` /
`shl dl,cl` / `test al,dl`) — the candidate's short field is compared 16-bit, and forcing the byte form gave equal 12 → 9.

### `?UpdateOccupants@TOcean`'s materialised range-test flag — one new shape
The target's flag is a register-resident 32-bit value assigned in both arms (`mov edx,1` / `jmp` over `xor edx,edx`) and tested
separately. The hypothesis that VC5 uses the branch form for *wider* comparisons was tested with `long` operands
(`(long)(char)o >= (long)7 && …`): **inert** (equal 91, first_difference +0x54). The remaining untried variant is an unsigned
comparison with an unsigned comparison operand, which is left for the next pass along with a `volatile int` flag (which the target's
register-resident flag argues against).

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 91 / +0x54 / 469 | inert — the range test with `long` operands |
| `?OccupyBy@TZone` | 12 / +0x3 / 347 | 9 / +0x3 / 350 | reverted — the byte-form mask test |

## Round 26: the two tables DERIVED — and what that bounds for this module (no source change shipped)

**No source change shipped.** Every experiment was measured and reverted. **End-of-round integrity check**: a fresh compile of the
source on disk differs from the canonical `build-a/UOcean.obj` only in `.bss` (the 4-byte COFF timestamp), and the per-member table is
identical — so the source still compiles to the canonical object, and no canonical rebuild or evidence regeneration was needed
(139 compared / 95 exact / 0 missing, data 95/95, a==b, audit clean).

### `?RiverFlowsThroughForeigner@TOcean` / `?GetRiverExit` — the two tables are DERIVED, and what is left
Reading the two targets' lookups and the tables' contents (read-only from the pinned image) identifies them without transcribing them:

| table | address | index | contents | meaning |
|---|---|---|---|---|
| A | 0x7076d2 | `terrain - 0x10` (the target range-checks the index to 0x0b..0x1a, i.e. the **terrains 0x1b..0x2a**) | `[0,1,2,2,3,3,4,4,4,4,5,5,6,6,7,8]` over the used range | the **terrain → sea-zone index** map: it says which of the game's nine seas each sea-terrain belongs to (the sea terrains are not contiguous, hence the irregular sequence) |
| B | 0x707708 | the sea-zone index from table A | `[0,2,0,3,0,4,1,3,1,…]` | the **sea-zone → position** map (a row/column pair packed into a word) |

So the target's two-step lookup (`tableA[terrain] → tableB[zone]`) is a **flattened form of the module's own sea-zone data**: the module
already reaches the sea zones through `gOceanMgr->zones_[terrain - 0x16]` (the same nine zones), so the *positions* (table B) are
derivable from the zone objects ✓. What is **not** derivable from anything this module reconstructs is table **A** — which terrain
belongs to which sea encodes the **game map's layout**, a property of the map data the module does not carry. A faithful transcription of
`?RiverFlowsThroughForeigner` (436 B) and `?GetRiverExit` (393 B) therefore needs table A, and table A cannot be expressed as a
computed function over what the module has — only as a transcribed table, which the input audit counts (`number_arrays`, currently 0)
and the round rules forbid. **That bounds this module's ceiling**: two members (plus the ones behind the same tables) stay out of reach
until the map→sea assignment is available from another source.

### `?OccupyBy@TZone` — the fourth slot-0x60 call located
The candidate emits **four** slot-0x60 virtual calls (`ShowFocusIngot`): +0x05f (`push 1`), +0x14d (`push 0`), +0x15d (`push 1`),
+0x16d (`push 0`). The source contains only **three** calls — `ShowFocusIngot(1)` in the first block, `ShowFocusIngot(1)` in the node
loop and `ShowFocusIngot(0)` at the end — so the extra one is a **duplicate of the final `ShowFocusIngot(0)`**, produced because two
paths reach it (the mask test failing and the node loop ending) and VC5 does not tail-merge them. The target emits three (the early
`ShowFocusIngot(1)` plus an adjacent pair at +0x179/+0x191), i.e. its final call is reached by **one** path. Two candidate fixes were
tried and both regressed: `#pragma auto_inline(off)` on `?LightUp` (the count did not change; equal 13 → 11) and the byte-form mask test
(equal 12 → 9). The remaining fix — restructuring so the final `ShowFocusIngot(0)` has a single predecessor — was not attempted.

### `?UpdateOccupants@TOcean`'s materialised range-test flag
The `long`-operand hypothesis (VC5 uses the branch form for wider comparisons) was **inert** (equal 91, first_difference +0x54). Still
untried: an unsigned comparison, and an `int` flag whose arms produce a 0/1 **value** rather than a bool.

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 91 / +0x54 / 469 | inert — the range test with `long` operands |
| `?OccupyBy@TZone` | 12 / +0x3 / 347 | 9 / +0x3 / 350 | reverted — the byte-form mask test |

## Round 27: OccupyBy's duplicated tail call removed (the emitted count now matches the target)

**Moved: `?OccupyBy@TZone@@QAEXF@Z` (equal 12 / first_difference +0x3 / differing 347 → equal 13 / first_difference +0x3 /
differing 346).** The candidate emitted **four** slot-0x60 virtual calls (`ShowFocusIngot`) where its source contains only three
(+0x05f `push 1`, +0x14d `push 0`, +0x15d `push 1`, +0x16d `push 0`): two paths reached the final `ShowFocusIngot(0)` — the mask test
failing and the node loop ending — and VC5 duplicated the tail instead of merging it. Funnelling the two paths through one exit with an
`int show` flag gives **three** slot-0x60 calls and an emitted total of **11**, the target's count ✓ (the target emits
`[edx+0x60]`, `[eax+0x54]`, `[edx+0x54]`, `[edx+0x60]`, `[edx+0x60]` — the same three/five split). The `char show` spelling also reached
11 calls but one byte fewer (equal 11), so the `int` flag was kept.

### `?LightUp@TZone` — the remaining gap is a reconstruction, not codegen
The target's LightUp **binary-searches the provinces array** with a game helper — twice: `push key; push array; call <helper>` (the
lookup at +0xb5) and `push (count*4+4); push array; call <helper>` (the insert position at +0xcd), with the result stored back into
`this->provinces`. The candidate's loop merely sets `ACHAR(p,0x43) = 1` on every province, so the two helper calls (and the array
insertion) have no counterpart in the candidate — the module does not carry that game routine, so the gap is a reconstruction item.

### `?UpdateOccupants@TOcean`'s materialised range-test flag
The **unsigned** comparison was tried ((unsigned char)o >= 7u && …) and **regressed** (equal 91 → 89, first_difference +0x54 → +0x53);
the `long`-operand form was inert. The remaining shape — an `int` flag whose arms produce a 0/1 **value** (not a bool) — is already in the
source and is inert as well; the target's `mov edx,1` / `jmp` over `xor edx,edx` / `test dl,dl` therefore needs a source construct that
keeps the flag materialised, which has not been found.

### The table-bound members are NOT re-attempted
`?RiverFlowsThroughForeigner@TOcean` (436 B) and `?GetRiverExit` (393 B) stay blocked on **table A** (0x7076d2, the terrain → sea-zone
map), which encodes the game's map layout and is derivable from nothing this module reconstructs; only a transcribed number array would
express it, and that is out of bounds for the input audit. The conclusion stays in RESULT.md as the module's ceiling.

### Measured and reverted (equal / first_difference / differing)
| member | before | after | verdict |
|---|---|---|---|
| `?OccupyBy@TZone` | 12 / +0x3 / 347 | **13 / +0x3 / 346** | **accepted** — the final `ShowFocusIngot(0)` funnelled through one exit (11 calls = the target's) |
| `?OccupyBy@TZone` | 12 / +0x3 / 347 | 11 / +0x3 / 348 | reverted — the same fix with a `char` flag (11 calls but one byte fewer) |
| `?UpdateOccupants@TOcean` | 91 / +0x54 / 469 | 89 / +0x53 / 471 | reverted — the unsigned range comparison |

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest (both builds): `376d40c1dad858203a658c5d37f3269fd198a96ceed33476249d885c7b811b92`
- Object (code): 139 code members, compared 139/139, missing 0, exact outside relocations 95/139, raw exact 21, bytes compared 17,891, equal 6,477, relocation bytes 2,572.
- Linked (code): compared 139/139, missing 0, exact 20/139, exact bytes 391, exact with padding 20/139 (592 padded bytes).
- Gaps: compared 18, exact 18, exact bytes 336, layout differences 2.
- Data: 16 objects, missing 0, bytes compared 95, equal 95, raw exact 6, exact outside relocations 9, relocation bytes 292.

## Round 2: what closed, what moved, what is stopped

Closed this round:
- `?ReconsiderFocusIngot@TZone@@QAEXXZ` — the `show` local must be uninitialized with late assignment (the store-0 sits in the exit block, not before the guard): a `goto` around the loop gives the target's two exit blocks; `int c` from `GetPlayerCountry`, `(char)(1 << (short)c)` byte mask (`movsx ecx,si` at the shift).
- `?depthfill@@YAHPAF@Z` — the outer scan counter is a `short idx` with the loop condition at the bottom (`cmp ax,0x1950 / jl`); the previous mid-loop `if (idx > 0x194f)` let VC5 strength-reduce the index into the offset register (`cmp ebx,0x3f458`).

Reduced:
- `?AssembleTaskForce@TZone` 181→40 — the task force is constructed, not allocated raw: `TTaskForce` got a constructor (`TTaskForce(TZone*, short)`, sizeof 0x34) so `new TTaskForce(this, country)` produces the target's SEH/EH scope (`fs:[0]` frame), the 0x34 `operator new` and the two-argument constructor call. Remaining 40: register homes (target holds the raw `country` param in ebx and `c` in esi; ours swaps them).
- `?GetLastPort@TPortZone` 48→11 — the first walk variable must be a separate local (`w`) copied into `z` (`mov edi,esi` at the merge point) before the second loop.
- `?IsVisibleToCountry@TZone` 62→9 — inverted guard with return-1 at the end (`if (!(bit & field10_)) { loop...; return 0; } return 1;`) places both returns as tail blocks. Remaining 9: `xor eax,eax`/`mov eax,1` (full-register return stores) vs our byte forms.

Stopped after two inert attempts each (recorded so no future pass repeats them):
- `?DimAll@TZone` (1 byte): the store's SIB encoding — five source forms (ACHAR macro, subscript, offset-subscript, int-cast arithmetic, pointer-typed local) all put the counter in the SIB base; the target keeps the pointer there. A pointer local also hoists the `gMapMgr` load and perturbs the first loop's registers.
- `?LightDistanceRecursive@TZone` (7 bytes): the `neighbors_.count_` load always schedules above the `field48_` store (both source orders, `for`-init, and a `char*`-based store tried).
- `?NukePort@TOcean` (22 bytes): the port home register — a second named receiver variable is coalesced back into one by the optimizer; compare order and the unguarded `p->Free()` are already exact.
- `?HasFreeShipsOfPlayer@TZone` (9 bytes): flag/scratch/busy byte-register homes; a named `flag` local and a `BOOL`-cast `busy` were inert.
- `?IsEnemyControlled@TZone` (43 bytes): mask/country register homes; condition reorder and a named country local inert.
- `?CanBeTargetOf@TPortZone` (57 bytes): shared return tails vs inline returns; nested-guard form loses the `setg` bool, kept the `bool ok` + `fc != own` shape.
- `?GetLandPortAt@TOcean` (43 bytes): the `field1c` bit test always folds to `test byte ptr [..],4` (named `unsigned char` local tried); prologue load order (tile-first vs gMapMgr-first) not moved by a table local.
- `?GetPortAt@TPortZone` (61 bytes), `?AttachNeighbors@TPortZone` (46 bytes: the two-step `movsx ax`/`movsx eax` chain), `?GetPortZone(TCity*)` (86 bytes: dword-load/16-bit-compare vs word-load/32-bit-compare).

Regression note: `?GetSafestNearbyZoneFor@TZone` was exact after round 1 and is now 1 byte off (`test dl,al` vs `test al,dl` on the same tree) — adding the `TTaskForce` constructor changed the translation unit's internal encoder state. Swapping the `&` operands did not restore it; the net member count is still +1 exact over round 1.

## What closed the seven residual functions this pass

- `?GetSeniorOfficerOf@TZone@@QBEPAVTAdmiral@@H@Z` — the `0x598a40` helper is a `__thiscall` member, not a free function: declared `TNode::PickSeniorNode(TNode*, char)` and called on the accumulator (`found = found->PickSeniorNode(n, 0)`, `this` starts null). The tail returns in positive order: `if (found) return APTR(found, 0x24); return 0;`.
- `?GetSafestNearbyZoneFor@TZone@@QBEPAV1@F@Z` — the guard is `!IsPortZone() || IsFriendlyWith(country)`; the counter loop is a do-while pointer walk over `gGreatPowers` with a `short` counter and an 8-bit mask (`(unsigned char)field10_ & (unsigned char)(1 << c)`); `0x522ca0` is a `__thiscall` member of `TSimMgr` (`gSimMgr->H_522ca0(country, c)`); the loop-back compare must be signed (`(long)p < (long)&gGreatPowers[6]` → `jl`, not pointer `jb`); `if (cnt > best)` (not `best < cnt`).
- `?GetEnemyStrengthAssessmentVs@TZone@@QBEHF@Z` — the same walk, with the bit test inline in the condition (no hoisted `bit` local), `short i`, signed compare, member call; `long cnt`.
- `?GetPortZone@TOcean@@QBEPAVTPortZone@@F@Z` — the tile compare is `(short)gMapMgr->table_[p->field4c_].field3 == tile` (sign-extended byte against the short argument), and the loop's tail return is `return p` (merged exit), not `return 0`.
- `?IsPatrolledBy@TZone@@QBEDH@Z`, `?GetPatrolMask@TZone@@QBEHXZ` — the owner/type test materializes a `BOOL` local (`BOOL hit = type == 3 || type == 4;`, read once) tested through a `(char)` cast (`if ((char)hit)` → full-register init stores, byte test), raw shift counts (`1 << ACHAR(n, 0x18)`, no `& 0x1f`), and `IsPatrolledBy` returns `mask | (1 << country)` raw.
- `?IsEnemyOf@TPortZone@@UBEDF@Z` — `0x5231e0` is the second `__thiscall` `TSimMgr` member; the call is `gSimMgr->H_5231e0(own, country)` (no stack cleanup at the call site).

## Codegen levers confirmed on this module (for the next pass)

- `__thiscall` helpers reached as members (`TNode::PickSeniorNode`, `TSimMgr::H_522ca0/H_5231e0`) — the object compares must see `mov ecx, this` before the call and no caller cleanup.
- `BOOL`/`(char)` local for a relational used in an `if`: full-register init (`xor ecx,ecx`/`mov ecx,1`) with a byte test (`test cl,cl`); `bool` alone gives byte stores, `?:` alone gives the wrong branch layout.
- Signed loop-back compares: `while ((long)p < (long)&array[N])` for pointer walks (`jl`, not `jb`).
- Port-scan field order in the target is declaration order (`+0xc`, `+0x24`, `+0x4c`), and scans end with an unconditional virtual call (`NukePort`: `p->Free()` unguarded, tail return of the loop variable).
- Subscript forms fix SIB encoding in most sites (`((char *)ptr)[i - k]` still encodes base=index here; DimAll's store is one SIB byte off: target `[edx+eax-0x79]`, ours `[eax+edx-0x79]`).
- Store/load order around a field store and a sibling load is scheduler-settled; `LightDistanceRecursive` keeps one ordering difference (7 bytes) that neither source order nor a `char*` store changed.

## Unresolved code mismatches (43)

41 code members remain non-exact in the object (all still define the correct symbol and size): `??0TZone`, `ExposeTo`, `ExposeNeighborsTo`, `GetStrategicValue`, `CalculateYourGeometry`, `NameThyself` (TZone and TPortZone), `OccupyBy`, `PickIngotTileRadially`, `PickIngotTile` (TZone and TPortZone), `PickPennantIngotTile`, `ITScore`, `PickAdjacentFreeTile`, `PickInvasionIngotTile`, `GetSafestNearbyZoneFor` (1 byte: test-operand encoding flipped by unit-state perturbation), `ShowFocusIngot`, `GetNavalAuthority`, `HasFreeShipsOfPlayer` (9 bytes: flag/scratch/busy byte-register homes), `DimAll` (1 SIB byte), `GetDistanceTo`, `AttachNeighbors`, `CanBeTargetOf@TPortZone`, `Free@TOcean`, `ReadFrom@TOcean`, `WriteTo@TOcean`, `bestcenter`, `SetNumSeaZones`, `UpdateOccupants`, `NameSeasAtRandom`, `GetZoneAt`, `GetPortZone` (short), `GetRiverExit`, `RiverFlowsThroughForeigner`, `EnumerateBeaches`, `EnumerateConnections`, `NukePort` (22 bytes: port home register eax vs ecx), `CommitForce`, `ForgetForce`, `GetLandPortAt`, `Add@set<TZone*>`, `Add@set<Province*>`. Closed in round 1: `GetSeniorOfficerOf`, `GetEnemyStrengthAssessmentVs`, `GetPortZone(short)`, `IsPatrolledBy`, `GetPatrolMask`, `IsEnemyOf@TPortZone`; closed in round 2: `ReconsiderFocusIngot`, `depthfill`; closed in round 4: `Free@TPortZone`; closed in round 14: `SetPoliticalIndex@TZone`, `GetPortAt@TPortZone`; closed in round 14: `GetPortZone@TOcean(TCity*)`, `LightDistanceRecursive@TZone`, `AssembleTaskForce@TZone`; closed in round 15: `GetLastPort@TPortZone`; closed in round 17: `IsVisibleToCountry@TZone` (int return); closed in round 20: `IsEnemyControlled@TZone`; closed in round 28: `LightUp@TZone`; closed in round 29: `AssembleUIForce@TOcean`, `SetNumSeaZones@TOcean`. All data rows and the remaining 98 code members are exact outside relocations.

## Two-build comparison

- `build-a/UOcean.obj`: 73,661 bytes, SHA-256 `4de2e76207b28ac1fccbe2d12b754fa6b9ac5373f0a6b4247a1f99dc8146e210`
- `build-b/UOcean.obj`: 73,661 bytes, SHA-256 `d9d4054ead69ba4fa20acbf50a9906b58ecee0fd7e8e1185312bbe8e8389e4d6`
- `build-a/host.exe`: 375,808 bytes, SHA-256 `7cdb2051987a2b725cb2ea047c0a942ffa13634964489b7b979dadcece7c9803`
- `build-b/host.exe`: 375,808 bytes, SHA-256 `ea1595506b2492a8636d3da83f050059b038a9e6abfd595d97b7c03225f6da15`
- `build-a/host.obj`: 80,349 bytes, SHA-256 `020d353aae45bc2f86c795130995bcb6596d483c82dfc13900bcfea76d8ac503`
- `build-b/host.obj`: 80,349 bytes, SHA-256 `6ab0cc7707a0ee27af10b7c8d142367a8b140d3312b993cb5dca763f73014528`
- `build-a/host.map`: 333,734 bytes, SHA-256 `9a31cb14f1f2e556e858481d9dc9a66221fc431f4f23d038a8f3b0c065c10d9d`
- `build-b/host.map`: 333,734 bytes, SHA-256 `6c0d3ff9be7fcf59a81069448f5fd67e1f3f52a9c3e5a606c240ba99ee5295e3`
- `cmp` shows build-a/build-b differ only at the COFF timestamp byte (byte 5) in `UOcean.obj`/`host.obj`, the PE timestamp byte in `host.exe`, and the two timestamp characters in `host.map`; the evidence member rows/summaries are identical.

## Input audit

- `input_audit_uocn_public.json`: 3 source files, 4399 lines, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in the reference; 0 placeholder marker lines; 296 empty bodies (mostly external/host stubs and inline declarations), 42 constant-returning bodies (host stubs/simple getters), and 10 string literals, 10 found in the reference (class names/string literals). The target binary was used read-only as the comparison oracle only.

## Exact ledger expectation (code members exact in object)

```
function 0x005ab570 21 _$E157
function 0x005ab5a0 21 _$E160
function 0x005ab5d0 30 _$E163
function 0x005ab600 205 ?AdjacentTile@@YAFFF@Z
function 0x005ab710 178 ?IndiscriminateAdjacentTile@@YAFFF@Z
function 0x005ab800 171 ?AdjacentRowCol@@YADAAH0H@Z
function 0x005ab8e0 25 ?IsLegalTile@@YADF@Z
function 0x005ab910 87 ?CreateObject@TZone@@SGPAVCObject@@XZ
function 0x005ab990 6 ?GetRuntimeClass@TZone@@UBEPAUCRuntimeClass@@XZ
function 0x005abae0 3 ?IsSeaZone@TZone@@UBEDXZ
function 0x005abb00 3 ?IsPortZone@TZone@@UBEDXZ
function 0x005abb20 3 ?IsProvincial@TZone@@UBEDXZ
function 0x005abb40 5 ?IsFriendlyWith@TZone@@UBEDF@Z
function 0x005abb60 5 ?IsEnemyOf@TZone@@UBEDF@Z
function 0x005abb80 12 ?CanBeTargetOf@TZone@@UBEDPAVTTaskForce@@@Z
function 0x005abba0 23 ??1?$set@PAVTZone@@@@QAE@XZ
function 0x005abbd0 23 ??1?$set@PAUProvince@@@@QAE@XZ
function 0x005abc00 1 ?IZone@TZone@@QAEXXZ
function 0x005abc20 65 ?Free@TZone@@UAEXXZ
function 0x005abc90 54 ?Vanish@TZone@@QAEXXZ
function 0x005abce0 240 ?ReadFrom@TZone@@UAEXPAVTStream@@@Z
function 0x005abe10 137 ?WriteTo@TZone@@UAEXPAVTStream@@@Z
function 0x005abed0 16 ?GetName@TZone@@UBEXAAVCStr255@@@Z
function 0x005abef0 16 ?GetNameWithCode@TZone@@UBEXAAVCStr255@@@Z
function 0x005abf10 14 ?GetIndex@TZone@@QBEFXZ
function 0x005abf30 23 ?GetLast@TZone@@SAPAV1@XZ
function 0x005abf60 47 ?GetNth@TZone@@SAPAV1@F@Z
function 0x005ac540 16 ?AddNeighbor@TZone@@QAEXPAV1@@Z
function 0x005ac560 81 ?HasNeighbor@TZone@@QAEDPAV1@@Z
function 0x005ac5e0 16 ?AddNeighbor@TZone@@QAEXPAUProvince@@@Z
function 0x005ac600 81 ?HasNeighbor@TZone@@QAEDPAUProvince@@@Z
function 0x005ac680 102 ?HasNeighbor@TZone@@QAEDF@Z
function 0x005ac710 73 ?IsAdjacentToCountry@TZone@@QBEDF@Z
function 0x005ac780 96 ?IsAdjacentToOldWorld@TZone@@QBEDXZ
function 0x005ac800 96 ?IsAdjacentToNewWorld@TZone@@QBEDXZ
function 0x005adcc0 128 ?ReconsiderFocusIngot@TZone@@QAEXXZ
function 0x005ae190 78 ?GetSeniorOfficerOf@TZone@@QBEPAVTAdmiral@@H@Z
function 0x005ae920 84 ?GetEnemyStrengthAssessmentVs@TZone@@QBEHF@Z
function 0x005ae9a0 97 ?IsPatrolledBy@TZone@@QBEDH@Z
function 0x005aea30 84 ?GetPatrolMask@TZone@@QBEHXZ
function 0x005aeb80 86 ?CreateObject@TPortZone@@SGPAVCObject@@XZ
function 0x005aec00 3 ?IsSeaZone@TPortZone@@UBEDXZ
function 0x005aec20 3 ?IsPortZone@TPortZone@@UBEDXZ
function 0x005aec40 3 ?IsProvincial@TPortZone@@UBEDXZ
function 0x005aec60 6 ?GetRuntimeClass@TPortZone@@UBEPAUCRuntimeClass@@XZ
function 0x005aec80 24 ??0TPortZone@@QAE@XZ
function 0x005aecb0 30 ??_GTPortZone@@UAEPAXI@Z
function 0x005aece0 171 ??1TPortZone@@UAE@XZ
function 0x005aedc0 62 ??0TPortZone@@QAE@H@Z
function 0x005aee10 32 ?ReadFrom@TPortZone@@UAEXPAVTStream@@@Z
function 0x005aee40 32 ?WriteTo@TPortZone@@UAEXPAVTStream@@@Z
function 0x005aeab0 159 ?IsEnemyControlled@TZone@@QBEDH@Z
function 0x005af010 1 ?DetachNeighbors@TPortZone@@QAEXXZ
function 0x005af030 127 ?Free@TPortZone@@UAEXXZ
function 0x005af0d0 37 ?IsFriendlyWith@TPortZone@@UBEDF@Z
function 0x005af110 42 ?IsEnemyOf@TPortZone@@UBEDF@Z
function 0x005af150 23 ?GetOwner@TPortZone@@QBEFXZ
function 0x005af180 23 ?GetOriginalOwner@TPortZone@@QBEFXZ
function 0x005af1b0 105 ?GetPortAt@TPortZone@@SAPAV1@F@Z
function 0x005af240 38 ?GetFirstPort@TPortZone@@SAPAV1@XZ
function 0x005af300 35 ?GetNextPort@TPortZone@@QBEPAV1@XZ
function 0x005af340 35 ?GetPrevPort@TPortZone@@QBEPAV1@XZ
function 0x005af6a0 43 ?CreateObject@TOcean@@SGPAVCObject@@XZ
function 0x005af6e0 30 ??_GTOcean@@UAEPAXI@Z
function 0x005af710 7 ??1TOcean@@UAE@XZ
function 0x005af730 6 ?GetRuntimeClass@TOcean@@UBEPAUCRuntimeClass@@XZ
function 0x005af750 21 ?IOcean@TOcean@@QAEXXZ
function 0x005afcd0 171 ??1TZone@@UAE@XZ
function 0x005afdb0 80 ??_ETZone@@UAEPAXI@Z
function 0x005ae680 93 ?LightDistanceRecursive@TZone@@QAEXF@Z
function 0x005af280 84 ?GetLastPort@TPortZone@@SAPAV1@XZ
function 0x005b0040 211 ?depthfill@@YAHPAF@Z
function 0x005b0970 23 ?Sea@TOcean@@QAEPAVTZone@@F@Z
function 0x005b09a0 20 ?Seath@TOcean@@QAEPAVTZone@@F@Z
function 0x005b09d0 53 ?GetProvinceAt@TOcean@@QBEPAUProvince@@F@Z
function 0x005b0b40 118 ?GetPortZone@TOcean@@QBEPAVTPortZone@@PAVTCity@@@Z
function 0x005b0be0 114 ?GetPortZone@TOcean@@QBEPAVTPortZone@@F@Z
function 0x005b1b70 22 ?GetDialog@TOcean@@QAEPAVTOceanDialog@@XZ
function 0x005b1ba0 43 ?GetAverageSeaZoneValue@TOcean@@QAEJXZ
function 0x005b1be0 95 ?GetSeaZoneAdjacentTo@TOcean@@QAEPAVTZone@@J@Z
function 0x005b1e50 124 ?Add@?$stretch@PAVTZone@@@@UAEABQAVTZone@@PAV2@@Z
function 0x005b1fd0 124 ?Add@?$stretch@PAUProvince@@@@UAEABQAUProvince@@PAU2@@Z
function 0x005b2070 94 ?OverStretch@?$stretch@PAUProvince@@@@QAEXI@Z
function 0x005b20f0 13 _$E168
function 0x005b2110 13 _$E171
function 0x005b2130 23 _$E174
function 0x005b2160 23 _$E177
function 0x005b2190 30 _$E180
function 0x005b21c0 21 _$E183
function 0x005b21f0 21 _$E186
function 0x005b2220 30 _$E189
function 0x005b2250 11 _$E192
```

## Interrupted-round repair (2026-12-30, session quota exhaustion)

The round that followed the last verified state was killed mid-experiment by the provider's weekly limit. The source was left newer than the canonical builds. Repair: the interrupted source was compiled and measured (this module: exact counts unchanged from the last verified round, see the evidence above), the canonical builds a/b were rebuilt from it, evidence and input audit regenerated, a==b verified. `ucitydialogs` additionally needed three mechanical host.cpp fixes from the half-applied edit (v92 and GetUnits signatures aligned to decls.h, one duplicated TSimMgr::Sound definition removed). No member count changed by the repair.

## Round 28: LightUp closed — the "game helper" was CRT realloc, and the loop reads its element twice (2026-12-31)

**Closed: `?LightUp@TZone@@QAEXFD@Z` (object 13/276 unmasked equal, first_difference +0x0, 1 relocation → exact outside relocations: 268/268 unmasked, 3 relocations; built length now exact 279 = 279).** Module 95/139 → **96/139**; equal bytes 6,477 → 6,732; compared 17,891 → 17,883; relocation bytes 2,572 → 2,580. All other 138 code members and all 16 data rows unchanged (member-by-member check against the canonical evidence: 0 regressions, 0 movements).

### The decode (round 27's premise refuted)

The target's LightUp (0x5ae3c0, 280 B) was disassembled in full. Round 27's reading — "binary-searches the provinces array with a game helper, `push key; push array; call <helper>` at +0xb5 and `push (count*4+4); push array; call <helper>` at +0xcd" — is **wrong on both counts**:

- The helper at **0x683420 is the CRT `realloc`** (statically linked): its prologue is the textbook `realloc(size==0 → free, ptr==0 → malloc, size rounded up to 16, `_lock(9)` heap lock)`. The two calls are `realloc(data_, (i+1)*8)` — OverStretch's primary path — and `realloc(data_, (i+1)*4)` — the `!p` fallback into `Stretch(size)` (note `lea edx,[edi*4+4]` = (i+1)*4 with i = count−1, not "count*4+4").
- There is **no binary search**: the whole block is the inline expansion of `stretch<Province*>::operator[](i)` (`if (i >= capacity_) OverStretch(i+1); if (i >= count_) count_ = i+1; return data_[i];`) behind the backward province loop. Round 3's note ("writes through the growing provinces_.operator[], not Get") was right and is now confirmed byte-level.
- The recursive `call 0x401050` is an **incremental-link jump thunk back to LightUp itself** (`jmp 0x5ae3c0`) — the target's own self-call, not an import; the object-level relocation mask covers it, as before.

Because the "helper" is CRT realloc and the module already references it (the `stretch` template's own `Stretch`/`OverStretch`), **no declaration/definition split and no host.cpp stub was needed** — the round's prepared stub recipe was never used. Using `provinces_[i]` brings the two realloc calls in through the template naturally.

### Semantic audit (each verdict against the target's instructions)

| # | item | target | verdict |
|---|---|---|---|
| 1 | guard `field48_ <= distance` | `cmp word [esi+0x48],bp / jg exit` (signed) | CLEARED (already exact) |
| 2 | `field48_ = distance + 1` | `lea eax,[ebp+1] / mov word [esi+0x48],ax` | CLEARED |
| 3 | `distance <= 0` skips the neighbour loop | `test bp,bp / jle` | CLEARED |
| 4 | neighbour walk i = count−1 … 0 | `mov edi,[esi+0x34] / dec / js` … `dec / jns` | CLEARED (`while (--n >= 0)`) |
| 5 | element access bounds-checked, null past end | the `Get(n)` inline form, **emitted twice** | FIXED — see below |
| 6 | filter `flag ||` virtual slot | `test bl,bl / jne(skip)`; `call [edx+0x34]` = **slot 13 IsSeaZone**; candidate called `[eax+0x38]` slot 14 (IsPortZone) | **FIXED** — `z->IsSeaZone()` |
| 7 | recursion args | `push 0` — **constant flag 0**, not the parameter | **FIXED** — `LightUp(distance - 1, 0)` |
| 8 | province guard `distance > 0 && flag` | `test bp,bp / jle exit; test bl,bl / je exit` | CLEARED (order already right) |
| 9 | province walk i = count−1 … 0 | `mov edi,[esi+0x44] / dec / js` | CLEARED |
| 10 | write through `provinces_[i]` (growth inline) | full operator[] expansion with both realloc calls + count update | **FIXED** — was `Get(i)` |
| 11 | **no null test on the element** | `mov edx,[ecx+edi*4]; mov byte [edx+0x43],1` unconditional | **FIXED** — `if (p)` removed |
| 12 | store `((char*)p)[0x43] = 1` | `mov byte [edx+0x43],1` | CLEARED |

### The decisive lever: spell the element read twice

With the three semantic fixes the member moved 13/276 → 27/241 — the whole province half matched structurally, but the neighbour loop still homed `z` in a callee-saved register (one load, reused across the virtual call) where the target emits **two independent bounds-checked `Get(n)` evaluations** (before the filter, again before the recursive call — `mov ecx,[eax]` reloads the element; nothing survives the virtual call). Writing the loop without a named element local —

```cpp
if (flag || neighbors_.Get(n)->IsSeaZone())
    neighbors_.Get(n)->LightUp(distance - 1, 0);
```

— reproduces the target's two accesses and collapsed the member to exact outside relocations in one compile (uocn-r28b1). VC5 does not CSE the two inline `Get` bodies across the virtual call, so the double read is also semantically faithful: it is what the target's own code does.

### Second item: `??0TZone@@QAE@XZ` (61 differing bytes — smallest residual with no recorded wall)

Walls checked before picking: `DimAll` (1 B, SIB — round 2, five forms), `GetSafestNearbyZoneFor` (1 B, test-operand — rounds 19/20), `HasFreeShipsOfPlayer` (9 B, byte-register homes — round 2), `NukePort` (22 B, port home — round 2), `GetLandPortAt` (39 B — round 2), `CanBeTargetOf@TPortZone` (45 B — round 2), `AttachNeighbors` (46 B — round 2, movsx chain), `RiverFlowsThroughForeigner`/`GetRiverExit` (table A), `UpdateOccupants` (materialised flag), `OccupyBy` (done r27). `??0TZone` (96/157 unmasked) has never been attempted in any round.

Decode: the ctor matches the target byte-for-byte except (a) the target materialises the byte-flag constants with a **redundant `mov al,0xff`** before the three stores (`[esi+0x12]`=al, `[esi+0x13]`=bl, `[esi+0x14]`=al) — ours reuses AL from `or eax,-1` and is 2 bytes shorter, shifting every later byte; (b) the target loads `TZone::fFirst` into **EDX** (`mov edx,[0x75ccb8] / mov [esi+0x1c],edx`), ours into ECX. Everything else — store order, EH state store, seaCount word-read + increment, list tail, `seaDistances` cleanup — is identical.

Six probes, none improved; **recorded as walls**:

| probe | spelling | result |
|---|---|---|
| c1 | `field12_/field14_ = (char)0xff` | inert (96/157) — folds into the `-1` node |
| c2 | `char lit = -1; … = lit;` | inert (96/157) — constant-propagated |
| c3 | `(char &)field12_ = -1` reference-cast | inert (96/157) |
| c4 | uncast `= 0xff` (C4309) | inert (96/157) — truncation folds byte-equal to `-1` |
| c5 | `prev_ = TZone::fFirst` (drop the `old` local) | **regressed** 96 → 87/157: the load lands in EDX ✓ but its schedule shifts 3 instructions down (target interleaves it between `[esi+0x10]` and `[esi+4]`) |
| c6 | byte stores moved before `field16_` | **regressed** 96 → 60/157: the scheduler still hoists `or eax,-1` above them |

The `mov al,0xff` rematerialisation needs VC5's byte-store pattern (≥2 same-constant byte stores → materialise into AL, as in the exact `TPortZone(int)` ctor's `xor al,al`) to fire with AL *not* tracked as already holding the value — unreachable from these spellings because `or eax,-1` (field16_'s materialisation) precedes everything. The EDX home costs the load's early schedule position and vice versa. Do not re-attempt without a new mechanism.

### Builds and integrity

- Canonical pair rebuilt from the accepted source (hash `82e2a4f6…` tree / UOcean.cpp md5 `0335395b…`, unchanged before/after every build): `bash build.sh uocn-r28a` / `uocn-r28b`, canonical flags `/O2 /Ob2`.
- build-a/UOcean.obj 73,825 B SHA-256 `8b210fdbcedbe5c881c20ea18152256bb21c278ffffae6afce3e1603f49f8284`; build-b/UOcean.obj `23f1e7c8df99110ee6bb84a7e5469cc5d6070adbc25516b69127bcae409aa6a9` — differ only at the COFF timestamp byte (offset 4); host.exe differ only at the PE timestamp (offset 184); host.obj/host.map same pattern.
- Probe tags (compile-only, reverted): uocn-r28b1 (twice-Get, exact), uocn-r28c1…c6 (`??0TZone` probes), drift tags uocn-drift-start/mid/mid2/end1/end2 (throwaway tags only).
- Drift: OK at start (pristine source vs canonical); DRIFT after the accepted edit **as expected** (the delta is the accepted LightUp change itself — member-level proof: 138/139 identical, LightUp gained; source hash chain verified); **OK twice at end** after the canonical build-a was refreshed.
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public) with `module_evidence.py` (identity module digest unchanged `376d40c1…`; object digest now `8b210fdb…`, build `221d8174…`); input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,399 → 4,397).
- Linked: 139/139 compared, exact 21/139 unchanged; LightUp linked 271/280 equal with first_difference +98 (the three call displacements: the target's thunk-routed self-call and statically-linked CRT realloc vs our direct calls — relocation-class differences, as elsewhere in the module).

## Round 29: AssembleUIForce + SetNumSeaZones closed — the int parameter that produces the caller-side movsx, and the field that was one slot off (2026-12-31)

**Closed: `?AssembleUIForce@TOcean@@QAEPAVTTaskForce@@PAVTZone@@@Z`** (22/88 unmasked, first_difference +0xe → **exact outside relocations**, 88/88 unmasked, 7 relocations; built length 109 → **116 = 116**).
**Closed: `?SetNumSeaZones@TOcean@@QAEXF@Z`** (230/337 unmasked → **exact outside relocations**, 337/337 unmasked; built length 453 = 453).
Module 96/139 → **98/139**; equal bytes 6,732 → **6,904** (+172); compared 17,883 unchanged; relocation bytes 2,580 unchanged. One TU-wide scheduler effect: `?ForgetForce@TOcean` 29 → 28 equal (first_difference unchanged at +0x0, mask/reloc counts unchanged — the round-15 precedent: closing a member costs ForgetForce one byte through VC5's TU-wide optimisation state). All other 137 code members and all 16 data rows unchanged (member-by-member check against the pre-round canonical: 2 closures + the ForgetForce −1, 0 other movements).

### `?AssembleUIForce@TOcean` — the decode (target 0x5b1c60, 116 B)

| # | item | target | verdict |
|---|---|---|---|
| 1 | entry guard | `mov eax,[esi+0x14]; test eax,eax; je phase2; cmp [eax+0x18],edi; je phase2` = `if (field14_ && field14_->zone_ != zone)` | CLEARED |
| 2 | retarget call | `H_59b4a0` is a **2-arg thiscall, `ret 8`** (tail: `mov dx,[esp+0xc]` → `[this+0x1c]`, `mov eax,[esp+0x10]` → `[this+0x18]` = zone_): `field14_->H_59b4a0(GetPlayerCountry(), zone)` — the `push edi` before the GetPlayerCountry call is its zone argument, **not** a GetPlayerCountry arg (GetPlayerCountry takes no stack args, bare `ret`) | **FIXED** — ours was 1-arg |
| 3 | null-zone disband | `f = field14_; field14_ = 0;` then `mov edx,[ecx]; call [edx+0x1c]` = **virtual slot 7 = `Free()`** | **FIXED** — ours was the plain store `f->next_ = 0` |
| 4 | has-force tail | `test edi,edi; je done; push 0; call H_59c9a0(0)` (1 arg, `ret 4`) with `field14_` still in ECX | CLEARED |
| 5 | create path | fresh `GetPlayerCountry()`; `zone->AssembleTaskForce(short)` (ret 4); store `field14_`; **no early return** — single exit `mov eax,[esi+0x14]` | **FIXED** — ours had `short c` local + early return |

Slot-7 identity chain: `[edx+0x1c]` → the TTaskForce ctor (0x59b180) stores vtable **0x707488** → slot 7 thunk 0x402af4 → **0x59b340** = the Free idiom (node-list walk at +0x10 with deletes, global-list unlink at 0x760704, prev/next unlink at +0x28/+0x2c) — same slot 7 as TZone's exact vtable (0x707770 slot 7 = 0x5abc20 = `?Free@TZone`), both sharing the TObject prefix (identical MFC thunks at slots 2/3/4/8/9).

The decisive lever: **`H_59b4a0`'s first parameter is `int`** (its body reads only the low 16 bits of it). With our declared `short` parameter VC5 emitted no conversion at the call site; with `int` it emits the caller-side `movsx eax,ax` — widening GetPlayerCountry's short return (VC5 defers small-return extension to the caller; the target's own GetPlayerCountry body is a bare `mov ax,[0x760710]; ret`) — exactly where the target has it (between the this-load `mov ecx,[esi+0x14]` and the `push eax`). The int parameter also flipped the `Free()` vtable load from EAX to EDX, as the target has. One image-wide call site for H_59b4a0 (scan-verified), so no other member is touched. Probe uocn-r29b1 (`(int)gSimMgr->GetPlayerCountry()`) folded to identical bytes — inert; reverted.

TTaskForce needed a declared vtable for the virtual `Free()` call: `class TTaskForce : public TObject { …; virtual ~TTaskForce(); virtual void WriteTo(TStream*); virtual void ReadFrom(TStream*); virtual void Free(); … }` mirroring TZone's virtual prefix (so `Free` lands at slot 7 exactly as in TZone's exact vtable row); `pad0_[0x14]` → vptr + `pad0_[0x10]` (sizeof stays 0x34 — `AssembleTaskForce`'s `new` is unchanged). All new definitions (`~TTaskForce`, `WriteTo`, `ReadFrom`, `Free`) live in host.cpp, so UOcean.obj gains no symbols and the exact `AssembleTaskForce` stayed byte-identical (verified in the all-139 check).

### `?SetNumSeaZones@TOcean` — the decode (target 0x5b02f0, 453 B)

| # | item | target | verdict |
|---|---|---|---|
| 1 | `count_` (+4, short) = count **before** deleting the old array | `mov word [edi+4],si` first | CLEARED |
| 2 | `delete[] zones_` | polymorphic vector-deleting call `mov eax,[ecx]; push 3; call [eax+4]` (TZone's virtual dtor, flags 3) | CLEARED — already reproduced |
| 3 | `new TZone[count]` | `count*19*4+4` bytes (0x4c stride), cookie `[block]=count`, eh-array ctor iterator (0x6a73a5's `__ehvec_ctor` family) with the TZone ctor thunk 0x4038aa → 0x5ab9b0, EH descriptors 0x40756d/0x4038aa | CLEARED |
| 4 | OOM path | `MessageBoxA(0, …, …, 0x30)` then `Break("D:\\Epsilon\\Cross\\UOcean.cpp", 0x979)` | CLEARED |
| 5 | scratch buffer | `new` 0x32a0 bytes, `rep stosd` 0xca8 dwords, `while (depthfill(buf)) H_5f06a0();` | CLEARED |
| 6 | tile field | element **+0x16** (`mov word [esi+ebp+0x16],di`) | **FIXED** — ours stored `field18_`; decls already had `field16_` |
| 7 | `field24_` | spelled as a **reload of `fieldC_`**: `mov ax,word [esi+0xc]` then `mov word [esi+0x24],ax` | **FIXED** — `(short)c` → `(short)z->fieldC_`; the reload also moves the `IsPortZone` vptr load into EDX as the target has |
| 8 | markers 2/3 | nested `AdjacentTile` call evaluated **before** the marker constant is pushed (`6a05 51 call … 8b0d … 83c408 6aee 50 call`) | **FIXED** — through a named `short t` temp statement; the inline nested-call spelling hoisted the `-0x12/-0x14` push above the call |

Thunk identities recorded: the loop calls **bestcenter(buf, tile)** (0x402e37 → 0x5b0160); the buffer pass is **depthfill** (0x40a650 → 0x5b0040, exact) + H_5f06a0 (0x405376 → 0x5f06a0); the markers are `H_553dc0(z->field24_, -0x10)`, `H_553dc0(AdjacentTile(z->field24_, 5), -0x12)`, `H_553dc0(AdjacentTile(z->field24_, 0), -0x14)` (0x4010aa → 0x553dc0; 0x403085 → 0x5ab600); the −1 fallback is `H_555cc0(tile, 0)` (0x404d3b).

### Walls and candidates

No new walls this round — both decoded members closed. Next smallest non-walled residuals: `?bestcenter@@YAHPAFF@Z` (128 differing; r17–r19 probes: declaration swap reverted, pointer-copy and statement-order inert; needs a full decode of the 6-direction scan), `?NameSeasAtRandom@TOcean` (131, parked since r7), `?ForgetForce@TOcean` (143 after the TU-wide −1), the `Add@set<TZone*>`/`Add@set<Province*>` pair (145 each — one spelling likely closes both).

### Builds and integrity

- Canonical pair rebuilt from the accepted source (UOcean.cpp md5 `30791e2d…`, decls.h `9bb100dd…`, host.cpp `d006d9ff…`, identical before/after both builds): `bash build.sh uocn-r29a` / `uocn-r29b`, canonical flags `/O2 /Ob2`.
- build-a/UOcean.obj 73,850 B SHA-256 `2ea6ca51a70bc77ce27aeb8d6621382f1e17fa7d89313e0044b1276fcf74bdf0`; build-b/UOcean.obj `1167148e9ce19bed60c6527e839b6254063b4acccaec72674d83b99556cfad49` — differ at the COFF timestamp byte (offset 5) only; host.exe differ at 1 byte (PE timestamp).
- Probe tags (compile-only, non-canonical, reverted/kept): uocn-r29a (1-arg attempt, 22→26), uocn-r29b1 (`(int)` cast probe — inert, bytes identical), uocn-r29b2 (int param + TTaskForce vtable — AssembleUIForce exact), uocn-r29b3 (`field16_` + reload — SetNumSeaZones 20 diffs left), uocn-r29b4 (temp form — exact). Snapshots `/tmp/opencode/uocn/snap-1..5`.
- Drift: OK at start (pristine source vs canonical); **OK twice at end** after the canonical refresh (uocn-r29-end1/end2, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports): object 98/139 exact, 6,904/17,883 equal, 2,580 relocation bytes; linked 21/139 exact unchanged (relocation-class); gaps 18/18 exact; data 95/95. Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,397 → 4,404).

## Round 30: bestcenter decoded in full — the rand() tie-break found, 12 scheduler bytes from exact (2027-01-01)

**Moved, not closed: `?bestcenter@@YAHPAFF@Z` (object 162/290 unmasked equal, first_difference +0x20, differing 128, 4 relocations → 278/290 equal, first_difference +0x20 (unchanged), differing 12, masked 16, 4 relocations; linked built_stripped 277 → 306 = target_stripped 306).** Module **98/139 held** (no closure, no regression — proven below); the member sits 12 bytes from exact behind two scheduler walls. `?NameSeasAtRandom` was **not** attempted (scope was conditional on closing bestcenter).

### The decode (target 0x5b0160, 306 B) — semantic audit first

`int __cdecl bestcenter(short *buf, short tile)`: scans all 6,252 tiles (`short idx`, 16-bit compare `cmp ax,0x1878`; VC5 keeps an `int` copy in `ebp` for the best-stores and the `idx*40` stride in `ebx`), and for every tile whose terrain equals `param2` (`(short)table_[idx].field4 == tile`, sign-extended byte vs 16-bit param) scores it:

- `val = buf[idx] * 12` (via the strength-reduced walker `p`; `lea esi,[eax+eax*2]; shl esi,2`);
- six-direction scan `d = 0..5` (`int`, `cmp edi,6 / jl`): `nt = AdjacentTile(idx, d)` (thunk 0x403085 → 0x5ab600, exact member); skip `nt == -1` (`cmp ax,0xffff`); skip if `table_[nt].field4 != table_[idx].field4` (**byte**-vs-**byte** compare, idx side via `[ebx+ecx+4]`); then `val += buf[nt] * 2` (`lea esi,[esi+eax*2]`) and an extra `val += buf[nt]` for **directions 1 and 4 only** (`cmp edi,4 / je / cmp edi,1 / jne / add esi,eax` — the compare is scheduled *before* the `movsx` load, and our build reproduces that);
- selection: `if (best == -1 || bestVal < val) { best = idx; bestVal = val; ties = 1; }` (both `||` arms jump forward to the shared block — store order best, bestVal, ties=1); `else if (val == bestVal) { ties++; if (rand() % (short)ties == 0) {best = idx; bestVal = val;} else if (best < 0xd8) {best = idx; bestVal = val;} }`; `else if (best < 0xd8) {best = idx; bestVal = val;}` — the `0xd8` (216) test: on any non-improving candidate the running best is still replaced while `bestIdx < 216`;
- return `best` (dword load).

Call-target audit: the second call is **CRT `rand()`** — 0x6825c0 is the textbook MSVC LCG (`seed = seed*214013 + 2531011` built from lea/shl chains, per-thread seed at `[eax+0x14]`), reached as `call rel32` with no cleanup; `movsx ecx,di / cdq / idiv ecx` — the modulo operand is the **16-bit sign-extension** of the tie counter, i.e. the source narrows `(short)ties` at the use while `ties` itself stays `int` (its spill stores are dwords). The module's declared `int H_6825c0()` (host-defined stub) reproduces the call site; the object-level relocation covers the link difference, as with AdjacentTile.

| # | item | target | verdict |
|---|---|---|---|
| 1 | frame `sub esp,0x14`, −1 materialised once (`or eax,-1`) into best/bestVal | dword stores S0/S1 | CLEARED (prologue already exact) |
| 2 | ties/idx zero-init via `ebx` register-copy, walker spill `p = param` | dword stores S2/S3/S4 | CLEARED |
| 3 | outer counter short, `cmp ax,0x1878`, dword spill; `int` copy in ebp; stride `ebx += 0x28`; walker `+2` | ✓ | CLEARED |
| 4 | terrain gate `(short)field4 == param2` (`movsx ax,byte` vs `word [esp+0x2c]`) | ✓ | CLEARED |
| 5 | `val = buf[idx]*12` through the walker; dirs 1/4 weighted 3× | ✓ | CLEARED |
| 6 | neighbour gate byte-vs-byte; `buf[nt]` via the raw param + index | ✓ | CLEARED |
| 7 | selection order `-1 → > → tie → <`; store order `best, bestVal, ties=1` in the combined block | ours had `ties = 1` first | **FIXED** — store order moved |
| 8 | modulo operand `movsx ecx,di` (16-bit) | ours `idiv edi` (dword) | **FIXED** — `% (short)ties` |
| 9 | tie-branch shape: nested `if/else if` whose arms VC5 emits UNMERGED (inline stores after `jne 0xce` + separate cmp-mem/jge block with duplicated stores) | ours merged all replace-tails into one shared block | **FIXED** — the `(short)` cast + store order together flipped the merge decision; the nested spelling (r29-era) is the right one, NOT an `\|\|` rewrite (that probe, uocn-r30a, still merged: 177 equal) |
| 10 | loop tail: walker reloaded into **esi**, `add esi,2` BEFORE `add ebx,0x28` | ours: edx, stride first | still-a-guess-free **WALL** (W2) |
| 11 | `xor ebp,ebp` before `mov [esp+0x20],eax` in the prologue | ours: swapped | **WALL** (W1, known from r18/r19) |

With items 7–9 fixed the selection region matches the target **instruction for instruction** (`jne 0xce`, inline `mov [esp+0x10],ebp / mov [esp+0x14],esi / jmp`, the `cmp dword ptr [esp+0x10],0xd8 / jge` block with duplicated stores, the `cmp ecx,0xd8` block reusing the selection-time register, and the f4 block `mov [esp+0x18],1` last) — 278/290 in one compile (uocn-r30b).

### The honest all-139 check, and the F8 tool-semantics finding

The fresh build was compared against the canonical `build-a/UOcean.obj` **object-to-object, byte by byte, per member symbol**: exactly **one** member differs — bestcenter itself (symbol slice 306 → 306). Zero regressions, zero other movements. Per-section: only section 245 (bestcenter's COMDAT, 288 → 320 B: the grown instruction stream + padding), its `.debug$F` frame record, and the `.bss` timestamp differ.

**Tool note (F8 follow-up):** the stored round-29 evidence predates the 2027-01-01 `check_function` fix. Re-running today's `module_evidence.py` on the *unchanged* canonical object reports 23 rows differently (e.g. GetRiverExit 21 → 0 equal) because the object path now slices each symbol's true extent instead of the target's size — module totals shift 6,904/17,883 → 6,765/15,162 for the *same* build with **no code change**. This round's accounting therefore separates the two effects exactly: stored-semantics delta = **+116** (bestcenter 162 → 278); tool-semantics delta on the other 22 members = **−138** (sum of the 23 re-measured rows); 6,904 + 116 − 138 = **6,882** = the regenerated summary's bytes_equal, bytes_compared 17,883 → 15,180. The regenerated canonical evidence uses the fixed tool; pre-round-30 RESULT.md numbers are internally consistent (old semantics) and must not be diffed against a fresh run without this correction. Linked rows are unaffected (139 compared, 21 exact, exact_bytes 475 — unchanged), data 95/95, gaps 18/18, module identity digest `376d40c1…` unchanged.

### Walls (do not re-attempt without a new mechanism)

- **W1 — bestcenter +0x20 pair (6 B):** `xor ebp,ebp` vs `mov dword ptr [esp+0x20],eax` order. Probed: r18 declaration swap (regressed), r19 statement form (inert), r30 `p`-before-`idx` declaration order (**regressed**: 278 → 276, first_difference backward to +0x1d).
- **W2 — bestcenter loop tail (6 B):** walker reloaded into `edx` instead of `esi`, and `add ebx,0x28` scheduled before the walker's `add …,2`. Probed: `p++; idx++;` swap (**regressed**: 278 → 260, first_difference backward to +0x1f) and the `for (; idx < 0x1878; p++, idx++)` header form (**regressed**: 260, jump displacements at +0x43/+0x52 moved too).

### Measured and reverted (equal / first_difference / differing, member = bestcenter)

| probe | before | after | verdict |
|---|---|---|---|
| uocn-r30a: tie branch as `\|\|` (`% (short)ties == 0 \|\| best < 0xd8`), ties-first store order | 162 / +0x20 / 128 | 177 / +0x20 / 126 | moved but still merged (built 288); superseded |
| uocn-r30b: nested form, `% (short)ties`, store order best/bestVal/ties=1 | 162 / +0x20 / 128 | **278 / +0x20 / 12** | **accepted** (built 306 = 306) |
| uocn-r30c: tail `p++; idx++;` | 278 / +0x20 / 12 | 260 / +0x1f / 30 | reverted |
| uocn-r30d: `p` declared before `idx` | 278 / +0x20 / 12 | 276 / +0x1d / 14 | reverted |
| uocn-r30e/f: `for` header increments | 278 / +0x20 / 12 | 260 / +0x1f / 30 | reverted |

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 before AND after each build: UOcean.cpp `8e0c19e7…`, decls.h `9bb100dd…`, host.cpp `d006d9ff…`): `bash build.sh uocn-r30a` / `uocn-r30b`, canonical flags `/O2 /Ob2`. (The r30b probe tag was reused by the canonical build — same accepted source, hash-verified.)
- build-a/UOcean.obj 73,882 B SHA-256 `2e6a77f215d41b5fee2a60f2db28d884a9eafa2b30ea2ef44a1d570667d88f49`; build-b/UOcean.obj `3071680e30c5e698e83650ed9cb5a426aa0c00cc5a08fca3fbceee508f144cd4` — differ only at the COFF timestamp bytes (offsets 4/5); host.exe at the PE timestamp (184/185); host.map at the timestamp characters. a==b verified.
- Probe tags (compile-only, non-canonical, all measured then reverted/superseded): uocn-r30a (`||` attempt), uocn-r30c (tail swap), uocn-r30d (decl order), uocn-r30e/f (for-form), uocn-r30-revert1 (revert verification, 278 confirmed), uocn-r30-acc (pre-canonical full check), uocn-r30-drift-start/mid (throwaway drift tags). Snapshots `/tmp/opencode/uocn/snap-0-pristine`, `snap-1`, `snap-2-r30b-state` (accepted).
- Drift: OK at start (pristine source vs canonical); DRIFT mid (expected — the accepted delta itself; per-section proof above); **OK twice at end** after the canonical refresh (uocn-r30-end1/end2).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the fixed tool: object 98/139 exact, 6,882/15,180 equal (semantics change documented above), 2,580 relocation bytes; linked 139/139 compared, 21/139 exact; gaps 18/18; data 95/95. bestcenter linked: built_stripped **306 = target_stripped 306**, equal 281, first_difference +32, differing 25. Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,404 by the tool's counting — the change is line-count neutral).

## Round 31: NameSeasAtRandom closed (the round-7 parked member), and one spelling closes both Add@set members (2027-01-01)

**Closed: `?NameSeasAtRandom@TOcean@@QAEXXZ`** (object 14/145 unmasked equal, differing 131 → **exact outside relocations**: 129/129 unmasked, 40 masked, 10 relocations; built_stripped **169 = target_stripped 169**; linked 137 equal, first_difference +1, differing 32 — the relocation class: the out-of-line call displacement).
**Closed: `?Add@?$set@PAVTZone@@@@UAEABQAVTZone@@PAV2@@Z` and `?Add@?$set@PAUProvince@@@@UAEABQAUProvince@@PAU2@@Z`** (object 14/159 unmasked, differing 145 each → **exact outside relocations**: 159/159 unmasked each, 8 masked, 2 relocations each; built_stripped **167 = target_stripped 167 for both**; linked 161 equal each, first_difference +86, differing 6 — the two CRT realloc call displacements).
**Moved: `?BuildPort@TOcean@@QAEXF@Z`** (object 38/575 → 45/568 unmasked equal; built 700 = 700 — the second beneficiary of the out-of-line lever below).
Module **98/139 → 101/139**; object equal bytes 6,882 → **7,294** (+412 = NSAR +115, BuildPort +7, the set pair +290); compared 15,180 → 15,157 (NSAR −16 and BuildPort −7 are relocation-mask growth, not lost bytes); relocation bytes 2,580 → 2,603. Linked 21/139 exact (475 bytes) unchanged; gaps 18/18 exact; data 95/95. All other 135 code members verified unchanged against the pre-round canonical evidence (probe-vs-baseline diff: exactly four members, zero regressions, zero movements).

### The decode (`?NameSeasAtRandom@TOcean`, target 0x5b0890, 169 B) — semantic audit on paper first, then two probes

| # | item | target | verdict |
|---|---|---|---|
| 1 | gMapMgr load scheduled FIRST (`mov eax,ds:0x7606f4` before `sub esp,0x98`) | ✓ ours already emitted it first | CLEARED |
| 2 | frame `sub esp,0x98`; buf spans [esp+0x8] after the two pushes (152 B = 0x26 dwords, `rep stosd`) | ✓ | CLEARED |
| 3 | push set **esi/edi only** (4 pushes in ours were the inlined copy's ebx/ebp) | consequence of item 7 | **FIXED** (out-of-line) |
| 4 | hash loop: seed 0x6e616461, `hash = (hash>>16) + hash*2 + (signed char)*p` with the NEXT char pre-loaded at the loop bottom (`mov cl,[edx+1]` / `inc edx`), do-while with entry test | ✓ ours already identical (r6/r7 decode confirmed byte-level) | CLEARED |
| 5 | reseed-if-zero: `test eax,eax` before the global store; **`push eax`** (eax holds hash==0 — the source passes the hash value, not a literal; the tail call takes the literal 0) | ✓ ours already emitted `push eax` | CLEARED |
| 6 | `H_6832c0` = 0x6832c0 is **NOT CRT rand** (rand is 0x6825c0, identified in round 30): it reads kernel32 time APIs through the import table (ds:0x76c008/0c/10), compares the result against a cached 20-byte record at 0x768d40..0x768d54, and calls the seed mixer 0x6895c0 — the game's time-based RNG reseeder, returning the new seed. Call convention __cdecl 1-arg ✓; the host.cpp stub stands | | CLEARED |
| 7 | `CalculateYourGeometry` is called **OUT-OF-LINE** through the ILT thunk 0x401078 → 0x5ac900; ours had INLINED the whole 217 B body (the r23 call-count audit's "4 vs 2" was exactly this) | `#pragma auto_inline(off)/(on)` around the definition — both target call sites (0x5b08fd, and BuildPort's 0x5b0e1e — the only two in the image) are out-of-line, so the pragma aligns the TU | **FIXED** (uocn-r31a: 14/145 → 104/124) |
| 8 | `NameThyself(buf, 0)` virtual **slot 10** (`call [edx+0x28]`), args `push 0` / `push lea buf`, receiver re-materialised (`mov ecx,esi`) after the vptr load | ✓ ours already exact | CLEARED |
| 9 | walk step `mov esi,[esi+0x1c]` (`prev_`), entry test hoisted above the zero-fill, `je` tail | ✓ | CLEARED |
| 10 | `fixer = -1` (10-byte absolute store) sits **between** `test esi,esi` and `rep stosd` — ours had it after the rep | source order `fixer = -1;` **before** the memset | **FIXED** (probe r31b) |
| 11 | tail: `push 0x0` → **`mov ds:0x76634c,0x0`** (a dead store the original source carries — VC5 keeps it because the call intervenes) → `call` → store eax | ours had only `gRand76634C = H_6832c0(0);` | **FIXED** (probe r31b) |
| 12 | epilogue `pop edi / pop esi / add esp,0x98 / ret` | consequence of item 7 | FIXED (out-of-line) |

Probes: uocn-r31a (item 7 alone): 14/145 → 104/124, BuildPort 38/575 → 45/568, pushes collapsed to esi/edi, frame offsets now identical to the target. uocn-r31b (items 10+11 together): **exact outside relocations in one compile** — the instruction stream matches the target byte for byte in every unmasked position (checked instruction-by-instruction), so no further un-stacking was needed; both edits are individually visible and correctly placed in the final bytes.

Round 7's parking reason is dissolved: it parked on "push-set (target saves esi/edi only) and the frame/zero-fill layout", which were artefacts of the inlined `CalculateYourGeometry` copy (its ebx/ebp register needs), not of the naming/hash code — plus the then-unidentified `H_6832c0`, now checked against the CRT per the banked recipe and identified as a game helper (item 6).

### The Add@set pair — one spelling closes both

Target decode (0x5b1d70/0x5b1ef0, 167 B each, byte-identical apart from the element type): a dup-check loop (this=edi, i=eax, count_=esi, walker=ecx, element=ebx, and the **argument re-read from its stack home `[esp+0x14]` every iteration** into ebp — not hoisted), pre-test `test esi,esi / jbe`, found path `lea eax,[edx+eax*4]` jumping back through a shared `test eax,eax / jne` return, then the exact inline expansion of `(*this)[count_] = value` (operator[] with count_ as the left operand: the `cmp esi,[edi+0x8] / jb` grow test, the OverStretch inline with the *2 clamp and both realloc calls, the `cmp esi,[edi+0xc] / jb` count-update test, the arg reload and the `mov [edx+esi*4],ecx` store).

The spelling that reproduces it (decls.h, replacing the round-2 hand-shaped do-while body):

```cpp
virtual const T &Add(T value)
{
    T *found = Find(value);
    if (found)
        return *found;
    return (*this)[this->count_] = value;
}
```

`Find(value)` (inlined at /Ob2) supplies the dup loop — and, decisively, the per-iteration argument reload: the inlined callee's by-value parameter keeps a stack home that VC5 re-reads each iteration instead of hoisting, exactly what the target does. The tail is the same expression the EXACT `?Add@?$stretch@...` members carry, so the grow/count-update conditions inherit the target's operand order automatically. Both instantiations closed in the same compile (uocn-r31c); the register homes, jump displacements (including the redundant rel32 `je` in the dup loop) and the arg-reload pattern match instruction for instruction.

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `d4b6ec25…`, decls.h `aaac6aa1…`, host.cpp `d006d9ff…`): `bash build.sh uocn-r31a` / `uocn-r31b` (canonical flags `/O2 /Ob2`; the probe tags were reused by the canonical builds after the probes, round-30 pattern — probes r31a/b/c were compile-only).
- build-a/UOcean.obj 73,335 B SHA-256 `1849a80085046aef501cc45022dbfaba751d38f1cfe50d8ef78a34e80a6ec634`; build-b/UOcean.obj `38bdc023736b2867b2ec4829c639e89a3ee070cae9622b8b2dc9e80f83f3e3b1` — a==b verified: the objects differ at exactly one byte (COFF timestamp, offset 5), host.exe at one byte (PE timestamp, offset 185). build-a/host.exe SHA-256 `a716507be68354ab0a8a77c5654217ee080ee33d7342165cba4190648f33b79b`.
- Probe tags (compile-only, non-canonical): uocn-r31a (out-of-line pragma), uocn-r31b (+fixer order +dead store — NSAR exact), uocn-r31c (+set::Add spelling — both Add@set exact). An early compile.sh invocation with swapped arguments (source path in the tag slot) produced a stray object at a wrong path and was discarded before any measurement; the measured sequence starts at uocn-r31a. Snapshots: `/tmp/opencode/uocn/snap-31-0-pristine` (start-of-round, hash-verified against round 30), `snap-31-1-nsar` (accepted NSAR state).
- Drift: OK at start (pristine source vs canonical); **OK twice at end** after the canonical refresh (uocn-drift-r31-end1/end2, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the fixed tool: object 101/139 exact, 7,294/15,157 equal, 2,603 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact; data 95/95; a/b summary rows identical; module identity digest unchanged `376d40c1…`. Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,404 → 4,376 — the set::Add rewrite is line-count negative).
- Untouched members that keep their walls: `?bestcenter` (W1/W2, fresh from round 30), the table-A pair, `??0TZone` (six probes, round 28), `DimAll`/`GetSafestNearbyZoneFor` (SIB/test-operand), `HasFreeShipsOfPlayer`/`IsEnemyControlled` register homes (IsEnemyControlled since closed — historical), `UpdateOccupants` materialised flag, `AttachNeighbors`, `CanBeTargetOf@TPortZone`, `GetLandPortAt`, `NukePort` — none re-attempted this round, per the wall list.

## Round 32: BuildPort decoded in full — five semantic fixes shipped, the extent truth recorded (2027-01-01)

**Moved, not closed: `?BuildPort@TOcean@@QAEXF@Z`** (object 45/568 unmasked equal, equal_bytes 60 → **56/558**, equal_bytes 72; compared window 568 → 558 and relocation bytes 132 → 142 — the two new relocations are the out-of-line `Sea` call and the retargeted `H_5524d0`, not lost bytes; relocations 37 → 39; first_difference unchanged at +0x3, a masked byte). Module **101/139 held** — the all-139 check against the pre-round canonical shows **exactly one member changed** (BuildPort itself), zero regressions, zero movements. Object totals 7,294/15,157 → **7,305/15,147** equal (+11, −10 window), 2,603 → 2,613 relocation bytes. Linked 21/139 exact (475 bytes) unchanged; gaps 18/18 exact; data 95/95.

**§5 extent finding (reporting correction):** Round 31's note "built 700 = 700" was judged on the linked row's `built_stripped`, which for this module comes from the **address-window fallback** (nm cannot resolve the mangled symbol on the PE, so the linked path slices start → start+target_length — the F8 pattern surviving through the fallback). The honest **object symbol extent is 768 bytes (767 stripped) against the target's 700**: BuildPort is 68 bytes longer, not length-exact. The walled inline expansions below account for the bulk (~56 B of the excess). Per §5 the length claims above cite the object extent.

### The decode (target 0x5b0c80, 700 B) — semantic audit first; all 24 call sites attributed

| # | item | target | verdict |
|---|---|---|---|
| 1 | `H_5524d0` is a **TMapMgr thiscall**: `lea ecx,[esp+0x10] / push 1 / push ecx / mov ecx,[gMapMgr] / push edi / call 0x40147e` — 2 stack args (flag, &out), tile last; r9 had measured the member form +1 on the OLD body and reverted | ✓ | **FIXED** — `short TMapMgr::H_5524d0(short, int *, int)` (decls.h member decl, host.cpp member def; the free decl removed; the only caller is BuildPort) |
| 2 | `out` is **dword-width**: the tail reads `mov eax,[esp+0x10] / add eax,0x32` (no movsx) | ✓ | **FIXED** — `int out` (was `short out`, which emitted `movsx eax,word`) |
| 3 | owner compare is **16-bit**: `movsx ax,byte [ecx+edx*8+0x18] / cmp ax,0x32 / cmp ax,0x38 / cmp ax,0xe` (one movsx, three 16-bit compares) | ✓ | **FIXED** — `short o` named local (was `char o` → byte compares) |
| 4 | `Sea` is called **OUT-OF-LINE** through the ILT thunk 0x40a740 (`mov ecx,[gOceanMgr] / push eax / call`); ours had the 23-B body inline-expanded | ✓ | **FIXED** — `#pragma auto_inline(off)/(on)` around Sea's definition; its only call site is BuildPort (verified by grep), and the member's own exact body is untouched |
| 5 | the terrain-branch compare is 16-bit (`movsx ax,byte [ecx+4] / cmp ax,0x16 / jl skip`), and the skip path (`jl` jumps PAST `mov ebx,eax`) leaves neighbor = the 0 still in ebx from the new block | ✓ | **FIXED** — `short t4` named local + nested `if (t4 >= 0x16)` (the `(short)` cast spelling alone was narrowed back to a byte compare by VC5) |
| 6 | the first search is the **GetPortAt body inline-expanded** (fFirst IsKindOf walk + three 16-bit compares + advance) | ✓ ours expands it too | CLEARED — except the nested `GetNextPort`: target CALLS it (ILT 0x40834b), ours expands its body → **WALL W-BP1** |
| 7 | guard `setne cl / test bl,bl / je exit / test cl,cl / jne exit` | ✓ | CLEARED |
| 8 | `new TPortZone` = operator new(0x50) + **int-ctor inline** (base-ctor thunk 0x4038aa, `field4c_ = di` **before** the vptr restamp, the `field3 < 0xc` flags block from the ctor body, **no −1 store**): the original source spelled `new TPortZone(tile)` | ✓ semantics identical both ways | decode recorded; shipping the int-ctor spelling measured **−30 in three contexts** (h5 and the full transcription) — the default-ctor + separate assignments form stays (byte-better in this TU state); **W-BP3** |
| 9 | the **OOM path** exists: `cmp esi,ebx / mov state,-1 / jne / MessageBoxA(0, str, str, 0x30) / Break("D:\\Epsilon\\Cross\\UOcean.cpp", 0xa83) / add esp,8`; ours has only the null-skip (`test edi,edi / je / xor edi,edi`) | ✓ | decoded; **not shipped** — adding the check measured −28 (h6); recorded as a reconstruction gap pending a mechanism (semantics deviation is known and deliberate) |
| 10 | the EH/new block keeps **ebx = 0** (`xor ebx,ebx / cmp esi,ebx / mov state,ebx / je`; flags `mov [esi+0x12],bl / mov byte [esi+0x13],0xff / mov [esi+0x14],bl`; state−1 as the 8-byte immediate; the four literal-0 pushes go via `push ebx`) | ✓ | ours inverts it (`or ebx,-1` + immediate 0s) because the **default ctor's `field4c_ = -1` store** gives −1 its second register-form use (flags-13 via bl + state−1) while 0 has one — **W-BP3**; the ctor AST order (12/13/14-first) was probed and is FREE for the exact `??0TPortZone(int)` member (the scheduler re-emits 13-first with `xor al,al` hoisted) but does not flip the inline |
| 11 | markers: `field24_` reloaded per marker; the −0x12/−0x14 constants pushed **after** the AdjacentTile calls + `add esp,8` | ✓ | the named-temp spelling reproduces the push order (r29's SetNumSeaZones lever) but measured **−7 net** in this context (42 vs 49 with everything else held); the nested spelling stays; recorded |
| 12 | `field24_ = (short)fieldC_` reload, IsPortZone slot 14, `fieldC_ = tile` (movsx), CalculateYourGeometry OUT-OF-LINE (0x401078, the r31 pragma), NameThyself(0,0) slot 10 | ✓ | CLEARED |
| 13 | cal side: `mov ebp,eax / movsx edi,bp`, the mc reads (+0x18, +4), walks vs bp, Find inline (`cmp dword [edx],ebx` walker), Add virtual slot 0, AddNeighbor inline (`[ebx+0x28]` vptr + slot 0), tail `H_553dc0(cal, out+0x32)`, `fieldC_ = edi`, PickIngotTile slot 20, `field24_ = ax`, `H_553dc0(ax, -0xe)` | ✓ | CLEARED (structures all match; register homes differ — downstream of W-BP1/2/3) |

Call-target audit: 24 sites = IsKindOf (MFC nafxcw), GetNextPort ×2 (ILT), operator new, TZone::TZone (ILT), MessageBoxA (import), Break (ILT), H_555cc0 (ILT), IsPortZone [edx+0x38], H_553dc0 ×5 (ILT), AdjacentTile ×2 (ILT), CalculateYourGeometry (ILT 0x401078), NameThyself [eax+0x28], H_5524d0 (ILT), GetFirstPort (ILT 0x402225), Sea (ILT 0x40a740), neighbors_.Add [eax], AddNeighbor-inline [edx], PickIngotTile [edx+0x50]. All identities checked against the statically linked CRT and the module's own members per the banked recipe; no CRT surprise this round (operator new is the game's 0x6a73a5, already referenced by SetNumSeaZones).

### Walls (do not re-attempt without a new mechanism)

- **W-BP1 — walk-1's nested `GetNextPort`**: the target expands GetPortAt into BuildPort but CALLS GetNextPort inside it; ours expands both levels. Per-call-site suppression is impossible (`#pragma auto_inline` inside a function body → **error C2156 "pragma must be outside function"**, measured); the callee-level pragma would de-inline GetNextPort in the exact members GetPortAt/GetLastPort/GetPortZone(TCity*) that carry it INLINED in their exact bytes (verified: our exact GetPortAt contains the walk body at +0x40), a guaranteed regression; the decl/def split moves the member out of the TU and breaks the same three. The ucb per-caller-inline proof applies.
- **W-BP2 — walk-2's `GetFirstPort` + `GetNextPort`**: the target calls both (ILT); ours expands both. Same mechanism as W-BP1 (callee pragma regresses exact GetLastPort, which carries the GetFirstPort walk inlined at +0x0, plus the others).
- **W-BP3 — the new-block ebx inversion**: the target keeps ebx = 0 (xor ebx,ebx; state-0 via register; flags via bl; state−1 immediate); ours materializes −1 (`or ebx,-1`; state−1 via ebx; flags 12/14 immediate). Root cause identified: with the default-ctor spelling, `field4c_ = -1` gives −1 a second register-form use; with the int-ctor spelling (which removes it) the member/order probes still emitted the −1 register form and the int-ctor switch measured −30/−28 net in every combination tried (h5, h6, full transcription). Probes: ctor AST 12-first (free for the member — kept out; irrelevant on the default-ctor path), `if (p == 0)` (byte-identical to `!p`), OOM block (−28), int-ctor (−30).
- **W-BP4 — prologue register/stride forms**: target loads gMapMgr into EAX after the register saves, homes tile in EDI (`movsx ebp,di / lea ebp,[ebp+ebp*4] / shl ebp,3` — stride in EBP), reads `[ecx+ebp+off]`, stores terrain 16-bit into the tile arg home, and carries the dead `lea eax,[ecx+ebp]` (the m materialization). Ours homes tile in EBP, computes the stride into EAX with the scale folded in the SIB (`lea eax,[eax+eax*4]` + `[edx+eax*8+4]`), spills the stride into the tile arg home. Round 14 HAD the exact target form (pre-r31 TU state, no-m spelling: "mov ecx,[eax+0x10] / movsx ebp,di / lea/shl / movsx dx,[ecx+ebp+4] — exactly as the target does"); post-r31 no spelling tried reproduces it (no-m, `MapEntry &m`, `MapEntry *m = &table_[...]`, `table_ + tile` — the last three all −2 or neutral). TU-state-dependent, not source-reachable today.

### Measured and reverted (equal_unmasked / compared_unmasked)

| probe | before | after | verdict |
|---|---|---|---|
| full transcription (all fixes + int-ctor + OOM + m-ref + temps) | 45/568 | 17/544 | reverted — the whole-batch candidate |
| full transcription + `short t4` | 17/544 | 19/544 | superseded by the incremental path |
| + ctor AST 12-first | 19/544 | 19/544 | inert for BuildPort; FREE for the exact `??0TPortZone(int)` (verified byte-identical) |
| `if (p == 0)` | 19/544 | 19/544 | inert (byte-identical object) |
| per-call-site pragma around walk-2 | — | compile error C2156 | impossible in VC5 — recorded as W-BP1 evidence |
| `MapEntry &m` / `MapEntry *m = &table_[]` / `table_ + tile` (prologue) | 56/558 | 54/557 | reverted (−2, all three spellings) |
| `TZone *neighbor = 0;` | 56/558 | 46/556 | reverted (−10) |
| h1 markers as named temps | 49/568 | 42/568 | reverted (−7; the temp form is right for SetNumSeaZones, wrong here) |
| h5 `new TPortZone(tile)` (int-ctor) | 49/568 | 19/564 | reverted (−30; ctor member verified still exact) |
| h6 OOM block on h1 | 49/568 | 21/548 | reverted (−28) |

### The accepted path (probe h7)

Pristine + five fixes, each individually verified against the target's disassembly: (1) `H_5524d0` → TMapMgr thiscall member (decls.h + host.cpp + call site), (2) `int out`, (3) `short o`, (4) `#pragma auto_inline` around Sea, (5) `short t4` + nested-if Sea branch. Incremental scores: pristine 45/568 → h1 (1+2+3) 49/568 → **h7 (+4+5) 56/558**. The m-pointer, neighbor-init, temps, int-ctor and OOM probes were each measured and reverted.

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `6f69cfc7…`, decls.h `c408fdfc…`, host.cpp `59a91f2f…`): `bash build.sh uocn-r32a` / `uocn-r32b`, canonical flags `/O2 /Ob2`.
- build-a/UOcean.obj 73,364 B SHA-256 `6ca389dfada43327c849b0d01d361c5499bb2f1c4590de2b71c4ae4757b60a53`; build-b/UOcean.obj `26a5afd74bf2b9f7aa974dd6369cd3af54fb68951930563aa0dd348a169823c9` — a==b: the objects differ at exactly one byte (COFF timestamp), host.exe at one byte (PE timestamp). build-a/host.exe SHA-256 `e646562608b9d16d64f1b144409c72a5d56b5c9f8fa06534d04d4908120eb9e9`. Module identity digest unchanged `376d40c1…`.
- Probe tags (compile-only, non-canonical, all measured then reverted/kept): uocn-r32a…f (the full-transcription line, superseded), uocn-r32g (h1 minimal), h1/h2/h3-isolations, uocn-r32h5 (int-ctor), uocn-r32h6 (OOM), **uocn-r32h7 (ACCEPTED)**, uocn-r32h8/h9/h10 (m-pointer / neighbor=0 / ptr-arithmetic, reverted). Snapshots: `/tmp/opencode/uocn/snap-32-0-pristine` (start-of-round, hash-verified against round 31), `snap-32-1-transcription`, `h1-state`, `h7-state`.
- Drift: OK at start (pristine source vs canonical); **OK twice at end** after the canonical refresh (uocn-drift-r32-end1/end2, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the fixed tool: object 101/139 exact, 7,305/15,147 equal, 2,613 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact (520 bytes, 3 layout differences — the linked-image windows moved with the build, all still exact); data 95/95. Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,404 → 4,380).
- BuildPort linked row: 70 equal bytes, first_difference +3 — the relocation class as elsewhere in the module; its `built_stripped` field is the address-window fallback (see the §5 finding above).

The second-member rule (close BuildPort, then one more) was **not triggered** — BuildPort moved but did not close. Round 32 stops here per the one-round discipline.

## Round 33: ForgetForce and CommitForce closed — the ForgetForce tail idiom, the getter-left compare, and the CommitForce prologue (2027-01-01)

**Closed: `?ForgetForce@TOcean@@QAEXPAVTTaskForce@@@Z`** (object 28/171 unmasked equal, differing 143, 4 relocations → **exact outside relocations**: 155/155 unmasked, 32 masked, 8 relocations; linked built_stripped **186 = target_stripped 186**, 163 equal, first_difference +30, differing 24 — the ILT-thunk relocation class).
**Closed: `?CommitForce@TOcean@@QAEXPAVTTaskForce@@@Z`** (object 7/173 unmasked, differing 166, 9 relocations → **exact outside relocations**: 173/173 unmasked, 36 masked, 9 relocations; linked built_stripped **209 = target_stripped 209**, 182 equal, first_difference +13, differing 27 — same relocation class).
Module **101/139 → 103/139**; object equal bytes 7,443/17,850 → **7,736/17,834** (+293; compared −16 = ForgetForce's relocation-mask growth, not lost bytes); relocation bytes 2,613 → 2,629 (+16 = ForgetForce's four new relocations). Linked 21/139 exact (475 bytes) unchanged; gaps 18/18 exact; data 95/95. The all-139 check against the pre-round canonical shows **exactly two members changed** — zero regressions, zero movements.

**Measurement-convention note (round start, measurement-only):** the stored pair was still in the clipped lineage (per the rebaseline REPORT). Before any edit the evidence was regenerated measurement-only to temp (A==B verified; the run matched `.local/evidence/rebaseline/uocn-{a,b}.json` byte-for-byte), then over the stored pair (+public, +reports). The pre-round totals moved 7,305/15,147 → 7,443/17,850 with **zero code change** (±convention per the F8 history); both sides of this round's before→after accounting use the final convention.

### Round scope walk

Non-exact members not behind a recorded wall, ordered by differing bytes (final convention): ForgetForce 143, CommitForce 166, GetZoneAt 182, Free@TOcean 186, CalculateYourGeometry 205, NameThyself@TPortZone 217, … The two smallest were decoded; both closed, so the two-member cap stops the round. No new walls recorded.

### `?ForgetForce@TOcean` — the decode (target 0x5b1a80, 187 B) — semantic audit on paper first

| # | item | target | verdict |
|---|---|---|---|
| 1 | null-this guard, `field14_` compare+clear | `test ecx,ecx`; `mov eax,[ecx+0x14] / cmp esi,eax / jne / mov [ecx+0x14],0` — **`cmp esi,eax`**: force is the LEFT operand | **FIXED** — `force == APTR(this, 0x14)` (was the reverse) |
| 2 | first country compare | `mov di,WORD [esi+0x1c]` BEFORE the gSimMgr load and the call; `call GetPlayerCountry`; `cmp ax,di` (16-bit, getter LEFT); `jne` → epilogue — a single expression, no cached home for the getter result | **FIXED** — named `short fc` read BEFORE the call + `gSimMgr->GetPlayerCountry() != fc` (getter left); was one cached `short c` with the field folded into the cmp |
| 3 | `H_59fa20` | `mov ecx,esi / call` — **thiscall member on force** (ILT 0x4067a3 → 0x59fa20) | **FIXED** — `force->H_59fa20()` (TTaskForce member decl + host.cpp def added); was the free cdecl call. r4's "+21 for the member form" does not reproduce on the current body |
| 4 | second getter | **fresh** call after the zone load (`mov ecx,ds / call / movsx edi,ax`) | **FIXED** — was cached from call 1 |
| 5 | the `-1` re-read | `cmp edi,-1 / jne / mov ecx,ds / call / movsx edi,ax` — a THIRD getter call when country == −1 | **FIXED** — was missing |
| 6 | mask + test | `movsx ecx,di / mov al,1 / shl al,cl / test BYTE [esi+0x10],al` — the exact `ReconsiderFocusIngot` spelling (`int c`, `(char)(1 << (short)c)`, byte test) | **FIXED** — was an int mask against a sign-extended field |
| 7 | node scan | `cmp DWORD [eax+0xc],esi` (owner == **zone**), `movsx ecx,WORD [eax+0x18] / cmp ecx,edi` (32-bit vs sign-extended country), `mov ecx,[eax+0x10] / test / je` found | **FIXED** — country compare was 16-bit vs the cached bx |
| 8 | exits | early exits (null-this, country mismatch, no zone) all target the EPILOGUE (pop edi/esi, ret 4); the show=0 tail (`mov edx,[esi] / mov BYTE [esp+0xc],0 / mov eax,[esp+0xc] / mov ecx,esi / push / call [edx+0x60]`) sits before the epilogue and falls into it; the found path (`show = 1; goto call;`) gets a **duplicated tail AFTER the epilogue** — the proven `ReconsiderFocusIngot` goto shape | **FIXED** — was a hoisted `show = 0` store + shared tail + fall-through found path |
| 9 | semantics | `show = 1` iff ∃ node: `owner_ == z && country_ == c && object_ == 0`; the function never unlinks (H_59fa20 is the cleanup); the −1 re-read is semantically redundant (the getter reads `[0x760710]`) but faithful | CLEARED |

Call inventory: getter ×3 + H_59fa20 + H_598960 + 2 virtual slot-0x60 tails = **7 calls, the target's count** (r23's audit said 7 vs 5 — the gap was exactly the two fresh getter calls).

Probe sequence (compile-only, each measured then superseded): uocn-r33a (the whole decode minus the compare shape: eq 28→31, diff 143→124 — everything matched except `cmp WORD [esi+0x1c],ax` vs the target's `mov di / cmp ax,di`); uocn-r33b (named `short fc`, field left: produced `cmp di,ax` — operand order flipped); **uocn-r33c (getter left: `cmp ax,di` — exact)**. Note for future rounds: for a cross-call short compare VC5 puts the LEFT source operand in the cmp's left position once the other operand lives in a register — the named-local trick only works with the getter written first.

### `?CommitForce@TOcean` — the decode (target 0x5b1960, 209 B)

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue | `push ecx / push ebp / mov ebp,[esp+0xc] / mov [esp+0x4],ecx / push esi / mov ecx,ds / mov si,[ebp+0x1c] / push edi / call / cmp ax,si / jne epilogue` — force homed in ebp FIRST (before the getter), `this` spilled to a push-created pad slot (push ecx + `mov [esp+4],ecx`), NO ebx save; esi/edi/ebp only | **FIXED** — `TOcean *o = this; TTaskForce *f = force;` as the first two statements reproduce the pad-push idiom and the early spill exactly; ours had `this` in ebx and read the force arg only after the call |
| 2 | first compare | same shape as ForgetForce item 2: `mov si,[ebp+0x1c]` before the call, `cmp ax,si` (getter left), `jne` → epilogue — the body is FLAT with an early return, not nested in the if | **FIXED** — named `short fc` + getter-left + early return |
| 3 | **node scan receiver** | `cmp DWORD [eax+0xc],esi` — owner compared against the **force's ZONE** (esi = `[ebp+0x18]`), not against `this` | **FIXED (semantics, §5)** — `n->owner_ == z`; the round-5 note ("a this-comparing node scan (`n->owner_ == this`)") was a misreading — the target's register is the zone in both this function and ForgetForce |
| 4 | register map | force→ebp, fc→si (dies at the cmp), zone→esi (esi REUSED after fc dies), country→edi (sign-extended, `cmp ecx,edi` 32-bit), this→stack pad reloaded at the tail (`mov eax,[esp+0xc] / cmp [eax+0x14],ebp`) | CLEARED after item 1 (the homes follow from the creation order) |
| 5 | H_59f8e0 | `mov ecx,ebp / call` (member on force) ✓ ours already | CLEARED |
| 6 | second/third getter + mask + scan | identical to ForgetForce items 4–7 with edi/esi roles swapped | CLEARED (already in the source) |
| 7 | show exits | show=0 store+reload+call tail; found path `mov BYTE [esp+0x14],1 / jmp BACK` to the reload (0x84) — **jumps back, does not duplicate** (the tail after the call is long) | CLEARED — ours already emitted the jmp-back shape |
| 8 | v123 pass | `mov ax,[ebp+0x30] / cmp ax,0xffff / je / mov ecx,ds:gGlobalA668 / mov ecx,[ecx+0x130] / test / je / mov edx,[ecx] / push eax / call [edx+0x1ec]` | CLEARED — byte-identical already (the CSE of the two `field30_` reads into ax matches) |
| 9 | field14_ tail | `mov eax,[esp+0xc] / cmp [eax+0x14],ebp / jne / mov [eax+0x14],0` — this reloaded from the pad, field LEFT in the cmp | CLEARED (`o->field14_ == f`) |

Probe uocn-r33d: **exact in one compile** — prologue, register homes, all displacements (`jne 0xc3`, `je 0x7f/0xca/0xb3`, the jmp-back `eb b3 → 0x84`) byte-identical to the target.

### The shared levers (banked)

- **Getter-left cross-call compare**: for `getter() != shortField`, a named `short` local read BEFORE the call + the getter written FIRST in the `!=` gives `mov di/si,[..] / call / cmp ax,di/si` (ForgetForce and CommitForce both; also matches the target's operand choice in the exact `?GetSeniorOfficerOf` family). Field-left emits `cmp di,ax` — one byte of operand order off.
- **The push-ecx pad + early spill**: `Derived *o = this;` as the FIRST statement, when `this` is otherwise unused until the tail and three cross-call values take ebp/esi/edi, reproduces `push ecx / push ebp / mov ebp,[esp+0xc] / mov [esp+0x4],ecx` — no ebx save.
- **The ForgetForce/CommitForce/ReconsiderFocusIngot trio is one idiom**: the same scan-and-show tail with `int c` + `(char)(1 << (short)c)` + `goto call`; VC5 duplicates the found-tail only when the shared tail is short (ForgetForce: duplicated AFTER the epilogue; CommitForce/Reconsider: jmp back — CommitForce because the post-call code is long).

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `b33a30ed…`, decls.h `da692aaa…`, host.cpp `fc68d323…`): `bash build.sh uocn-r33a` / `uocn-r33b`, canonical flags `/O2 /Ob2`. (The probe tags uocn-r33a/b were compile-only states measured to JSON first and then overwritten by the canonical runs — the measured probe evidence is preserved in `/tmp/opencode/uocn/r33*-a.json`; the round-30/31 tag-reuse precedent.)
- build-a/UOcean.obj 73,464 B SHA-256 `9049ca15e3e3b485df38de791736f5b27af824f0e629446001a70d3e226446e2`; build-b/UOcean.obj `75ec63c3c4f880178017313c1b7c3a8c413a7e856316f5dedf7a27e897e8f7b0` — a==b: the objects differ at exactly one byte (COFF timestamp), host.exe at one byte (PE timestamp), host.obj at one byte. build-a/host.exe SHA-256 `1fa2eb48b8efee7d140eb9e27394268c8d62eaaf148743df648707d897b37bee`. Module identity digest unchanged `376d40c1…`. Canonical build dirs refreshed from the tag outputs (build.sh builds under `/mnt/c/Temp/openimp2/build/<tag>`).
- Probe tags (compile-only, non-canonical): uocn-r33a (first ForgetForce decode), uocn-r33b (field-left compare), uocn-r33c (getter-left — ForgetForce exact), uocn-r33d (CommitForce decode — exact; identical source to the canonical). Snapshots: `/tmp/opencode/uocn/snap-33-0-pristine` (start-of-round, hash-verified against round 32: UOcean.cpp `6f69cfc7…`, decls.h `c408fdfc…`, host.cpp `59a91f2f…`), `snap-33-1-ff-decode`, `snap-33-2-ff-v1`, `snap-33-3-ff-v2`, `snap-33-4-cf-decode` (accepted; live src verified identical).
- Drift: OK at start (pristine source vs canonical, uocn-drift-r33-start); **OK twice at end** after the canonical refresh (uocn-drift-r33-end1/end2, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the fixed tool: object 103/139 exact, 7,736/17,834 equal, 2,629 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact; data 95/95; a/b member rows and summaries identical. Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,380 → 4,389).
- §5 length claims: ForgetForce object extent 187 B (built_stripped 186 = target_stripped 186), CommitForce 209 B (209 = 209) — both length-exact; their linked residuals are the relocation class (ILT thunks + statically-linked calls), as everywhere in this module.


## Round 34: GetZoneAt and Free@TOcean closed — the bare-for guard fold, the for(;;) sweep, and the unconditional delete (2027-01-01)

**Closed: `?GetZoneAt@TOcean@@QAEPAVTZone@@F_N@Z`** (object 7/189 unmasked equal, differing 182, 6 relocations → **exact outside relocations**: 185/185 unmasked, 28 masked, 7 relocations; linked built_stripped **212 = target_stripped 212**, 192 equal, first_difference +6, differing 21 — the relocation class).
**Closed: `?Free@TOcean@@UAEXXZ`** (object 14/200 unmasked, differing 186, 17 relocations → **exact outside relocations**: 200/200 unmasked, 64 masked, 16 relocations; linked built_stripped **264 = target_stripped 264**, 216 equal, first_difference +7, differing 48 — same class).
Module **103/139 → 105/139**; object equal bytes 7,736/17,834 → **8,100/17,830** (+364; compared −4 = mask growth on the two members, not lost bytes); relocation bytes 2,629 → 2,633 (+4 = GetZoneAt's new gOceanMgr global; Free −1 relocation = the sweep's duplicated fFirst load, which the target also lacks). Linked 21/139 exact (475 bytes) unchanged; gaps 18/18 exact (exact_bytes 520 → 336 — the linked-image windows moved with the build, 3 layout differences as before, all still exact); data 95/95. The all-139 check holds by construction: every probe step was measured against its predecessor and changed exactly one member (r34a: GetZoneAt only; r34b: GetZoneAt only; r34c/d/e: Free only), and the final canonical object rows are identical to the last probe's (r34e) — exactly two members changed vs the pre-round canonical, zero regressions, zero movements.

**Length-truth note (§5):** both members' stored linked `built_stripped` values had been the address-window fallback (264 for Free was the target's length sliced onto ours, masking that ours was truly 302 bytes). This round's claims cite the regenerated linked rows (nm-resolved true extents): **212 = 212 and 264 = 264**, both length-exact after the fixes. The 38-byte excess in Free before the fixes is accounted for below.

### `?GetZoneAt@TOcean` — the decode (target 0x5b0a20, 213 B) — semantic audit on paper first

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue order | `mov al,[esp+8]` (flag read) is the FIRST instruction; `mov ecx,[0x7606f4]` (gMapMgr) hoisted above the `push esi/push edi`; index read `mov di,[esp+0xc]` after the pushes; `test al,al / je else` | **FIXED** — ours had a hoisted `MapEntry *m = &gMapMgr->table_[index];` first (gMapMgr loaded before the flag read, flag read later into dl) |
| 2 | address derivation | gMapMgr stays in ECX; EACH branch re-derives `&table_[index]` itself (`mov edx/ecx,[ecx+0x10] / movsx eax,di / lea eax,[eax+eax*4]`) — no hoisted address | FIXED (consequence of 1: remove the hoist) |
| 3 | owner test | `movsx ax,byte [edx+eax*8+0x18]` (SIGNED 16-bit read of the `char` field), `cmp ax,0x32 / jl`, `cmp ax,0x38 / jl`→port, `cmp ax,0xe / jne`→zone — the `< 0x38` form, not `<= 0x37` | **FIXED** — named `short o` local inside the if + `o >= 0x32 && o < 0x38 \|\| o == 0x0e` (ours: byte compares, `<= 0x37/jle`) |
| 4 | flag-true + owner-miss | `jne` falls INTO the zone tail — the same code as flag-false | CLEARED — the nested-if spelling reproduces the fall-through |
| 5 | port compares | order `cmp word [eax+0xc],di`, `[eax+0x24],di`, `[eax+0x4c],di` (0x0c, 0x24, 0x4c — all 16-bit vs the index arg) | **FIXED** — ours compared 0x4c first |
| 6 | walk helpers | GetFirstPort/GetNextPort called OUT-OF-LINE (each expanding its own IsKindOf walk); found test `test esi,esi / mov eax,esi / je →null` | CLEARED |
| 7 | zone read | `movsx ax,byte [ecx+eax*8+4]` (SIGNED), `cmp ax,0x16 / jl`→null — **ours had `movzx` + `0x15/jle` from a `(unsigned char)` cast: a real semantic deviation** (signed −1 must return 0; ours indexed zones_[239]) | **FIXED (§5 semantics)** — `short z = ...field4;` |
| 8 | zone tail | `movsx eax,ax / mov ecx,[0x75ccac] / sub eax,0x16 / lea edx,[eax+eax*8] / lea eax,[eax+edx*2] / mov edx,[ecx+8] / lea eax,[edx+eax*4]` — zones_ fetched through the **gOceanMgr GLOBAL** (0x75ccac; identity confirmed by corpus scan: call receiver everywhere, stored at destruction sites, the `[g+8]` zones_ idiom in siblings), not through `this` — contrast the EXACT `?Sea@TOcean` (0x5b0970), which reads `[ecx+8]` through this | **FIXED** — `return &gOceanMgr->zones_[z - 0x16];` |
| 9 | semantics | flag && owner ∈ [0x32,0x38) ∪ {0x0e} → first TPortZone with 0x0c/0x24/0x4c == index (else 0); otherwise z = signed table_[index].field4, z < 0x16 → 0 else &gOceanMgr->zones_[z−0x16] | CLEARED |

Probes: uocn-r34a (items 1–3+5+7+8 in one edit): 7/189 → 156/185 — the stream matched instruction-for-instruction except ONE divergence: the zone-tail branch polarity (ours `jge` over a null return; target `jl` to a null return). Source shape `if (z < 0x16) return 0; return ...;` produces the skip-over form; **uocn-r34b** flipped it to `if (z >= 0x16) return &gOceanMgr->zones_[z - 0x16]; return 0;` → **185/185, exact in one further compile** (je/jl/jne displacements byte-identical: `0f 84 83`, `75 62`, `7c 06`, `74 17`, `75 e9`, `7c bc`).

### `?Free@TOcean` — the decode (target 0x5af780, 264 B)

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue | `push ebx/push ebp/push esi / mov ebx,ecx / mov ecx,[0x760704] / push edi / xor edi,edi` — this→EBX, zero→EDI, unlink temp→EBP | follows from the source fixes (measured: the roles fell into place with item 5) |
| 2 | H_5a03c0 | called with **NO stack argument** (ILT 0x404b01 → 0x5a03c0; the callee ends in plain `ret`; nothing pushed) | **FIXED** — `void H_5a03c0();` (decls.h decl + host.cpp stub def + call site; the stub's only caller is Free) |
| 3 | seaDistances block | `push eax / call CRT-delete[] / add esp,4` then seaDistances=0, seaDistCount=−1 (10-byte immediate), seaCount=0 — direct global stores, in that order | CLEARED |
| 4 | the zone unlink loop | a BARE `for (int i = 0; i < field4_; i++)` — NO `if (field4_ > 0)` wrapper: VC5 folds the for's pre-test into `cmp word [ebx+4],di / jle` (16-bit memory compare vs the zero register, `0 < (short)x`), and the loop-bottom re-reads `movsx eax,word [ebx+4] / inc edx / add esi,0x4c / cmp edx,eax / jl` — **ours had the if wrapper and emitted the compare TWICE** (`mov ax / cmp ax / jle` ×2) | **FIXED** — remove the if; the for IS the guard |
| 5 | unlink body | zones_ base `[ebx+8]` reloaded per iteration, `add eax,esi` (esi = byte offset += 0x4c); the fFirst compare/store re-loads `z->prev_` after the global store; prev/next unlink through EBP; `next_=0/prev_=0` via EDI | CLEARED (registers followed from 1/7) |
| 6 | `delete[] zones_` | `mov ecx,[ebx+8] / cmp / je / mov edx,[ecx] / push 3 / call [edx+4]` — virtual slot 1, array flag 3 — **NO `zones_ = 0` store after** | **FIXED** — remove `zones_ = 0;` |
| 7 | the fFirst sweep | head `mov esi,[fFirst] / cmp esi,edi / je exit` **FUSED** with walk-1's z-init (no copy, no duplicated pre-test); ONE walk register (esi) reused for both walks; walk-2's init+pre-test fused (`mov esi,[fFirst] / cmp / je →Free-call`); back edge = plain `jmp head` — **the loop is NOT rotated**. This is the unrotated signature of a `for (;;)` outer loop: no condition to rotate, the head's load+test serves as the walk-1 pre-test, the walk-1 `z &&` guard is that same test, and the (VC5-unprovable, hence kept) `if (!z) break;` sits between the walks | **FIXED** — `while (TZone::fFirst)` → `for (;;)` |
| 8 | walk bodies | IsKindOf jne-exits; advance `mov esi,[esi+0x1c] / cmp esi,edi / jne walk` — bottom-tested on prev_ | CLEARED |
| 9 | `n->Free()` | `mov eax,[esi] / mov ecx,esi / call [eax+0x1c]` — virtual slot 7 | CLEARED |
| 10 | field10_ tail | `mov ecx,[ebx+0x10] / push ecx / call CRT-delete / add esp,4` — **UNCONDITIONAL, no null test** (12 B) | **FIXED** — ours had `if (field10_)` (+4 B and an eax-vs-ecx load); `delete field10_;` bare (null-safe by the language) |
| 11 | `delete this` | `cmp ebx,edi / je / mov edx,[ebx] / push 1 / mov ecx,ebx / call [edx+4]` — slot 1, scalar flag 1 — the null test IS present here | CLEARED (`if (this) delete this;` stands) |
| 12 | semantics | frees the sea-distance scratch, unlinks zones_[0..field4_) from the static list without deleting them, deletes the zones_ array, deletes every TPortZone still on the list (slot-7 virtual Free), deletes field10_, deletes this | CLEARED |

Probes (each measured, then superseded): **uocn-r34c** (items 2+4+6+10 — the four spelling/semantic fixes, loop structure intact): 14/200 → 97/196, extent 302 → 288; **uocn-r34d** (item 7, the `for (;;)` sweep): 97/196 → 177/200 — the sweep shape AND the register roles (this→ebx, zero→edi, temp→ebp, prologue push order) fell into the target's form in the same compile; **uocn-r34e** (item 10 refinement — the guard removal was already in r34c but the r34c form still tested field10_ via eax; the bare delete also flips the load to `mov ecx,[ebx+0x10]`): 177/200 → **200/200, exact outside relocations**, content ends at offset 264 = the target's length.

### The §5 semantic findings (semantics win over the proxy)

- **`GetZoneAt`'s `(unsigned char)` cast was a real deviation**, not a byte artifact: with a negative `field4` the target returns 0 (signed `movsx`), ours indexed `zones_[z-0x16]` with a 0..255 index — an out-of-bounds read on hostile data. The signed spelling is both faithful and byte-exact.
- **`Free`'s null-guards after deletes were reconstructions, not behavior**: the target stores no null after `delete[] zones_`/`delete field10_` and tests neither; it DOES test `this` before `delete this`. All four stores/tests removed where the target lacks them.
- **`H_5a03c0` takes no argument** — the `(0)` was an invented signature.

### Banked levers

- **The bare-for guard fold**: `if (count > 0) { for (i = 0; i < count; i++) … }` costs a duplicated compare; the target spells the guard AS the for's pre-test, which VC5 folds to a 16-bit memory compare against the zero register (`0 < (short)x` needs no extension). Applies wherever a loop-guard if precedes a count-tested for.
- **`for (;;)` = the unrotated sweep**: an outer `while (global)` over a body that re-reads the same global into its walk variable rotates (bottom re-test + head copy + duplicated pre-test, +14 B here). The target's shape — plain `jmp` back edge, fused head, single walk register — is what `for (;;) { T *z = global; while (z && …) …; }` emits. Register roles (this→ebx, zero→edi, walk→esi, temp→ebp) followed without further probing.
- **The global-vs-this accessor choice is a real spelling**: `zones_` through the `gOceanMgr` global in GetZoneAt, through `this` in the exact `Sea` — both target idioms coexist in one TU; the choice is per call site, and the corpus scan (load-as-receiver, store-at-destruction, `[g+8]` idiom) is the way to identify which global a tail uses.
- **Unconditional delete**: where the target calls operator delete without a null test, ours must too — the guard costs 4 bytes and an opcode-byte divergence (`mov eax` vs `mov ecx` for the pushed arg).

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `3d3042e1…`, decls.h `c921b521…`, host.cpp `1d6d3933…`): `bash build.sh uocn-r34a` / `uocn-r34b`, canonical flags `/O2 /Ob2`. (Probe tags r34a–r34e were compile-only, measured to JSON before the canonical builds overwrote the tag dirs — the round-30/33 tag-reuse precedent; probe evidence preserved at `/tmp/opencode/uocn/r34{a,b,c,d,e}-a.json`.)
- build-a/UOcean.obj 73,463 B SHA-256 `16b049952507af9b5c10390a706524a1c19e08783b81c4b6756c6cf67449a54d`; build-b/UOcean.obj `710d2a3a07d945ab84ae67a2185c5ebeee7b71a1ff96ecc5586e918022b3e798` — a==b: the objects differ at exactly one byte (COFF timestamp, offset 4); host.exe at one byte (PE timestamp, offset 184). build-a/host.exe SHA-256 `04af43d3fa294b366b36c7c0081e37aedbe623ba65b1dc51fe2e3104eaa2b95a`. Module identity digest unchanged `376d40c1…` on both sides. Canonical build dirs refreshed from the tag outputs.
- Snapshots (all from LIVE src, uniquely named): `/tmp/opencode/uocn/snap-34-0-pristine` (hash-verified against round 33), `snap-34-1-pre-gza`, `snap-34-2-gza-v1`, `snap-34-3-gza-closed`, `snap-34-4-pre-free`, `snap-34-5-free-v1`, `snap-34-6-free-v2`, `snap-34-7-accepted` (live src verified identical).
- Drift: OK at start (pristine source vs canonical, uocn-drift-r34-start); **OK twice at end** after the canonical refresh (uocn-drift-r34-end1/end2, throwaway tags only). No reverts were needed this round (every probe moved forward and was kept or superseded), so no mid-round drift checks.
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the fixed tool: object 105/139 exact, 8,100/17,830 equal, 2,633 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact (336 bytes, 3 layout differences — the linked-image windows moved with the build, all still exact); data 95/95; A==B verified (summaries identical, no member-row mismatches, object rows differ only at the timestamp byte).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,389 → 4,384 — the Free simplifications are line-count negative).
- §5 length claims: GetZoneAt linked built_stripped **212 = target_stripped 212**; Free **264 = 264** — both length-exact. The pre-round stored `264` for Free was the address-window fallback masking a true 302-byte extent (the F8 pattern through the fallback, as documented for BuildPort in round 32).

### Next front (final convention, differing bytes)

`CalculateYourGeometry` 205, `NameThyself@TPortZone` 217, `ExposeTo` 249, `ShowFocusIngot` 273, `ITScore` 296, `GetStrategicValue` 297 — none behind a recorded wall; the walled set is unchanged (table-A pair, UpdateOccupants flag, ??0TZone, DimAll, GetSafestNearbyZoneFor, HasFreeShipsOfPlayer, NukePort, GetLandPortAt, CanBeTargetOf, AttachNeighbors, bestcenter W1/W2, BuildPort W-BP1..4).

## Round 35: CalculateYourGeometry and NameThyself@TPortZone closed — the sea-code assignment decoded, and the RNG shift that was one bit wrong (2027-01-01, repeat round)

**Closed: `?CalculateYourGeometry@TZone@@QAEXXZ`** (object 12/217 unmasked equal, differing 205, 0 relocations → **exact outside relocations**: 209/209 unmasked, 8 masked = 2 relocations, the two `gRand76634C` absolute stores; linked built_stripped **217 = target_stripped 217**, 211 equal, first_difference +178, differing 6 — the relocation class).
**Closed: `?NameThyself@TPortZone@@UAEXPADPBD@Z`** (object 10/227 unmasked equal, differing 217, 1 relocation → **exact outside relocations**: 179/179 unmasked, 52 masked = 13 relocations × 4 bytes, exactly the EH-record/global/ILT references; linked built_stripped **230 = target_stripped 230**, 197 equal, first_difference +9, differing 34 — same class).
**Moved (TU-wide side effect): `?GetStrategicValue@TZone@@QAEJXZ`** (object 4 → 6 unmasked equal, window 301 and 6 relocations unchanged — VC5's translation-unit optimisation state; the round-15/29 precedent, a forward move).
Module **105/139 → 107/139**; object equal bytes 8,100/17,830 → **8,468/17,774** (+368; compared −56 = the two members' relocation-mask growth, not lost bytes); relocation bytes 2,633 → 2,689 (+56). Linked 139/139 compared, 21/139 exact (475 bytes) unchanged; gaps 18/18 exact (336 → 520 bytes — the linked windows moved with the build, 3 layout differences as before, all still exact); data 95/95. The all-139 check against the pre-round canonical shows **exactly three members changed** — zero regressions, zero other movements.

### `?CalculateYourGeometry@TZone` — the decode (target 0x5ac900, 217 B) — semantic audit on paper first

The previous body was **semantically wrong**: the target never writes `field48_` here. It assigns the zone's sea-code in `field4_`:

| # | item | target | verdict |
|---|---|---|---|
| 1 | guard `field4_ == -1` (16-bit `cmp word [reg+4],-1`) placed BEFORE the callee-saved pushes; `jne` → an epilogue that pops only the this-home | `push ebp / mov ebp,ecx / cmp / jne pop-ebp-ret` | decode |
| 2 | `this`→EBP (no frame), `v` (the class code)→EBX for the whole statement; vptr load hoisted above `push edi/push esi/push ebx` | `mov eax,[ebp]` before the pushes | decode |
| 3 | `IsPortZone()` virtual **slot 14** (`call [eax+0x38]`), port branch FIRST in source (`test al,al / je →else`) | | decode |
| 4 | port: `v = 5`, `jmp` the shared tail | `mov ebx,5 / jmp 0xb1` | decode |
| 5 | else: `v = neighbors_.count_` — **dword load** (`mov ebx,[ebp+0x34]`) with **16-bit compares at every use** → `long v` + `(short)` casts at the four compare sites (a plain `short` local emits a 16-bit load, which the target does not have) | `cmp bx,2 / cmp bx,5 / cmp bx,3 / cmp bx,4` | decode |
| 6 | `(short)v == 2` → **Get(1) evaluated first** (its bounds check reuses the cached `v`: `mov eax,ebx / cmp eax,1 / jbe`), **Get(0) second** (fresh count reload: `mov eax,[ebp+0x34] / test eax,eax / jbe`) | | decode |
| 7 | **no null tests** on the elements — the previous body's `a && b &&` is not in the target (`mov ecx,[eax]` unconditional) | | **FIXED** |
| 8 | the membership test is **`Find` ON THE SET, nested**: `neighbors_.Get(0)->neighbors_.Find(neighbors_.Get(1))` — VC5 evaluates Find's ARGUMENT before its receiver (Get(1) addr → Get(0) addr → a-deref `mov ecx,[eax]` → add ecx,0x28 → Find walk with b's deref LAST, `mov esi,[esi]` at the loop setup). The walk counts at `[set+0xc]` / data `[set+4]` (the set-base addressing), NOT the HasNeighbor-member inline's `[this+0x34]`; the `(char)(… != 0)` cast supplies the target's `xor ecx,ecx / test eax,eax / setne cl / test cl,cl` materialization; found path `lea eax,[edi+eax*4] / jmp` back to the shared test. Spelled as named locals, VC5 derefs eagerly and the order breaks — probe uocn-r35a measured 42/209 that way | 0x2e–0x79 | decode |
| 9 | found → `v = 1` (`mov ebx,1`) | | decode |
| 10 | clamps: `if ((short)v > 5) v = 4; else if ((short)v > 3) v = 3;` (signed 16-bit, the else-if chain gives the target's cmp/jle/mov/jmp/cmp/jle/mov shape) | 0x80–0x93 | decode |
| 11 | `if (!provinces_.count_) v = 4; else if ((short)v == 4) v = 3;` (`provinces_.count_` dword test `[ebp+0x44]`) | 0x98–0xac | decode |
| 12 | tail: the RNG step **inlined** (`mov eax,[0x76634c] / imul eax,eax,0x15a4e35 / inc / store / shr 0xc / and 3`) then `field4_ = (short)((r&3) + v*4)` via `lea edx,[eax+ebx*4]`; 16-bit store; `pop ebx/pop esi` scheduled before the store | 0xb1–0xd3 | **FIXED** — was `field48_ = 1/5` |

**The `Rand76634C` shift fix (shared helper, not this member alone):** the target's step is `shr eax,0xc` (LOGICAL) — our `int gRand76634C` gave `sar`. The target's NameThyself@TZone carries the same `shr`, while its fixer `% 0x25` needs `cdq/idiv` (signed) and `% provinces_.count_` needs unsigned `div`. The spelling that satisfies all three sites: `return (int)((unsigned)gRand76634C >> 12) & 0x7fff;` — logical shift, signed `int` return, mask folding to `and eax,3` here. NameThyself@TZone verified unchanged at 47/549 (no regression; its `sar`s were already wrong bytes it did not match anyway).

Semantics: an unclassified zone (`field4_ == -1`) gets class = port → 5, else neighbour count (1 if its two neighbours are mutually adjacent), clamped (>5→4, >3→3, no provinces→4, ==4→3), then `field4_ = (rand&3) + class*4` — one of four random variants within the class, codes 0..23. One RNG step consumed per unclassified zone.

Probes: uocn-r35a (the decode with named `a`/`b` locals + the old signed shift): 12/217 → 42/209 — structure right, eager deref and `sar` wrong; **uocn-r35b** (nested Find + the shift fix): **209/209, exact outside relocations in one compile** — 79/81 instructions identical, the two "differences" being the relocation placeholders.

### `?NameThyself@TPortZone` — the decode (target 0x5aee70, 231 B) — exact in one compile (uocn-r35c)

The previous body was a stub (`TZone::NameThyself(dst, src);`). The target ignores **both arguments** (no reads of the dst/src homes; `ret 8` pops them untouched) and names the port from its owner country:

| # | item | target | verdict |
|---|---|---|---|
| 1 | SEH frame (`mov eax,fs:[0] / push -1 / push handler / push eax / mov fs:[0],esp / sub esp,8`) — the EH state lives in the `push -1` home: dword 0 at 0x59, byte 1 at 0x7d, byte 0 at 0xb9, dword −1 at 0xc7, restored from `[esp+0x10]` (old fs) at 0xd4 | | decode |
| 2 | `this`→ESI (`push esi / mov esi,ecx`), `push edi`; gMapMgr→EDX first, `table_`→ECX, then the tile read | 0x18–0x25 | decode |
| 3 | country index: `movsx eax, word [esi+0x4c]` (field4c_, short) → `lea eax,[eax+eax*4]` (tile*5) → **16-bit read** `mov ax, word [ecx+eax*8+0x16]` = `table_[tile].field16` (the read reuses/truncates eax) | | decode |
| 4 | `v16 == -1` (`cmp ax,0xffff / jne`): record = 0 (`xor edi,edi`) — the record read later would touch `[0xd0]` unconditionally on that path; faithful, no invented guard | | decode |
| 5 | record base: `movsx eax,ax / lea ecx,[eax+eax*2] / lea ecx,[ecx+ecx*8] / shl ecx,1 / sub ecx,eax / lea edi,[edx+ecx*4+0x18]` = `gMapMgr + idx*212 + 0x18` (the 212-byte country records at +0x18; VC5's ×53-×4 decomposition spelled `v16 * 212`) | 0x3b–0x48 | decode |
| 6 | TWO adjacent `CGameStr` locals: `s1` constructed first (→ `[esp+0xc]`), `s2` second (→ `[esp+8]`), the state store between — both before GetString | 0x4c–0x66 | decode |
| 7 | `gSimMgr->GetString(0xdf6, field4_, s1)` — virtual **slot 33** (`call [edx+0x84]`), 3 stack args, callee-cleans; owner arg loaded `mov ax,[esi+4]` then pushed | 0x66–0x82 | decode |
| 8 | record name: `mov ecx,[edi+0xd0]` — the country's name pointer at record+0xd0, pushed as the 4th arg | 0x88 | decode |
| 9 | `H_5fa930(gSimMgr, &s2, s1.data_, recName)` — **FOUR args** (`add esp,0x10`): the ILT 0x409a48 resolves to the SAME 0x5fa930 TZone::NameThyself calls. Re-reading TZone's target site: it also pushes 4 args + `add esp,0x10`, and its `mov byte ptr [esp+0x3c],3` is a FRAME-SLOT store, not a fifth push — the round-11 "count byte 3" reading was wrong. New 4-arg overload declared (decls.h + host.cpp stub); the 5-arg declaration stays for TZone's source until TZone's member is reopened (untouched this round, verified unchanged) | 0x92–0xa5 | **FIXED** |
| 10 | `name_ = *(CStr255 *)&s2;` — the 0x6a7684 assign, `lea ecx,[esi+8]` (name_ at +0x08) | 0xa8–0xb4 | decode |
| 11 | dtors reverse order: s2 (state→0) then s1 (state→−1) — the round-11 CGameStr machinery (ctor 0x6a73f2 ×2, assign 0x6a7684, dtor 0x6a753d ×2, all three rel32 sites verified against those addresses) | 0xb5–0xd3 | decode |
| 12 | epilogue `pop edi / mov fs:[0],ecx / pop esi / add esp,0x14 / ret 8` | | decode |

Probes: **uocn-r35c: exact outside relocations on the first compile** — instruction streams identical except the relocation placeholders; our content ends at 231 bytes exactly (trailing nops are COMDAT padding outside the symbol).

### Walls

No new walls. The walled set is unchanged and untouched: table-A pair (`GetRiverExit`/`RiverFlowsThroughForeigner`), UpdateOccupants materialised flag, `??0TZone` (six probes, r28), DimAll (SIB), GetSafestNearbyZoneFor (test operand), HasFreeShipsOfPlayer (byte-register homes), NukePort (port home), GetLandPortAt, CanBeTargetOf, AttachNeighbors, bestcenter W1/W2, BuildPort W-BP1..4.

### Next front (final convention, differing bytes)

`ExposeTo` 249, `ShowFocusIngot` 273, `GetStrategicValue` 295, `ITScore` 296, `EnumerateBeaches` 309, `PickIngotTileRadially` 313 — none behind a recorded wall; everything smaller is in the wall list above.

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `0008e42c…`, decls.h `4484e78d…`, host.cpp `48c48c0e…`): `bash build.sh uocn-r35a` / `uocn-r35b`, canonical flags `/O2 /Ob2`. (Probe tags r35a–r35c were compile-only, measured to JSON before the canonical builds overwrote the tag dirs — the round-30/33/34 tag-reuse precedent; probe evidence preserved at `/tmp/opencode/uocn/r35{a,b,c}-a.json`.)
- build-a/UOcean.obj 74,331 B SHA-256 `3e1cfe417e83b920cfdc733cf0be6462c5205ca7355063cbd75f17d5532d7bf8`; build-b/UOcean.obj `fbc1ed2b5b971a3893dd1690391d528427dc88b0da5388159a6ac85fbe51caf2` — a==b: the objects differ at exactly one byte (COFF timestamp), host.exe at one byte (PE timestamp), host.obj at one byte. build-a/host.exe SHA-256 `dbfc3210d220a700091533b18df31a8805421d67495403a2afbb4aea8701ef10`. Module identity digest unchanged `376d40c1…` on both sides.
- Snapshots (all from LIVE src, uniquely named): `/tmp/opencode/uocn/snap-35-0-pristine` (hash-verified against round 33's handoff), `snap-35-1-pre-cyg`, `snap-35-2-pre-nested`, `snap-35-3-pre-ntp` (live src verified identical to the accepted state). No reverts were needed this round (every probe moved forward), so no mid-round drift checks.
- Drift: OK at start (pristine source vs canonical, uocn-drift-r35-start); **OK twice at end** after the canonical refresh (uocn-drift-r35-end1/end2, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the fixed tool: object 107/139 exact, 8,468/17,774 equal, 2,689 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact (520 bytes, 3 layout differences); data 95/95; A==B verified (summaries identical, no member-row mismatches, object rows differ only at the timestamp byte).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,389 → 4,405 — the CalculateYourGeometry body and the TPortZone reconstruction added lines, the `int Rand76634C();` prototype +1).
- §5 length claims: CalculateYourGeometry linked built_stripped **217 = target_stripped 217**; NameThyself@TPortZone **230 = 230** — both length-exact (the pre-round stored 215 for CYG was its true short extent, honestly measured under the post-F8 object path).

## Round 36: ExposeTo decoded in full (+134 equal bytes) and ShowFocusIngot's guard decoded (+74) — two new walls: the GetNextPort inline decision and the v-chain scheduler slot (2027-01-01, repeat round)

**Moved: `?ExposeTo@TZone@@QAEXHVCStr255@@@Z`** (object 9/258 unmasked equal, differing 249, 14 relocations → **143/253**, differing 110 in the 309-byte window, 15 relocations; the member's true compiled extent is now **334** bytes — 25 bytes beyond the target's 309 window, all differing, so the real differing total is **249 → 135**). **Moved: `?ShowFocusIngot@TZone@@UAEXD@Z`** (7/280 → **81/280**; differing **273 → 199**; linked built_stripped **326 vs target_stripped 327** — the old build was 327=327, the new guard spelling is one byte shorter). **Moved (side effect, semantic fix): `?ExposeNeighborsTo@TZone@@QAEXHVCStr255@@@Z`** (21/398, 17 relocations → 17/394, 18 relocations — the `H_558e90` signature correction adds the string argument its target really passes; the member was and is non-exact, and the old 2-arg call was semantically wrong, not a byte-state to preserve). Module **107/139 exact (unchanged — no closure)**; object equal bytes 8,468/17,774 → **8,672/17,765** (+204; compared −9 = the two new call relocations' mask growth); relocation bytes 2,689 → **2,698**. Linked 139/139 compared, 21/139 exact (475 bytes) unchanged; gaps 18/18 exact (520 bytes, 3 layout differences) unchanged; data 95/95 unchanged. The all-139 check against the pre-round canonical shows **exactly three members changed** — zero regressions.

### `?ExposeTo@TZone` — the decode (target 0x5abfa0, 309 B) — semantic audit on paper first

| # | item | target | verdict |
|---|---|---|---|
| 1 | SEH frame (state home `[R-4]`, handler `0x6dc078`); `this`→EBX, player (arg1 at `[R+4]`)→EBP — **before** the edi/esi pushes | 0x5abfa0–0x5abfb9 | decode |
| 2 | guard reads `field12_` into **AL** and tests **8-bit** (`mov edx,1 / mov ecx,ebp / shl edx,cl / test al,dl / je EXIT`) — the mask shift is full-width, the count is the full player arg; spelling: an `unsigned char` local | 0x5abfbd–0x5abfd3 | **FIXED** (old build: `movsx ecx,al / test ecx,edx`, 32-bit) |
| 3 | the clear recomputes the shift **in byte width** (`mov dl,1 / push edi / shl dl,cl / push esi / not dl / and dl,al / xor edi,edi / mov [ebx+0x12],dl`) — spelling: `c &= (unsigned char)~(1 << player)` | 0x5abfd9–0x5abfe5 | decode |
| 4 | loop: `int tile` in EDI, `inc edi / cmp edi,0x1950 / jl`; gMapMgr (0x7606f4) reloaded at the loop head; index math via **`movsx eax,di`** — the table index is the `(short)`-truncated counter (which is also what defeats VC5's strength reduction and keeps the ×5·×8 multiply inside the loop — the old build's `&table_[tile]` induced the 0x28/iteration byte-offset accumulator) | 0x5abfe8–0x5abffa | **FIXED** |
| 5 | owner read `movsx ax, byte [edx+eax*8+0x18]` → **short local**, compares 16-bit: `cmp ax,0x32 / jl CHECK14; cmp ax,0x38 / jl PORT; CHECK14: cmp ax,0xe / jne TERRAIN` — the **positive-form** condition `((owner >= 0x32 && owner < 0x38) \|\| owner == 0x0e)`; old build: `char t`, complement form, byte compares | 0x5ac000–0x5ac010 | **FIXED** |
| 6 | port walk: GetFirstPort **inlined** (`mov esi,[0x75ccb8]` + skip loop, the IsKindOf literal 0x7076b8 = RUNTIME_CLASS(TPortZone); the thunk `0x6a72b0` = vslot-0 GetRuntimeClass → `H_6a7367` IsDerivedFrom); found-tests **in the order +0x0c, +0x24, +0x4c**, all `cmp word [eax+N],di` (16-bit, vs the counter's di); advance **calls GetNextPort out-of-line** (`mov ecx,eax / call ILT 0x40834b` → 0x5af300) | 0x5ac016–0x5ac05a | **FIXED** (old: 4c-first order, 32-bit compares via movsx, second walk inlined) |
| 7 | terrain (cold block placed **after the ret 8**, 0x5ac0b1, jumping back to the compare): `movsx ax, byte [ecx+4]` — the record base ECX computed eagerly at 0x5abff7 is reused; `cmp ax,0x16 / jl SET0`; `zone = gOceanMgr(0x75ccac)->zones_ + (t-22)*76` (the ×19·×4 decomposition = `sizeof(TZone)` 76) | 0x5ac0b1–0x5ac0d3 | decode |
| 8 | both not-found paths merge into **one `xor eax,eax`** at 0x5ac05a (the sinked `zone = 0`); zone lives in **EAX**, `this` stays in EBX — `cmp eax,ebx` — reachable only by assigning `zone` **explicitly in every path** (two `zone = 0` merge at the join); the old shape kept zone in EBX across the loop, spilling `this` to a home | 0x5ac037–0x5ac05c | **FIXED** |
| 9 | the inner call is **`H_558e90(tile, player, CStr255 text)`** — THREE stack args: `ret 0xc` at the callee + its own early-path dtor on `[R'+12]` prove the third formal is the by-value string. The caller choreography: `push ecx` (temp slot in the args area) / `lea edx,[esp+0x28]` (= `[R+8]`, the by-value formal — VC5 stack-copies the 4-byte MFC-handle object) / `mov [esp+0x24],esp` (temp address homed in the DEAD arg1 slot = establisher frame +0x10, for the unwinder) / `mov ecx,esp / push edx / call CString copy ctor (0x6a7402` — MFC share-or-clone: refcount ≥ 0 → share + InterlockedIncrement `[0x76c1c8]`, else clone`)` / `mov ecx,[gMapMgr] / push ebp (player) / push edi (tile) / call 0x401feb` | 0x5ac05e–0x5ac07d | **FIXED** (old: `H_558e90(int,int)` decl, no string) |
| 10 | EXIT (both paths converge): `lea ecx,[esp+0x1c]` (= `[R+8]`, the formal) / `mov [esp+0x10],-1` / call CStr255 dtor `0x6a753d` / `mov ecx,[esp+8]` (old fs) / `pop ebp / pop ebx / add esp,0xc / ret 8`; the early `je` lands past the edi/esi pushes **and** their pops | 0x5ac08d–0x5ac0ae | decode |

Semantics: un-expose this zone (`field12_` bit `player&31` cleared only if set), then scan all 6480 map tiles: a tile owned by a major power (50–55) or 14 belongs to the port zone covering it (any of its three tile-index fields), otherwise terrain ≥ 22 gives the sea zone `zones_[terrain-22]`; when the covering zone is `this`, `gMapMgr->H_558e90(tile, player, text)` fires. One RNG-free helper call per matching tile; the formal string is destroyed on every exit path. Every item CLEARED — no guesses shipped.

Probe history: **uocn-r36a** (first compile after the five edits): 7/257 — the shape was right but `zone` still lived in EBX; the zone-merge rewrite (`TZone *zone;` assigned in every branch + `goto done`) jumped to **143/253 in one compile**. The `for`-spelled walk then measured **inert** (143 unchanged) and was kept (equivalent, idiomatic). Round-41's footgun respected: nothing was probed against a partial body.

### `?ShowFocusIngot@TZone` — the decode (target 0x5add60, 328 B, no SEH frame)

| # | item | target | verdict |
|---|---|---|---|
| 1 | `cur = gMapMgr->table_[field24_].owner` → **BL** (materialised register, not a memory operand); `v = [gGlobalA668+0x130]` → EDI; `show` → AL; guard = **`show != (char)(cur >= 0)`** emitted as `test bl,bl / setge cl / cmp al,cl / je EXIT` — a BYTE compare; then `test edi,edi / je EXIT` | 0x5add60–0x5add9a | **FIXED** — old `(bool)show == (cur < 0)` emitted a 32-bit bool/bool compare (`setne dl / and edx,0xff / setl al / cmp edx,eax`), semantically equal only for show ∈ {0,1}; the new spelling matches the target for **every** char value |
| 2 | `diff = (show != 0) ? 1 : -1` computed **after the guard**, branchless: `neg al / sbb eax,eax / and eax,2 / dec eax / mov bl,al` | 0x5adda0–0x5addac | **FIXED** (old build computed it before the guard, keeping BL busy and forcing `cur` to memory) |
| 3 | IsPortZone = virtual slot 14 (`call [edx+0x38]`), receiver setup interleaved with the diff ops | 0x5add9a–0x5addae | decode |
| 4 | port branch: `H_553dc0` (ILT 0x4010aa) with `field24_` pushed 16-bit (`mov dx,word [esi+0x24]`) and `diff*0xe` = `(x<<3 − x)<<1` from `movsx ax,bl`; then vslot **0x1dc (119)** on v: `v119(field24_, 0)`; `ret 4` | 0x5addb5–0x5adde8 | decode |
| 5 | else: `H_553dc0(field24_, diff*0x10)` (`movsx ebx,bl` once, `shl edx,4`); `v119(field24_, 0)`; `AdjacentTile(field24_, 5)` — **cdecl** (`add esp,8`), result `t` in BP, index via `movsx eax,bp`; owner byte compares `== 0x12 / == 0xee` (−18); marker `diff*0x12` = `(x<<3+x)<<1` from the sign-extended EBX; `v119(t, 0)` | 0x5addeb–0x5ade5a | decode |
| 6 | second tile: `AdjacentTile(field24_, 0)`; `o == 0x14 / == 0xec`; `diff*0x14` = `(x·5)<<2`; `H_553dc0(t, …)`; `v119(t, 0)`; EXIT pops ebx,ebp,esi,edi; `ret 4`. gMapMgr is reloaded after every call | 0x5ade5b–0x5adea5 | decode |

Probes: 8 → 20 (the diff moved inside the if + `(char)` guard cast) → **81** (v's load made control-dependent by spelling it in the guard condition: `&& (v = (TViewThing *)APTR(gGlobalA668, 0x130)) != 0` — the plain statement form let the scheduler hoist `[gGlobalA668]` above the whole push block).

### Walls

**W-NP1 (new): GetNextPort must be out-of-line in ExposeTo's walk, and VC5 will not do it.** Everything except the walk advance is now byte-identical to the target; the target emits `mov ecx,eax / call 0x40834b` (→ 0x5af300) while our build expands the skip-loop inline (+25 bytes — 38 vs 13 — making the member 334 vs 309). The target itself INLINES GetNextPort in `GetPortAt`, `GetLastPort`, `Free@TOcean`, `GetZoneAt`, `GetPortZone(TCity*)` and `GetPortZone(short)` — **six exact members legitimately expand it, in both builds** (verified by scanning all 107 exact members for the inline skip-loop pattern) — so `#pragma auto_inline(off)` on its definition would regress all six (forbidden). Per-caller inlining control does not exist in VC5 (the ucb r53 proof). The eight inline-decision sites fit a projected-post-inline-size budget of roughly 316–350 bytes (GetLastPort 84/GetPortAt 105/Free 264/GetZoneAt 213/GetPortZone 118/114 inline both; ExposeTo ~330 borderline — the two compilers split), but a budget is not steerable by spelling. Closing ExposeTo requires this wall to fall.

**W-SF1 (new): the scheduler slot of the `gGlobalA668` chain in ShowFocusIngot.** The target loads the v base between cur's byte read and `test bl,bl` — speculative, before the guard `je`, and NOT above the push block. Our VC5 either hoists the load to the function's very first instruction (plain statement spelling, either source order — measured twice) or pushes it after the guard `je` (condition spelling — the accepted state). The between-slots position is not reachable by statement spelling; the accepted state's residual is exactly that placement plus its register-color fallout (v base in EDX vs EAX, show loaded one instruction earlier, the diff block before the vptr load instead of after, `setge dl` vs `setge cl`). 199 differing bytes remain, all in this category.

The recorded wall set is otherwise unchanged and untouched: table-A pair (`GetRiverExit`/`RiverFlowsThroughForeigner`), UpdateOccupants materialised flag, `??0TZone`, DimAll, GetSafestNearbyZoneFor, HasFreeShipsOfPlayer, NukePort, GetLandPortAt, CanBeTargetOf, AttachNeighbors, bestcenter W1/W2, BuildPort W-BP1..4. Note on OccupyBy: its wall concerns OccupyBy's OWN duplicated `ShowFocusIngot(0)` tail (two paths reaching one exit); ShowFocusIngot's body itself was never walled, and this round's decode of it is new measurement, not a re-attempt.

### §5 length claims

- `ExposeTo`: object COMDAT code extent **334** (334 bytes + 2 pad in the object's `.text` COMDAT) vs target_stripped **309** — **not length-exact** (the W-NP1 inline walk costs 25 bytes); the linked row's `built_stripped 309` is a next-symbol span artifact in this layout and must not be cited as length-exactness.
- `ShowFocusIngot`: linked built_stripped **326 vs target_stripped 327** — one byte short (the guard spelling); the old build was 327 = 327.

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `ae54f96d…`, decls.h `e63abd41…`, host.cpp `9e404742…`): `bash build.sh uocn-r36a` / `uocn-r36b`, canonical flags `/O2 /Ob2` (the probe tag `uocn-r36a` was compile-only and measured to JSON before the canonical build overwrote the tag dir — the round-30/33/34/35 tag-reuse precedent; probe evidence preserved at `/tmp/opencode/uocn/r36a-a.json`). The `build-a`/`build-b` dirs were refreshed from the build tree (they still held round 35's objects — caught because the copied digests matched round 35's records exactly).
- build-a/UOcean.obj 74,377 B SHA-256 `378cd1f174304915d389d65e9eef83b63c01bdf79d857ddf1b50db54a3290783`; build-b/UOcean.obj `f653f84777a6c50f7e41e9500597d6576bc66cb9fb8b342b5052fb7f5590f19b` — a==b: the objects differ at exactly one byte (COFF timestamp), host.exe at one byte (PE timestamp), host.obj at one byte. build-a/host.exe SHA-256 `5c7e45fb69e584c51e1d0a1b042af0cdbf6006a32337c67b8e8f31c63711dfba`; build-b/host.exe `8268e5fff31bd78b1f5779efea999e0f4a32db8638a317e0372c5fd266442d87`. Module identity digest unchanged `376d40c1…` on both sides.
- Snapshots (all from LIVE src, uniquely named): `snap-36-0-pristine` (hash-verified against round 35's handoff: UOcean.cpp `0008e42c…`, decls.h `4484e78d…`, host.cpp `48c48c0e…`), `snap-36-1-pre-build`, `snap-36-2-zone-merge`, `snap-36-3-for-walk`, `snap-36-4-sfi-guard`, `snap-36-5-sfi-order2`, `snap-36-6-sfi-cond`, `snap-36-7-accepted` (live src verified identical to the accepted state). No reverts were needed (every probe moved forward or measured inert and was kept), so no mid-round drift checks.
- Drift: OK at start (pristine source vs canonical, `uocn-drift-r36-start`); **OK twice at end** after the canonical refresh (`uocn-drift-r36-end1`/`end2`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the current tool: object 107/139 exact, 8,672/17,765 equal, 2,698 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact (520 bytes, 3 layout differences); data 95/95; **A==B verified** (summaries identical, zero member-row mismatches; object rows differ only at the timestamp byte).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,405 → 4,410 — the ExposeTo rewrite and the ShowFocusIngot guard added net 5 lines).

### Next front (final convention, object differing bytes)

`ShowFocusIngot` 199, `GetStrategicValue` 295, `ITScore` 296, `EnumerateBeaches` 309, `PickIngotTileRadially` 313, `ExposeNeighborsTo` 377 — `ExposeTo` drops off the front only by the W-NP1 wall (135 real differing bytes, one mechanism from exact). Everything smaller is in the wall list above.

## Round 37: GetStrategicValue closed (the provinces_ operator[] loop and the gGreatPowers port tail decoded) — ITScore moved (+6 equal, signedness fixed) and W-NP1 confirmed to extend to it (2027-01-01, repeat round)

**Closed: `?GetStrategicValue@TZone@@QAEJXZ`** (object 6/301 unmasked equal, 6 relocations → **289/289 unmasked equal, exact outside relocations**: 289 compared, 36 masked = 9 relocations × 4; linked built_stripped **325 = target_stripped 325**, 298 equal, first_difference +24, differing 27 — the relocation class).
**Moved: `?ITScore@@YAHHPAVTZone@@PAUProvince@@@Z`** (object 7 → **13/303** unmasked equal; 10 relocations unchanged; linked built_stripped **343 = target_stripped 343** — length-exact, 330 differing; the residual is the walled walk (below) plus the tile-prologue colors).
Module **107/139 → 108/139** exact outside relocations; object equal bytes 8,672/17,765 → **8,961/17,753** (+289; compared −12 = the new member's mask growth, not lost bytes); relocation bytes 2,698 → **2,710** (+12 = GetStrategicValue's three new call/data relocations: gGreatPowers, gSimMgr's H_5fb1b0 arg push path). Linked 139/139 compared, 21/139 exact (475 bytes) unchanged; gaps 18/18 exact (520 bytes, 3 layout differences) unchanged; data 95/95 unchanged (292 relocation bytes). The all-139 check against the pre-round canonical (r36 handoff, reproduced this round as `/tmp/opencode/uocn/r36check-a.json` — object summary identical: 8,672/17,765, 107 exact) shows **exactly two members changed** — zero regressions, zero other movements. (Note for the next lane: `.local/evidence/rebaseline/uocn-a.json` is stale — it measured the r34-era object; CommitForce/ForgetForce were already exact_outside_masks in the r36 canonical; measure from the stored `uocn-{a,b}.json`.)

### `?GetStrategicValue@TZone` — the decode (target 0x5ac390, 325 B) — semantic audit on paper first

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue `sub esp,8 / push ebx / push ebp / push esi / mov esi,ecx / push edi` — this→ESI; the two frame slots are the loop's strength-reduced induction temporaries (below) | 0x5ac390–0x5ac398 | decode |
| 2 | branch order: `IsPortZone()` (virtual slot 14, `call [eax+0x38]`) tested first, `test al,al / je →else` — the PORT branch is FIRST in source and falls through; ours had the loop branch first (`jne → port`) | 0x5ac399–0x5ac3a0 | **FIXED** |
| 3 | port tile: `movsx eax,WORD [esi+0x4c]` (field4c_ short) → gMapMgr (0x7606f4)→EDX → `lea ecx,[eax+eax*4]` → `mov eax,[edx+0x10]` (table_) → `movsx esi,BYTE [eax+ecx*8+0x4]` — the region byte read SIGNED into a full dword (32-bit movsx, no 66 prefix) and held in ESI across the call | 0x5ac3a2–0x5ac3b6 | **FIXED** (ours: `short s` → 16-bit `movsx si` + a second `movsx ecx,si` at the index; `int s` gives the 32-bit form) |
| 4 | `gSimMgr->H_5fb1b0(s)` (0x75a5b8, thiscall, arg pushed as the full ESI dword), **the return is tested** (`test al,al / je →return 0`) — ours tested the ARGUMENT (`test esi,esi`), not the return: a real semantic deviation (the old body called the helper and discarded its verdict) | 0x5ac3b7–0x5ac3c5 | **FIXED** |
| 5 | port tail: `mov ecx,[esi*4+0x760648]` = `gGreatPowers[s]` — indexed by the RAW region byte (port tiles store the country index 0..0x15 there, the same byte that is the sea-zone code ≥0x16 on water tiles — the GetLandPortAt guard `c >= 0x16` is the corpus proof of the two meanings) → `mov edx,[ecx] / call [edx+0x3c]` — virtual **slot 15**, return consumed as FULL eax → `*53` lea chain → `mov eax,[edx+ecx*4+0xd8]` = the country record's strategic value at +0xd8 | 0x5ac3cb–0x5ac3e7 | **FIXED** (ours: used the region byte directly as the country index and skipped the gGreatPowers→slot-15 lookup entirely; also `g15` was declared `void` — changed to `virtual int g15()` in decls.h; the full-eax consumption at this site is the evidence for the int return, and no other TU member references `?g15@TGreatPower@@` by symbol, so the mangled-name change is invisible) |
| 6 | loop guard: `mov eax,[esi+0x44] / test eax,eax / je →ret0` (the outer `if (provinces_.count_)`) THEN `xor ebx,ebx (sum) / xor edi,edi (i) / test eax,eax / jbe →div` — the loop's own pre-test emitted SEPARATELY (ours already had this shape) | 0x5ac3f6–0x5ac407 | decode |
| 7 | the loop body is **`provinces_[i]` — the inlined `stretch<T>::operator[]`**, NOT `Get(i)`: head test `cmp edi,[esi+0x40] / jb` (i < capacity_ skips growth); OverStretch(i+1) inline: `cmp ebp,0x7fffffff / mov [esp+0x14],ebp / jbe / mov [esp+0x14],0x7fffffff` (cap = min(2·size, INT_MAX)), `mov eax,[esp+0x10] / mov ecx,[esi+0x3c] / push / call realloc (0x683420, DIRECT cdecl) / add esp,8 / test eax,eax / jne →success`; fail path = Stretch(i+1): `realloc(data_, (i+1)*4)` (`lea edx,[edi*4+0x4]`), `capacity_ = i+1`; success: `capacity_ = [esp+0x14]`; then the count clamp `cmp edi,[esi+0x44] / jb / lea eax,[edi+1] / mov [esi+0x44],eax`; then the element read `mov ecx,[esi+0x3c] / mov ecx,[ecx+edi*4]` as the H_54ad00 receiver | 0x5ac41a–0x5ac47c | **FIXED** (ours: `provinces_.Get(i)` — the bounds-guarded reader (`cmp/jae/lea/xor`); the target grows the array and clamps count_ — the operator[] semantics, byte-identical to the exact `?Add@?$set@PAUProvince@` growth formulas with i in place of count_) |
| 8 | induction strength reduction: `[esp+0x10]` = bytes 8(i+1), EBP = 2(i+1), initialised `mov DWORD [esp+0x10],0x8 / mov ebp,0x2` after the guard, updated `add ebp,0x2` (scheduled right after the movsx) and `add ecx,0x8 / mov [esp+0x10],ecx` at the bottom — exactly what VC5 makes of `(i+1)*2` and `(i+1)*2*sizeof(T)` in OverStretch; the frame slots exist because both must survive the realloc call | 0x5ac40d, 0x5ac48a, 0x5ac4a8–0x5ac4b2 | decode (fell out of item 7 in the same compile) |
| 9 | body tail: `movsx eax,ax` (H_54ad00 short) → `*53` chain → `mov eax,ds:[gMapMgr]` reloaded per iteration → `mov ecx,[eax+edx*4+0xd8] / add ebx,ecx`; bottom `mov eax,[esi+0x44] / inc edi / cmp edi,eax / jb` — count_ reloaded per iteration, unsigned loop | 0x5ac487–0x5ac4b6 | decode (ours already matched from `AINT(gMapMgr, 0xd8 + id*0xd4)`) |
| 10 | tail: `mov eax,ebx / xor edx,edx / div DWORD [esi+0x44]` — UNSIGNED division, outside the count_ guard; return-0 block shared by H_5fb1b0-false and count_==0 (`pop edi / pop esi / pop ebp / xor eax,eax / pop ebx / add esp,8 / ret`) | 0x5ac4bc–0x5ac4d4 | decode (ours already matched) |

Semantics: a port zone's strategic value = the owning country record's +0xd8 dword, where the country = `gGreatPowers[region_byte]`'s virtual slot-15 result, gated by `gSimMgr->H_5fb1b0(region_byte)`'s char verdict; a non-port zone = the mean (unsigned div) of the +0xd8 values of `provinces_`' current contents, where reading `provinces_[i]` GROWS the array (realloc min(2(i+1), INT_MAX) entries, fallback (i+1)) and clamps count_ to i+1 — the read itself extends the set when i is past capacity_. Every item CLEARED — no guesses shipped.

Probes: **uocn-r37a** (items 2–5 + 7 + the g15 retyping in one edit): 6 → 33 unmasked equal — the whole loop fell into the target's instruction stream (sub esp,8, induction slots, growth dance, clamp) except the port path's `short s` (16-bit movsx + index re-extension, +3 bytes in two places); **uocn-r37b** (`short s` → `int s`): **289/289, exact outside relocations**.

### `?ITScore` — the decode (target 0x5ad660, 343 B) — semantic audit on paper first

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue: `mov ecx,[gMapMgr]` FIRST, `push ebx`, `mov ebx,[esp+8]` (the tile ARG dword pinned to EBX for the whole function), `push ebp / mov edx,[ecx+0x10] / xor ecx,ecx / movsx eax,bx / push esi / push edi` | 0x5ad660–0x5ad676 | decode — see the negative result below |
| 2 | the terrain tests are MATERIATED CHARs: `cmp BYTE PTR [eax],0x5 / sete cl / test cl,cl / jne` (outer, ret0 falls through) and `xor ecx,ecx / cmp BYTE [eax],0x5 / sete cl / test cl,cl / je →land` (inner, land block AFTER the sea block) — the `(char)(… == 5)` idiom (the CalculateYourGeometry r35 recipe), memory operand, no register load of the byte | 0x5ad67c, 0x5ad700 | **FIXED** (ours: `cmp cl,0x5 / je` and `cmp BYTE [ecx],0x5 / jne` — the load-then-compare / direct-branch forms) |
| 3 | `zb` and `nzb` are SIGNED reads: `movsx ax,BYTE [eax+0x4] / cmp ax,0x16 / jl` — ours had `(short)(unsigned char)` casts → movzx: a real §5 deviation (field4 = −1 read zones_[−23]; the target returns 0) | 0x5ad69a, 0x5ad792 | **FIXED** — `short zb = m->field4;` / `short nzb = nm->field4;` |
| 4 | owner test in the loop: `movsx cx,BYTE [eax+0x18]` — SIGNED SHORT local — then `cmp cx,0x32 / jl; cmp cx,0x38 / jl →PORT; cmp cx,0xe / jne →cold nzb` — the positive form `(o >= 0x32 && o < 0x38) \|\| o == 0x0e` with the port walk taken at the `< 0x38` jump (ours: byte `dl`, complement form, `jle 0x37`) | 0x5ad70c–0x5ad721 | **FIXED** (the r34/r36 recipe; our build now matches register-for-register: `movsx cx` + the same jl/jl/jne chain) |
| 5 | port walk: `call GetFirstPort` (ILT 0x402225 → 0x5af240, 38-B COMDAT) and `call GetNextPort` (ILT 0x40834b → 0x5af300, 35-B COMDAT) BOTH OUT-OF-LINE; found-test order +0x0c, +0x24, +0x4c (16-bit vs the nt register); miss → `xor eax,eax` shared with the cold nzb miss at 0x5ad749 | 0x5ad723–0x5ad74b | **FIXED** (order; ours had 0x4c first) — but the walk itself is W-NP1 (below) |
| 6 | land branch inline after the sea block: `mov ax,WORD [eax+0x16] / cmp ax,0xffff / jne →compute / xor eax,eax / jmp merge` — zero-inline, compute branched (ours emitted the mirror: compute-inline, je→zero) | 0x5ad754–0x5ad773 | **FIXED in shape** (ternary + explicit-else spellings both measured; our VC5 inverts this comparison consistently — residual) |
| 7 | `nz != zone` / `score--` and `p == province` / `+100 (0x64) / −10 (0xa)` — dword compares against the arg homes [esp+0x18]/[esp+0x1c]; score in EBP = 0x1388, scheduled `mov ebp,0x1388` between the zb cmp and its jl | 0x5ad6a3, 0x5ad74b–0x5ad77e | decode (ours matches) |
| 8 | the cold nzb block sits AFTER the final ret (0x5ad792 > 0x5ad791), `jl` reusing the shared `xor eax,eax`; AdjacentTile args pushed as RAW dwords (`push edi` = dir, `push ebx` = tile) — the int→short conversions are free at the push; loop bottom `inc edi / cmp edi,0x6 / jl`; return `pop edi / mov eax,ebp / pop esi / pop ebp / pop ebx / ret` | 0x5ad6d6–0x5ad791 | decode |

Semantics: sea tile (terrain 5, owner −1) matching the zone: −1 per neighbour sea tile whose covering zone (port-zone walk for power/minor-14 owners, zones_[nzb−22] otherwise, 0 when unresolvable) differs from this one; −10 / +100 per land tile whose province (field16 ≠ −1 → gMapMgr+0x18+pid·212) is not / is the argument; start 5000. Every item CLEARED.

Probes: **uocn-r37c** (the full decode: materialised chars, signed reads, positive owner form, found-test order, explicit-else pid, `AdjacentTile(tile, i)` uncast): 7 → 3 (the pid/block reorders landed mid-stream but the prologue regressions ate them); **uocn-r37d** (named `short t`, inner `if (nsea)` flip, ternary pid, explicit-else nz=0): **13/303** — the mid-section (inner sete with xor ecx/sete cl/test/je, owner movsx cx chain, cold nzb block, nz compare, +100/−10 shapes) now matches the target instruction-for-instruction; the residual is items 1 and 5.

**W-NP1 confirmed to extend to ITScore (and to GetFirstPort, not only GetNextPort).** The target calls BOTH helpers out-of-line here; our VC5 expands both inline (the two IsKindOf skip-loops, ≈93 bytes vs the target's 33). The COMDATs exist in our object (`?GetFirstPort@TPortZone@@SAPAV1@XZ` section 191, `?GetNextPort@TPortZone@@QBEPAV1@XZ`) — the inliner simply never leaves a call behind in our TU, while the six exact members (GetZoneAt, GetPortAt, GetLastPort, Free@TOcean, GetPortZone×2) legitimately inline it in BOTH compilers. `#pragma auto_inline(off)` on the definitions would regress all six (forbidden); per-caller control does not exist in VC5 (the ucb r53 proof). ITScore therefore cannot close until this wall falls — the remaining ≈150 differing bytes are the two inline expansions, and ≈140 more are the tile-prologue colors (item 1) and the land-block polarity (item 6) downstream of it.

**Negative result (banked): the named-short-local pin does not work for ARGUMENT-SCALAR params.** `short t = (short)tile;` with `table_[t]` and `AdjacentTile(t, i)` compiles to the IDENTICAL stream as the cast-at-use-site spelling (r37c vs r37d prologues are byte-identical): VC5 forward-substitutes the copy and reloads the raw arg (`mov edx,[esp+0x14] / push edx`) instead of keeping it in a callee-saved register. The target's `mov ebx,[esp+8]` pin (arg materialised into EBX at prologue, `movsx eax,bx` at first use, `push ebx` in the loop) was not reachable by any of the three spellings tried (cast-at-use, uncast, named local). The r34 "named short locals" lever works for MEMBERS (fields) read into locals — not for scalar arguments the compiler can see through.

### Walls

W-NP1 extended (GetFirstPort joins GetNextPort; ITScore joins ExposeTo as a member behind it). The recorded wall set is otherwise unchanged and untouched: table-A pair (`GetRiverExit`/`RiverFlowsThroughForeigner`), UpdateOccupants materialised flag, `??0TZone`, DimAll, GetSafestNearbyZoneFor, HasFreeShipsOfPlayer, NukePort, GetLandPortAt, CanBeTargetOf, AttachNeighbors, bestcenter W1/W2, BuildPort W-BP1..4, ExposeTo W-NP1, ShowFocusIngot W-SF1.

### Next front (final convention, object differing bytes)

`ShowFocusIngot` 199, `EnumerateBeaches` 309, `PickIngotTileRadially` 313, `ExposeNeighborsTo` 377 — `GetStrategicValue` leaves the front (closed); `ITScore` moves behind W-NP1 (≈150 real differing bytes, one mechanism from ~40); `ExposeTo` unchanged behind W-NP1.

### §5 length claims

- `GetStrategicValue`: linked built_stripped **325 = target_stripped 325** — length-exact.
- `ITScore`: linked built_stripped **343 = target_stripped 343** — length-exact but NOT a closure (330 differing; the inline walks happen to land on the same total length).

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `673ec130…`, decls.h `26768e64…`, host.cpp `9e404742…` — unchanged from round 36): `bash build.sh uocn-r37a` / `uocn-r37b`, canonical flags `/O2 /Ob2`. (Probe tags r37a–r37d were compile-only, measured to JSON before the canonical builds overwrote the tag dirs — the round-30/33/34/35/36 tag-reuse precedent; probe evidence preserved at `/tmp/opencode/uocn/r37{a,b,c,d}-a.json`, plus `r36check-a.json` = the round-36 source rebuilt and measured as the pre-round control.)
- build-a/UOcean.obj 74,599 B SHA-256 `d25426b139c03593b60f8e439957d27011e37b43eb50ff07fad83918c2846946`; build-b/UOcean.obj `82ce7d98c4b832e791b8856352473e79d5f127b61a1a243273741e55190c5f58` — a==b: the objects differ at exactly one byte (COFF timestamp, offset 4). build-a/host.exe SHA-256 `34861e491bcb388143588f31ad9f5b799d9e6f042d6a88f1581998d490a994b6`; build-b/host.exe `69364062bdf6a01f4f64e314c9092cb3ba4c8c94fd060d4a2de7dbe920e8c9b5`. Module identity digest unchanged `376d40c1…` on both sides (the g15 retyping changes no member scope).
- Snapshots (all from LIVE src, uniquely named): `snap-37-0-pristine` (hash-verified against round 36's handoff), `snap-37-1-pre-gsv`, `snap-37-2-gsv-v1`, `snap-37-3-gsv-v2`, `snap-37-4-gsv-closed`, `snap-37-5-itscore-v1`, `snap-37-6-itscore-v2`, `snap-37-7-accepted` (live src verified identical). No reverts were needed (every probe moved the two members forward; the r37c→r37d pair was a supersede, not a revert), so no mid-round drift checks.
- Drift: OK at start (pristine source vs canonical, `uocn-drift-r37-start`); **OK twice at end** after the canonical refresh (`uocn-drift-r37-end1`/`end2`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the current tool: object 108/139 exact, 8,961/17,753 equal, 2,710 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact (520 bytes, 3 layout differences); data 95/95 (292 relocation bytes); A==B verified (summaries identical; object rows differ only at the timestamp byte).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,410 → 4,411 — the ITScore rewrite is +1 net line).
- Pinned target verified before use: `Imperialism II.exe` SHA-256 `63346490…40253279` ✓ (GOG install at `/mnt/c/Program Files (x86)/GOG Galaxy/Games/`).

## Round 38: ITScore's region map (the initial z-merge decoded, +15) and EnumerateBeaches decoded in full (+24, the missing port branch shipped) — W-NP1 extends to a third member (2027-01-01, repeat round)

**Moved: `?ITScore@@YAHHPAVTZone@@PAUProvince@@@Z`** (object 13/303 unmasked equal → **28/303**, 10 relocations unchanged).
**Moved, semantic fix: `?EnumerateBeaches@TOcean@@QAEXXZ`** (object 10/319, 3 relocations → **34/295**, 9 relocations — the six new relocations are the inlined walks' fFirst load, 2× IsKindOf thunk calls and the gOceanMgr global).
**TU-state movement (report-only): `?GetRiverExit@TOcean` 21/393 → 13/393 and `?RiverFlowsThroughForeigner@TOcean` 17/436 → 16/436** — both table-A-walled stubs' REAL bytes are byte-identical in the old and new objects (verified by disassembly: `xor ax,ax / ret 8`, `or al,0xff / ret 4`); the deltas are their padded compare windows shifting with the object layout (EnumerateBeaches grew 52 bytes), the r15/r35 side-effect class.
Module **108/139 exact (unchanged — no closure)**; object equal bytes 8,961/17,753 → **8,991/17,729** (+30 net); relocation bytes 2,710 → **2,734** (+24 = EnumerateBeaches' six new relocations). Linked 139/139 compared, 21/139 exact (475 bytes) unchanged; gaps 18/18 exact (336 bytes, 3 layout differences — the linked windows moved with the build, all still exact); data 95/95 (292 relocation bytes) unchanged. The all-139 check (r38_measure against the pre-round canonical) shows **exactly four members changed** — the two moves and the two layout movements; zero exact-member regressions.

### §5 length-truth finding (corrects round 37)

The stored linked row for ITScore (`built_stripped 343 = target_stripped 343`, `symbol: None`) is the **address-window fallback**, not an extent measurement. The honest **object symbol extent is 416 bytes (406 code + 10 COMDAT pad) against the target's 343** — ITScore is 73 bytes longer, not length-exact (the two inlined walk expansions ≈ +60, the rest displacement/pad fallout). Same class as r32's BuildPort finding; r37's "length-exact but NOT a closure" claim for ITScore is corrected to "not length-exact". EnumerateBeaches: object extent **384 (383 code) vs target 331** — 52 longer (the walk inflation), also not length-exact.

### `?ITScore` — the region map (target window 0x5ad660 +0x000..0x157 vs built extent 406)

| region | target | built | bytes | verdict |
|---|---|---|---|---|
| A prologue arg-pin (`mov ebx,[esp+8]`) + the bl terrain scratch + `si`/`di` loop colors + `push ebx` vs `mov edx,[esp+0x14]/push edx` at the AdjacentTile call | 0x000–0x01b | 0x000–0x01c | ~30 | **walled** — the r37 banked negative (VC5 forward-substitutes scalar-argument locals; three spellings measured identical); every color here is downstream of the pin |
| B owner check + the two return blocks | 0x01c–0x03a | 0x01d–0x03b | ~2 | displacement bytes only (downstream of A's +1 shift) |
| C **the initial `z` merge** | 0x03a–0x066 | 0x03b–0x063 | ~12 | **FIXED this round** — target: `jl` lands on a zero block placed AFTER the compute chain, compute `jmp`s over it (the explicit-else shape); ours had `TZone *z = 0;` → a hoisted `xor ecx,ecx` pre-zero + fall-through, with `z` colored into ECX |
| D the 1000-return + loop head | 0x066–0x089 | 0x064–0x08c | ~15 | shapes identical; colors downstream of A (tile reload vs `push ebx`) |
| E in-loop terrain test + owner chain | 0x08e–0x0c2 | 0x090–0x0c8 | ~12 | instructions identical; `je` long-form (`0f 84` vs `74`) because the land block sits beyond rel8 — downstream of H's size |
| H **the port walk (W-NP1)** | 0x0c3–0x0e8 (38 B) | 0x0c9–0x127 (95 B) | ~60 | **walled** — target calls GetFirstPort AND GetNextPort out-of-line; ours expands both IsKindOf skip-loops |
| I walk exit / miss sink | 0x0e9–0x0f3 | 0x0ec–0x127 tail | ~10 | colors downstream of H (target's called walk leaves p in eax; ours esi) |
| J land block + loop bottom + return | 0x0f4–0x131 | 0x158–0x195 | **out-of-window** | polarity inverted (ours `je→zero-below, compute-inline`; target `jne→compute-below, zero-inline`) — the r37 item-6 residual class; the two arrangements are the same size, so fixing it moves **zero in-window bytes while W-NP1 stands**; decoded, NOT shipped |
| K cold nzb block | 0x132–0x155 (after the ret) | 0x128–0x14f (before the land block) | ~15 | shapes match instruction-for-instruction; block placement differs (VC5 cold-block sinking), no source lever identified |

In-window residue after the region-C fix: 275 differing bytes = W-NP1 (H+I) + A-pin colors (A+B+D+E) + placement (K). **Everything fixable is fixed; the member cannot close until W-NP1 and the arg-pin fall.**

### `?EnumerateBeaches` — the decode (target 0x5b1420, 331 B) — semantic audit on paper first

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue `sub esp,0xc / push ebx / push ebp / xor ebx,ebx / push esi / push edi`; NO this-home (the member never uses `this`); two spill homes initialised from the zero register: `[esp+0x10]`=tile, `[esp+0x14]`=stride | 0x5b1420–0x5b1430 | **FIXED** — `zones_` now through the gOceanMgr global (kills the this-home, frame 0x10→0xc); tile lands in EBX exactly as the target's |
| 2 | loop head: gMapMgr reloaded per iteration; stride read from the spill; owner read SIGNED 16-bit through the stride (`movsx ax,byte [ecx+edx+0x18]`); record base materialised once (`add ecx,edx`) for the zb read | 0x5b1431–0x5b1445 | FIXED (named `short o`; VC5 kept our stride form — ours `add eax,esi` + `[eax+0x18]` vs the target's SIB+add split: loop-head colors remain, downstream of the walk) |
| 3 | the predicate: `cmp ax,0x32 / jl L1; cmp ax,0x38 / jl PORT; L1: cmp ax,0xe / jne ZONE` — the positive form `((o >= 0x32 && o < 0x38) \|\| o == 0x0e)` → PORT; else ZONE | 0x5b1445–0x5b1457 | **FIXED (§5 semantics)** — the old body had the complement form and **NO PORT BRANCH AT ALL**: port-owned (0x32..0x37) and minor-14 tiles were skipped entirely, their beaches never enumerated |
| 4 | PORT walk: `call GetFirstPort` (ILT 0x402225) and `call GetNextPort` (ILT 0x40834b) both OUT-OF-LINE; found-tests +0x0c/+0x24/+0x4c 16-bit vs the tile register; miss sink `xor eax,eax` shared; `mov ebp,eax / jmp JOIN` | 0x5b1457–0x5b1481 | FIXED in source shape (the ExposeTo/ITScore walk spelling); **W-NP1 applies** — our VC5 expands both IsKindOf skip-loops (~93 B vs 43) — the wall's third member |
| 5 | ZONE path: `movsx ax,byte [ecx+4]` — SIGNED zb; `cmp ax,0x16 / jl →xor ebp,ebp`; explicit-else merge (zero block after the compute, `jmp` over); `&gOceanMgr->zones_[zb-0x16]` through the GLOBAL (0x75ccac→eax, `[eax+8]`, `lea ebp,[ecx+edx*4]`) — **ours matched this chain instruction-for-instruction after the fix** (the old body: movzx zb from `(short)(unsigned char)`, pre-zero merge, `&zones_[...]` through `this`) | 0x5b1483–0x5b14a7 | **FIXED** (the r34/r37 signed-read class + the ITScore region-C shape + the r34 global-accessor class) |
| 6 | JOIN `test ebp,ebp / je LOOP-BOTTOM`; dir loop: d spilled `[esp+0x18]`, `push eax (d=0) / push ebx (tile) / call AdjacentTile / add esp,8`; `cmp ax,0xffff / je NEXT-D`; `mov edi,[gMapMgr]` reloaded; field16 read 16-bit (`mov ax,word [eax+edx*8+0x16]`) | 0x5b14a9–0x5b14df | CLEARED (ours matched once the surrounding shapes were in) |
| 7 | the pid merge: `jne →compute-below / xor edi,edi / jmp TEST / compute:` — the SAME arrangement as ITScore's land block (compute arm out-of-line, zero arm inline) | 0x5b14db–0x5b14f4 | FIXED in source (p now materialised + `if (!p) continue;` — the old body guarded the whole block on `pid != -1` without materialising p); the ARM ARRANGEMENT still inverts (ours `je→zero-below, compute-inline`) — the r37-banked residual, ±0 bytes |
| 8 | the Find inline: count pre-test `[ebp+0x44]`, walker from `[set+4]`, found → `lea` the slot pointer, **ebx save/restore around the inline** (`mov ebx,[esp+0x10]`) — the tile's spill home exists precisely for this; the materialised found-flag `xor reg,reg / setne regL / test regL,regL / jne` (the r35 recipe); Add = virtual slot 0 | 0x5b14fa–0x5b152b | **FIXED** — the old body tested the Find result directly (`test/jne`, no setne); the new `char have = (char)(...Find(p) != 0);` reproduces the materialisation (flag register al vs the target's dl and the slot pointer edx vs eax: color fallout, ±4 B) |
| 9 | loop bottom: stride += 0x28 through the spill, 16-bit `cmp bx,0x1950`, both homes stored back; epilogue pops edi/esi/ebp/ebx + `add esp,0xc / ret` — **ours byte-identical** (including the dir-loop `jl` rel32 displacement `78 ff ff ff`) | 0x5b153f–0x5b1561 | CLEARED |

Semantics (now faithful): every tile whose owner is a major power (0x32..0x37) or the minor 0x0e adds each neighbour's province to the **covering TPortZone's** province set (port walk: any of +0x0c/+0x24/+0x4c == tile); every other tile adds them to `gOceanMgr->zones_[signed field4 − 0x16]` when field4 ≥ 0x16 (else skip); a neighbour with pid == −1 contributes nothing; duplicates suppressed by the set's Find. Every item CLEARED — no guesses shipped.

Probe uocn-p38a (ITScore region C alone): 13 → 28/303, exactly one member changed. Probe uocn-p38b (+EnumerateBeaches decode): +24 on the member; the only other movers are the two layout-shifted stubs. Both kept — no reverts, so no mid-round drift checks.

### Walls

**W-NP1 extended to EnumerateBeaches (third member: ExposeTo, ITScore, EnumerateBeaches).** The target calls GetFirstPort/GetNextPort out-of-line in all three; our VC5 expands both IsKindOf skip-loops in each; per-caller inlining control does not exist in VC5 (the ucb r53 proof), and the callee-level pragma would regress the six exact members that legitimately inline the walk in both compilers. The r37-banked negative stands for ITScore's arg-pin. The pid/zone arm-arrangement inversion (compute out-of-line vs ours zero-out-of-line) is the r37 item-6 residual class, re-confirmed in a second member — **VC5 consistently schedules the compute arm as fall-through when the zero arm is an explicit else; no spelling tried (ternary, explicit-else, pre-zero) flips it.** The recorded wall set is otherwise unchanged: table-A pair, UpdateOccupants flag, ??0TZone, DimAll, GetSafestNearbyZoneFor, HasFreeShipsOfPlayer, NukePort, GetLandPortAt, CanBeTargetOf, AttachNeighbors, bestcenter W1/W2, BuildPort W-BP1..4, ShowFocusIngot W-SF1.

### Next front (final convention, object differing bytes)

`ShowFocusIngot` 199 (W-SF1), `EnumerateBeaches` 261 (W-NP1 + polarity residual), `ITScore` 275 (W-NP1 + arg-pin), `PickIngotTileRadially` 313, `GetDistanceTo` 342, `OccupyBy` 346 — the first three non-walled members by size are PickIngotTileRadially, GetDistanceTo, OccupyBy.

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `df42996f…`, decls.h `26768e64…`, host.cpp `9e404742…` — unchanged from round 37): `bash build.sh uocn-r38a` / `uocn-r38b`, canonical flags `/O2 /Ob2`. Probe tags uocn-p38a/p38b were compile-only and measured to JSON before the canonical builds (the round-30+ tag-reuse precedent).
- build-a/UOcean.obj 74,771 B SHA-256 `b07135eaf9a37599bbff5a9fe55ba49a5b161987f28e734c4ae0d4b42f463c09`; build-b/UOcean.obj `4b066e13a91c5dafcacd7633816f601a431692c04495457f60e599faff5b0193` — a==b: the objects differ at exactly one byte (COFF timestamp, offset 5), host.exe at one byte (PE timestamp, offset 185), host.obj at one byte. build-a/host.exe SHA-256 `7d3ac1ff54375a658ec772b364b62404e60b14138f53d8f6422c24a042050d81`. Module identity digest unchanged.
- Pinned target verified before use: `Imperialism II.exe` SHA-256 `63346490…` ✓.
- Snapshots (all from LIVE src, uniquely named): `snap-38-0-pristine` (hash-verified against round 37's handoff), `snap-38-1-pre-zmerge`, `snap-38-2-pre-ebeach`, `snap-38-3-accepted` (live src verified identical). No reverts were needed, so no mid-round drift checks.
- Drift: OK at start (pristine source vs canonical, `uocn-drift-r38-start`); **OK twice at end** after the canonical refresh (`uocn-drift-r38-end1`/`end2`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with the current tool (`--pad 16`, hunt_evidence.sh invocation): object 108/139 exact, 8,991/17,729 equal, 2,734 relocation bytes; linked 139/139 compared, 21/139 exact, 475 exact bytes; gaps 18/18 exact (336 bytes, 3 layout differences); data 95/95 (292 relocation bytes); **A==B verified** (zero member-row mismatches; summaries identical).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,411 → 4,427 — the port branch and the two explicit-else merges added net 16 lines).
- §5 length claims: ITScore object extent **406 code (+10 pad) vs target 343 — NOT length-exact** (corrects r37's vacuous linked-row claim); EnumerateBeaches **383 vs 331 — NOT length-exact**; both residuals are the W-NP1 inline expansions.

## Round 39: PickIngotTileRadially decoded in full (+60 equal bytes) — the H_552d30 receiver misattribution corrected, the radial state struct found — three walls recorded (2027-01-01, repeat round)

**Moved, semantic fixes: `?PickIngotTileRadially@TZone@@UBEFXZ`** (object 32/345 unmasked equal, 24 relocation bytes → **92/349, 20** — differing 313 → 257). Module **108/139 exact (unchanged — no closure)**; object equal bytes 8,991/17,729 → **9,050/17,733** (+59 net); relocation bytes 2,734 → **2,730** (−4: the folded pre-loop machine's extra AdjacentRowCol call relocation is gone — the member now makes the target's three calls: the out-of-line stepper + the two AdjacentRowCol walk calls). Linked 139/139 compared, 21/139 exact (475 bytes), gaps 18/18, data 95/95 — all unchanged. The all-139 check ran at every probe against the pre-round canonical: **exactly one member changed in every build** — zero perturbation, including the five other members named in this section. Object total 74,771 → **74,861 B**.

### §5 length truth

`built_stripped` 363 vs `target_stripped` 369 — **NOT length-exact** (6 bytes short: our frame is `sub esp,0x14` vs the target's `sub esp,0x18`; the missing dword is the target's row-check spill slot, W-PI2 below). Linked row: 00403df0, equal 93/369, first_difference 2.

### The decode (target 0x5ad050, 369 B) — semantic audit on paper first, per item

| # | item | verdict |
|---|---|---|
| 1 | prologue: `sub esp,0x18`; pushes ebx/ebp/esi with `mov esi,ecx` (this) first, edi pushed LATE (inside the divide sequence); `mov eax,0x4bda12f7` before the field load; `xor ebx,ebx` = the cached zero register | CLEARED as decoded; the register ROLES are W-PI1 (below) |
| 2 | init: `row = (short)fieldC_ / 108` via magic-imul (SIGNED), `col = (short)fieldC_ % 108` via a real `cdq; idiv`; stores row → depth=0 → dir=5 → step=1 → col LAST; `or ebp,-1` (result = −1) interleaved after the `lea ecx,&st` | CLEARED; the store ORDER is scheduler fallout (W-PI3); the five fields are a CONSECUTIVE FRAME STRUCT (row,col,depth,dir,step at +0/+4/+8/+0xc/+0x10) — the pre-loop call passes `lea ecx,[esp+0x14]` = `&st` |
| 3 | **the pre-loop call is `H_552d30(&st)` — NOT `gMapMgr`**. ILT 0x4067f3 → 0x552d30; the receiver is the local state struct. All SIX target call sites of 0x552d30 (PITR 0x5ad09d, PickAdjacentFreeTile 0x5ad895, PickInvasionIngotTile 0x5adb58/0x5adc12, PickIngotTile@TPortZone 0x5af450/0x5af5d8) pass `lea ecx,[esp+…]` local state. H_552d30's own body (77 B) is the radial stepper: `step++; if (step >= depth) { step = 0; dir++; if (dir >= 6) { depth++; AdjacentRowCol(row,col,4); dir = 0; } } AdjacentRowCol(row,col,dir);` — row/col are the struct's +0/+4 | **FIXED** — the r4 receiver proof ("mov ecx,[gMapMgr]") was a misattribution; new `RadialScanState` class declared (5 ints + the stepper member, host-defined out-of-line), and the first execution's effect is: depth 0→1, dir 5→0, step 1→0, the center tile is NEVER examined (the stepper runs before the first bounds check) |
| 4 | loop shape: entry check `mov edi,[esp+0x1c]; cmp edi,0xf; jge exit` — the depth is checked BEFORE the bounds block and AFTER the pre-loop stepper; bottom `mov edi,[esp+0x28]; cmp edi,0xf; jl body` — the standard VC5 while-rotation; the tail machine sits between | **FIXED** — the old `for(;;) { if (depth > 0xe) return; … }` became `while (st.depth < 0xf)` with the stepper call before the loop |
| 5 | bounds block: `cmp eax,ebx; jl / cmp eax,0x3c; jge / cmp ecx,ebx; jl / cmp ecx,0x6c; jge` — the POSITIVE conjunction `row >= 0 && row < 0x3c && col >= 0 && col < 0x6c`, fail arm out-of-line (`or eax,-1` after the `jmp`), the compare-against-the-zero-REGISTER idiom (not `test`) — reproduced exactly by the struct spelling | **FIXED** — the old negative disjunction `row < 0 \|\| row > 0x3b \|\| …` produced `test eax,eax / cmp eax,0x3b / jg` |
| 6 | result: `lea eax,[ecx+edx*4]` (col+row*108) → `cmp ax,0xffff; mov ebp,eax; je` — the 16-bit test on the compute temp, result colored into ebp | CLEARED (the `cmp ax,0xffff` encoding appears when the value is in AX at the compare; ours `cmp si,-1` is the same test with result in esi — W-PI1 fallout) |
| 7 | zone check: `&gMapMgr->table_[(short)result]` (movsx, stride ×40); `owner == -1` byte-test vs 0xff; **`movsx ax, byte [eax+4]` — field4 read SIGNED**; `cmp ax,0x16; jl` → the zero arm placed AFTER the compute chain with `jmp` over it (explicit else); `&gOceanMgr->zones_[field4−0x16]` through the global (0x75ccac → [eax+8]), ×68 lea chain; `cmp eax,esi; jne` | **FIXED (two)** — the old `(short)(unsigned char)m->field4` was a movzx (WRONG semantics: field4 is signed; the r37/r38 signed-read class, third instance); the old `TZone *zone = 0;` pre-zero became the explicit-else (the r38 ITScore region-C recipe) |
| 8 | row-check: `movsx edx,[esi+0xc]` (fieldC_ RELOADED from this), magic → +1 (`lea edx,[edx+eax+1]`) spilled to `[esp+0x10]` (the frame's 6th dword); THEN `imul ecx` ((short)result live in ecx from the table index — one movsx CSE'd) → `mov eax,[esp+0x10]` reload → `cmp edx,eax; jne exit` — i.e. `result / 108 != (short)fieldC_ / 108 + 1` RETURNS the tile | CLEARED as semantics; the EVALUATION ORDER (target computes the fieldC_ side FIRST, ours the result side) is W-PI2 |
| 9 | tail machine: the target's expansion IS H_552d30's body written out (step from home, `cmp eax,edi` vs the depth register, `cmp eax,6; jl` from `dir >= 6`, the wrap's `push 4` / `inc edi` / depth-store / dir=0-store interleaved with the AdjacentRowCol arg pushes, the join re-reading dir from home, the depth reload after the tail call) | **FIXED in structure** — the r4-era hand-written machine now operates on the struct fields and is spelled `if (st.step >= st.depth)` / `if (st.dir >= 6)` (the `>=` forms give `cmp …,6 / jl`; the old `> 5` gave `cmp eax,5 / jle`) |

### The structure decision (recorded)

The target's pre-loop call is OUT-OF-LINE while the loop tail carries the SAME machine inlined. Probe uocn-r39a proved the obvious spelling cannot reproduce this: with the stepper's body visible in the TU, VC5 INLINED the pre-loop call and **constant-folded the entire first execution** (step=1, depth=0, dir=5 are compile-time constants — the folded expansion even scheduled the wrap's `push 4` into the prologue). The target's bytes therefore prove the original TU did NOT have the body visible at that call site: the faithful spelling is the out-of-line `RadialScanState::H_552d30` (defined in host.cpp) for the pre-loop call, with the loop tail carrying the machine written out — which is what the target's tail expansion is, instruction for instruction. Semantics identical either way; the folded probe was measured (eq 10) and discarded.

### Walls (new)

- **W-PI1 (register-role rotation):** the three loop-live values are rotated: target `this`→esi, `depth`→edi, `result`→ebp; ours `this`→edi, `depth`→ebp, `result`→esi (ebx = the cached zero register in both). Every instruction that touches them differs by its register fields only — the instruction SEQUENCES match. Probed and inert: short-vs-int result (int moved +12 but degraded the zone-check's `cmp byte ptr [eax+0x18],0xff` into a `mov cl / cmp cl,0xff` byte-register form — net equal, shape worse), result declared before/after st, three init-statement orders (r39c was byte-identical to r39b), `for (;…;)` vs `while`, a named `TZone *o = this;` copy (forward-substituted — the r37 banked negative, reconfirmed). The r17 HasFreeShipsOfPlayer rotation class: the allocator's own ordering, no source lever found in 7 probe builds.
- **W-PI2 (row-check evaluation order + the spill slot):** the target evaluates `(short)fieldC_ / 108 + 1` FIRST, spills it across the second magic-imul (the frame's 6th dword), and computes `result / 108` second from the live movsx; ours evaluates the result side first from its register and needs no spill (frame 0x14, built 363 vs 369). BOTH source orders of the `!=` operands produce the same order — the scheduler's, not the source's; the target's `cmp edx,eax` (compare-in-B,A-order) IS reproduced by the short-result spelling's sibling probe but not combined with the eval flip.
- **W-PI3 (init-store scheduling):** our constant stores (`dir=5`, `depth=0`) hoist into the prologue (dir=5 lands before the fieldC_ load); the target keeps them in the init block between the `lea ecx,&st` and the call. Statement-order permutations are canonicalized back (r39c ≡ r39b byte-identical).

The recorded wall set is otherwise unchanged: table-A pair, UpdateOccupants flag, ??0TZone, DimAll, GetSafestNearbyZoneFor, HasFreeShipsOfPlayer, NukePort, GetLandPortAt, CanBeTargetOf, AttachNeighbors, bestcenter W1/W2, BuildPort W-BP1..4, ShowFocusIngot W-SF1, ExposeTo/ITScore/EnumerateBeaches W-NP1 + the arm-arrangement residual.

### Family note (for future rounds, not touched this round)

The r4 misattribution covers the whole radial family: `?PickAdjacentFreeTile`, `?PickInvasionIngotTile` (2 sites) and `?PickIngotTile@TPortZone` (2 sites) still spell `gMapMgr->H_552d30()` where the target passes `lea ecx,[esp+…]` local state — this round's `RadialScanState` spelling (struct + positive-conjunction bounds + explicit-else zone arm + `>=` wrap forms + signed field4) is the proven recipe for them. `GetDistanceTo` was NOT opened: the round scope conditions it on PickIngotTileRadially closing, and it did not (W-PI1..3); its window stands at object 10/352 unmasked equal (first_difference 0), built_stripped 383 vs target_stripped 431 — the next front after the family's three siblings.

### Builds and integrity

- Snapshots (all from LIVE src, uniquely named): `snap-39-0-pristine` (md5-verified against the r38 handoff: UOcean.cpp `df42996f…`, decls.h `26768e64…`, host.cpp `9e404742…`), `snap-39-1-pitr-decoded`, `snap-39-2-planC`, `snap-39-3-accepted` (live src verified identical). No reverts were needed — no mid-round drift checks.
- Probe tags (compile-only, measured to the all-139 table each time): uocn-r39a (folded-inline pre-loop — REJECTED by the structure decision, not a revert), r39b (call + hand-inline tail, +33), r39c (init-order — inert, ≡ r39b), r39d (result-first, +14), r39e (int result, +12 → best base), r39f (order permutations — inert, ≡ r39d), r39g (named this-copy — inert, ≡ r39e), r39-final (r39e spelling with the dead probe residue removed — shipped).
- Canonical pair: `bash build.sh uocn-r39a` / `uocn-r39b`, canonical flags `/O2 /Ob2`. Source hashes before AND after each build: UOcean.cpp `96fb9775…`, decls.h `6ecf81ac…`, host.cpp `2a639fa5…` — unchanged.
- build-a/UOcean.obj 74,861 B SHA-256 `23a648e28de76091348c843477210a418273f12cb30683af5655ddf9c5428c5d`; build-b/UOcean.obj `b6df595ece6481916dac9d5fedda0f040db56aad8cf873d008fd9b0e8bc5cb06` — a==b: the objects differ at exactly one byte (COFF timestamp, offset 5), host.exe at one byte (PE timestamp, offset 185), host.obj at one byte. build-a/host.exe SHA-256 `3a2900bdd7eda6c6317e7325dc1e29e5ff58cee1649d8a5571436c2567ab3723`. Module identity digest refreshed.
- Pinned target verified before the evidence runs: `Imperialism II.exe` SHA-256 `63346490c488d2a4…` ✓.
- Drift: OK at start (`uocn-drift-r39-start`, pristine source vs canonical); **OK twice at end** after the canonical refresh (`uocn-drift-r39-end1`/`end2`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with `--pad 16`: object 108/139 exact, 9,050/17,733 equal, 2,730 relocation bytes; linked 139/139 compared, 21/139 exact (475 bytes); gaps 18/18 exact (336 bytes, 3 layout differences); data 95/95 (292 relocation bytes); **A==B verified** (summaries identical).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,427 → 4,460 — the RadialScanState class, the host stepper definition and the rewritten body added net 33 lines).

## Round 40: GetDistanceTo decoded in full and CLOSED (+342 equal bytes, the distance buffer is a byte table harvested from the zone markers) — PickAdjacentFreeTile decoded in full, four semantic fixes shipped, the −1 carrier walled (2027-01-01, repeat round)

**Closed: `?GetDistanceTo@TZone@@QAEFPAV1@@Z`** (object 10/352 unmasked equal, 80 masked, 20 relocations → **352/352, exact outside relocations**; linked `built_stripped` 383 vs `target_stripped` 431 → **431 vs 431, length-exact**, linked row equal 372/432, first_difference 21 — the standard linked-layout class). Module **109/139 exact (was 108)**; object equal bytes 9,050/17,733 → **9,407/17,733** (+357 net across the round); relocation bytes 2,730 unchanged. Linked 139/139 compared, 21/139 raw-exact (475 bytes), gaps 18/18, data 95/95 — all unchanged. **Moved, not closed: `?PickAdjacentFreeTile@TZone@@UAEFF@Z`** (object 4/352 → **19/358** unmasked equal; linked `built_stripped` 382 → **343** vs target 381; equal 3/382 → 19/382, first_difference 0). The all-139 check ran at every probe against the pre-round canonical: exactly one member changed per probe — zero perturbation, including `LightDistanceRecursive` under its new pragma. Object total 74,861 → **74,973 B**.

### §5 length truth

GetDistanceTo: `built_stripped` 431 vs `target_stripped` 431 — **length-exact** (object true extent 432 both sides). PickAdjacentFreeTile: `built_stripped` 343 vs `target_stripped` 381 — **NOT length-exact**, 38 short (W-PAFT-1 below).

### The GetDistanceTo decode (target 0x5ae700, 431/432 B) — semantic audit on paper first, per item

| # | item | verdict |
|---|---|---|
| 1 | prologue: `push ebx; mov ebx,[esp+8]` (other) → `push ebp; mov ebp,ecx` (this) → `cmp ebx,ebp / jne`; the early exit `xor ax,ax; pop ebp; pop ebx; ret 4` returns BEFORE the `push edi/push esi` pair (those land after the two global loads at 0x5ae714) | CLEARED |
| 2 | alloc guard: `if (!seaDistances \|\| seaCount != seaDistCount) { seaDistCount = seaCount; seaDistances = (char*)new char[seaCount*seaCount]; for (i<count²) buf[i] = (char)0xff; }` — the helper 0x6a73a5 disassembled: malloc + new-handler retry loop = VC5 `operator new`, one stack arg + `add esp,4` — `new char[n]` is the faithful call; the `seaDistances = ...` store lands AFTER the loop-entry test (`jle`), and the fill loop reloads `seaCount` and recomputes `count²` EVERY iteration (the classic VC5 no-CSE across the char store) | CLEARED (spelling already correct) |
| 3 | first read: `d = seaDistances[(int)(other ? other->field18_ : -1) + (int)(this ? field18_ : -1) * seaCount]` — the guards REPEAT at every use (five uses total); a cached `short a/b` local would reload its stack slot without re-testing the pointer — the target re-tests `ebp`/`ebx` at each use, so the ternary is spelled per use. `test/jne → load arm below / or −1 / jmp` = the **negated condition** arrangement (`(!z ? -1 : z->field18_)` — the plain ternary gives the mirror image); `mov si,[ebp+0x18]` + deferred `movsx` = the short temp | **FIXED** — the old cached `short a/b` spelled the guards once and produced the mirrored arm arrangement |
| 4 | `test ecx,ecx / jge <epilogue>` on the movsx'd byte: the d carrier is the INT (movsx'd), not a char in cl — `int d = ...; if (d < 0) { ...; d = ...; } return (short)d;` — both reads converge at one `mov ax,cx` | **FIXED** — the old `char d` kept the value in cl (`test cl,cl`) |
| 5 | reset loop: `for (z = TZone::fFirst; z; z = z->prev_) z->field48_ = 0x29a;` — identical machine already; the reload after it pulls BOTH `seaDistances` and `seaCount` | CLEARED |
| 6 | **the seeding call: `neighbors_.Get(n)->LightDistanceRecursive(1)`** — `mov ecx,[eax]; push 1; call 0x4080fd`, and ILT 0x4080fd → 0x5ae680 = the target's own `?LightDistanceRecursive@TZone@@QAEXF@Z` (which also recurses through the same thunk). The OLD source called `LightDistanceRecursive(1)` on **this** — a NO-OP: `field48_` was just set to 0, so `0 > 1` is false and the flood-fill never ran; the buffer was then harvested at 666's low byte everywhere | **FIXED (semantics)** — the receiver is each neighbor element |
| 7 | the out-of-line call: the target does NOT inline-expand LightDistanceRecursive at this site. Probe uocn-r40a moved the definition AFTER GetDistanceTo in the TU — **VC5 SP3's inliner is order-INSENSITIVE** (still expanded; the r39 "body not visible" lever is a CROSS-TU lever only). The working mechanism: `#pragma auto_inline(off)/(on)` around LightDistanceRecursive's definition — it is called from nowhere else in the module (only its own self-recursion, out-of-line in both), its own body compiles identically (verified: the member's object bytes unchanged), and the call site becomes `push 1; call` | **FIXED (structure)** — the inlined ~40-byte expansion (with its outer volatile re-check loop) replaced by the target's call |
| 8 | guard-body order: `mov word [ebp+0x48],0` FIRST, then `mov esi,[ebp+0x34]` — our build hoisted the count load above the store. A volatile store alone did NOT hold the order (r40c inert); the LDR spelling — **both** `*(volatile short *)&field48_ = 0;` **and** `int n = *(volatile int *)((char *)&neighbors_ + 0xc);` — holds it and emits the same instructions | **FIXED** — the volatile pair, third banked use |
| 9 | fill loop: two guarded loads per store (`z2 ? z2->field18_ : -1` / `this ? field18_ : -1` spelled per use), `(char)z2->field48_` read twice, `seaCount` reloaded as the imul MEMORY OPERAND for store B, `seaDistances` reloaded after store A — all reproduced by the per-use spelling | CLEARED |
| 10 | return: `movsx ecx,byte` → `mov ax,cx` — the SIGNED char sign-extended. The sentinel byte 0x9a (666's low byte) returns **−102**, not 154 | **FIXED (semantics)** — the old `(unsigned char)d` zero-extended |

### The PickAdjacentFreeTile decode (target 0x5ad820, 381/382 B) — decoded in full on paper; the r39 recipe applied

Verdicts: the pre-loop stepper is `st.H_552d30()` with `lea ecx,[esp+0x14]` = `&st` (the r39 receiver proof applied here too — the old source still spelled `gMapMgr->H_552d30()`); init order row(magic, SIGNED) → depth=0 → dir=5 → step=1 → col(real idiv) matches PITR; the bounds block is the positive-conjunction ternary with the fail arm `or ecx,-1` after the `jmp` (reproduced exactly); the zone fetch is `short z = e->field4` **SIGNED** (`movsx ax,byte [edx+4]`) — the old `(short)(unsigned char)` movzx was wrong, fourth instance of the r37/38/39 class; the zone arm is the explicit else (`TZone *zone; if (z >= 0x16) ... else zone = 0;`, compute-arm inline, `xor eax,eax` below); `if (zone == this && e->owner == -1) return` with `cmp eax,ebp / jne` then `cmp byte [edx+0x18],0xff / je`; the tail machine is H_552d30 written out with the `>=` wrap forms, the `push 4` / depth-store / dir=0-store interleaved with the AdjacentRowCol arg pushes, the depth reload after the join call, and the bottom `cmp esi,0x64 / jl`. **Semantic fix: the depth check moved from the loop END to the while ENTRY** — the old `if (depth > 0x63) return -1;` after the walk examined a depth-0x64 tile before exiting; the target's `while (st.depth < 0x64)` exits without examining (second half of the r39 stepper finding). All shipped (r40i).

### Wall (new)

- **W-PAFT-1 (the −1 tail carrier):** the target materializes −1 into EBX BEFORE the owner test (`or ebx,-1` at +9, then `cmp byte ptr [esi+edx*8+0x18],bl` — the REGISTER form, not the immediate), spills it to a 6th frame dword ([esp+0x10], write-once/read-at-loop-exit — the frame is `sub esp,0x18` vs our 0x14), funnels all three returns through ebx (`mov ebx,eax` early, `mov ebx,ecx` found, `mov ebx,[esp+0x10]` exit) with three per-site epilogue blocks, and reads the arg as a dword (`mov eax,[esp+0x1c]`). Every plain-C++ spelling FOLDS to the ax-convergence form (`or ax,0xffff`, shared epilogue, immediate compares, 16-bit arg read): init-only `int result = -1` (r40e/r40g/r40i — the propagator substitutes −1 into every use and eliminates the variable), `(char)result` as the owner-test operand (r40g — folded to the immediate), per-path assignments `result = tile; return result;` (r40h — per-path folded, 350 but the window DROPPED to 8/328 fd 2 — rejected), PITR-style per-iteration assignment (r40f — 346, and **semantically WRONG**: the target's exit reads the stale init slot, never re-stored in-loop, i.e. returns −1, not the last scan value — rejected on §5), and the no-variable literal (r40i ≡ r40e). The wall class is W-PI2 (the r39 spill-slot the source spelling cannot force) at six times the size. `volatile` is provably the wrong shape (its init is a direct slot store; the target's is register-mediated).

### Builds and integrity

- Snapshots (all from LIVE src, uniquely named): `snap-40-0-pristine` (md5-verified against the r39 handoff: UOcean.cpp `96fb9775…`, decls.h `6ecf81ac…`, host.cpp `2a639fa5…`), `snap-40-1-getdist-accepted` (UOcean.cpp `66606d75…`), `snap-40-2-pre-paft`, `snap-40-3-paft-accepted` (UOcean.cpp `df3446b9…`, live src verified identical). One mis-edit during v3 preparation (a deleted `MapEntry *e` line) was caught and fixed in place before any build; no reverts were needed and no mid-round drift checks were required.
- Probe tags (compile-only, all-139 table each time): uocn-r40a (definition moved after — STILL inlined; the order-insensitivity datum), r40b (pragma — the expansion died, 343/352, one swapped pair left), r40c (volatile store alone — inert), r40d (volatile pair — **EXACT 352/352**), r40e (PAFT v1 — 344, 18/328 fd 0), r40f (PITR-style — 346, semantics differ), r40g ((char)result — 344, folded), r40h (path-assignments — 350, 8/328 fd 2), r40i (PAFT v7 no-variable — 344, 18/328 fd 0 — **shipped**).
- Canonical pair: `bash build.sh uocn-r40a` / `uocn-r40b` (final content), canonical flags `/O2 /Ob2`. Source hashes before AND after each build unchanged (UOcean.cpp `df3446b9…`, decls.h `6ecf81ac…`, host.cpp `2a639fa5…`; probe-hash trail in /tmp/opencode/uocn/r40-canon2-hash-*.txt).
- build-a/UOcean.obj 74,973 B SHA-256 `ae4dfea9eb3354671a1612f6709c3ff78e25f5e68f3dd33ab3fd0b737e3f4ef3`; build-b/UOcean.obj `a3fae810aa72402273feeaba26db4d946266bf6027dc64185eb558a6e6ef7fab` — a==b at exactly one byte (COFF timestamp, offset 5), host.exe at one byte (offset 185), host.obj at one byte. build-a/host.exe SHA-256 `7b3b98efd6edfe939fd3fb9c23b533e3af78c4d8f7224537f3164e063ee67f46`.
- Pinned target verified before every evidence run: `Imperialism II.exe` SHA-256 `63346490c488d2a4…` ✓ (four runs).
- Drift: OK at start (`uocn-drift-r40-start`, pristine source vs canonical); **OK four times at end** after the canonical refresh (`uocn-drift-r40-end1`…`end4`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with `--pad 16`: object 109/139 exact, 9,407/17,733 equal, 2,730 relocation bytes; linked 139/139 compared, 21/139 exact (475 bytes); gaps 18/18 exact (336 bytes); data 95/95 (292 relocation bytes); **A==B verified** (summaries identical).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers, 0 sequences found in the reference; source lines 4,460 → 4,472).

### Family note (for future rounds)

The r4 receiver misattribution is now fixed in PickIngotTileRadially (r39) and PickAdjacentFreeTile (this round); `?PickInvasionIngotTile` (2 sites) and `?PickIngotTile@TPortZone` (2 sites) still spell `gMapMgr->H_552d30()` where the target passes `&st` — the recipe is proven and their `best`-style carriers are loop-ASSIGNED (no fold), so W-PAFT-1 should not bite them; they are the natural next front. The `#pragma auto_inline` lever is new and banked: it is the only known way to keep a same-TU helper's call out-of-line when its definition must stay in this module's object, and it is PROVEN inert on the helper's own codegen (LightDistanceRecursive's bytes unchanged through the move and the pragma).

## Round 41: PickInvasionIngotTile and PickIngotTile@TPortZone decoded in full — the infinite-loop and movzx semantics fixed, the materialised-char and conjunction-split levers found — both members move, both stay behind W-NP1 (2027-01-01, repeat round)

**Moved: `?PickInvasionIngotTile@TZone@@UAEFPAUProvince@@@Z`** (object 9/510 unmasked equal, 12 relocations → **17/510, 13**; linked built_stripped 558 = the address-window fallback, object extent **624 vs target_stripped 557** — NOT length-exact, the GetPortAt inline).
**Moved: `?PickIngotTile@TPortZone@@UAEFXZ`** (object 32/481 unmasked equal, 11 relocations → **119/469, 14**; linked built_stripped 525 = the fallback again, object extent **560 vs target_stripped 525** — NOT length-exact; the linked row's `525 = 525` is the F8 pattern through the fallback and must not be cited as length-exactness).
Module **109/139 exact (unchanged — no closure)**; object equal bytes 9,407/17,733 → **9,502/17,721** (+95); relocation bytes 2,730 → **2,742** (+12 = the surviving `H_4d7790` call, the GetFirstPort walk relocations in the two members). Linked 139/139 compared, 21/139 exact (475 bytes) unchanged; gaps 18/18 exact; data 95/95 — all unchanged. The all-139 check ran at every probe against the pre-round canonical: **exactly the two round members changed in every build** — zero regressions, zero other movements. Object total 74,973 → **75,279 B** (build-a/UOcean.obj 75,279 B SHA-256 `5feb9838a4558a48e82c21935c71195906b82412dbf62cb6319f73ac4cc37d13`).

### `?PickInvasionIngotTile@TZone` — the decode (target 0x5ada00, 558 B, frame 0x18) — semantic audit on paper first, per item

Phase 1 (the tile scan) and phase 2 (the radial best-tile loop), all four ILT targets identified: 0x409129 → `?GetPortAt@TPortZone@@SAPAV1@F@Z` (the port walk, ONE out-of-line call), 0x40a308 → `?ITScore@@YAHHPAVTZone@@PAUProvince@@@Z`, 0x403085 → `?AdjacentTile@@YAFFF@Z`, 0x4067f3 → the `RadialScanState` stepper.

| # | item | target | verdict |
|---|---|---|---|
| 1 | phase-1 counter is a SHORT (`xor ebp,ebp`; `movsx eax,bp` index; `inc ebp / cmp bp,0x1950 / jl`) | | **FIXED** — ours was `int i` (do-while, 32-bit) |
| 2 | terrain gate is the MATERIATED CHAR (`xor ecx,ecx / cmp byte [eax],5 / sete cl / test cl,cl / je`) — the r37 ITScore recipe | | **FIXED** — ours: direct compare |
| 3 | owner chain positive-form with a SIGNED short local (`movsx cx,byte [eax+0x18] / cmp cx,0x32 / jl / cmp cx,0x38 / jl PORT / cmp cx,0xe / jne ZONE`) | | **FIXED** — ours: `char t` complement form |
| 4 | the port path is ONE `GetPortAt(t)` CALL (`push ebp / call 0x409129 / add esp,4`), not an inline walk | | **FIXED in source** (`zone = TPortZone::GetPortAt(t);`) — but our VC5 INLINES the whole 105-B walk → **W-NP1 extension** (below) |
| 5 | the zone path reads field4 SIGNED (`movsx ax,byte [eax+4]`, `cmp ax,0x16 / jl → zero-arm-below`, `&gOceanMgr->zones_[zb-0x16]` through the global) — the explicit-else arrangement (r38 ITScore region C) | | **FIXED (§5 semantics)** — the old `(short)(unsigned char)` movzx was WRONG (fifth instance of the r37/38/39/40 class) |
| 6 | the pid path: `mov ax,word [eax+0x16] / cmp ax,0xffff / jne COMPUTE-below / xor eax,eax / jmp / cmp eax,ebx` — pid short, ×53·×4 provinces stride | | **FIXED** — `Province *p; if (pid != -1) ... else p = 0;` |
| 7 | the scan exits share ONE post-loop test: `cmp bp,0x1950 / jl use` with the exhaustion path replacing bp: `mov bp,[this+0xc] / add bp,0x6c` (16-bit) — `short tile = t; if (t >= 0x1950) tile = (short)fieldC_ + 0x6c;` | | **FIXED** — ours: do-while + ternary + goto |
| 8 | **NO result init**: the best-tile carrier is bp (the found tile) from phase 1 — the target never materialises −1 here (contrast W-PAFT-1) | | **FIXED** — ours: `short best = 0; int bestScore = -1` invented state |
| 9 | phase-2 init: ONE movsx of the tile CSE'd across the ITScore arg, the magic row-div and the idiv col (`movsx esi,bp / imul esi / mov eax,esi`), row store FIRST (under the deferred `add esp,0xc` of the cdecl ITScore call), depth=0, dir=5, step=1, col LAST — the r39 recipe | | **FIXED** |
| 10 | **the loop exits**: `mov esi,0xc / cmp eax,esi / jge EXIT` — `while (st.depth < 0xc)`, the exit RETURNS bp | | **FIXED (§5 semantics, the round's biggest)** — the old `for (;;)` NEVER exited phase 2: the reconstructed member was an infinite loop (the bogus `gMapMgr->H_552d30()` receiver walked phantom pad fields, so depth never grew and nothing was examined twice) |
| 11 | bounds: positive conjunction, compute arm `lea ecx,chain`, fail arm `or ecx,-1` (r39 recipe); the in-bounds test 16-bit on the carrier with the MATERIATED char (`mov ecx,1 / jmp / xor ecx,ecx / test cl,cl / je tail`); the tile expression recomputed THREE times (ok-test, ITScore arg as a raw dword, best-tile store) | | **FIXED** — the expression spelled per use |
| 12 | scoring: `ITScore(t3, this, province)` cdecl 3 raw dwords, cleanup paired with the div block; `cmp eax,edi / jle tail` — strictly greater | | CLEARED after the rewrite |
| 13 | the stepper: `lea ecx,[esp+0x14]` = `&st` at BOTH sites | | **FIXED** — the r4 receiver misattribution (`gMapMgr->H_552d30()`) corrected here too (2 sites) |

Every item CLEARED — no guesses shipped. Register roles (target: province arg→ebx, counter→ebp, this→spill-only, best-score→edi; ours: this→ebx, arg→ebp, counter→edi) are the W-PI1 rotation class; the `TZone *self = this;` probe was measured **inert** (17/510 identical — forward-substituted, third confirmation of the r37/r39 banked negative) and reverted.

### `?PickIngotTile@TPortZone` — the decode (target 0x5af400, 525 B, frame 0x1c) — semantic audit on paper first, per item

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue: `push ebx / mov ebx,ecx` (this→EBX immediately), `mov eax,0x4bda12f7` BEFORE the fieldC_ read, the pushes INTERLEAVED with the div sequence, the row store early, the THIS-SPILL (`mov [esp+0x14],ebx`) right after `lea ecx,&st`, depth/dir/step between the idiv and the col store, col LAST | | FIXED (fell out of the PITR-exact init spelling — dropping the `int t` carrier) |
| 2 | **the depth limit is 20** (`cmp [esp+0x20],0x14 / jge EXIT(-1)`), the entry check before the bounds block | | **FIXED (§5 semantics)** — ours was `for(;;)`: the second infinite-loop member |
| 3 | the tile carrier is an INT SLOT: `[esp+0x10]` written in BOTH ternary arms (compute arm dword store; fail arm `mov dword [esp+0x10],-1` + reload into esi for the 16-bit views) — loop-ASSIGNED, so no W-PAFT-1 fold | | decoded; **W-TS1 (new wall, below)** — ours keeps tile in ebp, frame 0x18 vs 0x1c |
| 4 | bounds + in-bounds: positive conjunction; the ok tests are MATERIATED INT FLAGS: `mov eax,1 / jmp / xor eax,eax / test al,al` (big ok, in eax) and `mov ecx,1 / jmp / xor ecx,ecx / test cl,cl` (nt in-bounds, in ecx) — **the IsPatrolledBy `BOOL hit` recipe, and it does NOT survive typed `char`** (see the banked levers) | | **FIXED** — `int ok = ...; if ((char)ok)` (the char-typed spelling folded to direct branches, measured r41d) |
| 5 | the tile→table access keeps the STRIDE in EDI across the whole region (`lea edi,[eax+eax*4] / shl edi,3`), the table base in ecx, the record base materialised once (`add ecx,edi`), NO MapEntry pointer — every field re-derived (`[ecx+edi+0x18]` owner, `[ecx+4]` field4, the owner re-test re-loads gMapMgr and re-derives `[ecx+edi+0x18],0xff`) | | **FIXED** — dropped the cached `MapEntry *m` (the r36 ExposeTo class); our stride/base/re-test chain is now byte-identical |
| 6 | port found-test order +0x0c, +0x24, +0x4c (16-bit vs the tile copy), both walk helpers called OUT-OF-LINE (ILT 0x402225 / 0x40834b) | | **FIXED (order)** — ours had 0x4c first; the walk itself is W-NP1 (ours expands both skip-loops) |
| 7 | the zone path calls `gOceanMgr->Sea(zb)` — the r32-pragma'd MEMBER, raw signed field4 pushed (Sea subtracts 0x16 internally); the zero arm INLINE at the join (`xor ebp,ebp`), the port-miss zero as `xor eax,eax / mov ebp,eax` (the two-step funnel) | | **FIXED (§5 semantics)** — ours had the inline `&zones_[z-0x16]` expansion; now `zone = gOceanMgr->Sea(zb);` |
| 8 | the ensure block: `mov eax,[ebx+0x30]` (capacity) → `lea esi,[ebx+0x28]` (&neighbors_ held in esi) → `push 1 / mov ecx,esi / call H_4d7790` → `[esi+0xc]` count test/store → `[esi+4]` data_ → `cmp ebp,[edx]` (zone LEFT vs data_[0]) | | **FIXED** — member spellings (`neighbors_.capacity_ / .count_ / .data_[0]`) + the `H_4d7790` definition moved OUT of decls.h (below) — the call now SURVIVES (it had been elided in every earlier build, including all canonical ones, because the visible empty template body let VC5 remove it despite the r4 pragma) |
| 9 | the owner re-test comes AFTER the ensure block as a separate `if` (`cmp byte [ecx+edi+0x18],0xff / jne tail`), zone-carrier LEFT in the data_[0] compare | | **FIXED** |
| 10 | the dir loop: `mov bl,1 / xor esi,esi / HEAD: test bl,bl / je EXIT-past-found-test / body / inc esi / cmp esi,6 / jl HEAD` — the ok2 test at the TOP (serving entry AND back edge), the d test at the BOTTOM, and the head-exit jumps PAST the found-test (ok2==0 is known there — constant-forwarding) | | **FIXED** — the conjunction order is INVERTED from source order: `while (d < 6 && ok2)` emits ok2-top/d-bottom; `while (ok2 && d < 6)` emits the mirror (measured r41e vs r41f). The do-while spelling was wrong too (its entry test constant-folded away) |
| 11 | the neighbour tests: nt bounds materialised (inb, ecx); sea test `sete al / test al,al / jne next-d`; field4 BYTE-vs-BYTE (`mov al,[eax+4]` vs `cmp al,byte [ecx+edx*8+4]` with `movsx edx,word [edx+0x4c]` · ×5 stride); `xor bl,bl` (ok2=0) | | **FIXED** — the byte compare and sete forms reproduce; the al/dl register swap is slot-cascade color |
| 12 | the found path returns WITHOUT restoring this (`mov ax,word [esp+0x10]` from the slot); the two −1 exits are `or ax,0xffff` (the r40 PAFT ax-convergence form — here the TARGET uses it, so the plain `return -1;` is the faithful spelling); three return sites | | FIXED (our tail is structurally exact; found-test `test bl,bl / jne ret` with no restore ✓) |

Every item CLEARED — no guesses shipped. The call inventory: target 7 (stepper×2, GetFirstPort, GetNextPort, Sea, H_4d7790, IndiscriminateAdjacentTile) vs candidate 7 (stepper×2, the two inline walks' IsKindOf thunks, Sea, H_4d7790, IndiscriminateAdjacentTile) — same count, different composition, the W-NP1 signature.

### Walls (do not re-attempt without a new mechanism)

- **W-NP1 extended to BOTH round members (fifth member).** PickInvasionIngotTile: the target makes ONE out-of-line `GetPortAt` call; our VC5 expands the whole 105-B walk (+90 bytes, and the expansion also sinks the zone-fetch block and stretches two `jne`s to rel32). PickIngotTile@TPortZone: the target calls GetFirstPort AND GetNextPort; ours expands both. `#pragma auto_inline(off)` on GetPortAt is PROVEN counterproductive — the target expands GetPortAt inline in walled BuildPort (r32 item 6), so the pragma would regress that member; per-caller inlining control does not exist in VC5 (the ucb r53 proof). Both members cannot close while this stands.
- **W-TS1 (new, the W-PI2 spill-slot class): the tile slot.** The target spills the loop-assigned tile carrier to the frame's first dword (frame 0x1c, both ternary arms store it, esi = the 16-bit working copy, the found-return and the AdjacentTile arg read the SLOT) and gives ebp to the zone carrier, esi to `&neighbors_`-then-d. Ours keeps tile in ebp (frame 0x18), zone in esi, the ensure block addressed via ebx — every [esp+4]-shifted displacement plus the carrier colors follow. Probe: hoisting the tile declaration function-live (r41g) was **inert** (119/469 byte-identical), reverted; the allocator's assignment is not source-steerable from any spelling tried.
- The recorded wall set is otherwise unchanged: table-A pair, UpdateOccupants flag, ??0TZone, DimAll, GetSafestNearbyZoneFor, HasFreeShipsOfPlayer, NukePort, GetLandPortAt, CanBeTargetOf, AttachNeighbors, bestcenter W1/W2, BuildPort W-BP1..4, ShowFocusIngot W-SF1, ExposeTo/ITScore/EnumerateBeaches W-NP1, PickIngotTileRadially W-PI1..3, PickAdjacentFreeTile W-PAFT-1, GetDistanceTo closed.

### Banked levers (new this round)

- **The conjunction-split order**: in a rotated `while (a && b)`, VC5 SP3 puts the SECOND conjunct's test at the loop TOP and the first at the back edge. `while (d < 6 && ok2)` reproduces the target's ok2-top/d-bottom arrangement; the source-order spelling emits the mirror. Applies to every split-condition loop.
- **The materialised int flag survives where the char flag folds**: `char ok = (c1 && c2);` fuses to direct branches; `int ok = (c1 && c2); if ((char)ok)` emits the target's `mov eax,1 / jmp / xor eax,eax / test al,al` (the IsPatrolledBy BOOL recipe generalized to && chains). The single-comparison `(char)(x == y)` sete form continues to work as in r35/r37.
- **The H_4d7790 two-TU split**: a template member's empty definition in decls.h is VISIBLE in the TU and VC5 elides calls to it even under `#pragma auto_inline(off)` — the r4 note's claim that the pragma keeps the call was wrong (the call has been missing from every canonical build of TPIT). The definition now lives in host.cpp with explicit instantiations (`template void set<TZone *>::H_4d7790(int); template void set<Province *>::H_4d7790(int);`), and the call survives (`push 1 / mov ecx,&neighbors_ / call`). The r4 RESULT note is corrected by this section.
- The infinite `for(;;)` in both radial family members was a reconstruction bug, not a wall: the target's `while (st.depth < LIMIT)` limits are per member (PITR 0xf, PickInvasion 0xc, TPortZone::PickIngotTile 0x14, PickAdjacentFreeTile 0x64).

### Measured and reverted / probed (equal/first tables kept in the probe JSONs)

| probe | member | before → after | verdict |
|---|---|---|---|
| uocn-r41a (the PIIT decode) | PIIT | 9/510 → 17/510 | **accepted** |
| uocn-r41b (`TZone *self = this;` + self uses) | PIIT | 17/510 → 17/510 | inert — reverted (md5-verified back to the accepted state) |
| uocn-r41c (TPIT first decode draft) | TPIT | 32/481 → 5/477 | superseded (the `int t` carrier + cached `m` + for-loop dir shape were wrong) |
| uocn-r41d (PITR-init, no-m, member spellings, H_4d7790 split) | TPIT | 5/477 → 115/469 | **accepted** |
| uocn-r41e (int flags + while loop) | TPIT | 115/469 → 120/469 | **accepted** (the materialisations landed; the conjunction split still mirrored) |
| uocn-r41f (`d < 6 && ok2` order) | TPIT | 120/469 → 119/469 | **accepted** — the dir-loop arrangement now byte-matches (the −1 is a displacement byte) |
| uocn-r41g (tile declaration hoisted) | TPIT | 119/469 → 119/469 | inert — reverted (md5-verified back to the accepted state) |

### Builds and integrity

- Canonical pair rebuilt from the accepted source (md5 identical before AND after each build: UOcean.cpp `eebbe88b…`, decls.h `2de72f21…`, host.cpp `effec69c…`): `bash build.sh uocn-r41a` / `uocn-r41b`, canonical flags `/O2 /Ob2`. (The probe tags r41a–r41g were compile-only/measure-only states; the canonical builds reused the r41a/r41b tags after the probes — the round-30+ tag-reuse precedent; probe evidence preserved at `/tmp/opencode/uocn/r41*-a.json`.)
- build-a/UOcean.obj 75,279 B SHA-256 `5feb9838a4558a48e82c21935c71195906b82412dbf62cb6319f73ac4cc37d13`; build-b/UOcean.obj `cde3280f7f61ab55fee4b494758c6ab51582ba815e3337d1d346f5de46a3acfa` — a==b: the objects differ at exactly one byte (COFF timestamp, offset 5), host.exe at one byte (PE timestamp, offset 185). build-a/host.exe SHA-256 `9d8cdafec3f7e0ec0487898367ec285b8afaf642d7cd4766fda08f6c40215137`. Module identity digest unchanged `376d40c1…` on both sides. Canonical build-a/build-b dirs refreshed from the tag outputs.
- Pinned target verified before use: `Imperialism II.exe` SHA-256 `63346490c488d2a4…` ✓.
- Snapshots (all from LIVE src, uniquely named): `snap-41-0-pristine` (md5-verified against the r40 handoff: UOcean.cpp `df3446b9…`, decls.h `6ecf81ac…`, host.cpp `2a639fa5…`), `snap-41-1-pre-piit`, `snap-41-2-pre-tpit` (`4bdb7038`), `snap-41-3-accepted` (live src verified identical: `eebbe88b`/`2de72f21`/`effec69c`). Two reverts (the self probe, the hoist probe) were both md5-verified; no half-edited sources at any point.
- Drift: OK at start (`uocn-drift-r41-start`, pristine source vs canonical); **OK twice at end** after the canonical refresh (`uocn-drift-r41-end1`/`end2`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with `--pad 16`: object 109/139 exact, 9,502/17,721 equal, 2,742 relocation bytes; linked 139/139 compared, 21/139 exact (475 bytes); gaps 18/18 exact; data 95/95 (292 relocation bytes); **A==B verified** (summaries identical, zero member-row mismatches). Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm lines, 0 placeholder markers, 0 sequences found in the reference; source lines 4,472 → 4,477).
- Call-target audit (accepted state): PIIT target 6 / candidate 7 (the extra call is the inline GetPortAt walk's internals — the W-NP1 signature); TPIT target 7 / candidate 7, zero findings (same count, different composition — see above).
- §5 length claims: PIIT object extent **624 vs target_stripped 557** — NOT length-exact (the inline walk); TPIT object extent **560 vs 525** — NOT length-exact; the stored linked rows (558, 525) are the address-window fallback and were not cited.
- Round scope: two members decoded, both moved, both confirmed behind W-NP1 (+ the new W-TS1). No closure — the two-member cap stops the round here per the one-round discipline.

## Round 42: the pair's continuation — PIIT's in-bounds flag actually materialised (+2), TPIT's ensure tests decoded to the unsigned `<= 0` form and the d-loop's two-movsx int-carrier shape completed — no closure; the members stand behind W-NP1/W-TS1/W-PI1 (2027-01-01, repeat round)

**Moved: `?PickInvasionIngotTile@TZone@@UAEFPAUProvince@@@Z`** (object 17/510 unmasked equal, 13 relocations → **19/514, 13**; compared grew 4 because one 4-byte relocation moved past the target window — masked 48 → 44).
**Moved (−1, arrangement completed): `?PickIngotTile@TPortZone@@UAEFXZ`** (119/469, 14 relocations → **118/469, 14** — the r41f precedent: the −1 is displacement color from the +3-byte shift that completed the d-loop's instruction-for-instruction arrangement).
Module **109/139 exact (unchanged — no closure)**; object equal bytes 9,502/17,721 → **9,503/17,725** (+1 net); relocation bytes 2,742 → **2,738** (−4, the PIIT mask window). Linked 139/139 compared, 21/139 exact (475 bytes), gaps 18/18 exact (336 bytes, 3 layout differences), data 95/95 (292 relocation bytes) — all unchanged. The all-139 check ran at every probe against the pre-round canonical: **exactly the two round members changed in every build** — zero regressions, zero other movements. Object total 75,279 → **75,295 B**.

### §5 length truth

PIIT: object extent **640 vs `target_stripped` 557** — NOT length-exact (the inline GetPortAt walk, W-NP1; the stored linked row's 558 = 558 is the address-window fallback and was not cited). TPIT: object extent **560 vs 525** — NOT length-exact (the inline GetFirstPort/GetNextPort walks). Linked rows: PIIT equal 20/558, first_difference 3; TPIT equal 119/525, first_difference 2 (linked equal +1 and +0 vs r41).

### The round's decode additions (each on paper first, then probe-proven)

| # | member | item | verdict |
|---|---|---|---|
| 1 | PIIT | the phase-2 in-bounds test is an **INT flag materialisation** (`mov ecx,1 / jmp +2 / xor ecx,ecx / test cl,cl / je 0x5adc0e`) — r41's decode said FIXED but the shipped `char ok` spelling had FOLDED to direct branches (the banked r41e negative); re-spelled `int ok = …; if ((char)ok)` — the block now byte-matches the target's 26 bytes | **FIXED** (r42a) |
| 2 | TPIT | the ensure-block tests are **`<= 0` on the unsigned fields**: the target's `test eax,eax / ja` pair is produced by `neighbors_.capacity_ <= 0` / `neighbors_.count_ <= 0`, not `== 0` (scratch probes probe_uocn_r42b/c: `== 0`, `!u`, `!= 0`, `u > 0`-else all emit `test/jne`; only unsigned `<= 0` emits `test/ja`). Semantics identical for unsigned (`<= 0` ≡ `== 0`) | **FIXED** (r42b) |
| 3 | TPIT | the d-loop tile carrier is an **INT with per-use `(short)` narrowing**: `int nt = IndiscriminateAdjacentTile(...)` produces the call-site `movsx eax,ax` (before `add esp,8` — the r29 caller-side-movsx class), and `(short)nt` at the flag tests AND at the `table_` index produces the stride block's second `movsx eax,ax`. Scratch probe probe_uocn_r42 (three spellings): `short nt` → no movsx anywhere (the old build); `int nt` with plain tests → movsx + 32-bit tests (wrong); `int nt` with `(short)nt` tests → movsx + 16-bit tests — the target's exact shape. Values identical (sign-extension) | **FIXED** (r42b/c) |
| 4 | PIIT | the best-update block: `best = score;` THEN the tile compute is the faithful order — flipping the two statements regressed 19 → 17 (the target's delayed `mov edi,eax` after the tile compute is scheduler color, and the flip perturbed the allocation) | **negative, reverted** (r42d) |

### The region maps (what remains, member by member)

- **PIIT** — everything outside the port arm now decodes instruction-for-instruction modulo the **W-PI1 rotation** (target: province arg→ebx, counter→ebp, this→spill-only (`mov [esp+0x10],ecx`, read at all three uses), best-score→edi; ours: this→ebx-then-reused-for-best, arg→ebp, counter→edi): the phase-1 owner chain, the d-loop (the `cmp ax,0xffff` vs `cmp cx,-1` pid-test encoding is a cascade of the pointer-register color eax-vs-ecx), the exhaustion replace, the phase-2 init, the bounds+compute blocks (byte-identical), the ok flag (now byte-identical), the ITScore block, the best-update, the loop tail, all three returns. The port arm is the **inline GetPortAt walk (W-NP1, FORBIDDEN)**; its +90 bytes also demote the zone arm to the function tail (the target keeps it inline between the branches — the two rel32 `jne`s and the sunken block are W-NP1 fallout, not an independent difference) and account for the extent gap 640 vs 557.
- **TPIT** — the full loop now decodes instruction-for-instruction modulo **W-TS1** (target: tile→the frame slot at E−0x1c with dword stores in both ternary arms and the `mov edx,[esp+0x10]` arg reload / `mov ax,[esp+0x10]` found-return, zone→ebp, `&neighbors_`→esi across the ensure block; ours: tile→ebp, zone→esi-then-d, the ensure block addressed ebx-relative — every `[esp+4]`-shifted displacement plus the carrier colors follow) and the **W-NP1 walks** (extent 560 vs 525). Fixed this round inside that frame: the `ja` mnemonics (2 sites), the call-site movsx, the stride re-movsx.

### Walls (reconfirmed, not re-probed)

W-NP1 (both members' port walks; per-caller inlining control does not exist in VC5, the pragma would regress walled BuildPort), W-TS1 (the tile slot; r41g probe inert — not re-attempted), W-PI1 (the register-role rotation; the r39/r41 probe bank, plus this round's statement-order negative). The recorded wall set is otherwise unchanged.

### Builds and integrity

- Snapshots (all from LIVE src, uniquely named): `snap-42-0-pristine` (md5-verified against the r41 handoff: UOcean.cpp `eebbe88b…`, decls.h `2de72f21…`, host.cpp `effec69c…`), `snap-42-1-pre-piitflag` (`eebbe88b…`), `snap-42-2-pre-tpit` (`ab36b9b0…`), `snap-42-3-pre-probes` (`03096a0d…`). One revert (the r42d statement flip) restored byte-identical content, verified by `diff -r` against `snap-42-3-pre-probes`.
- Probe tags (compile-only, all-139 table each time): uocn-r42a (PIIT int flag — **accepted**, 19/514), uocn-r42b (TPIT `<= 0` + `int nt` — 119/469, neutral shapes), uocn-r42c (+ `(short)nt` index — 118/469, stride movsx restored, **accepted**), uocn-r42d (PIIT statement flip — 17/514, **reverted**). Scratch probes: `probe_uocn_r42.cpp` (the int/(short) movsx three-way), `probe_uocn_r42b/c.cpp` (the `<= 0` → `test/ja` discovery), at `src-d/uocn/probe/`.
- Canonical pair: `bash build.sh uocn-r42a` / `uocn-r42b` (the round-30+ tag-reuse precedent — the probe tag dirs were wiped and rebuilt). Canonical flags `/O2 /Ob2`. Source md5s before AND after each build unchanged: UOcean.cpp `03096a0d…`, decls.h `2de72f21…`, host.cpp `effec69c…`.
- build-a/UOcean.obj 75,295 B SHA-256 `d9f4d2ef94ddb016a38bcbd9963df1ca2a72b8404e89ffffd68a848cc19e48c1`; build-b/UOcean.obj `54680911dc8d1c7e8d4808daf465f542548a389d9995faa0dbc6ae19b7261c6b` — a==b: the objects differ at exactly one byte (COFF timestamp, offset 5), host.exe at one byte (PE timestamp, offset 185), host.obj at one byte. build-a/host.exe SHA-256 `5c16e6b77632fcb81251584b17636b7f0a1910902f5d41af3135857a206bd016`. Module identity digest `376d40c1…` unchanged on both sides. Canonical build-a/build-b dirs refreshed from the tag outputs.
- Pinned target verified before the evidence runs: `Imperialism II.exe` SHA-256 `63346490c488d2a4…` ✓.
- Drift: OK at start (`uocn-drift-r42-start`); **OK twice at end** after the canonical refresh (`uocn-drift-r42-end1`/`end2`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with `--pad 16`: object 109/139 exact, 9,503/17,725 equal, 2,738 relocation bytes; linked 139/139 compared, 21/139 exact (475 bytes); gaps 18/18 exact; data 95/95; **A==B verified** (summaries identical, zero member-row mismatches).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm lines, 0 placeholder markers, 0 sequences found in the reference; source lines 4,477 — unchanged, the edits re-typed existing lines).
- Call-target audit (accepted state): PIIT target 6 / candidate 6, zero findings (composition: two IsKindOf walk thunks vs the target's one out-of-line GetPortAt — the W-NP1 signature); TPIT target 7 / candidate 7, zero findings (IsKindOf×2 vs GetFirstPort+GetNextPort, the rest position-for-position: stepper, Sea, H_4d7790, IndiscriminateAdjacentTile, stepper).
- Round scope: the pair continued, both moved (PIIT +2 equal with the flag genuinely materialised; TPIT −1 with two decode classes completed), no closure — both members remain behind W-NP1 + W-TS1/W-PI1. The two-member cap stops the round here per the one-round discipline.

## Round 43: OccupyBy decoded in full — the province scan and the ForgetForce tail shape shipped (+125 equal bytes), the getter declaration corrected to int across 13 call sites — one new wall: W-OB1, the getter-result home rotation (2027-01-01, repeat round)

**Moved, not closed: `?OccupyBy@TZone@@QAEXF@Z`** (object 13/359 unmasked equal, differing 346, 13 relocations → **138/359**, differing 221, 13 relocations unchanged; linked built_stripped 363 → **407 vs target_stripped 410** — NOT length-exact, 3 short; linked equal 12 → **141**, first_difference +3 → +22, differing 399 → 270). Module **109/139 exact (unchanged — no closure)**; object equal bytes 9,503/17,725 → **9,628/17,725** (+125); compared and relocation bytes unchanged (17,725 / 2,738). Linked 139/139 compared, 21/139 exact (475 bytes), gaps 18/18 exact (336 bytes, 3 layout differences), data 95/95 (292 relocation bytes) — all unchanged. The all-139 check ran at every probe against its predecessor: **exactly one member changed in every build** — zero regressions, zero other movements, including the four exact members whose getter call sites were re-spelled (ForgetForce, CommitForce, ReconsiderFocusIngot, AssembleTaskForce, AssembleUIForce — all byte-identical through the declaration change).

### The decode (target 0x5ace40, 411 B) — semantic audit on paper first, per item

The previous body was **structurally wrong** three ways: the everything-nested-in-one-if shape (the target is FLAT with early jumps to one tail — the r33 CommitForce "flat body" class), the **missing province-presence scan** (target bytes 0x41–0x73 had no counterpart at all), and the r27 tail funnel (the target's tail is the ForgetForce r33 duplicated-block shape, not a guarded shared exit). Region map of the old 346: the whole function from +3 (the push-edi position) — the r27 "wall" (its OWN duplicated ShowFocusIngot(0) tail) is **gone**: the duplicated-tail shape was decodable all along with the r33 recipe that postdates r27.

| # | item | target | verdict |
|---|---|---|---|
| 1 | prologue: `push ebx/ebp/esi; mov esi,ecx; movsx ecx,WORD [esp+0x10]` (arg movsx BEFORE push edi), first guard = the **byte-register form** `mov dl,[esi+0x10]; mov al,1; shl al,cl; push edi; test dl,al; jne TAIL` — the r36 ExposeTo named-`unsigned char` local recipe (`char occ = field10_;`) | 0x00–0x19 | FIXED (was a negated if-wrapper with a 16-bit field load and a 32-bit mask test) |
| 2 | set-bit: `mov edx,1; shl edx,cl; or WORD PTR [esi+0x10],dx` — the full-width mask OR'd directly into the SHORT field (reachable only when no word copy of the field is cached — the byte-local guard leaves none) | 0x1a–0x24 | FIXED (was `or edx,eax` + separate store) |
| 3 | player check: getter; **`mov ebx,eax` (the RAW int copy)**; `mov al,1; movsx ebp,bx; mov ecx,ebp; shl al,cl; test BYTE [esi+0x10],al; jne → have=1` — the guard2 is the memory-operand byte form (`field10_ & (char)(1 << (short)c)`, the Reconsider recipe), the promotion materialized separately | 0x25–0x3f | FIXED (see W-OB1 for the residual home) |
| 4 | **the province-presence scan** (entirely missing from the candidate): `mov edx,[esi+0x44] (count_); xor eax,eax; test edx,edx; jbe → have=0` — the for IS the guard, UNSIGNED (`i < provinces_.count_` → `test/jbe`); the loop body is the inline **`provinces_.Get(i)`** bounds-checked reader (`cmp eax,edi / jae → xor ecx,ecx`; data_ + i*4), `mov ecx,[ecx]; movsx cx,BYTE [ecx]` — province field0 read as a **SIGNED byte** — `cmp cx,bp/bx` (16-bit vs the country) | 0x41–0x68 | **FIXED** — `for (int i = 0; i < provinces_.count_; i++) if ((short)provinces_.Get(i)->field0_ == (short)c) { have = 1; break; }` |
| 5 | the have flag: `mov eax,1` full-width materialization shared by the bit-set path and the loop-found path (`jne`/`je` both → one `mov eax,1`); `xor eax,eax` on the exhausted path; `test al,al / je TAIL` — the int-flag + `(char)`-test recipe (r41) | 0x6a–0x7a | FIXED (was a guarded nested if) |
| 6 | param compare: `cmp bx,WORD PTR [esp+0x14]` — the 16-bit narrowing against the RAW PARAM HOME (read once at the prologue movsx, never register-homed) — with the vptr load `mov edx,[esi]` HOISTED between the cmp and the jne, serving BOTH branches' virtual calls | 0x7b–0x82 | decoded; ours widens (7 B vs 5 B) — **W-OB1 cascade** |
| 7 | block A (c == country): `push 1; call [edx+0x60]` = ShowFocusIngot(1); `inc ebp` (the k accumulator seeded from the promotion copy); counter=5 AT THE ARG HOME `[esp+0x14]` (dead after item 6); loop ×5: `mov eax,ebp; mov ecx,6; cdq; idiv` (SIGNED % 6), byte-form bit test `mov al,[esi+0x10]; mov dl,1; movsx ecx,bx; shl dl,cl; test al,dl`, PickPennantIngotTile via `[eax+0x54]`, `add ebx,7; push ebx; push edi; call H_553dc0` (ILT 0x4010aa), gMapMgr reloaded, `movsx eax,di; lea edx,[eax+eax*4]; mov eax,[ecx+0x10]; mov WORD PTR [eax+edx*8+0x1a],0xffff` — **MapEntry `field1a` (+0x1a), NOT field16 (+0x16)** — a real field-identity fix (the old body marked the wrong entry field); loop bottom `mov eax,[esp+0x14]; inc ebp; dec eax; mov [esp+0x14],eax; jne` | 0x83–0xe7 | **FIXED** (field1a; the counter/bounds/%-6 machinery was already right from r27) |
| 8 | block B (c != country): PickPennantIngotTile via the HOISTED `[edx+0x54]`; `add ebx,7; mov edi,eax` (RAW, no movsx — the tile narrowed at the index); marker; `mov WORD PTR [ecx+eax*8+0x1a],-1` with table_ in ECX and the stride in EAX (block A's names swapped) | 0xe8–0x117 | FIXED (field1a; the rest register-names) |
| 9 | TAIL: fresh getter + the **−1 re-read** (the ForgetForce item-5 idiom, `movsx edi,ax` at BOTH assignments — int c2), byte-form bit test, node scan `H_598960` (`cmp DWORD [eax+0xc],esi` owner==this; `movsx ecx,WORD [eax+0x18]; cmp ecx,edi` country 32-bit; `object_ == 0`), then the **duplicated show blocks** (`mov BYTE [esp+0x14],v / mov eax,[esp+0x14] / push eax / call [edx+0x60]` with per-block pops+`ret 4`, show0 first falling into the epilogue, show1 after) | 0x118–0x19b | **FIXED** — the r33 ForgetForce recipe verbatim (`int c2`, `(char)(1 << (short)c2)`, `char show` + `goto call`); our tail is now byte-for-byte identical |

Semantics: set the zone's occupancy bit for `country` (byte-guarded, word-set); if the player is present — via the occupancy byte OR any province whose first byte (signed) equals the player country — re-pick pennant ingot tiles: when the player IS the occupant, walk five directions from `(c+1+k) % 6` marking picked tiles `owner+7` and setting `table_[tile].field1a = -1`; once only otherwise; then re-show the focus ingot by the node-scan verdict (owner==this && country==player && object free). Every item CLEARED — no guesses shipped.

### The declaration finding: `GetPlayerCountry` returns int

The pivot that unlocked the whole member: the target copies the getter's result **RAW** (`mov ebx,eax`) at the prologue while the tail assigns it **movsx'd** (`movsx edi,ax`). Under a short-declared getter VC5 extends at EVERY assignment (probed: `int c` → `movsx ebp,ax`, 126-equal v1's residue; `short c` → `movsx ebx,ax` + a pad-push frame shift, 126→6 REVERTED). A single int declaration reproduces both sites: the raw copy needs no conversion, and every short-shaped consumption gets an explicit `(short)` cast (scratch-probe validated first, `probe_uocn_r43.cpp`: the compare shape `cmp ax,mem` ✓, the tail idiom `movsx/cmp eax,-1/movsx` ✓, the int-param arg `movsx ecx,ax` ✓, the short-param arg raw `push eax` ✓, the node compare `movsx/movsx/cmp` ✓). All 13 call sites re-spelled — the four exact members' sites each matched its target's shape before the edit (ForgetForce `cmp ax,di` ×1 + movsx ×2; CommitForce same ×3; ReconsiderFocusIngot movsx ×2; AssembleTaskForce movsx ×1; AssembleUIForce `movsx eax,ax` arg ×1 + raw-push ×1) — and the two walled members' targets were read first (HasFreeShipsOfPlayer `movsx esi,ax` → cast; UpdateOccupants: the raw cache keeps NO cast, the three 16-bit/movsx sites take casts). The all-139 check: zero byte change in any of them.

### W-OB1 (new wall — do not re-attempt without a new mechanism)

**The getter-result home rotation.** With the raw copy now reachable, VC5 still homes `c` in **EBP** (`mov ebp,eax`) and MERGES the promotion into the narrowing (`movsx ecx,bp` — 3 bytes shorter than the target's `mov ebx,eax + movsx ebp,bx + mov ecx,ebp`), whereupon `have` lands in EBX (free), the param compare widens to `movsx/cmp` (7 B vs 5 B), block B marks via `add ebp,7/push ebp` (vs `ebx`), the province compare reads `cx,bp` (vs `bx`), and block A's tile assignment defers the extension (`mov edi,eax` vs `movsx edi,ax`). Every remaining content byte is this cascade. Probed and REVERTED (all four cascade the prologue/else-block layout): (a) `short c` declaration — 126→6 (v2); (b) `(short)c == country` param compare — the param forced into a register, prologue re-laid, 126→11 (v3, with the goto-resolved have); (c) the goto-resolved have spelling ALONE — the found-materialization sunk to the function end, 138→40 (v3b); (d) the `(short)c + 1 + k` accumulator spelling (the promotion live across the loop, the r39 W-PI2 shape) — the param read into EBP before the pushes, 138→7 (v5). The r17 HasFreeShipsOfPlayer / r39 W-PI1 rotation class; the home is the allocator's own ordering.

### Round scope

OccupyBy did not close (walled W-OB1), so the one-more-member rule does not trigger. The r38 front list named OccupyBy non-walled — the r27-era wall is confirmed dissolved (the tail region is now byte-identical); the new W-OB1 replaces it. ITScore's non-walled regions were decoded in r38; nothing remains there short of W-NP1.

### Builds and integrity

- Snapshots (all from LIVE src, uniquely named): `snap-43-0-pristine` (md5-verified against the r42 handoff: UOcean.cpp `03096a0d…`, decls.h `2de72f21…`, host.cpp `effec69c…`), `snap-43-1-pre-decode`, `snap-43-2-v1-126eq` (UOcean.cpp `65e9d061…`), `snap-43-3-v1-accepted`, `snap-43-4-v4-surgery` (UOcean.cpp `e0a57304…`, decls.h `af48db9a…`, host.cpp `faa92ff2…`), `snap-43-5-accepted-v4` (live src verified identical). One misnamed snapshot (`snap-43-3-v1-restored`, which captured the v3 probe state because the two regression probes had not yet been reverted) was deleted and replaced after md5 verification; the v4 source lost in a later revert was re-applied edit-for-edit and verified by a byte-identical rebuild (0 members differing from the v4 measurement).
- Probe tags (compile+measure, all-139 table each time): uocn-r43a (v1 decode: 13→126), uocn-r43b (v2 short-c: →6, REVERTED), uocn-r43c (v3 (short)-compare+goto-have: →11, REVERTED), uocn-r43d (v4 surgery: →138, ACCEPTED), uocn-r43e (v5 short-accumulator: →7, REVERTED), uocn-r43f (v4 reproduction: 0 members differ), uocn-r43g (goto-have alone: →40, REVERTED). Every revert md5-verified (`65e9d061…` restored twice, then the surgery re-applied to `e0a57304…`); no half-edited sources at any measurement.
- Canonical pair rebuilt from the accepted source (md5 before AND after each build identical: UOcean.cpp `e0a57304…`, decls.h `af48db9a…`, host.cpp `faa92ff2…`): `bash build.sh uocn-r43a` / `uocn-r43b` (the round-30+ tag-reuse precedent — the probe tag dirs were wiped and rebuilt), canonical flags `/O2 /Ob2`.
- build-a/UOcean.obj 75,343 B SHA-256 `25275787dd5b9b1addc8b5d994707f46522e61a82b2857f32bc532259577735c`; build-b/UOcean.obj `4eb432c3fb5e65c7e16891e257fd1ece3460425b092fb996a860d697f3b3cdc5` — a==b: the objects differ at exactly one byte (COFF timestamp, offset 4), host.exe at one byte (PE timestamp, offset 184). build-a/host.exe SHA-256 `ffb0696c410ac04520c88d55b0040fe9193a784ba1d24dbcf8c24c5f5e3164bd`. Module identity digest unchanged `376d40c1…` on both sides. Canonical build-a/build-b dirs refreshed from the tag outputs.
- Pinned target verified before the evidence runs: `Imperialism II.exe` SHA-256 `63346490c488d2a4…` ✓.
- Drift: OK at start (`uocn-drift-r43-start`, pristine source vs canonical); DRIFT mid (`uocn-drift-r43-mid`, EXPECTED — the accepted v1 delta itself, hash chain verified); **OK twice at end** after the canonical refresh (`uocn-drift-r43-end1`/`end2`, throwaway tags only).
- Canonical evidence regenerated into `.local/evidence/modules/uocn-{a,b}.json` (+public, +reports) with `--pad 16`: object 109/139 exact, **9,628/17,725** equal, 2,738 relocation bytes; linked 139/139 compared, 21/139 exact (475 bytes); gaps 18/18 exact (336 bytes, 3 layout differences); data 95/95 (292 relocation bytes); **A==B verified** (summaries identical, zero member-row mismatches; object rows differ only at the timestamp byte).
- Input audit regenerated (0 byte arrays, 0 hex strings, 0 number arrays, 0 inline asm lines, 0 placeholder markers, 0 sequences found in the reference; source lines 4,477 → 4,492 — the province scan, the flat body and the 12 casts added net 15 lines).
- Call inventory (accepted state): target 11 calls (getter ×3, slot-0x60 ×3, slot-0x54 ×2, H_553dc0 ×2, H_598960 ×1) vs candidate 11, position-for-position ✓ — the r27 call-count alignment is preserved by the duplicated-tail spelling (two SFI call sites, each unconditional in its block, as in the target).
- §5 length claims: OccupyBy object extent **~407 code bytes vs `target_stripped` 410** — NOT length-exact (3 short: the merged promotion −3, the widened param compare +2, the deferred tile extension −1); the linked row's 407 is the honest nm-resolved extent, not the address-window fallback.
- Round scope: one member decoded in full, moved 13 → 138 (+125), one new wall (W-OB1) recorded after four measured-and-reverted probes. The two-member cap does not trigger (no closure); the round stops here per the one-round discipline.


## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added `TEvent`/`TCommand` runtime-class stubs (`DECLARE_DYNCREATE` in `tcommand.h`) and `void TEvent::Process() {}` to `src/host.cpp` (host-link only; `TEvent::classTEvent` base pointer set to 0 matching sibling records). `src/UOcean.cpp` untouched.
- **`_$E` remap:** all 12 `_$E` labels shifted +1 (`_$E157→_$E158`, `_$E160→_$E161`, `_$E163→_$E164`, `_$E168→_$E169`, `_$E171→_$E172`, `_$E174→_$E175`, `_$E177→_$E178`, `_$E180→_$E181`, `_$E183→_$E184`, `_$E186→_$E187`, `_$E189→_$E190`, `_$E192→_$E193`); `members.json` updated.
- Before → after (build-a / build-b identical modulo COFF timestamp): object **109/139**
  exact outside relocations (**9628/17725** B, 21 raw exact, 2738 reloc B),
  linked **21/139** exact (**475** B; **21/139** padded, **688** B),
  gaps **18/18** exact (336 B, 3 layout diffs),
  data **9/16** exact outside relocs (6 raw exact, 95/95 B, 292 reloc B);
  0 object-field diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline. Host-link address jitter shifted ±1 byte coincidences on non-exact linked rows (0 exact-linked or unmasked-data regressions).
- Input audit regenerated (`source_files=4`, `source_lines=4569`, `binary_inputs=1`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=10/11` in reference — only `#include "tcommand.h"` new; `empty_bodies` +2 from `TEvent::Process()`). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated
  (`uocn-{a,b}.json`, `-public.json`, `reports-uocn-{a,b}/`, `input_audit_uocn_{private,public}.json`).
- Canonical digests (`uocn-{a,b}-public.json`): `identity.module` `376d40c1dad858203a658c5d37f3269fd198a96ceed33476249d885c7b811b92` (unchanged);
  `build-a` object `07525c597fe232cf569572d6a1dad3b75b3dad7e632b0d1ed313571d7ad609ac`, exe `72f8f4d7db5f80ab19ce8dfb28087f65e6f1f61e54f3833354064763f54e1854`;
  `build-b` object `280981744d474fb03a57d142d371cec48fbd1b451eeb1765a76d66f7b32bc61f`, exe `8d29657de2192b656de299d9043027346b0755b1c29ce6533bc988649939302b`.
