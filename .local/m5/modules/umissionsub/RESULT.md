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
