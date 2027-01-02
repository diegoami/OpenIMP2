# UViewMgr.more.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND (the third)

Unit: **`D:\Epsilon\Cross\UViewMgr.more.cpp`** — the census's smallest named un-reconstructed
unit with a runtime record (32 earlier-build map publics: 27 functions + 5 data rows; CDib had
57, UAssetMgr — the second bootstrap lane's pick — has 38). Status: **partial — 6 of 27 code
members exact on debut** (the whole TModalMessageCommand IMPLEMENT_DYNCREATE member set plus
TViewMgr vtable slot 50); the 20 remaining TViewMgr dialog factories are the continuation
surface. All six are exact outside relocations with ZERO byte probes beyond one dtor-spelling
probecycle (2 probes).

## Why this unit

Coordination: the second bootstrap lane is on **UAssetMgr** (`/tmp/opencode/uassetmgr_explore.py`,
created 21:10 — its module dir did not exist yet at lane start). This lane took the next-smallest
unit with a decode map, domain-independent of both CDib (bitmap) and UAssetMgr (assets): a
command class + dialog factories. Decisive advantages recorded up front:

1. **One runtime record** — `?classTModalMessageCommand@TModalMessageCommand@@2UCRuntimeClass@@B`
   @0x716790 (census cluster 77) chains the whole macro member set.
2. **Two proven headers apply directly**: colink4's `tcommand.h` (TModalMessageCommand is a
   TCommand subclass; the 12-slot lineage) and uvmg's reconstructed TViewMgr model (61 slots,
   sizeof 0x13C — the unit implements 21 of its methods).
3. **Three corpus-proven globals** the unit reads: `gViewMgr` 0x75a668 (uambit/usimmgr),
   `gPhaseMgr` 0x75a664 (ucity/usimmgr), `gEmptyString` 0x75940c (usimmgr/udiplomacymgr/uocean);
   plus uambit's proven CStr255 block and the 0x4b7b00 copy-ctor / 0x6a75ab const-char* ctor
   helper identities.

## Anchors (all in the pinned image; sha256 verified before every read)

1. Record @**0x716790** (.rdata, **const** — the `@@B` flavor): `{name 0x753564, size 32,
   schema 0xFFFF, create 0x40774d (ILT → 0x676420), base 0x6f3d00 (classTCommand), next 0}`.
   Size 32 = TCommand's 0x18 + CStr255(4) + long(4); schema 0xFFFF + const record =
   **IMPLEMENT_DYNCREATE(TModalMessageCommand, TCommand)** — the DYNCREATE flavor, not CDib's
   SERIAL: **no `_$E` thunk, no `_init_` BSS object, no `operator>>`** (verified against
   utrademgr's TNextTradeCommand: no `push 0x715270` thunk exists in .text either).
2. vtable **??_7TModalMessageCommand@@6B@ @0x7167d0** (12 slots): per-class slots 0
   (GetRuntimeClass 0x405c7c → 0x676570), 1 (??_E/??_G 0x401415 → 0x6764f0), 11 (DoIt
   0x402fef → 0x6764b0); slots 2..10 byte-identical to TCommand's lineage (colink4 proof 8).
3. TViewMgr's vtable **??_7TViewMgr@@6B@ @0x716658** (uvmg-pinned): its 8 unknown slots all
   resolve into THIS TU — 39→0x676590, 49→0x6766d0, 50→0x676800, 52→0x676830, 51→0x677110,
   40→0x678ca0, 12→0x679110, 41→0x6791d0. With the earlier-build map's TU member order this
   assigns: slot 39 = MakeNewTownDialog, 49 = MakeEngineeringDialog, 50 =
   MakeNewTerrainInfoWindow, 52 = MakeNavyRosterDialog, 51 = MakeGarrisonWindow, 40 =
   ShowAskIPDialog, 12 = DemoQuitWindow, 41 = DoMPlayerDialog (verified: the mplaynow.exe
   refs @0x67928f/94 sit inside 0x6791d0's body; MakeNewTerrainInfoWindow @0x676800 verified
   by disassembly).
4. **Pinned = earlier-map-offset + 0x410560** holds exactly from CreateObject through
   MakeNewTerrainInfoWindow (all six round members), drifts by ±0x10..0x60 further into the
   TU (the two builds' un-reconstructed members differ slightly in size) — tail members must
   be re-pinned by slot targets + xrefs, NOT by the constant delta.
5. DoIt's callee chain: ILT 0x4074aa → 0x4b7b00 = `??0CStr255@@QAE@ABV0@@Z` (uambit's exact
   member); ILT 0x40985e → 0x4bf7c0 = `?Method4bf7c0@TViewMgr@@...` (umpv domain) on
   `[0x75a668]` = gViewMgr. The ctor's helper 0x6a75ab = `??0CStr255@@QAE@PBD@Z` (lstrlenA IAT
   0x76c1b4, resource-ID-if-16-bits trick); the dtor's 0x6a753d = `??1CString@@QAE@XZ`.

## Member table (round 1: 6 code + 3 data)

| # | member | target entry | size | verdict | state |
|---|--------|--------------|------|---------|-------|
| 1 | `?CreateObject@TModalMessageCommand@@SGPAVCObject@@XZ` | 0x00676420 | 105 | CLEARED (macro; SEH new 0x20 + inlined ctor) | **exact** 69/69 unmasked |
| 2 | `?DoIt@TModalMessageCommand@@UAEXXZ` | 0x006764b0 | 42 | CLEARED (see audit) | **exact** 26/26 |
| 3 | `??_GTModalMessageCommand@@UAEPAXI@Z` (also ??_E) | 0x006764f0 | 30 | CLEARED (macro shape: call ??1; `testb $1,8(%esp)`; operator delete; ret 4) | **exact** 22/22 |
| 4 | `??1TModalMessageCommand@@UAE@XZ` | 0x00676520 | 62 | CLEARED (see audit — the implicit-dtor mechanism) | **exact** 38/38 |
| 5 | `?GetRuntimeClass@TModalMessageCommand@@UBEPAUCRuntimeClass@@XZ` | 0x00676570 | 6 | CLEARED (macro) | **exact** 2/2 |
| 6 | `?MakeNewTerrainInfoWindow@TViewMgr@@UAEXFF@Z` | 0x00676800 | 19 | CLEARED (see audit) | **exact** 11/11 |
| d1 | `?classTModalMessageCommand@...@@2UCRuntimeClass@@B` | 0x00716790 | 24 | CLEARED (record: size 32, schema 0xFFFF; pointer fields are relocations) | data row, linked 13/24 unmasked equal |
| d2 | `??_7TModalMessageCommand@@6B@` | 0x007167d0 | 48 | CLEARED (12 slots, all relocations) | data row |
| d3 | `??_C@_0BF@PHIP@TModalMessageCommand?$AA@` | 0x00753564 | 21 | CLEARED (macro-stringized name; content hash PHIP matches) | **raw exact** (linked) |

## Semantic audits (paper-first, then byte-verified)

**CreateObject / the ctor** — `new TModalMessageCommand` (SEH-wrapped, push 0x20): call extern
??0TCommand (0x49b7f0 via ILT); then the inlined member part: push `gEmptyString`, `lea
ecx,[this+0x18]`, SEH-state byte, call ??0CStr255@@QAE@PBD; `mov dword [this+0x1c], -1`;
vtable store LAST. All of that falls out of one spelling: **all member inits in the
init-list, empty body** — `TModalMessageCommand() : message_(gEmptyString), id_(-1) {}` —
per the colink4/cdib inlined-ctor order rule (init-list stores precede the vptr in the
new-expression). The ctor is inline-in-class and emits NO COMDAT (the new-expression is the
only construction path in the whole image — the earlier map has no `??0` public). First
spelling, exact.

**DoIt** — full audit:
`gViewMgr->Method4bf7c0(message_, gStr766908, id_, 0);`
Sequence decoded from the target: entry `push ecx` (frame anchor slot); 16-bit load of
id_ (`mov 0x1c(%ecx),%ax` — the 66-prefix is the load of a long field truncated into a
**short formal**); push 0 (4th arg, right-to-left); push eax; push `&gStr766908` (the
CStr255& formal); push the by-value-temp slot and point ecx at it, copy-construct the temp
from `message_` via ILT 0x4074aa (the corpus-exact ??0CStr255@@QAE@ABV0); then
`mov ecx,[gViewMgr]` and call 0x4bf7c0 (four stack args = 16 bytes, callee-pops); `pop ecx`
balances the anchor slot; ret. The temp CStr255 is destroyed by the CALLEE (the standard
VC5 by-value-argument convention — 0x4bf7c0's prologue copy-constructs its formal from the
caller's arg slot; no destructor appears in DoIt, which is what the target shows).
First spelling, exact — including the early `mov ax,[ecx+0x1c]` load order.

**??1TModalMessageCommand / the implicit-dtor mechanism (NEW)** — target shape: SEH frame;
`push esi; mov esi,ecx; lea ecx,[esi+0x18]; state=0; call ??1CString (0x6a753d);
mov ecx,[esp+4]; mov [esi],??_7CObject; fs:0 restore; pop; add 0xc; ret` — the member is
destroyed FIRST and the only vptr store is the collapsed base-most ??_7CObject AFTER it.
Probe 1 spelled a user-declared empty dtor (`~TModalMessageCommand();` defined `{}`): VC5
then emits an EXTRA entry store of ??_7TModalMessageCommand@@6B@ before the member
destruction (62-byte function, 2 stores) — mismatch. Probe 2 declares **no user dtor at
all**: VC5's implicit dtor skips the entry class-vptr store and emits exactly the target's
shape. **Mechanism (record for the corpus): for a class whose member destruction is the only
work, a user-declared empty destructor costs an entry `mov [this],??_7<class>` store that the
implicit destructor does not emit.** The dtor is still emitted as a public COMDAT (referenced
by ??_G), matching the earlier map.

**GetRuntimeClass** — IMPLEMENT_DYNCREATE's inline body: `mov eax,0x716790; ret` (6 bytes).
Exact. No AfxClassInit thunk exists anywhere for this record (DYNCREATE flavor — see anchors).

**MakeNewTerrainInfoWindow** (TViewMgr vtable slot 50) —
`gPhaseMgr->Method540c50(a);` — 19 bytes: `mov eax,[esp+4]` (the first short formal's slot,
read 32-bit wide); `mov ecx,[0x75a664]` (gPhaseMgr); push eax; call ILT 0x404fd4 → 0x540c50
(the dialog-fetch member whose body carries the "Nil Pointer"/"Failure" MessageBoxA guard —
IAT 0x76c5e4, strings 0x747954/0x747964, resource id 0xbbd in ITS body); `ret 8` pops both
formal slots (the second formal `b` is never read). Mangle check: `UAEXFF` = void(short,
short) — F is short, D is char (probe 1's UAEXDD mangle mismatch caught this).
First spelling, exact.

## Field types (owner knowledge beyond the consumer view)

+0x18 `CStr255 message_` (DoIt passes it as `const CStr255&` → the temp copy uses the
CStr255 copy-ctor mangle, which pins the type); +0x1c `long id_` (the ctor's store is the
32-bit `mov dword [esi+0x1c],-1`; DoIt reads it back 16-bit). Method4bf7c0's third formal is
**short** (the 16-bit load at the call site) — the corpus's umpv stand-in declares it long;
that refinement belongs to umpv's model and is REPORTED here, not applied there.

## What the object emits beyond the round's members (expected, harmless)

CObject inline COMDATs (??3CObject, ?AssertValid@CObject, ?Dump@CObject, ??_GCObject,
?Serialize@CObject — the same class as CDib's) plus **??1TCommand@@UAE@XZ**: the inline-empty
base dtor (colink4 byte-required spelling) is used out-of-line-referenced by this TU and VC5
emits its dedup-able LINK_ONCE_DISCARD COMDAT. The earlier-build map attributes it to no
public of this object — in the final image the linker dedups it against mcappcommand's
winning copy. Also by design: this TU emits **no ??_7TViewMgr@@6B@** — IViewMgr (TViewMgr's
key function, first virtual in uvmg's slot order) is declared first in the class block and
defined only in the host, so the TViewMgr vtable stays attributed to UViewMgr.obj's TU,
exactly as the earlier map shows. The compiler-emitted EH scaffolding ($L/$T labels, .xdata$x,
.text$x) arrives with the members that own it.

## Evidence (build-a and build-b identical; a/b objects differ in exactly 1 byte = COFF timestamp)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before every
  evidence run).
- Functions: 6; object compared 6, missing 0, raw_exact 0, **exact_outside_relocations 6**,
  bytes_compared 168, bytes_equal 168, relocation_bytes 96.
- Data: 3 rows (record 24, vtable 48, string 21); linked 33/33 unmasked bytes equal,
  1 raw exact (the string), 2 exact outside relocation masks.
- Linked (diagnostic): compared 6, exact 0 — host.exe layout differs from the target image
  (the stand-in host, not the candidate, determines placement).
- Artifacts: `.local/evidence/modules/{uvmm-a.json,uvmm-a-public.json,uvmm-b.json,
  uvmm-b-public.json,reports-uvmm-a/,reports-uvmm-b/,input_audit_uvmm_private.json,
  input_audit_uvmm_public.json}` (input audit: 0 byte arrays, 0 hex literals, 0 inline asm,
  0 bytes found in reference — pure C++).
- Probe history: uvmm-r1-probe1 (user-declared empty dtor — 5/6, the dtor wall), uvmm-r1-probe2
  (implicit dtor — 6/6, the keeper), uvmm-r1-verify (fresh recompile of the final sources —
  identical to build-a modulo the timestamp byte). Scratch: /tmp/opencode/uvmgmore/,
  builds under /mnt/c/Temp/openimp2/build/uvmm-*. The canonical -a/-b dirs were never touched
  by scripts that wipe.

## Continuation notes (next lane)

1. **The remaining 20 TViewMgr methods** — pinned map (slot-tagged entries are
   vtable-anchored, certain; delta-only entries carry the ±0x60 drift warning and must be
   re-pinned by slot targets, xrefs, or boundary-scan before decoding):

   | member | pinned | note |
   |---|---|---|
   | MakeNewTownDialog (slot 39) | 0x676590 | uses gObj75a608 (0x75a608) |
   | MakeEngineeringDialog (slot 49) | 0x6766d0 | |
   | MakeNavyRosterDialog (slot 52) | 0x676830 | returns TNavyRoster*, takes TTaskForce* |
   | MakeSuperNavyRoster | ~0x676ce0 | delta-uncertain |
   | MakeGarrisonWindow (slot 51) | 0x677110 | |
   | MakeSuperArmyRoster | 0x6773b0 | delta-exact at anchor time |
   | MakeSuperCivRoster | 0x6777a0 | " |
   | MakeDevelopmentRoster | 0x677b90 | " |
   | MakePlanetSeedDialog | 0x677f40 | const member, CStr255& param, 7 formals |
   | MakeSuperPlanetSeedDialog | 0x678560 | const member |
   | MakeCivInfoWindow | ~0x6786d0 | drift begins in this stretch |
   | MakeArmyInfoWindow | ~0x6787c0 | drift |
   | MakeCheaterDialog | ~0x6788b0 | drift |
   | MakeMissionSnooperDialog | ~0x6788d0 | static |
   | ShowQueryWindow | 0x678930 or 0x678990 | a function here zeroes 4 BSS longs 0x766910..0x76691c; disambiguate by xref |
   | ShowAskIPDialog (slot 40) | 0x678ca0 | references the __FILE__ literal @0x678d1e |
   | PostModalMessage | ~0x678c30 | drift; `void PostModalMessage(const CStr255&, long)` |
   | ConfirmQuit | ~0x678d10 | drift |
   | DemoQuitWindow (slot 12) | 0x679110 | gObj75a608 vtable call +0x28 arg 0xbc1; nil-check MessageBox; __FILE__ @0x679146 |
   | DoMPlayerDialog (slot 41) | 0x6791d0 | two CStr255 locals from gEmptyString; "mplaynow.exe" refs @0x67928f/94 |

2. **Missing data rows** — the TU's `__FILE__` literal (`??_C@_0CD@FCLD@...`, 35 bytes
   @0x753580) and "mplaynow.exe" (`??_C@_0N@DKIN@...`, 13 bytes @0x7535ac) arrive with
   DemoQuitWindow/ShowAskIPDialog and DoMPlayerDialog. The compiler only emits them when a
   member references them — they are absent from this round's object by construction.
   Also unattributed: 16 bytes after the mplaynow string @0x7535bc (`{0, 0x7535c8, -1}`) —
   identify before claiming (could be the next TU's data).
3. **New globals to name** (BSS, zero-init): `gStr766908` (the CStr255& DoIt passes —
   decls.h uses this name), the query-state longs 0x766910/14/18/1c, and gObj75a608's type
   (usimmgr's `void *`; its vtable slot +0x28 takes a resource id and returns a pointer —
   the dialog/pattern fetch that several methods call).
4. **Co-link convention**: this module defines TModalMessageCommand and (continuation) the
   UViewMgr.more TViewMgr methods; it must never see uvmg's reduced TViewMgr stand-ins in
   the same link as uvmg's full model (C3 conflict class). The decls.h here is deliberately
   reduced (TObject/TEvent/TCommand/CStr255 + minimal TViewMgr + TPhaseMgr) — splice uvmg's
   proven 61-slot TViewMgr block in when the dialog factories decode.
5. **Method4bf7c0's short-formal refinement** (above) is umpv-model knowledge — report to the
   owner; do not edit umpv's module from this lane.
6. After the walls: the DYNCREATE flavor's co-link adoption cost differs from the colink4
   `_$E` +1 remap (no dynamic-init machinery exists here) — a future TU adopting
   TModalMessageCommand references only its record/vtable/members.

## Round 2 (2027-01-01, the slot-pinned continuation round)

Scope: the 8 TViewMgr slots that resolve into this TU (12, 39, 40, 41, 49, 50, 51, 52).
Slot 50 was round 1; this round decoded all seven remaining pinned members plus, as
budget allowed, the by-then-pinned neighborhood. The uvmg-proven TViewMgr/TView/TWindow
model, the TSlots chain and TAssetMgr were transplanted verbatim into decls.h; the
round-2 additions name the external classes the factories call, with the slot indices
the target's call sites show.

### The decode map (all seven + the two opened members)

| member (mangle) | target | bytes | verdict | state |
|---|---|---|---|---|
| ?DemoQuitWindow@TViewMgr@@UAEXXZ (slot 12) | 0x679110 | 141 | CLEARED | **exact** 117/117 |
| ?MakeNewTownDialog@TViewMgr@@UAEDF@Z (slot 39) | 0x676590 | 248 | CLEARED | **exact** 208/208 |
| ?ShowAskIPDialog@TViewMgr@@UAEDAAVCStr255@@0@Z (slot 40) | 0x678ca0 | 374 | CLEARED semantics, bytes OPEN | 29/302 (wall below) |
| ?DoMPlayerDialog@TViewMgr@@UAEXXZ (slot 41) | 0x6791d0 | 257 | CLEARED | **exact** 177/177 |
| ?MakeEngineeringDialog@TViewMgr@@UAEKF@Z (slot 49) | 0x6766d0 | 227 | CLEARED | **exact** 195/195 |
| ?MakeGarrisonWindow@TViewMgr@@UAEXF@Z (slot 51) | 0x677110 | 549 | CLEARED | **exact** 469/469 |
| ?MakeNavyRosterDialog@TViewMgr@@UAEPAVTNavyRoster@@PAVTTaskForce@@@Z (slot 52) | 0x676830 | 952 | CLEARED semantics, bytes OPEN | 41/768 (wall below) |

Round-1 members held: CreateObject/DoIt/??_G/??1/GetRuntimeClass/MakeNewTerrainInfoWindow
all still exact (the file-define switch — see staging — changed no bytes; none of them
reference __FILE__).

Semantic audit verdicts (all CLEARED before building): accumulator/branch/order checks per
member recorded here in brief —
- **DemoQuitWindow**: GetWindow(0xbc1) → nil-check (MessageBoxA(0,"Nil Pointer","Failure",0x30)
  + Break(__FILE__,0x630)) → GetTopLeftFor(window,pt) → Locate(pt,0) → SetModality(1) →
  PoseModally (discarded) → Close → Free. The 0x75a608 global is **gAssetMgr** (Jan-map
  ?gAssetMgr@@3PAVTAssetMgr@@A @0x74a588 + the +0x10080 .data shift; usimmgr's
  "gScoreAppMgr" name for 0x75a608 should be reconciled — REPORTED, not edited there).
  GetWindow = TAssetMgr slot 10 (uassetmgr's pinned 0x4c9100).
- **MakeNewTownDialog** (char(short)): GetWindow(0x3b9), nil 0xe6; gold=FindSubView('GOLD'),
  nil 0xea; **gold->V116(id)** — a ONE-ARG virtual at +0x1d0 on the 'GOLD' subview — the
  'GOLD' class is NOT TWindow (TWindow's slot 116 = Show(char,char), ret 8, verified from
  its pinned vtable 0x6f4d20 slot 116 → 0x4a21c0): it is umpv's **TTCPIPDialog** domain,
  whose slot 116 takes one long. Declared via a TSlots116-derived stand-in. Then
  **Center(1,1,1)** (slot 114 — the missed-call probe lesson below), GetTopLeftFor, Locate,
  SetModality, PoseModally → compared to 0x636e636c ('cncl'), returned as char (setne).
- **MakeEngineeringDialog** (unsigned long(short); the mangle is UAE**K**F — the map says K
  and the first probe's UAEJF long-return was a mangle mismatch caught by the symbol check):
  GetWindow(0x1c20), nil 0x113, FindSubView('GOLD') (NO nil check here), V116(id),
  GetTopLeftFor, Locate, SetModality, gMgr76070c->V46(0x438,-1,1,1) (slot 46, the
  0x76070c manager's dialog-open notification), PoseModally → result, V46(0x439,-1,1,1),
  Close, Free, return result.
- **DoMPlayerDialog**: two CStr255 locals constructed FROM gEmptyString (the out-of-line
  const-char* ctor — uambit's block, unchanged); gSimMgr (0x75a5b8) GetString(0xdd3,0x3d,a)
  and (0xdd3,0x3e,b) (slot 33 = 0x84, umpv's const model); ModalMessage(a,b,2) (uvmg's
  exact 0x670410 member — the two by-value formals push-allocated with EH saves, callee
  destroys); on != 0: ((TAppDirect *)gGameApplication)->Func493520() (0x493520) and
  Func6844a0(1,"mplaynow.exe","mplaynow.exe",0) (cdecl, caller pops 0x10). SEH states
  -1→0→1→(2)→1→0→-1 reproduced from source. EXACT first probe.
- **MakeGarrisonWindow**: GetWindow(0xdac), nils 0x261/0x263; 'page' =
  TGarrisonView (StuffValues(short), uarmyviews' exact 0x4c3050 — the formal
  enregistered in ebp and pushed from it); the point from
  *(TView**)((char*)gPtr75a60c+4)'s location_ +0x1a on y; Locate; oldCache=gSub766088;
  **(gSub766088 = (TSrusView *)FindSubView('srus'))->V131(0x2b6b,0x2b6c)** — the
  assignment-expression receiver is what makes VC5 store the global from eax and call via
  eax (a named-local spelling made VC5 keep s in edi and misorder the store); V114(1,0) via
  the global reload; TextStyle + Func657fd0(style,0,0x10,0x2b6b,gShort75bcd4) (the four
  byte-store zeros = the RGBColor default ctor, uvmg's proven idiom); 'titl' =
  TTitleSub (TView-derived stand-in: V110(TextStyle&,long) at 110, V114 at 114, V116 at
  116, TView's own GetFrame at 76); V116(0xde2,0xb,0); V110(style,0); V114(1,0);
  GetFrame(rect); CRect copy = rect (the 4-mov struct copy); ::CopyRect(&moved,&copy);
  window->InvalidateRect(&moved,1) (TView's non-virtual 0x49fbf0 member);
  SetModality(1); SetDialogItems('okay','okay') (slot 106, +0x1a8); PoseModally
  (discarded); Close; gSub766088 = oldCache (unconditional); Free; then the epilogue
  mgr = (TArmyRosterMgr *)f130_ (TViewMgr+0x130); mgr->rosters_[mgr->count_]->Show(id)
  — slot 117 (+0x1d4), the index movsx'd from the short at +0x9a, the array at +0xb4.
- **ShowAskIPDialog** (char(CStr255&,CStr255&)): b = gEmptyString (temp + CString::operator=
  + temp dtor); GetWindow(0x5e8), nil 0x574; gold=TTCPIPDialog ('GOLD'); gold->StuffValues(a)
  (umpv's exact 0x596ed0, by-value CStr255 formal — the copy-ctor dance with &a
  enregistered in ebp); Center(1,1,1); SetModality(1); eman=FindSubView('eman') (TEmanSub);
  window->Open() (slot 40); window->SetWindowTarget(eman) (slot 113, +0x1c4);
  eman->V119(0, a.GetLength(), 1) — the length via the CString header read [data-8]
  (MFC GetLength inline) ✓; PoseModally→edi; == 0x6f6b6179 ('okay'): gold->ExtractStuff(a,b)
  (0x596fb0) + Func67e560(b,a) (the IP parse, 0x67e560, cdecl); Close; Free;
  return result=='okay' (sete).
- **MakeNavyRosterDialog** (TNavyRoster*(TTaskForce*)): roster=0; tf==0 → return 0;
  gOcean (0x75ccac, uocean's TOcean) GetPortZone(tf->id_) == tf->home_ (the 16-bit id
  load + whole-slot push, the corpus short-formal form; GetPortZone called DIRECTLY —
  non-virtual despite QBE, matching uocean's exact member). Branch A (equal; window 0xdab,
  nils 0x14d/0x14e): 'page'→superview_=home; oldCache=gSub766088; the srus
  assignment-expression V131 + V114(1,flag-zero-via-ebp); page->Free();
  **roster = new TNavyRoster** (the plain new-expression is what produces the target's
  SEH frame + the ctor-throw cleanup state machine; the Func6a73a5-helper spelling emits
  NO SEH and misses ~50 bytes); location{0xc,0x55}/extent{0x22b,0x1a4};
  roster->Setup(home,location,extent) (0x5b2f30, ret 0xc); roster->V112(tf) (slot 112,
  +0x1c0). Branch B (else; window 0x2506, nils 0x171/0x172): roster = (TNavyRoster *)page;
  the same srus dance with V114(1,0) literal; Func657fd0; 'titl' V116(0xde2,0xc,0),
  V110(style,0), V114(1,0), GetFrame; CRect copy; CopyRect; InvalidateRect;
  AddInfoBar(CStr255(gEmptyString), page, 0) and (..., home, 0) (0x658d30, cdecl, by-value
  CStr255 first, caller EH-saves the temp). Common tail: the gPtr75a60c point, Locate,
  SetDialogItems('okay','okay'), PoseModally, Close, if (oldCache) gSub766088 = oldCache,
  Free; return roster (eax=ebp).

### Field/global knowledge added (beyond the consumer view)

- 0x75a608 = gAssetMgr (calibrated: gSimMgr 0x74a538→0x75a5b8, gViewMgr 0x74a5e8→0x75a668,
  gAssetMgr 0x74a588→0x75a608, one +0x10080 shift).
- NEW globals named: gSub766088 (the 'srus' subview cache, BSS), gShort75bcd4 (the roster
  font number), gPtr75a60c (→ {+4: the main view, location_ at 0x24/0x28}), gOcean
  (0x75ccac), gMgr76070c (the dialog-sound notifier, slot 46).
- The two __FILE__/mplaynow.exe string rows arrived with this round's members and are
  exact: ??_C@_0CD@FCLD@... @0x753580 35/35, ??_C@_0N@DKIN@mplaynow.exe @0x7535ac 13/13.
- REPORTED (not edited in other modules): usimmgr's 0x75a608 naming; TWindow slot 116 is
  Show(char,char) (ret 8, vtable 0x6f4d20 → 0x4a21c0) — the 1-arg +0x1d0 calls in this TU
  belong to non-TWindow classes.

### Before → after (the three numbers)

- BEFORE: 6 code members measured, 6 exact; 3 data rows; object 6,818 bytes.
- AFTER: 13 code members measured, **11 exact outside relocations** (+5: DemoQuitWindow,
  MakeNewTownDialog, MakeEngineeringDialog, DoMPlayerDialog, MakeGarrisonWindow), 2 open;
  5 data rows (all equal; the two new strings raw exact); object 15,783 bytes
  (+8,965). bytes_compared 2,404 code / 81 data; code bytes_equal 1,404; code
  relocation_bytes 608. Exact count 6 → **11**; nothing regressed; no currently-exact
  member changed bytes (the round-1 six re-verified equal).

### The two walls (recorded, not ground further this round)

1. **ShowAskIPDialog** — the target allocates the `b = gEmptyString` expression temp via
   `push ecx` immediately after the SEH setup and BEFORE the register saves; every source
   spelling tried (implicit conversion temp, explicit CStr255 temp, out-of-line
   CStr255::operator=, scoped named local) allocates it in the frame block (`sub esp,8`),
   shifting the function by 3 bytes (29/302 equal, all diffs are the shift). The body
   shape (ctor/op=/dtor order, state stores, StuffValues dance, register roles) matches.
   Next lead: find a corpus function whose FIRST statement temp is push-allocated and
   read its source shape.
2. **MakeNavyRosterDialog** — structure fully decoded (both branches + common tail); the
   length matches exactly (960 = 960) with the SEH frame reproduced via the
   new-expression; the residual (727 diffs, first at 0x0e) is register-level: the target
   hoists the tf formal load into `eax` between the SEH pushes and `mov fs:0`, pushes
   ebx/esi/edi/ebp lazily at the first call, folds the V114 zero argument from the
   roster register in branch A only, spills oldCache to [E-0x54] in branch B and reloads
   it at 0x676b66, and evaluates the GetPortZone compare with home in esi across the call.
   Next lead: drive the formal enregistration with an earlier first use of tf in source
   order.

### Staging (repeated-clobber fix)

The shared D:\Epsilon\Cross staging raced with the live UAssetMgr lane's compile.sh
(staged decls.h was overwritten mid-round — the first three probe failures were that).
compile.sh/build.sh now stage to D:\Epsilon\Cross\uvmgmore\ (private), and the unit's
error paths pass the UVMG_FILE define (uvmg's proven spell-your-own-file pattern):
#define UVMG_FILE "D:\\Epsilon\\Cross\\UViewMgr.more.cpp" — byte-identical to the
target's ??_C@_0CD@FCLD@ row (35/35 exact).

### Evidence, builds, drift

- Builds: uvmm-a2 / uvmm-b2 (build.sh, /O2 /Ob2, the canonical flags verified in
  compile.sh); objects 15,783 bytes each, differing in exactly 1 byte (COFF timestamp @4);
  sans-timestamp sha256 both 7a02455295853af07c8c…. Copied into build-a/ build-b/.
- Source digests: UViewMgr.more.cpp 4919dc58de37b984…, decls.h 0dbcd9f89598ff83…, both
  verified before/after every build; snapshots in /tmp/opencode/uvmgmore/snap-1-round1-final
  and snap-2-round2-final (md5s recorded).
- Evidence regenerated: uvmm-{a,b}.json + uvmm-{a,b}-public.json +
  reports-uvmm-{a,b}/ (18 reports each) + input_audit_uvmm_{private,public}.json —
  0 byte arrays, 0 hex literals, 0 inline asm, 0 bytes found in reference (pure C++).
- Drift: hunt_drift.py drift-t1 and drift-t2 — **OK** twice (throwaway tags; canonical
  dirs untouched).
- Probe history this round: uvmm-r2-probe1..9 (staging races, mangle fix UAEJF→UAEKF,
  V116 long→short, the missed Center(1,1,1), the garrison assignment-expression
  receiver, the NavyRoster new-expression). Scratch: /tmp/opencode/uvmgmore/.

### Continuation (round 3 surface)

13 code members of this unit remain unimplemented (not in members.json yet):
MakeSuperNavyRoster (~0x676ce0), MakeSuperArmyRoster (0x6773b0), MakeSuperCivRoster
(0x6777a0), MakeDevelopmentRoster (0x677b90), MakePlanetSeedDialog (0x677f40, const,
7 formals), MakeSuperPlanetSeedDialog (0x678560, const), MakeCivInfoWindow (~0x6786d0),
MakeArmyInfoWindow (~0x6787c0), MakeCheaterDialog (~0x6788b0), MakeMissionSnooperDialog
(~0x6788d0, static), ShowQueryWindow (0x678930 or 0x678990 — disambiguate by the BSS
zero run 0x766910..0x76691c), PostModalMessage (~0x678c30 — its tail at 0x678c32
shows SetDialogItems('cncl','cncl') + PoseModally + Close + Free), ConfirmQuit
(~0x678e30 — after ShowAskIPDialog's real end 0x678e13, NOT 0x678d10). The two open
members above should be re-attempted with their documented leads.

## Round 3 (2027-01-02, the walls re-attempted + the first continuation member)

Scope: the two walled opens' documented leads, then the continuation map. One new member
decoded on paper, semantic-audited, implemented and measured (MakeArmyInfoWindow); the
NavyRoster wall moved substantially; the ShowAskIP wall confirmed with its root cause
identified from three corpus precedents. No currently-exact member changed bytes.

### The MakeNavyRosterDialog lead WORKED (41/768 → 130/768)

The lead ("drive the formal enregistration with an earlier first use of tf") was right in
spirit: the target evaluates `tf->home_` BEFORE the GetPortZone call (esi holds it across
the call, `cmp esi,eax` after). Spelling it as a named local —

    TPortZone *home = tf->home_;
    if (gOcean->GetPortZone(tf->id_) == home) {

— triggered the whole early shape: `mov eax,fs:0` hoisted above the SEH pushes (proven
corpus style: resourcemgr's exact GetString does the same), `mov eax,[esp+0x10]` loading tf
between the SEH pushes and `mov fs:0,esp`, the 16-bit `mov ax,[eax+0x1c]` id load with the
whole-slot push, esi = home across the call. **The first 27 bytes of the function are now
exact** (first_difference 0x0e → 0x1b); equal unmasked 41 → 130. The inlined
`roster->Setup(page->superview_, …)` spelling measured WORSE (80/768) — the named
`homeView` local for branch A's superview is what the target has (its ebp). Residual (wall,
updated): built frame `sub esp,0x50` vs target `sub esp,0x48` (8 bytes), roster enregistered
in edi/zeroed `xor edi,edi` vs the target's `push ebp; xor ebp,ebp` (roster lives in ebp for
the whole function, `mov eax,ebp` at the return), and the edi/esi save interleave (target
pushes edi AND esi before the home load; ours only esi). Three probe tags: uvmm-r3-nr1
(130/768, the keeper), uvmm-r3-nr2 (80/768, reverted).

### ShowAskIPDialog wall CONFIRMED, root cause identified (29/302, unchanged)

Two new probes: the reference-alias spelling (`CStr255 &rb = b; rb = gEmptyString;`,
27/302 — worse) and the plain implicit `b = gEmptyString;` (27/302 — but NOTE: it fixes the
address materialization, emitting the target's fresh `lea eax,[esp+0x10]; push eax` where
the `.operator=` spelling reuses the ctor's returned eax; the `.operator=` form stays best
overall at 29/302). The `.operator=` spelling is retained. Corpus forensics gathered this
round (for the next lane):

- resourcemgr's EXACT GetString (`text = gEmptyString`, text a CStr255& formal) constructs
  the conversion temp **in a dead incoming formal slot** (strListID, dead after the id math)
  — VC5 borrows dead caller-stack space before anything else;
- uvmg's EXACT ShowOfferDesk (`text = gEmptyString`, text a local) frame-allocates the temp
  and **re-derives its address with a fresh lea** — no eax reuse;
- our EXACT DoIt push-allocates its by-value arg temp (`push ecx` at entry, no SEH);
- our EXACT DoMPlayerDialog push-allocates by-value arg temps even under SEH.

All four ShowAskIP deltas (frame block `sub esp,8` vs `push ecx`; eax-reuse vs fresh lea;
cell-store order in the StuffValues dance; the ebx/ebp role swap) are downstream of ONE
VC5 temp-placement choice that no honest spelling reached in 6 probes across two rounds.
The image contains 9 OTHER functions with the exact `push ecx`-after-SEH prologue (0x4a03c0,
0x4a99e0, 0x4dec50, 0x58fa90, 0x5a07b0, 0x5f0400, 0x606650, 0x64b9b0, 0x64c450 — other TUs,
undecoded) — a future lane could find one whose source shape is known. Probe tags:
uvmm-r3-p1 (alias), uvmm-r3-p2 (implicit).

### MakeArmyInfoWindow — decoded in full, implemented, 211/228 (NEW member)

`?MakeArmyInfoWindow@TViewMgr@@QAEDFPAJ@Z` @0x678990, 252 bytes, non-virtual
char(short id, long *list) — the map pinned this address as ShowQueryWindow; the ±drift is
the file-static functions the map (publics only) does not list (see below). Verdict:
**CLEARED semantics** (audited on paper before building): GetWindow(0xc1c), nil
MessageBox/Break(0x753580, 0x4ec); SetModality(1); 'GOLD' subview; V118(id, list) (slot 118,
0x1d8 — two stack args, the short formal read 32-bit wide and pushed raw, the corpus
short-formal form); GetTopLeftFor (slot 16) + Locate(point, 0) (slot 61); TWO separate
`if (gold)` blocks — 'okay' and 'cncl' subviews each get `cursorID_` (TView +0x4e, WORD
store) = 0x425, each guarded by its own nil test of BOTH the subview and gold; PoseModally
→ Close → Free → `return result == 0x6f6b6179` (sete). Implemented with a TView-derived
TGoldList stand-in (p105..p117 + V118(short, long*) — never constructed, no vtable
emitted). Measured 211/228 unmasked (24 masked), first_difference 0xea,
**built_stripped 252 vs target_stripped 251**. The open residue is exactly the epilogue:
the target ends `cmp edi,'okay'; pop edi; pop esi; pop ebx; sete al; add esp,8; ret 8`
with NO `xor eax,eax`, our build emits the xor (2 bytes) and pops ebx after sete. Four
return spellings probed (plain return / char local / bool local / ternary — uvmm-r3-aiw4..7,
all 211/228): VC5 always zero-extends the comparison result. The no-xor shape is shared by
the neighbouring function's tail at 0x678894 (image-wide byte search found exactly these
two no-xor instances vs ShowAskIPDialog's xor-present form at 0x678dfc, which is our exact
member) — the source spelling that produces it remains unreached; next lead: MakeCivInfoWindow's
body (0x6786d0 region) shares the shape, decode it from its `if (result == 'okay')` branch
at 0x6786d5 and read its return statement's context.

### Continuation decode notes (round-4 surface)

- **The ±drift explained**: the four tiny BSS zeroers + a `ret 4` stub are file-static
  functions between the map's publics: 0x6788f0 (13 B: zeroes 0x766908/0x76690c — the
  gStr766908 pair), 0x678910 (13 B: 0x766938/3c), 0x678930 (23 B: the query-state longs
  0x766910/14/18/1c — Round 1's xref note), 0x678960 (23 B: 0x766928..34), 0x678ad0
  (`ret 0x4`, 3 B). Not in members.json: no map names exist for statics.
- **MakeSuperNavyRoster** (@0x676ce0, `QAEXXZ` void()): allocates a DIFFERENT class than
  MakeNavyRosterDialog — Func6a73a5(0x90) + ctor ILT 0x407590 + vptr store 0x708a00, whose
  slot 112 [edx+0x1c0] takes THREE args (superview, &location{0xc,0x55}, &extent{0x22b,0x1a4})
  — vs TNavyRoster (0xd4 bytes, ctor ILT 0x407658) whose slot 112 is V112(tf), one arg, and
  whose Setup is called directly at 0x5b2f30. The super-roster then stores 'page' at
  [ebp+0x1c], runs TWO AddInfoBar(CStr255(gEmptyString), view, 0) dances (edi = the page's
  superview first, ebp = the roster second), then the common tail (gPtr75a60c point, Locate,
  gSub766088 save, 'srus' V131(0x2b6b,0x2b6c) + V114(1,0), Func657fd0(style,0,0x10,0x2b6b,
  gShort75bcd4), 'titl' V116(0xde2,0xc,0)/V110/V114/GetFrame/CopyRect/InvalidateRect…).
  MakeSuperArmyRoster is at 0x6773d0 (not the map's 0x6773b0 — int3 padding), window 0xdac,
  Break lines 0x2b0/0x2b1; the family continues at 0x6777d0/0x677bd0 (all QAEXXZ).
- The earlier-build map offsets for this TU (line 7634–7648 of map_symbols_private.jsonl):
  SuperNavy 2516880, SuperArmy 2518608, SuperCiv 2519616, Development 2520624,
  PlanetSeed 2521568 (`QBEKPBDAAVCStr255@@00HDD@Z`), SuperPlanetSeed 2523136
  (`QBEKAAVCStr255@@@Z`), CivInfo 2523504 (`QAEDPAVTCivUnit@@@Z`), ArmyInfo 2523744
  (`QAEDFPAJ@Z`), Cheater 2523984 (`QAEXW4CheaterType@@@Z`), MissionSnooper 2524016
  (`SAXXZ` static), ShowQueryWindow 2524208 (`QAEXXZ` — void(); 0x678990 is NOT it, it is
  ArmyInfo; re-pin ShowQueryWindow by xref — candidate 0x678aa0..0x678c30), PostModal 2524880,
  ConfirmQuit 2525104.

### Before → after (the three numbers)

- BEFORE (round 2): 13 code members measured, 11 exact outside relocations, 2 open; 5 data
  rows; object 15,783 bytes; code bytes_compared 2,404 / bytes_equal 1,404.
- AFTER (round 3): 14 code members measured, **11 exact outside relocations** (nothing
  regressed; the round-1/2 eleven re-verified equal), 3 open — ShowAskIPDialog 29/302
  (wall confirmed), MakeNavyRosterDialog **130/768** (was 41), MakeArmyInfoWindow 211/228
  (new); 5 data rows all equal; object **16,320 bytes** (+537); code bytes_compared 2,632 /
  bytes_equal 1,704; data 81/81 equal, 60 relocation bytes. Member lengths (built_stripped
  vs target_stripped): ArmyInfo 252/251, NavyRoster 929/951 (length column unchanged:
  built_length_available 952 = 952), ShowAskIP 358/373.
- Object total 15,783 → 16,320; exact-member count 11 → 11 (the opens' windows improved:
  NavyRoster +89 equal bytes, ArmyInfo new at 92.5% of unmasked); the NavyRoster first
  difference moved 0x0e → 0x1b.

### Builds, evidence, drift

- Builds: uvmm-a3 / uvmm-b3 (build.sh, /O2 /Ob2 verified — the eleven exact members'
  bytes are themselves the flag proof); objects 16,320 bytes each, differing in exactly
  1 byte (COFF timestamp @4); sans-timestamp sha256 both d0928fb2e9edbb21…; copied into
  build-a/ build-b/.
- Source digests (before AND after every build, unchanged through the close-out):
  UViewMgr.more.cpp 1c9c9412976e3970…, decls.h 9d674f3d2a88ce…, host.cpp a7bb5ab493caf4….
- Snapshots: snap-0-round2-final, snap-1-before-probe1, snap-2-round3-final (md5s recorded
  in /tmp/opencode/uvmgmore/).
- Evidence regenerated per build.sh: uvmm-{a,b}.json + uvmm-{a,b}-public.json +
  reports-uvmm-{a,b}/ (19 reports each) + input_audit_uvmm_{private,public}.json —
  0 byte arrays, 0 hex literals, 0 inline asm, 0 bytes found in reference (pure C++).
- Drift: hunt_drift.py drift-r3-t1 and drift-r3-t2 — **OK** twice (throwaway tags; the
  canonical -a/-b dirs were only ever written by cp from the uvmm-a3/uvmm-b3 build tags).
- Probe history this round: uvmm-r3-base, -p1, -p2, -nr1, -nr2, -aiw1..7 (14 builds).

## Round 4 (2027-01-02, the two Super-roster factories decoded + the packer wall found)

Scope: MakeSuperNavyRoster (0x676ce0) and MakeSuperArmyRoster (0x6773d0) decoded IN FULL on
paper first, semantic-audited (both CLEARED), implemented and measured; the NavyRoster
residual probed (one keeper); the ArmyInfo tail probed (wall confirmed). No exact member
changed bytes. A tooling note: the two opening disassembly dumps raced on the shared
slice.bin scratch file and the first SuperNavy dump held SuperArmy's bytes at SuperNavy
addresses — re-dumped sequentially with distinct files before anything was decoded from
them; all addresses below are from the verified dumps.

### The roster-view family (decoded from the target, not from the map)

Four classes share one base ctor: **0x5c4c70** (push esi; call its own base via ILT; vptr
**0x7099c8**; zero +0x80/+0x84; short +0x66 = -1; short +0x68 = +1; ret). TNavyRoster's ctor
**0x5b2e90** calls it, zeroes +0x88..+0xa0, stores vptr **0x707ed0**. The two NEW members news
two more shells of the same base:

| class | size | vptr | ctor shape at the new site |
|---|---|---|---|
| TSuperNavyRoster (declared stand-in) | 0x90 | 0x708a00 | base call → **vptr → body stores** (f88_, f8c_ = 0 from ebx) |
| TSuperArmyRoster | 0x8c | 0x6f78d8 | base call → **short f88_ = -1 → vptr** |

**The inlined-ctor store-order rule GENERALIZED (corpus rule): init-list stores precede the
vptr store; ctor BODY stores follow it.** SuperNavy's target shows vptr-f88-f8c INSIDE the
new-expression's null guard (body stores = construction work); SuperArmy's shows the -1
store BEFORE the vptr (an `f88_(-1)` initializer). Round 1's colink4/cdib rule was the
init-list half of this.

Other decode facts (all verified against the dumps):
- **0x6a73a5 IS operator new itself** (malloc call + new-handler check at 0x7187d8): the
  plain `new` source spelling reproduces `push size; call; add esp,4; spill; cmp; state=0;
  je; call ctor` exactly. SuperNavy allocates 0x90, SuperArmy 0x8c — the shells' sizeof
  CONFIRMS the member decode (base 0x88 + 2×4 vs base + 1×2).
- The V112 slot-112 override of both shells takes THREE stack args (superview, &location
  {0xc,0x55}, &extent{0x22b,0x1a4}) — targets 0x5badf0 / 0x4c53f0, both forwarding to a
  shared helper (ILT 0x409863) with (0, ptr, 5, 5, ptr, ptr, 0). Our stand-in declares
  `V112(TView *, const SimpleVPoint &, const SimpleVPoint &)` on the shared base
  TSuperRosterBase (: TSlots112, +0x1c = id_ — the TEventHandler::id_ position; +0x64/+0x66/
  +0x68 shorts; +0x80/+0x84 longs; sizeof 0x88 so the shells' members land at +0x88).
- **The arg temporaries are UNNAMED**: the target builds extent FIRST, then location
  (right-to-left evaluation of `V112(superview, SimpleVPoint(0xc,0x55),
  SimpleVPoint(0x22b,0x1a4))`), stores them POST-push (`movl $0x22b,[esp+0x20]` with the
  three arg pushes already made), and reuses the dead new-expression EH-spill cell for the
  extent. NavyRosterDialog's target does the SAME (spill cell == extent cell) — the round-2
  named-local spelling there was wrong in the same way (fixed this round, below).
- The 'page' fourcc store is `roster->id_ = 0x70616765` (+0x1c); the target schedules it
  INTO the first AddInfoBar dance (between its three pushes and `mov ecx,esp`); ours emits
  it after the whole dance — a documented residual.
- The AddInfoBar dance (twice, view = superview then roster): `push 0; push view; push
  ecx`(junk = the by-value temp slot) → temp ctor (ILT) → AddInfoBar (ILT 0x40515a →
  0x658d30) → `add esp,0xc`; the temp's address EH-spilled to a dead cell each time.
- The common tail: gPtr75a60c point (Locate's flag=0 arg pushed FIRST, then &point — slot
  61), oldCache = gSub766088 into the extent cell, the 'srus' dance (V131(0x2b6b,0x2b6c),
  V114(1,0)), Func657fd0 with the four RGBColor byte-zeros interleaved after its pushes,
  'titl' V116(0xde2, **0xc** navy / **0xb** army, 0), V110(style,0), V114(1,0), GetFrame,
  the 4-mov CRect copy, ::CopyRect, InvalidateRect(&moved,1), SetModality(1),
  SetDialogItems('okay','okay'), PoseModally (discarded), **f88/f8c hoisted before Close**
  (navy reads both longs; army reads the short 16-bit), Close, `gSub766088 = oldCache`
  UNCONDITIONAL, Free.
- **The super-navy epilogue is three-way** (audited: branch polarity, 16-bit loads, widths):
  `if (f8c) { if (*(short*)(f8c+8)==0) mgr->M60bc90(*(void**)(f8c+0x18)); else {
  mgr->M60bb70(0); mgr->M60afb0(3); mgr->V123(*(short*)(f8c+0x30)); } } else if (f88)
  mgr->M60bc90(f88);` — the mgr re-derived per call (`[reg+0x130]` reload each time, this
  reloaded from its frame slot into esi inside the branches).
- **The super-army epilogue**: `if (f88 != -1) { mgr->M60afb0(1);
  gMgr75bfd8->M4bdd90(f88); mgr->V123(*(short *)((char *)gPtr7606f4 + 0x5c + f88 * 212)); }`
  — the ×53 lea/shl/sub chain proves the source's `* 212` (212 = 4·53, scaled at the memory
  operand); M4bdd90 (0x4bdd90, on the manager at global 0x75bfd8) stores the id at +0x144
  and compares -1. New globals: gMgr75bfd8 (0x75bfd8), gPtr7606f4 (0x7606f4).
- **TArmyRosterMgr gains the vtable**: its vtable runs to slot 123 (the call is `[vt+0x1ec]`)
  — our first stand-in derived TSlots124 and put V123 at slot 124 (caught by measurement);
  the class now derives TSlots123 with V123 at 123 (0x1ec), plus M60afb0 (0x60afb0, short
  formal), M60bb70 (0x60bb70), M60bc90 (0x60bc90) — the latter two call M60afb0(2) inside.
  count_ (0x9a) / rosters_ (0xb4) offsets unchanged; MakeGarrisonWindow stayed exact.
- MakeSuperNavyRoster: window 0x2506, Breaks 0x1c9/0x1cb; MakeSuperArmyRoster: window
  0xdac, Breaks 0x2b0/0x2b1. Both QAEXXZ non-virtual (bare `ret`; this spilled to the
  frame).

### Before → after (the three numbers)

- BEFORE (round 3): 14 code members measured, 11 exact, 3 open; object 16,320 bytes; code
  bytes_compared 2,632 / bytes_equal 1,704 (object mode).
- AFTER (round 4): 16 code members measured, **11 exact outside relocations** (the round-1/2/3
  eleven re-verified equal — no regression), 5 open — ShowAskIPDialog 29/302 (untouched,
  wall stands), MakeNavyRosterDialog **132/768** (was 130; the unnamed-temp spelling), 
  MakeArmyInfoWindow 211/228 (unchanged; wall confirmed), **MakeSuperNavyRoster 169/693**
  (new), **MakeSuperArmyRoster 167/655** (new); 5 data rows all equal (81/81, 60 reloc
  bytes); object **28,145 bytes** (+11,825); object code bytes_compared 3,980 /
  bytes_equal 2,042; relocation_bytes 920. Member lengths (built_stripped vs
  target_stripped): SuperNavy 840/837, SuperArmy 802/799, NavyRoster 932/951 (was 929),
  ArmyInfo 253/251. Object total 16,320 → 28,145; exact count 11 → 11.
- Linked diagnostic (host.exe): NavyRoster 157 equal, ArmyInfo 217, SuperNavy 194,
  SuperArmy 191.

### The slot-packing wall (NEW — the main wall this round; affects all three roster factories)

The target's VC5 packs the arg temporaries over DEAD cells: the Setup/V112 extent temp
lands ON the new-expression's EH-spill cell (state=-1 already stored → spill dead), the
location temp right above it, and the later CRect copy packs over the dead location cells.
Our builds allocate SEQUENTIALLY (extent at spill+4, copy in fresh slots) — every [esp+X]
displacement below the new-expression shifts by +4, the frame grows 0x50→0x5c (navy) /
0x48→0x50 (roster), and the SEH-state store's encoding degrades from disp8 to disp32
(0x80 > 0x7f — the +3 length deltas). Probes this round: named locals (p1), unnamed
temporaries (p2 — fixes the store ENCODINGS to the target's post-push form and the ctor
order, +10/+11 equal bytes), slot fix + per-call mgr (p3 — the keeper). The remaining cell
choices survived five further spelling ideas; no honest spelling reaches the packer. Next
lead: find a corpus function whose source is known that news an object under SEH and then
passes struct args by reference — read its spelling; or accept that VC5's temp-over-spill
reuse needs the exact statement sequence of the original file.

### NavyRoster: 130 → 132 (keeper)

`roster->Setup(homeView, SimpleVPoint(0xc, 0x55), SimpleVPoint(0x22b, 0x1a4));` (unnamed
temps) replaces the named locals — the store encodings now match the target's post-push
form. The frame/register residuals (0x48 vs our 0x50; roster in ebp; save interleave) are
the packer wall above. Probe tags: uvmm-r4-nr1 (132, keeper); the round-3 keeper's other
findings stand.

### ArmyInfo tail: wall CONFIRMED (211/228, unchanged)

Five more return spellings probed or rejected this round; the operand swap measured
identical (211/36, uvmm-r4-a1, reverted). The distinguishing fact found: **the no-xor
`sete al` tail correlates with NON-VIRTUAL char returns in this TU** — MakeArmyInfoWindow
(QAEDFPAJ) and the function at 0x6787b0 (identified this round: ret 4, char(unsigned long)
= ConfirmQuit per the map's mangle list; same PoseModally→edi, Close, Free, cmp edi,'okay',
pop edi/esi/ebx, sete al tail) have NO xor; the virtual char returns MakeNewTownDialog
(UAEDF — exact, WITH xor, verified this round) and ShowAskIPDialog (UAED, xor at 0x678dfc)
have it. Total 9 probes across rounds. The xor costs 2 bytes and holds the ebx pop after
sete; a future lane could look for a corpus Q-mangled char-returning member whose source is
known. The neighbouring function at 0x6785e0 (see continuation) has a DIFFERENT tail shape
(branch on the comparison with a char local stored 1/0, returning edi) — not the lead it
looked like.

### Staging, builds, evidence, drift

- Builds: uvmm-a4 / uvmm-b4 (build.sh, /O2 /Ob2 — the eleven exact members are themselves
  the flag proof); objects 28,145 bytes each, differing in exactly 1 byte (COFF timestamp
  @5); sans-timestamp sha256 both d4980b213198443f…. Copied into build-a/ build-b/.
- Source digests (before AND after the canonical build): UViewMgr.more.cpp 153febf80d653f33…,
  decls.h 1a00f3ba4f5be7dc…, host.cpp 2e20c40184afb098….
- Snapshots: snap-0-round3-final (md5s matched the recorded round-3 digests), snap-1-before-supers,
  snap-2-supers-temps, snap-3-slot123-mgr, snap-4-navy-temps, snap-5-round4-final.
- Evidence regenerated: uvmm-{a,b}.json + uvmm-{a,b}-public.json + reports-uvmm-{a,b}/
  (21 files each) — a == b throughout; input_audit_uvmm_{private,public}.json — 0 byte
  arrays, 0 hex literals, 0 inline asm, 0 bytes copied from the reference (the string
  literals "Nil Pointer"/"Failure"/"mplaynow.exe" are the game's own, found in the
  reference); members.json/members.py gained the two Super rows (0x676ce0/837,
  0x6773d0/799).
- Drift: hunt_drift.py drift-r4-t1 and drift-r4-t2 — **OK** twice.
- Probe history this round: uvmm-r4-p1 (first supers build — the AddInfoBar TView* cast fix),
  uvmm-r4-p2, uvmm-r4-p3, uvmm-r4-a1, uvmm-r4-nr1 (5 builds + the canonical 2).

### Continuation (round 5 surface)

- The four remaining family members pinned by content so far: MakeSuperCivRoster 0x6777c0,
  MakeDevelopmentRoster 0x677bc0 (both QAEXXZ; the round-3 addresses 0x6777d0/0x677bd0 were
  +0x10 off), MakePlanetSeedDialog 0x677f70 (QBEKPBDAAVCStr255@@00HDD@Z, const, 7 formals;
  the 0x677f70..0x678490 stretch packs it and its neighbours with no ≥3-byte gaps — decode,
  never pad-scan, inside it), MakeSuperPlanetSeedDialog 0x678560 (QBEKAAVCStr255@@@Z,
  const; likely inside the same packed stretch). One more member verified by extent:
  0x6785e0..0x67874f (SEH, frame 0x10, ONE stack arg, tail = branch on `edi == 'okay'` with
  a char local stored 1/0, returns edi in eax) — NOT CivInfo per the map's mangle
  (QAEDPAVTCivUnit@@ would be ret 8); identify by xref before claiming a name.
- ConfirmQuit re-pinned: the map's 0x678d10 drifts; the real body is at 0x6787b0 (256 B,
  GetWindow(0xbc4), no SEH, `sub 0x8`, this in ebx, the no-xor sete tail). The new window id
  0xbc4 joins the decode map (0xdac garrison/super-army, 0x2506 super-navy).
- The packer wall (above) is the lead for NavyRoster/SuperNavy/SuperArmy/ArmyInfo-sized
  gains; a packer-cracking spelling would move hundreds of bytes at once.
- The ±drift table for this TU (map-offset+0x410560 → real): SuperNavy 0x676cf0→0x676ce0
  (-0x10), SuperArmy 0x6773b0→0x6773d0 (+0x20), ArmyInfo 0x6787c0→0x678990 (+0x1d0),
  ConfirmQuit 0x678d10→0x6787b0 (-0x560) — the map's tail publics are strongly permuted;
  pin EVERYTHING by content, never by offset.

