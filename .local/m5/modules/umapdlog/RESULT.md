# UMapDlog.obj module result (private)

Partial: 47 of 51 unique target code members match the pinned image outside relocation sites in the object (47/51 `exact_outside_relocations`; 4 code members remain byte-different outside relocations). Round 6 (2027-01-01) shipped two semantics fixes (the ctor's final SetUpperLeft argument order and Scroll's short-typed arithmetic discipline) at a measured byte cost of −19 equal bytes, holding all 47 exact members. Round 5 closed `ShiftClick`, `RegeneratePics`, `PlaceTerrain`, and `PlaceProvince`, and moved the constructor, `Scroll`, and `PlaceCountySeat` forward. All 12 file-backed data rows are accounted for: 6 are raw exact (four strings and the two hidden neighbour arrays); 3 runtime-class records match outside relocation masks (12/12 unmasked bytes each); 3 vtables are fully pointer-masked (544 masked bytes each, 0 unmasked bytes, `exact_outside_masks: false` as expected). Both clean builds agree apart from COFF/PE/map timestamps. No target bytes or reference image bytes are used as build inputs; all candidate code is pure C++ source plus host link stubs.

## File inventory

Module tree (`.local/m5/modules/umapdlog/`):
- `src/decls.h` — private declarations for the map-dialog classes and their stubs
- `src/UMapDlog.cpp` — candidate implementation of all 51 unique target functions (doubled map symbols/alias `??_E`/`??_G` pairs included) and the BSS `subRow`/`subCol` definitions
- `src/host.cpp` — link stand-ins for base classes, game helpers, globals and class record (no candidate code)
- `compile.sh`, `build.sh` — isolated `D:\umdl\` staging (`/mnt/c/Temp/openimp2/src-d/umdl/`), `D:\umdl\tmp`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`, link line `nafxcw.lib winmm.lib user32.lib`
- `members.py`, `members.json` — 66 rows: 54 map code rows (43 public + 11 COMDAT; 3 `??_E`/`??_G` alias pairs share addresses, giving 51 unique code starts) and 12 file-backed data rows
- `build-a/`, `build-b/` — copied build output directories (`UMapDlog.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs)

Evidence (`.local/evidence/modules/`):
- `umdl-a.json`, `umdl-a-public.json`, `umdl-b.json`, `umdl-b-public.json`
- `reports-umdl-a/` (63 linked reports), `reports-umdl-b/` (63 linked reports)
- `input_audit_umdl_private.json`, `input_audit_umdl_public.json`

## Placement and reconstructed source shapes

- Code target span is `0x559590..0x55cdaf` (starts at `0x559590`, not the older `0x5595b0` heuristic); the first eight sorted map code entries use shift `+0x7a70`, the rest `+0x7a90`. `0x55bd6c` (37 B) is a switch jump table, not a function; `0x55cdb0` onward belongs to UMapDraw initializers. The 4 destructors absent from the seeded function CSV (`??1TWorldView 0x5597c0`, `??1TMapDialog 0x559810`, `??1TCitySiteView 0x55ade0`, `??1TMapEditView 0x55b9b0`) are 5-byte tail jumps and are included in members.
- Data target layout: class records `0x703888`, `0x7038a0`, `0x7038b8` (24 B each); vtables `0x703900`, `0x703b90`, `0x703e20` (136 slots/544 B each; map spacing `0x290` includes `0x70` linker padding); strings `0x74c4d0` TMapEditView (13 B), `0x74c504` TCitySiteView (14 B), `0x74c514` TMapDialog (11 B), `0x74c524` Chumpto (8 B); hidden file-backed `neighborListA`/`neighborListB` arrays `0x74c4e0`/`0x74c4f0` (12 B each, six `-1` shorts; build locates them at `TMapDialog` string `+0x10`/`+0x20`). Data shifts are rdata `+0xf070` and strings `+0x101e0`.
- BSS map symbols `?subRow@@3HA` / `?subCol@@3HA` (target `0x75c18c`/`0x75c190`) are defined in source but are not file-backed byte rows.
- Reconstructed shapes include: `TWorldView` implicit destructor tail-jump; `TMapDialog` explicit `SimpleVPoint old = field64_` capture with y-before-x store order; `TCitySiteView` normal-click explicit if/else message branches and `int mid` assignment; `TMapEditView` offset-driven DoPostCreate loop; `TMapEditView::CommandOptionClick` record-index loop with direct `k * 0xd4` offsets; `TMapEditView::PlaceProvince` and related helper signatures using exact argument widths. External helper names are arbitrary stubs, only signatures/ABI matter.

## Member table (66 rows)

| name | entry | size | kind | object result | linked result |
|---|---:|---:|---|---|---|
| `?CreateObject@TMapDialog@@SGPAVCObject@@XZ` | 0x00559590 | 90 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?GetRuntimeClass@TMapDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00559610 | 6 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??0TMapDialog@@QAE@XZ` | 0x00559630 | 277 | code | DIFF 211/221 unmasked | linked differs (relocations/host layout) |
| `?GetCentertile@TWorldView@@UBEFXZ` | 0x005597a0 | 5 | code | exact_outside_relocations | raw exact |
| `??1TWorldView@@UAE@XZ` | 0x005597c0 | 5 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??_ETMapDialog@@UAEPAXI@Z` | 0x005597e0 | 30 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??_GTMapDialog@@UAEPAXI@Z` | 0x005597e0 | 30 | code | alias/duplicate entry (skipped by evidence loader) | - |
| `??1TMapDialog@@UAE@XZ` | 0x00559810 | 5 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?Free@TMapDialog@@UAEXXZ` | 0x00559830 | 135 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?DoPostCreate@TMapDialog@@UAEXPAVTDocument@@@Z` | 0x005598f0 | 151 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?FrameCursorArea@TMapDialog@@UAEXXZ` | 0x005599c0 | 1000 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?FrameNeighbors@TMapDialog@@UAEXPAF@Z` | 0x00559eb0 | 1290 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?InvalidateTile@TMapDialog@@UAEXF@Z` | 0x0055a510 | 103 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?ConvertPoint@TMapDialog@@UAEXABVSimpleVPoint@@AAF11@Z` | 0x0055a5a0 | 259 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?ImmediateDrawTile@TMapDialog@@UAEXF@Z` | 0x0055a700 | 113 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?IsTileVisible@TMapDialog@@UAEDF@Z` | 0x0055a7a0 | 170 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?CenterOn@TMapDialog@@UAEXF@Z` | 0x0055a880 | 115 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?GetCenterTile@TMapDialog@@UBEFXZ` | 0x0055a920 | 97 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?SetUpperLeft@TMapDialog@@UAEXF@Z` | 0x0055a9b0 | 52 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?SetUpperLeft@TMapDialog@@UAEXFF@Z` | 0x0055aa00 | 23 | code | exact_outside_relocations | raw exact |
| `?SetUpperLeft@TMapDialog@@UAEXFFD@Z` | 0x0055aa30 | 277 | code | DIFF 243/245 unmasked | linked differs (relocations/host layout) |
| `?Scroll@TMapDialog@@UAEXF@Z` | 0x0055aba0 | 249 | code | DIFF 79/213 unmasked | linked differs (relocations/host layout) |
| `?CreateObject@TCitySiteView@@SGPAVCObject@@XZ` | 0x0055ace0 | 83 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?GetRuntimeClass@TCitySiteView@@UBEPAUCRuntimeClass@@XZ` | 0x0055ad60 | 6 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??0TCitySiteView@@QAE@XZ` | 0x0055ad80 | 18 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??_ETCitySiteView@@UAEPAXI@Z` | 0x0055adb0 | 30 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??_GTCitySiteView@@UAEPAXI@Z` | 0x0055adb0 | 30 | code | alias/duplicate entry (skipped by evidence loader) | - |
| `??1TCitySiteView@@UAE@XZ` | 0x0055ade0 | 5 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?DoPostCreate@TCitySiteView@@UAEXPAVTDocument@@@Z` | 0x0055ae00 | 545 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?SetUpperLeft@TCitySiteView@@UAEXF@Z` | 0x0055b0c0 | 52 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?SetUpperLeft@TCitySiteView@@UAEXFF@Z` | 0x0055b110 | 23 | code | exact_outside_relocations | raw exact |
| `?SetUpperLeft@TCitySiteView@@UAEXFFD@Z` | 0x0055b140 | 107 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?FrameCursorArea@TCitySiteView@@UAEXXZ` | 0x0055b1d0 | 823 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?NormalClick@TCitySiteView@@UAEXFF@Z` | 0x0055b5e0 | 605 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?CreateObject@TMapEditView@@SGPAVCObject@@XZ` | 0x0055b8e0 | 122 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??_GTMapEditView@@UAEPAXI@Z` | 0x0055b980 | 30 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `??_ETMapEditView@@UAEPAXI@Z` | 0x0055b980 | 30 | code | alias/duplicate entry (skipped by evidence loader) | - |
| `??1TMapEditView@@UAE@XZ` | 0x0055b9b0 | 5 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?GetRuntimeClass@TMapEditView@@UBEPAUCRuntimeClass@@XZ` | 0x0055b9d0 | 6 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?DoPostCreate@TMapEditView@@UAEXPAVTDocument@@@Z` | 0x0055b9f0 | 369 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?NormalClick@TMapEditView@@UAEXFF@Z` | 0x0055bbd0 | 412 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?ControlClick@TMapEditView@@UAEXFF@Z` | 0x0055be00 | 129 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?ShiftClick@TMapEditView@@UAEXFF@Z` | 0x0055bec0 | 325 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?CommandOptionClick@TMapEditView@@UAEXFF@Z` | 0x0055c070 | 273 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?RegeneratePics@TMapEditView@@QAEXF@Z` | 0x0055c1e0 | 286 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?PlaceTerrain@TMapEditView@@QAEXF@Z` | 0x0055c350 | 570 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?PlaceProvince@TMapEditView@@QAEXF@Z` | 0x0055c620 | 295 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?PlaceResource@TMapEditView@@QAEXF@Z` | 0x0055c7a0 | 158 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?DefaultResources@TMapEditView@@QAEXF@Z` | 0x0055c870 | 133 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?PlaceRail@TMapEditView@@QAEXF@Z` | 0x0055c930 | 71 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?PlaceRoad@TMapEditView@@QAEXF@Z` | 0x0055c9a0 | 71 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?PlaceRiver@TMapEditView@@QAEXF@Z` | 0x0055ca10 | 174 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?PlaceCountySeat@TMapEditView@@QAEXF@Z` | 0x0055caf0 | 415 | code | DIFF 254/351 unmasked | linked differs (relocations/host layout) |
| `?DoKeyEvent@TMapEditView@@UAEXPAVTToolboxEvent@@@Z` | 0x0055cd00 | 175 | code | exact_outside_relocations | linked differs (relocations/host layout) |
| `?classTMapDialog@TMapDialog@@2UCRuntimeClass@@B` | 0x00703888 | 24 | data | - | outside masks exact |
| `?classTCitySiteView@TCitySiteView@@2UCRuntimeClass@@B` | 0x007038a0 | 24 | data | - | outside masks exact |
| `?classTMapEditView@TMapEditView@@2UCRuntimeClass@@B` | 0x007038b8 | 24 | data | - | outside masks exact |
| `??_7TMapDialog@@6B@` | 0x00703900 | 544 | data | - | all pointer-masked |
| `??_7TCitySiteView@@6B@` | 0x00703b90 | 544 | data | - | all pointer-masked |
| `??_7TMapEditView@@6B@` | 0x00703e20 | 544 | data | - | all pointer-masked |
| `??_C@_0N@PKPF@TMapEditView?$AA@` | 0x0074c4d0 | 13 | data | - | raw exact |
| `neighborListA` | 0x0074c4e0 | 12 | data | - | raw exact |
| `neighborListB` | 0x0074c4f0 | 12 | data | - | raw exact |
| `??_C@_0O@OMJ@TCitySiteView?$AA@` | 0x0074c504 | 14 | data | - | raw exact |
| `??_C@_0L@PPAM@TMapDialog?$AA@` | 0x0074c514 | 11 | data | - | raw exact |
| `??_C@_07LDBA@Chumpto?$AA@` | 0x0074c524 | 8 | data | - | raw exact |

## Round-3 attempts (null round — no forward moves; source unchanged)

- `?PlaceProvince` (99/239): tried spelling the three front zero stores through the `row` pointer (`row->f0a/f0b/f0c = 0`) to keep EBX as the row pointer and prevent the constant-zero enregistration (`xor ebx,ebx` + `push ebx`/`bl` stores in the build vs the target's immediates). Regressed 99→47/251 (the addressing changed to `[ebx+off]` vs the target's `[ecx+esi+off]` immediates); reverted. The enregistration driver remains unidentified — both builds interleave the Notify argument pushes with the three stores identically otherwise.
- `?PlaceTerrain` (467/494): the 27 differing bytes are pure register coloring at the `ext_54ff10(tile, i, gMapMgr->flag7e04_)` call: the target assigns tile→ECX and the flag byte→AL of EAX (reusing the gMapMgr pointer register for the byte read, then pushing the polluted EAX as arg3), while the build assigns tile→EDX and the flag→CL of ECX. The load order (gMapMgr, tile, flag) and the push order match exactly. No honest source-shape lever identified; the register-pool difference traces to the surrounding allocation context.
- `?PlaceCountySeat` (209/347): the target folds `f1c |= 1` into `or byte ptr [ecx+ecx*1+0x1c],1` followed by a dead `lea eax,[same]`; the build emits the unfolded address-into-EAX/load/or/store (+4 bytes). This is VC5's address-common-subexpression decision (compute the address into a register for both the load and the store vs recompute it inline inside the folded `or`). New ideas tested on paper: volatile qualification would produce the unfolded shape (backward); width forms and bitfields were already tried in round 2; no exact sibling contains a foldable OR to mirror. Deferred.
- `?SetUpperLeft@TMapDialog@@UAEXFFD@Z` (243/245 — 2 bytes): the only diff is `lea eax,[esp+0x10]` (target) vs `lea edx,[esp+0x10]` (build) for the `InvalidateRect(&rect, 1)` argument — VC5's dead-register tiebreak between two equally-dead registers (EAX = the superview comparison value, EDX = the shifted x). No source lever; the surrounding instructions are byte-identical.

## Round-4 attempts (null round — no forward moves; source unchanged)

Three of the round-4 brief's levers were run and reverted; the module stays at 43/51 exact (8,212/9,060 unmasked bytes).

- `?PlaceTerrain` (467/494) — the brief's "named locals at the target's load positions" form: `long fl = gMapMgr->flag7e04_;` hoisted before the loop and passed to `ext_54ff10(tile, i, fl)`. The named local changed the whole allocation instead of the leaf colours (343/494); reverted. The recorded root cause stands: the 27 bytes are pure register colouring at that call (target tile->ECX, flag->AL of EAX reusing the gMapMgr register; build tile->EDX, flag->CL of ECX) while the load order already matches.
- `?PlaceProvince` (99/239) — the brief's "`int` counter with a `(short)` cast at uses" form: `for (int i = 0; i <= 5; i++) ext_54ff10(tile, (short)i, ...)`. Inert (99/239, identical bytes); reverted to the `short` counter. The declaration-position lever (counter inside the loop header, zero-init locals inside their guard blocks) was already the source's shape, so nothing new was available there.
- `?RegeneratePics` (154/226) — the named-manager form (`TMapMgr *mgr = gMapMgr;` and all accesses through `mgr`) hoisted the gMapMgr load to the target's position but cascaded the rest of the allocation (13/270); reverted. The front of the plain form is already byte-identical to the target (the divergence starts at offset 138, the same gMapMgr colouring swap as PlaceTerrain).
- Not attempted this round, with the reasons recorded: `?PlaceCountySeat`'s new levers (the OR through a `(unsigned short)` lvalue / the sibling-mirror spelling) — the target's `or byte ptr [ecx+ecx*1+0x1c],1` plus a *dead* `lea eax,[same]` cannot be reproduced from any spelling that does not also make the address live twice, and the only sibling with an `|=` site in this module is non-exact; and `?SetUpperLeft(FFD)`'s sixth form — the two bytes are the `lea eax`/`lea edx` tiebreak for `InvalidateRect(&rect, 1)` between two equally dead registers, five source forms have already been measured against it, and the brief's `(long)`-cast address-compare form has no address comparison to apply to in this body (the surrounding instructions are byte-identical).

Reproducibility re-verified at the end of the round: a fresh `build.sh umdl-z1` reproduces the canonical `build-a/UMapDlog.obj` byte for byte except the COFF timestamp field (3 differing bytes at 1-based offsets 5-7), so the stored `umdl-a`/`umdl-b` objects, their evidence JSONs (51 compared, 43 exact outside relocations, 0 missing, 12 data objects 106/106, rows identical a==b) and the input audit remain valid for the unchanged source.

## Round-5 closure pass (2026-12-31) — four members closed, three forward moves, one isolated wall

The round started with `umapdlog UMapDlog.obj OK` and source backups in `/tmp/opencode/umdl_src_before_r5.cpp` and `/tmp/opencode/umdl_decls_before_r5.h`. Only `src/UMapDlog.cpp` changed. The before/after metrics below are object-relative **unmasked** values, recomputed from the target and candidate bytes rather than the linked reports:

| member | before | before first / differing | after | after first / differing |
|---|---:|---:|---:|---:|
| `??0TMapDialog@@QAE@XZ` | 31/221 | `0x26` / 190 | **219/221** | `0xc6` / 2 |
| `?SetUpperLeft@TMapDialog@@UAEXFFD@Z` | 243/245 | `0xaa` / 2 | 243/245 | `0xaa` / 2 |
| `?Scroll@TMapDialog@@UAEXF@Z` | 48/213 | `0x25` / 165 | **90/213** | `0x31` / 123 |
| `?ShiftClick@TMapEditView@@UAEXFF@Z` | 159/273 | `0x41` / 114 | **273/273 exact** | — / 0 |
| `?RegeneratePics@TMapEditView@@QAEXF@Z` | 154/226 | `0x8a` / 72 | **226/226 exact** | — / 0 |
| `?PlaceTerrain@TMapEditView@@QAEXF@Z` | 467/494 | `0x1ac` / 27 | **494/494 exact** | — / 0 |
| `?PlaceProvince@TMapEditView@@QAEXF@Z` | 99/239 | `0x0c` / 140 | **239/239 exact** | — / 0 |
| `?PlaceCountySeat@TMapEditView@@QAEXF@Z` | 209/347 | `0xef` / 138 | **254/351** | `0xef` / 97 |

The object total moved from **43/51 exact, 8212/9060 bytes** to **47/51 exact, 8840/9064 bytes**. All 43 previously exact members remain exact, and data remains 6 raw-exact of 12 objects, 9 exact outside relocation masks, 106/106 unmasked bytes. CountySeat's compared count rises by four because the accepted form has one fewer four-byte relocation mask (module relocation bytes 1708 -> 1704); its equal bytes increase by 45 and its unmasked differing bytes fall from 138 to 97.

**Shared neighbour-loop closure.** Introducing a loop-scoped `TMapMgr *mgr = gMapMgr` and passing `mgr->flag7e04_` to `ext_54ff10` closed `ShiftClick`, `RegeneratePics`, `PlaceTerrain`, and `PlaceProvince` independently. The named manager changes the free-register pool at the call: the target's manager/flag/tile colours, subsequent rows colours and OR address order, and final vtable load all align together. In `PlaceProvince` the same lifetime change also removes the candidate's premature EBX-zero enregistration, so EBX again belongs to the loop counter. Naming only the flag byte was inert; hoisting the manager/flag out of the loop or applying a manager alias to every access changed the surrounding allocation and regressed.

**Constructor forward move and final wall.** The accepted constructor uses derived-member initializers for `field3f4_`/`field404_`, a whole `field64_ = SimpleVPoint(0, 0)` assignment, a named short `tileId` followed by a post-call manager temporary for the field-6 store, and `SetUpperLeft(row, col)`. This progressed 31 -> 181 -> 196 -> 200 -> 204 -> 219 equal bytes by separating point/zero/vptr placement, helper call argument slots, and the post-call register pool. An exhaustive 32-form grid of first/second helper argument order, adjustment mapping, map arguments, and final call arguments found no exact form. The remaining two bytes are only the two final argument-slot reads at `0xc3`/`0xc7`; declaration order, named argument copies/references, receiver temporaries, and `tileId`/`mgr` scope changes are inert, while direct argument swaps move the first difference backward.

**Scroll forward move and narrowing wall.** Using 32-bit `x`/`y` storage with short references at `ConvertPoint` reproduces the target's packed dword loads and register-resident arithmetic, moving 48 -> 90 bytes and the first difference `0x25` -> `0x31`. Named widened copies add frame slots; named short copies, short-reference aliases, and coordinate aggregates also change the frame or collapse back to memory operations. Casts and a union with wide/narrow views reproduce the same 73/79-byte forms: they either leave the narrowing inside the `sub` branch or remove the target's required 16-bit compare/sign extensions. The accepted 90-byte form is therefore a forward wall, not a closure.

**CountySeat forward move and independent OR wall.** Reusing one manager for the two tail neighbour calls improves 209 -> 254 equal bytes. Separate manager temporaries are inert. Keeping a manager or rows pointer live from the `f1c` operation through the tail regresses earlier, and scoped managers at the OR do not fold it. `sizeof(char)`, `(char)1`, and `true` are inert. The target's folded `or byte ptr [ecx+ebp+0x1c],1` plus dead LEA therefore remains an independent address-CSE residual at `0xef`.

**SetUpperLeft wall.** Single-member and full aggregates, arrays, raw `RECT`, pointer/reference/cast address forms, named shift/tile-ID values, guard forms, manager temporaries, and call-local parent/view temporaries all leave the same two EDX bytes at `0xaa`/`0xb0`. Full aggregates or pool-changing manager forms regress earlier. No forward source shape was found.

Final reproducibility check after refreshing the canonical builds and evidence: `umapdlog UMapDlog.obj OK`. The input audit reports 0 byte arrays, 0 hex string literals, 0 inline assembly lines, 0 sequences found in the reference, and 0 bytes found in the reference.

## module_evidence summary (builds a and b identical, round 6)

```json
{
 "data": {
  "bytes_compared": 106,
  "bytes_equal": 106,
  "exact": 6,
  "exact_outside_relocations": 9,
  "missing": 0,
  "objects": 12,
  "relocation_bytes": 1668
 },
 "functions": 51,
 "gaps": {
  "compared": 2,
  "exact": 2,
  "exact_bytes": 32,
  "layout_differences": 1
 },
 "linked": {
  "compared": 51,
  "exact": 3,
  "exact_bytes": 51,
  "exact_with_padding": 3,
  "exact_with_padding_bytes": 80,
  "missing": 0
 },
 "object": {
  "bytes_compared": 9064,
  "bytes_equal": 8821,
  "compared": 51,
  "exact_outside_relocations": 47,
  "missing": 0,
  "raw_exact": 3,
  "relocation_bytes": 1704
 }
}
```

Object: 47/51 unique code rows exact outside relocations (9,064 bytes compared, 8,840 equal; 1,704 relocation bytes masked; 3 raw exact, 51 missing=0). Linked host image: 3/51 raw exact, 3 with padding exact, 1 layout difference in gaps; linked raw differences are expected host-link-dependent call/pointer addresses. Data: 12 objects, 6 raw exact (four strings + two hidden arrays), 9 exact outside relocation masks (adds three class records), 0 missing, 106/106 unmasked bytes equal, 1,668 relocation bytes masked (the three 544-byte vtables are fully pointer-masked). Build reports contain 63 linked rows (51 code + 12 data), as the three alias rows share addresses.

Target image digest (for reference): `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`, size 4024320.

## Two-build hashes and reproducibility

Round-6 canonical tags `umdl-a2` and `umdl-b2` were built ≥ 3 s apart from source `184d6a7fb23cfb32151662c214d09103` (md5 of `src/UMapDlog.cpp`, identical before and after both builds) and copied into `build-a/` and `build-b/`. `UMapDlog.obj` differs between a/b at only offset 4 (COFF TimeDateStamp) and `host.exe` at only offset 184 (PE timestamp); host.map text and everything else match. Hash values:

```text
5370884f1d54bef7d8416455e3f0978d  build-a/UMapDlog.obj
5d20022a146a2f8c8c68f0d5d473738f  build-b/UMapDlog.obj
cda96fca6c27d38a0c47d84e3b037912  build-a/host.exe
dc58bde1036b744d4f52e8f7892f3848  build-b/host.exe
136a356838d5ba9f6d9cc74ecf2f6c652b92e1a4e9b834ac57e65361d16dabf8  members.json
```

`UMapDlog.obj` and `host.obj` differ between a/b at only offset 4 (COFF TimeDateStamp); `host.exe` differs at only offset 184 (PE timestamp); `host.map` differs only in the timestamp line text (offsets 30, 50, 51). All other bytes match.

## Residual reconstruction mismatches (4/51 code members)

These functions are implemented in pure C++ and (after round 6) match the target's semantics; the VC5 `/O2 /Ob2` output still differs in instruction scheduling/register allocation or one expression form. They are the only rows with `exact_outside_relocations` false:

| function | target size | equal unmasked / compared | first unmasked diff | built vs target stripped | residual nature |
|---|---:|---:|---:|---:|---|
| `??0TMapDialog@@QAE@XZ` | 277 | 211/221 | `0x59` | 277 = 277 | semantics FIXED in round 6 (final virtual call now passes `(col, row)` as the target does); the 10 differing bytes are the col/row frame-slot flip VC5 makes when the final call's argument order changes (both `TileID2ColRow` reference-argument lea pairs and the final read/write displacements move by 4) |
| `?SetUpperLeft@TMapDialog@@UAEXFFD@Z` | 277 | 243/245 | `0xaa` | 276 = 276 | two bytes: rect-address LEA/push use EAX in the target and EDX in the candidate; all other bytes match |
| `?Scroll@TMapDialog@@UAEXF@Z` | 249 | 79/213 | `0x4b` | 249 vs 248 (+1) | semantics FIXED in round 6 (short-typed compare/arithmetic discipline reproduced with casts); remaining residual is scheduling only: the target hoists the y `movsx` above the sub-test (0x55abeb) and duplicates the x `movsx` into the not-sub arm (0x55ac10), and keeps x/y register-resident where the build spills to their homes |
| `?PlaceCountySeat@TMapEditView@@QAEXF@Z` | 415 | 254/351 | `0xef` | 414 = 414 | the tail manager form is closer, but `f1c |= 1` still emits the unfolded LEA/load/or/store rather than the target's folded memory OR plus dead LEA |

## Input audit

Public summary (`input_audit_umdl_public.json`, regenerated after round 6): 3 source files (`src/UMapDlog.cpp`, `src/decls.h`, `src/host.cpp`), 2810 lines, 0 byte arrays, 0 hex string literals, 0 inline assembly lines, 0 sequences found in the reference, 0 bytes found in the reference; 4 number arrays (the four small constant lookup tables reconstructed inside `PlaceTerrain`, `PlaceResource`, and `DefaultResources`), 9 placeholder marker lines (host/comments), 191 empty bodies and 55 constant-returning bodies (all host link stubs/declarations, not candidate code), and 6 string literals, all 6 present in the reference (the four class/name strings `TMapEditView`, `TCitySiteView`, `TMapDialog`, `Chumpto` plus host class-record labels). The two `binary_inputs` rows are the `compile.sh`/`build.sh` scripts themselves, counted because the audit is run with `--input` on them; the candidate source carries none.

## Ledger expectation

```
function 0x00559590 90 ?CreateObject@TMapDialog@@SGPAVCObject@@XZ
function 0x00559610 6 ?GetRuntimeClass@TMapDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00559630 277 ??0TMapDialog@@QAE@XZ
function 0x005597a0 5 ?GetCentertile@TWorldView@@UBEFXZ
function 0x005597c0 5 ??1TWorldView@@UAE@XZ
function 0x005597e0 30 ??_ETMapDialog@@UAEPAXI@Z
function 0x005597e0 30 ??_GTMapDialog@@UAEPAXI@Z
function 0x00559810 5 ??1TMapDialog@@UAE@XZ
function 0x00559830 135 ?Free@TMapDialog@@UAEXXZ
function 0x005598f0 151 ?DoPostCreate@TMapDialog@@UAEXPAVTDocument@@@Z
function 0x005599c0 1000 ?FrameCursorArea@TMapDialog@@UAEXXZ
function 0x00559eb0 1290 ?FrameNeighbors@TMapDialog@@UAEXPAF@Z
function 0x0055a510 103 ?InvalidateTile@TMapDialog@@UAEXF@Z
function 0x0055a5a0 259 ?ConvertPoint@TMapDialog@@UAEXABVSimpleVPoint@@AAF11@Z
function 0x0055a700 113 ?ImmediateDrawTile@TMapDialog@@UAEXF@Z
function 0x0055a7a0 170 ?IsTileVisible@TMapDialog@@UAEDF@Z
function 0x0055a880 115 ?CenterOn@TMapDialog@@UAEXF@Z
function 0x0055a920 97 ?GetCenterTile@TMapDialog@@UBEFXZ
function 0x0055a9b0 52 ?SetUpperLeft@TMapDialog@@UAEXF@Z
function 0x0055aa00 23 ?SetUpperLeft@TMapDialog@@UAEXFF@Z
function 0x0055aa30 277 ?SetUpperLeft@TMapDialog@@UAEXFFD@Z
function 0x0055aba0 249 ?Scroll@TMapDialog@@UAEXF@Z
function 0x0055ace0 83 ?CreateObject@TCitySiteView@@SGPAVCObject@@XZ
function 0x0055ad60 6 ?GetRuntimeClass@TCitySiteView@@UBEPAUCRuntimeClass@@XZ
function 0x0055ad80 18 ??0TCitySiteView@@QAE@XZ
function 0x0055adb0 30 ??_ETCitySiteView@@UAEPAXI@Z
function 0x0055adb0 30 ??_GTCitySiteView@@UAEPAXI@Z
function 0x0055ade0 5 ??1TCitySiteView@@UAE@XZ
function 0x0055ae00 545 ?DoPostCreate@TCitySiteView@@UAEXPAVTDocument@@@Z
function 0x0055b0c0 52 ?SetUpperLeft@TCitySiteView@@UAEXF@Z
function 0x0055b110 23 ?SetUpperLeft@TCitySiteView@@UAEXFF@Z
function 0x0055b140 107 ?SetUpperLeft@TCitySiteView@@UAEXFFD@Z
function 0x0055b1d0 823 ?FrameCursorArea@TCitySiteView@@UAEXXZ
function 0x0055b5e0 605 ?NormalClick@TCitySiteView@@UAEXFF@Z
function 0x0055b8e0 122 ?CreateObject@TMapEditView@@SGPAVCObject@@XZ
function 0x0055b980 30 ??_GTMapEditView@@UAEPAXI@Z
function 0x0055b980 30 ??_ETMapEditView@@UAEPAXI@Z
function 0x0055b9b0 5 ??1TMapEditView@@UAE@XZ
function 0x0055b9d0 6 ?GetRuntimeClass@TMapEditView@@UBEPAUCRuntimeClass@@XZ
function 0x0055b9f0 369 ?DoPostCreate@TMapEditView@@UAEXPAVTDocument@@@Z
function 0x0055bbd0 412 ?NormalClick@TMapEditView@@UAEXFF@Z
function 0x0055be00 129 ?ControlClick@TMapEditView@@UAEXFF@Z
function 0x0055bec0 325 ?ShiftClick@TMapEditView@@UAEXFF@Z
function 0x0055c070 273 ?CommandOptionClick@TMapEditView@@UAEXFF@Z
function 0x0055c1e0 286 ?RegeneratePics@TMapEditView@@QAEXF@Z
function 0x0055c350 570 ?PlaceTerrain@TMapEditView@@QAEXF@Z
function 0x0055c620 295 ?PlaceProvince@TMapEditView@@QAEXF@Z
function 0x0055c7a0 158 ?PlaceResource@TMapEditView@@QAEXF@Z
function 0x0055c870 133 ?DefaultResources@TMapEditView@@QAEXF@Z
function 0x0055c930 71 ?PlaceRail@TMapEditView@@QAEXF@Z
function 0x0055c9a0 71 ?PlaceRoad@TMapEditView@@QAEXF@Z
function 0x0055ca10 174 ?PlaceRiver@TMapEditView@@QAEXF@Z
function 0x0055caf0 415 ?PlaceCountySeat@TMapEditView@@QAEXF@Z
function 0x0055cd00 175 ?DoKeyEvent@TMapEditView@@UAEXPAVTToolboxEvent@@@Z
data 0x00703888 24 ?classTMapDialog@TMapDialog@@2UCRuntimeClass@@B
data 0x007038a0 24 ?classTCitySiteView@TCitySiteView@@2UCRuntimeClass@@B
data 0x007038b8 24 ?classTMapEditView@TMapEditView@@2UCRuntimeClass@@B
data 0x00703900 544 ??_7TMapDialog@@6B@
data 0x00703b90 544 ??_7TCitySiteView@@6B@
data 0x00703e20 544 ??_7TMapEditView@@6B@
data 0x0074c4d0 13 ??_C@_0N@PKPF@TMapEditView?$AA@
data 0x0074c4e0 12 neighborListA
data 0x0074c4f0 12 neighborListB
data 0x0074c504 14 ??_C@_0O@OMJ@TCitySiteView?$AA@
data 0x0074c514 11 ??_C@_0L@PPAM@TMapDialog?$AA@
data 0x0074c524 8 ??_C@_07LDBA@Chumpto?$AA@
```

Note: 54 map code rows list the three `??_E`/`??_G` alias pairs as separate rows at shared addresses; both names are real map symbols and are present in members.json, while the evidence loader counts 51 unique code starts. The two BSS symbols `subRow`/`subCol` are defined in `UMapDlog.cpp` and intentionally have no file-backed ledger rows.

## Follow-up 2 (2026-12-30): no closures; residual roots refined

Second follow-up; 43/51 unchanged, data unchanged, no regressions. Every candidate was tried one at a time against the instruction-aligned object diff and kept only if it moved a function forward; none did, so the source is byte-identical to follow-up 1's best state. Findings per residual (all offsets object-relative):

- `SetUpperLeft(FFD)` — the only difference is the register colour of the rect-address pair at 169/175 (`lea eax`+`push eax` in the target, `lea edx`+`push edx` in the build) with an otherwise byte-identical stream. The exact siblings show the target's allocator freely picks ECX (`InvalidateTile`) or EDX (`CenterOn`) for the same statement form, so the EAX here is not a fixed preference; CRect type, CRect ctor + `operator LPRECT` conversion, explicit `(const RECT*)` cast, function-scope declaration and routing `MapColRow2TileID`'s result through a local all leave EDX.
- `Scroll` — through 36 the ternary amount branches match. At 37 the target dword-loads the packed y+kind pair into ECX (`mov ecx,[esp+0x10]`, `test cl,1`, later `movsx ecx,cx`) and keeps x in EAX register-resident through every branch; the build memory-tests `y&1` and stores x/y to slots around the adjustments (`sar word ptr [esp+0x10],1` shifts in memory). if/else chains regress (37/216, first diff 7).
- `ShiftClick`/`RegeneratePics`/`PlaceTerrain` — one shared pattern at the neighbour-loop head: the target's first leaf lands in EAX (gMapMgr reload / flag via AL or index slot via ECX) and the build's one register later (ECX/EDX, flag via CL/DL). In `ShiftClick` the visible first bytes are the two forward exit-jump displacements (65/74) because the build's loop body is 2 bytes longer and the exit block shifts. In `PlaceTerrain` the loop counter (EBP) and zero (EBX) already agree and only these colours remain (27 differing bytes). The `f02 |= 0x80` block reads first then LEAs in the target; `x = (char)(x | 0x80)` compiles identically to `|=`, so the order is not source-selectable.
- `PlaceProvince` — the build enregisters the zero constant into EBX at offset 78 (first use: Notify's 0 push) and then leaves the loop counter in a stack slot; the target pushes/stores zeros as immediates and only at 173 does `xor ebx,ebx` appear, for the loop counter (`inc ebx`, `cmp bx,5`). `register`, declaration scope variants and statement reordering (Notify first: 89/239, worse) all keep the EBX zero. `PlaceRiver` (3 zero uses, imm forms in both builds) shows the fold is use-count-dependent and the target's 6 uses stay unenregistered, so the source lever for it was not found.
- `PlaceCountySeat` — at 248 the target folds `f1c |= 1` into `or byte ptr [ecx+ebp+0x1c],1` plus a dead `lea eax,[…]` (the unfolded register-form's address survives); the build emits the unfolded `lea`/`mov cl,[…]`/`or cl,1`/`mov [eax],cl` (+4 bytes, shifting the tail colours). Explicit `x = x | 1`, pointer-lvalue form, `unsigned char`, and 1-/8-bit bitfields (re-padded so `sizeof(TileRow)` stays 0x28 — an unpadded bitfield breaks the stride used by every other function) all still emit load/or/store.

## Round 6 (2027-01-01) — two semantics fixes shipped; −19 bytes taken deliberately; no closures, 47/51 held

Round scope: decode all four residuals in full from the target disassembly before building (scratch in `/tmp/opencode/umdl/`: pinned-image capstone disassemblies `tgt_*.txt`, object dumps `build_all.txt`, disassembly helpers `dis.py`/`disobj.py`). Start state: drift `umapdlog UMapDlog.obj OK`, 47/51, canonical object 8840/9064. Per-member decode notes, verdicts and measurements:

- `??0TMapDialog@@QAE@XZ` — **the 2-byte residual was a real semantics bug, not a register tiebreak.** The target's tail reads `mov ecx,[esp+0x18]` (row's slot), `mov edx,[esp+0x14]` (col's slot), pushes ecx then edx into virtual slot `[eax+0x1e4]` — i.e. the virtual `TWorldView::SetUpperLeft` receives **(col, row)**; the canonical source passed `(row, col)`, which makes the object's own invariant inconsistent: `SetUpperLeft` re-stores `field6_ = MapColRow2TileID(arg1, arg2)`, and with transposed arguments field6_ would end up holding a different tile than the `tileId` the constructor just computed (MapColRow2TileID is asymmetric). Slot map re-derived twice from raw stack arithmetic (the two `TileID2ColRow` reference-argument lea pairs and the `+=`/`MapColRow2TileID` block pin named-col to the slot the target passes as arg1). **Verdict: FIXED.** Cost: VC5 flips the col/row frame-slot assignment when the final call's argument order changes, so both calls' lea displacements, the `+=` reads/stores and the final reads all move (first unmasked diff `0xc6` → `0x59`, 10 differing bytes: 219/221 → **211/221**, −8). `short row, col` declaration swap: inert (same flip). Explicit `(short)` casts on the final arguments: not tried (no-op promotions). Length exact: `built_stripped` 277 = `target_stripped` 277.
- `?Scroll@TMapDialog@@UAEXF@Z` — **the target runs a short-typed discipline the canonical spelling lacks.** Decoded: packed dword load of x/y, `test cl,1`, `inc eax`, **16-bit** `cmp ax,0x6c`, dword home-store, `movsx ecx,cx` for y hoisted above the sub-test (0x55abeb), `movsx eax,ax` for x in the sub arm (0x55abff) **and** the not-sub arm (0x55ac10), the amount ternaries as bare `dec/inc` on the sign-correct registers, and `sar` shifts on narrowed values. The canonical long-typed spelling (`x >= 0x6c` on the packed dword; `sar` without narrowing) is junk-high-dependent: the pad bytes beside x's home are never written in this frame, so `cmp eax` and `sar eax` see uninitialised bits where the target sees the 16-bit value. **Verdict: FIXED** (cast spellings: `(short)x >= 0x6c`, `gScrollAccumX + (short)y * 2`, `gScrollAccumY + (short)x * 2`, `SetUpperLeft((short)x, (short)y, 1)`). Cost: the build's y-`movsx` lands in the sub arm instead of being hoisted, the not-sub x-`movsx` is missing, and the allocator spills x/y to their homes around the ternaries (the target keeps them register-resident; its two home-stores for y at 0x55ac4f/0x55ac6b and one for x at 0x55abd7 are the only ones it makes). 90/213 → **79/213** (−11), first diff `0x31` → `0x4b`, `built_stripped` **249 vs `target_stripped` 248 (+1)**. Probe that regressed and was reverted: the ternary-as-deltas spelling `y = (short)y + ((amount & 1) ? -1 : …)` — VC5 compiles it branchlessly (`neg`/`sbb`/`shr`) and the whole body reshapes. Wall recorded: the movsx placement and spill schedule are allocator decisions with no identified source lever beyond the casts.
- `?PlaceCountySeat@TMapEditView@@QAEXF@Z` — decoded in full: the entire 97-byte residual is the fold decision. Both builds use the identical SIB address (`[ecx+ebp+0x1c]`, ebp = tile·0x28 live from the f16 read at the top); the target folds the RMW (`or byte ptr [ecx+ebp+0x1c],1`, 5 B) keeping its dead `lea eax` (4 B), the build materialises (`lea`+`mov cl`+`or cl,1`+`mov [eax],cl`, 13 B); the +4 bytes shift every downstream displacement and the tail's register colours (target keeps `tile` in EDI and reads the vtable into EDX; the build, with EBX taken, moves tile to EBX and the vtable into EBP). New probe this round: **reference alias** (`char &seatFlag = gMapMgr->rows_[tile].f1c; seatFlag |= 1;` inside the if) — byte-identical unfolded output, inert; reverted. Semantics CLEARED long ago (the statement is `f1c |= 1`); the FOLD is a proven wall across ten spellings now (`|=`, `x = x | 1`, pointer-lvalue, `unsigned char` field, 1-/8-bit bitfields, volatile, scoped managers, `sizeof(char)`/`(char)1`/`true`, reference alias). No exact sibling in this module contains a folded memory RMW (PlaceRiver/PlaceTerrain's `f02` sites are value-computed register ORs, matching their exact members). Unchanged at 254/351, `built_stripped` 414 = `target_stripped` 414.
- `?SetUpperLeft@TMapDialog@@UAEXFFD@Z` — new probe: plain `RECT rect;` local instead of `VRect` (removes the derived-class address-of conversion chain from the argument tree) — inert, same `lea edx,[esp+0x10]` pick; reverted. Wall stands at seven recorded spellings; unchanged at 243/245, `built_stripped` 276 = `target_stripped` 276.

Net: **47/51 held, zero exact-member regressions, SetUpperLeft/CountySeat byte-identical to canonical, object 8840/9064 → 8821/9064 (−19, the measured price of the two semantics fixes), data unchanged (106/106, 9 outside relocation masks).** Canonical evidence regenerated for tags `umdl-a2`/`umdl-b2` (a==b at member level over all 51 code + 12 data rows; objects differ only in the COFF timestamp, host.exe only in the PE timestamp); drift `umapdlog UMapDlog.obj OK` at start (tag umdl-d0) and twice at the end (tags umdl-d1/d2, none canonical). Input audit regenerated: same profile as round 5 — 0 byte arrays, 0 hex literals, 0 inline asm, 0 sequences/bytes found in the reference, the same 4 reconstructed constant tables, 6/6 strings in the reference. Scratch snapshots `snap-1-pre` … `snap-7-r7` under `/tmp/opencode/umdl/` cover every edit; all failed probes were reverted and drift-verified.

## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added local link stand-in `void TEvent::Process() {}` to `src/host.cpp`.
  `src/UMapDlog.cpp` untouched.
- No `_$E` rows in `members.json` (unchanged).
- Before → after (build-a / build-b identical modulo timestamps): object **47/51** exact
  outside relocations (8821/9064 B, 3 raw exact, 1704 reloc B), linked **3/51** exact
  (51 B; 3/51 padded, 80 B), gaps **2/2** exact (32 B, 1 layout diff), data **12/12**
  (9 exact outside relocs, 6 raw exact, 106/106 B, 1668 reloc B); 0 object-field diffs,
  0 summary diffs, and 0 length changes against stored `umdl-a.json` (the 2 linked
  non-exact rows with ±1–2 host-relocation byte coincidences are host-link address jitter).
- Input audit unchanged vs round 6 (`source_files=4`, 0 binary inputs, 0 byte/hex/inline-asm,
  0 reference sequences/bytes, same 4 reconstructed constant tables; single new string not
  in reference is `#include "tcommand.h"` in `decls.h`). Drift check `hunt_drift.py` OK ×2.
  Canonical evidence regenerated (`umdl-{a,b}.json`, `-public.json`, `reports-umdl-{a,b}/`,
  `input_audit_umdl_{private,public}.json`).
