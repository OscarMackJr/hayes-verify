---
phase: 26-assessment-package-orchestration-entry-point
plan: 07
subsystem: assessment-package writer
tags: [package-01, gap-closure, confinement, atomic-write, fsync, refusal-vocabulary]
requires: [26-06]
provides:
  - "_atomic_write_bytes: mkstemp exclusive creation in the re-confirmed confined parent, fsync, os.link publish (CR-02, IN-02, WR-01)"
  - "PACKAGE_WRITE_FAILED: the eighth seal refusal code, for every filesystem OSError while sealing (WR-04 writer half)"
  - "temporary_residue: the result key naming a temporary file left behind after a successful publish"
affects: [26-12]
tech-stack:
  added: []
  patterns:
    - "Publish by hard link: os.link fails atomically on an existing target, so the no-overwrite rule holds at publish, not only at a pre-check"
key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_assessment_package_writer.py
    - tests/test_demo1a_assessment_package_writer.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "temporary_residue is present in the seal result only when a residue exists, so a normal seal's result keeps its previous four keys."
  - "The WR-01 race hook fires on the canonical_json_bytes call whose direct caller is seal_package, because the semantic validator calls it earlier (measured)."
metrics:
  duration: "about 25 minutes"
  completed: 2026-09-24
  tasks: 2
  files: 3
---

# Phase 26 Plan 07: Writer publish rebuild (CR-02, WR-01, IN-02, WR-04 writer half) Summary

The package writer now creates its temporary file with `tempfile.mkstemp` (`O_CREAT|O_EXCL`, an
unpredictable name) in a parent whose realpath it re-confirms inside the root just before. It then
flushes and fsyncs the bytes, and publishes them with `os.link`, which fails atomically if the
target exists. A hard link or file symlink planted at the old `package.json.tmp` name is never
written through. A package that appears after the existence check is refused
`PACKAGE_ALREADY_SEALED`, not overwritten. Every filesystem `OSError` while sealing is the new
refusal `PACKAGE_WRITE_FAILED`.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `d3f8e9a98d` | test(26-07): RED - planted links, overwrite race, fsync order, write failures, eight-code pin |
| 2 (GREEN) | `cda3a330e3` | fix(26-07): GREEN - exclusive mkstemp, fsync, hard-link publish, PACKAGE_WRITE_FAILED |

## RED (Task 1)

The writer test file collected 23 tests before this plan and 30 after it. Seven tests were added
and one was re-pointed. The re-pointed test is `test_a_failed_replace_leaves_no_partial_package_and_no_tmp_sibling`.
It keeps its name, which T-26-13 cites, but its body now targets `os.link`. The cardinality test's digits moved to
`"7"`/`"8"` and `"9"`/`"8"`.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py

    9 failed, 21 passed in 0.90s

The failing set was exactly the nine named in the plan. The ledger section
`## 26-07 Task 1` records one failing assertion per test. Among them:
`assert b'{\n  "autho...  }\n  ]\n}\n' == b'ORIGINAL'` for the planted hard link (the victim
outside the root was overwritten), and `assert ('7' in 'SHORT holds 6 codes, expected 7' and '8'
in ...)` for the widening RED, observed at the old count of 7.

## GREEN (Task 2)

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py tests/test_demo1a_run_entrypoint.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py

    74 passed, 1 skipped in 78.89s (0:01:18)

Per file:

- writer: 30 passed
- entry point: 19 passed, 1 skipped. The skip is the existing root-commit skip at
  `tests/test_demo1a_run_entrypoint.py:209`.
- phase-26 governance: 17 passed
- phase governance: 8 passed

`SEAL_REFUSAL_CODES` before had 7 members: `PATH_TRAVERSAL_SEGMENT`, `PATH_OUTSIDE_ROOT`,
`PATH_LINK_CYCLE`, `PATH_LINK_HOP_LIMIT`, `PATH_LINK_UNRESOLVABLE`, `PACKAGE_ALREADY_SEALED` and
`PACKAGE_SCHEMA_INVALID`. After, it has 8: the same seven followed by `PACKAGE_WRITE_FAILED`.
The pin is `_require_refusal_cardinality(..., 8)`, a raise.

Acceptance checks:

- The source holds 0 occurrences of `os.replace` or `except BaseException`.
- `git diff --quiet` over `src/hayes_verify/cli.py`, `src/hayes_verify/orchestration.py` and
  `pyproject.toml` exited 0.
- The linter reported `All checks passed!` for both edited files.
- Both edited files hold 0 CR bytes.

The line-length gate:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py

    2 failed, 6 passed in 2.48s

It was 2 failed, 6 passed before the plan too, with identical assertion text. The two failing ids
are `test_no_tracked_python_file_carries_an_over_length_line` (the carve-out drift from
26-05-SUMMARY) and `test_the_gate_surface_and_the_ruff_config_reach_agree` (DI-25-03). Neither
output names a file this plan edits.

The ledger gained two sections, 52 and 34 added lines, with 0 deleted lines. Its 39569-byte
reviewed prefix hashes to `97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a`
before and after each append.

## Deviations from Plan

**1. [Rule 1 - Bug in the test design] The WR-01 race hook fired before the existence check**

- **Found during:** Task 1.
- **Issue:** Measured ground truth item 2 said a hook on
  `writer.demo1a_contracts.canonical_json_bytes` runs strictly between the existence check and
  the write. It does not. `assessment_package_problems` reaches `canonical_json_bytes` through
  `document_sha256` before the check. A first-call hook therefore planted the competing package
  ahead of the fast path, and the race test passed vacuously on the first RED run
  (`8 failed, 22 passed`).
- **Fix:** The hook now fires only on the call whose direct caller frame is `seal_package`
  (`sys._getframe(1).f_code is writer.seal_package.__code__`). The test asserts that the hook
  fired exactly once. The RED re-run then failed on all nine tests.
- **Files modified:** `tests/test_demo1a_assessment_package_writer.py`.
- **Commit:** `d3f8e9a98d`.

**2. [Rule 2 - Completeness] Two more filesystem calls are wrapped**

- `seal_package` now wraps the confinement walk's raw `OSError` (for example from `os.readlink`)
  and the `target.exists()` fast path as `PACKAGE_WRITE_FAILED`. The walk's own named refusals
  are unchanged.
- The parent re-confirmation's realpath is inside the same `OSError` guard as the `mkdir`.
- Segment text validation still runs before any filesystem call.

**3. Where `temporary_residue` appears**

The plan did not say whether the key should always be present. It is added only when a residue
exists, so a normal seal returns the same four keys as before.

No other deviations. The goldens' `PACKAGE_SEAL_TOCTOU_RESIDUAL_ACCEPTED` statement still names
`os.replace` and is now stale. As the plan directs, plan 26-12 corrects it, and it was not
edited here. `src/hayes_verify/demo1a_run_entrypoint.py` was not touched.

## Threat register

- T-26-71 and T-26-72: the two planted-link tests
- T-26-73: the concurrent-seal test
- T-26-74: the fsync-order test
- T-26-75: the intermediate-segment test and the re-pointed failed-replace test
- T-26-76: the cleanup-residue test
- T-26-77: the eight-code test, the widened cardinality test, and the existing bare-assert test

All of these tests exist and pass. T-26-78 stays accepted, as the plan states, and the module
docstring discloses it.

## Known Stubs

None.

## Self-Check: PASSED

- Both commits exist on the branch: `d3f8e9a98d` and `cda3a330e3`.
- The three modified files are present.
