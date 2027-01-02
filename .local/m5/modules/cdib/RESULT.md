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

## Round 6

Scope executed: the round-5 "cheap pins" — which the target's actual layout moved — plus the
opens that proved cheap. Seven members decoded paper-first and byte-verified across seven
probe builds (cdib-r6-a0..a6); canonical cdib-a / cdib-b.

### The round-5 region note was wrong twice; here is the real map

The round-5 continuation note priced the region from the earlier-build map's GAP numbers
("CopyPixels (~80), LoadResource (144), ..."). Reality (all pinned this round by ILT xrefs,
call-site scans and the earlier-map gap chain):

- **0x48770e–0x487ea0 contains only**: DetachMapFile (0x487740, 49 B), CopyPixels
  (0x487790, body to 0x487d22 ≈ 1419 B — the "(earlier 80)" was the gap, not the body),
  then a 368-byte int3 gap to 0x487e9f. PixelPitch/MakeRegionPresent/Preload are NOT there.
- **The real tail** (this build): LoadResource 0x487fd0, DetectEdges 0x488140,
  CreateOutline 0x488320, MapColorsToPalette 0x4887b0, FlipVertically 0x4888f0,
  GetPageSize 0x488a20, MakeRegionPresent 0x488a50, Preload 0x488ae0, TU `$E` stubs
  0x488b80–0x488c06 (zero-init CSize/CRect-like static aggregates of this TU — the
  `_init_CDib`-at-0x759448 precedent), GetHeight 0x488c20, StorageWidth 0x488c40,
  PixelPitch 0x488c70, one more `$E` stub 0x488ce0. Gap chain vs the earlier map:
  FlipVertically→GetPageSize→MakeRegionPresent→Preload = 304/48/144 bytes — EXACT matches.
- **??1CDibSection16 = 0x486600** (round 3's "the image is NOTHING (int3)" is WRONG — a
  real 33-byte function sits there: `if ([this+0x28]) DeleteObject([this+0x28]);
  [this+0x28]=0; [this+0x2c]=0;` — no vtable stores, no base-dtor call, so CDibSection16 is
  a STANDALONE class in CDib.cpp, its +0x28 the CreateDIBSection HBITMAP). The
  ??1CDibSection16→CreateSection gap = 64 bytes = 0x486600→0x486640, matching the earlier
  map exactly. Still blocked on the class layout (the DrawTransparent lane).
- **??1AFX_EXCEPTION_LINK = 0x487360**: a 5-byte COMDAT (`jmp AfxTryCleanup`, nafxcw
  0x6a8289) that the target's CDib.obj emits and ours does not (our Read/Write inline the
  dtor call). It arrives with the first member that references it out-of-line (DrawTransparent's
  SEH). Not in members.json.
- **Dead ILT thunks are normal here**: DetachMapFile, MapColorsToPalette, GetPageSize and
  MakeRegionPresent have thunks with ZERO call sites in the whole image — VC5 emits an ILT
  entry per external symbol regardless. Their pins rest on the exact gap chain, not callers.

### Naming evidence (recorded because the map's `i` rows mislead)

`?StorageWidth@CDib@@QBEHXZ` and `?PixelPitch@CDib@@QBEHXZ` are CDib.obj rows in the
earlier map (local/`i` class), and the build's tail pair (0x488c40, 0x488c70) sits exactly
48 bytes apart like StorageWidth→PixelPitch (48) there. Semantics seal it:
StorageWidth = the padded row width (`sixteen ? (w+1)&~1 : (w+3)&~3` — GetPixelAddress's
own width term, called by DrawTransparent ×2, CopyPixels ×12 and ~38 external sites in
0x5b5xxx/0x5f0xxx/0x625xxx TUs); PixelPitch = ±StorageWidth by height sign (the signed row
stride, used only by CopyPixels). `?BytePitch@CDib@@QBEHXZ` appears ONLY as an
`i UTacViews.obj` row — a CDib member DEFINED in another TU (like BytePitch, out-of-TU
definitions exist in this codebase), not our tail. The 13-byte abs(biHeight) helper
(0x488c20, called once by DrawTransparent at 0x486411 for `row = H - y - 1`) has NO earlier-map
row — it was inlined away there — and is spelled here as private `GetHeight` (PROVISIONAL
name; only the bytes are pinned, flagged in decls.h).

### The volatile discovery (banked mechanism 1)

The earlier map's `?MakeRegionPresent@@YAXPCEH@Z` is NOT const: VC5 mangles const with `B`
(AttachMapFile's `PBD` = const char*), so `PC` = **volatile** — the signature is
`void MakeRegionPresent(volatile unsigned char *p, int flag)`. That volatility is load-bearing:
the target's page-touch loop performs a DEAD look-back load (`mov dl,[edx]; mov dl,[eax]`
into the same byte) and VC5 only keeps it because the reads are volatile. Same mechanism in
Preload: spelled with plain `bits_`, our compiler **deleted the entire loop** (dead loads,
no stores); with a `volatile unsigned char *vb` local the loop returns byte-for-byte.
The input audit stays clean — volatility is a type, not a byte trick.

### The seven members (all length-exact per §5: built_stripped == target)

| member | entry | object window | verdict |
|---|---|---|---|
| ?DetachMapFile@CDib@@AAEXXZ | 0x487740 | **41/41 EXACT** (2 relocs; linked firstdiff 17 = IAT bytes only) | CLEARED, exact |
| ?GetHeight@CDib@@ABEHXZ (provisional name) | 0x488c20 | **13/13 EXACT, linked-EXACT** | CLEARED, exact |
| ?StorageWidth@CDib@@QBEHXZ | 0x488c40 | **30/30 EXACT, linked-EXACT** | CLEARED, exact |
| ?PixelPitch@CDib@@QBEHXZ | 0x488c70 | **72/75** | CLEARED semantics; new tie wall (below) |
| ?Preload@CDib@@QAEXXZ | 0x488ae0 | **83/92** | CLEARED semantics; new tie wall (below) |
| ?GetPageSize@@YAKXZ | 0x488a20 | **17/17 EXACT** (1 reloc; free __cdecl fn) | CLEARED, exact |
| ?MakeRegionPresent@@YAXPCEH@Z | 0x488a50 | **67/89** | CLEARED semantics; new tie wall (below) |

Semantic audits (all CLEARED on paper, then byte-verified):

- **DetachMapFile** (49 B): `if (spare28_) { UnmapViewOfFile(spare30_);
  CloseHandle(spare2c_); CloseHandle(spare28_); spare28_ = 0; }` — Empty's mapped-file
  release WITHOUT the zero sweep (only spare28_ zeroed; spare2c_/spare30_ left stale). The
  CloseHandle IAT loads once into edi inside the branch and is called twice via `call edi`
  — the Empty-ebx factoring, with the load lazily inside the branch (what Empty's wall
  needs! see continuation notes).
- **GetHeight** (13 B): `return info_->biHeight > 0 ? info_->biHeight : -info_->biHeight;`
  — test/jg/neg, no CSE (DrawThyself idiom).
- **StorageWidth** (30 B): the bool-flag shape (`xor ecx; sete cl; test cl,cl; je`) with
  info_ loaded once into eax and the width load (`mov eax,[eax+4]`) sitting between the cmp
  and the sete, overwriting info_.
- **PixelPitch** (75 B): `bool flip = biHeight >= 0;` (setge cl) with the sixteen test
  RECOMPUTED in each arm (no CSE, DrawThyself class), neg only in the flip arm, the flip
  arm inline and the non-flip arm at the je target.
- **GetPageSize** (21 B): `SYSTEM_INFO info; GetSystemInfo(&info); return
  info.dwPageSize;` — sub 0x24 frame, IAT 0x76c220 = GetSystemInfo (resolved via the
  .idata walk; earlier rounds' IAT-delta map did not cover it). `YAK` = __cdecl.
- **MakeRegionPresent** (109 B) / **Preload** (112 B): shared shape — TU statics
  `pageSize_` (0x747028) and `pageSize16_` (0x74702c) each initialized to the source's own
  −666 sentinel; the lazy-init block (GetSystemInfo; cache dwPageSize and dwPageSize*16) is
  INLINED IN BOTH (two copies, spelled inline here too); then
  `off = (pageSize + base − 1 & ~(pageSize − 1)) − base + pageSize16` and a do-while that
  touches each page with the dead 16-page look-back volatile load. Preload's base = bits_
  (+0xc), size = spare20_ (+0x20), read into ebx/ebp as the FIRST statements.

### New mechanisms (banked)

1. **The merged-`int w` local cracks the bool-flag register.** StorageWidth spelled with
   direct returns put the flag in AL (info_ stayed in ecx); spelling `bool sixteen = ...;
   int w; if (sixteen) w = ...; else w = ...; return w;` put the flag in CL and moved the
   width load between cmp and sete — EXACT. (PixelPitch's arms and Preload/MRP loops
   already use the merged-local form.)
2. **Entry member loads = first statements.** Preload's `volatile unsigned char *vb =
   bits_; unsigned size = spare20_;` as the first two statements reproduce the target's
   interleaved prologue (push ebx; mov ebx,[ecx+0xc]; push ebp; mov ebp,[ecx+0x20]; …)
   and free ecx by entry — with the reads AFTER the init block, ours copied `this` to ebx
   instead and the whole loop regressed to anchor form.
3. **The back-offset local restores the base-form loop.** `unsigned back = off -
   pageSize16; c = p[back]; c = p[off];` in MakeRegionPresent gives the target's
   recompute-per-iteration loop (16 bytes, cost-equal); without it ours strength-reduces
   to an anchor-advance loop (18 bytes).
4. **VC5 mangles volatile as `PC`, const as `PB`** — check a PCE param against PBD
   precedents before trusting a transcription.
5. **Dead ILT thunks exist** (no callers in the image); a thunk is not evidence of callers.

### Walls (new records — all allocation/scheduling ties, semantics exact)

1. **PixelPitch 72/75**: the flip arm's sixteen flag lands in DL in the target
   (`33 d2 / 0f 94 c2 / 84 d2`) and in CL in ours (`33 c9 / 0f 94 c1 / 84 c9`) — 3 bytes;
   the non-flip arm, the flag layout, the neg placement and everything else are exact.
   GetPixelAddress allocation-wall class.
2. **Preload 83/92**: the init-block store schedule — ours flushes the `pageSize_` store
   before the ×4 shl (`89 35 …; c1 e7 04`), the target computes the shl first then stores
   both (`c1 e7 04; 89 35 …; 89 3d…`) — 5 bytes; three statement orders probed (locals
   first, ps16-first, statics-direct) and all canonicalize to ours; plus one lea modrm byte
   (`8d 44 1e` [esi+ebx] vs `8d 44 33` [ebx+esi]). Everything else byte-exact including the
   whole loop and epilogue.
3. **MakeRegionPresent 67/89**: the esi/edi pair assignment is globally swapped — the
   entry sentinel read lands in esi BEFORE `push edi` in ours and in edi after all three
   pushes in the target, and the same swap shows in the loop (`2b d6`/`03 c7` vs
   `2b d7`/`03 c6`) and the init dance (ours shls the copy, the target shls the load
   register in place) — plus the loop's cost-equal back-form (`lea edx,[eax+ecx]` vs
   `mov edx,eax`, both 16-byte loops). The `back`-local spelling bought the loop form (+9);
   the pair assignment itself is not reachable from the spellings probed.

### Before → after (the three numbers)

| metric | round 5 | round 6 |
|---|---|---|
| exact_outside_relocations | 28/39 | **32/46** (4 new exact members; 7 members added) |
| bytes equal / compared | 3956/5027 | **4279/5384** |
| data rows | 21/21 | **29/29** (added pageSize_ + pageSize16_, each 4 B, −666) |
| linked-exact | 5 code + 2 data | **7 code (incl. GetHeight, StorageWidth linked-EXACT) + 4 data** |
| gaps | — | 4/5 exact, 101 bytes |
| Walls: Empty, GetPixelAddress ×2, ctor(CSize,int), copy-ctor, AttachMapFile, AttachMemory, CopyToMapFile, Compress, Read, Write | unchanged | unchanged, byte-identical (windows re-verified from the fresh evidence: 45/166, 10/113, 2/110, 254/336, 174/254, 293/301, 185/193, 273/400, 696/704, 183/464, 67/212) |

### Canonical round

- members.json: 46 code members + 6 data rows (added the 7 new code members and the two
  −666 TU statics). decls.h: private `GetHeight()` added (provisional name flagged);
  MakeRegionPresent corrected to `volatile unsigned char *p` (mangle PBEH → PCEH,
  matching the earlier map). host.cpp unchanged.
- build-a/CDib.obj md5 c65055402623e93a1ebad3b4665ef040, build-b
  5c4d7f74aabb56ab3d2311dfb7958a61; a/b differ in exactly 1 byte (COFF timestamp, cmp
  offset 5).
- Source md5s before AND after both builds: CDib.cpp 5131ad11dfaf4bd5eebf7d2eab1f0d3d,
  decls.h 413cd7c6daf0bd7ff80a3d3e0ce1dc55, host.cpp a05d890b86e41845c1e3409b68d82871.
- Target sha256 re-verified before and after the evidence runs
  (63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279).
- Evidence regenerated for a and b: cdib-{a,b}.json, cdib-{a,b}-public.json,
  reports-cdib-{a,b}/ (52 per side), input_audit_cdib_{private,public}.json (0 byte
  arrays, 0 hex literals, 0 number arrays, 0 inline asm; 8 string literals all present in
  the reference; the one empty body is host.cpp's Break stand-in, recorded as such).
- Drift: start cdib-r6-drift0 OK, end cdib-r6-drift-end1/end2 OK (throwaway tags; the
  module-local build-a/build-b were refreshed from the canonical build before the end
  drift). Probe tags cdib-r6-a0..a6 under /mnt/c/Temp/openimp2/build/.
- Built vs target (linked, built_stripped/target_stripped per §5) for the new members:
  DetachMapFile 49/49, GetHeight 13/13, StorageWidth 30/30, PixelPitch 75/75, Preload
  112/112, GetPageSize 21/21, MakeRegionPresent 109/109 — all length-exact.

### Continuation notes (next lane)

1. **CopyPixels (0x487790, ~1419 B) is a full lane**, not a cheap pin. Structural decode
   (from this round, for the next lane): rect clip (`if (xSrc<0) {x−=xSrc; width+=xSrc;
   xSrc=0;}` and the y pair), width/height zero guards, this=SOURCE (address computed
   inline from x,y with the flip row math and StorageWidth/PixelPitch), dib=DEST (its
   address via dib.GetPixelAddress(xSrc,ySrc) CONST overload — the param is `const`/gets
   the const GPA through ILT 0x404dd1), row advances = ±PixelPitch-shaped
   (flip?−:+(sixteen?2×StorageWidth:StorageWidth2) — note the non-16 case calls 0x405e66
   → PixelPitch, the 16 case doubles StorageWidth), fast path when bitCounts equal AND
   rop==−1 (rep movsd+movsb per row), else per-pixel paths: 16→16 key check `(pix &
   0x7fff) == 0x7c1f` (a HARD-CODED transparent color, rop only used for the −1 test and
   the byte key & 0xff), 8→8 key skip, 8→16 via a 256-entry table at **0x752fd8** (.data —
   needs a data row + host stand-in or a data member row). Budget a full lane; the table
   may be written by a static initializer ($E) of this TU — check the 0x488b80 stub group.
2. **DrawTransparent (0x4861c0, ~864 B) + ??1CDibSection16 (0x486600 — PINNED THIS ROUND,
   33 B) are one lane**: the standalone CDibSection16 class's layout is only visible
   through DrawTransparent (SEH frame, global 0x759890, CreateCompatibleDC +
   CreateDIBSection, calls GetHeight 0x486411 and StorageWidth 0x486356/0x486421). When it
   lands it brings ??1AFX_EXCEPTION_LINK (0x487360, the 5-byte jmp COMDAT).
3. **Empty's wall may crack with DetachMapFile's shape**: Empty's residual is exactly the
   hoisted ebx CloseHandle load; DetachMapFile (exact) loads edi INSIDE the branch and
   calls `call edi` twice. Compare the two TU contexts — the difference may be that
   DetachMapFile's branch is the whole function (no post-branch code to span). Worth one
   probe round before calling Empty permanent.
4. LoadResource (0x487fd0, FindResourceA/LoadResource/GlobalFree IATs at 0x76c230/34/38)
   and DetectEdges (0x488140) are the next mid-size members; CreateOutline (0x488320),
   MapColorsToPalette (0x4887b0), FlipVertically (0x4888f0) after them. All have external
   call sites (0x49325f/0x4932c5/0x489f5f+0x4aba5b/0x549f7a) that pin their names.
5. The 3 new tie walls join the recorded tie family — do not re-attempt without new
   scheduling-class knowledge. The merged-`int w` mechanism (1) and the entry-loads
   mechanism (2) are the new crackers to try FIRST on any new member with bool flags.

## Round 7

Scope executed: the REAL tail after Round 6's map correction — LoadResource (0x487fd0),
DetectEdges (0x488140), MapColorsToPalette (0x4887b0), FlipVertically (0x4888f0) — decoded
paper-first and byte-iterated across five probe builds (cdib-r7-a0..a4); canonical cdib-a /
cdib-b. CopyPixels (0x487790) and CreateOutline (0x488320) were NOT ground this round —
budget went to the tail; both carry full continuation notes below.

⚠ **Workspace lesson: `dis_range.py` writes a FIXED `_chunk.bin` — two parallel
invocations clobber each other and a dump can silently contain the OTHER address's bytes.**
Round 7 initially "decoded" FlipVertically as a byte-clone of DetectEdges because of this.
Run disassemblies sequentially (or give the chunk a unique name) and re-verify any dump that
shares a workspace with another job.

### LoadResource — EXACT (232/232, the 33rd exact member)

| member | entry | object window | verdict |
|---|---|---|---|
| ?LoadResource@CDib@@QAEHPBDPAUHINSTANCE__@@@Z | 0x487fd0 | **232/232 EXACT** (13 relocs; built_stripped 284 == target 284) | CLEARED, exact |
| ?DetectEdges@CDib@@QAEHXZ | 0x488140 | 75/368 | CLEARED semantics; wall (below) |
| ?MapColorsToPalette@CDib@@QAEHPAVCPalette@@@Z | 0x4887b0 | 100/300 | CLEARED semantics; wall (below) |
| ?FlipVertically@CDib@@QAEXXZ | 0x4888f0 | 106/220 | CLEARED semantics; wall (below) |

Semantic audits (all CLEARED on paper, then byte-verified):

- **LoadResource** (222-byte body + its own ComputePaletteSize switch/index tables at
  0x4880b0/0x4880cc, content extent 284): `HRSRC hrsrc = FindResourceA(instance, name,
  RT_BITMAP /* push 2 */); if (hrsrc == NULL) return 0; HGLOBAL hGlb =
  LoadResource(instance, hrsrc); Empty(); spare14_ = 0; spare18_ = 0; info_ =
  (BITMAPINFOHEADER *)hGlb; ComputePaletteSize(info_->biBitCount); ComputeMetrics(); bits_ =
  (unsigned char *)(palette_ + numColors_); MakePalette(); return 1;` — **NO error literals,
  NO 'BM' check, NO GlobalFree/GlobalLock** (the round-1 continuation-note guess is dead:
  FindResourceA failure returns 0 silently; the RT_BITMAP resource is used pre-locked,
  info_ pointing straight at the resource memory). The IATs are FindResourceA 0x76c230 /
  LoadResource 0x76c234 (verified by the .idata walk). The entry shape is the attach-member
  family (name into eax as the first statement, `mov esi,ecx` between the pushes, Empty
  called with the LoadResource return saved to edi first, `xor eax,eax` hoisted right after
  Empty for the `mov ax,[edi+0xe]` bitcount route, stores +14/+18/+10, then the inlined
  ComputePaletteSize with the guard `if (info_ && biClrUsed)` AFTER the argument read — the
  argument dereference happens unguarded, faulting on info_==0 exactly like the source), and
  the tail is AttachMapFile's (palette_ = info_+1, `lea edx,[eax+ecx*4]`, MakePalette,
  `pop edi; mov eax,1; pop esi; ret 8`). **The inlined ComputeMetrics here reproduced
  BYTE-FOR-BYTE** (`mov eax,[edi+4]; xor edx,edx; mov dx,[edi+0xe]; imul eax,edx` — the
  xor-route width-first form that is the recorded attach-member wall): so the
  round-4/5 wall is CONTEXT-SPECIFIC to the attach members' schedules, not universal —
  a fresh inlining site can compile clean.
- **DetectEdges** (376 B): 1-bpp only (`if (info_->biBitCount != 1) return 0;`); stride =
  `(info_->biWidth + 31) / 32 * 4` as the SIGNED-division idiom (`add 0x1f; cdq; and
  edx,0x1f; add; sar 5; shl 2` — the EXPRESSION form, not the ComputeMetrics statement
  form); `int size = stride * abs-ternary(biHeight)`; `buf = new unsigned char[size]` (??2);
  `memset(buf, 0, spare20_)` — the count is the MEMBER, not size (original overrun risk
  reproduced); then per byte x over the whole image, into the zeroed output: `if (x - stride
  >= 0) buf[x] |= bits[x-stride] & ~bits[x];` (up), `if (x + stride < size) buf[x] |=
  bits[x+stride] & ~bits[x];` (down), `buf[x] |= (bits[x] << 1) & ~bits[x];`,
  `if (x / stride == (x - 1) / stride) buf[x] |= (bits[x-1] << 7) & ~bits[x];`,
  `buf[x] |= (bits[x] >> 1) & ~bits[x];`,
  `if (x / stride == (x + 1) / stride) buf[x] |= (bits[x+1] >> 7) & ~bits[x];` — six
  fresh `~bits[x]` derivations per iteration (no CSE on the NOT, DrawThyself class), the
  row-check divisions as REAL `cdq/idiv` against the stride in ebp, `delete buf; return 1`.
  Target register plan: stride→ebp, size→ebx/L0, buf→L2 (esi = buf − bits_ anchor),
  bits_→edx/L1, x→edi, walking p→ecx (`inc ecx`), `1 - bits_` precomputed→L4, `x + 1`→L5.
- **MapColorsToPalette** (308 B): frame `sub 0x504` = this(4) + `unsigned char map[256]` +
  `PALETTEENTRY pe[256]`; loop 1 fills `map[i] = (unsigned char)GetNearestPaletteIndex(
  palette->m_hObject, RGB(rgb->rgbRed, rgb->rgbGreen, rgb->rgbBlue))` — the hPal member read
  INSIDE the loop ([ebp+4] per iteration, no local, no GetSafeHandle ternary), the IAT value
  hoisted into ebx at entry, palette_ walked by esi, i in edi, map[i] as `[esp+edi+0x14]`;
  then the ONE-statement fix `map[0xfd] = 0xfd;`; then StorageWidth inlined (the flag/sete
  discipline) × abs-ternary(biHeight) = size; `for (int k = size; k != 0; k--) *p++ =
  map[*p];` (the target's `xor edx,edx; mov dl,[ecx]; inc ecx; dec eax; mov dl,
  [esp+edx+0x14]; mov [ecx-1],dl; jne`); `GetPaletteEntries(palette->m_hObject, 0, 256,
  pe)`; loop 3 writes back THREE bytes of each RGBQUAD (rgbReserved left as-is):
  `dst->rgbRed = pe[j].peRed; dst->rgbGreen = pe[j].peGreen; dst->rgbBlue = pe[j].peBlue;`
  with dst walking +4 and the src anchored at &pe[0].peGreen ([ecx-1] peRed first, ecx += 4,
  [ecx-4] peGreen, [ecx-3] peBlue — the MakePalette fill-loop mechanism inverted, minus the
  fourth store); tail `info_->biClrUsed = 256; return 1`. IATs verified: GetPaletteEntries
  0x76be08, GetNearestPaletteIndex 0x76be0c.
- **FlipVertically** (228 B): `unsigned short bitcount = info_->biBitCount;` (held 16-bit in
  si with on-use zero-extension — the `/8` compiles as `and 0xffff; shr 3`, NOT the signed
  cltd form; `int bitcount` gives the cltd form and was rejected); `unsigned rowbytes =
  StorageWidth() * bytespp` (bytespp as a named local — without it the zero-ext and the shr
  separate and the fold lands 8 bytes late); `rowbuf = malloc(rowbytes)` — CRT malloc/free
  DIRECT (`call 0x682050`/`0x681fe0`, not operator new — verified against the target's
  MakePalette which uses ??2 0x6a73a5 for `new unsigned char[]`); `bottom = bits_; top =
  bits_ + abs-ternary(biHeight) * rowbytes - rowbytes;` (the abs-ternary written TWICE —
  neg on the ebp copy for top, re-derivation from the raw height in eax for the count);
  `for (i = |height|/2; i != 0; i--)` with three inline-rep-movs `memcpy(rowbuf, bottom, ·);
  memcpy(bottom, top, ·); memcpy(top, rowbuf, ·); bottom += rowbytes; top -= rowbytes;`;
  `free(rowbuf)`. Frame `sub 0xc` + 4 pushes, no ebp; rowbuf in L1, bits_/bottom in L0,
  counter in L2, top in ebp, rowbytes in ebx.

### Walls (new records — all allocation/scheduling ties, semantics exact)

1. **DetectEdges 75/368**: entry this→EDI (push edi) vs target this→ESI (push esi) — a
   3-modrm-byte swap — plus the frame-slot shift it causes: ours reloads bits_ from its slot
   in the loop preheader while the target holds edx=bits_ from the memset; ours recomputes
   `1 - bits_` per iteration from slot L3 while the target keeps L4; the buf slot lands one
   slot off. Everything else — the six-term loop, the js/jge skips, the cdq/idiv row checks,
   the shl/shr 7 neighbor-byte folds, the delete — matches.
2. **MapColorsToPalette 100/300**: (a) loop 1's RGB component load order — target blue
   ([esi]) FIRST then green then red (rightmost-| term first); ours green first (6 bytes);
   (b) the width lands in EAX in the target (8-bit `and al,0xfe` fold, flag consumed by the
   test first) and in ECX in ours (32-bit `and ecx,-2`), which cascades: size→EAX (target)
   vs size→ECX (ours), the loop-2 entry dec/inc dance (`mov edx,eax; dec eax; test edx;
   je; inc eax` — 6 bytes, the FlipVertically entry dance again) present only in the
   target, and the loop-2 pointer/counter registers swapped (target pointer ECX / counter
   EAX; ours pointer EAX / counter ECX); (c) loop 3 (the pe write-back) is byte-right.
3. **FlipVertically 106/220**: the entry info_→ESI/bc→CX (ours) vs info_→ECX/bc→SI (target)
   register swap, the missing 6-byte loop-entry `mov ecx,eax; dec eax; test ecx,ecx; je;
   inc eax` dance (the `for (i = count; i != 0; i--)` shape ours compiles to a plain
   test-and-jmp; the do-while spelling was probed — cdib-r7-a3 — and REGRESSED 106→102,
   reverted), and the three rep-movs pairs' reload interleaving. Prologue, malloc/free,
   abs-ternary pair, and row-pointer arithmetic all match.

### New facts for the module map (pins, not decodes)

- **CreateOutline 0x488320 (body ~0x488320–0x488720, span 1168)**: TWO bit-depth paths.
  Entry `cmp ax,1; jne 0x488521`; the 1-bpp path: stride `(w+31)/32*4`, scan rows with
  **y += 8 and bits += stride*8 per iteration** (a sampled-row scan — the BYTES say so),
  inner byte loop bound `w / 8` (SIGNED div, not (w+7)/8), counting hit-rows into [esp+0x30];
  then `pts = new unsigned char[(count+1) * 16]`, `pts[0].x = count*2+1` (y NEVER written),
  write cursor at pts+8; the SECOND pass walks y DOWNWARD (`sub ebp,8; js done`) scanning
  each sampled row's bytes DESCENDING for the rightmost non-zero byte, computing the x via a
  bit-length loop (`dl=0; while (al) { dl++; al >>= 1; }` top pass / `shl cl,1` bottom pass),
  recording `(xb*8 + 8 - bitlen, |h| - y - 1)` per hit; the 16-bpp path (0x488521+):
  StorageWidth inline, `flag == -1 ⇒ key = bits_[0] & 0xff` else key = flag (the flag param
  IS the color key), per row `for (xb = 0; xb < biWidth; xb++) if (row[xb] != key) hit` —
  ONE BYTE per 16-bpp pixel, **y += 2 with the row pointer advancing ONE rowbytes per
  iteration** (consecutive rows, doubled counter — the bytes say so), hit records
  `(xb, |h| - y - 1)`; both paths end with `pts[numOut] = pts[0]` as the terminator and
  return pts. The (count+1)*16 allocation holds 8-byte POINT entries — HALF the allocation
  written. Not decoded to source this round; budget a full lane (it is the schedule-heaviest
  member of the TU).
- **CopyPixels 0x487790 (~1419 B)**: untouched this round — the Round-6 structural decode
  stands as the lane front. NEW: its 8→16 table at **0x752fd8 is REAL NONZERO .data**
  (16-byte head `00 00 00 02 00 42 00 40 10 00 10 40 10 02 18 63`, 256 dwords to
  0x7533d4) and NO $E initializer of this TU writes it (the four stubs at 0x488b80+ zero
  only 0x759428–0x759464) — the table is either a `static … = {…}` literal initializer or
  owned by another TU; **an owner ruling is needed before spelling a 256-entry literal
  table here** (AGENTS.md §4: the ubrv decoded-table exception covers instruction-derived
  values; a .data blob does not).
- **The $E stub group 0x488b80–0x488c06** (plus one at 0x488bf0+ and 0x488ce0): four tiny
  dynamic-initializer thunks, each `xor eax,eax; mov ds:ADDR,eax; …; ret` zeroing 2–4
  consecutive .data dwords (0x759428/42c; 0x759460/464; 0x759430–43c; …) — static aggregates
  whose constructors store zeros (the CSize(0,0)/CRect(0,0,0,0) inline-ctor precedent).
  They are code members of the target's CDib.obj, not yet in members.json — cheap next-lane
  rows once their .data ranges get data rows.
- LoadResource's compile PROVES the inlined-metrics wall is not universal (see audit) —
  when a NEW inlining site shows the xor-route width-first form, do not assume the wall;
  compile first.

### Before → after (the three numbers)

| metric | round 6 | round 7 |
|---|---|---|
| exact_outside_relocations | 32/46 | **33/50** (LoadResource exact; 4 members added) |
| bytes equal / compared | 4279/5384 | **4792/6504** |
| data rows | 29/29 | 29/29 (unchanged) |
| linked-exact | 7 code + 4 data | 7 code + 4 data (unchanged) |
| gaps | 4/5 exact, 101 bytes | unchanged |
| Walls: Empty, GetPixelAddress ×2, ctor(CSize,int), copy-ctor, AttachMapFile, AttachMemory, CopyToMapFile, Compress, Read, Write, PixelPitch, Preload, MakeRegionPresent | unchanged | unchanged (byte-identical; all 13 previously-divergent windows re-measured unchanged) |

### Canonical round

- members.json: 50 code members + 6 data rows (added LoadResource 284, DetectEdges 376,
  MapColorsToPalette 308, FlipVertically 228 — sizes are the CONTENT extents to the target's
  int3 padding, tables included). decls.h unchanged (all four members were declared in
  earlier rounds; the four mangles verified against the earlier map rows).
- build-a/CDib.obj md5 a5cc5f7c68bcba6c8b9948b3535b4175, build-b
  fc7542e6fed51db55a61907043a61eb6; a/b differ in exactly 1 byte (COFF timestamp, cmp
  offset 5).
- Source md5s before AND after both builds: CDib.cpp 8db41abd6e5feb8acc033125166b21c6,
  decls.h 413cd7c6daf0bd7ff80a3d3e0ce1dc55, host.cpp a05d890b86e41845c1e3409b68d82871.
- Target sha256 re-verified before and after the evidence runs
  (63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279).
- Evidence regenerated for a and b: cdib-{a,b}.json, cdib-{a,b}-public.json,
  reports-cdib-{a,b}/ (56 per side = 50 code + 6 data), input_audit_cdib_{private,public}.json
  (0 byte
  arrays, 0 hex literals, 0 number arrays, 0 inline asm; 8 string literals all present in
  the reference; the one empty body is host.cpp's Break stand-in, recorded as such).
- Drift: start cdib-r7-drift0 OK, end cdib-r7-drift-end1/end2 OK (throwaway tags; the
  module-local build-a/build-b were refreshed from the canonical build before the end
  drift). Probe tags cdib-r7-a0..a4 under /mnt/c/Temp/openimp2/build/.
- Built vs target (linked, built_stripped/target_stripped per §5) for the new members:
  LoadResource **284/284**, DetectEdges 359/376, MapColorsToPalette 243/245, FlipVertically
  222/228.

### Continuation notes (next lane)

1. **CreateOutline is the next full lane** (notes above). The two-path structure is pinned;
   the schedule risk is the six-term-style scan loops and the bit-length helpers. Cheapest
   entry: the 16-bpp path first (the game's format), flag==-1 key from bits_[0].
2. **CopyPixels** (0x487790, ~1419 B) is still the biggest member and still open; the
   Round-6 structural decode + this round's 0x752fd8 data-table finding are the front.
   ASK THE OWNER about the 256-entry table before spelling it.
3. **The $E stubs** (0x488b80 group + 0x488ce0) are cheap exact-member candidates: add their
   .data ranges as data rows (alongside pageSize_/pageSize16_) and the thunks as code rows.
   They are 13-byte `xor eax; mov ds:ADDR,eax` (×2–4) `ret` bodies.
4. **DrawTransparent (0x4861c0, ~864 B) + ??1CDibSection16 (0x486600) + ??1AFX_EXCEPTION_LINK
   (0x487360)** remain one lane (round-3/6 notes).
5. The three new tie walls join the recorded family — do not re-attempt without new
   scheduling-class knowledge. The `unsigned short` local trick (16-bit holding register +
   on-use zero-ext giving `shr` divisions) is the new cracker for any member dividing a
   WORD-typed field; the `bytespp`-as-named-local form is required to keep the zero-ext and
   the division adjacent.
6. **Workspace discipline: never run two `dis_range.py` invocations concurrently** (shared
   `_chunk.bin`); a cross-contaminated dump cost this round one wasted decode pass.

## Round 8

Scope executed: the 0x752fd8 owner question (the owner question from Round 7's continuation),
CopyPixels 0x487790 decoded and spelled, CreateOutline 0x488320 decoded IN FULL and spelled,
the five $E stubs at 0x488b80+/0x488ce0 decoded and pinned EXACT. Two new members added
(spelled + measured + walled), five new EXACT members. Nine probe builds
(cdib-r8-a0..a2 = CopyPixels v0–v2, cdib-r8-a3..a6 = statics + tail reorder,
cdib-r8-co0..co4 = CreateOutline, cdib-r8-probe-inline = the standalone inliner probe);
canonical cdib-a / cdib-b.

### The 0x752fd8 answer (the Round-7 owner question, resolved)

**The table is a literal-initialized static of ANOTHER TU — no writer exists anywhere in the
image. It is NOT a decoded-table candidate, and CopyPixels' source must only reference it.**

- **Width correction:** the table is 256 × **WORD** (512 bytes, 0x752fd8–0x7531d7, zero-fill
  after), read as `mov ax, word ptr [reg*2 + 0x752fd8]` — the r6/r7 "256 dwords to 0x7533d4"
  was wrong about width and extent.
- **No writer:** zero PE base relocations point into the range; ~100 immediate references
  across ~10 code regions (DrawTransparent 0x486492, CopyPixels 0x487c2b + 0x487d02,
  0x52b728/0x52b8bf, 0x5b6xxx ×many, 0x5b7xxx, 0x5b9xxx, 0x623c48, 0x6244d9, 0x624a41,
  0x6254e2, 0x625ad6, 0x6261a2, 0x6266d5, wblitmask Fill 0x67b626) — every sampled site is a
  READ. Decisive: the values are IN the .data file bytes (0x752fd8 < .data raw end 0x759400);
  runtime-initialized data would be zero in the file. The tail entries are the 555 primaries
  (0x7c00 blue, 0x03e0 green, 0x001f red, **0x7c1f the key**, 0x7fff white) — a literal
  8-bit→16bpp palette table shipped with the build.
- **Not ours:** 0x752fd8 is outside every CDib.obj data range (ours: 0x7470xx/0x7471xx,
  0x759448 _init_CDib, the five 0x7594xx statics below). No earlier-map public covers it.
- **Handling:** `extern unsigned short gDib8to16[256];` in decls.h; a zero stand-in
  definition in host.cpp whose values are deliberately NOT reproduced (transcribing the
  512-byte data blob is forbidden by the input rules; CDib.obj's bytes hold only a masked
  relocation, so the member bytes are unaffected). The input audit stays clean.

### CopyPixels — decoded in full, spelled, WALL (37/1421)

?CopyPixels@CDib@@QBEXPAV1@HHHHHHK@Z @0x487790, content 0x487790–0x487d25 = **1429 bytes**
(the r6 "≈1419" was approximate). The decode settles the parameter roles **inverted from
what the names suggest**: `this` = SOURCE at (x, y), `dib` = DEST at (xSrc, ySrc). The rect
clip runs when the DEST origin is negative: `if (xSrc < 0) { x -= xSrc; width += xSrc;
xSrc = 0; }` and the y pair; then `if (width == 0) return; if (height == 0) return;`.

- Callee pins (ILT-resolved): StorageWidth **0x403d91**, GetPixelAddress **const** overload
  **0x404dd1** (called TWICE — the common prefix AND again inside the 16→16 block), PixelPitch
  **0x405e66**. The const GPA on a non-const param (PAV1) ⇒ the original read `dib` through a
  const view; the cast spelling here is free.
- Source-pointer prefix: flip bool (`info_->biHeight >= 0`, setge form), row =
  abs-ternary − y − 1, **one StorageWidth() call** (hoisted), then the ×2 form for 16bpp
  (`bits_ + (row*sw + x)*2`, one lea) vs two adds otherwise. pdest = dib.GetPixelAddress(xSrc,
  ySrc); dbc/sbc held as **unsigned short** (si/cx); dib->info_ spilled to a slot (reloaded in
  the last block).
- Dispatch: fast path (`sbc == dbc && key == -1`) — width×2, ±2×StorageWidth() per arm
  (both arms call), else PixelPitch(); memcpy rows inline (rep movsd+movsb), `height` walked
  in its arg slot. 8→8 keyed (byte compare `cmp al, byte ptr [esp+0x38]` = `(unsigned
  char)key`). 16→16 keyed (hard-coded `0x7c1f` on `pix & 0x7fff`, no rop test) — this block
  re-derives EVERYTHING (srcSkip, row, sw, addresses, its own GPA call); the flag dbc16
  stored to a slot at its check. 8→16 plain (rop == -1, `*d++ = gDib8to16[*psrc++]`) and
  8→16 keyed (`key & 0xff` per row, table store only on mismatch); unsupported combos funnel
  to the shared epilogue via the sbc8/dbc16 slot flags. Slot reuse: fast srcAdv → arg2 slot;
  16→16 srcSkip → arg8 slot (the key is dead there — 0x7c1f is hardcoded).
- **WALL (recorded): the helper-call auto-inline divergence.** Our C2 inlines
  StorageWidth/PixelPitch at EVERY site (probe-verified: four minimal replica shapes —
  hoisted call, ±2× ternary arms, ±1× ternary arms, single call — all inline-expanded), while
  the target's TU CALLS them at ~20 sites and inline-expands only the six flip arms of the
  last three blocks (plus the constant-pruned keyed-destSkip pair). Same compiler binary; the
  decision inputs sit in the original TU's exact IL context and are not reachable from the
  spellings probed (v0/v1/a1/a2 + the standalone probe TU). The first divergent site (the
  entry `int sw = StorageWidth()`) cascades through the whole function's allocation. Do not
  re-attempt without new scheduling-class knowledge; the spelled source is the continuation
  front (its full decode is recorded above and in the source comment).

### CreateOutline — decoded IN FULL, spelled, WALL (69/911)

?CreateOutline@CDib@@QAEPAUtagPOINT@@H@Z @0x488320, content 0x488320–0x4886b7 = **919
bytes** (the r7 "span 1168" was the gap-inflated estimate). Semantic audit complete
(CLEARED on paper, then byte-compared); two paths × three passes each; both paths share the
epilogue shape `pts[count] = pts[1]; return pts;` — **the terminator copies pts[1], not
pts[0]** (r7's note corrected; the bytes read [ecx+8]/[ecx+0xc]).

- **1bpp path** (`info_->biBitCount == 1`, inline arm): stride = `(w + 31) / 32 * 4`
  (signed-div idiom, lea+cdq/and form), nb = `(w + 7) / 8` (signed div, mov+add-fixup form at
  this site); pass 1 walks `p += stride*8` with `y += 8`, counting rows with any nonzero byte
  (the count lives in the DEAD flag arg slot — slot reuse, ours reproduces it);
  `pts = (POINT *)new unsigned char[(hitrows+1)*16]` (??2 0x6a73a5); `pts[0].x = hitrows*2+1`
  (y never written); count = 1; pass 2 forward-scan per sampled row → the leftmost-edge point
  (`x = i*8 + 8 − bitlen`, bitlen via `inc dl; shr al` loop; `y = abs(h) − y − 1`);
  pass 3 `for (y -= 8; y >= 0; y -= 8)` DESCENDING scan → the rightmost-edge point
  (`x = bitlen + i*8`, bitlen via `shl cl` loop; rowbase walked down by stride*8).
- **Non-1bpp path** (the game's format): sw inline (immediate compares), S5 = sw (pixels),
  S4 = rowbytes = 2*sw; `key = flag`, or `bits_[0]` (xor edx/mov dl zero-ext) when
  flag == −1; pass 1 counts hit **bytes** (ONE BYTE per 16bpp pixel — the target's own
  read width), `y += 2` while the row pointer advances ONE rowbytes (consecutive rows,
  doubled counter — the target's arithmetic, reproduced); pass 2 records the leftmost points
  (`out->x = i`, the pixel index) with the row pointer **initialized from rowbytes itself**
  (the target's S2 init is the literal rowbytes — faithfully spelled `(unsigned char
  *)rowbytes`; the bytes are ground truth); pass 3 descending with
  rowbase = bits_ + y*sw walked down by rowbytes.
- **WALL (recorded): the entry/allocation cascade.** Frame `sub esp,0x18` (ours) vs
  `sub esp,0x1c` (target: seven slots), height→ebp (ours) vs ebx (target), the target spills
  bits_ to a slot while ours keeps esi walking, the SIB addressing forms swap
  ([esi+ecx] vs [ecx+esi]), the count-init and nb-div sites schedule differently. Two
  declaration-order probes (including the target's own order: width, height, y, stride,
  count, p, rowadv) did not move the extent (896 vs 919). Allocation-class; the full decode
  is recorded above and in the source comment — the next lane starts from the spelled source.

### The five $E stubs — all EXACT (five new exact members)

| member | entry | zeroes | body | verdict |
|---|---|---|---|---|
| _$E121 | 0x488b80 | 0x759428, 0x75942c | 13 B `xor eax; mov moffs,eax ×2; ret` | **EXACT** 5/5 |
| _$E124 | 0x488ba0 | 0x759460, 0x759464 | 13 B, same shape | **EXACT** 5/5 |
| _$E127 | 0x488bc0 | 0x759430–0x75943c | 23 B, ×4 stores | **EXACT** 7/7 |
| _$E130 | 0x488bf0 | 0x759450–0x75945c | 23 B, ×4 stores | **EXACT** 7/7 |
| _$E133 | 0x488ce0 | 0x759420 (one dword) | 30 B `push ecx; xor al; 4 byte stores to [esp]; mov eax,[esp]; mov moffs,eax; pop; ret` | **EXACT** 26/26 |

New mechanisms (banked):

1. **The int-member pair/quad structs with ctor zero-stores reproduce the moffs thunks
   byte-for-byte** (`struct { int a, b; Ctor(){a=0;b=0;} }` statics). Thunk ORDER = static
   declaration order; our TU emits _$E121/124/127/130/133 in the same A,B,C,D,E order as the
   target.
2. **The 30-byte stack-temp thunk requires copy-init from a by-value FUNCTION RETURN**
   (`static S g_x = IDibZeroBytes();` with `S IDibZeroBytes() { S z; return z; }`). A user
   copy-ctor does NOT defeat VC5's copy elision (probe cdib-r8-a4: still direct-to-static
   byte stores); the function-return temp does (probe cdib-r8-a5: byte-exact).
3. **Zero-fill-tail statics have no stable map anchor** — the five .data ranges
   (0x759420/428/430/450/460, all zero in-file) are recorded here as pins, NOT added as
   members.json data rows this round: statics are absent from host.map, and the only
   candidate anchor (gUsePaletteQuiet, a HOST stand-in) does not share the linker placement
   the target's tail shows. Tail ORDER also differs (ours A,B,C,D,E; target
   E,A,C,[gap 8],_init_CDib,D,B) — tune the static declaration order before adding rows.
4. **The linked "before" walks are filler-sensitive**: a stray 1-byte `ret` region before
   main's incremental-link stub threw _$E133's walk by one (pin = `_main` index 2), and the
   ComputePaletteSize switch TABLE in .text masquerades as a function boundary — walk pins
   must be verified against the linked bytes (all five verified this round).

### The inlined-metrics wall family — one more data point

The 0x752fd8/xref pass and the inliner probe sharpen the round-4/5 wall picture: VC5's C2
auto-inlines the 30-byte StorageWidth at SOME sites of the original TU (CopyPixels' six flip
arms, FlipVertically, MapColorsToPalette, GetPixelAddress's body) and CALLS it at ~20 others
in the SAME function — the decision is per-site and context-driven. Our C2 currently inlines
everywhere for this TU; when a NEW member shows a call-site pattern (like LoadResource's
clean inlined-metrics), compile first — the wall is per-context, not universal.

### Canonical round

- members.json: **63 rows = 57 code + 6 data** (added CopyPixels 1429, CreateOutline 919,
  _$E121 13, _$E124 13, _$E127 23, _$E130 23, _$E133 30). decls.h: CopyPixels' signature
  corrected to the real mangle (six ints: x, y, width, height, xSrc, ySrc + unsigned long
  key), `extern unsigned short gDib8to16[256]` added with the round-8 xref note. host.cpp:
  the zero stand-in `unsigned short gDib8to16[256]` added (values deliberately not
  reproduced — recorded in the host comment and the input audit).
- Tail definition order now mirrors the target's address order
  (…FlipVertically, GetPageSize, MakeRegionPresent, Preload, [four statics],
  GetHeight, StorageWidth, PixelPitch, [the bytes static]) so the object chunk order and
  the linked walk pins line up.
- build-a/CDib.obj md5 **0ba9560dab7aa053256742049eb56d7b**, build-b
  **57eb666bb717eaee5bb2896a0cda7904**; a/b differ in exactly 1 byte (COFF timestamp,
  offset 4). Module-local build-a/build-b refreshed from the canonical build BEFORE the end
  drift (the first end-drift run DRIFTED against the stale r7 copy — the refresh is part of
  the canonical procedure; noted again here).
- Source md5s before AND after both builds: CDib.cpp 98705977a33f8064d92ab07c8086514b,
  decls.h 3c380180614912426ccc23f5e5de8313, host.cpp 6a43773c64dec86472d115829f39502f.
- Target sha256 re-verified before each evidence run
  (63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279).
- Evidence regenerated for a and b: cdib-{a,b}.json, cdib-{a,b}-public.json,
  reports-cdib-{a,b}/ (63 per side), input_audit_cdib_{private,public}.json (0 byte arrays,
  0 number arrays, 0 hex strings, 0 inline asm, 0 markers; 8 string literals all present in
  the reference; the one empty body is host.cpp's Break stand-in, recorded as such).
- Drift: start cdib-r8-drift0 OK; end cdib-r8-drift-end1/end2 OK (throwaway tags; canonical
  -a/-b dirs untouched by wiping scripts). Snapshots snap-r8-1..6 under /tmp/opencode/cdib/
  taken before each edit stage; no revert was needed this round.
- Built vs target (linked, built_stripped/target_stripped per §5): CopyPixels 1888/1429,
  CreateOutline 896/919, the five thunks 16/16, 16/16, 32/32, 32/32, 32/32 chunk extents
  (content 13/13, 13/13, 23/23, 23/23, 30/30 — all length-exact).

### Before → after (the three numbers)

| metric | round 7 | round 8 |
|---|---|---|
| exact_outside_relocations | 33/50 | **38/57** (+5: the $E stubs; CopyPixels + CreateOutline added as spelled/walled) |
| bytes equal / compared | 4792/6504 | **4877/8886** |
| data rows | 29/29 | 29/29 (unchanged; the five $E statics' ranges recorded as pins, not rows — see above) |
| linked-exact | 7 code + 4 data | 7 code + 4 data (unchanged) |
| gaps | 4/5 exact, 101 bytes | unchanged |
| Walls: Empty, GetPixelAddress ×2, ctor(CSize,int), copy-ctor, AttachMapFile, AttachMemory, CopyToMapFile, Compress, Read, Write, PixelPitch, Preload, MakeRegionPresent, DetectEdges, MapColorsToPalette, FlipVertically | unchanged | unchanged (byte-identical, drift OK); **NEW: CopyPixels (helper-call auto-inline divergence), CreateOutline (entry/allocation cascade)** |

### Continuation notes (next lane)

1. **CreateOutline is the closest large win** (69/911): the decode is complete and the
   source is spelled; the divergences are inventoried in the source comment and the diff —
   entry frame 0x18-vs-0x1c (which values get slots: the target spills bits_ to S0 and
   allocates seven), height→ebx, the SIB base/index forms, the count-init site, the nb-div
   mov+add form. Cheapest next probes: a bits_ pointer local declared before pass 1
   (forcing the S0-style spill), and declaring the 1bpp pass-2 offset as an INT walked
   against a bits_ re-read (matching `mov edx,[esp+0x10]; add edx,ebx`).
2. **CopyPixels** (37/1421): the decode is complete; the wall is the auto-inline of
   StorageWidth/PixelPitch. If a future round finds the TU-level lever (why the original's
   C2 kept ~20 calls), the spelled source converges immediately — everything else in it
   (the slot reuse, the unsigned-short bitcounts, the bool-flag forms, the three re-derivation
   blocks) already matches the target's shapes on paper.
3. **The $E statics' data rows**: after tuning the static declaration order to the target's
   zero-tail order (E, A, C, [gap], _init_CDib, D, B), add the five zero ranges as data rows
   IF a stable anchor appears; otherwise they stay recorded pins.
4. **DrawTransparent (0x4861c0, ~864 B) + ??1CDibSection16 (0x486600) +
   ??1AFX_EXCEPTION_LINK (0x487360)** remain the last unopened lane (round-3/6/7 notes).
   NOTE: ??1AFX_EXCEPTION_LINK already ARRIVES in our object (the Read/Write TRY/CATCH
   machinery emits it — sec111 in the round-8 chunk list), so the earlier "not emitted by
   ours" note is outdated for the COMDAT's presence; only its members.json pin is missing.
5. The two new walls join the recorded family — do not re-attempt without new
   scheduling-class knowledge. The function-return copy-init trick (banked mechanism 2) is
   the cracker for any future stack-temp thunk.

## Round 9

Scope executed: the last unopened lane — **`??1CDibSection16@@QAE@XZ`** (0x486600, 33 B),
**`??1AFX_EXCEPTION_LINK@@QAE@XZ`** (0x487360, 5 B), and **`?DrawTransparent@CDib@@QAEHPAVCDC@@HHHHHHHHH@Z`**
(0x4861c0, 856 B, body 0x4861c0–0x486517) — decoded paper-first, spelled, and measured;
the two specific cheap `CreateOutline` probes from Round 8's continuation notes; and the `$E`
statics data-row anchor audit. All 56 public code symbols of the target's `CDib.obj` (earlier
map: 62 rows = 56 code + 6 data, counting the three `??_E`/`??_G` aliases) are now accounted
for and pinned in `members.json` (60 measured code members + 6 data rows).

### New members: two EXACT, one decoded + spelled + walled

| member | entry | object window (equal/compared) | `built_stripped` / `target_stripped` | verdict |
|---|---|---|---|---|
| `??1CDibSection16@@QAE@XZ` | 0x00486600 | **29/29 EXACT** (1 reloc; linked 30/33, first diff 13 = IAT only) | **33 / 33** (extent 48 incl. 15 B `0x90` pad) | CLEARED, **exact** |
| `??1AFX_EXCEPTION_LINK@@QAE@XZ` | 0x00487360 | **1/1 EXACT** (1 reloc; linked 2/5, first diff 1 = rel32 only) | **4 / 4** (content 5 / 5; extent 16 incl. 11 B `0x90` pad) | CLEARED, **exact** |
| `?DrawTransparent@CDib@@QAEHPAVCDC@@HHHHHHHHH@Z` | 0x004861c0 | 47/780 (linked 53/856) | **799 / 855** (extent 800 / 856) | CLEARED semantics; **wall** (below) |

### Semantic audits (all CLEARED on paper, then byte-verified)

- **`??1CDibSection16@@QAE@XZ` (33 B, 0x486600–0x486620 + 15 B `0x90` align pad)**:
  `CDibSection16` is a standalone non-virtual helper class in `D:\Epsilon\CDib.cpp` (sizeof 48 =
  `0x30`, proven by `DrawTransparent`'s `sub esp, 0x40` frame): `BITMAPINFOHEADER m_bmiHeader`
  (+0x00, 40 B), `HBITMAP m_hBitmap` (+0x28, 4 B), `void *m_pBits` (+0x2c, 4 B). Dtor body:
  `if (m_hBitmap != NULL) DeleteObject(m_hBitmap); m_hBitmap = NULL; m_pBits = NULL;`.
  Matched byte-for-byte on the first compile (`cdib-r9-dt0`), 29/29 unmasked, `built_stripped`
  33 == `target_stripped` 33.
- **`??1AFX_EXCEPTION_LINK@@QAE@XZ` (5 B, 0x487360–0x487364 + 11 B `0x90` align pad)**:
  MFC inline COMDAT already emitted by our Read/Write `TRY`/`CATCH` blocks (`sec111`: `e9 00 00 00 00`
  + 1 rel32 reloc at offset 1 → `AfxTryCleanup` `0x6a8289`). Pinned in `members.json` (`size: 5`);
  1/1 unmasked exact, `built_stripped` 4 == `target_stripped` 4 (content 5 == 5).
- **`?DrawTransparent@CDib@@QAEHPAVCDC@@HHHHHHHHH@Z` (856 B, 0x4861c0–0x486517)**:
  Full paper decode of all 280 instructions and EH unwind funclet (`0x6d13a0`: `lea ecx,[ebp-0x3c];
  jmp ??1CDibSection16`, FuncInfo at `0x725fe0`, UnwindMap at `0x726000` state 0 → -1):
  - Parameters: `(CDC *dc, int key, int xDest, int yDest, int width, int height, int xSrc, int ySrc, int wSrc, int hSrc)` (`ret 0x28`).
    `key` (`[L+0x54]`) and `hSrc` (`[L+0x74]`) are **unused** in the target body (16bpp hardcodes
    `0x7c1f` on `pix & 0x7fff`; 8bpp hardcodes `0xfd` via `gDib8to16`). Note also that both
    `BitBlt` calls pass `(yDest, xDest)` in `(ySrc, xSrc)` / `(nYDest, nXDest)` order (`[L+0x58]`
    as y, `[L+0x5c]` as x), faithfully matching the target's argument slots.
  - Entry: `gResMgr->GamePalette()->SelectThyself(dc, 0);` (`0x759890` → ILT `0x404223` → `0x4ae740`
    `CResourceMgr::GamePalette()` → ILT `0x404e94` → `0x48f320` `CDibPalette::SelectThyself(CDC*,int)`);
    `hdcMem = CreateCompatibleDC(dc->m_hDC)` (`dc->m_hDC` read directly at `[dc+4]`, no null ternary;
    `hdcMem` reuses the dead `dc` arg slot `[L+0x50]`); constructs `CDibSection16 dibSec` on stack
    (`[L+0x10..0x3f]`, 48 B): `memset(&m_bmiHeader, 0, 40)`, `biSize=0x28`, `biPlanes=1`,
    `biBitCount=16`, 6 zero dwords, `m_hBitmap=NULL`, `m_pBits=NULL`; sets `EH.trylevel = 0`.
  - `dibSec.Create(hdcMem, width, height)`: `if (m_hBitmap) DeleteObject(m_hBitmap);` (not dead-eliminated
    in target), zeroes `m_hBitmap`/`m_pBits`, sets `biWidth = width`, `biHeight = -height` (top-down),
    calls `CreateDIBSection(hdcMem, (BITMAPINFO *)&m_bmiHeader, DIB_RGB_COLORS, &m_pBits, NULL, 0)`,
    stores `m_hBitmap`. Then `hOldBm = SelectObject(hdcMem, dibSec.m_hBitmap)`, and
    `BitBlt(hdcMem, 0, 0, width, height, dc->m_hDC, yDest, xDest, SRCCOPY)`.
  - Optional 555→565 green-bit expansion: `if (gSimMgr->m_colorDepth != 0 && gDisplayDepth == 0x235)`
    (`gSimMgr` at `0x75a5b8`, `short` at `+0x68`; `gDisplayDepth` at `0x747484`, 555=`0x22b` vs
    565=`0x235`): `short *p = (short *)dibSec.GetBits(); int destSkip = dibSec.GetStorageWidth() - width;`
    loops `for (int y = height; y > 0; y--)` / `for (int x = width; x > 0; x--)` doing
    `*p++ = (*p & 0x1f) | ((*p & 0xffc0) >> 1);` (reproduces `mov ax,[ecx]; add ecx,2; mov edi,eax;
    and eax,0x1f; sar edi,1; and edi,0x7fe0; or edi,eax; mov [ecx-2],di` BYTE-FOR-BYTE!).
  - Pixel copy branch (`if (info_->biBitCount == 16)`):
    - 16bpp path: `bool flip = info_->biHeight >= 0;` inlined `PixelPitch` (flip arm tests
      `biBitCount == 16` with `setge` flag in `cl`, non-flip arm calls `StorageWidth()`), `srcSkip = w - wSrc`,
      calls `GetPixelAddress(xSrc, ySrc)` const overload (ILT `0x404dd1`), loops `for (y = height; y > 0; y--)`
      / `for (x = width; x > 0; x--)` copying `*d = pix` when `(pix & 0x7fff) != 0x7c1f`, advancing `s += srcSkip`,
      `d += dSkip`.
    - Non-16bpp path: `bool flip = info_->biHeight >= 0;` (non-16bpp width `(biWidth + 3) & ~3` negated
      when `flip`), `srcSkip = w - wSrc`, `row = ySrc; if (flip) row = GetHeight() - ySrc - 1;` (calls
      `GetHeight` ILT `0x408d69`), calls `StorageWidth()` (ILT `0x403d91`), tests `biBitCount == 16`
      (`sete cl`) for address math `(row*sw + xSrc) * 2` vs `+`, then loops `for (y = height; y > 0; y--)`
      / `for (x = width; x > 0; x--)` checking `if (c != 0xfd) *d = gDib8to16[c];`, advancing `s += srcSkip`,
      `d += dSkip`.
  - Epilogue: `BitBlt(dc->m_hDC, yDest, xDest, width, height, hdcMem, 0, 0, SRCCOPY)`,
    `SelectObject(hdcMem, hOldBm)`, `DeleteDC(hdcMem)`, `return 1;` (triggers inlined `~CDibSection16()`).
  - **WALL (recorded): DrawTransparent (47/780, extent 800/856).** Our frame size (`sub esp, 0x40`),
    all 19 relocations, the entire 555→565 expansion loop (`0x4862e0..0x486326` minus the dead
    `xor esi,esi` after the loop), and the tail cleanup match in structure, but three scheduling
    divergences cascade:
    1. Entry `dc->m_hDC` is loaded lazily from `[edi+4]` at each of the 3 uses in ours (so `dc` stays
       live in `edi`), whereas the target loads `edi = [dc+4]` ONCE at entry (`0x4861e2`) and keeps
       `hdcMem` in `ebp` (never spilling `hdcMem` to `[esp+0x18]`).
    2. Because `CDibSection16::Create` is inlined into the same function as `CDibSection16::CDibSection16()`,
       VC5 dead-store-eliminates `m_hBitmap = NULL; m_pBits = NULL;` from the ctor (always overwritten
       by `Create`), removing 8 bytes (`0x486215..0x486219`) and folding the `if (m_hBitmap) DeleteObject`
       guard (`0x486251..0x48625e`).
    3. In the 16bpp path, VC5 constant-folds `info_->biBitCount == 16` inside the `if (biBitCount == 16)`
       arm and auto-inlines `StorageWidth()` at the `else` site (same auto-inline divergence as
       `CopyPixels`), which rotates `ebp`/`esi`/`ebx` and cascades through the second loop and the
       non-16bpp path. Six probes (`cdib-r9-dt0..dt5`) verified the exact `sar edi,1` idiom (`short *p`)
       and the `CDibSection16` layout; do not re-grind without new scheduling-class knowledge.

### `CreateOutline` cheap probes (Round 8 continuation notes — BOTH reverted)

Only the two named probes were tested (baseline 69/911, extent 896/919):
1. **Probe (a) (`cdib-r9-co1`)**: `unsigned char *bits0 = bits_;` declared before pass 1 (used in
   pass 1 and pass 2). Result: **neutral/worse** — extent stayed 896, VC5 spilled `bits0` into the
   existing `rowadv` slot `[esp+0x1c]` (moving `rowadv` to `[esp+0x14]` with an extra `lea edx,[eax*8]`
   zero-displacement SIB), and kept `sub esp, 0x18`. Reverted cleanly.
2. **Probe (b) (`cdib-r9-co2`)**: 1bpp pass-2 `rowoff` walked as `INT` against `((unsigned char *)bits_)[rowoff + i]`.
   Result: **byte-identical** (extent 896, identical diff, 0 bytes moved; VC5 already emits
   `mov esi,[ebp+0xc]; lea edx,[ebx+esi]` for `bits_[rowoff + i]`). Reverted cleanly.
   Both snapshots restored from `/tmp/opencode/cdib/snap-r9-co0` and verified by MD5.

### `$E` statics data-row audit (Item 5)

Checked `host.map` (`cdib-a`): the five zero-init `$E` statics (`_gDibZeroA..E$S*`) are all `static`
internal-linkage objects and do not appear in `host.map`; the only `CDib.obj` `.data`/`.bss` anchor
in `host.map` is `?classCDib@CDib@@2UCRuntimeClass@@A` (`0003:00000fb0`, followed by `host.obj`
globals). Moreover, as Round 8 recorded, the target's zero-tail order (`E, A, C, [gap 8], _init_CDib,
D, B`) differs from declaration order and sits across the zero-init boundary with no stable public
anchor. **Decision: leave the five `$E` statics as recorded pins, do NOT add speculative data rows.**

### Before → after (the three numbers + length check)

| metric | round 8 | round 9 | delta |
|---|---|---|---|
| **exact_outside_relocations** | 38 / 57 | **40 / 60** | **+2 exact** (`??1CDibSection16`, `??1AFX_EXCEPTION_LINK`), +1 walled (`DrawTransparent`) |
| **object bytes equal / compared** | 4,877 / 8,886 | **5,038 / 9,696** | **+161 equal**, +810 compared (+76 relocations) |
| **data rows (linked unmasked)** | 29 / 29 (5/6 exact outside relocs) | **29 / 29** (5/6 exact outside relocs) | unchanged |
| **linked-exact** | 7 code + 4 data | 7 code + 4 data | unchanged |
| **gaps** | 4/5 exact, 101 B | 4/5 exact, 101 B | unchanged |
| **`DrawTransparent` (`built_stripped`/`target_stripped`)** | — | 799 / 855 (obj 47/780, extent 800/856) | new walled member |
| **`??1CDibSection16` (`built_stripped`/`target_stripped`)** | — | **33 / 33** (obj **29/29 EXACT**) | length-exact, **EXACT** |
| **`??1AFX_EXCEPTION_LINK` (`built_stripped`/`target_stripped`)** | — | **4 / 4** (content 5/5; obj **1/1 EXACT**) | length-exact, **EXACT** |
| **All 38 previously-exact members** | exact | **exact (0 regressions)** | verified |
| **Recorded walls (all 19)** | unchanged | unchanged (byte-identical) | +1 new wall (`DrawTransparent`) |

### Canonical round

- `members.json`: **66 rows = 60 code + 6 data** (added `?DrawTransparent@CDib@@QAEHPAVCDC@@HHHHHHHHH@Z`
  0x4861c0 size 856, `??1CDibSection16@@QAE@XZ` 0x486600 size 33, `??1AFX_EXCEPTION_LINK@@QAE@XZ`
  0x487360 size 5).
- `decls.h`: added `CDibPalette::SelectThyself`, read-only `CResourceMgr` / `TSimMgr` mirrors,
  local `CDibSection16` class definition, and `extern` declarations for `gDisplayDepth` (0x747484),
  `gResMgr` (0x759890), `gSimMgr` (0x75a5b8).
- `host.cpp`: added host stand-ins for `gDisplayDepth`, `gResMgr`, `gSimMgr`, `CResourceMgr::GamePalette`,
  and `CDibPalette::SelectThyself` (noted in input audit as 2 constant-return stand-in bodies + 1
  existing `Break` empty body).
- Canonical builds (`build.sh cdib-a /O2 /Ob2` and `build.sh cdib-b /O2 /Ob2`, staging ONLY
  `CDib.cpp`, `decls.h`, `host.cpp` into `/mnt/c/Temp/openimp2/src-d/Epsilon/`):
  - `build-a/CDib.obj` md5: `3cf6a166c75dbcb09c9a82197e128682` (40,963 B)
  - `build-b/CDib.obj` md5: `4c3df8e056044bf8f2923230b529695a` (40,963 B)
  - `a` vs `b` differ in **exactly 1 byte** (COFF timestamp, offset 4: `cmp -l` → `5 5 10`).
  - Module-local `.local/m5/modules/cdib/build-{a,b}/CDib.obj` refreshed from canonical before drift.
- Source md5s before AND after both canonical builds (identical):
  - `CDib.cpp`: `c625c0da2c29e23e5d4dd792ce5c03e1`
  - `decls.h`: `c5d8448d919e66b71157bee2d76c1c46`
  - `host.cpp`: `9787b16efb66df2932ddcd1c8977226a`
- Target SHA-256 verified before canonical builds and evidence runs:
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (4,024,320 B).
- Evidence regenerated for `a` and `b` (both sides identical summary: 60 compared, 40 exact outside
  relocations, 6 raw exact, 0 missing, 5,038/9,696 bytes equal, 1,100 relocation bytes; data 29/29;
  linked 7 exact):
  `.local/evidence/modules/{cdib-a.json,cdib-a-public.json,cdib-b.json,cdib-b-public.json}`,
  `reports-cdib-{a,b}/` (66 per side), `input_audit_cdib_{private,public}.json` (0 byte arrays,
  0 number arrays, 0 hex strings, 0 inline asm, 0 markers, 0 copied reference bytes; 8/8 string
  literals in reference; 2 constant-return + 1 empty host stand-in bodies recorded cleanly).
- Drift checks (throwaway tags):
  - start: `cdib-r9-drift0` → **OK**
  - end ×2 (after refreshing `build-{a,b}/`): `cdib-r9-drift-end1` → **OK**, `cdib-r9-drift-end2` → **OK**.
- Snapshots: `/tmp/opencode/cdib/snap-r9-{0,1,2,3,4,5,6,7,co0}`. Probe tags under
  `/mnt/c/Temp/openimp2/build/`: `cdib-r9-dt0..dt6`, `cdib-r9-co1..co2`.

### Continuation notes

- **Every public code member of `CDib.obj` in the earlier-build map is now decoded, spelled, and
  pinned** (40/60 exact outside relocations; 20 walled members, all semantically CLEARED on paper).
  There are no remaining unopened public code members in `CDib.obj`.
- All 19 open non-exact members are documented walls (`Empty`, `GetPixelAddress` ×2, `ctor(CSize,int)`,
  `copy-ctor`, `AttachMapFile`, `AttachMemory`, `CopyToMapFile`, `DrawTransparent`, `Compress`,
  `Read`, `Write`, `CopyPixels`, `DetectEdges`, `CreateOutline`, `MapColorsToPalette`,
  `FlipVertically`, `PixelPitch`, `Preload`, `MakeRegionPresent`) — do not re-grind without a
  genuinely new compiler/scheduling mechanism.
- The only unpinned data symbols from the earlier map are the `??_7CPalette@@6B@` vtable, the 8 error
  string literals (`Invalid bitmap file`, `Empty bitmap file`, `D:\Epsilon\CDib.cpp`, `Driver can't
  do compression`, `Unable to compress this DIB`, `Read error 1`, `read error 1`, `write error`),
  and `??_R0PAVCException@@@8` (already emitted by our object and verified by input audit; cheap
  future data-row additions if desired), plus the 5 unanchored `$E` zero-tail statics.
