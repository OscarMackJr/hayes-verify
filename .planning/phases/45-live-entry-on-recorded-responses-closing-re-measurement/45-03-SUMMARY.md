---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 03
subsystem: run-service
tags: [retained-set, entry, acceptance, stage-2, optional-flag, D45-01, D45-06, D45-09, D45-10, R45-04]
requires: ["45-02"]
provides:
  - "run_service_entry.run(retained_set_directory=None), _retained_acceptance_problem, _retained_keyword, _stage_two_arguments, _OPTIONAL_PATH_FLAGS, the optional --retained-set flag"
  - "tests/test_run_service_retained_entry.py"
affects: [45-04]
key-files:
  created:
    - tests/test_run_service_retained_entry.py
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_crash_matrix.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
requirements-completed: []
completed: 2026-11-01
---

# Phase 45 Plan 03: retained replay at acceptance and in both build seams Summary

A retained set is now verified and its digest bound write-once at acceptance, a request whose target
differs from the set's is refused before a run (exit 35, nothing written), both build seams run stage 2
over the verified materialised directory, and `main` takes one optional `--retained-set DIR` flag with
no mode. The entry closure reads 18. The retained content here is the Phase 30 synthetic corpus,
recorded through a test double; it was never obtained from GitHub (S16, R45-03).

## Facts

- N0 (full `git status --porcelain | wc -l`) = 268 at start, after each commit, and at the end.
- Commit 1 (prior executor): `b3ac4bc5e4`
  `feat(45-03): retained replay at acceptance and in both build seams, one optional flag; entry closure 17 -> 18 (D45-01, D45-09, D45-10)`.
  `git show --name-status`: `M` entry, `M` both shard files, `M` entry gates, `A` retained entry tests.
  Entry gates numstat: 4 added, 1 removed (`len(closure) == 17` -> `18`, plus the D45-09 lines).
- Commit 2 (this continuation): `test(45-03): add run_service_retained to the four crash-matrix run-service pins (R45-04)`.
  `git show --name-status`: `M tests/test_run_service_crash_matrix.py` only. File is LF; endings kept.
- `git diff --quiet -- pyproject.toml contracts .gitignore` EXIT=0.

## S15 stop and R45-04

After `b3ac4bc5e4` the four crash-matrix pins failed (4 failed), because each lists the run-service
modules by name and had no entry for `run_service_retained`. D45-09 permits only the entry-gate bumps,
so the prior executor stopped (S15). The developer ruled R45-04, "Authorize the four additions
(Recommended)", recorded verbatim in `45-RULINGS-EXECUTE.md`; its Scope allows one entry per pin, the
module in `RUN_SERVICE_MODULES`, and the "seven names" wording. Nothing else moved.

List lengths by AST, before -> after: `TRACKED_RUN_SERVICE_FILES` 7 -> 8, `RUN_SERVICE_MODULE_NAMES`
8 -> 9, `RUN_SERVICE_REACH_NAMES` 16 -> 17, `RUN_SERVICE_IMPORT_CLOSURE` 17 -> 18 (and
`RUN_SERVICE_MODULES` 8 -> 9). Wording updated: the "seven `hayes_verify` modules it binds" comment
(now eight), the reach test's "16 modules" (now 17) and the tracked-files test's "seven names" (now
eight). `from hayes_verify import run_service_retained as retained` added beside its sibling imports.
No assertion weakened; ruff clean on the file.

## Pre-registered ground truth, as reproduced

| Figure | Registered | Result |
|--------|-----------|--------|
| retained set digest | `97cf9d45...5180` | reproduced |
| stage-2 package sha256 | `89c5f652...49d6` | reproduced |
| bound corpus (materialised manifest) | `cd3baac8...8395` | reproduced |
| clean base package (disarmed swap leg) | `94826fc0...e2a3` | reproduced |

## Deviations from Plan (prior executor, accepted)

1. `test_a_retained_target_mismatch_is_refused_before_a_run` varies the request target instead of
   re-sealing the set with another target. It still checks `RETAINED_TARGET_MISMATCH`, exit 35 and nothing
   written; the target comparison is the same one.
2. `test_the_command_takes_one_optional_retained_set_flag` has extra refusal cases beyond the plan's
   list. Additive; nothing weakened.

## Verification (summary lines verbatim)

| Run | Line |
|-----|------|
| four R45-04 nodes | `4 passed in 1.61s` |
| `tests/test_run_service_crash_matrix.py` | `687 passed in 268.43s (0:04:28)` |
| every other `tests/test_run_service_*.py` + line-length regression + shard partition + shard six tools | `643 passed in 199.17s (0:03:19)` |
| DEMO-0 targeted (45-02's `DEMO0_TARGETED`) | `2 failed, 103 passed in 885.74s (0:14:45)` |

DEMO-0: failing ids are `test_every_provenance_entry_resolves_to_the_emitted_value` and
`test_a_stale_provenance_value_is_detected` in `tests/test_demo0_summary.py`, the known EMS-HEAD
provenance pair, identical to the 45-02 after-set (`2 failed, 103 passed`). No new id.

## Acceptance greps (re-run, output)

Task 1: `"--retained-set": "retained_set"` count 1; mode-like flags (`--live|mode|token|fetch|network`)
0; `make_fetch|github_get|demo1b_` in the entry 0; `with .* as monkeypatch` in the new test file 0 and
`pytest.MonkeyPatch()` 8; non-"never" "from github" lines 0; `tests/test_run_service_command.py`
unchanged since `3cc5fead9c` (EXIT=0).

Task 2: `assert len(closure) == 18` 1, `== 17` 0; gates numstat `4 1`; `Phase 45 puts` 0; `D45-01`
in the entry 5 (at least 2); commit-1 name-status lists the five plan paths; porcelain 268 = N0.

## Known Stubs

None.

## Self-Check: PASSED

Both commits are on the branch; the new test file and this summary exist; N0 holds.
