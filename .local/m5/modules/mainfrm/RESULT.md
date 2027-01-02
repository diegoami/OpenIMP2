# MainFrm.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND 1

Unit: **`D:\Epsilon\MainFrm.cpp`** — the smallest `D:\Epsilon\` root unit by the earlier-build
map (31 code publics + 3 message-map data rows + 2 vtables + 20 string literals = 54 publics;
Epsilon ≈ 44 functions, McAppStream 80, WNetMgr ≈ 50, McQuickdraw 144 avoided per the brief,
DDObject zero map publics avoided). Status: **11 of 11 round-1 code members EXACT on debut +
6/6 data rows clean** (every unequal byte a relocation mask; every length built_stripped ==
target_stripped). Zero byte probes beyond one spelling fix (the +0xd0 field type).

## Why this unit

- The brief's own size metric (map functions — the measure that made McQuickdraw "the largest
  TU") makes MainFrm the smallest root unit not yet bootstrapped (CDib done, cdib/ module).
- CMainFrame = a thin frame: **CFrameWnd (188) + 24 own bytes** (0xbc..0xd3, five written
  fields + one untouched spare). The MFC base comes free from the real VC5 headers (sioux's
  CDialog precedent; no custom convention needed).
- One dynamic class, DYNCREATE flavor (record const, schema 0xFFFF — the uvmgmore recipe),
  plus the TCommand-family subclass whose conventions are already canonical (colink3
  tobject.h + colink4 tcommand.h, copied verbatim into src/).

## Anchors (all in the pinned image; sha256 verified before every read)

1. `?classCMainFrame@CMainFrame@@2UCRuntimeClass@@B` @ **0x6f3200**: `{name 0x7476a8
   'CMainFrame', size 212, schema 0xFFFF, create ILT 0x40996c → 0x497a90, base 0x71b270
   (classCFrameWnd), next 0}` — IMPLEMENT_DYNCREATE(CMainFrame, CFrameWnd).
2. `??_7CMainFrame@@6B@` @ **0x6f34a8** (63 slots — the CWnd-chain vtable; overrides at
   slots 0 GetRuntimeClass → 0x497b50, 1 ??_E → 0x497be0, 12 GetMessageMap → 0x497b70,
   25 PreCreateWindow → 0x497f80, 29 WinHelpA → 0x498ab0; slot 2/3/4 inherit nafxcw's
   CObject::Serialize/AssertValid/Dump through ILTs).
3. `?messageMap@CMainFrame@@1UAFX_MSGMAP@@B` @ **0x6f3218** = `{base ?messageMap@CFrameWnd
   (nafxcw .rdata 0x71ae60), entries 0x6f3220}`; `?_messageEntries` @ **0x6f3220** = **20
   entries + terminator** (21 × 24 B = 504). Every entry read: msgs 0x30f/0x311/0x1/0x111
   (0x8009, 0x800c, 0x800d, 0x8013)/0x14/0xf/0x102/0x6/0x1c/0x111 (0xe143, 0xe146, 0xe145,
   0xe147)/0x111 (0x64)/0x464/0x2420/0xbc0 with sigs 0x23/0x17/0x9/0xc×5/0x1/0xc/0x10/
   0x1c/0xe/0xc×4/0xa×3 — the table below pins each handler address via the entry ILTs.
   ID 0xe143/0xe146/0xe145/0xe147 = ID_HELP_FINDER/ID_HELP/ID_CONTEXT_HELP/ID_DEFAULT_HELP
   (AFXRES.H), whose pfn are nafxcw CFrameWnd handlers — ID_HELP_FINDER and ID_DEFAULT_HELP
   share ONE pfn exactly as afxwin.h's own comment documents (OnHelpFinder serves both).
4. `??_7TGetOnTheScreenCommand@@6B@` @ **0x6f35d8** (12 slots, the TCommand lineage):
   slot 0 → TCommand::GetRuntimeClass 0x49b7d0 (mcappcommand TU), 1 → ??_E 0x498ea0 (ours),
   2/5/6 → TObject::Serialize/WriteTo/ReadFrom (keyless-COMDAT instances at 0x499770/
   0x499860/0x499880 — inside the NEXT TU's .text in the pinned link, i.e. IncludeView.obj's
   winning copies), 3/4 → nafxcw AssertValid/Dump, 7 → TCommand::Free 0x49b8b0, 8/9 →
   TObject::Clone/ShallowClone (0x484d00 Epsilon TU / 0x423a10), 10 → Process 0x498e00
   (ours), 11 → TCommand::DoIt 0x498fc0 (ours). ⇒ TGetOnTheScreenCommand overrides ONLY
   Process; sizeof = 0x18 (TCommand's extent — PostGetOnTheScreen pushes 0x18 to operator
   new).
5. **GetMainWnd = slot 31 (0x7c)**: Process's three `call [edx+0x7c]` sites resolve through
   the CWinThread/CWinApp vtable arithmetic validated on TWO chains — CCmdTarget's
   map-getter prefix shared by CMainFrame's own vtable (slots 5..11, 13..16 byte-identical
   there) puts CWinThread's virtuals at 22..35 with GetMainWnd at 31; the same arithmetic
   puts CWnd's PreCreateWindow at slot 25 and WinHelp at 29 — both independently confirmed
   by MainFrm's own overrides sitting at exactly those slots of ??_7CMainFrame.
6. The TObject-family inline COMDATs at the span head (0x497960 `mov eax,ecx; mov [eax],
   ??_7TObject 0x6f31c0; ret` = 9 B, 0x497980 ??_G scaler 30 B, 0x4979b0 collapsed dtor
   7 B) are keyless-COMDAT instances parked in this span by the earlier link; the earlier
   map lists NO MainFrm.obj publics for them and our TU does not emit them (our TGoSC
   construction path calls ??0TCommand out-of-line, which folds the inline base ctors).
   Not claimed. ??_7TObject@@6B@ itself sits at 0x6f36f8 (this span's .rdata, next to the
   TGoSC vtable) — likewise a keyless-COMDAT instance, not a MainFrm public.
7. Imports resolved from .idata: PostMessageA IAT 0x76c5ac, DestroyMenu 0x76c568;
   nafxcw: ?AfxGetThread@@YGPAVCWinThread@@XZ = 0x6adc30 (body shape = the module-state
   thread-with-app-fallback getter), CFrameWnd::CFrameWnd 0x6bf4da, ~CFrameWnd 0x6bf5bc,
   CWnd::SetWindowPos 0x6ac4ef.

## Member table (round 1: 11 code + 6 data)

| # | member | target entry | size | verdict | state |
|---|--------|--------------|------|---------|-------|
| 1 | `?CreateObject@CMainFrame@@SGPAVCObject@@XZ` | 0x00497a90 | 139 | CLEARED (macro; SEH new 0xd4 + inlined ctor) | **exact** 107/107 |
| 2 | `?GetRuntimeClass@CMainFrame@@UBEPAUCRuntimeClass@@XZ` | 0x00497b50 | 6 | CLEARED (macro) | **exact** 2/2 |
| 3 | `?GetMessageMap@CMainFrame@@MBEPBUAFX_MSGMAP@@XZ` | 0x00497b70 | 6 | CLEARED (macro) | **exact** 2/2 |
| 4 | `??0CMainFrame@@IAE@XZ` | 0x00497b90 | 55 | CLEARED (init-list; see audit) | **exact** 47/47 |
| 5 | `??_GCMainFrame@@UAEPAXI@Z` (also ??_E) | 0x00497be0 | 30 | CLEARED (macro scaler) | **exact** 22/22 |
| 6 | `??1CMainFrame@@UAE@XZ` | 0x00497c10 | 108 | CLEARED (see audit) | **exact** 80/80 |
| 7 | `?PostGetOnTheScreen@CMainFrame@@QAEXXZ` | 0x00498d60 | 89 | CLEARED (see audit) | **exact** 65/65 |
| 8 | `?Process@TGetOnTheScreenCommand@@EAEXXZ` | 0x00498e00 | 119 | CLEARED (see audit) | **exact** 87/87 |
| 9 | `??_GTGetOnTheScreenCommand@@UAEPAXI@Z` (also ??_E) | 0x00498ea0 | 30 | CLEARED (macro) | **exact** 22/22 |
| 10 | `??1TGetOnTheScreenCommand@@UAE@XZ` | 0x00498ed0 | 7 | CLEARED (implicit-dtor collapse: `mov [ecx],??_7CObject; ret`) | **exact** 3/3 |
| 11 | `?DoIt@TCommand@@UAEXXZ` | 0x00498fc0 | 1 | CLEARED (the TU's inline-empty instance, body `ret`) | **exact** 1/1, linked-exact |
| d1 | `?classCMainFrame@...@@2UCRuntimeClass@@B` | 0x006f3200 | 24 | CLEARED (size 212, schema 0xFFFF; pointers relocs) | data, 12/12 unmasked equal |
| d2 | `?messageMap@CMainFrame@@1UAFX_MSGMAP@@B` | 0x006f3218 | 8 | CLEARED (both dwords pointers) | data, all masked |
| d3 | `?_messageEntries@CMainFrame@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f3220 | 504 | CLEARED (all 20 entries' msg/code/id/sig immediates equal; the 20 pfn dwords are masks) | data, 424/424 unmasked equal |
| d4 | `??_7CMainFrame@@6B@` | 0x006f34a8 | 252 | CLEARED (63 slots, all relocations) | data, all masked |
| d5 | `??_7TGetOnTheScreenCommand@@6B@` | 0x006f35d8 | 48 | CLEARED (12 slots, all relocations) | data, all masked |
| d6 | `??_C@_0L@IAGP@CMainFrame?$AA@` | 0x007476a8 | 11 | CLEARED (the record's name string) | **raw exact** 11/11 |

Length claims per §5 (built_stripped vs target_stripped, linked diagnostic): 139/139,
6/6, 6/6, 55/55, 29/29, 108/108, 89/89, 119/119, 29/29, 7/7, 1/1 — and the data rows
19/19, 7/7, 479/479, 251/251, 47/47, 10/10. **Every member length-exact.**

## Semantic audits (paper-first, then byte-verified)

**The ctor and CreateObject** — one spelling serves both contexts: `CMainFrame() : fbc_(0),
fc0_(0), fc4_(0x1000000), fcc_(0), fd0_(1) {}` with the base call out-of-line. The inlined
copy in CreateObject stores source-order (0xbc, 0xc0, 0xc4, 0xcc, 0xd0); the standalone
COMDAT schedules the constant first (0xc4 then 0xbc, 0xc0, 0xcc, 0xd0) — VC5's own choice,
reproduced without spelling. **The one probe of the round**: +0xd0 was first spelled BOOL;
VC5 then emits `mov dword [esi+0xd0],1` (10 B) where the target has `mov byte [esi+0xd0],1`
(7 B) in BOTH contexts — the field is a BYTE (declared `BYTE fd0_;`), and that single
change took CreateObject from 73/107 to 107/107 and the ctor to 47/47.

**??1CMainFrame** — the /GX frame (push −1, scope-table reloc, fs:0 swap) with the this-box
for the cleanup handler, own vptr at entry, `delete fc0_;` (the target null-checks and calls
the virtual deleting dtor [eax+4] with flag 1 — the standard VC5 delete shape; the object at
+0xc0 is a TCommand-family pointer, spelled `TCommand *`), `if (fcc_ != 0) DestroyMenu(fcc_);`
(DestroyMenu via IAT 0x76c568 — the null check is in the SOURCE: VC5 adds none), then the
out-of-line ~CFrameWnd. All three vptr stores accounted: own at entry, base's inside ~CFrameWnd,
CObject's inside its chain.

**PostGetOnTheScreen** — `TGetOnTheScreenCommand *cmd = new TGetOnTheScreenCommand;
PostMessage(WM_MC_ONSHOWSCREENMESSAGE /* 0xbc0 */, 0, (LPARAM)cmd);` — the construction is
`push 0x18; call ??2; if (result) { call ??0TCommand (ILT); mov [this],??_7TGetOnTheScreenCommand }`
(the implicit derived ctor = out-of-line base ctor + own vptr — the tcommand.h spelling
reproduces it); the message goes through MFC's inlined CWnd::PostMessage (m_hWnd at +0x1c,
read from `this`), the EH state byte flips to −1 before the call. The 0xbc0 id is the
message the ON_MESSAGE entry [19] registers (the command round-trips back into the frame).

**Process@TGetOnTheScreenCommand** — full audit:
`if (AfxGetThread()) AfxGetThread()->GetMainWnd();` (statement form — the target KEEPS the
virtual call whose result is discarded; VC5 cannot fold an opaque virtual, and the target's
je-target path falls through with eax = the AfxGetThread() return already zero, so no
`xor eax,eax` arm exists for THIS site); then twice
`CWnd *wnd = AfxGetThread() ? AfxGetThread()->GetMainWnd() : 0;` — first feeding
`((CMainFrame *)wnd)->SizeClient(0x320, 0x258)` (800 × 600, the game's native client size —
SizeClient @0x497cd0 is the 368 B member that resizes the frame's client), then feeding
`wnd->SetWindowPos(0, 0, 0, 0, 0, SWP_NOSIZE | SWP_NOZORDER)` (six args right-to-left:
flags 5 = 1|4 last-pushed-first); then `Free();` — the command releases itself through its
own vtable slot 7 (offset 0x1c), the TCommand idiom. Each ternary has the `xor eax,eax`
false-arm exactly where the target has it (sites 2 and 3; site 1 doesn't — the falsified
value is already in eax). All three GetMainWnd calls are slot 31 (0x7c) of the
CWinThread/CWinApp vtable — see anchor 5.

**The TGetOnTheScreenCommand class** — `class TGetOnTheScreenCommand : public TCommand {
private: virtual void Process(); }` — PRIVATE (the target's mangle @@EAEX = private virtual;
our first spelling said `protected:` and produced @@MAEXXZ — the mangle was the round's
second and last fix). sizeof stays 0x18: no own fields. The implicit ctor is never emitted
(the new-expression inlines it); the dtor/scaler COMDATs arrive because the TU constructs
the object (PostGetOnTheScreen). ??1 collapses to `mov [ecx],??_7CObject; ret` — the
umissionsub empty-dtor mechanism, implicit spelling.

**?DoIt@TCommand@@UAEXXZ** — the earlier-build map's "i MainFrm.obj" section lists exactly
this instance; the target body @0x498fc0 is `ret` + COMDAT padding. The original header's
DoIt was inline-empty in the TU's view. Spelled `void TCommand::DoIt() {}` in MainFrm.cpp —
ONE definition per link (the host carries no second copy; mcappcommand's canonical model
declares DoIt out-of-line and its TU emits none — the linked image resolves this instance
or mcappcommand's future copy, both being the same empty body).

## What the object emits beyond the round's members (expected, harmless)

The CObject/CWnd inline COMDATs the vtable and macro machinery pull: ?Serialize@CObject,
??3CObject, ?AssertValid@CObject, ?Dump@CObject, ??_GCObject, ?GetRuntimeClass@CObject,
??_7CObject@@6B@, ?DoDataExchange@CWnd — plus ~90 undefined externals (the CFrameWnd
vtable-slot lineage and the message-map base), resolved by nafxcw.lib and the host
stand-ins at link. The host.exe link runs and the object surface otherwise matches the
earlier-build map's expectations for this round's members (the TU literal
"D:\Epsilon\MainFrm.cpp" is NOT emitted — no decoded member references __FILE__ yet; it
belongs to ShowAssertDialog/the Break-style members).

## Evidence (build-a and build-b identical; a/b objects differ in exactly 1 byte = COFF timestamp)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` (verified before every
  evidence run and before the first byte read).
- Functions: 11; object compared 11, missing 0, raw_exact 1 (?DoIt — the 1-byte body),
  **exact_outside_relocations 11**, bytes 438/438 equal, relocation_bytes 152.
- Data: 6 rows (447 unmasked bytes compared, 447 equal; 1 raw exact + 3 exact outside
  relocations; the remaining 2 rows are all-pointer rows with every dword masked).
- Linked (diagnostic): compared 11, exact 1 (?DoIt), missing 0; every code member
  length-exact (see table).
- Artifacts: `.local/evidence/modules/{mainfrm-a.json, mainfrm-a-public.json,
  mainfrm-b.json, mainfrm-b-public.json, reports-mainfrm-a/, reports-mainfrm-b/,
  input_audit_mainfrm_private.json, input_audit_mainfrm_public.json}`. Input audit:
  0 byte arrays, 0 hex literals, 0 number arrays, 0 inline asm, 0 bytes found in reference;
  3 string literals (the two host record-name initializers "TCommand"/"TEvent" — 1 found in
  the reference — and the host's diagnostic string); host stand-in bodies recorded as such
  (the audit's empty/constant-return body counts).
- Build md5s: build-a/MainFrm.obj 0687cb33cb48042915b112a123cb27be, build-b
  0715151f2237c4630661b5879b9bc182; a/b differ in exactly 1 byte (COFF timestamp, offset 5).
- Source md5 before AND after both builds (identical): MainFrm.cpp 8473ae7e5e473d02ec52ea8
  b2b7d7775, decls.h 8c62c94be7ad6602702e14c9dfe013b2, host.cpp e8ec61796684b965d85fea53a
  56c08a7, tcommand.h/tobject.h = colink3/colink4 canonical copies (70a6b98b…, be00ccb6…).
- Drift: `hunt_drift.py .local/m5/modules/mainfrm MainFrm.obj mfr-r1-drift-end1` and
  `…-end2` — OK, OK (code identical; throwaway tags; canonical -a/-b never touched by
  wiping scripts).
- Probe history: mfr-r1-a0 (first build — 7 exact; the two @@-mangle/type fixes below),
  mfr-r1-a1 (private-Process mangle — 9 exact), mfr-r1-a2 (BYTE fd0_ — 11/11), mfr-r1-l0/l1/l2
  (host link fixes: const records, ??0TCommand stand-in), canonical mainfrm-a/mainfrm-b.
  Scratch: /tmp/opencode/mainfrm-boot/, builds under /mnt/c/Temp/openimp2/build/mfr-r1-*.

## Continuation notes (next lane)

The span is 0x497200..~0x4996c0 (+ the pre-CreateObject COMDAT trio 0x497960..0x4979b7,
not ours to claim). Pinned open members, cheapest first:

1. **OnPaletteChanged @0x498120 (28 B)**, **OnPaint @0x498a60 (26 B)**, **WinHelpA
   @0x498ab0 (36 B)**, **OnAdvanceCommand-or-kin @0x498190 (29 B)**, **OnCreate @0x497ca0**
   (Ghidra missed it; bound 0x497c7c..0x497cd0), **PreCreateWindow @0x497f80** (vtable slot
   25; also Ghidra-missed), **OnTestPal @0x497fe0**, **OnMcAppCommandMessage-or-kin
   @0x497fc0** — all small; the message-map pfn ILTs pin their entries.
2. **The five vv ON_COMMAND handlers** (0x8009 → 0x498190, 0x800c → 0x4981c0 (774 B — the
   big one), 0x800d → 0x4985a0, 0x8013 → 0x4985c0, 0x64 → 0x497fe0): the ID→name assignment
   in decls.h/MFrm.cpp is INFERRED (pfn are relocs — the object compare cannot see it; the
   semantics live in the undecoded bodies). Decode order should follow SIZE: 0x498190/29 B,
   0x4985a0, 0x4985c0, then the 774 B dispatcher.
3. **The three ON_MESSAGE handlers**: [17] 0x464 → 0x497fc0 (26 B), [18] 0x2420 → 0x498930
   (41 B), [19] 0xbc0 → 0x498970 (30 B — the receiver of PostGetOnTheScreen's command:
   expect `Process()`-then-delete; decode it WITH GetOnTheScreen's counterpart). The
   0x464/0x2420/0xbc0 ↔ name assignment is likewise inferred (documented in decls.h).
4. **GetOnTheScreen @0x499070 (430 B)**: builds an ostrstream with the 8 view-name strings
   ("TransportScreenView", "TerrainMapView", "DealBookView", "CityProductionView",
   "DiplomacyScreenView", "TradeScreenView", "OfferDeskView", "DipOfferDesk", "CitySiteView",
   "DEFUNCT CityCreationView") and the "Minor Nation %2d, %s"/"Great Power %2d, %s" formats
   (their `??_C@` literals will arrive with it); PostGetOnTheScreen's counterpart.
5. **ShowAssertDialog ×2** (0x499290 233 B = `@@YAXPADJ@Z`, 0x4993c0 318 B = `@@YAXPADJJ@Z`):
   the ASSERTION/" !@"/"0x"/"Error code was: " literals + `??6ostream`/`?flush`/`??_Dstrstream`
   inline COMDATs arrive with them; they carry the TU's `D:\Epsilon\MainFrm.cpp` literal
   (the ASSERTION reporter's __FILE__/line idiom — same family as includeview's Break).
6. **SizeClient @0x497cd0 (368 B)** — already called by our exact Process; reads the global
   byte at 0x759880 and branches on it (0xca0000 flag constants — probably a
   gRunInWindow/gDisplayMode byte owned by Epsilon.obj; the map shows `?gRunInWindow@@3_NA`
   there). Needs that global named (host stand-in) before its body can be spelled.
7. **SetBackgroundFillColor @0x498d30 (16 B)**: `push 9; mov [ecx+0xbc],0; call 0x6ac53e;
   ret` — the +0xbc writer; the callee is nafxcw (resolve by delta before spelling; the
   `push 9` is the second argument of the two-arg QAEXKK public).
8. **SetPalette @0x498160?** and **RegisterAmbitClass** (free function, @@YAPBDXZ — returns
   char*): both unpinned (the 0x498160 28 B slot is a candidate for SetPalette per map
   order); pin by xref from their callers, not gaps.
9. **The 6 B getter @0x4996b0** (`mov eax,0x759b3c; ret`) — reads a .data dword at
   0x759b3c; sits between ShowAssertDialog and the TU end. Identify before claiming (could
   be a gMainFrame accessor the assert-dialog family uses, or the next TU's leading
   function).
10. **The gap 0x498ed7..0x498fc0 (~233 B) and 0x498fc1..0x499070 (~174 B)** — unlisted by
    Ghidra; the ostream-family COMDATs and any TEvent/TCommand inline instances live there.
    Scan for function starts before trusting the map-order gaps (the cdib lesson: gap
    chains lie; pin by xref).
11. **Co-link**: this module DEFINES CMainFrame and TGetOnTheScreenCommand; no other
    module's decls may declare them (C3 class). The canonical tobject.h/tcommand.h are
    copied verbatim into src/ — keep them byte-identical when re-basing.
