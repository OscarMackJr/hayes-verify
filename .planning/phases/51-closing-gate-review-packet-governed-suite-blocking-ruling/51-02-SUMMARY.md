---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 02
subsystem: closing gate (v6.1 item set and pinned question texts)
tags: [HGATE-01, HGATE-03, HGATE-04, D51-08, D51-09, D51-11, D51-12, R51-02..R51-08]
requires: [51-01]
provides:
  - 51-ITEMS-CHECK.py.txt (carried-item inventory by code, coverage check, self-test 9/9)
  - tests/v61_closing_gate.py (25 items, COVERS, DISCLOSURE_ONLY, R51_04_PICKS, labels, values, descriptions, 25 questions, quote spans, Q11 anchors and pinned quotes)
  - tests/test_v61_closing_gate.py (10 tests)
  - shard-6 path and estimate row for tests/test_v61_closing_gate.py
affects: [51-03, 51-04, 51-07]
tech-stack:
  added: []
  patterns: [committed .py.txt check loaded by SourceFileLoader, in-memory monkeypatch disarm legs, quote span exempt from a named set of sweeps]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "Agent readings in the inventory, not rulings (they stand under R51-08): R50-25 and R50-27 are the ids of the 50-15 carry labels; G_P50's ruling ids are R50-01..R50-30 minus R50-17, R50-18, R50-25, R50-27"
  - "Q11 slices run from the Question line under R51-07 (R44-102 1865-1883, R44-104 1925-1946)"
  - "The Q11 slices are pinned in Q11_QUOTES and held byte-equal to q11_quote at HEAD, so the equality test is not circular"
metrics:
  duration: about 110 min (two dispatches)
  completed: 2026-11-07
  tasks: 3
  files: 6
---

# Phase 51 Plan 02: v6.1 gate items and neutral pinned texts Summary

Written by an agent; it rules on nothing. There are 25 pinned gate items in seven calls, and each
covers ids proved by code against a carried-item inventory of 216 ids. The eight Q11 picks quote
`44-RULINGS-REVIEW.md` verbatim inside a span. That span is exempt from exactly the five sweeps
R51-02 and R51-05 name, and each of the five has its own in-memory disarm leg.

- P0: `bb31855066`. N0: `268` (pre-registered 268, reproduced). S1: the venv imports
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- `2d36c0f01d` `docs(51-02): carried-item inventory by code (D51-08, R51-03, R50-30)`.
- `a83ffb5c62` `test(51-02): v6.1 gate items and neutral pinned texts (D51-08, D51-09, R51-03,
  R51-04)`.
- Stop under template rule 14 (Task 3's slice lines). The developer ruled R51-07 and R51-08,
  recorded at `ec4600dcdf` by the orchestrator.
- `37bf9988b8` `test(51-02): Q11 picks as eight questions with verbatim quote spans (D51-12,
  R51-02, R51-05)`: `M` ledger, `M tests/test_v61_closing_gate.py`, `M tests/v61_closing_gate.py`.

## The stop and R51-07 / R51-08

Task 3's anchors (Question line through the selection line) give R44-102 1865-1883 and R44-104
1925-1946. The plan registered 1863-1883 and 1923-1946, which start at the section headings. The
other three ranges matched. R51-07 selected "Question line onward (Recommended)", and R51-08
selected "Accept as built (Recommended)" for deviations 1-7 below (both in `51-RULINGS-EXECUTE.md`).
Ranges used: R44-98 1779-1788, R44-101 1835-1846, R44-102 1865-1883 (R51-07), R44-104 1925-1946
(R51-07), R44-118 2213-2216. No other figure failed to reproduce.

## Inventory counts (Task 1)

`TOTAL 216`: SELFKEY 1, IN48 5, P48_VERIF 4, CR49 8, P50_14 7, P50_15 4, P50_16 4, R50_30 3,
DEBT_B6 10, DEBT_NOOWN 3, G_V60_GATE 11, G_V60_C4C5 7, G_P47 6, G_P48 15, G_P49 32, G_P50 62,
G_P4445 25, each Q11 item 1, DISCLOSURE_ONLY 1 (W4). The DEBT_ALL-derived counts are G_P47 5
(4 + 1), G_P48 2, G_P49 26, G_P50 36, DEBT_B6 10, G_P4445 25 and DEBT_NOOWN 3, which is the
pre-registered 107. `--self-test`: `SELF-TEST 9/9`. Default mode printed `GATE ABSENT` (exit 1)
before the module existed, and `PROBLEMS 0` (exit 0) after Task 2 and after Task 3.

## The 25 items in call order

1. SELFKEY, IN48, P48_VERIF, CR49
2. P50_14, P50_15, P50_16, R50_30
3. DEBT_B6, DEBT_NOOWN
4. G_V60_GATE, G_V60_C4C5, G_P47, G_P48
5. G_P49, G_P50, G_P4445
6. Q_QR44_01, Q_QR44_02, Q_QR44_03, Q_QR44_04
7. Q_R44_98, Q_R44_101, Q_R44_102, Q_R44_118

QUESTIONS_DIGEST: `3bfda24da85e1c7505b15c43d81941399472e1092acb4f46d7891899a6865803` (re-measured
once in Task 3; Task 2's value was `962218ef3d978ebf0c86a012d129403d0ea6c85a323de22c19d3a27ac81063ab`).

## R51-05 and the five exempt members

R51-05's selection (verbatim, `51-RULINGS-PLAN.md`): "Extend the span exemption (Recommended)".
QUOTE_SPAN_EXEMPT_SWEEPS is exactly `"(Recommended)"`, `"PREFERENCE_RE"`,
`"AGENT_CONCLUSION_PATTERN"`, `"assessment_problems"`, `"ruling_text_problems"`.
authorizing_text_problems, BARE_WORD and DISCOVERY_TOKENS read the whole text, span included.

Disarm observations (in memory, `pytest.MonkeyPatch` undone in `finally`, recorded in the ledger):
- Each member removed from the tuple fires on the real Q11 questions: `(Recommended)` 7 of 8 (the
  R44-118 bullet has none); the other four 8 of 8.
- With each member's sweep disarmed, the load-bearing helper names it: `['<member>: leg a',
  '<member>: leg b']` for all five. Armed, it gives `[]`.
- With the tuple widened by authorizing_text_problems, BARE_WORD or DISCOVERY_TOKENS, the
  planted text inside the span stops firing (`False` for each). Leg c catches a widened
  exemption, and the exact-five test pins the tuple.

## Sweep hits before pinning, and rewording

- Task 2: `TEXTS 217 HITS 0`, `PLACEMENT PROBLEMS 0`.
- Task 3: `TEXTS 225 HITS 0`.

No text was reworded, and no quote was shortened. Ids of other items occur only inside verbatim
spans (17 occurrences, for example R44-102 inside the R44-104 slice and T-44-136 inside the R44-118
bullet). Outside the spans, `PLACEMENT OUTSIDE SPANS 0`.

## Test runs (final summary lines, read from the output files)

- Task 2:
  - gate file `1 failed, 5 passed in 3.08s`, a planted control of mine, corrected before commit;
  - gate file again `6 passed in 2.70s`;
  - verify with the path appended `1 failed, 16 passed in 4.36s` (`shard-6 is not sorted`);
  - verify with the rows sorted `17 passed in 4.19s`;
  - `tests/test_suite_shard_six_tools.py` `38 passed in 16.74s`;
  - lint regression after commit `8 passed in 2.82s`.
- Task 3:
  - gate file `1 failed, 9 passed in 3.31s`. My added assertion that the delegation text occurs
    once failed: it occurs at :1716 and :1735. It now requires the text once directly under the
    `## R44-95, developer message (verbatim)` heading;
  - gate file `10 passed in 4.16s`;
  - after the commit, lint regression + gate + partition: `29 passed in 21.52s`.
- ruff on both Python files: `All checks passed!` (Tasks 2 and 3).
- Floor probe: margin 57 before, 51 after Task 2, 47 after Task 3, all `['shard-6']`. The
  `def test_` count is 10.

## Deviations from Plan

Deviations 1-7 come from Tasks 1-2 and stand under R51-08.

1. **Manifest rows sorted.** They were inserted at their sorted positions, not appended, because
   the partition test and the estimate loader reject an unsorted order. The diff removes 0 lines,
   and `seconds` is `2.7` in canonical JSON form.
2. **Q11 COVERS entries in Task 2.**
3. **Quote-span helpers in Task 2.**
4. **Task 2 assertions written to hold before and after Task 3.**
5. **Extra planted controls, and a wider digest.** The digest also covers COVERS, LABEL_TO_VALUE,
   DISCLOSURE_ONLY and R51_04_PICKS.
6. **Ids with a space or comma are double-quoted** in the `Ids:` list.
7. **Inventory readings.** R50-25 and R50-27 are the 50-15 carry labels. R50-18 is one id. G_P50's
   rulings are R50-01..30 minus 17, 18, 25 and 27. G_P48 holds R48-01..13 and G_P49 holds
   R49-01..06. R47-01 and R47-02 are not in the inventory. ACCEPT and DEBT_ALL are ids, W1..W4 are
   bare ids, and SEALPATH-1..3 and WR48-04-ALIAS are agent labels.

New in Task 3, reported here and not ruled on:

8. **Q11_QUOTES pinned literally.** The module holds the five slices as literals (keyed R44-98,
   R44-101, R44-102, R44-104, R44-118), and the questions are built from them. The test holds each
   span byte-equal to `q11_quote(item)`, sliced from HEAD, and to the pinned literal. Building
   questions from `q11_quote` at import would make the equality test circular and would run git
   at import. Also added: `Q11_SOURCE` (item -> source block), `_SELECTION` and
   `_R44_104_ANCHORS`.
9. **Extra assertions inside the four new tests.** These go beyond the plan text:
   - the delegation text sits under its R44-95 heading;
   - each Q11 question holds exactly one QUOTE_BEGIN and one QUOTE_END;
   - the four Question-line slices start with `**Question:**`, and the file has no `## R44-118`
     heading;
   - each Q11 question starts with `<pick>, an orchestrator pick under R44-95 ` and ends with the
     question line;
   - the QR44 sentence appears only in the four QR44 items;
   - the non-exempt sweeps equal leg c's three;
   - `set(QUESTIONS) == set(ITEM_IDS)`.
10. **Layout of a Q11 question.** The lead sentence(s), then a newline, QUOTE_BEGIN, a newline, the
    slice, a newline, QUOTE_END, a newline, and `Ratify or reopen this pick?`. The plan names the
    parts in this order without fixing the separators.
11. **Five-line disarm record.** The plan says disarming one member makes leg (a) fail naming that
    member. This was measured by disarming that member's sweep in the test module's SWEEPS: the
    helper then reports leg a and leg b for that member. It is recorded alongside the
    removed-from-tuple hit counts.

## Known Stubs

None.

## Threat Flags

None. No network, src, scripts or schema surface. T-51-10..T-51-19 are enforced by the tests
named in the plan's threat register, all present and passing.

## S7 and baseline at return

`sha256sum CLAUDE.md` `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`; both
protected paths ` M`; `git show HEAD:CLAUDE.md | sha256sum`
`615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`; `SC4=0`. After the Task 3
commit, porcelain 269 (N0 plus this uncommitted SUMMARY, the stated exception), `EXIT=0` for
pyproject/src/schemas/contracts/.gitignore, conftest count 0, and Phase 46 modules, src and scripts
unchanged since P0 (`EXIT=0`).

## Self-Check: PASSED

The three created files exist; commits `2d36c0f01d`, `a83ffb5c62` and `37bf9988b8` are in history.
