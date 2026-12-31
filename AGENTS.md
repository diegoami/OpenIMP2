# AGENTS.md — OpenIMP2 (Imperialism II byte-exact C++ reconstruction)

**This file is the project's standing policy. A session that opens this repo MUST read it before starting any lane, and MUST obey it even where a generic instruction or a tool's own ranking suggests otherwise.**

## 1. Approved models — this list is closed

**ONLY these two models may be used for subagents on this project:**

| provider | model id (subagent `model:` parameter) |
|---|---|
| zai (Z.AI Coding Plan) | `zai-coding-plan/glm-5.3-flash` |
| minimax (MiniMax Token Plan) | `minimax/MiniMax-M3.1-Flash` |

**NEVER use, on this project, without the owner's explicit green light for this project specifically:**

- **`opencode_go/*` — INCLUDING `kimi-k3.1-pro` AND `mimo-v2.6-pro`.** The owner has never approved this provider here. It was used on this project in error (by a session that followed a tool's ranking) and it burned a 7-day pool to 100 % and killed several lanes mid-round. **Do not use it again.**
- **Any DeepSeek model** (`deepseek-v4.1-flash`, `deepseek-v4-pro`, …) — blacklisted outright by the owner.
- **OpenRouter credit** — prepaid, must not be spent.
- **Claude** (`opus`, `sonnet`, `claude-agent/*`) — requires the owner's explicit approval for this project.
- `minimax/MiniMax-M4`, `zai/glm-5.3`, `zai/glm-5.4`, `openai/*` — not approved here; ask first.

**⇒ A TOOL'S RANKING IS NOT AN APPROVAL.** `quota-tracker`'s `/recommend` endpoint ranks by forecast, not by remaining capacity, and it will happily name a provider the owner has refused. **Read the owner's list above; never take the model from `/recommend`.** If the approved pools are exhausted, **STOP and report it to the owner** — do not substitute another provider.

## 2. Concurrency and cost

- **At most 4 subagents at once, and at most 2 per provider pool.** The 5-hour pools are small; six parallel lanes on one pool exhausts it in under an hour and the lanes die mid-round, leaving half-edited sources.
- **Do not resume a lane that is already running.** A session that reports "completed" is finished; start a new round only with a specific target.
- **Default effort.** Do not raise the effort variant unless the round is genuinely hard — high effort on every call is the single largest multiplier on the bill.
- **Check `curl -s localhost:8765/quota/<provider>` before launching** and read `headroom_pct` and `runs_out_in`, not the ranking.
- **Prefer a module ONE member from complete** (`mapio` 10/11, `ucityviews` 13/14, `umpv` 31/32, `incv` 67/69) over one with dozens of members open: one member = one ledger revision.
- **A lane that meets a documented wall reports the wall and stops.** It does not keep grinding a member no source spelling reaches.

## 3. Module ownership

Two sessions may work this repo. **The owner's other session owns these modules — do not touch them:** `unewspaper`, `udiplomacymgr`, `utechviews`, `uscrollview`, `umapdlog`.

**Never two lanes on one module**, in any session. Before touching a module, check the file timestamps in `.local/m5/modules/<dir>/src/` for recent foreign edits; if another lane has touched it in the last few hours, leave it alone.

## 4. What a lane may and may not do

**May:** edit its own module's `src/`, rebuild its own `build-a/`/`build-b/`, regenerate its own evidence, write to its own `RESULT.md`, and use `/tmp/opencode/` for scratch (lane-specific script names, e.g. `probe_<pfx>_*`).

**May not:** touch git, the public docs (`README.md`, `docs/`), the ledger (`.local/m5/ledger_build.py`, `.local/m5/rt_inventory.py`), or any shared tool under `tools/`. **If a lane finds a tool bug it REPORTS it — the main session fixes the tool.**

**Pure C++ only** in candidate sources: no inline asm, no `_emit`, no byte arrays, no hex escapes, no copied reference bytes, no number arrays. Multi-character constants are honest spellings. Never regress a currently-exact member.

## 5. The measurement rules (the three numbers)

Judge every accepted change by **three numbers**, never by one:

1. the **OBJECT TOTAL** (absolute),
2. the **EXACT-MEMBER COUNT** (absolute),
3. the **member's own window** (equal_unmasked_bytes / first_difference / differing_bytes),

plus **whether the member's LENGTH changed** — compare the BUILT length against the target's (the score's length column is the unmasked length and hides it). A length-changing variant that improves a member's window while the total falls is **NEUTRAL-PENDING**, not a rejection.

**The byte score is a PROXY, not the goal.** An out-of-bounds write once scored better than the correct code, and a function that does nothing once scored better than the faithful one. **⇒ When the target's semantics are KNOWN, the semantics win over the proxy** — ship the correct spelling and report the byte cost. **⇒ When they are not known, DO NOT SHIP A GUESS** — establish them first (the semantic audit: initial value of every accumulator, each loop's trip count and start, each branch's condition and polarity, the width of every operand and store, the order of side effects, every early exit) and record the verdict (CLEARED / FIXED / still-a-guess) in the module's `RESULT.md`.

**⇒ THE TARGET'S DISASSEMBLY IS THE GROUND TRUTH FOR BEHAVIOUR.**

## 6. Integrity

- The drift check is `python3 /tmp/opencode/hunt_drift.py .local/m5/modules/<dir> <Obj>.obj <tag>` and it compares the **CODE SECTIONS only** — **"OK (code identical; N non-code bytes differ)" IS A PASS.** A whole-file object comparison flags non-code differences (debug frame records, symbol table, local names) and is not a gate.
- **Always pass the canonical flags** `/O2 /Ob2` — a plain `./compile.sh <tag>` emits a frame pointer and changes every member.
- **Check the source hash before AND after every build, and refuse on a mismatch.** The staging copy is not atomic; a build racing an edit sees a mixed source.
- Run the drift check at the start, after **every** revert, and twice at the end. Snapshot before every edit; restore the snapshot **before** compiling.
- **A module that reaches 100 % exact is REPORTED, not integrated.** The main session integrates it (ledger revision).

## 7. Where the state lives

- `.local/SESSION.md` — the private wave log; its last entries are the handoffs and the newest findings. **Read the last section before starting a lane.**
- `.local/m5/modules/<dir>/RESULT.md` — that module's rounds, mechanisms, walls and negative results.
- `.local/evidence/modules/<pfx>-{a,b}.json` — the canonical evidence.
- `tools/module_evidence.py`, `tools/call_targets.py` (`--entry` in **HEX**, and pass `--members`), `tools/input_audit.py`, `tools/audit_tracked.py`, `tools/build_report.py`, `tools/reconcile.py`.
- The ledger is at `m5-mod47`. A new revision is `m5-mod48` (see the cycle in the last `SESSION.md` entry).

**Prefix map (the evidence prefix abbreviates the CLASS, not the directory):** `ucty`→ucity · `ucgr`→ucontrolgroup · `ucdl`→ucitydialogs · `dcdl`→deconsoledlg · `usim`→usimmgr · `ucb`→ucompiledbitmap · `ucityviews`→ucityviews · `umpv`→umultiplayerviews · `uvmg`→uviewmgr · `utrd`→utrademgr · `umin`→uminister · `ucmn`→ucountrymission · `ustatusviews`→ustatusviews · `incv`→includeview · `mapio`→mapio · `umsn`→umission · `utxc`→utextclasses · `unws`→unewspaper · `uscr`→uscrollview · `uocn`→uocean · `ubrv`→ubattlereportviews · `udip`→udiplomacymgr.
