---
phase: 43-terminal-records-the-run-entry
plan: 07
subsystem: run-service-entry
tags: [gap-closure, CR43-01, CR43-04, R43-15, R43-16, D43-16, R43-03]
gap_closure: true
requires: [43-06]
provides:
  - "_PATH_FLAGS and _paths_absolute: the -m command refuses an empty or non-absolute path flag at exit 35"
  - "_manifest_is_object: a non-object JSON fixture manifest is exit 35 before a run"
  - "location gate extended to absolute/resolve/realpath/abspath with the eight measured reads pinned"
affects: [src/hayes_verify/run_service_entry.py]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_command.py
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_entry.py
    - tests/suite_estimates.json
decisions:
  - "Docstring sentences were added as new lines (module command paragraph end, main docstring end) rather than reflowed into existing lines, so the src diff removes 0 lines"
  - "The E5 matrix row is written in the file's multi-line tuple style; the one-line spelling in the plan is 108 columns"
metrics:
  duration: "~11 min (08:56-09:07 local)"
  completed: 2026-10-22
  tasks: 3
  files: 5
---

# Phase 43 Plan 07: relative command paths and non-object fixture manifests refused at exit 35 Summary

The `-m` command now refuses any of its five path flags that is empty or not absolute
(`Path.is_absolute()`), with exit 35 and nothing read or written. A fixture manifest that parses as
JSON but is not an object is now exit 35 before a run, the same as an absent manifest. The location
gate now sees the four path-resolving calls. Each fix has an in-memory disarm leg that brings back
the old defect.

## Rulings as read (verbatim, from 43-RULINGS-REVIEW.md)

- R43-15, header "CR43-01", **Selection:** "Refuse non-absolute (Recommended)". Option text: "In
  `main`, after parsing: any of `--request`, `--authorization`, `--fixture-dir`, `--store-root` or
  `--repository-root` that is not absolute, or is empty, is exit 35 with nothing read or written.
  The parser's token grammar (R43-14) is unchanged. Add a relative-path test that can go RED, and
  add absolute/resolve/realpath/abspath to the location gate's names."
- R43-16, header "Warnings", selection "CR43-04 manifest". Option text: "Make a JSON manifest that
  is not an object refuse at exit 35 before any run opens, as an absent manifest already does
  (R43-03)."

## N0 and commits

- N0 (`git status --porcelain | wc -l`, first step): **268**
- Porcelain before commit A, with 5 files edited: 273 (= N0 + 5)
- **Commit A:** `7a57fdb069` (`7a57fdb069f145e8b72a677e6c50b827297b1cd7`) `fix(43-07): refuse
  non-absolute command paths and non-object fixture manifests before a run (R43-15, R43-16
  CR43-04)`
- `git show --name-status --format= HEAD`:
  ```
  M	src/hayes_verify/run_service_entry.py
  M	tests/suite_estimates.json
  M	tests/test_run_service_command.py
  M	tests/test_run_service_entry.py
  M	tests/test_run_service_entry_gates.py
  ```
- Porcelain after commit A: **268** (= N0). It was also 268 after the scratch probe and before
  this SUMMARY was written. This uncommitted SUMMARY adds one more line.
- Deletions in commit A (`--diff-filter=D`): none.

## Baseline checks after commit A (outputs)

- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` -> `EXIT=0`
- `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` -> `0`
- `git diff --quiet HEAD~1 HEAD -- docs; echo EXIT=$?` -> `EXIT=0`
- `git ls-files --eol`: `i/lf w/lf` for all four edited Python files (and suite_estimates.json)
- `grep -c "with .* as monkeypatch"`: 0 / 0 / 0 (entry, command, gates)
- `grep -cE "runpy|subprocess"`: 0 / 0 (command, entry)
- `grep -c "^def test_"`: command 12, gates 13, entry 15
- `grep -c "_paths_absolute" src/hayes_verify/run_service_entry.py` -> `2`;
  `grep -cE "\.(resolve|absolute)\(|realpath|abspath" src/hayes_verify/run_service_entry.py` -> `0`
- `PARSER_UNCHANGED True` (a scratch script compares `ast.get_source_segment` of
  `_parse_arguments` in the `$SP` backup with the edited module; run after Task 1, and the
  function was not touched afterwards)
- The goldens are byte-identical: `docs/demo3/FIXTURE_RUN_PACKAGE.json` sha256 94826fc0...e2a3 and
  `docs/run_service/TERMINAL_RECORD_GOLDEN.json` sha256 f92ab076...7874, both unchanged.
  `test_a_clean_run_is_sealed_with_21_evaluated_rows`,
  `test_a_sealed_run_replays_byte_for_byte` and
  `test_every_command_outcome_prints_one_json_envelope` all show PASSED in `$SP/43-07-a.txt`.
- No venv python process running at hand-off (`ps -W | grep -i venv | grep -ic "pytho[n]"` -> 0).

## Summary lines (verbatim; files in `$SP` = scratchpad\43-07)

| Run | File | Summary line |
|-----|------|--------------|
| Baseline before edits (line-length + command + gates + entry) | 43-07-baseline.txt | `56 passed in 35.48s` |
| RED 1 (new relative-path test, before src) | 43-07-red-1.txt | `1 failed in 1.08s` |
| GREEN 1 | 43-07-green-1.txt | `1 passed in 0.78s` |
| Task 1 verify (command file) | 43-07-verify-1.txt | `12 passed in 6.65s` |
| RED 2 (closure test, after E1+E2, before E3) | 43-07-red-2.txt | `1 failed in 0.87s` |
| GREEN 2 (gates file) | 43-07-green-2.txt | `13 passed in 1.89s` |
| RED 3 (new manifest test, before src) | 43-07-red-3.txt | `1 failed in 0.80s` |
| GREEN 3 | 43-07-green-3.txt | `1 passed in 0.49s` |
| Single file: command | 43-07-single-command.txt | `12 passed in 5.36s` |
| Single file: gates | 43-07-single-gates.txt | `13 passed in 1.96s` |
| Single file: entry | 43-07-single-entry.txt | `27 passed in 10.75s` |
| Task 3 verify (6 files, `-rA`) | 43-07-a.txt | `73 passed in 37.90s` |
| Pre-commit (line-length, partition, six-tools) | 43-07-precommit.txt | `44 passed in 18.92s` |
| Post (step 5, 9 targets) | 43-07-post.txt | `81 passed in 57.82s` |

RED failure messages:
- RED 1, leg (1): `AssertionError: ('relative--request', 0, '')` / `assert (0, '') == (35, '')`
  at `tests/test_run_service_command.py:707`. Today a relative `--request` seals with exit 0. The
  failure is an assertion, not an import or attribute error.
- RED 2: `AssertionError: assert 8 == 2`. The set-equality assertion before it passed, so the
  observed set equals the eight pre-registered pairs.
- RED 3: `AssertionError: b'null\n'` /
  `assert '38e0b9de817f645c4bec37c0d4a3e58baecccb040f5718dc069a72c7385a0bed' is None`. Today
  `_acceptance_digest` digests a `null` manifest. The failure is at
  `tests/test_run_service_entry.py:636`.

The ground-truth test counts are confirmed: before 11 / 12 / 25 (estimates and the baseline 56 =
8 line-length + 48); after 12 / 13 / 27 (the matrix is now parametrised 13 ways).

## Observed eight location reads (pinned by E2/E3; RED 2 shows them)

`(hayes_verify.aa4_run_record_sink, __file__)`, `(hayes_verify.aa4_run_record_sink, resolve)`,
`(hayes_verify.demo1a_assessment_package_writer, realpath)`,
`(hayes_verify.demo1a_contracts, __file__)`, `(hayes_verify.demo1a_contracts, resolve)`,
`(hayes_verify.demo3_fixture_run, absolute)`, `(hayes_verify.run_service_store, absolute)`,
`(hayes_verify.run_service_store, realpath)`. This matches the pre-registered set exactly
(`set(...) == MEASURED_LOCATION_READS` passed, and the length is 8). No `abspath` site exists. The
new `is_absolute` call adds no site: the planted `is_absolute` module returns `[]`.

## Disarmed relative run (CR43-01 reproduced only while disarmed)

The test's disarm leg (4) asserts both digests literally, and it passed. A separate scratch probe
(`$SP/disarmed_probe.py`, writing only under `$SP/probe-1`, output `$SP/43-07-probe.txt`)
confirmed this independently:
- DISARMED: exit 0, SEALED, `terminal_record_sha256`
  `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874`, `package_sha256`
  `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`, run id
  `SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09`, written under
  `<cwd>/store/runs/`. All of these equal the ground truth.
- ARMED (same argv, fresh case): exit 35, `SVC_ARGUMENTS_REFUSED`, no run directory.

The CR43-04 ground truth (today, `null` gives BLOCKED, exit 30, one run directory) is confirmed by
the disarm leg of `test_a_fixture_manifest_that_is_not_an_object_is_refused_before_a_run`, which
passed: BLOCKED, `SVC_FIXTURE_MANIFEST_UNREADABLE`, exit 30, one run directory, last event
`0004-BLOCKED.json`. RED 3 failed on the earlier `_acceptance_digest is None` assertion, so RED 3
did not observe this directly.

## E-list: every removed line (commit A)

- E1 (`tests/test_run_service_entry_gates.py`, `LOCATION_NAMES`), removed:
  `    {_LOCATION, "get" + "cwd", "cw" + "d", "ho" + "me", "expand" + "user"}`. It is replaced by
  a multi-line set with the four added fragment-built names.
- E2 (`MEASURED_LOCATION_READS`): no line removed; six pairs inserted.
- E3, removed: `    assert len(module_location_reads(closure)) == 2` (now `== 8`).
- E4, removed (2 lines):
  `  no environment-variable reader, and its module-location reads are exactly the two measured`
  and `` `__file__` reads of the certified sink and contracts modules.``
- E5 (`tests/test_run_service_entry.py`, `MATRIX`): no line removed; a row is inserted after
  `fixture_unreadable_before_run`.
- E6, removed: `assert (len(MATRIX), len(POST_ACCEPTANCE), len(PRE_RUN)) == (12, 9, 3)` (now
  `(13, 9, 4)`).
- E7 (`_drive`): no line removed; one `elif` branch inserted.
- `src/hayes_verify/run_service_entry.py`: 0 removed lines, 38 added.
- `tests/test_run_service_command.py`: 0 removed lines (`import shutil` plus one test).
- `tests/suite_estimates.json`: 6 removed lines, which are the `seconds`/`summary_line` pairs of
  the three entries (7.76/"11 passed in 7.76s", 16.67/"25 passed in 16.67s", 2.1/"12 passed in
  2.10s"). They were replaced by 5.36/"12 passed in 5.36s", 10.75/"27 passed in 10.75s" and
  1.96/"13 passed in 1.96s".

`git diff --numstat` for the gates file: 46 added, 4 removed, all 4 on the E1/E3/E4 anchors.

## Deviations from Plan

1. **[Formatting] E5 row layout.** The plan spells the row on one line, which is 108 columns.
   It is written in the file's existing multi-line tuple style, with the same seven values. No
   other line is affected.
2. **[Docstring placement] No reflow.** The R43-15 sentence in the module docstring's command
   paragraph is added as two new lines at the end of that paragraph. The `main` docstring clause
   is a new line after the existing last line. Placing them mid-paragraph would have reflowed and
   removed existing lines that the exception list does not name. Both sentences are present.
3. **[Helper scope] Manifest test helper.** `test_a_fixture_manifest_that_is_not_an_object_is_refused_before_a_run`
   writes each manifest directory through a function nested inside the test. No module-level
   helper was added, which keeps standing-rule exception (d) to "E5-E7 and one new test".
4. **[Test detail] Relative-path test assertions.** It also asserts that the drive and the
   rooted text are non-empty and well-formed, and that `os.path.isdir` holds for both the
   drive-relative and the root-relative forms. This makes "both resolve to the real directories
   under this working directory" executable. Both forms are exercised, and neither is skipped.

There were no runtime denials, no edits outside the named files, no red tests, no developer-stop
triggers and no cut-off runs. Every measured figure equals the plan's pre-registered ground truth.

## Threat-model checks named in the plan

- T-43-48: `test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing` (passes; its
  disarm leg seals a relative run), `test_the_entry_closure_reads_no_environment_variable` (8
  reads) and `test_the_location_gate_reports_each_path_resolving_call` all pass.
- T-43-56: the new manifest test and `test_every_stop_path_seals_exactly_once[fixture_manifest_null_before_run]`
  pass (in the entry single-file run, 27 passed).
- T-43-58: `PARSER_UNCHANGED True`, and the 24-list bad-arguments test passes unedited.
- T-43-59: the three golden tests pass, and the docs diff is `EXIT=0`.
- T-43-28: the six-tools and partition gates pass (pre-commit and post).
- T-43-10: `test_first_party_origin_outside_repo_is_rejected` passes (post).
- T-43-16: porcelain is 268 after commit A, and the name-status lists exactly the five paths.

## Known Stubs

None.

## Self-Check: PASSED

- Commit `7a57fdb069` exists on `planning/aa4-d8-milestone` (`git log --oneline -1`).
- All five modified files exist and are in the commit.
- No pytest or venv python process remains running.
- This SUMMARY is left uncommitted for the orchestrator.
