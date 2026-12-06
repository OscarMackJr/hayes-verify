# Phase 74 -- run record (74-02 Task 3)

**Source.** The confirmation below came in the orchestrator's own AskUserQuestion during the resumed 74-02 sitting
on 2026-12-06. The question and its options were prepared by the agent, and none was marked Recommended. The
selection is the developer's own, quoted verbatim. The developer typed the fetch line and the run line with `!`; the
`!` output of each was `launched`.

## Confirmation

**Question (verbatim):** "You ran the fetch line and then the run line yourself with `!`, holding the credential in your own environment, and the transcript in fetch.log and run.log is yours. Confirm?"

**Options offered, in order:** `Confirmed`; `Not as stated`.

**Selected (verbatim):** "Confirmed"

**Free-text notes (verbatim):** none

**Answer type:** option

## Binding

The binding in force is 74-CHECKPOINT-BINDING-2.md (fresh D74-02 binding after Phase 74.1, "Confirm as shown"):
Bound HEAD 5912d360be286d4b9ba93a168ce16d0e59fcb0c8, window 2026-12-06T23:44:00Z to 2026-12-07T03:44:00Z,
`--now` 2026-12-06T23:54:00Z. The first binding (74-CHECKPOINT-BINDING.md) is superseded and not edited.

**Shell form:** Git Bash

## Lines as run

Fetch (attempt 5):

```
nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- fetch attempt 5 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/fetch.log && { ./.venv/Scripts/python.exe -m hayes_verify.riskmvp_fetch --out C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean >> C:/temp/v67-run/inputs/fetch.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/fetch.log; }' >/dev/null 2>&1 </dev/null & echo launched
```

Run:

```
nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- run start 1 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/run.log && { ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request C:/temp/v67-run/inputs/RUN_REQUEST.json --authorization C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root C:/temp/v67-run/store --repository-root C:/temp/standars/hayes-verify --now 2026-12-06T23:54:00Z --hayes-commit 5912d360be286d4b9ba93a168ce16d0e59fcb0c8 --retained-set C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c >> C:/temp/v67-run/inputs/run.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/run.log; }' >/dev/null 2>&1 </dev/null & echo launched
```

## Fetch attempts

`grep -cE 'gh[posu]_|github[_]pat[_]' C:/temp/v67-run/inputs/fetch.log` printed 0.

| Attempt | start_utc | exit_code | Refusal or digest | Record |
|---|---|---|---|---|
| 1 | 2026-12-06T20:41:09Z | 3 | FETCH_TOKEN_ABSENT | 74-CHECKPOINT-FETCH-REPEAT-1.md |
| 2 | 2026-12-06T22:20:30Z | 3 | FETCH_TOKEN_REFUSED | 74-CHECKPOINT-FETCH-REPEAT-2.md |
| 3 | 2026-12-06T22:23:33Z | 3 | FETCH_TOKEN_REFUSED | 74-CHECKPOINT-FETCH-REPEAT-3.md |
| 4 | 2026-12-06T22:26:59Z | 3 | FETCH_WORKFLOW_BLOB_COUNT, `2 workflow blobs` | 74-CHECKPOINT-FETCH-REPEAT-4.md; Phase 74.1 |
| 5 | 2026-12-06T23:51:51Z | 0 | `retained_set_sha256: aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d` | this record |

Attempt 5 output lines (verbatim):

```
retained_set_directory: C:\temp\v67-run\retained-parent\retained-riskmvp-42aa362c
retained_set_sha256: aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d
exit_code=0
```

Before the run line: `preflight_check.py` sha256 `47321e1462ec709b63c6e73329b3a50cec058fc4217baf02a296ac193b4898cd`
(match with 74-PREP.md), and `preflight_check.py --stage pre-run --now 2026-12-06T23:54:00Z --hayes-commit
5912d360be286d4b9ba93a168ce16d0e59fcb0c8` printed `PREFLIGHT OK stage=pre-run`.

## Run

`grep -cE 'gh[posu]_|github[_]pat[_]' C:/temp/v67-run/inputs/run.log` printed 0.

Header (verbatim): `--- run start 1 start_utc=2026-12-06T23:52:55Z wrapper_winpid=2520`

**Run start (UTC):** 2026-12-06T23:52:55Z

**Exit code:** 0

Envelope (verbatim):

```
{"journal_entry": null, "package_sha256": "71d59427e7e058cd091328129c52c8e22dccb6f3dadf24a3a0284a120152a1f9", "reason_code": null, "record_kind": "RUN_SERVICE_RESULT_ENVELOPE", "run_id": "SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833", "submission": "RUN_OPENED", "terminal_record_sha256": "f44373d54e36c2ed29974f895c290f1499bbbb06658527ce89186d9fcdcca204", "terminal_state": "SEALED"}
```

## Consumption

**Consumed:** yes

- `.planning/v6.7-RISKMVP-CONSUMPTION.json` exists. Its sha256, read before anything else touched it, is
  `4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477` (the 74-03 anchor, T-74-18).
- Record run_id: `SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833`, equal to the envelope's.
- The record is untracked and is not part of this commit.

## Store

- `C:/temp/v67-run/store/runs`: exactly one entry, `SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833`.
- `C:/temp/v67-run/store/consumed`: exactly one entry, `RSA-V67-RISKMVP-42AA362C.json`.
- Step 8: manifest.json `retained_set_sha256` = `aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d`, equal to
  the fetch-printed digest. No D74-04 finding.
- package.json sha256 `71d59427e7e058cd091328129c52c8e22dccb6f3dadf24a3a0284a120152a1f9`, equal to the envelope's package_sha256.
- terminal.json sha256 `f44373d54e36c2ed29974f895c290f1499bbbb06658527ce89186d9fcdcca204`, equal to the envelope's
  terminal_record_sha256.

## Not promoted, no mutation

- `git log -1 --format=%H` = 5912d360be286d4b9ba93a168ce16d0e59fcb0c8 = Bound HEAD.
- `git for-each-ref --format='%(objectname) %(refname)' refs/remotes` equals C:/temp/v67-run/baseline-remotes.txt.
- `git status --porcelain -- evidence generated` equals C:/temp/v67-run/baseline-evidence-generated.txt.
- Full `git status --porcelain` against baseline-porcelain.txt: the only new lines are
  `?? .planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-CHECKPOINT-BINDING-2.md` and
  `?? .planning/v6.7-RISKMVP-CONSUMPTION.json` (this record was written after that comparison).
