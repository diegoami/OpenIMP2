# CDib.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND 1

Unit: **`D:\Epsilon\CDib.cpp`** — the first of the 32 named un-reconstructed census units to be
bootstrapped. Status: **partial** — 9 of 12 round-1 code members exact; 3 members decoded and
semantically clean but scheduling-divergent (continuation notes at the end).

## Why this unit

The census (`.local/evidence/census/REPORT.md`) ranks the named units by runtime-record count.
`DDObject.cpp` and `McQuickdraw.cpp` carry no records and no decode map (McQuickdraw = 122
functions in the earlier-build map, the largest TU; DDObject has zero map publics — nothing to
anchor on). `CDib.cpp` has exactly one runtime record, a fully proven header convention
(`cdib.h`, colink2 — the CObject-rooted layout proven by dibpalette's 16/16, the GetPixelAddress
member proven by wblitmask's 6/6 call sites), and a complete member list in the earlier-build
linker map (56 publics in `CDib.obj`, `.local/evidence/map_symbols_private.jsonl`). It is the
smallest unit with a hard decode map.

## Anchors (all in the pinned image)

1. `?classCDib@CDib@@2UCRuntimeClass@@A` @ **0x747010** (.data, writable — the census record):
   `{name ptr 0x747038 "CDib", size 60, schema 0, create 0x40A1E1, base 0x7187B8 (classCObject),
   next 0}`. Size 60 = the proven cdib.h layout's `0x3C` exactly; schema 0 + the global
   `operator>>` + the *non-const* record mangle (`@@2UCRuntimeClass@@A`) = **IMPLEMENT_SERIAL(CDib,
   CObject, 0)** (DECLARE_SERIAL's `_DECLARE_DYNAMIC` declares the record non-const; the const
   `@@B` flavor is the DYNCREATE one, mcappcommand's TCommand). All census observations fall out
   of this one macro choice.
2. create 0x40A1E1 (ILT) → **CreateObject @ 0x485370**; its inlined ctor stores `??_7CDib@@6B@` =
   **0x6F07B0** and its tail calls Empty (ILT 0x40146f → **0x487650**).
3. vtable slots: GetRuntimeClass **0x485400**, dtor-scaler ??_E/??_G **0x4854f0** (calls the real
   ??1CDib **0x4858C0**), Serialize **0x4874c0**; AssertValid/Dump inherit nafxcw (0x4144b0/0x4144d0).
4. wblitmask's exact Fill (0x67b4d0) calls GetPixelAddress at +65: ILT 0x405C8B → **0x487EA0**.
5. Serialize's calls: Flush (nafxcw) + Write **0x487380** + Read **0x487060** (ILT-resolved).
   Flush identified by the nafxcw const-delta: earlier map `?Flush@CArchive@@QAEXXZ` @0x6a4f9f +
   0xF3A1 = **0x6B4340** (nafxcw.lib is the same static library in both builds; delta verified
   against `??3@YAXPAX@Z` 0x698040+0xF3A1 = 0x6A73E1 = operator delete, used by both Empty and
   the ??_G scaler). The other callers of 0x6B4340 include 0x6B4197 = inside Close
   (0x6a4df3+0xF3A1 = 0x6B4194) — Close calls Flush, consistent.
6. The TU's inter-function gaps match the earlier-build map's member order for the whole
   anchored span (e.g. CreateObject→GetRuntimeClass 144, ??_G→ctor(CSize,int) 48,
   ctor(CSize,int)→copy-ctor 560, copy-ctor→dtor 368, dtor→GetDimensions 112).

## The IMPLEMENT_SERIAL idiom (all macro-generated members)

`IMPLEMENT_SERIAL(CDib, CObject, 0)` emits, in emission order: the `_$E` dynamic-initializer
thunk for `static const AFX_CLASSINIT _init_CDib` (16 bytes: `push &classCDib; mov ecx,&_init;
call AfxClassInit; ret` — pinned @0x485420, the `_init_CDib` object itself at 0x759448 in
.data's zero-init tail), CreateObject (SEH-wrapped `new CDib` with the ctor inlined),
GetRuntimeClass (5 bytes: `mov eax,0x747010; ret`), the AFX_CLASSINIT ctor-COMDAT, the global
`operator>>(CArchive&, CDib*&)` (27 bytes, `ar.ReadObject(RUNTIME_CLASS(CDib))`), and the record.
All five match the pinned image exactly.

## Member table (round 1: 12 code + 4 data)

| # | member | target entry | size | verdict | state |
|---|--------|--------------|------|---------|-------|
| 1 | `_$E118` (dynamic-init thunk) | 0x00485420 | 16 | CLEARED (macro) | **exact** 4/4 |
| 2 | `?CreateObject@CDib@@SGPAVCObject@@XZ` | 0x00485370 | 99 | CLEARED (macro; SEH new + inlined ctor) | **exact** 71/71 |
| 3 | `?GetRuntimeClass@CDib@@UBEPAUCRuntimeClass@@XZ` | 0x00485400 | 5 | CLEARED (macro) | **exact** 1/1 (raw exact) |
| 4 | `??5@YGAAVCArchive@@AAV0@AAPAVCDib@@@Z` | 0x00485440 | 27 | CLEARED (macro) | **exact** 19/19 |
| 5 | `??0CDib@@QAE@XZ` | 0x00485470 | 82 | CLEARED | **exact** 58/58 |
| 6 | `??_GCDib@@UAEPAXI@Z` (also ??_E) | 0x004854f0 | 30 | CLEARED | **exact** 22/22 |
| 7 | `??1CDib@@UAE@XZ` | 0x004858c0 | 67 | CLEARED (`{ Empty(); }`, vtable restore + CObject vtable store — the documented VC5 trivial-dtor-chain collapse) | **exact** 39/39 |
| 8 | `?Serialize@CDib@@UAEXAAVCArchive@@@Z` | 0x004874c0 | 56 | CLEARED (`ar.Flush(); if (ar.IsStoring()) Write(ar.GetFile()); else Read(ar.GetFile());` — the Flush call identified by the nafxcw delta-walk) | **exact** 44/44 |
| 9 | `?Empty@CDib@@QAEXXZ` | 0x00487650 | 190 | CLEARED semantically (see below) | **wall**: 45/166 — VC5 hoists the CloseHandle IAT load to entry; the target loads it lazily inside the mapped-file branch |
| 10 | `?GetPixelAddress@CDib@@QAEPAXHH@Z` | 0x00487ea0 | 113 | CLEARED semantically (see below) | **wall**: 8/113 — same flag discipline (bool setcc+retest reproduced) but VC5 allocates y/this to different registers |
| 11 | `?GetPixelAddress@CDib@@QBEPBXHH@Z` | 0x00487f40 | 110 | CLEARED semantically | **wall**: 10/110 — as above |
| 12 | `?GetDimensions@CDib@@QBE?AVCSize@@XZ` | 0x00485930 | 45 | CLEARED | **exact** 45/45 (also linked-exact) |
| d1 | `?classCDib@CDib@@2UCRuntimeClass@@A` | 0x00747010 | 24 | CLEARED (record: size 60, schema 0; pointer fields are relocations) | data row, linked 21/21 unmasked |
| d2 | `??_7CDib@@6B@` | 0x006f07b0 | 20 | CLEARED (5 slots; AssertValid/Dump inherit nafxcw) | data row (relocations) |
| d3 | zero filler before ??_7CPalette | 0x006f07c4 | 4 | CLEARED | data row |
| d4 | `??_C@_04IIIE@CDib?$AA@` | 0x00747038 | 5 | CLEARED (the content-derived hash IIIE matches the earlier build) | data row |

## Semantic audits (paper-first, then byte-verified)

**CreateObject/ctor** — the inlined copy in CreateObject stores the six fields BEFORE the
vtable store; the standalone COMDAT stores the vtable FIRST. Both contexts fall out of one
spelling: the member-initializer list `CDib::CDib() : bitmap_(0), spare18_(0), spare1c_(0),
spare28_(0), spare34_(0), spare38_(0) { Empty(); }` (init-list stores precede the vptr in the
new-expression; the COMDAT keeps the vptr-first schedule). First spelling tried with body
stores gave vptr-first in both contexts (CreateObject mismatched); the init-list fixed
CreateObject while leaving the COMDAT exact. Fields NOT zeroed by the source order used here
match the target's store order +8,+18,+1c,+28,+34,+38.

**Empty** — full audit: `if (spare28_) { UnmapViewOfFile(spare30_); CloseHandle(spare2c_);
CloseHandle(spare28_); spare28_ = 0; } if (spare18_ == 1) delete info_; else if (spare18_ == 2)
{ GlobalUnlock(spare14_); CloseHandle(spare14_); } if (spare1c_ == 1) delete bits_;
if (spare34_) DeleteObject(spare34_); if (bitmap_) DeleteObject(bitmap_); if (spare38_)
DeleteObject(spare38_);` then the full zero sweep. Imports resolved from .idata:
UnmapViewOfFile (IAT 0x76c22c), CloseHandle (0x76c23c), GlobalUnlock (0x76c240),
DeleteObject (0x76bdf8). The DeleteObject IAT value is loaded once into ebx and called three
times (`ff d3`) in both ours and the target; the zero sweep's store order (source order!)
1c,18,14,10,0c,04,24,20,30,2c,28,08,34,38 was reproduced by writing the statements in exactly
that order. Remaining wall: VC5 hoists OUR CloseHandle IAT load to function entry (its use-set
spans the `spare18_ == 2` branch, where OUR build reuses ebx); the target keeps the load inside
the mapped-file branch and calls CloseHandle DIRECTLY (`ff 15`) in the ==2 branch. The structure,
guards, call forms and sweep are otherwise byte-identical.

**GetPixelAddress (both overloads)** — semantics: bottom-up DIBs (biHeight >= 0) flip the row
(`row = biHeight - row - 1`; the `biHeight > 0 ? : -` abs-ternary keeps the biHeight==0 edge
exact), stride = (biWidth+1)&~1 doubled for 16bpp else (biWidth+3)&~3, address = bits_ +
row*stride + x*pitch. Spelling notes that ARE reproduced: the `bool` flag locals produce the
target's byte-flag discipline (`xor; setcc rL; test rL,rL; je` — cl in the target, and the SAME
register re-zeroed between flip and sixteen), and the `row` local produces the merge structure.
Remaining wall: the target allocates y→ebp with a separate merge register (three callee-saved
pushes) and moves `this` out of ecx at entry (freeing cl for the flag); ours coalesces row into
y's register (two pushes), keeps this in ecx, and uses dl as the flag. Eight spelling variants
tested (param-mutation, ternary-y, int/BOOL/bool flags, h-local, declarations-at-top, /G5) —
all reproduce the flag discipline or fold it; none reproduces the target's exact allocation.

**Serialize** — `ar.Flush()` before the store/load branch is the target's own spelling
(Flush identified two independent ways, see anchors). IsStoring/GetFile are VC5 inline MFC
idioms; Write/Read resolve through the ILT to 0x487380/0x487060 (relocations, masked).

**GetDimensions** — `if (info_ == NULL) return CSize(0, 0); return CSize(info_->biWidth,
info_->biHeight > 0 ? info_->biHeight : -info_->biHeight);` — right-to-left argument evaluation
reproduces the target's height-before-width scheduling; the CSize inline ctors give the two-store
sret sequences.

## Field types (owner knowledge beyond the cdib.h consumer view)

The consumers only prove offsets; the owner's decode proves types: +08 HBITMAP (DeleteObject
target), +0c `unsigned char *bits_` (delete bits_), +10 BITMAPINFOHEADER *info_ (delete info_),
+14 HGLOBAL (GlobalUnlock arg), +18/+1c int allocation flags (1 = heap delete, 2 = mapped
file), +24 int numColors_ (cdib.h-proven name), +28/+2c HANDLE (CloseHandle args), +30 PVOID
(UnmapViewOfFile arg), +34/+38 HBITMAP. All four-byte; sizeof 60 matches the record.

## What the object emits beyond the round's members (expected, harmless)

CObject's inline COMDAT copies (`??1CObject`, `??_GCObject`, `?Serialize@CObject`, `??3CObject`,
`?AssertValid@CObject`, `?Dump@CObject`, `??_7CObject@@6B@`) — address-taken by the CDib
vtable/serial machinery; the earlier build's CDib.obj likewise carried MFC-inline COMDATs
(??_GCPalette, ??1CPalette, ??_GCGdiObject, ??1CGdiObject, ??1CDibSection16,
??1AFX_EXCEPTION_LINK) which arrive with their owning members in later rounds.

## Evidence (build-a and build-b identical; a/b objects differ in exactly 1 byte = COFF timestamp)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Functions: 12; object compared 12, missing 0, raw_exact 1, **exact_outside_relocations 9**,
  bytes_compared 692, bytes_equal 360, relocation_bytes 148.
- Linked (diagnostic): compared 12, exact 1 (GetDimensions, 45 bytes), missing 0.
- Data: 4 rows (record 24, vtable 20, filler 4, string 5); linked unmasked 21/21 equal.
- Artifacts: `.local/evidence/modules/{cdib-a.json,cdib-a-public.json,cdib-b.json,
  cdib-b-public.json,reports-cdib-a/,reports-cdib-b/,input_audit_cdib_private.json,
  input_audit_cdib_public.json}` (input audit: zero copied strings/bytes — pure C++).
- Probe history: cdib-r1-probe1..8 under /mnt/c/Temp/openimp2/build/ (scratch tags only; the
  canonical -a/-b dirs were never touched by scripts that wipe).

## Continuation notes (next lane)

1. **Empty wall**: the target loads `__imp__CloseHandle` lazily inside the mapped-file branch
   and calls it directly (`ff 15`) in the `spare18_ == 2` branch; our TU hoists one ebx load to
   entry serving all three sites. Ideas: force the ==2 branch's call to not share the factoring
   (e.g. a distinct local type at that call site), or find the original's statement order that
   suppresses the hoist. Everything else in Empty is byte-identical.
2. **GetPixelAddress wall**: bool flags reproduce the setcc discipline; the missing piece is the
   register assignment (target: y→ebp, this→edi, row→eax with three pushes; ours coalesces row
   into y). Candidate next probes: read-only y retained past the flip (a second `y`-reading
   expression), flag register forced to cl by moving this out of ecx (a spelling that reads
   members via a copied pointer), or /Gx scheduling flags on a scratch copy (canonical stays
   /O2 /Ob2 — a flag change would need the owner's ruling plus a corpus check).
3. **Next members to decode** (addresses known, bodies not yet audited): ctor(CSize,int)
   0x485520 (376), copy-ctor 0x485750 (286), AttachMapFile 0x485970 (353), CopyToMapFile
   0x485b80 (432), AttachMemory 0x485df0 (209), UsePalette 0x485f50 (79), Draw family
   0x485fc0..0x486940, CDibSection16 dtor ~0x486a40, CreateSection 0x486a40 (65), MakePalette
   0x486ab0 (82), CopyPalette 0x486c00 (50), CopyClut 0x487060? — careful: 0x487060 is READ;
   CopyClut/UseClut/InheritPalette/SetSystemPalette/CreateBitmap/Compress sit between 0x486640
   and 0x487060 — pin them via cross-references before trusting gaps; ComputePaletteSize
   (earlier 80), ComputeMetrics (earlier 208), DetachMapFile (earlier 240), CopyPixels (earlier
   80), LoadResource (earlier 144), DetectEdges (earlier 368), CreateOutline (earlier 480),
   MapColorsToPalette (earlier 1168), FlipVertically (earlier 320), GetPageSize (earlier 304),
   MakeRegionPresent (earlier 48), Preload (earlier 144), StorageWidth (earlier 304),
   PixelPitch (earlier 48) — the tail past 0x488a00 drifts (next TU, DDObject.cpp, follows);
   pin those by cross-reference, not gaps.
4. **The error literals** ("Invalid bitmap file", "Empty bitmap file", "D:\Epsilon\CDib.cpp"
   itself, "Driver can't do compression", "Unable to compress this DIB", "Read error 1",
   "read error 1", "write error", `??_R0PAVCException@@@8`) belong to AttachMapFile/LoadResource/
   Read/Write/Compress — they will arrive with those members; the module must emit
   `D:\Epsilon\CDib.cpp` via `__FILE__` identically (compile.sh already stages at D:\Epsilon).
5. After the walls: co-link convention — this module DEFINES CDib; the shared cdib.h consumers
   (wblitmask, dibpalette, wmovie) must never see this decls.h in one TU (C3 conflict class;
   the canonical cdib.h stays the consumer-side header, this module is the owner-side).

## Round 2

Scope: the next six members in address order (ctor(CSize,int) 0x485520, copy-ctor 0x485750,
AttachMapFile 0x485970, CopyToMapFile 0x485b80, AttachMemory 0x485df0, UsePalette 0x485f50),
plus the two protected helpers their bodies require (ComputePaletteSize, ComputeMetrics) —
eight code members decoded paper-first, then byte-iterated (build tags cdib-r2-a0..a9).

### New anchors pinned this round

- ILTs: ctor(CSize,int) 0x401dde→0x485520; AttachMemory 0x4015af→0x485df0; copy-ctor
  0x40429b→0x485750; CopyToMapFile 0x40444e→0x485b80; AttachMapFile 0x404d86→0x485970;
  UsePalette 0x406c4e→0x485f50; CopyPalette 0x40a137→**0x4866d0** (the call in all three
  attach members; the round-1 continuation note's "0x486c00" was wrong, and with it
  CreateSection 0x486570 / MakePalette 0x486600 per the map-gap chain — the tail past
  Serialize must be pinned by xref, not gaps, exactly as the bootstrap warned).
- **ComputePaletteSize @0x487510 (80 B), ComputeMetrics @0x4875e0 (67 B)** — pinned off the
  verified Serialize anchor (0x4874c0 + map gaps 80/208/112, landing exactly on Empty's
  verified 0x487650). The "ComputeMetrics (earlier 208)" in the round-1 notes was the gap,
  not the function.
- ??_7CObject@@6B@ = **0x7187A4** (nafxcw .rdata delta 0x7158E8 anchored on classCObject
  0x7187B8); ?AfxMessageBox@@YGHPBDII@Z = **0x6bacea** (nafxcw delta 0xF3A1 holds at
  appui.obj — its two publics 0x6bacea/0x6bad0b land on a `call AfxGetApp; …ret 0xc` body
  and a string-loading body respectively, self-consistent).
- IAT calls verified by import-table walk: CreateFileA 0x76c248, GetFileSize 0x76c24c,
  CreateFileMappingA 0x76c244, MapViewOfFile 0x76c16c, GetLastError 0x76c254,
  SelectPalette 0x76bddc, RealizePalette 0x76bf6c (plus round-1's four).
- Foreign app state (host supplies stand-ins; names are ours until the owning unit lands):
  gDibHeightFlip 0x759b5c (`int`; `>0` ⇒ ctor(CSize,int) stores −size.cy, top-down DIBs;
  read/written by an unreconstructed unit at 0x5b56f4/0x5b8c75/0x5c254d), gUsePaletteQuiet
  0x75946c (`int`; while clear, UsePalette's guard reports), Break(file,line) = 0x499f50
  cdecl (the __FILE__/line reporter UsePalette hits at CDib.cpp line 264, `push 0x108;
  push file`) — same family as includeview's `Break` convention.

### New mechanisms (banked)

1. **The ceil-div is a STATEMENT form.** ComputeMetrics's stride = `rowBits/32; if
   (rowBits % 32) ++stride;` — the expression spellings (`(x+31)/32`, `x/32 + (x%32!=0)`)
   compile to add-31 or branchless-and/sbb forms; only the statement form gives the target's
   `shr; test low-byte; je; inc`. It also had to be sequenced `stride *= 4;` BEFORE the
   height term, or the ×4 folds after the product.
2. **ComputeMetrics INCLUDES the palette derivation** — the standalone 67 bytes end with
   `palette_ = info_+1` on both paths; the ctors/attach members get palette_ from the inline
   (no separate statement).
3. **ComputePaletteSize/ComputeMetrics/DetachMapFile are PRIVATE** — the map mangle AAEXH is
   VC5's private-thiscall letter; a `protected:` declaration compiles IAEXH and misses the
   symbol (round-1's decls.h guess corrected; both helpers' standalone COMDATs are now
   measured members, both EXACT).
4. **The copy-ctor's double-vptr shape needs the explicit `: CObject()` AND the full
   member-init-list** — `: CObject()` with body stores got coalesced to one store; the
   init-list spelling keeps ??_7CObject at entry and delays ??_7CDib to just before the
   throwing `new` (the EH escape point), exactly the target's shape.
5. **CDib's error paths report through AfxMessageBox(str)** — the default-arg pushes
   (0,0 = MB_OK,0) are scheduled before the failure branch and are REUSED as
   MapViewOfFile's offset args on the success path (VC5 stack-slot reuse; the callee pops
   12, the caller's epilogue pops absorb the slack with dead registers).

### Semantic audits (all CLEARED on paper, then byte-verified)

- **ctor(CSize,int)**: init-list zeros (+8,+18,+1c,+28,+34,+38) → Empty() → ComputePalette
  (switch on nBitCount: 1/4/8 → 2/16/256, 16/24/32 → explicit 0-arm, in-range default SKIPS
  — table dumped: 7 arms) → `new BYTE[40+4*numColors+cx*cy]` → spare18_=1 → biSize=40,
  biWidth, (gDibHeightFlip>0 ⇒ negate), biHeight, planes=1, bitCount, 4 zero dwords,
  biClrUsed=biClrImportant=numColors_ → ComputeMetrics inline → palette memset (rep stos
  dword+byte) → bits_=0.
- **copy-ctor**: as decoded in the table below; second `spare18_=1` after the header memcpy
  is real (two stores in the target).
- **AttachMapFile**: CreateFile(GENERIC_READ, share=flag!=0, OPEN_EXISTING, NORMAL) →
  GetFileSize (discarded) → CreateFileMapping(PAGE_READONLY, 0,0, NULL) → GetLastError
  (discarded) → NULL ⇒ "Empty bitmap file" → MapViewOfFile(FILE_MAP_READ) → 'BM' word check
  ⇒ "Invalid bitmap file" → Empty() → spare14_=spare18_=0 → info_=view+14 → ComputePalette
  (on biBitCount) → ComputeMetrics → palette_/bits_ → CopyPalette() (result discarded) →
  spare30_/spare28_(hFile)/spare2c_(hMap) → 1.
- **CopyToMapFile**: builds a BITMAPFILEHEADER local ('BM', total=54+4n+spare20_, 0, 0,
  offBits=54+4n) BEFORE CreateFile(CREATE_ALWAYS, RW) → CreateFileMapping(PAGE_READWRITE,
  total) → GetLastError → MapViewOfFile(FILE_MAP_WRITE) → three struct copies (header 14 B;
  info_ header+palette 40+4n; bits_ spare20_) → saves spare20_, Empty(), restores
  spare20_/bits_(view+54+4n)/spare28_(hFile)/spare2c_(hMap), spare1c_=spare18_=0,
  info_=view+14, spare30_=view → ComputePalette → ComputeMetrics → CopyPalette → 1.
- **AttachMemory**: Empty() → spare14_=handle → `spare18_ = flag==0 ? 0 : (handle!=0)+1`
  (1 = free info_, 2 = GlobalUnlock+CloseHandle(handle) — matches Empty's modes) →
  info_=arg0 → ComputePalette → ComputeMetrics → palette_/bits_ → CopyPalette → 1.
  (decls.h param names corrected: (info, flag, handle).)
- **UsePalette**: spare34_==0 ⇒ (if !gUsePaletteQuiet) Break(__FILE__, 264), return 0;
  else SelectPalette(GetSafeHdc, spare34_, flag) (result discarded) and return
  RealizePalette(hdc).

### Before → after (object windows, equal/compared unmasked)

| member | round 1 | round 2 | verdict |
|---|---|---|---|
| 12 round-1 members | 9 exact + 3 walls | **byte-identical to canonical** (drift OK) | unchanged |
| ?UsePalette | — | **59/59 EXACT** | CLEARED, exact |
| ?ComputePaletteSize | — | **72/72 EXACT** | CLEARED, exact |
| ?ComputeMetrics | — | **67/67 EXACT** | CLEARED, exact |
| ?AttachMemory | — | 185/193 | CLEARED semantics; wall: 8 unmasked bytes (bitcount-load idiom in the inlined metrics: xor+movzx vs movzx+copy) |
| ?AttachMapFile | — | 293/301 | CLEARED semantics; wall: same 8-byte class |
| ??0CDib@@QAE@VCSize@@H@Z | — | 254/336 | CLEARED semantics; wall: inlined-metrics eax/ecx register fallout (~1-byte shift through the tail) |
| ??0CDib@@QAE@ABV0@@Z | — | 174/254 | CLEARED semantics (double-vptr reproduced); wall: lea-vs-shl + esi-vs-edx in the inlined metrics (+3 bytes total) |
| ?CopyToMapFile | — | 24/400 | CLEARED semantics; **wall: frame layout** — target `sub 0x1c` with the header in the deep frame slots and no ebp save; ours `sub 0x14`/ebp-save schedule diverges from the prologue on |
| ?Empty | 45/166 | 45/166 (byte-identical) | wall unchanged |
| ?GetPixelAddress ×2 | 10/113, 2/110 | 10/113, 2/110 (byte-identical) | walls unchanged |

Built vs target (linked, built_stripped/target_stripped per §5): length-exact —
CreateObject 95/95, GetRuntimeClass 4/4, ??5 27/27, ctor() 82/82, ??_G 29/29, dtor 67/67,
Serialize 55/55, GetDimensions 44/44, AttachMapFile 352/352, CopyToMapFile 431/431,
AttachMemory 208/208, UsePalette 78/78, ComputePaletteSize 78/78, ComputeMetrics 67/67,
data rows 19/19, 19/19, 4/4. Length-differing — ctor(CSize) 376/375, copy-ctor 286/285
(each +1, the metrics-register fallout); Empty 186/190, GPA 108/112 and 108/109 (the
round-1 wall shapes).

### Canonical round

- members.json: 20 code members + 4 data rows (added the 6 new members; ComputeMetrics
  size 67).
- build-a/build-b rebuilt from the final source via build.sh /O2 /Ob2 (host gained the
  CopyPalette stand-in and the two app globals + Break). build-a/CDib.obj
  md5 f346c3fbfe970f802bae99167188490c, build-b 929af604f436547e706a33682d5482d8; a/b
  differ in exactly 1 byte (COFF timestamp).
- Evidence regenerated for a and b: .local/evidence/modules/cdib-{a,b}.json,
  cdib-{a,b}-public.json, reports-cdib-{a,b}/, input_audit_cdib_{private,public}.json.
  Summary (a): 20 functions compared, **exact_outside_relocations 12**, raw_exact 2
  (GetRuntimeClass, GetDimensions), linked-exact 2 (GetDimensions, ComputeMetrics);
  data 21/21 unmasked equal. Input audit: 0 byte arrays, 0 hex literals, 0 number arrays,
  0 copied reference bytes (2 honest string literals found in the reference = the CDib
  error texts).
- Target sha256 re-verified before the evidence runs. Drift: `hunt_drift.py` OK twice
  (tags cdib-r2-drift-end1/end2); start-of-round drift OK (cdib-r2-drift0). Source md5s
  match the final snapshot.

### Continuation notes (next lane)

1. **CopyToMapFile** is the closest large win left: semantics are fully decoded (above);
   the divergence is the frame schedule — target `sub 0x1c`, no ebp, header built into the
   deep frame slots BEFORE CreateFile, the two size terms computed in the prologue
   (`shl`+`lea 0x36(eax,ecx)` + `add 0x36`), 'BM' word stored at [esp+0x38]. Next probes:
   declare offBits/total as locals in THAT order, or let `header` be filled through a
   pointer typed `BITMAPFILEHEADER *`; the target's stores to [esp+0x32..0x40] with 10
   pushes live suggest the header may be written through a re-based pointer.
2. **The inlined-metrics register fallout** (AttachMapFile −8, AttachMemory −8, ctor −82,
   copy-ctor −80 window bytes): the standalone body is exact, so the residual is purely
   VC5's context allocation (eax/ecx swap, esi-save, lea-vs-shl). Ideas: make `rowBits`
   a member-order read (`biWidth` first) was a no-op; next: try ComputeMetrics with
   `unsigned` declared at the TOP of the function (declarations-at-top bank), or split the
   ternary into an explicit `if (height < 0) height = -height;` on a local.
3. **AfxMessageBox shape**: ours matches at all five sites once the default pushes are
   hoisted — keep an eye on it when Read/Write/Compress land (they share the idiom).
4. CopyPalette 0x4866d0 (50 B), CreateSection 0x486570 (65 B), MakePalette 0x486600 (82 B)
   are now xref-pinned and small — good next-lane targets; DrawTransparent→CDibSection16
   dtor (~0x486530) still needs its own xref pass.
