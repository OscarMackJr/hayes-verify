# Phase 21 -- Deferred Items (out-of-scope discoveries)

Logged per the executor's SCOPE BOUNDARY rule: issues discovered during a task but not directly
caused by that task's changes are recorded here, not fixed, and not re-run hoping they resolve.

## Plan 21-01 Task 2 -- `test_lint_line_length_regression.py`'s single-token carve-out pin has
drifted, unrelated to this plan

**Discovered:** 2026-09-17, while running override 8's lint gate
(`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_lint_line_length_regression.py`) after Task 2's edits.

**Measured failure:**

```
FAILED tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line
AssertionError: single-unsplittable-token carve-out class drifted from the pinned identity set --
arrived: [('src/hayes_verify/demo1a_reconciliation.py',
'`tests/test_demo1a_reconciliation.py::test_a_path_whose_basis_does_not_depend_on_its_blob_is_never_read`')];
left: [('src/hayes_verify/portfolio_certification_gate.py', ...), ('tests/test_stream_identity_authority.py', ...)]
1 failed, 7 passed in 1.40s
```

**Why this is out of scope for plan 21-01.**
- The single new offending line is in `src/hayes_verify/demo1a_reconciliation.py`, a **closed
  surface** under CLAUDE.md § Repository overrides 15 (this plan's own binding overrides): "Do
  not modify ... `src/hayes_verify/demo1a_reconciliation.py`". Plan 21-01 has never edited this
  file.
- The two carve-out entries that "left" the pinned set (`portfolio_certification_gate.py`,
  `test_stream_identity_authority.py`) are files Phase 21 has never touched either; their prior
  pinned lines must have moved or been removed by other, unrelated work in this shared,
  protected worktree (CLAUDE.md § Environment invariants notes this worktree "carries modified
  tracked paths and a large number of untracked paths belonging to unrelated Wave 2D work").
- `test_lint_line_length_regression.py` itself (which owns the pinned
  `_SINGLE_TOKEN_CARVE_OUT_LINES` tuple) is not in plan 21-01's `files_modified` list and is not
  named in either task's `<files>`.
- The gate's own primary assertion, `assert not offenders` (no tracked `.py` file exceeds 100
  columns outside the pinned exemption classes), **passed** -- confirming none of the five files
  Task 1 committed and none of the three files Task 2 committed introduced an over-length line.
  Only the *identity* of the pre-existing single-token carve-out class has drifted, entirely in
  files this plan has never written to.

**Disposition.** Not fixed. Fixing it would require either editing the closed-surface file
`demo1a_reconciliation.py` (forbidden by override 15) or editing the pinned tuple in
`test_lint_line_length_regression.py` (outside plan 21-01's declared file scope and not owned by
either task). Left for whichever phase or session owns that drift to reconcile.

**Effect on plan 21-01's acceptance criteria.** Task 2's acceptance criteria names
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_lint_line_length_regression.py` reporting no failed. The measured result is `1 failed,
7 passed`, for the pre-existing, out-of-scope reason above (CLAUDE.md § Environment invariants,
override 13 "measurement wins" -- the measured value is recorded here and in the plan 21-01
SUMMARY rather than silently tuned toward the expected pass).

## Plan 21-09 Task 2 -- `test_demo1a_adoption_manifest.py`'s `[None]` parametrize case failed
inside the plan-end full sweep, but passes clean in isolation; unrelated to this plan

**Discovered:** 2026-09-17, while running override 6's mandatory plan-end regression
(`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py`)
after Task 2's own commit-eligible edits (`tests/test_demo1a_checkpoint_ancestry.py`), per
21-09-PLAN.md Task 2's own action step.

**Measured failure, from the full-sweep run (554.84s):**

```
FAILED tests/test_demo1a_adoption_manifest.py::test_an_adoption_of_a_source_not_classified_reusable_is_refused[None]
AssertionError: assert ['ADOPTION_TE...IED_REUSABLE'] == ['SOURCE_NOT_...IED_REUSABLE']
  At index 0 diff: 'ADOPTION_TEST_NOT_DEFINED' != 'SOURCE_NOT_CLASSIFIED_REUSABLE'
  Left contains 2 more items, first extra item: 'DESTINATION_MISSING'
1 failed, 619 passed in 554.84s (0:09:14)
```

**Proven not caused by this plan, and not reproducible in isolation.** Re-running the same file
alone, immediately after, with nothing else changed:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_adoption_manifest.py
35 passed in 39.04s
```

Every test in that file, including the exact same `[None]` parametrize case, passes when the file
runs by itself. This is an order-dependent, cross-test-isolation defect inside a closed-surface
test file, not a regression this plan's two commits introduced.

**Why this is out of scope for plan 21-09.**
- `src/hayes_verify/demo1a_adoption_manifest.py` (the module the failing test exercises) is a
  **closed surface** under `21-01-PLAN.md` § Repository overrides 15 (binding on every Phase 21
  plan): "Do not modify ... `src/hayes_verify/demo1a_adoption_manifest.py`". Plan 21-09 has never
  edited this file.
- `tests/test_demo1a_adoption_manifest.py` is not in plan 21-09's `files_modified` list
  (`.planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md`,
  `tests/test_demo1a_checkpoint_record.py`, `tests/test_demo1a_checkpoint_ancestry.py` only) and
  is not named in either task's `<files>`.
- The full sweep's only failure is this one, unrelated test; every test in both files plan 21-09
  actually committed to (`tests/test_demo1a_checkpoint_record.py`: 17 passed;
  `tests/test_demo1a_checkpoint_ancestry.py`: 24 passed) passed within that same full-sweep run,
  with zero failures attributable to either.

**Disposition.** Not fixed, and not re-run hoping it resolves (SCOPE BOUNDARY). Diagnosing an
order-dependent fixture-pollution defect inside a closed-surface module and its test file is
outside plan 21-09's declared scope. Left for whichever phase or session owns
`demo1a_adoption_manifest.py` (Phase 20's RECON-03 gate, consumed starting Phase 22) to
investigate.

**Effect on plan 21-09's acceptance criteria.** Task 2's acceptance criteria names "the plan-end
run over every `tests/test_demo1a_*.py` reports no failed and no error, quoted in the SUMMARY."
The measured result is `1 failed, 619 passed`, for the pre-existing, out-of-scope, order-dependent
reason above (override 13 "measurement wins" -- the measured value is recorded here and in the
plan 21-09 SUMMARY rather than silently tuned toward the expected pass, and rather than papered
over by a second full-sweep re-run).

**Orchestrator diagnosis, 2026-09-17: the cause is a concurrent-pytest basetemp collision, not an
order-dependent defect in the test file.** Measured, not inferred:

- The executor's own redirected output file holds **two** complete sweep summaries written into the
  same log -- `620 passed in 555.77s` and `1 failed, 619 passed in 554.84s`. Two pytest processes
  ran over this tree at the same time, within a second of each other in total duration.
- `pyproject.toml` pins `addopts = "--basetemp=.pytest-temp"`, a single fixed directory. pytest
  clears its basetemp at session start, so a second concurrent session deletes the first session's
  live `tmp_path` directories underneath it.
- The failure is that shape exactly: the failing case's `tmp_path` is
  `.pytest-temp/test_an_adoption_of_a_source_n3`, and the extra problem codes are
  `ADOPTION_TEST_NOT_DEFINED` and `DESTINATION_MISSING` -- files the test had planted and that were
  gone by the time it read them. The assertion did not observe wrong behaviour; it observed a
  directory emptied by another process.
- The orchestrator re-ran the identical sweep at HEAD, alone, with no other pytest process running:
  **620 passed in 672.96s, 0 failed.** No test-order randomisation plugin is installed, so both
  runs collected in the same order; the difference is concurrency, not ordering.

**Disposition.** No product or test defect is open here. `WINDOWS.md` entry 3 is marked fixed on
this evidence. The standing rule that prevents recurrence is already written in every Phase 21
dispatch and in `21-01-PLAN.md` override 5: one pytest process at a time, never `--basetemp`. The
executor followed the second half and not the first.
