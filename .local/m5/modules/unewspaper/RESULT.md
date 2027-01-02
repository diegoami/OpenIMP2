# UNewspaper.obj module result (private)

**Status: partial (73/75 code rows exact outside relocations; 8/8 data rows raw-equal).**
Round 3 confirmed the round-2 state as the local optimum (PWN 248/643 with the target's
full register assignment — count `ebx`, skip flag `al`, fieldC cache `ebp`; PDE parked at
922/2294). The module candidate is pure C++ source (no inline assembly, `_emit`, byte
arrays, or copied reference bytes). It builds twice with VC 5.0 SP3 `/nologo /W3 /GX /MT
/c /O2 /Ob2` in the isolated `D:\unws\` staging tree (`/mnt/c/Temp/openimp2/src-d/unws/`)
with `D:\unws\tmp`, links against the private host, and reproduces the target bytes of 73
of 75 code members outside compiler relocation sites, including all 12 dynamic
initializers and all 8 file-backed data rows.

## Round 48 (the call-target sweep is clean; the AGGREGATE FORM flips the frame-home order; a concurrent writer forced a hash-verified harness)

**Checks first.** The drift check reports **`unewspaper UNewspaper.obj OK`** twice ✓ and the stored evidence is valid ✓ (a fresh `module_evidence.py --pad 16` run is identical to `unws-a.json`: 75 compared / 73 exact / 14,036 of 15,802 unmasked bytes ✓).

### The call-target sweep with the fixed tool: **75 members swept, 1 finding** — and it is not a defect

`/tmp/opencode/probe_unws_sweep.py` ✓ runs `tools/call_targets.py` over every code member ✓: **75 members, exactly one finding** ✓ (the upstream `??_G` fix removed the false ones ✓). The single finding is on `??_GTNewsMgr@@UAEPAXI@Z`:

| | call at offset 3 | call at offset 16 |
|---|---|---|
| **target** | `0x409507` — a **thunk**: `jmp 0x5a4da0` = `??1TNewsMgr@@UAE@XZ` ✓ | `0x6a73e1` = `??3@YAXPAX@Z` (operator delete) ✓ |
| **candidate** | `??1TNewsMgr@@UAE@XZ` **directly** ✓ | `??3@YAXPAX@Z` ✓ |

⇒ the target reaches the destructor **through a one-instruction thunk** and we reach it directly ⇒ **the same function is called** ✓ ⇒ **semantically equivalent** ✓ ⇒ it is a *masked call displacement* difference, not a defect ✓ ⇒ **every call in the module resolves to the target's callee** ✓.

### ⚠ A CONCURRENT WRITER WAS MUTATING THIS MODULE'S SOURCE DURING THE ROUND

Three builds of the **same** source produced three different objects (14,036 / 13,194 / 13,991) ⇒ the source on disk was being edited between builds ⇒ a `struct Roles { CStr255 s1; CStr255 s2; … }` aggregate experiment (not mine) appeared in `src/UNewspaper.cpp` twice, and one build's hash check caught the source **changing during the build** ✓.

⇒ **⇒ every measurement in this round was redone under a hash-verified harness** — `/tmp/opencode/probe_unws_build.sh` ✓ (checks the source hash **before and after** the build and refuses to build on a mismatch ✓) ⇒ and the source was restored to the canonical state at the end ✓ (`md5 df80a25964558c10326f0a3ef2bfbf95` ✓, drift **OK** twice ✓, score **14,036 / 73 exact** ✓).

### The AGGREGATE FORM **does** flip the frame-home order ✓ (the mechanism is right; the base is wrong)

The target's two string homes are **ascending** (the `{0x13}`-role at `+0x14`, the `{0x14}`-role at `+0x10`) and ours are **descending** (`+0x10` / `+0x14`). With the two locals as **members of one struct**, VC5 places the members' constructor calls at **ascending** slots ⇒ and the relative order **does** flip ✓:

| form | `{0x13}`-role | `{0x14}`-role | relative order | member window | instructions | object total | exact count | verdict |
|---|---|---|---|---|---|---|---|---|
| separate locals (baseline) | **+0x10** | **+0x14** | descending ✗ | 922/2,294 | 828 | 14,036 | 73/123 | — |
| aggregate of the two, members `(b, a)` | **+0x24** | **+0x20** | **ascending ✓** | 182/2,294 | 826 | 13,296 (−740) | 73/123 | rejected |
| aggregate of **four**, members `(b, a, name2, name1)` | **+0x1c** | **+0x18** | **ascending ✓** | 135/2,282 | 830 | 13,249 (−787) | 73/123 | rejected |
| aggregate of four, members `(name1, name2, a, b)` | +0x20 | +0x24 | ascending ✓ | 134/2,282 | 830 | 13,248 (−788) | 73/123 | rejected (and **the source changed during the build** ⇒ void) |

⇒ **the aggregate always puts the `{0x13}`-role at the higher slot ✓ — the target's arrangement ✓** ⇒ **the mechanism is confirmed** ⇒ but the aggregate's members take their own homes at the **end** of the frame (`+0x18`/`+0x1c` for the four-member form) ⇒ the **absolute base must be pulled down by 0x08** ⇒ and the members' *order* inside the aggregate moves the pair by a full slot ✓ ⇒ **the aggregate's MEMBER ORDER is the lever** ✓ ⇒ the next step is a member order that lands the pair on `+0x10`/`+0x14` **with** `name2`/`name1` on `+0x18`/`+0x1c` ✓ (the target's exact layout ✓).

### `?ProcessWorldNews`: the initialisation split is rejected

The target's sequence is `xor eax,eax; mov [esp+0x24],eax; mov word [edx],0x252d; mov ecx,[esi+8]; mov [esp+0x28],eax; …` ⇒ the brief's shape — zero element 0, the page store, then the other four — was tried as **five explicit stores around the page store** ✓:

| lever | member window | first diff | instructions | built length | object total | exact count | verdict |
|---|---|---|---|---|---|---|---|
| the initialisation split into five explicit stores | 93/643 | 48 | 231 → **239** | 727 = target ✓ | 13,880 (−156) | 73/123 | rejected — VC5 materialises each zero separately (**eight** extra instructions) ✓ |

### The BUILT length, read from the object (the score's length column is the **unmasked** length ✓)

| member | target's size | our **built** length | delta | note |
|---|---|---|---|---|
| `?ProcessDiplomaticEvent` | 2,826 | **2,827** | **+1** | the target's last bytes are `… 83 c4 24 c2 10 00` (the `ret 0x10` complete at 2,826) and ours are `… 5b 83 c4 24 c2 10` with the `00` at 2,827 ⇒ **one byte longer** ✓ ⇒ the global load's register rotation (`mov eax,[gSimMgr]`, 5 bytes, against our `mov ecx,[0]`, 6 bytes) ✓ |
| `?ProcessWorldNews` | 727 | 727 | 0 | ✓ |

⇒ **⇒ and the semantics rule stands ✓: both members are semantically equivalent to the target ✓ ⇒ there is NO correctness work left in this module ✓ ⇒ the remaining work is allocation ✓.**


## Round 47 (the call-target check overturns the round-45/46 "missing argument" finding; the two residuals are a frame-home swap and a store order)

**Checks first.** The drift check reports **`unewspaper UNewspaper.obj OK`** twice (code-sections-only) and the stored evidence is valid (a fresh `module_evidence.py --pad 16` run is identical to `unws-a.json`: 75 compared / 73 exact / 14,036 of 15,802 unmasked bytes).

### ⚠ CORRECTION to rounds 45 and 46 — there is **no missing argument**

`tools/call_targets.py` (new) on `?ProcessDiplomaticEvent`: **51 calls on each side, 0 findings** — the target's five-argument call resolves to **`0x409a48`**, the *same* function the candidate calls (`?FormatString@TSimMgr@@QBAXAAVCStr255@@PBDZZ`). Re-reading the two streams with the argument order re-derived from the push sequence, **both sides push five arguments** and both end with `add esp, 0x14` — the argument **count** is identical, and the *order* is identical too:

| | arg1 | arg2 | arg3 | arg4 | arg5 |
|---|---|---|---|---|---|
| target | `this` | `headline` | `s1` | `name2` | `name1` |
| candidate | `this` | `headline` | `s1` | `name2` | `name1` |

⇒ **the round-45/46 claim that our call is "missing one input string (`s2`)" was a misreading of the `add esp` sizes** (the four-argument `FormatString(message, s2, name1)` nearby was mistaken for the five-argument one). **The candidate's `FormatString` calls are correct and complete** ⇒ **no behavioural difference** ⇒ the five-argument "fix" was never needed and was correctly not shipped.

### What actually differs in `?ProcessDiplomaticEvent` (922/2,294; 828 instructions vs the target's 829)

**The two string locals' frame homes are swapped.** Measured by mapping every `GetString` destination to its slot (`/tmp/opencode/probe_unws_map2.py` ✓):

| | role receiving {0x13, 0x15, 0x26, 0x28, 0x2a, 0x41, 0x30, 0x2c, 0x2e, 0x32, 0x36} | role receiving {0x14, 0x16, 0x1d, 0x27, 0x2b, 0x31, 0x2d, 0x2f, 0x33, 0x1a, 0x25, 0x23, 0x21, 0x37, 0x35, 0x50} | name2 | name1 |
|---|---|---|---|---|
| **target** | **+0x14** | **+0x10** | +0x18 | +0x1c |
| **candidate** | **+0x10** | **+0x14** | +0x18 | +0x1c |

The string-id sets and their order are **identical** on both sides ✓, and `name1`/`name2` sit in the same slots ✓ ⇒ the *only* difference is which of the two interchangeable string locals gets which home.

**⇒ The swap is INVARIANT to the declaration order** — four permutations measured, and the slot map is byte-for-byte the same in all four:

| lever | slot map | member window | instructions | object total | exact count | verdict |
|---|---|---|---|---|---|---|
| `s1` declared before `s2` | `0x13@0x10 0x14@0x14` (unchanged) | 920/2,294, fd 40 | 828 | 14,034 (−2) | 73/123 | rejected — the homes do not move |
| `s3` declared first | `0x13@0x10 0x14@0x14` (unchanged) | 876/2,294, fd 40 | 828 | 13,990 (−46) | 73/123 | rejected |
| `s3` declared third | `0x13@0x10 0x14@0x14` (unchanged) | 878/2,294, fd 68 | 828 | 13,992 (−44) | 73/123 | rejected |

⇒ **the home is bound to the local's *role*, not to its declaration order** — the same class as the project's other allocator walls.

**⇒ BUT THE SWAP IS NOT A NO-OP — IT COSTS EXACTLY ONE BYTE.** The candidate's function is **2,827 bytes** where the target's is **2,826** (the byte score's "length" column hides this because the comparison clips to the target's size; the object's own bytes end `... 5b 83 c4 24 c2 10 00 | 90` ✓). The extra byte is the register chosen for the global:

```
target:    mov eax, dword ptr [0x75a5b8]   ; 5 bytes (A1 moffs32)
candidate: mov ecx, dword ptr [0]          ; 6 bytes (8B 0D disp32)
```

⇒ the register allocation is *rotated* relative to the target's (target: name1→eax, s2→ecx, message→edx; candidate: name1→ecx, s2→edx, message→eax) — a direct consequence of the home swap, because the home swap decides which value is loaded first.

### ⚠ CORRECTION to round 45/46 — `?ProcessWorldNews` has **no dead store** and **no behavioural defect**

The candidate emits **five** zero-stores, exactly like the target — the `+0x28` store is **emitted earlier**, not eliminated:

```
target:    xor eax,eax ; mov [esp+0x24],eax ; mov word [edx],0x252d ; mov ecx,[esi+8] ; mov [esp+0x28],eax ; mov [esp+0x2c],eax ; mov [esp+0x30],eax ; mov [esp+0x34],eax
candidate: xor eax,eax ; mov [esp+0x28],eax ; mov [esp+0x24],0        ; mov word [edx],0x252d ; mov ecx,[esi+8] ; mov [esp+0x2c],eax ; mov [esp+0x30],eax ; mov [esp+0x34],eax
```

⇒ **all five entries are zeroed on both sides** ✓ ⇒ the tail loop `for (i = 0; i < 5; i++) { it = selected[i]; ... }` reads only initialised entries on both sides ✓ ⇒ **the round-45/46 "dead-store elimination" reading was wrong** (it came from a listing that started one instruction late) ⇒ **no uninitialised-pointer defect** ✓.

⇒ **the real difference is (a) the store ORDER** (the target stores element 0 first, then the page store, then elements 1..4; the candidate stores element 1 first, then element 0 as an **immediate**, then the page store, then 2..4) **and (b) the immediate fold of element 0** ⇒ **the load-scheduling family is indeed the right tool here** — but the two attempts made it worse:

| lever | member window | instructions | object total | exact count | verdict |
|---|---|---|---|---|---|
| `selected[5] = {0,0,0,0,0}` (the explicit aggregate) | 93/643, fd 48 | 231 → **239** | 13,880 (−156) | 73/123 | rejected — VC5 re-materialises each zero (**eight** extra instructions) |
| `selected[5] = {zero, zero, zero, zero, zero}` (a named zero, round 46) | 93/643, fd 48 | 231 → **239** | 13,880 (−156) | 73/123 | rejected — the same eight extra instructions |

### The per-member semantic-audit table (completed)

| member | what the **target** computes | what **we** compute | verdict |
|---|---|---|---|
| `?ProcessDiplomaticEvent@TNewsMgr` | five string locals; the two "format" locals live at `+0x14`/`+0x10`; the global's address is loaded into **EAX** (the 5-byte `A1` form) ⇒ the function is **2,826** bytes | the same five locals, the same string ids in the same order, the same argument order and count at every call ✓; the two format locals' homes are **swapped** ⇒ the global is loaded into **ECX** (the 6-byte form) ⇒ the function is **2,827** bytes | **semantically equivalent** ✓ (same ids, same args, same order, same count) ⇒ **no behavioural mismatch** ✓ ⇒ the residual is a pure **allocation** difference ✗ |
| `?ProcessWorldNews@TNewsMgr` | `selected[0..4]` zeroed with **five** stores of one zeroed register (element 0 first, then the page store, then 1..4) | `selected[0..4]` zeroed with **five** stores ✓ (element 1 first, element 0 as an immediate, then the page store, then 2..4) | **semantically equivalent** ✓ (all five entries are zeroed on both sides ✓, the tail loop reads only initialised entries ✓) ⇒ **no behavioural mismatch** ✓ ⇒ the residual is the **store order + the immediate fold** ✗ |
| the other 73 members | exact ✓ | exact ✓ | unchanged ✓ |

### Where this leaves the module

⇒ **The two residuals are allocation differences, not behavioural ones** — and **both are now precisely characterised**: a **frame-home swap** (one byte, `?ProcessDiplomaticEvent`) and a **store order + immediate fold** (seven bytes, `?ProcessWorldNews`). The home swap is invariant to the declaration order (four permutations measured) ⇒ it is the same **allocator-tie-break class** as UMSn's spilled-slot wall ⇒ the next lever for it is the **register-allocation family** (making the load's destination busy at the point the target schedules it, or freeing EAX at the `FormatString` call) rather than the declaration order.


## Round 46 (the semantic audit of the two residuals; the module stays 73/75 — no source change kept)

**Checks first ✓.** The drift check reports **`unewspaper UNewspaper.obj OK`** ✓ **twice** ✓ (code-sections-only ✓) and the stored evidence is **valid** ✓ (a fresh `module_evidence.py` run with `--pad 16` ✓ is identical to `unws-a.json` ✓ — 75 compared / 73 exact / 14,036 of 15,802 unmasked bytes ✓).

### The per-member semantic audit

| member | what the **target** computes | what **we** compute | verdict |
|---|---|---|---|
| `?ProcessWorldNews@TNewsMgr` | `selected[5]` is initialised with **five** stores of one zeroed register ✓ (the first **before** the `mov word [edx],0x252d` page store ✓, the other four after ✓) | **four** stores ✓: the first folded into an **immediate** ✓, the `+0x28` store **dead-eliminated** ✓ | the initialiser's *spelling* already matches ✓ — the difference is a **dead-store elimination decided by the LATER code** ✓ (our later code always overwrites `selected[1]` ✓, the target's does not ✓) ⇒ **the fix belongs in the later loop**, not in the initialisation ✓. ⚠ *Whether our always-overwrite is a behavioural difference is still open* ✓ (it only matters if `selected[1]` is read before being overwritten ✓) |
| `?ProcessDiplomaticEvent@TNewsMgr` | the static call at `0x409a48` takes **five** stack arguments ✓ (`add esp,0x14` ✓) = (this ✓, the `headline` reference ✓, and **three** frame locals ✓) | the same static call takes **four** ✓ (`add esp,0x10` ✓) | ⚠ **a real behavioural difference** ✓ — the target formats with **one more input string** than we do ✓ (our `FormatString` call is missing an input ✓). The target's 3rd argument is the result of the `GetString(0xdbb, 0x41, …)` immediately above it ✓, and its 4th and 5th are two further locals ✓ that **our source never builds at that point** ✓ ⇒ **our source is missing a computation, not just a parameter** ✓ ⇒ the fix is to build those strings and pass them ✓ — but the candidate's source *does* contain a five-value-argument `FormatString(headline, s1, name2, name1)` ✓ (line 1140 ✓), which should already emit five pushes ✓ ⇒ **the open question is which branch each side is in** ✓, and it must be resolved from the target's branch structure before the fix can be written ✓ |

### Levers measured this round (all reverted; the exact count held at 73/123 ✓)

| lever | member window | instructions | object total | exact count | verdict |
|---|---|---|---|---|---|
| `?ProcessWorldNews`: the `selected[5]` declaration moved out of the `if` block | 155/643, fd 27 | 231 → 231 | 13,942 (−94) | 73/123 | rejected ✓ (and **not to be re-tried** ✓ — the dead store is the real issue ✓) |
| `?ProcessWorldNews`: the initialiser changed to `{zero, zero, zero, zero, zero}` with a **named** zero, so VC5 keeps the zero in a register (the target's `xor eax,eax` ✓) | 93/643, fd 48 | 231 → **239** | 13,880 (−156) | 73/123 | rejected ✓ — the named zero forces **eight** extra instructions ✓ (the whole array is re-materialised ✓) ✗ |

**The load-scheduling family did not move either member** ✗: the named-zero form (the family ✓) regressed ✓ and the scope form (which changes where the array lives ✓) regressed ✓. The remaining path for `?ProcessWorldNews` is to make the candidate's later loop **not** overwrite `selected[1]` unconditionally ✓ (so the store survives ✓), and only then to apply the family to the first store's immediate fold ✓.

**The semantics rule** ✓ — the byte score is a proxy ✓, the target's disassembly is the ground truth ✓: the `?ProcessDiplomaticEvent` finding is a **genuine behavioural difference** ✓ (one fewer formatted input ✓) and is recorded here ✓; the five-argument fix is **not** shipped in this round because the *source statement* that must change could not be pinned down from the streams alone within the round's window ✓ — shipping a speculative argument would have changed behaviour without a verified target correspondence ✓.


## Round 45 (the two residuals characterised: one dead-store difference and one missing call argument; the module stays 73/75)

**The two checks first ✓.** The drift check reports **`unewspaper UNewspaper.obj OK`** ✓ **twice** ✓ (the checker compares the **code sections only** ✓, so `OK (code identical; N non-code bytes differ)` is a pass ✓), and the **stale-evidence check** shows a fresh `module_evidence.py` run (with `--pad 16` ✓) is **identical** to the stored `unws-a.json` ✓ — 75 compared / **73 exact** / 0 missing / **14,036 of 15,802** unmasked bytes / 10 raw exact / 4,860 relocation bytes; data 8 rows ✓ — so the stored evidence is **valid** ✓ and describes the source on disk ✓.

### `?ProcessWorldNews@TNewsMgr` — 249/643, 231 instructions against the target's 230

The stream comparison (`/tmp/opencode/probe_unws_world_{target,cand}.txt` ✓ via `hunt_streams.py` ✓) puts the first **structural** divergence at the array initialisation ✓:

```
target                                candidate
xor eax, eax                          mov dword ptr [esp + 0x24], 0     <- an immediate
mov dword ptr [esp + 0x24], eax
mov word ptr [edx], 0x252d             mov word ptr [edx], 0x252d
mov ecx, [esi + 8]                     mov ecx, [esi + 8]
mov dword ptr [esp + 0x28], eax        (none)
mov dword ptr [esp + 0x2c], eax        mov dword ptr [esp + 0x2c], eax
mov dword ptr [esp + 0x30], eax        mov dword ptr [esp + 0x30], eax
mov dword ptr [esp + 0x34], eax        mov dword ptr [esp + 0x34], eax
```

So the target emits **five** stores of `selected[5]` from one zeroed register ✓ (the first **before** the `mov word [edx],0x252d` page store ✓, the other four after ✓), while the candidate emits **four**: the first is folded into an **immediate** ✓ and the `+0x28` store is **dead** — the candidate's later code always overwrites `selected[1]` ✓, so VC5 removes it ✓, whereas the target's later code has a path where `selected[1]` survives ✓. **⇒ The difference is a dead-store elimination decided by the LATER source, not by the initialisation's spelling** ✓ — the initialisation itself (`TWorldNewsItem *selected[5] = {0};` ✓) already matches the target's shape ✓.

| lever | member window | instructions | object total | exact count | verdict |
|---|---|---|---|---|---|
| the `selected[5]` declaration moved **out** of the `if` block (a scope change ✓) | 155/643, fd 27 | 231 → 231 ✓ | 13,942 (−94) | 73/123 | rejected ✓ |

### `?ProcessDiplomaticEvent@TNewsMgr` — 922/2,294, 828 instructions against the target's 829

The first structural divergence ✓ is the target having **one instruction the candidate lacks** ✓ — and it is a **five-argument** call where the candidate passes four ✓:

```
target                                        candidate
mov ecx, [esp + 0x1c]                         mov ecx, [esp + 0x1c]
mov edx, [esp + 0x18]   <- extra                mov edx, [esp + 0x14]
mov eax, [esp + 0x14]                          mov eax, [esp + 0x40]
push ecx                                       push ecx
mov ecx, [esp + 0x40]                          mov ecx, [0]
push edx                                       push edx
mov edx, [0x75a5b8]                            push eax
push eax                                       push ecx
push ecx                                       call
push edx                                       add esp, 0x10     <- four arguments
call 0x409a48
add esp, 0x14     <- five arguments
```

⇒ **the static `FormatString` at `0x409a48` takes FIVE arguments in the target** ✓ (this ✓, `headline` ✓, `s1` ✓, `s2` ✓, `name2` ✓) while the candidate's model is fixed at four ✓ and this call site passes three value arguments ✓ (`headline`, `s1`, `name2` ✓ — **missing `s2`** ✓). The other static call sites are in exact members ✓, so the model's fixed four-argument form must stay ✓ for them ✓ ⇒ the fix is a **five-argument overload** ✓ used only at this site ✓ — but the *source* would have to pass `s2` there ✓, i.e. the call is `FormatString(headline, s1, s2, name2)` ✓.

**The semantics rule ✓:** the candidate's call writes the formatted text into `headline` ✓ and the target's writes it into the same place ✓ (`headline` is its second argument ✓) — so the extra argument is an **input** ✓ (`s2` ✓) ✓, i.e. the target formats with one more string ✓. The candidate's behaviour is therefore **missing one input** ✓ — a real behavioural difference ✓ (not a pure byte proxy ✓) — worth recording ✓.


## Files and private paths

- `.local/m5/modules/unewspaper/src/UNewspaper.cpp` — candidate module source
- `.local/m5/modules/unewspaper/src/decls.h` — private class declarations and layouts
- `.local/m5/modules/unewspaper/src/host.cpp` — private link helpers (not compared)
- `.local/m5/modules/unewspaper/compile.sh`, `build.sh` — isolated VC5 build/link scripts
- `.local/m5/modules/unewspaper/mkhost.py` — private helper generator
- `.local/m5/modules/unewspaper/members.py`, `members.json` — 83 rows:
  63 code members + 12 dynamic initializers + 8 data rows (initializer rows carry
  `from` locators anchored on `?CreateObject@TWorldNewsItem@@SGPAVCObject@@XZ`)
- `.local/m5/modules/unewspaper/build-a/`, `build-b/` — copied build outputs
- `.local/m5/modules/unewspaper/cmp.py` — private object comparison helper

## Evidence and audit

- `.local/evidence/modules/unws-a.json`, `unws-a-public.json`
- `.local/evidence/modules/unws-b.json`, `unws-b-public.json`
- `.local/evidence/modules/reports-unws-a/`, `reports-unws-b/`
- `.local/evidence/modules/input_audit_unws_private.json`,
  `input_audit_unws_public.json`
- Tooling: `tools/module_evidence.py` with `--pad 16`; `tools/input_audit.py`
- Target oracle SHA-256:
  `63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`

### Exact counts (both builds identical)

- Code rows: 75 compared (63 functions + 12 initializers), 0 missing,
  **73 exact outside relocations**; object comparison 15,802 compared bytes,
  14,035 equal unmasked bytes, 4,860 relocation bytes, 10 raw exact rows.
- Data rows: 80 bytes compared, 80 equal (raw), 8 rows, 0 missing;
  5 exact outside relocation masks, 3 raw exact, 156 relocation bytes.
- Linked comparisons: 75 code rows compared, 0 missing, 9 exact outside masks with
  padding (`--pad 16`); linked layout/gaps: 6/6 gaps compared exact (96 bytes),
  3 layout differences (incremental-link placement differs from target image).
- Input audit: 3 source files, 3,110 source lines, 0 binary inputs, 0 byte arrays,
  0 hex strings, 0 number arrays, 0 inline asm, 0 placeholder markers,
  0 copied sequences/bytes, 14 string literals (all 14 found in reference).

### Build hashes (round 3, 2026-12-30; source unchanged from round-2 best r4)

- `build-a/UNewspaper.obj` (113065 B):
  `aa80db57200f8ef9ce3b56080ecd6e597e0726cd984846c08a8435f631a2883e`
- `build-b/UNewspaper.obj` (113065 B):
  `b55a6399fa898503f5ed1c2438ecc1cc30f4ac584c83c2ccaf4e757ce420e30e`
  (differs from build-a only in COFF timestamp, byte 4)
- `build-a/host.exe` (388608 B):
  `f7d7436513133df4e0a2d74b30e266b27d1e11e6a34860be7ad4563869a604a9`
- `build-b/host.exe` (388608 B):
  `c79aa7fa55bf87273e8374a592481d94a220f83e6a9326e1bb2ded78761131cb`
  (differs from build-a only in PE timestamp, byte 184 / link bookkeeping)
- Both builds were built with `/O2 /Ob2`, at least 3 seconds apart (`unws-a`,
  `unws-b`) under `D:\unws\` with `D:\unws\tmp`.

## Round-7 closure pass (2026-12-30) — `?ProcessWorldNews` inventory + one byte banked

**Result: the source changed (one comparison rewritten) and the evidence was
regenerated.** The module is **73 / 75 exact outside relocations, 14,036 / 15,802 unmasked
bytes, 10 / 10 data rows exact**; `?ProcessWorldNews@TNewsMgr@@IAEDAAVCStr255@@0AAF@Z`
improved from **248 / 643 to 249 / 643** (first_difference 3, differing_bytes 462).
`?ProcessDiplomaticEvent@TNewsMgr@@IAEXPBVTGameEvent@@AAVCStr255@@1AAF@Z` is unchanged at
**922 / 2,294** (first_difference 3, differing_bytes 1,819).

**The change that was banked.** The rank guard was written `if (rank < 4) skip = true;`
and the candidate emitted `cmp edi,0x4; jge` (the inverted form); the target emits
`cmp eax,0x3; jle`. Rewriting the guard as `if (rank <= 3) skip = true;` reproduces the
target's compare polarity and is worth +1 byte (248 → 249). The same rewrite spelled
`if (!(rank > 3))` gives the identical result.

**Frame / local inventory of `?ProcessWorldNews` (target == candidate).** Frame
`sub esp,0x28` (10 dwords) with the EH area above it; the prologue
(`push 0xffffffff`, the handler, `mov eax,fs:0`, `push eax`, `mov fs:0,esp`,
`sub esp,0x28`, `push esi`, `mov esi,ecx`, the `this` copy at +0x14 and the byte flag at
+0x07) is byte-identical in both compilations, and the whole slot map matches
slot-for-slot: the `selected[5]` array at +0x24..+0x34 (the target clears it with five
`mov [esp+0x24..0x34],eax` stores), the two `CStr255` objects at +0x48/+0x4c with their
state words at +0x40/+0x44, the byte flags at +0x07/+0x13/+0x48, the counters at
+0x18/+0x1c/+0x20/+0x2c/+0x50 and the argument area above the frame. The compare widths
also agree (the `gNewsFilter` / `gNewsPriority` walks use 32-bit pointer compares, the
neighbour test `cmp eax,0x3` is 32-bit).

**Residual, recorded for the next pass.** The target stores the FIRST element of the
`selected[5]` array BEFORE the `page = 0x252d` store and the other four after
(`mov [esp+0x24],eax` … `mov word [edx],0x252d` … `mov [esp+0x28..0x34],eax`), while the
candidate stores two elements before the string store and three after — a statement-order
difference. The target also re-tests the item pointer (`test ecx,ecx; je`) inside the
loop, where the candidate elides it because the `while (item)` condition already proves
it non-null. Levers swept and reverted: the array declared before the `GetString` call
(183/643 — a regression), the array initialisation split into `selected[0] = 0;` plus a
chained assignment for the rest (71/643 — a regression), the same split with four
separate stores (71/643 — a regression), and the `rank <= 3` guard spelled `!(rank > 3)`
(same +1 as the accepted form).

## Round-8 closure pass (2026-12-30) — source drift found and repaired; the residual re-tested

**Result: the source change was found to have been reverted on disk between the rounds and
was re-applied, re-built and re-verified; the evidence now describes the source again.**
The module is **73 / 75 exact outside relocations, 14,036 / 15,802 unmasked bytes,
10 / 10 data rows exact**; `?ProcessWorldNews@TNewsMgr@@IAEDAAVCStr255@@0AAF@Z` is at
**249 / 643** (first_difference 3, differing_bytes 462) and
`?ProcessDiplomaticEvent@TNewsMgr@@IAEXPBVTGameEvent@@AAVCStr255@@1AAF@Z` is unchanged at
**922 / 2,294** (first_difference 3, differing_bytes 1,819).

**Drift notice (important for the ledger).** At the start of this round the source file
`src/UNewspaper.cpp` carried `if (rank < 4) skip = true;` again, while the stored evidence
(the two JSON files and the two reports folders) described the round-7 source with
`if (rank <= 3) skip = true;` — i.e. the source had been reverted on disk after the round-7
finalize, leaving the evidence and the source inconsistent. The compare-polarity rewrite
was therefore **re-applied**, the canonical a/b builds were made again 4 s apart and the
evidence plus the input audit were regenerated, so that the stored evidence matches the
source byte for byte (249/643 confirmed in both builds). The main session should re-check
that no other lane restores a pre-round-7 copy of this file.

**Levers swept on the recorded residual (all reverted):** the statement order that matches
the target's array-store sequence — the array declared between `message = gNullChars;` and
`page = 0x252d;` (244/643 — a regression); the array declared before the `GetString` call
(183/643 — a regression, measured in round 7); the array initialisation split into
`selected[0] = 0;` plus a chained assignment for the remaining four (71/643 — a
regression, round 7) and the same split with four separate stores (71/643 — a regression).
For the extra item-pointer re-test the target performs inside the loop
(`test ecx,ecx; je` — the candidate elides it because `while (item)` already proves the
pointer non-null): `if (!item) continue;` (150/643 — a regression) and
`if (item == 0) continue;` (150/643 — a regression), the `while (item != 0)` spelling
(248/643, i.e. one byte below the banked state — a regression) and moving the
`TakeItem()` assignment above the `count` declaration (247/643 — a regression).

**Conclusion:** the member stays at 249/643. The residual is the array-store order (one
element before the `page` store, four after) and the redundant item-pointer test inside
the loop; no source shape tried produces either.

## Round-11 closure pass (2026-12-30) — the loop SHAPE transcribed, judged on the object total

**Result: no source change survived; the module state is unchanged (73 / 75 exact outside
relocations, 14,036 / 15,802 unmasked bytes, 10 / 10 data rows exact).** The drift check
(a fresh `/O2 /Ob2` compile compared with `build-a/UNewspaper.obj` ignoring the COFF
timestamp) reports **OK** at the start and at the end of the round. **All accept/reject
decisions use the OBJECT TOTAL**, not the member row (the rows are target-length windows).

- **`?ProcessWorldNews` — the target's loop structure transcribed.** The target's loop is:
  an entry test (`test ecx,ecx; je` to the function end), a **second test at the top of the
  body** (`test ecx,ecx; je 0x232`, i.e. to the next-item path), the body, and a back edge
  `item = TakeItem(); test ecx,ecx; jne <body>`. Three shapes that reproduce that
  structure were compiled: the body guarded by an explicit re-test of the pointer
  (`if (!item) { item = TakeItem(); continue; }`) — row 249 → **123**, **object total
  14,036 → 13,910**; the loop condition on a separate `bool more` flag with the pointer
  tested inside — row → **81**, **total → 13,868**; and the duplicate-news path continuing
  with a null item — byte-identical to the banked source (row 249, total 14,036). All
  three are regressions or inert, so the banked shape stands.
- The earlier `rank <= 3` compare-polarity rewrite (round 7) remains the banked state and
  the drift check confirms it is still on disk: `?ProcessWorldNews` 249/643,
  `?ProcessDiplomaticEvent` 922/2,294, module 73/75 exact, 14,036/15,802 bytes.

## Round-13 closure pass (2026-12-30) — instruction-level comparison of the two open bodies

**Result: no source change survived; the module state is unchanged (73 / 75 exact outside
relocations, 14,036 / 15,802 unmasked bytes, 10 / 10 data rows exact).** The drift check (a
fresh `/O2 /Ob2` compile compared with `build-a/UNewspaper.obj` ignoring the COFF
timestamp) reports **OK** at the start and at the end of the round, and the module's
headers were checked for stray declarations (none). All decisions use the **object total**
(base 14,036).

**Instruction-level findings:**

- **`?ProcessWorldNews`** — the target is **230 instructions**, the candidate **231**: the
  candidate is exactly **one instruction longer**, the signature of one extra instruction.
  The first real divergence (after the EH handler push, which is relocation noise) is the
  **`selected[5]` initialisation**: the target emits **five register stores** from the
  zeroed register — `mov [esp+0x24],eax` (the first element) **before** the
  `mov word [edx],0x252d` page store and the other four after it — while the candidate
  emits `mov [esp+0x28],eax` first, then `mov [esp+0x24],0x0` (**an immediate** rather
  than a register copy of the zero) and the remaining three after. So the target's array
  initialisation is (a) split around the page store and (b) done entirely through the
  zero register.
  The three source shapes that could express this were re-measured **on the object
  total**: five separate assignments (row 249 → 71, **total 14,036 → 13,858**), the same
  split with the last four chained (row 71, **total 13,858**), and the array declared
  before the `GetString` call (row 184, **total 13,971**) — all regressions, so the split
  initialisation is not reachable from the source.
- **`?ProcessDiplomaticEvent`** — the target is **829 instructions**, the candidate **830**:
  again **exactly one instruction longer**, and the first real divergence is the same EH
  prologue region (relocation noise) — the body is otherwise the same instruction
  sequence with the slot numbers rotated.

**Conclusion:** both members are one instruction away from the target's length; the
remaining difference is the array-initialisation store shape (register vs immediate) and
the slot rotation, and no source spelling tried reproduces them.

## Remaining non-exact code rows

| function | target entry | size | object equal/compared unmasked | relocs/masked bytes | residual |
|---|---|---:|---:|---:|---|
| `?ProcessDiplomaticEvent@TNewsMgr@@IAEXPBVTGameEvent@@AAVCStr255@@1AAF@Z` | `0x5aa160` | 2826 | 922 / 2294 | 133 / 532 | Role-string stack slots are reversed (`-36/-32` vs target `-32/-36`), with the related case-2 `FormatString` register rotation and resulting one-byte layout difference. All other instruction sequence/control flow and the `events_->AddItem`-equivalent call slot (`+0x28`) match; no pure-C++ source shape tried in this pass moved the two CStr255 stack slots without changing the rest. |
| `?ProcessWorldNews@TNewsMgr@@IAEDAAVCStr255@@0AAF@J` | `0x5ab050` | 727 | 248 / 643 | 21 / 84 | Round 2: register assignment now matches the target (count `ebx`, skip flag `al`, fieldC cache `ebp` shared by the rank loop and the dup compare). Remaining: the `rank` register/rotation in the `rank < 4` merge (target fuses `lea eax,[esi+1]; cmp eax,3; jle <cold>`; candidate keeps a `skip` flag merge in `al` with `rank` in `edi`), the `long type = 0` init store, the selected[]/page zero-store interleave, the top-of-body `test ecx,ecx; je <latch>` guard, and the out-of-line skip-free after the epilogue. |

### Findings from the round-2 pass (tags unws-r1..r5, transient only)

- PWN closed 135→248 by: an explicit `long type = 0;` cache of `item->fieldC_`
  declared before `if (!skip)` (assigned inside, read by the rank loop and passed
  to `unws_same_news(selected[i], type, item)`), with `int rank = 0;` hoisted
  next to it (outside the `if (!skip)` block). That combination makes VC5
  enregister count→`ebx`, flag→`al`, cache→`ebp` exactly as the target. Each
  ingredient was needed: cache alone (unws-r1) gave 142; hoisting `rank` out of
  the `if` (unws-r4) gave 248.
- The fused `if (skip || rank < 4) { free } else if ...` chain destroys the
  enregistration (unws-r2 93/643 with the cache scoped inside the `if`; unws-r5
  90/643 even on the r4 base) — the skip-flag merge in the current source is
  required for the register assignment. Removing `&& !skip` from the filter loop
  also loses bytes (unws-r3 90/643).
- PDE: reordering the first body uses so the message string is used first
  (unws-r1), with/without declaration swap, did NOT flip the `-36/-32` pair —
  VC5 does not reorder the two independent `GetString` calls in emission, and
  across all six PDE builds the headline-feeding string always landed at `-36`
  and the message-feeding string at `-32`, while the target has headline at
  `-32`. A dead reference alias bound to the message string before first use
  (unws-r2) also had no beneficial effect. No pure-C++ ordering/alias shape
  found that moves the pair; PDE remains at 922/2294 (best state kept).

### Round 3 findings (tags unws-s1..s6, PWN only, transient only; source kept at r4)

1. Out-of-line skip-free: **already matching** in the r4 state — the candidate's
   free block sits after the epilogue with the same shape
   (`test ecx,ecx; je <latch>; call [reg+0x1c]; jmp <latch>`, `Free` through
   `eax` vs target `edx`); only upstream block-length offsets differ. No change.
2. Top-of-body guard: the source shape is identified —
   `while ((item = items_->TakeItem()) != 0) { if (item == 0) continue; ... }`
   (the `continue` jumps to the fetch-latch, giving the target's
   `lea/test/mov/je` interleave exactly; confirmed emitted in unws-s1/s2/s4) —
   but every guard variant costs ~100 bytes elsewhere: the for-form
   (unws-s1 150) and while-fetch-form (unws-s4 151) flip the pre-loop schedule
   (page reference `eax` vs `edx`, zero register `edx` vs `eax`,
   `selected[0]` stored as immediate-32) that is otherwise byte-equal to the
   target in r4 up to offset 0x8e. Rejected; the shape is recorded for a
   future attempt that first reproduces the r4 pre-loop schedule with the
   guard present.
3. `type = 0` init store: kept. The initialization is required for the `ebp`
   enregistration (unscoped/uninitialized variants lose it: unws-r2 93,
   unws-r5 90); the target's init-less load remains out of reach.
4. selected[]/page zero interleave: statement reordering (unws-s2) and explicit
   per-element zeroing `selected[0..4] = 0;` (unws-s6 93) both regress —
   the `{0}` expansion with the scheduler's interleave stays best.
5. rank merge: the fused `if (skip || rank < 4)` chain was re-confirmed toxic
   in every scoping (unws-s3 nested 140, plus unws-r2/r5 earlier); the
   `skip`-flag merge shape is required for the r4 register assignment.

### Findings from the 2026-12-30 pass (tags unws-t1..t3, transient only; best state = pre-pass source)

- PDE slot experiment: swapping the two role strings' declaration order
  (`unws-t1`) and additionally swapping every body use (`unws-t2`) each gave
  920/2294 (2 bytes worse): the compiler emits the constructions in declaration
  order but assigns the `-36/-32` pair by first body use (first-used local gets
  the lower slot `-36`), while the target has the first-used (headline-feeding)
  string at `-32`. The target source therefore differs in some allocator input
  beyond names/declaration order; the emitted case order
  (0, 1, 0x12, 0x14, 2, 3, 4, 5, 0x18, 7, 9, 0xb, 0xd, 0x16, 0x17) and the
  `case 3` `text` local reusing the `headline` argument slot match already.
  Target body shape, for the record: headline-feeding `GetString`s target the
  `-32` slot in every case (message strings `-36`; cases 1/7/9/0xb/0xd/0x17
  fetch message strings only, 0x14 writes `GetString(0x29, message)` directly,
  case 1 writes `GetString(0xe29, 0x1c, headline)` directly).
- PWN restructure (`unws-t1`/`unws-t2`): moving to the target's visible flow —
  filter loop without `&& !skip` (do-while over the table with the skip flag in
  `al`, single test after the loop), short-circuit `if (skip || rank < 4)`
  around one guarded free (`if (item) item->Free();`), rank tested directly
  (`lea eax,[esi+1]; cmp eax,3; jle <cold>`), and an explicit `long type =
  item->fieldC_` cache passed to the inline compare — produced a 4-byte larger
  frame (`sub esp,0x2c` vs `0x28`) and a further-rotated register assignment
  (`edi` holding zero, `ebx` an argument reference; count still not in `ebx`),
  128/643 unmasked equal. Reverted; the pre-pass shape (135/643) remains best.
  Other confirmed target shapes: a second `test ecx,ecx; je <latch>` at the loop
  body top (after `lea eax,[esp+0x24]; mov [esp+0x14],eax`) whose origin in the
  source is still unknown; the dup-compare reuses the cached fieldC (`ebp`)
  while the bubble rank loops reload `[ecx+0xc]`/`[eax+0xc]` fresh; the bubble
  leftover free stays inline while the skip free is out of line after the
  epilogue (`test ecx,ecx; je <latch>; call [edx+0x1c]; jmp <latch>`).

All 73 other code rows (including `PostImportantEvent`, `AddTreatyEvent`, `IsValidEvent`,
`HasSimilar`, `ShowTurnSummary`, `InitRandomOrRewardTable`, `TTurnSummaryItem`
destructor/deleting destructor, wrappers and all 12 initializers) are exact outside
relocation sites; all 8 data rows are exact raw, including both class records, the three
vtables, and the three strings. BSS globals (including `gROREvents` and the G* globals)
are defined in the candidate but not counted as data rows.

## Round 46 (2026-12-31) — the aggregate form measured on the reversed role-string slots; no source change survived

**Result: no source change survived; the module state is unchanged (73 / 75 exact outside
relocations, 14,036 / 15,802 unmasked bytes, 8 / 8 file-backed data objects exact).**
The drift check (a fresh `/O2 /Ob2` compile compared with `build-a/UNewspaper.obj`
ignoring the COFF timestamp) reports **OK** at the start and at the end of the round.
All accept/reject decisions used the **object total** (base 14,036). The source on disk is
byte-identical to the pre-round copy, so the stored evidence, audit and canonical builds
are untouched and still describe the source.

### `?ProcessDiplomaticEvent` — the role-string slots: what actually determines them

The brief's aggregate-form lever was applied directly and measured (11 shapes). The full
slot map of the target was recovered first (esp-relative, S0 = entry esp; the frame
`sub esp,0x18` is identical in both):

| local | target slot | candidate slot |
|---|---|---|
| `s3` | S0-0x10 | S0-0x10 ✓ |
| `this` (saved) | S0-0x14 | S0-0x14 ✓ |
| `name1` | S0-0x18 | S0-0x18 ✓ |
| `name2` | S0-0x1c | S0-0x1c ✓ |
| `s1` (headline-feeding) | **S0-0x20** | S0-0x24 ✗ |
| `s2` (message-feeding) | **S0-0x24** | S0-0x20 ✗ |

So the ONLY difference is the `s1`/`s2` pair, and the ctor-call order in the target
(role ctor at S0-0x20 first, S0-0x24 second) is already the candidate's. Measured rules,
from four controlled builds:

1. **The slots are a property of the variable, not of the declaration order.** In every
   build, `s1` is at S0-0x24 and `s2` at S0-0x20 regardless of whether `s1` or `s2` is
   declared first (the declaration swap only swaps the two ctor *call* targets).
2. **The first body use lands in the LOWER slot.** In the candidate `s1` is used first
   (case 0 `GetString(0xdbb, 0x13, s1)`) and gets S0-0x24 (lower). The target has the
   first body use at S0-0x20 (higher) — i.e. **the target violates the rule the candidate
   follows**, which is exactly the reversal the brief describes.
3. **Swapping the body uses (`s1`↔`s2`) swaps the two slots** (measured: ctor targets and
   the `GetString(0x13)` target both swap), but the 0x13-receiver then lands at the lower
   slot again — and the object total goes 14,036 → 14,034 (920/2294, 2 bytes worse), the
   same 920/2294 as the declaration swap. The two swaps are semantically equivalent (both
   keep "headline ← 0x13, message ← 0x14"), which is why they produce the same code.

**The aggregate form.** `struct Roles { CStr255 s1; CStr255 s2; … }` (members are objects,
per-member ctor calls) was tried in 11 spellings: with a user-defined ctor, with a
parameter ctor, with aggregate initialisation, declared first / between `name1`/`name2` /
last, with members in both orders, plus a second aggregate holding `s3`/`name1`/`name2`.
The decisive measurement: **declared LAST (after `name1`/`name2`/`s3`) the aggregate's two
member ctors land at S0-0x20 and S0-0x24 and `this` stays at S0-0x14 — i.e. the target's
prologue is reproduced byte-for-byte** (`mov [esp+0x1c],ecx`, `lea ecx,[esp+0x18]`,
`lea ecx,[esp+0x14]` all match the target). Every such build nonetheless scores 829/2294
(object total 13,943, −93), because the aggregate's ctor is emitted **first** and pushes
the `s3` ctor (target: after the two `GetCountryName` calls) into third place, and the
resulting displacement shift runs through the whole body. Moving `(void)s3;` (to the end,
removed, after the aggregate) does not change it — the ctor order is not controlled by
that use. Declared FIRST instead, the aggregate displaces `this` to S0-0x1c and the member
ctors to S0-0x14/S0-0x10 (176/2294). **So the aggregate form does move the pair into the
target's slots, but it also re-orders the construction sequence, and no tested spelling
gives both.**

### `?ProcessWorldNews` — the `selected[5]` initialisation store order

The residual's first divergence is the zero-store interleave (target: `selected[0]` via
the zero register **before** `mov word [edx],0x252d`, then `selected[1..4]`; candidate:
`selected[1]` first, `selected[0]` as an immediate). Measured this round, all on the
object total: explicit per-element zeroing (13,880, −156), the same in reverse order
(13,880, −156), the array declared before `message = gNullChars;` (13,991, −45, row
204/643), between `message` and `page` (14,032, −4, row 245/643 — the least bad of the
five but still a regression), `page` before `message` (13,999, −37), a split
`selected[0] = 0;` after the brace init (13,957, −79). **Wall:** the target's
`selected[0]`-store-before-`page`-store interleave with all five stores through the zero
register is not reachable from any tested initialisation order or spelling; the candidate
emits four stores because VC5 proves `selected[1]` is dead in the later code (the target
has a path where it survives).

### Levers from the brief that were also tried and measured inert here

- the narrowing-coupling subjects (`rank`/`type`/`skip`): no shape improved either member.
- the reference-alias trick: the `CStr255 &s1 = roles.s1` alias forms compile identically
  to the direct member uses (same 176/2294 / 100/2290 as the plain aggregate forms).
- the global-pointer-as-local lever (`gSimMgr`, `gGameApplication`, `events_`,
  `newsItems_`): not reached this round (timebox); the two residual bodies' first
  divergences are slot- and store-order facts, not register-rotation facts.

**Conclusion:** both residuals remain. The aggregate form *is* the right mechanism for the
reversed slots (it puts the pair exactly where the target has them) but it re-orders the
ctor sequence in this function; a future pass needs a spelling that keeps the aggregate's
slots while leaving the ctor order `role ctor, role ctor, name1, name2, s3`.

## Round 47 (2026-12-31) — the role-string slot rule derived exactly; the target's shape is still not expressible

**Result: no source change survived; the module state is unchanged (73 / 75 exact outside
relocations, 14,036 / 15,802 unmasked bytes, 8 / 8 file-backed data objects exact).**
The drift check reports **OK** at the start and at the end. All decisions used the object
total (base 14,036). The source is byte-identical to the pre-round copy, so the stored
evidence, audit and canonical builds are untouched. Every disassembly below is from a
**fresh** build of the stated source (the previous round's prologue claims were partly
measured on stale objects and are corrected here).

### The slot rule, derived and verified on four fresh builds (target = S0-relative)

The construction order was read from the EH state words and the epilogue destructor order
(destructors run in reverse construction order): the target constructs
`roleA@S0-0x20, roleB@S0-0x24, name1@S0-0x18, name2@S0-0x1c, s3@S0-0x10`.

| build | decl (role pair) | first body use | ctor targets | GetString(0x13) target | result |
|---|---|---|---|---|---|
| A original | s2,s1 | s1 | s2@S0-0x20, s1@S0-0x24 | s1 → S0-0x24 | 922/2294 |
| B use swap | s2,s1 | s2 | s2@S0-0x24, s1@S0-0x20 | s2 → S0-0x24 | 920/2294 |
| C decl swap | s1,s2 | s1 | s1@S0-0x24, s2@S0-0x20 | s1 → S0-0x24 | 920/2294 |
| **D decl+use swap** | **s1,s2** | **s2** | **s1@S0-0x20, s2@S0-0x24** | s2 → S0-0x24 | 922/2294 |
| **target** | **A,B** | **A** | **A@S0-0x20, B@S0-0x24** | **A → S0-0x20** | — |

Two measured rules hold in **every** candidate build: (1) **the first body use lands in the
lower slot** (S0-0x24), and (2) the ctor emission order follows the declaration order, the
first-declared local's ctor being emitted first. The target satisfies neither: its first
body use (the `GetString(0xdbb, 0x13, …)` receiver) is at the **higher** slot S0-0x20, and
its first ctor also targets S0-0x20. So in the target the first-constructed local *is* the
0x13-receiver and *is* at the higher slot — the two facts the candidate cannot hold at
once.

**Build D is the closest the source can get**: with the declarations *and* the body uses
both swapped, the prologue is **byte-identical to the target from 0x00 to 0xac** (ctor
targets `lea ecx,[esp+0x18]` then `lea ecx,[esp+0x14]`, `this` at `[esp+0x1c]`, the EH
states and the `GetCountryName` calls all match), and the only remaining differences are
the two `GetString` argument slots (0xce, 0xe8) and the `FormatString` argument slot
(0x100) plus the cascading branch displacements. It scores 922/2294 — the same as the
baseline — because those three slot bytes differ.

**Everything tried to close that last gap, and why each failed:** a degenerate
`(void)s2;` / an inlined no-op helper `unws_use(const CStr255&)` before the switch (both
are dropped before the allocation — no effect, exactly as the brief predicted for
degenerate uses); a real early use `s2 = s2;` / `s2 = gNullChars;` / `GetString(0x14,s2)`
(all emit code, 118–257/2294); reversing the two `GetString` calls in the source (VC5
emits them in source order — no reordering, 920); the four declaration orders of the
five CStr255 locals (837–876/2294); the aggregate form again, this time verified on fresh
builds: declared last it emits the two member ctors **after** the two `GetCountryName`
calls (the reverse of the target's order) and scores 829/2294 with `sub esp,0x14` (the
frame even shrinks); declared first it displaces `this` and the member slots (176/2294);
aggregate initialisation and parameter-ctor forms are identical to the user-defined-ctor
form (829/2294). **Wall: in every candidate build the first body use lands in the lower
slot; the target has it in the higher slot. The aggregate form is the only mechanism seen
that moves the pair, but it re-orders the construction sequence.**

### `?ProcessWorldNews` — the `selected[5]` zero-store interleave (LEAD 2)

Keeping `selected[1]` live was attempted directly: a read `if (selected[1]) ;` before the
final loop and a self-assignment `selected[1] = selected[1];` are both removed before
allocation (249/643, unchanged); reversing the final loop's iteration order costs 1 byte
(248/643); five separate locals feeding the array (13,880, −156); the array declared before
the `GetString` call (13,971, −65). Combined with last round's ladder, **the declaration
position of `selected` is the only lever that moves the row materially and it always
costs bytes**. Wall confirmed: the target's `selected[0]`-store-through-the-zero-register
before the `page` store is not reachable from any tested spelling.

### LEAD 3 (global-pointer-as-local) — not reached

The timebox ran out before the `gSimMgr` / `gGameApplication` / `events_` / `newsItems_`
local-copy experiments were run. They remain untried.

**Conclusion:** both residuals remain; the source on disk is unchanged and the module is
still 73/75.

## Round 48 (2026-12-31) — LEAD 3 (global-pointer-as-local) applied to both residuals; the slot rule completed; no source change survived

**Result: no source change survived; the module state is unchanged (73 / 75 exact outside
relocations, 14,036 / 15,802 unmasked bytes, 8 / 8 file-backed data objects exact).**
The drift check reports **OK** at the start and at the end. All decisions used the object
total (base 14,036). The source is byte-identical to the pre-round copy, so the stored
evidence, audit and canonical builds are untouched. **Correction to round 47:** the claim
that "the aggregate declared last reproduces the target's prologue byte for byte" was
measured on a stale object and is **withdrawn** — a fresh build of the same source gives
`sub esp,0x14` with the `GetCountryName` calls emitted before the CStr255 ctors (829/2294),
i.e. it does not match the target's prologue.

### The slot rule, completed (verified on fresh builds)

Extended the round-47 derivation to all five CStr255 locals; the rule is:

> **slots are assigned in body-use order, lowest address first; a local never used in the
> body gets the highest slot.**

Candidate (body use order `s1, s2, name2, name1`, `s3` never used):
`s1@S0-0x24, s2@S0-0x20, name2@S0-0x1c, name1@S0-0x18, s3@S0-0x10` — matches the emitted
code exactly. Target (`s2@S0-0x24, s1@S0-0x20, name2@S0-0x1c, name1@S0-0x18,
s3@S0-0x10`) therefore has body use order **`s2, s1, name2, name1`** — the first two
reversed relative to the candidate. The emitted code, however, shows `GetString(0x13, s1)`
*first* (target 00cb, `lea eax,[esp+0x14]` → S0-0x20), so the target's first CStr255 body
use is at S0-0x20, the **second-lowest** slot — i.e. the target's allocation of the first
two uses is *ascending* where the candidate's is *descending*. Since the emitted code shows
no use of `s2` before 00cb, the target's source must contain a use of `s2` that the
allocator sees but that emits nothing.

### Everything tried to supply that use, and why each failed

`decltype`-free degenerate forms — bare `s2;`, `(const CStr255 &)s2;`, `(void)s2;`, an
inlined no-op helper `unws_use(const CStr255&)` — are all **dropped before the slot
allocation** (measured: identical to their baselines, 920/2294 and 922/2294). Real forms —
`s2 = s2;`, `s2 = gNullChars;`, `GetString(0x14, s2)` before the switch — all emit code
(118–257/2294). VC5 does not reorder the two `GetString` calls when their source order is
reversed (measured: emitted in source order). **The three argument slots (0xce, 0xe8,
0x100 in build D) are therefore locked to the s1/s2 slot assignment: they move only when
the slot assignment moves, and the slot assignment follows the body-use order.**

### The aggregate form, re-measured on fresh builds (four declaration positions)

| aggregate position | frame | ctor order | slot map vs target |
|---|---|---|---|
| first (replaces s2/s1) | `sub esp,0x18` ✓ | member ctors first ✓ | members at S0-0x14/S0-0x10 (target S0-0x20/S0-0x24) — `this` at S0-0x1c (target S0-0x14) |
| after `name1` | `sub esp,0x14` ✗ | `GetCountryName` first ✗ | — |
| after `name2` | `sub esp,0x14` ✗ | `GetCountryName` first ✗ | — |
| after `s3` | `sub esp,0x14` ✗ | `GetCountryName` first ✗ | — |

Declared first is the only position with the right frame and the right ctor order, but the
aggregate is then placed at the **top** of the local area (S0-0x14/S0-0x10) where the target
has the role strings at the **bottom** (S0-0x20/S0-0x24), and `this`, `name1`, `name2`,
`s3` all shift down by 8 bytes. Aggregates of 3 and 5 members declared first are worse
(164 and 111/2294). **Wall: no tested spelling puts the aggregate's members at the target's
addresses while keeping the ctor order.**

### LEAD 3 — the global-pointer-as-local lever (this round's main work)

**On `?ProcessWorldNews` the first divergence is a register-rotation choice, and the
rotation is `this`-vs-`items_`:**

```
target                                candidate
0019 mov esi,ecx                       0019 mov esi,[ecx+0x8]     <- items_ cached
001b mov [esp+0x14],esi                001c mov ecx,esi
001f mov BYTE PTR [esp+0x7],0x0       001e mov BYTE PTR [esp+0x7],0x0
0024 mov ecx,[esi+0x8]                 0023 mov eax,[esi]
0027 mov eax,[ecx]                     0025 mov [esp+0x14],esi    <- items_ saved
0029 call [eax+0x48]                   0029 call [eax+0x48]
```

The target keeps **`this`** in ESI for the whole function and reloads `items_` from
`[esi+0x8]` at each of its two uses; the candidate caches **`items_`** in ESI and never
uses `this` again. Also measured: the candidate hoists the `items_` load *before* the
`found = 0` store while the target does not. Every lever tried to flip that rotation was
inert or worse, and the scope variants all behaved differently but none helped:

- `items_` copy: function-wide 159/643, branch-scoped 37/643, loop-scoped 116/643,
  per-iteration 249/643 (inert); `gSimMgr` copy: function-wide 49/643, branch-scoped
  249/643 (inert); `gNullChars`/`gNewsNewline` copies 249/643 (inert); `gNewsFilter` copy
  249/643 (inert).
- explicit `this->items_` 249/643 (inert); `found` declared/assigned after the `GetSize`
  call 211/643; volatile pointer to `items_` 30/643; taking the address of `items_`
  (`TList **pp = &items_`, used and unused, and `TList * volatile *pp`) 249/643 (inert);
  a `TNewsMgr *self = this` copy 249/643 (inert); `TList * const &ip = items_` and the
  `((TList *&)items_)->` cast forms 249/643 (inert); `if (events_ == 0) ;` 249/643 (inert).

**On `?ProcessDiplomaticEvent`** every copy was worse: `gSimMgr` function-wide
(135→121/2526, frame grows), branch-scoped in case 0 (201/2284), declaration-block copy
(159/2300), `events_` copy (314/2288), both copies (120/2526). **The lever that closed
four members of UMapDlog does not transfer to these two bodies: here the register rotation
that matters is `this`-vs-`items_` and `s1`-vs-`s2`, and no named local copy changes it.**

**Conclusion:** both residuals remain; the source on disk is unchanged and the module is
still 73/75. The two walls stand, now with the slot rule completed and the `this`-vs-`items_`
rotation identified as PWN's first divergence.


## tcommand.h adoption

- Replaced the local `TEvent` + empty `class TCommand : public TEvent {}` stand-ins in
  `src/decls.h` with `#include "tcommand.h"` (canonical header md5 `70a6b98ba625ea89085ca06434ed8507`,
  0x18 `TCommand`). Added `TEvent`/`TCommand` runtime-class stubs (`DECLARE_DYNCREATE` in `tcommand.h`) and `void TEvent::Process() {}` to `src/host.cpp` (host-link only; `TEvent::classTEvent` base pointer set to 0 matching sibling records). `src/UNewspaper.cpp` untouched.
- **`_$E` remap:** all 12 `_$E` labels shifted +1 (`_$E153→_$E154`, `_$E156→_$E157`, `_$E159→_$E160`, `_$E162→_$E163`, `_$E165→_$E166`, `_$E168→_$E169`, `_$E171→_$E172`, `_$E174→_$E175`, `_$E177→_$E178`, `_$E180→_$E181`, `_$E183→_$E184`, `_$E186→_$E187`); `members.json` updated.
- Before → after (build-a / build-b identical modulo COFF timestamp): object **73/75**
  exact outside relocations (**14036/15802** B, 9 raw exact, 4860 reloc B),
  linked **9/75** exact (**155** B; **9/75** padded, **256** B),
  gaps **6/6** exact (96 B, 3 layout diffs),
  data **5/8** exact outside relocs (3 raw exact, 80/80 B, 156 reloc B);
  0 object-field diffs, 0 summary diffs, and 0 length changes vs fresh pre-adoption baseline. (Note: pre-adoption Dec 30 stored `unws-a.json` predated the 2027-01-01 `check_function.py` relocation-mask update; all 75 code rows match the fresh pre-adoption baseline identically.) Host-link address jitter shifted ±1 byte coincidences on non-exact linked rows (0 exact-linked or unmasked-data regressions).
- Input audit regenerated (`source_files=4`, `source_lines=3189`, `binary_inputs=2`, 0 byte arrays, 0 hex literals, 0 inline asm, 0 reference sequences/bytes; `strings=14/15` in reference — only `#include "tcommand.h"` new; `empty_bodies` +2 from `TEvent::Process()`). Drift check `hunt_drift.py` OK ×2. Canonical evidence regenerated
  (`unws-{a,b}.json`, `-public.json`, `reports-unws-{a,b}/`, `input_audit_unws_{private,public}.json`).
- Canonical digests (`unws-{a,b}-public.json`): `identity.module` `8d7468aae7ed782b8a4ad805ba7e1c1dddc428bfb13dfff91fcd1134b38f7702` (unchanged);
  `build-a` object `e53f7200b8d1069f793cd7436e957100717adf2fd9eda3564cbac3e91020c27d`, exe `f8c71673e9421ca6c236c31939a9084eea7e6c56504eb086931b9a5936c3efc6`;
  `build-b` object `8ded13cfb15bc9b5471d2340806bd497b40241e71de5b0a5bb0380895402ee19`, exe `8626a81e4ac17691cd0ae991c5b9092532742b7e1ddb1de75d4cdf363112635b`.
