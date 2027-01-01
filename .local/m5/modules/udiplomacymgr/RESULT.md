# UDiplomacyMgr.obj module result (private)

## Round 16 (73 → 75 exact outside relocations; +535 equal unmasked object bytes; ?GetFavorite(JJDF) AND ?AreGPSWithCommonEnemy CLOSED, both length-exact by the §5 built_stripped rule; evidence regenerated under the post-70da921 convention first)

REPEAT round 16, owner-approved scope: item 1 was Round 14's named `?GetFavorite@TDiplomacyMgr@@QAEJJDF@Z` (target 0x5265b0–0x526708, 344 B window; the JJDF-arg overload, NOT GetFavoriteTradePartner). It closed in one probe; the one-more rule then took the smallest non-walled residual, `?AreGPSWithCommonEnemy@TDiplomacyMgr@@QAEDFFPAH@Z` (0x522cf0, 359 B, linked differing 325 — the next unwalled member after it, Compare/INWAP/GetTradeOrder/the IsIn* trio/GFTP, is behind recorded walls). BOTH closed. No recorded wall was touched.

**Measurement-convention fold (measurement-only, before any edit):** the stored `udip-{a,b}.json` predated tool commit 70da921, so both sides were re-measured with the CURRENT tool against the round-15 canonical build (verified: pinned target SHA `63346490…` IDENTICAL, source at the round-15 hashes `748f3b24…`/`c7bf4bd0…`/`5c1d99d4…`, build-a/b objects SHA `15318b7f…`/`46fee21e…` = the stored identity), to temp, A==B verified per member (0 mismatches over 111 rows), then folded over the stored pair (+public, +reports). No exact-flag shifts; the only deltas were the F8-history window restorations on untouched members (IsActionAllowed 300→1643 compared, FinishDiploPhase 92→1208, InitializeTables 824→967, StartDiploPhase 776→823, FreeColoniesOf 440→504, CalculateRatings 404→426, AreInEstablishedWar 116→126, Compare 200→201 — all ±convention). New baseline: object 5,242/14,787, 73/102 exact, reloc 1,685.

**1. ?GetFavorite@TDiplomacyMgr@@QAEJJDF@Z 30/296 → 296/296 (object) — EXACT outside relocations; object relocations 12 (unchanged); linked equal 42 → 316, differing 302 → 28 (relocation-value bytes); BUILT LENGTH EXACT: built_stripped 343 = target_stripped 343 (§5 form; was 340).**

- Target mapped fully on paper BEFORE any build. Structure: SEH frameless prologue (`push -1`; handler 0x6d7ea4; fs-chain); `sub esp,8` = TWO slots (result at [esp+0x10], path-B p-home at [esp+0x14]); `push ebx/ebp/esi`; `or ebx,0xffffffff` (the −1 CONSTANT prefetched into EBX); `cmp word [esp+0x2c],0` (c, the third arg) with `push edi` + `mov ebp,ecx` (this) INTERLEAVED between the cmp and the `jne`; `mov [esp+0x10],ebx` (result = −1 stored in the SHARED prologue, before the branch); ONE shared `push 0x18` feeding BOTH operator-new calls (each path cleans it with its own `add esp,4`). Path c==0: `call ??2@YAPAXI@Z` (real CRT operator new 0x6a73a5); p→ESI homed AT THE DEAD c-ARG HOME [esp+0x30]; EH state→0; null-check; ctor call through the ILT 0x408bc0 → `??0TSortedPtrList@@QAE@XZ` (target 0x526770 — the INTERMEDIATE base, whose own body calls ??0CPtrArray and stores ??_7TSortedPtrList); vtable `mov [esi],??_7TSortedByRelationshipList` at the call site; `movsx ax,byte [esp+0x2c]` (b); a→ECX from its arg home; push p/b/a; state→−1; `mov word [esi+0x14],6`; `call BuildRelationshipList` (ILT 0x4038c8); `mov eax,[esi+8]` (GetSize read ONCE, value reused as the At argument); size<1 → `mov eax,ebx` (−1 via the EBX constant) + jmp shared tail; else At through vtable +0x2c, `movsx edi,word [eax]`, the `if (list != 0)` test + FreeList via +0x24, `mov eax,edi`, tail. Path c≠0: same shape but p→EDI homed in the sub-8 slot2, EH state→1, ctor `call ??0CPtrArray@@QAE@XZ` DIRECT (0x6a42ec — the inliner went one level deeper here than in path A), the same one-read size check (`mov eax,[edi+8]`) shared into the loop counter (`mov ebx,eax` — EBX repurposed from the −1 constant), the loop with result read/written in its SLOT (`cmp dword [esp+0x10],-1` at the top; `mov [esp+0x10],eax` on take), the ×5/×11/×2 lea chain for table3_[a][v], `mov dx,word [esp+0x30]` reading c FROM THE ARG HOME (intact on this path — path A's p-home reuse only fires on the other arm), the `dec ebx; cmp ebx,1; jge` backedge, FreeList, `mov eax,[esp+0x10]`. Tail: `mov ecx,[esp+0x18]` (old SEH chain), pops, `mov fs:[0],ecx`, `add esp,0x14; ret 0xc`.
- Our old spelling's defects: result declared INSIDE the c≠0 half (no shared prologue init; the −1 store was an in-path immediate `mov dword [esp+0x28],-1` placed after the second `cmp ebx,1`, into the dead a-arg home); frame was `push ecx` (1 slot) not `sub esp,8`; the two early returns materialized `or eax,-1`; the loop head read size DIRECTLY into the counter register and re-compared `cmp ebx,1` for the guard.
- **Accepted lever (probe q1, ONE step): hoist `long result = -1;` above the `if (c == 0)` and spell both early returns `return result;`.** The entire allocation snapped to the target: `sub esp,8`, `or ebx,-1` + the shared `mov [esp+0x10],ebx` in the prologue, `mov eax,ebx` on both early exits, the EAX-then-`mov ebx,eax` loop head with a single size compare, result slotting at [esp+0x10]. Every other byte followed; the loop body was already byte-identical before the change.
- Semantic audit: (a) at both early exits result is provably −1 (no write between the init and either return on any path) — `return result` ≡ `return -1`, **CLEARED**; (b) hoisting the declaration: on the c==0 path result is only ever read at the early return, still −1 — **CLEARED**; (c) the two GetSize() calls (check + At argument / loop init) were already CSE'd into one memory read on both sides before and after the change — **CLEARED**; (d) EH states 0 (path-A ctor window) and 1 (path-B ctor window) with state→−1 before each BuildRelationshipList call are present on both sides and unchanged — **CLEARED**.
- Callee note (target-verified, not a finding): path A's ctor call resolves through the ILT to `??0TSortedPtrList@@QAE@XZ` while ours calls `??0CPtrArray@@QAE@XZ` directly — an INLINE-DEPTH difference in the same new-expression (the target executes one extra dead store of ??_7TSortedPtrList inside ??0TSortedPtrList before the call site overwrites it with ??_7TSortedByRelationshipList; final object state identical: CPtrArray base zeroed + derived vtable). The 4 displacement bytes are masked on both sides, the instruction stream is identical, `tools/call_targets.py` reports **0 findings** (constructor-kind calls judged compatible), and no spelling tried steers the per-site inlining depth (p1's shallow/deep split is a VC5 internal budget decision). Recorded as a convention note, not a wall.

**2. ?AreGPSWithCommonEnemy@TDiplomacyMgr@@QAEDFFPAH@Z 34/299 → 303/303 (object) — EXACT outside relocations; object relocations 15 → 14 (the AreAtWar inline CSEd one gDiplomacyMgr load away); linked equal 34 → 317, differing 325 → 42; BUILT LENGTH EXACT: built_stripped 358 = target_stripped 358 (§5 form; was 359 — 1 long).**

- Target mapped fully on paper. Frame `sub esp,0x20`; a read pre-push (`mov ecx,[esp+0x24]`) and re-loaded into ECX at the backedge target (volatile, feeds the 16-bit `cmp cx,bp`); b→EBP (raw arg slot value); locals: float best at [esp+0x14] (init 0 first), bestIdx at [esp+0x10] (init −1 second), int flags[6] at [esp+0x18..]; i→EBX (`xor ebx,ebx` before the `movsx esi,cx` a-shadow hoist); a-shadow→ESI, per-iteration b-shadow→EDI (`movsx edi,bp` inside the loop). Loop: `flags[i] = (gCountries[a] && gCountries[b] && gDiplomacyMgr->table1_[a][b]==6)` lowered as the INLINED body of AreAtWar on the global object — null checks, ×5/×11/×2 leas, THEN `mov edx,[0x7606f0]` (the global load AFTER the leas), `cmp word [edx+eax*2+0x5a8],6`, `sete al`, chain-false `xor al,al`, **`movsx eax,al`** (the char return promoted to int for the array store), store `mov [esp+ebx*4+0x18],eax`; guard chain `a==b / i==a (cmp ebx,esi) / i==b (cmp ebx,edi) / !IsLive(a) / !IsLive(b) / !IsLive(i)` (IsLive = `mov ecx,[0x75a5b8]; push arg; call ILT 0x403d41 → 0x5fb1b0`, the first arg pushed as raw ECX) — then `mov eax,[gCountries[a]]` re-check, **`movsx eax,bx`** for the i index, gCountries[i] check, table1_[a][i]==6 (lea chain through the movsx'd i), gCountries[b] check, table1_[b][i]==6; take: `mov ecx,[ebx*4+0x7606a0]` (gGreatPowers[i], RAW EBX index — NOT reduced), `push -1; push esi; mov edx,[ecx]; call [edx+0x29c]` (m167, vtable slot 167, float return in st0), `fcom [esp+0x14] / fnstsw ax / test ah,0x41 / jne` (strict `v > best`), `fstp [esp+0x14]` + `mov [esp+0x10],ebx`. Backedge `inc ebx; cmp ebx,6; jl` — a PURE COUNTER, no walk. Tail: out from [esp+0x3c], bestIdx→ECX, `test eax,eax; je` / `cmp ecx,-1; je` BOTH joining at the return test, `mov [eax],ecx`, then `xor eax,eax; pop edi; cmp ecx,-1 (the RETURN test, executed on ALL paths, scheduled between the pops); pop esi/ebp/ebx; setne al; add esp,0x20; ret 0xc`.
- Global identities pinned BEFORE trusting our spelling (the uminister GetNumAllies lesson): 0x760648 = gCountries and 0x75a5b8 = gSimMgr (proven from the EXACT members AreAtWar and GetAttackApproval whose sources spell those names), 0x7606a0 = gGreatPowers (GetTradeOrder's transcribed reads), 0x7606f0 = gDiplomacyMgr (the r12 INWAP decode + this member), 0x760710 = gPowerIndex (GetAttackApproval, r15). The shipped `Imperialism II.map` was checked and set aside — its addresses belong to a different link (AreAtWar at 0x51bcc0 there vs 0x522ca0 in the pinned image). The ILT 0x403d41 → 0x5fb1b0 is the cross-TU `?IsLive@TSimMgr@@QBEDF@Z` (non-virtual static call through gSimMgr — matches our decls.h `char IsLive(short) const` non-virtual declaration); the `call [edx+0x29c]` slot = our `m167` (slot 167).
- Probe matrix (canonical flags `/O2 /Ob2`, throwaway tags, object metric):

| # | lever | AreGPS object | built | verdict |
|---|---|---:|---:|---|
| p1 | `short i` + `flags[i] = gDiplomacyMgr->AreAtWar(a,b)` + single-expression return | 28/303 | 379 | REJECTED — all three folded back to the old lowering (EDI counter, pre-zeroed-DL flag form, walk intact), built +21 long; the tail change regressed it |
| p2 | int i + only the AreAtWar call spelling | 36/299 | 372 | kept (+2) — the inline lands but the flag form/walk unchanged |
| p3 | p2 + `(short)i` casts at the gCountries[i]/table1_[a][i]/table1_[b][i] index sites, raw i at flags/gGreatPowers/compares/push, IsLive(i) without the cast | **284/303** | 356 | ACCEPT — the short-index form (banked r11 GFTP lever) killed the gGreatPowers walk, moved the counter to EBX, produced the movsx views and the target's flag/take/backedge shapes; only the tail's 19 bytes remained |
| p4 | p3 + tail `bool found = bestIdx != -1; return found;` | **303/303 EXACT** | **358 = 358** | ACCEPT — the materialized-bool idiom (r8) made both failure paths converge at the return test with `xor eax,eax … setne al` and the `pop edi` scheduled before it |

- Semantic audit: (a) `(short)i` at the three index sites — i ∈ [0,6), the movsx view equals the raw value everywhere, **CLEARED**; (b) `flags[i] = gDiplomacyMgr->AreAtWar(a, b)` ≡ the old ternary — AreAtWar is this module's own EXACT member whose body IS the same null-check + `table1_[a][b]==6` value function, called on `gDiplomacyMgr` (the global the target itself reads), returning char (0/1) promoted to int — **CLEARED**; (c) `IsLive(i)` without the cast — implicit int→short conversion in the call, same value (VC5 folded the old explicit cast identically), **CLEARED**; (d) `bool found` materialization — the same value function as the two-if form, **CLEARED**; (e) the m167 call args (`a`, −1), the strict `v > best` take polarity, the `if (out != 0 && bestIdx != -1) *out = bestIdx` store guard and order (out tested first), and the return semantics are unchanged — **CLEARED**. Call-target check: **0 findings** (all three IsLive calls resolve to the target's ILT). Nothing shipped on a guess.
- The `movsx eax,al` in the target's flag region was the tell for (b): a char-typed intermediate promoted to int — the inlined char-returning AreAtWar call is the only spelling that produces it (the direct ternary folds to the pre-zeroed `xor edx,edx; sete dl` form, p1/p2).

Three numbers, before → after (canonical evidence, build-a, CURRENT tool convention):

| member | object equal/compared | object exact | object relocs | linked equal | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|---:|
| GetFavorite(JJDF) | 30/296 → **296/296** | False → **TRUE** | 12 | 42 → **316** | 302 → **28** | 340 → **343**/**343** — exact |
| AreGPSWithCommonEnemy | 34/299 → **303/303** | False → **TRUE** | 15 → **14** | 34 → **317** | 325 → **42** | 359 → **358**/**358** — exact |
| all other 100 code members | unchanged on the object side (all-111-row comparison: exactly two rows moved) | — | — | StartDiploPhase 48→47, SetTreatyStatus 184→185, FreeColoniesOf 20→21 (±1 linked-address jitter, all still non-exact) | — | — |

Object totals: 5,242/14,787 → **5,777/14,791** (+535 equal; +4 compared = AreGPS losing one relocation site, 60 → 56 masked); relocation bytes 1,685 → 1,681; exact_outside **75/102** (+2). raw_exact 13 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 + 3 raw, 102/102, 196 bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout (unchanged). All 111 rows accounted for; A==B per-member object and linked checks identical (0 mismatches).

Corpus rules confirmed/banked this round:
1. **The short-index form generalizes to loop counters mixed with global-array indexing**: `int i` + `(short)i` casts at SELECTED index sites (movsx views there, raw elsewhere) steers VC5 away from strength-reducing a global array into a walk pointer and pins the counter to EBX — the r11 GFTP lever now proven outside a single-expression context.
2. **The materialized-bool tail return** (`bool found = expr; return found;`) is the return-side form of the r8 guard idiom: it forces the shared `xor eax,eax … setne al` convergence and defeats the condition CSE that the two-if spelling suffers. Context-dependent (the same idiom regressed in IWP r8); measure per site.
3. **An inlined char-returning member call as an array-store value** reproduces the target's `sete al; movsx eax,al` promotion chain where a direct bool expression folds to the pre-zeroed 32-bit form — the inlining decision and the promotion width are coupled.
4. **Dead-arg-home reuse** (GetFavorite path A's p-home in the dead c slot, and its c read from the arg home on the other arm) is compiler-level; our plain-local spelling reaches the same bytes whenever the slot allocation agrees — no spelling lever exists or is needed.

Canonicalization: `udip-r16c1` and `udip-r16c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `a0477aace07d5437d0ad29830317dda49c9864d31bdd784f12e71f3a3d080307`, `decls.h` `c7bf4bd0a108a71b19adfb7db5be51b7245ef7baaf4abd0c98ef95dec49cf6f1`, `host.cpp` `5c1d99d4ed2eb03bdc28ee7101a639ce27146c249d98b56658e675c17a95e0c0`). The objects are 59,131 bytes each and differ in exactly one raw byte (COFF TimeDateStamp at offset 4). Evidence, public summaries and reports (111 per side) regenerated with the CURRENT tool (post-70da921; `--pad 16`); A==B per-member object and linked checks identical (0 mismatches).

- Object A: 59,131 bytes, SHA-256 `b14208b70985b38e8548cbe05117e2f6c27a4050b0fc1e3e18196c5f2da36dc0`.
- Object B: 59,131 bytes, SHA-256 `8ffed36d867b62ba1bc4f0577ae38036b572ca66fcf7fd6c3b1042232ff4f94a`.
- Linked A (host.exe): `ef2f6f583cb904fa867e1114b647696971fcd1d17e20ac33a0966576b85a4d5e`.
- Linked B (host.exe): `45a984a80c21a1842a1057135af30ef85a3bfe2d7ef09f03e4b54100cd861c0c`.
- Maps: A `011c4da1ff7f1d73fb2614cdb9dc368f5b527475887387d8cf7e4ef70ff4b8f6`, B `51b355566c506477664fc0bec9aea3182fd68f55250ac7ba66de0de8602b9b2f`.

Input audit: 3 source files, 2,179 lines, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-15 canonical `748f3b24…` verified; snapshots `/tmp/opencode/udip/snap-0-r16`, `snap-1-r16-favclosed`, `snap-2-r16-accepted`), end **OK / OK** against the NEW canonical (`udip-r16-drift-start/end1/end2`). Mid-round builds all ran from progressively snapshotted source; the accepted deltas were measured live at each probe.

Status: **TWO members closed (?GetFavorite(JJDF), ?AreGPSWithCommonEnemy — both exact outside relocations AND length-exact by the §5 rule).** 27 code members remain non-exact outside relocations; 2 of them (EnemyOwnsLand/NonEnemyOwnsLand) are the known extent-clipping note. Round-17 leads: **none cheap.** Every remaining non-exact member is either behind a recorded wall (Compare, INWAP, GetTradeOrder, AreInEstablishedWar, the IsIn* trio, IsAttackAllowed FF/FFJ, BRL, GPDeterminer, TerminateAlliance, UpdateTables, BuildEmbassy, GFTP, InflictWarPenalty) or a large-body transcription (WriteTo 344, ReadFrom 405, CalculateRatings 433, SetRelationship 472, SetTreatyStatus 498, FreeColoniesOf 540, IssueDeclarationsOfWar 840, StartDiplomacyPhase 944, InitializeTables 975, FinishDiplomacyPhase 1202, IsActionAllowed 1630 differing bytes). The AreGPS result suggests the short-index-form + inlined-char-call levers are worth trying FIRST on any loop-heavy member of that set (ReadFrom/WriteTo walk arrays; FreeColoniesOf loops over countries).

## Round 15 (71 → 73 exact outside relocations; +421 equal unmasked object bytes; ?IDiplomacyMgr AND ?GetAttackApproval CLOSED, both length-exact; one new corpus rule banked: the MFC-base inline-ctor `new` idiom)

REPEAT round 15, owner-approved scope: Round 14's named lead `?IDiplomacyMgr@TDiplomacyMgr@@QAEXXZ` (target 0x522020–0x5220fc, 220 B, linked equal 5/220 with first_difference 0 — a full transcription, never mapped). The standing one-more rule then took the smallest non-walled residual `?GetAttackApproval@TDiplomacyMgr@@QAEDF@Z` (0x524730, 316 B, 19/252 object, linked differing 286). BOTH closed. No recorded wall was touched.

**1. ?IDiplomacyMgr@TDiplomacyMgr@@QAEXXZ 4/152 → 192/192 (object) — EXACT outside relocations; object relocations 2 → 7; linked equal 5 → 208/224 (fd 3, differing 12 — relocation-value bytes); BUILT LENGTH EXACT: built_stripped 220 = target_stripped 220 (§5 form).**

- Target body mapped fully on paper BEFORE any build (round-41 footgun honored). Structure: SEH frameless prologue (`push -1; push ehhandler; fs-chain`); `push ecx` reserving the p-home slot; `push ebp/esi/edi`; `mov esi,ecx` (this→ESI); `push 0x18; call ??2@YAPAXI@Z` (CRT operator new at 0x6a73a5, verified: loads the new-handler, calls malloc, retry loop — a real function, not an ILT thunk); `mov edi,eax` (p→EDI); p spilled to the push-ecx slot (`mov [esp+0xc],edi`) for the unwind funclet; `xor ebp,ebp` (zero→EBP); `cmp edi,ebp` (VC5's null-check-before-ctor idiom) + `mov [esp+0x18],ebp` (EH state slot = the push -1 slot, state→0); `je`; `mov ecx,edi; call 0x6a42ec` (the SAME callee the target's own `??0TSortedPtrList` calls — the MFC `??0CPtrArray@@QAE@XZ` from nafxcw.lib); `mov [edi],??_7TDiploWarList` (vtable store AT THE CALL SITE); join flows eax = p-or-0 through `mov word [eax+0x14],4` (field14_) and `mov [esi+0x11a0],eax` (warList_). Loop 1 (0x98 iterations): two WALKING pointers (`lea ecx,[esi+0x134]` field134_, `lea eax,[esi+4]` field4_) + `mov edx,0x98; dec edx; jne` down-counter, stores `mov word [eax],bp` / `mov byte [ecx],0xff` (zero via EBP, −1 as immediate). Five 16-bit scalar stores (field1cc_/1ce_ as `0xffff` immediates, field1d0_/1d2_/1d4_/11a4_ via bp). Loop 2 (table2_ 22×22): the row-major walk continues ACROSS outer iterations (eax loaded once before the loop, outer re-entry at `mov ecx,esi`), per-column walk via esi+2/step 0x2c, both stores `mov word [...],0xffff` immediates, dec/jne both loops. Epilogue: state restore through `[esp+0x10]`, pops, `add esp,0x10; ret`.
- Our old spelling's defect: `TDiploWarList` was declared STANDALONE (no base), so the implicit ctor inlined to a bare vtable store with no call — no throw in the new-expression → no SEH frame, no p home, no state slot; and `long size_` at +8 was read UNINITIALIZED (the target's base ctor zeroes it) — a latent semantics bug vs the shipped game.
- **Accepted mechanism (new corpus rule, the ctor-side twin of the banked implicit-dtor rule): TDiploWarList : public CPtrArray** (the REAL MFC class, as TSortedPtrList already does — our `??0TSortedByRelationshipList` chain is exact with it). With an out-of-line base ctor VC5 inlines `new TDiploWarList` as `call ??0CPtrArray; mov [eax],??_7TDiploWarList` at the call site and installs the SEH frame + p home + state slot; the CPtrArray ctor zeroes m_pData/m_nSize/m_nMaxSize/m_nGrowBy (+4..+0x13) exactly as the target's 0x6a42ec does. **CObject contributes FIVE vtable slots in VC5's MFC** (GetRuntimeClass, ~CObject, Serialize, AssertValid, Dump — verified in afx.h), so the class's own virtuals are v5..v18 (slots 5–18; the target's 19-slot vtable = 5 + 14 own; slots 2–4 point into game code = overrides, never called by this TU). Every call displacement used by this TU (v6/v9/v12/v13/InsertPair at slots 6/9/12/13/16) keeps its absolute position. `size_` at +8 became MFC's `m_nSize`, accessed via the public inline `GetSize()` (`_AFXCOLL_INLINE` fires in release builds → the direct `[reg+8]` read, identical value and addressing).
- Probe matrix (canonical flags `/O2 /Ob2`, throwaway tags, object metric):

| # | lever | IDiplomacyMgr object | collateral | verdict |
|---|---|---|---|---|
| p0 | CPtrArray base, first THREE pseudo-virtuals dropped (v3..v18 kept) | 61/192 (+57) | Free 43→42, AddDeclarationOfWar 61→60, CalculateRatings 20→19 — all virtual-call displacements +8 (2 slots) | rejected — 3-slot CObject assumption wrong |
| p1 | FIVE CObject slots dropped (v5..v18 kept), host v0..v4 stubs removed | 61/192 | NONE (71/102 held, 1 member changed) | ACCEPT |
| p2 | p1 + `short i_0_x0` in loop 1 (was `int`) | **192/192 EXACT** | NONE | ACCEPT |

- The `short` counter cascade (p2): with `int`, VC5 kept the counter in EAX, indexed field134_ as `[eax+esi+0x134]`, materialized −1 into EBX (register −1 poisoned the field1cc_/1ce_ and loop-2 stores into register forms), and picked p→EBX / zero→EDI. With `short`, VC5 emitted the target's walk/walk/dec form, −1 became per-site immediates, and the register roles snapped to the target's (p→EDI, zero→EBP, `push ebp` instead of `push ebx`). Same lever family as round-13's IsIn* short-counter.
- Semantic audit: (a) class layout identical — sizeof 0x18, field14_ at +0x14, warList_ at +0x11a0; (b) the base change FIXES the uninitialized size_ read (m_nSize zeroed by the ctor, as the shipped game does) — verdict **FIXED**; (c) `short i` — loop bound 152 < 32767, every use an index, identical iteration count and store values — **CLEARED**; (d) EH: SEH frame + unwind funclet delete p if the CPtrArray ctor throws — byte-shape and state transitions match the target (state 0 during the ctor call) — **CLEARED**; (e) call stream: operator new(0x18) → ??0CPtrArray → vtable store, then field14_/warList_ stores — identical; the two callees verified against the statically linked CRT/MFC (operator new shape at 0x6a73a5; 0x6a42ec = the same base ctor the target's `??0TSortedByRelationshipList` calls; our own exact `??0TSortedPtrList` calls the same nafxcw symbol) — **CLEARED**; (f) vtable slots 0–4 stop being our stubs and become CObject's — the vtable is not a compared row and this TU never calls slots 0–4 on TDiploWarList — **CLEARED** (noted: slots 2–4 of the target vtable are game-code overrides of CObject virtuals — outside this module's metric).
- Instruction-stream diff after p2: byte-identical to the target except relocation placeholders and absolute addresses; every intra-function branch displacement identical.

**2. ?GetAttackApproval@TDiplomacyMgr@@QAEDF@Z 19/252 → 252/252 (object) — EXACT outside relocations; object relocations 16 (unchanged); linked equal 30 → 278/320 (fd 3, differing 286 → 38); BUILT LENGTH EXACT: built_stripped 315 = target_stripped 315 (was 312 — 3 short).**

- Target body mapped fully on paper first: SEH frame; `sub esp,0xc`; `movsx eax, word [0x760710]` (the gPowerIndex global — SINGLE 32-bit sign-extending load); `push ebx; push esi`; the ×22 index chain (esi=5x, eax=11x, then arg a folded: `movsx esi, word [esp+0x24]` = the arg→ESI; `lea eax,[esi+eax*2]` = a+22x) commoned across both table reads; `cmp word [ecx+eax*2+0x5a8],3` (table1_[g][a]==3 → `mov bl,1`); `mov ax,word [ecx+eax*2+0xd38]` (table3_[g][a]); `==1 → mov dl,al` (flag2 homed in REGISTER DL), `==2 → mov byte [esp+0xb],1` (flag3 in a slot); three-guard select (`test bl / test dl / test [esp+0xb]`) into the early `mov al,1; ret 4`; else the big block: CStr255 msgText constructed AT THE DEAD ARG HOME (`lea ecx,[esp+0x24]; call CString::CString()` — nafxcw 0x6a73f2, stores the empty-string data pointer; the arg home is dead and reused), EH state→0; `gSimMgr->GetString(0xe33, sel, msgText)` via vtable `call [edx+0x84]` with sel = 3 (atWar) / 4 (status) / 5 (else) as a push-chain select; the two by-value CStr255 arg temps constructed IN the argument area (copy-ctor from &msgText via ILT 0x4074aa, char*-ctor from 0x75940c gEmptyString via ILT 0x401a32) with per-temp EH bookkeeping (temp addresses at the sub-0xc locals, byte-store state transitions 0→1→0); `gViewMgr->Indicate(5, CStr255(gEmptyString), msgText, &gGlobal_75bb90, 1, 1)` via ILT 0x40862f returning char in al; state→−1; `~CStr255` (0x6a753d — the CString dtor shape with the −0xc header check); `mov al,bl`; epilogue `ret 4`.
- Our old spelling's defect: ONE line — `short idx = gPowerIndex_760710;` read the global through a `short` LOCAL, forcing VC5's 16-bit-load-then-extend form (`mov ax,[g]; movsx eax,ax`), and the whole allocation cascaded from there (one callee-saved reg fewer: no ESI push, arg→EDX volatile, flag2 spilled to a slot, vtable reg EAX instead of EDX, &msgText lea through EAX, flag slots shifted).
- **Accepted lever: read the short global DIRECTLY in both index expressions** (`table1_[gPowerIndex_760710][a]`, `table3_[gPowerIndex_760710][a]`) — no intermediate. VC5 emits the single `movsx eax, word [mem]`, CSEs the two reads (safe: no call between them), and the ENTIRE register/slot allocation snapped to the target's — the probe measured +233 equal bytes and closed the member in one step.
- Semantic audit: (int)gPowerIndex_760710 is the same value the short local held; the two global reads CSE into one (no intervening writes; the target CSEs too — one `movsx` in its bytes); every index, guard, flag, call argument, store width and side-effect order unchanged; the arg-home reuse for msgText is compiler-level (our spelling is a plain local). Verdict **CLEARED** — nothing shipped on a guess.
- Instruction-stream diff: byte-identical modulo relocation sites and absolute addresses.

Three numbers, before → after (canonical evidence, build-a):

| member | object equal/compared | object exact | object relocs | linked equal (fd) | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|---:|
| IDiplomacyMgr | 4/152 → **192/192** (+40 compared = the SEH-prologue window the old extent never covered) | False → **TRUE** | 2 → **7** | 5 → **208** (fd 3) | 215 → **12** | 220 → **220**/**220** — exact |
| GetAttackApproval | 19/252 → **252/252** (window unchanged) | False → **TRUE** | 16 | 30 → **278** (fd 3) | 286 → **38** | 312 → **315**/**315** — exact |
| all other 100 code members | unchanged (probe p2/p3a all-member comparisons: only these two ever moved) | — | — | — | — | — |

Object totals: 4,672/12,001 → **5,093/12,041** (+421 equal = +188 IDiplomacyMgr [of which +40 is window growth] +233 GetAttackApproval; +40 compared); relocation bytes 1,665 → 1,685 (IDiplomacyMgr's five new relocation sites); exact_outside **73/102** (+2). raw_exact 13 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 + 3 raw, 102/102, 196 bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout (unchanged). All 111 rows accounted for; A==B per-member object and linked checks identical.

Corpus rules banked this round (module RESULT.md record; the main session may reuse them):
1. **MFC-base inline-ctor `new` idiom**: `new T` with an out-of-line base ctor emits the SEH frame + p home (push-ecx slot) + EH state slot (push −1 slot) + inline `call ??0Base; mov [eax],??_7T` — the ctor-side twin of the implicit-dtor rule. A standalone-T declaration cannot reach this shape.
2. **VC5 CObject = 5 vtable slots** (GetRuntimeClass, dtor, Serialize, AssertValid, Dump) — calibrate before mapping ANY MFC-derived class's virtuals; being wrong by 2 slots silently shifts every virtual call displacement (p0's collateral).
3. **MFC inline accessors in release builds** (`_AFXCOLL_INLINE`): protected members like CPtrArray::m_nSize are reachable value-identically via public inline getters (GetSize() → the direct `[reg+8]` read).
4. **Direct-global-read form**: a short global read directly into index expressions yields the single `movsx eax, word [mem]`; an intermediate short local yields load+extend and cascades the whole allocation. The round's cheapest lever (+233 bytes, one line).

Canonicalization: `udip-r15c1` and `udip-r15c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `748f3b24fc43b7c3b8e2803afe86d4decf8e4340b0d1b336b2c4f6a97de1da85`, `decls.h` `c7bf4bd0a108a71b19adfb7db5be51b7245ef7baaf4abd0c98ef95dec49cf6f1`, `host.cpp` `5c1d99d4ed2eb03bdc28ee7101a639ce27146c249d98b56658e675c17a95e0c0`). The objects are 59,157 bytes each and differ in exactly one raw byte (COFF TimeDateStamp at offset 4). Evidence, public summaries and reports (111 per side) regenerated with the CURRENT tool (`--pad 16`); A==B per-member object and linked checks identical (0 mismatches).

- Object A: 59,157 bytes, SHA-256 `15318b7fd684831314bfd8e0df536a093b8ddbacbdfd757c3d1bf7ead86c0148`.
- Object B: 59,157 bytes, SHA-256 `46fee21ec0af81328b0e8682939818e731658b90d82a8edb2b0fbbc5af695930`.
- Linked A (host.exe): `3b6712779f159d73d3e8165ee8a4c0f7641a30282d21990abaee071fe367da1d`.
- Linked B (host.exe): `e0fcb2c089ccb72cd3a11e7e9d35e1e093e68912285eae5a86664835a55c6244`.
- Maps: A `53010196d796df406ee230cadb00c80284d7df799f412290403e55f10da0edf7`, B `767dee402c5fbecc34d30d16589f2d6bc247b6f9f0ab853cc8851dbd079fc168`.

Input audit: 3 source files, 2,180 lines, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-14 canonical `7e7750ef…` verified; snapshots `/tmp/opencode/udip/snap-0-r15` through `snap-5-r15-final`), end **OK / OK** against the NEW canonical (`udip-drift-r15-start/end1/end2`). Mid-round builds all ran from the progressively snapshotted source; the accepted deltas were measured live at each probe.

Status: **TWO members closed (?IDiplomacyMgr, ?GetAttackApproval — both exact outside relocations AND length-exact by the §5 rule).** 29 code members remain non-exact outside relocations; 2 of them (EnemyOwnsLand/NonEnemyOwnsLand) are still the known extent-clipping note. Round-16 leads: **none cheap.** The remaining unwalled members are the large transcriptions (GetFavorite(JJDF) 302, AreGPSWithCommonEnemy 325, WriteTo/ReadFrom 344/405, CalculateRatings 433, SetRelationship 472, SetTreatyStatus 498, FreeColoniesOf 540, IssueDeclarationsOfWar 840, StartDiplomacyPhase 944, InitializeTables 975, FinishDiplomacyPhase 1202, IsActionAllowed 1630) plus the walled set. The banked MFC-base rule may help OTHER modules' `new T` members (ctor-side twin of the implicit-dtor rule) — worth a corpus scan by the main session before any further udip spend.

## Round 14 (71 → 71 exact outside relocations; +37 equal unmasked object bytes; ?Compare@TSortedByRelationshipList transcribed from stub-level — 10/196 → 46/200 object, built 207/208; one new wall recorded)

REPEAT round 14, owner-approved scope: from the CURRENT post-fix canonical evidence (71/102, equal_unmasked 4,635, 31 non-exact members), take the smallest non-exact member NOT behind any recorded wall and transcribe it fully from the target disassembly on paper first; one more only if it closed. The wall-excluded set: RemoveEmbassiesOf (closed r13), the IsIn* trio (r13 coupled walls), BuildEmbassy/UpdateTables/TerminateAlliance (r7 probe histories), GPDeterminer (b-operand early-cache), IsAttackAllowed FF/FFJ (r7), BuildRelationshipList (r9 proven mirror), AreInEstablishedWar + war-family selects (r3 sete matrix), GetTradeOrder (r11 prologue package), InflictNewWorldAttackPenalty (r12 INWAP spill), GFTP (r8/10 homes/tail), InflictWarPenalty (r8 prelude). Smallest remaining: **`?Compare@TSortedByRelationshipList@@UAEFPAD0@Z` (linked differing 199; object 10/196; built 204/target 208)** — never transcribed, stub-level.

**1. ?Compare@TSortedByRelationshipList@@UAEFPAD0@Z 10/196 → 46/200 (object), linked equal 10 → 47 (fd 0 unchanged), differing 199 → 162, object relocations 3 → 2 (one gSimMgr load removed). BUILT 204 → 207 / target_stripped 208 (built_stripped 207 vs target_stripped 208 — 1 byte short, NOT length-exact; the old `built_length_available` claim form is not used).** Not closed; the "one more member" rule was NOT triggered.

- Target body mapped fully (209 B, virtual thiscall `ret 8`, ECX=this dead — the member never reads this): prologue reads `a` at `[esp+4]` into EAX **before any push**; `push ebx; mov ebx,[esp+0xc]` (b→EBX); `push ebp; mov cx,[eax+2]` (p1[1]→CX); `push esi; mov dx,[ebx+2]` (p2[1]→DX); `push edi`; ONE fused compare `cmp cx,dx` driving both guards (`jle` skips the `mov ax,1; ret 8` return-1 block; `jge` skips the `or ax,0xffff; ret 8` return-minus-1 block — returns in AX). Tie-break block 1: `mov ecx,[gSimMgr]`; `movsx esi,word[eax]` (p1[0]→ESI) and `movsx edi,word[eax+4]` (p1[2]→EDI) **hoisted above the call**; `mov eax,[ecx]` (vtable); `mov ebp,[ecx+0x128]` (seed_→EBP, read pre-call); `call [eax+0x3c]` (GetEconomicTurn, vtable slot 15); `movsx eax,ax`; lea ×5/×11 (22·turn); `lea ecx,[esi+edx*2]` (p1[0]+22·turn); `mov eax,ecx; shl eax,3; sub eax,ecx` (×7); `add eax,edi` (p1[2]); `add eax,ebp` (seed); `jne` over the fallback `mov eax,[esp+0x14]` — **the fallback re-loads the raw first-arg slot** (h==0 → h = the pointer a); `imul eax,eax,0x15a4e35`; RE-load gSimMgr→ECX (ECX is call-clobbered); `inc eax` (h1 = h·magic+1). Block 2 mirrors it through b's registers: `movsx edi,word[ebx+4]` (p2[2]→EDI, read FIRST — before the `movsx ebx,word[ebx]` that clobbers the p2 pointer home); `movsx ebx,word[ebx]` (p2[0]→EBX); seed→EBP re-read (seed is NOT kept across the call); `mov esi,eax` (h1 homed in ESI across call 2); vtable→EAX; `call`; same chain with `lea ecx,[ebx+edx*2]`, `add eax,edi`, `add eax,ebp`, the same `[esp+0x14]` fallback (pointer a AGAIN — target-verified twice), imul, inc. Tail: `xor ecx,ecx; shr eax,0xc` (v2), `shr esi,0xc` (v1) — LOGICAL shifts; `and ax,0x7fff` / `and si,0x7fff` — **16-bit ANDs** (v1/v2 held in 16-bit homes si/ax); `cmp si,ax`; pops interleaved with the select chain `setle cl; dec ecx; and ecx,2; dec ecx` (`(v1<=v2) ? -1 : 1` as bool·2−1 arithmetic); `mov ax,cx; ret 8`.
- Our pre-round spelling evaluated the hash as one expression per record — the call FIRST, then the operand reads — forcing the p1/p2 pointers to survive the call in callee-saved registers (a→EDI, 3 pushes, no EBP, 10/196).
- **Accepted spelling (probe y6): the GPDeterminer statement template per block** — `long seed = gSimMgr->seed_; short r = gSimMgr->GetEconomicTurn(); unsigned long h1 = (long)r * 22 + p1[0]; h1 = h1 * 7 + p1[2] + seed; if (h1 == 0) h1 = (unsigned long)(int)a; h1 = h1 * 0x15a4e35 + 1;` and the mirror with seed2/r2/p2 — with `unsigned long h` (round-7 precedent) and the tail `short v1 = (short)(h1 >> 12) & 0x7fff; short v2 = …; return v1 <= v2 ? -1 : 1;`. This is the template that already produces the target's pre-call `sim/vtable/seed` prefix byte-identically in GPDeterminer (36/68, exact prefix).
- Semantic audit: (a) the seed/turn reads before each call are side-effect-free loads; the call STREAM is preserved (one GetEconomicTurn per block, gSimMgr loaded once per block, seed re-read per block — the target re-reads too, so no cross-call seed identity is assumed); (b) `unsigned long h` makes the shifts logical — with `& 0x7fff` the 15-bit results are identical for every input, and the wrapping mul/add chain is bit-identical in two's complement (round-7 GPDeterminer ruling); (c) `(short)(h >> 12) & 0x7fff` keeps bits 0–14 of `h>>12` under either shift; v1/v2 ∈ [0,0x7fff] so the signed 16-bit compare equals the previous compare; (d) both fallbacks use the raw pointer `a` — target bytes show `[esp+0x14]` at BOTH sites, already our spelling; (e) guard fusion `cmp p1v,p2v` with `jle`/`jge` skips — same polarity and returns. Verdicts: all **CLEARED**; nothing shipped on a guess.
- Probe matrix (canonical flags `/O2 /Ob2`, throwaway tags, object metric vs the target window):

| # | lever | Compare object | verdict |
|---|---|---:|---|
| p1 | statement decomposition: named `i0/i2/seed/r` per block (reads before the call) | 39/201, built 216 | base — pre-call movsxs landed, but seed spilled to a slot (`mov [esp+0x18],eax` + reload) |
| q2 | p1 + drop the p1/p2 locals (direct casts) | 39/201, built 216 | inert (copy-prop folds them) |
| q4 | p1 + named `TSimMgr *sim` per block | 39/201, built 216 | inert (gSimMgr CSE identical) |
| w5 | named guard locals `short k1 = p1[1]; short k2 = p2[1];` | byte-identical to p1 | inert |
| w6 | reference aliases `short &k1 = p1[1]; short &k2 = p2[1];` | byte-identical to p1 | inert — the r13 alias lever does not fire here |
| x8 | tail via materialized bool: `v1 &= 0x7fff; … bool le = v1 <= v2; return le ? -1 : 1;` | 40/201, built 218 | **rejected** — fires the neg/sbb idiom (`setle al; neg al; sbb eax,eax; and al,0xfe; inc eax`), scheduler hoisted `shr esi` above `inc eax`, +2 built bytes |
| y6 | **GPDeterminer h-statement split** (`seed/r` named; `p1[0]/p1[2]` read inside the h statements) | **46/200, built 207** | **ACCEPT** — spill gone, seed homed pre-call in a callee-saved reg, vtable→EAX + `call [eax+0x3c]`, fallback via register |
| z3 | y6 + seed-first add order (`seed + h*7 + p1[2]`) | byte-identical to y6 | inert (reassociation) |
| z10 | y6 + `unsigned short v1/v2` | 46/200, built 199 | **rejected** — 8 bytes shorter but the select became `cmp eax,edi; sbb eax,eax; and eax,2; dec eax` (32-bit unsigned) vs the target's 16-bit `cmp si,ax` + setle chain |
| z11 | y6 + swapped guard operands (`p2[1] < p1[1]`) | 39/200, built 207 | **rejected** — emitted `cmp ax,cx; jge` (no normalization to the target's `cmp cx,dx; jle`) |

**Wall recorded (do not re-attempt without a new mechanism): the Compare prologue home pair / pre-push arg read.** The target's compile reads the first arg at `[esp+4]` into **volatile EAX before any push** and lets the two hash fallbacks re-load the raw slot (`mov eax,[esp+0x14]`), so all four callee-saved registers go to the values that must live across the calls: b/p2→EBX, i0→ESI, i2→EDI, seed→EBP. Every spelling tried gives the call-crossing pointer args callee-saved homes instead — a→ESI/b→EBX in the pre-round form, a→EBX/b→EBP in the accepted y6 form — and the whole body cascades from that one pick: the guard compare register pair (`cmp cx,dx` target vs `cmp ax,cx` ours), the block-1 seed home (register + no spill only when the pointer pair costs one slot fewer), the pre-call hoist of the p1[0]/p1[2] movsxs (ours reads them post-call), the h1 cross-call home (target ESI / ours EDI), the seed2 home (target EBP / ours ESI), the 16-bit tail ANDs (target holds v1/v2 in 16-bit homes si/ax; every typed spelling kept 32-bit homes with 32-bit ANDs), and the tail select polarity encoding (target `setle cl; dec ecx; and ecx,2; dec ecx`; ours `setg cl; dec ecx; and ecx,0xfffffffe; inc ecx` — same value function, inverted materialization; the materialized-bool spelling fires neg/sbb instead, x8). Corpus support: the exact members GetAllyNumber and GetEmbassyStatus both read their first stack arg pre-push into EAX — but their args do not live across calls. This is the same compiler-decision family as the recorded GetTradeOrder prologue package (round 11) and the GPDeterminer b-operand early-cache (rounds 7/10): the target's scheduler services arg reads before the callee-saved pushes, ours allocates call-crossing values callee-saved. Eleven measured spellings (p1/q2/q4/w5/w6/x8/y6/z3/z10/z11 + the pre-round form) — **recorded, stop**.

Collateral (same-tool oldchk comparison — the round-13 source rebuilt under the current tool reproduced the canonical totals 4,635/11,997 exactly, then all 111 rows diffed against the new evidence): exactly TWO members changed — Compare (above) and `?CalculateRatings` object 19/404 → 20/404, linked equal 20 → 21 (differing 434 → 433) — the same benign one-byte displacement shift this member has shown after every TU-level change since round 8. All other 100 code members byte-identical; data 6/9 exact outside relocations + 3 raw, 102/102 unmasked equal, 196 reloc bytes (unchanged); gaps 11/11 exact (208 B), 2 layout differences (unchanged); linked 13/102 exact, 501 B, 576 padded (unchanged).

Three numbers, before → after (canonical evidence, build-a):

| member | object equal/compared | object exact | object relocs | linked equal (fd) | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|---:|
| Compare@TSortedByRelationshipList | 10/196 → **46/200** | False | 3 → **2** | 10 → **47** (fd 0) | 199 → **162** | 204 → **207**/**208** |
| CalculateRatings (benign collateral) | 19/404 → **20/404** | False | 7 | 20 → **21** (fd 2) | 434 → **433** | 424 = 424/454 |
| all other 100 code members | byte-identical (oldchk comparison) | — | — | — | — | — |

Object totals: 4,635/11,997 → **4,672/12,001** (+37 equal, +4 compared); relocation bytes 1,669 → 1,665 (one gSimMgr load relocation removed); exact_outside **71/102 held**; raw_exact 13 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 + 3 raw, 102/102, 196 bytes (unchanged). Gaps 11/11 (208 B), 2 layout (unchanged). All 111 rows accounted for.

Canonicalization: `udip-r14c1` and `udip-r14c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `7e7750ef12fe100997d339c052aaceb88cbd37e7fce5d093617f5ee052ab3f62`, `decls.h` `aa437ee8f856ac779339f52e71d5eae13f25f2441b579bd47b8432ff1e818313`, `host.cpp` `f70076622482273d19226f40e3a247c8aab70cc462d10dd655588d22a0a49f9e`). The objects are 58,239 bytes each (10 fewer than round 13's 58,249) and differ in exactly one raw byte (COFF TimeDateStamp at offset 4). Evidence, public summaries and reports (111 per side) regenerated with the CURRENT tool (`--pad 16`); A==B per-member object and linked checks identical (111/111 rows, 0 mismatches).

- Object A: 58,239 bytes, SHA-256 `0d9d8c1d9080f9d29b0c9bb16f1418f5b3971663eb127879a106ad3fdb60c57b`.
- Object B: 58,239 bytes, SHA-256 `871a36ccf63b6790b51f209fd63573fac7f090c0419f0401ea7360d19d4ab281`.
- Linked A (host.exe): `e41409aa3cc2a0410003310a19236b51c0b4b91fc7ed69203ce131dd35bed77a`.
- Linked B (host.exe): `d527b282d99cc2d66ce5d5d9523b95d6e61152a6314e924ff83d84d9a1198453`.
- Maps: A `f7c726c839a7f56ce4b7831cbb2847c9fa6e66a90b550728a270f777674168ed`, B `1efff48e14fb35cc1e3b0bf5e44d978ea295c7fe6d5a2c2718c94628691af7b0`.

Input audit: 3 source files, 2,182 lines, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-13 canonical `67346c4c…` verified; snapshots `/tmp/opencode/udip/snap-0-r14`, `snap-1-r14`, `snap-2-r14-accepted`), mid-round **DRIFT reported and explained** — the check compares against the OLD canonical build-a while the accepted Compare delta was already in the source (211 code bytes differ = the accepted +36 window plus layout; the rebuild reproduced 46/200 exactly); after restoring the accepted source over the oldchk checkout **OK / OK** against the NEW canonical (`udip-drift-r14-start/mid/end1/end2`).

Status: **partial — no closure; Compare transcribed from stub-level (+36 object, +37 with collateral; built length now within 1 byte of target).** 31 code members remain non-exact outside relocations. Round-15 leads, if any: **none cheap in Compare** (the home-pair wall above). The next unwalled members by differing bytes are IDiplomacyMgr (215), GetAttackApproval (286), GetFavorite(JJDF) (302), AreGPSWithCommonEnemy (325), WriteTo/ReadFrom (344/405) — full decode rounds at wave-4 effort levels. The scope rule ("one more only if it closed") was NOT triggered.

## Round 13 (70 → 71 exact outside relocations; +169 equal unmasked object bytes; ?RemoveEmbassiesOf CLOSED at length-exact 205=205; one more member moved +33 and walled)

Owner-approved repeat round (scope: RemoveEmbassiesOf decode in full; one more member only if it closed — it closed, so `?IsInEstablishedWarWithGP` was taken as the smallest non-walled residual). All measurement from the CURRENT post-fix canonical evidence (70/102, equal_unmasked 4,466), not from older round prose.

**1. ?RemoveEmbassiesOf@TDiplomacyMgr@@QAEXF@Z 61/152 → 198/198 (object) — EXACT outside relocations; linked equal 62/206 → 200/206 (differing 144 → 6, all inside the two gCountries address relocations, fd 54); BUILT LENGTH NOW EXACT: built_stripped 205 = target_stripped 205 (was built 149 — 56 B of body missing).** Object relocations 2 (unchanged).

- Target body mapped fully (205 B, frame-less, thiscall `ret 4`, ECX=this): `push esi; push edi; movsx esi,word [esp+0xc]` (country→ESI); zeroing loop = the target's own strength-reduced form and was ALREADY byte-exact in our build: `mov edi,0x16; lea eax,[esi+esi*4]; lea edx,[esi+eax*2]; lea eax,[ecx+edx*4+0xd38]` (&table3_[country][0]); `lea edx,[ecx+esi*2+0xd38]` (&table3_[0][country]); 22× `mov word [eax],0 / mov word [edx],0 / add eax,2 / add edx,0x2c / dec edi; jne` — two WALKING pointers, `dec/jne` down-counter, produced by VC5 from our plain indexed loop unchanged. Guard: `cmp word [edx+0x12e],0xc8; jl epilogue` — SIGNED, compares the field IN MEMORY, skips straight to `pop edi; pop esi; ret 4`. Block-1 select: fresh load `mov ax,[edx+0x12e]`, its OWN `cmp ax,0xc8` test (not folded into the guard), three arms in place on EAX (`add eax,0xffffff38` imm32; `add eax,-0x64` imm8; `mov ax,[edx+0x12c]`), join `movsx eax,ax; lea edx,[esi+esi*4]; lea edx,[esi+edx*2]; lea edx,[eax+edx*2]`, store `mov word [ecx+edx*2+0xd38],2`. Block-2 select: RELOADS gCountries (`mov edx,[esi*4+…]`, second load — the table3_ stores alias), `mov ax,[edx+0x12e]`, first test folded (`cmp ax,0xc8; jl` jumps into the middle arm), arms into EDX/DX via LEAS (`lea edx,[eax-0xc8]`; `lea edx,[eax-0x64]`; `mov dx,[edx+0x12c]`), join `movsx eax,dx; lea edx,[eax+eax*4]; lea eax,[eax+edx*2]; lea edx,[esi+eax*2]`, store `mov word [ecx+edx*2+0xd38],2`. Both stores execute iff `field12e_ >= 200` (block-1's jl exits everything) — semantically IDENTICAL to our old two-guard spelling; the entire 144-byte delta was lowering.
- Our old spelling's defect: both ternary selects CSE'd against the guard's load (VC5 proved `>= 200` under the guard) and folded to a lone `add eax,-200` — 47-byte blocks against the target's 82/68.
- **Accepted lever: the banked REFERENCE-ALIAS trick.** One guard, two selects, block 1 reading the field through `short &f = gCountries[country]->field12e_;` (the alias hides the field identity, so VC5 does not CSE the select's reads with the guard — it emits the memory-compare guard, the fresh `mov ax` load and the select's own first test), block 2 spelled with direct field reads (CSE-able, so its select's first test shares the guard-shaped branch — the target's folded form). The allocator then picked the target's per-block shapes on its own: EAX-adds in block 1, EDX-leas in block 2 (the differing consumer expressions `table3_[country][idx]` vs `table3_[idx2][country]` drive the register rotation, exactly as in the target).
- Semantic audit: the alias is value-transparent (never written, no stores between its reads and the field reads it replaces; reads are idempotent); under the guard `f >= 200` arm 1 always fires (arms 2/3 are dead but present in the target too, and evaluate identically if reached); merging the two ifs into one leaves the store conditions identical (the old second if repeated the same `field12e_ >= 200` test), store order, values and 16-bit sizes unchanged; the signed `jl` guard matches the `short` field. Verdict **CLEARED**.
- Collateral: NONE — the same-tool all-111-row comparison shows exactly one object-metric change (below for the linked +1).

**2. ?IsInEstablishedWarWithGP@TDiplomacyMgr@@QAEDF@Z 61/127 → 94/127 (object), linked equal 62/139 → 97/139 (differing 76 → 42, fd 21), object relocs 3 (unchanged), built 130 → 132 / target 138 (was 8 short, now 6).** Not closed — two coupled shapes remain (walls below).

- Target decoded: 4-push prologue, `this`→EBX, counter i in EDI (movsx views for the indices), bound 6 in EBP; guard chain `gCountries[a] && gCountries[i] && table1_[a][i]==6 || a>=12 || i>=12` lowered as branches (byte-identical to ours); inner test `table2_[a][i] != gSimMgr->GetEconomicTurn()` (vtable slot +0x3c) lowered through a MATERIALIZED BOOL: `cmp word [ebx+edx*2+0x970],ax; setne al; jmp join; (chain-false) xor al,al; join: test al,al; jne return-1`; loop tail `inc edi; cmp edi,ebp; jl` (32-bit widened) and a xor-free exit. `i >= 12` compares the 16-bit view (`cmp di,0xc`).
- Accepted lever: loop counter `short i` (was `int i`) — VC5 widens it (32-bit `inc edi`, `movsx` views) and emits the 16-bit `cmp di,0xc` guard view. The dropped `(short)i` casts were no-ops on a short. Verdict **CLEARED** (i ∈ [0,6); every use receives the same value; the dead-in-range guard evaluates identically).
- Probe matrix (all throwaway tags, object metric): q1 bool-over-whole-condition with int i — **inert** (61/127, folded); q2 short counter — **+33, ACCEPT**; q3 q2+bool-in-conjunction — inert; q4 q2+full-condition bool — inert; q5 q2+ternary materialization — **−30, reverted** (fires `setne cl` but restructures the whole select: lea reordering cascade, first_diff moves to +0x3d); q6 q2+single-comparison bool nested under the chain if — **−8, reverted** (the materialization FIRES but into a pre-zeroed `xor ecx,ecx; setne cl` — the BRL pre-zero shape, not the target's AL-with-join); q7 q6 with the bool hoisted out of the loop and the negated-continue trigger (`if (!hit) continue;`) — **−8, reverted** (same CL shape).

**Wall recorded (do not re-attempt without a new mechanism): IsIn* setne materialization.** The target lowers the inner value comparison through a bool homed in AL with the chain-false path joining at the `xor al,al` before one `test`; every spelling tried keeps the fused direct-branch form (q1/q3/q4), moves the materialization to a fresh zeroed CL (q6/q7), or restructures the select (q5). Same compiler decision family as the round-3 war-select bare-sete matrix. **Coupled wall: the widened loop tail** — target `cmp edi,ebp; jl` (32-bit) vs our `cmp di,bp; jge exit; jmp` plus the exit `xor al,al` (needed only because our loop never materializes AL); untestable separately until the materialization lands. The siblings `?IsInEstablishedWarWithAnybody` (75 differing) and `?IsInEstablishedWarWithOWNation` (75) share this exact package — a future mechanism that lands AL closes all three at once.

**Tool note for the main session (§4 report, not verified as closures — the lane does not fix tools):** `?EnemyOwnsLand` and `?NonEnemyOwnsLand` are byte-perfect outside relocations over the FULL 184-byte window: the linked full-window comparison differs in exactly 21 bytes, all inside the members' 7 four-byte relocation fields (runs [18–20], [70–72], [87–89], [93–95], [110–112], [122–124], [136–138] — each the low 3 bytes of one address, top byte coinciding; verified against the object's relocation offsets). The object metric shows exact=False only because the object-path extent clips at an internal symbol (156 of 184 bytes compared). This is the round-12 clipping note surviving the F8 fix; a tool fix would move the count to 73/102 with NO source change.

Three numbers, before → after (canonical evidence, build-a):

| member | object equal/compared | object exact | linked equal (fd) | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|
| RemoveEmbassiesOf | 61/152 → **198/198** | False → **TRUE** | 62 → **200** (fd 54) | 144 → **6** | 149 → **205**/**205** — exact |
| IsInEstablishedWarWithGP | 61/127 → **94/127** | False | 62 → **97** (fd 21) | 76 → **42** | 130 → **132**/**138** |
| all other 100 code members | byte-identical | — | — | — | — |
| CalculateRatings (linked only) | identical | — | 20 → 21 (fd 2 unchanged) | benign | — |

Object totals: 4,466/11,951 → **4,635/11,997** (+169 equal, +46 compared); exact_outside **71/102** (+1); raw_exact 13 (unchanged); reloc bytes 1,669 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 exact outside relocations + 3 raw exact, 102/102 unmasked equal, 196 reloc bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout differences (unchanged). All 111 rows accounted for.

Canonicalization: `udip-r13c1` and `udip-r13c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `67346c4c2254435fcc2c0cabacfbb82fc339335e6115b965376e2d90c2b5afc4`, `decls.h` `aa437ee8f856ac779339f52e71d5eae13f25f2441b579bd47b8432ff1e818313`, `host.cpp` `f70076622482273d19226f40e3a247c8aab70cc462d10dd655588d22a0a49f9e`). The objects are 58,249 bytes each and differ in exactly one raw byte (COFF TimeDateStamp). Evidence, public summaries and reports (111 per side) regenerated with the CURRENT tool; A/B per-member object and linked checks identical (111/111 rows).

- Object A: 58,249 bytes, SHA-256 `f3b8e1ed6b6b930a4e882dc974b126abbb3fe7749ddb7f4b8b17a6e8cdf3dc4d`.
- Object B: 58,249 bytes, SHA-256 `a35249ead1ae3d79444acfee5d991643947f32ef28e6d7a9306bc3e084dcb6ac`.
- Linked A (host.exe): `9f09d87a8ab82ad6cbe764fde97d928ca47840c90a8bce5dd9bb9bc8321ccc82`.
- Linked B (host.exe): `2754cbb09f4924375ee9074369612589ba03d257faa0192d5f9bae627c934edf`.
- Maps: A `1850b4cc298a371a7d11e71fdd5a7bdbe4f1f451231e15165a62d7226064afd1`, B `445703d4962ea4a40a1c39254b21341141f2d1855de94e163b46fa549afd0608`.

Input audit: 3 source files, 2,177 lines, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-12 canonical `70f46138…` verified; snapshots `/tmp/opencode/udip/snap-0-r13`, `snap-1-r13-accepted`), end **OK / OK** against the NEW canonical (`udip-drift-r13-start/end1/end2`).

Status: **one member closed (?RemoveEmbassiesOf, length-exact 205=205 via the reference-alias lever) and one member moved (+33, walled).** 31 code members remain non-exact outside relocations; 2 of them (EnemyOwnsLand/NonEnemyOwnsLand) are byte-perfect modulo the tool's extent clipping. Round-14 leads: **none cheap.** The IsIn* trio needs a new mechanism for the setne materialization (recorded wall); the next real transcriptions are IDiplomacyMgr (215), Compare (199), GetFavorite(JJDF) (302), AreGPSWithCommonEnemy (325), WriteTo/ReadFrom (344/405) — full decode rounds. Tool follow-up for the main session: the object-path extent clipping (EnemyOwnsLand/NonEnemyOwnsLand evidence above).

## Round 12 (70 → 70 exact on the old metric / 67 → 67 on the current-tool metric; +14 equal unmasked bytes; no closure — one body decoded and moved, one new wall recorded)

Owner-approved repeat round. Scope came from the round-11 canonical residual list: 32 non-exact members, ordered by differing bytes. The three smallest (BuildEmbassy 10, UpdateTables 21, TerminateAlliance 32) are fully transcribed already — each is length-exact (124=124, 177=177, 102=102) and carries documented negative probes (round 7's "measured walls": BuildEmbassy's selector materializing after the c push — 3 failed spellings; UpdateTables' ESI row register — 1 regressed; TerminateAlliance's register-role mirror — 2 inert). Re-probing them without a new mechanism would be grinding, so the smallest member with real unwalled transcription work was taken: **`?InflictNewWorldAttackPenalty` (obj 1/118 — its body had never been mapped from the target bytes)**. The next unwalled members by the same rule would be RemoveEmbassiesOf (144) and Compare (199); the round rule ("one more only if it closes") was not triggered.

**1. InflictNewWorldAttackPenalty 1/118 → 15/122 (object), linked equal 1/134 → 15/134, differing 133 → 119 (fd 0 both), object relocations 4 → 3. BUILT LENGTH NOW EXACT BY CONTENT: built_stripped 134 = target window 134 (target_stripped 133 + 1 trailing pad byte).** Was built_stripped 141 pre-round.

- Target body mapped fully (134 B, frame-less, thiscall `ret 8`): `push ebx; push ebp; mov ebp,ecx` (this→EBP); args read pre-movsx (`mov edx,[esp+0x10]`=b, `mov ecx,[esp+0xc]`=a); `push esi; movsx esi,cx` (a→ESI); `push edi; movsx edi,dx` (b→EDI) — the movsxs INTERLEAVED between the pushes; index chain `lea eax,[esi+esi*4]; lea eax,[esi+eax*2]; lea eax,[edi+eax*2]` (=22a+b, reused by scaled-index addressing); `mov bx,[ebp+eax*2+0x1e0]` (r=table0_[a][b]); `sub bx,0x14`; `cmp WORD [ebp+eax*2+0x5a8],3` (table1_[a][b]==3, same index); `jne` over the arm: `push 1; push 4; push edx; push ecx` (RAW b/a, no movsx) `mov ecx,ebp; call SetTreatyStatus(ILT)`; reload args `mov ecx,[esp+0x14]; mov edx,[esp+0x18]`; `sub ebx,0x14` (r−=20, 32-bit encoding after the call); join: `push ebx; push edx; push ecx; mov ecx,ebp; call SetRelationship(ILT)`; then `mov eax,ds:0x7606f0` (gDiplomacyMgr → EAX, ONE load), `lea ecx,[esi+esi*4]; lea edx,[esi+ecx*2]; xor ecx,ecx; lea edx,[edi+edx*2]`, store `mov [eax+edx*2+0xd38],cx` (table3_[a][b]=0); second chain from EDI (`lea edx,[edi+edi*4]; lea edx,[edi+edx*2]`) with `pop edi` interleaved, `lea edx,[esi+edx*2]`, `pop esi; pop ebp; pop ebx`, store table3_[b][a]=0 through the SAME EAX, `ret 8`.
- Our old spelling was semantically IDENTICAL but the codegen diverged at one allocator decision: VC5 commoned the index 22a+b across BOTH calls (3rd use = the first table3_ store) and, with EAX call-clobbered and all four callee-saved registers taken (this/a/b/r), spilled it: `push ecx` slot reserved at function start + `mov [esp+0x10],eax` + post-call `mov edx,[esp+0x10]` reload; the global was then loaded twice (ECX, EDX) and the zero went to EAX. Every downstream offset (+4), register pick and the movsx homes cascaded from that spill — hence 1/118.
- **Accepted lever: name the post-call base pointer** — `TDiplomacyMgr *mgr = gDiplomacyMgr;` declared AFTER the SetRelationship call; stores through `mgr`. This forces ONE post-call load homed in EAX (the target's pick), the zero into ECX, index reload into EDX, and the pops interleaved exactly like the target (store2 `pop edi; lea; pop esi; pop ebp; mov [eax+edx*2+0xd38],cx; pop ebx; pop ecx; ret 8` all match). Also switched `short r = table0_[a][b]; r -= 20;` to the single statement `short r = table0_[a][b] - 20;` — measured byte-identical (p2 vs p3 objects differ nowhere in this function), kept for shape.
- Probes measured and reverted/kept (canonical flags `/O2 /Ob2`, throwaway tags `udip-r12-p0..p3`): fresh `short x = a; short y = b;` copies for the stores — INERT (copy-prop folds them into the same trees); the mgr lever — **+14, ACCEPT**; single-statement r on top of mgr — inert, kept; `x/y` copies on TOP of mgr — not needed (inert at p1 already).
- Semantic audit: the named pointer is value-identical to the global read (loaded once, post-call, no intervening write to gDiplomacyMgr); store order, values and the call stream unchanged; one load instead of two is invisible outside the function. Verdict **CLEARED**.
- Collateral: NONE — the same-tool all-102 comparison (below) shows exactly one member changed.

**Wall recorded (do not re-attempt without a new mechanism): INWAP index-CSE spill.** The residual 107 unmasked object bytes (119 linked) = ONE allocator decision: VC5 keeps `22a+b` commoned across the two calls and spills it (5-byte slot pair + 4-byte reload + four +4 offset shifts) while the target's compile kills the commoning at the calls and recomputes both post-call chains fresh from the movsx pair. Spelling levers exhausted this round: fresh copies (inert — copy-prop), named base (fixes the tail but not the commoning), r-form (inert), explicit row pointers (ruled out from the target's bytes: the stores index the full matrix `[eax+edx*2+0xd38]`, a row-pointer spelling cannot produce that displacement form), byte-unit pointer arithmetic (ruled out: different lea/shift shape from the target's ×5/×11/×2 chains), and any form change on the PRE-call reads (their bytes already match the target — breaking the CSE key there would regress matched bytes). The movsx homes also flipped as a side effect (ours a→EDI/b→ESI, target a→ESI/b→EDI — pre-call chain and store2 chain register encodings differ accordingly); no declaration-order lever exists for compiler-generated movsx temporaries. Same scheduler/allocator family as the GetTradeOrder spill-order and IWP prelude walls.

**TOOL-METRIC NOTE (for the main session — possible tool follow-up):** the canonical evidence was regenerated with the F8-fixed tool, and the fixed OBJECT path (`coff.function` with `length=None`) derives each function's extent as "up to the next symbol" — VC5 objects carry internal `$L` labels as symbols, so members whose first internal label sits early get their OBJECT window clipped (e.g. GetNotchRange compares 15 B instead of 63, IsActionAllowed 300 instead of 1643; module compared total 14799 → 11444). The LINKED path (map/symbol_span) still compares full windows and is unchanged (13/102, 501 B, 576 padded — identical before and after). Consequences: (a) `object.exact_outside_masks` can no longer fire for clipped members even when every compared byte is equal (GetTreatyStatusText 38/38, GetNotchRange 15/15, GetRelationshipInNotch 15/15 are full-window equal yet flagged false) — the old-metric 70/102 reads as 67/102 under the current tool EVEN FOR THE UNCHANGED round-11 build; (b) cross-round object totals must be compared same-tool. Verified empirically: the round-11 source rebuilt and run through the current tool (`udip-r12-oldchk`) differs from the new canonical in exactly ONE member (INWAP), and object totals 4267/11440 → 4281/11444. If the clipping is unintended, the object path should clip at real function ends only (auxiliary function-length records or non-label symbols) — reported per §4, not fixed here.

Three numbers, before → after (SAME tool, current-tool metric, build-a):

| member | object equal/compared | object relocs | linked equal | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|
| InflictNewWorldAttackPenalty | 1/118 → **15/122** | 4 → **3** | 1 → **15**/134 | 133 → **119** | 141 → **134**/133(+1 pad) — was +7 long, now exact-by-content |
| all other 101 code members | byte-identical (same-tool comparison) | — | — | — | — |

Object totals (current tool): 4267/11440 → **4281/11444** (+14 equal, +4 compared, reloc bytes 1624 → 1620 from the removed load relocation); exact_outside 67 → 67; raw_exact 13 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 exact outside relocations + 3 raw exact, 102/102 unmasked equal, 196 reloc bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout differences (unchanged). On the OLD tool's metric (pre-F8, the round-11 canonical): 70/102 exact outside relocations and 4281→ n/a — the metric change, not this round, accounts for the 70↔67 difference; the module's exact-member count did NOT move this round on either metric.

Corpus-rule check (round scope item 3): all six dtor-family members are already exact outside relocations, and every shape conforms. `??1TNextDiplomationCommand` target = `mov [ecx],0x7187a4; ret` — the mov-first inlined-base-vtable form (compiler-generated or empty-user-dtor equivalent; our empty user dtor reproduces it exactly — nothing to restructure); `??1TSortedByRelationshipList` target = tail `jmp` into the base dtor (pure delegation; our source declares no user dtor — conforms); `??1TDiplomacyMgr` closed round 11 via the TByteBuf subobject (conforms); the three `??_G` deleting dtors exact 22/22. The rule yields no further work in this module.

Canonicalization: `udip-r12c1` and `udip-r12c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `70f46138719345c821e3ff9547ca725b9458f0e71cff636d39167c7f2fd920f8`, `decls.h` `aa437ee8f856ac779339f52e71d5eae13f25f2441b579bd47b8432ff1e818313`). The objects are 58,201 bytes each (10 fewer than round 11's 58,211) and differ in exactly the COFF TimeDateStamp field (offsets 4–5). Evidence, public summaries and audits regenerated with the CURRENT tool; A/B per-member evidence identical (111/111 rows).

- Object A: 58,201 bytes, SHA-256 `5d6873bf6451c6e26fb846a0664e26541486df757933d138e10588fce81b5297`.
- Object B: 58,201 bytes, SHA-256 `d44d3e2229b8df4939b19ce0bce88f3f216c3809eb5dc5343025cb85bf8ab657`.
- Linked A (host.exe): `1f22f8798e2be1d4c3b1397fa23ef98933e0c446434dcf599188d165a69357d8`.
- Linked B (host.exe): `095699c1902b77ea9a97a3303cbccad53c29bde36c7562b44fb3b60cf400f334`.
- Maps: A `fbc12220b361272c1f5f7e20eff5b0f299f4008ac1c0d6c5963973bb20503679`, B `6f37faf693b4b39310adc16f9098afd45c18c9be31251557d2aa8053e22258b5`.

Input audit: 3 source files, 2,179 lines, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-11 canonical `e0e2eb58…` verified; snapshots `/tmp/opencode/udip/snap-0-r12`, `snap-1-r12`, `snap-2-r12-accepted`, `snap-3-r12-accepted2`; the mid-round oldchk build ran from snap-1 and src was restored to snap-2 with the hash re-verified before the drift checks), end **OK / OK** (`udip-drift-r12-start/end1/end2`).

Status: **partial — no closure; one large body decoded from stub-level (1/118 → 15/122, length exact-by-content) and one new allocator wall recorded.** 32 code members remain non-exact outside relocations (67/102 exact under the current tool's clipped-window metric; the three clipped members are full-window-equal). Round-13 leads: **none cheap.** INWAP's residual is the index-CSE wall above; BuildEmbassy/UpdateTables/TerminateAlliance carry documented probe histories and are length-exact; the next real transcriptions are RemoveEmbassiesOf (62/206 linked, built 149 vs target 205 — ~56 B of body missing), Compare (10/209), IDiplomacyMgr (5/220), WriteTo/ReadFrom and the ≥286-differing large bodies — each a full decode round at wave-4 effort levels. Tool follow-up for the main session: the F8 object-path clipping (above).

## Round 11 (69 → 70 exact; +105 equal unmasked bytes; ??1TDiplomacyMgr closed)

Owner approved continued spend; the round did one full transcription and, since it closed, one more member by the same rule. Scope was taken from the round-10 canonical residual list — non-exact members NOT covered by any wall, ordered by differing bytes: `??1TDiplomacyMgr` (62 differing; everything smaller — BuildEmbassy 10, UpdateTables 21, TerminateAlliance 32, GPDeterminer 35, IsAttackAllowed(FF) 45, BuildRelationshipList 53, IsAttackAllowed(FFJ) 59 — is a round-3/7/8/9/10 documented wall). It closed; the permitted second member was `?GetTradeOrder` (152 differing — no documented probes).

**1. ??1TDiplomacyMgr 5/49 → 49/49 (object), EXACT outside relocations; linked 11/73 → 64/73 (fd 9, differing 62 → 9 — the 9 are relocation-value bytes), built 73 = target 73.**

- Target body mapped: mov-first SEH prologue (`mov eax,fs:[0]` first); `push esi`; read `field1d8_`; tryLevel=0; `test/je`; `push eax; call operator delete; add esp,4`; restore fs; tail store of the **TObject vtable** (0x7187a4 = the inlined base-dtor's vtable store); `pop esi; add esp,0xc; ret`. No entry vtable store, no this-spill.
- Our old spelling — user-declared dtor defined out-of-line (`if (field1d8_) operator delete(field1d8_);`) — produced push-first EH, an entry derived-vtable store, a dead `push ecx` this-spill, frame 0x10 (5/49).
- **Mechanism (corpus evidence, not guesswork):** in this codebase's VC5 output every EXACT mov-first dtor DELEGATES — compiler-generated implicit dtors and/or member-dtor calls (`??1TUnit`, `??1TCivUnit`, `??1TMilitaryUnit`, `??1TTaskList`, `??1TWorldNewsItem`, `??1TTechSortedList`, `??1TTextLine`, `??1TInfoBarBehavior`, `??1TZone`, `??1TPortZone`, `??1TSimMgr` — all exact, all mov-first, all `lea ecx,[this+off]; call`), while every dtor with DIRECT `operator delete` work in its body is exact push-first WITH entry store + spill (`??1TStaticText`, `??1TMovieView`, `??1TView`, `??1TEditText`, `??1CPeekAtDibDialog`, `??1CDeConsoleDlg`). The target's `??1TDiplomacyMgr` has the delegating frame with the delete INLINED ⇒ the original source had **no user dtor**: `field1d8_` was a member subobject of a small class whose own dtor deletes its offset-0 pointer, inlined into the implicit outer dtor. The tail store being `??_7TObject` (not `??_7TDiplomacyMgr`) is the inlined in-class `virtual ~TObject() {}`.
- Probe 1 (in-class definition of the user dtor, the `??1TZone` form): byte-identical object — inert; superseded.
- **Accepted spelling:** `class TByteBuf { public: void *p; TByteBuf() : p(0) {} TByteBuf(int) : p(0) {} ~TByteBuf() { if (p) operator delete(p); } };` before `TDiplomacyMgr`; `void *field1d8_` → `TByteBuf field1d8_` (same offset +0x1d8); the user dtor removed — `~TDiplomacyMgr` is now compiler-generated. The four `field1d8_` uses in `CreateDiplomaticStandingsMessage` spelled `.p` to keep that member's codegen identical (verified unchanged).
- Semantic audit: class layout identical (one `void*` at +0x1d8); deletion condition and value identical; one deletion, destruction order unchanged (the only member with a nontrivial dtor); every use site value-identical. Verdict **CLEARED**.
- Collateral verified held: `??0TDiplomacyMgr` (exact), `CreateObject` (exact — the inlined ctor still stores 0x1d8/0x1dc in order), `??_GTDiplomacyMgr` (exact — still `call ??1` via the ILT, like the target's `??_ETZone` calls `??1TZone`), `CreateDiplomaticStandingsMessage` (unchanged).

**2. GetTradeOrder 33/164 → 94/164 (object), linked 32/184 → 97/184 (fd 2→3, differing 152→87), object body 174 → 182 bytes; LINKED built length now equals target 184.**

- Target body mapped fully (184 B): `order=1; p1=(0x100 − gGreatPowers[a]->field138_[b]) * table0_[b][a];` loop i in 0..5: `IsLive(i)` skip, `i==a` skip, `i==b` skip, `p2` same form with `[i]`, `p2>p1 → order++`; `ret 8`.
- Round-10's GFTP P3 lever (short-typed array index — `field138_[(short)a]` gained +50 there) applied as `field138_[(short)b]` in **both** p1 and p2: **+61**. The `movsx` of b, the hoisted `lea eax,[eax+eax+0x138]` spill (slot 2), the displacement-form loop read `movsx ecx,word [eax+edx]`, the memory-form `i==b` guard and the whole loop from `xor esi,esi` to the epilogue are now byte-identical to the target. The `table0_[b][a]` index stays raw long b on both sides — the same asymmetry GFTP showed.
- Probes measured and reverted: multiply-operand swap in p1 (byte-inert), declaration order of `order`/`p1` (byte-inert).
- **Wall recorded:** the ~70-byte prologue residual is the documented prelude family — the target loads arg b into EAX BEFORE the callee-saved pushes and keeps the primary in EAX (ours: `push ebx` first, primary in EBX, movsx shadow in EAX), plus the spill-slot store order (target this→order→off; ours off→this→order) and the `mov ebp,0x100` / `mov edi,&gGreatPowers` scheduling positions. Same scheduler-level family as the InflictWarPenalty prelude package (round-8 wall) and the BuildRelationshipList register-role mirror (round-9 wall). Not reachable by operand-order or declaration-order spelling; do not re-attempt without a new mechanism.

Collateral (all 102 members compared after every probe): `CalculateRatings` 19/426 → 20/426 (+1, benign); `?Compare@TSortedByRelationshipList` 11/197 → 10/197 (−1: an ECX/EDX register-role shift in its mid-block — same allocator family as its existing residual; accepted against the +105).

Three numbers, before → after (canonical evidence, build-a):

| member | object equal/compared | linked equal | first diff | differing | built/target |
|---|---:|---:|---:|---:|---:|
| ??1TDiplomacyMgr | 5/49 → **49/49 EXACT** | 11 → **64** | 0 → 9 | 62 → **9** | 73 → **73**/73 |
| GetTradeOrder | 33/164 → **94/164** | 32 → **97** | 2 → 3 | 152 → **87** | 174 → **184**/184 |
| CalculateRatings | 19/426 → **20/426** | — | — | — | — |
| Compare@TSortedByRelationshipList | 11/197 → **10/197** | — | — | — | — |

Object totals: 4,511/14,799 → **4,616/14,799** (+105); exact_outside **70/102** (+1); raw_exact 13; reloc bytes 1,673 (unchanged). Linked 13/102 exact (unchanged — the dtor's linked residual is 9 relocation-value bytes). Data 6/9 exact outside relocations + 3 raw exact, 102/102 unmasked equal, 196 reloc bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout differences (unchanged). All 111 rows accounted for.

Canonicalization: `udip-r11c1` and `udip-r11c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `e0e2eb5840c332c2f9b5ee6a573e9e458661abfebfcc0bd21b1d96be99554ca8`, `decls.h` `aa437ee8f856ac779339f52e71d5eae13f25f2441b579bd47b8432ff1e818313`). The two objects are 58,211 bytes each and differ in exactly one raw byte (COFF TimeDateStamp at offset 4). Evidence, public summaries, reports (111 per side) and audits regenerated; A/B per-member object and linked checks identical (111/111 rows).

- Object A: 58,211 bytes, SHA-256 `bda6a0bf818206a894790da58f73f26b13f59985f19c877f16065ad46db9fd03`.
- Object B: 58,211 bytes, SHA-256 `1ec537e70b6b2c77cc304143f55daf915e62734e8b3a77ed76b8a8261a2a26ca`.
- Linked A (host.exe): `87b6f07590de4e25ec39298d53d23a3db1303aaeb7e32f07f29d4910b5ce069e`.
- Linked B (host.exe): `05c4e758a57937a2f83f51de6c6a30a08257a43b46a6add41c8f1a770a368174`.
- Maps: A `6a618c5a1515fd9946b08534758f9b983a6e887de0a0fcd6d2aa21c8ddb27a9f`, B `2dedb4719874ad8aef38a36c3c435c86b2ed9642160dccc509a8c2712c2e7257`.

Input audit: 3 source files, 2,180 lines, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-10 canonical `3ca68d9e…` verified; snapshots `/tmp/opencode/udip/snap-0-r11`, `snap-1-r11`, `snap-2-r11-final`), after the final revert **OK**, end **OK / OK** (`udip-drift-r11-start/postrev/end1/end2`; tag dirs wiped; canonical tags never used for drift).

Status: **partial — one member closed (??1TDiplomacyMgr), one large move (GetTradeOrder +61).** 32 code members remain non-exact outside relocations. Round-12 leads: **none cheap.** GetTradeOrder's residual 87 (wall above); the rest are large transcription efforts (InflictNewWorldAttackPenalty 1/118, RemoveEmbassiesOf 65/198, Compare 10/197, IDiplomacyMgr 15/212, GetAttackApproval, GetFavorite(JJDF), AreGPSWithCommonEnemy, WriteTo, ReadFrom, CalculateRatings 20/426, SetRelationship, SetTreatyStatus 4-arg 177/601, FreeColoniesOf, IssueDeclarationsOfWar, StartDiplomacyPhase, FinishDiplomacyPhase, InitializeTables, IsActionAllowed) plus the walled members.

## Round 10 (69 → 69 exact; +145 equal unmasked bytes; one semantics fix banked; GFTP finally measured)

Scope was `?GetFavoriteTradePartner` (87/433, linked fd 2, differing 372, built 444/target 461) — rounds 8–9 left its round-6 lead 2 untried — and, only if the lead set exhausted, one more member. GFTP's leads ARE now exhausted (walls below), so `?GPDeterminer` got one probe and walled. No member closed; **GFTP moved 87/433 → 232/433** and its **built length is now exactly 461 = target** (was 444).

**Accepted net moves, all in `GetFavoriteTradePartner` (`UDiplomacyMgr.cpp`), each measured alone (canonical flags `/O2 /Ob2`, throwaway tags `udip-r10a..n`):**

| # | lever | GFTP object | verdict |
|---|---|---:|---|
| P1a | init order swap: `bestScore` declared/initialized before `best` (target's prologue stores bestScore first) | 87→98 (+11) | ACCEPT |
| P1b | take-block store order `best`-first | 98→98 | neutral — VC5 does not follow source order in the shared take block; reverted |
| P2 | v27-first disjunction (measured on P1a) | 98→95 (−3) | reverted |
| P3 | `field138_[(short)a]` — short-typed index (target loads via `movsx edx,si` + `movsx ecx,[eax+edx*2+0x138]`, not a folded scaled index) | 98→148 (+50) | ACCEPT — the whole win arm is now byte-identical |
| P4 | tail **semantics fix** (below) | 148→148 | ACCEPT — zero byte cost, target-verified polarity |
| P4b | tail Form D (both guards top-level in the `\|\|` arms — keeps the target's redundant `best != -1` re-test) | 148→147 (−1) | reverted; Form C kept |
| Q1 | v27-first disjunction RETRIED in the P3/P4 context | 148→150 (+2) | ACCEPT |
| Q2 | comma-operator lazy seeds (`… \|\| (r1 = GPD(i,a), r2 = GPD(best,a), r1 > r2))`) — forces both seed computations after the two cheap tests | 150→224 (+74) | ACCEPT |
| Q3 | `short r1/r2` in the comma form | 224→220 (−4) | reverted |
| Q4 | take order best-first, retried | 224→224 | neutral, reverted |
| Q5 | direct calls, no named r1/r2 (`… \|\| GPDeterminer(i_x47,a) > GPDeterminer(best,a))`) | 224→232 (+8) | ACCEPT — supersedes round 8's named form (+3 then); context-dependent again |
| M2 | manual inline expansion with explicit `h1/h2/p1/p2` locals and the target's prev-h fallback | 232→112 (−120) | reverted — WALL evidence (below) |
| G1 | GPDeterminer `(h + b) * 7` re-association (b's use one statement later) | GPDeterminer 36/68 unchanged | inert — round-7 probes ×4 + this = 5 inert spellings ⇒ wall |

**Round-6 lead 2 verdicts (measured as instructed, disassembly-first):**
- **(a) second best-index variable: REFUTED from the target's bytes, not built.** The target's `[esp+0x18]` is written ONLY at the post-`imul` h1 store (52699a) and read at the site-1 fallback (526989) and the end compare (5269d0); a second best-index variable would need writes at the take block (5269f3) — absent. The slot is the inlinee `h1` home (round-8 diagnosis confirmed).
- **(b) array-based bookkeeping: REFUTED from the target's bytes, not built.** The frame holds exactly best/bestScore/this/gpwalk/table3ptr/h1home/h2home; there are no per-partner score slots, and each score is compared immediately (`cmp edi,eax` per iteration). An array form would emit per-iteration array stores the target lacks — byte-closure impossible.
- **"Which local's address the target keeps at 0x18 — copy vs live temp": ANSWERED — a COPY.** `[esp+0x18]`/`[esp+0x24]` are memory homes holding the RAW (pre-shr) `h` values; the target shrinks BOTH only at the compare (`shr ecx,0xc`/`shr eax,0xc` after the second `imul`), and the `h == 0` fallbacks read the homes themselves (iteration 1 = uninitialized stack, later = previous iteration's h). OUR VC5 instead parks h1 in EBP (callee-saved) and spills `seed_` to `[esp+0x20]` — the exact register/slot mirror, with the shrink of r1 hoisted early. M2 was the direct spelling attempt for homes; it measured 112/429 (the p-homes did not pack with the h-homes and the whole inline restructured) ⇒ **not reachable from pure C++ at this spelling level** — an inliner/scheduler-level wall, same family as the round-9 BRL register-role mirror.

**Semantics fix (target-verified):** the tail of GFTP was INVERTED in our reconstruction. Target flow: `best == -1` → return; `table3_[a][best] == 0` → **set** `best = -1` (526a3b `je` into the set); `bestScore == 0x2328` → **set** (526a49 `jne` skips, falls into the set); plus a redundant always-false `best != -1` re-test (526a3d). Our old spelling (`best != -1 && table3_[a][best] != 0 && bestScore != 0x2328` → set) had the opposite polarity on every input combination. Shipped: `if (best != -1 && (table3_[a][best] == 0 || (best != -1 && bestScore == 0x2328))) best = -1;` — verdict **FIXED** (byte cost zero; the flow in the built object now matches the target's four tests and shared set-block; only the redundant re-test is folded by VC5, which proves the outer guard — no behavioral difference on any reachable path).

**Call-stream fix (target-verified):** the target tests `v27` FIRST and `best == -1` second — `v27` is called even when `best == -1`. Our old spelling (`best == -1 || v27 || …`) skipped `v27` there. The shipped order (v27-first) reproduces the target's stream; verdict **CLEARED** (target ground truth; measured +2 in the final context, −3 in the pre-P3 context — the module's second confirmed context-dependence datapoint). The lazy seed forms keep the stream identical (2× `GetEconomicTurn`, 2× `seed_` reads, 1× `v27` per tie-break — the very sites now match the target byte-for-byte), verdict **CLEARED**.

**Three numbers, before → after (canonical evidence, build-a):**

| member | object equal/compared | linked equal | first_diff | differing | built/target |
|---|---:|---:|---:|---:|---:|
| GetFavoriteTradePartner | 87/433 → **232/433** | 89 → **237** | 2 → 2 | 372 → **224** | 444 → **461**/**461 (exact length)** |
| all other 101 code members | unchanged | — | — | — | — |

Object totals: 4,366/14,799 → **4,511/14,799** (+145); exact_outside **69/102** held; raw_exact 13; reloc bytes 1,673 (unchanged). Linked 13/102 exact (501 B, 576 padded). Data 6/9 exact outside relocations + 3 raw exact, 102/102 unmasked equal, 196 reloc bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout differences (unchanged). `measure.py` compared ALL 111 rows after every probe: only GFTP ever moved; no exact-member regression anywhere.

**Walls recorded (do not re-attempt without a new mechanism):**
1. **GFTP inlinee h-homes** — M2 (the only direct spelling) measured −120; the h1→EBP / seed→slot mirror and the frame 0x14-vs-0x18 displacement cascade (~157 B in the two long tail runs + ~15 single-byte slot displacements) ride on it. Inliner-level.
2. **Tail redundant re-test + `ecx=-1` materialization** — Form C folds the re-test (VC5 proves the guard); Form D keeps it but nets −1 byte. Residual ≤4 B.
3. **Lose-arm lea register roles** — ours `lea edi,[eax+eax*4]; lea edi,[edi+edi*4]` vs target `lea eax,…; lea edi,[eax+eax*4]`; scheduler-internal, no spelling lever.
4. **GPDeterminer b-operand early-cache** — ours caches `b` into EDX before the leas (target loads it late into EAX and reloads it from `[esp+0xc]` at the fallback). Round 7 tried operand swap, `h += b` split, named `rr`, signed `long h`; round 10 adds the `(h + b) * 7` re-association — five inert spellings ⇒ wall confirmed at 36/68, differing 35, fd 2.

Canonicalization: `udip-r10c1` and `udip-r10c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hash verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `3ca68d9e369877f799c442a8c0d355e129ed2297f75a9b3de5cea0495e687ddc`). The two objects are 58,221 bytes each and differ in exactly one raw byte (COFF TimeDateStamp at offset 4). Evidence, public summaries, reports (111 per side) and audits regenerated; A/B per-member evidence identical (111/111 rows).

- Object A: 58,221 bytes, SHA-256 `d3e1f9a15d7dd9e5465305dde93ee12138386191d715e248558cad7e7577e893`.
- Object B: 58,221 bytes, SHA-256 `846db5de0af2758d86c99990b8cd230fad7f5f5568ff1643bb37121fb782ea07`.
- Linked A (host.exe): `ff5bf2c3a7169eae943b7397fc6b8459b2a8452de9ffd00b02d4c0487ea02d36`.
- Linked B (host.exe): `76e07407d33fc9e07da43e4d89705d48acb0651bd27dc3b13dee46c6183bab28`.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-9 canonical, SHA `b2a77072…` verified); mid-round **DRIFT reported and explained** — the check compares against the OLD canonical build-a, and this round's accepted GFTP delta was already in the source (1800 code bytes differ = the accepted +145 window plus layout; not unintended drift — the rebuild reproduced 232/433 and the 69/102 exact set exactly); end **OK / OK** against the NEW canonical (`udip-drift-r10-start/mid/end1/end2`; tag dirs wiped; canonical tags never used for drift).

Input audit unchanged in kind: 3 source files, 2,175 lines, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences; 2 string literals, both in the reference.

Status: **partial — large GFTP move, no closure.** All 111 rows accounted for (102 code members: 69 exact outside relocations; 9 data rows unchanged). 33 code members remain non-exact outside relocations. Round-11 leads, if any: **none in GFTP** (wall proven at the spelling level; a future round would need inliner-level control this project does not have) and **none in GPDeterminer** (five inert probes). The remaining 33 open members are large-body transcription efforts (IsActionAllowed 95/1643, SetTreatyStatus 177/601, FreeColoniesOf 19/504, InitializeTables 80/967 …) — owner review of the spend is recommended before any further round on this module.

## Round 9 (69 → 69 exact; no accepted change — the BRL allocator swap is now a PROVEN wall)

Scope was `?BuildRelationshipList` (184/231, linked fd 19, differing 53, built 238/target 239) — round 8's pure i↔shadow EDI/EBX allocator swap — and, only if it closed, `?GetFavoriteTradePartner`. BRL did not close; GFTP was therefore not touched (87/433 stands, round-8 slot-packing wall untouched).

**The residual, fully mapped** (both disassemblies diffed instruction by instruction): 31 instructions differ, every one of them the SAME LENGTH on both sides — a pure register-role mirror. Target: `i`(16-bit ops)→EDI, movsx shadow→EBX, list→EBP, a→ESI, gCountries-ptr→EAX, hasMinor→DL, movsx-a temp/shift value→EAX, gp-ptr/mask→EDX/ECX, Insert-arg lea→EAX, vtable→EDX. Ours: the exact mirror (i→EBX, shadow→EDI, ptr→ECX, hasMinor→AL, movsx-a/shift→EDX, gp/mask→EAX, arg lea→ECX, vtable→EAX). If the flip landed, all 53 bytes close at once (built 239 = target 239).

**Lever matrix, one at a time, all measured on the object score (canonical flags `/O2 /Ob2`, throwaway tags `udip-r9x1..x5`):**

| # | lever | object equal | verdict |
|---|---|---:|---|
| E1 | explicit named shadow `long i_l = i_x43;` at body top, all 32-bit uses through it | 184/231 | byte-identical code — neutral |
| E2 | same shadow declared at function scope (before `int lo, hi`) | 184/231 | neutral |
| E3 | reference alias on the counter (`short &ri = i_x43;`, all uses through it) | 184/231 | neutral — VC5 folds the reference away |
| E4 | fold the `long mask` local into the bool (`(gGreatPowers[a]->fieldb28_ & (1 << i)) != 0`) | 184/231 | neutral |
| E5 | `int` counter with explicit `(short)` casts at every 16-bit use (header test, `i==a`, `rec[0]`) | **18/231 (−166)** | the flip happens but cascades destructively — see below |
| E6 | named walk pointer `TCountry **p` | not built | ruled out from the target's bytes: the arms contain no pointer-init stores (`mov edi,6; mov dword [esp+0x10],0x15; jmp; xor edi,edi; mov dword [esp+0x10],5` only) and the `movsx`+`lea gCountries` is peeled *inside* the loop entry (after the `jg` exit test) — a pre-loop `p` would sit before that test, a per-iteration `p=&gCountries[i]` would kill the walk/lockstep-inc. A named p cannot produce the target shape. |
| E7 | splitting the loop body into a helper (declaration/definition split) | not built | structurally impossible: the target's full 239 bytes contain no thunk/stub — the only call is the vtable `call [edx+0x38]` (Insert). A helper split adds a call the target lacks. |

E5's cascade (the decisive measurement): the `int` counter DID take EDI (`mov edi,6`), but the cast-temp took ECX (`movsx ecx,di`) — a volatile register, because it dies before the Insert call. That ejected `this` into EBP (`mov ebp,ecx` — no spill slot), `list` fell to EBX, the strength-reduced gCountries walk disappeared (no `[esp+0x28]` slot, no `add ecx,4`), the frame shrank `sub esp,0x10` → `sub esp,8`, and rec moved. Everything the target does was lost.

**Why the wall is now PROVEN, not just observed:**
1. The target's emitted instruction set forces counter type = `short`: a 16-bit primary (`cmp di,[esp+0x10]` signed, `cmp di,si`, 16-bit `rec[0]` store) *plus* a 32-bit derived view (`movsx ebx,di` peeled once, lockstep `inc ebx`, used by the walk `lea`, the `shl` count and the table0_ `lea`). An `int` primary cannot produce the movsx+lockstep-inc pair; killing the casts kills the shadow.
2. With a `short` primary, VC5 colors the derived shadow into EDI and the primary into EBX — invariant under every variable-set-preserving spelling: E1–E4 here (byte-identical objects each time) plus round-8's named `TCountry *c` and the `long i_l` variants. Use counts, def positions and frame slots are fixed by the target's guard order, so nothing at the spelling level can re-rank the last two picks.
3. The only spelling that flips EDI/EBX changes the variable set (E5), and every such change cascades through `this`/`list`/frame — measured 18/231.
4. ⇒ the i16=EDI/shadow=EBX pick is unreachable from any pure-C++ spelling of this loop. Stop re-attempting; a future round would need a scheduler-level lever this project does not have.

**Round-8 walls re-affirmed, not re-attempted:** InflictWarPenalty prelude register-role package (~90 B, not patch-reachable); VC5 folding `w = c` to a constant where the target reloads the slot; war-select bare-sete (round-3 matrix). The materialized-bool guard idiom was NOT applied anywhere this round (round 8 showed it is context-dependent: +100 in BRL, −22 in IWP — BRL's copies are already in place and were left untouched).

`?GetFavoriteTradePartner` (87/433, linked fd 2, differing 372, built 444/target 461): scope was conditional on BRL closing; it did not, so the round-8 state stands — its h==0-fallback semantics (reads uninitialized stack on iteration 1) remain target-verified, and the second-best-index/array-bookkeeping forms listed for this round were NOT measured. Do not record them as tried.

Three numbers, before → after: **unchanged** — BuildRelationshipList object 184/231, linked equal 186 / first_diff 19 / differing 53, built 238/target 239; module object totals 4,366/14,799 equal, 69/102 exact outside relocations, 13 raw exact, reloc bytes 1,673 (identical to canonical round-8 evidence, both builds).

Canonicalization: **none needed** — no source change was accepted; the canonical evidence, reports and audits from round 8 (`udip-{a,b}.json` + public, objects SHA-256 `d3283e8d…`, `09cc3b8c…`) remain valid. Canonical `build-a/`/`build-b/` were not rebuilt or touched. Source verified byte-identical to the round-8 canonical (`UDiplomacyMgr.cpp` SHA-256 `b2a77072c504f98ecee627d56744c93816a808c7d341a07d8c8e54d507f79012`; snapshots `/tmp/opencode/udip/snap-0`, `snap-1`).

Drift checks (throwaway tags only, per the §6 operational note): round start **OK**, after the final revert **OK**, end **OK / OK** (`udip-drift-r9-start/mid/end`; all tag dirs wiped afterwards — canonical tags never used). Input audit unchanged: 3 source files, 0 byte arrays / hex literals / number arrays / inline asm / copied reference sequences (no source change).

Status: **wall round — no movement**. All 111 rows accounted for as in round 8; 33 code members remain non-exact outside relocations. Round-10 leads, if any: none for BRL (wall proven); GFTP's slot-packing and the GPDeterminer b-operand scheduling (36/68) remain the only cheap leads, both documented in round 8.

## Round 8 (69 → 69 exact; +121 equal unmasked bytes; one semantics fix banked)

All three round-6 leads worked; the war-select bare-sete (lead 4) was not touched — the round-3 matrix stands. Accepted net moves, all in `UDiplomacyMgr.cpp`:

**1. BuildRelationshipList 84/231 → 184/231 (object), linked first_diff 51→19, differing 154→53, built 221→238 (target 239).**
The round-6 "missing init" lead resolved into the **materialized-bool guard idiom**: the target lowers both loop guards through a bool local — `xor edx,edx; cmp word [eax+0x12e],-1; sete dl; test dl,dl; je` for field12e (spelled `bool hasMinor = gCountries[i]->field12e_ == -1; if (!hasMinor) continue;`) and `and ecx,eax; neg ecx; sbb ecx,ecx; neg ecx; test cl,cl; je` for the mask test (spelled `bool maskOK = (mask & (1 << i)) != 0;` inside the `a < 6` block). Second: the rec-store order is rec[0], rec[2], rec[1] (a before the table0 read). Semantic audit: **CLEARED** (guard rewrites are logically identical; the rec reorder is side-effect-free — `Insert` is called after all stores). Residual wall: a pure register-role swap — target keeps the loop counter in EDI (16-bit ops) with its movsx shadow in EBX, ours the reverse; every swapped-register instruction differs. A named `TCountry *c = gCountries[i]` local was byte-neutral (reverted).

**2. InflictWarPenalty 19/524 → 38/516 (object), linked built 454→541 (target 544), differing 527→505.**
- **SEMANTICS FIX (target-verified):** the c!=1 arm's delta divides by **200, not 100**. The target's `mov eax,0x51eb851f; imul ecx; sar edx,6; mov eax,edx; shr eax,0x1f; add edx,eax` is exactly `x/200` (verified numerically for all x in ±3000; `sar edx,5` — which our /100 produced — is exactly `x/100`). The round-6 note "delta = (90-rel)*rel/100 via magic/sar 6" was wrong on the divisor. Verdict: **FIXED** — the shipped game's behaviour is /200; the byte score never caught it because the member was 19/524.
- **w-init moved into the c-arms:** `w = c;` in the c==1 arm (guarded by `c == 1`, so provably 1 — CLEARED), `w = 4;` in the else arm; `w` is `short`, declared before the arms, and the chain overwrites it. Target evidence: the c==1 paths reload c from its arg slot (`mov ebp,[esp+0x30]`) and the else path holds `mov ebp,4`; the loop's w-fallback consumes whatever survived.
- **Loop typing:** `short i_x31` (16-bit compare `cmp di,0x16` in target, guards compared against the raw arg slots), `short change` (the `movsx eax,ax` before the c==0 halving and `test ax,ax` in the nv-select), unconditional `short tb = table0_[b][i]` load before the w==1000 branch. All **CLEARED** (value ranges unchanged; the /2, idiv and selects identical).
- Rejected probes: materialized field12e guard here (**16/516, −22** — the idiom that gained +100 in BuildRelationshipList regresses here; context-dependent, not globally applicable); w-init without the loop retyping (16/516); ternary operand flip `(6 <= i_x31)` (byte-neutral, reverted).
- Walls: (a) the target prelude spills `this` to `[esp+0x10]` and reads a/b BEFORE the callee-saved pushes, rel lives in DI, w in EBP — ours: this→EDI (spilled from there), args post-push, rel in BP, w in EDI. The register-role package is not reachable by local re-spelling (round-6 wall, now measured further). (b) our VC5 folds `w = c` to the constant under the known branch (`mov edi,0x1`); the target keeps the memory reload (`mov ebp,[esp+0x30]`) — no spelling found that keeps the reload, and the w home register follows from it.

**3. GetFavoriteTradePartner 84/433 → 87/433 (object).**
The two unknown frame slots from round 6 are identified: they are the **inlinee `h` homes** — VC5's inline expansion of the two GPDeterminer calls stores each `h` (post-`imul+inc`) to a caller stack slot (`[esp+0x18]`, `[esp+0x24]`) across the neighbouring call, and the `h == 0` fallbacks read those same slots — i.e. the shipped game's iteration-1 fallback reads uninitialized stack, and later iterations read the previous iteration's h. Ours keeps h1 in EBP (callee-saved, no store) and spills seed2 instead — a VC5 inline-frame slot-packing choice. Accepted: named `long r1 = GPDeterminer(i_x47, a); long r2 = GPDeterminer(best, a);` before the tie-break if (+3). Rejected: `short r1/r2` (85); splitting `h = (long)r * 22; h += b;` in GPDeterminer (byte-neutral everywhere — round-7 "inert" confirmed). Wall: the slot-packing/reload shape is not reachable by call-site spelling.

**Collateral, documented:** CalculateRatings 20/426 → 19/426 — one frame-slot displacement byte in `lea eax,[esp+0x48]` → `[esp+0x30]` (same 0x50 frame size); VC5 lays the address-taken local differently after the TU changes. Built length unchanged (424). All other 98 code members byte-identical to the previous canonical.

Three numbers, before → after (canonical evidence):

| member | object equal/compared | linked equal | first_diff | differing | built/target |
|---|---:|---:|---:|---:|---:|
| BuildRelationshipList | 84/231 → **184/231** | 85 → **186** | 51 → **19** | 154 → **53** | 221 → **238**/239 |
| InflictWarPenalty | 19/524 → **38/516** | 17 → **39** | 2 → 3 | 527 → **505** | 454 → **541**/544 |
| GetFavoriteTradePartner | 84/433 → **87/433** | 87 → **89** | 2 → 2 | 374 → **372** | 449 → **444**/461 |
| CalculateRatings | 20/426 → 19/426 | 20 → 19 | 2 → 2 | 434 → 435 | 424 → 424/454 |

Object totals: 4,245/14,807 → **4,366/14,799**; exact_outside 69 → 69; raw_exact 13; data 6/9 exact outside relocations + 3 raw exact (unchanged); linked 13/102 exact (unchanged). reloc bytes 1,665 → 1,673.

Canonicalization: `udip-r8a` and `udip-r8b` were built with `/O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. The two objects differ in exactly one raw byte (the COFF TimeDateStamp at header offset 4). Evidence, reports and audits regenerated (`udip-{a,b}.json` + `-public`, `reports-udip-{a,b}/`, `input_audit_udip_{private,public}.json`: 3 source files, 2,176 lines, zero byte arrays / hex literals / number arrays / inline asm / copied reference sequences).

- Object A: 58,205 bytes, SHA-256 `d3283e8de9240caaa3571fcb88b7325022a9daaf5dee65980e1fbd466e942713`.
- Object B: 58,205 bytes, SHA-256 `09cc3b8c74a887bf1c56b968ceace8b864749a4f0b63463d268a84039a00ecf5`.
- Linked A: `5e8760ba93b8312e4a4b4bc35a32d3c624a8c37fd901d91affe307586db64f9e`.
- Linked B: `7c16b9b1443c273e5f57a6ccf20ed809b3babaa6c7bfb9530bad2a54b057ed9d`.

Drift checks: round start **OK** (source at canonical round-7 state), after every revert **OK**, and twice at the end against the new canonical **OK / OK**.

Round-9 leads, if any: (1) BuildRelationshipList's i/shadow register swap — an allocator-level wall unless a spelling force-flips VC5's pick; (2) InflictWarPenalty prelude restructure (this-spill-first, pre-push arg reads) — the largest remaining block (~90 bytes) and still not a patch; (3) GPDeterminer standalone (36/68): its whole residual is the b-operand scheduling (`mov edx,[esp+0xc]` early vs the target's late `mov eax,[esp+0xc]` + memory fallback) — the same shape our inlined copies now show.

Status: **partial**. All 111 rows are accounted for (102 code members: 22 compiler static-initializer helpers + 80 named target functions; 9 data rows). Object comparison: 69/102 code members exact outside relocation sites, 4,366/14,799 unmasked bytes equal, 1,673 relocation bytes, 13 raw exact. Linked comparison (host link): 13/102 exact (501 bytes, 576 padded). Data: 9/9 objects accounted, 3 raw exact strings, 6 exact outside relocations, 102/102 unmasked bytes equal, 196 relocation bytes. Gaps: 11/11 exact (208 bytes), 2 layout differences. 33 code members remain non-exact outside relocations. (Round 8: byte totals from 4,245/14,807; no exact-member count change.)

## Round 6 (69 → 69 exact; mapping round — no source change)

All experiments reverted; net source identical to round 5 (deterministic rebuild reproduced the round-5 SHAs byte-for-byte). Durable skeleton maps produced from the target disassembly:

**InflictWarPenalty** (target 544 B, `QAEXFFD`, frame 0x14): prologue reads a/b into eax/edx BEFORE the callee-saved pushes, `this` is spilled to `[esp+0x10]` (not a register), a→esi, b→ebx (movsx), `rel = table0_[a][b]` into di; the `c == 1` test reads c from memory `[esp+0x30]` and again after each SetRelationship call (reloaded into ebp). c==1 arm: `rel-50 >= 49` → SetRelationship(a,b,49) else SetRelationship(a,b,rel-50). c!=1 arm: delta = (90-rel)*rel/100 via magic 0x51eb851f/sar 6. The loop walks THREE pointers (`[esp+0x1c] += 4` gCountries, `[esp+0x14] += 4` table0_[b] row as dwords, `[esp+0x18] += 2` table0_[a] row as shorts) instead of indexing. Guards in order: IsLive → `i == [esp+0x28]` → `i == [esp+0x2c]` → null → field12e == -1 (materialized `xor edx,edx; sete dl; test dl,dl`). w-chain CONFIRMED in our order: `if (b < 6) w = (i >= 6) ? 8 : 4;` (branchless `setge al; dec al; and al,0xfc; add al,8`), `else if (i < 6) w = 8;`, `else if (b < 12) w = v42(b) ? 2 : 1000;` (branchless `neg al; sbb eax,eax; and eax,0xfffffc1a; add eax,0x3e8`). Our build diverges from the first instruction: frame 0x10 vs 0x14, `this` in EBX vs a stack slot, indexed (not walked) gCountries/table access, b loaded before a. A close rebuild needs the whole prelude restructured (this spilled to memory, a/b loaded pre-push), not a patch.

**BuildRelationshipList** (target 239 B, frame 0x10): guard lowering uses materialized bools — `xor edx,edx; cmp [gCountries[i]+0x12e],-1; sete dl; test dl,dl; je skip` for the field12e == -1 check, and `neg ecx; sbb ecx,ecx; neg ecx; test cl,cl; je skip` for the mask-and check — where our build branches directly (`cmp; jne`). rec[0..2] live in frame slots E0-8/E0-6/E0-4 (i, table0_[a][i], a), rec[3] never written; Insert called through the list vtable +0x38 with the loop walking `[esp+0x28] += 4` for gCountries[i]. The materialized-bool guard idiom recurs here and in InflictWarPenalty's field12e — same unsolved lowering gap as the war-select xor.

**GetFavoriteTradePartner** (target 461 B, frame 0x18 vs our 0x14): prologue saves six values across slots `[esp+0x10]=-1 (best), [esp+0x14]=0 (i), [esp+0x18]=?, [esp+0x1c]=this, [esp+0x20]=gGreatPowers, [esp+0x24]=?, [esp+0x28]=lea of table3_[a]` — the extra slot's first-write/last-read needs the full 461-byte trace; not resolved this round.

**Negation-idiom scan result** (round-5 carry): `neg/sbb/inc` forms found only in InflictWarPenalty (the v42 select), BuildEmbassy (the arg select, matched), IsAttackAllowed(FFJ) (fixed round 4). The `!!x` variant (`neg; sbb; neg`) additionally appears in BuildRelationshipList's mask check and InflictWarPenalty's v42 select — both are "comparison value materialized then tested" lowerings, reinforcing that the original source materialized guard conditions as bool values at these sites (the same unsolved idiom family as the war-select).

## Round 5 (69 → 69 exact; byte-neutral round)

No member closed and no accepted net move — the round was a sweep of the remaining war-select and scheduling leads, all measured and reverted:
- AreInEstablishedWar guard-adjust form (`char war = (... ternary ...); if (a >= 12 || b >= 12) war = 1; if (war) return t2 != turn; return 0;`) tied the no-war form at 53/126 with the select going branchy (`jne; mov al,1`) — reverted to the no-war form (simpler, same score). `register char war` on IsAttackAllowed(FF) — neutral 49/88, reverted.
- The merged-test no-war form on IsAttackAllowed(FF) tied 49/88 but loses the target's sete/xor/test merge skeleton entirely — kept the ternary-of-constants form (structurally one xor away).
- RemoveEmbassiesOf member-read rewrite (drop the `v` local so `field12e_` reads stay in memory) — 65→64, VC5 loads the field once and CSEs the two identical block guards (the target compares memory, reloads, and keeps the two blocks far apart at +0x3a/+0x85 with different select idioms — `add eax,-200; movsx eax` vs `lea edx,[eax-200]; movsx edx`) — reverted.
- Negation-idiom scan (`neg/sbb/inc`) over all mismatched target bodies: hits only in IsAttackAllowed(FFJ) (already fixed round 4), InflictWarPenalty +0x13f (the branchless `v42(b) ? 2 : 1000` via `neg al; sbb eax,eax; and eax,0xfffffc1a; add eax,0x3e8` — our source has the same arms; its 505-byte residual is the w-chain if-order, a deeper rebuild), BuildEmbassy +0x60 (the `(a == 2) ? 0x14 : 0x12` arg select, already matched at 113/117).
- GetFavoriteTradePartner: the target's stack frame is 4 bytes larger (`sub esp,0x18` vs `0x14`) — one live local slot we cannot identify cheaply; everything after shifts. Not attempted.
- TerminateAlliance and GPDeterminer: no new candidates this round (recorded earlier as allocation-level differences).

Round-6 leads: (1) InflictWarPenalty w-chain if-order rebuild (`i_x31 < 6` tested first, then `b >= 12`, then the v42 select) against the target's +0f8..+0x14f block. (2) GetFavoriteTradePartner: find the missing live local (frame 0x18) — try a second best-index variable or an array-based bookkeeping. (3) BuildRelationshipList: the target's `xor edx,edx` before the field12e check is an init our reconstruction lacks (a zeroed loop-local at that CFG point). (4) The war-select bare-sete remains unsolved; recorded matrix in round 3 stands.

## Round 4 (68 → 69)

Closed: `?NonEnemyOwnsLand@@QAEDFJ@Z` (184 B) — moving `int i_x18 = 0;` INSIDE the `if (count >= 6)` block (declaration-position lesson again: the counter init outside hoisted prologue work and misplaced `push edi`). War-family byte gains: `IsInEstablishedWarWithAnybody` 61→63/128 and `WithOWNation` 58→60/125, `WithGP` held 61/127 — all three est selects rewritten as the variable-free nested form `if ((gA && gB && t1 == 6) || a >= 12 || i >= 12) { if (t2 != turn) return 1; }` (the merged-test form from the round-3 ledger). `IsAttackAllowed(FFJ)` 73→75/118 — the tail is a direct negation return (`return !NonEnemyOwnsLand(a, c);`, target lowers it branchlessly via `neg al; sbb eax,eax; inc eax`) and the powerIndex compare operand order is `a == gSimMgr->GetPowerIndex()`. IsAttackAllowed(FF) tied 49/88 in the no-war form (structurally further: loses the sete/xor/test merge skeleton) and was reverted to the ternary-of-constants form; AreInEstablishedWar kept the no-war form at 53/126 (+2). TerminateAlliance named-binds (`short tb/ta`) were neutral (66/83, reverted); GPDeterminer named-local sweep skipped — target reloads `b` from the stack twice, so a named local cannot match.

Round-5 leads: (1) AreInEstablishedWar's no-war form beat the ternary (53 vs 51) but both lack the target's war+cond skeleton (`sete al; jmp; xor al,al; test; jne; mov al,1`) — the ternary form has the skeleton with only the xor wrong (44); whichever shape the original used must materialize war in AL with no zeroing. (2) FFJ remainder: war select branchy-vs-je-merge and the shared RET1 block placement at +83. (3) The `return !f(...)` negation-return idiom (neg/sbb/inc) may recur in other mismatched functions — grep candidates: IsAtWarWith* are exact, but large bodies not yet audited for it. (4) Same declaration-position audit for other mismatched functions with counters (RemoveEmbassiesOf, BuildRelationshipList, InflictWarPenalty, GetFavoriteTradePartner).

## Round 1 (64 → 67)

Closed in round 1: `?AddsEntanglements@@QAEDFF@Z` and `?EnemyOwnsLand@@QAEDFJ@Z` (scan loops rewritten `do { ... } while (++i < 6)` so `continue` jumps to the increment at the loop bottom; NonEnemy variant keeps the entry check as `if (count >= 6) { ... } return 0;` so the `return 0` epilogue is shared); `?PostThyself@TNextDiplomationCommand@@QAEXH@Z` (target epilogue is `ret 4`, so the member takes one 4-byte argument it never reads; row renamed from the guessed `...QAEXXZ` — the function has no callers anywhere in the shipped exe). BuildEmbassy improved to 113/117 via the `(old == 0 && a == 1) || (old != 0 && a == 2)` guard. Rejected: arg-renamed TerminateAlliance (VC5 constant-propagates `c == 1` into the InflictWarPenalty argument), init-then-assign war locals.

## Round 2 (67 → 68)

Closed in round 2:
- `?GetTreatyStatusText@@QAEXFFAAVCStr255@@@Z` (72 B) — the switch lists ALL case values (0, 1, 5 grouped with `break;` + 2/3/4/6 with the call), which fires VC5's jump-table generator exactly like the target (table entries 0/1/5 → default, 2/3/4/6 → call); the `short status` local was removed so the single table load feeds both the switch value and the call argument.

Round-2 improvements, kept (measured after every change): IsInEstablishedWarWithAnybody 21→61/128, WithOWNation 19→58/125, WithGP 21→61/127, AreInEstablishedWar 42→44/126 — `bool est; if (war-condition || a >= 12 || i >= 12) est = table2 != turn; else est = false;` per iteration; IsAttackAllowed(FF) 42/88 but its tail now matches exactly via `bool war` if/else + `if (war || a >= 12 || b >= 12) return 1; return war;` (the final `return war` keeps the value in AL so the fallthrough epilogue returns AL without re-storing). BuildEmbassy held at 113/117. All 68 prior exact members verified after each accepted change.

Round-2 attempts rejected (reverted or not applied): `(char)`-cast ternary arms (codegen identical to int ternary); `char`-typed if/else select (identical); init-if with `int j` outside the for in UpdateTables (no change, reverted); NonEnemy owners-array moved out of the entry-if (8/156, much worse); GPDeterminer operand swap, `h += b` split, named `rr` local, signed `long h` — b-load still schedules early into EDX (36/68 unchanged, reverted to plain form).

Ledger notes for round 3: (1) the war-family select true arm needs an 8-bit materialization (`sete al` with no leading `xor eax,eax`); every char/bool/ternary/if-else spelling tried produces `xor eax,eax; sete al` — AreAtWar proves VC5 emits the bare form when the comparison feeds a char return directly, so the select may need to reach an 8-bit consumer sooner. (2) FFJ: the powerIndex return-1 block placement (shared at end vs inline) differs. (3) TerminateAlliance: register roles this→EBX, b→ESI, a→EDI in target vs a→EBX, b→EDI, this→ESI in build; args (a, b, 4, 1)/(a, b, 0)/(b, a, 0x139)/(0x18, b, a, 0, 0) are confirmed correct. (4) NonEnemyOwnsLand 98/156: loop + entry + tail all match; leftovers are `xor ebx/xor esi` hoisting, `push edi` placement, first owner-store scheduling.

## File inventory

Module tree (`.local/m5/modules/udiplomacymgr/`):
- `src/decls.h` — reconstructed declarations/layouts for `TDiplomacyMgr`, `TObject`/`TCommand`/`TStream`, `TCountry`/`TGreatPower`/`TMinor`, lists, globals and small file-scope value types
- `src/UDiplomacyMgr.cpp` — candidate definitions in target order: 22 file-scope initializers, `GPDeterminer`, list/manager methods, command methods and helper functions; pure C++ source only
- `src/host.cpp` — link-only host definitions for external methods, globals and `main`
- `compile.sh`, `build.sh` — isolated `D:\udip\` staging (`/mnt/c/Temp/openimp2/src-d/udip/`), `D:\udip\tmp` temp, tags `udip-a`/`udip-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`
- `members.py`, `members.json` — 111 rows: 22 initializer + 80 named function + 9 data
- `build-a/`, `build-b/` — copied build output directories

Evidence (`.local/evidence/modules/`): `udip-a.json`, `udip-a-public.json`, `udip-b.json`, `udip-b-public.json`, `reports-udip-a/`, `reports-udip-b/`, `input_audit_udip_private.json`, `input_audit_udip_public.json`.

## Evidence summaries

```json
{
  "data": {
    "bytes_compared": 102,
    "bytes_equal": 102,
    "exact": 3,
    "exact_outside_relocations": 6,
    "missing": 0,
    "objects": 9,
    "relocation_bytes": 196
  },
  "functions": 102,
  "gaps": {
    "compared": 11,
    "exact": 11,
    "exact_bytes": 208,
    "layout_differences": 2
  },
  "linked": {
    "compared": 102,
    "exact": 13,
    "exact_bytes": 501,
    "exact_with_padding": 13,
    "exact_with_padding_bytes": 576,
    "missing": 0
  },
  "object": {
    "bytes_compared": 14807,
    "bytes_equal": 4245,
    "compared": 102,
    "exact_outside_relocations": 69,
    "missing": 0,
    "raw_exact": 13,
    "relocation_bytes": 1665
  }
}
```

Two-build hashes:

```
f29cc8f8454b3bcbd75d4fcce764da6d7dc4df51062f3c0a4eadda0e3b1ec2d4  build-a/UDiplomacyMgr.obj
259c9197353cc3a1304f0ee3bf140ca8cee413d1dc7fcd2c26fd5928939771a2  build-b/UDiplomacyMgr.obj
23b391e4cbdd0c2b268451a5258a38924737fec8b5ef6a55146f74b4555148d9  build-a/host.exe
13f0076229bb75c187f7912b84d82a60c0645e22b2b43067334038866aeb4d74  build-b/host.exe
74e16ee102e19f7464fae6f3b8d91bcb44c37ef4061a60f704959ff7bde5e297  build-a/host.map
6772bd0a7f2a20968eb31912592e75054ca0bf705882bb4fbc9fe694527c0718  build-b/host.map
```The two builds are identical in code bytes; the objects differ in exactly one byte (the COFF TimeDateStamp at header offset 4), the exe/map only in timestamps and linker incremental/map metadata as expected from the two clean link runs.

## Input audit

`input_audit_udip_public.json`: 3 source files (`src/decls.h`, `src/UDiplomacyMgr.cpp`, `src/host.cpp`), 2172 lines, 0 binary inputs, 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 copied byte sequences found in the reference; 0 placeholder marker lines; 350 empty bodies (external/host stubs and declarations), 50 constant-returning bodies (host stubs), and 2 string literals, 2 found in the reference. The target binary was used read-only as the comparison oracle only.

## Member table (111 rows: 102 code + 9 data)

| # | name | entry | size | kind | object reloc sites | linked address | linked result |
|---|------|-------|------|------|--------------------|----------------|---------------|
| 1 | `_$E124` | 0x00521ab0 | 13 | code | 2 | 0x00402360 | mismatch |
| 2 | `_$E127` | 0x00521ad0 | 13 | code | 2 | 0x00402380 | mismatch |
| 3 | `_$E130` | 0x00521af0 | 23 | code | 4 | 0x004023a0 | mismatch |
| 4 | `_$E133` | 0x00521b20 | 23 | code | 4 | 0x004023d0 | mismatch |
| 5 | `_$E136` | 0x00521b50 | 30 | code | 1 | 0x00402400 | mismatch |
| 6 | `_$E139` | 0x00521b80 | 21 | code | 2 | 0x00402430 | mismatch |
| 7 | `_$E142` | 0x00521bb0 | 21 | code | 2 | 0x00402460 | mismatch |
| 8 | `_$E145` | 0x00521be0 | 30 | code | 5 | 0x00402490 | mismatch |
| 9 | `_$E148` | 0x00521c10 | 11 | code | 1 | 0x004024c0 | mismatch |
| 10 | `?GPDeterminer@@YAFHH@Z` | 0x00521c30 | 72 | code | 1 | 0x004024e0 | mismatch |
| 11 | `?CreateObject@TSortedByRelationshipList@@SGPAVCObject@@XZ` | 0x00521ca0 | 80 | code | 7 | 0x00402550 | mismatch |
| 12 | `?GetRuntimeClass@TSortedByRelationshipList@@UBEPAUCRuntimeClass@@XZ` | 0x00521d10 | 6 | code | 1 | 0x00402640 | mismatch |
| 13 | `??0TSortedByRelationshipList@@QAE@XZ` | 0x00521d30 | 18 | code | 2 | 0x00402660 | mismatch |
| 14 | `??_GTSortedByRelationshipList@@UAEPAXI@Z` | 0x00521d60 | 30 | code | 2 | 0x00402690 | mismatch |
| 15 | `??1TSortedByRelationshipList@@UAE@XZ` | 0x00521d90 | 5 | code | 1 | 0x004026c0 | mismatch |
| 16 | `?ISortedByRelationshipList@TSortedByRelationshipList@@QAEXXZ` | 0x00521db0 | 7 | code | 0 | 0x004026e0 | exact with padding |
| 17 | `?Compare@TSortedByRelationshipList@@UAEFPAD0@Z` | 0x00521dd0 | 209 | code | 3 | 0x00402700 | mismatch |
| 18 | `?CreateObject@TDiplomacyMgr@@SGPAVCObject@@XZ` | 0x00521ef0 | 48 | code | 2 | 0x00402810 | mismatch |
| 19 | `?GetRuntimeClass@TDiplomacyMgr@@UBEPAUCRuntimeClass@@XZ` | 0x00521f30 | 6 | code | 1 | 0x00402850 | mismatch |
| 20 | `??0TDiplomacyMgr@@QAE@XZ` | 0x00521f50 | 30 | code | 1 | 0x00402870 | mismatch |
| 21 | `??_GTDiplomacyMgr@@UAEPAXI@Z` | 0x00521f80 | 30 | code | 2 | 0x004028a0 | mismatch |
| 22 | `??1TDiplomacyMgr@@UAE@XZ` | 0x00521fb0 | 73 | code | 6 | 0x004028d0 | mismatch |
| 23 | `?IDiplomacyMgr@TDiplomacyMgr@@QAEXXZ` | 0x00522020 | 220 | code | 2 | 0x004029a0 | mismatch |
| 24 | `?InitializeTables@TDiplomacyMgr@@QAEXXZ` | 0x00522140 | 1055 | code | 22 | 0x00402a70 | mismatch |
| 25 | `?UpdateTables@TDiplomacyMgr@@QAEXF@Z` | 0x00522670 | 178 | code | 2 | 0x00402ef0 | mismatch |
| 26 | `?RemoveEmbassiesOf@TDiplomacyMgr@@QAEXF@Z` | 0x00522760 | 206 | code | 2 | 0x00402fe0 | mismatch |
| 27 | `?Free@TDiplomacyMgr@@UAEXXZ` | 0x00522870 | 43 | code | 0 | 0x004030b0 | exact with padding |
| 28 | `?ReadFrom@TDiplomacyMgr@@UAEXPAVTStream@@@Z` | 0x005228b0 | 428 | code | 4 | 0x004030f0 | mismatch |
| 29 | `?WriteTo@TDiplomacyMgr@@UAEXPAVTStream@@@Z` | 0x00522ad0 | 363 | code | 1 | 0x00403320 | mismatch |
| 30 | `?AreAtWar@TDiplomacyMgr@@QAEDFF@Z` | 0x00522ca0 | 64 | code | 2 | 0x004035a0 | mismatch |
| 31 | `?AreGPSWithCommonEnemy@TDiplomacyMgr@@QAEDFFPAH@Z` | 0x00522cf0 | 359 | code | 15 | 0x004035f0 | mismatch |
| 32 | `?IsAttackAllowed@TDiplomacyMgr@@QAEDFF@Z` | 0x00522ec0 | 96 | code | 2 | 0x004037d0 | mismatch |
| 33 | `?IsAttackAllowed@TDiplomacyMgr@@QAEDFFJ@Z` | 0x00522f40 | 138 | code | 5 | 0x00403860 | mismatch |
| 34 | `?NonEnemyOwnsLand@TDiplomacyMgr@@QAEDFJ@Z` | 0x00523000 | 184 | code | 7 | 0x00403930 | mismatch |
| 35 | `?EnemyOwnsLand@TDiplomacyMgr@@QAEDFJ@Z` | 0x005230f0 | 184 | code | 7 | 0x00403a40 | mismatch |
| 36 | `?AreInEstablishedWar@TDiplomacyMgr@@QAEDFF@Z` | 0x005231e0 | 138 | code | 3 | 0x00403b50 | mismatch |
| 37 | `?IsAtWarWithAnybody@TDiplomacyMgr@@QAEDF@Z` | 0x005232a0 | 86 | code | 2 | 0x00403c10 | mismatch |
| 38 | `?IsAtWarWithOWNation@TDiplomacyMgr@@QAEDF@Z` | 0x00523320 | 86 | code | 2 | 0x00403c90 | mismatch |
| 39 | `?IsAtWarWithGP@TDiplomacyMgr@@QAEDF@Z` | 0x005233a0 | 101 | code | 4 | 0x00403d10 | mismatch |
| 40 | `?IsInEstablishedWarWithAnybody@TDiplomacyMgr@@QAEDF@Z` | 0x00523430 | 140 | code | 3 | 0x00403da0 | mismatch |
| 41 | `?IsInEstablishedWarWithOWNation@TDiplomacyMgr@@QAEDF@Z` | 0x005234f0 | 137 | code | 3 | 0x00403e70 | mismatch |
| 42 | `?IsInEstablishedWarWithGP@TDiplomacyMgr@@QAEDF@Z` | 0x005235b0 | 139 | code | 3 | 0x00403f40 | mismatch |
| 43 | `?IsRecentFavoredGP@TDiplomacyMgr@@QAEDFF@Z` | 0x00523670 | 24 | code | 0 | 0x00404010 | exact with padding |
| 44 | `?IsRecentTradeFavorite@TDiplomacyMgr@@QAEDFF@Z` | 0x005236a0 | 24 | code | 0 | 0x00404040 | exact with padding |
| 45 | `?IsActionAllowed@TDiplomacyMgr@@QAEDFFW4eDipAction@@@Z` | 0x005236d0 | 1663 | code | 5 | 0x00404070 | mismatch |
| 46 | `?AddsEntanglements@TDiplomacyMgr@@QAEDFF@Z` | 0x00523f40 | 187 | code | 6 | 0x00404200 | mismatch |
| 47 | `?SetRelationship@TDiplomacyMgr@@QAEXFFF@Z` | 0x00524030 | 509 | code | 6 | 0x004042f0 | mismatch |
| 48 | `?SetRelationshipsToMatch@TDiplomacyMgr@@QAEXFF@Z` | 0x005242b0 | 91 | code | 0 | 0x00404570 | exact with padding |
| 49 | `?TerminateAlliance@TDiplomacyMgr@@QAEXFFDD@Z` | 0x00524330 | 103 | code | 5 | 0x004045f0 | mismatch |
| 50 | `?InflictWarPenalty@TDiplomacyMgr@@QAEXFFD@Z` | 0x005243c0 | 544 | code | 5 | 0x00404680 | mismatch |
| 51 | `?InflictNewWorldAttackPenalty@TDiplomacyMgr@@QAEXFF@Z` | 0x00524670 | 134 | code | 4 | 0x004048d0 | mismatch |
| 52 | `?GetAttackApproval@TDiplomacyMgr@@QAEDF@Z` | 0x00524730 | 316 | code | 16 | 0x00404990 | mismatch |
| 53 | `?StartDiplomacyPhase@TDiplomacyMgr@@QAEXXZ` | 0x005248c0 | 991 | code | 42 | 0x00404b40 | mismatch |
| 54 | `?SetLastDiploEffort@TDiplomacyMgr@@QAEXXZ` | 0x00524da0 | 23 | code | 1 | 0x00404fe0 | mismatch |
| 55 | `?FinishDiplomacyPhase@TDiplomacyMgr@@QAEXXZ` | 0x00524dd0 | 1228 | code | 5 | 0x00405010 | mismatch |
| 56 | `?byteswap@@YAXAAG@Z` | 0x005253e0 | 15 | code | 0 | 0x00406b50 | exact with padding |
| 57 | `?AddDeclarationOfWar@TDiplomacyMgr@@QAEXFF@Z` | 0x00525400 | 65 | code | 1 | 0x004050a0 | mismatch |
| 58 | `?IssueDeclarationsOfWar@TDiplomacyMgr@@QAEXXZ` | 0x00525470 | 910 | code | 38 | 0x00405110 | mismatch |
| 59 | `??_GTNextDiplomationCommand@@UAEPAXI@Z` | 0x005258f0 | 30 | code | 2 | 0x00406c30 | mismatch |
| 60 | `??1TNextDiplomationCommand@@UAE@XZ` | 0x00525920 | 7 | code | 1 | 0x00406c60 | mismatch |
| 61 | `?CalculateRatings@TDiplomacyMgr@@QAEXXZ` | 0x00525940 | 454 | code | 7 | 0x00405590 | mismatch |
| 62 | `?IsBoycott@TDiplomacyMgr@@QAEDFF@Z` | 0x00525b90 | 62 | code | 2 | 0x004057b0 | mismatch |
| 63 | `?GetRelationshipNotch@TDiplomacyMgr@@QAEFFF@Z` | 0x00525be0 | 49 | code | 2 | 0x00405800 | mismatch |
| 64 | `?GetTreatyStatusText@TDiplomacyMgr@@QAEXFFAAVCStr255@@@Z` | 0x00525c30 | 72 | code | 1 | 0x00405850 | mismatch |
| 65 | `?GetTreatyStatus@TDiplomacyMgr@@QAEFFF@Z` | 0x00525cc0 | 30 | code | 0 | 0x004058c0 | exact with padding |
| 66 | `?SetTreatyStatus@TDiplomacyMgr@@QAEXFFF@Z` | 0x00525cf0 | 25 | code | 1 | 0x004058f0 | mismatch |
| 67 | `?SetTreatyStatus@TDiplomacyMgr@@QAEXFFFD@Z` | 0x00525d20 | 682 | code | 21 | 0x00405920 | mismatch |
| 68 | `_$E151` | 0x005260b0 | 13 | code | 2 | 0x00406a30 | mismatch |
| 69 | `_$E154` | 0x005260d0 | 13 | code | 2 | 0x00406a50 | mismatch |
| 70 | `_$E157` | 0x005260f0 | 23 | code | 4 | 0x00406a70 | mismatch |
| 71 | `_$E160` | 0x00526120 | 23 | code | 4 | 0x00406aa0 | mismatch |
| 72 | `?GetEmbassyStatus@TDiplomacyMgr@@QAEFHH@Z` | 0x00526150 | 28 | code | 0 | 0x00405cb0 | exact with padding |
| 73 | `?GetNotchRange@TDiplomacyMgr@@QAEFF@Z` | 0x00526180 | 67 | code | 1 | 0x00405ce0 | mismatch |
| 74 | `?IsGreatPower@TDiplomacyMgr@@QAEDF@Z` | 0x00526210 | 12 | code | 0 | 0x00405d70 | exact with padding |
| 75 | `?GetRelationshipInNotch@TDiplomacyMgr@@QAEFFF@Z` | 0x00526230 | 117 | code | 1 | 0x00405d90 | mismatch |
| 76 | `?BuildRelationshipList@TDiplomacyMgr@@QAEXFFPAVTSortedByRelationshipList@@@Z` | 0x00526300 | 239 | code | 2 | 0x00405e60 | mismatch |
| 77 | `?GetNumAllies@TDiplomacyMgr@@QAEJJ@Z` | 0x00526430 | 42 | code | 0 | 0x00405f80 | exact with padding |
| 78 | `?GetAllyNumber@TDiplomacyMgr@@QAEJJJ@Z` | 0x00526470 | 64 | code | 0 | 0x00405fc0 | exact with padding |
| 79 | `?GetFavorite@TDiplomacyMgr@@QAEJJD@Z` | 0x005264c0 | 178 | code | 9 | 0x00406010 | mismatch |
| 80 | `?GetFavorite@TDiplomacyMgr@@QAEJJDF@Z` | 0x005265b0 | 344 | code | 12 | 0x00406100 | mismatch |
| 81 | `??0TSortedPtrList@@QAE@XZ` | 0x00526770 | 18 | code | 2 | 0x00406ad0 | mismatch |
| 82 | `?GetTradeOrder@TDiplomacyMgr@@QAEJJJ@Z` | 0x005267a0 | 184 | code | 5 | 0x004062c0 | mismatch |
| 83 | `?GetFavoriteTradePartner@TDiplomacyMgr@@QAEJJ@Z` | 0x00526890 | 461 | code | 7 | 0x004063a0 | mismatch |
| 84 | `?EliminateCountry@TDiplomacyMgr@@QAEXJ@Z` | 0x00526ae0 | 72 | code | 0 | 0x004065f0 | exact with padding |
| 85 | `?FreeColoniesOf@TDiplomacyMgr@@QAEXJ@Z` | 0x00526b50 | 560 | code | 14 | 0x00406660 | mismatch |
| 86 | `?CreateDiplomaticStandingsMessage@TDiplomacyMgr@@QAEPAUDataHunkMessage@@XZ` | 0x00526e10 | 109 | code | 2 | 0x004068d0 | mismatch |
| 87 | `?HandleDiplomaticStandingsMsg@TDiplomacyMgr@@QAEXPAUDataHunkMessage@@@Z` | 0x00526ea0 | 19 | code | 1 | 0x00406960 | mismatch |
| 88 | `?BuildEmbassy@TDiplomacyMgr@@QAEDFHH@Z` | 0x00526ed0 | 125 | code | 2 | 0x00406990 | mismatch |
| 89 | `?CreateObject@TNextDiplomationCommand@@SGPAVCObject@@XZ` | 0x00526f70 | 80 | code | 7 | 0x00406b70 | mismatch |
| 90 | `?GetRuntimeClass@TNextDiplomationCommand@@UBEPAUCRuntimeClass@@XZ` | 0x00526fe0 | 6 | code | 1 | 0x00406be0 | mismatch |
| 91 | `?PostThyself@TNextDiplomationCommand@@QAEXH@Z` | 0x00527000 | 41 | code | 3 | 0x00406c80 | mismatch |
| 92 | `?DoIt@TNextDiplomationCommand@@UAEXXZ` | 0x00527040 | 11 | code | 2 | 0x00406cc0 | mismatch |
| 93 | `_$E163` | 0x00527060 | 30 | code | 1 | 0x00406d10 | mismatch |
| 94 | `?ReadArray@@YAXPAVTStream@@PAFH@Z` | 0x00527090 | 49 | code | 0 | 0x00406e70 | exact with padding |
| 95 | `_$E166` | 0x005270e0 | 21 | code | 2 | 0x00406d40 | mismatch |
| 96 | `_$E169` | 0x00527110 | 21 | code | 2 | 0x00406d4d | mismatch |
| 97 | `_$E172` | 0x00527140 | 30 | code | 5 | 0x00406d70 | mismatch |
| 98 | `_$E175` | 0x00527170 | 11 | code | 1 | 0x00406da0 | mismatch |
| 99 | `_$E178` | 0x00527190 | 21 | code | 2 | 0x00406dc0 | mismatch |
| 100 | `_$E181` | 0x005271c0 | 16 | code | 2 | 0x00406df0 | mismatch |
| 101 | `_$E184` | 0x005271e0 | 21 | code | 2 | 0x00406e10 | mismatch |
| 102 | `_$E187` | 0x00527210 | 21 | code | 2 | 0x00406e40 | mismatch |
| 103 | `?classTSortedByRelationshipList@TSortedByRelationshipList@@2UCRuntimeClass@@B` | 0x006ff9b0 | 24 | data | 0 | 0x00445000 | exact outside relocations |
| 104 | `?classTDiplomacyMgr@TDiplomacyMgr@@2UCRuntimeClass@@B` | 0x006ff9c8 | 24 | data | 0 | 0x00445018 | exact outside relocations |
| 105 | `?classTNextDiplomationCommand@TNextDiplomationCommand@@2UCRuntimeClass@@B` | 0x006ff9e0 | 24 | data | 0 | 0x00445030 | exact outside relocations |
| 106 | `??_7TSortedByRelationshipList@@6B@` | 0x006ffab0 | 72 | data | 0 | 0x00445088 | mismatch |
| 107 | `??_7TDiplomacyMgr@@6B@` | 0x006ffb08 | 40 | data | 0 | 0x004450e0 | mismatch |
| 108 | `??_7TNextDiplomationCommand@@6B@` | 0x006ffb38 | 48 | data | 0 | 0x00445170 | mismatch |
| 109 | `??_C@_0BI@KEFJ@TNextDiplomationCommand?$AA@` | 0x0074b704 | 24 | data | 0 | 0x00450000 | exact |
| 110 | `??_C@_0O@IHJM@TDiplomacyMgr?$AA@` | 0x0074b720 | 15 | data | 0 | 0x0045001c | exact |
| 111 | `??_C@_0BK@HBDK@TSortedByRelationshipList?$AA@` | 0x0074b730 | 27 | data | 0 | 0x0045002c | exact |

## Exact ledger expectation

```
function 0x00521ab0 13 _$E124
function 0x00521ad0 13 _$E127
function 0x00521af0 23 _$E130
function 0x00521b20 23 _$E133
function 0x00521b50 30 _$E136
function 0x00521b80 21 _$E139
function 0x00521bb0 21 _$E142
function 0x00521be0 30 _$E145
function 0x00521c10 11 _$E148
function 0x00521c30 72 ?GPDeterminer@@YAFHH@Z
function 0x00521ca0 80 ?CreateObject@TSortedByRelationshipList@@SGPAVCObject@@XZ
function 0x00521d10 6 ?GetRuntimeClass@TSortedByRelationshipList@@UBEPAUCRuntimeClass@@XZ
function 0x00521d30 18 ??0TSortedByRelationshipList@@QAE@XZ
function 0x00521d60 30 ??_GTSortedByRelationshipList@@UAEPAXI@Z
function 0x00521d90 5 ??1TSortedByRelationshipList@@UAE@XZ
function 0x00521db0 7 ?ISortedByRelationshipList@TSortedByRelationshipList@@QAEXXZ
function 0x00521dd0 209 ?Compare@TSortedByRelationshipList@@UAEFPAD0@Z
function 0x00521ef0 48 ?CreateObject@TDiplomacyMgr@@SGPAVCObject@@XZ
function 0x00521f30 6 ?GetRuntimeClass@TDiplomacyMgr@@UBEPAUCRuntimeClass@@XZ
function 0x00521f50 30 ??0TDiplomacyMgr@@QAE@XZ
function 0x00521f80 30 ??_GTDiplomacyMgr@@UAEPAXI@Z
function 0x00521fb0 73 ??1TDiplomacyMgr@@UAE@XZ
function 0x00522020 220 ?IDiplomacyMgr@TDiplomacyMgr@@QAEXXZ
function 0x00522140 1055 ?InitializeTables@TDiplomacyMgr@@QAEXXZ
function 0x00522670 178 ?UpdateTables@TDiplomacyMgr@@QAEXF@Z
function 0x00522760 206 ?RemoveEmbassiesOf@TDiplomacyMgr@@QAEXF@Z
function 0x00522870 43 ?Free@TDiplomacyMgr@@UAEXXZ
function 0x005228b0 428 ?ReadFrom@TDiplomacyMgr@@UAEXPAVTStream@@@Z
function 0x00522ad0 363 ?WriteTo@TDiplomacyMgr@@UAEXPAVTStream@@@Z
function 0x00522ca0 64 ?AreAtWar@TDiplomacyMgr@@QAEDFF@Z
function 0x00522cf0 359 ?AreGPSWithCommonEnemy@TDiplomacyMgr@@QAEDFFPAH@Z
function 0x00522ec0 96 ?IsAttackAllowed@TDiplomacyMgr@@QAEDFF@Z
function 0x00522f40 138 ?IsAttackAllowed@TDiplomacyMgr@@QAEDFFJ@Z
function 0x00523000 184 ?NonEnemyOwnsLand@TDiplomacyMgr@@QAEDFJ@Z
function 0x005230f0 184 ?EnemyOwnsLand@TDiplomacyMgr@@QAEDFJ@Z
function 0x005231e0 138 ?AreInEstablishedWar@TDiplomacyMgr@@QAEDFF@Z
function 0x005232a0 86 ?IsAtWarWithAnybody@TDiplomacyMgr@@QAEDF@Z
function 0x00523320 86 ?IsAtWarWithOWNation@TDiplomacyMgr@@QAEDF@Z
function 0x005233a0 101 ?IsAtWarWithGP@TDiplomacyMgr@@QAEDF@Z
function 0x00523430 140 ?IsInEstablishedWarWithAnybody@TDiplomacyMgr@@QAEDF@Z
function 0x005234f0 137 ?IsInEstablishedWarWithOWNation@TDiplomacyMgr@@QAEDF@Z
function 0x005235b0 139 ?IsInEstablishedWarWithGP@TDiplomacyMgr@@QAEDF@Z
function 0x00523670 24 ?IsRecentFavoredGP@TDiplomacyMgr@@QAEDFF@Z
function 0x005236a0 24 ?IsRecentTradeFavorite@TDiplomacyMgr@@QAEDFF@Z
function 0x005236d0 1663 ?IsActionAllowed@TDiplomacyMgr@@QAEDFFW4eDipAction@@@Z
function 0x00523f40 187 ?AddsEntanglements@TDiplomacyMgr@@QAEDFF@Z
function 0x00524030 509 ?SetRelationship@TDiplomacyMgr@@QAEXFFF@Z
function 0x005242b0 91 ?SetRelationshipsToMatch@TDiplomacyMgr@@QAEXFF@Z
function 0x00524330 103 ?TerminateAlliance@TDiplomacyMgr@@QAEXFFDD@Z
function 0x005243c0 544 ?InflictWarPenalty@TDiplomacyMgr@@QAEXFFD@Z
function 0x00524670 134 ?InflictNewWorldAttackPenalty@TDiplomacyMgr@@QAEXFF@Z
function 0x00524730 316 ?GetAttackApproval@TDiplomacyMgr@@QAEDF@Z
function 0x005248c0 991 ?StartDiplomacyPhase@TDiplomacyMgr@@QAEXXZ
function 0x00524da0 23 ?SetLastDiploEffort@TDiplomacyMgr@@QAEXXZ
function 0x00524dd0 1228 ?FinishDiplomacyPhase@TDiplomacyMgr@@QAEXXZ
function 0x005253e0 15 ?byteswap@@YAXAAG@Z
function 0x00525400 65 ?AddDeclarationOfWar@TDiplomacyMgr@@QAEXFF@Z
function 0x00525470 910 ?IssueDeclarationsOfWar@TDiplomacyMgr@@QAEXXZ
function 0x005258f0 30 ??_GTNextDiplomationCommand@@UAEPAXI@Z
function 0x00525920 7 ??1TNextDiplomationCommand@@UAE@XZ
function 0x00525940 454 ?CalculateRatings@TDiplomacyMgr@@QAEXXZ
function 0x00525b90 62 ?IsBoycott@TDiplomacyMgr@@QAEDFF@Z
function 0x00525be0 49 ?GetRelationshipNotch@TDiplomacyMgr@@QAEFFF@Z
function 0x00525c30 72 ?GetTreatyStatusText@TDiplomacyMgr@@QAEXFFAAVCStr255@@@Z
function 0x00525cc0 30 ?GetTreatyStatus@TDiplomacyMgr@@QAEFFF@Z
function 0x00525cf0 25 ?SetTreatyStatus@TDiplomacyMgr@@QAEXFFF@Z
function 0x00525d20 682 ?SetTreatyStatus@TDiplomacyMgr@@QAEXFFFD@Z
function 0x005260b0 13 _$E151
function 0x005260d0 13 _$E154
function 0x005260f0 23 _$E157
function 0x00526120 23 _$E160
function 0x00526150 28 ?GetEmbassyStatus@TDiplomacyMgr@@QAEFHH@Z
function 0x00526180 67 ?GetNotchRange@TDiplomacyMgr@@QAEFF@Z
function 0x00526210 12 ?IsGreatPower@TDiplomacyMgr@@QAEDF@Z
function 0x00526230 117 ?GetRelationshipInNotch@TDiplomacyMgr@@QAEFFF@Z
function 0x00526300 239 ?BuildRelationshipList@TDiplomacyMgr@@QAEXFFPAVTSortedByRelationshipList@@@Z
function 0x00526430 42 ?GetNumAllies@TDiplomacyMgr@@QAEJJ@Z
function 0x00526470 64 ?GetAllyNumber@TDiplomacyMgr@@QAEJJJ@Z
function 0x005264c0 178 ?GetFavorite@TDiplomacyMgr@@QAEJJD@Z
function 0x005265b0 344 ?GetFavorite@TDiplomacyMgr@@QAEJJDF@Z
function 0x00526770 18 ??0TSortedPtrList@@QAE@XZ
function 0x005267a0 184 ?GetTradeOrder@TDiplomacyMgr@@QAEJJJ@Z
function 0x00526890 461 ?GetFavoriteTradePartner@TDiplomacyMgr@@QAEJJ@Z
function 0x00526ae0 72 ?EliminateCountry@TDiplomacyMgr@@QAEXJ@Z
function 0x00526b50 560 ?FreeColoniesOf@TDiplomacyMgr@@QAEXJ@Z
function 0x00526e10 109 ?CreateDiplomaticStandingsMessage@TDiplomacyMgr@@QAEPAUDataHunkMessage@@XZ
function 0x00526ea0 19 ?HandleDiplomaticStandingsMsg@TDiplomacyMgr@@QAEXPAUDataHunkMessage@@@Z
function 0x00526ed0 125 ?BuildEmbassy@TDiplomacyMgr@@QAEDFHH@Z
function 0x00526f70 80 ?CreateObject@TNextDiplomationCommand@@SGPAVCObject@@XZ
function 0x00526fe0 6 ?GetRuntimeClass@TNextDiplomationCommand@@UBEPAUCRuntimeClass@@XZ
function 0x00527000 41 ?PostThyself@TNextDiplomationCommand@@QAEXH@Z
function 0x00527040 11 ?DoIt@TNextDiplomationCommand@@UAEXXZ
function 0x00527060 30 _$E163
function 0x00527090 49 ?ReadArray@@YAXPAVTStream@@PAFH@Z
function 0x005270e0 21 _$E166
function 0x00527110 21 _$E169
function 0x00527140 30 _$E172
function 0x00527170 11 _$E175
function 0x00527190 21 _$E178
function 0x005271c0 16 _$E181
function 0x005271e0 21 _$E184
function 0x00527210 21 _$E187
data 0x006ff9b0 24 ?classTSortedByRelationshipList@TSortedByRelationshipList@@2UCRuntimeClass@@B
data 0x006ff9c8 24 ?classTDiplomacyMgr@TDiplomacyMgr@@2UCRuntimeClass@@B
data 0x006ff9e0 24 ?classTNextDiplomationCommand@TNextDiplomationCommand@@2UCRuntimeClass@@B
data 0x006ffab0 72 ??_7TSortedByRelationshipList@@6B@
data 0x006ffb08 40 ??_7TDiplomacyMgr@@6B@
data 0x006ffb38 48 ??_7TNextDiplomationCommand@@6B@
data 0x0074b704 24 ??_C@_0BI@KEFJ@TNextDiplomationCommand?$AA@
data 0x0074b720 15 ??_C@_0O@IHJM@TDiplomacyMgr?$AA@
data 0x0074b730 27 ??_C@_0BK@HBDK@TSortedByRelationshipList?$AA@
```

## Round 7 (instruction-level signedness correction; no member closed)

No member reached exactness; the module remains **69/102**, with **4,245/14,807** unmasked bytes equal and all 69 previously-exact members preserved. The only retained source change is `unsigned long h` in `GPDeterminer`, which replaces the candidate's signed `sar eax,0xc` with the target's logical `shr eax,0xc`. It has no byte-score regression. The remaining residual is the `22*r + b` scheduling, not the shift opcode.

Touched-member metrics from the final canonical evidence:

| member | equal/compared before → after | linked first difference | linked differing bytes |
|---|---:|---:|---:|
| `?GPDeterminer@@YAFHH@Z` | 36/68 → **36/68** | 2 → 2 | 35 → **35** |
| `?BuildEmbassy@TDiplomacyMgr@@QAEDFHH@Z` | 113/117 → **113/117** | 91 → 91 | 10 → **10** |
| `?UpdateTables@TDiplomacyMgr@@QAEXF@Z` | 155/170 → **155/170** | 7 → 7 | 21 → **21** |
| `?TerminateAlliance@TDiplomacyMgr@@QAEXFFDD@Z` | 66/83 → **66/83** | 5 → 5 | 32 → **32** |
| `?IsAttackAllowed@TDiplomacyMgr@@QAEDFF@Z` | 49/88 → **49/88** | 19 → 19 | 45 → **45** |
| `?IsAttackAllowed@TDiplomacyMgr@@QAEDFFJ@Z` | 75/118 → **75/118** | 25 → 25 | 59 → **59** |

Measured walls and rejected probes:

- `BuildEmbassy`: named `int event` was inert; `short event` regressed to 87/117, and materialising `bool two` regressed to 29/117. The selector still materializes after the `c` push.
- `UpdateTables`: a named `table0_[country]` row pointer regressed to 24/170; the target's ESI row register remains unmatched.
- `TerminateAlliance`: `self` and `a` aliases were inert for this member and cost a byte in `CalculateRatings`, so both were reverted.
- `GPDeterminer`: statement splitting, an `int turn` copy, and unsigned `wideB` were inert. Only the `unsigned long h` shift correction was retained.
- `IsAttackAllowed(FF)`: direct BOOL assignment and splitting the `war`/`>=12` tests did not change the 49/88 score and had an external residual cost.
- `IsAttackAllowed(FFJ)`: splitting the two early returns regressed to 55/118 and was reverted.

No closures were banked, so no new call-target result is reported.

Canonicalization: `udip-r1a` and `udip-r1b` were built with `/O2 /Ob2`, **4 seconds apart**, and copied to `build-a/` and `build-b/`. Evidence, reports and audits were regenerated.

- Object A: 58,105 bytes, SHA-256 `7ebe29627f45f39640a8ac97f75a9032fbcbebadc77a6f7ac6444c5b5e22788f`.
- Object B: 58,105 bytes, SHA-256 `468547bb2fb4cdf1c5964ec55e7267d5930c0951e1a7b3616b0c31af8eeab50a`.
- Linked A: `8502ceba0fa9a3d40090989ffa9bfb14d60bcbe7d7f736e8196cc74ff6546916`.
- Linked B: `705c4b0eef636807bf753f3611090ddb2c9565da02348524af7af266ccee9606`.

The objects agree outside the COFF timestamp (raw difference only at offset 4). Data remain **6/9 exact outside relocations** and **3 raw exact**, with **102/102** unmasked bytes equal. Audit: 3 source files, 2172 lines, zero byte arrays, number arrays, hex string literals, inline assembly, or copied reference sequences. Final drift check: **`OK`**.

## Unresolved mismatches

33 code members compile and link and implement reconstructed logic but differ from target bytes outside relocation sites:

| entry | size | name | object unmasked bytes | object reloc sites | linked bytes | first object diff |
|---|---|---|---|---|---|---|
| 00521c30 | 72 | `?GPDeterminer@@YAFHH@Z` | 36/68 | 1 | 37/72 | 2 |
| 00521dd0 | 209 | `?Compare@TSortedByRelationshipList@@UAEFPAD0@Z` | 11/197 | 3 | 11/209 | 0 |
| 00521fb0 | 73 | `??1TDiplomacyMgr@@UAE@XZ` | 5/49 | 6 | 11/73 | 0 |
| 00522020 | 220 | `?IDiplomacyMgr@TDiplomacyMgr@@QAEXXZ` | 15/212 | 2 | 5/220 | 0 |
| 00522140 | 1055 | `?InitializeTables@TDiplomacyMgr@@QAEXXZ` | 80/967 | 22 | 80/1055 | 8 |
| 00522670 | 178 | `?UpdateTables@TDiplomacyMgr@@QAEXF@Z` | 155/170 | 2 | 157/178 | 7 |
| 00522760 | 206 | `?RemoveEmbassiesOf@TDiplomacyMgr@@QAEXF@Z` | 65/198 | 2 | 62/206 | 54 |
| 005228b0 | 428 | `?ReadFrom@TDiplomacyMgr@@UAEXPAVTStream@@@Z` | 22/412 | 4 | 23/428 | 0 |
| 00522ad0 | 363 | `?WriteTo@TDiplomacyMgr@@UAEXPAVTStream@@@Z` | 18/359 | 1 | 19/363 | 9 |
| 00522cf0 | 359 | `?AreGPSWithCommonEnemy@TDiplomacyMgr@@QAEDFFPAH@Z` | 34/299 | 15 | 34/359 | 2 |
| 00522ec0 | 96 | `?IsAttackAllowed@TDiplomacyMgr@@QAEDFF@Z` | 49/88 | 2 | 51/96 | 19 |
| 00522f40 | 138 | `?IsAttackAllowed@TDiplomacyMgr@@QAEDFFJ@Z` | 75/118 | 5 | 79/138 | 25 |
| 005231e0 | 138 | `?AreInEstablishedWar@TDiplomacyMgr@@QAEDFF@Z` | 53/126 | 3 | 53/138 | 21 |
| 00523430 | 140 | `?IsInEstablishedWarWithAnybody@TDiplomacyMgr@@QAEDF@Z` | 63/128 | 3 | 65/140 | 21 |
| 005234f0 | 137 | `?IsInEstablishedWarWithOWNation@TDiplomacyMgr@@QAEDF@Z` | 60/125 | 3 | 62/137 | 19 |
| 005235b0 | 139 | `?IsInEstablishedWarWithGP@TDiplomacyMgr@@QAEDF@Z` | 61/127 | 3 | 63/139 | 21 |
| 005236d0 | 1663 | `?IsActionAllowed@TDiplomacyMgr@@QAEDFFW4eDipAction@@@Z` | 95/1643 | 5 | 32/1663 | 0 |
| 00524030 | 509 | `?SetRelationship@TDiplomacyMgr@@QAEXFFF@Z` | 35/485 | 6 | 37/509 | 2 |
| 00524330 | 103 | `?TerminateAlliance@TDiplomacyMgr@@QAEXFFDD@Z` | 66/83 | 5 | 71/103 | 5 |
| 005243c0 | 544 | `?InflictWarPenalty@TDiplomacyMgr@@QAEXFFD@Z` | 19/524 | 5 | 17/544 | 2 |
| 00524670 | 134 | `?InflictNewWorldAttackPenalty@TDiplomacyMgr@@QAEXFF@Z` | 1/118 | 4 | 1/134 | 0 |
| 00524730 | 316 | `?GetAttackApproval@TDiplomacyMgr@@QAEDF@Z` | 19/252 | 16 | 30/316 | 3 |
| 005248c0 | 991 | `?StartDiplomacyPhase@TDiplomacyMgr@@QAEXXZ` | 39/823 | 42 | 48/991 | 3 |
| 00524dd0 | 1228 | `?FinishDiplomacyPhase@TDiplomacyMgr@@QAEXXZ` | 54/1208 | 5 | 26/1228 | 0 |
| 00525470 | 910 | `?IssueDeclarationsOfWar@TDiplomacyMgr@@QAEXXZ` | 57/758 | 38 | 70/910 | 3 |
| 00525940 | 454 | `?CalculateRatings@TDiplomacyMgr@@QAEXXZ` | 20/426 | 7 | 20/454 | 2 |
| 00525d20 | 682 | `?SetTreatyStatus@TDiplomacyMgr@@QAEXFFFD@Z` | 177/601 | 21 | 184/682 | 1 |
| 00526300 | 239 | `?BuildRelationshipList@TDiplomacyMgr@@QAEXFFPAVTSortedByRelationshipList@@@Z` | 84/231 | 2 | 85/239 | 51 |
| 005265b0 | 344 | `?GetFavorite@TDiplomacyMgr@@QAEJJDF@Z` | 30/296 | 12 | 42/344 | 3 |
| 005267a0 | 184 | `?GetTradeOrder@TDiplomacyMgr@@QAEJJJ@Z` | 33/164 | 5 | 32/184 | 2 |
| 00526890 | 461 | `?GetFavoriteTradePartner@TDiplomacyMgr@@QAEJJ@Z` | 84/433 | 7 | 87/461 | 2 |
| 00526b50 | 560 | `?FreeColoniesOf@TDiplomacyMgr@@QAEXJ@Z` | 19/504 | 14 | 20/560 | 2 |
| 00526ed0 | 125 | `?BuildEmbassy@TDiplomacyMgr@@QAEDFHH@Z` | 113/117 | 2 | 115/125 | 91 |

Data rows: all 9 equal outside masks (strings raw exact; class records exact outside relocations; vtables fully relocation-masked). No commits or public file edits were made; all changed files are under `.local/`.

**Correction (main session, 2027-01-01, external review F1):** Round 10's claim "built
length is now exactly 461 = target" is FALSE. Measured from build-a/UDiplomacyMgr.obj:
built content **452** bytes (ends `add esp,0x14; ret 4`) against the target's **460**
(`add esp,0x18; ret 4`) — **8 bytes short**, consistent with the r8 note (target frame
0x18 vs ours 0x14). The claim came from `linked.report.built_length_available`, which
was vacuous by construction (tools/check_function.py sliced exactly the target's
length; fixed 2027-01-01). The byte win (87 → 232/433... i.e. 87→232 equal) and the
lever stand; only the length claim is withdrawn. Judge length on `built_stripped` vs
`target_stripped` from now on.

**Correction (main session, 2027-01-01, second coff.py fix):** Round 12's evidence was
regenerated with a clipped-window bug in the F8 object path: the extent computation took
ANY following symbol in the section, so VC5's internal `$L`/`$T` labels (type 0, storage
6) clipped many members' compared windows (module compared 14,799 → 11,444; exact
displayed 67/102). Fixed in tools/coff.py (extent ends at the next FUNCTION symbol,
type 0x20); 142 tests OK. Evidence regenerated against the unchanged canonical builds:
**70/102 exact, equal_unmasked 4,466, A==B per member** — the true state, identical to
round 11. The old (clipped) set is kept at /tmp/opencode/postf8-verify/udip/old/.

## Round 17 (75 → 77 exact outside relocations; +723 equal unmasked object bytes; ?WriteTo AND ?ReadFrom CLOSED, both length-exact by the §5 built_stripped rule; two new corpus levers banked: the flat-walk/down-counter serialization loop and the auto_inline pragma package)

REPEAT round 17, owner-approved scope: a LARGE full-decode round on Round 16's named target `?WriteTo@TDiplomacyMgr@@UAEXPAVTStream@@@Z` (target 0x522ad0–0x522c3b, 363 B window), with the call-audit-first discipline; since it closed, the one-more rule took the natural sequel `?ReadFrom@TDiplomacyMgr@@UAEXPAVTStream@@@Z` (0x5228b0–0x522a5c, 428 B window). BOTH closed. No recorded wall was touched; byteswap and ReadArray (both exact members) held.

**1. ?WriteTo@TDiplomacyMgr@@UAEXPAVTStream@@@Z 18/359 → 359/359 (object) — EXACT outside relocations; object relocations 1 (unchanged); linked equal 19 → 360, differing 344 → 3 (the TObject::WriteTo call displacement — relocation-value bytes, fd 9 → 12); BUILT LENGTH EXACT: built_stripped 362 = target_stripped 362 (§5 form; was 363).**

- Call audit FIRST (the uminister r12 lesson): the entry `push esi; call <ILT 0x4052cc → 0x499860>` is the scoped non-virtual `TObject::WriteTo(stream)` — the target's base implementation is an empty `ret 4`, matched by our host.cpp stub; the per-element write is the virtual `TStream::Write(void*, long)` at vtable slot 30 (`call [reg+0x78]`), and our TStream declaration reaches slot 30 exactly (CObject 0–4; ~TObject/Serialize are OVERRIDES of CObject slots, not new slots; TObject's own virtuals 5–9; TStream v10..v14 10–14, Read 15 = +0x3c, …, Write 30 = +0x78) — **CLEARED** (both call forms verified against the target's bytes; call_targets.py: 0 findings).
- Target mapped fully on paper BEFORE any build: thiscall `ret 4`; prologue `push ebx/ebp/esi; mov esi,[esp+0x10]` (stream); `push edi; mov ebp,ecx` (this→EBP); the SAME initial `push esi; call TObject::WriteTo` with no `add esp` (thiscall callee-cleaned); then SIX serialization loops + one raw write, in this order: table0_ (+0x1e0, 0x1e4 = 484 shorts), table1_ (+0x5a8, 484), table2_ (+0x970, 484), **field1d6_ (+0x1d6) RAW** (no swap: `lea eax,[ebp+0x1d6]; push 2; push eax; call [edx+0x78]`), table3_ (+0xd38, 484), field1160_ (+0x1160, 0x10), field1180_ (+0x1180, 0x10); epilogue pops + `ret 4`. No EH frame, no branches beyond the backedges, no early exits, no version checks. Each loop: walk pointer in EDI (`lea edi,[ebp+OFF]`), down-counter in EBX (`mov ebx,COUNT … add edi,2; dec ebx; jne`), per-element big-endian swap through a 4-byte stack temp (the dead stream-arg home: [esp+0x14]/[esp+0x18] — dead-arg-home reuse, compiler-level), `push 2; push &temp; mov ecx,esi; call [eax|edx+0x78]`. The six bodies are THREE schedule variants of one dataflow: shape A (loop 1: vtable→EDX hoisted pre-swap, cl-form swap, `lea eax` temp pointer, pushes last), shape B (loops 2/4/6: `push 2` before the temp store, vtable→EAX late, pointer via ECX, second swap byte stored post-push at [esp+0x1c]), shape C (loops 3/5: vtable→EDX mid, pointer via EAX/lea, cl-form swap).
- Our old spelling's defects: `table0_[i/22][i%22]` 2D indexing emitted a per-iteration idiv + 0x2e8ba2e9 magic-multiply chain (~25 bytes × 6 loops) and the allocation cascaded (this→EDI, up-counters `inc/cmp/jl`, loops 5/6 stealing EBX/EBP for pointer/counter roles).
- **Accepted lever (probe p1, ONE step): flat walking pointers + down-counters** — `short *p = table0_[0]; for (long n = 0x1e4; n != 0; n--) { short v = *p; char *b = (char *)&v; char t = b[0]; b[0] = b[1]; b[1] = t; stream->Write(&v, 2); p++; }` (fields likewise). The ENTIRE function snapped to the target in that probe: this→EBP, walk→EDI, counter→EBX, and — without any per-site spelling — all six bodies reproduced the target's three schedule variants in the right positions (loops 1/2/3/4/5/6 = shapes A/B/C/B/C/B), the div/mod chains vanished, the temp homes landed on the dead arg slot, loops 5/6 took EDI/EBX like the target, and the built length fell to exact.
- Semantic audit: (a) the flat walk `*p` over [0, 484) visits the same addresses in the same row-major order as `[i/22][i%22]` — **CLEARED**; (b) `long n` counters, trip counts 484/484/484/16/16 and the `!= 0` polarity — **CLEARED**; (c) the swap statements are unchanged (same temp, same values, same 2-byte Write buffers); the temp's garbage upper 2 bytes are never read on either side — **CLEARED**; (d) write order IS semantics here: table0, table1, table2, field1d6 RAW, table3, field1160, field1180 — unchanged and target-verified — **CLEARED**; (e) the call stream: one TObject::WriteTo, then 2,085 virtual Writes with identical buffers/contents/order — **CLEARED**. Nothing shipped on a guess.

**2. ?ReadFrom@TDiplomacyMgr@@UAEXPAVTStream@@@Z 22/412 → 404/404 (object) — EXACT outside relocations; object relocations 4 → 6; linked equal 23 → 410, differing 405 → 18 (relocation-value bytes, fd 0 → 12); BUILT LENGTH EXACT: built_stripped 427 = target_stripped 427 (§5 form; was 428).**

- Target mapped fully on paper: same prologue with this→EBP/stream→ESI plus **EBX**; `TObject::ReadFrom(stream)` first; `TStream::Read` virtual at slot 15 (+0x3c), called with the buffer address materialized in EDI; seven inline big-endian swap loops (in-place `mov cl,[eax]; mov dl,[eax+1]; mov [eax],dl; mov [eax+1],cl` walking EAX, counter reusing EDI from the Read arg) after the Reads of table0_ (0x3c8), table1_ (0x3c8), table2_ (0x3c8, guarded `cmp ds:0x747c94,0x2e; jle` = gFileVersion > 0x2e), field4_ (0x130, 0x98 iterations) + field134_ RAW 0x98 (guarded by the SECOND version check), field1d6_ RAW 2, table3_ (0x3c8), field1cc_ (4, 2 iterations) + field1d0_ (6, 3 iterations) under the THIRD check; the swap of field1160_ (+0x1160, 0x20 raw Read) calls the **byteswap HELPER out-of-line per element** (`mov ebx,0x10; push edi; call ILT 0x4053fd → 0x5253e0; add esp,4; add edi,2; dec ebx; jne`); field1180_ (+0x1180) is read+swapped by the **ReadArray HELPER out-of-line** (`add ebp,0x1180` — EBP repurposed from this; `push 0x10; push ebp; push esi; call ILT 0x408305 → 0x527090; add esp,0xc`); the **0x4f version constant is materialized ONCE into EBX** (`mov eax,ds:0x747c94; mov ebx,0x4f; cmp eax,ebx; jge` for check 2, `cmp ds:0x747c94,ebx; jge` for check 3) — hence the prologue `push ebx` and the epilogue `pop ebx`. Both helper bodies are members of this module and are already exact (byteswap 15/15 at 0x5253e0; ReadArray 49/49 at 0x527090 — ReadArray itself contains an INLINED byteswap loop, proving the original compiler inlined per-site by budget, not uniformly).
- Call audit: TObject::ReadFrom (host.cpp stub, empty), TStream::Read slot 15 (+0x3c both sides), byteswap `?byteswap@@YAXAAG@Z` (exact member), ReadArray `?ReadArray@@YAXPAVTStream@@PAFH@Z` (exact member) — all target-verified; **CLEARED**; call_targets.py: 0 findings (3 target calls = 3 candidate calls).
- Our old spelling already matched the target through the seven inline loops and every Read call byte-for-byte EXCEPT one prologue byte: no `push ebx` (stream arg at [esp+0xc] vs [esp+0x10]) — which alone shifted the whole linear byte comparison (22/412).
- Probe matrix (canonical flags `/O2 /Ob2`, throwaway tags, object metric):

| # | lever | ReadFrom object | verdict |
|---|---|---:|---|
| p2 | named `long limit = 0x4f;` local for both `< 0x4f` checks | byte-inert | VC5 copy-prop folded it back to two immediates; kept in tree — it fired in q2 |
| q1 | field1160 loop re-spelled as walking pointer + `byteswap(*p)` | byte-inert (swap still inlined) | the inliner inlines byteswap at every site regardless of loop shape |
| q2 | q1 + `#pragma auto_inline(off)` around the byteswap AND ReadArray definitions (tight regions) + ReadArray's loop re-spelled as the explicit inline swap statements | **404/404 EXACT** | ACCEPT — the real calls appeared (`push edi; call byteswap`; `add ebp,0x1180; … call ReadArray`), the counter took EBX, and the 0x4f constant then materialized into EBX from the p2 local (prologue push ebx, `mov eax,[gFileVersion]; mov ebx,0x4f; cmp eax,ebx` / `cmp [gFileVersion],ebx`, pop ebx) — the whole package landed at once |

- **Accepted levers (new corpus rules):** (1) **the auto_inline pragma package** — VC5 auto-inlines small helpers at /Ob2 wherever the target's compile kept out-of-line calls; `#pragma auto_inline(off)` around the DEFINITION (corpus precedent: directplay, mcappui, ucity) keeps call sites calling, and the pragma does not change the helper's own COMDAT bytes. (2) **the EBX constant-hoist dependency**: a named shared constant local is inert (copy-prop) until a callee-saved register becomes live for other reasons (here: the out-of-line helper loop's counter); once EBX is live, the shared constant takes the register home and the prologue/epilogue follow. (3) The pragmatic detail that ReadArray's previously-exact body (produced from an inlined byteswap call) stayed byte-identical when the call was replaced by the explicit swap statements — the inline expansion and the hand spelling are the same bytes (verified: ReadArray row unchanged at 49/49).
- Semantic audit: (a) `limit` is 0x4f at both reads (never written between) — value-identical to the immediates — **CLEARED**; (b) the field1160 loop `unsigned short *p = (unsigned short *)field1160_; for (long n = 0x10; n != 0; n--) { byteswap(*p); p++; }` calls the same helper on the same 16 addresses in the same order as the old indexed form — **CLEARED**; (c) `#pragma auto_inline` is an inlining-control directive only (VC5-documented); the audited bodies of byteswap/ReadArray are byte-identical (ReadArray re-spelled with the explicit statements and verified unchanged in the all-111-row comparison) — **CLEARED**; (d) version-check polarity and all Read counts/order unchanged (`> 0x2e`, `< limit` ×2; 0x3c8/0x3c8/(0x3c8)/0x130+0x98/2/0x3c8/4+6/0x20/ReadArray 0x10) — **CLEARED**; (e) the call stream now matches the target exactly (TObject::ReadFrom, Reads, per-element byteswap, one ReadArray) — **CLEARED**. Input audit after the pragmas: 0 byte arrays / hex / number arrays / asm / placeholder markers.
- Note (±convention, F8 history): ReadFrom's object-path compared window moved 412 → 404 (first internal label shifted with the new shape); the linked full-window comparison covers the true 428-byte extent (built_stripped 427 = target_stripped 427). WriteTo's object window unchanged (359).

Probe build tags: `udip-r17-p1` (WriteTo transcription), `udip-r17-p2`, `udip-r17-q1`, `udip-r17-q2` (ReadFrom levers), canonical `udip-r17c1`/`udip-r17c2`. Only ONE member beyond the round's two ever moved in any probe (none — the all-111-row comparisons showed exactly WriteTo in p1 and ReadFrom in q2; WriteTo held 359/359 through every q probe).

Three numbers, before → after (canonical evidence, build-a, current tool convention):

| member | object equal/compared | object exact | object relocs | linked equal | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|---:|
| WriteTo | 18/359 → **359/359** | False → **TRUE** | 1 | 19 → **360** | 344 → **3** | 363 → **362**/**362** — exact |
| ReadFrom | 22/412 → **404/404** | False → **TRUE** | 4 → **6** | 23 → **410** | 405 → **18** | 428 → **427**/**427** — exact |
| all other 100 code members | unchanged (rows diffed after every probe: only the round's two members ever moved; byteswap 15/15 and ReadArray 49/49 held) | — | — | — | — | — |

Object totals: 5,777/14,791 → **6,500/14,783** (+723 equal, −8 compared = ReadFrom's ±convention window shift); relocation bytes 1,681 → 1,689 (+8 = ReadFrom's two new relocation sites); exact_outside **77/102** (+2). raw_exact 13 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 + 3 raw, 102/102, 196 bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout (unchanged). All 111 rows accounted for; A==B per-member object and linked checks identical (0 mismatches over 111 rows).

Canonicalization: `udip-r17c1` and `udip-r17c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `4df733cafd91ee3451acdc319cd16fc3ca813c8a54c68afd6ea722f7fcd1eb2f`, `decls.h` `c7bf4bd0a108a71b19adfb7db5be51b7245ef7baaf4abd0c98ef95dec49cf6f1`, `host.cpp` `5c1d99d4ed2eb03bdc28ee7101a639ce27146c249d98b56658e675c17a95e0c0`). The objects are 58,991 bytes each and differ in exactly one raw byte (COFF TimeDateStamp at offset 4). Evidence, public summaries and reports (111 per side) regenerated with the CURRENT tool (`--pad 16`); A==B per-member object and linked checks identical (0 mismatches).

- Object A: 58,991 bytes, SHA-256 `1988ed55ac9e2b37f42af7df185d3e091f9ba73847d6fd7725cc72c314c3043e`.
- Object B: 58,991 bytes, SHA-256 `5ecd72cd46773bf52cb269a7fb5e3f689cf0576659985fbcbe7f651b0ec0e036`.
- Linked A (host.exe): `cb7913002d362ed1d612e5898b4d1f94d8509ea1c18b2fe2c28a7d2a32eaeae1`.
- Linked B (host.exe): `9d5df5aa753a54fbc0ab976a0ac699326fef691a17596dda9d13a7fb50df552d`.
- Maps: A `becc29f7ef6162a3cb30c8c50db4f50e34442d48f5b8cad08fddf997329463a0`, B `633be193088424ed644eb1d9cf86f79c97ad3258d1475a5131f69a66524498b8`.

Input audit (regenerated): 3 source files, 2,205 lines, 0 byte arrays / hex literals / number arrays / inline asm / placeholder markers / copied reference sequences; 2 string literals, both in the reference (`#pragma auto_inline` regions are inlining-control directives, not data — corpus precedent directplay/mcappui/ucity).

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-16 canonical `a0477aac…` verified; snapshots `/tmp/opencode/udip/snap-0-r17` through `snap-5-r17-accepted`), end **OK / OK** against the NEW canonical (`udip-r17-drift-start/end1/end2`). Mid-round builds all ran from progressively snapshotted source; the accepted deltas were measured live at each probe.

Status: **TWO members closed (?WriteTo, ?ReadFrom — both exact outside relocations AND length-exact by the §5 rule; the serialization pair).** 25 code members remain non-exact outside relocations (2 of them EnemyOwnsLand/NonEnemyOwnsLand extent-clipped). Round-18 leads: **none cheap in this module.** Everything else non-exact is behind a recorded wall (Compare, INWAP, GetTradeOrder, AreInEstablishedWar, the IsIn* trio, IsAttackAllowed FF/FFJ, BRL, GPDeterminer, TerminateAlliance, UpdateTables, BuildEmbassy, GFTP, InflictWarPenalty) or a large-body transcription (CalculateRatings 433, SetRelationship 472, SetTreatyStatus 498, FreeColoniesOf 540, IssueDeclarationsOfWar 840, StartDiplomacyPhase 944, InitializeTables 975, FinishDiplomacyPhase 1202, IsActionAllowed 1630 differing bytes). **Corpus lead for the main session: the auto_inline pragma lever generalizes** — any module where our VC5 inlines a helper the target calls out-of-line (the round-8 declaration/definition split treated one symptom of exactly this) is now reachable without moving definitions between TUs; a corpus scan of exact-helper/inlinee mismatches is recommended before spending on the remaining large transcriptions, where the flat-walk lever (p1) also applies to any array-serialization loop currently spelled with div/mod indexing.

## Round 18 (77/102 held; +222 equal unmasked object bytes; ?IsActionAllowed transcribed IN FULL from stub-level — 95/1643 → 318/1579 object, 33/1631 → 322/1342 linked, built 1664 → 1688 vs target 1662; one new coupled wall recorded; survey table for the 25 non-exact members)

REPEAT round 18, owner-approved scope: survey-then-decode the largest un-walled transcription. Survey from the CURRENT canonical evidence (77/102, regen r17): the 25 non-exact code members ordered by linked differing bytes, with the wall ledger:

| member | obj eq/cmp | lnk diff | built/target | status |
|---|---:|---:|---|---|
| IsActionAllowed(FF,eDipAction) | 95/1643 | 1631 | 1664/1662 | **PICK — largest unwalled** |
| FinishDiplomacyPhase | 54/1208 | 1206 | 1159/1228 (−69) | unwalled transcription |
| InitializeTables | 80/967 | 976 | 903/1055 (**−152, clearest deficit**) | unwalled transcription — next lead |
| StartDiplomacyPhase | 39/823 | 945 | 935/991 (−56) | unwalled transcription |
| IssueDeclarationsOfWar | 57/758 | 840 | 903/910 | unwalled transcription |
| SetTreatyStatus(FFFD) | 177/601 | 502 | 688/687 | unwalled transcription |
| SetRelationship(FFF) | 35/485 | 472 | 507/508 | unwalled transcription |
| FreeColoniesOf | 19/504 | 540 | 488/559 (−71) | unwalled transcription |
| CalculateRatings | 20/426 | 444 | 424/454 (−30) | unwalled transcription |
| GFTP | 232/433 | 224 | 452/460 | WALL r8/10 (homes/tail) |
| Compare | 46/201 | 177 | 207/208 | WALL r14 (prologue home pair) |
| InflictNewWorldAttackPenalty | 15/122 | 120 | 134/133 | WALL r12 (index-CSE spill) |
| AreInEstablishedWar | 53/126 | 91 | 126/137 | WALL r3 (war-select sete matrix) |
| GetTradeOrder | 94/164 | 87 | 183/183 | WALL r11 (prologue package) |
| IsInEstWarWith{Anybody,OWNation} | 63/128, 60/125 | 75, 75 | 131/139, 128/136 | WALL r13 (setne materialization, coupled trio) |
| IsAttackAllowed(FFJ) | 75/118 | 59 | 137/137 | WALL r7 |
| BuildRelationshipList | 184/231 | 53 | 238/238 | WALL r9 (proven mirror) |
| IsInEstablishedWarWithGP | 94/127 | 42 | 132/138 | WALL r13 (trio) |
| GPDeterminer | 36/68 | 35 | 70/72 | WALL r7/10 (b-operand early-cache) |
| TerminateAlliance | 66/83 | 32 | 102/102 | WALL r7 (measured, length-exact) |
| UpdateTables | 155/170 | 21 | 177/177 | WALL r7 (measured, length-exact) |
| BuildEmbassy | 113/117 | 10 | 124/124 | WALL r7 (measured, length-exact) |
| IsAttackAllowed(FF) | 49/88 | 45 | 96/95 | WALL r7 |
| InflictWarPenalty | 38/516 | 505 | 541/543 | WALL r8 (IWP prelude) |

EnemyOwnsLand/NonEnemyOwnsLand are exact_outside_masks=true under the fixed tool (the r13 clipping note is resolved); they are NOT in the non-exact set. The pick was IsActionAllowed (largest unwalled by both differing bytes and target extent 1663); InitializeTables noted as the clearest missing-body deficit (−152) for the next lane.

**?IsActionAllowed@TDiplomacyMgr@@QAEDFFW4eDipAction@@@Z 95/1643 → 318/1579 (object), linked equal 33 → 322, differing 1631 → 1342 (fd 0 → 1), object relocations 5 → 35 (the 14-entry jump table + the PlayerCur/TechCount/Player ILT calls). BUILT NOT LENGTH-EXACT: built_stripped 1688 vs target_stripped 1662 (+26; was 1664 — the +24 is the case-5 inline split and the spelled-chain forms, wall below). NOT closed.**

- Target mapped fully on paper BEFORE any build (593 dump lines, every instruction accounted). Structure: `push ecx` result slot; args read pre-push (a=arg2 → EAX dword, action → EDX dword); `push ebx/ebp/esi/edi`; b=arg1 → EDI post-push; this → ESI; `cmp ax,di` (a==b) with the `mov BYTE [esp+0x13],0` result-init store scheduled between; deny-14 through the gDiplomacyMgr GLOBAL (`mov eax,ds:0x7606f0; mov WORD [eax+0x11a4],0xe`) with `xor al,al` return; the fieldb28_ bit test (`movsx eax,word ds:0x760710; mov eax,[eax*4+0x7606a0]; mov ebx,1; shl ebx,cl; mov ecx,[eax+0xb28]; and/neg/sbb/neg; test cl`) — NO range guard, NO gp null check, shift by arg2; gCountries[arg2] → EBX; the three-conjunct mid bool (cb!=0 && 100<=st<150) materialized in AL with chain-false joins; the UNCONDITIONAL st re-load (`mov cx,[ebx+0x12e]`); stbig = `cmp cx,0xc8; setge al` materialized bool guard; the idx ternary select re-testing st (not CSE'd: `mov ax,cx; cmp ax,0xc8 … add eax,-200 / cmp ax,0x64 … add eax,-100 / mov ax,[ebx+0x12c]`); idx==b deny 27/26 (b<12 falls to 27, `jge` to 26); action∉{7,8} deny 12; `lea eax,[edx-2]; cmp eax,0xd; ja` tail; **14-entry jump table at 0x523d50** (cases 2..15; 7/8 shared at 0x523aef; 9/10 shared at 0x523b30; 12/13 → the allow tail); six case bodies carrying the INLINED AreAtWar chain (gCountries[arg1] + gCountries[arg2](EBX, CSE'd from the pre-switch) + table1_[arg1*22+arg2]==6 with `sete al; jmp join; xor al,al` — the char-return signature) and deny codes 1/2/29/3/17/1/2/16/15/5/24/6/25/1/30/7/8/29/9/2/22/10/11/2/21/28; case 5 CALLS AreAtWar OUT-OF-LINE (ILT 0x404eb2 → 0x522ca0) with `mov ebx,[esp+0x1c]` reloading arg2 from home; the `||`-chain AL reuse (`jl` skipping `mov al,1`); GetEconomicTurn via `[edx+0x3c]` (slot 15) inside the atwar-true path; table2 compare `setne al` joined; case 15's `gGreatPowers[b]->field130_` (0x130, imm 0x1f4/0x3e8) and `gTechMgr->Player(arg1)->TechCount(13,-1)`; allow tail `pop edi; mov BYTE [esp+0xf],1; mov al,[esp+0xf]` (the result store scheduled after the first pop). Case-body denials RETURN THE SLOT (`mov al,[esp+0x13]`) — the compiler did not fold them across the indirect jump.
- Call audit FIRST: PlayerCur (0x63c190 — NEW no-arg TTechMgr method; its body reads gPowerIndex_760710 and returns `&nations_[gPowerIndex]`, stride ×0x70c = sizeof(TTechNation), nations_ at +0x8ec — consistent with our decls; decl+host stub added), Player(int) (0x63c510 — one stack arg, ret 4 — matches the existing decl), TechCount(long,int) (0x636300 — switch on a-1 ≤ 7, default `[ecx+a*4+0x688]` — matches), AreAtWar (0x522ca0 — this module's own EXACT member; inlined at six case bodies, CALLED at case 5), GetEconomicTurn (vtable slot 15, +0x3c ✓), TObject/TStream none. **call_targets.py: 4 candidate vs 5 target calls, 1 finding = the count** — the five target callees resolve pairwise (PlayerCur↔0x63c190, TechCount×2↔0x636300, Player↔0x63c510) except the case-5 AreAtWar call, which our compile INLINES (wall below) — its body IS present in our stream as the inline. All target callees accounted for; no invented helpers. Verdict: CLEARED with the documented finding.
- **ARG-ROLE DISCOVERY (semantics fix, the stub-era lesson):** the target's compiled roles prove the ORIGINAL parameter naming was `(short b, short a, eDipAction action)` — first ABI arg = "b", second = "a": `cmp ax,di` (a==b), `1 << a`, gCountries[a], the idx select `idx == b`, the 26/27 select on `a >= 12`, `table1_/table2_/table3_[b][a]` (ROW=arg1, COL=arg2 — the old stub had the TRANSPOSE!), `AreAtWar(b, a)`, `gGreatPowers[b]->field130_`, `Player(b)`. Our definition's parameter names were swapped accordingly (ABI unchanged; the old stub's `(1 << a_old)` shifted by arg1, its st checks read gCountries[arg1] where the target reads arg2 — every one FIXED to the target's roles).
- Probe matrix (canonical flags /O2 /Ob2, throwaway tags, object metric):

| # | lever | obj eq | built | verdict |
|---|---|---:|---:|---|
| p1 | full transcription, plain `char result` | 54 | 1586 | base — `return result` FOLDED to `xor al,al`; no `push ecx` slot; register cascade |
| p2 | `char volatile result` | 202 | 1692 | ACCEPT (+148) — the push-ecx slot, the init store, the slot-read returns, the tail store+readback all appear |
| p3 | parameter rename (arg1="b", arg2="a") per the target's roles | 202 | 1692 | INERT as a rename (VC5 canonicalizes operand order by arg position, not source) — kept for faithfulness |
| p4 | six case chains spelled as AreAtWar(b,a) calls (compiler inlines them, sete form) + case 7/8 direct condition | 302 | 1679 | kept then superseded |
| p5 | first cmp `a == b` (arg2-left) + 26/27 flipped to `if (a < 12)`-first | 302 | 1679 | INERT metric-wise (byte-identical to p4) — the 26/27 layout now matches the target's fall-through order; kept |
| p6 | reference-alias `short &stRef = st` in the idx select (break guard/select CSE) | 302 | 1679 | INERT — copy-prop folds local references; REVERTED |
| q1 | named `char war = AreAtWar(b,a)` local in case 5 | 302 | 1679 | INERT — folded back; REVERTED |
| p7 | six chains as spelled `char atwar = …` conjunctions | 313 | 1687 | kept |
| p8 | case 6 conjunction fixed (the p7 script missed it) | **318** | 1688 | **ACCEPT — final shape** |
| p9 | alias `short &st78 = st` in case 7/8 (break the stbig CSE) | 318 | 1688 | INERT; REVERTED |
| p10 | final (p8 minus the p9 alias) | **318** | 1688 | object bytes IDENTICAL to p8 — canonicalized |

- Our compiler inlines AreAtWar at ALL SEVEN sites; the target inlined six and CALLED at case 5. The spelled char conjunctions measured BETTER than our forced inline copies (318 vs 302) — the inline copies reproduce the target's sete form but perturb the surrounding register allocation, while the spelled chains integrate. Both measured; the better kept.
- **Wall recorded (do not re-attempt without a new mechanism): IsActionAllowed case-5 AreAtWar inline split / prologue arg-home cascade.** The target's compile CALLS AreAtWar at case 5 (ILT), which forces b (arg1) to survive that call and therefore into a callee-saved home (EDI, read post-push as a dword) — from which the whole function's allocation cascades: the prologue's pre-push dword reads (a→EAX, action→EDX) with b deferred, action living in volatile EDX to the dispatch, st kept live in CX through the switch (case 7/8 re-derive `cmp cx,0xc8; setge al` instead of reusing the pre-switch bool), the idx select computed in AX (`mov ax,cx` + imm adds, not leas), and the case-5 tail re-reading arg2 from home. Ours inlines at case 5, so b never crosses a call, a 16-bit DX temp suffices, and every downstream home lands mirrored (DX/EDI swap, action in EBP, the stbig bool shared via CL, lea-based select). Eleven spellings measured (p1–p9, q1, p10) — source operand order, parameter naming, named-char locals, and local reference aliases are all inert; VC5 has no per-site inlining control (the ucb r53 W2 proof), and the auto_inline pragma would kill the six target-matching inlines AND regress the exact AreGPSWithCommonEnemy (whose target bytes inline AreAtWar — r16). Same compiler-decision family as the Compare prologue home pair (r14) and GetTradeOrder prologue package (r11).
- Semantic audit: (a) the volatile result — value flow identical (only reads of a provably-0 local at the case denials + the final `result = 1`), memory-forcing only changes WHERE the value lives — **CLEARED**; (b) the arg-role fixes — each is the target-verified role (shift operand, gCountries index, table transpose, idx/26-27 operands) — **FIXED** (the old stub spellings were guesses from behavior, now anchored to bytes); (c) removal of the invented `a >= 0 && a < 6` range guard and gp null check (the target dereferences gGreatPowers[gPowerIndex]->fieldb28_ and gCountries[arg2]->field12e_ unconditionally where our stub guarded) — the disassembly is the ground truth for behavior — **FIXED**; (d) the unconditional `st` re-load after the mid-bool (null-deref-if-gCountries[arg2]==0 — the target's own bytes; the game only calls with live powers) — **CLEARED** (transcribed, not guessed); (e) eDipAction15 enumerator added (the target's jump table has a case 15; compile-time only, no other switch in the TU uses the enum) — **CLEARED**; (f) PlayerCur decl+stub (out-of-line by construction — host.cpp is another TU; its stub body mirrors the callee's bytes but is never compared) — **CLEARED**; (g) the 26/27 flip — same value function, target fall-through order — **CLEARED**; (h) case 5's combined `(AreAtWar(b,a) || b >= 12 || a >= 12) && table2_[b][a] != gSimMgr->GetEconomicTurn()` — decode-verified value function incl. the AL-reuse `||` lowering and the turn call inside the atwar-true path — **CLEARED**. Nothing shipped on a guess.
- Collateral (same-source build udip-r18-chk, all-111-row comparison against the round-17 canonical): exactly TWO rows moved — IsActionAllowed (above) and CalculateRatings 20/426 → 19/426 (linked 20/444 → 19/445) — the same benign one-byte displacement shift this member has shown after every TU-level change since round 8. All other 100 code rows byte-identical on both object and linked sides; data 6/9 + 3 raw, 102/102, 196 bytes (unchanged); gaps 11/11 exact (208 B), 2 layout (unchanged); linked 13/102 exact, 501 B, 576 padded (unchanged).

Three numbers, before → after (canonical evidence, build-a, current tool convention):

| member | object equal/compared | object exact | object relocs | linked equal | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|---:|
| IsActionAllowed(FF,eDipAction) | 95/1643 → **318/1579** (+223 equal; the −64 compared window shift is ±convention — the F8-history object extent moved with the new shape; the linked full-window covers the true extent) | False (held) | 5 → **35** | 33 → **322** | 1631 → **1342** | 1664 → **1688**/**1662** (+26; not length-exact — the wall's cost) |
| CalculateRatings (benign collateral) | 20/426 → **19/426** | False | 7 | 20 → 19 | 444 → 445 | 424 = 424/454 |
| all other 100 code members | unchanged (all-111-row comparison, both sides) | — | — | — | — | — |

Object totals: 6,500/14,783 → **6,722/14,719** (+222 equal, −64 compared); relocation bytes 1,689 → 1,753 (+64 = IsActionAllowed's 30 new sites); exact_outside **77/102 held** (no closures, no regressions). raw_exact 13 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 + 3 raw, 102/102, 196 bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout (unchanged). All 111 rows accounted for; A==B per-member identical (0 mismatches over 111 rows).

Canonicalization: `udip-r18c1` and `udip-r18c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/` (linked images + maps alongside). Source hashes verified before AND after the final builds (`UDiplomacyMgr.cpp` SHA-256 `3b7fa10c070414e145f1fdf11c1fab8b2aa24adcae370b05e0c0e8c5af20ec09`, `decls.h` `ba9a483126c11db553bc700f714ba3409358dc883245336a784638165b3087ad`, `host.cpp` `8d55b55236e37e2bb74dcd8a0cd88ed9c93d682e39c31fcb234e0e244c42402e`). The objects are 61,147 bytes each and differ in exactly one raw byte (COFF TimeDateStamp). Evidence, public summaries and reports (111 per side) regenerated with the CURRENT tool (`--pad 16`); A==B per-member object and linked checks identical (0 mismatches).

- Object A: 61,147 bytes, SHA-256 `05dd85ae6e6b205d201d067095542f1b294d96febb39d2d81bbda1e1078b11ad`.
- Object B: 61,147 bytes, SHA-256 `47aa888055d26d5cead19d6d381aef7cfb28119ef82b5607d9a9263f406cfd24`.
- Linked A (host.exe): `80f01b7c11a1c4fc16d29c6ba5db30c75aea232e13a78ec6f0d1e54ac6716e00`.
- Linked B (host.exe): `6b58313fefd355f344c63c88bad8aad4fb67b733d6459ff60c28b270a3362314`.
- Maps: A `d8a9d416c76b3129ec5b25d3e1a9d39230c55c65151c28ee6488550c3d312a98`, B `bac8d3725aee069f398eb857a80bc1b3c032b93e3f25365804add7c99ba041ba`.

Input audit (regenerated): 3 source files, 2,346 lines, 0 byte arrays / hex literals / number arrays / inline asm / placeholder markers / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-17 canonical verified; snapshots `/tmp/opencode/udip/snap-0-r18` through `snap-3-r18-accepted`), end **OK / OK** against the NEW canonical (`udip-r18-drift-start/end1/end2`); the final source hash re-verified after both drift builds.

Corpus rules banked this round (module record; the main session may reuse them):
1. **The volatile-result slot lever**: when the target's switch-body denials return the result through a MEMORY slot (`mov al,[esp+X]`) and the tail stores it back (`mov BYTE [esp+X],1; mov al,[esp+X]`), a plain `char result` gets constant-folded by VC5 (no slot, no push ecx, whole-frame cascade); `char volatile result` reproduces the slot, the scheduled init store, and the read-backs exactly. The general form of the r16 hoisted-result family for any member whose result the target keeps in memory.
2. **Reconstruction parameter names must be assigned from the target's USE roles**, not guesswork: the cmp operand that appears in a register vs a home, the shift operand, the array row/column each prove which ABI position the original name referred to. The old stub had a/b swapped AND the tables transposed — both caught by the decode.
3. **Inlined-char-return sete vs spelled chains is context-dependent and must be MEASURED BOTH WAYS**: our AreAtWar inline copies reproduce the target's sete form byte-shape but score LOWER than the spelled `char` conjunctions (the inline perturbs the surrounding allocation). The target achieved 6 inlines + 1 call from one source; ours cannot split (no per-site control) — pick the better-measuring spelling and record the wall.

Status: **partial — no closure; IsActionAllowed transcribed from stub-level (+223 object, +222 with the collateral window effects; built +26 over target; 289 linked differing bytes removed).** 25 code members remain non-exact outside relocations. Round-19 leads: **InitializeTables (−152 deficit, unwalled)** is the clearest missing-body target — its decode notes: nested 22×22 loops over gCountries/gGreatPowers walks with IsLive calls, a virtual `[edx+0xa8]` call, TWO stack-materialized `int bonus[5]` arrays consumed by `movsx`-indexed selects, table3_/field1160_/field1180_ zeroing loops, the `field82_`-gated gNewsMgr->Event(0x12,…) chain and the `field82_ >= 3` +5 loops — a full decode round. The IsActionAllowed residual is the recorded wall above; no further spelling spend is warranted there.

## Round 19 (77/102 held; object 6,722 → 6,692 equal unmasked bytes; ?InitializeTables transcribed IN FULL from stub-level — the MISSING block-2 region (rows/cols 6..21, the v42 initialization) decoded and added; built 903 → 1,055 = target 1,055, LENGTH-EXACT by the §5 built_stripped rule; one new coupled wall recorded: the this-homing / partial-flattening fixed point)

REPEAT round 19, owner-approved scope: Round 18's named lead `?InitializeTables@TDiplomacyMgr@@QAEXXZ` (target 0x522140–0x52255f, 1,055 B window; the −152 clearest deficit). Not closed — transcribed from stub-level with the block-2 decode; the byte windows moved as reported below. No recorded wall was touched.

**ACCEPT rationale (§5 semantics-over-proxy):** the round-start spelling was SEMANTICALLY INCOMPLETE — it lacked the target's entire second block (the rows/cols 6..21 initialization with its `gCountries[row]->v42(col)` virtual calls, four IsLive calls and the 90/150/110 stores, target 0x522310–0x5223bd = 174 bytes). The accepted spelling is semantically complete and length-exact; the byte-window cost is reported honestly (object equal 80 → 49 on this member, −30 module total, −27/+27 linked equal/differing). The r18 canonical was semantically wrong, not merely differently-lowered.

**1. ?InitializeTables@TDiplomacyMgr@@QAEXXZ 80/967 → 49/967 (object), linked equal 80 → 53, differing 975 → 1,002 (fd 8 → 4), object relocations 22 → 23. BUILT LENGTH NOW EXACT: built_stripped 1,055 = target_stripped 1,055 (was 903 — the −152 deficit closed). NOT exact outside relocations — the wall below.**

- Target mapped fully on paper BEFORE any build (297 dump lines, every instruction accounted; the round-41 footgun honored). Structure: frame `sub esp,0x3c` + `push ebx/ebp/esi/edi`, **this homed in EBX at entry** (`mov ebx,ecx`) and spilled to [esp+0x1c]; the &table0_[0] base computed once into [esp+0x20] (read later by the diagonal); the gGreatPowers[i]/[j] walks materialized as TWO slots (0x7606a0 twice), +4 per row/column; block 1 (22×22, `short i/j` — 16-bit compares `cmp bp,6 / cmp di,0xc / cmp di,0x16 / cmp bp,0x16`, 16-bit-register IsLive pushes): t3_[i][j]=0 via the WALK ([esi+0xb58]); `!gSimMgr->IsLive(i) || !gSimMgr->IsLive(j)` → t0_=90/t1_=4 via the walk ([esi]/[esi+0x3c8]); else setl chains small=(i<6)+(j<6) in ECX (i-term first), all=(i<12)+(j<12) in EBX, `mov esi,ecx` (small COPIED to ESI — clobbering the walk, which lives in the [esp+0x10] spill from here to the tail), `mov eax,0x5a` (val), `sub ebx,esi` (mid), act chains c1(i)→EDX / c2(j)→ECX (`add ecx,edx`), selects: small==2 → `int bonus[5]` at [esp+0x24..0x34] with the gSimMgr load HOISTED above the act compare and ONE shared `movsx edx,word [edx+0x80]` between the init stores; act==0 → bonus[t], act==1 → bonus[4−t] (end-pointer minus 4·t), act==2 → skip; small==1 && `cmp ebx,esi` (mid vs small, NOT folded to 1) && a THIRD dead compare `cmp esi,esi; jne` (always-true — a CSE'd duplicate small; 4 bytes) → second bonus[5] at [esp+0x38..0x48] with ONE shared `movsx eax,word [eax+0x84]`, act==0 → bonus2[t], ELSE → bonus2[4−t] (TWO-WAY — the old stub's `else if (act == 1)` was WRONG here: at act==2 the target computes 90+bonus2[4−t]); all select arms set EAX only and jump to the COMMON tail (`add eax,0x5a` shared; walk reloaded [esp+0x10]→ECX, this reloaded [esp+0x1c]→EBX); stores t0_/t1_ via the reloaded walk; fail path stores t0_/t1_ via ESI (kept separate — NOT CSE'd — because the main path needs the reload).
- Block 2 (NEW, the −152 body): `short row/col` 6..21 nested (col reset per row — re-entry lands on the col init); `!IsLive(row) || !IsLive(col)` → t0_=0x5a; else `char v = gCountries[row]->v42(col)` (vtable slot 42 = +0xa8, `test al,al` char return, arg col pushed pre-vtable-load) → t0_=0x96 : 0x6e (TWO branch store sites, NOT arithmeticized); `lea eax,[edi+esi]` (22·row walk EDI seeded 0x84, +0x16/row; col copy ESI) computed right after each `test al,al`; t1_=4 scaled `[ebx+eax*2+0x5a8]` scheduled after the `cmp bp,0x16` bound; row in the [esp+0x10] SLOT (all four callee-saved taken: EBX=this, EDI=22·row, EBP=col, ESI=col copy), gCountries[row] walk in the [esp+0x18] slot loaded per use.
- Blocks 3–7 (already in tree): diagonal t0_[i1][i1]=255 via [esp+0x20] + stride-0x2e walk (EXACT); 6×6 transpose loop `short i2/j2` with the 16-bit spilled-row compare `cmp word [esp+0x10],dx` and four induction registers {22·i2, i2, j2, 22·j2} (re-shaped by the round — see probes); 16-loop field1160_/field1180_ (EXACT); the field82_==0-gated Event loop `gNewsMgr->Event(0x12, k, j3, 0, 0)` with gp null+field210_ checks (target HAS them here) and setne-materialized `old` (EXACT shape, slot indices cascaded); the field82_>=3 +5 loops with opposite polarity `jne` skip (EXACT shape).
- Call audit FIRST (the uminister r12 lesson): IsLive ×4 → ILT 0x403d41 → 0x5fb1b0 (r16-verified); v42 = TCountry vtable slot 42 (+0xa8) — CObject 5 slots + TObject 5–9 (WriteTo/ReadFrom/Free/Clone/ShallowClone) + TCountry v10..v16 = 10–16, SetTradePolicyTo = 17 (0x44) … v42 = 42 — decls.h already declares `virtual char v42(short a)` and host.cpp provides the out-of-line stub; Event → ILT 0x4041a1 → 0x5a8190 (5 stack args: 0x12, k, col, 0, 0 — callee-cleaned thiscall; the gNewsMgr global 0x760708 as in the module's other Event callers). No CRT/MFC calls, no invented helpers. **call_targets.py: 5 candidate vs 5 target calls, 0 findings.**
- SEMANTIC AUDIT / verdicts: (a) block-1 act chains: the target dereferences gGreatPowers[i]/[j] with NO null guard (`mov ecx,[edx]; mov dl,[ecx+0x210]`) — the old stub's `gGreatPowers[i] &&` guards were INVENTED (the r18 §5 lesson) — **removed — FIXED**; (b) the small==1 select is TWO-WAY in the target (`else`, not `else if (act == 1)`) — a real value-function correction at act==2 — **FIXED**; (c) block 2 added — IsLive arg order (row pushed from the row slot, col from EBP), the v42 this/arg roles (gCountries[row], arg col), the 90/150/110 values and the shared table1_=4 — all target-verified — **CLEARED (transcribed, not guessed)**; (d) block-1 counters `short` — every use receives the same value (i,j ∈ [0,22)), the 16-bit compares/pushes are the target's own — **CLEARED**; (e) act spelled as the materialized sum `(c1) + (c2)` — same value as the two act++ forms — **CLEARED**; (f) `mid != small` (the target compares registers, not the folded immediate) — identical value under the dominating small==1 test — **CLEARED**; (g) block-2 index spelling `short idx = row * 22 + col` + `table0_[0][idx]` — row-major flat identity, value-identical to `table0_[row][col]` (p5 proved the compiler canonicalizes both) — **CLEARED**; (h) parameter names from use roles (r18 lesson): block-1 i = outer/row (EBP, 22·i walks, IsLive first), j = inner/col (16-bit pushes second) — the c1/c2 chains and walk strides prove it — **CLEARED**; (i) the dead `cmp esi,esi` NOT spelled — no source spelling found that reproduces a provably-true compare without inventing semantics — recorded in the wall (4 bytes). Nothing shipped on a guess.
- Probe matrix (canonical flags `/O2 /Ob2`, throwaway tags, object metric):

| # | lever | InitializeTables obj | built | verdict |
|---|---|---|---:|---|
| p1 | short counters + act (+)-form w/o guards + two-way small==1 select + block 2 (2D) | 44/963 | 1,047 | base |
| p2 | named `short turn` locals for field80_/field84_ (on p1) | 41/971 | 1,025 | REJECTED — arms still read per-site, selects re-shaped worse |
| p3 | block-1 fail path if/else instead of `continue` | 44/963 | 1,047 | INERT — byte-identical |
| p4 | THREE explicit walking pointers p0/p1/p3 (the lockstep-coalescing hypothesis) | 33/967 | 1,055 | REJECTED — VC5 materialized all three bases separately (`lea 0x1e0/0x5a8/add 0xd38`), frame grew to 0x44 |
| p5 | block-2 flat-index spelling `table0_[0][row*22+col]` | 44/963 | 1,047 | INERT — compiler canonicalizes 2D ≡ flat |
| p6 | p5 + named `short idx = row * 22 + col` in block 2 | **49/967** | **1,055 = target** | **ACCEPT** — the index then survives the IsLive/v42 calls (movsx from a callee-saved reg at each store site), the three store sites appear as branches (not the neg/sbb arithmetic select), row moves to a slot, table1_ lands after the bound compare |
| p7 | function-scope `short i, j` reused across blocks 1+2 | 49/967 | 1,055 | INERT |
| p8b | turn locals retried on p6 | 37/971 | 1,055 | REJECTED |
| p9 | int block-1 counters + (short) casts at IsLive | 40/951 | 1,055 | REJECTED — 32-bit compares, homing still absent |
| p10 | `int val = 90` hoisted above `mid` (source-order hypothesis) | 42/967 | 1,055 | REJECTED |

- **Wall recorded (do not re-attempt without a new mechanism): the InitializeTables this-homing / partial-flattening fixed point.** The target's compile homes `this` in EBX at ENTRY (`push ebx; mov ebx,ecx`) and that single decision cascades the whole member: blocks 2/6×6/16/Event/+5 address tables SCALED-FROM-THIS (`[ebx+eax*2+0x1e0]`, `[ebx+ebp*2+0xd38]`, `lea eax,[ebx+0x1e0]`, `lea edi,[ebx+0x2e8]`) ≈ 12 static this-uses; the block-1 walk lives in ESI and is spilled/reloaded per iteration ([esp+0x10]) because the small-copy claims ESI mid-body (`mov esi,ecx`); cnt12/mid take EBX after the this spill; the act chains get c1→EDX/c2→ECX; the bonus branches hoist ONE gSimMgr load + ONE movsx each above the act compare and set EAX only, jumping to the common tail with the shared `add eax,0x5a`; block-2 stores keep the PARTIAL reduction (22·row walk EDI + col copy ESI, base=this). Ours lands on the OTHER fixed point: the walk resident in EBX (never spilled), `this` never homed (slot [esp+0x10], 5 static uses, per-site reloads in blocks 2/4/5/6/7), mid spilled to a slot, block-2 fully flattened into one continuous walk (`add $0x2f4` + `+2/+0x2c`), the bonus arms merge the store and the +0x5a per arm, and the 150/110 select arithmeticizes (neg/sbb/and/add) — except under p6, which restores the target's block-2 store SHAPE via the call-surviving named index. The bifurcation is self-reinforcing (homing ⟺ scaled-from-this stores ⟺ homing) and the tie-breaker is allocator-internal; ten measured spellings (p1–p10 + the p4/p9 variants), none flips it. Same compiler-decision family as the Compare prologue home pair (r14), GetTradeOrder prologue package (r11), GPDeterminer b-operand early-cache (r7/10), and the IsActionAllowed case-5 inline split (r18). Also recorded inside this wall: the 4-byte dead `cmp esi,esi; jne` third condition (a CSE'd duplicate of small — reproducing it needs a second spelled small-computation that VC5 CSEs to the same register without folding, not found).
- Collateral (canonical all-111-row comparison): CalculateRatings 20/426 → 20/426 object (identical to r18); the only object-metric row change is InitializeTables itself; the linked side carries the usual ±1 address-parity jitter on exact members (fd 3↔4 shifts) — none changed exactness.

Three numbers, before → after (canonical evidence, build-a, current tool convention):

| member | object equal/compared | object exact | object relocs | linked equal | linked differing | built/target (stripped) |
|---|---:|---:|---:|---:|---:|---:|
| InitializeTables | 80/967 → **49/967** (−31; the cost of the semantically-complete spelling — the wall's fixed point) | False (held) | 22 → **23** | 80 → **53** | 975 → **1,002** | 903 → **1,055**/**1,055** — the deficit closed, length-exact |
| all other 101 code rows | object metrics unchanged (all-111-row comparison) | 77 held | — | ±1 address-parity jitter only | — | — |

Object totals: 6,722/14,719 → **6,692/14,719** (−30 equal unmasked); relocation bytes 1,753 → 1,753; exact_outside **77/102 held**. raw_exact 13 (unchanged). Linked 13/102 exact, 501 B, 576 padded (unchanged). Data 6/9 + 3 raw, 102/102, 196 bytes (unchanged). Gaps 11/11 exact (208 B), 2 layout (unchanged). All 111 rows accounted for; A==B per-member object and linked checks identical (0 mismatches).

Canonicalization: `udip-r19c1` and `udip-r19c2` were built with `build.sh /O2 /Ob2`, 4 seconds apart, and copied to `build-a/` and `build-b/`. Source hashes verified before AND after both builds (`UDiplomacyMgr.cpp` SHA-256 `4265a0825c04ba185ca6d1fa7a50422b5df3dc03a62d87652d0336bde2c4b52a`, `decls.h` `ba9a483126c11db553bc700f714ba3409358dc883245336a784638165b3087ad`, `host.cpp` `8d55b55236e37e2bb74dcd8a0cd88ed9c93d682e39c31fcb234e0e244c42402e`). The objects are 61,333 bytes each and differ in exactly one raw byte (COFF TimeDateStamp at offset 4). Evidence, public summaries and reports (111 per side) regenerated with the CURRENT tool (`--pad 16`) into `.local/evidence/modules/udip-{a,b}.json` (+public, + `reports-udip-{a,b}`); A==B per-member object and linked checks identical (0 mismatches). Operational note: the first evidence regeneration wrote to a WRONG relative path (`.local/m5/evidence/` — `../../` from the module dir); the files were moved to the canonical tree and the scratch tree removed.

- Object A: 61,333 bytes, SHA-256 `f4c54d2584dc58cd3557eda065bff714a7871367be0f036a2efadf6dfee61928`.
- Object B: 61,333 bytes, SHA-256 `737de0c2cebd5e3461d84d1decbdce78ccf9ea0853638302136eb2189ed2dba1`.
- Linked A (host.exe): `5126679da7288be990ac1111b78755b6d13d2ca450dd2ff937ce267eb68ecbd0`.
- Linked B (host.exe): `2f602066dee8bfcbff28f45821fb80ad84923699c35d64b57518f6e9b1ffe2be`.
- Maps: A `46dfbcd00581a9dccacdeb06f54e767967c77aeb16244d6301cc11e5bdb50954`, B `13a3b61c698efb33f7af2bcec354324604f53de702e47308bafc5f920b5e49cb`.

Input audit (regenerated into the canonical `input_audit_udip_{private,public}.json`): 3 source files, 2,355 lines, 0 byte arrays / hex literals / number arrays / inline asm / placeholder markers / copied reference sequences; 2 string literals, both in the reference.

Drift checks (throwaway tags only, per the §6 operational note): round start **OK** (source at the round-18 canonical `3b7fa10c…` verified; snapshots `/tmp/opencode/udip/snap-0-r19`, `snap-1-r19-pre-p1`, `snap-2-r19-p1`, `snap-3-r19-p6`), accept point **DRIFT reported and explained** — the check compared the accepted source against the OLD canonical build-a while the accepted delta was already in the source (the r14 precedent); end **OK / OK** against the NEW canonical (`udip-r19-drift-start/accept/end1/end2`); the final source hash re-verified after both drift builds.

Status: **partial — no closure; InitializeTables transcribed from stub-level: the missing block-2 region decoded and added (the −152 deficit closed; built length now exact 1,055 = 1,055), object window moved 80→49 by the wall's fixed point (§5 accept: semantics complete > byte proxy).** 25 code members remain non-exact outside relocations. Round-20 leads: **none cheap in this module** — everything non-exact is behind a recorded wall (Compare, INWAP, GetTradeOrder, AreInEstablishedWar, the IsIn* trio, IsAttackAllowed FF/FFJ, BRL, GPDeterminer, TerminateAlliance, UpdateTables, BuildEmbassy, GFTP, InflictWarPenalty, IsActionAllowed case-5, InitializeTables this-homing) or is the remaining large transcription set (FinishDiplomacyPhase −69, StartDiplomacyPhase −56, IssueDeclarationsOfWar, SetTreatyStatus, SetRelationship, FreeColoniesOf −71, CalculateRatings −30 — all full-decode rounds with the same wall risk). **Corpus lead for the main session: the this-homing fixed point is now documented in TWO members (InitializeTables r19, and the same family in IsActionAllowed r18) — a corpus scan for members where the target homes `this` at entry while our build slots it (signature: target prologue `push ebx; mov ebx,ecx` / `mov esi,ecx` vs our slot-first shape, on members with 4+ distinct table-access regions) may find members where a SINGLE source lever (a call-surviving named index or a spelled early this-derived pointer) flips the fixed point and closes a member; the p6 named-index lever (index surviving calls → callee-saved → branch store sites) is the reusable form.**
