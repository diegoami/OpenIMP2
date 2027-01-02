# UMultiplayerViews.obj module result (private)

## Status

Partial (advanced by the 2026-12-31 round, one member short of completion): 31 of 32
code members match the pinned image outside relocation sites in the object (4
initializers + 27 of 28 map functions), and all 17 listed file-backed data rows match
as described below. One function remains unresolved:
`?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z`
(`0x5968c0`, 342 B). Its candidate now carries the target's two default
`TControl::DoEvent` blocks (the default clause spells out two explicit default
paths, which makes VC5 clone the default body into both leaves of the dispatch
tree): 90 of 286 compared unmasked bytes are equal, against 73 before, and the
object total rose from 5,043/5,260 to 5,060/5,256. The residual is the parameter
register allocation (`code`=ECX / `id_`=EAX in the target) plus the EH prologue
order; see "Unresolved mismatches" and the last round section below. Two clean
builds were rebuilt and verified; they agree apart from COFF/PE/map timestamps.

## File inventory

Module tree (`.local/m5/modules/umultiplayerviews/`):
- `src/decls.h` — private declarations extended from the framework declarations,
  including the five reconstructed classes (`TLoungeDialog`, `TJoinSelectorDialog`,
  `TMadnessButton`, `TMultiMessagePicture`, `TTCPIPDialog`), helper manager classes,
  GST/period/ticks/zero objects, and link stubs declarations.
- `src/UMultiplayerViews.cpp` — candidate pure C++ definitions in target order:
  four file-scope dynamic initializers (`gPeriod1`, `gPeriod2`, `gTicks`, `gZero`),
  five `IMPLEMENT_DYNCREATE` records, and all 28 mapped methods with matching bytes
  for 27 of them.
- `src/host.cpp` — link stand-ins for framework/base classes, C runtime/string
  helpers, external manager methods/globals, plus a minimal `main`.
- `compile.sh`, `build.sh` — isolated `D:\umpv\` staging (`/mnt/c/Temp/openimp2/src-d/umpv/`),
  `D:\umpv\tmp`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`, typical MFC link line
  `nafxcw.lib winmm.lib user32.lib`.
- `members.py`, `members.json` — 49 rows: 4 initializers, 28 code members, 17 data rows.
- `build-a/`, `build-b/` — copied clean build outputs (`UMultiplayerViews.obj`,
  `host.obj`, `host.exe`, `host.map`, logs).

Evidence:
- `.local/evidence/modules/umpv-a.json`, `umpv-a-public.json`
- `.local/evidence/modules/umpv-b.json`, `umpv-b-public.json`
- `.local/evidence/modules/reports-umpv-a/` (49 linked reports), `reports-umpv-b/` (49 linked reports)
- `.local/evidence/modules/input_audit_umpv_private.json`,
  `.local/evidence/modules/input_audit_umpv_public.json`

## Placement and source shapes

- Real code starts at `0x594e40` with four initializer functions
  `0x594e40` (21 B, `GPeriod`), `0x594e70` (21 B, `GPeriod`),
  `0x594ea0` (30 B, `GTicks`), `0x594ed0` (11 B, `GZero`); the first map function
  `?CreateObject@TLoungeDialog` is at `0x594ef0` (83 B).
- The map-relative shifts are not uniform because earlier-build section sizes differ;
  target addresses above were verified against target bytes.
- Class hierarchy/records: `TLoungeDialog : TNoHilitePicture` size `0x9c`;
  `TJoinSelectorDialog : TNoHilitePicture` size `0x98`;
  `TMadnessButton : TCzechBox` size `0xa0`; `TMultiMessagePicture : TPicture`
  size `0x94`; `TTCPIPDialog : TPicture` size `0x94`.
- Target data rows included: five 24-byte runtime class records at
  `0x707200/0x707218/0x707230/0x707248/0x707260`, five vtables at
  `0x6ed880/0x6edf38/0x6edce8/0x6edab8/0x6ee170`, five class-name strings
  `0x74d124..0x74d17c`, `kStatusRsrcIDs` at `0x7071e8` (20 B:
  `0x11fe,0x11ff,0x1200,0x1201,0x1202`), and the `GTicks` double pool at
  `0x707278` (24 B: `1/64, 576.0, -1.0`).
- The map's string `??_C@_0N@JLKP@?$CI?5computer?5?$CJ?$AA@`
  (`"( computer )"`) is absent from the linked target image at its map slot (the
  target has the next unit's `TNavyMgr` string there), so it is documented here but
  not listed as a data member. The adjacent 8 bytes at `0x7071e0` (`01 00 04 00 06 00
  08 00`) are unreferenced by this unit's code and are also left outside the member
  rows.
- `GTicks`/`GPeriod`/`GZero` definitions at top of `UMultiplayerViews.cpp` reproduce
  the four initializer bodies byte-exactly outside relocations.

## Member table

Machine-readable rows are in `members.json`; addresses in the table are target
addresses and linked build addresses (from `umpv-a.json`).

| # | name | target entry | size | kind | object reloc sites | linked address | result |
|---|------|--------------|-----:|------|--------------------|----------------|--------|
| 1 | `_$E165` | 0x00594e40 | 21 | code | 2 | 00401d80 | exact outside relocations; linked raw differs (addresses) |
| 2 | `_$E168` | 0x00594e70 | 21 | code | 2 | 00401db0 | exact outside relocations; linked raw differs (addresses) |
| 3 | `_$E171` | 0x00594ea0 | 30 | code | 5 | 00401de0 | exact outside relocations; linked raw differs (addresses) |
| 4 | `_$E174` | 0x00594ed0 | 11 | code | 1 | 00401e10 | exact outside relocations; linked raw differs (addresses) |
| 5 | `?CreateObject@TLoungeDialog@@SGPAVCObject@@XZ` | 0x00594ef0 | 83 | code | 7 | 00401e30 | exact outside relocations; linked raw differs (addresses) |
| 6 | `?GetRuntimeClass@TLoungeDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00594f70 | 6 | code | 1 | 00401f60 | exact outside relocations; linked raw differs (addresses) |
| 7 | `?Free@TLoungeDialog@@UAEXXZ` | 0x00594f90 | 38 | code | 4 | 00402360 | exact outside relocations; linked raw differs (addresses) |
| 8 | `?DoPostCreate@TLoungeDialog@@UAEXPAVTDocument@@@Z` | 0x00594fd0 | 1202 | code | 64 | 004023a0 | exact outside relocations; linked raw differs (addresses) |
| 9 | `?DoIdle@TLoungeDialog@@UAEDW4IdlePhase@@@Z` | 0x005955c0 | 789 | code | 31 | 004029b0 | exact outside relocations; linked raw differs (addresses) |
| 10 | `?NationalClick@TLoungeDialog@@QAEXH@Z` | 0x005959b0 | 491 | code | 36 | 00402da0 | exact outside relocations; linked raw differs (addresses) |
| 11 | `?DoEvent@TLoungeDialog@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x00595c20 | 559 | code | 29 | 00403010 | exact outside relocations; linked raw differs (addresses) |
| 12 | `?YouHaveNewGameData@TLoungeDialog@@QAEXXZ` | 0x00595ee0 | 360 | code | 17 | 004032d0 | exact outside relocations; linked raw differs (addresses) |
| 13 | `?CreateObject@TJoinSelectorDialog@@SGPAVCObject@@XZ` | 0x005960b0 | 83 | code | 7 | 00401f80 | exact outside relocations; linked raw differs (addresses) |
| 14 | `?GetRuntimeClass@TJoinSelectorDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00596130 | 6 | code | 1 | 00402050 | exact outside relocations; linked raw differs (addresses) |
| 15 | `?DoPostCreate@TJoinSelectorDialog@@UAEXPAVTDocument@@@Z` | 0x00596150 | 354 | code | 12 | 004034c0 | exact outside relocations; linked raw differs (addresses) |
| 16 | `?AddItem@TJoinSelectorDialog@@QAEXPBDK@Z` | 0x00596320 | 95 | code | 3 | 00403690 | exact outside relocations; linked raw differs (addresses) |
| 17 | `?GetSelection@TJoinSelectorDialog@@QAEKXZ` | 0x005963a0 | 20 | code | 0 | 00403710 | exact outside relocations; raw exact |
| 18 | `?DoEvent@TJoinSelectorDialog@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x005963d0 | 100 | code | 1 | 00403740 | exact outside relocations; linked raw differs (addresses) |
| 19 | `?CreateObject@TMadnessButton@@SGPAVCObject@@XZ` | 0x00596460 | 113 | code | 8 | 00402070 | exact outside relocations; linked raw differs (addresses) |
| 20 | `?GetRuntimeClass@TMadnessButton@@UBEPAUCRuntimeClass@@XZ` | 0x00596500 | 6 | code | 1 | 00402160 | exact outside relocations; linked raw differs (addresses) |
| 21 | `?DoPostCreate@TMadnessButton@@UAEXPAVTDocument@@@Z` | 0x00596520 | 44 | code | 1 | 004037d0 | exact outside relocations; linked raw differs (addresses) |
| 22 | `?CheckTheLook@TMadnessButton@@UAEXD@Z` | 0x00596560 | 195 | code | 6 | 00403810 | exact outside relocations; linked raw differs (addresses) |
| 23 | `?CreateObject@TMultiMessagePicture@@SGPAVCObject@@XZ` | 0x00596670 | 83 | code | 7 | 00402180 | exact outside relocations; linked raw differs (addresses) |
| 24 | `?GetRuntimeClass@TMultiMessagePicture@@UBEPAUCRuntimeClass@@XZ` | 0x005966f0 | 6 | code | 1 | 00402250 | exact outside relocations; linked raw differs (addresses) |
| 25 | `?DoPostCreate@TMultiMessagePicture@@UAEXPAVTDocument@@@Z` | 0x00596710 | 323 | code | 11 | 00403920 | exact outside relocations; linked raw differs (addresses) |
| 26 | `?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x005968c0 | 342 | code | 14 | 00403ad0 | MISMATCH (90/286 unmasked bytes equal); linked raw differs (addresses) |
| 27 | `?CreateObject@TTCPIPDialog@@SGPAVCObject@@XZ` | 0x00596a80 | 83 | code | 7 | 00402270 | exact outside relocations; linked raw differs (addresses) |
| 28 | `?GetRuntimeClass@TTCPIPDialog@@UBEPAUCRuntimeClass@@XZ` | 0x00596b00 | 6 | code | 1 | 00402340 | exact outside relocations; linked raw differs (addresses) |
| 29 | `?DoPostCreate@TTCPIPDialog@@UAEXPAVTDocument@@@Z` | 0x00596b20 | 701 | code | 22 | 00403c80 | exact outside relocations; linked raw differs (addresses) |
| 30 | `?DoEvent@TTCPIPDialog@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x00596e90 | 38 | code | 1 | 00403ff0 | exact outside relocations; linked raw differs (addresses) |
| 31 | `?StuffValues@TTCPIPDialog@@QAEXVCStr255@@@Z` | 0x00596ed0 | 165 | code | 8 | 00404030 | exact outside relocations; linked raw differs (addresses) |
| 32 | `?ExtractStuff@TTCPIPDialog@@QAEXAAVCStr255@@0@Z` | 0x00596fb0 | 158 | code | 8 | 00404110 | exact outside relocations; linked raw differs (addresses) |
| 33 | `??_7TLoungeDialog@@6B@` | 0x006ed880 | 468 | data | - | 004420d0 | links differ in masked pointers only |
| 34 | `??_7TMultiMessagePicture@@6B@` | 0x006edab8 | 464 | data | - | 00442790 | links differ in masked pointers only |
| 35 | `??_7TMadnessButton@@6B@` | 0x006edce8 | 488 | data | - | 00442540 | links differ in masked pointers only |
| 36 | `??_7TJoinSelectorDialog@@6B@` | 0x006edf38 | 468 | data | - | 00442308 | links differ in masked pointers only |
| 37 | `??_7TTCPIPDialog@@6B@` | 0x006ee170 | 464 | data | - | 004429c0 | links differ in masked pointers only |
| 38 | `kStatusRsrcIDs` | 0x007071e8 | 20 | data | - | 00442078 | exact |
| 39 | `?classTLoungeDialog@TLoungeDialog@@2UCRuntimeClass@@B` | 0x00707200 | 24 | data | - | 00442000 | exact outside pointer masks |
| 40 | `?classTJoinSelectorDialog@TJoinSelectorDialog@@2UCRuntimeClass@@B` | 0x00707218 | 24 | data | - | 00442018 | exact outside pointer masks |
| 41 | `?classTMadnessButton@TMadnessButton@@2UCRuntimeClass@@B` | 0x00707230 | 24 | data | - | 00442030 | exact outside pointer masks |
| 42 | `?classTMultiMessagePicture@TMultiMessagePicture@@2UCRuntimeClass@@B` | 0x00707248 | 24 | data | - | 00442048 | exact outside pointer masks |
| 43 | `?classTTCPIPDialog@TTCPIPDialog@@2UCRuntimeClass@@B` | 0x00707260 | 24 | data | - | 00442060 | exact outside pointer masks |
| 44 | `GTicks constants 1/64,576,-1` | 0x00707278 | 24 | data | - | 00442090 | exact |
| 45 | `??_C@_0N@HFEM@TTCPIPDialog?$AA@` | 0x0074d124 | 13 | data | - | 0044efb0 | exact |
| 46 | `??_C@_0BF@MFIL@TMultiMessagePicture?$AA@` | 0x0074d134 | 21 | data | - | 0044efc0 | exact |
| 47 | `??_C@_0P@FCLA@TMadnessButton?$AA@` | 0x0074d150 | 15 | data | - | 0044efdc | exact |
| 48 | `??_C@_0BE@POGO@TJoinSelectorDialog?$AA@` | 0x0074d164 | 20 | data | - | 0044eff0 | exact |
| 49 | `??_C@_0O@NDLD@TLoungeDialog?$AA@` | 0x0074d17c | 14 | data | - | 0044f008 | exact |

## module_evidence summary (builds a and b identical)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Module identity digest: `fee595477e4ec6a8266c0026709926d30e664b78f2aba6c79c4d297925d755e6`.
- Functions compared: 32 (4 initializers + 28 functions), missing 0; object
  exact_outside_relocations 31/32; raw exact 1 (`?GetSelection@TJoinSelectorDialog`);
  object bytes compared 5,256, equal 5,060, relocation bytes 1,276.
- Data objects: 17, missing 0; bytes compared 187, equal 187, exact outside
  relocations 12/17 (the five vtables are fully relocation-marked pointer tables with
  0 unmasked bytes, tool `exact_outside_masks: false` as in earlier modules).
- Gaps: 1 compared / 1 exact, 16 exact bytes, 0 layout differences.
- Linked functions: 1/32 raw exact (`?GetSelection@TJoinSelectorDialog`, 20 B),
  1/32 exact with padding (32 B); other linked raw differs as expected from relocated
  addresses.
- Private report: `.local/evidence/modules/umpv-a.json` and `umpv-b.json`.

## Two-build comparison

Rebuilt 2026-12-31 from the candidate source after the last round's change to the
`TMultiMessagePicture::DoEvent` default clause; `build-a` and `build-b`
differ only in timestamps (object 1 byte at offset 4, `host.obj` 1 byte at offset 4,
`host.exe` 1 byte at 0xb8, `host.map` 2 bytes in the " Timestamp is ..." header line).

- `build-a/UMultiplayerViews.obj`: 50,777 B, SHA-256
  `7ddf9358c033ad6479b7217a4a31a77c3dfeb9b2eb2cd8d4bec8b6d5b13726f3`
- `build-b/UMultiplayerViews.obj`: 50,777 B, SHA-256
  `4b6e54a14db9a749e98d1cf1a09985aa12c8d892a150357feef15ee58458ccd2`
- `build-a/host.obj`: 103,500 B, SHA-256
  `751eca6c6afad25c167eda46891733976f985eaad0ad1fed49854e63eeda03ee`
- `build-b/host.obj`: 103,500 B, SHA-256
  `88430421e428d213852acad754f557c57f07c019094c45dc7a094e3ecda49753`
- `build-a/host.exe`: 373,248 B, SHA-256
  `f5a9408f24c29eba066907bf1e33810f78e4ff03797e8f46305ea61a1c87a7bb`
- `build-b/host.exe`: 373,248 B, SHA-256
  `79c6ad3de551cfd41525d0bd3761ad53c52ce45e4e2fdfc77f96b7b7d75079b6`
- `build-a/host.map`: 328,016 B, SHA-256
  `2ef651826c8c93973a5abeccd0e75d345682e7652f467e7362f5686924fc1fe6`
- `build-b/host.map`: 328,016 B, SHA-256
  `444c5088712378538ca36e8438fd28ad6e5c44c9ae280d5b5ce9598659862817`

## Input audit

`input_audit_umpv_public.json` (regenerated 2026-12-31, same invocation): 3 source
files, 2871 lines, 2 binary inputs listed (the two build scripts passed with
`--input`; they carry no source text), 0 byte arrays, 0
inline-assembly lines, 0 hex-escaped literals, 0 sequences found in the
reference, 15 placeholder-marker lines (all comments in
private declarations/host stub comments, inherited wording), 204
empty bodies (host stubs/inline declarations), 62
constant-return bodies (host stubs), 12 string literals with
12 found in the reference.

## Unresolved mismatches

1. `?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z`
   (target `0x5968c0`, 342 B; candidate 342 B object code):
   - Object comparison has **196 differing unmasked bytes** (`equal_bytes 102`,
     `equal_unmasked_bytes 90`, `compared_unmasked_bytes 286`, masked 56,
     relocations 14 against the target's two default `TControl::DoEvent` call
     blocks — the candidate now carries a second default block too, cloned by
     VC5 out of a default clause that spells out two explicit default paths).
     Target machine code has two out-of-line `TControl::DoEvent` calls at the
     two switch/default leaves;
   - The first differing byte is offset 6: the target keeps the member-function
     prologue `push ebx; push ebp; mov ebp,ecx; mov ecx,[esp+0x18]; push esi;
     cmp ecx,0x14; push edi` (parameter loaded into ECX after the register
     saves), the candidate hoists the parameter load above the SEH store
     (`mov edx,[esp+4]; push -1; push scope; push eax; cmp edx,0x14; mov
     fs:0,esp`) and colours `sender` ECX where the target uses EDX; from there
     the remaining differences follow from that single binding (compare
     encoding `83 fa` vs `83 f9`, the `CStr255` slot `[esp+0x28]` vs
     `[esp+0x20]`, the leaf argument colours and the tail).
   - Additional bounded pure-C++ attempts in this follow-up: nested if/else with
     both default calls (matching the target tree and 14 relocations), early-return
     and goto-label forms, reverse condition ordering, parenthesised/decomposed
     range tests, outer/inner switch combinations, switch case grouping/order and
     default-placement variants, local `id`/`code`/`sender`/`event` aliases and
     reference/lvalue forms, `TMultiMessagePicture` self/`this` aliases, scoped
     default splits, and compiler flag checks (`/G5`, `/G6`, `/O1`, `/Os`, `/Ox`,
     `/Ob*`, `/Og-`, `/Zi`). None simultaneously retained the target register
     allocation (`code=ECX`, `sender=EDX`, `id_=EAX`, `CStr` at `[esp+0x20]`) and
     the two out-of-line default `TControl::DoEvent` blocks. The switch form
     remains the best candidate; no inline assembly or byte copying was used.
   - Second follow-up session (2026-12-30), still no closure; the documented
     switch form stays as `src` (best state). What was newly learned and tried:
     * The target's dispatch is a switch tree (pivot `cmp eax,0x636e6c31; ja` to
       the right subtree, left subtree inline, range leaf `cmp eax,0x636e6c30;
       jae` to the shared tail). An explicit two-statement if/else tree written
       in the mirrored orientation reproduces this LAYOUT exactly — including
       both out-of-line default blocks inline at their else-leaves (352 B,
       14 relocations, `umpv-h31`-family) — but VC5 then binds the `code`
       parameter to EAX (loaded early, above the SEH store) and the
       `sender->id_` common subexpression to ECX, i.e. the swap of the target's
       `code=ECX`/`id_=EAX`; every downstream choice (compare encoding `81 f9`
       vs `3d`, `text` slot reuse `[esp+0x28]` vs `[esp+0x20]`, leaf argument
       colors, tail colors) follows from that single binding.
     * Declaring the id local before the code chain (`umpv-h51`) or a local
       `s = sender` copy (`umpv-k10`), `switch (code)` as the outer guard
       (`umpv-k8`), a `long c = code` chain local (`umpv-k9`), negated outer
       conditions, do-while(0) wrappers and goto-vs-return successors
       (`umpv-h21..h24`) do not flip the binding; at /Od the two-statement form
       shows both call blocks, and the optimizer merges them when they end up
       adjacent (as in the earlier right-first if/else form), so the target's
       two separated blocks are consistent with the mirrored two-statement tree.
     * Moving the okay body out of the switch with `goto okay`
       (`umpv-o1`) reproduces the target's prologue byte-for-byte and the
       default block's argument colors (`event=EAX, sender=EDX, code=ECX`) but
       keeps one shared default block (352 B, 15 relocations, 216 differing
       unmasked bytes vs the documented 217) and duplicates the `g47` tail.
     * Flag sweep repeated on the rebuilt shapes: only `/Os`/`/O1` change the
       tree shape (and force a frame pointer), no flag combination duplicates
       the default. At /Od the switch form still emits ONE default body, and
       the exact-matching sibling `TLoungeDialog::DoEvent` (five case values)
       also shares its default at the right-subtree fallthrough, as does every
       candidate; the target's inline copy at the left else-leaf has no
       reproducing source form found yet. The exe-wide scan found the duplicated
       `call TControl::DoEvent; jmp epilogue` pattern (with these exact argument
       registers) only at the two target blocks (0x596916, 0x596930); the other
       multi-call functions in the image (e.g. 0x5f301c/0x5f3052/0x5f3076) come
       from distinct case statements, not from block duplication.
     All attempts remained pure C++; none closed the residual, so the canonical
     builds, evidence and audit were regenerated from the documented best form.
   - Third follow-up session (2026-12-30, round 2): attacked the register binding
     directly. The allocator model is now firm: the free-register pool order is
     [EAX, EDX, ECX], `this` holds ECX until its copy to EBP, and the switch
     tree-generator reserves EAX for the switch value function-globally — that
     reservation is what makes every switch-form candidate bind `code=ECX`,
     `id_=EAX` (prologue byte-identical to the target). In the two-statement
     mirrored tree no reservation exists, so the chain temp takes EAX and the
     `id_` CSE temp takes ECX. Attempts, all verified byte-diffed against the
     target function and all 31 other members:
     * Dead switches on `sender->id_` inserted to reserve EAX — empty
       (`switch (id) {}`), default-only, and all-four-cases-plus-default
       (`umpv-r1/r2/r3`): each collapses before the tree generator runs; no
       reservation, no byte change (352 B / 253 differing, same as `h31`).
     * Nested-default switch: 3-value switch {cnl0, cnl1, cgnc} whose default
       contains the okay test (`if (id == 0x6f6b6179) {body; break;} call;
       return;`) — semantically identical, compare order [0x31, 0x30, 0x6c,
       0x79] preserved, switch binding intact — but the tree generator picks
       pivot 0x636e636c first (not 0x636e6c31) and still emits ONE shared
       default block (`umpv-n1/n2/n6`: 336 B / 223 differing).
     * No-default switch falling into the okay-if (`umpv-n7`): pivot changes,
       one call block (336 B / 223).
     * Operand-order variants of every tree comparison (constants first,
       `umpv-n4`): canonicalized, byte-identical to `h31`.
     * Double switch (identical case sets, second default dead, `umpv-n5`):
       the second tree survives codegen (416 B / 275 differing).
     * `switch (code)` as the outer guard (`umpv-k8`, round-1 tail): sorts the
       chain values (0xa first) and reorders the compares — rules out a
       switch-encoded chain; the target's chain preserves source order
       (0x14, 0xa, 0x22), confirming an if-chain.
     Established (and cross-checked against the exact `TLoungeDialog::DoEvent`
     and the exe-wide scans): in this compiler a switch statement's tree
     generator always emits the default body exactly once, at the final
     else-leaf, with every other else-leaf jumping to it — while any source
     with two call statements is an if/else tree, which lacks the switch's EAX
     reservation. The two properties the target combines (tree-generator
     binding + duplicated inline default blocks) are produced by mutually
     exclusive front-end paths; the gap is now characterized to the register
     allocation level, but no pure-C++ source form was found that closes it.
     The canonical source remains the switch form.
    - Fourth session (2026-12-31, round 3): the default body **can** be cloned
      after all - a default clause that spells out **two explicit default paths**
      makes VC5 emit the base-class call twice, and the member rises from 73 to
      90 equal unmasked bytes (object total 5,043/5,260 -> 5,060/5,256) with the
      member length and the other 31 members unchanged. The switch-value
      reservation survives in that form (`id_`->EAX), and the residual is now
      only the EH prologue order plus the `code`/`sender` colouring; an outer
      `if` with two switches reproduces the target's leaf structure exactly
      (two inline default blocks, no residual test) but loses the reservation
      and measures worse. See the round section at the end of this file.

All other 31 code members and all listed data rows have no unresolved differences.

## Round-9 session notes (closure hunt: register-occupancy axis on the one open member)

**Result: no source change survived; the module state is unchanged (31 / 32 exact outside
relocations, 5,043 / 5,260 unmasked bytes, 17 / 17 data rows exact).** The stored evidence
in `.local/evidence/modules/umpv-{a,b}.json` still describes the current source (a fresh
canonical build of the identical source reproduces the same summary and the same
per-member score).

`?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` stays at
**73 / 290 unmasked bytes equal, first_difference 9, differing_bytes 256** (object
comparison; 13 relocations, 39 relocation bytes masked). The residual is ONE structural
difference plus the block offsets it causes:

- The target's switch tree has **two out-of-line `TControl::DoEvent` default blocks**
  (0x5968d6 and 0x5968f0), each ending in `jmp` to the shared epilogue; the candidate's
  switch has **one** shared default block (the left leaf jumps to it, the right leaf
  falls into it). Everything else in the function already matches: the EH prologue, the
  `mov ecx,[esp+0x18]` / `mov edx,[esp+0x24]` / `mov eax,[edx+0x1c]` binding
  (`code`=ECX, `sender`=EDX, `id_`=EAX), the four pivots
  (`cmp eax,0x636e6c31 / 0x636e6c30 / 0x636e636c / 0x6f6b6179`), the `CStr255` slot at
  `[esp+0x20]`, the mask slot at `[esp+0x18]`, the six-box loop, and the
  `gGameAppStub->g47(GetWindow())` tail.

**Root cause of the wall (now measured, not assumed).** VC5's switch lowering emits the
default body ONCE and lets the other leaves branch to it; it never clones it. Verified
two ways: (1) a standalone VC5 SP3 probe of the same switch shape produces a single
shared default block, and (2) the EXACT sibling `?DoEvent@TLoungeDialog` (five case
values, target `0x595c20`) also shares its default at the right-subtree fallthrough -
both leaves branch to the same block (`jb 0x1b6` / `ja 0x1b6`). The target's
`TMultiMessagePicture` therefore cannot come from a single switch with one `default:`
clause; it needs two explicit default paths, and the source shape that produces them
(the explicit if/else tree) re-colours the parameters.

**Register-occupancy findings (the axis this round added).** The two candidate shapes
were measured separately:

| shape | `code` | `sender` | `id_` | defaults | size / relocs | equal |
|---|---|---|---|---|---|---|
| switch (current source) | ECX | EDX | EAX | 1 (shared) | 336 / 13 | 73/290 |
| explicit if/else tree | EAX | EDX | ECX | 1 (the right leaf branches back to the left one) | 336 / 13 | 20/290 |
| tree with a nested switch in the left arm | ECX | EDX | EAX | 2 | 336 / 13 | 21/290 |
| outer `id_` split + nested switch (`umpv-U2`) | ECX | EDX | EAX | 2 | 336 / 13 | 21/290 |

So the binding `code`=ECX / `id_`=EAX comes from the switch-value reservation (VC5
reserves EAX for the switch value function-globally), and the tree form loses it because
the `code` temporary is then allocated to EAX first - the occupancy lever cannot fix it,
because at the `code` load site (0x5968d9) EAX is free in both compilations; the
rotation is the allocator's own ordering. The `umpv-U2` hybrid does recover the target's
binding, but its EH prologue order (`push -1` before `mov eax,fs:0`), its extra
`push ecx`, and its different tree pivots (`cmp eax,0x636e6c2f; jbe` instead of the
target's `cmp eax,0x636e6c30; jae`) break the rest.

**Levers swept this round (all reverted, none better than 73/290):** the switch with the
default clause first / in the middle; the switch with the break group split into
separate `case` labels; the switch on a named `long`/`int` local; the switch default in
braces / with an `if` inside; a nested switch inside the default; the switch with an
extra case value; the if/else tree with the tail call written per branch (368 B, 15
relocations - VC5 does not merge the three identical tails); the tree with a named
`id`/`snd` local; constant-first comparisons (`0x14 == code`); `0x636e6c31 >= sender->id_`;
and the `id_ > 0x636e6c31` / `id_ <= 0x636e6c31` outer splits with a nested switch in
either arm. Twenty-one compilations in total.

**Conclusion:** the member is parked at 73/290. The missing two bytes are not a
register-allocation choice but a VC5 switch-lowering behaviour: the target's source must
have contained two explicit default paths (an if/else tree), and that shape cannot keep
the switch-value register reservation that produces the target's `code`=ECX / `id_`=EAX
binding. Both halves of the target are reproduced by different source shapes and no
shape tried here produces both.


## Round: UMultiplayerViews — the last member (31/32) re-measured (frame inventory + stream comparison)

### Member under attack
`?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` — target `0x5968c0`, 342 B; the module stands at **31/32 exact**, object total **5043**, and this member at **73/290** unmasked bytes equal (first_difference 9).

### Frame / local inventory (target, from its own reads and writes)
| item | target value | where |
|---|---|---|
| SEH prologue | `mov eax,fs:0; push -1; push handler; push eax; mov fs:0,esp` | 0x5968c0-0x5968d4 |
| register saves | `push ebx; push ebp; push esi; push edi` (4 pushes, **no `sub esp`** — the frame is grown at the end) | 0x5968d5-0x5968e1 |
| `this` | **EBP** (`mov ebp,ecx`) | 0x5968d7 |
| frame | **0xc** (grown at the epilogue: `add esp,0xc`) | 0x596a10 |
| arg slots | `code` = **[esp+0x18]**, `sender` = **[esp+0x24]**, `event` = **[esp+0x28]** (steady state) | 0x5968d9 / 0x5968f2 / 0x596916 |
| parameter binding | `code`→**ECX**, `sender`→**EDX**, `id_`→**EAX** | 0x5968d9 / 0x5968f2 / 0x5968f6 |
| local slot 1 | the **mask** dword (`mov DWORD PTR [esp+0x1c],edi` = 0, then `mov DWORD PTR [esp+0x18],0xffffffff`) | 0x596969 / 0x5969d3 |
| local slot 2 | the **CStr255** (`lea ecx,[esp+0x20]; call 0x6a73f2` … `call 0x6a753d`) | 0x596953-0x5969df |
| id_ tree | `cmp eax,0x636e6c31; ja` → `cmp eax,0x636e6c30; jae` → `cmp eax,0x636e636c; je` | 0x5968f9-0x596910 |
| default blocks | **two** out-of-line `TControl::DoEvent` blocks (0x59691f and 0x596939), each `jmp` to the shared epilogue | 0x59691f / 0x596939 |
| shared case body | the '0/1'/'llc' body at 0x5969e4 (the 'okay' body falls into it) | 0x5969e4 |

### Instruction-stream comparison (`hunt_streams.py`)
| build | target | candidate | first real divergence | block deltas |
|---|---|---|---|---|
| baseline (switch form) | **107** instructions | **115** | the dispatch block: target **7** instructions (the pivot tree) vs candidate **2** (the jump-table entry) — delta −5; then the default duplication (+2) and the tail (−3) | the streams are **not** a fixed distance apart (deltas −5, +2, −2, −1) ⇒ a source-shape problem, not a single extra instruction |
| id-tree with two duplicated defaults (this round) | 107 | **103** | worse: the tree loses the switch-value register reservation, so `code`/`id_` land in different registers | — |
**Outcome of this round**: the tree shape (two defaults ✓ but the binding ✗) measured **worse** (total 5014, member 44/283) ⇒ reverted; the switch baseline (73/290, total 5043) stands ✓. The wall is confirmed from the byte side: the target needs the **switch-value register reservation** (id_ in EAX, code in ECX ✓) *and* **two out-of-line default blocks** ✓, and VC5's switch lowering emits the default body once ✓ while an explicit tree loses the reservation ✓ — no source shape tried here produces both ✓ (21 shapes swept in the earlier round ✓ + the tree shape here ✓).

### Wall status
`?DoEvent@TMultiMessagePicture` stays parked at **73/290** ✓ with the module at **31/32 exact** ✓ — one member short of a ledger revision ✓. The divergence classes map to bytes as follows: **branch layering** = the pivot tree vs the jump table (7 vs 2 instructions ✓); **default-call duplication** = two `TControl::DoEvent` blocks (0x59691f/0x596939 ✓) against one ✓; **parameter register allocation** = the switch-value reservation that fixes `code`=ECX / `id_`=EAX ✓ (a VC5-lowering property ✓).

## Round: UMultiplayerViews — the last member advanced (default-clause cloning)

### Member under attack
`?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` — target
`0x5968c0`, 342 B; the module stands at **31/32 exact**; object total before the
round **5,043/5,260**, the member **73/286** unmasked bytes equal.

### The target, decoded from its own bytes (complete)
| item | target value | offset |
|---|---|---|
| SEH prologue | `mov eax,fs:0; push -1; push 0x6db0d8; push eax; mov fs:0,esp` | +0x00 |
| register saves | `push ebx; push ebp; mov ebp,ecx; mov ecx,[esp+0x18]; push esi; cmp ecx,0x14; push edi` | +0x15 |
| parameter binding | `code`→**ECX**, `sender`→**EDX**, `id_`→**EAX**, `this`→**EBP** | +0x19/+0x32/+0x36/+0x17 |
| dispatch tree | `cmp eax,0x636e6c31; ja` → `cmp eax,0x636e6c30; jae 0x124` → `cmp eax,0x636e636c; je 0x124` | +0x39..+0x55 |
| low leaf default | `mov eax,[esp+0x28]; push eax; push edx; push ecx; mov ecx,ebp; call; jmp 0x141` (**19 B, inline, no test**) | +0x56 |
| high leaf | `cmp eax,0x6f6b6179; je 0x83` | +0x69 |
| high leaf default | the same 19-byte block again (**a second, independent copy**) | +0x70 |
| 'yako' body | `FindSubView(0x6d657367)` … `Method590de0` … `field66_ = 0` | +0x83 |
| shared case body | `gGameAppStub->g47(GetWindow())` | +0x124 |
| epilogue | `mov ecx,[esp+0x10]; pop edi; pop esi; pop ebp; mov fs:0,ecx; pop ebx; add esp,0xc; ret 0xc` | +0x141 |

So the target's dispatch is a **four-case switch** (`0x636e6c30`, `0x636e6c31`,
`0x636e636c`, `0x6f6b6179`) whose default body is emitted **twice**, once inline at
each of the two leaves that fall through to it, with no residual test in either.

### The lever that moved (default-clause cloning)
Writing the default clause as **two explicit default paths** makes VC5 clone the
default body instead of sharing one block:

```cpp
default:
    if (sender->id_ == 0x6f6b6179) {
        TControl::DoEvent(code, sender, event);
    } else {
        TControl::DoEvent(code, sender, event);
    }
    return;
```

The compiler then emits the base-class call twice (once per branch) and the member
gains the target's *second* default block. Measured on the object:

| shape | member equal (unmasked) | first difference | differing | object total | exact members | member length |
|---|---|---|---|---|---|---|
| baseline (single `default:` call) | 73/290 | +0x2e | 217 | 5,043/5,260 | 31/32 | 342 (unchanged) |
| **default clause with two explicit paths (kept)** | **90/286** | **+0x6** | **196** | **5,060/5,256** | **31/32** | **342 (unchanged)** |

The two builds (`build-a`, `build-b`, four seconds apart) agree byte-for-byte apart
from the COFF/PE/map timestamps; `hunt_drift.py` reports **OK** (the source on disk
compiles to the canonical `build-a` object). A concurrent lane's change to the same
member - inverting the `code` guard to `if (code != 0x14 && code != 0xa &&
code != 0x22) return;` - was folded by VC5 to the same code, so the drift check
still reports the code sections identical (only the debug frame records and symbol
table differ between two compiles of the same source).

### The structure, reproduced exactly (but measuring worse)
The target's tree is reproduced byte-for-byte in shape by an **outer `if` plus two
switches** — a two-case range switch in the low arm and a one-case switch in the
high arm — whose two default clauses are separate source statements and therefore
are *not* tail-merged by VC5:

```cpp
if (sender->id_ <= 0x636e6c31) {
    switch (sender->id_) {
    case 0x636e6c30:
    case 0x636e6c31:
        break;
    default:
        if (sender->id_ == 0x636e636c) goto shared;   /* folded to `je shared` */
        TControl::DoEvent(code, sender, event);
        return;
    }
} else {
    switch (sender->id_) {
    case 0x6f6b6179: { <yako body> break; }
    default:
        TControl::DoEvent(code, sender, event);
        return;
    }
}
shared:
    gGameAppStub->g47(GetWindow());
```

This form emits **exactly** the target's leaf structure — `ja` to the high leaf,
`jae`/`je` to the shared body, the low default inline at +0x56, the high leaf's
`cmp eax,0x6f6b6179; je` and its own inline default — but it loses the target's
parameter binding (`code`→EAX, `id_`→ECX, `sender`→EDX) and its EH prologue order,
so it measures **worse**: member 34/342, object total 5,004/5,256 ⇒ reverted.

### Shapes swept this round (all measured on the object, member equal / object total)
`default:` first or in the middle of the case list; `default:` in braces; two base
calls in one `default:`; a nested switch in the `default:` clause (VC5 folds it
back); a nested switch inside the `0x6f6b6179` case (folded back); the switch
default with an `if`/`else` whose branches are the same call under six different
conditions (`id_ == 0x6f6b6179`, `> 0x636e6c31`, `>= 0x636e6c30`, `<= 0x636e6c31`,
`< 0x636e6c30`, `>= 0x636e636c`) — all identical, 90/5,060; the same `if`/`else`
with the conditions on `code` (39/5,009); explicit if/else trees (29–74); `goto`
trees (19–37); nested switches in either arm (34/5,004); two switches with the
default clause nested in a third switch (36/5,006); named `id` locals; the outer
test inverted (`!(id_ > 0x636e6c31)`); event copies through a local; duplicated
(CSE-able) `id_` tests; the case labels reordered; the `0x636e636c` case moved
after the 'yako' case. Forty-one compilations in total.

### Wall status
The member now carries the target's two default blocks but is still not exact. The
residual is a single, fully identified divergence: **the EH prologue order and the
`code`/`sender` colouring**. The target loads its first parameter *after* the
register saves into the register that `this` has just vacated (`mov ebp,ecx;
mov ecx,[esp+0x18]`), while every candidate shape tried here hoists the parameter
load above the SEH store (`mov edx,[esp+4]; …; cmp edx,0x14`) and colours `sender`
ECX. The switch-value reservation survives in the kept shape (`id_`→EAX ✓) but the
parameter/`this` prologue pair does not: the two-case-switch form reproduces the
tree and the two defaults but loses the reservation, and the switch form keeps the
reservation but shares one default. Module state: **31/32 exact**, object total
**5,060/5,256**, `a`==`b` ✓, drift ✓.

## Round: UMultiplayerViews — round 5 (prologue-order residual, call-target sweep, semantic audit)

### Start-of-round integrity
- `hunt_drift.py .local/m5/modules/umultiplayerviews UMultiplayerViews.obj` → **OK**
  (the source on disk compiles to the canonical `build-a` object; the check compares
  the code sections only).
- Stale-evidence check: `tools/module_evidence.py --pad 16` re-run against
  `build-a` reproduces the stored `umpv-a.json` **byte-identically** → not stale.
- The member's own guard was read from the canonical object's disassembly (not
  from the source): `cmp edx,0x14; je; cmp edx,0xa; je; cmp edx,0x22; jne` — three
  tests, the target's order (0x14, 0xa, 0x22) and polarity ✓.

### The switch-default lever applied to the module's other members
The module has three switch statements; the lever (a `default:` clause spelled as two
explicit default paths) can only act where a default **body** is shared between leaves:

| member | switch | default in the target | lever applies? |
|---|---|---|---|
| `?DoIdle@TLoungeDialog` (789 B) | 6 cases on `GetStatus(i)` | **no default clause** — every case only assigns `category` | no |
| `?DoEvent@TLoungeDialog` (559 B) | cases `0x636e6c30/31`, `0x6a656469`, `0x6f6b6179`, `0x73656e64` | the default is a **three-way range chain**: three *separate* inline `NationalClick` blocks (target 0x595dec, 0x595e09, 0x595e26), no shared body | no |
| `?DoEvent@TMultiMessagePicture` (342 B) | 4 cases on `sender->id_` | **one shared body**, reached from two leaves | **yes — already applied** |

So the lever had exactly one member to act on in this module, and it is the one it is
already applied to. (The target's `?DoEvent@TLoungeDialog` default was read off the
target's own code to confirm this; that member stays byte-exact and untouched.)

### The call-target sweep, after the upstream fix
`tools/call_targets.py` (the fixed tool: a deleting destructor now answers a
vtable-storing callee) was run over all 32 code members with `--entry` in HEX, as
`members.json` spells it: **0 findings**, and the candidate's call count equals the
target's for every member — including the open member (**13 calls vs 13**). The
target's leaf call therefore resolves to the same function as ours ✓: the residual
is not a hidden "call to a different function".

### The residual, anatomised (region by region, relocation sites masked)
| region | target | candidate | verdict |
|---|---|---|---|
| +0x00..+0x06 | `mov eax,fs:0` | same | ✓ |
| +0x06..+0x22 | `push -1; push scope; push eax; mov fs:0,esp; push ebx; push ebp; mov ebp,ecx; mov ecx,[esp+0x18]; push esi; cmp ecx,0x14; push edi` | `mov edx,[esp+4]; push -1; push scope; push eax; cmp edx,0x14; mov fs:0,esp; push ebx; push ebp; push esi; push edi; mov ebp,ecx` | **the prologue order** — the target loads its first parameter *after* the register saves into the register `this` just vacated; ours hoists the load above the SEH store and colours `code`=EDX, `sender`=ECX |
| +0x25, +0x2a, +0x33, +0x37 | `cmp ecx,…`, `mov eax,[edx+0x1c]` | `cmp edx,…`, `mov eax,[ecx+0x1c]` | 4 single-byte register choices (the same single binding) |
| +0x40..+0x50 | `cmp eax,0x636e6c30; jae shared; cmp eax,0x636e636c; je shared` | same | ✓ the dispatch tree matches |
| +0x50..+0x80 | low leaf `je shared` + **default block #1**; high leaf `cmp eax,0x6f6b6179; je yako` + **default block #2** | `jne default; jmp shared` + one default block with an internal test and two calls | the default region (the target's two clean inline blocks) |
| +0x82..+0x124 (yako body) | `lea ecx,[esp+0x20]` (the CStr255 in the **dead `code` argument slot**) | `lea ecx,[esp+0x28]` (the CStr255 in the **dead `event` argument slot**) | 2 bytes — the dead-slot choice |
| the loop | `lea eax,[edi+0x626f7830]` — **no strength reduction** | same | ✓ the LSR lever does **not** apply to this member |

### Shapes swept this round (member equal / object total; the baseline is 90/286, 5,060/5,256)
| shape | member | object total | note |
|---|---|---|---|
| baseline (the shipped two-path default) | 90/286 | 5,060/5,256 | kept |
| the `CStr255` declared before the message pointer | 49/286 | 5,019/5,256 | the dead-slot order moved the wrong way |
| the aggregate form (a struct whose member is an object) | 9/286 | 4,979/5,262 | much worse: the aggregate's own slot displaces the dead argument slots |
| the aggregate form, scalar member first | 7/286 | 4,977/5,262 | worse still |
| the guard read through a block-scoped local (`long c = code;`) | 90/286 | 5,060/5,256 | VC5 propagates the copy: no change |
| the guard read through copies of `code` and `sender` | 90/286 | 5,060/5,256 | no change |
| the `id_` read through a local | 73/286 | 5,043/5,256 | the switch-value reservation is lost |
| two base-class calls in sequence in the default | 62/286 | 5,032/5,256 | the SEH store comes **first** (the target's order!) but the parameter lands in ESI and `this`→EBP moves late |
| the same with a local copy of the parameter | 62/286 | 5,032/5,256 | as above |
| the default's two paths with the returns inside the branches | 90/286 | 5,060/5,256 | identical to the baseline |
| the default's two paths through `this->TControl::DoEvent` | 90/286 | 5,060/5,256 | identical |
| the default's two paths with the condition on a local `id_` | 90/286 | 5,060/5,256 | identical |
| the default's condition on `code` | 34/290 | 5,004/5,260 | worse |
| the default's two paths through a static helper (inlined) | 90/286 | 5,060/5,256 | identical |
| the default's arguments passed through a POD aggregate | 90/286 | 5,060/5,256 | identical |
| one base-class call plus an unreachable second | 59/286 | 5,029/5,256 | worse |
| the default's two paths, the first guarded by `code == 0x14` | 34/290 | 5,004/5,260 | worse |
| two switches (outer `if`, 2-case low switch, 1-case high switch) | 34/342 | 5,004/5,256 | the target's **leaf structure exactly** (two clean inline defaults, no residual test) but the switch-value reservation and the prologue are lost |
| the same with the low default cloned | 36/342 | 5,006/5,256 | worse |
| the if-chain low part with a cloned default | 36/342 | 5,006/5,256 | worse |

Twenty-seven compilations this round. **The prologue-order residual did not move.**

### What the residual is, exactly
The target's member prologue is the classic VC5 member-function prologue:
`push ebx; push ebp; mov ebp,ecx; mov ecx,[esp+0x18]; push esi; cmp ecx,0x14; push edi`
— the first parameter is loaded *after* the register saves, into the register `this`
has just vacated. The shipped candidate hoists the load above the SEH store
(`mov edx,[esp+4]`) and colours `code`=EDX, `sender`=ECX. The two halves are
coupled: the load can only be hoisted because the parameter's register (EDX) is free
from the entry, whereas the target's parameter (ECX) is free only after
`mov ebp,ecx`, so the load must follow it. **Every shape that keeps the target's
prologue shares one default block, and every shape that clones the default block
loses the prologue** (the shipped two-path default hoists the load; the two-switch
form loses the switch-value reservation `id_`→EAX as well). The dead-argument-slot
form is the other half of the target: the target's `CStr255` sits in the dead `code`
argument slot (`[esp+0x20]`), ours in the dead `event` slot (`[esp+0x28]`) — one
slot choice away, and not reachable from the shapes tried.

### Semantic audit (per member)
The target's instructions were read member by member (the initial value of every
accumulator, each loop's trip count and start, each branch's condition and polarity,
the width of every operand and store, the order of the side effects, every early
exit) and compared with what our source computes:

- **31 code members: CLEARED** — byte-identical outside the relocation sites, so
  their semantics are the target's semantics by construction; the call counts match
  the target's for all of them (0/0, 1/1, 2/2, 3/3, 5/5, 7/7, 12/12, 13/13, 14/14,
  19/19, 20/20, 23/23, 35/35, 57/57).
- **17 data rows: CLEARED** — 187/187 bytes equal, 12/17 exact outside relocations
  (the five vtables are fully relocation-marked pointer tables).
- **`?DoEvent@TMultiMessagePicture`: FIXED (semantics identical, layout differs)** —
  the target computes: *guard* `code != 0x14 && code != 0xa && code != 0x22` →
  return; *dispatch* on `sender->id_`: `id > 0x636e6c31` → ( `id == 0x6f6b6179` →
  the 'yako' path, else one `TControl::DoEvent(code, sender, event)` and return );
  else `id >= 0x636e6c30` → shared, `id == 0x636e636c` → shared, else one
  `TControl::DoEvent(code, sender, event)` and return; *the 'yako' path*:
  `FindSubView(0x6d657367)`, construct a `CStr255`, one virtual call
  `[vtable+0x1e0]`, `mask = 0`, then a **6-iteration** loop `i = 0..5` over
  `FindSubView(0x626f7830 + i)` with two virtual tests (`[vtable+0x28]`,
  `[vtable+0x1d4]`) and `mask |= 1u << i`, then
  `gMultiplayerMgr->Method590de0(&text, mask, Helper586ea0())` and
  `gMultiplayerMgr->field66_ = 0`; *shared*: `gGameAppStub->g47(GetWindow())`.
  Our source computes **exactly this** — same guard, same dispatch order, same
  branch polarity, same trip count, same side-effect order, one base-class call on
  each default path, one return on each. The residual is therefore a pure
  layout/register difference: **no semantic guess remains in this member.**

### End-of-round integrity check
- drift check → **OK**; stored evidence re-derives byte-identically from `build-a` ✓;
  `umpv-a` and `umpv-b` summaries identical ✓ (the source's code did not change this
  round, so no canonical rebuild was required); input audit regenerated and clean
  (0 byte arrays, 0 inline-assembly lines, 0 hex-escaped literals, 0 number arrays,
  0 sequences found in the reference, 2,870 source lines) ✓.
- Member window: equal_unmasked **90/286**, first difference **+0x6**, differing
  **196**, masked 56, relocations 14; **built length 342 against the target's 342 →
  unchanged**; instruction count **target 107 / candidate 105**.
- Object total **5,060/5,256**, exact members **31/32** — the module is **not**
  closed.

## Exact ledger expectation

```
function 0x00594e40 21 _$E165
function 0x00594e70 21 _$E168
function 0x00594ea0 30 _$E171
function 0x00594ed0 11 _$E174
function 0x00594ef0 83 ?CreateObject@TLoungeDialog@@SGPAVCObject@@XZ
function 0x00594f70 6 ?GetRuntimeClass@TLoungeDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00594f90 38 ?Free@TLoungeDialog@@UAEXXZ
function 0x00594fd0 1202 ?DoPostCreate@TLoungeDialog@@UAEXPAVTDocument@@@Z
function 0x005955c0 789 ?DoIdle@TLoungeDialog@@UAEDW4IdlePhase@@@Z
function 0x005959b0 491 ?NationalClick@TLoungeDialog@@QAEXH@Z
function 0x00595c20 559 ?DoEvent@TLoungeDialog@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
function 0x00595ee0 360 ?YouHaveNewGameData@TLoungeDialog@@QAEXXZ
function 0x005960b0 83 ?CreateObject@TJoinSelectorDialog@@SGPAVCObject@@XZ
function 0x00596130 6 ?GetRuntimeClass@TJoinSelectorDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00596150 354 ?DoPostCreate@TJoinSelectorDialog@@UAEXPAVTDocument@@@Z
function 0x00596320 95 ?AddItem@TJoinSelectorDialog@@QAEXPBDK@Z
function 0x005963a0 20 ?GetSelection@TJoinSelectorDialog@@QAEKXZ
function 0x005963d0 100 ?DoEvent@TJoinSelectorDialog@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
function 0x00596460 113 ?CreateObject@TMadnessButton@@SGPAVCObject@@XZ
function 0x00596500 6 ?GetRuntimeClass@TMadnessButton@@UBEPAUCRuntimeClass@@XZ
function 0x00596520 44 ?DoPostCreate@TMadnessButton@@UAEXPAVTDocument@@@Z
function 0x00596560 195 ?CheckTheLook@TMadnessButton@@UAEXD@Z
function 0x00596670 83 ?CreateObject@TMultiMessagePicture@@SGPAVCObject@@XZ
function 0x005966f0 6 ?GetRuntimeClass@TMultiMessagePicture@@UBEPAUCRuntimeClass@@XZ
function 0x00596710 323 ?DoPostCreate@TMultiMessagePicture@@UAEXPAVTDocument@@@Z
function 0x005968c0 342 ?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
function 0x00596a80 83 ?CreateObject@TTCPIPDialog@@SGPAVCObject@@XZ
function 0x00596b00 6 ?GetRuntimeClass@TTCPIPDialog@@UBEPAUCRuntimeClass@@XZ
function 0x00596b20 701 ?DoPostCreate@TTCPIPDialog@@UAEXPAVTDocument@@@Z
function 0x00596e90 38 ?DoEvent@TTCPIPDialog@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
function 0x00596ed0 165 ?StuffValues@TTCPIPDialog@@QAEXVCStr255@@@Z
function 0x00596fb0 158 ?ExtractStuff@TTCPIPDialog@@QAEXAAVCStr255@@0@Z
data 0x006ed880 468 ??_7TLoungeDialog@@6B@
data 0x006edab8 464 ??_7TMultiMessagePicture@@6B@
data 0x006edce8 488 ??_7TMadnessButton@@6B@
data 0x006edf38 468 ??_7TJoinSelectorDialog@@6B@
data 0x006ee170 464 ??_7TTCPIPDialog@@6B@
data 0x007071e8 20 kStatusRsrcIDs
data 0x00707200 24 ?classTLoungeDialog@TLoungeDialog@@2UCRuntimeClass@@B
data 0x00707218 24 ?classTJoinSelectorDialog@TJoinSelectorDialog@@2UCRuntimeClass@@B
data 0x00707230 24 ?classTMadnessButton@TMadnessButton@@2UCRuntimeClass@@B
data 0x00707248 24 ?classTMultiMessagePicture@TMultiMessagePicture@@2UCRuntimeClass@@B
data 0x00707260 24 ?classTTCPIPDialog@TTCPIPDialog@@2UCRuntimeClass@@B
data 0x00707278 24 GTicks constants 1/64,576,-1
data 0x0074d124 13 ??_C@_0N@HFEM@TTCPIPDialog?$AA@
data 0x0074d134 21 ??_C@_0BF@MFIL@TMultiMessagePicture?$AA@
data 0x0074d150 15 ??_C@_0P@FCLA@TMadnessButton?$AA@
data 0x0074d164 20 ??_C@_0BE@POGO@TJoinSelectorDialog?$AA@
data 0x0074d17c 14 ??_C@_0O@NDLD@TLoungeDialog?$AA@
```

## Round: file-wide perturbation and parameter first-use sweep (no closure)

The restored best source and header stand. `?DoEvent@TMultiMessagePicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` remains **90/286**, with linked **first difference 6** and **240 differing bytes**. The module remains **31/32 exact outside relocations**, **5,060/5,256** object bytes equal; data remain **12/17 exact outside relocations** with **187/187** bytes equal. No exact member was lost.

The durable machine-readable tables are `/tmp/opencode/umpv_perturbations.json` (95 rows: declarations/types/globals/helpers at two placements and existing-class changes) and `/tmp/opencode/umpv_binding_probes.json` (nine focused first-use/binding rows). Per-row source/header snapshots are under `/tmp/opencode/umpv_perturb/` and `/tmp/opencode/umpv_binding/`. Every row was followed by a baseline restore and a drift check; every drift check returned `OK`.

### Perturbation table

Scores below are object `equal_unmasked_bytes/compared_unmasked_bytes`; `fd` and `db` are the linked report's first difference and differing bytes. The sibling `?DoEvent@TLoungeDialog@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` stays object-exact in every successful row (443/443); its nonzero linked fd/db are the already-masked relocation/call-address differences, not an object regression. `Module` is the number of exact code members out of 32 for that transient row. Build failures are retained with their compiler/linker error category here and their full output tails in the JSON.

| Row | Perturbation | Build | MultiMessage DoEvent | fd | db | Lounge DoEvent | fd | db | Module |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | `control` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 1 | `forward_struct` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 2 | `empty_struct` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 3 | `struct_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 4 | `struct_two_ints` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 5 | `struct_mixed_scalars` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 6 | `enum_three` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 7 | `union_scalars` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 8 | `empty_namespace` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 9 | `typedef_ulong` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 10 | `template_struct` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 11 | `class_ctor` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 12 | `class_virtual_dtor` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 13 | `static_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 14 | `extern_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 15 | `static_double` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 16 | `static_cstr` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 17 | `extern_cstr` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 18 | `helper_void_before` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 19 | `helper_int_before` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 20 | `helper_double_before` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 21 | `template_helper` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 22 | `extern_c_helper` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 23 | `namespace_static_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 24 | `struct_cstr_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 25 | `struct_two_cstr_members` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 26 | `union_cstr_member` | FAIL C2621 | — | — | — | — | — | — | — |
| 27 | `class_virtual_method` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 28 | `struct_reference_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 29 | `class_assignment` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 30 | `static_volatile_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 31 | `typedef_function_pointer` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 32 | `enum_class_unsupported` | FAIL C2065/C2236 | — | — | — | — | — | — | — |
| 33 | `helper_void_after` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 34 | `derived_gpoint` | FAIL C2504 | — | — | — | — | — | — | — |
| 35 | `derived_grect` | FAIL C2504 | — | — | — | — | — | — | — |
| 36 | `derived_ctor` | FAIL C2504 | — | — | — | — | — | — | — |
| 37 | `derived_virtual` | FAIL C2504 | — | — | — | — | — | — | — |
| 38 | `access_members` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 39 | `bitfields` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 40 | `align_mix` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 41 | `nested_struct` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 42 | `static_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 43 | `non_type_template` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 44 | `dynamic_point` | FAIL C2239/C2061 | — | — | — | — | — | — | — |
| 45 | `dynamic_rect` | FAIL C2239/C2061 | — | — | — | — | — | — | — |
| 46 | `dynamic_period` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 47 | `dynamic_ticks` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 48 | `dynamic_zero` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 49 | `derived_with_int_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 50 | `derived_with_cstr_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 51 | `helper_cstr_param` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 52 | `helper_cstr_return` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 53 | `enum_underlying_unsupported` | FAIL C2059 | — | — | — | — | — | — | — |
| 54 | `extern_c_static_invalid` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 55 | `call_operator` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 56 | `conversion_operator` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 57 | `static_mgr_pointer` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 58 | `static_app_pointer` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 59 | `static_void_pointer` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 60 | `static_const_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 61 | `filetop_forward_struct` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 62 | `filetop_empty_struct` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 63 | `filetop_struct_scalars` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 64 | `filetop_struct_two_cstr` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 65 | `filetop_enum` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 66 | `filetop_union` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 67 | `filetop_namespace` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 68 | `filetop_typedef` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 69 | `filetop_template` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 70 | `filetop_nontype_template` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 71 | `filetop_class_ctor` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 72 | `filetop_class_virtual` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 73 | `filetop_class_members` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 74 | `filetop_bitfields` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 75 | `filetop_nested` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 76 | `filetop_static_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 77 | `filetop_extern_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 78 | `filetop_static_double` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 79 | `filetop_static_cstr` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 27/32 |
| 80 | `filetop_static_mgr` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 81 | `filetop_helper_void` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 82 | `filetop_helper_int` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 83 | `filetop_helper_cstr` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 84 | `filetop_extern_c_helper` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 85 | `class_static_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 27/32 |
| 86 | `class_method_declaration` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 87 | `class_inline_method` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 88 | `class_enum_typedef` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 89 | `class_virtual_method` | FAIL LNK2001 | — | — | — | — | — | — | — |
| 90 | `class_int_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 30/32 |
| 91 | `class_cstr_member` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 30/32 |
| 92 | `class_ctor` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 31/32 |
| 93 | `class_changed_base` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 30/32 |
| 94 | `class_added_base` | OK | 90/286 | 6 | 240 | 443/443 exact | 81 | 87 | 30/32 |

**Sweep result:** all 85 successful rows leave the open member at exactly 90/286, fd 6, db 240 and the exact sibling at 443/443. This includes the file-top placement family, which genuinely places the declarations before the sibling body. The 10 failed rows are unsupported/ill-formed VC5 constructs or one unresolved added virtual, not accepted source changes. Global-object and existing-class layout probes can temporarily reduce the module exact count to 27–30 by moving other rows; they do not improve either tracked function and were reverted.

### First-use and binding probes

The baseline already reads `code` before `sender`. A genuinely sender-first function-wide `const unsigned long &idRef = sender->id_` is not inert: it corrects the candidate's `code`/`sender` swap to the target's ECX/EDX binding. It nevertheless schedules the sender load immediately after the SEH store, loads/compares `code` later than the target, retains the redundant default test and the `[esp+0x28]` string slot, and measures worse at 82/286. Narrowing the declaration to a value, changing its scope, inverting the guard, using the dispatch pivot in the default, or combining it with the outer-two-switch shape did not improve the best candidate.

| Row | Probe | MultiMessage DoEvent | fd | db | Lounge object result | Module |
|---:|---|---:|---:|---:|---|---:|
| 0 | `id_ref_before` | 82/286 | 9 | 243 | 443/443 exact | 31/32 |
| 1 | `id_value_before` | 75/286 | 9 | 254 | 443/443 exact | 31/32 |
| 2 | `sender_ptr_ref_before` | 90/286 | 6 | 240 | 443/443 exact | 31/32 |
| 3 | `sender_obj_ref_before` | 90/286 | 6 | 240 | 443/443 exact | 31/32 |
| 4 | `id_ref_inner_scope` | 90/286 | 6 | 240 | 443/443 exact | 31/32 |
| 5 | `id_ref_before_inverted_guard` | 82/286 | 9 | 243 | 443/443 exact | 31/32 |
| 6 | `id_ref_default_pivot_gt` | 82/286 | 9 | 243 | 443/443 exact | 31/32 |
| 7 | `id_ref_default_pivot_le` | 82/286 | 9 | 243 | 443/443 exact | 31/32 |
| 8 | `id_ref_outer_two_switches` | 14/286 | 8 | 323 | 443/443 exact | 31/32 |

### Walls and final integrity

- **Declaration perturbation wall:** none of the successful file-wide additions at either placement changes either tracked member. Adding declarations before the sibling does not expose a sibling allocation variant.
- **Existing-class/global-object wall:** these can disturb unrelated exact rows, but do not change the open member or its exact sibling. They are therefore not viable allocation levers for this residual and were reverted.
- **First-use wall:** only the function-wide `id_` reference changes the register colors. It fixes one residual while worsening the prolog schedule and total match; all such variants were reverted.
- **Default/slot wall:** the redundant default comparison and `CStr255` at `[esp+0x28]` remain. The previously measured aggregate and materialized-BOOL regressions stand.

No source or header change was accepted, so canonical builds, canonical evidence and the input audit were not regenerated; this `RESULT.md` was updated solely to preserve the requested sweep. The existing canonical objects remain equal outside the COFF timestamp (`a==b` outside offset 4). Their SHA-256 values are:

- `build-a/UMultiplayerViews.obj`: `7ddf9358c033ad6479b7217a4a31a77c3dfeb9b2eb2cd8d4bec8b6d5b13726f3`
- `build-b/UMultiplayerViews.obj`: `4b6e54a14db9a749e98d1cf1a09985aa12c8d892a150357feef15ee58458ccd2`

Final verification evidence is `/tmp/opencode/umpv-ev3/umpv.json`, `/tmp/opencode/umpv-ev3/umpv-public.json`, and `/tmp/opencode/umpv-ev3/reports-umpv/`; final drift is **OK**. No closure was banked, so no new call-target check is reported.

## Round 4: combined binding, aggregate-slot, and default-pivot probes (no closure)

The 95-row perturbation table above is unchanged (85 successful builds, 10 failures), and `/tmp/opencode/umpv_perturbations.json` is byte-for-byte preserved. No source or header change was accepted. The open member remains **90/286**, linked **fd 6**, **db 240**; the exact sibling remains **443/443**.

### Step 1: what the function-wide `id_` reference moves

`const unsigned long &idRef = sender->id_` again measures **82/286**, **fd 9**, **db 243**. It corrects `code`→ECX and `sender`→EDX and gives the target's SEH-first setup. Relative to the member entry, however, it loads `sender` at **+0x15**, before `push ebx`, whereas the target waits until **+0x32** after the code guard. It loads `code` at **+0x1e**, after `push esi`, against the target's **+0x19** before that push, and compares `code` at **+0x23**, after `push edi`, against the target's **+0x1e** before that push. The `CStr255` stays at **[esp+0x28]**. Disassembly: `/tmp/opencode/umpv_r4_idref.asm`.

### Steps 2–4: aggregate and default-arm combinations

All successful rows kept the sibling at 443/443 and the module at 31/32; every probe was followed by a baseline restore and drift `OK`. Slot values are the function's `lea ecx,[esp+...]` string addresses in candidate order. Machine-readable rows and per-row disassemblies/maps are in `/tmp/opencode/umpv_r4_combinations.json` and `/tmp/opencode/umpv_r4_combinations/`.

| Probe | Equal/compared | fd | db | String slots (hex) | `okay` compares |
|---|---:|---:|---:|---|---:|
| `idref_holder_explicit` | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 | 2 |
| `idref_holder_implicit` | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 | 2 |
| `idref_aggregate_text_then_mask` | 17/294 | 9 | 314 | 0xc, 0xc, 0x10, 0xc | 2 |
| `idref_aggregate_mask_then_text` | 16/294 | 9 | 314 | 0x10, 0x10, 0x14, 0x10 | 2 |
| `idref_mask_before_text` | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 | 2 |
| `idref_text_before_msg` | 42/286 | 9 | 289 | 0x28, 0x28, 0x28 | 2 |
| `idref_direct_msg` | 42/286 | 9 | 289 | 0x28, 0x28, 0x28 | 2 |
| `idref_default_pivot_gt` | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 | 1 |
| `idref_default_pivot_le` | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 | 1 |
| `idref_holder_explicit_pivot` | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 | 1 |
| `idref_aggregate_text_mask_pivot` | 17/294 | 9 | 314 | 0xc, 0xc, 0x10, 0xc | 1 |
| `idref_aggregate_mask_text_pivot` | 16/294 | 9 | 314 | 0x10, 0x10, 0x14, 0x10 | 1 |
| `idref_holder_direct_msg` | 42/286 | 9 | 289 | 0x28, 0x28, 0x28 | 2 |

The object-only holder, whether explicit or implicit, is code-inert. Carrying mask storage in the aggregate introduces `sub esp,8`, moves the string down to 0x0c/0x10 rather than the target's 0x20, and loses the mask's EBX allocation. It does restore the relative ordering `code` load → `push esi` → comparison → `push edi`, but the added frame and lost register are catastrophic. Moving the mask declaration is inert; moving the string before the message pointer or removing the message-pointer local both regress to 42/286.

The pivot default arms reduce the literal `cmp ...,0x6f6b6179` count from two to one, but **do not remove the recomputed default test**: VC5 emits `cmp eax,0x636e6c31` at the merged default instead. Consequently their byte metrics are unchanged. The all-three rows therefore inherit the same prolog/slot wall rather than composing three independent fixes.

### Extra-local and object-marker slot probes

Rows and diagnostics are preserved in `/tmp/opencode/umpv_r4_slot_probes.json` and `/tmp/opencode/umpv_r4_slots/`.

| Probe | Build | Equal/compared | fd | db | String slots (hex) |
|---|---|---:|---:|---:|---|
| `idref_event_ptr_ref` | OK | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 |
| `idref_event_obj_ref` | FAIL (incomplete `TEvent`) | — | — | — | — |
| `idref_event_copy` | OK | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 |
| `idref_code_ref` | OK | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 |
| `idref_text_ref` | OK | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 |
| `idref_text_ptr` | OK | 82/286 | 9 | 243 | 0x28, 0x28, 0x28 |
| `idref_empty_marker_after` | OK | 20/286 | 9 | 311 | 0x10, 0x10, 0x10 |
| `idref_empty_marker_before` | OK | 20/286 | 9 | 311 | 0x14, 0x14, 0x14 |
| `idref_empty_marker_implicit` | OK | 20/286 | 9 | 311 | 0x10, 0x10, 0x10 |
| `idref_empty_marker_pivot` | OK | 20/286 | 9 | 311 | 0x10, 0x10, 0x10 |
| `idref_event_holder` | OK | 19/290 | 9 | 314 | 0x10, 0x10 |
| `idref_mask_ref_holder` | OK | 21/294 | 9 | 310 | 0xc, 0x10, 0xc |

`event`, `code`, and text aliases are inert. Empty marker objects are not storage-free to this allocator: their aggregates produce slots 0x10/0x14 and 20/286. Carrying an event or mask reference similarly produces real frame storage and scores 19–21/286. There is no unused stack local to delete: the baseline mask remains in EBX, the message pointer in ESI, and the differing string location is the allocator's choice between dead argument slots.

### Final integrity

- Module: **31/32** exact outside relocations, **5,060/5,256** object bytes equal.
- Data: **12/17** exact outside relocations, **187/187** unmasked bytes equal.
- Canonical objects: **a==b outside the COFF timestamp**.
- Final drift: **OK**; source and header match `/tmp/opencode/umpv_r4_best.cpp` and `/tmp/opencode/umpv_r4_best.h`.
- No closure was banked, so no new call-target result is reported.

No canonical rebuild, canonical evidence regeneration, or audit regeneration was required because the source did not change. Final verification evidence: `/tmp/opencode/umpv-ev4/umpv.json`, `/tmp/opencode/umpv-ev4/umpv-public.json`, and `/tmp/opencode/umpv-ev4/reports-umpv/`.

Canonical object SHA-256s:

- `build-a/UMultiplayerViews.obj`: `7ddf9358c033ad6479b7217a4a31a77c3dfeb9b2eb2cd8d4bec8b6d5b13726f3`
- `build-b/UMultiplayerViews.obj`: `4b6e54a14db9a749e98d1cf1a09985aa12c8d892a150357feef15ee58458ccd2`

## Round 5: executable `code`-first ordering and tree/reference combinations (no closure)

The best source and all earlier durable tables stand. The open member remains **90/286**, **fd 6**, **db 240**; the exact sibling remains **443/443**. The 95-row perturbation table and round-4 combination/slot JSON artifacts are byte-for-byte preserved.

### Actual guard-first forms

The source distinction tested here was an executable `code` guard before a function-scope `idRef`, with dispatch outside the guard, rather than an `idRef` declaration before the existing positive guard. Early-return and forward-`goto` pivot guards were both measured. Rows, source snapshots, maps and disassemblies are in `/tmp/opencode/umpv_r5_order_probes.json` and `/tmp/opencode/umpv_r5_order/`; every restore returned drift `OK`.

| Probe | Equal/compared | fd | db | First string slot | Module exact |
|---|---:|---:|---:|---:|---:|
| `early_return_then_idref` | 90/286 | 6 | 240 | 0x28 | 31/32 |
| `code_ref_before_idref` | 82/286 | 9 | 243 | 0x28 | 31/32 |
| `code_value_before_idref` | 82/286 | 9 | 243 | 0x28 | 31/32 |
| `goto_code_pivot_then_idref` | 90/286 | 6 | 240 | 0x28 | 31/32 |
| `goto_two_code_pivots_then_idref` | 90/286 | 6 | 240 | 0x28 | 31/32 |
| `goto_code_pivot_code_ref` | 90/286 | 6 | 240 | 0x28 | 31/32 |
| `tree_idref_positive_guard` | 18/290 | 8 | 317 | 0x28 | 31/32 |
| `tree_early_guard_then_idref` | 37/290 | 9 | 297 | 0x28 | 31/32 |
| `tree_goto_guard_then_idref` | 37/290 | 9 | 297 | 0x28 | 31/32 |
| `tree_code_ref_before_idref` | 18/290 | 8 | 317 | 0x28 | 31/32 |
| `switch_idref_default_pivot` | 82/286 | 9 | 243 | 0x28 | 31/32 |

The early-return and both `goto` forms fold to the 90/286 baseline. Once `code` is first, the later reference is propagated away: `code` remains EDX and `sender` ECX. Putting `codeRef`, a code value, or `register codeReg` before `idRef` instead gives the old 82/286 shape, with `sender` still loaded first. Thus neither reference order nor an actual early pivot composes the two effects.

The explicit two-default tree does not recover the switch-value reservation. With the early guard it measures **37/290** and binds **`code`→EAX, `id_`→ECX, `sender`→EDX**; with the reference before the positive guard it measures 18/290 and loses the same reservation. The target needs `id_`→EAX from the switch and ECX freed by an early `this`→EBP copy. Early guards leave that copy late; putting `idRef` first frees ECX but hoists `sender`. No tested shape does both.

### Receiver, register, and direct-switch/default-reference controls

Rows are preserved in `/tmp/opencode/umpv_r5_allocator_probes.json` and `/tmp/opencode/umpv_r5_allocator/`.

| Probe | Build | Equal/compared | fd | db | First string slot |
|---|---|---:|---:|---:|---:|
| `early_switch_direct_default_ref` | OK | 54/286 | 6 | 282 | 0x28 |
| `before_switch_direct_default_ref` | OK | 38/286 | 6 | 298 | 0x28 |
| `early_self_pointer` | OK | 90/286 | 6 | 240 | 0x28 |
| `early_self_reference` | FAIL C2819/C2227 (`self->` on a reference) | — | — | — | — |
| `early_self_register` | OK | 90/286 | 6 | 240 | 0x28 |
| `before_idref_self_pointer` | OK | 82/286 | 9 | 243 | 0x28 |
| `early_register_code` | OK | 90/286 | 6 | 240 | 0x28 |
| `before_idref_register_code` | OK | 82/286 | 9 | 243 | 0x28 |
| `before_id_pointer` | OK | 82/286 | 9 | 243 | 0x28 |
| `early_sender_ref_then_idref` | OK | 90/286 | 6 | 240 | 0x28 |
| `before_sender_obj_and_idref` | OK | 82/286 | 9 | 243 | 0x28 |
| `early_self_reference_dot` | OK | 90/286 | 6 | 240 | 0x28 |

The ill-formed receiver-reference row was corrected separately to `self.` (`early_self_reference_dot`) and is inert at 90/286. Receiver pointers/references and register qualifiers do not alter allocation. Keeping the switch on `sender->id_` while restricting the reference to the default regresses to 54/286 (early guard) or 38/286 (reference first). An `id_` pointer and sender-object reference are equivalent to the existing reference shapes.

Every successful order/allocation shape keeps the first string slot at **[esp+0x28]**. The slot is therefore not corrected merely by making the `code` guard execute first; the previous aggregate wall stands.

### Final integrity

- Module: **31/32** exact outside relocations, **5,060/5,256** object bytes equal.
- Data: **12/17** exact outside relocations, **187/187** unmasked bytes equal.
- Canonical objects: **a==b outside the COFF timestamp**.
- Final drift: **OK**; source/header match `/tmp/opencode/umpv_r5_best.cpp` and `/tmp/opencode/umpv_r5_best.h`.
- No closure was banked, so no new call-target result is reported.

No source change was accepted, so canonical builds, canonical evidence and the input audit were not regenerated. Final evidence is `/tmp/opencode/umpv-ev5/umpv.json`, `/tmp/opencode/umpv-ev5/umpv-public.json`, and `/tmp/opencode/umpv-ev5/reports-umpv/`.

Canonical object SHA-256s:

- `build-a/UMultiplayerViews.obj`: `7ddf9358c033ad6479b7217a4a31a77c3dfeb9b2eb2cd8d4bec8b6d5b13726f3`
- `build-b/UMultiplayerViews.obj`: `4b6e54a14db9a749e98d1cf1a09985aa12c8d892a150357feef15ee58458ccd2`

## Round 6 (2026-12-31, lane session): the reference-alias ASSIGN trick, code reference alone, const parameters (no closure)

The brief directed a first experiment from another module's discovery: "an
assignment through a reference hides the field identity from VC 5.0's
scheduler". In this member the only field assignment is
`gMultiplayerMgr->field66_ = 0`; the other two untried single levers (a
function-scope `code` reference without the `idRef`, and const-qualified
parameters) were measured alongside it. Every row: one shape per build, whole
module re-measured, snapshot restored, drift checked (`OK` after every row).
Rows, sources, maps and disassemblies: `/tmp/opencode/umpv_r6_field66_probes.json`
and `/tmp/opencode/umpv_r6_field66/`.

| Probe | Base | Equal/compared | fd | db | len | verdict |
|---|---|---:|---:|---:|---|---|
| `f66_ref_funcscope_canon` | canonical | 18/286 | 0 | 317 | 342/342 | REJECTED (materializes; semantically early bind) |
| `f66_ref_okayside_canon` | canonical | 90/286 | 6 | 240 | 342/342 | INERT (folds to canonical) |
| `code_ref_only_canon` | canonical | 90/286 | 6 | 240 | 342/342 | INERT |
| `const_params_canon` | canonical | 90/286 | 6 | 240 | 342/342 | INERT |
| `idref_f66_ref_funcscope` | idref | 18/286 | 0 | 317 | 342/342 | REJECTED |
| `idref_f66_ref_okayside` | idref | 82/286 | 9 | 243 | 342/342 | INERT (pure idref family) |
| `idref_f66_ref_dispatch` | idref | 12/286 | 6 | 324 | 342/342 | REJECTED |

Findings:

- The trick does not transfer to this member. At function scope
  `char &field66Ref = gMultiplayerMgr->field66_;` is NOT folded: VC5
  materializes the reference (`mov eax,ds:mgr; add eax,0x66; mov
  [esp+0x10],eax`), pushes `this` into EBX, adds a `push ecx`, and the whole
  prologue/register shape collapses (fd=0, 18/286). It also binds the
  *pointer's value* at entry, one load the target never makes — a semantic
  divergence on top of the byte loss. Beside the assignment the reference
  folds away and measures byte-identical to its base. The alias-assign lever
  is CLOSED for this member in both placements.
- A function-scope `const long &codeRef = code;` alone (no `idRef`) is inert:
  VC5 substitutes the parameter immediately and does not delay the code load.
  Const-qualified parameters (top-level cv, still an override) are inert.
- Call-target sweep (mechanical audit half) on the canonical object:
  `tools/call_targets.py --entry 0x5968c0 --size 342` reports
  **candidate_calls 6, target_calls 6, findings 0** — the direct-call sets
  match exactly (2× `TControl::DoEvent`, CStr255 ctor/dtor,
  `Helper586ea0`, `Method590de0`); the member is not missing code.
- Brief cross-lane note: the "rotation" paragraph in this round's brief
  (`i1` in EAX seeded from a `rep stosd` zero, `[edx+esi+X]`, `mov
  [esp+0x14],eax`) does not describe this member — the target's loop counter
  is EDI seeded by `xor edi,edi`, the only `[esp+0x18]`-family stores are EH
  trylevel writes that both sides emit identically, and there is no memset
  fill (the CStr255 constructor is a call). That text appears to belong to
  another lane; the levers were still measured here on their own merits.

Semantic audit (all forms touched this round, and the canonical): the target
computes — guard `code∈{0x14,0xa,0x22}` else silent return; dispatch on
`sender->id_`: {0x636e6c30, 0x636e6c31, 0x636e636c} → `g47(GetWindow())`;
0x6f6b6179 → FindSubView("mesg"), CStr255 ctor, `v120(text)`, mask=0, 6
iterations of `box{i}` → `mask |= 1<<i` when `IsEnabled() && v117()`,
`Method590de0(&text, mask, Helper586ea0())` (Helper evaluated first),
`field66_=0` (byte store), CStr255 dtor, then `g47(GetWindow())`; default →
`TControl::DoEvent(code, sender, event)` twice (once per tree leaf, no
recomputed test) and return WITHOUT g47. Our source computes exactly this in
every spelling above; the two explicit default paths are pure duplication of
one call (no behavioral difference); `id_` re-reads are value-stable between
the load and the recompute (no intervening side effects). Verdict: **CLEARED**
(byte-level residuals are allocation/scheduling only). No guess shipped.

Final integrity: tree restored to canonical (hash match), drift `OK`,
module **31/32**, **5,060/5,256**, data **12/17** / **187/187**, a==b unchanged
(canonical builds untouched). Evidence for the rows: `/tmp/opencode/umpv-ev6/`.

## Round 7 (2026-12-31, lane session): default-less switch, returns inside the default branches, global-pointer-as-local (no closure)

Three untried structural shapes, each measured on the canonical base and on the
idref base (`/tmp/opencode/umpv_r4_idref.cpp`). One shape per build, drift `OK`
after every restore. Rows, sources, maps, disassemblies:
`/tmp/opencode/umpv_r7_shape_probes.json`, `/tmp/opencode/umpv_r7_shapes/`.

| Probe | Base | Equal/compared | fd | db | len | insns | rel | verdict |
|---|---|---:|---:|---:|---|---:|---:|---|
| `no_default_basecall_canon` | canonical | 73/290 | 9 | 259 | 342/342 | 118/107 | 13 | REJECTED (one shared call block + jumps) |
| `default_return_inside_canon` | canonical | 90/286 | 6 | 240 | 342/342 | 105/107 | 14 | INERT (folds to canonical) |
| `mgr_local_after_call_canon` | canonical | 58/286 | 6 | 277 | 342/342 | 106/107 | 14 | REJECTED (negative) |
| `no_default_basecall_idref` | idref | 43/290 | 9 | 289 | 342/342 | 118/107 | 13 | REJECTED |
| `default_return_inside_idref` | idref | 82/286 | 9 | 243 | 342/342 | 105/107 | 14 | INERT (folds to idref family) |
| `mgr_local_after_call_idref` | idref | 51/286 | 9 | 279 | 342/342 | 106/107 | 14 | REJECTED |

Findings:

- Removing the `default` clause and placing the base call after the switch
  gives one shared call block reached by two jumps (13 relocations, 118
  instructions) — closer to nothing; the tree generator still never clones a
  default body into a non-final leaf in any spelling measured so far.
- Returns inside the two default branches fold byte-identically to their base
  forms. The merged default is insensitive to that brace/return shape.
- The global-pointer-as-local lever (`TMultiplayerMgr *const mgr =
  gMultiplayerMgr;` taken after the call, field66 written through it) is
  NEGATIVE on this member (58/51): the named local changes the tail reload
  register and the dtor lea placement for the worse. The target's two fresh
  `gMultiplayerMgr` loads (one per use) are best reproduced by the plain
  two-use spelling.
- Instruction-count scoreboard (bounded by the built length): target 107,
  canonical 105 — the two missing instructions are the second default leaf's
  `mov eax,[esp+0x28]`/`call` group versus the merged recompute form.

Semantic audit: all six variants compute the target behavior exactly (the
default-less form routes non-case values through the fall-through base call +
return; goto/label routing reaches the same g47 tails). Verdict **CLEARED**;
nothing landed, canonical unchanged.

Final integrity: tree restored to canonical (hash match), drift `OK`, module
**31/32**, **5,060/5,256**, data **12/17** / **187/187**, a==b unchanged.
Evidence for the rows: `/tmp/opencode/umpv-ev7/`.

## Round 8 (2026-12-31, lane session): the o1 family recomposed (no closure — member PARKED on a sharpened wall)

Round 2's `umpv-o1` was the only form that ever reproduced the target prologue
byte-for-byte and its colors (`code`=ECX, `sender`=EDX) without the idRef: all
four case values trivial (`goto`), the okay body outside the switch. Its gaps:
one shared default block (15 relocations vs the target's 14), a duplicated
`g47` tail (352 B). This round composed that skeleton with (a) a single `g47`
tail via an `okay:` label between the switch and `end:`, (b) the round-3
two-explicit-default-paths trick, (c) the function-scope idRef. One shape per
build, drift `OK` after every restore. Rows, sources, maps, disassemblies:
`/tmp/opencode/umpv_r8_o1_probes.json`, `/tmp/opencode/umpv_r8_o1/`.

| Probe | Equal/compared | fd | db | len | insns | rel | verdict |
|---|---:|---:|---:|---|---:|---:|---|
| `o1_nodup` (single tail) | 73/290 | 9 | 259 | 342/342 | 118/107 | 13 | REJECTED — collapses to the no-default shape |
| `o1_nodup_twopath` | 90/286 | 6 | 240 | 342/342 | 105/107 | 14 | INERT — byte-identical to canonical |
| `o1_nodup_idref` | 43/290 | 9 | 289 | 342/342 | 118/107 | 13 | REJECTED |
| `o1_nodup_twopath_idref` | 82/286 | 9 | 243 | 342/342 | 105/107 | 14 | INERT — folds to the idref family |
| `o1_dup_twopath` | 45/285 | 6 | 291 | 342/342 | 106/107 | 15 | REJECTED |
| `o1_dup_twopath_idref` | 38/285 | 10 | 292 | 342/342 | 106/107 | 15 | REJECTED |

(A first attempt at rows 0-3 failed to compile: the un-braced okay body made
`goto end` cross its declarations, C2362 under /GX; re-run with the body in its
own block. The failed rows wrote no object bytes; tree hash verified
before/after.)

Findings:

- o1's prologue-exactness does NOT survive any change to the default body:
  `o1_dup_twopath` is back to the canonical-style prologue (`code`=EDX loaded
  at entry, four pushes before the `this` copy). The o1 colors are tied to its
  single-call default; the two-path trick and the o1 skeleton are mutually
  destructive.
- The canonical 90/286 shape is now an attractor reached by THREE independent
  source spellings (the round-3 switch form, the round-5 unwrapped idref
  forms, and `o1_nodup_twopath`) — the canonical bytes are robust, not
  accidental.
- Every measured shape still clusters into four byte-forms: canonical (90,
  right layout, wrong colors, merged default), idref (82, target colors,
  sender load hoisted, merged default), no-default/o1-nodup (73, one shared
  call block, 13 relocations), and collapsed forms (≤58). The target combines
  the switch's EAX reservation with two inline leaf default blocks and
  sender claiming EDX before the code temp; after ~230 shapes over rounds
  1-8, no single-TU spelling produces any two of the three without losing the
  third:
  * two leaf blocks ⇔ if/else tree ⇔ no tree generator ⇔ no EAX reservation
    (`code`→EAX as the first temp, `id_`→ECX after `sender`→EDX);
  * EAX reservation ⇔ switch ⇔ default emitted once at the final else-leaf
    (jumped to by the others) or merged behind a recomputed test (two-path
    trick);
  * `sender`→EDX before the code temp ⇔ the function-scope idRef ⇔ the sender
    load emitted at binding (entry), which the target never does.
  Per the rules this is a **WALL**: the member is parked at 90/286
  (fd 6, db 240), and the canonical source (the best known shape) stands.

Semantic audit (rounds 6-8, all 21 fresh variants): every spelling computes
the target behavior exactly — guard {0x14, 0xa, 0x22}, dispatch table
{30/31/cnc → g47, yako → body+g47, default → base call + return}, mask loop 6
iterations, byte store to `field66_`, CStr ctor/dtor pairing, Helper evaluated
first. Verdict **CLEARED**; the byte residual is compiler allocation and
scheduling only. The call-target sweep (canonical) matches 6/6 with 0
findings. No guess shipped; nothing landed.

Final integrity (end of round): tree `src/` ≡ `/tmp/opencode/umpv_r5_best.cpp`
/ `umpv_r5_best.h` / `umpv_host_before_r1.cpp` (hash match); drift check run
twice at the end — `OK` both times; `build-a` ≡ `build-b` outside the COFF
timestamp (code 0 differing bytes, 7,570/7,570); module **31/32** exact
outside relocations, **5,060/5,256** object bytes, data **12/17**, **187/187**;
canonical object SHA-256s unchanged:
- `build-a/UMultiplayerViews.obj`: `7ddf9358c033ad6479b7217a4a31a77c3dfeb9b2eb2cd8d4bec8b6d5b13726f3`
- `build-b/UMultiplayerViews.obj`: `4b6e54a14db9a749e98d1cf1a09985aa12c8d892a150357feef15ee58458ccd2`

Round evidence: `/tmp/opencode/umpv-ev6/`, `/tmp/opencode/umpv-ev7/`,
`/tmp/opencode/umpv-ev8/`; probe JSONs
`/tmp/opencode/umpv_r6_field66_probes.json`,
`/tmp/opencode/umpv_r7_shape_probes.json`,
`/tmp/opencode/umpv_r8_o1_probes.json`.


## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added local link stand-in `void TEvent::Process() {}` to `src/host.cpp`. `src/UMultiplayerViews.cpp` untouched.
- **`_$E` remap:** all 4 `_$E` labels shifted +1 (`_$E165→_$E166`, `_$E168→_$E169`, `_$E171→_$E172`, `_$E174→_$E175`); `members.json` updated.
- Before → after (build-a / build-b identical modulo COFF timestamp): object **31/32**
  exact outside relocations (**5060/5256** B, 1 raw exact, 1276 reloc B),
  linked **1/32** exact (**20** B; **1/32** padded, **32** B),
  gaps **1/1** exact (16 B, 0 layout diffs),
  data **12/17** exact outside relocs (7 raw exact, 187/187 B, 2412 reloc B);
  0 object-field diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline. Host-link address jitter shifted ±1 byte coincidences on non-exact linked rows (0 exact-linked or unmasked-data regressions).
- Input audit regenerated (`source_files=4`, `source_lines=2947`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=12/13` in reference — only `#include "tcommand.h"` new; `empty_bodies` +2 from `TEvent::Process()`). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated
  (`umpv-{a,b}.json`, `-public.json`, `reports-umpv-{a,b}/`, `input_audit_umpv_{private,public}.json`).
- Canonical digests (`umpv-{a,b}-public.json`): `identity.module` `fee595477e4ec6a8266c0026709926d30e664b78f2aba6c79c4d297925d755e6` (unchanged);
  `build-a` object `46a93c076cec6f9247d2636f91fded1b32bb4bd932b47da8f353dd6be9ab6d3f`, exe `da2707b344f534a9ad1745965c1a771da4a5130c4c95476cb71ffb8e8bb683ca`;
  `build-b` object `6f4f3934d27f94b70afcce0edb65e21bcf15d281ec74937b325ed128d822fa3a`, exe `828ab4f8887898ad48c47ac8f94df8b2f148b9b2636492a3ed782c8db3b95363`.
