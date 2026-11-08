---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 07
subsystem: closing review packet (the whole packet, rendered by code and bound byte for byte)
tags: [HGATE-01, HGATE-02, HGATE-03, SC1, D46-07, D46-08, D46-09, D46-10, D51-03, D51-04, D51-12, D51-13, R51-04, OD51-01, T-51-47..T-51-55]
requires: [51-06]
provides:
  - tests/v61_closing_packet.py (render_packet, write_packet, freeze_facts, freeze_fact_problems, render_*_section, the ASK derived field, PACKET_QUOTES, PACKET_PINNED_LINES)
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md (3717 lines)
  - tests/test_v61_closing_packet.py (9 new tests, 21 in all)
  - 51-ITEMS-CHECK.py.txt --packet, and three self-test cases (SELF-TEST 22/22)
affects: [51-08, 51-09, 51-10, 51-11]
tech-stack:
  added: []
  patterns: [the packet is written only by write_packet (encode, temp file, replace); facts that do not exist yet render as fixed pending lines; the renderer and the tests read the ledger and the records from the working tree so a later plan can render before it commits]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
  modified:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "Agent choice, not a ruling: the packet's own two pinned lines (`## Q11` and the pending freeze line) are blanked before the number and no-ruling sweeps, the same way the 51-06 pinned forms are"
  - "Agent choice, not a ruling: the renderer reads the working-tree ledger and suite/EMS records, so 51-08 and 51-10 can render before their commit"
  - "Agent choice, not a ruling: the questions section uses a new ASK field of the v6.1 `gate` derived kind (header, question, labels with descriptions)"
metrics:
  duration: about 110 min
  completed: 2026-11-07
  tasks: 2
  files: 5
---

# Phase 51 Plan 07: the v6.1 review packet, rendered by code and bound byte for byte Summary

Written by an agent. It rules on nothing. `51-REVIEW-PACKET.md` is now committed. `render_packet()`
wrote it with every section the plan names. It opens `Prepared by an agent. It rules on nothing.`,
and `packet_problems` returns `[]` for it. Facts that only exist later are rendered as pending
lines:

- the HTST-04 tick and the newest review round (51-08);
- the governed suite (51-09/51-10);
- the EMS comparison.

Nine new tests bind the committed packet: byte equality with the renderer, sweeps, figures, the
freeze facts, the questions, the Q11 delegation, and the disclosures. The items check's new
`--packet` mode prints `PROBLEMS 0`.

- P0 `4995dea756`. N0 `268` (reproduced at the first command). S1: the venv imports
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Pre-registered ground truth, reproduced:
  - in `44-RULINGS-REVIEW.md`, the heading `## R44-95, developer message (verbatim)` is at line
    1714, the delegation text two lines below it, and the application line
    (`"Orchestrator selection under R44-95 (the recommended option)", never as a developer
    selection.`) later in the same section. A new test asserts all three by content.
  - `git status --porcelain -- CLAUDE.md tests/demo3_run_request_draft.py` printed both paths
    with ` M`.

## Commits

| Task | Commit | Message | Files |
|------|--------|---------|-------|
| 1 | `a3c483a5a5` | `docs(51-07): the v6.1 review packet, agent-prepared, rendered by code (HGATE-01)` | module M, packet A, ledger M |
| 2 | `61c7f70301` | `test(51-07): the committed packet is bound byte for byte and checked for every id (SC1)` | test file M, items check M, ledger M |

Numstat from P0, all additions and no removals: module 540/0, packet 3717/0, test file 482/0,
items check 100/0, ledger 125/0. The module's 0 removed lines include the lines added inside two
existing functions (deviations 1 and 3).

## The packet

- 3717 lines. sha256 `9616483c1de979afc4d97ce16ed7bf8a690b7bdc443eb020820ac3274135a21a`. 0 CR
  bytes.
- Sections, in order:
  - the title and PACKET_OPENING;
  - `## Scope and CLAUDE.md as committed`: the CLAUDE.md Scope paragraph quoted, plus
    `FIG sc4_exit = 0 | source: CLAUDE.md@9626182ab3 | command: git diff --quiet 1e84ed5e89 HEAD
    -- CLAUDE.md`, plus the statement that no run is prepared or started in v6.1;
  - `## Disclosures`;
  - `## Q11`;
  - `## Self-key fix and HTST-04`, which shows the pending line;
  - the 25 `## Section <ITEM>` sections from 51-06;
  - `## Governed suite at F` (PENDING);
  - `## EMS records before and after the suite` (PENDING);
  - `## Questions as they will be asked`: seven `### Call N` headings, each item an ASK
    gate-derived block.
- Disclosures:
  - the developer's uncommitted CLAUDE.md change and the `tests/demo3_run_request_draft.py`
    re-pin, as agent statements, with W4's quote and its outcome line;
  - the twelve R51-04 picks, each quoted from the record where it was made (one shared quote
    for CR45R2-W2/W3), with the G_P4445 title as a gate-derived block naming the question that
    covers them;
  - the ten B18 rows ("ratify or reopen at the gate");
  - D51-13 and R51-04, R49-03 and R49-06, OD51-01/02 (labelled orchestrator decisions), and
    R51-05 (cited at `649116c74b`), with the five exempt members quoted from the gate module;
  - the orchestrator-made Phase 49/50 dispositions;
  - the three probe copies.
- Verify (Task 1) printed `(True, 0, [], True)` and exited 0. Acceptance greps: the opening 1,
  the R44-95 delegation 1, `^Pending: recorded in 51-08` 1, `^Not yet measured:` 1.

## Check outputs (each run unpiped, exit codes read directly)

- `--packet`: `PROBLEMS 0`, exit 0.
- default mode: `PROBLEMS 0`, exit 0.
- `--packet-table`: `PROBLEMS 0`, exit 0.
- `--self-test`: `SELF-TEST 22/22`, exit 0. The 19 existing cases are kept. The new ones are
  `packet clean`, `packet id in the wrong section` and `packet id absent`.

## Planted RED (ledger `## 51-07 Task 2`)

A scratch script rebound the test module's `_packet_bytes` with `pytest.MonkeyPatch()`, undone
in `finally`, and called the test functions directly. Nothing on disk was edited. The three tests
passed before the plants and again after the undo.

| Plant | Failed (assertion) | Passed |
|---|---|---|
| one byte of the packet copy changed | `test_review_packet_is_the_renderers_output` (`assert data == rendered.encode("utf-8")`) | figures, questions |
| the `sc4_exit` FIG line with its command removed | `test_every_figure_traces_to_its_source` (`assert figs and len({fig.name for fig in figs}) == len(figs)`); renderer test | questions |
| SELFKEY's first two labels reordered | `test_the_questions_appear_exactly_as_pinned` (`assert section == p.render_questions_section()`); renderer test | figures |

The in-test legs are listed in the ledger:

- `PACKET_PINNED_LINES` emptied, then undone;
- the positive freeze leg, which rebinds the HTST-03 tick `5e125e911c` and `50-REVIEW-R3.md`
  in memory, then undoes;
- `DERIVED_ARMED` False over all 25 ASK blocks;
- the delegation quote with one word changed;
- the R44-113 pick quote dropped.

## Test runs (final summary lines, read from the output files)

- Before the Task 1 commit, the 51-06 packet file over the edited module: `12 passed in 81.71s
  (0:01:21)`.
- After the Task 1 commit, credential sweep, lint regression and partition: `48 passed in
  60.72s (0:01:00)`.
- Task 2, packet file, first run: `1 failed, 20 passed in 171.47s (0:02:51)`. The failure was a
  wrong expectation in a new test (deviation 10).
- Task 2, before the commit: packet, gate, consumption-record and lint-regression files in one
  process: `82 passed in 231.79s (0:03:51)`.
- After the Task 2 commit, lint regression, partition, `tests/test_demo1b_consumption_record.py`
  and the credential sweep: `73 passed in 53.86s`.
- ruff on each edited Python file: `All checks passed!`. `grep -c '^def test_'` gives 21 (cap
  40).
- Floor probe:
  - shard-3 margin 388 before, 379 after (9 new top-level tests);
  - shard-6 margin 29, unchanged;
  - the probe prints `['shard-6']`.

## Deviations from Plan (each reported, not ruled on)

1. **Main deviation: two more exact lines are blanked before the number and no-ruling sweeps
   (Task 1).** This narrows the sweep in the same way as R51-18. The plan pins two lines that
   the number sweep fails:
   - the heading `## Q11`, which the gate questions cite as "section Q11";
   - the pending line, whose `51-08` the acceptance grep requires.

   `PACKET_PINNED_LINES = frozenset({"## Q11", FREEZE_PENDING_LINE})` is joined to the 51-06
   pinned forms by one line added in `blank_pinned_forms`. It matches whole lines only, and any
   other text on either line is still swept. A load-bearing in-memory leg is in
   `test_the_committed_packet_passes_every_sweep`. Every other sweep still reads both lines. The
   51-08 review may want to look at this alongside R51-18.
2. **The pending line is reworded.** The plan's text is `Pending: recorded in 51-08 after review
   closes at 0 Critical (D51-03).` The packet has `Pending: recorded in 51-08 after review closes
   (D51-03).`. "Critical" is an assessment word, and `0` is a number problem. The plan says
   "reword, never weaken a sweep", and the grep still matches.
3. **A new ASK field in the v6.1 `gate` derived kind.** Two lines were added inside
   `derived_problems`, a branch to the new `ask_derived_problems`, which runs the same checks.
   `GATE_DERIVED_FIELDS` is unchanged. The plan asks for the header, question, labels and
   descriptions as gate-derived blocks, and the 51-06 fields did not carry the header.
4. **The renderer and the new tests read the working tree, not HEAD,** for the ledger, the
   measurement/mismatch records and the EMS record. 51-08 and 51-10 run `write_packet()` and
   these tests before their commit, which a HEAD read would fail. At a clean tree the two are the
   same bytes. The tests also sweep the packet file on disk. The test is still named "committed".
5. **The twelve R51-04 picks are quoted from where each pick was made:**
   - the `44-RULINGS-REVIEW.md` heading through the selection line, or the bullet;
   - the `45-RULINGS-EXECUTE.md` paragraph for CR45R2-W2/W3, which share one quote.

   They are not quoted from the DEBT-IDS rows. The ten B18 rows are quoted separately. The
   question G_P4445 is named by a gate-derived TITLE block, because `G_P4445` in prose is a
   number problem.
6. **The CLAUDE.md Scope quote cites `862e1fe61b`,** the earliest commit holding it, like every
   v6.1 quote. The renderer raises unless its body equals the same slice of
   `opening_claude_text()` (the v6.1 opening commit).
7. **Freeze-fact forms.** The review value must match `51-[A-Za-z0-9-]+\.md` (a phase-dir file
   name). The FIG lines are named `htst_04_tick_commit` and `newest_review_round_critical`. The
   second is rendered only after `freeze_fact_problems()` is `[]`.
8. **Further changes to the plan's text:**
   - the R49-03 quote ends at a `through(...)` anchor, because its paragraph runs on into two
     bullets;
   - there are no Phase 46 `#### <ITEM>` headings, which fail the number sweep;
   - several prose sentences are reworded (ledger `## 51-07 Task 1`);
   - `test_the_suite_figures_equal_the_measurement_record` also checks `ems_figure_problems`;
   - the suite FIG value is recomputed from the record JSON, because its measure-record command
     cannot be re-run.
9. **The packet test file now takes about 170 s.** Its estimate row (1.29 s) is unchanged
   because 51-08 refreshes it.
10. **One wrong expectation in a new test** (`8 +` headings; there are 7 besides the items) was
    corrected before the commit.
11. **Scratch work:**
    - two scratch text files were extended with `cat >>`/`printf` (not scripts);
    - the test-file append and the ledger appends were done by encode-first temp-replace
      scripts;
    - the items check's docstring usage line was left as it was, to remove no line.

## Known Stubs

These pending lines are intentional (D51-03, D51-04):

- the freeze section's pending line (51-08 records the facts);
- the suite and EMS sections' PENDING lines (51-10).

## Threat Flags

None. There is no new network, `src/`, `scripts/` or schema surface. Each of T-51-47..T-51-55 is
enforced by the test or check its row names, and all of them are present and passing. T-51-SC is
accepted, because nothing was installed.

## S7 and baseline at return

- `sha256sum CLAUDE.md` prints `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- Both developer paths show ` M`.
- `git show HEAD:CLAUDE.md | sha256sum` prints
  `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`.
- `SC4=0`.
- Porcelain was 268 after each commit. At return it is 269: N0 plus this uncommitted SUMMARY.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gives `EXIT=0`.
- The conftest/`__init__` count is 0.
- `git diff --quiet 4995dea756 HEAD -- src scripts schemas tests/v6_closing_packet.py
  tests/v6_closing_gate.py tests/suite_shards.json tests/suite_estimates.json
  tests/v61_closing_gate.py .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md`
  gives `0`.

## Self-Check: PASSED

- The packet and the four modified files exist.
- Commits `a3c483a5a5` and `61c7f70301` are in `git log`.
