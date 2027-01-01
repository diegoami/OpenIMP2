# UPageView.obj module result (private) — complete: 47/47 exact outside relocations

Complete: all 47 code members match the pinned image outside relocation sites in the
object (47/47, 2,699/2,699 unmasked bytes equal, 460 relocation bytes; 13 raw exact,
i.e. every no-relocation function is byte-for-byte). The last residual,
`?SetTheTextStyle@TTextLine@@QAEXFFFFFF@Z` at `0x5c5730` (74 bytes), is now exact:
the candidate keeps the local `RGBColor` in a dedicated 4-byte frame `push ecx` ...
`pop ecx` exactly like the target, because `SetBig` stores `alpha` first (see the
`SetTheTextStyle` note below). All 16 map data objects are accounted for, no data
object is missing, and the two clean builds agree apart from COFF/PE/map timestamps.

## File inventory

- `.local/m5/modules/upageview/src/decls.h` — declarations for `TObject` through `TView`
  and the unit's own classes (`TLineData`, `TBook`, `TPageCorner`, `TPageView`,
  `TPictureLine`, `TTextLine`), their base classes (`TColorKeyPicture`, `TNoHilitePicture`),
  list classes (`TList`, `TSortedList`, `TLongintList`, `CListStub`, `TLongintFields`),
  `RGBColor`/`TextStyle`, and external functions/globals
- `.local/m5/modules/upageview/src/UPageView.cpp` — pure-C++ candidate definitions in
  target code order (47 members; no `__asm`, no `_emit`, no byte arrays)
- `.local/m5/modules/upageview/src/host.cpp` — host link definitions for external base
  classes, list classes, `TStaticText`, `CSubViewIterator`, `TSimMgr`, globals and
  `Frog*` helpers, runtime-class records and a small `main` retaining the module code
- `.local/m5/modules/upageview/compile.sh`, `build.sh` — isolated `D:\upv` staging,
  `D:\upv\tmp` temp, tags `upv-a2` / `upv-b2`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2`
  and `nafxcw.lib winmm.lib user32.lib`
- `.local/m5/modules/upageview/members.py`, `members.json` — 47 code rows + 16 data rows
- `.local/m5/modules/upageview/build-a/`, `build-b/` — copied build outputs (upv-a2/b2)

Evidence (`.local/evidence/modules/`):
- `upageview-a.json`, `upageview-a-public.json`, `upageview-b.json`, `upageview-b-public.json`
- `reports-upageview-a/` (63 linked reports), `reports-upageview-b/` (63 linked reports)
- `input_audit_upageview_private.json`, `input_audit_upageview_public.json`

## Placement and reconstructed source shapes

- `units.py UPageView.obj`: map-to-image code shift `0xcf00`; image
  `0x5c4630..0x5c5877` (4,679 bytes), 46 listed entries and 47 real code functions
  (including unlisted destructor `??1TPageView` at `0x5c4ce0`, size 5); listed bodies
  3,154 bytes, all 47 bodies 3,159 bytes; 16 data symbols in the map.
- Data shifts: rdata `+0xf188` for class records and vtables (`TLineData` record at
  `0x7098b8`, ..., `TTextLine` vtable at `0x709c28`), strings `+0x1020c` (`TTextLine`
  at `0x74da60` through `TLineData` at `0x74daa0`).
- Class shapes: `TLineData : TObject` (size `0x10`, vtable 12 slots);
  `TBook : TPicture` (`0x9c`, fields `+0x94`, `+0x98`); `TPageCorner :
  TColorKeyPicture` (`0x9c`); `TPageView : TView` (`0x88`; shorts `+0x64/+0x66/+0x68`,
  longs `+0x6c..+0x78`, `TList*` `+0x7c/+0x80`, `TLongintList*` `+0x84`);
  `TPictureLine : TLineData` (`0x14`); `TTextLine : TLineData` (`0x20`,
  `CStr255` at `+0x10`, `TextStyle` at `+0x14`, `short just_` at `+0x1e`).
  `RGBColor` is four bytes; `RGBColor(ulong)` stores one dword; the three-short
  constructor and `SetBig` store the high byte of each short and zero alpha.
- `TTextLine::SetTheTextStyle(short...)`: the body
  `RGBColor color; color.SetBig(red, green, blue); style_.face = face; style_.size =
  size; style_.style = style; style_.color = color;` reproduces the target's instruction
  sequence and register order exactly, and since the residual closed it also reproduces
  the target's frame choice. What closed it: `RGBColor::SetBig` stores `alpha = 0`
  FIRST (`alpha = 0; red = r >> 8; green = g >> 8; blue = b >> 8;`). That gives `color`
  a first definition that reads no argument, placed in the intermediate stream before
  any of the six incoming arguments is consumed; every argument slot therefore overlaps
  `color`'s live range, VC5's dead-argument-slot scavenge has no eligible slot, and C2
  allocates the dedicated 4-byte frame with `push ecx` ... `pop ecx` (ecx holds `this`
  and is restored). The scheduler then hoists the three byte loads above the alpha
  store, so the emitted stream is identical to the target's 74 bytes
  `51 33 c0 33 d2 ... 59 c2 18 00`: object comparison 74/74 equal, 0 relocation bytes,
  exact; linked comparison exact with padding at `0x4030f0`. With the previous
  byte-order `SetBig` (`red, green, blue, alpha`) the first definition of `color`
  consumed `red`'s byte, `red`'s slot became eligible, and C2 scavenged it
  (`color` at `[esp+0x10]`, no push) — shifted one byte / four stack-offset bytes
  throughout (0/74 equal).
- Earlier shapes tried for the dedicated slot before the closing one (all compiled with
  `/O2 /Ob2` in scratch copies or `testvar.cpp`, preserving the same 6-short thiscall
  signature and field offsets): `RGBColor` local with declaration/scope/statement-order
  permutations, inner blocks,
  `for`/`while`/`do`/`switch`/`goto`/dead-after-return wrappers; pointers/references to
  the local, one-element arrays, unions, wrappers and derived classes, `register`,
  `const`, and `volatile` locals/fields/parameters; direct three-short constructor,
  `RGBColor(red,green,blue)` temporary assignment, `color = RGBColor(...)`, copy/dtor/
  assignment-operator variants, helper functions returning `RGBColor` by value (before
  and after the caller), by-value/by-reference helpers and chains of helpers defined
  after the caller (depths 1-5) to vary C2 inline rounds; dead member reads/writes,
  self/zero `memcpy`/`memmove`/`memset`/`memcmp`, `_alloca`, dead address comparisons and
  redundant `SetBig`/field writes; flag/pragmas tested: `/O1`, `/O2`, `/Ox`, `/Ot`,
  `/Os`, `/Oy`, `/Ob1`, `/Ob2`, `/Oa`, `/Ow`, `/Og-`, `/G5`, `/G6`, `/GB`, `/G4`,
  `/Gs`, `/Gy`, `/Gf`, `/Gi`, `/GR`, `/GR-`, `/Zp1`, `/Zp4`, `/Zp8`, `/Zi`, `/Z7`, `/GS`,
  `/GX`, `/EHa`, `/GZ`, `/Ge`, `/Gc`, `/Gm`, `/Gd`, `/Gv`, `/Gh`, and per-function
  `#pragma optimize` letter on/off probes. None kept the local in a frame while leaving
  the 74-byte instruction stream exact. A minimal two-type harness
  (`D:\upv\t0.cpp`) reproduces both behaviours from `RGBColor` + `TextStyle` +
  a padded `TTextLine` alone: byte-order `SetBig` gives the scavenged slot, alpha-first
  `SetBig` gives the exact 74 target bytes.
- `TObject::TObject()` carries compile-time-only declarations in its inline body (all
  optimized away) so that `/O2 /Ob2` reproduces the target's selective base-constructor
  inlining in `TPageView::DoPostCreate` (call to `TObject::TObject` at the first
  `new TList`, inlined vtable store at the second).
- `TPageView::ShowPage` reproduces the target loop structure (explicit condition at the
  top, `short t = extent_.x / pageLines_` intermediate, `SimpleVPoint point(x, y)` inside
  the else branch) and matches all 367 bytes exactly, including the 4-byte stack layout.
- `TPageView::GetLineData` is implemented in `AmbitDoc.obj` in the target, not in this
  unit; the host supplies it for the vtable/link and no duplicate candidate function is
  emitted in `UPageView.obj`.
- `CalculatePageStarts` includes the target's `else { y += (short)line->location_.y; }`
  branch; `TBook::DoEvent` uses an `unsigned long` loop variable; `TBook::ShowPage` uses
  the target's inverted `view->pageLines_ + page > pageCount_` guard; `TPageCorner::
  HandleMouseDown` uses the shared return-zero `else if` form; `TList` slot names
  (`Release` slot 22, `RemoveAll` slot 23) and `TLongintFields` initialization order are
  as observed.

## Member table (63 rows: 47 code + 16 data)

| # | name | entry | size | kind | object reloc bytes |
|---|------|-------|------|------|--------------------|
| 1 | `?CreateObject@TLineData@@SGPAVCObject@@XZ` | 0x005c4630 | 24 | code | 2 |
| 2 | `?GetRuntimeClass@TLineData@@UBEPAUCRuntimeClass@@XZ` | 0x005c4660 | 6 | code | 1 |
| 3 | `??0TLineData@@QAE@XZ` | 0x005c4680 | 9 | code | 1 |
| 4 | `??_GTLineData@@UAEPAXI@Z` | 0x005c46a0 | 30 | code | 2 |
| 5 | `??1TLineData@@UAE@XZ` | 0x005c46d0 | 7 | code | 1 |
| 6 | `?ILineData@TLineData@@QAEXFFAAVSimpleVPoint@@@Z` | 0x005c46f0 | 36 | code | 0 |
| 7 | `?InstallViews@TLineData@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 0x005c4730 | 3 | code | 0 |
| 8 | `?RemoveViews@TLineData@@UAEXXZ` | 0x005c4750 | 1 | code | 0 |
| 9 | `?CreateObject@TBook@@SGPAVCObject@@XZ` | 0x005c4770 | 123 | code | 8 |
| 10 | `?GetRuntimeClass@TBook@@UBEPAUCRuntimeClass@@XZ` | 0x005c4810 | 6 | code | 1 |
| 11 | `?DoPostCreate@TBook@@UAEXPAVTDocument@@@Z` | 0x005c4830 | 95 | code | 3 |
| 12 | `?DoEvent@TBook@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z` | 0x005c48b0 | 135 | code | 2 |
| 13 | `?ShowPage@TBook@@QAEXJ@Z` | 0x005c4970 | 178 | code | 0 |
| 14 | `?CreateObject@TPageCorner@@SGPAVCObject@@XZ` | 0x005c4a60 | 83 | code | 7 |
| 15 | `?GetRuntimeClass@TPageCorner@@UBEPAUCRuntimeClass@@XZ` | 0x005c4ae0 | 6 | code | 1 |
| 16 | `?HandleMouseDown@TPageCorner@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z` | 0x005c4b00 | 98 | code | 2 |
| 17 | `?CreateObject@TPageView@@SGPAVCObject@@XZ` | 0x005c4b90 | 135 | code | 8 |
| 18 | `?GetRuntimeClass@TPageView@@UBEPAUCRuntimeClass@@XZ` | 0x005c4c50 | 6 | code | 1 |
| 19 | `??0TPageView@@QAE@XZ` | 0x005c4c70 | 44 | code | 2 |
| 20 | `??_GTPageView@@UAEPAXI@Z` | 0x005c4cb0 | 30 | code | 2 |
| 21 | `??1TPageView@@UAE@XZ` | 0x005c4ce0 | 5 | code | 1 |
| 22 | `?DoPostCreate@TPageView@@UAEXPAVTDocument@@@Z` | 0x005c4d00 | 270 | code | 15 |
| 23 | `?AddLine@TPageView@@UAEXPAVTLineData@@@Z` | 0x005c4e60 | 19 | code | 0 |
| 24 | `?AddHeader@TPageView@@UAEXPAVTLineData@@@Z` | 0x005c4e90 | 16 | code | 0 |
| 25 | `?RemoveViews@TPageView@@UAEXXZ` | 0x005c4eb0 | 110 | code | 5 |
| 26 | `?CalculatePageStarts@TPageView@@UAEXXZ` | 0x005c4f40 | 241 | code | 0 |
| 27 | `?ShowPage@TPageView@@UAEXF@Z` | 0x005c5080 | 367 | code | 0 |
| 28 | `?Clear@TPageView@@UAEXXZ` | 0x005c5250 | 53 | code | 0 |
| 29 | `?Free@TPageView@@UAEXXZ` | 0x005c52a0 | 54 | code | 1 |
| 30 | `?CreateObject@TPictureLine@@SGPAVCObject@@XZ` | 0x005c52f0 | 24 | code | 2 |
| 31 | `?GetRuntimeClass@TPictureLine@@UBEPAUCRuntimeClass@@XZ` | 0x005c5320 | 6 | code | 1 |
| 32 | `??0TPictureLine@@QAE@XZ` | 0x005c5340 | 9 | code | 1 |
| 33 | `??_GTPictureLine@@UAEPAXI@Z` | 0x005c5360 | 30 | code | 2 |
| 34 | `??1TPictureLine@@UAE@XZ` | 0x005c5390 | 7 | code | 1 |
| 35 | `?IPictureLine@TPictureLine@@QAEXFFAAVSimpleVPoint@@F@Z` | 0x005c53b0 | 45 | code | 0 |
| 36 | `?InstallViews@TPictureLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 0x005c53f0 | 121 | code | 7 |
| 37 | `?CreateObject@TTextLine@@SGPAVCObject@@XZ` | 0x005c5490 | 125 | code | 9 |
| 38 | `?GetRuntimeClass@TTextLine@@UBEPAUCRuntimeClass@@XZ` | 0x005c5530 | 6 | code | 1 |
| 39 | `??0TTextLine@@QAE@XZ` | 0x005c5550 | 87 | code | 7 |
| 40 | `??_GTTextLine@@UAEPAXI@Z` | 0x005c55d0 | 30 | code | 2 |
| 41 | `??1TTextLine@@UAE@XZ` | 0x005c5600 | 62 | code | 6 |
| 42 | `?ITextLine@TTextLine@@QAEXFFAAVSimpleVPoint@@FF@Z` | 0x005c5650 | 104 | code | 2 |
| 43 | `?SetText@TTextLine@@QAEXAAVCStr255@@@Z` | 0x005c56e0 | 16 | code | 1 |
| 44 | `?SetTheTextStyle@TTextLine@@QAEXAAVTextStyle@@@Z` | 0x005c5700 | 28 | code | 0 |
| 45 | `?SetTheTextStyle@TTextLine@@QAEXFFFFFF@Z` | 0x005c5730 | 74 | code | 0 |
| 46 | `?SetTheJustification@TTextLine@@QAEXF@Z` | 0x005c57a0 | 12 | code | 0 |
| 47 | `?InstallViews@TTextLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z` | 0x005c57c0 | 183 | code | 7 |
| 48 | `?classTLineData@TLineData@@2UCRuntimeClass@@B` | 0x007098b8 | 24 | data | — |
| 49 | `?classTBook@TBook@@2UCRuntimeClass@@B` | 0x007098d0 | 24 | data | — |
| 50 | `?classTPageCorner@TPageCorner@@2UCRuntimeClass@@B` | 0x007098e8 | 24 | data | — |
| 51 | `?classTPageView@TPageView@@2UCRuntimeClass@@B` | 0x00709900 | 24 | data | — |
| 52 | `?classTPictureLine@TPictureLine@@2UCRuntimeClass@@B` | 0x00709918 | 24 | data | — |
| 53 | `?classTTextLine@TTextLine@@2UCRuntimeClass@@B` | 0x00709930 | 24 | data | — |
| 54 | `??_7TLineData@@6B@` | 0x00709988 | 48 | data | — |
| 55 | `??_7TPageView@@6B@` | 0x007099c8 | 448 | data | — |
| 56 | `??_7TPictureLine@@6B@` | 0x00709be8 | 48 | data | — |
| 57 | `??_7TTextLine@@6B@` | 0x00709c28 | 48 | data | — |
| 58 | `??_C@_09PFEG@TTextLine?$AA@` | 0x0074da60 | 10 | data | — |
| 59 | `??_C@_0N@POCG@TPictureLine?$AA@` | 0x0074da6c | 12 | data | — |
| 60 | `??_C@_09JFFJ@TPageView?$AA@` | 0x0074da7c | 9 | data | — |
| 61 | `??_C@_0M@HJND@TPageCorner?$AA@` | 0x0074da88 | 11 | data | — |
| 62 | `??_C@_05ILMJ@TBook?$AA@` | 0x0074da98 | 6 | data | — |
| 63 | `??_C@_09JPED@TLineData?$AA@` | 0x0074daa0 | 9 | data | — |


Object comparison: 47/47 exact outside relocation masks, 2,699/2,699 unmasked bytes
equal, 460 relocation bytes; raw exact 13 (every function with no relocations is
byte-for-byte, including `SetTheTextStyle(short...)`: 74/74 equal, 0 relocation bytes).
Linked comparison: 13/47 raw exact (no-relocation functions, 1,073 bytes; with 16-byte
padding 13 exact, 1,184 padded bytes), 13/13 compared gaps exact (384 gap bytes; every
inter-function gap in the module's map range is compared and exact), 0 layout
differences. Data: 16/16 accounted; bytes compared 129, equal 129, relocation bytes 664;
6 string rows raw exact (10, 12, 9, 11, 6, 9 bytes), 6 class records exact outside their
3 relocated pointer dwords each (12/12 unmasked bytes each); the four vtables (48, 448,
48, 48 bytes) are entirely relocation-marked pointer dwords and therefore report zero
unmasked bytes.

## module_evidence summary (builds a and b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): 47 functions, compared 47/47, missing 0, exact outside
  relocations 47/47, raw exact 13, bytes compared 2,699, equal 2,699, relocation bytes
  460.
- Linked (functions): compared 47/47, missing 0, exact 13/47 (1,073 exact bytes; 13
  exact with padding, 1,184 padded bytes), gaps 13/13 exact (384 bytes), layout
  differences 0.
- Data: 16 objects, missing 0, bytes compared 129, equal 129, raw exact 6, exact outside
  relocations 12, relocation bytes 664.
- Linked addresses (both builds): code rows `0x401d90..0x403180`; data class records
  `0x43e000..0x43e078`, vtables `0x43e0b0` (`TLineData`), `0x43e558` (`TPageView`),
  `0x43e888` (`TPictureLine`), `0x43e8c8` (`TTextLine`), strings `0x44afa0`..`0x44afe0`.
- Module identity digest (unchanged by the residual fix):
  `823388b738bbe841741692d7cb73609bae21b3dda04af2efdd691352ed6e8d19`.

## Two-build comparison

- `build-a/UPageView.obj`: 43,805 bytes, SHA-256
  `675816da938a2f91dff6d72f13f1d709044541ae1241f0fdae71f049145d8b0d`
- `build-b/UPageView.obj`: 43,805 bytes, SHA-256
  `eb084326b01a739e083e63b8217835cbadeab900974986ae681995f0dfedb0fa`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.obj`: 95,883 bytes, SHA-256
  `312c18a918b49d4b999db13c50e3593f5facd6760daa6847c71026a8f6e336c7`
- `build-b/host.obj`: 95,883 bytes, SHA-256
  `402b0d3e365e1390d587c73a126b3b38b9a0ce03abc6579d177d67d08d0a8dc7`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 352,768 bytes, SHA-256
  `860b53ff7269b78ec3db8ad6c42f71cbad86d9442a1a2618029576ae3dfa889b`
- `build-b/host.exe`: 352,768 bytes, SHA-256
  `bc9501f23ae8fbc5b35dec3b5e56561b66c96ff468139efe2a3f21070e398ec6`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.map`: 320,091 bytes, SHA-256
  `c586eb07f51ae22d103730def5e9c324b809e932cd467aedf4d12bfd0c8f1465`
- `build-b/host.map`: 320,091 bytes, SHA-256
  `5f204c31b8750ea2db18fef1a1c01f3bd84cd1e91b1627b5ccd4a013b310acf1`
  (differs only in map timestamp text bytes 29, 30, 51)
- Builds were run with `/O2 /Ob2` (tags `upv-a2`, `upv-b2`) and separated by 4 seconds.

## Input audit

3 source files, 2,158 lines; recorded inputs compile.sh and build.sh (the audit's 2
binary inputs are those scripts); 0 byte arrays, 0 hex string literals, 0 number arrays,
0 byte sequences found in the reference, 0 inline-assembly line items; 222 empty bodies,
44 constant-returning bodies, 10 placeholder marker lines (host/declarations comments
and stand-ins); 9 string literals, all 9 in the reference (2 `__FILE__` include paths in
declarations and 7 host class-name literals). Candidate `UPageView.cpp`: 296 lines, 0
markers, 5 empty bodies (implicit constructors/destructors), 0 constant returns, 0
inline-assembly items, 0 strings.

## Exact ledger expectation

Expected coverage rows, all in this unit's scope; all 47 code rows exact outside
relocations, and the 13 no-relocation code rows byte-for-byte raw. No data or
initializer rows are missing:

```
code     0x005c4630 24   ?CreateObject@TLineData@@SGPAVCObject@@XZ
code     0x005c4660 6    ?GetRuntimeClass@TLineData@@UBEPAUCRuntimeClass@@XZ
code     0x005c4680 9    ??0TLineData@@QAE@XZ
code     0x005c46a0 30   ??_GTLineData@@UAEPAXI@Z
code     0x005c46d0 7    ??1TLineData@@UAE@XZ
code     0x005c46f0 36   ?ILineData@TLineData@@QAEXFFAAVSimpleVPoint@@@Z
code     0x005c4730 3    ?InstallViews@TLineData@@UAEXPAVTView@@AAVSimpleVPoint@@@Z
code     0x005c4750 1    ?RemoveViews@TLineData@@UAEXXZ
code     0x005c4770 123  ?CreateObject@TBook@@SGPAVCObject@@XZ
code     0x005c4810 6    ?GetRuntimeClass@TBook@@UBEPAUCRuntimeClass@@XZ
code     0x005c4830 95   ?DoPostCreate@TBook@@UAEXPAVTDocument@@@Z
code     0x005c48b0 135  ?DoEvent@TBook@@UAEXJPAVTEventHandler@@PAVTEvent@@@Z
code     0x005c4970 178  ?ShowPage@TBook@@QAEXJ@Z
code     0x005c4a60 83   ?CreateObject@TPageCorner@@SGPAVCObject@@XZ
code     0x005c4ae0 6    ?GetRuntimeClass@TPageCorner@@UBEPAUCRuntimeClass@@XZ
code     0x005c4b00 98   ?HandleMouseDown@TPageCorner@@UAEDABVSimpleVPoint@@PAVTToolboxEvent@@VCPoint@@@Z
code     0x005c4b90 135  ?CreateObject@TPageView@@SGPAVCObject@@XZ
code     0x005c4c50 6    ?GetRuntimeClass@TPageView@@UBEPAUCRuntimeClass@@XZ
code     0x005c4c70 44   ??0TPageView@@QAE@XZ
code     0x005c4cb0 30   ??_GTPageView@@UAEPAXI@Z
code     0x005c4ce0 5    ??1TPageView@@UAE@XZ
code     0x005c4d00 270  ?DoPostCreate@TPageView@@UAEXPAVTDocument@@@Z
code     0x005c4e60 19   ?AddLine@TPageView@@UAEXPAVTLineData@@@Z
code     0x005c4e90 16   ?AddHeader@TPageView@@UAEXPAVTLineData@@@Z
code     0x005c4eb0 110  ?RemoveViews@TPageView@@UAEXXZ
code     0x005c4f40 241  ?CalculatePageStarts@TPageView@@UAEXXZ
code     0x005c5080 367  ?ShowPage@TPageView@@UAEXF@Z
code     0x005c5250 53   ?Clear@TPageView@@UAEXXZ
code     0x005c52a0 54   ?Free@TPageView@@UAEXXZ
code     0x005c52f0 24   ?CreateObject@TPictureLine@@SGPAVCObject@@XZ
code     0x005c5320 6    ?GetRuntimeClass@TPictureLine@@UBEPAUCRuntimeClass@@XZ
code     0x005c5340 9    ??0TPictureLine@@QAE@XZ
code     0x005c5360 30   ??_GTPictureLine@@UAEPAXI@Z
code     0x005c5390 7    ??1TPictureLine@@UAE@XZ
code     0x005c53b0 45   ?IPictureLine@TPictureLine@@QAEXFFAAVSimpleVPoint@@F@Z
code     0x005c53f0 121  ?InstallViews@TPictureLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z
code     0x005c5490 125  ?CreateObject@TTextLine@@SGPAVCObject@@XZ
code     0x005c5530 6    ?GetRuntimeClass@TTextLine@@UBEPAUCRuntimeClass@@XZ
code     0x005c5550 87   ??0TTextLine@@QAE@XZ
code     0x005c55d0 30   ??_GTTextLine@@UAEPAXI@Z
code     0x005c5600 62   ??1TTextLine@@UAE@XZ
code     0x005c5650 104  ?ITextLine@TTextLine@@QAEXFFAAVSimpleVPoint@@FF@Z
code     0x005c56e0 16   ?SetText@TTextLine@@QAEXAAVCStr255@@@Z
code     0x005c5700 28   ?SetTheTextStyle@TTextLine@@QAEXAAVTextStyle@@@Z
code     0x005c5730 74   ?SetTheTextStyle@TTextLine@@QAEXFFFFFF@Z
code     0x005c57a0 12   ?SetTheJustification@TTextLine@@QAEXF@Z
code     0x005c57c0 183  ?InstallViews@TTextLine@@UAEXPAVTView@@AAVSimpleVPoint@@@Z
data     0x007098b8 24   ?classTLineData@TLineData@@2UCRuntimeClass@@B
data     0x007098d0 24   ?classTBook@TBook@@2UCRuntimeClass@@B
data     0x007098e8 24   ?classTPageCorner@TPageCorner@@2UCRuntimeClass@@B
data     0x00709900 24   ?classTPageView@TPageView@@2UCRuntimeClass@@B
data     0x00709918 24   ?classTPictureLine@TPictureLine@@2UCRuntimeClass@@B
data     0x00709930 24   ?classTTextLine@TTextLine@@2UCRuntimeClass@@B
data     0x00709988 48   ??_7TLineData@@6B@
data     0x007099c8 448  ??_7TPageView@@6B@
data     0x00709be8 48   ??_7TPictureLine@@6B@
data     0x00709c28 48   ??_7TTextLine@@6B@
data     0x0074da60 10   ??_C@_09PFEG@TTextLine?$AA@
data     0x0074da6c 12   ??_C@_0N@POCG@TPictureLine?$AA@
data     0x0074da7c 9    ??_C@_09JFFJ@TPageView?$AA@
data     0x0074da88 11   ??_C@_0M@HJND@TPageCorner?$AA@
data     0x0074da98 6    ??_C@_05ILMJ@TBook?$AA@
data     0x0074daa0 9    ??_C@_09JPED@TLineData?$AA@
```

There are no initializer/static-destructor rows in this unit. Object comparison is
47/47 exact outside relocations (13 raw exact); linked comparison is 13/47 raw exact,
13/13 exact gaps (384 bytes), 0 layout differences; all 16 data rows are accounted for
and equal outside relocation masks. Residuals: none in the object; the expected
link-dependent pointer/call relocations appear in the host build (34 non-raw-exact
linked functions), and the four vtable data rows' bytes are all relocation-marked
pointer dwords (0 unmasked bytes, tool `exact_outside_masks: false` by the same rule as
previous modules' vtables). The module is closed.
