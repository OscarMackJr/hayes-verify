---
phase: 74-the-one-run-records-developer-run-consumption-and-outcome
plan: 01
subsystem: run-preparation
tags: [v6.7, riskmvp, run-prep, detached-launch, pwsh, git-bash, preflight]

requires:
  - phase: 73-gates-amendment-owner-approval-wording-append-go-no-go
    provides: appended v6.7 amendment, owner approval, Go (RGATE-03)
  - phase: 70-72
    provides: docs/v67_run_package templates, run_service_store v67 record helpers, fixture tests
provides:
  - C:/temp/v67-run/{retained-parent,store,inputs} outside the repository, inputs holding byte copies of the two drafts
  - C:/temp/v67-run/preflight_check.py staged readiness check (prep, pre-fetch, pre-run)
  - C:/temp/v67-run/launch/fetch_wrap.ps1 and run_wrap.ps1 detached PowerShell 7 wrappers
  - 74-PREP.md with both shell forms of the fetch and run lines, probes, digests and preflight results
affects: [74-02 sitting, 74-03 records]

tech-stack:
  added: []
  patterns:
    - "Detached launch: the `!` line returns `launched` at once; the wrapper appends header, combined output and exit_code=<n> to a log outside the repository"
    - "Exit code from the process itself: bash $? with no pipe; PowerShell $LASTEXITCODE right after cmd.exe /d /c"

key-files:
  created:
    - .planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-PREP.md
    - C:/temp/v67-run/preflight_check.py (outside the repository, not committed)
    - C:/temp/v67-run/launch/fetch_wrap.ps1 (outside the repository, not committed)
    - C:/temp/v67-run/launch/run_wrap.ps1 (outside the repository, not committed)
  modified: []

key-decisions:
  - "Developer ruling 2026-12-06 (orchestrator's own AskUserQuestion), verbatim: \"Add the flag, resume (agent rec.)\" -- the fixture preflight runs with -p tests.aa4_suite_netblock"
  - "Any later Phase 74 run of tests/test_riskmvp_fetch.py uses -p tests.aa4_suite_netblock"

patterns-established:
  - "Netblock plugin required: tests/test_riskmvp_fetch.py asserts the opt-in netblock is installed; run it with -p tests.aa4_suite_netblock"

requirements-completed: []

duration: 7min
completed: 2026-12-06
---

# Phase 74 Plan 01: Prep for the one v6.7 run -- Summary

**Three run directories outside the repository, byte-identical input copies, a staged readiness check, and the fetch and run `!` lines in Git Bash and PowerShell 7 forms. Every form launches the Python process detached and writes its own exit code to a log. Only the window, `--now` and `--hayes-commit` are left unbound.**

`requirements-completed` is left empty on purpose. RRUN-01 is met only when the developer runs the
commands in 74-02. The orchestrator ticks requirements by hand.

## Performance

- **Duration:** about 7 min of wall clock, measured from the start stamp to the end stamp. This
  includes the stop and the ruling. Both stamps are recorded below.
- **Started:** 2026-12-06T20:21:59Z
- **Completed:** 2026-12-06T20:29:04Z
- **Tasks:** 2 of 2
- **Files created:**
  - 1 in the repository (74-PREP.md).
  - Outside the repository: 3 prepared files, 2 input copies and 2 pytest logs. One of the logs is
    the failed first run, copied before the second run overwrote it.

## Accomplishments

- `C:/temp/v67-run/retained-parent`, `C:/temp/v67-run/store` and `C:/temp/v67-run/inputs` exist as
  plain directories. The retained parent and the store are empty, disjoint from each other and
  outside the repository.
- The two input copies are byte-identical to their drafts, so each pair has one sha256:
  - request: `86b47ad948394e498da2102b6bb1739f145e0857f4957ebef9c0a6607b3909db`
  - authorization: `832b647eed0d639143f432156aeeddeeacc3febb5e3af233467b28a73160e676`
- `preflight_check.py --stage prep` prints `PREFLIGHT OK stage=prep`. The negative control
  `--stage pre-fetch` fails with exit 1 because the window keys are not yet bound.
- Both shell forms of both lines parse:
  - `bash -n` exit 0 on all four scratch files;
  - the PowerShell parser reports 0 errors for both wrappers and both lines.
- Fixture preflight, run with the netblock plugin as the developer ruled: `115 passed in 20.84s`,
  `pytest_exit=0`.

## Digests of the three prepared files

These are unchanged from the executor's stop report, re-hashed after the resume:

| File | sha256 |
|------|--------|
| `C:/temp/v67-run/preflight_check.py` | `47321e1462ec709b63c6e73329b3a50cec058fc4217baf02a296ac193b4898cd` |
| `C:/temp/v67-run/launch/fetch_wrap.ps1` | `d0243c25760324bebcdfa687fa3e976772ae154b715c40ed2ff5d68a74c42381` |
| `C:/temp/v67-run/launch/run_wrap.ps1` | `1724955a67cc165465bb46f9eed2355e0b6dc2969a05a9a1727acd1af8e9c7d1` |

Each digest is in 74-PREP.md. Each file's full text is a substring of 74-PREP.md; this was checked
with the venv Python after normalising CRLF to LF, and every check printed True.

## Task Commits

1. **Task 1: directories, copies, staged readiness check.** No repository commit; all output is
   outside the repository, by plan.
2. **Task 2: both shell forms, wrappers, prep record.** `9a48f868e3`,
   `docs(74-01): prep record -- directories, copies, both shell forms of the two lines`.
   `git show --name-status --format= HEAD` printed exactly one line, `A` with the 74-PREP.md path.

The SUMMARY commit follows this file. It is committed alone.

## Acceptance results (Task 2)

| Check | Result |
|-------|--------|
| Git Bash line count: `grep -cF` of `nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- ` | 2 |
| `grep -cF 'echo "exit_code=$?" >> C:/temp/v67-run/inputs/'` | 2 |
| PowerShell line count: `grep -cF` of `-File','C:/temp/v67-run/launch/` | 2 |
| `grep -c '^\$rc = \$LASTEXITCODE$'`, each wrapper | 1 and 1 |
| `grep -cE '\$env:|getenv|os\.environ'`, each wrapper | 0 and 0 |
| `NOW_BOUND_AT_SITTING` / `HAYES_COMMIT_BOUND_AT_SITTING` line counts | 3 / 3 |
| token-prefix grep `gh[posu]_|github[_]pat[_]` over 74-PREP.md | 0 |
| Wrapper and preflight digests and texts present in 74-PREP.md | all True |
| `git diff --quiet -- .gitignore` | exit 0 |
| `preflight_check.py --stage prep` after the pytest runs and after the commit | `PREFLIGHT OK stage=prep` |

## D74-06 sweep before the 74-PREP.md commit

- `tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` gave `1 passed in 0.12s`,
  exit 0. It reads only its 13 fixed Phase-1 files.
- `git grep --cached -c -E '^' -- <74-PREP.md>` printed the path with `:541`, so the sweep was not
  vacuous.
- `git grep --cached -nE 'gh[posu]_|github[_]pat[_]' -- <74-PREP.md>` printed no lines and
  `sweep_exit=1`.

## Porcelain counts (`git status --porcelain | wc -l`)

- B0 = 266 at plan start.
- 266 after Task 1.
- 266 after both pytest runs.
- 266 after the 74-PREP.md commit.
- The count after the SUMMARY commit is reported in the executor's final message.

## Files Created/Modified

- `.planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-PREP.md`: the
  prep record, sections (a) to (o).
- `C:/temp/v67-run/preflight_check.py`: the staged readiness check. It starts neither command and
  reads no environment variable.
- `C:/temp/v67-run/launch/fetch_wrap.ps1` and `run_wrap.ps1`: the detached PowerShell 7 wrappers.
  They were never run.
- `C:/temp/v67-run/inputs/RUN_REQUEST.json` and `RUN_AUTHORIZATION.json`: byte copies of the drafts.
- `C:/temp/v67-run/preflight-pytest.txt`: the green second fixture run.
- `C:/temp/v67-run/preflight-pytest-run1-no-netblock.txt`: the failed first fixture run, kept.

## Decisions Made

- Developer ruling, quoted verbatim below under Deviations: the fixture preflight runs with
  `-p tests.aa4_suite_netblock`.
- The pre-fetch negative-control output also lists the `*_not_a_z_instant` reasons alongside the
  window-key reason. This is acceptable: the criterion is at least one FAIL line naming the window
  keys, plus exit 1.

## Deviations from Plan

### Ruled deviation: the fixture preflight command lacked the netblock plugin

- **Found during:** Task 2, fixture preflight.
- **First run, the plan's command exactly:**
  - Result: `2 failed, 113 passed in 32.54s`, `pytest_exit=1`.
  - Failing node ids:
    - `tests/test_riskmvp_fetch.py::test_no_phase_68_test_opens_a_socket` (assertion at :832)
    - `tests/test_riskmvp_fetch.py::test_a_real_shaped_redirect_through_the_fetch_opener_is_never_followed`
      (assertion at :1689)
- **Cause:**
  - Both tests first assert `getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True`.
  - That flag is set only when the opt-in plugin is loaded with `-p tests.aa4_suite_netblock`
    (`tests/aa4_suite_netblock.py:25-31`).
  - The plan's command omitted the plugin. This is a defect in the plan's command, not a product
    regression.
  - The executor stopped as the plan requires and edited no test.
  - The first log is kept at `C:/temp/v67-run/preflight-pytest-run1-no-netblock.txt`.
- **Ruling:** The developer ruled, in the orchestrator's own AskUserQuestion on 2026-12-06.
  Selected (verbatim): "Add the flag, resume (agent rec.)". The option text: amend the 74-01 Task 2
  pytest command to add `-p tests.aa4_suite_netblock`, re-run it into
  C:/temp/v67-run/preflight-pytest.txt, and resume Task 2 (74-PREP.md, sweep, commit).
- **Second run, as ruled:** `115 passed in 20.84s`, `pytest_exit=0`.
- **Diagnostic run before the ruling:** during the stop, the executor ran the same plugin command
  once into the session scratchpad, to confirm the diagnosis (`115 passed in 19.14s`). It was not
  used as the plan's result.
- **Going forward:** 74-PREP.md section (n) records that any later Phase 74 run of
  `tests/test_riskmvp_fetch.py` uses `-p tests.aa4_suite_netblock`.

**Total deviations:** 1, ruled by the developer. No auto-fixes.

## Hard limits, stated back (all kept)

- I never started `hayes_verify.riskmvp_fetch` or `hayes_verify.run_service_entry` in any form: no
  `-m`, no `--help`, no import in any script written. Only `hayes_verify.run_service_store` is
  imported, by preflight_check.py.
- I never ran fetch_wrap.ps1, run_wrap.ps1, any prepared line or any probe. They were only written,
  hashed and parsed.
- I never read, printed, echoed, tested or listed `HAYES_FETCH_GITHUB_TOKEN` or any other
  environment variable.
- The interpreter was always `./.venv/Scripts/python.exe`.
- I ran no `git clean`, `git reset`, `git stash` or `git checkout --`. I deleted nothing under
  C:/temp/v67-run.
- I did not edit `.gitignore`, STATE.md or ROADMAP.md, and called no gsd-sdk tracking helper.
- I did not write the literal token prefixes. The sweep is named only by the pattern
  `gh[posu]_|github[_]pat[_]`.

## Issues Encountered

The failed first fixture run; see Deviations.

## User Setup Required

At the 74-02 sitting, the developer reviews 74-PREP.md, runs the probes, and confirms the window,
`--now` and `--hayes-commit`. The credential stays in the developer's own environment.

## Next Phase Readiness

74-02 can begin from 74-PREP.md. Before running preflight_check.py, it re-checks that file's digest.
Any rerun of `tests/test_riskmvp_fetch.py` must use `-p tests.aa4_suite_netblock`.

## Self-Check: PASSED

- 74-PREP.md exists and is committed at `9a48f868e3`.
- The three prepared files exist, with the digests above.
- C:/temp/v67-run/retained-parent and C:/temp/v67-run/store are empty.

---
*Phase: 74-the-one-run-records-developer-run-consumption-and-outcome*
*Completed: 2026-12-06*
