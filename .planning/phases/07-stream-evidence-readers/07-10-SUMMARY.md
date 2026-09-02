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
  - "This SUMMARY.md itself -- the artifact recording Task 3's checkpoint as genuinely presented and genuinely declined, with the developer's verbatim response and nothing inferred beyond it"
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
  - "Task 3 (checkpoint:human-verify, gate=\"blocking\") was correctly NOT performed by the executing agent, which stopped at the checkpoint boundary; it was then genuinely presented to the developer by the orchestrator in the same session. The developer's verbatim response was 'Decline to rule now', with no reason stated and none inferred. Per D3-29/D4-15 semantics a question presented and declined is terminal, not pending. No ruling was authored by any agent, and none is recorded in the recommendation document, which stays byte-identical to its first commit."
  - "REQUIREMENTS.md is left untouched -- ADAPT-01 and REF-01 are requirements this plan contributes to, not completes; completion is settled at phase verification against the full set of contributing plans"

requirements-completed: []

duration: ~45min
completed: 2026-09-02
---

# Phase 7 Plan 10: Anchor-Fragility Recommendation And Interpreter-Binding Gate Summary

**One-liner:** The D7-02 anchor-fragility recommendation is written and gated (presence + anti-fabrication, both with re-run evidence), the Phase-7-wide interpreter-binding gate closes T-1-28 over all ten plan documents, and Task 3's blocking human checkpoint was genuinely presented to the developer, who explicitly declined to rule -- recorded verbatim, with no ruling authored by an agent and none inferred.

**Note on requirements:** Per this plan's own frontmatter and the orchestrator's bookkeeping rule,
`ADAPT-01` and `REF-01` are requirements this plan *contributes to*, not ones it completes;
requirement completion is settled at phase verification, not here.

Task 3 was genuinely presented and genuinely declined (see the checkpoint section below). Per the
`D3-29`/`D4-15` completion semantics recorded in `STATE.md`, a question presented and declined is
terminal rather than pending, so this plan is complete at 3 of 3 tasks and Phase 7 is not blocked
on it. The § 5 question itself remains open, terminally, and the anchor fragility stands reported
and unrepaired.

## Performance

- **Duration:** ~45 min (tasks) + checkpoint presentation
- **Tasks:** 3 of 3 (Task 2 automated; Task 3 presented, developer declined to rule)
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
- **Task 3 -- PRESENTED; developer declined to rule.** See the dedicated checkpoint section below
  for the verbatim response. No ruling was authored by an agent, and none was inferred.

## Task Commits

1. **Task 1: Author the prepared anchor-fragility recommendation** -- `5ff1f60fc5` (docs)
2. **Task 2: The interpreter-binding and recommendation gates** -- `d3d0da2526` (test)
3. **Task 3: Present the anchor-fragility recommendation to the developer** -- performed
   interactively 2026-09-02; the developer's verbatim response is recorded in the checkpoint
   section below. No code changed as a result, so this task carries no implementation commit.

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

**PRESENTED 2026-09-02. RULING NOT PERFORMED -- the developer explicitly declined to rule.**

> **Superseding correction, 2026-09-02.** An earlier version of this section stated that the
> checkpoint "was not presented to the developer in this execution session." That was accurate when
> written -- the executing agent correctly stopped at the checkpoint boundary without presenting --
> but it is no longer true. The checkpoint was subsequently presented by the orchestrator in the
> same session, and the developer responded. The record below supersedes it.

The blocking human checkpoint (`checkpoint:human-verify gate="blocking"`) was genuinely presented.
The developer was shown the measured anchor facts, the two enforcing no-ref checks, and the question
raised in § 5 of `07-ANCHOR-FRAGILITY-RECOMMENDATION.md` (*should local anchor refs be created for
the Ruby and C++ commits, making the v2.0 evidence base gc-safe?*), and was asked to rule on it.

### DEVELOPER RESPONSE (VERBATIM)

```
Decline to rule now
```

No reason was stated by the developer, and none is inferred or supplied here.

**What this response does and does not settle.** The developer declined to answer the § 5 question.
That is a declination to rule, not a ruling: it is **not** an approval of creating anchor refs, not
a decline of that option, and not a partial position on it. The § 5 question therefore remains
**open, terminally** -- per the `D3-29`/`D4-15` completion semantics recorded in `STATE.md`, a
question genuinely presented and genuinely declined is not carried forward as pending. This
checkpoint was the formal point the judgement was due, and it has now been genuinely presented and
declined, not merely left unperformed.

This mirrors, and follows the precedent of, Phase 6's `GATE-02` (`06-07-SUMMARY.md`), where `D4-15`
and `D5-13` were each separately presented and each independently declined with "Decline to rule
now," recorded under their own exact headings with the developer's response and nothing else.

Per `CLAUDE.md` § Human checkpoints: no ruling was authored by an agent, none was inferred from
silence or from a partial answer, and `workflow.auto_advance` did not apply to this gate regardless
of its configured value (auto-mode was `false` for this run in any case). The developer's response
above is recorded verbatim and is the complete record of what was given.

**The fragility itself is unchanged and unrepaired.** No ref was created. The Ruby
(`01954bdfa33b9413c1c279dd82eee15bc243d0ef`) and C++ (`b51c050f639b1c8dfe9440296021b928f6f8aec6`)
pinned commits remain reachable from no ref, held alive only by the detached HEAD of the sibling
worktree at `C:/temp/hayes-rb0-benchmark`. `git for-each-ref` counted **77** before and after the
checkpoint. That exposure stands reported, per D7-02, and stands unrepaired, per the same decision.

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

**Discharged 2026-09-02.** The developer was presented with the § 5 question and responded
"Decline to rule now," recorded verbatim in the checkpoint section above. Nothing further is
required of the developer for this plan.

One consequence is worth stating plainly for whoever maintains this repository: because the
question was declined rather than answered, the Ruby and C++ pinned commits remain reachable from
no ref. Removing the worktree at `C:/temp/hayes-rb0-benchmark`, or running `git gc` after it is
gone, would make two of v2.0's three evidence streams unreadable. That is a live operational
exposure, not a planning artifact, and it is now unguarded by any ref.

## Next Phase Readiness

- **Phase 7's plan work is complete at 10/10.** Task 3's blocking checkpoint was genuinely
  presented and genuinely declined, which is terminal under the `D3-29`/`D4-15` semantics recorded
  in `STATE.md` -- it does not block this plan's or the phase's completion.
- `REQUIREMENTS.md` is left untouched by this plan: `ADAPT-01` and `REF-01` are not marked `[x]`,
  since this plan (like 07-08 and 07-09 before it) only contributes to them. Requirement
  completion is settled at phase verification, against the full set of contributing plans.
- The § 5 anchor question remains open, terminally -- declined, not pending. It should not be
  re-presented as outstanding work in a later phase without a fresh reason to reopen it.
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
