# SoundPlayer.obj module result (private)

Complete: all 18 code members match the pinned image outside relocation sites in the
object (1,221/1,221 unmasked bytes equal; 232 relocation bytes masked), all three data
rows are accounted for and match the target exactly (51/51 bytes), nothing is missing,
and the two clean builds agree apart from timestamps (and the linker's `host.ilk` state).

## Files

Module tree (`.local/m5/modules/soundplayer/`):
- `src/decls.h` — private declarations for the 8 file-scope initializer types
  (`GPoint`, `GRect`, `GBytes`, `GFlag`, `GPeriod`, `GTicks`), the `RsrcFile` resource
  file class, the 0x14-byte-header `Loaf` sound format, `CSoundPlayer` (layout
  0x00 `IDirectSound*`, 0x04 six `IDirectSoundBuffer*`, 0x1c `DSBUFFERDESC`, two 0x18-byte
  `RsrcFile` members at 0x30/0x48, 0x60 `HRESULT`), and the unit's string macro.
- `src/SoundPlayer.cpp` — candidate definitions of the 8 dynamic initializers (implicit
  from the file-scope objects), the 10 `CSoundPlayer` methods, and `gLoadQuiet`.
- `src/host.cpp` — link stand-ins for `RsrcFile::Open/Close/GetData`,
  `GetDataPathString`, `Break`, `DirectSoundCreate`, and a host `main` calling all ten
  methods; no candidate code.
- `compile.sh`, `build.sh` — isolated `D:\sp` staging, `D:\sp\tmp` temp, VC 5.0 SP3 flags
  `/nologo /W3 /GX /MT /c /O2 /Ob2` (no `/Oa`) and link line
  `nafxcw.lib winmm.lib user32.lib` with host pragma default MFC libraries.
- `members.py`, `members.json` — 21-row member table (18 code rows + 3 data rows).
- `compare.py` — private quick object comparison helper (scratch diagnostic).
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`SoundPlayer.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `soundplayer-a.json`, `soundplayer-a-public.json`
- `soundplayer-b.json`, `soundplayer-b-public.json`
- `reports-soundplayer-a/` (21 linked reports), `reports-soundplayer-b/` (21)
- `input_audit_soundplayer_private.json`, `input_audit_soundplayer_public.json`

## Placement and boundaries

- `units.py SoundPlayer.obj`: code shift `0x4b20` (19,232 decimal; not 19,216), support
  `8/10`; image range of the 8 listed entries `0x4b51a0..0x4b5790`, bodies 1,199 B.
- The ten public code symbols are the 10 `CSoundPlayer` methods. Eight land on listed
  functions at `0x4b51a0`..`0x4b57f0` with shift `0x4b20`; `StandTo` is a 5-byte tail
  jump thunk at `0x4b55f0` (not a `functions.csv` entry) and `Die` is at `0x4b57f0`
  (map address `0x4b0be0`, shift `0x4c10`). Target `Arise` is 384 bytes (`0x4b5610..`
  `0x4b5790` plus padding to `0x4b57f0`), 0xf0 bytes larger than the map build's slot;
  `Die` and the following `Splash.obj` therefore use shift `0x4c10`. The 10 functions
  total 1,279 bytes (including the 5-byte `StandTo` thunk).
- Unlisted initializers: 8 file-scope object constructors precede `CreateBasicBuffer` at
  `0x4b5040` (13 B), `0x4b5060` (13), `0x4b5080` (23), `0x4b50b0` (23), `0x4b50e0` (30),
  `0x4b5110` (21), `0x4b5140` (21), `0x4b5170` (30) — total 174 bytes, source order
  gPoint1, gPoint2, gRect1, gRect2, gFlag, gPeriod1, gPeriod2, gTicks. Their `_$E117`,
  `_$E120`, `_$E123`, `_$E126`, `_$E129`, `_$E132`, `_$E135`, `_$E138` object symbols
  are located by `from` offsets relative to `?CreateBasicBuffer` (`-0x160`..`-0x30`),
  matching both target and host build spacing.
- Data: three `.data` string rows at target `0x747be0` ("D:\Epsilon\SoundPlayer.cpp\0",
  27 B), `0x747c00` ("TacSound.rsrc\0", 13 B), `0x747c10` ("Sound.rsrc\0", 11 B).
  The map (earlier build) stored `Data\`-prefixed names (`0x737b34/0x737b54/0x737b6c`);
  the pinned image contains the shorter literals at shift `+0x100ac` from the map path
  string, so the rows use the target's actual literal addresses and sizes (the map's
  second/third symbol addresses reflect the longer old string table).
- BSS: the eight file-scope globals plus the zero-initialised `gLoadQuiet` (read before
  `Break` at line 0x88) and the two `RsrcFile` objects live beyond the raw `.data` end
  (`0x759400`) in loader-zeroed memory, so they are not data rows under the BSS policy.
  No RTTI/vtables/jump tables exist in this unit.

## Reconstructed source notes

- `CreateBasicBuffer` needs the `WAVEFORMATEX format` zeroed with `memset` and its fields
  assigned in the target order (`wFormatTag`, `nChannels`, `nSamplesPerSec`,
  `wBitsPerSample`, `nBlockAlign`, `nAvgBytesPerSec`), a `memset` of the embedded
  `DSBUFFERDESC`, and the shared `goto fail` cleanup (`fail: buffer = 0; return 0;`)
  to reproduce the target's store schedule and failure/success block order.
- `Play` needs a local result (`SetCurrentPosition(0)`, then `Play(0,0,0)` if it returned
  zero, return `result == 0`). `SetVolume` loops over six buffers checking each
  `SetVolume` result stored in offset `0x60`; the two-argument overload stores and tests
  one buffer. `StandBy` and `Die` have identical bodies (release six buffers and
  `IDirectSound`, null pointers, `Close` both resource files).
- `Load(Loaf*, int)` computes `(loaf->fc * loaf->f4) / 8 * loaf->f10` (signed divide by
  8 followed by the field at 0x10), copies from `loaf->data` (offset 0x14), zero-fills
  the remaining 16-bit samples, handles `DSERR_BUFFERLOST` with `Restore()` then a
  second `Lock`, and uses `lastResult_` (offset 0x60) for lock/unlock results. The
  definition order in the candidate places `Load(Loaf*, int)` before `Load(int, int)`
  because VC5 otherwise emits the two product operand loads in the opposite order (the
  object matches exactly with this order; target link order has the two overloads
  swapped, producing the one recorded host layout gap after `Play`).
- `Arise` checks `ds_`, lazily opens the two `RsrcFile` members using
  `CString(GetDataPathString()) + "Sound.rsrc"` / `+"TacSound.rsrc"` (MFC CString
  temporary calls match), calls `DirectSoundCreate(0, &ds_, 0)` in the success-branch
  form (`if ((lastResult_ = ...) == 0) { ... return 1; } ds_ = 0; return 0;`),
  `SetCooperativeLevel(AfxGetMainWnd()->GetSafeHwnd(), 1)`, and creates six buffers.
- `StandTo` compiles as a 5-byte tail jump to `Arise`.

## Member table (21 rows: 18 code + 3 data)

| # | name | entry | size | kind / locator | object / data result |
|---|------|-------|------|----------------|----------------------|
| 1 | `_$E117` | 0x004b5040 | 13 | code; `from` CreateBasicBuffer `-0x160` | exact outside 2 relocs (5/5 B) |
| 2 | `_$E120` | 0x004b5060 | 13 | code; `from` `-0x140` | exact outside 2 relocs (5/5 B) |
| 3 | `_$E123` | 0x004b5080 | 23 | code; `from` `-0x120` | exact outside 4 relocs (7/7 B) |
| 4 | `_$E126` | 0x004b50b0 | 23 | code; `from` `-0xf0` | exact outside 4 relocs (7/7 B) |
| 5 | `_$E129` | 0x004b50e0 | 30 | code; `from` `-0xc0` | exact outside 1 reloc (26/26 B) |
| 6 | `_$E132` | 0x004b5110 | 21 | code; `from` `-0x90` | exact outside 2 relocs (13/13 B) |
| 7 | `_$E135` | 0x004b5140 | 21 | code; `from` `-0x60` | exact outside 2 relocs (13/13 B) |
| 8 | `_$E138` | 0x004b5170 | 30 | code; `from` `-0x30` | exact outside 5 relocs (10/10 B) |
| 9 | `?CreateBasicBuffer@CSoundPlayer@@IAEHAAPAUIDirectSoundBuffer@@@Z` | 0x004b51a0 | 191 | code | exact raw (191/191 B, 0 relocs) |
| 10 | `?Play@CSoundPlayer@@QAEHH@Z` | 0x004b5290 | 54 | code | exact raw (54/54 B, 0 relocs) |
| 11 | `?Load@CSoundPlayer@@QAEHHH@Z` | 0x004b52e0 | 97 | code | exact outside 4 relocs (81/81 B) |
| 12 | `?Load@CSoundPlayer@@QAE_NPAULoaf@@H@Z` | 0x004b5370 | 299 | code | exact outside 3 relocs (287/287 B) |
| 13 | `?SetVolume@CSoundPlayer@@QAEHH@Z` | 0x004b54f0 | 61 | code | exact raw (61/61 B, 0 relocs) |
| 14 | `?SetVolume@CSoundPlayer@@QAEHHH@Z` | 0x004b5540 | 38 | code | exact raw (38/38 B, 0 relocs) |
| 15 | `?StandBy@CSoundPlayer@@QAEXXZ` | 0x004b5580 | 75 | code | exact outside 2 relocs (67/67 B) |
| 16 | `?StandTo@CSoundPlayer@@QAEXXZ` | 0x004b55f0 | 5 | code | exact outside 1 reloc (1/1 B) |
| 17 | `?Arise@CSoundPlayer@@QAEHXZ` | 0x004b5610 | 384 | code | exact outside 24 relocs (288/288 B) |
| 18 | `?Die@CSoundPlayer@@QAEXXZ` | 0x004b57f0 | 75 | code | exact outside 2 relocs (67/67 B) |
| 19 | `??_C@_0BL@POKK@D?3?2Epsilon?2SoundPlayer?4cpp?$AA@` | 0x00747be0 | 27 | data | exact raw 27/27 B |
| 20 | `??_C@_0O@PLPO@TacSound?4rsrc?$AA@` | 0x00747c00 | 13 | data | exact raw 13/13 B |
| 21 | `??_C@_0L@JEGN@Sound?4rsrc?$AA@` | 0x00747c10 | 11 | data | exact raw 11/11 B |

Object compare totals: 18/18 functions exact outside relocations, 18 compared, missing 0,
raw exact 4 (344 B: CreateBasicBuffer, Play, both SetVolume overloads), bytes compared
1,221, equal 1,221, relocation bytes 232 (58 sites). Initializers carry 22 relocations
(88 B); named functions carry 36 relocations (144 B).

## module_evidence summary (pad 16; builds a and b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object: 18 functions, compared 18/18, missing 0, raw_exact 4, exact outside
  relocations 18/18, bytes compared 1,221, equal 1,221, relocation bytes 232.
- Linked code: compared 18, missing 0, exact 4 (`CreateBasicBuffer` 191 B, `Play` 54 B,
  `SetVolume(int)` 61 B, `SetVolume(int,int)` 38 B — 344 B total), exact_with_padding 4
  (368 B with 64-byte padded slots). Remaining 14 linked rows differ only through
  relocation/host-address bytes proven equal outside relocations in the object report.
- Gaps: compared 3, exact 3, exact_bytes 80 (48 B after CreateBasicBuffer, 16 B after
  each SetVolume), layout_differences 1 (gap after Play: target 16 B, host 400 B because
  the candidate defines Load(Loaf*,int) before Load(int,int)).
- Data: objects 3, missing 0, exact 3, exact outside relocations 3, bytes compared 51,
  equal 51, raw exact 3, relocation bytes 0.
- Host addresses (both builds): code `_$E117` 0x4010b0, `_$E120` 0x4010d0, `_$E123`
  0x4010f0, `_$E126` 0x401120, `_$E129` 0x401150, `_$E132` 0x401180, `_$E135` 0x4011b0,
  `_$E138` 0x4011e0, CreateBasicBuffer 0x401210, Play 0x401300, Load@Loaf 0x401350,
  Load@HH 0x4014d0, SetVolume@H 0x401560, SetVolume@HH 0x4015b0, StandBy 0x4015f0,
  StandTo 0x401660, Arise 0x401680, Die 0x401860; data path 0x447fc0, TacSound
  0x447fe0, Sound 0x447ff0.
- Module identity digest (both builds):
  `9aa6b3d52e8cec32465415fb80e2724327d8ac61dd9106ece7d2ba714ad7269f`.

## Two-build comparison

Builds were run as `build.sh sp-a` then `build.sh sp-b` separated by 7 seconds (19:35:43
and 19:35:50 UTC, 2026-12-28), each into a clean output directory with the flags above.

| file | a size | a SHA-256 | b size | b SHA-256 | a/b difference |
|------|--------|-----------|--------|-----------|----------------|
| `SoundPlayer.obj` | 9053 | `2adec27f803ae88bd8d603d660d4056acff194c8108d899909c2110bf1d61bc1` | 9053 | `948543c73086ee97d87ffc5d780cab78f6befc241c40e08ec9a16e195dff989c` | offset 4 only (COFF timestamp) |
| `host.obj` | 2986 | `3343c096f6c14b2f1bf582622fad26cf1190e0a8872bcec1a9db748c1cc3f31c` | 2986 | `236019a5a96575111cca7b21cb12d8a2b4ad5869ecfe8cf8e21f4d1bd3004fdf` | offset 4 only (COFF timestamp) |
| `host.exe` | 336896 | `a8e900cd520d3b29b8842c61c53d5784dac97035e07a7ecf5e6a614e9e6d48f1` | 336896 | `ca072b26e11f84eab3916d646111286c70c712b3820d351937f9bbcf13c9c92b` | offset 184 only (PE timestamp) |
| `host.map` | 296084 | `d39930c5587a9ff74ee9b690feae708b8bf987bcd4c99f1d204d7a623db04960` | 296084 | `c1fd33da05216f690a0d08ffbb752c7fde940e6e85c2e8ae14dbefd0286e6574` | timestamp characters only (offsets 30, 50, 51) |
| `cl.log` | 467 | `e8f79050b588e2d0ab2dea50fd953299bd5119844586aa181fa866592b5fe87b` | 467 | same | identical |
| `cl3.log` | 10 | `a29b6abf7b175861abf2f8794b2f14a4b6be78cc94b7721f487517dcaa6f9f69` | 10 | same | identical |
| `link.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 | same | identical (empty) |

`host.ilk` is the incremental linker's private database and differs between builds
(offset/length bookkeeping); it is not a candidate or evidence input.

## Input audit

3 source files, 294 lines, 0 binary inputs:
- placeholder markers: 1 line (`host.cpp` line 1 comment `placeholders, not compared`)
- empty bodies: 3 (2 inline `GBytes` constructors in `decls.h`, `RsrcFile::Close` stand-in
  in `host.cpp`)
- constant-return bodies: 0; byte arrays: 0; number arrays: 0; hex string literals: 0;
  inline assembly: 0
- string literals: 9, of which 3 are in the reference: the original source path
  `D:\Epsilon\SoundPlayer.cpp` (used by `Break`), and the two resource names
  `Sound.rsrc` and `TacSound.rsrc` (target data rows); the other 6 are host
  `#pragma comment(lib, ...)` library names
- reference byte/sequence occurrences: 0

No reference code bytes or copied sequences are embedded; the three reference strings
are the unit's own target data rows and source path literal.

## Exact ledger expectation

Expected coverage rows (all in this unit's scope; no missing rows; no remaining mismatch;
first differing offset is `None` for every object member outside relocation masks):

```
function 0x004b5040 13  _$E117
function 0x004b5060 13  _$E120
function 0x004b5080 23  _$E123
function 0x004b50b0 23  _$E126
function 0x004b50e0 30  _$E129
function 0x004b5110 21  _$E132
function 0x004b5140 21  _$E135
function 0x004b5170 30  _$E138
function 0x004b51a0 191 ?CreateBasicBuffer@CSoundPlayer@@IAEHAAPAUIDirectSoundBuffer@@@Z
function 0x004b5290 54  ?Play@CSoundPlayer@@QAEHH@Z
function 0x004b52e0 97  ?Load@CSoundPlayer@@QAEHHH@Z
function 0x004b5370 299 ?Load@CSoundPlayer@@QAE_NPAULoaf@@H@Z
function 0x004b54f0 61  ?SetVolume@CSoundPlayer@@QAEHH@Z
function 0x004b5540 38  ?SetVolume@CSoundPlayer@@QAEHHH@Z
function 0x004b5580 75  ?StandBy@CSoundPlayer@@QAEXXZ
function 0x004b55f0 5   ?StandTo@CSoundPlayer@@QAEXXZ
function 0x004b5610 384 ?Arise@CSoundPlayer@@QAEHXZ
function 0x004b57f0 75  ?Die@CSoundPlayer@@QAEXXZ
data     0x00747be0 27  ??_C@_0BL@POKK@D?3?2Epsilon?2SoundPlayer?4cpp?$AA@
data     0x00747c00 13  ??_C@_0O@PLPO@TacSound?4rsrc?$AA@
data     0x00747c10 11  ??_C@_0L@JEGN@Sound?4rsrc?$AA@
```

Code totals: 18 rows, 1,453 body bytes (1,221 compared + 232 relocation bytes), 58
relocation sites; data totals: 3 rows, 51 bytes raw exact. Coverage expectation:
18/18 code functions exact outside relocations, 3/3 data rows exact, no uncovered
bytes within the unit's 21 member rows (the 8 initializers are included as members;
BSS globals and `gLoadQuiet` have no file bytes).

## Unresolved mismatches

None outside expected relocation sites. Residuals recorded honestly:
- 14 linked code rows (8 initializers + Load@HH, Load@Loaf, StandBy, StandTo, Arise,
  Die) are not raw-equal in the host image because they contain call/global relocations
  whose host addresses differ from the pinned image; all 18 are exact outside relocations
  in the object report.
- 1 host layout gap difference after `Play` (target 16 B vs host 400 B) from defining
  `Load(Loaf*,int)` before `Load(int,int)` to obtain the target's exact operand-load
  order; the member bytes themselves are exact.
- `host.ilk` differs between the two builds as linker state; not used as evidence.
