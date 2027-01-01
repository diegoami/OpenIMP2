# McWindow.obj module result (private)

## Status

**COMPLETE — 32 of 32 code members match the pinned image outside relocation sites**, and
all 7 listed file-backed data rows match (5 exact outside relocations, 2 fully
relocation-covered). Object bytes: **1874 of 1874 equal**; data bytes: **360 of 360
equal**; 0 missing; canonical `build-a`/`build-b` agree apart from the COFF timestamp byte.
Evidence: `.local/evidence/modules/mcwindow-site-{a,b}.json` + `-public.json` +
`reports-mcwindow-site-{a,b}/` + `input_audit_mcwindow-site_{private,public}.json`
(input audit clean: no byte arrays, no inline asm, no hex escapes, no reference
sequences/bytes).

## Round: the last member re-measured — `?OnPaint@CMcWindow@@IAEXXZ` is already exact

### First action: the drift check
`hunt_drift.py .local/m5/modules/mcwindow McWindow.obj` → **OK** (the source on disk
compiles to the canonical `build-a/McWindow.obj` byte-for-byte, ignoring the 4-byte COFF
timestamp) — the stored evidence did describe the source, so no repair was needed.
Header sweep: `src/host.cpp` has no inline definitions; `src/decls.h`'s inline hits are
the module's own methods — no stray experiment leftovers.

### The stored evidence was stale; the current module is 32/32
The stored `mcwindow-site-*` summary described an **older** state (24 functions, one
gap, 1665 equal object bytes, 6 differing data bytes). Re-running the evidence tool
against the current `members.json` + `build-a` gives **32 compared / 32 exact_outside_
relocations / 0 missing / 1874 of 1874 object bytes equal / 360 of 360 data bytes
equal** — the module is complete. The evidence was regenerated into the canonical
paths with this round's run.

### The last member's frame / local inventory (target `0x4ad4c0`, 454 B)
| item | target value | where |
|---|---|---|
| SEH prologue | `push -1; push handler; mov eax,fs:0; push eax; mov fs:0,esp` | 0x4ad4c0-0x4ad4cf |
| frame | **`sub esp,0x8c`** (140 bytes) | 0x4ad4d0 |
| register saves | `push ebx; push edi` (+`mov edi,ecx`) | 0x4ad4d3-0x4ad4d8 |
| `this` | **EDI** | 0x4ad4d8 |
| local slot A | a **BYTE flag** at `[esp+0xa4]` (`mov BYTE PTR [esp+0xa4],0x1`) | 0x4ad4d3 |
| local slot B | the **CStr255** at `[esp+0x18]` (`lea ecx,[esp+0x18]; call 0x6b4bdb`) | 0x4ad4df |
| local slot C/D | the two pointers passed to the `ds:0x76c590` helper: `lea eax,[esp+0x38]`, `lea ecx,[esp+0x28]` | 0x4ad4b3/0x4ad4b7 |
| arg slots | `edx` from `[esp+0x64]` (the last argument) | 0x4ad46f |
| boolean materialisation | `sbb eax,eax` twice (the classic 0/-1 → 0/1 form) | 0x4ad4d1, 0x4ad4cf |
| indirect calls | `ds:0x76c590`, `ds:0x76bdf0`, `ds:0x76bde4`, `ds:0x76bdec` (four indirect calls, all masked) | 0x4ad4bd, 0x4ad50e, 0x4ad536, 0x4ad576 |

### Instruction-stream comparison (`hunt_streams.py`)
| build | target | candidate | first real divergence | fixed distance? |
|---|---|---|---|---|
| shipped | **143** instructions | **143** | the four flagged points are **relocated call targets only** (`call DWORD PTR ds:0x76c590` vs `call DWORD PTR ds:0x0`, `call 0x40a204` vs `call 0x4ad58d`, …) — i.e. the masked relocation bytes, **not** real differences | the streams are **shape-identical**; all block deltas are 0 |

A direct byte-level comparison confirms it: **0 differing unmasked bytes** in the
member's 454-byte body (454 bytes long on both sides, 80 bytes masked as relocations)
⇒ the member is byte-exact outside relocations.

### Walls
None outstanding for this module: every code member is exact outside relocations, the
data rows match, the input audit is clean, and the canonical a/b builds agree apart
from the timestamp byte.
