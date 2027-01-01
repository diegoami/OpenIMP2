# UDefenseMinister.obj module result (private)

Complete: all 50 code members (`functions.csv` listed entries = 50 unique function
addresses; the 56 map code rows include six `??_E`/`??_G` alias pairs) match the pinned
image outside relocation sites in the object (2,728/2,728 unmasked bytes equal; 636
relocation bytes; 3,364 body bytes total), all 18 map data objects are accounted for
(6 runtime-class records each 12/12 unmasked bytes equal, 6 class-name strings raw exact,
and 6 vtables whose 56 bytes are all relocation-marked pointer dwords), no initializers or
static wrappers belong to the unit, and the two clean builds agree apart from COFF/PE/map
timestamps.

## File inventory

- `.local/m5/modules/udefenseminister/src/decls.h` — private declarations: `TObject`,
  `TStream` (Read slot 15/0x3c, Write slot 30/0x78), `TMinister` (base 0xc bytes: country
  pointer +0x4, short id +0x8), `TDefenseMinister` (0xb8 bytes: +0xc/+0xe shorts, two
  40-short arrays at +0x10/+0x60, four shorts at +0xb0..+0xb6), its five subclasses
  (`TNapoleonMinister`, `TBismarckMinister`, `TPirateMinister`, `TDefenderMinister`,
  `TBullyMinister`), plus stand-in shapes for `TGreatPower`, `TCity`, `TArmyUnit`,
  `TArmyList`, `TArmyIterator`, `TCityField`, `TZone`, `TOcean`, `TShip`, `TMilitaryUnit`
- `.local/m5/modules/udefenseminister/src/UDefenseMinister.cpp` — candidate definitions in
  target code order (340 lines)
- `.local/m5/modules/udefenseminister/src/host.cpp` — host link stand-ins for MFC/game base
  class virtuals, `TObject`/`TMinister` runtime-class records and external functions; no
  candidate code
- `.local/m5/modules/udefenseminister/compile.sh`, `build.sh` — isolated `D:\udm\` staging
  (`/mnt/c/Temp/openimp2/src-d/udm/`), `D:\udm\tmp` temp, tags `udm-a`/`udm-b`, flags
  `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard `nafxcw.lib winmm.lib user32.lib`
  link line
- `.local/m5/modules/udefenseminister/members.py`, `members.json` — 68 rows: 50 code
  functions (all listed entries, no unlisted functions) + 18 data rows
- `.local/m5/modules/udefenseminister/build-a/`, `build-b/` — copied build output directories

Evidence (`.local/evidence/modules/`): `udefenseminister-a.json`,
`udefenseminister-a-public.json`, `udefenseminister-b.json`,
`udefenseminister-b-public.json`, `reports-udefenseminister-a/` (50 linked reports),
`reports-udefenseminister-b/` (50 linked reports),
`input_audit_udefenseminister_private.json`, `input_audit_udefenseminister_public.json`.

## Placement and reconstructed source shapes

- `units.py UDefenseMinister.obj` (verified): map-to-image code shift 28656 = `0x6ff0`,
  support 56/56 on listed entries; image `0x51f160..0x5204ed` (5,005 bytes), 50 listed
  entries, listed bodies 3,364 bytes; 56 code map rows (32 publics + 24 COMDAT rows;
  six `??_E`/`??_G` alias pairs reduce to 50 unique addresses) and 18 data map rows.
  There are no initializers, static destructor wrappers, or unlisted map code functions.
  The object also emits the usual MFC-header CObject COMDAT stubs (`??3CObject`,
  `AssertValid`, `Dump`, `??_GCObject`, `Serialize`), the same pattern as the template
  modules; they are not map symbols of this unit.
- Data shifts (map -> image): rdata `+0xf068` for the six runtime-class records and six
  vtables; strings `+0x10238`. Actual target addresses are in the member table below.
  The candidate's local constant pool (three floats and five doubles used by
  `GetStategicEscalationMultiplier`) matches the target bytes at `0x6fefa8..0x6fefe7`.
- Hierarchy: `TMinister : public TObject`, `TDefenseMinister : public TMinister`,
  and all five other ministers derive from `TDefenseMinister` (target runtime records
  point to `TMinister::classTMinister` then `TDefenseMinister::classTDefenseMinister`).
  `TDefenseMinister` is 0xb8 bytes; its vtable has 14 slots (TObject's 10, plus
  `GetMinisterID` slot 10 and `MakeNewCity` slot 11 from TMinister; TDefense adds
  `DoArmyMovement` slot 12 and `GetStategicEscalationMultiplier` slot 13).
- `TDefenseMinister::GetStategicEscalationMultiplier` returns `float` (mangled `M`) and
  uses double literals: `0.0f` for TDefenseMinister; `flag ? 0.5 : 1.0` for
  TNapoleonMinister and TPirateMinister (shared constants); `0.9 : 0.6` for
  TBismarckMinister; `0.75f` for TDefenderMinister; `0.7 : 0.8` for TBullyMinister.
  The four conversion warnings from double to float are expected and produce the target's
  x87 `fld` shapes.
- `IDefenseMinister` and each derived `I<Name>Minister` call `TMinister::IMinister`,
  zero the two shorts +0xc/+0xe, the four shorts +0xb0..+0xb6 and both 40-short arrays
  (+0x10/+0x60), then set the per-class values; the five derived records also set the
  minister id and array-2 entries at offsets +0x68/+0xa8/+0x90 and the final +0xb6 word.
- `TDefenseMinister::WriteTo`/`ReadFrom` append to `TMinister`'s base serialization,
  serializing the two +0xc/+0xe shorts, the two 40-short arrays with byte-swapped 16-bit
  entries (40-byte writes per element in WriteTo; 0x50-byte Read then in-place byte-swap
  in ReadFrom), and the four +0xb0..+0xb6 shorts.
- `DoArmyMovement` constructs the 16-byte `TArmyIterator` over `country_->units_` (+0xdec),
  walks it with `First`/`Valid`/`Next` and calls virtual slot 19 (offset 0x4c) on each unit.
- `MakeNewCity` calls the city's +0x1e8 object `Set(a,b,4,c)` with
  `(10,10,4,0)` for TDefenseMinister's derivatives Napoleon (id0) and Bully, `(9,9,4,1)`
  for Bismarck, `(8,8,4,1)` for Pirate and Defender; launches ships with
  `TShip::LaunchShip(10, gOcean->GetPortZone(city), country_->field12c_, 0)` (once for
  Napoleon/Bismarck, twice for Pirate, none for Defender/Bully), then creates
  `TMilitaryUnit` objects with `IMilitaryUnit(4,...)` and/or `(0x18,...)` counts
  incrementing `counts_[4]` (+0x18) or `counts_[24]` (+0x40): 3+2 for Napoleon,
  2 for Bismarck, 3 for Pirate, 3 for Defender, 2+3 for Bully.

## Member table (68 rows: 50 code + 18 data)

| # | name | entry | size | kind | object reloc bytes | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `?CreateObject@TDefenseMinister@@SGPAVCObject@@XZ` | 0x0051f160 | 83 | code | 7 | 00401380 | exact outside relocations; linked raw differs |
| 2 | `?GetStategicEscalationMultiplier@TDefenseMinister@@UAEMD@Z` | 0x0051f1e0 | 9 | code | 1 | 00401550 | exact outside relocations; linked raw differs |
| 3 | `?GetRuntimeClass@TDefenseMinister@@UBEPAUCRuntimeClass@@XZ` | 0x0051f200 | 6 | code | 1 | 00401460 | exact outside relocations; linked raw differs |
| 4 | `??0TDefenseMinister@@QAE@XZ` | 0x0051f220 | 18 | code | 2 | 00401480 | exact outside relocations; linked raw differs |
| 5 | `??_GTDefenseMinister@@UAEPAXI@Z` | 0x0051f250 | 30 | code | 2 | 004014b0 | exact outside relocations; linked raw differs |
| 6 | `??1TDefenseMinister@@UAE@XZ` | 0x0051f280 | 7 | code | 1 | 004014e0 | exact outside relocations; linked raw differs |
| 7 | `?IDefenseMinister@TDefenseMinister@@QAEXPAVTGreatPower@@@Z` | 0x0051f2a0 | 76 | code | 1 | 00401570 | exact outside relocations; linked raw differs |
| 8 | `?WriteTo@TDefenseMinister@@UAEXPAVTStream@@@Z` | 0x0051f310 | 215 | code | 1 | 004015e0 | exact outside relocations; linked raw differs |
| 9 | `?ReadFrom@TDefenseMinister@@UAEXPAVTStream@@@Z` | 0x0051f430 | 185 | code | 1 | 00401700 | exact outside relocations; linked raw differs |
| 10 | `?DoArmyMovement@TDefenseMinister@@UAEXXZ` | 0x0051f520 | 91 | code | 4 | 004017f0 | exact outside relocations; linked raw differs |
| 11 | `?CreateObject@TNapoleonMinister@@SGPAVCObject@@XZ` | 0x0051f5a0 | 109 | code | 8 | 00401870 | exact outside relocations; linked raw differs |
| 12 | `?GetStategicEscalationMultiplier@TNapoleonMinister@@UAEMD@Z` | 0x0051f630 | 26 | code | 2 | 004019a0 | exact outside relocations; linked raw differs |
| 13 | `?GetRuntimeClass@TNapoleonMinister@@UBEPAUCRuntimeClass@@XZ` | 0x0051f660 | 6 | code | 1 | 00401900 | exact outside relocations; linked raw differs |
| 14 | `??0TNapoleonMinister@@QAE@XZ` | 0x0051f680 | 24 | code | 2 | 00401920 | exact outside relocations; linked raw differs |
| 15 | `??_GTNapoleonMinister@@UAEPAXI@Z` | 0x0051f6b0 | 30 | code | 2 | 00401950 | exact outside relocations; linked raw differs |
| 16 | `??1TNapoleonMinister@@UAE@XZ` | 0x0051f6e0 | 7 | code | 1 | 00401980 | exact outside relocations; linked raw differs |
| 17 | `?INapoleonMinister@TNapoleonMinister@@QAEXPAVTGreatPower@@@Z` | 0x0051f700 | 139 | code | 1 | 004019d0 | exact outside relocations; linked raw differs |
| 18 | `?MakeNewCity@TNapoleonMinister@@UAEXPAVTCity@@@Z` | 0x0051f7c0 | 256 | code | 14 | 00401a90 | exact outside relocations; linked raw differs |
| 19 | `?CreateObject@TBismarckMinister@@SGPAVCObject@@XZ` | 0x0051f900 | 89 | code | 7 | 00401bd0 | exact outside relocations; linked raw differs |
| 20 | `?GetStategicEscalationMultiplier@TBismarckMinister@@UAEMD@Z` | 0x0051f980 | 26 | code | 2 | 00401cf0 | exact outside relocations; linked raw differs |
| 21 | `?GetRuntimeClass@TBismarckMinister@@UBEPAUCRuntimeClass@@XZ` | 0x0051f9b0 | 6 | code | 1 | 00401c50 | exact outside relocations; linked raw differs |
| 22 | `??0TBismarckMinister@@QAE@XZ` | 0x0051f9d0 | 24 | code | 2 | 00401c70 | exact outside relocations; linked raw differs |
| 23 | `??_GTBismarckMinister@@UAEPAXI@Z` | 0x0051fa00 | 30 | code | 2 | 00401ca0 | exact outside relocations; linked raw differs |
| 24 | `??1TBismarckMinister@@UAE@XZ` | 0x0051fa30 | 7 | code | 1 | 00401cd0 | exact outside relocations; linked raw differs |
| 25 | `?IBismarckMinister@TBismarckMinister@@QAEXPAVTGreatPower@@@Z` | 0x0051fa50 | 141 | code | 1 | 00401d20 | exact outside relocations; linked raw differs |
| 26 | `?MakeNewCity@TBismarckMinister@@UAEXPAVTCity@@@Z` | 0x0051fb10 | 182 | code | 11 | 00401de0 | exact outside relocations; linked raw differs |
| 27 | `?CreateObject@TPirateMinister@@SGPAVCObject@@XZ` | 0x0051fc00 | 89 | code | 7 | 00401ed0 | exact outside relocations; linked raw differs |
| 28 | `?GetStategicEscalationMultiplier@TPirateMinister@@UAEMD@Z` | 0x0051fc80 | 26 | code | 2 | 00401ff0 | exact outside relocations; linked raw differs |
| 29 | `?GetRuntimeClass@TPirateMinister@@UBEPAUCRuntimeClass@@XZ` | 0x0051fcb0 | 6 | code | 1 | 00401f50 | exact outside relocations; linked raw differs |
| 30 | `??0TPirateMinister@@QAE@XZ` | 0x0051fcd0 | 24 | code | 2 | 00401f70 | exact outside relocations; linked raw differs |
| 31 | `??_GTPirateMinister@@UAEPAXI@Z` | 0x0051fd00 | 30 | code | 2 | 00401fa0 | exact outside relocations; linked raw differs |
| 32 | `??1TPirateMinister@@UAE@XZ` | 0x0051fd30 | 7 | code | 1 | 00401fd0 | exact outside relocations; linked raw differs |
| 33 | `?IPirateMinister@TPirateMinister@@QAEXPAVTGreatPower@@@Z` | 0x0051fd50 | 143 | code | 1 | 00402020 | exact outside relocations; linked raw differs |
| 34 | `?MakeNewCity@TPirateMinister@@UAEXPAVTCity@@@Z` | 0x0051fe10 | 217 | code | 14 | 004020e0 | exact outside relocations; linked raw differs |
| 35 | `?CreateObject@TDefenderMinister@@SGPAVCObject@@XZ` | 0x0051ff30 | 89 | code | 7 | 00402200 | exact outside relocations; linked raw differs |
| 36 | `?GetStategicEscalationMultiplier@TDefenderMinister@@UAEMD@Z` | 0x0051ffb0 | 9 | code | 1 | 00402320 | exact outside relocations; linked raw differs |
| 37 | `?GetRuntimeClass@TDefenderMinister@@UBEPAUCRuntimeClass@@XZ` | 0x0051ffd0 | 6 | code | 1 | 00402280 | exact outside relocations; linked raw differs |
| 38 | `??0TDefenderMinister@@QAE@XZ` | 0x0051fff0 | 24 | code | 2 | 004022a0 | exact outside relocations; linked raw differs |
| 39 | `??_GTDefenderMinister@@UAEPAXI@Z` | 0x00520020 | 30 | code | 2 | 004022d0 | exact outside relocations; linked raw differs |
| 40 | `??1TDefenderMinister@@UAE@XZ` | 0x00520050 | 7 | code | 1 | 00402300 | exact outside relocations; linked raw differs |
| 41 | `?IDefenderMinister@TDefenderMinister@@QAEXPAVTGreatPower@@@Z` | 0x00520070 | 143 | code | 1 | 00402340 | exact outside relocations; linked raw differs |
| 42 | `?MakeNewCity@TDefenderMinister@@UAEXPAVTCity@@@Z` | 0x00520130 | 147 | code | 8 | 00402400 | exact outside relocations; linked raw differs |
| 43 | `?CreateObject@TBullyMinister@@SGPAVCObject@@XZ` | 0x00520200 | 89 | code | 7 | 004024d0 | exact outside relocations; linked raw differs |
| 44 | `?GetStategicEscalationMultiplier@TBullyMinister@@UAEMD@Z` | 0x00520280 | 26 | code | 2 | 004025f0 | exact outside relocations; linked raw differs |
| 45 | `?GetRuntimeClass@TBullyMinister@@UBEPAUCRuntimeClass@@XZ` | 0x005202b0 | 6 | code | 1 | 00402550 | exact outside relocations; linked raw differs |
| 46 | `??0TBullyMinister@@QAE@XZ` | 0x005202d0 | 24 | code | 2 | 00402570 | exact outside relocations; linked raw differs |
| 47 | `??_GTBullyMinister@@UAEPAXI@Z` | 0x00520300 | 30 | code | 2 | 004025a0 | exact outside relocations; linked raw differs |
| 48 | `??1TBullyMinister@@UAE@XZ` | 0x00520330 | 7 | code | 1 | 004025d0 | exact outside relocations; linked raw differs |
| 49 | `?IBullyMinister@TBullyMinister@@QAEXPAVTGreatPower@@@Z` | 0x00520350 | 142 | code | 1 | 00402620 | exact outside relocations; linked raw differs |
| 50 | `?MakeNewCity@TBullyMinister@@UAEXPAVTCity@@@Z` | 0x00520410 | 221 | code | 11 | 004026e0 | exact outside relocations; linked raw differs |
| 51 | `?classTDefenseMinister@TDefenseMinister@@2UCRuntimeClass@@B` | 0x006fef00 | 24 | data | — | 0043e000 | exact outside relocations (12/12 unmasked) |
| 52 | `?classTNapoleonMinister@TNapoleonMinister@@2UCRuntimeClass@@B` | 0x006fef18 | 24 | data | — | 0043e018 | exact outside relocations (12/12 unmasked) |
| 53 | `?classTBismarckMinister@TBismarckMinister@@2UCRuntimeClass@@B` | 0x006fef30 | 24 | data | — | 0043e030 | exact outside relocations (12/12 unmasked) |
| 54 | `?classTPirateMinister@TPirateMinister@@2UCRuntimeClass@@B` | 0x006fef48 | 24 | data | — | 0043e048 | exact outside relocations (12/12 unmasked) |
| 55 | `?classTDefenderMinister@TDefenderMinister@@2UCRuntimeClass@@B` | 0x006fef60 | 24 | data | — | 0043e060 | exact outside relocations (12/12 unmasked) |
| 56 | `?classTBullyMinister@TBullyMinister@@2UCRuntimeClass@@B` | 0x006fef78 | 24 | data | — | 0043e078 | exact outside relocations (12/12 unmasked) |
| 57 | `??_7TDefenseMinister@@6B@` | 0x006ff090 | 56 | data | — | 0043e100 | all pointer-masked (56 reloc bytes) |
| 58 | `??_7TNapoleonMinister@@6B@` | 0x006ff0d8 | 56 | data | — | 0043e148 | all pointer-masked (56 reloc bytes) |
| 59 | `??_7TBismarckMinister@@6B@` | 0x006ff120 | 56 | data | — | 0043e190 | all pointer-masked (56 reloc bytes) |
| 60 | `??_7TPirateMinister@@6B@` | 0x006ff168 | 56 | data | — | 0043e1d8 | all pointer-masked (56 reloc bytes) |
| 61 | `??_7TDefenderMinister@@6B@` | 0x006ff1b0 | 56 | data | — | 0043e220 | all pointer-masked (56 reloc bytes) |
| 62 | `??_7TBullyMinister@@6B@` | 0x006ff1f8 | 56 | data | — | 0043e268 | all pointer-masked (56 reloc bytes) |
| 63 | `??_C@_0P@DNPF@TBullyMinister?$AA@` | 0x0074b640 | 15 | data | — | 00448fa0 | raw exact |
| 64 | `??_C@_0BC@EGFC@TDefenderMinister?$AA@` | 0x0074b654 | 18 | data | — | 00448fb4 | raw exact |
| 65 | `??_C@_0BA@MJMK@TPirateMinister?$AA@` | 0x0074b66c | 16 | data | — | 00448fcc | raw exact |
| 66 | `??_C@_0BC@FPCI@TBismarckMinister?$AA@` | 0x0074b680 | 18 | data | — | 00448fe0 | raw exact |
| 67 | `??_C@_0BC@IDCJ@TNapoleonMinister?$AA@` | 0x0074b698 | 18 | data | — | 00448ff8 | raw exact |
| 68 | `??_C@_0BB@KKKF@TDefenseMinister?$AA@` | 0x0074b6b0 | 17 | data | — | 00449010 | raw exact |

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Module identity digest: `8533bfdec4ab8e23f93d059ade4efed69b828f5fe68538f541f24b6d8d04fb86`
- Object (functions): 50 functions, compared 50/50, missing 0, exact outside relocations 50/50, raw exact 0, bytes compared 2728, equal 2728, relocation bytes 636.
- Linked (functions): compared 50/50, missing 0, exact 0/50, exact bytes 0, exact with padding 0/50 (0 padded bytes). Residual: 0/50 linked functions are raw exact in the host link because every function contains a link-dependent address/call.
- Gaps: compared 0, exact 0, exact bytes 0, layout differences 0 (no linked-exact function anchors a gap comparison).
- Data: 18 objects, missing 0, bytes compared 174, equal 174, raw exact 6 (the 6 class-name strings), exact outside relocations 12, relocation bytes 408. Runtime-class records are at 0x6fef00..0x6fef88 (linked 0x43e000..0x43e088); vtables at 0x6ff090..0x6ff228 (linked 0x43e100..0x43e298); strings at 0x74b640..0x74b6c0 (linked 0x448fa0..0x449020). The 6 vtables contain 0 unmasked bytes (all 56 bytes per vtable are pointer relocation dwords), so the tool's `exact_outside_masks` is false for them by rule; the 6 class records have 12/12 unmasked bytes equal (12 pointer bytes masked each); the 6 strings are raw exact.
- Linked member addresses are identical in build a and b; see table above.

## Two-build comparison

- `build-a/UDefenseMinister.obj`: 29,022 bytes, SHA-256 `9bd0df5d6c49818d6cb4a2ff8a4727b9c219f21017a38cddb5e29f785eb3b177`
- `build-b/UDefenseMinister.obj`: 29,022 bytes, SHA-256 `7b43cd5325a6bdb86fb3c086daabf86fc166ce73be98a4cd48092e57901dfbd5` (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 343,040 bytes, SHA-256 `1bf0ddcc31b0c148625ee3c8280174447964260d8f1a922b2b7b903a17066a80`
- `build-b/host.exe`: 343,040 bytes, SHA-256 `da17e7f9266cd743f5501ceaca380535cb58f1513814d3ebcb7077683d8e116b` (differs only at byte 184, the PE timestamp)
- `build-a/host.obj`: 10,135 bytes, SHA-256 `6cd77519e589670f5c774463ca219756ad817d0965a768ca8de25f045d1fe80c`
- `build-b/host.obj`: 10,135 bytes, SHA-256 `d89d0fd338c41214881de041733f156e887080b70b0fd32f045f1ea124a0cb72` (differs only at byte 4, the COFF timestamp)
- `build-a/host.map`: 303,577 bytes, SHA-256 `8fc7f4e33c1d2f973f6b66b5ee64f0942b616f1cd919abfb9e87027c6cb2fa47`
- `build-b/host.map`: 303,577 bytes, SHA-256 `f468b8b65c2196eeac6f86a74369c21b02dc4cea83983abcf91f1b1a89c6d80c` (differs only in the map timestamp text)

Builds were run with `/O2 /Ob2`, tag `udm-a` then `udm-b` separated by 4 seconds, under `D:\udm\` staging and `D:\udm\tmp` temp directories.

## Input audit

`input_audit_udefenseminister_public.json`: 3 source files, 588 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences found in the reference; 0 placeholder marker lines; 15 empty bodies (the TDefenseMinister empty constructor in UDefenseMinister.cpp, three inline TObject bodies in decls.h, and eleven external stub bodies in host.cpp); 7 constant-returning bodies (all seven are host.cpp stubs); 1 string literal, all 1 in the reference (`TMinister` in the host class record). The candidate `UDefenseMinister.cpp` itself has 340 lines, 0 marker lines, 1 empty body (`TDefenseMinister::TDefenseMinister`), 0 constant-return bodies, 0 arrays/hex literals/inline asm, and no string literals; its four C4244 warnings come from the target's double literals returned as float.

## Exact ledger expectation

```
function 0x0051f160 83   ?CreateObject@TDefenseMinister@@SGPAVCObject@@XZ
function 0x0051f1e0 9    ?GetStategicEscalationMultiplier@TDefenseMinister@@UAEMD@Z
function 0x0051f200 6    ?GetRuntimeClass@TDefenseMinister@@UBEPAUCRuntimeClass@@XZ
function 0x0051f220 18   ??0TDefenseMinister@@QAE@XZ
function 0x0051f250 30   ??_GTDefenseMinister@@UAEPAXI@Z
function 0x0051f280 7    ??1TDefenseMinister@@UAE@XZ
function 0x0051f2a0 76   ?IDefenseMinister@TDefenseMinister@@QAEXPAVTGreatPower@@@Z
function 0x0051f310 215  ?WriteTo@TDefenseMinister@@UAEXPAVTStream@@@Z
function 0x0051f430 185  ?ReadFrom@TDefenseMinister@@UAEXPAVTStream@@@Z
function 0x0051f520 91   ?DoArmyMovement@TDefenseMinister@@UAEXXZ
function 0x0051f5a0 109  ?CreateObject@TNapoleonMinister@@SGPAVCObject@@XZ
function 0x0051f630 26   ?GetStategicEscalationMultiplier@TNapoleonMinister@@UAEMD@Z
function 0x0051f660 6    ?GetRuntimeClass@TNapoleonMinister@@UBEPAUCRuntimeClass@@XZ
function 0x0051f680 24   ??0TNapoleonMinister@@QAE@XZ
function 0x0051f6b0 30   ??_GTNapoleonMinister@@UAEPAXI@Z
function 0x0051f6e0 7    ??1TNapoleonMinister@@UAE@XZ
function 0x0051f700 139  ?INapoleonMinister@TNapoleonMinister@@QAEXPAVTGreatPower@@@Z
function 0x0051f7c0 256  ?MakeNewCity@TNapoleonMinister@@UAEXPAVTCity@@@Z
function 0x0051f900 89   ?CreateObject@TBismarckMinister@@SGPAVCObject@@XZ
function 0x0051f980 26   ?GetStategicEscalationMultiplier@TBismarckMinister@@UAEMD@Z
function 0x0051f9b0 6    ?GetRuntimeClass@TBismarckMinister@@UBEPAUCRuntimeClass@@XZ
function 0x0051f9d0 24   ??0TBismarckMinister@@QAE@XZ
function 0x0051fa00 30   ??_GTBismarckMinister@@UAEPAXI@Z
function 0x0051fa30 7    ??1TBismarckMinister@@UAE@XZ
function 0x0051fa50 141  ?IBismarckMinister@TBismarckMinister@@QAEXPAVTGreatPower@@@Z
function 0x0051fb10 182  ?MakeNewCity@TBismarckMinister@@UAEXPAVTCity@@@Z
function 0x0051fc00 89   ?CreateObject@TPirateMinister@@SGPAVCObject@@XZ
function 0x0051fc80 26   ?GetStategicEscalationMultiplier@TPirateMinister@@UAEMD@Z
function 0x0051fcb0 6    ?GetRuntimeClass@TPirateMinister@@UBEPAUCRuntimeClass@@XZ
function 0x0051fcd0 24   ??0TPirateMinister@@QAE@XZ
function 0x0051fd00 30   ??_GTPirateMinister@@UAEPAXI@Z
function 0x0051fd30 7    ??1TPirateMinister@@UAE@XZ
function 0x0051fd50 143  ?IPirateMinister@TPirateMinister@@QAEXPAVTGreatPower@@@Z
function 0x0051fe10 217  ?MakeNewCity@TPirateMinister@@UAEXPAVTCity@@@Z
function 0x0051ff30 89   ?CreateObject@TDefenderMinister@@SGPAVCObject@@XZ
function 0x0051ffb0 9    ?GetStategicEscalationMultiplier@TDefenderMinister@@UAEMD@Z
function 0x0051ffd0 6    ?GetRuntimeClass@TDefenderMinister@@UBEPAUCRuntimeClass@@XZ
function 0x0051fff0 24   ??0TDefenderMinister@@QAE@XZ
function 0x00520020 30   ??_GTDefenderMinister@@UAEPAXI@Z
function 0x00520050 7    ??1TDefenderMinister@@UAE@XZ
function 0x00520070 143  ?IDefenderMinister@TDefenderMinister@@QAEXPAVTGreatPower@@@Z
function 0x00520130 147  ?MakeNewCity@TDefenderMinister@@UAEXPAVTCity@@@Z
function 0x00520200 89   ?CreateObject@TBullyMinister@@SGPAVCObject@@XZ
function 0x00520280 26   ?GetStategicEscalationMultiplier@TBullyMinister@@UAEMD@Z
function 0x005202b0 6    ?GetRuntimeClass@TBullyMinister@@UBEPAUCRuntimeClass@@XZ
function 0x005202d0 24   ??0TBullyMinister@@QAE@XZ
function 0x00520300 30   ??_GTBullyMinister@@UAEPAXI@Z
function 0x00520330 7    ??1TBullyMinister@@UAE@XZ
function 0x00520350 142  ?IBullyMinister@TBullyMinister@@QAEXPAVTGreatPower@@@Z
function 0x00520410 221  ?MakeNewCity@TBullyMinister@@UAEXPAVTCity@@@Z
data     0x006fef00 24   ?classTDefenseMinister@TDefenseMinister@@2UCRuntimeClass@@B
data     0x006fef18 24   ?classTNapoleonMinister@TNapoleonMinister@@2UCRuntimeClass@@B
data     0x006fef30 24   ?classTBismarckMinister@TBismarckMinister@@2UCRuntimeClass@@B
data     0x006fef48 24   ?classTPirateMinister@TPirateMinister@@2UCRuntimeClass@@B
data     0x006fef60 24   ?classTDefenderMinister@TDefenderMinister@@2UCRuntimeClass@@B
data     0x006fef78 24   ?classTBullyMinister@TBullyMinister@@2UCRuntimeClass@@B
data     0x006ff090 56   ??_7TDefenseMinister@@6B@
data     0x006ff0d8 56   ??_7TNapoleonMinister@@6B@
data     0x006ff120 56   ??_7TBismarckMinister@@6B@
data     0x006ff168 56   ??_7TPirateMinister@@6B@
data     0x006ff1b0 56   ??_7TDefenderMinister@@6B@
data     0x006ff1f8 56   ??_7TBullyMinister@@6B@
data     0x0074b640 15   ??_C@_0P@DNPF@TBullyMinister?$AA@
data     0x0074b654 18   ??_C@_0BC@EGFC@TDefenderMinister?$AA@
data     0x0074b66c 16   ??_C@_0BA@MJMK@TPirateMinister?$AA@
data     0x0074b680 18   ??_C@_0BC@FPCI@TBismarckMinister?$AA@
data     0x0074b698 18   ??_C@_0BC@IDCJ@TNapoleonMinister?$AA@
data     0x0074b6b0 17   ??_C@_0BB@KKKF@TDefenseMinister?$AA@
```

All 68 rows are in scope; there are no missing rows and no unmasked object byte differences (`exact_outside_relocations` is true for every compared function; `first_difference` is only at relocation sites). The only residuals are the expected link-dependent absolute addresses/calls in the host link (0/50 raw-exact linked functions, so 0 gap comparisons), the six all-pointer-masked vtables, and the MFC CObject COMDAT stubs emitted by the compiler headers that are not map symbols of this unit. No unresolved code or data mismatch remains.
