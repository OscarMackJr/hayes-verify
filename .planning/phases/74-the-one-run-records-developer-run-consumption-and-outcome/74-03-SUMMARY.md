---
phase: 74-the-one-run-records-developer-run-consumption-and-outcome
plan: 03
subsystem: v6.7 run records
tags: [v6.7, riskmvp, consumption-record, outcome-record, RRUN-01, RREC-02]
requires:
  - 74-02 (run SEALED, consumed; 74-CHECKPOINT-RUN.md `**Consumed:** yes`)
provides:
  - .planning/v6.7-RISKMVP-CONSUMPTION.json committed alone, unedited
  - 74-OUTCOME.md (RREC-02) and its pinning test tests/test_v67_outcome_record.py
  - 74-PHASE-RECORD.md with byte-copied 74-fetch.log and 74-run.log
  - RRUN-01 and RREC-02 ticked by hand
affects: [the orchestrator's Phase 74 verification and hand close; the v6.7 milestone close]
tech-stack:
  added: []
  patterns: [record name derived at runtime from store.V67_CONSUMPTION_RECORD_NAME, in-memory load-bearing mutations]
key-files:
  created:
    - .planning/v6.7-RISKMVP-CONSUMPTION.json
    - .planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-OUTCOME.md
    - tests/test_v67_outcome_record.py
    - .planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-PHASE-RECORD.md
    - .planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-fetch.log
    - .planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-run.log
  modified:
    - .planning/REQUIREMENTS.md
decisions:
  - "The phase record cites both D74-02 bindings: 74-CHECKPOINT-BINDING.md (attempts 1-4, superseded) and 74-CHECKPOINT-BINDING-2.md (Bound HEAD 5912d360be, in force for attempt 5 and the run)"
metrics:
  completed: 2026-12-06
  tasks: 3
  files: 7
---

# Phase 74 Plan 03: The one run's records -- consumption record, outcome record, phase record

The v6.7 consumption record (sha256 `4f51dab4...7d45477`) is committed alone and byte-identical to what the run wrote. 74-OUTCOME.md
cites the SEALED package (exit 0, not promoted) and is pinned by tests/test_v67_outcome_record.py, 3 passed with the store leg.
The phase record holds byte-exact transcripts of five fetch attempts and one run. RRUN-01 and RREC-02 are ticked by hand. No close
marker was written.

## Commits

| Task | Commit | Subject | Files |
|------|--------|---------|-------|
| 1 | `f71011899d` | docs(74): commit the v6.7 consumption record as written by the run | `A .planning/v6.7-RISKMVP-CONSUMPTION.json` |
| 2 | `9adc0dde86` | test(74): outcome record and its pinning test (D74-08) | `A 74-OUTCOME.md`, `A tests/test_v67_outcome_record.py` |
| 3 | `4510453823` | docs(74): phase record, run transcript, RRUN-01 and RREC-02 ticked | `A 74-PHASE-RECORD.md`, `A 74-fetch.log`, `A 74-run.log`, `M .planning/REQUIREMENTS.md` |

## Preconditions checked

- HEAD at start `023558e055` (74-02 SUMMARY). 74-CHECKPOINT-RUN.md says `**Consumed:** yes`.
- The record was untracked (`?? .planning/v6.7-RISKMVP-CONSUMPTION.json`). Working sha256 `4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477`
  equals the checkpoint value. record_kind `V67_RISKMVP_CONSUMPTION`, authorization_id `RSA-V67-RISKMVP-42AA362C`, commit_sha
  `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, run_id `SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833`
  (matches). 422 bytes, 0 CR.
- No close marker at start or end.

## Task 1

- After the commit, the sha256 of the HEAD blob (`git cat-file blob`, binary) was `4f51dab4...7d45477`. That equals both the
  working file and the checkpoint value. `git diff --quiet HEAD -- tests/` exited 0.
- Hazard-4 subset, one background process, with `-p tests.aa4_suite_netblock` (test_riskmvp_fetch.py is in it). Output went to
  C:/temp/v67-run/hazard4-pytest.txt and ends `208 passed in 45.29s` / `pytest_exit=0`. No outcome change.

## Task 2 (TDD)

RED, run after the test was written and while 74-OUTCOME.md did not exist (`test ! -e` printed `outcome_absent`). This is real
pytest output (`-q -rs`), excerpted:

```
E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\\temp\\standars\\hayes-verify\\.planning\\phases\\74-the-one-run-records-developer-run-consumption-and-outcome\\74-OUTCOME.md'
C:\Users\OMack\AppData\Local\Programs\Python\Python312\Lib\pathlib.py:1013: FileNotFoundError
3 failed in 0.43s
pytest_exit=1
```

All three tests failed on the missing outcome file. This is the plan's named RED, a FileNotFoundError and not an ImportError.

GREEN, after 74-OUTCOME.md was written: `3 passed in 0.31s`, `pytest_exit=0`. The store leg ran and did not skip.

Gates:
- ruff check and ruff format --check on the new file are clean, after one E501 reflow.
- Acceptance greps: the forbidden-token grep prints 0. `store.V67_CONSUMPTION_RECORD_NAME` appears 2 times. The `**Promoted:** no`,
  `**Consumption record sha256:**` and `**Exit code:**` lines appear once each.
- After staging, the line-length pin, both consumption sweeps and test_no_key_material_in_repository gave `11 passed in 33.14s`,
  `pytest_exit=0`.

## Task 3

- Token-prefix scan of both source logs: 0 and 0. Copies made with shutil.copyfile, and `cmp` exited 0 for both.
  - fetch.log: `e35b97b6...b3a3d54a`, 929 bytes, 9 CR.
  - run.log: `2e38f628...4cf86d86`, 489 bytes, 1 CR.
  - The committed blobs hash to the same values.
- REQUIREMENTS.md byte comparison against `git show HEAD:` (and HEAD~1 after the commit): 152/152 lines, 4 changed (96, 105, 143,
  145), CR 0/0, `| Complete |` 15 -> 17.
- Closing verification: `no_marker_exit=0`; test_v67_outcome_record.py `3 passed in 0.30s`; `frozen_exit=0`.
- Fetch history in the phase record:
  - Attempts 1-4 ended exit 3: FETCH_TOKEN_ABSENT, FETCH_TOKEN_REFUSED, FETCH_TOKEN_REFUSED, FETCH_WORKFLOW_BLOB_COUNT.
  - Phase 74.1 (closed `5912d360be`, verified `e5434b1f02`) was the fix between attempts 4 and 5.
  - Attempt 5 ended exit 0 with digest `aca80fe1...3e5d`.
- The phase record cites both bindings. BINDING-2 holds the values in force.

## Sweeps and counts

- D74-06 sweep before every commit (Tasks 1-3 and this SUMMARY). test_no_key_material_in_repository passed. The staged
  `git grep --cached -c -E '^'` listed every staged path. The staged `git grep --cached -nE 'gh[posu]_|github[_]pat[_]'` printed
  `sweep_exit=1`. `git diff --cached --name-only` listed exactly the intended paths.
- Porcelain count: B3 = 267 at start. It was 266 (B3 - 1) after each of f71011899d, 9adc0dde86 and 4510453823.

## Executor limits observed

- Interpreter: `./.venv/Scripts/python.exe` only.
- No git clean/reset/stash/checkout --/restore/push/merge.
- The consumption record was never opened for writing.
- Neither hayes_verify.riskmvp_fetch nor run_service_entry was started. The test imports both modules and calls only their
  read-only refusal checks.
- No .ps1 wrapper or prepared line was run, and no environment variable was read.
- STATE.md, ROADMAP.md, .gitignore and existing tests were not edited, and no gsd-sdk tracking helper was used.
- Lint covered only tests/test_v67_outcome_record.py.
- pytest ran one process at a time, after a 0 process count each time. Output went to files ending `pytest_exit=$?`. No
  `--basetemp`, and pytest output was never piped to tail.
- Helper scripts are in the scratchpad: t1_check.py, store_check.py, copy_logs.py, tick_reqs.py.

## Deviations from Plan

1. **[Rule 3 - lint] E501 in the new test.** One assert line was 101 characters. It was reflowed to ruff-format's own output,
   inside the new file only.
2. **[Process note] Test written while the hazard-4 subset ran.** tests/test_v67_outcome_record.py was written while that
   background subset was still running. Its rglob-based sweeps may or may not have seen the file. The Task 2 gate-4 run after
   staging covered the file with both consumption sweeps and the line-length pin, and passed.
3. **[Instructed substitution] Binding citation.** Where the plan names 74-CHECKPOINT-BINDING.md for the commands as run and the
   Bound HEAD, the values in force come from 74-CHECKPOINT-BINDING-2.md. The phase record cites both.

No hazard-4 failure. No D74-04 finding. No auth gate.

## Known Stubs

None.

## Self-Check: PASSED

- All seven key files exist in HEAD.
- Commits f71011899d, 9adc0dde86 and 4510453823 exist on planning/aa4-d8-milestone.
- `.planning/v6.7-MILESTONE-AUDIT.md` and `.planning/milestones/v6.7-MILESTONE-AUDIT.md` do not exist.
