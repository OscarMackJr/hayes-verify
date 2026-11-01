---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 08
subsystem: run-service
tags: [retained-set, replay, acceptance, gap-closure, load-bearing-tests]
requires:
  - phase: 45-live-entry-on-recorded-responses-closing-re-measurement
    provides: plans 45-01..45-05 (retained verifier, stage 2, recovery, LIVE-04 gates), 45-REVIEW.md, R45-05, R45-06
provides:
  - CR45-C1/W6 closed (fixture-only run never seals a retained alias)
  - CR45-C2 closed (FAILED retained replay needs its bound set; test 7 flipped)
  - CR45-W1, W3, W4, W5 closed
affects: [45-06, 45-07]
tech-stack:
  added: []
  patterns: [in-memory disarm legs on a second pytest.MonkeyPatch(), view digest from verified bytes]
key-files:
  created: [tests/test_run_service_retained_gaps.py]
  modified:
    - src/hayes_verify/run_service_retained.py
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_retained_recovery.py
    - tests/test_run_service_retained_gates.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
requirements-completed: [LIVE-02, LIVE-03, LIVE-04]
duration: single session
completed: 2026-11-01
---

# Phase 45 Plan 08: Pre-freeze review gap closure Summary

CR45-C1/C2 and ruled Warnings W1, W3, W4, W5, W6 are closed with no new code, count or pin: a fixture-only run over `<set>/materialised` is refused (exit 35, nothing written), a FAILED retained replay certifies only its bound set, acceptance and stage 2 share one verified view, and both gate load-bearing tests now run the real gate.

## Commit

- `8eb1c66549` fix(45-08): close CR45-C1/C2/W1/W3/W4/W5 (R45-05, R45-06); test 7 expects REPLAY_CORPUS_MISMATCH over a substituted set
  - `git show --name-status HEAD`: M `run_service_entry.py`, M `run_service_retained.py`, M `suite_estimates.json`, M `suite_shards.json`, A `test_run_service_retained_gaps.py`, M `test_run_service_retained_gates.py`, M `test_run_service_retained_recovery.py` (exactly the seven paths).

N0 = 268 at HEAD 61223acf29; `git status --porcelain | wc -l` = 268 after the commit. No scratch file in the repo. `git diff --quiet -- pyproject.toml contracts .gitignore` EXIT=0.

## What changed

Retained module (R1-R5 of the plan's Design): `carries_retained_alias`, `_set_digest_of` (the verifier's returned digest is computed from the bytes it read, `record_raw` kept beside `raw`), `_provenance_reads_ok` (int 200 and `error` None, else `RETAINED_SET_UNREADABLE`), `_fixture_entries_match` (else `RETAINED_BASE_FIXTURE_DIFFERS`), `acceptance_problem(bound_digest=)` (else `RETAINED_SET_BINDING_DIFFERS`).

Entry (E1-E6): `_fixture_carries_retained_alias`, the fixture-only branch of `_stage_two_arguments` (cause `RETAINED_OUTER_RECORD_ABSENT`), the one-view stage-2 digest compare, `_retained_acceptance_problem(bound_digest=)`, `_retained_target_problem` called through `globals()` at the top of the inner `try:` of `_run_opened` and `_verified_rebuild`, `run` computing the digest before the view and refusing a retained alias with `SVC_FIXTURE_MANIFEST_UNREADABLE`, and the new FAILED-retained branch in `replay` (comment cites T-43-50) with its dead first `if` removed. Docstrings of `run`, `replay` and `_stage_two_arguments` updated.

Tests: 14 new tests in the gaps file with seven in-memory load-bearing legs; test 7 in the recovery file changed in its two assertions and one docstring sentence only; the two gate load-bearing tests in the gates file rewritten (bodies and the one docstring bullet).

## Evidence

Summary lines, verbatim (each from its file under the scratchpad `p45-08/`'s parent):

- Pre-commit single files: gaps `14 passed in 6.71s`; recovery `7 passed in 5.36s`; gates `12 passed in 8.99s`.
- Pre-commit W-A run (gaps, recovery, gates, `test_run_service_entry_gates.py`): `47 passed in 20.11s`.
- (a) after the commit, `tests/test_run_service_*.py` in one process (the whole crash matrix): `1324 passed in 478.34s (0:07:58)`. Expected 1324 (1310 plus 14).
- (b) `tests/test_lint_line_length_regression.py tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py tests/test_demo1a_profile_boundaries.py`: `46 passed in 38.93s`.
- (b2) the plan's additional gates (`test_suite_shard_six_tools.py`, `test_demo2_layer_confinement.py`, `test_demo1b_phase30_governance.py`, `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`): `48 passed in 29.62s`.
- (c) observation-record run over the seven non-gaps `tests/test_run_service_retained*.py` files: `72 passed in 68.45s (0:01:08)`.

(c) record-compare output, verbatim (T-45-59):

```
NODES 49 49
LINES 140 140
DIFF tests/test_run_service_retained_recovery.py::test_replay_of_a_failed_retained_run_rederives_its_cause
  before ['run\tFAILED\tSVC_FIXTURE_ASSEMBLY_REFUSED\tNone', 'replay\t()', "replay\t('REPLAY_STOP_DIFFERS',)"]
  after  ['run\tFAILED\tSVC_FIXTURE_ASSEMBLY_REFUSED\tNone', "replay\t('REPLAY_CORPUS_MISMATCH',)", 'replay\t()']
DIFF_NODES 1
```

This equals the pre-registered after-sequence: only test 7 differs, so no existing `_is_load_bearing` disarmed leg changed its observed value.

Counts, as at HEAD: `RETAINED_CAUSE_CODES` 14, `REPLAY_FINDING_CODES` 13, `globals()["_seal"](...)` sites 14, `except Exception` handlers 2 in the entry (scratch AST count on HEAD and on the edited file). `git diff --quiet HEAD~1 HEAD` on the crash matrix and the retained, entry, seal and refusals test files exits 0. Recovery file: 6 removed lines (2 docstring, 4 assertion), 7 test functions unchanged. Gates file: hunks confined to the docstring bullet and the two test bodies. Gaps file: 8 `_is_load_bearing` mentions, 15 `pytest.MonkeyPatch()`, 0 `with ... as monkeypatch`, 0 un-negated "from GitHub" lines. Real gate calls in the gates file: 5 and 4 (at least 4 each).

RED (recorded before relying on any GREEN): with the HEAD bytes of the two src files written back by hand (binary write from a copy; no git undo) and the new bytes restored afterwards (sha256 verified equal to the saved copies), the gaps and recovery files gave `14 failed, 7 passed`. By assertion: `test_a_forged_fixture_entry_digest_is_refused` (`None == 'RETAINED_BASE_FIXTURE_DIFFERS'`), `test_fixture_entries_match_is_load_bearing` (same), `test_a_retained_response_that_did_not_read_is_refused` and `test_provenance_reads_ok_is_load_bearing` (`None == 'RETAINED_SET_UNREADABLE'`), `test_a_fixture_only_run_over_a_materialised_directory_is_refused` (SEALED, reason None, not `SVC_FIXTURE_MANIFEST_UNREADABLE`), `test_the_retained_alias_refusal_is_load_bearing` (same), `test_the_acceptance_view_digest_compare_is_load_bearing` (reason None, run sealed, package `7381a31d...`), the C2b test and `test_the_failed_replay_set_compare_is_load_bearing` (`() == ('REPLAY_CORPUS_MISMATCH',)`), `test_the_stage_two_target_recheck_is_load_bearing` (`'SEALED' == 'FAILED'`), and test 7 itself in the recovery file (`() == ('REPLAY_CORPUS_MISMATCH',)`). By absent name only (no assertion RED; proof is the refused/disarmed/restored legs): `test_carries_retained_alias_reads_the_records` and `test_stage_two_refuses_a_retained_alias_in_a_fixture_only_run` (`DID NOT RAISE`), `test_the_rebuild_target_recheck_is_load_bearing` (`_retained_target_problem` absent). `test_the_verified_view_digest_is_the_set_digest` passed at HEAD, as the plan predicted, since the digest value does not move (`97cf9d45...5180`).

Pre-registered values reproduced: stage-1 digest `97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180` unchanged; retained package `89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6` on the disarmed alias and disarmed target legs; C1 natural path exit 35 with an empty store, command stderr `""`; test 7 flipped to `('REPLAY_CORPUS_MISMATCH',)` over the tampered set and `()` over the bound one.

## R45-03 disclosure

The corpus under every set is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30 synthetic corpus (its own `$comment`: authored for fixture use only, never a live capture). The origin label `RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam" and is never "obtained from GitHub". No live run, network access, credential, push, dispatch or promotion occurred; every test ran under the netblock plugin.

## Deviations from Plan

None in behaviour. One ordering note: the src edits were written before the new tests, so the plan's "RED at HEAD" was produced afterwards by hand-swapping the HEAD src bytes in and out (see RED above) rather than by running the tests first. The first lint pass caught two over-long lines in the retained module, fixed before any test run. No Rule 1-4 deviations, no auth gates.

## Carried, not fixed

CR45-W2 (T-45-61, accepted by R45-06) and CR45-I1..I5 (not ruled) are carried unchanged. T-45-62 (`method` other than GET accepted by the verifier) is accepted and carried to the Phase 46 review packet.

## Known Stubs

None.

## Threat Flags

None. No new endpoint, auth path or file-access surface; the added fixture read in stage 2 is the existing `_fixture_manifest` seam.

## Self-Check: PASSED

- Seven committed paths present; `8eb1c66549` present in `git log`; porcelain 268; no STATE.md, ROADMAP.md or REQUIREMENTS.md edits.
