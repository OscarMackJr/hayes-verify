---
phase: 26-assessment-package-orchestration-entry-point
plan: 11
subsystem: assessment-package entry point
tags: [package-03, entry-01, entry-02, gap-closure, cr-05, wr-11]
requires: [26-10]
provides:
  - "Every evidence record main produces carries the contracted commit's committer instant as recorded_at_utc, never a run-clock read (CR-05)"
  - "Two real main runs over unchanged fixtures, 1.1 s apart, agree under D3's three-pointer rule, with differing started_at_utc and equal run_id digest suffixes (CR-05, D26-05)"
  - "read_commit reports committer_epoch, parsed from the commit object it already reads"
  - "The byte-unchanged pin's revision is proven able to report a difference, with no skip (WR-11)"
affects: [26-12, 27]
tech-stack:
  added: []
  patterns:
    - "Derive a record timestamp from the immutable input the record is bound to, not from the run clock"
    - "Substitute a pattern-failing sentinel for an unresolvable instant, so the seal refuses rather than records a plausible fake time"
key-files:
  created:
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-11-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_git_reader.py
    - src/hayes_verify/demo1a_run_entrypoint.py
    - tests/test_demo1a_git_reader.py
    - tests/test_demo1a_run_entrypoint.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
    - .planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md
decisions:
  - "Platform recorded-response records carry the contracted commit's committer instant. This is an orchestrator decision (2026-09-24), not a developer ruling; recorded as DI-26-07, and to be disclosed to the developer at phase close."
  - "fixture_evidence_recorded_at_utc also returns None on OverflowError, OSError or ValueError from the epoch conversion (executor addition, Rule 2)."
metrics:
  duration: "about 22 minutes"
  completed: 2026-09-24
  tasks: 2
  files: 6
---

# Phase 26 Plan 11: Evidence instants from the contracted commit (CR-05, WR-11) Summary

`main` no longer stamps evidence records with the run clock. Every record's `recorded_at_utc` is
now the contracted commit's committer instant, which the commit SHA in `target_binding` already
commits to. Two real runs of the shipped surface, with no injected clock and no injected evidence
timestamp, therefore agree under D3's three-pointer rule. D3 stays at exactly three pointers, and
D26-05's `run_id` derivation is unchanged. WR-11's pin now has a leg proving it can report a
difference.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `f75c732a37` | test(26-11): RED - two real main runs, the run-clock AST gate, committer epoch, WR-11 pin leg (CR-05, WR-11) |
| 2 (GREEN) | `d6e254c114` | fix(26-11): GREEN - evidence recorded_at_utc from the contracted commit's committer instant (CR-05) |

## RED (Task 1)

Collected counts: the entry-point file went from 35 before this plan to 38 after it, with 3 new
tests. The git-reader file went from 35 to 36, with 1 new test.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_git_reader.py

    4 failed, 69 passed, 1 skipped in 163.88s (0:02:43)

The failing set was exactly the four the plan names:

- `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` failed on `agree`:

      E       AssertionError: run a evidence recorded_at_utc ['2026-09-24T16:57:42Z']; run b evidence recorded_at_utc ['2026-09-24T16:57:49Z']
      E       assert False is True

- `test_no_evidence_timestamp_is_read_from_the_run_clock`:
  `AssertionError: default_clock is called at lines [708, 799]`.
- `test_an_unresolvable_evidence_instant_never_yields_a_plausible_timestamp`: `AttributeError`,
  because `fixture_evidence_recorded_at_utc` did not exist.
- `test_read_commit_reports_the_committer_epoch`: `KeyError: 'committer_epoch'`.

`test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` passed, as the
plan expected. `test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` passed, and is
unchanged.

## GREEN (Task 2)

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_git_reader.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_phase26_governance.py tests/test_lint_line_length_regression.py

    2 failed, 127 passed, 1 skipped in 174.51s (0:02:54)

| File | Result |
|------|--------|
| `tests/test_demo1a_run_entrypoint.py` | 37 passed, 1 skipped (the existing root-commit skip), 38 collected |
| `tests/test_demo1a_git_reader.py` | 36 passed |
| `tests/test_demo1a_profile_boundaries.py` | 23 passed |
| `tests/test_demo1a_phase_governance.py` | 8 passed |
| `tests/test_demo1a_phase26_governance.py` | 17 passed |
| `tests/test_lint_line_length_regression.py` | 6 passed, 2 failed (baseline pair) |

The line-length gate's failing ids were the same before this plan's first edit and after Task 2:
`test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`. A scripted scan of the failure section
found no file this plan edits named in it. The command's exit code is 1 by construction, and was
not read through a pipe.

`test_the_allowlist_is_exactly_the_four_declared_verbs` passed, and `ALLOWED_GIT_VERBS` is
unchanged. `git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py
pyproject.toml` exits 0, and so does `git diff --quiet -- schemas/`.

## Where `recorded_at_utc` now comes from

- **Repository seam and platform seam alike:** `main` calls
  `fixture_evidence_recorded_at_utc(repository_root=registration.repository_root,
  commit_sha=commit_sha)`. It calls `demo1a_git_reader.read_commit`, which parses
  `committer_epoch` from the `committer` header of the commit object it already reads through
  `cat-file commit`. It then formats that epoch as `%Y-%m-%dT%H:%M:%SZ` in UTC. `main` passes the
  one result to both `RepositoryEvidenceSource` and `PlatformEvidenceSource`.
- **Platform records: an orchestrator decision, not a developer ruling.** Platform
  recorded-response records carry the same committer instant. That was decided by the orchestrator
  on 2026-09-24. It is recorded as DI-26-07 in `deferred-items.md`, and is to be disclosed to the
  developer at phase close.
- **Unresolvable instant.** When a registration and a string commit SHA exist but the commit
  cannot be read, `main` stamps `UNRESOLVED_EVIDENCE_INSTANT` (`"EVIDENCE_INSTANT_UNRESOLVED"`).
  It stamps the same value when either is missing. That value fails the frozen `utc_timestamp`
  pattern, so any record carrying it is schema-invalid, and the seal refuses the package. A refused
  target collects no evidence, so for that path the sentinel never reaches a package.
- **The run clock.** `default_clock` is now referenced once, as `clock=default_clock` in `main`,
  and called nowhere in the module. It drives only `started_at_utc`, `finished_at_utc` and
  `run_id`'s prefix, which are D3's three pointers. `build_fixture_providers` no longer builds the
  platform seam and reads no clock. It returns `platform_fixture_dir` in place of
  `platform_evidence_provider`.

## The rewritten two-real-runs test

`test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` keeps its name, because
26-04's register and SUMMARY cite it.

- It builds the fixture repository and the four input files once, through `_write_main_inputs`.
- It calls `entrypoint.main` into `run_a`, sleeps 1.1 s, and then calls it into `run_b`, capturing
  stdout with `capsysbinary`.
- It drives `main` with **no** injected clock and **no** injected evidence timestamp.
- It asserts that:
  - `packages_agree_except_volatile` is True;
  - the two `started_at_utc` values differ;
  - the two `run_id` digest suffixes are equal (D26-05, `26-DECISION-RUN-ID.md`);
  - every evidence record in `run_b` equals the committer instant, which the test measures itself
    with a read-only `git log -1 --format=%ct` under `_test_git_env()`.

## WR-11

`test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` makes two checks:

- `_git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, ("src/hayes_verify/demo1a_profile_ancestry.py",))`
  must be non-zero;
- a read-only `merge-base --is-ancestor` of the pin against `HEAD`, issued from test code under
  `_test_git_env()`, must return 0.

It has no skip branch. It passed at RED and at GREEN. The helper and the pin revision are therefore
proven able to report a difference.

## Golden reproduction

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py

    6 passed in 16.14s

`test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` still passes. The golden builders
call `run_assessment` with an injected fixed evidence timestamp, not `main`, so this plan's
derivation does not reach them. No golden was regenerated; plan 26-12 owns that. The committed
goldens do not yet show what `main` now emits.

## Counted pins

None moved. `PACKAGE_VOLATILE_FIELD_POINTERS` stays at 3 and `ALLOWED_GIT_VERBS` at 4. The declared
paths stay at 26 and the module pin at 19; the phase-26 governance file passed with 17 of 17.
`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` stays at 24.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 2 - Missing critical functionality] A conversion guard in `fixture_evidence_recorded_at_utc`**
- **Found during:** Task 2
- **Issue:** A crafted commit header can carry an epoch outside the platform's range. The epoch
  conversion then raises `OverflowError`, `OSError` or `ValueError`, which would have crashed
  `main` instead of failing closed.
- **Fix:** Those three named types are caught, and the function returns `None`. The formatted
  instant is also checked against the `utc_timestamp` pattern before it is returned, as a second
  guard, so an instant in any other shape yields `None`. No bare `except` is used, and
  `test_the_composition_never_catches_a_bare_exception` passes.
- **Files modified:** `src/hayes_verify/demo1a_run_entrypoint.py`
- **Commit:** `d6e254c114`

### Other notes

- **DI-26-07 append.** `deferred-items.md` ended without a trailing newline, so the append began
  with a blank-line separator. `git diff --numstat` therefore reports 42 added lines and 1 deleted
  line. The "deleted" line is the old last line, re-emitted with its newline. A byte-prefix
  comparison in the append script confirmed that every pre-existing byte is unchanged.
- **Sweep hook.** The edit-time sweep hook reported the banned token `live_evaluat` on
  `tests/test_demo1a_git_reader.py`. That token was already in the file: line 235 holds the
  path `aa4_live_evaluator.py` in a parametrised argument, and it is present in the HEAD blob. This
  plan did not add it, and left it alone.
- **Formatter.** The formatter check reports pre-existing drift in three of the four edited Python
  files; `tests/test_demo1a_git_reader.py` is already formatted. The only block this plan wrote
  that the check flagged, the WR-11 assert, was reshaped by hand.
  `ruff check` reports `All checks passed!` on all four files. `--fix` was never used.
- **Shell.** Git Bash died at startup twice with the `add_item` fatal error, once before a commit.
  The state was re-checked: nothing had been staged. Each command was retried unchanged.

## Known Stubs

None.

## Threat Flags

None. The only new surface is one parsed header field inside an existing `cat-file commit` read,
and it is covered by T-26-112.

## Reproduction

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_git_reader.py

## Self-Check: PASSED

Both task commits exist (`f75c732a37` and `d6e254c114`), as do all four edited source and test
files and this SUMMARY. DI-26-07 is present in `deferred-items.md`. The phase-26 governance file
passed with this SUMMARY in place: 17 passed, with `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` still at 24.
No ROADMAP, REQUIREMENTS or STATE file was touched, and no state or roadmap helper was run.
