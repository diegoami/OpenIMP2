# UFuzzy.obj module result (private)

Complete: all 17 code members match the pinned image outside relocation sites in the object
(777/777 unmasked bytes equal), all 6 map data objects are accounted for and match outside
their link-dependent pointer fields (class records 12/12 unmasked bytes each, strings raw
exact 10/10 each, vtables are 100% relocation-marked pointer dwords), nothing is missing,
and the two clean builds agree apart from timestamps.

## File inventory

- `.local/m5/modules/ufuzzy/src/decls.h` — `TObject` (MFC CObject subclass used as base,
  matching the game's root class), `TFuzzyVar` (0x14 bytes: four floats at +4..+0x10),
  `TFuzzySet` (0x30 bytes: `int count_` at +4, `TFuzzyVar *vars_[10]` at +8..+0x2c)
- `.local/m5/modules/ufuzzy/src/UFuzzy.cpp` — candidate definitions in target code order
- `.local/m5/modules/ufuzzy/src/host.cpp` — link stand-ins for `TObject` virtuals and
  `TObject::classTObject`, plus a `main` exercising both classes; no candidate code
- `.local/m5/modules/ufuzzy/compile.sh`, `build.sh` — isolated `D:\uf` staging,
  `D:\uf\tmp` temp, tags `uf-a` / `uf-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and the
  standard `nafxcw.lib winmm.lib user32.lib` link line
- `.local/m5/modules/ufuzzy/members.py`, `members.json` — 17 function rows + 6 data rows
- `.local/m5/modules/ufuzzy/build-a/`, `build-b/` — copied build output directories

Evidence (`.local/evidence/modules/`):
- `ufuzzy-a.json`, `ufuzzy-a-public.json`, `ufuzzy-b.json`, `ufuzzy-b-public.json`
- `reports-ufuzzy-a/` (23 linked reports), `reports-ufuzzy-b/` (23 linked reports)
- `input_audit_ufuzzy_private.json`, `input_audit_ufuzzy_public.json`

## Placement and reconstructed source shapes

- `units.py UFuzzy.obj`: map-to-image code shift `0x7060`, support 19/19; image
  `0x5365d0..0x536aed` (1309 bytes), 17 listed entries, bodies 885 bytes; 19 code symbols
  (13 public + 6 COMDAT aliases, 17 unique entries) and 6 data symbols.
- No initializers or static-destructor wrappers belong to this unit: the first entry is
  `?CreateObject@TFuzzyVar@@SGPAVCObject@@XZ` at `0x5365d0`; the preceding entries
  (`0x536500..0x5365a0`) belong to the previous unit and the first following entry
  (`0x536b40`) to the next unit.
- Data shifts (map -> image): rdata `+0xf070` for the two runtime-class records and two
  vtables; strings `+0x10238`. Actual target addresses are in the data table below.
- Both classes are `IMPLEMENT_DYNCREATE(..., TObject)` (schema `0xFFFF`, base
  `TObject::classTObject`); the constructor writes only the vtable pointer, the destructor
  body writes the CObject vtable pointer (inlined base chain), and the scalar deleting
  destructor (`??_G`, with `??_E` alias) is emitted at the same address.
- `TFuzzyVar::Membership(float)` needed the local-result shape `float r = 0.0f; if (x > lo_)
  { ... } return r;` so that the 0.0f constant is preloaded in x87 ST(0) and discarded
  before each non-zero return; `Membership(long)` is `return Membership((float)x);`.
- `TFuzzySet::IFuzzySet()` uses an explicit `for (int i = 0; i < 10; i++) vars_[i] = 0;`
  (compiled to the target's `rep stosd` with `count_ = 0` first).
- `TFuzzySet::Free()` calls `vars_[i]->Free()` (virtual slot 7) on each entry, then
  `delete this`.
- `AddFuzzyVar` inlines the `TFuzzyVar` constructor and `IFuzzyVar` assignments.
- `GetCrispOutput` inlines `Membership(float)`, normalizes with the reciprocal, calls
  `rand()`, and scans `while (r > values[i] && i < 10)` followed by `if (i < 10) return i;
  return -1;`.

## Member table (23 rows: 17 code + 6 data)

| # | name | entry | size | kind |
|---|------|-------|------|------|
| 1 | `?CreateObject@TFuzzyVar@@SGPAVCObject@@XZ` | 0x005365d0 | 24 | code |
| 2 | `?GetRuntimeClass@TFuzzyVar@@UBEPAUCRuntimeClass@@XZ` | 0x00536600 | 6 | code |
| 3 | `??0TFuzzyVar@@QAE@XZ` | 0x00536620 | 9 | code |
| 4 | `??_GTFuzzyVar@@UAEPAXI@Z` | 0x00536640 | 30 | code |
| 5 | `??1TFuzzyVar@@UAE@XZ` | 0x00536670 | 7 | code |
| 6 | `?IFuzzyVar@TFuzzyVar@@QAEXMMMM@Z` | 0x00536690 | 31 | code |
| 7 | `?Membership@TFuzzyVar@@QAEMJ@Z` | 0x005366c0 | 121 | code |
| 8 | `?Membership@TFuzzyVar@@QAEMM@Z` | 0x00536760 | 117 | code |
| 9 | `?CreateObject@TFuzzySet@@SGPAVCObject@@XZ` | 0x00536800 | 24 | code |
| 10 | `?GetRuntimeClass@TFuzzySet@@UBEPAUCRuntimeClass@@XZ` | 0x00536830 | 6 | code |
| 11 | `??0TFuzzySet@@QAE@XZ` | 0x00536850 | 9 | code |
| 12 | `??_GTFuzzySet@@UAEPAXI@Z` | 0x00536870 | 30 | code |
| 13 | `??1TFuzzySet@@UAE@XZ` | 0x005368a0 | 7 | code |
| 14 | `?IFuzzySet@TFuzzySet@@QAEXXZ` | 0x005368c0 | 22 | code |
| 15 | `?Free@TFuzzySet@@UAEXXZ` | 0x005368f0 | 52 | code |
| 16 | `?AddFuzzyVar@TFuzzySet@@QAEXMMMM@Z` | 0x00536940 | 73 | code |
| 17 | `?GetCrispOutput@TFuzzySet@@QAEJM@Z` | 0x005369b0 | 317 | code |
| 18 | `?classTFuzzyVar@TFuzzyVar@@2UCRuntimeClass@@B` | 0x00701ad0 | 24 | data |
| 19 | `?classTFuzzySet@TFuzzySet@@2UCRuntimeClass@@B` | 0x00701ae8 | 24 | data |
| 20 | `??_7TFuzzyVar@@6B@` | 0x00701b28 | 40 | data |
| 21 | `??_7TFuzzySet@@6B@` | 0x00701b58 | 40 | data |
| 22 | `??_C@_09HBAP@TFuzzySet?$AA@` | 0x0074bb98 | 10 | data |
| 23 | `??_C@_09MOJL@TFuzzyVar?$AA@` | 0x0074bba4 | 10 | data |

Relocation sites: 108 bytes over the 17 functions (per function: 2,1,1,2,1,0,2,2,2,1,1,2,
1,0,0,2,7 relocations). Object compare: 777 bytes compared, 777 equal; raw exact 3
(`IFuzzyVar`, `IFuzzySet`, `Free`).

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): 17 functions, compared 17/17, missing 0, exact outside
  relocations 17/17, raw exact 3, bytes compared 777, equal 777, relocation bytes 108.
- Linked (functions): compared 17/17, missing 0, exact 3/3 (`?IFuzzyVar@TFuzzyVar@@QAEXMMMM@Z`
  31 bytes at `0x004012a0`, `?IFuzzySet@TFuzzySet@@QAEXXZ` 22 bytes at `0x004014d0`,
  `?Free@TFuzzySet@@UAEXXZ` 52 bytes at `0x00401500`), exact bytes 105, exact with padding
  3/3 (128 padded bytes). The other 14 linked functions contain absolute link-dependent
  addresses (vtables, constants, class records, calls) and are not raw-exact in the host link.
- Gaps: compared 3/3, exact 3/3, exact bytes 48, layout differences 0.
- Data: 6 objects, missing 0, bytes compared 44, equal 44, raw exact 2 (the two class-name
  strings), exact outside relocations 4 (2 class records + 2 strings), relocation bytes 104.
  The two 40-byte vtables are entirely relocation-marked pointer dwords (20 pointer dwords,
  40/40 masked, 0 unmasked bytes compared), so the tool reports `exact_outside_masks: false`
  for them by definition while all their pointer fields are verified outside relocations;
  this matches the Disclaimer/McWindow/McAppUI vtable precedent.
- Linked member addresses (both builds): code
  `CreateObject/TFuzzyVar` 0x401150, `GetRuntimeClass/TFuzzyVar` 0x4011c0,
  ctor/TFuzzyVar 0x4011e0, `??_G` 0x401200, dtor/TFuzzyVar 0x401230,
  `IFuzzyVar` 0x4012a0, `Membership(long)` 0x4012d0, `Membership(float)` 0x401370,
  `CreateObject/TFuzzySet` 0x401410, `GetRuntimeClass/TFuzzySet` 0x401440,
  ctor/TFuzzySet 0x401460, `??_G` 0x401480, dtor/TFuzzySet 0x4014b0,
  `IFuzzySet` 0x4014d0, `Free` 0x401500, `AddFuzzyVar` 0x401550, `GetCrispOutput` 0x4015c0;
  data `classTFuzzyVar` 0x43d000, `classTFuzzySet` 0x43d018, vtable var 0x43d058,
  vtable set 0x43d088, `"TFuzzySet"` 0x447fa0, `"TFuzzyVar"` 0x447fac.
- Module identity digest:
  `67d654a8204c14ec2181e9864e4934a648b3a54ee028379e833faac4cbd12b3b`.

## Two-build comparison

- `build-a/UFuzzy.obj`: 8,838 bytes, SHA-256
  `74d19a968116659a8fbe9a7788789efaa62565289a209c520febe14b68a0fea2`
- `build-b/UFuzzy.obj`: 8,838 bytes, SHA-256
  `dca1ebbf19d3ccf232e21cac7dbaa0a1ac5500bd665a8dd4f3da27303ed40aad`
  (differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 336,896 bytes, SHA-256
  `24a8495679f8657e452e4e2a4f528110c4a8f9bafef7c291df15261a61fdd30f`
- `build-b/host.exe`: 336,896 bytes, SHA-256
  `2b9772e9df5ef691d40885a3262109222e4a7a22e7352ca01902018a2ea6899a`
  (differs only at byte 184, the PE timestamp)
- `build-a/host.obj` 4,338 bytes SHA-256
  `c2d459735f7f5d35e8ee5e7caf3d0c23afd089e1752b4a759559f453ac69be36`;
  `build-b/host.obj` SHA-256
  `13bf2d7558c777d4f5db611e8bcc920d3c45f77ee513775872395038b4168e51`
  (differs only at byte 4 timestamp)
- `build-a/host.map` 296,485 bytes SHA-256
  `9fd01a2dad67b92ebdcc60325d056129b3a70a958049b36ef1b033af502185df`;
  `build-b/host.map` SHA-256
  `903445dafd248523ea676de158c76bb5a1aaae18cdc780a80c428f3b607676f0`
  (differs only in the map timestamp date/time text bytes 29,30,50,51)
- Builds were run with /O2 /Ob2 and separated by 4 seconds.

## Input audit

3 source files, 174 lines, 0 binary inputs, 1 placeholder marker line (the host.cpp
comment containing "placeholders, not compared"), 0 byte arrays, 0 hex string literals,
0 number arrays, 0 inline assembly lines, 0 string literals, 0 sequences/bytes found in
the reference, 11 empty bodies (4 empty class constructors/destructors in UFuzzy.cpp,
3 inline `TObject` constructor/copy/destructor bodies in decls.h, and 4 empty `TObject`
virtual placeholders in host.cpp), and 2 constant-return bodies (the host
`TObject::Clone`/`ShallowClone` placeholders). No reference bytes or string literals are
embedded in sources.

## Exact ledger expectation

Expected coverage rows, all in this unit's scope (no missing rows, no remaining mismatch;
first differing offset is `None` for every compared object member):

```
function 0x005365d0 24  ?CreateObject@TFuzzyVar@@SGPAVCObject@@XZ
function 0x00536600 6   ?GetRuntimeClass@TFuzzyVar@@UBEPAUCRuntimeClass@@XZ
function 0x00536620 9   ??0TFuzzyVar@@QAE@XZ
function 0x00536640 30  ??_GTFuzzyVar@@UAEPAXI@Z
function 0x00536670 7   ??1TFuzzyVar@@UAE@XZ
function 0x00536690 31  ?IFuzzyVar@TFuzzyVar@@QAEXMMMM@Z
function 0x005366c0 121 ?Membership@TFuzzyVar@@QAEMJ@Z
function 0x00536760 117 ?Membership@TFuzzyVar@@QAEMM@Z
function 0x00536800 24  ?CreateObject@TFuzzySet@@SGPAVCObject@@XZ
function 0x00536830 6   ?GetRuntimeClass@TFuzzySet@@UBEPAUCRuntimeClass@@XZ
function 0x00536850 9   ??0TFuzzySet@@QAE@XZ
function 0x00536870 30  ??_GTFuzzySet@@UAEPAXI@Z
function 0x005368a0 7   ??1TFuzzySet@@UAE@XZ
function 0x005368c0 22  ?IFuzzySet@TFuzzySet@@QAEXXZ
function 0x005368f0 52  ?Free@TFuzzySet@@UAEXXZ
function 0x00536940 73  ?AddFuzzyVar@TFuzzySet@@QAEXMMMM@Z
function 0x005369b0 317 ?GetCrispOutput@TFuzzySet@@QAEJM@Z
data     0x00701ad0 24  ?classTFuzzyVar@TFuzzyVar@@2UCRuntimeClass@@B
data     0x00701ae8 24  ?classTFuzzySet@TFuzzySet@@2UCRuntimeClass@@B
data     0x00701b28 40  ??_7TFuzzyVar@@6B@
data     0x00701b58 40  ??_7TFuzzySet@@6B@
data     0x0074bb98 10  ??_C@_09HBAP@TFuzzySet?$AA@
data     0x0074bba4 10  ??_C@_09MOJL@TFuzzyVar?$AA@
```

There are no initializer/static-destructor rows in this unit. Object comparison is 17/17
exact outside relocations (3 raw exact); linked comparison is 3/17 raw exact, 3 gaps exact
of 16 bytes each; all 6 data rows are accounted for and equal outside relocation masks.
The only residuals are the expected link-dependent pointer relocations in the host build
(14 non-raw-exact linked functions) and the two vtable data rows whose 40 bytes are all
relocation fields (0 unmasked bytes, tool `exact_outside_masks: false` by the same rule as
previous modules' vtables).
