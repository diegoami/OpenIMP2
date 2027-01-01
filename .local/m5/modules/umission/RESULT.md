# UMission.obj module result (private, partial)

**Status: partial (two functions), complete data.** The module source builds and links
against the host, all 108 target code functions and all 9 file-backed data rows are
represented, and all 9 data rows match the target. **106/108** code functions are
byte-identical to the target outside the compiler object's relocation sites. The
local float/double constants pool is an exact 56/56-byte match. Round 45 retracted
the relocation-masked Free-call `CreateMission` close. Round 46 re-spelled the
TScattered root-construction call as an explicit qualified constructor call to the
REAL `??0TObject@@QAE@XZ` (the retraction's honesty standard now satisfied),
improving `CreateMission` to **619/707** (built 860 vs the target's 854 — VC5's
explicit-ctor-call expansion emits the inlined vptr store before the call).
`WhatIfBestUnit` remains **1640/1661**. Object totals are **3823/3932** unmasked
bytes, data bytes are **77/77**, and canonical r53 builds a/b agree outside their
timestamp bytes.

## Round 45 (honest constructor retraction + external allocator perturbation search)

**The round-6 `CreateMission` close is RETRACTED.** The masked relocation at `+2f0`
was `?Free@TObject@@UAEXXZ`, while the target calls `??0TObject@@QAE@XZ`, whose body
stores TObject's own vptr. A relocation-masked `call` to an arbitrary callee is not a
valid byte closure. The inline Free-call body was removed and the out-of-line empty
`TZoneObj::TZoneObj()` definition in `host.cpp` was restored. The honest baseline and
final state is therefore **106/108** members and **3802/3935** unmasked bytes, not
107/108 and 3914/3935. The earlier 107/108 ceiling statements below are historical
and superseded by this correction.

The final `call_targets.py` check reads `+2f1 -> ??0TZoneObj@@QAE@XZ`: the callee is a
constructor, but its subobject remains at `+0x40`, so the addressing is still the
honest 598/710 form. No `CreateMission` improvement is banked in this round.

### Final member metrics

| member | object equal/compared | linked first difference | linked differing bytes | verdict |
|---|---:|---:|---:|---|
| `?CreateMission@TMission@@SAPAV1@FW4eMissionType@@JPAVTZone@@J@Z` | 598/710 | 10 | 212 | honest partial; constructor at `+2f1` |
| `?WhatIfBestUnit@TMission@@SADHPAHPAPAVTMilitaryUnit@@0PAPAVTShip@@0PAD30PAXPAM@Z` | 1640/1661 | 16 | 177 | unchanged; 21 stack-slot bytes |

### Constructor/layout wall

Reversing the base order changes construction order (599/710); a real `TZoneObj`
member shifts the mission fields (597/710); a named zero-width bit-field is rejected
by VC5 (`C2149`); static members do not affect empty-base placement; single-chain and
virtual inheritance forms change the layout or collapse the match; and moving the
TObject constructor out of line, or changing its definition position, flips WI and/or
breaks other exact members. No tested form puts the constructor's subobject at offset
zero while preserving the mission layout.

### WI perturbation result

Complete types, enums/unions and pre-WI helper definitions all select the same lower
1260/1661 variant. Forward declarations, typedef-only declarations, function
prototypes, static variables, member declarations and post-WI additions are neutral.
Moving existing functions selects only the same 1640 or 1260 variants. The guarded
neutral-perturbation × local-change matrix found no forward direction. One apparent
710/1640 result was rejected when `call_targets.py` identified the Free callee; the
matrix was rerun with source-identity checks around every build and completed with no
races and no forward result. No WI perturbation improved 1640/1661.

### Full perturbation table A — external declarations/helpers (pre-correction)

† The `CreateMission` values in this first table were measured while the retracted
Free-call shape was present. They are retained only to document the WI flip map; none
of those 710/710 rows is a valid constructor close. `fd/db` is the linked report's
first difference and differing-byte count.

| perturbation | `CreateMission` eq/compared; fd/db | `WhatIfBestUnit` eq/compared; fd/db |
|---|---:|---:|
| `baseline` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `type_h_after_include` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_before_enum` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_before_tobject` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_before_tmission` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_before_navy` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_end` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `forward_struct_h` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `typedef_h` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `enum_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_cpp_top` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_cpp_before_wi` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_cpp_after_wi` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `static_var_cpp_top` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `static_const_cpp_top` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `extern_var_cpp_top` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `helper_cpp_top` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `helper_cpp_before_create` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `helper_cpp_before_wi` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `helper_cpp_after_wi` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `static_inline_helper_before_wi` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `nonstatic_helper_before_wi` | 710/710; 10/98 † | 1260/1661; 16/563 |
| `two_helpers_before_after` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `two_helpers_before_wi` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `two_types_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_plus_helper_wi` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_plus_static_var` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `helper_wi_plus_maxmod_first` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_plus_maxmod_first` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `helper_wi_plus_bestindex_early` | 710/710; 9/99 † | 1159/1661; 16/668 |
| `type_h_plus_bestindex_early` | 710/710; 9/99 † | 1159/1661; 16/668 |
| `helper_wi_plus_remove_mod` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `type_h_plus_remove_mod` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `fn_prototype_static_top` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `fn_prototype_extern_top` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `fn_prototype_static_before_wi` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `fn_proto_static_def_after` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `fn_proto_extern_def_after` | 710/710; 10/98 † | 1640/1661; 16/177 |
| `fn_ptr_typedef_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `template_type_h` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `union_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `ctor_type_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `inline_ctor_type_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `namespace_type_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `macro_only_h` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `include_stddef_h` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `include_string_h` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `member_tobject` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `member_tmission` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `static_member_tmission` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `static_data_tmission` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `enum_inside_tmission` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `typedef_inside_tmission` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `nested_forward_tmission` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `member_zoneobj` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `ctor_decl_tmission_int` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `ctor_decl_navy_int` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `both_ctor_declarations` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `remove_unused_shipx` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `remove_unused_unitx` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `remove_both_unused_x` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `remove_duplicate_catalog_fwd` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `move_unused_shipx` | 710/710; 9/99 † | 1640/1661; 16/176 |
| `remove_tobject_ctors` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `remove_tobject_ctors_helper_after` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `prototype_plus_type_h` | 710/710; 9/99 † | 1260/1661; 16/562 |
| `member_plus_type_h` | 710/710; 9/99 † | 1260/1661; 16/562 |

### Full perturbation table B — constructor and layout forms (honest baseline)

| perturbation | `CreateMission` eq/compared; fd/db | `WhatIfBestUnit` eq/compared; fd/db |
|---|---:|---:|
| `cm_reverse_base_order` | 599/710; 9/216 | 1640/1661; 16/177 |
| `cm_zone_int_member` | 597/710; 10/213 | 1640/1661; 16/177 |
| `cm_zone_zero_bitfield` | build failed | build failed |
| `cm_zone_static_member` | 598/710; 10/212 | 1640/1661; 16/177 |
| `cm_zone_derives_tobject` | build failed | build failed |
| `cm_zone_virtual_tobject` | build failed | build failed |
| `cm_zone_derives_navy_single` | 39/682; 10/806 | 1260/1661; 16/563 |
| `cm_scattered_virtual_zone` | 597/709; 10/212 | 1260/1661; 16/563 |
| `cm_scattered_virtual_navy` | 28/718; 0/820 | 1260/1661; 16/554 |
| `cm_remove_zone_base` | 55/698; 9/790 | 1640/1661; 16/177 |
| `cm_tobject_default_out_of_line` | 463/706; 9/356 | 1260/1661; 16/563 |
| `tobject_inline_top` | build failed | build failed |
| `tobject_inline_after_default_mission` | build failed | build failed |
| `tobject_inline_before_create` | build failed | build failed |
| `tobject_inline_after_create` | build failed | build failed |
| `tobject_inline_before_wi` | build failed | build failed |
| `tobject_inline_after_wi` | build failed | build failed |
| `tobject_noninline_before_create` | 598/710; 9/213 | 1260/1661; 16/563 |
| `tobject_noninline_after_create` | 598/710; 9/213 | 1260/1661; 16/563 |
| `tobject_noninline_after_wi` | 598/710; 9/213 | 1260/1661; 16/561 |
| `tobject_remove_copy_only` | 598/710; 10/212 | 1640/1661; 16/177 |
| `tobject_copy_out_of_line` | 598/710; 9/213 | 1260/1661; 16/561 |
| `tobject_inline_top_hostdef` | 598/710; 9/213 | 1260/1661; 16/561 |
| `tobject_inline_after_mission_hostdef` | 598/710; 9/213 | 1260/1661; 16/561 |
| `tobject_inline_before_create_hostdef` | 598/710; 9/213 | 1260/1661; 16/561 |
| `tobject_inline_after_create_hostdef` | 598/710; 9/213 | 1260/1661; 16/561 |
| `tobject_inline_before_wi_hostdef` | 598/710; 9/213 | 1260/1661; 16/561 |
| `tobject_inline_after_wi_hostdef` | 598/710; 9/213 | 1260/1661; 16/561 |

### Full perturbation table C — whole-function definition moves (honest baseline)

| perturbation | `CreateMission` eq/compared; fd/db | `WhatIfBestUnit` eq/compared; fd/db |
|---|---:|---:|
| `move_wi_before_vulnerable` | build failed | build failed |
| `move_wi_before_find` | 598/710; 10/212 | 1260/1661; 16/561 |
| `move_wi_before_write` | 598/710; 10/212 | 1640/1661; 16/173 |
| `move_wi_before_create` | 598/710; 10/211 | 1640/1661; 16/177 |
| `move_wi_after_efficiency` | 598/710; 10/212 | 1260/1661; 16/563 |
| `move_wi_after_compare1` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_wi_after_compare2` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_wi_to_end` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_vulnerable_after_wi` | 598/710; 10/212 | 1260/1661; 16/563 |
| `move_nextgp_after_wi` | 598/710; 10/212 | 1260/1661; 16/563 |
| `move_both_provinces_after_wi` | 598/710; 10/212 | 1260/1661; 16/563 |
| `move_find_after_wi` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_write_read_after_wi` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_imission_after_wi` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_create_after_wi` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_efficiency_before_wi` | 598/710; 10/212 | 1260/1661; 16/563 |
| `move_compare1_before_wi` | build failed | build failed |
| `move_both_compares_before_wi` | build failed | build failed |
| `move_navy_default_before_wi` | 598/710; 10/212 | 1260/1661; 16/563 |
| `move_mission_default_after_wi` | 598/710; 10/212 | 1640/1661; 16/177 |

### Full perturbation table D — neutral perturbation × local change (honest, source-guarded)

| perturbation | `CreateMission` eq/compared; fd/db | `WhatIfBestUnit` eq/compared; fd/db |
|---|---:|---:|
| `fn_prototype__maxmod_first` | build failed | build failed |
| `fn_prototype__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `fn_prototype__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `forward_struct__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `forward_struct__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `forward_struct__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `helper_after_wi__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `helper_after_wi__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `helper_after_wi__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `member_tmission__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `member_tmission__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `member_tmission__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_find_after_wi__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_find_after_wi__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `move_find_after_wi__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_wi_after_compare1__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_wi_after_compare1__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/282 |
| `move_wi_after_compare1__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `move_wi_before_write__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/173 |
| `move_wi_before_write__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/279 |
| `move_wi_before_write__dualinit` | 598/710; 10/212 | 1640/1661; 16/173 |
| `remove_copy_only__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `remove_copy_only__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `remove_copy_only__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `remove_unused_x__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `remove_unused_x__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `remove_unused_x__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `static_data_tmission__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `static_data_tmission__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `static_data_tmission__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `static_var__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `static_var__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `static_var__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `template_type__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `template_type__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `template_type__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `type_after_wi__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `type_after_wi__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `type_after_wi__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |
| `typedef__maxmod_first` | 598/710; 10/212 | 1640/1661; 16/177 |
| `typedef__bestindex_early` | 598/710; 10/212 | 1539/1661; 16/283 |
| `typedef__dualinit` | 598/710; 10/212 | 1640/1661; 16/177 |

Raw machine-readable rows are in `/tmp/opencode/umsn_r2_results.json`,
`umsn_r2_cm_results.json`, `umsn_r2_move_results.json`, and
`umsn_r2_neutral_matrix_results.json`.

### Canonical r2 verification

- Object: **106/108 exact outside relocations**, **3802/3935** unmasked bytes.
- Data: 2/9 exact, 3/9 exact outside relocations, **77/77** bytes.
- `a==b` outside the COFF/PE timestamp bytes; each object has one raw timestamp-byte
  difference and each executable has one PE timestamp-byte difference.
- Input audit: clean (0 inline asm, byte arrays, hex strings, copied sequences or
  strings; 3 sources, 1028 lines).
- Final drift check: **OK**.

## Round 41 (inventory of the last residual, `WhatIfBestUnit`; the 21 bytes are one allocator tie-break)

**Three checks first (a module switch).** The **drift check** passes (`umission UMission.obj OK` ✓ — the source on disk still compiles to the canonical `build-a` object with the canonical flags `/O2 /Ob2` ✓); the **build-flag trap** was avoided by passing `/O2 /Ob2` explicitly to `build.sh` ✓ (a plain `./build.sh <tag>` compiles with a frame pointer and makes every member differ ✓); and the **stale-evidence check** shows the stored `umsn-a.json` is **identical** to a fresh `module_evidence.py` run ✓ (107/108 exact, 3,914/3,935 unmasked bytes, 74 raw exact, 596 relocation bytes, 0 missing ✓ — not stale ✓).

### ⚠ The drift check's verdict here can be spoiled by a compile racing an edit (VC5 itself is deterministic)

**Corrected measurement (round 42):** the main session compiled the **unchanged** source three consecutive times with the canonical flags and got **three byte-identical objects**, all matching the canonical `build-a/UMission.obj` **exactly** (0 bytes differ ✓, 47,525 bytes each ✓), and the drift check reported **OK three times in a row** ✓. **⇒ VC5 IS DETERMINISTIC HERE ✓.** The 444-byte difference seen in round 41 was a **source edit racing the staging copy**: `build.sh` copies the module's sources into `/mnt/c/Temp/openimp2/src-d/umsn/` and compiles from there, so a compile started while a restore was in flight sees a **mixed source** ✓.

**The rule that survives ✓:** run the drift check **TWICE** before believing a DRIFT verdict ✓, and **restore the snapshot BEFORE compiling, never during** ✓. The stored evidence is **not** stale ✓ — a fresh `module_evidence.py` run is identical to it ✓ (107/108 exact, 3,914/3,935 ✓).


### The frame/local inventory of `WhatIfBestUnit`

| item | target | candidate |
|---|---|---|
| frame | `sub esp, 0x44` → **identical** | `sub esp, 0x44` ✓ |
| register saves | `push ebx; push ebp; mov ebp,[esp+0x50]; push esi; push edi` ✓ | identical ✓ |
| `EBP` | the first argument (`gp`) ✓ | identical ✓ |
| slot `+0x18` | **`maxMod`** | `bestIndex` ✗ (swapped) |
| slot `+0x1c` | **`bestIndex`** | `maxMod` ✗ (swapped) |
| slot `+0x24` | an int temporary (`mov [esp+0x24],eax` / `fild dword ptr [esp+0x24]`) ✓ | identical ✓ |
| slot `+0x2c` | the `weights` array's base (`lea edi,[esp+0x2c]`, 10 floats used inside a 6-float frame area) ✓ | identical ✓ |
| slots `+0x00 … +0x17` | the other locals (`count`, `best`, `limit`, `sum`, `val`, `start`, `needs2`, …) ✓ | identical ✓ |
| argument slots | `+0x04` … the eleven parameters above the frame ✓ | identical ✓ |
| compare widths | `cmp eax,-1` (32-bit), `cdq`/`idiv ecx` (32-bit), `and eax,3`, `fsubr qword ptr [0x7049a0]` (64-bit constant), `fild dword ptr [esp+0x24]` (32-bit load) ✓ | identical ✓ |

### The instruction streams

`/tmp/opencode/probe_umsn_wi_target.txt` vs `/tmp/opencode/probe_umsn_wi_cand.txt` (via `/tmp/opencode/hunt_streams.py`): **586 instructions on both sides**, and the streams **stay a fixed distance apart** (every block delta is 0 ✓) — the divergence is *not* a missing or extra instruction ✓ but a **stack displacement**: 21 instructions read or write `maxMod`/`bestIndex` at the swapped homes, plus the branch/address smear that follows ✓. Everything else (the relocation-masked calls, the global loads and the jump targets) is identical ✓.

So the residual is exactly **one allocator tie-break**: VC5 gives the two spilled `int` locals the opposite slots from the target's, with every instruction byte and every narrowing width already equal ✓.

### Levers re-measured here (each reverted, the shipped form held exact)

| lever | result |
|---|---|
| swapping the `maxMod`/`bestIndex` **declarations** | byte-neutral (3,914 → 3,914, the member unchanged at 1,640/1,661) — VC5's slot choice is not by declaration order |
| moving the `bestIndex = -1` store **before** the weights loop (changing the spill order) | **1,640 → 1,539 (−101)** — the target's store order is already right (maxMod's zero first, bestIndex's `-1` later) ✓ |
| the named-global-local shape (`TSimMgr *sim = gSimMgr;` used immediately before the member assignment, at all three sites together) | measured on **UStatusViews** in the previous round: **1,622 → 1,467** — the lever's direction is member-specific ✓ and it is not universal ✓ |

**The wall, restated.** The 21 bytes are not a source-shape problem in the ordinary sense: the streams are instruction-for-instruction identical, the frame is the same size, and only the *choice* of two spill slots differs. To move them, one has to change what VC5 decides to spill and in which order — the levers that change the *set* of spilled values (aggregates, address-taken locals) enlarge the frame and were measured worse ✓, and the levers that change the *order* (moving an assignment) were measured worse ✓. The remaining untried shapes are the load-scheduling family (a `volatile` read of `maxMod` that cannot be hoisted or CSE'd, forcing the spill at a different point ✓) and the OUT-OF-LINE CALLEE check ✓.


## Round 42 (four shapes tried on the last residual; `WhatIfBestUnit` stays 1640/1661 — the module is still 107/108)

The round-41 section's drift-check correction has been applied ✓ (VC5 **is** deterministic here ✓ — three identical compiles matched the canonical object ✓ — the real hazard is a compile **racing an edit** through the staging copy ✓).

**The four shapes, each one build, each reverted** (object total 3,914 → the shipped value ✓ in every case that was kept; the exact-member count stayed 107/123 ✓ throughout ✓):

| shape | member window (eq/compared, first difference) | object total | verdict |
|---|---|---|---|
| **4. the aggregate with the SWAPPED member order** (`struct { int maxMod; int bestIndex; } pair;`) | 1,640/1,661, fd 32 — **byte-identical to the shipped build** ✓ | 3,914 (0) | the aggregate is a **no-op** ✓ — VC5 decomposed it back into two separate spills ✓, so the member order is not the lever here ✓ |
| **1. the load-scheduling family**: `volatile int maxMod` | 1,260/1,661, fd 32 | 3,534 (−380) | rejected — a volatile read forces the spill at every use ✓ and the whole tail misaligns ✓ |
| **2. the out-of-line callee check**: `#pragma auto_inline(off)` around the member | 1,260/1,661, fd 32 | 3,534 (−380) | rejected — and the diagnosis is now known ✓: the module's shipped source **already carries one** `#pragma auto_inline(off)` around this member ✓ (it is in the round-42 snapshot ✓), so the experiment added a **second** one ✓ and turned off the inlining of the `cat` helper ✓ — the very thing the earlier rounds measured as load-bearing ✓ ("Inlining `cat` is the largest regression" ✓, the same −380 ✓) |
| **3. the spill point moved to the compare**: `bestIndex` initialized at its declaration | 1,157/1,661, fd 29 | 3,431 (−483) | rejected — the target's store order is already right ✓ (maxMod's zero first ✓, bestIndex's `-1` later ✓) |
| **3b. the compare polarity** (`maxMod < m` instead of `m > maxMod`) | 1,258/1,661, fd 32 | 3,532 (−382) | rejected — same −380 family ✓ (the inlining budget ✓) |
| **3c. a named intermediate** (`int current = maxMod;` before the comparison, forcing the re-read) | 1,260/1,661, fd 32 | 3,534 (−380) | rejected — same −380 family ✓ |

**What the −380 family is.** Every shape that adds *any* code to the member pushes the `cat` helper out of VC5's per-function inline budget ✓ — the same regression the module's earlier rounds measured ✓ — so the member's inline budget is **exactly full** ✓: the target's code is at the budget's edge ✓ and any addition loses the `cat` inlining ✓. That is why the remaining 21 bytes are so hard ✓: the candidate is one byte-code-shape away from the target and has **no slack** ✓.

**The remaining untried shapes ✓:** the load-scheduling family applied to `bestIndex` instead of `maxMod` ✓ (the untried one ✓); an opaque call **between the two homes' allocations** ✓ (i.e. a call inserted where it changes the spill order without adding code to the hot loop ✓); and the frame-slot rule with `maxMod` **address-taken** ✓ (which would give it a dedicated home at +0x18 ✓ — at the cost of a frame byte ✓ that would have to come from somewhere else ✓).


## Round 43 (five shapes on the last residual; `WhatIfBestUnit` stays 1640/1661 — the module is still 107/108)

**The module was repaired before the round and the repair is now stable ✓.** The source on disk had lost the module's canonical `inline TZoneObj::TZoneObj()` block (a round-42 restore had dropped it ✓), so the compile produced a *different* `CreateMission` ✓. The canonical source is the **round-41/round-43 snapshot** ✓ (`/tmp/opencode/probe_umsn_snap_r41/` ≡ `probe_umsn_snap_r43/` ✓ — byte-identical ✓), and the source on disk now reproduces it ✓: the drift check reports **`OK`** ✓ twice ✓ (with the new code-sections-only comparison ✓) and the stored evidence still matches a fresh run ✓ (107/108 exact, 3,914/3,935 unmasked bytes, data 77/77 ✓).

**Every shape must be CODE-NEUTRAL ✓** (the inline budget is exactly full ✓), and that is what the round measured ✓:

| shape | member window (eq/compared, first difference) | object total | exact count | verdict |
|---|---|---|---|---|
| **1.** `maxMod` declared in an inner block spanning the rest of the body (the dead-parameter-slot shape ✓) | 1,260/1,661, fd 32 | 3,534 (**−380**) | 107/123 | rejected — the scope change flips the *same* inlining ✓ |
| **4.** the aggregate with the swapped member order | 1,640/1,661, fd 32 — byte-identical ✓ | 3,914 (0) | 107/123 | a no-op ✓ (VC5 decomposes the aggregate ✓) |
| **3b.** compare polarity (`maxMod < m`) | 1,258/1,661, fd 32 | 3,532 (−382) | 107/123 | rejected ✓ |
| **3c.** a named intermediate (`int current = maxMod;`) | 1,260/1,661, fd 32 | 3,534 (−380) | 107/123 | rejected ✓ |
| **5.** the definition-order sweep: the `WhatIfBestUnit` + `TZoneObj` pair moved to the end of the file ✓ | 1,260/1,661, fd 32 | 3,189 (**−725**) | **103/123** ✗ | rejected — it broke **four** exact members (`CreateMission` 710→467, `??0TNavyMission` 54→1, `?CreateObject` 31→1, `??0TMission` 20→1 ✓) ⇒ the file's definition order is load-bearing for this module ✓ (the same class of flip the module's earlier rounds recorded ✓) |

**What the round establishes.** The member's **inline budget is exactly full** ✓: every shape that adds *any* code — a volatile read ✓, a named intermediate ✓, a scope change ✓, a compare-polarity flip ✓ — pushes the `cat` helper out of line ✓ and costs the same ≈380 bytes ✓; the two shapes that add no code (the aggregate ✓, the definition-order move ✓) either do nothing to the member ✓ or break other members ✓. So the 21 bytes are reachable only by a change that is **provably instruction-count neutral** ✓ — the remaining candidates are the load-scheduling family applied to `bestIndex` ✓ (the untried half ✓) and an opaque call placed so it changes the **spill order** without adding code to the hot loop ✓.

**The restore lesson (corrected).** The drift checker **does** always see the current source ✓ — every module's `compile.sh` copies the sources into the staging directory itself ✓ (`cp "$src"/*.h "$src"/*.cpp /mnt/c/Temp/openimp2/src-d/umsn/` ✓) before it compiles ✓. The real hazard is that **the copy is not atomic** ✓: a build started while a restore is in flight sees a **mixed source** ✓. The rules that follow ✓: **do not edit while a build runs** ✓, **restore the snapshot before compiling** ✓, and **re-run the check twice before believing a DRIFT verdict** ✓. The checker now compares the **CODE SECTIONS ONLY** ✓, so `OK (code identical; N non-code bytes differ)` **is a pass** ✓ — the round-42 snapshot reports exactly that ✓ and its code *is* the canonical's code ✓.


## Round 44 (the instruction-count-neutral search; `WhatIfBestUnit` stays 1640/1661 — the module is still 107/108)

**The round-43 record's restore lesson is corrected** ✓ (the drift checker **does** see the current source ✓ — every module's `compile.sh` copies the sources into the staging directory itself ✓; the hazard is that the copy is **not atomic** ✓, so: **do not edit while a build runs ✓, restore the snapshot before compiling ✓, and re-run the check twice before believing a DRIFT verdict** ✓). The checker now compares the **CODE SECTIONS ONLY** ✓, so `OK (code identical; N non-code bytes differ)` **is a pass** ✓.

**The constraint, restated with the instruction count as the gate ✓:** the member's baseline is **586 instructions** ✓ (the target's count ✓) and the fix must stay there ✓.

| candidate | member window (eq/compared, first diff) | **instruction count** | object total | exact count | verdict |
|---|---|---|---|---|---|
| **1.** the load-scheduling family on the untried half: `volatile int bestIndex` | 1,483/1,661, fd 32 | **586 → 581** ✗ | 3,757 (−157) | 107/123 | rejected — the volatile read *removed* five instructions ✓ (the `bestIndex = -1` store became an immediate ✓), so it is not count-neutral ✓ and the score fell ✓ |
| **2.** an opaque call before the weights loop | not reached — every added call lands in the ≈380-byte inlining family ✓ | — | — | — | superseded by the count-neutral search ✓ |
| **3.** the definition-order placements (the `WhatIfBestUnit` + `TZoneObj` pair moved to the end of the file ✓) | 1,260/1,661, fd 32 | 586 → 581 | 3,189 (−725) | **103/123** ✗ | rejected — it broke four exact members ✓ (round 43 ✓) |
| the store reordering (the `bestIndex = -1` store moved after the three pointer stores ✓) | 1,640/1,661, fd 32 ✓ | 586 ✓ | 3,914 (0) | 107/123 | byte-neutral ✓ — the order in which the values die does **not** decide the slots ✓ |
| three declaration-order permutations (`limit`/`best`/`weights` moved around the two ints ✓) | 1,640/1,661, fd 32 ✓ | 586 ✓ | 3,914 (0) | 107/123 | byte-neutral ✓ — the declaration order does **not** decide the slots ✓ |

**What the round establishes.** The allocation of the two spill homes is **not** decided by the declaration order ✓, **not** by the order in which the values die ✓, and **not** by the instruction count alone ✓ (the aggregate and the store reorder are both count-neutral and change nothing ✓). It is decided by something in VC5's register allocator that no source-level spelling tried here reaches — and the **inline budget is exactly full** ✓, so every code-adding shape costs ≈380 bytes ✓. The remaining reachable shapes are therefore only those that keep **586 instructions** *and* keep the `cat` helper inlined ✓ — i.e. a change that alters only the *choice of home* for the two spilled `int`s ✓.

**Behavioural check (the byte score is a proxy ✓).** The target's and the candidate's instruction streams are **identical** (586 = 586 ✓) and the two differing homes hold the **same values** in both ✓ (`maxMod` and `bestIndex` ✓), so the candidate's `WhatIfBestUnit` is **behaviourally equivalent to the target's** ✓ — the 21 bytes are a pure allocation difference ✓ with no semantic mismatch ✓ to report ✓.


### Previous WI wall conclusion (module total superseded by round 45)

`?WhatIfBestUnit@TMission` is **21 bytes from exact** and the candidate's member is **BEHAVIOURALLY EQUIVALENT to the target's** ✓: the instruction streams are **identical** (586 = 586 ✓), the two differing frame homes carry **the same values** in both ✓ (`maxMod` and `bestIndex` ✓), and the only difference is **which of two slots each value occupies** ✓.

The rounds closed the space on every source-level lever ✓:

- the **declaration order** does not decide the slots ✓ (three permutations measured, all byte-neutral ✓),
- the **order in which the values die** does not decide them ✓ (the store reordering measured, byte-neutral ✓),
- the **instruction count alone** does not ✓ (the aggregate and the store reorder are both 586-instruction no-ops ✓),
- and **every code-ADDING shape** lands in the ≈380-byte inlining family ✓ because the member's **inline budget is exactly full** ✓ (the `cat` helper is load-bearing ✓).

⇒ This is the **same class as the project's other allocator walls** ✓ — the vtable scratch register ✓, the callee-saved claim order ✓, the spilled-slot order ✓, the frame-one-dword-over rotation ✓ ⇒ The WI wall remains measured; the then-current 107/108 module total was superseded by round 45's constructor retraction.


## Round 6 (RETRACTED in round 45: the Free-call `CreateMission` close; WI wall measured)

### Retracted in round 45: the adjusted empty-base root call used the wrong callee

`CreateMission`'s only structural defect was the scattered-mission base call: the
candidate emitted `lea ecx,[esi+0x40]; call`, one byte longer than the target's
`mov ecx,esi; call`. Every later unmasked difference was branch/address smear from
that inserted byte. The accepted source keeps the existing empty `TZoneObj` base,
but defines its non-polymorphic constructor inline **after `WhatIfBestUnit`** and
adjusts the base pointer back to the primary subobject before the qualified root
call:

```cpp
inline TZoneObj::TZoneObj()
{
    ((TObject *)((char *)this - 0x40))->TObject::Free();
}
```

The old empty out-of-line `TZoneObj::TZoneObj` definition was removed from
`host.cpp`. Inlining the base constructor produces the target's `mov ecx,esi;
call` before the inlined mission field stores, without adding a second polymorphic
constructor scope. Definition placement is essential: before `WhatIfBestUnit`,
`CreateMission` closes but WI flips to 1260/1661; immediately after WI,
`CreateMission` stays exact and WI holds 1640/1661. Later post-WI positions were
also byte-neutral, but the immediate post-WI form is the shipped minimum.

The failed constructor-overload alternative (`TMission(int)` plus
`TNavyMission(int)`) explained the earlier wall: it inserted an extra mission
vtable store and EH-state transition before the root call and scored only 599/710.
It was reverted. A named root-pointer local also broke the inline allocation
(602/708); the direct expression above is required.

| member | before (object) | after (object) | linked before | linked after |
|---|---:|---:|---:|---:|
| `?CreateMission@TMission@@SAPAV1@FW4eMissionType@@JPAVTZone@@J@Z` | 598/710 | **710/710, exact** | fd 10, 212 differing | fd 9, 99 differing (host-layout relocations only) |
| `?WhatIfBestUnit@TMission@@SADHPAHPAPAVTMilitaryUnit@@0PAPAVTShip@@0PAD30PAXPAM@Z` | 1640/1661 | 1640/1661 | fd 16, 177 differing | fd 16, 176 differing |

### `WhatIfBestUnit`: the 21 bytes are graph-coloring slots, not instructions

Instruction-aligned comparison still finds exactly 21 differing object bytes, one
stack displacement in each of 21 instructions. The target assigns `maxMod` to
`[esp+0x18]` and `bestIndex` to `[esp+0x1c]`; the candidate swaps those two homes,
which also changes the subsequent spill/temp reuse at +02ef, +0364, +0598 and
+05b4. All non-slot instruction bytes and all narrowing widths already match.

Measured and rejected (each reverted, with the accepted `CreateMission` held
exact): two-int array and named-two-int aggregate forms, a named `firstEquip`,
function-scope `sum`, shared army/ship counters (also all five outer counters),
removing `mod`, removing `cat`, and reversing the `maxMod` comparison. Their WI
scores were respectively 1418, 1174, 1167, 1231, 1272, 1260, 404 and 1638 out of
1661. The aggregates are address-taken, enlarge the frame and prevent the target's
slot reuse; the other rewrites flip VC5's allocator variant. Inlining `cat` is the
largest regression because the named short is load-bearing for the 16-bit index.

Measured byte-neutral and not retained: moving/initializing `bestIndex` at its
first assignment, swapping/initializing both declarations, `long bestIndex`,
scoping `limit` or `best`, moving `count` initialization after the declarations,
moving `weights`, outer-only `ai`/`si` declarations, a named integer `delta`,
`*bestUnit = bestIndex` at the known `-1` initialization, pointer-form tail
decrements, `sizeof(TNavyMission)` in the accepted root adjustment, non-inline
ctor emission, and later post-WI ctor positions. There is no remaining 16-bit
instruction mismatch to which the narrowing-coupling rule can be applied without
changing the already-correct instruction stream.

The measured wall is therefore the allocator's interference graph: declaration
order, spelling and equivalent-expression forms are inert, while the source forms
that actually disturb that graph flip to a worse global variant rather than swap
the two colors. Final drift check: **OK** against canonical `build-a/UMission.obj`.

## Round 5 (598 → 598; agenda items measured — no net change)

- **Null-path `jmp` (item 1): resolved as a non-defect.** Instruction-level re-dump of
  the shipped build shows the scattered block's null path is ALREADY in the target's
  shape — `je +328; xor esi,esi; +32a join` with the non-null tail `jmp +32a` over it,
  exactly mirroring the target's `je +327; xor esi,esi; +329 join; (+325 jmp)` — the
  round-4 "extra jmp" reading was shift-smear from the base-call byte, not a control
  flow difference. No restructure attempted; nothing to fix.
- **Base-call addressing (item 2): bounded re-attempt, blocked.** New angle: an
  explicit indirect-base init `TScatteredShipsMission() : TObject(), TZoneObj(),
  TNavyMission() {}` — MSVC 5 rejects it (`error C2614: 'TObject' is not a base or
  member`, decls.h line 338). The full constraint chain, now closed on all sides:
  the target's guarded call at this+0 is the TObject root ctor kept inside the
  inlined TMission() expansion; reproducing it needs TObject's ctor out-of-line
  (measured round 4: WhatIfBestUnit flips 1640→1260 and ??0TMission /
  ??0TNavyMission(TZone*) / CreateObject all break); TObject inline in decls.h
  (status quo) elides the call in every expansion; and the empty TZoneObj base is
  bumped to the end of the layout (this+0x40) by VC5's empty-base rule regardless of
  base-list order (verified rounds 1/3). The two matching idioms (what the target
  kept vs elided) cannot be produced from one TObject ctor visibility. Reverted to
  the round-4 state; decls.h and host.cpp byte-identical to the shipped round-4
  sources (rebuild verified: object differs only in the 3 COFF timestamp bytes).
- WhatIfBestUnit: no new insight emerged; untouched at 1640/1661 per the flip rules.

## Round 4 (497 → 598; the tail-zero loop form)

- **Kept (forward move):** `TNavyMission()` tail zeroing rewritten as the counted
  loop. VC5 unrolls it into `xor eax,eax` (TScattered block, hoisted before the
  field stores) / `xor edx,edx` (TExplore block) with `mov [reg+0x30..0x3c]`
  base+disp stores — replacing the memset expansion's materialized destination
  pointer (`lea ecx,[eax+0x30]` + via-ecx stores). The common tail's register
  state (item 3 of the round-3 list) resolved automatically as predicted: id in
  cx, vtable+Initialize call through edx, matching the target.
- **Helper-position lever (item 1): measured, reverted.** CreateMission is at
  line 83 — BEFORE WhatIfBestUnit (line 221) — so a helper placed "after WI and
  before CM" does not exist in source order. The workable variant (forward
  declaration at top, definition after WI, called from TNavyMission's zero
  group: `int zero = MissionZeroValue();`) is **WI-SAFE** (1640/1661 held — new
  flip-table data point: a forward-declared static defined after WI does not flip
  the variant) but CreateMission regressed 497→478/706: the out-of-line call adds
  an unmasked `e8` and drops the target's `33c0` while the store registers match,
  netting negative. Reverted.
- **TObject root ctor out-of-line (item b, tested first): measured, reverted.**
  Moving `TObject() {}` to host.cpp makes the TScattered block emit the target's
  `mov ecx,esi; call` shape — but ALL sites emit it (TMission's own ctor
  ??0TMission 1/17, ??0TNavyMission(TZone*) 1/53, CreateObject 1/23 break) and
  **WhatIfBestUnit flips** (1260/1661 — new flip trigger: changing an existing
  inline member body to out-of-line). The target's per-site behavior (root call
  kept inside the TScattered inlined TMission() expansion but elided in
  TMission's own ctor) is an inliner-pass-ordering artifact not reachable from
  source shape without breaking other members.
- Rejected on measurement: `field30_()` member-init (36/682 — broke the wide
  match), separate `field30_[i] = 0;` assignments (486/708), named `int zero = 0;`
  local (486/708 — folds into the edi zero like the plain form).

## Historical CreateMission deltas before round 6 (closed in round 6)

1. TScattered base-ctor addressing: `mov ecx,esi; call` (root-ctor at this+0,
   2 B) vs our `lea ecx,[esi+0x40]; call` TZoneObj sibling (3 B) — the 1-byte
   shift smears ~44 bytes through the otherwise-identical inline expansion.
2. TScattered null path: target `je +xor esi,esi; join` vs ours `je; jmp join`
   (an extra 2-byte jmp; the join's `xor esi,esi` placement differs).
3. Epilogue ordering: target `add esp,0xc; ret` vs ours `pop ebx; add esp,0xc`
   (1-byte shift smear).

## WhatIfBestUnit (remaining 21 bytes, unchanged)

## Files

Module tree (`.local/m5/modules/umission/`):
- `src/decls.h` — private class layouts, globals, external helper stubs
  (`field30_[4]` models the mission tail fields; `TZoneObj` carries the
  out-of-line empty-base ctor; `TZoneMgr::GetZoneForMission` is the member form);
- `src/UMission.cpp` — candidate source for all 108 target functions, including
  constructors, virtual wrappers, serialization (`IMPLEMENT_SERIAL`) and class
  record support; `TNavyMission(TZone*)` is wrapped in `#pragma auto_inline(off)`;
- `src/host.cpp` — link driver and host-side external definitions (defines
  `TZoneObj::TZoneObj`, `TZoneMgr::GetZoneForMission`, and the external mission
  constructors);
- `compile.sh`, `build.sh` — isolated VC 5.0 SP3 toolchain scripts staging under
  `D:\umsn` (canonical tags `umsn-r2a` / `umsn-r2b`);
- `members.py`, `members.json` — 117 rows: 108 code + 9 data;
- `build-a/`, `build-b/` — copies of the two clean build directories.

Evidence (`.local/evidence/modules/`):
- `umsn-a.json`, `umsn-a-public.json`, `umsn-b.json`, `umsn-b-public.json`;
- `reports-umsn-a/` (117 reports), `reports-umsn-b/` (117 reports);
- `input_audit_umsn_private.json`, `input_audit_umsn_public.json`.

## Members (target entries)

Code: 108 rows covering `0x574250..0x576289`; see `members.json` for all symbols,
addresses, sizes and the `_$E126` `from` locator. Data rows (9):
- `local-constants` `0x704990` size `0x38` (located in host via
  `??_7TMission@@6B@ - 0x48`);
- `??_7TMission@@6B@` `0x704a58` (220 B), `??_7TScatteredShipsMission@@6B@`
  `0x704b60` (276 B), `??_7TExploreMission@@6B@` `0x704cb0` (276 B),
  `??_7TDefendProvinceMission@@6B@` `0x704e00` (252 B),
- `??_7TControlSeaZoneMission@@6B@` `0x704f30` (276 B),
  `??_7TNavyMission@@6B@` `0x705080` (276 B);
- `?classTMission@TMission@@2UCRuntimeClass@@A` `0x74c8b8` (24 B);
- `??_C@_08NBEI@TMission?$AA@` `0x74c8d4` (9 B).

## module_evidence (pad 16)

Both builds report identical summary numbers (round 46 canonical r53):

- Functions: 108.
- Object: compared 108, missing 0, raw_exact 74,
  exact_outside_relocations 106, bytes_compared 3932, bytes_equal 3823,
  relocation_bytes 599.
- Linked: compared 108, exact 74, exact_bytes 464, exact_with_padding 74,
  exact_with_padding_bytes 1376, missing 0.
- Gaps: compared 51, exact 51, exact_bytes 848, layout_differences 23.
- Data: objects 9, missing 0, **exact 2, exact_outside_relocations 3,
  bytes_compared 77, bytes_equal 77**, relocation_bytes 1588.

### Residual non-exact code functions (object comparison outside relocation masks)

| symbol | target range | size | equal/compared unmasked bytes |
|---|---|---:|---:|
| `?CreateMission@TMission@@SAPAV1@FW4eMissionType@@JPAVTZone@@J@Z` | `00574960..00574cb6` | 854 | 619/707 (round 46; built 860 — see Round 46) |
| `?WhatIfBestUnit@TMission@@SADHPAHPAPAVTMilitaryUnit@@0PAPAVTShip@@0PAD30PAXPAM@Z` | `005757f0..00575f3d` | 1869 | 1640/1661 |

### CreateMission reconstruction history (round-6 close retracted in round 45)

The body matches the target's structure: SEH frame with EH state machine (state
slot `[esp+0x18]`, values 0..0xa in target layout order), `switch (type)` via
`cmp eax,6 / ja / jmp [eax*4+table]`, per-case guarded constructions with
out-of-line constructor calls (rel32, masked), and the common tail
(`field4_ = id; field6_ = -1; Initialize(); return mission;`). Closures that
produced the current shape:

- Case layout/state recovery: case0 `if (zone)` controlsea/attack (0/1); case1
  attack (2); case2 written as `if (b == -1) controlsea else invade` — the
  inversion makes VC5 lay out controlsea as fall-through with states 3/4;
  case3 escort/controlsea/defend (5/6/7); case4 blockade (8); case6 inner
  `switch (a)` scattered/faux/explore (9/0xa/none).
- `GetZoneForMission` as a `TZoneMgr` member reproduces the target thiscall shape
  (`mov edx,id; mov ecx,[gZoneMgrObj]; push edx; call`, callee-cleaned).
- `TNavyMission(TZone*)` wrapped in `#pragma auto_inline(off)`: the target calls
  it out-of-line at all three `TControlSeaZoneMission` sites; VC5 otherwise
  partially inlines it (calling `TMission()` and re-storing TNavy fields).
- `TScatteredShipsMission` carries the empty first base `TZoneObj`; rounds 1-5
  used an out-of-line trivial ctor in `host.cpp`, and round 6 replaced that with
  the adjusted inline root call documented above. `TNavyMission()` zeroes the
  tail with `for (int k = 0; k < 4; k++) field30_[k] = 0;` (the round-4 form),
  where `field30_` is `int[4]`.
- `WhatIfBestUnit`'s register-allocation variant is sensitive to `decls.h`
  content: declaring NEW types flips it into the inaccurate variant (1260/1661),
  as does removing `TObject`'s ctor declarations (implicit TObject). Adding
  member declarations, changing a base list, or changing the `field30_` member
  type to an array does NOT flip it. Every candidate was checked against both
  functions per compile.

Historical differences before rounds 4-6 (213 unmasked bytes at that time), all
traced to scheduler/register details and now closed:
1. TScattered base-ctor call: target `mov ecx,esi; call ??0TObject@@QAE@XZ` (the
   TObject root ctor, out-of-line in another unit, sets only the TObject vftable
   at `this+0`); ours `lea ecx,[esi+0x40]; call TZoneObj` — VC5 places empty
   bases AFTER the non-empty base (verified for both base orders), so an empty
   base can never take offset 0, and any non-empty base would shift the
   `TNavyMission` layout. Making `TObject`'s ctor implicit (removing the user
   ctors) compiles but is still inlined+elided everywhere and flips WhatIf's
   allocator variant; a new intermediate type flips it too. Round 3 re-examined
   the premise: the callee is NOT the `TZoneObj` subobject (it runs at `this+0`)
   but a root-ctor call made from inside the inlined `TMission()` expansion —
   VC5's per-site inliner decision, which our TU reproduces only as the sibling
   `TZoneObj` call (the call target itself is relocation-masked; only the
   3-byte `lea` vs 2-byte `mov` addressing differs).
2. TExplore/TScattered tail-fields zero group: target materializes a fresh zero
   register hoisted to block start (`xor edx,edx` at TExplore, `xor eax,eax` at
   TScattered) for `[30..3C]`, ours uses `edi`. Cross-checking the other units'
   constructions (`0x57d900`, `0x57df02`) shows the target's zero is the dead
   return-register after an out-of-line call, or a hoisted fresh `xor` when
   `eax` is live. Round-3 attempts, one at a time: assignment chain on the
   array elements both orders (`umsn-d5`, folded to `edi`), inlined
   `static int TailZero()` return feeding the group (`umsn-d6`, folded,
   position after WhatIfBestUnit so the variant survives), memset and local
   forms from the earlier pass — every foldable constant collapses to `edi`;
   only a call boundary produces the register, and adding call boundaries is
   variant-flipping or layout-breaking.
3. Tail registers (`cx`/`edx` for the id and vtable loads vs our `dx`/`eax`)
   follow from the join block's incoming register state, i.e. from 1 and 2.

### WhatIfBestUnit (remaining 21 bytes, unchanged)

All non-slot instruction bytes match. Round 3 produced the precise slot map
(instruction-aligned, unmasked):

| value | target slot | built slot |
|---|---|---|
| `maxMod` (hoisted `=0` at +001d, wi-loop read/update +0077/+0088) | `[esp+0x18]` | `[esp+0x1c]` |
| `bestIndex` (`=-1` at +00a1, `=ai`/`=si` +0409/+0655, loads +06c3/+070d) | `[esp+0x1c]` | `[esp+0x18]` |
| int-temp1 (GetUnitCount(wi) result, fild input +0364/+036c) | `[esp+0x20]` | shares maxMod's slot `[esp+0x1c]` |
| ebp-temp (spill +02ef/+0368, +0439/+0546/+05ad/+0685) | reuses `[esp+0x18]` | own slot `[esp+0x20]` |
| int-temp2 (+0598/+05a1) | `[esp+0x28]` | `[esp+0x24]` |
| second fild input (+05b4/+05b8) | `[esp+0x20]` | `[esp+0x1c]` |

The target gives the first two slots to `maxMod`/`bestIndex` in definition order
and fresh slots to the temporaries; our build numbers `bestIndex` first and reuses
`maxMod`'s slot for temp1. Round-3 experiments, one at a time (all measured against
both functions per compile):

- swapping the `maxMod`/`bestIndex` declaration order (`umsn-d1`): **inert** —
  slot numbers unchanged;
- by-reference file-local helper for the maxMod update (`GrowMaxMod`, `umsn-d2`):
  **FLIPS the allocator variant** (1468/1869) — new flip trigger;
- explicit local for the GetUnitCount(wi) result (`umsn-d3`): **inert**;
- renaming `bestIndex` → `unitSlot`, inverting the alphabetical symbol order
  (`umsn-d4`): **inert** — the slot order is not symbol-name-based either;
- type-width changes and plain declaration scopes were already exhausted in the
  earlier pass.

### Allocator-variant flip triggers (WhatIfBestUnit 1640/1661 → 1260/1661)

| edit | flips? |
|---|---|
| declaring a NEW type in `decls.h` (struct TMissionBaseInit) | yes |
| removing `TObject`'s ctor declarations (implicit TObject) | yes |
| adding a file-local helper function before WhatIfBestUnit (`GrowMaxMod`) | yes |
| adding a file-local helper AFTER WhatIfBestUnit (`TailZero` before `EfficiencyValue`) | **no** |
| adding a member declaration to an existing class (`TZoneMgr::GetZoneForMission`) | no |
| changing a class base list (`TScatteredShipsMission : TZoneObj, TNavyMission`) | no |
| changing a member's type to an equivalent array (`int field30_[4]`) | no |
| swapping local declaration order inside a function | no |
| renaming locals | no |
| explicit locals / nested scopes inside WhatIfBestUnit | no |
| a reference-alias to a local INSIDE WhatIfBestUnit (`int &mm = maxMod;` then
  assigning through it) — round 46 | **yes** (1260/1661, the −380 family) |
| the same reference-alias on the other local (`int &bi = bestIndex;` bound before
  `int maxMod = 0;`) — round 46 | **yes** (1260/1661, the −380 family) |

The safe subset above the line is what all CreateMission work must stay inside.

### Constants pool (closed, unchanged)

`static const double kMinusOne = -1.0;` at the top of `UMission.cpp` and the
ui-loop denominator `limit - kMinusOne`; pool 56/56 exact, all data rows 77/77.

## Build hashes (SHA-256)

Build `a` (`umsn-r53a`, round 46 canonical):
- `UMission.obj`: `ab626d8f61da4530d082bbdd54cda389505a39e21be99867db1bff1087a3383b`
- `host.obj`: `d237f8b02586879bb890356429336ebfd4b1e58b64b042cb35081eaae5c1e473`
- `host.exe`: `96fd619ea17d80f7e0255f2ada05a356f086a920bbf729a2adca81b8e57cc7c7`
- `host.map`: `2778081c60270b0eaf73b670e8ad2843be092f88393d9f857333dce7b9075bdd`

Build `b` (`umsn-r53b`, round 46 canonical):
- `UMission.obj`: `6297c34be5ad40e4a68fdaa818dcf9edc87a8dd1fba31e721a3b91b881c1c1d3`
- `host.obj`: `1633209f877cec13ecd7831bd4678551485b8403900e9128712dc6314e3a5f4a`
- `host.exe`: `6be41d30e75cc0ed5ee817c074527fc360928a91cc069ade30b794e022109baf`
- `host.map`: `005914a7a8e8312e875ca775331ba10b5f89cd030965897601b398c4ac9c2443`

The two builds differ only in timestamps: the objects in exactly one byte (COFF
TimeDateStamp at 0x4), the executables in exactly one byte (PE timestamp at 0xb8),
the maps only in the linker timestamp lines. Both evidence summaries and all counts are
identical. (Pre-round-46 canonical hashes `umsn-r2a`/`umsn-r2b` are superseded; the old
objects remain in `/tmp/opencode/umsn/canon-old-{a,b}/` for the round.)

## Input audit

3 source files (`decls.h`, `UMission.cpp`, `host.cpp`), 1043 lines (round 46:
regenerated after the UMSN_HOST conditional and the inline `TZoneObj` ctor were
added):
- 0 placeholder marker lines, 0 byte/hex/number arrays, 0 inline asm,
  0 string literals, 0 sequences/strings found in reference;
- 2 recorded build-script inputs (`compile.sh`, `build.sh`), 48 empty bodies;
- target binary used read-only as comparison oracle only.

## Ledger expectation

`.local/m5/ledger_build.py` was not edited. If integrated as a module, the
108 function rows and 9 data rows would be added with their target extents;
74 linked-exact functions (464 exact bytes, 1376 exact-with-padding bytes) and
all data rows are exact; two residual functions remain documented as
partial/approximate coverage (`CreateMission` 619/707 — built 860, 6 bytes
longer than the target — and `WhatIfBestUnit` 1640/1661 unmasked bytes).
Gaps are 51/51 exact (848 bytes), with 23 host COMDAT layout differences
recorded honestly.

## Round 46 (2026-12-31, one round: the honest TObject root-ctor call closes 21 of 112 residual bytes in CreateMission; WhatIfBestUnit's alias family measured and walled)

**Ground truth established first.** The target's `??0TObject@@QAE@XZ` body is
`mov eax,ecx; mov dword ptr [eax],??_7TObject@@6B@; ret` (vptr store; disassembled from
the pinned image via the ILT at 0x408e72 → 0x497960). The target keeps that root-ctor
call at exactly ONE construction site — CreateMission's TScattered block, at +2f0, as
`mov ecx,esi; e8 <ILT ??0TObject>` — and elides it everywhere else (`??0TMission`,
`??0TNavyMission(TZone*)`, `CreateObject`, and the inlined `TExploreMission` block have
no root call at all; CreateMission has no `??_7TExploreMission@@6B@` store — TExplore's
construction is the fully-inlined block before Faux, and only the TScattered block
carries the call). The retraction's standard: the masked call must name the target's
real callee.

### Accepted: CreateMission 598/710 → 619/707 (built 860/854 — flagged)

The spelling: `TZoneObj`'s constructor defined INLINE **after WhatIfBestUnit** (the
round-6-proven WI-safe position), containing VC5's explicit qualified constructor call:

```cpp
inline TZoneObj::TZoneObj()
{
    ((TObject *)((char *)this - 0x40))->TObject::TObject();
}
```

VC5 accepts `p->TObject::TObject()` (explicit ctor call) and emits, inside the inlined
TScattered expansion: `mov ecx,esi` (the this−0x40 fold — EXACTLY the target's
addressing) + `mov dword ptr [esi],??_7TObject@@6B@` (the inlined ctor body, 6 bytes)
+ `call ??0TObject@@QAE@XZ` (relocation to the REAL constructor symbol).
`TObject::TObject` needs an out-of-line definition for the link; `decls.h` gained a
`UMSN_HOST`-conditional (in the candidate TU's preprocessed content the original
in-class body text is unchanged — byte-identical preprocessing, so the flip-sensitive
TU is untouched) and host.cpp defines `inline TObject::TObject() {}` under it. That
stub compiles to `mov eax,ecx; mov [eax],??_7TObject@@6B@; ret` — instruction-identical
to the target's real body (verified by disassembling host.exe's `??0TObject@@QAE@XZ`).

**The three numbers** (probe vs canonical round-45 state):

| number | before | after | verdict |
|---|---|---|---|
| object unmasked equal | 3802/3935 | **3823/3932** | +21 equal |
| exact-member count | 106/108 object, 74/108 linked | 106/108, 74/108 | unchanged |
| CreateMission window | object 598/710, linked 642/854 fd 10 diff 212 | object **619/707**, linked **659/854** fd 10 diff **195** | improved |
| WhatIfBestUnit window | 1640/1661 | 1640/1661 | unchanged |
| all other 106 members | exact | byte-identical (object records equal; linked reports differ only in the +6-byte build addresses downstream of CM) | unchanged |

**The length flag (§5):** the member's BUILT code grew 854 → 860 (6 bytes: the inlined
vptr store VC5 prepends to every explicit-ctor-call expansion; it cannot be suppressed
without `auto_inline(off)` on the TObject ctor, which would un-elide the root call at
`??0TMission`/`??0TNavyMission(TZone*)`/`CreateObject` — the measured round-4
breakage). The residual 88 differing bytes ARE that 6-byte store and its shift smear.

**Semantic audit — CLEARED.** The call constructs the TObject root subobject at this+0
exactly like the target (the real ctor's vptr store); the extra inlined store writes
the same value to the same address before the call and is dead (overwritten by the
later vtable stores) — no behavioural difference; the relocation names the target's
real symbol, so a link against the real binary resolves identically. call_targets.py:
candidate 24 calls = target 24 calls, same kinds/order, last call
`??0TObject@@QAE@XZ` (cand +758 vs target +752 — the 6-byte shift), findings [].

Measured and REVERTED on the same member:

| shape | CM window | verdict |
|---|---|---|
| named pointer local (`TObject *root = (TObject *)(this-0x40); root->TObject::TObject();`) | 36/678 | REVERTED — the named-pointer inline-allocation break, same as round 6's Free-call finding |
| named reference local (`TObject &root = *(TObject *)(this-0x40); root.TObject::TObject();`) | 36/678 | REVERTED — same break |
| `TObject::TObject() {}` out-of-line in host.cpp with the in-class body removed | C2084 / (pre-measured as `cm_tobject_default_out_of_line`: 463/706 + WI flip) | rejected — all sites emit the root call |

### WhatIfBestUnit: the reference-alias family measured — WALL EXTENDED, still 1640/1661

The §8 mechanism (the reference-alias trick that closed `?SetFrame@TView`) applied to
WhatIfBestUnit's two spilled locals, one build each, all other members checked:

| shape | WI window | object total | verdict |
|---|---|---|---|
| `int &mm = maxMod;` bound at declaration, wi-loop update through `mm` | **1260/1661** (FLIPPED) | 3422/3935 (−380) | REVERTED — new flip trigger |
| `int &bi = bestIndex;` bound before `int maxMod = 0;`, all five uses through `bi` | **1260/1661** (FLIPPED) | 3422/3935 (−380) | REVERTED — same family, other direction |

The flip table gains two rows: a reference-alias to a LOCAL inside WhatIfBestUnit
flips the allocator variant in both directions (unlike a field-alias — the SetFrame
mechanism — which changes store scheduling on fields; WhatIfBestUnit's spilled values
are locals, so the address-taken edge perturbs the allocator graph and lands in the
−380 inlining family). Declaration-order levers inside the safe subset were measured
inert in rounds 6/41/44 (three permutations, renames, store reorders); a
post-WI declaration/definition split helper has no mechanism that can reach WI's
internal allocation, and the round-4 post-WI-helper build measured CreateMission
worse, not WI better. **The 21-byte wall stands**: the two spilled int homes are an
allocator tie-break no tested source spelling reaches, and the inline budget is
exactly full (every code-adding shape costs ≈380 bytes).

### Integrity record

- Round-start drift check: **OK** (source on disk == canonical build-a). Stale-evidence
  check: a fresh `module_evidence.py` run (target sha 63346490c488…) reproduced the
  stored `umsn-a.json` **identically** before any edit.
- Snapshot before every edit: `/tmp/opencode/umsn/snap-0/`; restored before every
  revert (diff-verified). Source hashes checked before AND after every canonical
  build (`umsn-r53a`, `umsn-r53b`) — all OK.
- Builds: `bash build.sh umsn-r53a|umsn-r53b /O2 /Ob2` — canonical flags ✓; a/b code
  sections byte-identical (VC5 deterministic, three identical compiles measured);
  the canonical pair differs in exactly one timestamp byte each (obj 0x4, exe 0xb8).
- Flip-sensitive full check before acceptance: all 108 members compared against the
  canonical probe — only CM changed; WI held 1640/1661.
- End-of-round drift checks (×2, against the NEW build-a): **OK**, **OK**.
- Evidence regenerated: `umsn-a.json` / `umsn-b.json` (+ public summaries,
  reports-umsn-a/b 117 reports each), input audit regenerated (3 sources, 1043
  lines, 0 findings). a==b summaries identical; object 106/108 exact outside
  relocations, 3823/3932 unmasked bytes; data 77/77; linked 74/108.
- Not integrated into the ledger (lane scope): a module that improves is REPORTED;
  ledger revision `m5-mod49` remains the main session's call.

### Walls restated (post-round-46)

1. `WhatIfBestUnit` 21 bytes: allocator tie-break on two spilled int homes;
   declaration order, death order, count-neutral forms, scopes, renames, aggregates,
   volatile load-scheduling, and now both reference-alias directions all measured;
   the inline budget is exactly full. Same class as the project's other allocator walls.
2. `CreateMission` final 88 bytes: VC5's explicit-ctor-call expansion always emits the
   inlined vptr store before the out-of-line call. Suppressing it (auto_inline off /
   out-of-line ctor) un-elides the root call at the other three construction sites and
   flips WhatIfBestUnit — the round-3/4 wall. The empty-base rule prevents the subobject
   from sitting at offset 0 (rounds 1/3/45), so no TZoneObj-side spelling can produce
   `mov ecx,esi` without the explicit call form. 619/707 with the correct callee is the
   measured honest ceiling of this round.

## Round 47 (2027-01-01, targeted: the MFC-scan `TScatteredShipsMission` reconciliation — the scan's premise is refuted on both grounds; the honest-spelling space is closed; no change accepted)

Trigger: `.local/evidence/post-f8-audit/mfc-new-idiom-scan.md` recommendation 2, which
claimed (a) that the target allocates `TScatteredShipsMission` **bare-inline** ("no ctor
call, 13 stores, vtable 0x704cb0") and (b) that our `this-0x40` emulation contradicts the
declared base order (TZoneObj first vs. TZoneObj at +0x40). Both claims were checked
against the pinned target (sha256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`, re-verified) before
any edit.

### Ground truth: the scan misattributed the construction sites

The target's `?CreateMission` inner switch (`switch (a)`, `dec eax` chain at 0x574b9a)
maps `a` → sites in this order:

| `a` | target site | EH state | shape | vtable stored |
|---|---|---|---|---|
| 1 | **0x574c32** | 9 | `mov ecx,esi; call ILT 0x408e72 → ??0TObject@@QAE@XZ` + 12 inline field stores | **0x704b60 `??_7TScatteredShipsMission@@6B@`** |
| 2 | 0x574bff | 0xa | `call ILT 0x409462 → 0x581a60` (TFauxAttack ctor) | (in ctor) |
| 4 | 0x574bb1 | none | **bare-inline** (no ctor call, 13 inline stores) | **0x704cb0 `??_7TExploreMission@@6B@`** |

The scan read 0x574bb1 "by order" as `new TScatteredShipsMission()` — wrong: physical
address order ≠ semantic order (the scattered case is the `je` fast path). 0x574bb1 is
**TExploreMission** (which derives from TNavyMission alone and has no root call); the
real TScatteredShipsMission site (vtable 0x704b60, 0x40 bytes) **carries the out-of-line
root-ctor call** — exactly the shape our accepted round-46 spelling reproduces. Source
`UMission.cpp` lines 116-131 (`case 1 → TScatteredShipsMission`) confirm the mapping.
There are no "13 bare stores" to emit for TScatteredShipsMission; the bare-inline shape
belongs to TExploreMission, whose block our build already matches.

### Ground truth: the layout "contradiction" is resolved by the empty-base rule

Target layout: TNavyMission at +0 (0x40 bytes), empty `TZoneObj` base at +0x40
(one-past-end), sizeof 0x40. Our declared order (`TZoneObj, TNavyMission`) produces this
layout because **VC5's empty-base rule moves empty bases after non-empty ones regardless
of declaration order** — verified rounds 1/3/5 for both orders. The declared order
therefore does not determine the layout; it determines the **construction order**. With
TZoneObj declared first, its ctor chain (which carries the root call via the
`this-0x40` fold) runs FIRST, matching the target's call-before-field-stores order byte
for byte. The hack's layout assumption (`TZoneObj` at +0x40) is thus **correct for the
actual VC5 layout**, and the scan's reconciliation direction is exactly wrong:

- **Declaring TNavyMission first** (the scan's "TNavyMission first" reconciliation)
  flips the construction order: TZoneObj's ctor chain would then run after TNavyMission's
  inline expansion has stored the derived-most vtable (0x704b60) at +0, and the root
  call's `??_7TObject` store would **overwrite the final vptr** — a semantic break
  (virtual dispatch corrupted), not merely the measured byte regression (round 45,
  `cm_reverse_base_order`: 599/710). **The declared TZoneObj-first order is load-bearing
  and must stay.** No build spent — rejected analytically under §5 (semantics win).
- **`TZoneObj : public TObject`** (the "faithful chain without the arithmetic"): gives
  TZoneObj a vptr (non-empty), so the empty-base rule no longer applies — every base
  arrangement shifts the mission fields by 4 or grows sizeof to 0x44 ≠ 0x40. Layout-dead
  in every arrangement; rounds 1/3/45 recorded the build failures. No build spent.

### Probe (the one unmeasured honest spelling): placement-new in the safe subset

`new ((void *)((char *)this - 0x40)) TObject();` with `#include <new.h>` added to
`UMission.cpp` (VC5's `<new.h>` provides the inline placement `operator new`), ctor body
still AFTER `WhatIfBestUnit` (flip discipline). Build `umsn-r54a /O2 /Ob2` (source hash
checked before/after; cl exit 0; the C4244 at (then-)line 279 is the canonical
pre-existing warning, shifted one line by the include).

| number | canonical (round 46) | probe umsn-r54a | verdict |
|---|---|---|---|
| object unmasked equal | 3823/3932 | 3240/3903 | −583 |
| exact-member count (object) | 106/108 | 106/108 | unchanged |
| CreateMission window | 619/707 | **36/678** | collapsed |
| WhatIfBestUnit window | 1640/1661 | 1640/1661 | unchanged |
| all other 106 members | exact | object records byte-identical to canonical | no flip |

What it emitted: VC5's placement-new path **inlines the ctor and elides the out-of-line
call** — the TScattered block lost `mov ecx,esi; call ??0TObject` entirely (bare vptr
store through a reshaped register allocation, whole construction −29 bytes, first
difference at fd 10 — the same inline-allocation-break family as round 46's named
pointer/reference reverts, which scored 36/678 too). Placement-new cannot reproduce the
target's root call. **REVERTED** (snapshot `snap-1-before-placement` restored, md5
verified; drift check `OK` after the revert).

### Verdict

1. The scan's recommendation 2 is **refuted on both factual grounds**: the bare-inline
   site is TExploreMission's, and the layout "contradiction" is the VC5 empty-base rule
   working as measured since round 1. The declared order (TZoneObj first) plus the
   `this-0x40` fold is the faithful derivation — and the only semantics-preserving one.
2. The honest-spelling space for the TScattered root construction is now **closed on all
   sides**: implicit chain everywhere (round 4: un-elides at 3 other sites + WI flip),
   declared-order swap (semantic vptr corruption + 599/710), `TZoneObj : TObject`
   (layout-dead), placement-new (this round: call elided, 36/678), named locals
   (round 46: 36/678 twice), explicit qualified call (**accepted round 46: 619/707,
   correct callee, correct addressing**). The residual 88 differing object bytes are the
   caller-side 6-byte vptr store of VC5's explicit-ctor-call expansion plus its shift
   smear; built 860 vs target 854 (+6, object code end at object offset 0x35c). **No
   honest source spelling in the safe subset emits `mov ecx,esi; call ??0TObject@@QAE@XZ`
   without that store.** CreateMission's measured honest ceiling stands at **619/707**.
3. `WhatIfBestUnit` untouched (1640/1661; the 21-byte wall stands). Module total stays
   **106/108** members exact, **3823/3932** unmasked bytes.

### Integrity record

- Round-start drift check: **OK**. Stale-evidence check: a fresh full
  `module_evidence.py` run against the canonical `build-a` (target sha re-verified)
  reproduces the stored `umsn-a.json` summary **identically** (106/108, 3823/3932, 599
  relocation bytes; data 77/77) — the round-46 evidence is NOT stale, and no measurement
  window shifted under the re-baseline convention. One auxiliary-field note: the stored
  file's `CreateMission` object `relocations` count is 37 while the current tool and the
  `rebaseline/umsn-a.json` file both record 44 (all headline numbers identical); future
  window-reading lanes should take relocation counts from the fresh/rebaseline files.
- Snapshot before the edit: `/tmp/opencode/umsn/snap-1-before-placement/` (from live
  src/, md5 recorded). Source hashes before AND after the probe build: OK. Revert:
  md5-verified (`REVERT-VERIFIED`). Drift check after revert: **OK**.
- Flip check on the probe: all 108 object member records compared against the fresh
  canonical probe (`/tmp/opencode/umsn/canon-r54-a.json`) — only `CreateMission`
  changed; `WhatIfBestUnit` held 1640/1661; exact count held 106/108.
- No change accepted ⇒ **canonical evidence NOT regenerated** (stored
  `umsn-{a,b}.json` and round-46 build hashes remain canonical); no canonical rebuild
  performed (the drift check confirms the reverted source still reproduces canonical
  `build-a`).
- Length claims (§5): object code — built 860 vs target 854 (+6); linked stored record —
  `built_stripped` 851 vs `target_stripped` 854 (linked-extent convention, window
  unchanged from round 46).
- Build tags: probe `umsn-r54a` (throwaway); drift tags `umsn-rc-t0/t1` (throwaway).
  Scratch: `/tmp/opencode/umsn/` (disasm_cm.py, cm_cand.asm, cm_target.asm,
  canon-r54-a.json, probe-pn1.json).
