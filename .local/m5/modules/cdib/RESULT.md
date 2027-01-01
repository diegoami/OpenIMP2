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

## Round 3

Scope executed: the CopyToMapFile frame-schedule residual, then the next seven members after
UsePalette in address order (the const Draw pair, DrawThyself, the 8-int Draw, CreateSection,
MakePalette, CopyPalette), all decoded paper-first and byte-verified. Ten build tags
(cdib-r3-a0..a2, b0..b4, canonical cdib-a/cdib-b).

### CopyToMapFile: 24/400 → 273/400 (the frame wall was a SOURCE-SHAPE fact, not scheduling)

The Round-2 continuation notes guessed "declare offBits/total as locals in THAT order" — the
frame map says the opposite. The target's `sub 0x1c` fits exactly hFile@F-0x1C + hMap@F-0x18 +
view@F-0x14 + header@F-0x10 (4+4+4+16); there are NO size locals. The sizes are inline
expressions evaluated per use, and VC5's total (`lea edx,[eax+ecx*1+0x36]`) is computed before
offBits (`add eax,0x36`), so bfSize's expression precedes bfOffBits's. The deferred header
stores flush at the CreateFile call in statement order, and the statement order that
reproduces the target's flush ('BM' → bfSize → rsv2-slot → rsv1-slot, with the offBits store
forced early by the name-load into eax) is:

    header.bfType = 0x4D42;
    header.bfSize = 54 + numColors_ * 4 + spare20_;
    header.bfOffBits = 54 + numColors_ * 4;
    header.bfReserved2 = 0;
    header.bfReserved1 = 0;

(rsv2 BEFORE rsv1 — byte-driven; semantically identical.) The three memcpy destinations are
plain, and the third destination is a pointer local (`unsigned char *newbits = view + 54 +
4n`) that VC5 spills into the dead `name` param slot across the rep movs and reloads for
`bits_ = newbits` — the target's [F+0x4] round-trip explained without exotic casts. Frame,
all four copies, all five calls, and the tail store order now match; the +1 linked byte
(432 vs 431) is the same inlined-ComputeMetrics bitcount-load idiom the ctors carry
(`xor eax,eax; mov ax,[ebp+0xe]` + `mov ecx,eax` vs `xor ecx,ecx; mov cx,...`). Verdict:
re-CLEARED (semantics unchanged from Round 2's audit; only spellings moved).

### Seven new members, all EXACT (pins corrected — the Round-2 "xref pins" were gap guesses)

| member | entry | size (built/target) | verdict |
|---|---|---|---|
| ?Draw(CDC*,CPoint,CSize) const | 0x485fc0 | 89/89 | **EXACT** 86/86 |
| ?Draw(CPoint,CDC*,CPoint,CSize) const | 0x486040 | 81/81 | **EXACT** 78/78 |
| ?DrawThyself(CDC*,const CPoint&) const | 0x4860c0 | 100/100 | **EXACT** 97/97 |
| ?Draw(CDC*,int×8) | 0x486150 | 75/75 | **EXACT** 72/72 |
| ?CreateSection(CDC*) | 0x486640 | 42/42 | **EXACT** 42/42 |
| ?MakePalette() | 0x4866d0 | 145/145 | **EXACT** 129/129 |
| ?CopyPalette() const | 0x4867a0 | 157/157 | **EXACT** 133/133 |

⚠ **The Round-2 pins "CreateSection 0x486570 (65 B), MakePalette 0x486600 (82 B),
CopyPalette 0x4866d0 (50 B)" are WRONG.** 0x486570..0x4865ff is pure int3 filler (no
function); the real layout, re-pinned by content + this round's ILT xrefs: CreateSection
0x486640 (42 B), MakePalette 0x4866d0 (145 B), CopyPalette 0x4867a0 (157 B), then an int3
gap, then from 0x486870 the MFC inline COMDATs (??_GCPalette/??1CPalette/CGdiObject family
per the map order; first one begins `push esi; mov esi,ecx; call ILT`). The ILT thunks:
0x406fcd→0x485fc0, 0x409a52→0x486040, 0x408d55→0x4860c0, 0x407b3f→0x486150, 0x40a808→
0x4861c0, 0x404052→0x486640, 0x407473→0x486600, 0x40a137→0x4866d0.

⚠ **The attach members call MakePalette, not CopyPalette.** The ILT at the tail of
AttachMapFile/AttachMemory/CopyToMapFile resolves to 0x4866d0, which stores
`CreatePalette(...)` into [this+0x34] — non-const, therefore MakePalette (QAEHXZ, returns 1);
CopyPalette is the const member at 0x4867a0 that builds a `new CPalette` (inlined ctor:
vtable ??_7CPalette=0x6f07c8, m_hObject=0) and returns `Attach(CreatePalette(pl))`. Round 2's
"CopyPalette() (result discarded)" labels are corrected in the source; the three call sites
now spell MakePalette().

### Semantic audits (all CLEARED on paper, then byte-verified)

- **Draw(CDC*,CPoint,CSize)**: `if (info_ == NULL) return 0; StretchDIBits(
  dc->GetSafeHdc(), point.x, point.y, size.cx, size.cy, 0, 0, info_->biWidth,
  abs-ternary(biHeight), bits_, info_, DIB_RGB_COLORS, SRCCOPY); return 1;` — 13 args pushed
  strictly right-to-left; StretchDIBits IAT = 0x76bde0; GetSafeHdc INLINED (no hdc local).
- **Draw(CPoint,CDC*,CPoint,CSize)**: same shape with XSrc/YSrc = point, XDest/YDest =
  point2, and src rect size = dest rect size (cx,cy twice). NOTE: the mangle
  `QBEHVCPoint@@PAVCDC@@0VCSize@@` is FOUR params (the `0` back-reference = CPoint);
  decls.h had three — fixed.
- **DrawThyself**: biHeight loaded once, abs computed TWICE (edi via neg, re-test, eax via
  neg — no CSE on the ternary, only on the biHeight/biWidth loads), biWidth once.
- **Draw(CDC*,int×8)**: `return StretchDIBits(hdc, a1..a8, bits_, info_, 0, SRCCOPY);` —
  pass-through, returns the call's eax; NO info_ null check (unlike the const Draws).
- **CreateSection**: `if (!info_ || bits_) return NULL; hdc = dc ? dc->GetSafeHdc() :
  CreateCompatibleDC(NULL); bitmap_ = CreateDIBSection(hdc, info_, DIB_RGB_COLORS,
  (void**)&bits_, NULL, 0); if (!dc) DeleteDC(hdc); return bitmap_;` — the ppvBits out-param
  is `&this->bits_` (lea ebp,[esi+0xc]). Imports: CreateCompatibleDC 0x76bdf0,
  CreateDIBSection 0x76bde8, DeleteDC 0x76bf70.
- **MakePalette**: `if (numColors_ == 0) return 0; if (spare34_) DeleteObject(spare34_);
  LOGPALETTE *pl = (LOGPALETTE *)new unsigned char[numColors_*4 + 4]; palVersion=0x300;
  palNumEntries=numColors_; fill loop; spare34_ = CreatePalette(pl); delete pl; return 1;`
  spare34_ re-typed HANDLE (it holds an HPALETTE). The RGBQUAD→PALETTEENTRY loop:
  rgbRed→peRed, rgbGreen→peGreen, rgbBlue→peBlue, peFlags=0.
- **CopyPalette**: same prefix, then `CPalette *pal = new CPalette;
  pal->Attach(CreatePalette(pl)); delete pl; return pal;` — when new returns 0 the ctor
  stores are skipped but Attach is still called with ecx=0 (VC5 emits no guard).

### New mechanisms (banked)

1. **The LOGPALETTE fill loop is src-POINTER + dest-INDEX.** `RGBQUAD *rgb = palette_;
   for (i = 0; i < numColors_; i++) { pl->palPalEntry[i].peRed = rgb->rgbRed; ... rgb++; }`
   gives VC5's two-IV shape (dest anchor `lea eax,[ebp+5]` = &palPalEntry[0].peGreen with
   stores [eax-1],[eax],[eax+1],[eax+2]; src anchor ecx with the +4 bump after the FIRST
   load; counter esi reloaded against [this+0x24] every iteration). Pointer-on-both-sides
   anchors at +4 (wrong), index-on-both-sides leaves a scaled recompute (wrong).
2. **GetSafeHdc is inlined into the call when the target's argument leaves evaluate before
   dc** (Draw1: abs(biHeight) then dc/hdc; DrawThyself: biHeight+2×abs then dc/hdc) and is a
   pre-statement local when dc comes first (Draw2, Draw8 — both exact with the local).
3. **CopyToMapFile header assignment order** (type, size, offBits, rsv2, rsv1) — see above;
   deferred stores flush in statement order at the call, the forced store flushes when its
   register is reused (offBits in eax vs the name load).
4. `new CPalette` inlines to `push 8; call ??2; if (eax) {vtable; m_hObject=0}`.

### Before → after (all three numbers)

| member | round 2 | round 3 | linked length built/target |
|---|---|---|---|
| ?CopyToMapFile | 24/400 | **273/400** | 432/431 (+1, metrics idiom) |
| ?Draw(CDC,CPoint,CSize) | — | **EXACT** | 89/89 |
| ?Draw(CPoint,CDC,CPoint,CSize) | — | **EXACT** | 81/81 |
| ?DrawThyself | — | **EXACT** | 100/100 |
| ?Draw(CDC,int×8) | — | **EXACT** | 75/75 |
| ?CreateSection | — | **EXACT** | 42/42 |
| ?MakePalette | — | **EXACT** | 145/145 |
| ?CopyPalette | — | **EXACT** | 157/157 |
| 19 previously-exact members | exact | exact, byte-identical (drift OK) | unchanged |
| Walls: Empty 45/166, GPA 10/113 + 2/110, ctor 254/336, copy-ctor 174/254, AttachMapFile 293/301, AttachMemory 185/193 | unchanged | unchanged | 186/190, 108/112, 108/109, 376/375, 286/285, 352/352, 208/208 |

Object score: **exact_outside_relocations 19/27** (round-2 canonical: 12/20), bytes
2374/3011 equal; data 21/21 unmasked equal.

### Canonical round

- members.json: 27 code members + 4 data rows (added the 7 new; decls.h fixed: Draw #2 has
  two CPoints, DrawTransparent has NINE ints, spare34_ is HANDLE, CreateSection carries the
  (BITMAPINFO*) cast).
- build-a/CDib.obj md5 b7a5f619b59962c6adca1e3364347d54, build-b
  afbe44f19a712db994e6a803f7bededc; a/b differ in exactly 1 byte (COFF timestamp, offset 4).
- Source md5 before AND after both builds: CDib.cpp 81b72676b0ebcdb5874c970cf8e1be7d.
- Evidence regenerated for a and b: .local/evidence/modules/cdib-{a,b}.json,
  cdib-{a,b}-public.json, reports-cdib-{a,b}/ (28 per side), input_audit_cdib_{private,
  public}.json (0 byte arrays, 0 hex literals, 0 number arrays, 0 inline asm; 2 honest
  string literals = the CDib error texts; host.cpp stand-in bodies recorded as such).
- Target sha256 re-verified before the evidence runs. Drift: start cdib-r3-drift0 OK,
  end cdib-r3-drift-end1/end2 OK (throwaway tags; canonical -a/-b untouched by wiping
  scripts).
- The host's CopyPalette stand-in was REMOVED (CDib.obj now defines it; the link would
  duplicate).

### Continuation notes (next lane)

1. **DrawTransparent @0x4861c0 (~864 B, to 0x48651f)** is the big open member in this
   region. Decode notes: SEH frame (push 0xffffffff, scope-table reloc, fs:0 swap), reads
   global 0x759890 (an MFC app/state pointer — host will need a stand-in), constructs a
   client-DC-like object via that global (two ILT calls), CreateCompatibleDC + CreateDIBSection
   (biSize=0x28, biPlanes=1, biBitCount=0x10 built via `rep stos` + word stores), DeleteObject
   + DeleteDC paths. The mangle is (CDC*, int×9) — decls.h already corrected. Budget a full
   lane for it.
2. **??1CDibSection16 is still unpinned** — it is NOT in 0x485fa0..0x486770 (the 0x486600
   slot is MakePalette; the map-gap pin was wrong). Find it by xref from wherever
   CDibSection16 dies (probably among the 0x486870+ MFC COMDATs or past Read).
3. **0x486600 = MakePalette's neighbor slot**: the function at 0x486600 in the image is
   NOTHING (int3) — do not re-pin from the round-2 notes. Current verified span:
   0x486640 CreateSection, 0x4866d0 MakePalette, 0x4867a0 CopyPalette, 0x486870+ MFC
   inline COMDATs.
4. **CopyClut / UseClut / InheritPalette / SetSystemPalette / CreateBitmap / Compress** sit
   between the MFC COMDATs and Read 0x487060 — pin by xref, not gaps (the round-1 warning
   stands; this round proved again that gap chains lie).
5. The inlined-ComputeMetrics bitcount idiom (the +1..+2 byte class) now costs
   CopyToMapFile +1, ctor +1, copy-ctor +1, AttachMapFile/AttachMemory −8 windows; the
   GetPixelAddress allocation wall is unchanged. Both are recorded walls.

## Round 4

Scope executed: (1) the two 8-byte residuals (AttachMemory 185/193, AttachMapFile 293/301)
mapped byte-level and probed — wall confirmed, three probes, no byte moved; (2) the next
address chunk after CopyPalette enumerated and six members decoded paper-first and spelled —
all six EXACT on the first byte iteration (probe tags cdib-r4-a1..a4; canonical cdib-a/cdib-b).

### The two 8-byte residuals: mapped, probed, walled (scheduling-class)

Byte-level map (linked build-a vs pinned target, artifact bytes excluded). In both members
the ONLY non-link bytes that differ are the three instructions of the inlined ComputeMetrics
rowBits multiply — the same idiom class recorded in round 2, now mapped to the byte:

    OURS (both attach members)          TARGET (both attach members)
    mov cx,[eax+0xe]   66 8b 48 0e      mov ecx,[eax+4]    8b 48 04
    mov edx,ecx        8b d1            xor edx,edx        33 d2
    mov ecx,[eax+4]    8b 48 04         mov dx,[eax+0xe]   66 8b 50 0e
    imul ecx,edx       0f af ca         imul ecx,edx       0f af ca

Identical 9 bytes, identical register assignment (ecx = biWidth = imul destination, because
rowBits must be in ecx for `test cl,0x1f`), identical operand order — only the evaluation
order and the zero-extension route differ. The remaining diffs in the linked image are pure
link-layout artifacts (IAT addresses, string addresses, jump-table bases, ILT calls); the
object compare's 8 unmasked bytes are exactly this idiom.

The mechanism: our scheduler keeps the zero-extension tracking fact ("ecx holds a
zero-extended small value") across ComputePaletteSize's inlined switch indirect jump, so
`mov cx,[+0xe]` (3 bytes, no xor) + a 2-byte copy is available and it takes the source-order
schedule (9 bytes). The target loses that fact at the jump and the xor-route is then cheaper
for bitcount-first (10 > 9), so it schedules width-first (9 bytes). A genuine tie under
tracking; our compiler breaks the tie toward the statement, the target toward the reversed
route.

Probes (one at a time, object windows read after each):
1. Operand swap in ComputeMetrics (`biWidth * biBitCount`) — NO byte changed anywhere
   (bytes_equal 2374 unchanged; standalone ComputeMetrics still 67/67). VC5 canonicalizes
   commutative multiply operands before scheduling.
2. Declarations-at-top (`unsigned rowBits; unsigned stride;`) — NO byte changed. The
   round-2 banked probe is exhausted: /O2 normalizes declaration position.
3. Routing the ComputePaletteSize argument through a local (`int bitcount =
   info_->biBitCount;` in AttachMemory) — NO byte changed; the local folds completely.

⇒ WALL (recorded): the inlined-metrics rowBits schedule in the two attach members. It is a
scheduler tie-break unreachable from source spelling; the standalone ComputeMetrics (67/67
exact), the ctor/copy-ctor/CopyToMapFile contexts and both attach members' everything-else
are byte-pinned around it. Do not re-attempt without new scheduling-class knowledge.

### The next chunk: 0x486870..0x486c40 pinned, six members decoded (all EXACT)

Enumeration after CopyPalette (0x4867a0+157 = 0x48683d): int3 0x486840..0x486870, then
functions with clean int3 boundaries; ILT xrefs prove the two scalers (0x405ecf → 0x4868a0,
0x408a6c → 0x486940):

| member | entry | size (target) | verdict |
|---|---|---|---|
| ??_GCPalette@@UAEPAXI@Z (also ??_E) | 0x486870 | 32 | **EXACT** 24/24 |
| ??1CPalette@@UAE@XZ | 0x4868a0 | 80 | **EXACT** 52/52 |
| ??_GCGdiObject@@UAEPAXI@Z (also ??_E) | 0x486910 | 32 | **EXACT** 24/24 |
| ??1CGdiObject@@UAE@XZ | 0x486940 | 80 | **EXACT** 52/52 |
| ?CopyClut@CDib@@QBEPAUtagLOGPALETTE@@XZ | 0x4869b0 | 112 | **EXACT** 108/108 |
| ?UseClut@CDib@@QAEXPAUtagLOGPALETTE@@@Z | 0x486a40 | 80 | **EXACT** 80/80 (also linked-exact, 64/64 stripped) |

These four MFC inline COMDATs arrived in our object with round 3's CopyPalette (the `new
CPalette` references the CPalette ctor/vtable/EH-cleanup family) — they only needed their
target pins and a members.json row; the compiled bodies were already byte-right.

Decode notes (all audited on paper, then byte-verified):

- **The scalers** (`??_G*`): `push esi; mov esi,ecx; call ??1X; test byte[esp+8],1; je +9;
  push esi; call ??3@YAXPAX@Z (operator delete); add esp,4; mov eax,esi; pop esi; ret 4` —
  the standard VC5 deleting-scalar shape; 24 unmasked bytes each.
- **The dtors** (both share ONE collapsed body, differing only in the EH scope-table
  address): /GX frame (push −1, scope-table reloc, fs:0 swap) + a this-box for the cleanup
  handler, then `mov [esi],??_7CGdiObject; state=0; call CGdiObject::DeleteObject;
  mov ecx,[esp+8]; mov [esi],??_7CObject; restore fs:0`. **New anchor: ??_7CGdiObject@@6B@ =
  0x718d84** (proven: its slot 0 is `mov eax,0x718a18; ret` and the record at 0x718a18 reads
  {name 'CGdiObject', size 8, schema 0xFFFF = DECLARE_DYNAMIC, base 0x7187b8 = classCObject}).
  **New anchor: CGdiObject::DeleteObject = 0x6b5f32** (proven: `cmp [ecx+4],0` reads
  m_hObject at +4, dead-path `xor eax,eax; ret`, live path funnels into the only indirect
  `call [0x76bdf8]`-shaped DeleteObject IAT in the image — 0x76bdf8 known since round 1;
  58 direct callers, the first two being these dtors).. VC5 collapses the CPalette vtable
  store in ??1CPalette (dead store — no virtual dispatch reads it), so both dtors store only
  ??_7CGdiObject and restore ??_7CObject; OUR object collapses identically (verified before
  pinning the members).
- **CopyClut** = CopyPalette minus the CPalette wrapper: `if (numColors_ == 0) return NULL;
  LOGPALETTE *pl = (LOGPALETTE *)new unsigned char[numColors_*4 + 4]; palVersion = 0x300;
  palNumEntries = numColors_;` + the banked MakePalette fill loop (src pointer + dest anchor
  lea [reg+5], stores [c−1]=peRed←[edx+2], bump edx first, [c]=peGreen, [c+1]=peBlue,
  [c+2]=peFlags=0 via the zeroed ebx) — then `return pl;` (NOT deleted; the caller owns it).
  The allocation is `lea eax,[eax*4+4]` — one scaled lea for numColors_*4+4. 108/108
  unmasked; the 3 linked diffs are the operator-new rel32.
- **UseClut** = the reverse fill, all FOUR bytes:
  `RGBQUAD *rgb = palette_; for (int i = 0; i < numColors_; i++) { rgb->rgbRed =
  clut->palPalEntry[i].peRed; rgb->rgbGreen = ...peGreen; rgb->rgbBlue = ...peBlue;
  rgb->rgbReserved = ...peFlags; rgb++; }` — guard is the signed `test numColors_; jle`
  (palette_ hoisted above it), dest anchor eax = rgb stepping +4, src anchor edx = clut+5
  with the +4 bump after the FIRST load, counter esi reloaded against [edi+0x24] every
  iteration — the exact inverse of the banked mechanism. Linked-EXACT (no link-dependent
  byte in the whole function).

### Pins recorded for the next lane (content + boundaries, not yet decoded)

0x486ab0 InheritPalette (96 B; null-checks its param first; reads the foreign CDibPalette —
needs that class's layout, owner dibpalette), 0x486b30 SetSystemPalette (160 B; numColors_
guard then CDC work), 0x486c00 CreateBitmap (64 B; `if (spare20_ == 0) return NULL;` then
CreateDIBitmap family), 0x486c50 Compress (832 B; opens `mov eax,[0x759470]` — ANOTHER
app-state global beside gUsePaletteQuiet 0x75946c, host stand-in needed; carries the
"Driver can't do compression"/"Unable to compress this DIB" literals), 0x487060 Read (SEH
frame; already pinned round 1). DrawTransparent 0x4861c0 and ??1CDibSection16 remain the
big open items from round 3's notes.

### Canonical round

- members.json: 33 code members + 4 data rows (added the 6 new; decls.h unchanged —
  CopyClut/UseClut were already declared).
- build-a/CDib.obj md5 3cd297c9223de298ba928aae0830b1c5, build-b
  34b1f80e487192d416f25d7bb2b0fa87; a/b differ in exactly 1 byte (COFF timestamp, offset 4).
- Source md5 before AND after both builds: CDib.cpp bd6d2867b2102ad4c2326249b27203aa,
  decls.h 3ceff70ac6e28f9af711228bd3126788, host.cpp 01765ccefa98fd78484235eac4bb2949.
- Evidence regenerated for a and b: .local/evidence/modules/cdib-{a,b}.json,
  cdib-{a,b}-public.json, reports-cdib-{a,b}/ (37 per side), input_audit_cdib_{private,
  public}.json (0 byte arrays, 0 hex literals, 0 number arrays, 0 inline asm; 2 honest
  string literals = the CDib error texts; host.cpp stand-ins recorded as such).
- Summary (both sides): 33 functions compared, **exact_outside_relocations 25**, raw_exact 3,
  missing 0; bytes 2714/3351 equal, relocation_bytes 480; linked 33 compared, 4 exact
  (GetDimensions, ComputeMetrics, CreateSection, UseClut); data 21/21 unmasked equal.
- Target sha256 re-verified before the evidence runs. Drift: start cdib-r4-drift0 OK,
  after the revert cdib-r4-drift-rev1 OK, end cdib-r4-drift-end1/end2 OK (throwaway tags;
  canonical -a/-b untouched by wiping scripts; the module-local build-a/build-b copies were
  refreshed from the canonical build BEFORE the end drift — hunt_drift compares against
  .local/m5/modules/cdib/build-a/, not the /mnt/c build dirs).
- Built vs target (linked, built_stripped/target_stripped per §5) for the new members:
  ??_GCPalette 29/29, ??1CPalette 70/70, ??_GCGdiObject 29/29, ??1CGdiObject 70/70,
  CopyClut 108/108, UseClut 64/64 — all length-exact.

### Before → after

| metric | round 3 | round 4 |
|---|---|---|
| exact_outside_relocations | 19/27 | **25/33** |
| bytes equal / compared | 2374/3011 | **2714/3351** |
| AttachMemory / AttachMapFile | 185/193, 293/301 | unchanged (wall recorded) |
| Walls: Empty, GetPixelAddress ×2, ctor, copy-ctor, CopyToMapFile | unchanged | unchanged, byte-identical (drift OK) |

### Continuation notes (next lane)

1. The round-2 continuation note "declarations-at-top" is DEAD (probe 2 above) — remove it
   from the probe bank for this idiom; the tie-break wall stands as recorded.
2. CreateBitmap (0x486c00, 64 B) is the cheapest open member: `if (spare20_ == 0) return
   NULL;` + CreateDIBitmap — decode via the CreateDIBitmap/SelectObject IAT pins first.
3. Compress needs a host stand-in for the global at 0x759470 before its body can be spelled;
   identify the global's semantics from the branch that reads it (budget a full lane with
   Read — the SEH members also bring ??1AFX_EXCEPTION_LINK into the object, matching the
   earlier-map tail).
4. InheritPalette is blocked on the foreign CDibPalette layout (dibpalette module, 16/16
   exact) — coordinate with that module's decls before spelling it here.

## Round 5

Scope executed: the Round-4 pins, cheapest first — CreateBitmap 0x486c00, InheritPalette
0x486ab0, SetSystemPalette 0x486b30, Read 0x487060, Compress 0x486c50 — plus the next chunk
after Read (Write 0x487380; the slot after Write is Serialize, already exact). Six members
decoded paper-first and byte-verified; fifteen probe builds (cdib-r5-a0..a9, b0..b4);
canonical cdib-a / cdib-b.

### The six members: three EXACT, three scheduled near-exact

| member | entry | object window (equal/compared) | verdict |
|---|---|---|---|
| ?InheritPalette@CDib@@QAEXPAVCDibPalette@@@Z | 0x486ab0 | **96/96 EXACT** (also linked-exact) | CLEARED, exact |
| ?SetSystemPalette@CDib@@QAEHPAVCDC@@@Z | 0x486b30 | **140/140 EXACT** | CLEARED, exact |
| ?CreateBitmap@CDib@@QAEPAUHBITMAP__@@PAVCDC@@@Z | 0x486c00 | **60/60 EXACT** | CLEARED, exact |
| ?Compress@CDib@@QAEHPAVCDC@@H@Z | 0x486c50 | **696/704** | CLEARED semantics; residual = the RECORDED attach-member wall (tail ComputeMetrics inline) |
| ?Read@CDib@@QAEHPAVCFile@@@Z | 0x487060 | **183/464** | CLEARED semantics; new wall (below) |
| ?Write@CDib@@QAEHPAVCFile@@@Z | 0x487380 | **67/212** | CLEARED semantics; new wall (below) |

Object score: **exact_outside_relocations 28/39** (round 4: 25/33), bytes 3956/5027 equal;
data 21/21 unmasked equal; linked-exact 6 code members (GetDimensions, ComputeMetrics,
CreateSection, UseClut, **InheritPalette**) + 2 data rows; a/b differ in exactly 1 byte.

### Decode notes (all audited on paper, then byte-verified)

- **InheritPalette** (96 B): `spare34_ = palette->GetSafeHandle(); LOGPALETTE *clut =
  palette->m_pLogPalette; RGBQUAD *rgb = palette_;` + the banked UseClut fill loop
  (statement order clut BEFORE rgb — the target loads [ecx+8] before [edi+4]). CDibPalette's
  layout confirmed from the owner module's decls: CPalette contributes vptr+0 and m_hObject
  +4 (the CGdiObject record carries size 8; `new CPalette` allocates 8), m_pLogPalette at
  +8. The decls.h mirror is read-only (owner: dibpalette). The [ecx+8] read is UNGUARDED —
  the source reads m_pLogPalette outside the null-checked GetSafeHandle (target bytes:
  the ternary guards only the +4 load).
- **SetSystemPalette** (160 B): `if (numColors_ != 0) return 0;` (polarity: continues only
  when the DIB has NO palette), hdc = GetSafeHdc, `if (!(GetDeviceCaps(hdc, RASTERCAPS) &
  RC_PALETTE)) return 0;` (0x26 = 38, mask 0x100 → `test ah,1`), `int nColors =
  GetDeviceCaps(hdc, NUMCOLORS);` + `int nSizePal = GetDeviceCaps(hdc, SIZEPALETTE); if
  (nSizePal != 0) nColors = nSizePal;` (THREE GetDeviceCaps calls sharing one hoisted IAT
  load in esi), LOGPALETTE of nColors*4+4 via one `lea [reg*4+4]`, palVersion/palNumEntries
  stores in statement order (the second flushes after the call's arg pushes), **GetSystemPaletteEntries(hdc, 0, nColors, pl->palPalEntry)** fills the
  entries (IAT 0x76be04 — NOT SetDIBColorTable as first guessed from the byte shape),
  spare34_ = CreatePalette(pl), delete pl, return 1.
- **CreateBitmap** (64 B): `if (spare20_ == 0) return NULL; return
  CreateDIBitmap(dc->GetSafeHdc(), info_, CBM_INIT, bits_, (BITMAPINFO *)info_,
  DIB_RGB_COLORS);` — info_ loaded ONCE and pushed twice (eax), the GetSafeHdc null-ternary
  in edx.
- **Compress** (832 B incl. its switch tables, reloc-masked): the global at 0x759470 is an
  int flag whose ONLY reader in .text is Compress's guard (`if (!gCompressQuiet)
  Break(__FILE__, 1128);` — the ILT 0x405222 → 0x499f50 = the UsePalette Break; zero-init
  .data tail; host stand-in gCompressQuiet = 1). Guards: bitCount 4/8 else 0 (16-bit cmps);
  `bitmap_ != 0` else 0. Then `hbm` as if/else (`if (spare20_ == 0) hbm = 0; else hbm =
  CreateDIBitmap(...)` — the else-first fallthrough shape), SelectPalette(hdc, spare34_, 0)
  with a NAMED hdc local (live to the final restore) while the other three GetSafeHdc sites
  re-inline per call. info2 = new unsigned char[nInfo] with nInfo = numColors_*4+40 as a
  NAMED local (kept in esi→ecx→edx across operator new), memcpy inline (rep movsd + tail),
  flag != 0: `int bc = info2->biBitCount;` (zero-extending load, 32-bit cmps) with the
  arm layout produced by the **bc != 4 inversion** (below); GetDIBits size-query; two error
  paths (AfxMessageBox "Unable to compress this DIB" / "Driver can't do compression" +
  DeleteObject(hbm) + delete info2 + SelectPalette restore + return 0); flag == 0:
  biCompression = 0 + the ceil-div STATEMENT form + `stride *= 4;` + the **spare20_-first
  store chain** (below). Tail: newbits = new unsigned char[spare20_], GetDIBits (fill),
  DeleteObject(hbm), Empty(), spare1c_=1, spare18_=1, info_=info2, bits_=newbits,
  ComputePaletteSize inline (switch arms DON'T replicate the tail — code follows),
  ComputeMetrics inline, MakePalette, SelectPalette(hdc, old, 0), return 1.
- **Read** (608 B incl. tables): the MFC TRY/CATCH machinery — `Empty(); TRY { ... }
  CATCH(CException, e) { AfxMessageBox("Read error 1"); return 0; } END_CATCH
  ComputePaletteSize(info_->biBitCount); MakePalette(); return 1;`. New anchors:
  ??0AFX_EXCEPTION_LINK = nafxcw 0x698EAA → **0x6a824b**, AfxTryCleanup = 0x698EE8 →
  **0x6a8289** (stdcall — the link's INLINE dtor `{ AfxTryCleanup(); }` explains the
  `mov [ebp-4],-1; call AfxTryCleanup` on every exit path with no this reload). The link
  sits at ebp-0x1c (m_pLinkPrev +0, m_pException +4; the CATCH macro's first statement
  `_afxExceptionLink.m_pException = e;` is the observed `mov eax,[ebp-0x14]; mov
  [ebp-0x18],eax`), the EH slot for `e` at ebp-0x14, the header at ebp-0x2c. trylevel
  stores -1 → DWORD 0 → BYTE 1 → -1. Body: Read(&header, 14) != 14 → "read error 1"
  (0x747100) + return 0; bfType != 'BM' → "Invalid bitmap file" (0x747040) + return 0;
  `int nHeader = header.bfOffBits - 14;` (NAMED local — kept in ebx across operator new);
  info_ = new...; spare1c_ = 1; spare18_ = 1 (store order +1c then +18, two statements);
  Read(info_, nHeader); ComputeMetrics INLINE (spare20_, palette_ = info_+1); bits_ = new
  unsigned char[spare20_]; Read(bits_, spare20_). The switch arms DO replicate the
  MakePalette+return-1 tail (it is the function tail). The catch handler funclet ends
  `mov eax,<resume>; ret` — the resume point is the shared `return 0` exit (the catch body's
  `return 0`), proving the catch carries its own return.
- **Write** (256 B): header built BEFORE the TRY — `memset(&header, 0,
  sizeof(BITMAPFILEHEADER));` (the 14-byte zeroing is 3 dwords + 1 word; `= {0}` skips
  bfType — rejected), bfType = 0x4D42 (WORD store), bfSize = spare20_ + numColors_*4 + 54,
  bfOffBits = numColors_*4 + 54 (deferred stores flush at the AFX_EXCEPTION_LINK ctor in
  statement order), then `TRY { Write(&header, 14); Write(info_, numColors_*4 + 40);
  Write(bits_, spare20_); } CATCH(CException, e) { AfxMessageBox("write error" /*0x747110*/);
  return 0; } END_CATCH return 1;` — CFile::Write is vtable slot 0x40 (Read 0x3c).

### New mechanisms (banked)

1. **The condition INVERSION flips the arm layout.** `if (bc == 4) X; else if (bc == 8) Y;`
   lays X inline (jne to the else chain); `if (bc != 4) { if (bc == 8) Y; } else { X; }` —
   the same semantics with the != in the outer if — lays X OUT-OF-LINE (je forward), which
   is what the target has. Cracked the last Compress residual (680 → 696/704).
2. **The store-chain unlocks the LEA.** In Compress's flag==0 fallback, `int size = ...;
   spare20_ = size; info2->biSizeImage = size;` kept the ×4 as an in-place shl; spelling
   `spare20_ = stride * (abs-ternary); info2->biSizeImage = spare20_;` produced the target's
   `lea eax,[ecx*4]` + imul height (431 → 680/704). Temp-locals and parenthesization were
   byte-neutral; the LVALUE the product feeds is what the scheduler keys on.
3. **Values live across operator new need named locals.** Read's bfOffBits-14 and Compress's
   numColors_*4+40 reload in our scheduler unless spelled as locals (then they sit in
   callee-saved registers exactly like the target).
4. **The TRY/CATCH body shape** (mechanism 4 above) is the round's new framework idiom;
   Read and Write both reproduce it end to end, including the handler funclet's
   `mov eax,<resume>; ret` and the replicated switch tails.
5. **Per-site GetSafeHdc**: a NAMED local only where a value must survive (Compress's
   SelectPalette pair); every other call site re-inlines the null-ternary fresh.

### Walls (new records)

1. **Read — ComputeMetrics inline rowBits multiply.** Target: `mov 0xe(%ecx),%ax; imul
   0x4(%ecx),%eax` (bitcount in eax, WIDTH AS MEMORY OPERAND). Ours: `mov %eax,%edx; mov
   0x4(%ecx),%eax; imul %edx,%eax` (width materialized, swapped operands) — the SAME shape
   as the exact standalone, so the shared ComputeMetrics body cannot change (67/67 pinned).
   The source operand order is canonicalization-neutral (probe a9 flipped it: byte-identical
   everywhere). THIRD manifestation of the round-4 inlined-metrics wall; 4 bytes + positional
   cascade (~270 bytes of the Read window).
2. **Write — the bfSize/bfOffBits size pair.** Target: `lea edx,[ecx+eax*4+0x36]; lea
   eax,[eax*4+0x36]` (never materializes 4n); ours materializes (`shl; lea scale-1; add`) —
   the CSE tie. Probes: the CopyToMapFile association (b0) and the statement-order swap
   (b1) were byte-identical. 4 bytes + cascade (~140 bytes of the window).
3. **Compress — tail ComputeMetrics inline** (`mov eax,[ebx+4]` width-first with the xor
   route after the inlined ComputePaletteSize switch): the RECORDED attach-member wall, now
   with a third call-site instance. 8 unmasked bytes.
4. The arm-layout tie inside Compress's flag!=0 branch was CRACKED (mechanism 1), not walled.

### Canonical round

- members.json: 39 code members + 4 data rows (added the 6 new). decls.h: CDibPalette
  mirrored (CPalette + m_pLogPalette), gCompressQuiet extern. host.cpp: the Read/Write
  stand-ins REMOVED (CDib.obj now defines them), gCompressQuiet = 1 added.
- build-a/CDib.obj md5 6f3a3af20b0955a6b77b5db690fa5ad2, build-b
  b6e7ab1101ab210ffac8074907a77fe2; a/b differ in exactly 1 byte (COFF timestamp, offset 4).
- Source md5s before AND after both builds: CDib.cpp 78a8c86a8501e771a05298e92a9a411d,
  decls.h 18d84feb0f7fcf8512301c6d4b829c65, host.cpp a05d890b86e41845c1e3409b68d82871.
- Target sha256 re-verified before the evidence runs.
- Evidence regenerated for a and b: cdib-{a,b}.json, cdib-{a,b}-public.json,
  reports-cdib-{a,b}/ (43 per side), input_audit_cdib_{private,public}.json (0 byte arrays,
  0 hex literals, 0 number arrays, 0 inline asm; 8 string literals, all present in the
  reference = the CDib error texts + the shared __FILE__ string; the one empty body is
  host.cpp's Break stand-in, recorded as such).
- Drift: start cdib-r5-drift0 OK, end cdib-r5-drift-end1/end2 OK (throwaway tags; the
  module-local build-a/build-b copies were refreshed from the canonical build first).
- Built vs target (linked, target lengths per §5): InheritPalette linked-EXACT; the six new
  target spans are 96/160/64/832/608/256 (Compress/Read include their switch tables —
  relocation-masked in the object compare; the linked first-differences sit on IAT/string/
  scope-table addresses, expected diagnostics).

### Before → after

| metric | round 4 | round 5 |
|---|---|---|
| exact_outside_relocations | 25/33 | **28/39** |
| bytes equal / compared | 2714/3351 | **3956/5027** |
| InheritPalette / SetSystemPalette / CreateBitmap / Compress / Read / Write | — (pins only) | 96/96 E, 140/140 E, 60/60 E, 696/704, 183/464, 67/212 |
| previously-exact 25 members | exact | exact, byte-identical (drift OK) |
| Walls: Empty, GetPixelAddress ×2, ctor(CSize,int), copy-ctor, CopyToMapFile, AttachMapFile, AttachMemory | unchanged | unchanged (byte-identical) |

### Continuation notes (next lane)

1. The next open region is 0x48770e (after Empty) .. 0x487ea0 (GetPixelAddress): CopyPixels
   (~80), LoadResource (144), DetectEdges (368), CreateOutline (480), MapColorsToPalette
   (1168), FlipVertically (320), Preload (144), StorageWidth (304), PixelPitch (48),
   GetPageSize (304), MakeRegionPresent (48) — pin by xref, not gaps. Cheap next targets:
   PixelPitch, MakeRegionPresent, CopyPixels, Preload, StorageWidth. LoadResource carries
   resource error literals; budget full lanes for DetectEdges/CreateOutline/
   MapColorsToPalette.
2. The two new walls (Read multiply, Write size pair) and the third manifestation in
   Compress join the round-4 inlined-metrics family — do not re-attempt without new
   scheduling-class knowledge. The INVERSION trick (mechanism 1) and the store-chain trick
   (mechanism 2) are banked for other members (DrawTransparent, MapColorsToPalette are the
   likely consumers).
3. DrawTransparent 0x4861c0 (~864 B, SEH, reads global 0x759890) and ??1CDibSection16 are
   still unpinned from round 3.
4. Read/Write bring the TRY/CATCH machinery into the object; the AFX_EXCEPTION_LINK ctor
   comes from nafxcw (no object emission) — verified: no new COMDATs appeared beyond the
   expected.
