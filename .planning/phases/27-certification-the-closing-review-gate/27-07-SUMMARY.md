---
phase: 27-certification-the-closing-review-gate
plan: 07
subsystem: governance

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-05/06)
    provides: "docs/demo1a/DEMO_1A_CERTIFICATION.json (the certifying commit
      f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc) and docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json
      (3 failed, 3980 passed, 1 skipped), which this plan's checks read and never edit"
provides:
  - ".planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md: the
    unruled skeleton for the DEMO-1B closing review gate -- 13 items (12 pinned plus
    UNFIXED-DI-25-03b, derived from the certification's sole UNFIXED_WITHIN_RULES close-run
    failure), every item NOT YET ASKED / NOT YET RULED, no ruling text anywhere"
  - "tests/test_demo1a_certification_gate_record.py: 19 tests plus the item-set and derivation
    pure helpers (unfixed_item_ids, all_item_ids, item_header, item_title, derive_dispositions,
    _measurement_problems) that 27-08 and 27-09 read and the orchestrator's own checkpoint
    question-asking and ruling-derivation steps are built on"
affects: [27-08, 27-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A checkpoint-record item set is derived from the certification's own close_run_failures
      (unfixed_item_ids), never a count typed into a plan or a skeleton -- the same discipline
      27-05's disposition derivation already used for the debt register"
    - "Two in-memory-only synthetic-record builders (_synthetic_record, _synthetic_item_section),
      beyond the plan's own named function list, so that the shape-check and INCOMPLETE-marking
      tests hold before the skeleton exists and after, without ever reading or writing the
      committed record for those legs"
    - "A mechanical disposition derivation (derive_dispositions) that checks 'unruled' first, before
      any item-specific rule, so no later branch can ever misread an unruled item as ruled"

key-files:
  created:
    - tests/test_demo1a_certification_gate_record.py
    - .planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md
  modified:
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "The skeleton's grammar deliberately does not include Phase 23's post-ruling 'Options offered,
    in order' listing of real labels: per this plan's own Task 1 action, an unruled item's
    'Options offered, in order' line reads NOT YET ASKED, matching 'Question as asked'. The real
    option labels live only in the constants this module pins and in 27-08's packet, never
    duplicated into the unruled skeleton."
  - "Tests 5, 6 and 11 (each marked 'In memory' by the plan's own behavior block) were built to
    never call _read_record() at all, via two new in-memory synthetic-record builders. This is
    what let them pass identically before Task 1's GREEN edit and after -- the plan's own RED
    expectation (6 failed, 6 passed, with 5/6/8/9/10/11 among the passing six) required it."
  - "Test 10's reachable_from argument was changed from the plan's own literal 'HEAD' string to
    reader.resolve_head_commit(repository_root=REPO_ROOT)'s 40-hex return value: demo1a_git_reader
    rejects any object name that is not 40 lowercase hex characters, so the literal 'HEAD' raises
    MalformedObjectNameError. No profile-count assertion changed."

requirements-completed: [CERTIFY-02, CERTIFY-03]

# Metrics
duration: ~50min
completed: 2026-09-25
---

# Phase 27 Plan 07: The Unruled DEMO-1B Checkpoint Skeleton and Measurement Consistency Summary

**A 13-item unruled skeleton record (`27-CHECKPOINT-DEMO1B-GATE.md`) for Phase 27's single
blocking checkpoint -- every item `NOT YET ASKED` / `NOT YET RULED`, the unfixed-failure item
derived from the certification's own `close_run_failures` rather than hard-coded -- plus 19
test-pinned checks (`tests/test_demo1a_certification_gate_record.py`) covering the skeleton's
shape, the mechanical disposition derivation, and CERTIFY-03's certifying-measurement record's
internal honesty.**

## Performance

- **Duration:** ~50 min
- **Started:** 2026-09-25 (HEAD `4729d17a96`, 27-06's own SUMMARY commit)
- **Completed:** 2026-09-25
- **Tasks:** 2 (Task 1: the skeleton and its shape/derivation checks; Task 2: the certifying
  measurement's consistency checks)
- **Files modified:** 3 (1 test file created across both tasks, 1 skeleton record created, 1
  ledger appended across both tasks)

## Accomplishments

- `tests/test_demo1a_certification_gate_record.py` (19 tests, all passing): the item set names
  every pinned item exactly once, in order, plus one `UNFIXED-<failure_id>` item per
  `UNFIXED_WITHIN_RULES` close-run failure (derived by `unfixed_item_ids`, never hard-coded --
  measured to be exactly `UNFIXED-DI-25-03b`, the certification's sole such failure); every item's
  ruling section is unruled or, in an in-memory variant only, correctly shaped; the Phase 21 parser
  (`ruling_record_problems`) reads every item as `RULING_SECTION_NOT_YET_RULED`; no option label
  carries a recommendation; every header is at most 12 characters; the PROFILE labels' counts (21 /
  17 / 15) equal the approved profile's own measured control counts (15 repository, 2 platform, 1
  each for the other four); the mechanical derivation (`derive_dispositions`) never reads an
  unruled item as anything but `NOT YET RULED`, and marks an adopted single-use authorization
  `INCOMPLETE` when the target tuple (TARGET/SHA/OWNER) is not named (D27-09); and the certifying
  measurement is checked for internal honesty -- every certifying-suite failure attributed, the
  v3.0 bar computed from the record's own counts, the (null) timeout rerun correctly absent, the
  fresh replay reproducing all three goldens with matching digests, and every test file modified
  since the phase start named with a non-empty statement.
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`: the
  committed skeleton, generated by a bound-interpreter scratch script that imported the test
  module's own `all_item_ids`/`item_title` so the item list is derived, never hand-typed a second
  time. 13 items, 8 header paragraphs (what the record is; written by an agent on purpose;
  orchestrator-only verbatim rulings; committed alone before any tracking write; partial ruling
  closes only what it covers with no stop rules; CERT separate from every DEMO-1B item; never
  auto-approvable; where the material lives), and a closing "Disposition derivation (orchestrator,
  mechanical)" section reading `NOT YET DERIVED`. Zero CR bytes; `grep -c "Option selected
  (verbatim)"` prints `0`: no ruling exists anywhere in the committed skeleton.
- The second verify command's mechanical check prints exactly
  `(True, ['RULING_SECTION_NOT_YET_RULED'], ['NOT YET RULED'])`: both the Phase 21 parser and this
  plan's own `derive_dispositions` agree that every one of the 13 items is unruled, with no
  disagreement in count or in the disposition vocabulary.

## Task Commits

Each task was committed atomically:

1. **Task 1: the unruled skeleton and its shape/parser/derivation checks (RED first)** -
   `6447215ef0` (test)
2. **Task 2: the certifying measurement's consistency checks** - `ccc282ffee` (test)

**SUMMARY commit:** committed separately, with an explicit path (this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and any `gsd-sdk`/`gsd-tools` state/roadmap/
requirements/phase helper call -- tracking is written by hand by the orchestrator).

## Files Created/Modified

- `tests/test_demo1a_certification_gate_record.py` - 19 tests, the item-set/grammar/derivation
  pure helpers (`unfixed_item_ids`, `all_item_ids`, `offered_options`, `item_header`, `item_title`,
  `_item_sections`, `ruled_selection`, `ruled_notes`, `_record_shape_problems`,
  `derive_dispositions`) and the certifying-measurement consistency helper
  (`_measurement_problems`, `_parse_summary_counts`, `_modified_test_paths`)
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` - the
  unruled DEMO-1B closing review gate checkpoint record
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - four
  appended sections (Task 1 RED, Task 1 GREEN, Task 2 RED, Task 2 GREEN), each with baselines,
  verbatim runner summary lines, and disclosed deviations

## Decisions Made

No developer ruling was needed or sought. This plan implements planner design decisions 1-3 from
`27-07-PLAN.md` itself (the pinned item table, headers, titles and option labels; the derived
unfixed-item construction; the mechanical disposition-derivation case table), all already
authorized by D27-01, D27-02, D27-03, D27-04, D27-05, D27-06, D27-07, D27-08, D27-09 and D27-10.
The checkpoint record's own items are **not** asked here -- this plan writes only the unruled
skeleton and its tests. Asking the questions and recording any developer ruling belongs to a later
plan in this phase (27-09), performed by the orchestrator alone, never by an executor.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Test 10's literal `reachable_from="HEAD"` does not resolve**
- **Found during:** Task 1 RED
- **Issue:** The plan's own read-first material names the call
  `gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from="HEAD")` verbatim. Run
  literally, `hayes_verify.demo1a_git_reader._require_object_name` raises
  `MalformedObjectNameError` on the string `"HEAD"` (it accepts only a 40-hex object id).
- **Fix:** Read the actual HEAD commit first via `reader.resolve_head_commit(repository_root=
  REPO_ROOT)` and passed that 40-hex value as `reachable_from`, matching every other test in this
  repository that calls a Phase 21/23 gate. No profile-count assertion changed.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `6447215ef0` (Task 1, folded into the GREEN edit before any test run)

**2. [Rule 3 - Blocking] Tests 5 and 6 originally read the absent committed record during RED**
- **Found during:** Task 1, drafting
- **Issue:** The plan's own behavior block marks tests 5, 6 and 11 "In memory," but a first draft
  of tests 5 and 6 called `_drop_item_section(_read_record(), ...)` and
  `_ruled_variant(_read_record(), ...)` respectively -- reading the committed record before
  building the in-memory variant, which would fail with `FileNotFoundError` during RED (the record
  does not exist yet) rather than passing as the plan's own pre-registered RED figure (`6 failed, 6
  passed`, naming 5/6/8/9/10/11 as the passing six) requires.
- **Fix:** Added two in-memory-only synthetic-record builders, `_synthetic_record` and
  `_synthetic_item_section` (beyond the plan's own named function list), and rewired tests 5 and 6
  to build their variants from `_synthetic_record(certification)` instead of `_read_record()`. Both
  tests now hold identically before the skeleton exists and after.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `6447215ef0` (Task 1, before the RED run)

**3. [Rule 3 - Blocking, H5] Five ruff findings in Task 2's additions**
- **Found during:** Task 2, pre-commit lint check
- **Issue:** `ruff check` reported three `E501` (an over-length comment, a default-argument
  function signature, a SHA-shape boolean expression), one `FURB188` (a slice-based prefix strip
  the linter prefers as `str.removeprefix`), and one `ISC004` (unparenthesised implicit string
  concatenation in a list literal).
- **Fix:** Reworded the comment across two lines, reflowed the function signature, used
  `removeprefix`, wrapped the two-literal provenance line in parentheses, and split the SHA-shape
  expression across an intermediate variable. No assertion or test behaviour changed; re-run
  confirmed `All checks passed!` and the full 39-test verify command unchanged.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `ccc282ffee` (Task 2, before the GREEN run)

### Deferred / Carried Forward

None beyond what 27-05/27-06 already carried (DI-25-03b, `UNFIXED_WITHIN_RULES`, unchanged; the two
v3.0-accepted D2 residuals). This plan introduces no new debt item.

## Known Stubs

None -- the skeleton's every `NOT YET ASKED` / `NOT YET RULED` field is the correct, honest state
of an unperformed checkpoint (CLAUDE.md Section Human checkpoints), not a stub. The packet path
`27-REVIEW-PACKET.md` the skeleton's "Presented in" lines cite does not exist yet: 27-08 writes it.
This is a forward pointer, matching 27-05's own `DEMO_1A_CERTIFYING_MEASUREMENT.json` forward
pointer precedent, not a stub blocking this plan's own goal.

## Threat Flags

None. This plan introduces no new network endpoint, auth path or file-access pattern; it writes one
new documentation artifact (the unruled skeleton, itself a `checkpoint:human-verify` gate record,
never auto-approvable) and one new test file. Every threat row in this plan's own `<threat_model>`
(T-27-43 through T-27-51) is `mitigate` or `accept`, each naming the specific test that enforces it
-- all nine are green in the 19-passed run above.

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_certification_gate_record.py`
- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`
- FOUND commit `6447215ef0` (Task 1)
- FOUND commit `ccc282ffee` (Task 2)
