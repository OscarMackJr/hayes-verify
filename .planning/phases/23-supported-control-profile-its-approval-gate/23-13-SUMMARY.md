---
phase: 23-supported-control-profile-its-approval-gate
plan: 13
status: complete
subsystem: demo1a-profile
tags: [profile, ancestry, path-predicate, WR-04, IN-06, PROFILE-02, T-23-104, T-23-105, T-23-106, T-23-107, T-23-108, T-23-109, gap-closure]
requires:
  - src/hayes_verify/demo1a_checkpoint_ancestry.py (is_demo1a_artifact_path, is_phase_twenty_two_to_twenty_seven_path, PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS, PHASE_TWENTY_ONE_BASE_COMMIT; read only, byte-unchanged under override 28)
  - src/hayes_verify/demo1a_profile_approval_gate.py (PROFILE_RULING_RECORD_COMMIT; read only)
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW.md (WR-04, IN-06)
provides:
  - src/hayes_verify/demo1a_profile_ancestry.py - PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS (empty); a three-shape is_phase_twenty_four_to_twenty_seven_path with a call-time-resolved declared_paths; a fourth stated limit and the necessary-not-sufficient statement in the docstring; PathSetCardinalityError and _require_cardinality; no assert statement anywhere; three capability pairs
  - tests/test_demo1a_profile_ancestry.py - four new items (16 collected)
affects: [24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "a keyword-only argument that defaults to None and resolves its module global inside the body, never a default argument bound at `def` time -- a default makes a monkeypatch of the constant unobservable and the constant's leg vacuous"
    - "a declared-set mechanism is proven at the predicate, where the declaration first takes effect, and the plan states plainly which half of the remedy the proof does not cover"
    - "a RED item that cannot pass is dropped on measurement and its absence is recorded, rather than made green by a declaration that contradicts the item's own wording"
    - "an import-time invariant is a raise, never an assert: an assert is stripped under an optimised interpreter, and the counterfactual is measured rather than argued"
    - "ordered pins fire in source order, so one planted mutation observes only the first raise; a later pin needs its own planted copy, and the pre-empted intermediate state is recorded rather than glossed"
key-files:
  created:
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-13-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_profile_ancestry.py
    - tests/test_demo1a_profile_ancestry.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "`declared_paths` is `frozenset[str] | None = None`, resolved from `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` inside the function body. A default argument would bind at `def` time; `pre_profile_ruling_phase_artifact_commits` calls the predicate with no keyword arguments, so a `monkeypatch.setattr` of the constant would then never be observed and the constant's leg would prove nothing. The existing `pinned_paths` default carries exactly that shape and was left alone -- out of scope, and its own leg rebinds the function rather than the constant."
  - "The third RED item the plan drafted -- a throwaway history asserting the composed walk reports a declared later-phase path -- was dropped on measurement, not on difficulty. It cannot pass, and it was not made green by declaring a `.planning/phases/2[2-3]-*/` path as a Phase 24-27 declared path; that would be a fabricated proof contradicting the item's own wording."
  - "T-23-105 remains `accept`. No check written in this plan could enforce coverage that does not exist, and a `mitigate` row naming one would be exactly the shape CLAUDE.md Section Threat models forbids."
  - "The escaping-shape tuple lives in the test file and the declared set ships empty. Six measured shapes are examples of the limit; putting any of them in the declared set would assert coverage of a file nobody has written."
  - "The three raises were observed with three scratch copies, not one. The pins run in source order, so the Phase 22 raise pre-empts the union pin under a single shortened set; copies B and C move an expected value so each later pin is reached and fires on its own."
  - "Test docstrings cite `pre_profile_ruling_phase_artifact_commits` by name rather than `demo1a_profile_ancestry.py:157`. The module grew by about seventy lines in this plan, and a cited line number in a file that moves is a claim that goes stale silently."
metrics:
  started: 2026-09-20
  completed: 2026-09-20
  tasks: 2
  files: 4
---

# Phase 23 Plan 13: A Declared Home for Phase 24-27 Paths, and Cardinality Pins an Optimised Interpreter Cannot Strip

Two findings about claims in `src/hayes_verify/demo1a_profile_ancestry.py` that read stronger than
they were. One is now enforced as far as it can honestly be enforced, with the remainder stated
where a reader will see it; the other is simply fixed. The live walk's answer did not move, the
fifteen declared Phase 23 paths and four declared Phase 22 paths did not move, and no closed file
was touched.

## WR-04 is closed as a stated and enforced limit, not as coverage

`is_phase_twenty_four_to_twenty_seven_path` enumerated two shapes: a
`.planning/phases/2[4-7]-*/` directory, or a `demo1a_` namespace path outside the pinned Phase
20-23 union. All seven `is_demo1a_artifact_path` patterns require the literal `demo1a`
(`demo1a_checkpoint_ancestry.py:80-88`, read and confirmed), so a Phase 24-27 **source** artifact
named without that prefix escaped the walk whenever its commit did not also touch the phase's
planning directory.

The remedy has two halves, and only one of them belongs to this plan.

**The half this plan ships.** `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` is a third
accepted shape and the home a later phase declares its own paths in, the way Phases 20-23 declare
theirs. It ships empty, pinned at zero. The predicate accepts a declared member whatever its
prefix.
`tests/test_demo1a_profile_ancestry.py::test_a_later_phase_source_path_outside_both_enumerated_shapes_is_reported_as_a_stated_limit`
pins the six measured escaping shapes on both sides: each outside the predicate under the shipped
empty set, each inside it when the same call is given a declared set holding it. The fourth limit
is stated in the module docstring beside the other three, naming the six shapes as measurements
rather than forecasts.

**The half this plan does not ship, and says so.** Declaring a path is **necessary and not
sufficient**. `pre_profile_ruling_phase_artifact_commits` does not walk history: it calls the
Phase 21 walker, which builds `finding["paths"]` keeping only the paths
`is_phase_twenty_two_to_twenty_seven_path` accepts, and only then does the Phase 23 filter run
over what is left. A downstream filter can only narrow, never widen, and the upstream predicate
drops all six escaping shapes before the Phase 23 predicate is ever reached for them. That
statement is in the module docstring, in the test item's own docstring, and in the threat
register's `accept` row.

### The third RED item, dropped on measurement

The plan drafted a third item -- a throwaway history whose pre-ruling commit adds one of the six
shapes, asserting the composed walk reports it once the path is declared -- and deliberately did
not write it, because it cannot pass. It was **not** made green by declaring a
`.planning/phases/2[2-3]-*/` path as a Phase 24-27 declared path; that would have been a
fabricated proof contradicting the item's own wording, and would have read like coverage while
proving nothing about the shapes the finding is about.

The two controls that show the harness itself is sound are already in the file and pass: a Phase
24 planning path and a new `demo1a_` path are kept by both predicates end to end
(`test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported`,
`test_a_new_demo1a_path_before_the_profile_ruling_is_reported`).

**T-23-105 is `accept`, and stays `accept`.** The rationale is that no check written in this plan
could enforce coverage that does not exist; a `mitigate` row naming one would be exactly the shape
CLAUDE.md Section Threat models forbids. The threat-row audit confirms the register: `ROWS=6`,
then `(4, [])`.

## IN-06 is closed, and the counterfactual is measured

The 4, 15 and 71 pins were import-time `assert` statements, at lines 95, 119 and 126 as measured
by the RED run. They are load-bearing: the Phase 20-23 union is exactly the set the predicate
subtracts, so a silently short union widens the predicate and a silently long one hides a real
later-phase path.

`PathSetCardinalityError(ValueError)` and `_require_cardinality(name, paths, expected)` replace
them. The message names the set, the measured length and the expected length.
`test_the_path_set_cardinality_pins_survive_optimisation` parses the module with `ast` and asserts
zero `Assert` nodes, with a planted in-memory source carrying one `assert` as its non-vacuity leg;
`test_the_cardinality_pin_fires_on_a_planted_short_set` plants both directions and asserts the
message verbatim.

### The optimised-import readings, quoted

The unmutated module, under the bound interpreter's optimisation flag:

    ./.venv/Scripts/python.exe -O -c "from hayes_verify import demo1a_profile_ancestry as a; print(len(a.PHASE_TWENTY_TWO_DEMO1A_PATHS), len(a.PHASE_TWENTY_THREE_DEMO1A_PATHS), len(a.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS))"
    4 15 71
    OPT_EXIT=0

Three scratch copies in the session scratchpad, each imported under the same flag in a fresh child
process and deleted afterwards:

    --- A_phase22_set_short (drop-member) ---
    returncode=1
    p2313_scratch_A_phase22_set_short.PathSetCardinalityError: PHASE_TWENTY_TWO_DEMO1A_PATHS holds 3 paths, expected 4
    --- B_phase23_pin_expected (replace) ---
    returncode=1
    p2313_scratch_B_phase23_pin_expected.PathSetCardinalityError: PHASE_TWENTY_THREE_DEMO1A_PATHS holds 15 paths, expected 16
    --- C_union_pin_expected (replace) ---
    returncode=1
    p2313_scratch_C_union_pin_expected.PathSetCardinalityError: PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS holds 71 paths, expected 72
    REMAINING_SCRATCH_COPIES=[]

**Why three and not one, recorded rather than glossed.** The pins run in source order. Under copy
A the union pin would also have failed, at 70 rather than 71, but the Phase 22 raise pre-empts it
and the union pin is never reached -- so a single shortened set observes only the first raise.
Copies B and C move an expected value rather than a set, so each later pin is reached and fires on
its own. That is what "the three raises fire where the three asserts stood" means here, and it is
the same trap plan 23-12's second leg hit from the other direction.

**The counterfactual.** The same Phase 22 mutation applied to the module's blob at the Task 1
commit, which still carried the three asserts, read through `git show` and never the working tree:

    assert_statements_in_the_blob=3
    returncode=0
    IMPORTED CLEANLY 3 70

A stripped assert let the shortened module import cleanly under `-O`, reporting a Phase 22 set of
3 and a union of 70 where the pins claimed 4 and 71. That clean import is IN-06; the raise removes
it.

## The declared set is live, not decorative

`test_the_phase_24_to_27_declared_path_set_ships_empty` carries the leg that fires the constant.
It asserts the set empty, its length zero and every member of the pinned Phase 20-23 union outside
it; then it asserts one escaping shape is refused, rebinds **the module constant** with
`monkeypatch.setattr`, and asserts the same no-keyword call now accepts it. That leg only works
because the predicate resolves the global inside its body. Had `declared_paths` defaulted to the
constant, the default would have bound at `def` time and the leg would have observed nothing --
which is the whole point of the correction the plan carries, and the reason the existing
`pinned_paths` default was left alone rather than copied.

## Task commits

1. **Task 1** - `975ea6b8af` `feat(23-13): give Phases 24-27 a declared path home and state the fourth limit (WR-04)`
2. **Task 2** - `ce8b8c9d62` `fix(23-13): pin the path-set cardinalities with raises an optimised interpreter keeps (IN-06)`

Each lists exactly three files under `git show --name-status --format= HEAD`, and
`23-RED-OBSERVATIONS.md`'s numstat deleted-lines column reads `0` in both (57 and 73 insertions).

## Measured figures

Every figure matched its pre-registration. Nothing triggered override 13.

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| `tests/test_demo1a_profile_ancestry.py` before the plan | 12 | `12 tests collected in 0.22s` |
| Task 1 RED | `2 failed, 12 passed` | `2 failed, 12 passed in 87.59s (0:01:27)` |
| Task 1 green | `14 passed` | `14 passed in 93.51s (0:01:33)` |
| Task 2 RED | `2 failed, 14 passed` | `2 failed, 14 passed in 91.09s (0:01:31)` |
| Task 2 green | `16 passed` | `16 passed in 92.35s (0:01:32)` |
| the four cardinalities | `0 4 15 71` | `0 4 15 71`, `EXIT=0` |
| the optimised import | `4 15 71` | `4 15 71`, `OPT_EXIT=0` |
| DEMO-0 regression, Task 1 | `1133 passed` | `1133 passed in 1853.80s (0:30:53)` |
| DEMO-0 regression, Task 2 | `1133 passed` | `1133 passed in 2071.95s (0:34:31)` |
| plan-end `tests/test_demo1a_*.py` glob | `1140` across 30 files | `1140 passed in 1229.44s (0:20:29)`; `1140 tests collected in 1.15s` over 30 files |
| the threat-row audit | `(4, [])` | `ROWS=6` then `(4, [])`, `EXIT=0` |
| `tests/test_lint_line_length_regression.py` | `1 failed, 7 passed` | `1 failed, 7 passed` after each task, `arrived:` naming only `src/hayes_verify/demo1a_reconciliation.py`, `left:` empty |
| porcelain | 265 | 265 at plan start and after each task commit, byte-identical to the start file |

The live walk `pre_profile_ruling_phase_artifact_commits` over this repository still returns the
empty tuple: `test_no_phase_24_to_27_artifact_predates_the_profile_ruling` passed in both green
runs and in the plan-end glob.

## A caller sweep, not a green run

An `ast` sweep over every `.py` file under `src/` and `tests/` for the eight names this plan
declares or changes the shape of -- `is_phase_twenty_four_to_twenty_seven_path`, the four path
sets, `CAPABILITY_CONTROL_GATES`, `_require_cardinality` and `PathSetCardinalityError` -- found 54
references. Every one outside `demo1a_profile_ancestry.py` and its test file is another module's
own `CAPABILITY_CONTROL_GATES` constant (`demo1a_git_reader`, `demo1a_applicability_resolution`,
`demo1a_profile_approval_gate`, `demo1a_profile_conditions`, `demo1a_profile_consumption_gate`) and
their own gate tests. No caller of the changed predicate or of any path set exists outside the two
edited files, so the added keyword-only argument breaks nobody.

## Deviations from the plan

**1. [Rule 2 - Missing critical] A planted leg for the new constant.** The plan's behaviour list
for `test_the_phase_24_to_27_declared_path_set_ships_empty` named three assertions and no leg. A
declared constant with nothing that fires it proves nothing, and the plan's own reason for the
call-time resolution ("a rebinding of the constant would never be observed") is only meaningful if
something observes it. A `monkeypatch.setattr` block was added to that item. Additive; the item
still fails RED at its first new assertion. Committed in `975ea6b8af`.

**2. [Rule 2 - Missing critical] Two extra scratch copies and a counterfactual.** The plan asked
for one shortened scratch copy. One copy observes only the first of three ordered raises, so two
more were added (B and C, moving an expected value) and the pre-empted intermediate state is
recorded. A counterfactual run over the Task 1 blob, which still carried the asserts, measures the
clean `-O` import IN-06 describes. Evidence only; no committed file changed. Recorded in
`23-RED-OBSERVATIONS.md` under `975ea6b8af` and `ce8b8c9d62`.

**3. [Rule 3 - Blocking] Override 31 run as a scratch script.** The one-liner's escapes
for the line separator (U+2028) and the paragraph separator (U+2029) are mangled by this
shell, so the first run silently tested only CR and NUL. It was rewritten with the Write
tool as `$S/p2313_bytes.py`, building both separators with `chr()`. It printed `[]` and
`EXIT=0` over every written file after each task -- and it earned its keep on this very
SUMMARY, whose first draft the authoring tool wrote with two real separator characters in
this paragraph.

**4. [Rule 1 - Bug] Symbolic references instead of a line number.** Two test docstrings drafted
against the plan's text cited `demo1a_profile_ancestry.py:157`. The module grew by about seventy
lines in this plan, so that citation would have been stale on arrival. They were changed to name
`pre_profile_ruling_phase_artifact_commits`, and Task 1's RED was re-run afterwards so the
recorded RED matches the committed text exactly (`2 failed, 12 passed` both times).

**5. Threat-audit script prints `ROWS=6` before the tuple.** A first-match parse of the threat
block has previously printed a clean `(0, [])` over a register it never found. The script takes
the **last** opening tag, builds both tags from fragments, and prints the row count first so an
empty parse is visible. The required tuple is still printed and reads `(4, [])`.

---

**Total deviations:** 5 (2 missing-critical additions to the evidence, 1 blocking tooling fix, 1
bug fix in draft text, 1 hardening of a verification script). No scope creep: no finding outside
WR-04 and IN-06 was touched, no speculative path was declared, and no closed file was edited.

## Issues encountered

A single Git Bash invocation failed with `fatal error - add_item ... failed, errno 1` -- a
transient fork failure in the shell, not in the repository or the test. The identical command
re-run immediately succeeded. No file was written by the failed attempt.

## Threat Flags

None. This plan added no network endpoint, no auth path, no file-access pattern and no schema
change. The module still performs no file-read call: `test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it`
and its planted-read leg both passed in the plan-end glob. The one new trust-boundary surface --
a later phase's declared path set -- is the one the register already names (T-23-104, T-23-105,
T-23-106), and it ships empty.

## For the orchestrator, and not as tasks

**1. The ROADMAP criterion-2 rewording.** `23-REVIEW.md` closes WR-04 by suggesting the ROADMAP
criterion-2 claim be worded as what is actually checked. Plans do not touch `.planning/ROADMAP.md`
(override 38), so it is recorded here rather than done. The suggested wording, now accurate as of
this plan: *no Phase 24-27 planning artifact and no new `demo1a_` namespace path predates the
ruling, plus any path a later phase has declared in
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` once the composed walk is widened to surface
one.* The final clause matters: without it the reworded claim would over-state what the declared
set gives today.

**2. The remedy for T-23-105, and whose work it is.** The supplementary walk that would close it
is a first-parent walk **inside `demo1a_profile_ancestry`** over
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`, using `demo1a_git_reader`'s `read_commit`,
`diff_tree_blobs` and `is_ancestor` -- all three already inside `ALLOWED_GIT_VERBS`, so the
four-verb allowlist is not widened -- unioned with the composed findings, leaving
`demo1a_checkpoint_ancestry.py` untouched under override 28.

It is **Phase 24 work, not Phase 23 gap closure.** Phase 24 is the first phase to create paths of
those shapes, and it must widen the walk and populate the declared set **in the same phase**, or
the declared set will still be inert at the moment it first matters. A phase that populates the
set without widening the walk would produce exactly the false comfort T-23-105 names.

**3. Scope, now complete.** With this plan, plans 23-09..23-13 have closed CR-01, CR-02, WR-01,
WR-02, WR-03, WR-04, WR-05, IN-01, IN-04 and IN-06 -- the ten in-scope findings of override 40.
IN-02, IN-03, IN-05 and IN-07 remain recorded as information and are deliberately not closed.

**4. A moving limit, unchanged and still declared as such.**
`tests/test_demo1a_phase23_governance.py`'s declared sets still name eight plans
(`_EXPECTED_PLAN_FILES`, pinned `== 8`) and fourteen records (`_EXPECTED_RECORD_DOCUMENTS`, pinned
`== 14`). Plans 23-09..23-13, their SUMMARYs and `23-REVIEW.md` are swept by the `23-*.md` glob but
are not in those declared sets. The file's own docstring already states this as a moving limit;
widening the declaration is outside this gap-closure scope and was not done.

**5. No tracking helper was called.** No `state.*`, `roadmap.*`, `requirements.*` or
`phase.complete` call was made, and `.planning/STATE.md`, `.planning/ROADMAP.md` and
`.planning/REQUIREMENTS.md` are byte-unchanged: `git diff --quiet` over them with `schemas/` and
`docs/demo1a/` printed `EXIT=0` after each task.

---
*Phase: 23-supported-control-profile-its-approval-gate*
*Completed: 2026-09-20*
