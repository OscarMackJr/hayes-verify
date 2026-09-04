---
phase: 10-envelope-boundary-agreement
plan: 05
subsystem: testing, governance
tags: [decision-record, ast-governance, pytest, phase-close, verification]

# Dependency graph
requires:
  - phase: 10-envelope-boundary-agreement
    plan: 04
    provides: "The complete tests/test_portfolio_envelope_boundary_agreement.py surface (63 tests
      before this plan): the 8x5 degradation table, the AST field-set gate, the check-4
      unreachability legs, and the verdict-sweep-not-weakened regression -- everything this plan's
      decision record cites by name and everything the phase-close verification pass measures"
provides:
  - "10-BOUNDARY-DECISIONS.md -- D10-12's closed decision record: all four divergences with named
    enforcing tests, the three open-question resolutions, the deliberate asymmetry, the D10-09
    decline, GAP-1's evidence correction, and the D10-16 three-site disclosure"
  - "test_the_envelope_boundary_decision_record_cites_only_tests_that_exist -- the citation-
    resolution gate proving every test name the decision record cites resolves to a real,
    collected test, with both non-vacuity legs"
  - "The phase-closing verification record: full suite 1252 passed/0 failed, all seven -k
    selectors re-measured, surface integrity confirmed, Wave 2D preservation numbers unchanged"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Citation-resolution gate for a *document*: regex-extract every cited identifier from a
      planning artifact, AST-collect the real function names in the file the citations claim to
      name, assert the extracted set is a subset -- CLAUDE.md's threat-model rule made executable
      for prose rather than for code"

key-files:
  created:
    - ".planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md"
  modified:
    - "tests/test_portfolio_envelope_boundary_agreement.py"

key-decisions:
  - "No new judgement calls beyond transcribing D10-01 through D10-17's already-settled
    decisions into the decision record's required shape -- see Deviations for the one wording
    fix required to satisfy this plan's own literal grep acceptance criterion"

requirements-completed: [BOUNDARY-01, BOUNDARY-02, BOUNDARY-03]

# Metrics
duration: ~25min
completed: 2026-09-04
---

# Phase 10 Plan 05: Boundary Decisions Record and Phase-Close Verification Summary

**Wrote `10-BOUNDARY-DECISIONS.md` -- D10-12's dedicated, closed decision record -- and closed the
phase with a citation-resolution gate proving every test name it cites is real, plus a full
verification pass: 1252 passed, 0 failed (1188 pre-phase baseline + 64 in the phase's one new
file), all seven `-k` selectors matching their plan-stated predictions exactly, and Wave 2D's
protected-worktree baseline (7 modified tracked, 249 untracked) unchanged.**

## Performance

- **Duration:** ~25 min
- **Completed:** 2026-09-04T01:39:28Z
- **Tasks:** 2 completed
- **Files modified:** 2 (1 created, 1 modified)

## Accomplishments

- **Task 1** -- Wrote `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md`
  (199 lines): Section 1's four-divergence table (each row: divergence, direction chosen, why,
  named enforcing tests, all sourced from the actual shipped SUMMARYs, not from plan predictions);
  Section 2's three open-question resolutions (D10-06 collector scope, D10-04's `degenerate` fifth
  kind, literal verdict tokens), each cited to the plan that actually settled it; Section 3's
  deliberate, permanent `status_entries[0].get("value")` asymmetry with its allowlist constant and
  enforcing test named; Section 4's three "did not do" entries (`BLOCKING_RECORDED_STATUS` decline,
  no schema edit, the four excluded fields); Section 5's GAP-1 evidence correction, carried
  verbatim from `v2.0-MILESTONE-AUDIT.md`; Section 6's D10-16 three-site disclosure. Every
  acceptance-criteria grep passed on the first full run except one (see Deviations).
- **Task 2** -- Added `test_the_envelope_boundary_decision_record_cites_only_tests_that_exist` to
  `tests/test_portfolio_envelope_boundary_agreement.py`: locates the decision record via
  `_ENVELOPE_BOUNDARY_REPO_ROOT`, regex-extracts every `test_the_envelope_boundary_...` citation,
  AST-collects this file's own top-level `test_` function names, and asserts every citation
  resolves -- with both D10-14 non-vacuity legs (a synthetic document citing an invented name is
  reported unresolved; a synthetic document citing a real shipped name is not). Then ran the full
  phase-closing verification pass (below).

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Write 10-BOUNDARY-DECISIONS.md** -- `505e96fa89` (docs)
2. **Task 2: Ship the citation-resolution gate, close the phase with full verification** --
   `1fce235a7e` (test)

**Plan metadata:** captured in this SUMMARY plus the STATE.md/ROADMAP.md update commit that
follows.

## Files Created/Modified

- `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` -- new, 199 lines.
  D10-12's closed decision record: six sections (four divergences, three open questions, the
  deliberate asymmetry, what the phase declined/excluded, the GAP-1 correction, the D10-16
  disclosure), every `mitigate`-shaped claim naming its enforcing test per `CLAUDE.md` § Threat
  models.
- `tests/test_portfolio_envelope_boundary_agreement.py` -- added the citation-resolution gate
  (`_cited_envelope_boundary_test_names`, `_collected_test_function_names`, the real test with
  both non-vacuity legs) and `import re`. File collection: 63 -> 64.

## Phase-Closing Verification Pass (verbatim)

### Full suite

```
./.venv/Scripts/python.exe -m pytest -q
```
```
1252 passed in 231.18s (0:03:51)
```
**1188 pre-phase baseline + 64 tests in this phase's one new file = 1252.** No regression. This
run also re-observed the `test_stream_mutation_proof.py` flake plan 10-04 recorded as unreproduced
did **not** recur here -- this run is clean, 0 failed, consistent with every other independent run
of that file across this phase.

### `tests/test_portfolio_envelope_boundary_agreement.py` alone

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q
```
```
64 passed in 0.38s
```
Predicted **64 passed** (63 after plan 10-04, plus this task's citation gate) -- observed exactly
64. No reconciliation needed.

### Selector namespace -- all seven `-k` counts, re-measured against the live tree

| Selector | Pre-phase measured (D10-17) | Plan-stated prediction | Observed (this task, `--collect-only`) | Match? |
|---|---|---|---|---|
| `envelope_boundary` | 0 | 64 (63 + this task's gate) | **64/1252 collected** | yes |
| `degradation` | 0 | 40 (unchanged since plan 10-01) | **40/1252 collected** | yes |
| `field_read_set` | 0 | 5 (unchanged since plan 10-03) | **5/1252 collected** | yes |
| `check_4` | 0 | 11 (unchanged since plan 10-04) | **11/1252 collected** | yes |
| `verdict_sweep` | 0 | 1 (unchanged since plan 10-04) | **1/1252 collected** | yes |
| `duplicated_constants` | 0 | 1 (unchanged since plan 10-02) | **1/1252 collected** | yes |
| `relaxed_predicate` | 0 | 1 (unchanged since plan 10-01) | **1/1252 collected** | yes |

Every row matches its plan-stated prediction exactly -- no mismatch to reconcile. This closes
D10-17's own requirement applied to the whole phase at once (T-10-50).

### Surface integrity

```
git status --porcelain -- src tests schemas | grep -v '^?? '
```
Before Task 2's commit: `M tests/test_portfolio_envelope_boundary_agreement.py` (the one file this
task modifies; the other three declared code paths -- both production modules and
`tests/test_portfolio_certification_gate.py` -- were already committed by plans 10-02/10-03/10-04).
After Task 2's commit: **empty** -- the entire phase's five-plan code surface is committed and
clean.

```
git diff --quiet -- schemas && echo SCHEMAS_UNTOUCHED        # SCHEMAS_UNTOUCHED
git diff --quiet -- pyproject.toml && echo PYPROJECT_UNTOUCHED  # PYPROJECT_UNTOUCHED
```
Both exit `0` (D10-15, T-10-53).

```
git diff --quiet -- tests/test_portfolio_phase_governance.py tests/test_portfolio_purity.py \
  tests/test_portfolio_coverage_matrix.py tests/test_stream_anchor_reachability_guard.py \
  && echo PRIOR_TEST_FILES_UNTOUCHED
```
Exits `0` -- no prior-phase test file other than the one disclosed exception
(`tests/test_portfolio_certification_gate.py`, D10-16, landed in plan 10-02) was touched anywhere
in this phase (T-10-52).

```
git diff -U0 -- tests/test_portfolio_certification_gate.py | grep -E "^[+-][[:space:]]*assert"
```
Prints **nothing** -- re-asserted at this phase's own close, not merely cited from plan 10-02's
identical check at the moment of the edit (T-10-52's own enforcing check within this plan).

```
./.venv/Scripts/python.exe -m ruff check src/hayes_verify/portfolio_coverage_matrix.py \
  src/hayes_verify/portfolio_certification_gate.py \
  tests/test_portfolio_certification_gate.py \
  tests/test_portfolio_envelope_boundary_agreement.py
```
`All checks passed!` -- four explicit paths, no `--fix`, no directory argument (T-1-11).

### Wave 2D preservation

| | Phase-10-start (measured, plan 10-01's session) | This plan's close (measured) |
|---|---|---|
| Modified tracked (`^ M`) | 7 | **7** |
| Untracked (`^??`) | ~248-249 (249 confirmed at this plan's start) | **249** |

Both numbers unchanged across the whole five-plan phase. `git diff --diff-filter=D --name-only
HEAD~1 HEAD` after Task 2's commit lists nothing -- no file was deleted.

### Concurrent-process note (operational, not a phase defect)

While the full-suite run above was executing in the background, a second `python.exe` process
(`"C:\Users\OMack\AppData\Local\Programs\Python\Python312\python.exe" -m pytest -q`, i.e. bare
system Python, not `./.venv/Scripts/python.exe`) was observed running concurrently in this
environment, started at the identical wall-clock second. This process was not started by any
command in this plan's execution and its origin was not identified. Per T-10-55's accepted risk
(pinned `--basetemp=.pytest-temp`, two concurrent runs collide) and CLAUDE.md's interpreter-
binding rule (T-1-28), this was a genuine hazard window. **The observed result was not corrupted**:
the full-suite run above completed cleanly with `1252 passed, 0 failed` -- the exact predicted
count, with no collection errors, no `tmp_path`-related failures, and no interpreter-mismatch
symptoms (e.g. an import resolving to the sibling worktree). Both processes had exited by the time
this was checked (`Get-CimInstance Win32_Process -Filter "Name='python.exe'"` returned nothing).
Recorded here as an operational observation, not as a phase defect -- no test in this phase
detects or guards against another operator's concurrent shell (T-10-55 is `accept`-dispositioned
for exactly this reason).

## ROADMAP § Phase 10 Success Criteria -> What Discharges Each

1. **"A parametrized fixture test degrades every field... the four named divergences... are each
   closed in a stated direction, with the choice written down."** Discharged by
   `test_the_envelope_boundary_predicates_agree_on_every_degradation_case` (40 cases, plan 10-01,
   turned green by plan 10-02) plus `10-BOUNDARY-DECISIONS.md` § Section 1 (this plan) -- the
   "written down" half of this criterion specifically.
2. **"`BLOCKING_RECORDED_STATUS`'s check-4 arm... a named test asserts its unreachability for ruby
   and cpp3 rather than leaving that resting only on two `==` pins and a comment -- and a
   regression test pins the D9-05 verdict-token sweep's tuple values unchanged."** Discharged by
   `test_the_envelope_boundary_check_4_arm_is_structurally_unreachable_for_ruby_and_cpp3` (the
   structural single-route proof) and its driven companions
   (`::test_the_envelope_boundary_check_4_arm_still_fires_for_aa4_on_its_blocking_status`,
   `::test_the_envelope_boundary_check_4_arm_does_not_fire_for_ruby_or_cpp3_on_any_recorded_status`)
   plus `::test_the_envelope_boundary_verdict_sweep_is_not_weakened` (plan 10-04), recorded in
   `10-BOUNDARY-DECISIONS.md` § Section 4 entry 1.
3. **"A non-vacuity control... demonstrates the absence/emptiness sweep actually fires -- observed
   red before the fix, green after."** Discharged jointly by: the recorded pre-fix RED
   (`10-01-SUMMARY.md` § Pre-Fix RED Observation, 12 failed/28 passed, turned green by plan 10-02)
   as supporting evidence, and the shipped, continuously-collected non-vacuity controls themselves
   as the actual discharging mechanism (D10-13) --
   `::test_the_envelope_boundary_agreement_harness_catches_a_relaxed_predicate`,
   `::test_the_envelope_boundary_field_read_set_collector_fires_on_every_read_form` (and its two
   siblings), `::test_the_envelope_boundary_field_read_set_gate_fires_on_an_asymmetric_module_pair`,
   `::test_the_envelope_boundary_check_4_single_route_detector_fires_on_a_synthetic_second_route`,
   and this plan's own `::test_the_envelope_boundary_decision_record_cites_only_tests_that_exist`
   (its two in-body legs are the same pattern applied to the decision record itself).

## Decisions Made

No new judgement calls beyond transcribing the already-settled D10-01 through D10-17 decisions
into the decision record's required shape (Task 1) and implementing Task 2's action text verbatim
(the citation-resolution gate's shape, the verification commands, and their acceptance criteria
were all fully specified by `10-05-PLAN.md`).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `10-BOUNDARY-DECISIONS.md`'s genre-note paragraph quoted the two banned
section titles verbatim, tripping this plan's own literal grep acceptance criterion**

- **Found during:** Task 1's own acceptance-criteria verification, immediately after first
  writing the file.
- **Issue:** `grep -ci "NO RULING IS RECORDED\|What I did not do"` is required to return `0` --
  the check exists to prove this document does not import the pending-ruling genre. The genre-note
  paragraph explaining *why* this document does not copy `09-CERTIFICATION-RECOMMENDATION.md`'s
  two sections quoted both section titles verbatim as evidence of what was being avoided, which
  the literal grep pattern cannot distinguish from actually containing those sections. This is the
  same class of self-defeating literal-match plan 10-04 recorded twice (its own Deviations
  entries 1 and 2, against `_VERDICT_TOKEN_.*FRAGMENTS` and `stream_portfolio_envelope.schema.json`
  / `tmp_path`).
- **Fix:** Reworded the genre-note paragraph to describe both sections by their function ("a
  prominent no-ruling-yet banner" and "a closing section enumerating the actions the preparing
  agent deliberately withheld") rather than quoting their literal titles, preserving the exact
  same meaning without the literal substring match.
- **Verification:** `grep -ci "NO RULING IS RECORDED\|What I did not do"
  .planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` returns `0` after the
  edit; all other acceptance-criteria greps re-run and still pass (divergence names 13, requirement
  ids 3, distinct test names 8, open-question words 6, "declined" 2, exposure-overstatement 0,
  defence-in-depth 1, 198 lines, `git diff --quiet -- src tests schemas` exits 0).
- **Files modified:** `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md`.
- **Committed in:** `505e96fa89` (Task 1 commit -- the edit was made before that commit, so no
  separate commit was needed).

---

**Total deviations:** 1 auto-fixed (1 Rule 1 -- a wording fix confined to one prose paragraph in
the new decision document, no test logic or code touched).
**Impact on plan:** Confined entirely to the new document's own prose, before its first commit. No
scope creep; no production code, test logic, or prior-phase file touched.

## Issues Encountered

The concurrent-process observation recorded above under § Phase-Closing Verification Pass. No
other issues.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- **Phase 10 is complete on all three ROADMAP success criteria** (mapped explicitly above), all
  three requirements (BOUNDARY-01/02/03), and all five plans.
- The decision record (`10-BOUNDARY-DECISIONS.md`) is the durable, addressable artifact ROADMAP
  criterion 1's "written down" clause depends on, and is now itself protected by a continuous gate
  (this plan's citation-resolution test) against a future edit that names a test that does not
  exist.
- Full suite at phase close: **1252 passed, 0 failed** (1188 pre-phase + 64 new). No regression
  anywhere in the tree.
- Wave 2D's protected-worktree baseline (7 modified tracked, 249 untracked) is unchanged from this
  plan's start to its end.
- Phase 11 ("Controls That Actually Enforce") depends on this phase per ROADMAP § Phase 11
  ("overlapping edit surface -- `stream_portfolio_reader.py` and the certification gate both
  appear in this phase's checks too"). Nothing in Phase 10 touched `stream_portfolio_reader.py`,
  so that surface remains untouched ground for Phase 11 to open.

## Self-Check: PASSED

- `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` -- FOUND (confirmed
  via `git log` and file read).
- `tests/test_portfolio_envelope_boundary_agreement.py` -- FOUND, modified (confirmed via `git
  log` and file read).
- Commits `505e96fa89`, `1fce235a7e` -- both FOUND (`git log --oneline --all | grep <hash>` for
  each).
- `git status --porcelain -- src tests schemas | grep -v '^?? '` returns empty after Task 2's
  commit -- re-verified immediately before writing this SUMMARY.
- File collection = 64 passed; full suite = 1252 passed, 0 failed; all seven `-k` selectors
  measured live via `--collect-only` (64/40/5/11/1/1/1) -- all re-verified against live command
  output immediately before writing this SUMMARY, not quoted from memory.
- Wave 2D preservation (7 modified tracked, 249 untracked) -- re-counted immediately before
  writing this SUMMARY.

---
*Phase: 10-envelope-boundary-agreement*
*Completed: 2026-09-04*
