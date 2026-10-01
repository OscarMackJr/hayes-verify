---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
plan: 06
subsystem: governance
tags: [demo1b, one-run, consumption-record, ONERUN-03, ONERUN-04]
requires: ["31-05"]
provides: ["the committed consumption record of the developer's one authorized DEMO-1B run", "the post-run inspection"]
key-files:
  created:
    - .planning/v4.1-DEMO1B-CONSUMPTION.json
  modified:
    - src/hayes_verify/demo1b_run.py
    - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md
completed: 2026-10-01
---

# Phase 31 Plan 06: the one ruled line, the developer's run, the record (ONERUN-04, ONERUN-03) -- Summary

The developer started the one authorized DEMO-1B run on 2026-10-01. It reported exit 0. The
consumption record it wrote is committed alone, and exactly one sealed package exists under
`evidence/demo1a_runs/`, gitignored and untracked. The one-run authorization is consumed. All
three tasks were performed by the orchestrator in the main session; no executor subagent was used.

## The ruled selections

Read from `31-CHECKPOINT-GO-NO-GO-GATE.md` at R = `7e0c5e413e7c4ef4ac3e904ef98ee98348c2ec0f`, not
re-ruled:

- GO_NO_GO: "Go"
- STARTED: "Before any request"
- ID_LOOKUP: "Within amendment"

## Task 1 -- the one ruled line

Committed at `016d0e73d8e6e69054dd2dc7c1e4c0b89b0d2e54` (`src/hayes_verify/demo1b_run.py` and the
ledger). `git diff --numstat HEAD~1 HEAD -- src/hayes_verify/demo1b_run.py` at that commit printed
`1	1	src/hayes_verify/demo1b_run.py`:

```
-STARTED_POINT: Final[str | None] = None
+STARTED_POINT: Final[str | None] = STARTED_BEFORE_ANY_REQUEST
```

The gate file went from `1 failed, 18 passed` (`test_the_started_point_is_the_ruled_value`) to
`19 passed`. `tests/test_demo1b_run.py` read `132 passed`, `tests/test_demo1b_consumption_record.py`
`23 passed`, and `tests/test_lint_line_length_regression.py` `8 passed`.

## Task 2 -- Checkpoint Status

**Performed by the developer.** The developer ran
`./.venv/Scripts/python.exe -m hayes_verify.demo1b_run` with the `!` prefix in the main session on
2026-10-01. No agent ran the command, read or set the credential, or opened a connection. The
developer's output, verbatim (stderr was empty):

```
exit_code: 0
package: evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json
package_sha256: 7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e
consumption_record: .planning/v4.1-DEMO1B-CONSUMPTION.json (written)
```

The record parsed as JSON and the token one-liner over it printed `0` before it was staged. It was
committed alone, by hand, at `a0117dfbeb998b9ab98c88c49b53ba5a0414d120`;
`git show --name-status --format= HEAD` listed exactly `A	.planning/v4.1-DEMO1B-CONSUMPTION.json`.
The record reads `started_at_utc` `2026-10-01T22:22:30Z` and `started_point` `BEFORE_ANY_REQUEST`.

## Task 3 -- post-run inspection

Committed alone at `cbf667decb4213ec8cbfc9445e6faa6a231bc2e1` (the ledger, 79 added / 0 removed).
File inspection only: no network, no run, no replay, no write under `evidence/`.

1. Record: the verify one-liner printed
   `('DEMO1B_ONE_RUN_AUTHORIZATION_CONSUMPTION', 1147623580, '42aa362c76980a934fbaa470e603b48c7ef4b0b7', True, True, 'evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698', 'e92a5c7ad69653a36d3b977fa19e79033edbba5c')`,
   `EXIT=0`.
2. One package: `1`; `demo1b-riskmvp-42aa362c7698`; `EXIT=0`; sha256
   `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`, equal to the developer's
   printed digest.
3. Sealed and schema-valid:
   `DEMO1B_LIVE_ASSESSMENT_PACKAGE [] {'AUTHORITY_GAP': 0, 'FAIL': 0, 'HUMAN_REVIEW_REQUIRED': 0, 'NOT_APPLICABLE': 0, 'PASS': 0, 'UNSUPPORTED': 21} NO_CONTROL_RESOLVED`.
   Recorded, not judged.
4. Gitignored, untracked, unpromoted: `EXIT=0`, `0`, `0`.
5. No token across 26 files (the record, `package.json`, 12 retained responses as `.json` and
   `.body`): `0`.
6. Ruled paths with an evidence record: `README.md True`, `SECURITY.md False`, `CODEOWNERS False`,
   `.github/workflows/ci.yml True`. Recorded, not judged.
7. With the real record present: `23 passed` and `19 passed`.

Porcelain read `265` after every commit.

## Deviations

- All three tasks were performed by the orchestrator, not an executor. Task 1 was done at the
  developer's instruction "go ahead with 31-06" (ledger § 31-06 Task 1).
- Counts: the run and consumption-record test files read 132 and 23 against the plan's 43 and 15,
  because review rounds 1-4 added tests. Disclosed in § 31-05 Task 1 as well.
- The ledger carries a `## 31-06 Task 2 -- the developer's run` section the plan did not name, so
  the verbatim output sits beside the inspection.

## Open for the developer (observed, not decided)

- The package has five evidence records, and the fifth, `EV-1003`, is
  `.github/workflows/deploy.yml`: a workflow file the platform provider read
  (`LIVE_GITHUB_WORKFLOW_BLOB_READ`), which is not one of the four ruled acquisition paths. The
  preflight table has no such row because the synthetic corpus holds one workflow file.
- `SECURITY.md` and `CODEOWNERS` have no evidence record. That is the expected shape for a file the
  tree does not list; the inspection did not open the retained tree listing to confirm absence.
- The run made 12 retained requests. The preflight table's rows read 13, 12, 12, 12, 11 and 8 GETs
  for its synthetic cases; none of them is this case (two ruled files without a record, two
  workflow files). Not reconciled here.

## Threat Flags

None new. T-31-48..54 each ran its named check in this plan (ledger § 31-06 Task 1..3). T-31-55 and
T-31-56 stay accepted: the developer's `!` line carried no token, and the run did not fail.

## Self-Check: PASSED

- `016d0e73d8` lists exactly `src/hayes_verify/demo1b_run.py` and `31-RED-OBSERVATIONS.md`.
- `a0117dfbeb` lists exactly `A .planning/v4.1-DEMO1B-CONSUMPTION.json`.
- `cbf667decb` lists exactly `M 31-RED-OBSERVATIONS.md`, with 0 deleted lines.
- `git ls-files evidence | wc -l` prints `0`.
