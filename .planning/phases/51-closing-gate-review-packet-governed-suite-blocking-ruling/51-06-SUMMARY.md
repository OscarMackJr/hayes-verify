---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 06
subsystem: closing review packet (per-id outcomes and sources, per-item sections)
tags: [HGATE-01, HGATE-03, SC1, D46-07, OD51-01, R51-04, D51-13, R51-17, T-51-41..T-51-46]
requires: [51-05]
provides:
  - tests/v61_closing_packet.py (OUTCOME_WORDS, OUTCOME_QUALIFIERS, ID_OUTCOMES 216 rows, OUTCOME_RECORD_QUOTES 61, the v6.1 gate-derived kind, pinned-form blanking, render_item_section, render_item_sections)
  - tests/test_v61_closing_packet.py (5 new tests, 12 in all)
  - 51-ITEMS-CHECK.py.txt --packet-table [--families A,B,...] and ten self-test cases (SELF-TEST 19/19)
affects: [51-07, 51-11]
tech-stack:
  added: []
  patterns: [one quote per id sliced by anchors and checked at its earliest commit and HEAD; gate-derived blocks over the committed gate module; pinned-form lines blanked before the number and no-ruling sweeps, as FIG lines are]
key-files:
  created: []
  modified:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "Agent choice, not a ruling: every DEBT_ALL id is quoted from its DEBT-IDS row (the inventory's source); for 61 of them the later-record line naming the outcome is quoted as a second block"
  - "Agent choice, not a ruling: section headings and outcome lines of the exact pinned form are blanked before the number and no-ruling sweeps"
  - "Agent choice, not a ruling: the item title, covered ids and question are gate-derived blocks (the v6.1 derived kind of R51-17)"
metrics:
  duration: about 95 min
  completed: 2026-11-07
  tasks: 3
  files: 4
---

# Phase 51 Plan 06: carried-id outcomes, sources and per-item packet sections Summary

Written by an agent; it rules on nothing. Each of the 216 inventory ids now has one ID_OUTCOMES
row. A row gives the id's outcome word and pinned qualifier, its source path, and the anchors of
its quote. The committed `--packet-table` check proves every row against the inventory and the
committed sources. `render_item_sections()` quotes each covered id from its source, with its
outcome line, in all 25 item sections, and four new tests check that output byte for byte. The
outcome table is the agent-prepared reading of the records, and the packet labels it as such.
No packet file was written.

- P0 `a22606e51e`. N0 `268` (pre-registered, reproduced). S1: the venv imports
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Pre-registered figures: `--inventory` printed `TOTAL 216` (51-02-SUMMARY.md), and the plan
  gives exactly 216 rows. The 107 DEBT_ALL ids are each first quoted from their row between the
  DEBT-IDS markers.

## Commits

| Task | Commit | Message | Files |
|------|--------|---------|-------|
| 1 | `8c11414d7f` | `docs(51-06): outcomes and sources of the v6.0, 47 and 48 families, checked by code (HGATE-01)` | 3 M |
| 2 | `2202c7d75b` | `docs(51-06): outcomes and sources of the 49, 50, 44/45, Q11 and self-key families (HGATE-01)` | 2 M |
| 3 | `d502c3d524` | `test(51-06): per-item packet sections, each id quoted with its outcome (HGATE-01, SC1)` | 3 M |

Numstat from P0, by commit:

- Task 1: module 204/0, check 169/0, ledger 65/0.
- Task 2: module 254/1 (the removed line is Task 1's own `ID_OUTCOMES = _OUTCOMES_V60_47_48`),
  ledger 52/0.
- Task 3: module 193/0, test file 231/0, ledger 65/0.

No line of any file that existed before this plan was removed. Besides those, only lines added
inside three 51-05 functions changed (deviation 2).

## Outcome counts (216 rows)

recorded 150, fixed 55, developer-accepted 11. Qualifiers:

| Qualifier | Rows |
|---|---|
| agent reading, not confirmed by the developer | 34 |
| carried open by developer ruling | 31 |
| open, carried to this gate by its source record | 27 |
| orchestrator pick, not a developer ruling | 20 |
| recorded in v6.1 under HTST-04 | 17 |
| fixed in v6.1 under HTST-04 | 12 |
| accepted by developer ruling | 11 |
| fixed in v6.1 under HTRM-02 | 10 |

The other qualifiers each cover 6 rows or fewer:

- closed by record 6;
- fixed in v6.1 under HSEAL-04 5;
- recorded in v6.1 under HCON-02 5;
- fixed in v6.1 under HRET-03 5;
- recorded in v6.1 under HTRM-02 4;
- open, carried by developer ruling R50-30 3;
- recorded in v6.1 under HRET-03 2;
- one or two rows each under the other ticked requirements;
- fixed in Phase 51 (51-01) 1;
- developer's own uncommitted change 1 (W4).

## Every agent-reading row (34, each `recorded`)

Task 1 (9):

- T-44-119: HTST-02 is ticked, but its row also names an accept and carries.
- DEBT_ALL: the ids later received different dispositions.
- Nyquist: compliant files plus ruled residuals.
- CR43-09: named only in 48-02-PLAN.md.
- R48-08: a procedure.
- R48-12: no requirement names WR48-01..04.
- SEALPATH-1, SEALPATH-2, SEALPATH-3: agent readings in their source.

Task 2 (25):

- CR50R2-I1: kept "as a record, not as open debt".
- CR40-09, CR40R4-15: the id-map row splits them into a fixed half and a recorded half.
- R5-IN42-02, R5-IN42-03: the id map records a fix that R50-25's revert to P0 later superseded.
- CR45R2-I3: fixed in part, closed by record in part, with an accept row.
- R50-03, R50-14, R50-19, R50-23, R50-24: rule (c) designs that R50-25 supersedes.
- R50-04, R50-05, R50-06, R50-07, R50-08, R50-10, R50-11, R50-12, R50-13, R50-15, R50-21, R50-22,
  R50-26: procedure or execution rulings that no requirement row names.
- R50-28: a fix and a carry in one selection.

OD51-01: T-50-114, T-50-115 and T-50-122 are `recorded` / `open, carried by developer ruling
R50-30`. No scratch script was recreated. R51-04 / D51-13: the twelve further picks and the eight
Q11 picks are `recorded` / `orchestrator pick, not a developer ruling`.

SELFKEY (R50-27) is `fixed` / `fixed in Phase 51 (51-01)`. The fix commit is `3e187430b5`,
found by `earliest_commit_holding` over `tests/test_run_service_store_gates.py` and
`def namespace_allowlist_problems`; a test asserts that its subject starts `test(51-01): `.

## Check outputs

- Task 1, scoped `--packet-table --families G_V60_GATE,G_V60_C4C5,G_P47,G_P48,IN48,P48_VERIF,DEBT_B6,DEBT_NOOWN`:
  `PROBLEMS 0` (exit 0).
- Task 1, unscoped: `PROBLEMS 154` (exit 1). Every problem was `no ID_OUTCOMES row` in a Task 2
  family. This was the expected state.
- Task 2, unscoped `--packet-table`: `PROBLEMS 0` (exit 0).
- `--self-test`: `SELF-TEST 19/19` (exit 0). The 9 existing cases are kept, and 10 packet-table
  cases are added:
  - clean, and scoped clean;
  - missing row, duplicate row, row outside the inventory;
  - wrong outcome word, wrong qualifier, wrong source;
  - anchor found twice, end anchor absent.
- Default mode: `PROBLEMS 0`. `--inventory`: `TOTAL 216`.
- Acceptance one-liner: `216 ['developer-accepted', 'fixed', 'recorded']`.
- In memory, the 216 quotes and the 61 second quotes were each rendered and checked: 0 problems.

## Planted RED (ledger `## 51-06 Task 3`)

Each plant edited an in-memory copy of the rendered sections, through a scratch script that used
`pytest.MonkeyPatch()` and undid it in `finally`.

| Plant | Failed (assertion) | Passed |
|---|---|---|
| R50-27 quote dropped | `test_every_item_section_quotes_each_covered_id` (`section_coverage_problems(text) == []`); `test_every_quote_block_equals_its_source` (block id list) | the other two |
| one byte of quote ID-R50-27 edited | `test_every_quote_block_equals_its_source` (blocks sweep `== []`); `test_the_item_sections_pass_every_packet_sweep` (`list(_section_sweep()) == []`) | the other two |
| a CR49 outcome line given an unpinned qualifier | `test_every_item_section_quotes_each_covered_id`; `test_each_item_states_one_outcome_per_id` (`qualifier in p.OUTCOME_QUALIFIERS`) | the other two |

All four tests passed before the plants were applied and again after they were restored. The
tests also hold their own in-memory legs:

- a dropped quote and a swapped order;
- one-byte quote and title edits;
- an unknown derived kind;
- `DERIVED_ARMED` False, then undo;
- `PINNED_FORMS_ARMED` False, then undo;
- a pinned form with extra text.

## Test runs (final summary lines, read from the output files)

- After the Task 1 commit, lint regression and partition: `19 passed in 4.12s`.
- After the Task 2 commit, the same two: `19 passed in 4.45s`.
- Task 3, packet file, first run: `2 failed, 10 passed in 99.45s (0:01:39)`. Both failures were
  wrong expectations in the new tests (deviation 7).
- Task 3, packet file, the verify: `12 passed in 104.31s (0:01:44)`.
- After the Task 3 commit, lint regression, partition and `tests/test_demo1b_consumption_record.py`:
  `44 passed in 58.98s`.
- ruff on each edited Python file: `All checks passed!`. `grep -c '^def test_'` gives 12 (cap 40).
- Floor probe:
  - shard-3 margin 393 before Task 3, 388 after (5 new top-level tests);
  - shard-6 margin 29, unchanged;
  - the probe prints `['shard-6']`.

## Deviations from Plan (each reported, not ruled on)

1. **The pinned forms are blanked before two sweeps, a narrowing of 51-05's sweep inputs (Task 3).
   This is the main deviation.** The plan's own texts trip the packet sweeps:
   - the heading `## Section G_V60_GATE` and the qualifier `fixed in Phase 51 (51-01)` are
     number problems;
   - the outcome word `developer-accepted` and the qualifier `accepted by developer ruling` are
     no-ruling problems.

   The fix follows the precedent of 51-05 deviation 3 (R51-17), which blanks well-formed FIG
   lines. A line equal to `## Section <ITEM>` for a gate item, or exactly
   `outcome_line(word, qualifier)` over the pinned tuples, is blanked before the number sweep and
   the no-ruling sweep. It is blanked from no other sweep. A line with any other text is swept as
   usual. The blanking sits behind the new flag `PINNED_FORMS_ARMED`, which has a load-bearing
   test. `SWEEP_FLAGS` was not changed.
2. **Lines added inside three 51-05 functions** (zero removed lines):
   - in `block_problems`, a branch that checks derived blocks of the v6.1 kind;
   - in `number_problems` and `no_ruling_problems`, one `blank_pinned_forms` line each.

   Every 51-05 test still passes, with no 51-05 assertion changed.
3. **The R51-17 known need: the derived kind** is `gate`, with locators `TITLE[<item>]`,
   `COVERS[<item>]` and `QUESTION[<item>]` over `tests/v61_closing_gate.py`. Each block cites
   that file's blob at HEAD. `derived_problems` checks:
   - the kind, field, item, path and id;
   - the cited blob, the working file and the imported module against HEAD;
   - a non-empty body equal to the gate module's values.

   Any other kind still gives 51-05's `DERIVED_PROBLEM`, and so does every derived block once
   `DERIVED_ARMED` is False. It was added additively, so no 51-05 assertion changed. Phase 46's
   agent-quote sweep was not added: no quote of this plan lies under the Phase 51 directory.
4. **More gate-derived blocks than the plan names.** The title and the Covers ids are
   gate-derived blocks, not plain lines. The plan names a derived block only for the question.
   Plain lines would trip the number sweep on titles such as `50-15-SUMMARY.md` and on ids such
   as `The slowest shard, shard-4, ran 3586.83 s`.
5. **Second quotes for DEBT_ALL ids.** 61 ids get a second quote block (`OUT-<id>`), after their
   DEBT-IDS row, from the later record that states their outcome:
   - 26 entries of `49-HARDENING-RECORD.md`;
   - 35 rows of the HTST-04 id map in `50-GOVERNANCE-RECORD.md`.

   This reconciles the plan's "the quote is the id's line or row in its outcome record" with its
   check that a row's source equals the inventory's. The rest take their outcome as follows:
   - CR43-08 and the G_V60_GATE / G_V60_C4C5 fixes read a REQUIREMENTS.md traceability row, which
     is not quoted;
   - the 13-known-failing-ids row reads HXF-02.
6. **Qualifier wording beyond the plan list.** The plan's pinned phrases are all in
   OUTCOME_QUALIFIERS. `fixed in v6.1 under <requirement id>` is expanded once per ticked v6.1
   requirement, plus HTST-04. Five phrases are added:
   - `open, carried to this gate by its source record`;
   - `recorded in v6.1 under HCON-02`, `HTRM-02`, `HRET-03` and `HTST-04`.

   HTST-04 is unticked (R50-29), but its id map records fixes under it. Task 2 also added lines to
   Task 1's OUTCOME_QUALIFIERS literal and changed one Task 1 line, `ID_OUTCOMES`.
7. **Two wrong expectations in the new tests' first run** were corrected before commit:
   - the title edit also changes the question block;
   - the loose-form plant gives 4 problems, not 5.
8. **The Task 2 verify commands sit in Task 3's test file.** The 51-01 commit check and the
   second-quote checks are there because `51-ITEMS-CHECK.py.txt` is not among Task 2's files.
9. **The R44-118 quote carries no R44-95 label.** It is the gate's Q11 slice: the bullet only.
   Its R44-95 label is the section heading `## Orchestrator selections under R44-95 (not
   developer rulings)`, which occurs twice in the file and so cannot be a unique anchor. A test
   asserts that the label is present in the other seven Q11 quotes and absent from this one.
10. **The render reads each source commit once.** `_first_commit_holding` reads each commit's
    blob once instead of running one `git log -S` per quote. `block_problems` still checks every
    rendered block against `earliest_commit_holding`, and the two agree on all 277 quotes. Run
    time: the packet file took about 100 s. Its estimate row in `tests/suite_estimates.json`
    (1.29 s) was not edited, because this plan may not edit that file.
11. **Scratch work:**
    - three heredoc-driven Python edits on this plan's own new lines;
    - one heredoc append that failed before writing anything; the file's sha256 was checked
      unchanged;
    - the RED was planted through a scratch script that calls the test functions directly.

## Known Stubs

None. QUOTES now holds the 277 item quotes. `QUOTES.update(ITEM_QUOTES)` fills the table 51-05
left empty for later plans.

## Threat Flags

None. No network, `src/`, `scripts/` or schema surface. T-51-41..T-51-45 are enforced by the
check and tests the plan names, all present and passing. T-51-46 is accepted as planned.

## S7 and baseline at return

- `sha256sum CLAUDE.md` prints `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- Both developer paths show ` M`.
- `git show HEAD:CLAUDE.md | sha256sum` prints
  `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`.
- `SC4=0`.
- Porcelain is 268 after each commit; 269 at return, which is N0 plus this uncommitted SUMMARY.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gives `EXIT=0`.
- The conftest/`__init__` count is 0.
- `git diff --quiet a22606e51e HEAD -- src scripts tests/v6_closing_packet.py
  tests/v6_closing_gate.py tests/suite_shards.json tests/suite_estimates.json` gives `EXIT=0`.

## Self-Check: PASSED

- The four modified files exist.
- Commits `8c11414d7f`, `2202c7d75b` and `d502c3d524` are in `git log`.
