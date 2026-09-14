---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 04
subsystem: reconciliation-tooling
tags: [demo0-summary, terminal-gate, mutation-testing, git-object-provider, phase-19]

# Dependency graph
requires:
  - phase: 19-01
    provides: hayes_verify.demo0_summary (measure_counters ladder, derive_terminal_status, TERMINAL_BLOCKING_REASONS), schemas/demo0_summary.schema.json, generated/demo/demo_0_summary.json
  - phase: 19-02
    provides: the three-rung counter evidence audit, and the developer's verbatim PUSHES/MERGES route decision (walk-with-phase-seven-private-helper)
  - phase: 19-03
    provides: control-ID/partition integrity, per-key provenance, derived figures
provides:
  - "All five DEMO_0_STATUS counters measured at the rung the audit found and the route the developer chose -- no counter left at COUNTER_EVIDENCE_NOT_YET_AUDITED"
  - "walk_milestone_commits / measure_pushes / measure_merges: PUSHES and MERGES read through hayes_verify.stream_git_object_provider's private _run_git (cat-file, merge-base, for-each-ref), never demo0_git_reader, never modifying either module or its allowlist"
  - "reconciliation_evidence.departures now records the subprocess_route departure from 19-CONTEXT.md's earlier sole-subprocess-route statement"
  - "tests/test_demo0_summary_mutation_kills.py: eighteen named, genuinely-RED-observed mutants proving no conjunct of the terminal predicate is inert, its precedence is pinned, and demo_eligible_count never gates it"
affects: [19-05, 19-06, 19-07, 19-08, 19-09]

# Actuals (#2632)
actuals:
  tokens: 22290
  tasks: 2
  commits: 2
  plan_head_before: dd00f660e0add5c458ef9088e90a57f25cc02691

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "The walk route is a pure function (walk_milestone_commits) over two injected callables (read_parents, is_ancestor) so its own boundary/merge/side-branch logic is unit-tested without touching git at all; the production callables (_read_commit_parents, _is_ancestor_of) are the only place stream_git_object_provider._run_git is called"
    - "measure_counters walks once (via _default_walk) and passes the shared result to both measure_pushes and measure_merges -- one repository_root_confirmed check and one walk per build, not two"
    - "Rung-2 commands reuse the existing command_record schema shape (command + measured_status: MATCH/DIFFERENT) rather than a new field -- the full read-only command text and its numeric findings are embedded in the command string itself, and measured_status summarises whether that reading found an anomaly (DIFFERENT) or not (MATCH), preserving the same contract SOURCE_CONTROL_SEMANTICS_CHANGED already established in plan 19-01"
    - "Mutation-kill harness: every mutant -- including the twelve 'input' ones -- swaps a real hayes_verify.demo0_summary attribute via apply_constant_mutant, so observe_red produces genuine, uncaught RED for all eighteen; three precedence claims (M19-13/14/15) are proven false by the SAME reversed-order mutation M19-16 already declares, and M19-17 reuses M19-01's own assertion against a structurally different population-dropping defect"

key-files:
  created:
    - tests/test_demo0_summary_mutation_kills.py
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md
  modified:
    - src/hayes_verify/demo0_summary.py
    - generated/demo/demo_0_summary.json
    - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
    - schemas/demo0_summary.schema.json
    - tests/test_demo0_summary.py
    - tests/test_demo0_summary_schema.py
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md

key-decisions:
  - "Implemented the developer's recorded route (walk-with-phase-seven-private-helper) exactly and only -- Task 1's precondition (19-RECONCILIATION-DECISIONS.md section 2 no longer NOT YET PERFORMED, response names a listed option) was met before any code was written, so Task 1 proceeded without a checkpoint."
  - "schemas/demo0_summary.schema.json's departures field was widened from an array of bare strings to an array of {key, statement} objects -- a disclosed deviation from Task 1's declared five-file set, made necessary because the task's own action text specifies departures gains a {\"key\": \"subprocess_route\", \"statement\": ...} object literal, and the task's own acceptance command does x['key'] for x in departures, which raises TypeError against a bare string. Leaving the schema unchanged would have made write_summary refuse every build once departures carried the required object, and would have made the task's own acceptance command crash rather than merely fail."
  - "tests/test_demo0_summary_schema.py (also outside Task 1's declared file set) gained four negative-control tests for the new departure_entry shape, per CLAUDE.md's own rule that a structural schema constraint needs a negative control proving rejection fires -- the schema change from the previous decision needed its own enforcing test, not just prose asserting it."
  - "Rung-2 counter evidence reuses the existing {command, measured_status: MATCH|DIFFERENT} shape from plan 19-01's SOURCE_CONTROL_SEMANTICS_CHANGED, rather than introducing a new {command, output} field pair. This keeps the schema's command_record definition untouched and avoids a second schema deviation; the full read-only command text and its numeric findings are embedded in the command string, and measured_status carries the same MATCH/DIFFERENT verdict semantics that counter already established (MATCH = no anomaly found, DIFFERENT = a nonzero finding). Documented here since the plan's own <behavior> text uses the words \"command and output\"."
  - "All eighteen Task 2 mutants (including the twelve 'input'-kind ones) swap a real module attribute via apply_constant_mutant, rather than only varying facts against unmutated code. This was necessary so observe_red genuinely observes RED for every declared mutant (the plan's own instruction), and it mirrors the actual mechanism the Phase 18 precedent (test_demo0_component_reuse_matrix_mutation_kills.py) uses for its own 'input' mutants once read closely -- a broken replacement forces or ignores one field before delegating to the real predicate."
  - "M19-13, M19-14 and M19-15 (three distinct precedence claims: population outranks a nonzero counter; a nonzero counter outranks an unresolved one; within a tier, section 17's declared order decides) are all killed by M19-16's own reversed-TERMINAL_BLOCKING_REASONS mutation rather than three separate mutations, since a direct trace (recorded in each killer's own docstring and in 19-MUTATION-LEDGER.md) showed the single reversal genuinely moves all three scenarios to a different, wrong reason."

requirements-completed: [OUT-04]

coverage:
  - id: D1
    description: "Every counter rests on exactly the evidence the plan 19-02 audit found and the route the developer chose in section 2 (walk-with-phase-seven-private-helper) -- SOURCE_CONTROL_SEMANTICS_CHANGED rung 1 value 0, LIVE_ASSESSMENTS_EXECUTED rung 3 UNRESOLVED, EXTERNAL_REPOSITORIES_MODIFIED/PUSHES/MERGES rung 2 value 0"
    requirement: OUT-04
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_counters_match_the_audit_proposal"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_every_rung_one_counter_names_a_defined_test"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_every_rung_two_counter_records_its_commands_and_limitation"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_every_unresolved_counter_carries_a_reason"
        status: pass
      - kind: integration
        ref: "acceptance command: RUNGS {'EXTERNAL_REPOSITORIES_MODIFIED': (0, 2), 'LIVE_ASSESSMENTS_EXECUTED': ('UNRESOLVED', 3), 'MERGES': (0, 2), 'PUSHES': (0, 2), 'SOURCE_CONTROL_SEMANTICS_CHANGED': (0, 1)} TOP_MATCH True STATUS BLOCKED LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED DEPARTURES ['subprocess_route']"
        status: pass
    human_judgment: false
  - id: D2
    description: "PUSHES and MERGES are read through stream_git_object_provider's private _run_git (cat-file, merge-base, for-each-ref) per the developer's route decision; the real 367-commit walk from HEAD to BASELINE_COMMIT agrees with git rev-list --count and --count --merges; a throwaway-repository control proves PUSHES can actually count a push (not vacuously zero)"
    requirement: OUT-04
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_real_milestone_walk_agrees_with_git_rev_list"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_a_remote_tracking_ref_containing_a_milestone_commit_counts_as_a_push"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_a_linear_history_has_no_merges_and_one_boundary"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_a_two_parent_commit_is_counted_as_a_merge"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_walk_stops_at_baseline_ancestry_on_a_side_branch"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_only_remote_tracking_refs_count_as_pushes"
        status: pass
    human_judgment: false
  - id: D3
    description: "The two Phase 19 modules reach subprocess only through the sanctioned reader set (demo0_git_reader, stream_git_object_provider), import no network module, and the departure from 19-CONTEXT.md's sole-subprocess-route statement is recorded in the committed artifact"
    requirement: OUT-04
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_phase_nineteen_modules_reach_subprocess_only_through_the_sanctioned_readers"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_reach_proof_fires_on_a_network_violator"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_a_departure_is_recorded_for_the_subprocess_route"
        status: pass
      - kind: integration
        ref: "acceptance command: git log --oneline 1f1d46ed45..HEAD -- <closed Phase 15-18 surface> prints nothing"
        status: pass
    human_judgment: false
  - id: D4
    description: "No conjunct of the terminal predicate is inert, the precedence order is pinned and proven, and demo_eligible_count never gates the terminal status -- eighteen mutants (M19-01..M19-18), every one genuinely observed RED via observe_red before being trusted"
    requirement: OUT-04
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_the_terminal_precedence_order_is_pinned"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_demo_eligible_count_never_gates_the_terminal_status"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_the_mutation_ledger_matches_the_registry"
        status: pass
      - kind: integration
        ref: "acceptance command: IDS 18 M19-01 M19-18"
        status: pass
    human_judgment: false
  - id: D5
    description: "Regression: no existing DEMO-0 or portfolio-gate test broke. 928 passed, 0 failed (tests/test_portfolio_enforced_claim_gate.py plus every tests/test_demo0_*.py, run after both tasks); line-length regression gate 8 passed; ruff clean on every edited .py file"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19"
        status: pass
    human_judgment: false

duration: ~330min
completed: 2026-09-14
status: complete
---

# Phase 19 Plan 04: Counter Ladder, PUSHES/MERGES Walk Route, and Terminal-Predicate Mutation Kills Summary

**All five DEMO_0_STATUS counters now rest on the audit's own evidence and the developer's recorded PUSHES/MERGES route (a pure, injected-callable walk over `stream_git_object_provider`'s private `_run_git`, never `demo0_git_reader`), and eighteen genuinely-RED-observed mutants prove no conjunct of the terminal predicate is inert, its precedence is pinned, and `demo_eligible_count` never gates it -- measured terminal state unchanged from plan 19-01's prediction, `BLOCKED` / `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`.**

## Performance

- **Duration:** ~330 min (session included two full DEMO-0 regression runs at 918s and 1129s,
  and several individual ~50s live-repository walks during development)
- **Tasks:** 2
- **Files created:** 2
- **Files modified:** 7 (5 declared by Task 1 + 2 disclosed schema/schema-test deviations)
- **Commits:** 2 (`2ac403ff19`, `10b1980d17`)

## Accomplishments

- **Task 1 -- the audited counters, the developer's route, the departure, and the reach proof.**
  Verified Task 1's precondition (19-RECONCILIATION-DECISIONS.md section 2 records the
  developer's verbatim response `walk-with-phase-seven-private-helper`, a listed option) before
  writing any code. Implemented `measure_live_assessments_executed` (rung 3 `UNRESOLVED`, reason
  `NO_CHECK_MEETS_THE_RUNG_ONE_CRITERION`) and `measure_external_repositories_modified` (rung 2,
  value 0, citing both the `no_contact` supporting-context checks and a fresh
  `ems_identity_comparison`). Implemented the walk route: `walk_milestone_commits` (a pure
  traversal over injected `read_parents`/`is_ancestor` callables), `_read_commit_parents` and
  `_is_ancestor_of` (the only two call sites of `stream_git_object_provider._run_git`),
  `remote_tracking_refs`, and `measure_merges`/`measure_pushes` (both rung 2, sharing one walk via
  `measure_counters`). Measured live against this repository: 367 commits from HEAD
  (`dd00f660e0`) back to `BASELINE_COMMIT` (`85ddb92825`), 0 merge commits, one boundary commit
  (`bf8ce1a437`, the pre-registered first post-`v2.1` commit) -- agreeing exactly with
  `git rev-list --count`/`--count --merges`. `PUSHES` measured 0 (no `refs/remotes/*` ref
  contains the boundary commit or HEAD), confirmed non-vacuous by a throwaway-repository control
  that creates such a ref and observes the count flip to 1, then back to 0 once deleted.
  `reconciliation_evidence.departures` now carries the `subprocess_route` entry recording that
  PUSHES/MERGES depart from 19-CONTEXT.md's earlier sole-subprocess-route statement.
- **Task 2 -- mutation kills for every predicate conjunct, precedence, and non-gating.** Created
  `tests/test_demo0_summary_mutation_kills.py` with eighteen named mutants (`M19-01`..`M19-18`)
  against `hayes_verify.demo0_summary`'s `derive_terminal_status`, `TERMINAL_BLOCKING_REASONS`,
  and `_semantic_contradictions`. Twelve "input" mutants (population, and each of the five
  counters at both `NONZERO` and `UNRESOLVED`, plus a lax-type-check variant proving `False`
  cannot slip past the counter type guard) each swap `derive_terminal_status` for a version that
  forces or ignores exactly the field under test. Four "ordering" mutants share a single reversed
  `TERMINAL_BLOCKING_REASONS`, proving three distinct precedence claims (population outranks a
  nonzero counter; a nonzero counter outranks an unresolved one; within a tier, section 17's
  declared counter order decides) plus the pinned-order check itself. Two "function" mutants
  prove a wholesale population-ignoring reimplementation is still caught by `M19-01`'s own
  assertion, and that `_semantic_contradictions` forced to `[]` is caught by
  `test_demo0_terminal_gate_no_ruling.py`'s own writer-disagreement test invoked in-process.
  Every mutant was run once, uncaught, through `observe_red` before being trusted; all eighteen
  verbatim failure lines are recorded in `19-MUTATION-LEDGER.md`'s "Observed RED" section.
- Measured, recorded against the plan's own pre-registration: `TOP_MATCH True`,
  `DEPARTURES ['subprocess_route']`, `STATUS BLOCKED LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` --
  unchanged from plan 19-01's prediction, because `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` sits
  ahead of every `PUSHES`/`MERGES` reason in `TERMINAL_BLOCKING_REASONS` regardless of which
  route was chosen for those two counters (19-02's own section 1.3 observation, now confirmed by
  a real build).

## Task Commits

1. **Task 1: The audited counters, the developer's PUSHES/MERGES route, the recorded departure,
   and the reach proof** - `2ac403ff19` (feat)
2. **Task 2: Mutation kills for every predicate conjunct, the precedence order, and the
   non-gating proof** - `10b1980d17` (test)

_Note: both tasks carry `tdd="true"`; this repository's `workflow.tdd_mode` is not configured and
the plan's own frontmatter is `type: execute` (not `type: tdd`), so the formal `gsd_run check
tdd-red-evidence` plan-level gate does not apply -- the same disposition every prior Phase 19
SUMMARY recorded. Both tasks' explicit "observed RED first" requirements were followed literally
and are documented above and in `19-MUTATION-LEDGER.md`'s Observed RED section._

## Files Created/Modified

- `tests/test_demo0_summary_mutation_kills.py` - the eighteen-mutant registry, `Mutant`,
  `apply_constant_mutant`, `LEDGER_PATH`, `observe_red`, and eight tests
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md` -
  the M19-01..M19-18 table and its Observed RED section
- `src/hayes_verify/demo0_summary.py` - `measure_live_assessments_executed`,
  `measure_external_repositories_modified`, `walk_milestone_commits`, `_read_commit_parents`,
  `_is_ancestor_of`, `remote_tracking_refs`, `_default_walk`, `measure_merges`, `measure_pushes`,
  `DEPARTURES`, and `measure_counters` rewired to call all five
- `generated/demo/demo_0_summary.json` - regenerated: all five counters now audited, `departures`
  carries `subprocess_route`
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` - regenerated (override 16's
  regeneration rule)
- `schemas/demo0_summary.schema.json` - `departures` widened to `{key, statement}` objects
  (disclosed deviation, see Decisions Made)
- `tests/test_demo0_summary.py` - the Task 1 counter-ladder, reach-proof, and walk-route tests
- `tests/test_demo0_summary_schema.py` - four departure-shape negative-control tests (disclosed
  deviation)
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md`
  - section 3 appended (append-only; section 2 unchanged)

## Decisions Made

See `key-decisions` in the frontmatter for the five decisions made during execution (the schema
widening and its own negative controls, the rung-2 command-shape reuse, the mutation-harness
uniform-swap design, and the shared-mutation precedence proof for M19-13/14/15).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 2 - Missing Critical Functionality] `departures` schema shape could not hold the
required object literal**
- **Found during:** Task 1, writing the `subprocess_route` departure entry
- **Issue:** `schemas/demo0_summary.schema.json`'s `departures` field was `{"type": "array",
  "items": {"type": "string"}}`, but the task's own action text specifies
  `departures` gains `{"key": "subprocess_route", "statement": "..."}` -- an object -- and the
  task's own acceptance command does `x['key'] for x in departures`, which raises `TypeError`
  against a bare string. `write_summary` validates against the schema before writing, so this
  would have made it impossible to ever build a summary with the required departure.
- **Fix:** Widened `departures` to `{"type": "array", "items": {"$ref": "#/$defs/departure_entry"}}`
  with a new `departure_entry` `$def` (`{key, statement}`, both required, `additionalProperties:
  false`). Added four negative-control tests to `tests/test_demo0_summary_schema.py`.
- **Files modified:** `schemas/demo0_summary.schema.json`, `tests/test_demo0_summary_schema.py`
  (both outside Task 1's declared five-file set -- disclosed here per plan-checker guidance on
  undeclared-file deviations)
- **Verification:** `write_summary` succeeds with the object-shaped departure; all four new
  negative-control tests pass; `test_a_departure_is_recorded_for_the_subprocess_route` confirms
  the committed shape
- **Committed in:** `2ac403ff19` (Task 1 commit)

**2. [Rule 1 - Bug] A new test's own docstring tripped the Phase 15 bare-`python`/bare-`pytest`
scanner**
- **Found during:** the first full DEMO-0 regression run after Task 2
- **Issue:** `tests/test_demo0_phase_governance.py::test_no_phase_fifteen_plan_invokes_a_bare_python`
  scans every `tests/test_demo0_*.py` file (T-15-18/GC-WR-08's widened scope, WR-12) for an
  unbound interpreter or test-runner invocation. `test_demo0_summary_mutation_kills.py`'s own
  docstring prose read `"...so a bare \`pytest tests/test_demo0_summary_mutation_kills.py\`
  collection..."` -- a command-shaped `pytest <path>` string the detector correctly caught, since
  it is textually indistinguishable from a real unbound invocation.
- **Fix:** Reworded the docstring to describe the same property ("an unparametrized collection of
  this whole file") without a command-shaped `pytest <path>` string.
- **Files modified:** `tests/test_demo0_summary_mutation_kills.py`
- **Verification:** `tests/test_demo0_phase_governance.py` (all 12 tests) passes; the full 928-test
  regression re-run afterward showed 0 failed
- **Committed in:** `10b1980d17` (Task 2 commit -- the file was not yet committed when this was
  caught, so no separate fix commit was needed)

---

**Total deviations:** 2 auto-fixed (1 missing critical functionality, 1 self-introduced-and-
self-corrected bug). **Impact:** Both were necessary for the plan's own stated requirements
(the departure literal, and a clean phase-wide regression) to hold; neither expanded scope beyond
what Task 1/Task 2 already declared in substance, only in file count.

## Issues Encountered

- **Two watchdog-safe full regressions.** The first full regression (before the docstring fix)
  ran 918.37s and surfaced the one phase-governance false-positive-shaped hit above; the second
  (after the fix) ran 1128.73s and reported `928 passed` with 0 failed. Both were launched with
  `run_in_background: true`, output redirected to the session scratchpad, and polled via repeated
  short reads rather than blocking the tool call itself -- per this plan's own orchestrator note
  about the ~59s-per-build commit walk and the prior plans' watchdog-interruption history. No
  second pytest process was ever started against `.pytest-temp-19` while either background run
  was still alive.
- **A transient false-positive CR-byte reading.** Piping `git cat-file blob <sha>` or
  `git show HEAD:<path>` through `grep -c $'\r'` inside this Git-Bash session reported large,
  spurious CR counts for every committed file (a Git-Bash pipe text-mode artifact, not a real
  defect) -- redirecting the same blob to a file and reading it with Python's `read_bytes()`
  confirmed 0 CR bytes in every committed file, matching the working-tree bytes checked before
  staging. Documented here so a later session does not re-diagnose the same tooling quirk as a
  real line-ending regression.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- All five `DEMO_0_STATUS` counters are now fully audited and measured; no counter remains at
  `COUNTER_EVIDENCE_NOT_YET_AUDITED`. A later plan reading `generated/demo/demo_0_summary.json`
  can rely on `reconciliation_evidence.counter_evidence` being complete and self-consistent.
- The terminal predicate's non-inertness, precedence pinning, and `demo_eligible_count` non-gating
  are now mutation-proven, not merely asserted -- a later plan changing `derive_terminal_status`
  or `TERMINAL_BLOCKING_REASONS` will need to keep `19-MUTATION-LEDGER.md` and
  `test_demo0_summary_mutation_kills.py::_MUTANTS` in sync (the ledger-matching test enforces
  this).
- `schemas/demo0_summary.schema.json`'s `departures` shape is now `{key, statement}` objects; any
  later plan adding a second departure entry should follow that shape.
- No blockers. `.planning/STATE.md`, `.planning/ROADMAP.md`, and `.planning/REQUIREMENTS.md` were
  not touched by this plan, per repository override 7 and this execution's explicit instruction --
  the orchestrator owns those writes at phase close. No `state.*` helper, `roadmap.*` mutator,
  `requirements.mark-complete`, or `phase.complete` was called. No piped pytest judgement was used
  to determine pass/fail (pytest's own summary line was read from the redirected log file in
  every case). No full-suite run was performed (that belongs to plan `19-09` alone, per override
  3) -- both regressions were scoped to `tests/test_portfolio_enforced_claim_gate.py` plus every
  `tests/test_demo0_*.py`. The closed Phase 15-18 surface (`demo0_git_reader.py`,
  `stream_git_object_provider.py`, and their pinned tests) is unchanged
  (`git log --oneline 1f1d46ed45..HEAD -- <those five paths>` prints nothing). Nothing in
  `../ems` was written, staged, fetched, or configured.

## Self-Check: PASSED

- `src/hayes_verify/demo0_summary.py` FOUND
- `generated/demo/demo_0_summary.json` FOUND
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` FOUND
- `schemas/demo0_summary.schema.json` FOUND
- `tests/test_demo0_summary.py` FOUND
- `tests/test_demo0_summary_schema.py` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md` FOUND
- `tests/test_demo0_summary_mutation_kills.py` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md` FOUND
- Commit `2ac403ff19` FOUND in `git log --oneline --all`
- Commit `10b1980d17` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD` (Task 2 commit) lists exactly two files; Task 1 commit
  (`2ac403ff19`) lists exactly seven files, no deletions
- CR bytes confirmed 0 in every committed blob (via `git cat-file blob <HEAD:path>` redirected to
  a file and read with Python `read_bytes()` -- see Issues Encountered for the piped-grep
  false-positive this avoided)
- `IDS 18 M19-01 M19-18` confirmed against the committed ledger
- `git log --oneline 1f1d46ed45..HEAD -- src/hayes_verify/demo0_git_reader.py
  src/hayes_verify/stream_git_object_provider.py tests/test_demo0_git_reader.py
  tests/test_stream_git_object_provider.py tests/test_stream_mutation_proof.py` prints nothing

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-14*
