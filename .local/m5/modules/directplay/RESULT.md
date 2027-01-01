# DirectPlay.obj module result (private, complete)

Status: **complete**. All 32 real target functions reproduce the pinned image
outside relocation sites exactly in the compiler object (32/32 `exact_outside_masks`,
3,449/3,449 unmasked bytes equal, 952 relocation bytes, 0 missing members). All three
file-backed map data rows match exactly in the linked host (3/3, 91/91 bytes). The four
map-listed zero-initialised BSS statics are defined in the object and are not data rows
(they lie at target `0x7596c0..0x7596cc`, beyond the raw data end `0x759400`).

`Join` (`0x490220`, 853 B) is exact outside its 53 relocation sites (641/641 unmasked
bytes). Its source shape uses the early-failure path `if (!PickSessionToJoin(sessionGuid))
{ ShutDown(); return 0; }` ahead of the second session-descriptor block; this matches
the target branch layout and gives the target callee-saved roles (`ebx` zero, `ebp`
`&m_sessionDesc`).

## File inventory

Module tree (`.local/m5/modules/directplay/`):

- `src/decls.h` — private declarations for the DirectPlay SDK structures, CINTERFACE
  COM vtable layouts (`IDirectPlay4`, `IDirectPlayLobby3`), GUID externs, `CStr255`,
  `CDirectPlay` and the DirectPlay callback signatures.
- `src/DirectPlay.cpp` — candidate definitions of all 32 code functions, the public
  `DPSPGUID_MPLAYER` data object and the two unit string literals; `#pragma
  auto_inline(off/on)` keeps `CreateLobby` out-of-line as in the target, and `CreatePlayer`/
  `SetPlayerData` inlined from `InitFromLobby` match the target shape.
- `src/host.cpp` — link stand-ins for external DirectPlay GUIDs, callbacks, virtual hooks,
  `Break`, `DirectPlayEnumerateA`, `CDirectPlay` base stubs and `main`.
- `compile.sh`, `build.sh` — isolated `D:\dpl` staging (`D:\dpl\tmp`), VC 5.0 SP3
  `/nologo /W3 /GX /MT /c /O2 /Ob2`; host link with nafxcw/ole32/user32/winmm; tags
  `dpl-a`/`dpl-b`.
- `members.py`, `members.json` — 35 rows: 32 code rows and 3 data rows; four BSS statics
  are validated as object symbols but not emitted as byte rows.
- `build-a/`, `build-b/` — copies of the two clean build output directories.

Evidence (`.local/evidence/`):

- `modules/directplay-a.json`, `modules/directplay-a-public.json`
- `modules/directplay-b.json`, `modules/directplay-b-public.json`
- `modules/reports-directplay-a/` (35 member reports), `modules/reports-directplay-b/` (35)
- `input_audit_directplay_private.json`, `input_audit_directplay_public.json`

## Placement verification

- Target code span `0x0048fb90..0x004912d5` contains all 32 real functions (29 map
  publics plus the three unlisted functions `GetLobbiedSessionName` at `0x490d40`,
  `SetJoinable` at `0x4911a0`, `SetSessionDescData` at `0x4912b0`). `0x48fb00..0x48fb7f`
  belongs to the preceding unit and `0x4912f0..` to the next unit initializers.
- Target data rows and sizes: `DPSPGUID_MPLAYER` at `0x747400` (16 B),
  `D:\Epsilon\DirectPlay.cpp` at `0x747414` (26 B),
  `Unavailable, Connection by Online Gaming Service` at `0x747434` (49 B).

## Member table (32 code rows, 3 data rows)

| # | kind | symbol | target entry | size | object outside relocs / reloc sites | linked result |
|---|------|--------|--------------|------|------------------------------------|---------------|
| 1 | code | `?EnumDPCallback@@YGHPAU_GUID@@PADKKPAX@Z` | `0x0048fb90` | 31 | exact outside relocs, 31/31, 0 sites (0 B) | exact 31/31 |
| 2 | code | `?EnumPlayersCallback@@YGHKPAD0KPAX@Z` | `0x0048fbc0` | 32 | exact outside relocs, 32/32, 0 sites (0 B) | exact 32/32 |
| 3 | code | `?EnumSessionsCallback@@YGHPBUDPSESSIONDESC2@@PAKKPAX@Z` | `0x0048fbf0` | 44 | exact outside relocs, 44/44, 0 sites (0 B) | exact 44/44 |
| 4 | code | `?OnDPEnumerate@CDirectPlay@@MAEHPAU_GUID@@PADKK@Z` | `0x0048fc30` | 8 | exact outside relocs, 8/8, 0 sites (0 B) | exact 8/8 |
| 5 | code | `?OnPlayerEnumerate@CDirectPlay@@MAEHKPAD0K@Z` | `0x0048fc50` | 23 | exact outside relocs, 15/15, 2 sites (8 B) | non-exact (reloc/address bytes; first diff 6) |
| 6 | code | `?OnSessionEnumerate@CDirectPlay@@MAEHPBUDPSESSIONDESC2@@PAKK@Z` | `0x0048fc80` | 23 | exact outside relocs, 15/15, 2 sites (8 B) | non-exact (reloc/address bytes; first diff 6) |
| 7 | code | `?CreateLobby@CDirectPlay@@QAEHXZ` | `0x0048fcb0` | 42 | exact outside relocs, 26/26, 4 sites (16 B) | non-exact (reloc/address bytes; first diff 2) |
| 8 | code | `?CreatePlayer@CDirectPlay@@QAEDAAKPAD@Z` | `0x0048fcf0` | 88 | exact outside relocs, 84/84, 1 sites (4 B) | non-exact (reloc/address bytes; first diff 43) |
| 9 | code | `?DestroyPlayer@CDirectPlay@@QAEDK@Z` | `0x0048fd70` | 35 | exact outside relocs, 31/31, 1 sites (4 B) | non-exact (reloc/address bytes; first diff 1) |
| 10 | code | `?OnConfigureConnection@CDirectPlay@@UAEHPAUDPLCONNECTION@@@Z` | `0x0048fdb0` | 5 | exact outside relocs, 5/5, 0 sites (0 B) | exact 5/5 |
| 11 | code | `?EnumerateServiceProviders@CDirectPlay@@QAEHXZ` | `0x0048fdd0` | 28 | exact outside relocs, 20/20, 2 sites (8 B) | non-exact (reloc/address bytes; first diff 5) |
| 12 | code | `?Exist@CDirectPlay@@QAEHPAU_GUID@@@Z` | `0x0048fe00` | 214 | exact outside relocs, 162/162, 13 sites (52 B) | non-exact (reloc/address bytes; first diff 4) |
| 13 | code | `?Host@CDirectPlay@@QAEHXZ` | `0x0048ff20` | 605 | exact outside relocs, 457/457, 37 sites (148 B) | non-exact (reloc/address bytes; first diff 1) |
| 14 | code | `?Join@CDirectPlay@@QAEHAAVCStr255@@@Z` | `0x00490220` | 853 | exact outside relocs, 641/641, 53 sites (212 B) | non-exact (reloc/address bytes; first diff 9) |
| 15 | code | `?JoinYourSession@CDirectPlay@@QAEHXZ` | `0x00490660` | 49 | exact outside relocs, 45/45, 1 sites (4 B) | non-exact (reloc/address bytes; first diff 1) |
| 16 | code | `?ShutDown@CDirectPlay@@QAEXXZ` | `0x004906b0` | 78 | exact outside relocs, 58/58, 5 sites (20 B) | non-exact (reloc/address bytes; first diff 10) |
| 17 | code | `?OnEnumSessionsTimeout@CDirectPlay@@UAEHPAK@Z` | `0x00490720` | 37 | exact outside relocs, 33/33, 1 sites (4 B) | non-exact (reloc/address bytes; first diff 7) |
| 18 | code | `?PickServiceProvider@CDirectPlay@@UAEHAAU_GUID@@@Z` | `0x00490760` | 47 | exact outside relocs, 31/31, 4 sites (16 B) | non-exact (reloc/address bytes; first diff 6) |
| 19 | code | `?PickSessionToJoin@CDirectPlay@@UAEHAAU_GUID@@@Z` | `0x004907a0` | 23 | exact outside relocs, 15/15, 2 sites (8 B) | non-exact (reloc/address bytes; first diff 6) |
| 20 | code | `?Send@CDirectPlay@@QAEHKPAXH@Z` | `0x004907d0` | 61 | exact outside relocs, 57/57, 1 sites (4 B) | non-exact (reloc/address bytes; first diff 1) |
| 21 | code | `?Receive@CDirectPlay@@QAEHAAK0AAPAX@Z` | `0x00490820` | 186 | exact outside relocs, 166/166, 5 sites (20 B) | non-exact (reloc/address bytes; first diff 1) |
| 22 | code | `?SetPlayerData@CDirectPlay@@QAEHPAXK@Z` | `0x00490910` | 46 | exact outside relocs, 42/42, 1 sites (4 B) | non-exact (reloc/address bytes; first diff 5) |
| 23 | code | `?GetPlayerData@CDirectPlay@@QAEHKPAXAAK@Z` | `0x00490950` | 47 | exact outside relocs, 43/43, 1 sites (4 B) | non-exact (reloc/address bytes; first diff 5) |
| 24 | code | `?GetPlayerIPAddress@CDirectPlay@@QAE?AVCStr255@@XZ` | `0x00490990` | 322 | exact outside relocs, 246/246, 19 sites (76 B) | non-exact (reloc/address bytes; first diff 3) |
| 25 | code | `?EnumAddressCallback@CDirectPlay@@KAHABU_GUID@@KPBXPAX@Z` | `0x00490b40` | 120 | exact outside relocs, 88/88, 8 sites (32 B) | non-exact (reloc/address bytes; first diff 9) |
| 26 | code | `?EnumAddressCallbackWalkabout@CDirectPlay@@KAHABU_GUID@@KPBXPAX@Z` | `0x00490be0` | 95 | exact outside relocs, 79/79, 4 sites (16 B) | non-exact (reloc/address bytes; first diff 12) |
| 27 | code | `?GetLobbiedPlayerName@CDirectPlay@@QAE?AVCStr255@@XZ` | `0x00490c60` | 175 | exact outside relocs, 127/127, 12 sites (48 B) | non-exact (reloc/address bytes; first diff 3) |
| 28 | code | `?GetLobbiedSessionName@CDirectPlay@@QAE?AVCStr255@@XZ` | `0x00490d40` | 179 | exact outside relocs, 131/131, 12 sites (48 B) | non-exact (reloc/address bytes; first diff 3) |
| 29 | code | `?InitFromLobby@CDirectPlay@@QAEHXZ` | `0x00490e30` | 476 | exact outside relocs, 384/384, 23 sites (92 B) | non-exact (reloc/address bytes; first diff 4) |
| 30 | code | `?CheckForLobbyLaunch@CDirectPlay@@SADXZ` | `0x00491090` | 197 | exact outside relocs, 125/125, 18 sites (72 B) | non-exact (reloc/address bytes; first diff 4) |
| 31 | code | `?SetJoinable@CDirectPlay@@QAEXD@Z` | `0x004911a0` | 195 | exact outside relocs, 171/171, 6 sites (24 B) | non-exact (reloc/address bytes; first diff 18) |
| 32 | code | `?SetSessionDescData@CDirectPlay@@QAEXPAUDPSESSIONDESC2@@@Z` | `0x004912b0` | 37 | exact outside relocs, 37/37, 0 sites (0 B) | exact 37/37 |
| 33 | data | `?DPSPGUID_MPLAYER@@3U_GUID@@A` | `0x00747400` | 16 | — | exact 16/16 |
| 34 | data | `??_C@_0BK@GOBN@D?3?2Epsilon?2DirectPlay?4cpp?$AA@` | `0x00747414` | 26 | — | exact 26/26 |
| 35 | data | `??_C@_0DB@MNJB@Unavailable?0?5Connection?5by?5Onlin@` | `0x00747434` | 49 | — | exact 49/49 |

BSS statics present in the object (not byte rows): `?ms_IsLobbyHost@CDirectPlay@@1DA`,
`?ms_lpLobbyInfo@CDirectPlay@@1PAXA`, `?m_pDP2A@CDirectPlay@@1PAUIDirectPlay4@@A`,
`?m_pLobbyA@CDirectPlay@@1PAUIDirectPlayLobby3@@A`.

## module_evidence summary (builds a and b agree except timestamps)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Module identity digest (both builds): `f4f39c3e89b3be78bbbd8176d4f7c8bd31dd54f03aa0a9fcae33facaf076f050`.
- Build a identity: object `cf5c6c8544ce3d4548f11267662f51591207da146f27a78b20c481cba41713c3`, linked image `87908fd46f4ee984e4f7cf0806913897fc7ed64bc12b8e1fcfa279e55c23b8b5`.
- Build b identity: object `a38f9cee1e5ab9210c365e1ba573c5eb2250af214afda156d7291dd451355a16`, linked image `3328066789e48251299a26fec3e60eb07f96dd757e2d2422c22c06c35f44d46a`.
- Functions: 32; object compared 32, missing 0,
  raw_exact 6, exact_outside_relocations 32,
  bytes_compared 3449, bytes_equal 3449,
  relocation_bytes 952.
- Linked: compared 32, missing 0, exact 6,
  exact_bytes 157, exact_with_padding 6,
  exact_with_padding_bytes 192.
- Data: 3 objects; bytes_compared 91, bytes_equal 91,
  exact 3, exact_outside_relocations 3, missing 0.
- Gaps: compared 5, exact 5, exact_bytes 80,
  layout_differences 0.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, at least 3 seconds apart, into clean
`dpl-a` and `dpl-b` output directories, then copied to `build-a` / `build-b`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `DirectPlay.obj` | 19761 | `cf5c6c8544ce3d4548f11267662f51591207da146f27a78b20c481cba41713c3` | `a38f9cee1e5ab9210c365e1ba573c5eb2250af214afda156d7291dd451355a16` |
| `host.obj` | 6759 | `d32e79e4676c260a58c8e94b3756359fc8f59e9105504cb25f2c8e7815b5d3ce` | `8512d85abc40a477726733a9e85328118b24fa2f26a5f4dac44647a6563a6e14` |
| `host.exe` | 330752 | `87908fd46f4ee984e4f7cf0806913897fc7ed64bc12b8e1fcfa279e55c23b8b5` | `3328066789e48251299a26fec3e60eb07f96dd757e2d2422c22c06c35f44d46a` |
| `host.map` | 293825 | `297a47a3fef13d76b659d7a7866aaf64ea53a7e6be30faf30db520481a4fde29` | `cda6f46a432f3917fe94c3292981a5b0ab43d0f564138b5ea172cc51b27281b2` |

Byte comparison: `DirectPlay.obj` and `host.obj` differ only at byte 4 (COFF timestamp);
`host.exe` differs only at byte 184 (PE timestamp); `host.map` differs only in the
timestamp text bytes. `cl.log`, `cl3.log`, `link.log` are identical between builds; all
code, relocations, symbols and summaries agree.

## Input audit

Public summary (`input_audit_directplay_public.json`): 3 source files,
902 lines, 0 binary inputs, 0 placeholder
markers, 0 byte arrays, 0 hex string literals,
0 number arrays, 0 inline-assembly lines, 0
sequences/bytes found in the reference, 2 string literals (both in reference),
9 empty bodies and 2 constant-return bodies
(all declarations/link stand-ins/host stubs).

Per-file private listing:
- `.local/m5/modules/directplay/src/DirectPlay.cpp`: 551 lines, 0 markers, 0 empty bodies, 2 constant-return bodies, 0 byte arrays, 1 strings.
- `.local/m5/modules/directplay/src/decls.h`: 265 lines, 0 markers, 4 empty bodies, 0 constant-return bodies, 0 byte arrays, 1 strings.
- `.local/m5/modules/directplay/src/host.cpp`: 86 lines, 0 markers, 5 empty bodies, 0 constant-return bodies, 0 byte arrays, 0 strings.

## Ledger expectation

Expected coverage rows (32 code + 3 data):

```
code 0x0048fb90 31   ?EnumDPCallback@@YGHPAU_GUID@@PADKKPAX@Z
code 0x0048fbc0 32   ?EnumPlayersCallback@@YGHKPAD0KPAX@Z
code 0x0048fbf0 44   ?EnumSessionsCallback@@YGHPBUDPSESSIONDESC2@@PAKKPAX@Z
code 0x0048fc30 8    ?OnDPEnumerate@CDirectPlay@@MAEHPAU_GUID@@PADKK@Z
code 0x0048fc50 23   ?OnPlayerEnumerate@CDirectPlay@@MAEHKPAD0K@Z
code 0x0048fc80 23   ?OnSessionEnumerate@CDirectPlay@@MAEHPBUDPSESSIONDESC2@@PAKK@Z
code 0x0048fcb0 42   ?CreateLobby@CDirectPlay@@QAEHXZ
code 0x0048fcf0 88   ?CreatePlayer@CDirectPlay@@QAEDAAKPAD@Z
code 0x0048fd70 35   ?DestroyPlayer@CDirectPlay@@QAEDK@Z
code 0x0048fdb0 5    ?OnConfigureConnection@CDirectPlay@@UAEHPAUDPLCONNECTION@@@Z
code 0x0048fdd0 28   ?EnumerateServiceProviders@CDirectPlay@@QAEHXZ
code 0x0048fe00 214  ?Exist@CDirectPlay@@QAEHPAU_GUID@@@Z
code 0x0048ff20 605  ?Host@CDirectPlay@@QAEHXZ
code 0x00490220 853  ?Join@CDirectPlay@@QAEHAAVCStr255@@@Z
code 0x00490660 49   ?JoinYourSession@CDirectPlay@@QAEHXZ
code 0x004906b0 78   ?ShutDown@CDirectPlay@@QAEXXZ
code 0x00490720 37   ?OnEnumSessionsTimeout@CDirectPlay@@UAEHPAK@Z
code 0x00490760 47   ?PickServiceProvider@CDirectPlay@@UAEHAAU_GUID@@@Z
code 0x004907a0 23   ?PickSessionToJoin@CDirectPlay@@UAEHAAU_GUID@@@Z
code 0x004907d0 61   ?Send@CDirectPlay@@QAEHKPAXH@Z
code 0x00490820 186  ?Receive@CDirectPlay@@QAEHAAK0AAPAX@Z
code 0x00490910 46   ?SetPlayerData@CDirectPlay@@QAEHPAXK@Z
code 0x00490950 47   ?GetPlayerData@CDirectPlay@@QAEHKPAXAAK@Z
code 0x00490990 322  ?GetPlayerIPAddress@CDirectPlay@@QAE?AVCStr255@@XZ
code 0x00490b40 120  ?EnumAddressCallback@CDirectPlay@@KAHABU_GUID@@KPBXPAX@Z
code 0x00490be0 95   ?EnumAddressCallbackWalkabout@CDirectPlay@@KAHABU_GUID@@KPBXPAX@Z
code 0x00490c60 175  ?GetLobbiedPlayerName@CDirectPlay@@QAE?AVCStr255@@XZ
code 0x00490d40 179  ?GetLobbiedSessionName@CDirectPlay@@QAE?AVCStr255@@XZ
code 0x00490e30 476  ?InitFromLobby@CDirectPlay@@QAEHXZ
code 0x00491090 197  ?CheckForLobbyLaunch@CDirectPlay@@SADXZ
code 0x004911a0 195  ?SetJoinable@CDirectPlay@@QAEXD@Z
code 0x004912b0 37   ?SetSessionDescData@CDirectPlay@@QAEXPAUDPSESSIONDESC2@@@Z
data 0x00747400 16   ?DPSPGUID_MPLAYER@@3U_GUID@@A
data 0x00747414 26   ??_C@_0BK@GOBN@D?3?2Epsilon?2DirectPlay?4cpp?$AA@
data 0x00747434 49   ??_C@_0DB@MNJB@Unavailable?0?5Connection?5by?5Onlin@
```

Expected status: **complete** — all 32 code members exact outside relocation sites in
the object (3,449/3,449 unmasked bytes equal across 952 relocation bytes); all 3 data rows
exact (91/91 linked bytes). In the host-linked evidence 6 code rows are raw exact
(157/157 bytes) and all 3 data rows are raw exact; the remaining 26 linked code rows
contain host relocation/address bytes.
