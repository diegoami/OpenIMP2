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

## Round 2 (2027-01-02) — 18 of the 20 message-map/vtable handlers decoded; 17 EXACT + 1 near

Scope executed: the continuation map's 20 pinned handlers, cheapest-first. All 20 entries of
`?_messageEntries` are now pinned by their own ILT resolves (0x401000..0x40a000 thunks) — every
ID→handler assignment the bootstrap had marked INFERRED is CONFIRMED by the earlier-build map's
public names in `.local/evidence/map_symbols_private.jsonl` (64 MainFrm.obj rows; seg1 VA =
offset + 0x405B60 for the head of the TU; relative order pins the rest): 0x8009→OnAdvanceCommand
(0x498190), 0x800c→OnAmbitDeal (0x4981c0), 0x800d→OnAmbitWarp (0x4985a0), 0x8013→OnConductDiplomacy
(0x4985c0), 0x64→OnTestPal (0x497fe0), 0x464→OnMcAppCommandMessage (0x497fc0), 0x2420→OnAdvanceMessage
(0x498930), 0xbc0→OnShowScreenMessage (0x498970). The map also fixes the ACCESS: every afx_msg
handler is PROTECTED (IAE*), so the `//{{AFX_MSG` block moved under `protected:`. Every mangle in
decls.h now matches the map, with two documented exceptions (WinHelpA and SetBackgroundFillColor, below).

### Round-2 member table (new rows; verdicts after the semantic audits)

| member | target entry | built_stripped/target_stripped | verdict | state |
|---|---|---|---|---|
| `?OnCreate@CMainFrame@@IAEHPAUtagCREATESTRUCTA@@@Z` | 0x497ca0 | 30/30 | CLEARED (`fc0_=0;` then `CFrameWnd::OnCreate(lpcs) == -1 ? -1 : 0` — the target's inc/neg/sbb/neg/dec tail is the branchless ternary answering **−1/0**, NOT the 1/0 the first spelling guessed; caught by the byte compare, FIXED by the ternary) | **exact** 28/28 |
| `?PreCreateWindow@CMainFrame@@UAEHAAUtagCREATESTRUCTA@@@Z` | 0x497f80 | 37/37 | CLEARED (`style = WS_POPUP\|WS_CLIPCHILDREN; hMenu = 0; x = -1000; y = -1000;` then the base call; the −1000 constant hoisted once, x before y) | **exact** 44/44 |
| `?OnQueryNewPalette@CMainFrame@@IAEHXZ` | 0x498000 | 224/223 | CLEARED semantically; residual = /GX collation (below) | **near** 123/172, first diff @83 |
| `?OnPaletteChanged@CMainFrame@@IAEXPAVCWnd@@@Z` | 0x498120 | 43/43 | CLEARED (`!= this` → `!::IsChild(m_hWnd, pFocusWnd->GetSafeHwnd())` → `OnQueryNewPalette()`; USER32!IsChild IAT 0x76c564) | **exact** 36/36 |
| `?SetPalette@CMainFrame@@QAEPAVCPalette@@PAV2@@Z` | 0x498160 | 27/27 | CLEARED (swap +0xc0, re-realize, answer the old) | **exact** 24/24 |
| `?OnAdvanceCommand@CMainFrame@@IAEXXZ` | 0x498190 | 29/29 | CLEARED (`fc0_ = gX759890->GamePalette(); OnQueryNewPalette();`) | **exact** 17/17 |
| `?OnAmbitWarp@CMainFrame@@IAEXXZ` | 0x4985a0 | 14/14 | CLEARED (`gViewMgr->v23(0);` — vtable slot 23, one pushed arg) | **exact** 10/10 |
| `?OnMcAppCommandMessage@CMainFrame@@IAEJIJ@Z` | 0x497fc0 | 15/15 | CLEARED (`gAmbitApplication->Advance(); return 0;` — 0x492c90 = ?Advance@CAmbitApplication@@QAEXXZ, a map public) | **exact** 8/8 |
| `?OnTestPal@CMainFrame@@IAEXXZ` | 0x497fe0 | 11/11 | CLEARED (`gAmbitApplication->Advance();` — the tail jmp is VC5's TCO) | **exact** 8/8 |
| `?OnAdvanceMessage@CMainFrame@@IAEJIJ@Z` | 0x498930 | 38/38 | CLEARED (`gViewMgr->v18(wParam, gSimMgr->GetPlayerCountry()); return 0;` — slot 18 [vt+0x48]; the short return passes RAW in eax, no movsx) | **exact** 22/22 |
| `?OnShowScreenMessage@CMainFrame@@IAEJIJ@Z` | 0x498970 | 13/13 | CLEARED (`((TCommand *)lParam)->Process(); return 0;` — slot 10; the command Frees itself inside Process) | **exact** 14/14 |
| `?OnEraseBkgnd@CMainFrame@@IAEHPAVCDC@@@Z` | 0x4989d0 | 98/98 | CLEARED (`if (!gRunInWindow) return TRUE; gX759890->GamePalette()->SelectThyself(pDC, 0); ::GetClientRect(m_hWnd,&rect); pDC->FillSolidRect(&rect, fc4_); return TRUE;` — the arg pushes for SelectThyself hoisted above the GamePalette call, exactly as the target schedules) | **exact** 74/74 |
| `?OnPaint@CMainFrame@@IAEXXZ` | 0x498a60 | 26/26 | CLEARED (bare `CPaintDC dc(this);` — BeginPaint/EndPaint ctor/dtor stay out-of-line in nafxcw 0x6b5d88/0x6b5dfa) | **exact** 18/18 |
| `?OnChar@CMainFrame@@IAEXIII@Z` | 0x498a90 | 7/7 | CLEARED (`Default();` — CWnd::Default, 0x6a90c3; the three args stay on the stack, ret 0xc) | **exact** 4/4 |
| `?WinHelpA@CMainFrame@@UAEXKI@Z` | 0x498ab0 | 34/34 | CLEARED with a SYMBOL-NAME DELTA: the game's MFC headers named the CWnd virtual **WinHelpA** (nafxcw's vtable COMDATs reference `?WinHelpA@CWnd@@UAEXKI@Z`); this tree's afxwin.h names it WinHelp, so our override spells `WinHelp` and lands in the same slot 29 with identical bytes. Body: `if (Sub491bd0()) ::SendMessage(((CMainFrame *)Sub491bd0())->m_hWnd, WM_KEYDOWN, VK_F1, 0);` — F1 forwarded as a keydown (0x100/0x70/0) | **exact** 22/22 |
| `?OnActivate@CMainFrame@@IAEXIPAVCWnd@@H@Z` | 0x498af0 | 21/21 | CLEARED (pass-through `CFrameWnd::OnActivate(nState, pWndOther, bMinimized)` 0x6c03b6) | **exact** 17/17 |
| `?OnActivateApp@CMainFrame@@IAEXHPAUHTASK__@@@Z` | 0x498b20 | 35/35 | CLEARED (`Default();` then `if (gAmbitApplication != 0 && !gRunInWindow) gAmbitApplication->Sub4942d0(bActive);`) | **exact** 19/19 |
| `?SetBackgroundFillColor@CMainFrame@@QAEXXZ` | 0x498d30 | 18/18 | CLEARED — SIGNATURE CORRECTED AGAINST THE PINNED BYTES: the earlier-build map row `?SetBackgroundFillColor@@QAEKK@Z` (DWORD(DWORD)) belongs to an older signature; the pinned body takes NO stack argument (both callers — the unnamed windowed/full-screen helpers at 0x4975aa/0x4975bb — push nothing, the body ends in a plain `ret`). `fbc_ = 0; ShowWindow(SW_RESTORE);` (CWnd::ShowWindow 0x6ac53e, SW_RESTORE=9; the push scheduled between the store and the call) | **exact** 14/14 |

Round-1 members: all 11 remain **exact** after the round's edits (fc0_ retyped TCommand*→CPalette*;
the delete in the dtor is byte-identical for any CObject-derived static type — both vtable layouts
carry the deleting dtor at slot 1). Data rows: 6/6 clean (447/447 unmasked bytes; the 20 pfn
dwords and the 63+12 vtable slots stay relocation-masked).

### The three numbers (canonical mainfrm-a; b identical)

- OBJECT TOTAL: 29 code + 6 data rows measured, missing 0.
- EXACT-MEMBER COUNT: **28 of 29 code members exact outside relocations** (round 1: 11/11; +17).
- BYTES: 940/989 code bytes equal outside masks (344 relocation bytes), 447/447 data bytes.
- Lengths (§5, built_stripped vs target_stripped): every member length-exact EXCEPT
  `?OnQueryNewPalette` 224/223 (one trailing nop before the int3 pad).

### OnQueryNewPalette — the one member not closed

Semantics CLEARED (the body is right; the shape is one /GX collation away): null-check fc0_;
`CClientDC dc(this)` (ctor 0x6b5c20 = GetDC+Attach, dtor 0x6b5c92 = ReleaseDC — the EH-bearing
MFC inline stays out-of-line ✓); `msg = CWnd::GetCurrentMessage()` (0x6a908e); the force-background
flag = `msg->message == WM_PALETTECHANGED` (0x311 read at MSG+4); `SelectPalette(fc0_, flag)`
(0x6b4f07 → gdi32!SelectPalette via [this+4] = m_hDC); `::RealizePalette(dc's m_hDC)`
(gdi32!RealizePalette IAT 0x76bf6c — a BARE m_hDC read, no GetSafeHdc null-test, reproduced with
the CDCX derived-view accessor because the game's own MFC headers exposed the protected member);
re-select the old palette with TRUE; `if (!nRealized) return FALSE; ::InvalidateRect(m_hWnd, NULL, TRUE);
return TRUE`. Residual: the target hoists the /GX state-flip (`mov [esp+0x28],-1`) and the dtor's
this-LEA above the `test/jne`, our build repeats them in each arm — 49 differing bytes, all in
that 20-byte tail; four source shapes tried (`==0` early-return 123/172, `!=0` block 116/172 and
reorders the front, single-exit rejoin 30/172 region, ppal-local variants), the early-return form
is the best and keeps the front exact. Do not re-attempt blind; the lever is VC5's unwind collation,
probably the function's scope-table shape (in .rdata, uncompared).

### The 0x759880 global — NAMED (scope item 2)

`?gRunInWindow@@3_NA`, Epsilon.obj .data (map row), VA 0x759880 — a **bool** (the `_N` mangle; the
handlers read it with the byte test `A0/84`, a `BOOL` spelling produces the wrong 32-bit read —
caught and fixed). SizeClient is therefore UNBLOCKED for its next decode: the flag selects the
windowed path (GetWindowLong GWL_STYLE/GWL_EXSTYLE, AdjustWindowRectEx, SetWindowPos(0,0,0,w,h,
SWP_NOMOVE|SWP_NOZORDER|SWP_NOACTIVATE), GetWindowPlacement/SetWindowPlacement with
showCmd==SW_SHOWMAXIMIZED(3) guarded on the flag) — body mapped, not yet spelled this round.

### Other identities this round pinned (for the continuation)

- 0x492bf0 `?PostAdvance@CAmbitApplication@@QAEXXZ`, 0x492c20 `?PostQuit@@...` (WM_QUIT via
  AfxGetThread()->GetMainWnd()), 0x492c70 CAmbitApplication::OnAdvanceCommand (tail-jmps to
  Advance), 0x492c90 `?Advance@CAmbitApplication@@QAEXXZ` (Begin/EndWaitCursor + vcall on
  0x75a5b8's vtable slot 0x4c), 0x492d30 `?RestoreWaitCursor@@...` — the earlier-build map's
  Epsilon VAs are PINNED-IMAGE ACCURATE in this neighborhood.
- 0x491bd0 — unnamed Epsilon helper `AfxGetThread() ? AfxGetThread()->GetMainWnd() : 0`
  (stand-in `Sub491bd0`). 0x4942d0 — unnamed CAmbitApplication member, 16 B, compares +0xcc
  against 0x320 (800), called with bActive from OnActivateApp (stand-in `Sub4942d0`).
- 0x759890 = the CResourceMgr instance (unnamed in the map; sits between `theApp` and
  `gRunInWindow`); `?GamePalette@CResourceMgr@@QAEPAVCDibPalette@@XZ` @0x4ae740 is the lazy
  m_palette loader (resourcemgr r-pin). 0x75a5b8 = gSimMgr, 0x75a668 = gViewMgr
  (usimmgr/umulticountry r-pins), 0x760648 = gCountries, 0x7606a0 = gGreatPowers,
  0x760710 = gPowerIndex (udiplomacymgr r-pins).
- The dialog handlers' machinery is fully named: 0x489040 `??0CWarpToPhaseDialog@@QAE@PAVCWnd@@@Z`
  and 0x4892e0 `??0CConductDiplomacyDialog@@QAE@PAVCWnd@@@Z` (cheatdialogs r-pins; their vtable
  0x6f0ab8); the locals call CSplitDialog::Preheat 0x4b61e0 / DoModal 0x4b62d0 (== 1 = IDOK) /
  WashUp 0x4b6390; `CSliderCtrl::SetRange(0, 6, FALSE)` via 0x680b2a on a slider member at dialog
  +0x74 (TBM_SETRANGE/TBM_SETRANGEMAX 0x407/0x408); the long SendMessage series uses USER32
  SendMessageA (IAT 0x76c5dc) with msg 0x180 (the string-list register: lParam = the ten
  view-name literals 0x7476b8..0x747768) and 0x19a/0x186/0x188/0x199/0x182/0x405/0x400; OnAmbitDeal's
  tail and OnAdvanceMessage both reach gViewMgr slot 18 (two args).
- OnConductDiplomacy's loop: gCountries[0..5] with "Great Power %2d, %s" (0x7477c0) then
  gGreatPowers[0..21] with "Minor Nation %2d, %s" (0x7477a4) — CString empty-ctors 0x6a73f2,
  CString::Format 0x6a1816, ~CString 0x6a753d; the nation-name getter 0x4fef90 is UNNAMED
  (thiscall (CString&) on the country object, answers gEmptyString 0x75940c for null) — stand-in
  needed. Its assert: `if (dword_759a98 == 0) Break("D:\\Epsilon\\MainFrm.cpp", 0x1bc)` —
  0x499f50 = the cdib r5 `Break(file,line)` ✓ named; 0x759a98 still unnamed (stand-in).
- 0x403af8/0x4074eb/0x404ff2/0x40a81c = the four ILTs behind the dialog locals (ctor/Preheat/
  DoModal/WashUp). 0x6be946/0x680abb/0x6a8453 = the dialogs' three stack dtor-family calls.
- UNCLAIMED keyless/static regions of this TU (same treatment as the round-1 0x497960 trio):
  0x498b60..0x498d30 (~460 B: the windowed/full-screen toggle family incl. the gRunInWindow
  toggle and two SizeClient(800,600) callers) and 0x498990..0x4989d0 (a 40-B +0xc4 setter with
  InvalidateRect). Not in the earlier-build map's publics; invisible to the evidence machinery.

### Continuation (next lane)

1. **OnAmbitDeal @0x4981c0 (774 B)** and **OnConductDiplomacy @0x4985c0 (693 B)** — every callee
   named (above); spell as dialog-local + SendMessage sequence. The unknowns to stand in: the
   nation-name getter 0x4fef90, dword 0x759a98, the dialog classes' member views (slider at +0x74,
   m_hWnd read via [esp+0xc0]/[esp+0xb0] homes). EH states 0..8 choreography per body.
2. **GetOnTheScreen @0x499070 (430 B)** — the ten `??_C@` literals (their map rows exist: seg3
   0x35d0..0x3680), "Minor Nation %2d, %s"/"Great Power %2d, %s", ostrstream; pairs with
   OnShowScreenMessage (done).
3. **ShowAssertDialog ×2 @0x499290/0x4993c0** (`@@YAXPADJ0@Z`/`@@YAXPADJJ@Z`) — ASSERTION/
   " !@"/"0x"/"Error code was: " literals + ostream COMDATs; carry the TU's
   `D:\Epsilon\MainFrm.cpp` literal (map row seg3 0x36a0 ✓ this TU emits it via these).
4. **SizeClient @0x497cd0 (464 B)** — unblocked (gRunInWindow named); mapped, not spelled.
5. **RegisterAmbitClass @ (map-ordered between SizeClient and PreCreateWindow)** — the two unnamed
   fragments 0x497ea0..0x497f02 and 0x497f02..0x497f80; the free `@@YAPBDXZ` (returns const char*).
6. OnQueryNewPalette's /GX collation residual (above).

### Evidence, builds, drift

- Target sha256 verified before every read/evidence run:
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Canonical builds `mainfrm-a` / `mainfrm-b` (/O2 /Ob2 via build.sh; sources staged to
  D:\Epsilon). Build md5s: MainFrm.obj a=f91cbf0835428937b3becb9d82356542,
  b=b33605d35452743720ba07e22d2e8480 — the two objects differ in exactly 1 byte (COFF timestamp,
  offset 5). Object sha256s a=ed6d1748…, b=2064e29a…; host.exe sha256 a=a243cb46…, b=6a79dc4f…
  (identities above). Canonical outputs copied into the module's build-a//build-b (the drift
  script compares against build-a; the first drift run reported DRIFT against the STALE round-1
  object before the copy — operational note for the next lane).
- Source md5s identical before and after both builds: MainFrm.cpp db0942a786dc4c595e428e5a243205cf,
  decls.h d479793c4f05e9348ef69424af70250f, host.cpp 8844b198bef461510a0fc926be8f9de5,
  tcommand.h/tobject.h unchanged (70a6b98b…, be00ccb6…).
- Evidence regenerated for both builds: `.local/evidence/modules/mainfrm-{a,b}.json` (+ -public,
  reports-mainfrm-{a,b}/ 35 rows each), members.json grown 17→35 rows.
- Input audit regenerated: 0 byte arrays, 0 hex literals, 0 number arrays, 0 inline asm, 0 bytes
  found in reference, 0 placeholder markers; host.cpp's 30 empty + 8 constant-return stand-in
  bodies recorded as such; strings 3 (the host record names/diagnostic; 1 in reference).
- Drift: `hunt_drift.py … MainFrm.obj mfr-r2-drift-end1/end2` — **OK, OK** (throwaway tags;
  canonical -a/-b never wiped). Start-of-round drift also OK.
- Probe history: mfr-r2-b1 (the scratch tag for the decode loop; ~8 rebuilds as the spellings
  converged — OnCreate ternary, gRunInWindow bool, SetBackgroundFillColor signature, the
  OnQueryNewPalette shapes). Scratch: /tmp/opencode/mainfrm/ (snap-r2-1-prebatch1,
  snap-r2-2-precanonical snapshots; r2dump/r2span/r2identify/r2diff probe scripts).

## Round 3 (2027-01-02) — 4 remaining live members decoded (1 EXACT + 3 length-exact near); earlier-build map archaeology resolves `GetOnTheScreen` and `ShowAssertDialog ×2` as ICF-folded/dead copies

### Key map-vs-pinned-image findings (before coding)

1. **`?GetOnTheScreen@CMainFrame@@QAEXXZ` and `?ShowAssertDialog ×2` do NOT exist in `MainFrm`'s pinned-image span**:
   - In the earlier-build map (`map_symbols_private.jsonl`, delta `+0x4be0`), `?GetOnTheScreen@CMainFrame@@QAEXXZ` sat at `0x498d80` (where the pinned image has `SetBackgroundFillColor`, `PostGetOnTheScreen`, `Process`, and keyless static-init thunks `0x498f70..0x498fad`).
   - The Round-1/2 note attributing `0x499070` (430 B) to `CMainFrame::GetOnTheScreen` and `0x499290`/`0x4993c0` to `ShowAssertDialog ×2` was an ICF/offset collision: **`0x499070` (430 B)**, **`0x499290` (233 B)**, and **`0x4993c0` (318 B)** are **byte-identical copies of `MapIO.obj`'s** `MakeMapIODibSection`, `CreateMapDrawing`, and `CreateMapFromDrawing` (already exact in `.local/m5/modules/mapio/`, calling `CDib::CDib(CSize(0xd9,0x78),8)` @0x485520, `CreateSection` @0x4866d0, `UsePalette` @0x485f50, `CreateOutline` @0x486a40). Zero callers in `.text` reference `0x499070`/`0x499290`/`0x4993c0`.
   - The real `ShowAssertDialog` bodies (emitting the `ASSERTION` / `" !@"` / `"0x"` / `"Error code was: "` literals) live in `CheatDialogs.obj`'s span at **`0x48b550`** (`@@YAXPADJ0@Z`) and **`0x48b760`** (`@@YAXPADJJ@Z`), referencing `.data` literals at `0x7471a8..0x7471bc`. Those strings were ICF-folded across TUs into one winning copy in the pinned image.
   - All 13 of `MainFrm.obj`'s own `??_C@` string literals (`CMainFrame`, the 10 view names, `D:\Epsilon\MainFrm.cpp`, `Minor Nation %2d, %s`, `Great Power %2d, %s`) are now emitted in `MainFrm.obj`'s `.data` section (via `OnAmbitDeal` and `OnConductDiplomacy`), and `D:\Epsilon\MainFrm.cpp` is referenced directly by `OnConductDiplomacy`'s `Break` call (line `0x1bc` = 444).
2. **`?RegisterAmbitClass@@YAPBDXZ` is ONE 167-byte function** (`0x497ea0..0x497f47`, not two fragments) registering the window class `"AmbitCadreEgout"` (`0x747690`, pooled from Epsilon.obj).
3. **`?SizeClient@CMainFrame@@QAEXHH@Z` is 368 bytes padded (`367` stripped)** (`0x497cd0..0x497e3f`, not 464 B).

### Round-3 member table (4 new rows added to `members.json`: 29 → 33 code members)

| member | target entry | built_stripped / target_stripped | verdict | state |
|---|---|---|---|---|
| `?OnConductDiplomacy@CMainFrame@@IAEXXZ` | 0x4985c0 | **697 / 697** | CLEARED (outer `for (;;)` loop constructing `CConductDiplomacyDialog dlg(0)`, `Preheat()`, two loops `i=0..5` `"Great Power %2d, %s"` and `if (i < 22)` `i..21` `"Minor Nation %2d, %s"` with `TCountry::Sub4fef90` @0x4fef90, inline `CConductDiplomacyDialog` `SendMessage` helpers for `0x180`/`0x19a`/`0x182`/`0x186`, `GetPlayerCountry()` @0x5fb190, `DoModal() != 1` → `gAmbitApplication->PostAdvance(); return;`, else `if (!gX759a98) Break("D:\\Epsilon\\MainFrm.cpp", 0x1bc);` and loop — matches all 9 EH states 0..8 and both epilogues; `call_targets.py`: 24/24, 0 findings) | **EXACT** 533/533 |
| `?RegisterAmbitClass@@YAPBDXZ` | 0x497ea0 | **167 / 167** | CLEARED (`if (!gX759a94)` lazy `WNDCLASS` init: `memset`, `DefWindowProc`, `AfxGetInstanceHandle()`, `LoadCursor(0, IDC_ARROW)`, `style = 0x02000200`, `GetStockObject(NULL_BRUSH)`, `"AmbitCadreEgout"`, `wndcls.hIcon = LoadIcon(AfxGetResourceHandle(), MAKEINTRESOURCE(0x7a01))`, fallback `if (wndcls.hIcon == 0) wndcls.hIcon = LoadIcon(0, IDI_WINLOGO)` [0x7f00], `gX759a94 = AfxRegisterClass(&wndcls)`, return `gX759a94 ? "AmbitCadreEgout" : 0`; `call_targets.py`: 3/3, 0 findings) | **near** 122/123, single-byte branch displacement delta `@126` (`05` vs `00` — target pools `IDI_WINLOGO` with `IDC_ARROW` as `0x7f00`) |
| `?OnAmbitDeal@CMainFrame@@IAEXXZ` | 0x4981c0 | **774 / 774** | CLEARED (`CWarpToPhaseDialog dlg(0)` @0x489040, `Preheat()`, `m_slider.SetRange(0, 6, FALSE)` @0x680b2a, `SendMessage` `0x405` with `gSimMgr->f06_` [+0x06], 10 `0x180` view-name inserts in reverse map order, 10 `0x19a` item-data sets, `0x186` top-index 4, `if (dlg.DoModal() == 1)` → `0x400`, `0x188` (`sel`), `0x199` (`item`), `gViewMgr->v18(item, (short)sel)`; inline `~CSplitDialog` emits all 3 member dtors + `if (f64_) WashUp()` + `~CDialog`; `call_targets.py`: 8/8, 0 findings) | **near** 659/670, length-exact; residual = 11 B at `@620..630` (register/spill swap `edx`/`eax` around the 3rd `SendMessage` in the `DoModal()==1` arm) |
| `?SizeClient@CMainFrame@@QAEXHH@Z` | 0x497cd0 | **326 / 367** | FIXED / documented MFC4.2-vs-target inline delta (body: `fd0_=0`, `if (!gRunInWindow)` `ModifyStyle(0, 0xca0000, 0); ModifyStyle(0x200, 0, 0)` else `ModifyStyle(0xca0000, 0, 0); ModifyStyle(0, 0x200, 0)`, `if (GetMenu() != 0) { GetMenu()->DestroyMenu(); SetMenu(0); }`, `GetWindowLong(GWL_STYLE/GWL_EXSTYLE)` + `AdjustWindowRectEx` + `SetWindowPos(..., 0x16)`, `GetWindowPlacement`, `if (!gRunInWindow && wp.showCmd != SW_SHOWMAXIMIZED) { wp.showCmd = 3; SetWindowPlacement(&wp); return; }`, else update `rcNormalPosition`, `showCmd = 1`, `ptMaxPosition = (0,0)`, `SetWindowPlacement(&wp)`) | **near** 54/308 (`call_targets.py`: 9 vs 12 — see wall note below) |

### The three numbers (before → after, canonical `mainfrm-a` / `mainfrm-b`)

- **OBJECT TOTAL**: 29 → **33 code members** measured (missing 0) + 6 data rows (447/447 unmasked bytes equal, unchanged).
- **EXACT-MEMBER COUNT**: **28/29 → 29/33** code members exact outside relocations (zero regressions on the 28 previously exact members; `+1` exact: `OnConductDiplomacy` 533/533).
- **UNMASKED CODE BYTES**: **940/989 → 2,308/2,623** (`+1,368` equal unmasked bytes; relocation bytes 344 → 716).
- **LENGTHS (§5, `built_stripped` vs `target_stripped`)**:
  - All 28 Round-1/2 exact members + `OnConductDiplomacy` (697/697): exact.
  - `RegisterAmbitClass`: **167/167** (length-exact).
  - `OnAmbitDeal`: **774/774** (length-exact).
  - `OnQueryNewPalette`: 224/223 (unchanged from Round 2; 123/172).
  - `SizeClient`: 326/367 (41 B shorter due to the `GetMenu()` inlining difference below).

### Walls / residuals documented (do not grind blindly)

1. **`SizeClient` (`GetMenu()` inlining delta, `call_targets.py` 9 vs 12)**: the target calls `0x6c0799` (`mov eax, [ecx+0x98]; ret` — an out-of-line `CWnd::GetMenu()` in the target's MFC headers, returning the `CMenu*` at `+0x98`) **three times** (once for `if (GetMenu() != 0)`, once for the `0x200` call, once for the `0x300` call). In our VC5 SP3 MFC headers (`afxwin2.inl:55`), `CWnd::GetMenu()` is `_AFXWIN_INLINE` `{ return CMenu::FromHandle(::GetMenu(m_hWnd)); }`, so VC5 inlines `::GetMenu(m_hWnd)` + `CMenu::FromHandle` and CSE-collapses the calls. Because `0x6c0799` is not a public `nafxcw` symbol in our header set, `SizeClient` cannot emit those 3 calls without a foreign out-of-line declaration; the current spelling preserves the semantics (`DestroyMenu()` + `SetMenu(0)`).
2. **`RegisterAmbitClass` (122/123, length-exact 167/167)**: the sole differing byte is `@126` (`05` vs `00` in `push 0x7f05` vs `push 0x7f00`). In the target, `::LoadIcon(0, 0x7f00)` reuses the pooled constant `0x7f00` from `::LoadCursor(0, IDC_ARROW)` because `IDI_WINLOGO` in the game's SDK headers was `0x7f00` (same numeric value as `IDC_ARROW`), whereas our VC5 headers define `IDI_WINLOGO = 32517` (`0x7f05`).
3. **`OnAmbitDeal` (659/670, length-exact 774/774)**: the sole 11-byte residual (`@620..630`) is VC5 choosing `eax` instead of `edx` for `dlg.m_list.m_hWnd` on the 3rd `SendMessage` (`0x199`) inside `if (dlg.DoModal() == 1)` (all 30 preceding `SendMessage` calls, the entire `/GX` unwind sequence with states `0, 1, 2, 3, -1`, and the epilogue are byte-exact).
4. **`OnQueryNewPalette` (123/172, 224/223)**: verified with `dc.RealizePalette()` (eliminating `CDCX::HdcOf`); tried 6 additional control-flow shapes (`if (fc0_) { ... }`, `BOOL ret = FALSE`, `if/else`, nested scope, `UINT`/`int`, `>0`) — none hoisted `/GX` state `-1` above `jne`. Confirmed `/GX` collation wall; stop.

### Evidence, builds, input audit, drift

- Target sha256 verified before reading/evidence:
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Staging safety: compiled via `/tmp/opencode/mainfrm/r3_build.sh`, copying ONLY `decls.h`, `MainFrm.cpp`, `host.cpp`, `tcommand.h`, `tobject.h` to `/mnt/c/Temp/openimp2/src-d/Epsilon/` (no wildcard copies touching sibling lanes). Canonical builds `mainfrm-a` and `mainfrm-b` ran sequentially with `/O2 /Ob2`, outputs copied to `.local/m5/modules/mainfrm/build-{a,b}/`.
- Build md5s / sha256s:
  - `build-a/MainFrm.obj`: md5 `eac12e63f133fd6c6a5b797c78c8214e`, sha256 `998391f690b0e88fcbab721cb31d60393587517f9efa410c5efb0b3ebb5c23a6` (35,479 B)
  - `build-b/MainFrm.obj`: md5 `52063ddcaca78bae0865dd2fcf84a1d7`, sha256 `f457c391a1591532029a7570b3ebdfdd390f83da13c4e9feb50c4cce7159926f` (35,479 B) — a/b differ in exactly 1 byte (COFF timestamp at offset 4).
  - `build-a/host.exe`: sha256 `7d6d17f27bef04578ecb10df6dacde39bb408dd813db22204d172bd416eff25d` (347,648 B); `build-b/host.exe`: sha256 `0eb3962ec5ce17779659424dcd794ffe42fddbf23261049a38d8a825e7f982f2`.
- Source md5s identical before and after both canonical builds: `MainFrm.cpp` `71d4b87671337c47d5a1e8db086afd60`, `decls.h` `e097e47de43d51ca2bb2dc3ecdfa9e44`, `host.cpp` `73bc15f0914f57eb93b8d78b8753b9ca`, `tcommand.h` `70a6b98ba625ea89085ca06434ed8507`, `tobject.h` `be00ccb6d77b59fa5db86c5bb192ff13`.
- Evidence regenerated for both `a` and `b` (`.local/evidence/modules/mainfrm-{a,b}.json`, `-public`, `reports-mainfrm-{a,b}/`, `members.json` 35 → 39 rows).
- Input audit regenerated (`input_audit_mainfrm_{private,public}.json`): 0 byte arrays, 0 hex literals, 0 number arrays, 0 inline asm, 0 bytes found in reference, 0 placeholder markers; 17 string literals (15 found in reference; 2 host record names).
- Drift: start `mfr-r3-drift-start` OK; end `mfr-r3-drift-end1` OK, `mfr-r3-drift-end2` OK.
- Snapshots: `/tmp/opencode/mainfrm/snap-r3-0-start`, `snap-r3-1-batch1`, `snap-r3-2-precanonical`.

### Continuation notes

- **All live public members of `MainFrm.obj` in the pinned image are now decoded**: 29/33 exact outside relocations, 31/33 length-exact (including `OnConductDiplomacy` 533/533 EXACT, `OnAmbitDeal` 659/670 length-exact, `RegisterAmbitClass` 122/123 length-exact), plus the two documented walls (`OnQueryNewPalette` `/GX` collation, `SizeClient` MFC4.2 inline `GetMenu()` delta).
- If a future lane ever revisits `mainfrm`, the only two plausible micro-targets are: (a) `RegisterAmbitClass`'s 1-byte `0x7f00` fallback constant (only if willing to pass `IDC_ARROW` or a shared constant, which is semantically slightly off for `LoadIcon` vs SDK `IDI_WINLOGO` — NOT recommended under §5 semantics-over-proxy), and (b) `OnAmbitDeal`'s 11-byte `edx`/`eax` swap on the final `SendMessage`. Otherwise `mainfrm` is ready for integration at 29/33 exact (31/33 length-exact, 0 call-target discrepancies on all 4 new members except the documented `SizeClient` MFC header inline delta).
