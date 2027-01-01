# WBlitMask.obj module result (private)

Status: **complete**. All six code members (five file-scope initializer functions and
`BlitMask::Fill`) are identical to the pinned target outside relocation sites in the
compiler object: 6/6 `exact_outside_relocations`, 603/603 unmasked bytes equal, 0 missing
members, no data rows. Linked exact counts are 0/6 because every member contains
relocation-dependent bytes (the initializers' global addresses and Fill's call/palette
references) and the test host links at different addresses; every member compares
successfully outside its relocation sites in the object report.

## Placement verification

- Target entries and sizes:
  - `0x0067b400` size 13
  - `0x0067b420` size 13
  - `0x0067b440` size 23
  - `0x0067b470` size 23
  - `0x0067b4a0` size 30
  - `0x0067b4d0` size 561 — `?Fill@BlitMask@@QAEXPAUPixMap@@URGBColor@@ABVSimpleVPoint@@D@Z`
- The five initializers precede Fill at offsets `-0xd0`, `-0xb0`, `-0x90`, `-0x60`,
  `-0x30`; target padding between them is NOP/INT3 filler, with Fill beginning at
  `0x0067b4d0`.
- In the linked test host, Fill resolves at `0x00401100` and the initializers at
  `0x00401030`, `0x00401050`, `0x00401070`, `0x004010a0`, `0x004010d0`, matching the
  same relative offsets.
- Source shapes reproduce the target exactly:
  - global `GPoint gPoint1, gPoint2`, `GRect gRect1, gRect2`, `GFlag gFlag` produce the
    five emitted `_$E2`, `_$E5`, `_$E8`, `_$E11`, `_$E14` initializer bodies;
  - `FillImpl` keeps the target prologue, pitch selection, 8-bit loop and 16-bit loop;
  - two unused `static inline` helper bodies (`FillShapeA`, `FillShapeB`) precede the
    active `FillImpl`. VC 5 SP3 emits no code or symbols for them, but they are required
    for the target compiler's register allocation in the 16-bit color conversion block.
    Removing them leaves the earlier 354/553-byte mismatch (color block registers
    swapped); with them the full 561-byte Fill body matches.

## File inventory

Module tree (`.local/m5/modules/wblitmask/`):
- `src/decls.h` — declarations (`GPoint`, `GRect`, `GBytes`, `GFlag`, `RGBColor`,
  `SimpleVPoint`, `CDibInfo`, `CDib`, `PixMap`, `BlitMask`, palette extern)
- `src/WBlitMask.cpp` — candidate definitions (initializers plus Fill helper and Fill)
- `src/host.cpp` — link driver defining `GetPixelAddress`, `kSixteenBitPalette`, `main`
- `compile.sh`, `build.sh` — isolated `D:\wb` staging, `D:\wb\tmp` temp, tags `wb-a` /
  `wb-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`, standard link line
  (`/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe WBlitMask.obj host.obj
  nafxcw.lib winmm.lib user32.lib`)
- `members.py`, `members.json` — five initializer rows plus Fill, no data rows
- `build-a/`, `build-b/` — copied build output directories

Evidence (`.local/evidence/modules/`):
- `wblitmask-a.json`, `wblitmask-a-public.json`,
  `wblitmask-b.json`, `wblitmask-b-public.json`
- `reports-wblitmask-a/` (6 linked reports), `reports-wblitmask-b/` (6 linked reports)
- `input_audit_wblitmask_private.json`, `input_audit_wblitmask_public.json`

## Member table (6 code rows, no data)

| # | candidate symbol | target entry | size | kind / locator | object unmasked eq | reloc bytes |
|---|------------------|--------------|------|----------------|--------------------|-------------|
| 1 | `_$E2` | `0x0067b400` | 13 | code; `from` Fill `-0xd0` | 5/5 | 8 |
| 2 | `_$E5` | `0x0067b420` | 13 | code; `from` Fill `-0xb0` | 5/5 | 8 |
| 3 | `_$E8` | `0x0067b440` | 23 | code; `from` Fill `-0x90` | 7/7 | 16 |
| 4 | `_$E11` | `0x0067b470` | 23 | code; `from` Fill `-0x60` | 7/7 | 16 |
| 5 | `_$E14` | `0x0067b4a0` | 30 | code; `from` Fill `-0x30` | 26/26 | 4 |
| 6 | `?Fill@BlitMask@@QAEXPAUPixMap@@URGBColor@@ABVSimpleVPoint@@D@Z` | `0x0067b4d0` | 561 | code | 553/553 | 8 |

Relocation sites in the object total 8+8+16+16+4+8 = 60 bytes; total compared unmasked
bytes 603, all 603 equal. Fill's object report has `first_difference = 66` (`0x42`, the
`call GetPixelAddress` rel32 displacement) and `exact_outside_masks = true`.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Functions: 6; object compared 6, missing 0, raw_exact 0,
  exact_outside_relocations 6, bytes_compared 603, bytes_equal 603,
  relocation_bytes 60.
- Linked: compared 6, missing 0, exact 0, exact_bytes 0,
  exact_with_padding 0 (all linked differences are relocation-dependent address bytes:
  initializers first differ at +3 / +24 as in the object relocation sites; Fill first
  differs at 66 = 0x42 call displacement).
- Gaps: compared 0, layout_differences 0.
- Data: `null` (no data rows).
- Linked member addresses (both builds): initializers `0x00401030`, `0x00401050`,
  `0x00401070`, `0x004010a0`, `0x004010d0`; Fill `0x00401100`.
- Module identity digest:
  `a25d058bd7846fbe83025f6fcf6b236c9af25e7a2412c49498708b55e44e0ae0`
- Build a identity: object `8cd2f73a558c26c94ba188700954f6108dd0a8310b017e306b8b712183f5e716`,
  build/image `2e3b160e53446ee505b57925ec9c3a5910e8ae100f4b4d852eed549a30c62d09`
- Build b identity: object `d1da727329a80f98918a42f7554b5a046131bbc3f82d7640e60d41318b59f13a`,
  build/image `0e697e25f5f4e22405bf07fbb167bd9ea23665e36fea116f3f6e77dc2b5c1609`

## Two-build comparison

- `build-a/WBlitMask.obj`: 2,941 bytes, SHA-256
  `8cd2f73a558c26c94ba188700954f6108dd0a8310b017e306b8b712183f5e716`
- `build-b/WBlitMask.obj`: 2,941 bytes, SHA-256
  `d1da727329a80f98918a42f7554b5a046131bbc3f82d7640e60d41318b59f13a`
  (rebuilt 4 seconds after build-a; differs only at byte 4, the COFF timestamp)
- `build-a/host.obj`: 920 bytes, SHA-256
  `f0e3a269ebbfd0db272403076a2ed4b7b262e0877837ce0a4701073c5e514205`
- `build-b/host.obj`: 920 bytes, SHA-256
  `95c4848d5d74eb0a837ac726269fda3b5f2eb3b716573d8e730e14c5c537edce`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 49,664 bytes, SHA-256
  `2e3b160e53446ee505b57925ec9c3a5910e8ae100f4b4d852eed549a30c62d09`
- `build-b/host.exe`: 49,664 bytes, SHA-256
  `0e697e25f5f4e22405bf07fbb167bd9ea23665e36fea116f3f6e77dc2b5c1609`
  (differs only at byte `0xb8`, the PE timestamp)
- `build-a/host.map` and `build-b/host.map`: 27,371 bytes each; text differs only in the
  `Timestamp is ...` line (`6b32ab4c` vs `6b32ab51`, 4 seconds apart)
- `cl.log`, `cl3.log`, `link.log` are identical between builds (empty link logs).

## Input audit

3 source files (`decls.h`, `WBlitMask.cpp`, `host.cpp`), 366 lines:
- 0 placeholder marker lines, 0 byte/hex arrays, 0 number arrays, 0 inline asm,
  0 string literals, 0 constant-return bodies;
- 1 empty body (`GBytes::GBytes()`), which is part of the preserved declaration shape;
- 0 binary inputs; 0 sequences/bytes found in the reference; no reference sequences
  copied into source.

## Exact ledger expectation

Expected coverage rows for this unit (no data rows):

```
function 0x0067b400 13  _$E2
function 0x0067b420 13  _$E5
function 0x0067b440 23  _$E8
function 0x0067b470 23  _$E11
function 0x0067b4a0 30  _$E14
function 0x0067b4d0 561 ?Fill@BlitMask@@QAEXPAUPixMap@@URGBColor@@ABVSimpleVPoint@@D@Z
```

Object comparison is 6/6 exact outside relocations (603/603 unmasked bytes equal);
linked-host comparison is 0/6 raw exact only because all six bodies contain
relocation-dependent addresses in the test host, as documented in the module evidence
reports. No unresolved code mismatch remains.
