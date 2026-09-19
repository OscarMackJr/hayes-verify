---
phase: 23-supported-control-profile-its-approval-gate
plan: 03
status: complete
subsystem: demo1a-profile
tags: [profile, condition-map, candidate-record, demo0-crosscheck, ems-requests, derived-records]
requires:
  - src/hayes_verify/demo1a_profile_conditions.py (23-01 core, 23-02 pin-bound entry point)
  - src/hayes_verify/demo1a_contracts.py (canonical_json_bytes, document_sha256, supported_control_profile_errors; read only)
  - src/hayes_verify/demo1a_profile_consumption_gate.py (profile_consumption_refusal; read only)
provides:
  - candidate_record, applicability_fact, CANDIDATE_RECORD_KIND
  - crosscheck_markdown, EMS_AUTHORITY_REQUESTS, ems_authority_request_rows, ems_authority_requests_markdown
  - docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json, DEMO_1A_PROFILE_CANDIDATE.json
  - docs/demo1a/DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md, DEMO_1A_EMS_AUTHORITY_REQUESTS.md
  - tests/test_demo1a_profile_records.py (16 items)
affects: [23-04, 23-05, 23-06, 23-07, 23-08]
tech-stack:
  added: []
  patterns:
    - "derived records written by a scratchpad script, each proven equal to its regeneration by a named test"
    - "DEMO-0's matrix read only by the test and passed into a pure renderer"
key-files:
  created:
    - tests/test_demo1a_profile_records.py
    - docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json
    - docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json
    - docs/demo1a/DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md
    - docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md
  modified:
    - src/hayes_verify/demo1a_profile_conditions.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "The plan-pinned name `applicability_statement` is renamed `applicability_fact` (function and candidate field): the plan text breached override 36 and the DEMO-0 regression caught it. Orchestrator implementation decision, not a developer ruling."
  - "A harness type error in item 9 was fixed so the item asserts both table columns. Orchestrator-authorised test-harness fix, not a figure change, not a developer ruling."
metrics:
  started: 2026-09-19T16:00:00Z
  completed: 2026-09-19T19:30:00Z
  tasks: 2
  files: 7
plan_head_before: 987f95ad43
actuals:
  tokens: 62000
  tasks: 2
  commits: 3
---

# Phase 23 Plan 03: The committed profile records Summary

This plan commits four derived records under `docs/demo1a/`. A named test proves each one equals
its regeneration:
- **The condition map (PROFILE-01).** It is computed at the confirmed EMS pin `62a8955d…`, with
  Hayes facts read at commit `23094e6877`.
- **The candidate record over all six rules (PROFILE-02).** It is a record, never a profile. It
  carries no approval, fails the profile schema, and the Phase 21 gate refuses it with
  `PROFILE_APPROVAL_ABSENT`. R0 and R4 are stated as zero and are not padded.
- **The DEMO-0 cross-check (D23-06).** It is labelled a cross-check, not authority. It compares
  800 cells and finds 0 status disagreements and 104 reason-level divergences, each explained.
- **The EMS authority request register (PROFILE-03).** It holds 176 rows under five request ids.
  Every row is a written ask, and Hayes sets no EMS value.

The plan stopped twice. Each stop was resolved by an orchestrator decision; neither was a developer
ruling. Both are disclosed in full under Deviations. Nothing in this plan decides a Phase 23
checkpoint item. The candidate presents all six rules and chooses none. Every D23-NN cited here is
an agent decision from `23-CONTEXT.md`.

## Commits

| # | Commit | Files (`git show --name-status --format= HEAD` at the time) |
|---|--------|------|
| Task 1 | `4ae36efb35` feat(23-03): committed condition map and candidate record over all six rules | M `23-RED-OBSERVATIONS.md`, A `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`, A `docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json`, M `src/hayes_verify/demo1a_profile_conditions.py`, A `tests/test_demo1a_profile_records.py` |
| Fix | `4b38253741` fix(23-03): rename applicability_statement to applicability_fact -- Phase 15 discovery-token collision | M `23-RED-OBSERVATIONS.md`, M `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`, M `src/hayes_verify/demo1a_profile_conditions.py`, M `tests/test_demo1a_profile_records.py` |
| Task 2 | `d76b8514e2` feat(23-03): DEMO-0 cross-check and EMS authority request register | M `23-RED-OBSERVATIONS.md`, A `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`, A `docs/demo1a/DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md`, M `src/hayes_verify/demo1a_profile_conditions.py`, M `tests/test_demo1a_profile_records.py` |

- **RED-file numstat, removed lines:** `32 0`, `40 0` and `51 0`, so all zero.
- **Porcelain:** 265 after each commit. It was byte-identical to the start snapshot after Task 1.
- **Commit count:** `git rev-list --count 987f95ad43..HEAD` read `3` before this SUMMARY's commit.

## Record digests

| Record | Digest |
|--------|--------|
| `DEMO_1A_PROFILE_CONDITION_MAP.json` (`document_sha256`) | `647c85385a31fcb8af25b0461085aad9979d82ad53aa82d91f794cdfc376c91a` |
| `DEMO_1A_PROFILE_CANDIDATE.json` (`document_sha256`) | `6ca3855c317fc5d696b2c35780db9e3c258fa96dc3832ebcbe22b1fad92cf305` (was `775da210ecc54ab713317be85c212330c296c05accfcd3286b5d55be3db0880f` before the rename) |
| `DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md` (sha256 of bytes) | `7a9db1b15489bcbcf5bd1b8dcabe8f17009587c90f86c3bc0f5f92f501e46c78` |
| `DEMO_1A_EMS_AUTHORITY_REQUESTS.md` (sha256 of bytes) | `8a04b1fa37bb101701ad7992edac43ae992d22ee45d170974adcd689e24f9f3b` |

The candidate's `condition_map_sha256` is the map's `document_sha256`. The rename changed only the
candidate's digest. The map and every rule's `controls_sha256` did not change.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| Task 1 precondition collect-only | `35 tests collected` | `35 tests collected in 0.17s` |
| Task 1 RED | `7 failed` | `7 failed in 0.33s` |
| Task 1 GREEN (backgrounded) | `7 passed` | `7 passed in 25.00s` |
| Task 1 DEMO-0 regression (backgrounded) | `1133 passed` | **`9 failed, 1124 passed in 1584.46s (0:26:24)`** (stop 1) |
| After the rename: `tests/test_demo0_component_discovery.py` | all pass | `13 passed in 3.44s` |
| After the rename: records file | `7 passed` | `7 passed in 20.27s` |
| After the rename: DEMO-0 regression (backgrounded) | `1133 passed` | `1133 passed in 1594.09s (0:26:34)` |
| Task 2 RED | `9 failed, 7 passed` | `9 failed, 7 passed in 20.34s` |
| Task 2 first GREEN (backgrounded) | `16 passed` | **`1 failed, 15 passed in 21.18s`** (stop 2) |
| Task 2 GREEN after the harness fix | `16 passed` | `16 passed in 21.25s` |
| Task 2 plugin `p2303_rows_neutral.py` | `1 failed, 15 passed` | `1 failed, 15 passed in 21.72s` |
| Task 2 DEMO-0 regression (backgrounded; the module changed) | `1133 passed` | `1133 passed in 1595.14s (0:26:35)` |
| Plan-end `tests/test_demo1a_*.py` glob (backgrounded, 27 files) | `1040 passed` | `1040 passed in 903.23s (0:15:03)` |

- **Plugin install line:** `[p23-03] installed _register_row_problems neutral (always returns [])`.
- **The single plugin failure** was item 15. Verbatim:
  `E         Right contains one more item: 'no row for EMS-CTRL-001 condition 2'`
- **Why only one plugin.** The input-ignoring stub and the neutralised check coincide here: both
  return `[]`, the real answer. So one plugin was run, as override 30 allows.
- **Where the evidence is.** Every line above, and every RED failure, is quoted in
  `23-RED-OBSERVATIONS.md` under these sections:
  - § 23-03 Task 1
  - § 23-03 Task 1 (fix)
  - § 23-03 Task 2

## Figures: measured against pre-registered

All figures match:
- **Rules (member count, digest prefix):** `[('R0', 0, 'none'), ('R1', 21, 'fc4ba0cc'), ('R2', 17, 'd58e4888'), ('R2P', 15, 'f310d417'), ('R3', 66, '67c1e7bc'), ('R4', 0, 'none')]`.
- **Excluded controls / blocking entries per rule:** R0 80/654, R1 59/486, R2 63/518, R2P 65/534,
  R3 14/126, R4 80/654. Item 4 asserts that each `blocking` string equals the map's
  non-DEMONSTRATED cells for that control, in order, with owners.
- **Applicability fact:** "80 of 80 controls have condition 2 NOT_DEMONSTRATED …
  EMS_NOT_APPLICABLE_RULE_ABSENT x80 …". It names the eight classification inputs and
  `additionalProperties: false`, and calls the contract half "a Hayes-side contract fact, not an
  EMS ask".
- **Cross-check:**
  - 800 cells, 0 status disagreements, 104 reason-level divergences. Condition 2 accounts for 80
    (the Phase 22 resolver explanation) and condition 5 for 24 (the commit-read explanation, where
    `EVALUATOR_FAMILY_MODULE_ABSENT` is added).
  - No `NO PRE-REGISTERED EXPLANATION` line appears.
  - DEMO-0 records `ems_commit` equal to the pin and no `hayes_commit`.
- **Register:** 176 rows. APPLIC-RULES has 80, SCOPE-EVIDENCE 14, CONTROL-VERSION 80, CATALOG-STATUS
  1 and CATALOG-LINEAGE 1. There are no EMSREQ-IDENTITY rows, so that section is omitted.
  - `candidate_of` counts among the APPLIC-RULES rows: R1 21, R2 17, R2P 15, R3 66.
  - No SCOPE-EVIDENCE row is a candidate of any rule.
  - Every evidence blob equals `walk_blobs` at the pin.
- **Orchestrator decision 3.** The catalog's PROVISIONAL status (80) against the scope registry's
  APPROVED (80), and the lineage mismatch (`edd9b7c3…` declared against `12bb1a9d…` measured),
  appear only as document-level requests. Condition 1 stays at 80 DEMONSTRATED, and condition 3 at
  66 DEMONSTRATED and 14 FAILED.

## Acceptance checks

- **Override 36.** `git grep -n` for `applicability_state`, `run_evaluation`, `EvaluatorRegistry`,
  `collect_repository_evidence` and `live_evaluat` printed `EXIT=1` for each token. Scope: the
  module, the test file and the JSON records (after the rename), then also the two Markdown
  records (Task 2).
- **Derivation module (Task 2).** `git grep -n -e "generated/" -e "demo_0_control_support_matrix"`
  over the module printed `EXIT=1`. `tests/test_demo1a_profile_boundaries.py` read `7 passed`
  after each task. The last run was combined with the Phase 23 governance tests and read
  `17 passed in 1.78s`.
- **Override 27 (`../ems`).** Checked at the start, after each commit and at plan end. HEAD was
  `62a8955dc28d9458cd1167fad314926e057c31fc`, the porcelain had 116 lines, and its sha256 was
  `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`.
- **Override 28:** `EXIT=0` after each task.
- **Override 31:** `[]` / `EXIT=0` for every written file. Override 33: `[]` / `EXIT=0` after each
  RED append. `tests/test_demo1a_phase23_governance.py` read `10 passed`.
- **Lint.** `ruff check` on each edited .py file printed `All checks passed!`. The line-length gate
  read `1 failed, 7 passed`, with `arrived:` naming only
  `src/hayes_verify/demo1a_reconciliation.py` and `left: []`. That is the carried baseline
  (override 25).
- **Credential sweep:** `29 passed` after each task.
- **Override 38.** `git diff --quiet` over STATE, ROADMAP, REQUIREMENTS, CONTEXT, RESEARCH and the
  23-03 and 23-07 plans printed `EXIT=0`. No `state.*`, `roadmap.*`, `requirements.*`,
  `phase.complete` or `config-set` helper was called.

## Deviations from Plan

**1. [Stop 1, override 13; orchestrator-authorised rename] The plan-pinned name breached override 36.**
- **What failed.** The Task 1 DEMO-0 regression read `9 failed, 1124 passed`:
  - two tests in `tests/test_demo0_component_discovery.py`;
  - seven `*_does_not_perturb_phase_fifteen_component_discovery` tests.
- **Cause.** The plan names the function and field `applicability_statement`. That name contains
  the Phase 15 source token `applicability_state`, so spec component 3 became `moved` instead of
  `folded-into-sibling`. Override 36 forbids such names.
- **Fix.** After the executor stopped, the orchestrator authorised a rename to
  `applicability_fact`, in commit `4b38253741`. This was an orchestrator implementation decision,
  not a developer ruling.
- **Plans not edited.** 23-03-PLAN.md and 23-07-PLAN.md were not edited. 23-07-PLAN.md:303 still
  says `applicability_statement`. The orchestrator is recording the rename and will tell the 23-07
  executor.
- **Result.** The DEMO-0 regression then read `1133 passed`.

**2. [Stop 2, override 13; orchestrator-authorised harness fix] A type error in item 9's harness.**
- **What failed.** The first Task 2 GREEN read `1 failed, 15 passed`, with this error:
  `ValueError: dictionary update sequence element #0 has length 3; 2 is required`.
- **Cause.** `dict()` was applied to a three-group `findall` result.
- **Fix.** After the executor stopped, the orchestrator authorised the fix. The item now asserts
  more:
  - the planted table keeps both columns, and all 80 rows are present;
  - the map column for EMS-CTRL-009 equals the committed map's;
  - at condition 4's index in `d0.CONDITION_KEYS` (verified to be 3), DEMO-0 shows `D` while the
    map keeps `N`.
- **Result.** GREEN then read `16 passed`.

**3. [Disclosure] The `generated/` acceptance command as written reads `EXIT=1` in this working tree.**
- **The command:** `git diff --quiet 23094e6877… -- generated/`.
- **Why it reads `EXIT=1`.** Three paths under `generated/wave2d/evaluator-expansion/` carry
  uncommitted Wave 2D modifications, and they are in the protected worktree:
  `priority2_remaining_family_plan.json`, `priority2_remaining_implementation_backlog.json` and
  `priority2_remaining_summary.json`. All three were already ` M` in the session-start porcelain
  snapshot. This plan did not touch them.
- **What the check is meant to prove holds.**
  - The committed comparison `git diff --quiet 23094e6877… HEAD -- generated/` printed `EXIT=0`.
  - `git diff --quiet HEAD -- generated/demo/` printed `EXIT=0`.

**4. [Rule 2] The refusals are stricter than the plan states.**
- `candidate_record` and `applicability_fact` refuse any record whose `record_kind` is not
  `DEMO1A_PROFILE_CONDITION_MAP`.
- `ems_authority_request_rows` refuses a candidate whose `condition_map_sha256` is not the given
  map's digest.
- `crosscheck_markdown` refuses a DEMO-0 document with a malformed or repeated row, or with a
  control set different from the map's.
- No figure moved.

**5. [Disclosure] Wording choices.**
- `applicability_fact` says "EMS carries no applicability rule at the pin for any of them" only
  when every condition-2 code is `resolution.EMS_NOT_APPLICABLE_RULE_ABSENT`. That constant is
  referenced by name and never typed as a literal. Otherwise the sentence defers to the listed
  codes. At the pin it is the former.
- `_register_row_problems` also reports repeated rows and wrong request ids. The real answer is
  still `[]`, and the dropped-row case still yields exactly one problem.
- `CAPABILITY_CONTROL_GATES` was not extended. It is checked against
  `tests/test_demo1a_profile_conditions.py` only, and the new renderers are gated by the named
  tests in `tests/test_demo1a_profile_records.py`.

**6. [Ordering, hard rule 3]** Each task was committed once its focused runs were green. The
DEMO-0 regression and the glob then ran backgrounded, one pytest at a time.

## TDD Gate Compliance

- **Task 1:** RED `7 failed`, then GREEN `7 passed`.
- **Task 2:** RED `9 failed, 7 passed`, then GREEN `16 passed` after the disclosed harness fix.
  The neutral leg read `1 failed, 15 passed`.
- **Evidence:** all of it is in `23-RED-OBSERVATIONS.md`. No TAP-shaped evidence was synthesized.

## Known Stubs

None.

## Threat Flags

None new. The plan adds four committed records and pure renderers. There is no new network
endpoint, auth path, write path in a module, or schema. Each record is written only by a scratch
script outside the repository.

Each `mitigate` row's named test exists and is green in the `1040 passed` glob:
- **T-23-20:** items 1, 2, 8 and 10.
- **T-23-21:** item 6.
- **T-23-22:** item 3.
- **T-23-23:** item 4.
- **T-23-24:** items 5 and 14.
- **T-23-25:** items 11, 12 and 15. Item 15 was observed failing under `p2303_rows_neutral.py`.
- **T-23-26:** item 13.
- **T-23-27:** item 9, plus the module `git grep` `EXIT=1`, plus
  `tests/test_demo1a_demo0_byte_unchanged.py` in the glob.
- **T-23-28:** item 16 and the override-27 and override-31 commands.
- **T-23-29:** the name-status, porcelain-265 and numstat checks above.

One residual is noted under Deviation 1: the plan text itself breached override 36. That was
caught by the regression, not by a pre-commit token grep. This plan now runs that grep in its
acceptance.

## Self-Check: PASSED

- All seven files exist:
  - the module;
  - the test file;
  - the four `docs/demo1a/` records;
  - `23-RED-OBSERVATIONS.md`.
- All three commits, `4ae36efb35`, `4b38253741` and `d76b8514e2`, are present in `git log`.
