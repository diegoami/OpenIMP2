# UMacViewMgr.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND (resumed)

Unit: **`D:\Epsilon\Cross\UMacViewMgr.cpp`** — the census's named un-reconstructed TU
whose runtime record is `?classTMacViewMgr@TMacViewMgr@@2UCRuntimeClass@@B` @**0x7034a0**
(pinned image; census cluster 41, single record). This round RESUMED the interrupted
bootstrap lane: it had copied the proven framework headers (`src/tobject.h`, `src/pre.h`)
into the module before dying on a rate limit; everything else below was completed by the
resuming lane. Status: **partial — 16 of 18 compared code members exact outside
relocations on the first canonical byte-compare; 2 members decoded-and-structured with
scheduling walls (ctor 125/268, GetTradeCluster 72/81); 17 functions + the two file
statics remain for round 2.** Zero copied reference bytes anywhere (input audit clean;
the one in-reference string is the module's own census path literal, MACV_FILE — by
design, the cdib precedent).

## Why this unit / what the census supplied

- The runtime record decodes to `{name "TMacViewMgr", size 2980 (0xba4), schema 0xFFFF,
  create →ILT 0x4022e8 → 0x547f80, base classTObject @0x747828}` — schema 0xFFFF + const
  record = **IMPLEMENT_DYNCREATE(TMacViewMgr, TObject)** (the DYNCREATE flavor: no `_$E`
  thunk, no `_init_`, no `operator>>` — the uvmgmore finding, re-verified here).
- The earlier-build linker map (`.local/evidence/map_symbols_private.jsonl`, UMacViewMgr.obj
  publics, 36 code entries + 4 data rows) gives the unit's member list and definition
  order; the TU is bounded by ULanguageMgr.obj before and UMap.obj after.
- The vtable `??_7TMacViewMgr@@6B@` @**0x7034e8** (29 slots) chained the rest (map below).
- 4 data rows pinned: record @0x7034a0, vtable @0x7034e8 (116 B), class-name string
  `??_C@_0M@HJEA@TMacViewMgr?$AA@` @0x74be9c, and the unit's census path literal
  `??_C@_0CB@NGGJ@D?3?2Epsilon?2Cross?2UMacViewMgr?4cpp@` @0x74beac ("D:\Epsilon\Cross\
  UMacViewMgr.cpp", 33 B) — the literal the icon factories pass as their first argument.

## The vtable slot map (all pinned from the image; declaration order = slot order)

| slot | target | member | slot | target | member |
|---|---|---|---|---|---|
| 0 | 0x548000 | GetRuntimeClass (macro) | 15 | 0x548a70 | CreateCombatReportGWorld ✅ |
| 1 | 0x548200 | ??_E/??_G scaler (macro) | 16 | 0x54a240 | GetTradeCluster 🧱 |
| 2 | 0x499770 | Serialize (inherited, TObject) | 17 | 0x548d30 | CreateMapArtStorage (2947 B, r2) |
| 3/4 | 0x4144b0/0x4144d0 | AssertValid/Dump (nafxcw) | 18 | 0x54a350 | UpdateTerrainMap (r2) |
| 5 | 0x548680 | WriteTo ✅ | 19 | 0x549c70 | GenerateMiniMap (r2) |
| 6 | 0x548640 | ReadFrom ✅ | 20 | 0x54a060 | GenerateRegions (r2; called by ReadFrom) |
| 7 | 0x548430 | Free ✅ | 21 | 0x54a150 | RegenerateCountryRegions (r2) |
| 8 | 0x484d00 | Clone (inherited; TObject::Clone = tail-jump to slot 9) | 22 | 0x54a4a0 | CopyCommodityIcon (r2) |
| 9 | 0x423a10 | ShallowClone (inherited) | 23 | 0x54a760 | CopyMapIcon (r2) |
| 10 | 0x5486a0 | CreateCommodityIconsGWorld (401 B, r2) | 24 | 0x54a960 | CopyDevelopmentIcon (r2) |
| 11 | 0x5488b0 | CreateMapIconsGWorld ✅ | 25 | 0x54a3e0 | FastDrawPicture (r2) |
| 12 | 0x548920 | CreateDevelopmentIconsGWorld ✅ | 26 | 0x54a310 | PtInCountry ✅ |
| 13 | 0x548990 | CreateMiniFlagsGWorld ✅ | 27 | 0x54a2d0 | SetCountryRgn ✅ |
| 14 | 0x548a00 | CreateSpyFlagsGWorld ✅ | 28 | 0x5481e0 | GetCountryRegion ✅ |

✅ = defined in this round's TU and byte-exact; 🧱 = defined, structured, scheduling wall.
The pinned `??_7TObject@@6B@` = **0x6f31c0** (slot 0 = `mov eax,0x747828; ret`;
slot 5/6 WriteTo/ReadFrom = `ret 4` empties; slot 7 Free = `if (this) delete this`;
slot 8 Clone = `jmp [eax+0x24]` → ShallowClone; slot 9 ShallowClone = real body calling
GetRuntimeClass — owner knowledge for the TObject TU, reported not applied).

## Member table (round 1: 18 code rows + 4 data)

| member | target entry | target size | verdict | state |
|---|---|---|---|---|
| `?CreateObject@TMacViewMgr@@SGPAVCObject@@XZ` | 0x00547f80 | 90 | CLEARED (macro; SEH new 0xba4 + inlined-ctor call) | **exact** 62/62 |
| `?GetRuntimeClass@...UBEPAUCRuntimeClass@@XZ` | 0x00548000 | 6 | CLEARED (macro) | **exact** 2/2 (raw exact) |
| `??0TMacViewMgr@@QAE@XZ` | 0x00548020 | 352 (built 350) | CLEARED structure (see audit) | **wall** 125/268 |
| `?GetCountryRegion@...UAEPAPAURegion@@F@Z` | 0x005481e0 | 12 | CLEARED (`return countryRegions_[idx];`) | **exact** 12/12 |
| `??_GTMacViewMgr@@UAEPAXI@Z` (also ??_E) | 0x00548200 | 30 | CLEARED (macro scaler) | **exact** 22/22 |
| `??1TMacViewMgr@@UAE@XZ` | 0x00548230 | 184 | CLEARED (implicit dtor; see audit) | **exact** 124/124 |
| `?IMacViewMgr@...QAEXXZ` | 0x00548320 | 193 | CLEARED (see audit) | **exact** 153/153 |
| `?Free@TMacViewMgr@@UAEXXZ` | 0x00548430 | 401 | CLEARED (see audit) | **exact** 261/261 |
| `?ReadFrom@...UAEXPAVTStream@@@Z` | 0x00548640 | 43 | CLEARED (see audit) | **exact** 31/31 |
| `?WriteTo@...UAEXPAVTStream@@@Z` | 0x00548680 | 13 | CLEARED (`TObject::WriteTo(stream);` call+ret) | **exact** 9/9 |
| `?CreateMapIconsGWorld@...UAEXXZ` | 0x005488b0 | 65 | CLEARED (factory idiom; rsrc 0x389, value 0x2ee → +0x2d4) | **exact** 49/49 |
| `?CreateDevelopmentIconsGWorld@...UAEXXZ` | 0x00548920 | 65 | CLEARED (0x395, 0x2ef → +0x2d8) | **exact** 49/49 |
| `?CreateMiniFlagsGWorld@...UAEXXZ` | 0x00548990 | 65 | CLEARED (0x3a2, 0x21fb → +0x2dc) | **exact** 49/49 |
| `?CreateSpyFlagsGWorld@...UAEXXZ` | 0x00548a00 | 65 | CLEARED (0x3ae, 0xbc7 → +0x2e0) | **exact** 49/49 |
| `?CreateCombatReportGWorld@...UAEXXZ` | 0x00548a70 | 65 | CLEARED (0x3ba, 0x55c → +0x2e4) | **exact** 49/49 |
| `?GetTradeCluster@...UAEXPAVTTradeCluster@@FF@Z` | 0x0054a240 | 97 (built 92) | CLEARED structure (see audit) | **wall** 72/81 |
| `?SetCountryRgn@...UAEXPAPAURegion@@F@Z` | 0x0054a2d0 | 45 | CLEARED (see audit) | **exact** 37/37 |
| `?PtInCountry@...UAEDABVCPoint@@F@Z` | 0x0054a310 | 35 | CLEARED (see audit) | **exact** 31/31 |
| d1 record `?classTMacViewMgr@...@@B` | 0x007034a0 | 24 | CLEARED (size 2980, schema 0xFFFF; pointers are relocations) | data, linked 12/12 unmasked equal |
| d2 `??_7TMacViewMgr@@6B@` | 0x007034e8 | 116 | CLEARED (29 slots, all relocations) | data, linked 59/59 bytes equal |
| d3 `??_C@_0M@HJEA@TMacViewMgr?$AA@` | 0x0074be9c | 12 | CLEARED (macro stringized name) | data, linked exact 12/12 |
| d4 `??_C@_0CB@NGGJ@...UMacViewMgr?4cpp@` | 0x0074beac | 33 | CLEARED (the MACV_FILE constant the factories pass) | data, linked exact 33/33 |

Round totals (both canonical sides identical): object 1338 unmasked bytes compared,
**1186 equal**, 16/18 exact outside relocations, 0 missing; data 4/4 rows, 57/57 unmasked
equal; linked diagnostic 18 compared / 1 exact (host.exe layout is not the target image).

## Semantic audits (paper-first, then byte-verified)

**The ctor / the field layout (record size 2980).** The ctor's entry stores the BASE
vptr `??_7TObject` before any body code and stores `??_7TMacViewMgr` only AFTER the five
pool-ctor calls — see the banked mechanism below. Layout (all offsets target-verified):
+0x004 `Region **countryRegions_[22]` (ctor sweep 1 = 0x16 dwords), +0x05c
`Region **pool5c_[152]` (sweep 2 = 0x98 dwords), +0x2bc one dword NEVER initialized by
the target ctor, +0x2c0..+0x2f0 fourteen individually-stored handle fields (+0x2e8 is
the LAZY one — not ctor-initialized, created by IMacViewMgr's inline factory, disposed
by Free), +0x2f4 `long handles2f4_[24]` (sweep 3 = 0x18 dwords), +0x354/+0x358 two more
disposed handles, +0x35c..+0xb9c five contiguous element pools (24×44 + 4×(6×44) bytes,
stride 0x2c — the pools END exactly where the next begins), +0xb9c/+0xba0 two final
scalars. `sizeof(TMacViewMgr)` = 0xba4 = the record's size ✓.
The three sweeps are memsets (VC5 inline `rep stosd` ✓); the fourteen scalar zero-stores
are emitted in the TARGET's scheduler order — reproduced by transcribing the target's
store order as the source statement order (2c0, 2d0, 2d4, 2d8, 2cc, 2c4, 2c8, 2dc, 2e0,
2e4, 354, 358, 2ec, 2f0). Ctor verdict: **CLEARED** (every push sequence, the five
direct pool-ctor calls with identical arg marshalling, all three rep-stos sweeps, and
the whole 14-store block are byte-identical); the **wall** is the SETUP/TEARDOWN
scheduling: target opens sweep 1 with `lea edi` then `mov ecx,0x16` then `xor eax,eax`,
mine opens with the count load; target zeroes +0xb9c with the sweep's EAX and +0xba0
with a FRESH `xor ecx,ecx` then overwrites ecx with sweep 3's count (a deliberate
two-use schedule), mine uses ebx for both and hoists the count; and the return block
loads eax/ecx in the opposite order. All content identical, ~143 unmasked bytes of
pure instruction reordering. Not re-attempted further this round.

**??1 (implicit dtor).** No user destructor — the class's five pool members produce the
target's five `Sub681d00` calls in REVERSE construction order (+0xa94, +0x98c, +0x884,
+0x77c, +0x35c — the counts 6/6/6/6/0x18 and the shared free callback 0x4c9ba0 as
arg 4) through their INLINED member dtors, EH states descending 4→0, and the ONLY vptr
store is the collapsed `??_7CObject` (0x7187a4) after them — the uvmgmore
empty-dtor mechanism holds verbatim. **EXACT first try.**

**The pool members (stand-in classes TMacPool24/TMacPool6).** The helper bodies are at
0x681c60 (ctor: element-wise make loop over (this, stride=0x2c, count, make-fn,
free-fn), __stdcall `ret 0x14`) and 0x681d00 (dtor: reverse free loop, `ret 0x10`);
the element callbacks are 0x4f3770 (make: builds a 44-byte object, vtable 0x6f88e4)
and 0x4c9ca0 (free: stores vtable 0x6f88e8 then releases +0x20 via 0x681fe0). The
helpers take `this` as a STACK argument (arg 1) — never a thiscall — so the stand-ins
are declared with the pools' ctors/dtors INLINED in the class, producing exactly the
five direct calls with `lea reg,[esi+off]; push` marshalling. Verdict: structure
**CLEARED** (the five calls, constants, EH-state bytes, and push registers match);
helper/callback BODIES are honest host stand-ins (owner TU unplaced) — recorded as such
in the input audit.

**The icon factories (five, all EXACT first try).** One idiom, three constants each:
`long value = <0x2ee|0x2ef|0x21fb|0xbc7|0x55c>;` → the `push ecx` frame anchor;
`void *holder = Sub4996b0(MACV_FILE, <0x389|0x395|0x3a2|0x3ae|0x3ba>, "ForPicture");`
(the callee is the FIVE-BYTE getter `mov eax,&gStore759b3c; ret` — it ignores its
args and returns the picture-store singleton; 3 args, caller cleans 12, cdecl);
`*(long *)holder = Sub657800(&value, 1);` (the offscreen maker, SEH-heavy, 0x657800);
then `f2xx_ = *(long *)holder;` (VC5 CSEs the re-read so both stores come from EAX).
The callee semantics are still-a-guess (recorded); the call shapes, constants and
store order are exact. The five target field offsets: +0x2d4/+0x2d8/+0x2dc/+0x2e0/+0x2e4.

**IMacViewMgr (public init).** `gObj75a608->Slot012(3)` (vtable slot 12 of the corpus
global 0x75a608 — uvmgmore's "vtable slot +0x28 takes a resource id" owner), then the
five factory calls as VIRTUAL dispatches (`call [edx+0x28]`..`+0x38` — slots 10..14;
VC5 does not devirtualize, so plain `this->Method()` spelling reproduces them), then
the factory idiom inline with (0x3c7, 0x590 → +0x2e8), then `Sub548b50()` (the private
TU-internal helper at 0x548b50, 273 B — round 2), then a 24-iteration loop creating
GWorlds for resource values 0x320+i (0x430 constant, "ForPicture") storing into
`handles2f4_[i]`. The single-frame-anchor schedule required REUSING the three locals
across the loop (value/holder re-assigned, not redeclared) — with two separate loop
locals VC5 reserved two slots (`sub esp,8`) and every esp-relative offset shifted.
**EXACT** after that fix.

**Free (slot 7).** Two free loops (`if (countryRegions_[i]) Sub4a92d0(...);
countryRegions_[i] = 0;` ×22; same over `pool5c_[j]` ×152 — the callee 0x4a92d0 is a
cdecl per-pointer free), then FIFTEEN ordered `gObj75a60c->Dispose(&f)` calls
(0x532e70: `if (*handle) release` — the order 2d4, 2d8, 2d0, 2c0, 2c4, 2c8, 2cc, 2dc,
2e0, 2e8, 2ec, 2f0, 2e4, 354, 358 is the source statement order and is byte-load-bearing),
then the 24-iteration Dispose loop over handles2f4_, then `gPtr75a650 = 0` (the
singleton pointer at 0x75a650) and `if (this) delete this;` — the virtual scaler call
with 1 (`call [eax+4]`), the base TObject::Free tail inlined. The global reload before
EVERY Dispose call (0x75a60c, 39 reloads) falls out of VC5's conservative aliasing
across the opaque extern calls. **EXACT first try.**

**ReadFrom / WriteTo (slots 6/5).** WriteTo = `TObject::WriteTo(stream);` (call + ret 4;
the base body is the `ret 4` empty at 0x499860). ReadFrom = `TObject::ReadFrom(stream);`
(0x499880 empty) `GenerateRegions();` (VIRTUAL slot 20 — `call [edx+0x50]`)
`gPtr7606f4[0x7e05] = 1;` (the flag byte in the object behind global 0x7606f4)
`Sub548b50();`. **EXACT.**

**GetCountryRegion / SetCountryRgn / PtInCountry.** GetCountryRegion =
`return countryRegions_[idx];` (movsx idx; `mov eax,[ecx+eax*4+4]`; ret 4 — the field
is `Region **countryRegions_[22]`, an ARRAY of Region*, and the mangle's PAPAURegion
return is the element type itself). SetCountryRgn = pointer-to-element spelling:
`Region ***slot = &countryRegions_[idx]; if (*slot == 0) *slot = (Region **)Sub4a94e0();
Sub4ab730(src, *slot);` — the target RELOADS the element from [esi] for the tail call
(`mov ecx,[esi]`), which only the pointer spelling reproduces. PtInCountry = inverted
guard: `if (slot != 0) return Sub4a9310(pt, slot); return 0;` — the target's `je` to
the null-return at the END is the if-body-out-of-line shape of the != spelling; the ==
spelling produces the mirrored jne layout (measured: 14/31 → 31/31). Callee semantics
(0x4a94e0 SEH-alloc, 0x4ab730, 0x4a9310) = still-a-guess, call shapes exact. All three
**EXACT**.

**GetTradeCluster (slot 16).** `long state = tc->GetState();` — the +0x90 field read
goes through an INLINE GETTER (`long GetState() { return f90_; }` on the stand-in):
VC5's inlined body `mov esi,[ecx+0x90]` + `test esi,esi` + `setl al` reproduces the
target's load-then-test flag discipline (a direct field compare emits `cmp mem,0` —
measured wrong). Then `bool negative = state < 0;` and two branches that EACH fetch
their own object: `gArr7606a0[idx]->Virt122(a2, -1)` (branch A) /
`gArr7606a0[idx]->Virt122(a2, tc->Min9094())` (branch B; Min9094 = thiscall 0x651140,
`min(+0x90, +0x94)`). Virt122 (vtable slot 122 = +0x1e8) takes a SHORT first formal —
the target pushes a2 as a raw 32-bit slot with no movsx widening (a long formal
produces movsx — measured). Entry block byte-exact; **wall** 72/81: in branch A the
target reads a2 into EAX BEFORE pushing −1 and keeps the movsx'd index in ECX (feeding
`mov ecx,[ecx*4+base]` in place), mine pushes −1 first and reuses EAX for the index;
branch B has the same 2–3-byte load-order class. Built 92 vs target 97 (−5).

## New mechanisms (banked for the corpus)

1. **The opaque-call barrier decides base-vptr survival in derived ctors.** The
   canonical inline-empty TObject ctor's vptr store is normally dead (uanimator:
   eliminated). Here it SURVIVES at entry because the five pool-ctor CALLS sit between
   it and the derived vptr store — VC5 cannot prove the base part unobserved across
   opaque calls, and it DELAYS the derived `??_7TMacViewMgr` store past them (no
   virtual dispatch happens there). One mechanism explains both shapes; the canonical
   toobject.h needs no change.
2. **Member-init phase vs ctor-body phase split.** The pools' ctor calls precede ALL
   body stores (member-initializer phase); the three memset sweeps and the fourteen
   scalar zero-stores are BODY code. Declaring the pools as members (not explicit
   helper calls in the body) is what puts the five calls first.
3. **The inline-getter flag discipline**: `x < 0` on a field reads `cmp mem,0`; the
   target's `mov reg,[this+off]; test reg,reg; setl al` requires the field read spelled
   through an inline getter body. (Complement of cdib's bool-local setcc discipline.)
4. **One-frame-anchor reuse**: locals reassigned across a loop (not redeclared inside
   it) collapse VC5's frame to the single `push ecx` anchor; redeclaration reserves a
   second slot (`sub esp,8`) and shifts every esp-relative offset.
5. **Struct-vs-class mangles**: a forward-declared `class Region;` mangles VRegion —
   the target's URegion requires `struct Region;` (two symbols silently missing until
   fixed; the evidence tool's "missing" rows are the tell).
6. **Static-free stdcall helpers with this-as-arg1**: the pool helpers are NOT
   thiscalls; modeling them as free `__stdcall` functions called with the member
   address as arg 1 (via inlined member ctor/dtor bodies on stand-in classes) is what
   makes the implicit-dtor destruction order work.

## Evidence (build-a and build-b identical; a/b objects differ in exactly 1 byte = COFF timestamp)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before
  every read and evidence run).
- Object: 18 compared, 0 missing, raw_exact 1, **exact_outside_relocations 16**; bytes
  1338 compared / 1186 equal / 488 relocation. Data: 4 rows, 57/57 unmasked equal.
- Artifacts: `.local/evidence/modules/{umcv-a.json,umcv-a-public.json,umcv-b.json,
  umcv-b-public.json,reports-umcv-a/,reports-umcv-b/,input_audit_umcv_{private,public}.json,
  input_audit_umcv_{private,public}-public.json}`.
- Input audit: 0 byte arrays, 0 hex literals, 0 number arrays, 0 inline asm, 0 bytes
  found in reference; 1 string literal in the reference = the module's own census path
  (MACV_FILE), by design; host.cpp stand-in bodies recorded as scaffolding.
- Probe history: umv-r1-a0..a4 (mangle fix, SetCountryRgn/PtInCountry/IMacViewMgr/
  GetTradeCluster spellings), canonical umv-a/umv-b under /mnt/c/Temp/openimp2/build/.
  The canonical -a/-b dirs were never touched by wiping scripts (drift tags
  umv-drift-end1/end2).
- Source md5 at the canonical builds: UMacViewMgr.cpp ef8e3219b5107f9d2ff1facfab2f5409,
  decls.h e4c3260771030b700422acc061098862, host.cpp 2de70dcd01b354730c4b27a7bb68c9c0
  (identical before and after both builds; snapshots in /tmp/opencode/umacviewmgr/
  snapshots/).
- compile.sh stages to the PRIVATE dir D:\Epsilon\Cross\umacviewmgr\ (the shared
  D:\Epsilon\Cross is raced by the other live lanes' compile.sh, which copy same-named
  headers); the unit's census literal is carried by `#define MACV_FILE
  "D:\\Epsilon\\Cross\\UMacViewMgr.cpp"` (uvmg's spell-your-own-file pattern).

## Continuation notes (next lane)

1. **Round-2 member list** (17 functions + 2 statics, pinned; "csv" = functions.csv
   agrees): AddTileToTinyRgn `@@YAXFJ@Z` (~0x546f00 area, earlier 1200 B incl pad),
   ConnectDots `@@YAXFJF@Z` (earlier 2080 incl pad), CreateCommodityIconsGWorld
   0x5486a0 (401 B per csv — NOT the 65-byte idiom; decode before assuming), the
   private helper Sub548b50 @0x548b50 (273 B; called by ReadFrom and IMacViewMgr; its
   first callee 0x5f5b00 reads word 0x7606e4 / sets word 0x74fd1c), CreateIngotsGWorlds
   /CreateIndexedGWorlds/CreateNavyNuggetsGWorld sit in 0x548b50..0x548d30 — RE-PIN by
   xref before trusting order (the csv misses several functions here), CreateMapArtStorage
   0x548d30 (2947 B — the big one), ResetFlags ~0x549910 (unpinned, xref it),
   GenerateMiniMap 0x549c70 (800 B per csv), GenerateRegions 0x54a060 (179 B),
   RegenerateCountryRegions 0x54a150, UpdateTerrainMap 0x54a350, FastDrawPicture
   0x54a3e0, CopyCommodityIcon 0x54a4a0, CopyMapIcon 0x54a760, CopyDevelopmentIcon
   0x54a960, CopyEntrepreneurIcon (public QAEX, after 0x54a960 — csv suggests 0x54aa90
   189 B but the earlier map says 0x270 incl pad — verify by boundary walk).
2. **The ctor wall (125/268)**: residual is sweep-setup instruction ORDER (lea/count/xor
   sequencing), the +0xb9c/+0xba0 zero-register choice (eax + fresh-ecx vs ebx — the
   target's xor-ecx-then-overwrite-with-count two-use schedule), and the return-block
   eax/ecx load order. Content identical. Ideas: probe memset spelling variants that
   change hoisting (explicit constant sizes), probe the position of the
   `fB9c_/fBa0_` statements relative to the third memset; budget only after round 2's
   big members.
3. **GetTradeCluster wall (72/81)**: branch-A/B argument-load order (target reads a2
   before the −1 push and keeps the movsx'd index in ECX). One probe idea: force the
   a2 read early (`long a2v = a2;` per branch) — untested; the built length is −5.
4. **Unidentified data**: the dword at +0x2bc is never initialized by the ctor (no
   store in the target); check whether any round-2 member reads it before naming.
   The globals gObj75a608/0x75a60c/gPtr75a650/gArr7606a0/gPtr7606f4 and the picture
   store behind Sub4996b0 (0x759b3c) are address-named stand-ins; their owner TUs owe
   the real names.
5. **Co-link**: this module DEFINES TMacViewMgr; no other module may declare it (C3
   conflict class). The decls.h here is deliberately minimal (TObject via the canonical
   tobject.h + TTradeCluster/TCountryObj/TMacDisposal/TObj75a608 stand-ins with only
   the exercised members); splice real owner classes when their TUs land.
6. The census's "32 map publics" figure for this unit (quoted from the third lane's
   SESSION entry) is not what the map shows: UMacViewMgr.obj has **40 publics
   (36 code entries — 35 distinct functions since ??_E/??_G share one address — plus
   4 data rows)**. Round 1 defines 18 rows (17 distinct bodies); 17 functions + the
   two statics remain.

## Round 2 (2027-01-02)

Scope: the continuation map's 17 functions + 2 file statics, decoded on paper from
the pinned image first. **12 members decoded and built; 4 landed EXACT; 8 are
structured walls (scheduling/register-allocation level); 5 members + the 2 statics
remain for round 3** (CreateCommodityIconsGWorld 401 B, GenerateMiniMap 800 B,
CreateMapArtStorage 2947 B, AddTileToTinyRgn 959 B @0x5472b0, ConnectDots 2064 B
@0x547760 — the latter two now correctly PINNED by the earlier-map stride match,
see the pin corrections below; both are called/declared and host-stubbed, so they
produce no missing rows). Canonical: umv2-a/umv2-b under /mnt/c/Temp/openimp2/build/
(`/O2 /Ob2`; a/b objects differ in exactly 1 byte = COFF timestamp @offset 4;
source md5 before AND after both builds identical). Object sha256
4f7d649b067c3833… (a), 0f3f37ec1a27c8c4… (b), 22232 B. Evidence regenerated:
umcv-{a,b}.json + -public + reports-umcv-{a,b}/ + input_audit_umcv_private(+public):
**30 code rows compared, exact_outside_relocations 20 (16 round-1 + 4 new),
0 missing, no regression; data 4 rows 57/57; a==b summaries identical.**

### Pin corrections (the continuation map's errors)

- **"Sub548b50" is CreateIngotsGWorlds.** The trio sits at 0x548ae0 (NavyNuggets),
  0x548b50 (Ingots), 0x548cc0 (Indexed), 0x548d30 (MapArtStorage) — the pinned-image
  strides 112/368/112 match the earlier map's NavyNuggets→Ingots→Indexed→MapArt
  strides EXACTLY. IMacViewMgr and ReadFrom call 0x548b50 via ILT 0x4040bb with
  ecx=this: the "private helper" of round 1 is the public QAEX member. Renamed.
- **The two file statics are pinned by the same stride argument:** AddTileToTinyRgn
  @0x5472b0 (959 B code; called by GenerateRegions via ILT 0x4068e3 — NOT dead) and
  ConnectDots @0x547760 (2064 B code, ends 0x547f80 = CreateObject — unreferenced in
  the shipping image, dead code kept as publics). The earlier map's strides
  AddTile→ConnectDots 1200 and ConnectDots→CreateObject 2080 match exactly.
- **ResetFlags @0x549bb0** (139 B; the only function between CreateMapArtStorage's
  end and GenerateMiniMap — everything between is int3 padding). Unreferenced
  (dead public).
- **FastDrawPicture's mangle is UAEXPAPAUPicture@@PAEF@Z**: the second parameter is
  `unsigned char *` (PAE), NOT `Picture *` — decls.h's round-1 signature was wrong
  and my first spelling mangled with PAU2@ (same-struct abbreviation). Round 1's
  decl comment "PixMap **src" was also wrong.
- **The icon-factory string literal is "FrogPicture" (@0x747e10), not
  "ForPicture"** — round 1 mis-read it; hidden by the relocation mask (all factory
  members stayed byte-exact), but my object carried a literal the target doesn't
  have. Fixed in all 12 call sites; the input audit now shows the module's own
  "FrogPicture" literal in the reference (the cdib precedent, by design).
- GenerateRegions calls **Sub4abac0()** (0x4abac0: pushes 4 zeros, calls the import
  at ds:0x76be44, stores eax to 0x759fcc) and **Sub4abaf0(region)** (0x4abaf0);
  RegenerateCountryRegions calls **Sub4ab390(region)** (0x4ab390) and
  **Sub4ab320(region, *slot, region)** (0x4ab320) — the Region-machinery stands.

### New members: verdicts and the three numbers

| member | target | verdict | window (eq/compared) | built/target stripped |
|---|---|---|---|---|
| CreateNavyNuggetsGWorld QAEXXZ 0x548ae0 | 65 | **EXACT** — the 65-byte factory idiom (0x3c7, 0x590 → +0x2e8); sibling of the five | 49/49 | 65/65 |
| CreateIndexedGWorlds QAEXXZ 0x548cc0 | 80 | **EXACT** — IMacViewMgr's 24-loop standalone (0x430, 0x320+i → handles2f4_[i]) | 64/64 | 80/80 |
| ResetFlags QAEXXZ 0x549bb0 | 139 | **EXACT** — Slot012(3); if(f358_) Dispose(&f358_); factory idiom (0x679, 0x244 → f358_); if(f2dc_) Dispose; CreateMiniFlagsGWorld() virtual slot 13. EXACT first try | 103/103 | 139/139 |
| UpdateTerrainMap UAEXXZ 0x54a350 | 98 | **EXACT** after the guard-arg fix — gObj75a60c->f04_->Virt38('GOLD') (slot 38); if (!obj) { gFn76c5e4(obj, "Nil Pointer", "Failure", 0x30) [stdcall through the fn-ptr at 0x76c5e4]; Sub499f50(MACV_FILE, 0x878); } obj->Virt126(); obj->Virt58(); gObj760700->Sub4b9ff0(). The guard arg is the NULL RESULT itself (eax survives the call), not the global | 66/66 | 98/98 |
| RegenerateCountryRegions UAEXXZ 0x54a150 | 179 | **wall, ONE byte** — bool getter gObj75a5b8->Mode1() (f58_==1, sete); gObj7606e8->Sub5904d0(0x72656765, 0, -3, 0) thiscall; if (pool5c_[0]) { region=Sub4a94e0(); 22 countries × 152 records (Sub4ab390/Sub4ab320); gPtr75a650->Virt27(region,country); } Sub4a92d0; flag +0x7e05=1. `Region ***slot` declared INSIDE the outer loop gave the target's top-of-loop re-init with the first-iteration `jmp` skip — everything matched except ONE SIB byte | 138/139 | 179/179 |
| CreateIngotsGWorlds QAEXXZ 0x548b50 | 273 | **wall** — Sub5f5b00() bool early-out; if(!this); if(!gVal7606f8); two guard-disposes (f2ec_, f2f0_); GetWord×3 on gObj75a5b8 (short, first tested < 0); Slot012(3); two factory blocks (0x3ff→f2ec_, 0x408→f2f0_). Frame push ecx + ebx,ebp,esi,edi EXACT; value→esi/edi register assignment differs (mine: value→ecx) | 145/189 | 273/273 |
| GenerateRegions UAEXXZ 0x54a060 | 179 | **wall** — 152 records: guard `*slot` dispose/alloc (Sub4a94e0), Sub4abac0, AddTileToTinyRgn(word table, regionIndex) × rec[4], Sub4abaf0; tail RegenerateCountryRegions (vtable slot 21). The increments must sit in the for-clause (continue still runs them). VC5 assigns slot→EBP/idx→EDI; the target has regionIndex→EBP, idx→EAX(+spill), cursor→EDI — and the target's idx RELOAD reads the THIS spill slot [esp+0x18] (a VC5 slot-share artifact; my compile reproduces the same artifact CLASS with a different pairing) | 14/155 | 185/179 |
| FastDrawPicture UAEX(Picture**, uchar*, short) 0x54a3e0 | 133 | **wall** — *src→f18_→f10_ pm; bool deep = pm->f0e_==0x10 (sete); rowBytes = deep ? (f04_+1)&~1 : (f04_+3)&~3 (and AL/AL — byte-narrowed masks); count = f08_ (negated when <0); per-row inlined memcpy (rep movsd+movsb) of len=f04_, dst += stride (short), srcRow += rowBytes (movsx). Signature fix above; scheduling (bool→AL vs CL, pm→ESI vs EAX, early-vs-late f04_ spill, loop rotation) unresolved after 2 probes | 20/133 | 126/133 |
| CopyCommodityIcon UAEX(PixMap**,s,s,s) 0x54a4a0 | 548 | **wall (unroll)** — sheet = a2<100 ? f2d0_ : f2dc_ (a2-=100); cell=a2*32; dst row a4, col a3; 24 rows × 32 cols, skip 0xFD; tail Sub4aae60(**srcBase**). My source rolls the inner loop (203 B); the target UNROLLED it ×32 (547 B) | 20/524 | 203/548 |
| CopyMapIcon UAEX(PixMap**,s,s,s) 0x54a760 | 386 | **wall (unroll)** — sheet f2d4_; src cell a2*20; dst (40−a4) rows; 24 × 20 | 57/366 | 181/386 |
| CopyDevelopmentIcon UAEX(PixMap**,s,s,s,s) 0x54a960 | 230 | **wall (unroll)** — sheet f2d8_; early-outs a3<=0 and gTab74be58[a2]<0 (word table @0x74be58, foreign TU); src cell (a3+tab[a2]*4)*38; dst (38−a4); 26 × 38 rolling | 17/206 | 232/230 |
| CopyEntrepreneurIcon QAEX(PixMap**,s,s,s) 0x54aa90 | 189 | **wall (unroll)** — sheet f2d8_; src cell (a2+0x50)*38; dst (38−a4); 26 × 38 rolling; tail Sub4aae60(src) | 48/169 | 185/189 |

Round totals (both sides identical): 30 compared, 0 missing, raw_exact 1,
**exact_outside_relocations 20**; bytes 3501 compared / 1927 equal / 824 relocation.
Data 4 rows, 57/57.

### New mechanisms and findings (banked)

1. **Guard-dispose idiom**: `if (field) owner->Dispose(&field);` compiles to
   mov eax,[esi+off]; lea reg,[esi+off]; test eax,eax; je — the load-then-test with
   the CSE'd address, NOT cmp mem,0 (the address-taken argument forces the lea and
   the register pair). Three occurrences all reproduced EXACT (ResetFlags ×2,
   CreateIngots ×2). The banked "inline-getter flag discipline" applies to the
   setcc case; the plain zero-test with a &-arg needs no getter.
2. **The one-address-taken-local anchor**: two disjoint-range address-taken locals
   (value, value2) get TWO slots (sub esp,8); spelling the second block as
   `value = value2;` (one address-taken local) collapses to the single push ecx
   anchor — the round-1 one-frame-anchor rule extends to non-loop address-taken
   locals. Side effect: the reassigned local's register assignment changes (value
   moved from esi to ecx) — probe both spellings when the target shows the
   single-anchor frame.
3. **Loop-carried increments belong in the for-clause** when the body has a
   `continue` that must still run them (the target's skip path jumps INTO the
   increment block); comma-expression order = the target's bottom-block order.
4. **Loop-local pointer declarations give top-of-loop re-init**: `Region ***slot =
   pool5c_;` as the FIRST statement inside the outer loop produces the target's
   reload-at-top + first-iteration `jmp`-skip rotation (RegenerateCountryRegions
   went 57→138/139 with this one change). A bottom-of-body reset spells a
   bottom-reload instead — wrong shape.
5. **The vtable-arg slot**: functions called through [vptr+disp] with this in ECX
   have their first STACK arg at [esp+8] after one push (this is NOT on the stack
   in thiscall) — reading [esp+8] as "this" was the round-internal confusion in
   FastDrawPicture; the frame math must account for thiscall's register-this.
6. **VC5 slot-share artifacts reproduce**: both the target's GenerateRegions
   (idx reload from the this-spill slot) and CreateCommodityIconsGWorld's loop
   increment (reads [esp+0x14], writes [esp+0x10]) are VC5 spilled-slot confusions
   that MY compiles reproduce in kind when the source shape matches (slot-only
   regionIndex). The artifact is deterministic; matching the EXACT slot pairing
   needs the target's register allocation, which is shape-sensitive.
7. **Dead publics stay in the object**: ConnectDots and ResetFlags are unreferenced
   in the shipping image (no ILT thunk, no in-TU call) but are real publics —
   decoded from the boundary-walk pins; "unreferenced" does not mean "absent".
8. **The earlier map's strides are a pinning tool**: for the four 0x548ae0..0x548d30
   functions and the two statics, the earlier build's offset deltas (112, 368, 112,
   1200, 2080) match the pinned image EXACTLY — function SIZES for these survived
   between builds, so stride-matching pins entries the Ghidra csv missed.
9. **The imports/strings**: "Nil Pointer"/"Failure" (UpdateTerrainMap's guard) are
   cross-TU literals the TU references — borrowed by address (cdib precedent);
   gFn76c5e4 is a call through a function-POINTER VARIABLE (stdcall, callee cleans
   16), modeled as a typed global fn-ptr in the host.

### Continuation (round 3)

- Decode + build the five remaining bodies: CreateCommodityIconsGWorld (0x5486a0,
  401 B — Virt11 on gObj75a60c creates the f2d0_ GWorld from a rect
  {0,0,0x380,0x18}; Sub4a9f70/Sub4ba1b0(0x2bc+i); 28-iteration i/j double-counter
  loop with FastDrawPicture dispatch and the 0x6f6dd8 delete pattern),
  GenerateMiniMap (0x549c70, 800 B), CreateMapArtStorage (0x548d30, 2947 B),
  AddTileToTinyRgn (0x5472b0, 959 B), ConnectDots (0x547760, 2064 B).
- The eight walls above, with the recorded scheduling deltas as the starting map.
- The ctor wall (125/268) and GetTradeCluster wall (72/81) stand unchanged.
- Unidentified data: the dword at +0x2bc is still never initialized by any decoded
  member; gTab74be58's owner TU owes the word table; 0x747954/0x747964
  ("Nil Pointer"/"Failure") belong to another TU's strings.

## Round 3 (2027-01-02)

Scope: the continuation's five undecoded bodies. **Three decoded IN FULL and
built (CreateCommodityIconsGWorld, AddTileToTinyRgn, GenerateMiniMap — all
semantically CLEARED, all structured walls at the scheduler/register-allocation
level); two giants (ConnectDots, CreateMapArtStorage) decoded structurally and
recorded as continuation notes (never shipped partial).** Canonical: umv3-a /
umv3-b under /mnt/c/Temp/openimp2/build/ (/O2 /Ob2; source md5 identical before
AND after both builds; a/b objects differ in exactly 1 byte = COFF timestamp @5).
Object sha256 fd92d8f87f8186a2… (a), 951821e951145cc0… (b), 26 355 B. Evidence
regenerated: umcv-{a,b}.json + -public + reports-umcv-{a,b}/ +
input_audit_umcv_{a,b}(+public): **33 code rows compared, exact_outside_relocations
20 (unchanged — no regression; the 20 previous exact members all still eq==comp),
0 missing; bytes 5373 compared / 2355 equal / 1112 relocation (was 3501/1927/824 —
+428 equal bytes from the new members); data 4 rows 57/57; a==b summaries
identical; input audit clean (0 byte arrays, 0 hex, 0 number arrays, 0 asm, 0
bytes found in reference).** Drift: start OK, and OK twice at the end after the
canonical build-a/b refresh (umv3-drift-start / umv3-drift-end{1,2,3,4}; the
canonical dirs hold the round-3 objects — hunt_drift compares against them).

### New members: decode, verdicts, the three numbers

| member | target | verdict | window (eq/compared, OBJECT) | built/target stripped |
|---|---|---|---|---|
| CreateCommodityIconsGWorld UAEXXZ 0x5486a0 | 401 | **wall (scheduling)** — semantics CLEARED | 176/341 | 388/401 |
| AddTileToTinyRgn @@YAXFJ@Z 0x5472b0 | 959 | **wall (layout/scheduling)** — semantics CLEARED | 143/863 | 958/959 |
| GenerateMiniMap UAEXXZ 0x549c70 | 800 | **wall (scheduling)** — semantics CLEARED | 103/668 | 766/800 |

#### CreateCommodityIconsGWorld (decoded in full)

`MacRect r` (local rect, fields assigned individually); `long v4 = 0; long v10;`
→ `gObj75a60c->Virt11(&f2d0_, 8, &r)` — **vtable slot 11 (+0x2c) of the
gObj75a60c owner: the GWorld factory (handle*, depth, rect\*) — TMacDisposal's
slot table extended to slot 11 this round**; then Sub4a9f70(&v10,&v4) (the same
two-global out-param getter GenerateMiniMap uses), Sub4a9eb0(f2d0_, v4),
Sub4aae40(Sub4a9fa0(f2d0_)), Sub4a9060(), pm=Sub4a9fa0(f2d0_),
base=Sub4aae80(pm), `memset(base, 0, (r.c_-r.a_)*(r.d_-r.b_))` (inline rep-stos
expansion, size 0x380*0x18), `drb = ((PixMap*)pm->f00_)->word04_ & 0x3fff`,
`base -= 0x20`; then a 28-iteration loop (`for (long i=0; i<0x1c; i++)`,
VC5-rotated): slot=Sub4ba1b0(0x2bc+i) (the SEH allocator — the commodity icon
ids 700..727), `if (*slot) { (*slot)->Virt00(); (*slot)->flags_ = flags_ | 1; }`
(the lock byte at +4 is set AT THE CALL SITE, not in the method), `base += 0x20`,
`FastDrawPicture((Picture**)slot, base, drb)` (virtual slot 25, self-dispatch),
`if (*slot) { (*slot)->Virt01(); flags_ &= 0xfe; }`, `delete (TIconObj*)*slot;`
delete (void*)slot; — the target's delete = **the VC5-inlined deleting-dtor
idiom: `mov [obj],vtable-0x6f6dd8; call dtor-body-0x4a98e0; operator delete`**
(the dtor body frees the object's +0x18 record — the owner TU's). Tail:
Sub4aae60(Sub4a9fa0(f2d0_)); Sub4a9eb0(v10, v4). Residual wall: the target keeps
`drb` in a STACK SLOT reloaded per iteration (`mov ecx,[esp+0x18]` at the arg
push) while mine keeps it in a register (which frees EDI for the slot pointer —
the target's slot ptr = EDI, *slot loads = ESI; mine inverted); the target
narrowed the loop compare to 16 bits (`cmp ax,0x1c` after a 32-bit inc —
induction narrowing mine did not reproduce); the delete site stores the vtable
(6 bytes) which my non-virtual-dtor stand-in cannot produce honestly (a virtual
dtor produces a `push 1; call [eax+8]` vcall instead — measured worse, 368 B).

#### AddTileToTinyRgn (decoded in full)

`short n[6]; short pos[4];` (the callee 0x54fd90 fills six neighbour words —
verified from its body; pos is the Sub5b5450 record, two words read) →
Sub54fd90(id, n, gPtr7606f4[0x7e04]) — **the flag byte is read dirty
(`mov al,[mem]; push eax`, unsigned-char formal)** — then
Sub5b5450(id, pos, 0x10, 0, 0). Scale: `t = (long)(pos[0] * -0.3125f)` (fild/
fmul ds:0x7034d0/_ftol — the float constant lives in THIS TU's unnamed rdata at
0x7034d0; the 0x7034b8 blob holds three more unnamed doubles 0.015625, 640.0,
-1.0), `short y = 0x78 - t`, re-scale pos[2], `short x = 0x109 - t`. Nine
4-long rects (MacRect stand-in), assigned y/x ± {1,4,5,6} —
rA={y,x,y+5,x+5} (unconditional), then eight guarded Sub4abce0(&rect) calls in
the order rB,rG,rI,rD,rC,rE,rF,rH with per-site guards: the -1 tests on the
neighbour words first, then the tile-table checks —
region: `*(short *)&(*(char **)(gPtr7606f4+0x10))[w*40+0x16]` == idx (the tile
records are 40 bytes; region short at +0x16; the tiles POINTER IS RELOADED PER
CONDITION — `mov ecx,ds:0x7606f4; mov ecx,[ecx+0x10]` — and kept in a register
across the two checks of one condition); type: `tiles[w*40] == 5`. Guard
polarities: sites rB/rI/rC/rF skip when region(first)==idx, pass when
region(second)==idx; sites rG/rD/rE/rH require type==5 on both words. Residual
wall: the nine rect slots + the shared sub-expression leas (y±, x±) — my frame
matches (0xa8 ✓, the n[6] sizing was the key: the float conversion temp packs
into buf1's tail exactly as the target does) but the rect base slots and the
lea/store schedule differ (the target interleaves all nine rects' stores in one
batch before the first guard; the slot order is rH,rI,rC,rA,rG,rB,rD,rE,rF
bottom-up while the construction starts with rA — the VC5 pack rule is not
declaration order and neither reversed declarations (probed) nor assignment
reordering reproduced it). The guard blocks themselves decode byte-close.

#### GenerateMiniMap (decoded in full)

The tiny-map rasterizer (216×120 px = 108×60 tiles × 2×2 px, drb-scaled rows):
MacRect r {0,0,0xd7,0x78}; vOut1/vOut2 (Sub4a9f70 — vOut2 = ds:0x75a040 feeds
Sub4a9eb0 twice, at the head and the tail; vOut1 = ds:0x747a58 feeds the tail);
Sub4a9eb0(f2cc_, vOut2); pm=Sub4a9fa0(f2cc_); Sub4aae40(pm); Sub4a9060();
base=Sub4aae80(pm); drb; **Sub4a8d30(-1)** (arg built at [esp]); **gObj75a668
vcall slot 14 (+0x38) with 0x32** (NEW global object — the tiny-map service);
Sub4ac4a0(&r). Main loop (do-while k<0x1950): per iteration one tile —
country = (short)(signed char)tiles[(short)k*40+4]; w = gObj75a5b8->GetWord()
(the SAME getter CreateIngotsGWorlds uses, 0x5fb190); bit =
tiles[(short)k*40+0x1e] & (1<<w); draw iff `bit || country < 0x16`; color =
bit ? 0x56 : (country ? country : 0x3f); **gObj75a668->Fn66fdb0(color)** (direct
call, target 0x66fdb0 — movsx of a SHORT stack arg, ret 4); the 2×2 draw picks
the even/odd-row variant by `j & 1` (byte test on the row counter): even rows
draw at +0/+1, odd rows at +1/+2, rows 2 and 2+drb; x += 2 per tile, x==0xd8
rolls x=0, j+=2, row += drb*2; k++ per tile. **k must be spelled `long` with
`(short)k` at the two lookups** — the target's loop reads it word-wide
(movsx) but increments it 32-bit, and the narrowing cast is what blocks VC5's
strength reduction (a plain short k or long k both compile wrong — measured).
After the loop: `sm = Sub4aae80(pm) + j*2` (j=120), `buf = new unsigned
char[0x6540]` (216*120) with the NULL guard `gFn76c5e4(buf, "Nil Pointer",
"Failure", 0x30); Sub499f50(MACV_FILE, 0x6da)` (the banked eax-survives-guards
pattern, line 0x6da); straight copy 120 rows × 216 px base→buf (src re-derived
per row via Sub4aae80(pm)+off, off += drb); **the dot-smoothing pass** (rows
1..112 of base → rows 2..113 of buf, cols 1..214, `mov ebx,0xd6` per row):
for each pixel v, if the pixel ABOVE (−drb) differs from v, write the left
neighbour if it differs from v else the right one if it differs (same against
BELOW, +drb) — "connect the dots" cleanup of the thin lines; copy back 120×216
buf→base; `delete[] buf;` then **Sub4a8cc0(0)** (arg chained into the dead
delete-arg slot: `mov eax,esp; mov [eax],0` — mine emits `push 0`, 1 wall
byte-group); Sub4aae60(Sub4a9fa0(f2cc_)); Sub4a9eb0(vOut1, vOut2);
`if (gPtr76059c) Sub5f06c0(gPtr76059c)` (fastcall-1, ECX arg); Sub4888f0(
*(long*)(*(long*)(*(long*)f2cc_+0x2c)+0x1c)) (fastcall-1, ECX arg); finally
`gPtr7606f4[4] = 1` (the minimap-ready flag byte — NOT +0x7e05; that other flag
is ReadFrom's). Residual wall: the loop's register assignment (target: x=EDI,
k slot, row=EBP, j slot; mine reshuffled) and the drb/row2 addressing.

### The two giants: structural decodes recorded (continuation notes)

**ConnectDots @@YAXFJF@Z 0x547760 (2064 B) — three-arg static (short id, long
regionIndex, short a3).** Same head as AddTileToTinyRgn (Sub54fd90 into
short[6] @F0-168 with the dirty-flag byte, Sub5b5450 into an 8-byte pos @F0-152,
the -0.3125f scale block with the shared temp @F0-156) plus an a3 gate:
`cmp WORD [arg3],0x10; jne else-path`. Path A (a3==0x10, roads?): y=(short)pos[0],
x=(short)pos[2], offsets ±{4,8,12,16,20}, x-group ends `add eax,0x14`; path B:
y = 0x78 − scale(pos[0]), x = 0x109 − scale(pos[2]), offsets ±{1,2,4,5,7}, ends
`add eax,7`. Both paths build the same nine 4-long buffers as AddTileToTinyRgn
(same slots −144..−16), then the merge at 0x54798d: `Sub4ab800([F0-148],
[F0-152])` — **NEW callee 0x4ab800 (2 args, the values pushed are rect-buffer
FIELDS — endpoint pairs, not pointers)**, followed by ~9 guarded sites calling
**NEW callee 0x4ab880 (2 args, same value-pair shape)** — some sites have a
THREE-WAY selection (three different push-pairs jumping to one shared
`call 0x403323` at 0x547a85, the callee chosen by the guard outcomes). Guards:
neighbour words != -1, region short ==/!= regionIndex, type byte == 5 — same
machinery as AddTile. NOT BUILT this round (never ship a partial): the next lane
decodes the nine sites' rect-pair selections per path and the two callees'
argument semantics (0x4ab800/0x4ab880 bodies unexamined beyond their ret).

**CreateMapArtStorage UAEXXZ 0x548d30 (2947 B).** Head: Virt11 slot 11 on
gObj75a60c creates **f2c0_** from rect {0,0,0x1000,0x40} (a 4096×64 sheet);
Sub4a9f70 out-pairs; Sub4a9eb0(f2c0_, vOut2); Sub4a9fa0/Sub4aae40/Sub4a9060;
then ~13 UNROLLED copies of CreateCommodityIconsGWorld's loop body
(Sub4ba1b0(0x2710+n) — the map-art ids 10000+, the same vcall-slot0/lock/
**Sub4a9920(&rect, slot)**-draw/vcall-slot1/unlock/delete idiom — NEW callee
0x4a9920, 2 args: a rect {x,y,0x40,0x40} and the slot, drawing each 64×64 icon
into the f2c0_ sheet at the rect; the rects advance +0x40 per cell), then the
element pools get their resource ids: ~19+5 calls to **NEW callee 0x4f3a10**
(thiscall ECX=pool ELEMENT, stride 0x2c walks, args (0xfd, 0x1b80, 0x40, 0x40,
id)) filling the 6-pools with ids 0x2394.., 0x2756.. (the 0x2394 block: 5
iterations × stride 0x2c from ebx+0x3cc; the 0x2756 block: esi 0x10..0x17 ×
stride 0x2c from eax+0x61c). NOT BUILT (giant recorded-and-continued): the next
lane enumerates the 13 draw sites' ids/rects, the exact pool-fill loops, and
checks whether f2c4_/f2c8_… sheets are created beyond f2c0_.

### Banked this round

1. **The dirty-byte push**: an `unsigned char` argument loaded `mov al,[mem]`
   and pushed with dirty upper bits (the callee reads only the byte) — the
   AddTile flag argument's shape; a `short` formal would movsx.
2. **`(short)k` cast blocking strength reduction**: VC5 keeps a counter in a
   slot with word-wide reads (`movsx`) and a 32-bit increment when each use
   goes through a `(short)` narrowing cast; a plain `short` compiles 16-bit
   inc/ops and a plain `long` gets the ×40 folded into a pointer bump. The
   GMM main loop's shape is unreachable without the cast.
3. **Inline-vs-named pointer reads**: the target re-loads
   `*(char **)(gPtr7606f4 + 0x10)` per condition — naming it once hoists the
   load out of the loop (measured wrong); name it inside the loop or spell it
   inline per expression.
4. **The n[6]/pos[4] sizing**: the tiny-map helpers' buffers are 6 shorts and
   4 shorts — the float-conversion temp packs into the neighbour buffer's tail
   and the frame lands at exactly 0xa8. Sized [8]/[8] the frame grows to 0xb4
   and every rect slot shifts.
5. **The unnamed rdata constant pool** of this TU (0x7034b8..0x7034e8, between
   the runtime record and the vtable): three doubles (0.015625, 640.0, -1.0)
   and the float -0.3125f the scale blocks use. Not member rows — recorded for
   the data reconciliation pass.
6. **The deleting-dtor inline at `delete p`** for a non-virtual-dtor polymorphic
   class: target = vptr store + direct dtor-body call + operator delete; mine
   (empty out-of-line dtor) drops the vptr store; a VIRTUAL dtor stand-in
   produces `push 1; call [vptr+slot]` instead (measured). The store is 6 bytes
   short in CreateCommodityIconsGWorld's loop — recorded as part of its wall;
   a non-empty dtor body (owner TU) would restore it.
7. **VC5 packs locals downward from the frame top in declaration order for the
   rect-block** — but the tiny-map buffers contradict a single rule (buf1 first
   declared sits lowest), i.e. the packer's full rule (liveness/scope
   sensitive) is still open; both spellings measured (declaration order probes
   a6/a7 changed nothing — 143/863 both).

### Verdicts

- CreateCommodityIconsGWorld: **CLEARED** semantics (every call, constant, guard
  polarity, and side-effect order verified against the disassembly); scheduling
  wall recorded (drb register-vs-slot, 16-bit compare narrowing, delete vptr
  store).
- AddTileToTinyRgn: **CLEARED** semantics (nine rects, all guard polarities, the
  scale, the dirty push, callee shapes verified); layout/scheduling wall
  recorded (rect slot pack + store interleave).
- GenerateMiniMap: **CLEARED** semantics (loop structure, color select, the
  smoothing pass, both copy loops, the tail calls — all byte-derived); 
  scheduling wall recorded (loop register assignment, the Sub4a8cc0 arg-chain).
- ConnectDots, CreateMapArtStorage: **NOT SHIPPED** (structural decodes recorded
  above; the stubs remain in host.cpp so the callers link and the object
  carries no partial bodies).
- Round-2 walls stand unchanged (the three numbers in the Round-2 table are
  reproduced bit-for-bit by this round's canonical evidence — no regression).

### Artifacts

- Canonical: umv3-a / umv3-b under /mnt/c/Temp/openimp2/build/; module
  build-a/build-b refreshed to the round-3 objects (fd92d8f87f8186a2… /
  951821e951145cc0…).
- Evidence: `.local/evidence/modules/{umcv-a,umcv-a-public,umcv-b,umcv-b-public}.json`,
  `reports-umcv-{a,b}/`, `input_audit_umcv_{a,b}.json` (+ -public). Identity:
  object a fd92d8f87f8186a2c8fd042bea883cf30dd8cfeea94020ddbc42e27cfeaf0fba,
  object b 951821e951145cc0212b23be0272e7cc39bf64dc8aec0b33f732fdbad14974b6,
  target 63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279
  (verified at every evidence run).
- Source md5 at the canonical builds (before AND after, both sides):
  UMacViewMgr.cpp c92164448dc4c0743192852fce99d5bd, decls.h
  7d353ea43ed15fab506890abe3842c3a, standins2.h
  a65f5e88277ba492a79458724195d901, host.cpp b56e125175649a1aab140d8dc5dedc3b.
- Probe history: umv3-a0..a8 (the delete-dtor probe, the (short)k probe, the
  n[6]/pos[4] sizing, the two rect declaration orders). Snapshots:
  /tmp/opencode/umacviewmgr/snap-r3-{1,2,3,4,5}-* (pre-edit, live src only).
- The drift tags umv3-drift-{start,end1,end2} used throwaway dirs; the
  canonical dirs were only ever written by build.sh.

### Continuation (round 4)

- Finish ConnectDots and CreateMapArtStorage from the structural decodes above.
- The three new walls, with the deltas recorded in their sections as the
  starting map (drb slot-reload; rect-slot pack; the GMM loop registers; the
  Sub4a8cc0 arg-chain).
- The eight round-2 walls + the ctor wall (125/268) + GetTradeCluster (72/81)
  stand unchanged.
- The dword at +0x2bc is now READ indirectly: the icon ids 0x2bc.. passed to
  Sub4ba1b0 are RESOURCE IDS (0x2bc+i), not the field — the field itself
  remains unidentified; gTab74be58's owner TU still owes the word table.
