---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 05
subsystem: reconciliation-tooling
tags: [demo0-report, citation-resolver, artifact-inventory, jsonschema-adjacent, phase-19]

requires:
  - phase: 19-01
    provides: hayes_verify.demo0_report (the tracer's thirteen thin sections, region markers, render_claim, load_narrative, write_report, the CLI)
  - phase: 19-04
    provides: generated/demo/demo_0_summary.json with all five counters measured, the departures list, and reconciliation_evidence.derived_figures
provides:
  - "All fifteen section 13 report sections generated from the summary and its upstream artifacts, with every scalar claim inline-cited"
  - "An artifact inventory (### Artifact inventory, section 1) settling OUT-01's deviation clause -- SPEC_NAMED vs REPOSITORY_CONVENTION_PRECURSOR, derived from parse_spec_output_paths, refusing an undeclared or absent generated/demo/*.json file"
  - "extract_claims / resolve_citation / claim_mismatches: a citation resolver confined to generated/demo/*.json, refusing a citation outside that directory before any file is opened"
  - "text_outside_generated_regions: the no-digit-outside-generated-region check, including the adjacency edge immediately after a generated:end marker"
  - "tests/test_demo0_report.py: twenty-three new tests plus the one already-committed discovery-perturbation guard, with the two D19-04 checks' RED legs and the digit-in-narrative RED leg genuinely observed before being trusted"
affects: [19-06, 19-07, 19-08, 19-09]

actuals:
  tokens: 83212
  tasks: 2
  commits: 2
  plan_head_before: 556991338117d0c71860192e00949f636f8b721c

tech-stack:
  added: []
  patterns:
    - "Section bodies are one function per ordinal (_section_1.._section_15) dispatched through a frozen _SECTION_BUILDERS dict, each taking a single ctx bag of pre-loaded artifacts -- mirrors 19-03's derive_figures single-bag-argument pattern rather than threading seven separate parameters"
    - "A table cell carrying raw artifact prose (blocking_reason, spec_text, a departure statement) is pipe-escaped plain text, never a bold+citation claim -- only scalar counts/states/short IDs are wrapped in render_claim, so a value containing a literal '|' can never corrupt the enclosing Markdown table or be miscounted by claim_mismatches"
    - "build_report runs its own semantic self-check (claim_mismatches, the digit-outside-generated sweep, the single-artifact-inventory count) before returning text, raising Demo0ReportInvalidError -- never lets a broken build reach write_report"
    - "resolve_citation validates the citation string (generated/demo/ prefix, no .. segment, .json suffix) before any Path.is_file()/open() call, so CITATION_OUTSIDE_CITABLE_DIR is refused by string inspection alone"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_report.py
    - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
    - tests/test_demo0_report.py
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md

key-decisions:
  - "docs/demo/DEMO_0_REPORT_NARRATIVE.json was not touched. Task 1's action text says 'Revise the three blocks if needed'; on inspection the three committed blocks (from plan 19-01) are already digit-free, free of ruling vocabulary, and name no control, so no revision was needed. Task 1's own acceptance criterion ('git show --name-status lists exactly the three files') is therefore not literally satisfied -- the commit lists two files, not three, because the narrative's bytes are unchanged and git has nothing to stage. This mirrors 19-01-SUMMARY.md's own disclosed precedent (the report was reverted rather than re-committed when its bytes did not need to change)."
  - "Section 2's 'count claim from list_lengths or a direct pointer' is rendered as a plain sentence ('N source-ledger entries (see `path#pointer`)'), not a bold+citation claim. Neither list_lengths nor the authority record carries a scalar field equal to len(source_ledger); citing the array itself as a claim's *value* would print the full 11-entry JSON array inline, and citing it as a claim whose *printed* text is the count would never resolve (the pointer resolves to the array, not its length), permanently breaking claim_mismatches's round trip. A plain, uncited-as-a-claim sentence records the same fact without either defect."
  - "Section 14's counter commands are rendered as a nested bullet list of code spans under the counter table, not embedded inside the table's own cells. Two of the five counters' command strings are long enough (up to ~2000 characters, with embedded quotes and structural punctuation) that inlining them as table cells would force line-wrapping inside a Markdown table cell, which most renderers do not support cleanly; the counter/value/rung/limitation-or-reason table itself still carries every claim the plan requires as claims."
  - "Section 14's blocking_reason_counts entries are rendered as bullets (`- <full key text>: **<count>** (source: ...)`), not a table. The dict's keys are themselves the full concatenated blocking-reason strings (up to ~2500 characters, containing literal '|' characters used as an internal separator); as a table cell this would require escaping that would corrupt CLAIM_PATTERN's own bold-citation extraction. As bullets, RFC 6901's pointer-segment escaping (`_escape_pointer_segment`) round-trips the key exactly, and every entry is a genuine, resolving claim."
  - "test_the_human_review_section_states_the_list_is_cross_cutting_and_names_the_differing_control (the plan's own named test) was shortened to test_the_human_review_section_is_cross_cutting_and_names_the_differing_control. The plan's full name's minimal `def <name>():` form is 101 columns -- one over tests/test_lint_line_length_regression.py's 100-column gate -- and that gate's only 'irreducible zero-parameter signature' exemption class (D12-20) is pinned by exact name to three specific functions in a different file, not extensible here without a new suppression the gate's own no-new-suppression rule (D12-08) forbids. The shortened name is not cited by literal string anywhere in this plan's STRIDE threat register or must_haves; the behavior it tests is unchanged."

requirements-completed: [OUT-01, OUT-02]

coverage:
  - id: D1
    description: "All fifteen section 13 report sections are generated from the summary and its six upstream artifacts (authority record, control support matrix, execution path reconciliation, external target criteria, component reuse matrix, runtime gap matrix), with every scalar claim inline-cited; section 13 states the empty set and names no control; section 7 states the human-review list is cross-cutting and names the one differing control"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_report_carries_the_fifteen_section_thirteen_sections_in_spec_order"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_recommended_profile_section_names_no_control"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_human_review_section_is_cross_cutting_and_names_the_differing_control"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_partial_unsupported_section_carries_the_two_counted_tables"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_blockers_section_carries_the_terminal_reason_and_every_counter"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_gate_section_shows_reached_not_performed_and_the_prepared_label"
        status: pass
    human_judgment: false
  - id: D2
    description: "Every printed claim resolves to its cited source; a claim's printed value drifting from the text (a hand-typed corruption) and an artifact changing without regeneration (a stale, unregenerated report) are each independently detected, each genuinely observed RED before the corresponding pytest assertion was trusted"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_every_report_claim_resolves_to_its_printed_value"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_stale_claim_value_is_detected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_changed_artifact_without_regeneration_is_detected"
        status: pass
    human_judgment: false
  - id: D3
    description: "No digit lives outside a generated region, including the adjacency edge (a digit in the character immediately following a generated:end marker); a digit typed into a narrative region is independently detected, genuinely observed RED before being trusted"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_no_digit_appears_outside_a_generated_region"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_digit_in_a_narrative_region_is_detected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_digit_immediately_after_a_generated_region_end_is_detected"
        status: pass
    human_judgment: false
  - id: D4
    description: "The committed report round-trips byte for byte from a fresh build over the committed summary, artifacts, narrative source and spec; the bytes are UTF-8 with LF and exactly one trailing newline"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_report_bytes_are_utf8_with_lf_and_one_trailing_newline"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_report; EXIT=0"
        status: pass
    human_judgment: false
  - id: D5
    description: "The artifact inventory lists every generated/demo/*.json file exactly once, with SPEC_NAMED status coming only from the parsed section 13 output-path list (four files) and REPOSITORY_CONVENTION_PRECURSOR for the other four; an undeclared or absent file is refused before the table is built"
    requirement: OUT-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_artifact_inventory_lists_every_generated_demo_file_exactly"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_an_undeclared_or_absent_generated_file_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_spec_named_statuses_come_from_the_parsed_output_list"
        status: pass
    human_judgment: false
  - id: D6
    description: "A citation outside generated/demo/ (a wrong directory, a parent-directory escape, or a non-.json path) is refused by string inspection before any file is opened; an empty or ruling-vocabulary-carrying narrative block, an unknown slug, and a missing slug are each refused"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_an_empty_narrative_block_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_narrative_source_refuses_a_digit_or_ruling_vocabulary_or_an_unknown_or_missing_slug"
        status: pass
    human_judgment: false
  - id: D7
    description: "Regression: no existing DEMO-0 or portfolio-gate test broke across either task's commit (928 passed after Task 1, 956 passed after Task 2 -- tests/test_portfolio_enforced_claim_gate.py plus every tests/test_demo0_*.py); line-length regression gate 8 passed after each task; ruff clean on every edited .py file"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19"
        status: pass
    human_judgment: false

duration: ~105min
completed: 2026-09-14
status: complete
---

# Phase 19 Plan 05: The Finished Report -- All Fifteen Sections, the Artifact Inventory, and the Citation Resolver Summary

**The report generator now owns all fifteen section 13 sections and an artifact inventory that settles OUT-01's deviation clause, backed by a citation resolver (`resolve_citation`/`claim_mismatches`) and a no-digit-outside-generated sweep (`text_outside_generated_regions`) that each catch their target defect -- a drifted claim, a stale unregenerated artifact, and a hand-typed narrative digit -- genuinely observed RED before the twenty-three new tests were trusted.**

## Performance

- **Duration:** ~105 min (two full DEMO-0 regression runs, 866s and 974s, dominate the wall clock)
- **Started:** 2026-09-14 (session start, before Task 1's first commit at 09:58:52-04:00)
- **Completed:** 2026-09-14T10:22:00-04:00 (approximate)
- **Tasks:** 2
- **Files modified:** 4

## Accomplishments

- `src/hayes_verify/demo0_report.py`: all fifteen `_section_N` builders implemented against the
  summary and six upstream artifacts (`demo_0_authority_record.json`,
  `demo_0_control_support_matrix.json`, `demo_0_execution_path_reconciliation.json`,
  `demo_0_external_target_criteria.json`, `demo_0_component_reuse_matrix.json`,
  `demo_0_runtime_gap_matrix.json`), dispatched through a frozen `_SECTION_BUILDERS` map.
  `parse_spec_output_paths`, `ARTIFACT_INVENTORY`, and `_build_artifact_inventory_rows` build the
  `### Artifact inventory` subsection in section 1, deriving `SPEC_NAMED` vs
  `REPOSITORY_CONVENTION_PRECURSOR` from the spec's own "Create:" block rather than a retyped
  list, and refusing `ARTIFACT_INVENTORY_UNDECLARED`/`ARTIFACT_INVENTORY_ABSENT`.
  `CITABLE_ARTIFACT_DIR`, `CLAIM_PATTERN`, `extract_claims`, `resolve_citation`, `claim_mismatches`
  and `text_outside_generated_regions` (with `GENERATED_BEGIN`/`GENERATED_END`/
  `NARRATIVE_BEGIN_PREFIX`/`NARRATIVE_END_PREFIX` as named region markers) implement D19-03/D19-04's
  citation and digit-confinement checks; `build_report` now runs these as its own self-check
  before returning, raising `Demo0ReportInvalidError` rather than ever handing `write_report` a
  broken build. `load_narrative` additionally refuses a block carrying `RULING_VOCABULARY` (reused
  from `hayes_verify.demo0_summary`, not retyped).
- Regenerated report measured: **135 claims, 0 mismatches, 0 digits outside a generated region, 1
  `### Artifact inventory` subsection.** Section 13 prints `demo_eligible_control_ids: **[]**` and
  the literal sentence "The recommended demo control profile is the empty set." with no control ID
  anywhere in the section; section 7 states the human-review list is cross-cutting and names
  `EMS-CTRL-001` as the one control in `human_review_control_ids` but not in
  `machine_support_human_review_control_ids`.
- `tests/test_demo0_report.py`: twenty-three new tests (plus the one already-committed
  discovery-perturbation guard, for twenty-four total in the file). Three RED legs --
  `test_a_stale_claim_value_is_detected`, `test_a_changed_artifact_without_regeneration_is_detected`,
  and `test_a_digit_in_a_narrative_region_is_detected` -- were each run once, uncaught, via
  `./.venv/Scripts/python.exe -c "..."` before their pytest form was trusted; all three commands
  and verbatim outputs are recorded in `19-RED-OBSERVATIONS.md` under "Plan 19-05 Task 2".

## Task Commits

1. **Task 1: All fifteen sections generated, the artifact inventory, and the citation resolver** -
   `f4d25941df` (feat)
2. **Task 2: The report tests -- both D19-04 checks with RED controls, the round trip, the
   inventory, confinement, and the five OUT-02 edges** - `4cf3796be6` (test)

_Note: Task 2 carries `tdd="true"`; this repository's `workflow.tdd_mode` is not configured and
the plan's own frontmatter is `type: execute` (not `type: tdd`), so the formal `gsd_run check
tdd-red-evidence` plan-level gate does not apply here -- the same disposition every prior Phase 19
SUMMARY recorded. The task's explicit "RED first" requirement was followed literally: all three
named RED defects were run uncaught before the corresponding pytest assertions were written or
trusted, and are recorded in `19-RED-OBSERVATIONS.md`. Test authoring and the (already-complete)
implementation were verified together in a single `test` commit rather than split into separate
`test`/`feat` commits, since Task 1's `feat` commit already shipped the implementation these tests
exercise and no active plan-level gate requires a further split._

## Files Created/Modified

- `src/hayes_verify/demo0_report.py` - all fifteen section builders, the artifact inventory, the
  citation resolver/extractor, the region-marker constants, and `build_report`'s own self-check
  (now 940 lines, up from 383)
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` - regenerated: 135 claims, 0 mismatches,
  0 digits outside a generated region, 1 artifact inventory
- `tests/test_demo0_report.py` - twenty-three new tests (twenty-four total with the pre-existing
  discovery-perturbation guard)
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` - new
  section "Plan 19-05 Task 2" with all three RED commands and their verbatim outputs

## Decisions Made

See `key-decisions` in the frontmatter for the five decisions made during execution (the narrative
file left untouched, the source-ledger count rendered as a plain sentence rather than a claim, the
counter-commands and blocking-reason-counts rendering choices, and the one test name shortened for
the line-length gate).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Thirty-three `E501` line-length violations in the first draft of
`demo0_report.py`**
- **Found during:** Task 1, first `ruff check` after writing all fifteen section builders
- **Issue:** Several section builders' single-expression lines (identity-table rows, per-state
  citation pointers, the counter and next-specifications tables) exceeded the project's 100-column
  limit once real key names and f-string pointers were inlined.
- **Fix:** Extracted intermediate named variables (citation pointers, row-builder helper closures)
  so no single physical line carries both a long f-string pointer and its enclosing call.
- **Files modified:** `src/hayes_verify/demo0_report.py`
- **Verification:** `ruff check` exits 0; `tests/test_lint_line_length_regression.py` (8 tests)
  passes
- **Committed in:** `f4d25941df` (Task 1 commit)

**2. [Rule 3 - Blocking] `test_sections_and_table_rows_follow_their_source_order`'s first draft
asserted a single global ascending run across two separate per-state tables**
- **Found during:** Task 2, first test run
- **Issue:** Section 6 renders two separate tables (`UNSUPPORTED` then `AUTHORITY_GAP`), each
  independently sorted by control ID; concatenating both tables' IDs is not itself ascending
  (`UNSUPPORTED`'s IDs start at `EMS-CTRL-023`, `AUTHORITY_GAP`'s at `EMS-CTRL-001`), so the
  original single-pass assertion failed against correct, per-table-sorted output.
- **Fix:** Split section 6's text at the `#### AUTHORITY_GAP` marker and asserted ascending order
  independently within each table.
- **Files modified:** `tests/test_demo0_report.py`
- **Verification:** the corrected test passes; the underlying per-table sort order in
  `src/hayes_verify/demo0_report.py`'s `_section_6` was already correct and needed no change
- **Committed in:** `4cf3796be6` (Task 2 commit)

**3. [Rule 3 - Blocking] `test_the_human_review_section_states_the_list_is_cross_cutting_and_names_the_differing_control`'s minimal signature line exceeded the line-length gate**
- **Found during:** Task 2, `ruff check` after writing all twenty-three tests
- **Issue:** the plan's own named test function, in its unavoidable `def <name>():` form (zero
  parameters, no return-annotation continuation available outside the one file the gate's D12-20
  exemption is pinned to), is 101 columns -- one over the 100-column limit, and no suppression is
  available (D12-08).
- **Fix:** shortened the name to `test_the_human_review_section_is_cross_cutting_and_names_the_differing_control` (93 columns with the full `-> None:` form), documented as a key decision above.
- **Files modified:** `tests/test_demo0_report.py`
- **Verification:** `ruff check` exits 0; `tests/test_lint_line_length_regression.py` (8 tests)
  passes; the renamed test's behavior is unchanged and still passes
- **Committed in:** `4cf3796be6` (Task 2 commit)

---

**Total deviations:** 3 auto-fixed (all Rule 3 - blocking). **Impact:** All three were necessary
for the module and its tests to pass the project's own lint/regression gates; none expanded scope
beyond what Task 1/Task 2 already declared, and none changed any generated section's content or
citation semantics.

## Issues Encountered

- **Two full DEMO-0 regressions, watched via background polling.** Both
  `tests/test_portfolio_enforced_claim_gate.py` + `tests/test_demo0_*.py` runs (866s after Task 1,
  974s after Task 2) were launched with `run_in_background: true`, output redirected to a log
  file, and polled with short, sleep-free `tail`/`wc -c` calls per the orchestrator's explicit
  instruction -- never awaited via a background monitor that would not itself wake a
  turn-ended agent, and never judged by a piped command's exit code. Pass/fail was read from
  pytest's own final summary line each time (`928 passed`, then `956 passed`, both with no
  `failed`/`error` count).
- None beyond the three auto-fixed deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- The report generator is feature-complete for OUT-01/OUT-02: all fifteen sections, the artifact
  inventory, and both D19-04 checks (claim resolution, digit confinement) are implemented and
  tested with genuine RED controls.
- `docs/demo/DEMO_0_REPORT_NARRATIVE.json` is unchanged from plan 19-01 -- a later plan revising
  the narrative prose will need to re-verify it stays digit-free, ruling-vocabulary-free, and
  names no control (`load_narrative`'s own refusal checks enforce this at build time regardless).
- No blockers. `.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md`, and
  `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md`
  were not touched by this plan, per repository override 7 and this execution's explicit
  instruction -- the orchestrator owns those writes at phase close. No `state.*` helper,
  `roadmap.*` mutator, `requirements.mark-complete`, or `phase.complete` was called. No piped
  pytest judgement was used to determine pass/fail. No full-suite run was performed (that belongs
  to plan `19-09` alone, per override 3) -- both regressions were scoped to
  `tests/test_portfolio_enforced_claim_gate.py` plus every `tests/test_demo0_*.py`. Nothing in
  `../ems` was written, staged, fetched, or configured. No checkpoint was presented, ruled on, or
  auto-approved.

## Self-Check: PASSED

- `src/hayes_verify/demo0_report.py` FOUND
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` FOUND
- `tests/test_demo0_report.py` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` FOUND
- Commit `f4d25941df` FOUND in `git log --oneline --all`
- Commit `4cf3796be6` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD` (Task 2 commit) lists exactly two files, no deletions;
  Task 1 commit (`f4d25941df`) lists exactly two files, no deletions
- CR bytes confirmed 0 in every committed blob touched by this plan (`git cat-file blob HEAD:<path>`
  redirected to a file and read with Python `read_bytes()`)
- `git status --porcelain --untracked-files=no` after both commits shows only the pre-existing,
  unrelated Wave 2D modifications (`examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`)
  -- none of this plan's own paths
- `claim_mismatches` over the committed report returns `[]`; `text_outside_generated_regions` over
  the committed report contains no digit

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-14*
