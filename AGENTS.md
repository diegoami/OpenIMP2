# AGENTS.md — OpenIMP2 (Imperialism II byte-exact C++ reconstruction)

**This file is the project's standing policy. A session that opens this repo MUST read it before starting any lane, and MUST obey it even where a generic instruction or a tool's own ranking suggests otherwise.**

## 1. Approved models — this list is closed

**ONLY this model may be used for subagents on this project** (the owner's decision of 2026-12-31, after the cost review):

| provider | model id (subagent `model:` parameter) |
|---|---|
| zai (Z.AI Coding Plan) | `zai-coding-plan/glm-5.3-flash` |

**NEVER use, on this project, without the owner's explicit green light for this project specifically:**

- **`opencode_go/*` — INCLUDING `kimi-k3.1-pro` AND `mimo-v2.6-pro`.** The owner has never approved this provider here. It was used on this project in error (by a session that followed a tool's ranking) and it burned a 7-day pool to 100 % and killed several lanes mid-round. **Do not use it again.**
- **Any DeepSeek model** (`deepseek-v4.1-flash`, `deepseek-v4-pro`, …) — blacklisted outright by the owner.
- **OpenRouter credit** — prepaid, must not be spent.
- **Claude** (`opus`, `sonnet`, `claude-agent/*`) — requires the owner's explicit approval for this project.
- **`minimax/MiniMax-M3.1-Flash` on the plain `minimax` provider** — see §2: the *provider* is what costs money, and this one is metered.
- `minimax/MiniMax-M4`, `zai/glm-5.3`, `zai/glm-5.4`, `openai/*` — not approved here; ask first.

**⇒ A TOOL'S RANKING IS NOT AN APPROVAL.** `quota-tracker`'s `/recommend` endpoint ranks by forecast, not by remaining capacity, and it will happily name a provider the owner has refused. **Read the owner's list above; never take the model from `/recommend`.** If the approved pool is exhausted, **STOP and report it to the owner** — do not substitute another provider.

**⇒ LIGHT MODELS ONLY (owner, 2026-12-31, this project):** every lane and subagent here runs a **light** model — `zai-coding-plan/glm-5.3-flash`. The heavy variant (`zai/glm-5.3`) stays unapproved even with a provider-level green light, and no other provider's heavy tier may substitute.

## 1a. What the 2026-12-31 cost review actually measured

The project's own sessions spent **$128.69 of real money** in 24 h (OpenCode's own cost accounting, both OpenIMP2 sessions). The attribution is the reason for the rules above and must not be re-derived by guessing:

| provider / model | calls | tokens | recorded cost | note |
|---|---|---|---|---|
| `opencode-go/kimi-k3.1-pro` | 1 333 | 373 M | **$84.32** | the heavy model; never approved here; it exhausted the 7-day pool and killed seven lanes mid-round |
| `minimax/MiniMax-M3.1-Flash` | 4 671 | 2.09 G | **$39.92** | the *same model* on the **metered** `minimax` provider ($0.15/M in, $0.6/M out) |
| `opencode-go/mimo-v2.6-pro` | 749 | 253 M | $1.69 | unapproved provider |
| `zai-coding-plan/glm-5.3-flash` | 6 713 | 1.97 G | **$0.00** | flat subscription — cost is plan quota, not money |
| `minimax-coding-plan/MiniMax-M3.1-Flash` | 683 | 240 M | $0.00 | flat subscription |

**⇒ TWO cost levers, and neither of them is "model tier":**

1. **THE PROVIDER, not the model.** `minimax/MiniMax-M3.1-Flash` and `minimax-coding-plan/MiniMax-M3.1-Flash` are the same model on different billing routes: the first is metered per token, the second is a flat subscription that records $0. The metered route cost $39.92 for 4 671 calls; the flat route cost $0.00 for 683 calls of the same model. **`zai-coding-plan/glm-5.3-flash` is a flat plan too — that is why it is the only approved route.**
2. **THE EFFORT VARIANT.** On `zai-coding-plan/glm-5.3-flash`, the `high` variant ran ~295 000 tokens per call against ~87 000 for the default — **3.4× the tokens per call**. 23 of 32 lanes were run at `high`. **Run the default variant.** The available variants are `low`, `high`, `max`; `high` and `max` are the expensive ones.

**⇒ The heavy-model question, answered with the measurement:** the biggest single line ($84.32) was `kimi-k3.1-pro`, used by the owner's *other* session because it followed `/recommend` — not because a lane needed a heavy model. The second biggest ($39.92) was a *flash* model on the metered route. Decompiling is mechanical, long-running work; it wants many cheap calls, not one expensive reasoning pass.

## 2. Concurrency and cost

- **At most 2 subagents at once**, and **at most 1 per provider pool** — the only approved pool is zai's. Six parallel lanes on one pool exhausts it in under an hour and the lanes die mid-round, leaving half-edited sources.
- **Default effort, never `high`/`max`** (see §1a: `high` costs 3.4× the tokens per call). A round that "needs" `high` is a round that was scoped wrong.
- **One module, one round, one report per lane.** No second round, no "one more experiment" — a lane that has not reported does not get more calls.
- **Check `curl -s localhost:8765/quota/zai` before launching** and read `headroom_pct`, `pace_pct` and `runs_out_in`, not a ranking.
- **Prefer a module ONE member from complete** over one with dozens of members open: one member = one ledger revision. **But read each module's `RESULT.md` first** — the four modules one member from complete (`mapio` 10/11, `ucityviews` 13/14, `umpv` 31/32, `incv` 67/69) all have a *documented wall*, so "one member away" is a measure of distance walked, not of work remaining.
- **A lane that meets a documented wall reports the wall and stops.** It does not keep grinding a member no source spelling reaches. Most rounds end this way, and that is a correct outcome, not a failure.
- **Never spend money to reach a module's 100 %**: `wam` (26/27) is one member short and its last member cannot be closed by any C++ source — the target's bytes were hand-patched.

## 3. Module ownership

~~Two sessions may work this repo.~~ **2026-12-31, owner: all other sessions are dead** — the former reservation of `unewspaper`, `udiplomacymgr`, `utechviews`, `uscrollview`, `umapdlog` is **lifted**; they are ordinary candidate modules again (`udiplomacymgr` has 33 open members, `uscrollview` 3, `unewspaper` 2). The anti-collision rule below still applies to every module, including these.

**Never two lanes on one module**, in any session. Before touching a module, check the file timestamps in `.local/m5/modules/<dir>/src/` for recent foreign edits; if another lane has touched it in the last few hours, leave it alone.

**⇒ Ask the owner before starting any lane at all.** On 2026-12-31 the owner stopped the project over the spend and asked for it to be rethought; a lane that starts itself is a lane that spends money nobody approved for that round. The two watchdog automations were **paused** for that reason — do not resume them without being asked.

## 4. What a lane may and may not do

**May:** edit its own module's `src/`, rebuild its own `build-a/`/`build-b/`, regenerate its own evidence, write to its own `RESULT.md`, and use `/tmp/opencode/` for scratch (lane-specific script names, e.g. `probe_<pfx>_*`).

**May not:** touch git, the public docs (`README.md`, `docs/`), the ledger (`.local/m5/ledger_build.py`, `.local/m5/rt_inventory.py`), or any shared tool under `tools/`. **If a lane finds a tool bug it REPORTS it — the main session fixes the tool.**

**Pure C++ only** in candidate sources: no inline asm, no `_emit`, no byte arrays, no hex escapes, no copied reference bytes, no number arrays. **One exception (owner ruling 2026-12-31, the ubrv merc height table): a decoded lookup table whose values were each read individually from the target's instructions may ship — the input audit's `number_arrays` flag then stands as the honest record. Wholesale transcribed blobs (hex escapes, byte arrays, bulk copies) remain forbidden.** Multi-character constants are honest spellings. Never regress a currently-exact member.

## 5. The measurement rules (the three numbers)

Judge every accepted change by **three numbers**, never by one:

1. the **OBJECT TOTAL** (absolute),
2. the **EXACT-MEMBER COUNT** (absolute),
3. the **member's own window** (equal_unmasked_bytes / first_difference / differing_bytes),

plus **whether the member's LENGTH changed** — compare the BUILT length against the target's (the score's length column is the unmasked length and hides it). A length-changing variant that improves a member's window while the total falls is **NEUTRAL-PENDING**, not a rejection. **Length-exact claims are judged on `built_stripped` vs `target_stripped` (or the object's symbol extent), never on `linked.report.built_length_available`, which was vacuous by construction until the 2027-01-01 tool fix (review finding F8).**

**The byte score is a PROXY, not the goal.** An out-of-bounds write once scored better than the correct code, and a function that does nothing once scored better than the faithful one. **⇒ When the target's semantics are KNOWN, the semantics win over the proxy** — ship the correct spelling and report the byte cost. **⇒ When they are not known, DO NOT SHIP A GUESS** — establish them first (the semantic audit: initial value of every accumulator, each loop's trip count and start, each branch's condition and polarity, the width of every operand and store, the order of side effects, every early exit) and record the verdict (CLEARED / FIXED / still-a-guess) in the module's `RESULT.md`.

**⇒ THE TARGET'S DISASSEMBLY IS THE GROUND TRUTH FOR BEHAVIOUR.**

## 6. Integrity

- The drift check is `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/<dir> <Obj>.obj <tag>` and it compares the **CODE SECTIONS only** — **"OK (code identical; N non-code bytes differ)" IS A PASS.** A whole-file object comparison flags non-code differences (debug frame records, symbol table, local names) and is not a gate. **Operational note (2026-12-31, ubrv lane): the script wipes the canonical build directory it compiles into — always give it a throwaway tag, never the canonical tag (`…-a`/`…-b`).**
- **Always pass the canonical flags** `/O2 /Ob2` — a plain `./compile.sh <tag>` emits a frame pointer and changes every member.
- **Check the source hash before AND after every build, and refuse on a mismatch.** The staging copy is not atomic; a build racing an edit sees a mixed source.
- Run the drift check at the start, after **every** revert, and twice at the end. Snapshot before every edit; restore the snapshot **before** compiling.
- **A module that reaches 100 % exact is REPORTED, not integrated.** The main session integrates it (ledger revision).

## 7. Where the state lives

- `.local/SESSION.md` — the private wave log; its last entries are the handoffs and the newest findings. **Read the last section before starting a lane.**
- `.local/m5/modules/<dir>/RESULT.md` — that module's rounds, mechanisms, walls and negative results. **A documented wall is a finished result — do not re-attempt it.**
- `.local/evidence/modules/<pfx>-{a,b}.json` — the canonical evidence.
- `tools/module_evidence.py`, `tools/call_targets.py` (`--entry` in **HEX**, and pass `--members`), `tools/input_audit.py`, `tools/audit_tracked.py`, `tools/build_report.py`, `tools/reconcile.py`.
- The ledger is at `m5-mod48`. A new revision is `m5-mod49` (see the cycle in the last `SESSION.md` entry).

**Prefix map (the evidence prefix abbreviates the CLASS, not the directory):** `ucty`→ucity · `ucgr`→ucontrolgroup · `ucdl`→ucitydialogs · `dcdl`→deconsoledlg · `usim`→usimmgr · `ucb`→ucompiledbitmap · `ucityviews`→ucityviews · `umpv`→umultiplayerviews · `uvmg`→uviewmgr · `utrd`→utrademgr · `umin`→uminister · `ucmn`→ucountrymission · `ustatusviews`→ustatusviews · `incv`→includeview · `mapio`→mapio · `umsn`→umission · `utxc`→utextclasses · `unws`→unewspaper · `uscr`→uscrollview · `uocn`→uocean · `ubrv`→ubattlereportviews · `udip`→udiplomacymgr.

## 8. What the 2026-12-31 review found about the work itself

Read this before spending anything on another round.

**The reconstruction is 3 011 of 3 282 code members exact; 271 members are open across 27 modules.** Forty-three of the forty-four ledger modules are complete; the forty-fourth (`McAppUI`) has 24 members still differing.

**⇒ The remaining work is mostly allocator archaeology, and its return is low.** A round on a member with a small residual buys tens of bytes, not a member. The four members closed on 2026-12-31 (`IncludeView ?OnMouseMove`, `UUnit ?GetAttackCost`, `McAppUI ?SetFrame`, `UCityViews ?StuffValues@TPlaceCityDialog`) took 24 hours, 11 267 calls and $128.69 of real money.

**⇒ Every module that is one member from complete has a documented wall** (`mapio` 10/11, `ucityviews` 13/14, `umpv` 31/32, `incv` 67/69). `wam` (26/27) cannot be finished by any C++ source: the target's bytes were hand-patched.

**⇒ Two mechanisms are worth reusing because they closed members** (both recorded in the relevant `RESULT.md`): the **reference-alias trick** (assignment through a reference hides field identity from VC 5.0's scheduler) and the **declaration/definition split** (a helper declared `extern` and defined in another TU makes the call a one-instruction `jmp` stub, which is how the target calls its helpers).

**⇒ Two rules were learned the hard way:** a byte score can be maximised by wrong code (an out-of-bounds write and a no-op function both once scored better than the faithful spelling) — **when the semantics are known, they win over the proxy**; and a lane that dies mid-round leaves half-edited sources — **snapshot before every edit and restore before compiling**.
