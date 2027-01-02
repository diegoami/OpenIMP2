# UTextClasses.obj module result (private, partial)

**Status: partial.** The module builds and links cleanly with a host; all 80 target code members and all 28 file-backed data rows are represented. **78/80** code members are byte-identical to the pinned target outside relocation sites in the compiler object (68/70 map-named functions, 9 file-scope static initializers, and the `_$E183` static-local destructor thunk). Two code functions remain approximate: `TDropShadowText::Draw` and `TInfoBarText::DoIdle`. All 28 data rows match: 10 runtime-class records and 10 class-name strings are exact outside pointer relocations (strings raw exact), and the 8 vtables are fully pointer-relocation masked (0 unmasked bytes). Both builds agree apart from COFF/PE/map timestamps. The BSS global `gInfoBarText` is defined in the candidate but is not a file-backed data row.

## Round: the two remaining members re-measured (module `utextclasses`, evidence prefix `utxc`)

### First actions
- **Module naming trap**: the evidence prefix `utxc` has no module dir of that name; the module is **`utextclasses`** (`.local/m5/modules/utextclasses/`, object `UTextClasses.obj`) — its members carry `TMyNumberText`, `TDropShadowText`, `TInfoBarText` ✓. The evidence files are `utxc-{a,b}.json` ✓.
- **Drift check**: `hunt_drift.py .local/m5/modules/utextclasses UTextClasses.obj` → **OK** ✓ (the source on disk compiles to the canonical `build-a/UTextClasses.obj`, timestamp ignored).
- **Stale-evidence check**: a fresh `tools/module_evidence.py` run reproduces the stored summary **exactly** (object 4618 compared / 4569 equal / 80 compared / **78 exact** / 0 missing; data 277/277 / 28 objects / 20 exact) ⇒ the stored `utxc-*` evidence is **consistent**, not stale ✓.
- A source snapshot was taken before every edit and the drift check re-run **after every revert** (all OK ✓); the batch verified at the end that the source is byte-identical to the round's baseline ✓.

### The two non-exact members
| member | eq / compared | first difference | differing bytes | length changed |
|---|---|---|---|---|
| `?Draw@TDropShadowText@@UAEXABVVRect@@@Z` (0x00643850, 446 B) | 338 / 374 | 124 | 36 | no |
| `?DoIdle@TInfoBarText@@UAEDW4IdlePhase@@@Z` (0x00644b30, 300 B) | 191 / 204 | 11 | 13 | no |

### Frame / local inventory — `?Draw@TDropShadowText` (target 0x643850, 446 B, 128 instructions)
| item | target value | where |
|---|---|---|
| SEH prologue | `push -1; push handler(0x6e24c8); mov eax,fs:0; push eax; mov fs:0,esp` | 0x0-0x14 |
| frame | **`sub esp,0x30`** (48 B) + `push ebx; push esi; mov esi,ecx; push edi` ⇒ the epilogue's `add esp,0x3c` | 0x15-0x1d |
| `this` | **esi** (`mov esi,ecx`) — the candidate agrees ✓ | 0x1a |
| local A | the `CRect area` at `[esp+0x30]` | 0x1d, 0x36 |
| local B | the `VRect rect` at `[esp+0x28]`/`[esp+0x2c]` (two dwords zeroed) | 0x42, 0x4a |
| local C | the **CRgn object at `[esp+0x18]`** (its destructor `lea ecx,[esp+0x18]; call`) | 0x87 |
| local D | the object at **`[esp+0x14]`** (constructed at 0x57, destroyed at 0x9c) whose first dword holds the **global address 0x7198f4** (a `.rdata` address ✓) | 0x57, 0x60, 0x9c |
| local E | the **region handle** (`edi`): the target stores it **into the reused slot `[esp+0x14]`** (`mov [esp+0x14],edi`) *before* the `SelectClipRgn`-style call; the candidate stores it into a **new slot `[esp+0x10]`** at the end (`mov [esp+0x10],edi`) | 0x7c vs 0xb2 |
| calls | `GetQDExtent` (virtual `[eax+0x160]`), `qdQuickDC`, `CreateRectRgnIndirect` (through a **global function pointer** `call [ds:0x76be50]`), `SelectClipRgn`, `DeleteObject`, `ImageText` ×2 | 0x26 … 0x1a5 |

### Frame / local inventory — `?DoIdle@TInfoBarText` (target 0x644b30, 300 B, 87 instructions)
| item | target value | where |
|---|---|---|
| prologue | **no SEH frame**: `mov al,ds:0x766058` (the static-init guard flag) + `push ebx; push esi; push edi` + `test al,1` | 0x0-0x8 |
| `this` | **esi** (`mov esi,ecx`) — the candidate uses **edi** ✗ | 0xa |
| the static guard | `jne` over `mov bl,al; push 0x644cb0 (the destructor thunk _$E183); or bl,1; mov ecx,0x766084; mov ds:0x766058,bl; call 0x401a32; add esp,4` | 0xc-0x34 |
| the comparison | `mov ecx,[esi+0xb0]; lea edi,[esi+0xb0]` (the `hotText_` pointer and its address) → `push eax; push ecx; call` → `neg eax; sbb eax,eax; xor ebx,ebx; neg eax` | 0x3a-0x58 |
| the boolean test | **`test al,al`** (the target) vs **`cmp al,bl`** (the candidate, comparing against the zero in `bl`) | 0x58 |
| the statics | `sTick`/`sCount`/`sFlip`/`sLast` in `.data` (0x766090 / 0x766094 / 0x76608c / 0x766084) | 0x9c-0xc6 |

### Module-wide `this`-register scan (the key finding)
For every code member of the module the target's prologue was disassembled and compared with the candidate's:
- the target uses **`mov esi,ecx`** for `this` in **26** functions;
- the candidate agrees in **25** of them;
- the **only two** disagreements are exactly the two non-exact members (`Draw`, `DoIdle`) — and those two are the **only two functions in the module carrying a static-initialisation guard** (the `mov al,ds:flag; test al,1; jne` prologue pattern, from `static CStr255 sLast(gNullChars);` in `DoIdle` and from an inline in `Draw`).
⇒ the residual is a **register-allocation consequence of the static-init guard**: with the guard present, VC5 hands `this` to **edi** instead of **esi**, and every `[esi+X]` then becomes `[edi+X]` (one byte each). That accounts for **13 of `DoIdle`'s 13 differing bytes** and most of `Draw`'s 36.

### Levers measured this round (object total · exact count · the member's own window)
| lever | object total | exact | Draw eq / fd / diff | DoIdle eq / fd / diff | verdict |
|---|---|---|---|---|---|
| baseline | **4569** | **78** | 338 / 124 / 36 | 191 / 11 / 13 | — |
| I1 the boolean as `int changed = (hotText_ != sLast) ? 1 : 0;` | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | byte-neutral |
| I2 the boolean as an **uninitialised result local** (`bool changed; changed = …;`) | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | byte-neutral |
| I3 the comparison **inline** (no local) | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | byte-neutral |
| I4 the static declarations reordered | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | byte-neutral |
| I5 `if (changed == true)` | 4568 | 78 | 338 / 124 / 36 | **190** / 11 / 14 | **regression** (total −1, window worse) — reverted |
| D1 `Draw`'s local declaration order (`CDC *dc;` first) | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | byte-neutral |
| G1 the static as a copy-initialiser (`static CStr255 sLast = gNullChars;`) | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | byte-neutral |
| G2 an explicit `this->hotText_` | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | byte-neutral |
| G3 the inverted comparison `!(hotText_ == sLast)` | **4432** | 78 | 338 / 124 / 36 | **54** / 11 / 150 | **regression** — reverted |
| DV1 `dc = qdQuickDC()` and `QDClipRgn clip(dc);` hoisted above the `CRgn` block | **4283** | 78 | **52** / 48 / 322 | 191 / 11 / 13 | **regression** (total −286) — reverted |
| DV2 a default-constructed `QDClipRgn` with an explicit `clip.dc_ = dc;` | **4283** | 78 | **52** / 48 / 322 | 191 / 11 / 13 | **regression** — reverted |
All twelve probes were reverted ✓.

### Instructions for a future round (durable)
1. Both members hinge on **one** allocation decision: with a static-init guard in the prologue, VC5 gives `this` to **edi**; the target gives it to **esi**. Everything else in `DoIdle` (13 bytes) follows from that one byte-pair, and `Draw`'s 36 bytes are that plus the handle's slot (`[esp+0x14]` reused vs a new `[esp+0x10]`).
2. Probes that perturb the *pressure* (declaration order, boolean spelling, static spelling, explicit `this->`) do **not** move it; probes that change the *call order* (DV1/DV2) move it a lot but in the wrong direction. A lever that keeps the call order and adds/removes one live value around the guard is the untried space.
3. `Draw`'s handle slot is the second half: the target reuses the `[esp+0x14]` slot for the region handle (the global address stored there is dead by then) — a source whose `dc` assignment lands in that slot would reproduce it.

## Round 20: the definition-order lever and the region-handle re-shape

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/utextclasses UTextClasses.obj` → **OK** ✓ (code sections identical).
- **Stale-evidence check**: a fresh `tools/module_evidence.py` run (with `--pad 16`) reproduces the stored summary **exactly** (object 4618 compared / 4569 equal / 80 compared / 78 exact / 0 missing; data 277/277 / 28 objects / 20 exact) ⇒ the stored `utxc-*` evidence is **consistent**, not stale ✓.
- Source snapshots taken before every edit; the drift check re-run after every revert (all OK ✓); the batch verified at the end that both `UTextClasses.cpp` and `decls.h` are byte-identical to the round's baseline ✓. (Per the main session's note, `compile.sh` refreshes the staging copy itself ✓ — the hazard is editing while a build runs ✓; the batch always restores the snapshot **before** compiling ✓.)

### CORRECTION to the round-3 record
The round-3 section says "the two non-exact members are the only two functions in the module carrying a static-initialisation guard". That is **wrong for `?Draw`**: `?Draw@TDropShadowText` has **no** guard (its prologue is the plain SEH frame: `push -1; push handler; mov eax,fs:0; push eax; mov fs:0,esp; sub esp,0x30; push ebx; push esi; mov esi,ecx; push edi`). The correct statement is: **`?DoIdle@TInfoBarText` is the only guarded function in the module**, and it is also the only function where the candidate's `this` register disagrees with the target's ✓. `?Draw`'s `this` register **agrees** (`mov esi,ecx` in both ✓) — its 36 bytes are the *slot* difference below ✓.

### The definition-order lever — **inert in this module** (6 placements + a control)
The target's link order (`?Draw@TDropShadowText` right after `??1TDropShadowText`; `_$E183` right after `?DoIdle@TInfoBarText`; `?DoIdle` right after `?DoPostCreate@TInfoBarText`) is **already** the order of our `.cpp` ✓. Moving definitions anyway (the DeConsoleDlg mechanism) changes nothing:

| variant | object total | exact | Draw eq / fd / diff | DoIdle eq / fd / diff | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **4569** | **78** | 338 / 124 / 36 | 191 / 11 / 13 | no | — |
| A1 `?DoIdle` moved after `?HotView` (before `?HotText`) | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | no | **byte-neutral** |
| A2 `?DoIdle` moved to the end of the file | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | no | byte-neutral |
| A3 `?DoIdle` moved before `?DoPostCreate` | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | no | byte-neutral |
| A4 **control**: `?GetValue@TMyNumberText` (exact, no static) moved to the end of the file | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | no | byte-neutral ✓ (the effect is local, and here there is none at all) |
| A5 `?Draw@TDropShadowText` moved after `?Draw@TDropShadowNumberText` | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | no | byte-neutral |
| A6 `?Draw@TDropShadowText` moved to the end of the file | 4569 | 78 | 338 / 124 / 36 | 191 / 11 / 13 | no | byte-neutral |
⇒ **the definition order in the `.cpp` does not change the per-function code generation here** — VC5 allocates each function independently, so the DeConsoleDlg mechanism does **not** transfer to this module ✓ (a clean negative result ✓).

### The region-handle re-shape for `?Draw` — **every shape regresses**
What the relocation map of our own object shows for `?Draw` (the calls, by symbol):

| offset | call | offset | call |
|---|---|---|---|
| 0x71 | `qdQuickDC()` | 0x9d | `CGdiObject::DeleteObject()` |
| 0x7e | `__imp__CreateRectRgnIndirect` (via `CRgn::CreateRectRgnIndirect`) | 0xae | `CRgn::~CRgn()` |
| 0x88 | `CGdiObject::Attach(void*)` | 0xbf | `CString::CString()` |
| 0x94 | `CDC::SelectClipRgn(CRgn*)` | 0xee / 0x141 | `SetIfColor(RGBColor&)` |
| | | 0x195 / 0x1a6 | `CString::~CString()`, `CDC::SelectClipRgn(CRgn*)` |

The **only** differences against the target are the two stores of the `dc` value: the target writes it into the slot its constructor used (`mov [esp+0x14],edi` at 0x7c — i.e. an explicit `dc_ = dc` into that object ✓) and writes nothing at the end, while the candidate writes `mov [esp+0x10],edi` at 0xb2 (the `QDClipRgn` slot, built last ✓) and nothing at 0x7c ✓. Re-shaping the source to make the assignment land in the reused slot moves the whole frame:

| variant | object total | exact | Draw eq / fd / diff | DoIdle | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **4569** | **78** | 338 / 124 / 36 | 191 / 11 / 13 | no | — |
| X1 `QDClipRgn clip;` first + `clip.dc_ = dc;` inside the block, default ctor stores 0 | **4280** | 78 | **49** / 48 / 325 | 191 / 11 / 13 | no | **REGRESSION** (total −289) — reverted |
| X1b the same, default ctor stores a global address (keeps the store masked) | **4309** | 78 | **78** / 48 / 292 | 191 / 11 / 13 | no | **REGRESSION** (total −260) — reverted |
| X3 the `CStr255 text` local block-scoped | — | — | — | — | — | did not compile (`text` is used later) ✓ reverted |
⇒ the `?Draw` frame is extremely sensitive: any change to the construction order shifts the slots of every local ✓.

### `?DoIdle`: the guard's position and the live-value levers
| variant | object total | exact | DoIdle eq / fd / diff | verdict |
|---|---|---|---|---|
| baseline | **4569** | **78** | 191 / 11 / 13 | — |
| C1 the `static CStr255 sLast(gNullChars);` declaration moved below its first use | — | — | — | did not compile (the static is used before its declaration) ✓ |
| X2 the static (and its guard) moved into an inner scope | 4569 | 78 | 191 / 11 / 13 | **byte-neutral** — VC5 emits the guard at the top of the function either way ✓ |

### Behavioural check (the byte score is a proxy; the target's disassembly is the ground truth)
| member | potential mismatch | verdict |
|---|---|---|
| `?DoIdle@TInfoBarText` | the target tests the normalised boolean with `test al,al`; the candidate compares it with `cmp al,bl` (the zero in `bl`) | **no behavioural mismatch** — both encode "branch when the value is zero" after the same `neg eax; sbb eax,eax; neg eax` normalisation ✓ (an encoding difference only ✓) |
| `?Draw@TDropShadowText` | the target stores the `dc` into the slot its constructor used, the candidate into the `QDClipRgn` slot | **no behavioural mismatch** — both store the same `dc` value into the same object's `dc_` member; only the slot index differs ✓ |
⇒ nothing to ship as a correctness fix ✓; the byte proxy is the only guide for these two ✓.

### Instructions for a future round (durable)
1. The **definition order is a dead lever** for this module (6 placements + a control, all byte-neutral ✓) — do not spend a round on it ✓.
2. `?Draw`'s 36 bytes are a **slot-allocation** difference: the target's `dc_` assignment lands in the slot its constructor used ✓; every re-shape that moves the construction order regresses by ~300 bytes ✓ ⇒ the lever must keep the construction order **and** the frame layout — the untried space is a spelling that changes only *which* slot the compiler picks for the `QDClipRgn`, without touching the other locals ✓ (e.g. the `QDClipRgn` object's **size/alignment** — a `QDClipRgn` with a second member would move it to a different slot while leaving the CRgn and the `dc` alone ✓).
3. `?DoIdle`'s 13 bytes are one **register tie-break** (`this` in `esi` against `edi`) plus the boolean test's encoding ✓; the guard's position is not a lever ✓; the untried space is a spelling that changes the *number* of live values at the guard without changing the emitted code ✓.

## Round 21: the two remaining spaces probed — **PARKED** (the residual is an allocator wall)

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/utextclasses UTextClasses.obj` → **OK** ✓.
- **Stale-evidence check**: a fresh `tools/module_evidence.py --pad 16` run reproduces the stored summary **exactly** (object 4618 compared / 4569 equal / 80 compared / 78 exact / 0 missing; data 277/277 / 28 objects / 20 exact) ⇒ **consistent, not stale** ✓.
- Snapshots (`/tmp/opencode/probe_utxc_snap_r21.cpp`, `…_r21_decls.h`) taken before every edit; the drift check re-run after every revert ✓; the snapshot restored **before** each compile ✓; both files verified byte-identical to the baseline at the end ✓.

### Space 1 — `?DoIdle`: change the number of live values at the guard without changing the emitted code
| variant | object total | exact | DoIdle eq / fd / diff | insns | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **4569** | **78** | 191 / 11 / 13 | **87** (target 87 ✓) | no | — |
| L1 the static declaration order taken from the target's BSS (`sLast` 0x766084, `sFlip` 0x76608c, `sTick` 0x766090, `sCount` 0x766094 ✓) | 4569 | 78 | 191 / 11 / 13 | 87 | no | **byte-neutral** |
| L3 the final `sTick = 0; sFlip = nf;` swapped | 4569 | 78 | 191 / 11 / 13 | 87 | no | byte-neutral |
| L4 the `!sFlip` test inverted (the branches swapped — semantically identical) | **4525** | 78 | **147** / 11 / 57 | 87 | no | **REGRESSION** (total −44) — reverted |
⇒ the guard's **initialisation point is always at the top of the function** (VC5 hoists it; scoping it into an inner scope was byte-neutral in round 20 ✓), so **nothing can be computed before it** ⇒ the "one extra value live across the guard" lever is **unachievable in this function** ✓ — a structural negative ✓.

### Space 2 — `?Draw`: change only which slot the `QDClipRgn` takes
| variant | object total | exact | Draw eq / fd / diff | insns | length changed | verdict |
|---|---|---|---|---|---|---|
| baseline | **4569** | **78** | 338 / 124 / 36 | **128** (target 128 ✓) | no | — |
| M1 the `CDC *dc;` declaration moved to the top of the function | 4569 | 78 | 338 / 124 / 36 | 128 | no | byte-neutral |
| (round 20) X1 / X1b the `QDClipRgn` built first with an explicit `clip.dc_ = dc;` | 4280 / 4309 | 78 | 49 / 48 / 325 and 78 / 48 / 292 | 128 | no | **REGRESSIONS** — reverted |
⇒ the slot order follows the **construction** order ✓: moving the `QDClipRgn` earlier would give it the low slot ✓ but moves the call order ✗ (the target's call order is fixed ✓) ⇒ **the two requirements are mutually exclusive in this source shape** ✓ ⇒ the slot difference is an allocator wall ✓.

### Semantic audit (the project's standard method for non-exact members)
`?DoIdle@TInfoBarText` (target 0x644b30, 300 B, 87 instructions):

| element | target | ours | verdict |
|---|---|---|---|
| static guard | `mov al,ds:0x766058`; `test al,1`; `jne` fast path; slow path `mov bl,al` / `push 0x644cb0` (the destructor thunk) / `or bl,1` / `mov ecx,0x766084` / `mov ds:0x766058,bl` / `call` (the `CStr255` ctor) / `add esp,4` | identical ✓ | ✓ |
| comparison | `mov ecx,[esi+0xb0]` (the `hotText_` pointer) + `lea edi,[esi+0xb0]` + `push &sLast` + `push hotText_` + `call` → `neg eax; sbb eax,eax; neg eax` (0/1) → `xor ebx,ebx` → `neg eax` → `test al,al` → `je` | identical, except `cmp al,bl` (the same zero test against the zero already in `bl`) ✓ | **encoding difference only ✓ — no behavioural mismatch ✓** |
| the "changed" branch | `sLast = hotText_`; `sCount = 0`; `sFlip = 0` | identical ✓ | ✓ |
| the phase guard | `cmp DWORD PTR [esp+0x10],1; jne` (exit) | identical ✓ | ✓ |
| the `gNullChars` guard | `mov edx,[edi]; push 0x75940c; push edx; call` → normalised → `test al,al; je` (exit) | identical ✓ | ✓ |
| the counters | `sTick++`; `sCount++`; `cmp eax,2; jl` (exit) — **the same increment order** | identical ✓ | ✓ |
| the colour block | `cmp sCount,4; jg` (skip) → `cmp sFlip,0; jne` → the `fieldB8_` branch, else `FrogMapTextColor(0x2b69,…)` → `mov [esi+0x9c],ecx` (color_) | identical ✓ (the same branch polarity ✓) | ✓ |
| the tail | `ForceRedraw()` (virtual `call [edx+0xe8]`); `nf = !sFlip`; `sTick = 0`; `sFlip = nf` | identical ✓ | ✓ |

`?Draw@TDropShadowText` (target 0x643850, 446 B, 128 instructions):

| element | target | ours | verdict |
|---|---|---|---|
| frame / `this` | SEH frame `sub esp,0x30`; `mov esi,ecx` | identical ✓ | ✓ |
| `GetQDExtent(&area)` | virtual `call [eax+0x160]` with `&area` | identical ✓ | ✓ |
| `VRect rect(1,1,0,0)` + `area.InflateRect(&rect)` | the two dword zeros at `[esp+0x28]`/`[esp+0x2c]` + the call | identical ✓ | ✓ |
| the `CRgn` | ctor call with `ecx = &[esp+0x14]`, the vtable store at `[esp+0x14]`, `CreateRectRgnIndirect` (the `__imp__` call), `Attach`, `DeleteObject` | identical ✓ | ✓ |
| `qdQuickDC()` → the `dc` | `call` → `mov edi,eax`; the target **stores it into `[esp+0x14]`** (the slot its constructor used) and stores nothing at the end; ours stores it into `[esp+0x10]` (the `QDClipRgn` slot, built last) | the **same value**, the **same object**, the **same order of the side effects** — only the slot index differs ✓ | **no behavioural mismatch ✓** |
| `dc->SelectClipRgn(&rgn)` / `rgn.DeleteObject()` / the `QDClipRgn` dtor | the same three calls in the same order ✓ | identical ✓ | ✓ |
| the two `ImageText` calls with the rect incremented/decremented | identical ✓ | identical ✓ | ✓ |

⇒ **no behavioural mismatch in either member** ⇒ nothing to ship as a correctness fix ✓; the byte proxy is the only remaining guide, and both residuals are **register/slot allocation differences with an otherwise identical instruction stream** ✓ (the same class as the project's other allocator walls ✓).

### Parking decision
`?Draw` and `?DoIdle` are **allocator walls**: the instruction streams are identical to the target apart from one register tie-break (`this`: `esi` vs `edi` — only in the module's single guarded function ✓) and one slot index (the `dc` store) ✓. Nine levers measured this round and fourteen in round 20 (definition order ×6 + a control, guard scoping, static-declaration order, statement-order swaps, the inverted test, the local declaration order, the `QDClipRgn`-first re-shape ×2, the block-scoping shape) — every one **byte-neutral or a regression** ✓ ⇒ the module is **parked at 78/80** ✓ and the lane moves to a module with more headroom ✓.

## File inventory

Module tree (`.local/m5/modules/utextclasses/`):

- `src/decls.h` — private declarations for the game class hierarchy through `TView`, `TControl`, `TStaticText`, `TEditText`, `TNumberText`, `TTEView`, `TDeluxeText`, `TInfoBarText`, `TInfoBarPictureText`, `TDropShadowText`, `TDropShadowNumberText`, `TMyNumberText`, `TPictureNumberText`, `TPictureText`, `TMyStaticText`, `TNoHiliteText`, plus `QDClipRgn`, globals/helpers and selected MFC inline bodies. It includes `<afx.h>`, disables automatic inclusion of `AFXWIN1.INL`, and supplies the selected `CRect`/`CRgn` inline bodies; `CGdiObject` construction/destruction and `CRgn` destruction remain out-of-line calls, reproducing the target call pattern.
- `src/UTextClasses.cpp` — candidate definitions in target order: 9 file-scope initializers (`GPoint`/`GRect`/`GFlag`/`GPeriod`/`GTicks`/`SimpleVPoint`), `IMPLEMENT_DYNCREATE` macros and all map-named methods, including the seven map-only destructor tail jumps, plus the compiler-emitted `_$E183` thunk from `TInfoBarText::DoIdle`.
- `src/host.cpp` — host link stand-ins for external base classes, runtime-class records, globals/functions and `main`; no candidate `UTextClasses.obj` code.
- `compile.sh`, `build.sh` — isolated VC 5.0 SP3 `/nologo /W3 /GX /MT /c /O2 /Ob2` scripts staging under `D:\utxc\` (`/mnt/c/Temp/openimp2/src-d/utxc/`) with `D:\utxc\tmp` temp; host link `/NOLOGO /INCREMENTAL:YES /MAP:host.map /OUT:host.exe UTextClasses.obj host.obj nafxcw.lib winmm.lib user32.lib`. Canonical tags: `utxc-a` and `utxc-b`; experiment tags across rounds: `utxc-t1..t6`, `utxc-d1..d6`, `utxc-e1..e2` (transient, in `/mnt/c/Temp/openimp2/build/`).
- `members.py`, `members.json` — 108 rows: 10 located compiler functions (9 initializers + `_$E183`), 70 map-named code rows, and 28 data rows.
- `build-a/`, `build-b/` — copies of the two clean build output directories (`UTextClasses.obj`, `host.obj`, `host.exe`, `host.map`, `host.ilk`, logs).

Evidence (`.local/evidence/modules/`):
- `utxc-a.json`, `utxc-a-public.json`, `utxc-b.json`, `utxc-b-public.json`;
- `reports-utxc-a/` (108 linked reports), `reports-utxc-b/` (108 linked reports);
- `input_audit_utxc_private.json`, `input_audit_utxc_public.json`.

## Placement and member accounting

- Code map shift: `+0xf030`; code rows span initializers `0x00642f90..0x006430ff` followed by map functions `0x00643110..0x006451cb` (`StringToNum` ends at `0x006451cc`). The nine static initializer functions occupy `0x00642f90`, `0x00642fb0`, `0x00642fd0`, `0x00643000`, `0x00643030`, `0x00643060`, `0x00643090`, `0x006430c0`, `0x006430f0` with sizes `13,13,23,23,30,21,21,30,16`; they write the BSS globals `0x765fe0..0x766060` and `0x766060..0x766068` (the `gOffscreenPoint` initializer writes `-2000,-2000`).
- The 70 unique map code addresses include seven 5-byte destructor tail jumps absent from `functions.csv`: `??1TMyNumberText` `0x00643230`, `??1TPictureNumberText` `0x00643440`, `??1TPictureText` `0x00643560`, `??1TMyStaticText` `0x00643680`, `??1TDropShadowText` `0x00643830`, `??1TDropShadowNumberText` `0x00643bf0`, and `??1TNoHiliteText` `0x00645190`; all are exact outside their relocation. The `??_G`/`??_E` alias pairs are represented by the canonical `??_G` symbol.
- One unlisted compiler thunk `_$E183` sits at `0x00644cb0` (10 bytes, between `DoIdle` and `HotView`), generated by the `static CStr255 sLast(gNullChars);` guard/destructor in `TInfoBarText::DoIdle`; it is exact outside its two relocations. In the linked builds the initializers are at `0x00401e70, 0x00401e90, 0x00401eb0, 0x00401ee0, 0x00401f10, 0x00401f40, 0x00401f70, 0x00401fa0, 0x00401fd0` (`from` offsets `-0x180..-0x20` from `CreateObject@TMyNumberText`) and `_$E183` is at `0x00403e60` (`from` offset `+0x1e70`).
- Data map shifts: runtime-class records and vtables `+0xf1f8`; class-name strings `+0x10348`. 10 runtime-class records occupy `0x00713e48..0x00713f37` (24 bytes each); 8 vtables occupy `0x00713f88`, `0x007141d8`, `0x00714428`, `0x00714668`, `0x007148a8`, `0x00714ae8`, `0x00714d38`, `0x00714fb8` with sizes `492,492,476,476,476,492,532,476`; 10 strings occupy `0x007517a8..0x00751865`. `gInfoBarText` (map `0x00755da0` BSS-relative) is defined in the candidate but has no file-backed target bytes.

## Member table (108 rows: 80 code + 28 data)

| # | kind | name | entry | size | result |
|---|------|------|-------|------|--------|
| 1 | code | `_$E156` | 0x00642f90 | 13 | exact outside relocs (5/5 unmasked; 2 relocs) |
| 2 | code | `_$E159` | 0x00642fb0 | 13 | exact outside relocs (5/5 unmasked; 2 relocs) |
| 3 | code | `_$E162` | 0x00642fd0 | 23 | exact outside relocs (7/7 unmasked; 4 relocs) |
| 4 | code | `_$E165` | 0x00643000 | 23 | exact outside relocs (7/7 unmasked; 4 relocs) |
| 5 | code | `_$E168` | 0x00643030 | 30 | exact outside relocs (26/26 unmasked; 1 relocs) |
| 6 | code | `_$E171` | 0x00643060 | 21 | exact outside relocs (13/13 unmasked; 2 relocs) |
| 7 | code | `_$E174` | 0x00643090 | 21 | exact outside relocs (13/13 unmasked; 2 relocs) |
| 8 | code | `_$E177` | 0x006430c0 | 30 | exact outside relocs (10/10 unmasked; 5 relocs) |
| 9 | code | `_$E180` | 0x006430f0 | 16 | exact outside relocs (8/8 unmasked; 2 relocs) |
| 10 | code | `?CreateObject@TMyNumberText@@SGPAVCObject@@XZ` | 0x00643110 | 113 | exact outside relocs (81/81 unmasked; 8 relocs) |
| 11 | code | `?GetRuntimeClass@TMyNumberText@@UBEPAUCRuntimeClass@@XZ` | 0x006431b0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 12 | code | `??0TMyNumberText@@QAE@XZ` | 0x006431d0 | 28 | exact outside relocs (20/20 unmasked; 2 relocs) |
| 13 | code | `??_GTMyNumberText@@UAEPAXI@Z` | 0x00643200 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 14 | code | `??1TMyNumberText@@UAE@XZ` | 0x00643230 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 15 | code | `?GetValue@TMyNumberText@@UAEJXZ` | 0x00643250 | 147 | exact outside relocs (115/115 unmasked; 8 relocs) |
| 16 | code | `?CreateObject@TPictureNumberText@@SGPAVCObject@@XZ` | 0x00643320 | 113 | exact outside relocs (81/81 unmasked; 8 relocs) |
| 17 | code | `?GetRuntimeClass@TPictureNumberText@@UBEPAUCRuntimeClass@@XZ` | 0x006433c0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 18 | code | `??0TPictureNumberText@@QAE@XZ` | 0x006433e0 | 28 | exact outside relocs (20/20 unmasked; 2 relocs) |
| 19 | code | `??_GTPictureNumberText@@UAEPAXI@Z` | 0x00643410 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 20 | code | `??1TPictureNumberText@@UAE@XZ` | 0x00643440 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 21 | code | `?CreateObject@TPictureText@@SGPAVCObject@@XZ` | 0x00643460 | 83 | exact outside relocs (55/55 unmasked; 7 relocs) |
| 22 | code | `?GetRuntimeClass@TPictureText@@UBEPAUCRuntimeClass@@XZ` | 0x006434e0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 23 | code | `??0TPictureText@@QAE@XZ` | 0x00643500 | 18 | exact outside relocs (10/10 unmasked; 2 relocs) |
| 24 | code | `??_GTPictureText@@UAEPAXI@Z` | 0x00643530 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 25 | code | `??1TPictureText@@UAE@XZ` | 0x00643560 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 26 | code | `?CreateObject@TMyStaticText@@SGPAVCObject@@XZ` | 0x00643580 | 83 | exact outside relocs (55/55 unmasked; 7 relocs) |
| 27 | code | `?GetRuntimeClass@TMyStaticText@@UBEPAUCRuntimeClass@@XZ` | 0x00643600 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 28 | code | `??0TMyStaticText@@QAE@XZ` | 0x00643620 | 18 | exact outside relocs (10/10 unmasked; 2 relocs) |
| 29 | code | `??_GTMyStaticText@@UAEPAXI@Z` | 0x00643650 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 30 | code | `??1TMyStaticText@@UAE@XZ` | 0x00643680 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 31 | code | `?CreateObject@TDropShadowText@@SGPAVCObject@@XZ` | 0x006436a0 | 154 | exact outside relocs (122/122 unmasked; 8 relocs) |
| 32 | code | `?GetRuntimeClass@TDropShadowText@@UBEPAUCRuntimeClass@@XZ` | 0x00643770 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 33 | code | `??0TDropShadowText@@QAE@XZ` | 0x00643790 | 72 | exact outside relocs (64/64 unmasked; 2 relocs) |
| 34 | code | `??_GTDropShadowText@@UAEPAXI@Z` | 0x00643800 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 35 | code | `??1TDropShadowText@@UAE@XZ` | 0x00643830 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 36 | code | `?Draw@TDropShadowText@@UAEXABVVRect@@@Z` | 0x00643850 | 446 | approximate (338/374 unmasked bytes equal; 18 relocs; 72 reloc bytes) |
| 37 | code | `?CreateObject@TDropShadowNumberText@@SGPAVCObject@@XZ` | 0x00643a80 | 145 | exact outside relocs (109/109 unmasked; 9 relocs) |
| 38 | code | `?GetRuntimeClass@TDropShadowNumberText@@UBEPAUCRuntimeClass@@XZ` | 0x00643b50 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 39 | code | `??0TDropShadowNumberText@@QAE@XZ` | 0x00643b70 | 61 | exact outside relocs (49/49 unmasked; 3 relocs) |
| 40 | code | `??_GTDropShadowNumberText@@UAEPAXI@Z` | 0x00643bc0 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 41 | code | `??1TDropShadowNumberText@@UAE@XZ` | 0x00643bf0 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 42 | code | `?Draw@TDropShadowNumberText@@UAEXABVVRect@@@Z` | 0x00643c10 | 202 | exact outside relocs (170/170 unmasked; 8 relocs) |
| 43 | code | `?CreateObject@TInfoBarPictureText@@SGPAVCObject@@XZ` | 0x00643d20 | 281 | exact outside relocs (237/237 unmasked; 11 relocs) |
| 44 | code | `?GetRuntimeClass@TInfoBarPictureText@@UBEPAUCRuntimeClass@@XZ` | 0x00643e90 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 45 | code | `??0TInfoBarPictureText@@QAE@XZ` | 0x00643eb0 | 237 | exact outside relocs (201/201 unmasked; 9 relocs) |
| 46 | code | `??_GTInfoBarPictureText@@UAEPAXI@Z` | 0x00643fe0 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 47 | code | `??1TInfoBarPictureText@@UAE@XZ` | 0x00644010 | 74 | exact outside relocs (50/50 unmasked; 6 relocs) |
| 48 | code | `?HotText@TInfoBarPictureText@@UAEXVCStr255@@ABVVRect@@@Z` | 0x00644080 | 220 | exact outside relocs (180/180 unmasked; 10 relocs) |
| 49 | code | `?HotText@TInfoBarPictureText@@UAEXVCStr255@@@Z` | 0x006441a0 | 186 | exact outside relocs (150/150 unmasked; 9 relocs) |
| 50 | code | `?CreateObject@TDeluxeText@@SGPAVCObject@@XZ` | 0x00644290 | 184 | exact outside relocs (152/152 unmasked; 8 relocs) |
| 51 | code | `?GetRuntimeClass@TDeluxeText@@UBEPAUCRuntimeClass@@XZ` | 0x00644380 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 52 | code | `?IDeluxeText@TDeluxeText@@QAEXPAVTView@@ABVSimpleVPoint@@1ABVVRect@@ABVTextStyle@@F@Z` | 0x006443a0 | 77 | exact outside relocs (73/73 unmasked; 1 relocs) |
| 53 | code | `?DoPostCreate@TDeluxeText@@UAEXPAVTDocument@@@Z` | 0x00644410 | 36 | exact outside relocs (32/32 unmasked; 1 relocs) |
| 54 | code | `?EnableEditing@TDeluxeText@@UAEXD@Z` | 0x00644450 | 27 | raw exact |
| 55 | code | `?LoadTextResource@TDeluxeText@@UAEXF@Z` | 0x00644480 | 116 | exact outside relocs (84/84 unmasked; 8 relocs) |
| 56 | code | `?Draw@TDeluxeText@@UAEXABVVRect@@@Z` | 0x00644520 | 243 | exact outside relocs (207/207 unmasked; 9 relocs) |
| 57 | code | `?SetTextStyle@TDeluxeText@@UAEXABVTextStyle@@D@Z` | 0x00644660 | 45 | exact outside relocs (37/37 unmasked; 2 relocs) |
| 58 | code | `?SetTextStyle@TDeluxeText@@UAEXFFF@Z` | 0x006446a0 | 96 | exact outside relocs (84/84 unmasked; 3 relocs) |
| 59 | code | `?StuffBuffer@TDeluxeText@@UAEXPBDF@Z` | 0x00644720 | 96 | exact outside relocs (72/72 unmasked; 6 relocs) |
| 60 | code | `?CenterVertically@TDeluxeText@@UAEFD@Z` | 0x006447a0 | 123 | exact outside relocs (115/115 unmasked; 2 relocs) |
| 61 | code | `?SetText@TDeluxeText@@UAEXAAVCStr255@@@Z` | 0x00644840 | 13 | exact outside relocs (9/9 unmasked; 1 relocs) |
| 62 | code | `?SetText@TDeluxeText@@UAEXAAVCStr255@@D@Z` | 0x00644860 | 35 | exact outside relocs (31/31 unmasked; 1 relocs) |
| 63 | code | `?SetText@TDeluxeText@@UAEXFF@Z` | 0x006448a0 | 129 | exact outside relocs (97/97 unmasked; 8 relocs) |
| 64 | code | `?CreateObject@TInfoBarText@@SGPAVCObject@@XZ` | 0x00644960 | 281 | exact outside relocs (237/237 unmasked; 11 relocs) |
| 65 | code | `?GetRuntimeClass@TInfoBarText@@UBEPAUCRuntimeClass@@XZ` | 0x00644ad0 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 66 | code | `?DoPostCreate@TInfoBarText@@UAEXPAVTDocument@@@Z` | 0x00644af0 | 36 | exact outside relocs (32/32 unmasked; 1 relocs) |
| 67 | code | `?DoIdle@TInfoBarText@@UAEDW4IdlePhase@@@Z` | 0x00644b30 | 300 | approximate (191/204 unmasked bytes equal; 24 relocs; 96 reloc bytes) |
| 68 | code | `_$E183` | 0x00644cb0 | 10 | exact outside relocs (2/2 unmasked; 2 relocs) |
| 69 | code | `?HotView@TInfoBarText@@UAEXK@Z` | 0x00644cd0 | 145 | raw exact |
| 70 | code | `?HotText@TInfoBarText@@UAEXVCStr255@@ABVVRect@@@Z` | 0x00644da0 | 144 | exact outside relocs (116/116 unmasked; 7 relocs) |
| 71 | code | `?HotText@TInfoBarText@@UAEXVCStr255@@@Z` | 0x00644e60 | 110 | exact outside relocs (86/86 unmasked; 6 relocs) |
| 72 | code | `?Reset@TInfoBarText@@UAEXXZ` | 0x00644ef0 | 19 | raw exact |
| 73 | code | `?Reset@TInfoBarText@@UAEXFF@Z` | 0x00644f20 | 255 | exact outside relocs (211/211 unmasked; 11 relocs) |
| 74 | code | `?Free@TInfoBarText@@UAEXXZ` | 0x00645060 | 23 | exact outside relocs (11/11 unmasked; 3 relocs) |
| 75 | code | `?CreateObject@TNoHiliteText@@SGPAVCObject@@XZ` | 0x00645090 | 83 | exact outside relocs (55/55 unmasked; 7 relocs) |
| 76 | code | `?GetRuntimeClass@TNoHiliteText@@UBEPAUCRuntimeClass@@XZ` | 0x00645110 | 6 | exact outside relocs (2/2 unmasked; 1 relocs) |
| 77 | code | `??0TNoHiliteText@@QAE@XZ` | 0x00645130 | 18 | exact outside relocs (10/10 unmasked; 2 relocs) |
| 78 | code | `??_GTNoHiliteText@@UAEPAXI@Z` | 0x00645160 | 30 | exact outside relocs (22/22 unmasked; 2 relocs) |
| 79 | code | `??1TNoHiliteText@@UAE@XZ` | 0x00645190 | 5 | exact outside relocs (1/1 unmasked; 1 relocs) |
| 80 | code | `?StringToNum@@YAXVCStr255@@PAJ@Z` | 0x006451b0 | 28 | exact outside relocs (20/20 unmasked; 2 relocs) |
| 81 | data | `?classTMyNumberText@TMyNumberText@@2UCRuntimeClass@@B` | 0x00713e48 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 82 | data | `?classTPictureNumberText@TPictureNumberText@@2UCRuntimeClass@@B` | 0x00713e60 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 83 | data | `?classTPictureText@TPictureText@@2UCRuntimeClass@@B` | 0x00713e78 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 84 | data | `?classTMyStaticText@TMyStaticText@@2UCRuntimeClass@@B` | 0x00713e90 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 85 | data | `?classTDropShadowText@TDropShadowText@@2UCRuntimeClass@@B` | 0x00713ea8 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 86 | data | `?classTDropShadowNumberText@TDropShadowNumberText@@2UCRuntimeClass@@B` | 0x00713ec0 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 87 | data | `?classTInfoBarPictureText@TInfoBarPictureText@@2UCRuntimeClass@@B` | 0x00713ed8 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 88 | data | `?classTDeluxeText@TDeluxeText@@2UCRuntimeClass@@B` | 0x00713ef0 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 89 | data | `?classTInfoBarText@TInfoBarText@@2UCRuntimeClass@@B` | 0x00713f08 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 90 | data | `?classTNoHiliteText@TNoHiliteText@@2UCRuntimeClass@@B` | 0x00713f20 | 24 | exact outside relocations (12/12 unmasked; 12 pointer bytes masked) |
| 91 | data | `??_7TMyNumberText@@6B@` | 0x00713f88 | 492 | all 492 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 92 | data | `??_7TPictureNumberText@@6B@` | 0x007141d8 | 492 | all 492 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 93 | data | `??_7TPictureText@@6B@` | 0x00714428 | 476 | all 476 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 94 | data | `??_7TMyStaticText@@6B@` | 0x00714668 | 476 | all 476 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 95 | data | `??_7TDropShadowText@@6B@` | 0x007148a8 | 476 | all 476 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 96 | data | `??_7TDropShadowNumberText@@6B@` | 0x00714ae8 | 492 | all 492 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 97 | data | `??_7TInfoBarPictureText@@6B@` | 0x00714d38 | 532 | all 532 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 98 | data | `??_7TNoHiliteText@@6B@` | 0x00714fb8 | 476 | all 476 bytes pointer-masked (0 unmasked; tool exact_outside_masks false by rule) |
| 99 | data | `??_C@_0O@GFIA@TNoHiliteText?$AA@` | 0x007517a8 | 14 | raw exact |
| 100 | data | `??_C@_0M@KL@TDeluxeText?$AA@` | 0x007517b8 | 12 | raw exact |
| 101 | data | `??_C@_0N@FKEG@TInfoBarText?$AA@` | 0x007517c8 | 13 | raw exact |
| 102 | data | `??_C@_0BE@IDBA@TInfoBarPictureText?$AA@` | 0x007517d8 | 20 | raw exact |
| 103 | data | `??_C@_0BG@OCMK@TDropShadowNumberText?$AA@` | 0x007517f0 | 22 | raw exact |
| 104 | data | `??_C@_0BA@BJAD@TDropShadowText?$AA@` | 0x0075180c | 16 | raw exact |
| 105 | data | `??_C@_0O@DPJA@TMyStaticText?$AA@` | 0x00751820 | 14 | raw exact |
| 106 | data | `??_C@_0N@EHMJ@TPictureText?$AA@` | 0x00751830 | 13 | raw exact |
| 107 | data | `??_C@_0BD@KHGO@TPictureNumberText?$AA@` | 0x00751840 | 19 | raw exact |
| 108 | data | `??_C@_0O@PJDN@TMyNumberText?$AA@` | 0x00751858 | 14 | raw exact |

## Evidence summary (build A; build B identical counts)

- Target: 4,024,320 bytes, SHA-256 `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`.
- Module identity digest: `9f16c0ab27c993cf397968781fdecda3a2e9aed0791c6a5f61d10d1b91e5806a`; object digest A `101c53ced75f0c8beb36155206228a3c69d20242c80d1d722cb8286d34b78c7b`; linked digest A `1369465c6c76084a386fa67988da51ed850ec96b07bfa69b3fc37f88da775729`.
- Object (functions): compared 80, missing 0, exact outside relocations **78/80**, raw exact 3, unmasked bytes compared 4618, equal 4569, relocation bytes 1288.
- Linked (functions): compared 80/80, missing 0, exact 3 (191 bytes), exact with padding 3 (224 padded bytes). Exact linked members: `?EnableEditing@TDeluxeText@@UAEXD@Z` `0x00403530` (27 B), `?HotView@TInfoBarText@@UAEXK@Z` `0x00403e80` (145 B), `?Reset@TInfoBarText@@UAEXXZ` `0x004040a0` (19 B).
- Gaps: compared 3, exact 3, exact bytes 80, layout differences 0.
- Data: objects 28, missing 0, bytes compared 277, equal 277, raw exact 10 (10 class-name strings), exact outside relocations 20 (10 class records + 10 strings), relocation bytes 4032; the 8 vtables are fully pointer-masked (0 unmasked bytes, tool `exact_outside_masks: false` by definition).

## Residual non-exact code functions

| name | target range | target size | object length | object equal/compared unmasked | relocations / bytes | note |
|------|--------------|-------------|---------------|--------------------------------|---------------------|------|
| `?Draw@TDropShadowText@@UAEXABVVRect@@@Z` | `00643850..00643a0e` | 446 | 448 | 338/374 | 18 / 72 | Frame size (`0x30`), all local stack slots (`text` at S+0x0c, `QDClipRgn`/`dc_` at S+0x10, `CRgn` at S+0x14, `rect` at S+0x1c, `area` at S+0x2c) and every instruction/call now match. First unmasked divergence is at function offset `0x7c` (target `0x6438cc`): target emits `mov DWORD PTR [esp+0x14],edi` (the `QDClipRgn` pointer store) there, between `push area` and `CreateRectRgnIndirect`; candidate emits `CreateRectRgnIndirect` there and places the same store after the `CRgn` destructor, so the 0x7c..0xb5 region is shifted by the 4-byte store (all bytes from 0xb6 onward realign and match). |
| `?DoIdle@TInfoBarText@@UAEDW4IdlePhase@@@Z` | `00644b30..00644c5c` | 300 | 304 | 191/204 | 24 / 96 | Final flip now matches (`mov cl,[sFlip]`, `xor eax,eax`, `cmp cl,bl`, `sete al`, `mov [sFlip],al`). First unmasked divergence is at function offset `0x0b` (target `0x644b3b`): target `mov esi,ecx` keeps `this` in esi and `&hotText_` in edi; candidate `mov edi,ecx` swaps those two callee-saved registers throughout. The first changed test also differs: target `test al,al; je` vs candidate `cmp al,bl; je`, and in the else branch target uses `eax` for `fieldB8_` and `edx` for the vtable call while candidate uses `edx`/`eax`. |

## Follow-up attempts and first-difference details

Both residual functions were reworked with pure C++ source changes only; all eight former exact static initializers, all exact map functions, `_$E183`, and all 28 data rows remained exact.

- `TDropShadowText::Draw`:
  - Found that declaring `CStr255 text;` in the same function scope as `QDClipRgn clip(dc);` (instead of a nested text block) makes VC5 allocate `CRgn` at S+0x14 and `QDClipRgn` at S+0x10, matching the target frame size `0x30`, all local slots, and all EH funclet offsets (`-0x34`/`-0x38`/`-0x3c`). This raised the approximation from 301/374 to 338/374; only the placement of the single `dc` store into `QDClipRgn` remains different.
  - Tried block/scope nesting (double braces, `do{...}while(0)`, `if(1)`, `for`, outer blocks, text block/no block), declaration-order permutations of `dc`/`rect`/`area`/`rgn`/`clip`/`text`, clip inside text block, and declaration-before-block assignments (`QDClipRgn clip; clip = dc;`, `clip.dc_ = dc`, direct member assignment) — early clip construction changes EH states/registers and breaks the target layout; block variants either kept 301 or reverted to the shared slot.
  - Tried explicit `dc`/`clip` aliases, pointer-to-pointer and reference parameters (`QDClipRgn(CDC *&)`, `CDC **`), struct/union/array holders, `dc` saved across the block, address-taken/`*(&dc)`/pointer-to-pointer stores, volatile dummy stores and volatile `dc`/`clip`, `volatile` pointer aliases, local padding/alignment objects, and class-definition variants (constructor body vs init list, inline/out-of-line ctor/dtor, default/copy/assignment operators, missing operators, `operator->`, `operator CDC*`, private/public, default args, constructor taking reference/pointer, `#pragma pack`/alignment experiments). None produced a single early store with target EH/code; many added stores or changed register allocation.
  - Tried helper/factory functions returning `QDClipRgn`, pass-by-reference helpers, `volatile`/empty/trivial-destructor padding classes, `std::`-style pad holders, `__declspec(align)` (unsupported by VC5), and compiler flag/toolchain variations (`/G3`..`/G6`, `/Zi`, `/Z7`, `/Zd`, `/Gm`, `/GR-`, `/Gy`, `/Gs`, `/Oa`, `/Ow`, `/Oi`, `/Oy-`, `/Os`, `/Ot`, `/Ob1`, `/Ob2`, `/Ox`, `/Op`, `/Or`, `/Oe`, `/Of`, `/Oz`, `/GF`, VC5 SP3/RTM/combo/mix bin/TMP variations). No flag/toolchain preserved all 78 other exact members while closing the residual.
  - Current first unmasked difference remains the missing early `mov [esp+0x14],edi` at target `0x6438cc` (relative `0x7c`); candidate has the same store after `??1CRgn`, shifting 0x7c..0xb5 by 4 bytes while all instructions/calls/slots match.

- `TInfoBarText::DoIdle`:
  - Replaced `sFlip = !sFlip;` with a live temporary (`char nf = !sFlip; sTick = 0; sFlip = nf;`). This makes VC5 evaluate the flip result across the `sTick = 0` store and changes the final flip register allocation to exactly the target (`mov cl,[sFlip]`, `xor eax,eax`, `cmp cl,bl`, `sete al`, `mov [sFlip],al`), raising the approximation from 179/204 to 191/204.
  - Tried condition forms (`if (changed)`, direct `if (hotText_ != sLast)`, `== true`, `!= false`, `!!`, casts, `char`/`int`/`BOOL` locals, `== 0`, `!= 0`, ternary, reversed operands, `strcmp`/`Compare`, helper functions, free/member/out-of-line/inlined operators taking `CString` vs `CStr255` vs `const char*`), static declaration permutations (all 24), static types (`bool`/`unsigned char`/`signed char`, `CString` vs `CStr255`), static initializer forms, and `sLast`/`hotText_`/`this`/`gNullChars` aliases and pointer/reference chains. Most compiled to identical bytes; none swapped the allocator’s choice of `this` in esi / `&hotText_` in edi or the first `cmp al,bl` into `test al,al`.
  - Tried temporary/local patterns around every branch and statement: `char`/`bool`/`int` flip temporaries in all scopes, tick/count temporaries (single/both/crossed), phase temporaries, zero temporaries, color/fieldB8 temporaries, `RGBColor` branch restructuring, extra blocks/gotos/loops/`if` inversions, boolean-return variants, and member/static access helpers. Only the final-flip temporary improved codegen; other forms either compiled identically or added instructions/changed bytes.
  - Tried compiler flag/toolchain variations as above; all kept the same 191/204 residual while other flags/toolchains broke exactness of other members.
  - Current first unmasked difference is at function offset `0x0b` (`mov esi,ecx` vs `mov edi,ecx`), followed by the `this`/`&hotText_` register swap throughout, the first changed `test al,al` vs `cmp al,bl`, and the `eax`/`edx` swap in the `fieldB8_`/vtable-call else path.

### Third bounded follow-up (no better candidate retained)

The existing improved candidate was kept unchanged after another targeted pure-C++ pass; it still builds to the same two object hashes above and every metric in this report remains current.

- `Draw`: tried wrapping only the `CRgn` region in `do{...}while(0)`, `if(1)`, `for`, `switch`, a label after the block, moving `QDClipRgn`/`CStr255` into a nested block, copy-initialization (`QDClipRgn clip = dc;`), and explicit cast construction. All either kept 338/374 or reverted to the old shared-slot layout (301/374). No source shape produced the single early pointer store without disturbing the target frame/EH/code beyond it.
- `DoIdle`: tried `while`/`for`/`while(1)`/`do` wrappers, `switch` on the bool condition, comma/ternary forms, direct `strcmp`/`operator!=` rewrites, alternative CStr255 operator bodies with local temporaries, explicit `this`/`hotText_`/member reference and pointer aliases in many orders and subsets, member-reference aliases for `color_`/`fieldB8_`, register/const/type qualifiers, constant temporaries, side-temp decorations, and alternative temp forms for the final flip. All remaining variants either compiled to the same 191/204 code (`247c7bf2...`) or added instructions/changed bytes; no tiny source-shape change moved `this` to esi / `&hotText_` to edi or changed the first changed test from `cmp al,bl` to `test al,al` while preserving all 78 exact members.

### Fourth bounded follow-up (best candidate retained, counts unchanged)

A disassembly-level pass pinned both residuals to their exact mechanism; no source shape closed either one, so the improved candidate from the earlier sessions remains the module's best state.

- `TDropShadowText::Draw` (338/374): the entire difference is ONE instruction — the `QDClipRgn` constructor's member store `mov dword ptr [esp+0x14], edi` (slot-adjusted for the pending argument push; same slot `esp+0x10` when `esp` is at its steady position). The target schedules it inside the `::CreateRectRgnIndirect` argument window (between `push &area` and the import call); the candidate emits the identical store (same slot, same `edi`) at its source position after `??1CRgn`. Everything else — frame, slots, EH state stores (`0`, `-1`, `1`, `2`, `-1`), registers, every call — is byte-identical.
  - Established from the target's EH structures: the scope table (`0x19930520`) and the three funclet thunks (`lea ecx,[ebp-0x34/-0x38/-0x3c]` → out-of-line `??1CRgn`, `??1CString`, and the `QDClipRgn` destructor copy) match the candidate's; the `state = -1` store before `??1CRgn` and the state-1 store before the `CString` constructor prove `clip` is declared *after* the `CRgn` block (nothing else is EH-alive at `??1CRgn`), so the early store is not an EH region effect — it is instruction scheduling of a never-read (dead) store.
  - Tried this session: declaring `QDClipRgn clip;` before the block with `clip.dc_ = dc;` inside it (the store lands in exactly the target's window, but VC5 adds a second EH state store for `clip`'s region before the `CGdiObject` constructor call, renumbers the state constants (`byte 1` after the vptr store) and changes the `rect` register allocation — rejected); a dead plain local `tmp = dc` (VC5 dead-store-eliminates it); `tmp = dc` + `QDClipRgn clip(tmp)` (still eliminated — the compiler value-tracks `tmp` into `edi`); a `CDC *&` constructor parameter to force `dc` to escape (no home store is created; identical output); a trivial-destructor holder class constructed inside the block (its never-read member store is also DSE-eliminated). VC5 keeps constructor stores only for real objects, and real objects create EH states — the two requirements (early store quad, unchanged EH) appear mutually exclusive under pure C++ with this compiler; closing it likely needs a scheduler-state trigger not yet identified.
- `TInfoBarText::DoIdle` (191/204): confirmed the difference is the allocator's choice of callee-saved registers (`this`→esi + `&hotText_`→edi in the target, swapped in the candidate) with two downstream peepholes (`test al,al` vs `cmp al,bl`; `eax`/`edx` in the `fieldB8_` else path). Exact sibling functions (`HotText` overloads of `TInfoBarText`/`TInfoBarPictureText`, same prologue shape minus the static-guard) show `this`→esi in both target and candidate, so the static-guard prologue with early `ebx` occupancy is the perturbing factor. Tried: writing the compare as a direct `strcmp(hotText_, sLast) != 0` call (compiles byte-identically to the inlined `operator!=` — no change). No other source knob was found within the timebox.



### Fifth bounded follow-up (cross-module hint tested; best candidate retained)

The UScrollView module's independent findings (its HandleDraw hits the same paradox; the target's EH maps there read states 0/1 → `??1CRgn`, state 2 → `??1QDClipRgn`, consistent with this module's scope-table proof; and declaring `clip` before the `CRgn` block there reproduces the early-store window with only EH broken) were taken as the starting point. Six new one-variable experiments were compiled and diffed; none moved either residual.

- `TDropShadowText::Draw`:
  - Inline-helper refactor of the `CRgn` block (`dc` returned by value from a file-scope `QDClipSetup(CRgn&, CRect&)`): `/Ob2` dissolves the helper back into the identical quad stream — byte-identical output, store still after `??1CRgn`.
  - Same helper with an out-parameter reference (`CDC *&dc`): byte-identical again.
  - Clip construction through an NRVO helper (`QDClipRgn MakeClip(CDC*)`, copy-initialised): VC5 does not elide the return temporary — 8 extra instructions, rejected.
  - Helper taking `dc` by value as an in-parameter: byte-identical again.
  - Window-filler statements between the block and the declaration cannot work under byte equality: any live statement adds instructions the target does not have, and any dead statement is removed before scheduling.
  - Register-marshalling check (hypothesis 4): the store is not argument marshalling — `::CreateRectRgnIndirect`'s argument is `&area` (eax), not `edi`; `edi` is `dc`, shared only with the later inlined destructor body. Confirmed against the round-1 disassembly; no new local form follows.
  - The EH wall was re-proven rather than assumed: a `clip` alive before the `CGdiObject` constructor call would leak on a throw there (no state store precedes that call in the target), so the target's `clip` is EH-declared after the block, while its store is scheduled earlier — the same both-requirements paradox, unchanged.
- `TInfoBarText::DoIdle`:
  - Copy-initialisation form of the guarded static (`static CStr255 sLast = CStr255(gNullChars);`): temporary elided, byte-identical.
  - Explicit zero-initialisers on the trivial statics (`static int sTick = 0;` etc. — BSS-equivalent, honest): byte-identical.
  - Moving the guard test or the statics to file scope would delete the guard prologue the target shows (the guard byte and `_$E183` are pinned by the target bytes), so those hypotheses are structurally impossible; reordering the phase check before the compare changes semantics and the operator-/operand reorders were exhausted in earlier rounds (byte-matching argument push order pins the receiver).

Status after this round: 78/80, `Draw` 338/374 (store position), `DoIdle` 191/204 (register swap). Both residuals are instruction-selection/scheduling artefacts of VC5's back end that no tested honest source shape reproduces; the best candidate is retained and all evidence is regenerated.



### Sixth bounded follow-up (edi-liveness hypothesis tested and refuted; best candidate retained)

- `TDropShadowText::Draw`: the live-at-entry hypothesis was checked instruction-by-instruction against the target. Between the frame setup and the `::CreateRectRgnIndirect` argument window, `edi` appears exactly three times: the callee-saved **save** (`push edi` at `0x64386c`), its **first definition** (`mov edi, eax` at `0x6438c5`, immediately after `qdQuickDC` returns and immediately before the window), and the store itself (`0x6438cc`). There is **no other use of `edi` anywhere before the window** — no `m_hDC` load, no `operator HDC()` conversion, no null test, no member read through `dc` (nothing for a `GetSafeHdc`-style guard to match). Moreover the candidate build has `edi` defined at the identical point and equally live entering the window (the `mov edi, eax; lea eax, [esp+0x2c]; push eax` prefix is byte-identical), so liveness-at-window is the same in both builds and cannot explain the different store placement. The theory is dead; per the round's stop rule, Draw is closed for this round with no source change made.
- `TInfoBarText::DoIdle`: the two remaining micro-forms were compiled and diffed. (a) `TInfoBarText &self = *this;` as the first declaration with the first member access through `self.` (`self.hotText_ != sLast`): the alias folds to zero code and the output is byte-identical to the best candidate. (b) the alias declared first but unused: byte-identical again. The register allocation (`this`→edi, `&hotText_`→esi) is unaffected by named-lvalue coloring; per the round's stop rule, DoIdle is closed.

Status after this round: unchanged at 78/80 (`Draw` 338/374, `DoIdle` 191/204). Canonical builds, evidence, and audit regenerated from the unchanged best source.



## Two-build comparison

- `build-a/UTextClasses.obj`: 75773 bytes, SHA-256 `101c53ced75f0c8beb36155206228a3c69d20242c80d1d722cb8286d34b78c7b`
  `build-b/UTextClasses.obj`: 75773 bytes, SHA-256 `0ca05478406ddf04a897f88967e3ddb3c32e7297e4d88768b1331ec68ede41fa` (differs only in the COFF timestamp bytes)
- `build-a/host.exe`: 379392 bytes, SHA-256 `1369465c6c76084a386fa67988da51ed850ec96b07bfa69b3fc37f88da775729`
  `build-b/host.exe`: 379392 bytes, SHA-256 `19960c3244b44934ec008d331e46eaecdb37e44d81084445551d27ccc03832f5` (differs only in the PE timestamp bytes)
- `build-a/host.obj`: 97293 bytes, SHA-256 `53c9ae192e34ebb2d9ab61b1e0d12ddf4b47d0aebbfdf27fcc5b4e76502d8650`
  `build-b/host.obj`: 97293 bytes, SHA-256 `3af945152dfe0f1d2dc2f1069f80f55cad111e1671bb21903a910f4b5427a83e` (differs only in the COFF timestamp bytes)
- `build-a/host.map`: 330502 bytes, SHA-256 `04a918aacd69be9983bce7ce99e7df6f2aa9d5e895ef68ba343ff0061933c9ce`
  `build-b/host.map`: 330502 bytes, SHA-256 `c646bb21aac427b799d9d3b201d16af35aa35045236be6b9786aaaea694da0cd` (differs in the timestamp digits of the header line)
- `build-a/host.ilk`: 1130488 bytes, SHA-256 `d4e038f2e800af3e18ce2d25825f9236b9b42cdff47bd57546dd0086e7d3b4c9`
  `build-b/host.ilk`: 1130488 bytes, SHA-256 `40be9860f6e2b59a56065060616db1f3a3b36231f2fdf5a6c3256a14ff294346` (differs in the incremental-link state/timestamp bytes)
- `build-a` and `build-b` were built with `/O2 /Ob2`, more than 3 seconds apart, under `D:\utxc\` with `D:\utxc\tmp`.

## Input audit

`input_audit_utxc_public.json`: 3 source files, 2607 lines, 2 binary inputs (the two build scripts passed as `--input`), 0 byte arrays, 0 hex string literals, 0 number arrays, 0 inline assembly lines, 0 sequences / 0 bytes found in the reference; 10 placeholder marker lines, 201 empty bodies, 57 constant-returning bodies, 10 string literals (10 in the reference).

## Exact ledger expectation

Exact rows from `members.json` (all 80 code rows except the two approximate functions listed above, plus all 28 data rows; vtables are recorded as approximate/vtable data with all bytes pointer-relocation marked by the ledger assembler):

```
function 0x00642f90 13   _$E156
function 0x00642fb0 13   _$E159
function 0x00642fd0 23   _$E162
function 0x00643000 23   _$E165
function 0x00643030 30   _$E168
function 0x00643060 21   _$E171
function 0x00643090 21   _$E174
function 0x006430c0 30   _$E177
function 0x006430f0 16   _$E180
function 0x00643110 113  ?CreateObject@TMyNumberText@@SGPAVCObject@@XZ
function 0x006431b0 6    ?GetRuntimeClass@TMyNumberText@@UBEPAUCRuntimeClass@@XZ
function 0x006431d0 28   ??0TMyNumberText@@QAE@XZ
function 0x00643200 30   ??_GTMyNumberText@@UAEPAXI@Z
function 0x00643230 5    ??1TMyNumberText@@UAE@XZ
function 0x00643250 147  ?GetValue@TMyNumberText@@UAEJXZ
function 0x00643320 113  ?CreateObject@TPictureNumberText@@SGPAVCObject@@XZ
function 0x006433c0 6    ?GetRuntimeClass@TPictureNumberText@@UBEPAUCRuntimeClass@@XZ
function 0x006433e0 28   ??0TPictureNumberText@@QAE@XZ
function 0x00643410 30   ??_GTPictureNumberText@@UAEPAXI@Z
function 0x00643440 5    ??1TPictureNumberText@@UAE@XZ
function 0x00643460 83   ?CreateObject@TPictureText@@SGPAVCObject@@XZ
function 0x006434e0 6    ?GetRuntimeClass@TPictureText@@UBEPAUCRuntimeClass@@XZ
function 0x00643500 18   ??0TPictureText@@QAE@XZ
function 0x00643530 30   ??_GTPictureText@@UAEPAXI@Z
function 0x00643560 5    ??1TPictureText@@UAE@XZ
function 0x00643580 83   ?CreateObject@TMyStaticText@@SGPAVCObject@@XZ
function 0x00643600 6    ?GetRuntimeClass@TMyStaticText@@UBEPAUCRuntimeClass@@XZ
function 0x00643620 18   ??0TMyStaticText@@QAE@XZ
function 0x00643650 30   ??_GTMyStaticText@@UAEPAXI@Z
function 0x00643680 5    ??1TMyStaticText@@UAE@XZ
function 0x006436a0 154  ?CreateObject@TDropShadowText@@SGPAVCObject@@XZ
function 0x00643770 6    ?GetRuntimeClass@TDropShadowText@@UBEPAUCRuntimeClass@@XZ
function 0x00643790 72   ??0TDropShadowText@@QAE@XZ
function 0x00643800 30   ??_GTDropShadowText@@UAEPAXI@Z
function 0x00643830 5    ??1TDropShadowText@@UAE@XZ
function 0x00643a80 145  ?CreateObject@TDropShadowNumberText@@SGPAVCObject@@XZ
function 0x00643b50 6    ?GetRuntimeClass@TDropShadowNumberText@@UBEPAUCRuntimeClass@@XZ
function 0x00643b70 61   ??0TDropShadowNumberText@@QAE@XZ
function 0x00643bc0 30   ??_GTDropShadowNumberText@@UAEPAXI@Z
function 0x00643bf0 5    ??1TDropShadowNumberText@@UAE@XZ
function 0x00643c10 202  ?Draw@TDropShadowNumberText@@UAEXABVVRect@@@Z
function 0x00643d20 281  ?CreateObject@TInfoBarPictureText@@SGPAVCObject@@XZ
function 0x00643e90 6    ?GetRuntimeClass@TInfoBarPictureText@@UBEPAUCRuntimeClass@@XZ
function 0x00643eb0 237  ??0TInfoBarPictureText@@QAE@XZ
function 0x00643fe0 30   ??_GTInfoBarPictureText@@UAEPAXI@Z
function 0x00644010 74   ??1TInfoBarPictureText@@UAE@XZ
function 0x00644080 220  ?HotText@TInfoBarPictureText@@UAEXVCStr255@@ABVVRect@@@Z
function 0x006441a0 186  ?HotText@TInfoBarPictureText@@UAEXVCStr255@@@Z
function 0x00644290 184  ?CreateObject@TDeluxeText@@SGPAVCObject@@XZ
function 0x00644380 6    ?GetRuntimeClass@TDeluxeText@@UBEPAUCRuntimeClass@@XZ
function 0x006443a0 77   ?IDeluxeText@TDeluxeText@@QAEXPAVTView@@ABVSimpleVPoint@@1ABVVRect@@ABVTextStyle@@F@Z
function 0x00644410 36   ?DoPostCreate@TDeluxeText@@UAEXPAVTDocument@@@Z
function 0x00644450 27   ?EnableEditing@TDeluxeText@@UAEXD@Z
function 0x00644480 116  ?LoadTextResource@TDeluxeText@@UAEXF@Z
function 0x00644520 243  ?Draw@TDeluxeText@@UAEXABVVRect@@@Z
function 0x00644660 45   ?SetTextStyle@TDeluxeText@@UAEXABVTextStyle@@D@Z
function 0x006446a0 96   ?SetTextStyle@TDeluxeText@@UAEXFFF@Z
function 0x00644720 96   ?StuffBuffer@TDeluxeText@@UAEXPBDF@Z
function 0x006447a0 123  ?CenterVertically@TDeluxeText@@UAEFD@Z
function 0x00644840 13   ?SetText@TDeluxeText@@UAEXAAVCStr255@@@Z
function 0x00644860 35   ?SetText@TDeluxeText@@UAEXAAVCStr255@@D@Z
function 0x006448a0 129  ?SetText@TDeluxeText@@UAEXFF@Z
function 0x00644960 281  ?CreateObject@TInfoBarText@@SGPAVCObject@@XZ
function 0x00644ad0 6    ?GetRuntimeClass@TInfoBarText@@UBEPAUCRuntimeClass@@XZ
function 0x00644af0 36   ?DoPostCreate@TInfoBarText@@UAEXPAVTDocument@@@Z
function 0x00644cb0 10   _$E183
function 0x00644cd0 145  ?HotView@TInfoBarText@@UAEXK@Z
function 0x00644da0 144  ?HotText@TInfoBarText@@UAEXVCStr255@@ABVVRect@@@Z
function 0x00644e60 110  ?HotText@TInfoBarText@@UAEXVCStr255@@@Z
function 0x00644ef0 19   ?Reset@TInfoBarText@@UAEXXZ
function 0x00644f20 255  ?Reset@TInfoBarText@@UAEXFF@Z
function 0x00645060 23   ?Free@TInfoBarText@@UAEXXZ
function 0x00645090 83   ?CreateObject@TNoHiliteText@@SGPAVCObject@@XZ
function 0x00645110 6    ?GetRuntimeClass@TNoHiliteText@@UBEPAUCRuntimeClass@@XZ
function 0x00645130 18   ??0TNoHiliteText@@QAE@XZ
function 0x00645160 30   ??_GTNoHiliteText@@UAEPAXI@Z
function 0x00645190 5    ??1TNoHiliteText@@UAE@XZ
function 0x006451b0 28   ?StringToNum@@YAXVCStr255@@PAJ@Z
data 0x00713e48 24   ?classTMyNumberText@TMyNumberText@@2UCRuntimeClass@@B
data 0x00713e60 24   ?classTPictureNumberText@TPictureNumberText@@2UCRuntimeClass@@B
data 0x00713e78 24   ?classTPictureText@TPictureText@@2UCRuntimeClass@@B
data 0x00713e90 24   ?classTMyStaticText@TMyStaticText@@2UCRuntimeClass@@B
data 0x00713ea8 24   ?classTDropShadowText@TDropShadowText@@2UCRuntimeClass@@B
data 0x00713ec0 24   ?classTDropShadowNumberText@TDropShadowNumberText@@2UCRuntimeClass@@B
data 0x00713ed8 24   ?classTInfoBarPictureText@TInfoBarPictureText@@2UCRuntimeClass@@B
data 0x00713ef0 24   ?classTDeluxeText@TDeluxeText@@2UCRuntimeClass@@B
data 0x00713f08 24   ?classTInfoBarText@TInfoBarText@@2UCRuntimeClass@@B
data 0x00713f20 24   ?classTNoHiliteText@TNoHiliteText@@2UCRuntimeClass@@B
data 0x00713f88 492  ??_7TMyNumberText@@6B@
data 0x007141d8 492  ??_7TPictureNumberText@@6B@
data 0x00714428 476  ??_7TPictureText@@6B@
data 0x00714668 476  ??_7TMyStaticText@@6B@
data 0x007148a8 476  ??_7TDropShadowText@@6B@
data 0x00714ae8 492  ??_7TDropShadowNumberText@@6B@
data 0x00714d38 532  ??_7TInfoBarPictureText@@6B@
data 0x00714fb8 476  ??_7TNoHiliteText@@6B@
data 0x007517a8 14   ??_C@_0O@GFIA@TNoHiliteText?$AA@
data 0x007517b8 12   ??_C@_0M@KL@TDeluxeText?$AA@
data 0x007517c8 13   ??_C@_0N@FKEG@TInfoBarText?$AA@
data 0x007517d8 20   ??_C@_0BE@IDBA@TInfoBarPictureText?$AA@
data 0x007517f0 22   ??_C@_0BG@OCMK@TDropShadowNumberText?$AA@
data 0x0075180c 16   ??_C@_0BA@BJAD@TDropShadowText?$AA@
data 0x00751820 14   ??_C@_0O@DPJA@TMyStaticText?$AA@
data 0x00751830 13   ??_C@_0N@EHMJ@TPictureText?$AA@
data 0x00751840 19   ??_C@_0BD@KHGO@TPictureNumberText?$AA@
data 0x00751858 14   ??_C@_0O@PJDN@TMyNumberText?$AA@
```

Non-exact rows: `?Draw@TDropShadowText@@UAEXABVVRect@@@Z` and `?DoIdle@TInfoBarText@@UAEDW4IdlePhase@@@Z` (both approximate).

## Round 22 (2027-01-01): full independent decode of both residuals; two probes; walls re-confirmed (78/80 held)

### First actions
- **Drift check**: `hunt_drift.py .local/m5/modules/utextclasses UTextClasses.obj utxc-drift0` → **OK** ✓ (throwaway tag, canonical dirs untouched).
- **Evidence-window verification**: the stored `utxc-{a,b}.json` rows read Draw object 338/374 equal (18 relocs / 72 masked), DoIdle 191/204 (24 relocs / 96 masked); first differences 0x7c and 0x0b ✓ — matches the record above ✓.
- **§5 length check (built_stripped vs target_stripped, from the stored `linked.report`)**: Draw **445 = 445**, DoIdle **299 = 299** — **both residuals are already length-exact** ✓. The module's entire remaining distance is 36 + 13 unmasked bytes in two scheduling artefacts.
- **Target identity**: the pinned executable re-hashed `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279` ✓ before any disassembly.

### `?DoIdle@TInfoBarText` — complete decode (13 differing bytes, all from ONE root decision)
Instruction-level diff of target 0x644b30..0x644c5c (300 B) vs our object (300 B + 4 pad nops):

| offset | target | ours | class |
|---|---|---|---|
| 0x0b | `mov esi,ecx` | `mov edi,ecx` | **root**: `this`→esi vs edi |
| 0x3b | `mov ecx,[esi+0xb0]` | `[edi+0xb0]` | cascade |
| 0x40 | `lea edi,[esi+0xb0]` | `lea esi,[edi+0xb0]` | cascade (`&hotText_` takes the other register) |
| 0x58 | `test al,al` | `cmp al,bl` | cascade peephole (bl = the `xor ebx,ebx` zero) |
| 0x5c | `push edi` | `push esi` | cascade |
| 0x7e | `mov edx,[edi]` | `mov edx,[esi]` | cascade |
| 0xee | `mov [esi+0x9c],ecx` | `[edi+0x9c]` | cascade |
| 0xf6/0xfc | `mov eax,[esi+0xb8]` / `mov [esi+0x9c],eax` | `edx`/`[edi+...]` | cascade (`fieldB8_` else path, eax↔edx) |
| 0x102/0x104/0x106 | `mov edx,[esi]` / `mov ecx,esi` / `call [edx+0xe8]` | `eax`/`edi`/`[eax+0xe8]` | cascade (ForceRedraw vtable, edx↔eax) |

Sum: **13 bytes** ✓. Asymmetry worth recording: the target uses `test al,al` at 0x58 but `cmp cl,bl` at 0x114 (the final flip); ours uses `cmp al,bl` in both places — the first branch's peephole differs only because of the register-role swap, not independently.

**Semantic audit (fresh, per §5)** — guard slow path (the `CStr255(PBD)` ctor + `_atexit(_$E183)` + guard byte), compare (`strcmp(hotText_.m_pchData, sLast.m_pchData)` pushed right-to-left, `neg/sbb/neg` normaliser), changed branch (`operator=` → `sCount=0` → `sFlip=0`, side-effect order ✓), phase guard (`cmp DWORD [esp+0x10],1`, 4-byte enum ✓), gNullChars guard, counters (both stores committed **before** the `jl` ✓), colour block (`FrogMapTextColor` cdecl `(0x2b69, &color)` with `bl` zeroing all four bytes, `color_` at `this+0x9c`, `fieldB8_` at `this+0xb8`), ForceRedraw (virtual `[edx+0xe8]`, only inside `sCount<=4` ✓), final flip interleaving (`cmp cl,bl; mov sTick,ebx; sete al` — identical since the earlier round's win), epilogue `xor al,al; ret 4`: **everything matches** ⇒ verdict **CLEARED** (no behavioural mismatch; the residual is one allocator tie-break with three downstream peepholes).

### `?Draw@TDropShadowText` — complete decode (36 differing bytes = one dead store's position)
New facts established this round (correcting/extending the record):
- **0x7198f4 is `??_7CRgn@@6B@`** — the target's `mov DWORD PTR [esp+0x14],0x7198f4` at function offset 0x60 is the **inline vptr store of the `CRgn` constructor** (relocation-masked in the object comparison). Round 1's "local D whose first dword holds a .rdata global address" is thereby **corrected**: it is the CRgn's vtable pointer, not a data global. Both builds emit it identically (same offset, same slot) ✓.
- **Complete call audit with conventions** (all identical in both builds, offsets equal except the store): `GetQDExtent` virtual `[eax+0x160]` thiscall `ret 4` on `&area` (S+0x20) · `VRect rect(1,1,0,0)` ctor inlined into the `InflateRect` argument window · `CRect::InflateRect` thiscall callee-pops · `CGdiObject::CGdiObject` **out-of-line** + inline vptr store (EH state 0 after) · `qdQuickDC` cdecl · **the `clip.dc_` store** (`mov [esp+0x14],edi` target / ours `mov [esp+0x10],edi` — same absolute slot S+0x04, slot-adjusted encoding for the pending `&area` push) · `__imp__CreateRectRgnIndirect@4` stdcall import · `CGdiObject::Attach` thiscall · `CDC::SelectClipRgn(CRgn*)` thiscall · `CGdiObject::DeleteObject` · EH state −1 · `??1CRgn` · **ours: the store here** · EH state 1 · `CString::CString` (`text` at S+0x00) · `GetText` virtual `[edx+0x1d4]` (EH state 2) · `ControlArea` virtual `[edx+0x1a8]` · `SetIfColor(style_.color)` — the colour is a **4-byte value push from `[esi+0x82]`** · the four `inc`s in target order top/bottom/left/right · `just_` is a **16-bit member read `mov ax,WORD PTR [esi+0x94]`** · `ImageText` virtual `[edx+0x1d8]` (16 stack bytes; **`GetLength()` inlined as `mov ecx,[eax-0x8]`** — the `CStringData` header's `nDataLength` behind `m_pchData`) · `SetIfColor(shadowColor_)` from `[esi+0x98]` · the four `dec`s · `??1CString` · EH state −1 · **`clip`'s inlined dtor body** `push 0; mov ecx,edi; call SelectClipRgn` · SEH restore · `add esp,0x3c; ret 4`.
- **Dead-store proof completed**: slot S+0x04 is **never read** in either build (the only `[esp+0x10]` reads are `text.m_pchData` at S+0x00); `edi` carries `dc` from 0x75 to the final dtor body in both. The store is dead in both compilations; only its position differs.
- **Dtor-order proof (kills every in-block shape without a build)**: `clip`'s destructor body executes **after `??1CRgn` and after `??1CString`** — therefore `clip` outlives both ⇒ it is constructed **after the CRgn block** in the target's source too (same as ours). This refutes on paper: `QDClipRgn clip(...)` inside the block in any position, `QDClipRgn clip(qdQuickDC())` inside the block, and any nesting where clip dies first. Combined with the EH-state proof (states 0/−1/1/2/−1 byte-identical; state −1 at `??1CRgn` means nothing else is EH-alive), the target's source structure equals ours — the residual is purely the back end placing the inlined ctor's dead store into the `CreateRectRgnIndirect` argument window, five calls earlier than its source position.
- **Refuted on paper: the round-20 "second member in `QDClipRgn`" idea** — it presupposed a slot difference, but the slots are **identical** (S+0x04 both) and only the store's *position* differs; a second member would shift the whole frame and/or add a store. Do not attempt.

### Banked mechanisms evaluated (the round's assignment)
| mechanism | applicability | outcome |
|---|---|---|
| reference-alias trick | the one applicable candidate: a member-reference alias changes which tree claims the callee-saved registers | **tested (r7a): folded to byte-identical** — same result as round 6's `self` alias |
| declaration/definition split | would out-of-line the inlined comparison or the clip ctor store | refuted from bytes: the target inlines both (the strcmp setup and the in-window store are in Draw/DoIdle's own bodies) |
| twice-evaluated-read spelling | remove a named local held across a virtual call | refuted from bytes: `dc` is evaluated **once** and lives in `edi` end-to-end in the target too |
| long→short 16-bit-copy narrowing | — | no long copies in either member |
| declaration-order register roles | the DoIdle tie-break | exhausted (round 20/21 statics orders + this round's alias) |

### Probes measured (function-local edits; zero risk to the other 78 members; measured with `module_evidence.py` against the TAG objects)
| variant | object total | exact | Draw eq/cmp | DoIdle eq/cmp | verdict |
|---|---|---|---|---|---|
| baseline | **4569** | **78** | 338/374 | 191/204 | — |
| r7a `CStr255 &hot = hotText_;` alias through the three uses | 4569 | 78 | 338/374 | 191/204 | **byte-identical** (folded) — reverted |
| r7b `const QDClipRgn &clip = QDClipRgn(dc);` reference-bound temporary | 4567 | 77 | 338/374 | 191/204 | **regression**: the extra EH thunk **renumbered VC5's generated symbols** (`_$E183` missing by name, −2 unmasked) — reverted |

**Measurement-method note for future rounds**: probe builds land in `/mnt/c/Temp/openimp2/build/<tag>/UTextClasses.obj` — measure THAT object, never `build-a`. Also: `check_function.py --object`'s `differing_bytes`/`first_difference` fields use a different convention than `module_evidence.py`'s object rows (`equal`/`compared` agree; the other two fields do not) — cite `module_evidence.py` numbers as canonical.

### Builds, hashes, drift
- Source snapshots: `/tmp/opencode/utxc/snap-0` (baseline) taken before every edit; **restored before every compile of a revert** ✓.
- Baseline md5s (verified byte-identical after both reverts): `UTextClasses.cpp 2f3f85f1ed21517a279ca335d3396376`, `decls.h a90bcfcb35b0bc2201e3d7db03869731`, `host.cpp 37d905e1124eabb0aa220d12ee0bde8f`.
- Probe builds: `utxc-r7a`, `utxc-r7b` (`/O2 /Ob2`); drift tags (throwaway, never `-a`/`-b`): `utxc-drift0`, `utxc-r7ar`, `utxc-r7br`, `utxc-final` — **all OK** (start, after each revert, twice at end) ✓.
- Non-staleness re-check: a fresh `module_evidence.py` run against `build-a/UTextClasses.obj` reproduces the stored object summary **exactly** (4618 compared / 4569 equal / 80 compared / 78 exact / 0 missing / 1288 reloc bytes) ✓ (the run omitted `--build/--map`, so only the `object` section was compared — the data/linked sections are untouched by this round).
- **No canonical evidence regenerated: no change accepted; the canonical state (78/80) is byte-identical to the round's start.**

### Instructions for a future round (durable)
1. Both residuals are now proven at the strongest available level: **semantics CLEARED, every structural source shape refuted from the target's bytes (dtor order + EH state map + dead-store liveness), and the banked mechanisms measured dead**. `DoIdle` is one callee-saved tie-break plus three cascades; `Draw` is one dead store's scheduling position. What remains unexplored is only scheduler-state perturbation (file-scope declaration population à la uscrollview's 79-names experiment — never tried in this module, and known to be file-wide-risky) — a dedicated owner decision, not a lane default.
2. Both members are **length-exact** (445=445, 299=299 by `built_stripped` vs `target_stripped`); the window numbers are the only gap. `0x7198f4` = the CRgn vptr (correct the old "local D .rdata global" reading wherever it is quoted).
3. If the module is ever revisited for the two members, spend the round only on a file-scope population-tuned sweep with owner approval — everything inside the two function bodies has been measured.
## tcommand.h adoption

- Added canonical `src/tcommand.h` (md5 `70a6b98ba625ea89085ca06434ed8507`, 0x18 `TCommand`) and
  replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"`. `src/UTextClasses.cpp` and `src/host.cpp` untouched
  (no field renames or link stubs needed).
- **`_$E` remap:** all 10 `_$E` rows shifted +1 in `members.json` (`_$E156→157`, `_$E159→160`, `_$E162→163`, `_$E165→166`, `_$E168→169`, `_$E171→172`, `_$E174→175`, `_$E177→178`, `_$E180→181`, `_$E183→184`).
- Before → after (build-a / build-b identical modulo 1-byte COFF timestamp): object **78/80** exact outside relocations (**4569/4618** B, 3 raw exact, 1288 reloc B), linked **3/80** exact (**191** B; **3/80** padded, **224** B), gaps **3/3** exact (80 B, 0 layout diffs), data **20/28** exact outside relocs (10 raw exact, 277/277 B, 4032 reloc B);
  0 object-field diffs, 0 summary diffs, 0 exact-linked or unmasked-data regressions, and 0 length changes vs fresh pre-adoption baseline (121 `.text` sections, 7486 B identical; host-link address shift moved ±3 B pointer-byte coincidence on open non-exact linked row `?DoIdle@TInfoBarText@@UAEDW4IdlePhase@@@Z`).
- Input audit regenerated (`source_files=4`, `source_lines=2683`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=10/11` in reference — only `#include "tcommand.h"` new; `empty_bodies` 201→202). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated (`utxc-{a,b}.json`, `-public.json`, `reports-utxc-{a,b}/`, `input_audit_utxc_{private,public}.json`).
- Canonical digests (`utxc-{a,b}-public.json`): `identity.module` `9f16c0ab27c993cf397968781fdecda3a2e9aed0791c6a5f61d10d1b91e5806a` (unchanged);
  `build-a` object `05c219517cdc25c3f56be7fd43632aefce55a8f83f4b259934272f58b038cb12`, exe `f82b98dcb96c2e8f70e7159f7849ce565e53b06e036b5ab3371895fe5b304f14`;
  `build-b` object `6882c4d1c77e86a00b3becc4e3edce730a7146e7698fc4972306777a4c338af0`, exe `399007aadc9979ed0705a3ec4a95b78a63543b257eb9e2fb50d1325465914789`.
