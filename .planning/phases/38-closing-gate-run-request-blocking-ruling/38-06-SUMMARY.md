---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 06
subsystem: gate
tags: [GATE-02, checkpoint-skeleton, quote-table]
requires: [38-05]
provides:
  - 38-CHECKPOINT-RUN-REQUEST-GATE.md (unruled skeleton, written by code)
  - render_checkpoint_skeleton, record_problems, write_skeleton, HEADER_STATEMENTS in tests/demo3_run_request_gate.py
  - tests/demo3_run_request_packet.py (QUOTES, SECTION_QUOTES, AUDIT_ID_MAP, slice_quote, quote_block, quote_problems)
key-files:
  created:
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md
    - tests/demo3_run_request_packet.py
    - tests/test_demo3_run_request_packet.py
  modified:
    - tests/demo3_run_request_gate.py
    - tests/test_demo3_run_request_gate.py
    - tests/suite_shards.json
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
metrics:
  tasks: 2
---

# Phase 38 Plan 06: Skeleton checkpoint record and quote table Summary

The GATE-02 checkpoint record exists as the code-built skeleton: eleven items, every field NOT YET
ASKED / NOT YET RULED, state NOT_PERFORMED, a header carrying the seventeen pinned statements. Thirteen
quotes are sliced by code from five committed Phase 37 records between unique heading markers. No
ruling is authored, inferred or recorded; none exists.

## Commits

- 1900894a98 feat(38-06): skeleton record, record checks, 9 tests (Task 1)
- 4996160eac docs(38-06): task 1 ledger
- 1ce74fdcf8 feat(38-06): quote table, 5 tests, shard-2 entry (Task 2)
- 29d6206e3e docs(38-06): task 2 ledger

## Skeleton record

sha256 `108b06ee0ba55eeb6e45ae74fe9d6344edb33fcd7e19e016dfca994e2e14d5c0` (equal at writing and after
all later commits). Header names the request record
`docs/demo3/RUN_AUTHORIZATION_REQUEST.json` sha256
`7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0`, the draft amendment
`docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md` sha256
`031b91d33b1613bafb1bd09434951b62064c6611453c643f60111dd0ff3630ae`, and the packet path (no packet
digest). The header sha256 values are read at render time, so a later change to either file makes
`record_problems` of the committed record report a header difference until the record is rewritten by
the orchestrator; that is as the plan specifies.

## Quote digests (lines, sha256 of the UTF-8 slice)

| Quote id | Lines | sha256 |
|----------|-------|--------|
| CR37-W2 | 26 | 8c8d6673d28567dd9cd894d2dca3b3fba1d1e61d14dda721e0c01c7674459066 |
| CR37-W3 | 28 | 989153b4c5a20f6018885f024e57dacda4be63d11d39bf107ee3d306cf77251b |
| CR37-W7 | 26 | 590dbf76f724b94411a5d68ce77c9e38a6724a21bb69a7a2ea0ece7b1d2cac31 |
| KNOWN-ITEMS | 12 | 05f4b920842c27554ce3bee52c82d35f07f7ef8d06bb736aee85f84b79bf0469 |
| CR37G-W1 | 45 | 7911715d14045b0fc7ebf4986273102ca6dd18ebaf8033a7048ed39103cb6a3f |
| CR37G-I3 | 19 | af6cfe1e3f94fe414e2f38ab485de675468df504dc3bff5027ac6277274b8fd4 |
| G5-CARRIED | 11 | 2a043609c14f0d4b0fa0937eaa04c36f15a51bc517d48a46dcb0f983c40467b6 |
| E4 | 18 | 32194322fffccbcd501991ced4e280bde28261e00f302231fa51aa809643101b |
| ORCHESTRATOR-DECISIONS | 11 | 88ab6f3f179d17de3ebcee1a3d9b58dac7cee26f560eda93f92a8eca1681ebb2 |
| SUITE-RESULTS | 16 | 3f6c5e068c362f8910f330c5ae7eb605b2c672b6927dc828fd888640b692af5c |
| KNOWN-FAILURES | 22 | efcf2f6353c69f68d9d9873af6725baf8520a91ac4ace1d0ed9a5f7f137bd53d |
| REPAIR-NOTE | 16 | 40c97ac95945aafe948dfac99748964c91444d382c126f56179e9fd111a43a55 |
| RESHARD-NOTE | 11 | d5b50131ea00c3452d33cff165a8ef349f79727058c67f41acf91164e76db99a |

Every start and end marker occurs exactly once at a line start in its source. `37-10-SUMMARY.md` (the
`G5-CARRIED` source, in the plan's table) is a committed Phase 37 file and was read as text only.

## Observed acceptance output

- Task 1 verify: `(True, 'NOT_PERFORMED', [], True, True, 0, 17)`.
- Eleven lines `**Question as asked:** NOT YET ASKED`: `11`.
- Gate test file `-rA`: `29 passed in 1.93s` (20 from 38-05, 7 planned, 2 load-bearing); every
  behavior-block node on a PASSED line.
- Packet test file `-rA`: `5 passed in 0.41s` (4 planned, 1 load-bearing).
- Acceptance command for Task 2: `13 10 [] 1`.
- Background run (gate, packet, shard partition, consumption record, line-length regression,
  criteria gate): `94 passed in 142.25s (0:02:22)`, 0 failed, 0 errors.
- `git diff --quiet 293c49892d HEAD -- .planning/phases/37-fixture-end-to-end-package src docs
  CLAUDE.md` and the Phase 27, 34, 36 checkpoint directories: EXIT=0.
- Baselines after every commit: porcelain 267; `git diff --quiet -- pyproject.toml src schemas
  contracts .gitignore` EXIT=0; conftest/`tests/__init__.py` count 0. Ledger commits show 0 removed
  lines (14 added, 29 added).
- ruff on all four Python files: `All checks passed!`; `_reach_offenders`: `{}` for each; no line over
  100 columns. Header text: `AGENT_CONCLUSION_PATTERN` and `PREFERENCE_RE` find nothing.
- Final porcelain count: 268 with this SUMMARY uncommitted (N0 267 + 1).

## Deviations from Plan

1. **On-disk disarm denied; in-memory substitution (dispatch rule 3).** The first Task 1 on-disk
   disarm (`write_skeleton` refusal replaced by `False and (...)`), after backup (sha256
   `cf4e865e77a17f9fb17c67fe44b3b3f6bafb74da04d01a3056f9aef46339b82e`), was denied verbatim:
   `Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Security
   Test Removal].` Not applied, not retried. Task 1 disarms (1) and (2) and the Task 2 disarm were
   replaced by three in-memory tests: `test_the_ruling_overwrite_refusal_is_load_bearing` (blinds
   helper `checkpoint_state`), `test_the_performed_state_reading_is_load_bearing` (blinds helper
   `_item_bodies`), `test_the_exactly_once_requirement_is_load_bearing` (blinds helper `_matching`).
   Floors raised: gate file 24, packet file 5. Details in `38-RED-OBSERVATIONS.md`.
2. **Counts.** Gate file reads `29 passed` rather than `22` (20 after 38-05, not 15; plus 9 here).
3. **Shared skeleton helper.** The 38-05 local `_skeleton()` helper in the gate test file now returns
   `g.render_checkpoint_skeleton()`, as the plan directs; the nine grammar tests kept their names and
   assertions and all pass unchanged.
4. **`asked_item_problems` on a question-only form.** A form with only the question line filled is
   reported (its options line still reads NOT YET ASKED and so mismatches OFFERED_OPTIONS), as is a
   form with the ruling body removed; a form with question and options both filled and the sentinel
   still present is not reported (the grammar allows asked-but-unruled). The test asserts the first
   two.
5. **Strict import mode.** The gate module's strict closure reports `subprocess` in both
   `demo1a_git_reader.py` and `demo0_git_reader.py` (the latter reached through the former); the test
   accepts those two file names and `PROCESS_HEADS` members only.
6. **`record_problems` on a partly asked, unruled item** reports a block difference (as the plan's
   "not ruled and differs from the skeleton block" fixes it); the orchestrator writes question and
   ruling together, so a legitimate record never holds that state.
7. `REPO_ROOT` is re-exported as a constant in the packet module (to use the `g` import).

## Threat Flags

None. No network-capable import (both modules pass `import_problems`), no endpoint, no network
contact; the only file written outside tests and the ledger is the skeleton record. T-38-65 (accept):
quotes are inert text slices.

## Known Stubs

None. The skeleton's NOT YET ASKED / NOT YET RULED fields are the intended unperformed state.

## Self-Check: PASSED

Files present: skeleton record, `tests/demo3_run_request_packet.py`,
`tests/test_demo3_run_request_packet.py`. Commits 1900894a98, 4996160eac, 1ce74fdcf8, 29d6206e3e
present in `git log`. No test process left running.
