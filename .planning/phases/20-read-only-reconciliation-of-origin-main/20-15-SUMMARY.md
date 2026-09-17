---
phase: 20-read-only-reconciliation-of-origin-main
plan: 15
subsystem: security
tags: [u-02, u-03, wr-05, wr-06, in-08, demo1a, reconciliation, jsonschema, claude-md-threat-models]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "20-SECURITY.md's U-02/U-03 unregistered-surface findings; 20-REVIEW.md's WR-03/WR-05/WR-06 and IN-08 findings; the committed 289-row record and its schema; 20-14's every_row_rationale_problems and FINAL_STATE_COUNTS additions to tests/test_demo1a_reconciliation.py"
provides:
  - "ORIGIN_RECORD_UNREADABLE and ORIGIN_RECORD_NOT_AN_OBJECT: _origin_record now refuses an unreadable or non-object origin blob instead of returning None (U-02, review WR-03)"
  - "GROUP_RULE_SUFFIX_MISSING: derive_group now refuses a malformed prefix_suffix group rule instead of silently skipping it (U-03, review WR-06)"
  - "The D20-08 branch_blob/presence_class coupling encoded in schemas/demo1a_reconciliation_record.schema.json, both directions, with negative controls (review WR-05)"
  - "The prefix_suffix suffix coupling encoded in population_group_rules' rule item schema (review WR-06)"
  - "uniqueItems: true on unjudged_paths and charter_clauses (review IN-08)"
  - "Ten new tests across tests/test_demo1a_reconciliation.py and tests/test_demo1a_reconciliation_schema.py, each observed RED against a planted defect before the corresponding GREEN"
affects: [phase-21]

actuals:
  tokens: 4151
  tasks: 3
  commits: 3
  plan_head_before: fe78c26624b8e6ae87a71d70108135e7501afd65

tech-stack:
  added: []
  patterns:
    - "A refusal that gates on the same predicate that decides whether a blob is read at all (_needs_origin_record), so the refusal narrows what a read result is allowed to mean without widening which blobs get read -- proven by a dedicated 'never called' test on the injected read_blob, not by inspection."
    - "A malformed authored-data rule (a prefix_suffix group rule with a bad suffix) refused at load time by the derivation that consumes it, with the identical constraint mirrored at the schema that validates the authored file -- two independent enforcement points for one invariant, per the pattern already used elsewhere in this module (load_group_rules' own JSON-Schema validation plus its explicit checks)."
    - "A schema description already narrowly worded (D20-08's root-description sentence) needed no edit once the schema caught up to it -- the correction was entirely in the schema, not in the prose making the claim."

key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_reconciliation.py
    - schemas/demo1a_reconciliation_record.schema.json
    - tests/test_demo1a_reconciliation.py
    - tests/test_demo1a_reconciliation_schema.py

key-decisions:
  - "U-02 closed as a refusal (ORIGIN_RECORD_UNREADABLE / ORIGIN_RECORD_NOT_AN_OBJECT), never a downstream pin -- following load_manifest's and AdoptionManifestRefusedError's precedent that a check unable to start must refuse rather than report an empty result."
  - "U-03 closed by refusing a malformed prefix_suffix rule inside derive_group's own iteration (GROUP_RULE_SUFFIX_MISSING), evaluated before the prefix/suffix string operations that would otherwise TypeError on a null suffix -- so the refusal fires for any path that reaches the malformed rule during the scan, not only for a path whose prefix happens to match it."
  - "The schema's D20-08 coupling, the prefix_suffix suffix coupling, and uniqueItems on unjudged_paths/charter_clauses were added without touching the root description's D20-08 sentence -- it was already narrowly worded and is now made literally true by the new constraint, exactly as the plan's action text required."
  - "No edit to tests/test_demo1a_reconciliation_schema.py was needed in Task 3: the five negative controls Task 1 wrote already passed, unmodified, once the schema was amended. Task 3's own commit therefore contains only the schema file -- see Deviations."

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "U-02 closed: _origin_record raises ReconciliationRefusedError (ORIGIN_RECORD_UNREADABLE) on a decode failure, an OS failure, or unparseable JSON, and ORIGIN_RECORD_NOT_AN_OBJECT when the parsed value is not a JSON object -- replacing the swallowing except clauses and the non-object fallthrough that let an unreadable blob reach derive_authority_basis as None and stand unblocked under a reuse/adapt judgement. The fail-open was replayed uncaught before the refusal existed, and the read-gate (_needs_origin_record) is unchanged."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_an_origin_blob_that_is_not_a_json_object_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_a_path_whose_basis_does_not_depend_on_its_blob_is_never_read"
        status: pass
      - kind: integration
        ref: "RED observed and quoted verbatim: 6 failed / 121 passed in tests/test_demo1a_reconciliation.py, all six failures identified as the new origin-record and prefix_suffix controls; GREEN observed: 127 passed"
        status: pass
    human_judgment: false
  - id: D2
    description: "U-03 closed: derive_group raises ReconciliationRefusedError (GROUP_RULE_SUFFIX_MISSING) for a prefix_suffix rule whose suffix is not a non-empty string, replacing the isinstance guard that let such a rule fall through with no refusal and no diagnostic. The well-formed derivation over all 289 population paths reproduces the committed group_counts exactly, proving no behaviour changed for valid input, and the fail-open was replayed uncaught before the refusal existed."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_a_prefix_suffix_group_rule_without_a_suffix_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_group_derivation_is_unchanged_for_every_well_formed_rule"
        status: pass
      - kind: integration
        ref: "authority_basis_counts and group_counts measured unchanged against the committed record after the change (bound-interpreter one-liner)"
        status: pass
    human_judgment: false
  - id: D3
    description: "WR-05 closed: the record schema's row.allOf gains both directions of the D20-08 coupling -- UNTRACKED_SAME/UNTRACKED_DIFF/ABSENT rows require branch_blob null, TRACKED_SAME/TRACKED_DIFF rows require branch_blob to be a commit_sha -- so the root description's existing claim that the schema encodes D20-08 is now literally true. The two negative controls were observed rejecting the committed record's own unmutated schema before the coupling existed, then observed passing after."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_an_untracked_row_cannot_carry_a_branch_blob"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_a_tracked_row_cannot_have_a_null_branch_blob"
        status: pass
      - kind: integration
        ref: "the committed record validates with zero errors against the amended schema (bound-interpreter one-liner)"
        status: pass
    human_judgment: false
  - id: D4
    description: "WR-06 and IN-08 closed: population_group_rules' rule item gains an if/then requiring a prefix_suffix rule's suffix to be a non-empty string, and unjudged_paths / charter_clauses both gain uniqueItems: true, matching schemas/demo1a_adoption_manifest.schema.json. All three negative controls were observed rejecting before the constraints existed, then observed passing after; the committed group rules validate with zero errors against the amended schema."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_a_prefix_suffix_rule_without_a_string_suffix_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_a_repeated_unjudged_path_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_a_repeated_charter_clause_is_rejected"
        status: pass
      - kind: integration
        ref: "the committed group rules validate with zero errors against the amended population_group_rules definition (bound-interpreter one-liner)"
        status: pass
    human_judgment: false

duration: ~75 min
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 15: Two unregistered fail-opens closed as refusals; two schema descriptions made true

**`_origin_record` and `derive_group` now refuse rather than silently permit an unreadable authority input or a malformed group rule (U-02, U-03), and the record schema now encodes the D20-08 coupling and the prefix_suffix/uniqueItems constraints its own description and adjacent schema already implied (WR-05, WR-06, IN-08) -- every new control observed RED against a planted defect, both fail-opens replayed uncaught before either refusal existed.**

## Performance

- **Duration:** ~75 min (including a ~17-minute DEMO-0 regression run and several multi-minute
  backgrounded pytest runs per the phase's own timing constraints)
- **Started:** 2026-09-16T21:00:00-04:00 (approx.)
- **Completed:** 2026-09-16T~22:15:00-04:00
- **Tasks:** 3 of 3
- **Files modified:** 4 (0 created)
- **Commits:** 3, measured by `git rev-list --count fe78c26624..HEAD` against the dispatch-recorded
  base `fe78c26624b8e6ae87a71d70108135e7501afd65`

## Accomplishments

- **U-02 closed as a refusal, not a pin, following `load_manifest`'s precedent.** `_origin_record`
  used to swallow `UnicodeDecodeError`, `OSError` and `json.JSONDecodeError`, and silently turn a
  non-object parse into `None`. All four paths now raise `ReconciliationRefusedError` --
  `ORIGIN_RECORD_UNREADABLE` for the first three, `ORIGIN_RECORD_NOT_AN_OBJECT` for the fourth.
  Before the refusal existed, the fail-open was replayed uncaught outside pytest: an unreadable
  registry blob's derived basis fell to `NONE_BY_RULE`, the row was **not** authority-blocked, and
  a `reuse` judgement of it stood under `TECHNICAL_STATE_STANDS` -- quoted verbatim below. The
  `_needs_origin_record` read-gate is untouched, and a dedicated test proves the refusal never
  widens which blobs get read: an injected `read_blob` that raises `AssertionError` if called is
  never called for a path outside the gate.
- **U-03 closed the same way.** `derive_group`'s `isinstance(rule["suffix"], str)` guard let a
  `prefix_suffix` rule with a `None` or empty suffix fall through with no refusal and no
  diagnostic -- caught only by the pinned `group_counts` and mutant M20-12, neither of which fires
  at the point the rule breaks. `derive_group` now raises `ReconciliationRefusedError`
  (`GROUP_RULE_SUFFIX_MISSING`) as soon as it encounters a `prefix_suffix` rule whose suffix is not
  a non-empty string -- before attempting the prefix/suffix string match that would otherwise raise
  a `TypeError` on `None`. The fail-open was also replayed uncaught first: setting the one committed
  `prefix_suffix` rule's suffix to `None` and calling `derive_group` on a real `registry/*_rules.json`
  path silently returned `"other"` instead of `"evaluator-registry-or-family"`, with no error and no
  diagnostic -- quoted verbatim below. The regression leg
  (`test_the_group_derivation_is_unchanged_for_every_well_formed_rule`) proves `derive_group` over
  all 289 population paths, using the committed rules, still reproduces the pinned `group_counts`
  exactly.
- **The schema now encodes what its own description already claimed (WR-05).** The root
  description's sentence about D20-08 (`branch_blob` is null for an untracked twin) was accurate
  prose describing a guarantee the *builder* enforced (`test_no_untracked_twin_content_or_digest_enters_the_record`)
  but that the *schema* did not structurally require. `row.allOf` now carries both directions: an
  `ABSENT`/`UNTRACKED_SAME`/`UNTRACKED_DIFF` row's `branch_blob` must be `null`, and a
  `TRACKED_SAME`/`TRACKED_DIFF` row's `branch_blob` must be a `commit_sha` -- both directions
  measured safe against the committed record (219 + 10 + 38 null, 19 + 3 set) before being written.
  No word of the root description needed narrowing; it is now literally true.
- **The `prefix_suffix` schema coupling and the two `uniqueItems` constraints (WR-06, IN-08).**
  `population_group_rules`' rule item gains an `if`/`then`: a `prefix_suffix` rule's `suffix` must
  now be a non-empty string, matching the `derive_group` refusal at the code level.
  `unjudged_paths` and `charter_clauses` both gain `uniqueItems: true`, matching
  `schemas/demo1a_adoption_manifest.schema.json`'s existing convention. `additionalProperties: false`
  is untouched at every level, and nothing existing was relaxed.
- **Every new control was observed RED against a planted defect before it was trusted.** Task 1's
  RED commit implemented nothing in `src/` or the schema: it wrote all ten new tests, observed
  6 failed / 121 passed in `tests/test_demo1a_reconciliation.py` and 5 failed / 25 passed in
  `tests/test_demo1a_reconciliation_schema.py`, with every failure identified as one of the new
  controls and zero pre-existing regressions. Task 2's GREEN made the `src/` change and observed
  127 passed in `tests/test_demo1a_reconciliation.py`. Task 3's GREEN made the schema change and
  observed 30 passed in `tests/test_demo1a_reconciliation_schema.py` and 170 passed across the
  three adjacent suites named in its `<verify>`.
- **No mutant was disarmed.** `tests/test_demo1a_reconciliation_mutation_kills.py` was run
  explicitly (19 passed, 173.49s) after Task 2's `src/` change, confirming M20-08, M20-09, M20-10
  and M20-12 are still killed by their named controls.
- **No DEMO-0 component was reclassified.** Per the plan's own constraint 13, all 30
  `tests/test_demo0_*.py` files were run after the `src/hayes_verify/demo1a_reconciliation.py`
  change: 1119 passed in 1010.71s (0:16:50), 0 failed.
- **`docs/demo1a/` and `pyproject.toml` were never touched.** `git diff --stat -- docs/demo1a` was
  empty at every measurement point in this plan (after each of the three commits and at the final
  plan-level verification), and `git diff --quiet -- pyproject.toml` exited `0` throughout.
- **No judgement, rationale, count, tracking file, or unrelated Wave 2D path was touched.**
  `git status --porcelain` measured 265 lines / 258 untracked after every commit in this plan,
  identical to the phase-start baseline and to the value at the start of this dispatch.

## U-02 Replay (quoted verbatim, Task 1, before `ORIGIN_RECORD_UNREADABLE` existed)

Run outside pytest, with the bound interpreter, against
`registry/wave2d_evaluator_registry_v1_10.json` (a real population path whose committed row reads
`authority_basis: CANDIDATE_OR_DRAFT_REGISTRY`):

```
record: None
basis: NONE_BY_RULE
authority_blocked: False
derive_final_state: {'final_state': 'reuse', 'precedence_arm': 'TECHNICAL_STATE_STANDS'}
```

`_origin_record` was called with a `read_blob` that raises `UnicodeDecodeError`. The old code
swallowed the error and returned `None`; `derive_authority_basis` fell through to `NONE_BY_RULE`;
`derive_authority_blocked` returned `False` for a `reuse` judgement declaring no authority
dependency; and `derive_final_state("reuse", False)` computed `TECHNICAL_STATE_STANDS` -- a `reuse`
judgement of an artifact nobody could read stood, unblocked.

## U-03 Replay (quoted verbatim, Task 1, before `GROUP_RULE_SUFFIX_MISSING` existed)

Run outside pytest, with the bound interpreter, against the committed group rules with the one
`prefix_suffix` rule's `suffix` set to `None`:

```
before (suffix intact): evaluator-registry-or-family
after (suffix set to None): other
```

`derive_group("registry/dependency_supply_chain_rules.json", rules)` silently changed its answer
with no error and no diagnostic -- the exact silently-inert mode U-03 describes.

## RED Observations (quoted verbatim, Task 1)

`tests/test_demo1a_reconciliation.py`:

```
FAILED tests/test_demo1a_reconciliation.py::test_a_prefix_suffix_group_rule_without_a_suffix_is_refused[none]
FAILED tests/test_demo1a_reconciliation.py::test_a_prefix_suffix_group_rule_without_a_suffix_is_refused[empty-string]
FAILED tests/test_demo1a_reconciliation.py::test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority[unicode-decode-error]
FAILED tests/test_demo1a_reconciliation.py::test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority[os-error]
FAILED tests/test_demo1a_reconciliation.py::test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority[invalid-json-bytes]
FAILED tests/test_demo1a_reconciliation.py::test_an_origin_blob_that_is_not_a_json_object_is_refused
6 failed, 121 passed in 115.31s (0:01:55)
```

`tests/test_demo1a_reconciliation_schema.py`:

```
FAILED tests/test_demo1a_reconciliation_schema.py::test_an_untracked_row_cannot_carry_a_branch_blob
FAILED tests/test_demo1a_reconciliation_schema.py::test_a_tracked_row_cannot_have_a_null_branch_blob
FAILED tests/test_demo1a_reconciliation_schema.py::test_a_prefix_suffix_rule_without_a_string_suffix_is_rejected
FAILED tests/test_demo1a_reconciliation_schema.py::test_a_repeated_unjudged_path_is_rejected
FAILED tests/test_demo1a_reconciliation_schema.py::test_a_repeated_charter_clause_is_rejected
5 failed, 25 passed in 3.43s
```

Every failure is one of the ten new controls; every pre-existing test in both files still passed.

## GREEN Observations

Task 2 (`src/hayes_verify/demo1a_reconciliation.py`):

```
127 passed in tests/test_demo1a_reconciliation.py -- 118.07s (0:01:58)
```

Plus: `--summary-only` exits `0` with no `Reconciliation`-prefixed stderr line or traceback;
`authority_basis_counts` and `group_counts` measured unchanged against the committed record; 19
passed in `tests/test_demo1a_reconciliation_mutation_kills.py` (173.49s), confirming M20-08,
M20-09, M20-10 and M20-12 are still killed.

Task 3 (`schemas/demo1a_reconciliation_record.schema.json`):

```
30 passed in tests/test_demo1a_reconciliation_schema.py -- 3.73s
170 passed across tests/test_demo1a_reconciliation.py, tests/test_demo1a_reconciliation_markdown.py,
tests/test_demo1a_adoption_manifest.py -- 180.60s (0:03:00)
```

Plus: `--summary-only` exits `0`; the committed record and the committed group rules both validate
with zero errors against the amended schema (measured directly, not inferred).

Plan-level full verification suite (all five files named in `<verification>`):

```
219 passed in 350.48s (0:05:50)
```

DEMO-0 regression (all 30 `tests/test_demo0_*.py` files, per constraint 13):

```
1119 passed in 1010.71s (0:16:50)
```

## Task Commits

1. **Task 1: RED -- replay both fail-opens uncaught, then observe every new leg failing** -
   `f04d2c293e` (test)
2. **Task 2: GREEN -- refuse an unreadable authority input and an inert group rule** -
   `a73344bc27` (feat)
3. **Task 3: GREEN -- make the schema encode what its own description claims** -
   `383db9098e` (feat)

`git rev-list --count fe78c26624..HEAD` measures **3**, matching the three task commits above; the
dispatch prompt directed no separate metadata commit for this plan
(`<project_tracking_override>` routes STATE.md/ROADMAP.md/REQUIREMENTS.md updates to the
orchestrator, by hand, at phase close), so this SUMMARY's own commit is the plan's fourth and
final commit.

## Files Modified

- `src/hayes_verify/demo1a_reconciliation.py` (+58/-13) - `ORIGIN_RECORD_UNREADABLE`,
  `ORIGIN_RECORD_NOT_AN_OBJECT`, `GROUP_RULE_SUFFIX_MISSING`, the refusing `_origin_record` and
  `derive_group`
- `schemas/demo1a_reconciliation_record.schema.json` (+28) - the two `presence_class`/`branch_blob`
  couplings, the `prefix_suffix` suffix coupling, `uniqueItems` on `unjudged_paths` and
  `charter_clauses`
- `tests/test_demo1a_reconciliation.py` (+100) -
  `test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority`,
  `test_an_origin_blob_that_is_not_a_json_object_is_refused`,
  `test_a_path_whose_basis_does_not_depend_on_its_blob_is_never_read`,
  `test_a_prefix_suffix_group_rule_without_a_suffix_is_refused`,
  `test_the_group_derivation_is_unchanged_for_every_well_formed_rule`
- `tests/test_demo1a_reconciliation_schema.py` (+66) -
  `test_an_untracked_row_cannot_carry_a_branch_blob`,
  `test_a_tracked_row_cannot_have_a_null_branch_blob`,
  `test_a_prefix_suffix_rule_without_a_string_suffix_is_rejected`,
  `test_a_repeated_unjudged_path_is_rejected`, `test_a_repeated_charter_clause_is_rejected`

## Decisions Made

See `key-decisions` in the frontmatter above (refusal not pin for both U-02 and U-03, following
`load_manifest`/`AdoptionManifestRefusedError`'s precedent; the suffix check ordered before the
prefix/suffix string match so it fires for any path reaching the malformed rule; the root
description left unedited since it was already narrowly worded; no test-file edit needed in
Task 3).

## Deviations from Plan

### Auto-fixed Issues

None -- no bug, missing-critical-functionality, or blocking issue was found or fixed beyond what
the plan's own tasks specified.

### Documented Clarification

**1. Task 3's acceptance criterion text vs. its actual commit contents.** Task 3's acceptance
criteria state that `git show --name-status --format= HEAD` should list "exactly the schema and
its test file." Task 1 already wrote all five of Task 3's negative controls in their final,
correct form, and Task 3's own action text is explicit that "the five negative controls Task 1
wrote must now pass" and "do not add or weaken an assertion to make one pass." Since the schema
change alone made all five pass unmodified, no edit to `tests/test_demo1a_reconciliation_schema.py`
was needed or made in Task 3, and `git show --name-status --format= HEAD` for Task 3's commit
(`383db9098e`) lists exactly `schemas/demo1a_reconciliation_record.schema.json`. All five negative
controls are nonetheless verified moving from red (Task 1's RED commit) to green (Task 3's GREEN
commit) as a consequence of the schema change and of nothing else -- the substantive intent of the
acceptance criterion is satisfied; only the literal file list differs from what the criterion's
text anticipated.

**Total deviations:** 0 auto-fixed. 1 documented clarification (no code or test change; a factual
note on which files a commit legitimately touched).
**Impact on plan:** None. All success criteria are met by measurement, not by inspection.

## Issues Encountered

None. `ruff check` on the one edited `src/` file (`demo1a_reconciliation.py`) required two
line-length wraps at authoring time (rewording, per CLAUDE.md's lint contract -- never adding to
the E501 carve-out set), both resolved before the first commit. No lint issue in either test file
or the schema (JSON is not linted).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Both U-02 and U-03 are closed as refusals, and WR-05/WR-06/IN-08 are closed at the schema.
  `20-SECURITY.md`'s `threats_open: 2` (T-20-19, T-20-38, both `high`) is unaffected by this plan --
  those are addressed by other gap-closure plans in this wave (20-11, 20-12); this plan's three
  U-items and two WR/IN items were all below the `security_block_on: high` threshold or entirely
  unregistered before this plan.
- `20-SECURITY.md`'s "Unregistered attack surface" section names U-02 and U-03 by source location;
  a future `/gsd-secure-phase 20` re-run should find both now registered with named enforcing
  checks, per this plan's threat rows T-20-134 through T-20-141.
- No content under `docs/demo1a/` was touched; no judgement, rationale, or count was edited in
  either direction. `git diff --stat -- docs/demo1a` measured empty at every check point in this
  plan.
- No `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper was called; `STATE.md`,
  `ROADMAP.md` and `REQUIREMENTS.md` are untouched by this plan, per `<project_tracking_override>`
  -- phase tracking is the orchestrator's, by hand, at close.
- `git status --porcelain` measured 265 lines / 258 untracked at the end of every commit in this
  plan, identical to the phase-start baseline and to the value at the start of this dispatch --
  nothing of this plan's work is uncommitted, and none of the unrelated Wave 2D work was disturbed.
- Dispatch base HEAD: `fe78c26624` (`fe78c26624b8e6ae87a71d70108135e7501afd65`). Commit count
  measured by `git rev-list --count fe78c26624..HEAD`: **3**.

## Self-Check: PASSED

All three key files confirmed on disk with `[ -f ]`; all three task commits confirmed in
`git log --oneline -5`; `git status --porcelain` measured 265 lines (matches the phase-start and
dispatch-start baseline); `git diff --quiet -- pyproject.toml` exits 0; `git diff --stat --
docs/demo1a` empty; the committed record and the committed group rules both validate with zero
errors against the amended schema by direct measurement; every `::name` cited above resolves to a
real top-level `def` in `tests/*.py`, confirmed by AST scan (`UNRESOLVED == []`).

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
