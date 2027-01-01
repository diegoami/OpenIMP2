# UMultiCountry.obj module result (private)

Status: **complete**. All 80 code members (71 unique map function addresses plus 9
compiler static-initializer helpers; the five `??_E`/`??_G` deleting-destructor alias
pairs share five addresses and are represented once by `??_G`) match the pinned image
outside relocation sites in the object: 80/80 `exact_outside_relocations`,
2,849/2,849 unmasked bytes equal, 924 relocation bytes, 28 raw exact. All 15 file-backed
data rows are accounted for and equal: five strings are raw exact (82/82 bytes), five
runtime-class records match outside relocations (12/12 unmasked bytes each), and five
vtables are all relocation-marked pointer dwords (864/864/864/868/200 bytes, 0 unmasked
bytes; the tool reports `exact_outside_masks: false` for them by the same rule as earlier
modules). The two clean builds agree apart from COFF/PE/map timestamps (and incremental
link-state bytes in `host.ilk`). No unresolved reconstruction mismatches remain.

## File inventory

Module tree (`.local/m5/modules/umulticountry/`):
- `src/decls.h` — private declarations reconstructed from map names, mangled
  signatures and the pinned image: the standard eight game file-scope `GPoint`/`GRect`/
  `GFlag`/`GPeriod`/`GTicks` objects plus `GZero`, `TObject`/`TStream`, the `TCountry`/
  `TGreatPower`/`TMinor` hierarchy (50-slot TCountry/TMinor vtable and 216-slot
  TGreatPower vtable with the overridden slots), the five proxy classes, the
  `TMsgBase`/event-message layouts, `CStr255`, and stand-ins for external managers,
  messages and `TCity`/`TMapMgr`/`TWorld`
- `src/UMultiCountry.cpp` — candidate definitions in target code order: the nine
  file-scope initializers, five `IMPLEMENT_DYNCREATE` class records, TProxy/THost/TClient/
  TRemoteGreatPower/TRemoteMinor methods, and the message-building bodies
- `src/host.cpp` — host link definitions for the external base classes, managers,
  message helpers and class records, plus `main`; no candidate code
- `compile.sh`, `build.sh` — isolated `D:\umct\` staging
  (`/mnt/c/Temp/openimp2/src-d/umct/`), `D:\umct\tmp` temp, tags `umct-a` / `umct-b`,
  flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard
  `nafxcw.lib winmm.lib user32.lib` link line
- `members.py`, `members.json` — 95 rows: 9 initializer + 71 named function + 15 data
- `build-a/`, `build-b/` — copied build output directories (`UMultiCountry.obj`,
  `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs)

Evidence (`.local/evidence/modules/`):
- `umct-a.json`, `umct-a-public.json`, `umct-b.json`, `umct-b-public.json`
- `reports-umct-a/` (95 linked reports), `reports-umct-b/` (95 linked reports)
- `input_audit_umct_private.json`, `input_audit_umct_public.json`

## Placement and reconstructed source shapes

- `units.py UMultiCountry.obj`: voting placed code on shift `0x89c0` with support 38
  (alternative votes `0x8940:31`, `0x8a80:30`), image `0x5851b0..0x58683f`, data 15,
  listed 67. That aggregate shift is a voting artifact of the earlier-build map layout:
  early map rows (`?CreateObject@TProxyGreatPower` at map `0x57c7f0`) sit at
  `0x5850e0` with shift `0x88f0`, while the last rows (`?PlopDownCity@TRemoteMinor` at map
  `0x57de00`) sit at `0x5867c0` with shift `0x89c0`; following map order,
  `functions.csv` boundaries and byte matching places the actual unit at
  `0x584f60..0x58683f` (3,808 bytes of listed bodies/functions), immediately after
  `UMockBattle.obj` (`0x584f20..0x584f40`) and before the next unit starting at
  `0x586860`. The nine unlisted entries at `0x584f60..0x5850c0` are the standard
  file-scope initializers (`GPoint gPoint1`, `GPoint gPoint2`, `GRect gRect1`,
  `GRect gRect2`, `GFlag gFlag`, `GPeriod gPeriod1`, `GPeriod gPeriod2`, `GTicks gTicks`,
  `GZero gZero`), in that order and with target sizes 13/13/23/23/30/21/21/30/11.
  The 80 code rows are these 9 initializers plus the 71 unique map addresses
  (`0x5850e0..0x5867c0`); the five `??_E`/`??_G` alias pairs (TProxy/THost/TClient/
  TRemoteGreatPower/TRemoteMinor deleting destructors) share addresses and the object
  emits the `??_G` symbols.
- Data shifts (map -> target): runtime records, local constant pool and vtables
  `+0x13f128`; strings `+0x101e0`. Target data rows: class records
  `0x705dc0/0x705dd8/0x705df0/0x705e08/0x705e20`, vtables
  `0x705e70/0x706280/0x706690/0x706aa0/0x706eb8`, strings
  `0x74cca4..0x74cd08`. The local double constant pool emitted before the vtables
  (`0x705e38`: `1/64`, `576.0`, `-1.0`, then alignment zeros) is not a map member row;
  it comes naturally from the inline `GPeriod`/`GTicks` constructors. The BSS globals
  (`gPoint1/2`, `gRect1/2`, `gFlag`, `gPeriod1/2`, `gTicks`, `gZero`, manager pointers)
  are defined in the candidate but are not file-backed rows.
- Hierarchy/layouts: `TCountry : public TObject` (size `0x204`, two `CString` members at
  `+0x4/+0x8`, short `+0x12c`, long `+0x130`, long `+0x1bc`, 50-slot vtable);
  `TGreatPower : public TCountry` (size `0xcd0`, adds 166 virtuals to slot 215, city
  pointer at `+0xb9c`, byte at `+0x210`); `TMinor : public TCountry` (size `0x3bc`, no new
  virtuals, 50-slot vtable); `TProxyGreatPower`, `TClientGreatPower`,
  `TRemoteGreatPower` derive `TGreatPower` with size `0xcd0`;
  `THostGreatPower` adds `char fieldcd0_` (zeroed by its inline constructor) giving
  `0xcd4`; `TRemoteMinor : public TMinor` (size `0x3bc`). `TRemoteGreatPower` declares the
  new virtual `DoMovePhase` at slot 216 (217-slot/868-byte vtable).
- Reconstructed method shapes: the proxy overrides reproduce the target's vtable slot
  placements and message construction. Trade/diplomacy message bodies construct the
  0x24/0x28-byte `'time'` header objects (magic, player, six-byte flag array, size, code)
  with the shared inline `TMsgBase` constructor, call the external message helpers at
  `Init`/`InitPlayer`/`SetOrigin`/`SetDest`, fill the event-specific payload and enqueue
  through the event sink; `ConsiderWarOfIntervention`/`ConsiderWarOfAlliance` call the
  base implementation, build type `'i'`/`'a'` messages and set the manager's `+0x64`
  flag; `PlopDownCity` in both classes constructs a `CStr255`, looks up the province
  table, calls `GetProvinceName`, and (for `TRemoteGreatPower`) calls the world method,
  allocates a 0x7c-byte `TCity`, calls `ICity` and the slot-10 virtual with the city.
  `THostGreatPower::SorryYouLose` sends the `'lost'` event, scans the six-power table
  and calls the base method or the phase-manager slot-17 virtual.

## Member table (95 rows: 80 code + 15 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `_$E126` | 0x00584f60 | 13 | code | 2 | 0x00401f30 | exact outside relocations; linked raw differs |
| 2 | `_$E129` | 0x00584f80 | 13 | code | 2 | 0x00401f50 | exact outside relocations; linked raw differs |
| 3 | `_$E132` | 0x00584fa0 | 23 | code | 4 | 0x00401f70 | exact outside relocations; linked raw differs |
| 4 | `_$E135` | 0x00584fd0 | 23 | code | 4 | 0x00401fa0 | exact outside relocations; linked raw differs |
| 5 | `_$E138` | 0x00585000 | 30 | code | 1 | 0x00401fd0 | exact outside relocations; linked raw differs |
| 6 | `_$E141` | 0x00585030 | 21 | code | 2 | 0x00402000 | exact outside relocations; linked raw differs |
| 7 | `_$E144` | 0x00585060 | 21 | code | 2 | 0x00402030 | exact outside relocations; linked raw differs |
| 8 | `_$E147` | 0x00585090 | 30 | code | 5 | 0x00402060 | exact outside relocations; linked raw differs |
| 9 | `_$E150` | 0x005850c0 | 11 | code | 1 | 0x00402090 | exact outside relocations; linked raw differs |
| 10 | `?CreateObject@TProxyGreatPower@@SGPAVCObject@@XZ` | 0x005850e0 | 83 | code | 7 | 0x004020b0 | exact outside relocations; linked raw differs |
| 11 | `?IsClient@TProxyGreatPower@@UBEDXZ` | 0x00585160 | 3 | code | 0 | 0x004027d0 | exact (raw and linked) |
| 12 | `?IsRemote@TProxyGreatPower@@UBEDXZ` | 0x00585180 | 3 | code | 0 | 0x004027f0 | exact (raw and linked) |
| 13 | `?ReplyToDiplomacyOffers@TProxyGreatPower@@UAEXXZ` | 0x005851a0 | 8 | code | 0 | 0x00402810 | exact (raw and linked) |
| 14 | `?AccrueInterest@TProxyGreatPower@@UAEDXZ` | 0x005851c0 | 3 | code | 0 | 0x00402830 | exact (raw and linked) |
| 15 | `??_GTProxyGreatPower@@UAEPAXI@Z` | 0x005851e0 | 30 | code | 2 | 0x00402190 | exact outside relocations; linked raw differs |
| 16 | `??1TProxyGreatPower@@UAE@XZ` | 0x00585210 | 80 | code | 7 | 0x004021c0 | exact outside relocations; linked raw differs |
| 17 | `?GetRuntimeClass@TProxyGreatPower@@UBEPAUCRuntimeClass@@XZ` | 0x00585280 | 6 | code | 1 | 0x004022a0 | exact outside relocations; linked raw differs |
| 18 | `?AddToTreasury@TProxyGreatPower@@UAEXJ@Z` | 0x005852a0 | 152 | code | 5 | 0x00402850 | exact outside relocations; linked raw differs |
| 19 | `?ShowDiplomacyNotices@TProxyGreatPower@@UAEXXZ` | 0x00585370 | 1 | code | 0 | 0x00402920 | exact (raw and linked) |
| 20 | `?AddOfferFrom@TProxyGreatPower@@UAEXFF@Z` | 0x00585390 | 153 | code | 6 | 0x00402940 | exact outside relocations; linked raw differs |
| 21 | `?StartCityPhase@TProxyGreatPower@@UAEXXZ` | 0x00585460 | 16 | code | 1 | 0x00402a10 | exact outside relocations; linked raw differs |
| 22 | `?ReplyToTradeOffer@TProxyGreatPower@@UAEDFFFF@Z` | 0x00585480 | 92 | code | 2 | 0x00402a30 | exact outside relocations; linked raw differs |
| 23 | `?SetTradePolicyTo@TProxyGreatPower@@UAEXFF@Z` | 0x00585500 | 66 | code | 3 | 0x00402ab0 | exact outside relocations; linked raw differs |
| 24 | `?AddTurnStartEvent@TProxyGreatPower@@UAEXPAVTTurnStartEvent@@@Z` | 0x00585570 | 41 | code | 2 | 0x00402b20 | exact outside relocations; linked raw differs |
| 25 | `?SorryYouLose@TProxyGreatPower@@UAEXXZ` | 0x005855b0 | 52 | code | 4 | 0x00402b60 | exact outside relocations; linked raw differs |
| 26 | `?ConsiderWarOfIntervention@TProxyGreatPower@@UAE?AW4eWarResp@@JJ@Z` | 0x00585600 | 160 | code | 7 | 0x00402bb0 | exact outside relocations; linked raw differs |
| 27 | `?ConsiderWarOfAlliance@TProxyGreatPower@@UAE?AW4eWarResp@@JJD@Z` | 0x005856d0 | 168 | code | 7 | 0x00402c80 | exact outside relocations; linked raw differs |
| 28 | `?CreateObject@THostGreatPower@@SGPAVCObject@@XZ` | 0x005857b0 | 110 | code | 8 | 0x004022c0 | exact outside relocations; linked raw differs |
| 29 | `?IsHost@THostGreatPower@@UBEDXZ` | 0x00585840 | 3 | code | 0 | 0x00402d60 | exact (raw and linked) |
| 30 | `??_GTHostGreatPower@@UAEPAXI@Z` | 0x00585860 | 30 | code | 2 | 0x00402350 | exact outside relocations; linked raw differs |
| 31 | `??1THostGreatPower@@UAE@XZ` | 0x00585890 | 80 | code | 7 | 0x00402380 | exact outside relocations; linked raw differs |
| 32 | `?GetRuntimeClass@THostGreatPower@@UBEPAUCRuntimeClass@@XZ` | 0x00585900 | 6 | code | 1 | 0x004023f0 | exact outside relocations; linked raw differs |
| 33 | `?ReadFrom@THostGreatPower@@UAEXPAVTStream@@@Z` | 0x00585920 | 44 | code | 2 | 0x00402d80 | exact outside relocations; linked raw differs |
| 34 | `?WriteTo@THostGreatPower@@UAEXPAVTStream@@@Z` | 0x00585960 | 35 | code | 1 | 0x00402dc0 | exact outside relocations; linked raw differs |
| 35 | `?ReplyToTradeOffer@THostGreatPower@@UAEDFFFF@Z` | 0x005859a0 | 80 | code | 3 | 0x00402e00 | exact outside relocations; linked raw differs |
| 36 | `?ReplyToDiplomacyOffers@THostGreatPower@@UAEXXZ` | 0x00585a10 | 57 | code | 4 | 0x00402e70 | exact outside relocations; linked raw differs |
| 37 | `?SorryYouLose@THostGreatPower@@UAEXXZ` | 0x00585a60 | 148 | code | 8 | 0x00402ec0 | exact outside relocations; linked raw differs |
| 38 | `?CreateObject@TClientGreatPower@@SGPAVCObject@@XZ` | 0x00585b30 | 83 | code | 7 | 0x00402410 | exact outside relocations; linked raw differs |
| 39 | `?IsClient@TClientGreatPower@@UBEDXZ` | 0x00585bb0 | 3 | code | 0 | 0x00402f90 | exact (raw and linked) |
| 40 | `?IsRemote@TClientGreatPower@@UBEDXZ` | 0x00585bd0 | 3 | code | 0 | 0x00402fb0 | exact (raw and linked) |
| 41 | `??_GTClientGreatPower@@UAEPAXI@Z` | 0x00585bf0 | 30 | code | 2 | 0x00402490 | exact outside relocations; linked raw differs |
| 42 | `??1TClientGreatPower@@UAE@XZ` | 0x00585c20 | 80 | code | 7 | 0x004024c0 | exact outside relocations; linked raw differs |
| 43 | `?GetRuntimeClass@TClientGreatPower@@UBEPAUCRuntimeClass@@XZ` | 0x00585c90 | 6 | code | 1 | 0x00402530 | exact outside relocations; linked raw differs |
| 44 | `?AcceptOffer@TClientGreatPower@@UAEXF@Z` | 0x00585cb0 | 135 | code | 5 | 0x00402fd0 | exact outside relocations; linked raw differs |
| 45 | `?RejectOffer@TClientGreatPower@@UAEXF@Z` | 0x00585d70 | 134 | code | 5 | 0x00403090 | exact outside relocations; linked raw differs |
| 46 | `?ReplyToDiplomacyOffers@TClientGreatPower@@UAEXXZ` | 0x00585e30 | 164 | code | 10 | 0x00403150 | exact outside relocations; linked raw differs |
| 47 | `?ConsiderWarOfAlliance@TClientGreatPower@@UAE?AW4eWarResp@@JJD@Z` | 0x00585f10 | 211 | code | 11 | 0x00403230 | exact outside relocations; linked raw differs |
| 48 | `?ConsiderWarOfIntervention@TClientGreatPower@@UAE?AW4eWarResp@@JJ@Z` | 0x00586030 | 198 | code | 11 | 0x00403350 | exact outside relocations; linked raw differs |
| 49 | `?SorryYouLose@TClientGreatPower@@UAEXXZ` | 0x00586140 | 29 | code | 2 | 0x00403460 | exact outside relocations; linked raw differs |
| 50 | `?CreateObject@TRemoteGreatPower@@SGPAVCObject@@XZ` | 0x00586170 | 83 | code | 7 | 0x00402550 | exact outside relocations; linked raw differs |
| 51 | `?IsRemote@TRemoteGreatPower@@UBEDXZ` | 0x005861f0 | 3 | code | 0 | 0x00403490 | exact (raw and linked) |
| 52 | `?AccrueInterest@TRemoteGreatPower@@UAEDXZ` | 0x00586210 | 3 | code | 0 | 0x004034b0 | exact (raw and linked) |
| 53 | `?StartCityPhase@TRemoteGreatPower@@UAEXXZ` | 0x00586230 | 1 | code | 0 | 0x004034d0 | exact (raw and linked) |
| 54 | `?FinishCityPhase@TRemoteGreatPower@@UAEXXZ` | 0x00586250 | 1 | code | 0 | 0x004034f0 | exact (raw and linked) |
| 55 | `?SetCityPolicies@TRemoteGreatPower@@UAEXXZ` | 0x00586270 | 1 | code | 0 | 0x00403510 | exact (raw and linked) |
| 56 | `?DoMovePhase@TRemoteGreatPower@@UAEXXZ` | 0x00586290 | 1 | code | 0 | 0x00403530 | exact (raw and linked) |
| 57 | `?PrepareMovePhase@TRemoteGreatPower@@UAEXXZ` | 0x005862b0 | 1 | code | 0 | 0x00403550 | exact (raw and linked) |
| 58 | `?EndTradePhase@TRemoteGreatPower@@UAEXXZ` | 0x005862d0 | 1 | code | 0 | 0x00403570 | exact (raw and linked) |
| 59 | `?AcceptNoMore@TRemoteGreatPower@@UAEXF@Z` | 0x005862f0 | 3 | code | 0 | 0x00403590 | exact (raw and linked) |
| 60 | `?SetDiplomacyPolicies@TRemoteGreatPower@@UAEXXZ` | 0x00586310 | 1 | code | 0 | 0x004035b0 | exact (raw and linked) |
| 61 | `?FinishDiplomacyPhase@TRemoteGreatPower@@UAEXXZ` | 0x00586330 | 1 | code | 0 | 0x004035d0 | exact (raw and linked) |
| 62 | `?InitializeDiplomacyOffers@TRemoteGreatPower@@UAEXXZ` | 0x00586350 | 1 | code | 0 | 0x004035f0 | exact (raw and linked) |
| 63 | `?InitializeDiplomacyNotices@TRemoteGreatPower@@UAEXXZ` | 0x00586370 | 1 | code | 0 | 0x00403610 | exact (raw and linked) |
| 64 | `?ReplyToDiplomacyOffers@TRemoteGreatPower@@UAEXXZ` | 0x00586390 | 8 | code | 0 | 0x00403630 | exact (raw and linked) |
| 65 | `?SetEnemy@TRemoteGreatPower@@UAEXJ@Z` | 0x005863b0 | 3 | code | 0 | 0x00403650 | exact (raw and linked) |
| 66 | `?TellColoniesAboutNewEnemy@TRemoteGreatPower@@UAEXJ@Z` | 0x005863d0 | 3 | code | 0 | 0x00403670 | exact (raw and linked) |
| 67 | `?CalculateDefensiveNeeds@TRemoteGreatPower@@UAEXXZ` | 0x005863f0 | 1 | code | 0 | 0x00403690 | exact (raw and linked) |
| 68 | `?ReassessMissions@TRemoteGreatPower@@UAEXF@Z` | 0x00586410 | 3 | code | 0 | 0x004036b0 | exact (raw and linked) |
| 69 | `??_GTRemoteGreatPower@@UAEPAXI@Z` | 0x00586430 | 30 | code | 2 | 0x004025d0 | exact outside relocations; linked raw differs |
| 70 | `??1TRemoteGreatPower@@UAE@XZ` | 0x00586460 | 80 | code | 7 | 0x00402600 | exact outside relocations; linked raw differs |
| 71 | `?GetRuntimeClass@TRemoteGreatPower@@UBEPAUCRuntimeClass@@XZ` | 0x005864d0 | 6 | code | 1 | 0x00402670 | exact outside relocations; linked raw differs |
| 72 | `?PlopDownCity@TRemoteGreatPower@@UAEXFPBD@Z` | 0x005864f0 | 214 | code | 13 | 0x004036d0 | exact outside relocations; linked raw differs |
| 73 | `?SorryYouLose@TRemoteGreatPower@@UAEXXZ` | 0x00586610 | 20 | code | 2 | 0x00403810 | exact outside relocations; linked raw differs |
| 74 | `?CreateObject@TRemoteMinor@@SGPAVCObject@@XZ` | 0x00586640 | 83 | code | 7 | 0x00402690 | exact outside relocations; linked raw differs |
| 75 | `?IsRemote@TRemoteMinor@@UBEDXZ` | 0x005866c0 | 3 | code | 0 | 0x00403840 | exact (raw and linked) |
| 76 | `?PurchaseItem@TRemoteMinor@@UAEXFFF@Z` | 0x005866e0 | 3 | code | 0 | 0x00403860 | exact (raw and linked) |
| 77 | `??_GTRemoteMinor@@UAEPAXI@Z` | 0x00586700 | 30 | code | 2 | 0x00402710 | exact outside relocations; linked raw differs |
| 78 | `??1TRemoteMinor@@UAE@XZ` | 0x00586730 | 80 | code | 7 | 0x00402740 | exact outside relocations; linked raw differs |
| 79 | `?GetRuntimeClass@TRemoteMinor@@UBEPAUCRuntimeClass@@XZ` | 0x005867a0 | 6 | code | 1 | 0x004027b0 | exact outside relocations; linked raw differs |
| 80 | `?PlopDownCity@TRemoteMinor@@UAEXFPBD@Z` | 0x005867c0 | 127 | code | 8 | 0x00403880 | exact outside relocations; linked raw differs |
| 81 | `?classTProxyGreatPower@TProxyGreatPower@@2UCRuntimeClass@@B` | 0x00705dc0 | 24 | data | — | 0x00441000 | exact outside relocations (12/12 unmasked bytes) |
| 82 | `?classTHostGreatPower@THostGreatPower@@2UCRuntimeClass@@B` | 0x00705dd8 | 24 | data | — | 0x00441018 | exact outside relocations (12/12 unmasked bytes) |
| 83 | `?classTClientGreatPower@TClientGreatPower@@2UCRuntimeClass@@B` | 0x00705df0 | 24 | data | — | 0x00441030 | exact outside relocations (12/12 unmasked bytes) |
| 84 | `?classTRemoteGreatPower@TRemoteGreatPower@@2UCRuntimeClass@@B` | 0x00705e08 | 24 | data | — | 0x00441048 | exact outside relocations (12/12 unmasked bytes) |
| 85 | `?classTRemoteMinor@TRemoteMinor@@2UCRuntimeClass@@B` | 0x00705e20 | 24 | data | — | 0x00441060 | exact outside relocations (12/12 unmasked bytes) |
| 86 | `??_7TProxyGreatPower@@6B@` | 0x00705e70 | 864 | data | — | 0x004410b0 | all pointer-masked (864 reloc bytes, 0 unmasked bytes) |
| 87 | `??_7THostGreatPower@@6B@` | 0x00706280 | 864 | data | — | 0x004414c0 | all pointer-masked (864 reloc bytes, 0 unmasked bytes) |
| 88 | `??_7TClientGreatPower@@6B@` | 0x00706690 | 864 | data | — | 0x004418d0 | all pointer-masked (864 reloc bytes, 0 unmasked bytes) |
| 89 | `??_7TRemoteGreatPower@@6B@` | 0x00706aa0 | 868 | data | — | 0x00441ce0 | all pointer-masked (868 reloc bytes, 0 unmasked bytes) |
| 90 | `??_7TRemoteMinor@@6B@` | 0x00706eb8 | 200 | data | — | 0x004420f8 | all pointer-masked (200 reloc bytes, 0 unmasked bytes) |
| 91 | `??_C@_0N@DJEM@TRemoteMinor?$AA@` | 0x0074cca4 | 13 | data | — | 0x0044dfd0 | raw exact |
| 92 | `??_C@_0BC@GFCK@TRemoteGreatPower?$AA@` | 0x0074ccb4 | 18 | data | — | 0x0044dfe0 | raw exact |
| 93 | `??_C@_0BC@PML@TClientGreatPower?$AA@` | 0x0074cccc | 18 | data | — | 0x0044dff8 | raw exact |
| 94 | `??_C@_0BA@ELG@THostGreatPower?$AA@` | 0x0074cce4 | 16 | data | — | 0x0044e010 | raw exact |
| 95 | `??_C@_0BB@GFAI@TProxyGreatPower?$AA@` | 0x0074ccf8 | 17 | data | — | 0x0044e024 | raw exact |

Object comparison: 80/80 exact outside relocation masks, 2,849/2,849 unmasked bytes
equal, 924 relocation bytes; raw exact 28 (the 28 functions with no relocations).
Linked comparison: 28/80 raw exact (70 bytes; 28/80 exact with padding, 448 padded bytes);
the other 52 contain host-link-dependent addresses/calls and are not raw exact. Gaps:
23/23 compared gaps exact (368 bytes), 5 layout differences recorded honestly (the
linked host orders those five deleting-destructor/implement sections differently from
the target image order: after `?AccrueInterest@TProxyGreatPower`, `?IsHost@THostGreatPower`,
`?IsRemote@TClientGreatPower`, `?ReassessMissions@TRemoteGreatPower`,
`?PurchaseItem@TRemoteMinor`). Data: 15/15 accounted for; 142/142 unmasked bytes equal;
5 raw exact strings (13/18/18/16/17 bytes); 10 exact outside relocation masks (the five
class records each 12/12 unmasked bytes plus the five strings); the five vtables are all
relocation-marked pointer dwords (864/864/864/868/200 bytes, 0 unmasked bytes).
`missing=0` everywhere.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest (both builds):
  `c6091c83f20dd3fdab6bce589da4cf84b8da871363dbd2096a4edab7f544fa6d`
- Object (functions): 80 functions, compared 80/80, missing 0, exact outside relocations
  80/80, raw exact 28, bytes compared 2,849, equal 2,849, relocation bytes 924.
- Linked (functions): compared 80/80, missing 0, exact 28/80, exact bytes 70, exact with
  padding 28/80 (448 padded bytes).
- Gaps: compared 23/23, exact 23/23, exact bytes 368, layout differences 5.
- Data: 15 objects, missing 0, bytes compared 142, equal 142, raw exact 5, exact outside
  relocations 10, relocation bytes 3,720; class records at
  `0x00441000/0x00441018/0x00441030/0x00441048/0x00441060`, vtables at
  `0x004410b0/0x004414c0/0x004418d0/0x00441ce0/0x004420f8`, strings at
  `0x0044dfd0/0x0044dfe0/0x0044dff8/0x0044e010/0x0044e024`.
- Linked member addresses (both builds): see the table above; initializers at
  `0x00401f30..0x00402090`, unique functions at `0x004020b0..0x00403880`.

## Two-build comparison

- `build-a/UMultiCountry.obj`: 60,371 bytes, SHA-256
  `ee173826b9b6e30424d2c7832b7eba061ef7ce85ec6abbc7d6890aadb7da4a54`
- `build-b/UMultiCountry.obj`: 60,371 bytes, SHA-256
  `b48145861000b6a5d98cc38604483c73cbd891f0375c717ab82c08187d36b9a3`
- `build-a/host.exe`: 366,592 bytes, SHA-256
  `4523fe7aebd33279c05b5a90d0cdaa16431ecdf39d9cc63eaa7c38cafec6e501`
- `build-b/host.exe`: 366,592 bytes, SHA-256
  `684e937ed064f304267740df9618067f66bdc17eb57cbe1237353141669373bb`
- `build-a/host.obj`: 86,978 bytes, SHA-256
  `03e200f893eba5cd4fd9694a7df5f36d02d389b75a43adcd2d079a7130fc4c4d`
- `build-b/host.obj`: 86,978 bytes, SHA-256
  `833902cb670ff67b1ce826727845986bf5ee686bac3d903c2611e5c53c06a5a7`
- `build-a/host.map`: 327,675 bytes, SHA-256
  `cd898fd030ba1be881eefe8dde67e756de238adb917012ae6a99f9c748ed750a`
- `build-b/host.map`: 327,675 bytes, SHA-256
  `6d1b8345548fc1be62e41cd98286d6186b225cfced3b3cd4aebd0c8f5c647220`

Verify: build-a/build-b differ only at the COFF timestamp byte (byte 4) in the two object
files, the PE timestamp byte (byte 184) in `host.exe`, byte 4 of `host.obj`, and the map
timestamp text (3 differing bytes in `host.map`). The evidence member rows are identical
between the two builds; `host.ilk` (incremental link state, not used in evidence) also
differs in timestamp/incremental fields.

## Input audit

`input_audit_umct_public.json`: 3 source files (`src/decls.h`, `src/UMultiCountry.cpp`,
`src/host.cpp`), 1,128 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0
number arrays, 0 inline assembly lines, 0 sequences found in the reference; 0 placeholder
marker lines; 304 empty bodies (mostly external/host stubs and inline declarations), 19
constant-returning bodies (all host stubs), and 2 string literals, both found in the
reference. The target binary was used read-only as the comparison oracle only.

## Exact ledger expectation

```
function 0x00584f60 13   _$E126
function 0x00584f80 13   _$E129
function 0x00584fa0 23   _$E132
function 0x00584fd0 23   _$E135
function 0x00585000 30   _$E138
function 0x00585030 21   _$E141
function 0x00585060 21   _$E144
function 0x00585090 30   _$E147
function 0x005850c0 11   _$E150
function 0x005850e0 83   ?CreateObject@TProxyGreatPower@@SGPAVCObject@@XZ
function 0x00585160 3    ?IsClient@TProxyGreatPower@@UBEDXZ
function 0x00585180 3    ?IsRemote@TProxyGreatPower@@UBEDXZ
function 0x005851a0 8    ?ReplyToDiplomacyOffers@TProxyGreatPower@@UAEXXZ
function 0x005851c0 3    ?AccrueInterest@TProxyGreatPower@@UAEDXZ
function 0x005851e0 30   ??_GTProxyGreatPower@@UAEPAXI@Z
function 0x00585210 80   ??1TProxyGreatPower@@UAE@XZ
function 0x00585280 6    ?GetRuntimeClass@TProxyGreatPower@@UBEPAUCRuntimeClass@@XZ
function 0x005852a0 152  ?AddToTreasury@TProxyGreatPower@@UAEXJ@Z
function 0x00585370 1    ?ShowDiplomacyNotices@TProxyGreatPower@@UAEXXZ
function 0x00585390 153  ?AddOfferFrom@TProxyGreatPower@@UAEXFF@Z
function 0x00585460 16   ?StartCityPhase@TProxyGreatPower@@UAEXXZ
function 0x00585480 92   ?ReplyToTradeOffer@TProxyGreatPower@@UAEDFFFF@Z
function 0x00585500 66   ?SetTradePolicyTo@TProxyGreatPower@@UAEXFF@Z
function 0x00585570 41   ?AddTurnStartEvent@TProxyGreatPower@@UAEXPAVTTurnStartEvent@@@Z
function 0x005855b0 52   ?SorryYouLose@TProxyGreatPower@@UAEXXZ
function 0x00585600 160  ?ConsiderWarOfIntervention@TProxyGreatPower@@UAE?AW4eWarResp@@JJ@Z
function 0x005856d0 168  ?ConsiderWarOfAlliance@TProxyGreatPower@@UAE?AW4eWarResp@@JJD@Z
function 0x005857b0 110  ?CreateObject@THostGreatPower@@SGPAVCObject@@XZ
function 0x00585840 3    ?IsHost@THostGreatPower@@UBEDXZ
function 0x00585860 30   ??_GTHostGreatPower@@UAEPAXI@Z
function 0x00585890 80   ??1THostGreatPower@@UAE@XZ
function 0x00585900 6    ?GetRuntimeClass@THostGreatPower@@UBEPAUCRuntimeClass@@XZ
function 0x00585920 44   ?ReadFrom@THostGreatPower@@UAEXPAVTStream@@@Z
function 0x00585960 35   ?WriteTo@THostGreatPower@@UAEXPAVTStream@@@Z
function 0x005859a0 80   ?ReplyToTradeOffer@THostGreatPower@@UAEDFFFF@Z
function 0x00585a10 57   ?ReplyToDiplomacyOffers@THostGreatPower@@UAEXXZ
function 0x00585a60 148  ?SorryYouLose@THostGreatPower@@UAEXXZ
function 0x00585b30 83   ?CreateObject@TClientGreatPower@@SGPAVCObject@@XZ
function 0x00585bb0 3    ?IsClient@TClientGreatPower@@UBEDXZ
function 0x00585bd0 3    ?IsRemote@TClientGreatPower@@UBEDXZ
function 0x00585bf0 30   ??_GTClientGreatPower@@UAEPAXI@Z
function 0x00585c20 80   ??1TClientGreatPower@@UAE@XZ
function 0x00585c90 6    ?GetRuntimeClass@TClientGreatPower@@UBEPAUCRuntimeClass@@XZ
function 0x00585cb0 135  ?AcceptOffer@TClientGreatPower@@UAEXF@Z
function 0x00585d70 134  ?RejectOffer@TClientGreatPower@@UAEXF@Z
function 0x00585e30 164  ?ReplyToDiplomacyOffers@TClientGreatPower@@UAEXXZ
function 0x00585f10 211  ?ConsiderWarOfAlliance@TClientGreatPower@@UAE?AW4eWarResp@@JJD@Z
function 0x00586030 198  ?ConsiderWarOfIntervention@TClientGreatPower@@UAE?AW4eWarResp@@JJ@Z
function 0x00586140 29   ?SorryYouLose@TClientGreatPower@@UAEXXZ
function 0x00586170 83   ?CreateObject@TRemoteGreatPower@@SGPAVCObject@@XZ
function 0x005861f0 3    ?IsRemote@TRemoteGreatPower@@UBEDXZ
function 0x00586210 3    ?AccrueInterest@TRemoteGreatPower@@UAEDXZ
function 0x00586230 1    ?StartCityPhase@TRemoteGreatPower@@UAEXXZ
function 0x00586250 1    ?FinishCityPhase@TRemoteGreatPower@@UAEXXZ
function 0x00586270 1    ?SetCityPolicies@TRemoteGreatPower@@UAEXXZ
function 0x00586290 1    ?DoMovePhase@TRemoteGreatPower@@UAEXXZ
function 0x005862b0 1    ?PrepareMovePhase@TRemoteGreatPower@@UAEXXZ
function 0x005862d0 1    ?EndTradePhase@TRemoteGreatPower@@UAEXXZ
function 0x005862f0 3    ?AcceptNoMore@TRemoteGreatPower@@UAEXF@Z
function 0x00586310 1    ?SetDiplomacyPolicies@TRemoteGreatPower@@UAEXXZ
function 0x00586330 1    ?FinishDiplomacyPhase@TRemoteGreatPower@@UAEXXZ
function 0x00586350 1    ?InitializeDiplomacyOffers@TRemoteGreatPower@@UAEXXZ
function 0x00586370 1    ?InitializeDiplomacyNotices@TRemoteGreatPower@@UAEXXZ
function 0x00586390 8    ?ReplyToDiplomacyOffers@TRemoteGreatPower@@UAEXXZ
function 0x005863b0 3    ?SetEnemy@TRemoteGreatPower@@UAEXJ@Z
function 0x005863d0 3    ?TellColoniesAboutNewEnemy@TRemoteGreatPower@@UAEXJ@Z
function 0x005863f0 1    ?CalculateDefensiveNeeds@TRemoteGreatPower@@UAEXXZ
function 0x00586410 3    ?ReassessMissions@TRemoteGreatPower@@UAEXF@Z
function 0x00586430 30   ??_GTRemoteGreatPower@@UAEPAXI@Z
function 0x00586460 80   ??1TRemoteGreatPower@@UAE@XZ
function 0x005864d0 6    ?GetRuntimeClass@TRemoteGreatPower@@UBEPAUCRuntimeClass@@XZ
function 0x005864f0 214  ?PlopDownCity@TRemoteGreatPower@@UAEXFPBD@Z
function 0x00586610 20   ?SorryYouLose@TRemoteGreatPower@@UAEXXZ
function 0x00586640 83   ?CreateObject@TRemoteMinor@@SGPAVCObject@@XZ
function 0x005866c0 3    ?IsRemote@TRemoteMinor@@UBEDXZ
function 0x005866e0 3    ?PurchaseItem@TRemoteMinor@@UAEXFFF@Z
function 0x00586700 30   ??_GTRemoteMinor@@UAEPAXI@Z
function 0x00586730 80   ??1TRemoteMinor@@UAE@XZ
function 0x005867a0 6    ?GetRuntimeClass@TRemoteMinor@@UBEPAUCRuntimeClass@@XZ
function 0x005867c0 127  ?PlopDownCity@TRemoteMinor@@UAEXFPBD@Z
data 0x00705dc0 24   ?classTProxyGreatPower@TProxyGreatPower@@2UCRuntimeClass@@B
data 0x00705dd8 24   ?classTHostGreatPower@THostGreatPower@@2UCRuntimeClass@@B
data 0x00705df0 24   ?classTClientGreatPower@TClientGreatPower@@2UCRuntimeClass@@B
data 0x00705e08 24   ?classTRemoteGreatPower@TRemoteGreatPower@@2UCRuntimeClass@@B
data 0x00705e20 24   ?classTRemoteMinor@TRemoteMinor@@2UCRuntimeClass@@B
data 0x00705e70 864  ??_7TProxyGreatPower@@6B@
data 0x00706280 864  ??_7THostGreatPower@@6B@
data 0x00706690 864  ??_7TClientGreatPower@@6B@
data 0x00706aa0 868  ??_7TRemoteGreatPower@@6B@
data 0x00706eb8 200  ??_7TRemoteMinor@@6B@
data 0x0074cca4 13   ??_C@_0N@DJEM@TRemoteMinor?$AA@
data 0x0074ccb4 18   ??_C@_0BC@GFCK@TRemoteGreatPower?$AA@
data 0x0074cccc 18   ??_C@_0BC@PML@TClientGreatPower?$AA@
data 0x0074cce4 16   ??_C@_0BA@ELG@THostGreatPower?$AA@
data 0x0074ccf8 17   ??_C@_0BB@GFAI@TProxyGreatPower?$AA@
```

No missing rows and no unresolved reconstruction mismatch: all 80 code rows match outside
relocations in the object, all 15 data rows are accounted for and equal outside
relocation masks (with the five vtables fully pointer-masked as expected), the five
`??_E`/`??_G` alias pairs are represented by their `??_G` rows, and the only residuals
are the expected host-link-dependent pointer/call differences in the 52 non-raw-exact
linked functions, the five linked gap layout differences, and the vtable rows that have
0 unmasked bytes under the tool's mask rule.
