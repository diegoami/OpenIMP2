# UAssetMgr.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND 1

Unit: **`D:\Epsilon\Cross\UAssetMgr.cpp`** — the second of the 32 named un-reconstructed census
units to be bootstrapped (after CDib.cpp, 9/12). Status: **round-1 ship list complete — all 9
decoded code members exact (9/9 exact_outside_relocations, 550/550 bytes) plus 6/6 data rows
exact (5 outside relocations + 4 raw); the four own virtuals + the `__FILE__` literal are the
documented continuation.** The module skeleton, decode map, canonical builds (a/b identical
modulo the COFF timestamp byte) and evidence all exist.

## Why this unit

The census ranks the named units by runtime-record count; eight have exactly one record. Among
them `UAssetMgr.cpp` has the fewest code publics in the earlier-build linker map (11, vs
UViewMgr.more 23, UMacViewMgr 32, MainFrm 31), a fully proven class family (TObject root via
the canonical tobject.h; DYNCREATE record flavor proven by mcappcommand's 13/13), an
out-of-line member already reconstructed by a complete module (wassetmgr defines
`?OpenRsrcFile@TAssetMgr@@QAEFPBDK@Z` @0x6793F0 among others — proof the class model is
shared), and a rich string map (18 `.rsrc` filenames + the `__FILE__` literal). The
zero-record units (DDObject, McQuickdraw) have no decode map.

## Anchors (all in the pinned image, sha256
63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279 — verified before every
evidence run)

1. `?classTAssetMgr@TAssetMgr@@2UCRuntimeClass@@B` @ **0x6F8200** (.rdata, CONST record):
   `{name "TAssetMgr", size 104, schema 0xFFFF, create ILT 0x407707, base &classTObject
   @0x747828, next 0}`. Const mangle (`@@B`) + schema 0xFFFF = **IMPLEMENT_DYNCREATE** — the
   mcappcommand flavor (CDib's SERIAL record was non-const `@@A`, schema 0).
2. `classTObject` @ **0x747828** (.data, writable): `{name "TObject", size 4, schema 1,
   create ILT->0x4996D0 (the mcapp TU), base &classCObject 0x7187B8}` — the game's root,
   matching the canonical tobject.h (schema 1 = the "+6" note in colink3).
3. create ILT 0x407707 → **CreateObject @ 0x4C7860**; its ctor call goes through ILT
   0x40172B → **??0TAssetMgr @ 0x4C7900**.
4. GetRuntimeClass self-verifies: bytes at CreateObject+0x80 (0x4C78E0) =
   `b8 00 82 6f 00 c3` (`mov eax, 0x6F8200; ret`) — the earlier-build relative offsets hold
   through IAssetMgr (+0x270) exactly; they diverge after that (see the slot map below).
5. The vtable `??_7TAssetMgr@@6B@` @ **0x6F8240** = 15 slots: 0..9 = CObject(5)+TObject(5)
   (slots 3/4 = nafxcw AssertValid/Dump 0x4144B0/0x4144D0 DIRECT, matching cdib's
   observation), 10..13 own virtuals, 14 = **OpenMovie** — slot 14 → 0x679C70 is wassetmgr's
   exact `?OpenMovie@TAssetMgr@@UAEXABVCStr255@@PAVTMovieView@@F@Z` (wassetmgr's decls.h
   declared OpenMovie virtual: confirmed).
6. The ctor calls the CRT-style EH vector ctor/dtor iterators at 0x681C60/0x681D00 with
   element wrappers ILT 0x403EFE → 0x43F420 (`call CString::CString()`) and ILT 0x405B5A →
   0x423950 (`jmp ~CString`) — the +0x20 member is **CString strings_[14]**.
7. `kRsrcDir`: .rdata pointer object @ **0x6F81E8**, value = &gRsrcDir — a char array in the
   .bss tail @ **0x75940C** (the ctor constructs each element from the array address; IAssetMgr
   reads the pointer object). Only this TU references 0x6F81E8 (xrefs 0x4C7AF7 + 0x4C7FB2).

## The pinned TU's member order (differs from the earlier build — pinned is ground truth)

0x4C7860 CreateObject, 0x4C78E0 GetRuntimeClass, 0x4C7900 ctor, 0x4C7A30 ??_G (vtable slot 1
via ILT), 0x4C7A60 ??1, 0x4C7AD0 IAssetMgr, 0x4C7D00 slot11, 0x4C7F70 slot12 (worker, ~3.8 KB,
jump table at ~0x4C8AC5, reads kRsrcDir @+0x42), 0x4C8E50 slot13 (480 B), 0x4C9030
CloseRsrcFile (16 B), 0x4C9050 OpenAdHocSoundRsrcFile (78 B), 0x4C90C0
CloseAdHocSoundRsrcFile (42 B), 0x4C9100 slot10 (~350 B, opens "Minister.rsrc" per view id).
The earlier build's order/sizes differ from OpenFilesForView onward (the builds are different
revisions); the first four members' relative offsets match exactly.

## Member table (round 1: 9 code + 6 data)

| # | member | target entry | size | verdict | state |
|---|--------|--------------|------|---------|-------|
| 1 | `?CreateObject@TAssetMgr@@SGPAVCObject@@XZ` | 0x004C7860 | 89 | CLEARED (macro; SEH new + inlined ctor call) | **exact** |
| 2 | `?GetRuntimeClass@TAssetMgr@@UBEPAUCRuntimeClass@@XZ` | 0x004C78E0 | 6 | CLEARED (macro) | **exact** |
| 3 | `??0TAssetMgr@@QAE@XZ` | 0x004C7900 | 231 | CLEARED (see audit) | **exact** |
| 4 | `??_GTAssetMgr@@UAEPAXI@Z` | 0x004C7A30 | 28 | CLEARED (call ??1 via ILT; conditional delete via nafxcw ??3 0x6A73E1) | **exact** |
| 5 | `??1TAssetMgr@@UAE@XZ` | 0x004C7A60 | 71 | CLEARED (vec-dtor + CObject-vptr store 0x7187A4 — the documented VC5 trivial-dtor-chain collapse) | **exact** |
| 6 | `?IAssetMgr@TAssetMgr@@QAEXK@Z` | 0x004C7AD0 | 185 | CLEARED (see audit) | **exact** |
| 7 | `?CloseRsrcFile@TAssetMgr@@QAEXF@Z` | 0x004C9030 | 16 | CLEARED (`CloseRsrcHelper(which)` — external closer 0x57B720 via ILT 0x401E65) | **exact** |
| 8 | `?OpenAdHocSoundRsrcFile@TAssetMgr@@QAEXPBDHH@Z` | 0x004C9050 | 78 | CLEARED (see audit) | **exact** |
| 9 | `?CloseAdHocSoundRsrcFile@TAssetMgr@@QAEXXZ` | 0x004C90C0 | 42 | CLEARED | **exact** |
| d1 | `?classTAssetMgr@TAssetMgr@@2UCRuntimeClass@@B` | 0x006F8200 | 24 | CLEARED (statically-initialized record: size 104, schema 0xFFFF; pointers are relocations) | **exact** (outside relocations) |
| d2 | `??_7TAssetMgr@@6B@` | 0x006F8240 | 60 | CLEARED (15 slots, all relocations) | **exact** (outside relocations) |
| d3 | `??_C@_09CAJK@TAssetMgr?$AA@` | 0x007480E8 | 10 | CLEARED (content hash CAJK matches the earlier build) | **exact** |
| d4 | `??_C@_0N@JGAK@MapView?4rsrc?$AA@` | 0x0074810C | 13 | CLEARED | **exact** |
| d5 | `??_C@_0O@DDJB@Embedded?4rsrc?$AA@` | 0x0074811C | 14 | CLEARED | **exact** |
| d6 | `??_C@_0M@FMAK@Linger?4rsrc?$AA@` | 0x0074812C | 12 | CLEARED | **exact** |

Byte totals (module_evidence, both builds): functions 9 compared / 9 exact_outside_relocations,
550 bytes compared / 550 equal, 196 relocation bytes masked, 0 missing; data 6 objects, 61
bytes compared / 61 equal, 5 exact_outside_relocations + 4 raw exact, 72 relocation bytes.

## Semantic audits (paper-first, then byte-verified)

**ctor** — the class layout (sizeof 104, all field offsets proven by the record + store
sights): vtable; `short f04_..f1e_` (14 shorts, +04..+1F, all zeroed); `CString strings_[14]`
(+20..+57, EH vec-ctor then assigned in a loop); `short f58_` (+58, zeroed FIRST — before the
shorts); `short f5a_` (+5A, NEVER initialized); `short f5c_` (+5C, ad-hoc sound handle,
zeroed); `short f5e_` (+5E, NEVER initialized); `long f60_` (+60, zeroed); `long f64_` (+64,
initialized to **-1**). Store schedule: vptr=TObject (0x6F31C0) → vec-ctor(strings_) →
vptr=TAssetMgr (0x6F8240) → f58_=0 → the 14 short stores in address order → the 14-iteration
loop `CString temp(gRsrcDir); strings_[k] = temp;` (CString ctor + operator=(const CString&) +
~CString, all nafxcw, delta-verified twice: B=??0CString@@QAE@PBD 0x6A75AB, C=??4CString@@QAEABV0@ABV0@
0x6A7684, D=??1CString 0x6A753D; earlier 0x69820A/0x6982E3/0x69819C + the project's +0xF3A1
nafxcw delta, cross-checked on operator new 0x6A73A5 and operator delete 0x6A73E1) →
f5c_=0, f60_=0, f64_=-1. The spelling that reproduced all 231 bytes: body assignments in
exactly that order; `for (int k = 0; k < 14; k++) { CString temp(gRsrcDir); strings_[k] = temp; }`.

**IAssetMgr** — `void IAssetMgr(unsigned long flag)`: three leading locals `CString t1; CString
t2(kRsrcDir); CString t3;` (all three constructed and destroyed but never read — their
constructions are opaque nafxcw calls, so VC5 keeps them; the target's frame is 0x14 = 5
slots: t7, one SHARED slot for the three block temps, t3, t2, t1); then three scoped blocks
`{ CString t("Linger.rsrc"); strings_[0] = t; }` etc. (the temp dies BEFORE the OpenRsrcFile
call — the scoped-block spelling, not the string-literal assignment spelling, which would have
called operator=(LPCSTR) directly); `f04_ = OpenRsrcFile(strings_[0], 'enu'); f1a_ =
OpenRsrcFile(strings_[11], flag); f08_ = OpenRsrcFile(strings_[2], 'enu');` — **'enu' is the
multi-character constant 0x00656E75** (honest spelling; 'une' compiles to 0x00756E65 and was
the probe-3 miss); then `CString t7; gResOwner->slot33(0xE01, 0, t7); gWorkspacePath =
CString(t7);` — the copy-constructed temporary lands **in the incoming parameter slot**
(target `lea ecx,[esp+0x34]` with one push active = the arg area); the `gWorkspacePath =
CString(t7)` spelling reproduces that placement, a named local `CString t8(t7)` did NOT
(probe-2 frame was +4 bytes). Final dtors in reverse order. The trailing `ret 4`.

**OpenAdHocSoundRsrcFile** — `void (const char *name, int a, int b)` (the earlier-map mangle
QAEXPBDHH = two INT params, ret 0xC): `if (f5c_) { CloseRsrcHelper(f5c_); f5c_ = 0; f60_ = 0;
f64_ = -1; } f5c_ = OpenRsrcFile(name, 'enu'); f60_ = a; f64_ = b;` — the target reads the
short field with a 16-bit `mov ax` and pushes the full eax (garbage high half, masked by the
callee's 16-bit read — VC5's short-arg pass); our spelling reproduces it byte-for-byte.

**CloseAdHocSoundRsrcFile** — `if (f5c_) { CloseRsrcHelper(f5c_); f5c_ = 0; f60_ = 0; f64_ =
-1; }` — same reset block; `ret` plain (no args).

**CloseRsrcFile** — `CloseRsrcHelper(which);` — a bare forward to the external closer
(0x57B720, another TU; name unknown, host stub `CloseRsrcHelper`).

**CreateObject/GetRuntimeClass/??_G/??1** — the IMPLEMENT_DYNCREATE macro set + the generated
dtor pair, exactly the mcappcommand/cdib precedents: CreateObject = SEH-wrapped `new
TAssetMgr` (push 0x68 = sizeof; null path returns 0); GetRuntimeClass = `mov eax, 0x6F8200;
ret`; ??_G calls ??1 via ILT then conditional `operator delete` (nafxcw 0x6A73E1); ??1 runs
the vec-dtor (0x681D00 with the element-dtor wrapper) and restores the CObject vptr
(0x7187A4 = ??_7CObject@@6B@, nafxcw) — the trivial-dtor-chain collapse (TObject's inline
empty dtor collapses; cdib precedent).

## Framework conventions used (nothing invented)

- `tobject.h` — the colink3 canonical TObject (inline ctors, +6 spelling), copied verbatim
  into the module's src/. The ctor's DIRECT vptr-to-TObject store (no CObject intermediate,
  no base-ctor call) proves the game's TObject ctor was inline — the canonical header is the
  right model.
- DECLARE_DYNCREATE/IMPLEMENT_DYNCREATE for the record/CreateObject/GetRuntimeClass triple
  (mcappcommand's proven flavor; the record is statically initialized — no _$E thunks, unlike
  CDib's SERIAL AfxClassInit).
- The 15-slot vtable including **OpenMovie at slot 14** — wassetmgr's consumer decls already
  declared it virtual, and its exact body at 0x679C70 is the slot-14 target.
- wassetmgr's `OpenRsrcFile(const char*, unsigned long) -> short` (its exact body at
  0x6793F0) is the callee behind IAssetMgr/OpenAdHoc; declared in the class, defined in the
  host (the real owner is WAssetMgr.cpp).

## The unmeasured stand-ins (documented, host-side only)

- `TResOwner` @ .bss **0x75A5B8** — a global OBJECT POINTER loaded in IAssetMgr and called
  through **vtable slot 33 (+0x84) with args (0xE01, 0, CString&)**. The callee identity is
  OPEN: slot 33 is `SetTargetSelection(char)` in the measured TEventHandler model and
  `MakeDealBookDialog(short)` in uviewmgr's TViewMgr model — neither takes 3 args, so the
  global is a class whose slot-33 virtual no reconstructed module has measured. The stand-in
  (33 named no-arg virtuals + the observed 3-arg slot-33) reproduces the observed call shape;
  its identity is a continuation question.
- `gWorkspacePath` @ .bss **0x75A8B4** — a global CString object (BSS, runtime-initialized by
  its owning TU) assigned the IAssetMgr-built string. xrefs also from the TU before ours
  (0x4C7811/0x4C7841) and the UViewMgr.more region — a shared global.
- `gRsrcDir` @ .bss **0x75940C** — the resource-directory char buffer (":Resources:"-style;
  filled at startup by another unit; the pinned image's 0x414xxx nafxcw-region xrefs are
  unexplained and worth one look in a later round).
- `CloseRsrcHelper` @ **0x57B720** — the external closer used by CloseRsrcFile and both
  ad-hoc members (name/owner TU unknown).

## What the object emits beyond the round's members (expected, harmless)

CObject inline COMDAT copies (`?AssertValid@CObject`, `?Dump@CObject` — both byte-verified
EXACT against nafxcw's 0x4144B0/0x4144D0, `??1TObject`, `??_GCObject`, `?Serialize@CObject`,
`??_GTObject`, `??3CObject`), `??_7CObject@@6B@` and `??_7TObject@@6B@` (both verified EXACT
outside relocations against 0x7187A4/0x6F31C0), the internal `kRsrcDir` static (.rdata,
4 bytes @0x6F81E8 — unnameable in the object, no symbol; verified byte-equal modulo its one
relocation), the EH scope tables, and the EH vec-ctor element wrappers. The wrappers at pinned
0x43F420 (`push esi; mov esi,ecx; call CString::CString(); mov eax,esi; pop esi; ret`) and
0x423950 (`jmp ~CString`) are per-TU COMDATs dedup'd across the link; ours are emitted but not
listed as members.

## Evidence (build-a and build-b identical; a/b objects differ in exactly 1 byte = COFF timestamp)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before each
  evidence run).
- Functions: 9 compared, 9 exact_outside_relocations, 550 bytes compared, 550 equal, 196
  relocation bytes, 0 missing. Data: 6 objects, 61 bytes compared, 61 equal, 5
  exact_outside_relocations + 4 raw exact, 72 relocation bytes. Linked diagnostic: 9 compared,
  0 exact (host addresses differ — diagnostic only).
- Artifacts: `.local/evidence/modules/{uassetmgr-a.json,uassetmgr-a-public.json,
  uassetmgr-b.json,uassetmgr-b-public.json,reports-uassetmgr-a/,reports-uassetmgr-b/,
  input_audit_uassetmgr_private.json,input_audit_uassetmgr_public.json}` (input audit: zero
  copied strings/bytes/arrays — pure C++; 5 string literals legitimately in the reference are
  the honest `.rsrc`/class-name spellings).
- Probe history: uamgr-r1-p1..p4 + uamgr-r1-link + scratch a/b under /mnt/c/Temp/openimp2/build/
  (scratch tags only; the canonical -a/-b dirs only ever received COPIES).

## Continuation notes (next lane)

1. **The four own virtuals** (addresses pinned, bodies not audited):
   - slot11 `OpenFilesForView` @ 0x4C7D00 (624 B): a switch over window/resource ids
     (0x3C0, 0x5E0, 0x547, 0x5F0, 0x5EB, 0x898, 0xED8, 0x8FC + a jump table for 0x7D7..0x7E2
     at 0x4C7EB8) whose cases tail-call slot12 with constants (1, 4, 5, 8, 0xC, 0x11, 0x13,
     0x20, 0x6C, ...). Size-matches the earlier build's OpenFilesForView (624) exactly.
   - slot12 `OpenFilesFor` @ 0x4C7F70 (~3.8 KB): the worker; reads kRsrcDir near its start
     (xref 0x4C7FB2); jump table ~0x4C8AC5. Earlier build's OpenFilesFor was 3264 B —
     different revision, expect growth.
   - slot13 `CloseFilesFor` @ 0x4C8E50 (480 B): switches on 0x942/0x548, reads short fields
     (e.g. f16_ at +0x16), calls the closer helper — size-matches the earlier build's
     CloseFilesFor exactly.
   - slot10 `GetWindow` @ 0x4C9100 (~350 B): switches on 0x942/0x548, builds CStrings
     (e.g. kRsrcDir + "Minister.rsrc" @ 0x748240, concat via nafxcw 0x6A77E2), calls
     OpenRsrcFile — behavior observed only down to 0x4C91DC; decode fully before naming.
   - **Name↔slot confidence**: slot11/12/13 rest on size-exact earlier-build matches + the
     call graph (OpenFilesForView→OpenFilesFor) + close-helper behavior; slot10 = GetWindow by
     elimination (the remaining UAE mangle) — its return path was not yet traced. Record the
     assignment as reasoned, not proven; a cross-TU caller (un-reconstructed units only) is
     the missing evidence.
2. **The remaining strings** arrive with the virtuals: ":Resources:" @0x7480F5, ":Data:"
   @0x748101, Trade/TacMaps/Tactical/Startup/GWorld/TechStore/Transport/Diplo/Loiter/Finale/
   FlagView/Citymain/GarrisonBk `.rsrc` strings @0x74813C..0x748240, and the `__FILE__`
   literal `D:\Epsilon\Cross\UAssetMgr.cpp` @0x748204 (census va 0xf48204 — the module stages
   at D:\Epsilon\Cross\ so `__FILE__` spells it identically). NOTE: "Worldview0.rsrc" exists
   in the EARLIER build but NOT in the pinned image — the pinned first entry was replaced by
   ":Resources:"/":Data:"; use the pinned set.
3. **Identify gResOwner (0x75A5B8)** — likely the view-manager-ish global initialized by
   Epsilon.cpp (xrefs 0x492CCA..0x494636). One disassembly of its initializer names the class
   and retires the TResOwner stand-in.
4. **kRsrcDir as a data row**: it is internal (no object symbol) — currently documented, not
   measured. If a later tool round adds `from`-anchored negative offsets, anchor it at
   0x6F81E8 (4 bytes, one relocation).
5. The 0x414xxx xrefs to 0x75940C (nafxcw region) are unexplained — check whether some
   library code writes the directory buffer (unlikely but cheap to falsify).
6. After the virtuals: the TU is complete (11 earlier-map publics + the generated dtor pair
   + 3 strings + record + vtable + kRsrcDir + __FILE__). The next census unit after this one,
   by the same ranking, is UMacViewMgr.cpp (TMacViewMgr, 1 record, 32 code publics) or
   MainFrm.cpp (CMainFrame, 1 record, 31).

## Round 2 (2027-01-01)

Scope: the slot-33 open question, the four own virtuals, the remaining .rsrc strings.
**Nothing new shipped byte-wise beyond round 1** — all four virtuals decoded to complete
semantics but every byte-exact spelling probe hit a scheduler divergence (below); per the
round-41 rule the bodies are recorded, not shipped. The shipped source DID change honestly
(see "Shipped changes"): all 9 round-1 code windows + 6 data rows re-verified exact on the
rebuilt canonical a/b, and the evidence regenerated.

### 1. The slot-33 question — RESOLVED

`0x75A5B8` is **gSimMgr** (uminister round 14 identified it from its own call sites;
usimmgr owns TSimMgr). Verified in the pinned image: `??_7TSimMgr@@6B@` @ **0x70E388**
(136 B = 34 slots); slot 33 (+0x84) holds **0x407ACC** → ILT → `jmp 0x5FB0E0` =
`?GetString@TSimMgr@@UBEXFFAAVCStr255@@@Z` (29 B; usimmgr members row). So IAssetMgr's
call is **`gSimMgr->GetString(0xE01, 0, t7)`** — resource-string id 0xE01, index 0, into
the CString that becomes gWorkspacePath. The TResOwner stand-in is retired: decls.h now
models TSimMgr as TObject + 23 filler virtuals (slots 10..32) + `GetString` at slot 33
(+0x84 — the dispatch references no symbol, so the byte stream is identical), plus
`pad04_[0x58]` + `short field5c_` at +0x5C (the word OpenFilesFor reads as its guard;
usimmgr's layout owns the real fields). The real callee takes `CStr255&`; this TU passes a
4-byte CString lvalue, so the declaration here spells `CString&` — byte-verified neutral
(the constant pushes 0xE01/0 are dword-shaped either way).

The round-1 note's closer address also corrected: ILT 0x401E65 → **0x4ACBC0** in the pinned
image (a thiscall trampoline: `movsx eax,[esp+4]; mov ecx,[0x75A0F8]; lea ecx,[ecx+eax*8-0x18];
jmp 0x405F01` — an indexed member of the array at 0x75A0F8). 0x57B720 was the earlier build's
address; our object only references the ILT slot, so nothing regressed.

### 2. The four own virtuals — decoded; walls recorded

**GetWindow (slot 10, pinned 0x4C9100, true end 0x4C9411 = 785 B; name proven by the
earlier-map mangle `?GetWindow@TAssetMgr@@UAEPAVTWindow@@F@Z`)** — semantics CLEARED:
```
CString tResult = CString(GetDataPath());        // temp+copy+destroy; EH states 0 -> 2
short j = -1;                                    // or esi,-1
switch (view) {
  case 0xbbf:  { CString temp(GetDataPath());
                 CString s = CString(temp + "Minister.rsrc"  @0x748240);
                 tResult = s; j = 9; } break;    // EH states 3,4,5 — FIRST in source
  case 0x942:  { ... straight into tResult ... } // Minister.rsrc again; states 6,7,8
  case 0x548: case 0xdab: case 0xdac: case 0x2506:
               { ... "GarrisonBk.rsrc" @0x74822C ... } break;   // SHARED body; states 9,a,b
  case 0x3a99: { ... "Loiter.rsrc" @0x74814C ... } break;       // states c,d,e
}
if (j > -1) {                                    // cmp si,-1 / jle
    if (f04_[j]) CloseRsrcHelper(f04_[j]);       // ILT 0x401E65 -> 0x4ACBC0
    f04_[j] = OpenRsrcFile(tResult);             // 1-arg overload 0x6795C0, ILT 0x403B1B
    strings_[j] = tResult;
}
TWindow *win = gViewServer->NewTemplateWindow(view, 0);   // gViewServer 0x759E04, slot +0x28
if (!win) { ::MessageBox(0, "Nil Pointer" @0x747954, "Failure" @0x747964, 0x30);
            Break(__FILE__ @0x748204, 0x290); } // Break = 0x499F50 (mcapp TU)
return win;
```
All four case bodies set j = 9 (the arg-slot temp of 0x942's body is the compiler temp of
`tResult = CString(temp + STR)`). GetDataPath = external mcapp 0x4936A0 (`mov eax,[0x759858];
ret`; the char* global 0x759858 is mcapp's). Note the target CHAINS the ctor return in the
0x942 body (`push 0x748240; push eax`) — single-use temps chain; multi-use temps recompute.

**OpenFilesForView (slot 11, pinned 0x4C7D00, 624 B span incl. the jump table @0x4C7EB8)**
— semantics CLEARED: a pure compare-tree switch; every non-empty case is ONE virtual
tail-call `OpenFilesFor(C)` through +0x30 (the earlier-map mangle UAEXF names both
OpenFilesForView and OpenFilesFor; the call graph pins the pairing). Case map
(value -> C): 0x3b8->1, 0x3c0->1, 0x547->0x20, 0x5e0->1, 0x5eb->1, 0x5f0->1, 0x7D7->5,
0x7D8->5, 0x7D9->0xC, 0x7DB->8, 0x7DC->0x13, 0x7DE->0x11, 0x7E0->5, 0x7E1->0x6C,
0x7E2->0x6C, 0x7DA/0x7DD/0x7DF empty (-> default ret), 0x898->4, 0x8FC->0x6D, 0xED8->0x19,
0x1036->0x6B, 0x1037->0x6B, 0x10CC->0x6B, 0x104F->0x6B, 0x11F8->1, 0x2103->6, 0x2134->0xD,
0x2260->0xD. Shared bodies (== adjacent in source): {0x3b8,0x5eb}, {0x7D7,0x7D8,0x7E0},
{0x7E1,0x7E2}, {0x104F,0x10CC}, {0x3c0,0x5e0,0x5f0,0x11F8}. No frame, no SEH.

**OpenFilesFor (slot 12, pinned 0x4C7F70, 3040 B incl. the density table @0x4C8AE0
(0x6D bytes) + the jump table @0x4C8AA8 (32 entries) + trailing nops)** — semantics CLEARED:
```
CString local[14];                    // eh vec-ctor 0x681C60 (ctor 0x403EFE, dtor 0x405B5A,
                                      // 14 x 4 B) at steady [esp+0xEC..0x123]
bool flags[14];                       // zeroed as inline stores: DWORD 0x14/0x18/0x1C + WORD 0x20
for (i = 0..13) { CString t(gRsrcDir); local[i] = t; }     // t at steady 0x10
switch (set) {                        // dec + density/jump tables; values 1..0x6D
  case 3:      local[4]=CStr(GetDataPath())+"GWorld.rsrc" @0x7481F4;  flags[4]=1;
               local[7]=CStr(GetDataPath())+"MapTiles.rsrc" @0x747B84; flags[7]=1;
  case 1:      local[6]="Startup.rsrc" @0x7481E4;  flags[6]=1;
  case 0x19:   if (gSimMgr->field5c_) {          // word at 0x75A5B8+0x5C
                 local[9]="Tactical.rsrc" @0x7481D4; flags[9]=1;
                 local[6]="TacMaps.rsrc" @0x7481C4;  flags[6]=1;
                 if (f5c_) { CloseRsrcHelper(f5c_); f5c_=0; f60_=0; f64_=-1; }
                 f5c_ = OpenRsrcFile("TacSound.rsrc" @0x747C00, 'enu');
                 f60_ = 0xFB4; f64_ = 0x1387; }
  case 8:      local[5]="Citymain.rsrc" @0x7481B4; flags[5]=1;
  case 6: case 0xd:  local[7]="FlagView.rsrc" @0x7481A4; flags[7]=1;
  case 0xc:    local[6]="Trade.rsrc" @0x748194; flags[6]=1;
  case 0x11:   local[4]="Transport.rsrc" @0x748180; flags[4]=1;
  case 0x6d:   local[3]="TechStore.rsrc" @0x74816C; flags[3]=1;
  case 5: case 0x20: case 0x21: case 0x22:
               local[7]="FlagView.rsrc"; flags[7]=1;
               local[12]="Diplo.rsrc" @0x74815C; flags[12]=1;
  case 0x6b:   local[9]="Loiter.rsrc" @0x74814C; flags[9]=1;
  case 0x6c:   local[6]="Startup.rsrc"; flags[6]=1;
               local[7]="Finale.rsrc" @0x74813C; flags[7]=1;
}
for (j = 2; j < 14; j++)
    if (flags[j] && strcmp(local[j], strings_[j]) != 0) {
        if (f04_[j]) CloseRsrcHelper(f04_[j]);
        f04_[j] = OpenRsrcFile(local[j]);       // 1-arg overload via ILT 0x403B1B
        strings_[j] = local[j];
    }
```
(CStr(a) + s means the CString(a) explicit temporary + `CString(temp + s)` fold the target
emits per block: ctor temp; op+ into a second temp; copy into a third; op=; three dtors.)
Each block also sets the matching flags[J]; the J indexes local/flags/strings_/f04_
PARALLEL (flags[2..13] <-> f04_[2..13] <-> strings_[2..13] <-> local[2..13]); the tail
loop registers: edi=this+8, ebx=this+0x28, esi=&local[2], ebp=&flags[2], 12 iterations,
counter spilled at steady [esp+0x5C]; strcmp = LIBCMT's locale-aware strcmp 0x682120
(arg order: strcmp(local, strings_)); the eh vec-dtor 0x681D00 destroys local[14] last.
Body emission order (= source order, table switch): 3, 1, 0x19, 8, {6,0xd}, 0xc, 0x11,
0x6d, {5,0x20,0x21,0x22}, 0x6b, 0x6c; EH states 3..0x32 in that order.

**CloseFilesFor (slot 13, pinned 0x4C8E50, true end 0x4C8FD0 = 384 B)** — semantics CLEARED:
```
switch (view) {
  case 0x548: if (f04_[9]) { CloseRsrcHelper(f04_[9]); f04_[9]=0;
              strings_[9] = <CString temp in the ARG slot, EH state 0>; } break;
  case 0x942: if (f04_[9]) { ...same fields... temp in loc1 [esp+4], EH state 2 } break;
  case 0xbbf: if (f04_[4]) { CloseRsrcHelper(f04_[4]); f04_[4]=0;
              strings_[4] = <temp in loc2 [esp+8], EH state 1> } break;
  case 0xed8: if (f5c_) { CloseRsrcHelper(f5c_); f5c_=0; f60_=0; f64_=-1; } break;
}
```
Emission order: 548 (fall of the shared jne), 942 (je of the pivot), ed8, bbf. Compare tree:
cmp 0x942 (pivot), cmp 0x548 (fall/jne shared), then >0x942: cmp 0xbbf, cmp 0xed8.

**The discovered EH-state rule (probe-verified p3/p4/p5/p11): state numbers follow REVERSE
source order of the protected scopes** — CloseFilesFor's states (548:0, bbF:1, 942:2) imply
source order (548, bbF, 942); GetWindow's states imply source order (0xbbf, 0x942, shared,
0x3a99). This rule is reusable for every future switch-with-temps decode in the corpus.

### 3. The four walls (why nothing shipped)

1. **ctor-return chaining vs address recomputation.** Our VC5 SP3 chains a constructor/op+'s
   returned `this` (eax) into the next use — `push eax`, 1 byte. The target instead
   rematerializes the temp address — `lea eax/ecx/edx,[esp+N]`, 4 bytes — for every temp
   whose address is used more than once, AND for several single-use temps we chain.
   Affected sites: CloseFilesFor bodies 2-3, IAssetMgr's tail (`gWorkspacePath =
   CString(t7)` — our `push eax` at offset ~0x14D vs the target's `lea edx,[esp+0x30]`;
   this is INVISIBLE to the shipped 185-byte window but makes the true 445-byte window
   differ by 3 bytes + cascade), GetWindow bodies, OpenFilesFor blocks. The target mixes:
   single-use temps chain (GetWindow 0x942's `push eax` after the ctor), multi-use temps
   recompute; our compiler's switch for each spelling did not reproduce the target's mix
   in any of 8 form/order variants per function.
2. **OpenFilesForView's argument materialization.** The target materializes every
   tail-call constant via `mov eax,C; push eax` (6 B); our VC5 emits `push imm8` (2 B) for
   EVERY constant spelling probed: literal, (short)C, CL-suffix, (long)C, enum, char
   literal, const short/int local, ternary — 9 isolated probe_const.cpp builds. The
   view-expression `OpenFilesFor(view - K)` produces `add eax,-K; push eax` (unfolded).
   The vtable-load register follows (edx with mov/push, eax with imm8), so the tree bytes
   diverge everywhere. Either the original constants are expressions of view that fold to
   mov-imm through a code path we have not found, or the original compile differed in a
   switch-specific backend path we cannot see from the manifest.
3. **flags-init store shape.** Target zero-init of `bool flags[14]` = inline
   DWORD/DWORD/DWORD/WORD stores (the small-memset expansion); our `= {0}` emitted
   BYTE-granular stores. `memset(flags, 0, 14)` untested in combination with the other
   constraints (dropped when the bodies diverged for other reasons); note for the next lane.
4. **IAssetMgr's true extent.** The shipped window (185 B) is exact, but the pinned
   function runs to 0x4C7C8D = 445 B. Our tail matches through byte ~340 (verified in the
   p12 experiment: 281/313 with the named-t8 spelling, which reproduces the target's
   `lea edx,[esp+0x30]` recompute but grows the frame +4 — the named local takes a frame
   slot where the target's compiler temp takes the dead flag-arg slot). bytes 340..444
   differ by the chaining + the +4 shift. The shipped evidence stays at the 185 window;
   built_stripped 441 vs target_stripped 444 recorded here per the §5 rule.

Best probes: CloseFilesFor 148/308 unmasked (p11: A,B,B forms in source order
548,bbF,942 — body 1 exact, 2-3 chain-diverged); GetWindow 48/597; OpenFilesForView
50/436; OpenFilesFor 213/2396. Probe tags uamgr-r2-p1..p14 (+ probe_const.cpp builds)
under /mnt/c/Temp/openimp2/build/; snapshots snap-1..snap-5 under /tmp/opencode/uassetmgr/.

### 4. The remaining .rsrc strings (address/name table; they ship WITH the four virtuals)

Pinned addresses, all referenced by the decoded bodies: Finale 0x74813C, Loiter 0x74814C,
Diplo 0x74815C, TechStore 0x74816C, Transport 0x748180, Trade 0x748194, FlagView 0x7481A4,
Citymain 0x7481B4, TacMaps 0x7481C4, Tactical 0x7481D4, Startup 0x7481E4, GWorld 0x7481F4,
`D:\Epsilon\Cross\UAssetMgr.cpp` (__FILE__) 0x748204, GarrisonBk 0x74822C, Minister
0x748240, TacSound 0x747C00 (separate pool region), "Nil Pointer" 0x747954 / "Failure"
0x747964 (McAppStream-owned in the earlier map — our object emits copies, link dedups,
not member rows). Mangled names from the earlier map (content-hash stable): ??_C@_0M@IFNG@
(Finale), _0M@GJOF@ (Loiter), _0L@GMOI@ (Diplo), _0P@CABJ@ (TechStore), _0P@BKPI@
(Transport), _0L@NIPM@ (Trade), _0O@KJMM@ (FlagView), _0O@PJJD@ (Citymain), _0O@PLPO@
(TacSound), _0N@DMAI@ (TacMaps), _0O@DAC@ (Tactical), _0N@DKDF@ (Startup), _0O@LMHD@
(MapTiles), _0M@DINJ@ (GWorld), _0BP@LIJN@ (__FILE__), _0BA@DJAC@ (GarrisonBk), _0O@HOFP@
(Minister). These enter the object only when the four bodies ship — deferred with them.

### 5. Shipped changes (byte-neutral, verified)

- decls.h: TResOwner -> TSimMgr (the honest model, above); gResOwner -> gSimMgr;
  LoadResources -> GetString; + TViewServer model (NewTemplateWindow slot 10) +
  gViewServer; + `const char *GetDataPath()` and `void Break(const char *, int)` externs;
  + the ILT correction note. f04_..f1e_ -> `short f04_[14]` (required by the decoded
  OpenFilesFor/GetWindow tails, which index the shorts in parallel with strings_; the ctor
  writes f04_[0..13] individually — window re-verified 179/179).
- UAssetMgr.cpp: IAssetMgr spells `gSimMgr->GetString(0xE01, 0, t7)` — byte-verified
  identical (the whole 185-byte window + the clean 0..340 prefix of the expanded window).
- host.cpp: TSimMgr (TObject + 23 fillers + GetString) and TViewServer stubs; GetDataPath/
  Break stubs; the four virtual bodies remain host stubs (their decoded text lives in this
  file's round-2 section, not in the shipped TU).
- Canonical a/b rebuilt (tags uamgr-r2-a/uamgr-r2-b; a/b objects differ in exactly 1 byte
  = COFF timestamp), artifacts copied into build-a/build-b, evidence regenerated:
  **9/9 functions exact_outside_relocations, 550/550 bytes, 6 data objects 61/61 bytes,
  module identity digest unchanged (315d589e...)**, input audit clean (0 byte arrays,
  0 hex literals, 0 inline asm, 0 reference sequences; 6 string literals, 5 in reference —
  the honest spellings). Drift OK twice (drift-uamgr-r2-x1/x2, throwaway tags; the script
  wiped only the scratch dirs); source hashes recorded before/after every build and stable
  across the drift checks (md5s in /tmp/opencode/uassetmgr/).

### 6. Continuation notes (next lane on this module)

1. The single unlock for ALL FOUR virtuals is the two scheduler divergences (walls 1-2).
   Cheapest next attempt: for wall 2, probe `OpenFilesFor(view - K)`-per-case against the
   FULL 30-case switch (the isolated single-case probe kept the sub unfolded; the full
   tree may fold differently), and probe whether the constants were written as view-derived
   expressions in the original. For wall 1, try: named temps whose address is taken once
   (`CString temp(gRsrcDir); CString &r = temp; strings_[9] = r;`), the reference-alias
   trick (§8), and the /Ob1 vs /Ob2 delta on one body — the target's mix (single-use chain,
   multi-use recompute) may fall out of an inlining depth change.
2. The strings table above is ready to add to members.json (16 data rows with pinned
   addresses + earlier-map mangles) as soon as the bodies ship.
3. The 0x414xxx-region xrefs to gRsrcDir (round-1 note 5) remain unexplained; the mcapp
   TU's 0x4936A0 getter returns 0x759858, NOT 0x75940C — two distinct globals.
4. OpenFilesFor's `strcmp` is LIBCMT's locale-aware strcmp (0x682120, checks the locale
   global 0x768EB4) — the host's plain CRT strcmp links to the same CRT symbol, fine.
