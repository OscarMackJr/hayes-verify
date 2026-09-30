# Phase 31: One Run -- Go/No-Go Checkpoint & The Authorized Run - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md; this log preserves the alternatives considered.

**Date:** 2026-09-30
**Phase:** 31-one-run-go-no-go-checkpoint-the-authorized-run

**Relay path.** Every question was asked by the orchestrator's own AskUserQuestion in the main session. Every
selection below is quoted verbatim as that tool returned it, and no subagent sat between any question and its
answer. Options marked "(Recommended)" were the orchestrator's recommendations; selecting one is the
developer's ruling.

**Not asked, by the roadmap's open fork:** what counts as "started". It is reserved for the go/no-go
checkpoint.

---

## Areas selected

**Question:** "Which areas do you want to discuss for Phase 31 (One Run: Go/No-Go & the Authorized Run)?
Anything you don't pick, the planner decides and records as its own decision." (multi-select)

**Offered:** Consumption record; Run command & outputs; Real repo id wiring; How far unattended.

**Selected, verbatim:** "Consumption record, Run command & outputs, Real repo id wiring, How far unattended"

## Consumption record

**Question:** "Where should the dated consumption record for the one run live?"

| Option | Description |
|---|---|
| Committed .planning file (Recommended) | e.g. .planning/v4.1-DEMO1B-CONSUMPTION.json, written by the run the instant live acquisition starts. Once committed, it is durable and auditable, and a second start is refused because the file exists. The run writes it; I commit it after, by hand. |
| Gitignored, under evidence/ | Written beside the package under evidence/demo1a_runs/. It is never committed, so a fresh clone or a deleted evidence/ loses the refusal. |
| Both | The run writes it under evidence/, and a copy is committed to .planning afterwards. A second start is refused if either exists. |

**Selected, verbatim:** "Committed .planning file (Recommended)"

**Question:** "How should the run know v4.1 has closed, so any start after that is refused?"

| Option | Description |
|---|---|
| Pinned expiry marker (Recommended) | The code refuses when a committed closed-milestone marker exists (e.g. the v4.1 milestone-audit file or a closing record the close writes). A named test plants the marker and asserts the refusal. No clock, no network. |
| Local git tag v4.1 | Refuse if a v4.1 tag exists. Your precedent is a local tag at each close (v4.0 = 29283bc2a0), but tags are easy to leave out or move. |
| A date | Refuse after a calendar date you type in. Simple, but it's a clock, not the milestone, which your expiry ruling named. |

**Selected, verbatim:** "Pinned expiry marker (Recommended)"

## Run command & outputs

**Question:** "What should the one run's command look like?"

| Option | Description |
|---|---|
| New demo1b entry module (Recommended) | `./.venv/Scripts/python.exe -m hayes_verify.demo1b_run` with no arguments. Everything is pinned in code: target, SHA, id, profile, run directory. It reads the token from the one env var the transport names. It is a new module, pre-registered for SEC-23-01 (D30-06 pattern). It prints the exit code, the package path and sha256, and the consumption record path. |
| Script with arguments | The same, but with the run directory and similar settings as flags. More flexible, but more ways to mistype a run that can only happen once. |

**Selected, verbatim:** "New demo1b entry module (Recommended)"

## Real repo id wiring

**Question:** "Where should the real repository id 1147623580 live in the code?"

| Option | Description |
|---|---|
| Pinned constant + test (Recommended) | A module constant in the run entry module, with a test pinning it to the value in .planning/v4.1-RISKMVP-REPOSITORY-ID.md. The preflight builds its registration from that constant, and its recorded responses are rebuilt around 1147623580, so the preflight checks exactly what the live run checks. Phase 30's tests keep 999999999. |
| Read from the .planning file | The run parses the id out of the recorded markdown at start. That's a single source, but it puts a parser of a planning document on the run's critical path. |

**Selected, verbatim:** "Pinned constant + test (Recommended)"

## Preflight

**Question:** "How should the network-free preflight be run, so its result can go in the go/no-go packet?"

| Option | Description |
|---|---|
| Named test, run by me (Recommended) | A pytest test drives the real entry path over recorded responses, rebuilt around id 1147623580, with the netblock on. It asserts that no consumption record is written and exit 0 with 21 UNSUPPORTED. I run it and quote the output in the packet. The run command has no dry-run flag, so the only thing it ever does is the real run. |
| Also a --preflight flag | The same test, plus a `--preflight` mode on the run command that you could run yourself. Convenient, but it puts a second behaviour on a command that must only be run once for real. |

**Selected, verbatim:** "Named test, run by me (Recommended)"

## How far unattended

**Question:** "How far should Phase 31 run unattended?"

| Option | Description |
|---|---|
| Unattended to the gate (Recommended) | As D30-08: research, planning, execution, review/fix rounds, the preflight and writing the go/no-go packet all run without stopping. The stops are the blocking go/no-go checkpoint, plus any developer-ruling trigger: a forced assertion change, an off-limits file, an unlisted SEC-23-01 trip, a Critical loop, or an open threat row I can't close. After a 'go', you run the command; the record and package are then verified, and the phase closes. |
| Stop after planning | Stop after the plans pass the plan-checker, so you can review them before any code is written. |

**Selected, verbatim:** "Unattended to the gate (Recommended)"

## Claude's Discretion

- Exact names; the run-directory scheme; the consumption record's shape beyond its minimum; which file is the
  v4.1 close marker; how the "started" options are pre-built.

## Deferred Ideas

None.
