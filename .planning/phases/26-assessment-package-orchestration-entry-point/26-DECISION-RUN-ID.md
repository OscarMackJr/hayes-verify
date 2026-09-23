# D26-05 — How `run_id` is derived

**What this record is.** The committed ruling record for Phase 26's one blocking decision
checkpoint (plan `26-01`, Task 1 — `checkpoint:decision gate="blocking"`). It carries the question
as asked, the options as offered, and the developer's ruling verbatim. The ruling section and the
analysis section are kept separate and must stay separate.

**Only the orchestrator writes a ruling field, and only verbatim.** An agent may prepare a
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

Under the frozen 29-character pattern, D26-04 and a wall-clock timestamp component cannot both hold
unless the timestamp is itself derived from a non-clock input.

No test could settle this: both candidate answers produce a schema-valid package and a passing
determinism proof. It changes what the phase is **entitled to claim**, not whether it works.

---

## Question as put

> Given the frozen `^RUN-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$` pattern, which component of `run_id`
> carries D26-04's "digest of inputs", and does `run_id` vary between two runs over unchanged
> fixtures?

**Options offered, in order:** `A — Digest suffix, clock prefix` · `B — Fully deterministic run_id`
· `C — Something else`

## Developer ruling

**Date:** 2026-09-23

The developer's response, quoted verbatim, with no paraphrase and no tidying:

> A — Digest suffix, clock prefix

**Free-text notes (verbatim):** none

## Provenance

Asked by the **orchestrator's own `AskUserQuestion` in the main session** on 2026-09-23. The ruling
was **not relayed** through any subagent, and no subagent was asked to record it — this record was
written by the orchestrator directly from that result.

Before putting the question, the orchestrator independently reproduced the two measurements the
conflict rests on, rather than relaying the planner's account of them: the schema pattern and its
`minLength`/`maxLength` of 29 at `schemas/demo1a_contract_defs.schema.json:124-128`, and the
committed fixture's `run_id`/`started_at_utc` pair at
`tests/fixtures/demo1a/contracts/assessment_package.valid.json:247-248`.

## Agent analysis (NOT a ruling)

Everything in this section is the orchestrator's analysis of what the ruling entails. None of it is
part of the ruling, and none of it may be cited as one.

**Which of the two components carries the digest.** D26-04's "digest of inputs" lives in the
**8-hex suffix**, not in the timestamp prefix. The full derivation the ruling selects is
`RUN-` + `started_at_utc` compacted to `YYYYMMDDTHHMMSSZ` + `-` + the first 8 lowercase hex
characters of a sha256 over the run's inputs (target contract digest, EMS pin, profile digest,
evidence record digests).

**The timestamp component is a real clock read** and means what a reader would take it to mean.
This is the property option B would have given up.

**D3's allowlist entry stays genuinely non-vacuous.** `/run_manifest/run_id` remains a field that
actually varies between runs, rather than a decorative allowlist entry.

**The accepted cost, recorded rather than glossed.** D26-04's sentence — "two runs over unchanged
fixtures produce the same `run_id`" — now holds **only for two runs that start within the same
clock second**. That cost was stated in the option text the developer selected.

**Consequence for PACKAGE-03.** The byte-identity proof must continue to **strip**
`/run_manifest/run_id` via D3's allowlist rather than assert its equality. A later plan tempted to
assert a reproduced `run_id` directly must re-read this record first: under this ruling that
assertion is only conditionally true, so a test making it would be flaky by construction rather
than plainly wrong — which is materially harder to diagnose.

**Consequence for non-vacuity.** Because `run_id` does vary between runs started in different
seconds, PACKAGE-03's non-vacuity no longer rests solely on `started_at_utc`/`finished_at_utc`.
The injected-clock mechanism test remains the right way to prove the allowlist discriminates,
because whole-second precision still makes a real-clock difference unreliable to force.

**Scope limit.** This ruling covers **only** how `run_id` is derived. It does not restate, reopen
or extend D3, D7 or D26-01..04, and it rules on nothing else in Phase 26. A partial ruling closes
only the part ruled on.

---

*Phase: 26-assessment-package-orchestration-entry-point*
*Plan: 26-01, Task 1 (`checkpoint:decision`, `gate="blocking"`) — **PERFORMED** 2026-09-23*
