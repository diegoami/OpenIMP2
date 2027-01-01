# UTacViews.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND (the fourth)

Unit: **`D:\Epsilon\Cross\UTacViews.cpp`** — the smallest of the five un-reconstructed
`U*Views` census units (6 runtime records; UDiplomacyViews 14, UOceanViews 13, UOptionViews
10, UTradeViews 14). Status: **partial — 14 of 15 round-1 code members exact + 12/12 data
rows exact**; the one wall is MapUberPicture's CreateObject (9 byte-visible vptr bytes, see
the wall section). All of this on debut, from a standing start, in one round.

## Why this unit

Coordination: the third concurrent lane claimed `umacviewmgr` (module dir appeared 22:12,
UMacViewMgr.cpp — the Cross-pool preference); the D:\Epsilon-root lane and the two finished
bootstraps (CDib, UAssetMgr, UViewMgr.more) were avoided per the campaign notes. Within the
assigned `U*Views` domain this is the smallest unit by census clustering (cluster 67,
0x712130–0x7121a8, 6 records) AND it had the strongest proven-base story: all six classes
derive from the corpus-proven TView lineage (claim marker: `/tmp/opencode/utacviews_explore.py`).

## Anchors (pinned image; sha256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` verified before every read/evidence run)

1. **The six DYNCREATE records** (all const `@@B`, schema 0xFFFF — no `_$E` thunk, no
   `_init_` object, no `operator>>`, the uvmgmore flavor): TTacticalBattleView @0x712130
   (size 0x198, base classTView @0x6f4470), TTacArmyView @0x712148 (0x19c, base
   classTTacticalBattleView), TTacticalToolbar @0x712160 (0x9c, base classTCluster
   @0x6f4590), TTacMapUberPicture @0x712178 (0x9c, base classTMapUberUberPicture @0x711210),
   TTacticalAdiosPicture @0x712190 (0x94, base classTPicture @0x6f4530), TTacticalHolaPicture
   @0x7121a8 (0x94, base classTPicture). Class-name strings @0x750be4/0x750bd4/0x750bc0/
   0x750ba8/0x750b8c/0x750b70.
2. **The base-record chain, fully named from the census records**: TView 0x64 → TControl
   0x88 (0x6f44d0) → {TCluster 0x8c (0x6f4590); TPicture 0x94 (0x6f4530) → TOffLimitsPicture
   0x98 (0x70b6a8) → TMapUberUberPicture 0x98 (0x711210)}. All TView-lineage; the corpus
   TEventHandler (38 slots) + TView (slots 38..104, sizeof 0x64) blocks cover every inherited
   slot — verified against ??_7TTacticalBattleView's slot contents (45 DoSetCursor, 54
   HandleCursor, 56 DoPostCreate, 69 Draw, 72 DoMouseCommand, 7 Free, 18 DoKeyEvent land
   exactly where the corpus model says).
3. **CreateObject/GetRuntimeClass pairs** (ILT-resolved): 0x621910/0x621990,
   0x626aa0/0x626b20, 0x628b10/0x628bb0, 0x629a70/0x629b10, 0x629ba0/0x629c20,
   0x629ee0/0x629f60. Every GetRuntimeClass = `mov eax,<record>; ret` (6 B).
4. **TTacticalBattleView's macro cluster**: ctor @0x6219b0 (113 B), ??_G/??_E @0x621a70
   (30 B, calls ??1 via ILT 0x402e69, then operator delete 0x6A73E1 — cdib's delete),
   **??1 @0x621aa0 is a 5-BYTE `e9` tail-jump to ILT 0x4057ae → ??1TView @0x49ef40** — the
   implicit-dtor shape for a class whose members are all POD (uvmgmore's no-user-dtor rule,
   new sub-case: pure tail-call, no member destruction, no vptr collapse).
5. **The own-virtual slot map of ??_7TTacticalBattleView (0x712220, 116 slots)** — proven by
   EXACT image-vs-map gap matches (zero drift): 105=UpdateTile (2912), 106=InvalidateUnit
   (3072), 107=UnitRect (3152), 108=Scroll (3728), 109=DrawTile (320; the base body is the
   3-byte `ret 8` no-op!), 110..113=PlayAni ×4 in REVERSE declaration order (5632/5392/5184/
   4912 — the corpus reverse-overload rule again; declared (J,F,J), (CRect&,F,J,J),
   (J,const char*), (CRect&,const char*,long)), 114=GlideUnit (7648 exact), 115=DoGlideAni
   (9968, map 9964 — drift +4, the only drift in the whole cluster).
6. **The five derived classes' special members live in ANOTHER TU** (call it TU X): their
   vtables ??_7TTacArmyView @0x6ef778, ??_7TTacticalToolbar @0x6eec78, ??_7TTacMapUberPicture
   @0x6eeea8 (118 slots — one own virtual at slot 117, reading the +0x98 field),
   ??_7TTacticalAdiosPicture @0x6ef0e0, ??_7TTacticalHolaPicture @0x6ef310; their scalers in
   the 0x46a050..0x46a1c0 block; their dtors likewise; **and TTacMapUberPicture's
   constructor at 0x5c8740** (calls ??0TOffLimitsPicture, stores ??_7TTacMapUberPicture,
   zeroes the base-class field at +0x94). The earlier-build map lists NONE of these as
   UTacViews.obj publics — consistent.

## Member table (round 1: 15 code + 12 data)

| # | member | target | bytes | verdict | state |
|---|--------|--------|-------|---------|-------|
| 1 | ?CreateObject@TTacticalBattleView@@SGPAVCObject@@XZ | 0x621910 (90) | 62/62 | CLEARED (macro; SEH new; ctor CALLed via ILT) | **exact** |
| 2 | ?GetRuntimeClass@TTacticalBattleView@@UBE... | 0x621990 (6) | 2/2 | CLEARED (macro) | **exact** |
| 3 | ??0TTacticalBattleView@@QAE@XZ | 0x6219b0 (113) | 105/105 | CLEARED (see audit) | **exact** |
| 4 | ??_GTTacticalBattleView@@UAEPAXI@Z | 0x621a70 (30) | 22/22 | CLEARED (macro shape) | **exact** |
| 5 | ??1TTacticalBattleView@@UAE@XZ | 0x621aa0 (5) | 1/1 | CLEARED (implicit dtor = tail-jmp to ??1TView) | **exact** |
| 6 | ?CreateObject@TTacArmyView@@SGPAVCObject@@XZ | 0x626aa0 (83) | 55/55 | CLEARED (ctor INLINED: base call + external vptr) | **exact** |
| 7 | ?GetRuntimeClass@TTacArmyView@@UBE... | 0x626b20 (6) | 2/2 | CLEARED | **exact** |
| 8 | ?CreateObject@TTacticalToolbar@@SGPAVCObject@@XZ | 0x628b10 (128) | 96/96 | CLEARED (in-class ctor INLINED, body-assignment order) | **exact** |
| 9 | ?GetRuntimeClass@TTacticalToolbar@@UBE... | 0x628bb0 (6) | 2/2 | CLEARED | **exact** |
| 10 | ?CreateObject@TTacMapUberPicture@@SGPAVCObject@@XZ | 0x629a70 (113) | 72/81 | **wall** (target stores NO derived vptr; see below) | 72/81 |
| 11 | ?GetRuntimeClass@TTacMapUberPicture@@UBE... | 0x629b10 (6) | 2/2 | CLEARED | **exact** |
| 12 | ?CreateObject@TTacticalAdiosPicture@@SGPAVCObject@@XZ | 0x629ba0 (83) | 55/55 | CLEARED | **exact** |
| 13 | ?GetRuntimeClass@TTacticalAdiosPicture@@UBE... | 0x629c20 (6) | 2/2 | CLEARED | **exact** |
| 14 | ?CreateObject@TTacticalHolaPicture@@SGPAVCObject@@XZ | 0x629ee0 (83) | 55/55 | CLEARED | **exact** |
| 15 | ?GetRuntimeClass@TTacticalHolaPicture@@UBE... | 0x629f60 (6) | 2/2 | CLEARED | **exact** |
| d1..d6 | the six const records | 0x712130..0x7121a8 (24 ea) | 16/24 linked ea | CLEARED (pointer fields = relocations) | **exact outside masks** 12/12 |
| d7..d12 | the six class-name strings | 0x750b70..0x750be4 | full | CLEARED (content-hash names match the earlier map: GPJL/NHCF/BHGN/CMNL/DGBM/MLNO) | **raw exact** 6/6 |

All length claims above are `built COMDAT vs target window` (built_stripped/target_stripped
equivalent at object level): every exact member is length-exact; the wall member is
length-exact too (113/113 — the diff is content, 9 vptr bytes, not length).

## Semantic audits (paper-first; verdicts recorded)

**CreateObject ×6 (macro body)** — SEH frame (`push -1; push <handler>; fs:0 swap`),
`push <sizeof>`; `call operator new`; `add esp,4`; NULL-test; construct-or-return. Two
shapes: the **EH-state form** (TBV, `push ecx` slot + `c7 44 24 0c 0` init + `je +0x16`,
ctor CALLed via ILT because of the pragma below) and the **esi-saved form** (TAV/Toolbar/
Adios/Hola/MapUber, `push esi; mov esi,eax; cmp; je; mov ecx,esi; <inlined ctor>; mov
eax,esi`). Both fall out of the spellings below; first-spelling exact for five of six.
CLEARED.

**??0TTacticalBattleView (113 B)** — base TView ctor call; the memset setup hoisted by the
scheduler to just after it in the target's argument order (`33 c0` value, `b9 28` size,
`8d be e8` destination — right-to-left); vptr store (the out-of-line COMDAT keeps
vptr-first); the fifteen field stores in EXACTLY this order: 0x64(0), 0x68(0), 0x78(0,word),
0x98(1,byte), 0xa4(−1), 0xc0(0), 0xd4(0), 0x6c(0), 0x70(0), 0x74(0), 0xbc(0), 0xdc(0),
0xe0(0), 0xe4(0), 0x194(0); `f3 ab` rep-stosd (40 dwords at +0xe8); `mov eax,esi; pop edi;
pop esi; ret`. Field layout (declaration order = memory order): 0x64/0x68/0x6c/0x70/0x74
longs, 0x78 short, 0x7c..0x94 seven uninitialised dwords, 0x98 byte, 0x9c/0xa0 uninit,
0xa4 (−1), 0xa8..0xb8 five uninit, 0xbc/0xc0, 0xc4..0xd0 four uninit, 0xd4, 0xd8 uninit,
0xdc/0xe0/0xe4, 0xe8 `tiles_[40]`, 0x188..0x190 three uninit, 0x194. sizeof 0x198 ✓ (host
exit 148 = 1428 & 0xff = the six record sizes summed — all six sizeofs verified at runtime).
**Two mechanisms were needed** (each probe-verified): (a) the stores are BODY assignments —
the init-list spelling makes VC5 reorder them by displacement width (probe utv-r1-can-a);
(b) `#pragma auto_inline(off/on)` around the definition — the memset spelling is otherwise
auto-inline-eligible and VC5 expands it into all three construction paths (probe
utv-r1-probe5), while the target CALLS the ctor via the ILT everywhere. CLEARED.

**??1TTacticalBattleView (5 B)** — implicit destructor, no members need destruction → pure
tail-jmp to ??1TView. No user dtor declared (uvmgmore's rule; the user-empty spelling would
add the entry-vptr store and cost ~25 bytes). CLEARED.

**The five derived constructions** — TTacArmyView / TTacticalAdiosPicture /
TTacticalHolaPicture: IMPLICIT ctors (no user ctor) fully inlined: `call <direct-base ctor>;
mov [esi],<external vtable>` — the external vtable reference is the key-function mechanism
(below). TTacticalToolbar: in-class USER ctor, BODY-assignment spelling (`flag8c_=0; …;
byte98_=0;`) — the init-list spelling puts the stores BEFORE the vptr, the target has
vptr-first-then-stores (probes can-a/probe3). TTacMapUberPicture: in-class USER ctor,
INIT-LIST spelling (`: flag98_(0)`) — here the target has field-store-BEFORE-vptr (the two
neighbouring classes demonstrably use the two different spellings). CLEARED ×5 except the
MapUberPicture vptr anomaly (the wall).

**The key-function mechanism (NEW, probe-established)** — the macro's GetRuntimeClass does
NOT anchor a vtable. VC5 emits ??_7<Class> in the TU that defines the **first user-declared
non-inline virtual**. Evidence: probe can-a (TBV with all virtuals host-defined) emits NO
vtable; colink3's TCommand/TModalMessageCommand (DoIt defined in-TU) emit theirs. The five
derived classes get a **private-first virtual declared before DECLARE_DYNCREATE and defined
only in the host** — Draw for TTacArmyView, DoEvent for Toolbar/Adios, DoKeyEvent for
MapUberPicture, DoPostCreate for Hola — which keeps their vtables/scalers/dtors/ctors out of
this object, exactly as the earlier-build map shows. (In the image TU X owns those five
classes' key functions — the 0x46axxx scaler block + 0x6efxxx vtable region + MapUberPicture's
0x5c8740 ctor.) CLEARED for this round's surface.

## The wall: ?CreateObject@TTacMapUberPicture (72/81)

The target constructs `new TTacMapUberPicture` as: `new(0x9c)`; NULL-test; `mov ecx,esi`;
**`call ??0TOffLimitsPicture`** (the base-ctor chain folds PAST the direct base —
TMapUberUberPicture's implicit ctor is inlined away — landing on the grandbase ctor
@0x5c8740 in USuperMap's TU, which stores ??_7TMapUberUberPicture = 0x70c000 and zeroes the
TOffLimitsPicture field at +0x94); then `mov dword [esi+0x98], 0` (the derived field);
**NO derived vptr store anywhere** — ??_7TTacMapUberPicture (0x6eeea8, 118 slots, slot 0 =
this TU's GetRuntimeClass) is never stored by this construction. My build emits the same
bytes PLUS the 9-byte `c7 06 <vptr>` store that VC5 unavoidably emits for a polymorphic
class's inlined ctor. Nine spelling variants were measured across probes can-a/probe0..7;
the closest (in-class init-list ctor) reproduces all other 81−9 bytes. Continuation ideas:
(1) check whether TTacMapUberPicture's ORIGINAL class body declared no virtuals at all and
the DoKeyEvent/DoPostCreate map publics came from a sibling TU's copy of the header (the
mangles are UTACVIEWS-side, but the earlier-build map's attribution could merge); (2) try a
class-body ordering where the key anchor is the SLOT-117 virtual itself; (3) ask the owner
whether a `#pragma`-assisted construction (auto_inline around CreateObject) changes the
expansion — canonical flags stay /O2 /Ob2 regardless.

## What the object emits beyond the round's members (expected, harmless)

CObject inline COMDATs (??3/??2/AssertValid/Dump — cdib's class), TView::WindowToLocal
(slot 104's inline body, emitted standalone — its tagPOINT/SIZE conversion helpers came with
it), and for the five derived classes unreferenced linkonce COMDATs (??0 ×4, ??_G/??1 ×5 +
the base ??1 chains) that any linker drops — the earlier-build map is a LINK map and never
listed them. Input audit: 0 byte arrays, 0 hex literals, 0 inline asm, 0 bytes/strings found
in the reference — pure C++.

## Evidence (build-a ≡ build-b; the two objects differ in exactly 1 byte = COFF timestamp)

- Target: 4,024,320 B, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
  (verified before every read and evidence run).
- Functions: 15 compared, missing 0, **exact_outside_relocations 14**, bytes 535/544 equal.
- Data: 12 rows, **exact_outside_relocations 12**, linked 184/184 unmasked bytes equal,
  6 raw-exact (the strings).
- Linked (diagnostic): compared 15, exact 0 — the stand-in host's layout, not the candidate,
  determines placement (canonical convention).
- Artifacts: `.local/evidence/modules/{utacviews-a.json,utacviews-a-public.json,
  utacviews-b.json,utacviews-b-public.json,reports-utv-a/ (scratch),
  input_audit_utacviews_private.json,input_audit_utacviews_public.json}` — the report dirs
  for the canonical pair are under /tmp/opencode/utacviews/reports-utv-{a,b}/ (scratch);
  module-local build-a/build-b hold the canonical objects
  (md5 fcd5f65fc94da52ad794cee3a5187cf6 / b3292b3eb4708cb08cf4da9dba781aba).
- Probe history: utv-r1-probe0 (dtor-first spelling: vtable suppression discovered, extra
  ??0/??_G(E) side effects), probe1 (override-first anchors), can-a (init-list ctor: reorder
  + inline findings), probe2..4 (loop spellings: call-form found, setup order off), probe5
  (memset+pragma plan), probe6 (pragma: 14/15, MapUber regression measured), probe7
  (MapUber external-ctor attempt: worse, reverted), probe8≡can-a. All scratch tags under
  /mnt/c/Temp/openimp2/build/; the canonical -a/-b were never touched by wiping scripts.
- Drift: hunt_drift.py OK twice at round end (tags utv-drift-end1/end2); source md5s match
  the final snapshot (/tmp/opencode/utacviews/snap-2).

## Continuation notes (next lane)

1. **The ~90 remaining members** (all pinned by the earlier-build map; sizes via map gaps,
   xref-pin anything past ~0x627xxx): the TTacticalBattleView method set (Free 0x621ac0 —
   reads the global at 0x75a60c three times; DoPostCreate 0x621bd0; ShowTurnsRemaining;
   DoKeyEvent; DoMouseCommand; ConvertPoint; ForceNoRedraw; Tile2Rect; InvalidateTile;
   UpdateTile 0x622470; InvalidateUnit; UnitRect; MakeTileVisible; CenterOnTile; Scroll;
   DoSetCursor 0x622860; HandleCursor 0x6228f0; PlayAni ×4 (0x622c40/0x622d50/0x622e20/
   0x622f10); GetUnitGWorld; GetUnitXOffset; AnimateFiringUnit; GlideUnit 0x6236f0;
   GetGWorldBaseAddress; DoGlideAni 0x624000; the three Copy*TransBits blits; BracketRect;
   SetCurrentPlayer; UpdateSelectionBlink; KillSelectionBlink; DrawDecorativeCorners;
   ScupperRects) and the other five classes' methods (TAV: StuffValues 0x626bb0-ish, Draw
   0x627180, GetFoxholeIndex, GetUnitFrame, ManipulateRect, DrawTile 0x627800 (3.4 KB),
   DrawUnit; Toolbar: DoPostCreate 0x628bd0, Draw 0x628d90, DescribeUnit, SetUnit, SetTarget,
   SetActionMode, DoEvent; MapUber: DoPostCreate 0x629b30, DoKeyEvent 0x629b70; Adios:
   DoPostCreate 0x629c40, DoEvent 0x629e70; Hola: StuffValues).
2. **Decode UpdateTile FIRST of the own virtuals**: it is TTacticalBattleView's
   first-declared new virtual (slot 105). When its body lands IN-TU it becomes the key
   function, ??_7TTacticalBattleView (0x712220, 464 B, 116 slots) starts being emitted by
   this TU, and the vtable becomes a data row of this module. Until then the vtable stays a
   foreign public (this round deliberately has no vtable row).
3. **The `??_C@_0BP@OBNK@D?3?2Epsilon?2Cross?2UTacViews?4cpp?$AA@` __FILE__ literal** (32 B),
   `"\n("` (??_C@_02JOFJ@?6?$CI?$AA@), and the two `kBrighterPaletteReindex`/
   `kRedderPaletteReindex` pointer tables arrive with their referencing members (the
   palette-reindex code and the Break-style reporters). CDib::BytePitch's out-of-line COMDAT
   (?BytePitch@CDib@@QBEHXZ — a UTacViews.obj public!) arrives with whichever member calls it.
4. **The MapUberPicture wall** (above) — three probe ideas listed; also worth checking
   whether TU X (0x46axxx text / 0x6eexxx–0x70c000 rdata) is ONE unit (the census's
   UTacPlayer clusters sit at 0x711a48/0x711e28, adjacent to this unit's records) — if TU X
   is bootstrapped later, its CreateObject/ctor/dtor/vtable model should be reconciled with
   this module's key-anchor spelling.
5. **Co-link convention**: this module defines the six classes; the shared TView-lineage
   blocks (TEventHandler/TView) are the corpus canonical ones (mcappui model, verbatim). The
   host stand-ins define the full 0..115 slot chain; a future image must never link this
   module's decls.h with another module's fork of the same blocks (C3 conflict class, the
   colink3 rule).
6. `?ScupperRects@@YADABVCRect@@AAV1@1@Z` (char return, three CRects) is the TU's first
   public in the earlier map (offset 2171088, before CreateObject) — in the final image it
   sits before the macro cluster; pin it by xref before trusting the gap.
