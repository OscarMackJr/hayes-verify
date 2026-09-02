---
phase: 9
slug: coverage-matrix-portfolio-certification-gate
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-02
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

## Per-Task Verification Map

Per-task rows are filled by the planner as tasks are written; the requirement-level contract each
row must satisfy is fixed below.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 09-XX-XX | XX | N | CERT-01 | T-9-* | Matrix cells derive per-stream only; no portfolio-level row or column exists | unit + schema | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_coverage_matrix.py -q -x` | ❌ W0 | ⬜ pending |
| 09-XX-XX | XX | N | CERT-01 | T-9-* | No-PASS prohibition: enum pin by measured equality **and** absence sweep with non-vacuity control | unit (AST) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_coverage_matrix.py -k no_verdict -q -x` | ❌ W0 | ⬜ pending |
| 09-XX-XX | XX | N | CERT-02 | T-9-* | Gate is its own module with its own non-`PORT_` namespace; bidirectional disjointness holds | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -k disjoint -q -x` | ❌ W0 | ⬜ pending |
| 09-XX-XX | XX | N | CERT-02 | T-9-* | Three refusal conditions, one dedicated driving test each: incomplete · unreadable · blocked | unit ×3 | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -k refusal -q -x` | ❌ W0 | ⬜ pending |
| 09-XX-XX | XX | N | CERT-03 | T-9-* | Four-state record gate (RULED / NOT PERFORMED / PARTIAL / DEFECT), running continuously | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x` | ❌ W0 | ⬜ pending |
| 09-XX-XX | XX | N | CERT-03 | T-9-* | Layer cannot write a ruling — capability leg, anti-fabrication leg, four-state record leg | unit ×3 | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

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

## Validation Sign-Off

- [ ] All tasks have an `<automated>` verify or a Wave 0 dependency
- [ ] Sampling continuity: no 3 consecutive tasks without an automated verify
- [ ] Wave 0 covers all MISSING references above
- [ ] No watch-mode flags
- [ ] Every command uses `./.venv/Scripts/python.exe` — no bare `python` anywhere
- [ ] Every absence gate has its non-vacuity control
- [ ] Feedback latency < 20s per task
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
