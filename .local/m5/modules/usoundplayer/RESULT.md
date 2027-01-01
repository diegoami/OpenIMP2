# USoundPlayer.obj module result (private)

Complete: all 16 code members match the pinned image outside relocation sites in the
object (1,362/1,362 unmasked bytes equal; 360 relocation bytes masked), all six data rows
are accounted for and match the target (123/123 unmasked bytes equal; the class record,
priority table and both strings outside relocations; the 204-byte vtable and 24-byte jump
table are entirely relocation-marked pointer dwords), nothing is missing, and the two
clean builds agree apart from timestamps.

## Files

Module tree (`.local/m5/modules/usoundplayer/`):
- `src/decls.h` — private declarations for `CObject`/`TObject`/`TEventHandler` (the MFC
  runtime-class shape), `TSoundPlayer` (0xc4 bytes, 51-slot vtable), `CCDPlayer`,
  `CGameClock`, `TAssetMgr`, and the `USOUND_FILE` original-source-path macro.
- `src/USoundPlayer.cpp` — candidate definitions of the 16 code members, the
  `musicPriority[16]` static const table, the `checkCounter`/`musicQuiet` statics and the
  BSS global `gCDUPP`.
- `src/host.cpp` — link stand-ins for the other units' functions, the opaque
  `TEventHandler` virtual slots and a host `main` exercising the unit's members; no
  candidate code.
- `compile.sh`, `build.sh` — isolated `D:\usp` staging, `D:\usp\tmp` temp, VC 5.0 SP3
  flags `/nologo /W3 /GX /MT /c /O2 /Ob2` (no `/Oa`) and the standard
  `nafxcw.lib winmm.lib user32.lib` link line, with host default libraries for the MFC
  archive (`gdi32`, `comdlg32`, `winspool`, `advapi32`, `shell32`, `comctl32`).
- `members.py`, `members.json` — 22-row member table (16 function rows + 6 data rows).
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`USoundPlayer.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `usoundplayer-a.json`, `usoundplayer-a-public.json`,
  `usoundplayer-b.json`, `usoundplayer-b-public.json`
- `reports-usoundplayer-a/` (22 linked reports), `reports-usoundplayer-b/` (22)
- `input_audit_usoundplayer_private.json`, `input_audit_usoundplayer_public.json`

## Placement and boundaries

- `units.py USoundPlayer.obj`: map-to-image code shift `0xd6e0`, support `17/17`;
  image `0x6064b0..0x606dac`, 16 listed entries and 1,722 bytes of listed bodies.
  The 17th code symbol is the `??_E`/`??_G` scalar/vector deleting destructor alias at
  `0x6066f0`; the map lists both names there.
- The next `GetNextMusicTrack` bytes are its 24-byte six-entry switch jump table at
  `0x606dac..0x606dc4` (dwords `0x606da5, 0x606c7b, 0x606c9e, 0x606d1d, 0x606da5,
  0x606da5`), then NOP/INT3 padding before the next unit. `functions.csv` has a 37-byte
  false-positive entry at `0x606dac` covering the jump table and padding; the jump table
  is carried as an unnamed data row with `from` `?GetNextMusicTrack@@IAEHXZ` `+332`.
- Data shifts (map -> image): rdata `+0xf1b8` for the class record and vtable; data
  `+0x10358` for the two strings. Actual target addresses are in the table below.
- The static `const` priority table sits immediately before the class record in `.rdata`
  (`0x710dd8`, 64 bytes, `-0x40` from the class record), matching the target layout.
- Map public `?gCDUPP@@3P6ADXZA` is at image `0x7608a4`, beyond the raw `.data` file end
  (`0x759400`), i.e. BSS with no file bytes. Under the established BSS policy it is not a
  data row; the source defines `char (*gCDUPP)();` and `checkCounter`/`musicQuiet` are the
  other zero-initialised statics.

## Reconstructed source notes

- All 16 functions are reconstructed in source from the observed target bodies. The unit
  needs `/O2 /Ob2` without `/Oa`; `/Oa` changes `FadeCD`, `StopMusic` and `CreateTimer`
  call/order shapes.
- `ServiceCDProc` uses `gGameClock->field62_ - now + player->fieldb8_` and the
  `if (player) { ... return result; } return 0;` shape; `ServiceCD` uses
  `gGameClock->field62_ + fieldb8_ - now` with `left` and `result` updated in the failure
  branch. To reproduce the target's opposite `add`/`sub` order in these two functions,
  the private declaration header keeps `TEventHandler`'s vtable slot count/order and the
  `Free`/`DoIdle` overrides while representing its other virtual declarations as opaque
  slots (`v1`, `v2`, ...); this sets the compiler's expression-order state without
  changing the 51-slot `TSoundPlayer` vtable or any emitted code signature. `ServiceCD`
  is defined before `ServiceCDProc` (both compiled exact in that order).
- `TSoundPlayer::CreateObject`/constructor use the target's class-record, vtable and
  timer-array shapes (`?CreateObject` 171 B, ctor 128 B); deleting destructor is emitted
  as `??_G` with the map's `??_E` alias.
- `CheckMusicStatus` uses local `int next = field70_; int current = field72_;` and the
  priority comparison; `PlayCDTrack` uses the local clock pointer in the `IsCDReady`
  failure block, and `GetNextMusicTrack` uses explicit unrolled ifs and the ternary
  `(rand() & 0x800) ? first : second`. These shapes account for all unmasked target bytes.
- The `USOUND_FILE` path is the original `D:\Epsilon\Cross\USoundPlayer.cpp` literal used
  by the `Break` call. The source file is staged at `D:\usp` as required, so the audit
  reports this legitimate reference-path literal just as for McAppUI header paths.

## Member table (22 rows: 16 code + 6 data)

| # | name | entry | size | kind / locator | object / data result |
|---|------|-------|------|----------------|----------------------|
| 1 | `?ServiceCDProc@@YADXZ` | 0x006064b0 | 125 | code | exact outside 7 relocations (28 B) |
| 2 | `?CreateObject@TSoundPlayer@@SGPAVCObject@@XZ` | 0x00606550 | 171 | code | exact outside 10 relocations (40 B) |
| 3 | `?GetRuntimeClass@TSoundPlayer@@UBEPAUCRuntimeClass@@XZ` | 0x00606630 | 6 | code | exact outside 1 relocation (4 B) |
| 4 | `??0TSoundPlayer@@QAE@XZ` | 0x00606650 | 128 | code | exact outside 8 relocations (32 B) |
| 5 | `??_GTSoundPlayer@@UAEPAXI@Z` | 0x006066f0 | 30 | code (`??_E` alias) | exact outside 2 relocations (8 B) |
| 6 | `??1TSoundPlayer@@UAE@XZ` | 0x00606720 | 7 | code | exact outside 1 relocation (4 B) |
| 7 | `?DoIdle@TSoundPlayer@@UAEDW4IdlePhase@@@Z` | 0x00606740 | 73 | code | exact outside 6 relocations (24 B) |
| 8 | `?ServiceCD@TSoundPlayer@@QAEDXZ` | 0x006067b0 | 113 | code | exact outside 6 relocations (24 B) |
| 9 | `?CheckMusicStatus@TSoundPlayer@@IAEXXZ` | 0x00606850 | 270 | code | exact outside 15 relocations (60 B) |
| 10 | `?PlayCDTrack@TSoundPlayer@@IAEXHD@Z` | 0x006069b0 | 208 | code | exact outside 15 relocations (60 B) |
| 11 | `?PlayOneCDTrack@TSoundPlayer@@IAEXH@Z` | 0x00606ac0 | 17 | code | exact outside 1 relocation (4 B) |
| 12 | `?StopMusic@TSoundPlayer@@QAEXD@Z` | 0x00606af0 | 106 | code | exact outside 6 relocations (24 B) |
| 13 | `?SetCDVolume@TSoundPlayer@@QAEXF@Z` | 0x00606b80 | 22 | code | exact outside 2 relocations (8 B) |
| 14 | `?FadeCD@TSoundPlayer@@IAEXXZ` | 0x00606bb0 | 46 | code | exact outside 4 relocations (16 B) |
| 15 | `?EnterMusicMode@TSoundPlayer@@QAEXW4eMusicMode@@H@Z` | 0x00606bf0 | 68 | code | exact outside 1 relocation (4 B) |
| 16 | `?GetNextMusicTrack@TSoundPlayer@@IAEHXZ` | 0x00606c60 | 332 | code | exact outside 5 relocations (20 B) |
| 17 | jump table of `GetNextMusicTrack` | 0x00606dac | 24 | data; `from` `?GetNextMusicTrack@@IAEHXZ` `+332` | all 24 B mask 6 pointer dwords; 0 unmasked; linked address `0x401cec` |
| 18 | `musicPriority[16]` | 0x00710dd8 | 64 | data; `from` `?classTSoundPlayer@@2UCRuntimeClass@@B` `-0x40` | raw exact 64/64 |
| 19 | `?classTSoundPlayer@TSoundPlayer@@2UCRuntimeClass@@B` | 0x00710e18 | 24 | data | exact outside 3 pointer fields (12/12 unmasked) |
| 20 | `??_7TSoundPlayer@@6B@` | 0x00710e68 | 204 | data | 51 pointer dwords, all 204 B masked; 0 unmasked |
| 21 | `??_C@_0N@IBNB@TSoundPlayer?$AA@` | 0x007500fc | 13 | data | raw exact 13/13 |
| 22 | `??_C@_0CC@PHFE@D?3?2Epsilon?2Cross?2USoundPlayer?4cp@` | 0x0075010c | 34 | data | raw exact 34/34 |

Object compare totals: 16/16 functions exact outside relocations, 16/16 compared, missing 0,
raw exact 0, bytes compared 1,362, equal 1,362, relocation bytes 360. Every function has
at least one absolute link-dependent field, hence raw exact is 0.

## module_evidence summary (pad 16; build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): 16 functions, compared 16/16, missing 0, raw exact 0, exact outside
  relocations 16/16, bytes compared 1,362, equal 1,362, relocation bytes 360.
- Linked code (host build): compared 16/16, missing 0, exact 0, exact bytes 0, exact with
  padding 0/0, padding bytes 0. Residuals are the expected host-link address differences:
  every candidate function carries at least one relocation (imports/globals/vtable/calls)
  and the host image places them at different addresses from the pinned image. No
  candidate code bytes mismatch outside those relocation sites.
- Gaps: compared 0/0, exact 0, layout differences 0 (no adjacent raw-exact linked code
  pair in this host link).
- Data: 6 objects, missing 0, bytes compared 123, equal 123, raw exact 3
  (`musicPriority` + the two strings), exact outside relocations 4 (adds the class
  record), relocation bytes 240. The 204-byte vtable (51 pointer dwords) and 24-byte jump
  table (6 pointer dwords) are 100% relocation-masked, so the tool reports
  `exact_outside_masks: false` for them by definition while all pointer fields are
  verified outside relocations (same precedent as UFuzzy/Disclaimer/McWindow/McAppUI
  vtables). The jump table data row resolves at `0x00401cec` and its dword offsets match
  the target's `0x145/0x1b/0x3e/0xbd/0x145/0x145` slots.
- Linked member addresses (both builds): code `ServiceCDProc` 0x401440,
  `CreateObject` 0x401500, `GetRuntimeClass` 0x4014e0, ctor 0x4015e0,
  `??_G` 0x401680, dtor 0x401700, `DoIdle` 0x401720, `ServiceCD` 0x4013a0,
  `CheckMusicStatus` 0x401790, `PlayCDTrack` 0x4018f0, `PlayOneCDTrack` 0x401a00,
  `StopMusic` 0x401a30, `SetCDVolume` 0x401ac0, `FadeCD` 0x401af0,
  `EnterMusicMode` 0x401b30, `GetNextMusicTrack` 0x401ba0;
  data jump table 0x401cec, `musicPriority` 0x43c000, class record 0x43c040,
  vtable 0x43c070, `"TSoundPlayer"` 0x446fa0, source path string 0x446fb0.
- Module identity digest (both builds):
  `6cf839fa28374428658180338f3cf39dcd02cd668d03f403e9acaec4833f0cbc`.

## Two-build comparison

Builds were run as `build.sh usp-a` then `build.sh usp-b`, separated by 4 seconds; COFF
object headers record build times 6 seconds apart.

- `build-a/USoundPlayer.obj`: 13,501 bytes, SHA-256
  `346026fd927327a74c857d8fa6079bb5e0f8a86b2de8fdf970c5d746c6f877ad`
- `build-b/USoundPlayer.obj`: 13,501 bytes, SHA-256
  `a683312b0917a1d96342d260f73e77235046d199299dac69df7a3e70afeb15b4`
  (differs only at byte offset 4, the COFF timestamp)
- `build-a/host.obj`: 21,382 bytes, SHA-256
  `8cab28381327d00f65d35c276a8dc58cb62cf4adae2f47e18030c123ed76522b`;
  `build-b/host.obj`: `3eea36cc2999f7862cbb178ee3653b9d948d48c0807a53c14acd27bba3d86677`
  (differs only at byte offset 4, the COFF timestamp)
- `build-a/host.exe`: 333,312 bytes, SHA-256
  `5424588a61e229271c70c2191705e320496a37c2b0c94055c6bdb87924a502ed`;
  `build-b/host.exe`: `7666782755dab9c35e020daf85a46c829af4922420b23cc095e8a033e083f6cd`
  (differs only at byte offset 184, the PE timestamp)
- `build-a/host.map`: 300,944 bytes, SHA-256
  `413d0b1728c3bdcdbc154cc8b28be559ab0d63ed0bc5174a2f38d67e942ac0f5`;
  `build-b/host.map`: `78b463c382c2fdaa706a31e0124167f1425bc1ccabf85590510a02174007212d`
  (differs only in the three timestamp-character bytes)

## Input audit

3 source files, 597 lines, 0 binary inputs:
- placeholder markers: 1 line (`host.cpp` line 1 comment `placeholders, not compared`)
- empty bodies: 44 (35 host link stubs; 6 inline `CObject`/`TObject` empty ctor/copy/dtor
  declarations in `decls.h`; 3 in `USoundPlayer.cpp`: the two empty success branches and
  `TSoundPlayer::~TSoundPlayer`)
- constant-return bodies: 10 (host link stand-ins)
- number arrays: 1 (`musicPriority` initializer values, the target table itself)
- byte arrays: 0; hex string literals: 0; inline assembly: 0
- string literals: 7, of which 1 is in the reference (`USOUND_FILE` original source path;
  the other 6 are host `#pragma comment(lib, ...)` library names)
- reference byte/sequence occurrences: 0

No reference code bytes or copied sequences are embedded; the only reference string is the
declared original `__FILE__` path required for the `Break` call, and the numeric array is
the reconstructed priority table.

## Exact ledger expectation

Expected coverage rows, all in this unit's scope (no missing rows, no remaining mismatch;
first differing offset is `None` for every compared object member):

```
function 0x006064b0 125 ?ServiceCDProc@@YADXZ
function 0x00606550 171 ?CreateObject@TSoundPlayer@@SGPAVCObject@@XZ
function 0x00606630 6   ?GetRuntimeClass@TSoundPlayer@@UBEPAUCRuntimeClass@@XZ
function 0x00606650 128 ??0TSoundPlayer@@QAE@XZ
function 0x006066f0 30  ??_GTSoundPlayer@@UAEPAXI@Z
function 0x00606720 7   ??1TSoundPlayer@@UAE@XZ
function 0x00606740 73  ?DoIdle@TSoundPlayer@@UAEDW4IdlePhase@@@Z
function 0x006067b0 113 ?ServiceCD@TSoundPlayer@@QAEDXZ
function 0x00606850 270 ?CheckMusicStatus@TSoundPlayer@@IAEXXZ
function 0x006069b0 208 ?PlayCDTrack@TSoundPlayer@@IAEXHD@Z
function 0x00606ac0 17  ?PlayOneCDTrack@TSoundPlayer@@IAEXH@Z
function 0x00606af0 106 ?StopMusic@TSoundPlayer@@QAEXD@Z
function 0x00606b80 22  ?SetCDVolume@TSoundPlayer@@QAEXF@Z
function 0x00606bb0 46  ?FadeCD@TSoundPlayer@@IAEXXZ
function 0x00606bf0 68  ?EnterMusicMode@TSoundPlayer@@QAEXW4eMusicMode@@H@Z
function 0x00606c60 332 ?GetNextMusicTrack@TSoundPlayer@@IAEHXZ
data     0x00606dac 24  jump table of GetNextMusicTrack
data     0x00710dd8 64  musicPriority[16]
data     0x00710e18 24  ?classTSoundPlayer@TSoundPlayer@@2UCRuntimeClass@@B
data     0x00710e68 204 ??_7TSoundPlayer@@6B@
data     0x007500fc 13  ??_C@_0N@IBNB@TSoundPlayer?$AA@
data     0x0075010c 34  ??_C@_0CC@PHFE@D?3?2Epsilon?2Cross?2USoundPlayer?4cp@
```

The only residuals are the expected link-dependent pointer/call relocations in the host
build (0/16 raw-exact linked functions) and the two data rows whose bytes are entirely
relocation fields (vtable 204 B, jump table 24 B; 0 unmasked bytes, tool
`exact_outside_masks: false` by definition).
