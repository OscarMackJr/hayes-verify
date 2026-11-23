---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 04
subsystem: run-service binding
tags: [WBIND-01, WREC-01, WREG-01, D62-03, D63-01, R63-01, R63-02, R63-03, R63-04]
requires: [63-03]
provides:
  - the run service bound to the EMS 2.0.3 applicability triple (installed records f1570977, 15340 B)
  - APPLICABILITY_EMS_COMMIT / APPLICABILITY_AUTHORITY_PATH / APPLICABILITY_AUTHORITY_BLOB in run_service_request.py
  - docs/ems_v2/ems_v2_run_records_v1_negative_control.json (the real v1 bytes, R63-01)
  - 63-PACKET-RESULT.md (R63-04 before / uncommitted-after / committed-after)
affects: [63-05, 63-06, Phase 64 per-file checkpoint]
key-files:
  created:
    - docs/ems_v2/ems_v2_run_records_v1_negative_control.json
    - .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-PACKET-RESULT.md
  modified:
    - docs/run_service/PINNED_APPLICABILITY_RECORDS.json
    - src/hayes_verify/run_service_request.py
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_applicability_pin.py
    - tests/test_run_service_entry_sources.py
    - tests/test_run_service_command.py
decisions:
  - "Agent pick (D63-01, pre-registered): constant names APPLICABILITY_EMS_COMMIT, APPLICABILITY_AUTHORITY_PATH, APPLICABILITY_AUTHORITY_BLOB"
  - "Relayed developer ruling P1 (63-PACKET-RULINGS.md § P1, 31ca27df43): the render node is carried red to Phase 64"
  - "Relayed developer ruling on s36 (86f35301dd): orchestrator fix commit to 63-DISPATCH-CHECK.py.txt"
metrics:
  completed: 2026-11-23
  tasks: 3
---

# Phase 63 Plan 04: the atomic binding switch -- summary

The run service now binds applicability to the EMS 2.0.3 triple. One commit (C63-4) installs the Phase 62 staged
records byte for byte, and it also contains:

- the new sha pin `f1570977`;
- three 2.0.3 constants in the request module, with both citation sites in the entry switched to them;
- a copy of the real v1 bytes as a negative-control fixture;
- the 4 B-node rewrites;
- the one R63-03 helper line.

The 98 carried nodes are left red, as ruled. The closing packets were measured before and after the swap. Two packet
nodes are red after C63-4: the known node and P1, both ruled carried.

Dispatch: this plan runs under `.planning/v6.5-DISPATCH-RULE.md`. The dispatch check of record is
`63-DISPATCH-CHECK.py.txt` (CHECK63). The executor touched only the plan's permitted paths.

## Commits

| Commit | Hash | Paths |
|--------|------|-------|
| C63-4 | `9478bbf5ce72a866d1b93a78a540279bc1add1d3` (parent PLAN_BASE `2e5cf78608507f423381909ade1df921ed2056de`) | the seven permitted paths (1 A, 6 M) |
| (orchestrator) P1 ruling | `31ca27df435f7a71fbbd8f681ae476ee789f143f` | `63-PACKET-RULINGS.md` alone |
| C63-4R | `7c7deb94bddfbc96bb382db37a66b08a03cb58e8` | `63-PACKET-RESULT.md` alone |
| (orchestrator) s36 fix | `86f35301dd7c4b1254c0cc02e5bacbffff1cb2b4` | `63-DISPATCH-CHECK.py.txt` alone |
| SUMMARY | this commit | `63-04-SUMMARY.md` alone |

Byte identities at C63-4 match the pre-registered figures:

- installed records blob `5f83df1abb7a430098108e9fb3569437914056ab`;
- v1 fixture blob `e9f8a3946d025be09638d93138302f548455ebf8`;
- `tests/test_run_service_command.py` blob `38ba855c90c684f054059fa3e1c86de64d857602`;
- numstat: command `1 1`, request `5 0`.

The entry file cites each `request_contract.APPLICABILITY_*` constant exactly twice. It contains no
`CONFIRMED_*`, no `request_contract.AUTHORITY_PATH` and no `ems_authority_pin`. Its import lines and the request
module's are unchanged from PLAN_BASE. Neither edited test names `ems_v2_decision_reader`. The following are all
diff-quiet against BASE:

- `run_service_chain.py`;
- `schemas/`;
- both goldens;
- `tests/test_run_service_entry.py`;
- the profile;
- `.planning/phases/55-*`;
- the crash-matrix and entry-gates files.

## Measurements

- **pbefore** (PLAN_BASE, real tree): `74 passed in 303.57s`, exit 0. All 50 nodes of `test_v6_closing_packet.py`
  and all 24 of `test_v62_closing_packet.py` passed.
- **seam** (uncommitted swap): `14 failed, 182 passed in 37.09s`.
  - The red set is exactly the 14 carried nodes in these files: command 3, entry 7, entry_sources 4.
  - The four H nodes passed. So did the five pin-file nodes (including the new
    `test_the_installed_records_equal_the_staged_records_byte_for_byte`) and the B node
    `test_the_applicability_check_agrees_with_the_launcher_original`.
  - `tests/test_run_service_pins.py` and both closure nodes passed.
- **sweeps**: `10 passed`, exit 0. This covers the consumption-record sweep, the credential sweep and the
  line-length regression.
- **pafter** (uncommitted swap): `74 passed in 302.15s`, exit 0. The known node still passed here.
- **judge `--stage pre`**: the carried list has 98 lines, sha `69647bf1...`, 14 of them in scope. It ended
  `JUDGE_OK pre`.
- **pcommit** (at C63-4): `2 failed, 72 passed in 276.93s`. The two red nodes are the known node and P1 (below).
- **judge `--stage post`** (extended, see the deviations):
  ```
  PACKET_RULED_CARRIED P1 tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs FAILED
  PACKET_KNOWN FAILED (before PASSED)
  PACKET pcommit: nodes 74 red 2; pbefore nodes 74 red 0
  JUDGE_OK post
  ```
- **CHECK63** at HEAD after the s36 fix (re-run by the executor): `--end HEAD` printed `PLANS 14` / `PROBLEMS 0`.
  `--self-test` printed `SELF-TEST 93/93`, `COVERAGE OK sub-rules=73 mutated=72 unreachable=1`, `control-A OK`,
  `control-B OK`, `census-control OK` and `control-R63 OK`.
- **RED proof** (in memory, `pytest.MonkeyPatch.context()`): each of the four rewritten or new pin tests went
  GREEN, then RED when mutated, then GREEN when restored. `entry._pinned_records_bound` returns False on the v1
  bytes.

## STOPs and the relayed rulings

1. **STOP after C63-4: P1.**
   - The judge `--stage post` printed
     `STOP_R63_04_FURTHER_PACKET_RED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`.
   - Cause: the closed packet `55-REVIEW-PACKET.md` pins `run_service_entry.py@25030a9006`. A render from HEAD now
     gives `@970ce0fdc8` (byte 2006). This is the same cause as the known node.
   - The executor committed nothing further and returned.
   - Ruling, as relayed by the orchestrator: through its own AskUserQuestion, the developer selected
     "Carry red to Ph 64 (Recommended)". The orchestrator recorded it verbatim and committed it alone in
     `63-PACKET-RULINGS.md` § P1 at `31ca27df43`.
   - The executor read that record from git before acting on it. The node is carried red to Phase 64 by name, and
     the closed packet is not edited.
2. **STOP after C63-4R: s36.**
   - CHECK63 `--self-test` printed `SELF-TEST 92/93`:
     `s36 FAIL armed sids ['D3.min', 'D9.listed' x7], expected ['D3.min']`.
   - Cause: s36 (`cut_plans_and_census`) keeps only the first four plans, but the history facts still held C63-4's
     seven paths, and only the cut plan 63-04 lists them.
   - Measured: 93/93 at PLAN_BASE; 92/93 at C63-4 and at `31ca27df43`. `--end` printed `PROBLEMS 0` at all three.
   - Ruling, as relayed by the orchestrator: through its own AskUserQuestion, the developer selected
     "Orchestrator fix commit (Recommended)". The orchestrator applied the fix (`t["whole"] = []` inside
     `cut_plans_and_census`, with a comment naming the ruling) and committed it alone at `86f35301dd`.
   - This ruling's text is recorded in that commit's message and in the code comment. It has no section in
     `63-PACKET-RULINGS.md`.
   - The executor confirmed 93/93 and `PROBLEMS 0` at HEAD.

## Deviations from Plan

1. **Docstrings in `run_service_entry.py`.**
   - The module docstring line from the plan's wording would have exceeded 100 characters. It is wrapped as
     "...bound to the 2.0.3 applicability triple" / "(D63-01, exit 34);". The `D43-04` cite on that line became
     `D63-01`.
   - Following the plan's exact docstring list, two phrases were left unchanged, and they now read loosely: module
     docstring line 26 ("the request's EMS triple ... (D43-04)") and the first line of `_applicability_bound`'s
     docstring ("the request's EMS triple"). They are not code, but they are inaccurate after D63-01.
2. **The judge `--stage post` was extended** after the P1 ruling, on the orchestrator's instruction.
   - A red packet node passes only if it is the known R63-04 node, or it has a `## P<n> -- <node>` section in
     `63-PACKET-RULINGS.md` at git HEAD (read as bytes) whose selected option is exactly
     "Carry red to Ph 64 (Recommended)".
   - Control (`63-04-judge-control.py`, in memory): the real record passes. Changing the selected option to
     "Record a supersession" STOPs, and so does renaming the P1 heading.
   - pcommit was not re-run.
3. **Task 3 verify one-liner mismatches.**
   - (a) The verdict line. The plan admits only two verdict lines, and both say "no other packet node changed"
     with one known node, which is now false. `63-PACKET-RESULT.md` therefore carries the accurate line:
     `R63-04: the one known node is red after the edit; one further node, P1, is red and ruled carried red to Phase 64 (63-PACKET-RULINGS.md § P1, 31ca27df43); no other packet node changed.`
     The plan's verdict grep does not match this line.
   - (b) The one-liner expects C63-4R's parent to be C63-4. Its parent is the orchestrator's ruling commit
     `31ca27df43`, whose parent is C63-4.
   - (c) The expected `SELF-TEST 93/93` held only after the orchestrator's s36 fix `86f35301dd`.
   - The other legs were checked individually and hold: C63-4 is in HEAD's history with parent PLAN_BASE; the
     judge passed; the packet and lists are diff-quiet against BASE; CHECK63 passes; the snapshots are equal.

## Known Stubs

None.

## Self-Check: PASSED

All commits above exist in `git rev-list HEAD`. The installed records, the fixture, both src files, the three tests
and `63-PACKET-RESULT.md` are present at HEAD. Full porcelain, porcelain count (268) and diff sha256 (`d84eeab9...`)
were measured equal to the before-snapshots after C63-4R and again after the SUMMARY commit.
