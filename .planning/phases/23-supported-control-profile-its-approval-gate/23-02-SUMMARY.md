---
phase: 23-supported-control-profile-its-approval-gate
plan: 02
status: complete
subsystem: demo1a-profile
tags: [profile, condition-map, confirmed-pin, strict-loaders, commit-only-reads, boundary-sweeps]
requires:
  - src/hayes_verify/demo1a_profile_conditions.py (23-01 pure core)
  - src/hayes_verify/demo1a_applicability_resolution.py (CONFIRMED_EMS_PIN, classify_ems_source_at_pin, resolve_every_control, uncited_resolutions; read only)
  - src/hayes_verify/demo1a_git_reader.py (four-verb reader; read only)
  - src/hayes_verify/demo0_source_classifier.py (classify_source, is_draft_named, eligibility_authority_admission; read only)
  - tests/test_demo0_summary.py (assert_reach_only_sanctioned_subprocess_readers; reused)
provides:
  - condition_map_at_confirmed_pin (the pin-bound entry point; PROFILE-01)
  - load_yaml_strictly, load_json_strictly, ems_facts, CAPABILITY_CONTROL_GATES
  - tests/test_demo1a_profile_boundaries.py (PROFILE-03's named no-write check, D23-21 (a))
affects: [23-03, 23-04, 23-06, 23-07, 23-08]
tech-stack:
  added: []
  patterns:
    - "EMS read at the imported pin only; Hayes read from one blob walk at a caller-named commit"
    - "strict YAML via a SafeLoader subclass whose mapping constructor refuses a repeated key"
    - "boundary sweeps entered through one `_offending_modules`, so planted legs observe the scanner"
key-files:
  created:
    - tests/test_demo1a_profile_boundaries.py
  modified:
    - src/hayes_verify/demo1a_profile_conditions.py
    - tests/test_demo1a_profile_conditions.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "`_repeated_mapping_key` returns the repeated key's repr, never the key itself, so a repeated null key is still a repeat (executor addition, Rule 2)"
  - "The entry point refuses uncited resolver records and re-raises resolver and git read failures as ProfileConditionPreconditionError (executor addition, Rule 2)"
metrics:
  started: 2026-09-19T15:03:43Z
  completed: 2026-09-19T15:59:53Z
  duration_minutes: 56
  tasks: 2
  files: 4
plan_head_before: 477c5400136a3df94e74b633e39608ec0143e156
actuals:
  tokens: 18400
  tasks: 2
  commits: 2
---

# Phase 23 Plan 02: The pin-bound profile-condition map and the Phase 23 boundary sweeps Summary

The per-control ten-condition map is now computed from real data, and it is bound to the
developer-confirmed EMS pin. `condition_map_at_confirmed_pin` has four keyword-only parameters with
no defaults. Its first statement refuses every `ems_commit` except the imported
`CONFIRMED_EMS_PIN`, and it does this before any git read. That makes this module the Phase 22
resolver's first caller, which closes the Phase 22 verifier's Info note.

How each input is read:
- **EMS sources:** read only from committed objects at the pin, through `classify_ems_source_at_pin`
  and AUTH-02 admission.
- **Hayes sources:** read only from one blob walk of a Hayes commit the caller names. An untracked
  file on disk counts as absent.
- **Condition 2:** comes from `resolve_every_control` at the pin on every call.
- **Every YAML and JSON document:** parsed strictly.

Every pre-registered figure reproduced on the first GREEN run.

A new sweep file proves two boundaries, and each is observed firing on a planted module:
- No Phase 23 module can write, spawn a process, or reach git except through the four-verb reader.
- The derivation module reads nothing from DEMO-0's matrix, `generated`, `origin/main` or a
  working tree.

Every D23-NN cited here is an agent decision from `23-CONTEXT.md`, not a developer ruling. This plan
has no checkpoint, and it ruled on nothing. The rule populations below are measurements for the
developer to rule on at 23-07. They are not a choice.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `aa11a0c4e5` feat(23-02): pin-bound profile-condition map | M `src/hayes_verify/demo1a_profile_conditions.py`, M `tests/test_demo1a_profile_conditions.py`, M `23-RED-OBSERVATIONS.md` |
| 2 | `f8ff4fb4bd` test(23-02): Phase 23 boundary sweeps | A `tests/test_demo1a_profile_boundaries.py`, M `23-RED-OBSERVATIONS.md` |

After each commit, `git show --name-status --format= HEAD` listed exactly that task's files. The RED
file's numstat read `64 0` (Task 1) and `36 0` (Task 2), so no lines were removed. The porcelain
count was 265 after each commit and at plan end. It was byte-identical to the start snapshot.
`git check-ignore -v tests/test_demo1a_profile_boundaries.py` printed nothing.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| Task 1 precondition collect-only | `19 tests collected` | `19 tests collected in 0.15s` |
| Task 1 RED against 23-01's committed module | `13 failed, 20 passed, 2 errors` | `13 failed, 20 passed, 2 errors in 0.51s` |
| Task 1 GREEN (backgrounded) | 35 passed | `35 passed in 26.14s` |
| Task 1 plugin `p2302_pin_stub` | `1 failed, 34 deselected` | `1 failed, 34 deselected in 0.21s` |
| Task 1 plugin `p2302_pin_neutral` | `1 failed, 34 deselected` | `1 failed, 34 deselected in 0.22s` |
| Task 1 plugin `p2302_yaml_stub` | `1 failed, 34 deselected` | `1 failed, 34 deselected in 0.13s` |
| Task 1 plugin `p2302_yaml_neutral` | `1 failed, 34 deselected` | `1 failed, 34 deselected in 0.11s` |
| Task 1 DEMO-0 regression (backgrounded) | 1133 passed | `1133 passed in 1554.26s (0:25:54)` |
| Task 2 real | 7 passed | `7 passed in 1.37s` |
| Task 2 plugin `p2302_bnd_stub_sources` | `2 failed, 5 passed` | `2 failed, 5 passed in 0.71s` |
| Task 2 plugin `p2302_bnd_neutral_checks` | `2 failed, 5 passed` | `2 failed, 5 passed in 0.41s` |
| Plan-end `tests/test_demo1a_*.py` glob (backgrounded, 26 files) | 1024 passed (1001 + 16 + 7) | `1024 passed in 934.35s (0:15:34)` |

**Task 1 RED.**
- **Errors:** the two errors were the two `real_map` items, both failing at fixture setup.
- **Failures:** the thirteen failures were the five parametrized refusals and items 2, 3, 4 and
  8-12. Each one was an `AttributeError` on the committed module.
- **Pass:** item 5 passed, as pre-registered.

Install lines, each seen in its run:
`[p23-02] installed condition_map_at_confirmed_pin stub (input-ignoring, always raises ProfileConditionPreconditionError)`,
`[p23-02] installed _require_confirmed_pin neutral (no-op, refuses nothing)`,
`[p23-02] installed load_yaml_strictly stub (input-ignoring, always raises _NonInteroperableDocumentError)`,
`[p23-02] installed _repeated_mapping_key neutral (always returns None)`,
`[p23-02] installed _module_sources stub (ignores both arguments, returns the real declared modules' sources)`,
`[p23-02] installed _write_or_spawn_offences and _demo0_or_working_tree_reads neutral (always return [])`.

Where each Task 1 leg failed:
- **Under the stubs:** at its second half (test file lines 767 and 1181).
- **Under the neutral plugins:** at its first, real-module half (lines 760 and 1175).

In Task 2, the two failures under each plugin were exactly the two planted legs. The plugins live
only in the session scratchpad. Every quoted line is also recorded in `23-RED-OBSERVATIONS.md`
§ 23-02 Task 1 and § 23-02 Task 2.

## Real-pin figures: measured against pre-registered

All are asserted as literals in
`tests/test_demo1a_profile_conditions.py::test_the_real_pin_map_reproduces_the_pre_registered_figures`
and `::test_the_real_pin_membership_populations_are_the_pre_registered_figures`, and both are green.

- **EMS blobs at the pin:**
  - catalog `03c9faa4...`
  - wave2d scope `c91ef2de...`
  - scope registry `9e896688...`
  - archive authority `26197f68...`
  - All four are admitted. A strict parse of each found no repeated key.
- **Conditions (status; reasons):**
  - Condition 1: DEMONSTRATED 80.
  - Condition 2: NOT_DEMONSTRATED 80, `EMS_NOT_APPLICABLE_RULE_ABSENT`. Each cell's evidence is
    exactly `<pin>:registry/archive_assessment_applicability_authority.json:26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`.
  - Condition 3: DEMONSTRATED 66, FAILED 14. The FAILED controls are 001-006, 008, 016 and
    055-060.
  - Condition 4: NOT_DEMONSTRATED 80, `ROUTE_NO_ADMITTED_RULES_FILE`.
  - Condition 5: FAILED 56, NOT_DEMONSTRATED 24. The reasons are
    `REGISTRY_DECLARES_UNSUPPORTED` 56, plus `REGISTRY_HEADER_CONTRADICTS_ROWS`,
    `EVALUATOR_CODE_NOT_ADMITTED` and `EVALUATOR_FAMILY_MODULE_ABSENT` at 24 each.
  - Condition 6: NOT_DEMONSTRATED 80, `TARGET_CLASS_UNDEFINED`.
  - Conditions 7-10: NOT_DEMONSTRATED 80 each, `NO_ADMITTED_NAMED_TEST`.
  - All match.
- **Owners:**
  - There are 654 non-DEMONSTRATED cells.
  - EMS_AUTHORITY owns 94 (condition 2 has 80, condition 3 has 14), HAYES_BUILD owns 480 and
    TARGET_GATE owns 80.
  - All match.
- **Rules:**
  - R0: 0 members; 80 excluded controls, 654 blocking entries.
  - R1: 21 members, digest `fc4ba0cc...`; 59 excluded, 486 blocking entries.
  - R2: 17 members, digest `d58e4888...`; 63 excluded, 518 blocking entries.
  - R2P: 15 members, digest `f310d417...`; 65 excluded, 534 blocking entries.
  - R3: 66 members, digest `67c1e7bc...`; 14 excluded, 126 blocking entries.
  - R4: 0 members; 80 excluded, 654 blocking entries.
  - Every member list and full digest is asserted and matches.
- **`ems_facts`:**
  - catalog `version` is `2A-1.0`, and no catalog entry has a per-control version-like key.
  - catalog `classification_status` is PROVISIONAL for 80; the scope registry reads APPROVED for 80.
  - The archive declares catalog sha256 `edd9b7c3...`, but the catalog blob's sha256 is
    `12bb1a9d...`.
  - There is one distinct `classification_prerequisites` list of eight names.
  - `unresolved_reason` is `CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED` for 80.
  - All match.
- **Hayes provenance at `23094e6877`:**
  - No canonical rules file.
  - No top-level test module imports an evaluator family.
  - No scan errors.
  - Every evaluator-code entry's `exists` equals blob membership, and none is admitted. At least
    one evaluator file is on disk in this working tree but reads as absent.

## Acceptance checks

- **Task 1 `git grep`** for `import subprocess`, `demo0_git_reader`, `path_git_state`,
  `load_matrix_sources` and `resolve_head_commit` over the module printed `EXIT=1`.
  - A second grep for `generated/`, `_evaluate_applicability_condition`, `evaluate_conditions(` and
    the five override-36 tokens also printed `EXIT=1`.
  - The positive control `reader.walk_blobs` matched.
- **Closed modules:** `git diff --quiet 23094e6877... --` over the resolver, git reader, classifier
  and DEMO-0 matrix modules printed `EXIT=0`.
- **Override 28:** printed `EXIT=0` after each task.
- **Override 27 (`../ems`):** checked at the start, after each task and at plan end. HEAD was
  `62a8955dc28d9458cd1167fad314926e057c31fc`, the redirected porcelain had 116 lines, and its
  sha256 was `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`.
- **Override 31 (bytes):** printed `[]` and `EXIT=0` for every written file.
- **Override 33 (interpreter one-liner):** printed `[]` and `EXIT=0` after each RED append.
  `tests/test_demo1a_phase23_governance.py` read `10 passed`.
- **Lint:** ruff printed `All checks passed!` for each edited `.py` file.
  `tests/test_lint_line_length_regression.py` read `1 failed, 7 passed` after each task. Its
  `arrived:` list named only `src/hayes_verify/demo1a_reconciliation.py`, with `left: []`. That is
  the carried-debt baseline (override 25).
- **Override 38:** `git diff --quiet` over STATE, ROADMAP, REQUIREMENTS, CONTEXT, RESEARCH and
  DISCUSSION-LOG printed `EXIT=0`. No `state.*`, `roadmap.*`, `requirements.*`, `phase.complete`
  or `config-set` helper was called.
- **Commit count:** `git rev-list --count 477c540013..HEAD` read `2` before this SUMMARY's commit.

## Deviations from Plan

**1. [Rule 2] A repeated null YAML key is still a repeat.**
- **Problem:** the plan specifies that `_repeated_mapping_key` returns "the first repeated key or
  `None`". Taken literally, a document repeating the `null` key (`~: 1\nnull: 2\n`) would return
  `None` and read last-wins. That is a fail-open.
- **Fix:** the function returns `repr(key)`, so the result is never `None` for a real repeat. The
  neutral leg (`lambda loader, node: None`) is unchanged.
- **Test:** item 9 adds that byte string as a third refused case. No count moved.

**2. [Rule 2] The entry point refuses more than the plan lists.**
- Before the map is built, `condition_map_at_confirmed_pin` calls
  `resolution.uncited_resolutions(records)`. It raises `ProfileConditionError` if any record lacks
  a citation (D22-06). At the pin, none does.
- A resolver `ApplicabilityPreconditionError` is re-raised as `ProfileConditionPreconditionError`,
  chained from the original.
- A `SOURCE_READ_FAILED` classification of an EMS source is a precondition error, never a content
  refusal.
- On the Hayes side, a registry or rules file with no single strict reading is refused with
  `HAYES_SOURCE_NOT_STRICTLY_PARSEABLE: <path>`.
- No pre-registered figure moved.

**3. [Disclosure] Shapes the plan left open.**
- `catalog_per_control_version_keys` is an integer count; the plan gives the figure `0` without a
  type.
- In the Hayes adapter, `rules_files.published_paths` is the committed paths matching
  `registry/*_rules*.json`, and `on_disk` is `[]`, because no working tree is read.
- The canonical rules-file pattern is restated in the module rather than referenced from DEMO-0.
  This keeps the module inside the Task 2 allowlist of DEMO-0 names.

**4. [Disclosure] Tests go beyond the plan's minimum.**
- Item 3 also asserts that an unknown keyword is a `TypeError`.
- Item 5 includes a positive control: the same AST scan finds the codes in the resolver's own
  source.
- Item 6 also asserts the EMS-owned split by condition, `{"2": 80, "3": 14}`.
- Item 8 asserts that at least one evaluator file exists on disk but reads as absent.
- All of these assertions were written before GREEN. None was edited after a run.

**5. [Disclosure] The Task 2 precondition was not run as a command.**
- **What happened:** I did not run `test -e tests/test_demo1a_profile_boundaries.py` before writing
  the file.
- **Evidence of absence:** the Write tool reported "File created successfully", not an overwrite.
  The path was absent from the start porcelain snapshot, and Task 1's commit did not contain it.

**6. [Ordering, per hard rule 3] Commit before the long regressions.**
- Each task was committed once its focused runs were green. The DEMO-0 regression and the plan-end
  glob then ran backgrounded.
- The regression ran once, after Task 1. Task 2 changes no `src/` module.

## TDD Gate Compliance

- **Task 1:** RED `13 failed, 20 passed, 2 errors` against 23-01's committed module, then GREEN
  `35 passed`.
- **Task 2:** the sweeps cover modules that already exist. The negative controls are the two
  planted legs, observed red under both scratch plugins.
- **Records:** all evidence is in `23-RED-OBSERVATIONS.md`. No TAP-shaped evidence was synthesized.

## Known Stubs

None.

## Threat Flags

None. The module's new surface is two kinds of read, both in the plan's `<threat_model>`:
- read-only git reads of `../ems` at the pin, through the four-verb reader;
- read-only git reads of this repository at a named commit (T-23-10..T-23-14).

The module adds no write path, network endpoint, auth path or schema. Each `mitigate` row's named
test exists and ran green in the plan-end glob:
- T-23-10, T-23-11, T-23-12, T-23-13 and T-23-16 in `tests/test_demo1a_profile_conditions.py`;
- T-23-12, T-23-14 and T-23-15 in `tests/test_demo1a_profile_boundaries.py`;
- T-23-15's two existing `tests/test_demo1a_demo0_byte_unchanged.py` tests and T-23-19's two
  `tests/test_demo1a_reconciliation.py` tests, all in the `1024 passed` glob;
- T-23-18 through the porcelain, name-status and numstat checks above.

T-23-17 stays `accept`.

## Self-Check: PASSED

- The files exist: `src/hayes_verify/demo1a_profile_conditions.py`,
  `tests/test_demo1a_profile_conditions.py`, `tests/test_demo1a_profile_boundaries.py` and
  `23-RED-OBSERVATIONS.md`.
- Both commits, `aa11a0c4e5` and `f8ff4fb4bd`, are present in `git log`.
