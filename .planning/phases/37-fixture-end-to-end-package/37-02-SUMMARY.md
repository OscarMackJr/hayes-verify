---
phase: 37-fixture-end-to-end-package
plan: 02
subsystem: testing
tags: [fixtures, demo3, manifest, criteria-ruling]
requires: ["37-01"]
provides: ["clean and mismatch fixture manifests under tests/demo3_run_fixtures/", "fixture builder", "hygiene and evidence-tree-state helpers"]
affects: ["37-03", "37-04", "37-05", "37-06", "37-07"]
key-files:
  created:
    - tests/demo3_fixture_run_corpus.py
    - tests/demo3_fixture_run_hygiene.py
    - tests/demo3_run_fixtures/clean/manifest.json
    - tests/demo3_run_fixtures/mismatch/manifest.json
    - tests/test_demo3_fixture_run_corpus.py
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
  modified:
    - tests/suite_shards.json
requirements: [EVAL-04]
completed: 2026-10-09
---

# Phase 37 Plan 02: Fixture manifests Summary

Two committed fixture manifests (clean, and a three-slot mismatch) built by code outside the
`tests/fixtures/` census tree, with 013 and 042 written to the ruled values read from the criteria
record, and 13 tests that pin them by rebuild, ruled value, sweep and structure.

## Commits

- ab0c69e4c7 Task 1: two helpers, two manifests, ledger (all `A`)
- 95cace72b4 Task 2: test file (`A`), `tests/suite_shards.json` (`M`, +1 line, 0 removed), ledger (`M`, +33, 0 removed)

## Digests

| Fixture | manifest sha256 (committed bytes) | corpus_sha256 |
|---|---|---|
| clean | 37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31 | 37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31 |
| mismatch | e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f | e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f |

Each pair is equal because the committed bytes are the canonical re-serialisation.

## Test runs

- Hygiene leg alone (`-s`): `hygiene leg (reported, not reported, reported): True False True`; 1 passed in 0.44s.
- RED (b) on `test_the_clean_manifest_differs_from_the_phase_36_content_in_exactly_the_two_ruled_slots`
  with the expected set changed to `set()`: `1 failed in 0.82s`, the assertion names S013_RULESETS and
  S042_WORKFLOW_BLOB; restored by hand, sha256 equal to the backup.
- Verify run (new file + `test_suite_shard_partition.py` + `test_demo2_fixture_sweep.py`): `88 passed in 4.65s`; 13 items from the new file.
- `tests/test_lint_line_length_regression.py` after the commit: `8 passed in 11.89s`.
- Task 1 verify command printed `(True, True, 0, [], [], True, {'TAG_PATTERN': 'refs/tags/*', 'PATTERN': 'checkov'})`.

## Decisions

- `hygiene.tree_state` delegates to `test_aa4_run_record_sink._evidence_tree_state`; the import worked, so no local walk was written (recorded in the ledger).
- The builder uses `demo3_fixture_content._rulesets_bytes`, `_json_bytes` and `_WORKFLOW_TEXT` (module attributes of a pinned-untouched helper) rather than re-spelling them; it never imports `demo3_synthetic_criteria`.
- `test_demo3_fixture_content.py` lives in shard-3, but P15 names `shards[0].files`; the row was inserted there after `tests/test_demo1b_run.py` (sorted position).

## Deviations from Plan

None. No P14 stop, no denial, no repair, no forbidden command attempted. One hand-revert: the
disarmed assertion in the test file (Edit from the scratch backup; sha256 equal, committed file
unaffected). An accidental empty interactive interpreter launch from a stray heredoc exited at once
with no effect.

## Pre-registration check

This plan did not measure the 10 PASS / 6 HUMAN_REVIEW_REQUIRED / 0 FAIL / 5 UNSUPPORTED figures; that
reading is later plans'. Task 2's acquisition test shows all six classes ACQUIRED for the manifest records.

## Known Stubs

None.

## Threat Flags

None. The new files add no network, auth, file-access or schema surface beyond tmp_path-confined
plants; `evidence/` is only read and hashed (`EVIDENCE_UNCHANGED 28 a87635ac...78ba`).

## Final readings

HEAD 95cace72b4; porcelain count 266 after each commit (267 once this SUMMARY is added); E0 = 1,
G0 = 3; P5 pinned-file diff `EXIT=0`; conftest/`__init__` count 0; `git ls-files tests/fixtures | wc -l` 47 before and after; no interpreter left running.
`$SP` = C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-02.

## Self-Check: PASSED

Created files exist and both commits are on the branch (ab0c69e4c7, 95cace72b4).
