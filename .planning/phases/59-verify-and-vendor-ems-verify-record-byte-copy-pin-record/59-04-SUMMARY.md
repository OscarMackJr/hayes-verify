---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 04
subsystem: records
tags: [vendored-authority, pin-record, developer-checkpoints, EPIN-01, R59-02]
provides: ["docs/ems_v2/ems_v2_applicability_authority_2_0_3.json (byte-copy of EMS registry/archive_assessment_applicability_authority_v2.json at 1544dc19), its .git-blob sidecar, docs/ems_v2/EMS_2_0_3_PIN_RECORD.md, 59-EPIN01-COPY-RECORD.md, 59-COPY-PRECHECK.py.txt"]
affects: [59-05, 59-06, 61]
key-files: {created: [59-COPY-PRECHECK.py.txt, 59-EPIN01-COPY-RECORD.md, 59-04-SUMMARY.md, docs/ems_v2/ems_v2_applicability_authority_2_0_3.json, docs/ems_v2/ems_v2_applicability_authority_2_0_3.json.git-blob, docs/ems_v2/EMS_2_0_3_PIN_RECORD.md], modified: []}
key-decisions: ["the developer named the authority file in two verbatim answers (59-EPIN01-COPY-RECORD.md § Developer naming)"]
requirements-completed: []
duration: 45min
completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; three developer checkpoints; no executor dispatched)

# Phase 59 Plan 04: the 2.0.3 byte-copy and pin record Summary

**The developer performed all three checkpoints with `!`:
- 1b, the shell probe;
- 2, fetch, `cat-file -t` and `ls-tree`;
- 3, the `cmd //c` copy.

The orchestrator then checked the copy on the Hayes side:
- `git hash-object` = the Python git blob sha1 = the ls-tree blob `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`;
- the in-memory precheck printed `PROBLEMS 0`.

The copy, sidecar, pin record and copy record were committed together as EV59-C. The pin record declares
`1544dc19ba235d732c832d1651895550ed5a265d` the current Hayes applicability pin, and the v1 chain stays at `62a8955`.**
EPIN-01's test half is plan 59-05, so `requirements-completed` is empty.

## Figures

- **PLAN_BASE:** `5a66bc17f2fab96ae0cd4ead48a92597cc80cf35`.
- **Verify-first gate:** `tests/test_ems_v2_verify_record.py` at PLAN_BASE, `PYTEST_EXIT=0`, `12 passed in 0.32s`.
- **EV59-P (the precheck, alone):** `20e11a99df` (`git log -1 -- 59-COPY-PRECHECK.py.txt`). `SELF-TEST 9/9`; the script
  scans itself clean (`PROBLEMS 0`).
- **Checkpoint 1b:**
  - `cp1-probe.txt` is 126 bytes and holds the cmd banner, not `CMD-RAN`.
  - Derived `copy_form: cmd //c`: the developer's `!` runs Git Bash, which rewrites `/c`, as the research measured.
- **Checkpoint 2:**
  - Derived `cattype: commit`, `fetch_error: no`.
  - `candidates: 4`, all under `registry/`:
    - `archive_assessment_applicability_authority.json` (`26197f68...`)
    - `..._v2.json` (`e8637ed0...`)
    - `..._v2_publication_record.json` (`f9324a2f...`)
    - `..._v2_signoff.json` (`27c7a139...`)
- **Developer naming:** the developer named the authority file in two verbatim answers (see Deviations 1-2).
  - EMSPATH: `registry/archive_assessment_applicability_authority_v2.json`.
  - BLOB: `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`.
- **Checkpoint 3:** `cp2-copy.txt` is 0 bytes (cmd printed nothing). The copy is 112,371 bytes.
- **Precheck on the copy (`--copy ... --blob e8637ed0...`), verbatim:**

  ```
  PROBLEMS 0
  ```
- **Record scans before commit:** `--scan-only` on `59-EPIN01-COPY-RECORD.md` printed `PROBLEMS 0`, and on
  `EMS_2_0_3_PIN_RECORD.md` printed `PROBLEMS 0`.
- **EV59-C:** `544f0117793e12b113454f1cd929e1c619be5766`. It adds exactly four files: the copy, the sidecar, the pin
  record and the copy record.
  - EV59-R `42d8dc050d` and EV59-T `b550b89523` are strict ancestors.
- **`59-DISPATCH-CHECK.py.txt --end EV59-C`** (D8 now applies), verbatim:

  ```
  PLANS 6
  PROBLEMS 0
  ```
- **Task 4 verify:** `TASK4_OK`.
  - The only MDRT line since `2237ab9d23` is `M tests/suite_shards.json`.
  - The checkpoint and plan-level snapshots are equal. The porcelain count is 268.

## Deviations

1. **Four options, not five.** Task 2's naming question needed five options: four paths plus `None of these -- stop`.
   The question tool allows four, so `None of these -- stop` was offered through the tool's free-text "Other" answer.
   The question text said so. This is recorded in `59-04-naming.txt` and reproduced in the copy record.
2. **A second naming question.** The developer first named `registry/archive_assessment_applicability_authority.json`.
   Its blob `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b` equals `BOUND_AUTHORITY_BLOB`
   (`src/hayes_verify/fixture_package_launcher.py:45`) and `CONFIRMED_AUTHORITY_BLOB`
   (`src/hayes_verify/run_service_request.py:94`); grep measured this before the question was asked. That file is the
   v1 authority, unchanged at 1544dc19. The orchestrator did not pick a file. It put the conflict with E4 ("Hayes must
   read the published v2 shape") to the developer as a second question, and the developer selected
   "authority_v2.json instead". Both questions, all options and both selections are verbatim in the copy record.
3. **Run-path wording.** `59-04-run-path.txt` first held free-text notes after each `!`. Task 4's verify requires
   exactly `T<n> run_path: !`, so the file was rewritten to those three lines before the Task 4 snapshot. The notes
   moved to the copy record's Disclosures:
   - the harness showed each `!` input as a Bash command;
   - T2 sent commands 2 and 3 in one input;
   - a first T3 attempt was cut off mid-path and wrote nothing (measured).
4. **Probe outcome.** The probe went the other way from the plan's "most likely PowerShell" note: `!` runs Git Bash,
   so the copy used `cmd //c`. The probe, not a guess, settled it, as planned.
