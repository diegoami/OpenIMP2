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
