---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 03
subsystem: riskmvp fetch (RREC-01 fetch side) and the v6.7 real-record sweep
tags: [rrec-01, consumption-record, fetch-refusal, real-record-sweep]
requires:
  - 72-02 (C72-STORE 8694246ab8, C72-ENTRY e9be38e38e; the store's v6.7 record and marker names)
provides:
  - riskmvp_fetch.REPOSITORY_ROOT, V67_CONSUMPTION_RECORD_PATH, V67_CLOSE_MARKER_PATHS
  - riskmvp_fetch.FETCH_AUTHORIZATION_EXPIRED, FETCH_CONSUMPTION_RECORD_EXISTS, _consumption_problem
  - tests/test_v67_consumption_record.py v67_reach_problems / V67_RULES (five rules (a)-(e))
affects:
  - plan 72-09 (re-records shard counts; this plan adds 7 fetch nodes and 3 consumption-file nodes)
tech-stack:
  added: []
  patterns: [module-location repository root, fixture redirect of guard paths, rule tuple passed as a parameter for in-memory legs]
key-files:
  created:
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-03-SUMMARY.md
  modified:
    - src/hayes_verify/riskmvp_fetch.py
    - tests/test_riskmvp_fetch.py
    - tests/test_v67_consumption_record.py
decisions: []
metrics:
  completed: 2026-12-05
  tasks: 3
  files: 4
---

# Phase 72 Plan 03: RREC-01 fetch side and the v6.7 real-record sweep Summary

The fetch now refuses before any request with `FETCH_CONSUMPTION_RECORD_EXISTS` (exit 3) once
`.planning/v6.7-RISKMVP-CONSUMPTION.json` exists in the repository it ships in. It refuses with
`FETCH_AUTHORIZATION_EXPIRED` once either v6.7 milestone audit file exists, and that check runs
first. Before either exists it may be repeated freely. A new sweep with five rules, each shown
load-bearing in memory, keeps every other test file away from the real v6.7 record and markers.

## Commits

- C72-FETCH `14b05b2e26fc5900739df4be061a095860644059`: `feat(72-03): fetch refuses once the
  v6.7 consumption record or a close marker exists (RREC-01, D72-03, D72-04)`. Name-status:
  `M src/hayes_verify/riskmvp_fetch.py`, `M tests/test_riskmvp_fetch.py` (exactly two `M`).
- C72-SWEEP `9568606b534a14a24597bc1fba839667ae1b82a0`: `test(72-03): v6.7 real-record sweep
  with a load-bearing leg per rule and the path pins (RREC-01, D72-01)`. Name-status:
  `M tests/test_v67_consumption_record.py` (exactly one `M`).

## Decisions implemented (verbatim selections)

- D72-01 [Selected: "Repo path (Recommended)"]: the fetch derives `REPOSITORY_ROOT` from its own
  module location (`Path(__file__).resolve().parents[2]`, measured to be the repository root). A
  fresh store root therefore cannot bypass the check.
- D72-03 [Selected: "Until the run starts (Recommended)"]: the fetch may be repeated while no
  record exists (`test_the_fetch_may_be_repeated_while_no_record_exists`), and is refused once it
  does.
- D72-04 [Selected: "Yes, refuse after close (Recommended)"]: either close marker
  (`.planning/` or `.planning/milestones/` `v6.7-MILESTONE-AUDIT.md`) refuses, checked before the
  record.

## Pre-registered facts (Step 0, `SCRATCH/72-03-start.txt`)

All were confirmed unchanged at PLAN_BASE 4ad78b5847: `riskmvp_fetch.py` had 883 lines,
`REPOSITORY_ROOT` 0 occurrences, and imports `os` and `pathlib.Path`. `tests/test_riskmvp_fetch.py`
had 2162 lines and 47 collected nodes, and `_run` was its only `riskmvp_fetch.main` call. No test
outside that file calls `riskmvp_fetch.main`. The files naming the fetch module are
`test_v67_run_package.py`, `test_v66_run_package.py`, `test_demo1a_profile_boundaries.py`,
`test_v66_gate_records.py` and `suite_shards.json`. The PLAN sha256 matched `86013988...18f8`.

## What was built

**Fetch (`src/hayes_verify/riskmvp_fetch.py`):** `FETCH_AUTHORIZATION_EXPIRED` and
`FETCH_CONSUMPTION_RECORD_EXISTS` sit beside the other codes. The new constants are
`REPOSITORY_ROOT`, `V67_CONSUMPTION_RECORD_PATH` and `V67_CLOSE_MARKER_PATHS`.
`_consumption_problem()` reads the module globals at call time. It checks each marker with
`exists() or is_symlink()`, then the record, and its detail is `the v6.7 close marker exists:
<name>` or `the v6.7 consumption record exists: <name>`, naming the file and never the absolute
path. `main` calls it after the `arguments is None` usage return (a usage error is still exit 2)
and before `_output_problem(out)`; I confirmed the order by reading the function (lines 900 and
903). The module and `main` docstrings got one sentence each citing D72-03/D72-04. No new import.
The diff removes one line, the old one-line `main` docstring.

**Fetch tests (`tests/test_riskmvp_fetch.py`):** `recorded_fetch` now takes `tmp_path_factory`,
makes `home = tmp_path_factory.mktemp("v67guard")`, and points the two constants at
`home/record.json` and `(home/marker-a.md, home/marker-b.md)` with `monkeypatch.setattr`. It
stores them on `_Recorded` as `record_path` and `marker_paths`. New tests:
`test_fetch_refuses_when_the_v67_consumption_record_exists` (T-72-22/27: exit 3, the detail names
`record.json` only, no absolute spelling of the home or `tmp_path`, no request, no `--out`),
`test_fetch_refuses_after_the_v67_close[planning|archived]`,
`test_the_fetch_close_marker_is_checked_before_the_record`,
`test_the_fetch_may_be_repeated_while_no_record_exists` (two distinct outs, both exit 0, 12
requests), `test_the_fixture_redirects_the_v67_guard_paths` (functional: None, then the record
code, then None again, plus each marker's code), and
`test_the_fetch_consumption_refusal_is_load_bearing`. Every new `main` call goes through `_run`.

**Sweep (`tests/test_v67_consumption_record.py`):** the needles are built from fragments, and
`V67_REAL_PATH_ATTRIBUTES` holds three names, each built from two fragments. There are five rule
functions, `_rule_a` .. `_rule_e(tree_or_text, *, relative_name)`, and `V67_RULES` holds the five
`(id, fn)` pairs. `v67_reach_problems(sources, rules=V67_RULES)` skips only this file
(`SWEEP_HOME`). The rules are:
- (a) a string constant, or a `+`-folded string, holding the record or marker name (only the
  outermost fully folded node is reported);
- (b) an attribute read of the three fetch names on a name bound to the fetch module, on
  `<x>.riskmvp_fetch`, or by `from hayes_verify.riskmvp_fetch import`;
- (c) a call of `publish_v67_consumption_record`;
- (d) a call named `run`, `main`, `replay` or `publish_v67_consumption_record` with
  `repository_root=` bound to `REPO_ROOT` (as a name or an attribute);
- (e) unparseable source.

The source set is every `*.py` under `tests/` found by `Path.rglob`, cross-checked against
`git ls-files -z -- tests` (see Deviations). Tests: `test_no_test_writes_the_real_v67_record`,
`test_each_v67_sweep_rule_is_load_bearing` (one plant per rule plus six alternate spellings,
three clean shapes and the home exemption), and
`test_the_fetch_and_the_run_service_name_the_same_record_and_markers` (T-72-26).

## Agent picks (not rulings)

- The constant and code names (`REPOSITORY_ROOT`, `V67_CONSUMPTION_RECORD_PATH`,
  `V67_CLOSE_MARKER_PATHS`, `FETCH_AUTHORIZATION_EXPIRED`, `FETCH_CONSUMPTION_RECORD_EXISTS`,
  `_consumption_problem`): agent pick (not a ruling).
- The check sits after argument parsing (a usage error is still exit 2) and before `_output_problem`: agent pick (not a ruling).
- Refusal details name the file, never its absolute path: agent pick (not a ruling).
- The redirect's neutral temporary names (`v67guard`, `record.json`, `marker-a.md`, `marker-b.md`): agent pick (not a ruling).
- The sweep's five rules (a)-(e) and their exact AST shapes above: agent pick (not a ruling).
- The tracked-versus-rglob cross-check read as "every tracked test `.py` is found by the rglob"
  (see Deviations): agent pick (not a ruling).

## RED evidence

- `SCRATCH/72-03-red1.txt` (Task 1, fixture redirect and tests before GREEN): `7 failed, 47 passed
  in 4.38s`. Every failure is an AssertionError: `riskmvp_fetch.FETCH_AUTHORIZATION_EXPIRED is not
  defined` x3, `riskmvp_fetch.FETCH_CONSUMPTION_RECORD_EXISTS is not defined` x2,
  `riskmvp_fetch._consumption_problem is not defined` x2. ImportError/NameError/AttributeError grep: `0`.
- `SCRATCH/72-03-red2.txt` (Task 2, `V67_RULES = ()`): `2 failed, 17 passed in 3.60s`. Both are
  `AssertionError: ()` / `assert 0 == 5`. ImportError/NameError/AttributeError grep: `0`.
- Load-bearing legs (armed green, disarmed AssertionError, restored green, in memory):
  - `SCRATCH/72-03-fetch.txt`: `RED fetch_consumption_refusal AssertionError` (grep count `1`).
    The file's pre-existing legs print their own `RED` lines too, so the new leg's line is the
    only new one.
  - `SCRATCH/72-03-sweep.txt` (grep count `5`): `RED v67_rule_a AssertionError`, `RED v67_rule_b
    AssertionError`, `RED v67_rule_c AssertionError`, `RED v67_rule_d AssertionError`, `RED
    v67_rule_e AssertionError`.

## Summary lines (verbatim)

Task 1:
- `72-03-fetch.txt` `tests/test_riskmvp_fetch.py` (`-s`): `54 passed in 3.83s`
- lint: `ruff check` on the two files `All checks passed!`; `tests/test_lint_line_length_regression.py` `8 passed in 2.88s`
- acceptance greps: `grep -cE "v6\.7-RISKMVP|v6\.7-MILESTONE|as monkeypatch" tests/test_riskmvp_fetch.py` = `0`;
  `_consumption_problem()` at line 900 precedes `_output_problem(out)` at line 903 inside `main`

Task 2:
- `72-03-sweep.txt` `tests/test_v67_consumption_record.py` (`-s`): `20 passed in 9.42s`. The real tree,
  including the 13 untracked Wave 2D test files, has no offender.
- `72-03-v41.txt` `tests/test_demo1b_consumption_record.py` (whole file): `25 passed in 47.01s`
- lint: `ruff check` `All checks passed!`; line-length regression `8 passed in 2.85s`
- acceptance grep: `grep -cE "demo1b_run|sys\.modules|as monkeypatch|CONSUMPTION\.json|AUDIT\.md"` = `0`

Task 3 (after both commits, one pytest at a time, `-q -rA -p tests.aa4_suite_netblock`):
- v1 fetch + v67 consumption + demo1b consumption: `99 passed in 58.62s`
- v2 v67 run package, v66 run package, v66 gate records, demo1a profile boundaries: `77 passed in 6.22s`
- v3 run-service command + crash matrix: `717 passed in 283.79s (0:04:43)`
- v4 line-length regression, credential sweep, shard partition: `48 passed in 13.84s`
- `^(FAILED|ERROR) ` count in each of v1-v4: `0`
- Dispatch check: `PROBLEMS 0` (PLANS 25); `--self-test`: `SELF-TEST 70/70`
- `find .planning -name "v6.7-*CONSUMPTION*"`: no output. Porcelain before this SUMMARY: `266` (= PORC0).

## Collect counts (`--collect-only -q`)

| File | Before (PLAN_BASE 4ad78b5847) | After (C72-SWEEP) |
|------|-------------------------------|-------------------|
| tests/test_riskmvp_fetch.py | 47 | 54 |
| tests/test_v67_consumption_record.py | 17 (as 72-02 left it) | 20 |

`suite_shards.json` is not in this plan and was not edited; plan 72-09 re-records the counts.

## Plan-named outcome changes

None. No existing test in the Task 3 set changed outcome.

## Deviations from Plan

**1. [Rule 3 - Blocking] The RED fixture used `raising=False`, and GREEN restored the default.**
`monkeypatch.setattr` on the two constants before they existed would have raised AttributeError
in every fetch test at setup. The plan forbids AttributeError as RED evidence. For the RED run
only, the fixture passed `raising=False`. In the GREEN edit, before the 72-03-fetch.txt run, it
went back to the default (raising) form, so a renamed constant now fails loudly. The functional
`test_the_fixture_redirects_the_v67_guard_paths` covers the same case.

**2. [Interpretation] The tracked-versus-rglob cross-check is a subset check.** The plan says
the rglob set is "cross-checked against `git ls-files tests` for tracked `.py` files (the two must
agree, else a named failure)". This protected worktree has 13 untracked Wave 2D test `.py` files
(e.g. `tests/test_evaluator_registry.py`), so strict equality would fail on the working tree, not
on the code. The test asserts instead that every tracked test `.py` is found by the rglob (a
named failure lists any that are missing), and that the listing is not empty. It then sweeps the
full rglob set, untracked files included; the sweep found no offender. This is an agent pick, not
a ruling. If the developer wants strict equality, it would fail by construction in this tree.

**3. [Addition] Extra assertions with no outcome change.** The load-bearing sweep test also
checks six alternate spellings: the marker needle, a bare-constant record needle, an
`import ... as` fetch binding, a `from riskmvp_fetch import` of a path constant, a bare publish
call, and `REPO_ROOT` as an attribute. It also checks three clean shapes and confirms the home
file is skipped. The pins test also asserts `riskmvp_fetch.REPOSITORY_ROOT == REPO_ROOT`.

**4. [Note] 72-VALIDATION.md lists the fetch refusal as `tests/test_v67_consumption_record.py -k
fetch_refuses`.** The plan places it in `tests/test_riskmvp_fetch.py`, and I followed the plan.
The validation map was not edited, because it is outside this plan's paths.

`ruff format --check` flags pre-existing lines in all three files, plus two of the new sweep's
implicitly concatenated plant strings. The plan requires `ruff check` only, which is clean, so
nothing was reformatted.

## Threat surface

The new surface is two read-only existence checks under the repository's `.planning/`. They are
in the plan's threat model (T-72-22..28), and every mitigating test it names exists and passed.

## Self-Check: PASSED

- FOUND: src/hayes_verify/riskmvp_fetch.py (`def _consumption_problem(`), tests/test_riskmvp_fetch.py
  (`def test_fetch_refuses_when_the_v67_consumption_record_exists(`),
  tests/test_v67_consumption_record.py (`def test_no_test_writes_the_real_v67_record(`)
- FOUND: 14b05b2e26 (C72-FETCH), 9568606b53 (C72-SWEEP) in `git log`
