# UCountryAuto.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND (the fifth)

Unit: **`D:\Epsilon\Cross\UCountryAuto.cpp`** — the TAutoGreatPower TU (the computer-player
AI great power). Status: **round-1 ship list COMPLETE — 5/5 code members exact
(exact_outside_relocations, 177/177 unmasked bytes) + 3/3 data rows exact (1 raw + 2 exact
outside relocations, 28/28 unmasked bytes), on probe 2** (probe 1 missed by one spare-array
byte; zero scheduler probes — every diff was the single layout shift). ~76 code publics
remain (the continuation map with pinned addresses is §7); this is a PARTIAL bootstrap by
design — the TU is dominated by the AI logic of one huge class (83 unique earlier-map code
publics, ~30.5 KB in the earlier build, larger in the pinned build).

## Why this unit

The five preferred units, ranked by the two census metrics (earlier-build code publics and
runtime-record count): **UCountryAuto 81+6 publics / 1 record**, UHelpMgr 109+22 / 8,
USetupScreens 171 / 17, UNavy 216 / 4, UTradeViews 120+27 / 14 (UTradeViews additionally
excluded by the running U*Views lane). Decisive facts recorded up front:

1. **One runtime record with a complete decode map** — census record `TAutoGreatPower`
   @0x6fe2f8 {name → 0x74b53c "TAutoGreatPower", size 3584, schema 0xFFFF, create ILT
   0x402801 → 0x515250, base &classTGreatPower @0x6fd4f0, next 0} — the DYNCREATE flavor
   (const `@@B`), the uassetmgr/mcappcommand shape.
2. **Census attribution corrections (report these, do not repeat them)**: the census's
   "TTurnStartEvent, TLandSaleEvent, TPort (probable)" for UCountryAuto.cpp are WRONG — the
   earlier-build map owns all three classes' publics to **UCountry.obj**; "TCivMgr
   (possible)" belongs to **UCivMgr.obj**. UCountryAuto.obj registers exactly one class.
3. **Every base class is a known framework shape**: TAutoGreatPower → TGreatPower →
   TCountry → TObject (colink3 canonical root, record @0x747828, schema 1), all verified in
   the pinned vtable spine (slots 2..9 of ??_7TAutoGreatPower = TObject::Serialize 0x499770,
   AssertValid 0x4144b0, Dump 0x4144d0, own WriteTo/ReadFrom/Free, Clone 0x484d00,
   ShallowClone 0x423a10).
4. The earlier-map UCountryAuto.obj seg2 publics are exactly {classTAutoGreatPower,
   ??_7TAutoGreatPower} — the key-function rule predicts our TU emits exactly these two
   data objects and nothing else. Verified: our object's .rdata = 24 B (record) + 872 B
   (vtable) + the string, nothing more.

## Anchors (pinned image, sha256
63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279 — verified before every
read and every evidence run)

1. Record **?classTAutoGreatPower@TAutoGreatPower@@2UCRuntimeClass@@B @ 0x6FE2F8** (see
   above).
2. **??_7TAutoGreatPower @@ 0x6FE508, 218 slots (872 B)**, ending on a zero dword.
   Spine composition: slots 0..9 = the TObject spine (0 and 1 are this TU's
   GetRuntimeClass/scaler), slots 10..60 = TCountry's 51 own virtuals (measured from
   ??_7TCountry @0x6fd970, 61 slots), slots 61..215 = TGreatPower's 155 own virtuals
   (??_7TGreatPower @0x6fdac8, 216 = TC's 61 + 155), slots 216..217 = TAutoGreatPower's
   own additions. TGreatPower overrides 21 TCountry slots (14, 17, 20, 22, 23, 24, 29, 30,
   33..41, 43, 44, 52, 57) and inherits 10..60 otherwise; TAutoGreatPower overrides 46
   spine slots and adds 2.
3. create ILT 0x402801 → **CreateObject @ 0x515250**; the TU's pinned window starts there
   and extends past 0x51f000 (csv density; end boundary not yet established).
4. ??0TGreatPower = **0x503090** (UCountry.obj region; both our ctor COMDAT and
   CreateObject's inlined copy call it through ILT 0x4017b2). It stores ??_7TGreatPower
   0x6fdac8 and calls ??0TCountry via ILT 0x4014bf.
5. The two build-ladders differ (the pinned build is a different revision, the
   uassetmgr round-1 finding again): the pinned member order around
   CreateObject/??0/??1/Free is CreateObject 0x515250, slot-150 fn 0x5152f0, slot-213 fn
   0x515310, GetRuntimeClass 0x515330, ??0 0x515350, scaler 0x515380, ??1 0x5153b0,
   [80-B gap] 0x5154a0, Free 0x515880, ReadFrom 0x515910, WriteTo 0x515a30 — the earlier
   build had IsEnemiesWith/AccrueInterest between CreateObject and GetRuntimeClass and
   IAutoGreatPower before Free. Do NOT map earlier addresses by constant delta; re-pin by
   xref/vtable per member.

## Member table (round 1: 5 code + 3 data — all exact)

| # | member | target entry | size | verdict | state |
|---|--------|--------------|------|---------|-------|
| 1 | `?CreateObject@TAutoGreatPower@@SGPAVCObject@@XZ` | 0x00515250 | 113 | CLEARED (macro; SEH new + inlined ctor call) | **exact** |
| 2 | `?GetRuntimeClass@TAutoGreatPower@@UBEPAUCRuntimeClass@@XZ` | 0x00515330 | 6 | CLEARED (macro: `mov eax,0x6fe2f8; ret`) | **exact** |
| 3 | `??0TAutoGreatPower@@QAE@XZ` | 0x00515350 | 28 | CLEARED (see audit) | **exact** |
| 4 | `??_GTAutoGreatPower@@UAEPAXI@Z` | 0x00515380 | 30 | CLEARED (macro scaler; ??1 via ILT; nafxcw operator delete 0x6a73e1) | **exact** |
| 5 | `??1TAutoGreatPower@@UAE@XZ` | 0x005153b0 | 80 | CLEARED (see audit) | **exact** |
| d1 | `?classTAutoGreatPower@TAutoGreatPower@@2UCRuntimeClass@@B` | 0x006fe2f8 | 24 | CLEARED (size 3584, schema 0xFFFF, next 0; name/create/base relocations) | **exact** (outside relocations) |
| d2 | `??_7TAutoGreatPower@@6B@` | 0x006fe508 | 872 | CLEARED (218 slots, all relocations) | **exact** (outside relocations) |
| d3 | `??_C@_0BA@FLIB@TAutoGreatPower?$AA@` | 0x0074b53c | 16 | CLEARED (mangle byte-identical to the earlier map, content hash FLIB) | **exact raw** |

Byte totals (module_evidence, both canonical builds): functions 5 compared / 5
exact_outside_relocations, 177 bytes compared / 177 equal, 80 relocation bytes masked, 0
missing; data 3 objects, 28 bytes compared / 28 equal, 1 raw exact + 2 exact outside
relocations, 884 relocation bytes. Linked diagnostic: 5 compared, 0 exact (host addresses
differ — diagnostic only).

## Semantic audits (paper-first; verdicts recorded before the builds)

**CreateObject** — CLEARED (macro): full SEH frame (push -1, handler 0x6d797a, fs:0 — the
frame exists because the inlined ctor makes an opaque cross-TU call, the uanimator
TAnimator SEH trigger), `push 0xE00` (sizeof, from the record) → operator new 0x6a73a5 →
null-check (`test esi,esi; je` + EH state [esp+0x10]=0) → `mov ecx,esi; call ILT→0x503090`
(??0TGreatPower) → `mov DWORD [esi+0xdec],0` (the ctor's member-initializer store) →
`mov [esi],0x6fe508` (vptr) → return / xor eax,eax. Spelling: the plain
IMPLEMENT_DYNCREATE macro + the out-of-line ctor below.

**??0TAutoGreatPower** — CLEARED: 28 B COMDAT `push esi; mov esi,ecx; call ILT→??0TGreatPower;
mov DWORD [esi+0xdec],0; mov [esi],vptr; mov eax,esi; pop esi; ret`. **The fdec_ store sits
BETWEEN the base-ctor call and the derived vptr — a member-initializer-list store, not a
body store** (the cdib init-list rule, confirmed in the cross-TU-base-call context; a body
store would follow the vptr, the uanimator TAnimator shape). Spelling:
`TAutoGreatPower::TAutoGreatPower() : fdec_(0) {}` — declared in-class, defined
out-of-line (the COMDAT exists and CreateObject inlines it). CreateObject's inlined copy
reproduced from the same spelling, including the ILT-style call and the store order.

**??1TAutoGreatPower** — CLEARED: 80 B, full SEH frame, state var 1→0 (two protected
scopes): `~CString` at +0x08 (nafxcw 0x6a753d), `~CString` at +0x04, then the collapsed
`mov [esi],??_7CObject(0x7187a4); ret`. **NO ??1TGreatPower / ??1TCountry calls — the
whole base-dtor chain is implicitly-defined and inline, flattening two levels** (the
cdib/uassetmgr trivial-dtor-chain collapse, one level deeper than previously recorded):
TCountry's two CStrings are destroyed in REVERSE declaration order (+8 first), TGreatPower's
own members are all POD so its dtor contributes nothing, TObject collapses to the vptr
restore. Consequence for the model: TCountry declares NO user dtor, c04_ before c08_,
TGreatPower adds only POD members, TAutoGreatPower declares no dtor. Our implicit dtor
reproduced all 80 bytes on the first byte-compare.

**GetRuntimeClass / ??_G** — CLEARED (macro), canonical shapes, byte-exact.

**Layouts (owner knowledge; sizes from the records, offsets from the members)**
- TCountry 516 (0x204): vptr; CString +0x04; CString +0x08 (both destroyed by the ??1
  chain); +0x0c..+0x203 unmeasured (UCountry.obj's module owns the real layout).
- TGreatPower 3280 (0xcd0): three sub-object pointers +0x204/+0x208/+0x20c (the AI bodies
  dispatch through their vtables: m204 slot 33 with 3 args, slots 31/32, slot 37; m208 slot
  47; m20c slot 12); byte flag array at +0xba4 (indexed by a long country id — slot 150);
  ??0TGreatPower (0x503090) additionally stores +0x130 dword and +0x216/+0x218/+0x220
  words; the rest unmeasured.
- TAutoGreatPower 3584 (0xe00): long fdec_ +0xdec (ctor-init 0, member-initializer list);
  word array at +0xcba (slot 216 adds 4 per short arg); +0xcd0..+0xdeb and +0xdf0..+0xdff
  unmeasured.

## Framework conventions used (nothing invented)

- colink3's canonical tobject.h verbatim; DECLARE/IMPLEMENT_DYNCREATE for the record/
  CreateObject/GetRuntimeClass triple (const record, schema 0xFFFF — no operator>>,
  no `_$E` machinery; members.py asserts the built object emits none).
- The 218-slot vtable emitted by the key-function rule (uanimator mechanism 4): this TU
  defines GetRuntimeClass out-of-line, so it is the class's key TU — the object's .rdata
  carries exactly the record + the vtable + the string, as the earlier map's seg2 says.
- The TCountry/TGreatPower spine is a **filler model** (the uassetmgr TSimMgr precedent):
  every slot 10..215 declared (TCountry `v10..v60`; TGreatPower overrides 21 of them and
  owns `v61..v215`), each with a host stub body, so every vtable byte stream is
  relocation-for-relocation identical; the real NAMES live in UCountry.obj's future
  module. TAutoGreatPower's own additions: `OfferBogusMaterial(short)` at 216 (the only
  addition with a surviving earlier-map name) and `v217` (its body reads fdec_).

## New corpus mechanisms learned (this round)

1. **The init-list store precedes the derived vptr even under an opaque cross-TU base-ctor
   CALL** — fdec_'s store sits between `call ??0TGreatPower` and the vptr store in BOTH the
   COMDAT and CreateObject's inlined copy. Extends cdib's rule (which was same-TU) and
   sharpens the uanimator contrast: init-list ⇒ before the vptr, body ⇒ after.
2. **The implicit-dtor chain flattens two levels with no intervening calls** — the derived
   implicit dtor inlines the base's implicit inline dtor across TWO base levels, destroying
   the grandbase's CStrings directly and collapsing to the single CObject vptr restore.
   A SPARE-ARRAY MISCOUNT IS A THREE-SITE SYMPTOM: the record's size field, CreateObject's
   `push sizeof`, and the ctor's field displacement all shift together (probe 1 showed
   exactly those 3 unmasked bytes + 2 in ??0; one byte in decls.h fixed all four).
3. **Twin-slot re-emission**: a virtual whose base implementation is an in-class inline can
   occupy a DIFFERENT address per TU with a byte-identical body — ??_7TAutoGreatPower slot
   150 (0x5152f0) and ??_7TGreatPower slot 150 (0x5032c0) hold the same 14 bytes
   (`mov eax,[esp+4]; mov al,[ecx+eax+0xba4]; ret 4`). An AG≠GP slot is therefore NOT proof
   of an override by itself; check the bytes before counting overrides. (The 46-override
   count above survives: the other 45 differ in body.)
4. Census corrections travel with the module: TTurnStartEvent/TLandSaleEvent/TPort are
   UCountry.obj's; TCivMgr is UCivMgr.obj's; UCountryAuto registers only TAutoGreatPower.

## Evidence (build-a and build-b identical results; objects differ in exactly 1 byte = COFF timestamp)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before each
  read and each evidence run).
- Artifacts: `.local/evidence/modules/{ucau-a.json,ucau-a-public.json,ucau-b.json,
  ucau-b-public.json,reports-ucau-a/,reports-ucau-b/,input_audit_ucau_private.json,
  input_audit_ucau_public.json}`. Input audit: 0 byte arrays, 0 hex literals, 0 inline asm,
  0 number arrays, 0 bytes found in the reference — pure C++ (the only literal is the
  class-name string the record references).
- Probe history: ucau-r1-p1 (TCountry sizeof 512 — 3+1 unmasked diffs, all the one layout
  shift), ucau-r1-p2 (exact) under /mnt/c/Temp/openimp2/build/; canonical builds
  ucountryauto-a/b; scratch + snapshots (md5s): /tmp/opencode/ucountryauto/.
- Drift check: OK twice (ucau-drift-x1/x2, throwaway tags; canonical dirs untouched).
- Source md5s at ship time: UCountryAuto.cpp 2d76649d95df20e40df92a6660a22f96, decls.h
  1a78843890ef6454457d211976cc5382, host.cpp 7c7110d65699098fb35d83c1ba9b4687.

## 7. Continuation map — the 53 TAutoGreatPower-implemented slots (pinned)

Slot → pinned entry (v = vtable-pinned, certain). All bodies UNDECODed this round (host
stubs); name hypotheses from the earlier-map (name,sig) twins + shape audits, recorded as
REASONED, not proven.

| slot | pinned | bytes | name hypothesis / notes |
|---|---|---|---|
| 5 | 0x515a30 | ? | WriteTo(TStream*) — earlier-map mangle certain |
| 6 | 0x515910 | ? | ReadFrom(TStream*) — mangle certain; needs the TStream API (uanimator note) |
| 7 | 0x515880 | 100 | Free() — mangle certain |
| 22 | 0x51cae0 | ? | TC-declared override; twin set A (below) |
| 23 | 0x51cb00 | ? | TC-declared override; twin set A |
| 24 | 0x51ca60 | 81 | TC-declared override; twin set A |
| 29 | 0x51cb20 | 166 | TC-declared override; twin set A |
| 30 | 0x51cc00 | 73 | TC-declared override; twin set A |
| 38 | 0x518e70 | ? | TC-declared override; twin set A |
| 40 | 0x519220 | 87 | **ReplyToTradeOffer(bool)(FFFF)** — arity-unique: bool return + ret 0x10; body: m204-slot39(arg4) gate, then m204 slot 33(arg1,arg3,arg4) or own slot 125(...); returns false both paths |
| 41 | 0x5193a0 | 123 | TC-declared override; twin set A |
| 43 | 0x519500 | 53 | TC-declared override; twin set A |
| 52 | 0x51cdd0 | ? | TC-declared override; twin set A |
| 63 | 0x515b90 | ? | GP-own override; twin set B |
| 67 | 0x516bc0 | ? | GP-own override; twin set B |
| 79 | 0x518dc0 | ? | GP-own override; twin set B |
| 83 | 0x519170 | 6 | EMPTY `ret 4` — 1-arg void twin (SetEnemy/StopBeingEnemiesWith/BecomeVassalOf/LoseProvince/AddProvince/AddColony/BecomeProtectorateOf) — ambiguous |
| 84 | 0x519190 | 6 | EMPTY `ret 4` — same candidate set |
| 85 | 0x5191b0 | 6 | EMPTY `ret 4` — same candidate set |
| 104 | 0x519130 | 14 | fwd: `jmp m208->slot47` |
| 105 | 0x519150 | 14 | fwd: `jmp m20c->slot12` |
| 107 | 0x519090 | ? | GP-own override; twin set B |
| 113 | 0x515bb0 | 292 | GP-own override; twin set B |
| 115 | 0x5191f0 | 30 | `m204->slot31(); m204->slot32();` |
| 120 | 0x518ec0 | 362 | GP-own override; twin set B |
| 123 | 0x5191d0 | 1 | EMPTY `ret` — 0-arg void twin (MoveArmy/MoveCivilians/RememberTradeBids/SetTradeBids/EndTradePhase/InitializeTradeStatus/ReplyToDiplomacyOffers/ShowDiplomacyNotices/SorryYouLose/PrepForTurn/SetCityPolicies/ConsiderNewMission/AnnounceNewUnits/CalculatePotentials) — ambiguous |
| 130 | 0x5192a0 | 123 | GP-own override; twin set B |
| 133 | 0x519370 | ? | GP-own override; twin set B |
| 144 | 0x519550 | ? | GP-own override; twin set B |
| 145 | 0x519470 | 107 | GP-own override; twin set B |
| 147 | 0x51c790 | ? | GP-own override; twin set B |
| 148 | 0x51c880 | ? | GP-own override; twin set B |
| 149 | 0x51c990 | 111 | GP-own override; twin set B |
| 150 | 0x5152f0 | 14 | **IsEnemiesWith(long)->bool** — body twin of GP's 0x5032c0: byte flag array at this+0xba4[id] (mechanism 3) |
| 151 | 0x51ca20 | ? | GP-own override; twin set B |
| 181 | 0x519980 | 573 | GP-own override; twin set B |
| 183 | 0x519c50 | 182 | GP-own override; twin set B |
| 184 | 0x519570 | 451 | GP-own override; twin set B |
| 185 | 0x5197c0 | ? | GP-own override; twin set B |
| 186 | 0x51c750 | 40 | AnnounceLater(FFF) candidate: calls own slot 149 with a short, then GP 0x50f740 (its own slot-186 default) with 3 args, ret 0xc |
| 200 | 0x51c4b0 | 518 | GP-own override; twin set B |
| 202 | 0x51ef80 | 5 | pure forward `jmp 0x51d970` (the declaration/definition split; 0x51d970 = 145 B, csv) |
| 205 | 0x51cc70 | 216 | GP-own override; twin set B |
| 209 | 0x515b40 | ? | GP-own override; twin set B |
| 211 | 0x51d350 | 910 | GP-own override; twin set B |
| 212 | 0x51d7d0 | 147 | GP-own override; twin set B |
| 213 | 0x515310 | 3 | `xor al,al; ret` — bool() twin: **AccrueInterest OR HasEnemy — AMBIGUOUS**; GP's default 0x505b20 is a complex gSimMgr-reading function (reads 0x75a5b8+0xa4), so the override is a genuine constant-false |
| 214 | 0x51cd90 | ? | GP-own override; twin set B |
| 215 | 0x51cdb0 | ? | GP-own override; twin set B |
| 216 | 0x518df0 | ? | **OfferBogusMaterial(short)** — `movsx eax,di; add WORD [esi+eax*2+0xcba],4`, then own slot 37 twice; the only addition with a surviving name |
| 217 | 0x51d2c0 | 111 | own addition (unnamed); body reads fdec_ (+0xdec) into a 16-byte local and calls 0x49bf40 — decode before naming |

Twin set A (TCountry-declared slots 22,23,24,29,30,38,40,41,43,52 — 10 names, one per slot,
pairing open): AddNoticeFrom(FF), AddOfferFrom(FF), AddProvince(J),
BecomeProtectorateOf(J), BecomeVassalOf(J), CalculatePotentials(), LoseProvince(J),
PrepareToDie(), PurchaseItem(FFF), ReplyToTradeOffer(FFFF — placed at 40 above).
Twin set B (TGreatPower-own slots — 36 names, pairing open): AccrueInterest(), AddColony(J),
AnnounceLater(FFF), AnnounceNewUnits(), CityNotice(CStr255&), ConsiderAllianceOfferFrom(J),
ConsiderNewMission(), ConsiderVassalOfferFrom(J), ConsiderWarOfAlliance(JJD),
ConsiderWarOfIntervention(JJ), DeclareWarOn(JFJ), DefenseNotice(CStr255&), EndTradePhase(),
ForeignNotice(CStr255&), HasEnemy(), InitializeTradeStatus(), IsEnemiesWith(J — placed at
150), MoveArmy(), MoveCivilians(), PleaseSell(FF), PrepForTurn(), RememberTradeBids(),
ReplyToDiplomacyOffers(), SetAutoOrders(AIDistanceMap*), SetCityPolicies(),
SetCivilianOrders(AIDistanceMap*), SetDiplomacyPolicyTo(FF), SetEnemy(J), SetTradeBids(),
ShowDiplomacyNotices(), SorryYouLose(), StopBeingEnemiesWith(J) — 33 named + the three
empty-slot functions above fill to 36.

## 8. Continuation notes (next lane on this module)

1. **Cheapest exact wins**: the 6 empty/tiny slot functions (83/84/85/123/213) are
   shape-exact but NAME-ambiguous — a single cross-TU caller through the vtable slot
   (`call [reg+disp]` at the right displacement) pins each name; scan reconstructed modules'
   sources first (a `->OfferBogusMaterial`-style call site in shipped code is instant
   proof), else disassemble the GP-side default and match semantics.
2. **The twin-set pairing** (§7): decode order should follow bodies, not the earlier ladder
   (the pinned build reordered). Each decoded body + its slot position names one twin;
   propagate the same name to the TGreatPower spine slot (same (name,sig)) so the future
   UCountry.obj module inherits the map.
3. **The TGreatPower members defined in THIS TU** (earlier-map publics of UCountryAuto.obj,
   none decoded): virtuals GetSeaCapacityNeed, SetTransportOrders, GetMNOwnedResource,
   RecruitOrTrain, AdjustOutputControls, SetIndustryOrders, GetItemTechDesire,
   SetTechnologyOrders, DetermineTradeBid, SetDiplomacyPolicies, CalculateNavalStrategy;
   non-virtuals ScoreTech, GetDefenseMinister (2944 B — the TU's biggest member),
   IAutoGreatPower (the interface init, ~992 B earlier-gap), CreateInitialMissions,
   CreateMission, RemoveMission, GetMissionCreationRatio, SetProvinceStatus ×2,
   GetProvinceProduct ×2, GetSeaZoneProduct, AssignZoneStatus, SetConquerLust; free
   functions ItemValueCompareFunction, ItemWarehouseCompareFunction, GetGPTechStatus,
   TestDoWeHaveAnyStuff. None are pinned to target addresses yet (no vtable slots — pin by
   xref from the decoded neighbors; the TU window runs from 0x515250 past 0x51f000).
4. **Identify m204_/m208_/m20c_** (the three sub-manager pointers): m204's class has ≥37
   slots (slot 33 called with 3 args, slots 31/32, 37, 39); their construction likely sits
   in IAutoGreatPower. Their vtables + the Init patterns name them; the uassetmgr slot-33
   episode (gSimMgr) is the precedent for resolving one dispatch.
5. **TStream API needed** for WriteTo/ReadFrom (same dependency as uanimator's
   continuation; check wassetmgr/mcappstream's reconstructed model).
6. **__FILE__ literal** `D:\Epsilon\Cross\UCountryAuto.cpp` @0x749b6d arrives with the
   member that Break()s (likely CreateInitialMissions or one of the Consider* paths).
7. The TCountry/TGreatPower filler declarations in decls.h are per-TU stand-ins: when the
   UCountry.obj module bootstraps, its decls own the real layouts (516/3280-byte chains),
   and this module's spares collapse into them (the colink4 per-TU completion pattern).

## Round 2

Status: **36/36 shipped code members exact (`exact_outside_relocations`, 1,082/1,082 unmasked
bytes, 17 raw exact, 180 relocation bytes, 0 missing) + 3/3 data rows exact (1 raw + 2 exact
outside relocations, 28/28 unmasked bytes, 884 relocation bytes), on both canonical builds
`ucountryauto-a` and `ucountryauto-b`** (+31 exact code members over Round 1's 5/5; zero
regressions on the 5 debut members or 3 data rows; 36/36 exact members also verified 36/36
MATCH by `tools/call_targets.py`). Nine additional semantically decoded functions remain in
`UCountryAuto.cpp` (excluded from `members.json` so the shipped object total remains strictly
100% exact / monotone) while their small residual scheduler/layout walls are documented below.

### Target & Staging Verification

- Pinned target: `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe`,
  4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
  (verified before read and before canonical evidence runs).
- Staging safety: `build.sh` and `compile.sh` now stage ONLY `UCountryAuto.cpp`, `decls.h`, and
  `host.cpp` into `/mnt/c/Temp/openimp2/src-d/Epsilon/Cross/` (no wildcard copying over other
  modules' headers).

### 1. Resolved Slot Names, Tiny/Empty Slots, and Twin Sets A & B

Every open slot in §7 — including all 6 tiny/empty slot overrides (`83/84/85/123/213`, plus
`144/214/215`), all 10 Twin Set A slots, and the open Twin Set B slots — was resolved from
base-class disassembly (`??_7TGreatPower @0x6fdac8`, `??_7TCountry @0x6fd970`,
`??_7TMinor @0x6fded8`), cross-TU caller scans (`TCity`, `THelpMgr`, `UDiplomacyMgr`,
`UMultiCountry`), and `UMultiCountry` override alignment (`TProxy/THost/TClient/TRemoteGreatPower`),
then propagated into `TCountry` / `TGreatPower` / `TAutoGreatPower` in `decls.h`:

| slot | disp | pinned AGP | bytes | resolved name & signature | proof |
|---|---|---|---|---|---|
| 20 | +0x050 | 0x50f060 (inh) | 94 | `char SetDiplomacyPolicyTo(short, short)` (TC) | GP slot 133 forwards directly to TC slot 20 (`0x4ff270`); called by `DoWarSupportEvent` (`0x50f7b2`) |
| 22 | +0x058 | 0x51cae0 | 13 | `void BecomeProtectorateOf(long)` (TC) | forwards to GP `0x50b060`; sets `[+0x12e]=nation+100` |
| 23 | +0x05c | 0x51cb00 | 13 | `void BecomeVassalOf(long)` (TC) | forwards to GP `0x50b370` |
| 24 | +0x060 | 0x51ca60 | 81 | `void PrepareToDie()` (TC) | calls GP `0x50ae50`, clears `+0xcd0/+0xce2/+0xd7a`, calls slot 217 (`KillMissions`) |
| 29 | +0x074 | 0x51cb20 | 166 | `void LoseProvince(long)` (TC) | removes matching mission from `fdec_`, clears `provinceStatus_[prov]`, calls GP `0x50f0e0` |
| 30 | +0x078 | 0x51cc00 | 73 | `void AddProvince(long)` (TC) | calls GP `0x50f180`, sets `provinceStatus_[prov]`, calls `CreateMission(3, prov, 0, -1)` |
| 38 | +0x098 | 0x518e70 | 60 | `void PurchaseItem(short, short, short)` (TC) | accumulates negative buy bids in `[+0xcba+item*2]` for `11..19`, calls GP `0x509fb0` |
| 40 | +0x0a0 | 0x519220 | 87 | `char ReplyToTradeOffer(short, short, short, short)` (TC) | gates on slot 39 `StillBuyingItem(b)`, calls `m204_->slot33` or slot 125 `AddToDealBook` |
| 41 | +0x0a4 | 0x5193a0 | 135 | `void AddOfferFrom(short, short)` (TC) | switch on `-300/-296/-299`, calls `TDiplomacyMgr::HasAllies`, `TNewsMgr::0x5a8190`, or GP `0x50b720` |
| 43 | +0x0ac | 0x519500 | 53 | `void AddNoticeFrom(short, short)` (TC) | if `kind==0x131` calls slot 149 `SetEnemy`, then GP `0x50b5c0` |
| 52 | +0x0d0 | 0x51cdd0 | 5 | `void CalculatePotentials()` (TC) | `jmp` thunk -> GP `0x505fb0` -> TC `0x502040` |
| 63 | +0x0fc | 0x515b90 | 5 | `void PrepForTurn()` (GP) | `jmp` thunk -> GP `0x505170` |
| 67 | +0x10c | 0x516bc0 | 22 | `void SetCivilianOrders(AIDistanceMap*)` (GP) | forwards to `m208_->slot49(map)` (`AutoCivilianOrders`); GP default `0x5089f0` is `ret 4` |
| 79 | +0x13c | 0x518dc0 | 22 | `void SetCityPolicies()` (GP) | if `fieldb9c_` tail-jumps `m208_->slot14()` (`SetCityPolicies`) |
| 83 | +0x14c | 0x519170 | 3 | `void CityNotice(CString&)` (GP) | **RESOLVED**: GP `0x50c700` posts notice type 2; callers pass map click `POINT*` (`0x52a7af`) |
| 84 | +0x150 | 0x519190 | 3 | `void DefenseNotice(CString&)` (GP) | **RESOLVED**: GP `0x50c770` posts notice type 1 (identical shape, type=1) |
| 85 | +0x154 | 0x5191b0 | 3 | `void ForeignNotice(CString&)` (GP) | **RESOLVED**: GP `0x50c7e0` posts notice type 0 (identical shape, type=0); `ret 4` |
| 104 | +0x1a0 | 0x519130 | 14 | `void MoveCivilians()` (GP) | tail-jumps `m208_->slot47()` (`MoveCivilians`) |
| 105 | +0x1a4 | 0x519150 | 11 | `void MoveArmy()` (GP) | tail-jumps `m20c_->slot12()` (`MoveArmy`) |
| 107 | +0x1ac | 0x519090 | 113 | `void InitializeTradeStatus()` (GP) | zeroes `+0x220`, `+0xb04..+0xb1c`, `tradeOffers_[28]`, and `[+0x404 + j*0x70 + i*4]` |
| 113 | +0x1c4 | 0x515bb0 | 292 | `void SetAutoOrders(AIDistanceMap*)` (GP) | decoded head & earlier-map match (kept host-stubbed in R2 for Round 3) |
| 115 | +0x1cc | 0x5191f0 | 30 | `void SetTradeBids()` (GP) | calls `m204_->slot31()` (`SetBuyPriorities`) then `m204_->slot32()` (`SetTradeBids`) |
| 120 | +0x1e0 | 0x518ec0 | 362 | `void PleaseSell(short, short)` (GP) | calls slot 216 `OfferBogusMaterial` at `0x518f45` (kept host-stubbed in R2 for Round 3) |
| 123 | +0x1ec | 0x5191d0 | 1 | `void RememberTradeBids()` (GP) | **RESOLVED**: GP `0x509f00` copies 28 shorts `[+0x0c..+0x43]` -> `[+0x2ea]`; called at end of `SetTradeBids` (`0x509cb8`) |
| 130 | +0x208 | 0x5192a0 | 123 | `void EndTradePhase()` (GP) | calls `m204_->slot34()` (`EndTradePhase`), deducts `extraBuy_[0..8]` from stockpile, calls GP `0x50a510` |
| 131 | +0x20c | 0x519340 | 22 | `void SetDiplomacyPolicies()` (GP, defined in this TU) | inherited by AGP (`AGP=GP`); kept for Round 3 |
| 133 | +0x214 | 0x519370 | 18 | `char SetDiplomacyPolicyTo(short, short)` (GP) | forwards `(nation, policy)` to GP `0x50a530` |
| 144 | +0x240 | 0x519550 | 1 | `void ShowDiplomacyNotices()` (GP) | **RESOLVED**: GP `0x50bc50` calls `0x75a668->slot18(id, 0x2103)`; empty `ret` |
| 145 | +0x244 | 0x519470 | 107 | `void ReplyToDiplomacyOffers()` (GP) | if `gSimMgr->field58_==1` calls `gPlayerState->0x587f80(id)`; loops `1..m_b24_->count_` calling `m204_->slot27(i)`, then slot 132 |
| 147 | +0x24c | 0x51c790 | 178 | `char HasEnemy()` (GP) | checks `enemies_[0..21]` & minor provinces, clears empty wars (Round 3 target) |
| 148 | +0x250 | 0x51c880 | 206 | (inlined helper — e.g. `HasEnemyOldWorld`, GP default `0x50ca40` = `xor al,al; ret`) | same minor loop as `HasEnemy`, plus `gSimMgr->IsActive(i) && GetNumOldWorldProvinces()>2` |
| 149 | +0x254 | 0x51c990 | 111 | `void SetEnemy(long)` (GP) | if `HasEnemy()`, calls `StopBeingEnemiesWith(i)` on non-allied active GPs; sets `enemies_[nation]=1` & `SetConquerLust(nation, 1)` |
| 150 | +0x258 | 0x5152f0 | 14 | `char IsEnemiesWith(long)` (GP inline twin) | `return enemies_[nation];` |
| 151 | +0x25c | 0x51ca20 | 37 | `void StopBeingEnemiesWith(long)` (GP) | clears `enemies_[nation]=0`, calls `SetConquerLust(nation, 0)` & slot 202 `ForgetSomeMissions()` |
| 181 | +0x2d4 | 0x519980 | 573 | `char ConsiderAllianceOfferFrom(long)` (GP) | earlier map & GP `0x50e840` (`xor al,al; ret 4`) |
| 183 | +0x2dc | 0x519c50 | 182 | `char ConsiderVassalOfferFrom(long)` (GP) | earlier map (`i UCountryAuto.obj`) & GP `0x5032e0` (`xor al,al; ret 4`) |
| 184 | +0x2e0 | 0x519570 | 451 | `eWarResp ConsiderWarOfIntervention(long, long)` (GP) | calls slot 186 (`DoWarSupportEvent`) |
| 185 | +0x2e4 | 0x5197c0 | 337 | `eWarResp ConsiderWarOfAlliance(long, long, char)` (GP) | calls slot 186 (`DoWarSupportEvent`) |
| 186 | +0x2e8 | 0x51c750 | 40 | `void DoWarSupportEvent(long, short, long)` (GP) | **RESOLVED** (Round 1 guessed `AnnounceLater` by arity — corrected!): calls `SetEnemy(from)` then GP `0x50f740` (which calls `TDiplomacyMgr::0x525400` and notifies overlords on kind `1`/`0x132`); called from `AddNoticeFrom`, `AcceptOffer`, `ConsiderWarOf*`, `SetDiplomacyPolicyTo` |
| 199 | +0x31c | 0x51c230 | 501 | `void ConsiderNewMission()` (GP, defined in this TU) | inherited (`AGP=GP`); Round 3 target |
| 200 | +0x320 | 0x51c4b0 | 518 | `void DeclareWarOn(long, short, long)` (GP) | calls `AssignZoneStatus()` (`0x51aea0`); Round 3 target |
| 202 | +0x328 | 0x51ef80 | 5 | `void ForgetSomeMissions()` (GP, in UCountryMission) | `jmp MReassess` (owned by `ucountrymission` module) |
| 205 | +0x334 | 0x51cc70 | 216 | `void AddColony(long)` (GP) | Round 3 target |
| 209 | +0x344 | 0x515b40 | 51 | `void SorryYouLose()` (GP) | posts `'lost'` via `gNewsMgr->0x5904d0('lost', id, -3, 0)` if `gSimMgr->field58_ != 0` |
| 211 | +0x34c | 0x51d350 | 910 | `void CalculateDefensiveNeeds()` (UCountryMission) | owned by `ucountrymission` |
| 212 | +0x350 | 0x51d7d0 | 147 | `void ReassessMissions(short)` (UCountryMission) | owned by `ucountrymission` |
| 213 | +0x354 | 0x515310 | 3 | `char AccrueInterest()` (GP) | **RESOLVED**: GP `0x505b20` computes interest/debt crisis (`0xde7`), returns `true` on bankruptcy; caller `0x5f8a45` invokes slot 209 `SorryYouLose()` when `AccrueInterest()` returns true |
| 214 | +0x358 | 0x51cd90 | 3 | `void AnnounceLater(short, short, short)` (GP) | **RESOLVED**: GP `0x50fc90` queues `{turn, a, b, c}` into `[+0xc58]` (`ret 0xc`); called from `TCity` & `THelpMgr` |
| 215 | +0x35c | 0x51cdb0 | 1 | `void AnnounceNewUnits()` (GP) | **RESOLVED**: GP `0x50fd00` drains `[+0xc58]` for `turn-1` and posts `TTurnStartEvent`s (`ret`) |
| 216 | +0x360 | 0x518df0 | 82 | `void OfferBogusMaterial(short)` (AGP own) | adds 4 to `[+0xcba+amt*2]`, stockpile, and trade offers |
| 217 | +0x364 | 0x51d2c0 | 111 | `void KillMissions()` (AGP own, UCountryMission) | owned by `ucountrymission`; called by `PrepareToDie()` |

### 2. Sub-Manager Class Identification (`m204_`, `m208_`, `m20c_`, `fdec_`)

Verified directly from `IAutoGreatPower` (`0x5154a0`, 757 B):
- **`m204_` (`+0x204`)** = **`TForeignMinister*`** (`sizeof 0x84`, vtable `0x7045b0`, ctor `0x5706f0`, init `0x570840`, `UMinister.obj`). Slots called from `UCountryAuto`: slot 14 (`+0x38` `SetBuyRequests`), slot 27 (`+0x6c` `ReplyToDiplomacyOffers(short)`), slot 31 (`+0x7c` `SetBuyPriorities`), slot 32 (`+0x80` `SetTradeBids`), slot 33 (`+0x84` `ReplyToTradeOffer(short,short,short,short)`), slot 34 (`+0x88` `EndTradePhase`).
- **`m208_` (`+0x208`)** = **`TCityInteriorMinister*`** (subclass of `TInteriorMinister`, `sizeof 0x3610`, vtable `0x6fb0b0`, ctor `0x4e4400`, init `0x4e4490`, `UCityMinister.obj`). Slots called from `UCountryAuto`: slot 14 (`+0x38` `SetCityPolicies`), slot 47 (`+0xbc` `MoveCivilians`), slot 49 (`+0xc4` `AutoCivilianOrders(AIDistanceMap*)`).
- **`m20c_` (`+0x20c`)** = **`TDefenseMinister*`** personality subclass (`sizeof 0xb8`, 5-way switch on arg4 `0..4`: vtables `0x6ff0d8` / `0x6ff120` / `0x6ff168` / `0x6ff1b0` / `0x6ff1f8`, ctors `0x51f680` / `0x51f9d0` / `0x51fcd0` / `0x51fff0` / `0x5202d0`, inits `0x51f700` / `0x51fa50` / `0x51fd50` / `0x520070` / `0x520350`, `UDefenseMinister.obj`). Slot called from `UCountryAuto`: slot 12 (`+0x30` `MoveArmy`).
- **`fdec_` (`+0xdec`)** = **`TZoneDesireList*`** (`sizeof 0x20`, vtable `0x6f3e70`, base vtable `0x6f31c0` with `CList` at `+0x04..+0x1f`, block size 10 at `+0x04`). `Free()` destroys its elements and deletes it; `PrepareToDie()` calls `KillMissions()` (slot 217); `LoseProvince()` iterates with `TZoneDesireIterator` (`0x49bf40`/`0x49bf80`/`0x49bfa0`) and calls `CList::Find` (`0x6a4918`) + `CList::RemoveAt` (`0x6a48bf`).
- Also pinned non-virtual **`TGreatPower::GetDefenseMinister()`** at **`0x5187f0`** (7 B: `mov eax, [ecx+0x20c]; ret`) — the `i UCountryAuto.obj` COMDAT emitted in this TU.

### 3. Round 2 Shipped Member Table (36 exact code + 3 exact data)

| # | member | target entry | built_stripped / target_stripped | unmasked eq/tot | verdict | state |
|---|--------|--------------|----------------------------------|-----------------|---------|-------|
| 1 | `?CreateObject@TAutoGreatPower@@SGPAVCObject@@XZ` | 00515250 | 113 / 113 | 81 / 81 | CLEARED (R1) | **exact** |
| 2 | `?GetRuntimeClass@TAutoGreatPower@@UBEPAUCRuntimeClass@@XZ` | 00515330 | 6 / 6 | 2 / 2 | CLEARED (R1) | **exact** |
| 3 | `??0TAutoGreatPower@@QAE@XZ` | 00515350 | 28 / 28 | 20 / 20 | CLEARED (R1) | **exact** |
| 4 | `??_GTAutoGreatPower@@UAEPAXI@Z` | 00515380 | 30 / 30 | 22 / 22 | CLEARED (R1) | **exact** |
| 5 | `??1TAutoGreatPower@@UAE@XZ` | 005153b0 | 80 / 80 | 52 / 52 | CLEARED (R1) | **exact** |
| 6 | `?AccrueInterest@TAutoGreatPower@@UAEDXZ` | 00515310 | 3 / 3 | 3 / 3 | CLEARED | **exact raw** |
| 7 | `?CityNotice@TAutoGreatPower@@UAEXAAVCString@@@Z` | 00519170 | 3 / 3 | 3 / 3 | CLEARED | **exact raw** |
| 8 | `?DefenseNotice@TAutoGreatPower@@UAEXAAVCString@@@Z` | 00519190 | 3 / 3 | 3 / 3 | CLEARED | **exact raw** |
| 9 | `?ForeignNotice@TAutoGreatPower@@UAEXAAVCString@@@Z` | 005191b0 | 3 / 3 | 3 / 3 | CLEARED | **exact raw** |
| 10 | `?RememberTradeBids@TAutoGreatPower@@UAEXXZ` | 005191d0 | 1 / 1 | 1 / 1 | CLEARED | **exact raw** |
| 11 | `?ShowDiplomacyNotices@TAutoGreatPower@@UAEXXZ` | 00519550 | 1 / 1 | 1 / 1 | CLEARED | **exact raw** |
| 12 | `?AnnounceLater@TAutoGreatPower@@UAEXFFF@Z` | 0051cd90 | 3 / 3 | 3 / 3 | CLEARED | **exact raw** |
| 13 | `?AnnounceNewUnits@TAutoGreatPower@@UAEXXZ` | 0051cdb0 | 1 / 1 | 1 / 1 | CLEARED | **exact raw** |
| 14 | `?MoveArmy@TAutoGreatPower@@UAEXXZ` | 00519150 | 11 / 11 | 11 / 11 | CLEARED | **exact raw** |
| 15 | `?BecomeProtectorateOf@TAutoGreatPower@@UAEXJ@Z` | 0051cae0 | 13 / 13 | 9 / 9 | CLEARED | **exact** |
| 16 | `?BecomeVassalOf@TAutoGreatPower@@UAEXJ@Z` | 0051cb00 | 13 / 13 | 9 / 9 | CLEARED | **exact** |
| 17 | `?IsEnemiesWith@TAutoGreatPower@@UAEDJ@Z` | 005152f0 | 14 / 14 | 14 / 14 | CLEARED | **exact raw** |
| 18 | `?MoveCivilians@TAutoGreatPower@@UAEXXZ` | 00519130 | 14 / 14 | 14 / 14 | CLEARED | **exact raw** |
| 19 | `?SetDiplomacyPolicyTo@TAutoGreatPower@@UAEDFF@Z` | 00519370 | 18 / 18 | 14 / 14 | CLEARED | **exact** |
| 20 | `?SetSeaZoneStatus@TAutoGreatPower@@QAEXJW4eMissionDesirability@@@Z` | 0051a770 | 18 / 18 | 18 / 18 | CLEARED | **exact raw** |
| 21 | `?GetProvinceProduct@TAutoGreatPower@@QAEMJW4eMissionType@@@Z` | 0051a7a0 | 20 / 20 | 16 / 16 | CLEARED | **exact** |
| 22 | `?SetCivilianOrders@TAutoGreatPower@@UAEXPAVAIDistanceMap@@@Z` | 00516bc0 | 22 / 22 | 22 / 22 | CLEARED | **exact raw** |
| 23 | `?SetCityPolicies@TAutoGreatPower@@UAEXXZ` | 00518dc0 | 22 / 22 | 22 / 22 | CLEARED | **exact raw** |
| 24 | `?SetTradeBids@TAutoGreatPower@@UAEXXZ` | 005191f0 | 30 / 30 | 30 / 30 | CLEARED | **exact raw** |
| 25 | `?DoWarSupportEvent@TAutoGreatPower@@UAEXJFJ@Z` | 0051c750 | 40 / 40 | 36 / 36 | CLEARED | **exact** |
| 26 | `?AddNoticeFrom@TAutoGreatPower@@UAEXFF@Z` | 00519500 | 53 / 53 | 49 / 49 | CLEARED | **exact** |
| 27 | `?AddProvince@TAutoGreatPower@@UAEXJ@Z` | 0051cc00 | 73 / 73 | 57 / 57 | CLEARED | **exact** |
| 28 | `?PurchaseItem@TAutoGreatPower@@UAEXFFF@Z` | 00518e70 | 60 / 60 | 56 / 56 | CLEARED | **exact** |
| 29 | `?SetProvinceStatus@TAutoGreatPower@@QAEXJW4eMissionDesirability@@@Z` | 0051a6b0 | 59 / 59 | 51 / 51 | CLEARED | **exact** |
| 30 | `?SetProvinceStatus@TAutoGreatPower@@QAEXJW4eMissionDesirability@@D@Z` | 0051a700 | 67 / 67 | 59 / 59 | CLEARED | **exact** |
| 31 | `?ReplyToTradeOffer@TAutoGreatPower@@UAEDFFFF@Z` | 00519220 | 87 / 87 | 87 / 87 | CLEARED | **exact raw** |
| 32 | `?EndTradePhase@TAutoGreatPower@@UAEXXZ` | 005192a0 | 123 / 123 | 119 / 119 | CLEARED | **exact** |
| 33 | `?ReplyToDiplomacyOffers@TAutoGreatPower@@UAEXXZ` | 00519470 | 107 / 107 | 95 / 95 | CLEARED | **exact** |
| 34 | `?SetEnemy@TAutoGreatPower@@UAEXJ@Z` | 0051c990 | 111 / 111 | 91 / 91 | CLEARED | **exact** |
| 35 | `?GetDefenseMinister@TGreatPower@@QAEPAVTDefenseMinister@@XZ` | 005187f0 | 7 / 7 | 7 / 7 | CLEARED | **exact raw** |
| 36 | `?PrepForTurn@TAutoGreatPower@@UAEXXZ` | 00515b90 | 5 / 5 | 1 / 1 | CLEARED (`jmp` tail-call to base) | **exact** |
| d1 | `?classTAutoGreatPower@TAutoGreatPower@@2UCRuntimeClass@@B` | 006fe2f8 | 24 / 24 | 12 / 12 | CLEARED | **exact** (outside relocs) |
| d2 | `??_7TAutoGreatPower@@6B@` | 006fe508 | 872 / 872 | 0 / 0 | CLEARED (218 slots) | **exact** (outside relocs) |
| d3 | `??_C@_0BA@FLIB@TAutoGreatPower?$AA@` | 0074b53c | 16 / 16 | 16 / 16 | CLEARED | **exact raw** |

### 4. Decoded Non-Exact Members (Kept in `UCountryAuto.cpp`, Excluded from `members.json`)

All 9 are full semantic decodes (`CLEARED` semantics) held out of `members.json` so the
shipped object total remains 100% exact while documenting each VC5 wall honestly:

| member | target entry | built_stripped / target_stripped | unmasked eq/tot | residual / wall |
|---|---|---|---|---|
| `?StopBeingEnemiesWith@TAutoGreatPower@@UAEXJ@Z` | 0051ca20 | 37 / 37 | 32 / 33 | **1-byte SIB encoding**: `[esi+eax+0xba4]` (`06`) vs target `[eax+esi+0xba4]` (`30`); every instruction & call target identical |
| `?SorryYouLose@TAutoGreatPower@@UAEXXZ` | 00515b40 | 51 / 51 | 37 / 39 | **2-byte sign-ext**: `mov ax, [ecx+0x12c]` (`66 8b 81`) vs target `movsx eax, word ptr [ecx+0x12c]` (`0f bf 81`) when passing `short field12c_` to `PostGameControlEvent(long, short, short, char)` |
| `?ItemWarehouseCompareFunction@@YAHPAX00@Z` | 00517300 | 88 / 88 | 70 / 72 | **2-byte operand load order**: exact 88-B body, exact 4 calls and register roles (`ebx/ebp/esi/edi`), differs only in prologue `ecx/eax` arg load order and `di/bx` swap in the 2nd comparison |
| `?ItemValueCompareFunction@@YAHPAX00@Z` | 00515420 | 77 / 87 | 14 / 87 | **x87 scheduling wall**: VC5 fuses `fld [eax+edx*4+0x324]; fcomp` instead of target's `fld; fld; lea; lea; fcompp` + second `fld; fld; fcompp` |
| `?PrepareToDie@TAutoGreatPower@@UAEXXZ` | 0051ca60 | 81 / 81 | 54 / 77 | **instruction scheduling wall**: exact 81-B length and exact stores/rep stosd/KillMissions call, but VC5 hoists `lea edi,[esi+0xce2]` and `mov ecx,0x26` above the 4 dword stores to `+0xcd0..+0xcdc` instead of interleaving them |
| `?OfferBogusMaterial@TAutoGreatPower@@UAEXF@Z` | 00518df0 | 80 / 82 | 6 / 82 | **vptr CSE / dead `lea` wall**: VC5 caches `[esi]` in `ebx` (adding `push ebx/pop ebx`, 80 B vs 82 B) whereas target reloads `[esi]` into `edx`/`eax`/`edx` before each call and keeps the dead `lea eax,[esi+eax*2+0xcba]` from `++` on the cast member |
| `?AddOfferFrom@TAutoGreatPower@@UAEXFF@Z` | 005193a0 | 117 / 135 | 10 / 111 | **switch jump-table layout wall**: target emits a 6-entry jump table at `0x51941c` (`-301..-296`, with `case -299:` dropping the offer — jump to `0x519415` epilogue); VC5 with only `-300/-296/-299` lowered to compare chain instead of a jump table |
| `?InitializeTradeStatus@TAutoGreatPower@@UAEXXZ` | 00519090 | 99 / 113 | 8 / 113 | **register allocation wall**: VC5 allocates `edi=0` (`push ebx/esi/edi`) and immediate-0 stores; target uses `eax=0` (`push ebx/esi` only), interleaves immediate-0 (`+0x220/+0xb08/+0xb04`) with `eax` stores (`+0xb0c..+0xb1c`), and keeps `add edx,2` at loop bottom |
| `?LoseProvince@TAutoGreatPower@@UAEXJ@Z` | 0051cb20 | 166 / 166 | 111 / 138 | **register rotation wall**: exact 166-B length and exact call sequence (`First`, `Valid`, `MatchesTarget`, `Next`, `Valid`, `Find`, `RemoveAt`, `Free`, `LoseProvince`), but VC5 rotates `ebp`/`edi`/`ebx` (`province` in `ebp`, `0` in `edi`, `&list` in `edi` vs target's `0` in `ebp`, `province` in `edi`, `&list` in `ebp`) |

### 5. Three Numbers (Round 1 → Round 2)

| metric | Round 1 | Round 2 | delta |
|---|---|---|---|
| **OBJECT TOTAL** (unmasked bytes equal / compared) | 177 / 177 (100%) | **1,082 / 1,082 (100%)** | **+905 / +905** |
| **EXACT-MEMBER COUNT** (code) | 5 / 5 | **36 / 36** (17 raw exact) | **+31** |
| **DATA OBJECTS** | 3 / 3 (28 / 28 B) | **3 / 3 (28 / 28 B)** | preserved (vtable 872/872 B = 218 slots) |
| **LINKED DIAGNOSTIC** | 0 / 5 exact | **17 / 36 exact** (243 exact bytes) | +17 |
| **GAPS** | 0 | **3 / 3 exact** (87 exact bytes) | +3 |
| **CALL-TARGET CHECK** (`call_targets.py`, 36 exact members) | — | **36 / 36 MATCH** | verified |

### 6. Evidence, Input Audit, Build Tags/MD5s, and Drift Checks

- **Canonical builds**: `ucountryauto-a` (`UCountryAuto.obj` md5 `7a3b168fc8a4396765849060461a7009`, 31,087 B) and `ucountryauto-b` (`UCountryAuto.obj` md5 `02f3f27d9222760b31a45346c3c130f1`, 31,087 B); the two objects differ in **exactly 1 byte** (`0x4` = COFF timestamp).
- **Source md5s** (identical before & after both canonical builds):
  - `UCountryAuto.cpp`: `6676ec3fe62871fd34d881e30da2acd1`
  - `decls.h`: `9e9815fa072784203526f61420b23f89`
  - `host.cpp`: `7c9116d2ff7f5bbf14214d31366c6f24`
- **Canonical evidence refreshed** (identical results on build-a and build-b):
  - `.local/evidence/modules/ucau-a.json`, `ucau-a-public.json`, `reports-ucau-a/`
  - `.local/evidence/modules/ucau-b.json`, `ucau-b-public.json`, `reports-ucau-b/`
  - `.local/evidence/modules/input_audit_ucau_private.json`, `input_audit_ucau_public.json`
- **Input audit**: 0 binary inputs, 0 byte arrays, 0 hex string literals, 0 inline asm lines,
  0 number arrays, 0 bytes/sequences/string literals found in reference (pure C++; the single
  `placeholder_marker_lines` hit is a comment word in `host.cpp` scaffolding, not code).
- **Drift check ×2**: `ucau-r2-end1` → `ucountryauto UCountryAuto.obj OK`, `ucau-r2-end2` → `ucountryauto UCountryAuto.obj OK` (throwaway tags; canonical `build-a`/`build-b` refreshed beforehand and untouched).
- **Scratch & snapshots**: `/tmp/opencode/ucountryauto/snap-r2-*` (pre-init through pre-r19), disassembly/probe logs under `/tmp/opencode/ucountryauto/`.

### 7. Continuation Notes (Round 3)

1. **Remaining non-exact decodes closest to closing**:
   - `SorryYouLose` (37/39): only `movsx eax, word ptr [ecx+0x12c]` vs `mov ax, ...` — try passing `(int)field12c_` or `short id = field12c_;` with a `long`-parameter callee or checking `PostGameControlEvent`'s exact signature in `UNewspaper.cpp`.
   - `StopBeingEnemiesWith` (32/33): single SIB byte `[eax+esi+0xba4]` vs `[esi+eax+0xba4]` (try swapping operand/index expression order or indexing `(&enemies_[0])[nation]`).
   - `ItemWarehouseCompareFunction` (70/72): exact 88-B body; try swapping `short ia/ib` declaration order or argument evaluation order.
   - `AddOfferFrom`: try adding all intermediate case labels or checking why VC5 emitted a 6-entry jump table (`-301..-296`, including empty `case -299:`).
2. **Next clean `UCountryAuto.cpp` targets** (all pinned in this round):
   - Virtuals defined in this TU and inherited by AGP: `SetDiplomacyPolicies` (slot 131, `0x519340`, 22 B), `SetAutoOrders` (slot 113, `0x515bb0`, 292 B), `ConsiderNewMission` (slot 199, `0x51c230`, 501 B).
   - Small-medium AGP overrides: `HasEnemy` (slot 147, `0x51c790`, 178 B), `v148` (`HasEnemyOldWorld`, `0x51c880`, 206 B), `PleaseSell` (slot 120, `0x518ec0`, 362 B), `Free` (slot 7, `0x515880`, 100 B — needs `TStream`/delete shape), `ReadFrom` (slot 6, `0x515910`, 214 B) & `WriteTo` (slot 5, `0x515a30`, 202 B — `TStream::Read` slot 15 / `Write` slot 30).
   - Small non-virtuals: `TestDoWeHaveAnyStuff` (`0x51ae00`, 127 B), `RemoveMission` (`0x51a1d0`, 171 B), `GetWeakestAttackableNeighbor` (`0x51c0f0`, 247 B), `SetConquerLust` (`0x519d40`, 302 B).
   - Larger `TGreatPower`-owned methods in `UCountryAuto.cpp` (`0x515d30..0x518980`): `GetSeaCapacityNeed` (`0x515d30`, 413 B), `SetTransportOrders` (`0x515f40`, 2429 B), `GetMNOwnedResource` (`0x516bf0`, 274 B), `AdjustOutputControls` (`0x516d60`, 573 B), `RecruitOrTrain` (`0x517030`, 566 B), `SetIndustryOrders` (`0x517380`, 731 B), `GetItemTechDesire` (`0x517720`, 643 B), `SetTechnologyOrders` (`0x517c70`, 2342 B), `DetermineTradeBid` (`0x518980`, 852 B); free functions `GetGPTechStatus` (`0x517a60`, 231 B), `ScoreTech` (`0x517b90`, 174 B).
3. **Note on `v58`/`v59`/`v60` spine alignment**: `TCountry` declares slots 10..60 (51 own virtuals; 61 total) and `TGreatPower` overrides 21 of them (`14,17,20,22,23,24,29,30,33..41,43,44,52,57` — NOT 58/59/60). In `decls.h`, `TGreatPower` explicitly overrides `v58/v59/v60` (which keeps VC5's single-inheritance vtable at exact target indices 0..217 = 872 B) while `TGreatPower` also overrides `SetTradePolicyTo`/`AddToTreasury`/`SetDiplomacyPolicyTo` with identical signatures to `TCountry`. Every virtual call offset in Round 2 matched the pinned binary byte-for-byte.
