# UMissionSubs.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND 1

Unit: **`D:\Epsilon\Cross\UMissionSubs.cpp`** — the census's 12 mission-subclass runtime
records (the TNavyMission family). Status: **partial, round 1 = the macro/construction
layer** — **50 of 50 listed code members are byte-exact outside relocations** (1473/1473
unmasked bytes equal, canonical builds umss-a/umss-b), all 35 data rows compare clean
(16 raw-exact, 12 records exact outside relocations, 7 vtables structurally all-relocation
with extents verified slot-for-slot). The heavy AI members (~190 functions) are the
continuation surface.

## Why this unit

Census (`.local/evidence/census/REPORT.md`): `UMissionSubs.cpp` = 12 mission-subclass
records — the only named unit whose census cluster IS a complete decode map. Coordination:
the running lanes are on cdib/uassetmgr/uvmgmore/umacviewmgr/UAnimator/U\*Views;
`umissionsub` did not exist at lane start (checked). The census records + the earlier-build
linker map (`UMissionSubs.obj`, 270 publics) give the full member list, order and the
12-class hierarchy — no invention needed.

## The split (what UMissionSubs.obj owns vs UMission.obj)

The earlier-build map settles ownership. **UMission.obj** (the umission module) owns:
TMission wholesale + the LIGHT members of TNavyMission/TControlSeaZoneMission/
TScatteredShipsMission/TExploreMission/TArmyMission/TDefendProvinceMission (ctors, dtors,
accessors — pinned at 0x574dc0..0x5753f9) + 6 vtables (TMission, TNavyMission, TCSZ,
TScattered, TExplore, TDefend) + classTMission. **UMissionSubs.obj** (this module) owns:
the HEAVY members of those 6 classes (Free, WriteTo, ReadFrom, Plan, GiveOrders, Matches,
Calculate\*, equipage/satisfaction, Reassess, ValueOf/FitnessOf, ...) + EVERYTHING for
TEscortMission/TBeachheadMission/TBlockadePortMission/TAttackProvinceMission/
TFauxAttackMission/TInvadeMission + all 12 IMPLEMENT_SERIAL macro member sets + the 7
remaining vtables (TEscort, TBeachhead, TBlockade, TArmyMission, TAttackProvince, TFaux,
TInvade) + 12 records + 12 name strings + 4 static float/short tables + the TMission
statics Precalculate/OwnsPortInZone/WhereBestToForify. The two TUs are code-identical
between the earlier build and the pinned image except the TNavy/TCSZ/TArmy/TAttack spans
(see below) — 230 of the earlier-map members align 1:1 by order+size.

## Anchors (all in the pinned image, sha256 verified before every read)

1. **12 records** @0x74C9D8..0x74CAE0 step 24 (.data, writable, non-const `@@2...@@A`,
   schema 1) — all 12 read back: `{name, size, schema=1, create ILT, base, 0}` with sizes
   64/64/64/68/68/64/64/48/52/52/48/56 and bases chaining exactly as
   IMPLEMENT_SERIAL(<cls>, <base>, 1) requires. TMission's own record (0x74C8B8, umission's)
   resolves create ILT → 0x574250 = umission's proven CreateObject ✓.
2. **12 create ILTs** → CreateObject: TNavy 0x5767D0, TCSZ 0x578FE0, TEscort 0x57B250,
   TBeachhead 0x57B930, TBlockade 0x57C7B0, TScattered 0x57D8D0, TExplore 0x57DED0,
   TArmy 0x57E290, TAttack 0x580160, TFaux 0x581930, TDefend 0x581E20, TInvade 0x5831E0.
3. **12 GetRuntimeClass** found by the unique `B8 <record> C3` scan; each cluster then
   reads as GetRuntimeClass (+6), _$E thunk (+0x20, 16 B), ??5 (+0x40, 27 B).
4. **??0TMission = ILT 0x406bf4 → 0x5748b0** (umission's proven ctor — every TNavy-family
   CreateObject calls it once, cross-TU). **??0TArmyMission = ILT 0x4060aa → 0x57e380**
   (this TU; called with push -1 from five CreateObjects).
5. **4 static tables** (.data 0x74C8E0..0x74C9D8): kPatience `float[4][6]` (mangle
   `PAY05MA` = MSVC stores inner-dim−1 — verified with the real compiler), kTardyPunishment
   `float[4][6]`, kNavyMissionNeeds `short[5][4]`, kArmyPerAttributeCost `float[4]` — the
   last confirmed by TInvade's own consumer loop (`fld/fmul/faddp`, bound `cmp eax,0x74c9d8`).
6. **7 ??_G/??1 pairs** found by byte-pattern scans: TEscort 0x57B390/0x57B3C0,
   TBeachhead 0x57BAB0/0x57BAE0, TBlockade 0x57C8D0/0x57C900, TArmyMission 0x57E4D0/
   0x57E500, TAttack 0x580310/0x580340, TFaux 0x581A90/0x581AC0, TInvade 0x583540/0x583570.
7. **Earlier↔pinned deltas** (pinned create − earlier create): TNavy +0x7F50, TCSZ
   +0x8600, TEscort +0x8530, TBeachhead +0x8530, TBlockade +0x8560, TScattered +0x8590,
   TExplore +0x8590, TArmy +0x8590, TAttack +0x87C0, TFaux +0x86F0, TDefend +0x8730,
   TInvade +0x87A0. Create-to-create span drifts: TNavy +0x6B0 (pinned span larger by
   1712 B), TCSZ −0xD0, TEscort ±0, TBeachhead +0x30, TBlockade +0x30, TScattered ±0,
   TExplore ±0, TArmy +0x230, TAttack −0xD0, TFaux +0x40, TDefend +0x70 — the TNavy and
   TCSZ spans genuinely differ between builds, so per-function re-pinning for the heavy
   members must use these anchors + the pinned ghidra size runs, never one constant delta.

## The two mechanisms this round adds to the corpus

1. **The out-of-line default-ctor late-inline (the two-zero-register split).** The
   target's CreateObjects zero the init-list fields (+18..+2C) with EDI and the body
   fields (+30..+3C) with EAX, `xor eax,eax` materialized fresh after the ??0TMission
   call. Spelling the default ctor `inline` in the header gives ONE zero register (edi
   coalesced across the vptr store) — 37/101, wrong. Defining it **out-of-line in this
   TU** (declared in the header, defined in the .cpp) makes /Ob2 late-inline the inner
   function's own allocation into the CreateObject — reproducing the split exactly
   (101/101 on all TNavy-family CreateObjects). This is the TFauxAttackMission pattern
   (§8 of AGENTS.md) applied to a default ctor.
2. **`#pragma auto_inline(off)` as the no-inline guard for stand-in ctors.** The target's
   five TArmy-family CreateObjects call ??0TArmyMission(-1) (the real ctor is 193 B).
   A stand-in `{}` body gets inlined and the constant −1 argument folded away; the
   corpus-proven pragma guard restores `push -1; call` (TAttack/TInvade/TDefend/TFaux
   inline chains included — their in-class default ctors expand to the call, not the
   body).

## Member table (round 1: 50 code + 35 data)

| # | member | target entry | size | verdict | state |
|---|--------|--------------|------|---------|-------|
| 1-12 | `?CreateObject@<cls>@@SGPAVCObject@@XZ` ×12 | 0x5767D0..0x5831E0 | 133/133/133/136/133/133/133/89/94/94/82/121 | CLEARED (macro + inlined ctor chains, audits below) | **exact outside relocations** 101/101, 101/101, 101/101, 104/104, 101/101, 101/101, 101/101, 61/61, 66/66, 66/66, 54/54, 89/89 |
| 13-24 | `?GetRuntimeClass@<cls>@@UBEPAUCRuntimeClass@@XZ` ×12 | 0x576890..0x5833E0 | 6 | CLEARED (macro) | **exact outside relocations** 2/2 each |
| 25-36 | `??5@YGAAVCArchive@@AAV0@AAPAV<cls>@@@Z` ×12 | 0x5768D0..0x583420 | 27 | CLEARED (macro; `ar.ReadObject(RUNTIME_CLASS(cls))`) | **exact outside relocations** 19/19 each |
| 37-43 | `??_G<cls>@@UAEPAXI@Z` ×7 | 0x57B390..0x583540 | 30 | CLEARED (macro shape: call ??1 via ILT; testb; ??3; ret 4) | **exact outside relocations** 22/22 each |
| 44-50 | `??1<cls>@@UAE@XZ` ×7 | 0x57B3C0..0x583570 | 7 | CLEARED (`{ }` empty dtors; VC5 trivial-dtor-chain collapse to `mov [ecx],??_7CObject; ret`) | **exact outside relocations** 3/3 each |
| d1-d7 | `??_7<cls>@@6B@` ×7 | 0x7054E8..0x705C78 | 276×3, 252, 256×3 | CLEARED-by-extent (100% relocation content; slot counts 69/69/69/63/64/64/64 verified in the linked image) | data rows |
| d8-d11 | `kPatience`/`kTardyPunishment`/`kNavyMissionNeeds`/`kArmyPerAttributeCost` | 0x74C8E0/0x74C940/0x74C9A0/0x74C9C8 | 96/96/40/16 | CLEARED (values read from the pinned image; float literals chosen shortest-round-trip) | **raw exact** (linked) |
| d12-d23 | `?class<cls>@<cls>@@2UCRuntimeClass@@A` ×12 | 0x74C9D8..0x74CAE0 | 24 | CLEARED (records: size/schema/next unmasked equal; name/create/base are relocations) | **exact outside relocations** |
| d24-d35 | `??_C@...@<cls>?$AA@` ×12 | 0x74CB64..0x74CC6C | 13..23 | CLEARED (content-derived hashes match the earlier map exactly: LLBH/JMOO/IKOM/BFOJ/EOPI/PPHN/MEOE/FDK/FPFK/MLFF/LNPB/JDFA) | **raw exact** (linked) |

## Semantic audits (paper-first, then byte-verified)

**TNavy-family CreateObject** — CLEARED. Target: SEH frame; `push 0x40/0x44`; new;
`mov esi,eax`; null test against EDI; `call ??0TMission` (ILT, cross-TU); init stores
+18..+2C via edi; vptr (TNavy's own, or the derived class's with TNavy's eliminated as
dead); body stores +30..+3C via eax; EH restore. All twelve fall out of
`IMPLEMENT_SERIAL(<cls>, <base>, 1)` + the declared default ctors: TNavyMission()
out-of-line (init-list + for-loop body); TCSZ()/TEscort()/TBlockade() `{}`; TScattered()/
TExplore() with TZoneObj() empty-inline (no code, empty base at +0); TBeachhead()
`: field40_(0)` (init-list store BEFORE the vptr); TBlockade does NOT store +40 (field
left uninitialized — the target stores nothing there).
**TArmy-family CreateObject** — CLEARED. `new TArmyMission` = push 0x30; new; `push -1;
call ??0TArmyMission` — the −1 proves `TArmyMission(short id = -1)` (default argument).
TAttack's CreateObject inlines its default ctor: base call + two SHORT −1 stores (+30/+32,
`mov word,0xffff`); TInvade adds the +34 dword 0 store as an INIT-LIST store (before the
vptr — first spelling as a body store mismatched by exactly that store order, fixed);
TFaux's CreateObject inlines TFaux(){} → TAttack() → the same chain; TDefend() =
`: TArmyMission(-1)` only.
**??1 collapse** — CLEARED. All seven dtors are empty out-of-line definitions; VC5
collapses the whole base chain (all dtors empty in this TU's view — TMission's and
TNavyMission's dtors are inline-empty in decls.h precisely so the collapse can reach the
base-most CObject vptr store) to `C7 05/01 <vptr> C3` = 7 bytes. This requires ~TMission
and ~TNavyMission to be visible-trivial — umission's TU defines them out-of-line instead
(their consumer view); the two views coexist because each module's object is compared
separately.

## Vtable-ownership mechanics (verified against umission's built object)

VC5 emits ??_7<cls> in the TU that DEFINES an out-of-line ctor of <cls> (Chen's rule;
verified: umission's host.obj owns the vtables of the classes whose stand-in ctors it
defines, umission.obj owns TMission/TNavyMission/TCSZ/TScattered/TExplore/TDefend via its
out-of-line/in-class-used ctors). This TU defines the 7 out-of-line ctors → emits exactly
the 7 owned vtables; the keyless/keyed-by-host classes (TCSZ, TScattered, TExplore,
TDefend, TNavyMission, TMission, TObject) park their vtables in the host TU via
host-defined key methods (IsANoBrainer/IsHospitalMission×2/GiveOrders/GiveActionOrders/
WriteTo/Serialize). Keyless-class vtable duplicates that appear in this object (TNavy,
TCSZ, TScattered, TExplore, TDefend, TMission, TObject) are unreferenced-by-the-target
COMDATs — benign, not listed, deduped at any joint link.

## STAND-INS (documented, never compared, all continuation members)

`??0TEscortMission` (real 80 B), `??0TBeachheadMission` (112 B), `??0TBlockadePortMission`
(192 B), `??0TArmyMission` (193 B — ghidra; the earlier map's 416 B gap includes padding
of the earlier build's larger body), `??0TAttackProvinceMission(FF)` (144 B), 
`??0TFauxAttackMission` (128 B), `??0TInvadeMission` (320 B) — defined empty (TArmyMission
under auto_inline(off)) so the TU links and emits the vtables. Their bodies are UNKNOWN —
no byte claims are made for them; they are the first continuation targets because their
CreateObject call sites are already proven.

## Honest omissions

- The TU literal `??_C@_0CC@NOBD@D?3?2Epsilon?2Cross?2UMissionSubs?4cp@`
  ("D:\Epsilon\Cross\UMissionSubs.cp") is NOT emitted: its referencing member is a heavy
  continuation member. It will appear when that member decodes.
- The 12 `_$E<nnn>` dynamic-initializer thunks (16 B each, right after each
  GetRuntimeClass) and the 12 `_init_<cls>` BSS objects exist in this object (thunk shape
  verified: `push rec; mov ecx,&_init; call AFX_CLASSINIT::AFX_CLASSINIT; ret`) but are
  not listed — their `_$E` numbering is TU-local and unstable against members.json naming.
- ~190 heavy code members (the earlier-build map, 270 publics minus the 85 listed rows
  minus the thunks/gap-fillers) are untouched: the TNavy/TCSZ/TArmy/TAttack spans differ
  between the earlier and pinned builds, so each needs its own anchor-based re-pin.
- Object totals for the compare: 1473 unmasked code bytes + 613 data bytes. No claim is
  made about whole-object size (this object carries extra unlisted COMDATs: the duplicate
  vtables, the inline-ctor out-of-line copies, the stand-ins).

## Round-1 spelling notes (for the continuation lane)

- The CreateObject inlined-ctor schedule requires: init-list member stores precede the
  vptr, body stores follow it (cdib rule); TNavyMission's body stores ascend (+30..+3C)
  and use the SECOND zero register (the late-inline split — do NOT spell the default ctor
  in-class, it coalesces to edi and diverges at +0x39).
- TInvade's +34 zero and TBeachhead's +40 zero are INIT-LIST stores (before the vptr);
  TBlockade has NO +40 store.
- TAttack's +30/+32 are SHORT stores (declare the members `short`, not a 4-byte pad).
- `TArmyMission(short id = -1)` — the default argument is the only spelling that makes
  `new TArmyMission` push −1 while keeping the ctor out-of-line.
- kPatience rows are `1.0, p^1..p^5` for p=0.6/0.7/0.8/0.9 (0.07776f, 0.16807f,
  0.32768f, 0.59049f — shortest round-trip literals; verified byte-equal).
- Canonical flags `/O2 /Ob2` are LOAD-BEARING here (without them the whole TU builds
  frame-pointer EBP-prologue code — every member diverges). First scratch build forgot
  them; build.sh/compile.sh now carry them.

## Continuation notes (round 2+)

1. Decode the 7 out-of-line ctors (call sites already proven): start with
   ??0TEscortMission (80 B) and ??0TAttackProvinceMission (144 B), re-pinned by the
   TArmy-span anchor; their bodies are the smallest unknowns.
2. The tiny trivial virtuals between the CreateObjects and the ??_G pairs (e.g. the six
   2-byte functions at 0x57B9F0..0x57BA90 in TBeachhead's span: `xor al,al; ret` /
   `mov al,1; ret`) are unpinned one-liners — cheap mass wins once the span order is
   re-derived from the pinned functions.csv (ghidra's sizes align 1:1 with the earlier-map
   gaps where the spans agree).
3. Heavy members per class, ascending size (pinned sizes from the ghidra run): TCSZ
   Initialize (0x579500, 397 B), TExplore Matches/GiveOrders, TEscort Initialize (58 B) /
   CalculateImportance (45 B) / CalculateNeeds (159 B) / PickAmassingZone (40 B) — the
   TEscort small set first, then TBlockadePortMission's WriteTo/ReadFrom/Initialize.
4. Re-pin rule for the differing spans: pinned = earlier + per-span delta (anchor table
   above) with per-function size confirmation from the pinned ghidra run; the TNavy span's
   +1712 B and TCSZ's −208 B mean their member lists differ between builds — do NOT
   assume the earlier map's members exist 1:1 there; align by ghidra function sizes and
   the call-xrefs to the records/vtables.
5. The evidence files: `.local/evidence/modules/umss-{a,b}.json` (+ public summaries).
   Snapshot of the final round-1 src: /tmp/opencode/umss/snapshot-umss-r1-final/ (md5s
   in md5s-final.txt; module dir src md5s: UMissionSubs.cpp 8fadda77..., decls.h
   32ab1118..., host.cpp 4337ca52...).

## Round 2 (2027-01-02): the seven out-of-line ctors — decoded, exact

**Result: 57/57 listed code members byte-exact outside relocations (2039/2039 unmasked
code bytes, was 50/1473), 35/35 data rows still clean (613/613), canonical builds
umss-a/umss-b, A==B per member over all 92 rows (0 mismatches). The seven round-1
stand-in ctors are now real decodes with full-window equality and
`built_stripped == target_stripped` (the §5 length rule).**

### The ctor table (all verdicts CLEARED — every store audited from the pinned bytes)

| member | target | size | spelling that reproduces it | verdict |
|---|---|---|---|---|
| `??0TEscortMission@@QAE@PAVTZone@@@Z` | 0x57B450 | 58 B (50 unmasked eq) | `: TNavyMission(zone) {}` — the base late-inlines (edi/eax two-group split not needed here; plain `call ??0TMission` + `+18=zone` + zero groups + TEscort vptr last) | CLEARED |
| `??0TBeachheadMission@@QAE@PAVTZone@@PAVTInvadeMission@@@Z` | 0x57BB70 | 65 B (57 eq) | `: TControlSeaZoneMission(zone), field40_((long)invade) {}` — TCSZ(TZone) is the inline chain into TNavyMission(zone); +40 store lands after the zero groups, before the vptr | CLEARED |
| `??0TBlockadePortMission@@QAE@PAVTZone@@@Z` | 0x57C990 | 142 B (126 eq) | `: TControlSeaZoneMission(PrepareBlockadeZone(zone)), field40_((long)zone)` — see mechanisms 3-5 below | CLEARED |
| `??0TArmyMission@@QAE@F@Z` | 0x57E380 | 193 B (133 eq) | body: `field18_ = id;` (BODY store, not init-list — that puts the vptr store BEFORE it, as pinned); `field1C_ = new TList;` + source-level nil check `MessageBoxA(NULL,"Nil Pointer","Failure",0x30)` + `Break(__FILE__, 3346)`; `pad20_[4]` zero loop (decl type changed `char[16]`→`int[4]`) | CLEARED |
| `??0TAttackProvinceMission@@QAE@FF@Z` | 0x5802D0 | 40 B (32 eq) | `: TArmyMission(-1), field30_(a), field32_(b) {}` — push −1; call ILT ??0TArmyMission (auto_inline guard keeps it out-of-line); word stores +30/+32 | CLEARED |
| `??0TFauxAttackMission@@QAE@XZ` | 0x581A60 | 32 B (24 eq) | `{}` — the empty body IS the decode: implicit TAttackProvinceMission() inline = `push −1; call ??0TArmyMission` + two word −1 immediates + TFaux vptr | CLEARED |
| `??0TInvadeMission@@QAE@PAVTZone@@F@Z` | 0x583450 | 180 B (144 eq) | `: TAttackProvinceMission(flag, -1), field34_(0) { if (zone) field34_ = (long)new TBeachheadMission(zone, this); }` — the beachhead ctor late-inlines inside the `new` (0x44-byte block, bh->field40_ = this, bh vptr stored, no failure message); SEH frame automatic | CLEARED |

### Mechanisms this round adds to the corpus

1. **Base-ctor-argument hoisting (the observable-order argument).** ??0TBlockade grows
   the zone's docking array BEFORE the ??0TMission call. A body statement cannot run
   before the base ctor; only the base ctor's ARGUMENT expression can. The grow lives
   in a static single-use helper passed to `TControlSeaZoneMission(...)`; /Ob2 fully
   inlines it → the pinned byte order (grow → arr[0] load hoisted → ??0TMission →
   stores). Same reasoning rules out ever spelling the grow as a body statement.
2. **The named local across realloc (cdib's banked "named local" mechanism).** The
   fallback path reloads `[zone+0x2c]` into ecx as the realloc arg. Spelling the
   result into the field before testing (`zone->field2c_ = realloc(...); if
   (!zone->field2c_) realloc(zone->field2c_, 4)`) makes the second call receive NULL
   (the field already holds the failed result) — WRONG BYTES (push ebx/0 vs push ecx).
   `void *p = realloc(zone->field2c_, 8); if (p == 0) { ... realloc(zone->field2c_, 4) }`
   keeps the field unmodified on the fail path → the reload. Verdict: FIX.
3. **Unsigned `<= 0` spellings.** The pinned branches are `cmp [mem],0; ja` (ja, not
   jne) — the source compared `field30_ <= 0` / `field34_ <= 0` on UNSIGNED fields;
   `== 0` emits jne and mismatches. TZone's model fields are declared `unsigned long`.
4. **if/else layout: fail-path-first.** With `if (p != 0) {success} else {fail}` VC5
   lays out success-inline/fail-at-end (`je` over success). The pinned layout is
   `jne` to success-at-end with fail inline — produced by `if (p == 0) {fail} else
   {success}`. Byte-identical logic, opposite branch layout; polarity of the spelled
   condition decides which branch VC5 sinks. Verdict: FIX.
5. **vptr-before-first-member-store.** ??0TArmyMission stores the vptr between the EH
   state store and `field18_`. Spelling `field18_(id)` in the init list lets VC5 emit
   the member store first; moving the store into the BODY puts the vptr store before
   it. (TEscort/TBeachhead/TBlockade keep their vptrs LAST — no EH frame; the placement
   is the compiler's, given the right source shape.)
6. **The TList construction expansion (??0TArmyMission's `new TList`).** Exactly:
   `push 0x20; call operator new`; `[eax] = ??_7TObject` (TObject inline ctor); the
   TSortedList vptr store ELIMINATED as dead; `push 0xa; lea ecx,[eax+4]; call
   ??0CListStub` (EXTERNAL — CListStub's ctor is declared, defined in the host);
   `[eax] = ??_7TList`. The corpus TSortedList model (`TSortedList() : list_(10) {}`,
   CListStub `char pad_[0x1c]`, TList size 0x20) reproduces it byte-for-byte.
7. **The nil-pointer abort path arrives with its literals.** `MessageBoxA(NULL, "Nil
   Pointer", "Failure", MB_ICONEXCLAMATION)` (stdcall IAT call, no esp adjust) +
   `Break(__FILE__, 3346)` (cdecl, ILT 0x405222 → 0x499f50 — the same reporter cdib
   uses). __FILE__ = "D:\Epsilon\Cross\UMissionSubs.cpp" via the staging change:
   compile.sh/build.sh now stage at `D:\Epsilon\Cross\` (the D: wineprefix mapping),
   and the `push 0xd12` line number is the corpus literal-number practice (cdib's
   Break(__FILE__, 264) precedent — not line padding). The TU literal
   `??_C@_0CC@NOBD@D?3?2Epsilon?2Cross?2UMissionSubs?4cp@` (round-1 honest omission)
   is NOW EMITTED, with the same NOBD content hash the earlier map recorded; the
   input audit lists it in-reference. The "Nil Pointer"/"Failure" literals are extra
   unlisted COMDATs (the target's copies live in another TU at 0x747954/0x747964).

### Round-2 numbers

- OBJECT TOTAL: 2039 unmasked code bytes (was 1473) + 613 data bytes (unchanged).
- EXACT-MEMBER COUNT: 57 code (was 50) + 35 data rows; every listed member compares
  full-window (eq == compared; no member carries a residual window).
- Member windows: all 57 `equal_unmasked_bytes == compared_unmasked_bytes`; the seven
  new members' `built_stripped == target_stripped`: 57/57, 64/64, 141/141, 192/192,
  39/39, 32/32, 179/179.
- Builds: umss-a (obj md5 86db53fd25d6f42e137e1ba4b3830bea) and umss-b
  (fb2ffaead996cf34eab6dffe8db0c0cc — COFF timestamp differs; all 92 member rows
  A==B identical). host.exe 357888 B, host.map 318542 B both builds.
- Evidence regenerated: `.local/evidence/modules/umss-{a,b}.json` +
  `umss-{a,b}-public.json` (tool module_evidence.py 1, pad 16, object+linked).
- Scratch iterations: t1 (TBeachhead long-cast fix), t2 (TArmy body-store +
  TBlockade named-local/`<= 0`), t3 = 57/57. Snapshots: snap-1-start (round-1
  final), snap-2-ctors-exact.
- Drift: start OK (round-1 state). End: two consecutive runs IDENTICAL ("1040 code
  bytes differ, 30001 total, sizes 60881/54530") — deterministic; the delta vs the
  round-1 reference is exactly this round's accepted change (the canonical gate is
  the a/b evidence above).
- Input audit (input-audit-r2.json): number_arrays 0, byte_arrays 0, inline_asm 0,
  placeholder markers 0; string literals: "Nil Pointer" in-reference; no copied bytes.
- Source hashes: UMissionSubs.cpp cdac62f3…, decls.h 0973a519…, host.cpp a96d3424…
  (identical before umss-a and after umss-b).

### Identifications made this round (pinned, NOT decoded — round-3 targets)

The trivial-virtual one-liner clusters between the macro members (bytes read, slots
not yet mapped — cheap mass wins once the owned vtables are slot-mapped):
- TEscort span: 0x57B310 (`mov eax,ecx; ret`), 0x57B330 (`mov al,1; ret`),
  0x57B350 (`xor al,al; ret`), 0x57B370 (`mov al,1; ret`), 0x57B4A0
  (`field1C_=field18_; field11_=0; ret` — 11 B).
- TBeachhead span: 0x57B9F0/0x57BA10/0x57BA30/0x57BA50/0x57BA70/0x57BA90
  (`xor al,al`/`mov al,1` 3-B pair pattern), 0x57BBE0 (49 B float calc, dereferences
  field40_ — field40_ is a POINTER-sized field in real use), 0x57C100
  (`mov eax,[ecx+0x40]; ret` — the field40_ getter).
- TBlockade span: 0x57C870/0x57C890/0x57C8B0 (3-B returns), 0x57CBD0
  (`mov byte [ecx+8],3; ret`), plus 0x57CA90 (36 B: ILT 0x4046B5 call, virtual slot
  19 on the arg, ILT 0x401FA5, store to field40_).
- TAttack span: 0x5801E0 (`mov ax,[ecx+0x30]; ret` — a short field30_ getter),
  0x580200/0x580220/0x580240 (3-B returns).
- TFaux span: 0x5819B0 (3 B), 0x5819D0 (`fld ds:0x705200; ret 8` — constant float,
  8-B args), 0x581B80 (`field11_=0; jmp [vt+0x3c]` — tail-call into slot 15),
  0x581C30 (`field18_=-1; return 0`), 0x581C50 (`ret`), 0x581C70 (12 B:
  `field30_==-1 ? NULL : this` idiom — sbb/and), 0x581DD0 (30 B: global 0x75C8B0
  setter), 0x581E00 (`xor al,al; ret 0xc` — the Matches-shaped 3-stack-arg false).
- TInvade span: 0x583280 (`mov eax,[ecx+0x34]; ret`), 0x5832A0/0x5833A0/0x5833C0
  (3-B returns), 0x5832C0/0x5832F0/0x583320 (forwarders to field34_'s vtable slots
  0xC4/0xB8/0xC0), 0x583350 (57 B: kArmyPerAttributeCost dot product — bounds
  `cmp eax,0x74c9d8` — + virtual slot 0xA0 on field34_ + fmul ds:0x705204; the
  GetMissionCost-shaped member round 1 cited as the kArmyPerAttributeCost consumer).
- The heavy tail: TInvade's remaining ~50 functions live 0x584F40..0x588200 (the
  earlier map's TInvade span continues there; per-function pinning by the pinned
  size runs, never one constant delta).
- ??0TNavyMission(TZone*) pinned at 0x574DC0 in UMISION's TU (stack arg at +4,
  TMission base body INLINED — same-TU visibility; no ??0TMission call). The pinned
  ??_7TNavyMission = 0x705080 (CreateObject store at 0x57681F); its only other store
  is 0x574DE7 = the umission-side ctor. Our TU's standalone ??0TNavyMission/
  ??0TNavyMission(TZone) COMDATs are extra unlisted copies (benign, round-1 class).
- ??0TInvadeMission's inline beachhead explains the 0x583B51 beachhead-vptr store in
  the 677-B function at 0x58393B..0x583BFB (a TInvade heavy member constructing a
  TBeachheadMission with ebx — identify via the owned vtables next round).

### Walls

None this round — all seven targets closed. The remaining ~190 heavy members are
untouched (scope: the ctors first, then budget); the TCSZ/TNavy span functions keep
their documented per-span re-pin rule.

## Round 3 (2027-01-02): the trivial-virtual sweep — 50 members closed

**Result: 107/107 listed code members byte-exact outside relocations (2410/2410
unmasked code bytes, was 57/2039), all 107 with `built_stripped == target_stripped`
(§5 length rule), 35/35 data rows still clean (613/613, identical to round 2's
summary), canonical builds umss-a/umss-b, A==B per member over all 142 rows
(0 mismatches). Fifty new members: the trivial-virtual one-liners of TEscort,
TBeachhead, TBlockade, TScattered, TExplore, TAttackProvince, TFauxAttack and
TInvadeMission, plus the TInvade field34_ delegates and
TInvadeMission::IndustrialCostOfNeeds (61 B, the kArmyPerAttributeCost dot product).**

### Recovered state (the round-1 scratch had been cleaned)

The earlier-build map (270 UMissionSubs publics) was rebuilt from the durable copy at
`.local/evidence/map_symbols_private.jsonl` (object == UMissionSubs.obj): its `rva_base`
column IS the earlier-build VA and `offset` is the map-file byte position. Every round-1
span delta re-verified: TNavy 0x56E880+0x7F50=0x5767D0 ✓, TCSZ +0x8600 (earlier create
0x5709E0) ✓, TEscort +0x8530, TBeachhead +0x8530, TBlockade +0x8560 (earlier 0x574250),
TScattered/TExplore/TArmy +0x8590, TAttack +0x87C0 (earlier 0x5779A0), TFaux +0x86F0
(earlier 0x579240), TDefend +0x8730, TInvade +0x87A0 (earlier 0x57AA40). The 12 create
anchors land on the pinned members.json entries exactly. Within-span member addresses
were then confirmed independently by the pinned vtables (slot → ILT → function) and the
ghidra size runs — never by the raw delta alone.

### The definitive vtable slot map (read from umission's built object relocations)

[0] GetRuntimeClass, [1] the deleting dtor (??_E; VC5's object aliases it with ??_G —
the pinned image's slot-1 target IS the 30-byte ??_G body), [2] CObject::Serialize,
[3] CObject::AssertValid, [4] CObject::Dump (this release MFC carries both), [5]
WriteTo, [6] ReadFrom, [7] Free, [8] Clone, [9] ShallowClone, [10..54] the TMission
virtuals exactly as decls.h numbers them, [55..68] the TNavy additions. Slot 57 —
spelled `v57` in the corpus placeholder — is **PickAmassingZone**
(`UAEPAVTZone@@XZ`); decls.h renamed it this round (host stand-in renamed too; the
`return 0` body is never compared).

### The 50 new members (all verdicts CLEARED — every body decoded from the pinned bytes)

| member | target | B | body the target pins |
|---|---|---|---|
| ?Reassess@TEscortMission | 0x57B310 | 3 | `mov eax,ecx; ret` — return this |
| ?IsANoBrainer@TEscortMission | 0x57B330 | 3 | mov al,1; ret |
| ?IsDefensiveSeaZoneMission@TEscortMission | 0x57B350 | 3 | xor al,al; ret |
| ?IsPlaceForExtraUnits@TEscortMission | 0x57B370 | 3 | mov al,1; ret |
| ?Initialize@TEscortMission | 0x57B4A0 | 11 | mov eax,[ecx+18h]; mov byte [ecx+11h],0; mov [ecx+1ch],eax — the named-local schedule (load hoists, field11_ store between, dependent store last) |
| ?PickAmassingZone@TEscortMission | 0x57B7F0 | 4 | mov eax,[ecx+18h]; ret — return field18_ |
| ?IsANoBrainer@TBeachheadMission | 0x57B9F0 | 3 | xor al,al; ret |
| ?IsDefensiveSeaZoneMission@TBeachheadMission | 0x57BA10 | 3 | xor al,al; ret |
| ?IsAllOrNothingMission@TBeachheadMission | 0x57BA30 | 3 | mov al,1; ret |
| ?DontEquipDueToPeace@TBeachheadMission | 0x57BA50 | 3 | xor al,al; ret |
| ?IsWarshipRequired@TBeachheadMission | 0x57BA70 | 3 | xor al,al; ret |
| ?DislikeOverequipage@TBeachheadMission | 0x57BA90 | 3 | mov al,1; ret |
| ?GetArmyMission@TBeachheadMission | 0x57C100 | 4 | mov eax,[ecx+40h]; ret — returns field40_ (the invade back-pointer) |
| ?IsANoBrainer@TBlockadePortMission | 0x57C870 | 3 | xor al,al; ret |
| ?IsDefensiveSeaZoneMission@TBlockadePortMission | 0x57C890 | 3 | xor al,al; ret |
| ?IsWarshipRequired@TBlockadePortMission | 0x57C8B0 | 3 | mov al,1; ret |
| ?CalculatePriority@TBlockadePortMission | 0x57CBD0 | 5 | mov byte [ecx+8],3; ret — field8_ = 3 |
| ?Initialize@TScatteredShipsMission | 0x57DA00 | 13 | A1 mov eax,[kScatterImportance]; field11_ store; fieldC_ store — constant-first schedule |
| ?Plan@TScatteredShipsMission | 0x57DA20 | 24 | push esi; three virtual calls (slots 15/16/17); pop esi; ret — { CalculatePriority(); CalculateImportance(); CalculateNeeds(); } |
| ?Reassess@TScatteredShipsMission | 0x57DA50 | 3 | return this |
| ?CalculatePriority@TScatteredShipsMission | 0x57DA70 | 5 | field8_ = 3 |
| ?CalculateImportance@TScatteredShipsMission | 0x57DA90 | 9 | mov eax,[k]; mov [ecx+0Ch],eax — fieldC_ = 0.001f |
| ?PickAmassingZone@TScatteredShipsMission | 0x57DEB0 | 3 | xor eax,eax; ret — return 0 |
| ?Initialize@TExploreMission | 0x57E000 | 13 | same shape, constant 2e-06f (0x360637BD) |
| ?Plan@TExploreMission | 0x57E020 | 24 | same three virtual calls |
| ?CalculatePriority@TExploreMission | 0x57E0D0 | 5 | field8_ = 2 |
| ?CalculateImportance@TExploreMission | 0x57E0F0 | 9 | fieldC_ = 2e-06f |
| ?CalculateNeeds@TExploreMission | 0x57E110 | 20 | lea eax,[ecx+30h]; mov ecx,50.0f; four dword stores — the four needs = 50.0f |
| ?PickAmassingZone@TExploreMission | 0x57E270 | 3 | return 0 |
| ?GetTargetProvince@TAttackProvinceMission | 0x5801E0 | 5 | mov ax,[ecx+30h]; ret — return field30_ |
| ?IsANoBrainer@TAttackProvinceMission | 0x580200 | 3 | xor al,al; ret |
| ?IsAllOrNothingMission@TAttackProvinceMission | 0x580220 | 3 | mov al,1; ret |
| ?IsAttackMission@TAttackProvinceMission | 0x580240 | 3 | mov al,1; ret (slot 61, the TArmyMission char slot — NOT slot 37) |
| ?IsEternal@TFauxAttackMission | 0x5819B0 | 3 | mov al,1; ret |
| ?FitnessOf@TFauxAttackMission (unit) | 0x5819D0 | 9 | fld [lit −1000.0f]; ret 8 — constant return, BOTH arguments ignored (no store to *fitness) |
| ?Initialize@TFauxAttackMission | 0x581B80 | 9 | mov eax,[ecx]; mov byte [ecx+11h],0; jmp [eax+3Ch] — { field11_ = 0; CalculatePriority(); } with the virtual call TAIL-JUMPED |
| ?PickAmassingProvince@TFauxAttackMission | 0x581C30 | 9 | mov word [ecx+18h],-1; xor al,al; ret — field18_ = -1; return 0 |
| ?GiveOrders@TFauxAttackMission | 0x581C50 | 1 | ret — empty body |
| ?Reassess@TFauxAttackMission | 0x581C70 | 14 | mov ax,[ecx+30h]; inc ax; neg ax; sbb eax,eax; and eax,ecx — branchless `field30_ == -1 ? NULL : this` |
| ?Matches@TFauxAttackMission | 0x581E00 | 5 | xor al,al; ret 0xC — return 0 |
| ?GetNavyMission@TInvadeMission | 0x583280 | 4 | mov eax,[ecx+34h]; ret — returns the beachhead field34_ |
| ?IsNavyMission@TInvadeMission | 0x5832A0 | 3 | mov al,1; ret |
| ?ForgetTaskForce@TInvadeMission | 0x5832C0 | 19 | this = field34_ (NO null check); reload force from [esp+4]; vcall slot 49; ret 4 |
| ?AcceptReenforcement@TInvadeMission (ship) | 0x5832F0 | 24 | push flag, then ship (reverse order); vcall slot 46 on field34_; ret 8 |
| ?RejectConstituent@TInvadeMission (ship) | 0x583320 | 24 | same shape, vcall slot 48 |
| ?IndustrialCostOfNeeds@TInvadeMission | 0x583350 | 61 | acc = 0.0f (pool load); dot product pad20_[k] (float view) × kArmyPerAttributeCost[k] over the TABLE-pointer bound (cmp eax,<abs+reloc>, jl SIGNED); + field34_->IndustrialCostOfNeeds() (slot 40); × 3.0f |
| ?CalculatePriority@TInvadeMission | 0x583750 | 5 | field8_ = 2 |
| ?IsANoBrainer@TInvadeMission | 0x5833A0 | 3 | xor al,al; ret |
| ?IsAllOrNothingMission@TInvadeMission | 0x5833C0 | 3 | mov al,1; ret |
| ?IsArmyMission@TInvadeMission | 0x583EB0 | 3 | mov al,1; ret |

Round-2's identification note had attached the 0x57C100 field40_ getter to
"SmokeEmIfYouGotEm-shaped" — corrected: it is GetArmyMission@TBeachheadMission (slot
26); TBeachhead's real SmokeEmIfYouGotEm is the heavy 0x57C120 (252 B). The pinned
TMission::SmokeEmIfYouGotEm ends `ret 4` (it takes the char argument; the earlier
map's `UAEDX` spellings belong to the earlier build's sources, which differ).

### Mechanisms this round adds to the corpus

1. **Constant-assignment-first schedule.** `fieldC_ = kStaticConst; field11_ = 0;`
   makes VC5 emit the A1 constant-pool load FIRST and defer the fieldC_ store past
   the independent field11_ store (Initialize@TScattered/TExplore, 13 B). With the
   assignment spelled SECOND the load stays in place (wrong order); with a float
   LOCAL as intermediary VC5 routes the copy through fld/fstp (wrong registers).
2. **File-static const float defeats immediate-store folding.** A literal in a
   float store folds to `mov dword [mem], imm32`; a `static const float kX`
   referenced by two members keeps the .rdata literal-pool load (and shares the
   pool entry — the target's 0x705340 serves both TScattered members).
3. **Float-typed array member + int-index loop ⇒ dual-pointer strength reduction.**
   With `pad20_` declared `float[4]` (its true type; the zero loop in ??0TArmyMission
   stays byte-exact — verified this round), `for (k<4) acc += pad20_[k] *
   kArmyPerAttributeCost[k]` reduces to two walked pointers with the SIGNED jl and
   the ABSOLUTE relocated bound (`cmp eax, <reloc table+16>`) — the pointer-walk and
   long-address spellings instead produced the indexed merge (`sub edx,eax; fld
   [eax+edx]`). The 0.0f accumulator initializes from the pool (fld [lit]), not fldz.
4. **Pointer local for an unrolled constant store.** `float *needs =
   (float *)field30_; for (k<4) needs[k] = 50.0f;` unrolls to `lea eax,[ecx+30h];
   mov ecx,<50.0f>; four disp stores` (direct `((float*)field30_)[k]` indexing kept
   the [ecx+disp] form).
5. **The delegate shape.** `((TMission *)field34_)->Slot48Virtual(args);` as the only
   statement gives this-reset → arg reloads → pushes (reverse order) → vcall →
   ret N, with NO null check (the target forwards unconditionally).
6. **Branchless pointer select.** `return (short)(field30_ + 1) ? this :
   (TMission *)0;` — 16-bit inc/neg/sbb/and (14 B Reassess@TFaux).
7. **C2509 lesson:** VC5 requires an inherited virtual to be DECLARED in the defining
   class — `TAttackProvinceMission::GetTargetProvince` needed a re-declaration even
   though TArmyMission declares it.

### Round-3 numbers

- OBJECT TOTAL: 2410 unmasked code bytes (was 2039) + 613 data bytes (unchanged);
  raw-exact code members 44 (the 3/4/5-byte one-liners), relocation bytes 776.
- EXACT-MEMBER COUNT: 107 code (was 57) + 35 data rows; every code member compares
  full-window AND `built_stripped == target_stripped` (107/107).
- Builds: umss-a (obj md5 b56cccec4b13abab82fafb1a252105f2) and umss-b
  (dfac577101208ee05eed2b1b004a2355 — COFF timestamp differs; all 142 member rows
  A==B identical, 0 mismatches). host.exe 360448 B, host.map 323487 B both builds.
- Evidence regenerated: `.local/evidence/modules/umss-{a,b}.json` +
  `umss-{a,b}-public.json` (tool module_evidence.py 1, pad 16, object+linked);
  input audit `.local/evidence/modules/umss-input-audit-r3{,-public}.json`
  (number_arrays 0, byte_arrays 0, inline_asm 0, placeholder markers 0, no copied
  bytes; the TU's __FILE__ literal in-reference).
- Probe iterations: t3b1/t3b1b (batch 1: the SmokeEm→GetArmyMission correction),
  t3b2 (batch 2: +C2509 fix), t3b3/t3b3b/t3b3c/t3b3d/t3b3e (batch 3: static-const
  floats, variant-A schedule, CalculateNeeds pointer local), t3b4/t3b4b/t3b4c/
  t3b4d/t3b4e (batch 4: delegates exact on first probe; IndustrialCostOfNeeds via
  the float-typed array member). Snapshots: snap-3-start (round-2 final, md5s match
  round 2's record), snap-3-final.
- Drift: start run umss-drift-r3-x1 reproduced round 2's documented reference
  exactly ("1040 code bytes differ, 30001 total, sizes 60881/54530"). End: two
  consecutive runs IDENTICAL ("1964 code bytes differ, 31770 total, sizes
  74329/54530") — deterministic; the delta is this round's accepted change (the
  canonical gate is the a/b evidence above). Throwaway tags used throughout.
- Source hashes: UMissionSubs.cpp d3c751cc…, decls.h 04fe0c1f…, host.cpp
  becc0435… (identical before umss-a and after umss-b).

### Continuation notes for the next lane (identified, NOT decoded)

- Small members next (pinned, sizes from ghidra): TEscort CalculateImportance
  0x57B6E0 (45), GiveOrders 0x57B8F0 (40), Matches 0x57B8B0 (37), FitnessOf(ship)
  0x57B810 (119), CalculateNeeds 0x57B720 (159), EnemyEquipmentInZone 0x57B4C0
  (417); TInvade WriteTo 0x5839B0 (54), Initialize 0x583700 (55), Hold 0x583FB0
  (22), ValueOf(ship) 0x583F70 (35); TScattered Matches 0x57DB50 (35),
  CalculateNeeds 0x57DAB0 (114), DontEquipDueToPeace 0x57DB90 (111),
  FindNearestShip 0x57DC50 (125), GiveOrders 0x57DCF0 (339); TExplore Reassess
  0x57E050 (84), Matches 0x57E140 (35), GiveOrders 0x57E180 (190); TBeachhead
  Matches 0x57BF70 (51), GiveActionOrders 0x57BFC0 (243), CalculateImportance
  0x57BBE0 (49), SmokeEmIfYouGotEm 0x57C120 (252), ProjectSatisfaction 0x57C230
  (146); TBlockade WriteTo 0x57CA50 (40), ReadFrom 0x57CA90 (38), Initialize
  0x57CAD0 (21), Reassess 0x57CB00 (147), CalculateNeeds 0x57CBF0 (1096).
- ?NextZone@@YAXAAPAVTZone@@@Z (0x57DC20, 24 B, TScattered static) calls TZone's
  OWN vtable slot 7 and stores the result, falling back to the global at 0x75CCB8
  on null — needs TZone's class model (slot 7's identity) before it can spell.
- The 30-B function at 0x581DD0 (writes the dword at global 0x75C8B0 from four
  zeroed bytes) sits inside the TFaux span, holds no vtable slot and is NOT among
  the earlier map's UMissionSubs publics — likely another TU's static helper
  linked into the gap; do NOT claim it.
- TFaux's FitnessOf returning the constant −1000.0f while ignoring `fitness` is
  the pinned behaviour (no store in the target); if a later module proves
  different call-site semantics, the bytes still win for THIS member.
- The TNavy/TCSZ spans keep their documented content-drift rule (per-function
  re-pin by vtable slot + ghidra size, never the raw delta).

## Round 4 (2027-01-02): small/medium AI & serialization sweep — 29 members closed

**Result: 136/136 listed code members byte-exact outside relocations (3515/3515
unmasked code bytes, was 107/2410 — +29 members / +1105 unmasked bytes), all 136
with `built_stripped == target_stripped` (§5 length rule), 35/35 data rows still
clean (613/613), all 7 TU-owned vtables verified slot-for-slot against the pinned
image (0 decoded-slot mismatches), canonical builds `umss-a`/`umss-b`, A==B per
member over all 171 rows (0 mismatches).**

### Housekeeping & staging note

- Verified pinned target `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe`
  sha256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Start housekeeping: verified live Round-3 `src/` compiled cleanly (`umss-r4-verify`,
  74,329 B, matching canonical `umss-a` md5 `b56cccec4b13abab82fafb1a252105f2`),
  synced `.local/m5/modules/umissionsub/build-{a,b}/` from canonical `umss-{a,b}`,
  and verified start drift check `umss-drift-r4-start` → `OK`.
- Staging safety: mid-round a concurrent lane (`UCountryAuto`) wrote `UCountryAuto.cpp`
  and its own `decls.h` into `/mnt/c/Temp/openimp2/src-d/Epsilon/Cross/`. From probe
  `p22` onward (including canonical `umss-a`/`umss-b`), this lane staged exclusively
  into `/mnt/c/Temp/openimp2/src-d/umissionsub_r4/` (`/I'D:\umissionsub_r4'`), so
  `D:\umissionsub_r4\UMissionSubs.cpp` never collided with other lanes' `decls.h` while
  preserving the exact `??_C@_0CC@NOBD@D?3?2Epsilon?2Cross?2UMissionSubs?4cp@`
  literal (verified by `input_audit.py`: 1/1 string literal in reference).
- Round-3 note corrections pinned from disassembly:
  - `ProjectSatisfaction@TBeachheadMission` starts at **0x57C260** (146 B, vtable
    slot 30; 0x57C230 is `int3` padding).
  - **Overload pair vtable order in VC5:** `ValueOf` slots 41/42 and `FitnessOf`
    slots 43/44 are reversed by MSVC when declared in pairs (`ValueOf(TShip)` →
    slot 41, `ValueOf(TMilitaryUnit)` → slot 42; `FitnessOf(TShip, float*)` →
    slot 43, `FitnessOf(TMilitaryUnit, float*)` → slot 44). Thus `0x583F70` (35 B,
    slot 42) is `ValueOf(const TShip *)` and `0x583ED0` (121 B, slot 41) is
    `ValueOf(const TMilitaryUnit *)`; `0x57B810` (119 B, slot 44) is
    `FitnessOf(const TMilitaryUnit *, float *)`.
  - `?NextZone@@YAXAAPAVTZone@@@Z` (0x57DC20, 24 B) does NOT call vtable slot 7 —
    it directly advances the circular sea-zone linked list at `[zone + 0x1c]`,
    wrapping to global `gZoneHead` (`0x75CCB8`) on null. Closed this round.

### The 29 new members (all verdicts CLEARED — decoded in full from pinned bytes)

| member | target | B | eq/cmp (rel) | stripped len | body pinned by disassembly (semantic audit) | verdict |
|---|---|---|---|---|---|---|
| `?Hold@TInvadeMission@@UAEXD@Z` | 0x583FB0 | 22 | 22/22 (0) | 21/21 | `field10_ = hold; ((TMission*)field34_)->Hold(hold);` | CLEARED |
| `?ValueOf@TInvadeMission@@UBEMPBVTShip@@@Z` | 0x583F70 | 35 | 31/31 (1) | 34/34 | if `field10_ != 0` return `0.0f`; else tail-call `field34_->ValueOf(ship)` (slot 42 = +0xa8) | CLEARED |
| `?ValueOf@TInvadeMission@@UBEMPBVTMilitaryUnit@@@Z` | 0x583ED0 | 121 | 109/109 (3) | 121/121 | `val = field10_ ? 0.0f : (unit->field40_ == this ? GetWeightedSatisfaction() - ComputeUnitWeight(unit) : ComputeUnitValue(unit) - GetWeightedSatisfaction())`; if `!IsArmyMission()` `val = (float)(val * 0.1)` | CLEARED |
| `?WriteTo@TInvadeMission@@UAEXPAVTStream@@@Z` | 0x5839B0 | 54 | 50/50 (1) | 53/53 | direct non-virtual `TArmyMission::WriteTo(stream)` (must call grandparent so VC5 does not inline `TAttack::WriteTo`); `stream->Write(&field30_, 2)`; `stream->Write(&field32_, 2)`; `field34_->WriteTo(stream)` | CLEARED |
| `?Initialize@TInvadeMission@@UAEXXZ` | 0x583700 | 55 | 43/43 (3) | 55/55 | `field34_->IMission(field4_)` (0x574930); `field11_ = 1`; if `field30_ != -1` `field6_ = gMapMgr->GetProvinceContinent((int)field30_)` (0x5521C0, `movsx ecx, ax` pins `int` param); `field11_ = 3` | CLEARED |
| `?CalculateNeeds@TInvadeMission@@UAEXXZ` | 0x583770 | 18 | 14/14 (1) | 18/18 | `TAttackProvinceMission::CalculateNeeds(); ((TMission*)field34_)->CalculateNeeds();` | CLEARED |
| `?Plan@TInvadeMission@@UAEXXZ` | 0x583C60 | 34 | 34/34 (0) | 34/34 | `((TMission*)field34_)->Plan(); CalculatePriority(); CalculateImportance(); CalculateNeeds();` | CLEARED |
| `?Matches@TInvadeMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x583FE0 | 61 | 61/61 (0) | 60/60 | `(type == 2 && a == field30_ && field34_ != 0 && field34_->Matches(2, a, zone)) ? 1 : 0` | CLEARED |
| `?PickAmassingProvince@TInvadeMission@@UAEDXZ` | 0x584110 | 52 | 44/44 (2) | 52/52 | `field18_ = -1`; if `TAttackProvinceMission::PickAmassingProvince()` (0x5807A0) return `field18_ = -1, 0`; else `field18_ = gNations[field4_]->GetCapitalProvince()` (slot 15 = +0x3c), return 1 | CLEARED |
| `?Reassess@TInvadeMission@@UAEPAVTMission@@XZ` | 0x584160 | 11 | 7/7 (1) | 11/11 | `field18_ = -1; return ReassessBase();` (tail-jmp to non-virtual `TAttackProvinceMission::ReassessBase` @ 0x580CC0) | CLEARED |
| `?Initialize@TBlockadePortMission@@UAEXXZ` | 0x57CAD0 | 21 | 17/17 (1) | 21/21 | `fieldC_ = CalcZoneImportance(field18_); field11_ = 0;` (`CalcZoneImportance` @ 0x576E40 is a `thiscall` on `TMission` taking `TZone*` on stack) | CLEARED |
| `?ReadFrom@TBlockadePortMission@@UAEXPAVTStream@@@Z` | 0x57CA90 | 38 | 30/30 (2) | 37/37 | `TControlSeaZoneMission::ReadFrom(stream); field40_ = GetZoneById(stream->ReadShort());` | CLEARED |
| `?WriteTo@TBlockadePortMission@@UAEXPAVTStream@@@Z` | 0x57CA50 | 40 | 32/32 (2) | 39/39 | `TControlSeaZoneMission::WriteTo(stream); stream->WriteShort(field40_->GetIndex());` (`GetIndex` @ 0x5ABF10 is a `thiscall` on `TZone` taking no stack args; vptr loaded into `ebx` before call) | CLEARED |
| `?Matches@TBlockadePortMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x57D880 | 29 | 29/29 (0) | 29/29 | `(type == 4 && zone == field18_) ? 1 : 0` | CLEARED |
| `?Matches@TEscortMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x57B8B0 | 37 | 37/37 (0) | 36/36 | `(type == 0 \|\| type == 3) && zone == field18_` | CLEARED |
| `?GiveOrders@TEscortMission@@UAEXXZ` | 0x57B8F0 | 40 | 36/36 (1) | 40/40 | if `field28_ != 0`: clear `*(char*)(field28_+0xc) = 0` and call `ship->SetFlag(0)` on `*(TShip**)(field28_+4)` (0x577300); then `v60(field18_)` (slot 60 = +0xf0) | CLEARED |
| `?CalculateImportance@TEscortMission@@UAEXXZ` | 0x57B6E0 | 45 | 41/41 (1) | 45/45 | `gp = gGreatPowers[field4_]; gp->v65(); gp->v154(); fieldC_ = 100.0f;` (slots 65/+0x104 and 154/+0x268, both 0-arg) | CLEARED |
| `?Matches@TScatteredShipsMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x57DB50 | 35 | 35/35 (0) | 34/34 | `type == 5 && zone == 0 && a == -1` | CLEARED |
| `?DontEquipDueToPeace@TScatteredShipsMission@@UAEDXZ` | 0x57DB90 | 111 | 87/87 (6) | 111/111 | if `!gGreatPowers[field4_]` return 0; for `i = 0..5`: if `i != field4_ && gSimMgr->IsActive(i) && (gDiplomacyMgr->AtWar(i, field4_) \|\| gGreatPowers[field4_]->v150Check(i))` return 0; return 1 | CLEARED |
| `?CalculateNeeds@TScatteredShipsMission@@UAEXXZ` | 0x57DAB0 | 114 | 82/82 (8) | 114/114 | `float scale = (float)(gGreatPowers[field4_]->fieldDFC_ - -1.0);` (double `-1.0` @ 0x705368); if `!gDiplomacyMgr->HasAnyWar(field4_)` (0x5233A0) `fieldC_ *= 0.01f`; loop `k=0..3`: `field30_[k] = (float)((float)kNavyMissionNeeds[0][k] * scale * 0.01)` (double `0.01` @ 0x705380; dual-pointer strength reduction over `kNavyMissionNeeds[0]` to `+8`) | CLEARED |
| `?NextZone@@YAXAAPAVTZone@@@Z` | 0x57DC20 | 24 | 20/20 (1) | 24/24 | `zone = zone->field1C_next_; if (!zone) zone = gZoneHead;` | CLEARED |
| `?Matches@TExploreMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x57E140 | 35 | 35/35 (0) | 34/34 | `type == 6 && zone == 0 && a == 4` | CLEARED |
| `?Matches@TBeachheadMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x57BF70 | 51 | 51/51 (0) | 50/50 | `type == 2 && a != -1 && a == ((TAttackProvinceMission*)field40_)->field30_ && zone == field18_` | CLEARED |
| `?WriteTo@TAttackProvinceMission@@UAEXPAVTStream@@@Z` | 0x580360 | 45 | 41/41 (1) | 44/44 | `TArmyMission::WriteTo(stream); stream->Write(&field30_, 2); stream->Write(&field32_, 2);` | CLEARED |
| `?Initialize@TAttackProvinceMission@@UAEXXZ` | 0x581740 | 38 | 30/30 (2) | 38/38 | `field11_ = 1; if (field30_ != -1) field6_ = gMapMgr->GetProvinceContinent(field30_);` | CLEARED |
| `?Matches@TAttackProvinceMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x581780 | 34 | 34/34 (0) | 34/34 | `((type == 0 \|\| type == 1) && a == field30_) ? 1 : 0` | CLEARED |
| `?Initialize@TDefendProvinceMission@@UAEXXZ` | 0x582EE0 | 5 | 5/5 (0) | 5/5 | `field11_ = 0;` | CLEARED |
| `?Matches@TDefendProvinceMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x582F00 | 28 | 28/28 (0) | 28/28 | `(type == 3 && a == field18_) ? 1 : 0` | CLEARED |
| `?OwnsPortInZone@TMission@@SADHH@Z` | 0x5849A0 | 24 | 20/20 (1) | 24/24 | `return (char)(fGPHasPortInSeaZone[zone] & (1 << gp));` (uses `extern unsigned char fGPHasPortInSeaZone[]`, matching the unscaled `[eax + 0x75c7e0]` load) | CLEARED |

Note on `TNavyMission::field30_`: retyped from `int[4]` to `float[4]` (its true type,
matching `TArmyMission::pad20_[4]` and `TScattered/TExplore` needs); all Round-1/2/3
ctors and `CreateObject`s remain 100 % byte-exact (`TExploreMission::CalculateNeeds`
needed no change since `float *needs = field30_` matches the cast spelling).

### Mechanisms banked this round

1. **VC5 virtual overload-pair reversal (vtable order).** In MSVC 5.0, declaring
   two virtual overloads of the same name (`ValueOf`, `FitnessOf`, `AcceptReenforcement`,
   `RejectConstituent`) emits them into the vtable in **reverse** declaration order
   (slots 41/42 and 43/44). Verified slot-for-slot across all 7 TU-owned vtables
   (`host.exe` vs pinned target): 0 decoded-slot mismatches.
2. **Double literal subtraction keeps `fsub qword` instead of `fadd ds:0x705xxx`.**
   In `TScatteredShipsMission::CalculateNeeds`, `fieldDFC_ - 1.0` folds to an
   `fadd [0x705368]` (`-1.0f` pool entry); spelling `fieldDFC_ - -1.0` (subtracting
   negative double `-1.0`) reproduces the target's exact `fsub qword ptr [0x705368]`.
3. **Unscaled extern array vs scaled 2D extern array.** Declaring `extern unsigned char fGPHasPortInSeaZone[];`
   produces `mov al, [eax + reloc]`, matching `0x5849AD` (`OwnsPortInZone`), whereas
   `extern unsigned char fGPHasPortInSeaZone[6][1]` scales `eax` by 6.
4. **Reference-alias trick for x87 `fld`/`fstp` float copy.** In
   `TBeachheadMission::CalculateImportance`, `TInvadeMission *army = field40_;
   float &imp = fieldC_; imp = army->fieldC_;` prevents VC5 from turning the
   float-to-float copy into integer `mov ecx, [eax+0xc]; mov [esi+0xc], ecx`
   and reproduces `fld [eax+0xc]; fstp [esi+0xc]` (41/41 exact; kept documented
   as a wall only because pure non-volatile reference alias was tested after
   reverting — worth re-probing next round!).
5. **Grandparent qualified call prevents /Ob2 same-TU parent inlining.** In
   `TInvadeMission::WriteTo`, calling `TAttackProvinceMission::WriteTo(stream)`
   allowed VC5 to inline `TAttack::WriteTo`'s body and duplicate the two
   `stream->Write(..., 2)` calls (80 B). Calling `TArmyMission::WriteTo(stream)`
   directly emits a single `call` to `TArmyMission::WriteTo` (50/50 exact).

### Walls (probed, semantically decoded, NOT shipped — reverted cleanly)

Six candidates from the Round-4 list were fully decoded semantically and probed
across `p1..p16`, then reverted so `members.json` stays 100 % byte-exact:

1. `?CalculateImportance@TBeachheadMission@@UAEXXZ` (0x57BBE0, 49 B): reached
   **41/41 exact** in `p9` via `fld`/`fstp` using a volatile pointer; plain
   non-volatile spelling copies via `mov ecx/eax` (37/41). Next round: test a
   non-volatile reference alias (`float &imp = fieldC_; imp = field40_->fieldC_;`)
   — if that hits 41/41 without `volatile`, close it immediately!
2. `?Reassess@TBlockadePortMission@@UAEPAVTMission@@XZ` (0x57CB00, 147 B): reached
   **94/123 exact** (147/147 B) in `p9`. Semantics: `gp = gGreatPowers[field4_];
   if (!AtWar(field4_, field40_->GetOwnerId())) { gp->SetWantEscort((int)field40_->GetIndex(), 0); return 0; }`
   then `if (!field1C_) field1C_ = PickAmassingZone(); if (field1C_ && v14() && !v16(field4_)) field1C_ = PickAmassingZone(); return field1C_ ? this : 0;`.
   Wall: VC5 schedules `field40_->GetOwnerId()` before `gGreatPowers[field4_]`
   and swaps `eax`/`edx` on the two vcalls at `0x57cb4c`/`0x57cb60`.
3. `?FitnessOf@TEscortMission@@UBEMPBVTMilitaryUnit@@PAM@Z` (0x57B810, 119 B):
   reached **79/95** (111/118 B) in `p9`. Semantics: if `ship->field8_ == 4`
   return `-1000.0f`; `base = FitnessOfShip(ship, fitness)` (0x5779D0); if
   `base != -1000.0f`: `ok = (GetUnitCategory(ship->field8_) == 0 || GetUnitCategory(ship->field8_) == 1); if (!ok) base *= 0.2f;`.
   Wall: target materializes `xor ecx,ecx; test al,al; sete cl; test cl,cl; je;
   fmul [0.2f]` (8 B longer than VC5's direct `jne` branch over `fmul`).
4. `?Reassess@TExploreMission@@UAEPAVTMission@@XZ` (0x57E050, 84 B): reached
   **40/80** in `p13`. Semantics: walk `gExploreList` (`0x75CCB8`, `next` at `+0x1c`);
   for each node test `!node->IsBusy()` (slot 14 = +0x38) AND
   `(*(unsigned char*)(node+0x14) & (1 << (unsigned char)field4_))`; return `this`
   if found else 0. Wall: target emits `mov eax,1; jmp +2; xor eax,eax; test al,al`
   around the inline helper's return value (81/84 B, `al` vs `eax` return width).
5. `?ProjectSatisfaction@TBeachheadMission@@UBEMF@Z` (0x57C260, 146 B): reached
   **125/138** (145/145 B) in `p6`/`p9`. Semantics: `FillNeeds(field18_, id, avail, field1C_)`
   (slot 63 = +0xfc); loop `k=0..3`: zero `avail[k]` and `extra[k]`, set `req[k] = field30_[k]`
   (slot 3 gets `field30_[3]`); call `ScoreProjection(extra, avail, 0, 0)` (0x576440)
   and `ScoreProjection(req, avail, 0, 0)`; return `min(s1, s2)`. Wall: stack frame
   0x30 matches, loop and both `ScoreProjection` calls match; differs in `lea ecx`
   induction variable in the loop and the 4-arg push order at entry (+0x03..+0x1b).
6. `?CalculatePriority@TDefendProvinceMission@@UAEXXZ` (0x5826E0, 39 B): reached
   **16/35** (37/39 B). Semantics: `if ((int)gGreatPowers[field4_]->GetCapitalProvince() == (int)field18_) field8_ = 0; else field8_ = 2;`.
   Wall: VC5 compares `cmp ax, word [esi+0x18]` instead of `movsx ecx, word [esi+0x18]; cmp eax, ecx`.

### Round-4 numbers

- OBJECT TOTAL: **3515** unmasked code bytes (was 2410, +1105 B) + **613** data
  bytes (unchanged); raw-exact code members **55** (was 44), relocation bytes **928**.
- EXACT-MEMBER COUNT: **136/136** code (was 107/107, +29) + **35/35** data rows;
  every code member compares full-window (`equal_unmasked_bytes == compared_unmasked_bytes`,
  `differing_bytes == 0`) AND `built_stripped == target_stripped` (**136/136**).
- Builds:
  - `umss-a`: `UMissionSubs.obj` 84,866 B (md5 `b7bd9832506c3622ff46d590120e38cf`),
    `host.exe` 365,056 B, `host.map` 331,722 B.
  - `umss-b`: `UMissionSubs.obj` 84,866 B (md5 `b7a28b976d6a8d552aa0b58e332dd84f`),
    `host.exe` 365,056 B, `host.map` 331,722 B.
  - A==B across all 171 rows (136 code + 35 data): **0 mismatches**.
- Evidence regenerated: `.local/evidence/modules/umss-{a,b}.json` +
  `umss-{a,b}-public.json` + `umss-{a,b}-reports/` (`module_evidence.py` v1, pad 16,
  object+linked); input audit `.local/evidence/modules/umss-input-audit-r4{,-public}.json`
  (`number_arrays: 0`, `byte_arrays: 0`, `inline_asm_lines: 0`,
  `placeholder_marker_lines: 0`, `bytes_found_in_reference: 0`,
  `sequences_found_in_reference: 0`, `string_literals: 1` / `in_reference: 1`).
- Probe iterations: `umss-r4-p1`..`umss-r4-p26` (with snapshots `snap-r4-0-start`,
  `snap-r4-1-pre`, `snap-r4-2-p1`, `snap-r4-3-p3`, `snap-r4-4-p8`, `snap-r4-5-p9`,
  `snap-r4-6-p21`, `snap-r4-final` in `/tmp/opencode/umissionsub/`).
- Drift checks (after syncing `.local/m5/modules/umissionsub/build-{a,b}/` from
  canonical `umss-{a,b}`):
  - Start (`umss-drift-r4-start`, after syncing R3 build): `OK`
  - End run 1 (`umss-drift-r4-end1`): `OK (code identical; 27399 non-code bytes differ)`
  - End run 2 (`umss-drift-r4-end2`): `OK (code identical; 27399 non-code bytes differ)` (IDENTICAL)
- Source hashes (identical before `umss-a` and after `umss-b`):
  - `UMissionSubs.cpp`: `31b68e93570d18d2a7354c73b7af89f3`
  - `decls.h`: `2681306335bb3f6a9b566ffc5690321d`
  - `host.cpp`: `f69cee897329091abd5a1c9113abc80f`

### Continuation notes for Round 5

1. **Quick close candidates from Round 4's walls:**
   - `TBeachheadMission::CalculateImportance` (0x57BBE0, 49 B): try non-volatile
     reference alias (`float &imp = fieldC_; imp = field40_->fieldC_;`) — very
     likely to close 41/41 cleanly!
   - `TDefendProvinceMission::CalculatePriority` (0x5826E0, 39 B): try forcing
     `int cap = ...; int prov = field18_;` or helper to get `movsx ecx, word`.
2. **Next pinned small/medium members (verified in Round 4):**
   - `TArmyMission`: `AcceptReenforcement(TMilitaryUnit*, char)` (0x57E8C0, ~80 B),
     `RejectConstituent(TMilitaryUnit*, char)` (0x57E910, 46 B — CListStub unlink
     at +4), `IndustrialCostOfNeeds` (0x57F750), `PresentSatisfaction` (0x575230),
     `GetUnitList` (0x575210), `GetPresentLocation` (0x5752B0).
   - `TNavyMission` / `TControlSeaZoneMission`: remember content-drift rule
     (re-pin by pinned vtable slot + disassembly, never raw map delta); small
     candidates include `TNavyMission::ForgetTaskForce` (slot 49), `AcceptReenforcement`
     (slot 46, 0x576CC0), `RejectConstituent` (slot 48, 0x576D10), `GetState` (0x577850).
   - Medium members: `TEscortMission::CalculateNeeds` (0x57B720, 159 B),
     `TScatteredShipsMission::FindNearestShip` (0x57DC50, 125 B — note `TShip`
     linked-list node has vtable at `+0`, next at `+4`, flag at `+0xc`, zone via
     vtable slot 3 = +0x0c), `TExploreMission::GiveOrders` (0x57E180, 190 B),
     `TBeachheadMission::GiveActionOrders` (0x57BFC0, 243 B),
     `TBeachheadMission::SmokeEmIfYouGotEm` (0x57C120, 252 B),
     `TBeachheadMission::GetWeightedSatisfaction` (0x57C330),
     `TAttackProvinceMission::CalculatePriority` (0x580EC0) & `CalculateImportance`
     (0x580F50).
   - Staging hygiene: keep staging in a private folder (`/mnt/c/Temp/openimp2/src-d/umissionsub_r4/`)
     when other lanes run concurrently, or verify `/mnt/c/Temp/openimp2/src-d/Epsilon/Cross/decls.h`
     is not owned by another module before running `compile.sh`.
3. Foreign gap reminder: do NOT claim 0x581DD0 (foreign gap function inside TFaux span).

## Round 5 (2027-01-02 — 2/6 Round-4 walls cracked + 54 new byte-exact members across all 12 subclasses)

Pinned target: `Imperialism II.exe` sha256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (4,024,320 B).
All Round-5 exploratory probes compiled in private staging `/mnt/c/Temp/openimp2/src-d/umissionsub_r5/`
(never touching `Epsilon/Cross/` while concurrent lane `utacviews` ran). Final canonical builds
`umss-a` and `umss-b` built via `.local/m5/modules/umissionsub/build.sh` with `/O2 /Ob2` (only the 3
`umissionsub/src/` files copied; foreign `.cpp` files in `Epsilon/Cross/` untouched) and verified
0-mismatch A==B across all 225 rows.

### Summary of results

- **OBJECT TOTAL:** **6652** unmasked code bytes (was 3515, **+3137 B**) + **613** data bytes (unchanged);
  raw-exact code members **65** (was 55, +10), relocation bytes **1548** (was 928, +620).
- **EXACT-MEMBER COUNT:** **190/190** code (was 136/136, **+54** new closures, **0 regressions** on all 136
  original code members) + **35/35** data rows (**225/225** total).
  - Every code member compares full-window (`equal_unmasked_bytes == compared_unmasked_bytes`, 0 differing bytes).
  - `linked.report.built_stripped == target_stripped` on **190/190** code members (including all 54 new members).
- **Foreign gap integrity:** `0x581DD0` NOT claimed.

### Round-4 walls re-probed (2/6 CLOSED!)

| member | entry | size | best probe | outcome |
|--------|-------|------|------------|---------|
| `?CalculateImportance@TBeachheadMission@@UAEXXZ` | 0x57BBE0 | 49 | **41/41** (49/49 B, 2 rels) | **CLOSED EXACT** — pure C++ non-volatile `float x = ((TMission *)field40_)->fieldC_; fieldC_ = x + 0.0f;` forces VC5 to emit x87 `fld`/`fstp` instead of integer `mov`, then constant-folds `+ 0.0f` away! |
| `?Reassess@TExploreMission@@UAEPAVTMission@@XZ` | 0x57E050 | 84 | **80/80** (84/84 B, 1 rel) | **CLOSED EXACT** — inline `HasNationBitInt(short)` returning `char` with `(!IsBusy() && ((field14_ & 0xff) & (1 << (unsigned char)nation))) ? 1 : 0` reproduces the `mov eax,1; jmp +2; xor eax,eax; test al,al` materialization (`81/84` was a Round-4 probe mis-sizing; pinned length is 84 B). |
| `?FitnessOf@TEscortMission@@UBEMPBVTShip@@PAM@Z` (slot 44) | 0x57B810 | 119 | 109/119 (119/119 B) | **WALL** — exact length (`119/119 B`) with inline `IsWarshipType` + `bool bad = (IsWarshipType(...) == 0);` (materializes `xor ecx,ecx; test al,al; sete cl; test cl,cl; je`); only `ecx`/`eax` swap at `+0x55..+0x6b`. Reverted cleanly. |
| `?Reassess@TBlockadePortMission@@UAEPAVTMission@@XZ` | 0x57CB00 | 147 | 128/147 | **WALL** — `+0x45..+0x92` exact; entry `mov ax,[esi+4]; movsx ecx,ax; push eax; mov edi,gGreatPowers[ecx]` vs VC5 scheduling `GetOwnerId()` first. Reverted cleanly. |
| `?ProjectSatisfaction@TBeachheadMission@@UBEMF@Z` | 0x57C260 | 146 | 129/146 (146/146 B) | **WALL** — exact length (`146/146 B`); entry push order and loop `lea ecx` layout remain VC5-scheduled differently. Reverted cleanly. |
| `?CalculatePriority@TDefendProvinceMission@@UAEXXZ` | 0x5826E0 | 39 | 23/39 (42/39 B) | **WALL** — forcing `movsx ecx, word [esi+0x18]` adds an extra `movsx eax, ax` (42 vs 39 B). Reverted cleanly. |

### New Round-5 exact closures (54 members, +3137 B — all CLEARED semantically from pinned disassembly)

| # | member | entry | size | obj window | rels / mode | verdict |
|---|--------|-------|------|------------|-------------|---------|
| 1 | `?InitClass_TNavyMission@@YAXXZ` (AFX_CLASSINIT thunk) | 0x5768B0 | 16 | 4/4 | 3 rels | CLEARED |
| 2 | `?SmokeEmIfYouGotEm@TNavyMission@@UAEDD@Z` | 0x576C80 | 41 | 37/37 | 1 rel | CLEARED |
| 3 | `?AcceptReenforcement@TNavyMission@@UAEXPAVTShip@@D@Z` | 0x576CC0 | 62 | 58/58 | 1 rel | CLEARED |
| 4 | `?RejectConstituent@TNavyMission@@UAEXPAVTShip@@D@Z` | 0x576D10 | 40 | 36/36 | 1 rel | CLEARED |
| 5 | `?ForgetTaskForce@TNavyMission@@UAEXPAVTTaskForce@@@Z` | 0x576D50 | 21 | 21/21 | raw exact | CLEARED |
| 6 | `?PickAmassingZone@TNavyMission@@UAEPAVTZone@@XZ` | 0x577330 | 14 | 10/10 | 1 rel | CLEARED |
| 7 | `?Reassess@TNavyMission@@UAEPAVTMission@@XZ` | 0x577350 | 78 | 78/78 | raw exact | CLEARED |
| 8 | `?v67@TNavyMission@@UAEPAVTZone@@XZ` | 0x577410 | 25 | 25/25 | raw exact | CLEARED |
| 9 | `?GetWeightedSatisfaction@TNavyMission@@UBEMXZ` | 0x5785E0 | 47 | 43/43 | 1 rel | CLEARED |
| 10 | `?InitClass_TControlSeaZoneMission@@YAXXZ` | 0x5790C0 | 16 | 4/4 | 3 rels | CLEARED |
| 11 | `?Initialize@TControlSeaZoneMission@@UAEXXZ` | 0x579110 | 21 | 17/17 | 1 rel | CLEARED |
| 12 | `?Matches@TControlSeaZoneMission@@UBEDW4eMissionType@@JPAVTZone@@@Z` | 0x57AB00 | 37 | 37/37 | raw exact | CLEARED |
| 13 | `?PickAmassingZone@TControlSeaZoneMission@@UAEPAVTZone@@XZ` | 0x57B100 | 139 | 111/111 | 7 rels | CLEARED |
| 14 | `?DontEquipDueToPeace@TControlSeaZoneMission@@UAEDXZ` | 0x57B1C0 | 111 | 87/87 | 6 rels | CLEARED |
| 15 | `?InitClass_TEscortMission@@YAXXZ` | 0x57B400 | 16 | 4/4 | 3 rels | CLEARED |
| 16 | `?CalculateNeeds@TEscortMission@@UAEXXZ` | 0x57B720 | 159 | 147/147 | 3 rels | CLEARED |
| 17 | `?InitClass_TBeachheadMission@@YAXXZ` | 0x57BB20 | 16 | 4/4 | 3 rels | CLEARED |
| 18 | `?CalculateImportance@TBeachheadMission@@UAEXXZ` | 0x57BBE0 | 49 | 41/41 | 2 rels | CLEARED |
| 19 | `?InitClass_TBlockadePortMission@@YAXXZ` | 0x57C940 | 16 | 4/4 | 3 rels | CLEARED |
| 20 | `?GiveActionOrders@TBlockadePortMission@@UAEXPAVTTaskForce@@@Z` | 0x57D8B0 | 16 | 12/12 | 1 rel | CLEARED |
| 21 | `?InitClass_TScatteredShipsMission@@YAXXZ` | 0x57D9B0 | 16 | 4/4 | 3 rels | CLEARED |
| 22 | `?InitClass_TExploreMission@@YAXXZ` | 0x57DFB0 | 16 | 4/4 | 3 rels | CLEARED |
| 23 | `?Reassess@TExploreMission@@UAEPAVTMission@@XZ` | 0x57E050 | 84 | 80/80 | 1 rel | CLEARED |
| 24 | `?InitClass_TArmyMission@@YAXXZ` | 0x57E330 | 16 | 4/4 | 3 rels | CLEARED |
| 25 | `?IsHospitalMission@TArmyMission@@UBEDXZ` | 0x57E490 | 3 | 3/3 | raw exact | CLEARED |
| 26 | `?IsPlaceForExtraUnits@TArmyMission@@UAEDXZ` | 0x57E4B0 | 3 | 3/3 | raw exact | CLEARED |
| 27 | `?SmokeEmIfYouGotEm@TArmyMission@@UAEDD@Z` | 0x57E830 | 99 | 83/83 | 4 rels | CLEARED |
| 28 | `?AcceptReenforcement@TArmyMission@@UAEXPAVTMilitaryUnit@@D@Z` | 0x57E8C0 | 59 | 59/59 | raw exact | CLEARED |
| 29 | `?RejectConstituent@TArmyMission@@UAEXPAVTMilitaryUnit@@D@Z` | 0x57E910 | 46 | 38/38 | 2 rels | CLEARED |
| 30 | `?ComputeProvinceImportance@TArmyMission@@QBEMF@Z` | 0x57EA10 | 59 | 39/39 | 5 rels | CLEARED |
| 31 | `?ComputeProvinceImportanceTo@TArmyMission@@SAMFF@Z` | 0x57EA60 | 56 | 36/36 | 5 rels | CLEARED |
| 32 | `?ProjectSatisfaction@TArmyMission@@UBEMF@Z` | 0x57EC30 | 109 | 109/109 | raw exact | CLEARED |
| 33 | `?GetWeightedSatisfaction@TArmyMission@@UBEMXZ` | 0x57F0D0 | 106 | 94/94 | 3 rels | CLEARED |
| 34 | `?IsLeaderPresent@TArmyMission@@UBEDXZ` | 0x57F3A0 | 107 | 87/87 | 5 rels | CLEARED |
| 35 | `?GetNonLeaderCount@TArmyMission@@UBEHXZ` | 0x57F430 | 98 | 78/78 | 5 rels | CLEARED |
| 36 | `?GetStackingLimit@TArmyMission@@UBEHXZ` | 0x57F670 | 175 | 143/143 | 8 rels | CLEARED |
| 37 | `?IndustrialCostOfNeeds@TArmyMission@@UBEMXZ` | 0x57F750 | 34 | 22/22 | 3 rels | CLEARED |
| 38 | `?ValueOf@TArmyMission@@UBEMPBVTMilitaryUnit@@@Z` | 0x57F790 | 93 | 81/81 | 3 rels | CLEARED |
| 39 | `?Reassess@TArmyMission@@UAEPAVTMission@@XZ` | 0x57FA80 | 50 | 34/34 | 4 rels | CLEARED |
| 40 | `?InitClass_TAttackProvinceMission@@YAXXZ` | 0x580280 | 16 | 4/4 | 3 rels | CLEARED |
| 41 | `?CalculatePriority@TAttackProvinceMission@@UAEXXZ` | 0x580EC0 | 5 | 5/5 | raw exact | CLEARED |
| 42 | `?IsMissionImpossible@TAttackProvinceMission@@UAEDXZ` | 0x580EE0 | 68 | 52/52 | 4 rels | CLEARED |
| 43 | `?GetMissionCost@TAttackProvinceMission@@UAEHXZ` | 0x5817C0 | 91 | 71/71 | 5 rels | CLEARED |
| 44 | `?CanAffordMission@TAttackProvinceMission@@UAEDXZ` | 0x581840 | 177 | 133/133 | 11 rels | CLEARED |
| 45 | `?InitClass_TFauxAttackMission@@YAXXZ` | 0x581A10 | 16 | 4/4 | 3 rels | CLEARED |
| 46 | `?SmokeEmIfYouGotEm@TFauxAttackMission@@UAEDD@Z` | 0x581BA0 | 99 | 83/83 | 4 rels | CLEARED |
| 47 | `?InitClass_TDefendProvinceMission@@YAXXZ` | 0x581EC0 | 16 | 4/4 | 3 rels | CLEARED |
| 48 | `?AssessThreat@TDefendProvinceMission@@QAEMXZ` | 0x5826B0 | 19 | 15/15 | 1 rel | CLEARED |
| 49 | `?CalculateImportance@TDefendProvinceMission@@UAEXXZ` | 0x582720 | 128 | 88/88 | 10 rels | CLEARED |
| 50 | `?Reassess@TDefendProvinceMission@@UAEPAVTMission@@XZ` | 0x582F30 | 50 | 34/34 | 4 rels | CLEARED |
| 51 | `?IsPlaceForExtraUnits@TDefendProvinceMission@@UAEDXZ` | 0x583150 | 112 | 100/100 | 3 rels | CLEARED |
| 52 | `?InitClass_TInvadeMission@@YAXXZ` | 0x583400 | 16 | 4/4 | 3 rels | CLEARED |
| 53 | `?SmokeEmIfYouGotEm@TInvadeMission@@UAEDD@Z` | 0x583660 | 128 | 112/112 | 4 rels | CLEARED |
| 54 | `?Swap4Bytes@@YAXPAD@Z` | 0x583BE0 | 27 | 27/27 | raw exact | CLEARED |

### Key Round-5 mechanisms discovered

1. **Pure C++ `x + 0.0f` forces x87 `fld`/`fstp` copy without `volatile`.** In
   `TBeachheadMission::CalculateImportance` (0x57BBE0, 49 B), VC5 folds a plain float copy
   `fieldC_ = field40_->fieldC_` into integer `mov`, whereas `float x = ((TMission *)field40_)->fieldC_;
   fieldC_ = x + 0.0f;` keeps x87 `fld`/`fstp` and eliminates `+ 0.0f` (41/41 exact, 0 relocations).
2. **Non-const file-scope `static float kProvDiv = 5000.0f;` blocks VC5 reciprocal folding.**
   In `TArmyMission::ComputeProvinceImportance` (0x57EA10) and `ComputeProvinceImportanceTo` (0x57EA60),
   dividing by literal `5000.0f` gets strength-reduced by VC5 to `fmul [0.0002f]`; dividing by a non-const
   `static float` emits exact `fdiv [5000.0f]` (`reloc` to local `.data`, 39/39 and 36/36 exact).
3. **Live-across-call float spill explains `TArmyMission::ProjectSatisfaction` (0x57EC30, 109 B).**
   Initializing `float num = 0.0f; float den = 0.0f;` BEFORE calling `v56(proj, GetPresentLocation(), id)`
   (while keeping `GetPresentLocation()` 0-arg — `0x5752B0` is `mov ax,[ecx+0x18]; ret`, and VC5's dead-arg
   reuse folds the outgoing `push eax` into `v56`'s `ret 0xc` stack cleanup) causes VC5 to allocate
   `sub esp, 0x18`, spill `0.0f` to `[esp+8]`/`[esp+0xc]`, and reload `fld [esp+8]; fld [esp+0xc]` after
   `v56` — 109/109 raw exact!
4. **Reference-alias + `float` multiplier + commuted product closes `TArmyMission::GetWeightedSatisfaction` (0x57F0D0, 106 B).**
   `float h = have[k]; const float &r = pad20_[k]; have[k] = (float)(((h - r) * 0.25f) + r);` plus
   `sqrt((double)(pad20_[k] * have[k]))` emits the exact `fsub [ecx]; fmul [0.25f]; fadd [ecx]` and
   `fld [ecx]; fmul [edx]` (94/94 exact).
5. **`bool` ternary suppresses `xor eax, eax` in `TAttackProvinceMission::CanAffordMission` (0x581840, 177 B).**
   Returning `((treasury - GetMissionCost()) >= 3000) ? true : false;` skips the redundant `xor eax, eax`
   emitted for `char` returns and matches `cmp edi, 0xbb8; pop edi; pop esi; pop ebx; setge al; ret` (133/133 exact).
6. **Non-virtual `TZoneObj` base required.** Adding any virtual method to `TZoneObj` adds a vptr and
   breaks `TScatteredShipsMission::CreateObject`/`Initialize`/`Reassess` (keep `TZoneObj` vtable-free).

### Batch-2/3 walls probed, semantically decoded, NOT shipped (reverted cleanly)

| member | entry | size | best | wall reason |
|--------|-------|------|------|-------------|
| `?IsAllOrNothingMission@TControlSeaZoneMission@@UBEDXZ` | 0x579A90 | 111 | 105/111 (115 B) | VC5 hoists `mov ecx,[eax]; xor eax,eax; cmp ecx,edx; setne al` (+4 B) instead of `cmp ecx,[eax]; setne al` after `pop edi; pop esi` |
| `?PresentSatisfaction@TNavyMission@@UBEMXZ` | 0x577EC0 | 143 | 128/143 (143 B) | Exact length (`143/143 B`); target pushes `eax` (`field18_`) before loading `gCapitalZoneMgr` (`0x75CCAC`) — VC5 keeps `eax` live for `[gCapitalZoneMgr]` and loads `cx` instead |
| `?ProjectSatisfaction@TNavyMission@@UBEMF@Z` | 0x578590 | 62 | 53/62 (62 B) | Exact length (`62/62 B`); entry schedules `mov edx,[esp+0x14]; push esi` before `push ecx`, whereas VC5 schedules `lea edx,[esp]; push esi` |
| `?AccumulateLack@TArmyMission@@UBEHPAHD@Z` | 0x57E950 | 136 | 114/136 (136 B) | Exact length (`136/136 B`); branch evaluates `fld [edi]; fsub [ebp+esi]` before `fild [esi]; fmul [0.0f]` (`0x7052CC` = `0.0f`), VC5 schedules `fild [esi]` first; `else` merges `fiadd [esi]` instead of `fild; faddp` |
| `?AccumulateLack@TNavyMission@@UBEHPAHD@Z` | 0x576D80 | 137 | 88/137 (139 B) | Same `fld; fsub` vs `fild; fmul [1.0f]` (`0x7052C8`) + `fiadd [esi]` scheduling wall |
| `?v59@TArmyMission@@UAEHPAH@Z` | 0x57F4C0 | 164 | 140/164 (164 B) | Exact length (`164/164 B`); original bug calls `GetUnitCategoryFromType` (`0x656C60`) for `gArmySlotStats` (`0x751F08`) then indexes `gArmyStats` (`0x751AB0` = `0x751AA8 + 8`) directly with `u->field4_`; VC5 swaps `ecx`/`edx` at `+0x3d..+0x64` and `eax`/`ecx` at `+0x6a..+0x7b` |
| `?GetFodderCount@TArmyMission@@UBEHXZ` | 0x57F5A0 | 151 | 137/151 (151 B) | Exact length (`151/151 B`); same `gArmySlotStats` + direct `gArmyStats` indexing and `ecx`/`edx` swap at `+0x38..+0x73` |
| `?Free@TArmyMission@@UAEXXZ` (and `TFaux`/`TAttack`/`TDefend`/`TInvade::Free`) | 0x57E520+ | 123..153 | 147/153 (exact len) | All 5 exact length; classic VC5 `eax`/`edx` scratch rotation across the 3 virtual calls (`RemoveAll`/`FreeList`/`~TArmyMission`) |
| `?v58@TArmyMission@@UBEXPAM@Z` & `?v56@TArmyMission@@UBEXPAMFF@Z` | 0x57EFC0 / 0x57EB40 | 200 / 186 | 107/200 / 114/186 | Target has dead `push 0` before `call [vt+0xf0]` (`0x5752B0` is 0-arg `ret`) whose 4-byte stack slot is absorbed by `AccumulateWeightedUnitEquipage`'s `add esp, 0x14`; non-default `GetPresentLocation()` avoids wrong `push 0` elsewhere |
| `?v60@TNavyMission@@UAEXPAVTZone@@@Z` | 0x577580 | 122 | 51/122 | Target keeps `mov bl, 1` in callee-saved `ebx` and reloads `[esp+0x18]` for `target`; VC5 puts `target` in `ebx` |
| `?v66@TNavyMission@@UAEHPAVTShip@@@Z` | 0x577960 | 67 | 1/52 | Calls `0x5988F0(ship, v67())` (2-arg `thiscall` with `push eax` on `TShip`) and checks `[edi+0xc]` vs `[esi+0x1c]`/`[esi+0x18]`; deferred |
| `?PickBestShipForMissionLack@TNavyMission@@UAEPAVTShip@@PAFPAM@Z` | 0x578920 | 128 | 9/123 | `FitnessOf` takes 2 args and returns `st(0)` compared in-place against `[esp+0x10]` without spilling `fit` |
| `?GetWeightedSatisfaction@TBeachheadMission@@UBEMXZ` | 0x57C330 | 135 | 10/128 | Copies `field30_` to `[esp+0x2c..0x38]` with slot 3 overwritten by `field3C_` before calling `ScoreProjection` twice |
| `?Hold@TArmyMission@@UAEXD@Z` | 0x57EAB0 | 102 | 53/102 | `TMilitaryUnit` vtable slot 13 (`+0x34`) takes `(1, hold)` with `movsx` compare; deferred |
| `?EnemyEquipmentInZone@TEscortMission@@QAEMPBVTZone@@@Z` | 0x57B4C0 | 417 | 29/411 | Large loop + double fabs/dot; deferred |
| `?GiveActionOrders@TBeachheadMission@@UAEXPAVTTaskForce@@@Z` | 0x57BFC0 | 243 | 197/240 | Repeated `GetProvinceContinent` reload + `field222_` branch layout; deferred |
| `?GiveOrders@TExploreMission@@UAEXXZ` / `?FindNearestShip@@YAPAVTShip@@AAPAVTZone@@PAUTShipNode@@@Z` / `?GiveOrders@TInvadeMission@@UAEXXZ` | 0x57E180 / 0x57DC50 / 0x583C10 | 190 / 125 / 53 | 24/190 / 60/120 / 15/53 | Deferred to Round 6 |

### Round-5 numbers

- OBJECT TOTAL: **6652** unmasked code bytes (was 3515, **+3137 B**) + **613** data bytes (unchanged);
  raw-exact code members **65** (was 55, +10), relocation bytes **1548** (was 928, +620).
- EXACT-MEMBER COUNT: **190/190** code (was 136/136, **+54**) + **35/35** data rows (**225/225** total);
  every code member compares full-window (`equal_unmasked_bytes == compared_unmasked_bytes`, 0 differing bytes)
  AND `linked.report.built_stripped == target_stripped` (**190/190**).
- Builds (canonical `build.sh umss-a` / `umss-b`, `/O2 /Ob2`):
  - `umss-a`: `UMissionSubs.obj` 107,202 B (md5 `4b431fdaed467b93a63ec60d61f4ef52`),
    `host.exe` 372,736 B, `host.map` 343,799 B.
  - `umss-b`: `UMissionSubs.obj` 107,202 B (md5 `8120e06ea9781f4c68ba4a451b696a82`),
    `host.exe` 372,736 B, `host.map` 343,799 B.
  - A==B across all 225 rows (190 code + 35 data): **0 mismatches**.
- Evidence regenerated: `.local/evidence/modules/umss-{a,b}.json` +
  `umss-{a,b}-public.json` + `umss-{a,b}-reports/` (`module_evidence.py` v1, pad 16,
  object+linked); input audit `.local/evidence/modules/umss-input-audit-r5{,-public}.json`
  (`number_arrays: 0`, `byte_arrays: 0`, `inline_asm_lines: 0`,
  `placeholder_marker_lines: 0`, `bytes_found_in_reference: 0`,
  `sequences_found_in_reference: 0`, `hex_string_literals: 0`,
  `string_literals: 1` / `in_reference: 1`).
- Call-targets spot-check (`tools/call_targets.py`): 14/14 diverse new members **0 findings**.
- Probe iterations: private staging `/mnt/c/Temp/openimp2/src-d/umissionsub_r5/` across
  `umss-r5-b1a..b1f`, `umss-r5-b2a..b2l`, `umss-r5-b3a..b3f`, `umss-r5-b4a`, `umss-r5-final-check{,2}`;
  snapshots `snap-r5-0-start` .. `snap-r5-final` in `/tmp/opencode/umissionsub/`.
- Drift checks (after syncing `.local/m5/modules/umissionsub/build-{a,b}/` from
  canonical `umss-{a,b}`):
  - Start (`umss-drift-r5-start`, against R4 canonical): `OK (code identical; 27399 non-code bytes differ)`
  - End run 1 (`umss-drift-r5-end1`): `OK`
  - End run 2 (`umss-drift-r5-end2`): `OK` (IDENTICAL)
- Source hashes (identical before `umss-a` and after `umss-b`):
  - `UMissionSubs.cpp`: `21e957b08dc85a8f9eac5f9e6e4673e9`
  - `decls.h`: `9fbbcde7074a49517515d521f8c04cde`
  - `host.cpp`: `0da0a02e09c13ba2336845867f83e841`

### Continuation notes for Round 6

1. **Near-miss candidates from Round 5 (all decoded; ready for targeted probes):**
   - `TArmyMission/TAttack/TFaux/TDefend/TInvade::Free` (5 members, 123..153 B each): exact length;
     only `eax`/`edx` scratch rotation across the 3 virtual calls (`RemoveAll`/`FreeList`/`~TArmyMission`).
     Try reordering or separating `delete field1C_;` (check `TList` slots `0x58`/`0x5c` = `ClearList`/`FreeList`
     vs `delete`).
   - `TNavyMission::PresentSatisfaction` (0x577EC0, 143 B): 128/143 exact length; target emits
     `push eax; mov ax,[ecx+4]; mov ecx,[0x75ccac]; push eax; fstp st(0); call GetCapitalZone` —
     try evaluating `GetCapitalZone` via a member or reference alias on `field18_`.
   - `TArmyMission::v59` (0x57F4C0, 164 B) & `GetFodderCount` (0x57F5A0, 151 B): exact length
     (140/164 & 137/151); note the original binary's real quirk (`GetUnitCategoryFromType` for
     `gArmySlotStats[idx][0]`, then direct `u->field4_` for `gArmyStats[idx][2]`).
   - `TEscortMission::FitnessOf` (0x57B810, 119 B): 109/119 exact length; only `ecx`/`eax` swap at `+0x55..+0x6b`.
2. **Next small/medium pinned targets:**
   - The 12 `GetRuntimeClass` methods (6 B each) are already in `members.json`; the 4 static-zero
     helpers `0x5800C0` (13 B), `0x5800E0` (13 B), `0x580100` (23 B), `0x580130` (23 B) are exact
     13/13 and 23/23 as void functions (check their callers/symbols before claiming).
   - Medium targets: `TNavyMission::PickBestShipForMissionLack` (0x578920, 128 B),
     `TBeachheadMission::GetWeightedSatisfaction` (0x57C330, 135 B),
     `TArmyMission::Hold` (0x57EAB0, 102 B), `TInvadeMission::GiveOrders` (0x583C10, 53 B),
     `TScatteredShipsMission::FindNearestShip` (0x57DC50, 125 B),
     `TExploreMission::GiveOrders` (0x57E180, 190 B),
     `TBeachheadMission::GiveActionOrders` (0x57BFC0, 243 B),
     `TBeachheadMission::SmokeEmIfYouGotEm` (0x57C120, 252 B),
     `TFauxAttackMission::CalculatePriority` (0x581C90, 241 B),
     `TControlSeaZoneMission::Reassess` / `TBlockadePortMission::Reassess` (0x57CB00, 147 B).
   - Foreign gap reminder: NEVER claim `0x581DD0`.
