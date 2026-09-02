---
phase: 07-stream-evidence-readers
plan: 10
subsystem: governance
tags: [D7-02, T-1-28, T-7-12, T-7-16, T-7-52, checkpoint-record, human-ruling]

requires:
  - phase: 07-stream-evidence-readers plans 01-09
    provides: "the full read-only reader (schemas, provider, three adapters, portfolio reader) and tests/test_stream_phase_governance.py as built by plans 07-03/07-06/07-09"
provides:
  - ".planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md -- the prepared, non-binding D7-02 recommendation"
  - "tests/test_stream_phase_governance.py extended with the interpreter-binding gate (10 Phase-7 plans) and the two recommendation gates (presence + anti-fabrication, with a mandatory non-vacuity control)"
  - "This SUMMARY.md itself -- the artifact recording Task 3's checkpoint as NOT PERFORMED, per CLAUDE.md's 'if a checkpoint has not been performed, the correct record is that it has not been performed'"
affects: []

tech-stack:
  added: []
  patterns:
    - "Invocation/_python_invocations/_bare_python_invocations imported from test_d8_closure_interpreter_binding by bare module name (import, never copy); Phase 7's own scoping constants (_PHASE_SEVEN_DIR, _PLAN_GLOB, _EXPECTED_PLAN_COUNT=10) declared locally rather than widening Phase 6's seven-plan constants"
    - "Ruling-marker detector tokens (approved/declined/ruled/DEVELOPER RESPONSE (VERBATIM)/RULING NOT PERFORMED) assembled from fragments at module level, mirroring _assemble_directive/_control_as_embedded_in_source, so this gate's own file never carries a contiguous literal match for what it scans -- with a mandatory non-vacuity control proving the detector fires against a synthetic offender built from every assembled token before it is trusted to assert an absence"

key-files:
  created:
    - .planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md
  modified:
    - tests/test_stream_phase_governance.py

key-decisions:
  - "The recommendation document's own frontmatter originally read 'non-auto-approvable' (matching 01-INSPECTION-RECOMMENDATION.md's own precedent phrasing) but was rewritten before Task 2's gate ran, because the gate's own approval-word detector (stem 'approv') would otherwise have flagged this plan's own legitimate document as carrying an approval word -- the same class of mid-task self-trip 06-06-SUMMARY.md records for its two recommendation documents and the literal RULING NOT PERFORMED marker"
  - "Task 3 (checkpoint:human-verify, gate=\"blocking\") was NOT performed in this execution session. Per CLAUDE.md's Human checkpoints rule, an executing agent may prepare a recommendation and may never rule, and workflow.auto_advance does not apply to this gate regardless of its configured value. No ruling is recorded anywhere in this document or in the recommendation itself."
  - "REQUIREMENTS.md is left untouched -- ADAPT-01 and REF-01 are requirements this plan contributes to, not completes; completion is settled at phase verification, which cannot conclude while this blocking checkpoint is outstanding (per this plan's own bookkeeping instruction)"

requirements-completed: []

duration: ~45min
completed: 2026-09-02
---

# Phase 7 Plan 10: Anchor-Fragility Recommendation And Interpreter-Binding Gate Summary

**One-liner:** The D7-02 anchor-fragility recommendation is written and gated (presence + anti-fabrication, both with re-run evidence), the Phase-7-wide interpreter-binding gate closes T-1-28 over all ten plan documents, and Task 3's blocking human checkpoint is genuinely left NOT PERFORMED -- no ruling authored, none inferred, none recorded, anywhere.

**Note on requirements:** Per this plan's own frontmatter and the orchestrator's bookkeeping rule,
`ADAPT-01` and `REF-01` are requirements this plan *contributes to*, not ones it completes.
`REQUIREMENTS.md` is left untouched (no `[x]` marks). ROADMAP.md is left recording 9/10 plans
complete, not 10/10, because Task 3 -- this plan's own blocking checkpoint -- has not been
performed. Phase 7 cannot close on ROADMAP criterion 4 (or on the plan-level "all ten tasks
complete") until a developer genuinely rules on, or genuinely declines to rule on, the question in
section 5 of the recommendation document.

## Performance

- **Duration:** ~45 min
- **Tasks:** 2 of 3 performed (Task 3 is the blocking checkpoint; see below)
- **Files created:** 1 (`07-ANCHOR-FRAGILITY-RECOMMENDATION.md`); files modified: 1
  (`tests/test_stream_phase_governance.py`)

## Accomplishments

- **Task 1** (commit `5ff1f60fc5`): `.planning/phases/07-stream-evidence-readers/07-ANCHOR-
  FRAGILITY-RECOMMENDATION.md` authored -- a prepared, non-binding recommendation, in the form
  `01-INSPECTION-RECOMMENDATION.md` and `06-D4-15-RECOMMENDATION.md` established. States the
  measured Ruby/C++ no-ref fragility with every fact re-run at execution time (§ below), the AA4
  contrast (anchored by the real `v1.0.1` tag), the consequence of the anchoring worktree being
  removed or pruned, that no ref was created and why (naming the two existing enforcing checks that
  make that statement checkable), the local-anchor-refs option presented neutrally, and a closing
  section stating that no outcome is recorded in the document and none ever will be, regardless of
  what is eventually recorded at the checkpoint this plan's Task 3 carries.
- **Task 2** (commit `d3d0da2526`): `tests/test_stream_phase_governance.py` extended with four new
  tests (7 -> 11 passed in that file): the interpreter-binding gate
  (`test_no_phase_seven_plan_invokes_a_bare_python`,
  `test_every_phase_seven_plan_contributes_at_least_one_bound_invocation`) scoped locally to Phase
  7's own ten plans via `_PHASE_SEVEN_DIR`/`_PLAN_GLOB`/`_EXPECTED_PLAN_COUNT = 10`, importing
  `Invocation`/`_python_invocations`/`_bare_python_invocations` from
  `test_d8_closure_interpreter_binding` rather than copying them (confirmed:
  `grep -c "def _python_invocations\|def _bare_python_invocations"` on this file prints `0`); and
  the two recommendation gates
  (`test_the_anchor_recommendation_states_the_fragility_and_the_action_not_taken`,
  `test_the_anchor_recommendation_records_no_ruling`), the second carrying a mandatory non-vacuity
  control that proves its detector fires against a synthetic offender before trusting it to assert
  an absence in the real document.
- **Task 3 -- NOT PERFORMED.** See the dedicated checkpoint section below. No ruling was sought,
  none was given, and none is recorded.

## Task Commits

1. **Task 1: Author the prepared anchor-fragility recommendation** -- `5ff1f60fc5` (docs)
2. **Task 2: The interpreter-binding and recommendation gates** -- `d3d0da2526` (test)
3. **Task 3: Present the anchor-fragility recommendation to the developer** -- NOT PERFORMED, no commit

## Files Created

- `.planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md`

## Files Modified

- `tests/test_stream_phase_governance.py`

## Decisions Made

See frontmatter `key-decisions`. Restated in prose:

- **The recommendation document's frontmatter was corrected mid-task.** Its first draft's `gate:`
  line read `...blocking, non-auto-approvable)`, mirroring `01-INSPECTION-RECOMMENDATION.md`'s own
  precedent phrasing exactly. Running Task 2's own approval-word detector (stem `approv`) against
  the drafted document found one match: `approvable`. Rather than weaken the detector to special-
  case that one word, the document's frontmatter was rewritten to `(checkpoint:human-verify,
  gate="blocking")`, which states the same gate identity without tripping the stem. This is the
  same class of mid-task self-trip `06-06-SUMMARY.md` records for its own two recommendation
  documents and the literal `RULING NOT PERFORMED` marker -- caught here before Task 2's verify
  step ran, per this plan's own hard prohibition, rather than after.
- **Task 3 was not performed in this session.** Per `CLAUDE.md` § Human checkpoints, an executing
  agent may prepare a recommendation and may never rule, and this holds regardless of
  `workflow.auto_advance` (confirmed `false` in `.planning/config.json` for this run in any case).
  The correct record, per the same section, is that the checkpoint has not been performed -- not an
  inferred approval, not an inferred decline, and not a fabricated response of any kind.

## Deviations from Plan

**[Rule 3 -- blocking issue, self-corrected within Task 1]** The recommendation document's first
draft carried the word `approvable` in its own frontmatter, which would have tripped Task 2's own
approval-word detector once written. Corrected before Task 2's verify step ran (see Decisions
above); the recommendation's substantive content is unaffected -- only the `gate:` frontmatter
line's wording changed.

No other deviations. Both automated tasks executed as planned; Task 3 was correctly left
unperformed per the plan's own binding checkpoint boundary.

## Checkpoint -- Task 3: Present the anchor-fragility recommendation to the developer

**NOT PERFORMED.**

This blocking human checkpoint (`checkpoint:human-verify gate="blocking"`) was not presented to the
developer in this execution session. No ruling was sought, no ruling was given, and no ruling is
recorded here or in `07-ANCHOR-FRAGILITY-RECOMMENDATION.md` -- not an approval, not a decline, not
a partial position on the question the recommendation raises (§ 5 of that document: *should local
anchor refs be created for the Ruby and C++ commits, making the v2.0 evidence base gc-safe?*).

Per `CLAUDE.md` § Human checkpoints, this is the correct and complete record for a checkpoint that
has not been performed: "If a checkpoint has not been performed, the correct record is that it has
not been performed." Per the same section, `workflow.auto_advance` does not apply to this gate
regardless of its configured value, and no configuration state authorizes an agent to rule on it or
to record a ruling that was not given.

The two enforcing checks that prove no ref was created regardless of this outcome both pass, and
were re-run as part of this session (see Verification below):
`tests/test_stream_portfolio_reader.py::test_the_layer_created_no_ref_naming_any_pinned_stream_commit`
and `tests/test_stream_git_object_provider.py::test_allowed_verbs_are_exactly_the_four_read_only_verbs`.

## Non-Vacuity / RED Observations

### 1. `test_no_phase_seven_plan_invokes_a_bare_python` -- observed RED

A scratch copy of `07-01-PLAN.md` (`.bak` backup taken first) had one bare invocation appended in
place:

```
Run `python -m pytest -q` to verify.
```

Driven directly:

```
FAILED tests/test_stream_phase_governance.py::test_no_phase_seven_plan_invokes_a_bare_python
AssertionError: bare `python` invocation(s) found:
  07-01-PLAN.md:401: Run `python -m pytest -q` to verify.
```

**RED confirmed, reported by exact file and line.** The file was restored from the backup
immediately after; `git diff --quiet -- .planning/phases/07-stream-evidence-readers/07-01-PLAN.md`
exited `0` both before the mutation and after the restore, and the gate re-ran green (11 passed)
immediately afterward.

### 2. `test_the_anchor_recommendation_records_no_ruling`'s non-vacuity control

The detector's five assembled tokens, printed directly from the module (never hand-copied from the
fragment constants):

```
assembled token count: 5
 - 'approved'
 - 'declined'
 - 'ruled'
 - 'DEVELOPER RESPONSE (VERBATIM)'
 - 'RULING NOT PERFORMED'
```

The test asserts, first, that every one of the five tokens appears in a synthetic offender string
built in the test body, and second, that the detector fires against that synthetic string -- both
confirmed by the test's own passing run -- before the same detector is trusted to assert an absence
against the real `07-ANCHOR-FRAGILITY-RECOMMENDATION.md`, which it also does, cleanly (no token
found).

## Verification Performed

**Anchor-fragility facts, re-measured live at execution time (2026-09-02), not carried forward from
`07-CONTEXT.md` or `07-08-SUMMARY.md`:**

```
$ git for-each-ref --contains 01954bdfa33b9413c1c279dd82eee15bc243d0ef
(nothing)
$ git for-each-ref --contains b51c050f639b1c8dfe9440296021b928f6f8aec6
(nothing)
$ git merge-base --is-ancestor 01954bdfa33b9413c1c279dd82eee15bc243d0ef HEAD; echo $?
1
$ git merge-base --is-ancestor b51c050f639b1c8dfe9440296021b928f6f8aec6 HEAD; echo $?
1
$ git merge-base --is-ancestor 01954bdfa33b9413c1c279dd82eee15bc243d0ef b51c050f639b1c8dfe9440296021b928f6f8aec6; echo $?
0
$ git worktree list
C:/temp/hayes-rb0-benchmark   b51c050f63 (detached HEAD)
   [... 19 other unrelated worktrees on distinct lines of history, omitted ...]
$ git rev-parse v1.0.1^{commit}
c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b
```

All six facts match `07-CONTEXT.md` D7-02's and `07-08-SUMMARY.md`'s prior measurements exactly --
the fragility is unchanged and re-confirmed, not merely quoted.

**Task 1 automated verify:**
```
recommendation present 8112 chars
```
(> 2000 char floor; re-run after the frontmatter correction, see Decisions above)

**Name/email sweep:** `grep -ci "@"` on the recommendation document -> `0`.

**Task 2 automated verify:**
```
./.venv/Scripts/python.exe -m pytest -q tests/test_stream_phase_governance.py -x
-> 11 passed
```

**Phase 6 gate unwidened:**
```
./.venv/Scripts/python.exe -m pytest -q tests/test_d8_closure_interpreter_binding.py -x
-> 8 passed (unchanged -- still asserts exactly 7 Phase 6 plans)
```

**Scanner imported, not copied:**
```
grep -c "def _python_invocations\|def _bare_python_invocations" tests/test_stream_phase_governance.py
-> 0
```

**Ruff:** `./.venv/Scripts/python.exe -m ruff check tests/test_stream_phase_governance.py` ->
`All checks passed!`

**The four Phase-5 repository-wide sweep gates**, re-run explicitly since every file this phase adds
is new surface for all four:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py "tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined" "tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository" -x
-> 20 passed
```

**Full suite (one run for this plan, per stall-avoidance guidance):**
```
./.venv/Scripts/python.exe -m pytest -q
-> 946 passed, 0 failed in 130.43s
```
This is the phase's closing full-suite count with all sixteen of this phase's own files in the tree
plus this plan's own additions. Per stall-avoidance guidance (at most one full-suite run per plan),
the `-p tests.aa4_suite_netblock` offline-equality run was **not** separately performed in this
session; every prior plan in this phase (07-01 through 07-09) already measured that equality holds,
and this plan added no import, no dependency, and no new network-capable module.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py
src/hayes_verify/aa4_git_object_provider.py schemas/aa4_governed_result.schema.json` exits `0`.

**`git for-each-ref | wc -l`:** **77** measured before Task 1's edit, again after Task 2's commit,
and again after Task 3's automated verify commands -- unchanged throughout this plan's execution.
No ref was created, moved, or deleted at any point.

**Task 3's automated verify (the two named no-ref gates, run regardless of the checkpoint's own
NOT-PERFORMED status):**
```
./.venv/Scripts/python.exe -m pytest -q "tests/test_stream_portfolio_reader.py::test_the_layer_created_no_ref_naming_any_pinned_stream_commit" "tests/test_stream_git_object_provider.py::test_allowed_verbs_are_exactly_the_four_read_only_verbs" -x
-> 2 passed
```

**Recommendation document byte-unchanged since its Task 1 commit:**
`git diff --quiet -- .planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md`
exits `0` -- confirmed after Task 2's commit and again at the close of this session.

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** before this
plan's first edit and **255** again after both task commits (7 modified tracked, 248 untracked
Wave 2D paths) -- unchanged. `git status --porcelain | grep -c "^??"` -> **248**, unchanged.

**Interpreter binding:** every command in this plan invoked `./.venv/Scripts/python.exe` explicitly;
no bare `python` was run at any point outside the deliberate, restored RED observation above
(T-1-28).

**Destructive-git prohibition:** no `git clean`, `git reset`, `git stash`, or `git checkout --` was
run at any point. The one file mutation performed for the RED observation was restored via `cp` from
an explicit backup, never via a blanket git command.

## Known Stubs

None. Both files this plan created/modified are complete, exercised, and gated; nothing here is a
placeholder awaiting later wiring.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern, or schema
change at a trust boundary -- it is a governance-record plan (one `.planning/` document, one test
file extension) whose own threat model (T-7-16, T-7-52, T-7-12, T-7-17, T-7-53, T-7-54, T-7-27,
T-7-13) is fully disposed above with named enforcing checks that now genuinely exist in the tree.

## User Setup Required

**Yes -- this is the outstanding item.** A developer needs to read
`.planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md` in full and
either rule on, or explicitly decline to rule on, the question in its § 5: *should local anchor
refs be created for the Ruby and C++ commits, making the v2.0 evidence base gc-safe?* Whatever is
given -- a ruling, a partial ruling, or an explicit non-ruling -- must be recorded verbatim in a
future update to this SUMMARY's own Task 3 checkpoint section, per this plan's own acceptance
criteria, and per `CLAUDE.md` never inferred from silence or a partial answer.

## Next Phase Readiness

- **Phase 7 is NOT complete.** Task 3 (`07-10-PLAN.md`'s own blocking checkpoint) remains
  unperformed. ROADMAP.md is left recording plan 07-10 as not-yet-complete (9/10 plans), not
  advanced to 10/10 -- this plan's own bookkeeping instruction, since plan-level completion here is
  gated on the same checkpoint as the phase's own completion.
- `REQUIREMENTS.md` is left untouched: `ADAPT-01` and `REF-01` are not marked `[x]`, since this
  plan (like plans 07-08 and 07-09 before it) only contributes to them.
- Once a developer's response -- of any kind -- is recorded, a continuation of this plan closes
  the checkpoint, and Phase 7 can proceed to its own phase-gate verification against all four
  ROADMAP criteria.
- No live run, live evidence acquisition, result persistence, GitHub App use against the target
  repository, workflow dispatch, push, merge, or binding activation occurred at any point in this
  plan's execution, consistent with `CLAUDE.md` § Scope.

## Self-Check

- FOUND: `.planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md`
- FOUND: commit `5ff1f60fc5`
- FOUND: commit `d3d0da2526`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed (partial -- Task 3 outstanding): 2026-09-02*
