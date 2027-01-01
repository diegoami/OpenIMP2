# WSoundPlayer.obj module result (private)

Complete: all 20 code members match the pinned image outside relocation sites, nothing is
missing, there are no on-disk data members, and the two clean builds agree apart from
timestamps.

## Files

Module tree (`.local/m5/modules/wsoundplayer/`):
- `src/decls.h` — private class/interface declarations for `CSoundPlayer`, `CCDPlayer`,
  `TSoundPlayer`, `TEventHandler`, `CStr255`, `CLoaf`, and the small wrapper types used to
  lay out the sound player's fields.
- `src/WSoundPlayer.cpp` — candidate definitions of both `CSoundPlayer` inline members and
  all 14 `TSoundPlayer` methods, plus the two dynamic globals.
- `src/host.cpp` — link stand-ins for the other units' functions and `main` calling the 14
  `TSoundPlayer` methods.
- `compile.sh`, `build.sh` — isolated scripts using `D:\wsp` staging, `D:\wsp\tmp` temp,
  tags `wsp-a` / `wsp-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2 /Oa`.
- `members.py`, `members.json` — 20-row member table for `tools/module_evidence.py`.
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`WSoundPlayer.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `wsoundplayer-a.json`, `wsoundplayer-a-public.json`,
  `wsoundplayer-b.json`, `wsoundplayer-b-public.json`
- `reports-wsoundplayer-a/` (20 linked reports), `reports-wsoundplayer-b/` (20)
- `input_audit_wsoundplayer_private.json`, `input_audit_wsoundplayer_public.json`

## Placement and boundaries

- `units.py WSoundPlayer.obj`: shift `0xf410`, support `16/16` public symbols; image
  `0x67f090..0x67f521` for the 19 listed entries after the first mapped symbol (bodies
  673 B). The module also owns the unnamed dynamic initializer at `0x67f060` (24 B) just
  before `??0CSoundPlayer`, for 20 functions and 697 B of target bodies total.
- The 16 code publics are 14 `TSoundPlayer` methods plus the 2 COMDAT symbols
  `??0CSoundPlayer@@QAE@XZ` and `??1CSoundPlayer@@QAE@XZ`. The January map lists the two
  under `i WSoundPlayer.obj`: they are this unit's inline definitions, not foreign
  COMDATs, and no other COMDAT belongs to this unit.
- Unnamed members: `0x67f060` dynamic initializer of `theDXSoundPlayer` (24 B),
  `0x67f0d0` its static-destructor wrapper (10 B), `0x67f170` dynamic initializer of
  `theCDPlayer` (24 B), `0x67f1a0` the CD player's static-destructor wrapper (10 B).
- Data publics from the map: `?theCDPlayer@@3VCCDPlayer@@A` map rva `0x756b24`, image
  `0x766e0c` (4 B), and `?theDXSoundPlayer@@3VCSoundPlayer@@A` map rva `0x756b28`, image
  `0x766e10` (0x64 B), data shift `+0x102e8`. Both lie in the loader-zeroed tail of
  `.data` (raw `.data` ends at image `0x759400`; virtual end `0x76a744`), i.e. BSS with no
  file bytes. Following them at image `0x766e74` is the file-scope static channel counter
  used by `PlaySound`. Under the established BSS policy neither data symbol is a data row.
- Neighbouring units: `WNetMgr.obj` precedes; this unit starts with the `0x67f060`
  initializer and ends at `0x67f521` (`Free` body end). Nothing foreign sits inside the
  span.

## Members (target entries and sizes)

All 20 rows are code. `from` offsets resolve in the test host build (and reproduce the
target order: initializer, ctor, wrapper, dtor, CD initializer/wrapper, methods). Named
rows resolve by map symbol.

| # | name | target entry | size | kind / locator |
|---|------|--------------|------|----------------|
| 1 | `_$E4` | `0067f060` | 24 | code; `from` `??0CSoundPlayer@@QAE@XZ` `-0x30` (`theDXSoundPlayer` init) |
| 2 | `??0CSoundPlayer@@QAE@XZ` | `0067f090` | 45 | code (COMDAT) |
| 3 | `_$E2` | `0067f0d0` | 10 | code; `from` `??0CSoundPlayer@@QAE@XZ` `+0x40` (`theDXSoundPlayer` wrapper) |
| 4 | `??1CSoundPlayer@@QAE@XZ` | `0067f0f0` | 87 | code (COMDAT) |
| 5 | `_$E9` | `0067f170` | 24 | code; `from` `??1CSoundPlayer@@QAE@XZ` `+0x80` (`theCDPlayer` init) |
| 6 | `_$E7` | `0067f1a0` | 10 | code; `from` `?ISoundPlayer@TSoundPlayer@@UAEXJ@Z` `-0x20` (`theCDPlayer` wrapper) |
| 7 | `?ISoundPlayer@TSoundPlayer@@UAEXJ@Z` | `0067f1c0` | 136 | code |
| 8 | `?IsQuiet@TSoundPlayer@@UAEDXZ` | `0067f280` | 3 | code |
| 9 | `?SoundEnable@TSoundPlayer@@UAEXXZ` | `0067f2a0` | 22 | code |
| 10 | `?PriorityOverride@TSoundPlayer@@UAEDFF@Z` | `0067f2d0` | 5 | code |
| 11 | `?SoundDisable@TSoundPlayer@@UAEXXZ` | `0067f2f0` | 14 | code |
| 12 | `?StopAllSounds@TSoundPlayer@@UAEXXZ` | `0067f310` | 28 | code |
| 13 | `?SetVolume@TSoundPlayer@@UAEXF@Z` | `0067f340` | 94 | code |
| 14 | `?SetSndChanSndHand@TSoundPlayer@@UAEXFPAPAD@Z` | `0067f3c0` | 3 | code |
| 15 | `?PlaySound@TSoundPlayer@@UAEHFFFD@Z` | `0067f3e0` | 89 | code |
| 16 | `?PlaySndAsynchChannel@TSoundPlayer@@UAEHFFF@Z` | `0067f460` | 30 | code |
| 17 | `?PlaySndSynchChannel@TSoundPlayer@@UAEHFFF@Z` | `0067f490` | 5 | code |
| 18 | `?PlaySndFileAsynchChannel@TSoundPlayer@@UAEHFFF@Z` | `0067f4b0` | 5 | code |
| 19 | `?PlayAiffFile@TSoundPlayer@@UAEHVCStr255@@FF@Z` | `0067f4d0` | 14 | code |
| 20 | `?Free@TSoundPlayer@@UAEXXZ` | `0067f4f0` | 49 | code |

Source notes: `CSoundPlayer` ctor/dtor reproduce as inline members (store order of the
constructor requires `/Oa` in addition to `/O2 /Ob2`); `StopAllSounds` steps byte offsets
4..0x18 through the buffer pointers; `PlaySound` uses an intermediate `loaded` result and a
static 6-slot channel counter (matching the target's `ecx/eax` allocation and `movsx`
widenings); `SetVolume` uses the inlined `exp` sequence with constant `0.092` and clamps
to `[-9999, 0]`; `Free` calls `theDXSoundPlayer.Die()`, `theCDPlayer.Stop()`,
`theCDPlayer.SetVolume(cdVolume_)` and `TEventHandler::Free()`.

## module_evidence (pad 16)

Both builds (`a` and `b`) report identical summaries:

- Functions: 20 (`object`).
  - object compared 20, missing 0, raw_exact 7, exact_outside_relocations 20,
    bytes_compared 489, bytes_equal 489, relocation_bytes 208.
  - raw-exact rows (7, 96 B): `??0CSoundPlayer@@QAE@XZ` 45,
    `?IsQuiet@TSoundPlayer@@UAEDXZ` 3, `?PriorityOverride@TSoundPlayer@@UAEDFF@Z` 5,
    `?SetSndChanSndHand@@UAEXFPAPAD@Z` 3, `?PlaySndAsynchChannel@@UAEHFFF@Z` 30,
    `?PlaySndSynchChannel@@UAEHFFF@Z` 5, `?PlaySndFileAsynchChannel@@UAEHFFF@Z` 5.
- Linked code: compared 20, missing 0, exact 7, exact_bytes 96, exact_with_padding 7,
  exact_with_padding_bytes 160. The other 13 linked rows match outside relocations in
  the object report and differ in the host image only through relocation/host-address
  bytes.
- Gaps: compared 5, exact 5, exact_bytes 80, layout_differences 2 (the host places the
  two short functions `PriorityOverride`/`SoundEnable` in the opposite relative order
  from the target's 16-byte alignment slots, so the gaps after `IsQuiet` and
  `PriorityOverride` are host layout differences).
- Data: `null` (no data rows; see BSS note above).
- Identity: module digest `7858aeeb70cb0a48fbbdf0787ed07993cf8a3e0d5357c331bd168259e3ef4598`
  (same for a and b); target SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`, size 4,024,320.

## Two-build agreement

Builds ran 5 seconds apart (18:09:48 and 18:09:53, 2026-12-28), each into a clean output
directory, using VC 5.0 SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2 /Oa` and the standard host
link line `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe WSoundPlayer.obj host.obj
nafxcw.lib winmm.lib user32.lib`.

| file | a size | a sha256 | b size | b sha256 |
|------|--------|----------|--------|----------|
| `WSoundPlayer.obj` | 7953 | `5219703bb6fca775b07f0881727e7c34131d39b2197b95dd1737c042696a7abd` | 7953 | `ff3a7f262b0e5c4ec4909a5e95fcd399c18c5e95f1447a229f4af71595d0782d` |
| `host.obj` | 8879 | `7984140f289ab3b69155011d3e06807be9408bf317b76884be10b3605060bd4c` | 8879 | `e8e4ed3344c11b7b81c350e58e661dc4e90e455026953605cff5cd93bd6c33d4` |
| `host.exe` | 114688 | `bb5631b5769b204b05f7af1ea257927f5fa2633dce1a0bf177e28b918a105636` | 114688 | `1632fd67a3d63a8275c05f3c28a006548609a480ce4d6ff17c297ff7d6be670d` |
| `host.map` | 65063 | `f96af827cc41bea1d8ebdf09b87729ed330dfa1b33d6329b519592cb1e5564e5` | 65063 | `512938b235f46e3e0a61f7ba3a1d32b08432507761732a67b1efc1fe4ae0645d` |

Byte comparison: `WSoundPlayer.obj` and `host.obj` differ only at offset 5 (COFF
timestamp); `host.exe` differs only at offset 185 (PE timestamp); `host.map` differs only
in its four timestamp-text bytes. All code, layout, symbols and summaries agree.

## Input audit

Public summary: 3 source files, 406 lines, 0 binary inputs, 0 byte arrays, 0 hex string
literals, 0 number arrays, 0 inline assembly lines, 0 placeholder-marker lines, 0 string
literals, 0 sequences/bytes found in the reference; 15 empty bodies and 11 constant-return
bodies (all stand-ins in `host.cpp`, plus the target's own empty/constant-return
`TSoundPlayer` members or inline declarations). Private listing confirms:
- `WSoundPlayer.cpp` (115 lines): 1 empty body (`SetSndChanSndHand`), 5 constant-return
  bodies (`IsQuiet`, `PriorityOverride`, `PlaySndSynchChannel`,
  `PlaySndFileAsynchChannel`, `PlayAiffFile`), 0 markers, 0 strings.
- `decls.h` (232 lines): 2 empty bodies (inline constructors with initializer lists:
  `CLoaf`, `CSoundVolume`), 0 markers.
- `host.cpp` (59 lines): 12 empty bodies, 6 constant-return bodies (link stand-ins), 0
  markers.

## Exact ledger expectation

Add the 20 code rows above with their exact target entries/sizes and `from` locators for
the four unnamed initializer/wrapper rows; add no data rows (both public data symbols are
BSS beyond the file image). Expected module statuses: all 20 code rows exact outside
relocations in the object report (208 relocation bytes; 7 rows/96 B raw exact), linked
exact for those same 7 reloc-free functions (96 B, 160 B including 16-byte padding), 5
exact gaps (80 B) and 2 host-layout gap differences. No missing rows, no unresolved
mismatches.
