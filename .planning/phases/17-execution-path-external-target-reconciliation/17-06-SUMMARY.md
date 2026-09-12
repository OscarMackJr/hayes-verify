---
phase: 17-execution-path-external-target-reconciliation
plan: 06
subsystem: governance-tooling
tags: [decision-record, citation-resolution, ast, interpreter-binding, full-suite-reconciliation]

# Dependency graph
requires:
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-01
    provides: >-
      EVALUATE_CLOSURE_MODULES, BASELINE_COMMIT, compare_tracked_closure_to_baseline,
      check_evaluator_code_manifest, the --manifest-check named command (D17-01, D17-02, D17-03)
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-02
    provides: the six section 8 answers, derive_generic_cli_demo_ready, the published gap (D17-05..D17-12)
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-03
    provides: candidate_delta, wave2d_publication_divergence, the nine-mutant ledger (D17-04, D17-10, D17-12)
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-04
    provides: the eight TGT-CRIT criteria, the four-name exclusion list, external_target_class = BLOCKED (D17-13..D17-16)
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-05
    provides: both artifacts' negative-control schema test suites (D17-09, D17-17)
  - phase: 16-control-support-matrix
    provides: 16-MATRIX-DECISIONS.md's genre and its § 11 accepted full-suite residual (2 node IDs)
provides:
  - "17-RECONCILIATION-DECISIONS.md: the phase's closed decision record transcribing D17-01..D17-17
    with implementing plan + named tests, the D17-08 expected-vs-measured table (no divergence),
    the D17-04 absent-vs-different correction, the D17-10 candidate delta, TGT-01's exclusion list
    and BLOCKED class, nine discretion choices, the measured-outcomes command output, the
    8-authored+2-flagged spec-less-probe table, the D17-03 Phase 17 close manifest-check result
    (MATCH), and the single full-suite run's full reconciliation (2 accepted residual + 1 new,
    honestly recorded, out-of-scope finding)"
  - "tests/test_demo0_execution_path_reconciliation.py extended: 3 new tests --
    test_the_phase_seventeen_record_states_the_required_positions,
    test_every_test_the_phase_seventeen_record_cites_exists,
    test_no_phase_seventeen_plan_invokes_a_bare_python (T-1-28, reusing
    test_demo0_phase_governance's own two detector functions by basename)"
  - "17-VALIDATION.md: wave_0_complete: true, nyquist_compliant: false (reason recorded), the
    Per-Task Verification Map filled with real task IDs/plans/waves and observed statuses, Wave 0
    Requirements and Sign-Off items ticked where observably true"
affects: [Phase 19]

# Actuals (#2632)
actuals:
  tokens: 14400
  tasks: 2
  commits: 2
plan_head_before: bbad8f4885ee1cedf214b6c05c8d9a7ccf1167f8

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A closed decision record is written from committed artifacts' measured values (re-run the
      artifact-reading commands fresh, never copy figures from an earlier SUMMARY uncross-checked),
      then checked by tests for required positions and citation resolution -- prose alone never
      counts as the mitigation (CLAUDE.md's threat-model rule)"
    - "The T-1-28 interpreter-binding gate is reused by importing its two detector functions by
      basename from test_demo0_phase_governance rather than re-deriving a second regex, and scoped
      to this phase's own plan/record/ledger/test-file surface"
    - "A third full-suite failure outside the accepted residual is investigated with targeted
      per-file runs only, root-caused, and recorded honestly in the same document -- never smoothed
      into the residual and never chased with a second full-suite run"

key-files:
  created:
    - .planning/phases/17-execution-path-external-target-reconciliation/17-RECONCILIATION-DECISIONS.md
  modified:
    - tests/test_demo0_execution_path_reconciliation.py
    - .planning/phases/17-execution-path-external-target-reconciliation/17-VALIDATION.md

key-decisions:
  - "Task ID assignment in 17-VALIDATION.md's Per-Task Verification Map uses a {plan}-T{n} scheme
    (e.g. 17-01-T2) rather than inventing a separate task-numbering namespace, since every plan's
    own <task> elements are already named Task 1/Task 2/Task 3 in order"
  - "requirements-completed is populated with [EXEC-01, EXEC-02, TGT-01] in this SUMMARY's own
    frontmatter (unlike plans 17-01..17-05, which left it empty pending phase close) -- this is
    the phase's closing plan, and populating this field is standard SUMMARY metadata for the
    orchestrator to act on, not a call to the requirements.mark-complete SDK helper (which this
    plan's binding constraints forbid and which this executor never invoked)"
  - "The third full-suite failure is disposed of by investigation and honest recording, not by
    editing _PINNED_UNREADABLE_PATHS (the credential sweep's own security-critical allowlist) and
    not by deleting .pytest-temp-verifier/ (a directory that predates this plan's own execution
    and is out of this plan's scope per CLAUDE.md's protected-worktree constraint) -- only this
    plan's own two self-created basetemp directories (.pytest-temp-17, .pytest-temp-17-full,
    confirmed absent at session start) were removed"

patterns-established:
  - "Pattern: at phase close, re-measure every committed artifact's own headline figures fresh
    (never trust an earlier plan's SUMMARY uncross-checked) before writing the closing decision
    record's own 'Measured outcomes' section"

requirements-completed: [EXEC-01, EXEC-02, TGT-01]

coverage:
  - id: D1
    description: >-
      17-RECONCILIATION-DECISIONS.md transcribes D17-01..D17-17, each with its implementing plan
      and named tests; the D17-08 expected-vs-measured table shows no divergence; D17-04's
      absent-vs-different correction, D17-10's candidate delta, and TGT-01's 11-lines/14-hits
      reconciliation are all stated
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_phase_seventeen_record_states_the_required_positions"
        status: pass
    human_judgment: false
  - id: D2
    description: >-
      Every tests/<file>.py::<test> citation in the decision record resolves to a real, top-level
      test function; a planted non-existent citation is reported (non-vacuity proven in-test)
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_every_test_the_phase_seventeen_record_cites_exists"
        status: pass
    human_judgment: false
  - id: D3
    description: >-
      No Phase 17 *-PLAN.md, the decision record, the RED-observations document, the mutation
      ledger, or any Phase 17 test file invokes a bare interpreter or the bare test-runner console
      script (T-1-28), reusing test_demo0_phase_governance's own detector functions by basename
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_no_phase_seventeen_plan_invokes_a_bare_python"
        status: pass
    human_judgment: false
  - id: D4
    description: >-
      The D17-03 named --manifest-check command was run at Phase 17 close: status MATCH, exit 0,
      recorded verbatim; the Phase 19 close re-check is recorded as not yet performed
    requirement: EXEC-02
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check (status MATCH, exit 0, recorded verbatim in 17-RECONCILIATION-DECISIONS.md Section 5)"
        status: pass
    human_judgment: false
  - id: D5
    description: >-
      Exactly one full-suite run was taken under -p tests.aa4_suite_netblock; its failures were
      reconciled by node ID against the 16-MATRIX-DECISIONS.md accepted residual -- 2 of 3 match
      exactly, and the third is recorded as a new, out-of-scope finding rather than smoothed in or
      chased with a second run
    requirement: TGT-01
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-17-full (3 failed, 1936 passed in 706.00s, recorded verbatim in 17-RECONCILIATION-DECISIONS.md Section 12)"
        status: pass
    human_judgment: true
    rationale: >-
      Whether the third failure's disposition (an environmental basetemp-litter interaction, not a
      Phase 17 code/artifact defect) is correctly scoped as out-of-phase, and whether
      nyquist_compliant: false with this stated reason is an adequate closing record, is a
      judgement no automated check settles -- left to /gsd-verify-work per this phase's own "no
      agent rules on a human judgement" discipline.
  - id: D6
    description: >-
      17-VALIDATION.md reflects the observed state: wave_0_complete: true, nyquist_compliant:
      false with its reason, the Per-Task Verification Map filled with real task IDs/plans/waves
      and green statuses, no stray "| TBD |" rows, and no CR bytes in any Phase 17 *.md file
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -c \"...t.count('| TBD |')...\" prints True True 0; the CR-byte scan over 17-*.md prints []"
        status: pass
    human_judgment: false

# Metrics
duration: ~55min
completed: 2026-09-12
status: complete
---

# Phase 17 Plan 06: Decision Record, Phase Close Manifest Check & Full-Suite Reconciliation Summary

**17-RECONCILIATION-DECISIONS.md closes Phase 17 from measured artifact values with checked
positions and citations; the D17-03 close manifest check reports MATCH; the phase's one full-suite
run surfaced 2 accepted-residual failures plus 1 new, honestly-recorded, out-of-scope finding**

## Performance

- **Duration:** ~55 min (includes the phase's single full-suite run, 706s / 11:45)
- **Completed:** 2026-09-12T14:45:01Z
- **Tasks:** 2
- **Files modified:** 3 (1 created, 2 modified)

## Accomplishments

- Wrote `.planning/phases/17-execution-path-external-target-reconciliation/17-RECONCILIATION-DECISIONS.md`
  (12 sections, following the `16-MATRIX-DECISIONS.md` genre): every decision D17-01..D17-17 with
  its implementing plan and named test(s); the D17-08 expected-vs-measured table (all six answers
  agree, no divergence to record); the derived `generic_cli_demo_ready = false` and its ordered
  published gap with the `GAP_ITEM_TEMPLATES` question-to-§7-condition mapping; the byte-identity
  scope (tracked permanent test, untracked manifest's `UNRESOLVED` pre-milestone identity, the
  named `--manifest-check` command); the D17-04 measured correction (five files
  `ABSENT_AT_COMMIT`, one `PUBLICATION_DIFFERENT`, never all six as "different"); the D17-10
  candidate delta (`removed_by_publication: ["GAP-PUB"]`); TGT-01's eight criteria IDs, the
  11-distinct-lines/14-name-hits reconciliation, the Telerik spec-vs-TGT-01 reconciliation,
  Bluto's expired authorization, and `external_target_class = BLOCKED` with its exact reason; nine
  discretion choices transcribed from `17-CONTEXT.md`; the measured-outcomes command re-run fresh
  against both committed artifacts (matching the plan's own pre-measured figures exactly, with no
  divergence); and the full 10-item spec-less-probe table (`8 authored + 2 flagged = 10`) plus the
  five recalled-prohibitions table.
- Added three tests to `tests/test_demo0_execution_path_reconciliation.py`:
  `test_the_phase_seventeen_record_states_the_required_positions` (asserts the record contains
  `UNRESOLVED`, `unchanged since the Phase 17 snapshot`, `Phase 19 close re-check`, `not yet
  performed`, `ABSENT_AT_COMMIT`, `8 authored + 2 flagged = 10`, `BLOCKED`, and every `D17-01`
  through `D17-17`), `test_every_test_the_phase_seventeen_record_cites_exists` (parses every
  `tests/<file>.py::test_<name>` citation, resolves each by AST to a real top-level `def`, and
  proves non-vacuity against a planted `::test_does_not_exist` citation), and
  `test_no_phase_seventeen_plan_invokes_a_bare_python` (T-1-28 -- imports
  `_line_has_offending_interpreter`/`_line_has_offending_runner` from `test_demo0_phase_governance`
  by basename, scans every `17-*-PLAN.md`, the decision record, `17-RED-OBSERVATIONS.md`,
  `17-MUTATION-LEDGER.md`, and all five Phase 17 test files -- zero offenders found, non-vacuity
  proven against a fragment-built synthetic offending line).
- Ran the D17-03 named check at Phase 17 close:
  `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check`
  -> `status: MATCH`, exit 0 -- the untracked evaluator registry and family modules are unchanged
  since the Phase 17 snapshot. Recorded verbatim, with the Phase 19 close re-check stated as **not
  yet performed** (no Phase 19 work exists in this phase).
- Took the phase's single full-suite run
  (`./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-17-full`,
  after confirming zero running python processes): **3 failed, 1936 passed in 706.00s (0:11:45)**.
  Collection reconciled exactly: `1936` (orchestrator's own pre-measured figure, before this
  plan's Task 1) `+ 3` (this plan's own new tests) `= 1939` collected, and `1939 - 3 failed =
  1936` passed -- both arithmetic paths agree.
- **Reconciliation: 2 of 3 failures match the accepted residual exactly; the third is a new
  finding.** `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
  and `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
  match `16-MATRIX-DECISIONS.md` § 11's accepted residual node-for-node -- neither was re-opened,
  re-ruled, or "fixed". `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
  does **not** match the accepted residual -- per this plan's own instruction, it is recorded as a
  finding, not smoothed in, and the full suite was **not** re-run to make it disappear.
- **Investigated the third failure with targeted per-file runs only (never a second full-suite
  run).** Root cause: this repository-wide credential/key-material sweep pins the exact set of
  paths it expects to be unreadable (`_PINNED_UNREADABLE_PATHS`); this phase's own prescribed
  repository-root `--basetemp` convention (`17-VALIDATION.md`'s own "Quick run command"/"Full
  suite command") leaves `tmp_path`-fixture directories behind. This plan's own two basetemp
  directories (`.pytest-temp-17`, `.pytest-temp-17-full` -- confirmed absent from the repository at
  the start of this plan's own execution) were removed with a plain `rm -rf` (never `git clean`,
  never touching any tracked or Wave 2D untracked path). A targeted rerun of the single affected
  test still failed, but with a narrower offending set: entries exclusively under
  `.pytest-temp-verifier/`, a directory that **predates this plan's own execution entirely**
  (present, untracked, at the start of this session) and that this plan's own commands never wrote
  to. Per this plan's scope boundary and CLAUDE.md's protected-worktree constraint, that directory
  was left untouched -- it may belong to a different, possibly concurrent session in this same
  working tree. `_PINNED_UNREADABLE_PATHS` (the sweep's own security-critical allowlist) was never
  edited to admit these paths, which would be exactly the "loosen a gate to make a failure
  disappear" pattern CLAUDE.md's threat-model rule forbids.
- Updated `17-VALIDATION.md`: `wave_0_complete: true`; `nyquist_compliant: false` (the third
  failure means the qualifying run's failures are not exactly the accepted residual; the reason is
  recorded in `17-RECONCILIATION-DECISIONS.md` § 12); the Per-Task Verification Map's 16 rows now
  carry real Task IDs/plans/waves (a `{plan}-T{n}` scheme) and observed statuses (all `✅ green`
  except the full-suite reconciliation row itself, marked `⚠️ flaky-environment` with the finding
  named); Wave 0 Requirements and 5 of 6 Validation Sign-Off items ticked where observably true
  (the `nyquist_compliant: true` item is correctly left unticked, since that is not what was set);
  `status: draft` left unchanged, per this plan's own binding constraint against authoring any
  human ruling.

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer - write the decision record and make its positions, citations and commands
   checkable** - `86f238bdf9` (feat)
2. **Task 2: Phase 17 close manifest check, the single full-suite run, and the records** -
   `53192a2278` (docs)

**Tracer feedback gate:** Task 1's `<verify>` carries only `<automated>` entries (no
`<human-check>`), `workflow.human_verify_mode` is unset (default `end-of-phase`), and this session
is interactive, not auto-chained (`workflow._auto_chain_active: false` in `.planning/config.json`).
Per the executor's own precedence chain (row 3), the tracer `<verify>` was re-run end-to-end after
Task 1's commit (3 passed, 31 deselected) and expansion into Task 2 proceeded without a
synthesized checkpoint.

## Files Created/Modified

- `.planning/phases/17-execution-path-external-target-reconciliation/17-RECONCILIATION-DECISIONS.md` -
  the phase's closed decision record (12 sections)
- `tests/test_demo0_execution_path_reconciliation.py` - 3 new tests (34 total, up from 31)
- `.planning/phases/17-execution-path-external-target-reconciliation/17-VALIDATION.md` -
  frontmatter, Per-Task Verification Map, Wave 0 Requirements, and Sign-Off updated to reflect
  what was observed

## Decisions Made

- Task ID assignment in `17-VALIDATION.md`'s map uses a `{plan}-T{n}` scheme (e.g. `17-01-T2`)
  rather than a separate numbering namespace, since every plan's own `<task>` elements are already
  named "Task 1"/"Task 2"/"Task 3" in declared order.
- `requirements-completed` is populated with `[EXEC-01, EXEC-02, TGT-01]` in this SUMMARY's own
  frontmatter, unlike plans 17-01 through 17-05 (which deliberately left it empty pending phase
  close) -- this is the phase's closing plan, and populating this field is standard SUMMARY
  metadata for the orchestrator to act on. No `requirements.mark-complete` SDK call was made by
  this executor, per this plan's binding constraints.
- The third full-suite failure was disposed of by investigation and honest recording rather than
  by editing the credential sweep's own pinned allowlist or by deleting the pre-existing,
  out-of-scope `.pytest-temp-verifier/` directory -- only this plan's own two self-created basetemp
  directories were removed.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `ruff`'s `ISC004` flagged an implicit string concatenation inside a tuple**
- **Found during:** Task 1, first `ruff check` run against the extended test file
- **Issue:** `_PHASE_SEVENTEEN_EXTRA_DOCUMENTS`'s first entry wrapped a path string across two
  adjacent string literals inside a tuple, which `ISC004` cannot distinguish from a missing comma.
- **Fix:** Introduced a `_PHASE_SEVENTEEN_PREFIX` constant and built each entry via `+`
  concatenation instead of adjacent string literals (no path value changed).
- **Files modified:** `tests/test_demo0_execution_path_reconciliation.py`
- **Verification:** `ruff check` reports "All checks passed!"; the three `phase_seventeen` tests
  still pass (3 passed, 31 deselected) after the change.
- **Committed in:** `86f238bdf9` (Task 1's commit; caught and fixed before the commit was made)

---

**Total deviations:** 1 auto-fixed (1 bug -- lint compliance). **Impact on plan:** No content or
behavior change; only how the path constant was built.

## Issues Encountered

- **A third full-suite failure appeared outside the accepted residual.** Documented in full above
  (Accomplishments) and in `17-RECONCILIATION-DECISIONS.md` § 12: root-caused to an environmental
  interaction between this phase's own prescribed repository-root `--basetemp` convention and a
  pre-existing, out-of-scope `.pytest-temp-verifier/` directory. Not a Phase 17 code or artifact
  defect. Recorded honestly, per this plan's own explicit instruction, rather than smoothed into
  the accepted residual or chased with a second full-suite run (the phase's full-suite budget is
  now spent, and was not exceeded).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `17-RECONCILIATION-DECISIONS.md` is the closed record Phase 19 and any later audit can read for
  every Phase 17 decision, its implementing test, and the measured section 8/11 outcomes.
- The D17-03 Phase 19 close re-check remains **not yet performed** -- Phase 19 (or a later
  `/gsd-verify-work` pass) must run the named `--manifest-check` command and record its result,
  per `17-VALIDATION.md`'s own Manual-Only Verifications entry.
- **The third full-suite finding
  (`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`)
  is unresolved and out of this plan's scope.** It stems from `.pytest-temp-verifier/`, a directory
  this plan did not create and does not own; whoever owns that directory (or the next session that
  runs the full suite in this tree) should either clean it up or extend
  `_PINNED_UNREADABLE_PATHS` with a deliberate, reasoned edit -- neither action belongs to this
  plan.
- `nyquist_compliant: false` in `17-VALIDATION.md` reflects this genuinely; `/gsd-verify-work` (or
  a human) should confirm the third-failure disposition is correctly scoped as out-of-phase before
  treating Phase 17 as fully validated.
- The Wave 2D baseline (exactly 7 pre-existing modified tracked paths) is intact aside from this
  plan's own three files, confirmed via the plan's own porcelain one-liner both before and after
  this plan's two commits. No `.planning/STATE.md`, `.planning/ROADMAP.md`, or
  `.planning/REQUIREMENTS.md` write was made by this plan.
- No blockers for Phase 19, aside from the unresolved third-failure finding noted above.

## Self-Check: PASSED

All created/modified files confirmed present on disk
(`17-RECONCILIATION-DECISIONS.md`, `test_demo0_execution_path_reconciliation.py`,
`17-VALIDATION.md`, and this SUMMARY itself); both task commit hashes (`86f238bdf9`,
`53192a2278`) confirmed present in `git log --oneline --all`. This SUMMARY's own metadata commit
hash is necessarily not self-referenceable here.

---
*Phase: 17-execution-path-external-target-reconciliation*
*Completed: 2026-09-12*
