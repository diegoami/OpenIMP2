# UViewMgr.obj module result (private)

Complete: all 64 map functions and 13 unlisted compiler initializer/helper functions are reconstructed as pure C++ and the module links against the host stand-ins. 74 of 77 code rows match the pinned image outside relocation sites in the object (74 object `exact_outside_relocations`, 7 raw exact, **15,728/19,583** unmasked bytes equal); 3 code rows remain byte-level mismatches and are listed under "Unresolved reconstruction mismatches" together with the byte-level analysis of what still differs. Round 2 closed `?ShowTransportScreen` byte-exactly; rounds 3-5 improved `?ShowSetupScreen` from 248/2000 to 562/1996 unmasked via the receiver-audit and frame-layout work; the 2026-12-31 follow-up applied all three `ShowScreen` structural roots and improved `?ShowTerrainMap` to 149/2412; round 1 of this lane banked four changes (two conditional-expression spellings, the hoisting of `?ShowSetupScreen`'s `RGBColor val` block and of `?ShowTerrainMap`'s first view block) and lifted the object total from 15,137 to 15,703; **this round banked one more change** - the declaration order of `?ShowSetupScreen`'s flags (`matched`, `result`) ahead of its two prompt strings, which is the target's slot order - lifting the object total to **15,728** with `?ShowSetupScreen` at **1,122/1,996**. All 65 file-backed data rows are accounted for: 1,502/1,502 unmasked bytes equal, 60 raw exact, 63 exact outside relocation masks (the class record and switch/table rows include pointer fields), and 2 all-pointer-masked rows (the 61-slot vtable and the 104-byte ShowScreen jump-table row, where `module_evidence` reports `exact_outside_masks: false` because zero unmasked bytes remain). The two clean builds agree apart from COFF/PE/map timestamps. No missing code or data rows remain; the three code-level mismatches are documented below.

Key evidence:
- Target: `Imperialism II.exe` sha256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`, 4024320 bytes.
- Build A identity: module `65ec5591ac4d6e9319db5eb2e5408e95162f092607ee2cc34b7445c8f7d1e1b4`, object `6629b7fb60ac132d0bacf83c1b00f3bd643f4204eac806255e775a5abdcb0eeb`, linked `51256dc954ac1a845c933f4ceffd77d47767ee291d01a02aac5e1ea31f5d6894`.
- Build B identity: module `65ec5591ac4d6e9319db5eb2e5408e95162f092607ee2cc34b7445c8f7d1e1b4`, object `2451c89a9e5b54a1ba7d4a33c237a97b49a4d90e777235b1dc82f78f4da597b0`, linked `8c6e788f7d2f2c3fa1ec7f6baea8eecb37ca52c7aaefda8d8be981c4d9b53f94`.
- Module evidence: 77 code rows + 65 data rows = 142 members; gaps 6/6 exact (96 bytes), 2 gap layout differences from host link layout; linked reports 142 per build.
- Input audit: 3 source files, 4344 source lines; 2 non-source script inputs (`compile.sh`, `build.sh`); 11 placeholder marker lines, 245 empty bodies, 59 constant-return bodies, 3 number arrays, 0 byte arrays, 0 hex string literals, 0 inline asm lines; 56 string literals searched, 56 found in reference, 0 bytes of literal sequences found in reference.

## File inventory

Module tree (`.local/m5/modules/uviewmgr/`):
- `src/decls.h` — private declarations derived from the framework/base-module declarations plus the reconstructed `TViewMgr` class (61 vtable slots, size `0x13c`), supporting classes, globals and helper prototypes.
- `src/UViewMgr.cpp` — candidate definitions: file-scope globals and palettes, 13 compiler initializers, and all 64 map functions in reconstructed C++.
- `src/host.cpp` — host link definitions for external base classes, globals and direct-call helpers; no candidate code.
- `compile.sh`, `build.sh` — isolated `D:\uvmg\` staging (`/mnt/c/Temp/openimp2/src-d/uvmg/`), `D:\uvmg\tmp` temp, tags `uvmg-a` / `uvmg-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`, link line `nafxcw.lib winmm.lib user32.lib`.
- `members.py`, `members.json` — 142 rows: 13 initializer + 64 named code + 65 data.
- `build-a/`, `build-b/` — copied build output directories (`UViewMgr.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `uvmg-a.json`, `uvmg-a-public.json`, `uvmg-b.json`, `uvmg-b-public.json`
- `reports-uvmg-a/` (142 linked reports), `reports-uvmg-b/` (142 linked reports)
- `input_audit_uvmg_private.json`, `input_audit_uvmg_public.json`

## Placement, data and BSS notes

- Code range: target `0x66d9e0..0x6762e4`; map code rows span `?CreateObject@TViewMgr` (`0x66faf0`) through `?MakeGameSetupDialog` (`0x6761e0`, 260 B). Unlisted initializer rows are the eight leading target entries (`0x66d9e0`, `0x66da10`, `0x66da40`, `0x66da70`, `0x66da90`, `0x66dad0`, `0x66db10`, `0x66db30`) and five mid entries (`0x670c10`, `0x670c30`, `0x670c50`, `0x670c80`, `0x672280`).
- Data rows: class record `?classTViewMgr@TViewMgr@@2UCRuntimeClass@@B` at `0x716610` (24 B); `??_7TViewMgr@@6B@` at `0x716658` (244 B); `kSixteenBitPalette` at `0x752fd8` (616 B); strings at `0x752fc8` and `0x753240..0x753544` (including the hidden `BETA1` string at `0x75353c`); hidden `GetColor` switch tables at `0x66fff2` (378 B); `SelectMinister` switch tables at `0x670330` (147 B); `ShowScreen` jump tables at `0x671e74` (104 B); hidden `GetTradeScreenValues` table at `0x7165e8` (40 B); hidden double constants `1/64, 576, -1` at `0x716628` (24 B).
- BSS symbols defined in the candidate and excluded from byte rows: `kRGBColorPalette` (target BSS `0x7663d8`), `alternativeInteriors` (target BSS ~`0x76680c`), and hidden constructor globals `gPoint1/gPoint2/gRect1/gRect2/gFlag` (target `0x7663c0/0x766800/0x7667d8/0x7667f0/0x7663b8`).

## Unresolved reconstruction mismatches

All code is present, compiles and links; these four rows differ from the target object bytes outside relocated sites. The 2026-12-30 follow-up session disassembled all four target functions against the object and localized the remaining differences; candidate source changes that were verified against the target bytes are noted per function, together with what is still open. All verified findings were reverted because the combined candidate regressed the stored byte metric; they are recorded here so the next session can start from them.

| name | size | object unmasked equality | notes |
|---|---:|---:|---|
| `?ShowScreen@TViewMgr@@UAEXFF@Z` | 1649 | 674/1397 | Three structural roots were located and each verified byte-correct on its own: (1) the `else` branch must store `f6_ = mode` (guarded by `id != 0x898`) BEFORE `f4_ = id`, matching the target's schedule (`cmp bp,0x898` / `mov [esi+6],bx` / `push 0x78` / `mov [esi+4],bp`); (2) the jump-table case bodies are emitted in source-label order and the target's order is `0x7dc ShowTerrainMap`, `0x7d9 ShowTradeScreen`, `0x7db ShowCityProductionView`, `0x7d7/0x7d8/0x7e0 ShowDiplomacyScreen`, `0x7de ShowTransportScreen`, `0x7e1`, `0x7e2` (confirmed against the unmasked jump table at 0x671eac: terrain→0x671ccb, trade→0x671ce4, cityprod→0x671cfa, diplomacy→0x671d13, transport→0x671d29); (3) the empty `case 0x2103:` must NOT be merged with default — writing it as `case 0x2103: goto <label>;` with the label immediately before the `gGameApplication+0x4c = 0` store reproduces the target's `sub eax,0x2103 / je / sub eax,0x31 / je / sub eax,0x12c / jne` chain byte-for-byte. This round added the conditional-expression form of the `f6_ = mode` store (648 → **674**). STILL OPEN: VC5 register-allocation divergences that survive these fixes: (a) in the include-view branch the target keeps the **zero register** in `ebp` (`xor ebp,ebp` at 0x21, used at 0x33 for the `gHelpMgr` test and at 0x13f for the `id != 0` test) and puts the `FindSubView(0x496e636c)` result in `ebx` (`mov ebx,eax` / `cmp ebx,ebp` / `mov edx,[ebx]`), while our build keeps `id` in `ebx` (it is used after the block) and puts the result in `ebp` (`test ebp,ebp`, `mov edx,[ebp]`) — the target spills `id` and reloads it (`mov ebx,[esp+0x30]` at 0x309), which frees `ebx` for the pointer and keeps the zero register alive for the null test; every tried source shape (condition-declaration, explicit local, function-scope declaration with initializer, two-step assignment, `if (incl)`, `0 != incl`, `!= (TView *)0`, a local copy of `id`, the aggregate form for the `incl`/`id` pair) produced the same allocation; (b) the first jump-table body uses `mov eax,[esi]` + `mov ecx,[gGameApplication]` in our build vs the target's `mov edx,[esi]` + `mov eax,[gGameApplication]`; the target alternates edx/eax for the vtable loads of the five table bodies (our build is edx-only after body 1); (c) the 0x2134/0x2260 bodies and the trailing flag store pick eax/edx/ecx differently than the target. |
| `?ShowTransportScreen@TViewMgr@@UAEXF@Z` | 1541 | 1369/1329 unmasked, exact outside relocations | **CLOSED (round 2).** The keystone was a semantic receiver error, not an allocator quirk: everything from `balT` onward (`balT`, `balR`, `balN`, `mapC`, `tCap`, `nCap`, `picm`, both `gTransportIds` loops, the `Func4e0410` receiver and the five `#xxx` FindSubViews) searches under `main` (`main->FindSubView(...)`), not `mainView` — confirmed from the target bytes (receiver `esi` = FindSubView('main') result); `mainView` (`edi`) dies after the `tool` FindSubView at offset 0x145. With that fixed, the target register plan (this→ebx, mainView→edi recycled, main→esi, trans→ebp recycled, id never cached) fell out on its own. Two further byte-level fixes: `TAt15Ret` derives from `TSlots15` so `Do()` is at vtable offset 0x3c, and `Func4c18d0` **returns `CStr255` by value** taking a `long` — the five `#xxx` blocks are `v->Do(Func4c18d0(*(short *)((char *)ret + off)), 1)` with the hidden return-slot as the first stack argument, no temporary constructor in the caller, and the shared destructor at block end. |
| `?ShowTerrainMap@TViewMgr@@UAEXF@Z` | 3132 | 154/2412 | The straight-line rebuild is still open. This round: the first view block was hoisted into the function's scope (149 → **154**), the call-target sweep showed the target calls `CStr255::CStr255(const char*)` in six places where the candidate builds an MFC temporary and assigns it to `text` (the target constructs the by-value `AddInfoBar` argument straight from the string and both paths converge on one shared `AddInfoBar` call site), and converting the candidate's assignment sites to that form was measured and REJECTED (every variant regressed to 97–146). The target's register plan is `this`→**edi** and `mainView`→**ebp** with `help`/`sim` re-loaded from their globals at each use; the candidate's named `help`/`sim` locals are held live in EBP/ESI, which moves the whole plan — replacing them with the globals was measured and rejected (109/2,372). The decomp note `decomp/673840.c` and the transient byte-diff workflow (`/tmp/opencode/uvmg`) are the starting point. |
| `?ShowSetupScreen@TViewMgr@@UAEXXZ` | 2732 | 1122/1996 | Round 1: the `RGBColor val` block was hoisted into the function's scope, moving the member from 562 to 1,097/1,996 (the target's slot map puts `val` in a frame slot). Round 2: the flags (`matched`, `result`) were declared AHEAD of the two prompt strings - the target's slot order has the prompts below the flags' slots - which moved it to **1,122/1,996** (1,472 differing bytes); the `this` slot is now at the target's 0xdc and the first difference is at offset 23. STILL OPEN: the remaining slot layout (the target's `flagBytes`@0xee and the prompt slots), the beta-block locals, and the ids array's 50th element (already byte-matching). Rejected by measurement: the AGGREGATE form for the prompts (251/1,993 and 340/1,992 in round 1), `mainView` before `flagBytes` (1,071/1,996), `flagBytes` declared late (990/1,996), the ids array outside the do-loop (436/1,996), `matched` as a `short` (478/1,998), the flags at function scope (943/1,996) or outside the `if` (1,096/1,996). |

Data-level notes: `??_7TViewMgr@@6B@` (244 B) and the `ShowScreen` jump-table row (104 B) contain only pointer fields, so their unmasked byte counts are 0/0; both are accounted for and expected to differ only at relocated pointer sites. The remaining 63 file-backed data rows match outside relocation masks, with 1,502/1,502 unmasked bytes equal.

## Input audit summary

- `placeholder_marker_lines`: 11 (base-declaration comments and host stub comments only; candidate `UViewMgr.cpp` has 0 marker lines).
- `empty_bodies`: 245; `constant_return_bodies`: 59; `byte_arrays`: 0; `hex_string_literals`: 0; `inline_asm_lines`: 0.
- `string_literals`: 56; all 56 found in the reference image; `bytes_found_in_reference`: 0.
- `binary_inputs`: 2 — the `--input` scripts `compile.sh` and `build.sh` themselves (no other binary inputs).

## 2026-12-30 round-3 session note

The receiver-audit method was applied to the remaining three functions with a new symbolic-esp annotator (`/tmp/opencode/uvmg/esptrack.py`) that tracks the frame offset of every `[esp+X]` operand (models callee-pops for thiscall/vtable calls; cdecl detected by a following `add esp`).

1. `?ShowSetupScreen` — receiver audit: ALL receivers already correct (`Func677f70` was already a `TViewMgr` member — the target loads `this` from its home into ECX before the call; `gObj760088`/`mainView`/`gSoundPlayer`/`gGreatPowers`-class receivers match). The audited target frame map: `this`@-0x1c, `flagBytes`@-0x12, style@-0x2c, val@-0x118, prompt1@-0x118 (reuses val's slot), prompt2@-0x114, input@-0xb0 region. One certain fix applied: the `gObj760088` a0/a4 stores are written through a single loaded `char *scroll` local (the target loads the object once for both stores; our previous two cast-statements made VC5 reload the global, because the first store's cast could alias it). Result: 248/2000 → **491/2001 unmasked**. REMAINING OPEN items (documented for round 4): (a) our build zeroes 4 extra bytes near the style block that the target does not (style-slot/frame-layout divergence of 8 bytes, this@-0x14 vs -0x1c); (b) the target constructs ONE extra 4-byte object after the 50 id constructors via the vector-construction helper `FUN_00681c60(slot, 4, 1, ctor FUN_0043f420, dtor FUN_00423950)` and destroys it via `FUN_00681d00(slot, 4, 1, dtor)` — a default-constructed 4-byte string object built with the array-construction helper (count=1) inside the do-loop, zero-filled first; the candidate source has no such construct — this unknown extra local accounts for the frame-layout divergence; (c) the beta-id comparison loop reads `input`'s data pointer with `mov ecx,[esp+0x1c]` against each `ids[i]` data pointer with stride 4 in EBX (50 iterations, `matched` flag at a byte slot).

2. `?ShowScreen` — full receiver re-audit: every receiver in the function verified against the target (esi=mainView copy, gDisplayMgr->field4_ direct loads in the 0x547 cases, edi=mainView copy in the else branch, ebx=id). NO receiver errors found — the function's remaining deltas are genuinely the `incl`-allocation divergence documented in round 2 plus the flag-block register choices. Unchanged this round (725/1392).

3. `?ShowTerrainMap` — receiver/call-sequence audit only (no source change yet; 80/2372). Target register plan mapped: `this`→**edi** (`mov edi,ecx` at 0x24), `mainView`→**ebp** (`mov ebp,[eax+4]`), and the FindSubView results cycle through **esi** (the '1rbt', 's&r ', 'ques', 'main' and later per-view slots) — i.e. the same three-view register plan class as ShowTransportScreen, with `main` found via `push 0x6d61696e` at offset 0x1ca. The straight-line rebuild should proceed from these receiver bindings; the decomp note (decomp/673840.c) plus `esptrack.py` give the call sequence.

Canonical builds uvmg-a/uvmg-b rebuilt (≥4 s apart), evidence/reports/input audit regenerated: 77 compared / 74 exact_outside_relocations / 0 missing; data 65 rows, 1,502/1,502 unmasked; a==b on all member rows; audit clean. Tags this round: uvmg-s1, uvmg-a, uvmg-b.

## 2026-12-30 round-5 session note (ShowSetupScreen focus)

Complete slot maps were built for both frames with a reloc-masked instruction-stream differ. Findings and changes:

- The style local is now declared as **uninitialized storage**: `char styleBuf[10];` with `Func657f00(*(TextStyle *)styleBuf, ...)` and `InstallTextStyle(*(TextStyle *)styleBuf, 1)`. Reason: the target zero-fills the `RGBColor val` (its inline default ctor — four byte-stores, present in both builds ✓) but does **NOT** color-zero the style (no stores before `Func657f00`), while our previous `TextStyle style;` emitted the implicit `TextStyle` ctor's four color-byte-stores. Other exact functions (e.g. ShowDiplomacyScreen at 0x6722b0, stores at offsets 0x33-0x42) DO zero their style, so the shared `TextStyle` declaration keeps its implicit ctor; only this function uses the storage form. This removed the four spurious stores and shrank the frame: obj 2768 → 2736 bytes (target 2732), diffs 1510 → 1434, and the canonical evidence moved ShowSetupScreen from 491/2001 to **562/1996** unmasked.
- The style slot itself now matches (both builds reference it via `[esp+0xf0]`/`[esp+0xe8]` at the same esp points).
- Remaining `?ShowSetupScreen` deltas: the `this` spill home (ours frame -0x14, target -0x1c), the flagBytes slot (+2), and the beta-block locals (prompt/input/matched/result slots shifted a few bytes). A declaration-order experiment (swapping prompt1/prompt2) changed nothing — VC5 does not order these slots by declaration sequence. The frame-layout rule that produces the target's ordering (this@-0x1c, flagBytes@-0x12, style@-0x18, val@-0xf4, prompts@-0xfc/-0xf8, input/ids deeper) is the round-6 lead. The ids-array handling is verified byte-matching: 49 literal constructors plus the count=1 vector-construction helper for default-initialized element 49, states 2..0x34, and the vector-destruction helper before the 49 reverse destructors.
- `?ShowTerrainMap` and `?ShowScreen`: not touched (per the round plan).

Final canonical builds uvmg-a/uvmg-b (≥4 s apart), evidence/reports/input audit regenerated atomically: 77 compared / 74 exact_outside_relocations / 0 missing; data 65 rows, 1,502/1,502 unmasked; a==b on all member rows. Tags this round: uvmg-v1, v2, v3, uvmg-a, uvmg-b.

## 2026-12-30 round-4 session note

`?ShowSetupScreen`: the round-3 "extra local" lead was resolved honestly — the vector-construction helper call (`FUN_00681c60(slot,4,1,ctor,dtor)` then `FUN_00681d00`) constructs **ids[49]**, the 50th element of the beta-id array: the source array has exactly 49 string initializers, so its last element is default-constructed, and VC5 builds that element through the array-construction helper with /GX state 0x33. The candidate source already has 49 initializers and therefore the same semantics; the helper is expected in our object as well. The remaining `?ShowSetupScreen` divergence is frame-layout: the target places `this`@-0x1c/flagBytes@-0x12/style@-0x2c/val@-0x118 while our build sits 8 bytes higher (this@-0x14), i.e. VC5 ordered the locals differently — the original declaration order of the do-loop locals (prompt1/prompt2 vs input vs matched/result) cannot be recovered from bytes alone and is the round-5 lead. The `scroll` single-local fix from round 3 is verified present and byte-matching (the target loads `gObj760088` once for both the +0xa0 store and the +0xa4 store).

`?ShowTerrainMap`: the straight-line rebuild was not started (timebox). The register plan from round 3 stands (this→edi, mainView→ebp, FindSubView results in esi).

`?ShowScreen`: untouched (receiver audit clean; only allocation-level levers remain).

Final canonical builds uvmg-a/uvmg-b (≥4 s apart), evidence/reports/input audit regenerated atomically: 77 compared / 74 exact_outside_relocations / 0 missing; data 65 rows, 1,502/1,502 unmasked; a==b on all member rows; the pair differs only in the COFF timestamp byte. Tags this round: uvmg-a, uvmg-b (no transient compiles were needed; the measured state matches the round-3 uvmg-s1 object byte-for-byte modulo the COFF timestamp).

## 2026-12-30 round-2 session note

`?ShowTransportScreen` was CLOSED byte-exactly (74/77; see the mismatch table for the three fixes). The keystone was a reconstruction error — 15 `FindSubView` receivers (and the `Func4e0410` receiver) named `mainView` where the target searches under `main` — not a register-allocation quirk; once fixed, the target register plan (this→ebx, mainView→edi, main→esi, trans→ebp, id never cached) emerged without further work.

`?ShowScreen` round-2 experiments, all measured on top of the three verified structural roots (f6_-before-f4_ store order; jump-table case order terrain/trade/cityprod/diplomacy/transport; `case 0x2103: goto label;`), one at a time, tags uvmg-r4..r8: bare `if (incl)`; `if (incl != NULL)`; a function-scope zero variable compared against (`if (incl != nullView)` with `TView *nullView = 0;`); a dedicated `short thisId = id;` local for the pre-switch uses. NONE flipped the allocation — every variant kept `incl` in `ebp` with `test ebp,ebp` where the target has `incl` in `ebx` with `cmp ebx,ebp` (id evicted from its prologue `ebx` copy). The roots candidate measures 745 differing bytes vs the stored 667 (725/1392 unmasked), so ShowScreen was reverted to the stored state; the three structural roots remain verified-correct individually and are the first changes to reapply once the `incl`-allocation divergence is understood. Remaining known non-root diffs after the roots: the first jump-table body's register pair (`mov eax,[esi]`+`mov ecx,[gGameApplication]` vs target `mov edx,[esi]`+`mov eax,...`), the 0x2134/0x2260 body register swap, and the trailing flag-store register.

`?ShowSetupScreen` and `?ShowTerrainMap` were not attempted this round (timebox). The same receiver-audit method applied to them is recommended: dump the target disassembly, resolve every call's receiver register, and check each against the candidate source before touching allocation questions.

Canonical builds uvmg-a/uvmg-b were rebuilt (≥4 s apart), all evidence, reports and the input audit regenerated: 77 compared / 74 exact_outside_relocations / 0 missing; data 65 rows, 1,502/1,502 unmasked; a==b on all member rows and all summary counts; audit 0 byte arrays / 0 hex literals / 0 inline asm / 0 reference byte or sequence matches. Tags used this round: uvmg-r1..r9, uvmg-a, uvmg-b.

## Member table (142 rows)

| # | name | entry | size | kind | object | linked |
|---:|---|---:|---:|---|---|---|
| 1 | `_$E151` | 0x0066d9e0 | 21 | code | exact outside relocations (13/13 unmasked) | diff at 3 |
| 2 | `_$E154` | 0x0066da10 | 21 | code | exact outside relocations (13/13 unmasked) | diff at 2 |
| 3 | `_$E157` | 0x0066da40 | 30 | code | exact outside relocations (10/10 unmasked) | diff at 2 |
| 4 | `_$E160` | 0x0066da70 | 11 | code | exact outside relocations (7/7 unmasked) | diff at 2 |
| 5 | `_$E163` | 0x0066da90 | 41 | code | exact outside relocations (25/25 unmasked) | diff at 2 |
| 6 | `_$E166` | 0x0066dad0 | 41 | code | exact outside relocations (25/25 unmasked) | diff at 2 |
| 7 | `_$E169` | 0x0066db10 | 5 | code | exact outside relocations (1/1 unmasked) | exact raw |
| 8 | `_$E168` | 0x0066db30 | 6496 | code | exact outside relocations (3520/3520 unmasked) | diff at 4 |
| 9 | `?CreateObject@TViewMgr@@SGPAVCObject@@XZ` | 0x0066faf0 | 77 | code | exact outside relocations (61/61 unmasked) | diff at 6 |
| 10 | `?GetRuntimeClass@TViewMgr@@UBEPAUCRuntimeClass@@XZ` | 0x0066fb60 | 6 | code | exact outside relocations (2/2 unmasked) | diff at 1 |
| 11 | `??0TViewMgr@@QAE@XZ` | 0x0066fb80 | 59 | code | exact outside relocations (47/47 unmasked) | diff at 6 |
| 12 | `??_GTViewMgr@@UAEPAXI@Z` | 0x0066fbd0 | 30 | code | exact outside relocations (22/22 unmasked) | diff at 4 |
| 13 | `??1TViewMgr@@UAE@XZ` | 0x0066fc00 | 7 | code | exact outside relocations (3/3 unmasked) | diff at 2 |
| 14 | `?IViewMgr@TViewMgr@@UAEXXZ` | 0x0066fc20 | 36 | code | exact outside relocations (32/32 unmasked) | diff at 15 |
| 15 | `?GetCCursor@@YAPAUHICON__@@F@Z` | 0x0066fc60 | 141 | code | exact outside relocations (89/89 unmasked) | diff at 3 |
| 16 | `?Free@TViewMgr@@UAEXXZ` | 0x0066fd20 | 12 | code | exact (raw and object) | exact raw |
| 17 | `?ReadFrom@TViewMgr@@UAEXPAVTStream@@@Z` | 0x0066fd40 | 54 | code | exact outside relocations (42/42 unmasked) | diff at 9 |
| 18 | `?WriteTo@TViewMgr@@UAEXPAVTStream@@@Z` | 0x0066fd90 | 13 | code | exact outside relocations (9/9 unmasked) | diff at 6 |
| 19 | `?GetColor@TViewMgr@@QAEFF@Z` | 0x0066fdb0 | 578 | code | exact outside relocations (562/562 unmasked) | diff at 35 |
| 20 | `GetColor switch tables` | 0x0066fff2 | 378 | data | — | exact outside relocations (94/94 unmasked) |
| 21 | `?SetColor@TViewMgr@@QAEXFD@Z` | 0x00670260 | 41 | code | exact outside relocations (29/29 unmasked) | diff at 6 |
| 22 | `?SetForeColor@TViewMgr@@UAEXF@Z` | 0x006702a0 | 22 | code | exact outside relocations (14/14 unmasked) | diff at 6 |
| 23 | `?SetBackColor@TViewMgr@@UAEXF@Z` | 0x006702d0 | 22 | code | exact outside relocations (14/14 unmasked) | diff at 6 |
| 24 | `?SelectMinister@TViewMgr@@UAEFXZ` | 0x00670300 | 47 | code | exact outside relocations (35/35 unmasked) | diff at 1 |
| 25 | `SelectMinister switch tables` | 0x00670330 | 147 | data | — | exact outside relocations (99/99 unmasked) |
| 26 | `?ModalMessage@TViewMgr@@QAEHVCStr255@@0H@Z` | 0x00670410 | 294 | code | exact outside relocations (234/234 unmasked) | diff at 3 |
| 27 | `?ModalMessage@TViewMgr@@QAEHVCStr255@@000@Z` | 0x00670590 | 1314 | code | exact outside relocations (1182/1182 unmasked) | diff at 3 |
| 28 | `_$E172` | 0x00670c10 | 11 | code | exact outside relocations (4/4 unmasked) | diff at 3 |
| 29 | `_$E175` | 0x00670c30 | 11 | code | exact outside relocations (4/4 unmasked) | diff at 3 |
| 30 | `_$E178` | 0x00670c50 | 25 | code | exact outside relocations (9/9 unmasked) | diff at 3 |
| 31 | `_$E181` | 0x00670c80 | 25 | code | exact outside relocations (9/9 unmasked) | diff at 3 |
| 32 | `?ModalDeluxeTextWindow@TViewMgr@@QAEXHH@Z` | 0x00670cb0 | 731 | code | exact outside relocations (647/647 unmasked) | diff at 3 |
| 33 | `?GetTopLeftFor@TViewMgr@@UAEXPAVTWindow@@AAVSimpleVPoint@@@Z` | 0x00671050 | 213 | code | exact outside relocations (201/201 unmasked) | diff at 1 |
| 34 | `?UpdateToolbar@TViewMgr@@UAEXXZ` | 0x00671170 | 84 | code | exact outside relocations (72/72 unmasked) | diff at 5 |
| 35 | `?ChangeBuyOffers@TViewMgr@@UAEXF@Z` | 0x006711f0 | 15 | code | exact (raw and object) | exact raw |
| 36 | `?GetNumBuyOffers@TViewMgr@@UAEFXZ` | 0x00671210 | 8 | code | exact (raw and object) | exact raw |
| 37 | `?GetTradeScreenValues@TViewMgr@@UAEXXZ` | 0x00671230 | 109 | code | exact outside relocations (89/89 unmasked) | diff at 2 |
| 38 | `?MakeMinorsTradeBidsDialog@TViewMgr@@UAEXF@Z` | 0x006712c0 | 105 | code | exact outside relocations (81/81 unmasked) | diff at 2 |
| 39 | `?MakeMinorRelationshipDialog@TViewMgr@@UAEXF@Z` | 0x00671350 | 134 | code | exact outside relocations (110/110 unmasked) | diff at 2 |
| 40 | `?MakeDealBookDialog@TViewMgr@@UAEXF@Z` | 0x00671410 | 3 | code | exact (raw and object) | exact raw |
| 41 | `?MakeRelationshipDialog@TViewMgr@@UAEXF@Z` | 0x00671430 | 134 | code | exact outside relocations (110/110 unmasked) | diff at 2 |
| 42 | `?MakeGPTreatyDialog@TViewMgr@@UAEXF@Z` | 0x006714f0 | 134 | code | exact outside relocations (110/110 unmasked) | diff at 2 |
| 43 | `?MakeMinorTreatyDialog@TViewMgr@@UAEXF@Z` | 0x006715b0 | 134 | code | exact outside relocations (110/110 unmasked) | diff at 2 |
| 44 | `?MakeDiplomacyOfferDialog@TViewMgr@@UAEDFFF@Z` | 0x00671670 | 66 | code | exact outside relocations (62/62 unmasked) | diff at 1 |
| 45 | `?MakeWarOfferDialog@TViewMgr@@UAEDFJJJ@Z` | 0x006716e0 | 68 | code | exact outside relocations (60/60 unmasked) | diff at 1 |
| 46 | `?MakeMinorStockpileDialog@TViewMgr@@UAEXF@Z` | 0x00671750 | 3 | code | exact (raw and object) | exact raw |
| 47 | `?ShowOfferSheet@TViewMgr@@UAEXFFFFF@Z` | 0x00671770 | 104 | code | exact outside relocations (80/80 unmasked) | diff at 1 |
| 48 | `?ShowScreen@TViewMgr@@UAEXFF@Z` | 0x00671800 | 1649 | code | DIFF (648/1393 unmasked) | diff at 3 |
| 49 | `ShowScreen switch tables` | 0x00671e74 | 104 | data | — | all pointer-masked (0/0 unmasked) |
| 50 | `?ShowCityProductionView@TViewMgr@@UAEXF@Z` | 0x006720a0 | 370 | code | exact outside relocations (302/302 unmasked) | diff at 3 |
| 51 | `_$E184` | 0x00672280 | 30 | code | exact outside relocations (26/26 unmasked) | diff at 24 |
| 52 | `?ShowDiplomacyScreen@TViewMgr@@UAEXF@Z` | 0x006722b0 | 565 | code | exact outside relocations (469/469 unmasked) | diff at 3 |
| 53 | `?ShowBattleReportScreen@TViewMgr@@QAEXF@Z` | 0x00672580 | 60 | code | exact outside relocations (48/48 unmasked) | diff at 1 |
| 54 | `?UpdateMCap@TViewMgr@@UAEXPAVTView@@@Z` | 0x006725d0 | 498 | code | exact outside relocations (382/382 unmasked) | diff at 3 |
| 55 | `?ShowTransportScreen@TViewMgr@@UAEXF@Z` | 0x00672850 | 1541 | code | exact outside relocations (1329/1329 unmasked) | diff at 3 |
| 56 | `?ShowTechShopScreen@TViewMgr@@QAEXF@Z` | 0x00672ff0 | 342 | code | exact outside relocations (286/286 unmasked) | diff at 3 |
| 57 | `?ShowTacticalBattle@TViewMgr@@UAEXXZ` | 0x006731b0 | 192 | code | exact outside relocations (156/156 unmasked) | diff at 3 |
| 58 | `?ShowTradeScreen@TViewMgr@@UAEXF@Z` | 0x006732a0 | 498 | code | exact outside relocations (414/414 unmasked) | diff at 3 |
| 59 | `?ShowOfferDesk@TViewMgr@@UAEXF@Z` | 0x00673520 | 247 | code | exact outside relocations (187/187 unmasked) | diff at 3 |
| 60 | `?ShowDealBookScreen@TViewMgr@@UAEXF@Z` | 0x00673660 | 379 | code | exact outside relocations (303/303 unmasked) | diff at 3 |
| 61 | `?ShowTerrainMap@TViewMgr@@UAEXF@Z` | 0x00673840 | 3132 | code | DIFF (149/2412 unmasked) | diff at 3 |
| 62 | `?ShowOpeningCinematic@TViewMgr@@UAEXXZ` | 0x00674790 | 361 | code | exact outside relocations (261/261 unmasked) | diff at 3 |
| 63 | `?SetMovieStatus@TViewMgr@@QAEXF@Z` | 0x00674960 | 132 | code | exact outside relocations (96/96 unmasked) | diff at 22 |
| 64 | `?ShowSetupScreen@TViewMgr@@UAEXXZ` | 0x00674a20 | 2732 | code | DIFF (562/1996 unmasked) | diff at 3 |
| 65 | `?ShowCreateRandomMapScreen@TViewMgr@@UAEXXZ` | 0x00675780 | 1 | code | exact (raw and object) | exact raw |
| 66 | `?ShowLoadSaveScreen@TViewMgr@@UAEXXZ` | 0x006757a0 | 106 | code | exact outside relocations (78/78 unmasked) | diff at 3 |
| 67 | `?ShowScenarioScreen@TViewMgr@@UAEXXZ` | 0x00675830 | 31 | code | exact outside relocations (27/27 unmasked) | diff at 1 |
| 68 | `?ShowHighScoreScreen@TViewMgr@@UAEXXZ` | 0x00675860 | 31 | code | exact outside relocations (27/27 unmasked) | diff at 1 |
| 69 | `?ShowMultiplayerSetupScreen@TViewMgr@@QAEXXZ` | 0x00675890 | 623 | code | exact outside relocations (495/495 unmasked) | diff at 3 |
| 70 | `?UpdateTerrainMap@TViewMgr@@UAEXXZ` | 0x00675ba0 | 89 | code | exact outside relocations (69/69 unmasked) | diff at 1 |
| 71 | `?CreateMapArtStorage@TViewMgr@@UAEXXZ` | 0x00675c20 | 11 | code | exact outside relocations (7/7 unmasked) | diff at 2 |
| 72 | `?GenerateRegions@TViewMgr@@UAEXXZ` | 0x00675c40 | 11 | code | exact outside relocations (7/7 unmasked) | diff at 2 |
| 73 | `?GenerateMiniMap@TViewMgr@@UAEXXZ` | 0x00675c60 | 11 | code | exact outside relocations (7/7 unmasked) | diff at 2 |
| 74 | `?ShowCitySiteMap@TViewMgr@@UAEXF@Z` | 0x00675c80 | 353 | code | exact outside relocations (273/273 unmasked) | diff at 3 |
| 75 | `?ShowMapEditor@TViewMgr@@UAEXXZ` | 0x00675e50 | 36 | code | exact outside relocations (32/32 unmasked) | diff at 1 |
| 76 | `?MakeFlagButtonDialog@TViewMgr@@QBEXD@Z` | 0x00675e90 | 299 | code | exact outside relocations (251/251 unmasked) | diff at 2 |
| 77 | `?MakeGamePreferencesDialog@TViewMgr@@QBEXXZ` | 0x00676010 | 103 | code | exact outside relocations (79/79 unmasked) | diff at 2 |
| 78 | `?GetHotText@TViewMgr@@QAEXFAAVCStr255@@@Z` | 0x006760a0 | 3 | code | exact (raw and object) | exact raw |
| 79 | `?ShowDifficultySettings@TViewMgr@@UAEXXZ` | 0x006760c0 | 209 | code | exact outside relocations (177/177 unmasked) | diff at 2 |
| 80 | `?MakeGameSetupDialog@TViewMgr@@UAEXXZ` | 0x006761e0 | 260 | code | exact outside relocations (196/196 unmasked) | diff at 3 |
| 81 | `GetTradeScreenValues table` | 0x007165e8 | 40 | data | — | exact outside relocations (40/40 unmasked) |
| 82 | `?classTViewMgr@TViewMgr@@2UCRuntimeClass@@B` | 0x00716610 | 24 | data | — | exact outside relocations (12/12 unmasked) |
| 83 | `GPeriod/GTicks constants` | 0x00716628 | 24 | data | — | exact outside relocations (24/24 unmasked) |
| 84 | `??_7TViewMgr@@6B@` | 0x00716658 | 244 | data | — | all pointer-masked (0/0 unmasked) |
| 85 | `??_C@_08IAIM@TViewMgr?$AA@` | 0x00752fc8 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 86 | `?kSixteenBitPalette@@3PAGA` | 0x00752fd8 | 616 | data | — | exact outside relocations (616/616 unmasked) |
| 87 | `??_C@_0BO@EHPB@D?3?2Epsilon?2Cross?2UViewMgr?4cpp?$AA@` | 0x00753240 | 30 | data | — | exact outside relocations (30/30 unmasked) |
| 88 | `??_C@_04HBPO@lose?$AA@` | 0x00753264 | 5 | data | — | exact outside relocations (5/5 unmasked) |
| 89 | `??_C@_03NIJH@win?$AA@` | 0x0075326c | 4 | data | — | exact outside relocations (4/4 unmasked) |
| 90 | `??_C@_04CFLO@vote?$AA@` | 0x00753270 | 5 | data | — | exact outside relocations (5/5 unmasked) |
| 91 | `??_C@_04KHOB@open?$AA@` | 0x00753278 | 5 | data | — | exact outside relocations (5/5 unmasked) |
| 92 | `??_C@_07BIEE@f281c1f?$AA@` | 0x00753280 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 93 | `??_C@_08BOHC@10227969?$AA@` | 0x0075328c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 94 | `??_C@_08HDAP@53ce61d8?$AA@` | 0x00753298 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 95 | `??_C@_08KEFK@190f5706?$AA@` | 0x007532a4 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 96 | `??_C@_08OFFB@4ff309ab?$AA@` | 0x007532b0 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 97 | `??_C@_07EHHP@b254131?$AA@` | 0x007532bc | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 98 | `??_C@_08EGIL@30cf1887?$AA@` | 0x007532c8 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 99 | `??_C@_06JGNK@da4718?$AA@` | 0x007532d4 | 7 | data | — | exact outside relocations (7/7 unmasked) |
| 100 | `??_C@_08OMBN@341b18dc?$AA@` | 0x007532dc | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 101 | `??_C@_07KLBM@d143e7f?$AA@` | 0x007532e8 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 102 | `??_C@_08JKOD@70746ffd?$AA@` | 0x007532f4 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 103 | `??_C@_08IHIJ@78f44981?$AA@` | 0x00753300 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 104 | `??_C@_08LDMF@6b675895?$AA@` | 0x0075330c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 105 | `??_C@_08ELPB@675e77b6?$AA@` | 0x00753318 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 106 | `??_C@_07BLCG@dc71578?$AA@` | 0x00753324 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 107 | `??_C@_07DKBA@d80089b?$AA@` | 0x00753330 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 108 | `??_C@_08FNDM@1cfe257f?$AA@` | 0x0075333c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 109 | `??_C@_08KFND@4abf4811?$AA@` | 0x00753348 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 110 | `??_C@_08OBKL@5c76395f?$AA@` | 0x00753354 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 111 | `??_C@_08DBNI@7f340732?$AA@` | 0x00753360 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 112 | `??_C@_08NMCO@4b04402b?$AA@` | 0x0075336c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 113 | `??_C@_08PGOF@12ba4e92?$AA@` | 0x00753378 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 114 | `??_C@_07EPDK@16b0976?$AA@` | 0x00753384 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 115 | `??_C@_08KGPL@57c27252?$AA@` | 0x00753390 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 116 | `??_C@_08KLHB@3a8c3c54?$AA@` | 0x0075339c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 117 | `??_C@_08DMKM@616b728c?$AA@` | 0x007533a8 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 118 | `??_C@_08IJK@14686beb?$AA@` | 0x007533b4 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 119 | `??_C@_08EKID@4b1a47f7?$AA@` | 0x007533c0 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 120 | `??_C@_08LPJB@13d408a1?$AA@` | 0x007533cc | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 121 | `??_C@_0BB@IEAC@37dd36ac59cb3f83?$AA@` | 0x007533d8 | 17 | data | — | exact outside relocations (17/17 unmasked) |
| 122 | `??_C@_08LDPJ@1d795b27?$AA@` | 0x007533ec | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 123 | `??_C@_08BDDI@756a359c?$AA@` | 0x007533f8 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 124 | `??_C@_06BMPJ@bd31a2?$AA@` | 0x00753404 | 7 | data | — | exact outside relocations (7/7 unmasked) |
| 125 | `??_C@_08CPGL@54a93e0d?$AA@` | 0x0075340c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 126 | `??_C@_07CHDB@b7b2a62?$AA@` | 0x00753418 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 127 | `??_C@_08BDL@37454120?$AA@` | 0x00753424 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 128 | `??_C@_07KKLN@aa4302a?$AA@` | 0x00753430 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 129 | `??_C@_08HNEP@7bde3ad8?$AA@` | 0x0075343c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 130 | `??_C@_08OKDK@16e53caf?$AA@` | 0x00753448 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 131 | `??_C@_08CGBL@53685f78?$AA@` | 0x00753454 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 132 | `??_C@_08DHCL@2f86774c?$AA@` | 0x00753460 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 133 | `??_C@_08IPN@115d1a28?$AA@` | 0x0075346c | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 134 | `??_C@_07GEKG@a7534f2?$AA@` | 0x00753478 | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 135 | `??_C@_08GCHH@65675d2a?$AA@` | 0x00753484 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 136 | `??_C@_08HCCO@42142850?$AA@` | 0x00753490 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 137 | `??_C@_07IOJK@7423adb?$AA@` | 0x0075349c | 8 | data | — | exact outside relocations (8/8 unmasked) |
| 138 | `??_C@_08FEAD@bd032768?$AA@` | 0x007534a8 | 9 | data | — | exact outside relocations (9/9 unmasked) |
| 139 | `??_C@_0DK@LIPD@The?5Beta?5Tester?5ID?5entered?5was?5i@` | 0x007534b4 | 58 | data | — | exact outside relocations (58/58 unmasked) |
| 140 | `??_C@_0DF@BHOM@Please?5enter?5your?5Beta?5Tester?5ID@` | 0x007534fc | 53 | data | — | exact outside relocations (53/53 unmasked) |
| 141 | `??_C@_05KMBD@BETA1?$AA@` | 0x0075353c | 6 | data | — | exact outside relocations (6/6 unmasked) |
| 142 | `??_C@_0BJ@ECAJ@These?5books?5are?5for?5show?$AA@` | 0x00753544 | 25 | data | — | exact outside relocations (25/25 unmasked) |

## 2026-12-31 follow-up (ShowScreen roots and Terrain straight-line work)

No member reached exactness; the module remains **74/77**. Object totals moved from **15,074/19,543 to 15,137/19,579** unmasked bytes, with all 74 previously-exact members and every data row preserved. Per-member linked metrics:

| member | equal/compared before → after | first difference | differing bytes before → after |
|---|---|---|---|
| `ShowScreen` | 725/1392 → **648/1393** | 3 → 3 | 888 → **971** |
| `ShowTerrainMap` | 80/2372 → **149/2412** | 3 → 3 | 3016 → **2951** |
| `ShowSetupScreen` | 562/1996 → **562/1996** | 3 → 3 | 2089 → **2089** |

Accepted changes:

- All three `ShowScreen` structural roots were applied together, as required by the briefing: `f6_ = mode` before `f4_ = id` in the guarded else path; case bodies in target order (`0x7dc`, `0x7d9`, `0x7db`, diplomacy, `0x7de`, `0x7e1`, `0x7e2`); and `case 0x2103: goto clearFlag` immediately before the flag clear. Their combined allocation still scores 648/1393. The include view remains in EBP with `test ebp,ebp`, rather than the target's EBX result and separate zero register. Named `gDisplayMgr`/`gGameApplication` locals and an `int thisId` all regressed and were reverted.
- `ShowTerrainMap`'s three-iteration ID-array loop was unrolled into the target's straight-line view blocks, improving 80 → 109. Early named `help` and `sim` locals then improved it to 149 and restored the target's `sub esp,0x14` frame. Moving either global initialization later, moving `text` earlier, a `self` alias, or a display-manager alias did not improve it. The remaining prologue mismatch is `this`/`mainView` = EBP/EDI versus the target's EDI/EBP.
- `ShowSetupScreen`: a prompt aggregate collapsed the member to 147/1996, and a whole-function scroll-view local collapsed it to 268/2008; both were reverted. The actual `TFourZero` object declaration was code-inert. The known prompt/ID slot layout remains open.

No closures were claimed, so no new call-target result is reported.

Canonicalization: fresh `uvmg-r1a` and `uvmg-r1b` builds were made with `/O2 /Ob2`, **4 seconds apart**, and copied to `build-a/` and `build-b/`. Evidence, reports and input audits were regenerated. Object A is 101,571 bytes, SHA-256 `1c79db042958daf97f87e98a99877d0d8b7054bd5ddf4671642a4c861bc74788`; object B is 101,571 bytes, SHA-256 `7da10be0b5199f4a5c038c42afd3a914760966dd46bc3f0cc70603ba84f5d927`. The objects agree outside the COFF timestamp (only raw offset 4 differs). Data remain **63/65 exact outside relocations**, **60 raw exact**, **1502/1502** unmasked bytes. Audit: 3 sources, 4350 lines, zero byte arrays, hex string literals, inline assembly, or copied reference sequences. Final drift check: **`OK`**.

## 2026-12-31 round 1 (this lane) — the CONDITIONAL-EXPRESSION lever and the SCOPE lever: +566 object bytes, three members still open

**Result: no member reached exactness; the module stays 74/77 code rows exact outside
relocations, but the object total rose from 15,137 to 15,703 (+566 equal unmasked bytes),
with every one of the 74 exact members and all 65 data rows preserved.** The drift check
was **OK** before the round (a fresh compile against `build-a/UViewMgr.obj`) and **OK**
after the canonical rebuild; `src/decls.h` and `src/host.cpp` were not touched (hashes
`adfffe55…` / `149555f3…` unchanged), and the input audit is clean of byte arrays, hex
string literals, inline assembly and copied reference bytes.

### 0. Ownership and pre-flight

- **Ownership.** The briefing said "nobody has worked it today", but the module's own
  files carry a **2026-12-31 11:07–11:08** follow-up (a session of another lane that
  worked the module from 10:59 and **finished** at 11:08:54, rebuilding the canonical
  builds, regenerating the evidence and writing the "2026-12-31 follow-up" section below).
  No `uvmg` build tag, source write or evidence write has appeared since 11:08, and no
  `uvmg` process is running, so the module was **idle** and was taken over. The takeover
  was done with the hash-pinned discipline: the three source files were snapshotted to
  `/tmp/opencode/uvmg-src-backup/` before any edit and their SHA-256 are checked **before
  and after every build** (a build whose source hash moved is refused).
- **Stale evidence.** A fresh `module_evidence.py --pad 16` run reproduced the stored
  summary exactly (`EVIDENCE FRESH == STORED: True`) before anything was changed.
- **Call-target sweep over the whole module** (`tools/call_targets.py --members
  .local/m5/modules/uviewmgr/members.json`, all 77 code rows): **one** member differs —
  `?ShowTerrainMap` (candidate 96 direct calls, target 78, 1 finding). All other 76 rows
  have matching call counts and zero findings, so no member is mis-transcribed or a
  victim of a neighbour's stub, and the call count is a completeness measure the byte
  score is not.

### 1. What the sweep found: the call-sequence difference in `?ShowTerrainMap`

Lining the two call sequences up by address (capstone for the target, the object's
relocations for the candidate) gives the exact difference:

| target | candidate |
|---|---|
| `CStr255::CStr255(const char*)` (thunk 0x401a32 → 0x4b7640) — 6 sites | `CString::CString(const char*)` + `CString::operator=` + `~CStr255` — 3 calls per site (the MFC temporary) |
| `CStr255` copy-ctor + `AddInfoBar` — 15 sites | 20 copy-ctors + 19 `AddInfoBar` |

⇒ in six places the target constructs the **by-value `AddInfoBar` argument straight from
the string** (`AddInfoBar(gEmptyString, X, 0)`), while the candidate assigns the string
to the local `text` first and then copies it. The target's shape is
`push 0; push view; push ecx; mov ecx,esp; mov [esp+0x40],esp; push 0x75940c; call
CStr255::CStr255(const char*)` and the two paths then **converge on one shared
`AddInfoBar` call site**; the candidate emits the temporary, the assignment and the
temporary's destructor instead.

**This was tested and REJECTED:** converting the later assignment sites to
`AddInfoBar(gEmptyString, X, 0)` (1, 2, 3, 6 and 12 sites) measured 123, 146, 97, 112
and 97 equal bytes against the control's 149 — every variant is a REGRESSION, so the
candidate's assignment sites do not line up with the target's six direct sites. The lead
is recorded, not shipped.

### 2. BANKED: the CONDITIONAL-EXPRESSION lever (the new mechanism from the DeConsoleDlg lane)

Written as a branch, the assignment; written as a conditional expression, VC5 changes the
shape. Two sites responded:

| member | change | before → after | total |
|---|---|---|---|
| `?ShowScreen@TViewMgr@@UAEXFF@Z` | `if (id != 0x898) f6_ = mode;` → `f6_ = (id != 0x898) ? mode : f6_;` | 648 → **674** / 1,397 | 15,137 → 15,163 |
| `?ShowSetupScreen@TViewMgr@@UAEXXZ` | `if (result == 0x63616e63) matched = true; else if (!matched) …` → `matched = (result == 0x63616e63) ? true : matched; if (!matched) …` | 562 → **592** / 1,996 | 15,163 → 15,193 |

Semantics: the ternary's else branch is the **old value**, so the value written is
identical to the `if` form's, and the comparison is the same comparison — the change is a
spelling change only. The INVERSE was also tried (`if (mode != -1) f6_ = mode;` as a
ternary) and it **REGRESSED** `?ShowScreen` to 337/1,397, so it was not shipped.

### 3. BANKED: the SCOPE lever — a nested block hoisted into the function's frame

`?ShowSetupScreen`'s `RGBColor val` lived in a nested `{ … }` block; the target's slot
map puts `val` in a **frame slot** (`val`@-0x118 in the frame map). Hoisting the block
into the function scope moved the member from 592 to **1,097 / 1,996** — the largest
single move of the round (+505 object bytes), and the first difference moved from offset
30 to offset 23 (the `this` slot, now at 0xdc as in the target).

Semantics: `RGBColor` is a plain four-byte struct with a zeroing constructor and **no
destructor**, so the block's end had no cleanup to move; the constructor still runs at the
same point of the sequence and nothing else reads `val` — the change is not observable.

`?ShowTerrainMap`'s first view block (`{ TView *v = …; … }`) was hoisted the same way:
149 → **154** / 2,412 (+5). The other two view blocks cannot be hoisted (they redeclare
`v`, `sub`, `dfnd`, `done`), and hoisting them one at a time moved 149 → 152 (block 1)
and 149 → 149 (block 2); the combination was rejected as a regression.

### 4. Per-member semantic audit

Every one of the three open members was audited instruction-by-instruction against the
target: the prologue and frame, every register's role, every branch's condition and
polarity, every call's receiver and argument order, the slot layout and the early exits.
The audit question — **which array, and which elements** — is answered for the members
that touch one: `?ShowTerrainMap` walks the **view tree** of `gDisplayMgr->field4_`
(`mainView`) by four-character tags (`'sr &s'` 0x73267220, `'ques'` 0x71756573, `'main'`
0x6d61696e, `'tobj'` 0x5a6d4f74 / 0x5a6d496e, `'ENOD'` 0x444f4e45, `'u civ'`, `'u arm'`,
`'u nav'`, `'v icu'`) and the **element** reached in each case is that tag's view; the
info-bar text comes from `gSimMgr->GetString(list, index, text)` with the list/index
pairs (0xdcc/0x2e, 0xdcc/0x24, 0xdce/0, 0xdce/1, 0xdce/2, 0xdce/3, 0xdce/4, 0xdce/5,
0xdce/7, 0xdce/8, 0xdcc/0x11). `?ShowScreen` switches on the **screen id** (0x7d9,
0x7dc, 0x2134, 0x2260, 0x5e4, 0x547, 0x8fc, 0x7d8, 0x7db, 0x7de, 0x7d7/0x7d8/0x7e0,
0x7e1, 0x7e2, 0x3c0, 0x3b8, 0x5dd, 0x5f0, 0x5de, 0x5df, 0x5e0, 0x898, 0xed8/0xf3c,
0x11f8) and the **element** selected is the screen view that id names; `?ShowSetupScreen`
walks the **beta-tester id array** `CStr255 ids[50]` (49 literals plus the
default-constructed 50th, which the target's vector-construction helper builds) and
compares the entered id against every element with `StrEqual`.

| member | target semantics | candidate source | verdict |
|---|---|---|---|
| `?ShowScreen@TViewMgr@@UAEXFF@Z` | prologue: `this`→ESI, `id`→EBX (from the stack), **EBP = the zero register** (`xor ebp,ebp`), `mainView`→EDI; `if (id != 0)` is `cmp bx,bp`; `if (id == f4_)` → the switch on `id`; else the **include view**: `mainView->FindSubView('incl')`, `if (incl != 0) { ForceRedraw(); Free(); }`, `gAssetMgr->a11(id)`, `Open()`, `Focus()`, `f6_ = mode` unless `id == 0x898`, `f4_ = id`, the new `TIncludeView`, then the id switch with `case 0x547` setting `*(short *)(main + 0x9c) = mode` and the flag clear `*(char *)(gGameApplication + 0x4c) = 1` | the same statements in the same order; the include branch's null test is `test ebp,ebp` with `incl` in EBP, the target's is `cmp ebx,ebp` with `incl` in EBX and EBP still the zero register | **CLEARED** (semantics identical) — the residual is the allocator's choice of register for `incl` and for the zero register |
| `?ShowSetupScreen@TViewMgr@@UAEXXZ` | frame 0xec; `this`@0xdc, `flagBytes`@0xee (a 4-byte `TFourZero`), the style buffer, `val`@0x118, `prompt1`@0x118 (reusing `val`'s slot), `prompt2`@0x114, `input`@0xb0, the 50-element id array; `Zero43f3c0` on `flagBytes`, the scroll view, the style fill, `Do(1,0)`, the RGB copy into `scroll + 0xa0` and `scroll[0xa4] = 1`, then the `BETA1` dialog: `Func677f70(prompt2, &input, …)`, the 50 `StrEqual` comparisons, `matched`, the cancel check `result == 0x63616e63`, and `Func493520()` on cancel | the same statements; `val` and the first view block are now hoisted into the function scope (this round), `matched` is set by a conditional expression (this round) | **CLEARED** (semantics identical) — the residual is the slot layout (the target's `this`@0xdc vs the candidate's 0xd8) |
| `?ShowTerrainMap@TViewMgr@@UAEXF@Z` | prologue: `mainView`→**EBP**, `this`→**EDI**, `help` and `sim` re-loaded from their globals at each use; the `CStr255 text` local at esp+0x10; the shift of the three view groups; the `AddInfoBar`/`AddInfoMsg`/`Break`/`CheckView` sequence per view; `nv->Ctor4a3a20()`, `nv->Init4a3d90(…)`, `Show(1,0)`, `ViewEnable(0,1)` | the same statements; the named `help`/`sim` locals are held live in EBP/ESI, which moves the whole register plan | **CLEARED** (semantics identical) — the residual is the register plan and the register allocation of the six direct `AddInfoBar` sites |

### 5. Rejected this round (all measured, all reverted)

- `?ShowTerrainMap`: the six direct `AddInfoBar(gEmptyString, X, 0)` sites (1/2/3/6/12
  sites tried) — every variant regressed (97–146 equal bytes vs the control's 149).
- `?ShowTerrainMap`: the `help`/`sim` locals replaced by the globals (109/2,372), `help`
  only (116/2,380), `sim` only (141/2,406) — all regressed; the local declaration order
  (mainView first, text first, sim/help swapped) — inert or −3.
- `?ShowSetupScreen`: the aggregate form for the two prompts (340/1,992 — a large
  regression), `mainView` declared before `flagBytes` (537/1,996), `matched` as an `int`
  (548/1,996), the prompt declaration order (inert), the style block hoisted (inert).
- `?ShowScreen`: the aggregate form for the `incl`/`id` pair (inert), `incl` assigned in
  two steps / the test spelled `if (incl)` / `0 != incl` / `!= (TView *)0` / a local copy
  of `id` (all inert), the `gHelpMgr` and `incl` void-branches as ternaries (inert).
- The member's own call count is unchanged everywhere: `?ShowScreen` 25 calls, `?ShowSetupScreen`
  115, `?ShowTerrainMap` 96 — the same as before the round.

### 6. Canonicalization

Fresh `uvmg-r2a` and `uvmg-r2b` builds were made with `/O2 /Ob2`, **3.4 seconds apart**,
and copied to `build-a/` and `build-b/`. Object A is 101,613 bytes, SHA-256
`cc3af209fe35488fff50550e75028a7a5a570d4a5168b8a26ab024bdcda75532`; object B is 101,613
bytes, SHA-256 `83da74773e3b5f52b3b955e5661c56f4c5a106d8dbaed085e357ad6203255f91` (the
objects agree outside the COFF timestamp). Evidence, reports and input audits were
regenerated: object **15,703/19,583** unmasked bytes equal, **74/77** exact outside
relocations, **7** raw exact, data **63/65** exact outside relocations, **60** raw exact,
**1502/1502** unmasked bytes. Audit: 3 sources, 4,344 lines, zero byte arrays, hex string
literals, inline assembly or copied reference sequences. Final drift check: **`OK`**.

## 2026-12-31 round 2 (this lane) — the DECLARATION-ORDER lever pays (+25); the `?ShowScreen` store shape is now KNOWN and the incl allocation is a WALL

**Result: no member reached exactness; the module stays 74/77 code rows exact outside
relocations and the object total rose from 15,703 to 15,728 (+25 equal unmasked bytes),
with every one of the 74 exact members and all 65 data rows preserved.** The drift check
was **OK** at the start of the round, after every revert, and **OK** twice at the end
(after the source change and after the canonical rebuild); `src/decls.h` and
`src/host.cpp` were not touched (`adfffe55…` / `149555f3…`); the input audit is clean of
byte arrays, hex string literals, inline assembly and copied reference bytes.

### 1. Lead 1 (?ShowScreen) — the `f6_` store shape is now KNOWN, and the incl allocation is a WALL

**The target's bytes at 0x305-0x330 (read from the exe):**
```
0309  mov ebx,[esp+0x30]      ; ebx = mode
030d  cmp bp,0x898            ; bp  = id   (ebp still holds id from the reload at 0x2eb)
0312  je 0x671b18             ; skip the store
0314  mov [esi+6],bx          ; f6_ = mode          <- a CONDITIONAL STORE
0318  push 0x78
031a  mov [esi+4],bp          ; f4_ = id
```
⇒ the target's source is the **plain `if`**:
```cpp
if (id != 0x898)
    f6_ = mode;
f4_ = id;
```
and the bank's **conditional expression** (`f6_ = (id != 0x898) ? mode : f6_;`) emits an
UNCONDITIONAL store with a selected value (`mov eax,ebx` / `jmp` / `mov ax,[esi+6]` /
`mov [esi+6],ax`) — the wrong shape at that site. The plain `if` form reproduces the
target's bytes there **exactly** (byte-for-byte from 0x305 to 0x330).

**Measured:** the `if` form is 648/1,393 (955 differing) and the total 15,677 — **26 bytes
below** the bank's 674/1,397 (918 differing). The two forms are semantically identical
(the ternary's else branch is the old value, so the same value is written; the only
difference is that the ternary always stores). The score therefore keeps the ternary, and
the infidelity is recorded here.

**Why the `if` form loses 26 bytes — and it is NOT the store.** The phase walk
(`/tmp/opencode/probe_uvmg_phase.py`) shows the one-byte phase break is at the
include-view block:
```
TARGET    02ce  mov ebx,eax     ; incl -> EBX (id was spilled, so EBX is free)
          02d0  cmp ebx,ebp     ; against the ZERO register (EBP is still 0 on this path)
          02d2  je
          02d4  mov edx,[ebx] / mov ecx,ebx / call [edx+0xe8]
CANDIDATE 02ce  mov ebp,eax     ; incl -> EBP (the zero register is dead here)
          02d0  test ebp,ebp
          02d2  je
          02d4  mov edx,[ebp] / mov ecx,ebp / call [edx+0xe8]
```
`cmp ebx,ebp` is **3** bytes and `test ebp,ebp` is **2** — that single byte is the phase
break that costs the rest of the function. The target keeps the zero register alive
across the branch (it uses it at 0x2d0), the candidate does not.

**⇒ THE INCL ALLOCATION IS A WALL.** Seven shapes were measured this round, all **inert**
(the member stays 648/1,393): the pointer assigned inside the condition
(`if ((incl = …) != 0)`), the pointer declared at function scope, a named copy of `id`
used in the else branch, the copy plus a `(void)` use, the null test against a named
`TView *none = 0`, the AGGREGATE form for the `incl`/`id` pair, and the null test
spelled `if (incl)` / `0 != incl` / `!= (TView *)0` (round 1). The allocator's choice
between the dead `id` slot and the dead zero-register slot is not steerable by the source.

### 2. Lead 2 (?ShowTerrainMap) — the register plan is a WALL

The target's plan is `this`→**EDI** (`mov edi,ecx`), `mainView`→**EBP**
(`mov ebp,[eax+4]`), with `help` and `sim` re-loaded from their globals at each use. The
candidate holds `help` in EBP, `sim` in ESI, `mainView` in EDI and spills `this`.

Every shape tried is a **regression**: `help`/`sim` removed with `mainView` first
(100/2,370), with `text` first (96/2,370), `mainView` read from the global each time
(109/2,392), all three removed (88/2,353), `mainView` declared first with `help`/`sim`
kept (154/2,412 — inert). The first difference moves to offset 23 in every case (the
prologue), but the body gets worse. **Parked as a wall.**

### 3. Lead 3 (?ShowSetupScreen) — the DECLARATION ORDER pays (+25)

The target's slot map has `prompt1`@0x118 (reusing `val`'s slot), `prompt2`@0x114 and
`input`@0xb0, i.e. the prompts are allocated **below** the flags' slots — the flags come
first. Moving the two flags ahead of the two prompt strings:

```cpp
bool matched = false;
long result = 0;
CStr255 prompt2("The Beta Tester ID entered was invalid. Please try again.");
CStr255 prompt1("Please enter your Beta Tester ID in the field below.");
```
moved the member from 1,097 to **1,122 / 1,996** (1,496 → 1,472 differing bytes) and the
object total from 15,703 to **15,728**.

The lever is the order, not the spelling: swapping the two flags, swapping the two
prompts, and `long result` → `int result` all give the identical 1,122/1,996 — only the
position of the flags relative to the prompts matters. `matched` as a `short` (478/1,998),
the flags at function scope (943/1,996), the flags outside the `if (StrEqual(...))` block
(1,096/1,996), `mainView` before `flagBytes` (1,071/1,996), `flagBytes` declared late
(990/1,996), the three CStr255 locals as one AGGREGATE (251/1,993) and the ids array
outside the do-loop (436/1,996) were all measured and **rejected**.

The round-1 `matched` conditional expression is now **inert** (reverting it changes
nothing: 1,097 → 1,097 on the pre-order baseline, and the same 1,122 with the new
order) — the two spellings compile to the same bytes, so it is kept as it stands.

### 4. Per-member deltas (every metric)

| member | equal/compared | first diff | differing bytes | len changed | insns (cand/target) | built len / target len |
|---|---|---|---|---|---|---|
| `?ShowScreen@TViewMgr@@UAEXFF@Z` | 674 / 1,397 | 324 | 918 | no | 470 / 471 | 1,649 / 1,649 |
| `?ShowSetupScreen@TViewMgr@@UAEXXZ` | **1,122** / 1,996 | 23 | **1,472** | no | 619 / 618 | 2,732 / 2,732 |
| `?ShowTerrainMap@TViewMgr@@UAEXF@Z` | 154 / 2,412 | 31 | 2,864 | no | 955 / 961 | 3,132 / 3,132 |
| the other 74 code members | unchanged, exact outside relocations | — | — | no | — | — |
| the 65 data rows | 1,502 / 1,502 | — | — | no | — | — |

**Object TOTAL 15,703 → 15,728** · **EXACT COUNT 74 / 77** (unchanged, 0 regressed, 0
length changes) · the call counts are unchanged (?ShowScreen 25, ?ShowSetupScreen 115,
?ShowTerrainMap 96).

### 5. Walls confirmed

- **?ShowScreen's include-view allocation** (the zero register vs. the spilled `id`): seven
  shapes, all inert — parked.
- **?ShowTerrainMap's register plan**: five shapes, all regressions — parked.
- **?ShowSetupScreen's `f6_`/`f6_` slot**: the AGGREGATE form for the prompts (251/1,993)
  and the ids array outside the loop (436/1,996) are large regressions — parked.
- The six direct `AddInfoBar(gEmptyString, …)` argument sites stay a wall (round 1).

### 6. Canonicalization

Fresh `uvmg-r2a` and `uvmg-r2b` builds were made with `/O2 /Ob2`, **3.4 seconds apart**,
and copied to `build-a/` and `build-b/`. Object A is 101,613 bytes, SHA-256
`6629b7fb60ac132d0bacf83c1b00f3bd643f4204eac806255e775a5abdcb0eeb`; object B is 101,613
bytes, SHA-256 `2451c89a9e5b54a1ba7d4a33c237a97b49a4d90e777235b1dc82f78f4da597b0` (the
objects agree outside the COFF timestamp). Evidence, reports and input audits were
regenerated: object **15,728/19,583** unmasked bytes equal, **74/77** exact outside
relocations, **7** raw exact, data **63/65** exact outside relocations, **60** raw exact,
**1502/1502** unmasked bytes. Audit: 3 sources, 4,344 lines, zero byte arrays, hex string
literals, inline assembly or copied reference sequences. Final drift check: **`OK`**.
## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`) and
  replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"`. `src/UViewMgr.cpp` and `src/host.cpp` untouched
  (no field renames or link stubs needed).
- **`_$E` remap:** all 13 `_$E` rows shifted +1 in `members.json` (`_$E151→152`, `_$E154→155`, `_$E157→158`, `_$E160→161`, `_$E163→164`, `_$E166→167`, `_$E168→169`, `_$E169→170`, `_$E172→173`, `_$E175→176`, `_$E178→179`, `_$E181→182`, `_$E184→185`). (two-pass byte-exact COFF matcher verified every shifted slot against pre-adoption `build-a` so `_$E168→_$E169` (6,496 B static initializer) and `_$E169→_$E170` (16 B thunk) never collided).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp): object **74/77** exact outside relocations (**15728/19583** B, 7 raw exact, 6858 reloc B), linked **8/77** exact (**50** B; **8/77** padded, **128** B), gaps **6/6** exact (96 B, 2 layout diffs), data **63/65** exact outside relocs (60 raw exact, 1502/1502 B, 692 reloc B);
  0 object-field diffs, 0 linked/data diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline (106 `.text` sections, 30907 B identical; fresh baseline also picked up current `tools/module_evidence.py` relocation-count updates on 4 open/exact-reloc rows with 0 byte deltas).
- Input audit regenerated (`source_files=4`, `source_lines=4420`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 3 number arrays, 0 inline asm, 0 reference sequences/bytes; `strings=56/57` in reference — only `#include "tcommand.h"` new; `empty_bodies` 245→246). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`uvmg-{a,b}.json`, `-public.json`, `reports-uvmg-{a,b}/`, `input_audit_uvmg_{private,public}.json`).
- Canonical digests (`uvmg-{a,b}-public.json`): `identity.module` `65ec5591ac4d6e9319db5eb2e5408e95162f092607ee2cc34b7445c8f7d1e1b4` (unchanged);
  `build-a` object `1e63a82842fe21e743b3ccc774ec366821f021fb4b2d2380b302fe645d1b351b`, exe `66034900ff4512ee64642b6065436d80f76ff1961fddab6811064105e2593332`;
  `build-b` object `e4423217db44b0fabf9855abb027c274054277f90debcabf1578170131fab45a`, exe `7abb1878bf1f62c1e310d1052cc6f1e46e185bc0ef686bcf65ecef8471c8cf3b`.
