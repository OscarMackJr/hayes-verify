# Phase 74 -- phase record

Phase 74 (the one run and its records) of milestone v6.7. The developer ran the fetch, five times in all, and then
the run service once, each with `! <command>`, holding the read-only credential in the developer's own
environment. The run ended `SEALED` with exit code 0 and consumed the authorization `RSA-V67-RISKMVP-42AA362C`.
Plan 74-03 committed the consumption record alone, wrote the outcome record and its pinning test, and wrote this
record. No close marker was written.

## Commits

| Id | Commit | Subject | Files |
|----|--------|---------|-------|
| 74.1 close | `5912d360be` | docs(74.1): close Phase 74.1 by hand | ROADMAP, STATE (the Bound HEAD of 74-CHECKPOINT-BINDING-2.md) |
| 74-02 records | `d5ad27da02` | docs(74-02): sitting records -- binding, fetch, run | 74-CHECKPOINT-BINDING-2.md, 74-CHECKPOINT-RUN.md and the sitting records |
| 74-02 summary | `023558e055` | docs(74-02): complete the sitting plan -- summary | 74-02-SUMMARY.md |
| 74-03 Task 1 | `f71011899d` | docs(74): commit the v6.7 consumption record as written by the run | `A .planning/v6.7-RISKMVP-CONSUMPTION.json` |
| 74-03 Task 2 | `9adc0dde86` | test(74): outcome record and its pinning test (D74-08) | `A 74-OUTCOME.md`, `A tests/test_v67_outcome_record.py` |
| 74-03 Task 3 | this commit | docs(74): phase record, run transcript, RRUN-01 and RREC-02 ticked | `A 74-PHASE-RECORD.md`, `A 74-fetch.log`, `A 74-run.log`, `M .planning/REQUIREMENTS.md` |

## Commands as prepared

74-PREP.md (commit 9a48f868e3) prepared both shell forms; the developer's shell probe selected one.

- Git Bash fetch line: 74-PREP.md § (d), `nohup bash -c '...riskmvp_fetch --out
  C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c --fixture-dir
  C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean...' & echo launched`, with `attempt 1`.
- Git Bash run line: 74-PREP.md § (e), with the slots `NOW_BOUND_AT_SITTING` and
  `HAYES_COMMIT_BOUND_AT_SITTING`.
- PowerShell 7 fetch line: 74-PREP.md § (f), `Start-Process ... -File C:/temp/v67-run/launch/fetch_wrap.ps1
  -Attempt 1` (wrapper sha256 `d0243c25760324bebcdfa687fa3e976772ae154b715c40ed2ff5d68a74c42381`).
- PowerShell 7 run line: 74-PREP.md § (g), `Start-Process ... -File C:/temp/v67-run/launch/run_wrap.ps1 -Start 1
  -Now ... -HayesCommit ...` (wrapper sha256 `1724955a67cc165465bb46f9eed2355e0b6dc2969a05a9a1727acd1af8e9c7d1`).

The PowerShell forms were not shown to the developer after the probe and were never run.

## Commands as run

**Shell probe** (74-CHECKPOINT-BINDING.md, typed by the developer): output `probe-bash=5.3.20(1)-release
probe-ps=`, selecting the Git Bash form. **Detachment probe:** `detach-probe-ok utc=20:32:48`, written after the
`!` had returned.

**Bindings.** Two D74-02 bindings exist:

- 74-CHECKPOINT-BINDING.md, the first: Bound HEAD 615079a0c6f8689f8a3924f6e9abcd8c877f3311, window
  2026-12-06T20:32:00Z to 2026-12-07T00:32:00Z, `--now` 2026-12-06T20:42:00Z. It was in force for fetch attempts
  1-4 and was superseded after attempt 4. It is not edited.
- 74-CHECKPOINT-BINDING-2.md, the binding in force for fetch attempt 5 and the run ("Confirm as shown"): Bound HEAD
  5912d360be286d4b9ba93a168ce16d0e59fcb0c8, window 2026-12-06T23:44:00Z to 2026-12-07T03:44:00Z, `--now`
  2026-12-06T23:54:00Z, shell form Git Bash carried from the first probe.

**Fetch, attempt 5** (verbatim from 74-CHECKPOINT-RUN.md):

```
nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- fetch attempt 5 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/fetch.log && { ./.venv/Scripts/python.exe -m hayes_verify.riskmvp_fetch --out C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean >> C:/temp/v67-run/inputs/fetch.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/fetch.log; }' >/dev/null 2>&1 </dev/null & echo launched
```

Attempts 1-4 used the same line with `attempt 1` to `attempt 4` (74-CHECKPOINT-FETCH-REPEAT-1.md to -4.md).

**Run** (verbatim from 74-CHECKPOINT-RUN.md, equal to the run line in 74-CHECKPOINT-BINDING-2.md):

```
nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- run start 1 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/run.log && { ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request C:/temp/v67-run/inputs/RUN_REQUEST.json --authorization C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root C:/temp/v67-run/store --repository-root C:/temp/standars/hayes-verify --now 2026-12-06T23:54:00Z --hayes-commit 5912d360be286d4b9ba93a168ce16d0e59fcb0c8 --retained-set C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c >> C:/temp/v67-run/inputs/run.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/run.log; }' >/dev/null 2>&1 </dev/null & echo launched
```

The `!` output of each line was `launched`.

## Transcript

The developer's transcript is the two logs, copied byte for byte (shutil.copyfile, venv Python) after the
token-prefix scan `grep -cE 'gh[posu]_|github[_]pat[_]'` printed 0 for each source:

| Copy | Source | sha256 (source = copy) | Bytes | CR bytes |
|------|--------|------------------------|-------|----------|
| `74-fetch.log` | `C:/temp/v67-run/inputs/fetch.log` | `e35b97b6b7884540368152ac5ecb47d23908e38cccab84b8df8d671ab3a3d54a` | 929 | 9 |
| `74-run.log` | `C:/temp/v67-run/inputs/run.log` | `2e38f62853245b3f29076dfb69cb00635953b9fd56941c5fb1b69a6b4cf86d86` | 489 | 1 |

`cmp` of each source and its copy exited 0. The CR bytes are kept as written.

Fetch attempts, from the log headers and exit lines:

| Attempt | start_utc | Exit code | Result |
|---------|-----------|-----------|--------|
| 1 | 2026-12-06T20:41:09Z | 3 | refusal FETCH_TOKEN_ABSENT |
| 2 | 2026-12-06T22:20:30Z | 3 | refusal FETCH_TOKEN_REFUSED |
| 3 | 2026-12-06T22:23:33Z | 3 | refusal FETCH_TOKEN_REFUSED |
| 4 | 2026-12-06T22:26:59Z | 3 | refusal FETCH_WORKFLOW_BLOB_COUNT, detail `2 workflow blobs` |
| 5 | 2026-12-06T23:51:51Z | 0 | `retained_set_sha256: aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d` |

Between attempts 4 and 5, Phase 74.1 (closed `5912d360be`, verified 4/4 `e5434b1f02`) amended R68-04 so that the
fetch takes the workflow blob at exactly `.github/workflows/ci.yml`. After attempts 1-4, retained-parent and the
store were empty and no consumption record existed (74-CHECKPOINT-BINDING-2.md § Resume checks).

Run: run start 1, start_utc 2026-12-06T23:52:55Z (the run start, UTC), exit code 0, envelope `terminal_state`
`SEALED`, `submission` `RUN_OPENED`, `reason_code` null.

## No credential

No agent held, typed, read or printed the credential, and no agent started either command; the developer typed
every fetch line and the run line with `!` (confirmation below). The sweep results:

- `grep -cE 'gh[posu]_|github[_]pat[_]'` over C:/temp/v67-run/inputs/fetch.log and run.log: 0 and 0.
- Before each 74-03 commit, `git grep --cached -nE 'gh[posu]_|github[_]pat[_]' -- <staged paths>` exited 1, with
  `git grep --cached -c -E '^' -- <staged paths>` listing every staged path, and
  `tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` passed.

## Success criterion 1

The developer, not an agent, ran the fetch and then the run service with `!`. Evidence: the developer's
confirmation in 74-CHECKPOINT-RUN.md § Confirmation, selected verbatim "Confirmed" in the orchestrator's own
AskUserQuestion; the commands as prepared and as run above; the byte-exact transcripts 74-fetch.log and 74-run.log;
and the no-credential sweep results above. The fetch ran five times because attempts 1-4 were refused before any
retained set was written; the run service ran once.

## Success criterion 2

`.planning/v6.7-RISKMVP-CONSUMPTION.json` was written at the run start and committed alone and unedited at
`f71011899d`. Its working-file sha256, the sha256 captured in 74-CHECKPOINT-RUN.md and the HEAD blob sha256 are all
`4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477`. The RREC-01 refusal legs of
`tests/test_v67_outcome_record.py::test_the_outcome_record_cites_the_committed_consumption_record` show that
`riskmvp_fetch._consumption_problem()` refuses with FETCH_CONSUMPTION_RECORD_EXISTS and
`run_service_entry._v67_start_refusal` refuses with SVC_CONSUMPTION_RECORD_EXISTS against the committed record.

## Success criterion 3

74-OUTCOME.md cites the sealed package
`C:/temp/v67-run/store/runs/SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833/package.json`
(sha256 `71d59427e7e058cd091328129c52c8e22dccb6f3dadf24a3a0284a120152a1f9`), the terminal record (sha256
`f44373d54e36c2ed29974f895c290f1499bbbb06658527ce89186d9fcdcca204`), terminal state `SEALED`, exit code `0`, and
the consumption record by path and sha256, and carries `**Promoted:** no`. tests/test_v67_outcome_record.py pins
it: 3 passed on this machine, the store leg included.

## Success criterion 4

- Remote refs: `git for-each-ref --format='%(objectname) %(refname)' refs/remotes` equals
  C:/temp/v67-run/baseline-remotes.txt (after the run, 74-CHECKPOINT-RUN.md; and again in 74-03 Task 3, `cmp`
  exit 0). No push occurred.
- evidence/ and generated/: `git status --porcelain -- evidence generated` equals
  C:/temp/v67-run/baseline-evidence-generated.txt (after the run; and again in 74-03 Task 3, `cmp` exit 0). No
  evidence promotion occurred.
- `git log --oneline 5912d360be286d4b9ba93a168ce16d0e59fcb0c8..HEAD`, run in 74-03 Task 3 before this commit:

  ```
  9adc0dde86 test(74): outcome record and its pinning test (D74-08)
  f71011899d docs(74): commit the v6.7 consumption record as written by the run
  023558e055 docs(74-02): complete the sitting plan -- summary (run SEALED, consumed, d5ad27da02)
  d5ad27da02 docs(74-02): sitting records -- binding, fetch, run
  ```

  Only Phase 74 docs and test commits. No merge, workflow dispatch or binding activation.
- One run directory: C:/temp/v67-run/store/runs holds exactly
  `SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833`, and C:/temp/v67-run/store/consumed
  exactly `RSA-V67-RISKMVP-42AA362C.json`.
- One consumption record: the rglob of the record name under .planning finds only
  `.planning/v6.7-RISKMVP-CONSUMPTION.json` (asserted by the test above). No second run.
- No target mutation: the only target access in the commands as run is the fetch's read through the GitHub API
  (the v6.7 amendment's read-only access); no command that writes to the target was prepared or run.

## Hazard-4 subset

Run once in 74-03 Task 1, after the record's commit, in one background process with `-p tests.aa4_suite_netblock`:
tests/test_v67_consumption_record.py, tests/test_v67_run_package.py, tests/test_v67_gate_records.py,
tests/test_riskmvp_fetch.py, tests/test_run_service_consumption.py and
`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`. Result: `208 passed in
45.29s`, `pytest_exit=0` (C:/temp/v67-run/hazard4-pytest.txt). No outcome change; no existing test was edited.

## D74-04 findings

None. The run manifest's `retained_set_sha256` equals the digest printed by fetch attempt 5
(`aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d`).

## Porcelain counts

B3 = 267 at 74-03 start (it includes the untracked consumption record). After the Task 1 and Task 2 commits: 266
(B3 - 1).

## Closing verification

Run in 74-03 Task 3 from C:/temp/standars/hayes-verify, before this commit:

```text
$ test ! -e .planning/v6.7-MILESTONE-AUDIT.md && test ! -e .planning/milestones/v6.7-MILESTONE-AUDIT.md; echo "no_marker_exit=$?"
no_marker_exit=0

$ ./.venv/Scripts/python.exe -m pytest tests/test_v67_outcome_record.py -q -rs
3 passed in 0.30s
pytest_exit=0

$ git diff --quiet HEAD -- .gitignore tests/test_v67_consumption_record.py tests/test_v67_run_package.py tests/test_v67_gate_records.py tests/test_riskmvp_fetch.py; echo "frozen_exit=$?"
frozen_exit=0
```

REQUIREMENTS.md, ticked by hand (venv Python byte replacement, each substring asserted once): against
`git show HEAD:.planning/REQUIREMENTS.md`, 4 lines changed (96, 105, 143, 145), 152 lines before and after, CR
bytes 0 and 0, `| Complete |` 15 to 17.

No v6.7 close marker was written and the milestone is not closed (D74-09); the milestone close, by hand, writes it.
