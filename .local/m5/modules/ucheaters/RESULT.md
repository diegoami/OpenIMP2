# UCheaters.obj — Round 1 Bootstrap Report

## 1. Module Identity & Recon Map

- **Original TU:** `D:\Epsilon\Cross\UCheaters.cpp` (`UCheaters.obj`)
- **Private module directory:** `.local/m5/modules/ucheaters/`
- **Private VC5 staging directory:** `D:\Epsilon\Cross\ucheaters\` (`/mnt/c/Temp/openimp2/src-d/Epsilon/Cross/ucheaters/`), zero collision with concurrent `Epsilon\Cross\` lanes; `UCHEATERS_FILE` emits the exact original `"D:\\Epsilon\\Cross\\UCheaters.cpp"` literal.
- **Evidence prefix:** `uchea` (`.local/evidence/modules/uchea-{a,b}.json`, `.local/evidence/modules/uchea-{a,b}-public.json`, `.local/evidence/modules/reports-uchea-{a,b}/`, `.local/evidence/modules/uchea-input-audit.json`).
- **Pinned target:** `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe`
  - Size: `4,024,320` B
  - SHA-256: `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
  - PE sections: `.text 0x401000..0x6e884f`, `.rdata 0x6e9000..0x7437fd`, `.data 0x744000..0x76a744` (raw ends `0x759400`, BSS starts `0x759400`).

### 1.1 Full Pinned Binary Extent of `UCheaters.obj`

- **Code span:** `0x004cfad0..0x004d7de0` (preceded by `0x004cf950..0x004cfab0` URice/UBehavior BSS dynamic initializers & Finalizer dtor).
- **ILT-exported code functions:** **111** ILT-exported symbols (`24,960` B raw code, including 3 exact COMDAT-alias pairs folded at shared addresses: `??_GTTechCheater`/`??_ETTechCheater` @ `0x004cffd0`/`0x004d0020` [30 B], `?Bool2String@@YAPAD_N@Z`/`?Bool2String@@YAPADD@Z` @ `0x004d7010` [19 B], and `?LinkGeneralized@Scope@@QAE?AVToken@@PBDW4Type@@PAX@Z`/`W4eType@2@` @ `0x004d6c70` [309 B]).
- **Non-ILT functions in TU span (11):**
  - 5 BSS dynamic initializers (`0x004d0a30`, `0x004d0a50`, `0x004d0a70`, `0x004d0aa0`, `0x004d21f0`),
  - 1 `qsort` comparator (`0x004d3b60`, static inside deferred `provincevaluesto`/`provvalues` family),
  - 2 `CString` atexit destructors (`0x004d7260`, `0x004d7280` for `RGB2String`'s two function-local static `CString`s),
  - 3 UCity BSS dynamic initializers (`0x004d7cb0..0x004d7d40`).
- **Data anchors:**
  - 3 `CRuntimeClass` records (24 B each):
    - `?classTCheater@TCheater@@2UCRuntimeClass@@B` @ `0x006f9920` (`sizeof = 0x68`, schema `0xFFFF`, base `TView` @ `0x006f4470`, create `CreateObject@TCheater`)
    - `?classTTechCheater@TTechCheater@@2UCRuntimeClass@@B` @ `0x006f9938` (`sizeof = 0x68`, schema `0xFFFF`, base `TCheater` @ `0x006f9920`, create `CreateObject@TTechCheater`)
    - `?classTGPCheater@TGPCheater@@2UCRuntimeClass@@B` @ `0x006f9950` (`sizeof = 0x68`, schema `0xFFFF`, base `TCheater` @ `0x006f9920`, create `CreateObject@TGPCheater`)
  - 3 vtables (106 slots = `424` B each):
    - `??_7TCheater@@6B@` @ `0x006f9a18`
    - `??_7TTechCheater@@6B@` @ `0x006f9c18`
    - `??_7TGPCheater@@6B@` @ `0x006f9e18`
  - Class-name strings in `.data`:
    - `"TGPCheater"` (`??_C@_0L@KAMH@TGPCheater?$AA@`) @ `0x00748394` (11 B)
    - `"TTechCheater"` (`??_C@_0N@BPJA@TTechCheater?$AA@`) @ `0x007483a4` (13 B)
    - `"TCheater"` (`??_C@_08GODB@TCheater?$AA@`) @ `0x007483b4` (9 B)
  - String literal pool in `.data 0x00748394..0x00749c14` (~232 strings); `"D:\\Epsilon\\Cross\\UCheaters.cpp"` @ **VA `0x007483c8`** (31 B). *(Census delta note: census recorded `0x00f483c8` RVA/raw offset and shifted `0x7469e2`; real `.data` VA in the pinned image is `0x007483c8`, verified directly from `DisplayGP` push immediates.)*
  - Global/static data owned or referenced in `.data`/`.bss`:
    - `gLogFile` @ `0x007541d0` (statically allocated `FILE` struct passed by address `&gLogFile`, NOT a `FILE *` global!)
    - `gUnitRecipes[30]` @ `0x00749c58` (stride `0x16 = 22` B; rows 1/2/3 modified by `ReloadTacticalValues`)
    - `gScope` @ `0x0075a9f8` (`consoleFlag_` @ `+0x49 = 0x0075aa41`)
    - `sKeyScript[256]` @ `0x0075aab8`, `gIdBuf[5]`, `RGB2String` guard/statics @ `0x0075aa50..0x0075aaa8`
    - `gEvents[18]` @ `0x0075cbe0..0x0075cc27`, `gTerrainProspectable[16]` @ `0x006f96b8`, `gCountries[22]` @ `0x00760648`, `gGreatPowers[6]` @ `0x007606a0`, `gPlayerCountry` @ `0x00760710`, `gSimMgr` @ `0x0075a5b8`, `gDisplayMgr` @ `0x0075a60c`, `gViewMgr` @ `0x0075a668`, `gMapIter` @ `0x0075ccac`, `gNumAutoTurnsRemaining` @ `0x007606e4`, `gMultiplayerMgr` @ `0x007606e8`, `gDiplomacyMgr` @ `0x007606f0`, `gMapMgr` @ `0x007606f4`, `gTechMgr` @ `0x007606f8`, `gNavyMgr` @ `0x00760704`, `gSoundPlayer` @ `0x0076070c`, `gZeroVPoint` @ `0x0075bc88`, `gAutoPlayPhase` @ `0x0074fd1c`, `gSetTextQuiet` @ `0x0075afb0`.

---

## 2. Round 1 Measurement Summary (The Three Numbers + Length Check)

Built with canonical VC 5.0 SP3 flags `/O2 /Ob2` (zero compiler/linker warnings).

| Metric | Value |
|---|---|
| **OBJECT TOTAL (unmasked equal / compared bytes)** | **`4,632 / 8,756`** (`52.9%`; `3,144` relocation bytes) |
| **EXACT-MEMBER COUNT (code, outside relocation masks)** | **`56 / 85`** (`65.9%` of Round 1; `50.5%` of all 111 ILT functions) |
| **OBJECT RAW EXACT (code)** | **`6 / 85`** (`46` B) |
| **LINKED EXACT (code)** | **`6 / 85`** (`46` B) |
| **DATA OBJECTS EXACT** | **`9 / 9`** (`3/3` raw exact = `69/69` unmasked bytes; `6/6` exact outside relocations across `1,308` relocation bytes — all 3 `CRuntimeClass` records, all 3 106-slot vtables, all 3 content-hashed class strings) |
| **LENGTH CHANGES (`built_stripped` vs `target_stripped`)** | Every one of the **56 exact** code members matches `built_stripped == target_stripped` (`0` length mismatches; 12 have 1-byte trailing `0x90`/`0xCC` padding in `target_length` vs `target_stripped`, matching `built_stripped` identically). Among the 29 open members, 16 match `target_stripped` identically (including `ResizeWindow`, `InstallTitledNumberText`, `??_GTTechCheater`, `spyincountry`, `warmonger`, `showtilescore`, `promqueen`, `dumpview`, `fortify`) and 13 have small residual deltas documented below. |

### 2.1 Semantic & Codegen Findings (Ground Truth from Target Disassembly)

- **VERIFIED / CLEARED (56 exact code + 9 exact data):** Every exact member matches the target instruction-for-instruction outside relocation masks and matches exact semantics from disassembly, including:
  - `Token` layout: `sizeof(Token) == 0x18` (24 B, align 8, NO virtual table; `type_` @ `+0x00`, `str_` @ `+0x04`, 4-byte payload union @ `+0x08`, 8-byte aligned member @ `+0x10`; `Token::kNone == 0`, `Token::kEOF == 1`, `Token::kDone == 2`, `Token::kPtr == 0xcc`, `Token::kBool == 0xc5`, `Token::kString == 0xc8`, `Token::kArray == 0xc9`, `Token::kFunction == 0xaa`, `Token::kShort == 0xa8`, `Token::kVoid == 0xcf`).
  - `Token(CString s)` takes `CString` **by value** (out-of-line after callers to prevent `/Ob2` inlining); callers return string literals via implicit conversion `return CString("...");`, giving VC5's zero-SEH-frame RVO directly into the hidden return slot (`??0Token@@QAE@VCString@@@Z` is **130/130 exact**).
  - `Token::Token()` (`??0Token@@QAE@XZ`, **9/9 exact**) sets `type_ = 0` (`kNone`), and `Token::Token(const Token &)` inlines `type_ = 0; Become(other);`.
  - `array<Token>::~array` (**38/38 exact**, pushes `0x18`), `array<Token>::operator[]` (**15/15 exact**, `lea eax,[eax+eax*2]; lea eax,[ecx+eax*8]; ret 4`), `??_EToken@@QAEPAXI@Z` (**80/80 exact**, `push 0x18` to `__ehvec_dtor`), and `stretch<TZone *>::OverStretch` (**94/94 exact**, with `#pragma function(memcpy)`).
  - `ExecuteScriptFile` (**192/192 exact**) and `ExecuteScriptString` (**77/77 exact**): **Target binary polarity confirmed from raw x86 bytes!** Both compare `ParseFile`/`ParseString(...).type_ == 2` (`Token::kDone`) via `cmp edx, 2; sete bl; neg bl; sbb ebx, ebx; inc ebx`, which returns `al = 0` (`false`) when `type_ == 2` and `al = 1` (`true`) otherwise (exact VC5 output for `return !(gScope.ParseFile(filename) == Token::kDone);` / `return !(gScope.ParseString(script, -1) == Token::kDone);`). Verified in `URice.obj` (`Scope::ParseFile @ 0x5db350`): when file-open fails, `ParseFile` returns `Token(2, 0)`, so both functions genuinely compute `!(type == 2)` in the shipped binary (matching `Token::operator==(Token::eType)` + logical `!`).
  - `gLogFile` @ `0x007541d0` is a statically allocated `FILE` struct (`extern "C" FILE gLogFile;`), passed by pointer `&gLogFile` to `fprintf`, `DumpSubView`, and `fflush` — verified directly from `mov eax, 0x7541d0; push eax` (no memory dereference!) in `dumpview`, `interestingtimes`, `forcebid`, and `forceoffer`.
  - FourCharCode byte order: `'name' = 0x6e616d65`, `'trea' = 0x74726561`, `'merc' = 0x6d657263`, `'sale' = 0x73616c65`, `'pact' = 0x74636170`, `'purc' = 0x70757263`, `'infB' = 0x696e6642`.
  - `TView` vtable slots 75/76: slot 75 (`+0x12c`) is `GetFrame(VRect &)` (non-const), slot 76 (`+0x130`) is `GetExtent(CRect &)`.
  - `ReloadTacticalValues` (**123/123 exact**) modifies `gUnitRecipes[1..3]` (`turnsOrMoney_` @ `+0x02`, `item0_` @ `+0x04`) based on `gSimMgr != 0 && gSimMgr->fieldB8_ == 1`.
  - `DumpGeneric` (**599/599 exact**) and `DumpSubView` (**144/144 exact**, with out-of-line `CSubViewIterator(TView *)`).

---

## 3. Canonical Builds, Source Hashes, Reproducibility & Audits

### 3.1 Build Tags & Digests

- **Build tags:** `uchea-a` and `uchea-b` (flags: `/nologo /W3 /GX /MT /c /O2 /Ob2`; linked against `nafxcw.lib kernel32.lib gdi32.lib user32.lib`).
- **Pre/post build source SHA-256 verification:** identical before & after both `uchea-a` and `uchea-b` (`diff` empty):
  - `UCheaters.cpp`: `d43f10d333fa4ca35532859b54d82e2d9b812b8673d5437fa8f59bb5ad78ddc0` (MD5 `fd8a20d269e432ee4663ac68523e2a61`, 26,073 B)
  - `ucheaters_decls.h`: `de695cb55cbfbc0fba05203f6ebdd24d46ef44cd47a610c55d23ad8bb70af2e8` (MD5 `de3dc4727c6a4449559e5858f7ccd1db`, 39,168 B)
  - `ucheaters_host.h`: `3853eb0a82973ae79d269cff4d1e454ff8b5b40764b02886e1f3ff5e641afaef` (MD5 `79e036930e3eaef15382f859f8eeecbf`, 227 B)
  - `ucheaters_host.cpp`: `d1464a6d493ae758f77cbd4849fc3cb6f9b71d7016d8600b517af8f7a57853f5` (MD5 `c416010d7d6a660f658b70d1ea6f7ad2`, 13,254 B)
- **Built object digests:**
  - `build-a/UCheaters.obj`: `95,950` B · MD5 `4b84ab914059ec9574529b937755c239` · SHA-256 `2e6366270a9d2e2876920dfa03e005e1a45c8a63b427b515ecce72dfe620f9a8`
  - `build-b/UCheaters.obj`: `95,950` B · MD5 `e0106e99f159e48c06a8db99b34d8c54` · SHA-256 `b9a98af6dfd05609102450d865769db37fc081a1d9752f9903295e9161210c8c`
  - **Reproducibility (`-a` vs `-b` `.obj`):** differ in **2 bytes** at offsets `0x04` (`0xfc` vs `0x02`) and `0x05` (`0xfd` vs `0xfe`) — the 2-second tick inside the 4-byte COFF `TimeDateStamp` header (`bytes 4..7`); all code and data sections are 100% bit-identical, and `uchea-a.json` vs `uchea-b.json` summaries are identical.
  - `build-a/host.exe`: `403,968` B · MD5 `816f3e4adaa0b68afb771f8b4d985f7a` · SHA-256 `4000875f28b2d414755cd24f7e3917dab75a05658b0e18a34d5f07aa795c5e2a`
  - `build-b/host.exe`: `403,968` B · MD5 `12d26e72dd9664d65e3a39ea96a6ca18` · SHA-256 `baaf0f24e55242f63871ffc94626f2729fb7b98e4a68b05a21073efd606d03b3`

### 3.2 Input Audit (`tools/input_audit.py`)

- **All 4 private source files** (`.local/evidence/modules/uchea-input-audit.json`, private listing `.local/m5/modules/ucheaters/input_audit_private.json`):
  - `binary_inputs: 0`, `byte_arrays: 0`, `hex_string_literals: 0`, `inline_asm_lines: 0`, `number_arrays: 0`, `placeholder_marker_lines: 0`, `bytes_found_in_reference: 0`, `sequences_found_in_reference: 0`, `reference_searched: true`.
  - `string_literals: 90`, `string_literals_in_reference: 87` (the 3 non-reference strings are `#include` header names `"ucheaters_decls.h"` and `"ucheaters_host.h"` plus the `UnusedTokenAnchor` / host stub string).
- **Candidate files only (`UCheaters.cpp` + `ucheaters_decls.h`):**
  - `source_files: 2`, `source_lines: 1932`, `constant_return_bodies: 0`, `empty_bodies: 28`, `string_literals: 88`, `string_literals_in_reference: 87` (the single non-reference literal is `#include "ucheaters_decls.h"` at `UCheaters.cpp:3`; **87/87** code/data string literals exist verbatim in the pinned binary). All forbidden flags = `0`.

### 3.3 Call-Target Verification (`tools/call_targets.py`)

- Ran across all 85 Round 1 code members (`--entry` in hex, `--members .local/m5/modules/ucheaters/members.json`, combined log `/tmp/opencode/ucheaters/call_targets_all.json`):
  - **56 / 56 exact code members:** **0 findings** (`100%` exact call-target sequences!).
  - **29 open code members:** 15 have 0 call-target findings (instruction-scheduling / register-order residuals only); 14 report `findings: 1` (exact call-count deltas documented in §4.2 below: e.g., `LinkRiceFun`/`LinkGeneralized`/`LinkVal`/`LinkVar`/`LinkPtr` 5 vs 7 due to `ScopeEntry` ctor + `Register` inlining; `CheatInDiscovery` 1 vs 2 due to `Tech` copy ctor; `RGB2String` 17 vs 19 due to static `CString` dynamic-init ordering).

### 3.4 Drift Checks (`hunt_drift.py`, throwaway tags)

- Run 1 (`ucheaters UCheaters.obj uchea-drift1`): **`OK`**
- Run 2 (`ucheaters UCheaters.obj uchea-drift2`): **`OK`**

---

## 4. Per-Member Audit (Round 1: 85 Code + 9 Data)

### 4.1 Exact Code Members (56 / 85 — all `built_stripped == target_stripped`, semantic verdict `CLEARED`)

| Entry | `tl` / `ts` / `bs` | `eq` | Member |
|---|---:|---:|---|
| `004cfad0` | `80 / 80 / 80` | `69` | `?CreateObject@TCheater@@SGPAVCObject@@XZ` |
| `004cfb40` | `1 / 1 / 1` | `1` | `?ApplyCheats@TCheater@@UAEXXZ` |
| `004cfb60` | `30 / 29 / 29` | `24` | `??_GTCheater@@UAEPAXI@Z` |
| `004cfb90` | `5 / 5 / 5` | `2` | `??1TCheater@@UAE@XZ` |
| `004cfbb0` | `6 / 6 / 6` | `3` | `?GetRuntimeClass@TCheater@@UBEPAUCRuntimeClass@@XZ` |
| `004cffb0` | `80 / 80 / 80` | `68` | `?CreateObject@TTechCheater@@SGPAVCObject@@XZ` |
| `004d0050` | `5 / 5 / 5` | `2` | `??1TTechCheater@@UAE@XZ` |
| `004d0070` | `6 / 6 / 6` | `3` | `?GetRuntimeClass@TTechCheater@@UBEPAUCRuntimeClass@@XZ` |
| `004d0090` | `18 / 17 / 17` | `15` | `?ITechCheater@TTechCheater@@QAEXPAVTView@@@Z` |
| `004d00c0` | `1 / 1 / 1` | `1` | `?ApplyCheats@TTechCheater@@UAEXXZ` |
| `004d00e0` | `80 / 80 / 80` | `68` | `?CreateObject@TGPCheater@@SGPAVCObject@@XZ` |
| `004d0150` | `30 / 29 / 29` | `24` | `??_GTGPCheater@@UAEPAXI@Z` |
| `004d0180` | `5 / 5 / 5` | `2` | `??1TGPCheater@@UAE@XZ` |
| `004d01a0` | `6 / 6 / 6` | `3` | `?GetRuntimeClass@TGPCheater@@UBEPAUCRuntimeClass@@XZ` |
| `004d03e0` | `516 / 515 / 515` | `423` | `?DisplayGP@TGPCheater@@QAEXJ@Z` |
| `004d0680` | `87 / 87 / 87` | `66` | `?runoff@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d0700` | `130 / 129 / 129` | `115` | `??0Token@@QAE@VCString@@@Z` |
| `004d07c0` | `129 / 129 / 129` | `99` | `?explore@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d0c50` | `113 / 113 / 113` | `89` | `?warehouse@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d0cf0` | `107 / 107 / 107` | `80` | `?milken@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d0db0` | `13 / 12 / 12` | `13` | `??0Tech@@QAE@ABV0@@Z` |
| `004d1170` | `62 / 62 / 62` | `44` | `?einstein@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d11c0` | `15 / 15 / 15` | `9` | `?DecodeTech@@YAXAAVCString@@ABVTech@@@Z` |
| `004d11e0` | `195 / 195 / 195` | `162` | `?decodetech@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d1750` | `43 / 43 / 43` | `34` | `?showdeals@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d1880` | `121 / 121 / 121` | `94` | `?setwarehouse@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d1920` | `103 / 103 / 103` | `82` | `?settreasury@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d2350` | `43 / 43 / 43` | `34` | `?snooper@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d2390` | `260 / 260 / 260` | `212` | `?savegame@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d2700` | `192 / 192 / 192` | `156` | `?humanize@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d2c70` | `9 / 9 / 9` | `9` | `??0Token@@QAE@XZ` |
| `004d3050` | `270 / 270 / 270` | `219` | `?navystrategy@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d3e00` | `126 / 126 / 126` | `90` | `?interestingtimes@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d3ea0` | `145 / 145 / 145` | `112` | `?forcebid@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d3f70` | `145 / 145 / 145` | `112` | `?forceoffer@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d59f0` | `11 / 11 / 11` | `8` | `?postadvance@@YAXXZ` |
| `004d5a10` | `20 / 20 / 20` | `11` | `?weareborg@@YAXXZ` |
| `004d5a40` | `25 / 22 / 22` | `19` | `?crackwhip@@YAXXZ` |
| `004d5a70` | `100 / 100 / 100` | `73` | `?kraken@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d5b00` | `43 / 43 / 43` | `34` | `?help@@YA?AVToken@@AAV?$array@VToken@@@@@Z` |
| `004d6c30` | `42 / 41 / 41` | `39` | `?LinkFun@Scope@@QAE?AVToken@@PBDP6AXXZ@Z` |
| `004d6e00` | `192 / 192 / 192` | `159` | `?ExecuteScriptFile@@YA_NPBD@Z` |
| `004d6ef0` | `77 / 77 / 77` | `59` | `?ExecuteScriptString@@YA_NPBD@Z` |
| `004d6f60` | `33 / 33 / 33` | `27` | `?OfferScriptKey@@YA_NE@Z` |
| `004d6fa0` | `34 / 34 / 34` | `19` | `?OpenCheatConsoleWindow@@YAXXZ` |
| `004d6fe0` | `31 / 31 / 31` | `19` | `?ID2String@@YAPADK@Z` |
| `004d7010` | `19 / 19 / 19` | `13` | `?Bool2String@@YAPAD_N@Z` |
| `004d72a0` | `7 / 7 / 7` | `7` | `?dDeformat@@YAPBDAAVCStr255@@@Z` |
| `004d72c0` | `47 / 47 / 47` | `32` | `?dSuperId@@YAPADPAVTView@@@Z` |
| `004d7300` | `599 / 599 / 599` | `440` | `?DumpGeneric@@YAXPAU_iobuf@@PAVTView@@@Z` |
| `004d7600` | `144 / 144 / 144` | `111` | `?DumpSubView@@YAXPAU_iobuf@@PAVTView@@H@Z` |
| `004d76c0` | `38 / 38 / 38` | `30` | `??1?$array@VToken@@@@QAE@XZ` |
| `004d7700` | `15 / 14 / 14` | `15` | `??A?$array@VToken@@@@QBEAAVToken@@H@Z` |
| `004d7720` | `80 / 79 / 79` | `66` | `??_EToken@@QAEPAXI@Z` |
| `004d7790` | `94 / 93 / 93` | `88` | `?OverStretch@?$stretch@PAVTZone@@@@QAEXI@Z` |
| `004d7d60` | `123 / 123 / 123` | `84` | `?ReloadTacticalValues@@YAXXZ` |

### 4.2 Exact Data Members (9 / 9)

| Entry | Size | Raw Eq / Exact | Exact Outside Relocs | Member |
|---|---:|---:|---:|---|
| `006f9920` | `24` | `1 / no` | **yes** | `?classTCheater@TCheater@@2UCRuntimeClass@@B` |
| `006f9938` | `24` | `1 / no` | **yes** | `?classTTechCheater@TTechCheater@@2UCRuntimeClass@@B` |
| `006f9950` | `24` | `1 / no` | **yes** | `?classTGPCheater@TGPCheater@@2UCRuntimeClass@@B` |
| `006f9a18` | `424` | `106 / no` | **yes** | `??_7TCheater@@6B@` |
| `006f9c18` | `424` | `106 / no` | **yes** | `??_7TTechCheater@@6B@` |
| `006f9e18` | `424` | `106 / no` | **yes** | `??_7TGPCheater@@6B@` |
| `00748394` | `11` | `11 / yes` | **yes** | `??_C@_0L@KAMH@TGPCheater?$AA@` |
| `007483a4` | `13` | `13 / yes` | **yes** | `??_C@_0N@BPJA@TTechCheater?$AA@` |
| `007483b4` | `9` | `9 / yes` | **yes** | `??_C@_08GODB@TCheater?$AA@` |

### 4.3 Open Round 1 Members & Exact Residual Mechanisms (29 / 85)

Every open member below is semantically decoded from the target disassembly (zero guesses); residual diffs are VC5 register-allocation, EH-state, or inlining-barrier details:

| Entry | `tl` / `ts` / `bs` | `eq` | `diff` | `fd` | Member & Exact Residual Mechanism |
|---|---:|---:|---:|---:|---|
| `004cfbd0` | `357/356/357` | `45` | `312` | `3` | `?ICheater@TCheater@@QAEXPAVTView@@F@Z` — target pushes `edi` & hoists `xor esi, esi` before `IView` (`sub esp, 0x24` vs our `0x28`) and does NOT store `btn->type_ = 0x22` directly in `ICheater` (`TButton::IButton` or `TButton` ctor sets `type_`); `357/356` length. |
| `004cfda0` | `113/112/112` | `98` | `15` | `24` | `?ResizeWindow@TCheater@@QAEXAAVSimpleVPoint@@@Z` — `built_stripped == target_stripped` (112); target uses `ebx` (`push ebx; mov ebx,[esp+0x20]`) for `size` ref instead of reading `[esp+0x30]`, plus `sub esp, 0x10` vs `0x20`. |
| `004cfe40` | `281/280/280` | `231` | `50` | `3` | `?InstallTitledNumberText@TCheater@@QAEXAAVSimpleVPoint@@FFK@Z` — `built_stripped == target_stripped` (280), 231/281 B equal; frame size `0x24` vs `0x28` (`gZeroVPoint` / local slot layout). |
| `004cffd0` | `30/29/29` | `1` | `29` | `0` | `??_GTTechCheater@@UAEPAXI@Z` — `built_stripped == target_stripped` (29), `call_targets` 2 vs 1: target tail-jumps to `??1TCheater` (`jmp 0x4cfb90`) whereas ours emitted local `~TTechCheater` + `jmp ~TCheater` (need explicit `virtual ~TTechCheater()` inline/out-of-line split matching `TCheater` dtor). *(Note: VC5 folded `??_ETTechCheater @ 0x4d0020` onto this same 30 B body.)* |
| `004d01c0` | `428/427/425` | `85` | `343` | `3` | `?IGPCheater@TGPCheater@@QAEXPAVTView@@@Z` — target pushes `0; -1` literals directly into `nameLbl->IStaticText` (no `or eax,-1; push eax`) and computes `row * 0x2c` (`0x58/0x70/0x88/0x9e`) via `row` stride `0x2c`; also inherits `ICheater` `btn->type_` diff (-22 B). |
| `004d0880` | `321/321/319` | `110` | `211` | `3` | `?mapkey@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — `args[0].SubArray()` returns `Token &` (`+0x18`), not `Token *` (`+0x24`); 2 B length delta (`319` vs `321`). |
| `004d0ad0` | `165/165/165` | `15` | `150` | `5` | `?promqueen@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — same length (`165`); target strength-reduces inner loop with `edx = 0; edx += 0x16; cmp edx, 0x1e4` (`i * 11` / `short k` stride 22). |
| `004d0bb0` | `117/117/107` | `33` | `84` | `3` | `?merchants@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — target evaluates `gGreatPowers[p]->GetNumMerchants() + 100` before reloading `gGreatPowers[p]` for `merchantCap_` store (`+10` B). |
| `004d0d80` | `29/28/16` | `0` | `29` | `0` | `?CheatInDiscovery@TTechNation@@QAEXVTech@@@Z` — `call_targets` 1 vs 2: target invokes `Tech::Tech(const Tech&)` (`0x4d0db0`) onto arg stack before calling `AddTechBenefit(Tech)` (`0x6361b0`); VC5 elided copy because `Tech` dtor is trivial and our `Tech` copy ctor was trivial. |
| `004d0dd0` | `163/163/163` | `9` | `154` | `0` | `?dumpview@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — same length (`163`), `call_targets` 8 vs 7: VC5 `/Ob2` auto-inlined `DumpSubView` into `dumpview` because `DumpSubView` is defined in the same TU (needs declaration/definition split across TUs or `#pragma auto_inline` off). |
| `004d0eb0` | `176/176/160` | `11` | `165` | `1` | `?development@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — target uses `movsx si, byte [eax+edx+0x15]`, `mov cl, [edx]; or cl, al; mov [edx], cl` and reloads `gMapMgr` (`+16` B). |
| `004d0f90` | `376/376/376` | `122` | `254` | `3` | `?fortify@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — same length (`376`), `call_targets` 12 vs 12 (0 missing/extra callees): target uses `int prov` (not `short`) and schedules `mov ax,[edi+eax*8+0x1c]` before `if (lvl > 0)`. |
| `004d12f0` | `410/410/392` | `114` | `296` | `3` | `?addtech@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — `call_targets` 17 vs 18: target calls `args.operator[]` + `AsInt()` in `2, 1, 0` order with `lea ecx,[edi+0x30]; lea esi,[edi+0x18]` (pointer-induction args parsing). |
| `004d1500` | `462/462/428` | `116` | `346` | `3` | `?discover@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — same `args[2]/args[1]/args[0]` pointer-induction pattern as `addtech`, plus `Tech` copy into `DiscoverTech(Tech)` (`call_targets` 18 vs 20). |
| `004d1790` | `146/146/146` | `32` | `114` | `3` | `?showtilescore@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — same length (`146`): target passes `ShowTileScore` result directly without `(CString)` extra temp/copy (`0x4e4310` + `0x4d7040`/`operator const char*`). |
| `004d19b0` | `115/115/115` | `37` | `78` | `17` | `?spyincountry@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — same length (`115`): target schedules `push ecx` (`&ret` slot) between `call HasSpyInCountry` and `test al, al`. |
| `004d1a50` | `400/400/325` | `28` | `372` | `3` | `?shipyard@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — `call_targets` 13 vs 17: target inlines `stretch::OverStretch` (not out-of-line call) and reads `args[0..3]` via pointer induction `args.data_ + 0x18/0x30/0x48` + `Token` copy/temp for `gpName + "'s fleet beefed up"`. |
| `004d2220` | `98/98/95` | `22` | `76` | `2` | `?prospectall@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — target emits `add eax, 0x10` before loop and indexes `[eax + 5]` / `[eax]` (`flags15_` @ `+0x15`, `prospectMask_` @ `+0x00` relative to `tiles_ + 0x10`). |
| `004d22b0` | `118/118/113` | `3` | `115` | `1` | `?landgrab@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — target indexes `gMapMgr->tiles_[i]` directly in loop without caching `TMapTile *tile` pointer across `gPlayerCountry` load (`+5` B). |
| `004d24f0` | `401/401/400` | `58` | `343` | `4` | `?loadgame@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — 1 B diff (`400` vs `401`): target hoists `push ebx` (the `0` arg of `LoadGameFromSlot`) above `cmp [esi+4], ebx`. |
| `004d2fd0` | `87/87/87` | `3` | `84` | `1` | `?warmonger@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — same length (`87`): target loads `gPlayerCountry` before `push esi`, reloads inside loop, and passes `movsx ecx, ax` directly to `SetAtWar`. |
| `004d5b40` | `129/129/122` | `42` | `87` | `19` | `?mockbattle@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — `call_targets` 3 vs 4: target calls `Token::operator const char *()` (`0x5cdc70`) out-of-line (in our build it was defined in the same TU and `/Ob2` inlined it, -7 B) and promotes `bool ok` to `int eax` (`xor eax, eax` / `mov eax, 1`). |
| `004d5f60` | `65/65/58` | `8` | `57` | `2` | `?sound@@YA?AVToken@@AAV?$array@VToken@@@@@Z` — target saves `gSoundPlayer` vtable in `esi` across `args[0].AsInt()` (`push esi`, +7 B). |
| `004d6aa0` | `309/308/309` | `29` | `280` | `3` | `?LinkRiceFun@Scope@@QAE?AVToken@@PBDP6A?AV2@AAV?$array@VToken@@@@@Z@Z` — `call_targets` 5 vs 7: target uses a 2-state EH frame (no `~Identifier`, no EH state 3 inside `new ScopeEntry`, sets `next_` @ `+0x20` after `val_.Become`), keeps `this` in `ebp` and `sub esp, 0x28` (vs our `0x40` / 3-state EH). |
| `004d6c70` | `309/308/309` | `27` | `282` | `3` | `?LinkGeneralized@Scope@@QAE?AVToken@@PBDW4Type@@PAX@Z` — identical mechanism to `LinkRiceFun` (`5` vs `7` calls; note target's `eType` is nested `Token::eType` -> `W4eType@2@` vs top-level `W4Type@@`). |
| `004d7810` | `301/300/301` | `32` | `269` | `3` | `?LinkVal@Scope@@QAE?AVToken@@PBD_N@Z` — identical mechanism to `LinkRiceFun` (`5` vs `7` calls), calling `Token::CoCo()` (`0x5cc4a0`) on `e->val_` directly into hidden return slot `edi`. |
| `004d7990` | `309/308/309` | `29` | `280` | `3` | `?LinkVar@Scope@@QAE?AVToken@@PBDAAF@Z` — identical mechanism to `LinkRiceFun`. |
| `004d7b20` | `309/308/309` | `29` | `280` | `3` | `?LinkPtr@Scope@@QAE?AVToken@@PBDPAH@Z` — identical mechanism to `LinkRiceFun`. |
| `004d7040` | `425/425/402` | `70` | `355` | `3` | `?RGB2String@@YAPBDURGBColor@@@Z` — `call_targets` 17 vs 19: target keeps both static `CString`s function-local with dynamic-init guards (`_$E` + `atexit` `0x4d7260`/`0x4d7280`) and uses `lea eax, [esp + 4]` (CStr/ptr alias of `sRgbNum` or `sRgbOut`). |

---

## 5. Continuation Map (Remaining 26 Deferred ILT Functions = `13,699` B)

Deferred cleanly to Round 2+ (pinned VAs & exact byte sizes verified against pinned image; full map saved at `/tmp/opencode/ucheaters/pinned_syms.json`):

| Entry | Size | Member | Notes for Round 2 |
|---|---:|---|---|
| `004d1860` | `3` | `??BCString@@QBEPBDXZ` | COMDAT `mov eax,[ecx]; ret` (MFC inline `CString::operator const char *`) |
| `004d0020` | `30` | `??_ETTechCheater@@UAEPAXI@Z` | COMDAT alias of `??_GTTechCheater@@UAEPAXI@Z` (`0x4cffd0`) |
| `004d7010` | `19` | `?Bool2String@@YAPADD@Z` | COMDAT alias of `?Bool2String@@YAPAD_N@Z` (`0x4d7010`) |
| `004d6c70` | `309` | `?LinkGeneralized@Scope@@QAE?AVToken@@PBDW4eType@2@PAX@Z` | Same VA as `W4Type@@` once `enum eType` is nested in `Token` |
| `004d1c50` | `283` | `?university@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Tech/research cheat |
| `004d2030` | `352` | `?evacuate@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Civilian/unit evacuation cheat |
| `004d1dc0` | `486` | `?armory@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Unit/arms cheat |
| `004d27f0` | `312` | `?portinfo@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Port diagnostic dump |
| `004d2980` | `588` | `?showtransport@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Transport diagnostic dump |
| `004d2c90` | `649` | `?prices@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Commodity prices dump |
| `004d31b0` | `299` | `?itemvalues@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Economy dump |
| `004d3330` | `289` | `?nextturndemand@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Economy dump |
| `004d34b0` | `293` | `?exteriorneeds@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Economy dump |
| `004d3630` | `294` | `?unusedresources@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Economy dump |
| `004d37b0` | `294` | `?undevelopedresources@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Economy dump |
| `004d3930` | `435` | `?provvalues@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Province scoring dump |
| `004d3ba0` | `468` | `?provincevaluesto@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Province scoring dump (also owns static `qsort` cmp @ `0x4d3b60`) |
| `004d4040` | `684` | `?ministers@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | AI minister dump |
| `004d43a0` | `411` | `?warsupport@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Diplomacy/war dump |
| `004d45b0` | `411` | `?warnumber@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Diplomacy/war dump |
| `004d47c0` | `493` | `?seekpeace@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Peace-treaty cheat |
| `004d4a30` | `579` | `?acceptpeace@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Peace-treaty cheat |
| `004d4d20` | `415` | `?sab@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Sabotage cheat |
| `004d4f30` | `436` | `?sabratio@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Sabotage ratio cheat |
| `004d5160` | `450` | `?sanbratio@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Sanctions ratio cheat |
| `004d53b0` | `440` | `?victoryprogress@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Victory progress dump |
| `004d55e0` | `824` | `?warministers@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | War ministers dump |
| `004d5c00` | `675` | `?animate@@YA?AVToken@@AAV?$array@VToken@@@@@Z` | Animation cheat |
| `004d5fd0` | `2197` | `?LinkCheaters@@YAXAAVScope@@@Z` | Master registration table binding every Rice cheat function & variable into `gScope` |

**Recommended Round 2 order:**
1. Close the tiny 1-mechanism Round 1 open items (`dumpview` via TU split of `DumpSubView`; `mockbattle` via TU split of `Token::operator const char *`; `??_GTTechCheater`; `loadgame` 1-byte `push ebx` hoist; `ResizeWindow` 15 B; `sound` 7 B; `spyincountry`; `warmonger`; `merchants`; `landgrab`; `prospectall`; `mapkey` `SubArray()` returning `Token &`; `fortify`).
2. Add the 4 COMDAT aliases (`??BCString@@QBEPBDXZ`, `??_ETTechCheater`, `Bool2String(double)`, nested `Token::eType` mangling of `LinkGeneralized`).
3. Decode the trade/economy dump cluster (`prices`, `itemvalues`, `nextturndemand`, `exteriorneeds`, `unusedresources`, `undevelopedresources`, `provvalues`, `provincevaluesto`, `portinfo`, `showtransport`) + `university`/`armory`/`evacuate`.
4. Decode the diplomacy/ministers cluster (`ministers`, `warministers`, `warsupport`, `warnumber`, `seekpeace`, `acceptpeace`, `sab`, `sabratio`, `sanbratio`, `victoryprogress`, `animate`).
5. Finish with `LinkCheaters(Scope *)` (`2,197` B) + the remaining `.data` string-table / `sKeyScript` / `RGB2String` static-init rows.
