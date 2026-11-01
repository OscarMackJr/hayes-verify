---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 04
subsystem: run-service
tags: [retained-set, seal, resume, rebuild, replay, stage-2, D45-01, D45-03, D45-04, SC3]
requires: ["45-03"]
provides:
  - "run_service_entry._seal retained check, _retained_package_problem, _expected_package_corpus, _resume_retained_digest, _replay_retained_matches, _stage_two_keywords"
  - "retained_set_directory threaded through _existing_run, _resume_drift, _verified_rebuild and replay"
  - "tests/test_run_service_retained_seal.py, tests/test_run_service_retained_recovery.py, tests/test_run_service_retained_gates.py"
affects: [45-05]
key-files:
  created:
    - tests/test_run_service_retained_seal.py
    - tests/test_run_service_retained_recovery.py
    - tests/test_run_service_retained_gates.py
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
requirements-completed: []
completed: 2026-11-01
---

# Phase 45 Plan 04: the seal refuses an inner document without its outer record Summary

`_seal` now refuses a SEALED package whose retained binding differs from the manifest's and seals
FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with cause `RETAINED_SET_BINDING_DIFFERS` or
`RETAINED_OUTER_RECORD_ABSENT`; resume drift names `RETAINED_SET_SHA256`; the
VERIFY_PACKAGE_THEN_SEAL rebuild and `replay` run stage 2 over the retained set. The retained
content here is the Phase 30 synthetic corpus, recorded through a test double; it was never obtained
from GitHub (S16, R45-03).

## Facts

- N0 (full `git status --porcelain | wc -l`) = 268 at start and after the commit.
- Commit: `6ee7f6baa6`
  `feat(45-04): the seal refuses an inner document without its outer record; resume, rebuild and replay run stage 2 (D45-01, D45-03)`.
  `git show --name-status`: `M` entry, `M` both shard files, `A` the three new test files. Exactly the
  six plan paths.
- `git diff --quiet HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py` EXIT=0 (unedited).
- `globals()["_seal"](...)` call sites by AST: 14 (unchanged). `REPLAY_FINDING_CODES` references in
  the entry: 5, equal to HEAD. No new reason code, finding code or `_seal` call site.

## Design as built

- `_seal(..., retained_set_directory=None)`: for SEALED with a package, `globals()["_retained_package_problem"]`
  (-> `retained.package_binding_problem`) runs first; a cause turns the seal into FAILED
  `SVC_FIXTURE_ASSEMBLY_REFUSED`, cause set, package None. In `_run_opened` the package is already
  published, so the refusal leaves a package beside a FAILED record; the next invocation answers
  `STORE_LOG_NOT_INTACT` (exit 33). Designed residue T-45-31, tested.
- `sealing` dicts of `_run_opened` and `_existing_run` gain `**_retained_keyword(...)`, so a
  fixture-only run's calls are unchanged.
- `_expected_package_corpus(manifest, dir)`: the manifest's base digest when it binds no set, else the
  index's `materialised_manifest_sha256` after the set digest matches the manifest's; None otherwise.
- `_resume_drift` gains the keyword and binds `retained_set_sha256` via `_resume_retained_digest`
  (None without a set, 64 zeros when it refuses); "all ten" became "all eleven".
- `_replay_retained_matches` and `_stage_two_keywords` are name-looked-up entry helpers.
- `replay` rebuilds through `**globals()["_stage_two_arguments"](...)` in both build sites.

## Deviations from Plan

1. [Rule 1/3, design detail] The plan's replay text says a retained manifest replayed without its set is
   `REPLAY_CORPUS_MISMATCH`. For a FAILED assembly-refused run that cannot use the digest compare
   (a set changed after acceptance has a different digest by construction, and the plan's own
   test 7 expects `()` with that set). So the digest compare applies to SEALED runs only; the FAILED
   branch re-derives the cause through stage 2, and returns `REPLAY_CORPUS_MISMATCH` only when a retained
   manifest is replayed with no set at all. No new finding code.
2. `ruff format` was run on the entry; it changed only two lines of my own edits (the diff against
   HEAD is 115 added, 9 removed).

## Verification (summary lines verbatim)

| Run | Line |
|-----|------|
| Task 1 verify (entry, retained_entry, terminal, seal) before test file | `63 passed in 27.45s` |
| `tests/test_run_service_retained_seal.py` | `5 passed in 3.51s` |
| `tests/test_run_service_retained_recovery.py` | `7 passed in 4.99s` |
| `tests/test_run_service_retained_gates.py` | `3 passed in 0.79s` |
| gates + ledger + entry_gates + recovery + seal | `50 passed in 10.78s` |
| every `tests/test_run_service_*.py` (crash matrix included, unedited) + line-length regression + shard partition | `1320 passed in 443.86s (0:07:23)` |

No crash-matrix pin moved; the 45-03 seal-agnostic leg stayed green. DEMO-0 was not run (this plan
does not touch it).

## Acceptance greps

`as monkeypatch` forms 0 in all three new files; `pytest.MonkeyPatch()` 7 (seal), 11 (recovery);
`_is_load_bearing` 5 in recovery (3 required); non-"never" "from github" lines 0 in all three; "all
eleven" 1.

## Threat model coverage

T-45-24/25 by the seal tests (check shown load-bearing: refused, disarmed SEALED, restored refused);
T-45-26 by the gate with planted and load-bearing controls; T-45-27/28/29 by the recovery tests,
each with a disarm leg; T-45-30 by the unedited crash matrix (14 seal sites); T-45-31 accepted and
tested.

## Known Stubs

None.

## Self-Check: PASSED

Commit `6ee7f6baa6` and the three new test files exist; N0 holds at 268.
