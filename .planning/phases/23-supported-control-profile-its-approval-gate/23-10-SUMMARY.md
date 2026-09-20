---
phase: 23-supported-control-profile-its-approval-gate
plan: 10
status: complete
subsystem: demo1a-profile
tags: [profile, conditions, membership-rules, CR-02, WR-05, PROFILE-01, PROFILE-02, T-23-86, T-23-87, T-23-88, T-23-89, T-23-90, T-23-91, gap-closure]
requires:
  - src/hayes_verify/demo1a_applicability_resolution.py (Phase 22: EXPECTED_APPLICABILITY_VOCABULARY, APPLICABLE, NOT_APPLICABLE, APPLICABILITY_UNRESOLVED, RESOLVED_APPLICABLE, RESOLVED_NOT_APPLICABLE; read only, byte-unchanged under override 28)
  - src/hayes_verify/demo0_control_support_matrix.py (the pure evaluators, CONDITION_KEYS, CONDITION_STATUSES; byte-unchanged)
  - docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json (23-03; read only, byte-unchanged)
  - docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json (23-03; read only, byte-unchanged -- now the authority the six rule texts are pinned to)
provides:
  - src/hayes_verify/demo1a_profile_conditions.py - _applicability_recognised, _RESOLVED_APPLICABILITIES, _UNRESOLVED_APPLICABILITIES, _RESOLVING_REASON_CODES, a hardened _condition_two; row_owner_problems, _require_owned_row, UNOWNED_BLOCKING_CONDITION, OWNER_NOT_A_SCALAR; eight capability pairs
  - tests/test_demo1a_profile_conditions.py - five new items (40 collected)
  - tests/test_demo1a_profile_records.py - _rule_text_problems with two named problem constants and its planted legs (17 collected)
affects: [24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "an authority-present status is derived only from a closed vocabulary the authority itself declares, imported rather than retyped, so the derivation and its source cannot drift apart"
    - "a reason code is validated on both branches of a status, because a checker that returns early on one branch validates nothing there"
    - "an invariant every sibling function enforces for itself is enforced once, at the boundary every consumer passes through, rather than added to the one predicate that omitted it -- so no pinned text describing the rules has to move"
    - "a defect in a rule whose text a human read before ruling is closed by making the text true, never by rewording the text"
    - "every declared problem constant gets a planted leg that fires it, asserting an exact list, so no constant is prose"
key-files:
  created:
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-10-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_profile_conditions.py
    - tests/test_demo1a_profile_conditions.py
    - tests/test_demo1a_profile_records.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "Condition 2's resolved branch is the complement of the unresolved token within the resolver's declared vocabulary, not a direct membership test of `_RESOLVED_APPLICABILITIES`. Both frozensets are declared and both are used; the complement form is what makes the vocabulary check observable when it is removed, and the reason is recorded in a comment beside `_condition_two` and in the RED section."
  - "WR-05 is closed by a row invariant at the membership-rule boundary and not by either remedy `23-REVIEW.md` offered, because both of those change `MEMBERSHIP_RULE_TEXT`, which the committed candidate record and `23-REVIEW-PACKET.md` quote verbatim and override 39 freezes. `_rule_four` and `_not_demonstrated_owned` are byte-unchanged."
  - "The invariant raises where `excluded_controls` previously reported an unowned row among the excluded, so `candidate_record` aborts rather than excluding one control. Wider than either offered remedy, fail-closed, and unreachable on real data. Recorded here rather than left to be discovered from the diff."
  - "`row_owner_problems` also reports a cell -- DEMONSTRATED or not -- whose owner is neither a `str` nor `None`. The pinned R1 and R3 texts say 'exactly one owner'; that held before only because a cell happened to carry a scalar, and nothing pinned it."
  - "`candidate_control_ids` was already a `CAPABILITY_CONTROL_GATES` entry, so the new pair names `row_owner_problems` instead and the existing pair is untouched, exactly as the plan directed. The `== 7` pin moved to the measured 8."
metrics:
  started: 2026-09-20
  completed: 2026-09-20
  tasks: 2
  files: 5
---

# Phase 23 Plan 10: Condition 2's Closed Vocabulary, and the Row-Owner Invariant at the Rule Boundary

An unrecognised EMS applicability value, and a recognised resolved value carrying a non-resolving
reason, each now produce a governed stop in the Phase 23 derivation instead of an authority-present
cell; and no membership rule can see a row carrying a non-demonstrated condition that no owner is
responsible for. Neither fix moved a character of pinned text, and every committed `docs/demo1a/`
record still regenerates byte-identically.

## CR-02: what it was

`_condition_two` derived its status by negating a single token:

```python
status = (
    d0.NOT_DEMONSTRATED
    if record["applicability"] == resolution.APPLICABILITY_UNRESOLVED
    else d0.DEMONSTRATED
)
```

DEMONSTRATED on condition 2 is the claim "applicability is resolved at the pin" -- an
authority-present claim. Derived this way, **every** value that was not `APPLICABILITY_UNRESOLVED`
read as authority present. And because `owner_for` returns `None` before its reason closure when
the status is DEMONSTRATED, the reason code was never checked on that branch at all.

Reproduced three times independently -- by the reviewer, by the planner at `59d381ec42`, and by the
orchestrator at `23acbdaa4f` -- calling the module's own function over a record carrying
`EMS_CONTROL_ENTRY_ABSENT` and no citation:

| `record["applicability"]` | before | after |
|---|---|---|
| `SOMETHING_ELSE_ENTIRELY` | `DEMONSTRATED` | raises |
| the empty string | `DEMONSTRATED` | raises |
| `applicability_unresolved` | `DEMONSTRATED` | raises |
| `APPLICABLE` with a non-resolving code | `DEMONSTRATED` | raises |
| `NOT_APPLICABLE` with a non-resolving code | `DEMONSTRATED` | raises |
| `APPLICABILITY_UNRESOLVED` | `NOT_DEMONSTRATED` | `NOT_DEMONSTRATED`, unchanged |
| `APPLICABLE` + `RESOLVED_APPLICABLE` | `DEMONSTRATED` | `DEMONSTRATED`, unchanged |
| `NOT_APPLICABLE` + `RESOLVED_NOT_APPLICABLE` | `DEMONSTRATED` | `DEMONSTRATED`, unchanged |

The last four rows of "before" are the point. A control whose EMS entry is *absent* read
DEMONSTRATED, unowned, with no evidence, and was admitted by R0, R1, R2, R2P, R3 and R4 alike. The
symmetric case already refused correctly -- an `APPLICABILITY_UNRESOLVED` record carrying
`RESOLVED_APPLICABLE` raised -- and that asymmetry was the defect: the closed-vocabulary discipline
was applied on one branch and not the other.

**Both branches are now covered.** Validating only the token would have closed half of it: rows 4
and 5 above are recognised tokens, so a token-only check would still have let a status claiming
authority stand beside a reason saying the entry is absent.
`::test_a_resolved_applicability_with_a_non_resolving_reason_raises` is the item that proves the
other half, over both resolved tokens against two non-resolving codes each.

### How it is bound

`EXPECTED_APPLICABILITY_VOCABULARY` is imported from the Phase 22 resolver through the
already-imported module; the two resolved tokens and the two resolving codes are built from
`resolution.APPLICABLE`, `resolution.NOT_APPLICABLE`, `resolution.RESOLVED_APPLICABLE` and
`resolution.RESOLVED_NOT_APPLICABLE`. No token or code is retyped as a literal anywhere in this
module, proved by the acceptance `git grep` for the five quoted strings exiting 1 with zero
matches.

## WR-05: what it was

`_rule_one` and `_rule_three` pair their own predicate with `_not_demonstrated_owned`. `_rule_four`
does not: it asserts only that no blocking cell is owned by `EMS_AUTHORITY`, which an **unowned**
blocking cell satisfies vacuously. Over a hand-built row whose condition 4 is `NOT_DEMONSTRATED`
with owner `None` and every other condition DEMONSTRATED, `23-REVIEW.md` measured `R4 ->
('EMS-CTRL-901',)` where `R1 -> ()` and `R3 -> ()`. R4 admitted a control carrying a gap nobody is
responsible for -- the opposite of what an ownership-based rule is for.

Separately, `MEMBERSHIP_RULE_TEXT["R1"]` and `["R3"]` both say "exactly one owner", where the code
checks membership.

### Why a row invariant and not a rule change

`23-REVIEW.md` offered two remedies: add `_not_demonstrated_owned` to `_rule_four`, or state in
R4's text that it is deliberately the weaker rule. **Both change `MEMBERSHIP_RULE_TEXT`**, and that
text is quoted verbatim in `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json` and in
`23-REVIEW-PACKET.md` -- the document the developer read end to end before ruling. Override 39
freezes both, and a record of what was reviewed is never rewritten to suit a later fix.

Enforcing the invariant once, at the boundary every rule passes through, closes the defect without
moving a character of pinned text. Once a row whose non-DEMONSTRATED cell carries no owner, or an
owner outside `CONDITION_OWNERS`, is refused before any predicate runs, "every NOT_DEMONSTRATED
condition has exactly one owner in `CONDITION_OWNERS`" is literally true of every row a rule ever
sees. The text stops describing a check that does not exist because the check now exists.
`_rule_four` and `_not_demonstrated_owned` are byte-unchanged, and a comment beside `_rule_four`
records why.

`row_owner_problems` reports a second, separately named problem for any cell -- DEMONSTRATED or not
-- whose owner is neither a `str` nor `None`. The pinned texts say "exactly one owner"; that was
true before only because a cell happened to carry a scalar, and nothing pinned it. The
DEMONSTRATED case is caught *only* by this second problem, because the first filters on `status !=
DEMONSTRATED`, and the item asserts that as an exact one-element list.

## The consequence a reader should not have to discover from the diff

The row invariant **raises** where `excluded_controls` would previously have reported an unowned
row among the excluded. So a `candidate_record` built over a map containing such a row now aborts
rather than quietly excluding one control.

That is wider than either remedy `23-REVIEW.md` offered. It is stated plainly here because it is a
behaviour change, not an implementation detail. Three things about it:

- It is the **fail-closed** direction. A map carrying a gap nobody owns is a map nobody should be
  deriving a candidate from, and the alternative -- silently excluding the control and reporting a
  blocking condition whose owner is `None` -- is a record that reads as if the question of
  responsibility had been answered.
- It is **unreachable on real data**. `_with_owner` gives every non-DEMONSTRATED cell an owner from
  `OWNER_BY_CONDITION`, so no row `condition_map_at_confirmed_pin` produces can trip it. The
  reachable surfaces are the public `condition_map_from_sources` and the public
  `candidate_control_ids`, both documented as taking caller-supplied input and both exercised that
  way by the tests. That is the same reachability CR-02 has.
- It is **proved not to have moved anything**. `tests/test_demo1a_profile_records.py` reads `17
  passed`, which includes the two items asserting that the committed condition map and the
  committed candidate are exactly their regenerations, and `git diff --quiet -- docs/demo1a/`
  prints `EXIT=0`.

## The pin on the rule texts

`::test_the_membership_rule_texts_are_the_texts_the_candidate_record_carries` asserts
`MEMBERSHIP_RULE_TEXT` equals, for each of the six rules, the `text` field that rule's entry
carries in the committed candidate record.

It is written around a new `_rule_text_problems(record)` helper **because a naive form has no RED**.
`tests/test_demo1a_profile_records.py:172` already asserts the record's rule ids equal
`tuple(sorted(conditions.MEMBERSHIP_RULES))`, and `:185` already asserts `entry["text"] ==
conditions.MEMBERSHIP_RULE_TEXT[rule]` inside the loop over all six rules; text mismatches today are
`[]`, and nothing in this plan touches `MEMBERSHIP_RULE_TEXT`. An item restating those would have
passed the moment it was written and the saved RED would have read `17 passed`. Both existing
assertions are left exactly as they are.

The helper carries two named constants, `RULE_TEXT_DIFFERS` and `RULE_ID_ON_ONE_SIDE_ONLY`, each
with a planted leg asserting an exact one-element list: one rule's text reworded in memory, and one
rule id dropped in memory. No file on disk is planted. This is override 39 made executable -- a
later reword of either side is reported, rather than the module and the reviewed document silently
diverging.

## Every measured figure, as the runner reported it

| Figure | Pre-registered | Measured | File it came from |
|---|---|---|---|
| collect-only before Task 1 | 35 and 16 | `51 tests collected in 0.27s` over the two files | `tests/test_demo1a_profile_conditions.py`, `tests/test_demo1a_profile_records.py` |
| Task 1 RED | `3 failed, 35 passed` | `3 failed, 35 passed in 28.95s` | `tests/test_demo1a_profile_conditions.py` |
| Task 1 green, conditions | `38 passed` | `38 passed in 30.23s` | same |
| Task 1 green, records | `16 passed` | `16 passed in 24.50s` | `tests/test_demo1a_profile_records.py` |
| Task 1 DEMO-0 regression | `1133 passed` | `1133 passed in 1790.29s (0:29:50)` | `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py` |
| Task 2 precondition collect-only | `38 tests collected` | `38 tests collected in 0.14s` | `tests/test_demo1a_profile_conditions.py` |
| Task 2 RED, conditions | `2 failed, 38 passed` | `2 failed, 38 passed in 30.43s` | same |
| Task 2 RED, records | `1 failed, 16 passed` | `1 failed, 16 passed in 23.63s` | `tests/test_demo1a_profile_records.py` |
| Task 2 green, conditions | `40 passed` | `40 passed in 27.97s` | `tests/test_demo1a_profile_conditions.py` |
| Task 2 green, records | `17 passed` | `17 passed in 23.93s` | `tests/test_demo1a_profile_records.py` |
| Task 2 DEMO-0 regression | `1133 passed` | `1133 passed in 1828.38s (0:30:28)` | `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py` |
| plan-end glob | `1124 passed`, 30 files | `1124 passed in 1163.67s (0:19:23)`; `1124 tests collected`, 30 distinct files | `tests/test_demo1a_*.py` |
| threat-row audit | `(6, [])` | `(6, [])`, `EXIT=0`, 6 register rows parsed from the **last** opening tag | `$S/p2310_threat_audit.py` |
| line-length gate | `1 failed, 7 passed` | `1 failed, 7 passed in 2.90s` and `in 2.56s`; `arrived:` names only `src/hayes_verify/demo1a_reconciliation.py` | `tests/test_lint_line_length_regression.py` -- carried debt (override 25), never repaired here |
| `ruff check` on the edited files | clean | `All checks passed!` at both tasks | `ruff` |
| porcelain | 265 | 265 at plan start, 265 after Task 1's commit, 265 after Task 2's commit, byte-identical to the start file each time | `git status --porcelain` |
| `../ems` | pinned | HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`, 116 lines, sha256 `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`, at both tasks | override 27's three commands |

Every figure matched its pre-registration. Nothing was fitted, and nothing had to be written down
as a divergence.

Both DEMO-0 regression runs took about 30 minutes against the plan's "about 22 minutes". That is
the top of the known 8.5-30 minute spread for this tree and is not a signal about the change.

## Load-bearing legs, and the scratch plugins that observed them failing

Both new refusals are proven load-bearing by a leg that rebinds a name the module resolves through
its own globals at call time, and each leg was observed failing under both scratch plugins override
30 requires, each printing its install line:

| Leg | Plugin, entry point rebound | Plugin, predicate neutralised |
|---|---|---|
| `::test_the_condition_two_vocabulary_check_is_load_bearing` | `p2310_t1_entry` -- `1 failed, 37 deselected in 0.11s` | `p2310_t1_predicate` -- `1 failed, 37 deselected in 0.23s` |
| `::test_the_row_owner_invariant_is_load_bearing` | `p2310_t2_entry` -- `1 failed, 39 deselected in 0.29s` | `p2310_t2_predicate` -- `1 failed, 39 deselected in 0.11s` |

Each leg also failed in the RED runs, before the check it exercises existed at all, which is the
stronger observation: the check was genuinely absent rather than simulated absent. The commands and
install lines are quoted verbatim in `23-RED-OBSERVATIONS.md`.

## Deviations from Plan

### 1. Condition 2's resolved branch is a complement, not a membership test

**Found during:** Task 1, part A.

The plan's part A says to declare `_RESOLVED_APPLICABILITIES` and then, "for a resolved token",
raise unless the code is resolving. Taken as a direct `applicability in _RESOLVED_APPLICABILITIES`
test, that would have made the plan's own load-bearing leg unobservable: with the vocabulary
predicate neutralised, an unrecognised token would fall to `NOT_DEMONSTRATED`, not to the
`DEMONSTRATED` cell the leg is required to observe.

**Resolution.** `_UNRESOLVED_APPLICABILITIES` is derived as
`frozenset(EXPECTED_APPLICABILITY_VOCABULARY) - _RESOLVED_APPLICABILITIES`, and the branch tests
that. Both frozensets are declared as the plan requires and both are used; nothing is retyped; a
token added to the resolver's vocabulary lands in exactly one of the two sets; and the vocabulary
check is the only gate between an unrecognised token and the authority-present branch, which is
what makes it observable. The reason is recorded in a comment beside `_condition_two` and in the
RED section. This is a shape decision inside the plan's own behaviour clause, not a change of
behaviour: in the real module the two forms are equivalent, because the vocabulary gate has already
run.

### 2. The leg's record carries a resolving code

**Found during:** Task 1, the RED.

The orchestrator's and the planner's reproductions used `EMS_CONTROL_ENTRY_ABSENT`. The
load-bearing leg uses `RESOLVED_APPLICABLE` instead, so that the vocabulary check is the only gate
it crosses and the leg isolates exactly one predicate. Both reproductions' records appear
unchanged in `::test_an_unknown_resolver_applicability_token_raises_rather_than_reading_demonstrated`.

### 3. `ruff format --check` is not run

**Found during:** Task 1, part B.

`ruff format --check` reports six pre-existing hunks in `demo1a_profile_conditions.py` and four in
`tests/test_demo1a_profile_conditions.py` that predate this plan, so the repository does not
enforce it. The lint contract here is `ruff check` (override 8) plus
`tests/test_lint_line_length_regression.py` (override 25), and both were run at both tasks. Nothing
was reformatted, and `ruff check --fix` was never run (T-1-11).

### 4. The plan's `== 7` capability pin moved to 8, not to a new pair for `candidate_control_ids`

**Found during:** Task 2, part A. Not a deviation from the plan -- the plan directed exactly this
-- but recorded because a reader of the diff sees only the moved pin. `candidate_control_ids` was
already a `CAPABILITY_CONTROL_GATES` entry paired with
`::test_each_membership_rule_admits_its_pre_registered_synthetic_set`, so the new pair names
`row_owner_problems` and the existing pair is untouched.

## Caller sweep

Wave 9's lesson -- that an `ast` sweep for callers of a shared *builder* misses call sites that
construct the same fixture shape directly -- was applied to the assertion entry points rather than
to a builder. `git grep` over every tracked `.py` for `candidate_control_ids`, `excluded_controls`,
`candidate_controls` and `candidate_record` finds them only in
`src/hayes_verify/demo1a_profile_conditions.py` and the two test files; the four `scripts/*.py`
hits are unrelated Wave 2D CSV work that reads a `candidate_controls` spec key and never imports
this module. Every row those callers pass comes from `_with_owner`, `_cell`, `_synthetic_map` or the
committed map, and each gives every non-DEMONSTRATED cell a scalar owner. The `1124 passed` glob is
the confirmation that no call site was missed.

## Not touched

`_rule_four`, `_not_demonstrated_owned`, `MEMBERSHIP_RULE_TEXT`, `_NOT_A_PROFILE`, `_DIGEST_RULE`,
`_SLUG_RULE`, `_EMPTY_CANDIDATE_NOTE`, every `docs/demo1a/` record,
`23-CHECKPOINT-PROFILE-REVIEW.md`, `23-REVIEW-PACKET.md`, `23-RULING-OUTCOME.md`, every schema,
every `demo0_*` file, `demo1a_applicability_resolution.py`, `demo1a_checkpoint_ancestry.py`,
`demo1a_profile_consumption_gate.py`, `.planning/STATE.md`, `.planning/ROADMAP.md` and
`.planning/REQUIREMENTS.md`. Each is proved by a named command whose result is recorded below. No
DEMO-0 loader, `evaluate_conditions` or `_evaluate_applicability_condition` was called; IN-02,
IN-03, IN-05 and IN-07 were not closed (override 40).

| Command | Result |
|---|---|
| `git diff --quiet -- docs/demo1a/` | `EXIT=0` at both tasks |
| override 39's four-path `git diff --quiet` | `EXIT=0` at both tasks |
| override 28's five-path `git diff --quiet 23094e6877...` | `EXIT=0` at both tasks |
| `git diff --quiet -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md schemas/` | `EXIT=0` at both tasks |
| `git grep -n -e '"APPLICABLE"' ... -- src/hayes_verify/demo1a_profile_conditions.py` | `EXIT=1`, zero lines |
| override 31's byte check over every written file | `[]`, `EXIT=0` at both tasks |
| override 33's interpreter sweep over `23-*.md` | `[]`, `EXIT=0` at both tasks |
| `23-RED-OBSERVATIONS.md` numstat | `88 0` at Task 1, `119 0` at Task 2 -- no line removed |
| `git show --name-status --format= HEAD` | exactly 3 files at Task 1, exactly 4 at Task 2 |

## Commits

| Commit | Subject |
|---|---|
| `6fdfacbe35` | `fix(23-10): refuse an unrecognised or non-resolving condition-2 record (CR-02)` |
| `8cf2d792a3` | `fix(23-10): refuse a row whose blocking cell has no owner, and pin the rule texts (WR-05)` |

This summary is committed third, as `docs(23-10): summarize the condition-2 vocabulary and
row-owner invariant plan`. Its own sha is deliberately not quoted here: a document cannot name the
commit that creates it, and a sha written before the commit exists is a claim rather than a
measurement.

## Threat Flags

None. Every file this plan touched is inside the surface `23-10-PLAN.md`'s `<threat_model>` already
covers, and nothing here adds a network endpoint, an auth path, a file-access pattern or a schema
change at a trust boundary. The two changes both move a trust boundary in the refusing direction:
the Phase 22 resolver's output is now validated at the Phase 23 derivation rather than assumed, and
the condition map is now validated at the membership-rule boundary rather than assumed.

Every row of the register is a `mitigate` naming a test that now exists as a top-level function --
audited by `$S/p2310_threat_audit.py`, which parses the block from the **last** opening tag, asserts
the row count is 6, and prints `(6, [])`.

## Self-Check: PASSED

Re-measured after the last commit, not carried forward from the runs above:

- Every commit this summary names is in `git log`: `6fdfacbe35` and `8cf2d792a3`.
- Every file this plan claims to have written is on disk: the module, the two test files,
  `23-RED-OBSERVATIONS.md` and this summary.
- The six symbols this plan claims to have added are in the committed files:
  `_applicability_recognised`, `row_owner_problems` and `_require_owned_row` are in
  `src/hayes_verify/demo1a_profile_conditions.py`; `_rule_text_problems` is in
  `tests/test_demo1a_profile_records.py`.
- `git diff --quiet -- docs/demo1a/` prints `EXIT=0`: no committed record was regenerated.
- The threat-row audit prints `(6, [])` with `EXIT=0` over the committed test files.
- `git status --porcelain` reads 265 lines and is byte-identical to the file taken before Task 1.
