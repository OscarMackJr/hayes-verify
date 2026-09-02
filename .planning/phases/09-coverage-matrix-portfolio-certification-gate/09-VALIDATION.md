---
phase: 9
slug: coverage-matrix-portfolio-certification-gate
status: approved
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-02
updated: 2026-09-02
---

# Phase 9 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `09-RESEARCH.md` § Validation Architecture (`:851-893`).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (repo-pinned via `pyproject.toml`) |
| **Config file** | `pyproject.toml` — pins `--basetemp=.pytest-temp` (fixed path) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_<file>.py -q -x` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | ~15s per new test file · ~8 minutes full suite |

**Two binding environment invariants (`CLAUDE.md` § Environment invariants — both measured, not
hypothetical):**

- **Interpreter binding (T-1-28).** Always `./.venv/Scripts/python.exe`, never bare `python`. A
  sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on
  the system interpreter, so bare `python` silently tests the *wrong repository*. Every command in
  this document is written in the bound form; substitute it wherever a workflow step emits
  `python -m ...`.
- **Fixed `--basetemp` collision.** `pyproject.toml` pins `--basetemp=.pytest-temp`, a fixed path.
  Two concurrent pytest sessions in this tree delete each other's live `tmp_path`. This is why
  **waves are strictly sequential** here and why D9-08's non-vacuity offender is assembled in-test
  from fragments rather than written to `tmp_path`.

---

## Sampling Rate

- **After every task commit:** run only the new or edited test file(s) —
  `./.venv/Scripts/python.exe -m pytest tests/test_<file>.py -q -x`
- **After every plan wave:** run the full suite once —
  `./.venv/Scripts/python.exe -m pytest -q` — and **re-measure** the pass count rather than quoting
  it. Last measured green: **1048 passed, 0 failed** (`08-VERIFICATION.md:30`, measured 2026-09-01).
  A regression is never absorbed.
- **Before `/gsd:verify-work`:** full suite green, **and** the D4-15-shaped four-state checkpoint
  gate reporting a machine-classifiable state — `RULED` or `RULING NOT PERFORMED`, never `DEFECT`.
- **Max feedback latency:** ~15 seconds per task (single-file run); ~8 minutes per wave.

---

## Per-Plan Verification Map

Filled from the finished plan set: **7 plans, 20 tasks, 7 strictly sequential waves.** Per-task rows
are recorded by the executor as each task lands; the plan-level contract below is fixed.

| Plan | Wave | Tasks | Requirement | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|------|------|-------|-------------|-----------------|-----------|-------------------|-------------|--------|
| 09-01 | 1 | 2 | CERT-01/02/03 | Phase 9's own governance surface: prior gates confirmed untouched (`len(_declared_port_codes()) == 28`, `MODULE_REASON_PREFIXES` pinned by `==`); the phase's doc dirs are swept | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q -x` | ❌ W0 | ⬜ pending |
| 09-02 | 2 | 3 | CERT-01 | Matrix cells derive per-stream only; no portfolio-level row or column exists; `additionalProperties: false` at root; `schema_version` pinned by `==` | unit + schema | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_coverage_matrix.py tests/test_portfolio_coverage_matrix_schema.py -q -x` | ❌ W0 | ⬜ pending |
| 09-03 | 3 | 3 | CERT-01 | No-PASS prohibition, both legs: enum pin by measured equality **and** absence sweep with its non-vacuity control; anti-fusion AST gate | unit (AST) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_coverage_matrix.py -q -x` | ❌ W0 | ⬜ pending |
| 09-04 | 4 | 3 | CERT-02 | Refusal-only outcome enum — no affirmative value exists; malformed envelope classified, never raised | unit + schema | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py tests/test_portfolio_certification_outcome_schema.py -q -x` | ❌ W0 | ⬜ pending |
| 09-05 | 5 | 3 | CERT-02 | One dedicated driving test per refusal code (incomplete · unreadable · blocked); D9-09's three-part fixture-arm shape; bidirectional disjointness against a fourth vocabulary | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x` | ❌ W0 | ⬜ pending |
| 09-06 | 6 | 3 | CERT-03 | Prepared non-binding recommendation in `06-SIGNOFF-RECOMMENDATION.md`'s form; anti-fabrication leg with assembled-fragment control; § 1 attribution gate | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x` | ❌ W0 | ⬜ pending |
| 09-07 | 7 | 3 | CERT-03 | Four-state record gate (RULED / NOT PERFORMED / PARTIAL / DEFECT) running continuously; the blocking human checkpoint | unit + **manual** | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Plan 09-07 carries `autonomous: false`** — it holds the one `checkpoint:human-verify gate="blocking"`
task in the phase. Its automated command verifies the *record gate*, never the ruling.

Purity coverage for both new modules runs from `tests/test_portfolio_purity.py`, exercised by plans
09-02 and 09-04 as each module lands.

---

## Wave 0 Requirements

Every automated command above targets a file that does not yet exist. Wave 0 is therefore the
creation of the test surface itself:

- [ ] `tests/test_portfolio_coverage_matrix.py` — CERT-01; D9-01..D9-05
- [ ] `tests/test_portfolio_certification_gate.py` — CERT-02; D9-06..D9-12
- [ ] `tests/test_portfolio_certification_record.py` — CERT-03; D9-13, D9-15
- [ ] Purity coverage for both new modules — `assert_pure` **imported verbatim** from
      `tests/test_aa4_launcher_purity.py`, never copied (ROADMAP criterion 4 names both), plus an
      exact-set pin because `assert_pure` checks a *subset* relation (08-REVIEW WR-03)
- [ ] `schemas/portfolio_coverage_matrix.schema.json` + its schema-validation test
- [ ] The certification gate's schema + its schema-validation test
- [ ] The D9-14 prepared recommendation document, in `06-SIGNOFF-RECOMMENDATION.md`'s form — must
      exist before the blocking checkpoint task can present it
- [ ] **No framework install needed** — pytest and jsonschema are already present in `.venv`
- [ ] **No `tests/conftest.py` and no `tests/__init__.py`** (D-20). Both are currently absent and
      *asserted so* by a shipped gate. Helpers stay module-local. The stock template line proposing
      shared fixtures in `conftest.py` does not apply to this repository.

**Every new file must clear the D5-16 name-marker collision rule** before it is created — a
collision breaks a *prior* phase's gate and surfaces as "Phase N broke" mid-execution. This phase
adds several files including two new `schemas/` entries, so the check is not optional.

---

## Non-Vacuity Controls (mandatory)

An absence gate is never believed without a control proving it can fire. Four places in this phase
require one, and a green gate without its control is not evidence:

| Gate | Control required |
|------|------------------|
| D9-05 absence sweep (portfolio-verdict vocabulary) | Offender assembled **in-test from module-level fragments at call time** (T-7-18's shipped shape) — the gate's own test file legitimately contains the tokens it sweeps for. No filesystem, no `tmp_path`. |
| D9-08 anti-fabrication sweep (assembled ruling markers) | Same assembled-fragment control, over the five ruling-marker tokens 07-10 already pins |
| D9-09 fail-closed non-blocked arm | Fixture arm proven *capable* of firing, **plus** a test asserting AA4's recorded state is `BLOCKED` today, so the gate turns red the day that changes rather than leaving stale prose behind |
| D9-11 bidirectional disjointness | Observed failing against a deliberately-colliding code before being accepted |

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The portfolio certification ruling itself | CERT-03 | `checkpoint:human-verify`, `gate="blocking"`. **Never** satisfied by agent-authored text; **never** auto-approvable regardless of `workflow.auto_advance`; a partial ruling closes only the part ruled on (`CLAUDE.md` § Human checkpoints). An agent may prepare a recommendation; it may not rule, and it may not record a ruling that was not given. | Present the prepared, non-binding recommendation in `06-SIGNOFF-RECOMMENDATION.md`'s form. Record the developer's response **verbatim**. If no ruling is given, the correct record is `RULING NOT PERFORMED` with its reason — that is a valid terminal state, not a failure. |

The four-state gate is the *automated* half of this: it proves the record is in a permissible state
and flags `DEFECT` otherwise. It cannot and must not supply the ruling.

---

## Known, Explicitly-Accepted Limitation

**Re-measurement of the recommendation document's § 1 facts is an authorship discipline, not a gated
property** (threat `T-9-x` in `09-06-PLAN.md`, disposition `accept`).

What *is* enforced: every § 1 row must name the bound command it was measured with, checked by
`test_every_section_one_row_names_the_bound_command_it_was_measured_with`, which is created by
`09-06` Task 2 and carries its own non-vacuity control with genuine failing modes in both directions
(it rejects an empty cell, a prose cell, and a cell naming the bare interpreter with no path).

What is **not** enforced: that the figure in the cell was actually re-measured rather than copied out
of a planning document. A correctly-copied figure is byte-identical to a re-measured one, and no test
in this repository can separate them without live execution capture — which is outside the milestone's
scope. Embedding a timestamp or hash was rejected as a control with no genuine failing mode: an agent
authoring the document can author a fresh timestamp as easily as it can copy a figure.

This is recorded here rather than left implicit because an `accept` that reads like a `mitigate` is
the failure mode `CLAUDE.md`'s top rule exists to prevent. If the developer wants re-measurement
genuinely gated, the mechanism is capturing measurement output at execution time into an artifact the
test compares against — a larger change than this phase carries.

---

## Validation Sign-Off

- [x] All tasks have an `<automated>` verify or a Wave 0 dependency — the sole exception is `09-07`'s
      blocking human checkpoint, which is manual **by governance requirement**, not by omission
- [x] Sampling continuity: no 3 consecutive tasks without an automated verify
- [x] Wave 0 covers all MISSING references above
- [x] No watch-mode flags
- [x] Every command uses `./.venv/Scripts/python.exe` — no bare `python` anywhere
      (111 interpreter invocations across the 7 plans, 0 unbound, scanned with the repository's own
      `_bare_python_invocations` from `tests/test_d8_closure_interpreter_binding.py`)
- [x] Every absence gate has its non-vacuity control — all four in the table above
- [x] Feedback latency < 20s per task
- [x] `nyquist_compliant: true` set in frontmatter
- [ ] `wave_0_complete` — set at execution, when the test files above exist

**Approval:** approved 2026-09-02 (plan set verified; `wave_0_complete` pending execution)
