---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 06
subsystem: run-service request contract / EMS pin
tags: [re-pin, DPIN-01, DPIN-02, SVC_EMS_PIN_SUPERSEDED, R67-03, R67-04, R67-05, R67-10, X67-05, X67-06, X67-07, X67-08]
requires: ["C67-R1 d3d1d04f9a (checkpoint 1)", "C67-R2 e02f8faa8d (checkpoint 2, digest 7f1d625f...aa9c)", "C67-PR2 00a70c6c8b (67-PREREG-2.md)", "X67-05..08 102b153716"]
provides: ["EMS_PIN_2_0_3, the one 2.0.3 source; SUPERSEDED_* set; SVC_EMS_PIN_SUPERSEDED stage-2 stop", "docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json", "tests/test_v67_repin.py (8 nodes)"]
affects: [67-07, 67-08, 67-11, 67-12]
tech-stack:
  added: []
  patterns: ["test first: RED by assertion before any src/schema/docs edit", "edits applied by one script with once-only old-text replacement; digest read from the CP2 record"]
key-files:
  created:
    - docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json
    - tests/test_v67_repin.py
  modified:
    - src/hayes_verify/run_service_request.py
    - schemas/run_service_request.schema.json
    - schemas/run_service_manifest.schema.json
    - schemas/run_service_journal_entry.schema.json
    - tests/test_run_service_request.py
    - tests/test_run_service_store_journal.py
    - tests/test_run_service_chain.py
    - tests/suite_shards.json
decisions:
  - "No ruling was made here. The four STOP items were ruled by the developer (X67-05..08, 102b153716); this plan applied them"
requirements-completed: []
metrics:
  tasks: 3
  files: 10
  completed: 2026-11-29
---

# Phase 67 Plan 06: the 2.0.3 re-pin, with the superseded pin refused by SVC_EMS_PIN_SUPERSEDED -- Summary

`run_service_request.py` now holds the 2.0.3 triple once, in `EMS_PIN_2_0_3`. Every existing name is derived from it.
The 62a8955 / v1-path / 26197f68 values survive only as `SUPERSEDED_*`. A new stage-2 stop, `SVC_EMS_PIN_SUPERSEDED`,
refuses a request that cites the superseded commit or blob. It runs before the generic `SVC_EMS_PIN_MISMATCH` check.
The three schemas pin the 2.0.3 authority. The approved profile file holds exactly the CP2 packet bytes. Its sha256 is
`7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`, which is now `APPROVED_PROFILE_DIGEST`.
All of this landed in one commit, C67-P `321e9d0a4f41c13f6c511d1816d547e8911dfdf1`.

**The first attempt stopped.** It hit four STOP items, and nothing was committed. The developer ruled on them
(X67-05..08, `102b153716`). The rulings were applied, and the whole 67-FILESET was then run and judged node by node.

## Rule citation and values

- Cited rule: `.planning/v6.6-DISPATCH-RULE.md`, sha256 `2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330` (matched).
- PLAN sha256 `d0e2e81b21724c3702cdbf675cdbf01e76b50b547eb6ecca0b9d7cb216bdd1a9` (matched).
- P0 `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`. PLANS_COMMIT `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`; `git rev-list HEAD | grep -cx` = 1.
- PLAN_BASE `bcda9870455108e4f5cf1a644d94c4db0d11ad34`. One `.planning`-only commit, `102b153716` (the X67-05..08 record), sits after it and is the base of C67-P.
- Checkpoint 1 (assumed per R67-02, confirmed): `**Selected (verbatim):** "New profile file (Recommended)"`, `grep -cx` = 1.
- Checkpoint 2: `**Selected (verbatim):** "Approve the digest (Recommended)"`, `grep -cx` = 1. Digest shown: `7f1d625f...aa9c`.

## Rulings and decisions in force (verbatim)

- R67-03, "Keep names, one source (Recommended)": the 2.0.3 values sit in one place in `run_service_request.py`;
  `CONFIRMED_*`, `APPLICABILITY_*` and `AUTHORITY_PATH` are derived from it; `run_service_entry.py` and
  `run_service_chain.py` are expected to need no edit. Both were unedited (`ENTRY_CHAIN_DEMO1A_UNCHANGED`).
- R67-04, "Stage 2 only (Recommended)": the schema's `authority_path` const moves to the v2 path, and commit and blob
  stay pattern-checked. `SVC_EMS_PIN_SUPERSEDED` is a stage-2 stop. The control drives four shapes.
- R67-05, "Copy DEMO-1A block (Recommended)": the new profile copies the DEMO-1A `approval` block unchanged; only
  `ems_pin.ems_commit` changes.
- R67-09, "docs/ems_v2/ + test_v67_repin (Recommended)": the tests go in `tests/test_v67_repin.py`, with one shard-6
  row at its sorted place and no estimates entry. The six counts are re-recorded in the same commit.
- R67-10, "Keep name, fix docstring (Recommended)": the node id stays the same; its docstring and count are corrected to 21.
- D67-04 [Selected: "One set + refused old set (Recommended)"]: one 2.0.3 constant set, plus a named superseded set
  the stop refuses. The DEMO-1A constants stay 62a8955. `test_injected_constants_equal_their_sources` is
  restructured, not value-swapped.
- D67-05 [Selected: "New named stop (Recommended)"]: `SVC_EMS_PIN_SUPERSEDED` is checked before the generic
  comparison; any other wrong pin keeps `SVC_EMS_PIN_MISMATCH`.
- D67-06 [Selected: "Yes, manifest too (Recommended)"]: the manifest schema consts move to the 2.0.3 triple and the
  new profile digest.
- X67-02, "Exempt this path, all plans (Recommended)": the delta check's only extra output is the pre-existing
  ` M tests/demo3_run_request_draft.py`, whose porcelain line is unchanged (PORC_SAME). **Disclosed deviation.**
- X67-03, "Plug in, resume (Recommended)": the 900 s limit, on mains. Read per group under X67-08.
- X67-05, "Amend seam, edit to 21 (Recommended)" -- "Record an execute ruling that adds tests/test_run_service_chain.py
  to the 67-06 seam for this one assert only (20 -> 21, R67-10 class: kept name, count moved by the new stop). No
  other line of the file changes."
- X67-06, "Update both counts (Recommended)" -- "Edit :327 to add the one new code to the sum, and :395 to 63/21, same
  R67-10 class. Disclosed in the SUMMARY."
- X67-07, "DERIVED by import (Recommended)" -- "Class it DERIVED, the resume-import family under X67-04. Record that
  the pre-registration missed it, and have 67-08's regeneration heal it like the other resume nodes."
- X67-08, "Serial groups, 900 s each (Recommended)" -- "The 900 s limit applies per group. Split group C per file so
  each run fits, run any file that alone exceeds 900 s (the slow subprocess-build and mutation_kills files) as its own
  background run with a 3,600 s cap, and judge every node. Applies to 67-06, 67-11 and 67-12."

## Commits

| Commit | Content |
|---|---|
| `321e9d0a4f` C67-P `feat(67-06): ...` | `A docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json`, `M schemas/run_service_journal_entry.schema.json`, `M schemas/run_service_manifest.schema.json`, `M schemas/run_service_request.schema.json`, `M src/hayes_verify/run_service_request.py`, `M tests/suite_shards.json`, `M tests/test_run_service_chain.py`, `M tests/test_run_service_request.py`, `M tests/test_run_service_store_journal.py`, `A tests/test_v67_repin.py` (10 paths: the 9 plan paths plus the chain file under X67-05; no deletions) |
| this SUMMARY | `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-06-SUMMARY.md`, alone |

## RED (Task 1), before any src, schema or docs edit

`PYTEST_EXIT=1`, `5 failed, 3 passed in 0.31s`. The ImportError/AttributeError/ModuleNotFoundError/NameError/collection
count is 0, and src/schemas/docs differ from HEAD by 0. Each failure is an `AssertionError`:

- `test_a_request_citing_the_superseded_commit_or_blob_is_refused_with_svc_ems_pin_superseded`: the three v2-path
  shapes gave `SVC_EMS_AUTHORITY_PATH_INVALID`, and the full old triple gave `SVC_PROFILE_DIGEST_MISMATCH`.
- `test_the_superseded_check_is_load_bearing`: `('SVC_EMS_PIN_SUPERSEDED', '_ems_pin_not_superseded') in [...]` was False.
- `test_a_2_0_3_request_passes_both_stages`: `assert 'SVC_EMS_AUTHORITY_PATH_INVALID' is None`.
- `test_the_run_service_profile_digest_equals_the_new_profile_file`: `is_file()` was False.
- `test_the_request_and_manifest_schemas_pin_the_2_0_3_authority`: `'..._authority.json' == '..._authority_v2.json'` was False.
- PASSED: `test_the_demo1a_profile_is_byte_unchanged_at_347364b8` and the two checkpoint-record tests.

## GREEN (Task 2)

- `67-06-apply.py` (sha256 `75664115e862ac89338450515cb55361fb5d6de24d8759014bb6a9f55fcadc55`) ran once. It printed
  `PROFILE 8107 7f1d625f...aa9c` and `APPLY_OK`. It read the digest from the CP2 record and refused unless the
  packet bytes hashed to that digest. Each old text occurred exactly once.
- `tests/test_v67_repin.py`: `PYTEST_EXIT=0`, `8 passed`.
- Each quoted 2.0.3 string occurs once in the src (1/1/1). `SVC_EMS_PIN_SUPERSEDED` occurs 2 times in the journal
  schema. The profile sha256 equals the CP2 digest. `ENTRY_CHAIN_DEMO1A_UNCHANGED`.

## Task 3 edits

- `tests/test_run_service_request.py`, restructured per D67-04:
  - `test_injected_constants_equal_their_sources` ties the digest to the new profile, ties `EMS_PIN_2_0_3` to the
    CONFIRMED/APPLICABILITY names and to every citation in `PINNED_APPLICABILITY_RECORDS.json`, and ties the
    superseded set to `CONFIRMED_EMS_PIN`, `BOUND_AUTHORITY_BLOB` and the `COUNTS_PATH` basis.
  - `test_the_approved_profile_is_byte_unchanged` keeps the DEMO-1A literals as facts about that file. The WSPLIT-01
    comment now says the split is retired.
  - Code counts 15 -> 16; profile code set 3 -> 4; stage-2 cases 8 -> 9.
  - A `superseded_commit` case and its driver and leg were added, so
    `test_each_request_check_is_load_bearing[SVC_EMS_PIN_SUPERSEDED]` is NEW and PASSED.
- `tests/test_run_service_store_journal.py`:
  - R67-10: the stage-map node keeps its id. It gains a docstring saying 21. Counts are 21, `(12, 4)` and
    `Counter {1: 12, 2: 4, 3: 5}`. The module docstring line now says "21 since Phase 67".
  - **X67-06 (disclosed):** :327 `21 + 1 + 5 + 3 + 4 + 6` -> `22 + 1 + 5 + 3 + 4 + 6`; :395 `60`/`20` -> `63`/`21`.
- `tests/test_run_service_chain.py`, **X67-05**: :189 `== 20` -> `== 21`, and no other line. Numstat `1 1`. The HEAD
  bytes were saved to SCRATCH `67-06-test_run_service_chain.py.before.bytes` first.
- `tests/suite_shards.json`: `tests/test_v67_repin.py` was added after `tests/test_v66_ruled_reds.py`.

## Collect and shard counts (R66-D13)

One background whole-tree `--collect-only -q` gave `PYTEST_EXIT=0`, 304 file lines and 9450 nodes.
`67-06-shards.py` (sha256 `a865878e1da2723739f45f93055c8c845d9837e99d0b513bbaeeba3511ba86e9`) wrote:

| | before | after |
|---|---|---|
| shards 1 to 5 | 57 / 1534 / 1628 / 1498 / 1305 | unchanged |
| shard-6 | 3419 | 3428 |
| `unsharded_collected` | 9441 | 9450 |

The delta is +9: 8 new nodes plus 1 parametrised node. A re-run of the script reproduces delta 0 (`SHARDCOUNT_OK`).
The X67-05/06 edits change no node id, so the counts stand.

## Targeted judgement over the whole 67-FILESET.txt (X67-08)

35 serial background runs were made: groups A (run_service, 38 files), crash, B (3 closing packets), D (13 files),
one run per demo0 file, and the 6 `*_mutation_kills.py` files. Every run had 0 processes before it and
PowerOnline=True; exit codes and seconds are in their own files.

- No run was killed.
- The longest was `test_demo0_terminal_determinism.py`, 1433 s, under its 3,600 s cap as the slow subprocess-build file.
- Every 900 s group fitted: B 733 s, D 342 s, crash 332 s, A 214 s, `test_demo0_summary.py` 500 s,
  `test_demo0_terminal_refusals.py` 504 s.
- `test_demo0_summary_mutation_kills.py` took 505 s.
- Judged 3084 nodes, equal to the fileset's collected 3084: 2398 PASSED, 686 FAILED, judge `JUDGE_OK`. The judge is
  `67-06-judge.py`, sha256 `437cf52d219c22ea6eaa58286b74dacbadd27e433b5a9bedf15263b3013446f0`.

How the 686 red nodes compare with 67-PREREG-2.md:

| Class | Count |
|---|---|
| 67-PREREG-2.md cause DERIVED | 668 |
| 67-PREREG-2.md cause HARNESS | 2 (`test_ems_v2_output_regen.py`) |
| 67-PREREG-2.md SEMANTIC in authorization / applicability_pin / entry_sources (67-07) | 9 |
| § Allowlist SEMANTIC-NEWSTOP `tests/test_run_service_authorization.py::test_all_refusal_codes_are_pairwise_distinct_and_equal_their_names` | 1 |
| X67-07 DERIVED by import `tests/test_run_service_retained_gaps.py::test_the_null_binding_set_refusal_is_load_bearing` | 1 |
| red only while uncommitted, both PASSED after C67-P (`2 passed`) | 2 |
| red before Phase 67, ruled environmental re-baselines, FAILED in BASE65 | 3 |

The two pre-commit nodes are `test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob` and
`test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`.

The three environmental nodes are:
- `test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` (R66-C01)
- `test_demo0_summary.py::test_a_stale_provenance_value_is_detected` (R66-C02)
- `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` (R66-C03)

Each was ruled "Re-baseline: environmental (Recommended)" in 66-RULINGS-CHECKPOINT.md and is FAILED in BASE65.

- Must-pass nodes: every 67-PREREG-2.md SCHEMA node, and every SEMANTIC node of `test_run_service_request.py` and
  `test_run_service_store_journal.py`, PASSED.
- Forbidden files: no `test_run_service_chain.py` or `test_run_service_pins.py` node is red (pins 9 PASSED).
  `tests/test_v6_closing_packet.py` is green (group B `115 passed`), so A2 holds.
- No census test is red after the docs file landed, so A7 holds. All demo0 nodes were judged; the only demo0 reds are
  the three environmental nodes above.
- X67-07: 67-PREREG-2.md missed the `retained_gaps` node because `test_run_service_retained_gaps.py` was in none of
  the G1-G5 groups. It fails through `_assert_interrupted` imported from `test_run_service_resume.py`, whose RUN_ID is
  pre-registered DERIVED. 67-08's regeneration is expected to heal it.

## Lint

- `ruff check` over the 5 edited Python files (`run_service_request.py`, `test_v67_repin.py`,
  `test_run_service_request.py`, `test_run_service_store_journal.py`, `test_run_service_chain.py`):
  `All checks passed!`. The first pass reported I001 import order in `test_run_service_request.py`, which I fixed by
  hand, not with `--fix`.
- `tests/test_lint_line_length_regression.py`: 3 PASSED, both in the focused re-run and in group D.

## Delta checks (after C67-P)

PORC_SAME (porcelain equals the 67-06 plan-start snapshot, 268 lines) · REFS_SAME ·
`git diff --name-only HEAD -- src tests schemas docs` prints only the X67-02-exempt `tests/demo3_run_request_draft.py`
· `ENTRY_CHAIN_DEMO1A_UNCHANGED` · no deletions in C67-P · every SCRATCH script `grep -c '\.\./ems'` = 0.

## Deviations from Plan

1. **[STOP, then ruled] The first attempt stopped.** Four nodes the plan did not name turned red (chain :189,
   store_journal :327 and :395, `retained_gaps`), and the single-process fileset run could not meet the 900 s limit.
   Nothing was committed. The developer ruled X67-05..08, and C67-P therefore includes `tests/test_run_service_chain.py`.
2. **[X67-06] Two further store-journal counts** were updated besides the R67-10 node.
3. **[X67-08] The targeted run was serial groups,** not one process, with per-file demo0 runs and 3,600 s caps for
   terminal_determinism and the six mutation-kill files.
4. **The diagnostic group C run of the first attempt ran 2,286 s,** over the 900 s limit, before I stopped it. Its
   outcomes were not used. Every node was re-judged under X67-08.
5. **The load-bearing leg** uses the `monkeypatch` def parameter with `undo()`, as the dispatch requires, instead of
   the plan's `MonkeyPatch.context() as patch`. It is in memory only, and no context is bound to `monkeypatch`.
6. **Hand-revert backups** were made for the 7 listed existing files plus the chain file. The plan said "eight
   existing listed files"; seven exist.
7. **X67-02:** the pre-existing ` M tests/demo3_run_request_draft.py` is exempt, and its porcelain line is unchanged.
8. **The three environmental demo0 reds** are judged as pre-existing ruled re-baselines (R66-C01..C03, BASE65 FAILED),
   not as STOPs. That is my reading: this commit does not turn them red. It is disclosed here for the orchestrator.

## Threat register (T-67-06-01..11)

- T-01 and T-02: the superseded and load-bearing tests PASS.
- T-03: `test_hand_checks_agree_with_the_request_schema` PASSED, and the schema-pin test PASSED.
- T-04: the profile digest test PASSED, and the apply script checked the digest.
- T-05: the stage-map test PASSED.
- T-06: the 2.0.3 strings count 1/1/1 in the src.
- T-07: pins 0 red, the DEMO-1A test PASSED, and `docs/demo1a` is unchanged.
- T-08: no unregistered node after the rulings (`JUDGE_OK`).
- T-09: `test_suite_shard_partition.py` passed in group D.
- T-10: the RED import/collection count is 0.
- T-11: PORC_SAME and REFS_SAME.

## Known Stubs

None.

## Self-Check: PASSED

- `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` and `tests/test_v67_repin.py` exist in C67-P.
- `321e9d0a4f` is in `git log`.
- SCRATCH holds `67-06-red.txt`, `67-06-green.txt`, `67-06-collect.txt`, `67-06-x08-*.txt`, `67-06-judge-x08.txt`
  and `67-06-postcommit.txt`.
