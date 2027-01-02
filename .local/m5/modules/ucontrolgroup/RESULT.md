# UControlGroup.obj module result (private)

Status: **partial**. The complete module inventory is reconstructed and both builds link: 123 code members (11 compiler file-scope initializers + 112 map-attributed functions, including 11 unlisted 5-byte destructor tail jumps) and all 31 file-backed data rows. **98/123 object members** match the pinned image outside relocation sites (8,781/19,262 unmasked bytes equal; 2,012 relocation bytes; 13 raw exact), and all 31 data rows are accounted for and match outside relocation masks (308/308 unmasked bytes equal; 11 raw exact). 25 code members remain non-exact (mostly the large UI initializer/draw/event methods; see unresolved mismatches below). No code or data member is missing.

No inline assembly, `_emit`, byte arrays or copied reference bytes were used; source is pure C++.

## File inventory

Module tree (`.local/m5/modules/ucontrolgroup/`):

- `src/decls.h` — private declarations reconstructed from map names, mangled signatures, runtime-class records, vtables and target disassembly: game file-scope `GPoint`/`GRect`/`GFlag`/`GPeriod`/`GTicks`/`Tech`/`GTwo` objects, the MFC view/control base declarations and the UControlGroup class hierarchy (`TControlGroup`, `TTransportAutoButton`, `TTransportControlGroup`, `TProductionControlGroup`, `TTrainingControlGroup`, `TArmyControlGroup`, `TControlGroupButton`, `TGPFlagView`, `TTechFlagView`, `TTechControlGroup`), helper interfaces for external managers and drawing helpers
- `src/UControlGroup.cpp` — candidate definitions in target order: 11 leading file-scope initializers, TControlGroup, TTransportAutoButton, TTransportControlGroup, TProductionControlGroup, TTrainingControlGroup, TArmyControlGroup, TControlGroupButton, TGPFlagView, TTechFlagView, TTechControlGroup, free helpers and the 10 `IMPLEMENT_DYNCREATE` class records/vtables/strings
- `src/host.cpp` — host link definitions for external base classes, managers, helpers and class records, plus `main`; no candidate code compared
- `compile.sh`, `build.sh` — isolated `D:\ucgr\` staging (`/mnt/c/Temp/openimp2/src-d/ucgr/`), `D:\ucgr\tmp` temp, tags `ucgr-a` / `ucgr-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard `nafxcw.lib winmm.lib user32.lib` link line
- `members.py`, `members.json` — 154 rows: 11 initializer + 112 named function + 31 data
- `build-a/`, `build-b/` — copied build output directories (`UControlGroup.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs)

Evidence (`.local/evidence/modules/`):

- `ucgr-a.json`, `ucgr-a-public.json`, `ucgr-b.json`, `ucgr-b-public.json`
- `reports-ucgr-a/` (123 linked reports), `reports-ucgr-b/` (123 linked reports)
- `input_audit_ucgr_private.json`, `input_audit_ucgr_public.json`

## Placement and reconstructed source shapes

- Actual code starts at `0x004f4f80` with 11 unlisted file-scope initializers (`13,13,23,23,30,21,21,30,11,21,21` bytes) through `0x004f5145`, followed by the 112 map-attributed functions `0x004f5160..0x004fbf4f`: 101 listed `functions.csv` bodies (excluding the false-positive jump table at `0x004f8264`, size 51) plus 11 unlisted 5-byte destructor tail jumps at `0x4f58d0/6450/69a0/79d0/8f80/9a20/9cc0/9f00/a050/a310/a670`. `units.py UControlGroup.obj` lists 122 map rows (`pubs 86, comdat 36`) = 112 unique addresses after 10 `??_E`/`??_G` alias pairs; with the 11 file-scope initializers the module has 123 code rows. The `units.py` shift `0x5ee0` is a voting artefact (support 46): real map→target shifts drift from `0x5ee0` through `0x5f90` as function sizes differ across the incremental link; order was confirmed from map order, run4 boundaries and the target's class vtables/ILT call graph.
- Class hierarchy and sizes from the target runtime-class records: `TControlGroup : TView` (`0xa4`); `TTransportAutoButton : TColorKeyPicture` (`0x9c`); `TTransportControlGroup : TControlGroup` (`0xb0`); `TProductionControlGroup : TControlGroup` (`0xc8`); `TTrainingControlGroup : TProductionControlGroup` (`0xd0`); `TArmyControlGroup : TControlGroup` (`0xa4`); `TControlGroupButton : TGWorldPartButton` (`0xac`); `TGPFlagView : TView` (`0x7c`); `TTechFlagView : TGPFlagView` (`0x7c`); `TTechControlGroup : TControlGroup` (`0xd0`).
- Data targets: runtime records `0x006fb838..0x006fb927` (10 × 24 B), vtables `0x006fb990..0x006fcce8` (456/468/464/468/468/456/476/420/420/468 B), strings `0x0074a998..0x0074aa82` (11 rows). BSS globals (`gPoint1/2`, `gRect1/2`, `gFlag`, `gPeriod1/2`, `gTicks`, `gTechNone`, `gTwo1/2` and manager pointers) are defined in the candidate but not file-backed rows. Local compiler constants (`0.0f`/`1.0f`/`0.5f`/`109.0f`, switch data) arise naturally from source and are not rows.
- Reconstructed exact shapes include constructors/destructors, class records/vtables, all six `CreateObject` helpers (`TControlGroup`, `TTransportControlGroup`, `TProductionControlGroup`, `TTrainingControlGroup`, `TArmyControlGroup`, `TTechControlGroup`), `TControlGroup` constructor/destructor/create/Initialize/GetOrder/IsGroupAvailable/GetBigPictureMaximum/MakeGroupAvailable/MakeGroupUnavailable/SetOrder/SetCurMaxFraction/DoEvent/DoPostCreate, all three `TTransport*` constructors, TTransportAutoButton DoPostCreate (via external state helper), TTransport GetBigPictureMaximum/CheckMax, TProduction/TTraining DoPostCreate, TProduction ReinitOrder/GetBigPictureMaximum/SetOrder (via warning helper), TTraining CheckMax, TTech GetTechName/CheckMax, TControlGroupButton SetStorage/CheckMax/GetRuntimeClass/ctor/TrackMouse/DoSetCursor/DrawImmediate/DoMouseCommand, TGPFlagView ctor/DoPostCreate/UpdateFlags/Draw, TTechFlagView ctor/GetRuntimeClass, `Tech::operator==`.
- Non-exact members retain reconstructed C++ logic where known (mouse command math, transport/production draw bodies, order/event handlers) or forward to external state helpers where a large body was not yet matched; they are listed below with their object equal-unmasked counts.

## Member table (154 rows: 123 code + 31 data)

| # | name | entry | size | kind | object exact | object unmasked eq/compared | linked address | linked result |
|---|------|-------|------|------|--------------|----------------------------|----------------|---------------|
| 1 | `_$E180` | 004f4f80 | 13 | code | yes | 5/5 | 00406540 | differs |
| 2 | `_$E183` | 004f4fa0 | 13 | code | yes | 5/5 | 00406560 | differs |
| 3 | `_$E186` | 004f4fc0 | 23 | code | yes | 7/7 | 00406580 | differs |
| 4 | `_$E189` | 004f4ff0 | 23 | code | yes | 7/7 | 004065b0 | differs |
| 5 | `_$E192` | 004f5020 | 30 | code | yes | 26/26 | 004065e0 | differs |
| 6 | `_$E195` | 004f5050 | 21 | code | yes | 13/13 | 00406610 | differs |
| 7 | `_$E198` | 004f5080 | 21 | code | yes | 13/13 | 00406640 | differs |
| 8 | `_$E201` | 004f50b0 | 30 | code | yes | 10/10 | 00406670 | differs |
| 9 | `_$E204` | 004f50e0 | 11 | code | yes | 7/7 | 004066a0 | differs |
| 10 | `_$E207` | 004f5100 | 21 | code | yes | 13/13 | 004066c0 | differs |
| 11 | `_$E210` | 004f5130 | 21 | code | yes | 13/13 | 004066f0 | differs |
| 12 | `?SetAutoButtonState@@YAXDPAVTView@@D@Z` | 004f5160 | 623 | code | no | 59/579 | 00406720 | differs |
| 13 | `?SetAutoButtonDisabled@@YAXPAVTView@@D@Z` | 004f5470 | 448 | code | no | 43/404 | 00406810 | differs |
| 14 | `?CreateObject@TControlGroup@@SGPAVCObject@@XZ` | 004f56a0 | 187 | code | yes | 155/155 | 00406920 | differs |
| 15 | `?GetOrder@TControlGroup@@UAEFXZ` | 004f5790 | 5 | code | yes | 5/5 | 00402fc0 | exact |
| 16 | `?IsGroupAvailable@TControlGroup@@UAEDXZ` | 004f57b0 | 11 | code | yes | 11/11 | 00402fe0 | exact |
| 17 | `?GetBigPictureMaximum@TControlGroup@@UAEFXZ` | 004f57d0 | 5 | code | yes | 5/5 | 00403000 | exact |
| 18 | `?GetRuntimeClass@TControlGroup@@UBEPAUCRuntimeClass@@XZ` | 004f57f0 | 6 | code | yes | 2/2 | 00406a30 | differs |
| 19 | `??0TControlGroup@@QAE@XZ` | 004f5810 | 103 | code | yes | 95/95 | 00402e80 | differs |
| 20 | `??_GTControlGroup@@UAEPAXI@Z` | 004f58a0 | 30 | code | yes | 22/22 | 00402f50 | differs |
| 21 | `??1TControlGroup@@UAE@XZ` | 004f58d0 | 5 | code | yes | 1/1 | 00402f80 | differs |
| 22 | `?DoEvent@TControlGroup@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 004f58f0 | 75 | code | yes | 71/71 | 00403480 | differs |
| 23 | `?DoPostCreate@TControlGroup@@UAEXPAVTDocument@@@Z` | 004f5960 | 609 | code | yes | 593/593 | 004034f0 | differs |
| 24 | `?Initialize@TControlGroup@@UAEXH@Z` | 004f5c70 | 13 | code | yes | 13/13 | 00402fa0 | exact |
| 25 | `?MakeGroupAvailable@TControlGroup@@UAEXXZ` | 004f5c90 | 141 | code | yes | 121/121 | 00403020 | differs |
| 26 | `?MakeGroupUnavailable@TControlGroup@@UAEXXZ` | 004f5d50 | 108 | code | yes | 108/108 | 004030e0 | exact |
| 27 | `?IncrementOrder@TControlGroup@@UAEXF@Z` | 004f5de0 | 143 | code | yes | 127/127 | 00403170 | differs |
| 28 | `?SetOrder@TControlGroup@@UAEXFD@Z` | 004f5ea0 | 154 | code | yes | 154/154 | 00403230 | exact |
| 29 | `?SetCurMaxFraction@TControlGroup@@UAEXXZ` | 004f5f70 | 289 | code | yes | 209/209 | 00403300 | differs |
| 30 | `?DoMouseCommand@TControlGroup@@UAEXAAVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 004f60f0 | 468 | code | no | 83/444 | 00403800 | differs |
| 31 | `?CreateObject@TTransportAutoButton@@SGPAVCObject@@XZ` | 004f6350 | 83 | code | yes | 55/55 | 00406a50 | differs |
| 32 | `?GetRuntimeClass@TTransportAutoButton@@UBEPAUCRuntimeClass@@XZ` | 004f63d0 | 6 | code | yes | 2/2 | 00406ad0 | differs |
| 33 | `??0TTransportAutoButton@@QAE@XZ` | 004f63f0 | 18 | code | yes | 10/10 | 00403a50 | differs |
| 34 | `??_GTTransportAutoButton@@UAEPAXI@Z` | 004f6420 | 30 | code | yes | 22/22 | 00403a80 | differs |
| 35 | `??1TTransportAutoButton@@UAE@XZ` | 004f6450 | 5 | code | yes | 1/1 | 00403ab0 | differs |
| 36 | `?DoPostCreate@TTransportAutoButton@@UAEXPAVTDocument@@@Z` | 004f6470 | 78 | code | yes | 62/62 | 00403ad0 | differs |
| 37 | `?DoEvent@TTransportAutoButton@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 004f64e0 | 510 | code | no | 53/498 | 00403b40 | differs |
| 38 | `?CreateObject@TTransportControlGroup@@SGPAVCObject@@XZ` | 004f6760 | 226 | code | yes | 194/194 | 00406af0 | differs |
| 39 | `?GetRuntimeClass@TTransportControlGroup@@UBEPAUCRuntimeClass@@XZ` | 004f6890 | 6 | code | yes | 2/2 | 00406c20 | differs |
| 40 | `??0TTransportControlGroup@@QAE@XZ` | 004f68b0 | 138 | code | yes | 130/130 | 00403b70 | differs |
| 41 | `??_GTTransportControlGroup@@UAEPAXI@Z` | 004f6970 | 30 | code | yes | 22/22 | 00403c30 | differs |
| 42 | `??1TTransportControlGroup@@UAE@XZ` | 004f69a0 | 5 | code | yes | 1/1 | 00403c60 | differs |
| 43 | `?DoPostCreate@TTransportControlGroup@@UAEXPAVTDocument@@@Z` | 004f69c0 | 97 | code | yes | 77/77 | 00403c80 | differs |
| 44 | `?Initialize@TTransportControlGroup@@UAEXH@Z` | 004f6a50 | 1527 | code | no | 140/1491 | 00403d10 | differs |
| 45 | `?SetOrder@TTransportControlGroup@@UAEXFD@Z` | 004f71d0 | 284 | code | no | 117/216 | 00403dd0 | differs |
| 46 | `?GetBigPictureMaximum@TTransportControlGroup@@UAEFXZ` | 004f7340 | 42 | code | yes | 34/34 | 00403f30 | differs |
| 47 | `?CheckMax@TTransportControlGroup@@UAEXXZ` | 004f7380 | 61 | code | yes | 61/61 | 00403f70 | exact |
| 48 | `?IncrementOrder@TTransportControlGroup@@UAEXF@Z` | 004f73d0 | 143 | code | yes | 127/127 | 00403fc0 | differs |
| 49 | `?Draw@TTransportControlGroup@@UAEXABVVRect@@@Z` | 004f7490 | 379 | code | no | 55/339 | 00404170 | differs |
| 50 | `?DrawSegment@TTransportControlGroup@@UAEFPAUCGrafPort@@FF@Z` | 004f7670 | 180 | code | no | 31/152 | 00404080 | differs |
| 51 | `?CreateObject@TProductionControlGroup@@SGPAVCObject@@XZ` | 004f7760 | 251 | code | yes | 219/219 | 00406c40 | differs |
| 52 | `?GetRuntimeClass@TProductionControlGroup@@UBEPAUCRuntimeClass@@XZ` | 004f78a0 | 6 | code | yes | 2/2 | 00406d80 | differs |
| 53 | `??0TProductionControlGroup@@QAE@XZ` | 004f78c0 | 163 | code | yes | 155/155 | 00404350 | differs |
| 54 | `??_GTProductionControlGroup@@UAEPAXI@Z` | 004f79a0 | 30 | code | yes | 22/22 | 00404430 | differs |
| 55 | `??1TProductionControlGroup@@UAE@XZ` | 004f79d0 | 5 | code | yes | 1/1 | 00404460 | differs |
| 56 | `?DoPostCreate@TProductionControlGroup@@UAEXPAVTDocument@@@Z` | 004f79f0 | 149 | code | yes | 129/129 | 004044f0 | differs |
| 57 | `?Initialize@TProductionControlGroup@@UAEXHPAVTCity@@@Z` | 004f7ac0 | 1956 | code | no | 210/1908 | 004045c0 | differs |
| 58 | `?CheckForOrderWarning@TProductionControlGroup@@IAEDFD@Z` | 004f8490 | 532 | code | no | 52/500 | 004046d0 | differs |
| 59 | `?SetOrder@TProductionControlGroup@@UAEXFD@Z` | 004f8740 | 121 | code | yes | 97/97 | 00404760 | differs |
| 60 | `?ReinitOrder@TProductionControlGroup@@UAEXXZ` | 004f87e0 | 39 | code | yes | 35/35 | 00404800 | differs |
| 61 | `?GetBigPictureMaximum@TProductionControlGroup@@UAEFXZ` | 004f8820 | 117 | code | yes | 105/105 | 00404840 | differs |
| 62 | `?CheckMax@TProductionControlGroup@@UAEXXZ` | 004f88c0 | 189 | code | no | 109/181 | 004048e0 | differs |
| 63 | `?Draw@TProductionControlGroup@@UAEXABVVRect@@@Z` | 004f89b0 | 574 | code | no | 64/570 | 004049d0 | differs |
| 64 | `?DoEvent@TProductionControlGroup@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 004f8c80 | 75 | code | yes | 71/71 | 00404480 | differs |
| 65 | `?CreateObject@TTrainingControlGroup@@SGPAVCObject@@XZ` | 004f8cf0 | 263 | code | yes | 231/231 | 00406da0 | differs |
| 66 | `?GetRuntimeClass@TTrainingControlGroup@@UBEPAUCRuntimeClass@@XZ` | 004f8e50 | 6 | code | yes | 2/2 | 00406f00 | differs |
| 67 | `??0TTrainingControlGroup@@QAE@XZ` | 004f8e70 | 175 | code | yes | 167/167 | 004049f0 | differs |
| 68 | `??_GTTrainingControlGroup@@UAEPAXI@Z` | 004f8f50 | 30 | code | yes | 22/22 | 00404ad0 | differs |
| 69 | `??1TTrainingControlGroup@@UAE@XZ` | 004f8f80 | 5 | code | yes | 1/1 | 00404b00 | differs |
| 70 | `?DoPostCreate@TTrainingControlGroup@@UAEXPAVTDocument@@@Z` | 004f8fa0 | 170 | code | yes | 150/150 | 00404b20 | differs |
| 71 | `?Initialize@TTrainingControlGroup@@UAEXHPAVTCity@@@Z` | 004f9080 | 1272 | code | no | 147/1224 | 00404c00 | differs |
| 72 | `?CheckMax@TTrainingControlGroup@@UAEXXZ` | 004f96c0 | 81 | code | no | 58/73 | 00404cf0 | differs |
| 73 | `?Draw@TTrainingControlGroup@@UAEXABVVRect@@@Z` | 004f9740 | 196 | code | no | 39/168 | 00404d70 | differs |
| 74 | `?CreateObject@TArmyControlGroup@@SGPAVCObject@@XZ` | 004f9850 | 187 | code | yes | 155/155 | 00406f20 | differs |
| 75 | `?GetRuntimeClass@TArmyControlGroup@@UBEPAUCRuntimeClass@@XZ` | 004f9940 | 6 | code | yes | 2/2 | 00407010 | differs |
| 76 | `??0TArmyControlGroup@@QAE@XZ` | 004f9960 | 103 | code | yes | 95/95 | 00404e80 | differs |
| 77 | `??_GTArmyControlGroup@@UAEPAXI@Z` | 004f99f0 | 30 | code | yes | 22/22 | 00404f10 | differs |
| 78 | `??1TArmyControlGroup@@UAE@XZ` | 004f9a20 | 5 | code | yes | 1/1 | 00404f40 | differs |
| 79 | `?IncrementOrder@TArmyControlGroup@@UAEXF@Z` | 004f9a40 | 186 | code | yes | 158/158 | 00404f60 | differs |
| 80 | `?CreateObject@TControlGroupButton@@SGPAVCObject@@XZ` | 004f9b30 | 130 | code | yes | 98/98 | 00407030 | differs |
| 81 | `?SetStorage@TControlGroupButton@@UAEXW4eArtStorage@@@Z` | 004f9bf0 | 13 | code | yes | 13/13 | 00405220 | exact |
| 82 | `?CheckMax@TControlGroupButton@@UAEXXZ` | 004f9c10 | 1 | code | yes | 1/1 | 004052d0 | exact |
| 83 | `?GetRuntimeClass@TControlGroupButton@@UBEPAUCRuntimeClass@@XZ` | 004f9c30 | 6 | code | yes | 2/2 | 004070f0 | differs |
| 84 | `??0TControlGroupButton@@QAE@XZ` | 004f9c50 | 39 | code | yes | 31/31 | 00405050 | differs |
| 85 | `??_GTControlGroupButton@@UAEPAXI@Z` | 004f9c90 | 30 | code | yes | 22/22 | 00405090 | differs |
| 86 | `??1TControlGroupButton@@UAE@XZ` | 004f9cc0 | 5 | code | yes | 1/1 | 004050c0 | differs |
| 87 | `?TrackMouse@TControlGroupButton@@UAEXW4TrackPhase@@AAVSimpleVPoint@@11D@Z` | 004f9ce0 | 125 | code | yes | 113/113 | 004052f0 | differs |
| 88 | `?DoSetCursor@TControlGroupButton@@UAEXABVSimpleVPoint@@PAPAURegion@@@Z` | 004f9d80 | 60 | code | yes | 44/44 | 00405110 | differs |
| 89 | `?HiliteState@TControlGroupButton@@UAEXDD@Z` | 004f9dd0 | 99 | code | no | 22/99 | 00405160 | differs |
| 90 | `?ViewEnable@TControlGroupButton@@UAEXDD@Z` | 004f9e60 | 115 | code | no | 23/111 | 00405240 | differs |
| 91 | `?DrawImmediate@TControlGroupButton@@UAEXXZ` | 004f9f00 | 5 | code | yes | 1/1 | 00405200 | differs |
| 92 | `?DoMouseCommand@TControlGroupButton@@UAEXAAVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 004f9f20 | 28 | code | yes | 24/24 | 004050e0 | differs |
| 93 | `?CreateObject@TGPFlagView@@SGPAVCObject@@XZ` | 004f9f50 | 94 | code | yes | 66/66 | 00407110 | differs |
| 94 | `?GetRuntimeClass@TGPFlagView@@UBEPAUCRuntimeClass@@XZ` | 004f9fd0 | 6 | code | yes | 2/2 | 00407190 | differs |
| 95 | `??0TGPFlagView@@QAE@XZ` | 004f9ff0 | 32 | code | yes | 24/24 | 00405390 | differs |
| 96 | `??_GTGPFlagView@@UAEPAXI@Z` | 004fa020 | 30 | code | yes | 22/22 | 004053c0 | differs |
| 97 | `??1TGPFlagView@@UAE@XZ` | 004fa050 | 5 | code | yes | 1/1 | 004053f0 | differs |
| 98 | `?DoPostCreate@TGPFlagView@@UAEXPAVTDocument@@@Z` | 004fa070 | 45 | code | yes | 41/41 | 00405410 | differs |
| 99 | `?UpdateFlags@TGPFlagView@@QAEXF@Z` | 004fa0b0 | 57 | code | yes | 57/57 | 00405450 | exact |
| 100 | `?Draw@TGPFlagView@@UAEXABVVRect@@@Z` | 004fa100 | 205 | code | yes | 181/181 | 004054a0 | differs |
| 101 | `?CreateObject@TTechFlagView@@SGPAVCObject@@XZ` | 004fa210 | 94 | code | yes | 66/66 | 004071b0 | differs |
| 102 | `?GetRuntimeClass@TTechFlagView@@UBEPAUCRuntimeClass@@XZ` | 004fa290 | 6 | code | yes | 2/2 | 00407230 | differs |
| 103 | `??0TTechFlagView@@QAE@XZ` | 004fa2b0 | 32 | code | yes | 24/24 | 004055b0 | differs |
| 104 | `??_GTTechFlagView@@UAEPAXI@Z` | 004fa2e0 | 30 | code | yes | 22/22 | 004055e0 | differs |
| 105 | `??1TTechFlagView@@UAE@XZ` | 004fa310 | 5 | code | yes | 1/1 | 00405610 | differs |
| 106 | `?UpdateFlags@TTechFlagView@@QAEXQAD0@Z` | 004fa330 | 76 | code | no | 35/76 | 00405630 | differs |
| 107 | `?CreateObject@TTechControlGroup@@SGPAVCObject@@XZ` | 004fa3a0 | 285 | code | yes | 249/249 | 00407250 | differs |
| 108 | `?GetRuntimeClass@TTechControlGroup@@UBEPAUCRuntimeClass@@XZ` | 004fa510 | 6 | code | yes | 2/2 | 004073c0 | differs |
| 109 | `??0TTechControlGroup@@QAE@XZ` | 004fa530 | 198 | code | yes | 186/186 | 004056a0 | differs |
| 110 | `??_GTTechControlGroup@@UAEPAXI@Z` | 004fa640 | 30 | code | yes | 22/22 | 004057b0 | differs |
| 111 | `??1TTechControlGroup@@UAE@XZ` | 004fa670 | 5 | code | yes | 1/1 | 004057e0 | differs |
| 112 | `?DoPostCreate@TTechControlGroup@@UAEXPAVTDocument@@@Z` | 004fa690 | 621 | code | no | 127/581 | 004059e0 | differs |
| 113 | `?Initialize@TTechControlGroup@@UAEXABVTech@@ABH@Z` | 004fa9a0 | 801 | code | no | 114/753 | 00405d30 | differs |
| 114 | `??8Tech@@QBEDV0@@Z` | 004fada0 | 16 | code | yes | 16/16 | 00406900 | exact |
| 115 | `?Draw@TTechControlGroup@@UAEXABVVRect@@@Z` | 004fadc0 | 3 | code | yes | 3/3 | 004062e0 | exact |
| 116 | `?CheckMax@TTechControlGroup@@UAEXXZ` | 004fade0 | 90 | code | yes | 90/90 | 00405f10 | exact |
| 117 | `?UpdateTechInfo@TTechControlGroup@@UAEXABVTech@@ABH@Z` | 004fae60 | 1530 | code | no | 144/1490 | 00405e50 | differs |
| 118 | `?CancelProject@TTechControlGroup@@QAEXXZ` | 004fb5e0 | 473 | code | no | 276/349 | 00406300 | differs |
| 119 | `?DoEvent@TTechControlGroup@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 004fb840 | 410 | code | no | 156/358 | 00405800 | differs |
| 120 | `?SetOrder@TTechControlGroup@@UAEXFD@Z` | 004fba50 | 602 | code | yes | 482/482 | 00405f90 | differs |
| 121 | `?GetBigPictureMaximum@TTechControlGroup@@UAEFXZ` | 004fbd50 | 60 | code | no | 38/48 | 00406290 | differs |
| 122 | `?UpdateGPFlags@TTechControlGroup@@SAXABVTech@@PAVTTechFlagView@@@Z` | 004fbda0 | 303 | code | no | 187/251 | 004065a0 | differs |
| 123 | `?GetTechName@TTechControlGroup@@QAEXAAVCStr255@@@Z` | 004fbf20 | 48 | code | yes | 36/36 | 00406560 | differs |
| 124 | `?classTControlGroup@TControlGroup@@2UCRuntimeClass@@B` | 006fb838 | 24 | data | — | — | 00448000 | exact outside relocations |
| 125 | `?classTTransportAutoButton@TTransportAutoButton@@2UCRuntimeClass@@B` | 006fb850 | 24 | data | — | — | 00448018 | exact outside relocations |
| 126 | `?classTTransportControlGroup@TTransportControlGroup@@2UCRuntimeClass@@B` | 006fb868 | 24 | data | — | — | 00448030 | exact outside relocations |
| 127 | `?classTProductionControlGroup@TProductionControlGroup@@2UCRuntimeClass@@B` | 006fb880 | 24 | data | — | — | 00448048 | exact outside relocations |
| 128 | `?classTTrainingControlGroup@TTrainingControlGroup@@2UCRuntimeClass@@B` | 006fb898 | 24 | data | — | — | 00448060 | exact outside relocations |
| 129 | `?classTArmyControlGroup@TArmyControlGroup@@2UCRuntimeClass@@B` | 006fb8b0 | 24 | data | — | — | 00448078 | exact outside relocations |
| 130 | `?classTControlGroupButton@TControlGroupButton@@2UCRuntimeClass@@B` | 006fb8c8 | 24 | data | — | — | 00448090 | exact outside relocations |
| 131 | `?classTGPFlagView@TGPFlagView@@2UCRuntimeClass@@B` | 006fb8e0 | 24 | data | — | — | 004480a8 | exact outside relocations |
| 132 | `?classTTechFlagView@TTechFlagView@@2UCRuntimeClass@@B` | 006fb8f8 | 24 | data | — | — | 004480c0 | exact outside relocations |
| 133 | `?classTTechControlGroup@TTechControlGroup@@2UCRuntimeClass@@B` | 006fb910 | 24 | data | — | — | 004480d8 | exact outside relocations |
| 134 | `??_7TControlGroup@@6B@` | 006fb990 | 456 | data | — | — | 00448150 | all bytes relocation-masked |
| 135 | `??_7TTransportAutoButton@@6B@` | 006fbbb8 | 468 | data | — | — | 00448378 | all bytes relocation-masked |
| 136 | `??_7TTransportControlGroup@@6B@` | 006fbdf0 | 464 | data | — | — | 004485b0 | all bytes relocation-masked |
| 137 | `??_7TProductionControlGroup@@6B@` | 006fc020 | 468 | data | — | — | 004487e0 | all bytes relocation-masked |
| 138 | `??_7TTrainingControlGroup@@6B@` | 006fc258 | 468 | data | — | — | 00448a18 | all bytes relocation-masked |
| 139 | `??_7TArmyControlGroup@@6B@` | 006fc490 | 456 | data | — | — | 00448c50 | all bytes relocation-masked |
| 140 | `??_7TControlGroupButton@@6B@` | 006fc6b8 | 476 | data | — | — | 00448e78 | all bytes relocation-masked |
| 141 | `??_7TGPFlagView@@6B@` | 006fc8f8 | 420 | data | — | — | 004490b8 | all bytes relocation-masked |
| 142 | `??_7TTechFlagView@@6B@` | 006fcaf0 | 420 | data | — | — | 004492b0 | all bytes relocation-masked |
| 143 | `??_7TTechControlGroup@@6B@` | 006fcce8 | 468 | data | — | — | 004494a8 | all bytes relocation-masked |
| 144 | `??_C@_0BC@IOED@TTechControlGroup?$AA@` | 0074a998 | 18 | data | — | — | 00456fe0 | raw exact |
| 145 | `??_C@_0O@DNMC@TTechFlagView?$AA@` | 0074a9b0 | 14 | data | — | — | 00456ff8 | raw exact |
| 146 | `??_C@_0M@INHN@TGPFlagView?$AA@` | 0074a9c0 | 12 | data | — | — | 00457008 | raw exact |
| 147 | `??_C@_0BE@EFOJ@TControlGroupButton?$AA@` | 0074a9d0 | 20 | data | — | — | 00457018 | raw exact |
| 148 | `??_C@_0BC@NHBK@TArmyControlGroup?$AA@` | 0074a9e8 | 18 | data | — | — | 00457030 | raw exact |
| 149 | `??_C@_0BG@LDMP@TTrainingControlGroup?$AA@` | 0074aa00 | 22 | data | — | — | 00457048 | raw exact |
| 150 | `??_C@_0BI@IHIP@TProductionControlGroup?$AA@` | 0074aa1c | 24 | data | — | — | 00457064 | raw exact |
| 151 | `??_C@_0BH@DHMA@TTransportControlGroup?$AA@` | 0074aa38 | 23 | data | — | — | 00457080 | raw exact |
| 152 | `??_C@_0BF@MLBA@TTransportAutoButton?$AA@` | 0074aa54 | 21 | data | — | — | 0045709c | raw exact |
| 153 | `??_C@_0O@MACB@TControlGroup?$AA@` | 0074aa70 | 14 | data | — | — | 004570b8 | raw exact |
| 154 | `??_C@_01FDLN@?1?$AA@` | 0074aa80 | 2 | data | — | — | 004570c8 | raw exact |

## Evidence summaries (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest (both builds): `7d62fcfb59e7e312698d421597395f679e0488bfd6d2184e6306a676428e4d08`
- Object (code): 123 functions, compared 123/123, missing 0, exact outside relocations 98, raw exact 13, bytes compared 19262, equal 8781, relocation bytes 2012.
- Linked (code): compared 123/123, missing 0, exact 13, exact bytes 537, exact with padding 13 (624 padded bytes).
- Gaps: compared 6, exact 6, exact bytes 144, layout differences 7.
- Data: 31 objects, missing 0, bytes compared 308, equal 308, raw exact 11, exact outside relocations 21, relocation bytes 4684.

## Two-build comparison

- `build-a/UControlGroup.obj`: 92,106 bytes, SHA-256 `ce13132d59dde2b04e4e0552be110e81792f46fb3dfe01b313440f0b27fdee6e`
- `build-b/UControlGroup.obj`: 92,106 bytes, SHA-256 `9288591f137a3ecb3e2e87d36986c74164ebe9b39d42f8c127b5de95dbb42348`
- `build-a/host.obj`: 196,708 bytes, SHA-256 `32f00ab89dbcdf29a630a7645c539655b8a90399e4e2050968e2010202e61ff1`
- `build-b/host.obj`: 196,708 bytes, SHA-256 `ed22ec33661f4a46a2ef16b991bd05c09634a0019f9bbaf8c0491d377cc77c0a`
- `build-a/host.exe`: 408,064 bytes, SHA-256 `10ada337cc19b93fc7073621405e8d693fb2ce9d88a285274f5a0c5169a73844`
- `build-b/host.exe`: 408,064 bytes, SHA-256 `827d06f6031163c2ace53c32939be269262759f459205ce8e76e91c63e78796c`
- `build-a/host.map`: 364,526 bytes, SHA-256 `910e3f0c831498bb7cda5735f2d7d245393661823b40e7230a0b84d421e65c29`
- `build-b/host.map`: 364,526 bytes, SHA-256 `e322d71bdf4636b4dcc7b9dff1cadef41e7f875e941d9f2ef63970e1b0d19ad1`

`cmp` shows the builds differ only at the COFF timestamp bytes in `UControlGroup.obj`/`host.obj`, the PE timestamp byte in `host.exe`, and the timestamp line in `host.map`; `host.ilk` also differs in timestamp/incremental fields. Evidence member rows and all counts are identical between the two builds; only the identity digests of the object and image differ (they cover the timestamped files). Both object and linked comparisons above are from the copied builds.

## Input audit

`input_audit_ucgr_public.json`: 3 source files, 4996 lines, 2 binary inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in reference, 10 placeholder marker lines; 342 empty bodies, 110 constant-returning bodies, 16 string literals (16 found in reference). The two `--input` scripts (`compile.sh`, `build.sh`) are hashed as binary inputs for provenance. The target binary was used read-only as the comparison oracle only.

## Unresolved mismatches (25 code members)

| target | size | object unmasked eq/compared | reloc B | member |
|--------|------|----------------------------|---------|--------|
| 004f5160 | 623 | 59/579 | 44 | `?SetAutoButtonState@@YAXDPAVTView@@D@Z` |
| 004f5470 | 448 | 43/404 | 44 | `?SetAutoButtonDisabled@@YAXPAVTView@@D@Z` |
| 004f60f0 | 468 | 83/444 | 24 | `?DoMouseCommand@TControlGroup@@UAEXAAVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` |
| 004f64e0 | 510 | 53/498 | 12 | `?DoEvent@TTransportAutoButton@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` |
| 004f6a50 | 1527 | 140/1491 | 36 | `?Initialize@TTransportControlGroup@@UAEXH@Z` |
| 004f71d0 | 284 | 117/216 | 68 | `?SetOrder@TTransportControlGroup@@UAEXFD@Z` |
| 004f7490 | 379 | 55/339 | 40 | `?Draw@TTransportControlGroup@@UAEXABVVRect@@@Z` |
| 004f7670 | 180 | 31/152 | 28 | `?DrawSegment@TTransportControlGroup@@UAEFPAUCGrafPort@@FF@Z` |
| 004f7ac0 | 1956 | 210/1908 | 48 | `?Initialize@TProductionControlGroup@@UAEXHPAVTCity@@@Z` |
| 004f8490 | 532 | 52/500 | 32 | `?CheckForOrderWarning@TProductionControlGroup@@IAEDFD@Z` |
| 004f88c0 | 189 | 109/181 | 8 | `?CheckMax@TProductionControlGroup@@UAEXXZ` |
| 004f89b0 | 574 | 64/570 | 4 | `?Draw@TProductionControlGroup@@UAEXABVVRect@@@Z` |
| 004f9080 | 1272 | 147/1224 | 48 | `?Initialize@TTrainingControlGroup@@UAEXHPAVTCity@@@Z` |
| 004f96c0 | 81 | 58/73 | 8 | `?CheckMax@TTrainingControlGroup@@UAEXXZ` |
| 004f9740 | 196 | 39/168 | 28 | `?Draw@TTrainingControlGroup@@UAEXABVVRect@@@Z` |
| 004f9dd0 | 99 | 22/99 | 0 | `?HiliteState@TControlGroupButton@@UAEXDD@Z` |
| 004f9e60 | 115 | 23/111 | 4 | `?ViewEnable@TControlGroupButton@@UAEXDD@Z` |
| 004fa330 | 76 | 35/76 | 0 | `?UpdateFlags@TTechFlagView@@QAEXQAD0@Z` |
| 004fa690 | 621 | 127/581 | 40 | `?DoPostCreate@TTechControlGroup@@UAEXPAVTDocument@@@Z` |
| 004fa9a0 | 801 | 114/753 | 48 | `?Initialize@TTechControlGroup@@UAEXABVTech@@ABH@Z` |
| 004fae60 | 1530 | 144/1490 | 40 | `?UpdateTechInfo@TTechControlGroup@@UAEXABVTech@@ABH@Z` |
| 004fb5e0 | 473 | 276/349 | 124 | `?CancelProject@TTechControlGroup@@QAEXXZ` |
| 004fb840 | 410 | 156/358 | 52 | `?DoEvent@TTechControlGroup@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` |
| 004fbd50 | 60 | 38/48 | 12 | `?GetBigPictureMaximum@TTechControlGroup@@UAEFXZ` |
| 004fbda0 | 303 | 187/251 | 52 | `?UpdateGPFlags@TTechControlGroup@@SAXABVTech@@PAVTTechFlagView@@@Z` |

The remaining non-exact functions are the large UI methods whose bodies were not fully reproduced (notably `SetAutoButtonState`/`SetAutoButtonDisabled`, `TTransportAutoButton::DoEvent`, `TTransportControlGroup::Initialize`/`Draw`/`SetOrder`/`DrawSegment`, `TProductionControlGroup::Initialize`/`CheckMax`/`Draw`/`CheckForOrderWarning`, `TTrainingControlGroup::Initialize`/`Draw`, `TControlGroupButton::HiliteState`/`ViewEnable`, and the `TTechControlGroup` block `DoEvent`/`Initialize`/`UpdateTechInfo`/`CancelProject`/`GetBigPictureMaximum`/`UpdateGPFlags`), plus small register-allocation differences in `TControlGroup::DoMouseCommand` and in `TTechFlagView::UpdateFlags`. `SetOrder@TTechControlGroup` closed in round 12; `DoPostCreate@TTechControlGroup` was reconstructed in round 14 (127/581 so far). The module is kept out of the integrated ledger as a private partial; linked exact credit from the current build is 13 functions / 537 bytes plus 87 padding bytes and 144 exact gap bytes; data contributes 11 raw-exact rows (all 31 objects equal outside relocations).

## Round 2 (UpdateGPFlags reconstruction, partial)

`UpdateGPFlags@TTechControlGroup` (static, `SAXABVTech@@PAVTTechFlagView@@`) was reconstructed from the target disassembly this round; the body is structurally complete and the object member moved from 15/303 (a bare `ret` stub) to 27/255. What was decoded and added:

- Tail: `view->Show(1, flag != 0)` (vtable slot 42, 0xa8) and `view->ViewEnable(0, flag != 0)` (slot 43, 0xac) run unconditionally; `ForceRedraw` (slot 58, 0xe8) only when the flag byte is set. The `Show` call comes AFTER `ViewEnable` in the target.
- Guard: `if (tech != gTech75b23c)` resolves to an out-of-line `Tech::operator!=(int)` (external 004c21e0: `mov ecx,[ecx]; mov edx,[esp+4]; cmp; setne; ret 4`), with `extern int gTech75b23c` (global at 0x75b23c — the same object's pointer is used as a this-pointer in `CancelProject`).
- Body: `country = gSimMgr->GetPlayerCountry()`; `flag = gUnk7606f8->M63(tech, buffer1)` (external 0063c490 — thiscall with a by-value `Tech` (the by-value pass emits the out-of-line `Tech::Tech(const Tech&)` call, external 004d0db0, into the outgoing arg slot) and a pointer to a 6-byte local buffer that the callee zero-fills; the pushed slots are shared between the copy call and the M63 call); a 6-iteration loop `buffer2[i] = gSimMgr->ReallyInTheGame(i) && gGreatPowers[i] && gGreatPowers[country]->S50(i)` (005fb1b0 / 0050faf0); `buffer2[country] = 0; buffer1[country] = 0;`; then an inlined `view->UpdateFlags(buffer1, buffer2)` (`flags_[i] = buffer1[i] ? 0x16 : 0; if (buffer2[i] && buffer1[i]) flags_[i] = 0x17;`) plus `ForceRedraw`.

Remaining gaps in this member (27/255): the target allocates `country` to EBP (read as `movsx eax,bp`) while the build uses EBX plus an extra `push ebx` (+4 to every stack offset); the target's loop test is replaced by the gGreatPowers walk (`mov edi,0x7606a0` / `cmp edi,0x7606b8`) with buffer2 indexed by the raw counter, while the build keeps a `cmp si,6` test and walks buffer2 in a register; and the inlined UpdateFlags colors differ (target: known byte in CL, flag value in EDX stored twice). `int i` for the counter made it worse (9/251); `short i` is kept. The five other TTech stubs lost a few incidental matched bytes (DoPostCreate 71→70, Initialize 73→68, UpdateTechInfo 145→127, CancelProject 34→26, SetOrder@TTech 46→42, net −24 with UpdateGPFlags +12) because the Tech copy constructor is now out-of-line (matching the target, whose copy ctor 004d0db0 is external to this module); those bytes return when those bodies are reconstructed.

## Round 3 (UpdateGPFlags nearly closed; DoEvent@TTechControlGroup body reconstructed)

`UpdateGPFlags` moved from 27/255 to **187/251**. Three levers: (1) the loop rewritten as a `long`-typed address walk — `long p = (long)gGreatPowers; while (p < (long)(gGreatPowers + 6)) { ...; p += 4; ++i; }` — which reproduces the target's absolute-pointer loop (`mov edi,imm32-reloc` start, `add edi,4` / `inc esi` / `cmp edi,reloc(base+24)` / **signed `jl`**); a `TGreatPowerStub **` walk normalized to base-relative offsets with an unsigned `jb` and did not match; (2) `int i` (32-bit) for the counter so the buffer2 store uses raw ESI before the increments, exactly in the target's order; (3) `country` now colors to EBP as in the target (`movsx eax,bp`) — the walk rewrite freed the allocation. `TechId` (a 4-byte wrapper with an out-of-line converting ctor, external 004d0db0) replaced the direct by-value `Tech` pass for `M63` — the implicit conversion `M63(tech, buffer1)` constructs the temp IN the outgoing argument slot exactly like the target; an explicit `TechId(tech)` temp was built elsewhere and copied instead (46/251 at that point). The tail was corrected to `ViewEnable(0, flag != 0)` BEFORE `Show(1, flag != 0)` and the explicit `ForceRedraw()` was removed (the inlined `UpdateFlags` body already ends with it). Remaining 64 differing bytes are register colors in the inlined UpdateFlags (target: known byte in CL, flag value in EDX; build: known in DL, flag in ECX) and the tail view register (target ESI vs build EDI).

`DoEvent@TTechControlGroup` was reconstructed from the branch tree to a full four-path body (27/362; previously a bare stub): `code == 0xa` → tag 0x636e636c → `techScreen_->id88_` word switch (0x90a → `CancelProject()`, 0x908 → the recompute block: `M190(&gTech75b23c, &buf)` → `M638()` deref into a local `Tech` → `M120(local) * 100` threshold with a zero override → `GetAvailableCost(0x1c)` on `gGreatPowers[gCurPlayer]->city_` → `flag = cost > threshold` → virtual `UpdateTechInfo(local, flag)`), then the common `GetWindow()->FindSubView('main')->UpdateScrollDisplay()`; tag 0x696e666f → `DisplayTechInfo(tech_)` (note `add esi,0xa4` — the `tech_` member address); `code == 0x64` → IncrementOrder(1)/IncrementOrder(-1) on 'more'/'less' with a bare return when neither matches; otherwise the `TEventHandler::DoEvent` forward. `fieldac_` was re-typed as `TTechScreenObj *techScreen_` (word id at +0x88 compared against 0x90a/0x908) — the ctor store is unchanged byte-wise. Remaining gap: the target reuses the incoming argument slots for the three locals (code/sender/event slots become flag/local/buf; the `event` slot read in the forward path is safe because the paths are mutually exclusive) and colors the view pointer in ESI, while the build allocates a fresh slot for `buf` (one extra `push ecx`) and colors the view in EDI — ±4 offsets throughout.

## Round 4 (color experiments; no net byte move — best state kept)

Two experiment tracks ran this round; both hit the same wall — VC5's callee-saved/scratch coloring for values live across virtual calls — and the consistent best state was kept (7,799 equal bytes, unchanged counts):

- `UpdateFlags@TTechFlagView` inline coloring (agenda 1): naming the `known[i]` read as an explicit byte local (`char kb = k[i]; v = kb ? 0x16 : 0; ... if (g[i] && kb)`) regressed the standalone UpdateFlags 32→20/76 while leaving the inline in `UpdateGPFlags` untouched (187/251) — reverted. The target's inline colors (known→CL fed from the consumed view ECX, flag value in EDX; build: known→DL, flag in ECX) and the tail view register (target ESI vs build EDI) are allocator choices that did not respond to the named-local lever this round.
- `DoEvent@TTechControlGroup` arg-slot reuse (agenda 2): changing `M190`'s buffer parameter to `int *` (removing the cast), declaring `buf` at branch scope, and passing `(int *)&event` directly (the zeroed "buffer" is the dead event argument slot in the target) all produced identical or lower counts (27/362 vs 27; one variant 15/362 — reverted). The build still reserves one fresh slot for `buf` (`push ecx`) where the target folds it into the incoming event slot, and colors the view pointer EDI vs the target's ESI.

`SetOrder@TTechControlGroup` and `CancelProject` (agenda 3) were skeleton-mapped: SetOrder carries full scoped-object EH bookkeeping (`push -1`/handler chain, a `mov [esp+0x34],esp` descriptor-chain store, an out-of-line 4-byte constructor call 0x6a73f2 for a `Tech` local — Tech's default ctor is external to this module — plus the now-familiar 004d0db0 copy into an outgoing slot, 0063c190/00636ee0 chain, `GetBigPictureMaximum`, `ViewEnable` pair); CancelProject carries a CStr255 local with class-record pushes (0x75940c) and a float compare against a data constant. Both need the UTechViews-style EH-frame snapping session to reconstruct safely; timebox did not allow it this round.

## Round 5 (CancelProject reconstructed — EH frame reproduced; net byte metric −10)

`CancelProject@TTechControlGroup` was reconstructed from the full target map (26/473 stub → **31/369** with the complete scoped-object machinery): the `push -1`/handler/fs:[0] EH prologue now byte-matches the target's (same shape as the already-exact `SetCurMaxFraction`, proving the CStr255-based EH reproduction in-module). The body: the `gTech75b23c` value captured to a local, three zeroed locals, the chained extern calls `M63190()` → `M637c30(fielda8_, &v0c, &v10, &f)` filling a float local, the float gate `if (f < gFloat6fb830) { UpdateTechInfo(gTech75b23c, 0); return; }`, then three `CStr255 s("")` locals (out-of-line `CStr255(const char*)` ctor with the external empty-string argument 0x75940c), three `gSimMgr->GetString(0xdae/0xdf8, …)` fills, and `if (gViewMgr->ModalMessage(s3, 0, 0, 0) != 0) UpdateTechInfo(gTech75b23c, 0);`. New externs: `TUnk63c190::M637c30(short, long*, long*, float*)`, `TUnk7606f8::M63190()`, `extern float gFloat6fb830`, `TViewMgr::ModalMessage(CStr255, int, int, int)`.

The member count for CancelProject improved (26→31) and its EH frame is real, but the total equal-byte metric moved 7,799→7,789 (−10): DoEvent@TTech re-encoded its 0x908 branch (`jne` short form now matching the target's encoding) while 4 extra relocations shifted the mask, netting its count 27→7 with the bytes structurally closer; SetOrder@TTech gained +5 incidental. Recording both honestly: the reconstruction direction is forward, the byte metric is −10.

`SetOrder@TTechControlGroup` was mapped through 0x4fbb68 (scoped `CStr255 text;` — the no-arg ctor 0x6a73f2 — order guard, `order_` store, `TechId` copy into an outgoing slot, 0063c190/00636ee0 chain, `GetBigPictureMaximum` ViewEnable pair, `gSimMgr` slot-29 call with `fieldaa_ * order`, sibling `UpdateTechInfo` via `fieldc0_`, a second CStr255 and the 00638890 chain); its tail (~290 bytes) remains unmapped and the timebox closed before reconstruction.

## Round 6 (CancelProject local graph fixed — 70/365; net +24 bytes)

`CancelProject` moved 31/369 → **70/365**. The fix: `M637c30`'s second argument is `&mgr` (the captured `gTech75b23c` value) — with the manager's address taken, its store survives dead-store elimination and the local graph aligns with the target's (`mgr` at sub+0x18 stored first from the hoisted global load, then the two zeroed longs, the float filled through its own pointer). `ModalMessage`'s real signature was decoded from its mangled name: `QAEHVCStr255@@000` = FOUR by-value `CStr255` parameters (the `0`s are type-reference codes, not ints) — the caller is `gViewMgr->ModalMessage(s1, s2, s3, "")` whose four by-value passes are the four copy/`CStr255("")` constructions the target shows, in right-to-left order, with the EH state transitions between them. `M190`'s buffer stayed `char *` with the cast (the `int *` form re-triggers an entry reserve in `DoEvent`).

Remaining CancelProject deltas (70/365, frame 0x1c vs 0x28): the zero register colors EBX in the build vs EDI in the target (with the push lists ebx,esi vs esi,edi), and the frame is 12 bytes short — the target's sub[0x18..0x27] slots (four more 4-byte locals around the 0063c190 call) are not yet declared.

`SetOrder@TTechControlGroup` fully mapped (both halves) but reconstruction deferred: two caller-shape contradictions need the callees' real signatures — `gSimMgr` slot 29 is called with two args at one site and one arg at another (overloads cannot share a vtable slot), and the sibling call `fieldc0_->slot113(local, 1)` pushes the literal `1` for a parameter the module's own `UpdateTechInfo` mangles as `const int &` (a reference) — so `fieldc0_`'s real class declares slot 113 with `int` by value, i.e. it is NOT `TTechControlGroup`; its stand-in would need 113 leading virtuals. Both recorded in the round notes.

DoEvent stayed 7/358 and UpdateGPFlags stayed 187/251 (no neighborhood effect this round).

## Round 7 (CancelProject float gate + four by-value ModalMessage args — 250/349; net +193 bytes)

`CancelProject` moved 70/365 → **250/349**. Two decode fixes: (1) the float gate is `if (f >= gFloat6fb830) { … } else { UpdateTechInfo(gTech75b23c, 0); }` — the if/else form with the constructs at fallthrough, which produces the target's IEEE compare encoding (`test ah,0x41; jne else` — unordered fails); the early-return `<` form produced the shortened `test ah,1` encoding instead (the `!(f < …)` variant compiles identically to `>=`). (2) `ModalMessage`'s real signature is FOUR by-value `CStr255` parameters (from `QAEHVCStr255@@000` — the `0`s are MSVC type-reference codes, not ints): the caller is `gViewMgr->ModalMessage(s1, s2, s3, "")`, whose four by-value passes are the target's four constructions in right-to-left order (s3 first via 0x6a7402, then s2/s1 copies via 0x4074aa, then `CStr255("")` via 0x401a32), each with the reserve/`mov ecx,esp`/ESP-save pattern and the EH state transitions between them. Remaining deltas (~99 bytes): the zero register colors EBX in the build vs EDI in the target (push lists ebx,esi vs esi,edi), the frame is 0x1c vs 0x28 (the four outgoing by-value staging slots sit in the incoming argument area in the target rather than in `sub`), the float-gate mask (ah,1 vs ah,0x41), and the first by-value construction's source (the target constructs it through an unresolved external 0x6a7402 from s3).

`SetOrder@TTechControlGroup`: fully mapped; reconstruction deferred — two caller-shape contradictions require the callees' real signatures: `gSimMgr` vtable slot 29 is called with two arguments at one site and one at another (overloads cannot share a vtable slot), and the sibling slot-113 call pushes the literal `1` for a parameter the module's own `UpdateTechInfo` mangles as `const int &`, so `fieldc0_`'s real class declares slot 113 with `int` by value (its stand-in needs 113 leading virtuals). DoEvent stayed 7/358; UpdateGPFlags stayed 187/251 (no neighborhood effect).

## Round 8 (CancelProject argument order — 271/349; net +217 bytes)

`CancelProject` moved 250/349 → **271/349** (net +217 over round 6's 70/365; total 8,033). The fix: the four by-value ModalMessage arguments are ordered `ModalMessage("", s1, s2, s3)` — the target constructs right-to-left (s3 first, "" last), which is the right-to-left construction of the argument list ("", s1, s2, s3). With that order all four constructions, their ESP-saves, and the EH state transitions line up; constructions #2/#3/#4 are now byte-identical to the target.

Remaining CancelProject deltas (~78 bytes): the zero register colors EBX vs the target's EDI (with the push lists ebx,esi vs esi,edi and every subsequent ESP-relative displacement shifted by 8 because the build's frame is 0x1c vs the target's 0x28 — the target's extra 12 bytes host the four ESP-save slots at sub+0x18..0x24), construction #1's internal two-instruction order (ESP-save vs this-load swapped), and the float-gate mask (ah,1 vs ah,0x41 — both attempts at the IEEE form kept the ah,1 encoding; the `!(f < …)` form compiles byte-identically to `>=`).

`SetOrder@TTechControlGroup`: reconstruction still deferred (the slot-29 overload contradiction and the 113-virtual sibling stand-in recorded in round 6). DoEvent stayed 7/358; UpdateGPFlags stayed 187/251.

## Round 9 (SetOrder@TTechControlGroup reconstructed — 48/546; CancelProject argument order — 271/349)

`SetOrder@TTechControlGroup` was reconstructed from the full two-half map (37/602 stub → **48/546**): `CStr255 text;` (the no-arg ctor 0x6a73f2 with the EH frame), the `order == order_` guard, `order_ = order`, the `GetBigPictureMaximum`/`field80_` ViewEnable pair, the `field70_`/`field84_` ViewEnable pair, `gSimMgr->FormatValue(fieldaa_ * order, &local)` (vtable slot 29), the sibling `UpdateTechInfo(local, 1)` through a cast to a 113-virtual stand-in class whose slot 113 takes `int` by value (resolving the `push 1` contradiction), `Tech tmp(tech_)` (the out-of-line Tech copy ctor 004d0db0), `gUnk7606f8->M63190()->M63889()` (0063c190 with no pushes — its argument reads land in the leftover outgoing slots, matching the target's zero-push call shape), `CStr255 s("")` (the PBD ctor), and the mapped tail. `FormatValue` kept its original `CStr255 &` parameter (the `long *` retype shifted three TTech stub bodies −40; reverted — SetOrder's call passes a `CStr255`-reinterpretation instead). The `fieldc0_` retype to `TTechSibling *` was likewise reverted to `long` with a cast-through call. Remaining SetOrder deltas (48/546): the caller's four outgoing slots push `0/order/junk/edi` vs the build's construction order, the EBX/EDI callee-save placement, and the unmapped middle bytes.

`CancelProject` moved 250/349 → **271/349** via the argument permutation `ModalMessage("", s1, s2, s3)` (the target constructs right-to-left: s3, s2, s1, then the `""` PBD constructor — the reverse of the round-7 order); the `(s3, s2, s1, "")` permutation regressed to 250/349 and was reverted. The five TTech stub bodies drifted (DoPostCreate −3, Initialize −9, UpdateTechInfo −29, SetAutoButtonDisabled +1, SetOrder@TTech +10 net +11 within SetOrder's shorter compared length) as the reconstructed neighborhood reshared inline contexts; those bytes return with their reconstruction. DoEvent stayed 7/358; UpdateGPFlags stayed 187/251.

## Round 10 (SetOrder@TTechControlGroup zero-register flipped to EDI — front block aligned; tail still to write)

`SetOrder@TTechControlGroup` moved 48/546 with the front block now aligned through the four ViewEnable calls: adding the slot-init declarations (`long zero = 0; long ord = order;` before `Tech tmp(tech_)`) flipped the zero register to EDI (`xor edi,edi` + `mov [esp+0x1c],edi` zeroing via the register, matching the target's EDI usage) and the callee-save push list to `push esi; push edi` as in the target. Remaining SetOrder deltas: the tail after the second `CStr255 s("")` is not yet written (`GetString(0xdae, 3, …)`, the TSimMgr `FormatString`, two slot-113 calls, `FindSubView('treat')` + a slot-113 pair, the `FindSubView('pgrp0'..'pgrp3')` ×4 loop via slot 116, a slot-0x140 call, and the dtors), plus the zero-store immediate-vs-register choice (target: `mov [esp+0x18],0` immediate; build: via EDI) and the arg-read displacement (+4 from the early `push edi` — the target pushes EDI late, after the `order_` store).

`CancelProject` and the TTech stubs: unchanged this round (271/349 held). DoEvent stayed 7/358; UpdateGPFlags stayed 187/251.

## Round 11 (SetOrder@TTechControlGroup tail written — 66/474; net +7 bytes)

`SetOrder@TTechControlGroup` moved 48/546 → **66/474** with the tail written: `gSimMgr->GetString(0xdae, 3, s1)`, `MakeTechStr(text, 0)` (a new extern — the target's unresolved external 0x6a7402 called cdecl with (&text-scratch, 0) and returning a pointer whose first member is the format string), `gSimMgr->FormatString(s2, *(char **)ms, local)` (the varargs member — this pushed on the stack per the varargs convention, `add esp,0x10` cleanup), `((TTechSibling2 *)fieldb8_)->F(s1, 1)` (a second 113-virtual stand-in class with `int` by value, resolving that call's `push 1` shape), `long r = gGreatPowers[gCurPlayer]->M505650((long *)&local)` (a new TGreatPowerStub method — the target's unresolved external 00505650), `((TSimMgr2 *)gSimMgr)->FormatValue(r)` (the one-argument slot-29 form through a second TSimMgr stand-in class, resolving the slot-29 arity contradiction), `((TTechViewChild *)GetWindow()->FindSubView(0x74726561))->SetText(s2, 1)` and the `FindSubView(0x67727030 + i)` ×4 `Refresh()` loop (a new 117-slot TTechViewChild stand-in: SetText at slot 113, Refresh at slot 116), and `Update()` (vtable slot 80/0x140). The M63190 call became `M63190x(&tech_)->M63889()` (the target's `push edi(&tech_); call 0063c190; mov ecx,eax; call 00638890` chain).

Remaining SetOrder deltas (~408 bytes): the front block's outgoing-slot chain (the target's `push 0; push eax(order); push ecx; lea edi; mov ecx,esp; EH-save; push edi; call 004d0db0` — a TechId temporary copy-constructed into an outgoing slot for the 0063c190 call, which the build routes through the M63190x/M63889 extern pair instead), the mid-block instruction order around the GetString/FormatString/004c18d0 sequence, and the dtor/state bookkeeping.

`CancelProject`'s named-local staging experiment (`CStr255 ma(""), mb(s3), mc(s2), md(s1);` passed by name) regressed 271→164/350 and was reverted — the target's four by-value copies stage into outgoing pushed slots, not named frame locals. DoEvent stayed 7/358; UpdateGPFlags stayed 187/251.

## Round 12 (SetOrder@TTechControlGroup closed — 98/123; net +439 unmasked bytes)

`SetOrder@TTechControlGroup` moved 66/474 -> **482/482 (exact outside relocations)**, the module's 98th object-exact member; the object total moved 8,010/19,626 -> 8,449/19,634 (+439). Six decoded facts closed it, all from the target's own call shapes:

1. **The 3-arg outgoing-slot chain** (the recorded round-9/11 lead). `0063c190` is a *zero-argument* thiscall (`ret`, no stack cleanup) returning `gUnk7606f8 + gCurPlayer*1804 + 0x8ec`, so the three pushes in front of it are not its arguments — they are the outgoing area of the *next* call, `00636ee0` (`ret 0xc`, a 3-argument thiscall that reads arg1 as the by-value tech at `[esp+0x1c]`). The source is `gUnk7606f8->M63190()->M636ee0(tech_, order, 0)` with `M636ee0(TechId tech, long a, long b)`: the by-value `TechId` is copy-constructed **into the reserved outgoing slot** by the out-of-line `TechId::TechId(const Tech&)` (004d0db0), which is exactly the target's `push 0 / push eax(order) / push ecx(reserve) / lea edi,[esi+0xa4] / mov ecx,esp / mov [esp+0x34],esp (EH ESP save) / push edi / call 004d0db0`. Dropping the round-10 `long zero / long ord / Tech tmp` staging locals with it shrank the frame from 0x14 to the target's 0xc.
2. **The guard is an if-wrap, not an early return.** `if (order == order_) return;` made VC5 duplicate the text destructor/epilogue inline and branch to the body (`jne`), while the target branches *forward* to the single shared exit (`je 0x4fbc87`). Writing the body as `if (order != order_) { ... }` reproduces the single exit block; this alone moved the member 46/486 -> 280/486.
3. **Both ViewEnable pairs are inverted relative to round 11.** The target tests `order_ >= GetBigPictureMaximum()` (fallthrough = `ViewEnable(0,1)`, `jl` to the `ViewEnable(1,1)` block) and `order_ == field70_` (`jne` to `ViewEnable(1,1)`); the round-11 spelling produced the opposite `jge`/`je` polarities and swapped the `mov eax,[ecx]`/`mov edx,[ecx]` vtable loads.
4. **`MakeTechStr` returns by value and its result is a temporary.** `*(char **)&(const CStr255 &)MakeTechStr(tp)` makes the hidden return-slot pointer the target's `lea ecx,[esp+0x14]` first argument, keeps the temporary's address in EAX (`mov edx,[eax]`, 2 bytes — the named-local spelling emitted a 4-byte `[esp+0x14]` read that shifted the whole tail), advances the EH state to 3, and runs its destructor at the end of the full expression, right after the `FormatString` call. It also produced the target's slot assignment: `s1` at sub+0x4, `text` at sub+0x8, the temporary at sub+0xc, and **`s2` in the dead incoming `order` argument slot** (the target's `lea ecx,[esp+0x2c]`).
5. **`FormatString` is a static, not a virtual.** The target calls the imported `FormatString@TSimMgr` directly with four stack arguments — `(gSimMgr, &s2, s1's string pointer, the format string)` — and `add esp,0x10`; the round-11 slot-34 virtual had the wrong argument order, the wrong destination object and an extra vtable load.
6. **Three stand-in slots and one receiver were wrong.** `fieldc0_`'s and `fieldb8_`'s methods and `TTechViewChild::SetText` are virtual at slot 115 (0x1cc) and `Refresh` at slot 116 (0x1d0) — the target loads the vtable (`mov edx,[ecx]`) and calls through it, while the round-11 stand-ins were direct calls; and `FindSubView` runs on `superview_` (`mov ecx,[esi+0x20]`) rather than on `GetWindow()` (a slot-22 virtual call).

The last block needed one more shape: `((TSimMgr2 *)gSimMgr)->FormatValue(gGreatPowers[gCurPlayer]->M505650((long *)&s2))` as a **nested call** with no `r` local. That is what makes VC5 preload `gSimMgr` and cache its vtable in EDI *before* the inner call and reload `this` after it, reproducing the target's ten-instruction block (`movsx edx,[0x760710] / mov eax,[0x75a5b8] / lea ecx,[esp+0x28] / push ecx / mov ecx,[edx*4+0x7606a0] / mov edi,[eax] / call 00505650 / mov ecx,[0x75a5b8] / push eax / call [edi+0x74]`) byte for byte; with it the member closed.

Neighborhood effects: `UpdateTechInfo@TTechControlGroup` 123 -> 140/1530, `Initialize@TTechControlGroup` 45 -> 54/801, `DoPostCreate@TTechControlGroup` 66 -> 63/621 (the shared declarations reshaped those bodies slightly); no exact member was lost. `CancelProject` (271/349), `DoEvent@TTechControlGroup` (7/358), `UpdateGPFlags` (187/251) and the other 22 non-exact members are unchanged. The queued micro-order sweeps on those members were not run: the round's timebox went to the SetOrder close.

## Round 13 (one forward move — the `M637c30` argument width; +2 unmasked bytes; 98/123 held)

The round produced one accepted change and three documented walls; the module stays at 98/123 object-exact (8,451/19,634 unmasked bytes, +2 over round 12's 8,449).

- **Accepted — `?CancelProject@TTechControlGroup` 271/349 -> 273/349.** The target sign-extends the `fielda8_` short into the first argument slot (`movsx edx, word ptr [esi+0xa8]`) where the build zero-extended it (`mov dx, word ptr [esi+0xa8]`). The callee settles it: `00637c30` reads argument 1 as a dword and range-checks it (`cmp eax,-1; jle` / `cmp eax,4; jge`), so the extern's first parameter is 32-bit — the declaration was widened from `short` to `int` (host stub updated with it). The frame layout, the argument order, the three zero stores and the whole `M63190` -> `M637c30` chain were already byte-identical before this; the change is the one-byte `movsx` plus the resulting displacement realignment.
- **Wall — `?GetBigPictureMaximum@TTechControlGroup` (38/48, 10 bytes short).** Only the final add differs: the target parks the quotient in ECX and loads `order_` into AX (`mov ecx,eax; mov ax,[esi+0x74]; add eax,ecx`), the build keeps the quotient in EAX and loads `order_` into DX (`mov dx,[esi+0x74]; add eax,edx`). Two source forms were measured and reverted: a named quotient (`long q = cost / fieldaa_; return order_ + q;`) and the inlined call (`return order_ + city->GetAvailableCost(0x1c) / fieldaa_;`) — both byte-identical to the previous build. The target's shape needs VC5 to evaluate the right operand into the accumulator and then move it aside; that tiebreak did not respond to either lever.
- **Wall — `?CheckMax@TTrainingControlGroup` (58/73, 15 bytes short).** The target materialises the comparison result as a byte and stores it before comparing (`setl dl; mov al,dl; mov byte [esi+0xcc],dl; cmp bl,al`), the build keeps a zero-initialised 32-bit temp and compares before storing (`xor ecx,ecx; cmp eax,edx; setl cl; cmp bl,cl; mov byte [esi+0xcc],cl`). Two source forms were measured and reverted: a named `char` result (`char nw = ...; fieldcc_ = nw; if (old != nw)`) and the swapped comparison (`if (fieldcc_ != old)`) — both inert. The difference is the allocator's choice between a byte temp (DL) and a widened temp (ECX), not the source shape; `?CheckMax@TProductionControlGroup` (109/181) has the same two differences and is expected to move with the same lever.
- **The round-12 mechanisms do not transfer to the remaining class members.** `?DoPostCreate@TTechControlGroup` (63/621) and `?Initialize@TTechControlGroup` (54/801) have no guard, ViewEnable, ModalMessage, MakeTechStr or FormatString site of the round-12 shape — DoPostCreate's candidate body is still an empty stub and Initialize's body is not reconstructed — and `?UpdateTechInfo@TTechControlGroup` (140/1530) follows a different body plan. The two `CheckMax` members are the only ones with the ViewEnable/slot-115 pattern that the round-12 mechanisms touch, and both are blocked on the allocator walls above.

## Round 14 (`?DoPostCreate@TTechControlGroup` reconstructed — 63/621 → 127/581; +64 unmasked bytes; 98/123 held)

The round's forward move is the reconstruction of `?DoPostCreate@TTechControlGroup`, whose candidate body was an empty stub; the module moves 8,451 → 8,515 unmasked bytes with the exact-member count unchanged at 98 and no exact member regressed.

Decoded from the target (0x4fa690, 621 bytes) with the four exact sibling `DoPostCreate` bodies as the template:

- `TControlGroup::DoPostCreate(document)` first (the base call), then the two buttons: `field80_` and `field84_` take `gUnk75a650->table_[9]`/`table_[10]` into `field88_` after `ReleasePart()`, each with `flag9c_ = 0` (the target's `mov byte [edi+0x9c],bl`).
- The rect copy: for each button `rect_.left = 0; rect_.top = 0; rect_.right = extent_.x; rect_.bottom = extent_.y` — the target's `add eax,0x8c` plus four stores, with the extent read from the view's `extent_` at +0x34/+0x38.
- Nine subviews found by their four-character ids: 'lnc' → `techScreen_` (+0xac), 'info' → `fieldb0_`, 'cipt' → `fieldb4_`, 'sted' → `fieldb8_`, 'eman' → `fieldbc_`, 'tvni' → `fieldc0_`, 'glaF' → `fieldcc_`, 'tmpe' → `fieldc4_`, 'iava' → `fieldc8_`.
- The four static-text views get `H658910(view, 0, 0xc, 0x2b6b, 0x2b6c)` and `SetJustification(1, 1)` ('eman' gets `SetJustification(-2, 1)`); three of them also get `Show(1, 1)` ('tmpe' gets `Show(0, 1)`).
- Two string-list fills through a new extern at the target's 0x658bb0 — `H658BB0(0xdae, 0x28, FindSubView('glaF'), 0)` and `H658BB0(0xdae, 8, FindSubView('info'), 0)` — declared `void __cdecl H658BB0(short, short, void *, int)` and added to the host stubs (the module's `H6589A0`/`H658910` naming convention).

What still differs (127/581; the candidate body is 40 bytes shorter than the target): the target materialises the two zero stores of the rect copy in fresh registers (`xor ecx,ecx; xor edx,edx` then `mov [eax],ecx; mov [eax+4],edx`) where the build reuses the zero already live in EBX; the target loads each button pointer once for the whole rect copy while the build reloads it per store (the field-direct spelling) — the alternative spelling, a fresh local per button, scored 111/577 and was reverted; and the target hoists the 'lnc' `FindSubView` argument push above the rect copy where the build emits it next to the call.

Levers measured and reverted (both regressed, so neither is kept):

- Branch symmetry on the shared CheckMax front (`if (nw) { fieldcc_ = nw; } else { fieldcc_ = nw; }`) — `?CheckMax@TTrainingControlGroup` 58 → 44/73: the compiler folded the two identical branches and produced a worse shape than the round-13 spelling. Reverted.
- Duplicating the `order_` load into both sides of the `gp ? …` conditional in `?GetBigPictureMaximum` — 38 → 6/48: the compiler then kept the load before the call and dropped the target's post-call reload. Reverted. (The `short`-local-then-`int`-copy form of the same front was not reached; that front's two inert attempts already cost the round's allowance.)
- A fresh local per button in the rect copy of `DoPostCreate` — 127 → 111/581, reverted to the field-direct spelling.

Unchanged this round: `?CancelProject@TTechControlGroup` 273/349 (the round-13 `M637c30` width fix holds), `?GetBigPictureMaximum@TTechControlGroup` 38/48, `?CheckMax@TProductionControlGroup` 109/181, `?CheckMax@TTrainingControlGroup` 58/73 — the operand homes in those three remain allocator choices that no measured source shape has reproduced. `?UpdateFlags@TTechFlagView` (32/76) was not attempted this round: the timebox went to the `DoPostCreate` reconstruction.

## Round 15 (`?UpdateFlags@TTechFlagView` allocation moved — 32/76 → 35/76; +3 unmasked bytes; 98/123 held)

The round's forward move is in `?UpdateFlags@TTechFlagView`, the member the round-14 timebox had skipped. The exact sibling `?UpdateFlags@TGPFlagView` (57/57) supplied the shared shape, and the target (0x4fa330, 76 bytes) the Tech-specific part. The candidate already had the right *structure* — the same instruction count as the target (33 = 33): the `known[i] ? 0x16 : 0` mask (`neg bl; sbb ebx,ebx; and ebx,0x16`), the **double store** of `flags_[i]` (once with the 0x16/0 value, once with the final 0x17/0x16/0), the `goal[i] && known[i]` test with the goal byte read through the `goal - known` pointer difference, the six-iteration countdown loop and the trailing `ForceRedraw()`. Only the register homes differed.

- **Accepted:** indexing `flags_` directly (`flags_[i]`) instead of through the `long *f = flags_` local. The target keeps the flags pointer in a scratch register (EDX, advanced by `add edx,4`), which is what direct member indexing strength-reduces to; the local pointer made VC5 hoist it into a callee-saved register (ESI). 32/76 → 35/76.
- **Measured and reverted:** restoring the `long *f = flags_` local (32/76, −3); using the parameters `known`/`goal` directly instead of the `k`/`g` locals (byte-identical, inert); declaring `v` inside the loop body instead of outside (byte-identical to the outside form, kept as the shorter spelling); the `short s = order_; int t = s;` copy chain on `?GetBigPictureMaximum` (byte-identical, inert, reverted).

What still blocks `?UpdateFlags@TTechFlagView` (35/76, linked report: equal 35/76, first difference 12, differing 41): the target keeps `this` in ECX throughout — the mask in EBX, the counter in EBP, the value in ESI, the flags pointer in EDX, the goal byte in BL — while the build moves `this` into EBP (counter in EBX, mask and value merged in EDX, flags pointer in ESI, goal byte in CL). The difference is a single fixed point of VC5's allocator: in the target the goal byte can reuse the mask register (BL), which leaves ECX free for `this`; in the build the goal byte takes CL, which forces `this` out of ECX and cascades every other choice. No measured source shape (parameter/local spellings, declaration order, `v` scope, pointer-vs-index access) reproduced it.

Unchanged this round: `?DoPostCreate@TTechControlGroup` 127/581 (linked report: equal 133/621, first difference 12, differing 488 — the three known gaps stand: the target rematerialises the rect copy's zeros in fresh registers, it loads each button pointer once for the whole copy where the build reloads it per store, and it hoists the 'lnc' `FindSubView` argument push above the copy; roughly fifteen instructions of the target's tail are still unidentified), `?CancelProject@TTechControlGroup` 273/349 (linked report: equal 309/473, first difference 3, differing 164), `?GetBigPictureMaximum@TTechControlGroup` 38/48, `?CheckMax@TProductionControlGroup` 109/181, `?CheckMax@TTrainingControlGroup` 58/73.

## Round 16 (`?CancelProject@TTechControlGroup` float gate decoded — 273/349 → 274/349; +1 unmasked byte; 98/123 held)

The round's forward move is one byte of the `CancelProject` float gate. The target's IEEE compare is `fcomp` / `fnstsw ax` / **`test ah, 0x41`** / `jne` — the mask 0x41 tests C3 (unordered), C2 (equal) and C0 (less) together, i.e. the *strictly greater* test, not the `>=` test (which VC5 shortens to `test ah, 1`). Spelling the gate `if (f > gFloat6fb830)` reproduces the target's encoding (and its `jne` displacement): 273/349 → **274/349**, the linked report row moving from equal 309/473 (differing 164) to **equal 310/473 (differing 163)** with the first difference unchanged at 3.

Measured and reverted this round (all byte-identical or regressing):

- `?CancelProject@TTechControlGroup`: `f >= gFloat6fb830` (byte-identical to `!(f < …)`, confirming the round-7 note's last clause) and a **named zero** used for the two zeroed locals and the `ModalMessage` result comparison (byte-identical — the target's `cmp eax,edi` against a register-held zero did not appear).
- `?UpdateFlags@TTechFlagView` (35/76): the allocator front resisted four shapes — the goal byte as a named char local, the mask and the value as two named longs, the goal byte read into the mask variable, and the mask as a loop-carried named long (all byte-identical). The blocker remains the single allocator fixed point: the target keeps `this` in ECX (mask EBX, counter EBP, value ESI, flags pointer EDX, goal byte BL) while the build moves `this` to EBP (counter EBX, mask+value merged in EDX, flags pointer ESI, goal byte CL). The target's `mov esi,ebx` copy implies the mask is a *named* variable whose copy into the value survives; VC5 propagates every spelling tried.
- `?CheckMax@TTrainingControlGroup` (58/73) and `?CheckMax@TProductionControlGroup` (109/181): two distinct char values (the comparison result and a copy compared against the field) — byte-identical. The target's `setl dl; mov al,dl; mov byte [esi+0xcc],dl; cmp bl,al` still needs a materialisation the build folds away.
- `?GetBigPictureMaximum@TTechControlGroup` (38/48): the sum materialised in a short local (`short r = order_ + cost / fieldaa_;`) — byte-identical.
- `?DoPostCreate@TTechControlGroup` (127/581): a named pointer local for the rect copy *together with* named zero locals (111/577, −16); the field-direct spelling with named zeros (127/581, byte-identical). The target's copy block still differs: it loads each button pointer once and materialises the two zeros in fresh registers (`xor ecx,ecx; xor edx,edx` → `mov [eax],ecx; mov [eax+4],edx`) where the build reloads the pointer per store and reuses the zero already live in EBX (the target keeps EBX=0 for the later `push ebx` argument, so it cannot spend EBX on the rect zeros).

Wall noted for the next round: the shared `volatile int` lever (which forces VC5 to materialise a computed value instead of folding it into a branch condition) is promising for the `CheckMax` byte-materialisation, but the target's `CheckMax` sequence keeps the value in a register — no memory round-trip — so a `volatile` spelling would add bytes there; the natural site for it is `?GetBigPictureMaximum`'s 16-bit load, where the target separates the load from the 32-bit use.

## Round 17 (`?HiliteState@TControlGroupButton` rect store moved to the join — 17/99 → 22/99; +5 unmasked bytes; 98/123 held)

The round's forward move is in `?HiliteState@TControlGroupButton`. The target (0x4f9dd0, 99 bytes) computes the three branch-dependent rect values in the `hilite` / `!hilite` arms but stores **`rect_.bottom` in the join block** (`mov [ebx + 0xc], edi` right before the `ForceRedraw` test, after the arm's stores). The candidate stored the bottom inside both arms, so the join carried a different instruction order. Moving the bottom assignment out of the arms — `if (hilite) { left/top/right } else { left/top/right } rect_.bottom = extent_.y;` — reproduces the target's join and gives **17/99 → 22/99** (linked report row: equal 22/99, first difference 4, differing 77). The same shape is already right in `?ViewEnable@TControlGroupButton` (moving its bottom store to the join was byte-identical there, so the compiler had already hoisted it).

Measured and reverted this round (byte-identical or regressing):

- `?CancelProject@TTechControlGroup` (274/349): a named zero for the two zeroed locals and the `ModalMessage` comparison (byte-identical); `f >= gFloat6fb830` (byte-identical to the accepted `f > …` form — the round-16 rule stands).
- `?GetBigPictureMaximum@TTechControlGroup` (38/48): the quotient assigned in **both** arms of the `gp ? …` conditional (the branch-symmetry lever) — a regression, 38 → 10/48: the compiler duplicated the `GetAvailableCost` call instead of folding the arms into the join.
- `?UpdateFlags@TTechFlagView` (35/76): four more allocator shapes — the goal byte as a named char local, the mask and the value as two named longs, the goal byte read into the mask variable, and the mask as a loop-carried named long (all byte-identical). The frame hypothesis is **dead**: both the target and the candidate are frameless (no `sub esp,N`, no frame pointer), so EBP's role as the counter in the target is an allocation choice, not the absence of a frame. The single fixed point that still separates them: the target keeps `this` in ECX (mask EBX, counter EBP, value ESI, flags pointer EDX, goal byte BL) while the candidate moves `this` to EBP and merges the mask and the value in EDX, which in turn forces the goal byte into CL and ECX out of `this`.
- `?CheckMax@TTrainingControlGroup` (58/73): a single char temp for the comparison result (byte-identical); the target's `setl dl; mov al,dl; mov byte [esi+0xcc],dl; cmp bl,al` still needs a materialisation the candidate folds into the comparison.
- `?DoPostCreate@TTechControlGroup` (127/581): a freshly assigned zero per store (byte-identical — the compiler still spends the zero already live in EBX, because the target keeps EBX=0 for the later `push ebx` argument and therefore cannot spend it on the rect zeros).
- `?HiliteState@TControlGroupButton`: the four rect values computed into locals and stored in the join (17 → 4, a regression — the target's own shape needs the per-arm stores) and the rect written through an explicit `VRect *pr = &rect_` base pointer (22 → 15, a regression).

Float gates checked module-wide: the only IEEE comparisons in the module are the two in `?DoMouseCommand@TControlGroup` (0x4f6178 / 0x4f618a, both `test ah,1` — `<` tests ✓) and `?CancelProject@TTechControlGroup` (0x4fb644, `test ah,0x41` — the strict `>` form fixed in round 16 ✓). No other member needs the `>`/`>=` correction.

## Round 18 (null round — the module stays at 98/123 and 8,524 unmasked bytes)

No forward move survived this round: every experiment was byte-identical or regressing and was reverted, so the shipped source is unchanged from round 17 and the module keeps 98/123 exact (8,524/19,594 unmasked bytes). What the round did establish:

**`?HiliteState@TControlGroupButton` (22/99) — the target's shape is now known and cannot be reached from the source spellings tried.** The target (0x4f9dd0) computes the three branch-dependent rect values inside the `hilite` / `!hilite` arms, then stores **all four** rect fields in the join through a base pointer (`lea ebx,[esi+0x8c]` → `mov [ebx]`, `mov [ebx+4]`, `mov [ebx+8]`, `mov [ebx+0xc]`), and tests `enabled_` and `hilite` directly (`test ecx,ecx` / `test al,al`) instead of against a materialised zero. Three spellings were measured: the four values computed into named longs and stored in the join (22 → 4/99, a regression — the stores come out as `[esi+0x8c]`-relative and the length diverges), the same shape plus an explicit `VRect *pr = &rect_` base pointer (22 → 7/99, a regression), and the round-17 form that keeps the three stores in the arms and moves only `rect_.bottom` to the join (22/99, kept). The per-arm stores plus a base pointer are two changes that cannot be combined profitably in VC5.

**`?UpdateFlags@TTechFlagView` (35/76) — the emitted register assignment after each shape.** The target's homes are mask EBX, counter EBP, value ESI, flags pointer EDX, goal byte BL, `this` ECX, known pointer EAX, difference EDI. Measured: (a) the goal byte read *before* the mask — **counter EBP ✓, goal byte BL ✓, `this` ECX ✓** but the flags pointer ESI ✗ and the mask/value merged in EDX ✗, and the byte order moves away from the target (35 → 24/76); (b) the value defined immediately before its use — byte-identical, assignment unchanged (`this` EBP, counter EBX, flags pointer ESI, mask+value EDX, goal byte CL). The chain that decides it is now explicit: the target needs EBX for the mask so that BL can hold the goal byte; the candidate needs EBX for the counter, which forces the goal byte into CL, which takes ECX away from `this`, which pushes `this` into EBP and the counter into EBX. Breaking it needs the mask and the value to stay in separate registers — the target's `mov esi,ebx` copy — but every spelling of that copy (two named longs, the mask as a loop-carried variable, the copy as the last statement) was propagated by VC5, so the two values collapse into one register (EDX) and the goal byte can no longer reuse BL.

**`?CheckMax@TTrainingControlGroup` (58/73) — the boolean-materialisation lever.** A **bool-typed** local for the comparison result makes VC5 emit the normalisation (`setl cl; mov [esp+8],cl; mov eax,[esp+8]; movsx ecx,bl; and eax,0xff`) and costs the member 47 bytes (58 → 11/73) while gaining 16 bytes on the neighbour `?Initialize@TTrainingControlGroup` (127 → 143/1268), which inlines this member — net negative, reverted. A `char`-typed local keeps the member at 58/73 and stays byte-identical.

**`?DoPostCreate@TTechControlGroup` (127/581)** — a freshly assigned zero per store stays byte-identical (the compiler still spends the zero already live in EBX, which the target keeps for the later `push ebx` argument).

**`?GetBigPictureMaximum@TTechControlGroup` (38/48)** — the branch-symmetry form for the quotient was already shown to be a regression (the compiler duplicates the `GetAvailableCost` call instead of folding the arms into the join), and the "narrow at the use" spelling does not apply here: the target's operand home is a 16-bit *load* (`mov ax,[esi+0x74]`), i.e. the narrowing happens at the load, not at the comparison.

**Float gates checked module-wide:** the only IEEE comparisons are the two `<` tests in `?DoMouseCommand@TControlGroup` (0x4f6178 / 0x4f618a, `test ah,1` ✓) and `?CancelProject@TTechControlGroup` (0x4fb644, `test ah,0x41` — the strict `>` form fixed in round 16 ✓). No further `>`/`>=` correction is needed.

## Round 19 (null round — the module stays at 98/123 and 8,524 unmasked bytes)

No forward move survived: every experiment was byte-identical or regressing and was reverted, so the candidate source is unchanged from round 17 (the rebuilt canonical objects are byte-identical to the shipped ones apart from the timestamp fields) and the module keeps 98/123 exact (8,524/19,594 unmasked bytes). The round's value is the measured register assignment for `?UpdateFlags@TTechFlagView` and the confirmation of the two remaining levers.

**`?UpdateFlags@TTechFlagView` (35/76) — the emitted register assignment per shape** (the target's: mask EBX, counter EBP, value ESI, flags pointer EDX, goal byte BL, `this` ECX, known pointer EAX, difference EDI):

| shape | emitted assignment | score |
|-------|--------------------|-------|
| baseline (the shipped form) | `this` EBP, counter EBX, flags pointer ESI, mask+value merged EDX, known byte DL, goal byte CL | 35/76 |
| (a) the flags pointer advanced with `++f` | unchanged for this member; the *inlined* copy in `?UpdateGPFlags` changed (187 → 183/251) | 35/76 (neighbour −4) |
| (c) (a) plus the goal byte consumed before the mask | counter **EBP ✓**, goal byte **BL ✓**, `this` **ECX ✓**, flags pointer ESI ✗, mask+value merged EDX ✗ | 24/76 |
| (b) the value defined immediately before its use | unchanged (`this` EBP, counter EBX, flags pointer ESI, mask+value EDX, goal byte CL) | 35/76 (byte-identical) |
| the mask kept live (`goal[i] && m`, semantically identical since `m` is non-zero exactly when `known[i]` is) | `this` EBP, counter EBX, flags pointer ESI, mask EAX, goal byte CL | 16/76 |

The chain is now fully mapped: the target needs **EBX for the mask** so that **BL can hold the goal byte** (the goal byte is the mask register's low byte, whose live range ends with the mask), which leaves **ECX for `this`**, which lets the **flags pointer live in EDX** (a scratch advanced with `add edx,4`) and pushes the **mask to EBX** and the **value to ESI**. The candidate cannot reach that fixed point because VC5 propagates the mask→value copy, so mask and value share one register (EDX); with EDX occupied, the goal byte cannot reuse the mask's low byte and takes CL instead, which takes ECX away from `this`, which pushes `this` into EBP and the counter into EBX. Every spelling that keeps the mask alive changes the *bytes* of the condition (the target re-reads `known[i]` from memory, `cmp byte ptr [eax],0`, while a live mask is tested in a register) and loses the byte match even when the allocation improves.

**The "short result / int copy of a short" lever was applied to `?GetBigPictureMaximum@TTechControlGroup` (38/48)** — a named quotient plus a `short` local for `order_` and its `int` copy — and was byte-identical: the compiler folds `short s = order_; int t = s;` into the same 16-bit load it already used, so the member's bytes do not change. A variant that hoists the `order_` load *before* the `GetAvailableCost` call (so the compiler must reload it afterwards and therefore move the quotient aside first, exactly as the target does) regressed to 11/48: VC5 keeps the hoisted value in the callee-saved DI and reloads nothing.

**`?HiliteState@TControlGroupButton` (22/99)** — the round-17 shape (three stores in the arms, `rect_.bottom` in the join) plus an explicit `VRect *pr = &rect_` base pointer regresses to 15/99; the four-value/locals form and the base pointer with the four-value form regress to 4/99 and 7/99. The target's join-through-a-base-pointer shape is not reachable from any combination tried.

**`?CheckMax@TTrainingControlGroup` (58/73) / `?CheckMax@TProductionControlGroup` (109/181)** — the bool-typed local produces the normalisation (`setl cl; mov [esp+8],cl; mov eax,[esp+8]; movsx ecx,bl; and eax,0xff`) but the wrong width for the target's `setl dl; mov al,dl; mov byte [esi+0xcc],dl; cmp bl,al`: the member loses 47 bytes while the neighbour `?Initialize@TTrainingControlGroup` gains 16, so the round-18 trade is confirmed net-negative. A `char`-typed result local stays byte-identical.

**`?DoPostCreate@TTechControlGroup` (127/581)** — unchanged; the store order (left, top, right, bottom) and the single zero pair are already the target's, and the 'lnc' `FindSubView` argument push stays below the rect copy in the candidate's scheduling.

## Round 20 (`?ViewEnable@TControlGroupButton` — the named intermediate defeats the constant folding; 16/111 → 23/111; +7 unmasked bytes; 98/123 held)

The round's forward move is in `?ViewEnable@TControlGroupButton`, and it comes from the shared "named intermediate" lever: the target computes the right edge as `lea edx,[eax+eax]` followed by `add eax,edx` — it reuses the *doubled* extent instead of folding the sum into a single multiply by three. Spelling the doubled extent as a named local (`long d = extent_.x * 2; rect_.left = d; rect_.top = 0; rect_.right = extent_.x + d;`) stops VC5's constant folding, and the member moves **16/111 → 23/111** (linked report row: equal 22/115, first difference 7, differing 93). The plain spellings `extent_.x * 3`, `extent_.x * 2 + extent_.x` and `extent_.x + extent_.x * 2` were all measured and are byte-identical to each other — VC5 canonicalises all three into `lea eax,[eax+eax*2]` — so only the named intermediate produces the target's two-step expansion. The operand order of the final add (`d + extent_.x` vs `extent_.x + d`) is canonicalised too and does not change the bytes.

**`?UpdateFlags@TTechFlagView` (35/76) — the emitted condition bytes and register assignment per shape.** The target's condition is `mov bl,[edi+eax]` / `test bl,bl` / `je` / `cmp byte ptr [eax],0` / `je` — the goal byte tested first and `known[i]` re-read from memory — and its homes are mask EBX, counter EBP, value ESI, flags pointer EDX (a scratch advanced with `add edx,4`), goal byte BL, `this` ECX.

| shape | emitted condition bytes | emitted allocation | score |
|-------|------------------------|-------------------|-------|
| baseline (shipped) | `cmp al,cl` / `mov byte [esi+0x68],al` (the zero-init temp) | `this` EBP, counter EBX, flags pointer ESI, mask+value merged EDX, goal byte CL | 35/76 |
| the goal byte read and consumed before the mask | `cmp byte ptr [eax],0` / `test bl,bl` — the operands swapped, so the target's byte order is lost | counter **EBP ✓**, goal byte **BL ✓**, `this` **ECX ✓**, flags pointer ESI ✗, mask+value merged EDX ✗ | 24/76 (−8, and `?UpdateGPFlags` −174) |
| the flags pointer advanced with `++f` | unchanged | unchanged here; the *inlined* copy in `?UpdateGPFlags` changed (187 → 183/251) | 35/76 (neighbour −4) |
| the value defined immediately before its use | unchanged | unchanged | 35/76 (byte-identical) |

The chain is confirmed and unchanged from round 19: the target needs EBX for the mask so that BL can hold the goal byte, which frees ECX for `this`, which lets the flags pointer live in EDX as a scratch and pushes mask→EBX and value→ESI. The candidate cannot reach that fixed point because VC5 propagates the mask→value copy (mask and value share EDX); every spelling that keeps the mask alive changes the *condition's bytes* — the target re-reads `known[i]` from memory (`cmp byte ptr [eax],0`) while a live mask is tested in a register — so the allocation can improve while the byte match is lost.

**`?CheckMax@TTrainingControlGroup` (58/73)** — the `short`-typed result local (with the byte store and the compare cast back) is byte-identical: VC5 still materialises the comparison into a zero-initialised 32-bit temp in ECX and stores from CL, while the target materialises it into a byte (`setl dl; mov al,dl; mov byte [esi+0xcc],dl; cmp bl,al`). The bool-typed local of round 18 remains the only shape that changes the materialisation, and it costs the member 47 bytes.

**`?HiliteState@TControlGroupButton` (22/99)** — the three arm-side values as named locals *plus* the target's `VRect *pr` base pointer regresses to 7/99 (the round-17 shape, with the three stores in the arms and only `rect_.bottom` in the join, stays best).

**`?DoPostCreate@TTechControlGroup` (127/581)** — unchanged: the store order and the single zero pair are already the target's, and the 'lnc' `FindSubView` argument push stays below the rect copy in the candidate's scheduling.

## Round 21 (the named-intermediate sweep is exhausted; the `UpdateFlags` condition order now matches the target — the module stays at 98/123 and 8,531 unmasked bytes)

The round produced no new equal bytes but two durable results: the named-intermediate lever is now **fully swept** across the module, and `?UpdateFlags@TTechFlagView`'s condition is byte-ordered like the target's for the first time.

**The named-intermediate sweep (agenda item 1).** A scan of all 123 members' target code for the lever's signature — a `lea reg,[reg+reg]` doubling followed by an `add` of that register — finds **exactly one site in the whole module**: `?ViewEnable@TControlGroupButton` (0x4f9e9f `lea edx,[eax+eax]` → 0x4f9ea5 `add eax,edx`), the member fixed in round 20 (+7). The sweep of the other listed members found nothing to lever: `?GetBigPictureMaximum@TTechControlGroup` (38/48) — the target's `mov ecx,eax; mov ax,[esi+0x74]; add eax,ecx` is *not* a doubling-plus-add (the reuse is of the **quotient**, not of a doubled value), and the shapes tried (a named quotient `long q = cost / fieldaa_` with a `short s = order_` local, with and without the `int t = s` copy) were all byte-identical to the shipped form; `?CancelProject@TTechControlGroup`, `?HiliteState@TControlGroupButton`, `?DoPostCreate@TTechControlGroup` and the `Initialize`/`Draw`/`UpdateGPFlags`/`SetOrder`/`DoEvent`/`DoMouseCommand`/`SetAutoButton*` members contain no two-step arithmetic expansion in their targets, so the lever has nothing to bite on.

**`?UpdateFlags@TTechFlagView` (35/76) — the emitted condition bytes per shape.** The target's condition is `mov bl,[edi+eax]` / `test bl,bl` / `je` / `cmp byte ptr [eax],0` / `je`: the goal byte in a register, tested first, with `known[i]` re-read from memory second.

| shape | emitted condition bytes | emitted allocation | score |
|-------|------------------------|-------------------|-------|
| the shipped form (`goal[i] && known[i]`) | `cmp al,cl` / `mov byte [esi+0x68],al` — the known byte tested first against a zero-initialised temp | `this` EBP, counter EBX, flags pointer ESI, mask+value merged EDX, goal byte CL | 35/76 |
| **nested `if`s (kept)**: `if (goal[i]) { if (known[i]) … }` | `mov cl,[edi+eax]` / `test cl,cl` / `je` / `cmp byte ptr [eax],0` / `je` — **the target's order and its re-read of `known[i]`** | unchanged (`this` EBP, counter EBX, flags pointer ESI, mask+value merged EDX, goal byte CL) | 35/76 (score-neutral) |
| the goal byte in a named `char` local | unchanged (the nested form's bytes) | unchanged | 35/76 (byte-identical) |

The nested form is score-neutral (the equal-byte count and the first difference at 12 are unchanged) but it is the first shape whose **condition bytes are the target's**, so the remaining gap is now purely the allocation: the target needs EBX for the mask so that BL can hold the goal byte, which frees ECX for `this`, which frees EDX for the flags pointer (a scratch advanced by `add edx,4`) and pushes mask→EBX and value→ESI. The candidate still merges the mask and the value in EDX (VC5 propagates the mask→value copy in every spelling tried), so the goal byte cannot reuse BL and lands in CL instead.

**`?HiliteState@TControlGroupButton` (22/99).** The target's shape — the four rect values computed in the arms and stored in the join through a base pointer (`lea ebx,[esi+0x8c]`, then `mov [ebx]`, `mov [ebx+4]`, `mov [ebx+8]`, `mov [ebx+0xc]`) — was measured with the four values as named locals and a `VRect *pr` base pointer: the *shape* comes out right (the values are computed in the arms, the stores in the join) but VC5 folds the pointer back into constant offsets (`mov [esi+0x8c]`, six bytes each) instead of keeping the base in a register, so the encoding diverges and the member drops to 4/99. The round-17 shape (three stores in the arms, `rect_.bottom` in the join) stays best at 22/99.

**`?CheckMax@TTrainingControlGroup` (58/73) / `?CheckMax@TProductionControlGroup` (109/181).** Unchanged: the `short`-typed result local is byte-identical, and the explicit two-char copy (the field stored from the first, the compare against the second) was measured in round 16 and is byte-identical too — VC5 still materialises the comparison into a zero-initialised 32-bit temp.

**`?CancelProject@TTechControlGroup` (274/349).** The remaining object-level differences are now fully mapped: the callee-save list and the zero register (`push esi; push edi` + `xor edi,edi` in the target against `push ebx; push esi` + `xor ebx,ebx` in the candidate — which also decides `mov [esp+0x18],edi` vs `…ebx`, `cmp eax,edi` vs `test eax,eax`, and `mov [esp+0x3c],edi` vs `…ebx`), the EH ESP-save order in the first by-value construction (`mov [esp+0x24],esp` before `mov ecx,esp` in the target, reversed in the candidate), and the consequent `jne` displacement. Every spelling tried for the zero register (a named zero used for the zeroed locals *and* the comparison) was byte-identical: VC5 folds a comparison against a known-zero variable into `test eax,eax`.

## Round 22 (`?CancelProject@TTechControlGroup` — the live-value lever moves the callee-save set; 274/349 → 276/349; +2 unmasked bytes; 98/123 held)

The round's forward move is in `?CancelProject@TTechControlGroup`, and it comes from the **live-value** lever: the target and the candidate differed in the *callee-save set* (`push esi; push edi` + `xor edi,edi` against `push ebx; push esi` + `xor ebx,ebx`), which the round mapped to the number of values live across the `M63190` call. Writing the two calls as one chain — `gUnk7606f8->M63190()->M637c30(fielda8_, &mgr, &v0c, &f);` instead of a separate `TUnk63c190 *p = …; p->M637c30(…);` — removes one live value and moves the save set and the zero register together: the candidate now pushes **esi and edi** and materialises the zero in **EDI**, like the target. The member moves **274/349 → 276/349** (linked report row: equal 309 → 312/473, first difference unchanged at 3, differing 164 → 161).

**The `?UpdateFlags@TTechFlagView` mask reading (agenda item 1).** The target's mask is `mov bl,[eax]; neg bl; sbb ebx,ebx; and ebx,0x16` — the mask's condition is a **byte** (the known byte read from memory), and the `cmp byte ptr [eax],0` is the separate `known[i]` re-read in the test. Making the mask's condition a `char` local (`char k = known[i]; long v = k ? 0x16 : 0;`) is byte-identical to the nested form: VC5 still loads the byte into DL, negates it and materialises the mask in EDX (`mov dl,[eax]; neg dl; sbb edx,edx; and edx,0x16`), so the mask's *bytes* already match the target's and only its *register* differs (EDX vs EBX).

**The emitted condition/mask bytes and register allocation for `UpdateFlags` after each shape** (target: `mov bl,[edi+eax]` / `test bl,bl` / `je` / `cmp byte ptr [eax],0` / `je`, with mask EBX, counter EBP, value ESI, flags pointer EDX, goal byte BL, `this` ECX):

| shape | emitted condition/mask bytes | emitted allocation | score |
|-------|----------------------------|-------------------|-------|
| the shipped nested form | `mov cl,[edi+eax]` / `test cl,cl` / `je` / `cmp byte ptr [eax],0` / `je`; mask `mov dl,[eax]; neg dl; sbb edx,edx; and edx,0x16` | `this` EBP, counter EBX, flags pointer ESI, mask+value merged EDX, goal byte CL | 35/76 |
| the mask's condition as a `char` local | identical to the shipped form | identical | 35/76 (byte-identical) |
| the mask and the value as loop-carried variables | identical | identical | 35/76 (byte-identical) |

The remaining obstacle is unchanged and now fully characterised: VC5 propagates the mask→value copy in every spelling tried (thirteen), so mask and value share EDX; with EDX occupied the goal byte cannot reuse the mask register's low byte and takes CL instead, which takes ECX away from `this`, which pushes `this` into EBP and the counter into EBX. Every shape that keeps the mask alive changes the *condition's bytes* (the target re-reads `known[i]` from memory, a live mask is tested in a register), so the allocation can improve while the byte match is lost.

**`?CheckMax@TProductionControlGroup` (109/181).** The `short`-typed result locals regress the member to 104/181 (the two results now need sign-extension before the byte stores) and were reverted; the `char`-typed result and the explicit two-char copy remain byte-identical.

**`?HiliteState@TControlGroupButton` (22/99) / `?ViewEnable@TControlGroupButton` (23/111).** Both targets keep a base pointer for the rect stores (`lea ebx,[esi+0x8c]` / `lea ebp,[ecx+0x8c]`) with the extent values in callee-saved registers; every spelling that adds the base pointer makes VC5 fold it back into constant offsets (`mov [esi+0x8c]`, six bytes each), so the encoding diverges (22 → 4/99 and 23 → 14/111). The `?ViewEnable` member's target also keeps the enable in a callee-saved register (EBX) for the trailing `TView::ViewEnable` call while the candidate keeps it in ESI — the same save-set question that the `?CancelProject` lever just answered, and the next thing to try there.

## Round 23 (null round — the callee-save-set lever does not transfer to the other members; the module stays at 98/123 and 8,533 unmasked bytes)

Every experiment this round was byte-identical or regressing and was reverted, so the candidate source is unchanged from round 22 and the module keeps 98/123 exact (8,533/19,594 unmasked bytes, `?CancelProject@TTechControlGroup` at 276/349).

**The callee-save-set lever, applied to the other members — it does not transfer.** The round-22 lever worked on `?CancelProject` because the target and the candidate differed in the *number of values live across the `M63190` call*; chaining the two calls removed one live value and moved the save set and the zero register together. Applied elsewhere:

- `?DoPostCreate@TTechControlGroup` (127/581) — the rect copy with **one pointer per button plus the extent values in named locals and the zeros freshly assigned** (so the extent values can land in callee-saved registers like the target's EDI/EBP) regresses to 111/577, and the same copy **through the existing `b`/`b2` locals** (which should avoid the pointer reloads entirely) regresses further to 86/577. The target's copy block — one pointer load, `xor ecx,ecx`/`xor edx,edx` for the two zeros, and the extent values in EDI/EBP — stays out of reach: VC5 folds the pointer back into constant offsets and reuses the zero already live in EBX.
- `?ViewEnable@TControlGroupButton` (23/111) — the four-value form (the rect values live across the arms, stored in the join, as in the target) regresses to 18/111.
- `?CheckMax@TTrainingControlGroup` (58/73) — an **uninitialised** result local (`char prot; prot = …;`) is byte-identical: VC5 still materialises the comparison into a zero-initialised 32-bit temp in ECX, while the target materialises it as a byte in DL (`setl dl; mov al,dl; mov byte [esi+0xcc],dl; cmp bl,al`).
- `?UpdateFlags@TTechFlagView` (35/76) — the mask→value copy resists every spelling tried so far (fourteen): the mask's *bytes* already match the target (`mov bl,[eax]; neg bl; sbb ebx,ebx; and ebx,0x16` against our `mov dl,[eax]; neg dl; sbb edx,edx; and edx,0x16`), and only its register differs (EDX vs EBX) because VC5 propagates the mask→value copy so the two share EDX; with EDX occupied the goal byte cannot reuse the mask register's low byte and takes CL, which takes ECX from `this`, which pushes `this` into EBP and the counter into EBX. The shape that keeps the mask alive also changes the *condition's bytes* (the target re-reads `known[i]` from memory, a live mask is tested in a register), so no prepared patch was kept: the shipped state remains the best-scoring one.

## Round 24 (null round — the float-encoding rule was *verified* rather than changed; the module stays at 98/123 and 8,533 unmasked bytes)

No forward move survived this round: the one change that was a real semantic improvement turned out to be a **worse byte match** and was reverted, so the candidate source is unchanged from round 22 and the module keeps 98/123 exact (8,533/19,594 unmasked bytes).

**The float-encoding rule, measured.** The agenda's rule ("the target's `test ah,1` means the source says `<`, and `test ah,0x41` means STRICTLY GREATER") is only half right — the encoding also depends on which operand VC5 keeps first, and the two spellings are not interchangeable:

- `?DoMouseCommand@TControlGroup` (83/444): the target's `test ah,0x41` at 0x4f61bb is the **`<=`** encoding (`X <= rem`), and the candidate's shipped `(float)rem >= step * 0.5f` produces exactly `f6 c4 41` — the same byte as the target. Spelling it `>` instead flips the mask to `f6 c4 01` (the `<` encoding) — a **wrong** byte match — even though the equal-byte count does not move (the member is misaligned from byte 0). The shipped spelling is therefore correct and was kept.
- `?CancelProject@TTechControlGroup` (276/349): the shipped `f > gFloat6fb830` produces the target's `test ah,0x41` ✓ (confirmed: the alternative `>=` spelling changes that byte and costs one equal byte). The shipped spelling stays.

**What the untouched members need — a body, not a lever.** Reading the targets' prologues shows that the untouched large members carry **EH frames** the candidate bodies do not have: `?Initialize@TTransportControlGroup` (123/1527) starts `push -1; push 0x6d6de0; mov eax,fs:[0]; push eax; mov fs:[0],esp`, `?Initialize@TProductionControlGroup` (227/1952) starts `push -1; push 0x6d6e78; …`, and `?SetAutoButtonState` (57/619) starts `push -1; push 0x6d6ca8; …` followed by `FindSubView('ecaf')` and **three** scoped `CStr255` constructions (the EH state moves 0 → 1 → 2). The candidate's `SetAutoButtonState`/`SetAutoButtonDisabled` are thin wrappers around an external implementation and the `Initialize` bodies have no scoped object at all, so these members diverge from byte 0 and only a full transcription of the target's structure can move them.

**`?DoEvent@TTechControlGroup` (7/358).** The body exists (the round-3 branch-tree reconstruction) but its *frame* differs from byte 0: the target keeps `this` in ESI and reads the event parameter as a DWORD (`mov eax,[esp+8]`, `mov ebx,[esp+8]`), while the candidate pushes ECX, keeps `this` in EDI, zeroes the `buf` slot at the entry and reads the sender at `[esp+0x14]`. The target's `M190` sequence is `lea edx,[esp+0x14]; push 0x75b23c; push edx; mov dword ptr [esp+0x18],0; call M190` — the buffer is zeroed *at the call*, not at the entry, so the candidate's hoisted zero store and its extra frame slot have to go; that is a rewrite of the whole member, not a lever.

## Round 25 (`?SetAutoButtonState` prologue reconstructed — 57/619 → 62/579; +5 unmasked bytes; 98/123 held)

The round's forward move is the first slice of the `?SetAutoButtonState` body rewrite the round-24 analysis pointed at: the target's **EH prologue** (`push -1; push 0x6d6ca8; mov eax,fs:[0]; push eax; mov fs:[0],esp; sub esp,8`) followed by `FindSubView('ecaf')` on the view parameter and **three scoped `CStr255` constructions**. Writing the candidate as `TView *v = b->FindSubView(0x66616365);` plus three scoped `CStr255` locals reproduces the target's frame prologue byte for byte and moves the member **57/619 → 62/579** (linked report row: equal 42/623, first difference **3** — moved forward from 0, differing 581). The three scoped objects are what give the target its EH frame and its `sub esp,8`; the candidate's previous thin wrapper around `SetAutoButtonState_i` had neither.

Measured and reverted this round:

- `?SetAutoButtonState` — transcribing the target's two arms as well (the slot-172 virtual `(1,0)`, the `state == 2` byte, the two arms' slot-115 virtuals `(0xbcd,1)`/`(0xbcc,1)` and the six `gSimMgr->GetString(0xdcc, …)` calls, with a 173-slot `TAutoButtonView` stand-in) **regresses** 62 → 55/571: the target's frame keeps four callee-saved registers (ebx, ebp with the view pointer, esi, edi) and puts the three `CStr255` objects at +0x14/+0x10/+0x2c, so the local offsets only line up when the whole body is present. The prologue-only form is the best measured shape so far.
- `?DoMouseCommand@TControlGroup` (83/444) — the target keeps the loop flag in a **stack slot** (`mov cl,[esp+0x13]`), which a `volatile char flag` would reproduce; the spelling is byte-identical, so VC5 already spills it and the volatile changes nothing.
- The float spellings were left exactly as they are (round 24's correction stands: `test ah,0x41` also encodes `<=`, and the two spellings are not interchangeable).

Still open from the round-24 analysis, for the next round: `?DoEvent@TTechControlGroup` needs `this` in ESI, the event parameter read as a DWORD and the `buf` zeroed at the `M190` call rather than at the entry; `?Initialize@TTransportControlGroup` (123/1527) and `?Initialize@TProductionControlGroup` (227/1952) need the same EH-prologue-plus-scoped-objects treatment that just paid off for `SetAutoButtonState`; and `?SetAutoButtonDisabled` (39/444) has the same shape as its sibling.

## Round 26 (the EH-prologue lever applied to the four `Initialize` members — 8,538 → 8,579 unmasked bytes; 98/123 held)

The round's forward move is the **EH-prologue-plus-scoped-objects** shape that paid off for `?SetAutoButtonState` in round 25, applied to the remaining members whose targets open with an exception frame. Reading the targets' prologues showed that **all four** `Initialize` members carry one:

- `?Initialize@TTechControlGroup` — target `push -1; push 0x6d7020; mov eax,fs:[0]; push eax; mov fs:[0],esp; sub esp,0x10` then four scoped `CStr255` constructions (EH state 0 → 1 → 2 → 3). The candidate body was empty (`{}`), so it had no frame at all; adding four scoped `CStr255` locals gives it the target's prologue byte for byte.
- `?Initialize@TTrainingControlGroup` — target `push -1; push 0x6d6f38; …; sub esp,0x1c` + four scoped `CStr255`.
- `?Initialize@TProductionControlGroup` — target `push -1; push 0x6d6e78; …; sub esp,0x18` + four scoped `CStr255` (round-26 measurement).
- `?Initialize@TTransportControlGroup` — target `push -1; push 0x6d6de0; …; sub esp,0x14` + three scoped `CStr255`.

Measured (object level; the linked report row's first difference is 3 for all four because the scope-table immediate is a relocation and can never match the target's literal address):

| member | before | after | first difference (object) |
|---|---|---|---|
| `?Initialize@TTechControlGroup` | 54/801 | **80/753 (+26)** | 0 → **24** |
| `?Initialize@TTrainingControlGroup` | 127/1268 | **136/1220 (+9)** | 0 → **23** |
| `?Initialize@TTransportControlGroup` | 123/1527 | **127/1487 (+4)** | 0 → **23** |
| `?Initialize@TProductionControlGroup` | 227/1952 | **229/1904 (+2)** | 0 → **23** |

**The `M190`/`M638` model was corrected to the target's real signatures** (no byte score change, but it is the honest shape and it unlocks the `DoEvent` rewrite). The target's `0x407f0e` is a thunk to `0x63c190`, which computes `this + player*1800 + 0x8ec` and returns it with a plain `ret` — i.e. **`M190` takes no argument** and returns the per-player object; `M638` (`0x638000`) takes `(buffer, tech)`. The candidate modelled `M190(Tech*, char*)` (2 args) and `M638()` (0 args). The declarations and the host stubs now follow the target.

**`?CancelProject` — measured, not changed.** Splitting the call into two statements (`TUnk63c190 *player = gUnk7606f8->M190(); player->M637c30(fielda8_, &mgr, &v0c, &f);`) reproduces the target's order (the target calls `M190` *before* it pushes the four `M637c30` arguments, and the candidate's nested form pushes them first) and matches the target's prologue instruction for instruction — but it costs **2 bytes** (276/349 → 274/349): VC5 then allocates the zero constant in **EBX** instead of **EDI**, which changes five bytes in the prologue and flips the EH-state store from the immediate `mov byte ptr [esp+0x38],0` to the 3-byte `mov byte ptr [esp+0x38],bl`. That one byte shifts the whole tail out of alignment (the per-64-byte-block match profile goes `[14,27,44,40,45,37,48,21]` → `[35,43,47,50,49,40,9,1]`: +54 in the front, −56 in the tail). The nested form was kept, so the member keeps **276/349** with no regression, and the corrected `M190`/`M638` model stays. Variants measured and reverted: `short index = fielda8_;` read before the zero constants (274 → **30**, the extra local shifts the whole frame), the player object fetched first (**82**), and comparing the modal result against a named `int` zero instead of a literal (240 — the comparison length changes and the tail misaligns).

**Still open.** The four `Initialize` members now match their EH prologues and diverge at the frame size (`sub esp,0x1c` vs `sub esp,0x10`, and the target pushes ebx/ebp/esi/edi where the candidate pushes none) — closing that needs the bodies transcribed, not the prologue. `?DoEvent@TTechControlGroup` (7/358) still needs its whole-member rewrite: with the corrected model its `M190`/`M638` sequence is `gUnk7606f8->M190()->M638(&buf, &gTech75b23c)`, but the target keeps `this` in **ESI**, reads the event parameter as a DWORD and zeroes the buffer **at the call**, while the candidate pushes ECX, keeps `this` in EDI and hoists the zero store to the entry.

## Round 27 (the EH-prologue lever extended to three more members — 8,579 → 8,585 unmasked bytes; 98/123 held)

**Measurement correction that shaped this round.** The harness compares each member's **target-length** window (the target's bytes) against the object bytes **starting at the member's symbol** — so a member whose candidate body is shorter than the target's also carries the *following* functions' bytes into its window. A member's own score therefore moves when a *neighbouring* function changes size, and the per-member delta alone is not a safe accept/reject signal: the **object total** is. Every decision below was taken on the total (8,579 → 8,585); the per-member numbers are reported as the harness computes them.

**Forward moves — the EH-prologue-plus-scoped-objects shape on three more members** (their targets all open `push -1; push <handler>; mov eax,fs:[0]; push eax; mov fs:[0],esp`):

| member | target prologue | effect |
|---|---|---|
| `?UpdateTechInfo@TTechControlGroup` (target 1530 bytes) | `push -1; push 0x6d7070; …; sub esp,0x20; push ebx; push ebp; push esi; mov esi,ecx; push edi` then **two** scoped `CStr255` (built from the `""` id, EH state 0 → 1) | +4 on the member (140 → 144) |
| `?CheckForOrderWarning@TProductionControlGroup` (532 bytes) | `push -1; push 0x6d6eb8; …; sub esp,0xc; push ebx; mov ebx,ecx; …` with a scoped object | +10 on the member (42 → 52) |
| `?DoEvent@TTransportAutoButton` (510 bytes) | `push -1; push 0x6d6d80; …; push ecx; …; push ebx; push ebp; mov ebp,ecx; push esi; …` | the member's own row drops 54 → 53, but the **total rises by 3** (its scoped object lands inside the neighbouring member's window), so it was kept — it is also the faithful shape, since the target has an exception frame |

**Measured and reverted:** `?SetAutoButtonDisabled` with the same shape as its sibling `?SetAutoButtonState` (three scoped `CStr255` + the `FindSubView('ecaf')`) — the member's row fell 39 → 38 and the **total fell by 3**, so it was reverted. `?CancelProject@TTechControlGroup` was left exactly as shipped (276/349): the zero-register problem (EBX instead of EDI) is still unsolved and the round produced no new lever for it.

**Where the four `?Initialize@T*` members stand.** They now match their EH prologue through byte 22 and diverge at the frame: the target does `sub esp,0x10/0x1c/0x18/0x14` **plus `push ebx; push ebp; push esi; mov esi,ecx; push edi`**, while the candidate's stub bodies push none. Those four pushes only appear when the body keeps four callee-saved values live (in the target: `ESI` = `this`, `EBX`/`EBP` = zero constants, `EDI` = a value loaded from `this`), i.e. the bodies must be transcribed — the prologue alone cannot produce them.

**`?DoEvent@TTechControlGroup` (10/410) — the frame, measured.** The target's `DoEvent` has **no `sub esp` at all**: it keeps only `esi`/`edi` and reuses the *dead parameter slots* for its locals (the `code` slot becomes the `Tech` copy at `mov dword ptr [esp+0x14],eax`, the `sender` slot is zeroed for the scratch int, and the `event` slot is handed to `M638` as the buffer). The candidate instead pushes `ecx` at the entry, keeps `this` in `edi`, gives the function a real frame and hoists the buffer's zero store to the entry. A faithful rewrite therefore has to *remove* the candidate's frame-level locals (`int buf; Tech local; int flag;` at function scope), let the `Tech` copy be built without the default constructor (the candidate's `Tech local;` is what emits the entry-time zero store), and let the `M190`/`M638` arguments be evaluated before the buffer is zeroed.

## Round 28 (`?DoEvent@TTechControlGroup` rewritten — 7 → 107 linked bytes; object total 8,585 → 8,677; 98/123 held)

**The `?DoEvent@TTechControlGroup` body was rewritten** (the round-27 frame analysis was the agenda). The candidate's function-scope locals (`int buf; Tech local; int flag;`) were removed, the `Tech` copy is now built *without* a default constructor inside the branch, and `M638` receives the address of the event pointer — which is what the target does (`lea edx, [esp + 0x14]`, the event parameter's slot). With the locals block-scoped, VC5 puts them in the **dead parameter slots** exactly as the target does, so the candidate's prologue is now the target's:

```
mov eax, [esp + 4]      ; the code parameter read as a DWORD
push esi
cmp eax, 0xa
push edi
mov esi, ecx            ; this in ESI
```

The target's `M190`/`M638` sequence is reproduced too: `mov ecx, [0x7606f8]; lea edx, [esp+0x14]; push 0x75b23c; push edx; mov dword ptr [esp+0x18], 0; call M190; mov ecx, eax; call M638` — the candidate now emits the same arg-evaluation order, the zero store at the call, and the `Tech` copy through a stack temp.

**The `M120` model was corrected to the target's real return type.** The target's `M120` result is used without a sign extension (`lea eax, [eax + eax*4]` straight after the call), while the candidate's `short M120(Tech)` made VC5 emit `movsx eax, ax` first. Changing the model to return an `int` removed that instruction and matched the target's `lea`/`shl` threshold arithmetic (`+11` on the total).

Measured and reverted: handing `M638` the address of the **parameter** (`&event`) instead of the address of a local copy (`&ev`) — the candidate then emits `lea eax, [esp + 0x10]` where the target has `lea edx, [esp + 0x14]`, and the total fell (8,664 before the `M120` fix, 8,656 after), so the local-copy form was kept.

| member (object level) | before | after | linked report row (eq/compared, **first_difference**, **differing_bytes**) |
|---|---|---|---|
| `?DoEvent@TTechControlGroup` | 7/358 | **99/358 (+92)** | **107** / 410, fd **5** (was 0), differing 303 (was 400) |
| every other member | — | unchanged | unchanged |

Object total **8,585 → 8,677 / 19,290**; exact-member count unchanged at 98; no other member moved at all (checked member by member against the round-27 canonical build); zero regressions.

**Still open.** The four `?Initialize@T*` members were not transcribed this round — the work needed (the target's `push ebx; push ebp; push esi; mov esi,ecx; push edi` requires four callee-saved values live, and the body reads `this->field68_`, `this->field70_/0x72`, `this->field1c` and calls virtual slot `0x1cc`) did not fit in the round's window. `?CancelProject@TTechControlGroup` is unchanged at 276/349: the zero-register problem (the two-statement form puts the zero in EBX instead of EDI) was not addressed this round. `?DoEvent@TTechControlGroup`'s remaining gap is the register allocation (`this` in EDI instead of ESI, the threshold in ESI instead of EDI — a swap of two callee-saved registers) and the branch bodies past the `M638` sequence.

## Round 29 (null round — four experiments measured, all byte-identical or regressing and reverted; the module holds 98/123 and 8,677 unmasked bytes)

No forward move survived this round: every experiment was byte-identical or regressing and was reverted, so the candidate source is unchanged from round 28 and the canonical `ucgr-a`/`ucgr-b` objects and the evidence still stand (the end-of-round integrity check confirms the source compiles to the canonical `build-a` object). The module keeps **98/123 exact, 8,677/19,290 unmasked bytes**.

**`?GetBigPictureMaximum@TTechControlGroup` (38/48) — the closest member to closing, and the wall.** The candidate and the target are instruction-for-instruction identical except for the **final add**: the target does `mov ecx, eax; mov ax, word ptr [esi + 0x74]; add eax, ecx` (the quotient kept in ECX, `order_` loaded as a *word* into AX, a 32-bit add) while the candidate does `add ax, word ptr [esi + 0x74]` (a 16-bit add straight into AX). Three source shapes were measured:

| spelling | member | object total |
|---|---|---|
| `short r = order_ + cost / fieldaa_;` (shipped) | **38/48** | **8,677** |
| `short r = (short)(order_ + cost / fieldaa_);` | 38/48 (byte-identical) | 8,677 |
| `long r = order_ + cost / fieldaa_; return (short)r;` | 24/48 (`movsx edx, word ptr [esi+0x74]` + `add eax, edx`) | 8,663 |
| `int r = (unsigned short)order_ + cost / fieldaa_;` | 24/48 (`xor edx,edx` + `mov dx, word ptr [esi+0x74]`) | 8,663 |

None of the spellings produced the target's "quotient in ECX + word load into AX" shape: VC5 either folds `order_` into the 16-bit add (the shipped form) or sign/zero-extends it into a 32-bit register. The member stays 10 bytes short.

**`?DoEvent@TTechControlGroup` (99/358).** The remaining gap is the register allocation — the target keeps `this` in **ESI** and the threshold in **EDI**, the candidate keeps `this` in **EDI** and the threshold in **ESI** (a swap of two callee-saved registers, which also shifts the `push edi` past the `cmp eax,0xa` and every branch displacement after it). The threshold's type (`int` vs `long`) is byte-identical in VC5 and did not move the allocation.

**`?CancelProject@TTechControlGroup` (276/349).** Left untouched: the zero-register problem (the two-statement form puts the zero constant in EBX instead of EDI, which costs the two `mov […],edi` prologue bytes and flips the EH-state store from the immediate `mov byte ptr [esp+0x38],0` to the 3-byte `mov byte ptr [esp+0x38],bl`) had no new lever this round.

**The four `?Initialize@T*` bodies — the slot arithmetic that blocks them.** The target's bodies call virtual slot **115** (`call [eax + 0x1cc]`), but in the candidate's hierarchies the slot arithmetic is `TEventHandler` (30 virtuals) + `TView` (72) + `TControlGroup` (12) + `TTechControlGroup` (8), so slot 115 lands on `TTechControlGroup::DoPostCreate` and no two-argument method exists there. The vtables are among the 31 compared **data** rows (`??_7TControlGroup@@6B@` is 456 bytes and matches outside relocations), so the hierarchies cannot grow a virtual. The transcription therefore needs a **new stand-in class** with 115 dummy virtuals and the two-argument method at slot 115 (the pattern the module already uses for `TTechSibling`/`TTechViewChild`), plus the four callee-saved values live (`ESI` = `this`, `EBX`/`EBP` = zero constants, `EDI` = a value from `this`) — that did not fit the round's window.

## Round 30 (two `?Initialize@T*` bodies transcribed with slot-115 stand-ins — object total 8,677 → 8,713; 98/123 held)

**The slot-order lever was measured on every member with scoped `CStr255`s before anything was changed.** Reading the target's constructor slots (`lea ecx,[esp+X]; call <CStr255 ctor>`) against the candidate's:

| member | target's ctor slots | candidate's ctor slots | order |
|---|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0xc, 8, 4, 0 | descending = descending ✓ |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14 | 0x10, 0xc, 8, 4 | descending ✓ |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10 | 0x10, 0xc, 8, 4 | descending ✓ |
| `?Initialize@TTransportControlGroup` | **0x10, 0x14, 0x18 (ascending)** | 8, 4, 0 (descending) | ✗ mismatch |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 8, 4, 0x20 | same shape ✓ |
| `?UpdateTechInfo` | 0x18, 0x14 | 0xc, 8 | ✓ |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 4, 0 | ✓ |

**In this module VC5 always gives the first-declared local the HIGHEST slot**, so merely reversing the declaration order is byte-identical (measured: `ucgr-r30a`, no change at all) — the slot order can only be flipped by declaring the strings as an **array**, which is what `?Initialize@TTransportControlGroup` now does (`CStr255 strings[3];` → ascending slots ✓, the target's shape). The three separate locals with the reversed declaration measured **8,694** (worse), the array **8,713** ✓.

**Two bodies were transcribed with new slot-115 stand-ins.** The target's `Initialize` bodies call virtual slot **115** (`call [eax + 0x1cc]`), which in the candidate's hierarchies lands on `TTechControlGroup::DoPostCreate` (the vtables are among the 31 compared data rows, so the hierarchies cannot grow). Two new stand-in classes (`TSlot115View`, `TSlot115Group`) with 115 dummy virtuals and a two-argument method at slot 115 now model that call:

- `?Initialize@TTechControlGroup` — the target's `if (field68_) field68_->Slot115(0x929, 0);`, then `field70_ = 0; field72_ = 5000;` and `this->Slot115(tech, flag)`. The candidate emits the same instruction sequence (the `mov eax,[esp+0x28]` / `mov ecx,[esp+0x24]` argument loads, the two `mov word [esi+0x70/0x72]` stores and the `call [edx+0x1cc]`).
- `?Initialize@TTransportControlGroup` — the target's `field9c_ = value;` and `field68_->Slot115(value + 0xfa1, 0);`.

| member (object level) | before | after | linked report row (eq/compared, **first_difference**, **differing_bytes**) | object TOTAL |
|---|---|---|---|---|
| `?Initialize@TTechControlGroup` | 93/753 | **114/753 (+21)** | 81 / 801, fd 3, differing 720 | 8,677 → 8,698 |
| `?Initialize@TTransportControlGroup` | 127/1487 | **140/1487 (+13)** | 72 / 1527, fd 3, differing 1455 | 8,698 → 8,713 |
| `?CheckForOrderWarning@TProductionControlGroup` | 52/500 | 53/500 (+1, neighbour window) | 23 / 532, fd 3, differing 509 | 8,713 |
| `?UpdateTechInfo@TTechControlGroup` | 144/1490 | 145/1490 (+1, neighbour window) | 69 / 1530, fd 3, differing 1461 | 8,713 |

Object total **8,677 → 8,713 / 19,294**; exact-member count unchanged at 98; no member regressed.

**Still open in these two members:** the target's prologue pushes **three** callee-saved registers (`push ebx; push esi; mov esi,ecx; push edi` for `TTech`, plus `push ebp` for the others) and the candidate pushes one, so the four scoped strings still sit 12 bytes lower than the target's (`+0x10` vs `+0xc` …). The target's `EBX` holds a zero constant that is live **across** the four constructor calls (it is used by `cmp ecx, ebx`, `push ebx` and `mov word [esi+0x70], bx` afterwards), which is why VC5 keeps it in a register there; in the candidate the same zero is folded into immediates (`test ecx,ecx`, `push 0`, `mov word ptr [esi+0x70],0`). Reproducing it needs a zero that VC5 cannot fold away. The other two `Initialize` members (`@TTraining`, `@TProduction`) have the same four-constructor prologue but their bodies were not transcribed this round.

## Round 31 (two more `?Initialize@T*` bodies transcribed — object total 8,713 → 8,723; 98/123 held)

**The constructor-slot fingerprint (the durable inventory table).** For every member with scoped `CStr255` objects, the target's `lea ecx,[esp+X]; call <CStr255 ctor>` slots against the candidate's (the candidate's trailing entries are the destructors, which reuse the same slots):

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | — |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

Readings: the four `?Initialize@T*` members have the **same count** (four scoped strings) and the **same order** in both columns — the slot *numbers* differ only because the target's prologue pushes three or four callee-saved registers where the candidate pushes one or none (12-16 bytes of frame), and the target's `?Initialize@TProductionControlGroup`/`@TTrainingControlGroup` additionally show a **one-slot gap** inside the prologue (`0x18 → 0x10` and `0x1c → 0x14`), i.e. the target's frame holds two extra locals between the third and fourth string. `?SetAutoButtonState` and `?UpdateTechInfo` match in count and order (the offsets differ by the frame). `?CheckForOrderWarning` (target 0x30, 0x34) and `?DoEvent@TTransportAutoButton` (target **0x14, 0x14** — the same slot twice, i.e. two strings in sibling scopes) each show a **count** mismatch against the candidate, and `?DoEvent@TTechControlGroup` has no scoped strings on either side (its inventory is right; the remaining gap there is the register swap).

**Two more bodies were transcribed** (the same shape as `?Initialize@TTechControlGroup`): `?Initialize@TTrainingControlGroup` (the target's `field9c_ = value; fieldac_ = (short)value; fieldb0_ = city;` plus the `value - 11` dispatch chain) and `?Initialize@TProductionControlGroup` (the target's `field9c_ = value; fieldac_ = (short)value; fieldb0_ = city; fieldb8_ = 0x1d; fieldbe_ = 2;`).

| member (object level) | before | after | linked report row (eq/compared, **first_difference**, **differing_bytes**) | object TOTAL |
|---|---|---|---|---|
| `?Initialize@TTrainingControlGroup` | 136/1220 | **147/1220 (+11)** | 69 / 1272, fd 3, differing 1203 | 8,713 → 8,723 |
| `?Initialize@TProductionControlGroup` | 209/1904 | **210/1904 (+1)** | 93 / 1956, fd 3, differing 1863 | 8,723 |
| `?Initialize@TTechControlGroup` | 114/753 | 114/753 (unchanged) | 81 / 801, fd 3, differing 720 | 8,723 |

Object total **8,713 → 8,723 / 19,302**; exact-member count unchanged at 98; no member regressed.

**Measured and reverted:**
- `?CheckForOrderWarning@TProductionControlGroup` — the fingerprint says the target builds **two** strings and the candidate one, so a second scoped `CStr255` was added: its own row rose by 1 but the neighbour window (`?Initialize@TProductionControlGroup`'s window covers it) lost 2, i.e. **8,722** on the total → reverted.
- `?DoEvent@TTransportAutoButton` — the target's two strings share one slot (sibling scopes), so the candidate's string was moved into an `if`/`else` pair: **−9** on the member → reverted.
- The **EBX zero constant**: the target's `EBX` holds a zero that is live **across** the constructor calls (used later by `cmp ecx,ebx`, `push ebx`, `mov word [esi+0x70],bx`). A `const long zero = 0` is a *null-pointer constant*, so it is legal in the `field68_ != zero` comparison but VC5 folds it into immediates (`test ecx,ecx`, `push 0`, `mov word ptr [esi+0x70],0`); a non-const `long zero = 0` is **not** a null-pointer constant and the comparison does not compile (C2230), and `int zero = 0` fails the same way. The lever is therefore still open: it needs a zero that VC5 cannot fold *and* that compares equal to a null pointer constant.

## Round 32 (the named-locals-vs-inline lever on `?DoEvent@TTechControlGroup` — object total 8,723 → 8,780; 98/123 held)

**The round's forward move is the "named locals vs inline expressions" lever.** `?DoEvent@TTechControlGroup`'s candidate body carried two named locals (`TGreatPowerStub *gp`, `TCity *city`) for the great-power/city lookup, while the target evaluates that lookup inline (`movsx eax, word ptr [0x760710]; mov eax,[eax*4+0x7606a0]; test eax,eax; je …; mov ecx,[eax+0xb9c]; jmp …; xor ecx,ecx`). Replacing the two named locals with the inline expression changed VC5's allocation and moved the member **+57** bytes:

| | object TOTAL | exact count | `?DoEvent@TTechControlGroup` own window (object) | linked row | member LENGTH |
|---|---|---|---|---|---|
| before | 8,723 | 98 / 123 | 99 / 358, first diff 5, differing 400 | 107 / 410, first diff 5, differing 400 | — |
| after | **8,780** | 98 / 123 (no exact member lost) | **156 / 358**, first diff 5 | **165 / 410**, first diff 5, differing **245** | **changed** (the two named locals' frame slots are gone) |

**The one-slot gap in `?Initialize@TTrainingControlGroup` / `?Initialize@TProductionControlGroup` — what the "extra local" turned out to be.** The fingerprint showed the target's prologue strings at `0x24, 0x20, 0x1c, 0x14` (training) and `0x20, 0x1c, 0x18, 0x10` (production) against the candidate's four contiguous slots. Reading the target's disassembly at the hole slot settles it: the hole is **not** an unnamed local but a **fifth scoped `CStr255`, declared later in the body** — in `?Initialize@TProductionControlGroup` it is constructed at 0x4f7d78 (`lea ecx,[esp+0x14]; call 0x6a73f2`) and its address is then handed to `gSimMgr->GetString` (`lea edx,[esp+0x14]; push edx; …; call [eax+0x84]`); in `?Initialize@TTrainingControlGroup` the same shape appears at 0x4f9268 / 0x4f9292. So the target builds **five** scoped strings per member, the candidate four — a count difference, and the slot order follows the declaration order across the whole function (the later-declared string lands in the hole between the prologue's third and fourth).

**Constructor-slot fingerprint (unchanged from round 31 except where noted):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | — |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

**Measured and reverted / neutral-pending:**
- `?SetAutoButtonDisabled` — the fingerprint's count mismatch is real (the target builds three scoped strings, the candidate none) and the target also uses the found view for a two-argument virtual at slot 43. The variant (a `TSlot43` stand-in plus `FindSubView('ecaf')`, three scoped `CStr255` and the slot-43 call) is **length-changing**: its own window rises 39 → 43 (+4) but the neighbour `?SetAutoButtonState` loses 5 (its window absorbs the added bytes), so the total fell 8,780 → 8,779. Under the length-changing rule the variant is kept **neutral-pending** in `prepared/round32-setautobuttondisabled-slot43.md` with all three numbers rather than discarded; the exact-member count stays 98 either way.
- `?SetAutoButtonState` with the same slot-43 call: **−3** on its own window → reverted (length-changing).
- `?DoEvent@TTechControlGroup`: declaring the threshold before its assignment — byte-identical; the same inline expression in `?GetBigPictureMaximum@TTechControlGroup` — byte-identical (VC5 had already inlined it there).

**Still open.** `?DoEvent@TTechControlGroup`'s remaining gap is the register swap (the target keeps `this` in ESI and the threshold in EDI; the candidate keeps `this` in EDI and the threshold in ESI) and the branch bodies past the `M638` sequence. `?CancelProject@TTechControlGroup` is unchanged at 276/349 (the zero still lands in EBX in the two-statement form and in EDI in the nested form, and neither form wins on the total). The four `?Initialize@T*` members now match their prologue's shape but still differ in frame size (the target pushes three or four callee-saved registers where the candidate pushes one or none), and each of them needs the fifth scoped string and the EBX-liveness work.

## Round 33 (the neutral-pending auto-button variant becomes total-positive with both sites moving together — object total 8,780 → 8,781; 98/123 held)

**The fifth scoped string — reproduced, measured and rejected.** The target's `?Initialize@TProductionControlGroup` builds **three** more scoped strings deep in the body (`lea ecx,[esp+0x14]; call 0x6a73f2` at 0x4f7d78, then 0x3c and 0x38) and hands the first one's address to `gSimMgr->GetString(0xdef, 0x3b, str)`; `?Initialize@TTrainingControlGroup` shows the same shape (0x4f9268 / 0x4f9271 / 0x4f927e, `GetString(0xdef, 0x3b, str)` at 0x4f9292). The variant declared a fifth scoped `CStr255` in a nested scope whose address is passed to `GetString(0xdef, 0x3b, s5)` in both members. It **did** create the extra slot, but **not in the hole**: the candidate's nested-scope string landed at **+0x24** (a nested scope's local takes a slot *above* the enclosing scope's — which is exactly why the target's fifth string sits at +0x14, above the prologue's fourth at +0x10), and the members' own windows fell (training 147 → 118, production 210 → 184) with the total at 8,727. That is a genuine regression of the members' own windows, not a neighbour artefact, so the variant was **reverted** (not neutral-pending).

**The `?Initialize@T*` constructor-slot fingerprint, before and after (unchanged — the fifth-string variant was reverted):**

| member | target's ctor slots | candidate's slots (before) | candidate's slots (after) |
|---|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4 | unchanged |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4 | unchanged |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4 | unchanged |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | — (the array form) | unchanged |

**The accepted change: the round-32 neutral-pending variant, applied to BOTH auto-button members.** With the `TSlot43` stand-in (`FindSubView('ecaf')`, three scoped `CStr255`, and the found view used for the target's two-argument virtual at slot 43) on `?SetAutoButtonState` **and** `?SetAutoButtonDisabled` — the sites moving together — the variant is now **total-positive**:

| | object TOTAL | exact count | `?SetAutoButtonState` window (object) | `?SetAutoButtonDisabled` window (object) | linked rows | member LENGTH |
|---|---|---|---|---|---|---|
| before | 8,780 | 98 / 123 | 62 / 579, first diff 24, differing 517 | 39 / 444, first diff 0, differing 426 | 42 / 623 and 22 / 448 | — |
| after | **8,781** | **98 / 123** (no exact member lost) | 59 / 579, first diff 24 (−3, a window artefact of the neighbour's growth) | **43 / 448**, first diff 24 (**+4**) | **45 / 623** (+3) and **28 / 448** (+6) | **changed** (both members grew) |

The variant is length-changing, so the total is the noisy signal — but it is positive here, the exact-member count is unchanged, and **both members' linked rows improved** (+3 and +6). The earlier one-sided form (only `?SetAutoButtonDisabled`) measured 8,779 and was neutral-pending; with the sites moving together it is accepted.

**Still open.** `?SetAutoButtonState`'s prologue still misses the target's `push ebx; push ebp; mov ebp,[esp+0x20]; push esi; push edi` — the target keeps the view parameter in **EBP** and two further values live across the constructor calls, while the candidate keeps the view in ESI and only two registers pushed. `?DoEvent@TTechControlGroup`'s register swap (the target: `this` in ESI, the threshold in EDI) is unchanged, as is `?CancelProject@TTechControlGroup` (276/349, the zero still lands in EBX in the two-statement form and EDI in the nested form). `?UpdateTechInfo@TTechControlGroup` still builds two strings where the target builds five (three of them later in the body, one of them at the same slot as a prologue string — a sibling scope).

## Round 34 (null round — every experiment was byte-identical or a measured regression and was reverted; the module holds 98/123 and 8,781 unmasked bytes)

No forward move survived this round. Five experiments were measured on the current source; three were byte-identical and two regressed, so the candidate source is unchanged from round 33 and the canonical `ucgr-a`/`ucgr-b` objects and the evidence still stand (the end-of-round integrity check confirms the source compiles to the canonical `build-a` object). The module keeps **98/123 exact, 8,781/19,262 unmasked bytes**.

**The fifth scoped string — where the slot actually comes from.** The target's `?Initialize@TTrainingControlGroup` prologue builds four scoped strings at `+0x24, +0x20, +0x1c, +0x14` and its body builds three more (at `+0x18, +0x40, +0x3c`, the first of them handed to `gSimMgr->GetString(0xdef, 0x3b, str)`). The candidate's four strings sit at `+0x10, +0xc, +0x8, +0x4`. Two spellings of the fifth string were measured:

- **nested scope** (round 33): the new string's slot goes **above** the enclosing scope's (the candidate got `+0x24`, above all four) — which is the mechanism that puts the target's fifth string at `+0x14`, *above* the prologue's fourth at `+0x10` — but not in the target's *middle* position; the members' own windows fell (training 147 → 118, production 210 → 184), total 8,727 → reverted.
- **same level, interleaved** (this round, the declared-fourth form): VC5 did **not** keep the declaration order for the slots — the candidate's slots came out `+0x14, +0x10, +0xc, +0x4 (the fourth-declared), +0x8 (the fifth-declared)`, i.e. the interleaved string lands at the *low* end instead of between the third and fourth; the total fell to **8,715** → reverted.

So the target's interleaving (`+0x1c, [+0x18], +0x14`) is reproducible only if the extra string's slot is allocated between the enclosing scope's third and fourth locals — a placement this compiler does not produce for a same-level declaration, and produces for a nested scope only at the top of the frame.

**`?SetAutoButtonState`'s prologue — why the candidate pushes two registers and the target four.** The target's body uses all four callee-saved registers: `EBP` = the view parameter (live from the prologue to `mov ecx, [ebp + 0x20]`), `EDI` = the `'ecaf'` view found by `FindSubView`, `ESI` = the `'aut1'` view found by a second `FindSubView(0x61757431)` on `[view + 0x20]`, and `EBX` = a byte loaded late (`mov bl, byte ptr [esp + 0x30]`, tested before `call 0x40a470`). VC5 saves every callee-saved register a body uses, so the target's `push ebx; push ebp; mov ebp,[esp+0x24]; push esi; push edi` simply means its body touches all four; the candidate's stub body uses two (the view in ESI and the found view in EDI) and therefore pushes two. Reproducing the target's prologue needs the target's 623-byte body transcribed, not a lever.

**`?CancelProject@TTechControlGroup`'s zero.** A named zero used three times (the two stores, the comparison and the argument) was tried: **byte-identical** — VC5 still folds the comparison to `test eax,eax` and materialises the zero with `xor edi,edi` exactly as before, so the register choice is unchanged.

**`?DoEvent@TTechControlGroup`** — inlining the last named local (`cost`) instead of keeping it: **byte-identical** (VC5 had already inlined it); the register swap (the target: `this` in ESI and the threshold in EDI; the candidate: `this` in EDI and the threshold in ESI) is unchanged.

**`?GetBigPictureMaximum@TTechControlGroup` — the closest member to closing, and a real lead.** The "int copy of a short" lever produced the target's exact instruction shape for the first time: `mov ecx, eax; mov ax, word ptr [esi + 0x74]` (the quotient copied into ECX, `order_` loaded as a *word* into AX — the target's `mov ecx, eax; mov ax, word ptr [esi + 0x74]`), and the member's first difference moved from **50 to 22**. But the final add differs (`add ax, cx`, 16-bit, against the target's `add eax, ecx`, 32-bit), which leaves the tail one byte short and the member's own window **fell from 38 to 24** — so it was **reverted** (a worse own window, not a neutral-pending variant). The spelling that produces the 32-bit add (`int r = order_ + quotient;`) sign-extends instead (`movsx eax, word ptr [esi + 0x74]`), which is further from the target.

**A module switch was attempted and rolled back.** With three null rounds in a row on this module, the round looked at **UStatusViews** (`.local/m5/modules/ustatusviews/`, 12/15 exact, 1,622/2,301 unmasked bytes) whose three residuals are pure **register-allocation** differences — the same class as this module's `?DoEvent` — and applied the agenda's **named-global-local shape** (a named `TSimMgr *sim = gSimMgr;` used immediately before the `barIds_[i] = -1;` member assignment, at all three sites together). Two findings came out of it, both worth keeping:

- **The build flags matter and are easy to get wrong.** The module's `compile.sh <tag> [cl flags]` takes the flags as arguments, and the canonical object is built with **`/O2 /Ob2`**; a plain `./build.sh <tag>` compiles **with a frame pointer** (`55 8b ec` against the canonical `6a ff 68 …`), which changes every member's code and makes the whole comparison collapse. The drift checker uses the canonical flags ✓ and is the reliable gate.
- **The named-global-local shape is not universal.** At all three sites it *regressed* the module (1,622 → 1,467 unmasked bytes: `?CalcStandardGraph` 130 → 29, `?CalcCouncilGraph` 51 → 2, `?SwitchStatusMode` 215 → 210) — the opposite of the same lever's effect on this module's `?DoEvent`, where *inlining* the same lookup gained +57. The lever's direction depends on the member's own allocation pressure ✓.

The UStatusViews source was restored from its pre-edit snapshot ✓ and its drift check passes ✓ (`ustatusviews UStatusViews.obj OK`); **this module (UControlGroup) remains the active one** ✓ and its state is unchanged (8,783 ✓, 98/123 exact ✓).

**Constructor-slot fingerprint (unchanged — every experiment that touched it was reverted):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | — |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

## Round 35 (null round — the `?GetBigPictureMaximum` lead captured as neutral-pending; the module holds 98/123 and 8,781 unmasked bytes)

No forward move was shipped: the source is unchanged from round 33 (the drift check confirms it still compiles to the canonical `build-a` object) and the module keeps **98/123 exact, 8,781/19,262 unmasked bytes**. The round's output is the captured lead below plus the scope-graph matrix for the fifth string.

**THE LEAD — `?GetBigPictureMaximum@TTechControlGroup` (38/48).** The "int copy of a short" spelling

```c++
long cost = city->GetAvailableCost(0x1c);
short quotient = (short)(cost / fieldaa_);
short r = (short)(order_ + quotient);
```

reproduces the target's first three tail instructions **exactly** — `mov ecx, eax; mov ax, word ptr [esi + 0x74]` — and moves the member's **first difference from 50 to 22**. The remaining gap is the final add: the target's `add eax, ecx` is **32-bit**, the candidate's `add ax, cx` is 16-bit, so the member's tail is one byte out of step and its equal count falls (38 → 24) while the change is length-changing. Under the length-changing rule the variant is kept **neutral-pending** in `prepared/round35-getbigpicturemaximum-intcopy.md` with all three numbers (total 8,781 → 8,767, exact count 98/123 unchanged, own window 38/48 fd 50 → 24/48 fd 22, length changed) and the four alternative spellings already measured:

| spelling | emitted tail | verdict |
|---|---|---|
| `short r = order_ + cost / fieldaa_;` (shipped) | `add ax, word ptr [esi + 0x74]` | 16-bit add, fd 50 |
| `short quotient = (short)(…); short r = (short)(order_ + quotient);` | `mov ecx, eax; mov ax, word ptr [esi + 0x74]; add ax, cx` | **the target's first three instructions** ✓, fd 22 |
| `int r = order_ + quotient;` | `movsx eax, word ptr [esi + 0x74]` | sign-extends ✗ |
| `unsigned short word = (unsigned short)order_; int r = word + quotient;` | `xor edx, edx; mov dx, word ptr [esi + 0x74]; add eax, edx` | zero-extends into EDX ✗ |
| `int r = (int)(unsigned short)order_ + (int)quotient;` | `xor edx, edx; mov dx, …` | zero-extends into EDX ✗ |

**THE FIFTH STRING — the scope-graph matrix.** The target's `?Initialize@TTrainingControlGroup` builds four scoped strings at `+0x24, +0x20, +0x1c, +0x14` in the prologue and three more in the body (`+0x18, +0x40, +0x3c`, the first of them handed to `gSimMgr->GetString(0xdef, 0x3b, str)`), so the target's **fifth** string occupies the *middle* slot `+0x18` — between the prologue's third and fourth. Three scope graphs were measured (all reverted):

| shape | candidate's slots | object TOTAL |
|---|---|---|
| nested scope (round 33) | `+0x24` (the new string above all four) | 8,727 |
| same level, interleaved (round 34) | `+0x14, +0x10, +0xc, +0x4, +0x8` (the declaration order is *not* kept for the slots) | 8,715 |
| **outer fifth + four nested** (this round) | `+0x4` (the outer) then `+0x14, +0x10, +0xc, +0x8` (the nested four) | 8,736 |

None reproduces the target's middle placement: a nested scope's local is allocated **above** the enclosing scope's, and a same-level declaration does not keep the declaration order for the slots. The remaining untried shapes are the sibling-scope pairs (two scopes whose slots interleave) and a same-scope fifth whose *uses* are moved so the liveness differs.

**`?SetAutoButtonState`'s prologue — the body is the lever, confirmed.** The candidate's `TView` carries its virtual slot numbers as comments (`FindSubView` = 38 ✓, matching the target's `call [eax + 0x98]` ✓), and the target's prologue `push ebx; push ebp; mov ebp,[esp+0x24]; push esi; push edi` follows from its body touching four callee-saved registers (`EBP` = the view parameter, `EDI` = the `'ecaf'` view, `ESI` = the `'aut1'` view found by `FindSubView(0x61757431)` on `[view + 0x20]`, `EBX` = a byte loaded late and tested before `call 0x40a470`). VC5 saves every callee-saved register a body uses, so the candidate's stub body (two registers) pushes two; the prologue can only follow the 623-byte body.

**Other measurements (byte-identical, reverted):** a named zero used three times in `?CancelProject@TTechControlGroup`; the `cost` local inlined in `?DoEvent@TTechControlGroup`; the explicit `unsigned int` word cast in `?GetBigPictureMaximum`.

**Constructor-slot fingerprint (unchanged — every experiment that touched it was reverted):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | — |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

## Round 36 (null round — the 32-bit add stayed out of reach and every scope shape for the fifth string failed; the module holds 98/123 and 8,781 unmasked bytes)

No forward move was shipped: the source is unchanged from round 33 (the drift check — re-run after **every** revert this round, as the new rule requires — passes after each of the three reverts), and the module keeps **98/123 exact, 8,781/19,262 unmasked bytes**.

**`?GetBigPictureMaximum@TTechControlGroup` — the 32-bit add is still out of reach.** Three further operand shapes were measured on top of the round-35 lead (which is kept neutral-pending in `prepared/round35-getbigpicturemaximum-intcopy.md`):

| spelling | emitted tail | first difference | object TOTAL |
|---|---|---|---|
| `unsigned short quotient = (unsigned short)(cost / fieldaa_); unsigned short word = (unsigned short)order_; int r = quotient + word;` | `xor edx, edx; mov dx, word ptr [esi + 0x74]; and eax, 0xffff` | 22 | 8,767 |
| `int r = (int)(cost / fieldaa_) + (int)order_;` | `movsx edx, word ptr [esi + 0x74]; add eax, edx` | 22 | 8,767 |
| `unsigned int r = (unsigned short)order_ + (unsigned int)(cost / fieldaa_);` | `xor edx, edx; mov dx, word ptr [esi + 0x74]; add eax, edx` | 22 | 8,767 |

The shape that reproduces the target's first two tail instructions (`mov ecx, eax; mov ax, word ptr [esi + 0x74]`) is still only the round-35 one, whose final add is **16-bit** (`add ax, cx`); every shape that makes the add 32-bit has to extend the `order_` term first (`movsx` or `xor edx,edx; mov dx`), which the target does **not** have. The target's combination — a 16-bit load into AX followed by a 32-bit `add eax, ecx` — needs the sum's high half to be "don't care" (so the load can skip an extension) *and* the add to stay 32-bit; no C++ spelling of that has been found yet. The neutral-pending record stands with its three numbers.

**`?SetAutoButtonState` — the body transcription, first slice.** The target's then-branch was transcribed (the slot-0x1cc virtual `(0xbcd, 1)` plus the three `gSimMgr->GetString(0xdcc, 0x26 / 0x27 / 0x2a, …)` calls). The **register allocation moved but not in the target's direction**: the candidate now keeps the *view parameter* in **EDI** and the found view in **ESI**, where the target keeps the view in **EBP** and the found view in **EDI** — and the member's own window fell (59 → 48, first difference 24) with the total at 8,770 → reverted. The prologue still pushes two registers (`push esi; push edi`), not four: the four pushes follow from the *later* body (`EBX` = the byte loaded at `[esp+0x30]`, `ESI` = the `'aut1'` view from `FindSubView(0x61757431)` on `[view + 0x20]`, `EBP` = the view parameter), none of which the candidate's body touches yet.

**The fifth string's scope graph — four shapes, none places it in the middle:**

| shape | candidate's slots | object TOTAL |
|---|---|---|
| nested scope, whole body (round 33) | `+0x24` (above all four) | 8,727 |
| same level, interleaved (round 34) | `+0x14, +0x10, +0xc, +0x4, +0x8` (declaration order not kept) | 8,715 |
| outer fifth + four nested (round 35) | `+0x4` then `+0x14 … +0x8` | 8,736 |
| **nested scope between the third and fourth declarations** (this round) | `+0x14, +0x10, +0xc, +0x4` (the nested string at the low end) | 8,749 |

The rule that emerges: a nested scope's local is allocated **above** the enclosing scope's remaining locals, never between two of them — so the target's middle placement (`+0x1c, [+0x18], +0x14`) cannot be produced by a scope graph in this compiler and must come from something else (most likely a *same-scope* fifth string whose uses are far from its declaration, which is the one shape still untried).

**Constructor-slot fingerprint (unchanged — every experiment that touched it was reverted):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | — |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

## Round 37 (the aggregate form gives `?Initialize@TTransportControlGroup` the target's ascending slots — object total 8,781 → 8,783; 98/123 held)

**The accepted change: the three scoped strings of `?Initialize@TTransportControlGroup` as an aggregate.** The target's three prologue strings sit at **ascending** slots (`+0x10, +0x14, +0x18`) while this module's rule gives the first-declared local the **highest** slot — so three separate locals can never reproduce that order, and the array form (`CStr255 strings[3];`) produced a *loop* (one constructor call, no per-element slots at all). An **aggregate of three `CStr255` members** gives both: three individual constructor calls at **ascending** slots.

| member | before | after | linked row (eq/compared, **first_difference**, **differing_bytes**) | object TOTAL | exact count | LENGTH changed |
|---|---|---|---|---|---|---|
| `?Initialize@TTransportControlGroup` | 140/1487, fd 23 | **142/1487 (+2)**, fd 23 | 68 / 1527, fd 3, differing 1459 | 8,781 → **8,783** | 98 / 123 (unchanged, no exact member lost) | no (the member's length is unchanged) |

The candidate's constructor slots are now `0x4, 0x8, 0xc` — the target's `0x10, 0x14, 0x18` **in the same ascending order** ✓ (the absolute offsets still differ by the frame). No other member moved.

**The fifth string — the four shapes of the agenda, all measured, all reverted.** The agenda's "declared last at the same level" and the three companions were tried in `?Initialize@TTrainingControlGroup` (target `0x24, 0x20, 0x1c, 0x14, 0x18`):

| shape | candidate's ctor slots | own window | object TOTAL |
|---|---|---|---|
| (a) the four first, the **fifth declared last**, used later in the body | `0x14, 0x10, 0xc, 0x8` (the four) then `0x4` (the fifth) | 147 → 109 ✗ | 8,743 |
| (b) the same, the fifth's use inside an inner block | not reached (a) already regressed | — | — |
| (c) the four as an array + the fifth later | the array form compiles to a loop ✗ (no per-element slots) | — | — |
| (d) an intervening declaration so the fifth lands at `0x14` | not reached (a) already regressed | — | — |
| **the fifth in a sibling scope** (`?UpdateTechInfo`, whose target has `0x18` **twice**) | `0x10, 0xc, 0x8` then the sibling at `0x4` — a **fresh** slot, not a shared one ✗ | — | 8,763 |

So the target's middle placement (`0x1c, [0x18], 0x14`) is not produced by any scope graph: a nested scope's local goes above the enclosing scope's remaining locals, a sibling scope gets a fresh slot, and a same-level declaration keeps the descending order. The one shape still untried is a **same-scope** fifth whose *uses* are far from its declaration.

**`?SetAutoButtonState` — the body transcription.** The round-36 slice (the slot-0x1cc virtual `(0xbcd, 1)` and the three `gSimMgr->GetString(0xdcc, 0x26 / 0x27 / 0x2a, …)` calls) moved the register allocation the **wrong** way — the candidate kept the view parameter in **EDI** and the found view in **ESI**, where the target keeps the view in **EBP** and the found view in **EDI** — and its own window fell (59 → 48), so it was reverted. The remaining pieces of the target's body (the second `FindSubView(0x61757431)` on `[view + 0x20]` giving **ESI**, the byte loaded late at `[esp + 0x30]` giving **EBX**, and the `call 0x40a470`) are what make the prologue grow from two pushes to the target's four (`push ebx; push ebp; mov ebp,[esp+0x24]; push esi; push edi`) — the view parameter reaches **EBP** only once **EBX** is taken by the byte ✓.

**Constructor-slot fingerprint (the `?Initialize@TTransportControlGroup` row changed — the aggregate ✓):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | 0x4, 0x8, 0xc (ascending ✓) |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

## Round 38 (null round — the aggregate reproduces the target's slot *pattern* but not its offsets; the module holds 98/123 and 8,783 unmasked bytes)

No forward move was shipped: the source is unchanged from round 37 (the drift check passes ✓ and was re-run after each of the two reverts ✓), and the module keeps **98/123 exact, 8,783/19,258 unmasked bytes**.

**THE AGGREGATE ON THE FIFTH STRING — the pattern matches, the offsets do not.** The round-37 lever (an aggregate's members get per-member constructor calls at **ascending** slots, where separate locals descend) was applied to the fifth string of `?Initialize@TTrainingControlGroup`: the target's list is `0x24, 0x20, 0x1c, 0x14, 0x18` — i.e. **three separate locals descending** followed by a **pair ascending** ✓ — so the candidate was written as three separate locals plus a two-string aggregate (`TTwoStrings { CStr255 fourth; CStr255 fifth; };`). The resulting candidate list is `0xc, 0x8, 0x4` (the three, descending ✓) then `0x10, 0x14` (the pair, ascending ✓) — **the same pattern as the target, shifted by the frame** ✓. The score still fell (the member's own window 147 → 108, the total 8,783 → 8,744) because the target's absolute offsets (`0x24 … 0x14`) depend on its four callee-saved pushes, which the candidate's stub body does not have → the variant was reverted (a worse own window, so not neutral-pending).

**`?SetAutoButtonState` — the body transcription, second slice.** The target's body was transcribed further: the two arms (the slot-0x1cc virtual with `0xbcd` / `0xbcc` and three `gSimMgr->GetString(0xdcc, 0x26/0x27/0x2a` / `0x28/0x29/0x2b, …)` calls each), the second `FindSubView(0x61757431)` on the view's `superview_` (the candidate's `TView::superview_` is at **0x20** ✓ — exactly the target's `[ebp + 0x20]` ✓) and a byte flag read late. The **prologue did not grow**: the candidate still pushes `esi`/`edi` and keeps the view parameter in **EDI** with the found view in **ESI**, where the target has **EBP** (the view parameter), **EDI** (the `'ecaf'` view), **ESI** (the `'aut1'` view) and **EBX** (the byte). The reason is visible in the code: the byte flag was a copy of the parameter `a`, so VC5 re-materialised it late and never needed a register for it (the target's `mov bl, byte ptr [esp + 0x30]` reads a **frame slot**, i.e. the target's byte was *spilled*, not register-held). The score fell (the member's own window 59 → 48, the total 8,783 → 8,755) → reverted.

**What the four callee-saved registers need.** The target's `push ebx; push ebp; mov ebp,[esp+0x24]; push esi; push edi` follows from a body that keeps **four** values live across the constructor calls — the view parameter (EBP), the `'ecaf'` view (EDI), the `'aut1'` view (ESI) and the byte (EBX). The candidate's body keeps two (the view parameter in EDI, the found view in ESI) — one register short, because the byte flag is derived from a parameter and is therefore re-derivable at its use. Reproducing the prologue therefore needs a byte whose value **cannot** be recomputed late (the target's lives in a frame slot, so it was written early and read late).

**Constructor-slot fingerprint (unchanged — every experiment that touched it was reverted):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | 0x4, 0x8, 0xc (ascending ✓, the aggregate) |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

## Round 39 (null round — the byte flag reached a frame slot and the prologue grew to three pushes, but the fourth (EBP) needs the body's last call; the module holds 98/123 and 8,783 unmasked bytes)

No forward move was shipped: the source is unchanged from round 37 (the drift check passes ✓, re-run after the revert ✓), and the module keeps **98/123 exact, 8,783/19,258 unmasked bytes**. A source snapshot was taken before every edit this round (`/tmp/opencode/probe_ucgr_snap_r39/`), and the round's revert restored from it ✓.

**`?SetAutoButtonState` — the byte flag got a frame slot and the prologue grew to three pushes ✓ (the fourth is still missing).** The round-38 analysis said the target's `mov bl, byte ptr [esp + 0x30]` reads a **frame slot**, so the byte cannot be re-materialised late; giving the flag a frame slot (its address taken) and reading it back late reproduced that shape:

| variant | prologue | own window | object TOTAL |
|---|---|---|---|
| shipped | `push esi; push edi` (the view in EDI) | 59 / 579, fd 24 | 8,783 |
| the byte flag with a frame slot | **`push ebx; push esi; push edi`** ✓ — EBX now carries the byte ✓ | — | 8,769 |
| + the target's `call 0x40a470` (a five-argument stand-in) so the 'aut1' view survives a call | still `push ebx; push esi; push edi` — **no EBP** ✗ | 41 / 579, fd **25** (backward ✗) | 8,765 |

So the fourth push (and with it the view parameter in **EBP**) still needs one more value live across the calls: the target's **ESI** carries the `'aut1'` view from the second `FindSubView(0x61757431)`, and in the candidate that view is created *after* the string constructions and used immediately, so it never needs a callee-saved register. The target creates it and then calls `0x40a470` before using it — the stand-in was added on that reading, but the candidate still kept the 'aut1' view in a volatile register (the call's argument) instead of a callee-saved one, and the member's own window fell (59 → 41, first difference moved **backward** 24 → 25) ⇒ reverted.

**`?GetBigPictureMaximum@TTechControlGroup` — the lead stays neutral-pending.** The "16-bit value read in place" family was not attempted in a new form: the candidate's `order_` **is** a `short` member read in place already (the shipped form emits `add ax, word ptr [esi + 0x74]` ✓ — the member's own access ✓), and every spelling that widens the sum to 32 bits first extends that member (`movsx edx, …` or `xor edx,edx; mov dx, …`) ✗ — which the target does not have. The target's `mov ax, word ptr [esi + 0x74]` with no extension next to a 32-bit `add eax, ecx` therefore requires the *sum* to be truncated while the *add* stays 32-bit — a combination no spelling has produced so far ✓ (recorded in `prepared/round35-getbigpicturemaximum-intcopy.md` ✓).

**The single-exit `result` lever — nothing to bite on in this module.** Scanning every target for a result zeroing (`xor eax,eax`) **before** the first branch gives: the four file-scope initialisers (`_$E180`, `_$E183`, `_$E186`, `_$E189`), `?IsGroupAvailable@TControlGroup`, `??8Tech@@QBEDV0@@Q` and the six class constructors — **all of them already match exactly outside relocations** ✓ — plus the `CreateObject` factories, whose candidate bodies are **byte-identical to the target** (`?CreateObject@TTechFlagView` compares 66/66 unmasked bytes ✓) and differ only in the relocation-masked scope-table immediate ✓. So the lever's members are already closed here ✓.

**The aggregate pair remains banked-ready** (it reproduces the target's slot pattern — three descending locals plus an ascending pair — and ships when the four callee-saved pushes give the frame) ✓.

**Constructor-slot fingerprint (unchanged — every experiment that touched it was reverted):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | 0x4, 0x8, 0xc (ascending ✓, the aggregate) |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

## Round 40 (null round — the 'aut1' view still did not reach ESI, so the prologue stayed at three pushes; the module holds 98/123 and 8,783 unmasked bytes)

No forward move was shipped: the source is unchanged from round 37 (the drift check passes ✓, re-run after the revert ✓), and the module keeps **98/123 exact, 8,783/19,258 unmasked bytes**.

**`?SetAutoButtonState` — the 'aut1' view used after the call did not reach ESI.** The target's ESI carries the `'aut1'` view (`mov esi, eax` right after its `FindSubView(0x61757431)`) and **uses it after** the `call 0x40a470` (`mov edx, [esi]`), so it must survive that call ✓. The candidate was rewritten accordingly: the byte flag kept in a frame slot (its address taken, read back late ✓), the two arms (the slot-0x1cc virtual with `0xbcd`/`0xbcc` and the three `GetString` calls each), the `'aut1'` view found on `b->superview_` (the candidate's `TView::superview_` is at **0x20** ✓ = the target's `[ebp + 0x20]` ✓), the target's five-argument `call 0x40a470` modelled by a stand-in, and the `'aut1'` view **used after** that call. The result: the prologue still shows **`push ebx; push esi; push edi`** — the byte took **EBX** ✓ but the `'aut1'` view stayed in a volatile register and the view parameter stayed in **EDI** ✗ — and the member's own window fell (59 → 41, the total 8,783 → 8,765) ⇒ reverted.

What the target's allocation order implies: **EBX** (the byte), **EBP** (the view parameter), **ESI** (the `'aut1'` view), **EDI** (the `'ecaf'` view) ✓ — the candidate gets EBX and EDI right but the middle two wrong, i.e. it is one register short because the `'ecaf'` view and the view parameter both stay live in the same two slots. The remaining piece is the target's `mov ecx, [ebp + 0x20]` — the view parameter read **through EBP** ✓ — which implies the view parameter is copied to a **frame slot** early (as the byte is ✓) and EBP then holds that slot's value.

**The aggregate pair is still banked-ready** ✓ — it reproduces the target's slot *pattern* ✓ and ships once the frame carries the four pushes ✓.

**`?GetBigPictureMaximum@TTechControlGroup` is a wall** ✓ (recorded in `prepared/round35-getbigpicturemaximum-intcopy.md` ✓ — not re-attempted ✓). **The single-exit `result` lever is exhausted here** ✓ (every member it would apply to is already exact ✓ — not re-scanned ✓).

**Constructor-slot fingerprint (unchanged — every experiment that touched it was reverted):**

| member | target's ctor slots | candidate's slots |
|---|---|---|
| `?Initialize@TTechControlGroup` | 0x18, 0x14, 0x10, 0xc | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTrainingControlGroup` | 0x24, 0x20, 0x1c, 0x14, 0x18, 0x40, 0x3c, 0x3c, 0x3c | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TProductionControlGroup` | 0x20, 0x1c, 0x18, 0x10, 0x14, 0x3c, 0x38, 0x38, 0x38, 0x38, 0x38 | 0x10, 0xc, 0x8, 0x4, 0x4, 0x8, 0xc, 0x10 |
| `?Initialize@TTransportControlGroup` | 0x10, 0x14, 0x18, 0x34, 0x1c, 0x34 | 0x4, 0x8, 0xc (ascending ✓, the aggregate) |
| `?SetAutoButtonState` | 0x14, 0x10, 0x2c | 0x8, 0x4, 0x20, 0x20, 0x4, 0x8 |
| `?SetAutoButtonDisabled` | 0x14, 0x10, 0x28 | — |
| `?UpdateTechInfo@TTechControlGroup` | 0x18, 0x14, 0x18, 0x44, 0x40 | 0xc, 0x8, 0x4, 0x8 |
| `?CheckForOrderWarning@TProductionControlGroup` | 0x30, 0x34 | 0xc, 0x8 |
| `?DoEvent@TTransportAutoButton` | 0x14, 0x14 | 0x4, 0x0 |
| `?DoEvent@TTechControlGroup` | — | — |

## Round 41 (null round — the `DoPostCreate` rect-copy coloring and the `Initialize` zero-register lever both measured to their walls; the module holds 98/123 and 8,783 unmasked bytes)

No forward move was shipped: every experiment was byte-identical or regressing and was reverted, so the candidate source is unchanged from round 37 (the drift check passes at round start, after every revert, and twice at the end ✓), and the canonical `ucgr-a`/`ucgr-b` objects and the evidence still stand. The module keeps **98/123 exact, 8,783/19,258 unmasked bytes**. The round's value is the completed measurement of two levers and a precise body map for `?UpdateTechInfo` (below). Source snapshots were taken before every edit (`/tmp/opencode/ucgr/snap-0` = the shipped state, `snap-1`), every revert was restored from `snap-0` and verified by `diff -r` ✓. Z.ai quota checked before starting (89 % headroom) ✓.

**`?DoPostCreate@TTechControlGroup` (127/581; linked row 133/621, fd 12, differing 488) — the whole remaining divergence is the two rect-copy blocks.** A fresh instruction-level diff of the candidate object against the target (0x4fa690) shows every byte of the member outside those two blocks already matches instruction-for-instruction (the candidate is 48 bytes longer = the two blocks' difference; the tail from `'glaF'` on is identical, store order included). The target's block (0x4fa6ec..0x4fa72c, both buttons):

```
mov eax,[esi+0x80]      ; ONE base load        xor ecx,ecx / xor edx,edx  ; FRESH zeros
push 0x636e636c (hoisted)mov edi,[eax+0x34]    ; extents through the base,
mov edi,[eax+0x34]       mov ebp,[eax+0x38]    ;   in CALLEE-SAVED regs
mov ebp,[eax+0x38]      add eax,0x8c           ; the base ADVANCES to &rect_
add eax,0x8c            mov [eax],ecx … [eax+0xc],ebp
4 stores (ecx/edx/edi/ebp)
```

ECX holds the zero across **both** buttons' left-stores and EDX across both top-stores. The candidate reloads `[esi+0x80]` per store, stores the zeros from EBX, and loads the extents at their store positions into volatile registers. Four shapes were measured this round:

| shape | own window (object) | object TOTAL | verdict |
|---|---|---|---|
| shipped (field-direct + named zeros, `ucgr-a`) | 127 / 581 | 8,783 | best |
| D1 extents-first into named longs, plain zero stores (ucgr-r41b) | 124 / 581 | 8,780 | reverted (−3) |
| D3 `TControlGroupButton &rb = *field80_` reference binding (ucgr-r41c) | 111 / 577 | 8,767 | reverted (−16, length-changing +4) |
| D4 D3 + the extents declared first (ucgr-r41d) | 111 / 577 | 8,767 | reverted (byte-identical to D3) |

D3/D4 got the *structure* right — one base load, no reloads, the extents read through the same register — but not the *coloring*: VC5 still put the extents in volatile ECX/EDX, the zeros in EBX, and baked `0x8c..` displacements into the stores instead of advancing the base. The target's homes are exactly inverted (zeros in fresh volatile registers, extents in callee-saved, base advanced). That inversion — callee-saved vs volatile for two values neither of which is live across the call that ends the block — is the round-12 callee-saved/scratch coloring wall applied to this block; the reference-alias trick (§8) reaches the single-base shape but cannot flip the coloring. **Wall recorded: the rect-copy block's coloring is not reachable from any of the four source shapes measured (shipped, D1, D3, D4); do not re-attempt without a new mechanism.** (The round-14 note's "candidate body is 40 bytes shorter" is corrected here: 581 is 621 − 40 *relocation* bytes; the candidate body is 48 bytes *longer*, all of it the two blocks.)

**`?Initialize@TTechControlGroup` (114/753; linked row 81/801, fd 3, differing 720) — the literal-zero fold is now fully measured, and the one non-folding zero form is a body-dependent length change.** The target's prologue (0x4fa9a0): EH frame, `sub esp,0x10`, `push ebx; push esi; mov esi,ecx; push edi`, then **`xor ebx,ebx` immediately after the first `CStr255` ctor**, the **first EH state store as a dword through EBX** (`mov [esp+0x24],ebx`, between ctor 1 and 2; the later state stores are byte immediates), `cmp ecx,ebx` for the `field68_` guard, `push ebx` for the slot-115 argument, `mov word [esi+0x70],bx`. Measured:

| form | own window | object TOTAL | verdict |
|---|---|---|---|
| `const long zero = 0` (round 31's form, shipped) | 114 / 753 | 8,783 | best |
| **non-const `long zero = 0` + `(TStaticText *)` cast** (ucgr-r41e — completes round 31's pair) | 114 / 753 (byte-identical) | 8,783 | no change: `test ecx,ecx` / `push 0` / `mov word [esi+0x70],0` — folded |
| **`long zero = gZeroInit`** (extern `long gZeroInit` defined in host.cpp; ucgr-r41f) | **79 / 749** | 8,748 | reverted (−35, length-changing +6) |

The global-load form **does** defeat the fold — it emitted `mov edi,ds:0x0; cmp ecx,edi; push edi` — but VC5 homed it in **EDI** (the target's is EBX), materialised it at its definition point (after the four ctors, where the target's `xor ebx,ebx` sits after ctor 1 so the first state store goes through it), left the state stores as immediates, and the six added bytes shifted the rest of the member (−35). **Wall recorded, with the path visible: the zero lever needs (a) the definition between `s1` and `s2` so `xor` and the first state store land at the target's positions, and (b) the EBX home — which plausibly requires the body's own EDI use (the target's body takes `edi` for `[esi+0x1c]` at 0x4faa29 and `lea edi,[esi+0xa4]` at 0x4faaa4) — i.e. the body transcription comes first, then the zero lever lands.** The `gZeroInit` extern additions to `decls.h`/`host.cpp` were reverted with the source.

**`?UpdateTechInfo@TTechControlGroup` (145/1490; linked row 69/1530, fd 3, differing 1461) — the "0x18 twice" mystery is dead-slot reuse, and the audited body map is below (no source change this round).** The target's five ctor calls (0x4fae60..0x4fb450) are:

| # | site | slot | ctor |
|---|---|---|---|
| 1 | 0x4fae83 | 0x18 | PBD (0x6a75ab, from `""`) |
| 2 | 0x4fae93 | 0x14 | PBD |
| 3 | 0x4fb0f2 | **0x18** | **default (0x6a73f2)** — s1's slot REUSED after its last use |
| 4 | 0x4fb0fb | 0x44 | default |
| 5 | 0x4fb109 | 0x40 | default |

So the target's third string shares slot 0x18 with the first **because the first string is dead by 0x4fb0f2**, not because of a scope graph — which is why every sibling/nested/interleaved scope experiment of rounds 33–37 produced fresh slots. Slot reuse follows from the *body* (s1's last use before ctor 3): transcription-first, like `Initialize`. The audited semantic map for the first transcription chunk (0x4faeb3..0x4fb112):

- Prologue: `sub esp,0x20`; `push ebx; push ebp; push esi; mov esi,ecx; push edi`; `xor ebp,ebp` **after ctor 1** (the same register-held-zero lever as `Initialize`, in EBP: the first state store `mov [esp+0x3c],ebp` goes through it, and the `field80_` guard is `cmp eax,ebp`, not `test`).
- Guard 1: `field80_` (`cmp eax,ebp; je 0x4fb410` exit).
- Guard 2: `edi = [esp+0x40]` (the `tech` reference, arg 1); a `TechId` temp is built **in the outgoing slot** from `gTech75b23c`'s value (`mov ecx,[0x75b23c]; mov [eax],ecx` with the EH ESP-save); `tech != gTech75b23c` resolves through the out-of-line `operator!=` (thunk 0x4028f6 — the UpdateGPFlags/DoEvent spelling); `test al,al; je 0x4fb23d` (equal → the 0x4fb23d path).
- Body head: `tech_ = tech`'s first dword (`mov edx,[edi]; mov [esi+0xa4],edx` — **a single 4-byte store**, so the copy width is 4; audit this against `Tech`'s size before writing); `push edi` then `gUnk7606f8->M190()->M?(tech-ref)` (0x407f0e / 0x409de0); the result byte in BL; `fieldc4_`, `fieldc8_`, `fieldb0_` Show/ViewEnable pairs with `push ebp`-held zeros and `push 1`; then the string-id arithmetic `neg bl; sbb ebx,ebx; and ebx,3; add ebx,0x2b6b` and `H658910(fieldb8_, …)`; the region 0x4faf9c..0x4fb0f1 (`lea ecx,[esp+0x10/0x20/0x18/0x40]`, a GetString chain) precedes ctor 3.

The shipped candidate body (`CStr255 s1(""); CStr255 s2(""); if (field80_) tech_ = tech;`) is a partial: the audited shape is `if (field80_) { if (tech != gTech75b23c) { tech_ = tech; … } }`. Writing the guard alone would not move bytes (the region is misaligned until the body's call sequence is transcribed), so the guard-plus-body-head is the next round's first chunk, followed by the zero-in-EBP lever (definition between the two PBD strings, same mechanism as `Initialize`'s).

**Measurements summary (all three numbers per experiment):**

| tag | change | object total | exact | member window | verdict |
|---|---|---|---|---|---|
| `ucgr-a` (canonical) | — | 8,783 / 19,258 | 98/123 | DPC 127/581, INIT 114/753, UTI 145/1490 | — |
| `ucgr-r41b` | DPC D1 | 8,780 | 98/123 | DPC 124/581 | reverted |
| `ucgr-r41c` | DPC D3 | 8,767 | 98/123 | DPC 111/577 | reverted |
| `ucgr-r41d` | DPC D4 | 8,767 | 98/123 | DPC 111/577 | reverted |
| `ucgr-r41e` | INIT non-const zero | 8,783 | 98/123 | INIT 114/753 | byte-identical, not kept |
| `ucgr-r41f` | INIT global zero | 8,748 | 98/123 | INIT 79/749 | reverted |

No exact member moved in any experiment (checked against the canonical evidence each time). **Drift checks: OK at round start (`ucgr-r41a`), OK after each of the three reverts, OK twice at the end (`ucgr-r41z1`, `ucgr-r41z2`) — all six `ucontrolgroup UControlGroup.obj OK`.** The canonical evidence (`ucgr-a.json`/`ucgr-b.json`, digests: object `57edd2a8…`, module identity `7d62fcfb…`) is unchanged and still matches the source on disk.

## Round 42 (the Round-41 queue executed: `?UpdateTechInfo` and `?Initialize` bodies transcribed — object total 8,783 → 9,575 unmasked bytes; `UpdateTechInfo` 144 → 887, `Initialize` 114 → 163; 98/123 held)

The round shipped the transcription-first plan Round 41 ended with. Both members' bodies (paths, loops, exit) were transcribed from the target disassembly into faithful C++ with audited call shapes, and **the zero-in-register levers of Round 41 landed by themselves once the bodies existed**: `?UpdateTechInfo` materialised `xor ebp,ebp` after ctor 1 with the first state store through EBP and the `field80_` guard as `cmp eax,ebp`; `?Initialize` materialised `xor ebx,ebx` after ctor 1 with the state store, the `field68_` guard (`cmp ecx,ebx`), the Slot115 argument, and the 16-bit `field70_` store through EBX — exactly Round 41's "the body transcription comes first, then the zero lever lands". No scope tricks were needed: the ctor slots fell out of the body (t3 at +0x18 above s1/s2, t4/t5 in the dead parameter slots +0x44/+0x40 — the parameter-slot reuse the target shows, reproduced).

**Accepted change (the shipped source):**

| member | before (object) | after (object) | linked row (eq/compared, fd, differing, **built length vs target**) | object TOTAL | exact count |
|---|---|---|---|---|---|
| `?UpdateTechInfo@TTechControlGroup` | 144/1490 | **887/1234 (+743)** | **944**/1530, fd 3, differing 586 (was 70/1460), **built 1529 = target 1529 ✓ length now exact** | 8,783 → **9,575**/18,914 | 98/123 (no exact member lost) |
| `?Initialize@TTechControlGroup` | 114/753 | **163/665 (+49)** | **178**/801, fd 3, differing 623 (was 81/720), **built 801 = target+1 (+1 byte)** | | |
| all other 121 code members | — | unchanged | 0 regressions (verified per-member against the pre-round object) | | |
| 31 data rows | 308/308 | 308/308 ✓ | unchanged | | |

**Measurements summary (all three numbers per experiment; source hash before/after every build; revert restores verified by `diff -r`):**

| tag | change | object total | exact | member windows | verdict |
|---|---|---|---|---|---|
| `ucgr-r42a` | first full transcription (both paths + exit + dtors; id as `3*(res!=0)`; Show args unswapped; `int eq`) | 8,811 | 98/123 | UTI 241/1238, INIT 45/665 | superseded |
| `ucgr-r42b` | + Show/ViewEnable argument order (first push = arg2), `char eq/less` with if/else, `flag3c_` for +0x3c, `H6a7856` __stdcall, `GetTechNameIndex` → int | 8,930 | 98/123 | UTI 242/1237, INIT 163/665 | superseded |
| `ucgr-r42c` | + `t3out` as raw `long` (kills the zero-init the target eliminates), path-B string roles swapped (s1 for the GetString/Slot115 pair, s2 for GetString/H658df0) | 9,108 | 98/123 | UTI 420/1234, INIT 163/665 | superseded |
| `ucgr-r42d` | + `id = 0x2b6b + ((-res) & 3)` (the neg/and/add family), a second zero variable for the late 0-uses, branchy `if/else` M53e540 calls | **9,575** | 98/123 | **UTI 887**/1234, INIT 163/665 | **ACCEPTED** |
| `ucgr-r42e` | id spelled `0x2b6b + ((-(res != 0)) & 3)` (+ zero2 = gZeroInit) | 8,932 | 98/123 | UTI 243/1234 | reverted (−643; the bool negation cascades through the whole allocation) |
| `ucgr-r42g` | zero2 = `gZeroInit` global load alone | 8,911 | 98/123 | UTI 222/1234 | reverted (−664; the `mov ebx,ds:` displaces EBX from the id chain and the cascade loses everything) |
| `ucgr-r42i` | id spelled `0x2b6b + (res ? 3 : 0)` | 9,168 | 98/123 | UTI 480/1234 | reverted (−407) |
| `ucgr-r42f`/`h`/`j` | reproduce the accepted state after each revert | 9,575 | 98/123 | UTI 887, INIT 163 | shipped |

**Audit verdicts.** The transcribed control flow, call sequence, argument counts/orders and the field writes are CLEARED — each is read from the target disassembly (the Show/ViewEnable pairs, the two `GetString`/`Slot115` chains, `H658910` calls with their interleaved `xor ebx,ebx`, the `H658df0`/`H658d30` by-value-string calls with the copy built in the argument slot, the `M120(tech)*100 → fieldaa_ == 0 → 100` chain, `SetOrder((short)flag, 1)`, the path-B `SetOrder(0,1)`/`order_ = -1` reset, both 4-iteration `M637c30` count loops with the shared `Tech t2` initialised from `id`/`zero` respectively, the `UpdateGPFlags(tech_, fieldcc_)` exit, the reversed dtor order). The new stand-ins' BODIES are still-a-guess (recorded; only their call shapes are audited): `TUnk63c190::M638a50/M637150/M636300` (thunks 0x409de0/0x40287e/0x4038e6), `TUnk75a664::M53e4d0/M53e500/M53e540` (0x4041f1/0x4054e3/0x40158c), the free helpers `H6a7856` (cdecl-by-value return through the hidden retbuf in the dead +0x40 param slot — reproduced ✓), `H658df0`/`H658d30` (0x4011a4/0x40515a), and `TSlot117Button::MakeGroupAvailable` (the slot-0x1d4 two-argument call on the buttons; one-argument at Initialize's site via the default argument).

**Walls recorded this round (do not re-attempt without a new mechanism):**

1. **The late EBX-zero re-materialisation is unreachable.** The target zeroes EBX *again* at 0x4fb015 (after `id`'s last push) and pushes it for the three late 0-arguments, the 16-bit `cmp ax,bx` and the `cmp WORD [edx+0x70],bx`. A `long zero2 = 0` variable folds (push-immediate/test); a `gZeroInit` global load lands in EBX but displaces the id chain and the whole allocation collapses (r42g, −664). Measured three ways; the folded form (r42d) is the best reachable state.
2. **The `neg bl; sbb ebx,ebx` id shape is unreachable.** `0x2b6b + ((-res) & 3)` gives `neg ebx/and/add` (8 bytes vs the target's 10); every spelling that should produce the byte-negation (`(-(res != 0)) & 3`, the ternary) cascades through the register allocation and loses 400–650 bytes (r42e/r42i). Six bytes of residual.
3. **Small scheduler residuals** (unchanged across the last four builds): the operator!= temp's EH-ESP-save lands in the frame slot +0x24 instead of the target's +0x20; the `Tech tx` store is hoisted before the argument pushes instead of interleaved; a few callee-saved/volatile register choices in the `H6a7856` chain (edx/eax swaps) and Initialize's `sub edi`/push interleave, `setl cl` vs `setl al`, and one early `push ebx` in the slot-117 region.

**Builds and evidence.** Canonical builds `ucgr-r42fa`/`ucgr-r42fb` → `build-a/`/`build-b/` (a==b summaries identical; digests: object `910b83de…`/`ee14b25c…`, build `4890d1d1…`/`649ddd73…`, module identity `7d62fcfb…` unchanged). Evidence regenerated into `.local/evidence/modules/ucgr-{a,b}.json` (+public, + the reports folders — one report per member, 154 files each: 123 code + 31 data) with `tools/module_evidence.py --pad 16` (target/members/object/build/map). **Drift checks: OK at round start (`ucgr-r42drift0`) and OK twice at the end (`ucgr-r42z1`, `ucgr-r42z2`)** — three `ucontrolgroup UControlGroup.obj OK`. The two experimental regressions (r42e/r42g/r42i) were each reverted from the round's snapshots (`/tmp/opencode/ucgr/snap-2`) and re-verified by rebuild.

## Round 43 (REPEAT round: the Initialize semantics correction shipped — `MakeGroupAvailable(1, 1)`; the one-extra-byte lead decoded; UpdateTechInfo verified at its wall; object total 9,575 → 9,565 (−10, the honest cost of correct semantics); 98/123 held)

The round executed the tail-cleanup scope. The headline finding is a **semantics correction**, not a byte win: the candidate's `?Initialize` called `MakeGroupAvailable(1)` — relying on the declaration's default `b = 0` — where the target's call site pushes **two literal 1s** (`push 1; push 1; call [edx+0x1d4]`, 0x4fac28/0x4fac3e). The shipped state therefore passed `(1, 0)` where the target passes `(1, 1)`. Per §5 (semantics win, ship and report the byte cost) the explicit spelling `MakeGroupAvailable(1, 1)` was shipped: object window 163 → **153**/665 (−10: the corrected push re-shifts the whole post-xor tail from +1 to +2 and loses ten accidental byte equals), linked equal 178 → 166, differing 623 → 635, `built_stripped` **unchanged at 801** (target 800) — the length metric absorbed the +1 byte. **This refutes Round 42's audit note "one-argument at Initialize's site via the default argument": the site is a two-argument call (1, 1).** The `b = 0` default in decls.h remains still-a-guess (no other call site relies on it — UpdateTechInfo's two sites pass both arguments explicitly and match).

**The one-extra-byte lead, decoded (as the scope asked).** Instruction-aligned diff of the pre-round candidate against the target: the candidate's built length is target+1 because of two offsets that net +1: (a) an extra `xor ecx,ecx` before the `setl` — VC5 materialises `char less = cur < max` in **CL** (pre-zeroed, `setl cl; cmp cl,bl`) where the target uses **AL** (`cmp edi,eax; setl al; cmp al,bl`, EAX = the dead `max`): +2 bytes; (b) the MakeGroupAvailable second-argument `push ebx` (1 byte) where the target pushes `push 1` (2 bytes): −1 byte. The byte-neutral third difference is the arg-push hoist: the candidate pushes the `M636300(0xa, -1)` constants *above* `sub edi,0x67727030` and the `M190()` call; the target computes `cur` first (region ≈0x8c..0xa0, ~15 positional bytes, resyncs at `mov ecx,eax`).

**Walls recorded this round (do not re-attempt without a new mechanism):**

4. **The `setl cl` vs `setl al` home is unreachable by source spelling** (extends Round 42 residual #3 to a wall). Four probes measured: anonymous `max` inlined into the comparison (`char less = cur < gUnk7606f8->M190()->M636300(0xa, -1);`) — byte-identical; explicit `(char)(cur < max)` cast — byte-identical; `int max` decl/assign split — byte-identical; swapped declaration order (`max` first) — **regressed to 145/665 (−8), reverted**. The CL home follows from VC5's allocation, not from any of these shapes; killing the `xor ecx,ecx` would ALSO have made the whole post-0xaa member shift-0 (the tail is uniformly +2-shifted because of it), so its cost is larger than the two bytes themselves.
5. **The Initialize arg-push hoist** (`push -1; push 0xa` above `sub edi`/`call M190`) is the same scheduler family as UTI's tx-store residual and stands: the split-decl probe that should delay argument evaluation was byte-identical, and the max-first order (the only other program order) regressed (see wall 4).

**UpdateTechInfo: no reachable lever, verified unchanged at 887/1234** (`built 1529 = target 1529` ✓). The round brief's residual list (EH-save slot +0x24 vs +0x20, the `tx` store position, the H6a7856-chain register swaps) is **already resolved in the shipped r42d state**: the opcode-level diff against the target shows the EH-ESP-save at `[esp+0x24]` on BOTH sides (the target's own site 0x4faec0), the `tech_` head store as `mov edx,[edi]; push edi; mov [esi+0xa4],edx` on both sides, and no edx/eax mismatches in the H6a7856 chain. What remains is exactly the two documented walls (the late `xor ebx,ebx` re-materialisation: `push ebx`→`push 0` ×3, `cmp ax,bx`→`test ax,ax`, `cmp word [edx+0x70],bx`→`cmp word […],0`; and the `neg bl; sbb ebx,ebx` 10-byte id shape vs our 12-byte `neg ebx/and/add`) plus the four trailing `int3` of the target's window. No experiment touched UTI; all four probes left it at 887/1234.

**Measurements summary (all three numbers per experiment; source hash before/after every build; identical reverts verified by md5 against the accepted state):**

| tag | change | object total | exact | INIT window | UTI window | verdict |
|---|---|---|---|---|---|---|
| round start (`ucgr-a` r42) | — | 9,575/18,914 | 98/123 | 163/665, built 801=t+1 | 887/1234, built 1529=t ✓ | — |
| `ucgr-r43a` | **MakeGroupAvailable(1, 1)** (semantics, CLEARED from target bytes) | **9,565** | 98/123 | **153**/665, built_stripped 801=t+1 | 887/1234 | **ACCEPTED (§5)** |
| `ucgr-r43b` | + anonymous `max` (xor probe 1) | 9,565 | 98/123 | 153/665 (byte-identical) | 887/1234 | not kept |
| `ucgr-r43c` | + swapped `max`/`cur` order (probe 2) | 9,557 | 98/123 | 145/665 (−8) | 887/1234 | **reverted** |
| `ucgr-r43d` | + `(char)` cast (probe 3) | 9,565 | 98/123 | 153/665 (byte-identical) | 887/1234 | not kept |
| `ucgr-r43e` | + `max` decl/assign split (hoist probe) | 9,565 | 98/123 | 153/665 (byte-identical) | 887/1234 | not kept |

No other member moved in any build (98/123 exact everywhere; the linked 13 exact, the 31 data rows 308/308 and the 6 gap bytes are unchanged). The accepted state's windows: Initialize 153/665 object, 166/801 linked, fd 3, differing 635; UpdateTechInfo 887/1234 object, 944/1530 linked, fd 3, differing 586.

**Audit verdicts.** `MakeGroupAvailable` at Initialize's site: **CLEARED** (two-argument call `(1, 1)`, read from the target's pushes; corrects the Round 42 still-a-guess on the default argument's value at this site). The `TSlot117Button::MakeGroupAvailable` declaration default `b = 0` remains **still-a-guess** (unconstrained by any reachable site). The `setl`/push-hoist shapes: still-a-guess at scheduler level, now walled by measurement.

**Builds and evidence.** Canonical builds `ucgr-r43fa`/`ucgr-r43fb` → `build-a/`/`build-b/` (code sections identical, 16,587 bytes each ✓; one transient wine `recvmsg` failure on the first fb host-compile, clean on retry). Evidence regenerated into `.local/evidence/modules/ucgr-{a,b}.json` (+public, + reports-ucgr-{a,b}, 154 files each) with `tools/module_evidence.py --pad 16`. New digests: object `1a7fd454…`/`62c082cc…`, build `dbae6327…`/`c58b6e71…`, module identity `7d62fcfb…` unchanged. **Drift checks: OK at round start (`ucgr-r43-drift0`), OK after all reverts (`ucgr-r43drift1`), OK twice at end (`ucgr-r43z1`, `ucgr-r43z2`)** — four `ucontrolgroup UControlGroup.obj OK`. Source hash before/after every build; final source differs from the round-start snapshot by the single accepted line.

## Ledger expectation

Not integrated: private partial candidate. If consumed by the private ledger as a partial, the honest current expectation is +98 object-exact code functions (9,565/18,914 unmasked code bytes), +13 linked-exact functions (537 bytes, plus 87 padding bytes and 144 exact gap bytes), and +31 accounted data objects (308/308 unmasked bytes equal, 11 raw exact); 25 code members remain non-exact and must not be credited as exact. (Round 43 note: the two transcribed members are non-exact — `UpdateTechInfo`'s built length equals the target's 1529 bytes exactly; `Initialize`'s is one byte over (built_stripped 801 vs target 800) and its body now carries the CORRECT `MakeGroupAvailable(1, 1)` call at a 10-byte proxy cost.)

**Correction (main session, 2027-01-01, external review F3):** Initialize's length
overhead is **+2 bytes (built content 802 vs target 800)**, not the "+1" recorded in
Rounds 42/43 — same vacuous built_length_available root cause. The MakeGroupAvailable
semantics correction and the 153/665 window stand.


## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added local link stand-in `void TEvent::Process() {}` to `src/host.cpp`. `src/UControlGroup.cpp` untouched.
- **`_$E` remap:** all 11 `_$E` labels shifted +1 (`_$E180→_$E181`, `_$E183→_$E184`, `_$E186→_$E187`, `_$E189→_$E190`, `_$E192→_$E193`, `_$E195→_$E196`, `_$E198→_$E199`, `_$E201→_$E202`, `_$E204→_$E205`, `_$E207→_$E208`, `_$E210→_$E211`); `members.json` updated.
- Before → after (build-a / build-b identical modulo COFF timestamp): object **98/123**
  exact outside relocations (**9565/18914** B, 13 raw exact, 2360 reloc B),
  linked **13/123** exact (**537** B; **13/123** padded, **624** B),
  gaps **6/6** exact (144 B, 7 layout diffs),
  data **21/31** exact outside relocs (11 raw exact, 308/308 B, 4684 reloc B);
  0 object-field diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline. Host-link address jitter shifted ±1 byte coincidences on non-exact linked rows (0 exact-linked or unmasked-data regressions).
- Input audit regenerated (`source_files=4`, `source_lines=5352`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=16/17` in reference — only `#include "tcommand.h"` new; `empty_bodies` +2 from `TEvent::Process()`). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated
  (`ucgr-{a,b}.json`, `-public.json`, `reports-ucgr-{a,b}/`, `input_audit_ucgr_{private,public}.json`).
- Canonical digests (`ucgr-{a,b}-public.json`): `identity.module` `7d62fcfb59e7e312698d421597395f679e0488bfd6d2184e6306a676428e4d08` (unchanged);
  `build-a` object `fc99343b68705dd80f0ecbe0c723fdf9d2a6bbb65b4e36f21c312c48f5bd6588`, exe `5f6d7f9f52dcbffc70e035ca13a3477d3a89a3e29e545ff6f88dd61691079f78`;
  `build-b` object `85db0c8536ca5719c6211a6ed17ec71625c1eb8f0deb3d0bbdb83c61312ddfad`, exe `5de9ab52a698c426358df66a6e9a82a1e56407d9b692e6abec95fa1a34790e87`.
