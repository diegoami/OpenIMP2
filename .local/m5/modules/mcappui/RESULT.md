# McAppUI.obj module result (private, partial)

## Final status

McAppUI.obj builds and links cleanly with its host stand-ins. **309 of 333 code members are byte-identical to the pinned target outside relocation sites** in the compiler object (97 raw exact), with **19,597/22,563** unmasked bytes equal. Twenty-four code members remain approximate. The module is therefore not complete. (Round 2, 2026-12-31: improved `?ViewToQDRect@TView` and `?Draw@TPicture`; see its section below.)

The retained round closed `?SetFrame@TView@@UAEXABVCRect@@D@Z` and substantially improved `?ImageText@TStaticText@@UAEXPADJABVVRect@@F@Z`. Every other currently-exact member was preserved. All 59 data rows are represented: **20 raw exact and 37 exact outside relocations**, with **428/428** unmasked bytes equal. The canonical A/B objects agree outside the COFF timestamp.

### Changed members

| member | equal/compared before → after | first difference before → after | differing bytes before → after | result |
|---|---|---|---|---|
| `?SetFrame@TView@@UAEXABVCRect@@D@Z` | 245/250 → **250/250** | 36 → 36 | 17 → 12 (linked host report) | **CLOSED outside relocations** |
| `?ImageText@TStaticText@@UAEXPADJABVVRect@@F@Z` | 133/215 → **198/215** | 9 → 9 | 109 → **41** | improved; 17 unmasked bytes remain |
| `?UpdateCoordinates@TEditText@@UAEXXZ` | 36/79 → **36/79** | 7 → 7 | 53 → **53** | an 47/79 candidate was rejected as a cross-member regression |

The SetFrame linked report still starts at offset 36 because the host and target have different call/data addresses; the authoritative object row is exact outside its four relocations (16 masked bytes).

### Call-target validation

Final `tools/call_targets.py` result for the closed member:

```text
function:        ?SetFrame@TView@@UAEXABVCRect@@D@Z
target_calls:    0
candidate_calls: 0
findings:        0
```

## Accepted source findings

- **SetFrame reference alias.** Assigning `extent_` through a `SimpleVPoint` reference prevents VC5 from hoisting the `UpdateCoordinates` vtable load ahead of the `extent_.y` store. The generated store/call order is now byte-identical.
- **ImageText implicit CString conversion.** `dc->DrawText(text, &r, format)` replaces the explicit `CString(text)` construction. VC5 reuses the original `text` pointer rather than dereferencing the temporary, matching the target and gaining 65 equal unmasked bytes.

No other source change was retained.

## Remaining non-exact members

All metrics below are from the final canonical evidence. `fd` is the linked report's first difference and `db` its differing-byte count; object equal/compared counts exclude relocation masks.

| member | equal/compared | fd | db |
|---|---:|---:|---:|
| `?HandlePostCreate@TView@@UAEXPAVTDocument@@@Z` | 11/95 | 10 | 84 |
| `?FindSubView@TView@@UAEPAV1@K@Z` | 8/117 | 1 | 109 |
| `?UpdateCoordinates@TView@@UAEXXZ` | 11/209 | 3 | 208 |
| `?ViewToQDRect@TView@@UBEXABVVRect@@AAVCRect@@@Z` | 11/91 | 7 | 80 |
| `?QDToViewRect@TView@@UAEXABVCRect@@AAVVRect@@@Z` | 8/88 | 4 | 84 |
| `?HandleCursor@TView@@UAEXABVSimpleVPoint@@PAPAURegion@@@Z` | 53/230 | 25 | 181 |
| `?DoSetCursor@TView@@UAEXABVSimpleVPoint@@PAPAURegion@@@Z` | 44/294 | 9 | 329 |
| `?HandleMouseDown@TView@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 44/252 | 28 | 208 |
| `?HandleMouseUp@TView@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 14/246 | 0 | 232 |
| `?Open@TView@@UAEXXZ` | 21/71 | 18 | 50 |
| `?Close@TView@@UAEXXZ` | 21/71 | 18 | 50 |
| `?SetIncludeWnd@TView@@QAEXPAVCWnd@@@Z` | 29/76 | 26 | 51 |
| `?DemodalizeWindow@@YAXPAVTWindow@@@Z` | 4/99 | 2 | 137 |
| `?ImmodalizeWindow@@YAXPAVTWindow@@@Z` | 5/113 | 2 | 150 |
| `?Open@TWindow@@UAEXXZ` | 32/422 | 10 | 431 |
| `?Close@TWindow@@UAEXXZ` | 73/136 | 51 | 66 |
| `?Draw@TPicture@@UAEXABVVRect@@@Z` | 19/313 | 2 | 338 |
| `?SetPictureRsrcID@TPicture@@UAEXFD@Z` | 56/102 | 31 | 60 |
| `?ImageText@TStaticText@@UAEXPADJABVVRect@@F@Z` | **198/215** | 9 | 41 |
| `?UpdateCoordinates@TEditText@@UAEXXZ` | 36/79 | 7 | 53 |
| `?DoEvent@TCluster@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 51/222 | 18 | 171 |
| `?SetCurrentChoice@TCluster@@UAEXK@Z` | 26/108 | 22 | 82 |
| `?ReadViewsFromResource@TViewServer@@UAEPAVTView@@PAVTDocument@@PAV2@FABVSimpleVPoint@@@Z` | 94/129 | 66 | 35 |
| `?Close@TFloatWindow@@UAEXXZ` | 73/136 | 51 | 66 |

## Round history and measured walls

1. **ReadViewsFromResource:** naming the `SimpleVPoint` before `Locate` was inert. A reference alias for `view->location_` did not improve the member and worsened nearby residuals, so it was reverted. The remaining issue is the coordinate-store/vtable-load schedule.
2. **TEditText::UpdateCoordinates:** a named `y` copy improved the member from 36/79 to 47/79, but `TView::UpdateCoordinates` simultaneously fell from 11/209 to 8/209 and its first difference moved backward from 3 to 0. The change was rejected under the regression rule; the final baseline is restored. An offset reference alias was also rejected.
3. **SetPictureRsrcID:** the target constructs the by-value `CSize` argument through a separate call. A reference argument did not help. A by-value helper and a function-local optimization barrier folded back to the existing inline sequence. `__declspec(noinline)` is unsupported by this VC5 toolchain. No change survived.
4. **ImageText:** the implicit conversion was accepted. Named-`y` and offset-reference variants did not increase equal bytes and were not retained. The final residual is the `OffsetRect` register allocation (`offset_.y` and the rectangle address).
5. **Iterator family:** `SetCurrentChoice`, `DoEvent`, `Open`/`Close`, `SetIncludeWnd`, and related mouse loops all share a null/current-value temporary difference. Returning `current_`, using `return current_ = view`, splitting `NextSubView`/`CurrentSubView`, and using `More()` in the loop condition all folded to the same bytes. The iterator body is not the source of a new lever in these forms.

## Evidence and totals

- Object: compared **333**, missing **0**, exact outside relocations **309**, raw exact **97**, unmasked bytes **19591/22563**, relocation bytes **4365**.
- Linked: compared **333**, exact **97** (3009 bytes), exact with padding **97** (3792 bytes).
- Data: objects **59**, raw exact **20**, exact outside relocations **37**, unmasked bytes **428/428**, relocation bytes **7148**.
- Gaps: compared **83**, exact **83**, exact bytes **1504**, layout differences **13**.
- Canonical `a==b`: **yes outside timestamps**; the raw objects differ only at COFF timestamp offset 4.
- Input audit: **4 source files, 3704 lines**, zero byte arrays, zero hex string literals, zero number arrays, zero inline assembly lines, zero copied reference sequences; all five string literals occur in the reference.

## Artifacts and canonical builds

Canonical `mcappui-r1a` and `mcappui-r1b` were built with `/O2 /Ob2`, **4 seconds apart**, and copied to `build-a/` and `build-b/`.

- Object A: 194,027 bytes, SHA-256 `8962ce3b4bf0d7b7e77472d4c82aad2adbea9225af926594d0167b16f1f7a5d5`.
- Object B: 194,027 bytes, SHA-256 `90dc5de715eeb579ce1a6b4820a9b4faed3327e8cadc25d3d48ca821513406a9`.
- Linked A: `815559151a08167568deee109aeadc732d61aef32a801104822520fd83af364e`.
- Linked B: `c29bd6d30ac9e3a6f5ea2d866050d64faa7041bcb9dae44944eb3f7d29838141`.

Regenerated artifacts:

- `.local/evidence/modules/mcappui-a.json`
- `.local/evidence/modules/mcappui-b.json`
- `.local/evidence/modules/mcappui-a-public.json`
- `.local/evidence/modules/mcappui-b-public.json`
- `.local/evidence/modules/reports-mcappui-a/`
- `.local/evidence/modules/reports-mcappui-b/`
- `.local/evidence/modules/input_audit_mcappui_private.json`
- `.local/evidence/modules/input_audit_mcappui_public.json`

Final source-versus-canonical drift check: **`OK`**.

## Round 2 — 2026-12-31 (scheduling/allocation lane, glm-5.3-flash, one round)

Scope: the low-first-difference members (`?HandleMouseUp` fd 0, `?FindSubView` fd 1, `?DemodalizeWindow` / `?ImmodalizeWindow` / `?Draw@TPicture` fd 2, `?QDToViewRect` fd 4, `?ViewToQDRect` fd 7, `?Open@TWindow` fd 10, `?HandlePostCreate` fd 10) plus the `?ImageText@TStaticText` residual.

### Accepted changes (2 members improved, no regressions)

| member | equal/compared before → after | first difference | differing bytes before → after | built length |
|---|---|---|---|---|
| `?ViewToQDRect@TView@@UBEXABVVRect@@AAVCRect@@@Z` | 11/91 → **15/91** | 7 → 7 | 80 → **76** | 91 → 91 |
| `?Draw@TPicture@@UAEXABVVRect@@@Z` | 19/313 → **21/313** | 2 → 2 | 338 → **337** | 353 → 353 |

- **ViewToQDRect**: the `SimpleVPoint(in.left, in.top)` temporary is now a named local `pt` constructed before the `CRect`/`CSize` expression (`SimpleVPoint pt(in.left, in.top); out = CRect(ViewToQDPt(pt), CSize(in.Width(), in.Height()));`). The target stores the point's `y` (in.top) earlier than our anonymous-temp form; the named form moves four bytes of the schedule into place. Verified inert on every other member (full-table status diff: 0 changes).
- **Draw@TPicture**: `abs(picture_->info_->biHeight)` is spelled as a named local with a conditional negation (`int biHeight = ...; if (biHeight < 0) biHeight = -biHeight;`). The target's `test eax,eax / jge / neg eax` sequence is the branchy form, not the branchless `cdq/xor/sub` idiom `abs()` produced. Semantic audit: identical value (absolute value of biHeight); the target's branchy shape proves the original source spelled it as the if/neg pair — verdict **FIXED** (the guess "abs()" is cleared). Also `bounds.Width()`/`bounds.Height()` are named locals (`width`, `height`) in the CopyPixels path; the target keeps them in named stack slots. The dx/dy sums were also tried as named locals — byte-identical output (inert), so the inline sums were kept.

Totals: exact outside relocations **309** (preserved), object unmasked equal **19,591 → 19,597** (+6), linked exact **97** (3,009 bytes, preserved), gaps 83/83/1,504/13 (unchanged), data 37/428 (unchanged). Both canonical objects are 194,027 bytes and agree outside the COFF timestamp (single byte at offset 4); the linked images agree outside one link-timestamp byte.

### Measured rejections (reverted; source restored before each compile)

1. `#pragma inline_depth(2)` scoped before `DemodalizeWindow` + `(3)` before `ImmodalizeWindow` + `(8)` restore: **no effect** on the two members, but `ModalizeWindow` (exact, 191 B) vanished from the object (inlined at every call site) — reverted.
2. TU-wide `#pragma inline_depth(2)` in decls.h: `ImmodalizeWindow` 5/113 → **29/117, fd 2 → 0** (+24 equal bytes — the RemoveAll expansion becomes the out-of-line call the target makes) but `DemodalizeWindow` 4/99 → 4/96 and **26 currently-exact members regressed** → rejected under the regression rule.
3. TU-wide `#pragma inline_depth(3)`: `DemodalizeWindow` 5/104, `ImmodalizeWindow` 3/109, **27 exact members regressed**, `ModalizeWindow` missing → rejected.
4. `QDToViewRect`: hoisted named `x`/`y` locals — byte-identical output (inert) → reverted.
5. `Draw@TPicture`: named `dx`/`dy` locals — byte-identical output (inert) → reverted.

### Walls (recorded, not re-ground this round)

- **DemodalizeWindow / ImmodalizeWindow — the RemoveAll inlining policy.** Both target bodies inline `Find`, `RemoveAt` and `FreeNode` exactly as ours does, but at `FreeNode`'s `if (m_nCount == 0)` path the target emits `mov ecx,&theModalList; call CList<TWindow*>::RemoveAll` (45-byte out-of-line COMDAT, exact in our object at 0x4A7720 as well) while our compiler inlines RemoveAll (~53–64 extra bytes per member). The difference is one automatic-inlining decision; both objects carry the identical out-of-line copy. No source spelling found: the reference-alias/named-local class of levers does not reach inliner policy, and `#pragma inline_depth` moves 26–27 other TU-wide decisions (measured above). Ours additionally materializes a zero in `esi` and uses `cmp reg,esi` where the target uses `test reg,reg`; the cmp form follows the inline pressure (it disappears under inline_depth(2)).
- **HandleMouseUp — frame shape.** Target opens with `push ecx` (one slot, holds `this`) and reuses the incoming-argument area for the `SimpleVPoint local` copies (local.x/y overwrite the where.x/where.y slots after `where` is spilled to ebp/ebx at the top); ours allocates `sub esp,0xc` frame locals and reads `where` from memory at the DoMouseUp call. The sibling `HandleMouseDown`'s target has **our** frame shape (`sub esp,0xc`), so the original MouseUp source differed from MouseDown in a form not yet reconstructed. The documented two-register subview-iterator idiom also sits inside this member.
- **FindSubView / HandlePostCreate / Open@TView / Close@TView** — the pre-existing documented two-register iteration-idiom wall (FindSubView's fd 1 is exactly its head: target `mov eax,ecx` first vs our `mov edx,[ecx+0x1c]`). Not re-ground per the dead-end list.
- **QDToViewRect** — the target interleaves the `OffsetRect` argument pushes into the rect copy (y pushed before the left store, x mid-copy, the bottom load deferred past both, the bottom store after all pushes); ours copies fully, then pushes. Named-local hoisting is inert; same arg-push-interleave family as the ImageText residual.
- **ImageText residual (198/215, db 41)** — confirmed as the same interleave: target order is offset_.x load, offset_.y load (into edi), bottom load; the bottom store lands *after* the three pushes. Ours loads bottom between the offset fields, stores before the pushes, holds offset_.y in edx and &r in ecx. 17 unmasked bytes; no spelling found.
- **Open@TWindow** — both bodies are 474 bytes but shaped differently throughout: ours `sub esp,0x40` + four saved registers vs target `sub esp,0x18` + three; the CMcWindow ctor call arrangement, the inlined dialog-behavior initialization slots, `shown_ = 1` as immediate vs register, and the iteration shapes all differ (db 431). Whole-function reshaping, out of scope for this lane.

### Canonical builds and evidence

- `mcappui-r2a` / `mcappui-r2b` (compile.sh + build.sh, `/O2 /Ob2`, source sha `c2ae055576f25999…` verified before and after every build). Object A `ab5dfff06f74bd31…`, object B `9a694ceb9cc79c91…` (differ only at COFF timestamp offset 4); linked A `b81772bb377e5305…`, linked B `d7f36aec02decfaa…` (differ at one link-timestamp byte). Copied to `build-a/` and `build-b/`.
- Evidence regenerated into `.local/evidence/modules/mcappui-{a,b}.json` + `-public.json` + `reports-mcappui-{a,b}/` with `tools/module_evidence.py --pad 16` (pad 16 is the value that reproduces the previous evidence's gap/padding bookkeeping exactly: 83/83/1,504/13 and 97/3,792; pad 32 was measured to under-report gaps at 33/608 — use 16 for this module).
- Input audit regenerated: 4 source files, 3,710 lines, zero byte arrays, zero hex string literals, zero number arrays, zero inline assembly, zero copied reference sequences, 5/5 string literals in the reference.
- Drift checks: start **OK**, after every revert **OK**, end **OK, OK** (two consecutive).

## Round 3 — 2026-12-31 (the RemoveAll auto-inline question + the MouseUp frame shape; one round, no change accepted)

Scope: close the two Round-2 walls with measurements. **No source change was accepted; the shipped source, canonical builds and evidence are exactly Round 2's** (`mcappui.cpp` sha `c2ae055576f25999…` verified before and after every build; canonical A/B objects `ab5dfff06f74bd31…` / `9a694ceb9cc79c91…` unchanged; evidence not regenerated because nothing moved).

### 1. DemodalizeWindow / ImmodalizeWindow — the RemoveAll question: WALL, now measured from four directions

Round-2's finding: the target emits `mov ecx,&theModalList; call CList<TWindow*>::RemoveAll` (45-B out-of-line COMDAT, referenced through the incremental-link thunk at 0x4010dc → body 0x4a7720) at `FreeNode`'s `if (m_nCount == 0)` path inside `?DemodalizeWindow` (4/99) and `?ImmodalizeWindow` (5/113), while ours inlines RemoveAll (~50–60 B), which also drags in the zero-register materialization (`push esi`/`cmp reg,esi`), the long-form `je`, and Immodalize's ternary jump-form preamble — Round-2's TU-wide `inline_depth(2)` fixed all of it at once but regressed 26–27 exact members.

New facts established this round (all from the pinned image / our canonical object):

- **The target's policy is per-caller, not per-instantiation.** The target's standalone COMDATs `?RemoveAt` (108 B), `?FreeNode` (68 B) and `??1CList` (101 B) all INLINE RemoveAll (ours matches all three exactly), while DemodalizeWindow (144 B), ImmodalizeWindow and `??1TFloatWindow` (297 B) CALL it. The inlined DemodalizeWindow copies inside the exact `??1TWindow` (347 B) and `?PoseModally` (386 B) carry the INLINE form (proved: they are byte-exact in our object, which inlines). So the target's c2 budget admitted the RemoveAll expansion in the big callers and refused it in the small ones; our c2's threshold sits below DemodalizeWindow's own-body size and admits it everywhere we can spell.
- **Caller list of the out-of-line RemoveAll in the target image** (direct `e8` to the ILT thunk 0x4010dc, image-wide scan): exactly `?DemodalizeWindow`, `?ImmodalizeWindow`, `??1TFloatWindow` — plus the static-destructor wrappers for the two `CList<TWindow*, TWindow*>` globals.
- **x1 — source-size shrink via the existing `TopModalWindow()` static** (both functions spelled through it, whose inlined body equals the target's preamble/tail shapes): **refuted**. The members' bytes did not move toward the target (Demodalize still `push esi`/inline-RemoveAll, `0f 84` unchanged in form), and the three members holding inlined DemodalizeWindow copies (`??1TWindow` 14/224→14/224 first-diff 3, `?PoseModally`, `??1TFloatWindow`) regressed because the copies changed: table 325/352 → 321/352, 27 DIFF. This also **proves the original source's tail was the direct GetHeadPosition/GetNext spelling** (the exact inlined copies contain it). Reverted (drift OK).
- **x2 — layout-mirror spelling with an explicit `RemoveAll()` call** (`CListMirror`/`CListMirrorNode` structs reproducing the protected CList layout — vfptr +0, head +4, tail +8, count +0xc, free +0x10, blocks +0x14, block size +0x18; the unlink/count/free-link quads spelled by hand, ending in `theModalList.RemoveAll()`): **the mirror block compiled BYTE-IDENTICAL to the RemoveAt/FreeNode template expansion** (every byte 0x00–0x8d reproduced, including the CSE of Find's head load into the head-compare) — but the explicit call was **still auto-inlined**: DemodalizeWindow unchanged at 4/99 fd 2. Net effect negative: `??1TWindow`, `?PoseModally`, `??1TFloatWindow` regressed and `?ModalizeWindow` (191 B, exact) went missing from the object (319/352). Reverted (drift OK). The byte-neutrality of the mirror spelling is itself a useful recorded fact for future rounds.
- **Extern-helper split analyzed and rejected without a build**: routing the on-empty call through a helper declared `extern` and defined in `header.cpp` (the project's proven declaration/definition-split mechanism) would flip our call site to the target shape at object level (relocation-masked), but it also flips the three exact inlined copies (`??1TWindow`, `?PoseModally` — which inline DemodalizeWindow WITH the RemoveAll expansion — and `??1TFloatWindow`) to the call form. Even granting both open members closed, the round is 309 + 2 − 3 = 304 — a net member regression, forbidden. Defining DemodalizeWindow itself in another TU is the same trade (its inlined copies become calls).

**Wall statement (do not re-grind):** the inline-vs-call decision for `CList<TWindow*, TWindow*>::RemoveAll` at `FreeNode`'s on-empty path is a c2 per-caller budget decision that our build resolves differently from the target's at exactly the two small callers, and no reachable spelling moves it: not the TU-wide pragma (Round 2), not body shrink (x1), not an explicit call through a layout mirror (x2), not the extern split (regresses three exact members, net negative). Immodalize's preamble difference and the `cmp reg,esi` form are downstream of the same single decision (they vanished together under `inline_depth(2)` in Round 2), so there is no independent preamble lever.

### 2. HandleMouseUp — the frame shape: one more candidate measured inert, wall recorded

Round-2's finding restated with this round's reading of the bytes: the target opens `push ecx` (the slot then holding the spilled `this`) and reuses the incoming `where.x`/`where.y` argument slots for the two `local` temps (both `where` fields live in `ebx`/`ebp` from offset 0x2b); ours opens `sub esp,0xc` (this-spill + two fresh `local` slots), spills `&point` (ebx) and `where.y` (ebp), re-reads `where.x` and `event` from the argument area at the call stagings, and caches `&point` for the per-iteration `local = point` copies. The sibling `?HandleMouseDown` target has our frame — the original sources differed.

- **x3 — one shared `local` declaration** (declared once at function top, assigned in both branches instead of two copy-initializations): **byte-identical output** (14/246, fd 0, `sub esp,0xc` unchanged) — inert. Reverted (drift OK).
- The remaining scope candidates are already covered or impossible: the `NextSubView`/`CurrentSubView`/`More()` iterator spellings and the `return current_` folds are Round-1 dead ends (the exact `CSubViewIterator` members pin the current spelling); the parameter list is pinned by the decoration `UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@` (const-ref, pointer, by-value CPoint — no order or mode freedom). The frame-type (`sub` vs `push ecx`), the register exchange (`&point` vs `where.x`), and the iterator-init jump geometry are c2 register-allocation/scheduling decisions beneath every spelling tried this round and the Round-1/2 rounds.

**Wall statement:** HandleMouseUp's residual (44/252 object, fd 0, db 232) is not reachable by the source-spelling class; the frame/register deltas follow from c2 decisions that did not respond to the declaration-order lever (x3) and have no other pure-C++ route. Do not re-grind without a new mechanism.

### Round 3 accounting

- Members moved/closed: **0**. Object totals unchanged: 333 compared, 309 exact outside relocations, 19,597/22,563 unmasked equal; linked 97 exact / 3,009 B; data 37/428; gaps 83/83/1,504/13.
- Builds: throwaway tags only — `mcappui-r3x1`, `mcappui-r3x2`, `mcappui-r3x3` (compile.sh, `/O2 /Ob2`, source hash verified before and after every build; hashes differed from shipped only while the experiment was in place). Canonical `mcappui-r2a`/`r2b` objects re-verified against the Round-2 digests (`ab5dfff06f74bd31…`, `9a694ceb9cc79c91…`) — untouched.
- Drift checks: start **OK**; after each revert (x1, x2, x3) **OK**; end **OK, OK** (two consecutive).
- Evidence: not regenerated — no accepted change (canonical evidence remains Round 2's, still valid).
- Semantics audit: x1/x2/x3 were semantically identical transformations (helper spelling over the same list; mirror quads = the RemoveAt/FreeNode operations verbatim, `RemoveAll` on the real global; shared `local` with dominant copies). Verdicts **CLEARED** for the purpose measured; nothing shipped, so no audit flag enters the record.
## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`), the
  fourth and final target-proven consumer originally re-based in colink4.
- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"`; re-spelled the single `TEvent` field reference in
  `src/mcappui.cpp` (`TEventHandler::PostAnEvent`, line 242: `event->handler_->HandleEvent(event->code_, event->sender_, event);`
  → `event->context_->HandleEvent(event->eventNumber_, event->source_, event);`); added link stub
  `void TEvent::Process() {}` to `src/host.cpp` (required by `??_7TEvent@@6B@` slot 10).
  `src/header.cpp` untouched (`header.obj` A==B modulo 1-byte COFF timestamp).
- Staging hygiene: verified no concurrent Wine/cl.exe processes before running; `compile.sh`/`build.sh`
  copied only `mcappui`'s 5 source files (`mcappui.cpp`, `header.cpp`, `host.cpp`, `decls.h`,
  `tcommand.h`) into `D:\Epsilon\`, leaving `CDib.*`, `MainFrm.*`, `mcwindow.cpp`, and
  `McAppStream.*` completely untouched (verified by timestamp & md5).
- **`_$E` remap:** all 11 `_$E` rows shifted +1 in `members.json` (`_$E140→141`, `_$E142→143`, `_$E145→146`, `_$E147→148`, `_$E150→151`, `_$E153→154`, `_$E156→157`, `_$E159→160`, `_$E162→163`, `_$E165→166`, `_$E168→169`).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp on both `McAppUI.obj`
  and `header.obj`): object **309/333** exact outside relocations (**19597/22563** B, 97 raw exact, 4365 reloc B), linked **97/333** exact (**3009** B; **97/333** padded, **3792** B), gaps **83/83** exact (1504 B, 13 layout diffs), data **37/59** exact outside relocs (20 raw exact, 428/428 B, 7148 reloc B);
  0 object-field diffs, 0 summary diffs, 0 exact-linked or unmasked-data regressions, and 0 length changes across all 392 rows (412 `.text` sections, 32104 B identical; host-link address jitter moved ±1 B pointer-byte coincidences on 8 non-exact linked rows and added +1 masked pointer byte on `??_7TEvent@@6B@` for virtual `Process()`).
- Input audit regenerated (`source_files=5`, `source_lines=3788`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 0 number arrays, 0 inline asm, 0 reference sequences/bytes; `strings=5/6` in reference — only `#include "tcommand.h"` new; `empty_bodies` 106→108). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`mcappui-{a,b}.json`, `-public.json`, `reports-mcappui-{a,b}/`, `input_audit_mcappui_{private,public}.json`).
- Canonical digests (`mcappui-{a,b}-public.json`): `identity.module` `0779960b0d1564876cbc0270551c77fb94c48d4afafae01160661de8fa5dac0d` (unchanged);
  `build-a` object `9bdb736a9709910e00560bdca078b2a6b885bcc0f848c0f1c06854f0119c4077`, exe `cb62776b245d8613ff9ec6b42cd46d5f81d6b572aef3d7de25741b33c5c86558`;
  `build-b` object `93f4954aebd88f9ef56cc1d5c2ed9842e1c016954e56ca0558db0c6d67b37c70`, exe `b88480877465f5357bf465a2204706481acc106581ab9f3b7b3de351bc5fb8ad`.
