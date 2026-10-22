---
phase: 43-terminal-records-the-run-entry
plan: 10
subsystem: run-service-entry
tags: [gap-closure, CR43-05, R43-17, R43-19, D43-10, D43-17]
gap_closure: true
requires: [43-09]
provides:
  - "_pre_run_applicability_refusal: the applicability binding over the request's own in-memory manifest, called in run before store.submit_request, only for a request the pure contract accepts"
  - "exit_code_of maps a run-less SVC_APPLICABILITY_NOT_BOUND to 34"
  - "test_the_pre_run_applicability_check_is_load_bearing (a corrected retry seals; P7 reappears only while the check is disarmed in memory)"
affects: [src/hayes_verify/run_service_entry.py]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_command.py
    - tests/test_run_service_entry_sources.py
    - tests/test_run_service_replay.py
    - tests/suite_estimates.json
decisions:
  - "`import json` was NOT removed from tests/test_run_service_entry_sources.py (E10). The plan's premise, that the replaced lines held the file's only use of json, was true at bee5c8b098 and is false at HEAD: 43-08 (7472ad1fea) added two more json.loads uses (lines 142 and 215). Removing the import would raise NameError in two tests of that file. Flagged for the orchestrator below."
  - "The pre-run predicate result is compared `is True`, so a non-bool from a rebound predicate refuses (fails closed)."
metrics:
  duration: "13:37Z-16:37Z (Task 1-2 and gate (a): 13:37Z-13:58Z; gate (b) 13:58Z until reaped)"
  completed: 2026-10-22
  tasks: "2 of 3 complete; Task 3 gate (b) NOT established"
  files: 6
---

# Phase 43 Plan 10: unbound applicability refused before submission (R43-17, R43-19, CR43-05)

**Status: incomplete. Developer stop under rule 14 ("a run that is cut off").** Tasks 1 and 2 are
done and committed (commit A `819efe0d1e`). Task 3 gate (a) read exactly the expected
`518 passed`. Task 3 gate (b), the final DEMO-0 sweep, was killed by the Claude Code harness for
low system memory before it printed a summary line. It was not rerun. Gate (b) is therefore **not
established**, and the phase gate is not green.

`run` now calls `_pre_run_applicability_refusal` after the acceptance digest and before
`store.submit_request`. For a request the pure contract accepts, it builds the request's own
in-memory manifest (`chain.manifest_for`) and applies `_applicability_bound` to it by name. A refusal
returns `SVC_APPLICABILITY_NOT_BOUND` with `terminal_state` null and nothing written, and
`exit_code_of` maps it to 34. A corrected retry with the same authorization in the same store
then seals SEALED (terminal `f92ab076...`). With the pre-run copy disarmed in memory, the review's
P7 reappears: BLOCKED 30, then STORE_RECORD_EXISTS 33.

## Task 1: the recorded R43-19 ruling (verified, not asked)

The three checks, run before any edit, printed:

```
CHK1: 1        # git rev-list HEAD | grep -cx fca6528dac9060e459672015ceefbbdc00671362
CHK2: 1        # grep -c 'Selection (verbatim):\*\* "Pre-run copy, exit 34 (Recommended)"' 43-RULINGS-REVIEW.md
EXIT=0         # git diff --quiet -- .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md
```

R43-19, header "CR43-05 how", as recorded at `fca6528dac`:
- **Selection (verbatim):** "Pre-run copy, exit 34 (Recommended)"
- **Option description (verbatim):** all four points as proposed.

Nothing was asked, appended or edited in `43-RULINGS-REVIEW.md`.

## N0, commit, porcelain

- N0 (measured at start): `268`.
- Commit A: `819efe0d1e8b8ac7399c51c5c657370761db105a`, message
  `fix(43-10): refuse unbound applicability before submission so a refused input never occupies the run id (R43-17, R43-19 CR43-05)`.
- `git show --name-status --format= HEAD` after commit A:
  ```
  M	src/hayes_verify/run_service_entry.py
  M	tests/suite_estimates.json
  M	tests/test_run_service_command.py
  M	tests/test_run_service_entry.py
  M	tests/test_run_service_entry_sources.py
  M	tests/test_run_service_replay.py
  ```
- Porcelain after commit A: `268`. After gate (a): `268`. After gate (b) was reaped: `268`. (This
  SUMMARY, untracked and left for the orchestrator, makes it 269.)
- After commit A: `git diff --quiet HEAD~1 HEAD -- docs` gave `docs EXIT=0`;
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave `EXIT=0`; the
  conftest/`__init__` check printed `0`; the commit deleted no file.
- `grep -c "with .* as monkeypatch"` printed `0` for each of the four edited test files.
- `git log -1 --format=%H` at the end: `819efe0d1e8b8ac7399c51c5c657370761db105a` (commit A).

## Runs (summary lines verbatim; all files under `$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-10\`)

| File | What | Summary line |
|------|------|--------------|
| `43-10-lint-before.txt` | `tests/test_lint_line_length_regression.py` before the edits | `8 passed in 3.47s` |
| `43-10-red.txt` | RED: the new test alone, before the src edit | `1 failed in 0.74s` |
| `43-10-green.txt` | GREEN: the new test alone, after the src edit | `1 passed in 0.93s` |
| `43-10-file-entry.txt` | `tests/test_run_service_entry.py` alone | `34 passed in 24.93s` |
| `43-10-file-command.txt` | `tests/test_run_service_command.py` alone | `15 passed in 17.31s` |
| `43-10-file-entry_sources.txt` | `tests/test_run_service_entry_sources.py` alone | `9 passed in 2.16s` |
| `43-10-file-replay.txt` | `tests/test_run_service_replay.py` alone | `7 passed in 4.35s` |
| `43-10-a.txt` | Task 2 verify command (13:45:38Z-13:46:49Z) | `98 passed in 69.89s (0:01:09)` |
| `43-10-precommit.txt` | lint regression + shard partition + six tools, before commit A (not in the plan) | `44 passed in 17.02s` |
| `43-10-gate-a.txt` | Task 3 run (a), 21 run-service files + the 12 named files/nodes (13:48:11Z-13:57:56Z) | `518 passed in 584.02s (0:09:44)` |
| `43-10-gate-b.txt` | Task 3 run (b), `-rA`, 31 `tests/test_demo0_*.py` + the three named files (from 13:58:13Z) | **none: killed before its summary line** |

RED evidence: the failure is leg 1's exit assertion, as required (not an ImportError, not the leg-3
rebinding):

```
>       assert entry.exit_code_of(refused) == 34, refused
E       AssertionError: {'journal_entry': None, 'package_sha256': None, 'reason_code': 'SVC_APPLICABILITY_NOT_BOUND', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', ...}
E       assert 30 == 34
tests\test_run_service_entry.py:850: AssertionError
FAILED tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing
1 failed in 0.74s
```

Single-file counts match the ground truth (entry 34, command 15, sources 9, replay 7), and those four
lines are the new `tests/suite_estimates.json` entries. Gate (a) is exactly `518 passed`, 0 failed,
0 errors. It includes the goldens tests (`test_a_clean_run_is_sealed_with_21_evaluated_rows`,
`test_a_sealed_run_replays_byte_for_byte`, `test_every_command_outcome_prints_one_json_envelope`)
and `test_the_entry_catches_exception_once_and_never_base_exception`, all passing. Both goldens are
byte-identical.

## Gate (b): cut off, not established (developer stop)

- Launched 13:58:13Z with `ps -W | grep -i venv | grep -ic "pytho[n]"` printing `0` beforehand.
- The output file's last write was about 16:34Z. At that point the run had reached about 77%
  (`....` past the `[ 74%]` line), with **two `F`** in the `[ 74%]` line. No `FAILED`/`ERROR`
  lines and no summary line were printed, so the two failing ids are **not known**. They may be the
  two `test_demo0_terminal_determinism.py` `subprocess.TimeoutExpired` ids (43-06 saw that pair late
  in the run), but that is not established.
- At 16:36Z the harness reported: "stopped because the system is running low on memory" (status
  `killed`), with an instruction not to restart it.
- System log Kernel-Power events in the window (UTC): `506` at `2026-10-22T14:10:56.18Z` (standby
  entered) and `507` at `2026-10-22T15:58:41.74Z` (standby exited). Also before the sweep: `506`
  at `13:50:19.02Z`, `507` at `13:50:54.30Z` (during gate (a), which still passed). The machine was
  in standby for about 1 h 48 min inside the sweep.
- The checker (`sweep_check.py`) was **not run**, because there is no summary line to check.
  `UNEXPECTED []` and `ERRORS []` are **not established**.
- Nothing was rerun. After the stop: no venv Python process (`0`), porcelain `268`.
- DEMO-0 provenance precondition: the EMS checkout itself was **not read**. The guard denies
  commands that touch it, and a denial is a developer stop. The in-repo side was recorded: the
  committed `generated/demo/demo_0_authority_record.json` (last changed at `2037743c8c`) binds
  `ems.resolved_commit` = `recorded_pin` = `62a8955dc28d9458cd1167fad314926e057c31fc`, branch
  `feature/ems-aa3-archive-applicability-authority`, tag `ems-v0.6.0-wave2c`,
  `dirty_path_count_raw` 116 / filtered 108. The two provenance ids that read live EMS are in
  `EXPECTED_FAILED_IDS`, as are the two determinism timeout ids (`S13_TIMEOUT_IDS`).

### SC5: `pyproject.toml`

`git diff --quiet -- pyproject.toml; echo EXIT=$?` printed `EXIT=0` after gate (b) was reaped.

## The classification as implemented (R43-19, all four points)

- Moved before `submit_request` (as a copy): `_applicability_bound`, over the manifest built in
  memory by `chain.manifest_for(...)` with the acceptance digest. Runs only when
  `request_contract.evaluate_request(...)` returns None and `manifest_for` builds. A `TypeError` or
  `ValueError` there returns None, so `submit_request` refuses or journals as before. Leg 5 of the
  new test pins this (a request `42` is still journaled, exit 32).
- Left after the run opens: the post-open applicability copy (still in `_INPUT_CHECKS`, reached in
  tests only through the in-memory bypass, E1/E8/E11), `_fixture_readable` and `_corpus_matches`
  (R43-03's change-after-acceptance detector), and `_bound_files_pinned` in `run` (R43-18's placement).
- `_INPUT_CHECKS`, `_RUN_BOUND_FILE_CHECKS`, `_seal`, `replay`, `main`, `_parse_arguments` and the
  `except Exception` handler are untouched. No import was added.

## Every line removed by E1-E11 and the src items (verbatim)

`src/hayes_verify/run_service_entry.py`:
```
-is made; the input-check list is closed at three (R43-10).
-    if reason in APPLICABILITY_FILE_CODES or reason in BOUND_FILE_CODES:
```
(The first is re-added with the new docstring sentence appended. The second becomes a three-line
condition that adds `reason == terminal.SVC_APPLICABILITY_NOT_BOUND`.)

`tests/test_run_service_entry.py` (E3):
```
-assert (len(MATRIX), len(POST_ACCEPTANCE), len(PRE_RUN)) == (14, 10, 4)
```

`tests/test_run_service_command.py` (E8, E9):
```
-    because the pinned file is intact. The caller undoes it."""
-# What follows when each check alone is disarmed: the next check refuses, or the run's own input
-# check blocks the planted records.
-    "SVC_APPLICABILITY_FILE_NOT_BOUND": ("SVC_APPLICABILITY_NOT_BOUND", 30),
```

`tests/test_run_service_entry_sources.py` (E10):
```
-  set and the package kind) are declared and asserted. Unbound records BLOCK before consumption.
-def test_unbound_applicability_is_blocked_before_consumption(tmp_path: Path, name: str) -> None:
-    assert envelope["terminal_state"] == "BLOCKED", envelope
-    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND"
-    assert entry.exit_code_of(envelope) == 30
-    state = _sealed_state(store_root, repository_root, envelope["run_id"])
-    assert state["record"]["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND"
-    assert state["record"]["stopped_at"] == "AUTHORIZED"
-    assert state["names"][-1] == "0004-BLOCKED.json"
-    entered = [json.loads(data)["entered_state"] for _name, data in state["events"]]
-    assert "CONSUMED" not in entered
-    assert not any("CONSUMED" in event_name for event_name in state["names"])
```

`tests/test_run_service_replay.py` (E11): no line removed (two additions only).
E1, E2, E4, E5, E6, E7 removed no line. The E2 rows were written in the file's existing
multi-line tuple layout, because each single-line form exceeds 100 columns.

## Deviations from Plan

1. **[Rule 1 - Bug avoided] `import json` kept in `tests/test_run_service_entry_sources.py`
   (E10).** The plan says the replaced lines "held the file's only use of `json`", so `import json`
   is removed. That was measured at bee5c8b098. At HEAD, 43-08's commit `7472ad1fea` added
   `json.loads` at line 142 (`_plant_effects`) and line 215
   (`test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`). Removing the
   import would raise NameError in both, contradicting the plan's own `sources 9 passed`
   acceptance. No line beyond E1-E11 was edited; this deviation keeps an existing line. **The
   orchestrator should confirm it accepts this**, since the dispatch named the removal explicitly.
2. `_arm_outcome` docstring (E8): the added clause was joined with a semicolon ("...is intact; the
   pre-run applicability copy is bypassed so the post-open check blocks (R43-17). The caller undoes
   it."), so it keeps the plan's lowercase wording.
3. One extra run not in the plan: `43-10-precommit.txt` (lint regression + shard partition + six
   tools) before commit A.
4. **Gate (b) was cut off** (see above). This is a developer stop, not a deviation I resolved.

## Supersedes (W4)

The old node `tests/test_run_service_entry_sources.py::test_unbound_applicability_is_blocked_before_consumption`
is replaced by
`tests/test_run_service_entry_sources.py::test_unbound_applicability_is_refused_before_a_run_at_exit_34_writing_nothing`.
Its behaviour is now a pre-run refusal at exit 34 with nothing written. Neither `43-05-PLAN.md` nor
`43-VALIDATION.md` was edited.

| Reference | Old node / text | Superseded by |
|-----------|-----------------|---------------|
| `43-05-PLAN.md` must_haves truth (line 20): "D43-04: ... unbound records BLOCK before consumption (the authorization is not spent)" | `test_unbound_applicability_is_blocked_before_consumption` | `test_unbound_applicability_is_refused_before_a_run_at_exit_34_writing_nothing`: unbound records are refused before a run, exit 34, nothing written (R43-17, R43-19) |
| `43-05-PLAN.md:408`, T-43-07b mitigation | `::test_unbound_applicability_is_blocked_before_consumption` | `::test_unbound_applicability_is_refused_before_a_run_at_exit_34_writing_nothing` |
| `43-05-PLAN.md:191`, behaviour bullet | `test_unbound_applicability_is_blocked_before_consumption` (T-43-07) | `test_unbound_applicability_is_refused_before_a_run_at_exit_34_writing_nothing` |
| `43-05-SUMMARY.md:198` (found by grep; not named in the plan) | `test_unbound_applicability_is_blocked_before_consumption` | `test_unbound_applicability_is_refused_before_a_run_at_exit_34_writing_nothing` |
| `43-05-SUMMARY.md:250`, T-43-07b row (found by grep; not named in the plan) | `test_unbound_applicability_is_blocked_before_consumption` | `test_unbound_applicability_is_refused_before_a_run_at_exit_34_writing_nothing` |

## Deferred and unruled (not planned, no disposition)

- CR43-07: a coded FAILED seal inside the broad handler is re-coded, and a second failure escapes
  `main` without an envelope.
- CR43-08: `run` does not compare the package's own corpus binding with the manifest before
  sealing.
- CR43-09: the entry module docstring's stale claim about file handling.
- CR43-10: an EVALUATED row's unresolved condition may name a different control.
- CR43-11: the runtime env recorder covers seven exit paths, not every path.

## Known Stubs

None.

## Self-Check

- Commit `819efe0d1e8b8ac7399c51c5c657370761db105a` exists and is HEAD.
- The six modified files are in that commit; `def _pre_run_applicability_refusal(` and
  `def test_the_pre_run_applicability_check_is_load_bearing` are present.
- No pytest process of this plan is running (`0`).
- Not established: gate (b), the DEMO-0 sweep (no summary line, checker not run).

## Self-Check: PASSED for Tasks 1-2 and gate (a); gate (b) NOT ESTABLISHED (run cut off, developer stop)

## Resolution (written by the orchestrator, 2026-10-22)

This section is appended; nothing above it is edited. The cut-off gate (b) above was a developer
stop. The orchestrator asked at its own AskUserQuestion, and the developer selected (verbatim):
"Rerun the full sweep (Recommended)". The option was: rerun gate (b) unchanged (every
`tests/test_demo0_*.py`, `-rA`, `-p tests.aa4_suite_netblock`) into a fresh file, then check it
with `sweep_check.py`, and close 43-10 only on `UNEXPECTED []` / `ERRORS []`.

- Rerun: HEAD `819efe0d1e`, started 16:39:50Z, the only pytest process in the tree. Output
  `$SP\43-10-gate-b-rerun.txt`, last written 19:19:22Z.
- Summary line (verbatim): `4 failed, 1115 passed in 9570.51s (2:39:30)`
- `sweep_check.py` against `EXPECTED_FAILED_IDS` in `scripts/suite_shard_tools.py`: `FAILED` is
  exactly the four expected ids (two in `test_demo0_summary.py`, two in
  `test_demo0_terminal_determinism.py`), `UNEXPECTED []`, `ERRORS []`.
- Kernel-Power standby during the rerun (506/507): 16:57:42Z-17:04:41Z, 18:52:43Z-18:55:59Z,
  19:05:12Z-19:06:39Z. No test failed outside the expected set, so none is attributed to standby.
- Porcelain after the rerun: `269` (268 plus this untracked SUMMARY).

The kept `import json` (Deviation 1, E10) was put to the developer at the orchestrator's own
AskUserQuestion, and the developer selected (verbatim): "Accept keeping it (Recommended)".

Gate (b) is established. **Self-Check: PASSED for all three tasks.**
