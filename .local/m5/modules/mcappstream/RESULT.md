# McAppStream.obj module result (private) — NEW-MODULE BOOTSTRAP ROUND 1

Unit: **`D:\Epsilon\McAppStream.cpp`** — the complete `TStream` / `TFileStream` / `TCountingStream` / `THandleStream` serialization TU (88 unique code functions = 92 earlier-map publics counting the 4 `??_E`/`??_G` aliases, 2,655 code bytes in the pinned image; plus 15 data objects = 4 `CRuntimeClass` records, 4 vtables, 7 string literals = 981 data bytes).

Status: **80 of 88 code members EXACT outside relocation masks (`55/88` raw exact in object AND `55/88` raw exact in linked `host.exe`, `2,018/2,203` unmasked object bytes equal = 91.6%, `0` missing, `0/88` length mismatches) + 15/15 data objects exact (`7` raw exact strings + `4` exact records + `4` exact-extent vtables, `145/145` unmasked bytes equal, `0` missing) — every non-ctor/CreateObject method in the entire TU is 100% byte-exact (80/80)!**
The **only 8 open code members** are the 4 `(CreateObject, ??0)` constructor pairs of the 4 classes — **all 8 share a single documented VC5 SP3 scheduling wall** (identical exact lengths on all 8, identical semantics and callees, all 8 non-ctor methods of all 4 classes 100% exact). See §5 for the measured wall and do not re-grind without a new mechanism.

Evidence prefix: **`mcas`** (verified unused prior to bootstrap).

---

## 1. Recon & Anchors (all in pinned target; SHA-256 verified before every read)

Target: `/mnt/c/Program Files (x86)/GOG Galaxy/Games/Imperialism II/Imperialism II.exe` (4,024,320 bytes), SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.

Note on `.local/evidence/census/units.json`: the census recorded the 4 `CRuntimeClass` records at decimal `7290816..7290888` (`0x6f3e00..0x6f3e48`), which in the pinned binary is actually an ILT block (`0x6f3e00..0x6f3e54`). The true `.rdata` `CRuntimeClass` records sit at **`0x006f3fc0..0x006f4020`** (verified by pointer xref from each class-name string in `.data`).

1. **Four `CRuntimeClass` records in `.rdata` (const `@@B`, schema `0xFFFF` = `IMPLEMENT_DYNCREATE`, 0 `_$E` initializers)**:
   - `?classTStream@TStream@@2UCRuntimeClass@@B` @ **`0x006f3fc0`**: `{name 0x00747928 "TStream", size 100 (0x64), schema 0xFFFF, create ILT 0x00403f49 → 0x0049cac0, base 0x00747828 (classTObject), next 0}`
   - `?classTFileStream@TFileStream@@2UCRuntimeClass@@B` @ **`0x006f3fd8`**: `{name 0x00747918 "TFileStream", size 104 (0x68), schema 0xFFFF, create ILT 0x00403d2d → 0x0049d350, base 0x006f3fc0 (classTStream), next 0}`
   - `?classTCountingStream@TCountingStream@@2UCRuntimeClass@@B` @ **`0x006f3ff0`**: `{name 0x00747904 "TCountingStream", size 108 (0x6c), schema 0xFFFF, create ILT 0x00402612 → 0x0049d740, base 0x006f3fc0 (classTStream), next 0}`
   - `?classTHandleStream@THandleStream@@2UCRuntimeClass@@B` @ **`0x006f4008`**: `{name 0x007478f4 "THandleStream", size 120 (0x78), schema 0xFFFF, create ILT 0x00405191 → 0x0049d9e0, base 0x006f3fc0 (classTStream), next 0}`
2. **Four vtables in `.rdata`** (`0x006f4038..0x006f43d0`, 20 bytes zero gap after each):
   - `??_7TStream@@6B@` @ **`0x006f4038`** (49 slots = 196 B): slots 0..9 = `TObject` (`GetRuntimeClass` 0x49cb50, `??_G` 0x49cbf0, `TObject::Serialize` 0x499770, `CObject::AssertValid` 0x4144b0, `CObject::Dump` 0x4144d0, `TObject::WriteTo` 0x499860, `TObject::ReadFrom` 0x499880, `TStream::Free` 0x49cc90, `TObject::Clone` 0x484d00, `TObject::ShallowClone` 0x423a10); slots 10..48 = 39 `TStream` virtuals (note: `ReadString(char*, short)` is slot 27 = `+0x6c` at 0x49ce80 and `ReadString(CString&, short)` is slot 28 = `+0x70` at 0x49ce30 — reversed relative to source order, proven by `CString::GetBuffer/ReleaseBuffer` in 0x49ce30; similarly `WriteString(char*)` is slot 42 = `+0xa8` at 0x49d250 and `WriteString(const CString&)` is slot 43 = `+0xac` at 0x49d210; `ReadStreamObject`/`WriteStreamObject` are COMDAT-folded at 0x49ded0/0x49def0, inside the McAppUI span, just like the earlier map).
   - `??_7TFileStream@@6B@` @ **`0x006f4128`** (49 slots = 196 B): overrides slots 0, 1, 10, 11, 12, 13, 15, 28, 30, 43, 44, 45.
   - `??_7TCountingStream@@6B@` @ **`0x006f4218`** (49 slots = 196 B): overrides slots 0, 1, 10, 11, 12, 13, 30.
   - `??_7THandleStream@@6B@` @ **`0x006f4308`** (50 slots = 200 B): overrides slots 0, 1, 7, 10, 11, 12, 13, 15, 30, and adds slot 49 (`+0xc4`) `GrowthSize(long)` at 0x49dc70.
3. **Seven string literals in `.data`** (`0x007478f4..0x0074796c` — all 7 content-hash mangles match the earlier map 100%):
   - `??_C@_0O@PIAF@THandleStream?$AA@` @ `0x007478f4` (14 B)
   - `??_C@_0BA@FJFG@TCountingStream?$AA@` @ `0x00747904` (16 B)
   - `??_C@_0M@DCH@TFileStream?$AA@` @ `0x00747918` (12 B)
   - `??_C@_07DMO@TStream?$AA@` @ `0x00747928` (8 B)
   - `??_C@_0BL@ICIN@D?3?2Epsilon?2McAppStream?4cpp?$AA@` @ `0x00747934` (27 B) — census literal `D:\Epsilon\McAppStream.cpp`
   - `??_C@_0M@FAMK@Nil?5Pointer?$AA@` @ `0x00747954` (12 B)
   - `??_C@_07NFOP@Failure?$AA@` @ `0x00747964` (8 B)
4. **Total TU scope**: 88 unique code functions (92 earlier-map publics including 4 `??_E` aliases at the 4 `??_G` addresses) spanning `0x0049cac0..0x0049ddce` (plus COMDATs at `0x0049ded0..0x0049def2`) = **2,655 code bytes** + **15 data objects (981 bytes)** = **103 member rows**. Zero unmapped functions in the span; 1-to-1 match with the earlier-build map (`.local/evidence/map_symbols_private.jsonl` lines 1053..1144, 10579..10586, 12846..12852).
5. **External callees & globals (pinned-image verified)**:
   - `SecureHash::SecureHash()` (`0x004b0fc0` via ILT `0x004037e2`, owned by `SecureHash.obj`): initializes MD5/SHA state `{0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476, 0xc3d2e1f0}` and two zero dwords at `+0x14/+0x18`, total struct size `0x5c` (92 B = 5×4 state + 2×4 count + 64 buffer).
   - `Break(const char *file, long line)` (`0x00499f50` via ILT `0x00405222`, owned by `McApp.obj`): called with `(__FILE__, 0x77)` in `LookupClassID`, `(__FILE__, 0x199)` in `RegisterClassID`, `(__FILE__, 0x34e)` in `TFileStream::ReadBytes`, `(__FILE__, 0x39a)` in `TFileStream::WriteBytes`.
   - `gLoadVersion` (`0x00747c94`, owned by `UAmbit.obj`, `.data` init `-1`): read in `TStream::WasValidData()` (`cmp eax, 0x4b`).
   - `gStreamLookupCheck` (`0x00759cf8`, `.bss`, sole xref `0x49ccf1`) and `gStreamRegisterCheck` (`0x00759cfc`, `.bss`, sole xref `0x49cfe1`): zero-initialized BSS flags (defined in host).
   - `nafxcw.lib`: `operator new` (`0x6a73a5`), `operator delete` (`0x6a73e1`), `CString::GetBuffer` (`0x6a797d`), `CString::ReleaseBuffer` (`0x6a79cc`), `CArchive::Read` (`0x6b41a2`), `CArchive::Write` (`0x6b42b0`), `CArchive::ReadObject` (`0x6b46da`), `CArchive::WriteObject` (`0x6b465d`), `operator<<(CArchive&, const CString&)` (`0x6b3dac`), `operator>>(CArchive&, CString&)` (`0x6b3e26`).
   - `libcmt.lib`: `memcpy` (`0x6825f0`), `strlen` (inlined `repne scasb`).
   - `USER32.dll!MessageBoxA` (`IAT 0x0076c5e4`).
   - `KERNEL32.dll`: `GlobalSize` (`0x0076c200`), `GlobalReAlloc` (`0x0076c224`), `GlobalLock` (`0x0076c1f0`), `GlobalUnlock` (`0x0076c240`).
   - `??1TFileStream@@UAE@XZ` (`0x00499840` via ILT `0x00407432`, owned by `McApp.obj`): collapsed 7-byte `mov [ecx], ??_7CObject; ret` (matching `i McApp.obj` line 880 in earlier map).
6. **Staging isolation**: `compile.sh` and `build.sh` stage ONLY `McAppStream.cpp`, `mcappstream_decls.h`, `mcappstream_host.h`, `mcappstream_host.cpp` into `/mnt/c/Temp/openimp2/src-d/Epsilon/` so `__FILE__` expands to `"D:\Epsilon\McAppStream.cpp"` with zero collision against any other `D:\Epsilon\` module (`cdib`, `mainfrm`, `mcappui`, `mcwindow`).

---

## 2. Class Layouts (every offset & size proven by records + code + compile-time asserts)

- **`SecureHash`** (`sizeof == 0x5c`, owned by `SecureHash.obj`): `unsigned long state_[5]` (+0x00), `unsigned long count_[2]` (+0x14), `unsigned char buffer_[0x40]` (+0x1c).
- **`TStreamFlags`** (`sizeof == 0x04`): `volatile unsigned char reading_` (+0x00 → TStream `+0x60`, init `0`), `unsigned char writing_` (+0x01 → TStream `+0x61`, init `0`, then set to `1` in `TStream::TStream()`), `unsigned char f62_[2]` (+0x02 → TStream `+0x62..+0x63`, uninitialized alignment pad).
- **`TStreamState`** (`sizeof == 0x60`): `struct TStreamState : public SecureHash, public TStreamFlags {}` — places `SecureHash` at `+0x00` (`TStream + 0x04`) and `TStreamFlags` at `+0x5c` (`TStream + 0x60`).
- **`RGBColor`** (`sizeof == 0x04`): `unsigned char red, green, blue, alpha;` (Mac QuickDraw 32-bit `RGBColor` matching `wmovie`/`uocean`/`uturnsummary`; proven by `push 4` in `ReadRGBColor`/`WriteRGBColor`).
- **`TStream`** (`sizeof == 0x64 = 100`, 49 vtable slots): `TObject` (+0x00 vptr), `TStreamState state_` (+0x04..+0x63).
- **`TFileStream`** (`sizeof == 0x68 = 104`, 49 vtable slots): `TStream` (+0x00..+0x63), `TFile *file_` (+0x64; `file_->archive_` at `+0x04` is `CArchive *`).
- **`TCountingStream`** (`sizeof == 0x6c = 108`, 49 vtable slots): `TStream` (+0x00..+0x63), `long position_` (+0x64), `long size_` (+0x68).
- **`THandleStream`** (`sizeof == 0x78 = 120`, 50 vtable slots): `TStream` (+0x00..+0x63), `HGLOBAL handle_` (+0x64), `long position_` (+0x68), `long size_` (+0x6c), `long growthSize_` (+0x70), `char ownsHandle_` (+0x74, untouched by any method in this TU).

---

## 3. Member Table (all 88 code + 15 data = 103 rows)

Three numbers + `built_stripped` vs `target_stripped` (canonical `mcas-a` == `mcas-b`; object total `2,018 / 2,203` unmasked equal, `452` relocation bytes masked; linked exact `55/88`, `890` raw / `1,312` padded; gaps `53/53` exact, `848` B, 1 layout diff = `ReadStreamObject`/`WriteStreamObject` COMDAT placement at `0x49ded0`).

### Code members (88 total: 80 exact, 8 open on 1 shared wall; 0/88 length mismatches)

| # | Member | Target VA | tgt/built B | bs/ts | Object eq/unm (mask) | Linked | Verdict / State |
|---|--------|-----------|-------------|-------|----------------------|--------|-----------------|
| 1 | `?CreateObject@TStream@@SGPAVCObject@@XZ` | `0x0049cac0` | 106/106 | 106/106 | 23/74 (32m) | reloc | CLEARED — **OPEN (wall)** |
| 2 | `?GetRuntimeClass@TStream@@UBEPAUCRuntimeClass@@XZ` | `0x0049cb50` | 6/6 | 6/6 | 2/2 (4m) | reloc | CLEARED — **exact** |
| 3 | `??0TStream@@QAE@XZ` | `0x0049cb70` | 87/87 | 87/87 | 28/59 (28m) | reloc | CLEARED — **OPEN (wall)** |
| 4 | `??_GTStream@@UAEPAXI@Z` (alias `??_E`) | `0x0049cbf0` | 30/30 | 29/29 | 22/22 (8m) | reloc | CLEARED — **exact** |
| 5 | `??1TStream@@UAE@XZ` | `0x0049cc20` | 7/7 | 7/7 | 3/3 (4m) | reloc | CLEARED — **exact** |
| 6 | `?IStream@TStream@@QAEXXZ` | `0x0049cc40` | 1/1 | 1/1 | 1/1 (0m) | **exact** | CLEARED — **exact** |
| 7 | `?AtEnd@TStream@@UAEDXZ` | `0x0049cc60` | 26/26 | 26/26 | 26/26 (0m) | **exact** | CLEARED — **exact** |
| 8 | `?Free@TStream@@UAEXXZ` | `0x0049cc90` | 12/12 | 12/12 | 12/12 (0m) | **exact** | CLEARED — **exact** |
| 9 | `?GetPosition@TStream@@UAEJXZ` | `0x0049ccb0` | 3/3 | 3/3 | 3/3 (0m) | **exact** | CLEARED — **exact** |
| 10 | `?GetSize@TStream@@UAEJXZ` | `0x0049ccd0` | 3/3 | 3/3 | 3/3 (0m) | **exact** | CLEARED — **exact** |
| 11 | `?LookupClassID@TStream@@UAEJJ@Z` | `0x0049ccf0` | 29/29 | 28/28 | 17/17 (12m) | reloc | CLEARED — **exact** |
| 12 | `?ReadBytes@TStream@@UAEXPAXJ@Z` | `0x0049cd20` | 3/3 | 2/2 | 3/3 (0m) | **exact** | CLEARED — **exact** |
| 13 | `?ReadByte@TStream@@UAEEXZ` | `0x0049cd40` | 19/19 | 19/19 | 19/19 (0m) | **exact** | CLEARED — **exact** |
| 14 | `?ReadBoolean@TStream@@UAEDXZ` | `0x0049cd70` | 19/19 | 19/19 | 19/19 (0m) | **exact** | CLEARED — **exact** |
| 15 | `?ReadCharacter@TStream@@UAEXAAF@Z` | `0x0049cda0` | 21/21 | 20/20 | 21/21 (0m) | **exact** | CLEARED — **exact** |
| 16 | `?ReadInteger@TStream@@UAEFXZ` | `0x0049cdd0` | 20/20 | 20/20 | 20/20 (0m) | **exact** | CLEARED — **exact** |
| 17 | `?ReadLong@TStream@@UAEJXZ` | `0x0049ce00` | 19/19 | 19/19 | 19/19 (0m) | **exact** | CLEARED — **exact** |
| 18 | `?ReadString@TStream@@UAEXAAVCString@@F@Z` | `0x0049ce30` | 60/60 | 59/59 | 52/52 (8m) | reloc | CLEARED — **exact** |
| 19 | `?ReadString@TStream@@UAEXPADF@Z` | `0x0049ce80` | 36/36 | 35/35 | 36/36 (0m) | **exact** | CLEARED — **exact** |
| 20 | `?ReadPoint@TStream@@UAE?AVCPoint@@XZ` | `0x0049cec0` | 38/38 | 37/37 | 38/38 (0m) | **exact** | CLEARED — **exact** |
| 21 | `?ReadVPoint@TStream@@UAEXAAVSimpleVPoint@@@Z` | `0x0049cf00` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 22 | `?ReadRect@TStream@@UAEXAAVCRect@@@Z` | `0x0049cf20` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 23 | `?ReadVRect@TStream@@UAEXAAVVRect@@@Z` | `0x0049cf40` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 24 | `?ReadRGBColor@TStream@@UAEXAAURGBColor@@@Z` | `0x0049cf60` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 25 | `?ReadIDType@TStream@@UAEKXZ` | `0x0049cf80` | 19/19 | 19/19 | 19/19 (0m) | **exact** | CLEARED — **exact** |
| 26 | `?ReadWordAlign@TStream@@UAEXXZ` | `0x0049cfb0` | 30/30 | 30/30 | 30/30 (0m) | **exact** | CLEARED — **exact** |
| 27 | `?RegisterClassID@TStream@@UAEXJJ@Z` | `0x0049cfe0` | 30/30 | 29/29 | 18/18 (12m) | reloc | CLEARED — **exact** |
| 28 | `?SetPosition@TStream@@UAEXJ@Z` | `0x0049d010` | 3/3 | 2/2 | 3/3 (0m) | **exact** | CLEARED — **exact** |
| 29 | `?SetSize@TStream@@UAEXJ@Z` | `0x0049d030` | 3/3 | 2/2 | 3/3 (0m) | **exact** | CLEARED — **exact** |
| 30 | `?WriteBytes@TStream@@UAEXPBXJ@Z` | `0x0049d050` | 3/3 | 2/2 | 3/3 (0m) | **exact** | CLEARED — **exact** |
| 31 | `?WriteByte@TStream@@UAEXE@Z` | `0x0049d070` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 32 | `?WriteBoolean@TStream@@UAEXD@Z` | `0x0049d090` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 33 | `?WriteCharacter@TStream@@UAEXF@Z` | `0x0049d0b0` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 34 | `?WriteInteger@TStream@@UAEXF@Z` | `0x0049d0d0` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 35 | `?WriteLong@TStream@@UAEXJ@Z` | `0x0049d0f0` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 36 | `?WritePoint@TStream@@UAEXVCPoint@@@Z` | `0x0049d110` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 37 | `?WriteVPoint@TStream@@UAEXABVSimpleVPoint@@@Z` | `0x0049d130` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 38 | `?WriteRect@TStream@@UAEXABVCRect@@@Z` | `0x0049d150` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 39 | `?WriteVRect@TStream@@UAEXABVVRect@@@Z` | `0x0049d170` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 40 | `?WriteRGBColor@TStream@@UAEXABURGBColor@@@Z` | `0x0049d190` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 41 | `?WriteIDType@TStream@@UAEXK@Z` | `0x0049d1b0` | 15/15 | 14/14 | 15/15 (0m) | **exact** | CLEARED — **exact** |
| 42 | `?WriteWordAlign@TStream@@UAEXXZ` | `0x0049d1d0` | 35/35 | 35/35 | 35/35 (0m) | **exact** | CLEARED — **exact** |
| 43 | `?WriteString@TStream@@UAEXABVCString@@@Z` | `0x0049d210` | 38/38 | 38/38 | 38/38 (0m) | **exact** | CLEARED — **exact** |
| 44 | `?WriteString@TStream@@UAEXPAD@Z` | `0x0049d250` | 49/49 | 48/48 | 49/49 (0m) | **exact** | CLEARED — **exact** |
| 45 | `?WasValidData@TStream@@QAE_NXZ` | `0x0049d2a0` | 87/87 | 87/87 | 75/75 (12m) | reloc | CLEARED — **exact** |
| 46 | `?WriteValidityCheck@TStream@@QAEXXZ` | `0x0049d320` | 26/26 | 26/26 | 26/26 (0m) | **exact** | CLEARED — **exact** |
| 47 | `?ReadStreamObject@TStream@@UAEDAAPAVTObject@@@Z` | `0x0049ded0` | 5/5 | 4/4 | 5/5 (0m) | **exact** | CLEARED — **exact** |
| 48 | `?WriteStreamObject@TStream@@UAEXPAVTObject@@D@Z` | `0x0049def0` | 3/3 | 2/2 | 3/3 (0m) | **exact** | CLEARED — **exact** |
| 49 | `?CreateObject@TFileStream@@SGPAVCObject@@XZ` | `0x0049d350` | 130/130 | 130/130 | 85/94 (36m) | reloc | CLEARED — **OPEN (wall)** |
| 50 | `?GetRuntimeClass@TFileStream@@UBEPAUCRuntimeClass@@XZ` | `0x0049d410` | 6/6 | 6/6 | 2/2 (4m) | reloc | CLEARED — **exact** |
| 51 | `??0TFileStream@@QAE@XZ` | `0x0049d430` | 92/92 | 92/92 | 51/64 (28m) | reloc | CLEARED — **OPEN (wall)** |
| 52 | `??_GTFileStream@@UAEPAXI@Z` (alias `??_E`) | `0x0049d4b0` | 30/30 | 29/29 | 22/22 (8m) | reloc | CLEARED — **exact** |
| 53 | `?IFileStream@TFileStream@@QAEXPAVTFile@@@Z` | `0x0049d4e0` | 10/10 | 9/9 | 10/10 (0m) | **exact** | CLEARED — **exact** |
| 54 | `?GetPosition@TFileStream@@UAEJXZ` | `0x0049d500` | 16/16 | 14/14 | 16/16 (0m) | **exact** | CLEARED — **exact** |
| 55 | `?GetSize@TFileStream@@UAEJXZ` | `0x0049d520` | 14/14 | 14/14 | 14/14 (0m) | **exact** | CLEARED — **exact** |
| 56 | `?SetPosition@TFileStream@@UAEXJ@Z` | `0x0049d540` | 24/24 | 23/23 | 24/24 (0m) | **exact** | CLEARED — **exact** |
| 57 | `?SetSize@TFileStream@@UAEXJ@Z` | `0x0049d570` | 22/22 | 21/21 | 22/22 (0m) | **exact** | CLEARED — **exact** |
| 58 | `?ReadBytes@TFileStream@@UAEXPAXJ@Z` | `0x0049d5a0` | 73/73 | 72/72 | 49/49 (24m) | reloc | CLEARED — **exact** |
| 59 | `?WriteBytes@TFileStream@@UAEXPBXJ@Z` | `0x0049d610` | 73/73 | 72/72 | 49/49 (24m) | reloc | CLEARED — **exact** |
| 60 | `?ReadStreamObject@TFileStream@@UAEDAAPAVTObject@@@Z` | `0x0049d680` | 24/24 | 23/23 | 20/20 (4m) | reloc | CLEARED — **exact** |
| 61 | `?WriteStreamObject@TFileStream@@UAEXPAVTObject@@D@Z` | `0x0049d6b0` | 19/19 | 18/18 | 15/15 (4m) | reloc | CLEARED — **exact** |
| 62 | `?ReadString@TFileStream@@UAEXAAVCString@@F@Z` | `0x0049d6e0` | 20/20 | 19/19 | 16/16 (4m) | reloc | CLEARED — **exact** |
| 63 | `?WriteString@TFileStream@@UAEXABVCString@@@Z` | `0x0049d710` | 20/20 | 19/19 | 16/16 (4m) | reloc | CLEARED — **exact** |
| 64 | `?CreateObject@TCountingStream@@SGPAVCObject@@XZ` | `0x0049d740` | 133/133 | 133/133 | 88/97 (36m) | reloc | CLEARED — **OPEN (wall)** |
| 65 | `?GetRuntimeClass@TCountingStream@@UBEPAUCRuntimeClass@@XZ` | `0x0049d800` | 6/6 | 6/6 | 2/2 (4m) | reloc | CLEARED — **exact** |
| 66 | `??0TCountingStream@@QAE@XZ` | `0x0049d820` | 95/95 | 95/95 | 54/67 (28m) | reloc | CLEARED — **OPEN (wall)** |
| 67 | `??_GTCountingStream@@UAEPAXI@Z` (alias `??_E`) | `0x0049d8a0` | 30/30 | 29/29 | 22/22 (8m) | reloc | CLEARED — **exact** |
| 68 | `??1TCountingStream@@UAE@XZ` | `0x0049d8d0` | 7/7 | 7/7 | 3/3 (4m) | reloc | CLEARED — **exact** |
| 69 | `?ICountingStream@TCountingStream@@QAEXXZ` | `0x0049d8f0` | 1/1 | 1/1 | 1/1 (0m) | **exact** | CLEARED — **exact** |
| 70 | `?GetPosition@TCountingStream@@UAEJXZ` | `0x0049d910` | 4/4 | 4/4 | 4/4 (0m) | **exact** | CLEARED — **exact** |
| 71 | `?SetPosition@TCountingStream@@UAEXJ@Z` | `0x0049d930` | 19/19 | 18/18 | 19/19 (0m) | **exact** | CLEARED — **exact** |
| 72 | `?GetSize@TCountingStream@@UAEJXZ` | `0x0049d960` | 4/4 | 4/4 | 4/4 (0m) | **exact** | CLEARED — **exact** |
| 73 | `?SetSize@TCountingStream@@UAEXJ@Z` | `0x0049d980` | 20/20 | 19/19 | 20/20 (0m) | **exact** | CLEARED — **exact** |
| 74 | `?WriteBytes@TCountingStream@@UAEXPBXJ@Z` | `0x0049d9b0` | 25/25 | 24/24 | 25/25 (0m) | **exact** | CLEARED — **exact** |
| 75 | `?CreateObject@THandleStream@@SGPAVCObject@@XZ` | `0x0049d9e0` | 146/146 | 146/146 | 80/110 (36m) | reloc | CLEARED — **OPEN (wall)** |
| 76 | `?GetRuntimeClass@THandleStream@@UBEPAUCRuntimeClass@@XZ` | `0x0049dab0` | 6/6 | 6/6 | 2/2 (4m) | reloc | CLEARED — **exact** |
| 77 | `??0THandleStream@@QAE@XZ` | `0x0049dad0` | 108/108 | 108/108 | 51/80 (28m) | reloc | CLEARED — **OPEN (wall)** |
| 78 | `??_GTHandleStream@@UAEPAXI@Z` (alias `??_E`) | `0x0049db60` | 30/30 | 29/29 | 22/22 (8m) | reloc | CLEARED — **exact** |
| 79 | `??1THandleStream@@UAE@XZ` | `0x0049db90` | 7/7 | 7/7 | 3/3 (4m) | reloc | CLEARED — **exact** |
| 80 | `?IHandleStream@THandleStream@@QAEXPAXJ@Z` | `0x0049dbb0` | 44/44 | 43/43 | 40/40 (4m) | reloc | CLEARED — **exact** |
| 81 | `?Free@THandleStream@@UAEXXZ` | `0x0049dbf0` | 38/38 | 38/38 | 38/38 (0m) | **exact** | CLEARED — **exact** |
| 82 | `?GetPosition@THandleStream@@UAEJXZ` | `0x0049dc30` | 4/4 | 4/4 | 4/4 (0m) | **exact** | CLEARED — **exact** |
| 83 | `?GetSize@THandleStream@@UAEJXZ` | `0x0049dc50` | 4/4 | 4/4 | 4/4 (0m) | **exact** | CLEARED — **exact** |
| 84 | `?GrowthSize@THandleStream@@UAEJJ@Z` | `0x0049dc70` | 16/16 | 15/15 | 16/16 (0m) | **exact** | CLEARED — **exact** |
| 85 | `?SetPosition@THandleStream@@UAEXJ@Z` | `0x0049dc90` | 10/10 | 9/9 | 10/10 (0m) | **exact** | CLEARED — **exact** |
| 86 | `?SetSize@THandleStream@@UAEXJ@Z` | `0x0049dcb0` | 37/37 | 36/36 | 33/33 (4m) | reloc | CLEARED — **exact** |
| 87 | `?ReadBytes@THandleStream@@UAEXPAXJ@Z` | `0x0049dcf0` | 74/74 | 73/73 | 62/62 (12m) | reloc | CLEARED — **exact** |
| 88 | `?WriteBytes@THandleStream@@UAEXPBXJ@Z` | `0x0049dd60` | 113/113 | 112/112 | 101/101 (12m) | reloc | CLEARED — **exact** |

Note on `built_stripped < target_stripped` on functions ending in `ret N` (`c2 XX 00`, e.g. `30/29` or `15/14`): `check_function.py`'s trailing-zero stripper strips the `0x00` high byte of the 3-byte `ret imm16` instruction on BOTH sides equally, so `bs == ts` on all 88/88 code members and all 15/15 data members.

### Data members (15/15 exact, 145/145 unmasked bytes equal, 0 length mismatches)

| # | Member | Target VA | tgt/built B | bs/ts | Linked eq/unm (mask) | State |
|---|--------|-----------|-------------|-------|----------------------|-------|
| d1 | `?classTStream@TStream@@2UCRuntimeClass@@B` | `0x006f3fc0` | 24/24 | 19/19 | 12/12 (12m) | exact outside relocs |
| d2 | `?classTFileStream@TFileStream@@2UCRuntimeClass@@B` | `0x006f3fd8` | 24/24 | 19/19 | 12/12 (12m) | exact outside relocs |
| d3 | `?classTCountingStream@TCountingStream@@2UCRuntimeClass@@B` | `0x006f3ff0` | 24/24 | 19/19 | 12/12 (12m) | exact outside relocs |
| d4 | `?classTHandleStream@THandleStream@@2UCRuntimeClass@@B` | `0x006f4008` | 24/24 | 19/19 | 12/12 (12m) | exact outside relocs |
| d5 | `??_7TStream@@6B@` | `0x006f4038` | 196/196 | 195/195 | 0/0 (196m) | exact outside relocs (49 slots) |
| d6 | `??_7TFileStream@@6B@` | `0x006f4128` | 196/196 | 195/195 | 0/0 (196m) | exact outside relocs (49 slots) |
| d7 | `??_7TCountingStream@@6B@` | `0x006f4218` | 196/196 | 195/195 | 0/0 (196m) | exact outside relocs (49 slots) |
| d8 | `??_7THandleStream@@6B@` | `0x006f4308` | 200/200 | 199/199 | 0/0 (200m) | exact outside relocs (50 slots) |
| d9 | `??_C@_0O@PIAF@THandleStream?$AA@` | `0x007478f4` | 14/14 | 13/13 | 14/14 (0m) | **raw exact** |
| d10 | `??_C@_0BA@FJFG@TCountingStream?$AA@` | `0x00747904` | 16/16 | 15/15 | 16/16 (0m) | **raw exact** |
| d11 | `??_C@_0M@DCH@TFileStream?$AA@` | `0x00747918` | 12/12 | 11/11 | 12/12 (0m) | **raw exact** |
| d12 | `??_C@_07DMO@TStream?$AA@` | `0x00747928` | 8/8 | 7/7 | 8/8 (0m) | **raw exact** |
| d13 | `??_C@_0BL@ICIN@D?3?2Epsilon?2McAppStream?4cpp?$AA@` | `0x00747934` | 27/27 | 26/26 | 27/27 (0m) | **raw exact** |
| d14 | `??_C@_0M@FAMK@Nil?5Pointer?$AA@` | `0x00747954` | 12/12 | 11/11 | 12/12 (0m) | **raw exact** |
| d15 | `??_C@_07NFOP@Failure?$AA@` | `0x00747964` | 8/8 | 7/7 | 8/8 (0m) | **raw exact** |

---

## 4. Semantic Audits & Key VC5 Mechanisms

Every method was decoded in full from pinned disassembly prior to coding:

1. **Vtable slot ordering (`TStream`)**: `ReadString(char*, short)` occupies slot 27 (`+0x6c`, `0x49ce80`), BEFORE `ReadString(CString&, short)` at slot 28 (`+0x70`, `0x49ce30`); `WriteString(char*)` occupies slot 42 (`+0xa8`, `0x49d250`), BEFORE `WriteString(const CString&)` at slot 43 (`+0xac`, `0x49d210`). Confirmed by both vtable inspection and callees (`CString::GetBuffer/ReleaseBuffer`, `[ebx-8]` CStringData length).
2. **Mac big-endian `Character`**: `ReadCharacter(short &ch)` zeroes `ch = 0` and reads 1 byte into `((char *)&ch) + 1`; `WriteCharacter(short ch)` writes 1 byte from `((char *)&ch) + 1` (`lea edx, [esp+5]`, 15/15 exact).
3. **`RGBColor`**: 4 bytes (`unsigned char red, green, blue, alpha;`), matching the rest of the corpus (`push 4` in `ReadRGBColor`/`WriteRGBColor`).
4. **`TStream::WriteString(const CString &str)`**: `int len = str.GetLength(); WriteInteger((short)len); const char *p = str; WriteBytes(p, len);` — the explicit `const char *p = str;` local matches the target's reload of `mov ecx, [ebx]` after `WriteInteger` while reusing `edi` for `len` (`38/38` raw exact).
5. **`TStream::ReadString(char *buffer, short maxLen)`**: `int len = ReadInteger();` (32-bit `int` rather than `short`) reproduces the target's `[edi + ebx]` SIB encoding (`0x1f` vs `0x3b`, 36/36 raw exact).
6. **`TStream::AtEnd()`**: `long sz = GetSize(); if (GetPosition() >= sz) return 1; else return 0;` — VC5 emits `cmp eax, edi; pop edi; setge al; pop esi; ret` (26/26 raw exact), whereas `return GetPosition() >= sz;` emits `xor ecx, ecx; cmp eax, edi; setge cl; pop edi; mov al, cl; pop esi; ret` (30 B).
7. **`TStream::WasValidData()` & `WriteValidityCheck()`**: Both genuinely toggle `+0x60` (`state_.reading_`, declared `volatile unsigned char` via `volatile unsigned char &r = state_.reading_;` — the reference-alias scheduling lever!) around `ReadBytes`/`WriteBytes` and unconditionally `return true;` (disabled checksum verification in the shipped binary, verified directly from target disassembly). `WasValidData` checks `if (gLoadVersion < 0x4b)` → 4-byte stack local, `else` → `new char[20]` / `delete [] buf`. `WriteValidityCheck` writes 20 bytes from `SecureHash &h = state_;` (`&h` = `esi + 4`). Both 100% exact (`87/87` and `26/26`).
8. **`TFileStream::ReadBytes` / `WriteBytes`**: Nil-pointer guard (`MessageBoxA(0, "Nil Pointer", "Failure", MB_ICONEXCLAMATION); Break(__FILE__, 0x34e/0x39a);`), followed by `CArchive &ar = *file_->archive_; ar.Read/Write(buffer, (UINT)count);` — the `CArchive &ar` reference alias reproduces the exact post-guard reload `mov eax, [esi+0x64]; mov edx, [esp+0xc]; push edx; mov ecx, [eax+4]; mov eax, [esp+0xc]; push eax; call` (`73/73` exact each).
9. **`TFileStream::ReadString` / `WriteString`**: Exact MFC operators `*file_->archive_ >> str;` (`0x6b3e26`) and `*file_->archive_ << str;` (`0x6b3dac`), `20/20` exact each.
10. **`TFileStream::ReadStreamObject` / `WriteStreamObject` / `GetPosition` / `GetSize` / `SetPosition` / `SetSize`**: Forward to `file_->archive_->GetFile()` (`CFile*` at `CArchive + 0x20`) virtuals `GetPosition` (+0x30), `GetLength` (+0x38), `Seek(pos, CFile::begin)` (+0x30), `SetLength(size)` (+0x34), and `CArchive::ReadObject(0)` / `WriteObject(obj)`. All 6 100% exact.
11. **`TCountingStream`**: Pure byte-counting sink (`position_` at `+0x64`, `size_` at `+0x68`); `SetPosition` clamps `pos` to `size_`; `SetSize` clamps `position_` to `size`; `WriteBytes` adds `count` to `position_` and grows `size_`. All 11 methods 100% exact.
12. **`THandleStream`**: Win32 `HGLOBAL` stream (`handle_` `+0x64`, `position_` `+0x68`, `size_` `+0x6c`, `growthSize_` `+0x70`, untouched `ownsHandle_` `+0x74`). `#pragma function(memcpy)` prevents VC5 intrinsic expansion so both `ReadBytes` and `WriteBytes` call `libcmt` `memcpy` (`0x6825f0`). In `WriteBytes`, hoisting `long extra = GrowthSize(count - avail); SetSize(size_ + extra);` prevents VC5 from CSE-ing the vtable into `ebx` (`113/113` exact). Faithfully preserves target's `SetSize` bug (`::GlobalReAlloc(handle_, size, 0);` discards return value — semantics-first §5).
13. **Vtable slot verification**: All 4 vtables (`49/49/49/50` slots = `196/196/196/200` bytes) match target extents and slot contents (every override maps to the exact target slot).
14. **Call-target verification (`tools/call_targets.py`)**: **87/88 code members exit 0 with 0 findings.** The sole exit-1 finding is `??_GTFileStream@@UAEPAXI@Z` (`0x0049d4b0`), which calls ILT `0x407432` → `0x00499840` (`mov [ecx], ??_7CObject; ret`). Because `0x499840` writes `??_7CObject`, `call_targets.py`'s heuristic classifies the callee as `"constructor"`, while our object's symbol is named `??1TFileStream@@UAE@XZ` (`"destructor"`). Both sides execute the identical 7-byte collapsed implicit destructor (`??1TFileStream` is defined in `McApp.obj` line 880 of the earlier map; not emitted by `McAppStream.obj` because `TFileStream` has no user-declared dtor, matching the earlier map).

---

## 5. Documented Wall — 8 Open Base Constructor / `CreateObject` Members

**Wall recorded (do not re-attempt without a new mechanism): `TStreamState` base-vs-flag store scheduling across `call SecureHash::SecureHash`.**

All 8 open members are the 4 `(CreateObject, ??0)` constructor pairs:
- `CreateObject@TStream` (`0x49cac0`, 106/106 B, 23/74 unmasked, diff 51)
- `??0TStream` (`0x49cb70`, 87/87 B, 28/59 unmasked, diff 31)
- `CreateObject@TFileStream` (`0x49d350`, 130/130 B, 85/94 unmasked, diff 9)
- `??0TFileStream` (`0x49d430`, 92/92 B, 51/64 unmasked, diff 13)
- `CreateObject@TCountingStream` (`0x49d740`, 133/133 B, 88/97 unmasked, diff 9)
- `??0TCountingStream` (`0x49d820`, 95/95 B, 54/67 unmasked, diff 13)
- `CreateObject@THandleStream` (`0x49d9e0`, 146/146 B, 80/110 unmasked, diff 30)
- `??0THandleStream` (`0x49dad0`, 108/108 B, 51/80 unmasked, diff 29)

**Every single one of the 8 has exact built length (`built == target`, `bs == ts`), exact `sizeof`, exact EH unwind states (`maxState=2` for `CreateObject`, `maxState=1` for `??0`, exact unwind actions), and exact callees (`SecureHash::SecureHash` at `this+4`, `operator new`, `operator delete`, `??1TFileStream`/`??1TStream`/`??1TCountingStream`/`??1THandleStream`).**

The sole residual across all 8 is one VC5 SP3 scheduling difference:
- **Target**:
  1. Writes `xor eax, eax; mov ecx, edi; mov [esp+0x14], eax; mov byte ptr [edi+0x5c], al; mov byte ptr [edi+0x5d], al;` (or `bl` in derived ctors) **BEFORE** `call SecureHash::SecureHash`.
  2. Writes `mov byte ptr [edi+0x5d], 1` **BEFORE** `mov dword ptr [esi], ??_7TStream` (and in `CreateObject@THandleStream`, `mov dword ptr [esi+0x70], 1` also precedes `0x64/0x68/0x74/0x6c`).
  3. In `CreateObject@TStream`, uses `push edi; push 0x64; call new; mov edi, eax; xor eax, eax; cmp edi, eax; ... push esi; lea esi, [edi+4]` (vs built's `push esi; push 0x64; call new; mov esi, eax; test esi, esi; ... push edi; lea edi, [esi+4]`, 4 B shorter because of 3-byte `mov [edi+0x5c], al` vs 4-byte `mov byte ptr [edi+0x5c], 0`, offset by 4-byte `mov [edi+0x5d], 1` + `push edi` placement).
- **Built (`TStreamState : public SecureHash, public TStreamFlags`)**:
  - Places `call SecureHash::SecureHash` BEFORE `mov byte ptr [edi+0x5c], 0; mov byte ptr [edi+0x5d], 0;`, and places `mov dword ptr [esi], ??_7T*` BEFORE `mov byte ptr [esi+0x61], 1` (and in `THandleStream`, places `mov dword ptr [esi], ??_7THandleStream` after `0x64..0x74` and `mov dword ptr [esi+0x70], 1` at the end).
- **Measured probes (all rejected / did not move the pair across `call SecureHash`)**:
  - Plain members (`SecureHash h_; unsigned char/char/signed char/bool f60_, f61_;`): kills `f61_(0)` via DSE (83 B) and keeps `f60_(0)` after `call SecureHash`; also loses `edi` inner save in `CreateObject@TStream` (100 B vs 106 B).
  - Init-list order (`f61_(0), f60_(0)`, `f60_(0), f61_(0), h_()`, `f60_(0), f61_(1)` + body `f61_=1`, `f61_=!f60_`, `f61_|=1`, `f61_++`, inline `SetW()`, `IStream()`): C++ enforces member declaration order (`h_` first).
  - `volatile` on `f60_`/`f61_` (both, one, direct or inside `SecureHash` or inside `TStreamFlags`): retains `f61_=0` after `call SecureHash`, never moves it before `call SecureHash`.
  - Union / bitfield / enum / 3-zero / 4-zero `TStreamFlags`, `SecureHash` with empty dtor / large uninlined ctor / `const` members / single-inheritance `struct : SecureHash { F fl_; }`: all emit `call SecureHash` first.
  - Compiler flags & toolchains (`vc5sp3`, `rtm-bin`, `mix-bin`, `combo-bin`; `/O2`, `/Ox`, `/O1`, `/Og /Ob2`, `/O2 /Ob1`, `/O2 /Ob2 /G4/G5/G6/GB`, `/Zp4/Zp8/Zp16`, `/Z7`, `/Oi-`, `/Oy-`, `/GX-`): none hoist `[edi+0x5c]=0` above `call SecureHash`.
  - `EmptyInit` base of `TStreamState` (`T_EI`): moves `xor eax, eax; mov [ecx+0x5c], al; mov [ecx+0x5d], al` before `call SecureHash`, but drops `edi` (uses `ecx`, 83 B) — rejected as both non-exact and unnatural pointer-offset spelling.
  - `THandleStream::THandleStream()` init-list permutations (`growthSize_(1)` first, middle, last, or in body): VC5 always schedules the constant store `mov [esi+0x70], 1` last after `xor ebx, ebx` zero stores, and always writes `??_7THandleStream` after the zero stores.
  - **Likely cause**: Either a different `SecureHash` header definition (e.g. `SecureHash` containing or inheriting a member, or a cross-TU/compiler effect not visible in `SecureHash.obj`'s 4 publics) or a subtle VC5 `c1xx`/`c2` scheduling trigger on `SecureHash` not yet identified. Semantics are 100% identical (`CLEARED`); recorded as a wall and stopped per §2.

---

## 6. Evidence, Builds, Audit & Drift Checks

- **Build tags**: canonical `/mnt/c/Temp/openimp2/build/mcappstream-{a,b}` copied into `.local/m5/modules/mcappstream/build-{a,b}/`. Scratch probe tags `mcas-r1-p1..p7` and throwaway drift tags `mcas-drift-{1,2}` under `/mnt/c/Temp/openimp2/build/` and `/tmp/opencode/mcappstream/`.
- **Source SHA-256 (verified identical before & after both canonical builds)**:
  - `McAppStream.cpp`: `7308608957ab065f3e28720ed9b82e92ec338d9ad739857fc82daf7db3f8e201`
  - `mcappstream_decls.h`: `3fa8f5fe8cb941438dbc543271e7c9b68a3e225fa74f59067f99af303f229eb1`
  - `mcappstream_host.cpp`: `4000f00f194d50fbf1be43d784892d97d54813bf74db87328651095674ba51f8`
  - `mcappstream_host.h`: `d4061b11c628008bfdd19eb35a62548a8aac19dbc2c7c9a2e3d85e34a1e275ae`
- **Canonical build artifacts (MD5)**:
  - `build-a/McAppStream.obj`: `407e8378776eadfeec81e0977f2aa0db` (37,500 B)
  - `build-b/McAppStream.obj`: `7af2fea10d748e30d2506c8a002fedb8` (37,500 B) — **differs from `build-a` in exactly 1 byte (`0x4`: `112` vs `118`, COFF timestamp)**.
  - `build-a/host.exe`: `159f30e84c882e3522e8f515c57a87e1` (334,848 B)
  - `build-b/host.exe`: `dd82d8a6f94e2d1d8693fa84065d20b0` (334,848 B)
  - `build-a/host.map`: `40a398501b4418b033e8a38253528fad` (302,331 B)
  - `build-b/host.map`: `f032e067cbad56759b0a98df220804b7` (302,331 B)
  - `members.json`: `967b0f9ad327c01c001f48a786c3b520` (103 rows: 88 code + 15 data)
- **Canonical evidence artifacts (A == B summary & per-member object/data outcomes verified 100% identical)**:
  - `.local/evidence/modules/mcas-a.json` (`e14d3c657defea1a6d55575fdabb4a4b`)
  - `.local/evidence/modules/mcas-a-public.json` (`ee0381491314c9d8309da40cfa524e39`)
  - `.local/evidence/modules/mcas-b.json` (`dea0390e927b239cad16e3fde42ee12c`)
  - `.local/evidence/modules/mcas-b-public.json` (`eb10e6511578ac9a6b1797ed385923bf`)
  - `.local/evidence/modules/reports-mcas-a/` & `reports-mcas-b/`
  - `.local/evidence/modules/input_audit_mcas_private.json` (`f166bb538205965c141d528e9683d11e`)
  - `.local/evidence/modules/input_audit_mcas_public.json` (`a9ad790c677a5586d5989af940b90189`)
- **Input audit (`input_audit_mcas_public.json`)**: `byte_arrays: 0`, `bytes_found_in_reference: 0`, `hex_string_literals: 0`, `inline_asm_lines: 0`, `number_arrays: 0`, `placeholder_marker_lines: 0`, `sequences_found_in_reference: 0`, `string_literals: 5` (`string_literals_in_reference: 2` — both are the legitimate `"Nil Pointer"` MessageBox literals in `TFileStream::ReadBytes`/`WriteBytes`; `"Failure"` is 7 bytes, below `input_audit.py`'s 8-byte threshold, also legitimate and raw-exact as d15). `empty_bodies` (7 in `McAppStream.cpp`) and `constant_return_bodies` (4 in `McAppStream.cpp`: `GetPosition=0`, `GetSize=0`, `LookupClassID=0`, `ReadStreamObject=0`) are all verified target-exact bodies (`ret` / `xor eax, eax; ret`).
- **Drift check ×2 (throwaway tags)**:
  - `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/mcappstream McAppStream.obj mcas-drift-1` → **`mcappstream McAppStream.obj OK`**
  - `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/mcappstream McAppStream.obj mcas-drift-2` → **`mcappstream McAppStream.obj OK`**
- **Snapshot**: `/tmp/opencode/mcappstream/snapshots/mcas-r1-exact/` (md5-verified).

---

## 7. Continuation Map (Round 2 — optional / only if a new ctor-scheduling mechanism is found)

All 88 code members and all 15 data objects of `McAppStream.obj` are already implemented and audited. Every non-ctor method (80/80) and every data object (15/15) is 100% exact. Only the 8 base-ctor/`CreateObject` functions remain open, all blocked on the single documented wall in §5:

| # | Open Member | VA | Size | Equal/Unmasked | Residual |
|---|-------------|----|------|----------------|----------|
| 1 | `?CreateObject@TFileStream@@SGPAVCObject@@XZ` | `0x0049d350` | 130 | 85/94 (9 diff) | pre-call `[edi+0x5c/5d]=bl` vs post-call + `[edi+0x5d],1` before vptr |
| 2 | `??0TFileStream@@QAE@XZ` | `0x0049d430` | 92 | 51/64 (13 diff) | same wall |
| 3 | `?CreateObject@TCountingStream@@SGPAVCObject@@XZ` | `0x0049d740` | 133 | 88/97 (9 diff) | same wall |
| 4 | `??0TCountingStream@@QAE@XZ` | `0x0049d820` | 95 | 54/67 (13 diff) | same wall |
| 5 | `?CreateObject@TStream@@SGPAVCObject@@XZ` | `0x0049cac0` | 106 | 23/74 (51 diff) | same wall + `edi`/`esi` swap & `xor eax,eax` zero check |
| 6 | `??0TStream@@QAE@XZ` | `0x0049cb70` | 87 | 28/59 (31 diff) | same wall + `xor eax,eax` |
| 7 | `?CreateObject@THandleStream@@SGPAVCObject@@XZ` | `0x0049d9e0` | 146 | 80/110 (30 diff) | same wall + `[esi+0x70]=1` order |
| 8 | `??0THandleStream@@QAE@XZ` | `0x0049dad0` | 108 | 51/80 (29 diff) | same wall + `[esi+0x70]=1` order |

A future Round 2 should ONLY touch this module if investigating a genuinely new hypothesis for how the original `SecureHash` header or VC5 SP3 scheduled `[edi+0x5c]=0; [edi+0x5d]=0` before `call SecureHash::SecureHash` and `[edi+0x5d]=1` before `mov [esi], ??_7TStream` without regressing any of the 80 exact members or violating pure-C++ honesty. Otherwise, this module is functionally complete at **80/88 code exact (91.6% unmasked bytes, 0 length mismatches) + 15/15 data exact**, ready for ledger integration.
