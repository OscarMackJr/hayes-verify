---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 05
subsystem: run-service binding
tags: [WBIND-01, WSPLIT-01, D63-01, D63-02, R63-01, R63-02, Q4]
requires: [63-04]
provides:
  - the WBIND-01 negative control: the real v1 bytes refused by the sha pin, a v1-citing records file refused by the citation check, each leg load-bearing in memory
  - the WSPLIT-01 named test test_each_pin_is_checked_in_its_own_place
  - docs/ems_v2/ems_v2_pin_split_record.md (the committed split record, sha256 f3817379...38fd)
  - the profile and ruling-record byte pin test_the_approved_profile_is_byte_unchanged
affects: [63-06]
key-files:
  created:
    - docs/ems_v2/ems_v2_pin_split_record.md
  modified:
    - tests/test_run_service_applicability_pin.py
    - tests/test_run_service_entry_sources.py
    - tests/test_run_service_request.py
decisions:
  - "Agent pick under the delegation (pre-registered in the plan, 63-RULINGS-PLAN.md 'Disclosed, not ruled'): the split record's location and name docs/ems_v2/ems_v2_pin_split_record.md"
metrics:
  completed: 2026-11-23
  tasks: 3
---

# Phase 63 Plan 05: negative control and pin split -- summary

After the binding switch (C63-4), this plan adds tests and one record. There is no src change.

- **WBIND-01.** A v1-citing records file is refused by each of two checks:
  - leg 1: the real v1 bytes are refused by the sha pin (`SVC_APPLICABILITY_FILE_DIGEST_MISMATCH`);
  - leg 2: the staged 2.0.3 records rewritten to cite the v1 triple, with the sha pin patched to match, are refused
    by the citation check (`SVC_APPLICABILITY_FILE_NOT_BOUND`).

  Each leg is disarmed and restored in memory.
- **WSPLIT-01.** A named test shows that the profile pin and the 2.0.3 applicability authority are each checked
  only in their own place. A committed record states the split as ruled at Q4. The profile and its ruling record are
  byte-pinned.

Dispatch: this plan runs under `.planning/v6.5-DISPATCH-RULE.md`. The dispatch check of record is
`63-DISPATCH-CHECK.py.txt` (CHECK63, as fixed at `86f35301dd`). The executor touched only the plan's permitted paths.

## Commits

| Commit | Hash | Paths |
|--------|------|-------|
| C63-5a | `5ae4d90626ed0e3d98f0a8b12ecc424aa14a7edf` (parent PLAN_BASE `521b2c87f29379961f9dd830d4b420f4850d91d7`) | `M tests/test_run_service_applicability_pin.py` (+207 -0) |
| C63-5b | `6ec911c75a1ba2017b127566145d52beb5d68bf0` (parent C63-5a) | `A docs/ems_v2/ems_v2_pin_split_record.md` (+20), `M tests/test_run_service_entry_sources.py` (+140 -0), `M tests/test_run_service_request.py` (+23 -0) |
| SUMMARY | this commit | `63-05-SUMMARY.md` alone |

No existing line changed in any of the three test files (0 deleted lines each). None of the edited files,
this SUMMARY included, contains either of the two strings the dispatch forbids (the WGATE-01 reader module name
and the DEMO-1B run module name); the Task 1/2 verify greps printed 0. No new test file was added, so there is
no R62-01 shard row.

## The 13 new nodes (no parametrization)

- `tests/test_run_service_applicability_pin.py` (5 -> 14):
  - `test_the_run_service_triple_equals_the_builder_triple`
  - `test_the_v1_negative_control_is_the_real_v1_bytes`
  - `test_the_installed_records_are_not_the_v1_bytes`
  - `test_the_real_v1_bytes_are_refused_by_the_sha_pin`
  - `test_a_v1_citing_records_file_is_refused_by_the_citation_check`
  - `test_no_src_module_reads_the_v1_negative_control`
  - `test_the_v1_negative_control_walk_is_load_bearing`
  - `test_the_entry_cites_only_the_applicability_triple`
  - `test_the_citation_source_check_is_load_bearing`
- `tests/test_run_service_entry_sources.py` (9 -> 12):
  - `test_each_pin_is_checked_in_its_own_place`
  - `test_the_pin_split_record_states_the_ruled_split`
  - `test_the_pin_split_record_check_is_load_bearing`
- `tests/test_run_service_request.py` (42 -> 43):
  - `test_the_approved_profile_is_byte_unchanged`

## Measurements

- **Task 1.** The pin file gave `14 passed in 0.70s` (exit 0), with ruff clean. The line-length regression gave
  `8 passed`. The verify one-liner printed `TASK1_OK`.
- **Task 2.** The split record measured 2217 B, 20 lines, no CR, sha256
  `f3817379ed23086757f4c589b0f9c7f6759c44adcb4261664fcefe371bf538fd`, matching the pre-registered figures.
  - `test_run_service_entry_sources.py -k "pin or split"` gave `3 passed, 9 deselected`.
  - The request file gave `43 passed`.
  - Ruff was clean on both files, and the line-length regression gave `8 passed`.
  - The profile (`347364b8...`) and `23-CHECKPOINT-PROFILE-REVIEW.md` (`b8aeaaa9...`) are diff-quiet against BASE
    `f46c390cc9`.
  - The verify one-liner printed `TASK2_OK`.
- **Task 3.**
  - Run `seam` (the same file list as 63-04 run `seam`): `14 failed, 195 passed in 37.91s`. That is 182 + 13
    new = 195.
  - Run `sweeps`: `10 passed in 27.91s`, `PYTEST_EXIT=0`.
  - `63-05-judge.py` (copied from `63-04-judge.py --stage pre`) printed `CARRIED 98 sha 69647bf1; in this run's
    files 14`, `SEAM nodes 209 passed 195 red 14`, `NEW_63_05 13 all PASSED`, `SWEEPS nodes 10 PYTEST_EXIT=0`
    and `JUDGE_OK 63-05`.
  - The red set is exactly the 14 carried nodes: command 3, entry 7, entry_sources 4, the last being the four
    carried masked-row nodes.
- **CHECK63.** After C63-5a and again after C63-5b, `--end HEAD --self-test` printed `SELF-TEST 93/93` and
  `COVERAGE OK sub-rules=73 mutated=72 unreachable=1`, and `--end HEAD` printed `PLANS 14` / `PROBLEMS 0`.

## RED proofs (in memory, `pytest.MonkeyPatch.context()`, scratch runners)

Every run below followed the same pattern: the test passed armed, failed with an AssertionError under the mutation,
and passed again once restored.

- **Legs 1 and 2** (`63-05-red1.py`). `entry._PINNED_CHECKS` was patched to drop the
  `(SVC_APPLICABILITY_FILE_DIGEST_MISMATCH, "_pinned_file_digest_matches")` pair, leaving 2 checks.
  - Both `test_the_real_v1_bytes_are_refused_by_the_sha_pin` and
    `test_a_v1_citing_records_file_is_refused_by_the_citation_check` went RED.
  - The length was back to 3 after restore.
- **Walk and citation-source checks** (controls, same runner).
  - The walk with the token `PINNED_APPLICABILITY_SHA256` found `['src/hayes_verify/run_service_entry.py']` and
    scanned 96 files, so the walk is not vacuous.
  - `_citation_source_problems` on the entry source with every `request_contract.APPLICABILITY_` renamed gave
    three problems.
- **Split test** (`63-05-red2.py`).
  - `entry._applicability_bound` was replaced by a wrapper that takes the wanted citation from
    `manifest["ems_authority_pin"]`, as before C63-4. `test_each_pin_is_checked_in_its_own_place` went RED.
  - In a second mutation, `request_contract._ems_pin_matches` was made to accept the 2.0.3 commit. The test went
    RED again.
- **Record test.** `entry.PINNED_APPLICABILITY_SHA256` was patched to a different value, and
  `test_the_pin_split_record_states_the_ruled_split` went RED.
- **Profile pin.** The module's `RULING_RECORD_SHA256` was patched, and `test_the_approved_profile_is_byte_unchanged`
  went RED.

All load-bearing legs inside the tests use `pytest.MonkeyPatch.context() as patch:` (or `inner`). No test rebinds
`monkeypatch` or disarms anything on disk. The only on-disk plant is under `tmp_path` (the walk leg, by design).

## Deviations from Plan

1. **Ruff forced a line-neutral reshaping in `test_run_service_entry_sources.py`.**
   - The first draft of `_split_record_lines` used `" ".join(...)` and an implicitly concatenated string literal.
   - Ruff flagged them as FLY002 (twice) and ISC004.
   - They were rewritten as f-strings and as a parenthesised concatenation before the commit. The required lines
     are unchanged.
2. **Judge invocation.** The plan's verify calls `63-05-judge.py` with no arguments, so this judge takes SCRATCH
   from its own directory instead of from `argv` (63-04's took it from `argv`). The judge also asserts that the 13
   new nodes PASSED and that the carried split per file is 3/7/4.

3. **A second SUMMARY commit.** The first SUMMARY commit (`94da874918`) named the two forbidden strings in prose.
   CHECK63 still read `PROBLEMS 0`, but the dispatch forbids those strings in any edited file. The fix is a new
   commit that touches this SUMMARY alone; the first commit was not amended.

No STOP occurred. There was no red outside the carried list and no new ruling was needed.

## Known Stubs

None.

## Self-Check: PASSED

C63-5a and C63-5b are in `git rev-list HEAD`. The four committed paths are present at HEAD. Before writing this
SUMMARY, the full porcelain (`-uall`), the porcelain count (268) and the diff sha256 (`d84eeab9...`) all matched
the before-snapshots; the Task 3 verify re-checks them after this commit.
