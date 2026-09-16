---
phase: 20-read-only-reconciliation-of-origin-main
plan: 10
subsystem: testing
tags: [recon-01, recon-02, recon-03, recon-04, judgements, generated-outputs, completion, close-record, demo1a]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader, the pinned 289-row population and the slice shape; plan 20-02's schema, writer refusals and citation resolution; plan 20-03's phase-governance sweep; plan 20-04's adoption gate; plan 20-05's markdown renderer; plan 20-06's J1-J11 authoring rules and named-group individuality check; plan 20-07's divergent-row identifier check; plan 20-08's status-quote check; plan 20-09's collision-phrasing check"
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: "the accepted classification of this branch's AA4 modules, which this plan does not re-open (D20-08, J9)"
provides:
  - 125 generated-output judgements taking the record from 164 to 289 judged, with record_status COMPLETE and unjudged_paths empty
  - a completion pin with a non-vacuity leg that reports a silently dropped path by name, plus a writer-level refusal for a COMPLETE record carrying an unjudged row
  - a parse-and-compare check over the close record's section A, so a figure retyped rather than measured is a red test
  - 20-CLOSE-MEASUREMENTS.md sections A-H, including the RECON-01..04 map from each requirement to named checks that exist and passed
  - the measured finding that reuse stayed at 0 across all 289 rows, and that the generated population is reference-only but for one empty residue report
affects: [phase-21, phase-22, phase-27]

actuals:
  tokens: 179377
  tasks: 2
  commits: 3
  plan_head_before: 1868a9019ad42222f28b444f52dbbdc3ac9a6f3e

tech-stack:
  added: []
  patterns:
    - "Pin completion against the rows rather than against the builder: completion_problems recomputes nothing, so it cannot agree with the derivation that wrote the counts it checks"
    - "Parse the close record and compare it with the artifact it describes, so a measured figure and a retyped one are mechanically distinguishable -- the mutation-ledger precedent applied to a phase's own evidence"
    - "When a precondition depends on how far a phase has got rather than on the constraint under test, it expires; plant the contradiction instead of borrowing it"
    - "Template a bulk group per subdirectory only where the subdirectory's artifacts genuinely share the deciding fact, and author individually wherever a row carries a claim of its own"

key-files:
  created:
    - docs/demo1a/judgements/generated-output.json
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-CLOSE-MEASUREMENTS.md
  modified:
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md
    - tests/test_demo1a_reconciliation.py
    - tests/test_demo1a_reconciliation_schema.py

key-decisions:
  - "Seven rows were individually authored, not the plan's five. The plan named the three TRACKED_DIFF priority2_remaining rows, the onboarding capability inventory and the onboarding gap matrix; it also required the two TRACKED_SAME rows to state that a byte-identical file is tracked at their path without asserting provenance (J9), which no per-subdirectory template could carry. Authoring them individually was the only way to meet both, and it leaves 118 templated rows against the plan's allowance of up to 120."
  - "Four templates, one per subdirectory, each stating the deciding fact for that subdirectory rather than a generic description of generated output. generated/onboarding takes serves against assessment-package, because those records publish known_limitations and negative_invariants beside their status claim; generated/wave2d and generated/archive-assessment take fails against acceptance-traceability, the first as J4's third named case verbatim and the second because AR3F publication authority was never issued here; generated/external-review takes serves because its negative_invariants list is the adoptable shape."
  - "J5 is false on the generated/onboarding template and true on the other three, and the template says why. Reading a record's shape needs no authority, and the onboarding workstream records carry no authority-bearing claim of their own -- the two that do, the capability inventory and the gap matrix, are judged individually and record it. The wave2d, archive-assessment and external-review outputs each assert something anchored to a candidate registry, an unissued publication authority or a baseline this branch does not hold, so J5 fires on all 69 of them."
  - "The three residue reports were judged apart rather than together, on what each one publishes. The family plan is not-relevant: 126 bytes whose entire content is an empty families list beside a zero count. The backlog and the summary are reference-only, because each publishes the population its zero was measured against -- the backlog gives implemented_priority2_control_count 21 beside remaining_control_count 0, and the summary states the whole derivation. That is the one transferable idea in the three, and the family plan is the one that lacks it."
  - "reuse is 0 across all 289 rows, and this wave could not have moved it: every generated artifact is a run output, so J2's byte-for-byte executable test does not apply to any of them. The phase's reuse count of zero was decided in waves 6 through 9, not here."
  - "The completion check was written to recompute nothing. It compares each root count against the rows in the committed record rather than re-deriving it through build_record, because a check that re-ran the derivation would agree with itself and prove only that the builder is deterministic."

patterns-established:
  - "A close record whose figures are parsed and compared against the artifact they describe, with a non-vacuity leg on both a changed figure and a dropped one"
  - "A stale test precondition is fixed by planting the condition it used to borrow, never by relaxing the assertion or by adjusting the artifact that exposed it"

requirements-completed: [RECON-01, RECON-02, RECON-03, RECON-04]

coverage:
  - id: D1
    description: "All 125 generated-output rows are judged -- 57 onboarding, 58 wave2d, 7 archive-assessment, 3 external-review -- each with its own classified-artifact citation, charter clause, relation and authority declaration; 7 individually authored and 118 from four per-subdirectory templates with the row path substituted"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation -- EXIT=0"
        status: pass
      - kind: integration
        ref: "Task 1 one-liner printing ROWS 125 JUDGED 125 DIVERGENT 3 TOTAL_JUDGED 289 UNJUDGED 0 STATUS COMPLETE"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_judgement_cites_its_own_origin_blob"
        status: pass
    human_judgment: false
  - id: D2
    description: "Every one of the 289 population paths carries a judgement: judged_count 289, unjudged_paths empty, record_status COMPLETE, proven by a named test with a non-vacuity leg that fires when one judgement is removed"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_committed_record_is_complete_with_every_population_path_judged"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_completion_check_fires_on_a_removed_judgement"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_writer_refuses_a_complete_record_with_an_unjudged_row"
        status: pass
      - kind: integration
        ref: "Uncaught replay printing CLEAN: [] then four problems including UNJUDGED_PATH: .gitattributes"
        status: pass
    human_judgment: false
  - id: D3
    description: "final_state_counts covers only the five declared states and sums to 289; presence_class_counts still sums to 289; the record's counts equal a tally of its rows"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_final_state_count_is_a_declared_state_and_sums_to_the_population"
        status: pass
      - kind: integration
        ref: "final_state_counts reuse 0, adapt 41, reference-only 225, not-relevant 11, blocked-pending-authority 12, SUM 289"
        status: pass
    human_judgment: false
  - id: D4
    description: "The phase's evidence is recorded in 20-CLOSE-MEASUREMENTS.md sections A-H, with section A machine-compared against the committed record so a retyped figure cannot stand"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_close_measurements_section_a_matches_the_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_close_measurements_check_fires_on_a_retyped_figure"
        status: pass
    human_judgment: false
  - id: D5
    description: "RECON-01 through RECON-04 each map to named checks that exist in the tree and passed, listed in section G with their test ids"
    requirement: "RECON-02"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py -- 304 passed in 626.69s"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py -- 1133 passed in 1367.03s"
        status: pass
    human_judgment: false
  - id: D6
    description: "No protected file was touched: the three TRACKED_DIFF generated files are unmodified by this plan, no DEMO-0 artifact changed, and origin/main is unmoved"
    requirement: "RECON-04"
    verification:
      - kind: integration
        ref: "git diff --quiet over the two named priority2_remaining files returning SAME_AS_BEFORE=1, the same value measured before Task 1"
        status: pass
      - kind: integration
        ref: "git diff --name-only over the plan's commit range returning 0 paths under generated/"
        status: pass
      - kind: integration
        ref: "git status --porcelain -- generated/demo docs/demo returning 0 lines; refs/remotes/origin/main still ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
        status: pass
    human_judgment: false
  - id: D7
    description: "Whether charter_relation is pointed the right way on this wave's 66 fails and 59 serves rows -- above all whether a generated record's adoptable shape makes it serves, as the onboarding and external-review templates hold, while a Wave 2D or AR3F run output is fails"
    verification: []
    human_judgment: true
    rationale: "The dispatch was explicit that the fails/serves reading is a charter-semantics judgement no test settles, that waves 6 and 8 used fails narrowly, that wave 7 widened it once and wave 9 used J4's own stated text, and that the choice must be deliberate and recorded rather than copied or silently diverged from. The reading taken here splits the generated population on whether the artifact carries a claim anchored to authority held elsewhere: where it does, fails; where its whole contribution is a record shape that carries no such claim, serves. Whether that split is the right one -- and in particular whether a run output can ever serve a clause -- is for the developer at Phase 21's blocking contracts gate. The orchestrator did not rule on it and this plan does not."
  - id: D8
    description: "Whether 118 templated rationales are an adequate judgement of 118 artifacts, and whether the one not-relevant row is the only one"
    verification: []
    human_judgment: true
    rationale: "J8 permits a group-level template for a bulk group and the plan permitted up to 120 templated rows, so the form is sanctioned. The substance is not testable: every check this plan ships constrains form and evidence -- that a citation resolves, that a divergent rationale quotes something its blob carries, that no collision rationale describes the working tree, that no rationale claims a review. None can say whether the four templates named the right deciding fact for all 118 rows they cover, and a reviewer may reasonably hold that some wave2d certifications are not-relevant rather than reference-only, or that the 17 onboarding markdown narratives differ enough from the 40 onboarding JSON records to deserve separate readings. Wave 9 declined every template it was offered and said why; this wave used four and says why. D20-07 makes the technical state judged, not derived, and judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER."

duration: ~1h 15m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 10: Judging the Generated Outputs and Closing the Record

**The last 125 rows judged from origin's committed blobs, taking the reconciliation to 289 of 289 and `record_status` COMPLETE under a named test whose non-vacuity leg reports a silently dropped path by name -- with the phase's evidence written into a close record whose section A is parsed and compared against the artifact it describes, so a retyped figure is a red test rather than a reader's problem.**

## Performance

- **Duration:** ~1h 15m. **An estimate, not an instrumented measurement** -- no start timestamp was captured. The measured components are the six test runs: 206.47 + 220.32 + 31.96 + 206.76 + 626.69 + 1367.03 = 2659.23s (44m 19s), plus the structural survey of the 125 origin blobs.
- **Tasks:** 2 of 2
- **Files created:** 2 - **modified:** 4
- **Longest single step:** the DEMO-0 regression set, 1367.03s (22:47), 1133 tests
- **New tests:** 6 test functions plus three test-local helpers; the `demo1a` set went from 298 to 304 cases

## Accomplishments

- **The record is complete, and completion is pinned by a check that recomputes nothing.** `completion_problems` reads the committed record's rows and compares each root count against them; it never calls `build_record`. That matters because a check that re-ran the derivation would agree with itself and prove only that the builder is deterministic. Replayed uncaught: the clean record reports `[]`, and a record that drops one judgement while still calling itself COMPLETE reports `UNJUDGED_PATH: .gitattributes` together with each of the three counts that drop falsifies.
- **A stale precondition was found by prediction rather than by surprise, and fixed as a selector.** Before running anything, the committed `tests/test_demo1a_reconciliation_schema.py::test_a_complete_record_with_unjudged_paths_is_rejected` was read and identified as depending on the record being incomplete: it asserted `record["unjudged_paths"]` was non-empty, then set the status to COMPLETE to create the contradiction. Task 1 emptied `unjudged_paths`, so that precondition expired. The test now plants the unjudged path against the committed COMPLETE status, exercising the same schema conditional whatever the judged count is. **The judgement that exposed it was not touched.**
- **The collision trap this wave owned held.** The `generated-output` group carries the population's largest block of same-path files -- 21 `UNTRACKED_SAME` plus the 3 `TRACKED_DIFF` -- so wave 9's phrasing check binds hardest here. All 125 rows were assembled by a generator that swept for the five refused phrases and checked every backticked token on a divergent row against its own origin blob **before writing**, so a defect was a non-zero exit rather than a red test later. The three `TRACKED_DIFF` origin blobs are 126, 167 and 276 bytes; each was read through `cat-file` at `ee9aa25545` and never from the path on disk, which in this working tree holds different bytes.
- **Seven rows were authored individually where the plan named five.** The plan's five are the three residue reports, the capability inventory and the gap matrix. The two `TRACKED_SAME` rows were added because the plan separately requires them to state that a byte-identical file is tracked at their path without asserting provenance (J9) -- a sentence no per-subdirectory template could carry without asserting it falsely of the other 116 rows.
- **The three residue reports were judged apart, on what each publishes.** Read alone they look like one artifact in three files, all reading `"status": "PASS"` with a zero. The difference is that the backlog states `implemented_priority2_control_count` 21 beside `remaining_control_count` 0, and the summary states the whole derivation, while the family plan gives only an empty list beside a zero count. A report of nothing outstanding that does not name what it counted cannot be distinguished from an unrun one -- so two are `reference-only` and one is `not-relevant`, the only `not-relevant` row in the group.
- **Every requirement now maps to checks that exist and passed.** Section G lists RECON-01 through RECON-04 against named test ids, and both long runs behind it are green: the full `demo1a` glob at 304 passed, and the DEMO-0 set at 1133 passed.

## Template-rationale disclosure

**118 of 125 rows used a group-level template with the row's own path substituted (J8); 7 were authored individually.** All 125 rationales are unique -- substitution of the path makes each distinct -- with a minimum length of **798** characters. Across the whole record: 289 judged, 289 unique, minimum 474.

| Template | Rows | Technical | Clause / relation | J5 | The deciding fact it states |
|---|---|---|---|---|---|
| `T-onboarding` | 55 | reference-only | assessment-package / serves | no | The records publish `known_limitations` and `negative_invariants` on the same artifact as the status claim, so a completion is stated together with what it does not establish |
| `T-wave2d` | 53 | reference-only | acceptance-traceability / **fails** | yes | Pins what it asserts by digest -- a registry sha256, a verification sha256, a batch id -- but is anchored to a candidate registry version: J4's third named case, a Wave 2D run output |
| `T-archive` | 7 | reference-only | acceptance-traceability / **fails** | yes | The publication is checked twice, for membership by an allowlist and for content by a separate audit that records its own failures; but it was made under AR3F authority never issued here |
| `T-external` | 3 | reference-only | acceptance-traceability / serves | yes | Publishes a `negative_invariants` list stating what the publication does not establish, beside the digests it covers -- the shape is adoptable without the content |

## The J11 record -- the 7 individually authored rows

`final` is derived, never typed. No generated row's technical state is `reuse` or `adapt`, so the authority precedence never fires in this group: all 69 J5-true rows keep their technical state (D20-05).

| Path | Presence | Technical | Final | Clause / relation | J5 | The fact that decided it |
|---|---|---|---|---|---|---|
| `generated/onboarding/new_repository_onboarding_capability_inventory.json` | ABSENT | reference-only | reference-only | supported-control-profile / **fails** | yes | The source of the 46/34 figures already recorded non-authoritatively in `capability_figures`; its row cites that premise rather than restating them. Every capability carries an `existing` and a `gap` column in the same object, so a partial claim ships with its reason |
| `generated/onboarding/new_repository_onboarding_gap_matrix.json` | ABSENT | reference-only | reference-only | classification-and-applicability / **fails** | yes | Records verbatim `GOVERNANCE_BLOCKED` / `LARGE` / `New-target effective applicability` -- origin's own statement that the capability at the centre of the clause is blocked on governance. Its four-value vocabulary keeps a governance block distinct from an absence |
| `generated/wave2d/.../priority2_remaining_family_plan.json` | TRACKED_DIFF | **not-relevant** | not-relevant | assessment-package / **fails** | yes | 126 bytes: `remaining_family_count` 0 and an empty `families` list. Unlike its two siblings it does not publish the population its zero was measured against, so even that one transferable idea is missing |
| `generated/wave2d/.../priority2_remaining_implementation_backlog.json` | TRACKED_DIFF | reference-only | reference-only | acceptance-traceability / **fails** | yes | 167 bytes, but `implemented_priority2_control_count` 21 sits beside `remaining_control_count` 0, so the zero is published with what it was measured against |
| `generated/wave2d/.../priority2_remaining_summary.json` | TRACKED_DIFF | reference-only | reference-only | acceptance-traceability / **fails** | yes | The only one of the three stating the whole derivation: 21, 21 and 0 together, with `family_counts` empty and `first_family` null, so the headline zero is recomputable from the artifact that publishes it |
| `generated/wave2d/.../dependency-supply-chain-verification/verification_manifest.json` | TRACKED_SAME | reference-only | reference-only | fail-closed-handling / serves | **no** | Keeps five state fields apart per target -- execution, evaluation, evidence, result and promotion -- so a FAIL is never confused with insufficient evidence or a blocked target, and `NOT_PROMOTED` is written rather than inferred. Records no authority dependency because every field is a measurement, not a claim resting on a registry |
| `generated/wave2d/.../dependency_supply_chain_registry_v1_5_certification.json` | TRACKED_SAME | reference-only | reference-only | acceptance-traceability / **fails** | yes | Pins both sides by digest, `registry_sha256` and `verification_sha256`, which makes it replayable; but its own `registry_state` reads `CANDIDATE_FROZEN`, so the certification is of a candidate |

Both `TRACKED_SAME` rows state that a byte-identical file is tracked at their path and assert nothing about how it came to be tracked (J9, D20-08).

**Group distribution.** Technical: `reference-only` 124, `not-relevant` 1, `adapt` 0, `reuse` 0. Final: identical. Relation: `fails` 66, `serves` 59, `excluded-by` 0. J5 true on 69 of 125. Clauses: `acceptance-traceability` 66, `assessment-package` 56, and one each of `supported-control-profile`, `classification-and-applicability` and `fail-closed-handling`. Citations added: 254.

**`excluded-by` was considered and not used.** Wave 9 established the one precedent, on an artifact whose whole purpose is evidence promotion. No generated record's purpose is one of the five charter exclusions: these are records *of* work, and the work they record is evaluator expansion, onboarding implementation and publication -- none of which the charter excludes. The nearest candidates, the AR3F and external-review publication records, publish a certification rather than promote evidence, so they take `fails` against the traceability clause instead. Reaching for `excluded-by` here on the ground that a run output is "not what DEMO-1 does" would widen the enum from a charter exclusion into a general rejection, which is not the ground wave 9 used.

## Task Commits

1. **Task 1: the 125 generated outputs judged; record COMPLETE** - `aa1784ce47` (feat)
2. **Task 2 RED: the completion pin and the close-record parse check, observed failing** - `1658e5981d` (test)
3. **Task 2 GREEN: the close measurements written** - `5be5ec90c7` (feat)

`commits: 3` is **measured, not narrated**: `git rev-list --count 1868a9019a..HEAD`, against the base written to disk before the first commit. The commit carrying this SUMMARY is the fourth.

`actuals.tokens: 179377` is `chars/4` over the added lines of `git diff 1868a9019a..HEAD`. The plan estimated 95,000, so this is **1.9x the estimate**. The number is recorded as measured rather than rounded toward the estimate: the bulk of it is the regenerated 819KB record and 310KB markdown, which any wave adding judgements rewrites in full, and an estimate scoped to authored content rather than to realized diff would predict this wave badly every time.

## Files Created/Modified

- `docs/demo1a/judgements/generated-output.json` (252,448 bytes, CR 0) - slice `generated-output`, 125 judgements, sorted by path
- `.planning/phases/.../20-CLOSE-MEASUREMENTS.md` (19,730 bytes, CR 0) - sections A-H
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (819,249 bytes, CR 0) - `judged_count` 164 -> 289, `record_status` COMPLETE
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` (309,724 bytes, CR 0) - regenerated by the same command
- `tests/test_demo1a_reconciliation.py` (83,897 bytes, CR 0) - `CLOSE_MEASUREMENTS_PATH`, `SECTION_A_KEYS`, `completion_problems`, `_unjudge_one_row`, `close_measurements_section_a`, `section_a_problems` and the six named tests
- `tests/test_demo1a_reconciliation_schema.py` (11,208 bytes, CR 0) - the selector fix described in deviation 1

## Decisions Made

- **The completion check deliberately does not re-derive anything.** It could have been written as "build the record again and compare", which is what `test_the_committed_record_equals_a_fresh_build` already does. Instead it tallies the committed rows and compares them with the committed root fields, so it catches a record whose counts and rows disagree even when the builder would produce the same disagreement.
- **The non-vacuity leg asserts the exact problem set, not merely that problems exist.** Removing one judgement falsifies `judged_count`, `unjudged_paths` and `final_state_counts` as well as leaving the path unjudged, and the test names all four. A leg asserting only "non-empty" would still pass if the helper degraded to reporting one generic error.
- **`_unjudge_one_row` takes the first row, and asserts first that every row is judged.** Taking a row by position is what waves 6 and 9 both had to repair. It is safe here only because the completion pin makes "is judged" universal, so position carries no property -- and the helper asserts that universality rather than assuming it, so the moment it stops being true the helper fails instead of silently selecting on an accident.
- **Section A is written in the `key: value` form its test parses, generated from the record rather than typed.** The nine lines were emitted by a `-c` one-liner reading the record's own root fields.
- **The four templates were checked against the alternative before being used.** Wave 9 declined every template it was offered because two near-identical scripts differed by exactly the fact that decided them. The same question was asked here per subdirectory: the wave2d outputs differ in family, version and control counts but not in what decides them -- each is a run output anchored to a candidate registry -- so a template states the deciding fact honestly. Where a row carried a claim of its own, it was pulled out and authored, which is how the count reached seven rather than five.

## Deviations from Plan

### 1. [Rule 3 - Blocking] A committed test's precondition expired the moment the record completed, and was fixed as a selector

- **Found during:** Task 1, predicted before the verify run and confirmed by it.
- **Issue:** `tests/test_demo1a_reconciliation_schema.py::test_a_complete_record_with_unjudged_paths_is_rejected` asserted `record["unjudged_paths"]` was non-empty and then set `record_status` to `COMPLETE` to build the contradiction it tests. Task 1 emptied `unjudged_paths`, so the assertion failed: `AssertionError: the committed record has no unjudged paths left to mutate`. Task 1's verify run reported **1 failed, 104 passed in 206.47s**.
- **Why this is a selector fault and not a defect in the record:** the precondition was a property of how far judging had got -- the phase's timetable -- rather than of the schema conditional under test. Standing condition 2 names exactly this class and directs that a selector be fixed and never the judgement that exposed it.
- **Fix:** the test now asserts the committed status is `COMPLETE` and `unjudged_paths` is empty, then **plants** the unjudged path itself. It exercises the identical schema conditional (`record_status` `COMPLETE` implies `unjudged_paths` `maxItems` 0) at any judged count, so no later wave can arm or disarm it.
- **This threat register's own T-20-91 names that test as an enforcing check**, so leaving it red would have left a `mitigate` row with no working control -- the precise failure CLAUDE.md § Threat models exists to prevent.
- **Files modified:** `tests/test_demo1a_reconciliation_schema.py` -- **outside this plan's `files_modified`.** Recorded here as a deliberate, disclosed departure from standing condition 5. Plan 20-06 made the same kind of departure for the same kind of reason and disclosed it identically. Nothing else in that file was touched; the diff removes no assertion and adds no `skip` or `xfail`.
- **Verification:** `25 passed in 3.25s` for that file alone; `105 passed in 220.32s` for Task 1's full verify set; `ruff check` clean; CR 0.
- **Committed in:** `aa1784ce47`, together with the judgements that exposed it -- they must land together, because the new test fails against the old record and the old test fails against the new one.

### 2. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses its `output` field as `node --test` TAP, which the runner here never emits, so a valid pytest RED returns `INVALID_RED`. Plans 20-01 through 20-09 each recorded hitting this, and the dispatch for this plan directed the same treatment. **Its verdict for plan 20-10 is therefore not recorded, because the gate was not run -- not because it passed.** No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is quoted verbatim below.

### 3. [Disclosure] Four of Task 2's six tests were green at RED, because Task 1 is their GREEN

`tdd.md` requires an unexpected green in the RED phase to be investigated rather than waved through. The investigation's answer is stated plainly: `test_the_committed_record_is_complete_with_every_population_path_judged`, `test_the_completion_check_fires_on_a_removed_judgement`, `test_every_final_state_count_is_a_declared_state_and_sums_to_the_population` and `test_the_writer_refuses_a_complete_record_with_an_unjudged_row` assert properties of the record that **Task 1 had already established**, so their GREEN is Task 1's commit and there was no state in which they could have failed for the planned reason. The two tests covering the artifact **this task creates** did fail, on their own assertions, and they are quoted below. No inert helper was planted to manufacture a redder RED: waves 7, 8 and 9 each used that device where a detector was the deliverable, and here the deliverable is a document, whose absence is itself the honest failing condition.

### 4. [Disclosure] Task 2 is split RED/GREEN, so its commits union to its planned file set

The dispatch requires RED then GREEN for a `tdd="true"` task, while the task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its two planned files, which assumes one commit per task. Plans 20-02 through 20-09 met the same tension the same way.

| Task | Planned files | Union of its commits | Result |
|---|---|---|---|
| 1 | 3 | 4 (the fourth is deviation 1) | 3 planned + 1 disclosed |
| 2 | 2 | 2 (1 in RED, 1 in GREEN) | exact |

`git diff --name-only 1868a9019a..HEAD` lists exactly six paths: the plan's five, plus the one named in deviation 1.

### 5. [Disclosure] Two rows beyond the plan's five were authored individually

The plan names five individually authored rows and permits "up to 120" templated. It separately requires the two `TRACKED_SAME` rows to state that a byte-identical copy is tracked without asserting provenance (J9). No per-subdirectory template can carry that sentence without asserting it falsely of the 116 rows that are not `TRACKED_SAME`, so those two were authored individually: 7 authored, 118 templated. Both numbers sit inside the plan's own allowance.

### 6. [Disclosure] `20-RED-OBSERVATIONS.md` was deliberately not touched

Plans 20-02 through 20-05 appended their RED observations to that file, but it is **not** in this plan's `files_modified`, and the dispatch directed that waves 6 through 9's treatment be repeated: record the evidence in the SUMMARY instead. A deliberate orchestrator decision, not an oversight.

### 7. [Deliberate non-execution] No tracking helper was called and no phase-tracking file was touched

Hard constraint 8 and the plan's overrides forbid any `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper, any `.planning/STATE.md` edit, and any REQUIREMENTS.md checkbox. `git diff --name-only 1868a9019a..HEAD -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` returns **0** paths. `requirements-completed: [RECON-01, RECON-02, RECON-03, RECON-04]` above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean those four checkboxes should be ticked. Phase tracking is the orchestrator's, by hand, at phase close.

`.planning/WINDOWS.md` was deliberately left alone: this plan produced no stub, no skipped test and no unrun `<verify>`. The mutation ledger was likewise untouched.

---

**Total deviations:** 0 bugs, 1 blocking fix (Rule 3), 5 disclosures, 1 deliberate non-execution under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no judgement was retuned to satisfy a test; no detector, allowlist, killer or mutation-ledger row was weakened, removed or reworded; no governing record, DEMO-0 artifact, protected tracked file or untracked twin was written to; `origin/main` was never addressed by ref name in any read.

## Known Stubs

None. A scan of all six created or modified files for `TODO`, `FIXME`, `NotImplemented`, `placeholder`, `XXX` and `HACK` returned nothing, and neither edited test file carries a `skip` or `xfail`. Every symbol in the plan's artifact table exists and is exercised by a named test. No inert helper was committed at any point in this plan.

Every `mitigate` row in the plan's threat register names a check that exists and ran:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-90 | `::test_the_committed_record_is_complete_with_every_population_path_judged` with non-vacuity `::test_the_completion_check_fires_on_a_removed_judgement`, both observed (the second replayed uncaught, output quoted in close measurements section A); plus `::test_the_population_is_the_pinned_net_diff`, green in the full set |
| T-20-91 | `::test_the_writer_refuses_a_complete_record_with_an_unjudged_row` and `tests/test_demo1a_reconciliation_schema.py::test_a_complete_record_with_unjudged_paths_is_rejected` -- the latter repaired by deviation 1 so that it still fires |
| T-20-92 | `::test_every_final_state_count_is_a_declared_state_and_sums_to_the_population` and the writer's `_semantic_contradictions` count checks, exercised by the CLI in Task 1's verify (`EXIT=0` twice) |
| T-20-93 | `::test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob` and `::test_the_identifier_check_requires_an_origin_identifier_on_divergent_rows`, green over the three TRACKED_DIFF rows; plus Task 1's verify one-liner requiring `DIVERGENT 3`, and a pre-write sweep in the generator |
| T-20-94 | Task 1's acceptance `git diff --quiet` over the two named priority2_remaining files printing `SAME_AS_BEFORE=1`, the same value measured before the task began; `git diff --name-only` over the plan's range returning 0 paths under `generated/`; porcelain 265/258 at close |
| T-20-95 | The template-to-rows disclosure above, naming all four templates with their row counts and the seven authored rows; `::test_every_named_group_rationale_is_individual` keeps every named-group row outside the template allowance and is green |
| T-20-96 | `::test_the_close_measurements_section_a_matches_the_record` with non-vacuity `::test_the_close_measurements_check_fires_on_a_retyped_figure`, both observed failing before the file existed; section E pastes each run's own summary line |
| T-20-97 | `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, run in Task 2's verify set over the close measurements, in the full set, and again against this SUMMARY before it was committed |
| T-20-98 | Section F, the porcelain comparison at every stage, and `git show --name-status --format= HEAD` listing exactly each commit's files |

## Threat Flags

None. This plan adds no network endpoint, no auth path and no new trust boundary. It ships no new shipped-module source at all -- the only `.py` files touched are test files -- so no `src/hayes_verify/demo1a_*` module was created and the Phase 15 discovery-token hazard could not fire. The DEMO-0 set was run anyway and is green at 1133 passed.

## Verification

| Check | Result |
|---|---|
| Task 1 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 1 one-liner | `ROWS 125 JUDGED 125 DIVERGENT 3 TOTAL_JUDGED 289 UNJUDGED 0 STATUS COMPLETE`, `EXIT=0` |
| Task 1 verify set, first run | **1 failed, 104 passed in 206.47s** -- the stale precondition of deviation 1 |
| Task 1 verify set, after the selector fix | **105 passed in 220.32s**, 0 FAILED/ERROR, `&&`-joined to its commit |
| Task 2 RED, observed uncaught | **2 failed, 6 passed, 70 deselected in 31.96s** -- both failures on the absent close record |
| Task 2 verify set (3 files, incl. phase governance over the edited close record) | **109 passed in 206.76s**, 0 FAILED/ERROR |
| **Full `tests/test_demo1a_*.py`, by glob** | **304 passed in 626.69s (0:10:26)**, 0 FAILED/ERROR, no "no tests ran" -- the authoritative gate |
| Glob expansion, captured before the run | 10 files, including `test_demo1a_reconciliation_mutation_kills.py`, which is in neither task's verify list |
| **DEMO-0 set + portfolio claim gate** | **1133 passed in 1367.03s (0:22:47)**, 0 FAILED/ERROR |
| Completion check replayed uncaught | `CLEAN: []`; mutant reports `UNJUDGED_PATH: .gitattributes` plus three named count mismatches |
| Section A parse replayed uncaught | 9 keys parsed, `PROBLEMS []`; retyped leg `['SECTION_A_DIFFERS: judged_count']`; dropped leg `['SECTION_A_MISSING: record_status']` |
| Rationale individuality | `ALL_JUDGED 289 ALL_UNIQUE 289 MIN_LEN 474`; this plan's 125 unique with a minimum of 798 characters |
| Citations added by this plan | 254 across 125 rows; all resolve (`::test_every_citation_resolves_to_its_recorded_blob`) |
| `ruff check` on both edited test files | clean, `RUFF_EXIT=0`, at every staging |
| Line-length regression gate | **8 passed** at every staging, each `&&`-joined to its commit so no commit could run on a red gate |
| Record / markdown / slice / close record / both test files, CR bytes | 0 / 0 / 0 / 0 / 0 / 0 |
| Bare-interpreter sweep over the close record | `NO_BARE_PYTHON` |
| `judgement_review_state` | `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` - unchanged |
| Final state counts | `reuse 0, adapt 41, reference-only 225, not-relevant 11, blocked-pending-authority 12`; sum **289**; 289 judged + 0 unjudged |
| Phase-tracking files | `.planning/STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` all unchanged (0 paths in range) |
| Protected generated files | 0 paths under `generated/` in the plan's commit range; `SAME_AS_BEFORE=1`, unchanged from before Task 1 |
| `git status --porcelain -- generated/demo docs/demo` | **0 lines** - no DEMO-0 artifact touched |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked at start, mid-plan and at close |
| `git status --porcelain` at close | **265 lines / 258 untracked** - identical to the session baseline |

No pass or fail was judged from a piped exit code: every verdict above was read from the runner's own final summary line in a file captured outside this repository. Only one test process ran at a time. No `git clean`, `reset`, `stash`, `checkout --`, `restore`, `switch` or `--amend` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every origin blob was read as `ee9aa25545:<path>` through `cat-file`; no working-tree file at a population path was opened.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | - | `aa1784ce47` `feat(20-10)` | not a `tdd="true"` task; judgements verified by the CLI's refusals and the Task 1 one-liner |
| 2 | RED | `1658e5981d` `test(20-10)` | present - **2 failed, 6 passed, 70 deselected in 31.96s**; see deviation 3 for why four were green |
| 2 | GREEN | `5be5ec90c7` `feat(20-10)` | present - verify set **109 passed**; full glob **304 passed** |
| 2 | REFACTOR | - | not needed; no cleanup pass left the suite red |

`check tdd-red-evidence` was not run for this plan; see deviation 2 for why, and for what is recorded in its place. The RED was verified the way the reference actually requires: the **target** tests failed, on assertions for the planned behaviour.

### RED evidence, verbatim

Both failures are the two tests covering the artifact this task creates, each failing on its own assertion that the artifact is absent:

```
>       assert CLOSE_MEASUREMENTS_PATH.is_file(), (
            f"the close measurements are absent at {CLOSE_MEASUREMENTS_PATH}"
        )
E       AssertionError: the close measurements are absent at C:\temp\standars\hayes-verify\.planning\phases\20-read-only-reconciliation-of-origin-main\20-CLOSE-MEASUREMENTS.md
E       assert False
E        +  where False = is_file()
E        +    where is_file = WindowsPath('C:/temp/standars/hayes-verify/.planning/phases/20-read-only-reconciliation-of-origin-main/20-CLOSE-MEASUREMENTS.md').is_file
```

```
FAILED tests/test_demo1a_reconciliation.py::test_the_close_measurements_section_a_matches_the_record
FAILED tests/test_demo1a_reconciliation.py::test_the_close_measurements_check_fires_on_a_retyped_figure
```

Summary line: `2 failed, 6 passed, 70 deselected in 31.96s`.

## Issues Encountered

- **The stale schema precondition was the one real problem, and it was caught by reading before running.** Standing condition 2 warned that adding 125 judgements moves which row sorts first and directed an audit of row selectors before the verify run. The audit found something adjacent but worse: not a positional selector, but a precondition that depended on the record being *incomplete*. It was predicted, then confirmed by the run, then fixed as a selector. Had it been found only after the commit, the temptation would have been to relax the assertion; found first, the right fix was obvious.
- **Four of six Task 2 tests could not be made to fail honestly**, because Task 1 had already made the record complete. Rather than plant an inert helper to manufacture a redder RED, deviation 3 records the fact plainly. This is the first plan in the phase whose RED is weaker than its predecessors' by construction rather than by accident.
- **The DEMO-0 set took 1367.03s (22:47), far above the ~10 minutes budgeted.** It was backgrounded, so the 600s watchdog was never at risk; a foreground run would have been killed twice over. The full `demo1a` glob took 626.69s, itself over the watchdog threshold. Both confirm that backgrounding every run over a minute is not a precaution here but a requirement.
- **`actuals.tokens` came in at 1.9x the estimate**, and is recorded as measured. The dominant term is the regenerated record and markdown, ~1.1MB rewritten in full by any wave that adds a judgement. An estimate scoped to authored content would mispredict every judging wave in the same direction.
- **The hardest judgement in this wave was whether a run output can ever `serve` a clause.** The four templates split on it, and the split is recorded as D7 rather than presented as settled, because it is charter semantics and no test reaches it.

## Next Phase Readiness

**Plan 20-10 was the phase's final plan.** The reconciliation record is complete: 289 of 289 population paths judged, `record_status` COMPLETE, `unjudged_paths` empty, and every requirement mapped in close measurements section G to named checks that exist and passed.

What Phase 21 receives, and the conditions on it:

- **All 289 judgements are agent-authored and none has been reviewed.** `judgement_review_state` reads `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` and is a schema `const`. `record_status: COMPLETE` says only that judging finished. The developer reviews these findings at Phase 21's blocking contracts gate, which is never auto-approvable and is never satisfied by agent-authored text.
- **Two items are explicitly for that gate**, carried as D7 and D8 above: whether `charter_relation` is pointed the right way across this wave's 66 `fails` and 59 `serves` rows, and whether 118 templated rationales adequately judge 118 artifacts. Wave 9 carried two equivalent items; they remain open.
- **`reuse` is 0 across the entire record.** Phase 22 adopts through the D20-12 manifest at `demo1a_` paths; on today's record there is nothing classified `reuse` for it to adopt byte-for-byte, and 41 rows are `adapt` with 12 more `blocked-pending-authority`.
- **The phase's living pins measure the live working tree.** The presence-class counts, the population, and the fresh-build and fresh-render equalities go red if unrelated Wave 2D work edits any of the 48 untracked twins. That red is correct and calls for a dated supersession record, never a silent re-pin -- the same rule as D20-13's ref pin.
- **Phase tracking was not performed by this plan and is outstanding.** `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched across all ten plans, and the RECON-01..04 checkboxes are unticked. That work is the orchestrator's, by hand, at phase close.

## Self-Check: PASSED

- Both created files exist on disk; all four modified files are tracked and committed.
- All three commit hashes resolve in `git log`, and `git rev-list --count 1868a9019a..HEAD` reports **3** -- the same number recorded in `actuals.commits`, measured from the base written to disk before the first commit.
- The full `demo1a` set reports **304 passed, 0 failed**, and the DEMO-0 set **1133 passed, 0 failed**, both read from the runner's own summary line in files outside this repository; the glob expansion was captured alongside and contains all 10 `test_demo1a_*.py` files.
- `judged_count` reads **289**, `unjudged_paths` is empty and `record_status` is `COMPLETE` -- exactly the pre-registered final rung (164 + 125).
- The Task 1 gate hit its pre-registered values exactly: `ROWS 125 JUDGED 125 DIVERGENT 3 TOTAL_JUDGED 289 UNJUDGED 0 STATUS COMPLETE`.
- 289 judged rationales, 289 unique; this plan's 125 are unique with a minimum length of 798 characters.
- `final_state_counts` covers only the five declared states and sums to **289**.
- `git status --porcelain` is **265 lines / 258 untracked**, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `git status --porcelain -- generated/demo docs/demo` is **0 lines**, and 0 paths under `generated/` appear in the plan's commit range.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every command spelled in this document uses the bound interpreter at `./.venv/Scripts/python.exe`, swept before this file was committed.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
