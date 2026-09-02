---
phase: 09-coverage-matrix-portfolio-certification-gate
plan: 01
subsystem: testing
tags: [governance-gate, ast-free-token-sweep, ruff, pytest, interpreter-binding, D5-16, PORT_-namespace]

# Dependency graph
requires:
  - phase: 06-d8-gate-closure
    provides: tests/test_d8_closure_interpreter_binding.py's Invocation/_python_invocations/_bare_python_invocations scanner
  - phase: 07-stream-evidence-readers
    provides: tests/test_stream_phase_governance.py's _declared_port_codes/_phase_test_surface PORT_ gate, and the T-7-18 assembled-fragment approver-identifier sweep technique
  - phase: 05-fixture-test-suite-static-verification
    provides: tests/aa4_suite_coverage_analyser.py (consumed only to pin its MODULE_REASON_PREFIXES has-no-PORT_-entry fact) and tests/test_aa4_suite_lint.py's _PRIOR_PHASE_NAME_MARKERS (11 D5-16 markers)
provides:
  - Phase 9's own governance surface (tests/test_portfolio_phase_governance.py), scoped and copied rather than widening any closed prior phase's gate
  - An enforcing check for every Phase-9-scoped threat row named `mitigate` in this plan's own threat model (T-9-l, T-9-h, T-9-i, T-9-n) before any Phase 9 source module exists
affects: [09-02, 09-03, 09-04, 09-05, 09-06, 09-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Phase-scoped governance gate copied and scoped from a closed prior phase's gate mechanism, never widening the prior gate (06-CONTEXT.md convention, reused a fourth time)"
    - "Assembled-fragment absence sweep with an independently-chosen fragment split from its shipped Phase 7 precedent, each carrying its own mandatory non-vacuity control (CLAUDE.md's threat-model rule)"
    - "Derived file-surface glob (four globs, no hand-written enumeration) shared across both Task 2 gates so a file cannot be covered by one and missed by the other"

key-files:
  created: [tests/test_portfolio_phase_governance.py]
  modified: []

key-decisions:
  - "Corrected 09-CONTEXT.md's own mis-citation for D9-12's PORT_-scoped gate: the real analog is tests/test_stream_phase_governance.py's _declared_port_codes/_phase_test_surface pair, not tests/aa4_suite_coverage_analyser.py (which has zero PORT_ awareness) -- pinned by two dedicated tests rather than left as a corrected footnote"
  - "_phase_nine_plan_files takes phase_dir as an overridable parameter (default the real Phase 9 directory) so its own non-vacuity control can drive it against a tmp_path without touching the real directory or forking a second implementation"
  - "T-9-n's fragment split (t / wgglob / al.com) is independently chosen from Phase 7's shipped split (twg / global / .com) so the joined domain token never appears contiguously in either file's own source"

requirements-completed: [CERT-01, CERT-02, CERT-03]

# Metrics
duration: 40min
completed: 2026-09-02
---

# Phase 9 Plan 1: Coverage Matrix & Portfolio Certification Gate — Governance Surface Summary

**Phase 9's own governance gate — interpreter binding, PORT_ gate non-widening, D5-16 name-marker clearance, and the CPP3 approver-identifier sweep — written before any Phase 9 source module exists, closing four `mitigate` threat rows (T-9-l, T-9-h, T-9-i, T-9-n) with a named, executable, non-vacuous check apiece.**

## Performance

- **Duration:** ~40 min
- **Started:** 2026-09-02T21:09:31Z
- **Completed:** 2026-09-02T21:48:55Z
- **Tasks:** 2
- **Files modified:** 1 (created)

## Accomplishments
- Wrote Phase 9's own interpreter-binding gate (T-9-l) over the phase's seven `09-*-PLAN.md` documents, importing the scanner from `test_d8_closure_interpreter_binding` rather than copying it, with per-file coverage and a mandatory non-vacuity control over its own input-set guard.
- Re-confirmed, from Phase 9's own file, that the shipped `PORT_` coverage gate is unwidened (T-9-h): `tests/test_stream_phase_governance.py`'s declared code count is still exactly 28, its own phase-test-surface glob reaches no `test_portfolio_*` file, and `tests/aa4_suite_coverage_analyser.py`'s `MODULE_REASON_PREFIXES` still carries exactly its four original entries with no `PORT_` awareness — correcting a factual error in `09-CONTEXT.md`'s own citation along the way.
- Closed the D5-16 name-marker collision surface (T-9-i) and the CPP3 approver-identifier sweep (T-9-n) over Phase 9's own derived file surface, copying (never widening) Phase 7/8's shipped mechanisms, each with its own mandatory non-vacuity control proving the detector can fire before it is trusted to assert an absence.
- All five `mitigate`/`accept` threat rows in this plan's own STRIDE register now name a real, passing, non-vacuous enforcing check or an explicit `accept` rationale (T-9-m).

## Task Commits

Each task was committed atomically:

1. **Task 1: Phase 9 interpreter-binding gate and the prior-gate non-widening re-confirmation** - `f7466c1932` (test)
2. **Task 2: Name-marker clearance and the Phase 9 approver-identifier sweep** - `68dfd251d0` (test)

**Plan metadata:** commit staged with this SUMMARY (see below)

## Files Created/Modified
- `tests/test_portfolio_phase_governance.py` - Phase 9's own governance surface: `_phase_nine_plan_files`/`_phase_nine_python_invocations` (T-9-l scanning, mirroring `_phase_eight_plan_files`'s exact shape, with an overridable `phase_dir` parameter for its own non-vacuity control); `test_the_shipped_port_gate_is_not_widened_by_phase_nine` / `test_the_suite_coverage_analyser_carries_no_port_prefix` (T-9-h); `_phase_nine_file_surface` (shared derived surface for Task 2's two gates); `test_no_phase_nine_file_name_collides_with_a_prior_phase_marker` / `test_the_name_marker_detector_fires_on_a_synthetic_colliding_name` (T-9-i); `_assemble_phase_nine_domain_token` / `test_no_phase_nine_file_carries_the_cpp3_approver_identifier` / `test_the_phase_nine_domain_token_detector_can_actually_fire` (T-9-n). 9 tests total, 315 lines.

## Decisions Made
- Followed CLAUDE.md's environment invariant over the plan's literal single-line import instruction: the acceptance criterion asks for the exact import line `from test_d8_closure_interpreter_binding import Invocation, _bare_python_invocations, _python_invocations`, but that line is 105 characters against this repository's pinned 100-character `line-length`, and `ruff check` (verified empirically) rejects the single-line form with `I001` and auto-fixes it to the multi-line parenthesized form. The plan's own criterion explicitly tolerates this ("import order may differ"), and CLAUDE.md's binding environment invariant (ruff must pass) takes precedence over plan prose when the two conflict — matching the documented Phase 03-07 precedent for the same class of conflict. The multi-line form is used; all three names are present and `_python_invocations` is never locally redefined.
- Imports were grown incrementally per task commit (`test_aa4_suite_lint._PRIOR_PHASE_NAME_MARKERS` added only in Task 2's commit, not Task 1's), matching the repository's established F401-clean-per-commit convention (Phase 01-04/01-05's documented pattern).
- **Deliberately did not run `requirements mark-complete` for CERT-01/02/03.** The plan's frontmatter lists all three as `requirements`, but `.planning/REQUIREMENTS.md` still correctly records them `[ ]`/`Planned`: CERT-01 (the coverage matrix module), CERT-02 (the certification gate module) and CERT-03 (the checkpoint and its record) are not yet built — this plan is Phase 9's governance scaffolding only, plan 1 of 7. Marking them `Complete` now would misstate `.planning/REQUIREMENTS.md`'s traceability table, the same accuracy discipline `CLAUDE.md`'s threat-model rule applies to a mitigation cell. `.planning/REQUIREMENTS.md` is left untouched; the plan that actually closes each requirement's own driving test should run `requirements mark-complete` for it.

## Deviations from Plan

None beyond the ruff-driven import-formatting adjustment documented above under Decisions Made, which is a CLAUDE.md-mandated correction (Rule 2/environment-invariant precedence) rather than a scope change — no test, gate, or assertion named by the plan was weakened, dropped, or reworded.

## Issues Encountered
- A full-suite run (`./.venv/Scripts/python.exe -m pytest -q`) produced one unrelated failure, `tests/test_stream_adapter_ruby.py::test_the_counts_and_negative_invariants_are_transcribed_intact` (`KeyError` on a `transcribed_records` artifact path), on its first observation. This file is untouched by this plan. The same test passed in isolation immediately afterward, and a full re-run of the entire suite passed cleanly at 1059/1059. This matches the pre-existing, already-documented hazard in `.planning/STATE.md` § Blockers/Concerns ("Live operational exposure, unguarded (D7-02, Phase 7)") — the Ruby stream's pinned commit is reachable from no ref in this repository and depends on the sibling worktree `C:/temp/hayes-rb0-benchmark` remaining alive; the flake is consistent with, though not conclusively proven to be caused by, that documented exposure. Not fixed (out of this plan's scope per CLAUDE.md's protected-worktree and scope-boundary rules), and not a regression introduced by this plan — the file this plan created has no import or runtime relationship to the Ruby adapter or its git-object reads.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Every plan from 09-02 onward in this phase now has a real, named, executable governance surface standing behind its own interpreter-binding, prior-gate-non-widening, and file-naming threat rows, satisfying this plan's stated objective ("Phase 9 writes its gate first instead of last").
- `_phase_nine_file_surface()` is derived by glob against `src/hayes_verify/portfolio_*.py`, `schemas/portfolio_*.json`, `tests/test_portfolio_*.py`, and the phase's own planning directory — every file plans 09-02 through 09-07 add to those locations is automatically covered by both Task 2 gates without further edits to this file.
- No blockers. The full suite is green at 1059/1059 (1050 baseline + 9 new tests), `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` still exits 0, and no prior-phase gate file (`tests/test_stream_phase_governance.py`, `tests/test_d8_closure_interpreter_binding.py`, `tests/aa4_suite_coverage_analyser.py`, `tests/test_aa4_suite_lint.py`, `tests/aa4_suite_structural_map.py`) was modified.

---
*Phase: 09-coverage-matrix-portfolio-certification-gate*
*Completed: 2026-09-02*

## Self-Check: PASSED

- FOUND: `tests/test_portfolio_phase_governance.py`
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-01-SUMMARY.md`
- FOUND: commit `f7466c1932` (Task 1)
- FOUND: commit `68dfd251d0` (Task 2)
- FOUND: commit `84a24e6e3c` (this SUMMARY)
