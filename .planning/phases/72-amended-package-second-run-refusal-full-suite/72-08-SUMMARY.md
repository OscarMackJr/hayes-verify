---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 08
subsystem: docs (v6.7 run package) and its package test
tags: [RPKG-01, D72-03, D72-05, D72-06, D72-07, R72-03, R72-E1]
requires: [72-07]
provides:
  - "docs/v67_run_package/RUN_REQUEST_DRAFT.json and RUN_AUTHORIZATION_DRAFT.json under RSA-V67-RISKMVP-42AA362C"
  - "request_proof_problems(request, profile_blob) and consumption_statement_problems(name, text) in tests/test_v67_run_package.py"
affects: [docs/v67_run_package, tests/test_v67_run_package.py]
tech-stack:
  added: []
  patterns: ["record path read from run_service_store.V67_CONSUMPTION_RECORD_NAME, never folded from literals (v6.7 sweep rule (a))"]
key-files:
  created:
    - docs/v67_run_package/RUN_REQUEST_DRAFT.json
    - docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json
  modified:
    - docs/v67_run_package/RUN_PACKAGE.md
    - docs/v67_run_package/WALKTHROUGH.md
    - docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md
    - tests/test_v67_run_package.py
decisions:
  - "D72-05, D72-06, D72-07 applied as selected; R72-03 and R72-E1 wording carried into the package"
metrics:
  completed: 2026-12-05
  tasks: 3
  files: 6
---

# Phase 72 Plan 08: v6.7 amended run package (RPKG-01) Summary

The v6.7 package now holds both drafts under the new id `RSA-V67-RISKMVP-42AA362C`. Each is the v6.6
draft's bytes with only the id replaced, and every copied value is proven against HEAD by a named
test. RUN_PACKAGE.md, WALKTHROUGH.md and the amendment draft describe the consumption record and its
refusals. No owner approval, window value or instant is written, and the amendment draft contains no
`RSA-`.

## Commits

| Id | Hash | Name-status (audited) |
|----|------|-----------------------|
| C72-DRAFTS | 3536c06cbf | `A docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json`, `A docs/v67_run_package/RUN_REQUEST_DRAFT.json`, `M tests/test_v67_run_package.py` |
| C72-DOCS | 86ee7ba0e5 | `M docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md`, `M docs/v67_run_package/RUN_PACKAGE.md`, `M docs/v67_run_package/WALKTHROUGH.md`, `M tests/test_v67_run_package.py` |

PLAN_BASE 9286fe6f747de9a7489307bc95d14edd94f685f3. The plan's sha256 0212fbe7...79a6 was verified
before the start and again before this SUMMARY. PLANS_COMMIT f94274a105.

## Pre-registered facts (Step 0, `SCRATCH/72-08-start.txt`)

All facts matched at HEAD, so there was no STOP:
- The profile blob `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` is 8107 B, and its sha256
  measured fresh is `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`. This equals
  the v66 `profile_digest` and `APPROVED_PROFILE_DIGEST`.
- The commit, the 21 control ids, the EMS pin and the target all match.
- `check_request` and `check_profile_and_control_set` both return None.
- The authorization schema requires both window names.
- `hayes_verify` was imported from this repository's `src`.

## RED lines

- Task 1 RED (`72-08-red1.txt`): `3 failed, 33 passed`. Each of the three failures was
  `AssertionError: RUN_*_DRAFT.json is missing`, because the absent-file helper returns None.
- Task 1 load-bearing (`72-08-t1.txt`): `RED request_proof_digest AssertionError`,
  `RED request_proof_control_ids AssertionError`, `RED request_proof_ems_commit AssertionError`.
  The grep count is 3.
- Task 2 RED (`72-08-red2.txt`): `2 failed, 36 passed`. Both failures were
  `AssertionError: assert ['RUN_PACKAGE...nt 4 missing'] == []`.
- Task 2 load-bearing (`72-08-t2.txt`): `RED consumption_statements AssertionError`. The grep count is 1.
  Every statement is also removed one at a time, and each removal gives exactly one problem naming
  its index.

No RED came from ImportError, NameError or AttributeError.

## Verify runs (summary lines verbatim)

| File | Scope | Summary line |
|------|-------|--------------|
| `72-08-t1.txt` | test_v67_run_package.py `-s` | `36 passed in 3.20s` |
| `72-08-ll1.txt` | line-length test (Task 1) | `8 passed in 2.99s` |
| `72-08-t2.txt` | test_v67_run_package.py `-s` | `38 passed in 3.45s` |
| `72-08-sweeps.txt` | v67 and demo1b real-record sweeps | `2 passed in 30.93s` |
| `72-08-ll2.txt` | line-length test (Task 2) | `8 passed in 2.82s` |
| `72-08-v1.txt` | v67 package, v66 package, v67 consumption record, riskmvp fetch | `121 passed in 16.45s` |
| `72-08-v2.txt` | v6 and v62 closing packets, credential sweep, line-length | `1 failed, 110 passed in 365.20s (0:06:05)` |

- Run 2 has one FAILED line:
  `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`.
  This is the R71-E1 expected red, and nothing else failed.
- SC1: each of the three named tests matches `^def <name>\(` exactly once. The SC1 FAILED grep over
  `72-08-v1.txt` prints `0`.
- `git diff --quiet 5fe88b5384 HEAD -- CLAUDE.md` gives `claude_md_phase_exit=0`.
- Dispatch check: `PLANS 25` / `PROBLEMS 0`. The self-test gives `COVERAGE OK` / `SELF-TEST 70/70`.
- Porcelain is 266 (= PORC0) before this SUMMARY.
- Collect count for tests/test_v67_run_package.py: 33 before and 38 after. The five new tests are
  three in C72-DRAFTS and two in C72-DOCS. The shard-6 count in `tests/suite_shards.json` is now
  stale by +5; plan 72-09 (RREG-01) re-records it.
- Acceptance greps:
  - `window_(start|end)_utc|RSA-V66` prints 0 in both drafts, and `RSA-V67-RISKMVP-42AA362C`
    prints 1 in each.
  - `RSA-` prints 0 in the amendment draft.
  - `in Phase 72` prints 0 in all three documents.

Plan-named outcome changes: none. No existing node changed outcome, and the R71-E1 node is red as
before.

## Agent picks

- File names follow v6.6 -- agent pick (not a ruling).
- The expiry clause reads "expires at the close of milestone v6.7, used or not" -- agent pick (not a ruling).
- The stale "added in Phase 72" and "set in Phase 72" sentences are rewritten in present tense --
  agent pick (not a ruling).
- The test reads the record name from `run_service_store.V67_CONSUMPTION_RECORD_NAME` and never
  folds the literal -- agent pick (not a ruling).
- `derived_schema` and `authorization_problems` are imported from `test_v66_run_package` -- agent
  pick (not a ruling).
- Additional, within plan scope:
  - The step 4 sentence "The instruction is to run the fetch once (start ruling Q1); a repeat is
    allowed only until the run starts." makes the walkthrough say what D72-03 requires. It is pinned
    as `FETCH_ONCE_STATEMENT` -- agent pick (not a ruling).
  - The refusal codes in the statements are read from the `entry` and `fetch` constants, and the
    fetch exit code from `fetch.EXIT_REFUSED` -- agent pick (not a ruling).
  - The final walkthrough step is numbered 10, "Commit the consumption record" -- agent pick (not a
    ruling).

## Deviations from Plan

- The Task 3 command `git diff --quiet PLAN_BASE -- CLAUDE.md .gitignore pyproject.toml
  docs/v66_run_package tests/test_v66_run_package.py schemas scripts` exits 1 in the working tree.
  The cause is three pre-existing Wave 2D working-tree modifications under `scripts/`, which were
  in the porcelain before dispatch and were not touched by this plan:
  - `Build-Wave2DPriority2RemainingBacklog.ps1`
  - `Protect-HayesVerifyDefaultBranch.ps1`
  - `build_priority2_remaining_backlog.py`

  The same diff without `scripts` exits 0. `git diff --quiet 9286fe6f74 HEAD -- <all eight paths>`
  exits 0, and no commit since PLAN_BASE touches `scripts/`. This is not a frozen-file change, so it
  is not a STOP. It is disclosed here for the orchestrator to adjudicate.
- One line rewrapped in the amendment draft's § Bounds carries the existing `§` character, so it is
  not new non-ASCII text. Every added sentence is plain ASCII.
- `ruff format --check` reports pre-existing formatting differences in older parts of the test file.
  They were not reformatted (no repo-wide or format fixes; ruff check is clean).

## Threat surface

There is nothing new beyond the plan's threat model. T-72-06, T-72-07 and T-72-49 are enforced by
the named tests, which exist and pass. T-72-03 is covered by the v67 sweep passing over the new code.
T-72-50 is covered by the diffs above.

## Self-Check: PASSED

- The two drafts exist, and the test functions named in must_haves exist.
- Commits 3536c06cbf and 86ee7ba0e5 are in `git log`.
