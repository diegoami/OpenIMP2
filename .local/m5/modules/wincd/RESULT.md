# win_cd.obj module result (private)

Complete: all 15 code members match the pinned image outside relocation sites in the
compiler object (15/15 `exact_outside_relocations`, 978/978 unmasked bytes equal, 35
relocation sites / 140 bytes, 0 missing; 1 raw exact `_winCdError` at 3 bytes). Both data
rows are exact in the linked image: the 4-byte initialized global and the 8-byte
class-name string are raw exact (12/12 unmasked bytes, 0 relocated pointer fields). Both
clean builds agree apart from COFF/PE/map/ILK timestamps.

## Placement verification

- `units.py win_cd.obj` reports shift `0xfe20` with support 8/15 and an apparent image span
  `0x67bfa0..0x67c587` (26 listed entries, 874 B). That vote is a collision: the span
  covers the following units' initializer/function cluster, not `win_cd`. The real target
  code is fixed from map order, run4 entries and direct references to the unit's data:
  - 15 functions at `0x0067b940..0x0067bf83`, all on listed run4 entries (1,118 body bytes):
    the 15 public symbols of `win_cd.obj` in map order, with no COMDAT alias
    (`i win_cd.obj` is absent), no unlisted initializer, no static wrapper and no BSS
    global.
  - map -> target shifts vary because of the earlier map build's alignment/gaps:
    `+0xf7c0` for the first five functions (`_winInitCdMixerDeviceNumber` through
    `_winCdSetVolume`), `+0xf7d0` for `_winCdGetVolume` through `_winCdPlay`, `+0xf800`
    for `_winCdOpen`, and `+0xf830` for `_winCdClose` through `_winCdError`. Order and
    every public symbol are preserved.
  - neighbours: the preceding unit's last listed entry ends at `0x0067b92e` (function at
    `0x0067b910`, 30 B); 18 filler bytes (2 NOP + 16 INT3) lead to our first function at
    `0x0067b940`. Our last function `_winCdError` ends at `0x0067bf83`; 29 filler bytes
    (13 NOP + 16 INT3) lead to the next unit's initializer cluster starting at `0x0067bfa0`
    (`WinRifficModalMessage`). Map order neighbours are `wave.obj`, `WBlitMask.obj`,
    `win_cd.obj`, `WinRifficModalMessage.obj`, `WListExtra.obj`, `WMovie.obj`.
- Data publics from the map (2):
  - `?gWinCdMixerDeviceNumber@@3HA`: target `0x0075369c`, size 4, bytes `ff ff ff ff`
    (source `int gWinCdMixerDeviceNumber = -1;`).
  - `??_C@_07JNJJ@cdaudio?$AA@`: target `0x007536f8`, size 8, bytes `"cdaudio\0"`.
  - The map data addresses (`0x743340` / `0x743344`) do not share one target shift: the
    target places three compiler string literals used by the assert calls between the
    global and `cdaudio` (`D:\Epsilon\win_cd.cpp` at `0x007536a0`, `_winCdPlay` at
    `0x007536bc`, `if(_winInitCdMixerDeviceNumber()==0)` at `0x007536cc`). Candidate
    shifts are `+0x1035c` for the global and `+0x103b4` for `cdaudio`. The three literals
    are emitted by the candidate object as compiler string constants (separate `.data`
    sections), and are not map public data rows.

## Reconstructed source shapes

- `decls.h`: Win32/MMSYSTEM declarations, `WINCD_FILE "D:\\Epsilon\\win_cd.cpp"`,
  `void ShowAssertDialog(char *file, long line, char *text);`, and the 15 public
  prototypes with the map's calling conventions/parameter types. `host.cpp` supplies only
  the empty `ShowAssertDialog` stand-in and `main`.
- `win_cd.cpp`: `#include "decls.h"`; initialized global `int gWinCdMixerDeviceNumber = -1;`.
  - `_winInitCdMixerDeviceNumber` enumerates `auxGetNumDevs()`/`auxGetDevCapsA` with signed
    loop counters, tests `(caps.wPid & 7) == AUXCAPS_CDAUDIO || == AUXCAPS_AUXIN` (the
    object/target both read the `AUXCAPS` word at offset +2), stores the matching index,
    and sets `-1` / returns 0 on a caps error, else returns 1.
  - `_winNativeCdSetStereoVolume`/`SetMonoVolume`/`GetMonoVolume` check
    `gWinCdMixerDeviceNumber == -1`, then call `auxSetVolume` / `auxGetVolume`
    (stereo combines `left + (right << 16)`; mono uses `volume + (volume << 16)`; getter
    stores the fetched value into the out pointer and returns 1).
  - `_winCdSetVolume` enumerates aux devices and sets `volume | (volume << 16)` on each
    `caps.wPid & 7 == AUXCAPS_CDAUDIO`, returning `error == 0`; `_winCdGetVolume` calls
    `auxGetVolume` per device, assigns the value and returns 1 for a matching device on
    success, or zeroes the out value and returns 0 on error.
  - `_winCdStatus` sends `MCI_STATUS`/`MCI_STATUS_ITEM` with `dwItem = MCI_STATUS_MODE`
    and returns whether the returned mode differs from `MCI_MODE_STOP`;
    `cdIsMediaPresent`, `cdGetCurrentTrack`, `cdGetNumTracks` send the corresponding
    `MCI_STATUS` items (`MEDIA_PRESENT`, `CURRENT_TRACK`, `NUMBER_OF_TRACKS`) and return
    the returned value on success, 0 on error.
  - `_winCdPlay` sets `MCI_SET_PARMS.dwTimeFormat = MCI_FORMAT_TMSF` and sends
    `MCI_SET`/`MCI_SET_TIME_FORMAT`; on error it calls
    `ShowAssertDialog(WINCD_FILE, 407, "_winCdPlay")` and returns. On success it sends
    `MCI_PLAY` with `MCI_FROM` and TMSF track bytes (`MCI_MAKE_TMSF(track,0,0,0)`,
    `MCI_MAKE_TMSF(track+1,0,0,0)`), then `MCI_PLAY` with `MCI_TO` if the first call
    succeeded.
  - `_winCdOpen` zeroes `MCI_OPEN_PARMS` with `memset`, explicitly sets
    `open.wDeviceID = 0` and `open.lpstrDeviceType = "cdaudio"`, sends `MCI_OPEN` with
    `MCI_OPEN_TYPE | MCI_OPEN_SHAREABLE` for device 0, returns 0 on error, saves
    `open.wDeviceID`, then inlines `_winInitCdMixerDeviceNumber()` (`/Ob2`); on an init
    failure it calls `ShowAssertDialog(WINCD_FILE, 506,
    "if(_winInitCdMixerDeviceNumber()==0)")` and returns 0, otherwise returns the device.
  - `_winCdClose` returns whether `mciSendCommandA(device, MCI_CLOSE, 0, 0)` == 0;
    `_winCdStop` sends `MCI_STOP` with a stack parameter block; `_winCdError` has an empty
    body (the 3-byte `ret 4` target).

## Member table (17 rows: 15 code + 2 data)

| # | symbol | target entry | size | object outside relocs / unmasked / reloc sites | linked result |
|---|--------|--------------|------|------------------------------------------------|---------------|
| 1 | `?_winInitCdMixerDeviceNumber@@YGHXZ` | 0x0067b940 | 110 | yes, 94/94, 4 | non-exact (host import); first diff 11 |
| 2 | `?_winNativeCdSetStereoVolume@@YGHKK@Z` | 0x0067b9d0 | 44 | yes, 36/36, 2 | non-exact; first diff 1 |
| 3 | `?_winNativeCdSetMonoVolume@@YGHK@Z` | 0x0067ba10 | 43 | yes, 35/35, 2 | non-exact; first diff 2 |
| 4 | `?_winNativeCdGetMonoVolume@@YGHPAK@Z` | 0x0067ba50 | 56 | yes, 48/48, 2 | non-exact; first diff 2 |
| 5 | `?_winCdSetVolume@@YGHK@Z` | 0x0067baa0 | 100 | yes, 88/88, 3 | non-exact; first diff 9 |
| 6 | `?_winCdGetVolume@@YGHAAK@Z` | 0x0067bb30 | 117 | yes, 105/105, 3 | non-exact; first diff 7 |
| 7 | `?_winCdStatus@@YGHI@Z` | 0x0067bbd0 | 70 | yes, 66/66, 1 | non-exact; first diff 33 |
| 8 | `?cdIsMediaPresent@@YAHI@Z` | 0x0067bc40 | 53 | yes, 49/49, 1 | non-exact; first diff 33 |
| 9 | `?cdGetCurrentTrack@@YAHI@Z` | 0x0067bc90 | 53 | yes, 49/49, 1 | non-exact; first diff 33 |
| 10 | `?cdGetNumTracks@@YAHI@Z` | 0x0067bce0 | 53 | yes, 49/49, 1 | non-exact; first diff 33 |
| 11 | `?_winCdPlay@@YGXGI@Z` | 0x0067bd30 | 145 | yes, 129/129, 4 | non-exact; first diff 15 |
| 12 | `?_winCdOpen@@YGGXZ` | 0x0067be00 | 213 | yes, 177/177, 9 | non-exact; first diff 55 |
| 13 | `?_winCdClose@@YGHI@Z` | 0x0067bf20 | 32 | yes, 28/28, 1 | non-exact; first diff 16 |
| 14 | `?_winCdStop@@YGXI@Z` | 0x0067bf50 | 26 | yes, 22/22, 1 | non-exact; first diff 19 |
| 15 | `?_winCdError@@YGXK@Z` | 0x0067bf80 | 3 | yes, 3/3, 0 | **exact** 3 B (16 B with padding) |
| D1 | `?gWinCdMixerDeviceNumber@@3HA` | 0x0075369c | 4 | data | linked 0x00409a30; exact 4/4 |
| D2 | `??_C@_07JNJJ@cdaudio?$AA@` | 0x007536f8 | 8 | data | linked 0x00409a8c; exact 8/8 |

Linked member addresses (both builds): code `_winInitCdMixerDeviceNumber` `0x4010b0`,
`_winNativeCdSetStereoVolume` `0x401140`, `_winNativeCdSetMonoVolume` `0x401180`,
`_winNativeCdGetMonoVolume` `0x4011c0`, `_winCdSetVolume` `0x401210`,
`_winCdGetVolume` `0x4012a0`, `_winCdStatus` `0x401340`, `cdIsMediaPresent` `0x4013b0`,
`cdGetCurrentTrack` `0x401400`, `cdGetNumTracks` `0x401450`, `_winCdPlay` `0x4014a0`,
`_winCdOpen` `0x401570`, `_winCdClose` `0x401690`, `_winCdStop` `0x4016c0`,
`_winCdError` `0x4016f0`; data global `0x00409a30`, `cdaudio` `0x00409a8c`.

## Evidence summary (`module_evidence.py --pad 16`)

Both builds give the same summary (`.local/evidence/modules/wincd-{a,b}.json`,
`wincd-{a,b}-public.json`, `reports-wincd-{a,b}/` with 17 linked reports each):

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Object (functions): compared 15/15, missing 0, raw exact 1 (`_winCdError`), exact
  outside relocations **15/15**, bytes compared 978, bytes equal **978**, relocation
  bytes 140 (35 sites). `exact_outside_relocations` includes all 15 functions.
- Data: 2 objects, missing 0, raw exact 2, exact outside relocations 2, bytes compared 12,
  bytes equal 12, relocation bytes 0.
- Linked (functions): compared 15/15, missing 0, exact 1 (`_winCdError`, 3 bytes at
  `0x004016f0`), exact with padding 1 (16 padded bytes). The other 14 linked rows differ
  only at host-link IAT/data/call address bytes (first differences in the table), which is
  expected because the test host links `winmm.lib`/host addresses rather than the target's
  fixed addresses and incremental layout.
- Gaps: compared 0, exact 0, exact bytes 0, layout differences 0 (no linked-exact row
  precedes another member; target incremental-link NOP/INT3 filler is outside member
  bodies).
- Module identity digest (both builds):
  `3ad7e872055fe23a292278e148696d429b27190caf34c12f9b7abb8fe461e289`.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, tags `wcd-a` (2026-12-28T21:14:05Z) and
`wcd-b` (2026-12-28T21:14:11Z, 6 seconds apart), in isolated `D:\wcd` staging
(`D:\wcd\tmp`), into clean output directories and copied to `build-a/` and `build-b/`.

| file | size | build-a SHA-256 | build-b SHA-256 | a-vs-b diff |
|------|------|-----------------|-----------------|-------------|
| `win_cd.obj` | 6,110 | `a047f8d5b5025a1c9028c6f206323e07931e4be77eaaef0b7241cfabdbdaceee` | `d5e7178943a3b91117ddfa1492ffc2ca92cf801ae51f7b9463ad056a36a04457` | byte 4 (COFF timestamp) |
| `host.obj` | 630 | `ddf4184ce5677e2ea6bb586afbf521ff29ca869e2d5f3fb12d5d4b5e550834c7` | `50d086d1e1661a745458b927b03f08d96bd04e5c75a1cc7abd5a5397671d33b7` | byte 4 (COFF timestamp) |
| `host.exe` | 50,688 | `c8a943b01e6ecc5b649d48b1068b0f112fcfa4932dc3e56c0521690ea49a25b6` | `8b591526703c8cbbfd8d77a6fc30a13572423c8c9ab1ede10e715a788fa18cd7` | byte 184 (PE timestamp) |
| `host.map` | 29,232 | `ec9465bb5259e43e755173232f3fed5d3d0056b6c59634c60fe08c8fa840e4a1` | `69c5af8a43bec7fafe403e75a8e277002cdee9fcb63c2f7a9b228832edd7b5f0` | offsets 29,30,50,51 (timestamp text) |
| `host.ilk` | 106,276 | `92b9922f777e01f7c6db12baaef82f109da6e55baf451f6e4a4f448ea9bdc5b0` | `57040bb966c3a802ee080a5a0ca0f75b2fdd6a3087a7bc105fdbf9b67ba3d3d2` | 6 timestamp/header bytes |
| `cl.log` | 12 | `6e688da7222aa0656a465336e765c6ae942c70ce5e373b5ab186f7a6af508923` | same | identical |
| `cl3.log` | 10 | `a29b6abf7b175861abf2f8794b2f14a4b6be78cc94b7721f487517dcaa6f9f69` | same | identical |
| `link.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | same | identical |

Build-a identity object `a047f8d5...` and image `c8a943b0...`; build-b identity object
`d5e71789...` and image `8b591526...`.

## Input audit

`tools/input_audit.py` over `.local/m5/modules/wincd/src` with the pinned target searched:
3 source files, 213 source lines, 0 binary inputs, 0 placeholder marker lines, 2 empty
bodies, 1 constant-return body, 0 byte/number arrays, 0 hex string literals, 0 inline asm,
0 sequences/bytes found in the reference, 3 string literals (all in reference). Per file:

- `src/decls.h`: 32 lines, 0 markers, 0 empty bodies, 1 reference string literal
  (`D:\Epsilon\win_cd.cpp`; the target's source path).
- `src/host.cpp`: 12 lines, 0 markers, 1 empty body (`ShowAssertDialog` link stand-in),
  1 constant-return body (`main`), 0 strings.
- `src/win_cd.cpp`: 169 lines, 0 markers, 1 empty body (`_winCdError`; target body is the
  3-byte `ret 4`), 0 constant returns, 2 string literals in reference (`_winCdPlay` and
  `if(_winInitCdMixerDeviceNumber()==0)`; `cdaudio` is 7 chars and below the audit's
  8-char string threshold).

Audit files: `.local/evidence/modules/input_audit_wincd_private.json` and
`.local/evidence/modules/input_audit_wincd_public.json`.

## Ledger expectation

Expected coverage rows (15 code rows, 2 data rows; no COMDAT alias, no initializer/wrapper
rows, no BSS globals):

```
function 0x0067b940 110  ?_winInitCdMixerDeviceNumber@@YGHXZ
function 0x0067b9d0 44   ?_winNativeCdSetStereoVolume@@YGHKK@Z
function 0x0067ba10 43   ?_winNativeCdSetMonoVolume@@YGHK@Z
function 0x0067ba50 56   ?_winNativeCdGetMonoVolume@@YGHPAK@Z
function 0x0067baa0 100  ?_winCdSetVolume@@YGHK@Z
function 0x0067bb30 117  ?_winCdGetVolume@@YGHAAK@Z
function 0x0067bbd0 70   ?_winCdStatus@@YGHI@Z
function 0x0067bc40 53   ?cdIsMediaPresent@@YAHI@Z
function 0x0067bc90 53   ?cdGetCurrentTrack@@YAHI@Z
function 0x0067bce0 53   ?cdGetNumTracks@@YAHI@Z
function 0x0067bd30 145  ?_winCdPlay@@YGXGI@Z
function 0x0067be00 213  ?_winCdOpen@@YGGXZ
function 0x0067bf20 32   ?_winCdClose@@YGHI@Z
function 0x0067bf50 26   ?_winCdStop@@YGXI@Z
function 0x0067bf80 3    ?_winCdError@@YGXK@Z
data     0x0075369c 4    ?gWinCdMixerDeviceNumber@@3HA
data     0x007536f8 8    ??_C@_07JNJJ@cdaudio?$AA@
```

Expected status: **complete**. All 15 code members are exact outside relocation sites in
the compiler object; both data rows are represented and linked exact; no missing members.
The linked non-exact counts are expected host-link address bytes, and linked exact is 1
(`_winCdError`, 3 B) with data exact 2/2.

## Unresolved mismatches

None known for the module scope: 15/15 code members exact outside relocations in the
object (0 missing, 978/978 unmasked bytes), 2/2 data rows represented and linked exact
(12/12 bytes), and both builds identical apart from timestamps. Residual linked differences
are the 14 functions' host-link relocation bytes (IAT imports, string/global addresses and
internal call displacements; first-difference offsets in the member table), plus target
incremental-link filler between functions that is outside the member body/evidence scope.
