# Phase 74 -- fresh value binding record (D74-02, resumed after Phase 74.1, D74.1-04)

**Source.** The developer's answer came in the orchestrator's own AskUserQuestion during the resumed 74-02 sitting
(/gsd-plan-phase 74.1 session, after Phase 74.1 closed at 5912d360be), on 2026-12-06. The question and its options
were prepared by the agent, and none was marked Recommended. The selection is the developer's own, quoted verbatim.
This record supersedes the binding in 74-CHECKPOINT-BINDING.md for the next fetch and the run. That file is not edited.

## Resume checks (D74.1-04 steps 1-2)

Digest re-check: the venv Python hashlib sha256 values agree with the digests recorded in 74-PREP.md (commit 9a48f868e3):

- `C:/temp/v67-run/preflight_check.py`: `47321e1462ec709b63c6e73329b3a50cec058fc4217baf02a296ac193b4898cd` (match)
- `C:/temp/v67-run/launch/fetch_wrap.ps1`: `d0243c25760324bebcdfa687fa3e976772ae154b715c40ed2ff5d68a74c42381` (match)
- `C:/temp/v67-run/launch/run_wrap.ps1`: `1724955a67cc165465bb46f9eed2355e0b6dc2969a05a9a1727acd1af8e9c7d1` (match)

Preflight: `--stage prep` refused, as D74.1-04 anticipated, printing
`PREFLIGHT FAIL inputs_unexpected_entries entries=['RUN_AUTHORIZATION.json', 'RUN_REQUEST.json', 'fetch.log']` and
`PREFLIGHT FAIL authorization_copy_differs_from_draft` (the old window keys and the fetch log of attempts 1-4). Then
`--stage pre-fetch` printed `PREFLIGHT OK stage=pre-fetch`. Both ran; the pre-fetch stage is the one that passed.

Baselines: `git status --porcelain`, `git for-each-ref --format='%(objectname) %(refname)' refs/remotes` and
`git status --porcelain -- evidence generated` were compared with C:/temp/v67-run/baseline-porcelain.txt,
baseline-remotes.txt and baseline-evidence-generated.txt; all three equal (B2 = 266 unchanged). The baseline files
were not rewritten.

State before binding: fetch.log holds attempts 1-4, each `exit_code=3`. C:/temp/v67-run/retained-parent and
C:/temp/v67-run/store are empty. `.planning/v6.7-RISKMVP-CONSUMPTION.json` is absent.

**Shell form:** Git Bash, carried from the developer's probe in the first sitting (74-CHECKPOINT-BINDING.md, output
`probe-bash=5.3.20(1)-release probe-ps=`, detachment probe `detach-probe-ok utc=20:32:48`). No new probe was run; the
question below states that the form is carried.

## D74-02 binding

**Question (verbatim):** "Fresh D74-02 binding for the one v6.7 run (74-02 resumed after Phase 74.1). What changed in 74.1: the fetch now takes the workflow blob at exactly `.github/workflows/ci.yml` for all three workflow slots and ignores validate.yml. Zero or several ci.yml entries still refuse FETCH_WORKFLOW_BLOB_COUNT before any blob request (D74.1-01 amends R68-04; fix ec6ffce867; verified 4/4 e5434b1f02). docs/v67_run_package and CLAUDE.md are unchanged since Go (8fd3c67eee), and the fetch and run lines are the same except for the attempt number. Checks just run: the three digests match 74-PREP.md; `--stage prep` refuses as predicted (old window keys + fetch.log); `--stage pre-fetch` prints OK; baselines unchanged (porcelain 266). The shell form, Git Bash, carries over from your earlier probe (`probe-bash=5.3.20(1)-release probe-ps=`). Directories outside the repo: C:/temp/v67-run/retained-parent (empty), C:/temp/v67-run/store (empty), C:/temp/v67-run/inputs. Proposed values, which replace the superseded binding: window_start_utc = 2026-12-06T23:44:00Z; window_end_utc = 2026-12-07T03:44:00Z (start + 4 h); --now = 2026-12-06T23:54:00Z (a supplied instant inside the window); --hayes-commit = 5912d360be286d4b9ba93a168ce16d0e59fcb0c8 (HEAD now). Fetch line, verbatim: nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- fetch attempt 5 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/fetch.log && { ./.venv/Scripts/python.exe -m hayes_verify.riskmvp_fetch --out C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean >> C:/temp/v67-run/inputs/fetch.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/fetch.log; }' >/dev/null 2>&1 </dev/null & echo launched. Run line, values in: nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- run start 1 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/run.log && { ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request C:/temp/v67-run/inputs/RUN_REQUEST.json --authorization C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root C:/temp/v67-run/store --repository-root C:/temp/standars/hayes-verify --now 2026-12-06T23:54:00Z --hayes-commit 5912d360be286d4b9ba93a168ce16d0e59fcb0c8 --retained-set C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c >> C:/temp/v67-run/inputs/run.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/run.log; }' >/dev/null 2>&1 </dev/null & echo launched. For review: 74-PREP.md, commit 9a48f868e3. Credential: the read-only credential must already be set as HAYES_FETCH_GITHUB_TOKEN in the environment Claude Code was launched from. Never type it into a `!` line or this chat. No agent reads it. Both lines launch detached and return at once. Nothing is committed between this binding and the run start. Do you confirm these values?"

**Options offered, in order:** `Confirm as shown`; `Change values`; `Stop the sitting`.

**Selected (verbatim):** "Confirm as shown"

**Free-text notes (verbatim):** none

**Answer type:** option

## Bound values

**Bound HEAD:** 5912d360be286d4b9ba93a168ce16d0e59fcb0c8

**window_start_utc:** 2026-12-06T23:44:00Z

**window_end_utc:** 2026-12-07T03:44:00Z

**--now:** 2026-12-06T23:54:00Z

**Shell form:** Git Bash

How the values were derived:

- T0 is the UTC time read at 2026-12-06T23:44:21Z, truncated to the minute.
- The window runs from T0 to T0 + 4 h.
- `--now` is T0 + 10 min. It is a supplied instant, not the clock.
- `--hayes-commit` is `git rev-parse HEAD` at binding.

The two window keys in C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json were then replaced (old values
2026-12-06T20:32:00Z / 2026-12-07T00:32:00Z) as top-level keys, using json.dump with indent 2 and a trailing newline,
run with the venv Python; the file holds 5 keys. `preflight_check.py --stage pre-fetch` then printed
`PREFLIGHT OK stage=pre-fetch` (23:49:15Z), with HEAD still 5912d360be286d4b9ba93a168ce16d0e59fcb0c8.

## Run line of the selected form, values substituted

```
nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- run start 1 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/run.log && { ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request C:/temp/v67-run/inputs/RUN_REQUEST.json --authorization C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root C:/temp/v67-run/store --repository-root C:/temp/standars/hayes-verify --now 2026-12-06T23:54:00Z --hayes-commit 5912d360be286d4b9ba93a168ce16d0e59fcb0c8 --retained-set C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c >> C:/temp/v67-run/inputs/run.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/run.log; }' >/dev/null 2>&1 </dev/null & echo launched
```

This record is not committed until after the run has started (D74-02).
