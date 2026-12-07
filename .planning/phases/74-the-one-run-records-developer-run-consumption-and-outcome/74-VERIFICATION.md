---
phase: 74-the-one-run-records-developer-run-consumption-and-outcome
verified: 2026-12-06T00:00:00Z
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
---

# Phase 74: The One Run & Records -- Developer Run, Consumption and Outcome -- Verification Report

**Phase Goal:** Under the appended amendment and a recorded Go, the developer runs the agent-prepared fetch command
and then the run service, once each, with `! <command>`, holding the read-only credential in the developer's own
environment (RRUN-01). An outcome record then cites the sealed local package (not promoted), its terminal state and
the consumption record (RREC-02). The authorization is consumed by the first run, whatever its outcome.
**Verified:** 2026-12-06 (after HEAD d79618b314)
**Status:** passed
**Re-verification:** No -- initial verification

Method: every check below was run by the verifier itself with `./.venv/Scripts/python.exe`, `sha256sum`, `cmp`,
`git` (read-only verbs) and `grep`. No fetch or run-service entry point was started in any form, no prepared line or
.ps1 wrapper was run, no environment variable was read, and no file except this one was written in the repository.

## Goal Achievement

### Observable Truths

| # | Truth (ROADMAP SC) | Status | Evidence |
|---|---|---|---|
| 1 | The developer, not an agent, ran the fetch and then the run service with `!`; the phase record carries the commands as prepared, the developer's transcript, and no credential | VERIFIED | 74-CHECKPOINT-RUN.md § Confirmation: orchestrator AskUserQuestion, Selected (verbatim) "Confirmed", Answer type option, no Recommended option. Lines as run carried verbatim in 74-CHECKPOINT-RUN.md and 74-PHASE-RECORD.md § Commands as prepared / as run (Git Bash form, chosen by the developer's shell probe; PowerShell forms never run). `cmp` 74-fetch.log vs C:/temp/v67-run/inputs/fetch.log and 74-run.log vs inputs/run.log: both identical. `grep -cE 'gh[posu]_\|github[_]pat[_]'` = 0 over both logs, 74-PHASE-RECORD.md, 74-CHECKPOINT-RUN.md, 74-OUTCOME.md. The run service ran exactly once: 74-run.log holds one `--- run start` header (`run start 1`, 2026-12-06T23:52:55Z, exit_code=0). The fetch ran five times; attempts 1-4 were refused before any retained set was written, and repetition before run start is the ruled D74-04 ("Fetch may repeat; mismatch is recorded (Recommended)"), each repeat under a developer ruling (FETCH-REPEAT-1..3 "Repeat the fetch", FETCH-REPEAT-4 "Pause for a fix phase (agent rec.)"). |
| 2 | A v6.7 consumption record exists, written at the first run start, and the RREC-01 refusal check refuses any further fetch or run start | VERIFIED | `.planning/v6.7-RISKMVP-CONSUMPTION.json` sha256 (working file) = HEAD blob sha256 = 74-CHECKPOINT-RUN.md anchor = `4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477`; `git status --porcelain` on it is empty. `git show --name-status f71011899d` lists only `A .planning/v6.7-RISKMVP-CONSUMPTION.json`; it is the only commit touching the path. Its run_id equals the envelope's and its manifest_sha256 (`542bacd0...e1f8b`) equals the recomputed sha256 of the store manifest.json. In-memory probe (read-only): `riskmvp_fetch._consumption_problem()` -> `('FETCH_CONSUMPTION_RECORD_EXISTS', 'the v6.7 consumption record exists: v6.7-RISKMVP-CONSUMPTION.json')`; `run_service_entry._v67_start_refusal(REPO_ROOT)` -> `SVC_CONSUMPTION_RECORD_EXISTS`; modules imported from this tree's src/ (paths printed). Wiring: fetch main calls `_consumption_problem()` at riskmvp_fetch.py:907, before the output check and before the token read; run_service_entry calls `_v67_start_refusal` at :1933 before any fixture/acquisition step. |
| 3 | The outcome record cites the sealed local package by path and digest, its terminal state and the consumption record; the package is not promoted | VERIFIED | 74-OUTCOME.md cites package.json and terminal.json by absolute store path and sha256, terminal state `SEALED`, exit 0, consumption record path and sha256, "**Promoted:** no". Recomputed from C:/temp/v67-run/store: package.json `71d59427...a1f9`, terminal.json `f44373d5...a204`, manifest.json `542bacd0...e1f8b` -- all equal the cited values and the envelope in 74-run.log. Store: exactly one run dir (the cited run_id, events 0001-RECEIVED..0007-SEALED) and exactly one consumed entry `RSA-V67-RISKMVP-42AA362C.json`. Manifest `retained_set_sha256` equals fetch attempt 5's printed digest `aca80fe1...3e5d`. `tests/test_v67_outcome_record.py -rs`: 3 passed, 0 skipped (the store-dependent test ran, not skipped). |
| 4 | No push, merge, workflow dispatch, binding activation, evidence promotion, target mutation or second run | VERIFIED | `git for-each-ref refs/remotes` is byte-equal (cmp) to C:/temp/v67-run/baseline-remotes.txt; `git status --porcelain -- evidence generated` is byte-equal to baseline-evidence-generated.txt; `git log --merges 615079a0c6..HEAD` = 0. One `--- run start` header, one run directory, one consumed entry, one consumption record. The run's only network surface is the read-only fetch (riskmvp_fetch GET-only, `test_the_fetch_issues_only_get_requests_on_the_ruled_paths`). No close marker: `.planning/v6.7-MILESTONE-AUDIT.md` and `.planning/milestones/v6.7-MILESTONE-AUDIT.md` are absent. |

**Score:** 4/4 truths verified

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `.planning/v6.7-RISKMVP-CONSUMPTION.json` | run-written record, committed alone, unedited | VERIFIED | sha256 three-way equal; f71011899d single-file add |
| `74-CHECKPOINT-RUN.md` | developer confirmation, lines as run, envelope, consumption anchor | VERIFIED | verbatim option ruling; values match logs and store |
| `74-OUTCOME.md` | citations by path + sha256, terminal state, not promoted | VERIFIED | all digests recomputed equal |
| `74-PHASE-RECORD.md` | commands as prepared/run, transcript, no credential | VERIFIED | token sweep 0 |
| `74-fetch.log`, `74-run.log` | byte copies of the developer's logs | VERIFIED | cmp identical |
| `tests/test_v67_outcome_record.py` | pins outcome to the committed record | VERIFIED | 3 tests, 3 passed, includes `test_the_outcome_check_is_load_bearing` |

### Key Link Verification

| From | To | Via | Status | Details |
|---|---|---|---|---|
| consumption record | fetch refusal | `_consumption_problem()` in `main` | WIRED | probe returns FETCH_CONSUMPTION_RECORD_EXISTS; call precedes token read |
| consumption record | run-service refusal | `_v67_start_refusal(repository_root)` | WIRED | probe returns SVC_CONSUMPTION_RECORD_EXISTS |
| 74-OUTCOME.md | store files + consumption record | sha256 citations | WIRED | recomputed equal; test passes |
| consumption record | store manifest | `manifest_sha256` | WIRED | equal to recomputed manifest.json sha256 |

### Data-Flow Trace (Level 4)

Not applicable (records phase; no rendering artifacts). The digest chain envelope -> store files -> outcome record ->
consumption record was traced end to end above.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Fetch refuses a new start | in-memory `riskmvp_fetch._consumption_problem()` | FETCH_CONSUMPTION_RECORD_EXISTS | PASS |
| Run service refuses a new start | in-memory `run_service_entry._v67_start_refusal(REPO_ROOT)` | SVC_CONSUMPTION_RECORD_EXISTS | PASS |
| Outcome record pinned | `./.venv/Scripts/python.exe -m pytest tests/test_v67_outcome_record.py -rs -q` | 3 passed, exit 0 | PASS |
| Preflight script unchanged | `sha256sum C:/temp/v67-run/preflight_check.py` | `47321e14...98cd`, equals 74-PREP.md / CHECKPOINT-RUN | PASS |

### Probe Execution

No `scripts/*/tests/probe-*.sh` probes are declared by the phase. The prepared launch lines and wrappers were
deliberately not run (hard limit; they would start the fetch or run service).

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|---|---|---|---|---|
| RRUN-01 | 74-01, 74-02, 74-03 | developer runs fetch then run service with `!`, holding the credential | SATISFIED | Truth 1; ticked `[x]` in REQUIREMENTS.md (commit 4510453823) and traceability row "Complete" |
| RREC-02 | 74-03 | outcome record cites sealed package (not promoted), terminal state, consumption record | SATISFIED | Truth 3; ticked `[x]` (4510453823) |

No orphaned requirement ids map to Phase 74.

### Threat Audit (every row, last `<threat_model>` block per plan, block excluded from search)

Script: parsed the last `<threat_model>` block of 74-01/02/03-PLAN.md (11 + 12 + 10 = 33 rows) and searched each named
test function in tests/ and each named task in the plan text outside the block.

- Every named test function exists in the tree: `test_no_key_material_in_repository` (test_aa4_launcher_purity.py),
  `test_no_exit_path_prints_or_writes_the_token` and `test_the_fetch_issues_only_get_requests_on_the_ruled_paths`
  (test_riskmvp_fetch.py), `test_run_refuses_a_new_start_when_the_record_exists` and
  `test_no_test_writes_the_real_v67_record` (test_v67_consumption_record.py),
  `test_run_service_refuses_overlapping_store_and_retained_set` (test_v67_run_package.py),
  `test_the_command_refuses_bad_arguments_with_exit_35_and_writes_nothing` (test_run_service_command.py),
  `test_no_test_writes_the_real_consumption_record` (test_demo1b_consumption_record.py),
  `test_the_outcome_record_cites_the_committed_consumption_record` (test_v67_outcome_record.py).
- Every named test module exists (test_riskmvp_fetch, test_v67_consumption_record, test_v67_run_package,
  test_run_service_command, test_aa4_launcher_purity, test_v67_outcome_record, test_lint_line_length_regression,
  test_demo1b_consumption_record, test_v67_gate_records); the script's 12 first-pass flags were all module names, not
  function names, and all resolve.
- Every named task exists in its plan outside the block.
- T-74-03 (a first-pass parse artefact from a `|` inside backticks) names two greps; re-run by the verifier:
  preflight_check.py 0, fetch_wrap.ps1 0, run_wrap.ps1 0.
- Human-checkpoint rows (T-74-13 etc.) are backed by recorded orchestrator AskUserQuestion rulings with
  `Selected (verbatim)` and `Answer type: option` in BINDING, BINDING-2, FETCH-REPEAT-1..4 and RUN.
- Result: 33 rows, 0 unresolved problems.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| `.planning/ROADMAP.md` | 530, 3444-3445 | Phase 74 line and the 74-02 / 74-03 plan boxes still `[ ]` | Info | Bookkeeping only; the orchestrator closes the phase by hand. Not a goal gap. |

No TBD/FIXME/XXX markers found in the phase's records or in tests/test_v67_outcome_record.py.

### Human Verification Required

None. The one judgement no test can settle (that the developer, not an agent, ran both commands) was already
performed as a developer checkpoint and recorded verbatim ("Confirmed") in 74-CHECKPOINT-RUN.md; this verifier
records that ruling and does not re-rule it.

### Disclosures

- The fetch ran five times, not once. Attempts 1-3 were credential refusals and attempt 4 was the
  FETCH_WORKFLOW_BLOB_COUNT refusal fixed by Phase 74.1; none wrote a retained set. D74-04 permits repetition before
  the run starts. The run service ran once.
- The run's `--now` (2026-12-06T23:54:00Z) is the bound value from BINDING-2, about a minute after the wall-clock
  header (23:52:55Z); both lie within the bound window 23:44Z-03:44Z.
- Four controls (EMS-CTRL-030/052/062/075) are synthetic-placeholder controls, as 74-OUTCOME.md states; their
  outcomes are not assessments of the target.

### Gaps Summary

None. All four success criteria hold against the repository, the git object store and the local store at
C:/temp/v67-run. The goal is achieved: one developer-started run, sealed, consumed, recorded and unpromoted, with both
start paths now refusing.

---

_Verified: 2026-12-06_
_Verifier: Claude (gsd-verifier)_
