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
