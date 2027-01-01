# WAssetMgr.obj module result (private)

**Status: complete except one documented binary-patch/residual function.** All 26 of the
other code rows (24 public functions minus `ShowMeTheMoney` = 23 public, plus the three
MFC COMDAT stubs) match the pinned image outside relocation sites in the object
(2,188/2,188 unmasked bytes equal; 1,036 relocation bytes on the 27 code rows); all 22
file-backed data rows are accounted for and their 228 unmasked bytes are equal
(4 relocation-marker bytes on the `kClientSaveSpec` pointer, 0 unmasked bytes for that
one all-pointer row); the two timer arrays are BSS and are defined in the candidate
object but are not file-backed rows. `ShowMeTheMoney` (`0x679920`, 669 B) remains an
unresolved residual: the candidate compiles to 685 B, with an inline 22-byte success
epilogue where the target has a 5-byte jump to its shared return-1 epilogue (a 16-byte
layout shift), and the target has two binary-patched branch opcodes (offset `0x37` and
`0x239`) that normal source cannot emit. Details are in the residual section below. The
two clean builds agree apart from COFF/PE/map timestamps.

## File inventory

- `.local/m5/modules/wassetmgr/src/decls.h` — private declarations for the unit
  (`CStr255`, `CString`-based save/load stream and document stand-ins, `TMainView`,
  `TAppProfile`, `TAssetMgr`, `TVersionData`, movie/view/audio manager shapes, the
  `extern` data declarations, and `GetDriveInfo`/`IsCDRomDrive`/host entry points)
- `.local/m5/modules/wassetmgr/src/WAssetMgr.cpp` — candidate definitions in target
  code order, the inline string helpers used by `ShowMeTheMoney`, the module globals
  (`kClientSaveSpec`, `gCdDrive`, `theTimerIDs[10]`, `theTimerProcs[10]`), all 24 public
  `TAssetMgr` methods and the two drive helpers
- `.local/m5/modules/wassetmgr/src/host.cpp` — host link definitions and a `main`
  exercising the unit; no candidate code
- `.local/m5/modules/wassetmgr/compile.sh`, `build.sh` — isolated `D:\wam\` staging
  (`/mnt/c/Temp/openimp2/src-d/wam/`), `D:\wam\tmp` temp, tags `wam-a` / `wam-b`,
  flags `/nologo /W3 /GX /MT /c` plus `/O2 /Ob2`, and the standard
  `nafxcw.lib winmm.lib user32.lib` link line
- `.local/m5/modules/wassetmgr/members.py`, `members.json` — 49 rows: 27 code rows
  (24 public + 3 COMDAT) and 22 file-backed data rows (plus the BSS timer note below)
- `.local/m5/modules/wassetmgr/build-a/`, `build-b/` — copied build output directories
  (`WAssetMgr.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs)

Evidence (`.local/evidence/modules/`):
- `wam-a.json`, `wam-a-public.json`, `wam-b.json`, `wam-b-public.json`
- `reports-wam-a/` (49 linked reports), `reports-wam-b/` (49 linked reports)
- `input_audit_wam_private.json`, `input_audit_wam_public.json`

## Placement and reconstructed source shapes

- The true target placement for `WAssetMgr.obj` is the public code region
  `0x6793f0..0x67a704` (24 public functions, 4,884 bytes), not the bogus `units.py`
  shift `0x117c0` region around `0x67b480`: map order, target map sizes and the
  byte-matched function boundaries confirm the 24 starts from `OpenRsrcFile(PBDK)` at
  `0x6793f0` through `GetAppVersion` at `0x67a630` (212 B, ends `0x67a704`).
- The map's `i WAssetMgr.obj` COMDAT rows are at `0x658730`
  `??1CException@@UAE@XZ` (7 B), `0x658750`
  `??_GCFileException@@UAEPAXI@Z` / `??_ECFileException@@UAEPAXI@Z` alias (30 B), and
  `0x658780` `??1CFileException@@UAE@XZ` (68 B); the map order and sizes confirm those
  three target entries. No compiler static initializers/destructor wrappers belong to
  this unit. The object also emits the usual MFC-header CObject/CException COMDAT
  stubs (`AssertValid`, `Dump`, `Serialize`, `??3CObject`, `??_GCObject`,
  `??1CStr255`, `??1CWaitCursor`, exception vtables); they are not map symbols of this
  unit and are not member rows.
- Reconstructed shapes: `OpenRsrcFile(PBDK)` builds `path = CStr255(GetDataPath())`,
  appends the reversed extension bytes and `"/"`, then
  `result = CStr255(path + CStr255(name))`; `OpenRsrcFile(PBD)` forwards to
  `OpenResourceArchive(name)`; `OpenDataFile` allocates `new CFile` and reports failure
  through `Break` only when `gBreakQuiet` is clear; the CFile wrappers and `GetFileSize`
  are thin method calls. `GetDriveInfo` uses one reused dummy local for the two
  `GetVolumeInformationA` out-parameters and the `int` result, `SetErrorMode(1)`/
  restore and `GetBuffer(30)`/`ReleaseBuffer()`; `IsCDRomDrive` builds `"A:/"` and
  compares `GetDriveTypeA == 3`. `ShowMeTheMoney` uses the `"0160"` expected volume
  name, caches `gCdDrive`, checks the cached drive with `IsCDRomDrive`/`GetDriveInfo`,
  then scans drives 2..25 with the materialized `GetDriveTypeA == 5` helper and jumps to
  its shared success return. `OpenMovie` builds `"Movies/" + name + ".avi"`,
  `full = gAppProfile->GetCDRoot() + path`, caches `gViewMgr`, opens `path` then `full`
  with fallback `SetMovieStatus(0)`, and on success stops music, sets status 2 and calls
  `PlayTheMovie`. `GetScenarioFileName` formats the number with `"%d"`, appends
  `"Scenario/s"` and selects `.inf`/`.map`/`.scn`; `GetHighScoresFileName` uses
  `CStr255(CString(GetDataPath()) + "scores.dat")`. `SaveTheGame`/`LoadTheGame` use the
  inlined `TMainView::GetDocument` + `TSaveDocument`/`TSaveStream` virtual slots
  `0x84/0x5c`; preference methods forward to `gAppProfile`. The stray-save scan and
  deletion use `_findfirst`/`_findclose` and `CFile::Remove` with a count loop.
  `AssetMgrTimerProc`/`CreateTimer` use the timer arrays at the target tables, and
  `GetAppVersion` selects the resource version record and formats the `(v.%d.%d...)`
  strings through `TVersionData` fields at `+0x38/+0x3c`.
- Data shifts/layout: the WAssetMgr file-backed cluster is
  `0x7535bc..0x75369b` (224 bytes): `kClientSaveSpec` pointer at `0x7535bc` (points to
  `cli_*.imp` at `0x7535c8`), static `gCdDrive = -1` at `0x7535c0`, a 4-byte zero
  alignment word at `0x7535c4` (reproduced at `kClientSaveSpec + 8` in the linked
  build), `cli_*.imp` at `0x7535c8`, `D:\Epsilon\WAssetMgr.cpp` at `0x7535d4`
  (32 B), `":\\"` at `0x7535f4`, `"A:/"` at `0x7535f8`, `"0160"` at `0x7535fc`, `.avi`,
  `Movies/`, `.inf`, `.map`, `.scn`, `Scenario/s`, `scores.dat`, `__saved`, `__loaded`
  and the three version formats through `0x75369b`. Two literals are string-pool
  COMDAT symbols shared with other objects in the target link: `"/"` is
  `??_C@_01FDLN@?1?$AA@` at image `0x74aa80` (UControlGroup.obj's copy) and `"%d"` is
  `??_C@_02MECO@?$CFd?$AA@` at `0x747610` (Epsilon.obj's copy); the candidate object
  defines both names and the host link places them at `0x448fb8`/`0x449028`, with the
  same bytes/sizes. Target strings differ from the old map in several places
  (`cli_*.imp` not `save/cli_*.imp`, `scores.dat` not `Data/scores.dat`, no `TABLE` or
  `save/` string, extra `0160`, and the `(v. %d.%d...)` spacing as shown).
- BSS: the timer arrays are non-file-backed BSS in the target at `0x766968`
  (`theTimerIDs`, 40 B) and `0x7669c8` (`theTimerProcs`, 40 B), referenced by
  `AssetMgrTimerProc`/`CreateTimer` at those immediate addresses; the candidate object
  defines `?theTimerIDs@@3PAIA` and `?theTimerProcs@@3PAP6ADXZA` with the correct names
  and 40-byte sizes. Following the established BSS policy, they are not byte rows in
  `members.json` because the target image has no raw bytes there.

## Member table (49 rows: 27 code + 22 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `??1CException@@UAE@XZ` | 0x00658730 | 7 | code | 1 | 0x00401620 | exact outside relocations; linked raw differs |
| 2 | `??_GCFileException@@UAEPAXI@Z` | 0x00658750 | 30 | code | 2 | 0x00401640 | exact outside relocations; linked raw differs |
| 3 | `??1CFileException@@UAE@XZ` | 0x00658780 | 68 | code | 7 | 0x00401670 | exact outside relocations; linked raw differs |
| 4 | `?OpenRsrcFile@TAssetMgr@@QAEFPBDK@Z` | 0x006793f0 | 355 | code | 25 | 0x00401200 | exact outside relocations; linked raw differs |
| 5 | `?OpenRsrcFile@TAssetMgr@@QAEFPBD@Z` | 0x006795c0 | 16 | code | 1 | 0x004013f0 | exact outside relocations; linked raw differs |
| 6 | `?OpenDataFile@TAssetMgr@@QAEHVCStr255@@@Z` | 0x006795e0 | 259 | code | 17 | 0x00401410 | exact outside relocations; linked raw differs |
| 7 | `?CloseDataFile@TAssetMgr@@QAEXH@Z` | 0x00679740 | 18 | code | 0 | 0x004016e0 | exact (raw and linked) |
| 8 | `?ReadFromDataFile@TAssetMgr@@QAEHHPAXPAJ@Z` | 0x00679770 | 30 | code | 0 | 0x00401710 | exact (raw and linked) |
| 9 | `?SeekInDataFile@TAssetMgr@@QAEXHJ@Z` | 0x006797a0 | 19 | code | 0 | 0x00401740 | exact (raw and linked) |
| 10 | `?GetFileSize@TAssetMgr@@QAEJH@Z` | 0x006797d0 | 12 | code | 0 | 0x00401770 | exact (raw and linked) |
| 11 | `?GetDriveInfo@@YADFAAVCString@@AAK@Z` | 0x006797f0 | 178 | code | 12 | 0x00401790 | exact outside relocations; linked raw differs |
| 12 | `?IsCDRomDrive@@YADF@Z` | 0x006798e0 | 44 | code | 2 | 0x00401880 | exact outside relocations; linked raw differs |
| 13 | `?ShowMeTheMoney@TAssetMgr@@QAEDXZ` | 0x00679920 | 669 | code | 42 | 0x004018c0 | **residual**: object 226/501 unmasked bytes equal; not exact (see residual section) |
| 14 | `?OpenMovie@TAssetMgr@@UAEXABVCStr255@@PAVTMovieView@@F@Z` | 0x00679c70 | 260 | code | 23 | 0x00401c20 | exact outside relocations; linked raw differs |
| 15 | `?GetScenarioFileName@TAssetMgr@@QAEXHHAAVCStr255@@@Z` | 0x00679dd0 | 225 | code | 18 | 0x00401d80 | exact outside relocations; linked raw differs |
| 16 | `?GetHighScoresFileName@TAssetMgr@@QAEXAAVCStr255@@@Z` | 0x00679f00 | 159 | code | 13 | 0x00401eb0 | exact outside relocations; linked raw differs |
| 17 | `?SaveTheGame@TAssetMgr@@QAEDABVCStr255@@@Z` | 0x00679fd0 | 200 | code | 14 | 0x00401f80 | exact outside relocations; linked raw differs |
| 18 | `?LoadTheGame@TAssetMgr@@QAEDABVCStr255@@@Z` | 0x0067a0e0 | 49 | code | 2 | 0x004020b0 | exact outside relocations; linked raw differs |
| 19 | `?GetPreferenceString@TAssetMgr@@QAEXAAVCStr255@@PBD1@Z` | 0x0067a130 | 132 | code | 10 | 0x00402100 | exact outside relocations; linked raw differs |
| 20 | `?SetPreferenceString@TAssetMgr@@QAEXABVCStr255@@PBD@Z` | 0x0067a1f0 | 26 | code | 2 | 0x004021c0 | exact outside relocations; linked raw differs |
| 21 | `?GetPreferenceInt@TAssetMgr@@QAEXAAHPBDH@Z` | 0x0067a220 | 30 | code | 2 | 0x004021f0 | exact outside relocations; linked raw differs |
| 22 | `?SetPreferenceInt@TAssetMgr@@QAEXHPBD@Z` | 0x0067a250 | 24 | code | 2 | 0x00402220 | exact outside relocations; linked raw differs |
| 23 | `?AreThereStrayClientSaves@TAssetMgr@@QAEDXZ` | 0x0067a280 | 152 | code | 11 | 0x00402250 | exact outside relocations; linked raw differs |
| 24 | `?DeleteStrayClientSaves@TAssetMgr@@QAEHXZ` | 0x0067a350 | 335 | code | 24 | 0x00402320 | exact outside relocations; linked raw differs |
| 25 | `?AssetMgrTimerProc@@YGXPAUHWND__@@IIK@Z` | 0x0067a500 | 137 | code | 10 | 0x004024d0 | exact outside relocations; linked raw differs |
| 26 | `?CreateTimer@TAssetMgr@@QAEXP6ADXZHH@Z` | 0x0067a5c0 | 79 | code | 6 | 0x00402590 | exact outside relocations; linked raw differs |
| 27 | `?GetAppVersion@TAssetMgr@@QAE?AVCStr255@@XZ` | 0x0067a630 | 212 | code | 13 | 0x00402600 | exact outside relocations; linked raw differs |
| 28 | `??_C@_02MECO@?$CFd?$AA@` | 0x00747610 | 4 | data | — | 0x00449028 | exact outside relocation masks |
| 29 | `??_C@_01FDLN@?1?$AA@` | 0x0074aa80 | 4 | data | — | 0x00448fb8 | exact outside relocation masks |
| 30 | `?kClientSaveSpec@@3PBDB` | 0x007535bc | 4 | data | — | 0x00448fa0 | accounted; pointer wholly masked (4/4 relocation bytes; 0 unmasked) |
| 31 | `static gCdDrive (-1)` | 0x007535c0 | 4 | data | — | 0x00448fa4 | exact outside relocation masks |
| 32 | `zero alignment word after gCdDrive` | 0x007535c4 | 4 | data | — | 0x00448fa8 | exact outside relocation masks |
| 33 | `??_C@_09GPDK@cli_?$CK?4imp?$AA@` | 0x007535c8 | 12 | data | — | 0x00448fac | exact outside relocation masks |
| 34 | `??_C@_0BJ@JMOM@D?3?2Epsilon?2WAssetMgr?4cpp?$AA@` | 0x007535d4 | 32 | data | — | 0x00448fbc | exact outside relocation masks |
| 35 | `??_C@_02NFKO@?3?2?$AA@` | 0x007535f4 | 4 | data | — | 0x00448fdc | exact outside relocation masks |
| 36 | `??_C@_03KDPL@A?3?1?$AA@` | 0x007535f8 | 4 | data | — | 0x00448fe0 | exact outside relocation masks |
| 37 | `??_C@_04PNFO@0160?$AA@` | 0x007535fc | 8 | data | — | 0x00448fe4 | exact outside relocation masks |
| 38 | `??_C@_04KBPJ@?4avi?$AA@` | 0x00753604 | 8 | data | — | 0x00448fec | exact outside relocation masks |
| 39 | `??_C@_07ECDE@Movies?1?$AA@` | 0x0075360c | 12 | data | — | 0x00448ff4 | exact outside relocation masks |
| 40 | `??_C@_04OPOM@?4inf?$AA@` | 0x00753618 | 8 | data | — | 0x00449000 | exact outside relocation masks |
| 41 | `??_C@_04CFLF@?4map?$AA@` | 0x00753620 | 8 | data | — | 0x00449008 | exact outside relocation masks |
| 42 | `??_C@_04FHPC@?4scn?$AA@` | 0x00753628 | 8 | data | — | 0x00449010 | exact outside relocation masks |
| 43 | `??_C@_0L@DNJB@Scenario?1s?$AA@` | 0x00753630 | 16 | data | — | 0x00449018 | exact outside relocation masks |
| 44 | `??_C@_0L@DAKL@scores?4dat?$AA@` | 0x00753640 | 16 | data | — | 0x0044902c | exact outside relocation masks |
| 45 | `??_C@_07NGKF@__saved?$AA@` | 0x00753650 | 12 | data | — | 0x0044903c | exact outside relocation masks |
| 46 | `??_C@_08LABP@__loaded?$AA@` | 0x0075365c | 12 | data | — | 0x00449048 | exact outside relocation masks |
| 47 | `??_C@_0L@KGOI@?$CIv?4?5?$CFd?4?$CFd?$CJ?$AA@` | 0x00753668 | 16 | data | — | 0x00449054 | exact outside relocation masks |
| 48 | `??_C@_0O@MIKG@?$CIv?4?5?$CFd?4?$CFd?4?$CFd?$CJ?$AA@` | 0x00753678 | 16 | data | — | 0x00449064 | exact outside relocation masks |
| 49 | `??_C@_0BB@ILCJ@?$CIv?4?5?$CFd?4?$CFd?4?$CFd?4?$CFd?$CJ?$AA@` | 0x00753688 | 20 | data | — | 0x00449074 | exact outside relocation masks |


## Residual: ShowMeTheMoney (target 0x679920, 669 B; candidate 685 B)

- The target has two binary-patched branch sites relative to the function start:
  offset `0x37` is `e9 4c 02 00 00 90` (an unconditional 5-byte jump plus `nop`) where
  normal source/compiler output is `0f 85 4b 02 00 00` (`jne` to the shared return-1
  epilogue), and offset `0x239` is `eb 35` (`jmp`) where normal output is `75 35`
  (`jne`). Both patches are consistent with an anti-CD-check patch making
  `ShowMeTheMoney` always succeed; they cannot be emitted by legitimate C++ source
  without inline assembly or byte editing (both forbidden).
- Independently of those two patched bytes, the candidate's compiler output has a
  legitimate 22-byte inline success epilogue at offset `0x13f` (after the first
  `GetDriveInfo`/`Same` success path), where the target has a 5-byte
  `jmp 0x288` to the shared return-1 epilogue. Consequently the candidate is 16 bytes
  longer; after shifting subsequent candidate code by 16 bytes, all non-relocation
  bytes agree with the target except the two patched branch sites. Source variants
  tried for the epilogue (`goto`/direct `return 1`/`break`/`do-while`/result
  variable/helper linkage/pragmas/alternate installed VC5 bin directories) all
  produced the same inline epilogue. The current candidate keeps the closest source
  shape (all bytes elsewhere match; branch displacements and the 16-byte epilogue
  follow from this residual). `ShowMeTheMoney` object comparison is therefore
  226/501 unmasked bytes equal and `exact_outside_masks: false`; it accounts for the
  275 difference between the module's 2,414/2,689 unmasked code bytes. No forbidden
  byte arrays, `_emit`, inline assembly, or copied target bytes are present.

## Round: `?ShowMeTheMoney@TAssetMgr@@QAEDXZ` re-measured (frame inventory + stream comparison)

### Integrity and evidence checks (first actions)
- **Drift check**: `hunt_drift.py .local/m5/modules/wassetmgr WAssetMgr.obj` → **OK** (the source on disk compiles to the canonical `build-a/WAssetMgr.obj` byte-for-byte, ignoring the 4-byte COFF timestamp) — no repair needed.
- **Stale-evidence check**: a fresh `tools/module_evidence.py` run against the module's current `members.json` + `build-a` reproduces the stored summary **exactly** (object 2689 compared / 2414 equal / 27 compared / 26 exact / 0 missing; data 228/228 equal / 22 objects / 21 exact) ⇒ the stored `wam-*` evidence is **consistent**, not stale.
- Header sweep: no stray inline declarations from a crashed experiment.

### Frame / local inventory (target `0x679920`, 669 B)
| item | target value | where |
|---|---|---|
| SEH prologue | `mov eax,fs:0; push -1; push handler; push eax; mov fs:0,esp` | 0x679920-0x679939 |
| frame | **`sub esp,0x18`** (24 B) + four register saves (`push ebx/ebp/esi/edi`) ⇒ 0x24 total, released by `add esp,0x24` | 0x67993a-0x679940 / 0x679b8c |
| local slot A | the **CStr255** at `[esp+0x10]` (`lea ecx,[esp+0x10]; call 0x6a753d` = its destructor) | 0x679a7c, 0x679b9b |
| local slot B | the **word counter** at `[esp+0x14]` (`mov DWORD PTR [esp+0x14],0x2`, `movsx ecx,WORD PTR [esp+0x14]`) | 0x679b5d, 0x679b90 |
| local slot C | the **buffer** at `[esp+0x18]` (`lea edx,[esp+0x18]; mov DWORD PTR [esp+0x18],ecx`) | 0x679b61, 0x679b95 |
| local slot D | the **byte** at `[esp+0x1c]` (`lea ecx,[esp+0x1c]`, `mov BYTE PTR [esp+0x20],bl`) | 0x679b6e, 0x679b85 |
| EH scope slot | `[esp+0x30]` (`mov DWORD PTR [esp+0x30],edi` before each destructor) | 0x679a7b, 0x679b9f |
| compare widths | 32-bit `cmp eax,0xffffffff`; **16-bit** `cmp ax,0x1a` (the drive-number loop); `cmp DWORD PTR [esp+0x14]` | 0x679a4e, 0x679b6d |
| boolean materialisation | `neg eax; sbb eax,eax; neg eax` (0/−1 → 0/1) and `neg eax; sbb eax,eax; inc eax` (0/1) | 0x67994f, 0x679b52 |
| epilogues | the **failure** epilogue (`pop×4; add esp,0x24; ret`) and the **shared success** epilogue at 0x679ba8 (`pop×3; mov al,1; mov fs:0,ecx; …`) | 0x679b88, 0x679ba8 |

### Instruction-stream comparison (`hunt_streams.py`)
| build | target | candidate | first real divergence | fixed distance? |
|---|---|---|---|---|
| shipped | **204** instructions (669 B) | **204** instructions (669 B) | target #19..24 vs candidate #19..23 (**−1**): the target's patched `jmp 0x679ba8` + `nop` (6 B) against the candidate's `jne 0x679bb8` (6 B) | **no** — a later block shows target #98..99 vs candidate #97..106 (**+8**), the same 16-byte shift appearing with the opposite sign |
**Two findings.** (1) The target's first success path jumps **forward to the shared success epilogue** (a 5-byte `jmp` at 0x679b3f) where the candidate **inlines the 22-byte success epilogue** (`mov al,0x1; mov fs:0,ecx; pop×4; add esp,0x24; ret`) — that inline block is the **16-byte shift** ✓, and it is why every later branch displacement differs ✓. (2) The two **patched** sites remain unreachable from source ✓: at 0x37 the image holds `e9 4c 02 00 00 90` (a 5-byte `jmp` plus a filler `nop`) where the original code emitted `0f 85 4b 02 00 00` ✓, and at 0x239 it holds `eb 35` where the original emitted `75 35` ✓ — the patcher's anti-CD-check edits ✓, same lengths ✓ but not producible by legitimate C++ ✓.

### Per-function deltas
No member was touched this round (the source is unchanged, so the canonical a/b and the stored evidence stand ✓). The module remains **26/27 exact** (object 2689 compared / 2414 equal; data 228/228) ✓ with `ShowMeTheMoney` the single residual ✓.

### Walls confirmed
- The `ShowMeTheMoney` residual is **partly structural** (the 16-byte inline success epilogue vs the target's 5-byte jump to a shared epilogue — the shape the earlier round's variants did not reach ✓) and **partly unreachable** (the two hand-patched branch bytes ✓). Even a perfect layout would leave the two patched bytes ✓, so the member cannot become exact ✓ — but the layout is worth one more attempt, because it moves ~200 of the member's 501 compared bytes ✓.

## Two-build comparison

- Builds were run with `/O2 /Ob2` under the required `/mnt/c/Temp/openimp2/src-d/wam/`
  staging and `D:\wam\tmp` temp directories, separated by 4 seconds.
- `build-a/WAssetMgr.obj`: 27,045 bytes, SHA-256
  `5d66a50337eaa73e3c70a438494e386d21336cc6c5aff101db0b432d3abb3994`
- `build-b/WAssetMgr.obj`: 27,045 bytes, SHA-256
  `2ce84014a79c05eb0bc7bb544324be08e8794c5e928ca7cc30b627f614111ec6`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.obj`: 8,776 bytes, SHA-256
  `1b4e453bb3c2350a27bc489b6469fda50383e8ea370a6bc800517a77e39dedf7`
- `build-b/host.obj`: 8,776 bytes, SHA-256
  `ce2cff04ef9ef912b3b89bfe1d3b3e557bf2ec756a35ecdb2fb7aa5e5378a027`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 342,528 bytes, SHA-256
  `d060932a3d3309fd7a561ad670a236d03eb7f2f290ab2fcba98b5d3e263ba616`
- `build-b/host.exe`: 342,528 bytes, SHA-256
  `088466a3170d10db752d0a5c152e3b0692dde43ac9289b4c8394cd79caaf93a2`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.map`: 299,508 bytes, SHA-256
  `0f3cdc59e48b7abe53fdbc812ef5dcd869fa499e17b75730937b07d91c08fd78`
- `build-b/host.map`: 299,508 bytes, SHA-256
  `cc38567a901e0c8b2000667eb4329890b64a744e1ecb1eba6e35fc229b7d010a`
  (differs only in map timestamp text bytes 29, 30 and 51)

## Input audit

`input_audit_wam_public.json`: 3 source files, 516 lines, 0 binary inputs, 0 byte
arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences
found in the reference; 1 placeholder marker line (the `host.cpp` header comment
"not compared"), 6 empty bodies (the five short `CStr255` inline bodies in `decls.h`
and one host empty method), 1 constant-returning body (a generated host stub), and
8 string literals, all 8 present in the reference (`D:\Epsilon\WAssetMgr.cpp`,
`cli_*.imp`, `Scenario/s`, `scores.dat`, `__loaded`, and the three `(v. %d...)` format strings). No reference bytes, byte arrays, hex escapes, or inline assembly are
embedded in the candidate sources.

## Ledger expectation

No ledger was edited here (private track). The exact member rows expected from this
module are the 26 code rows that pass object `exact_outside_relocations` plus the 22
accounted file-backed data rows (all 22 equal outside relocation masks; the single
4-byte `kClientSaveSpec` pointer has zero unmasked bytes and is wholly relocation-masked,
like all-pointer vtable rows in earlier modules). `ShowMeTheMoney` (`0x00679920`, 669
bytes) is intentionally absent from the exact list because it has the unresolved
binary-patch/epilogue residual documented above; if an approximate/partial ledger entry
policy is used, it would be the only extra code row from this module.

```
function 0x00658730 7    ??1CException@@UAE@XZ
function 0x00658750 30   ??_GCFileException@@UAEPAXI@Z
function 0x00658780 68   ??1CFileException@@UAE@XZ
function 0x006793f0 355  ?OpenRsrcFile@TAssetMgr@@QAEFPBDK@Z
function 0x006795c0 16   ?OpenRsrcFile@TAssetMgr@@QAEFPBD@Z
function 0x006795e0 259  ?OpenDataFile@TAssetMgr@@QAEHVCStr255@@@Z
function 0x00679740 18   ?CloseDataFile@TAssetMgr@@QAEXH@Z
function 0x00679770 30   ?ReadFromDataFile@TAssetMgr@@QAEHHPAXPAJ@Z
function 0x006797a0 19   ?SeekInDataFile@TAssetMgr@@QAEXHJ@Z
function 0x006797d0 12   ?GetFileSize@TAssetMgr@@QAEJH@Z
function 0x006797f0 178  ?GetDriveInfo@@YADFAAVCString@@AAK@Z
function 0x006798e0 44   ?IsCDRomDrive@@YADF@Z
function 0x00679c70 260  ?OpenMovie@TAssetMgr@@UAEXABVCStr255@@PAVTMovieView@@F@Z
function 0x00679dd0 225  ?GetScenarioFileName@TAssetMgr@@QAEXHHAAVCStr255@@@Z
function 0x00679f00 159  ?GetHighScoresFileName@TAssetMgr@@QAEXAAVCStr255@@@Z
function 0x00679fd0 200  ?SaveTheGame@TAssetMgr@@QAEDABVCStr255@@@Z
function 0x0067a0e0 49   ?LoadTheGame@TAssetMgr@@QAEDABVCStr255@@@Z
function 0x0067a130 132  ?GetPreferenceString@TAssetMgr@@QAEXAAVCStr255@@PBD1@Z
function 0x0067a1f0 26   ?SetPreferenceString@TAssetMgr@@QAEXABVCStr255@@PBD@Z
function 0x0067a220 30   ?GetPreferenceInt@TAssetMgr@@QAEXAAHPBDH@Z
function 0x0067a250 24   ?SetPreferenceInt@TAssetMgr@@QAEXHPBD@Z
function 0x0067a280 152  ?AreThereStrayClientSaves@TAssetMgr@@QAEDXZ
function 0x0067a350 335  ?DeleteStrayClientSaves@TAssetMgr@@QAEHXZ
function 0x0067a500 137  ?AssetMgrTimerProc@@YGXPAUHWND__@@IIK@Z
function 0x0067a5c0 79   ?CreateTimer@TAssetMgr@@QAEXP6ADXZHH@Z
function 0x0067a630 212  ?GetAppVersion@TAssetMgr@@QAE?AVCStr255@@XZ
data     0x00747610 4    ??_C@_02MECO@?$CFd?$AA@
data     0x0074aa80 4    ??_C@_01FDLN@?1?$AA@
data     0x007535bc 4    ?kClientSaveSpec@@3PBDB
data     0x007535c0 4    static gCdDrive (-1)
data     0x007535c4 4    zero alignment word after gCdDrive
data     0x007535c8 12   ??_C@_09GPDK@cli_?$CK?4imp?$AA@
data     0x007535d4 32   ??_C@_0BJ@JMOM@D?3?2Epsilon?2WAssetMgr?4cpp?$AA@
data     0x007535f4 4    ??_C@_02NFKO@?3?2?$AA@
data     0x007535f8 4    ??_C@_03KDPL@A?3?1?$AA@
data     0x007535fc 8    ??_C@_04PNFO@0160?$AA@
data     0x00753604 8    ??_C@_04KBPJ@?4avi?$AA@
data     0x0075360c 12   ??_C@_07ECDE@Movies?1?$AA@
data     0x00753618 8    ??_C@_04OPOM@?4inf?$AA@
data     0x00753620 8    ??_C@_04CFLF@?4map?$AA@
data     0x00753628 8    ??_C@_04FHPC@?4scn?$AA@
data     0x00753630 16   ??_C@_0L@DNJB@Scenario?1s?$AA@
data     0x00753640 16   ??_C@_0L@DAKL@scores?4dat?$AA@
data     0x00753650 12   ??_C@_07NGKF@__saved?$AA@
data     0x0075365c 12   ??_C@_08LABP@__loaded?$AA@
data     0x00753668 16   ??_C@_0L@KGOI@?$CIv?4?5?$CFd?4?$CFd?$CJ?$AA@
data     0x00753678 16   ??_C@_0O@MIKG@?$CIv?4?5?$CFd?4?$CFd?4?$CFd?$CJ?$AA@
data     0x00753688 20   ??_C@_0BB@ILCJ@?$CIv?4?5?$CFd?4?$CFd?4?$CFd?4?$CFd?$CJ?$AA@

```

No member rows are missing; the only unresolved reconstruction mismatch is
`ShowMeTheMoney` as detailed above. The expected link-dependent raw differences remain
in the 23 non-raw-exact linked code functions (the four no-relocation code functions are
raw exact in both the object and linked image) and in the fully masked
`kClientSaveSpec` pointer row.
