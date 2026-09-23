# D26-05 — How `run_id` is derived

**What this record is.** The committed ruling record for Phase 26's one blocking decision
checkpoint (plan `26-01`, Task 1). It carries the question as asked, the options as offered, and
the developer's ruling verbatim. Nothing else.

**Only the orchestrator writes a ruling field, and only verbatim.** This record was written by the
orchestrator from its **own** `AskUserQuestion` result in the main session. The ruling was **not**
relayed through a subagent, and no subagent was asked to record it. An agent may prepare a
recommendation; it may not rule, and it may not record a ruling that was not given
(CLAUDE.md § Human checkpoints). This gate was never auto-approvable, regardless of
`workflow.auto_advance`.

---

## The conflict this settles

Three locked artifacts could not all hold at once:

| Artifact | What it fixes |
|---|---|
| `schemas/demo1a_contract_defs.schema.json:124-128` | `run_id` matches `^RUN-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$`, `minLength` and `maxLength` both **29** — a timestamp component is structurally forced |
| `tests/fixtures/demo1a/contracts/assessment_package.valid.json:247-248` | the only committed well-formed example: `run_id: "RUN-20260917T000000Z-0a1b2c3d"` beside `started_at_utc: "2026-09-17T00:00:00Z"` — the same instant |
| **D3** (Phase 21, ruled 2026-09-17) | put `/run_manifest/run_id` on the volatile allowlist, and **declined** option A3, whose text was *"derive `run_id` from input digests and record no wall-clock times"* |
| **D26-04** (ruled 2026-09-23) | "Deterministic digest of inputs" — two runs over unchanged fixtures produce the **same** `run_id` |

Under the frozen 29-character pattern, D26-04 and a wall-clock timestamp component cannot both
hold unless the timestamp is itself derived from a non-clock input.

No test could settle this: both candidate answers produce a schema-valid package and a passing
determinism proof. It changes what the phase is **entitled to claim**, not whether it works.

---

## Question as asked

> Given the frozen `^RUN-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$` pattern, which component of `run_id`
> carries D26-04's "digest of inputs", and does `run_id` vary between two runs over unchanged
> fixtures?

## Options offered, in order

`A — Digest suffix, clock prefix` · `B — Fully deterministic run_id` · `C — Something else`

## Developer Ruling

**Option selected (verbatim):** "A — Digest suffix, clock prefix"

**Free-text notes (verbatim):** none

**Date:** 2026-09-23

**Provenance:** Asked by the orchestrator's own `AskUserQuestion` in the main session on
2026-09-23; **not relayed through any subagent**. The orchestrator independently reproduced the
schema pattern and fixture values above before putting the question, rather than relaying the
planner's account of them.

---

## What the ruling means, stated so no later reader has to infer it

`run_id` = `RUN-` + `started_at_utc` compacted to `YYYYMMDDTHHMMSSZ` + `-` + the first 8 lowercase
hex characters of a sha256 over the run's inputs (target contract digest, EMS pin, profile digest,
evidence record digests).

- D26-04's "digest of inputs" lives in the **8-hex component**, which is what identifies *what was
  run*.
- The **timestamp component is a real clock read**, and means what a reader would take it to mean.
- D3's allowlist entry for `/run_manifest/run_id` stays **genuinely non-vacuous** rather than
  decorative.

### The consequence this ruling accepts, recorded rather than glossed

D26-04's sentence — "two runs over unchanged fixtures produce the same `run_id`" — now holds
**only for two runs that start within the same clock second**. That is the accepted cost of option
A, and it was stated in the option text the developer selected.

It follows that PACKAGE-03's byte-identity proof must continue to **strip** `/run_manifest/run_id`
via D3's allowlist rather than assert its equality. Any later plan tempted to assert a reproduced
`run_id` directly must re-read this record first: under this ruling that assertion is only
conditionally true, and a test asserting it would be flaky by construction rather than wrong-headed
— which is harder to diagnose.

### Scope limit

This ruling covers **only** how `run_id` is derived. It does not restate, reopen or extend D3,
D7 or D26-01..04, and it is not a ruling on anything else in Phase 26. A partial ruling closes only
the part ruled on (CLAUDE.md § Human checkpoints).

---

*Phase: 26-assessment-package-orchestration-entry-point*
*Plan: 26-01, Task 1 (checkpoint:decision, gate="blocking") — PERFORMED*
