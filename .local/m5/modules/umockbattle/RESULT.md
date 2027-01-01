# UMockBattle.obj module result

Status: **complete**. Both code members are identical to the target in the object and linked
image, including the alignment padding after them; there are no data members, no missing
members and no remaining mismatch.

## Placement verification

- Map publics: `?FightMockBattle@@YA_NPBD@Z` at map `rva_base 0x57c630` and
  `?EndMockBattle@@YAXXZ` at `0x57c650`. The map order is `UMissionSubs.obj`,
  `UMockBattle.obj`, `UMultiCountry.obj`.
- Applying the map-to-image shift `0x88f0` places them at `0x584f20` and `0x584f40`,
  which are the two listed function entries of size 3 and 1:
  - `0x584f20`: `32 c0 c3` (`xor al,al; ret`) — `FightMockBattle` returns `false`.
  - `0x584f40`: `c3` (`ret`) — `EndMockBattle` is empty.
- Padding after `EndMockBattle` is `0xcc` through `0x584f5f`.
- The eight file-scope initializers at `0x584f60..0x5850ad` (plus the initializer/helper
  at `0x5850c0`) precede and belong to `UMultiCountry.obj`, whose first public function
  (`?CreateObject@TProxyGreatPower@@SGPAVCObject@@XZ`) is at `0x5850e0` (map
  `0x57c7f0` + `0x88f0`). They initialize `.data` cells (`0x75c940..0x75c9d0`) not listed
  in the map for `UMockBattle.obj`; this unit has no data symbols and no initializer.
- Source shape matches directly:
  - `bool FightMockBattle(const char *name) { return false; }` — mangles to
    `?FightMockBattle@@YA_NPBD@Z`, emits 3 bytes.
  - `void EndMockBattle() {}` — mangles to `?EndMockBattle@@YAXXZ`, emits 1 byte.
  No source deviation was needed.

## File inventory

- `.local/m5/modules/umockbattle/src/decls.h` — free-function declarations
- `.local/m5/modules/umockbattle/src/UMockBattle.cpp` — candidate definitions
- `.local/m5/modules/umockbattle/src/host.cpp` — host `main` calling both functions
- `.local/m5/modules/umockbattle/compile.sh`, `build.sh` — isolated `D:\um` staging,
  `D:\um\tmp` temp, tags `um-a` / `um-b`, flags `/nologo /W3 /GX /MT /c /O2 /Ob2` and
  the standard link line
- `.local/m5/modules/umockbattle/members.py`, `members.json` — 2 function rows, no data rows
- `.local/m5/modules/umockbattle/build-a/`, `build-b/` — copied build outputs
- `.local/evidence/modules/umockbattle-{a,b}.json`,
  `.local/evidence/modules/umockbattle-{a,b}-public.json`,
  `.local/evidence/modules/reports-umockbattle-{a,b}/` (2 linked reports each)
- `.local/evidence/modules/input_audit_umockbattle_private.json`,
  `.local/evidence/modules/input_audit_umockbattle_public.json`

## Member table (2 rows, no data)

| # | name | entry | size | kind |
|---|------|-------|------|------|
| 1 | `?FightMockBattle@@YA_NPBD@Z` | 0x00584f20 | 3 | code |
| 2 | `?EndMockBattle@@YAXXZ` | 0x00584f40 | 1 | code |

Relocation sites: 0 total. Object bytes compared: 4 (all equal).

## module_evidence summary (build a and build b identical)

- Target: 4,024,320 bytes, SHA-256
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`
- Object (functions): compared 2/2, exact outside relocations 2/2, raw exact 2/2,
  missing 0, bytes compared 4, bytes equal 4, relocation bytes 0.
- Linked (functions): compared 2/2, exact 2/2, exact bytes 4, exact with padding 2/2
  (32 bytes), missing 0; `first_difference` is `null` for both members.
- Gaps: compared 1/1, exact 1/1, exact bytes 16, layout differences 0.
- Data: `null` (no data objects).
- Linked member addresses (both builds): `?FightMockBattle@@YA_NPBD@Z` 0x00401030
  (16-byte padded block with 16 matching bytes), `?EndMockBattle@@YAXXZ` 0x00401050
  (16-byte padded block with 16 matching bytes).
- Module identity digest:
  `f2d81597af01232f76c581c3bcd70e4e584f7c35cdbe46f8101db596be689676`.

## Two-build comparison

- `build-a/UMockBattle.obj`: 668 bytes, SHA-256
  `74576d960a310a5d0e4a04efdda7c3d45533766f8b8a4af3b62e5982167b37d0`
- `build-b/UMockBattle.obj`: 668 bytes, SHA-256
  `11f6394b42287e480d74e613595e9472badaf260a54a02f11b6cb6b2237f7e20`
  (rebuilt at least 3 seconds after build-a; differs only at byte 4, the COFF timestamp)
- `build-a/host.exe`: 48,640 bytes, SHA-256
  `0e4d91e5a73ffb57e84e205eb354ba4633963b9ecaac37238fb43a9359c09caf`
- `build-b/host.exe`: 48,640 bytes, SHA-256
  `10d87c2c1ac08e090ce7090be82a344d78dd61719ebff3f7bf874af962519780`
  (differs from build-a only at the PE timestamp)
- `build-a/host.obj` and `build-b/host.obj`: 642 bytes, identical SHA-256
  `6e24cb38d8e33c417ef8f13509d4dbc6d81fdfa47e0a831a68e10cebb99fbf1c`
- `build-a/host.map` and `build-b/host.map`: 26,903 bytes, identical SHA-256
  `ed0141a410732e382fd2cb11944c4981d6f98674c86c8675d8d947fce9f12d5e`
- Both build commands used `/O2 /Ob2`; builds differ only in timestamps (COFF in `UMockBattle.obj`, PE in `host.exe`).

## Input audit

3 source files, 29 lines, 0 binary inputs, 0 placeholder marker lines, 0 byte arrays,
0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 string literals,
0 sequences/bytes found in the reference, 1 empty body (`EndMockBattle`, which is the
target's own 1-byte `ret` function), 0 constant-return bodies.

## Exact ledger expectation

Expected coverage rows, all in this unit's scope (no missing rows, no remaining mismatch;
first differing offset is `None` for every compared member):

```
function 0x00584f20 3  ?FightMockBattle@@YA_NPBD@Z
function 0x00584f40 1  ?EndMockBattle@@YAXXZ
```

No data rows and no initializer rows belong to this unit. Object comparison is 2/2 exact
outside relocations (and raw exact); linked comparison is 2/2 exact, with both 16-byte
padded blocks exact and one gap of 16 bytes exact. No unresolved mismatch remains.
