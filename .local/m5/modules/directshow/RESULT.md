# DirectShow.obj module result (private, partial)

**Status: partial.** The pinned target image does not contain the map's seven
public `CDSVideoWnd` methods (or any DirectShow COM GUIDs). It retains only the
unit's file-scope object initializers and its `CoInitializer` static
initializer/destructor wrapper at `0x48a870..0x48a980`; both map data symbols
(`theCoInitter`, `s_count`) are in `.bss` beyond the file and have no data
bytes. See `PLACEMENT.md` for the full evidence.

## Files

Module tree (`.local/m5/modules/directshow/`):
- `src/decls.h` — `GPoint`, `GRect`, `GBytes`, `GFlag`, `CoInitializer`
  (protected static `s_count`, mangled `?s_count@CoInitializer@@1HA` as in the
  map);
- `src/DirectShow.cpp` — candidate source: the five file-scope objects and
  global `CoInitializer theCoInitter`;
- `src/host.cpp` — link driver only; references `theCoInitter`;
- `compile.sh`, `build.sh` — isolated VC 5.0 SP3 toolchain scripts using
  `D:\ds`, tags `ds-a` / `ds-b`;
- `members.py`, `members.json` — seven initializer/wrapper rows;
- `build-a/`, `build-b/` — copies of the two clean build directories
  (`DirectShow.obj`, `host.obj`, `host.exe`, `host.map`, `cl.log`,
  `cl3.log`, `link.log`).

Evidence (`.local/evidence/modules/`):
- `directshow-a.json`, `directshow-a-public.json`,
  `directshow-b.json`, `directshow-b-public.json`;
- `reports-directshow-a/` (7 reports), `reports-directshow-b/` (7 reports);
- `input_audit_directshow_private.json`,
  `input_audit_directshow_public.json`.

## Members (target entries)

Code (7 surviving initializer/wrapper functions; target body sizes):

| # | candidate symbol | target entry | size | kind / locator |
|---|------------------|--------------|------|----------------|
| 1 | `_$E3` | `0048a870` | 13 | code; `from` `?theCoInitter@@3VCoInitializer@@A` `-0xbb48` (gPoint1) |
| 2 | `_$E6` | `0048a890` | 13 | code; `from` anchor `-0xbb28` (gPoint2) |
| 3 | `_$E9` | `0048a8b0` | 23 | code; `from` anchor `-0xbb08` (gRect1) |
| 4 | `_$E12` | `0048a8e0` | 23 | code; `from` anchor `-0xbad8` (gRect2) |
| 5 | `_$E15` | `0048a910` | 30 | code; `from` anchor `-0xbaa8` (gFlag) |
| 6 | `_$E20` | `0048a940` | 38 | code; `from` anchor `-0xba78` (`theCoInitter` init) |
| 7 | `_$E18` | `0048a980` | 20 | code; `from` anchor `-0xba38` (static-destructor wrapper) |

Data rows (2 map symbols, both BSS beyond file, no image bytes):
- `?theCoInitter@@3VCoInitializer@@A` target BSS `0x759538`;
- `?s_count@CoInitializer@@1HA` target BSS `0x759568`.

Unresolved map members (not present in target image, cannot be compared):
- `??0CDSVideoWnd@@QAE@PAUHWND__@@@Z`
- `??1CDSVideoWnd@@QAE@XZ`
- `?Open@CDSVideoWnd@@QAE_NPBD@Z`
- `?Play@CDSVideoWnd@@QAE_NXZ`
- `?Stop@CDSVideoWnd@@QAE_NXZ`
- `?Release@CDSVideoWnd@@IAEXXZ`
- `?HandleEvents@CDSVideoWnd@@QAEXXZ`

## module_evidence (pad 16)

Both builds report identical summary numbers:

- Functions: 7.
- Object: compared 7, missing 0, raw_exact 0,
  exact_outside_relocations 7, bytes_compared 76, bytes_equal 76,
  relocation_bytes 84.
- Linked: compared 7, exact 0, exact_bytes 0, exact_with_padding 0,
  missing 0.
- Gaps: compared 0, layout_differences 0.
- Data: `null` (no data rows; the two symbols are BSS).

All seven surviving functions are byte-identical to the target outside their
relocation sites in the compiler object. In the linked host, the relocation
bytes differ from the target because host addresses differ (normal for linked
code with relocations). Raw linked equality is not claimed.

## Build hashes (SHA-256)

Build `a` (`ds-a`):
- `DirectShow.obj`: `4c76e4bd5bfe51573420ebc06818bb8e7bfd7499bd2fb47d092c88c9543261f4`
- `host.obj`: `bb14412bb73ee30cb641ac24f0d96c0509904fa174d87a9aca518befd16fa040`
- `host.exe`: `153d5e473d3e5ae4a759701142ed949d8e5744e0f2eeb39a2a0ac25ef869a616`
- `host.map`: `3c3251e20b333c7761e26f1c6a0066701d0e02d4986859e5a056009759593a59`

Build `b` (`ds-b`):
- `DirectShow.obj`: `a50519684547d612c5b6166ac7da84be7f8a0f33559a01a9b14dea91a84961e8`
- `host.obj`: `8506980fde36690e3c24ec013b4a36f22dfa39b3ad8bbf5685a0b51f08984b23`
- `host.exe`: `807447b714bb0623bd8e65b9a02ca9da20825c6095ed9348c6b002d5fd5d76ca`
- `host.map`: `e527100ab516b30ec5654c3cf14a9cdc3f2971e081f46ea25597f5811ee658eb`

The two builds differ only in object/image timestamps; evidence identities:
module footprint `025795f686b4c8cdf92d1da582bbc60060552408be11e64565a93c89886737e3`,
object SHA-256 differs by timestamp, linked host addresses and summaries are
identical.

## Input audit

3 source files (`decls.h`, `DirectShow.cpp`, `host.cpp`), 59 lines:
- 0 placeholder marker lines, 0 byte/hex arrays, 0 inline asm, 0 strings;
- 1 empty body (`GBytes::GBytes()`), 0 constant-return bodies;
- 0 binary inputs; 0 sequences/strings in reference.

## Ledger expectation

No ledger was edited here (track is private). If integrated as a module,
`ledger_build.py` would add the 7 target code bodies (160 bytes total:
13+13+23+23+30+38+20) as **approximate** code bytes because linked exact is 0
(all have link-dependent relocation bytes); exact coverage is unchanged,
no data rows are added, and the currently uncovered initializer gap
`0x48a870..0x48a994` should shrink by 160 B (with range/overlap counts
increasing accordingly). The seven map `CDSVideoWnd` methods have no target
placement and remain a documented unresolved mismatch/absent unit.
