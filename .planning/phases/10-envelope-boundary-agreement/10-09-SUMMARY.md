---
phase: 10-envelope-boundary-agreement
plan: 09
subsystem: testing, governance
tags: [ast-governance, pytest, gap-closure, wr-01, wr-07, phase-10]

# Dependency graph
requires:
  - phase: 10-envelope-boundary-agreement
    plan: 08
    provides: "The 73-test tests/test_portfolio_envelope_boundary_agreement.py surface (72 at
      10-07's close, plus this plan's own additions), including the stem-aware, cross-file
      citation resolver (CR-04) and the directional field-read asymmetry allowlist (WR-06) this
      plan builds on without touching either"
provides:
  - "A repaired _permissive_refusal_skipping_the_read_state_check (tests/test_portfolio_
    certification_gate.py) that reproduces D10-01's strict union -- the identity five-kind-
    covering check and the citations-is-a-list check -- in the real gate's own order, and reads
    gate_module._REQUIRED_ENVELOPE_KEYS instead of a hard-coded tuple"
  - "test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_
    state_check -- drives both the real gate and the mirror over the 40-case degradation table,
    a non-vacuity leg proving the comparison can report a real divergence, and WR-01's own two
    measured rows (identity=None, citations='nope') pinned to the same refusal on both functions"
  - "_PORTFOLIO_FIXTURE_TEST_FILES, _BOUNDARY_FIXTURE_EXEMPTION_MARKER, and a (node,
    enclosing_name)-pair-returning _schema_version_dict_literals -- the fixture-coverage gate
    widened to both portfolio test files, scoped by an honoured exemption marker, and pinned by
    enclosing-function name instead of a bare == 5 count"
  - "10-BOUNDARY-DECISIONS.md Section 6, extended with the dated disclosure of this plan's second
    Phase 9 file edit"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A test-local mirror built to isolate one check's effect must be re-audited every time the
      function it mirrors gains a new check -- a mirror's own docstring asserting a completeness
      property is not durable against silent drift; only a driving test that compares both
      functions over a shared table is"
    - "A gate whose count assertion is meant to prevent silent scope-narrowing should floor
      (>=), not pin (==), the count once the underlying check no longer needs to reject a
      legitimate addition -- an == pin defends against shrinkage and growth identically, training
      maintainers to widen it reflexively the first time a legitimate addition trips it"
    - "An AST governance gate that must tolerate a deliberately-malformed fixture needs an
      explicit, source-visible exemption marker checked structurally (own line or the line
      above), not a broadened acceptance criterion that would also admit an unintentional gap"

key-files:
  created:
    - ".planning/phases/10-envelope-boundary-agreement/10-09-SUMMARY.md"
  modified:
    - "tests/test_portfolio_certification_gate.py"
    - "tests/test_portfolio_envelope_boundary_agreement.py"
    - ".planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md"

key-decisions:
  - "Task 2's fixture-coverage gate walks with a purpose-built ast.NodeVisitor subclass (mirroring
    _EnvelopeFieldReadVisitor's function-name-stack shape) rather than the file-local ast.walk
    the old implementation used -- required to attribute each schema_version-carrying literal to
    its enclosing function by name, the mechanism the plan's superset assertion (D10-16's three
    repair sites) depends on."

requirements-completed: [BOUNDARY-01, BOUNDARY-03]

# Metrics
duration: ~35min
completed: 2026-09-04
---

# Phase 10 Plan 09: Permissive Mirror Repair + Intent-Scoped Fixture Gate Summary

**Closed WR-01 (the Phase 9 gate file's permissive mirror now reproduces D10-01's strict union and
its non-drift is enforced by a named cross-file test, not a docstring) and WR-07 (the
fixture-coverage gate now covers both portfolio test files, honours an explicit
deliberately-malformed exemption marker, and pins D10-16's three repair sites by enclosing-function
name instead of a `== 5` count) -- both were controls whose prose overclaimed what the shipped
mechanism enforced, per `CLAUDE.md` § Threat models.**

## Performance

- **Duration:** ~35 min
- **Completed:** 2026-09-04
- **Tasks:** 2 completed
- **Files modified:** 3 (2 test files, 1 decision record)

## Task 1: Repair the Permissive Mirror and Gate Its Drift from the Real Gate

- In `tests/test_portfolio_certification_gate.py`: replaced the hard-coded required-key tuple
  (`("schema_version", "stream_id", "module", "read_state")`) in
  `_permissive_refusal_skipping_the_read_state_check` with `gate_module._REQUIRED_ENVELOPE_KEYS`,
  closing the second drift channel WR-01 named.
- Inserted the two checks Phase 10 added to the real gate -- `gate_module.
  _identity_is_the_five_kind_covering(envelope.get("identity"))` and
  `isinstance(envelope.get("citations"), list)` -- immediately after the `schema_version` drift
  return and before the "Check 3 deliberately skipped" comment, in the real function's own order,
  each returning `CERTIFICATION_ENVELOPE_MALFORMED` on failure.
- Corrected the docstring's final sentence to cite
  `tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_permissive_
  mirror_differs_from_the_real_gate_only_on_the_read_state_check` by name instead of asserting the
  one-difference property in prose.
- In `tests/test_portfolio_envelope_boundary_agreement.py`: extended the existing
  `from test_portfolio_certification_gate import _durable_anchor, _status_entry` statement with
  `_permissive_refusal_skipping_the_read_state_check`, and added the named test above: leg 1 drives
  both the real gate and the mirror over all 40 `_DEGRADATION_CASES`, asserting the loop ran 40
  times; leg 2 (non-vacuity) drives a `read_state == "BLOCKED"` envelope and asserts the real gate
  refuses with `CERTIFICATION_STREAM_UNREADABLE` while the mirror does not, proving the leg-1
  comparison is capable of reporting a real divergence; leg 3 pins WR-01's own two measured rows
  (`identity = None`, `citations = "nope"`), asserting both functions now refuse with
  `CERTIFICATION_ENVELOPE_MALFORMED`.

### Behaviour assertion (pasted verbatim, per this plan's `<output>` spec)

Measured against the shipped mirror before this task's edit landed (obtained by running the
mirror directly, before any source change):

```
identity=None    -> None
citations='nope' -> None
```

Measured against the repaired mirror, same two inputs, same otherwise-clean aa4 envelope:

```
identity=None    -> CERTIFICATION_ENVELOPE_MALFORMED
citations='nope' -> CERTIFICATION_ENVELOPE_MALFORMED
```

## Task 2: Scope the Fixture-Coverage Gate by Intent, Widen It, Disclose Both Phase 9 Edits

- Kept `_PHASE_9_GATE_TEST_FILE` (plan 10-08's `_CITATION_SOURCE_FILES` still uses it) and added
  `_PORTFOLIO_FIXTURE_TEST_FILES: Final[tuple[Path, ...]]` holding both
  `test_portfolio_certification_gate.py` and `test_portfolio_coverage_matrix.py`, each derived via
  `Path(__file__).resolve().with_name(...)`, with an `assert all(path.is_file() ...)` so a rename
  cannot silently empty the surface.
- Added `_BOUNDARY_FIXTURE_EXEMPTION_MARKER: Final[str]` = `"# boundary-fixture:
  intentionally-malformed"`.
- Rewrote `_schema_version_dict_literals` to return `(ast.Dict, enclosing_function_name)` pairs,
  walking with a purpose-built `ast.NodeVisitor` subclass that maintains a function-name stack
  (the same shape `_EnvelopeFieldReadVisitor` uses, keyed on `_MODULE_SCOPE` for a module-level
  literal).
- Added `_literal_is_exempt`, testing whether the marker appears on the literal's own source line
  or the line immediately above it, built from one `source_lines = source_text.splitlines()` call
  shared by the gate's own file-reading loop.
- Renamed the gate to `test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_
  both_portfolio_test_files`, walking both files, excluding exempt literals, and asserting: every
  non-exempt literal carries `identity` and `citations` (naming file and line on failure); the
  non-exempt count is `>= 5`, a floor rather than an equality pin; and the set of enclosing
  function names holding a non-exempt literal is a superset of `{"_clean_envelope",
  "test_the_gate_accepts_a_synthetic_fully_clean_stream",
  "test_the_non_refusing_arm_is_reachable_at_all"}`.
- Kept the two existing non-vacuity legs (synthetic offender source; synthetic clean source) and
  added a third: the same offender source, once with the marker on the line above the literal and
  once without, asserting the marked version is classified exempt and the unmarked version is not.
- Extended `10-BOUNDARY-DECISIONS.md` § Section 6 with a new dated sub-heading, "Second Phase 9
  edit, 2026-09-04 (10-REVIEW.md WR-01)", disclosing the mirror repair under the same D10-16
  reasoning, naming the same `git diff -U0 ... | grep -E "^[+-][[:space:]]*assert"` proof, and
  citing the new cross-file gate as what now enforces the mirror's non-drift. Updated Section 6's
  final paragraph to cite the renamed gate, its new two-file surface, and the floor-plus-superset
  replacement for the `== 5` pin. No other section was touched; no ruling was restated.

### Behaviour assertion (pasted verbatim, measured against the shipped modules)

```
non_exempt count: 5
('test_portfolio_certification_gate.py', 256, 'test_the_gate_accepts_a_synthetic_fully_clean_stream')
('test_portfolio_certification_gate.py', 563, 'test_the_non_refusing_arm_is_reachable_at_all')
('test_portfolio_certification_gate.py', 573, 'test_the_non_refusing_arm_is_reachable_at_all')
('test_portfolio_certification_gate.py', 583, 'test_the_non_refusing_arm_is_reachable_at_all')
('test_portfolio_certification_gate.py', 684, '_clean_envelope')
enclosing names: ['_clean_envelope', 'test_the_gate_accepts_a_synthetic_fully_clean_stream', 'test_the_non_refusing_arm_is_reachable_at_all']
```

Matches D10-16's three-site repair exactly (five literals, three enclosing functions),
`tests/test_portfolio_coverage_matrix.py` contributing zero literals as `<measured_facts>`
predicted -- widening the surface to that file added coverage, not a repair site.

## Task Commits

Each task's files were committed atomically by explicit path.

1. **Task 1: Repair the permissive mirror and gate its drift** -- `1c59ffd9a9` (test)
2. **Task 2: Scope the fixture-coverage gate by intent, widen it, disclose both Phase 9 edits** --
   `db95e6eadb` (test)

## Files Created/Modified

- `tests/test_portfolio_certification_gate.py` -- repaired
  `_permissive_refusal_skipping_the_read_state_check` (required-key tuple replaced, two checks
  added in the real function's own order, docstring corrected). Collection unchanged at 50 (no
  test added or removed).
- `tests/test_portfolio_envelope_boundary_agreement.py` -- extended the cross-file import; added
  `test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_
  state_check` (Task 1); added `_PORTFOLIO_FIXTURE_TEST_FILES`,
  `_BOUNDARY_FIXTURE_EXEMPTION_MARKER`, rewrote `_schema_version_dict_literals` and the gate
  (renamed, widened, floor-plus-superset), added a third non-vacuity leg (Task 2). Collection:
  72 (10-08's close) -> 73 (Task 1 adds one test) -> 73 (Task 2 renames the existing gate rather
  than adding a new one), matching the plan's own predicted `73 passed` exactly.
- `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` -- Section 6 extended
  with the dated second-edit disclosure and the corrected final paragraph.

## Verification (verbatim)

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q
```
```
50 passed in 9.14s
```

```
git diff -U0 -- tests/test_portfolio_certification_gate.py | grep -E "^[+-][[:space:]]*assert"
```
(no output -- no assertion's expected outcome changed by Task 1's edit)

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_state_check" -q
```
```
1 passed in 0.30s
```

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_certification_gate.py::test_the_unreadable_arm_is_proven_capable_of_firing" -q
```
```
1 passed in 13.84s
```

```
grep -c '"schema_version", "stream_id", "module", "read_state"' tests/test_portfolio_certification_gate.py
```
`0`

```
grep -c "_identity_is_the_five_kind_covering" tests/test_portfolio_certification_gate.py
```
`2`

```
./.venv/Scripts/python.exe -m ruff check tests/test_portfolio_certification_gate.py tests/test_portfolio_envelope_boundary_agreement.py
```
`All checks passed!`

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files" -q
```
```
1 passed in 0.40s
```

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_decision_record_cites_only_tests_that_exist" -q
```
```
1 passed in 0.28s
```
Failed before the decision-record edit landed (the record still cited the old gate name), passed
immediately after -- confirming the rename was completed in both places.

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q
```
```
73 passed in 0.39s
```
Matches the plan's own predicted `73 passed` exactly (72 at 10-08's close + 1 from Task 1; Task 2
renames rather than adds).

```
./.venv/Scripts/python.exe -m pytest -q
```
```
1261 passed in 340.56s (0:05:40)
```
Matches the plan's own predicted `1261 passed`, 0 failed exactly.

```
grep -c "in_the_phase_nine_gate_file" tests/test_portfolio_envelope_boundary_agreement.py .planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md
```
`0` for both files.

```
grep -c "boundary-fixture: intentionally-malformed" tests/test_portfolio_envelope_boundary_agreement.py
```
`2`

```
grep -c "assert len(literals) == 5" tests/test_portfolio_envelope_boundary_agreement.py
```
`0`

```
git diff --quiet -- src && echo SRC_UNTOUCHED
git diff --quiet -- schemas && echo SCHEMAS_UNTOUCHED
git diff --quiet -- pyproject.toml && echo PYPROJECT_UNTOUCHED
```
All three printed, confirming no source file, schema, or `pyproject.toml` was touched by this
plan.

```
git status --porcelain | grep -c '^ M'
```
`9` at Task 2's own acceptance-criterion check point (before Task 2's commit landed, after Task
1's); `7` after both tasks' commits (matching the Wave 2D baseline exactly).

```
git diff --diff-filter=D --name-only HEAD~1 HEAD
```
(no output, checked after each of this plan's two commits -- no file was deleted by either)

## Decisions Made

- Task 1's `<action>` text was followed exactly: the required-key tuple replacement, the two
  inserted checks in the real function's own order, and the docstring citation were all achievable
  entirely within the plan's own file surface. No architectural alternative was considered or
  needed.
- Task 2's fixture-coverage gate needed a purpose-built `ast.NodeVisitor` subclass (documented
  under `key-decisions` above) to attribute each literal to its enclosing function by name -- the
  plan's own `<action>` text specifies this shape explicitly ("the same shape
  `_EnvelopeFieldReadVisitor` uses"), so this is a literal-text implementation choice, not a
  deviation.

## Deviations from Plan

None -- plan executed exactly as written. Both tasks' acceptance criteria passed without needing
any Rule 1/2/3 auto-fix.

## Issues Encountered

None.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- WR-01 is closed: the permissive mirror reproduces every check the real gate performs except
  check 3, driven over all 40 degradation cases by a named test with its own non-vacuity leg, and
  the docstring cites that test instead of asserting the property.
- WR-07 is closed: the fixture-coverage gate covers both portfolio test files, honours an explicit
  exemption marker (proven both directions by a non-vacuity leg), and pins D10-16's three repair
  sites by enclosing-function name behind a floor rather than an equality count.
- Full suite at this plan's close: **1261 passed, 0 failed** (1260 at 10-08's close + this plan's
  1 new test; Task 2 renamed an existing test rather than adding one).
- Wave 2D's protected-worktree baseline (7 modified tracked paths, 249 untracked) is unchanged in
  composition from this plan's start to its end; both of this plan's test-file edits and the one
  decision-record edit are now committed.
- Remaining open from `10-VERIFICATION.md` per `STATE.md`'s gap-closure sequencing: WR-05, scoped
  into plan 10-10 (wave 10).

## Self-Check: PASSED

- `tests/test_portfolio_certification_gate.py`, `tests/test_portfolio_envelope_boundary_
  agreement.py`, `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` --
  all FOUND (confirmed via file read and `git log`).
- Commits `1c59ffd9a9`, `db95e6eadb` -- both FOUND (`git log --oneline -5` above shows both, in
  order, immediately following 10-08's own HEAD).
- `50 passed` for the certification-gate file, `73 passed` for the boundary-agreement file,
  `1261 passed, 0 failed` for the full suite -- all re-verified against live command output
  immediately before writing this SUMMARY, not quoted from memory.
- `grep -c '"schema_version", "stream_id", "module", "read_state"'` = `0`,
  `grep -c "_identity_is_the_five_kind_covering"` = `2`,
  `grep -c "in_the_phase_nine_gate_file"` = `0` (both files),
  `grep -c "boundary-fixture: intentionally-malformed"` = `2`,
  `grep -c "assert len(literals) == 5"` = `0` -- all re-run immediately before writing this
  SUMMARY.
- `git diff --diff-filter=D --name-only HEAD~1 HEAD` -- re-run immediately after each commit,
  confirmed empty both times (no deletions).
- `git status --porcelain | grep -c '^ M'` = `7` post-commit -- re-counted immediately before
  writing this SUMMARY, matching the unchanged Wave 2D baseline.

---
*Phase: 10-envelope-boundary-agreement*
*Completed: 2026-09-04*
