# MFC-base inline-ctor `new` idiom — corpus-wide scan (report-only survey, 2027-01-01)

Scope: find every place outside `udiplomacymgr` where the Round-15 **MFC-base inline-ctor
`new` idiom** (or its twin, the Round-11 **implicit-dtor rule**) may apply. Read-only task:
no source, evidence, RESULT.md, tool or git state was touched. The only writes are this
file and the pointer appended to `.local/SESSION.md`.

Target disassembly used in this report was taken from the pinned exe, sha256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` — **verified before
every dump**. Evidence numbers are from the canonical `build-a` files under
`.local/evidence/modules/<pfx>-a.json` (current-tool metric, `exact_outside_masks`).
Scratch script: `/tmp/opencode/probe_mfcscan_scan.py` (parser + cross-reference),
dumps in `/tmp/opencode/probe_ucdl_turntopage.asm`, `/tmp/opencode/probe_umsn_createmission.asm`.

## The idiom (Round 15, restated)

When a module's source declares a class STANDALONE but the target's class derives from a
base with an OUT-OF-LINE ctor (MFC `CPtrArray` in udip; a game-framework class here), a
plain `new T` cannot reproduce the target's allocation shape. The target shape at the call
site is:

```
push <sizeof T>; call <CRT operator new>; p -> home slot;
EH state -> N; test eax,eax / je null; mov ecx,eax;
call <base ctor ??0Base>; (no T-vtable store when T adds no virtuals of its own)
```

while a standalone-T spelling emits either a bare inline vtable store (inlined trivial
ctor) or a call to an EMPTY ctor COMDAT with different EH bookkeeping. The companion fact:
**VC5's MFC CObject contributes FIVE vtable slots** (GetRuntimeClass, dtor, Serialize,
AssertValid, Dump) — being wrong shifts every virtual call displacement.

## Part A — the corpus scan

All 72 module sources (`.local/m5/modules/*/src/*.{h,cpp}`) were parsed: every class
declared in module sources with at least one `virtual`, every `new T` / `new T[]` site in
the module cpps, the enclosing function of each site, and each site's base-class chain.
Result: **174 `new`-sites of virtual classes across 34 modules; 166 already declare a
framework root** (TObject/CObject/CPtrArray/CDialog/TSortedPtrList/TPicture/… chains — the
idiom is already applied). **Exactly 8 sites in 5 classes have a STANDALONE root** (no base
anywhere in the chain):

| # | module / prefix | class | declared base | virtuals | site(s) (canonical TU only) | enclosing member | evidence state of enclosing member |
|---|---|---|---|---|---|---|---|
| 1 | ucitydialogs / ucdl | `TPageTab` | **none** | 44 pseudo-slots (v0..v41 + Show@42 + ViewEnable@43) | `UCityDialogs.cpp:462`, `:473` (the canonical TU; the `UCiDialogs.cpp` copy is NOT compiled — build.sh compiles `UCityDialogs.cpp` only) | `?TurnToPage@TCityProductionView@@QAEXW4eCityPage@1@@Z` (both sites) | **NON-EXACT** — obj 143/909, linked differing 926 (fd 3), built 1059 / target 1093 (**34 short**) |
| 2 | umission / umsn | `TScatteredShipsMission` | `TZoneObj, TNavyMission` (root `TZoneObj` is module-local, empty) | 4 own | `UMission.cpp:118` | `?CreateMission@TMission@@SAPAV1@FW4eMissionType@@JPAVTZone@@J@Z` | **NON-EXACT** — obj 619/707, linked differing 195 (fd 10), built 851 / target 854 (3 short) |
| 3 | uturnsummary | `TTurnSummaryPager` | `TTurnSummaryPagerBase` (module-local) | 15 | `UTurnSummary.cpp:35` | (host/`HandleIdle` stand-in) | module COMPLETE 16/16 — **counter-example** |
| 4 | uunit | `TSpecUnit` | **none** | 8 | `UUnit.cpp:211` | `?ICivUnit@TCivUnit@@QAEXFFF@Z` | obj **EXACT** 185/185, built=target 240 — **counter-example** |
| 5 | wassetmgr / wam | `TAssetMgr` | **none** | 1 | `host.cpp:29` (harness TU — never compared) | `?ReadFromDataFile@TAssetMgr@@QAEHHPAXPAJ@Z` | obj exact 30/30 — **counter-example** (and wam is the hand-patched module) |

All other candidate sites in the scan output live in `host.cpp` files (harness `main()`
allocations — **no evidence member named `main` exists in any of the 140 evidence files,
so harness allocations are never compared**) or are already framework-rooted.

A second sweep found **no member arrays of module-declared virtual classes anywhere**
(`T arr[N];` subobjects) — the array variant of the idiom has no occurrence. Vector-new
(`new T[]`) of a virtual class exists only in **uocean** (`new TZone[]` at UOcean.cpp:1288
and :1435) — see Part D. `deconsoledlg`'s `new Page[]` is a POD struct, `mcresfile`'s
`new T[]` a non-class element, `directplay`/others allocate `char[]`/`short[]`.

## Part B — the prime candidate: ucdl `TPageTab` in `?TurnToPage` (near-certain)

This is the closest thing to udip's `TDiploWarList` in the whole corpus, and the only
candidate verified at byte level on both sides.

**Target bytes** (`?TurnToPage`, 0x4dfea0–0x4e02e5; site 1 at **0x4e0174**, site 2 at
**0x4e023d**):

```
4e0174  push 0x94                     ; sizeof = 0x94
4e0179  call 0x6a73a5                 ; CRT operator new (same statically-linked fn as udip's)
4e017e  add esp,0x4
4e0181  mov [esp+0x14],eax            ; p home slot
4e0185  test eax,eax                  ; null-check-before-ctor
4e0187  mov DWORD [esp+0x30],0x2      ; EH state -> 2  (site 2: -> 3 at 4e0250)
4e018f  je .null
4e0191  mov ecx,eax
4e0193  call 0x401159                 ; ILT -> jmp 0x4a3a20
        ...                            ; (site-1 p lands in ESI, site-2 p in EBX)
```

**The ILT thunk resolves to `0x4a3a20` = `??0TPicture@@QAE@XZ`, an EXACT mcappui member
(82/82)**. There is **no derived-ctor call and no TPageTab vtable store** anywhere at
either site; `Setup(...)`, the slot-0xa8/0xac `Show`/`ViewEnable` calls and the
`mov [esi+0x1c],0x434f5672` ('rVOC') marker store all happen at the call site. Conclusion:
**the target's `TPageTab` is `class TPageTab : public TPicture {}` — a TPicture-derived
class that adds NO virtuals and NO data of its own** (sizeof(TPicture) = 0x94 exactly,
per ucdl's own decls.h fields rsrcID_ 0x88 / spare8c_ 0x8c / picture_ 0x90; slots 0xa8/0xac
are inherited TView-family slots 42/43, matching the framework numbering in the same
decls.h). It shares `??_7TPicture`; there is no `??_7TPageTab` in the target at all.

**Our source** declares a fake standalone vtable carrier (`decls.h:1402`: 44 pseudo-virtual
slots invented so that Show/ViewEnable land on 0xa8/0xac, `pad0_[0x18]`, `marker_` at 0x1c,
padded to 0x94 — created in ucdl round 2 to force the displacements) plus an **empty
`TPageTab::TPageTab() {}` in host.cpp:1826** and 44 empty stub bodies (host.cpp:1827+).

**Our built bytes** (ucdl build-a, `?TurnToPage` at object offset 0x2d4/0x396):

```
2d4  push 0x94
2d9  call <operator new>            ; (reloc)
2de  add esp,0x4
2e1  mov [esp+0x18],eax             ; p home — slot index differs from target's 0x14
2e5  test eax,eax
2e7  movb $0x2,[esp+0x34]           ; EH state -> 2 — BYTE store, target uses DWORD store
2ec  je
2ee  mov ecx,eax
2f0  call <stub>                    ; -> empty ??0TPageTab in host.obj (target: ??0TPicture)
2f5  mov edi,eax                    ; p -> EDI (target site 1: ESI; site 2: EBX)
```

So the allocation shape is ALREADY in the right family (SEH state machinery + p home +
out-of-line ctor call — the empty host.obj ctor is cross-TU, so VC5 must treat it as
may-throw, exactly like the target's cross-TU `??0TPicture`), but four things differ:

1. the **callee symbol**: empty `??0TPageTab` (host.obj) vs the real shared `??0TPicture`;
2. the **EH state-store form**: `movb` (5 bytes) vs the target's `mov DWORD` (8 bytes) —
   3 bytes × 2 sites of the 34-byte linked deficit, at identical state values (2, 3);
3. the **p-home slot index** (`[esp+0x14]` vs `[esp+0x18]` — the "one extra frame slot"
   the module's own RESULT notes), and
4. the **p register roles** (ours EDI/…, target ESI/EBX — the same member carries the
   recorded this→EBP/page→EBX prologue wall).

**Recommended lever (untried — checked against the ucdl RESULT.md probe history):**
re-derive the class as the real spelling —

```cpp
class TPageTab : public TPicture {};     // no own virtuals, no own data, no ctor
```

and delete the host.cpp `TPageTab::TPageTab` definition and the 44 stub bodies. Then
`new TPageTab` lowers to `operator new + call ??0TPicture` (ucdl's own decls already
declare `TPicture()` — defined at host.cpp:635; keep that definition identical to
mcappui's exact `??0TPicture` spelling), `Setup`/`Show`/`ViewEnable`/`marker_` become
TPicture/TView-inherited members, and `??_7TPageTab` + the 44 stub COMDATs disappear.
Semantic audit is trivial: every use site (Setup, Show(1,0), ViewEnable(0,0), marker store
at +0x1c) is value-identical on the shared 0x94 layout. Whether this also dissolves the
recorded **prologue register-swap wall** (this→EBP/page→EBX) is a probe question — the EH
descriptor set of the function changes with the callee, which can flip the frame-slot
count and the push order — but the four byte-level defects above are fixed by the class
change alone. This is the corpus's highest-probability closure.

## Part C — the nuanced candidate: umsn `TScatteredShipsMission` in `?CreateMission`

`?CreateMission` (0x574960–0x574cb6) has **12 operator-new sites on both sides** (verified:
12 in the target dump, 12 in the source). Source allocation order maps to target address
order; the tail of the switch is:

| target site | size | shape |
|---|---|---|
| 0x574bb1 | 0x40 | **bare inline** — no ctor call, 13 inline field stores, `mov [eax],0x704cb0` (vtable), null→0 |
| 0x574bff | 0x34 | p home, state→0xa, `call ILT 0x409462` → 0x581a60 (unlisted COMDAT — the `TFauxAttackMission` ctor) |
| 0x574c32 | 0x40 | p home, state→9, `call ILT 0x408e72` → **0x497960 = `??0TObject@@QAE@XZ` (incv, EXACT 5/5)**, then inline field stores |

By order, **0x574bb1 = `new TScatteredShipsMission()`**: the target allocates it with a
FULLY-INLINED ctor (base ctors inlined: field init + direct vtable store) — a standalone-
looking shape INSIDE the target, not an idiom defect at that site. Our source instead has
`TScatteredShipsMission() : TZoneObj(), TNavyMission() {}` with `TZoneObj()` hand-rolled
at UMission.cpp:403 as `inline TZoneObj::TZoneObj() { ((TObject *)((char *)this - 0x40))
->TObject::TObject(); }` — an emulation that reaches over to the TNavyMission/TObject
subobject, i.e. **our ctor chain calls `??0TNavyMission` out-of-line where the target
inlines everything**. Whether our site emits the bare-inline 13-store form or a ctor call
is the one thing a lane must diff first (our CreateMission objdump shows 0x40/0x34/0x38/
0x30 sites; the per-site mapping was not completed in this survey).

**Integrity flag (semantic, independent of bytes):** our declared base order
(`TZoneObj, TNavyMission`) puts the empty `TZoneObj` at offset 0, but the emulation's
`this - 0x40` arithmetic only makes sense if `TZoneObj` sits at **+0x40**, i.e. AFTER a
0x40-byte `TNavyMission` — the target layout is presumably `TNavyMission` first,
`TZoneObj` second. The declared order and the compensating hack disagree with each other;
a lane should reconcile them (declared-order change vs. layout facts) before any byte
work. The member's residual is otherwise transcription (fd 10; 88 differing object bytes).
**Priority: medium** — worth one probe round after ucdl, and it must start with the
semantic reconciliation above.

## Part D — vector-new of virtual classes (uocean)

`new TZone[n]` occurs twice (`UOcean.cpp:1288` in `?ReadFrom@TOcean`, :1435 in
`?SetNumSeaZones@TOcean`). The allocation shapes are already right: `?SetNumSeaZones` is
**EXACT (337/337, closed round 29)** and uocean's round-28 notes record the target's
vector-new form (`count*19*4+4` bytes, 0x4c stride, cookie, eh-array ctor iterator with
the `??0TZone` thunk 0x4038aa → 0x5ab9b0) as CLEARED. The open member `??0TZone@@QAE@XZ`
(96/156, built 223/tgt 225) is the **ctor BODY**, already probed six times in round 28 —
not an idiom lane. `?ReadFrom@TOcean`'s residual (22/640) is transcription, not the
allocation shape. **No action.**

## Part E — twin pattern: implicit-dtor cases (Round 11 rule)

The corpus-wide evidence sweep found **exactly ONE non-exact `??1` member in all 70
prefixes**: `??1CIncludeView@@MAE@XZ` (incv) — obj 106/108 (2 differing bytes), linked
differing 20 (fd 3), **built 144 = target 144**, window 0x495f70–0x496000. Its source
dtor (IncludeView.cpp:45) does real direct work (DisableMacElements / field40_->Free() /
EnableMacElements) — the push-first user-dtor family that the Round-11 corpus rule says
is CORRECT for dtors with direct `operator delete`-class work. Both sides agree on the
144-byte shape; the residual is a 2-byte encoding detail plus relocation-value bytes.
**Verdict: NOT an implicit-dtor case; there are no implicit-dtor lanes anywhere in the
corpus.** (The rule's clean bill is itself worth noting: every other dtor-family member
in 70 modules is exact.)

## Part F — vtable-prefix audit (CObject = 5 slots)

- The 5-slot CObject prefix is assumed consistently everywhere it matters; udip's
  decls.h:163 even names the five slots. No module was found implying a 3- or 4-slot
  prefix (the udip p0 mistake does not recur anywhere).
- **FLAG — usoundplayer/src/decls.h:44-54**: the module declares a LOCAL stand-in
  `class CObject` whose virtual order is `~CObject` **first** (slot 0), then
  GetRuntimeClass — the reverse of MFC's real order (GetRuntimeClass slot 0, dtor slot 1,
  per udip R15). Every CObject-family virtual call displacement in that module is
  shifted by one slot relative to MFC truth. The module is COMPLETE (16/16), so no
  compared window exposes it today — but any future window added to usoundplayer must
  not inherit this stand-in's numbering. Same file also hand-declares
  `DECLARE_DYNAMIC`/`GetRuntimeClass` macros — a self-contained MFC emulation, not a
  nafxcw link.
- **NOTE — own-virtual-count calibration split**: 25 modules annotate the game root as
  "MFC CObject + 6 virtuals" (TObject slots 0..5, framework virtuals start at 6), while
  **umission (decls.h:33) and mcappcommand (decls.h:18) use "+5"** (framework virtuals
  start at 5; e.g. umission numbers `TMission::WriteTo` as slot 5). Each module is
  internally consistent and both split-variants have exact members calling high slots,
  so neither is provably wrong in isolation — but the SAME game class carries different
  slot numbers in the two families. When porting a slot number or a call displacement
  between modules, re-derive it from the receiving module's own numbering; never copy a
  `+0x..` displacement across the split.

## Ranked recommended lanes (highest-probability closure first)

1. **ucdl — re-derive `TPageTab : public TPicture {}`** (Part B). Sites: 2, both in
   `?TurnToPage@TCityProductionView@@QAEXW4eCityPage@1@@Z`, target 0x4dfea0–0x4e02e5
   (1093 B), obj 143/909, linked differing 926, built 1059/1093 (34 short). Defect set
   enumerated byte-level (callee symbol, EH state-store form, p-home slot, p register
   roles). The member has held at 143/909 since round 4 behind the prologue wall; this is
   the corpus's only untried mechanism with both sides' bytes already in hand. Expect the
   class change to fix ≥4 byte-shape defects per site and possibly to flip the prologue
   allocation (probe `int pg`/named-local forms again afterwards). One round, canonical
   flags, throwaway tags.
2. **umsn — reconcile `TScatteredShipsMission`** (Part C). Site: `?CreateMission`, target
   0x574960–0x574cb6 (854 B), obj 619/707, linked differing 195 (fd 10), built 851/854.
   First reconcile the base-order/emulation contradiction (declared `TZoneObj` first vs
   the `this-0x40` hack that presumes `TZoneObj` at +0x40), then diff our 0x40-byte site
   against the target's bare-inline site 0x574bb1 (13 inline stores, vtable 0x704cb0,
   no ctor call). Medium probability; the 3-byte linked deficit and the fd-10 divergence
   may both be downstream of the layout question.
3. **No twin-dtor lanes exist** (Part E) — do not spend on `??1` members.
4. **Tool/config follow-ups for the main session (no lane needed):** usoundplayer's
   dtor-first CObject stand-in (Part F) — leave as-is but annotate, since the module is
   complete; the "+5 vs +6" slot-calibration split — add one sentence to the corpus rules
   ("slot numbers are module-local; never port displacements between the two families").

## Counter-examples (already correct — do not touch)

- `uunit TSpecUnit` (standalone, 8 virtuals): `?ICivUnit` object-EXACT 185/185, 240=240 —
  the target's `TSpecUnit` ctor is inline; standalone declaration is faithful.
- `wam TAssetMgr`: site in the harness TU, member exact.
- `uturnsummary TTurnSummaryPager`: module complete 16/16.
- udip itself post-R15 (`TDiploWarList : public CPtrArray`) and the 166 framework-rooted
  sites (e.g. uavy/ubrv/upageview `TLongintList : public CObject`, utrd/umin
  `TDealList`/`TSortedByRelationshipList : public TSortedPtrList`, uocn `TZone : TObject`).
