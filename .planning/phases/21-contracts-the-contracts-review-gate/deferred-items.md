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
