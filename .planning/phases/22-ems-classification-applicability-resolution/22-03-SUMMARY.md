---
phase: 22-ems-classification-applicability-resolution
plan: 03
subsystem: api
tags: [applicability-resolution, ems, citations, non-vacuity, tdd]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-02's closed 13-member RESOLUTION_CODES, applicability_refusal, ems_semantics_problems, the single-control resolve_control_applicability and the D22-08 synthetic fixture"
  - phase: 21-contracts-the-contracts-review-gate
    provides: "$defs.applicability_rule_citation (D21-02 three-key shape), $defs.control_outcome, demo1a_contracts.definition_errors, demo1a_git_reader's four verbs"
provides:
  - "resolve_every_control: the whole 80-control population from one walk_blobs and one read_blob_bytes"
  - "uncited_resolutions with SOURCE_READ_CODES / SOURCE_UNREAD_CODES derived from RESOLUTION_CODES (D22-06)"
  - "EMS_CONTROL_CATALOG_PATH, declared only to be refused, with its lineage mismatch recorded as measured"
  - "ems_required_non_repository_authority now carries EMS's own required_non_repository_authority (27/27/10/8/6/2 witness)"
affects: [22-04, 23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 9400
  tasks: 3
  commits: 3
  plan_head_before: ce38bd9dac5d6102396f7368117ae848fa126071

tech-stack:
  added: []
  patterns:
    - "A real-data non-vacuity witness: a per-control field that genuinely varies, with a leg that neutralises the per-control lookup in memory and observes the witness fail"
    - "Citation checked against an independent fresh walk_blobs, never read back from the record under test"
    - "A refused path checked twice, by ast and by behaviour (a read-blob spy plus a citation scan), so a computed path string cannot slip past"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-03-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "Both entry points share _resolve_from_document; the sweep does its precondition checks, admission, walk and read once, then resolves each entry from the parsed document"
  - "ems_required_non_repository_authority reads the entry's required_non_repository_authority (22-01 had filled it from not_applicable_authority, null 80/80); no refusal is raised on its account"
  - "resolve_every_control returns an empty tuple when the source is refused or the document has no controls list; a consumer must read an empty sweep as nothing resolved"
  - "uncited_resolutions names only the unread half (EMS_SOURCE_REFUSED_AS_AUTHORITY); any other code, including an undeclared one, must cite (fail closed)"
  - "Each record gets its own citation dict copy, so mutating one record's citation cannot alter another's"

patterns-established:
  - "Every new whole-population assertion has a leg that fails against an input-ignoring stub (hard rule 9)"

requirements-completed: []
---

# Phase 22 Plan 03: Whole-Population Sweep and Citations Summary

**All 80 EMS controls at the confirmed pin resolve `APPLICABILITY_UNRESOLVED` in one sweep, from one tree walk and one blob read. The sweep carries EMS's own `required_non_repository_authority` in the measured 27/27/10/8/6/2 split, a result a constant-returning resolver cannot produce. Every record carries one three-key citation, validated against the shipped `$defs` entry and confirmed by an independent tree walk. `registry/control_catalog.yaml` is declared only so that it can be refused, and its lineage digest mismatch is recorded as measured.**

## Performance

- **Started:** 2026-09-18T20:56:19Z
- **Task commits:** efa0f279c0 (Task 1), 918edfa980 (Task 2), 3efd1a8386 (Task 3)
- **Plan-end glob:** started after the Task 3 commit and finished in 0:11:12. The DEMO-0 regression ran straight after it (see Verification Evidence).
- **Tasks:** 3 of 3
- **Files modified:** 3 (plus this SUMMARY)

## Accomplishments

- **Task 1 (efa0f279c0):** `resolve_every_control`. `resolve_control_applicability` is split into `_require_resolvable_pin`, `_read_admitted_authority`, `_source_refused_record` and `_resolve_from_document`, and the single-control entry point keeps its signature and behaviour. Six tests: 80/80 unresolved, with no token from the shipped `control_outcome` enum (read from the schema file); the measured distribution, with a more-than-one-key guard; its load-bearing leg; the verbatim unresolved reason; sweep/single agreement on three sampled ids; and one walk plus one read, counted by spies.
- **Task 2 (918edfa980):** `uncited_resolutions`, `SOURCE_UNREAD_CODES` and `SOURCE_READ_CODES`, which are derived from the tuple. Six tests: exactly one three-key citation per record, with no `role`; 80 citations validated with zero errors; the blob re-resolved by a fresh `walk_blobs`; the planted removal reporting `EMS-CTRL-018`; the never-read source not reported; and a partition union equal to `set(RESOLUTION_CODES)`.
- **Task 3 (3efd1a8386):** `EMS_CONTROL_CATALOG_PATH`, with a comment block that follows the plan's four-point order. Four tests: the catalog is never read (a behavioural half, then an `ast` half); that check's load-bearing leg; the lineage recorded as measured; and the D22-08 re-exercise. In that re-exercise one sweep over two synthetic controls reaches `NOT_APPLICABLE` and `APPLICABLE`. Three RED sections appended.

## Task Commits

1. **Task 1: eighty-control sweep and varying-field witness**: `efa0f279c0`, touching `src/hayes_verify/demo1a_applicability_resolution.py` and `tests/test_demo1a_applicability_resolution.py`
2. **Task 2: citation non-empty rule, planted-removal leg, independent blob check**: `918edfa980`, touching the same two files
3. **Task 3: catalog refusal, lineage record, D22-08 re-exercise, RED record**: `3efd1a8386`, touching the same two files plus `22-RED-OBSERVATIONS.md` (numstat `166 0`, `12 0`, `188 0`)

`commits: 3` is measured with `git rev-list --count ce38bd9dac..HEAD` before this SUMMARY's commit.

## Verification Evidence

Every summary line below is pytest's own, read from a redirected file and never from a piped exit code.

| Check | Result |
|---|---|
| Task 1 RED (constant-authority stub, `-k` 6 tests) | `2 failed, 4 passed, 74 deselected in 10.28s`. The uniform-applicability test **passed**; the distribution test **failed** |
| Task 1 GREEN, single file | `80 passed in 62.26s (0:01:02)` |
| Task 1 verify 2 | printed `80 {'APPLICABILITY_UNRESOLVED'} {'ORGANIZATION': 27, 'EMS': 10, 'REPOSITORY_CONTENT_ONLY': 27, 'PLATFORM': 8, 'SERVICE': 6, 'APPLICATION': 2}`, `EXIT=0` |
| Task 2 RED leg 1 (empty-tuple `uncited_resolutions`) | `2 failed, 4 passed, 80 deselected in 7.85s` |
| Task 2 RED leg 2 (wrong-blob citations) | `5 failed, 1 passed, 80 deselected in 8.64s` |
| Task 2 GREEN, single file | `86 passed in 64.58s (0:01:04)` |
| Task 2 verify 2 | printed `80 {('blob', 'ems_commit', 'path')} [] 0`, `EXIT=0` |
| Task 3 RED (catalog-reading variant) | `2 failed, 2 passed, 86 deselected in 18.76s` |
| Task 3 GREEN, single file (after the lint fix) | `90 passed in 88.43s (0:01:28)` |
| Task 3 verify 2 | printed `False edd9b7c3…daa7 12bb1a9d…9477`, `EXIT=0` |
| **Plan-end glob, `tests/test_demo1a_*.py` (21 files, backgrounded)** | **`757 passed in 672.92s (0:11:12)`** |
| DEMO-0 regression (`tests/test_demo0_*.py` 31 files + `tests/test_portfolio_enforced_claim_gate.py`, backgrounded, plan end) | `1133 passed in 1357.22s (0:22:37)` |
| ruff on the two edited `.py` files | `All checks passed!` after each task (Task 3's first run flagged SIM114 in a new test helper, which was fixed by hand) |
| `tests/test_lint_line_length_regression.py` after each task | `1 failed, 7 passed`: the carried `demo1a_reconciliation.py` debt only; neither edited file is named |
| `git diff --quiet -- schemas/ demo0_source_classifier.py demo1a_git_reader.py demo1a_reconciliation.py` | `EXIT=0` |
| Override 7 token grep and `role` grep on the module | no output (git grep exit 1) |
| RED file bytes | `CR 0 sections 8`; numstat `166 0`; `grep -c "^-[^-]"` prints `0` |
| Override 20 interpreter sweep | `[]`, `EXIT=0` |
| Porcelain after each task commit | 265 lines, `diff` against the pre-plan snapshot identical |
| `git -C ../ems status --porcelain`, redirected | `EXIT=0`, 116 lines at the start and after each task |

**Glob count reconciliation.** The orchestrator pre-registered 741 collected across 21 files at ce38bd9dac. This plan added 16 tests to one existing file (74 to 90) and no new test file. 741 + 16 = 757, which equals the measured 757 passed across 21 files.

**Ground truth.** Every pre-registered value was reproduced: 80 controls; the six-way split; `APPLICABILITY_UNRESOLVED` and a null rule for all 80; declared catalog sha256 `edd9b7c3…daa7` with `required_for_deterministic_compilation` false; the catalog blob `03c9faa4…d4c4` at 31763 bytes with sha256 `12bb1a9d…9477`; and the citation blob `26197f68…c99b`. This executor also walked the pin's ancestry independently through `demo1a_git_reader`: 17 reachable commits and one distinct catalog blob, present in 14 of them, with the same sha256 raw and LF-normalised. The declared digest matches none of them.

## Decisions Made

See the `key-decisions` frontmatter.

## Deviations from Plan

1. **[Rule 1 - Bug] `ems_required_non_repository_authority` was filled from the wrong EMS field.** 22-01's `resolve_control_applicability` set it from `not_applicable_authority`, which is null for all 80 entries. It should have used `required_non_repository_authority`. No test asserted the field before this plan. Task 1's sweep/single agreement test exposed the bug in RED with `{'ems_required_non_repository_authority': None} != {... 'ORGANIZATION'}`. The shared `_resolve_from_document` now reads the correct field, as the plan directs ("read from the entry rather than defaulted"). Committed in efa0f279c0.
2. **[Addition] `resolve_every_control` takes an optional keyword-only `target_classification=None`.** The plan's signature has only `ems_commit` and `ems_repository_root`. With the addition, the D22-08 re-exercise can drive the sweep path itself, not only the single entry point, to both resolving branches. Callers that follow the plan's signature are unaffected.
3. **[Plan wording] Task 2's RED used two stubs, not one.** The plan says the planted-removal leg and the independent re-resolution leg both fail against an empty-tuple `uncited_resolutions`. The re-resolution leg never calls that function, so it passed against that stub. Its RED used a second in-memory stub instead, which rewrites every citation's blob to another path's blob. `22-RED-OBSERVATIONS.md` records both runs and explains why.
4. **[Plan check substitution] The removed-line check uses `grep -c "^-[^-]"` and `--numstat`.** The literal `grep -c "^-"` prints `1`, because it counts the diff's own `--- a/` header. `grep -c "^-[^-]"` prints `0` and numstat shows `166 0`. This is the defect 22-02 reported, handled as the dispatch instructed.
5. **[Sequencing] DEMO-0 ran once, at plan end, not after Task 1 and Task 2 as well.** The dispatch's success criteria allow a plan-end-only run. No DEMO-0 module imports `demo1a_applicability_resolution`. Each task was committed only after its single file was green.
6. **[Sequencing] Task 3 was committed before the plan-end glob ran.** Hard rule 3 requires committing a single-file-green task before any long run. The glob result above is from the committed tree.
7. **[Behavioural strengthening] The catalog check's behavioural half also spies on `read_blob_bytes`.** It fails on any read of the catalog blob, whose id is resolved independently, as well as on any citation that names the catalog. A variant that reads the catalog without citing it therefore also fails.
8. **[Environment] Two Bash invocations failed** with the known Git-for-Windows `add_item ... errno 1` fatal before running anything: the first `grep` of the overrides, and the first background Task 3 GREEN run. Identical retries succeeded. One heredoc that appended tests failed to parse and changed nothing (`git diff --stat` was empty). The tests were then added with the Edit tool.

**Total deviations:** 1 bug fix, 1 small API addition, 1 plan-wording correction, 1 plan-check substitution, 2 sequencing notes, 1 strengthening, 1 environment note. None touched a closed surface, a schema or `../ems`.

## Threat Register Coverage

- **T-22-26:** `test_the_eighty_resolutions_carry_the_measured_authority_distribution`, `test_the_authority_distribution_witness_is_load_bearing` and `test_the_population_work_did_not_turn_the_resolver_constant`.
- **T-22-27:** `test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable`.
- **T-22-28:** `test_every_citation_validates_against_the_shipped_definition`, `test_the_citation_blob_is_confirmed_by_an_independent_tree_walk` and `test_a_resolution_with_its_citation_removed_is_reported_uncited`.
- **T-22-29:** `test_the_uncited_partition_is_derived_from_the_declared_code_tuple`.
- **T-22-30:** `test_the_control_catalog_is_never_read_as_applicability_authority`, `test_the_catalog_read_ban_is_load_bearing` and `test_the_declared_catalog_lineage_is_recorded_as_measured`.
- **T-22-31:** `test_the_sweep_walks_the_tree_once_and_reads_the_blob_once`.
- **T-22-32:** `../ems` stayed at 116 lines and porcelain at 265, and every RED stub lived only in the scratchpad.
- **T-22-33:** the `role` grep is empty, and the `$defs` validation passes.
- **T-22-34:** numstat `166 0`.
- **T-22-35:** the lineage test pins both digests, and Task 3's verify 2 printed `EXIT=0`.
- **T-22-36:** `git diff --quiet -- schemas/` exits 0, the token grep is empty, and the glob is green.

No ruling was touched. D22-07 and D22-08 were not re-opened.

## Known Stubs

None.

## Issues Encountered

- The scratchpad still holds file names from 22-02's executor (for example `t3_green.txt`). This plan's later outputs use a `p3_` prefix so the two sets cannot be confused.

## User Setup Required

None.

## Next Phase Readiness

22-04 can consume `resolve_every_control` and `uncited_resolutions`. The orchestrator still owns all tracking: STATE.md, ROADMAP.md and REQUIREMENTS.md were not edited, and no tracking helper was run.

## Self-Check: PASSED

- FOUND: src/hayes_verify/demo1a_applicability_resolution.py, tests/test_demo1a_applicability_resolution.py, 22-RED-OBSERVATIONS.md
- FOUND commits: efa0f279c0, 918edfa980, 3efd1a8386 (`git log --oneline ce38bd9dac..HEAD`)
