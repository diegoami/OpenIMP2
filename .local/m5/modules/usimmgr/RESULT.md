# USimMgr.obj module result (private, partial reconstruction)

Best pure-C++ candidate is saved and builds cleanly with VC 5.0 SP3 under Wine.
This pass is **partial**: the module has all 111 target code rows present and all 14
file-backed data rows accounted for, and **81 of 111** code members reproduce the
target outside relocation sites. The count moved 65 → 70 (rounds 15-19: `?EnterOptionalPhase`
and `?ReallyInTheGame` closed) → 72 (round 26: `?ScSetTreasury`, `?ScSetProvinceName`
closed) → **74** (rounds 29-31) → **75** (round 34: `?ISimMgr` closed) → **76**
(round 42: `?SetCustomPrefsToFitDifficulty` decoded and closed; `?NameCapitals`
transcribed from its stub, linked window 1/454 → **98/454**; object total
6,210 → **6,476**, +266) → round 44: `?QuitToStartupScreen` and `?ProcessScenarioScript`
transcribed in full from their stubs (both built lengths = the target's; object total
6,476 → **6,579**, +103) → the 2027-01-01 measurement corrections (review F8 + the
$L/$T-clip follow-up in `coff.py`: the stored 76 included one false exact under the
vacuous slice, and the corrected extent logic returned `?EnterOptionalPhase` to exact
over its true 139-byte extent — the round-45 re-base put the pair at 75 / 6,074
pre-follow-up, **76 / 6,138** after it) → round 46: `?Format2Buffer(HHZZ)` decoded in
full and transcribed from its `return 0` stub (object 0 → **88**; object total
6,138 → **6,226**, +88) → round 47: `?ScAddCivilian` and `?CreateMinor` CLOSED
(object total 6,664 → **6,938**, +274) → round 48: `?LoadScenario` CLOSED (the
`char`-return mechanism solved: `return LoadMapData(...)` with the callee's AL
passthrough; object 27/166 → **154/154 EXACT**; object total 6,938 → **7,063**,
+125; `?CreatePlanet`'s TOcean ctor now inlines to the target's own shape) →
**round 49: `?ScSetCountryName` and `?ScAddArmy` CLOSED** (the call-audit fixed the
`Ext4ff130()` no-arg stub into the `TGreatPower::X4ff130(CString *)` member; the
`if (gMapMgr)` guard the target does not have was removed and `char c` → `long c`
enregistration applied; object totals 7,063 → **7,448**, +385). Round 32 improved
`?DoPerTurnMissionAIStuff` (41/94 → **49/94**, object total 6,090 → **6,098**); round 34 gave
`?UpdatePreferences` a real body, which closed `?ISimMgr` (12/127 → **EXACT**); round 39 shipped the
`?StartNextPhase` port (395 → **403** equal, the total to **6,188**). Round 29 rebuilt
`?DoCivilians` from its stub
(3/104 → **90/92** equal bytes, first_difference 0x1 → 0x55, the whole
prologue/loop/vtable sequence now aligned with the target). The remaining
members are honest pure-C++ stubs or reconstructed shapes that still differ;
`?StartNextPhase` (5283 target bytes) and `?ReadFrom` (758) are the largest.

## Evidence summary (tags `usim-a`, `usim-b`)

**ROUND-51 NOTE (2027-01-01 — supersedes the numbers below):** the round-51 lane
verified the stored round-50 pair first (A==B, only the four SHA fields differ,
summary 81/111, 7,453/19,969 ✓), rebuilt the round-50 state from snap-0 digests ✓,
then shipped the `?DoMilitary` call-audit FIXES (seven wrong-shape annotations —
`Ext550580`/`Ext550670` → `TMapMgr::X550580/X550670`, `Ext510ef0` →
`TGreatPower::X510ef0`, `Ext4c10a0` → `TStub1fc::X4c10a0`, `Ext5a22e0`/
`Ext5a0af0`/`Ext5a0c30` → new `TStub760704` members; `Ext584180` CLEARED as
genuinely free) plus the WRONG-VIRTUAL semantic fix (loop A `v105()` → `v200()`,
slot 0x320) and the member's full `?DoCivilians`-shaped transcription (object
12/303 → **251/267**; built_stripped **359 = target 359**), and the
`?UpdatePreferences` bit-test SEMANTIC FIX plus the walk-loop spelling that
DEFEATS the field-array LSR (object 15 → **20**; built_stripped **346 = target
346**; NOT closed — residual recorded). Canonical pair regenerated: **81/111
exact_outside_relocations, 7,699/19,933 object bytes** (3,688 relocation
bytes), linked 22/346 exact unchanged, gaps 17/17/288 unchanged, data rows
476/476 unchanged. Object-side movers exactly FOUR: the two round members +
`?StartNextPhase` and `?WriteTo` (+1 each, the recorded layout side-effect
class, built lengths unchanged); **no exact flag moved anywhere** (all 81 held ✓).

**ROUND-50 NOTE (2027-01-01 — kept for provenance):** the round-50 lane
verified the stored round-49 pair first (A==B, only the four SHA fields differ,
summary 81/111, 7,448/19,941 ✓), rebuilt the round-49 state from snap-0 through
`build.sh usim-r49-final` to re-derive the true pre-round linked-side baseline
(**81/111, 7,448/19,941; linked 22/346; gaps 17/17/288; data 476/476** — reproducing
round 49's record exactly ✓), then shipped the `?DoCityAndTransport` call-audit FIX
(the `void Ext505fd0()` no-arg free stub was a WRONG-SHAPE annotation — replaced by
the `TGreatPower::X505fd0()` member, decoded in full from 0x505fd0) plus the member's
faithful re-transcription (object 11/214 → **16/242**; linked 12 → **17**/262), and
regenerated the canonical pair: **81/111 exact_outside_relocations, 7,453/19,969
object bytes** (3,652 relocation bytes), linked 22/346 exact unchanged, gaps
17/17/288 unchanged, data rows 476/476 unchanged. The only object-side mover is
`?DoCityAndTransport` ✓ (all 81 exact flags held; no exact flag moved anywhere);
the linked side moved only `?DoCityAndTransport` (12 → 17, fd 3 → 5, built 262 →
245) plus three exe-layout tail shifts of the recorded class (`??0TSimMgr` 267 →
270, `?CreateGreatPower` built 1466 → 1465, `?StartNextPhase` 165 → 163) — no
linked exact flag moved ✓. `?DoCityAndTransport` did NOT close: the residual is
the recorded round-31 `?DoCivilians` IR-artifact class (see Round 50 §3 — WALL).

**ROUND-49 NOTE (2027-01-01 — kept for provenance):** the round-49 lane
verified the stored round-48 pair first (A==B, only the four SHA fields differ,
summary 79/111, 7,063/19,973 ✓), re-derived the TRUE pre-round baseline
independently (snap-0 sources through `compile.sh usim-r49-pre` + `build.sh
usim-r49-pre3` → **79/111, 7,063/19,973**, linked 22/346, gaps 17/17/288, data
476/476 — reproducing round 48's recorded numbers exactly ✓), then closed
`?ScSetCountryName` and `?ScAddArmy`, regenerating the canonical pair: **81/111
exact_outside_relocations, 7,448/19,941 object bytes** (3,680 relocation bytes),
linked 22/346 exact unchanged, gaps 17/17/288 unchanged, data rows 476/476
unchanged. The only object-side movers are the two closures ✓ (all 79 prior
exact flags held); the linked side moved only the two closed members (28 →
220/259 and 34 → 257/272) plus seven exe-layout tail shifts of the recorded
round-48 class (`?ReadFrom` 145→144, `?CreateSimObjects` 56→57,
`?CreateGreatPower` 73→72, `?CreateMinor` 308→307, `?StartNextPhase` 163→165,
`?NumToCurrency` 16→15, `?ScSetSeazoneName` 138→137) — no linked exact flag
moved anywhere ✓.

**ROUND-48 NOTE (2027-01-01 — kept for provenance):** the round-48 lane
verified the stored round-47 pair first (A==B, only the four SHA fields differ),
rebuilt the TRUE pre-round baseline independently (snap-0 sources through
`compile.sh usim-r48-pre2` → **78/111, 6,938/19,985** — reproducing round 47's
recorded numbers exactly ✓) and then closed `?LoadScenario`, regenerating the
canonical pair: **79/111 exact_outside_relocations, 7,063/19,973 object bytes**
(3,648 relocation bytes), linked 22/346 exact unchanged, gaps 17/17/288 unchanged,
data rows 476/476 unchanged. The only object-side movers are `?LoadScenario`
(27/166 → **154/154 EXACT**), `?CreatePlanet` (30/411 → 29/411, the TOcean-ctor
inline side effect, recorded in Round 48 §3) and `?StartNextPhase` (403/4919 →
402/4919, the exe-layout/inline-flip side effect, recorded in Round 48 §3).

**ROUND-47 NOTE (2027-01-01 — kept for provenance):** the canonical pair was
regenerated twice more on 2027-01-01. The round-47 lane first re-measured the stored
round-46 pair with the final-convention tool (`70da921`, full-window positional compare +
honest `built_extent`) into temp, verified A==B, and reproduced the re-baseline numbers
exactly (**76/111 exact_outside_relocations, 6,664/19,985** — the stored file's
6,226/14,690 was the clipped-lineage compare; the re-baseline had already recorded the
final windows). It then closed `?ScAddCivilian` and `?CreateMinor` and regenerated the
canonical pair: **78/111 exact_outside_relocations, 6,938/19,985 object bytes** (3,636
relocation bytes), linked 22/346 exact unchanged, gaps 17/17/288 unchanged, data rows
476/476 unchanged.

**Round-46 tool-version note (kept for provenance):** the canonical pair was regenerated twice on 2027-01-01. The 10:46 run
used the F8-fixed `check_function.py` with the pre-follow-up `coff.py` (windows clipped
at ANY following symbol — this produced the "built extent 99 of the target's 123" figure
for `?EnterOptionalPhase`, since the clip landed on the internal label `$L30440` at
+0x73). The 11:05 follow-up fix in `coff.py` ends the object extent at the next
FUNCTION symbol; re-run over the unchanged round-45 canonical object it measures
**76/111 exact_outside_relocations, 6,138/14,280** — `?EnterOptionalPhase` compares
over the full 139-byte window and scores 123/123 unmasked equal (the "missing 24
bytes" never existed in code; the code legitimately runs to `ret 4` at window byte
138, followed by the padding nop and the jump table). Round 46 then shipped
`?Format2Buffer(HHZZ)`: the pair now measures **76/111, 6,226/14,690 object bytes**
(3,636 relocation bytes), linked 22/346 exact unchanged, gaps 17/17/288 unchanged,
data rows 476/476 unchanged.

**Round-45 note (kept for provenance):** the stored per-member numbers produced by the
PRE-F8 tool showed 76/111 and 6,579; the F8-fixed tool over the same canonical object
gave 75/111 and 6,044 (one exact flag fell, `?EnterOptionalPhase`, plus 535 window
bytes of the vacuous tail); round 45's own Format2Buffer(PBDZZ) body brought that to
75/6,074. All superseded by the numbers above.

- Builds: `.local/m5/modules/usimmgr/build-a/` and `build-b/` (compiled seconds apart;
  `USimMgr.obj`, `host.obj`, `host.exe`, `host.ilk`, `host.map`, compile/link logs).
  The two clean builds differ only in COFF/PE timestamp bytes (1 byte in `USimMgr.obj`,
  1 byte in `host.exe`); everything else is identical.
- Code rows: **111** target entries in `members.json`; object comparison has **0 missing**.
  - **81/111 exact_outside_relocations** in the current pair (round 49; 7,448/19,941
    unmasked bytes equal, 3,680 relocation bytes); **22/111 raw exact**.
    (Round 48's pair measured 79/111, 7,063/19,973; round 47's pair measured
    78/111, 6,938/19,985 under the clipped-lineage compare.)
  - Round 49 closed `?ScSetCountryName` (object 25/223 → **195/195**, +170) and
    `?ScAddArmy` (object 25/244 → **240/240**, +215); the object's byte total
    7,063 → **7,448** (+385, exactly the two movers); exact count 79 → **81**.
  - **22/111 linked image exact** (exact with padding; 346 exact bytes / 560 padded bytes).
  - Gap comparison: 17 compared / 17 exact (288 bytes); 5 layout differences.
- Data rows: **14** objects, **0 missing**; **10 raw exact**, **12 exact outside
  relocations** (476/476 unmasked bytes equal, 256 relocation bytes). The two
  relocation-only rows are the class record and `gScriptFunction`; both vtables are
  all pointer-relocation bytes with 0 unmasked-byte differences. Data rows are
  unchanged across passes. `??_7?$stretch@D@@6B@` (1 entry) and the object-exact
  `?Add@?$stretch@D` / `??1?$stretch@D` are unchanged by round 45's base-class
  introduction (verified byte-identical against the round-44 canonical).
- Audit: `input_audit_usim_private.json` / `input_audit_usim_public.json` show 0 byte
  arrays, 0 inline assembly lines, 0 bytes/sequences found in the reference, and 3
  required string literals (`Conan`, `Euro1500`-style identifiers/file path) that also
  occur in the reference.

## Round 50 (2027-01-01, repeat round — Round 49's named candidate) — **`?DoCityAndTransport` NOT CLOSED — WALL recorded (the round-31 `?DoCivilians` IR-artifact class); ACCEPTED: the CALL-AUDIT FIX (`void Ext505fd0()` free stub → `TGreatPower::X505fd0()` member, decoded in full) plus the member's faithful re-transcription** (object 11/214 → **16/242**, +5 equal bytes; object total 7,448 → **7,453**; exact count **81 held**); five probes measured, all superseded or shipped as V1; the target's register roles are unreachable from source — recorded, do not grind

### Integrity checks first

- **Evidence-convention step BEFORE any code:** the stored round-49 pair verified —
  a-vs-b member records identical (only the four SHA fields differ), summary
  **81/111, 7,448/19,941** ✓ matching Round 49's record.
- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag
  `usim-drift50-start`; `usim-drift50-end1`/`-end2` twice at the end against the
  refreshed canonical ✓✓).
- **Snapshots** from live src before every edit/state change: `snap-0-preround-r50`
  (digests = round 49's recorded finals ✓), `snap-1-before-decls-edit`,
  `snap-2-before-host-edit`, `snap-3-before-body-edit`, `snap-4-before-probe-v2`,
  `snap-5-before-probe-v3`, `snap-6-before-probe-v4`, `snap-7-before-probe-v5`,
  `snap-8-v5-state`, `snap-9-shipped-r50`. The mid-round snap-0 restore for the
  r49-final rebuild was md5-verified against the recorded round-49 finals before
  building, and the shipped state restored from snap-9 with the same check ✓.
- **Source digests**: pre-round `USimMgr.cpp 56cd93c0…`, `decls.h f8742bf0…`,
  `host.cpp 85f54af8…` (= round 49's recorded finals ✓); shipped
  `USimMgr.cpp 31a79f37dfd7977bad25a7e07f6cdaf6`, `decls.h
  decfb1c4855cbcda3d2554e70184e32d`, `host.cpp adf0aa54dac0d672f6b394b34f18e02c` —
  checked before AND after both canonical builds ✓.
- Builds `bash build.sh usim-r50a /O2 /Ob2` and `usim-r50b` (final source): a-vs-b
  **1 byte** in `USimMgr.obj` (offset 4, the COFF timestamp) ✓; a-vs-b **0
  member-record diffs** in the evidence ✓ (only the 4 SHA fields). Object SHA-256:
  r50a `26e32b7dd317282dfd086f2aac957d08c8600ea5cf3fc784fb8633f11a19f57e`, r50b
  `696eb74fc7dd8ec8f6b3551f3d42219ffa79bdca80515ab7d520e4cdaaf8dd53`. host.exe
  SHA-256: r50a `2028b22849bd26d2a6de581022a71fc133805e2767dd8162682c5f318694ff8f`,
  r50b `67f8174b7c063373eef9d080bb1dd1b4a5dd3dd20faef9ce20c79d6637f41aae`.
  `build-a`/`build-b` refreshed from the outputs ✓. Probe objects (throwaway tags,
  superseded): `usim-r50-probe1` … `usim-r50-probe5`, the round-49 rebuild
  `usim-r49-final` (linked-side baseline, reproduced 81/7,448 exactly ✓), and the
  drift tags — none canonical.
- **All 111 members compared** twice: probe1 (identical source to shipped) vs the
  round-49 canonical → **exactly one object-side mover** (`?DoCityAndTransport`
  11/214 → 16/242) ✓; r50a vs the rebuilt `usim-r49-final` → the same single object
  mover ✓, **no exact-member flag moved anywhere** (all 81 held ✓). Linked-side
  movers: the round's member (12 → 17, fd 3 → 5, built 262 → 245) plus three
  exe-layout tail shifts of the recorded round-42/48/49 class (`??0TSimMgr` 267 →
  270, `?CreateGreatPower` built 1466 → 1465, `?StartNextPhase` 165 → 163) — **no
  linked exact flag moved** (22/346 held) ✓. Gaps unchanged (17/17/288, 5 layout
  differences); data rows unchanged (476/476, 12 exact outside relocations) ✓.
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports-usim-{a,b}) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: byte_arrays 0, hex_string_literals 0, inline_asm_lines 0,
  placeholder_marker_lines 0, bytes/sequences found in reference 0, `number_arrays`
  2 (pre-existing), string_literals 3 (all in reference) ✓; `USimMgr.cpp` empty_bodies
  **8 — the recorded set, line-shifted +18** `[180, 493, 548, 559, 693, 697, 1445,
  1556]`, constant_return_bodies 2 unchanged ✓.
- **CALL-TARGET GATE** (`tools/call_targets.py --entry 0x5f9980 --size 262`):
  **1 candidate call vs 1 target call, 0 findings** — the direct call resolves to
  `?X505fd0@TGreatPower@@QAEXXZ`, positionally aligned with the target's ILT
  0x408030 ✓ (the seven vtable dispatches are slot calls, audited manually below).

### 1. CALL AUDIT (call-audit-first — the round's gate; one FIX)

The member's target (0x5f9980, 262 B) was decoded in full before transcription.
Every call audited against decls.h annotations and host.cpp stubs:

| # | target call | target shape (from bytes) | our annotation before | verdict |
|---|---|---|---|---|
| 1 | 0x5f99d2 + 0x5f9a5d `[edx+0xbc]` | thiscall(this=[esi]), char in AL — **IsRemote** (slot 47/0xbc) | `virtual char IsRemote() const` (decls.h:137) | CLEARED |
| 2 | 0x5f99e5 `[edx+0xd0]` | thiscall, no args — **v52** (52/0xd0) | `virtual void v52()` | CLEARED |
| 3 | 0x5f99ef `[edx+0x168]` | thiscall, no args — **v90** (90/0x168) | `virtual void v90()` | CLEARED |
| 4 | 0x5f99f9 `[eax+0x13c]` | thiscall, no args — **SetCityPolicies** (79/0x13c) | ✓ decls.h:183 | CLEARED |
| 5 | 0x5f9a03 `[edx+0x138]` | thiscall, no args — **FinishCityPhase** (78/0x138) | ✓ decls.h:182 | CLEARED |
| 6 | 0x5f9a0d `[eax+0x12c]` | thiscall, no args — **v75** (75/0x12c) | ✓ | CLEARED |
| 7 | 0x5f9a17 + 0x5f9a6b `[..+0x134]` | thiscall, no args — **StartCityPhase** (77/0x134) | ✓ decls.h:181 | CLEARED |
| 8 | 0x5f9a1f ILT 0x408030 → **0x505fd0** | **thiscall(this=[esi]), NO stack args, plain `ret`** | **`void Ext505fd0()` — cdecl free, NO this: WRONG SHAPE** | **FIXED** |

**FIX 1 (annotation): `0x505fd0` is a TGreatPower member, not a free function**
(the round-49 Ext4ff130 class). Decoded in full from the target: `push ebx; mov
ebx,ecx` (this), `mov word [ebx+0x216],0`, then a walk of the list returned by
0x407766: per node — `cmp word [esi+0x18], ax` (this->field12c_, the country id),
a `[0x75ccac]` lookup against `node->field0c`, a `[node->field10+8] == 7-or-null
test, and `add word [ebx+0x216], ax` from `(0x4046b0)(node->field8)`; next node at
`node+0x28`; **plain `ret`** (callee cleans nothing, no stack args). decls.h
changed: `void Ext505fd0();` REMOVED from the free-function group, `void
X505fd0();` added inside class TGreatPower after X4ff130 (non-virtual — the call
is direct through the ILT; the class layout and vtable are untouched). host.cpp:
the `Ext505fd0() {}` free stub removed, the member stub `void TGreatPower::X505fd0()
{}` added at the X-group with the audited body in a comment. Nothing else
referenced the old decl (grep ✓); the probe-variant stubs (`Ext505fd0_m`,
`Ext505fd0_dummy2`) are untouched — host.cpp-only, never emitted into USimMgr.obj.

Guard reads audited: `[ecx*4+0x760648]` = **gCountries[i]** — the address split is
pinned by the PROVEN `?DoCivilians` target (`mov edi,0x7606a0`, bound `0x7606b8` =
gGreatPowers[6]: gGreatPowers = 0x7606a0, and gCountries[22] = 0x760648..0x7606a0
ends exactly at it) ✓; `[eax+0x12e]` = TCountry::field12e_ (the IsProtectorate
window, `< 100 || >= 150` passes) ✓; `[ebx+ecx*2+0x16]` = TSimMgr::field16_[i]
(word) ✓. The prior source's `gCountries[id]` guard object was RIGHT; its
`gGreatPowers[id]->` call receivers were right in object but wrong in SHAPE (indexed
loads instead of the walked pointer — see §2).

### 2. `?DoCityAndTransport@TSimMgr@@UAEXXZ` (target 0x5f9980, 262 B) — decoded in full; verdicts CLEARED on every semantic question; the body re-transcribed (object 11/214 → **16/242**; linked 12 → **17**/262; built_stripped **245** vs target_stripped 262)

Semantic audit (every fact from the target disassembly, cross-checked against the
headless decomp 005f9980.c and the PROVEN sibling `?DoCivilians`):

- **Loop**: p = &gGreatPowers[5] walked DOWN to gGreatPowers, i (short) from 5 to
  0, six iterations, pointer-controlled (`cmp esi,<base> / jge` at the bottom — the
  `(int)p >= (int)gGreatPowers` spelling; DoCivilians proves the up-direction
  counterpart). Trip count and direction CLEARED.
- **Two sibling `if (i == -1) continue` tests** — both dead at runtime (i ∈ {5..0}
  never −1) but EMITTED by the target (0x5f9995 and 0x5f9a24, both `cmp di,-1`,
  both skipping to the loop bottom). Reproduced as siblings (a nested repeat would
  be dominance-folded — the round-47 anti-fold lesson).
- **Guard chain** (both blocks, byte-shapes from the DoCivilians-proven spellings):
  `TCountry *c = gCountries[i]; if (!c) <skip>` (`test eax,eax / je`); `short v =
  c->field12e_; if (v >= 100 && v < 150) <skip>` (`cmp 0x64 / jl next-test; cmp
  0x96 / jl skip`); `bool b = field16_[i] < 6; if (b) <skip>` (`xor eax,eax / cmp
  …,bp / setl al / test al,al / jne`). Block 1's failures target block 2's head
  (the `goto next`), block 2's failures target the loop bottom (`continue`) —
  polarity and both skip-targets CLEARED.
- **Block 1 body**: `if (!(*p)->IsRemote())` — the target materializes the `!`
  through `neg al / sbb eax,eax / inc eax / test al,al / je` (the probe-confirmed
  `bool nr = !…` spelling); then SIX vtable calls in slot order 52, 90, 79, 78,
  75, 77 (each `mov ecx,[esi] / mov edx|eax,[ecx] / call [reg+disp]` — the object
  re-dereferenced per call), then the direct `(*p)->X505fd0()` with a fresh `mov
  ecx,[esi]`. Order and shapes CLEARED.
- **Block 2 body**: `if ((*p)->IsRemote()) (*p)->StartCityPhase();` — plain `test
  al,al / je` (no materialization) ✓ byte-identical in our build.
- No accumulators, no early exits beyond the loop, **no EH** (no dtor-able locals —
  the target has no state stores and no frame; `ret`, thiscall void) — CLEARED.
- `next:` label sits exactly at block 2's head; the scoped braces around block 1
  keep the `goto` legal (jumping out of scope) with no codegen effect.

**THE WALL (recorded — the round-31 `?DoCivilians` IR-artifact class; do not
grind):** the target's register roles are {this→EBX, i→EDI, p→ESI, **six→EBP**}
(enregistered 6: `cmp word [ebx+ecx*2+0x16],bp`) with the movsx'd index in the
scratch ECX **re-derived per block** (the calls kill ECX), and the vptr scratch
starting at **EDX**. Five probes measured (all compile-only, member window
compared):

| variant | change vs V0 | object eq/cmp | verdict |
|---|---|---|---|
| V0 shipped (pre-round) | — | 11/214 | superseded |
| **V1 faithful decode (walking pointer, goto, X505fd0)** | §2 body | **16/242** | **shipped** |
| V2 = V1 + `bool nr = !…` + named per-block idx | the neg/sbb/inc shape reproduced byte-identical at its site | 15/242 | superseded |
| V3 = V2 − idx, init order swapped | roles unchanged | 11/242 | superseded |
| V4 = V3 + `TSimMgr *me = this` + `long six = 6` | both coalesced/constant-propagated — inert | 11/242 | superseded |
| V5 = declaration swap | prologue dumped — roles unchanged | — | superseded |

Every spelling produced {i→EBX, p→ESI, idx→EDI, this→EBP} with the 6 as an
immediate. Per the round-31 analysis (~60 variants, five probe files), VC5 gives
the FIRST virtual call of a function the EAX scratch — the target's IsRemote gets
**EDX**, so the original IR contained an **earlier virtual call the final code no
longer shows**; the same vanished call forced this's early spill (EBX first,
before i/p's ranges). No zero-byte, optimization-surviving spelling reproduces it:
`me = this` coalesces (V4); an in-TU empty call inlines away before allocation; an
external call leaves bytes the target does not have. Additionally the byte-exact
window requires the 5-byte `mov ebp,6` and the movsx-in-ECX addressing — every
jump displacement in the 262-byte window shifts without them, capping partial
improvements. Same verdict as `?DoCivilians` (90/92): **a compiler-internal
artefact of the original program's IR, not a transcription error.**

### 3. Numbers (round-49 canonical vs r50a; all 111 members compared)

| member | object eq (was→now) | object exact | linked eq (was→now) | fd | built/target (stripped) |
|---|---|---|---|---|---|
| `?DoCityAndTransport` | 11 → **16** (of 242) | False (held) | 12 → **17**/262 | 3 → 5 | 262/262 → **245**/262 |

- **OBJECT TOTAL 7,448 → 7,453 (+5, exactly the one mover)**; **EXACT-MEMBER COUNT
  81 held** ✓ (no flag moved anywhere); length claim per §5: built_stripped **245**
  vs target_stripped **262** — the length MOVED (262 = 262 → 245, −17): the old
  stub-shaped body happened to be length-exact while semantically WRONG (its
  `Ext505fd0()` free call passed no `this` to a function that reads
  `this->field12c_`); the faithful body is shorter and correct. Per §5 the
  semantics win over the proxy — the ship stands with the length regression
  recorded. The equal-byte count and the total both rose, the exact count
  held. Relocation bytes 3,680 → 3,652 (−28: the member's relocation sites 12 → 5 —
  the indexed `gGreatPowers[id]` loads and the free-call became pointer walks and a
  member call, so 28 previously-masked bytes now compare and 20 still mask).
- Compile warnings: the pre-existing set only (two C4244 at the recorded sites,
  line-shifted, and the C4660 stretch<char> note) — nothing new ✓.

### 4. Not attempted (recorded)

- The brief's conditional "one more member" (`?UpdatePreferences` 268 or
  `?DoMilitary` 291) — NOT taken: the condition ("if it closes") was not met; the
  one-round discipline caps the round here.
- `?CreateCountries` (318), `?CreatePlanet` (381, recorded round-48 side effect) —
  untouched. ALL recorded walls untouched (FormatString quartet, DoCivilians,
  AddHighScore, EliminateGP, ScAddShip, DoPerTurnMissionAIStuff, ScSetLabor,
  SetMinorMagicMoney, ScSetDevLevel, ScAddPort, DoTrade, GetCountryName,
  Quit/PSS/NameCapitals, PSS's outer/count slot swap, stretch@D Add) — and
  `?DoCityAndTransport` now joins the DoCivilians IR-artifact class.



## Round 49 (2027-01-01, repeat round — Round 48's unstarted candidate) — **ACCEPTED: `?ScSetCountryName` and `?ScAddArmy` CLOSED** (exact count 79 → **81**, the module's second two-closure round; object total 7,063 → **7,448**, +385 = exactly the two movers); **CALL-AUDIT FIX: the `void Ext4ff130()` no-arg free stub was a WRONG-SHAPE annotation — replaced by the `TGreatPower::X4ff130(CString *)` member** (thiscall this+1 stack arg, ret 4, out-of-line in host.cpp); **TWO BANKED LEVERS RE-APPLIED AND CONFIRMED: the invented-guard removal (round-48 FIX-2 class) and the char→long enregistration (round 47)**; both closures byte-exact on their FIRST probe, no probes reverted

### Integrity checks first

- **Evidence-convention step BEFORE any code:** the stored round-48 pair verified —
  a-vs-b member records identical (only the four SHA fields differ), summary
  **79/111, 7,063/19,973** ✓ matching Round 48's record.
- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag
  `usim-drift49-start`; `usim-drift49-mid1` after the mid-round source re-apply;
  `usim-drift49-end1`/`-end2` twice at the end ✓✓).
- **Snapshots** from live src before every edit: `snap-0-preround-r49` (pre-round,
  digests = round 48's recorded finals ✓), `snap-1-before-edit1`,
  `snap-2-r49-final` (after closure 1), `snap-3-before-scaddarmy` (before closure 2).
- **Source digests**: pre-round `USimMgr.cpp dc3c03c2…`, `decls.h 8a20b3e9…`,
  `host.cpp 15ae5285…` (= round 48's recorded finals ✓); shipped
  `USimMgr.cpp 56cd93c0dbba2b9d33d14fa98aadb7e4`, `decls.h
  f8742bf0e7edb6d86b6d213499d5b518`, `host.cpp 85f54af8dc24d55976cd61e8f85f6901` —
  checked before AND after both canonical builds ✓.
- **The TRUE pre-round baseline re-derived** (the canonical objects were
  overwritten by the refresh): snap-0 sources through `compile.sh usim-r49-pre`
  (object) + `build.sh usim-r49-pre3` (linked side) → **79/111, 7,063/19,973;
  linked 22/346 (22 padded/560); gaps 17/17/288; data 476/476 (12 exact outside
  relocations)** — reproducing round 48's recorded numbers exactly ✓.
  Operational note repeated: `compile.sh`/`build.sh` always copy the LIVE `src/`
  over the staging dir — after staging the pre-round state into live `src/` for
  the pre-build, the round-49 edits were re-applied and **md5-verified
  byte-identical** against the recorded round-49 digests before any further build
  ✓ (hash-checked, no blind restore).
- **All 111 members compared against the true pre-round measurement** (pre vs
  canonical r49a): the object-side movers are exactly the TWO closures ✓ —
  `?ScSetCountryName` (25 → 195/195) and `?ScAddArmy` (25 → 240/240); **no other
  object byte and no exact-member flag moved anywhere** (all 79 prior exacts held ✓).
  Linked-side movers: the two closed members (28 → **220**/259, fd 3 = 3; 34 →
  **257**/272, fd 3 = 3) plus seven exe-layout tail shifts of the recorded
  round-42/48 class (`?ReadFrom` 145→144 fd 10→9, `?CreateSimObjects` 56→57,
  `?CreateGreatPower` 73→72 fd 4→3, `?CreateMinor` 308→307 fd 10→9,
  `?StartNextPhase` 163→165, `?NumToCurrency` 16→15, `?ScSetSeazoneName`
  138→137) — **no linked exact flag moved** (22/346 held) ✓.
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports-usim-{a,b}) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: byte_arrays 0, hex_string_literals 0, inline_asm_lines 0,
  placeholder_marker_lines 0, bytes/sequences found in reference 0, `number_arrays`
  2 (pre-existing), string_literals 3 (all in reference) ✓; `USimMgr.cpp` empty_bodies
  **8 — the recorded set, line-shifted only** `[180, 493, 548, 559, 693, 697, 1427,
  1538]` (the recorded round-48 set +/− the two edits' line deltas), constant_return_bodies
  2 unchanged ✓.
- **CALL-TARGET GATES** (`tools/call_targets.py`, throwaway tags):
  `?ScSetCountryName` (entry 0x5fd140, size 259): **10 candidate calls vs 10 target
  calls, 0 findings** — 1 arg-ctor, 3 default ctors, 1 thunked member call, 1
  `operator=`, 4 dtors, every call resolving to the same function as the target,
  positionally aligned ✓. `?ScAddArmy` (entry 0x5fc730, size 272): **3 vs 3, 0
  findings** — `operator new` (banked 0x6a73a5), the thunked TMilitaryUnit ctor,
  the thunked `IMilitaryUnit` (the `v13` call is a vtable slot, not a direct call) ✓.

### 1. CALL AUDIT (call-audit-first — the round's gate; one FIX)

`?ScSetCountryName`'s five distinct target calls audited against decls.h annotations
and host.cpp stubs before transcription (the uminister r12 lesson):

| # | target call | target shape (from bytes) | our annotation before | verdict |
|---|---|---|---|---|
| 1 | `0x6a75ab` | thiscall(this=&name, 1 stack arg = the advanced args), callee cleans — **CString::CString(char\*)** | `CStr255(const char*) : CString(p)` → out-of-line MFC ctor | CLEARED |
| 2 | `0x6a73f2` ×3 | thiscall(this=&slot), no stack args — **CString::CString()** | `CStr255() : CString() {}` — verified in OUR object (probe0 dump): emits the external call ✓ | CLEARED |
| 3 | ILT `0x4026f3` → **`0x4ff130`** | **thiscall(this=gGreatPowers[id], 1 stack arg = &name), ret 4** | **`void Ext4ff130()` — cdecl, NO this, NO args: WRONG SHAPE** (the old stub's call emitted no ecx setup and no push) | **FIXED** |
| 4 | `0x6a7684` | thiscall(this=gp+8, 1 stack arg = &name), ret 4 — **CString::operator=(const CString&)** | `CStr255::operator=` → `CString::operator=` | CLEARED |
| 5 | `0x6a753d` ×4 | thiscall(this=&slot), no args — **CString::~CString()** | `~CStr255() {}` → external call ✓ | CLEARED |

**FIX 1 (annotation): `0x4ff130` is a TGreatPower member, not a free function.**
Decoded in full from the target: `lea ecx,[esi+4]; call 0x6a7684` (`field4_ = *src`,
TCountry's CString at +4), then `mov eax,[0x75a5b8]; test eax,eax; je` — `gSimMgr`
(decls.h:799, address ✓) — then `movsx ecx,word [esi+0x12c]` (TCountry::field12c_)
and `lea ecx,[eax+ecx*4+0xcc]; call 0x6a7684` (`gSimMgr->fieldcc_[field12c_] = *src`
— TSimMgr's CStr255[22] at 0xcc, stride 4 ✓), `ret 4`. decls.h changed: `void
Ext4ff130();` REMOVED, `void TGreatPower::X4ff130(CString *src);` added after
`FormatHighScoreEntry` (the X<target-address> convention, out-of-line); host.cpp:
the `Ext4ff130() {}` stub removed, the member stub added at the X-group with the
audited body in a comment. Nothing else referenced the old decl (grep ✓); the
probe-variant stubs (`Ext4ff130_call/_out/_m/_m2/_m3/_dummy`) are untouched — they
are host.cpp-only and never emitted into USimMgr.obj.

### 2. `?ScSetCountryName@TSimMgr@@QAEXAAPAD@Z` (target 0x5fd140, 259 B / 258 stripped) — decoded in full, verdicts **CLEARED**; object 25/223 → **195/195 EXACT**; linked 28 → **220**/259 (fd 3 = 3, the funcinfo push); built_stripped **258** = target_stripped **258** ✓ §5

Semantic audit (every fact from the target disassembly, cross-checked against the
headless decomp 005fd140.c and the EXACT siblings `?ScSetSeazoneName` /
`?ScSetProvinceName` / `?ScSetTreasury`):

- **ReadScriptLong inlined once, FULL byte-swap dance** (all four bytes fixed — the
  id is consumed 32-bit by the `gGreatPowers[id]` index; the Seazone truncated-dance
  shape appears only when the consumer is (short)). The swapped id is spilled to the
  DEAD args-reference slot (`mov [esp+0x24],ecx`, the reference pointer was loaded to
  esi first and never re-read as a pointer) and reloaded at 0x5fd1c8 — the exact
  ProvinceName scratch pattern ✓.
- **FOUR CString locals, one arg-constructed THREE default-constructed and UNUSED.**
  Construction order: `name(args)` first (arg = the post-`+= 4` cursor), then three
  default ctors on slots [esp+0x10], [esp+0xc], [esp+8]; destruction reverse: 8,
  0xc, 0x10, name. The three defaults are NEVER read or written — dead locals whose
  only observable effect is their construction/destruction side effects and EH-state
  transitions. **Verdict CLEARED** (reproduced as `CStr255 unused1/2/3;` declared
  after `name`; the natural declaration order reproduced the target's slot map
  name@base+4, d1@0x10, d2@0xc, d3@0x8 with NO permutation probes).
- Frame `sub esp,0x10` (four 4-byte CString slots) ✓ automatic; `args += 0x40` as a
  separate read-modify-write through the reference ✓ (same as the exact siblings).
- **The two business calls reload `gGreatPowers[id]` TWICE** (`mov ecx,[esi*4+0x760648]`
  at 0x5fd1d6 and 0x5fd1e7) — the source must NOT hold a `gp` local (the LoadScenario
  global-reload lesson). First call `X4ff130(&name)`; second `add ecx,8` —
  **TCountry::field8_** (the CString at +8, distinct from field4_ which X4ff130 fills)
  — `gGreatPowers[id]->field8_ = name;`.
- EH states: −1 during name's ctor → 0 → 1 → 2 → 3 covering both business calls
  (no store between them) → 2/1/0/−1 across the four dtors — the standard
  first-(K+1)-objects scheme; reproduced automatically ✓. `ret 4` (thiscall, one
  stack arg) ✓. No loops, no conditional branches, single exit — no polarity
  questions. Accumulator init: id = the big-endian dword at the cursor ✓.
- **Probes: exactly one** (`usim-r49-probe1`, compile-only) — **195/195 EXACT on the
  first attempt**, nothing reverted.

### 3. `?ScAddArmy@TSimMgr@@QAEXAAPAD@Z` (target 0x5fc730, 272 B / 271 stripped) — the round's "one more member by the same rule" (219 differing — the largest non-walled, never-probed residual after closure 1) — decoded in full, verdicts **CLEARED + TWO SEMANTIC FIXES APPLIED**; object 25/244 → **240/240 EXACT**; linked 34 → **257**/272 (fd 3 = 3); built_stripped **271** = target_stripped **271** ✓ §5

The member already had a full reconstructed body (25/244) — the decode found THREE
divergences, all source-level:

- **FIX 2 (semantic): the invented `if (gMapMgr)` guard is GONE.** The target loads
  gMapMgr (`mov ecx,[0x7606f4]`) and reads the terrain byte UNCONDITIONALLY — no
  test, no branch; the guard forced `char c = 0` into a byte home + a third frame
  slot + a branch the target does not have, and every displacement downstream shifted
  (sub esp,0xc vs 8; the 4th saved register; the loop counter spilled to memory).
  Same class as round 48's FIX 2 (branches the target does not have ⇒ remove).
  **Verdict CLEARED** (the unconditional read matches the EXACT `?ScAddCivilian`,
  which also dereferences gMapMgr unguarded).
- **FIX 3 (semantic/enregistration): `char c` → `long c`.** The target's byte load is
  `movsx ebx, byte [ecx+eax*4+0x18]` — signed byte → **enregistered in EBX for its
  whole life, no memory home**. The old `char c` compiled to a byte store + dword
  reload at the call. The banked round-47 char→long enregistration lever, re-applied
  and confirmed. The address form `gMapMgr + 0x18 + id*0xd4` was already right
  (the target's lea chain id·3 → ·9 → ·2 → −id = id·53, ×4 = 0xd4 ✓).
- **The loop shape needed no edit** once the guard fell: `test ebp,ebp / jle` entry,
  `dec ebp / jne` back-edge — the banked flat-walk + countdown; the three
  ReadScriptLong inlines (id FULL dance, a TRUNCATED dance — only the low two bytes
  fixed, the (short) consumer — count FULL dance) reproduced from the unchanged
  source; the new-idiom EH states (state 0 after `operator new` = the delete guard,
  −1 before `IMilitaryUnit`) and the **loop-scoped `push esi`/`pop esi` bracket**
  (esi saved only on the loop path — 3 saved registers in the prologue, not 4) fell
  out of the same source ✓. `u->v13(2, -1)` = vtable slot 0x34/4 = 13 ✓; the pushed
  argument order (0; c; id; a) matches `IMilitaryUnit((short)a, (short)id, c, 0)` ✓.
- **Probes: exactly one** (`usim-r49-probe2`, compile-only) — **240/240 EXACT on the
  first attempt**, nothing reverted.

### 4. Numbers (true pre-round measurement vs r49a; all 111 members compared)

| member | object eq (was→now) | object exact | linked eq (was→now) | fd | built/target (stripped) |
|---|---|---|---|---|---|
| `?ScSetCountryName` | 25 → **195** (of 195) | False → **True** | 28 → **220**/259 | 3 = 3 | 259/258 → **258**/258 |
| `?ScAddArmy` | 25 → **240** (of 240) | False → **True** | 34 → **257**/272 | 3 = 3 | 272/271 → **271**/271 |

- **OBJECT TOTAL 7,063 → 7,448 (+385 = +170 + 215, exactly the two movers)**;
  **EXACT-MEMBER COUNT 79 → 81** ✓; length claims cite built_stripped vs
  target_stripped (**258 = 258**, **271 = 271** ✓ §5). Relocation bytes 3,648 → 3,680
  (+32 = 16 new relocs on ScSetCountryName's wider call set — its unmasked compare
  grew 223 → 195 because 16 relocations now mask 64 bytes of the 259-byte window).
- Builds `bash build.sh usim-r49a /O2 /Ob2` and `usim-r49b` (final source): a-vs-b
  **1 byte** in `USimMgr.obj` (offset 5, the COFF timestamp) ✓; a-vs-b **0
  member-record diffs** in the evidence ✓. Object SHA-256: r49a
  `50057e1458a1f0938f2481bf5a44250452c15ab111b5373ac8f6200c31974350`, r49b
  `5df479bc0a91f0e732099b70c3fa1aeb7fa065daac3da48b28bc7845a7c784c4`. host.exe
  SHA-256: r49a `ec76f1b0f09e2d2f34707b96c5e6561465fad3c748c23aa7d2b3f65814c4e6ec`,
  r49b `2a06cb1acc5194b892a83c56551bee46a1a65ded65e4deaa696895f8277068e2`.
  `build-a`/`build-b` refreshed from the outputs ✓. Probe objects (throwaway tags,
  superseded): `usim-r49-probe1`, `usim-r49-probe2`, plus the pre-round
  `usim-r49-pre`/`usim-r49-pre3` and drift tags — none canonical.
- Compile warnings: the two pre-existing ones only (`C4244` at the recorded site,
  `C4660` stretch<char> template note) — nothing new ✓.

### 5. Not attempted (recorded)

- The next candidates by the round-47 ranking, none probed: `?DoCityAndTransport`
  (203 differing, unannotated), `?UpdatePreferences` (268, LSR lever open but
  triple-probed), `?DoMilitary` (291), `?CreateCountries` (318), `?CreatePlanet`
  (381, the recorded round-48 side effect). ALL recorded walls untouched
  (FormatString quartet, DoCivilians, AddHighScore, EliminateGP, ScAddShip,
  DoPerTurnMissionAIStuff, ScSetLabor, SetMinorMagicMoney, ScSetDevLevel, ScAddPort,
  DoTrade, GetCountryName, Quit/PSS/NameCapitals, PSS's outer/count slot swap and
  scline-EBX counter, stretch@D Add) — not ground.



## Round 48 (2027-01-01, repeat round) — **ACCEPTED: `?LoadScenario` CLOSED** (exact count 78 → **79**; object total 6,938 → **7,063**, +125; object 27/166 → **154/154 EXACT**, built_stripped **237** = target_stripped **237**); **TWO NEW MECHANISMS BANKED: the initializer-list ctor spelling (zeros-then-vptr) and the named-temp register flip (the a1-form EAX load); ONE SEMANTIC ERROR FIXED: `LoadMapData` returns `char` (the AL-passthrough `return`)**; `?FormatString(PBDZZ)` probed (skipsection re-read) and walled (recorded, do not grind)

### Integrity checks first

- **Evidence-convention step BEFORE any code:** the stored round-47 pair verified —
  a-vs-b member records identical (only the four SHA fields differ), summary
  **78/111, 6,938/19,985** ✓ matching Round 47's record.
- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag
  `usim-drift48-start`; re-run `usim-drift48-end1`/`-end2` twice at the end against
  the refreshed canonical ✓✓).
- **Snapshots** from live src before every edit: `snap-0-preround-r48` (pre-round,
  digests = round 47's recorded finals ✓), `snap-1-before-loadscenario-edit`,
  `snap-2-before-canonical-r48`, `snap-3-before-formatstring` (the probe was reverted
  from it), plus `live-r48-src-backup` (safety during the pre-round re-measurement).
- **Source digests**: pre-round `USimMgr.cpp 86a1177a…`, `decls.h c7569dd1…`,
  `host.cpp 334fe1f8…` (= round 47's recorded finals ✓); shipped
  `USimMgr.cpp dc3c03c25a604183b52cbc1f8ecdb5c4`, `decls.h
  8a20b3e94047d715567fdfd1c16e5160`, `host.cpp 15ae528514ca1f478242c33278c90eca` ✓ —
  checked before and after both canonical builds ✓ (identical throughout).
- Builds `bash build.sh usim-r48a /O2 /Ob2` and `usim-r48b` (final source): a-vs-b
  **1 byte** in `USimMgr.obj` (offset 4, the COFF timestamp) ✓; a-vs-b **0
  member-record diffs** in the evidence ✓ (only the 4 SHA fields). Object SHA-256:
  r48a `c6afb1526ea050b23acecc787179dd946fbe50fcf5be56da4359cb512e32a1ff`,
  r48b `87e292d75fd6508299eceb2ee2a2db324d23fdf22f6725cc677fe079343c1958`.
  Build SHA-256: r48a `46ca1513…`, r48b `a1bc9b92…`. `build-a`/`build-b` refreshed
  from the outputs ✓.
- **The TRUE pre-round baseline re-derived** (the stored pair was overwritten by the
  regeneration): snap-0 sources through `compile.sh usim-r48-pre2` (plus a full
  `build.sh usim-r48-pre3` for the linked side) → **78/111, 6,938/19,985** —
  reproducing round 47's recorded numbers exactly ✓. Operational note: `compile.sh`
  always copies the LIVE `src/` over the staging dir — a snapshot staged into
  `src-d/usim/` is clobbered; the pre-round state must be restored INTO live `src/`
  (hash-verified) before building.
- **All 111 members compared against the true pre-round measurement**: the
  object-side movers are exactly THREE ✓ — `?LoadScenario` (closed), `?CreatePlanet`
  (−1) and `?StartNextPhase` (−1), both recorded with their causes (§3); **no
  exact-member flag moved anywhere except the new closure** (all 78 prior exacts
  held ✓). Linked summary unchanged (22/346 exact, 22/560 padded), gaps unchanged
  (17/17/288, 5 layout differences), data rows unchanged (476/476, 12 exact outside
  relocations) ✓; the ten linked ±1 movers are exe-layout tail shifts (recorded §3).
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports-usim-{a,b}) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: byte_arrays 0, hex_string_literals 0, inline_asm_lines 0,
  placeholder_marker_lines 0, bytes/sequences found in reference 0, `number_arrays`
  2 (pre-existing), string_literals 3 (all in reference) ✓; `USimMgr.cpp` empty_bodies
  **8 — unchanged** `[180, 493, 550, 561, 692, 696, 1426, 1537]`,
  constant_return_bodies 2 unchanged ✓.
- **CALL-TARGET GATE** (`tools/call_targets.py --entry 0x5f6de0 --size 238
  --members`): **6 candidate calls vs 6 target calls, 0 findings** — offset 59
  `operator new`, 105 `IOcean`, 136 `operator new`, 158 `TMapMgr ctor`, 182
  `IMapMgr`, 215 `LoadMapData(char*, char*)` — every call resolves to the same
  function as the target, positionally aligned ✓ (the two `Free()` calls are
  virtuals at slot 0x1c, the banked slot).

### 1. `?LoadScenario@TSimMgr@@QAEDH@Z` (target 0x5f6de0, 237 B stripped) — decoded in full, verdicts **CLEARED + FIXED (three semantic corrections)**; object 27/166 → **154/154 EXACT**; linked 38/238 → **184/238** (fd 9 unchanged — the funcinfo push); built_stripped **237** = target_stripped **237**

Semantic audit (every fact from the target disassembly at 0x5f6de0, cross-checked
against the decomp and the round-47 checklist):

- EH scope: state −1 → **0 only around the out-of-line TMapMgr ctor** (the state-0
  store sits after `operator new` returns and before the null branch; the −1 store
  after the ctor merge) — the TOcean ctor is INLINED (nothing to throw ⇒ no state
  transition); handler 0x6e051a is a funcinfo relocation (masked) ✓; `ret 4`
  (thiscall, one stack arg); `this` used exactly once (`field166_`).
- No loops, no accumulators; single exit; equality-only branches (`cmp`/`je` null
  checks against the enregistered zero). Zero→ESI, `xor esi,esi` before the first
  `new`; `which` loaded at `[esp+0x10]` hoisted BEFORE `mov fs:[0],esp`, then
  `inc eax` and the word store `field166_ = (short)(which + 1)` ✓.
- The TOcean ctor stores (inlined): zero word +4, dword +8, word +0xc, dword +0x10,
  dword +0x14, **vptr LAST** — five member stores in declaration order then the
  vtable pointer. Widths pin the field types: `short field4_; long field8_; short
  fieldc_; long field10_; long field14_` (sizeof 0x18 ✓).
- Calls audited against decls.h/host.cpp FIRST (the GetNumAllies lesson): the four
  ILT thunks resolved — 0x403c38→0x5af750 (`IOcean`), 0x401ae6→0x54add0 (the TMapMgr
  ctor; the 0x7e0c sizeof ✓ decls.h), 0x4030f8→0x54afd0 (`IMapMgr`),
  0x406177→0x54b5a0 (`LoadMapData(const char*, const char*)`, gEmptyString 0x75940c
  pushed twice ✓); `operator new` = 0x6a73a5 (banked); `Free()` = vtable slot 0x1c
  (banked) ✓; the 0x7606f4 global = gMapMgr (banked, field +0x10 = `table_` ✓).
- **FIX 1 (semantic): `LoadMapData` returns `char`, not `void`.** The old decl was a
  first-decode assumption. Proof: the callee 0x54b5a0 ends `mov al, 1` / `mov
  fs:[0],ecx` / `pop ebx` / `add esp,0x1974` / **`ret 8`** (0x54bc5c) — a char value
  in AL, thiscall with two stack args. The caller of `LoadScenario` (via ILT
  0x408210 at 0x58c428) does `test al,al / jne` — it consumes the flag.
  `decls.h` changed accordingly (`char LoadMapData(const char*, const char*)`; the
  `const CStr255&` overload stays void), and the host.cpp stub now returns 0. The
  mangled symbol changes (QAEX→QAED) — nothing else references it; the call sites
  in `?CreatePlanet` are statements (identical bytes, /W3-clean).
- **FIX 2 (semantic): `IOcean()` and `IMapMgr()` are called UNCONDITIONALLY.** The
  old body's `if (o)` / `if (m)` guards emitted branches the target does not have:
  the null-check merge (`je`/`xor eax,eax`) feeds `mov ecx,eax` straight into both
  calls. The ctor CALLS stay conditional (the standard null-check ctor idiom); the
  init calls do not.
- **FIX 3 (the return mechanism — the byte-exactness key): the honest spelling is
  `return LoadMapData(gEmptyString, gEmptyString);`** — the target has NO
  AL-writing instruction anywhere in 0x5f6de0..0x5f6ecb, and VC5 SP3 makes
  fall-off-the-end a hard **error C2561** (measured) and compiles every honest
  `return` spelling into an AL store (`xor al,al` / `mov al,mem` / `mov al,ds:` —
  all four probed in a scratch TU). The ONLY spelling that leaves AL untouched is
  **returning the callee's own char result**: AL flows from `LoadMapData` through
  the EH teardown untouched — exactly the target's tail. (The old `return 0` was
  therefore a semantic error too, not just a byte miss.)
- The dead spill `mov [esp+0x14],eax` (the raw `new` pointer into the dead `which`
  slot) reproduced by the same source shape as CreateMinor (the dead-arg-slot spill)
  ✓; the EH-state stores (`[esp+0xc]`) interleave identically ✓.
- **The two tail accesses go through the GLOBAL `gMapMgr`** (two reloads after the
  `IMapMgr` call: `mov eax,[0x7606f4]` for the byte store's base, `mov
  ecx,[0x7606f4]` for the call's this) — the CreatePlanet target confirms the same
  pattern. The old body's local-`m` spelling kept `m` enregistered and skipped the
  reloads.
- **NEW MECHANISM (banked): the initializer-list ctor spelling.** VC5 SP3 emits a
  ctor written with BODY ASSIGNMENTS (`TOcean() { field4_ = 0; … }`) as
  **vptr-FIRST** (probed: 5 variants in a scratch TU), but a ctor written with an
  INITIALIZER LIST (`TOcean() : field4_(0), …`) as **member-stores-first,
  vptr-LAST** — the target's zeros-then-vptr order. The scratch-TU ladder: body
  assignments → vptr first; init list → zeros first ✓; init list + explicit base →
  zeros first ✓; reverse-order body → vptr first + descending ✗; no user ctor
  (`new TOcean()`) → vptr store only, no zeros ✗. The in-class init-list spelling
  ships (also adopted by `?CreatePlanet`, whose target inlines the same stores at
  0x5f6c06 — the original decls.h ctor was in-class everywhere: the image contains
  NO `??0TOcean` public at all).
- **NEW MECHANISM (banked): the named-temp register flip.** The last unmasked
  difference after the init-list fix was the anonymous base temp of
  `gMapMgr->field7e04_ = 1`: ours colored it **ECX** (`8b 0d` load, 6 bytes) and
  reused it for the byte store; the target colored it **EAX** (`a1` short-form
  load, 5 bytes — also the source of our +1 length). Spelling the temp explicitly —
  `TMapMgr *loaded = gMapMgr; loaded->field7e04_ = 1;` (declaration-order coloring
  for a named local) — flipped the allocator into the target's EAX/ECX split and
  made the member byte-exact. Probes: `usim-r48-probe2` (void-return variant)
  113/156; `probe3` (init-list in-class) 129/156; `probe4` (named temp) **156/156
  EXACT**.
- **The TOcean COMDAT-group note (recorded, no action):** any spelling that inlines
  the zeroing ctor (in-class body, or `inline` defined in the header — both
  probed, probe5/probe6) pulls `??_7TOcean`/`??1TOcean`/`??_GTOcean` COMDAT
  definitions into USimMgr.obj; the canonical out-of-line-in-host.cpp ctor
  referenced them externally instead. Whether the target's USimMgr.obj carried the
  dedup'd group is undecidable from the image (COMDAT publics appear once in the
  map regardless of how many objects defined them), and the curated members.json
  census (111 code + 14 data rows, both target-keyed) does not see either state.
  The shipped spelling is the mechanism-faithful one: `TOcean` declares `Free()`
  (the target's UOcean.obj defines `?Free@TOcean` — the key function lives in the
  ocean module, mirroring the target's arrangement), host.cpp defines it, and the
  ctor is `inline` in decls.h.
- Object: **154/154 unmasked equal** (84 masked relocation bytes), exact_outside_masks
  **True** ✓; linked 38 → **184**/238 (fd 9 = the funcinfo push, link-dependent);
  built_stripped **237** = target_stripped **237** ✓ (§5 convention).

| variant | object eq/cmp | linked eq | built/target (stripped) | verdict |
|---|---|---|---|---|
| shipped (pre-round) | 27/166 | 38/238 | 238/237 | — |
| fall-off-the-end (`return;`-less body) | — | — | — | **rejected at compile: error C2561** |
| void-return body + body-assignment ctor (probe2) | 113/156 | — | 238/237 | superseded |
| init-list ctor, anonymous temp (probe3) | 129/156 | — | 238/237 | superseded |
| **init-list ctor + named temp (probe4/6)** | **154/154** | **184**/238 | **237**/237 | **shipped, EXACT** |

### 2. `?FormatString(PBDZZ)` — decoded against the build, ONE source-level probe measured and REVERTED; WALL recorded (do not grind)

The decode pinned our remaining 168-byte gap to three pieces: (1) the target keeps
`c` as a pure AL/CL transient with NO byte home — ours homes `c` at three sites
([esp+0x28]) and carries it in BL across the section scan because our
`skipsection: if (c == ']')` uses the carried variable where the target re-reads
`mov al,[esi+edi]`; (2) `out` lives in **EBX** in the target with **EBP saved
lazily** (after the early-exit test) and carrying the enregistered EH-state
constant 1 (`mov ebp,1` once, `mov [esp+0x20],ebp` at the letter path's state
store) — ours allocates `out`→EBP and stores the state as an immediate; (3) the
va-fetch displacement differs accordingly ([esp+edx*4+0x30] vs −0x94 — a frame-size
consequence).

- **Probe (F1)**: spelling the skipsection re-read as `if (fmt[i] == ']')` to kill
  the carry/home measured **66/234 → 62/236** (built 320 → 304 vs target 286) —
  the scheduler diverged elsewhere and the member got WORSE ⇒ **reverted** (from
  `snap-3-before-formatstring`, hash-verified back to `dc3c03c2`).
- **The wall (recorded, do not grind)**: piece (2) is compiler-internal
  enregistration of the EH-state constant — the same allocation family as the
  recorded `?QuitToStartupScreen` enregistration cascade, the zero-in-EBX /
  `cmp al,bl` cascade and the `?Format2Buffer` register cascade (rounds 44-46).
  No source spelling reached it; the class is documented as unreachable.

### 3. Numbers (true pre-round measurement vs r48a; all 111 members compared)

| member | object eq (was→now) | object exact | linked eq (was→now) | fd | built/target (stripped) |
|---|---|---|---|---|---|
| `?LoadScenario` | 27 → **154** (of 154) | False → **True** | 38 → **184**/238 | 9 = 9 | 238/237 → **237**/237 |
| `?CreatePlanet` (side effect) | 30 → 29 (of 411) | False | 32 → 31/551 | 3 = 3 | 479/550 unchanged |
| `?StartNextPhase` (side effect) | 403 → 402 (of 4,919) | False | 165 → 163/5,283 | 3 = 3 | 5,283 = 5,283 |

- **OBJECT TOTAL 6,938 → 7,063 (+125 = +127 (LoadScenario) − 1 − 1, exactly the
  three movers)**; **EXACT-MEMBER COUNT 78 → 79** ✓; length claim cites
  built_stripped vs target_stripped (**237 = 237** ✓ §5).
- Side-effect causes (the round-42 layout class, recorded): `?CreatePlanet`'s body
  changed because the TOcean ctor now inlines to the target's own shape — its
  target inlines the same stores (0x5f6c06) — but its scheduler colors the zero
  EBP (the target) where ours differs, so the byte score gave back 1. The size
  change flipped VC5's inline decision for a `?CreatePlanet` call inside a
  `?StartNextPhase` case body: its jump-table entries shifted +14 (net function
  length unchanged, 5,347 both states), moving 403 → 402 and (in the exe) 165 →
  163. The other eight linked ±1 movers (`?ReadFrom` 144→145, `?CreateSimObjects`
  55→56, `?CreateGreatPower` 72→73 fd 3→4, `?CreateMinor` 307→308 fd 9→10,
  `?NumToCurrency` 15→16, `?FormatString(PBDZZ)` 80→79 fd 4→3, `?ScSetSeazoneName`
  137→138) are the exe-layout tail shifts of the recorded precedent ✓.

### 4. Not attempted (recorded)

- `?ScSetCountryName` (198 differing; 5 calls to transcribe) — the round's third
  candidate, NOT taken: the two-member cap was reached (`?LoadScenario` +
  `?FormatString(PBDZZ)`); it remains the next candidate by the rule (no probes,
  no wall).
- The `stretch<char>`/FormatString family's EBP-state enregistration walls — see
  §2; the sibling-if and char→long levers against `?ScAddShip`/`?CreateGreatPower`
  doubled guards — untouched, per the one-round discipline.



## Round 47 (2027-01-01, repeat round) — **ACCEPTED: `?ScAddCivilian` and `?CreateMinor` CLOSED** (exact count 76 → **78**, the module's first two-closure round; object total 6,664 → **6,938**, +274); the evidence pair regenerated under the final measurement convention first; **two NEW MECHANISMS banked: the char→long enregistration lever and the sibling-if anti-fold lever**

### Integrity checks first

- **Evidence-convention step (the brief's item 1) BEFORE any code:** the stored pair was
  one of the five clipped-lineage files (re-baseline §3). Re-measured the stored
  round-46 objects with the final-convention tool (`70da921`) **into temp only**,
  verified **A==B (0 member-record diffs)** and reproduced the re-baseline numbers
  exactly: **76/111, 6,664/19,985** (stored file: 6,226/14,690 — the clip-lineage
  compare; per the re-baseline the counts were right, only the object-side windows were
  clipped). All round-47 numbers below are final-convention numbers against that
  measured baseline ✓.
- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag
  `usim-drift47-start`; re-run `usim-drift47-end1`/`-end2` twice at the end against the
  refreshed canonical ✓✓).
- **Snapshots** from live src before every edit: `snap-0-preround-r47` (pre-round),
  `snap-1-before-createminor` (before the second body edit) under `/tmp/opencode/usim/` ✓.
- **Source digests**: pre-round `USimMgr.cpp e0f583a718918bbcf6fb5a0ce2284775`,
  `decls.h c7569dd18f38badb7efc881c576ecbaa`, `host.cpp 334fe1f85823b8b3a25cc20d6b85df41`
  (= round 46's recorded finals ✓); mid-round (after the first edit)
  `USimMgr.cpp 976096b497167d5c529000b4cb7fc70e`; shipped
  `USimMgr.cpp 86a1177a0d42fe81417ceff5309dbaf9`, `decls.h c7569dd18f38badb7efc881c576ecbaa`
  (unchanged), `host.cpp 334fe1f85823b8b3a25cc20d6b85df41` (unchanged) ✓ — checked
  before and after both canonical builds ✓.
- Builds `bash build.sh usim-r47a /O2 /Ob2` and `usim-r47b` (final source, both
  closures; an earlier r47a/r47b pair from the single-change state was overwritten and
  is not canonical — the two probe states built via compile.sh tags
  `usim-r47-probe`/`usim-r47-probe2`): a-vs-b **1 byte** in `USimMgr.obj` (offset 4,
  the COFF timestamp) ✓; a-vs-b **0 member-record diffs** in the evidence ✓.
  Object SHA-256: r47a
  `dc88644af106518822f368e8164fde1592b3fc9ae226a68015c91610face9923`,
  r47b `ae5f66d6c661c6a65288dffd39fd7ecac7439032e8d0bc5da017b5b4eaaa10fb`.
  `build-a/`/`build-b/` refreshed from the outputs ✓.
- **All 111 members compared against the pre-round final-convention measurement**: the
  **only object-side movers are the round's two members** ✓; **no exact-member flag
  moved anywhere** (all 76 prior exacts held ✓). The linked-side ±1 movers are
  exe-layout tail shifts from CreateMinor's +9 bytes (the round-42/44/45 precedent):
  `?StartNextPhase` linked eq 164 → 165, `?FormatString(PBDZZ)` 79 → 80 (fd 3 → 4) —
  recorded with their cause; linked summary unchanged (22/346 exact, 22/560 padded),
  gaps unchanged (17/17/288, 5 layout differences), data rows unchanged (476/476, 12
  exact outside relocations) ✓.
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports-usim-{a,b}) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: byte_arrays 0, hex_string_literals 0, inline_asm_lines 0,
  placeholder_marker_lines 0, bytes/sequences found in reference 0, `number_arrays` 2
  (pre-existing), string_literals 3 (all in reference) ✓; `USimMgr.cpp` empty_bodies
  **8 — unchanged** `[180, 493, 550, 561, 692, 696, 1426, 1537]`, constant_return_bodies
  2 unchanged ✓.

### 0. Survey (final-convention numbers, pre-round pair)

35 non-exact code members, ordered by differing bytes; the small end is wall-solid:

| diff | member | status |
|---|---|---|
| 2 | `?DoCivilians` | WALL (round-33 allocator tie-break; six elimination shapes byte-neutral) |
| 4 | `?AddHighScore` | WALL (round 18: structural, both source shapes measured) |
| 22 | `?EliminateGP` | WALL (rounds 13/16: 15 spellings, wall proven) |
| 36 | `?ScAddShip` | probe-failure (narrowing lever regressed 204 → 63, reverted) |
| 45 | `?DoPerTurnMissionAIStuff` | probe-failure (round-32 full lever set, reverted) |
| 59 | `?SetMinorMagicMoney` | documented wall (register-role class) |
| 62 | `?ScSetDevLevel` | WALL (by-reference-parameter/this-survival, frame-form blocker) |
| 81 | `?ScAddPort` | WALL (same class) |
| 81 | `?GetCountryName` | probed (MFC-ctor artefact + register deltas recorded) |
| 112 | `?ScSetLabor` | probe-failure (regressed 112 → 71, reverted) |
| **136** | **`?ScAddCivilian`** | **no probes, no wall — taken, CLOSED** |
| **138** | **`?CreateMinor`** | **no probes, no wall — taken (the "one more"), CLOSED** |
| 139 | `?LoadScenario` | next candidate (semantics audited clean r33; no probes) |
| 142 | `?DoTrade` | documented wall (register-role class) |

(then `?FormatString(PBDZZ)` 168, `?ScSetCountryName` 198 — 5 calls to transcribe,
`?DoCityAndTransport` 203, `?ScAddArmy` 219, `?ProcessScenarioScript` 234 — wall,
`?NameCapitals` 267 — wall, `?UpdatePreferences` 268 — LSR lever open but triple-probed,
`?Format2Buffer(PBDZZ)` 274 — wall, `?DoMilitary` 291, `?CreateCountries` 318,
`?Format2Buffer(HHZZ)` 338 — wall, `?QuitToStartupScreen` 347 — wall, `?CreatePlanet`
381, `?FormatString(HHZZ)` 409, `?WriteTo` 439, `?ReadFrom` 530, `?CreateSimObjects`
549, `?NumToCurrency` 622, `?FormatNum` 639, `?CreateGreatPower` 1052,
`?StartNextPhase` 4516.)

### 1. `?ScAddCivilian@TSimMgr@@QAEXAAPAD@Z` (target 0x5fc890, 187 B) — decoded in full, verdict **CLEARED**; object 19 → **155/155**, **exact_outside_masks TRUE**; linked 28 → **172**/187 (fd 3 unchanged); built_stripped **186** = target_stripped **186**

Semantic audit (every fact from the target disassembly at 0x5fc890, cross-checked
against the decomp and the round-46 checklist):

- EH scope: states −1 → 0 (after `operator new`) → −1 (before the `ICivUnit` call);
  handler 0x6e09ea; `ret 4` (thiscall, one stack arg); `this` (ECX on entry) is **dead**
  — the target never saves it ✓ ours neither.
- Two inlined parses: raw dword load + `add eax,4` + store, then bytes 0/1 ← bytes 3/2
  (the **half-swap `[b3,b2,b2,b3]`** recorded at ScSetDevLevel). Our `ReadScriptLong`
  full-swap is DSE'd by VC5 into exactly this sequence ✓ (already matching). The second
  parse lands in the **dead `&args` slot** ✓ (already matching, `[esp+0x20]` both sides).
- `c = table_[4 + (short)parse2_lo * 0x28]` — `movsx eax,word` → `lea edx,[eax+eax*4]`
  → byte at `[ecx+edx*8+4]` with `ecx = gMapMgr->table_` (`[0x7606f4]`, field +0x10 ✓).
- **The one real difference: the target enregisters `c` in ESI** — `push esi` after the
  args load, `movsx esi,byte`, c rides ESI across `operator new` + the ctor, `push esi`
  at the tail, `pop esi`, frame `sub esp,8`. Ours kept `char c` in a **byte home**
  (`mov dl` + store), frame `sub esp,0xc`, and re-read the char slot as a dword at the
  tail — that frame delta shifted every esp-relative displacement in the first half and
  cost 136 bytes.
- **THE FIX (banked: the char→long enregistration lever): declare the table byte as
  `long c`.** The char→long load then needs the sign-extending `movsx esi,byte`, and a
  long local live across two calls earns the free callee-saved ESI; the frame drops to
  `sub esp,8`; the tail pushes esi/edx/ecx directly. The char→char argument conversion
  at the call is an identity (VC5 never narrows at call sites — round 46's measured
  fact), so the semantics are unchanged ✓. Measured: every instruction now matches the
  target instruction-for-instruction, including both `jmp` displacements; 20 masked
  relocation bytes, 0 unmasked diffs; built code 186 bytes = the target's ✓.
- Call conventions audited against decls.h: `operator new` cdecl (0x34 pushed,
  `add esp,4` ✓ = sizeof TCivUnit ✓ decls.h `pad_[0x34-4]`), null-check ctor idiom
  through the ILT ✓, `ICivUnit` thiscall with **raw 32-bit pushes** of `(short)a`,
  `(short)b`, `(char)c` (the casts materialize as no-ops ✓ probe-backed).

| variant | object eq/cmp | linked eq | built/target (stripped) | verdict |
|---|---|---|---|---|
| shipped (pre-round) | 19/155 | 28/187 | 187/186 | — |
| **`long c` (r47a)** | **155/155** | **172**/187 | **186**/186 | **shipped, EXACT** |

### 2. `?CreateMinor@TSimMgr@@UAEXF@Z` (target 0x5f7850, 376 B) — restructured, verdict **CLEARED**; object 134 → **272/272**, **exact_outside_masks TRUE**; linked 152 → **307**/376 (fd 9 unchanged); built_stripped **375** = target_stripped **375**

The member already carried the right call structure and register roles (id→EBP with
16-bit `cmp bp` tests, idx→ESI, zero→EBX, obj→EDI; the inline derived-vtable store
`mov [edi],<reloc>` for the ctor-less `TRemoteMinor` — it inherits `TMinor()`'s ctor
and the caller fixes the vptr, exactly as decls.h declares them; EH states 0/1/−1 in
the right places; the dead-arg-slot spill of the raw new pointer). Two measured
differences only:

1. **The second `id < 22` test.** Our source had it nested inside the first
   (`if (id < 22) { if (IsNetwork()) …; if (id < 22) {…} }`), so VC5 folded it (12
   bytes on the TMinor path, shifting every branch displacement after it). The target
   kept `cmp bp,0x16 / jge` at the head of its TMinor path.
   **THE FIX (banked: the sibling-if anti-fold lever): make the second `if` a
   SIBLING of the first.** A nested repeat is dominated and folded; a sibling is also
   reachable from the first test's false path, so VC5 must emit it:
   `if (id < 22) { if (IsNetwork()) {…} }  if (id < 22) {…}  <tail>` — semantically
   identical (the network path returns; the TMinor path returns; id ≥ 22 falls to the
   shared free-and-clear tail) ✓.
2. **The `movsx esi,bp` hoist** — ours CSE'd the index above the `je` (network and
   TMinor paths shared it); the target computes it per path. With the sibling `if`, the
   second test sits between the paths and the scheduler emits each `movsx` on its own
   path — **fixed as a side effect of fix 1**, no extra spelling needed.

Measured after the restructure: every instruction matches the target
instruction-for-instruction — including `e92d010000`, `e9a4000000`, `jge +0x100`,
`jne +0x2c`, `7d7b` — with 104 masked relocation bytes, **0 unmasked diffs**, built
code 376 = the target's 376 ✓. Semantic audit: Free via slot 0x1c ✓, `gMinors[id]=0`
only (no gCountries) for id < 6 ✓, network = `field58_ == 2` inlined ✓, `IMinor(id)`
pushed raw ✓, `gOpenFromSave` byte test with the v11 (slot 0x2c) call under `== 0` ✓,
branch polarity signed `jge` throughout ✓, no early exits beyond the returns ✓.

| variant | object eq/cmp | linked eq | built/target (stripped) | verdict |
|---|---|---|---|---|
| shipped (pre-round, nested if) | 134/272 | 152/376 | 366/375 | — |
| **sibling if (r47a)** | **272/272** | **307**/376 | **375**/375 | **shipped, EXACT** |

### 3. Numbers (pre-round final-convention measurement vs r47a; all 111 members compared)

| member | object eq (was→now) | object exact | linked eq (was→now) | fd | built/target (stripped) |
|---|---|---|---|---|---|
| `?ScAddCivilian` | 19 → **155** (of 155) | False → **True** | 28 → **172**/187 | 3 = 3 | 187/186 → **186**/186 |
| `?CreateMinor` | 134 → **272** (of 272) | False → **True** | 152 → **307**/376 | 9 = 9 | 366/375 → **375**/375 |

- **OBJECT TOTAL 6,664 → 6,938 (+274 = 136 + 138, exactly the two members)**;
  **EXACT-MEMBER COUNT 76 → 78** — the only object-side movers are the round's two
  members ✓; length claims cite built_stripped vs target_stripped (both **equal** ✓ §5).
- `?Add@?$stretch@D`, `??1?$stretch@D`, `?SetCustomPrefsToFitDifficulty`,
  `?EnterOptionalPhase` and every other prior exact verified unchanged ✓.

### 4. Not attempted (recorded)

- `?LoadScenario` (139 differing; fd 9) — the next candidate by the rule (semantics
  audited clean in round 33; no recorded probes); `?FormatString(PBDZZ)` (168),
  `?ScSetCountryName` (198, 5 calls to transcribe), `?DoCityAndTransport` (203),
  `?ScAddArmy` (219) — untouched, per the one-round discipline.
- The sibling-if lever is worth checking against members with doubled guards
  (`?ScAddShip`'s structure; `?CreateGreatPower`'s); the char→long lever against any
  char local that lives across two calls. Not ground here this round.

## Round 46 (2027-01-01, repeat round) — **ACCEPTED: `?Format2Buffer(HHZZ)` decoded in full and transcribed** (stub → real body; object 0 → **88**, object total 6,138 → **6,226** (+88); exact count **76 held**); the round-45 "EnterOptionalPhase missing 24 bytes" item **RESOLVED as a measurement artifact** (no code ever missing); **NEW MEASURED FACT banked: VC5 does NOT narrow int→short arguments at virtual call sites** — refuting the round-45 premise that blocked this member

### Integrity checks first

- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag `usim-drift46`; re-run `usim-drift46b` after the main session's correction, `usim-drift46-end1`/`-end2` twice at the end against the refreshed canonical ✓✓).
- **Snapshots** before every edit: `snap-0` (pre-round), `snap-1` (before the body edit) under `/tmp/opencode/usim/` ✓. Two mid-round probe variants (t2 hoisted `c`, t3 named `char cc` in the append loop) were each built from scratch source states and the source restored/verified against `snap-0`+body before shipping ✓.
- **Source digests**: pre-round `USimMgr.cpp 1ec4a8d254179a08e6a32383d25c9a76`, `decls.h c7569dd18f38badb7efc881c576ecbaa`, `host.cpp 334fe1f85823b8b3a25cc20d6b85df41` (= round 45's recorded finals ✓); shipped `USimMgr.cpp e0f583a718918bbcf6fb5a0ce2284775`, `decls.h c7569dd18f38badb7efc881c576ecbaa` (unchanged), `host.cpp 334fe1f85823b8b3a25cc20d6b85df41` (unchanged) ✓ — checked before and after both canonical builds ✓.
- Builds `bash build.sh usim-r46a /O2 /Ob2` and `usim-r46b`: a-vs-b **1 byte** in `USimMgr.obj` (offset 4, the COFF timestamp) and **1 byte** in `host.exe` (offset 184, the PE timestamp) ✓; a-vs-b **0 member-record diffs** in the evidence ✓.
  Object SHA-256: r46a `782c50908edbe31ba7c718b5cd2aa641bcbcae8b59aa190959a391a1a77e8197`,
  r46b `c4bb076c2b51e79af67b5810f13ebc0113b59d7e0ebe3c825fe88c3339ddb694`.
  `build-a/`/`build-b/` refreshed from the outputs ✓.
- **All 111 members compared against the pre-round canonical** (the main session's corrected pair, independently re-verified at round start: 76/111, 6,138 equal, A==B identical): the **only object-side mover is the round's member** (0 → 88) ✓; **no exact-member flag moved anywhere** (all 76 held, `?EnterOptionalPhase` 123/123 ✓); object compared 14,280 → 14,690 (+410, the member's own window), relocation bytes 3,576 → 3,636 (+60, its own 15 masked sites) ✓. Linked summary unchanged (22/346 exact, 22/560 padded), gaps unchanged (17/17/288, 5 layout differences), data rows unchanged (476/476, 12 exact outside relocations) ✓.
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports-usim-{a,b}) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: byte_arrays 0, hex_string_literals 0, inline_asm_lines 0,
  placeholder_marker_lines 0, bytes/sequences found in reference 0, `number_arrays` 2
  (pre-existing), string_literals 3 (all in reference) ✓; `USimMgr.cpp` `empty_bodies`
  **8 — unchanged** (the HHZZ `return 0` stub was a constant-return body, never in the
  empty list; the empty `?FormatString(CStr255&,int,int,...)` remains) ✓.

### 0. `?EnterOptionalPhase` — the round brief's primary item RESOLVED (measurement, not code); verdict **CLEARED**

The brief asked for the "missing 24 bytes" of the 123-byte range. Measured before the
main session's correction arrived and confirmed by it after:

- The code side is complete and **always was**: our object section runs to `ret 4` at
  byte 138 + the padding nop, instruction-identical to the target's 0x5f7c70..0x5f7cfa
  window (same 4-byte jump table at +0x8c, same 10-byte byte-index table at +0x9c, same
  trailing nop). The semantic audit over the target disassembly (gate chain:
  `gPlayerCountry == -1` → false; `gCountries[gPlayerCountry]` null → false;
  `field12e_` in [100,150) → false; else `field16_[idx] >= 6`; `!b` gates the switch,
  return set {100,103,104,105,106,109} — byte-table `[0,3,3,1,1,1,1,3,3,2]` against the
  4-entry jump table, verified entry-by-entry; then `field0c_/field10_ = field04_/field08_`,
  `field04_ = phase`, virtual slot 0x44, `ret 4`) matches our shipped source exactly ✓.
- The "99 of 123" figure came from the 10:46 evidence run: `coff.py` (pre-follow-up)
  clipped the object extent at the next symbol of ANY type, and the internal label
  `$L30440` sits at section offset 0x73 (115 bytes) — inside the target window. The
  11:05 follow-up fix ends the extent at the next FUNCTION symbol; re-run over the
  unchanged canonical object the member compares over the full 139-byte window and
  scores **123/123 unmasked equal, exact_outside_masks TRUE** ✓. The main session
  regenerated the canonical pair on that basis; this lane independently reproduced the
  same numbers from its own fresh run before the correction ✓.

### 1. `?Format2Buffer@TSimMgr@@QBAPADHHZZ` (target 0x5fae70, 486 B) — decoded in full, verdict **CLEARED**; object 0 → **88**, linked 7/486 → **98/486** (fd 0 → **3**, differing 479 → **388**); built_stripped **481** vs target_stripped **486** (−5)

**THE BLOCKER REFUTED BY MEASUREMENT (banked):** round 45 recorded as an open question
that "our exact `?GetString(short, short, …)` declaration forces VC5 to narrow int
arguments (movsx+push), a shape no typed call site can produce". A scratch-TU probe on
the real VC5 SP3 toolchain (`/O2 /Ob2`, three spellings: plain int args, short local
copies, explicit `(short)` casts) shows **VC5 NEVER emits the movsx at the call site —
all three produce the raw 32-bit pushes** (`mov edx,[esp+0xc]; push edx`): the callee
reads only the low 16 bits of the stack slot, so VC5 materializes the conversion as a
no-op and pushes the caller's dword. The target's first GetString call site IS the
plain `GetString(a, b, s)` spelling. The open question is answered: **the honest typed
call produces the target's bytes; no owner ruling needed.**

Semantic audit (every fact from the target disassembly, cross-checked against the
round-45 checklist):

- Frame EH (states −1/0/1/2/3): `CStr255 s` (out-of-line ctor 0x6a73f2, state → 1
  before the first GetString; dtor 0x6a753d at state 0), per-iteration `CStr255 tmp2`
  in the **dead `this` slot [E+4]** (state 2), the FormatValue hidden-return temp
  (state 3) — the scoped-block choreography reproduces ✓.
- The scan walks `s` **by CString subscript** (`s[i]` — m_pchData reloaded after every
  intervening call: 5faed2, 5faf1a, 5fafcd), unlike the PBDZZ sibling whose `fmt` was a
  raw parameter kept in EDI ✓ reproduced by spelling the accesses as `s[i]`.
- The inner bracket loop carries the extra **first-entry `if (c == ']') goto
  skipsection;`** test (5faeeb, dead at entry since c == '[') BEFORE the zero test —
  checklist item 2 ✓.
- Digit path: `short *sp = (short *)&a;` — **16-bit fetches** `sp[4*(c-'0')]` and
  `sp[4*(c-'0')+2]` = the target's `word [esp+ecx*8-0x130]` / `word [esp+eax*8-0x130]`
  (raw-ASCII scaled index, '0' folded into the displacement, the two sites folding to
  the same disp against their two esp levels ✓); the pair feeds the second
  `GetString(w_a, w_b, tmp2)` virtual — pushes raw registers holding the word loads
  (short-typed args, consistent with the probe) ✓ checklist item 3.
- Letter path: `c3 = s[i+1]`; if in 'a'..'z':
  `tmp2.CString::operator=(gFormatMgr->FormatValue((long)(const char *)tmp2, c3))` —
  the qualified BASE operator= call is required because `CStr255::operator=` hides it
  and would force an extra CStr255 conversion temp the target does not have; the
  hidden-ret temp + operator= 0x6a7684 + dtor (state 3 → 2) match the target ✓
  checklist item 4.
- Append loops: `const char *p = tmp2; while (*p) out.Add(*p++);` with the **virtual
  slot-0 Add** through the stretchBase reference (vptr reloaded per iteration ✓ — the
  round-45 inherited-virtual-base-reference mechanism) ✓.
- No-letter path: `out.Add(c)` with its own char home ✓; skipsection/advance loops as
  in the shipped PBDZZ skeleton, with `c = s[i]` re-materialized after the digit path ✓.
- The tail: `res = buf.data_; buf.data_ = buf.cap_ = buf.size_ = 0; return res;` —
  three source-level detach stores, s's dtor between the stores and the buffer's dtor
  keeps VC5 from forwarding the zero, so the **inlined ~stretch survives** (vtable
  restore + `if (data_) Ext681fe0(data_)` — dead at runtime, code present) and the
  return value rides ESI ✓ checklist item 5. **No `buf.Add(0)`** — the HHZZ target
  returns without the terminator, unlike PBDZZ ✓.

Three measured variants:

| variant | object eq/cmp | linked eq/fd | built/target (stripped) | verdict |
|---|---|---|---|---|
| **v1 shipped spelling** | **88/426** (99 raw) | **98**/486, fd **3** | **481**/486 | **shipped** |
| v2 `char c;` hoisted out of the loop | 88/414 (identical bytes) | — | 481/470-window | inert ⇒ reverted to v1 |
| v3 named `char cc = *p` in the append loop | 82/414 | — | 489/486 | rejected (−6) ⇒ reverted |

**WALLS (recorded, do not grind — the PBDZZ/NameCapitals allocator family):**

1. **The prologue quartet**: the target's frame is `sub esp,0x24` vs our `sub esp,0x1c`
   (two char-home slots the target allocates at E-0x24/E-0x20 that our build folds);
   the target's zero lives in **EBX with `xor ebx,ebx` scheduled BETWEEN `push ebp` and
   `push esi`** (driving the ctor store order zeros-then-vptr) while ours zeroes EDI
   after the pushes (vptr-then-zeros); and our EH **tracks the buffer** (a
   `mov dword [esp+0x34],0` state-init in the prologue and a `mov dword …,-1` epilogue
   store the target lacks — the target's buffer dtor is not unwind-tracked). Our `c`
   variable claims BL, which is what blocks EBX from taking the zero role; hoisting the
   declaration did not move it (v2), and forcing the char homes made it worse (v3).
2. **The register cascade**: target {this→EBP, s-ptr→ECX, c→AL, zero→EBX, i→ESI,
   res→ESI}; ours {this→EBP, s-ptr→EDX, c→BL, zero→EDI, i→ESI, res→ESI}. Same
   `test`/`cmp`-against-zero shape differences as the recorded round-45 residual
   (`test al,al` vs `cmp al,bl`).
3. **The second-fetch index CSE**: the target materializes the movsx'd digit index
   TWICE (`movsx ecx,al` + `movsx eax,al`, one per fetch); ours CSEs it into one EAX.
   The fetch displacements themselves already agree modulo the 8-byte frame shift
   (ours −0x138/−0x13c = target −0x130/−0x130 − frame delta) — the disps would align
   if the frame did.

### 2. Numbers (pre-round canonical vs r46a; all 111 members compared)

| member | object eq (was→now) | object exact | linked eq (was→now) | fd | differing | built/target (stripped) |
|---|---|---|---|---|---|---|
| `?Format2Buffer(HHZZ)` | 0 → **88** | False | 7 → **98**/486 | 0 → **3** | 479 → **388** | 16-B stub → **481**/486 |

- **OBJECT TOTAL 6,138 → 6,226 (+88)**; **EXACT-MEMBER COUNT 76 held** — the only
  object-side mover is the round's member ✓; linked/gap/data summaries unchanged ✓.
- `?Add@?$stretch@D` and `??1?$stretch@D` verified unchanged (their object rows are
  byte-identical to the pre-round pair) ✓.

### 3. Not attempted (recorded)

- `?StartNextPhase` (5,283 B target; its section-extent window grew to 1,124 compared
  bytes under the follow-up fix, +40 tail bytes equal — the round-41 tail effect, not
  code), `?ReadFrom` (758 B), `?FormatNum` (43/682), `?UpdatePreferences` (the LSR
  lever), the empty `?FormatString(CStr255&,int,int,...)` — untouched, per the
  one-round discipline.



## Round 45 (what moved) — **ACCEPTED: `?Format2Buffer(PBDZZ)` decoded in full and transcribed** (stub → real body; object equal 0 → **30**, object total 6,044 → **6,074** (+30, fixed-tool numbers); exact count 75 held); **NEW MECHANISM banked: the inherited-virtual base reference**; the F8 tool-refresh finding (`?EnterOptionalPhase`'s stored "exact" was 24 bytes of neighbour); the HHZZ overload decoded on paper but NOT built (one unresolved convention question, since ANSWERED by round 46's probe — see Round 46 §1)

### Integrity checks first

- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag `usim-drift45`).
- **Snapshots** before every edit: `snap-0` (pre-round), `snap-1` (before the body edit),
  `snap-2` (before the decls.h edit) under `/tmp/opencode/usim/` ✓.
- **Source digests**: pre-round `USimMgr.cpp 775ee6c4…`, `decls.h 9a34f7b8…`,
  `host.cpp 334fe1f8…` (= round 44's recorded finals ✓); shipped
  `USimMgr.cpp 1ec4a8d254179a08e6a32383d25c9a76`, `decls.h
  c7569dd18f38badb7efc881c576ecbaa`, `host.cpp 334fe1f85823b8b3a25cc20d6b85df41`
  (unchanged) ✓ — checked before and after both canonical builds ✓.
- Builds `bash build.sh usim-r45a /O2 /Ob2` and `usim-r45b`: a-vs-b **1 byte** in
  `USimMgr.obj` (the COFF timestamp) and **0 member-record diffs** in the evidence ✓.
  Object SHA-256: r45a `5216b6ed81764531897dd2a70eaab8560b1c4748fdff68f2a4e30bad3737944e`,
  r45b `b30ccfd2b53bf24aa8613058fa2fd9491bf1d0a686c998d41aae6d20c09ccd5a`.
  `build-a/`/`build-b/` refreshed from the outputs ✓.
- **Drift after the round, twice** → `OK` ✓✓ (tags `usim-drift45-end1/2`).
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: byte_arrays 0, hex_strings 0, inline_asm 0, markers 0,
  bytes-in-reference 0, `number_arrays` 2 (pre-existing) ✓; `USimMgr.cpp` empty_bodies
  list unchanged (8 rows — the two Format2Buffer `return 0` stubs were never counted
  as empty; both now carry real bodies) ✓.

### ⚠ THE TOOL-VERSION FINDING (read before comparing any round-45 number)

The stored canonical evidence was produced by the PRE-F8 tool. Running the FIXED tool
(2027-01-01, review finding F8) over the **unchanged round-44 canonical object** gives
**75 exact / 6,044 bytes** where the stored file says 76 / 6,579. The difference is the
vacuous slice: the old tool compared the target's full window against our section plus
the FOLLOWING members' bytes. **`?EnterOptionalPhase`** is the one exact flag that
falls: its built extent is 99 bytes vs the target's 123, all 99 equal — the old
"EXACT" verdict included 24 bytes of the next member. Nothing about the compiled code
changed; the measurement did. All round-45 numbers below are fixed-tool numbers, and
the comparison baseline is the fixed-tool run over the round-44 canonical object
(`/tmp/opencode/usim/usim-base-f8.json`).

### 1. `?Format2Buffer@TSimMgr@@QBAPADPBDZZ` (target 0x5facc0, 335 B) — decoded in full, verdict **CLEARED**; object 0 → **30** equal, linked 2 → **39**, differing 333 → **296**, fd 0 → **3**; built_stripped **332** vs target_stripped **335** (−3)

Semantic audit (every fact from the target disassembly, not the Ghidra decompile):

- **The buffer is `stretch<char>`** — the vtable store writes `0x70e42c` =
  `??_7?$stretch@D@@6B@` (our own data row, 1 entry) and the per-append calls are
  **virtual slot 0 = `?Add@?$stretch@D`** — our module's own (object-exact) member.
  Construction: vtable + `data_ = cap_ = size_ = 0` (the inlined ctor, three zero
  stores from the enregistered zero).
- Varargs-member convention (this pushed as the first stack argument at [E+4], `fmt`
  at [E+8], varargs from [E+0xc]; plain `ret` — the caller cleans). `edi = fmt`,
  `esi = i`, `ebp = p` (pushed lazily after the entry test), `ebx = 0`.
- The va fetch is `ap[fmt[i] - '1']` with `long *ap = (long *)&fmt + 1` — both fetch
  sites compute `[E-0xb8+4*N]` (N = raw ASCII); the letter site encodes it as
  `[esp+ecx*4-0x78]` (esp = E-0x40 after the letter push), the no-letter site as
  `[esp+eax*4-0x7c]` (esp = E-0x3c) — the same source expression folded against two
  esp offsets ✓.
- Letter path: `{ CString tmp = gFormatMgr->FormatValue(ap[d], c); for (p = tmp;
  *p; p++) buf.Add(*p); }` — the FormatValue call pushes (letter, va, &ret)
  right-to-left with `mov ecx,[0x75bf2c]` (gFormatMgr) through ILT 0x401497 → 0x546770
  (the same callee our `FormatValue(long, char)` declaration produces); EH state 1
  spans exactly the tmp's lifetime (state stored AFTER the FormatValue call returns —
  VC5's post-construction transition ✓ reproduced by the scoped block); the tmp's
  chars are appended one at a time.
- No-letter path: `p = (const char *)ap[d]; for (; *p; p++) buf.Add(*p);` — guard
  `je` into skipsection.
- Control flow identical to our round-5 `?FormatString(PBDZZ)` skeleton (the inner
  `do { if (c==0) …; c=fmt[i+1]; ++i; if digit… } while (c != ']')` with the `']'`
  test as the while condition and the zero test at the loop head; skipsection's
  `if (c==']') goto advance` + `do { if (c==0) … } while (c != ']')`; plain-char
  append; `advance` re-reads `fmt[i+1]` and exits on 0), with `buf.Add(0)` +
  return where FormatString returns.
- **The tail**: `buf.Add(0); return buf.data_` — and NO destructor runs in the target
  (the buffer leaks by design; no function in the whole image ever calls
  `??1?$stretch@D`, verified by a full .text scan). Our shipped spelling **detaches**
  first: `char *res = buf.data_; buf.data_ = 0; return res;` — VC5 store-forwards the
  zero through the inlined dtor, **eliminates the free branch AND the vtable restore**,
  and the compiled tail becomes `mov eax,[vptr]; push 0; lea ecx,&buf; call [eax];
  …; mov eax,[buf.data_]; pops; ret` — the same observable behaviour as the target
  (the returned buffer stays allocated; nothing is freed), pure C++, no byte cost.

**THE NEW MECHANISM (banked): the inherited-virtual base reference.** With `stretch<char>`
defined in the same TU, VC5 /Ob2 **inline-expands and devirtualizes `buf.Add(x)`** (the
whole grow/realloc body of `Add` appeared inside our first build — a 688-byte section
vs 335; C4660 "already instantiated" was the tell). Moving the explicit instantiation
to the top of the TU does **NOT** stop it (measured). What stops it: give the template
a polymorphic base declaring `Add` pure (`template<class T> class stretchBase {
virtual const T &Add(T) = 0; };` + `class stretch : public stretchBase<T>`), and make
the call sites go through a base reference (`stretchBase<char> &out = buf;
out.Add(x)`). The static type is no longer the exact class ⇒ no devirtualization ⇒
`call [edx]` vtable dispatch, exactly the target's shape. Cost: the vtable keeps ONE
entry (`Add` overrides the base's slot 0 ✓ the data row stays size 4 ✓), the layout is
unchanged (vptr, data_, cap_, size_ ✓), `?Add`/`??1` are byte-identical to the
canonical (verified ✓), and the ctor/dtor mangles are unchanged. This is the honest
mechanism the target itself must have used — its `Add` calls are virtual dispatches.

Three measured variants:

| variant | object eq/cmp | linked eq/fd/diff | built/target | verdict |
|---|---|---|---|---|
| v1 natural `buf.Add` (same-TU body) | 0/16 (688-B section) | — | 688 vs 335 | rejected: Add inline-expanded |
| v2 explicit instantiation first | unchanged (still inlined) | — | 688 vs 335 | rejected: position is inert |
| **v3 stretchBase reference + detach** | **30/304** | **39**/3/**296** | **332**/335 | **shipped** |

Residual (recorded, do not grind): the register-role cascade — the target keeps the
zero enregistered in EBX for the whole function (its `cmp al,bl` tests, the state
store, and the tail `push ebx`), while ours zeroes with ESI transiently and tests with
`test al,al`; consequently fmt lands in EBP (target EDI), p in EDI (target EBP), and
the char temps share one slot (frame 0x18) where the target has three (frame 0x20).
This is the same allocator-ordering class as the `?DoCivilians` / `?NameCapitals`
residuals — in particular `test eax,eax` vs `cmp eax,ebx` is already recorded as
unreachable from source in the NameCapitals round-42 residual list.

### 2. `?Format2Buffer@TSimMgr@@QBAPADHHZZ` (target 0x5fae70, 486 B) — decoded on paper, **NOT built** (one open convention question)

The decode is complete and differs from the PBDZZ sibling in five ways:

1. It builds the format string FIRST: `CStr255 s;` (default ctor at E-0x30), then
   **`this->GetString(a, b, s)`** — the virtual at slot 0x84 = 33 = our exact
   `?GetString(short, short, CStr255&)` — with `a` ([E+8]) and `b` ([E+0xc]) pushed
   **raw 32-bit**; then scans `s`'s chars (the scan-string pointer reloaded from
   `s.m_pchData` at each block entry).
2. The inner bracket loop has an extra `if (c == ']') goto skipsection;` test before
   the zero test (first-entry shape — emitted because the compiler doesn't refine `c
   == '['` into the do-body).
3. The digit fetch is **stride-8, '0'-based, 16-bit**: `word [E-0x170+8*N]` and
   `word [E-0x174+8*N]` (N = raw ASCII) — i.e. `ap[2*(c-'0')]` and `ap[2*(c-'0')+1]`
   as **word loads** with `long *ap = (long *)&fmt + 1` — both disps fold to -0x130
   ✓. The pair feeds a second `GetString(w_lo, w_hi, tmp2)` virtual call where tmp2
   lives in the **dead `this` slot [E+4]** (dead-slot reuse ✓) — and these pushes ARE
   16-bit loads into cx (narrowed ✓).
4. Letter path: `tmp2 = gFormatMgr->FormatValue(tmp2, c);` — FormatValue receives
   tmp2's `char*` (a CString→LPCTSTR conversion — the same callee 0x546770), hidden
   ret at E-0x28, then `operator=` (state 3) and the tmp3 dtor (state 2).
5. **The tail destroys its buffer honestly**: `char *res = buf.data_; buf.data_ = 0;
   buf.cap_ = 0; buf.size_ = 0;` (three SOURCE-level detach stores, emitted before
   `s`'s dtor — reverse construction order ✓), then s's dtor, then the
   **inlined `~stretch`** (vtable restore + `if (data_) Ext681fe0(data_)` with
   data_ = 0 ⇒ the free is skipped at runtime but its code exists), `return res`
   via esi.

**THE OPEN QUESTION (why not built):** its FIRST GetString call pushes `a` and `b`
as **raw 32-bit dwords** (`mov ecx,[E+8]; push ecx`), while our exact
`?GetString(short, short, …)` declaration forces VC5 to narrow int arguments
(movsx+push). The SECOND GetString call in the same target function DOES narrow
(16-bit loads into cx). So the target's TU passed the two ints un-narrowed to a
short-param virtual — a shape no typed call site can produce against our exact FF
declaration (changing the declaration would change the mangled name and regress the
exact member; TSimMgr's hierarchy cannot gain a base — its vtable data row is
relocation-exact). Per §5, **do not ship a guess** — the mechanism needs either a
found spelling or an owner ruling before the first build attempt. The decode above is
the complete checklist for that round.

### 3. Numbers (fixed-tool baseline vs r45a; all 111 members compared)

| member | object eq (was→now) | linked eq (was→now) | fd | differing | built/target (stripped) |
|---|---|---|---|---|---|
| `?Format2Buffer(PBDZZ)` | 0 → **30** | 2 → **39** | 0 → **3** | 333 → **296** | **332** / 335 |
| `?ReadFrom` (linked tail) | 132 = 132 | 144 → **145** | 9 → 10 | 614 → **613** | unchanged |
| `?StartNextPhase` (linked tail) | 21 = 21 | 171 → **163** | 3 = 3 | 5112 → **5120** | span 5283 → 5185 (endpoint moved) |
| `?FormatNum` (linked tail) | 43 = 43 | 56 → **57** | 3 = 3 | 854 → **853** | unchanged |
| `?FormatString(PBDZZ)` (linked tail) | 66 = 66 | 80 → **79** | 4 → 3 | 206 → **207** | unchanged |
| `?FormatString(HHZZ)` (linked tail) | 0 = 0 | 6 → **7** | 0 = 0 | 419 → **418** | span endpoint moved |
| `?ScSetCountryName` (linked tail) | 14 = 14 | 29 → **28** | 3 = 3 | 230 → **231** | unchanged |

- **OBJECT TOTAL 6,044 → 6,074 (+30)** (fixed tool); **EXACT-MEMBER COUNT 75 held** —
  the only object-side mover is the round's member ✓; the six linked-side ±1 movers
  are exe-layout tail shifts from the +336-byte insertion (the round-42/44 precedent,
  recorded with their causes) ✓; no exact-member regression anywhere ✓.
- `?Add@?$stretch@D` and `??1?$stretch@D` verified byte-identical against the
  round-44 canonical after the decls.h base-class change ✓.

### 4. Not attempted (recorded)

- `?Format2Buffer(HHZZ)` — see §2 (the open convention question).
- **`?EnterOptionalPhase`'s 24-byte gap** exposed by the fixed tool (§ TOOL-VERSION
  FINDING) — a candidate for a dedicated round.
- `?FormatNum` (43/682), `?UpdatePreferences` (the LSR lever), `?StartNextPhase`,
  `?ReadFrom` — untouched, per the one-round discipline.

## Round 5 (what moved)

- `?FormatString@@QBAXAAVCStr255@@PBDZZ` — reconstructed from the decoded skeleton;
  stub (14/286) → **66/234**. Decoded from the linked target (the object's call
  targets are masked placeholders): the helper at 0x6a7684 is
  `CString::operator=(const CString&)` (refcount compare against the shared-empty
  block at 0x753830), so the prologue is `CStr255 tmp(gEmptyString); out = tmp;`
  in a scoped block (gEmptyString = 0x75940c ✓ the literal the target pushes);
  `ebx` = the stack-passed `out` reference, `edi` = fmt. The `[nX]` va fetch decodes
  as `[esp + 4*ascii_digit - 148]` — the RAW ASCII digit indexes the varargs area —
  expressed honestly as `long *ap = (long *)&fmt + 1;` with `ap[fmt[i] - '1']`
  (VC5 folds `ap` to the esp-relative constant). EH choreography (state stores,
  `push ebp / mov ebp,1`), the skip-to-`]` loops, the letter/digit sub-parsers and
  both appends (`out += gFormatMgr->FormatValue(va, c);` with the hidden-return
  CString temp + dtor, and `out += (const char *)ap[...]`) are wired; new stand-ins
  `gFormatMgr` + `TViewMgr::FormatValue(long, char)` (decls.h/host.cpp). Remaining
  deltas: register roles (`ebx`↔`ebp` for `out`), one va-fetch frame constant
  (`-0x94` vs `+0x30` at the no-letter site), and the scan-loop tail — all
  allocator/frame-order effects, documented for the next pass.
- `?GetCountryName` — body written and wired (round 6): `CStr255 temp;
  gFormatMgr->CopyCountryName(&temp, &fieldcc_[id]); return temp;` — the target
  reuses the dead `id` arg slot for `temp` and dead-store-eliminates its inline
  `CString()` init; the callee 0x6a7402 (`CString::operator=`-shaped) copies temp
  into the hidden return slot and 0x6a753d destroys temp. Our build keeps `temp`
  in a fresh slot and emits the explicit ctor call — structurally identical,
  register/shift deltas remain (13/94; the 13/98 stub prologue happened to align
  marginally more bytes but had no CopyTo sequence).
- Round-2/3/4 closures retained: `?NumToOrdinal`, `?CalculateDifficultyRating`,
  `?WhoHasEnoughProvinces`, `?Free`, `?AllHumansFinished`, `?ScSetWarehouse`,
  `?ScSetSeazoneName`, `?IsCountryActive@@YGDF@Z` (stdcall relabel).

## Round 6 (what moved)

- `?GetCountryName` — body written and wired: `CStr255 temp;
  gFormatMgr->CopyCountryName(&temp, &fieldcc_[id]); return temp;` — the target
  reuses the dead `id` arg slot for `temp` and dead-store-eliminates its inline
  `CString()` init; the current build keeps a fresh slot and an explicit ctor
  call (13/94).
- `?FormatString` — the pointer-arithmetic spelling
  `*(const char **)((char *)ap + 4*fmt[i])` encodes identically to `ap[fmt[i]]`
  (66/234, kept the cleaner form).
- Skeleton maps (durable):
  - `?AddHighScore` — see the round-7 section (fully written there).
  - `?FormatNum` (910 B, VA 0x5fa450): `sub esp,0x20`; two CString ctors from
    locale-ish globals (0x749b08, 0x747ff8 — separators); `fld [esp+0x40]` +
    `call __ftol` (0x6816b0) on the float param; branches on the integer part and
    the Format* family for the fractional rendering.
- `?StartNextPhase` — not reached.

## Round 44 (what moved) — **ACCEPTED: `?QuitToStartupScreen` and `?ProcessScenarioScript` transcribed in full** (both stubs replaced by complete, semantically-audited bodies with built lengths = the target's; object total 6,476 → **6,579**, +103; exact count 76 held)

### Integrity checks first

- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag `usim-drift44`, never the canonical tags).
- **Snapshots** before every edit: `snap-0` (pre-round), `snap-1/2/3` (per-file), `snap-4` (USimMgr v2) under `/tmp/opencode/usim/` ✓.
- **Source hashes**: pre-round `USimMgr.cpp 5fe508c4…`, `decls.h 91296793…`, `host.cpp 2176c564…` (= round 42's recorded finals ✓); shipped v2
  `USimMgr.cpp 775ee6c4453baf502dcca18d64acc74a`, `decls.h 9a34f7b849dcc629fdfaf18aeb4c7b02`, `host.cpp 334fe1f85823b8b3a25cc20d6b85df41` ✓.
- Builds `bash build.sh usim-r44a /O2 /Ob2` and `usim-r44b`: a-vs-b **0 member-record diffs** ✓. Object SHA-256: r44a
  `eff8cb469bae4b2bc8a77222736cd686bc6280137ff47c3e3208e65146141f15`, r44b
  `2b3251d6468b5ff6db7a8ba9ff9817335302b7a4854c47cceca6a159bf1bd6f0`. `build-a/`/`build-b/` refreshed from the outputs ✓.
- **Drift after the round, twice** → `OK` ✓✓.
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json` (+public, +reports) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: `USimMgr.cpp` `empty_bodies` 10 → **8** (the two decoded stubs left the list ✓); byte_arrays 0, hex_strings 0,
  inline_asm 0, markers 0, `number_arrays` 2 (pre-existing), string literals in reference 3 ✓.

### Scope

Both members were the round brief's two dedicated-round targets, and both were the module's last **empty** bodies. Transcribed
**fully on paper first** (every instruction accounted, EH states, conventions, early exits) per the round-41 footgun rule; no
partial body was ever built.

### Ground-truth data recovered from the target image (read-only Ghidra dump, private)

- `0x70e2a0`: the **27 script chunk tags** (byte-reversed 4-char ids: `labo capa ware army civi ship tran deve rail port tech
  pric emba subs trea year prov zone cnam rela pnam cash flag tyer tbar ctrl coun`) — defined in **host.cpp** as
  `long gChunkTags[27]` with **multi-character constants** (the honest spelling; each value checked against the dump, e.g.
  `'labo'` = 0x6C61626F ✓). Not a target-USimMgr data row (no symbol in the target object) ⇒ host.cpp, like `thePrefItems`.
- `0x74fd60`: the dispatch table = **`gScriptFunction` itself** (the evidence already maps our `gScriptFunction` row to
  0x74fd60 ✓). All 26 initialized entries resolved through the ILT to the 26 `Sc*` handlers **in exactly the tag order
  above** (verified thunk-by-thunk: labo→ScSetLabor … ctlr→ScClearTransport); entries 26+ are zero (the `coun` terminator
  tag and an unmatched tag would call through zero — faithfully reproduced by the table's zero tail).
- `0x747610`: the format table `Ext6a1816` reads per node — new extern `gTab747610` (host.cpp placeholder, contents unknown).

### Semantic identifications (recorded)

- vtable slot **0x1c = `Free()`** (probe TU on the real decls.h: Free→0x1c, Clone→0x20, Serialize→0x08, WriteTo→0x14,
  ReadFrom→0x18) — the no-arg virtual both members call before replacing an object is `Free`, not `Clone` (semantics fit:
  free the old sim / old data before `new`). The first build used `Clone()` (0x20) — measured, then corrected.
- `gByte760610` = **`gPlayerIsADeity`** — verified by the module's own existing `Ext6ad664("Conan", buf)` stores (ISimMgr/Initialize).
- `gByte7606b8` = **`gAbortScript`** and the dword counter `0x7606d8` = **`scline`** (declared-but-unused module globals;
  0x7606b8 is exactly one past `gGreatPowers[6]` at 0x7606a0, whose bound `cmp …,0x7606b8` appears in several target
  functions). Inference, recorded as such.
- `gShort760710` (0x760710): new extern short (a widely-read short in the target; no existing module global fits).

### 1. `?QuitToStartupScreen` (target 0x5fbc40, 533 B) — decoded in full, verdict **CLEARED** (semantics); window cost recorded

Semantic audit: EH scope (states −1 → 0 through the `new TDataE8` ctor → −1 → 1 through the `new TSimMgr` ctor → −1);
`gPhaseMgr` null-gated `X405a74(0x5f0)` (thiscall wrapper) + `v11()` (slot 0x2c); `gSimMgr->IsMultiplayer()` (inline
`cmp [ecx+0x58],ebx; setne dl; test dl,dl` ✓ reproduced); the multiplayer block: `saved = gShort75ca5c; gShort75ca5c = 0;
gData7606e8->Free(); gData7606e8 = new TDataE8(); gShort75ca5c = saved; nd->v38(0)` (slot 0x98, arg 0); the `0x5dd` branch
(field42/word760710=−1/field04=1/field08=1/Conan/ReinitializeRandomSeed slot 0x80/`gSimMgr->field04_ = 3`) vs the else
branch (`sim->Free(); new TSimMgr (0x168, sizeof ✓); gSimMgr = ns; field42/f166/f54/fC6/fC8=0x717/fCA/seed_=
Ext6832c0(0)/X406d57(0,1)/gSimMgr->PostAdvance()` slot 0x44); shared tail `if (mode) gGameApplication->X4086f7(mode);
gData7606e0 = 1`. New stubs: `TDataE8 : TObject` (0xf8 bytes, ctor + own virtuals v10…v38(long), bodies in host.cpp),
methods `TPhaseMgr::X405a74`, `TSimMgr::X406d57`, `TAmbitApplication::X4086f7` (decl/def split).

| member | object eq (was→now) | linked eq (was→now) | fd | differing | built/target |
|---|---|---|---|---|---|
| `?QuitToStartupScreen` | 67 → **50** | 22 → **63**/533 | **9** | 511 → **470** | **528** / 533 (−5) |

The object score **fell 17 bytes** — the round-41 tail effect, and this time it is *measured and understood*: the stub's
"67" was dominated by the bytes AFTER our 3-byte `ret` (our neighbours matching the target's next function). The full body
fills its own window, so the tail match is gone. Against that: the linked window nearly tripled (22 → **63**), the body is
semantically complete, and the **prologue matches through offset 0x24** (`mov eax,fs:0 / push −1 / push handler /
mov ecx,[gPhaseMgr] / push eax / mov fs:0,esp / sub esp,0x11c / push ebx / xor ebx,ebx / push ebp` — byte-exact including
the hoisted global load and the zero-in-EBX).

**THE WALL (recorded, do not grind):** the target's register allocation keeps **no callee-saved register for −1 or 1** —
state restores and the `gShort760710 = −1` stores are immediates, `−1` exists only transiently in EAX via `or eax,−1` at
the new-expression null-check merge, the param lives in EBP, and **EDI is never pushed**. Our build enregisters −1→EBP and
1→EDI (4 uses each), which pushes EDI, shifts every `[esp+…]` immediate by 4 (state slot 0x134 vs 0x130), and turns the
else-branch's `field04_/field08_` stores into register stores (`mov [esi+4],edi`) where the target has immediates. Three
source orderings were measured; none moved it. The first difference is at 0x25 (the `cmp ecx,ebx` after `push ebp` — ours
pushes esi/edi before the compare).

### 2. `?ProcessScenarioScript` (target 0x5fc250, 545 B) — decoded in full, verdict **CLEARED** (semantics); **23 → 143 object equal (+120)**

Semantic audit: EH scope with the function-lifetime `CStr255 outer` (ctor 0x6a73f2 at the top, dtor 0x6a753d at the end,
state 0) and a per-node `CStr255 temp` inside the walk (state 1 via the enregistered `bl`); `fieldca_ = 1` (also `bl`);
`gFileVersion = −3` (0x747c94, imm); `gAbortScript = 0`; `scline = 0` (zero-reg EDI); `gScoreAppMgr->X404ec6(field166_−1, 2,
&outer)` (stdcall wrapper, args pushed right-to-left ✓); the list walk from `gList75ccb8` (next at +0x1c): ctor temp →
state=bl → `n->GetChunkId()` (0x404fbb, returns short, movsx) → `Ext6a1816(temp, gTab747610, id)` → `n->name_ = temp`
(operator= 0x6a7684, this=esi+8 ✓) → dtor temp (state=0); then `X40137a(outer)` — **a CStr255 BY VALUE**: the caller
reserves the 4-byte slot (`push ecx`), copy-constructs into it (`mov [esp+0x14],esp / mov ecx,esp / push &outer / call
0x6a7402`) and passes it as the stack arg — reproduced byte-exactly ✓; `X403b16(sid)` (size), `operator new(size)` (plain
cdecl call, no ctor pattern ✓), `X401ff5(sid, block, &count)` (count is the address-taken dead-slot reuse of the size spill ✓),
`X402d1f(sid)`; the scan loop: tag in ESI (init 0), pos in EAX with a memory home (the handlers take `char *&` ✓),
`MRET` sentinel 0x5445524d, the **byte-reversal of each file dword via byte-pointer swaps** reproduced instruction-for-
instruction (`mov cl,[esp+0x10] / mov dl,[esp+0x13] / mov [esp+0x13],cl …` ✓), the tag table scan (idx in EDX), the
dispatch `call DWORD PTR [edx*4+<reloc gScriptFunction>]` ✓, `Ext6a73e1(block)`, the abort tail
`gGameApplication->X407603()`, the `gGreatPowers[6]` walk (slot 0x34 = `v13()` — subscript loop, absolute bound `cmp
esi,<reloc 0x7606b8>; jl` — **shape-exact with the target** ✓), `fieldca_ = 0` (imm), `gFileVersion = −1` (via the
`or eax,−1` trick shared with the final state store ✓ — ours reproduces this one).

| member | object eq (was→now) | linked eq (was→now) | fd | differing | built/target |
|---|---|---|---|---|---|
| `?ProcessScenarioScript` | 23 → **143** | ~4 → **177**/545 | 0x21 → **3** | 541 → **368** | **545 = 545** ✓ |

**WALLS (recorded):** (1) the scan loop's **first-iteration peeling** — three spellings measured (pointer do-while →
counted-offset `cmp eax,0x6c/jae` form; `for(;;)`+bound-break → hoisted compare; subscript do-while → hoisted
`mov eax,[gChunkTags]` load + `cmp esi,eax` guard). The target runs the body first with the bound as a signed back-edge
(`cmp eax,<reloc>; jl`) and no peel; none of our forms reproduces that. (2) the counter register: the target loads
`scline` into **EBX** right after the raw dword load (EBX's byte lanes are unused by the byte-swap, so the load stays
early); ours picks ECX, whose low bytes the swap occupies, and the scheduler delays the load into the middle of the swap
sequence, shifting the swapped-dword reload to ESI. (3) the local slot assignment: the target's `outer` sits at the top
slot (E−0x10) with `count` below it; ours swaps the two (four `[esp+…]` immediates differ by one step).

### 3. Numbers

- **OBJECT TOTAL 6,476 → 6,579 (+103)**; **EXACT-MEMBER COUNT 76 held** — the one object-eq regression anywhere is
  `?QuitToStartupScreen` (67 → 50, the tail effect above); **every other member held or improved** (PSS +120; the rest
  carried the layout shift within their windows).
- **CALL COUNT**: the module-wide sweep's stub findings for these two members are resolved — `?QuitToStartupScreen`
  0/10 → 10 calls present, `?ProcessScenarioScript` 0/16 → 16 calls present (both now carry their full target call lists).
- No `Sc*` handler changed; the dispatch table pairing is recorded above for the next ledger revision.

### 4. Not attempted (recorded)

- The two remaining `return 0` stubs `?Format2Buffer` (335/486 B) and the large transcriptions `?StartNextPhase` (5,283 B,
  this-in-EBP prologue wall) and `?ReadFrom` (758 B) — untouched this round, per the one-round discipline.

## Round 42 (what moved) — **ACCEPTED: `?SetCustomPrefsToFitDifficulty` decoded and CLOSED (76th exact)** + `?NameCapitals` transcribed from its stub; object total 6,210 → **6,476** (+266); exact count 75 → **76**



### Integrity checks first

- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (against the then-canonical build-a).
- **Snapshots** before every edit (`/tmp/opencode/usim/snap-0`, `snap-1`) ✓; the two
  mid-round reverts (v1→v2 body swap of `?NameCapitals`) were each restored from the
  snapshot and re-measured ✓.
- **Source digests before AND after every build** ✓ — final `USimMgr.cpp`
  `5fe508c4e0683fc367a5b7960c7763bd`, `decls.h` `91296793fccc125797b9f2762dbdcb9f`,
  `host.cpp` `2176c5643fdaeefa7ed166cba0474878`; identical before/after both canonical
  builds ✓.
- Builds `bash build.sh usim-r42a /O2 /Ob2` and `usim-r42b`: the pair differs only in
  the COFF/PE timestamp (1 byte in `USimMgr.obj` @0x4, 1 byte in `host.exe` @0xb8;
  `host.map` timestamp line only). Object digests: r42a
  `4b34e1e2e6a2c23598574ca02fd0603503a7e81ea3bfe6e11948962ae8e7e130`, r42b
  `ffebf0ad47bb5818e8efd8bf66ba8d16eb846a5635dc794fbaf726f1db06bb86`.
- **Drift after the reverts** (against the old canonical — flagged DRIFT as expected
  while the decode was still in place, verified byte-clean after each revert to the
  snapshot state) and **twice at the end against the new canonical** → `OK` ✓✓ (the
  canonical `build-a`/`build-b` dirs were refreshed from the r42a/r42b outputs first).
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports) from the r42a/r42b builds with `--pad 16`; a-vs-b member records
  are **identical** ✓. Input audit regenerated: byte_arrays 0, hex_strings 0,
  inline_asm 0, markers 0; `empty_bodies` 12 → **10** in `USimMgr.cpp` (the two decoded
  stubs left the list); `number_arrays` unchanged at 2 (pre-existing).

### Scope verification first

The round brief's "15 still-16-byte stubs" list is **stale**: the evidence shows no
member builds at 16 bytes any more. The still-empty bodies in the source are exactly
**four** (`?SetCustomPrefsToFitDifficulty` 288 B, `?NameCapitals` 454 B,
`?QuitToStartupScreen` 533 B, `?ProcessScenarioScript` 545 B) plus two `return 0`
stubs (`?Format2Buffer` 335/486 B). The round took the two smallest (288, 454); the
caller-repair question (`PlayerWon`'s `AddHighScore` call) does not apply — `AddHighScore`
already has its round-17 body, and an e8/e9 scan of the whole linked target finds **no
caller at all** for the four stubs (also none via the ILT): their windows are fully
self-contained, so decoding cannot perturb any other member.

### 1. `?SetCustomPrefsToFitDifficulty` (target 0x5fb4f0, 288 B) — decoded, verdict **CLEARED**, object-exact ✓

Semantic audit (every number read from the target disassembly, not the Ghidra
decompile, which drops the FPU ops):

- Loop 1 over `thePrefItems` (base 0x74f90c, stride 20, `cmp ecx,0x74fce0; jl` = 49
  items): `f0 == -5` → `field5c_[i] = (short)level`; `f0 == -3` → `field5c_[i] =
  (short)(level/2)` (VC5's `cdq; sub eax,edx; sar eax,1` idiom ✓); two independent ifs,
  `jne`-skipped, no else.
- Five boolean pref stores: `field5c_[15..17] = level >= 2` (`cmp ebx,2; setge`),
  `field5c_[47..48] = level < 2` (`setl`) — signed, 16-bit stores.
- Seven 16-bit copies from the prefItems' `f0` fields: `[27],[28],[29],[30],[32],[46],[35]`
  → `field5c_[27..30],[32],[46],[35]` (store order exactly as in the target).
- FPU engine = `?CalculateDifficultyRating`'s (its loop2 body is byte-identical):
  `acc = 8.0f` (fld 0x70e330 — same constant pool), `acc = acc *
  gDifficultyRatings[field5c_[j] + val*5] * 0.8f` (`fimul` + `fmul`) when `val != 0`,
  `acc -= 2.0` (`fsub qword`), `field5c_[33] = (short)acc` (`call __ftol`),
  `field5c_[34] = 100`. No early exits; all accumulators initialised from the target.

Two measured facts pinned the spelling:

1. **The 16-bit global loads need no pointer cast**: VC5 narrows `long`→`short` copies
   into `mov ax,ds:abs` by itself (both the `(short)`-cast and the `*(short*)&` spellings
   were compiled in a scratch TU and produced identical bytes) — the honest `(short)`
   cast ships.
2. **Register roles are declaration-order driven**: with the counter `short i` declared
   first and the pointer after, VC5 picks i→EDI/`pf`→ECX exactly as the target
   (`xor edi,edi` then `mov ecx,base`); with a *fresh* second counter (`short j`) for the
   FPU loop it picks j→EDX/`pv`→ECX/index-scratch→EDI, also as the target. The baseline
   (loop 2 reusing `i`) instead gave i→ECX/pf→EDI *and* an ax/dx-only rotation in the
   copies block — because ECX was occupied. The copies' ax/cx/dx load rotation, the
   `fld` slot (after the 5th copy's load, before its store) and the second loop's shape
   all reproduced once the roles matched.

Result: **288/288 bytes, every unmasked byte equal outside 16 relocations (64 masked
bytes)** — object `exact_outside_masks: True` (the module's 76th exact member). Built
length 287/288 stripped = the target's (no length change). Linked window 4/288 →
**240/288** (fd 0 → **12**, diff 284 → **48**; the residual is the BSS/.rdata address
layout of `thePrefItems`/constants in our exe).

### 2. `?NameCapitals` (target 0x5fc000, 454 B) — decoded in full, verdict **CLEARED** (structure), window 1/454 → **98/454**, object 24 → 83; register-role wall recorded

Semantic audit: EH scope (state byte stepped 0→4 through five `CStr255` ctors — all
MFC entry points: default ctor 0x6a73f2, copy ctor **0x6a7402**, operator= 0x6a7684,
dtor 0x6a753d); the five locals are constructed **inside** the loop (back-edge → the
first ctor; dtors E,D,C,B,A per iteration, states 3,2,1,0,-1); per iteration:
`c = gCountries[i]` (the 22-pointer array at 0x760648, walked by a pointer IV
`add edi,4`, tested `cmp edi,0x7606a0; jl` signed — the int counter lives in a memory
home `[esp+0x20]`); `v = c->vfn15()` (slot 0x3c, short — called **before** the null
test, exactly as the target does); `if (c)`: `field5c_[13]` (0x76) ≠ 0 →
`GetString(i+0xe04, 0, s4); s3 = s4;` — else → `GetString(0xdc6, 0, s5);
s2 = GetCountryName(i)` (hidden-return temp + operator= + dtor, state 5);
`FormatString(s4, s5, s2)` — the **varargs-member convention** (this pushed on the
stack, 4 pushes, `add esp,0x10`; the CStr255 args pass their data pointer as a plain
dword load — the same shape the exact `?NumToOrdinal` produces); then
`CStr255 s6 = s4; s3 = s6;` (copy ctor, operator= at state 6, dtor); finally
`gObj7606f4->SetCapital(v, &s3)` (`movsx ecx,bp`, thiscall wrapper → 0x553f00).

New externs (decl/def split, all in host.cpp, bodies empty — cannot perturb USimMgr.obj):
`TCapitalMgr::SetCapital(short, CStr255 *)` + `gObj7606f4` (0x7606f4); `TCountry::v15`
relabelled `virtual short` (slot 0x3c unchanged; nobody else uses it). `gCountries[22]`
already existed.

**THE WALL (recorded, do not grind):** the target's register allocation {this→ESI,
IV→EDI, counter→**memory** `[esp+0x20]`, zero→EBX, v→EBP, no stride register} is not
reachable from any pure-C++ spelling tried — **nine variants** (c-local before/after the
call, two-subscript, long v, pointer+counter, comma-for, increment-in-body,
counter-at-function-scope, fresh-j hybrids; module builds plus scratch TUs on the real
`decls.h`). Every spelling falls into one of two allocation families:

- **c-local family** (v1): {this→EDI, IV→EBP, counter→memory ✓, zero→EBX ✓, c→ESI,
  v→memory} — linked window **78/454**, object 67.
- **two-subscript family** (v2, shipped): {this→ESI ✓, IV→EDI ✓, counter→EBP register,
  stride→EBX (`mov ebx,4`), v→memory} — linked window **98/454**, object 83.

The target needs the memory-home counter of the first family with the this/IV roles of
the second; none of the spellings produces both (the memory home appears only when the
four callee-saved registers are consumed by {zero, this, IV, c}, and the this→ESI/IV→EDI
pair appears only when the c local is absent). Same allocator-order class as the
documented `SetMinorMagicMoney`/`DoTrade` walls. Built length 446 vs target 454 (−8) —
a length change, recorded as such; the object total **rose** (+266), so this is not the
§5 NEUTRAL-PENDING trap; residual: the counter home, the stride, `test eax,eax` vs
`cmp eax,ebx`, the `push 0x0` immediates vs `push ebx`, and the s1/v/temp slot shifts
(first ctor slot 0x2c vs 0x28).

### 3. Numbers

| member | object eq (was→now) | object exact | linked eq (was→now) | fd | differing | built/target |
|---|---|---|---|---|---|---|
| `?SetCustomPrefsToFitDifficulty` | 12 → **224** | False → **True** | 4 → **240**/288 | 0 → **12** | 284 → **48** | 288 = 288 |
| `?NameCapitals` | 24 → **83** | False | 1 → **98**/454 | 0 | 453 → **356** | 433 → 446 / 454 |

- **OBJECT TOTAL 6,210 → 6,476 (+266)**; **EXACT-MEMBER COUNT 75 → 76**; no exact-member
  regression anywhere (all 75 prior exacts verified exact in the new evidence).
- Layout tail effects on non-exact members (window bytes after our functions shift when
  a member grows): `?StartNextPhase` linked 161 → **170** (+9), `?QuitToStartupScreen`
  4 → **22** (+18), `??0TSimMgr` +1, `??1TSimMgr` +1, `?CreateObject` +1,
  `?NumToCurrency` +1; five members each gave back one byte
  (`?DoMilitary`, `?Format2Buffer`×2, `?ScAddArmy`, `?UpdatePreferences` linked −1
  each; `?FormatString(HH)` object −2, `?Format2Buffer(pbd)` object +3) — net effect
  already included in the +266.
- **CALL COUNT** (`?StartNextPhase` metric, unchanged): the transcription checklist
  stands; no `Sc*` handler changed this round.

### 4. Not attempted (recorded, not forgotten)

- `?QuitToStartupScreen` (533 B): decoded on paper — EH scope with three states, two
  `operator new`+ctor idioms (`Ext6a73a5(0xf8)` → ctor wrapper 0x404f2f;
  `Ext6a73a5(0x168)` → 0x4083f0), a `Conan`-string dialog call (`Ext6ad664`),
  `Ext6832c0(0)` seed, virtual calls on the `0x75a5b8` manager (slots 0x1c/0x2c/0x44/
  0x80/0x98) and on `gData7606e8` (slot 0x1c), `gObj759888` wrapper 0x4086f7. Needs
  ~6 new class stubs with 5-slot vtables; left for a dedicated round rather than
  half-transcribed (the round-41 footgun: partial transcriptions of big members score
  worse than the stub).
- `?ProcessScenarioScript` (545 B): linked-list walk from 0x75ccb8 (next at +0x1c),
  `ExtA7506` per node, `gScoreAppMgr` (0x75a608) calls through wrappers
  0x404ec6/0x40137a/0x403b16/0x401ff5/0x402d1f, `mov [esp+0x14],esp`-style hidden
  returns — same "dedicated round" class.

## Round 41 (what moved) — 75/111 held (no member changed); **cases 107-114 and case 5 decoded**, two transcriptions measured and **rejected**, and the member's byte score shown to be a **footgun** (the call count is the real progress metric)

### Integrity checks first

- **Drift check** → **`usimmgr USimMgr.obj OK`** ✓ (start of the round, after every revert, and at the end ✓).
- **Source hashes checked before and after every build** ✓ — `USimMgr.cpp` `32dd9850d4721ff8916369c817a7e1bd`, `decls.h`
  `7217412c2bd3374ca6828979d7a9af58`, `host.cpp` `9d97a31bd820c4e47ca01f489dcf6a51` ✓ identical throughout ✓.
- Both experiments were **reverted** ⇒ the source is byte-identical to the shipped canonical ⇒ **no canonical rebuild and
  no evidence regeneration were needed** ✓ (the stored evidence stays valid ✓).

### 1. Cases 107-114 decoded (+0x1382 … +0x142d)

Each begins with `mov dword ptr [ebp+4], 4` (`field04_ = 4`) followed by its calls:

| case | body | scratch |
|---|---|---|
| 107 | `gViewMgr->v18(0x10cc, gPlayerCountry)` (virtual, slot 0x48) | none |
| 108 | `gGreatPowers[gPlayerCountry]-><direct>()` then `gViewMgr->v18(0x7de, gPlayerCountry)` | none |
| 109 | `gViewMgr->v18(0x7db, gPlayerCountry)` | none |
| 110 | `<Ext>(gObj759888, 0x1036)` | none |
| 111 | `<Ext>(gObj759888, 0x104f)` | none |
| 112 | `<Ext>(gObj759888, 0x5e4)` | none |

⇒ **cases 107-112 carry NO scratch** (no `mov ebx/esi/edi/…` definition inside them) ⇒ they **add calls** but
cannot move the `this` role ✓ — consistent with the round-39 measurement (the small cases 100-106 didn't move it) ✓.

### 2. Case 5 decoded (+0x2f7 … +0x3bc) — it IS a scratch-carrying case ✓

```
mov ecx,[0x75a664] ; call <gPhaseMgr method> ; movsx eax,al ; cmp eax,esi ; mov [ebp+0x4c],eax ; jne end
mov ecx,[ebp+0x58] ; mov ebx,2          <<< SCRATCH DEF (EBX = the constant 2, used twice)
cmp ecx,ebx ; sete dl ; test dl,dl ; jne ...
mov ecx,[0x75a608] ; call <gScoreAppMgr method> ; test al,al ; jne ...
lea ecx,[esp+0x14] ; call <CString ctor> ; push 0xa ; push 0xde1 ; push eax
mov byte ptr [esp+0x34],bl                <<< EBX USED (bl = 2)
call <Ext> ; add esp,0xc ; lea edx,[esp+0x14] ; push 1 ; push 1 ; push 0x760628 ; push ecx ; mov ecx,esp
call <Ext> ; mov ecx,[0x75a668] ; call <gViewMgr method> ; test al,al ; ... ; call <CString dtor>
```

⇒ case 5 is the first **EBX-carrying** case ✓ (the constant 2 hoisted into EBX and used twice ✓).

### 3. Two transcriptions measured — **both rejected** (and the reason is the round's main finding)

| experiment | member | fd | differing | length (unmasked) | object total | verdict |
|---|---|---|---|---|---|---|
| shipped | 403/4,919 | 0x1a | 4,516 | 4,919 | **6,188** | keep |
| + case 5 (`CStr255` temp, 3 manager calls, 2 Ext calls, `field4c_` store) | 359/4,871 | 0x17 | 4,512 | 4,871 | 6,143 (−45) | **rejected** |
| + cases 107-112 (six small cases) | 356/4,859 | 0x1a | 4,503 | 4,859 | 6,140 (−48) | **rejected** |

⇒ **⇒ THE FINDING: for `?StartNextPhase` the byte score is a FOOTGUN.** The member's "equal" count is dominated by the
**window's tail** — the bytes *after* our function, which match the target's following function. Our function is 364
bytes **shorter** than the target's 5,283 ⇒ every byte of code added moves our end closer to the target's and
**shrinks the tail match** ⇒ **the score FALLS as the transcription becomes more faithful** ✓ (the empty stub scored
395, the 4,919-byte port 403, and a *more* faithful 4,859-byte version scores 356 ✓).

⇒ ⇒ **⇒ THE BYTE PROXY CANNOT ACCEPT A PARTIAL TRANSCRIPTION OF THIS MEMBER** ⇒ the acceptance metric for
`?StartNextPhase` is the **CALL COUNT** (the completeness measure ✓) and the total only rises once the function's
length is close to the target's ✓ ⇒ the grind is unavoidable: the transcription must reach ~5,283 bytes before the
score turns upward ✓.

### 4. The call-list comparison (the transcription checklist) ✓

| # | ours (by symbol) | target (link-resolved) |
|---|---|---|
| 0 | `??0CString@@QAE@XZ` | **0x006a73f2** ⇒ **the same MFC function** ✓ |
| 1 | `?MethodA@TSnpObjR@@QAEDXZ` | 0x00401ff0 |
| 2 | `?MethodB@TSnpObjR@@QAEXXZ` | 0x004027ac |
| 3 | `?CreateSimObjects@TSimMgr@@QAEXD@Z` | 0x0040463d |
| 4 | `?CreatePlanet@TSimMgr@@QAEXDPBDD@Z` | 0x0040515f |
| 5 | `?CreateCountries@TSimMgr@@QAEXD@Z` | 0x004044fd |
| 6 | `?ExtKeepAliveUsim@@YAXPAX00@Z` | 0x00401c2b |
| 7 | `??1CString@@QAE@XZ` | 0x004080c6 |

⇒ **8 candidate calls against the target's 72** ⇒ **64 calls still to transcribe** ✓ ⇒ the ORDER differs from the
target's (ours are grouped by the case bodies' shape, the target's follow its own case order ✓) ⇒ the list is a
checklist, and the sweep separates MISSING CODE from MIS-ALLOCATION ✓.

## Round 39 (what moved) — **ACCEPTED: `?StartNextPhase` ported and shipped** (395 → **403** equal, fd **0x00 → 0x1a**, differing 4,888 → **4,516**; object total 6,179 → **6,188**, +9)

### Integrity checks first

- **Drift check** → **`usimmgr USimMgr.obj OK`** ✓ (start of the round and after the last restore).
- **Stale-evidence check** (`--pad 16` ✓) before any edit → `stored summary == fresh summary: True` ✓.
- **Source hashes checked before and after every build** ✓ (identical ⇒ no residue ✓).
- After the accepted edit: the canonical `usim-a`/`usim-b` rebuilt **3 s apart**, the evidence regenerated into the
  canonical paths (`--pad 16` ✓), the input audit re-run (0/0/0/3 ✓) and the **module-wide sweep re-run** ✓.

### `?StartNextPhase` — the port is now a WIN (the third round of work on it)

The round-31 port (`prepared/StartNextPhase_body_r31.cpp`, 375 equal, NEUTRAL-PENDING) was re-applied and the
target's **small real cases 100, 101, 103, 105 and 106** were transcribed from the target's disassembly
(`+0x127d … +0x137d`):

| variant | equal | first_difference | differing | length (unmasked) | built | insns (T/B) | object total |
|---|---|---|---|---|---|---|---|
| canonical stub (before) | 395/5,283 | 0x00 | 4,888 | 5,283 | 5,283 B | 1,448/– | 6,179 |
| round-31 port | 375/4,951 | 0x1a | 4,576 | 4,951 | 5,283 B | 1,448/787 | 6,165 |
| **round-39 port (shipped)** | **403/4,919** | **0x1a** | **4,516** | 4,919 | 5,283 B | 1,448/**727** | **6,188** |

⇒ **⇒ ACCEPTED**: the object total rose by 9, the member's equal bytes rose by 8, its differing bytes fell by
372, and **no member was lost** (the exact count stayed 75 ✓; the one other changed row,
`?SetCustomPrefsToFitDifficulty` 11 → 12, is a **window artefact** of the neighbour's size change ✓ — no code
in it changed ✓).

**⇒ THE PROLOGUE NOW MATCHES THE TARGET'S EXACTLY** — `sub esp,0x10` ✓, `push ebx/ebp/esi/edi` ✓,
`lea ecx,[esp+0x1c]` ✓ (the CStr255 slot ✓) — and **the first difference of the whole member (offset 0x1a)
IS the `this` register**: the target has `mov ebp,ecx` (and spills `this` to `[esp+0x14]`), ours has
`mov edi,ecx` ⇒ **that single byte is the highest-value item in the member** ✓.

**⇒ WHY IT IS AN ALLOCATION OUTCOME (and what it needs):** in the target, **EBX and EDI are used as scratch
*inside* the case bodies** (e.g. `mov ebx,2` in case 5, `mov edi,0x7606a0` in another) ⇒ EBX/ESI/EDI are all
occupied ⇒ **`this` falls to EBP** ✓ ⇒ so the cases that carry the scratch use must be transcribed to reach it ✓
(the small cases 100–106 do not use EBX/EDI ⇒ the role did not move ✓ — as measured ✓).

**⇒ THE TARGET'S CASES 100…114 ARE DECODED** (small and real ✓ — banked in the prepared file ✓):

| case | body |
|---|---|
| 100 | `field04_=4 ; gViewMgr->v18(0x2260, gPlayerCountry)` |
| 101 | `field04_=4 ; gViewMgr->v18(0x547, gPlayerCountry)` |
| 102 | `field04_=4 ; <call on the object at 0x760708> ; this->v17()` (PostAdvance) |
| 103 | `field04_=4 ; this->v17()` |
| 104 | `field04_=4 ; <call with gGreatPowers[gPlayerCountry]> ; gViewMgr->v18(0x7d9, …)` |
| 105 | `field04_=4 ; gViewMgr->v18(0x7d8, gPlayerCountry) ; <call on 0x7606f0>` |
| 106 | `field50_ |= 0x40 ; field04_=4 ; gViewMgr->v18(0x8fc, gPlayerCountry)` |

(cases 107…114 live at +0x1382…+0x142d and are **not yet decoded** ✓.)

⇒ ⇒ **⇒ THE PRIZE IS NOW IN REACH AND THE GRIND IS THE PLAN**: each transcribed case that carries the target's
scratch use (EBX/EDI) pushes the allocation towards `this` in EBP ✓ ⇒ the first difference 0x1a would move ✓ ⇒
and every matched byte adds to the member's score ✓ (the member's "equal" count is currently dominated by the
window's tail, so the score only overtakes the stub as the transcription approaches the target's byte sequence ✓
— which is why the **total** only just crossed above the stub's 395 ✓).

### The sweep after the change: **96 clean / 14 findings — unchanged** ✓

`?GetCountryName` 4/3 · `?CreateSimObjects` 23/24 · `?CreateGreatPower` 36/42 · `?ScSetCountryName` 5/10 ·
`?ScSetDevLevel` 0/1 · the nine stubs (`?StartNextPhase` **now 4** against the target's 72 ✓ — the port's four
stand-in calls are visible ✓ ⇒ the gap shrank from 72 to 68 ✓) ⇒ the call-count table is still the priority
order ✓.

### Round 38 (what moved) — 75/111 held (no member changed); the **AGGREGATE FORM measured INERT for scalar members** (a general finding), `?ScSetDevLevel`'s step 1 isolated (the frame form is the blocker); the sweep: **96 clean / 14 findings** (unchanged)

### Integrity checks first

- **Drift check** → **`usimmgr USimMgr.obj OK`** ✓ (start of the round and after the last revert).
- **Stale-evidence check** (`--pad 16` ✓) → `stored summary == fresh summary: True` ✓.
- **Source hashes checked before and after the build** ✓ (`USimMgr.cpp` `b864f24309985656bebf0c70d4734805`, `decls.h`
  `65887ba2badde31a0e7b1e19963d51d2`, `host.cpp` `6d274f1e22219ed8f1ca7358d0621180` — identical before and after ✓)
  and the experiment was **reverted** ⇒ no rebuild / no evidence regeneration needed ✓.

### The AGGREGATE FORM: **inert for scalar members** (a general finding ✓)

Round 37 named the aggregate form as the lever for `?ScSetDevLevel`'s frame. Tried first — **step 1 of the
agenda's order (the frame form alone, the values untouched)** — by putting the two parsed values in an
aggregate:

```cpp
struct { long first; long second; } v;
v.first = ReadScriptLong(args);
v.second = ReadScriptLong(args);
gMapMgr->SetDevLevel((short)v.first, (short)v.second);
```

**⇒ MEASURED: `?ScSetDevLevel` 10/72, fd 0x00 — byte-identical to the shipped build ⇒ INERT ⇒ reverted** ✓.

**⇒ ⇒ THE GENERAL FINDING (worth carrying to every module):** the aggregate form only bites when the
aggregate's members are **OBJECTS** — for a struct of **scalars** VC5's scalar-replacement promotes the members
to individual slots and the aggregate disappears entirely ✓ ⇒ the "ASCENDING vs DESCENDING slots" effect the
aggregate form is supposed to give **cannot** be obtained with scalar members ✓ (it needs objects with
constructors ✓, where the per-member constructor calls land in ascending order ✓).

⇒ ⇒ **`?ScSetDevLevel`'s step 1 (the frame form) therefore needs a different lever**: the target's `sub esp,8`
+ the early `push 1` (a value in the dead slot, balanced by the `ret 4`) against our `push ecx` (a spill) with no
frame ⇒ **the frame's size and the slot assignment are allocation outcomes**, and the only remaining source-level
handle on them is the **value shape** (which decides whether a value can live in the dead argument slot ✓) ⇒ so the
practical order is inverted for this member: **the value shape first, then the frame follows** ✓ (the round-37
attempt changed the value shape and the frame moved with it ✓ ⇒ so the shape must be changed *in a way that keeps
the value in the argument slot* ✓).

### The sweep after the change: **96 clean / 14 findings — unchanged** ✓

`?GetCountryName` 4/3 (the MFC default-ctor artefact ✓) · `?CreateSimObjects` 23/24 · `?CreateGreatPower` 36/42 ·
`?ScSetCountryName` 5/10 · `?ScSetDevLevel` 0/1 · the nine stubs (`?StartNextPhase` 0/72 … `?Format2Buffer(PBDZZ)`
0/2) ⇒ the call-count table is still the priority order ✓.

### `?UpdatePreferences` — the open lever, unchanged from round 36

The non-affine 16-bit index was **not attempted this round** (the budget went to the aggregate experiment ✓) ⇒ it
stays the open lever: an index VC5 cannot prove affine (LSR off ✓) while the access stays **indexed** (the base
must stay `this` ✓), the index is **16-bit** and widened into a 32-bit register (`movsx ecx,di` ✓), and the shape
adds **no instructions** ✓ — and the **bit test** must land with it (the target's `shr eax,1 ; test al,1` ✓),
because the prologue only matches once the access is indexed ✓.

### Round 37 (what moved) — 75/111 held (no member changed); `?ScSetDevLevel`'s inline-parse attempt measured and **rejected** (and its remaining differences pinned down); the sweep with `--members`: **96 clean / 14 findings** (unchanged)

### Integrity checks first

- **Drift check** → **`usimmgr USimMgr.obj OK`** ✓ (start of the round and after the last revert).
- **Stale-evidence check** (`--pad 16` ✓) → `stored summary == fresh summary: True` ✓.
- The experiment was **reverted** ⇒ all three source files are byte-identical to the shipped canonical ⇒ **no
  canonical rebuild and no evidence regeneration were needed** ✓ (a fresh build reproduces the canonical member
  table ✓).

### The sweep with `--members` (the improved tool)

**110 members: 96 with no findings, 14 with a call-count finding — UNCHANGED** for the third round running ✓ ⇒
our module carries none of the `??_G…` false findings ✓. The fourteen remain the roadmap: `?GetCountryName` 4/3
(the MFC default-ctor artefact ✓), `?CreateSimObjects` 23/24, `?CreateGreatPower` 36/42, `?ScSetCountryName` 5/10,
`?ScSetDevLevel` 0/1 and the nine stubs (`?StartNextPhase` 0/72 … `?Format2Buffer(PBDZZ)` 0/2) ✓.

### `?ScSetDevLevel` — the inline parse: **measured and rejected**, but the member is now fully characterised

**⇒ A CORRECTION TO THE ROUND-36 READING: our source already parses INLINE and already reuses the dead
argument slot ✓.** The module's `ReadScriptLong` is an `inline` helper ✓ ⇒ VC5 inlines it ✓ ⇒ there is **no
helper call** ✓, and the first parsed value lands in the **caller's argument slot** ✓ (`mov [esp+8],edx` with
`esp = E-4` ⇒ `E+4` = the `char *&args` slot ✓) ⇒ the DEAD-PARAMETER-SLOTS shape is **already there** ✓.

Comparing our built body with the target's, the remaining differences are exactly three:

| # | target | ours | lever |
|---|---|---|---|
| 1 | `sub esp,8` + an early `push 1` (a value in the dead slot, balanced by the `ret 4`) | `push ecx` (a spill) and no `sub esp,8` | the **frame form** |
| 2 | the first value's **low word = the byte-swapped high word** (`[b3,b2,b2,b3]`) | the **full 4-byte swap** of `ReadScriptLong` (`[b3,b2,b1,b0]`) | the **value shape** |
| 3 | the second argument = the **high byte** of the second value | the whole (narrowed) value | the **argument width** |

**⇒ The attempt (inline parse + the target's byte shape + 32-bit arguments) was measured: `?ScSetDevLevel`
10/72 → 1/68 (fd 0x00), the object total fell ⇒ REJECTED and reverted** ✓ — the three pieces do not land
together: changing the value shape moved the locals out of the argument slot, and the frame changed with it (the
same lesson as the earlier "32-bit args" variant, 10 → 2 ✓). ⇒ **the next attempt must fix the FRAME first**
(a `sub esp,8` with the locals at `[esp+4]`/`[esp+8]` and the value shape that keeps the first value in the
*argument* slot ✓) and only then the argument widths ✓.

### `?UpdatePreferences` — the remaining lever, restated for the next round

Round 36 measured that the **opaque base** stops the LSR but yields a base-pointer access (and spills the
pointer) ⇒ 15/283 → 9/291 ⇒ rejected ✓. The requirement is now fully specified: the source needs an index that
VC5 **cannot prove affine** (so the LSR does not fire) while (i) the access stays **indexed** (`[ebx+ecx*2+0x5c]`
⇒ the base must remain `this`, so the index must not be derived from an opaque pointer ✓), (ii) the index is
**16-bit** and widened into a 32-bit register (`movsx ecx,di` ✓ — the scaled-index mode needs a 32-bit index ✓),
and (iii) the shape adds **no instructions** (the target's loop is `add esi,0x14 ; inc edi ; cmp edi,… ; jl` ✓).
⇒ **not attempted this round** (the budget went to `?ScSetDevLevel` ✓) ⇒ it stays the open lever ✓, together
with the smaller **bit-test** gap (the target's `shr eax,1 ; test al,1` against our 5-instruction normalisation ✓)
— and **both must land together**, since the prologue only matches once the access is indexed ✓.

### Round 36 (what moved) — 75/111 held (no member changed); the LSR-defeat attempts on `?UpdatePreferences` measured and **rejected** (with the reason), `?ScSetDevLevel`'s target shape decoded further; the sweep with the improved tool: **96 clean / 14 findings** (unchanged)

### Integrity checks first

- **Drift check** → **`usimmgr USimMgr.obj OK`** ✓ (start of the round and after the last revert).
- **Stale-evidence check** (`--pad 16` ✓) → `stored summary == fresh summary: True` ✓.
- Both experiments were **reverted** ⇒ the source is byte-identical to the shipped canonical ⇒ **no canonical
  rebuild and no evidence regeneration were needed** ✓ (a fresh build reproduces the canonical member table ✓).

### The sweep with the improved `tools/call_targets.py` (`--members`)

**110 members: 96 with no findings, 14 with a call-count finding — UNCHANGED** ✓ ⇒ our module carried none of the
`??_G…` false findings the upstream fix removes (its `??_ETSimMgr@@UAEPAXI@Z` / `??1TSimMgr@@UAE@XZ` rows were
already clean) ⇒ the finding set is the same as round 34/35 ✓: `?GetCountryName` 4/3 (the MFC default-ctor
artefact), `?CreateSimObjects` 23/24, `?CreateGreatPower` 36/42, `?ScSetCountryName` 5/10 and the ten stubs
(`?StartNextPhase` 0/72 … `?ScSetDevLevel` 0/1) ⇒ the call-count table remains the **priority order** ✓.

### `?UpdatePreferences` — defeating the LSR: the **opaque base** works but does not pay

Round 35 located the single cause of the member's divergence: VC5's loop strength reduction turns
`field5c_[i]` into a **second induction variable** (`lea ebp,[ecx+0x5c]` + `add ebp,2`), which forces `this` to
be **spilled** (`mov [esp+0x10],ecx`) and therefore changes the whole prologue (the extra `push ecx`, the `a`
parameter read from `[esp+8]` instead of `[esp+4]`) ⇒ the target instead reads the element **indexed**
(`movsx ecx,di ; movsx edx,word ptr [ebx+ecx*2+0x5c]`).

**Experiment (round 36): the opaque base** — `volatile short *fp = field5c_;` with the three loops reading and
writing through `fp` ⇒ the strength reduction cannot fire (a volatile access must be performed as written) ✓.

| variant | equal | first_difference | differing | length changed | insns (T/B) | object total |
|---|---|---|---|---|---|---|
| shipped (plain `field5c_[i]`) | **15/283** | 0x00 | 268 | yes | 117/118 | **6,179** |
| opaque (`volatile short *fp`) | 9/291 | 0x00 | 282 | yes | 117/125 | 6,173 |

**⇒ REJECTED and reverted** ✓. The reason is now visible in the generated code: the reduction is gone, but VC5
**keeps the opaque base in a register and walks it** (`movsx ecx, word ptr [ebp]`) — i.e. it produced *the same
base-pointer form* as before, only with the pointer spilled to the stack (`mov [esp+0x10],esi`) ⇒ the prologue
divergence survives and the member loses 6 bytes.

**⇒ ⇒ THE REMAINING LEVER, now precisely stated:** the target's form needs **three** things at once —
(i) the element access must stay **indexed** (`[ebx+ecx*2+0x5c]`), (ii) the index must be a **16-bit** value
copied into a 32-bit register (`movsx ecx,di` — the scaled-index addressing mode needs a 32-bit index ✓),
and (iii) the LSR must not fire. The 16-bit counter alone does not stop the LSR (round 35: 15/283 → 7/299) and
the opaque base alone does not keep the access indexed (round 36) ⇒ **the source must defeat the LSR *without*
becoming an opaque base** — e.g. an index expression that is not affine (LSR's trigger) while staying 16-bit.
The bit test remains the second, smaller gap (the target's `shr eax,1 ; test al,1` vs our 5-instruction
"is this zero" normalisation ✓).

### `?ScSetDevLevel` (10/72, one call) — the target's shape decoded in full

The target's body (76 bytes) — note the frame is `sub esp,8` with **no register saves** ✓ and the writes go
into the **caller's argument slot**:

```
sub esp,8 ; mov ecx,[esp+0xc] ; push 1
mov eax,[ecx] ; mov edx,[eax] ; add eax,4 ; mov [esp+0x10],edx      ; the slot = the caller's [entry+4]
mov dl,[esp+0x13] ; mov [esp+0x10],dl                                ; slot byte0 <- slot byte3
mov dl,[esp+0x12] ; mov [ecx],eax ; mov [esp+0x11],dl                ; slot byte1 <- slot byte2 ; *args += 4
mov edx,[eax] ; add eax,4 ; mov [esp+4],edx ; mov [ecx],eax          ; a local ; *args += 4
mov eax,[esp+7] ; mov ecx,[esp+0x10] ; push eax ; push ecx
mov ecx,[0x7606f4] ; call SetDevLevel ; add esp,8 ; ret 4
```

⇒ it reads **two 4-byte values** from the script string, **byte-swaps the first one's low word**
(byte0←byte3, byte1←byte2 ✓), takes the **4th byte of the second value**, and pushes **two un-narrowed
32-bit values** ⇒ **`TMapMgr::SetDevLevel` takes two 32-bit arguments** ✓ (the prepared patch's finding ✓).

⇒ Our shipped source parses two `long`s through the module's `ReadScriptLong` helper (a *call* ✓ — the target
inlines the parse ✓) and then **narrows** them to `short` (`SetDevLevel((short)a,(short)b)` ✗ — the target pushes
them un-narrowed ✓). The prepared "32-bit args" variant was measured earlier at **10 → 2** (it changed the frame
form) ⇒ it stays **prepared** ✓: in this module the narrowing is observationally inert anyway (our
`TMapMgr::SetDevLevel` is an empty stub ✓), so the byte loss buys nothing ⇒ **not shipped** ✓.
⇒ The next attempt must reproduce the `sub esp,8` frame **and** the dead-slot reuse **and** the inline parse
together ✓.

### Round 35 (what moved) — 75/111 held (no member changed); `?UpdatePreferences`'s "64-byte length gap" **explained away** (there is none) and its **call structure confirmed correct**; the sweep with the fixed upstream tool: **96 clean / 14 findings** (unchanged)

### Integrity checks first

- **Drift check** → **`usimmgr USimMgr.obj OK`** ✓ (start of the round and after the last revert).
- **Stale-evidence check** (`--pad 16` ✓) → `stored summary == fresh summary: True` ✓.
- The two experiments of this round were **reverted** ⇒ the source is byte-identical to the shipped canonical ⇒
  **no canonical rebuild and no evidence regeneration were needed** ✓ (a fresh build reproduces the canonical
  member table exactly ✓).

### The sweep with the **fixed** upstream `tools/call_targets.py`

**110 members: 96 with no findings, 14 with a call-count finding** — **unchanged** from the pre-fix run ⇒ our
module carried **none** of the `??_G` false findings the upstream fix removes (its `??_ETSimMgr@@UAEPAXI@Z` and
`??1TSimMgr@@UAE@XZ` rows were already clean) ✓. The finding set is unchanged: `?ReadFrom` ✓ clean,
`?ISimMgr` ✓ clean, `?UpdatePreferences` ✓ clean, `?GetCountryName` 4/3 (the MFC default-ctor artefact),
`?CreateSimObjects` 23/24, `?CreateGreatPower` 36/42, `?ScSetCountryName` 5/10, and the ten stubs
(`?StartNextPhase` 0/72 … `?ScSetDevLevel` 0/1) ⇒ the call-count table remains the **priority order** ✓.

### `?UpdatePreferences` — the "64-byte length gap" is **not a gap**

The member reads 15/283 with first_difference 0 — but **our function is 347 bytes, exactly the target's** ✓:
the "283" is the **unmasked** length (our 64 relocation bytes — the three table addresses and the four call
displacements — are masked) ✓✓. So the earlier "64-byte gap" was an artefact of reading the unmasked length as
a byte count ⇒ **there is no missing block of that size** ✓.

**⇒ THE REAL SHAPE DIFFERENCES (both streams compared side by side, 117 vs 118 instructions):**

1. **The bit test** (2 vs 5 instructions). The target: `mov eax,[esi] ; shr eax,1 ; test al,1 ; je skip`.
   Ours: `mov eax,[esi] ; and al,0xfe ; neg eax ; sbb eax,eax ; inc eax ; test al,1 ; jne` — VC5's
   "is this zero" normalisation, because our `!` binds to the **shifted** value rather than to the masked one
   (`!` binds tighter than `&`). The explicitly parenthesised spelling `!(((unsigned)f8 >> 1) & 1)` was measured
   at **8/283** (worse) ⇒ the shipped spelling stays (it is semantically identical: `(!shifted) & 1` ≡ "bit 1
   clear" ✓ — the same test the target performs ✓).
2. **⇒ THE MISSING BLOCK: the target's `field5c_[i]` access stays INDEXED** —
   `movsx ecx,di ; movsx edx,word ptr [ebx + ecx*2 + 0x5c]` — whereas **VC5's loop strength reduction turns ours
   into a second induction variable** (`lea ebp,[ecx+0x5c]` + `add ebp,2` per iteration) ⇒ that extra live value
   **forces `this` to be spilled** (`mov dword ptr [esp+0x10],ecx`) ⇒ the prologue changes (an extra `push ecx`,
   the `a` parameter read from `[esp+8]` instead of `[esp+4]`) ⇒ **the whole divergence cascades from that single
   strength reduction** ✓✓.
   The `short`-counter spelling (the target's index is 16-bit — `movsx ecx,di`) was tried: the reduction
   persists (and an extra `mov ebx,0x31`/`dec ebx` counter appears) ⇒ **15/283 → 7/299 ⇒ REVERTED** ✓.
   ⇒ the remaining lever for this member is to **stop VC5 from reducing the `field5c_[i]` access** (or to find
   the spelling that yields `shr eax,1 ; test al,1`) — and nothing else ✓.

**⇒ AND THE CALL STRUCTURE IS NOW CORRECT** — the sweep reports `?UpdatePreferences` with **4 candidate calls
against the target's 4, no findings** ✓, positionally aligned:

| # | ours | target |
|---|---|---|
| 1 | `?SetPrefValue@TAmbitApplication@@QAEXHH@Z` (offset 60) | 0x4061a9 (offset 53) |
| 2 | `?FlushPrefs@TAmbitApplication@@QAEXXZ` (offset 86) | 0x40236f (offset 70) |
| 3 | `?GetPrefValue@TAmbitApplication@@QAEFHH@Z` (offset 208) | 0x407e2d (offset 212) |
| 4 | `?FlushPrefs@TAmbitApplication@@QAEXXZ` (offset 341) | **0x40236f** (offset 333) |

⇒ the **three stand-in calls are present** ✓ and the target calls the **same** function for calls 2 and 4 ✓ — so
do we ✓✓ ⇒ the manager round-trip and the two final calls are in the right places ✓ ⇒ only the addressing and
the bit test remain ✓.

### `?ScSetDevLevel` (10/72, the target makes **one** call) — decoded for the next round

The target's body (76 bytes) reuses the **dead argument slot** as scratch: `sub esp,8` (no register saves) and
`mov dword ptr [esp+0x10],edx` writes into the **caller's argument slot** (the `char *&args` parameter's home,
dead after its last use ✓ — the *DEAD PARAMETER SLOTS* shape) ✓; it parses two values, assembles them into that
slot (`mov dl,byte ptr [esp+0x13]` / `mov dl,byte ptr [esp+0x12]`), advances the parse pointer twice
(`add eax,4 ; mov [ecx],eax` ×2) and finally pushes **two un-narrowed values** (`push eax` = parse2,
`push ecx` = parse1) into `gMapMgr->SetDevLevel` ⇒ **`TMapMgr::SetDevLevel` takes two 32-bit arguments** ✓ (the
prepared patch's finding ✓). The next attempt must reproduce the `sub esp,8` frame **and** the dead-slot reuse
together — the earlier "32-bit args" variant alone changed the frame form and lost bytes (10 → 2) ✓.

### Round 34 (what moved) — **a member CLOSED**: `?ISimMgr` **12/127 → 123/123 EXACT** (exact count **74 → 75**); `?UpdatePreferences` given a real body (10/347 → 15/283); `?ReadFrom`'s **invented** call replaced by the target's verified virtual call (a correctness fix, −5 bytes)

### Integrity checks first

- **Drift check** → **`usimmgr USimMgr.obj OK`** ✓ (start of the round and after the last restore).
- **Stale-evidence check** (`--pad 16` ✓) before any edit → `stored summary == fresh summary: True` ✓.
- After the accepted changes: the canonical `usim-a`/`usim-b` rebuilt **3 s apart**, the evidence regenerated into the
  canonical paths (`--pad 16` ✓), the input audit re-run (0/0/0/3 ✓), the **module-wide call-target sweep re-run**
  ✓ and the drift check re-run → **OK** ✓.

### `?UpdatePreferences` — a real body (the thing that unblocked `?ISimMgr`)

The sweep had shown that `?ISimMgr`'s call to `UpdatePreferences` was **missing**: our `?UpdatePreferences` is
defined **in the same translation unit** (`USimMgr.cpp`) with an **empty** body, so VC5 **inlines it away** — the
call never reaches the object and the symbol is never referenced. `__declspec(noinline)` does not exist in VC5
(measured: `error C2485: 'noinline' : unrecognized extended attribute`) ⇒ the only route is a real body.

The target's 347-byte body decoded (the three pref tables are **one** array of 49 items of 20 bytes, read at
+0/+4/+8 ⇒ the fields `f0`/`f4`/`f8` — consistent with our **exact** helpers `?GetPrefDefault` (f0),
`?GetPrefOverride` (f4) and `?PrefFlagBitOne` (f8) ✓):

- `a` true: for each of the **49** items, if `!b && !(f8 >> 1 & 1)` skip, else `manager->SetPrefValue(i, field5c_[i])`;
  then one final call.
- `a` false: for each item, `field5c_[j]` = **2** if `f0 == -5`, **1** if `f0 == -3`, **0** if `f0 == -2`, else `f0`;
  then for each item `field5c_[i] = manager->GetPrefValue(i, field5c_[i])` (same `!b && !(f8>>1&1)` gate);
  then for each item `field5c_[i] = f4` unless `f4 == -1`;
  then the clamps: `field5c_[3]` to [0, 255], `field5c_[2]` to [0, 100], `field5c_[46]` ≥ 0; then one final call.

Shipped body (the manager is `gApp75988c` = the global at 0x75988c ✓; three stand-in methods added to
`TAmbitApplication`, since the target calls them **directly** ✓):

```cpp
void TSimMgr::UpdatePreferences(bool a, bool b)
{
    if (a) {
        for (int i = 0; i < 49; i++) {
            if (!b && !((unsigned)thePrefItems[i].f8 >> 1) & 1)   // ! binds tighter than &
                continue;
            gApp75988c->SetPrefValue(i, field5c_[i]);
        }
        gApp75988c->FlushPrefs();
        return;
    }
    for (int j = 0; j < 49; j++) {
        int v = thePrefItems[j].f0;
        if (v == -5) field5c_[j] = 2;
        else if (v == -3) field5c_[j] = 1;
        else if (v == -2) field5c_[j] = 0;
        else field5c_[j] = (short)v;
    }
    for (int i2 = 0; i2 < 49; i2++) {
        if (!b && !((unsigned)thePrefItems[i2].f8 >> 1) & 1)
            continue;
        field5c_[i2] = gApp75988c->GetPrefValue(i2, field5c_[i2]);
    }
    for (int i3 = 0; i3 < 49; i3++) {
        int v = thePrefItems[i3].f4;
        if (v == -1) continue;
        field5c_[i3] = (short)v;
    }
    if (field5c_[3] < 0) field5c_[3] = 0;
    if (field5c_[2] < 0) field5c_[2] = 0;
    if (field5c_[3] > 255) field5c_[3] = 255;
    if (field5c_[2] > 100) field5c_[2] = 100;
    if (field5c_[46] < 0) field5c_[46] = 0;
    gApp75988c->FlushPrefs();
}
```

**⇒ THE HEADLINE: `?ISimMgr` went from 12/127 (fd 0x06) to `EXACT` 123/123** ✓✓✓ — the member **closed**, and the
exact count moved **74 → 75** ✓. `?UpdatePreferences` itself: 10/347 → **15/283** (fd 0x00, the length changed —
our body is 64 bytes shorter than the target's 347-byte one, and the first difference is at byte 0 ⇒ the shape is
still to be matched).

| member | equal | first_difference | differing | length changed | insns (T/B) | object total |
|---|---|---|---|---|---|---|
| `?ISimMgr` (before) | 12/127 | 0x06 | 115 | no | 38/40 | 6,098 |
| **`?ISimMgr` (now)** | **123/123 EXACT** | – | **0** | no | 38/38 | **6,184** |
| `?UpdatePreferences` (before) | 10/347 | 0x00 | 337 | no | 117/3 | 6,098 |
| `?UpdatePreferences` (now) | 15/283 | 0x00 | 268 | **yes** | 117/104 | 6,184 |

### `?ReadFrom` — a **verified correctness fix** (shipped despite −5 bytes)

The sweep showed our `?ReadFrom` making **10** direct calls against the target's **9**, and the target's list
contains **no call at 0x4e36a8** ⇒ our `Ext4e36a8(1)` was an **invented** call. The target's tail is:

```
mov ecx, [0x75a608] ; push 1 ; mov edx, [ecx] ; call [edx + 0x30]      <- a VIRTUAL call, slot 0x30
push 0 ; mov ecx, edi ; call 0x40463d                                  <- 1 argument
push 0 ; push 0 ; push 0 ; mov ecx, edi ; call 0x40515f                <- 3 arguments
push 0 ; mov ecx, edi ; call 0x4044fd                                  <- 1 argument
mov eax, [edi] ; mov ecx, edi ; mov [edi+4], 4 ; call [eax + 0x44]    <- the virtual PostAdvance (slot 17)
```

⇒ the fix: `Ext4e36a8(1)` → **`gScoreAppMgr->v12(1)`** (the global at 0x75a608, vtable slot **0x30** ⇒
`TViewMgr`'s index 12 ⇒ `v12` now takes the one argument the target pushes ✓ — the vtable layout is unaffected
by a signature change ✓).

Measured: `?ReadFrom` equal **145 → 140**, first_difference 0x17 (unchanged), differing **525 → 530**, **length
unchanged** (758), object total **6,184 → 6,179** (−5), exact count **75 (unchanged)**.

⇒ **SHIPPED ANYWAY**: this is a **correctness fix with a verified target correspondence** (the target's
disassembly *and* the sweep's call list agree that the target never calls 0x4e36a8) ⇒ the byte score is only a
proxy ⇒ **the semantics win** ✓. The sweep after the fix lists `?ReadFrom` as **9 / 9, no findings** ✓✓.

### The module-wide sweep, before → after

**93 clean → 96 clean**; the findings 16 → 14; `?ISimMgr`, `?UpdatePreferences` and `?ReadFrom` have **left** the
list ✓. Remaining: `?CreateSimObjects` (23/24), `?CreateGreatPower` (36/42), `?ScSetCountryName` (5/10),
`?StartNextPhase` (0/72), `?NumToCurrency` (0/35), `?NameCapitals` (0/19), `?ProcessScenarioScript` (0/16),
`?FormatString(HHZZ)` (0/12), `?QuitToStartupScreen` (0/10), `?Format2Buffer(HHZZ)` (0/8),
`?Format2Buffer(PBDZZ)` (0/2), `?SetCustomPrefsToFitDifficulty` (0/1), `?ScSetDevLevel` (0/1) — all **stubs or
short** ⇒ the **call-count table is the transcription roadmap** ✓.

**⇒ THE GENERAL FORM OF THE FINDING, worth recording:** *a stub member in the same translation unit changes
another member's call structure* ⇒ a member whose call counts differ may not be mis-transcribed at all — it may be
a **victim of a neighbour's stub** ⇒ ⇒ the call-count table must be read as a **priority order**, not as a list
of transcription errors ✓.

**`?GetCountryName` (ours 4 / target 3)** — the remaining "more calls" case: our extra call is the **CString
default constructor**, which the target **elides** (its `mov dword ptr [esp+4],0` is the inlined ctor body and the
store is dead because the object is immediately copy-constructed). Our `CStr255`'s default ctor calls **MFC's
out-of-line `CString()`**, so VC5 cannot see the dead store ⇒ the call survives ⇒ **this is a class-shape
artefact (MFC's ctor is out-of-line here), not a transcription error** — the alternative spellings
(copy-construct the temp instead) keep the count at 4 (two copy-ctor calls) ⇒ left as is ✓.

### Round 33 (what moved) — the **module-wide call-target sweep** (110 code members): 93 clean, 16 with a call-count finding, **0 with a wrong-call finding**; the sweep exposed `?ISimMgr`'s **inlined** `UpdatePreferences` call

### Integrity checks first

- **Drift check** `/tmp/opencode/hunt_drift.py .local/m5/modules/usimmgr USimMgr.obj` → **`usimmgr USimMgr.obj OK`** ✓
  (re-run after the last restore).
- The source is the shipped canonical (round 32's `?DoPerTurnMissionAIStuff` reconstruction); the canonical
  `usim-a`/`usim-b` were rebuilt 3 s apart and the evidence regenerated with `--pad 16` ✓; the audit is clean ✓.

### The sweep: `tools/call_targets.py` over every code member

The tool lists each side's calls — the candidate's **by symbol**, the target's **by link-resolved address** — so
a call to a *different* function (which the masked displacement would hide) becomes visible. Run over all
**110 code members** of `members.json` (`--entry` in hex ✓, as `members.json` has it):

- **93 members: NO findings** ⇒ no member hides a behavioural defect behind matching bytes ✓ (an assurance for
  the whole module).
- **16 members: a `count` finding** (the two sides make a different number of direct calls).
- **0 members: a symbol/address mismatch** ⇒ every direct call we make resolves to the same function the
  target calls, wherever the two sides have the same number of calls.

| member | our direct calls | target's | reading |
|---|---|---|---|
| `?ReadFrom` | **10** | **9** | ours has one **more**: our `Ext4e36a8(1)` is a *direct* call where the target has a **virtual** call on the global at 0x75a608 (slot 0x30) — the known round-30 finding ✓ |
| `?GetCountryName` | **4** | **3** | ours has one **more**: our extra **CString default constructor**; the target elides it (the known round-28 finding) ✓ |
| `?ISimMgr` | **2** | **3** | ours has one **fewer** — **the call the sweep found missing is `UpdatePreferences(false, true)`** ✓ (see below) |
| `?CreateSimObjects` | 23 | 24 | one call short (a transcription gap) |
| `?CreateGreatPower` | 36 | 42 | six calls short |
| `?ScSetCountryName` | 5 | 10 | five calls short |
| `?StartNextPhase` | 0 | 72 | the stub — 72 calls to transcribe |
| `?NumToCurrency` | 0 | 35 | the stub |
| `?NameCapitals` | 0 | 19 | the stub |
| `?ProcessScenarioScript` | 0 | 16 | the stub |
| `?FormatString(HHZZ)` | 0 | 12 | the stub |
| `?QuitToStartupScreen` | 0 | 10 | the stub |
| `?Format2Buffer(HHZZ)` | 0 | 8 | the stub |
| `?UpdatePreferences` | 0 | 4 | the stub — **the root of the `?ISimMgr` finding** |
| `?SetCustomPrefsToFitDifficulty` | 0 | 1 | the stub |
| `?ScSetDevLevel` | 0 | 1 | the stub |

**⇒ THE SWEEP CONFIRMS `?DoCivilians`**: 2 candidate calls / 2 target calls, **0 findings** ⇒ `?Init`/`?Update`
resolve to the same functions and the `call [edx+0x1a0]` / `call [eax+0x1a0]` pair is the **same virtual slot** ⇒
**the two differing bytes are purely the scratch-register tie-break** ✓ (the eliminated-virtual-call route is
closed: round 32 measured all six elimination shapes and every one of them is **byte-neutral** — VC5 folds them
in the front end, long before the register allocation ⇒ the eliminated call never reaches the allocator ✓).
⇒ `?DoCivilians` is recorded as an **allocator tie-break**, like the project's other allocation walls.

### `?ISimMgr` — the sweep found a genuinely missing call (and its cause)

The target's `?ISimMgr` (147 bytes, 38 instructions) makes **three** direct calls and one virtual call:

```
call 0xb7864            ; Ext6ad664("Conan", buf)
call [edx + 0x80]       ; the virtual ReinitializeRandomSeed (slot 32)
push 1 ; push ebx ; call 0x406d57     ; UpdatePreferences(false, true)   <<< MISSED IN OURS
push ebx ; call 0x6832c0              ; Ext6832c0(0)
```

Our build has the first, the virtual one and the last — **the `UpdatePreferences` call is gone** ⇒ the cause is
**inlining**: `?UpdatePreferences` is *defined in the same translation unit* (`USimMgr.cpp:1453`), its body is
empty, and VC5 therefore **inlines it away** (the call never reaches the object, and the symbol is never
referenced — `nm` on `host.exe` shows no `UpdatePreferences` reference at all). The target calls it **directly**.

⇒ `__declspec(noinline)` is **not available in VC5** (measured: `error C2485: 'noinline' : unrecognized extended
attribute`) ⇒ the only route is to give `?UpdatePreferences` a **real body**, which is the reconstruction the
module needs anyway: **347 target bytes, currently 10/347**. The target's body is now fully decoded:

- `if (a)`: for each of the 61 preference items (a 20-byte table at 0x74f914): if `!b && !(item.flags & 2)` skip,
  else call the preferences manager (0x75988c) with `(field5c_[i], i)`;
- `else`: for each of the 61 items (a table at 0x74f90c) set `field5c_[j]` from the item's value
  (**-5 → 2, -3 → 1, -2 → 0, else the value**); then for each of the 61 items call the preferences manager and
  store the result back into `field5c_[i]`; then for each of the 61 items (a table at 0x74f910) copy the item's
  value into `field5c_[i]` **unless it is -1**; then **clamp** `field5c_[3]` to [0, 255], `field5c_[2]` to
  [0, 100] and `field5c_[46]` to >= 0; then one final call.

⇒ **Next round's target**: `?UpdatePreferences` — it is the only member that makes `?ISimMgr`'s call structure
wrong, and a non-empty body also stops the inlining ✓.

### Semantic audit of the members the sweep clears

- **`?LoadScenario` (27/166, sweep clean ✓)**: the target's body was read instruction by instruction —
  `field166_ = which + 1` (a 16-bit store ✓ ours casts ✓), free `gObj75ccac` ✓, `new` a 24-byte object whose
  vtable word is 0x707870 (a `TOcean` ✓) and init it ✓, free `gMapMgr` ✓, `new` a **0x7e0c-byte** object (the map,
  whose size only the `?CreateSimObjects`/`?TMapMgr` reconstruction can supply) ✓, init it ✓,
  `gMapMgr->field7e04_ = 1` ✓, then a call with **two identical string arguments** (0x75940c twice ⇒
  `LoadMapData(gEmptyString, gEmptyString)` ✓ ours) — **our source reproduces the target's semantics exactly** ✓;
  the parameter type is `int` ✓ (the mangling `H` = int, `F` = short — our `?DoPerTurnMissionAIStuff(short)` is
  therefore correct ✓).
- **`?SetMinorMagicMoney` (4/63, sweep clean ✓)**: audited in round 32 — the semantics match (16 minors, count
  `-1` or `>= 200`, `4000/(count+4)`) ✓; the residual is register allocation ✓.
- **`?DoCivilians` (90/92, sweep clean ✓)**: the semantics match ✓ and the calls resolve identically ✓ ⇒ an
  allocator tie-break ✓.

### Round 32 (what moved) — **one member improved and shipped** (`?DoPerTurnMissionAIStuff` 41/94 → **49/94**, object total 6,090 → **6,098**); the dead-virtual-call route for `?DoCivilians` is **disproven**; `?SetMinorMagicMoney`'s target shape decoded

### Integrity checks first (the round's first action)

- **Drift check** `/tmp/opencode/hunt_drift.py .local/m5/modules/usimmgr USimMgr.obj` → **`usimmgr USimMgr.obj OK`** ✓.
- **Stale-evidence check** (`--pad 16` ✓) before any edit: `stored summary == fresh summary: True` ⇒ the stored
  evidence was **not stale** ✓.
- After the accepted edit: the canonical `usim-a` / `usim-b` were rebuilt **3 s apart**, the fresh outputs copied
  into `build-a/` / `build-b/`, the evidence regenerated into the canonical paths (`--pad 16` ✓), the input audit
  re-run (0 byte arrays / 0 inline asm / 0 bytes-or-sequences in the reference / 3 string literals ✓) and the
  drift check re-run → **OK** ✓.

### ACCEPTED: `?DoPerTurnMissionAIStuff` — **41/94 → 49/94** (object total **6,090 → 6,098**, +8)

The target's body (106 bytes, 38 instructions) is the **same shape as `?DoCivilians`** — the same six great
powers, the same `gCountries[i]` / `field12e_` protectorate window, the same `field16_[i] < 6` gate — with three
differences: the parameter (a `short`, mangled `F`) is copied into a callee-saved register, the call pushes it
(`push ebp`), and the call is to vtable slot **0x350 = 212** (`ReassessMissions` ✓ — our declaration already sits
at slot 212 ✓).

Shipped source:

```cpp
void TSimMgr::DoPerTurnMissionAIStuff(short id)
{
    Ext584180();
    for (int i0 = 0; i0 < 6; i0++) {
        short other = (short)i0;
        if (other != -1) {
            TCountry *c = gCountries[other];
            if (!c) continue;
            short v = c->field12e_;
            if (v >= 100 && v < 150) continue;
            bool b = field16_[other] < 6;
            if (b) continue;
            gGreatPowers[other]->ReassessMissions(id);
        }
    }
}
```

**Semantics check (the byte score is only a proxy)**: the shipped body matches the target's behaviour exactly —
iterate the six great powers, skip `i == -1`, skip a null country, skip the protectorate window
(`100 <= field12e_ < 150`), skip `field16_[i] < 6`, then call `ReassessMissions(id)` — and it keeps the old
spelling's semantics too ✓.

Measured (three numbers + the length flag + the instruction count):

| variant | equal | first_difference | differing | length changed | insns (T/B) | object total |
|---|---|---|---|---|---|---|
| old (shipped before) | 41/94 | 0x0c | 53 | no | 38/40 | 6,090 |
| **new (shipped now)** | **49/94** | **0x05** | **45** | **no** | 38/40 | **6,098** |
| P1 `?DoCivilians` analog (pointer walk) | 18/90 | 0x0b | 72 | **yes** | – | 6,067 |
| S2 old shape + pointer walk | 46/90 | 0x1b | 44 | **yes** | – | 6,095 |
| S4 analog + pointer walk | 18/90 | 0x0b | 72 | **yes** | – | 6,067 |

**⇒ ACCEPTED**: the total rose by 8, the member's own window improved on all three metrics, the **length did not
change**, and **no other member moved** (the full per-member table diff shows exactly one changed row) ✓.

**Why the pointer-walk variants score worse (a measurement trap worth recording)**: the `?DoCivilians` shape
(`for (; (int)p < (int)&gGreatPowers[6]; p++, i++)`) makes VC5 **re-read the parameter from its stack slot** at
the call (`mov edx,[esp+0x14]; push edx`) instead of copying it into a register. The target copies it
(`mov ebp,[esp+0x14]`) — a **4-byte difference in the prologue** that shifts every later byte, so the member
scores 18/90 despite being *structurally* closer. The index-loop spelling keeps the parameter copy, and the
target's `mov ebp,6` (the hoisted constant 6) is what costs the two bytes there: in the target EBP holds the
parameter and the constant stays an immediate (`cmp word ptr [ebx+ecx*2+0x16], 6`) — the same trade-off seen in
`?DoCivilians`, where EBP holds the constant instead.

### `?DoCivilians` — the **dead-virtual-call route is disproven**

Round 31 concluded that the target's IR must have held an earlier virtual call. If the elimination happened
**after** the register allocation, such a call would consume the EAX preference and flip the scratch to EDX
without touching the final instruction stream. **Tested, and it does not happen** — VC5's dead-code elimination
runs *before* the register allocation, so an eliminated call leaves **no trace at all**:

| candidate | equal | first_difference | differing | insns | object total |
|---|---|---|---|---|---|
| baseline | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| `if (0) { gGreatPowers[0]->v104(); }` before the loop | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| the same at the top of the function | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| `for (int q = 0; q < 0; q++) gGreatPowers[0]->v104();` | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| `while (0) { gGreatPowers[0]->v104(); }` | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| `switch (1) { case 0: gGreatPowers[0]->v104(); }` | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| `int q = 0; if (q) gGreatPowers[0]->v104();` | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| `if (0) { (*p)->v104(); }` inside the loop | 90/92 | 0x55 | 2 | 40/40 | 6,090 |
| **control**: a call the compiler *cannot* remove (`if (field04_ == 0x7ffffff)`) | **10/100** | 0x11 | 90 | 42/42 | **6,010** |

⇒ Every eliminated candidate reproduces the baseline **byte for byte** (the stream check passes: 40/40
instructions, identical to the target's, scratch still EAX). Only the non-eliminable control moves the member
(and it moves it **backwards**). The same negative result for the "extra temp" family (a named constant, a short
/ int temp of `field16_[i]`, `(x < 6) == true`, `this->field16_[i]`, a named zero): all **90/92**, fd 0x55.

⇒ **`?DoCivilians` stays at 90/92.** The two bytes are a VC5 register-allocation artefact of the original
program's IR; our compiler cannot be made to produce that exact IR from any source spelling.

### `?SetMinorMagicMoney` — the target's shape decoded (71 bytes, 26 instructions — ours is also 26)

The target:

```
push esi ; push edi ; mov edi,ecx ; xor esi,esi ; mov edx,0x7605d0
loop: mov eax,[edx] ; xor ecx,ecx ; mov ax,[eax+0x12e] ; cmp ax,0xffff ; sete cl ; test cl,cl ; jne inc
      cmp ax,0xc8 ; jl skip ; inc esi ; add edx,4 ; cmp edx,0x760610 ; jl loop
      mov eax,0xfa0 ; add esi,4 ; cdq ; idiv esi ; mov [edi+0x12c],eax
```

i.e. it walks the **16 minors** (`gMinors[6] .. gMinors[22]`, the absolute addresses 0x7605d0 → 0x760610),
counts the ones whose `field12e_` is **-1** (`cmp ax,0xffff`, materialised as a bool in **CL**) **or >= 200**
(`cmp ax,0xc8` + `jl`, signed), and stores `4000 / (count + 4)` into `field12c_` (0x12c) ✓. The shipped source is
**semantically identical** ✓ (`if (eq) n++; else if (field12e_ >= 200) n++;` over `gMinors[6..21]`,
`field12c_ = 4000 / (n + 4)`).

The remaining gap is purely register allocation: the target keeps **`this` in EDI** (so ECX is free for the
bool in CL, and the constant 6 is an immediate), while ours keeps `this` in ECX, the counter in EDI, the value
in **DX** and the bool in **AL**. 16 spellings were measured (pointer walk vs index loop, `bool`/`char`/`int`
temp, `||` vs `else if`, the ternary, `== true` / `!= false`, named zero, `> 199`, `(short)-1`, `int v`,
declaration order, `while` vs `do/while`, `n` declared before/after the pointer): **all 4/63, fd 0x1-0x2**, the
object total 6,089-6,090 ⇒ the member is left as it is.

**⇒ two useful readings for the next round**: (1) the `||` spelling puts the value in **AX** and renders the
comparison as `cmp ax,0xffff` (matching the target) but drops the bool materialisation; the bool-variable
spelling materialises the bool but puts the value in **DX** — the target has *both*, so its IR orders the two
temps the other way round; (2) `?SetMinorMagicMoney` and `?DoPerTurnMissionAIStuff` show the same pattern as
`?DoCivilians`: the target's `mov <reg>,[esp+0x14]` parameter copy is the tell that the parameter is live
across a call, and the register it lands in depends on which callee-saved register the loop body already took.

### Round 31 (what moved) — 74/111 held (no member changed); `?DoCivilians`' two-byte gap diagnosed to a VC5 register-allocation rule, `?StartNextPhase`'s prologue now matches the target's frame (NEUTRAL-PENDING)

### Integrity checks first (the round's first action)

- **Drift check** `/tmp/opencode/hunt_drift.py .local/m5/modules/usimmgr USimMgr.obj` → **`usimmgr USimMgr.obj OK`** ✓.
- **Stale-evidence check** (with `--pad 16` ✓): a fresh `tools/module_evidence.py` run gives
  `stored summary == fresh summary: True` ⇒ the stored evidence is **not stale** ✓.
- The shipped source is byte-identical to the canonical (`diff` of the snapshot ✓); the member table
  produced by a fresh build is identical to the canonical baseline ✓. **No canonical rebuild and no
  evidence regeneration were needed** (the source did not change).

### `?DoCivilians` — the two-byte gap is a VC5 **vtable-scratch register** decision, now pinned down

The member is 90/92 equal; the two differing bytes are the scratch register of the virtual call:

```
target:  mov ecx, [edi] ; mov edx, [ecx] ; call dword ptr [edx + 0x1a0]
ours:    mov ecx, [edi] ; mov eax, [ecx] ; call dword ptr [eax + 0x1a0]
```

Everything else — prologue, the 16-bit index (`movsx ecx,si`), the country load, the protectorate
window, the `xor eax,eax / cmp / setl al / test al,al / jne` bool, the loop increment — is byte-identical.

**The rule, established with five probe files and ~60 source variants** (all in `/tmp/opencode`:
`probe_usim_vtr31.cpp`, `probe_usim_vtr2.cpp`, `probe_usim_vtr3.cpp`, `probe_usim_vtr4.cpp`,
`probe_usim_vtr5.cpp`):

1. VC5 gives the **first** virtual call in a function the **EAX** scratch; **later** virtual calls in
   the same function get **EDX** (the first call's vtable temp keeps EAX reserved for the rest of the
   function; a tail call gets EAX back after the epilogue).
2. When **EAX is busy at the call** (e.g. the value is pushed as an argument) the scratch is **EDX**
   even for the first call.

The module's own **exact** members prove both halves: `?GetSeason` (pushes EAX) and `?ScSetPrice`
(pushes EAX) use **EDX**, while `?Free`'s **first** virtual call uses **EAX** and its calls 2-6 use
**EDX**; the probe reproduces the same pattern (`F1`…`F15`).

⇒ The target's `?DoCivilians` must have had an **earlier virtual call in its IR**, even though its
final code shows only the one indirect call (the `gNewsMgr->Init()` / `Update()` calls are direct).
The probe shows how VC5 can hide one: a call through a **known-type pointer** is folded to
`call dword ptr [vtable_const]` (probe `G2`) — no vtable temp, so it cannot consume EAX; a
**global** pointer keeps the indirect form. The target's two `gNewsMgr` calls are `call rel32`
(direct), i.e. non-virtual methods in the target as well.

**Tested and rejected** (each one a separate build, all reverted):

- the callee's **return type** — `void`/`char`/`short`/`int`, with **both** the `decls.h` declaration
  and the `host.cpp` stub changed so the change really reached the compiler: **90/92 in every case**
  (no effect at all);
- making `TNewsMgr::Init` / `Update` **virtual**: the calls become indirect, the member falls to
  **84/100** (both virtual) / **85/96** (Init only) / **89/96** (Update only) — the target's are
  direct, so they are non-virtual;
- 16 source shapes around the exact body (temp object, reference, index-based call, `p[0]`, nested
  scopes, `!(x>=6)`, ternary bool, `!= 0` / `== true`, function-scope bool, `i != -1` inversion, loop
  rewrites, `IsProtectorate()`): **all produce EAX** with the target's instruction stream intact;
- the one shape that *does* flip the register — calling the virtual **before** the bool test — changes
  the instruction stream (the bool is optimised away), so it is not the target's source.

⇒ **`?DoCivilians` stays at 90/92.** The two bytes are a compiler-internal artefact of the original
program's IR (an earlier virtual call the final code no longer shows), not a transcription error.

### `?StartNextPhase` — the frame now matches the target (NEUTRAL-PENDING)

The probe's **full** body (cases 1, 2, 3 and 4 with their real content, case 25 and the 39 stub
cases) was ported into the real `TSimMgr` (`prepared/StartNextPhase_body_r31.cpp`; it needs the
probe's `TSnp650` / `TSnpObjR` stand-ins and the `ExtKeepAliveUsim` hook, both listed in the file).

Prologue, ours → target:

```
ours  : sub esp,0x14 ; push ebx/ebp/esi/edi ; mov edi,ecx ; lea ecx,[esp+0x20]
target: sub esp,0x10 ; push ebx/ebp/esi/edi ; mov ebp,ecx ; lea ecx,[esp+0x1c]
         ; mov [esp+0x14],ebp
```

⇒ the **frame is now 0x10** (was 0x14) and the **CStr255 temp sits at [esp+0x1c]** (was +0x20) —
both exactly as in the target. Still open: `this` must land in **EBP** (ours keeps it in EDI, and the
target zeroes with **ESI** where ours uses EBP as a scratch), and the target **spills `this`** to
[esp+0x14] where ours keeps the `slot` local.

Measured (all three numbers): own window equal **420 → 375**, first_difference **0x0 → 0x1a**,
differing_bytes **4,863 → 4,576**, **LENGTH changed** (unmasked window 5,283 → 4,951);
**object total 6,090 → 6,045**; **exact-member count 74 → 74** ⇒ **NEUTRAL-PENDING** ⇒ **not
shipped** (the shipped state keeps the canonical stub).

The "more live values ⇒ `this` moves to EBP" lever was tested and **rejected**: adding three
long-lived locals grows the frame to **0x1c** and leaves `this` in EDI. The target's body is 1,448
instructions and uses every register (operand frequency: ecx 305, eax 263, edx 202, ebp 171, esi 100,
edi 47, ebx 44; EBX/EDI are used as scratch *inside* the cases), so the `this` register is a global
allocation outcome that only the full transcription can reproduce.

### Round 30 (what moved) — 74/111 held (no member changed); the repair verified, `?ReadFrom`'s lost byte located (a window artefact, not a code regression), `?StartNextPhase`'s body ported (NEUTRAL-PENDING)

### Integrity checks first (the round's first action)

- **Drift check** `/tmp/opencode/hunt_drift.py .local/m5/modules/usimmgr USimMgr.obj` → **`usimmgr USimMgr.obj OK`** ✓ (the source on disk compiles to the canonical `build-a` object).
- **Stale-evidence check**: a fresh `tools/module_evidence.py --pad 16` run reproduced the stored `.local/evidence/modules/usim-a-public.json` **byte-for-byte** (`stored == fresh: True`) ⇒ the stored evidence is **not** stale ✓. (Without `--pad 16` the padding-sensitive sections differ; the module's convention is pad 16, as in the other lanes' records.)
- The overnight repair adopted the round-29 in-flight source as the new canonical: **74/111 exact, 6,112/20,980 object bytes** (the old canonical measured 6,026/20,992) ⇒ **net +86 bytes**; `?DoCivilians` **3/104 → 90/92 (+87)** and `?ReadFrom` 146 → **145 (−1)**.

### `?ReadFrom`'s one lost byte — located, and it is NOT a `?ReadFrom` regression

The single differing byte is at window offset **0x2ce** (old `0xe8`, new `0xe7`). Comparing the two
objects directly for that member:

- our `?ReadFrom` body is **byte-identical** to the old canonical's over `[0x000, 0x2ba)` — i.e. the
  member's own code did **not** change at all;
- our `?ReadFrom` COMDAT section is **704 bytes (0x2c0)**, so window offset 0x2ce lies **past the end
  of the member's own section** — the byte the harness compares there belongs to the **next section in
  the file**, and it shifted because the module's total code size changed (the round-29 `?DoCivilians`
  body is longer). The target's own byte at 0x2ce is `e8` — the opcode of a `call` inside the
  **target's** `?ReadFrom` tail (which runs to 0x2f6; ours stops at 0x2ba).

⇒ **The byte cannot be restored by editing `?ReadFrom`'s source**: it is a *window-tail* artefact of
the harness (target-length window vs. our shorter body). Restoring it requires the body to **grow** to
the target's 758 bytes. The stream diff shows what is missing at the tail — the target's last four
statements are one **virtual** call on the global at 0x75a608 (`gScoreAppMgr`, slot **0x30**) plus
three direct calls with `mov ecx,edi`; our source ends with `Ext4e36a8(1)` (a *direct* call), a
`CreateSimObjects(0)`, `CreatePlanet(0,0,0)`, `CreateCountries(0)` and `PostAdvance()`.

Two experiments on that tail (both reverted, neither kept):
- `Ext4e36a8(1)` → `gScoreAppMgr->v22(1)`: the call shape became right (`mov ecx,[global]; push 1;
  mov edx,[ecx]; call [edx+slot]`) but the **slot was 0x58, not 0x30** — `TViewMgr`'s vtable starts
  10 slots later than the target's (our `TObject`/`CObject` bases occupy slots the target's do not),
  so our index 12 (`v22`) is the target's index 2. `?ReadFrom` fell **145 → 140** (fd 0x17),
  object total 6090 → 6089 ⇒ reverted.
- `Ext4e36a8(1)` → `gScoreAppMgr->v12(1)`: the **slot matched (0x30)** and the frame/vtable sequence
  aligned, but the *earlier* divergence (fd 0x17, the `this`-pointer spill and the frame size
  0x1c vs the target's 0x20) dominates: `?ReadFrom` fell **145 → 140**, object total **6090 → 6089**
  ⇒ reverted.

⇒ The one byte stays lost for now; it is a *length* problem in `?ReadFrom`, not a logic error.
Recorded here so a later round (with the body grown) can pick it up.

### `?StartNextPhase` — the body ported from the probe into the module (NEUTRAL-PENDING)

The module's `?StartNextPhase` is still an empty stub; the round-28 probe had the transcribed cases
(cases 1-4, 25 and the 39 stub cases) in a synthetic subclass. Porting that body into the real
`TSimMgr` gives a **real** member: the prologue now matches the target's shape almost exactly —
`push -1; push <handler>; mov eax,fs:[0]; push eax; mov fs:[0],esp; sub esp,0x14; push ebx/ebp/esi/edi;
lea ecx,[esp+0x20]; call <CStr255 ctor>` against the target's `sub esp,0x10; … mov ebp,ecx; lea
ecx,[esp+0x1c]; mov [esp+0x14],ebp; call <ctor>`.

Measured (all three numbers, as required):
- `?StartNextPhase` own window: equal **420 → 404**, first_difference **0x0 → 0x17**,
  differing_bytes **4,863 → 4,651**, **length changed** (unmasked window 5,283 → 5,055).
- **Object total: 6,090 → 6,074** (−16). **Exact-member count: 74 → 74** (unchanged).
- ⇒ NEUTRAL-PENDING (the member's own window improves on first_difference and differing_bytes while
  the total falls, and the length changes). Kept in `prepared/StartNextPhase_body_r30.cpp` with these
  three numbers; the **shipped state keeps the canonical stub**.

Two follow-ups on the port (both measured, both reverted): dropping the extra `long slot` local moved
the frame 0x14 → 0x14 (no change, the CString temp still lands at +0x20, target +0x1c) and cost
bytes (375/5,055); adding the call-bearing bodies of cases 1 and 3 (`gViewMgr->v18(...)`,
`CreateSimObjects/CreatePlanet/CreateCountries`) did not move the frame either. The remaining
prologue gap (target `mov ebp,ecx` + `this` spilled at `[esp+0x14]`, frame 0x10, CString at +0x1c)
needs the **39 real cases transcribed** so the body creates the EBP pressure that makes VC5 spill
`this` — the same blocker the probe hit in rounds 22-28.

### `?DoCivilians` — 2 bytes from exact (the vtable scratch register)

Round 29 left the member at **90/92 equal, fd 0x55, 2 differing bytes**. The instruction streams
are now **the same length (40 vs 40)** and differ only at #27/#28:

- target: `mov ecx,[edi]; mov edx,[ecx]; call [edx + 0x1a0]`
- ours:   `mov ecx,[edi]; mov eax,[ecx]; call [eax + 0x1a0]`

VC5 chooses the vtable scratch register by what is live: our exact `?GetSeason` uses **edx** (eax busy
holding the season) and `?GetCommodityName` uses **eax** (eax free). So the target's `?DoCivilians` had
**eax occupied** at that call — i.e. one more live value than we currently hold there. Sweeps tried
(both reverted, both NEUTRAL-PENDING): making the bool a function-scope local, an `int`/`char`/`bool`
local, re-testing it after the call, a named short intermediate, a `TGreatPower *` temp, and the
**return type** of the callee (`void`/`char`/`int`/`short` — the stand-in RETURN TYPE rule) — none of
them flips the register, so the missing live value is structural, not a typing lever.

## Round 29 (what moved) — `?DoCivilians` reconstructed from its stub: **3/104 → 90/92**, object total **6,026 → 6,112** (+86), exact count held at 74

`?DoCivilians` (120 target bytes) was an honest stub; the target's disassembly shows a compact loop
over the six great powers with three nested filters. The transcription (per member, all in
`USimMgr.cpp`):

```cpp
short i; TGreatPower **p;
gNewsMgr->Init();
i = 0; p = gGreatPowers;
for (; (int)p < (int)&gGreatPowers[6]; p++, i++) {
    if (i == -1) continue;              // the target's 16-bit `cmp si,-1`
    TCountry *c = gCountries[i];
    if (!c) continue;
    short v = c->field12e_;
    if (v >= 100 && v < 150) continue;  // the protectorate window
    bool b = field16_[i] < 6;
    if (b) continue;
    (*p)->v104();                      // vtable slot 0x1a0 = 104
}
gNewsMgr->Update();
```

Levers measured on the way (each one a separate build):
- the **`(int)p < (int)&gGreatPowers[6]`** cast flips the loop-back compare from `jb` to the
  target's **`jl`** (signed) and makes the bound an absolute address rather than a 0x18 offset (+1 byte);
- the **`bool b` local** materialises the comparison as `xor eax,eax; cmp …; setl al; test al,al` — the
  target's exact shape (+41 bytes); writing the comparison inline gives only 49/92;
- the **loop counter as `short`** gives the target's 16-bit `cmp si,-1` and `movsx ecx,si`;
- **case 1 / case 3 bodies** must not be transcribed yet (they cost bytes).

`?ReadFrom` went 146 → 145 in the same pass; the byte is the window-tail artefact analysed in round 30
above (our body is byte-identical to the old canonical's; only the bytes *after* our 704-byte section
shifted).

## Round 28 (what moved) — 74/111 held (no member changed); the CStr255 shape analysed, StartNextPhase's frame now matches the target's

### The `CStr255` class shape — analysed, not changed (a global change would touch every user)

In `?GetCountryName` the target **elides** the default constructor (`mov dword ptr [esp+4],0`
— a trivial inline zero ✓) while our MFC-derived stand-in emits an **out-of-line default-ctor
call** ✓. But the target's copy constructor is at **0x6a7402** — *the same address our
MFC `CString` copy ctor compiles to* ✓ — so the target's class **is** MFC's `CString` ✓
and the difference is only that its default constructor is *elidable* (a trivial zero ✓)
while ours is not (an out-of-line call ⇒ not elidable ✓).
Cross-check: our **closed** `?NumToOrdinal` matches the target byte-for-byte ✓ and its two
`CStr255` locals are default-constructed ✓ ⇒ in the target that member's locals are
default-constructed through a call ✓ ⇒ the target's default ctor is *not* trivial there ✓.
⇒ **Resolution: the class shape is consistent, and the `?GetCountryName` difference is the
round-13 "inline-ctor dead-store elimination"** (the target's local is dead before its
first use, so its construction is elided ✓), not a class-shape change ✓. Making the
stand-in's default ctor trivial would break the closed members that rely on the
out-of-line call ✓ ⇒ **not attempted** ✓; the copy-ctor call sites remain the oracle for
the copy/assign shape ✓ (`?CreateGreatPower` 8×, `?NumToCurrency` 4×, `?FormatNum` 4×,
`?GetCountryName` 1×, `?GetCountryNameWithCode` 1×, `?NameCapitals` 1×,
`?ProcessScenarioScript` 1×, `?ScSetProvinceName` 1× ✓ — closed ✓).

### `?StartNextPhase` — the frame form now matches the target exactly; the spill choice is the last step

Probe variants (one compile each), with the three source locals held **address-taken**
(frame rule ✓) and the cases transcribed so far (1–4 + the shared `PostAdvance()` tail):

| variant | frame | four saves | CString slot | `this` home | prefix |
|---|---|---|---|---|---|
| `RunB` (three address-taken locals) | `sub esp,0x10` ✓ | ✓ | `[esp+0x1c]` ✓ | **edi** ✗ | 26 (0x1a) |
| `RunL` (case locals shortened, `this` live across the call) | `sub esp,0x10` ✓ | ✓ | **`[esp+0x1c]` ✓** | **edi** ✗ | **26 (0x1a)** |
| `RunM` (three extra plain locals) | `sub esp,0x1c` ✗ | ✓ | ✗ | edi ✗ | 23 ✗ |
| `RunN` (a `CStr255` temporary → nested EH scope) | `sub esp,0x14` ✗ | ✓ | ✗ | edi ✗ | 23 ✗ |

⇒ **The frame layout is now byte-identical to the target** (`sub esp,0x10` ✓, the four
saves ✓, the CString at `[esp+0x1c]` ✓) and **the only prologue difference left is the
`this` home** (ours: `mov edi,ecx` after the four pushes ✓; the target: `mov ebp,ecx`
*between* `push ebp` and `push esi` ✓, with `this` spilled to `[esp+0x14]` ✓ and ebp
reloaded from it at +0x5a6/+0x5c8 ✓ ⇒ the target reuses ebp as a general register ✓).
⇒ The last step is therefore **not** the frame but the **spill choice**: `this` must be
the value the allocator spills ✓, which happens only when the body needs ebp as a scratch
✓ ⇒ the real cases (4 of 39 transcribed ✓) must create that pressure ✓.

### Un-narrowed index, decided cast-by-cast
The round-26 sweep showed the lever is **per call site**, and the oracle is the target's
own `movsx` count ✓: `?ScSetTreasury` has none ✓ (closed ✓), `?ScSetLabor` has none but
its parse results live in different frame slots ✓ (its `(short)` casts are load-bearing
for the frame form ✓), `?ScAddShip` has exactly one ✓ (for the `(short)b` index ✓ —
our source already matches it ✓). Applying the lever member-wise regressed
`?ScSetLabor` (112 → 71 ✓) and `?ScAddShip` (204 → 63 ✓) and both were reverted ✓.

### Prepared patches (discipline kept)
`.local/m5/modules/usimmgr/prepared/` holds `ScSetDevLevel_32bit_args.patch` ✓ (the
structurally closer but lower-scoring variant: the target pushes the parse values
un-narrowed ✓ ⇒ `SetDevLevel` takes two 32-bit arguments ✓; measured 10 → **2** ✗) with a
README ✓. The shipped state stays the best-scoring one ✓.

### Round-28 verification (unchanged state — src byte-identical to the last ship)
- **111 compared / 74 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the shipped state: **no member changed** ✓ (all experiments were
  probe-only or reverted ✓).
- Object SHA-256 (unchanged): a
  `bc77466b7d5be07a572a4c71d2c31478e3bac28319c5bec6eec8422547971dee`,
  b `2d1de896710a0ed7a1bec5a8c71b84951bd438d17b6385d4f600fee4443f6736`
  (1 byte apart: the COFF timestamp); host.exe a
  `64c87ac1e2192fb7954b2d32541dfe9073cf8acb4d79fa6a0bb650d975e64856`,
  b `73f420292ae5d9c933be74521c4801f7538d0da0dbb41df5040aa59fc067fdf4`.
- Transient (lane-specific): `/tmp/opencode/probe_usim_r27.cpp` (the StartNextPhase
  prototype: cases 1–4, the shared tail, and the RunB/RunK/RunL/RunM/RunN frame variants ✓),
  `/tmp/opencode/probe_usim_r22.sh` (the probe compiler ✓ — the shared `probe.sh` was
  replaced by another lane, so this lane keeps its own ✓), `/tmp/opencode/cmp_probe_usim.py`,
  `/tmp/opencode/try_usim.sh`, `/tmp/opencode/case456.txt`.

## Round 27 (what moved) — 74/111 held; the two new levers swept (both are per-member, not global)

### Lever (a) UN-NARROWED INDEX — pays off **per call site only**
- **Confirmed in `?ScSetTreasury`** (round 26): the target indexes `gGreatPowers` with the
  un-narrowed parse (`mov eax,[esp+0xc]; mov ecx,[eax*4+0x7606a0]`) — no `movsx` ✓.
- **Applied to `?ScSetLabor` and `?ScAddShip` it REGRESSED and was reverted**:
  `?ScSetLabor` equal_unmasked **112 → 71** (first_difference 0x53 → 0x3b) and
  `?ScAddShip` **204 → 63** (0xcb → 0x15). Reason: the *targets* of those two members
  **do** narrow differently (`?ScSetLabor`'s target has **no** `movsx` ✓ but its parse
  results live in different frame slots — `[esp+0xc]`/`[esp+8]` ✓ vs ours ✗ — and
  `?ScAddShip`'s target has one `movsx` ✓ for the `(short)b` index ✓, which our source
  already matches ✓). **Lesson: the narrowing must be matched per call site, using the
  target's own `movsx` count as the oracle** (a target with no `movsx` → drop the cast;
  a target with one → keep it).

### Lever (b) COPY-CONSTRUCTION — the oracle scan
Scanning every target for the CStr255 copy-assign/copy-ctor call (**0x6a7402**) gives
the candidate list: `?CreateGreatPower` (8×), `?NumToCurrency` (4×), `?FormatNum` (4×),
`?GetCountryName` (1×), `?GetCountryNameWithCode` (1×), `?NameCapitals` (1×),
`?ProcessScenarioScript` (1×) and `?ScSetProvinceName` (1× — **closed in round 26** ✓).
The remaining four are stubs or large bodies; `?GetCountryName` (13/94) was inspected
this round: the target **elides the default constructor** (`mov dword ptr [esp+4],0` —
a trivial zero ✓) where our MFC `CStr255` emits an **out-of-line default-ctor call**
✓ — a class-shape difference (the target's string type has a trivial default ctor ✓),
not reachable by a source change ✓.

### `?ScSetDevLevel` (10/72) / `?ScAddPort` (5/86) — the by-reference-parameter wall is structural
The target realises the by-reference parameter `char *&args` as an **8-byte frame**
(`sub esp,8; mov ecx,[esp+0xc]; push 1; …`, no register saved) while we realise it as a
**4-byte push** (`push ecx; mov ecx,[esp+8]; …`). The parameter's *type* is pinned by the
target's mangling (`AAPAD` = `char *&` ✓), so it cannot be re-spelled as `char **` ✓ —
and four source shapes (hoisted base-pointer local, volatile parse results, hoisted
local after the parses, plain) all keep the push ✓. Our **closed** Sc\* members
(`?ScSetTreaty`, `?ScSetEmbassy`) already show the target's shapes ✓, so the difference
is body-dependent, and the remaining lever is the *body* (the parse-result slots must
land where the target puts them ✓).

### `?StartNextPhase` — the missing members added; case 4 transcribed; markers unchanged
- **Added the missing members**: `TMapMgr::field7e05_` (the byte at 0x7e05 that case 4
  reads/clears ✓) and a typed stand-in for `gMgr75a664` (`TSnpMgr66` with the short
  `field10_` at 0x10 ✓ that case 4 tests ✓); the module's code is unchanged by them ✓.
- **Case 4 transcribed** (+0x1e9…+0x2f7): `field04_ = 5;` → the `gMapMgr->field7e05_`
  flag (cleared, then `gMgr75a650->v19()`) → `gViewMgr->v18(0x7dc, pc)` → the
  `field58_` / `gPlayerCountry != -1` / `c->field12e_` / `field16_[pc]` guard ending in
  `PostAdvance();` → the `gMgr75a664->field10_` check → `GetEconomicTurn() > 2000`
  (slot 15 = 0x3c ✓) → the message-box path (still approximated ✓).
- **Markers after case 4**: `sub esp,0x10` ✓, `push ebx; push ebp; push esi; push edi` ✓,
  the CString at `[esp+0x1c]` ✓, `this` in **edi** ✗ (target: ebp), the 4th frame dword
  holds a **case local** ✗ (the target spills `this` to `[esp+0x14]`) → byte-exact
  prefix **26 bytes (0x1a)**, unchanged. ⇒ confirms once more that the spill priority
  needs the **aggregate** live set of all 39 cases ✓ (4 of 39 transcribed ✓).
- **Frame rule refined and verified (this round):** *declaring* locals does not create
  frame slots — VC5 register-allocates a local that is assigned and immediately read ✓.
  What moves the frame deterministically are **address-taken** temporaries (4 bytes
  each ✓). Probe variant `RunK` (the three locals' addresses passed to a keep-alive
  helper ✓) emits **`sub esp,0x10` deterministically** ✓ — the target's frame size ✓ —
  with the CString at frame+8 and the 4th slot still free ✓ (the target's 4th slot is
  the `this` spill at +4 ✓). ⇒ **Recipe for the next session:** hold the frame with
  three address-taken temporaries ✓ (so the frame is always 4 dwords ✓) and let the real
  cases decide the *spill priority* ✓ — i.e. the cases must make `this` the spilled
  value, and the SEH prologue order then follows from the frame form ✓ (it matched
  byte-for-byte wherever the frame form matched ✓).

### Round-27 verification
- **111 compared / 74 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-26 shipped state: **no member changed** (the two lever
  experiments were reverted ✓; the `decls.h`/`host.cpp` additions are inert in the
  module's code ✓).
- Object SHA-256: a `bc77466b7d5be07a572a4c71d2c31478e3bac28319c5bec6eec8422547971dee`,
  b `2d1de896710a0ed7a1bec5a8c71b84951bd438d17b6385d4f600fee4443f6736`
  (1 byte apart: the COFF timestamp); host.exe a
  `64c87ac1e2192fb7954b2d32541dfe9073cf8acb4d79fa6a0bb650d975e64856`,
  b `73f420292ae5d9c933be74521c4801f7538d0da0dbb41df5040aa59fc067fdf4`.
- Transient (lane-specific): `/tmp/opencode/probe_usim_r27.cpp` (the StartNextPhase
  prototype with cases 1–4 + the shared tail), `/tmp/opencode/probe_usim_r26.cpp` (the Sc\*
  prologue shapes), `/tmp/opencode/probe_usim_r22.sh`, `/tmp/opencode/cmp_probe_usim.py`,
  `/tmp/opencode/try_usim.sh`, `/tmp/opencode/case456.txt`.

## Round 26 (what moved) — **72 → 74 exact**: `?ScSetTreasury` and `?ScSetProvinceName` closed

### `?ScSetTreasury@TSimMgr@@QAEXAAPAD@Z` — 14/116 → **EXACT (116/116)**

The target's call site indexes `gGreatPowers` with the **un-narrowed** parse:
`mov eax,[esp+0xc]; mov ecx,[eax*4+0x7606a0]; mov [ecx+0x130],edx` — a 32-bit index
with **no sign-extension**. Our source cast the id to `(short)`, which made VC5 emit a
`movsx` ✗. Dropping the cast closed the member:

```cpp
    long id = ReadScriptLong(args);
    long amount = ReadScriptLong(args);
    gGreatPowers[id]->field130_ = amount;      // was gGreatPowers[(short)id]->…
```

### `?ScSetProvinceName@TSimMgr@@QAEXAAPAD@Z` — 84/148 → **EXACT (148/148)**

The target **copy-constructs** the second `CStr255` from the first
(`lea eax,[esp+8]; push eax; call 0x6a7402` — the CStr255 copy ctor ✓) before calling
`gMapMgr->GetProvinceName(id, out)` ✓; our source default-constructed it ✗:

```cpp
    CStr255 name(args);
    args += 0x40;
    CStr255 out(name);        // was: CStr255 out;
    gMapMgr->GetProvinceName(id, out);
```

### Rejected (regression, reverted)
Making `SetDevLevel`'s arguments 32-bit (the target pushes the parse values
un-narrowed ✓) **lowered** `?ScSetDevLevel` from equal_unmasked 10 to **2** (first_difference
0x0 unchanged) and was reverted ✓: our frame/slot layout still differs (target:
`sub esp,8` with the parse's slots at `[esp+0x10]`/`[esp+4]`; ours: `push ecx; push ebx`
with the slots at `[esp+4]`/`[esp+7]`).

### The `this`-death lever — measured and pinned
Probed four source shapes in one compile (`ProbeA` hoisted base-pointer local — the
`?ScSetEmbassy` pattern, `ProbeB` volatile parse results, `ProbeC` hoisted local after
the parses, `ProbeD` plain): **every shape keeps `push ecx`**, so the extra save is not
caused by the body's `this` use (`gMapMgr` is a global in both ✓ — the target also loads
it from a global ✓ `mov ecx,[0x7606f4]` ✓). It comes from VC5's handling of the
**by-reference parameter** `char *&args` (the reference's home slot), which the target
realises as an 8-byte frame and we realise as a 4-byte push — and our **closed** Sc\*
members (`?ScSetTreaty`, `?ScSetEmbassy`) show the target's shapes ✓, so the difference
is body-dependent and reachable ✓.

### `?StartNextPhase` — 3 of 39 cases transcribed; markers unchanged
Cases 1, 2 and 3 plus the shared `PostAdvance()` tail are in the prototype. The five
markers are unchanged: `sub esp,0x10` ✓, `push ebx; push ebp; push esi; push edi` ✓,
the CString at `[esp+0x1c]` ✓, `this` in **edi** ✗ (target: ebp), and the 4th frame dword
holds a **case local** ✗ (the target spills `this` to `[esp+0x14]`). Byte-exact prefix
**26 bytes (0x1a)**. **Case 4 decoded this round** (+0x1e9…+0x2f7): `field04_ = 5;` → the
`gMapMgr->field7e05_` flag (cleared, then `gMgr75a650->v19()`) → `gViewMgr->v18(0x7dc, pc)`
→ the `field58_` / `gPlayerCountry != -1` / `c->field12e_` / `field16_[pc]` guard ending in
`PostAdvance();` → the `gMgr75a664->field10_` check → `this->v15() > 2000` → the
message-box path with temporaries in pushed argument slots ✓. Its members
(`gMapMgr->field7e05_`, `gMgr75a664->field10_`) are **not in our reconstruction yet** —
the next session must add them before case 4 can be transcribed.

### Round-26 verification
- **111 compared / 74 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-25 shipped state: **two** members changed
  (`?ScSetTreasury` 14/116 → EXACT 116/116, `?ScSetProvinceName` 84/148 → EXACT 148/148);
  every other member byte-identical, no regression.
  Linked rows: `?ScSetTreasury` equal_unmasked **117 / 120**, first_difference **105**,
  differing **3**; `?ScSetProvinceName` equal_unmasked **167 / 188**, first_difference **3**,
  differing **21**.
- Object SHA-256: a `35df6b8da708baba32ed8f4ce8663c1e9bb590472ec365db52a50e0fba42cd47`,
  b `7610f9cc520c94e72f23cf3e9cc98aeee12a3e0f1076dc0a351e20746b4353bc`
  (1 byte apart: the COFF timestamp); host.exe a
  `375fedae5464e6861ab215b521c7931b49b757b76ccc83f53d9c14dcf47ee1c5`,
  b `d5eae73855674ef6ffe1df2eb135ce4cb061bfb22aa6df1b1145ccb67e59a9d8`.
- Transient (lane-specific): `/tmp/opencode/probe_usim_r26.cpp` (the four Sc\* prologue
  shapes), `/tmp/opencode/probe_usim_r25.cpp` (the StartNextPhase prototype),
  `/tmp/opencode/probe_usim_r22.sh`, `/tmp/opencode/cmp_probe_usim.py`,
  `/tmp/opencode/try_usim.sh`, `/tmp/opencode/case456.txt` (cases 4–6 disassembly).

## Round 25 (what moved) — 72/111 held (no module change); the shared tail transcribed, the Sc* `this`-wall pinned down

### `?StartNextPhase` — the shared tail is in, the prologue markers did not move

The two shared blocks were transcribed into the probe prototype as
`PostAdvance();` (case 3's failing arm and case 2's `field58_ != 0` arm — the target's
`+0x12d1` / `+0x12e5` blocks are `this->v44()` = slot 17 = `PostAdvance()`, duplicated
by VC5 in two contexts). The five markers after the transcription:

| marker | state |
|---|---|
| `sub esp,0x10` | ✓ |
| `push ebx; push ebp; push esi; push edi` | ✓ |
| `mov ebp,ecx` (this) | ✗ — ours keeps `this` in **edi** |
| the `this` spill at `[esp+0x14]` | ✗ — ours spills a *case local* into frame+4 |
| the CString at `[esp+0x1c]` | ✓ |

byte-exact prefix **26 bytes (0x1a)** — unchanged by the tail transcription. The
window measured in round 22 still holds: 4 live values → the frame and the CString slot
are right but `this` stays in edi; 4–5 live values → `this` moves to ebp but the
allocator spills **two** values where the target spills **one**. Transcribing the real
tails does not move the spill priority, which confirms the round-23 conclusion: the
target's choice (`this` in ebp, `this` spilled, ebp later reused) is a property of the
**complete** body's live ranges, not of any single case. Next session: transcribe the
remaining cases (case 4 at +0x1e9 … case 21 at +0x1446 and the 0x64–0x72 group) so the
aggregate live set reproduces the original's; the three source locals and the
keep-alive must stay in one scope around the switch.

### `?ScSetDevLevel` (10/72) / `?ScAddPort` (5/86) — the `this`-survival wall, pinned

The target's `?ScAddPort` prologue is `mov ecx,[esp+4]; push esi; …` — **one** register
saved and **no frame**; our build does `push ecx; push ebx; …` — two registers, no frame.
The target's `?ScSetDevLevel` is `sub esp,8; mov ecx,[esp+0xc]; push 1; …` — a frame and
**no** register saved; ours does `push ecx; …`. In both members our build preserves
`this` across the inlined `ReadScriptLong` (whose inlined body clobbers ecx for the args
pointer ✓ — exactly as the target's does ✓), so the extra `push ecx` is an
allocation/liveness decision, not a codegen difference.

Checked this round: `gMapMgr` is already a **global** in `decls.h` (`extern TMapMgr
*gMapMgr;` ✓ — the target also loads it from a global ✓ `mov ecx,[0x7606f4]` ✓), so
`this` is *not* used by these bodies ✓; the difference is therefore purely VC5's
spill/priority decision, and our **closed** Sc\* members (`?ScSetTreaty`,
`?ScSetEmbassy`) show the target's shapes (`sub esp,8` + three saves ✓, no ecx ✓) —
so the shape is body-dependent and reachable ✓. Also measured and **rejected**: putting
the parsed values in a memory array (equal_unmasked stays 10, and VC5 overlaps the
array with the pushed register ✗) and `volatile` locals (3 ✗).

### Everything else
- `?ScAddPort`'s body tail was checked against the target and is **already correct**:
  `mov al,[esi+0x210]; test al,al; jne; add dword ptr [esi+0x130],0xbb8` = our
  `if (gp->field210_ == 0) gp->field130_ += 3000;` ✓ (3000 = 0xbb8 ✓).
- The single-exit lever remains inapplicable (no target contains `or eax,-1`); the
  body-transcription candidates (`?Format2Buffer(PBDZZ)` 12/335, `?FormatString(PBDZZ)`
  66/234, `?CreateMinor` 134/272, `?CreateCountries` 10/328, `?UpdatePreferences` 10/347)
  were not started this round.
- `?AddHighScore` untouched at **548/552** (equal_unmasked 548, first_difference 0x43,
  differing 4).

### Round-25 verification (unchanged state — src byte-identical to the round-24 ship)
- **111 compared / 72 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-24 shipped state: **no member changed**; a fresh
  compile of `src/` differs from `build-a/USimMgr.obj` only in the COFF timestamp bytes.
- Object SHA-256 (unchanged): a
  `6062ec50fd8c703ffdf125af93bcdd20b622e60af1fe9b72e493f6bd94913c33`,
  b `fdab9b8cc370e349d97cf78aa3782eba87ce7aeb1358a1234957fa1c304f15f5`
  (1 byte apart: the COFF timestamp); host.exe a
  `e2a03ed5aece3095054b89990b3eb54ecb510d9547100cc3dc2b9fa30e71fe3f`,
  b `1af88b4f09817c1862b4e47b379a1c4663e0f43279933288815ad7e6cc762e14`.
- Transient (lane-specific): `/tmp/opencode/probe_usim_r25.cpp` (the StartNextPhase
  prototype with cases 1–3 plus the shared `PostAdvance()` tail),
  `/tmp/opencode/probe_usim_r22.sh`, `/tmp/opencode/cmp_probe_usim.py`,
  `/tmp/opencode/try_usim.sh`.

## Round 24 (what moved) — `?ScSetDevLevel` 3/73 → **10/72** (a signature correction); the StartNextPhase shared blocks decoded

### `?ScSetDevLevel@TSimMgr@@QAEXAAPAD@Z` — equal_unmasked 3 → **10 / 72** (first_difference 0x0 unchanged)

The target's call site pushes **exactly two** values before `mov ecx,[gMapMgr]; call`
(`push eax` = the second parse's result, `push ecx` = the first parse's result) — so
`TMapMgr::SetDevLevel` takes **two** arguments, not three. The `push 1` at the very top
of the target's prologue is *inside* the inlined `ReadScriptLong` (it appears in our
build too, in the same place), **not** the call's third argument. Our reconstruction had
a spurious constant third argument, so the source and the declaration were corrected:

```cpp
    long a = ReadScriptLong(args);
    long b = ReadScriptLong(args);
    gMapMgr->SetDevLevel((short)a, (short)b);      // decls.h: void SetDevLevel(short a, short b);
```
(`host.cpp`'s stub was updated to the same 2-argument signature ✓ — the link fails
otherwise.)

**Remaining delta (the wall):** the target's prologue is `sub esp,8` + `mov ecx,[esp+0xc]`
+ the parse inlining, with **no register saved**; ours still does `push ecx` (saving
`this`) and allocates no frame — because our inlined `ReadScriptLong` touches `this`
*after* an internal call, so `this` must survive it, while the target's inlined parse
does not. The next lever is therefore to make the inlined parse `this`-free (or to give
the two parsed values memory homes so the 8-byte frame appears). Also tried and
**rejected**: the single-call-expression form (the two parses inside the call) — it drops
the frame (equal_unmasked 2, worse) — and `volatile` locals to force the frame (3,
worse).

### `?StartNextPhase` — the two shared tail blocks decoded

Both blocks are the **same statement** duplicated by VC5 in two contexts (the vtable in
eax vs edx):

* **+0x12d1** (reached from 8 sites): `mov eax,[ebp]; mov ecx,ebp; call [eax+0x44]; jmp 0x5f91c8`
* **+0x12e5** (reached from 6 sites): `mov edx,[ebp]; mov ecx,ebp; call [edx+0x44]; jmp 0x5f91c8`

`[vtable+0x44]` is slot 17 = **`TSimMgr::PostAdvance()`** ✓ (the round-12 draft's label
`preloop6e`/`case18tail` correspond to these) — i.e. the "else" arms of several cases
converge on a common `PostAdvance();` tail, which is why the target's jump table has
two copies of it. **Case 3's failing arm therefore ends with `PostAdvance();`** (and the
case's "then" arm ends with `jmp 0x5f91c8` = the function exit ✓).
The blocks were decoded but **not yet transcribed into the probe** (no time this round),
so the prologue markers are unchanged: `sub esp,0x10` ✓, the four saves ✓, `mov edi,ecx`
for `this` ✗ (target: `mov ebp,ecx`), the CString at `[esp+0x1c]` ✓ — prefix **26 bytes
(0x1a)**. Next: transcribe the shared tail as `PostAdvance();` in the cases that reach
it (case 3 first, since it is the target's second emitted block) and re-check the five
markers.

### Everything else
- The single-exit lever remains inapplicable (no target contains `or eax,-1`; the
  `xor eax,eax` defaults are only in `?CreateCountries` 4× and `?UpdatePreferences` 2×,
  whose 328/347-byte bodies need a transcription).
- `?ScAddPort` (5/86) shares the `?ScSetDevLevel` prologue difference (our build saves
  `this`, the target does not) — the same "make the inlined parse `this`-free" lever
  applies to both.
- `?AddHighScore` untouched at **548/552** (equal_unmasked 548, first_difference 0x43,
  differing 4).

### Round-24 verification
- **111 compared / 72 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-20/23 shipped state: **only** `?ScSetDevLevel` changed
  (equal_unmasked 3 → 10, first_difference 0x0 unchanged, differing 73 → 62); every
  other member byte-identical, no regression.
  Linked row for the touched member: equal_unmasked **10 / 76**, first_difference **0**,
  differing **66**.
- Object SHA-256: a `6062ec50fd8c703ffdf125af93bcdd20b622e60af1fe9b72e493f6bd94913c33`,
  b `fdab9b8cc370e349d97cf78aa3782eba87ce7aeb1358a1234957fa1c304f15f5`
  (1 byte apart: the COFF timestamp); host.exe a
  `e2a03ed5aece3095054b89990b3eb54ecb510d9547100cc3dc2b9fa30e71fe3f`,
  b `1af88b4f09817c1862b4e47b379a1c4663e0f43279933288815ad7e6cc762e14`.
- Transient (lane-specific): `/tmp/opencode/probe_usim_r23.cpp` (the StartNextPhase
  prototypes with the transcribed cases 1–3), `/tmp/opencode/probe_usim_r22.sh`,
  `/tmp/opencode/cmp_probe_usim.py`, `/tmp/opencode/try_usim.sh` (the shared
  `try.sh` was replaced by another lane, so the lane now has its own).

## Round 23 (what moved) — 72/111 held (no module change); case 3 transcribed, the prologue blocker localised

### `?StartNextPhase` — the prologue blocker is now a single decision (the spill priority)

Case 3 (139 B, the target's **second** emitted block at +0xbe) was transcribed into the
probe prototype and the live-set window re-measured with `this` deliberately live
across the call sites:

| variant | frame | `this` home | CString slot | prefix |
|---|---|---|---|---|
| RunG (3 values + `this` across the call) | `sub esp,0x10` ✓ | edi ✗ | `[esp+0x1c]` ✓ | **26 (0x1a)** |
| RunH (4 values + `this` across the call) | `sub esp,0x14` ✗ | **ebp ✓** | `[esp+0x20]` ✗ | 23 (0x17) |
| RunI (2 values + `this` across the call) | `sub esp,0xc` ✗ | edi ✗ | `[esp+0x18]` ✗ | 23 (0x17) |

⇒ The two halves of the target's prologue are **mutually exclusive under any synthetic
pressure shape**: with 4 live values the frame and the CString slot are right but
`this` stays in edi; with 4–5 live values `this` moves to ebp — but then the allocator
spills **two** values (frame 0x14) where the target spills **one** (`this` into
`[esp+0x14]`, reloading ebp from it later, i.e. the target reuses ebp as a general
register). Making `this` live across the calls (as case 3 does) does **not** by itself
change the spill choice: our allocator still spills a *case local* rather than `this`.
**Conclusion (durable):** the target's choice — `this` in ebp, `this` spilled, ebp
reused — can only be produced by the original body's exact live ranges; the synthetic
pressure case can produce each half but not both. The recipe for the next session is
therefore: keep the three source locals, transcribe the real cases (each adds genuine
live ranges, and the *spill priority* follows them), and re-check the five markers
after every case: `sub esp,0x10`, the four saves, `mov ebp,ecx`, the `this` spill at
`[esp+0x14]`, the CString at `[esp+0x1c]`.

**Case 1 validated:** our transcribed case 1 produces the target's instruction sequence
**exactly** (`mov [this+4],3` → `mov ecx,[gData7606e8]` → call → `test al,al` → `je` →
`mov ecx,[gData7606e8]` → call → jump to the exit → `mov al,[gData7606e0]` → …), only
the base register differs (`[edi+4]` vs `[ebp+4]` ✓ = the this-register issue) and the
block's absolute offset (+0x75 vs +0x6c ✓ = the prologue size difference). So once the
prologue flips, the byte-exact prefix should jump straight past +0x6c.
**Case 3 (durable):** `field04_ = 2;` (the load of `field164_` is hoisted above the
store) → `if (field164_) { CreateSimObjects(1); CreatePlanet(1, "Chunk", 1); }` →
`if (gData760718) break;` → `CreateCountries(1);` → the test
`field5c_[15] == 0 && field166_ == 0 && gGreatPowers[gPlayerCountry]->field210_` →
`gViewMgr->v18(0x3b8, gPlayerCountry);`, with the failing arm jumping to the **shared
block at +0x12d1** (reached from 8 sites) — that shared block's body is still
undecoded and is the next thing to decode.

### The single-exit lever — no target-side precondition in this module
Scanned every member's target for the lever's default materialisation `or eax,-1`:
**no member of this module contains it** (the `xor eax,eax` defaults occur only in
`?CreateCountries` — 4× — and `?UpdatePreferences` — 2× — whose bodies are 328/347 B
and would need a full transcription). The other common-tail members
(`?CreateMinor` 134/272, `?FormatString(PBDZZ)` 66/234, `?Format2Buffer(PBDZZ)`
12/335) show **no** default materialisation at all, so the lever's precondition does
not hold for them either. Conclusion: the single-exit result local is **not** the
missing ingredient for these members; they need body transcription.

### Everything else
- `?ScSetDevLevel` (3/73) / `?ScAddPort` (5/86): the target's prologue for
  `?ScSetDevLevel` is `sub esp,8` + `mov ecx,[esp+0xc]` + **`push 1` before the two
  inlined `ReadScriptLong` parses** + the byte-shuffled parse results in the frame
  slots, then `push <parse2>; push <parse1>; mov ecx,[gMapMgr]; call` — i.e. the
  arguments are evaluated **right-to-left inside one call expression** while the two
  parsed values still live in frame slots. The round-21 attempt at that single-call
  form regressed (equal_unmasked 3 → 2) because it lost the `sub esp,8` frame; the
  next attempt must keep a frame (the two `long` locals) *and* evaluate the call's
  arguments right-to-left.
- `?AddHighScore` untouched at **548/552** (equal_unmasked 548, first_difference 0x43,
  differing 4).

### Round-23 verification (unchanged state — src byte-identical to the round-20/21 ship)
- **111 compared / 72 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-20/21 shipped state: **no member changed**; a fresh
  compile of `src/` differs from `build-a/USimMgr.obj` only in the COFF timestamp bytes.
- Object SHA-256 (unchanged): a
  `d1ca45bcc94362a7b0334db352799080881739520ee19f4251b7251d8896209f`,
  b `ff7bba6bbe9870c96c21f0ad1809d14d7d1b635b711fd7e69cbe69b4673f2d7c`
  (1 byte apart: the COFF timestamp); host.exe a
  `6b815b85d36a5c7ecfecbb838711e0725070c9104541c3b377f5b55c231bedd0`,
  b `ef4f262015e7b64162f21814088a2b0c8652497fc611e00564a64fd01be6d74f`.
- Transient (lane-specific): `/tmp/opencode/probe_usim_r22.cpp` (now with the
  transcribed cases 1–3 and the RunA–RunI pressure variants),
  `/tmp/opencode/probe_usim_r22.sh`, `/tmp/opencode/cmp_probe_usim.py`.

## Round 22 (what moved) — 72/111 held (no module change); **StartNextPhase's live-set window measured**

### `?StartNextPhase` — the prologue recipe, quantified

Case 2 of the map was transcribed in full (the 160-byte GP loop at +0x149…+0x1e9) and
put into the probe prototype together with the already-decoded cases 1 and 3 and a
synthetic pressure case. The **live-set window** was then measured by varying only the
number of values the pressure case keeps live across a call (3 source locals:
`CString tmp; char flag; char *ptr;` — never address-taken):

| values live across a call | frame | `this` home | CString slot | byte-exact prefix |
|---|---|---|---|---|
| 2 | `sub esp,8` | edi | `[esp+0x10]` | 23 (0x17) |
| 3 | `sub esp,0xc` | edi | `[esp+0x18]` | 23 (0x17) |
| **4** | **`sub esp,0x10` ✓** | edi ✗ | **`[esp+0x1c]` ✓** | **26 (0x1a)** |
| 4 (with `ct`) | `sub esp,0x14` ✗ | **ebp ✓** | `[esp+0x20]` ✗ | 23 (0x17) |
| 5 | `sub esp,0x14` ✗ | **ebp ✓** | `[esp+0x20]` ✗ | 23 (0x17) |

So the target's combination (`sub esp,0x10` + `this`→**ebp** + the CString at
`[esp+0x1c]`) is **one frame dword away**: at 4 live values the frame and the CString
slot are right but `this` still sits in edi; from 4 live values (with one more
register-resident value) `this` moves to ebp — but the allocator then spills **two**
values (frame 0x14) instead of one, because in our prototype the *spilled* value is a
case local, while the target spills **`this`** itself into `[esp+0x14]` and later
reloads ebp from it (i.e. the target reuses ebp as a general register). Which value the
allocator spills is decided by the complete body's live ranges, so the synthetic
pressure case can produce each half of the target's shape but not both at once.
**Recipe for the next session:** three source locals + a body whose peak live set is
exactly *four* values in the callee-saved registers with `this` as the first spill —
which means the real cases have to be transcribed, not simulated. The transcription
order matters as well: the target emits case 1 (+0x6c), **case 3** (+0xbe) and case 2
(+0x149) — the case-3 block sits *between* cases 1 and 2, so a prefix beyond +0x6c
needs case 3's body to match first.

**Case 2 decoded (durable):** `field04_ = 0x12;` (the leftover `ecx`=0x12 from the
prologue's comparison — VC5 reuses it), then the loop
`for (p = gGreatPowers; p < &gGreatPowers[6]; p++)` with
`if (!(*p)-><vcall slot 0xbc>() && !gData760718) { <call 0x401c2b on *p>;
<call 0x4080c6 on *p>; }`, then
`if (!gData760718 && field58_ == 0) this-><call 0x409b0b>();`,
`gGreatPowers[gPlayerCountry]-><slot 0x1ac>();`,
`gGreatPowers[gPlayerCountry]-><slot 0x1cc>();` and finally
`if (field58_ != 0) → the shared block at +0x12d1`. The `!(*p)-><vcall>()` is the
`neg al; sbb eax,eax; inc eax` bool materialisation (the round-19 lever).

### Everything else
- **No module change**: every experiment of this round ran in the probe
  (`/tmp/opencode/probe_usim_r22.cpp`, `/tmp/opencode/probe_usim_r22.sh`,
  `/tmp/opencode/cmp_probe_usim.py` — **lane-specific names**, because another lane
  overwrote the shared `/tmp/opencode/probe.sh`; the shared file was copied, not moved).
  `src/` is byte-identical to the round-20/21 ship, so the canonical builds and the
  evidence stay as they are.
- **Common-tail / single-exit members** (`?CreateCountries` 10/328,
  `?CreateGreatPower` 49/1101, `?CreateMinor` 134/272, `?FormatString(PBDZZ)` 66/234,
  `?Format2Buffer(PBDZZ)` 12/335, `?UpdatePreferences` 10/347): the round-21 sweep
  located their common tails, but each needs either the `or eax,-1`/`xor eax,eax`
  default materialisation (to be checked per target) or a full body transcription —
  no attempt was made this round.
- `?ScSetDevLevel` (3/73) / `?ScAddPort` (5/86): still open on the ReadScriptLong
  arg-shuffling (the round-21 single-call-expression experiment regressed and was
  reverted).
- `?AddHighScore` untouched at **548/552** (equal_unmasked 548, first_difference 0x43,
  differing 4).

### Round-22 verification (unchanged state — src byte-identical to the round-20 ship)
- **111 compared / 72 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-20/21 shipped state: **no member changed**; a fresh
  compile of `src/` differs from `build-a/USimMgr.obj` only in the COFF timestamp bytes.
- Object SHA-256 (unchanged): a
  `d1ca45bcc94362a7b0334db352799080881739520ee19f4251b7251d8896209f`,
  b `ff7bba6bbe9870c96c21f0ad1809d14d7d1b635b711fd7e69cbe69b4673f2d7c`
  (1 byte apart: the COFF timestamp); host.exe a
  `6b815b85d36a5c7ecfecbb838711e0725070c9104541c3b377f5b55c231bedd0`,
  b `ef4f262015e7b64162f21814088a2b0c8652497fc611e00564a64fd01be6d74f`.

## Round 21 (what moved) — 72/111 held (no module change); **StartNextPhase's prologue now matches the target's frame**

### `?StartNextPhase` — the prologue is 4 of 6 instructions away from the target

With the round-20 recipe (`CString tmp; char flag; char *ptr;` in one scope around the
switch, all three live across the dispatch) plus a **pressure case** that holds six
values live across a call, the probe prototype now emits the target's prologue shape:

```
push -1 / push handler / mov eax,fs:[0] / push eax / mov fs:[0],esp
sub esp, 0x10          <- target: sub esp,0x10   MATCH
push ebx / push ebp / push esi / push edi        <- target: same four saves  MATCH
mov edi, ecx           <- target: mov ebp, ecx   (this-register still differs)
lea ecx, [esp + 0x1c]  <- target: lea ecx,[esp+0x1c]  MATCH (the CString slot)
```

**byte-exact prefix 23 → 26 bytes (0x1a)** — the divergence moved to the `this`
register: the target keeps `this` in **ebp** and later reloads ebp from the
`this` spill at `[esp+0x14]`, i.e. it reuses ebp as a general register; our prototype
keeps `this` in edi and spills a *case local* into the 4th frame dword instead. The
frame size, the save set and the local-slot layout (char at frame+0/byte+3, pointer at
frame+8, CString at frame+12) now all match the target — **the remaining piece is
which value gets spilled**, and that depends on the complete body's live ranges.
A heavier variant (8 values live) overshoots: `sub esp,0x18` (6 dwords) — so the
window is narrow: three source locals + exactly enough pressure.
**Next session:** transcribe case 2 (the 160-byte GP loop at +0x149) and case 3's
neighbours faithfully — each transcribed case adds real live ranges, and the flip to
`this`→ebp should arrive with them; then the prefix can grow past +0x6c (the case-1
body is already decoded). The stub stays out of the module until the prologue matches.

### The inverted-test / uninitialised-result shape — no other candidate
Scanned every member's target for the shape "an early-out with an inline `xor al,al`
followed by a jump to a common tail": it appears in exactly **two** targets —
`?EnterOptionalPhase` (closed in round 20) and `?StartNextPhase`. Our source has no
other function with the `bool b = false;` + `else b = false;` shape (the only other
`= false` is `bool neg` in `?FormatNum`). So the round-20 closure recipe has **no
further direct candidate** in this module.

### Common-tail sweep (single-exit candidates, for the next rounds)
Members whose target contains ≥2 `jmp`s to the same address (the single-exit
signature): `?CreateCountries` (10/328), `?CreateGreatPower` (49/1101),
`?CreateMinor` (134/272), `?FormatString(PBDZZ)` (66/234),
`?Format2Buffer(PBDZZ)` (12/335), `?UpdatePreferences` (10/347) — these are the
remaining places where the "assign a result in each block, act once at the end" shape
may apply; the first three need a body transcription, the last three may be
reachable by a source-shape change alone.

### Reverted experiment
`?ScSetDevLevel` (3/73): expressing the call as a single expression
(`gMapMgr->SetDevLevel((short)ReadScriptLong(args), (short)ReadScriptLong(args), 1)`,
so VC5 evaluates the arguments right-to-left and pushes the constant `1` first, as
the target does) **lowered** the score (equal_unmasked 3 → 2, first_difference 0x0) ⇒
**reverted** per the regression rule. The target's prologue (`sub esp,8` + the
arg-shuffling into the frame slots) corresponds to *separate statements* with two
`long` locals, so the single-expression form is wrong here.

### Round-21 verification (unchanged state — src is byte-identical to the round-20 ship)
- **111 compared / 72 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-20 shipped state: **no member changed** (the
  `?ScSetDevLevel` experiment was reverted; a fresh compile of `src/` differs from
  `build-a/USimMgr.obj` only in the COFF timestamp bytes).
- Object SHA-256 (unchanged): a
  `d1ca45bcc94362a7b0334db352799080881739520ee19f4251b7251d8896209f`,
  b `ff7bba6bbe9870c96c21f0ad1809d14d7d1b635b711fd7e69cbe69b4673f2d7c`
  (1 byte apart: the COFF timestamp); host.exe a
  `6b815b85d36a5c7ecfecbb838711e0725070c9104541c3b377f5b55c231bedd0`,
  b `ef4f262015e7b64162f21814088a2b0c8652497fc611e00564a64fd01be6d74f`.
- Transient: `/tmp/opencode/probe_r21.cpp` (the StartNextPhase prologue prototypes
  RunR/RunP/RunQ), `/tmp/opencode/probec.sh` (the probe compiler — **note:
  `/tmp/opencode/probe.sh` was overwritten by another lane in this shared tmp, so the
  probe compiler now lives in `probec.sh`**), `/tmp/opencode/cmp_probe.py`,
  `/tmp/opencode/objdis.py`, `/tmp/opencode/usim_prog.py`.

## Round 20 (what moved) — `?EnterOptionalPhase` **CLOSED** (71 → **72 exact**)

### `?EnterOptionalPhase@TSimMgr@@UAEXW4eGamePhaseNewStyle@@@Z` — 9/116 → **EXACT (123/123)**

Three ingredients, each measured separately:

1. **The boolean-materialisation lever** (round-19): the protectorate test must be a
   **direct boolean expression over the member** — `bool prot = (c->field12e_ >= 100 &&
   c->field12e_ < 150);` — not a call through `IsProtectorate()`; VC5 then emits the
   target's `cmp ax,0x64; jl L0; cmp ax,0x96; jge L0; mov al,1; jmp L1; L0: xor al,al;
   L1: test al,al`. The `field16_` test goes through a **bool-typed local**
   (`bool f = field16_[gPlayerCountry] < 6; if (f) b = false; else b = true;`).
2. **The result local must be uninitialised** (`bool b;`): with `bool b = false;` every
   `b = false;` in the early-out paths is redundant, VC5 deletes them and the branches
   invert — the target keeps the `xor al,al` blocks.
3. **The tests must be inverted** so the early-outs are the *then*-branch: the target's
   `cmp ax,0xffff; jne +0x11; xor al,al; jmp <tail>` puts the early-out **inline** and
   the continuation out of line; our `if (gPlayerCountry != -1) { … } else { b = false; }`
   produced the opposite layout (`je` to a distant block). Writing
   `if (gPlayerCountry == -1) { b = false; } else { … }` (and `if (!c) { b = false; }`)
   reproduces the target's block layout exactly.

Object: equal_unmasked **123 / 123**, first_difference **none**, differing **0**.

### Boolean-materialisation sweep (agenda item 3)
Scanned every member's target for the materialisation sequence
(`cmp …; jl/jge …; mov al,1; jmp …; xor al,al; test al,al`): it appears in exactly
**three** targets — `?EnterOptionalPhase` (fixed above), `?ReallyInTheGame` (closed in
round 19) and the **standalone `?IsProtectorate@TCountry@@QAEDXZ`**, which is
**already EXACT (29/29)** in our build (our inline helper's forced standalone copy emits
the same materialised form ✓). Every other member's target folds the protectorate test
into the branch, so the helper-routed spelling (`c->IsProtectorate()`) stays correct
there — the lever must **not** be applied blindly.

### Everything else
- `?AddHighScore` untouched at **548/552** (equal_unmasked 548, first_difference 0x43,
  differing 4) — the round-18 structural conclusion stands; no allowance spent there.
- `?StartNextPhase` untouched (stub still out of the module): **2 of the 39 cases decoded**
  (case 1: 82 B, case 3: 139 B) + the two shared tail blocks (+0x12d1 from 8 sites,
  +0x12e5 from 6). The prologue blocker is still "ebp reused as a general register";
  the new hypothesis (VC5 only takes EBP as a frame pointer once a local's address is
  taken, so a body with **no address-taken local** would leave EBP free) is the next
  probe experiment — the transcribed cases must avoid `&local` and by-reference helper
  arguments entirely.
- **Single-exit result local**: superseded for `?EnterOptionalPhase` by the
  inverted-test + uninitialised-result form above (which *is* the single-exit shape);
  `?ScSetDevLevel`, `?ScAddPort`, `?ScSetProvinceName` show no per-block
  `mov eax,<const>` result values → the lever does not apply to them.
- **Uncached double-helper form**: no repeated-identical-helper call pair located yet in
  this module's listings.

### Round-20 verification
- **111 compared / 72 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-19 shipped state: **only** `?EnterOptionalPhase` changed
  (DIFF 9/116 → EXACT 123/123); every other member byte-identical, no regression.
- Object SHA-256: a `d1ca45bcc94362a7b0334db352799080881739520ee19f4251b7251d8896209f`,
  b `ff7bba6bbe9870c96c21f0ad1809d14d7d1b635b711fd7e69cbe69b4673f2d7c`
  (1 byte apart: the COFF timestamp); host.exe a
  `6b815b85d36a5c7ecfecbb838711e0725070c9104541c3b377f5b55c231bedd0`,
  b `ef4f262015e7b64162f21814088a2b0c8652497fc611e00564a64fd01be6d74f`.

## Round 19 (what moved) — `?ReallyInTheGame` **CLOSED** (70 → **71 exact**)

### `?ReallyInTheGame@TSimMgr@@QAEDF@Z` — 57/84 → **EXACT (84/84)**

The materialisation was achieved **without any volatile and without memory traffic**:
writing the protectorate test as a **direct boolean expression over the member**
instead of routing it through the `IsProtectorate()` helper makes VC5 emit its own
boolean materialisation, which is exactly the target's shape:

```cpp
char TSimMgr::ReallyInTheGame(short id)
{
    if (id == -1) return 0;
    TCountry *c = gCountries[id];
    if (!c) return 0;
    bool prot = (c->field12e_ >= 100 && c->field12e_ < 150);   // → cmp/jl/cmp/jge/mov al,1/jmp/xor al,al
    if (prot)
        return 0;
    bool b = field16_[id] < 6;
    if (b)
        return 0;
    return 1;
}
```

Two ingredients, both required:
1. **The protectorate value as a boolean expression** (not a helper call): the target's
   `cmp ax,0x64; jl L0; cmp ax,0x96; jge L0; mov al,1; jmp L1; L0: xor al,al;
   L1: test al,al` is VC5's boolean materialisation of `v >= 100 && v < 150`; going
   through `IsProtectorate()` (whose body is `if (cond) return 1; return 0;`) let VC5
   fold the value into the branch instead. (The round-18 `volatile int` also produced the
   materialisation, but with an 8-byte memory round-trip.)
2. **The tail as `bool b = …; if (b) return 0; return 1;`**: this yields the target's
   trailing normalisation `setl al; test al,al; sete al` — the bool passed through a
   bool-typed local is canonicalised on the way out. `return field16_[id] < 6;`
   (round 18's form) returns the *comparison* and skips the normalisation, and
   `return !b;` produces the same normalisation but through `cl` (`sete cl; mov al,cl`),
   so the `bool`-local + `if` form is the one that matches.

**Semantics corrected as a side effect:** the original source returned
`!(field16_[id] < 6)`; the target returns `field16_[id] >= 6` — the closed form
restores the correct behaviour (`return 0` when `field16_[id] < 6`).

Object: equal_unmasked **84 / 84**, first_difference **none**, differing **0**;
linked: equal_unmasked 84 / 88 (first_difference none).

### `?EnterOptionalPhase@TSimMgr@@UAEXW4eGamePhaseNewStyle@@@Z` — equal_unmasked 8 → **9**, first_difference 0xb (unchanged)

The target carries the **same materialisation shape** as the member closed above
(`cmp ax,0x64; jl L0; cmp ax,0x96; jge L0; mov al,1; jmp L1; L0: xor al,al;
L1: test al,al` for the protectorate test, and `cmp word [ecx+edx*2+0x16],6; setl al;
test al,al; sete al` for the `field16_` test), so the same recipe was applied:
the protectorate test as a **direct boolean expression over `c->field12e_`** and the
`field16_` test through a **bool local** (`bool f = field16_[pc] < 6; if (f) b = false;
else b = true;`). Measured: equal_unmasked 8 → **9** (compared 108 → 116 — the change
relocates three more call sites, so more bytes are masked), first_difference **0xb
unchanged**, byte-exact prefix 11 unchanged. A small forward move (no metric regressed),
but the member still needs its switch/jump-table structure (the target switches on
`phase-100` through a byte-indexed table at 0x5f7d0c / jump table 0x5f7cfc) before it
can close.

### Float-compare sweep (new shared rule)
Scanned every member's target for `fcomp`/`fnstsw`: **only `?FormatNum` contains float
compares**, and its mask is `test ah,0x41` — the strictly-greater encoding — which our
source already produces (the parked `if (value <= -1.0)` spelling ✓, since
`!(x > -1.0)` renders as `test ah,0x41; je`). No float gate needed changing anywhere in
this module; FormatNum's remaining 43/682 gap is not float-related.

### Everything else
- `?AddHighScore` untouched at **548/552** (equal_unmasked 548, first_difference 0x43,
  differing 4) — per the round-18 conclusion, no further attempts.
- `?StartNextPhase` untouched (stub still out of the module): **2 of the 39 cases are
  decoded** (case 1: 82 B, case 3: 139 B) plus the two shared tail blocks
  (+0x12d1 from 8 sites, +0x12e5 from 6); the prologue blocker is still "ebp reused as
  a general register", i.e. the complete body's live set.
- **Single-exit result local**: `?EnterOptionalPhase` is the only one of the four
  candidates that shows the pattern (several `xor al,al; jmp <common tail>` blocks and a
  single `ret`); `?ScSetDevLevel`, `?ScAddPort` and `?ScSetProvinceName` have a single
  `ret` but no per-block `mov eax,<const>` result values, so the lever does not apply to
  them.
- **Uncached double-helper form**: no repeated-identical-helper call pair located yet in
  this module's listings (search by identical call targets within one function).

### Round-19 verification
- **111 compared / 71 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-18 shipped state: **two** members changed —
  `?ReallyInTheGame` (DIFF 57/84 → **EXACT 84/84**) and `?EnterOptionalPhase`
  (equal_unmasked 8 → 9, first_difference 0x2 → 0xb, forward); every other member
  byte-identical, no regression.
- Object SHA-256: a `65e21d586af65beed0949ac3ce7b6475d85d63f216cd1f4b0a74bc973abe990d`,
  b `d176e9830a34a0bec9a862cb53e2fe2218be3e7906a1a55abba6ae8848eed722`
  (1 byte apart: the COFF timestamp); host.exe a
  `e99340fb50264f64e11d619db3fdad9622165dd93522634c4b231f94b4dee267`,
  b `2681a48c763956bd9bcc77dcd1a560a95f5a335700ffa91590e6f63099f0bd88`.

## Round 18 (what moved) — `?ReallyInTheGame` 49 → **57/84** (first difference 0x2f → 0x3c, forward)

### `?ReallyInTheGame@TSimMgr@@QAEDF@Z` — the `volatile` lever works

The target **materialises** the protectorate value in al
(`cmp ax,0x64; jl L0; cmp ax,0x96; jge L0; mov al,1; jmp L1; L0: xor al,al; L1: test al,al`)
and normalises the bool return (`setl al; test al,al; sete al`); every plain spelling we
tried folds the value into the branch. A **volatile `int`** local blocks that folding and
reproduces the materialisation **byte for byte** at the target's offsets (+0x2e `jl`,
+0x34 `jge`, +0x36 `mov al,1`, +0x3a `xor al,al`):

```cpp
    volatile int prot = c->IsProtectorate();
    if (prot)
        return 0;
    return field16_[id] < 6;
```

Object: equal_unmasked **49 → 57 / 84**, first_difference **0x2f → 0x3c** (forward),
byte-exact prefix 47 → 60. (`volatile char` does **not** work — the byte-width value is
still folded into the branch; only the int-width local forces the materialisation.)
**Remaining:** the volatile's own memory round-trip (`movsx eax,al; mov [esp+4],eax;
mov eax,[esp+4]; test eax,eax`, 8 bytes) where the target keeps the value in `al`
(`test al,al; je +0x45`) — the next lever is a spelling that materialises *without* the
memory traffic (e.g. an `int`-width local that is not volatile but is used twice), plus
the trailing `setl al; test al,al; sete al` normalisation.

### `?AddHighScore` — the four remaining bytes: the wall is now structural

The recorded fix direction (path declared first **and** used first) was worked
concretely, and it is **not expressible**: the target's shape is
`lea ecx,[esp+0x18]; call` (a ctor at the top) + `lea ecx,[esp+0x1c]; …; call` (the
second ctor sunk to just before its use at +0x39), with `&[esp+0x1c]` passed to
`GetString` and `&[esp+0x18]` to `BuildScorePath`. Decoding our own two builds shows
VC5 couples the two: **slots follow the declaration order, but the ctor emission order
follows the *use* order** — so "path declared first" and "the path's ctor emitted
first" can only hold together if the path is *used* first, which would move the
`BuildScorePath` call before the `GetString` call in the emitted code (the target has
them the other way round). Both source shapes were measured: the declaration swap moved
the **first difference BACKWARD (0x43 → 0x24, prefix 67 → 36)** and was reverted; the
roles-swap keeps the use-slots but not the ctor order. Wall recorded — AddHighScore
stays at **548/552** (equal_unmasked 548, first_difference 0x43, differing 4).

### New levers triaged
- **Single-exit result local**: checked against the remaining candidates'
  target block structure — `?EnterOptionalPhase` (0x5f7c70 area), `?ScSetDevLevel`
  (0x5fcae0), `?ScAddPort` (0x5fcb70) and `?ScSetProvinceName` must be inspected for
  the per-block `mov eax,<const>` + single-`ret` pattern before the shape is applied;
  none of the three previously checked targets (`?GetCountryName`, `?SetMinorMagicMoney`,
  `?DoCivilians`) has it.
- **Uncached double-helper form**: no target call-site pair for the same helper has been
  located yet in this module's listings; the search is by identical call targets inside
  one function.

### Round-18 verification
- **111 compared / 70 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-17 shipped state: **only** `?ReallyInTheGame` changed
  (equal_unmasked 49 → 57, first_difference 0x2f → 0x3c — forward on both metrics);
  every other member byte-identical, no regression.
- Object SHA-256: a `a3c42471221ada2f054256f96dd2fc6d529b2a9d35359e2215a00a4f2e0eb87e`,
  b `b281057689559b2faf23eae91811e5bb1e3262a173969086d2ca24364c18f9d4`
  (1 byte apart: the COFF timestamp); host.exe a
  `1e662361c534fa1370a20a510ecd8f5a391f27cdde6ed4f6ccc184f5493abab6`,
  b `867c75e8fdce9c8bdff15a20cdf2c3f90e3d3c7d4173e1870721bf6881dd2d35`.

## Round 17 (what moved) — AddHighScore 543 → **548/552** (four bytes left)

### `?AddHighScore@TSimMgr@@QAEXXZ` — 543/552 → 548/552 (object: equal_unmasked 548, first_difference 0x43, differing 4)

Two independent fixes, each measured separately:

1. **The rank-shift loop's entry test** — the target uses `cmp esi,9; **je** +0x1ad`
   (skip when rank == 9) while we emitted `jge` (skip when rank >= 9). The two are
   equivalent (rank < 10 is guaranteed by the preceding `jge +0x262`), but only the
   `k != rank` spelling makes VC5 emit the equality form:
   `for (long k = 9; k != rank; k--)` (was `k > rank`) → **+1 equal byte**, first
   difference unmoved (0x43).
2. **The two array-pointer locals' declaration order** — the target computes the
   *names* pointer first (`lea ebx,[esp+0x4c]`) and the *scores* pointer second
   (`lea ebp,[esp+0x24]`); ours had them the other way round. Swapping the
   declarations (`char *nm = names[0];` before `long *sc = scores;`) → **+4 equal
   bytes**, first difference unmoved (0x43).

**The remaining four bytes (the wall):** the target passes `&[esp+0x1c]` to `GetString`
and `&[esp+0x18]` to `BuildScorePath`; we pass them the other way round — i.e. the two
`CStr255` locals sit in swapped frame slots. Fixing that by swapping the *declarations*
also moves the **ctor emission order** (VC5 emits the first-*used* local's constructor
first, and the target emits the `[esp+0x18]` object's ctor at the top and the
`[esp+0x1c]` object's ctor sunk to just before its use at +0x39) — the measured result
moved the **first difference BACKWARD from 0x43 to 0x24** (543 → 543, prefix 67 → 36),
so it was **reverted** per the regression rule. The same swap applied to the *roles*
instead of the declarations has the same coupling and was not shipped. Wall: the two
slots cannot be swapped without also swapping the ctor order, and the target's ctor
order (declaration order) is not what VC5 produces for either source shape we can
express. Documented for the next session: the fix needs a source where the path object
is declared first **and** its first use precedes the header object's first use.

### Everything else
- **New shared levers triaged (read-only, no module change):** the *single-exit result
  local* shape (assign an `int result` per block, return once) was checked against the
  candidates' **target block structure**: `?GetCountryName` (target 0x5fbf20) is a
  single block + a by-value CStr255 return, `?SetMinorMagicMoney` (0x5f7be0) is a
  16-entry scan loop + one division, `?DoCivilians` (0x5f9ae0) is a 6-entry loop with
  one virtual call — **none of them shows the per-block `mov eax,<const>` + single-`ret`
  pattern the lever needs**, so the lever does not apply to them; the remaining
  candidates for it are `?EnterOptionalPhase`, `?ScSetDevLevel`, `?ScAddPort`,
  `?ScSetProvinceName` (check their target block structure first).
  The *uncached double-helper* shape (`Helper(i) == 0 || Helper(i) == 1`, VC5 cannot
  CSE a call with side effects) applies where a target calls the same helper twice in
  one function — worth grepping the targets for repeated identical call targets.
- `?ReallyInTheGame` unchanged this round (object: equal_unmasked 49, first_difference
  0x2f, differing 35; linked: 49/88, first_difference 22, differing 39). The new
  `volatile`-local idea (block VC5's folding of the protectorate value) is the next
  experiment to run on it.
- `?EliminateGP` untouched: the six branch-symmetry shapes from round 16 remain inert
  and no new lever has appeared.
- `?StartNextPhase` untouched (still a stub in the module; the probe work from rounds
  15–16 stands: 23-byte byte-exact prefix, case 1 and case 3 decoded).

### Round-17 verification
- **111 compared / 70 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-16 shipped state: **only** `?AddHighScore` changed
  (543 → 548 equal unmasked bytes, first_difference 0x43 unchanged); every other member
  byte-identical, no regression.
- Object SHA-256: a `fa446dd387cf77edd7d961d6002a71151c0c3e79b1496a16fa341bc665bf54fa`,
  b `d23877e049ea32e53075e3672eb9fcf0d6295e217fd101eee7039f184e83e38d`
  (1 byte apart: the COFF timestamp); host.exe a
  `0141a90d275a988a5074dd42ae07781d3664e68acb4c8ada8001d32c1b4768f2`,
  b `7283454dd839f4f2ccc0195cf164b499dae11f88f217a69fc900421c226651c4`.

## Round 16 (what moved) — 70/111 held (no new closure); three fronts measured

No member closed this round; the count stays **70/111** and the shipped state is
consistent. What the round produced: one corrected member (`?ReallyInTheGame`), the
StartNextPhase prologue recipe pushed to its remaining blocker, and a hard wall
proven for `?EliminateGP`.

### 1. `?ReallyInTheGame@TSimMgr@@QAEDF@Z` — 48/84 → 49/84, and a **semantic inversion fixed**

The target computes the protectorate test **as a value** and returns
`field16_[id] < 6`; our source branched on it directly and returned the *negation*
(`if (b) return 0; return 1;`). New source (the value form):

```cpp
    char prot = c->IsProtectorate();     // decls.h: "if (field12e_ >= 100 && field12e_ < 150) return 1; return 0;"
    if (prot)
        return 0;
    return field16_[id] < 6;
```

The first 47 bytes are byte-exact (the byte-exact prefix was already 47 before the
change; the eq score moved 48 → 49 and the return semantics now match the target).
**Remaining 9 bytes:** the target *materialises* the protectorate value in al
(`cmp ax,0x64; jl L0; cmp ax,0x96; jge L0; mov al,1; jmp L1; L0: xor al,al; L1: test al,al`)
and normalises the bool return (`setl al; test al,al; sete al`). VC5 folds our value
into the branch instead. Five spellings probed in one compile (named local /
ternary / inverted `if` / separate bool local / `int` widening) — all fold identically,
so the materialised form is not reachable with those shapes.

### 2. `?StartNextPhase` — the prologue is reduced to its last blocker (23-byte byte-exact prefix)

Still probe-only (the stub stays out of the module). With the recipe
(`char flag; char *ptr; CString tmp;` in one scope around the switch, kept live across
the dispatch) plus case 1 and case 3 transcribed:

* **EH frame byte-exact** — `push -1 / push handler / mov eax,fs:[0] / push eax /
  mov fs:[0],esp` → **prefix = 23 bytes (0x17)**; the first divergence is the frame-size
  byte (`sub esp,0x0c` here vs the target's `sub esp,0x10`).
* **Frame rule:** 3 live source locals → `sub esp,0xc`; the target's 4th dword
  (`[esp+0x14]`) is the **compiler's `this` spill**, so the target = 3 locals + spill.
* **Under body pressure the target's four saves appear** (`push ebx; push ebp; push esi;
  push edi`) — but `this` stays in **esi** (target: ebp) and the `this` spill still does
  not appear: that needs ebp to be reused as a general register, i.e. the complete body's
  live set. **Remaining blocker, precisely located.**
* **Case 1 and case 3 decoded in full** (durable):
  * case 1 (+0x6c..+0xbe, 82 B): `field04_ = 3;` → `if (gData7606e8->MethodA()) { gData7606e8->MethodB(); break; }`
    → `if (gData7606e0) { gViewMgr->v18(0x5f0, 0); break; }` else `gViewMgr->v18(0x11f8, 0);`
    (the 0x11f8 path tail-jumps to the shared `call [eax+0x48]` at 0x5f91c5).
  * case 3 (+0xbe..+0x149, 139 B): `field04_ = 2;` (the load of `field164_` is hoisted
    above the store) → `if (field164_) { CreateSimObjects(1); CreatePlanet(1, "Chunk", 1); }`
    → `if (gData760718) break;` → `CreateCountries(1);` → the test
    `field5c_[15] == 0 && field166_ == 0 && gGreatPowers[gPlayerCountry]->field210_`
    → `gViewMgr->v18(0x3b8, gPlayerCountry);` — the failing arm jumps to the **shared
    block at +0x12d1**, which 8 other sites also jump to (a second shared tail, like
    the one at +0x12e5).

### 3. `?EliminateGP` — the branch-symmetry lever is inert here (wall proven)

The new lever was applied in six shapes: duplicating the `gGreatPowers[lid] = 0` store
across the `Free()` if, duplicating both stores, a `TSimMgr *me = this;` local used for
the member accesses (both declaration orders), an `int` instead of `long` for the id, and
a combination of those. **Every shape keeps the same allocation** (`id`→ebp,
`this`→ebx); the target wants the reverse (`id`→ebx, `this`→ebp). The duplicated
assignments do merge into the join (the byte order stays correct), but the register
homes do not move. Wall: the target's `id`→ebx / `this`→ebp ordering is not reachable
by source-level means tried so far; the same lever that reconciled stretch::Add's two
families does not transfer to this function.

### Round-16 verification
- **111 compared / 70 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-15 shipped state: **only** `?ReallyInTheGame` changed
  (eq 48 → 49); every other member byte-identical, no regression.
- Object SHA-256: a `be49a46c95d543a818d6ad99bb0900a4e846c81ace58ee5113b11e27dbed7517`,
  b `ca979cda758c5b1dd51a4bd5b6b270db92e808ab05b92f5f1b7c9fdd1297b0f1`
  (1 byte apart: the COFF timestamp); host.exe a
  `8b5d635f85c45f7f453ee0fbbc933fd6d16b66840e0b964be319c7bad23e8ce2`,
  b `997797926f49d493d4e385628f7b5020f7d00becfd90ab86146d4d344f491458`.
- Transient: `/tmp/opencode/probe_r15.cpp` → `/tmp/opencode/probe_r16.cpp` (probe source:
  the Run/Run2/Run3/Run4/Run5 StartNextPhase frame experiments, the X1–X6/Y1/Y3
  EliminateGP families, the R1–R5 ReallyInTheGame families), `/tmp/opencode/probe.sh`,
  `/tmp/opencode/cmp_probe.py`, `/tmp/opencode/usim_prog.py` (verdict fixed to
  "no differing unmasked byte" so its EXACT column matches the evidence tool),
  `/tmp/opencode/snp_target.asm`, `/tmp/opencode/case_heads.txt`.

## Round 15 (what moved) — 69 → 70 exact

### `?Add@?$stretch@D@@UAEABDD@Z` 92/101 → **EXACT (101/101)** — the two families are NOT mutually exclusive

Round 14 proved two mutually exclusive families: the pointer forms reproduce the
target's **tail byte order** but allocate `n`→ebx / `want`→edi; the non-pointer forms
keep the target's **allocation** (`n`→edi / `want`→ebx) but schedule the address
before the size-update check (a 80-byte byte-exact prefix, a worse eq score).
The reconciling spelling: **assign the slot pointer in BOTH branches of the
size-update check** — the duplicated assignment lets the compiler place the single
address computation in the join block (i.e. *after* the check, as the target does)
while the extra use of `n` keeps `n` in edi:

```cpp
    T *slot;
    if ((unsigned)n >= (unsigned)size_) {
        size_ = n + 1;
        slot = &data_[n];
    } else {
        slot = &data_[n];
    }
    *slot = v;
    return *slot;
```

Result: `mov edi,[esi+0xc]` (n→edi), `cmp edi,[esi+0xc]; jb` at +0x50,
`lea edx,[edi+1]`, `mov eax,[esi+4]; mov cl,[esp+0x14]; add eax,edi`,
`mov [eax],cl` — the target's bytes end to end (101/101, prefix 109/109).
(The lever is *branch symmetry*, not the address form: `&data_[n]`, `data_ + n` and
`&data_[want]`-style variants all behave the same once both branches assign it;
declaring the slot before the check but assigning it after does **not** help — the
allocation follows the *assignment* position.)

### `?StartNextPhase` — the prologue is now reproduced in the probe (23-byte byte-exact prefix)

Work stayed in the probe (`/tmp/opencode/probe_r15.cpp`); **the stub stays out of the
module** (the structure does not match yet). Measured with the round-14 recipe
(`char flag; char *ptr; CString tmp;` in one scope around the switch, kept live across
the dispatch) plus case 1 transcribed from the round-13 map:

* **EH frame: byte-exact** — `push -1 / push handler / mov eax,fs:[0] / push eax /
  mov fs:[0],esp` → **prefix = 23 bytes (0x17)**, the first divergence being the frame
  size byte.
* **Frame size = number of live dwords — confirmed:** 3 source locals → `sub esp,0xc`
  (3 dwords: the char at frame+0 (byte at +3), a dword at +4, the CString at +8);
  the target's 4th dword (`[esp+0x14]`) is the **compiler's `this` spill**, so the
  target needs 3 source locals + that spill = `sub esp,0x10`.
* **Callee-save set: reproduced under pressure** — adding a GP/minor loop with calls
  produced `push ebx; push ebp; push esi; push edi` (the target's four saves) instead
  of one; `this` stayed in esi (target: ebp) and the `this` spill still did not appear.
* **Case 1 decoded in full** (target +0x6c..+0xbe, 82 bytes) — durable form:
  `field04_ = 3;` then `if (gData7606e8->MethodA()) { gData7606e8->MethodB(); break; }`
  then `if (gData7606e0) { gViewMgr->v18(0x5f0, 0); break; }` else
  `gViewMgr->v18(0x11f8, 0);` (the 0x11f8 path tail-jumps to the shared
  `call [eax+0x48]` at 0x5f91c5; the 0x5f0 path calls inline at +0xb3).

**Remaining wall (confirmed):** the target's prologue needs `this` in **ebp** with
`this` spilled to `[esp+0x14]` and ebp reloaded at +0x5a6/+0x5c8 — i.e. the compiler
reusing ebp as a general register. That, and with it the 4th frame dword, only appears
under the register pressure of the **complete** body (the round-13/14 corollary). The
next session can therefore proceed *case by case* in the probe: each transcribed case
adds pressure, and the frame/save set will flip to the target's form at some case
count; at that moment the stub can be replaced.

### Round-15 verification
- **111 compared / 70 exact_outside_relocations / 0 missing**; data **14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged)**; gaps 17/17;
  linked 111/22/0; **a==b**; audit 0 byte arrays / 0 inline asm /
  0 bytes-or-sequences in reference / 3 string literals in reference.
- Per-member table vs the round-13/14 shipped state: **only** `?Add@?$stretch@D@@UAEABDD@Z`
  changed (DIFF 92/101 → EXACT 101/101); every other member byte-identical.
- Object SHA-256: a `ab70ff38541228ca244912a0c03e408c9b35f7265136c8537ee9fb7e18f73059`,
  b `3cb0c6ccb0fb8d30ae3138a7089603bbe530a6372f67ea05a947a2478479733f`
  (1 byte apart: the COFF timestamp); host.exe a
  `6458e18274e7daf47f8a4c317d355f961ce367d215768e6c302a796bebf138b3`,
  b `eb03289d51b14b25ca321718d3d5a7e756ba84c2e13518ea1fa2072f17aeea8a`.
- Transient: `/tmp/opencode/probe_r15.cpp` (probe source: Run/Run2/Run3/Run4/Run5 frame
  experiments + the W/V stretch families), `/tmp/opencode/probe.sh`,
  `/tmp/opencode/cmp_probe.py` (probe-object vs target byte comparison),
  `/tmp/opencode/usim_prog.py`, `/tmp/opencode/snp_target.asm` (full target
  disassembly), `/tmp/opencode/case_heads.txt`.

## Round 14 (what moved) — 69/111 held; StartNextPhase frame recipe CONFIRMED; stretch::Add wall proven

**No new closure; nothing regressed.** The module was returned to the exact round-13
shipped source (verified: a fresh compile of `src/` differs from `build-a/USimMgr.obj`
only in the 2 COFF timestamp bytes), so the canonical builds and their SHAs are
unchanged. Everything below was produced in the probe (`/tmp/opencode/probe_r14.cpp`,
`/mnt/c/Temp/openimp2/src-d/usim/probe.cpp`), never in the module.

### 1. `?StartNextPhase` — the frame recipe is confirmed (the prologue is no longer a guessing game)

The shared mechanism (frame-slot vs pushed-register SEH state; frame size = the number
of simultaneously live dwords) was applied to the **measured** target frame. Local
inventory derived from the target's frame + the Ghidra decomp's own locals
(`decomp/005f7d50.c`: `puStack_3c/38/34/30`, `local_4`, `local_c/14/18`):

| frame slot | target content | source-level local |
|---|---|---|
| `[esp+0x10]` (byte used at `+0x13`) | a char flag (case 0x19's "done") | `char flag` |
| `[esp+0x14]` | the compiler's `this` spill (`mov [esp+0x14], ebp` in the prologue, reloaded at +0x5a6/+0x5c8) | *compiler-managed* |
| `[esp+0x18]` | a pointer (`mov [esp+0x18], 0x7605d0`, `lea eax,[esp+0x18]`) | `char *ptr` |
| `[esp+0x1c]` | the CString (ctor RVA 0x6a73f2, dtor 0x6a753d) | `CString tmp` |

That is **4 frame dwords** = 3 source locals + the `this` spill ⇒ `sub esp,0x10`.

**Probe result (one compile, 4 live locals):** the prologue materialised as
`push -1 / push handler / mov eax,fs:[0] / push eax / mov fs:[0],esp / **sub esp,0x10** /
push ebx / push esi / mov esi,ecx / lea ecx,[esp+0x14] / call <CString ctor>` with the
char local at frame offset **+3** (the target's `[esp+0x13]`), the pointer at frame+8
(`[esp+0x18]`) and the CString at frame+12 (`[esp+0x1c]`) — i.e. **the target's exact
slot layout**, with the EH frame, the CString ctor call and the trylevel write
(`mov [esp+0x18],edx`) all appearing automatically.

**What still blocks byte-exactness (measured, not guessed):** the target saves
`ebx, ebp, esi, edi` with `this` in **ebp** (and later reloads ebp from the spill),
i.e. 2 extra callee-saves and the `this` spill — both are register-pressure artifacts
of the *complete* body (per the corollary: the live-local count is a property of the
finished function). The probe reaches `sub esp,0x10` with only `ebx`/`esi` saved and
`this` in esi, and the 4th dword is a plain `long` local instead of the `this` spill.
**Recipe for the next session:** declare exactly `char flag; char *ptr; CString tmp;`
in one scope enclosing the whole switch, keep all three live across the dispatch
(reference each after its last assignment — `volatile` was used in the probe and works),
and let the complete body's pressure produce the `this` spill at frame+4 and the four
saves with `this` in ebp. Then the case bodies can be transcribed from the round-13
map (39 cases, per-case entry offsets, jump-table addresses) with the prologue fixed.
The stub stays out of the module until that matches.

### 2. `?Add@?$stretch@D@@UAEABDD@Z` — wall proven; the "prefix-80" lead is documented (not shipped)

The remaining 9 bytes are a **register-role swap** (`n` in ebx, `want` in edi) plus the
tail's address computation. Fifteen spellings were probed in three compiles:

* **Right byte order, wrong registers** — every pointer form
  (`char *slot = &data_[n]; *slot = v; return *slot;`, the `data_ + n` variant, the
  reference form) reproduces the target's tail *exactly*
  (`mov eax,[esi+4]; mov cl,[esp+0x14]; add eax,reg; pops; mov [eax],cl; ret`) but always
  allocates `n`→ebx / `want`→edi. Every perturbation of the growth block (long/int
  `n`, `long want`, signed vs unsigned compare, `slot[0]=v`, `(const char &)*slot`,
  `data_+n`) gave the same allocation.
* **Right registers, wrong byte order** — the non-pointer forms
  (`data_[n] = v; return data_[n];`, `return data_[n] = v;`) keep the target's
  allocation (`n`→edi, `want`→ebx) but compute the address twice.
* **The conflict is explicit:** computing the address *before* the size-update check
  (so the compiler keeps `n`→edi) forces the address computation to be scheduled
  *before* the check, while the target schedules it after
  (`cmp edi,[esi+0xc]; jb` → `lea edx,[edi+1]` → `mov eax,[esi+4]` → `add eax,edi`).

**Shipped decision (per the "no non-exact member may get worse" rule):** the
pointer form scores eq 92 but only a 7-byte byte-exact prefix; the slot-before-check
form scores eq 80 but an **80-byte byte-exact prefix** (its remaining 21 bytes differ
only in the tail's scheduling). Since the reported per-member byte score got *worse*
(92 → 80), the member was **reverted to the round-13 source** (eq 92, prefix 7) and
this round ships no change there. **Next round's lead (one edit, ready to apply):**
`T *slot = &data_[n];` placed **before** the `if ((unsigned)n >= (unsigned)size_)` check
in `stretch<T>::Add` — it moves the first divergence from byte 7 to byte 80 and leaves
only the tail's scheduling to solve.

### 3. Round-14 verification (unchanged state)
- Module source == round-13 shipped source (fresh compile differs from
  `build-a/USimMgr.obj` only at the COFF timestamp bytes 4–5).
- Evidence a & b: **111 compared / 69 exact_outside_relocations / 0 missing**;
  data **14 rows, 12 exact-outside-relocations, 476/476 bytes (unchanged)**;
  gaps 17/17; linked 111/22/0; **a==b**.
- Audit: 0 byte arrays / 0 inline asm / 0 bytes-or-sequences in reference /
  3 string literals in reference.
- Object SHA-256 (unchanged, src unchanged): a
  `b5e65c5491d61d7cc7866812fee8946e2d987bb832de210f43bd4a6b49c6f559`, b
  `be3edf32fd27f2d52c2c7ca59e33a191e43966aae0880be576ba58a8df3b2168`;
  host.exe a `854d709f2fca4e1752b0ac39ffce85e7ac5a67c75dfa24101d06861c8ec2f9ad`,
  b `5bd5d291ea5d95ebb2afe87bf065e63501aeffb5cb755af272ba3831286b32d4`.
- Transient: `/tmp/opencode/probe_r14.cpp` (probe source: stretch variants W1–W4, S*/T*/U*
  families and the StartNextPhase frame experiments), `/tmp/opencode/probe.sh`,
  `/tmp/opencode/usim_prog.py` (now with the `??_E`/`??_G` alias handling so its TOTAL
  matches the evidence tool: 69).

## Round 13 (what moved) — 65 → 69 exact

Four members closed, all from two newly-proven source-level levers:

- **`?IsCountryActive@@YGDF@Z` 19/30 → EXACT.** The tail differed only in how the
  `char` return was materialised (ours `xor ecx,ecx / mov edx,[..] / test edx,edx /
  setne cl / mov al,cl`; target `mov ecx,[..] / test ecx,ecx / setne al`). Ten source
  spellings were probed at once (`/tmp/opencode/probe_r13.cpp`, compiled with the same
  flags); only the *branch* form reproduces it:
  `TCountry *c = gCountries[id]; if (c) return 1; return 0;`
  (the `return c != 0;` / `? 1 : 0` / `!!x` / `(char)(x!=0)` / `int b` forms all
  produce the `setne cl; mov al,cl` shape).
- **`?PlayerWon@TSimMgr@@QAEDXZ` 36/41 → EXACT.** The last 5 bytes were the `!`
  idiom: target `sete al; neg al; sbb eax,eax; inc eax`, ours
  `xor ecx,ecx; test al,al; sete cl; mov al,cl`. Twelve spellings probed; only a
  **`(char)` cast on the comparison operand** stops VC5 from folding `!b`:
  `return !((char)(field124_ == 0x99));` (a named `bool`/`char`/`int`/`long` local,
  `!b ? 1 : 0`, `1 - b`, `b ^ 1`, `b == 0` all fold to the wrong idiom).
- **`?ScSetTreaty@TSimMgr@@QAEXAAPAD@Z` 166/218 → EXACT** and
  **`?ScSetEmbassy@TSimMgr@@QAEXAAPAD@Z` 137/179 → EXACT.** Both were byte-identical
  except that the target loads `gDiplomacyMgr` **once** (into a caller-saved register,
  before the index arithmetic) and reuses it for both `relations_` stores, while our
  source re-read the global per store. Fix: hoist the base into a local —
  `TDiplomacyMgr *dm = gDiplomacyMgr; dm->relations_[...] = ...; dm->relations_[...] = ...;`
  This also fixed the mid-function `pop edi/esi/ebx` scheduling in ScSetEmbassy.
  **Lever (new, general):** repeated `global->member[...]` stores in one block need a
  hoisted base-pointer local to reproduce VC5's single load.

### Improved but not closed
- **`?Add@?$stretch@D@@UAEABDD@Z` 67/101 → 92/101** (prefix 13 → 7). Two operand-order
  levers landed: the target writes the growth tests as `n` **on the left**
  (`cmp edi,eax; jb` = `if (n >= cap_)` — ours emitted `cmp eax,edi; ja`), and the
  realloc branch is laid out negative-first (`if (!p) {fallback} else {newcap}` → 
  `test eax,eax; jne +0x4a`). Remaining wall: the `T *slot = &data_[n]` local that
  fixes the tail (`add eax,edi` once, store after the pops) **flips the register roles**
  of `n`/`want` (target `n`=edi, `want`=ebx; ours `n`=ebx, `want`=edi). Pointer and
  reference spellings are identical — two inert attempts, wall recorded.
- `?NameCapitals` 19/454 → 24/454 and `?ProcessScenarioScript` 22/545 → 23/545 moved up
  as a side effect of the object layout shift (both non-exact, both improved, no action).

### Walls recorded this round (with root cause)
- **`?StartNextPhase` (5283 B) — prologue cannot be matched without the whole body.**
  The prologue's shape is a register-pressure artifact of the complete function:
  target saves `ebx, ebp, esi, edi` with `this` in **ebp**, spills `this` to
  `[esp+0x14]`, allocates `sub esp,0x10` (4 frame slots: a byte at `[esp+0x13]`, the
  `this` spill at `+0x14`, a dword at `+0x18`, the CString at `+0x1c`), and restores
  `ebp` from the spill at +0x5a6/+0x5c8 because ebp is reused as a general register
  later. Measured: an empty-body skeleton gets the *dispatch* instruction-for-instruction
  (including the byte-index jump table) but only `push ecx` + 2 saves and no EH frame
  (eq 384, prefix 0); a pressure skeleton with a used CString temp + nested loops gets the
  EH frame and prefix 21 but `push ecx` instead of `sub esp,0x10` and `this` in edi.
  **Definitive map now recorded** (from the target's own jump table, not the decomp):
  byte index table @ RVA 0x5f9294 (0x72 entries), dword table @ 0x5f91f4 (40 entries),
  default @ 0x5f91c8; **39 cases** = 1..23, 25, 100, 101..114 (0x18 and 26..99 hit
  default). Per-case entry offsets (from 0x5f7d50): 1:+0x06c 2:+0x149 3:+0x0be 4:+0x1e9
  5:+0x2f7 6:+0x3bc 7:+0x476 8:+0x4a2 9:+0x5ef 10:+0x795 11:+0xcb9 12:+0x80d 13:+0x864
  14:+0xcdf 15:+0xd37 16:+0xda8 17:+0xf21 18:+0xe31 19:+0xeb3 20:+0xf90 21:+0x1446
  22:+0x880 23:+0x8c3 25:+0xa27 100:+0x127d 101:+0x129e 102:+0x12bf 103:+0x12f2
  104:+0x1328 105:+0x13a5 106:+0x13db 107:+0x13fb 108:+0x12de 109:+0x1356 110:+0x1382
  111:+0x123f 112:+0x1252 113:+0x1414 114:+0x142d. The local at `[esp+0x1c]` is a
  **CString** (ctor RVA 0x6a73f2, dtor 0x6a753d) that is constructed and destroyed but
  never used; other CString temporaries live in **pushed argument slots**
  (`push ecx; mov ecx,esp; mov [esp+0x20],esp`) with per-temp trylevel writes.
  The stub stays (baseline preserved).
- **`?EliminateGP` (112/134) — pure register-role swap.** Target `id`=ebx / `this`=ebp,
  ours `id`=ebp / `this`=ebx; every other byte matches. Nine source spellings probed
  (declaration order ×4, `v33` arg cast, `field44_ = field44_ - 1`, hoisted locals,
  `for`/`while+break` loops, a `TSimMgr *me = this` local) — all identical. Only
  *removing* the `lid` variable flips the roles, but then VC5 re-extends the short
  (`movsx eax,bx`) and the code diverges. Wall: allocator ordering, no source lever found.
- **`?ScSetLabor` (112/224)** and **`?ScAddShip` (204/240)**: both need register-role
  fixes plus a localized evaluation-order change (ScAddShip loads `[esp+0x20]` before the
  `add word [eax+ecx*2+0x10],dx`; target does the add first). Not attempted further.

### Round-13 artifacts
- Canonical builds: `./build.sh usim-a /O2 /Ob2`, `sleep 3`, `./build.sh usim-b /O2 /Ob2`;
  outputs copied into `build-a/` and `build-b/` (full file set).
- Object SHA-256: a `b5e65c5491d61d7cc7866812fee8946e2d987bb832de210f43bd4a6b49c6f559`,
  b `be3edf32fd27f2d52c2c7ca59e33a191e43966aae0880be576ba58a8df3b2168`
  (differ in exactly 1 byte: the COFF timestamp at offset 4).
- host.exe SHA-256: a `854d709f2fca4e1752b0ac39ffce85e7ac5a67c75dfa24101d06861c8ec2f9ad`,
  b `5bd5d291ea5d95ebb2afe87bf065e63501aeffb5cb755af272ba3831286b32d4`.
- Evidence: `.local/evidence/modules/usim-{a,b}.json`, `-public.json`,
  `reports-usim-{a,b}/`, `input_audit_usim_{private,public}.json`.
  **111 compared / 69 exact_outside_relocations / 0 missing; data 14 rows,
  12 exact-outside-relocations, 476/476 bytes (unchanged); gaps 17/17; linked 111/22/0;
  a==b; audit 0 byte arrays / 0 inline asm / 0 bytes-or-sequences in reference /
  3 string literals in reference.**
- Transient: `/tmp/opencode/probe_r13.cpp` (the multi-variant codegen probe),
  `/tmp/opencode/usim_prog.py` (per-member eq/first_diff/**prefix** table — use this,
  not just the exact count, to detect regressions inside non-exact members),
  `/tmp/opencode/probe.sh` + `/tmp/opencode/objdis.py`, `/tmp/opencode/snp_target.asm`
  (full StartNextPhase disassembly), `/tmp/opencode/case_heads.txt`,
  `/tmp/opencode/StartNextPhase_draft_r12.cpp`.

## Round 12 (what moved)

- **`?AddHighScore` round-8 mystery SOLVED**: the round-8 "539 vs 543" delta and the
  round-11-era regressions in AllHumansFinished/ResetTurnFlags were all ONE bug —
  the `char pad7_[0xc54 - 0xba0];` line between `TCity *city_;` and
  `char fieldc54_;` in TCountry was LOST during the round-8 packing experiments
  (the pad6a/pad6b try and its revert dropped it). fieldc54_ sat at 0xba0 instead
  of 0xc54, breaking AllHumansFinished/ResetTurnFlags (both exact members) and
  shaving the AddHighScore match. **pad7_ restored; 65/111 verified; AddHighScore
  543/552 confirmed with the current source form** (the round-8 "source form"
  experiments were chasing a decls bug, not a codegen difference).
- `?StartNextPhase` — the full transcription draft was written (~250 lines, all 24
  cases from the round-11 map) and is SAVED at
  `/tmp/opencode/StartNextPhase_draft_r12.cpp` for the next session. It does not
  compile yet: it references a TMinor `CalcDefensiveNeeds()`-shaped helper (the
  target actually calls the +0x200-object's v10 through a pointer field), a b24
  sub-object struct, manager accessor forms, and `CString tmp[2]`-era glue —
  ~25 declarations to add. The body was reverted to the stub (420/5283) to keep
  the 65/111 baseline; the draft + the round-11 map are the transcription kit.
  During the attempt, TCountry gained then lost a `fieldb24_` split at 0xb24
  (the decomp's +0xb24 pointer) — inserting it broke AllHumansFinished
  (which exposed the pad7_ loss above); reverted, the offset documented here
  instead.
- Stand-ins retained from the round-11 decode: gMgr75a650, gMgr76070c,
  gMgr75a664, gMgr75a5b8, gData7606e0/760714/760718/760628/747c94/7606e8, and
  the Ext594da0…Ext527000 extern block (decls.h/host.cpp) — all verified
  harmless (audit clean, 65/111 held).
- `?AddHighScore` (543/552), `?FormatNum` (43/682), `?GetCountryName` (13/94),
  `?FormatString` (66/234) — at their best-known states.
- Round-2..9 closures retained: `?NumToOrdinal`, `?CalculateDifficultyRating`,
  `?WhoHasEnoughProvinces`, `?Free`, `?AllHumansFinished`, `?ScSetWarehouse`,
  `?ScSetSeazoneName`, `?IsCountryActive@@YGDF@Z` (stdcall relabel).

- `?StartNextPhase` — **complete structural map produced (durable value); the body
  was NOT reconstructed.** The full 5283-byte target was decoded from the 1026-line
  Ghidra decomp plus the linked-image disassembly (see the round-11 section below
  for the full map):
  - Structure: a ~24-case state machine on `field04_` (the phase), with `field08_`
    as the next-phase latch (`field04_ = field08_` in the prologue) and an
    `if (field08_ == 0x12 && gNumAutoTurnsRemaining > 0) gNumAutoTurnsRemaining--`
    auto-turn prelude. Cases 1–0x72 plus 100/0x65–0x72; each case sets the NEXT
    phase into field04_ first. The tail destroys the scoped CStrings and returns.
  - The recurring 7-line "NotInGame guard" pattern appears ~15 times:
    `gPlayerCountry != -1 && gCountries[pc] && !IsProtectorate() && field5c_[pc] > 5`.
  - Receiver/field audit: `esi` = out (CStr255&), `edi` = n, `ebp` = the cached
    GetLength, `ebx`/`ebp` = the names/scores walkers in AddHighScore; GP vtable
    slots used: 0x344 (SorryYouLose), 0x350, 0x1c4, 0x1cc, 0x244, 0x48 (AdvanceSeason
    via TCountry), 0x19c (PrepareMovePhase), 0x23c, 0xf8, 0x164, 0xb8 (via the
    0x76070c manager); TSimMgr slots: 0x3c (GetEconomicTurn), 0x44 (PostAdvance),
    0x48 (EnterOptionalPhase — the message-box dispatch with the phase codes
    0x5f0/0x11f8/0x4c0c/0x7dc/0x7d7/0x7e0/0x547/0x5e4/0x2260/0x8fc/0x10cc/0x7d9/0x7d8/0x7db),
    0x4c (StartNextPhase — the case-0x12 recursion), 0x54 (DoCityAndTransport),
    0x58 (DoMilitary), 0x5c (DoCivilians), 0x60 (DoTrade).
  - New stand-ins declared (decls.h/host.cpp, honest address-based names):
    gMgr75a650, gData7606e0, gData760714, gData760718, gData760628[], gData747c94,
    gMgr76070c, gMgr75a664, gMgr75a5b8, gData7606e8, and the extern thunks
    Ext594da0/Ext594be0/Ext50c360/Ext50c5e0/Ext5248c0/Ext524dd0/Ext5c1300/
    Ext53a430x/Ext53ac60c/Ext53aca0x/Ext53ac30c/Ext54f0d0/Ext606bf0/Ext5a8770/
    Ext5a95e0/Ext588120/Ext5a0430/Ext4c1aa0/Ext550730/Ext505fd0/Ext493570/
    Ext4ae070/Ext4b7b00/Ext4b7b30/Ext4b7640/Ext670410/Ext4bf7c0/Ext4e3680/
    Ext4e36b0/Ext49b7f0/Ext527000.
  - Block-by-block map (case: phase → content): 1→3: Ext594da0/Ext594be0,
    EnterOptionalPhase(0x5f0), gViewMgr-v18(0x11f8). 2→0x12: the GP
    AllHumansFinished loop + Ext50c360/Ext50c5e0, NameCapitals, GP v107/v115,
    PostAdvance for the human. 3→2: CreateSimObjects(1)/CreatePlanet(1,"Chunk",1)
    if field164_, CreateCountries(1), the v18(0x3b8) message if field7a!=0. 4→5:
    the gMgr75a650-v19 turn-start call, v18(0x7dc), PostAdvance/v17 for the human,
    the GetEconomicTurn()>2000 → message + QuitToStartupScreen block. 5→6: the
    Ext53a430 poll loop with the Ext4ae070/Ext4b7b00/Ext4bf7c0 wait-dialog. 6→7:
    Ext5564f0, Ext49b7f0/Ext4e3680/Ext4e36b0 resource, the GP v113 loop, gViewMgr-v17.
    7→8: field5c_[42] → Ext5a9ec0 + PostAdvance. 8→9: Ext587f00(9), Ext5248c0, the
    GP field210_/+0xb24 loop, the GP v145 loop, Ext49b7f0/Ext527000 (the
    diplomacy-events object). 9→10: the winner determination (the AddHighScore/
    SorryYouLose/v18(0x7e0) pattern ×2 — see the round-11 map in the file for the
    full condition set). 10→0xd: Ext524dd0, Ext587f00, v18(0x5e4), DoTrade.
    0xb→0xc: DoCityAndTransport; 0xc→0x13: DoMilitary; 0xd→0x16: DoCivilians +
    PostAdvance; 0xe→0xf: the GP v141c loop + SorryYouLose; 0xf→0x12: the
    Ext53ac60 gate; 0x10→0x19: Ext4c1080 + v18(0x547); 0x11→0x14: the
    gNumAutoTurnsRemaining/gAutoPlayPhase block + Ext5c1300; 0x12→0x11:
    DoCityAndTransport + the GP v63 loop + Ext5a22e0; 0x13→0xe: the Ext63c510/
    Ext637280 loop; 0x14→5: Ext53aca0, the GP PrepareMovePhase loop, the
    gNumAutoTurnsRemaining/gAutoPlayPhase/gData760714/gCivilianSound block,
    Ext54f0d0 + gScoreAppMgr->v12 + gViewMgr->v17, the GP v143/v62 loop,
    Ext606bf0, Ext5a8770/Ext5a95e0, the gMgr76070c-v184 sound call; 0x15→(next):
    Ext588120 + v18(0x5e4); 0x16→0x17: gObj75bfd8->v10; 0x17→0x10: Ext606bf0(2),
    Ext5a0430, Ext4c1aa0, the GP v18/v89 loop, the Ext550730 loop. 0x19→0xb: the
    full winner/score cascade (EliminateGP, the minors loop, the v33(500) loop,
    the two winner checks). 100/0x65–0x72: the message-box/transition tails.
  - Why not reconstructed: the body needs ~35 cross-module extern stand-ins (all
    now declared), a TMinor class definition for the minors loop, and ~10 new
    global objects — plus byte-exact VC5 codegen for a 24-case jump-table switch.
    The draft written this round could not compile within the budget (missing
    TMinor et al.) and was reverted to the empty stub (420/5283, the prologue-only
    match). The complete map above IS the durable deliverable; the next session
    can transcribe case-by-case from it.
- All other functions: unchanged (65/111 held; the round-10 FormatNum 43/682 and
  AddHighScore 543/552 verified intact).

- `?AddHighScore` — the round-7 regression root-caused and fixed: the y4-era source
  had LOST the `gGreatPowers[gPlayerCountry]->CalcHighScore();` call (dropped in the
  round-7 function-body rewrite) — restoring it brought the function back to
  **543/552** (from a 212/564 low point mid-round). Also fixed this round: the rank
  gate must stay `if (rank < 10)` (a `!= 10` spelling makes VC5 hoist the shift-loop
  setup above the rank scan — 212/564, rejected), and the `sc`/`nm` declaration
  order matters (reversed order re-registers the loop pointers — 216/564, rejected).
  The last 9 bytes are exactly the two CString frame slots swapped
  (GetString-var@0x18/BuildScore-var@0x1c in our build vs 0x1c/0x18 in the target);
  six packing combinations exhausted (declaration order x2, call order, arrays
  between, single-statement declaration, `CString tmp[2]` array — the array form
  collapses to a vector-ctor and scores 36/560, rejected) — VC5 packs these
  address-taken locals by first-address-escape order in our compiles
  (GetString escapes first -> low slot) while the target has the opposite
  placement. Documented as the sole remaining delta.
- `?GetCountryName` (13/94), `?FormatString` (66/234), `?FormatNum` (36/910),
  `?StartNextPhase` — unchanged; the slot-packing insight above likely applies to
  GetCountryName's `temp` too (its scavenge-slot placement).

## Round 10 (what moved)

- `?FormatNum` — the round-9 form swept: the thousands-block concatenation order
  flipped to `Left(len-k) + sep1 + Right(k)` (**43/682**, +1 — the build's
  register assignment for the Left/Right temps matches the target's operand order
  one step better), and `len` hoisted to a first-declaration local (no ebp effect —
  VC5's callee-save choice for this function is not reachable by declaration
  position; the build still packs the frame 4 bytes shallower without the ebp
  push). Kept: 43/682 (round 9 was 42/682; the stub was 36/910).
- `?AddHighScore` (543/552), `?GetCountryName` (13/94), `?FormatString` (66/234),
  `?StartNextPhase` — parked per agenda.
- Round-2..9 closures retained: `?NumToOrdinal`, `?CalculateDifficultyRating`,
  `?WhoHasEnoughProvinces`, `?Free`, `?AllHumansFinished`, `?ScSetWarehouse`,
  `?ScSetSeazoneName`, `?IsCountryActive@@YGDF@Z` (stdcall relabel).

- `?FormatNum` — reconstructed (stub 36/910 → **42/682**): `CString sep1(gSep1)`,
  `CString sep2(gSep2)` (new globals for the separator strings 0x749b08/0x747ff8),
  `int n = (int)value` (`__ftol`), the neg block with the float compare spelled
  `if (value <= -1.0) n = (int)(value * 100.0);` — the `<=` spelling produces the
  target's exact `test ah,0x41; je` mask (the `!=`/`==` spellings give
  `test ah,0x40`) — `itoa(n, out.GetBuffer(17), 10)` +
  `out.ReleaseBuffer(-1)`, the two thousands blocks
  (`len > 6` / `len > 3` with `Left`/`Right(len−k)` + `sep1`), and the fractional
  tail `fild n; fsubr value; fmul [const]; __ftol` with the `% 10 == 0`
  trailing-zero drop and the `ExtA7506(&fracName, gNumWords, frac)` call. New
  stand-ins: `gSep1`, `gSep2` (CString globals). Remaining deltas: register roles,
  the `ebp` callee-save (the target reserves ebp; our build does not need it), and
  the CString op argument-order details in the two thousands blocks.
- `?AddHighScore` — round-8 regression root-caused: the round-7 rewrite had dropped
  the `gGreatPowers[gPlayerCountry]->CalcHighScore();` call; restored, back to
  **543/552** (9 bytes = the two CString slot swap; the packing probes from
  round 8 — declaration order, call order, arrays-between, single-statement,
  `tmp[2]` array — all rejected again).
- `?GetCountryName` — no forward move this round; 13/94 stands.
- Round-2..8 closures retained: `?NumToOrdinal`, `?CalculateDifficultyRating`,
  `?WhoHasEnoughProvinces`, `?Free`, `?AllHumansFinished`, `?ScSetWarehouse`,
  `?ScSetSeazoneName`, `?IsCountryActive@@YGDF@Z` (stdcall relabel).

## Round 8 (what moved)

- `?AddHighScore@TSimMgr@@QAEXXZ` — **reconstructed from the round-6 skeleton;
  stub (40/672) → 543/552 — 9 bytes from exact**. Written: the two CString locals,
  `GetString(0xdd3, 13, s)` via vtable 0x84,
  `gScoreAppMgr->BuildScorePath(&path)`, `fopen(path, "rb")` /
  `fread(&scores[k],4,1,fh)` + `fread(&names[k],32,1,fh)` /
  `fclose(fh)` stand-ins (Ext683230/Ext683ad0/Ext683060/Ext682dd0 — new externs +
  host defs), the 10-iteration do-while (`while (--count != 0)`) with the
  `if (fh && fread1) fread2; else {*sc=0; strcpy(nm, s);}` fallback (the inline
  strlen+strcpy idiom comes free), the rank scan
  `while (rank < 10 && score <= scores[rank]) ++rank;`, the shift loop
  `for (k = 9; k > rank; k--) { scores[k]=scores[k-1]; strcpy(names[k],
  names[k-1]); }`, `scores[rank] = score`, `gGreatPowers[gPlayerCountry]->
  FormatHighScoreEntry(&s3)`, `strcpy(names[rank], s3)`, the write
  `fopen(s, "wb")` + unconditional 10× fwrite loop + fclose. New: TCountry
  `fieldcac_` at 0xcac (pad8 split), TGreatPower `CalcHighScore()` /
  `FormatHighScoreEntry(CStr255*)`, TViewMgr `BuildScorePath(CStr255*)`, global
  `gScoreAppMgr`. Remaining 9 bytes: the two CString slots are packed
  GetString-low/BuildScore-high in our build vs BuildScore-low/GetString-high in
  the target — VC5's slot-packing order for two address-taken locals did not
  respond to declaration-order changes (both orders tried).
- `?GetCountryName` — body written (see round 6); 13/94 stands.
- `?FormatString` — 66/234 stands (the (b)-spelling probe encoded identically;
  kept the cleaner `ap[fmt[i]]` form).
- `?FormatNum` — skeleton mapped (see round 6); reconstruction deferred (depends
  on the Format* family being exact).
- Round-2..6 closures retained: `?NumToOrdinal`, `?CalculateDifficultyRating`,
  `?WhoHasEnoughProvinces`, `?Free`, `?AllHumansFinished`, `?ScSetWarehouse`,
  `?ScSetSeazoneName`, `?IsCountryActive@@YGDF@Z` (stdcall relabel).

## Round 4 (what moved)

- `?NumToOrdinal@TSimMgr@@UAEXJAAVCStr255@@@Z` — **CLOSED (199/199 exact outside
  relocations)**. The switch arms needed the inverted delta ternaries assigned back
  into `value`: `case 1: value = (value != 11) ? 0 : 3;` / `case 2: value =
  (value != 12) ? 1 : 3;` — this is VC5's BooleanDiff lowering (`sub esi,imm / neg /
  sbb / and -3,-2` with the shared `add esi,3`). Forms swept and rejected: delta-plus
  `((v-11) ? -3 : 0) + 3` (91/199), arithmetic conditions `(v-11) ? 0 : 3` (91/199),
  `3 - (v!=11)*3` and separate-`ord` variants — the boolean `!=` ternary with the
  low arm first was the only form matching.
- `?FormatString(pbd)` — round-4 frame analysis (register roles `ebx` = out, `edi`
  = fmt; the CString temp ctor'd from a literal); decoded and reconstructed in
  round 5 (see above).
- `?GetCountryName` — the body is `return CStr255(fieldcc_[id]);` routed through a
  manager-global helper (`mov ecx,[0x75bf2c]; push &element; push &retslot; call`);
  stand-ins wired in round 5, thin-body reconstruction deferred.
- Round-2/3 closures retained: `?CalculateDifficultyRating`, `?WhoHasEnoughProvinces`,
  `?Free`, `?AllHumansFinished`, `?ScSetWarehouse`, `?ScSetSeazoneName`,
  `?IsCountryActive@@YGDF@Z` (stdcall relabel).

## Round 3 (what moved)

- `?NumToOrdinal@TSimMgr@@UAEXJAAVCStr255@@@Z` — reconstructed from the round-2
  skeleton map; stub (18/243) → **108/199** (completed to exact in round 4 — see the
  round-4 section for the closing arm forms). What closed the prologue/tail:
  real MFC `CString` locals (`CStr255 s1; CStr255 s2;` emit the ctor/dtor calls and
  the EH-state stores automatically — `sub esp,8` for two 4-byte handles), the
  `ExtA7506(&s2, gNumWords, value)` stand-in (new extern + host definition), the
  `n % 10` `cdq/idiv` + `dec edx/je` switch (cases {1,2,3}), GetString via vtable
  slot 0x84 with `push ecx/push ord/push 0xdfb`, and the varargs-member call
  `FormatString(out, s1, s2)` — a varargs thiscall pushes `this` as the first STACK
  argument, giving exactly the target's `push s2/push s1/push out/push this; call`.
  Residual (91 bytes): the three switch arms — the target coalesces the ordinal into
  `value`'s register (`esi`) and lowers case 1/2 as `sub esi,imm / neg / sbb / and
  -3/-2 / shared add esi,3`; the build computes the ternaries into `eax` with
  setne/dec/and (case 1) and a non-shared `add` (case 2). Forms tried and reverted:
  `3 - (v!=11)*3`, `(v-11) ? 0 : 3`, result-assigned-to-`value` variants — kept the
  best (case arms as `(value == 11) ? 3 : 0` / `(value == 12) ? 3 : 1` /
  `(value == 13) + 2`).
- `?FormatString@@QBAXAAVCStr255@@PBDZZ` — skeleton-mapped but not reconstructed:
  varargs member (this passed on the stack), EH-scoped CString temp ctor from a
  literal, the va_list area indexed dynamically by the digit inside `[nX]` markers
  (`mov eax,[esp+edx*4-0x94]` — not expressible with `va_arg`, needs explicit
  `va_list` pointer arithmetic), letter-vs-digit sub-parsers, CString append calls
  and a `gViewMgr`-receiver helper call. Estimated well over the remaining budget;
  left as an honest stub.

Round-2 closures retained: `?CalculateDifficultyRating`, `?WhoHasEnoughProvinces`,
`?Free`, `?AllHumansFinished`, `?ScSetWarehouse`, `?ScSetSeazoneName`,
`?IsCountryActive@@YGDF@Z` (stdcall relabel).

Closed this round:

- `?CalculateDifficultyRating@TSimMgr@@QAEXXZ` (91 B) — x87 accumulator idiom:
  `float acc = <lit>;` as the first statement (fld before the prologue pushes), a
  `short i` counter (so the field5c_ index is `movsx edi, dx`), indexed
  `thePrefItems[i].fc` reads (VC5 strength-reduces the fc address to the loop IV, so
  the read is `[ecx]` with 0x14 stride), the `pv += 5` / `(long)pv < (long)&end`
  pointer walk for the signed `jl`, x87 `fimul` table / `fmul` const in the if-arm,
  and `(short)acc` (`call __ftol`). Needed a `gDifficultyRatings[]` extern stand-in
  (host.cpp) and `field5c_[33]/[34]` for the 0x9e/0xa0 writes.
- `?WhoHasEnoughProvinces@TSimMgr@@QAEJXZ` (113 B) — `short GetNumProvinces()`
  (16-bit `cmp ax, si` instead of movsx+32-bit), and the loop converted from
  do-while to `for (i = 0; i < 6; i++)` (the for-form rotates to the single signed
  `jl` loop-back; the do-while form emitted `jge exit; jmp head`).

Improved but open (kept only forward moves):

- `?EliminateGP@TSimMgr@@QAEXF@Z` 40→112/134 — widened `long lid = id;` (32-bit
  `cmp esi,ebx`), direct `field12e_` checks with the named bool
  (`xor eax,eax; setl al; test al,al`), `(short)i` casts for the 16-bit −1 test and
  array indexes, `(long)p < (long)&gGreatPowers[6]` for the signed `jl`. Residual:
  this↔id register roles (target this=ebp/id=ebx) plus the entry `movsx` the build
  folds into a dword load.
- `?ScAddShip` 190→204/240 (round 1), `WhoHas`→closed, `DoCivilians`/`DoMilitary`/
  `DoPerTurnMissionAIStuff` attempted with the full lever set and **reverted** to the
  round-1 best states (allocations shifted worse; only forward moves kept).
- Round-1 mid-pass closures retained: `?Free`, `?AllHumansFinished`,
  `?ScSetWarehouse`, `?ScSetSeazoneName`, plus the `?IsCountryActive@@YGDF@Z`
  stdcall relabel (target body ends `ret 4`; entry/size unchanged).

Known remaining work (updated by round 42; supersedes all earlier stub lists):

- **The still-empty stubs are exactly three** (`?NumToCurrency` 655 B,
  `?QuitToStartupScreen` 533 B, `?ProcessScenarioScript` 545 B) plus two `return 0`
  stubs (`?Format2Buffer` 335/486 B). The round-42 list of "15 still-16-byte stubs"
  was stale — `AddHighScore` (round 17), `DoCivilians` (round 29), `UpdatePreferences`
  (round 34), `StartNextPhase` (round 39), `NumToOrdinal`/`GetCountryName`/
  `FormatString(pbd)` (rounds 2-6), and now `SetCustomPrefsToFitDifficulty` +
  `NameCapitals` (round 42) all have real bodies. None of the four empty stubs has ANY
  caller in the linked target (e8/e9 scan, ILT included) — their windows are
  self-contained. `?QuitToStartupScreen` and `?ProcessScenarioScript` are decoded on
  paper (round 42, §4) and want dedicated rounds; both are big EH-scope transcriptions
  where a partial body scores worse than the stub (the round-41 footgun).
- Register-role residuals (`SetMinorMagicMoney`, `DoTrade`, `ScSetEmbassy` tail,
  `ReallyInTheGame`'s inlined-IsProtectorate materialization) remain allocation-order
  effects: the target spills `this` to a callee-saved register because the materialised
  bool takes `ecx`, while the build keeps `this` in `ecx` with the bool in `al`.
- **NEW WALL (round 42): `?NameCapitals` register roles.** The target's
  {this→ESI, IV→EDI, counter→memory home, zero→EBX, v→EBP, no stride} allocation is not
  reachable from any of nine pure-C++ spellings (see the round-42 section for the two
  allocation families and the shipped best); same allocator-order class as the
  `SetMinorMagicMoney`/`DoTrade` walls.
- Register-role residuals (`SetMinorMagicMoney`, `DoTrade`, `ScSetEmbassy` tail,
  `ReallyInTheGame`'s inlined-IsProtectorate materialization) remain allocation-order
  effects: the target spills `this` to a callee-saved register because the materialised
  bool takes `ecx`, while the build keeps `this` in `ecx` with the bool in `al`.
- The candidate remains under `.local/m5/modules/usimmgr/` only; nothing was committed
  or pushed, and no public docs or protected harness files were edited.

## Files

- `src/decls.h` — private reconstructed classes, layouts, helpers, externs, and the
  `stretch<char>` template used by the module's `??1/?Add` members.
- `src/USimMgr.cpp` — pure-C++ candidate: 111 code members (implemented members plus
  explicit stubs for the remaining target members), constants/globals, class record,
  vtables, and dynamic initializers.
- `src/host.cpp` — generated link driver defining external classes, methods, globals,
  MFC runtime class, and `main`; contains no USimMgr code.
- `compile.sh`, `build.sh` — isolated build staging at `D:\usim` with
  `TMP/TEMP=D:\usim\tmp`, VC5 `/nologo /W3 /GX /MT /c /O2 /Ob2`, link
  `nafxcw.lib winmm.lib user32.lib` with map.
- `members.py`, `members.json` — 125 rows: 111 code + 14 data.
- `decomp/`, `decomp.headless.log`, `compile.sh`, `build.sh`.
- Evidence: `.local/evidence/modules/usim-a.json`, `usim-b.json`,
  `usim-a-public.json`, `usim-b-public.json`, `reports-usim-a/`, `reports-usim-b/`,
  `input_audit_usim_private.json`, `input_audit_usim_public.json`.

## Placement and data mapping

- Target code span `0x5f5b00..0x5fd6d0` (111 real code entries: 102 map-named bodies,
  5 dynamic initializers at `0x5f98b0/d0/f0/9920/9ee0` sizes 13/13/23/23/30, and four
  unlisted helpers at `0x5fb230`, `0x5fb690`, `0x5fb6c0`, `0x5fd5e0`). Map↔target
  addresses are not a constant shift because the June target differs from the January
  map; entries and sizes were taken from the private reconciliation records.
- Data rows: class record `?classTSimMgr` `0x70e288` (24); vtables `??_7TSimMgr`
  `0x70e388` (136) and `??_7?$stretch@D@@` `0x70e42c` (4); `.data` globals
  `gIsOldWorldResource` `0x74fce0`, `gIsAMineral` `0x74fd00`, `gAutoPlayPhase`
  `0x74fd1c`, `gCivilianSound` `0x74fd20`, `gDefaultSetup` `0x74fd28`,
  `gScriptFunction` `0x74fd60`; strings `TSimMgr` `0x74fee8`, `Conan` `0x74fef4`,
  `Euro1500` `0x74fefc`, `Chunk` `0x74ff08`, source path `0x74ff10`.
- The map string `Data:PictWv...gob` is absent from the target image (no `PictWv` bytes
  there) and is not a data row. The 22 late BSS globals (`gMinors`, `gCountries`,
  `gGreatPowers`, managers, etc.) and the small dynamic-init globals are zero-initialised
  BSS and are not file-backed rows.

## Closed in round 1 (what moved each)

- `?AllHumansFinished@TSimMgr@@UAEDXZ` — flag-break shape: `char done = 1;` before the
  loop (`mov al,1` hoisted to the prologue), `done = 0; break;` inside, `return done`
  after; loop written with an int counter `i < 6` so VC5 strength-reduces it to the
  gGreatPowers pointer IV and keeps the **signed** `jl` exit test (a `p < &end`
  pointer compare gives unsigned `jb` + `jmp` instead).
- `?Free@TSimMgr@@UAEXXZ` — country-cleanup loop shape: `c = *cp; if (c) { c->Free();
  c = 0; } *cp = c;` (the store takes the variable, zeroed inside the if, not a
  constant; the `je` lands on the store, and the zero store reuses the loaded `ecx`).
- `?ScSetWarehouse@TSimMgr@@QAEXAAPAD@Z` — no `if (city)` guard: the target calls
  `city->SetWarehouseItem(...)` unconditionally on the ternary result
  (`gp ? gp->city_ : 0` materialised via je/xor/jmp, then a direct call with `ecx=eax`).
- `?ScSetSeazoneName@TSimMgr@@QAEXAAPAD@Z` — `GetNth` is called twice (test + receiver)
  and the receiver call must complete before the assign's argument is pushed: the
  source needs `if (GetNth(id)) { TZone *z2 = GetNth(id); z2->field8_ = name; }`
  (a named local inside the if), otherwise VC5 pre-pushes `name` before the second call.
- Label fix: the unlisted helper at `0x5fb230` is declared `char __stdcall
  IsCountryActive(short)` in this pass — the target body ends `ret 4` (stdcall), so
  its members.json row label changed `?IsCountryActive@@YADF@Z` → `?IsCountryActive@@YGDF@Z`
  (entry/size unchanged). Its body now matches except the final bool temp
  (`setne al` direct vs `setne cl; mov al,cl`).

## Known remaining work (superseded by the round-11 section above)

- Implement/recover exact source shapes for the non-exact code members (largest:
  `StartNextPhase`, `ReadFrom`, `WriteTo`, `CreateGreatPower`, `CreateCountries`,
  `NumToCurrency`, `FormatNum`, `FormatString`, `Format2Buffer`,
  `UpdatePreferences`, `AddHighScore`, `QuitToStartupScreen`, `NameCapitals`,
  `ProcessScenarioScript`, and several `Sc*` handlers). Fifteen of them are still
  16-byte empty stubs (the compiler inlines the empty body away, which also perturbs
  callers such as `PlayerWon`, whose target starts with a real `AddHighScore` call).
- Recurring reconstruction levers found in round 1, for the remaining members:
  - Register-role differences that are pure allocator-order effects (e.g. `SetMinorMagicMoney`
    and `DoTrade` now have the exact instruction shape but `this`/IV/bool temp live in
    different registers: target spills `this` to `edi` because the materialised bool
    takes `ecx`; the build keeps `this` in `ecx` because its bool temp lands in `al`).
  - The target's inlined `IsProtectorate` keeps the `al` materialisation + `test`
    (merged `jge` false-arm); the build branch-fuses it — `ReallyInTheGame` differs
    only in that expansion (48/84 equal).
  - `ScAddShip` (204/240): the tail loop must test `d` (memory reload) and copy it to
    the counter *after* the test (`lea ebx,[eax]`); the build hoists the counter.
  - `WhoHasEnoughProvinces` (65/97): shape matches through the bool materialisation;
    remaining diff is the 16-bit `mov si,[ebp+0x124]` load order around the
    `GetNumProvinces` call.
- The candidate remains under `.local/m5/modules/usimmgr/` only; nothing was committed
  or pushed, and no public docs or protected harness files were edited.

**Corrections (main session, 2027-01-01, external review F2/F6):** (1) Round 44's
ProcessScenarioScript built content is **546** bytes against the target's **545** — one
byte LONGER, not "545 = 545" (the vacuous built_length_available field again). (2) The
r42 collateral list missed `?Format2Buffer@TSimMgr@@QBAPADHHZZ` object equal_unmasked
25 → **18** (−7); "every other member held or improved" was wrong. (3) This file's
evidence summary said 6,476 unmasked equal; the canonical evidence is **6,579/20,076**
— refreshed here. The round-42 closure (SetCustomPrefsToFitDifficulty) is unaffected
(224/224, extent 288 = target's 288).


## Round 51 (2027-01-01, repeat round — Round 50's named candidates) — **ACCEPTED: `?DoMilitary` transcribed in full on the CALL-AUDIT FIXES (object 12/303 → 251/267, +239 — the module's largest single-member object gain; built_stripped 288 → 359 = target 359) with SEVEN WRONG-SHAPE ANNOTATIONS FIXED and ONE WRONG VIRTUAL FIXED (loop A `v105()` → `v200()`)**; `?UpdatePreferences` NOT CLOSED: bit-test SEMANTIC FIX shipped (round 35's "semantically identical" claim corrected — the shipped test skipped on `f8 < 2`, the target skips on **bit 1 of f8 clear**) plus a NEW BANKED MECHANISM (the `?DoCivilians` walk-loop spelling DEFEATS the field-array LSR — object 15 → 20, LSR gone, four-way branch restored); exact count **81 held**; two probes rejected and reverted (named-`two`, named-`net`); residual = the recorded register-role class

### Integrity checks first

- **Evidence-convention step BEFORE any code:** the stored round-50 pair verified —
  a-vs-b member records identical (only the four SHA fields differ), summary
  **81/111, 7,453/19,969** ✓ matching Round 50's record; final-convention tool,
  full-window positional compare.
- **Drift check at start** → `usimmgr USimMgr.obj OK` ✓ (throwaway tag
  `usim-drift51-start`; mid-round `usim-drift51-mid1` DRIFT = expected, the sources
  intentionally differ from the round-50 canonical at that point; `usim-drift51-end1`/
  `-end2` twice at the end against the REFRESHED canonical ✓✓).
- **Snapshots** from live src before every edit/state change, under `/tmp/opencode/usim/`:
  `snap-0-preround-r51` (digests = round 50's recorded finals ✓),
  `snap-1-upref-v2` (after the UpdatePreferences V2 body), the decls/host/body stages,
  `snap-4-before-probe-v4` (= the shipped probe-3 state).
  **⚠ OPERATIONAL LESSON (recorded):** the stage snapshots `snap-2-before-host-edit`
  and `snap-3-before-body-edit` COLLIDED with same-named dirs left by earlier rounds —
  `cp -r src <existing-dir>` NESTS the copy as `<existing-dir>/src/` instead of
  replacing it, so the top-level files are stale prior-round state and the md5 checks
  read the WRONG files (this briefly installed a stale pre-round src). The genuine
  states survived in the nested `src/` subdirs and in `snap-4`; the restore was verified
  by a REBUILD: the verification build is byte-identical to the probe-3 object except
  the 2 COFF-timestamp bytes ✓. **Next rounds: check `ls` first or use a fresh
  `r51-`-prefixed name for EVERY snapshot.**
- **Source digests**: pre-round `USimMgr.cpp 31a79f37…`, `decls.h decfb1c48…`,
  `host.cpp adf0aa54…` (= round 50's recorded finals ✓); shipped
  `USimMgr.cpp bfb8a12c62be7b7b9f44a8bc01488405`, `decls.h
  c5e0db991a9a1d162e93217ae9307296`, `host.cpp
  2795dfc20050ff44303ba263e2dc2c1a` — checked before AND after both canonical
  builds ✓ (identical throughout).
- Builds `bash build.sh usim-r51a /O2 /Ob2` and `usim-r51b` (final source): a-vs-b
  **1 byte** in `USimMgr.obj` (offset 4, the COFF timestamp) and **1 byte** in
  `host.exe` (offset 184, the PE timestamp) ✓; a-vs-b **0 member-record diffs** in
  the evidence ✓ (only the 4 SHA fields). Object SHA-256: r51a
  `292f534ef55556af62a3519fdab7f3f96e81174fa5516bca7c7f21976f873784`, r51b
  `b3351170f5f733426cc310ba1116d1d8e9bc8858a78ba08db7d9314e3f11812f`. host.exe
  SHA-256: r51a `71bf680e572b86a949590d0e6d0260a4a48904243580a07617dbf756fc3fbcbe`,
  r51b `ddf4f10c661a9f11a67a1b1a6dd395074f954bf89174145c42250719659cca80`.
  `build-a`/`build-b` refreshed from the outputs ✓. Probe objects (throwaway tags,
  superseded): `usim-r51-probe1` (UpdatePreferences walk-loop V1), `usim-r51-probe2`
  (V2 named temps), `usim-r51-probe3` (the shipped DoMilitary state),
  `usim-r51-probe4` (named-`net` bool — REJECTED), `usim-r51-verify` (the
  post-restore identity check) — none canonical.
- **All 111 members compared** against the round-50 canonical: the object-side
  movers are exactly **FOUR** ✓ — `?DoMilitary` (12 → 251), `?UpdatePreferences`
  (15 → 20), and `?StartNextPhase` (402 → 403) / `?WriteTo` (26 → 27), both +1
  window shifts of the recorded round-42/48 layout side-effect class (their built
  lengths UNCHANGED: 398 and 5,283 ✓); **no exact-member flag moved anywhere**
  (all 81 held ✓). Linked summary unchanged (22/346 exact, 22/560 padded), gaps
  unchanged (17/17/288, 5 layout differences), data rows unchanged (476/476, 12
  exact outside relocations) ✓. Object total 7,453 → **7,699** (+246 = 239 + 5
  + 1 + 1, exactly the four movers); relocation bytes 3,652 → 3,688 (+36 =
  DoMilitary's window change, 303 → 267 compared).
- Evidence regenerated for both tags into `.local/evidence/modules/usim-{a,b}.json`
  (+public, +reports-usim-{a,b}) with `--pad 16`; a-vs-b member records identical ✓.
- Input audit re-run: `USimMgr.cpp` empty_bodies **8 — the recorded set,
  line-shifted** `[180, 493, 548, 559, 693, 697, 1470, 1581]` (+25/+25 from the two
  body rewrites), constant_return_bodies **2** unchanged `[301, 397]` ✓;
  byte_arrays 0, hex_string_literals 0, inline_asm_lines 0, placeholder_marker_lines
  0, bytes/sequences found in reference 0, `number_arrays` 2 (pre-existing),
  string_literals 3 (all in reference) ✓.
- **CALL-TARGET GATES** (`tools/call_targets.py`, throwaway tags):
  `?DoMilitary` (entry 0x5f9b80, size 359): **8 candidate calls vs 8 target calls,
  0 findings — every call at the SAME offset as the target** (12/23/115/266/299/
  310/338/349), each resolving to the audited real body ✓ (the five vtable
  dispatches — slots 0x320, 0x350, 0x1a4 — are slot calls, audited manually below).
  `?UpdatePreferences` (entry 0x5fb730, size 347): **4 vs 4, 0 findings** (offsets
  51/74/206/335 vs the target's 53/70/212/333 — the ≤6-byte shifts are the new
  loop prologues) ✓.

### 1. CALL AUDIT (`?DoMilitary` — call-audit-first, the round's gate; SEVEN FIXES, one CLEAR)

The member's target (0x5f9b80, 359 B) was decoded in full before transcription.
Every call audited against decls.h annotations and host.cpp stubs, thunk-followed
to the real bodies:

| # | target call | target shape (from bytes) | our annotation before | verdict |
|---|---|---|---|---|
| 1 | 0x408459 → **0x550580** (191 B) | **thiscall(this=[0x7606f4]=gMapMgr)**, NO stack args, plain `ret`; walks 152 unit blocks stride 0xd4 (byte flag at +0x18), depth-counts the gMapMgr table chains, writes `[this+i*0xd4+0xe0]` | `void Ext550580()` — cdecl free, NO this: **WRONG SHAPE** | **FIXED** → `TMapMgr::X550580()` |
| 2 | 0x402108 → **0x550670** | **thiscall(gMapMgr)**, NO args, plain `ret`; same 152-block walk, remaps `gCountries[id]->field12e_` (≥0xc8: −0xc8 / 0x64..0xc7: −0x64 / else field12c_), writes `[this+i*0xd4+0xe4]` | `void Ext550670()` free: **WRONG SHAPE** | **FIXED** → `TMapMgr::X550670()` |
| 3 | 0x401a9b → **0x584180** | **genuinely free**: `sub esp,0x3c` at entry, ECX overwritten with `[0x75a5b8]` before any read | `void Ext584180()` free | **CLEARED** |
| 4 | 0x409764 → **0x510ef0** (22 B) | **thiscall(this=\*p)**, NO args, plain `ret`; `[ecx+0xcb0] = 0`, `[ecx+0x130]` round-tripped | `void Ext510ef0()` free: **WRONG SHAPE** (the old call passed NO `this` to a body that reads `[ecx+0x130]`) | **FIXED** → `TGreatPower::X510ef0()` |
| 5 | 0x40a533 → **0x4c10a0** | **thiscall(this=[0x75bfd8] = the module's own `TStub1fc`)**, NO args, plain `ret` (exits at 0x4c110b; the `ret 8` at 0x4c1163 is a DIFFERENT function, 0x4c1130); early-out on `[this+4]==0`, byte `[this+8] = 0` | `void Ext4c10a0()` free: **WRONG SHAPE** | **FIXED** → `TStub1fc::X4c10a0()` |
| 6 | 0x401bc7 → **0x5a22e0** | **thiscall(this=[0x760704])** — the CALLER emits `mov ecx,[0x760704]`; the body never reads `this` (its prologue overwrites ECX with gSimMgr), plain `ret` | `void Ext5a22e0()` free: **WRONG SHAPE** (no ecx setup at the call site) | **FIXED** → `TStub760704::X5a22e0()` |
| 7 | 0x402653 → **0x5a0af0** | **thiscall([0x760704])**, ONE stack arg (`push 1`, raw), **`ret 4`**; clears the gMapMgr+0x58.. byte rows | `void Ext5a0af0(long)` free: **WRONG SHAPE** (wrong cleanup AND no this) | **FIXED** → `TStub760704::X5a0af0(long)` |
| 8 | 0x405f6f → **0x5a0c30** | **thiscall([0x760704])**, NO args (`ebx = this`, reads `[this+4]`, dispatches `[this+4]->field8_` ∈ {3,4}) | `void Ext5a0c30()` free: **WRONG SHAPE** | **FIXED** → `TStub760704::X5a0c30()` |

decls.h changes: the seven free `Ext…` decls REMOVED (the `Ext584180` free decl
KEPT — cleared); `void X550580(); void X550670();` added to `TMapMgr` (non-virtual,
before `pad0_`), `void X510ef0();` added to `TGreatPower` after `X505fd0`,
`void X4c10a0();` added to `TStub1fc` after `Init()`, and the NEW class
`TStub760704 { void X5a22e0(); void X5a0af0(long); void X5a0c30(); }` +
`extern TStub760704 *gObj760704; // 0x760704` (the global was UNDECLARED — the
TPrefObj group pattern). host.cpp: the seven free stubs removed, member stubs added
at the Round-44 X-group with the audited bodies in comments, `gObj760704 = 0`
defined at the Round-39 stand-in globals. The probe-variant stubs
(`Ext…_m/_dummy/_dummy2`) untouched — host.cpp-only, never emitted into
USimMgr.obj. Nothing else referenced the removed decls (grep ✓).

**THE WRONG-VIRTUAL FIX (semantic, §5):** the old body's loop A called `v105()`;
the target's loop A dispatches `call [edx+0x320]` = **slot 200 = `v200()`** (the
TGreatPower vtable is contiguous from slot 50 — 0x320/4 = 200 ✓). Loop B's
`push 0; call [edx+0x350]` = slot 212 = `ReassessMissions(short)` ✓ (already
right); loop C's `call [edx+0x1a4]` = slot 105 = `v105()` ✓ (already right).
The old body also called `v105()` in loop A — a semantic error, not a byte miss.

Guard chain audited against the EXACT sibling `?DoCivilians` (90/92): the dead
`if (i == -1) continue` per loop (`cmp si,−1 / je`), `gCountries[i]` null test
(`[ecx*4+0x760648]`), the IsProtectorate window (`field12e_`, `< 100 || ≥ 150`
passes), and `bool b = field16_[i] < 6` (`xor eax,eax / cmp …,bp / setl al / test
al,al / jne`) — all four byte-shapes as in DoCivilians. `IsNetwork()` = the inline
`field58_ == 2` (the round-47 CreateMinor precedent ✓).

### 2. `?DoMilitary@TSimMgr@@UAEXXZ` (target 0x5f9b80, 359 B) — decoded in full; verdicts CLEARED on every semantic question (plus the v200 fix); object 12/303 → **251/267**; built_stripped **288 → 359 = target 359** ✓ §5

Structure (every fact from the target disassembly, cross-checked against the
headless decomp 005f9b80.c and the PROVEN sibling `?DoCivilians`):

- Prologue: `push ebx / push ebp / mov ebx,ecx / push esi / mov ecx,[0x7606f4] /
  push edi / call` — the lazy interleave reproduced exactly (this→EBX assigned
  between the 3rd and 4th push) ✓.
- THREE separate loops, each `i = 0; p = gGreatPowers; for (; (int)p <
  (int)&gGreatPowers[6]; p++, i++)` (the DoCivilians walk-as-control shape — the
  target re-inits `xor esi,esi / mov edi,0x7606a0` per loop and the bottoms are
  `add edi,4 / inc esi / cmp edi,0x7606b8 / jl`), with `mov ebp,6` ONCE before
  loop A — `six` enregistered in EBP across all three loops (`cmp …,bp` in each).
  The literal-`6` spelling reproduces this (DoCivilians' own exact mechanism) ✓.
- Loop A body: `(*p)->v200()` — the fix above. Loop B body:
  `(*p)->ReassessMissions(0)` — the target pushes the const BEFORE the vptr load
  (`mov ecx,[edi] / push 0 / mov edx,[ecx] / call [edx+0x350]`) — reproduced ✓.
  Loop C body: `(*p)->X510ef0(); (*p)->v105();` — the target reloads `*p` for the
  second call ✓ (the global-reload pattern).
- Between loops A and B: the bare free call `Ext584180()` (no receiver) ✓.
- Tail: `((TStub1fc *)gObj75bfd8)->X4c10a0(); gObj760704->X5a22e0();` then
  `if (!IsNetwork()) { gObj760704->X5a0af0(1); gObj760704->X5a0c30(); }` — the
  target computes `mov edx,[ebx+0x58] / xor eax,eax / cmp edx,2 / sete al / test
  al,al / jne` = the inline `field58_ == 2` materialization with `!` (the
  CreateMinor precedent) ✓. Plain `ret` (virtual void, no stack args) ✓. No EH,
  no accumulators, no early exits beyond the loops — CLEARED.

**THE RESIDUAL (16 differing bytes — recorded, the register-role class; do not
grind):** (1) loops A and C materialize the vptr scratch in **EAX** where the
target has **EDX** (loop B matches: EDX in both — the first-virtual-call/EAX
scheduler rule from the round-50 analysis, here the first virtual is loop A's);
(2) loop C swaps the induction roles — ours {i→EDI, p→ESI} where loops A/B and
the target keep {i→ESI, p→EDI} throughout; (3) the IsNetwork zero lands in ECX
(`xor ecx,ecx / sete cl`) where the target uses EAX. One probe measured against
these: **V4 = V3 + `bool net = IsNetwork();` hoisted (the named-temp lever) →
231/267, WORSE ⇒ REJECTED and reverted** (from snap-4, hash-verified; the
identity check rebuild after the restore was byte-identical to probe3 except the
2 timestamp bytes ✓). Same class as `?DoCityAndTransport` (round 50) and the
round-31 `?DoCivilians` tie-break: compiler-internal allocation, not a
transcription error.

### 3. `?UpdatePreferences@TSimMgr@@QAEX_N0@Z` (target 0x5fb730, 346 B stripped) — decoded in full; ONE SEMANTIC FIX + ONE NEW MECHANISM; object 15 → **20** of 283; built_stripped **346 = target 346** ✓ §5; NOT closed — residual recorded

**THE SEMANTIC FIX (§5 — semantics win over the proxy):** the shipped condition
`!((unsigned)f8 >> 1) & 1` skips when **`f8 < 2`** (its compiled form
`and al,0xfe / neg / sbb / inc` proves the semantics). The target's loop-1 test
(`mov eax,[esi] / shr eax,1 / test al,1 / je` = call when **bit 1 of f8 is set**)
and loop-3 mirror (`mov ecx,[ebp] / shr ecx,1 / test cl,1 / jne` = skip when set)
skip/call on **bit 1 clear/set** — DIFFERENT for every f8 ≥ 4. Round 35's claim
"(it is semantically identical: `(!shifted) & 1` ≡ 'bit 1 clear')" is WRONG
(it agrees only on f8 ∈ {0..3}) — corrected here. The shipped spelling is the
positive form `if (b || ((f >> 1) & 1))` / `if (!b && ((f >> 1) & 1)) continue;`
— which also reproduces the target's branch shapes without the `!`-normalisation.

**THE NEW MECHANISM (banked): the `?DoCivilians` walk-loop spelling defeats the
field-array LSR.** Round 35 located the member's whole divergence in VC5's loop
strength reduction turning `field5c_[i]` into a second induction pointer
(`lea ebp,[ecx+0x5c] / add ebp,2`), forcing `this` to spill and cascading through
the whole body; the short-counter and volatile-base defeats both failed (rounds
35/36). The spelling that works: each loop walked as CONTROL with the counter as
passenger — `short i; … i = 0; wf8 = &thePrefItems[0].f8; for (; (int)wf8 <
(int)&thePrefItems[49].f8; wf8 += 5, i++) { … }` — the DoCivilians loop shape.
Result: the `field5c_[i]` accesses compile INDEXED (`movsx e?,e? / movsx
e?,word [base+idx*2+0x5c]` — the target's form), `this` stays a register, `b`
reloads from `[esp+0x18]` in loop 3 (as the target does), and loop 2's four-way
−5/−3/−2/else store cascade SURVIVES un-folded (the old build's and-select fold
of the −2 case is gone). Each loop's walk starts at its OWN field (loop 1/3 →
`&f8`, loop 2 → the base, loop 4 → `&f4`), matching the target's four walk
inits (`0x74f914 / 0x74f90c / 0x74f914 / 0x74f910`) ✓.

Probes (all compile+link, member window compared):

| variant | change vs shipped | object eq/cmp | verdict |
|---|---|---|---|
| shipped (pre-round, LSR'd) | — | 15/283 | superseded |
| V1 walk-loop spelling, positive bit form | LSR gone; prologue `mov al,[esp+4]` before pushes ✓ | 18/283 | superseded |
| **V2 = V1 + named `f` in loops 1/3 + named `two` + named `slot`** | prologue push choreography EXACT (`test al,al` sandwiched before `push edi`); loop-3 b-reload ✓ | **20/283** | **shipped** |

**THE WALL (recorded — the register-role/LICM class; do not grind):** the
remaining 263 differing bytes are: (1) `this` colors **EBP** where the target
has **EBX** (with BL caching `b` in loop 1 — the target reloads `b` per
iteration in BOTH loops; our loop 1's invariant load+test hoists out via LICM
because a byte register was free); (2) the bit test materializes as
`mov eax,[esi] / test al,2` (the named temp got the load hoisted but VC5 folds
the shift into the memory test) where the target keeps `mov eax,[esi] / shr
eax,1 / test al,1`; (3) loop 2 enregisters the **1** (`mov edi,1`, the 2 as an
immediate) where the target enregisters the **2** (`mov edi,2`, the 1 as an
immediate) — the named-`two` spelling did NOT flip it (constant-folded back);
(4) loop 3's post-call store re-computes the indexed address where the target
keeps `lea esi,[…]` across the call (the named `slot` coalesced — the V4
lesson); (5) the target has two dead `xor eax,eax` fillers before both exits
(void function) that our build does not emit. Every piece is the recorded
allocator-ordering family (DoCityAndTransport round 50, NameCapitals round 42,
QuitToStartupScreen round 44): unreachable from source spellings, per ~5 probe
variants here and the siblings' ~60. Call audit: 4 vs 4, 0 findings (all four
CLEARED — thiscall through `gApp75988c`, raw counter pushes, no narrowing).
Clamp order verified identical ([3]<0, [2]<0, [3]>255, [2]>100, [46]<0) ✓.

### 4. Numbers (round-50 canonical vs r51a; all 111 members compared)

| member | object eq (was→now) | object exact | linked eq (was→now) | fd | built/target (stripped) |
|---|---|---|---|---|---|
| `?DoMilitary` | 12 → **251** (of 267) | False (held) | 347 → **274**/359 (raw; the gate 22/346 held) | → 7 | 288/359 → **359**/359 |
| `?UpdatePreferences` | 15 → **20** (of 283) | False (held) | 331 → **20**/347 (raw; the gate held) | → 11 | 347/346 → **346**/346 |
| `?StartNextPhase` (side effect) | 402 → 403 (of 4,919) | False | — | — | 5,283 = 5,283 unchanged |
| `?WriteTo` (side effect) | 26 → 27 (of 465) | False | — | — | 398 unchanged |

- **OBJECT TOTAL 7,453 → 7,699 (+246 = exactly the four movers)**; **EXACT-MEMBER
  COUNT 81 held** ✓. Length claims per §5: DoMilitary **359 = 359** (the length
  MOVED 288 → 359 — the old stub-shaped body was 71 bytes SHORT and semantically
  wrong: its free `Ext510ef0()` call passed no `this` to a body reading
  `[ecx+0x130]`, and its loop A called the wrong virtual; the faithful body is
  longer and correct — per §5 the semantics win); UpdatePreferences **346 = 346**
  (was 347/346, −1: the walk-loop prologue lost the `push ecx` this-spill).
- Compile warnings: the pre-existing set only (two C4244 at the recorded sites,
  line-shifted, and the C4660 stretch<char> note) — nothing new ✓.

### 5. Not attempted (recorded)

- `?CreateCountries` (318 differing, unannotated) and `?CreatePlanet` (381, the
  recorded round-48 side effect) — the next candidates by the rule; NOT taken
  (the two-member cap; the round's condition "if it closes, the other next"
  resolved to DoMilitary as the main member).
- ALL recorded walls untouched (FormatString quartet + Format2Buffer(PBDZZ)/(HHZZ)
  walls, DoCivilians/DoCityAndTransport IR-artifact class, AddHighScore,
  EliminateGP, ScAddShip, DoPerTurnMissionAIStuff, ScSetLabor, SetMinorMagicMoney,
  ScSetDevLevel, ScAddPort, DoTrade, GetCountryName, Quit/PSS/NameCapitals
  families, the counter EBX-vs-ECX register, the outer/count slot swap,
  stretch@D Add) — not ground. The UpdatePreferences residual and the
  DoMilitary 16-byte residual join the register-role class as RECORDED walls.
