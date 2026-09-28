---
phase: 29-live-contracts-schema-widening
plan: 03
subsystem: contracts
tags: [checkpoint, blocking-gate, review-packet, pytest, ast, jsonschema]

requires:
  - phase: 29-live-contracts-schema-widening
    provides: "29-01's demo1b_contracts.py, schemas/demo1b_live_target_contract.schema.json and
      its 59-collected test file; 29-02's schemas/demo1b_live_assessment_package.schema.json and
      its 33-collected test file; both RED-first ledger sections in 29-RED-OBSERVATIONS.md"
provides:
  - "tests/test_demo1b_review_gate_record.py: 19 test_checkpoint_* functions pinning the two
    contract-review items (LIVE_TARGET, LIVE_PACKAGE), their questions/options/descriptions, the
    record- and packet-shape checks, and an AST-derived constraint-table fidelity check tying the
    packet's tables to the phase's real demo1b test functions and real
    29-RED-OBSERVATIONS.md headings"
  - "29-REVIEW-PACKET.md: the agent-prepared review packet, one Constraint | Named test | RED
    evidence table per contract, citing all 31 LIVE_TARGET and all 20 LIVE_PACKAGE test functions"
  - "29-CHECKPOINT-CONTRACTS-GATE.md: the unruled skeleton record, both items NOT YET ASKED /
    NOT YET RULED, committed alone with the packet and its gate test as commit K"
affects: [29-04]

tech-stack:
  added: []
  patterns:
    - "The packet's own Constraint | Named test | RED evidence table is proven, not merely
      asserted: _constraint_table_problems walks the packet's table rows against an
      AST-derived (ast.parse, never regex) set of every top-level test_* function in the phase's
      demo1b test files, and against every whole '## ' heading actually present in
      29-RED-OBSERVATIONS.md -- a fabricated test name, a dropped test, a bad RED cite or an
      unparseable row is a named, positive-controlled problem, not a passing vacuity"
    - "Nine Phase 27 grammar helpers (_item_sections, _option_lines, _question_item_sections,
      _record_asked_question, _record_offered_options_line, _ruling_body_problems,
      _synthetic_ruling_body, ruled_selection, ruled_notes) imported unchanged from
      test_demo1a_certification_gate_record -- confirmed generic over ITEM_IDS before import, per
      this plan's own read_first instruction; nothing had to be re-implemented locally"
    - "WR-07 and R2-WR-04 (28-REVIEW.md/28-REVIEW-2.md) folded into one _asked_item_problems leg
      (notes checked with `not (notes.get(item_id) or \"\").strip()`) instead of the two separate
      elif branches the Phase 28 file used, per this plan's own action text"

key-files:
  created:
    - tests/test_demo1b_review_gate_record.py
    - .planning/phases/29-live-contracts-schema-widening/29-REVIEW-PACKET.md
    - .planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md
  modified: []

key-decisions:
  - "No Phase 27/28 helper needed local re-implementation. All nine helpers named in this plan's
    <read_first> (_item_sections, _option_lines, _question_item_sections, _record_asked_question,
    _record_offered_options_line, _ruling_body_problems, _synthetic_ruling_body, ruled_selection,
    ruled_notes) are generic over any ITEM_IDS set by construction and imported unchanged from
    test_demo1a_certification_gate_record, exactly as the plan's own <action> predicted."
  - "The packet's per-item constraint tables were built as five (LIVE_TARGET) and five
    (LIVE_PACKAGE) grouped rows rather than one row per test function, each row's Named test cell
    listing every test function that constraint group covers -- satisfying '31 distinct test
    functions cited' / '20 distinct test functions cited' without a 51-row table. Every RED
    citation was chosen to be the ledger section under which that group of tests was genuinely
    first written and proven (29-01 Task 1/2/3, 29-02 Task 1), not a generic catch-all."
  - "OPTION_DESCRIPTIONS is nested (item, then label) in this gate, unlike Phase 28's flat
    OPTION_DESCRIPTIONS[label] -- per this plan's own <gate_constants> spec, since LIVE_TARGET and
    LIVE_PACKAGE each offer their own Approve/Reject pair with distinct consequence text."

requirements-completed: []

duration: ~2h (context reading, table construction and two line-wrap/verbatim-string fix
  iterations after the first GREEN attempt)
completed: 2026-09-28
---

# Phase 29 Plan 03: Contract Review Gate Preparation (D29-11) Summary

**The blocking contract-review gate's pinned constants, its 19-function structural test family,
the agent-written review packet (two Constraint | Named test | RED evidence tables citing all 31
LIVE_TARGET and all 20 LIVE_PACKAGE test functions, each RED cell naming a real
29-RED-OBSERVATIONS.md heading), and the unruled two-item skeleton record -- committed together as
one commit, the packet commit K that 29-04 measures tracking order from. Neither item has been
asked or ruled on; this plan performs no part of the gate itself.**

## Performance

- **Duration:** ~2h, dominated by reading nine files of context (29-01/29-02 summaries, the RED
  ledger, both Phase 28 review documents, the two Phase 27/28 gate-record test modules, both
  demo1a and demo1b schemas) and constructing the packet's constraint tables
- **Tasks:** 2 of 2 complete
- **Files created:** 3 (the gate test file, the packet, the skeleton record)

## Accomplishments

- `tests/test_demo1b_review_gate_record.py`: 19 `test_checkpoint_*` functions, `ruff check`
  clean, no `os`/`subprocess`/`shutil`/`tempfile` import. RED before Task 2 (`12 failed, 7 passed`,
  exactly the pre-registered set of 12 file-reading tests); GREEN after (`19 passed`).
- `29-REVIEW-PACKET.md`: opens "Prepared by an agent. It rules on nothing."; states independence,
  never-auto-approved and no-live-action; cites the Phase 27/28/v4.1-start "already ruled" record;
  names what is being reviewed (both demo1a schemas byte-identical, both demo1b schemas, the
  loader module, both fixtures with sha256, the three demo1b test files' passed counts, the
  agent's own D29-10 naming choices); reproduces both items' questions/headers/options verbatim in
  § Questions as they will be asked; and carries one constraint table per contract -- LIVE_TARGET
  citing all 31 test functions across 5 rows, LIVE_PACKAGE citing all 20 across 5 rows, every RED
  cell naming a real ledger heading (`29-01 Task 1`, `29-01 Task 2`, `29-01 Task 3`, `29-02 Task
  1`).
- `29-CHECKPOINT-CONTRACTS-GATE.md`: mirrors `28-CHECKPOINT-W1-GATE.md`'s header-paragraph shape;
  both items read `## <ID> — <title>`, `**Question as asked:** NOT YET ASKED`,
  `**Options offered, in order:** NOT YET ASKED`, `### Developer Ruling` / `NOT YET RULED`.

## Task Commits

1. **Task 1 + Task 2 (combined, per this plan's own action text): the gate constants, the
   structural test family, the packet and the unruled skeleton** -
   `f74296ec244ca1b9dddf280b26bb1d3a2a3fa336` (test) -- **this is the packet commit K.**

**Plan metadata:** this commit (docs: create 29-03-SUMMARY.md).

## Files Created/Modified

- `tests/test_demo1b_review_gate_record.py` - pinned gate constants (`ITEM_IDS`, `ITEM_HEADERS`,
  `ITEM_TITLES`, `QUESTIONS`, `OFFERED_OPTIONS`, `OPTION_DESCRIPTIONS`,
  `NEVER_AUTO_APPROVED_STATEMENTS`, `PACKET_REQUIRED_HEADINGS`, `PACKET_REQUIRED_STATEMENTS`,
  `TABLE_LEAD_LINE`/`TABLE_HEADER_LINE`/`TABLE_SEPARATOR_LINE`/`LEDGER_NAME`, `ITEM_TEST_FILES`),
  local pure helpers (`_record_shape_problems`, `_asked_item_problems`, `_ruled_variant`,
  `_gate_packet_fidelity_problems`, `_packet_header_problems`, `_test_function_names` (AST),
  `_expected_tests`, `_constraint_table_problems`, and their synthetic-input builders), 19 tests
- `29-REVIEW-PACKET.md` - the agent-prepared packet
- `29-CHECKPOINT-CONTRACTS-GATE.md` - the unruled skeleton record

## Decisions Made

See `key-decisions` in the frontmatter: no Phase 27/28 helper needed local re-implementation; the
constraint tables were built as five grouped rows per item rather than one row per test function;
`OPTION_DESCRIPTIONS` is nested by item then label per this gate's own pinned shape.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Two literal-substring pin violations caught by the gate's own tests on first
GREEN attempt, fixed before commit**
- **Found during:** Task 2, first full run of `tests/test_demo1b_review_gate_record.py` after
  writing the packet and record
- **Issue:** (a) `test_checkpoint_no_label_description_or_question_carries_a_recommendation`
  failed: the packet's "Already ruled, not asked again" section quoted the v4.1 start rulings'
  option labels verbatim, including the literal parenthetical `(Recommended)` those labels
  themselves carry in `.planning/v4.1-MILESTONE-START-RULINGS.md` -- which the gate's own
  no-recommendation rule (correctly) forbids appearing anywhere in the packet, including inside a
  quotation. (b) `test_checkpoint_packet_carries_every_required_statement` failed: the literal
  pinned string `"Phase 30 does not start until"` was present in the packet's prose but landed
  across a manual line-wrap (`...does not\nstart until...`), so the raw-text substring check could
  not see it as one phrase.
- **Fix:** (a) Rephrased the Already-ruled citation to describe Q6/Q7's selections ("selected
  'Live mirror of fixture shape'", "selected 'Live platform provider'") without reproducing the
  `(Recommended)` parenthetical anywhere. (b) Re-wrapped the Independence paragraph so
  "Phase 30 does not start until" appears on one unbroken line.
- **Files modified:** `29-REVIEW-PACKET.md` only (the test file was not changed; it caught both
  issues exactly as designed)
- **Verification:** `tests/test_demo1b_review_gate_record.py` re-run: `19 passed`
- **Committed in:** `f74296ec244ca1b9dddf280b26bb1d3a2a3fa336` (the only commit; both fixes landed
  before the first and only commit of this plan, so no separate fix commit exists)

**2. [Rule 3 - Blocking] Ruff E501 on one constructed line, fixed before the first GREEN run**
- **Found during:** Task 1, `ruff check` immediately after writing the test file
- **Issue:** One f-string `problems.append(...)` line in `_constraint_table_problems` measured 101
  characters, one over the project's pinned 100-character limit
  (`tests/test_lint_line_length_regression.py`'s own governed contract).
- **Fix:** Wrapped the one `problems.append(...)` call (and its sibling for symmetry) across
  multiple lines.
- **Files modified:** `tests/test_demo1b_review_gate_record.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/test_demo1b_review_gate_record.py`
  reads `All checks passed!`
- **Committed in:** `f74296ec244ca1b9dddf280b26bb1d3a2a3fa336` (before the file's first commit --
  no separate fix commit exists, since Task 1 itself does not commit)

**Total deviations:** 2 auto-fixed (1 Rule-1 bug fix across two related pin violations, 1 Rule-3
lint fix). Both were caught and fixed before this plan's one and only commit, so no commit history
carries either broken state. No scope creep; no file outside this plan's own declared
`files_modified` list was touched.

## Issues Encountered

Both issues above are documented under Deviations since each required a fix rather than merely
being observed. No unresolved issues remain. No auth gate was reached. This plan reaches no
checkpoint task itself (that is 29-04's own task); it only prepares the material a future
checkpoint task will present.

## Measured Figures (pre-registration reconciliation)

- Task 1's `-k "fires or every_header_is"` selection: pre-registered "7 passed, 12 deselected" --
  measured `7 passed, 12 deselected in 0.25s`. Matched exactly.
- Task 1's full-file RED run before Task 2: pre-registered "12 failed" naming tests 1, 2, 3, 5, 6,
  9, 11, 12, 13, 15, 17, 18 -- measured `12 failed, 7 passed in 0.58s`, and the failing node-id set
  was exactly
  `test_checkpoint_record_names_both_items_exactly_once_in_order`,
  `test_checkpoint_every_item_has_exactly_one_developer_ruling_section`,
  `test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance`,
  `test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled`,
  `test_checkpoint_every_asked_item_records_its_pinned_question_and_options`,
  `test_checkpoint_no_label_description_or_question_carries_a_recommendation`,
  `test_checkpoint_record_states_it_is_never_auto_approvable`,
  `test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing`,
  `test_checkpoint_packet_presents_both_items_verbatim`,
  `test_checkpoint_every_packet_header_is_at_most_twelve_characters`,
  `test_checkpoint_packet_carries_every_required_statement`,
  `test_checkpoint_packet_constraint_tables_name_exactly_the_phase_29_schema_tests` -- exactly the
  12 named tests, in the same order. Matched exactly.
- Task 2's verify command: pre-registered tuple printed and exit 0 -- measured
  `(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2'], [('LIVE_PACKAGE',
  None), ('LIVE_TARGET', None)], [None, None], 0)`, `EXIT=0`. Matched exactly.
- The three other demo1b files, one at a time: pre-registered 8, 59, 33 passed -- measured `8
  passed in 0.15s`, `59 passed in 1.57s`, `33 passed in 0.73s`. Matched exactly.
- `tests/test_lint_line_length_regression.py`: `8 passed in 1.76s`.
- `grep -c "Option selected (verbatim)"` on the record: `0`. Neither new planning file carries a
  `\r` byte (checked on raw bytes).
- `git show --name-status --format= HEAD`: exactly three `A` lines (the gate test, the packet, the
  record); no tracking file. `git status --porcelain | wc -l`: `265` (matches the pinned baseline).
- Table sizes: `_expected_tests()["LIVE_TARGET"]` measured 31 distinct test functions (7 from
  `tests/test_demo1b_contracts.py` + 24 from `tests/test_demo1b_live_target_contract_schema.py`,
  AST-derived); `_expected_tests()["LIVE_PACKAGE"]` measured 20 (from
  `tests/test_demo1b_live_assessment_package_schema.py`, AST-derived). Both cross-checked by an
  independently written `^def test_` regex line count over the same files, matching exactly.

## User Setup Required

None -- no external service configuration required. This plan prepares material only; it performs
no live action, no network call and no credential use (CLAUDE.md § Scope).

## Next Phase Readiness

- `29-REVIEW-PACKET.md` and `29-CHECKPOINT-CONTRACTS-GATE.md` are committed and ready for 29-04's
  own `checkpoint:human-verify gate="blocking"` task, which is the only place either item may
  actually be asked and ruled on.
- **Both ruling items are still NOT YET ASKED / NOT YET RULED.** This plan performed no part of
  the gate: it wrote no `AskUserQuestion` call, no selection, no note and no provenance line. The
  verify command above confirms this over the committed record.
- The packet commit `f74296ec244ca1b9dddf280b26bb1d3a2a3fa336` is the packet commit K that 29-04's
  own tracking-order measurement is anchored to -- no tracking write (`STATE.md`, `ROADMAP.md`,
  `REQUIREMENTS.md`) has been made in this plan, and none should be made before 29-04's checkpoint
  is genuinely performed by the developer.

## Self-Check: PASSED

- FOUND: tests/test_demo1b_review_gate_record.py
- FOUND: .planning/phases/29-live-contracts-schema-widening/29-REVIEW-PACKET.md
- FOUND: .planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md
- FOUND: commit f74296ec244ca1b9dddf280b26bb1d3a2a3fa336

## Threat Flags

None -- every new surface (the gate test file, the packet's constraint tables, the unruled
skeleton record) is already named in this plan's own `<threat_model>` (T-29-26 through T-29-34)
and mitigated by the named tests created in Task 1, each with its own positive control.

---
*Phase: 29-live-contracts-schema-widening*
*Completed: 2026-09-28*
