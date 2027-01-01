# Wave.obj module result (private)

Status: **complete** — all 12 code members are identical to the pinned target outside
relocation sites in the compiler object (12/12 exact, 2068/2068 unmasked bytes equal);
there are no data members and no missing members. Linked exact counts are 0/12 because
every function contains relocation-dependent bytes (import slots and internal calls) and
the host link uses different addresses; all 12 compare successfully outside relocation
sites in the object report.

## Placement and boundaries

- `units.py wave.obj`: shift `0xf7c0` (63424), support 12/12 code symbols, 0 data symbols,
  no COMDAT. Image span `0x0067a820` .. `0x0067b400` (0xbe0 = 3040 bytes including
  filler); 12 listed entries, bodies 2316 bytes.
- Map order neighbours: `WAssetMgr.obj`, `wave.obj`, `WBlitMask.obj`, `win_cd.obj`.
  The last function `WaveSaveFile` ends at `0x0067b3c0`; remaining bytes to `0x0067b400`
  are NOP/INT3 filler. The next unit begins at `0x0067b400` (`WBlitMask` initializers).
- No initializer, static-destructor wrapper, or static data symbol belongs to this unit.

## File inventory

Module tree `.local/m5/modules/wave/`:
- `src/decls.h` — Win32/mmsystem declarations and error constants (12 prototypes)
- `src/Wave.cpp` — candidate definitions (VC 5.0 SP3, `/nologo /W3 /GX /MT /c /O2 /Ob2`)
- `src/host.cpp` — link definitions with `main` exercising a member
- `compile.sh`, `build.sh` — isolated `D:\wv` staging, `D:\wv\tmp` temp,
  tags `wv-a` / `wv-b`, standard link line
  (`/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe Wave.obj host.obj nafxcw.lib winmm.lib user32.lib`)
- `members.py`, `members.json` — 12 function rows, no data rows
- `build-a/`, `build-b/` — copied output directories

Evidence (`.local/evidence/modules/`):
- `wave-a.json`, `wave-a-public.json`, `wave-b.json`, `wave-b-public.json`
- `reports-wave-a/` (12 linked reports), `reports-wave-b/` (12 linked reports)
- `input_audit_wave_private.json`, `input_audit_wave_public.json`

## Members (12 code rows, no data)

| # | name | target entry | size | object reloc sites |
|---|------|--------------|------|-------------------|
| 1 | `?WaveOpenFile@@YAHPADPAPAUHMMIO__@@PAPAUtWAVEFORMATEX@@PAU_MMCKINFO@@PAU_MMIOINFO@@@Z` | `0x0067a820` | 428 | 7 |
| 2 | `?WaveStartDataRead@@YAHPAPAUHMMIO__@@PAU_MMCKINFO@@1@Z` | `0x0067aa40` | 54 | 2 |
| 3 | `?WaveReadFile@@YAHPAUHMMIO__@@IPAEPAU_MMCKINFO@@PAI@Z` | `0x0067aa90` | 205 | 3 |
| 4 | `?WaveCloseReadFile@@YAHPAPAUHMMIO__@@PAPAUtWAVEFORMATEX@@@Z` | `0x0067aba0` | 53 | 2 |
| 5 | `?WaveCreateFile@@YAHPADPAPAUHMMIO__@@PAUtWAVEFORMATEX@@PAU_MMCKINFO@@3@Z` | `0x0067abf0` | 287 | 6 |
| 6 | `?WaveStartDataWrite@@YAHPAPAUHMMIO__@@PAU_MMCKINFO@@PAU_MMIOINFO@@@Z` | `0x0067ad60` | 55 | 2 |
| 7 | `?WaveWriteFile@@YAHPAUHMMIO__@@IPAEPAU_MMCKINFO@@PAIPAU_MMIOINFO@@@Z` | `0x0067adb0` | 102 | 1 |
| 8 | `?WaveCloseWriteFile@@YAHPAPAUHMMIO__@@PAU_MMCKINFO@@1PAU_MMIOINFO@@K@Z` | `0x0067ae40` | 217 | 10 |
| 9 | `?WaveCopyUselessChunks@@YAHPAPAUHMMIO__@@PAU_MMCKINFO@@1011@Z` | `0x0067af60` | 189 | 5 |
| 10 | `?riffCopyChunk@@YAHPAUHMMIO__@@0QAU_MMCKINFO@@@Z` | `0x0067b050` | 208 | 12 |
| 11 | `?WaveLoadFile@@YAHPADPAIPAKPAPAUtWAVEFORMATEX@@PAPAEPAU_MMIOINFO@@@Z` | `0x0067b160` | 262 | 7 |
| 12 | `?WaveSaveFile@@YAHPADIKPAUtWAVEFORMATEX@@PAE@Z` | `0x0067b2c0` | 256 | 5 |

Total 62 relocation sites / 248 relocation bytes. All target bytes match outside those
sites; no candidate source bytes are copied data.

## module_evidence (pad 16)

Both clean builds (`a` and `b`) give identical summaries:

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): compared 12/12, missing 0, raw exact 0 (all have relocations),
  exact outside relocations **12/12**, bytes compared 2068, bytes equal **2068**,
  relocation bytes 248.
- Linked (functions): compared 12/12, missing 0, exact 0, exact bytes 0,
  exact with padding 0; all 12 linked reports differ only at relocation/site bytes
  (import slot addresses and call displacements).
- Gaps: compared 0, exact 0, exact bytes 0, layout differences 0 (no raw-exact linked
  boundary pair).
- Data: `null` (no data members).
- Identity: module digest `db6207ad72d1cba7e16e55b87e721e45137e93f6151713442e69e62058bdd5ec`
  for both builds; object digest `d585841cf9d64ec60d69d9515406f79ebb15c12a2a87d4c7e9088dde8c583d19`
  for build a (build b differs only in COFF timestamp).

## Two-build agreement

Builds ran 2026-12-28 18:24:08 and 18:24:14 (6 seconds apart), each from a clean output
directory under `D:\wv` staging, `/O2 /Ob2`.

| file | size | build a SHA-256 | build b SHA-256 | a-vs-b diff |
|------|------|-----------------|-----------------|-------------|
| `Wave.obj` | 6921 | `d585841cf9d64ec60d69d9515406f79ebb15c12a2a87d4c7e9088dde8c583d19` | `32310aa4d0875fbb25c244e17e9d602a997aa9145addcc368ce38936b38a0d41` | byte 4 (COFF timestamp) only |
| `host.obj` | 471 | `a91fd5ccaa084c9d5cbb6187d10188bbbbe18925a22bd708d6cffbd4578d4506` | `aa5e3cbfd28ed3e62dbdbd7bb79abe28423fcb7b310063d37546871018d826eb` | byte 4 (COFF timestamp) only |
| `host.exe` | 52224 | `b4720716008fe70c7c6cb797e0911822e406bdb1c2f54d8955c9d64c31f19840` | `800a1a2b6017fab16c7f3b89b75770dbb98c6fe8e61b39160a7dc7f96a050fee` | byte 184 (PE timestamp) only |
| `host.map` | 30673 | `ad840429c4cdd4661a7f969cfcf0cc6d03d1d841b90c9906ae052738106d99f8` | `b60c99a2dcec19a3a2b5133ac83529fa1e3060e6d8d92ab3c4ecc78e9154024a` | map Timestamp line only |

## Input audit

Public summary (`input_audit_wave_public.json`): 3 source files, 517 source lines,
0 binary inputs, 0 placeholder markers, 0 empty bodies, 0 constant-return bodies,
0 byte/number arrays, 0 hex string literals, 0 inline asm, 0 string literals,
0 sequences/bytes found in the reference; `reference_searched: true`.
Private audit is `.local/evidence/modules/input_audit_wave_private.json`.

## Ledger expectation

Add 12 code rows at the target entries/sizes in the member table above; no data rows.
All named code symbols resolve by map name. Expected ledger statuses: all 12 code rows
**approximate** with exact-outside-relocation object evidence (12/12, 2068/2068 bytes;
62 reloc sites / 248 bytes), because the linked image is not raw-exact for functions
with relocations. No initializer rows, no gap rows, no remaining mismatch.
