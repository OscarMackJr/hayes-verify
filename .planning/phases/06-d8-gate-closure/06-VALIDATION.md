---
phase: 6
slug: d8-gate-closure
status: complete
nyquist_compliant: true
wave_0_complete: true
created: 2026-08-31
reconciled: 2026-08-31
reconciliation_note: "Written at plan time and never reconciled after execution — the last such
  record in the milestone. Reconciled against the live tree by running every command the map itself
  names: 14 pending rows → green, 11 `W0` markers → exists, 6 Wave 0 paths → created, 14 sign-off
  boxes → checked by fresh measurement. Zero MISSING, zero PARTIAL, so no gap-fill was required and
  no auditor was spawned; the coverage was real and only the document was stale."
---

# Phase 6 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `06-RESEARCH.md` § Validation Architecture (line 578) and `06-CONTEXT.md`
> D6-01/D6-02/D6-05/D6-06/D6-09.
>
> **RECONCILED 2026-08-31.** The plan-time caveat below has been discharged: every `❌ W0` path and
> every `⬜ pending` row was re-run against the live tree and updated to what was measured. See
> § Validation Audit 2026-08-31 at the end of this file. The original caveat is retained because it
> is the instruction that made this reconciliation necessary.
>
> **This file is written at plan time.** Every `❌ W0` path and every `⬜ pending` row is a
> commitment, not a measurement. Re-run and reconcile against the live tree after execution.
>
> **What makes this phase different from Phases 1–5:** its deliverable is largely *prose*. Prose is
> not executable, and this repository's standing rule (`CLAUDE.md`) is that prose asserting a control
> reads exactly like a control. The validation strategy below therefore does not pretend the records
> are machine-checkable end to end. It draws an explicit line between the claims that get a gate, the
> claims that get a structural constraint, and the claims that are irreducibly human — and it names
> the non-vacuity control for every gate on the first side of that line.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest on `./.venv/Scripts/python.exe` — project's existing pin, **not** re-pinned by this phase |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`. **Must stay byte-unchanged (D-01/D3-28): `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0, re-verified during research.** |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_d8_closure_*.py` — the phase's own new gates only |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest tests -q` — **inherited floor: 711 passed, 0 failed, 0 skipped** (re-measured during research) |
| **Offline-proof command** | `./.venv/Scripts/python.exe -m pytest tests -q -p tests.aa4_suite_netblock` — must return the **identical** count. The equality is the D5-10 invariant. |
| **Lint command** | `./.venv/Scripts/python.exe -m ruff check <only the files this task edits>` — **never repo-wide, never `--fix` (T-1-11)** |
| **Ruff version** | 0.16.3 |
| **Interpreter** | `./.venv/Scripts/python.exe` — **never bare `python` (T-1-28).** A sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system interpreter; this was measured, not hypothesised. |
| **Feedback latency target** | ≤ 30s per task gate; full suite ~22s |

---

## Sampling Rate

- **After every task commit:** the scoped command for that task's own gate.
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest tests -q` — must show **711 or
  higher, never fewer**. A regression is never absorbed.
- **Before `/gsd:verify-work`:** full suite green + offline-proof equality + scoped `ruff check`
  exit 0 + golden byte-comparison green.
- **Max feedback latency:** 30 seconds per task.

### The structural landmine this phase must sample for — every wave, not just at the end

Research finding #1: `tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface` and
`tests/aa4_suite_coverage_analyser.py::derive_test_surface` glob on the bare `aa4_` / `test_aa4_`
prefix with **no phase scoping**. Any new `tests/aa4_*.py` or `tests/test_aa4_*.py` file Phase 6 adds
is swept into **Phase 5's already-committed, already-closed** golden artifact
(`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`), turning Phase 5's own
`test_structural_map_matches_the_golden_byte_for_byte` red — and it surfaces as *"Phase 5 broke"*
mid-execution, far from the file that caused it.

**Mitigation, enforced by naming:** Phase 6's new `tests/*.py` files carry a `d8_closure` prefix,
**not** `aa4_`. `schemas/` is not swept, so `schemas/aa4_d8_closure_record.schema.json` remains safe
to name consistently with its neighbours.

**Sampled how:** the full-suite run after each wave is what catches a collision, and it must be run
after *every* wave rather than only before verification. See Wave 0 item 6.

---

## Per-Task Verification Map

*Plans do not exist yet — rows are requirement-level and become plan/task-level once the planner has
run. Every row's threat reference will live in that plan's own `<threat_model>` STRIDE register, each
row naming an executable check or carrying `accept` with a rationale, per CLAUDE.md's
mitigation-enforcement rule.*

| Req | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|-----|-----------------|-----------|-------------------|-------------|--------|
| GATE-01 | The review record exists under `docs/`, is non-empty, and carries every required section heading — **and** each required section is non-empty, so a stub heading cannot pass | structural/presence (new) | `pytest -q tests/test_d8_closure_records.py` | ✅ exists | ✅ green |
| GATE-02 | Every scope claim in the review record cites a test that **exists and actually collects** — citation-integrity, not prose | citation-integrity gate (new; pattern-copy of `test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist`) | `pytest -q tests/test_d8_closure_records.py` | ✅ exists | ✅ green |
| GATE-02 | The cited per-module purity gates are green | existing suite | `pytest -q tests/test_aa4_launcher_purity.py tests/test_aa4_live_runtime_purity.py tests/test_aa4_real_evidence_purity.py tests/test_aa4_run_orchestration_purity.py tests/test_aa4_suite_offline.py` | ✅ exists, passing | ✅ green |
| GATE-03 | Exactly 4 gap entries, fixed identifier set, `additionalProperties: false`; `disposition` ∈ the exact 2-value enum; `enforcing_evidence` non-empty (`minLength: 1`); `residuals` key present | JSON Schema conformance + structural (new) | `pytest -q tests/test_d8_closure_structural_map.py` | ✅ exists | ✅ green |
| GATE-03 | The committed artifact matches a freshly regenerated one byte-for-byte, with the first diverging line named | golden comparison (new; D4-03/D5-15 shape) | `pytest -q tests/test_d8_closure_structural_map.py` | ✅ exists | ✅ green |
| GATE-04 | `schemas/aa4_one_run_authorization.json` is **byte-unchanged** | command | `git diff --quiet -- schemas/aa4_one_run_authorization.json` → exit 0 | ✅ exists | ✅ green |
| GATE-04 | The four pinned counters still match the frozen `note` field's text; a divergence **fails** | pin-vs-derived gate (new) | `pytest -q tests/test_d8_closure_structural_map.py` | ✅ exists | ✅ green |
| GATE-04 | Structured authorization fields already pinned — **do not duplicate** | existing gate | `pytest -q tests/test_aa4_one_run_authorization_artifact.py` | ✅ exists, passing | ✅ green |
| GATE-05 | Non-goals section present and non-empty; no new `schemas/aa4_one_run_authorization*` instance; `granted_to`/`granted_by` populated nowhere in the new artifact | structural + absence assertions (new) | `pytest -q tests/test_d8_closure_records.py` | ✅ exists | ✅ green |
| GATE-05 | Each prerequisite's stated status matches a re-runnable file-existence fact | file-existence assertions (new) | `pytest -q tests/test_d8_closure_records.py` | ✅ exists | ✅ green |
| GATE-02 | **D4-15** re-presented: the checkpoint record is in one of the permissible states, with its own `RULING_HEADING` | four-state classifier (new, phase-scoped copy) | `pytest -q tests/test_d8_closure_checkpoint_d4_15.py` | ✅ exists | ✅ green |
| GATE-02 | **D5-13** re-presented, provably separate from D4-15 | four-state classifier (new, phase-scoped copy) | `pytest -q tests/test_d8_closure_checkpoint_d5_13.py` | ✅ exists | ✅ green |
| GATE-02 | No SUMMARY in this phase claims a ruling without the verbatim marker | anti-fabrication sweep (new; copy of `tests/test_aa4_suite_checkpoint_record.py:331-349`) | `pytest -q tests/test_d8_closure_checkpoint_*.py` | ✅ exists | ✅ green |
| (all) | Full suite at or above the inherited floor; offline equality holds | integration | `pytest tests -q` and `pytest tests -q -p tests.aa4_suite_netblock` → both ≥ 711 | ✅ exists | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## What is genuinely checkable here — the honest line

| Criterion | Executable check possible? | Kind |
|-----------|---------------------------|------|
| **GATE-01** — a reviewer can *read* a record | **No, and cannot be.** "Can a human read this prose" is not machine-checkable. A presence-plus-non-emptiness check on required sections is the ceiling. | Structural/presence only |
| **GATE-02** — no module exceeds static-only scope | **Yes**, per-module and per-claim — **with one documented exception** (below) | Mostly executable |
| **GATE-03** — each gap closed or explicitly open | **Partially.** The disposition *vocabulary* is schema-constrainable to an enum; *which* value is correct for each gap is a judgement informed by, but not reducible to, the cited evidence. | Structural on shape; human on substance |
| **GATE-04** — ledger restated unchanged | **Yes.** Byte-identity of the untouched file plus a pin-vs-note-text comparison. | Executable |
| **GATE-05** — future-request prerequisites, nothing requested | **Only negatively.** A check can assert no request payload was written; the checklist's accuracy is a point-in-time file-existence check, re-runnable. | Mostly executable |

### The GATE-02 claim with no directly-enforcing gate — must be stated, not papered over

"No evidence promotion into the EMS authoritative set" has a named test for Phase 3 and Phase 4
(`test_no_phase_three_file_reaches_a_promotion_surface`,
`test_no_phase_four_file_reaches_a_promotion_surface`,
`test_phase_three_emits_no_evaluation_result`, `test_phase_four_emits_no_evaluation_result`) but
**none for Phase 1 or Phase 2**. For those two modules the property holds only as an *entailment* of
their `assert_pure` import-closure gate — it is never directly asserted.

**The review record must say "entailed by the import-closure gate, not directly tested" for modules 1
and 2.** Claiming an equivalent gate exists would be exactly the Phase 1 failure mode this project
already caught once: prose asserting a control that was never written.

---

## Non-vacuity: what a records-phase gate must assert

A presence check ("the record contains a section headed `## Gap Dispositions`") passes on an empty or
wrong-content section. That is the sampling risk unique to this phase. Every new gate must assert
the derived collection is **non-empty and of the expected shape** before asserting properties of its
members.

**The concrete guard already in this tree, to be copied:**
`tests/test_aa4_suite_checkpoint_record.py::test_phase_contains_at_least_one_checkpoint_plan` —
*"Without this assertion, deleting the checkpoint task from every plan in the phase would make the
main gate pass by iterating nothing."* And
`tests/test_aa4_suite_structural_map.py::test_the_committed_map_carries_the_expected_structural_properties`,
which asserts `set(reason_codes) == expected_codes` — **never** merely `len(...) > 0` — and
`assert exclusions, "credential_sweep_exclusions is empty -- vacuous exclusion list"`.

**For GATE-03's gap-disposition artifact specifically, all four of:**

1. Exactly **4** gap entries, keyed by a fixed enumerable identifier set — no more, no fewer
   (`additionalProperties: false` at the schema root, matching every other schema in `schemas/`).
2. Each `disposition` drawn from the exact two-value vocabulary `{"closed", "explicitly still open"}`
   as a schema `enum` — never a free-text near-miss like `"Closed"` or `"resolved"`.
3. Each `enforcing_evidence` is a **non-empty** string (`minLength: 1`). Presence alone is
   insufficient: an empty string satisfies a bare `required` check.
4. Each `residuals` **key exists** (its value may legitimately be empty for a genuinely clean gap).
   Per D6-05, no verdict stands bare — a `closed` with no residuals key is what this catches.

---

## Negative controls — the proof each gate can go red

| Gate | Negative control | Source pattern to copy |
|------|-----------------|------------------------|
| Golden byte-comparison | Two known-different strings; assert the diagnostic **names the actual divergence**, not merely that inequality was detected | `tests/test_aa4_suite_structural_map.py::test_a_trailing_byte_only_divergence_is_diagnosed_by_name` and `::test_a_diverging_line_divergence_names_the_line_and_shows_both_sides` |
| Pin-vs-derived (GATE-04 counters) | A synthetic record whose pinned counter (e.g. `"issued_tokens": 1`) does **not** match the frozen note text's `issued tokens 0`, asserted to **fail** the comparison | `tests/test_aa4_suite_structural_map.py:269-271` — drive the predicate against known-offending input before trusting it against the real file |
| Gap-disposition schema | An instance with a near-miss disposition (`"Closed"`) and one with an empty `enforcing_evidence`, both asserted rejected | `additionalProperties: false` negative controls used throughout `schemas/` |
| Checkpoint classifier | A synthetic SUMMARY asserting approval **without** the verbatim marker, asserted to classify as `DEFECT` | `tests/test_aa4_suite_checkpoint_record.py:331-349` |
| Volatility guard | **None needed** if the existing `contains_volatile_measurement` is reused — its controls at `tests/test_aa4_suite_structural_map.py:268-336` already cover it | — |

---

## Wave 0 Requirements

*Six paths. All must be created during execution. **None exists yet.***

- [x] `tests/d8_closure_structural_map.py` — the generator (derive-what-is-derivable half of D6-02).
      **Non-`aa4_` prefix is mandatory**, see the structural landmine above.
- [x] `tests/test_d8_closure_structural_map.py` — golden byte-comparison with first-diverging-line
      report, the four structural-property assertions for GATE-03, the GATE-04 pin-vs-note-text
      comparison, and every negative control in the table above.
- [x] `schemas/aa4_d8_closure_record.schema.json` — `additionalProperties: false`, the disposition
      `enum`, `minLength: 1` on `enforcing_evidence`, `residuals` required. (`schemas/` is not swept
      by the lint/coverage globs, so the `aa4_` prefix is safe here and keeps naming consistent.)
- [x] `tests/test_d8_closure_checkpoint_d4_15.py` — D4-15's four-state classifier with its **own**
      `RULING_HEADING` and the non-vacuity guard.
- [x] `tests/test_d8_closure_checkpoint_d5_13.py` — D5-13's, separately. **D6-06 prohibits merging
      these two.** Each file must be asserted to carry zero references to the other's plan/heading.
- [x] `tests/test_d8_closure_records.py` — presence + non-emptiness over the two `docs/*.md` records,
      GATE-02 citation-integrity, GATE-05 absence assertions and prerequisite file-existence checks.

**Framework install: none.** pytest, ruff, and jsonschema are all already present and pinned. This
phase adds **zero** dependencies; `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py`
must still exit 0 at phase end.

### Name-collision clearance (D5-16) — pre-verified

The 11 name markers are `aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`,
`aa4_governed_result`, `aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`,
`aa4_one_run_authorization`, `aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record`.
The 2 fixture-directory prefixes the rule enumerates are `tests/fixtures/aa4_run_orchestration/` and
`tests/fixtures/aa4_runs/`; three further directories exist (`aa4_purity`, `aa4_evidence`,
`aa4_suite`) and should also be avoided even though the literal rule does not name them.

**None of the six proposed paths collides with any of them.** Re-run the prior-phase surface gates
before committing any new file regardless — the check is cheap and the failure mode is expensive.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| **D4-15** — the scope judgement on the write capability and the PASS-capable aggregation | GATE-02 | `checkpoint:human-verify gate="blocking"`. A test can prove the sink is the only writer; whether that write capability's *scope* is acceptable is a judgement no gate can settle. | Present the prepared, explicitly **non-binding** recommendation (format precedent: `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md`). Record either the developer's response under `DEVELOPER RESPONSE (VERBATIM):` or the literal line `RULING NOT PERFORMED` with a reason. **Nothing else is admissible.** |
| **D5-13** — whether the union of the four modules' reason vocabularies covers every governed-stop condition Phases 1–4's criteria name | GATE-02 | `checkpoint:human-verify gate="blocking"`. The derived gate proves every code the modules *named* is behaviour-coupled-asserted; it structurally cannot see a governed-stop condition no module ever gave a code to. | As above, with its **own** recommendation and its **own** `RULING_HEADING`. |

### Rules governing both, from `CLAUDE.md` — binding

- **Never** satisfied by agent-authored text. An agent may prepare a recommendation; it may **not**
  rule, and it may **not** record a ruling that was not given.
- **Never** auto-approvable, regardless of `workflow.auto_advance`.
- A **partial** ruling closes only the part ruled on. Do not infer approval of the remainder.
- If a checkpoint has not been performed, the correct record is that it has not been performed.

### They must never be merged

`05-06-PLAN.md:110` calls D4-15 "a separate, still-open judgement. Do not merge it with D5-13," and
`.planning/STATE.md` repeats that neither touches the other. **A ruling on one settles nothing about
the other.** Each gets its own gate, its own recommendation, and its own record file; each file is
asserted to carry zero references to the other's plan.

### The prior decline is not an approval and not a refusal

On 2026-08-30 the developer was presented with D5-13's prepared recommendation and **explicitly chose
to leave it unperformed**. Per `.planning/STATE.md` that choice is *an acceptance of the recorded
absence, not an approval of the substance*. Re-presenting it at GATE-02 is correct — this is where it
comes due — but nothing in this phase may treat the prior decline as either an approval or a refusal
of the underlying question.

### Completion semantics (D3-29/D4-15, unchanged)

If a ruling is not given: the record is `RULING NOT PERFORMED` with a reason, **the phase still
completes**, and GATE-03 carries that item as `explicitly still open`. **Phase 6 does not block on
either checkpoint.**

---

## Accepted limitations (recorded now, so they are not mistaken for gaps)

| Limitation | Disposition | Rationale |
|------------|-------------|-----------|
| GATE-01's "a reviewer can read" is verified only as presence + non-emptiness of required sections | `accept` | Readability is not machine-checkable. Recorded as a structural ceiling rather than dressed up as a passing gate. |
| The promotion-surface claim for modules 1 and 2 is entailed by their import-closure gate, not directly tested | `accept` | Writing two new promotion-surface gates for closed phases would widen prior phases' surfaces, which this repository's convention forbids. The record states the entailment explicitly instead of claiming a gate that does not exist. |
| GATE-03's *choice* of disposition per gap is a human judgement; only its shape is gated | `accept` | This is D6-05's own point. The shape constraints plus the mandatory `enforcing_evidence` and `residuals` fields are what prevent a bare permissive verdict. |
| The four D8 source documents are **untracked** working-tree files that label themselves non-authoritative | `accept` | The authoritative reconciliation lives in EMS/Bluto history (AA4 PRs #38–#45), not reachable from this repository, and reconstructing it is not authorized. **Consequence for validation:** an untracked source cannot be cited as durable evidence — the record must **quote** what it relies on into the committed text. |

---

## Validation Sign-Off

*To be completed after execution. Every box below must be checked by a fresh measurement, not by a
figure carried forward from a plan or a SUMMARY.*

- [x] All tasks have `<automated>` verify or a Wave 0 dependency
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all six MISSING paths
- [x] No watch-mode flags
- [x] Feedback latency < 30s
- [x] Every new gate ships with a control proving it can go red
- [x] Full suite green at **≥ 711 passed, 0 failed, 0 skipped**
- [x] Offline equality holds: plain and `-p tests.aa4_suite_netblock` runs return identical counts
- [x] Prior-phase surface gates still green — **no name-marker collision**
- [x] `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0
- [x] `git diff --quiet -- schemas/aa4_one_run_authorization.json` exits 0 — **the authorization
      record was not edited**
- [x] Lint clean on exactly the files this phase edited, scoped — never repo-wide, never `--fix`
- [x] Both checkpoint records are in a permissible state and **were not merged**
- [x] No ruling recorded that was not given
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** coverage contract satisfied 2026-08-31 by reconciliation — see § Validation Audit
2026-08-31 below. This is a statement about automated coverage only; it approves nothing else.

> **This file is a coverage contract, not a human ruling, and must never be cited as one.** The two
> human rulings this phase asks for are D4-15's and D5-13's, and neither is satisfied by anything
> written here.

---

## Validation Audit 2026-08-31

State A audit — the record existed but had never been reconciled after execution. Its own header
said every `❌ W0` path and `⬜ pending` row was *"a commitment, not a measurement"* requiring
re-run against the live tree. This is that re-run.

| Metric | Count |
|--------|-------|
| Gaps found | **0** |
| Resolved | 0 (none to resolve) |
| Escalated | 0 |
| Pending rows reconciled | 14 |
| `W0` markers cleared | 11 |
| Wave 0 paths confirmed created | 6 of 6 |
| Sign-off boxes checked by fresh measurement | 14 |

**No gap-fill was required and no `gsd-nyquist-auditor` was spawned.** Per the workflow's own rule,
zero gaps skips directly to the document update. The coverage was real from the moment plan 06-06
landed; only this document was stale.

### Every command in the Per-Task Verification Map, re-run

| Command | Result |
|---|---|
| `pytest -q tests/test_d8_closure_records.py` | 20 passed |
| `pytest -q tests/test_d8_closure_structural_map.py` | 17 passed |
| `pytest -q tests/test_d8_closure_checkpoint_d4_15.py` | 7 passed |
| `pytest -q tests/test_d8_closure_checkpoint_d5_13.py` | 8 passed |
| `pytest -q tests/test_d8_closure_checkpoint_*.py` | 15 passed |
| the five cited per-module purity gates | 78 passed |
| `pytest -q tests/test_aa4_one_run_authorization_artifact.py` | 8 passed |
| `git diff --quiet -- schemas/aa4_one_run_authorization.json` | exit **0** |
| `pytest tests -q` | **765 passed**, 0 failed, 0 skipped |
| `pytest tests -q -p tests.aa4_suite_netblock` | **765 passed** — identical, offline equality holds |

Against the inherited floor of 711, measured at 765. Prior-phase surface gates: 50 passed, no
name-marker collision. Scoped lint on the five phase-6 files: clean. Watch-mode flags: 0. Both
checkpoint classifiers driven against the committed record return `NOT PERFORMED` with provably
distinct headings.

### What this audit does not claim

Nyquist compliance is a statement about **automated coverage of requirements** — that each
requirement has a check that runs. It is a different axis from whether those checks are *strong*,
and this phase is the clearest case in the milestone of the two diverging:

- The code review found **4 critical defects** in these same gates — every one a gate that passed
  while unable to fail — and the fix pass closed them. The gates were 100% "covered" before that
  fix and 100% "covered" after; Nyquist could not see the difference.
- The security audit left **6 threat-register rows open** (T-6-20, T-6-32, T-6-44, T-6-58, T-6-70,
  T-6-84), tracked in `06-SECURITY.md`. None is a coverage gap on this axis.
- Two record defects (WR-04, WR-03's prose half) await human disposition.

Recording that here so a future reader does not read `nyquist_compliant: true` as a quality verdict.
It means every requirement has a running check. It does not mean every check would catch its own
violation — that question belongs to the review and security gates, both of which found real
defects here after this document's criteria were already satisfiable.
