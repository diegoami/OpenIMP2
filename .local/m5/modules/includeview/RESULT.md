# IncludeView.obj module result (private, partial)

Partial reconstruction: 67 of the 69 code members reproduce the pinned image outside
relocation sites exactly (48 of the 50 named map functions plus all 19 unlisted
initializer/wrapper functions). Object comparison: 4,230 unmasked bytes compared,
4,226 equal, 1,152 relocation bytes, 6 raw-exact members, 0 missing members. Two named functions remain
register-coloring residuals (4 differing unmasked bytes total); `OnMouseMove` closed
in round 4 (see below):

- `??1CIncludeView@@MAE@XZ` (`0x495f70`, 144 B): 106/108 unmasked bytes equal,
  9 relocation sites (36 B); two bytes differ in the `field40_->Free()` virtual call
  (build `mov edx,[ecx]; call [edx+1c]`, target `mov eax,[ecx]; call [eax+1c]`).
- `?Exclude@CIncludeView@@QAEXXZ` (`0x496470`, 59 B): 49/51 unmasked bytes equal,
  2 relocation sites (8 B); the same two-byte virtual-call scratch-register
  difference.
- `?OnMouseMove@CIncludeView@@IAEXIVCPoint@@@Z` (`0x496710`, 220 B): CLOSED in round 4
  (192/192; was 182/192 with the `control_` load scheduled above the `last_.y` store).

The 12 file-backed data rows are all accounted for: 511/511 unmasked bytes equal,
448 pointer-relocation bytes, 8 rows exact outside pointer relocations. The remaining
4 rows (`?messageMap@CIncludeView` and the three vtables `CIncludeView`,
`TToolboxEvent`, `TObject`) are fully pointer-masked (0 unmasked bytes; `exact` false
by the tool's same rule as earlier modules). The `_messageEntries` array matches
outside its 20 function-pointer slots, including the two `WM_SYSKEYDOWN`/
`WM_SYSKEYUP` entries with `AfxSig_lwl` signature (`ON_MESSAGE`, not
`ON_WM_SYSKEYDOWN`/`ON_WM_SYSKEYUP`). Linked comparisons have 6 byte-exact functions
and 6/6 compared gaps exact (96 bytes), as expected for a relocated host link.
Both clean builds agree apart from COFF/PE/map timestamps; the input audit has 0
placeholder-marker lines, 0 byte arrays, 0 inline-asm lines, and 0 sequences found in
the reference.

## Round 6 (type/file-level perturbation sweep: both vcalls stay EDX, 67/69)

**No source change was accepted.** The baseline sources were restored byte-for-byte after
every probe; the final drift check is **OK**, so the round-4 canonical builds and evidence
remain authoritative. Baseline metrics are destructor **106/108, fd 3, db 20** and
`Exclude` **49/51, fd 12, db 8**; object totals remain **4226/4230** with **67/69**
members exact outside relocations. Data remain **511/511** bytes (6/12 raw-exact rows,
8/12 exact outside relocations). Canonical a/b still agree outside their timestamps.

### Result and measured wall

Seventy-eight rows (including the baseline) covered complete and incomplete types,
structs, enums, unions, namespaces, typedefs, classes with constructors, templates,
static variables, file-local helpers at every placement around the two members, member
declarations, an empty-base change, equivalent array/member layouts, one-to-eight-type
combinations, TObject/SimpleVPoint constructor dummy-local budgets, and whole-function
definition moves. **No perturbation changed either virtual-call temp away from EDX and
no perturbation changed either member's equal-byte count.** There were therefore no
flipped variants requiring full linked evidence and no closures requiring a call-target
check.

Six forms were rejected at the build/symbol gate: a CIncludeView static data member and
TObject default-ctor removal/out-of-line/very-small-dummy forms removed expected object
symbols; removing the default declaration left the inline definition unmatched; and the
empty base broke message-map pointer-to-member conversions. All other rows compiled and
were exactly the 106/108 + 49/51 baseline.

**Root cause, now measured at both levels.** The earlier standalone probes showed that
the residual is decided per-function. This sweep establishes that header/file context
does not release the immediate store's address temp either: type-level perturbations
which can move allocator decisions in other modules are all inert here. The remaining
known ways to produce EAX (`/Ow`, `/Oa`, guard-first and pointer-local source shapes)
change the instruction stream and were already ruled out. The vcall register wall is
therefore specifically the per-function temporary-release rule, not a missing global
allocator perturbation.

### Full perturbation table

Scores are object `equal_unmasked_bytes/compared_unmasked_bytes`; `fd/db` for the
baseline's linked reports are given above. Every reverted compiled row has the same two
scores and EDX vcalls as the baseline.

| perturbation | destructor score / vcall | `Exclude` score / vcall | action |
|---|---:|---:|---|

| `baseline` | 106/108 / edx | 49/51 / edx | BASELINE |
| `type_h_after_includes` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_h_before_tobject` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_h_before_tview` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_h_before_private` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_h_before_cincludeview` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_h_end` | 106/108 / edx | 49/51 / edx | REVERT |
| `forward_struct_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `typedef_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `enum_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `union_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `namespace_type_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `ctor_type_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `inline_ctor_type_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `template_type_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_cpp_top` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_cpp_before_dtor` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_cpp_between_members` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_cpp_after_exclude` | 106/108 / edx | 49/51 / edx | REVERT |
| `static_var_cpp_top` | 106/108 / edx | 49/51 / edx | REVERT |
| `static_const_cpp_top` | 106/108 / edx | 49/51 / edx | REVERT |
| `extern_var_cpp_top` | 106/108 / edx | 49/51 / edx | REVERT |
| `static_var_between_members` | 106/108 / edx | 49/51 / edx | REVERT |
| `helper_cpp_top` | 106/108 / edx | 49/51 / edx | REVERT |
| `helper_before_dtor` | 106/108 / edx | 49/51 / edx | REVERT |
| `helper_between_members` | 106/108 / edx | 49/51 / edx | REVERT |
| `helper_after_exclude` | 106/108 / edx | 49/51 / edx | REVERT |
| `static_inline_helper_between` | 106/108 / edx | 49/51 / edx | REVERT |
| `nonstatic_helper_between` | 106/108 / edx | 49/51 / edx | REVERT |
| `two_helpers_between` | 106/108 / edx | 49/51 / edx | REVERT |
| `helpers_before_and_after` | 106/108 / edx | 49/51 / edx | REVERT |
| `member_cincludeview` | 106/108 / edx | 49/51 / edx | REVERT |
| `static_member_cincludeview` | 106/108 / edx | 49/51 / edx | REVERT |
| `static_data_cincludeview` | build/symbol failure | build/symbol failure | BUILD_ERROR |
| `enum_inside_cincludeview` | 106/108 / edx | 49/51 / edx | REVERT |
| `typedef_inside_cincludeview` | 106/108 / edx | 49/51 / edx | REVERT |
| `nested_forward_cincludeview` | 106/108 / edx | 49/51 / edx | REVERT |
| `ctor_decl_cincludeview` | 106/108 / edx | 49/51 / edx | REVERT |
| `member_tobject` | 106/108 / edx | 49/51 / edx | REVERT |
| `member_twindow` | 106/108 / edx | 49/51 / edx | REVERT |
| `remove_tobject_copy` | 106/108 / edx | 49/51 / edx | REVERT |
| `empty_base_cincludeview` | build/symbol failure | build/symbol failure | BUILD_ERROR |
| `gbytes_array_member` | 106/108 / edx | 49/51 / edx | REVERT |
| `twindow_spare72_split` | 106/108 / edx | 49/51 / edx | REVERT |
| `twindow_spare75_split` | 106/108 / edx | 49/51 / edx | REVERT |
| `region_unused_split` | 106/108 / edx | 49/51 / edx | REVERT |
| `quiet_array_split` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_dummy_0` | build/symbol failure | build/symbol failure | BUILD_ERROR |
| `tobject_dummy_1` | build/symbol failure | build/symbol failure | BUILD_ERROR |
| `tobject_dummy_5` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_dummy_10` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_dummy_15` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_dummy_19` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_dummy_21` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_dummy_30` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_dummy_40` | 106/108 / edx | 49/51 / edx | REVERT |
| `simplevpoint_dummy_1` | 106/108 / edx | 49/51 / edx | REVERT |
| `simplevpoint_dummy_5` | 106/108 / edx | 49/51 / edx | REVERT |
| `simplevpoint_dummy_10` | 106/108 / edx | 49/51 / edx | REVERT |
| `include_ctor_dummy_1` | 106/108 / edx | 49/51 / edx | REVERT |
| `include_ctor_dummy_5` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_remove_default_decl` | build/symbol failure | build/symbol failure | BUILD_ERROR |
| `tobject_int_ctor_decl` | 106/108 / edx | 49/51 / edx | REVERT |
| `tobject_default_out_of_line` | build/symbol failure | build/symbol failure | BUILD_ERROR |
| `two_types_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `four_types_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `eight_types_h` | 106/108 / edx | 49/51 / edx | REVERT |
| `type_plus_helper_between` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_dtor_before_exclude` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_dtor_after_exclude` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_dtor_to_end` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_exclude_before_dtor` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_exclude_after_mousemove` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_exclude_to_end` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_ondraw_before_dtor` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_ondraw_after_exclude` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_track_before_dtor` | 106/108 / edx | 49/51 / edx | REVERT |
| `move_attach_before_dtor` | 106/108 / edx | 49/51 / edx | REVERT |

Raw rows: `/tmp/opencode/incv_r3_results.json`. Final canonical object hashes:
`37224a2dab3111246fc6c770df218656b0664e09ecd138530da861d59432238c` (a) and
`5cb45d7572452b772733832f1117c815d7ea9c4a5b42a1cc33bf0a925bbb0e7a` (b).
No r3 canonical rebuild was made because the candidate source is unchanged.

## File inventory

Module tree (`.local/m5/modules/includeview/`):

- `src/decls.h` — private type/method declarations and layouts (MFC base types,
  TObject/TEventHandler/TView/TWindow/TControl/etc., GWorld/drawing types, the
  file-scope object value types, `CIncludeView`, `CLaundryList`, `TViewMgr`).
- `src/IncludeView.cpp` — all 50 named function definitions, the 17 file-scope object
  definitions (13 leading and 4 trailing initializers), message map, static event and
  brush state, and the `INCV_FILE` path literal
  `"D:\\Epsilon\\IncludeView.cpp"`.
- `src/host.cpp` — link stand-ins for symbols from other units and a `main` touching the
  candidate; contains no candidate IncludeView code.
- `compile.sh`, `build.sh` — isolated `D:\incv\` staging (`/mnt/c/Temp/openimp2/src-d/incv/`),
  `D:\incv\tmp` temp, tags `incv-a` / `incv-b`, VC 5.0 SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2`,
  host link `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe IncludeView.obj
  host.obj nafxcw.lib winmm.lib user32.lib gdi32.lib`.
- `members.py`, `members.json` — 81 rows: 69 code rows (13 leading initializers,
  50 named functions, 2 static-destructor wrappers, 4 trailing initializers) and 12 data
  rows. Initializers/wrappers are located by their object `_$E` symbols with build
  locators (`from` / `before`); the local constants row uses
  `?classCIncludeView` + offset 512; the `AmbitGameWindow` literal is listed as its
  compiler literal symbol.
- `build-a/`, `build-b/` — copies of the two clean build output directories
  (`IncludeView.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).
- `compare.py`, `decomp/` — private quick comparison table and decompilation notes
  (not build inputs).

Evidence (`.local/evidence/modules/`):

- `incv-a.json`, `incv-a-public.json`, `incv-b.json`, `incv-b-public.json`
- `reports-incv-a/` (69 object/linked reports), `reports-incv-b/`
- `input_audit_incv_private.json`, `input_audit_incv_public.json`

## Placement and source shapes

- Verified code range is `0x495b20..0x4979b7` (IncludeView), not the coarse
  `units.py` shifted range: 13 leading file-scope initializers `0x495b20..0x495d20`;
  first named map function `?AutoscrollingTimerProc` `0x495d50`; last named
  `??1TObject` `0x4979b0`; trailing file-scope initializers `0x4978c0..0x497930`.
  Static-destructor wrappers are at `0x496620` (OnCtlColor brush static; object order
  after 13 leading) and `0x497230` (McCharacterEvent event static). Following MainFrm
  initializers begin at `0x4979d0`.
- Code table: 50 named functions `0x495d50..0x4979b0` plus 19 `_$E` functions.
  The 50 named functions include the target COMDAT `??0CPoint` (`0x495e10`, 18 B),
  `TObject` ctor/deleting-dtor/dtor and `TToolboxEvent` ctor/deleting-dtor/dtor,
  emitted by the source's class/member choices. Six members are raw byte-exact:
  `??0CPoint`, `OnMac`, `NextRect`, `IsMcEnabled`, `McEnable`, `OnSysKeyDown`.
- Data placement shifts: segment 2 `+0xeff8`, segment 3 `+0x100ec`. Target rows:
  run-time class record `0x6f2da8` (24 B), `messageMap` `0x6f2dc0` (8 B),
  `_messageEntries` `0x6f2dc8` (20 entries, 480 B), `"AmbitGameWindow"` literal
  `0x6f2fa8` (16 B), local constants `1/64`, `576.0`, `-1.0` at `0x6f2fb8..0x6f2fcf`
  (24 B), vtable `CIncludeView` `0x6f3048` (272 B, 68 slots), vtable `TToolboxEvent`
  `0x6f3190` (40 B), vtable `TObject` `0x6f31c0` (40 B), `"CIncludeView"` literal
  `0x74763c` (13 B), `gEnableDoubleBuffering` `0x74764c` (1 B), source path
  `0x747650` (27 B), `"SCREENOUT.BMP"` `0x747670` (14 B). In the host build the
  `AmbitGameWindow` literal is in `.data` while the constants are the tail of the
  object `.rdata` contribution after `_messageEntries` (`classCIncludeView + 0x200`);
  the data row uses that build locator and compares its target bytes at `0x6f2fb8`.
- An implicit `POINT`→`CPoint` conversion (`gGameApplication->v44(pt, 0)`) is what
  makes the object emit the out-of-line `??0CPoint(tagPOINT)` COMDAT and call it;
  `pDC->BitBlt(..., &memDC, ...)` and member-call forms reproduce `OnDraw`; nested
  initializer-list construction reproduces the target constructor/CreateObject field
  order; bitfield assignments plus `GetAsyncKeyState(...) & 0x8000` reproduce
  `McCharacterEvent`; volatile `CLaundryList::current_` reproduces `NextRect`.
- The three residuals were tested with source-order/scope/alias/helper/cast and
  declaration variants. For `Exclude`/`~CIncludeView` these included local/alias/reference
  forms of `field40_` and `window_`, condition-expression/declaration/ternary/
  loop/switch/goto shapes, pointer casts and base-class casts, inline wrappers around the
  store/check/free/enable steps, `void`/expression discards of the assignment result, and
  changed local/return types. For `OnMouseMove` these included CPoint/local copy forms
  (constructor, direct assignment, field-by-field, casts, memcpy), temporary/reference/
  pointer aliases for `p`, `prev_`, `last_`, `control_` and the TrackMouse arguments,
  statement/scope/comma/order variants, helper inlining, nested conditions and member
  access forms. Compiler options tested on the full module (`/G5`, `/G6`, `/GB`, `/Oy-`,
  `/Oi-`, `/Ot`, `/Gf`, `/Gy`, `/Oa`, `/Ow`, `/Os`, `/O1`, and SP3/RTM/combo/mix
  binaries) either left the three residuals unchanged or broke other exact members.
  No source shape found yet preserves the 66 exact members while flipping the two
  virtual-call scratch registers or the `OnMouseMove` store/load schedule.

## Residual analysis (second session, 2026-12-30; still 66/69)

A second pass added mechanism-level analysis plus ~40 further shapes; none closed.
Findings kept here so they are not repeated:

- Instruction-level deltas are exactly two: (a) `~CIncludeView`/`Exclude` build
  `mov edx,[ecx]; call [edx+1c]` where the target reuses `eax`; (b) `OnMouseMove`
  rotates three instructions — the build hoists `mov ecx,[esi+50]` (control_ load)
  plus the `push edx` / `lea edx,[esi+54]` argument setup above the `last_.y` store
  `mov [eax+4],ebp`, the target keeps the store before them. All other bytes and the
  vcall sites of every exact member (OnCommand, McCharacterEvent, OnDraw, OnMouseMove's
  own WindowToLocal/TrackMouse/HandleCursor) match.
- Register-choice rule reconstructed from the exact members: the vtable temp is the
  first free register in preference order eax, edx, ... (busy registers skipped; when
  eax holds a call argument it is skipped, giving edx/ebp). In `Exclude`/`~CIncludeView`
  at the vtable quad our build treats eax as still busy — the store's address temp
  (`mov eax,[esi+0x40]` feeding `mov [eax+50],0`) is not released before the vtable
  load — while the target compile releases it. Standalone probes confirm: a guard
  test frees its input register, and a store whose address value was freed before the
  store (guard-tested first) leaves eax reusable (`mov eax,[ecx]` results); a fresh
  store-only load keeps it busy (`mov edx,[ecx]` results).
- New shapes tested this session, all canonicalising to the identical body (bytes
  unchanged): guard/comma/dead-statement insertions inside the if-block, `this->`
  spelled member and call, `(*field40_).` forms, `(CWnd*)0`/`NULL`/`0L`/`0U` store
  values, qualified `TView::window_` store, `(TView*)` casts on the store and call
  receivers, `const int`/`register`/outside-scope `old`, `while`/`for`-with-break
  guard forms, `do{}while(0)`, else-with-empty, static/member inline wrappers around
  store and call separately and together, pointer-to-member folded vcall (changes
  bytes: folded to a direct call), `field40_` declared `TView*` (same slots, no
  effect), `TrackMouse` args as `const SimpleVPoint&` and flag as `int` (no effect),
  `window_` declared `long`/`HWND`/`void*` (no effect), `last_ = p` folded into the
  TrackMouse argument list, field-by-field and cast/memcpy forms of `last_ = p`
  (break the schedule differently: 165/192), and perturbations of earlier functions
  (OnDraw, TrackControl, Attach, AutoscrollingTimerProc) proving there is no
  cross-function allocator state. All four toolchain binaries (SP3, RTM, RTM-c2+SP3-
  c1xx, SP3-c2+RTM-c1xx) still emit `edx` for the two vcalls.
- Standalone single-function probes (`cl /O2 /Ob2` on a copy of `Exclude` alone)
  reproduce the module bytes exactly, so the residual is decided per-function, not
  by module context. The discriminating experiment found so far: any extra quad
  between the DisableMacElements result copy and the window_ store that frees eax
  via a test (an extra `if (field40_)` around the store, or a bool-cast guard)
  flips the vcall to `mov eax,[ecx]` — but every such shape emits extra bytes
  (guard test / setne) that the target does not have. What remains unknown is a
  source shape whose quad stream releases the store address register without
  emitting instructions.

## Residual analysis (third session, 2026-12-30; still 66/69)

Round 3 attacked the three angles (address-temp sharing, making edx busy, and a
batch probe sweep for OnMouseMove). No shape closed; findings recorded to keep
round 4 from repeating them:

- LIFO free-pool model validated across all probes: the vtable temp is the
  pool top; loads push freed registers, the result copy of DisableMacElements
  pushes eax (making it loadA's register in every byte-identical shape), the
  guard's forced this-load removes ecx from the middle of the pool, and the
  vtable pops the remaining top. The store's own address temp is never pushed
  back by the store. Every probe that produced `mov eax,[ecx]` did so because
  eax was re-pushed by a test between the store and the vcall (guard-tested
  store address: shapes E06/V10/X6/X1) or because the vcall's this was already
  resident in ecx from the store's address (pointer-local shapes X3/X5), which
  lets the guard's reload go to eax whose test frees it. All of these emit a
  different instruction order than the target's (old-copy, eax load, store,
  ecx load, test, je, vtable).
- New shapes canonicalising to identical bytes: comma-merged store/guard
  expressions, `*&`/`(*h).` spellings, guard via `while`/`if(!(!x))`, second
  independent store between store and guard, double store through field40_,
  the vcall's this spelled `(*&field40_)`, explicit `SimpleVPoint(p)` /
  `(SimpleVPoint)p` temp conversions for `last_ = p`, TrackMouse phase cast
  forms, named-enum phase constant, `p -= CPoint(0,0)` before WindowToLocal,
  control_ pointer locals at three scopes, braced Break, TRUE/0x1/(char)1
  literal forms, inner re-guard, and 21 -D-selected OnMouseMove orderings in a
  single-TU sweep — all still build-order (control_ load before the last_.y
  store).
- `SimpleVPoint` user-defined `operator=` (inlined call-node quads instead of
  implicit memberwise) moves OnMouseMove's schedule but breaks the exact
  TrackControl (83/103) and does not flip Exclude/dtor — the original header
  has no user operator=. The probe harness lives in
  `.local/../src-d/incv/probe/` (build.sh + sweep scripts) for round 4.

## Round 4 (2026-12-31): OnMouseMove closed, 67/69

- **OnMouseMove closed (182/192 -> 192/192, object exact).** Root cause of the old
  rotation: VC5's list scheduler disambiguates `last_.y = p.y` (`mov [eax+4],ebp`) from
  the `control_` load (`mov ecx,[esi+50]`) when the store is spelled `last_ = p` on the
  member directly (both resolve to distinct fields of `*this`), and hoists the load above
  the store. Writing the store through a REFERENCE (`SimpleVPoint &last = last_; last = p;`)
  hides the field identity; the scheduler must assume the store may alias `control_` and
  keeps the target order (store, then load). Standalone probes: the reference-local form,
  a pointer local (`SimpleVPoint *pl = &last_; *pl = p`), reference locals for both
  `prev_` and `last_`, and an inline `Shift(SimpleVPoint&, SimpleVPoint&, const CPoint&)`
  helper all give the target window; a by-value `const SimpleVPoint&` helper, the array
  form `(&anchor_)[2]` and `AssignP` (field-by-field through a reference) do not. The
  minimal reference form was applied; all other members unchanged (object bytes
  4216 -> 4226 of 4230).
- **`~CIncludeView` / `Exclude` wall (unchanged 106/108, 49/51).** Measured allocator rule
  (refines round 3): the vtable temp takes the front of a FIFO-like free list; the ADDRESS
  register of a store with an IMMEDIATE value is not released at the store but only at the
  next register-release event (probes: `field40_->window_ = 0; field4c_ = timer_;` before
  the guard flips the vtable to `eax`; a register-valued store `window_ = (CWnd*)gworld_`
  releases both registers and also flips it; an immediate store followed directly by the
  guard keeps `edx`). In the target's instruction stream nothing dies between the store and
  the vtable load (the guard value stays live as the call's `this`), so `eax` can only be
  released by an event that emits no instruction. None found in ~90 shapes this round, all
  byte-identical to the build: `volatile` on `field40_` (module-wide: 61/69, reverted),
  volatile casts on store/guard/receiver, 10 constant spellings of the stored zero (named
  local, `static const`, enum, `old-old`, `x&0`, `x^x`, ...), `long`/`short`/`unsigned`/
  `const`/aggregate-struct `old`, inline helpers taking the store address by pointer,
  reference, template reference, view pointer and view reference, `memset`, inline
  `FreeIf`/`FreeNil` helpers (pointer, reference, template, `TObject*&`), reference and
  pointer aliases of `field40_` and `*field40_` at every position, 12 guard spellings
  (`!= 0`, `(long)`, `*(long*)&`, inline `Valid()`, base casts, `== 0 ... else`), and
  block boundaries between store and guard (label+goto, `switch`, `for(;;)break`,
  `while(0)`, braces, `try/catch`, a guard on an extern flag). The target bit pattern
  (`c7 40 .. 00000000 8b 4e .. 85 c9 74 .. 8b 01`) occurs nowhere else in the image, so no
  other reconstructed function offers a reference shape. Probe TUs: `src-d/incv/probe/x1..x12.cpp`,
  `y1.cpp`.

## Round 5 (2026-12-31): Exclude / ~CIncludeView vcall register, no change (67/69)

Source unchanged in this round (the canonical builds and evidence from round 4 still apply).
Forty-four more single-function probes (`src-d/incv/probe/z1.cpp`, `z2.cpp`, `z3.cpp`)
measured which shapes move the `Free()` vtable temp from `edx` to the target's `eax`:

- **Flip to `eax`, but change the instruction stream (rejected):**
  - Guard written before the store (`if (field40_) { field40_->window_ = 0; field40_->Free(); }`):
    the guard test runs on the store's address register (`mov eax,[esi+40]; test eax,eax; je`),
    which frees it; the reload goes to `ecx` WITHOUT a second test. The target has no test
    before the store and one on `ecx` after it.
  - Store inside both arms of a `?:` guard: the same stream as the guard-first form.
  - Pointer local captured before the store (`TWindow *w = field40_; field40_->window_ = 0;
    if (w) w->Free();`): one load into `ecx`, the store goes through `[ecx+50]` and the
    reload disappears.
  - Bool local for the guard (`int g = field40_ != 0;`): emits `xor ecx,ecx; test; setne`.
- **Inert (byte-identical to the build, `edx`):**
  - Guard in a separate outer `if` after the block.
  - Dead values between the store and the guard: a dead local copy of `field40_`, an unused
    comparison, an unused `?:`, the assignment result kept in a local (`CWnd *z = (... = 0)`),
    and a copy of `old` taken before or after the store.
  - Plain store-address casts: `*(CWnd**)&`, `*(HWND*)&`, `*(long*)((char*)field40_+0x50)`.
  - `old` declared outside the block with its address taken after it: the dead address
    produces no frame and no EBP.
  - Receiver spellings: `(*field40_).Free()`, `(TView*)` and `(TObject*)` casts, a block-local
    `w`, an `if (TWindow *w = field40_)` declaration.
  - Inline call wrappers with the guard OUTSIDE them: free inline with a `TWindow*`,
    `TObject*` or `TWindow&` parameter, a template, an inline member, a static member.
  - Comma guards and constant-`?:` store values, `field40_ && field40_`, `if (!x) {} else if (x)`.
- **Rejected (changes the stream elsewhere):**
  - `TWindow *volatile w` adds a frame (`push ecx` and stack slot traffic).
  - `field40_->TWindow::Free()` becomes a direct call.

Measured rule (complete for the shapes tried): VC5 c2 frees the address register of an
immediate-valued store only at the next release of another temporary. The vtable load takes
`eax` only when a temporary dies between the store and the vtable load. In every shape whose
stream equals the target's, the only temporaries in that window are the guard's reload
(`ecx`, which stays live as the call's `this`) and `old` (`edi`, a register variable), so
nothing dies. The target's `eax` therefore needs a release that emits no instruction, and no
C++ shape found in 134 probes over rounds 4 and 5 produces one. A different compiler build
remains possible, but all four VC5 toolchain binaries emit `edx`. The wall stands at
106/108 and 49/51.

## Build identities

- Object `IncludeView.obj`: `incv-a` SHA-256
  `37224a2dab3111246fc6c770df218656b0664e09ecd138530da861d59432238c`;
  `incv-b` SHA-256
  `5cb45d7572452b772733832f1117c815d7ea9c4a5b42a1cc33bf0a925bbb0e7a` (COFF
  timestamp differs; round-4 builds tagged `incv-r1a`/`incv-r1b`).
- Linked `host.exe`: `incv-a` SHA-256
  `ed2f2b7e9c1d4e46ca70628adb506d57834f925f2200598320d76d22e6596c01`;
  `incv-b` SHA-256
  `be8d9baf86e9a3873051c163582b9631b3b2f466dbb0589b712ae88334d832e8` (map/PE
  timestamps differ).
- Module footprint digest (both summaries): `d55388779fea1c80f34887d7f6f862162fbe8db7d44433a42d43a70b172a4e02`.
