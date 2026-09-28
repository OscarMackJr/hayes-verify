# Phase 28 -- Deferred Items

Logged by the 28-03 executor per the SCOPE BOUNDARY rule (out-of-scope discoveries are logged
here, never auto-fixed). Nothing in this file has been fixed by this session.

## DI-28-03-01: `test_demo1a_profile_ancestry.py`'s Phase 23 completeness test does not account
for Phase 28's own `demo1a_`-prefixed test files

**Discovered during:** 28-03 Task 3's wave-merge sampling run of `tests/test_demo1a_profile_ancestry.py`
(28-03-PLAN.md Task 3 action step; 28-RESEARCH.md's own recommended sampling list).

**Symptom:** `tests/test_demo1a_profile_ancestry.py::test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
fails at this repository's real HEAD:

```
AssertionError: frozenset({'tests/test_demo1a_w1_diagnosis.py'})
assert frozenset({...}) <= frozenset({...})
  Extra items in the left set:
  'tests/test_demo1a_w1_diagnosis.py'
```

**Root cause.** That test (T-23-52) asserts that every `demo1a_`-namespaced path measured at HEAD,
outside Phases 20-22, is a member of
`ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS | ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
(`src/hayes_verify/demo1a_profile_ancestry.py`). Both sets are historically scoped through Phase
27 (each is populated by name in that module's docstring, phase by phase, stopping at 27). Phase
28 committed `tests/test_demo1a_w1_diagnosis.py` (28-01, commit `29f47a91e6`), a
`demo1a_`-prefixed test file, matching `DEMO1A_ARTIFACT_PATH_PATTERNS`'s
`^tests/test_demo1a_[^/]+[.]py$` shape but a member of neither declared set. The completeness
test therefore fails: it was written under the (now-superseded) assumption that nothing beyond
Phase 27 would add a `demo1a_`-namespaced file without extending one of those two sets.

**This predates 28-03 and is not caused by 28-03's own change.** 28-01-SUMMARY.md's own "Issues
Encountered" section lists the pytest runs that session performed (`9 passed` / `4 passed` for the
new tests, plus `phase-governance 8, profile boundaries 23, line-length regression 8`) --
`tests/test_demo1a_profile_ancestry.py` was never run in that session, so the regression it
introduced was never observed until 28-03's Task 3 ran it as part of its own required wave-merge
sampling. Confirmed independently: `git show 29f47a91e6 --stat` shows only
`tests/test_demo1a_w1_diagnosis.py` (new) and `tests/test_demo1a_profile_records.py` (modified);
neither `demo1a_profile_ancestry.py` nor `test_demo1a_profile_ancestry.py` was touched by 28-01,
28-02 or 28-03.

**28-03's own new file makes the same failure mode worse once committed.**
`tests/test_demo1a_phase28_governance.py` also matches `^tests/test_demo1a_[^/]+[.]py$` and is
also outside both declared sets. Once this plan's Task 3 commit lands, the failing assertion's
left-hand set becomes `frozenset({'tests/test_demo1a_w1_diagnosis.py',
'tests/test_demo1a_phase28_governance.py'})` -- two extra items instead of one. This executor did
not suppress or work around that; it is disclosed here and in 28-03-SUMMARY.md verbatim.

**Why this executor did not fix it.** Two candidate fixes exist, and both are out of this plan's
scope and carry architectural weight this executor is not authorised to decide unilaterally:

1. **Widen `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`** (`src/hayes_verify/demo1a_profile_ancestry.py`)
   to include Phase 28's two files, bumping its `_require_cardinality` pin from 34 to 36. This is
   a `src/` change, and 28-03-PLAN.md's own objective states "No `src/` change (H9)" for this
   plan. It also directly contradicts 28-RESEARCH.md's own Pitfall 3 ("Widening
   `demo1a_profile_ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` for Phase 28...
   don't; the set is closed and historically scoped"), and that pitfall's own reasoning was
   written for the *ancestry predicate* (`is_phase_twenty_four_to_twenty_seven_path`), which
   genuinely does not need it -- but did not anticipate this *separate*, stricter completeness
   test (T-23-52), which does need one of the two sets widened, or a new one added, for Phase 28
   to pass it.
2. **Add a new, Phase-28-scoped declared-path set** (e.g. `PHASE_TWENTY_EIGHT_DEMO1A_PATHS`) and
   extend `test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`'s
   own OR-clause to include it. This edits a Phase-23-owned, cardinality-pinned test file
   (`tests/test_demo1a_profile_ancestry.py`) not named in any of 28-03's, 28-04's, 28-05's or
   28-06's `files_modified` lists (checked directly against all four plan files in this phase).

Either fix is a genuine design decision (does Phase 28 get its own declared-path set mirroring
the Phase 20/21/22/23/24-27 progression, or does the Phase 23 completeness invariant get
explicitly re-scoped to admit later phases) -- Rule 4 territory (architectural change), not a
Rule 1-3 auto-fix, and neither plan in this phase's wave set currently owns it.

**Verification run (this session, 2026-09-27), for the record:**
```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_ancestry.py
```
`1 failed, 24 passed in 272.91s` -- the one failure is exactly
`test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`,
named above.

**Not affected (checked this session):** `tests/test_demo1a_profile_boundaries.py` (`23 passed`),
`tests/test_demo1a_phase_governance.py` (`8 passed`), `tests/test_lint_line_length_regression.py`
(`8 passed`).

**Recommended next step:** a small gap-closure task, dispatched by the orchestrator with an
explicit ruling on which of the two fixes above to take (or a third option), scoped to
`src/hayes_verify/demo1a_profile_ancestry.py` and/or `tests/test_demo1a_profile_ancestry.py`
alone -- outside this phase's currently planned wave set (28-01 through 28-06 none currently
declare either file).

### Resolution (orchestrator, 2026-09-27)

**Developer ruling (verbatim selection, via the orchestrator's own AskUserQuestion in the main
session on 2026-09-27):** "Test-only Phase 28 set".

**Applied in commit `a4fca61c79`** (touches only `tests/test_demo1a_profile_ancestry.py`, +18/-0):
`PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS` names the three Phase 28 files
(`tests/test_demo1a_w1_diagnosis.py`, `tests/test_demo1a_phase28_governance.py`,
`tests/test_demo1a_w1_gate_record.py`). T-23-52 asserts that the set has 3 members and that all
three are tracked at HEAD, and adds the set to its accepted union. No `src/` file changed, and
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` is not widened.

**Measured by the orchestrator:** before the fix, `1 failed, 24 passed in 265.22s`, with extra
items exactly the two then-committed Phase 28 test files. After it, `25 passed in 269.61s`.
`tests/test_lint_line_length_regression.py`: `8 passed`. Ruff is clean.

**Orchestrator inference, not ruled:** 28-RESEARCH.md § Declared-Paths said that a new
`demo1a_`-prefixed file "needs no declaration there at all". That holds for the ancestry predicate,
but not for T-23-52's completeness check. Future phases that add a `tests/test_demo1a_*.py` file
will meet the same check.

## DI-28-SUITE-01: the `origin/main` reflog is empty; 4 full-suite failures follow from it

**Found by:** the orchestrator's phase-gate full-suite run on 2026-09-27, `6 failed, 4123 passed,
1 skipped in 5038.59s (1:23:58)`. The log is in the session scratchpad.

**Accepted residuals (not new):** DI-26-01
(`test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`)
and DI-26-02
(`test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`),
both `V3_0_ACCEPTED_RESIDUAL`, the same as in Phase 27's certifying run.

**New failures (4):**
- `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` (`assert None is not None` on `newest_reflog_entry`)
- `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` (`all_layers_hold` is False)
- `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` (the reflog line has no identity segment)
- `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`. The committed
  `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` has the `REF` layer `"holds": true`, and the
  fresh build computes `false`; the first differing byte is at index 4381, `t` versus `f`.

**Measured:**
- `.git/logs/refs/remotes/origin/main` is 0 bytes, with mtime `2026-09-27 13:40:06.88 -0400`.
- Every file and directory under `.git/logs/refs/remotes/origin/` shares that same second.
- `git rev-parse origin/main` is still `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, and the ref-value
  assertion passed, so no fetch moved the ref.
- 13:40:06 is the commit time of `3e39b43f9e` ("docs(28): research phase and add validation
  strategy", made in the plan-phase session). That is before any Phase 28 execution commit; the
  first is `29f47a91e6` at 15:00:35.
- Phase 28 changed no `src/` file and wrote nothing under `.git`.

**Orchestrator inference, not ruled:** git's automatic housekeeping (auto-gc / reflog expiry) ran
during that commit and emptied the remote-tracking reflogs. The pinned fetch entry dates from
2026-08-27, 31 days earlier.

**Not fixed.** The test's docstring says the response to a red is a dated supersession record,
never an edit to `PINNED_ORIGIN_MAIN_NEWEST_REFLOG`. A reflog entry cannot be recreated without
fabricating it. What to do is the developer's decision.

## D28-06 review loop closure (developer ruling, 2026-09-27)

**Context.** Three review rounds on the D28-06 no-write checks produced 1, 2 and 3 Criticals. Each
round's Criticals were bypasses available only to test code written on purpose to evade the checks
(`28-REVIEW.md`, `28-REVIEW-2.md`, `28-REVIEW-3.md`).

**Developer ruling (verbatim selection, via the orchestrator's own AskUserQuestion in the main
session on 2026-09-27):** "Fix 3, then close". The option as offered read: one last bounded round
fixing R3-CR-01/02/03, R3-WR-01 and R3-WR-02; narrow the diagnosis record's claim to "accidental
writes"; record deliberately adversarial test code as an `accept` threat row with rationale; then
one verification-only review, with no open-ended hunting.

**Applied:** fix round 3, commits `64506cfac5`, `1a6fcfcb58`, `545b3c389d`, `aa6a24e937` and
`8c41119298`, reported in `28-REVIEW-FIX-3.md`.

**Accepted residual (for the Phase 28 threat register and `28-SECURITY.md`):**

| Threat ID | Category | Component | Disposition | Rationale |
|-----------|----------|-----------|-------------|-----------|
| T-28-48 | Tampering | Phase 28 test code written deliberately to evade the D28-06 no-write checks and write into `../ems` or this repository | accept | The checks guard against accidental writes by Phase 28 tests: the runtime refusals in `_throwaway_git` / `_init_throwaway` (`_protected_root_refusal`, `_git_argument_refusal`, recomputed `_protected_roots()`), and the static sweeps in `tests/test_demo1a_phase28_governance.py` over named call shapes, imports, fixtures and patch targets. A static check of arbitrary Python cannot be made complete against adversarial source; three review rounds showed each closed class exposing the next. The developer ruled to accept this residual (ruling above). `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` states the bounded claim. |

**Held for the developer (not applied):** R3-WR-01's follow-on. The now-unused, subject-aware
`is_phase_twenty_eight_commit` keeps its two pinned loose-rule tests. The proposed change is in
`28-REVIEW-FIX-3.md` § Held.
