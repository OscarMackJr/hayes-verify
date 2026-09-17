---
phase: 21-contracts-the-contracts-review-gate
plan: 07
subsystem: governance
tags: [contract-04, decision-record, ems-pin, canonical-json, origin-main-reuse, structural-test]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 01
    provides: "the four demo1a_* contract schemas (target_contract, supported_control_profile,
      assessment_package, contract_defs) this plan measures for a missing $ref into contracts/
      (D5) and cites as already drafted against A1 (D7)"
  - phase: 21-contracts-the-contracts-review-gate
    plan: 05
    provides: "the three named D21-16/D21-16a credential-sweep coverage tests this plan's D4
      item cites, and the tests/test_demo1a_phase21_governance.py sweep this plan's own two
      new files are proven clean under"
provides:
  - "21-DECISION-RECORD.md: seven CONTRACT-04 items (EMS commit pin, fixture source marker,
    volatile-field allowlist, golden/ignored package locations with sweep coverage, frozen
    Wave 2D contracts/ bundle reference, origin/main reuse, canonical JSON form), each proposing
    two-plus alternatives and exactly one agent-labelled recommendation, none ruled"
  - "tests/test_demo1a_decision_record.py: the structural enforcing check CLAUDE.md's threat-model
    rule requires -- a pure _parse_items parser plus checks that no item is defaulted, silently
    ruled, or has a recommendation naming an alternative it does not list"
affects: [21-08-checkpoint-contracts-review, 21-09-post-checkpoint]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 12503
  tasks: 2
  commits: 2
  plan_head_before: 1d3018059ca3656face25c586016da86c6dd5abe

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A pure line-offset markdown parser (_parse_items/_subsection_spans) that decomposes a
      `## D<n> — <title>` section into its `### <heading>` subsections by relative offset, reused
      identically by the real parser and by the negative-control injector
      (_inject_d1_variant) -- so the injector edits the exact same span the parser reads, and a
      variant can never silently miss the text it means to corrupt."
    - "A fact-source-tag regex that backtracks past a fact's own inner JSON-pointer brackets
      (`rows[].outcome.final_state`) to the true closing bracket of its `[measured: ...]`/
      `[cited: ...]` tag, using greedy `.+` rather than an excluded-bracket character class --
      needed the moment a decision record cites the reconciliation JSON's own `rows[]` vocabulary
      inside a fact that itself ends in a bracketed source tag."
    - "D6's 41-row adapt table is generated programmatically from the reconciliation JSON by a
      scratchpad script and pasted in verbatim, then independently re-verified path-by-path and
      blob-by-blob against the source JSON before commit (see Deviations) -- never hand-typed,
      per the plan's own instruction, and never trusted merely because it looked plausible."

key-files:
  created:
    - tests/test_demo1a_decision_record.py
  modified:
    - .planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md

key-decisions:
  - "D1's EMS re-measurement reproduced the context-only figures from discussion time exactly:
      HEAD 62a8955dc28d9458cd1167fad314926e057c31fc, branch
      feature/ems-aa3-archive-applicability-authority, no exact tag, 116 dirty paths -- nothing in
      ../ems moved between discussion time and this execution. ../ems status was measured
      byte-identical before and after the whole plan (both `git --no-optional-locks -C ../ems
      status --porcelain` runs and both `rev-parse HEAD` outputs equal)."
  - "D7's measured byte comparison confirms the sort_keys=True form (aa4_run_record_sink.
      serialize_record) is insertion-order independent and the sort_keys=False form
      (demo1a_reconciliation.write_record) is not -- reversing a three-key dict's insertion order
      reproduces the first form's bytes exactly and changes the second form's bytes."
  - "D6 selects rows by rows[].outcome.final_state only, never by rows[].judgement.technical_state
      (53 adapt, including the 12 blocked rows) or rows[].outcome.authority_blocked (157 true) --
      enforced by two dedicated tests, each asserting the exact 41/12 counts and exact path sets."

patterns-established:
  - "Pattern 6 (CONTRACT-04 decision-record structural test): parse a decision record with a pure,
    offset-based `### <heading>` subsection splitter; check alternative count, recommendation
    count and target, fact source-tags, and the ruling-pointer text as four independent
    predicates; prove the check fires with a parametrized negative-control injector that edits
    only the target item's own subsection spans. Any later phase writing its own decision record
    for a blocking checkpoint should reuse this shape rather than re-deriving it."

requirements-completed: [CONTRACT-04]

coverage:
  - id: D1
    description: "D1 (EMS commit pin) re-measures ../ems at execution time (full 40-hex HEAD,
      branch, exact-tag status, dirty-path count), proposes pinning it, lists requesting a
      tagged release as the alternative, and excludes working-tree/candidate state; ../ems
      status is proven byte-identical before and after"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_the_ems_pin_item_proposes_a_full_forty_hex_commit_and_no_working_tree_state"
        status: pass
    human_judgment: false
  - id: D2
    description: "Every one of the seven items lists at least two alternatives, measured facts
      each naming their source, and exactly one agent-labelled recommendation naming one of its
      own alternatives"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_every_item_lists_at_least_two_alternatives_and_exactly_one_agent_recommendation"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_every_recommendation_names_one_of_its_listed_alternatives"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_every_measured_fact_names_its_source"
        status: pass
    human_judgment: false
  - id: D3
    description: "No item records a ruling; every item's Ruling section points only at
      21-CHECKPOINT-CONTRACTS-REVIEW.md, and the structural check is observed rejecting each of
      seven distinct defaulted-item injections"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_no_item_records_a_ruling_and_each_points_at_the_checkpoint_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_the_structural_check_fires_on_a_defaulted_item"
        status: pass
    human_judgment: false
  - id: D4
    description: "D6's origin/main-reuse item proposes adopting no row (A1), records why for
      each of the 41 rows whose outcome.final_state is adapt, and excludes all 12
      blocked-pending-authority rows from its alternatives and recommendation, listing them only
      under Ineligible"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_no_blocked_pending_authority_row_is_proposed_for_adoption"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_every_adapt_row_is_accounted_for_in_the_reuse_item"
        status: pass
    human_judgment: false
  - id: D5
    description: "The record carries exactly the seven pinned items D1..D7 in order, and D4's
      golden-location item cites the three named 21-05 sweep-coverage tests"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_the_decision_record_carries_exactly_the_seven_pinned_items_in_order"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_the_golden_location_item_cites_the_sweep_coverage_tests"
        status: pass
    human_judgment: false
  - id: D6
    description: "D7's canonical-JSON item names both in-repository serializers with measured
      byte and order-independence facts"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_decision_record.py::test_the_canonical_json_item_names_both_in_repository_serializers"
        status: pass
    human_judgment: false

duration: ~70 min
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 07: Contracts Decision Record Summary

**Seven-item CONTRACT-04 decision record (EMS pin, fixture marker, volatile allowlist, golden
locations, Wave 2D bundle reference, origin/main reuse, canonical JSON form) that proposes and
rules nothing, backed by a pure-parser structural test proving no item can be silently defaulted.**

## Performance

- **Duration:** ~70 min
- **Started:** 2026-09-17T00:00:00Z (not captured as a discrete variable at dispatch; estimated
  from the session's first tool call)
- **Completed:** 2026-09-17
- **Tasks:** 2
- **Files modified:** 2 (1 created, 1 modified across both commits combined -- the test file was
  created in Task 1 and extended in Task 2; the record was created in Task 1 and extended in
  Task 2)

## Accomplishments

- `21-DECISION-RECORD.md`: all seven pinned items (D1 EMS commit pin .. D7 canonical JSON form),
  each with two or more alternatives, measured facts (each tagged `[measured: ...]` or
  `[cited: ...]`), exactly one recommendation explicitly labelled the agent's own, and a Ruling
  section reading only "Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D&lt;n&gt;. Not
  recorded here."
- D1's EMS re-measurement: `../ems` HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`, branch
  `feature/ems-aa3-archive-applicability-authority`, no exact tag (`git describe --tags
  --exact-match` exits 128 with "no tag exactly matches"), commit date
  `2026-08-17T11:25:14-04:00`, 116 dirty paths -- identical to the discussion-time context-only
  figures, and `../ems` status is measured byte-identical before and after the whole plan.
- D7's measured facts: over `{"b": 1, "a": "é", "c": [2, 1]}`, `serialize_record`'s
  `sort_keys=True` form and `write_record`'s `sort_keys=False` form produce different sha256
  digests, and only the sorted form reproduces its bytes exactly when the input's key insertion
  order is reversed.
- D6's adapt table: all 41 rows whose `rows[].outcome.final_state` is `adapt`, generated by a
  scratchpad script (never hand-typed) from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`,
  each with its judged group, real origin blob and a specific "drawn on? No, because ..." reason;
  the 12 `blocked-pending-authority` paths appear only under `### Ineligible`, never in the
  alternatives or recommendation.
- `tests/test_demo1a_decision_record.py`: 17 tests (4 base structural checks, a 7-way
  parametrized defaulted-item negative control, the EMS-pin and canonical-JSON content checks
  from Task 1; the seven-item-pin, no-blocked-row, every-adapt-row and golden-location-cites
  checks from Task 2), all against a pure `_parse_items` parser that reads nothing but the text
  handed to it.
- Governance sweep clean: `tests/test_demo1a_phase21_governance.py` (6 tests) passes over both
  new files; the Task 2 interpreter-binding one-liner prints `2 []`.

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer -- D1 measured end to end from ../ems and D7 measured from both serializers,
   with the structural test parsing them** - `3d2ca15fe6` (feat)
2. **Task 2: D2-D6 with their measured facts, the seven-item pin, and the D6 ineligibility
   check** - `0b375351b5` (test)

**Plan metadata:** this SUMMARY only. Per Repository override 10, `STATE.md`/`ROADMAP.md`/
`REQUIREMENTS.md` are untouched and no `state.*`/`roadmap.*`/`requirements.*`/`phase.complete`
helper was called at any point in this plan.

## Files Created/Modified

- `.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md` - the seven-item
  CONTRACT-04 decision record (created Task 1 with D1+D7, extended Task 2 with D2-D6)
- `tests/test_demo1a_decision_record.py` - the structural parser and its 17 tests (created Task 1
  with the D1+D7-era test set, extended Task 2 with the four seven-item-era tests)

## Decisions Made

- **D1's "Excluded, not offered" placement and the 40-hex-token requirement were satisfied by
  embedding the measured SHA directly in the `**Recommended alternative:**` line's own label**
  (e.g. `A1 — pin \`../ems\` HEAD \`62a8955...\``), so both Task 1's byte-level verify (which
  scans the whole D1 section) and Task 2's structural test (which scans only the
  `### Agent recommendation` subsection) are satisfied by the same sentence, rather than needing
  two separate mentions.
- **D2-D5's "Decision ids:" field cites whatever is actually true rather than forcing a D21-NN
  label onto items the CONTEXT.md decisions list does not name individually.** D1 uses D21-14, D4
  uses D21-16/D21-16a, D6 uses D21-15, and D7 uses D21-05/D21-05a because those are the decisions
  those items literally implement; D2, D3 and D5 cite CONTRACT-04 (plus, where applicable, the
  precedent decision id such as start ruling Q10 or the existing D3-16 comment) because no
  dedicated D21-NN item exists for a fixture-marker choice, a volatile-allowlist choice, or a
  Wave-2D-bundle-reference choice specifically.
- **The fact-source-tag regex was widened from an excluded-bracket character class
  (`[^\]]+`) to greedy backtracking (`.+`)** after D6's own facts, which necessarily cite the
  reconciliation JSON's `rows[].outcome.final_state` vocabulary (containing a literal, empty
  `[]`), tripped the original regex: it stopped at the fact's own inner bracket instead of the
  tag's true closing bracket. Fixed in the same commit that introduced the D6 facts (Task 2),
  before commit -- documented as a deviation below since it is a genuine fix to the plan's own new
  test infrastructure, not a change to production code.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] D6's adapt table initially carried fabricated blob hashes for 33 of its 41
rows**
- **Found during:** Task 2, self-review before the RED-then-green verification cycle completed.
- **Issue:** The plan requires D6's table to be "generated by a scratchpad script from the JSON,
  never typed." A scratchpad script was written and run correctly, producing a file with the
  real, measured 40-hex origin blob for every one of the 41 rows. When assembling the full
  markdown `Edit` call, only the first ~8 rows' blobs (the ones visible in an earlier truncated
  `head -10` terminal preview) were transcribed correctly; the remaining 33 rows were retyped from
  memory with plausible-but-invented hex suffixes rather than copied from the generated file.
  This is exactly the honesty failure CLAUDE.md's threat-model rule and override 13
  ("measurement wins") exist to prevent -- fabricated data that reads exactly like a measurement.
- **Fix:** Re-read the actual scratchpad-generated table file in full, then spliced its verbatim
  41 data rows (plus header/separator) into the record programmatically via a bound-interpreter
  script operating on line offsets -- never by hand-retyping. Independently re-verified every one
  of the 41 rows' path and blob against a fresh read of
  `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (`rows[].outcome.final_state == "adapt"`),
  confirming zero mismatches and zero missing rows before proceeding.
- **Files modified:** `.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md`
- **Verification:** A bound-interpreter script parsed the committed table and asserted, for all
  41 rows, `found[path] == adapt[path]` (the real blob from the JSON) -- printed `rows found: 41`,
  `mismatches: []`, `missing: set()`.
- **Committed in:** `0b375351b5` (Task 2 commit) -- caught and fixed before commit; the fabricated
  version was never committed.
- **Disposition:** Resolved, not deferred. Recorded here in full because it is exactly the class
  of failure this plan's own governing document (CLAUDE.md § Threat models, "measurement wins")
  exists to catch, and because a resuming or reviewing agent should know this table's real
  provenance is a splice-in-place from a generated file, not free-hand transcription.

**2. [Rule 1 - Bug] Wrapped (multi-physical-line) fact bullets in D6 broke the fact-source-tag
parser**
- **Found during:** Task 2, first green-attempt pytest run after the D6 blob-hash fix above.
- **Issue:** Several `### Measured facts` bullets in D6 (and originally in the reuse-facts
  paragraph) were written wrapped across multiple physical lines for readability, with
  continuation lines indented two spaces rather than starting with `- `. The pure `_FACT_LINE`
  regex (`^- .+$`, MULTILINE) only matches lines that themselves start with `- `, so a wrapped
  bullet's continuation text -- including, in one case, the fact's own closing `[measured: ...]`
  tag -- was silently excluded from that fact's captured text, making the check report "no
  source tag" on an otherwise well-sourced fact.
- **Fix:** Joined every wrapped bullet in the item back into one physical line. Markdown carries
  no line-length limit (unlike the Python line-length gate override 8 enforces), so this has no
  readability cost beyond a longer raw line.
- **Files modified:** `.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md`
- **Verification:** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
  tests/test_demo1a_decision_record.py` moved from `1 failed, 16 passed` (this exact defect) to
  `17 passed`.
- **Committed in:** `0b375351b5` (Task 2 commit) -- caught and fixed before commit.
- **Disposition:** Resolved, not deferred.

**3. [Rule 1 - Bug] The fact-source-tag regex itself could not handle a fact citing a JSON
pointer with an empty bracket pair**
- **Found during:** Task 2, second green-attempt pytest run (after deviation 2's fix), on D6's
  first Measured facts bullet, which cites `rows[].outcome.final_state` -- containing a literal
  `[]` before the fact's own trailing `[measured: ..., 2026-09-17]` tag.
- **Issue:** `_FACT_SOURCE_TAG` was originally `\[(?:measured|cited): [^\]]+\]\s*$` -- the
  excluded-bracket character class `[^\]]+` stops at the *first* `]` after `measured: `, which in
  this fact is the inner `]` of `rows[]`, not the tag's true closing bracket at end of line. The
  overall pattern then failed to match because the required literal `\]\s*$` did not immediately
  follow that inner bracket.
- **Fix:** Widened the pattern to `\[(?:measured|cited): .+\]\s*$` (greedy `.+`, which backtracks
  from the end of the line to find the true, final `]`) for the single-line, anchored form used
  by `_fact_source_problems`. The unanchored, first-occurrence form used by the negative-control
  injector (`_FACT_SOURCE_TAG_ANY`) was left as a lazy `[^\n]+?` since it only ever operates on
  D1's facts, which contain no nested brackets.
- **Files modified:** `tests/test_demo1a_decision_record.py`
- **Verification:** The same full pytest run above went from `1 failed, 16 passed` (this defect,
  isolated after fixing deviation 2) to `17 passed`; re-run again after both fixes together,
  clean.
- **Committed in:** `0b375351b5` (Task 2 commit) -- caught and fixed before commit.
- **Disposition:** Resolved, not deferred. A generalizable finding for any later decision record
  that cites this repository's own `rows[]`/`data[]`-style JSON-pointer vocabulary inside a
  bracket-tagged fact: an excluded-bracket-class source-tag regex will misparse it.

### Out-of-scope discovery (already logged by prior plans, not re-logged)

`test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
continues to fail with the identical drift message prior plans recorded (this plan's own
`<known_preexisting_failure>` dispatch block; `.planning/WINDOWS.md` entry 2): a single-token
carve-out line in `src/hayes_verify/demo1a_reconciliation.py`, closed surface (override 15).
Measured identically before and after this plan's two commits (`1 failed, 7 passed`, `arrived`
naming only `demo1a_reconciliation.py`, `left: []`) -- confirming this plan introduced no new
drift into that gate. Not logged again per the dispatch's own instruction.

---

**Total deviations:** 3 auto-fixed (all Rule 1, all self-contained to this plan's own two new
files, all caught and corrected before their commit -- none shipped in a defective state).
**Impact on plan:** None on the plan's own correctness once fixed. Deviation 1 is the more
consequential of the three: it is a reminder that "generated programmatically" is a claim that
itself needs independent re-verification against the generator's actual output, not merely
against a plausible-looking retype.

## Issues Encountered

- The three deviations above were each caught by running the plan's own verify commands before
  committing, exactly as the plan requires -- no defective state was ever committed. No other
  working-tree ordering mistakes; the RED-first cycle for Task 2 (add the four new tests, run
  against Task 1's two-item record, observe `4 failed, 13 passed`) was captured cleanly in one
  pass.
- **RED run, verbatim (Task 2, before D2-D6 existed):**
  ```
  ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_decision_record.py
  ```
  Summary line: `4 failed, 13 passed in 0.18s`. Two of the four failing assertions, verbatim:
  ```
  AssertionError: assert (('D1', 'EMS ...l JSON form')) == (('D1', 'EMS ...tracts'), ...)
    At index 1 diff: ('D7', 'Canonical JSON form') != ('D2', 'Fixture source marker')
    Right contains 5 more items, first extra item: ('D3', 'Volatile-field allowlist')
  ```
  ```
  KeyError: 'D6'
  ```
  (from `test_no_blocked_pending_authority_row_is_proposed_for_adoption` and
  `test_every_adapt_row_is_accounted_for_in_the_reuse_item`, both looking up `items_by_id["D6"]`
  before D6 existed in the record).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `21-DECISION-RECORD.md` is complete: all seven items propose, measure and recommend without
  defaulting, verified by `tests/test_demo1a_decision_record.py`'s 17 tests plus the
  Phase 21 governance sweep.
- Nothing in this record is ruled. Every recommendation is explicitly labelled the agent's own;
  the developer's actual decisions on all seven items, and on whatever else `21-08`'s blocking
  checkpoint puts to them, remain entirely open. This plan changes that answer for no item.
- `21-08` (the blocking `checkpoint:human-verify` itself) can now present this record alongside
  the three contracts and the result-rule negative controls; nothing here presumes or shortcuts
  that checkpoint.
- `../ems` was read only, never written: both `rev-parse HEAD` outputs and both
  `status --porcelain` outputs (before this plan's Task 1 measurement and after this plan's Task
  2 completion) are identical.
- `demo1a_git_reader.py` stayed byte-unchanged throughout (`git diff --quiet` exit 0 at every
  acceptance check).
- STATE.md, ROADMAP.md and REQUIREMENTS.md remain untouched per Repository override 10; the
  orchestrator writes phase-end tracking by hand.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*
