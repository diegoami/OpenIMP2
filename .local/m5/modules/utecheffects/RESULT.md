# UTechEffects.obj module result (private)

Complete reconstruction: all 123 code members (1 map-named function `GetEffectArray`, 115 tiny
Tech-global dynamic initializers, the 5-byte jump wrapper for the table initializer, the
21,983-byte table initializer itself, and the five G* initializers) reproduce the pinned image
outside relocation sites exactly in the compiler object: 123/123 `exact_outside_relocations`,
5,992/5,992 unmasked bytes equal, 17,396 relocation bytes (4,349 relocation sites), 0 missing;
0 raw exact because every member has at least one relocation. The module has no file-backed
`.rdata`/`.data` objects: its only map data symbol `?techValues@@3PAUtechEffectEntry_t@@A` and
its private globals are BSS (accounted below, not data rows), so the data-row count is 0.

## Placement verification

- `units.py UTechEffects.obj` gives a false single-vote placement: shift 0x60, image
  `0x61d230..0x61d2df` (175 B, one listed entry) — the 175-byte function at `0x61d230` is an
  unrelated function elsewhere in `.text` (no callers/references; its `ecx` live-in and byte
  load from the pointer argument do not match a free `GetEffectArray(Tech)`). Map order,
  neighboring units, the BSS table reference and the CRT table fix the real placement:
  - Real shift **+0xf280** for `?GetEffectArray@@YAPAHVTech@@@Z`, matching the preceding
    `UTask.obj` shift (`ContainsTask` at map `0x61c220` -> target `0x62b4a0`). Map
    `?GetEffectArray@@YAPAHVTech@@@Z` `0x61d1d0` -> target `0x62c450` (33 B).
  - Real UTechEffects code range **`0x62b5f0..0x6330ce`** (123 functions, plus one 16-byte
    gap after the wrapper covered by padding comparison and one 0x1580-byte incremental-link
    CC gap `0x631a90..0x63300f`). Neighbors: previous `UTask.obj` ends with five unlisted
    G* initializers at `0x62b520..0x62b5ce` (writing `0x760af0..0x760b38`), padding to
    `0x62b5f0`; next `UTechMgr.obj` starts its unlisted initializers at `0x6330e0` and its
    first public `?GetFunctionalDescription@Tech@@QAEXAAVCStr255@@@Z` at `0x634e40`
    (shift +0xf290, the +0x10 growth of this unit in the pinned image).
  - Target code layout:
    - `0x62b5f0..0x62c43b`: 115 tiny initializers, 11 B each at 0x20 spacing (`0x62b5f0`
      writes zero to `0x760bb4`; `0x62b610..0x62c430` write the 114 Tech ids in table
      order: `0x10701`, `0x10801`, `0x10901`, ... `0x41a01`).
    - `0x62c450` 33 B `?GetEffectArray@@YAPAHVTech@@@Z` (map entry +0xf280).
    - `0x62c490` 5 B `jmp 0x62c4b0` initializer wrapper (`_$E347` in the candidate object);
      it is a real object member emitted before the initializer body and is included as a
      member row.
    - `0x62c4b0` 21,983 B table dynamic initializer `_$E346` (114 × 36 stores = 4,104
      writes and 114 Tech loads; 4,218 relocations; exact outside relocations).
    - `0x631a90..0x63300f` 0x1580-byte CC filler; the same 0x1580 gap is reproduced by the
      clean VC5/LINK 5.10 host link, so the relative locators from `GetEffectArray` are exact.
    - `0x633010..0x6330ce`: five G* initializers 13, 13, 23, 23, 30 B (`GPoint`, `GPoint`,
      `GRect`, `GRect`, `GFlag`), matching the source end declarations.
- Data/BSS accounting (no file-backed data symbol in this unit):
  - `?techValues@@3PAUtechEffectEntry_t@@A` target **`0x760d50..0x764d6f`** (`0x4020` B =
    114 entries × 0x90 B; `GetEffectArray` references `0x760d54` and end `0x764d74`; map
    `0x750a68` -> target shift +0x102e8). It is zero-filled BSS, not in the file-backed
    image section tail, so it cannot be a `module_evidence.py` data row (established BSS
    policy, same as previous modules).
  - UTechEffects BSS contribution in the object is 16,928 B (0x4220): 512 B of private
    globals before `techValues` (115 `Tech` globals including the unused zero one + 2
    `GPoint` + 2 `GRect` + `GFlag`), then `techValues` at object offset 0x200. Target private
    globals occupy `0x760b48..0x760d4c` (the five G* zero-init target slots intersperse the
    Tech globals: `0x760b94` GFlag, `0x760be0/be4` and `0x760ce0/ce4` GPoints,
    `0x760c08..c14` and `0x760cc0..ccc` GRects).
  - Object `.CRT$XCU` is 484 B = 121 pointers (5 G* + 115 tiny + 1 table-initializer
    wrapper); target linked table occupies `0x745818..0x7459fc` with the same 121 pointer
    slots. Like previous modules, `.CRT$XCU` is linker/CRT bookkeeping, not a data row.

## Reconstructed source shapes

- `src/decls.h`: the five BSS helper types `GPoint`, `GRect`, `GBytes`, `GFlag`; the
  four-byte `Tech` class with inline default/int constructors, `get()` and `operator==`; and
  `techEffectEntry_t { int tech; int effects[35]; }`.
- `UTechEffects.cpp`:
  - `Tech techNone` (zero-initialized object, emits the 11-byte first tiny initializer) and
    `Tech tech0..tech113` in table row order, each with the exact 32-bit tech id computed by
    its inline constructor (all 114 ids distinct).
  - `int *GetEffectArray(Tech tech)`: scans all 114 entries with `result = 0` and
    `result = techValues[i].effects` on each match (no early return), returning `result`.
    This produces the exact 33-byte target loop (`ecx` starts at `&techValues[0].effects`,
    `cmp [ecx-4], edx`, stride 0x90, end `0x764d74`).
  - `techEffectEntry_t techValues[114] = { { techN.get(), { 35 effect values } }, ... };`
    The 35 values are 3..9 (mostly 5); this aggregate initializer emits the 21,983-byte
    straight-line initializer with 114 Tech loads and 4,104 dword stores, exact outside
    relocations.
  - Five file-scope `GPoint gPoint1,gPoint2; GRect gRect1,gRect2; GFlag gFlag;` at the end
    of the unit produce the five G* initializers after the huge initializer.
- `host.cpp`: minimal link driver (`main` calling `GetEffectArray(Tech(0))`) only; no
  candidate code.

## Files

Module tree (`.local/m5/modules/utecheffects/`):
- `src/decls.h`, `src/UTechEffects.cpp`, `src/host.cpp`
- `compile.sh`, `build.sh` — isolated `D:\ute` staging (`D:\ute\tmp` temp), VC 5.0 SP3
  `/nologo /W3 /GX /MT /c /O2 /Ob2`; host link `/NOLOGO /INCREMENTAL:YES /MAP:host.map
  /OUT:host.exe UTechEffects.obj host.obj nafxcw.lib winmm.lib user32.lib gdi32.lib
  comdlg32.lib winspool.lib advapi32.lib shell32.lib comctl32.lib ole32.lib`.
- `members.py`, `members.json` — 123-row member table (120 initializer functions incl. 115
  tiny + 5 G*, 1 wrapper, 1 map function, 1 huge table initializer; 0 file-backed data rows).
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`UTechEffects.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, `cl.log`, `cl3.log`,
  `link.log`).

Evidence (`.local/evidence/modules/`):
- `ute-a.json`, `ute-a-public.json`, `reports-ute-a/` (123 linked reports)
- `ute-b.json`, `ute-b-public.json`, `reports-ute-b/` (123 linked reports)
- `input_audit_ute_private.json`, `input_audit_ute_public.json`

## Member table (123 code rows, 0 data rows)

| # | symbol | target entry | size | object outside relocs / unmasked / reloc sites | linked result |
|---|--------|--------------|------|-----------------------------------------------|---------------|
| 1 | `_$E2` | 0x0062b5f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 2 | `_$E5` | 0x0062b610 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 3 | `_$E8` | 0x0062b630 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 4 | `_$E11` | 0x0062b650 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 5 | `_$E14` | 0x0062b670 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 6 | `_$E17` | 0x0062b690 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 7 | `_$E20` | 0x0062b6b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 8 | `_$E23` | 0x0062b6d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 9 | `_$E26` | 0x0062b6f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 10 | `_$E29` | 0x0062b710 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 11 | `_$E32` | 0x0062b730 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 12 | `_$E35` | 0x0062b750 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 13 | `_$E38` | 0x0062b770 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 14 | `_$E41` | 0x0062b790 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 15 | `_$E44` | 0x0062b7b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 16 | `_$E47` | 0x0062b7d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 17 | `_$E50` | 0x0062b7f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 18 | `_$E53` | 0x0062b810 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 19 | `_$E56` | 0x0062b830 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 20 | `_$E59` | 0x0062b850 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 21 | `_$E62` | 0x0062b870 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 22 | `_$E65` | 0x0062b890 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 23 | `_$E68` | 0x0062b8b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 24 | `_$E71` | 0x0062b8d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 25 | `_$E74` | 0x0062b8f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 26 | `_$E77` | 0x0062b910 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 27 | `_$E80` | 0x0062b930 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 28 | `_$E83` | 0x0062b950 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 29 | `_$E86` | 0x0062b970 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 30 | `_$E89` | 0x0062b990 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 31 | `_$E92` | 0x0062b9b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 32 | `_$E95` | 0x0062b9d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 33 | `_$E98` | 0x0062b9f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 34 | `_$E101` | 0x0062ba10 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 35 | `_$E104` | 0x0062ba30 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 36 | `_$E107` | 0x0062ba50 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 37 | `_$E110` | 0x0062ba70 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 38 | `_$E113` | 0x0062ba90 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 39 | `_$E116` | 0x0062bab0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 40 | `_$E119` | 0x0062bad0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 41 | `_$E122` | 0x0062baf0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 42 | `_$E125` | 0x0062bb10 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 43 | `_$E128` | 0x0062bb30 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 44 | `_$E131` | 0x0062bb50 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 45 | `_$E134` | 0x0062bb70 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 46 | `_$E137` | 0x0062bb90 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 47 | `_$E140` | 0x0062bbb0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 48 | `_$E143` | 0x0062bbd0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 49 | `_$E146` | 0x0062bbf0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 50 | `_$E149` | 0x0062bc10 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 51 | `_$E152` | 0x0062bc30 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 52 | `_$E155` | 0x0062bc50 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 53 | `_$E158` | 0x0062bc70 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 54 | `_$E161` | 0x0062bc90 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 55 | `_$E164` | 0x0062bcb0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 56 | `_$E167` | 0x0062bcd0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 57 | `_$E170` | 0x0062bcf0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 58 | `_$E173` | 0x0062bd10 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 59 | `_$E176` | 0x0062bd30 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 60 | `_$E179` | 0x0062bd50 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 61 | `_$E182` | 0x0062bd70 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 62 | `_$E185` | 0x0062bd90 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 63 | `_$E188` | 0x0062bdb0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 64 | `_$E191` | 0x0062bdd0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 65 | `_$E194` | 0x0062bdf0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 66 | `_$E197` | 0x0062be10 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 67 | `_$E200` | 0x0062be30 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 68 | `_$E203` | 0x0062be50 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 69 | `_$E206` | 0x0062be70 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 70 | `_$E209` | 0x0062be90 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 71 | `_$E212` | 0x0062beb0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 72 | `_$E215` | 0x0062bed0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 73 | `_$E218` | 0x0062bef0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 74 | `_$E221` | 0x0062bf10 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 75 | `_$E224` | 0x0062bf30 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 76 | `_$E227` | 0x0062bf50 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 77 | `_$E230` | 0x0062bf70 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 78 | `_$E233` | 0x0062bf90 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 79 | `_$E236` | 0x0062bfb0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 80 | `_$E239` | 0x0062bfd0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 81 | `_$E242` | 0x0062bff0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 82 | `_$E245` | 0x0062c010 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 83 | `_$E248` | 0x0062c030 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 84 | `_$E251` | 0x0062c050 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 85 | `_$E254` | 0x0062c070 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 86 | `_$E257` | 0x0062c090 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 87 | `_$E260` | 0x0062c0b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 3 |
| 88 | `_$E263` | 0x0062c0d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 89 | `_$E266` | 0x0062c0f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 90 | `_$E269` | 0x0062c110 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 91 | `_$E272` | 0x0062c130 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 92 | `_$E275` | 0x0062c150 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 93 | `_$E278` | 0x0062c170 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 94 | `_$E281` | 0x0062c190 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 95 | `_$E284` | 0x0062c1b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 96 | `_$E287` | 0x0062c1d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 97 | `_$E290` | 0x0062c1f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 98 | `_$E293` | 0x0062c210 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 99 | `_$E296` | 0x0062c230 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 100 | `_$E299` | 0x0062c250 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 101 | `_$E302` | 0x0062c270 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 102 | `_$E305` | 0x0062c290 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 103 | `_$E308` | 0x0062c2b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 104 | `_$E311` | 0x0062c2d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 105 | `_$E314` | 0x0062c2f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 106 | `_$E317` | 0x0062c310 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 107 | `_$E320` | 0x0062c330 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 108 | `_$E323` | 0x0062c350 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 109 | `_$E326` | 0x0062c370 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 110 | `_$E329` | 0x0062c390 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 111 | `_$E332` | 0x0062c3b0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 112 | `_$E335` | 0x0062c3d0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 113 | `_$E338` | 0x0062c3f0 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 114 | `_$E341` | 0x0062c410 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 115 | `_$E344` | 0x0062c430 | 11 | yes, 7/7, 4 (1 sites) | non-exact; first diff 2 |
| 116 | `?GetEffectArray@@YAPAHVTech@@@Z` | 0x0062c450 | 33 | yes, 25/25, 8 (2 sites) | non-exact; first diff 7 |
| 117 | `_$E347` | 0x0062c490 | 5 | yes, 1/1, 4 (1 sites) | **exact** 5 B (16 B padded) |
| 118 | `_$E346` | 0x0062c4b0 | 21983 | yes, 5111/5111, 16872 (4218 sites) | non-exact; first diff 1 |
| 119 | `_$E350` | 0x00633010 | 13 | yes, 5/5, 8 (2 sites) | non-exact; first diff 3 |
| 120 | `_$E353` | 0x00633030 | 13 | yes, 5/5, 8 (2 sites) | non-exact; first diff 3 |
| 121 | `_$E356` | 0x00633050 | 23 | yes, 7/7, 16 (4 sites) | non-exact; first diff 3 |
| 122 | `_$E359` | 0x00633080 | 23 | yes, 7/7, 16 (4 sites) | non-exact; first diff 3 |
| 123 | `_$E362` | 0x006330b0 | 30 | yes, 26/26, 4 (1 sites) | non-exact; first diff 24 |


## Evidence summary (`module_evidence.py --pad 16`)

Both builds produce identical counts; target SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (4,024,320 B).

- Functions (123): object compared 123/123, missing 0, raw exact 0, exact outside
  relocations **123/123**, bytes compared 5,992, bytes equal 5,992, relocation bytes 17,396
  (4,349 sites: 4,218 for the table initializer, 2/8 B for GetEffectArray, 1/4 B wrapper,
  115 sites/460 B tiny initializers, 13 sites/52 B G* initializers).
- Linked functions: compared 123/123, missing 0, exact 1 (`_$E347`, 5 B wrapper; its
  padding is 16 B exact via `exact_with_padding`), 0 other exact (all other linked rows
  contain host absolute-address relocations, expected host-link effect; first differences
  listed in the member table).
- Gaps: compared 1, exact 1 (16 B after `_$E347`), layout_differences 0, exact_bytes 16.
- Data: none (0 data rows; all unit data is BSS/CRT bookkeeping as explained above).
- Identity digest (same both builds): `9ab0f0ebb9c5ec221ce8737ff1bdd9a27e276511fd8747afc34be95b537dad6e`.
  Build-a object `d693eb4a9041ed2f79430ff0fcec66d86398074539c673487cb8baec038abba1`,
  image `d69a4fb2d2f1df95ffe646280de5116747294c3d986ef89c0a45dfcbd831b32b`.
  Build-b object `a64911f01ade000b6bc3b5a8beb5b60aa2cdc907be84a7bff6a3f25b5fbbc97c`,
  image `a66fba1f30c8b555c3481fa59b5cc4f8983a1c7a8c48be79b9ef94f7e308600c`.

## Two-build agreement

Builds were run sequentially with `/O2 /Ob2`, tags `ute-a` and `ute-b` 4 seconds apart, in
isolated `D:\ute` staging (`D:\ute\tmp`), into clean output directories and copied to
`build-a/` and `build-b/`.

| file | size | build-a SHA-256 | build-b SHA-256 |
|------|------|-----------------|-----------------|
| `UTechEffects.obj` | 101,790 | `d693eb4a9041ed2f79430ff0fcec66d86398074539c673487cb8baec038abba1` | `a64911f01ade000b6bc3b5a8beb5b60aa2cdc907be84a7bff6a3f25b5fbbc97c` |
| `host.obj` | 464 | `cf23b268a7b882c1bde920801f9de07001d813efaa89f861a14efe7079d90442` | `7ce061c11047f1392ed0ca9e6cda05b8dca10eafdc45ae612a67f8ba1b8f0d2e` |
| `host.exe` | 90,624 | `d69a4fb2d2f1df95ffe646280de5116747294c3d986ef89c0a45dfcbd831b32b` | `a66fba1f30c8b555c3481fa59b5cc4f8983a1c7a8c48be79b9ef94f7e308600c` |
| `host.map` | 36,384 | `f3487e20da58add8aa7a38c5e70235da4f26f0fc3d6cbddf06c4323338534a94` | `ac864c748a410d20fdd4bf8bd5e33b16012b2f3a8f762dad42221f76d0429c19` |

Byte comparison: `UTechEffects.obj` and `host.obj` differ only at byte 4 (COFF timestamp);
`host.exe` differs only at byte 184 (PE timestamp); `host.map` differs only at timestamp
text offsets 29, 30, 50, 51; `cl.log`, `cl3.log`, `link.log` are identical. `host.ilk`
differs at six bytes (incremental-linker state/timestamps) with the same size.

## Input audit

`tools/input_audit.py` over `.local/m5/modules/utecheffects/src` with the pinned target
searched: 3 source files, 310 lines, 0 binary inputs, 0 placeholder marker lines, 1 empty
body (`GBytes() {}` in `decls.h`), 0 constant-return bodies, 0 byte arrays, 0 hex string
literals, 114 numeric arrays (the 114 effect rows, decimal values 3..9; not byte arrays and
not copied sequences), 0 inline assembly lines, 0 sequences/bytes found in the reference,
0 string literals. Per file:
- `src/UTechEffects.cpp`: 253 lines, 0 markers, 0 empty bodies, 114 numeric arrays, 0
  strings.
- `src/decls.h`: 47 lines, 0 markers, 1 empty body, 0 numeric arrays, 0 strings.
- `src/host.cpp`: 10 lines, 0 markers, 0 empty bodies, 0 strings.

Audit files: `.local/evidence/modules/input_audit_ute_private.json` and
`.local/evidence/modules/input_audit_ute_public.json`.

## Ledger expectation

Expected coverage rows (123 code rows, 0 file-backed data rows; all 115 tiny initializers,
the 5 G* initializers, the 5-byte initializer wrapper, the huge initializer and the map
function are object members):

```
function 0x0062b5f0 11    _$E2
function 0x0062b610 11    _$E5
function 0x0062b630 11    _$E8
function 0x0062b650 11    _$E11
function 0x0062b670 11    _$E14
function 0x0062b690 11    _$E17
function 0x0062b6b0 11    _$E20
function 0x0062b6d0 11    _$E23
function 0x0062b6f0 11    _$E26
function 0x0062b710 11    _$E29
function 0x0062b730 11    _$E32
function 0x0062b750 11    _$E35
function 0x0062b770 11    _$E38
function 0x0062b790 11    _$E41
function 0x0062b7b0 11    _$E44
function 0x0062b7d0 11    _$E47
function 0x0062b7f0 11    _$E50
function 0x0062b810 11    _$E53
function 0x0062b830 11    _$E56
function 0x0062b850 11    _$E59
function 0x0062b870 11    _$E62
function 0x0062b890 11    _$E65
function 0x0062b8b0 11    _$E68
function 0x0062b8d0 11    _$E71
function 0x0062b8f0 11    _$E74
function 0x0062b910 11    _$E77
function 0x0062b930 11    _$E80
function 0x0062b950 11    _$E83
function 0x0062b970 11    _$E86
function 0x0062b990 11    _$E89
function 0x0062b9b0 11    _$E92
function 0x0062b9d0 11    _$E95
function 0x0062b9f0 11    _$E98
function 0x0062ba10 11    _$E101
function 0x0062ba30 11    _$E104
function 0x0062ba50 11    _$E107
function 0x0062ba70 11    _$E110
function 0x0062ba90 11    _$E113
function 0x0062bab0 11    _$E116
function 0x0062bad0 11    _$E119
function 0x0062baf0 11    _$E122
function 0x0062bb10 11    _$E125
function 0x0062bb30 11    _$E128
function 0x0062bb50 11    _$E131
function 0x0062bb70 11    _$E134
function 0x0062bb90 11    _$E137
function 0x0062bbb0 11    _$E140
function 0x0062bbd0 11    _$E143
function 0x0062bbf0 11    _$E146
function 0x0062bc10 11    _$E149
function 0x0062bc30 11    _$E152
function 0x0062bc50 11    _$E155
function 0x0062bc70 11    _$E158
function 0x0062bc90 11    _$E161
function 0x0062bcb0 11    _$E164
function 0x0062bcd0 11    _$E167
function 0x0062bcf0 11    _$E170
function 0x0062bd10 11    _$E173
function 0x0062bd30 11    _$E176
function 0x0062bd50 11    _$E179
function 0x0062bd70 11    _$E182
function 0x0062bd90 11    _$E185
function 0x0062bdb0 11    _$E188
function 0x0062bdd0 11    _$E191
function 0x0062bdf0 11    _$E194
function 0x0062be10 11    _$E197
function 0x0062be30 11    _$E200
function 0x0062be50 11    _$E203
function 0x0062be70 11    _$E206
function 0x0062be90 11    _$E209
function 0x0062beb0 11    _$E212
function 0x0062bed0 11    _$E215
function 0x0062bef0 11    _$E218
function 0x0062bf10 11    _$E221
function 0x0062bf30 11    _$E224
function 0x0062bf50 11    _$E227
function 0x0062bf70 11    _$E230
function 0x0062bf90 11    _$E233
function 0x0062bfb0 11    _$E236
function 0x0062bfd0 11    _$E239
function 0x0062bff0 11    _$E242
function 0x0062c010 11    _$E245
function 0x0062c030 11    _$E248
function 0x0062c050 11    _$E251
function 0x0062c070 11    _$E254
function 0x0062c090 11    _$E257
function 0x0062c0b0 11    _$E260
function 0x0062c0d0 11    _$E263
function 0x0062c0f0 11    _$E266
function 0x0062c110 11    _$E269
function 0x0062c130 11    _$E272
function 0x0062c150 11    _$E275
function 0x0062c170 11    _$E278
function 0x0062c190 11    _$E281
function 0x0062c1b0 11    _$E284
function 0x0062c1d0 11    _$E287
function 0x0062c1f0 11    _$E290
function 0x0062c210 11    _$E293
function 0x0062c230 11    _$E296
function 0x0062c250 11    _$E299
function 0x0062c270 11    _$E302
function 0x0062c290 11    _$E305
function 0x0062c2b0 11    _$E308
function 0x0062c2d0 11    _$E311
function 0x0062c2f0 11    _$E314
function 0x0062c310 11    _$E317
function 0x0062c330 11    _$E320
function 0x0062c350 11    _$E323
function 0x0062c370 11    _$E326
function 0x0062c390 11    _$E329
function 0x0062c3b0 11    _$E332
function 0x0062c3d0 11    _$E335
function 0x0062c3f0 11    _$E338
function 0x0062c410 11    _$E341
function 0x0062c430 11    _$E344
function 0x0062c450 33    ?GetEffectArray@@YAPAHVTech@@@Z
function 0x0062c490 5     _$E347
function 0x0062c4b0 21983 _$E346
function 0x00633010 13    _$E350
function 0x00633030 13    _$E353
function 0x00633050 23    _$E356
function 0x00633080 23    _$E359
function 0x006330b0 30    _$E362
```

Expected status: **complete**. All 123 code members are exact outside relocation sites in
the compiler object (0 missing); `?techValues@@3PAUtechEffectEntry_t@@A` and all private
globals are BSS objects with no target file-backed bytes, so they are accounted in the
placement/source notes rather than as data rows.

## Unresolved mismatches

None in the object scope: 123/123 code members exact outside relocation sites; both builds
identical apart from COFF/PE/map timestamps and incremental `.ilk` state. Linked residuals
are the expected host-link effects: only the 5-byte relocation-free-displacement wrapper
`_$E347` and its 16-byte padding are raw exact in the host link; all other linked code
contains host absolute addresses/call relocations. The real target placement is
`0x62b5f0..0x6330ce` (not the `units.py` 0x60 collision at `0x61d230`); the 0x1580-byte CC
filler after the large initializer is reproduced identically by the host link.
