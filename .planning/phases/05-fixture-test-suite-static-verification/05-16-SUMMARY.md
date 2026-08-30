---
phase: 05-fixture-test-suite-static-verification
plan: 16
subsystem: testing
tags: [ast-analysis, coverage-gate, diagnostic-buckets, pytest, static-verification, gap-closure]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: "tests/aa4_suite_coverage_analyser.py's connectedness rule (05-07, tightened by
      05-15's per-Compare/parametrize work); tests/test_aa4_suite_coverage.py's primary gate
      (05-03/05-14)"
provides:
  - "WR-G03's closure: _entry_point_bound_names seeds from five binding forms (Assign/AnnAssign,
    ast.NamedExpr walrus targets, ast.For/AsyncFor targets, ast.withitem.optional_vars), all
    sharing one _target_names tuple/list-unpacking extractor and feeding the identical fixpoint;
    the module docstring states the four forms still unrecognised (comprehension target,
    augmented assignment, except-as, match capture), pinned by a standing negative control"
  - "WR-G05's closure: _diagnostic_buckets, a named module-level predicate the real gate assertion
    and its own reverse-control both call, adding independently-failable bucket-size floors
    alongside the pre-existing (now explicitly-documented-as-implied) subtraction checks"
affects: [06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "shared target-name extraction: _target_names recurses over ast.Name/ast.Tuple/ast.List so
      every binding form (assign, walrus, for, with-as) recognises tuple/list unpacking identically
      and can never diverge on that rule"
    - "unified binding-source list: _entry_point_bound_names builds one list of (target_names,
      value_expr) pairs across all five binding forms before running the seed+fixpoint pass, so
      the propagation logic is written once, not once per form"
    - "predicate extraction for independently-failable gate claims: _diagnostic_buckets separates
      an implied-by-the-primary-gate claim (the subtractions) from an independent claim (the
      floors), returning a problem list so the real assertion and its synthetic-report
      reverse-control run the identical code path"

key-files:
  created: []
  modified:
    - tests/aa4_suite_coverage_analyser.py
    - tests/test_aa4_suite_analyser.py
    - tests/test_aa4_suite_coverage.py

key-decisions:
  - "Measured (not assumed) that none of the three widened binding forms is a live shape in the
    shipped test suite today: zero walrus usage anywhere in tests/test_aa4_*.py, no for-loop or
    with-as binding a driving call's result with a code-naming assert in its body. Confirmed by
    running the pre-widening analyser against the current test tree: total covered_by crediting
    locations is 113 both before and after Task 1, and the full CoverageReport (covered dict,
    covered_by, negative_only, named_but_not_driven) is field-for-field identical. This widening
    is prospective defence against an ordinary shape a future maintainer will eventually write,
    not a live-gap closure."
  - "named_but_not_driven's floor is pinned at 0, its own observed value -- the bucket is currently
    empty, so no tighter floor is measurable without becoming vacuous in the other direction.
    Recorded as T-5-197's accepted limitation: if a future plan ever populates this bucket, the
    floor should be raised to match, or the floor for this bucket alone will never fail on a real
    collapse. negative_only's floor (20, against an observed 26) is the one that carries real
    bite in the reverse-control."
  - "The governance map required no regeneration commit: since Task 1 measured zero effect on the
    real coverage report, the two-run byte-identity check reproduced the already-committed file
    exactly (sha256 78890409...d852d7 both runs, git diff --stat empty). No attribution moved."

requirements-completed: [TEST-02]

# Metrics
duration: ~45min
completed: 2026-08-30
---

# Phase 5 Plan 16: Close WR-G03 (Connectedness Seed Binding Forms) and WR-G05 (Independent Diagnostic-Bucket Floor) Summary

**Widened the connectedness seed to walrus/`for`-target/`with...as` bindings with a stated remaining
bound, and gave the diagnostic-bucket gate a bucket-size floor claim that fails independently of the
primary gate, proven by a synthetic collapsed-report reverse-control.**

## Performance

- **Duration:** ~45 min
- **Tasks:** 2 completed
- **Files modified:** 3

## Interpreter-Origin Preflight (T-1-28)

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"
```
Printed `C:\temp\standars\hayes-verify\src\hayes_verify`, exit 0. Re-run before every gate/suite
invocation in this plan.

**Baseline measured at plan start:** `703 passed`, matching the orchestrator's stated floor exactly.

## Task 1: Widen the Connectedness Seed (WR-G03)

**Three-shape reverse-control, before the widening (verbatim):**
```
walrus positive set() drives True
for positive set() drives True
with positive set() drives True
```
Exit 1 (as expected -- the committed, pre-widening seed under-credits all three shapes safely).

**Three-shape reverse-control, after the widening (verbatim):**
```
walrus positive {'EVIDENCE_SYNTHETIC_CODE'} drives True
for positive {'EVIDENCE_SYNTHETIC_CODE'} drives True
with positive {'EVIDENCE_SYNTHETIC_CODE'} drives True
```
Exit 0.

**Implementation.** `_target_names` is a new shared extractor (plain `ast.Name`, or recursive
`ast.Tuple`/`ast.List` unpacking) used by `_assign_targets` and by three new binding-source
functions: `_walrus_bindings` (every `ast.NamedExpr` found anywhere in the function's own
statements, including inside an `assert`'s own test expression), `_for_bindings` (every
`ast.For`/`ast.AsyncFor`'s target bound to its iterable), and `_with_bindings` (every
`ast.withitem`'s `optional_vars` bound to its own context expression). `_entry_point_bound_names`
now assembles one unified `(target_names, value_expr)` list across all five forms before running
the identical seed-then-fixpoint pass it always ran.

**Stated remaining bound**, written into the module docstring: a comprehension's own target, an
augmented assignment, an `except ... as` name, and a match-statement capture are still not
recognised. `grep -c -i -E 'comprehension|augmented assignment' tests/aa4_suite_coverage_analyser.py`
prints `1`.

**Did any shipped test already use one of the three forms?** No. Searched every
`tests/test_aa4_*.py` file for walrus (`:=`), `for` loops, and `with ... as` — zero walrus usages
anywhere in the suite; every `with ... as` binds a stdlib context manager (`tempfile.TemporaryDirectory`,
file `.open()`), never a driving entry-point call; every `for` loop iterates over already-derived
local collections, never a driving call's own direct return value inside a code-naming assert.
Confirmed empirically: loading the pre-Task-1 analyser (via `git show HEAD:...`, `REPO_ROOT`
monkeypatched back to the real repository) against the *current* test tree produced a
`CoverageReport` field-for-field identical to the post-widening one — `covered`, `covered_by`,
`negative_only`, and `named_but_not_driven` all equal; total `covered_by` crediting locations
**113 before, 113 after**. This widening is prospective (closes an unexplained-uncovered trap for a
future maintainer), not a closure of a currently-observed gap.

**Standing controls added** to `tests/test_aa4_suite_analyser.py`:
- `test_synthetic_walrus_bound_drive_is_connected`
- `test_synthetic_for_target_bound_drive_is_connected`
- `test_synthetic_with_as_bound_drive_is_connected`
- `test_synthetic_comprehension_target_is_not_connected` (pins the stated bound: a comprehension's
  own target, distinct from an `ast.For` statement target, is never seeded even when its own
  iterable drives — verified `positive == set()` while `drives is True`)

`./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py -k "walrus or for_target or with_as or comprehension_target"` → **4 passed, 26 deselected**.

**05-15's controls re-run, unflipped:** `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py -k "parametrize_disconnected or parametrize_negative_only or trailing_bound_name or fixture_parameter or tautology"` → **13 passed, 17 deselected**.

**Coverage delta:** `covered 75, uncovered 0`, total crediting locations `113` (unchanged from
before, as measured above).

**Also corrected**, in the same file (same class of staleness WR-G04 already fixed once): the
`# ---- Six synthetic controls` comment, now stale again after 05-15's and this plan's own
additions, rewritten to describe rather than count, per WR-G04's own preferred fix.

## Task 2: Independent Diagnostic-Bucket Floor (WR-G05)

**Observed bucket sizes, measured after Task 1 (verbatim):** `negative_only 26`,
`named_but_not_driven 0` — identical to 05-15's "as first observed" numbers, confirming Task 1's
widening did not move anything between buckets.

**Floors chosen:**

| Bucket | Observed | Floor | Margin |
|---|---|---|---|
| `negative_only` | 26 | 20 | 6 (a little below, per the plan's own guidance) |
| `named_but_not_driven` | 0 | 0 | none available — the bucket is empty; T-5-197 (`accept`) records that a future plan populating it should raise the floor to match |

**Implementation.** `_diagnostic_buckets(report) -> list[str]` is the one named predicate both the
real assertion (`test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name`) and the
new reverse-control call. It reports problems from two families: the two pre-existing subtractions
(kept, but the docstring now states plainly they are implied by the primary gate whenever it is
green — an empty diagnostic bucket is trivially a subset of anything), and the two new bucket-size
floors, which can fail on their own.

**Reverse-control**, `test_a_collapsed_diagnostic_bucket_is_reported_by_the_gate_predicate`: a
synthetic `CoverageReport` with a fully-populated `covered` and both diagnostic buckets empty.
Under the committed (pre-WR-G05) subtraction-only assertion this synthetic report passes silently
— empty minus anything is still empty. `_diagnostic_buckets` catches it via `negative_only`'s
floor. `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_coverage.py -k collapsed_diagnostic` → **1 passed, 4 deselected**.

`grep -v '^\s*#' tests/test_aa4_suite_coverage.py | grep -c '_diagnostic_buckets'` → `5` (definition
plus three call sites plus the docstring cross-reference — at least the required `2`).

No suppression marker or known-uncovered allowlist introduced:
`grep -v '^\s*#' tests/test_aa4_suite_coverage.py | grep -c -E 'xfail|skipif|pytest\.skip|KNOWN_UNCOVERED|ALLOWED_UNCOVERED'` → `0`.

**Governance map regeneration.** Ran the named command in `tests/aa4_suite_structural_map.py`'s own
docstring twice; both runs produced sha256 `78890409ef2e800191e5004044f82e3a44b685779893f09faac8d10665d852d7`
(byte-identical to each other). `git diff --stat -- tests/fixtures/aa4_suite/aa4_suite_governance_map.json`
was empty both before and after regeneration — **no attribution changed**, consistent with Task 1's
zero-effect measurement. `test_structural_map_matches_the_golden_byte_for_byte` remained green
throughout; **no regeneration commit was needed or made.**

## Governance Map Post-State (for plan 05-17)

- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` is **byte-identical to the file 05-15
  committed.** Entry count unchanged: 75 codes, 0 `"UNCOVERED"` entries. No attribution moved.
- Confirmed by regenerating twice with the named command and diffing against the committed file
  (`git diff --stat` empty both times) — this plan made zero changes to the map despite widening
  the seed and adding a new diagnostic-bucket predicate, because neither change altered which test
  credits which code in the live tree.
- 05-17 can treat the map exactly as 05-15 left it.

## Final Verification

| Check | Result |
|---|---|
| Interpreter-origin preflight | `C:\temp\standars\hayes-verify\src\hayes_verify`, exit 0 |
| Three-shape reverse-control, before | all three `positive set()`, exit 1 |
| Three-shape reverse-control, after | all three `positive {'EVIDENCE_SYNTHETIC_CODE'}`, exit 0 |
| Named controls (`walrus or for_target or with_as or comprehension_target`) | 4 passed, 26 deselected |
| Stated-bound grep (`comprehension\|augmented assignment`) | `1` |
| 05-15's controls re-run | 13 passed, 17 deselected, 0 failed |
| `analyse_coverage()` after Task 1 | `covered 75, uncovered 0`, total crediting locations `113` (unchanged) |
| `ruff check` (Task 1 files) | All checks passed |
| Suppression-marker grep (Task 1 files) | `0` |
| Prior-phase file diff (`git diff --quiet`) | exit 0 -- none modified |
| Collapsed-diagnostic reverse-control | 1 passed, 4 deselected |
| `_diagnostic_buckets` grep | `5` |
| Bucket-size measurement | `negative_only 26, named_but_not_driven 0` |
| Suppression/allowlist grep (Task 2 file) | `0` |
| Two-run governance-map byte-identity | Confirmed (`sha256 78890409...d852d7` both runs) |
| `test_structural_map_matches_the_golden_byte_for_byte` | 5 passed, 0 failed |
| `ruff check` (Task 2 file) | All checks passed |
| Observed `ruff --version` (D5-06) | `ruff 0.16.3` |
| `pytest -q` (full suite) | **708 passed**, 0 failed |
| `pytest -q -p tests.aa4_suite_netblock` (D5-10 offline) | **708 passed**, 0 failed -- identical count |
| Prior-phase purity gates (`test_aa4_live_runtime_purity.py`, `test_aa4_real_evidence_purity.py`, `test_aa4_run_orchestration_purity.py`) | 32 passed, 0 failed |
| `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 |
| `ls evidence` | absent (D4-16 intact) |
| `git status --porcelain \| wc -l` | 255 before, 255 after (returns to baseline) |

**Arithmetic:** 703 (measured floor) + 4 (Task 1's four new synthetic controls) + 1 (Task 2's
`test_a_collapsed_diagnostic_bucket_is_reported_by_the_gate_predicate`) = 708, matching the observed
full-suite count exactly.

## Task Commits

1. **Task 1: Seed the connectedness set from walrus, `for` and `with` bindings, and state the remaining bound** - `9e354c9694` (test)
2. **Task 2: Give the diagnostic-bucket gate an independently-failable claim, and regenerate the map** - `1e65c23094` (test)

## Files Created/Modified

- `tests/aa4_suite_coverage_analyser.py` - added `_target_names` (shared tuple/list-unpacking
  extractor), `_walrus_bindings`, `_for_bindings`, `_with_bindings`; rewrote `_entry_point_bound_names`
  to assemble one unified binding-source list across all five forms before the seed+fixpoint pass;
  added the WR-G03 module-docstring paragraph naming the recognised forms and the four still
  unrecognised
- `tests/test_aa4_suite_analyser.py` - added four new synthetic controls (walrus, for-target,
  with-as, comprehension-target-not-connected); corrected the stale "Six synthetic controls" section
  comment to describe rather than count (same class WR-G04 already fixed once)
- `tests/test_aa4_suite_coverage.py` - added `_diagnostic_buckets` (named predicate, two floor
  constants), rewrote `test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name` to
  call it, added `test_a_collapsed_diagnostic_bucket_is_reported_by_the_gate_predicate`

No changes were made to `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` -- regenerated
twice and diffed byte-identical against the already-committed file both times.

## Decisions Made

See `key-decisions` in the frontmatter. In summary: WR-G03's widening is measured prospective
(zero live shape currently uses any of the three new binding forms; total crediting locations
unchanged 113→113); WR-G05's `named_but_not_driven` floor is pinned at its own observed ceiling of
0 with the limitation recorded as an accepted threat (T-5-197) rather than hidden; the governance
map needed no regeneration commit because nothing about coverage attribution changed.

## Deviations from Plan

### Auto-fixed Issues

None requiring a Rule 1/2/3 fix. One documentation correction beyond the plan's literal text:
the `# ---- Six synthetic controls` comment in `tests/test_aa4_suite_analyser.py` had gone stale
again since 05-15 (more than six controls already existed before this plan's own four additions);
rewritten to describe rather than count, consistent with WR-G04's own already-established fix for
the identical staleness class in the same file. This is a Rule 1 (bug/staleness) fix in the same
file this plan was already editing, not a scope expansion.

**Total deviations:** 1 minor documentation correction (Rule 1), committed as part of Task 1.
**Impact on plan:** None on behaviour or gate outcomes -- prose-only correction preventing the same
staleness class WR-G04 exists to remove from recurring in the file this plan also touched.

## Issues Encountered

None. The `named_but_not_driven` floor being pinned at 0 (its own current value, hence unable to
be tightened) is not an issue but a measured, honestly-recorded limitation -- see T-5-197 in the
plan's own threat register (disposition `accept`) and the key-decisions above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- WR-G03 and WR-G05 from `05-REVIEW-GAP.md` are both closed.
- The connectedness seed recognises five binding forms with a stated, test-pinned remaining bound;
  the diagnostic-bucket gate carries a floor claim proven to fail independently of the primary gate.
- The governance map plan 05-17 will read is byte-identical to what 05-15 committed: 75 codes, 0
  uncovered, no attribution changes from this plan.
- Suite ends green under both the default and offline-netblock invocations: 708 passed, 0 failed,
  identical count. `git status --porcelain` returns to the pre-plan baseline of 255 lines.
- Remaining open items from `05-REVIEW-GAP.md` per the phase's reconciliation record: CR-G02,
  CR-G03, WR-G06, WR-G07, WR-G08 (WR-G04 already closed by 05-15; WR-G01/WR-G02/CR-G01 already
  closed by 05-15).

## Self-Check: PASSED

- `tests/aa4_suite_coverage_analyser.py` - FOUND
- `tests/test_aa4_suite_analyser.py` - FOUND
- `tests/test_aa4_suite_coverage.py` - FOUND
- Commit `9e354c9694` - FOUND in `git log --oneline --all`
- Commit `1e65c23094` - FOUND in `git log --oneline --all`

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*
