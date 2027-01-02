# UTechViews.obj module result (private, partial)

**Status: partial (follow-up 10).** The module builds and links cleanly with a host; all **66** real target code members and all **19** file-backed data rows are represented. **62/66** code members are byte-identical to the pinned target outside relocation sites in the compiler object (13 raw exact). Four code functions remain approximate: `UpdateSlot` (**472/1182**), `DoEvent` (**861/867**), `AddSortTech` (**410/692**), and `UpdateScrollDisplay` (**191/579**) unmasked bytes. The other 62 members stayed exact throughout this round. All 19 data rows match: 16 are exact outside pointer relocations (9 raw exact), and the 3 vtables are fully pointer-relocation-masked. Canonical `utvw-r2a`/`utvw-r2b` builds agree apart from the COFF/PE/map timestamps. The BSS global `?fCurrentGoalButton@TTechScrollItemGroup` is defined in the candidate but is not a file-backed data row.

## File inventory

Module tree (`.local/m5/modules/utechviews/`):

- `src/decls.h` — private declarations for the game hierarchy, the UTechViews classes, `Tech`, `TTechMgr`, `TTechNation`, `TSortedList`, `TBackgroundPicture`, `TFloatWindow`, iterator/status helpers, and selected MFC inline bodies.
- `src/UTechViews.cpp` — candidate definitions of all 66 real target code functions in target-address order (including the 3 unlisted 5-byte tail-jump functions); includes pure C++ source-shape workarounds for `ResortForGoal` inlining, status-page pointer loading, category restore register allocation, and bool/scope condition forms.
- `src/host.cpp` — host link stand-ins for external base classes, runtime-class records, globals, `Tech`/tech-manager/status helpers, and `main`; no candidate `UTechViews.obj` bytes.
- `compile.sh`, `build.sh` — isolated VC 5.0 SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2` scripts staging under `D:\utvw\` (`/mnt/c/Temp/openimp2/src-d/utvw/`) with `D:\utvw\tmp` temp; host link `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe UTechViews.obj host.obj nafxcw.lib winmm.lib user32.lib`. Final clean tags: `utvw-a` and `utvw-b` (4 s apart); copied to `build-a/` and `build-b/`.
- `members.py`, `members.json` — 85 rows: 66 code rows and 19 data rows, with canonical `??_G` scalar-deleting destructors (the 3 target `??_E` map aliases share those addresses).
- `build-a/`, `build-b/` — copies of the two clean build output directories (`UTechViews.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `utvw-a.json`, `utvw-a-public.json`, `utvw-b.json`, `utvw-b-public.json`;
- `reports-utvw-a/` (85 linked reports), `reports-utvw-b/` (85 linked reports);
- `input_audit_utvw_private.json`, `input_audit_utvw_public.json`.

## Placement and member accounting

- **Code layout (derived explicitly; the single map shift `+0xf030` is heuristic and was not trusted):** the first real target function is `0x0063c9b0` `?GetTechPictureRsrcID@@YAFH@Z`. The map entry `?GetPlayerTechNation@@YAPAVTTechNation@@XZ` corresponds to the same map slot area but is absent from the final target and is not a member. The 66 real target functions span `0x0063c9b0..0x00640f5e` (13,358 bytes).
- **Counts:** 63 functions listed in the seeded run4 function table plus three 5-byte tail jumps absent from `functions.csv`: `??1TTechScreenPicture@@UAE@XZ` `0x0063e8f0`, `?Close@TTechInfoWindow@@UAEXXZ` `0x00640a10`, and `?Free@TTechInfoPicture@@UAEXXZ` `0x00640af0`. The target map has 70 function entries in this object: 66 unique addresses + three `??_E`/`??_G` alias pairs sharing `0x63caf0`, `0x63cc20`, and `0x63e8c0` + the absent `?GetPlayerTechNation`.
- **Switch table:** `0x0063fb9e` (26 bytes in the seeded listing) is not a function: it is 2 bytes of `8b ff` padding followed by the 18-entry (72-byte) jump table at `0x0063fba0..0x0063fbe7` used by `TTechScreenPicture::AddSortTech`; it is not a member row.
- **Data placement:** `.rdata` shift `+0xf1f8`: 7 `CRuntimeClass` records at `0x00712850..0x007128f8` (24 bytes each), then vtables `0x00712940` (124 B / 31 slots, `TTechSortedList`), `0x007129d8` (40 B / 10 slots, `TTechSortedNode`), and `0x00712a08` (472 B / 118 slots, `TTechScreenPicture`). Strings/data shift `+0x10348`: eight strings from `0x007515f8` through `0x007516b4` (including NULs; padding not part of a row), and `?fCurrentCategory@TTechScreenPicture@@1W4eTechCategories@@A` at `0x00751620` size 4, target value 5. `?fCurrentGoalButton@TTechScrollItemGroup@@1PAVTCzechBox@@A` is BSS at target `0x00765fbc` (data shift `+0x102e8`), defined in the candidate but not a file-backed data row.
- **Class facts recovered:** `TTechSortedList : TSortedList` (size `0x20`, 31-slot vtable, Compare slot 27; base TSortedList slots 21/22/23/25 = ClearList/FreeList/RemoveAll/Sort), `TTechSortedNode : TObject` (size `0xc`; `key_ +4`, `tech_ +8`), `TTechGoalGroup : TView` (size `0x84`; `tech_ +0x64`, pointers `+0x68..+0x80`), `TTechScrollItemGroup : TView` (size `0x88`; `tech_ +0x64`, pointers `+0x68..+0x84`), `TTechScreenPicture : TBackgroundPicture` (size `0x150`; `groups_[4] +0x9c`, `items_[8] +0xac`, `goalGroup_ +0xcc`, `title_ +0xd0`, `upButton_ +0xd4`, `downButton_ +0xd8`, `lists_[3][6] +0xdc`, `scroll_[3][6] +0x124`, `currentSlot_ +0x148`, `currentCategory_ +0x14c`), `TTechInfoWindow : TFloatWindow` (size `0xa4`), `TTechInfoPicture : TPicture` (size `0xa4`), and local `TTechControlGroup : TView` (`Tech +0xa4`, `short +0xa8`). Access specifiers match map mangling.

## Member table (85 rows: 66 code + 19 data)

| # | kind | name | entry | size | result |
|---|------|------|-------|------|--------|
| 1 | code | `?GetTechPictureRsrcID@@YAFH@Z` | 0x0063c9b0 | 24 | raw exact |
| 2 | code | `?CreateObject@TTechSortedList@@SGPAVCObject@@XZ` | 0x0063c9e0 | 94 | exact outside relocs (62/62 unmasked; 8 relocs) |
| 3 | code | `?GetRuntimeClass@TTechSortedList@@UBEPAUCRuntimeClass@@XZ` | 0x0063ca60 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 4 | code | `??0TTechSortedList@@QAE@XZ` | 0x0063ca80 | 77 | exact outside relocs (49/49 unmasked; 7 relocs) |
| 5 | code | `??_GTTechSortedList@@UAEPAXI@Z` | 0x0063caf0 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 6 | code | `??1TTechSortedList@@UAE@XZ` | 0x0063cb20 | 62 | exact outside relocs (38/38 unmasked; 6 relocs) |
| 7 | code | `?ITechSortedList@TTechSortedList@@QAEXXZ` | 0x0063cb70 | 1 | raw exact |
| 8 | code | `?Compare@TTechSortedList@@UAEFPAVTObject@@0@Z` | 0x0063cb90 | 60 | raw exact |
| 9 | code | `?CreateObject@TTechSortedNode@@SGPAVCObject@@XZ` | 0x0063cbe0 | 46 | exact outside relocs (30/30 unmasked; 4 relocs) |
| 10 | code | `??_GTTechSortedNode@@UAEPAXI@Z` | 0x0063cc20 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 11 | code | `??1TTechSortedNode@@UAE@XZ` | 0x0063cc50 | 7 | exact outside relocs (3/3 unmasked; 1 relocs) |
| 12 | code | `?GetRuntimeClass@TTechSortedNode@@UBEPAUCRuntimeClass@@XZ` | 0x0063cc70 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 13 | code | `?ITechSortedNode@TTechSortedNode@@QAEXABVTech@@@Z` | 0x0063cc90 | 47 | raw exact |
| 14 | code | `?SetTowardsGoal@TTechSortedNode@@QAEKD@Z` | 0x0063ccd0 | 33 | raw exact |
| 15 | code | `?CreateObject@TTechGoalGroup@@SGPAVCObject@@XZ` | 0x0063cd10 | 136 | exact outside relocs (100/100 unmasked; 9 relocs) |
| 16 | code | `?GetRuntimeClass@TTechGoalGroup@@UBEPAUCRuntimeClass@@XZ` | 0x0063cdd0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 17 | code | `?DoPostCreate@TTechGoalGroup@@UAEXPAVTDocument@@@Z` | 0x0063cdf0 | 657 | exact outside relocs (561/561 unmasked; 24 relocs) |
| 18 | code | `?DoEvent@TTechGoalGroup@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x0063d140 | 75 | exact outside relocs (59/59 unmasked; 4 relocs) |
| 19 | code | `?SetGoal@TTechGoalGroup@@QAEXABVTech@@@Z` | 0x0063d1b0 | 646 | exact outside relocs (566/566 unmasked; 20 relocs) |
| 20 | code | `?EnableControls@TTechGoalGroup@@IAEXD@Z` | 0x0063d4f0 | 100 | raw exact |
| 21 | code | `?UpdateGPFlags@TTechGoalGroup@@IAEXXZ` | 0x0063d580 | 20 | exact outside relocs (16/16 unmasked; 1 relocs) |
| 22 | code | `?CreateObject@TTechScrollItemGroup@@SGPAVCObject@@XZ` | 0x0063d5b0 | 142 | exact outside relocs (106/106 unmasked; 9 relocs) |
| 23 | code | `?GetRuntimeClass@TTechScrollItemGroup@@UBEPAUCRuntimeClass@@XZ` | 0x0063d670 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 24 | code | `?DoPostCreate@TTechScrollItemGroup@@UAEXPAVTDocument@@@Z` | 0x0063d690 | 723 | exact outside relocs (627/627 unmasked; 24 relocs) |
| 25 | code | `?ShowGoalButtons@TTechScrollItemGroup@@QAEXD@Z` | 0x0063da30 | 139 | exact outside relocs (123/123 unmasked; 4 relocs) |
| 26 | code | `?DoEvent@TTechScrollItemGroup@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x0063daf0 | 314 | exact outside relocs (262/262 unmasked; 13 relocs) |
| 27 | code | `?GetTech@TTechControlGroup@@QBE?AVTech@@XZ` | 0x0063dc80 | 15 | raw exact |
| 28 | code | `?SetMainText@TTechScrollItemGroup@@QAEXABVCStr255@@@Z` | 0x0063dca0 | 36 | raw exact |
| 29 | code | `?SetDescText@TTechScrollItemGroup@@QAEXABVCStr255@@@Z` | 0x0063dce0 | 36 | raw exact |
| 30 | code | `?SetCostText@TTechScrollItemGroup@@QAEXJ@Z` | 0x0063dd20 | 165 | exact outside relocs (129/129 unmasked; 9 relocs) |
| 31 | code | `?ClearSlot@TTechScrollItemGroup@@QAEXXZ` | 0x0063de00 | 351 | exact outside relocs (303/303 unmasked; 12 relocs) |
| 32 | code | `?UpdateSlot@TTechScrollItemGroup@@QAEXABVTech@@@Z` | 0x0063dfc0 | 1370 | approximate (472/1182 unmasked bytes equal; 47 relocs) || 33 | code | `?GetGoal@TTechNation@@QBE?AVTech@@XZ` | 0x0063e680 | 15 | raw exact |
| 34 | code | `?EnableControls@TTechScrollItemGroup@@IAEXD@Z` | 0x0063e6a0 | 85 | raw exact |
| 35 | code | `?UpdateGPFlags@TTechScrollItemGroup@@IAEXXZ` | 0x0063e720 | 20 | exact outside relocs (16/16 unmasked; 1 relocs) |
| 36 | code | `?CreateObject@TTechScreenPicture@@SGPAVCObject@@XZ` | 0x0063e750 | 90 | exact outside relocs (62/62 unmasked; 7 relocs) |
| 37 | code | `?GetRuntimeClass@TTechScreenPicture@@UBEPAUCRuntimeClass@@XZ` | 0x0063e7d0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 38 | code | `??0TTechScreenPicture@@QAE@XZ` | 0x0063e7f0 | 146 | exact outside relocs (138/138 unmasked; 2 relocs) |
| 39 | code | `??_GTTechScreenPicture@@UAEPAXI@Z` | 0x0063e8c0 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 40 | code | `??1TTechScreenPicture@@UAE@XZ` | 0x0063e8f0 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 41 | code | `?Free@TTechScreenPicture@@UAEXXZ` | 0x0063e910 | 69 | exact outside relocs (65/65 unmasked; 1 relocs) |
| 42 | code | `?DoPostCreate@TTechScreenPicture@@UAEXPAVTDocument@@@Z` | 0x0063e980 | 1379 | exact outside relocs (1203/1203 unmasked; 44 relocs) |
| 43 | code | `?Draw@TTechScreenPicture@@UAEXABVVRect@@@Z` | 0x0063f050 | 13 | exact outside relocs (9/9 unmasked; 1 relocs) |
| 44 | code | `?DoEvent@TTechScreenPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x0063f070 | 1099 | approximate (861/867 unmasked bytes equal; 58 relocs; 232 reloc bytes) |
| 45 | code | `?StuffValues@TTechScreenPicture@@QAEXH@Z` | 0x0063f5e0 | 327 | exact outside relocs (267/267 unmasked; 15 relocs) |
| 46 | code | `?ResortForGoal@TTechScreenPicture@@IAEXXZ` | 0x0063f790 | 156 | exact outside relocs (136/136 unmasked; 5 relocs) |
| 47 | code | `?AddSortTech@TTechScreenPicture@@IAEXABVTech@@@Z` | 0x0063f860 | 830 | approximate (410/692 unmasked bytes equal; 35 relocs; 138 reloc bytes) |
| 48 | code | `?EnableUpButton@TTechScreenPicture@@IAEXD@Z` | 0x0063fce0 | 62 | raw exact |
| 49 | code | `?EnableDownButton@TTechScreenPicture@@IAEXD@Z` | 0x0063fd30 | 62 | raw exact |
| 50 | code | `?ChangeHotText@TTechScreenPicture@@IAEXXZ` | 0x0063fd80 | 271 | exact outside relocs (199/199 unmasked; 18 relocs) |
| 51 | code | `?ChangeCategory@TTechScreenPicture@@IAEXW4eTechCategories@@@Z` | 0x0063fee0 | 102 | exact outside relocs (90/90 unmasked; 3 relocs) |
| 52 | code | `?ChangeDisplayed@TTechScreenPicture@@IAEXW4eTechDisplayID@@@Z` | 0x0063ff70 | 187 | exact outside relocs (135/135 unmasked; 13 relocs) |
| 53 | code | `?UpdateScrollDisplay@TTechScreenPicture@@QAEXXZ` | 0x00640060 | 647 | approximate (191/579 unmasked bytes equal; 17 relocs; 68 reloc bytes) |
| 54 | code | `?SetNewTechGoal@TTechScreenPicture@@QAEXABVTech@@@Z` | 0x006403a0 | 545 | exact outside relocs (397/397 unmasked; 37 relocs) |
| 55 | code | `?StartProject@TTechScreenPicture@@QAEFABVTech@@@Z` | 0x00640660 | 270 | exact outside relocs (206/206 unmasked; 16 relocs) |
| 56 | code | `?CancelProject@TTechScreenPicture@@QAEFABVTech@@@Z` | 0x006407c0 | 104 | exact outside relocs (88/88 unmasked; 4 relocs) |
| 57 | code | `?DisplayTechInfo@TTechScreenPicture@@QAEXABVTech@@@Z` | 0x00640850 | 219 | exact outside relocs (175/175 unmasked; 11 relocs) |
| 58 | code | `?CreateObject@TTechInfoWindow@@SGPAVCObject@@XZ` | 0x00640970 | 83 | exact outside relocs (55/55 unmasked; 7 relocs) |
| 59 | code | `?GetRuntimeClass@TTechInfoWindow@@UBEPAUCRuntimeClass@@XZ` | 0x006409f0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 60 | code | `?Close@TTechInfoWindow@@UAEXXZ` | 0x00640a10 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 61 | code | `?CreateObject@TTechInfoPicture@@SGPAVCObject@@XZ` | 0x00640a30 | 128 | exact outside relocs (96/96 unmasked; 8 relocs) |
| 62 | code | `?GetRuntimeClass@TTechInfoPicture@@UBEPAUCRuntimeClass@@XZ` | 0x00640ad0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 63 | code | `?Free@TTechInfoPicture@@UAEXXZ` | 0x00640af0 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 64 | code | `?DoPostCreate@TTechInfoPicture@@UAEXPAVTDocument@@@Z` | 0x00640b10 | 553 | exact outside relocs (473/473 unmasked; 20 relocs) |
| 65 | code | `?DoEvent@TTechInfoPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x00640dd0 | 23 | exact outside relocs (19/19 unmasked; 1 relocs) |
| 66 | code | `?StuffValues@TTechInfoPicture@@QAEXABVTech@@@Z` | 0x00640e00 | 350 | exact outside relocs (270/270 unmasked; 20 relocs) |
| 67 | data | `?classTTechSortedList@TTechSortedList@@2UCRuntimeClass@@B` | 0x00712850 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 68 | data | `?classTTechSortedNode@TTechSortedNode@@2UCRuntimeClass@@B` | 0x00712868 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 69 | data | `?classTTechGoalGroup@TTechGoalGroup@@2UCRuntimeClass@@B` | 0x00712880 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 70 | data | `?classTTechScrollItemGroup@TTechScrollItemGroup@@2UCRuntimeClass@@B` | 0x00712898 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 71 | data | `?classTTechScreenPicture@TTechScreenPicture@@2UCRuntimeClass@@B` | 0x007128b0 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 72 | data | `?classTTechInfoWindow@TTechInfoWindow@@2UCRuntimeClass@@B` | 0x007128c8 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 73 | data | `?classTTechInfoPicture@TTechInfoPicture@@2UCRuntimeClass@@B` | 0x007128e0 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 74 | data | `??_7TTechSortedList@@6B@` | 0x00712940 | 124 | all 124 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 75 | data | `??_7TTechSortedNode@@6B@` | 0x007129d8 | 40 | all 40 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 76 | data | `??_7TTechScreenPicture@@6B@` | 0x00712a08 | 472 | all 472 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 77 | data | `??_C@_0BB@JDIE@TTechInfoPicture?$AA@` | 0x007515f8 | 17 | raw exact |
| 78 | data | `??_C@_0BA@MOMN@TTechInfoWindow?$AA@` | 0x0075160c | 16 | raw exact |
| 79 | data | `?fCurrentCategory@TTechScreenPicture@@1W4eTechCategories@@A` | 0x00751620 | 4 | raw exact |
| 80 | data | `??_C@_0BD@PJPI@TTechScreenPicture?$AA@` | 0x00751624 | 19 | raw exact |
| 81 | data | `??_C@_0BF@MINC@TTechScrollItemGroup?$AA@` | 0x0075163c | 21 | raw exact |
| 82 | data | `??_C@_0P@EMEN@TTechGoalGroup?$AA@` | 0x00751658 | 15 | raw exact |
| 83 | data | `??_C@_0BA@IHMI@TTechSortedNode?$AA@` | 0x0075166c | 16 | raw exact |
| 84 | data | `??_C@_0BA@CJAA@TTechSortedList?$AA@` | 0x00751680 | 16 | raw exact |
| 85 | data | `??_C@_0CA@PHCN@D?3?2Epsilon?2Cross?2UTechViews?4cpp?$AA@` | 0x00751694 | 32 | raw exact |

## Evidence summary (build A; build B identical counts)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Module identity digest: `6b14b747491e98e7f9b4e1a7cd9997e2746bade44f3897e2078de01940783766`; object digest A `0085262bf28355b269423fa7a152844322a51c3d775616b94f97c9bbc9e1e535`; linked digest A `a0c2649a4bb34b17f5d8ca85937e41a66dccd03002824283cbe7b1e835aef9e7`; object digest B `a9357050469a41ea222c2269c49a1aa6b761e1436826641a96184a4409c003f2`; linked digest B `8cfa208b3fe1ba7021a0980d5cb658487065a15646f724c861d47d278b8773e8`.
- Object (functions): compared 66, missing 0, exact outside relocations **62/66**, raw exact 13, unmasked bytes compared 11,112, equal **9,726**, relocation bytes 2,246. The four approximate functions account for the remaining 1,386 unmasked bytes.
- Linked (functions): compared 66/66, missing 0, exact 13 (576 bytes), exact with padding 13 (672 padded bytes).
- Gaps: compared 10, exact 10, exact bytes 192, layout differences 3.
- Data: objects 19, missing 0, bytes compared 240 (unmasked), equal 240, raw exact 9, exact outside relocations 16 (7 runtime-class records + 8 strings + `fCurrentCategory`); relocation bytes 720; the 3 vtables are fully pointer-masked (0 unmasked bytes, tool `exact_outside_masks: false` by definition).
- Input audit: 3 source files, 3762 lines, 0 byte arrays, 0 hex-string literals, 0 inline-asm lines, 0 sequences found in the reference, 15 string literals all found in the reference (class names/source path), 10 placeholder-marker lines (host stand-in comments), 88 constant-return bodies and 284 empty bodies (host link stubs); the 2 recorded binary inputs are the declared `--input` scripts themselves (compile.sh, build.sh, hashed).

## Residual non-exact code functions

| name | target range | target size | equal/compared unmasked | relocs / masked bytes | first object diff | note |
|------|--------------|-------------|--------------------------|-----------------------|-------------------|------|
| `?UpdateSlot@TTechScrollItemGroup@@QAEXABVTech@@@Z` | `0063dfc0..0063e51a` | 1370 | **472/1182** | 47 / 188 | linked fd 3, db 871 | `FormatTechHelper` now returns `CStr255` by value, producing the hidden return object, direct EAX argument, and EH state 4. Temporary-argument slot placement and the target's per-site by-value `Tech` copy call remain different. |
| `?DoEvent@TTechScreenPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `0063f070..0063f4bb` | 1099 | **861/867** | 58 / 232 | linked fd 9, db 171 | Both status branches now match: direct predicate/assignment with a scoped `panel` only for `field18_` reproduces the target's loads and BOOL materialisation. Only six unmasked bytes remain; the final base-call argument registers still differ. |
| `?AddSortTech@TTechScreenPicture@@IAEXABVTech@@@Z` | `0063f860..0063fb9e` | 830 | **410/692** | 35 / 138 | linked fd 3, db 390 | Narrow `diff` plus named narrow `techValue` used by every discovery-loop category test improved the canonical forms. EBP is still saved in the prologue rather than after the early exit, and the target's node-first load/register allocation and folded high-byte test remain unmatched. |
| `?UpdateScrollDisplay@TTechScreenPicture@@QAEXXZ` | `00640060..006402e7` | 647 | **191/579** | 17 / 68 | linked fd 10, db 448 | The skip loop now reloads the member scroll value directly, the items cursor is explicit, and `down` is an `int`. The target's EBP cursor/save shape and final up/down boolean forms still differ. |

## Follow-up attempts and constraints

- All source is pure C++ (no inline assembly, `_emit`, byte arrays, or copied reference bytes). The target executable was used only as a read-only comparison oracle.
- No public file, `.local/m5/ledger_build.py`, `.local/m5/rt_inventory.py`, or `.local/SESSION.md` was edited; no backup was run; no git commit was made.
- `?fCurrentGoalButton@TTechScrollItemGroup` is defined in the candidate object (BSS) and linked, but is not included as a data byte row because the target has no file-backed bytes for it.

## Follow-up 4 (this session)

Closed `?Free@TTechScreenPicture@@UAEXXZ` (63/65 → 65/65) and improved `?AddSortTech` (28/660 → 353/684 unmasked bytes). Member count 61/66 → **62/66**; all previously-exact members and all 19 data rows stayed exact.

What closed/improved each residual:

- **`Free` (closed).** Only two `je` displacements differed. The target places the zero store *inside* the outer `if`: the source shape is `TTechSortedList *l = lists_[i][j]; if (l) { l->ClearList(); l = lists_[i][j]; if (l) { l->FreeList(); l = 0; } lists_[i][j] = l; }`. With that shape the outer `je` skips the whole block (displacement 0x14), the inner `je` jumps straight to the store with the tested-null pointer still in ECX (displacement 0x07), and the `xor ecx,ecx; mov %ecx,(%esi)` idiom is emitted only on the FreeList-taken path — byte-identical. Intermediate attempts (store outside the if; direct `lists_[i][j] = 0` constant) produced `movl $0x0,(%esi)` or a spilled `this` (`push %ecx` prologue) and were discarded.
- **`AddSortTech` (improved).** Verified against the target disassembly and fixed six source-shape issues: (1) the switch `default` must `return` (target jumps to the shared CStr255-destructor tail for unknown category bytes) instead of pre-initialising `cat = 4`; (2) the case groups are regrouped in target body order (cat = 0 / 3 / 2 / 1 / 4, groups {0}, {6,14}, {2,7,16,17}, {1,3,11,15}, {4,5,8,9,10,12,13}); (3) `int state = 2;` is declared with the pre-store (no final `else state = 2;`), matching the target's `movl $0x2,X(%esp)` at the switch join; (4) nodes are released with the virtual `Free()` (TTechSortedNode vtable slot +0x1c) rather than `delete`, whose `push 1; call *0x4` scalar-destructor pattern does not appear in the target; (5) the `if (node1 && node2) { ... InsertItem ... }` block belongs **outside** `if (state == 2)` (the prior reconstruction had it nested inside, making the `state != 2` SetTowardsGoal guard dead and hardcoding `lists_[2][...]` into the inserts); (6) `node1->SetTowardsGoal(towards); node2->SetTowardsGoal(towards);` is called directly with the queried flag — the target tests the returned char once per inlined body instead of selecting masks with one `if/else`. After these the frame matches (`sub $0x2c,%esp`), EBX is the persistent zero register, and cat/state/nation live in stack slots. Remaining gap is one prologue difference: VC5 pushes EBP in the prologue group (`push %ebp` at offset 0x19) instead of just before the CStr255 constructor (target offset 0x65), shifting every `%esp` displacement by +4; the discovery loop additionally assigns diff/c to eax/ecx swapped versus the target and emits `shr $8,%eax; test %al,%al` where the target has `test $0xff,%ch`.
- **`UpdateSlot`, `DoEvent`, `UpdateScrollDisplay`: unchanged** (421/1186, 416/867, 138/583). The AddSortTech findings (slot pressure → EBX zero register; stack slots for state/cat/nation) are likely relevant to their missing frame slots (0x18 vs 0x1c and 0x18 vs 0x20) but were not reached in this session's timebox.

Housekeeping: `decls.h` was touched only by an experiment (TObject virtual reorder) that was fully reverted before the final builds; the checked-in decls.h content is unchanged from follow-up 3. Canonical builds utvw-a/utvw-b were re-run fresh; the two object files differ in exactly one byte (COFF timestamp at offset 4), host.obj in one byte (offset 4), host.exe in one byte (PE timestamp at 0xb8), and host.map in the 4 linker-timestamp bytes of its header. Evidence and input audit were regenerated for both builds.

## Follow-up 5 (round 2)

No new member closed (still 62/66); `AddSortTech` improved further (353/684 → 361/688 unmasked bytes); `UpdateSlot`, `DoEvent`, `UpdateScrollDisplay` unchanged. All previously-exact members and all 19 data rows stayed exact.

What the experiments showed:

- **Prologue push-group (AddSortTech).** Verified from the target bytes that EBP in AddSortTech is a plain callee-saved value (node2's pointer), not a frame pointer: there is no `mov ebp,esp`, and its writes are exactly `xor %ebp,%ebp` at target offset 0x019a and `mov %eax,%ebp` (node2) — the same offsets the candidate uses. The target's `push %ebp` sits at offset 0x0054, immediately after the `je` of the `tech != gTechNone` exit test and immediately before the CStr255 `desc` constructor; the `==`-exit epilogue lands *past* `pop %ebp` (it pops only edi/esi/ebx), while the candidate's prologue-group push makes its exit pop all four. An exact member was used as a control: `DisplayTechInfo` (175/175) pushes EBX in its prologue (holding `this`) but pushes EDI/ESI lazily right before the calls that produce their values, so VC5 clearly can defer saves to protect a shortened exit path — but its exact code also shows a fully grouped prologue in `DoPostCreate@TTechScreenPicture` (all four pushed together). Experiments: making the CStr255 `desc`'s computation `catVal` a body-top local again, a nested-condition form, and swapping the XOR operands all left `push %ebp` in the prologue group. The deferral did not reproduce from any source shape tried this round; the trigger remains unidentified (both functions have identical register-write sets before the exit branch).
- **Discovery loop (AddSortTech).** Writing the category-byte conditions as repeated inline `(tech.get() & 0xff)` comparisons without a `catVal` local moved VC5's CSE computation to after the `(char)diff` test (`cmp %bl,%cl` then `and $0xff`), matching the target's order, and moved diff into ECX. Swapping the XOR operands (`tech.get() ^ node->tech_.get()`) changed nothing (reverted). Remaining loop deltas: the candidate loads `tech` one instruction before `node->tech_` (target: node first, so `tech` lands in EAX and the later `and` needs no extra `mov %edx,%eax`), and the final high-byte test is `shr $0x8,%ecx; test %cl,%cl` (5 bytes) where the target folds to `test $0xff,%ch` (3 bytes).
- **UpdateSlot frame hunt.** The target frame is `sub $0x1c` vs candidate `sub $0x18` — exactly one 4-byte slot missing; every byte of the function otherwise matches modulo the +4 displacement shift (param at 0x30 vs 0x2c, style zeroing at 0x26..0x29 vs 0x22..0x25, desc at 0x40 vs 0x3c). Confirmed CStr255 is 4 bytes (SetCostText, an exact member, builds its CStr255 in a single `push %ecx` slot with no `sub`). Checked and ruled out: a `Tech` copy before `GetFunctionalDescription` (target passes `&tech_` — EDI = this+0x64 — at both call sites, same as the candidate), the `GetGoal` comparison operand order (swapping to `tech_ == nation->GetGoal()` scored 409/1190 — worse — and was reverted), and the outgoing-argument temps for `state`/`level` (those live above the frame in the target too). The missing slot's identity remains open; candidates for round 3: `int index` or `TView *info` kept in a stack slot for the whole function, or a fifth CStr255 live-range the candidate merges.
- **DoEvent / UpdateScrollDisplay:** untouched this round (416/867 and 138/583). DoEvent's target frame is 0x20 vs candidate 0x18 (two slots); the same slot-pressure technique applies once UpdateSlot's slot identity is found.

Housekeeping: canonical builds utvw-a/utvw-b re-run ≥3 s apart; the objects differ in exactly one byte (COFF timestamp, offset 4), host.obj one byte (offset 4), host.exe one byte (PE timestamp 0xb8), host.map two bytes (linker timestamp). Evidence, reports and input audit regenerated for both builds (audit clean: 0 byte arrays / hex literals / inline asm / reference matches, 15/15 string literals).


## Follow-up 6 (round 3)

No new member closed (still 62/66). `AddSortTech` byte score unchanged (361/688) but its source now uses the target's early-`==`-exit control flow (`if (tech == gTechNone) return;` before the CStr255 construction) with identical generated bytes; `UpdateSlot`, `DoEvent`, `UpdateScrollDisplay` unchanged. All previously-exact members and all 19 data rows stayed exact throughout.

Findings recorded for round 4:

- **Tech copy semantics (decisive experiment).** Made `Tech(const Tech &)` out-of-line (declared in decls.h, defined in host.cpp) to reproduce the target's by-value-argument copy-constructor call at `UpdateSlot`+0x03bb (`call 0x40a4cf` constructing the `TechIndex(Tech)` argument in an alloca'd slot, where the candidate inlines a plain 4-byte copy). Result: 47/66 — fifteen previously-exact members regressed (return-by-value sites `GetGoal`/`GetTech`, whose target forms write the value straight through the hidden return pointer with no ctor call, plus other local-copy sites), so the out-of-line form was reverted. Conclusion: the target's Tech copy ctor folds for return values and direct local initialization but is emitted as a call for by-value function arguments — a per-site distinction VC5 will not make from a single declaration; matching it honestly would need the original's exact out-of-line/inline split, which the evidence pins down only partially. The `TechIndex` argument construction remains the best-documented difference in `UpdateSlot` (target: ctor call into the argument slot; candidate: inline copy into the same slot).
- **UpdateSlot frame (the missing slot).** The target's EH state table in `UpdateSlot` reaches state 4 (`movb $0x4,X(%esp)` before the `SetText` call in the `currentCategory == 0` branch, with state-3 stores at four sites) while the candidate's deepest state is 3 — one more scoped-object destruction boundary. Since CStr255 is 4 bytes and the frame is exactly one slot short, the missing slot is most likely a fifth scoped CStr255 live across that `SetText` (its dtor bracketing appears in the target's extra destructor site at +0x042b). Not yet reproduced from source; the honest source form would be a scoped CStr255 copy of the `FormatTechHelper` result or an equivalent extra temp — left for round 4 with the EH-state map as the guide.
- **AddSortTech prologue (deferred EBP push).** Rewriting the entry as an early `==`-exit (`if (tech == gTechNone) return;` before `desc`) — the test for push/exit ordering — produced byte-identical output to the nested form (361/688), i.e. VC5's deferral of `push %ebp` to offset 0x0054 still did not reproduce. The retained form is the early-return one (cleaner expression of the same control flow). XOR operand order was also re-verified as irrelevant.

Housekeeping: canonical builds utvw-a/utvw-b re-run ≥3 s apart; UTechViews.obj/host.obj differ in exactly one byte (COFF timestamp, offset 4), host.exe one byte (PE timestamp 0xb8), host.map three bytes (linker timestamp). Evidence, reports and input audit regenerated for both builds.

## Follow-up 7 (round 4 — final for this track)

Executed the follow-up-6 proposed form for `UpdateSlot`'s missing slot: a scoped CStr255 copy of the `FormatTechHelper` result bracketing the `SetText` call in the `currentCategory == 0` branch:

```cpp
int techIndex = nation->TechIndex(tech_);
{
    CStr255 text2(*FormatTechHelper(cost2, techIndex));
    field70_->SetText(text2, 0);
}
```

Verdict: **structurally confirmed, byte-diff partially closed.** The frame snapped from `sub $0x18` to `sub $0x1c` (7 slots, matching the target) and the missing EH state 4 appeared (`movb $0x4,0x3c(%esp)` immediately before `SetText`, the same displacement as the target) — so the extra destruction boundary inferred in follow-up 6 is real and is now bracketed by honest C++. The byte score moved 421/1186 → 423/1182 (marginal) because the experiment simultaneously revealed that the target does NOT copy the helper result: its `SetText` consumes the `FormatTechHelper` return pointer directly (`push %eax; ... call *0x1cc(%edx)`), with no intermediate copy-constructor call, while the scoped-copy variant necessarily routes the argument through the MFC `CString` copy ctor. Per-slot positions also still differ (temp-ptr at 0x18 vs target 0x14; style bytes at 0x42 vs 0x46), so individual displacements do not re-align.

Conclusion for the record: the frame size and the EH-state count were both reproduced, but the target's state-4-protected object is not a copy of the `FormatTechHelper` result — the remaining candidate identities are the by-value `TechIndex` argument constructed by the out-of-line `Tech` copy ctor at +0x03bb (whose EH interaction with the MFC `CString` chain could add a destruction boundary without any candidate-visible extra call) or another scoped object whose construction is folded in the candidate. All other residuals (`AddSortTech` 361/688, `DoEvent` 416/867, `UpdateScrollDisplay` 138/583) were intentionally untouched per the round scope.

Housekeeping: canonical builds utvw-a/utvw-b re-run ≥3 s apart; UTechViews.obj/host.obj differ in exactly one byte (COFF timestamp, offset 4), host.exe one byte (PE timestamp 0xb8), host.map two bytes (linker timestamp). Evidence, reports and input audit regenerated for both builds (audit clean: 0 byte arrays / hex literals / inline asm / reference matches, 15/15 string literals).

## Follow-up 8 (round 5 — narrowed copy-ctor experiment: negative)

This round executed the follow-up-6/7 narrowed copy-ctor plan and closed it out as **proven infeasible from a single declaration**, plus one inert AddSortTech probe. State remains **62/66**; no member or data row changed; the canonical round-4 builds and evidence remain valid (source content re-verified byte-identical by rebuilding to scratch tag utvw-x2 and diffing the object against build-a: only the two COFF timestamp bytes at offsets 4–5 differ).

**Thunk resolution (new hard evidence).** The target's call-thunks were resolved through the import/veneer table: `0x40a4cf → 0x4d0db0` (the call at `UpdateSlot`+0x03bb constructing the by-value `TechIndex(Tech)` argument), `0x4081de → 0x636b50` (`TTechNation::TechIndex`), `0x4028f6 → 0x4c21e0` (`Tech::operator!=`), `0x402f09 → 0x634e40` (`Tech::GetFunctionalDescription`), `0x407f0e → 0x63c190` (`TTechMgr::Player`). `0x4d0db0`'s body is a trivial four-byte copy (`dst ← *(Tech*)stackarg`, `ret $0x4`) — i.e. Tech's copy ctor (or operator=) called **out-of-line** exactly at the by-value argument site, while the same operation is a raw register/memory move at GetGoal/GetTech's returns, AddSortTech's `Tech t = tech`, and UpdateScrollDisplay/ResortForGoal's member-source inits.

**Why the narrowed split cannot be reproduced honestly.** The task's proposed conversions were checked against the ABI evidence and are all dead ends:

- `GetGoal`/`GetTech` cannot be converted to out-param form: their pinned mangled names (`?GetGoal@TTechNation@@QBE?AVTech@@XZ`, `?GetTech@TTechControlGroup@@QBE?AVTech@@XZ`) encode the by-value `Tech` return; an out-param form changes the mangling and loses the member rows. The target's own bytes (`mov 0x4(%esp),%eax` hidden-return-pointer + raw store + `ret $0x4`) confirm the target really value-returns with the copy folded — so per the round-5 plan, the negative branch applies: with an out-of-line copy ctor VC5 must emit a constructor call at these returns (round 3 measured this: GetGoal 1/15, GetTech 2/15), which does not match.
- Local copy-inits cannot be converted without adding a store: `Tech t; TechCopy(t, tech);` (helper through the inline operator=) emits the default-ctor zero store plus the assignment store — two stores where the target folds one — breaking StuffValues/ResortForGoal/UpdateScrollDisplay, all currently exact with the single folded copy.
- The by-value arguments to `operator==(Tech)` / `operator!=(Tech)` are likewise pinned by the externals' signatures; making Tech's copy ctor out-of-line added constructor calls at every comparison site in round 3 (CancelProject, DoEvent@TTechScrollItemGroup, SetGoal regressions).

The precise target behavior — copy ctor **called** for by-value argument slots but **folded** at returns, direct local initialization, and member initializers (`tech_(gTechNone)`) — cannot be produced by any single declaration of `Tech(const Tech &)` under VC5: out-of-line makes all sites call (round 3), inline makes all sites fold (candidate state). The original's split implies a compiler-intrinsic distinction in the original build's optimizer that is not recoverable from the module evidence. Recorded as the permanent residual explanation for `UpdateSlot`'s remaining displacement divergence at +0x03bb.

**AddSortTech deferred-push probe (inert).** Declaring `node1`/`node2` (the EDI/EBP-held values) with `= 0` first writes between the `==`-exit and the CStr255 constructor — the agenda's test for lazy-save placement — left `push %ebp` in the prologue group at offset 0x0019 and scored an identical 361/688 (the dead zero-stores are eliminated; the declaration position does not influence the save decision). Reverted. AddSortTech's remaining delta (the +4 displacement shift from the deferred `push %ebp`, the tech/node load order, and `shr+test` vs `test $0xff,%ch`) stands as characterized in follow-up 6.

**Track conclusion.** After five rounds the module stands at **62/66 exact outside relocations with all 19 data rows exact**. The four approximate functions each carry a documented, evidence-backed residual explanation: `UpdateSlot` (per-site Tech copy semantics + per-slot frame packing), `AddSortTech` (deferred callee-save push), `DoEvent` (two missing frame slots of the same class as UpdateSlot's), `UpdateScrollDisplay` (receiver/register-allocation shape). All candidate sources remain pure C++ with no binary inputs by audit.

## Follow-up 9 (this lane — narrowing, temporaries, and loop lifetimes)

No additional member reached exactness; the module remains **62/66**. Object bytes improved from **9130/11112 to 9620/11112** (+490 equal unmasked bytes), with every previously-exact member and every data row preserved. The four residual metrics, using the fresh linked reports for first difference and differing bytes, are:

| member | equal/compared before → after | first difference before → after | differing bytes before → after |
|---|---|---|---|
| `UpdateSlot` | 423/1182 → **472/1182** | 3 → 3 | 920 → **871** |
| `DoEvent` | 416/867 → **755/867** | 9 → 9 | 648 → **291** |
| `AddSortTech` | 361/688 → **410/692** | 3 → 3 | 441 → **390** |
| `UpdateScrollDisplay` | 138/583 → **191/579** | 10 → 10 | 504 → **448** |

Accepted source-shape findings:

- **`AddSortTech`:** changing the XOR difference to `unsigned short` first gained four bytes. A named narrow `techValue`, reused by the XOR and every category-byte test in the discovery loop, then raised the member to 410/692. Wide-plus-narrow temporaries, narrowing both node and tech values, swapping XOR operands, restoring wide category tests, and replacing the high-byte shift/cast with a mask all regressed and were reverted. The deferred EBP save and node-first register allocation remain a back-end wall. A body-helper probe failed to inline correctly, also breaking `StuffValues`; it was immediately reverted.
- **`DoEvent`:** assigning `CStr255(gNullChars)` temporaries directly, instead of using named disjoint-scope locals, reproduced the target's `0x20` frame, distinct message slots, and cleanup/epilogue. Moving `Tech t; int a,b;` into the face loop reproduced the per-iteration initialization, EBP groups cursor, EBX view ID, and most of the function (the largest single gain, to 754/867). The second branch's direct predicate gives the best measured 755/867; its alternative scoped-BOOL forms restore the target materialisation but score 754/867 and retain a different register shape. Aggregate message holders and a shared status helper were inert or regressed.
- **`UpdateScrollDisplay`:** removing the cached `short scroll` and testing `scroll_[currentCategory_][fCurrentCategory]` directly reproduced the skip-loop reloads. An explicit `items_` cursor gained another seven bytes, and `int down` gained two. The final EBP cursor/save and up/down forms remain unmatched; the `int up` and reversed empty-slot predicate experiments did not help.
- **`UpdateSlot`:** reconstructing `FormatTechHelper` as returning `CStr255` by value, with `SetText` consuming the returned temporary directly, removed the invented copy constructor and reproduced the hidden return object/EH boundary, gaining 49 bytes. An index-only by-value signature reproduced the two-argument call but moved the independently scoped `cost2` to the wrong slot and fell to 412/1182, so the reference-plus-value form was retained as the measured best. Aggregate cost holders were inert. The per-site `Tech` argument copy semantics documented in follow-up 8 remain a wall.

Canonicalization and verification:

- Fresh builds `utvw-r1a` and `utvw-r1b` were made with `/O2 /Ob2`, **4 seconds apart**, and copied to `build-a/` and `build-b/`.
- `build-a/UTechViews.obj`: 79,893 bytes, SHA-256 `68ee0faa2ff6633d8fe9e68edeb3a84cf0e69f7e25066bb19d867d6d06bcc40f`.
- `build-b/UTechViews.obj`: 79,893 bytes, SHA-256 `4e65077e5e93c5c3beea02b731a15139f71e85c9edcbf1a684e6b178c7b419a3`.
- The two objects are identical outside the COFF timestamp; the only raw difference is offset 4. Their evidence totals are identical: object **62/66**, bytes **9620/11112**, data **16/19 exact outside relocations** (9 raw exact) with **240/240** unmasked bytes equal.
- Regenerated: `.local/evidence/modules/utvw-{a,b}.json`, `utvw-{a,b}-public.json`, `reports-utvw-{a,b}/`, and `input_audit_utvw_{private,public}.json`.
- Audit: 3 source files, 3760 lines, zero byte arrays, hex string literals, inline assembly, number arrays, or copied reference sequences; all 15 string literals occur in the reference.
- Final source-versus-canonical drift check: **`OK`**.

## Follow-up 10 (this lane — status-branch register symmetry)

No member reached exactness; the module remains **62/66**. Object bytes improved from **9620/11112 to 9726/11112** (+106), with every previously-exact member and all data rows preserved. `DoEvent` improved from **755/867 to 861/867** (linked first difference 9, differing bytes 291 → **171**). `UpdateSlot` remains **472/1182** (fd 3, db 871), `AddSortTech` **410/692** (fd 3, db 390), and `UpdateScrollDisplay` **191/579** (fd 10, db 448).

The accepted change is entirely in `DoEvent`: both status branches now use a direct `gStatusPanel` predicate and temporary assignment, with a scoped `panel` introduced only for the `field18_` store. This reproduces the target's BOOL materialisation, five-byte EAX global loads, CString cleanup, and both complete status branches. Only six unmasked bytes remain; the shared base call still loads `code`/`sender`/`event` into ECX/EDX/EAX rather than the target's EAX/ECX/EDX. Final-argument locals, a reordered inlineable helper, and changing the qualified base from `TView` to `TEventHandler` were all code-inert and were not retained.

Measured walls from the other leads:

- **EBP/address-taken locals:** neither AddSortTech nor UpdateScrollDisplay establishes an EBP frame pointer; EBP is already a general callee-saved register in target and candidate. `itemPtr` is not address-taken, and `DoEvent`'s best second branch has no BOOL local. Passing AddSortTech's `Tech` through a by-value helper collapsed it to 32/688; `desc`/`Tech` aggregation scored 398/692. An explicit cursor `register` hint and per-iteration `Tech` aggregate were inert. These experiments rule out the proposed simple frame-pointer escape as the residual mechanism.
- **High-byte test/load order:** named low/high bytes over narrow and wide differences, removing the high-byte `char` cast, and a 32-bit node hoist regressed to 347–362 equal bytes; the XOR operand swap was inert. The retained 410/692 form remains best.
- **UpdateSlot aggregate:** inline and out-of-line `TechIndexArg` forms were code-inert in object bytes; the latter moved the first difference backward and was reverted. No new call was produced—the out-of-line constructor was inlined under `/Ob2`.

Canonicalization: fresh `utvw-r2a`/`utvw-r2b` builds were made with `/O2 /Ob2`, **4 seconds apart**. Evidence, reports, and audits were regenerated. Object A SHA-256 `0085262bf28355b269423fa7a152844322a51c3d775616b94f97c9bbc9e1e535`; object B SHA-256 `a9357050469a41ea222c2269c49a1aa6b761e1436826641a96184a4409c003f2`. The objects are identical outside the COFF timestamp (raw difference only at offset 4). Audit: 3 sources, 3762 lines, zero prohibited constructs or copied reference sequences. Final drift check: **`OK`**.

## Follow-up 11 (round 3 — UpdateScrollDisplay CLOSED; UpdateSlot semantics fixed)

**Module: 62/66 → 63/66.** `?UpdateScrollDisplay@TTechScreenPicture` is **CLOSED** (579/579 unmasked bytes equal; built_stripped 647 = target_stripped 647; linked db 51 = relocation bytes only). `UpdateSlot` improved 472/1182 → **499/1182** (linked db 871 → 841; built 1376 → 1370 vs target 1369). `DoEvent` and `AddSortTech` object-unchanged (861/867 and 410/692), but `AddSortTech`'s entry was restructured to the target-faithful spelling (below). Object bytes 9726/11112 → **10141/11112** (+415). Every previously-exact member and all 19 data rows held; A==B identical counts.

### Wall survey (all ten prior follow-ups read; walls treated as walls)

- **Follow-up 8's per-site Tech copy-ctor wall (UpdateSlot +0x3bb): confirmed standing, not re-attempted.** The by-value `TechIndex(Tech)` argument copy remains the target's only out-of-line copy call; no single declaration reproduces it.
- **The deferred `push %ebp` wall (AddSortTech) is NOT general:** UpdateSlot's deferred push already reproduced (rounds 6–7); AddSortTech's still does not. Both approximate functions defer `push %ebp` to just before their first CStr255 construction, past the `tech != gTechNone` exit; only AddSortTech's deferral remains unreproduced.
- **DoEvent's 6-byte tail re-decoded and walled.** The tail loads are the PARAM HOMES (`[esp+0x40]`=code, `+0x44`=sender, `+0x48`=event; frame math verified), both builds load and push in the same order with the same final stack layout — only the temp→register assignment differs: target `(EAX,ECX,EDX)`, built `(ECX,EDX,EAX)` — one rotation step. Five byte-neutral perturbations compiled and measured inert: `const unsigned long id`, direct `switch (sender->id_)` (CSE-folded, body still matched), explicit `default: break;`, argument casts, plus follow-up 10's qualified-base spelling. The exact siblings (GoalGroup tail: ECX=event/EDI=sender/EDX=code; InfoPicture: EAX=event/EDX=sender/EAX=code) prove the assignment is context-dependent allocator state, not a source-spelled rule. **Verdict: CLEARED semantically; wall = VC5 join-block register rotation.**
- **AddSortTech decode: the entry was RESTRUCTURED to the target's resolution.** The target implements the `gTechNone` exit as `call operator!=` (thunk 0x4028f6 → `??9Tech`) + `je exit-past-desc-dtor-past-push-ebp`. The prior candidate compiled `if (tech == gTechNone) return;` into `call operator==` (`??8Tech`, verified through the linked ILT: 0x4013fc → 0x40a0c0) + `jne` — object-invisible (both ILT calls are `e8 00000000` + reloc) but a different import. The body-under-`if (tech != gTechNone) { … }` form compiles to `call ??9Tech` (0x40191a → 0x40a0e0) + `je` — the target's exact import and polarity. Byte score unchanged (410/692) because every byte from the `je` onward is grid-shifted +1 code byte and +4 stack displacements by the prologue `push %ebp`; the diff is a cascade, not 282 independent mismatches. **Verdict: FIXED (faithfulness, no byte cost).** The deferral itself remains the wall (rounds 5/6/8 probes stand; the `!=`-body restructure was the one untried form and it did not trigger the deferral either).

### UpdateScrollDisplay — full decode, then exact

Four source shapes decoded from the target and shipped together:

1. **No cached `item` local.** The target keeps the `items_` cursor in **EBP** (callee-saved), re-reads `*cursor` at every use (`mov (%ebp),%ecx` ×3, ×1 into EDI), spills it to slot [0x18] around the `gTechMgr->Player()` call inside the inlined `ShowGoalButtons`, and increments by 4 at the loop tail. The prior `TTechScrollItemGroup *item = *itemPtr;` local is what held the cursor in ECX/EDI. Source: spell `(*itemPtr)->` at all four sites.
2. **Compare direction:** target encodes `cmp (i+pos), total; jg` — source spelling `i + pos > total`, not `total < i + pos` (the built had emitted the operand-swapped `cmp/jl`).
3. **`char up` with the `>= 8` fold:** target `cmpw $0x8; setge` (the `> 7` idiom folded); the bool spelling also materialized through a spill slot + `and $0xff`, where the target passes `movsbl %al,%edi` directly.
4. **`char down`:** target `setl %al; movsbl %al,%edi` — a signed-char local, not `int` (r9's "int down gained 2 bytes" was measured against the wrong baseline).

The `push $0x0`-shifted `movswl 0x24(%esp)` in the target's `down` tail resolves to `total` at base+0x20 (arg-cell arithmetic verified in both builds — no target quirk). All semantics CLEARED by §5 review before shipping. Result: 191/579 → **579/579, length-exact, member closed**.

### UpdateSlot — decode, semantic fix, helper mechanism

- **SEMANTICS FIX (§5): `field78_->ViewEnable(level, 0);`** — the target pushes `[esp+0x10]`, the full `TechLevel` result, into the `*0xac` (ViewEnable) call; the candidate passed `state`. The slot is written only by the TechLevel call, and the ViewEnable arg is read as a 32-bit dword while the `state` compare reads the same slot 16-bit (`66 3b`) — so the original variable is an `int level`, the compare casts `(short)level`. Verified against the vtable-slot convention pinned by the exact `ShowGoalButtons` (0xa8=Show, 0xac=ViewEnable).
- **`char active`** (was `bool`): target materializes via `test/jne/mov bl,0/1` then passes `movsx edi,bl` — the signed-char argument pattern (same one the exact `ShowGoalButtons` uses). The bool spelling emitted a slot store + `and $0xff`.
- **`state = !TechProjectFlag(nation, level);`** — new static helper `static bool TechProjectFlag(TTechNation*, int)` defined in UTechViews.cpp. The target computes the state as a two-step (`xor edx; setge dl; xor eax; test dl,dl; sete al`) — a `>=` flag then an inversion — which every direct spelling folds to a single `setl`. The same-TU helper inlines under `/Ob2` (breaking the fold exactly like the corpus's inlined `ShowGoalButtons`) and **vanishes from the object** (0 `TechProjectFlag` symbols in the built object — no foreign row). Probes measured: direct `!(…)` → 475; two-statement `state = …; state = !state;` → 402 (folded); `int state`/int-helper → 416 (folded); `== false` → inert; `bool ge` intermediate → 402. Retained: bool helper + `!` call = **499/1182**, built 1372 (target 1369).
- Remaining residual (wall for the next lane): the flag/negation register micro-shape (target `test dl,sete al`; built `neg cl; sbb ecx,ecx; inc cl` + slot + `and 0xff` — ~15 bytes), the currentCategory==0 branch's FindSubView/GetString/dtor sub-orderings, and the displacement cascades. The follow-up 7 scoped-`CStr255` frame finding is superseded: the frame now matches through the int-level/ViewEnable shapes without it (the `FormatTechHelper` return shape from follow-up 9 remains in place).

### Before → after (the three numbers; linked windows are the post-F8 symbol extents)

| member | equal/compared (object) | linked fd | linked db | built_stripped / target_stripped |
|---|---|---|---|---|
| UpdateScrollDisplay | 191/579 → **579/579** | 10 | 448 → **51** | 647 / 647 (was 653) |
| UpdateSlot | 472/1182 → **499/1182** | 3 | 871 → **841** | 1370 / 1369 (was 1376) |
| AddSortTech | 410/692 (unchanged) | 3 | 390 → **389** | 830 / 829 |
| DoEvent@TTechScreenPicture | 861/867 (unchanged) | 9 | 171 | 1098 / 1098 |

**63/66 exact outside relocations; 10141/11112 unmasked bytes; 13 raw exact; data 16/19 (9 raw), 240/240 unmasked data bytes.**

### Canonicalization and verification

- Fresh builds `utvw-r3a` / `utvw-r3b`, `/O2 /Ob2`, ≥4 s apart, copied to `build-a/` / `build-b/`.
- Object A SHA-256 `9e9874400eebfed604821f8b2a166fbf32249565d9347f9a72e9be84cd36d942`; object B `0ec1abc32f6b532ef1c602df3d31b2efa2f2b2b7c7bcc470a645b7aa265db1f5`; the two objects differ in exactly one byte (COFF timestamp, offset 4; `cmp -l` shows only offset 5 octal). host.exe A `45850c99…3181dd`, B `9a48e313…2aa71`.
- Evidence, public summaries, per-member linked reports and input audit regenerated for both builds. Audit: 3 sources, 3766 lines, 0 byte arrays / hex literals / inline asm / number arrays / reference sequences; 15/15 string literals in the reference; the 2 declared binary inputs are the build scripts themselves.
- Drift: start `OK` (pre-round source vs r2 canonical), mid-round `DRIFT` (expected: accepted changes vs r2 canonical — object 79877 vs 79893, i.e. the intended −16 bytes), after canonicalization **`OK` twice** (throwaway tags `utvw-drift-start/-mid/-end1/-end2`; canonical tags never passed to the drift script).
- Source digests: decls.h `f6f53da9…`, UTechViews.cpp `9473ee31…` (host.cpp unchanged `8e40ec29…`); snapshotted before every edit under `/tmp/opencode/utvw/snap-r3-*` with md5 verification on every revert.
- Probes (all measured, none shipped unless stated): DoEvent ×4 inert; UpdateSlot state spellings ×4 regressing/folding; the retained changes are the five listed above.

## Round 4

**Module stays 63/66; `?UpdateSlot@TTechScrollItemGroup` improved 499/1182 → 790/1182 object (linked 529 → 831 equal, db 841 → 539, fd 3); built_stripped 1370 vs target_stripped 1369 (+1). Object bytes 10141/11112 → 10432/11112 (+291).** Every other code member (65) and all 19 data rows verified unchanged against canonical evidence before acceptance; A==B identical counts. The third non-exact member (verified from the evidence) is `AddSortTech` — its residuals are the recorded walls, untouched.

### The decode that opened the round

Re-derived the differing regions from the stored linked report plus a raw byte dump (target `0063dfc0..0063e51a`, masked with the object's relocations). The tail (`0x460..0x559`: `active`, `FrogSetTextStyle`, the three `InstallTextStyle` calls, both EH epilogues) and the whole `cat != 1` else-branch were already byte-identical modulo relocation/shift. Three real regions remained: the state block (`0x1c2..0x21f`), the `cost1` block (`0x29c..0x357`), and the walled `cat == 0` region (`0x3b3..0x3d5`).

### SEMANTICS FIX (§5): Round 3's `ViewEnable(level, 0)` was a misread — the argument is the negated flag

Round 3 concluded "the target pushes `[esp+0x10]`, the full TechLevel result" into the `*0xac` (ViewEnable) call and shipped `field78_->ViewEnable(level, 0)`. Re-tracking the target's stack depth instruction by instruction shows the flaw: the store `mov %eax,0x18(%esp)` at `0x1df` executes at **esp-depth 8** (two arg pushes active: `push $0x0` at `0x1d0`, `push %eax` at `0x1de`), i.e. it writes **base+0x10 — level's own slot** — before the Show call. Level is dead at that point, and the ViewEnable load at `0x1ec` (`mov 0x10(%esp),%edx`, depth 0 after the callee-popped Show) therefore reads the **overwritten** value: the negated flag, not the TechLevel result. The target's own disassembly — ground truth per §5 — contains both the store and the aliasing. Further evidence in the same block: the store is 32-bit (`mov %eax`), the negation idiom is `xor eax/test dl/sete al` (a bool-not materialising a clean 32-bit value), and the flag re-enters Show (`push %eax`, no `and $0xff` reload) — all consistent with an **int** variable, not a bool. The original spelling:

```cpp
int level;
...
level = nation->TechLevel((eTechCategories)10, -1);
level = !TechProjectFlag(nation, level);   // level and state are ONE variable
field78_->Show(level, 0);
field78_->ViewEnable(level, 0);            // the 0/1 flag, NOT the TechLevel result
```

The merged single variable reproduces the target's slot reuse (level's slot overwritten by the negated value) without relying on an allocator lifetime decision. Semantics audit: the helper's `(short)level` compare reads level before the overwrite; nothing reads level afterwards; Show/ViewEnable receive the negated 0/1 — CLEARED. This supersedes the Round 3 "ViewEnable(level, 0)" fix, which remains correct about the *slot* but wrong about the *value* flowing through it.

### Two further accepted shapes (both verified directly in the target's bytes)

- **`cost1` block: `division` before `cost1`.** The target computes `GetDivision(tech_)` (with its by-value `Tech` argument copy) **before** the `CStr255 cost1(gNullChars)` construction, spilling `division` to a frame slot (`mov %eax,0x1c(%esp)` at `0x2bb`) and reloading it after the ctor (`0x2cf`) — the named-local order `int division = ...; CStr255 cost1(gNullChars);`. The candidate had `cost1` first. Reordering the declarations reproduced the GetDivision-first sequence, the spill/reload pair, and the fresh `lea` of cost1's address.
- **`cost1`'s scope ends after the FIRST `FrogAddInfoBarBehavior`.** The target destroys `cost1` at `0x32e`, *between* the two FrogAddInfoBarBehavior calls (`0x31d`, `0x34b`) — i.e. the second call (`FrogAddInfoBarBehavior(0xdae, hotId, FindSubView(0x73747267), 0)`) is OUTSIDE the scoped block in the original source. Moving it out reproduced the target's dtor position exactly, including the `lea 0x10(%esp),%ecx; movb $0x1,0x34(%esp); call` order (the built's previous `movb`-first order was an artifact of VC5 tail-merging cost1's dtor into cost2's shared tail; once the dtor sits mid-branch, inline codegen emits lea-first like the target).

### Before → after (the three numbers; linked windows are the post-F8 symbol extents)

| probe | equal/compared (object) | db | built_stripped / target | verdict |
|---|---|---|---|---|
| p1 division-first alone (old state block) | 430/1186 | 918 | 1374/1369 | rejected (regressed; +4 cascade) |
| p2 dtor-position alone (old state block) | 427/1179 | 919 | 1392/1369 | rejected (regressed; tail-merge lost, +22) |
| p3 `int state` with ViewEnable(level) kept | 405/1182 | 933 | 1376/1369 | rejected (incomplete form of the fix) |
| p4 TechProjectFlag defined after UpdateSlot | 499/1182 | 842 | — | inert, reverted |
| p5 full semantics fix (int + `!` + ViewEnable(flag)) | 582/1182 | 759 | 1365/1369 | accepted (intermediate) |
| p6 level/state merged into one variable | 582/1182 | 759 | 1365/1369 | accepted (equivalent bytes, simpler source) |
| p7 p6 + division-first | 678/1186 | 659 | 1367/1369 | accepted |
| p8 p7 + dtor-position (**shipped**) | **790/1182** | **548** | **1372/1369** | **ACCEPTED** |
| p9 hotId/level declaration-order swap | 790/1182 | 548 | — | inert, reverted |

**Shipped: UpdateSlot 499/1182 → 790/1182; linked 529 → 831 equal, fd 3, db 841 → 539; built_stripped 1370 vs target_stripped 1369 (+1).** DoEvent@TTechScreenPicture (linked 928/fd 9/db 171) and AddSortTech (linked 441/fd 3/db 389) unchanged; 63/66 and all 19 data rows held. Interaction note: p1 and p2 each regressed when measured against the *old* state block but compound to +291 on top of the semantics fix — probe order matters; a rejected shape was re-measured after the context changed.

### Walls (recorded, not ground this round)

- **The state-block negation micro-shape, ~28 bytes (`0x1c6..0x1e2`).** Target: `field78_` loaded into ECX *before* the compare, flag in DL, `xor eax/test dl/sete al`, vtable load interleaved mid-expression. Built: flag in CL first (`neg cl/sbb/inc/mov ecx,eax`, same 7 bytes), `field78_` loaded after. Everything reduces to WHEN the scheduler emits the Show-this load; probed this round: helper definition placement after UpdateSlot (inert), `== false` vs `!` (equivalent), int state (the store/push half fixed, register half not), variable merge (neutral), local declaration-order swap (inert). The load-position trigger was not found from source — recorded as the remaining UpdateSlot scheduling wall.
- **`FormatTechHelper` call shape (Round 9 wall, deeper decode added).** The target's call is `FormatTechHelper(&hidden@0x18, techIndex)` — TWO stack words (`add $0x8`), with `cost2` constructed (`gNullChars`, slot `0x10`) and destroyed (`0x425`, state 1) but **never passed as an argument** — it is a dead local in the original's `cat == 0` branch. The candidate passes `cost2` by reference (three stack words, `add $0xc`). An index-only signature reproduces the call but was measured worse in Round 9 (412/1182); the dead-local paradox is now pinned: the original's `cost2` is constructed side-effectingly and unused, which VC5 preserves.
- **The `TechIndex(Tech)` by-value copy ctor at `+0x3bb`** — follow-up 8's wall, standing, not re-attempted.
- **DoEvent's 6-byte join-block rotation and AddSortTech's deferred `push %ebp`** — standing, untouched.

### Canonicalization and verification

- Fresh builds `utvw-r4a` / `utvw-r4b`, `/O2 /Ob2`, ≥5 s apart, copied to `build-a/` / `build-b/`. The two objects are identical outside the COFF timestamp (`cmp -l`: one byte, offset 5 octal). Object A SHA-256 `d241f598e4e994d82da0512b5e006b8d134ce9f9ba475a05cfac3e41dfad029c`; object B `1a41785d255aac392fa87c1a6b6fcdae9c002e1c3c27725ea49988dd955092e8`; host.exe A `2e0db59c…f74e9b1d0af45999`, B `6cbc2b9f…b3d9813c33c8`.
- Full 66-member verification on a scratch build BEFORE acceptance: no regressions, no other member changed, 19/19 data rows unchanged (only UpdateSlot moved).
- Evidence, public summaries, per-member linked reports and input audit regenerated for both builds. Audit: 3 sources, 3767 lines, 0 byte arrays / hex literals / inline asm / number arrays / copied reference sequences; the 2 declared binary inputs are the build scripts.
- Drift: start `OK` (pre-round source vs r3 canonical), mid-round `DRIFT` (expected: accepted changes — object 79877 vs 79893), after canonicalization **`OK` twice** (throwaway tags `utvw-drift-r4-start/-mid/-end1/-end2`).
- Source digests: decls.h `f6f53da9…` and host.cpp `8e40ec29…` unchanged; UTechViews.cpp `9473ee31…` → `5260b36e…`. Snapshotted before every edit under `/tmp/opencode/utvw/snap-0..10-*` with md5 verification on every revert.

## Round 5 (repeat round — UpdateSlot region map; probe space outside the walls exhausted)

**No member moved. Module stays 63/66; UpdateSlot stays 790/1182 object (linked 831/1370 equal, fd 3, db 539; built_stripped 1370 vs target_stripped 1369).** No source change was accepted, so the Round-4 canonical builds (`utvw-r4a`/`utvw-r4b`), evidence and input audit remain valid; source digests are byte-identical to the Round-4 canonical state (decls.h `f6f53da9…`, UTechViews.cpp `5260b36e…`, host.cpp `8e40ec29…`).

### The region map (deliverable)

Method: object `.text` bytes for `?UpdateSlot@TTechScrollItemGroup@@QAEXABVTech@@@Z` (build-a, 1370 bytes, 47 relocations / 188 masked bytes) compared byte-by-byte against the pinned target window `0x63dfc0..0x63e51a`, then every differing position tested for explanation as a constant position shift (`built[i] == target[i−3]`) with the linked disassembly read side-by-side. Scratch scripts: `/tmp/opencode/utvw/map_regions.py`, `decompose.py`, `full_disas.txt`.

**392 differing unmasked bytes in 21 positional regions, all attributed:**

| attribution | offsets (function-relative) | bytes | content |
|---|---|---|---|
| **WALL 1** — negation micro-shape (Round 4, 5 probes) | `0x1c6..0x1e3` | **28** | target: flag in DL (`xor edx;setge dl;xor eax;test dl;sete al`) with the `field78_` Show-this load interleaved mid-expression (`mov (%ecx),%edx` between `test` and `sete`); built: flag in CL first (`neg cl;sbb;inc;mov ecx,eax`), `field78_` loaded after, slot store + `push %eax` identical |
| **WALL 2** — `TechIndex(Tech)` by-value copy ctor (follow-up 8) | `0x3b5..0x3c1` | **12** | target: `mov %esp,%ecx; mov %esp,0x1c(%esp); push %edi; call 0x40a4cf` (out-of-line copy ctor) then `call TechIndex`; built: the copy inlined (`mov (%edi),%ecx; mov %esp,%eax; mov %esp,0x1c(%esp); mov %ecx,(%eax)`), **2 bytes shorter** — the −2 of the +3 net shift |
| **WALL 3** — `FormatTechHelper` call arity (Round 9) | `0x3c5..0x3d1` (+3 onset bytes at `0x3d5..0x3d8`) | **12** (+3) | target: two stack words (`push %eax; lea 0x18(%esp),%ecx; push %ecx; call; add $0x8,%esp`) with `cost2` a dead local; built: three stack words (`push %eax; lea %edx=&desc; lea %eax=&cost2; push; push; call; add $0xc,%esp`) — **5 bytes longer**, the +5 of the +3 net shift (the `add $0xc` tail is counted in the cascade row below by the positional split) |
| CASCADE — constant +3 shift | `0x3a` (1), `0x354` (1), `0x3d5..0x55a` (338) | **340** | every byte equal under the shift: the tail from the `FormatTechHelper` cleanup onward is byte-identical modulo +3 (verified as one continuous shift run `0x3d8..0x55a`; its first 3 positional bytes are WALL 3's `add $0xc` tail); `0x3a` is the `je` exit displacement (`0f 84 02…` → `0f 84 05…`, exit block `0x63e500` → `0x63e503`) and `0x354` the `jmp` join displacement (`e9 d8…` → `e9 db…`, `0x63e3f0` → `0x63e3f3`) — both targets sit exactly +3, the net of WALL 2's −2 and WALL 3's +5 |

**52 independent wall bytes by the positional split (WALL 3's true content is 15 counting the `add $0xc` tail); 340 cascade bytes; total 392.** No differing byte exists outside the three recorded walls. The frame (`sub $0x1c`), both EH state maps (states 0–4), the `cat != 1` else-branch, the `cost1` block, and the whole tail (`active`, `FrogSetTextStyle`, the three `InstallTextStyle` calls, both epilogues) are byte-equal — either positionally or under the +3 alignment.

### Probe (round scope): the one untried placement, measured, inert

- **p1 — `TechProjectFlag` defined BEFORE its caller** (definition moved above `UpdateSlot`, forward declaration removed). Round 4's p4 had tried definition-*after* (inert); before was untried. Result: **byte-inert** — UpdateSlot byte-identical to the canonical object (same 790/1182, same extent 1370, same 47 relocation offsets), object compiled to scratch tag `utvw-r5p1` with `/O2 /Ob2`, source hash verified before/after build. **Reverted** (md5-verified against snapshot `snap-2-p1`); drift `OK` after revert.

### Probe families with no remaining target (verified from the map, not probed)

- **Vanishing-helper decomposition**: the only complex regions left ARE the three walls; the mechanism's negation-block result is itself the current built shape (the helper inlines to `neg/sbb/inc`). Decomposing further means grinding a forbidden wall.
- **ViewEnable arg discipline on sibling call sites**: every `ViewEnable`/`Show` site (`info` `0x0a4..0x0e2`, `field78_` level/flag `0x1a9..0x1b5`, `field74_` active `0x4a2..0x4b8`) sits in a byte-equal or shift-equal position — the discipline is already applied everywhere it can reach.
- **TU order of `UpdateSlot` itself**: it is already in target-address order; its only same-TU callee is `TechProjectFlag`, whose placement is now inert in BOTH directions (after: Round 4 p4; before: this round p1). VC5 codegen is per-function, so no cross-function order lever remains.

### Verdict

**UpdateSlot is wall-closed**: its entire remaining difference is the 52 bytes of the three recorded, forbidden walls plus 340 positional-cascade bytes that cannot move without breaking one of them. A future lane should not spend calls here unless one of the three walls is first overturned by new evidence (the per-site copy-ctor split needs a compiler-intrinsic distinction follow-up 8 proved unrecoverable; the call-arity wall needs the original's dead-local paradox; the negation micro-shape needs the scheduler's load-position trigger). Module completion state confirmed: **63/66, `DoEvent@TTechScreenPicture` (6-byte join rotation) and `AddSortTech` (deferred `push %ebp`) remain the only opens, both walled — reported, not integrated.**

### Canonicalization and verification

- No accepted change ⇒ no canonical regeneration; `build-a`/`build-b` and all evidence stay at the Round-4 state (`object digest A d241f598…`).
- Drift: start `OK` (`utvw-drift-r5-start`), after p1's revert `OK` (`utvw-drift-r5-afterp1`), end **`OK` twice** (`utvw-drift-r5-end1/-end2`; all throwaway tags, canonical tags never passed to the script).
- Snapshots: `snap-1-baseline` (pre-round, md5-verified), `snap-2-p1` (before the p1 edit, md5-verified revert).
- Scratch: `/tmp/opencode/utvw/` (`map_regions.py`, `decompose.py`, `score_uslot.py`, `regions.txt`, `full_disas.txt`); the `utvw-r5p1` scratch object was deleted after the verdict.
## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`) and
  replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"`. `src/UTechViews.cpp` and `src/host.cpp` untouched
  (no field renames or link stubs needed).
- **`_$E` remap:** none (`members.json` has 0 `_$E` rows; untouched).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp): object **63/66** exact outside relocations (**10432/11112** B, 13 raw exact, 2246 reloc B), linked **13/66** exact (**576** B; **13/66** padded, **672** B), gaps **10/10** exact (192 B, 3 layout diffs), data **16/19** exact outside relocs (9 raw exact, 240/240 B, 720 reloc B);
  0 object-field diffs, 0 linked/data diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline (109 `.text` sections, 14956 B identical).
- Input audit regenerated (`source_files=4`, `source_lines=3843`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=15/16` in reference — only `#include "tcommand.h"` new; `empty_bodies` 284→285). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`utvw-{a,b}.json`, `-public.json`, `reports-utvw-{a,b}/`, `input_audit_utvw_{private,public}.json`).
- Canonical digests (`utvw-{a,b}-public.json`): `identity.module` `6b14b747491e98e7f9b4e1a7cd9997e2746bade44f3897e2078de01940783766` (unchanged);
  `build-a` object `dd37e57017709519ff65055de6c2a8c4581fd2c3e0b0e94ebf68ce07bc7abc82`, exe `31da30f621e91fa8642459535243da1d094c3c7d04f38794787a5d4d6054d42a`;
  `build-b` object `ad80344abb628e56f7e42faa195939a08d0494ef74d162027346c1a6feb75c29`, exe `b5d942599f831787381fd3f2eb471fe181e5c2a2e6faf8e5df3f13a8af3ec392`.
