# SiouxDialog.obj module result

Status: **complete**. All 8 compared code members are identical to the target outside relocation
sites; nothing is missing; the 4 map data objects are accounted for; two clean builds agree apart
from COFF/PE timestamps and the map's timestamp text.

## File inventory

- `.local/m5/modules/siouxdialog/src/decls.h` — class declarations (`CSiouxDialog : public CDialog`,
  `CListBox list_` at +0x5c, `int initialized_` at +0x98, message map and overrides)
- `.local/m5/modules/siouxdialog/src/SiouxDialog.cpp` — candidate definitions
- `.local/m5/modules/siouxdialog/src/host.cpp` — host link/test definitions (destructor from the
  neighbouring `Sioux.obj` unit, test subclass, main)
- `.local/m5/modules/siouxdialog/compile.sh`, `build.sh` — isolated `D:\sd` staging, `D:\sd\tmp`
  temp, tags `sd-a` / `sd-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the standard link line
- `.local/m5/modules/siouxdialog/members.py`, `members.json` — 8 function rows + 4 data rows
- `.local/m5/modules/siouxdialog/build-a/`, `build-b/` — copied build outputs
- `.local/evidence/modules/siouxdialog-{a,b}.json`,
  `.local/evidence/modules/siouxdialog-{a,b}-public.json`,
  `.local/evidence/modules/reports-siouxdialog-{a,b}/` (12 linked reports each)
- `.local/evidence/modules/input_audit_siouxdialog_private.json`,
  `.local/evidence/modules/input_audit_siouxdialog_public.json`

## Reconstructed class and source shapes

- `CSiouxDialog : public CDialog`, CDialog base size 0x5c.
- Member at +0x5c is `CListBox list_` (size 0x3c, vtable `??_7CListBox@@6B@`), not a `CString`.
- `int initialized_` at +0x98 (0 in constructor; set to 1 on lazy `Create((LPCTSTR)0xd0, NULL)`).
- Constructor: `CDialog(0xd0, parent), initialized_(0)`; implicit CListBox construction.
- `AddString(const char *)`: function-local `static CString buffer` (guard byte and atexit
  destructor wrapper `_$E119`), lazy `Create`, `buffer = text`, then
  `while ((pos = buffer.FindOneOf("\n\r")) > -1)`: `CString line = buffer.Left(pos)`,
  `buffer = buffer.Mid(pos + 1)`, raw `::SendMessage(list_.m_hWnd, LB_ADDSTRING, ...)`,
  `LB_GETCOUNT`, `LB_SETCURSEL(count - 1)`. The loop-condition form was required for the
  target's `cmp esi,-1; jle/jg` and for destroying `line` before the next `FindOneOf`.
- `DoDataExchange`: `DDX_Control(dx, 0x419, list_)`.
- Empty message map between `CSiouxDialog` and `CDialog`; `GetMessageMap` returns
  `&messageMap` (`mov eax,0x6f6868; ret`).
- `OnOK`: empty (`ret`). `OnCancel`: `ShowWindow(SW_MINIMIZE)`.
- The virtual destructor is declared after the other virtuals (defined in `Sioux.obj`); this keeps
  vtable/`??_G`/`??_E` in this unit without emitting the `??1` body here, matching the map.

## Member table (12 rows)

| # | name | entry | size | kind |
|---|------|-------|------|------|
| 1 | `??0CSiouxDialog@@QAE@PAVCWnd@@@Z` | 0x004b4d20 | 106 | code |
| 2 | `??_GCSiouxDialog@@UAEPAXI@Z` | 0x004b4db0 | 30 | code |
| 3 | `?AddString@CSiouxDialog@@QAEXPBD@Z` | 0x004b4de0 | 327 | code |
| 4 | `_$E119` (from `?AddString` +0x1b0) | 0x004b4f90 | 10 | code |
| 5 | `?DoDataExchange@CSiouxDialog@@MAEXPAVCDataExchange@@@Z` | 0x004b4fb0 | 22 | code |
| 6 | `?GetMessageMap@CSiouxDialog@@MBEPBUAFX_MSGMAP@@XZ` | 0x004b4fe0 | 6 | code |
| 7 | `?OnOK@CSiouxDialog@@MAEXXZ` | 0x004b5000 | 1 | code |
| 8 | `?OnCancel@CSiouxDialog@@MAEXXZ` | 0x004b5020 | 8 | code |
| 9 | `?messageMap@CSiouxDialog@@1UAFX_MSGMAP@@B` | 0x006f6868 | 8 | data |
| 10 | `?_messageEntries@CSiouxDialog@@0PBUAFX_MSGMAP_ENTRY@@B` | 0x006f6870 | 24 | data |
| 11 | `??_7CSiouxDialog@@6B@` | 0x006f6890 | 216 | data |
| 12 | `??_C@_02MMHC@?6?$AN?$AA@` | 0x00747bdc | 3 | data |

Relocation sites (object table): 43 total (constructor 8, deleting destructor 2, AddString 28,
wrapper 2, DoDataExchange 1, GetMessageMap 1, OnOK 0, OnCancel 1); 172 relocation bytes.

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): compared 8/8, exact outside relocations 8/8, missing 0,
  bytes compared 338, bytes equal 338, raw exact 1 (OnOK), relocation bytes 172.
- Linked (functions): compared 8/8, missing 0, exact 1 (OnOK, 1 byte),
  exact with padding 1 (16 bytes).
- Gaps: compared 1, exact 1, exact bytes 16, layout differences 0.
- Data: objects 4, missing 0, bytes compared 27, equal 27, raw exact 2
  (`_messageEntries`, string), exact outside relocations 2, relocation bytes 224
  (messageMap 8 and vtable 216 are entirely link-dependent pointer dwords, as in Disclaimer).
- Module identity digest: `fc10a8e413b0b8120fe4d2f251cf6257d089f201f0b19e25d37f3108c7015519`.

Linked member addresses (both builds): constructor 0x401120, deleting destructor 0x4012a0,
AddString 0x4012d0, wrapper 0x401480, DoDataExchange 0x4014a0, GetMessageMap 0x4014d0,
OnOK 0x4014f0, OnCancel 0x401510; data 0x43d000, 0x43d008, 0x43d028, 0x447fa0.

## Two-build comparison

- `build-a/SiouxDialog.obj`: 12,771 bytes, SHA-256
  `842b0519f341731ade941302e6a69e2dd254f9aa92088bb7b1a5e847b18739d1`
- `build-b/SiouxDialog.obj`: 12,771 bytes, SHA-256
  `033a592329c14899cd271fcd29532f2c6734ab94ba85265f95e9c0f8a92c0108`
  (differs only at byte 4, the COFF timestamp: 232 vs 238)
- `build-a/host.exe`: 338,432 bytes, SHA-256
  `80cbb911730540a2fe11fc806466daada9f6f62735d60d5f40a1e1083dc79da8`
- `build-b/host.exe`: 338,432 bytes, SHA-256
  `ec9c6cbfd5d82a554851558fc5ccf135951a6cf378d3b407ea1e8de41d1c41e0`
  (differs only at byte 184, the PE timestamp: 233 vs 239)
- `host.obj` 9,506 bytes differs only at byte 4; `host.map` 297,670 bytes differs only in the
  3 timestamp date/time text bytes. Builds were 3 seconds apart.

## Input audit

3 source files, 96 lines, 0 binary inputs, 0 placeholder marker lines, 0 byte arrays,
0 hex string literals, 0 number arrays, 0 inline asm lines, 0 string literals,
0 sequences/bytes found in the reference, 3 empty bodies (candidate constructor and `OnOK`,
host destructor), 0 constant-return bodies (the 2-character `"\n\r"` literal is below the
8-character audit threshold and is the target's own separator string).

## Exact ledger expectation

Expected coverage rows, all in this unit's scope (no missing rows, no remaining mismatch; first
differing offset is `None` for every compared object member):

```
function 0x004b4d20 106  ??0CSiouxDialog@@QAE@PAVCWnd@@@Z
function 0x004b4db0 30   ??_GCSiouxDialog@@UAEPAXI@@Z
function 0x004b4de0 327  ?AddString@CSiouxDialog@@QAEXPBD@Z
function 0x004b4f90 10   _$E119                      (locator: AddString +0x1b0)
function 0x004b4fb0 22   ?DoDataExchange@CSiouxDialog@@MAEXPAVCDataExchange@@@Z
function 0x004b4fe0 6    ?GetMessageMap@CSiouxDialog@@MBEPBUAFX_MSGMAP@@XZ
function 0x004b5000 1    ?OnOK@CSiouxDialog@@MAEXXZ
function 0x004b5020 8    ?OnCancel@CSiouxDialog@@MAEXXZ
data     0x006f6868 8    ?messageMap@CSiouxDialog@@1UAFX_MSGMAP@@B
data     0x006f6870 24   ?_messageEntries@CSiouxDialog@@0PBUAFX_MSGMAP_ENTRY@@B
data     0x006f6890 216  ??_7CSiouxDialog@@6B@
data     0x00747bdc 3    ??_C@_02MMHC@?6?$AN?$AA@
```

Note: the wrapper symbol is `_$E119` (static local-static destructor wrapper); the data string
size 3 is `"\n\r"` plus NUL; `messageMap` and vtable data rows compare exact outside their
link-dependent pointer masks, while `_messageEntries` and the string are raw exact. The linked
function exact count is 1 (the 1-byte `OnOK` ret) because all other bodies contain relocation
sites; object comparison is 8/8 exact outside relocations with 0 missing. No unresolved mismatch
remains.
