---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
plan: 02
subsystem: demo1b one-run entry command
tags: [ONERUN-03, ONERUN-04, D31-03, D31-04, Q6, WR-01, P30-H13]
requires: [31-01 demo1b_run consumption record and started points, Phase 30 run_live_assessment]
provides:
  - src/hayes_verify/demo1b_run.py main() and the __main__ guard (the prepared no-argument command)
  - build_run_inputs / assess (the run's eight pinned inputs, the only route to run_live_assessment)
  - tests/test_demo1b_run.py (31 collected) with the redirected_run_paths fixture and _preflight_corpus()
affects: [31-03 (preflight uses redirected_run_paths.use_corpus and _preflight_corpus), 31-04, 31-06]
tech-stack:
  added: []
  patterns: [one environ read inside main, one print call (_emit), AST route/structure tests]
key-files:
  created:
    - tests/test_demo1b_run.py
  modified:
    - src/hayes_verify/demo1b_run.py
    - tests/test_demo1b_phase30_governance.py
    - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md
decisions:
  - "All report and refusal lines go through one print call (_emit), so the carve-out admits exactly one print"
  - "Step 3 also refuses a dangling symlink at the run directory (exists() or is_symlink()), mirroring the record check"
  - "The report prints a redirected path repo-relative when pytest's in-repo basetemp puts it inside the repository, per the plan's own path rule"
metrics:
  duration: "about 27 min of edits and runs (16:44Z to 17:11Z), plus the backgrounded DEMO-0 set"
  completed: 2026-09-30
  tasks: 2
  files: 4
---

# Phase 31 Plan 02: The no-argument run command Summary

`demo1b_run.py` is now the prepared command. `./.venv/Scripts/python.exe -m hayes_verify.demo1b_run`
takes no arguments and has no mode. The target contract, repository id, profile route, Q6
acquisition paths, run directory and EMS root are all pinned in code. The token is read once, inside
`main`, from `demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME`. Six local refusals (expired,
consumed, unruled started point, run directory present, no credential, changed contract or refused
profile) all happen before any record or request. The record is written only at the ruled started
point, and it stays whatever the run then returns. The command prints exactly four lines: the exit
code, the package path, the package sha256 and the consumption record path. `STARTED_POINT` is still
`None`.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `c055369432` feat(31-02): pin the run inputs -- frozen contract, real repository id, Q6 acquisition paths | demo1b_run.py, test_demo1b_run.py (new), test_demo1b_phase30_governance.py, 31-RED-OBSERVATIONS.md |
| 2 | `460ce8c491` feat(31-02): add main -- the one credential read, pre-consumption refusals and the report | the same four files |

## Pre-registered figures against measured values

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| `tests/test_demo1b_run.py` collected after Task 1 | 7 | 7 (`7 tests collected`) |
| `tests/test_demo1b_run.py` collected after Task 2 | 31 | 31 (`31 tests collected`) |
| Parametrize ids of `test_no_exit_path_prints_or_writes_the_token` | the nine named | the nine named, in order |
| `tests/test_demo1b_consumption_record.py` | 15 passed | 15, inside the verify runs (rule (c) now sees real `main` calls) |
| `_environment_or_log_problems(demo1b_run.py)` after Task 1 | `["disallowed import: 'os'"]` | `["disallowed import: 'os'"]` |
| The same after Task 2 | one environ, one os, one print per `print` call | `["disallowed attribute: 'environ'", "disallowed call: 'print'", "disallowed import: 'os'"]` (one `print` call) |
| `grep -c` of the five Task 1 defs | 5 | 5 |
| SEC-23-01 one-liner | `44 9` | `44 9` (after each task) |
| `grep -c "^import argparse\|^from argparse\|sys\.argv"` | 0 | 0 |
| `grep -c "^STARTED_POINT: Final\[str \| None\] = None$"` | 1 | 1 |
| Test-helper pin, `tests/test_demo1b_run.py` | Task 1 `frozenset()`; Task 2 `frozenset({"demo1b_recorded_github"})` | the same |
| Import row, `hayes` part after Task 2 | gains `CREDENTIAL_ENV_VAR_NAME`, `make_fetch` | `demo1a_git_reader {resolve_head_commit}`, `demo1a_profile_approval_gate {ProfileApprovalRefusedError, load_approved_profile}`, `demo1b_evidence_acquisition {run_live_assessment}`, `demo1b_github_transport {CREDENTIAL_ENV_VAR_NAME, REPOSITORY_HOST, REPOSITORY_OWNER, REPOSITORY_NAME, make_fetch}`, `demo1b_live_target_resolution {LiveTargetRegistration}`; plain adds `hashlib`, from adds `datetime` |
| P31-H9 commands (each task end) | EXIT=0 x3; only the two permitted test files | EXIT=0 x3; `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_phase30_governance.py` |
| `git show --name-status --format= HEAD` | the four task files | the four task files (both commits) |
| Porcelain after each commit | 265 | 265, 265 |
| `git status --porcelain --untracked-files=all -- evidence \| wc -l` | 0 | 0 |

**Plan inconsistency, flagged and not acted on.** The plan's `<verification>` block says
`tests/test_demo1b_run.py` "reads 30 passed". Task 2's action ("Collected total: 31"), its
acceptance criteria and the `must_haves` artifact all say 31, and the named behaviors add up to 31
(7 + 15 + 9 ids). The measured figure is 31. I treated 30 as a typo in the verification line and not
as a pre-registered count.

## The carve-out tuple as landed

```python
_SANCTIONED_DEMO1B_ENVIRONMENT_READERS = {
    "src/hayes_verify/demo1b_run.py": (
        "disallowed attribute: 'environ'",
        "disallowed call: 'print'",
        "disallowed import: 'os'",
    ),
}
```

## Summary lines (verbatim)

- Task 1 opener, before implementation: `5 failed, 2 passed in 0.36s`. All five were `AttributeError`, so this only opens the ledger.
- Task 1 file alone: `7 passed in 0.68s`
- Task 1 verify: `62 passed in 6.75s`
- Task 1 whole-source sweeps: `117 passed in 9.57s`
- Task 2 first verify: `1 failed, 85 passed in 42.89s` (the print test's own path expectation; see Deviations 1)
- Task 2 verify (backgrounded): `86 passed in 48.59s`
- Task 2 sweeps plus every `tests/test_demo1b_*.py` (backgrounded): `512 passed in 294.74s (0:04:54)`
- `tests/test_demo0_*.py` (Phase 15 token-collision check, backgrounded): `1119 passed in 1969.94s (0:32:49)` (the same count as 31-01)
- `ruff check` on each edited `.py` file: `All checks passed!`

## RED evidence

`31-RED-OBSERVATIONS.md` holds all 19 per-check REDs: 6 under `## 31-02 Task 1 -- the pinned run
inputs` and 13 under `## 31-02 Task 2 -- main`. Each check was disarmed by one anchored swap, the
named test failed, the swap was reversed by hand, and `cmp` against the scratch copy printed
nothing.

- **Task 1.** The six checks are the contract sha pin, the acquisition paths (the old two-path
  tuple fails the mirror test on the tuple comparison), the repository id set to 999999999, the
  registry's id, the eight-key composition with `ems_repository_root` dropped, and `assess`'s
  single reference. Each failed on a specific assertion.
- **Task 2.** The checks are:
  - the refusal branches at steps 1, 2, 3, 4, 6 (both the contract bytes check and `main`'s branch)
    and 7;
  - the started-point dispatch swap, which fails both dispatch tests;
  - the report's `(written)`;
  - the carve-out's `environ` entry;
  - the token sweep;
  - two extra checks beyond the named list: a second `environ` read, and a `main(argv)` parameter.

  Twelve of these failed on specific assertions. The exception is the step-6 `main`-branch disarm:
  there the `RunInputRefusedError` escapes `main`, which is an uncaught domain exception, not an
  assertion failure. The ledger discloses this, and the contract bytes check's disarm is the
  assertion-failure RED for the same refusal.

None of the 19 REDs is an ImportError, NameError or collection error.

## Deviations from Plan

1. **[Rule 1 - test bug] The print test's expected paths.** The plan expected a redirected test
   path to print as absolute POSIX. But `pyproject.toml` sets `--basetemp=.pytest-temp`, which is
   inside the repository and gitignored, so `tmp_path` sits inside the repo, and the module's rule
   (repo-relative inside the repo, absolute otherwise) prints it repo-relative. I changed the test,
   not the module: it now applies the same rule through a `_displayed` helper. This was found in the
   first verify run and fixed before the commit. No existing assertion was affected.
2. **[Rule 2] Step 3 also refuses a symlink.** Step 3 is `RUN_DIRECTORY.exists() or
   RUN_DIRECTORY.is_symlink()`, where the plan has only `.exists()`. A dangling symlink would pass
   `exists()` and `run_live_assessment`'s own availability check. This mirrors 31-01's record check.
3. **One `print` call.** The report and refusal lines are printed through a single helper, `_emit`.
   The carve-out therefore holds exactly one `"disallowed call: 'print'"`, which the plan allows
   ("one per `print` call").
4. **Stronger consumed-authorization test.** It has a second half: step 1 is stubbed out, so the
   planted record is met at step 7 by the `os.link` backstop. The result is still exit 21, no
   request, and the planted bytes unchanged. This is what gives step 7's refusal branch a RED. The
   expired and consumed tests use the `AT_FIRST_REQUEST` point, so that disarming step 1 is actually
   observable (at `BEFORE_ANY_REQUEST`, step 7 would refuse in its place). These add assertions
   only; the test count is unchanged.
5. **`use_corpus(corpus, *, overrides=None)`.** The fixture method takes an optional `overrides`
   keyword, which the 404 test uses. `use_corpus(corpus)` still works as the plan names it.
6. **Two RED checks beyond the named list** (the single `environ` read and no arguments), plus the
   disclosed exception-form RED for step 6's `main` branch.

## Observations for review (no action taken)

- `build_run_inputs` converts `ProfileApprovalRefusedError`, `OSError` and `ValueError`, as the plan
  names. `demo1a_git_reader.GitReadError` (a `RuntimeError`) from `resolve_head_commit` is not in
  that list. If it were raised, it would propagate out of `main` at step 6. That is before any
  record at both started points, and before any request, so nothing is consumed, but it is an
  unclassified exit and not exit 25.
- `STARTED_POINT` is still `None`, so the real command refuses with exit 22 until 31-06 applies the
  developer's ruling.

## Known Stubs

`STARTED_POINT = None` is intentional. The go/no-go ruling sets it (31-06 Task 1). The preflight
test of D31-05 (exit 0 with 21 UNSUPPORTED) is 31-03's.

## Threat Flags

None beyond the plan's register. The new surface is the one environment read and the stdout report,
and both are exactly what T-31-11 and T-31-12 cover, with their named tests green. No network
endpoint, file write or schema change was added. The only filesystem writes are still the 31-01
record publish and the run's own package writer, under `RUN_DIRECTORY`.

## Self-Check: PASSED

- FOUND: src/hayes_verify/demo1b_run.py, tests/test_demo1b_run.py,
  tests/test_demo1b_phase30_governance.py, 31-RED-OBSERVATIONS.md
- FOUND commits: c055369432, 460ce8c491
- The real `.planning/v4.1-DEMO1B-CONSUMPTION.json`, `.planning/v4.1-MILESTONE-AUDIT.md` and
  `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698` do not exist, and nothing is under `evidence/`.
- No agent ran the command, set or named a real credential, or opened a network connection. Every
  `main` call was in a test under `redirected_run_paths`, with the synthetic token and the netblock
  plugin.
- The three tracking files are unchanged, and no gsd-sdk tracking helper was called.
