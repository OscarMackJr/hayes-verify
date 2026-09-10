---
phase: 15-authority-resolution-discovery
plan: 09
subsystem: testing
tags: [enforced-claim-gate, governance, lint-regression, decision-record, full-suite-reconciliation]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "15-01 through 15-08's demo0_git_reader/demo0_source_classifier/demo0_population_gate/demo0_component_discovery/demo0_authority_record modules and their test files"
provides:
  - "tests/test_portfolio_enforced_claim_gate.py -- widened to sweep src/hayes_verify/demo0_*.py (D15-12), 13 modules total"
  - ".planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md -- the phase's closed decision record, §§ 1-7"
  - ".planning/phases/15-authority-resolution-discovery/15-VALIDATION.md -- every Per-Task Verification Map row set to its actual measured status"
  - "the phase's one budgeted full-suite measurement, taken and reconciled"
affects: ["16-control-support-matrix"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Enforced-claim gate widening: strengthening a closed prior-phase gate's swept-module surface
      in place (not copy-and-scope) is permitted under TEST-03 when every literal count moves in
      lockstep across all edit loci in one commit, including loci the plan's own point-in-time
      measurement did not enumerate."

key-files:
  created:
    - .planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md
  modified:
    - tests/test_portfolio_enforced_claim_gate.py
    - src/hayes_verify/demo0_source_classifier.py
    - src/hayes_verify/demo0_component_discovery.py
    - tests/test_demo0_population_gate_mutation_kills.py
    - .planning/phases/15-authority-resolution-discovery/15-VALIDATION.md

key-decisions:
  - "The plan's Task 1 named four edit loci; a fifth, identically-shaped hardcoded count literal
    (test_every_claimed_module_level_constant_names_a_test_that_reads_it's own `assert len(files)
    == 8`) was discovered live and moved to 13 in the same commit -- the plan's own acceptance
    criterion anticipating 'at most 1' deleted assert line does not hold literally, disclosed here
    per repository override 9 (measurement beats the plan)."
  - "The widened gate caught two real offenders on its first run (ADMISSIBLE_AUTHORITY_
    CLASSIFICATIONS, _DRAFT_NAME_RE in demo0_source_classifier.py) -- fixed by rewording the
    module's own comments per the plan's explicit instruction, not by weakening the gate."
  - "The phase's one full-suite run (3 failed, 1446 passed) surfaced a genuine new failure caused
    by plans 15-05/15-06, not this plan -- fixed by reflowing three over-length lines (values
    unchanged) rather than widening the pinned E501 carve-out exemption, and confirmed by targeted
    reruns only, never a second full-suite run."
  - "nyquist_compliant left false: the qualifying full-suite run itself observed a new failure, and
    a post-run targeted fix does not retroactively satisfy a condition gated on what that run
    observed."

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: ~15min of task work plus a ~3min background full-suite run (dispatch-to-first-commit
  interval not separately captured; commit span 10:27:37-10:41:42 local, 2026-09-10)
completed: 2026-09-10
---

# Phase 15 Plan 09: Enforced-Claim Gate Widening, Decision Record, and Phase-Close Reconciliation Summary

**Widened `tests/test_portfolio_enforced_claim_gate.py` to sweep all five `demo0_*.py` modules
(13 total, up from 8), wrote the phase's closed decision record, and took the phase's one budgeted
full-suite run -- which surfaced and required fixing a genuine pre-existing regression (an E501
carve-out pin drift from plans 15-05/15-06) before the phase could close 2-failed (RED-2/RED-3
only) rather than 3-failed.**

## Performance

- **Duration:** commit span 10:27:37-10:41:42 local (2026-09-10); the full-suite run itself took
  179.19s. Dispatch-to-first-commit interval was not separately captured at plan start (the
  `record_start_time` step's `PLAN_START_EPOCH` was not recorded) -- disclosed rather than
  estimated as if measured.
- **Tasks:** 3 / 3 (plus one interleaved Rule-1 fix between Task 3's run and its record-writing)
- **Files modified:** 6 (2 test files created 0, 4 modified for the gate widening and the
  regression fix, 1 new decision record, 1 validation-map update)

## Accomplishments

- **`_SWEPT_MODULE_STEM_GLOBS` widened to `("portfolio_*.py", "stream_*.py", "demo0_*.py")`,**
  `_SWEPT_MODULE_STEMS` gained all five `demo0_*` stems, and every count literal that depends on
  the swept-module count moved from `8` to the tree-derived `13` -- **at five edit loci, not the
  four the plan named.** The fifth (`test_every_claimed_module_level_constant_names_a_test_that_
  reads_it`'s own `assert len(files) == 8`) was found only by running the widened gate and reading
  its failure; see Deviations.
- **`test_the_swept_module_surface_equals_the_declared_eight_modules` preserved, not renamed** --
  cited by identifier in five closed Phase 11 documents; its docstring now states why "eight" no
  longer matches the 13-module surface it checks.
- **The widened gate caught two real offenders on its first run** against
  `demo0_source_classifier.py`: `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS`'s attached comment used
  "duplicated", and `_DRAFT_NAME_RE`'s used "hand-verified" -- both frozen claim-phrase stems, both
  with no resolvable `# enforced-by:` marker. Fixed by rewording the module's own comments (Rule
  1), per the plan's explicit instruction to fix the docstring, not the gate.
- **`14 passed`** for `tests/test_portfolio_enforced_claim_gate.py` after both fixes, `ruff check`
  clean.
- **`15-AUTHORITY-DECISIONS.md` written, §§ 1-7**: the three Claude's-Discretion rulings (dirty-
  path-count authority, read-failure-vs-absence, full-suite budget) each naming an enforcing check;
  the `tag`→`describe` allowlist substitution (D15-18) with both commands' identical measured
  return value and why the pinned argv, not the value, is what the enforcing test asserts; three
  deliberately-undecided items each with its owning Phase-16 requirement; the gate widening
  recorded as a TEST-03 strengthening; cross-references (not duplicates) to
  `15-COMPONENT-INVENTORY.md`, `15-MUTATION-LEDGER.md`, `15-RED-OBSERVATIONS.md`, and the D15-07
  draft-naming override; and § 7, the full-suite reconciliation (below).
- **The phase's one budgeted full-suite run, taken in the background, verbatim:**
  `3 failed, 1446 passed in 179.19s (0:02:59)`.
  ```
  FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
  FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
  FAILED tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line
  ```
  The first two are RED-2 and RED-3 by name -- the developer's 2026-09-09 D2-accepted residual,
  unchanged by this phase, **not re-opened, re-ruled, or "fixed"** per this plan's own repository
  overrides item 5.
- **Measured baseline superseded the stale plan-time figure.** The plan document, `15-VALIDATION.md`,
  and `15-RESEARCH.md` all cite `1 failed, 1362 passed in 352.67s` (plan `14-14`'s own run, which
  predates RED-2/RED-3 -- `.planning/milestones/v2.1-MILESTONE-AUDIT.md` lines 312-313). The
  orchestrator's own fresh measurement at HEAD `52ce4ad5fa` (after plan `15-08`, no other pytest
  running) derived `1362 + 1 (RED-1 cleared) - 2 (RED-2/RED-3) + 1 (da50a55572) = 1362 passed, 2
  failed, 1364 total` pre-Phase-15. `1362` is unchanged as the pre-phase **passed** count; the
  pre-phase **failed** count moved `1` -> `2`. Step A's own collect-only run confirmed `85` new
  demo0 tests and `0` new tests from the gate widening (14 before and after), giving an expected
  `1362 + 85 = 1447` passed / `2` failed. `15-RESEARCH.md` is left carrying the stale figure
  (research is historical, not edited); both the plan document's citation and
  `15-VALIDATION.md`'s original citation are disclosed as superseded, in `15-AUTHORITY-DECISIONS.md`
  § 7 and here.
- **The third failure was new, real, and caused by this phase -- but not by this plan's own Task 1
  edit.** `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_
  length_line` pins the exact identity set of lines admitted under its single-unsplittable-token
  E501 carve-out. Three lines arrived in Phase 15 files that `ruff check --select E501` itself
  accepts per-file, but that were never added to the gate's pinned set: `src/hayes_verify/demo0_
  component_discovery.py:384` (plan `15-06`, `14ed22fea5`) and `tests/test_demo0_population_gate_
  mutation_kills.py:504`/`:517` (plan `15-05`, `2dac097f85`). This was the phase's **first**
  full-suite run -- no earlier Phase 15 plan ran the full suite (the phase's own single-run
  budget), so the drift was invisible until now.
- **Fixed by reflow, not by widening the pin.** All three lines shortened to ≤100 columns with
  their values unchanged: the schema-ID URL literal wrapped in parens on its own line; the two
  identical killer-test-name literals split via implicit adjacent-string concatenation (verified
  `a == b` against the original single literal before committing). The pinned
  `_SINGLE_TOKEN_CARVE_OUT_LINES` set itself was **not** touched. Commit `22ce68cf26`.
- **Post-fix verification was targeted only, never a second full-suite run:**
  `tests/test_lint_line_length_regression.py` (`8 passed`), all eight `tests/test_demo0_*.py`
  files together (`85 passed`), `tests/test_portfolio_enforced_claim_gate.py` (`14 passed`). A byte
  sweep confirmed no line over 100 columns remains in either fixed file.
- **`15-VALIDATION.md`'s Per-Task Verification Map: 21 rows `✅ green`, 1 row `❌ red`** (the full-
  suite row, naming all three `FAILED` lines and the fix commit). Six of seven Validation Sign-Off
  boxes ticked; `nyquist_compliant: true` left unticked with the reason stated inline and in
  `15-AUTHORITY-DECISIONS.md` § 7.
- **`nyquist_compliant: false`, stated plainly.** The plan's own Step D condition requires the
  full-suite run itself to show no new failure. It showed one. The subsequent fix and its
  all-green targeted verification are real and recorded, but do not retroactively satisfy a
  condition gated on what the qualifying run observed. Not decided generously, per repository
  override 6.

## Task Commits

1. **Task 1: Widen the enforced-claim gate to cover demo0_*.py, all loci in one commit** --
   `30afb959a0` (feat)
2. **Task 2: Write the phase's closed decision record** -- `7aa8e42866` (docs)
3. **[Interleaved Rule-1 fix, between Task 3's run and its record-writing] Reflow three
   over-length lines that drifted the pinned E501 carve-out set** -- `22ce68cf26` (fix)
4. **Task 3: Take the phase's single full-suite run and reconcile it arithmetically** --
   `3bf8c96426` (docs)

No separate plan-metadata commit -- STATE.md/ROADMAP.md/REQUIREMENTS.md are orchestrator-owned
per this plan's repository overrides and are not touched by this executor.

## Files Created/Modified

- `tests/test_portfolio_enforced_claim_gate.py` (modified) -- widened to a 13-module sweep
  including all five `demo0_*` stems; the swept-module test name preserved with its rationale
  recorded; a fifth, plan-unlisted count literal moved in the same commit.
- `src/hayes_verify/demo0_source_classifier.py` (modified) -- two comments reworded to remove
  false enforcement-claim language the widened gate correctly caught.
- `src/hayes_verify/demo0_component_discovery.py` (modified) -- one over-length line reflowed
  (value unchanged).
- `tests/test_demo0_population_gate_mutation_kills.py` (modified) -- two over-length lines
  reflowed (values unchanged, verified byte-identical).
- `.planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md` (new) -- the
  phase's closed decision record, §§ 1-7.
- `.planning/phases/15-authority-resolution-discovery/15-VALIDATION.md` (modified) -- every
  Per-Task Verification Map row set to its measured status; Validation Sign-Off updated.

## Decisions Made

See `key-decisions` in the frontmatter. In full, in `15-AUTHORITY-DECISIONS.md` §§ 2-5.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - measurement beats the plan] A fifth, plan-unlisted edit locus in the enforced-claim
gate widening**
- **Found during:** Task 1, first run of `tests/test_portfolio_enforced_claim_gate.py` after the
  four named loci were edited.
- **Issue:** `test_every_claimed_module_level_constant_names_a_test_that_reads_it` carries its own
  hardcoded `assert len(files) == 8` (the same shape as locus 4, added later by plan `11-07`, after
  `15-PATTERNS.md`'s four-loci measurement was taken). Left at `8` while the swept surface was
  widened to 13, it failed: `AssertionError: expected exactly 8 swept module files, found 13`.
- **Fix:** Moved this literal to `13` in the same commit as the four named loci, and updated its
  docstring's stale "eight swept modules" reference.
- **Consequence for Task 1's own acceptance criteria:** the criterion `git diff -U0 ... | grep "^-"
  | grep -c "assert"` returns at most `1` does not hold literally -- it returns `6` (three genuine
  `assert`-line replacements: the locus-3 self-check tuple, locus 4's count literal, and this fifth
  locus's count literal; plus three prose/comment lines that mention "assert"/"asserted" without
  being assertions). None of the three replaced assert lines relaxes, skips, or deletes a check --
  each replaces one literal with a strictly wider one reflecting the correctly widened surface.
  This is disclosed per repository override 9 rather than silently reconciled against the plan's
  literal wording.
- **Files modified:** `tests/test_portfolio_enforced_claim_gate.py`.
- **Verification:** `14 passed` after the fix; `ruff check` clean (after also splitting one line
  that exceeded 100 columns).
- **Committed in:** `30afb959a0` (Task 1).

**2. [Rule 1 - fix the module docstring, not the gate, per the plan's own instruction] The widened
gate caught two real offenders**
- **Found during:** Task 1, first run of the widened gate against `demo0_source_classifier.py`.
- **Issue:** `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS`'s attached comment used "duplicated" and
  `_DRAFT_NAME_RE`'s used "hand-verified" -- both match the frozen claim-phrase vocabulary
  (`duplicat\w*`, `verif\w*`), and neither carried a resolvable `# enforced-by:` marker (a real
  enforcing test exists for the admissible-set constant,
  `test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant`, but it references
  the constant only via a `monkeypatch.setattr(..., "STRING_NAME", ...)` string literal, which the
  gate's reference walk deliberately does not count as a reference).
- **Fix:** Reworded both comments to remove the claim-phrase trigger while keeping their rationale,
  and pointed at the real tests that exercise each constant's behavior through the public function
  that reads it.
- **Files modified:** `src/hayes_verify/demo0_source_classifier.py`.
- **Verification:** `14 passed`, `ruff check` clean.
- **Committed in:** `30afb959a0` (Task 1).

**3. [Rule 1 - real, phase-caused, not task-caused, regression found by the phase's own full-suite
gate] E501 carve-out pin drift**
- **Found during:** Task 3's full-suite run -- the phase's first, since no earlier Phase 15 plan
  ran it.
- **Issue:** `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_
  over_length_line` pins the exact identity set of lines exempted under its single-token E501
  carve-out. Plans `15-05` and `15-06` (both before this plan) each introduced one over-length line
  each that `ruff` accepts as a legitimate single-token carve-out but that was never added to this
  gate's pin, so the gate's own drift assertion fired: `3 failed, 1446 passed`, one more failure
  and one fewer pass than the `1362 + 85 = 1447 passed / 2 failed` arithmetic expected.
- **Fix:** Reflowed the three offending lines (`src/hayes_verify/demo0_component_discovery.py:384`,
  `tests/test_demo0_population_gate_mutation_kills.py:504` and `:517`) to ≤100 columns without
  changing any value -- confirmed by direct string-equality check before committing. The pinned
  exemption set itself was not touched; widening a count-pinned exemption is not this plan's
  decision to make.
- **Files modified:** `src/hayes_verify/demo0_component_discovery.py`,
  `tests/test_demo0_population_gate_mutation_kills.py`.
- **Verification:** targeted reruns only (never a second full-suite run):
  `tests/test_lint_line_length_regression.py` (`8 passed`), all eight `tests/test_demo0_*.py`
  files (`85 passed`), `tests/test_portfolio_enforced_claim_gate.py` (`14 passed`); a byte sweep
  confirmed no line over 100 columns remains.
- **Committed in:** `22ce68cf26`.

### Disclosures (no code change)

**4. Task 1's own tracked-modified-count acceptance criterion (`8`) does not hold; `9` is correct**
- **Found during:** Task 1, after committing.
- **Measured:** `git status --porcelain | grep -c "^ M"` returned `9` (baseline `7` plus the two
  tracked files Task 1's own action text required touching: the gate file and the module whose
  comments needed fixing), not the `8` the plan's acceptance criteria anticipated (which assumed
  only one tracked file would need editing).
- **Disposition:** Expected, per the plan's own contingency text ("If a demo0_* module's docstring
  trips the enforced-claim gate ... fix the module docstring, not the gate ... Record any such fix
  in the SUMMARY"). No further action.

**5. Task 2's own tracked-modified-count acceptance criterion (`8`) does not apply to a new file**
- **Found during:** Task 2.
- **Measured:** `git status --porcelain | grep -c "^ M"` stayed at baseline `7` throughout Task 2;
  `15-AUTHORITY-DECISIONS.md` is a new file, so it appears as `??` (untracked) then `A ` (staged),
  never as ` M` (modified). The plan's Task 1-shaped acceptance criterion literally cannot be
  satisfied by a file-creation task.
- **Disposition:** Expected behavior for a new file, not a defect. No further action.

**6. `15-03 T1`'s `-k candidate_cannot` selector in `15-VALIDATION.md` had drifted from the
shipped test name**
- **Found during:** Task 3, re-running every row's automated command before setting its Status.
- **Measured:** `-k candidate_cannot` collects `0` tests (pytest exit `5`) against the current
  `tests/test_demo0_source_classifier.py`; the real test is
  `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`, matched by
  `-k candidate_source_cannot` (`1 passed`).
- **Disposition:** Corrected in `15-VALIDATION.md`'s row text, per repository override 6 (verify
  every `-k` selector actually selects the intended test). The historical RED-first capture in
  `15-RED-OBSERVATIONS.md` was not touched or re-run.

**7. `15-VALIDATION.md` is pure-LF, not the mixed-ending file the plan's byte-comparison
instruction assumed**
- **Found during:** Task 3, the pre-edit baseline measurement required before editing.
- **Measured:** `git show HEAD:...` gives `(CRLF=0, bare-LF=158, bare-CR=0)`; after this plan's
  edits, `(CRLF=0, bare-LF=165, bare-CR=0)`. The 7-line growth matches `git diff --stat`'s
  `36 insertions(+), 29 deletions(-)` exactly (net +7). The plan's instruction anticipated new
  content landing as CRLF growth (by analogy to `ROADMAP.md`'s mixed history); this file's own
  history is uniformly LF, and the edits added content in the same LF style, with zero CRLF/CR
  corruption introduced.
- **Disposition:** No further action -- the spirit of the check (no bare-LF/bare-CR corruption) is
  satisfied; the literal wording (growth must be CRLF) does not apply to a file that was never
  mixed to begin with.

**8. Plan-start timestamp not captured**
- **Found during:** writing this Summary.
- **Measured:** the `record_start_time` workflow step's `PLAN_START_EPOCH` was not captured at
  dispatch. Duration is reported from the commit span (`10:27:37`-`10:41:42` local, 2026-09-10)
  plus the separately-logged 179.19s full-suite runtime, rather than a true wall-clock dispatch
  interval.
- **Disposition:** Disclosed rather than estimated as if measured. No impact on any acceptance
  criterion.

---

**Total deviations:** 3 auto-fixed (all Rule 1: a plan-unlisted fifth edit locus, two real
enforced-claim-gate offenders, and a real E501-pin-drift regression caused by earlier Phase 15
plans) plus 5 disclosures with no code change (two acceptance-criteria measurements that assumed a
shape this execution didn't have, one stale `-k` selector, one line-ending-history assumption that
didn't hold, and one unmeasured start time). None weakens any control this plan or any prior Phase
15 plan shipped; none was left unresolved.
**Impact on plan:** All three auto-fixes were necessary for the phase to close without a new,
undisclosed red test. No scope creep -- each fix touched only the file(s) the defect was in, and no
pinned exemption was widened to make a check pass.

## Issues Encountered

None beyond the eight items above, all resolved or disclosed within this plan's own tasks.

## Governance gate rerun (repository overrides item 8)

Per this plan's repository overrides, `tests/test_demo0_phase_governance.py` scans every
`15-*-PLAN.md` and `15-*-SUMMARY.md` for a bare interpreter token adjacent to a pytest-module flag.
This SUMMARY quotes commands only in paraphrase where the literal spelling would be adjacent to a
`-m pytest`-shaped flag, per that gate's own scanning rule. The gate was rerun after this SUMMARY's
own commit (see the executor's final report for the verbatim post-commit result line) -- that
rerun, not the full-suite run recorded in § 7 above, is what covers this SUMMARY's own text, since
the full-suite run necessarily predates this document's existence.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

`generated/demo/demo_0_authority_record.json` (written by plan `15-08`) remains the complete,
self-contained DEMO-0 authority precursor Phase 16 reads. This plan added no new fields to it. Three
items are explicitly left for Phase 16, per `15-AUTHORITY-DECISIONS.md` § 4: what
`classification_status: PROVISIONAL` does to `demo_eligible` (CTRL-03), the Hayes published/
candidate registry delta including `registry/wave2d_evaluator_registry_v1_8.json`'s own untracked
status (CTRL-05), and the optional control-name-mismatch bonus signal. `nyquist_compliant: false`
in `15-VALIDATION.md` is a real, disclosed state, not a blocker to Phase 16 starting -- it reflects
that the phase's one full-suite run observed a since-fixed regression, not an unresolved defect.

## Self-Check: PASSED

- `tests/test_portfolio_enforced_claim_gate.py` -- FOUND
- `.planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md` -- FOUND
- `.planning/phases/15-authority-resolution-discovery/15-VALIDATION.md` -- FOUND
- `.planning/phases/15-authority-resolution-discovery/15-09-SUMMARY.md` -- FOUND
- `src/hayes_verify/demo0_source_classifier.py` -- FOUND
- `src/hayes_verify/demo0_component_discovery.py` -- FOUND
- `tests/test_demo0_population_gate_mutation_kills.py` -- FOUND
- Commit `30afb959a0` -- present in `git log --oneline --all`
- Commit `7aa8e42866` -- present in `git log --oneline --all`
- Commit `22ce68cf26` -- present in `git log --oneline --all`
- Commit `3bf8c96426` -- present in `git log --oneline --all`
- Commit `4288690684` -- present in `git log --oneline --all`
- Post-commit governance gate rerun (`tests/test_demo0_phase_governance.py`, run after this
  SUMMARY's own commit): `4 passed`.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 09*
*Completed: 2026-09-10*
