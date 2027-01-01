# UAnimator.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND (the fourth)

Unit: **`D:\Epsilon\Cross\UAnimator.cpp`** — the TAnimation-family TU. Status: **round-1 ship
list COMPLETE — 31/31 code members exact + 21/21 data rows exact, on the first byte-compare**
(two compile-error fixes — a missing DECLARE_DYNCREATE on the stand-in base and a const
mismatch in the host — both before any byte comparison; zero probe cycles spent on byte
diffs). ~39 code members remain (pinned continuation map in §7); the three previous
bootstraps shipped 6–12 members on debut.

## Why this unit

Ranking: the smallest un-claimed `D:\Epsilon\Cross\*` unit by earlier-build code publics
(77; UMacViewMgr 36 is smaller but had active scratch — `/tmp/opencode/umacviewmgr/`,
touched 21:43–22:07 — and a lane claimed UTacViews with a marker at 22:13, both before this
lane's start; `/tmp/opencode/uanimator/` did not exist and no module dir existed).
Decisive advantages recorded up front:

1. **Seven runtime records with a complete decode map** — census cluster 12
   (`0x6f6c88..0x6f6d30` + classTAnimator): TAnimation, TCivAnimation, TOneTimeAnimation,
   TFocusAnimation, TTransFocusAnimation, TScriptedAnimation, TAnimator. **Census
   correction**: the "7th record" slot @0x6f6cb8 is NOT a record — it is a 6-pointer
   script-string table (`{0x747db4, 0x747d9c, 0x747d80, 0x747d68, 0x747d50, 0x747d3c}` =
   the six `bcdd?0?0?0bbb0`-family literals); the true seventh record (TAnimator) sits at
   0x6f6d30, immediately after TScriptedAnimation's, and reads cleanly. The census cluster
   therefore spans 0x6f6c88..0x6f6d48 with one false-positive slot.
2. **Every base class is target-proven**: all six animation classes chain to
   `classTObject @0x747828` (colink3's calibrated root, schema 1) directly or via
   TAnimation; TAnimator chains to `classTEventHandler @0x6f4458` (TEventHandler :
   TObject, sizeof 0x20) — and mcappcommand's measured TEventHandler model (28 own
   virtuals, slots 10..37, DoIdle at 19) reproduces this TU's vtable slot geometry exactly.
3. **The vtables pin 62 member addresses directly** (slot targets through the ILT), making
   this the best-anchored decode map of the four bootstraps.

## Anchors (all in the pinned image; sha256 verified before every read)

1. Records (const `@@B`, schema 0xFFFF — the **DYNCREATE flavor** for all seven; no
   `operator>>` public exists in the TU and the built object emits no `_$E`/`_init_`
   machinery, verified): classTAnimation @0x6f6c88 {size 44, base classTObject},
   classTCivAnimation @0x6f6ca0 {52, base TAnimation}, classTOneTimeAnimation @0x6f6cd0
   {48, base TAnimation}, classTFocusAnimation @0x6f6ce8 {48, base TAnimation},
   classTTransFocusAnimation @0x6f6d00 {56, base TFocusAnimation},
   classTScriptedAnimation @0x6f6d18 {88, base TAnimation}, classTAnimator @0x6f6d30
   {48, base classTEventHandler}. All `next` = 0.
2. Vtables: ??_7TAnimation @0x6f6d90 (14 slots), ??_7TCivAnimation @0x6f6de8 (14),
   ??_7TOneTimeAnimation @0x6f6e30 (14), ??_7TFocusAnimation @0x6f6e78 (16),
   ??_7TTransFocusAnimation @0x6f6ec8 (17), ??_7TScriptedAnimation @0x6f6f20 (15),
   ??_7TAnimator @0x6f6f68 (39). Slots 0..9 of every vtable = the colink3 layout
   (GetRuntimeClass, ??_E scaler, TObject::Serialize 0x499770, CObject::AssertValid
   0x4144b0, CObject::Dump 0x4144d0, WriteTo 0x499860, ReadFrom 0x499880, Free 0x484ce0,
   Clone 0x484d00, ShallowClone 0x423a10).
3. **The key-function mechanism produces the vtables from the macros alone**: each class's
   DECLARE_DYNCREATE declares GetRuntimeClass first and IMPLEMENT_DYNCREATE defines it
   out-of-line in this TU — so this TU is each class's key TU and emits all seven ??_7
   COMDATs, exactly as the target's UAnimator TU does. (TViewMgr in uvmgmore had its key
   function defined in the host, hence no vtable there — same rule, both directions.)
4. CreateObject anchors (from the records' `create` ILTs): 0x4b7ca0, 0x4b8090, 0x4b8340,
   0x4b8570, 0x4b88c0, 0x4b8e80, 0x4b9960. Scaler ??_1 ILT targets confirmed per class.
5. ??0TAnimator's base call ILT 0x4026a8 → **0x49e640 = ??0TEventHandler** (cross-TU;
   TEventHandler's own TU region 0x49e5e0..0x49ed30 supplies CreateObject@TEventHandler,
   the 28 framework slots and its Clone override 0x49ed30 = ??_7TAnimator slot 8).
   The scalers' ??_1 call ILTs resolve per class to the seven ??1 COMDATs (all verified).
6. The earlier-build map→pinned delta drifts ±0x210 across the TU (CreateObject@TAnimation
   +0x405F00 but CreateObject@TScriptedAnimation +0x405DB0) — the two builds differ in
   member sizes; all members here are pinned by records/vtables/csv boundaries, NOT by a
   constant delta.

## Member table (round 1: 31 code + 21 data — all exact)

Code (target entry / size / verdict):
- TAnimation: CreateObject 0x4b7ca0/24, GetRuntimeClass 0x4b7d40/6, ??_G 0x4b7cf0/30,
  ??1 0x4b7d20/7, **GetView 0x4b7cd0/3** (`mov eax,[ecx+4]; ret` — view_ at +0x04, the
  only non-macro member this round).
- TCivAnimation: CreateObject 0x4b8090/24, GetRuntimeClass 0x4b8110/6, ??_G 0x4b80c0/30,
  ??1 0x4b80f0/7.
- TOneTimeAnimation: CreateObject 0x4b8340/24, GetRuntimeClass 0x4b83c0/6, ??_G
  0x4b8370/30, ??1 0x4b83a0/7.
- TFocusAnimation: CreateObject 0x4b8570/28, GetRuntimeClass 0x4b85f0/6, ??_G 0x4b85a0/30,
  ??1 0x4b85d0/7.
- TTransFocusAnimation: CreateObject 0x4b88c0/36, GetRuntimeClass 0x4b8950/6, ??_G
  0x4b8900/30, ??1 0x4b8930/7.
- TScriptedAnimation: CreateObject 0x4b8e80/44, GetRuntimeClass 0x4b8ec0/6, ??_G
  0x4b8f10/30, ??1 0x4b8f40/7, **??0 0x4b8ee0/29**.
- TAnimator: CreateObject 0x4b9960/110, GetRuntimeClass 0x4b99f0/6, ??_G 0x4b9a40/30,
  ??1 0x4b9a70/7, **??0 0x4b9a10/29**.

Data: 7 records (24 B each), 7 vtables (56/56/56/64/68/60/156), 7 class-name strings
(content hashes GCGF/NNO/JKPH/EIGP/EPME/PMIB/FLE — byte-identical mangles to the
earlier-build map, content-derived, so the string contents are pinned too).

Evidence: object 448/448 bytes equal, 31/31 exact outside relocations, 0 missing; data
193/193 unmasked bytes equal (7 raw exact + 14 exact outside relocations), 0 missing.
The canonical build-a/build-b objects differ in exactly 1 byte = the COFF timestamp.

## Semantic audits (paper-first; verdicts recorded before the first build)

**CreateObject, DYNCREATE trivial-ctor flavor (TAnimation/TCiv/OneTime)** — CLEARED
(macro): the ctor makes no calls and stores nothing, so VC5 needs no SEH frame: bare
`operator new(sizeof)` → null-check → vptr store → return / `xor eax,eax; ret`. The
`??2@YAPAXI@Z` callee 0x6a73a5 is the corpus-standard operator new.

**CreateObject@TFocusAnimation** — CLEARED: vptr FIRST, then `mov BYTE [eax+0x2c],1` — a
ctor BODY store (`TFocusAnimation() { b2c_ = 1; }`, inline-in-class: no ??0 COMDAT in the
map, and the built object emits none — the uvmgmore no-COMDAT-for-inline-in-class-ctor
rule reproduces).

**CreateObject@TTransFocusAnimation** — CLEARED: byte +0x2c=1 (immediate) BEFORE the
derived vptr, then two zero dwords +0x30/+0x34 after it. Spelling:
`TTransFocusAnimation() { a30_ = 0; a34_ = 0; }` — the inlined base TFocusAnimation ctor
contributes its body store (b2c_=1) BEFORE the derived vptr (its own vptr store is
eliminated as a dead store in the chain), then the derived body zeros follow. Zero
discipline: three stores ⇒ VC5 materializes `xor ecx,ecx` early and null-checks with
`cmp eax,ecx` (TFocus, with one store, uses `test eax,eax` — same split in TScripted).

**CreateObject@TScriptedAnimation** — CLEARED: six zero stores (+0x2c,+0x30,+0x34, byte
+0x4c, +0x50, +0x54) ALL before the vptr ⇒ an all-member-init-list ctor. Declared in
class, defined out-of-line (the map has ??0TScriptedAnimation) — the COMDAT @0x4b8ee0
(29 B: `mov eax,ecx; xor ecx,ecx; stores; vptr; ret`) and the inlined copy in CreateObject
(44 B, different zero-register discipline) both reproduce from ONE spelling:
`TScriptedAnimation::TScriptedAnimation() : a2c_(0), a30_(0), a34_(0), b4c_(0), a50_(0),
a54_(0) {}`. +0x38..+0x4b (20 bytes) is UNINITIALIZED — Init() owns it (continuation);
no ctor store, no call.

**CreateObject@TAnimator** — CLEARED: full SEH frame BECAUSE the ctor calls
??0TEventHandler cross-TU (may-throw opaque call); the six animation classes have call-free
ctors and need no frame — the SEH-frame trigger is "inlined ctor makes calls", matching the
cdib/uvmgmore SEH observations in the other direction. Inlined shape: new(0x30) → p home →
`xor edi,edi` → cmp/je → state=0 → `call ??0TEventHandler` → vptr → body stores
(`mov [esi+0x2c],edi; mov [esi+0x20],edi; mov [esi+0x24],edi`) → fs:0 restore → return.
Spelling: `TAnimator::TAnimator() { a2c_ = 0; a20_ = 0; a24_ = 0; }` (out-of-line
definition; implicit empty base call). The COMDAT ??0TAnimator @0x4b9a10 (29 B) reproduces
the same sequence with `push esi/mov esi,ecx ... xor eax,eax` discipline. **The body
STATEMENT order is 2c, 20, 24** — both copies store in that order; field declaration order
(20, 24, 28, 2c) is independent and was verified not to disturb the store order.

**??1 × 7** — CLEARED (macro): every one is the 7-byte collapsed implicit dtor
`mov [ecx],??_7CObject(0x7187a4); ret` (colink4 proof 9) — NO user-declared dtor in any of
the seven classes (a user-declared empty dtor would add the entry class-vptr store,
uvmgmore probe 1). The members destroyed by continuation members (none this round) stay
consistent: the animation classes have POD spares only.

**??_G scalers × 7** — CLEARED (macro): 30 B each, `call ??1 (ILT); test BYTE [esp+8],1;
je; push; call operator delete 0x6a73e1; mov eax,esi; pop esi; ret 4`. VC5 emits the COMDAT
named ??_G (the ??_E name appears only as the earlier-map's public alias at the same
address; the evidence tool's alias rule covers rows listing ??_E).

**GetRuntimeClass × 7** — CLEARED (macro): `mov eax,<record>; ret`, 6 B, all seven verified
against their records byte-for-byte.

**GetView@TAnimation** — CLEARED: 3 B, returns the TView* at +0x04; view_ declared first.
The 3-byte function is exact RAW (no relocations). Defined out-of-line in UAnimator.cpp so
the COMDAT exists even though the vtable row references it as the 13th slot.

**vtable geometry** — CLEARED: all seven extents slot-exact against the target (the COMDAT
section sizes are 14/14/14/16/17/15/39 slots). This independently confirms the whole
declaration structure: TEventHandler owns exactly slots 10..37 (28 own virtuals —
mcappcommand's block verbatim), TAnimator overrides WriteTo(5)/ReadFrom(6)/Free(7)/
DoIdle(19)/and adds Install(38); TFocusAnimation adds IdleDraw(14)/ClipAndPaste(15);
TTransFocusAnimation overrides Free(7) and adds UpdateBackground(16);
TScriptedAnimation adds OnChange(14); TAnimation owns Tick(10)/DrawNextFrame(11)/
LoadFrameIntoBuffer(12)/GetView(13).

## Field layouts (owner knowledge; sizes from the records, offsets from the members)

- TAnimation 0x2C: view_ +0x04 (GetView), +0x08..+0x2b nine uninitialized spares (types
  unknown until IAnimation decodes — declared void* spares, flagged for refinement).
- TCivAnimation 0x34 / TOneTimeAnimation 0x30: one/two uninitialized dword spares.
- TFocusAnimation 0x30: BYTE +0x2c (ctor sets 1).
- TTransFocusAnimation 0x38: that byte + long +0x30, long +0x34 (ctor zeroes).
- TScriptedAnimation 0x58: longs +0x2c/+0x30/+0x34, char buf +0x38..+0x4b (UNinitialized),
  byte +0x4c, longs +0x50/+0x54.
- TAnimator 0x30: TEventHandler(0x20) + longs +0x20/+0x24/+0x28(uninit)/+0x2c.

## New VC5 mechanisms learned (corpus record)

1. **The DYNCREATE CreateObject SEH trigger is "the inlined ctor makes calls"** — six
   call-free ctors produce the bare new+null-check+vptr shape (no SEH, no EH state); one
   opaque base-ctor call produces the full fs:0 frame. This is the first corpus case of
   BOTH shapes in one TU's macro machinery.
2. **Inlined base-ctor store order inside a derived ctor**: base BODY stores precede the
   DERIVED vptr (the base's own vptr store is dead-store-eliminated), then the derived
   vptr, then derived body stores — the TTransFocus spelling demonstrates it; combined
   with cdib's init-list rule (init-list stores precede the vptr of the SAME ctor).
3. **Zero-store count decides the null-check form**: ≥3 zero stores ⇒ `xor ecx,ecx` early
   + `cmp eax,ecx`; a single store ⇒ `test eax,eax`. (Observed across four of this TU's
   CreateObjects; a useful scheduling prior for continuation TUs.)
4. **IMPLEMENT_DYNCREATE's GetRuntimeClass is each class's key function** — placing the
   macro first in the class block makes the TU emit the vtable; this is the mechanism
   behind uvmgmore's TViewMgr non-emission observation, now confirmed positively.

## Evidence (build-a and build-b identical; objects differ in exactly 1 byte = timestamp)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before
  every read and every evidence run).
- Functions: 31; compared 31, missing 0, raw_exact 1 (GetView), **exact_outside_relocations
  31**, bytes_compared 448, bytes_equal 448, relocation_bytes 204.
- Data: 21 rows (7 records, 7 vtables, 7 strings); 193/193 unmasked bytes equal, 7 raw
  exact (strings), 14 exact outside relocation masks, 0 missing.
- Artifacts: `.local/evidence/modules/{uanm-a.json,uanm-a-public.json,uanm-b.json,
  uanm-b-public.json,reports-uanm-a/,reports-uanm-b/,input_audit_uanm_private.json,
  input_audit_uanm_public.json}` (input audit: 0 byte arrays, 0 hex literals, 0 inline
  asm, 0 number arrays, 0 bytes found in the reference — pure C++).
- Probe history: uanimator-r1-probe1 = the only probe; it produced the exact bytes after
  two compile-level fixes (DECLARE_DYNCREATE(TEventHandler) needed for RUNTIME_CLASS of
  the base record; host IsEnabled const-mismatch). Canonical builds: /mnt/c/Temp/openimp2/
  build/uanimator-{a,b}. Scratch: /tmp/opencode/uanimator/. The canonical -a/-b dirs were
  never touched by anything that wipes. Snapshot of the exact state:
  /tmp/opencode/uanimator/snapshots/uanimator-r1-exact (md5-verified).

## Continuation notes (next lane)

1. **The remaining ~39 code members**, pinned (v = vtable-pinned, certain; c = csv-order,
   probable; d = delta/order uncertain — re-pin by xref before decoding):

   | member | pinned | how | notes |
   |---|---|---|---|
   | IAnimation@TAnimation | 0x4b7d60 | c | void(TView*, CRect&, short, short, long, long) |
   | Tick@TAnimation | 0x4b7de0 | v | 58 B |
   | DrawNextFrame@TAnimation | 0x4b7e30 | v | takes SimpleVPoint& |
   | LoadFrameIntoBuffer@TAnimation | 0x4b7f10 | v | 295 B; likely GetPicture/__FILE__ refs |
   | ICivAnimation | 0x4b8130 | c | void(TView*, CRect&, long, long) |
   | Tick@TCiv | 0x4b8250 | v | 60 B |
   | ParseScriptCommand@TCiv | 0x4b82a0 | c | protected bool(); reads the 6 script strings? |
   | IOneTimeAnimation | 0x4b83e0 | c | |
   | Tick@OneTime | 0x4b8460 | v | |
   | IFocusAnimation | ~0x4b8610 | d | between GetRuntimeClass 0x4b85f0 and Tick 0x4b8690 |
   | Tick@Focus | 0x4b8690 | v | 51 B |
   | IdleDraw@Focus | 0x4b86e0 | v | |
   | DrawNextFrame@Focus | 0x4b87a0 | v | 19 B |
   | ClipAndPaste@Focus | 0x4b87d0 | v | 180 B |
   | ITransFocusAnimation | 0x4b8970 | c | 199 B |
   | Free@TransFocus | 0x4b8a80 | v | 62 B (overrides TObject::Free, slot 7) |
   | UpdateBackground@TransFocus | 0x4b8ad0 | v | 242 B |
   | IdleDraw@TransFocus | 0x4b8c10 | v | |
   | DrawNextFrame@TransFocus | 0x4b8cb0 | v | 357 B |
   | Init@TScripted | 0x4b8f60 | c | void(unsigned long, TGWorldPartView*, const char*) |
   | UpdateFrameVar@TScripted | ~0x4b8ff0 | d | protected const non-virtual (mangle IBE) |
   | Tick@Scripted | 0x4b9090 | v | |
   | OnChange@Scripted | 0x4b90b0 | v | 112 B |
   | GetVar@Scripted | 0x4b9140 | c | char GetVar(char) |
   | SetVar@Scripted | 0x4b9270 | c | bool SetVar(char, long) |
   | Execute@Scripted | 0x4b94d0 | c | 823 B — the script interpreter; likely the __FILE__ ref |
   | IAnimator@TAnimator | 0x4b9a90 | c | 174 B |
   | Install@TAnimator | 0x4b9b70 | v | 31 B (slot 38) |
   | AddAnimation | 0x4b9ba0 | c | order differs from the earlier map here (before DoIdle) |
   | DoIdle@TAnimator | 0x4b9c40 | v | 184 B (overrides slot 19) |
   | FindAni | 0x4b9d30 | c | 16 B; TAnimation* FindAni(long) |
   | Free@TAnimator | 0x4b9df0 | v | 56 B |
   | ReadFrom@TAnimator | 0x4b9e40 | v | ~64 B; TStream API needed |
   | WriteTo@TAnimator | 0x4b9e80 | v | 35 B; TStream API needed |
   | UpdateAniLocs | 0x4b9ec0 | c | 232 B; void(SimpleVPoint, CRect) by value |
   | FreeAllAnis | 0x4b9ff0 | c | 13 B |
   | FreeAni | 0x4ba010 | c | 159 B |
   | GetSize@HandledBase | 0x4ba1b0 | c | int GetSize() — HandledBase = the TEventHandler TU's other class? |
   | GetPicture (file static) | 0x4ba3e0 | c | 376 B; Picture** (short) — FrogPicture refs |

2. **Data rows that arrive with referencing members**: __FILE__ literal @0x747de8
   ("D:\Epsilon\Cross\UAnimator.cpp", 31 B — likely via Execute or Init), FrogPicture
   @0x747e10 (via GetPicture/LoadFrameIntoBuffer), the six script strings
   0x747d3c..0x747db4 + their 6-pointer table @0x6f6cb8 (via ParseScriptCommand),
   kAniBufferSize (static const SimpleVPoint — pinned address unknown; find via xref from
   IAnimation/UpdateAniLocs). **Negative result**: the earlier-map literal
   `D:\Epsilon\QuickDraw.h` does NOT exist in the pinned image (whole-image scan) — do not
   expect to emit it.
3. **??_7Picture@@6B@ (earlier-map public of UAnimator.obj) is UNPLACED in the pinned
   image**: the .rdata gap between ??_7TAnimation (ends 0x6f6dc8) and ??_7TCivAnimation
   (0x6f6de8) is 32 zero bytes, not a vtable. Either the earlier build emitted it here and
   the pinned build moved it, or the census/map attribution is stale. Identify its pinned
   home (if any) before decoding the member that owns Picture's key function.
4. **The script-string semantics**: six ~15-byte literals of `?`-and-alnum patterns —
   probably encoded frame descriptions consumed by ParseScriptCommand/Execute. Decode their
   grammar with Execute (823 B) before writing ParseScriptCommand.
5. **TEventHandler model note (colink4 per-TU completion)**: this TU's completion = ctor
   declaration + Clone override added to mcappcommand's block. The ctor (0x49e640) and
   Clone (0x49ed30) are cross-TU externs here — never define them in this module.
6. **TStream dependency**: WriteTo/ReadFrom@TAnimator need the TStream API (Read/Write
   signatures) from the mcappstream/memfile domain — check wassetmgr's or mcappstream's
   reconstructed model before spelling them.
7. Co-link: this module defines the TAnimation family; the TEventHandler/TObject blocks in
   decls.h are the per-TU completions (mcappcommand + colink3). No records/vtables of
   OTHER classes are emitted here — the TEventHandler record is referenced extern (its TU
   owns it; the base pointer is a relocation in our record rows).
