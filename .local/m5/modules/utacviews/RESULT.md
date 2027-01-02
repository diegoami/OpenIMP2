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

---

## Round 2

Status: **partial — 43/43 compared code members exact outside relocations (4,199/4,199 unmasked
bytes; 8 raw exact; 8 linked exact / 463 B; 4/4 gaps exact / 147 B) + 15 data rows (14/15 exact
outside relocations in object evidence, 227/227 linked unmasked bytes, 8/8 raw-exact strings;
`??_7TTacticalBattleView@@6B@` unlocked and verified 116/116 slots)**. Zero Round 1 regressions;
the Round 1 `TTacMapUberPicture::CreateObject` wall is disproved and closed 113/113. Eleven
additional decoded, semantically audited methods remain in `UTacViews.cpp` for continuation
(documented walls / near-exacts below).

### Address-drift note (pinned image vs earlier-build map)

All addresses were scanned directly from the pinned image (SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`, 4,024,320 B). Up through
`TTacticalBattleView::GetUnitGWorld` (`0x623110`), `VA = map_offset + 0x40e980` (exact); past
`AnimateFiringUnit`/`GlideUnit`/`DoGlideAni`, the earlier-build map drifts by `+0x6a0..+0xd80`
(e.g., `GetGWorldBaseAddress` map-est `0x624120` → actual `0x623fd0`; `BracketRect` map-est
`0x626bc0` → actual `0x6267e0`; `TTacticalToolbar::CreateObject` map-est `0x628030` → actual
`0x628b10`; `TTacticalToolbar::SetUnit` map-est `0x628db0` → actual `0x6295b0`;
`TTacticalAdiosPicture::DoPostCreate` map-est `0x629180` → actual `0x629c40`;
`TTacticalHolaPicture::StuffValues` map-est `0x629f30` → actual `0x629f80`). Every Round 2
`members.py` row uses the verified pinned VA and stripped length.

### Key structural & semantic breakthroughs

1. **Round 1 `TTacMapUberPicture::CreateObject` wall disproved (72/81 → 113/113 EXACT)**:
   Direct re-inspection of pinned `0x629a70` shows `mov dword ptr [esi], 0x6eeea8`
   (`??_7TTacMapUberPicture@@6B@`) IS stored immediately before `mov dword ptr [esi+0x98], 0`
   (Round 1 misread a wrapped line in `explore2.out`). Changing `TTacMapUberPicture()` from
   init-list `: flag98_(0)` to body assignment `{ flag98_ = 0; }` (matching `TTacticalToolbar()`)
   closes `CreateObject@TTacMapUberPicture` 113/113 byte-exact.
2. **`??_7TTacticalBattleView@@6B@` unlocked (`0x712220`, 464 B, 116 slots)**:
   Decoding `TTacticalBattleView::UpdateTile` (slot 105, `0x622470`, 115 B — the first
   user-declared non-inline virtual defined in this TU) anchors the vtable in `UTacViews.obj`.
   All 116/116 slots carry relocations and were verified slot-for-slot against the pinned image:
   19 own/undecoded `TTacticalBattleView` slots (0, 1, 7, 18, 45, 54, 56, 72, 105–115) match
   exact symbol and target VA (including reverse-order `PlayAni` slots 113..110, with slot 112's
   true 5-arg non-const mangle `?PlayAni@TTacticalBattleView@@UAEXAAVCRect@@FJJJ@Z` fixed from
   Round 1's 4-arg `const CRect&`); all 97 inherited `TView` slots resolve 1-to-1 against the
   target's 97 unique inherited real VAs. Note: `tools/module_evidence.py` records `??_7` under
   `data` with `object: null` (it inspects code sections for relocations, whereas data sections
   hold DIR32 relocs for all 116 slots); all 116 relocs and linked vtable bindings are verified
   directly from the COFF reloc table + `host.exe`/`host.map`.
3. **Two new exact string literals unlocked**:
   - `??_C@_0BP@OBNK@D?3?2Epsilon?2Cross?2UTacViews?4cpp?$AA@` @ `0x750f18` (31 B — note:
     31 B including NUL, not 32 B as estimated in Round 1). Replacing `__FILE__` with the
     explicit literal `"D:\\Epsilon\\Cross\\UTacViews.cpp"` is required because VC5 hashes
     `__FILE__` with our staging path differently from the original path.
   - `??_C@_0M@PLK@FrogPicture?$AA@` @ `0x747e10` (12 B).
4. **Staging safety (`build.sh` / `compile.sh`)**:
   Updated `.local/m5/modules/utacviews/build.sh` and `compile.sh` to copy only `UTacViews.cpp`,
   `decls.h`, and `host.cpp` into `/mnt/c/Temp/openimp2/src-d/Epsilon/Cross/` (never `*.cpp`/`*.h`),
   avoiding collisions with concurrent `umissionsub`/`ucountryauto` lanes.
5. **Key mechanisms that closed exact members**:
   - **Reference-alias trick (AGENTS.md §8)**: `const long &it = in.top;` in `ScupperRects`
     flips VC5's initial `eax`/`ecx` parameter load tie-break from 140/144 to **144/144 EXACT**.
   - **Hex-grid half-tile offset**: `tileWidth88_ / 2` (not `(tileWidth88_ - col) / 2`) matches
     target `cdq; sub eax, edx; sar eax, 1` across `ConvertPoint`, `Tile2Rect`, `InvalidateTile`,
     `UpdateTile`, `UpdateSelectionBlink`.
   - **10-byte `TextStyle` + `RGBColor()` + by-ref `V110`/`V122` + `SetColor` inline helper**:
     matches the corpus-proven `uviewmgr`/`uvmgmore`/`ubattlereportviews` layout (`short face,
     size, style; RGBColor color;`) and `SimpleVPoint(const SimpleVPoint &)` copy ctor, closing
     both `TTacticalBattleView::DoPostCreate` (535/535 EXACT) and `TTacticalToolbar::SetUnit`
     (699/699 EXACT, using `GetIndString(int,int)` by-value return + `*(const CStr255 *)0xe7b`
     for MacApp resource-ID `SetText`).
   - **Private key-function anchors**: defining `UpdateTile` in `UTacViews.cpp` would otherwise
     cause VC5 to emit derived vtables when derived virtuals are defined in-TU; keeping private
     key anchors (`virtual ~Class();` or first-virtual defined only in `host.cpp`) on the five
     derived classes and on `TOneTimeAnimation`/`TScriptedAnimation`/`TGWorldPartView`/
     `TGWorldPartAnimation` keeps foreign vtable bodies out of this TU's linked publics.
6. **Semantic bugs caught by disassembly audit (AGENTS.md §5)**:
   - `TTacticalToolbar::DoEvent` (`0x629920`) and `TTacticalAdiosPicture::DoEvent` (`0x629e70`):
     target reads `sender->id_` (`[ebp+0x1c]` / `[edi+0x1c]`), NOT `event->id_` (**FIXED**;
     `TTacticalAdiosPicture::DoEvent` closed **68/68 EXACT**).
   - `TTacticalBattleView::DoKeyEvent` (`0x621fe0`): target `case 'A'/'a'` computes
     `(GetAsyncKeyState(0x11) & 0x8000) ? 'lock' : 'auto'` (`and eax, 0x0af9eefc` = `'lock' -
     'auto'`, `add eax, 'auto'`), NOT `'auto'` when Ctrl is held (**FIXED**; 375/375 bytes
     except VC5's algebraic choice `and ('lock'-'auto'); add 'auto'` vs `not; and ('auto'-'lock');
     add 'lock'`, documented wall).
   - `TTacticalBattleView::DoPostCreate` (`0x621bd0`): 3rd style block targets `srus`
     (`gSub766088`), NOT `sview`; final call is `BecomeTarget()` (slot 31 `+0x7c`), NOT
     `GetDefaultCursorRegion` (**FIXED**; closed **535/535 EXACT**).
   - `TTacticalBattleView::PlayAni` #1/#3 (`0x622c40`/`0x622e20`): guard is
     `unit && unit->tile_ != -1`; `PlayAni` #2 (`0x622d50`): `IOneTimeAnimation` arg order is
     `(this, rect, a4, a3, a6, aniId)` and `FreeAni(a5)` (**FIXED**; `PlayAni` #2 closed
     **157/157 EXACT**); `PlayAni` #4 (`0x622f10`): `IGWorldPartAnimationHelper` arg order is
     `(view, 0, this, loc, ext, 4, 4, 0)` and `sizeof(TScriptedAnimation) == 0x58` (**FIXED**).
   - `TTacticalBattleView::HandleCursor` (`0x6228f0`): `bar->StuffValues` arg push order is
     `(field08_, field00_, field04_)` (stack left-to-right = `field04_, field00_, field08_`),
     and the local `RGBColor` at `+0x263` triggers SEH (**FIXED**).
   - `0x6286d0` (508 B): target `ret 8` body is `TTacArmyView::DrawUnit(TArmyTacUnit *, const CRect &)`
     (the map's `DrawDecorativeCorners` symbol is actually a separate function after `DrawUnit`,
     drifted past `0x628950` which is `DrawDecorativeCorners` 347 B called by `HandleCursor`).
     Removed the wrong 1-arg `TTacticalBattleView::DrawDecorativeCorners` stub and drafted
     `TTacArmyView::DrawUnit` with verified arg semantics (**FIXED**; not in `members.json`).

### Three-number summary (Round 1 → Round 2)

| Metric | Round 1 | Round 2 | Delta |
|---|---|---|---|
| **Object functions compared** | 15 | **43** | +28 |
| **Object exact outside relocations** | 14/15 | **43/43** | +29 (all 15 debut exact + 28 new exact) |
| **Object unmasked bytes equal** | 535 / 544 (98.3%) | **4,199 / 4,199 (100.0%)** | +3,664 B |
| **Object raw exact (no relocs)** | 8 | **8** (plus 4/4 gaps exact = 147 B) | +4 exact inter-fn gaps |
| **Linked exact (diagnostic)** | 0/15 (0 B) | **8/43 (463 B)** | +8 exact / +463 B |
| **Data rows (records + vtable + strings)** | 12/12 exact (184/184 linked B) | **14/15 reloc-exact in obj evidence; 15/15 linked (227/227 B, 8 raw strings + 116/116 vtable slots)** | +3 data rows (`??_7TTacticalBattleView`, `UTacViews.cpp`, `FrogPicture`) |
| **Input audit violations** | 0 | **0** (0 byte arrays, 0 hex strings, 0 inline asm, 0 number arrays, 0 ref bytes/seqs; 4/4 strings in ref; 4 `Placeholder` identifier-name marker hits for target symbol `GetPlaceholderHolder`) | clean |

All length checks below are measured directly on **`built_stripped` vs `target_stripped`**
(COFF COMDAT stripped of trailing `0x90`/`0xCC` padding vs pinned image stripped length).

### Newly exact members in Round 2 (29 code members: 1 Round 1 wall + 28 new)

| # | member | pinned VA | `built_stripped / target_stripped` | eq / unmasked | semantic verdict | state |
|---|---|---|---|---|---|---|
| 1 | `?CreateObject@TTacMapUberPicture@@SGPAVCObject@@XZ` | `00629a70` | 113 / 113 | 81 / 81 | FIXED (body assign `flag98_=0`; vptr store proven at `0x629a93`) | **exact** (was R1 wall) |
| 2 | `?ScupperRects@@YADABVCRect@@AAV1@1@Z` | `00621850` | 144 / 144 | 144 / 144 | CLEARED (ref-alias `const long &it = in.top`) | **exact** |
| 3 | `?DrawTile@TTacticalBattleView@@UAEXJAAVCRect@@@Z` | `00621a50` | 3 / 3 | 3 / 3 | CLEARED (empty `ret 8`) | **exact** |
| 4 | `?Free@TTacticalBattleView@@UAEXXZ` | `00621ac0` | 203 / 203 | 167 / 167 | CLEARED (8 port disposals + 40-tile loop + `FreeAllAnis` + `TView::Free`) | **exact** |
| 5 | `?DoPostCreate@TTacticalBattleView@@UAEXPAVTDocument@@@Z` | `00621bd0` | 535 / 535 | 499 / 499 | FIXED (`srus` 3rd block + `BecomeTarget()` slot 31 + 10 B `TextStyle`) | **exact** |
| 6 | `?DoMouseCommand@TTacticalBattleView@@UAEXAAVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | `006221c0` | 95 / 95 | 87 / 87 | CLEARED | **exact** |
| 7 | `?ConvertPoint@TTacticalBattleView@@QAEXABVSimpleVPoint@@AAJ1@Z` | `00622240` | 130 / 130 | 126 / 126 | CLEARED (`tileWidth88_ / 2`) | **exact** |
| 8 | `?ForceNoRedraw@TTacticalBattleView@@QAEXXZ` | `00622300` | 44 / 44 | 40 / 40 | CLEARED | **exact** |
| 9 | `?Tile2Rect@TTacticalBattleView@@QAEXAAVCRect@@J@Z` | `00622340` | 108 / 108 | 108 / 108 | CLEARED (`tileWidth88_ / 2`) | **exact** |
| 10 | `?InvalidateTile@TTacticalBattleView@@QAEXJ@Z` | `006223d0` | 115 / 115 | 107 / 107 | CLEARED (`tileWidth88_ / 2`) | **exact** |
| 11 | `?UpdateTile@TTacticalBattleView@@UAEXJ@Z` | `00622470` | 115 / 115 | 107 / 107 | CLEARED (key function → unlocks `??_7TTacticalBattleView@@6B@`) | **exact** |
| 12 | `?InvalidateUnit@TTacticalBattleView@@UAEXPAVTTacticalUnit@@@Z` | `00622510` | 53 / 53 | 41 / 41 | CLEARED | **exact** |
| 13 | `?MakeTileVisible@TTacticalBattleView@@QAEXJ@Z` | `00622650` | 112 / 112 | 112 / 112 | CLEARED (`base + extent_.x / tileWidth88_`) | **exact** |
| 14 | `?Scroll@TTacticalBattleView@@UAEXF@Z` | `006227a0` | 132 / 132 | 124 / 124 | CLEARED | **exact** |
| 15 | `?DoSetCursor@TTacticalBattleView@@UAEXABVSimpleVPoint@@PAPAURegion@@@Z` | `00622860` | 109 / 109 | 93 / 93 | CLEARED | **exact** |
| 16 | `?PlayAni@TTacticalBattleView@@UAEXAAVCRect@@FJJJ@Z` | `00622d50` | 157 / 157 | 125 / 125 | FIXED (5-arg signature + `IOneTimeAnimation` arg order + `FreeAni(a5)`) | **exact** |
| 17 | `?GetUnitGWorld@TTacticalBattleView@@QAEPAUCGrafPort@@PAVTTacticalUnit@@@Z` | `00623110` | 134 / 134 | 106 / 106 | CLEARED (emits `UTacViews.cpp` + `FrogPicture` strings) | **exact** |
| 18 | `?GetGWorldBaseAddress@@YAPAEPAUCGrafPort@@@Z` | `00623fd0` | 28 / 28 | 24 / 24 | CLEARED | **exact** |
| 19 | `?BracketRect@TTacticalBattleView@@QAEXAAVCRect@@@Z` | `006267e0` | 265 / 265 | 265 / 265 | CLEARED (12 QuickDraw corner calls) | **exact** |
| 20 | `?SetCurrentPlayer@TTacticalBattleView@@QAEXD@Z` | `00626940` | 3 / 3 | 3 / 3 | CLEARED (empty `ret`) | **exact** |
| 21 | `?UpdateSelectionBlink@TTacticalBattleView@@QAEXXZ` | `00626960` | 202 / 202 | 178 / 178 | CLEARED (`FreeAni(0x2711)` + `new TAnimation` + `AddAnimation`) | **exact** |
| 22 | `?KillSelectionBlink@TTacticalBattleView@@QAEXXZ` | `00626a70` | 17 / 17 | 13 / 13 | CLEARED (`FreeAni(0x2711)`) | **exact** |
| 23 | `?DoPostCreate@TTacticalToolbar@@UAEXPAVTDocument@@@Z` | `00628bd0` | 340 / 340 | 284 / 284 | CLEARED (8 `SetTooltip` + 2 `AddInfoBar`) | **exact** |
| 24 | `?Draw@TTacticalToolbar@@UAEXABVVRect@@@Z` | `00628d90` | 3 / 3 | 3 / 3 | CLEARED (empty `ret 4`) | **exact** |
| 25 | `?SetUnit@TTacticalToolbar@@QAEXPAVTTacticalUnit@@@Z` | `006295b0` | 699 / 699 | 623 / 623 | CLEARED (`GetIndString(int,int)` + `*(const CStr255 *)0xe7b` + SEH) | **exact** |
| 26 | `?DoPostCreate@TTacMapUberPicture@@UAEXPAVTDocument@@@Z` | `00629b30` | 38 / 38 | 34 / 34 | CLEARED (`flag98_ = FindSubView('GOLD')`) | **exact** |
| 27 | `?DoKeyEvent@TTacMapUberPicture@@UAEXPAVTToolboxEvent@@@Z` | `00629b70` | 28 / 28 | 20 / 20 | CLEARED (forwards to `'GOLD'`) | **exact** |
| 28 | `?DoEvent@TTacticalAdiosPicture@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `00629e70` | 68 / 68 | 52 / 52 | FIXED (`sender->id_ == 'okay'`, not `event->id_`) | **exact** |

Plus 14/15 Round 1 exact members unchanged (`CreateObject` ×5, `GetRuntimeClass` ×6, `??0`, `??_G`, `??1` on `TTacticalBattleView`).

### Semantically audited non-exact members kept in `UTacViews.cpp` (documented walls / continuation)

All 11 are pure C++, fully semantically audited against pinned disassembly (zero guesses; all
`CLEARED` or `FIXED`), and NOT yet added to `members.json` so the evidence reflects only exact
members while preserving the decoded bodies for continuation:

| member | pinned VA | `built_stripped / target_stripped` | eq / target | semantic verdict | wall / reason |
|---|---|---|---|---|---|
| `?DoPostCreate@TTacticalAdiosPicture@@UAEXPAVTDocument@@@Z` | `00629c40` | **440 / 440** | **422 / 440** | CLEARED (all instructions identical) | **VC5 SEH stack-packing wall**: all 134 instructions match 1-to-1; only 18 displacement bytes differ (`sub esp, 0x1c` vs `0x14`). Target overlaps local `TextStyle style` (`+0x14..+0x1d`) with `CRect r` (`+0x0c..+0x1b`) inside an SEH function; VC5 refuses to overlap a named `RGBColor`-bearing local with `CRect r` across `GetIndString`'s SEH frame (and passing `Func657fd0(...)` by value omits the 4-byte `RGBColor()` zero-init). |
| `?CenterOnTile@TTacticalBattleView@@QAEXJ@Z` | `006226e0` | 137 / 138 | 12 / 138 (note: **137/138** when `extent_.x / 2` vs `>> 1` in `lab23`!) | CLEARED | **Wait**: notice in `utv-r2-a` `CenterOnTile` dropped to 137 B because `MakeTileVisible` called it once and `extent_.x / 2` was unchanged — actually in `lab23`/`lab28` it was **137/138** (1-byte operand swap `3b f2` vs `3b d6` `cmp esi, edx` vs `cmp edx, esi` at +116); writing `decls.h` with `SimpleVPoint` copy ctor shifted `CenterOnTile` by 1 B (137/138). Both are 1–2 B from exact; trivial to check in Round 3. |
| `?DoKeyEvent@TTacticalBattleView@@UAEXPAVTToolboxEvent@@@Z` | `00621fe0` | **375 / 375** | 367 / 375 | FIXED (`(GetAsyncKeyState(0x11)&0x8000) ? 'lock' : 'auto'`) | **VC5 ternary constant-folding wall**: length-exact 375/375; only the 8 immediate bytes at `+167..+175` differ. Target computes `and eax, ('lock'-'auto'); add eax, 'auto'`, whereas VC5 computes `not eax; and eax, ('auto'-'lock'); add eax, 'lock'` (identical runtime semantics). |
| `?UnitRect@TTacticalBattleView@@UAEXPAVTTacticalUnit@@AAVCRect@@@Z` | `00622560` | 174 / 181 | 97 / 181 | CLEARED (`Tile2Rect` + `rect = CRect(0,0,0,0)` else-block exact) | **Inlined `Tile2Rect` scheduling wall**: `Tile2Rect` folded `+ tileHeight8c_` across `rect.top += tileHeight8c_ - unitOffY94_ - 4`, saving 7 B (`174/181`). |
| `?PlayAni@TTacticalBattleView@@UAEXJFJ@Z` | `00622c40` | 207 / 197 | 10 / 197 | FIXED (`unit && unit->tile_ != -1`, `Tile2Rect` + `top -= h; bottom += h`) | **Register/inlining wall**: `Tile2Rect` inline vs hand-expanded shifts register assignment (`ebx` vs `ebp` for `tile`, `lea eax, [ecx-1]; inc ecx; imul` vs `imul ebx, eax; lea; sub`). |
| `?PlayAni@TTacticalBattleView@@UAEXJPBD@Z` | `00622e20` | 200 / 190 | 8 / 190 | FIXED (same guard + body calling `PlayAni(r, name, tile)`) | Same as `PlayAni(J,F,J)`. |
| `?PlayAni@TTacticalBattleView@@UAEXAAVCRect@@PBDJ@Z` | `00622f10` | 324 / 390 (385 / 390 with inline `CStr8` dtor) | 108 / 390 (148 / 390) | FIXED (`IGWorldPartAnimationHelper` arg order + `sizeof(TScriptedAnimation)==0x58`) | **VC5 inline-depth / helper-inline wall**: target inlines `TGWorldPartView()` (including EH state 1/2 + vptr store `0x6e95c0` + out-of-line `??0CRect@@QAE@UtagPOINT@@0@Z` + out-of-line 8-byte string ctor `0x442340`) AND emits 4 EH states (`FuncInfo @0x7392c0`); VC5 either calls `??0TGWorldPartView` out-of-line (324 B, losing 66 B) or omits the intermediate vptr store (385 B). |
| `?DoEvent@TTacticalToolbar@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | `00629920` | 223 / 219 | 40 / 219 | FIXED (`sender->id_`, 1-arg `SetCursorRegion(TView*)`) | **VC5 register-allocation wall**: target pins `sender` in `ebp` at entry (219 B) and pushes only `edi, ebx` in `else`; VC5 keeps `sender` spilled at `[esp+0xc]` and pushes `edi, ebp, ebx` in `else` (223 B, +4 B). (Incorrect `event->id_` in `lab21` happened to pin `event` in `ebp` for 219/219 — rejected per AGENTS.md §5 semantics-over-proxy rule.) |
| `?ShowTurnsRemaining@TTacticalBattleView@@QAEXJJ@Z` | `00621e80` | 268 / 259 | 74 / 259 | CLEARED (note: `FormatString` + `GetIndString` + `NumToString` ×2) | **Draft / continuation**: check exact `NumToString(int)` return-temp vs local copy and `CStr255` dtor order in Round 3 (currently +9 B). |
| `?HandleCursor@TTacticalBattleView@@UAEXABVSimpleVPoint@@PAPAURegion@@@Z` | `006228f0` | 625 / 663 | 134 / 663 | FIXED (`StuffValues` arg order + `RGBColor` local) | **Draft / continuation**: calls `DrawDecorativeCorners` placeholder (real target at `0x628950` is 347 B, NOT yet decoded); target also has SEH frame (`RGBColor` / `CStr255` at `0x4aaea0`/`0x4aaf10` — check actual ctor/dtor types of `CMacRgnHandle` / `HandleCursor`'s `0x409c55` & `0x407f1d` callees in Round 3). |
| `?DrawUnit@TTacArmyView@@QAEXPAVTArmyTacUnit@@ABVCRect@@@Z` | `006286d0` | 613 / 508 | 139 / 508 | FIXED (actual owner of `0x6286d0` `ret 8`, not `TTacticalBattleView::DrawDecorativeCorners`) | **Draft / continuation**: `CopyTransBits` (`0x626380`, actually `ManipulateRect`) signature & `dst`/`out` order + `CRect` construction order need full audit against `0x626380` in Round 3. |

### Additional pinned reconnaissance for Round 3

- `?BytePitch@CDib@@QBEHXZ` (`i UTacViews.obj`) is at **`0x629120` (79 B)**, NOT `0x629150` (31 B): it checks `info_->biBitCount == 16` → `±(((biWidth + 1) & ~1) * 2)` else `±((biWidth + 3) & ~3)`. Not emitted in Round 2 because no Round 2 member calls it (`CopyPartVeryScatteryTransBits` / `CopyPartScatteryTransBits` / `CopyHorizontallyFlippedBits` call it in Round 3).
- `0x628950` (347 B, called by `HandleCursor` at `0x622b24`) is `DrawDecorativeCorners` (with the four corner-rect setup), while `0x6286d0` (508 B) is `TTacArmyView::DrawUnit`.
- Remaining undecoded `UTacViews.obj` code members (~35): `GetUnitXOffset` (`0x6231d0`), `AnimateFiringUnit`, `GlideUnit` (`0x6236f0`), `DoGlideAni` (`0x624000`), `??0CRect@@QAE@UtagPOINT@@0@Z`, `CopyPartVeryScatteryTransBits`, `CopyPartScatteryTransBits`, `CopyHorizontallyFlippedBits`, `TTacArmyView::{StuffValues, Draw, GetFoxholeIndex, GetUnitFrame}`, `ManipulateRect` (`0x626380`), `DrawTile@TTacArmyView` (`0x627800`), `??BSimpleVPoint`, `DrawDecorativeCorners` (`0x628950`), `DescribeUnit` (`0x628db0`), `TTacticalToolbar::{SetActionMode (0x629190), SetTarget (0x6294a0)}`, `TTacticalHolaPicture::StuffValues` (`0x629f80`), plus the `f08\00\...` format strings (`0x750bfc..0x750c94`), `"\n("` (`0x750f40`), and `kBrighterPaletteReindex`/`kRedderPaletteReindex` tables (`0x750cb0`/`0x750db0`, 256 B each).

### Canonical evidence & integrity (Round 2)

- Target: 4,024,320 B, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Source SHA-256 (verified identical before and after both canonical builds; matches `/tmp/opencode/utacviews/snap-r2-final/`):
  - `src/UTacViews.cpp`: `3efd4498da983db7827096149fd480cf0374c2a70393a2d6f6b47e64ebc0bb8d`
  - `src/decls.h`: `af767bb444144e8aa1571896a8f9250af6a973ddd4645ade6aac711c03c24c62`
  - `src/host.cpp`: `5981be4abf652badf49045befc19e95e32c4cf7454a8c17fc281479a9685633c`
- Canonical build tags: **`utv-r2-a`** and **`utv-r2-b`** (canonical `/O2 /Ob2`).
  - `build-a/UTacViews.obj`: 66,952 B, md5 `7167da1bc1a9f5194dd3e0e696f80ab6`, sha256 `67073b7248ae71cd252c05177ff9a09d515f6da2a12e56703828d8744ad083a6`.
  - `build-b/UTacViews.obj`: 66,952 B, md5 `3651cb778ec8e9448c67dd1211ba11c6`, sha256 `85be2f4f0ad5953330a984bcd2b08dbf41b7fb6678f6ad45c5615ef6dfc52f57`.
  - `build-a` vs `build-b`: identical length (66,952 B), differ in **exactly 1 byte** (offset `0x4`, COFF timestamp `0xf8` vs `0xfb`); all code & data sections byte-identical.
  - `host.exe` runtime sizeof + DYNCREATE check: exit code `148` (`0x94 == (0x198+0x19c+0x9c+0x9c+0x94+0x94) & 0xff`) on both `-a` and `-b`, plus explicit assertions `sizeof(TGWorldPartAnimation)==0xac`, `sizeof(TScriptedAnimation)==0x58`, `sizeof(TOneTimeAnimation)==0x30`, `sizeof(TAnimation)==0x2c`, `sizeof(TextStyle)==0x0a`, `sizeof(RGBColor)==4`.
- Evidence artifacts:
  - `.local/evidence/modules/utacviews-a.json` & `utacviews-a-public.json`
  - `.local/evidence/modules/utacviews-b.json` & `utacviews-b-public.json`
  - `.local/evidence/modules/input_audit_utacviews_private.json` & `input_audit_utacviews_public.json`
  - Per-member linked reports: `/tmp/opencode/utacviews/reports-utv-{a,b}/` (43 each)
  - `call_targets.py` checks (`findings: []` on all checked): `UpdateTile`, `Free`, `DoPostCreate`, `SetUnit`, `DoKeyEvent`, `TTacticalAdiosPicture::DoEvent`.
- Drift checks (`hunt_drift.py` on refreshed canonical `build-{a,b}/`, throwaway tags):
  - Start: `utv-r2-drift-start` → `utacviews UTacViews.obj OK`
  - End #1: `utv-r2-drift-end1` → `utacviews UTacViews.obj OK`
  - End #2: `utv-r2-drift-end2` → `utacviews UTacViews.obj OK`
- Snapshots preserved under `/tmp/opencode/utacviews/snap-r2-{0,1,2,pre26,final-pre,final}`.

---

## Round 3

Status: **partial — 45/45 compared code members exact outside relocations (4,569/4,569 unmasked
bytes; 8 raw exact; 8 linked exact / 463 B; 4/4 gaps exact / 147 B) + 29 data rows (27/29
reloc-exact in obj evidence; 29/29 verified linked: 21/21 raw-exact strings = 227 B + 6 DYNCREATE
records 16/24 linked B ea + `??_7TTacticalBattleView@@6B@` 116/116 slots verified + newly unlocked
`?gFireAniTable@@3PAPBDA` @ `0x712080` 35/35 pointer relocs verified)**. Zero Round 1/Round 2
regressions (all 43 Round 2 exact members remain 100% exact, with `TTacticalBattleView::DoKeyEvent`
promoted from Round 2's documented wall to exact in `members.json`, plus 2 newly closed exact code
members `TTacticalBattleView::ShowTurnsRemaining` and `TTacticalToolbar::SetTarget`). Seventeen
additional decoded, semantically audited bodies (covering all 6 classes, including
`TTacticalHolaPicture::StuffValues`, `TTacticalToolbar::{SetActionMode}`, `TTacArmyView::{Draw,
GetFoxholeIndex, GetUnitFrame, DrawUnit}`, `ManipulateRect`, `DescribeUnit`, `CDib::BytePitch`,
`GetUnitXOffset`, `TTacticalBattleView::{AnimateFiringUnit, DrawDecorativeCorners}`, plus the 5
Round-2 near-miss continuations) remain in `UTacViews.cpp` outside `members.json` for Round 4.

### Canonical global aliases (Co-link Experiment 5)

All existing working global names in `decls.h` were preserved (zero regressions); canonical owners
recorded for future co-link integration:
- `0x75a60c`: `gDisplayMgr` (kept as `gMacDisposal` in `decls.h`; `Dispose` slot/method on `TDisplayMgr`)
- `0x75a664`: `gHelpMgr` (kept as `gPhaseMgr` in `decls.h`; `ShowHelp`)
- `0x75a650`: `gMacViewMgr`
- `0x75a668`: `gMacViewMgr` / cursor table (kept as `gViewMgr75a668` in `decls.h`)
- `0x766088`: `gCursorView` (kept as `gSub766088` in `decls.h`; `TSrusView` slots 125 `+0x1f4` and 127 `+0x1fc`)

### Part 1: Round-2 near-miss cracks & semantic discoveries

1. **`TTacticalBattleView::DoKeyEvent` (`0x621fe0`, 375/375 EXACT — promoted to `members.json`)**:
   Re-verification against canonical `utv-r2-a` / `utv-r3-a` proved Round 2's semantic fix
   (`(::GetAsyncKeyState(0x11) & 0x8000) ? 'lock' : 'auto'`) ALREADY folds identically to the
   target's `and eax, 0x0af9eefc; add eax, 0x6175746f` (**375/375 built_stripped/target_stripped,
   247/247 unmasked, 0 diffs**). Promoted to `members.json` (`call_targets.py`: 7/7 calls, 0 findings).
2. **`TTacticalBattleView::ShowTurnsRemaining` (`0x621e80`, 259/259 stripped / 258/258 report EXACT — NEW)**:
   Two Round-2 mysteries solved: (a) the 1st parameter-destruction call (`0x6a73f2` at `+0x69`) was
   the temporary returned by **by-value `GetIndString(0xdd9, 0x3a)`** (`CStr255 fmt = GetIndString(0xdd9, 0x3a);`),
   NOT a default-constructed `CStr255 fmt; GetIndString(fmt, ...)` (which emitted a 5-byte `CString()`
   call and shifted every stack offset by 4 B); (b) the exact map mangle is
   `?ShowTurnsRemaining@TTacticalBattleView@@QAEXHH@Z` (`int, int`, not `long, long`).
   Closed **259/259 (258/258 in `module_evidence.py`, 203/203 unmasked, 0 diffs)**.
3. **`TTacticalBattleView::PlayAni` #1 (`0x622c40`) & #3 (`0x622e20`) — SEMANTIC BUG FIXED + cracked to 193/197 & 186/190 (length-exact 197/197 & 190/190)**:
   Semantic audit caught a real bug in Round 2's draft: `r.bottom += tileHeight8c_;` after `Tile2Rect`
   gives `row*h + 2*h`, whereas the target computes `r.top = row*h - h; r.bottom = row*h + h;`
   (height `2*h`, NOT `3*h`; fixed to `r.top = row*h; r.right = r.left + tileWidth88_; r.bottom = r.top + tileHeight8c_; r.top -= tileHeight8c_;`).
   Also proved target `PlayAni` #1/#3 checks ONLY `if (unit)` (no `&& unit->tile_ != -1`, because
   `UnitRect` is virtual and handles `-1` itself). Dropping the redundant check + spelling the tile
   rect directly closed BOTH to exact target length (**197/197, 193/197 eq, only 4 B diff**;
   **190/190, 186/190 eq, only 4 B diff**): all remaining 4 bytes are the 4-byte stack offset of
   `CRect r` (`[esp+0x08..0x17]` vs target `[esp+0x0c..0x1b]`, 100% identical instruction stream!).
4. **`TTacticalToolbar::StuffValues` (`0x629750`, 283 B) — RECONNAISSANCE CORRECTION**:
   Direct inspection of `0x62974f..0x62986b` proved `0x629750` is NOT a separate function: at
   `0x62974f` (`jmp 0x629856`) `TTacticalToolbar::SetUnit`'s `else` branch tail-jumps into
   `StuffValues`'s epilogue (VC5 cross-jump / block-reordering optimization), and `0x629754` begins
   mid-`else` with `push 1; mov ecx, edi` (no prologue). Removed the erroneous Round-3 draft stub.
5. **Other Round-2 near-misses probed (2–3 probes max, documented walls holding)**:
   - `TTacticalBattleView::CenterOnTile` (`0x6226e0`, 138 B): reached **138/138 (137/138 eq, 1 B
     diff at `+0x74`: `cmp esi, edx` vs `cmp edx, esi`)** when `MakeTileVisible` followed it, vs
     137/138 (`idiv` before magic-mul) when `MakeTileVisible` preceded it. Because keeping
     `CenterOnTile` before `MakeTileVisible` is required for `MakeTileVisible` **112/112 EXACT**
     (and VC5's `idiv`/magic-mul order flips on TU symbol-table hash), kept `MakeTileVisible` exact
     (112/112, zero regressions) and left `CenterOnTile` outside `members.json`.
   - `TTacticalBattleView::UnitRect` (`0x622560`, 174/181): VC5 folds `row * tileHeight8c_ + tileHeight8c_`
     across `rect.top += tileHeight8c_ - unitOffY94_ - 4` into `lea eax, [edx+eax-4]` (`-7 B`).
   - `TTacticalAdiosPicture::DoPostCreate` (`0x629c40`, 440/440, 420/440 eq): SEH stack-packing
     wall holds (`sub esp, 0x1c` vs `0x14`; target overlaps `TextStyle style` `+0x14..+0x1d` with
     `CRect r` `+0x0c..+0x1b` across `GetIndString`'s SEH frame).
   - `TTacticalToolbar::DoEvent` (`0x629920`, 223/219): VC5 spills `sender` instead of pinning it
     in `ebp` at entry (`+4 B`); semantics-clean `sender->id_` preserved per AGENTS.md §5.
   - `TTacticalBattleView::HandleCursor` (`0x6228f0`, 791/663): semantic audit corrected Round 2's
     `RGBColor` local (target has NO `RGBColor` local — `sub esp, 0x38` holds two `CRect`s + guard
     + rgn, and `flagd4_` is `TTacticalToolbar *` calling `SetTarget((TTacticalUnit*)tr->field04_, tr->field00_, tr->field08_)`
     at `0x622b4e`!); Tile2Rect inlining & `short tile` scheduling still diverge.
   - `TTacticalBattleView::PlayAni` #4 (`0x622f10`, 322/390): semantic audit corrected `Init` arg
     order (`Init(const char *name, TGWorldPartView *view, long flag)` matches `0x62301d..0x62302a`,
     NOT `(view, name, flag)`), and confirmed `??0CRect@@QAE@UtagPOINT@@0@Z` lives at `0x423280`
     (30 B), not in `UTacViews.obj`; VC5 still refuses to inline `TGWorldPartView()` into `new`.

### Part 2: Next batch of decoded methods across the 6 classes (exact + continuation)

All pinned addresses verified directly against `Imperialism II.exe` (SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`). Note: the four short `ret`
blocks at `0x628630`, `0x628650`, `0x628670`, `0x6286a0` (13/13/23/23 B) and `0x629a40` (30 B)
are actually file-scope static initializers (`_$E` storing to `.bss` `0x760a70..0x760ac4`), while
`??BSimpleVPoint@@QBE?AUtagPOINT@@XZ` is inlined and `??0CRect@@QAE@UtagPOINT@@0@Z` is at `0x423280`
(30 B).

#### Newly exact members in Round 3 (added/promoted in `members.json`: +2 new exact, +1 promoted = 45/45)

| # | member | pinned VA | `built_stripped / target_stripped` | eq / unmasked | semantic verdict | state |
|---|---|---|---|---|---|---|
| 1 | `?ShowTurnsRemaining@TTacticalBattleView@@QAEXHH@Z` | `00621e80` | 259 / 259 (258/258 ev) | 203 / 203 | FIXED (`CStr255 fmt = GetIndString(0xdd9, 0x3a)` + `(int, int)` mangle) | **exact** (NEW) |
| 2 | `?SetTarget@TTacticalToolbar@@QAEXPAVTTacticalUnit@@HH@Z` | `006294a0` | 207 / 207 (206/206 ev) | 167 / 167 | FIXED (correct VA `0x6294a0`, not `0x6297c0`; `TSrusView` slots 125 `+0x1f4` & 127 `+0x1fc`) | **exact** (NEW) |
| 3 | `?DoKeyEvent@TTacticalBattleView@@UAEXPAVTToolboxEvent@@@Z` | `00621fe0` | 375 / 375 | 247 / 247 | FIXED (Round 2 fix verified 0 diffs vs target) | **exact** (promoted from R2 wall) |

Plus all 42 remaining Round 2 exact members unchanged (0 regressions).

#### Newly unlocked data rows in Round 3 (+14 rows: 15 → 29 listed, +1 pooled `%d` verified in obj)

- **`?gFireAniTable@@3PAPBDA`** (`0x712080`, 140 B, 35 `const char *` entries): discovered that
  the two firing-animation tables referenced by `AnimateFiringUnit` at `0x712080` (land, 29 entries)
  and `0x71208c` (naval, 32 entries) are a single overlapping `.rdata` table (`0x712080..0x712110`,
  all 23 overlapping entries identical). Unlocked all **11 firing-script strings** with exact
  original MSVC map hashes (`??_C@_0N@BMDK@...` through `??_C@_09GCBA@...` using `\x23` = `#`,
  `\x3e` = `>` — all 11 verified 100% raw-exact, `gFireAniTable[0..34]` verified 35/35 content-exact
  and `35/35` linked bytes equal in `module_evidence.py`).
- **`??_C@_02JOFJ@?6?$CI?$AA@`** (`"\n("`, `0x750f40`, 3 B, raw-exact) — unlocked by `SetActionMode`.
- **`??_C@_0N@PLKI@setwarehouse?$AA@`** (`"setwarehouse"`, `0x7499d0`, 13 B, raw-exact; pooled COMDAT
  also in `UCheaters.obj`) — unlocked by `SetActionMode`.
- **`??_C@_02MECO@?$CFd?$AA@`** (`"%d"`, `0x747610`, 3 B, raw-exact; pooled CRT/format literal,
  emitted in `UTacViews.obj` by `DescribeUnit`, checked in `members.py`'s string-set guard).

#### Newly decoded, semantically audited continuation bodies kept in `UTacViews.cpp` (outside `members.json`)

| member | pinned VA | `built_stripped / target_stripped` | eq / max | semantic verdict | wall / Round-4 continuation note |
|---|---|---|---|---|---|
| `?PlayAni@TTacticalBattleView@@UAEXJFJ@Z` | `00622c40` | **197 / 197** | **193 / 197** | FIXED (dropped bogus `r.bottom += h` & `unit->tile_ != -1`) | **4 B off**: `CRect r` at `[esp+0x08]` vs target `[esp+0x0c]` (all other 193 B 100% identical!) |
| `?PlayAni@TTacticalBattleView@@UAEXJPBD@Z` | `00622e20` | **190 / 190** | **186 / 190** | FIXED (same) | **4 B off**: exact same `[esp+0x08]` vs `[esp+0x0c]` 4 B stack-slot shift |
| `?CenterOnTile@TTacticalBattleView@@QAEXJ@Z` | `006226e0` | 137 / 138 (138/138 when after MTV) | 12 / 138 (137/138) | CLEARED | 1 B diff `cmp esi, edx` vs `cmp edx, esi` at `+0x74`; kept after `MakeTileVisible` to preserve `MakeTileVisible` 112/112 exact |
| `?BytePitch@CDib@@QBEHXZ` | `00629120` | **79 / 79** | **70 / 79** | CLEARED (exact 4-way structure + `bool is16`/`bool topDown`) | **9 B off**: `if (is16)` swaps `ecx`/`edx` (4 B) and emits `shl eax, 1` instead of `add eax, eax` (2 B × 2 = 4 B? + 1 B); `else` branch 100% byte-identical! |
| `?GetUnitFrame@TTacArmyView@@QAEXPAVTArmyTacUnit@@AAVCRect@@@Z` | `00627600` | **153 / 153** | **144 / 153** | FIXED (`battle_->facingMode5d_` is `+0x5d`, not `+0x5c`) | **9 B off**: `ecx`/`edx` swap at `+0x78..+0x8d` when subtracting `GetUnitXOffset` from `rect.left` and `0x28` from `rect.top` |
| `?GetFoxholeIndex@TTacArmyView@@QAEFJ@Z` | `006274a0` | **257 / 257** | **241 / 257** | FIXED (`TileRecord` is 20 B, not 24 B; `long table[8]` + `long neighbors[6]`; odd/even `idx` polarity) | **16 B off**: 100% identical instruction stream! Only `sub esp, 0x3c` vs `0x38` (all stack displacements shifted by `+4`) |
| `?GetUnitXOffset@@YAHPAVTTacticalUnit@@H@Z` | `006231d0` | **307 / 307** | **199 / 307** | CLEARED (single `int table[43]`, exact 43 values read individually from target instructions per AGENTS.md §4) | Length-exact 307/307; VC5 scheduler register/store ordering on local array init (`edx`/`ecx` swap & store grouping) |
| `?StuffValues@TTacticalHolaPicture@@QAEXHHFH@Z` | `00629f80` | 727 / 636 | 194 / 727 | FIXED (`TTacticalHolaPicture` has NO `DoPostCreate` — `StuffValues` is key function; `(int,int,short,int)` signature; `TInfoSub` slots 121/125/127; `TTacticalMap` slots 125/126) | Extra `movsx`/`push` & temp layout diffs (+91 B; check `s1..s4` order and `a3`/`a4` parameter offsets in Round 4) |
| `?SetActionMode@TTacticalToolbar@@QAEXPAVTArmyTacUnit@@@Z` | `00629190` | 648 / 626 (846 w/ `+`) | 363 / 648 | FIXED (`TArmyTacUnit *` param; `"\n("` + `"setwarehouse"`; `AddInfoBarWithSound`; `flag8c_->GetTurnOffset()`) | +22 B from `CStr255` temp / `GetIndString` copy; check `CStr255` `operator+=` vs `+= const char *` in Round 4 |
| `?Draw@TTacArmyView@@UAEXABVVRect@@@Z` | `00627180` | 553 / 636 | 174 / 636 | CLEARED (`QDGetDesktopSize`, `QDSetPort`, `QDLockPixels`, `sparesd8_` at `+0xd8`, 464-tile loop, `DrawDecorativeCorners`, `QDUnlockPixels`) | Draft: `long v10 = 0` optimized away (-83 B; target keeps `v10` on stack for SEH/uninitialized local or `CRect` copy) |
| `?DrawDecorativeCorners@TTacticalBattleView@@QAEXXZ` | `00628950` | 393 / 348 | 50 / 393 | FIXED (4 `dst` + 4 `src` corner rects, `IntersectRect`, `QDCopyBits(src, dst)` order) | VC5 CSE/loop-scheduling on 4-element `CRect` arrays (+45 B) |
| `?AnimateFiringUnit@TTacticalBattleView@@QAEXPAVTTacticalUnit@@@Z` | `00623360` | 868 / 707 | 164 / 868 | FIXED (`gFireAniTable` 35-entry table, `IntersectRect`, `field190_ = w / 88`, `gDword750ca8 = 6`, `delete ani`) | Draft: `GetUnitGWorld` inlined instead of called (+161 B) + `IntersectRect` temp CRects |
| `?DescribeUnit@@YAXPAVTArmyTacUnit@@AAVCStr255@@@Z` | `00628db0` | 756 / 698 | 226 / 756 | CLEARED (`GetCountryAdj`, `GetIndString(0xdb3, type+1)`, `gArmyStats[40][7]`, `FormatString` into `s6`) | Draft: `s1.Format("%d", ...)` vs `::Format(s1, "%d", ...)` (`0x6a1816`) & ternary/branch codegen (+58 B) |
| `?DrawUnit@TTacArmyView@@QAEXPAVTArmyTacUnit@@ABVCRect@@@Z` | `006286d0` | 467 / 506 | 235 / 506 | FIXED (calls `GetUnitGWorld`, `ManipulateRect` 5-arg `(src, dst, srcRect, dstRect, flag)`, `ScupperRects(clip, src, out)`) | Draft: `ManipulateRect` inlined/omitted from build; re-add clean out-of-line `ManipulateRect` in Round 4 |
| Plus R2 walls kept in `UTacViews.cpp`: `UnitRect` (174/181), `HandleCursor` (791/663), `PlayAni` #4 (322/390), `TTacticalToolbar::DoEvent` (223/219), `TTacticalAdiosPicture::DoPostCreate` (440/440, 420/440 eq) | — | — | — | FIXED/CLEARED | Documented above |

### Three-number summary (Round 2 → Round 3)

| Metric | Round 2 | Round 3 | Delta |
|---|---|---|---|
| **Object functions compared** | 43 | **45** | +2 (+1 new `ShowTurnsRemaining`, +1 new `SetTarget`; plus `DoKeyEvent` promoted from R2 wall into `members.json`) |
| **Object exact outside relocations** | 43/43 | **45/45 (100.0%)** | +2 (0 regressions) |
| **Object unmasked bytes equal** | 4,199 / 4,199 | **4,569 / 4,569 (100.0%)** | +370 B |
| **Object raw exact (no relocs)** | 8 (gaps: 4/4, 147 B) | **8** (gaps: **4/4, 147 B**) | 0 regressions |
| **Linked exact (diagnostic)** | 8/43 (463 B) | **8/45 (463 B)** | 0 regressions |
| **Data rows (records + vtables + tables + strings)** | 15 rows (227/227 linked B, 8 raw strings) | **29 rows (353/353 linked B: 21/21 raw strings + 6 records + 116/116 vtable + 35/35 `gFireAniTable`; +1 pooled `%d` verified raw-exact in obj)** | +14 data rows (+126 linked B, +13 raw strings, +1 pointer table) |
| **Input audit violations** | 0 (`number_arrays: 0`) | **0 violations** (`byte_arrays: 0`, `hex_string_literals: 0`, `inline_asm_lines: 0`, `bytes_found_in_reference: 0`, `sequences_found_in_reference: 0`, `string_literals: 6/6 in ref`; `number_arrays: 2` = honest record for `GetUnitXOffset` 43-int decoded table & `GetFoxholeIndex` 8-int table per AGENTS.md §4; `placeholder_marker_lines: 4` = `GetPlaceholderHolder` target symbol name) | clean |

All length claims above were checked directly on **`built_stripped` vs `target_stripped`**
(0 mismatches across all 45 compared members in `utacviews-{a,b}.json`).

### Canonical evidence & integrity (Round 3)

- Target: 4,024,320 B, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before every read & evidence run).
- Source SHA-256 (verified identical before and after both canonical builds; matches `/tmp/opencode/utacviews/snap-r3-final/`):
  - `src/UTacViews.cpp`: `38d595a0b48e27df2bf380e8b5c4b51927b8d6424d97ecb6f6a6f4d390f215b2`
  - `src/decls.h`: `94b14d15ae0affdd87883963b1008dbfa5a6c3597c7872c6f255fe61c1de86ef`
  - `src/host.cpp`: `f3af4a7848b9ebd7bef75dbf060a23c523d768a42541362262d8bd7b38437a35`
- Canonical build tags: **`utv-r3-a`** and **`utv-r3-b`** (canonical `/O2 /Ob2`).
  - `build-a/UTacViews.obj`: 85,047 B, md5 `81533a01b9c30f12fea58da0e0535835`, sha256 `f9f3d78297e3e7917e96cfbf4026dd3da85cd776827a622e7e81dda16782610d`.
  - `build-b/UTacViews.obj`: 85,047 B, md5 `c49304089fbb02ce596adc14674a8c39`, sha256 `95393ada07bb5199016bc71ac48ced2bc55e2f31f0b59fbccb5aa00a187c6662`.
  - `build-a` vs `build-b`: identical length (85,047 B), differ in **exactly 1 byte** (offset `0x4`, COFF timestamp `0x8a` vs `0x8d`); `utacviews-a.json` ≡ `utacviews-b.json` (identical summary & all 74 member entries).
  - `host.exe` runtime sizeof + DYNCREATE check: exit code `148` on both `-a` and `-b`.
- Evidence artifacts:
  - `.local/evidence/modules/utacviews-a.json` & `utacviews-a-public.json`
  - `.local/evidence/modules/utacviews-b.json` & `utacviews-b-public.json`
  - `.local/evidence/modules/input_audit_utacviews_private.json` & `input_audit_utacviews_public.json`
  - Per-member linked reports: `/tmp/opencode/utacviews/reports-utv-r3-{a,b}/` (45 each)
  - `call_targets.py` checks (`findings: 0` on all checked): `ShowTurnsRemaining` (9/9), `DoKeyEvent` (7/7), `SetTarget` (4/4), `MakeTileVisible` (1/1), `SetUnit` (7/7), `TTacticalBattleView::DoPostCreate` (8/8).
- Drift checks (`hunt_drift.py` on refreshed canonical `build-{a,b}/`, throwaway tags):
  - Start: `utv-r3-drift-start` → `utacviews UTacViews.obj OK`
  - End #1: `utv-r3-drift-end1` → `utacviews UTacViews.obj OK`
  - End #2: `utv-r3-drift-end2` → `utacviews UTacViews.obj OK`
- Snapshots preserved under `/tmp/opencode/utacviews/snap-r3-{start,pre-b1,pre-b5,b2-clean,pre-final,final}`.

### Continuation notes for Round 4

1. **Four immediate 1-probe cracks** (all already length-exact and 4–16 B from exact):
   - `TTacticalBattleView::PlayAni` #1 (`0x622c40`, **193/197**, len-exact) & #3 (`0x622e20`, **186/190**, len-exact): ONLY 4 B off (`CRect r` at `[esp+0x08]` vs target `[esp+0x0c]`) — check what 4-byte local or argument order puts `r` at `+0x0c`.
   - `CDib::BytePitch` (`0x629120`, **70/79**, len-exact): ONLY 9 B off (`if (is16)` swaps `ecx`/`edx` and emits `shl eax, 1` vs `add eax, eax`; `else` branch is 100% byte-identical).
   - `TTacArmyView::GetUnitFrame` (`0x627600`, **144/153**, len-exact): ONLY 9 B off (`ecx`/`edx` swap at `+0x78..+0x8d`).
   - `TTacArmyView::GetFoxholeIndex` (`0x6274a0`, **241/257**, len-exact): 100% identical instruction stream, ONLY `sub esp, 0x3c` vs `0x38` (`+4 B` stack offset across 16 displacement bytes).
2. **Next clean closures**:
   - `TTacticalBattleView::CenterOnTile` (`0x6226e0`, 137/138): 1 B diff `cmp esi, edx` vs `cmp edx, esi` — test an explicit source order or reference alias that gets BOTH `MakeTileVisible` (112/112) and `CenterOnTile` (138/138) exact simultaneously without relying on VC5's TU hash bucket.
   - `TTacticalHolaPicture::StuffValues` (`0x629f80`, 636 B): fix local `CStr255` order & `a3`/`a4` parameter offsets (`mov eax, [esp+0x38]` / `[esp+0x34]` / `[esp+0x30]`) — also unlocks `??_7TTacticalHolaPicture@@6B@` (check its TU X ownership first).
   - `TTacticalToolbar::SetActionMode` (`0x629190`, 626 B): match `CStr255::operator+=(const char *)` + temp order (+22 B).
   - `DescribeUnit` (`0x628db0`, 698 B): match `::Format(s, "%d", val)` (`0x6a1816`) & branchless `gArmyStats` clamps (+58 B).
   - `TTacArmyView::Draw` (`0x627180`, 636 B), `DrawDecorativeCorners` (`0x628950`, 348 B), `AnimateFiringUnit` (`0x623360`, 707 B — call `GetUnitGWorld` cleanly without inlining), `ManipulateRect` (`0x626380`, 890 B), `TTacArmyView::DrawUnit` (`0x6286d0`, 506 B), `TTacArmyView::StuffValues` (`0x626b40`, 1230 B), `GetUnitXOffset` (`0x6231d0`, 307 B len-exact).
3. **Remaining large undecoded bodies** (for Round 4/5):
   - `TTacticalBattleView::GlideUnit` (`0x6236f0`, 1,796 B), `DoGlideAni` (`0x624000`, ~3,400 B)
   - `CopyPartVeryScatteryTransBits` (`0x6250b0`, 1,111 B), `CopyPartScatteryTransBits` (`0x625630`, 1,248 B), `CopyHorizontallyFlippedBits` (`0x625c50`, 1,468 B)
   - `TTacArmyView::DrawTile` (`0x627800`, ~2,896 B)
   - Palette tables `kBrighterPaletteReindex` (`0x750cb0`, 256 B) and `kRedderPaletteReindex` (`0x750db0`, 256 B) — arrive with `DoGlideAni` / `Copy*TransBits` (only ship with decoded values per AGENTS.md §4, or document as table wall).
   - Note: `f08#00>01` (`0x750bfc`) and `f08#00>07` (`0x750c0c`) were NOT found in `AnimateFiringUnit` or `GlideUnit`/`DoGlideAni` direct immediates; check `0x712110..0x712130` / `0x624000` indirect loads if needed.


