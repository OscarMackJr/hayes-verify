---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 03
subsystem: reconciliation-tooling
tags: [demo0-summary, partition-integrity, provenance, jsonschema, phase-19]

requires:
  - phase: 19-01
    provides: hayes_verify.demo0_summary (the summary builder, its writer guards, and the CLI), schemas/demo0_summary.schema.json, generated/demo/demo_0_summary.json, docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
  - phase: 19-02
    provides: the counter-evidence audit and the developer's PUSHES/MERGES route decision (context only -- not implemented here)
provides:
  - "control_id_integrity: refuses a repeated, unknown or uncovered control ID before any derivation over the matrix rows runs"
  - "partition_mapping_gaps / partition_integrity: the state-to-list mapping proven total over all nine machine-support states and both eligibility values, and the two partition lists proven disjoint and covering with the human-review list proven cross-cutting"
  - "KEY_PROVENANCE_SOURCES / resolve_provenance_value / provenance_mismatches: a per-key provenance declaration over all 39 non-exempt summary keys, each re-resolvable against current input bytes, live spec text and live repository state"
  - "derive_figures / parse_section_seven_conditions: reconciliation_evidence.derived_figures, nine report-supporting aggregates read from already-loaded sources"
  - "schemas/demo0_summary.schema.json: key_provenance and derived_figures definitions with negative controls"
affects: [19-04, 19-05, 19-06, 19-07, 19-08, 19-09]

actuals:
  tokens: 34219
  tasks: 2
  commits: 2
  plan_head_before: e45b3510115ca230e2fd93cff9d3c0630692cc96

tech-stack:
  added: []
  patterns:
    - "control_id_integrity's three-check order (repeated, then unknown, then not-covered) runs before any row-based derivation, mirroring the population gate's own refusal-order discipline"
    - "partition_mapping_gaps is called first inside derive_partition_lists, so a mutated/incomplete mapping is caught before any row is classified against it -- structure checked before behavior"
    - "The provenance declaration is a flat list of {key, source_kind, citation, derivation} dicts dispatched by a five-way source_kind, with GIT_READ deliberately routed around the generic resolver into provenance_mismatches's own live-repository comparison -- because a GIT_READ value cannot be resolved from already-loaded input bytes"
    - "derive_figures takes one assembled input bag (matrix rows, spec text, the two Phase 18 matrices, and the summary's own already-computed list values) rather than five separate parameters, so the same bag shape serves both build_summary and the provenance resolver's re-derivation path"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_summary.py
    - schemas/demo0_summary.schema.json
    - generated/demo/demo_0_summary.json
    - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
    - tests/test_demo0_summary.py
    - tests/test_demo0_summary_schema.py
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md

key-decisions:
  - "hayes_verify_commit's GIT_READ provenance rule (\"an ancestor of, or equal to, live HEAD\") is checked via stream_git_object_provider.anchor_status -- a v2.0 module reused read-only, not modified, and not part of the closed Phase 15-18 surface override 9 names. demo0_git_reader deliberately dropped merge-base (\"AUTH-01 needs no ancestry check\"), and it is a closed file; anchor_status's is_ancestor_of_head field already exists, is read-only, and returns true for commit == HEAD (a commit is its own ancestor), so it needed no new capability and no modification to any closed module."
  - "The five DEMO_0_STATUS counters are classified as GIT_READ provenance entries (not DERIVED), so provenance_mismatches checks them via a fresh measure_counters(...) call rather than through the generic ARTIFACT_POINTER/DERIVED resolver -- resolve_provenance_value's fixed (entry, *, inputs, spec_text, summary) signature has no repository_root parameter, and SOURCE_CONTROL_SEMANTICS_CHANGED's measurement genuinely needs one."
  - "CONTROL_POPULATION's DERIVED provenance citation points at the whole control_support_matrix.json record (root pointer '#/'), not at a specific field, because derive_control_population(matrix) takes the full matrix object as its argument, not a single value."
  - "Each of Task 1's and Task 2's two commits was built by writing the full, final module/test/schema content once, then mechanically removing Task 2's additions (via exact-string edits, verified by diff and a full test run) to produce a clean Task-1-only intermediate for the first commit, before restoring the removed content for the second. This kept each commit's diff scoped to its own task's declared files without hand-rewriting the same code twice, and is disclosed here since it is not the literal apply-then-extend order the plan narrates."

requirements-completed: [OUT-03, AUTH-01, TEST-02]

coverage:
  - id: D1
    description: "The two partition lists (demo_eligible_control_ids, unsupported_for_demo) are built from a mapping proven total over all nine machine-support states and both eligibility values, are proven disjoint and covering over the committed matrix, and human_review_control_ids is proven a cross-cutting subset that may overlap either partition list -- with EMS-CTRL-001 verified in both human_review_control_ids and unsupported_for_demo"
    requirement: OUT-03
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_state_to_list_mapping_is_total_over_all_nine_states_and_both_eligibility_values"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_partition_lists_are_disjoint_and_cover_all_controls"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_human_review_list_is_a_subset_and_may_overlap_the_unsupported_list"
        status: pass
      - kind: integration
        ref: "acceptance command: DISJOINT True COVER True SUBSET True DIFF ['EMS-CTRL-001'] OVERLAP_001 True"
        status: pass
    human_judgment: false
  - id: D2
    description: "control_id_integrity refuses an injected unknown control ID, a dropped control ID, and a duplicated row, each with its own named reason and exit code, and each refusal writes no output file"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_a_dropped_control_id_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_a_duplicated_row_control_id_is_refused"
        status: pass
    human_judgment: false
  - id: D3
    description: "Every one of the 39 non-exempt summary keys (30 top-level plus 9 derived_figures members) has exactly one provenance entry, and every entry resolves to a value equal to the one the committed summary emits; a stale value (machine_ready_count off by one) is independently detected"
    requirement: OUT-03
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_every_top_level_key_has_exactly_one_provenance_entry"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected"
        status: pass
      - kind: integration
        ref: "acceptance command: MISMATCHES [] against generated/demo/demo_0_summary.json"
        status: pass
    human_judgment: false
  - id: D4
    description: "AUTH-01's EMS identity comparison is precise (exact 40-hex string equality, a 39-character prefix or an uppercase copy both flagged diverged) and never refuses on divergence; an unresolvable EMS repository root does refuse and writes nothing"
    requirement: AUTH-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_commit_identities_compare_as_exact_forty_hex_strings"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_divergence_is_flagged_and_never_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_an_unresolvable_ems_repository_is_refused"
        status: pass
    human_judgment: false
  - id: D5
    description: "Regression: no existing DEMO-0 test or portfolio-gate test broke. 868 passed after Task 1, 883 passed after Task 2 (tests/test_portfolio_enforced_claim_gate.py plus every tests/test_demo0_*.py); line-length regression gate 8 passed"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19"
        status: pass
    human_judgment: false

duration: ~150min
completed: 2026-09-14
status: complete
---

# Phase 19 Plan 03: Partition Integrity, Control-ID Integrity, and Per-Key Provenance Summary

**The three control-ID lists are now proven -- not merely asserted -- to mean what their names say (a total nine-state mapping, disjoint partition coverage, and an explicitly cross-cutting human-review list), and every one of the summary's 39 non-exempt keys carries a provenance entry that re-resolves to its emitted value against live input bytes, spec text and repository state.**

## Performance

- **Duration:** ~150 min (exact wall-clock start was not captured by this session; the two full DEMO-0 regression runs alone measured 679s and 625s)
- **Tasks:** 2
- **Files modified:** 7 total across both commits (5 in Task 1, 7 in Task 2, with 5 files touched by both)
- **Commits:** 2 (`1028fe75ee`, `c70a9f78a1`)

## Accomplishments

- **Task 1 -- the partition, control-ID integrity (D19-28, D19-30..D19-34).**
  `partition_mapping_gaps` proves `SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY` total over all nine
  machine-support states times both eligibility values (18 combinations); `derive_partition_lists`
  calls it first and raises `Demo0SummaryInvalidError` on any gap, then raises
  `Demo0SummaryRefusedError` (`INPUT_SEMANTICALLY_CONTRADICTORY`) on a row landing on the
  contradiction sentinel. `control_id_integrity` refuses `CONTROL_ID_DUPLICATED`,
  `CONTROL_ID_UNKNOWN`, or `CONTROL_ID_NOT_COVERED` (checked in that order) before any derivation
  runs, and `build_summary` calls it immediately after loading the matrix rows.
  `partition_integrity` checks the two partition lists for overlap, exact coverage of
  `EXPECTED_CONTROL_IDS`, and internal duplication, plus `human_review_control_ids` as a subset
  (deliberately never compared against either partition list, per D19-33) -- wired into
  `_semantic_contradictions` so a corrupted partition also blocks the writer.
  `RUNTIME_GAP_STATUSES_TO_CLOSE` (a `frozenset`) was replaced with `RUNTIME_GAP_STATUS_TO_CLOSE`
  (a `dict[str, bool]` built from `GAP_STATUSES`), and `derive_runtime_gaps_to_close` now refuses
  a status outside that mapping rather than silently dropping it.
- **Task 2 -- per-key provenance, derived figures, AUTH-01 precision (D19-19, D19-20).**
  `KEY_PROVENANCE_SOURCES` declares one entry per emitted key except `schema_version`,
  `next_gate_record` and `reconciliation_evidence` (30 top-level keys), plus one per
  `derived_figures` member (9), for 39 total. `resolve_provenance_value` resolves
  `ARTIFACT_POINTER`/`DERIVED`/`SPEC_SECTION`/`PREDICATE` entries against already-loaded input
  bytes, spec text, and the summary's own population/counters; `GIT_READ` entries are checked
  separately by `provenance_mismatches` against one fresh `measure_repository_identities` +
  `measure_counters` call. `derive_figures` builds nine aggregates (condition/human-review/
  runtime-evidence/reuse/gap-status/blocking-reason counts, the human-review projection
  difference, and `list_lengths`) from an assembled input bag. The schema's `key_provenance` and
  `derived_figures` definitions were added with `additionalProperties: false` throughout and two
  negative controls.
- Measured, recorded against the plan's pre-registered acceptance criteria: `DISJOINT True COVER
  True SUBSET True`, `DIFF ['EMS-CTRL-001']`, `OVERLAP_001 True`; `MISMATCHES []` for
  `provenance_mismatches` over the committed summary; `UNCOVERED []` for the top-level-key
  coverage check. `DEMO_0_STATUS`/`BLOCKING_REASON` are unchanged from plan 19-01
  (`BLOCKED` / `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`) -- this plan hardens integrity and
  provenance, it does not touch the counter ladder.

## Task Commits

1. **Task 1: The partition -- a total state mapping, disjoint coverage, a cross-cutting
   human-review list, and control-ID integrity** - `1028fe75ee` (feat)
2. **Task 2: Per-key provenance, derived figures, and the AUTH-01 re-measurement with its
   boundary and precision edges** - `c70a9f78a1` (feat)

_Note: both tasks carry `tdd="true"`; this repository's `workflow.tdd_mode` is not configured and
the plan's own frontmatter is `type: execute` (not `type: tdd`), so the formal `gsd_run check
tdd-red-evidence` plan-level gate does not apply -- the same disposition 19-01-SUMMARY.md recorded.
Each task's explicit "observe RED first" instructions were followed literally: the injected
defects were run uncaught before the corresponding pytest assertions were written or trusted, and
both commands plus their verbatim output are recorded in `19-RED-OBSERVATIONS.md` under
"Plan 19-03 Task 1" and "Plan 19-03 Task 2". Tests and implementation were written and committed
together per task, as in 19-01._

## Files Created/Modified

- `src/hayes_verify/demo0_summary.py` - `control_id_integrity`, `partition_mapping_gaps`,
  `partition_integrity`, `RUNTIME_GAP_STATUS_TO_CLOSE`, `KEY_PROVENANCE_SOURCES`,
  `resolve_provenance_value`, `provenance_mismatches`, `derive_figures`,
  `parse_section_seven_conditions`, and the three new refusal-reason constants
- `schemas/demo0_summary.schema.json` - `key_provenance_entry` and `derived_figures` `$defs`,
  wired into `reconciliation_evidence`'s required/properties
- `generated/demo/demo_0_summary.json` - regenerated twice (once per task), now carrying
  `reconciliation_evidence.key_provenance` (39 entries) and `.derived_figures` (9 members)
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` - regenerated twice (override 16's
  regeneration rule: a `hayes_verify_commit` shift in the summary always regenerates the report in
  the same commit)
- `tests/test_demo0_summary.py` - 16 Task 1 tests + 13 Task 2 tests, added to the 2 already
  present from plan 19-01
- `tests/test_demo0_summary_schema.py` - 2 new negative controls
  (`test_a_provenance_entry_with_an_unknown_source_kind_is_rejected`,
  `test_a_derived_figure_outside_the_declared_members_is_rejected`)
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` -
  two new sections, "Plan 19-03 Task 1" and "Plan 19-03 Task 2"

## Decisions Made

- **`stream_git_object_provider.anchor_status` reused for the `hayes_verify_commit`
  ancestor-or-equal check.** `demo0_git_reader` (the phase's sanctioned git-reading module)
  deliberately dropped the `merge-base` verb, with its own docstring stating "AUTH-01 needs no
  ancestry check" -- true for AUTH-01's EMS identity comparison, but this plan's provenance rule
  for `hayes_verify_commit` (D19-19) does need one: the summary is committed after it is built, so
  live HEAD always moves past the committed value, and a plain equality check would flag every
  post-commit run as stale. `stream_git_object_provider.py` is a pre-existing, read-only v2.0
  module (not part of the Phase 15-18 closed surface override 9 names) whose `anchor_status`
  already exposes `is_ancestor_of_head` via `git merge-base --is-ancestor <commit> HEAD` -- git
  treats a commit as its own ancestor, so this single call also covers the equality case. Reused
  read-only; neither it nor its allowlist was modified.
- **The five `DEMO_0_STATUS` counters are `GIT_READ` provenance entries, not `DERIVED`.**
  `resolve_provenance_value`'s signature (`entry, *, inputs, spec_text, summary`) has no
  `repository_root` parameter, and `SOURCE_CONTROL_SEMANTICS_CHANGED`'s measurement is a live
  re-run of two repository-state checks that needs one. Routing all five counters through
  `provenance_mismatches`'s own `GIT_READ` branch (which does have `hayes_repository_root`) keeps
  the resolver's signature uniform across all 39 entries rather than special-casing one kind's
  parameter list.
- **`CONTROL_POPULATION`'s citation pointer is the matrix's root (`#/`), not a specific field.**
  `derive_control_population(matrix)` reads `matrix["validation"]["UNIQUE_CONTROL_IDS"]`
  internally but takes the whole matrix object as its parameter, so the provenance pointer that
  feeds the derivation must resolve to the whole record, not a pre-extracted scalar.
- **Each task's commit was built by writing the full final state once, then temporarily removing
  the other task's additions to produce a clean intermediate.** The plan's must_haves and the
  file-set overlap between Task 1 and Task 2 (both touch `demo0_summary.py`,
  `generated/demo/demo_0_summary.json`, the report, `tests/test_demo0_summary.py`, and
  `19-RED-OBSERVATIONS.md`) meant the two tasks' code is genuinely interleaved inside single
  functions (`build_summary`, `_semantic_contradictions`). Rather than hand-author two divergent
  versions of the same logic, the full Task 1+Task 2 implementation was written and verified
  first, then Task 2's additions (the provenance section, its schema definitions, its tests) were
  mechanically extracted via exact-string removal into a saved chunk, the resulting Task-1-only
  state was regenerated and independently verified (18 tests, then the full 868-test DEMO-0
  regression) and committed, and the saved chunk was then restored verbatim for Task 2's commit
  (regenerated, independently verified at 883 tests, and committed). This produced two commits
  each scoped to exactly its own task's declared files, verified by `git show --name-status`
  after each commit, with no hand-duplicated logic between them.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Raw Python heredoc scripts introduced CRLF line endings on Windows**
- **Found during:** the Task-1/Task-2 commit-splitting work described above
- **Issue:** `Path.write_text(text, encoding="utf-8")` without `newline="\n"` translates `"\n"` to
  `os.linesep` on Windows, so the scripts used to slice/restore `demo0_summary.py`,
  `tests/test_demo0_summary.py`, `schemas/demo0_summary.schema.json`, and
  `19-RED-OBSERVATIONS.md` silently introduced CRLF bytes (up to 1169 in one file) -- exactly the
  hazard CLAUDE.md override 14 and 19-CONTEXT.md's code_context section both name.
- **Fix:** Every affected file's bytes were read back, `b"\r\n"` replaced with `b"\n"`, and
  rewritten with `write_bytes` before staging. Verified 0 CR bytes in all five affected files
  before either commit.
- **Files modified:** the same five files (a working-tree fix, not a separate commit -- caught and
  corrected before staging either task's commit)
- **Verification:** byte-level CR count printed as 0 for every affected file; both commits'
  `git show --name-status` confirmed only the intended files
- **Committed in:** folded into `1028fe75ee` and `c70a9f78a1` (the fix predates both commits)

---

**Total deviations:** 1 auto-fixed (1 bug, self-introduced and self-corrected during execution,
never reached a commit). **Impact:** None on the shipped commits -- both are byte-clean LF, caught
before staging.

## Issues Encountered

- **Watchdog-safe long test runs.** Both DEMO-0 regression runs (679s and 625s) were launched with
  `run_in_background: true`, output redirected to the session scratchpad, and polled rather than
  awaited in the foreground -- per the orchestrator's own note about the prior plan's watchdog
  interruption.
- None beyond the self-corrected CRLF issue above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- The three control-ID lists (`demo_eligible_control_ids`, `unsupported_for_demo`,
  `human_review_control_ids`) are now proven total, disjoint/covering, and cross-cutting
  respectively -- a later plan reading them can rely on that shape rather than re-verifying it.
- Every summary key's provenance is declared and independently re-resolvable; a later plan adding
  a new top-level key must add its own `KEY_PROVENANCE_SOURCES` entry or
  `test_every_top_level_key_has_exactly_one_provenance_entry` will fail.
- `reconciliation_evidence.derived_figures` is available for the report generator (plan `19-05`)
  to cite directly rather than re-deriving the same aggregates a second time.
- No blockers. `.planning/STATE.md`, `.planning/ROADMAP.md`, and `.planning/REQUIREMENTS.md` were
  not touched by this plan, per repository override 7 and this execution's explicit instruction --
  the orchestrator owns those writes at phase close. No `state.*` helper, `roadmap.*` mutator,
  `requirements.mark-complete`, or `phase.complete` was called. No piped pytest judgement was used
  to determine pass/fail (pytest's own summary line was read from the redirected log file in every
  case). No full-suite run was performed (that belongs to plan `19-09` alone, per override 3).
  Nothing in `../ems` was written, staged, fetched, or configured.

## Self-Check: PASSED

- `src/hayes_verify/demo0_summary.py` FOUND
- `schemas/demo0_summary.schema.json` FOUND
- `generated/demo/demo_0_summary.json` FOUND
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` FOUND
- `tests/test_demo0_summary.py` FOUND
- `tests/test_demo0_summary_schema.py` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` FOUND
- Commit `1028fe75ee` FOUND in `git log --oneline --all`
- Commit `c70a9f78a1` FOUND in `git log --oneline --all`
- `provenance_mismatches` over the committed `generated/demo/demo_0_summary.json` returns `[]`
- `git status --porcelain --untracked-files=no` after both commits shows only the pre-existing,
  unrelated Wave 2D modifications (`examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`)
  -- none of this plan's own paths

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-14*
