---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 15
subsystem: closing-gate
tags: [gap-closure, governance-tests, review-packet, ruling-claims, selfkey]
requires: ["51-14"]
provides:
  - "USED_FORMS_ARMED, used_form_lines (CR51-W2 part 1)"
  - "QUALIFIER_WORDS, QUALIFIER_WORDS_ARMED, qualifier_word_problems (CR51-W2 part 2)"
  - "UNBOUND_RULING_CLAIMS, RULING_CLAIM_DISCLOSURE, ruling_claim_problems (CR51-W2 part 3, R51-38)"
  - "selfkey_outcome_problems (CR51-W5, R51-39)"
affects: ["51-08", "51-11"]
key-files:
  modified:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-08
  tasks: 2
  files: 4
---

# Phase 51 Plan 15: forms in use, qualifier words, ruling claims pinned and disclosed, SELFKEY bound by test Summary

CR51-W2 and CR51-W5 are fixed additively under R51-24, R51-38 ("Pin and disclose (Recommended)")
and R51-39 ("Bind by test (Recommended)"). Both tasks are committed. No existing line of either
Python file is removed (W1).

P0 `9c6f7f90e9`, N0 `268`.

## Commits

- `f26fa33a3f` test(51-15): only outcome forms in use are blanked; each qualifier pins its word
  (R51-24, CR51-W2). M ledger, M `tests/test_v61_closing_packet.py`, M `tests/v61_closing_packet.py`.
- `df0ca4ce08` test(51-15): ruling claims bound or pinned and disclosed; the SELFKEY outcome
  follows the C1 fix (R51-24, CR51-W2, CR51-W5). M ledger, M packet, M both Python files.

Numstat P0..HEAD: ledger `128 0`, packet `2 0`, `tests/test_v61_closing_packet.py` `220 0`,
`tests/v61_closing_packet.py` `71 0`.

## The two rulings read first (T-51-133)

Each header-scoped `awk | grep -cxF` command printed `1`: R51-38 under `W2 claims`, R51-39 under
`W5 render`.

## RED and GREEN

- Task 1 RED (stubs): `2 failed in 0.71s`. The first test fails on `assert 145 == 58`, which is
  its count assertion and comes before the plant. The plant against the same stub was shown in
  memory (`plant problems under stub []`). The second test fails on its plant (`assert 0 == 1`).
- Task 1 GREEN (four node ids): `4 passed in 104.37s (0:01:44)`. Whole file after `f26fa33a3f`:
  `27 passed in 192.78s (0:03:12)`.
- Task 2 RED (stubs): `2 failed in 7.24s`. Each test fails on its leg assertion.
- Task 2 GREEN (two new node ids, before the commit): `2 passed in 14.07s`. After `df0ca4ce08`,
  the verify (five node ids, background) gave `5 passed in 50.77s`, and the whole file
  (background) gave `29 passed in 176.37s (0:02:56)`.

## Figures

- The pre-registered figures reproduced at P0. ID_OUTCOMES has 216 rows (150/55/11).
  `pinned_form_lines()` holds 145 lines and `used_form_lines()` 58. Seven qualifiers are unused.
  Every row obeys QUALIFIER_WORDS.
- Claim counts: 45 claims; 19 bound by a selection line, 10 by a named ruling, 16 unbound. The 16
  are pinned in UNBOUND_RULING_CLAIMS.
- Store gates: 14 + 33 = 47 plants, all refused. With R5 and the attribute allowlist disarmed,
  exactly the 11 A_OPEN plants are open. The store is clean. `2e14f34eec` carries the
  `test(51-12): ` subject.
- Packet: 3723 lines, sha256 `7852f4edbcd66bd433aa98d907f94ebbf2aab7df94cd400d352e3000de077099`.
  The render equals the packet on disk and at HEAD.
- Items check: `PROBLEMS 0` in the default, `--packet-table` and `--packet` modes.
- ruff: clean. Line-length regression: `8 passed in 3.08s`. `grep -c '^def test_'`: `29`.
- Floor probe after the commit: shard-3 `margin 371`.
- The `git diff --quiet P0 HEAD -- src scripts tests/v61_closing_gate.py ...` check printed
  `EXIT=0`.

Disclosure sentence as committed:

Some outcome lines carry a claim that their quoted source does not tie to a selection line or to a named ruling block; the packet tests list each such id, so no further claim of that kind can be added unseen.

## For 51-08 (W8): a figure to re-measure, not a result

T = 176.37 s, from this plan's post-commit whole-file run. CR51-I1 projection:
3074.73 + 176.37 = 3251.10 s. Margin: 3600 - 3251.10 = 348.90 s.

## Deviations (reported, not ruled on)

1. Ordering (R51-37). The plan runs the whole packet file before each commit. Here each whole-file
   run was made after its commit, against that commit. Task 1's whole-file `27 passed` is
   therefore recorded in the Task 2 ledger section, not the Task 1 one. Task 2's verify and
   whole-file run come after its commit and are recorded here, not in the ledger.
2. Task 1's verify (104 s) ran in the foreground, under a 500 s timeout. The rule for runs over
   one minute is `run_in_background`. Every later run over one minute was backgrounded.
3. Task 1 RED: the first test failed on its count assertion (145 == 58), not on the plant
   assertion. The plant failure against the stub was shown in memory by scratch
   `p51-15-t1-plant-red.py`.
4. The ledger records the two ruling checks as their command outputs (`1`, `1`) and cites
   R51-38 and R51-39 by id. It does not copy the selection lines, because template rule 10 says a
   ledger never holds a developer ruling. The plan text asks for "the two ruling lines".
5. Additive helpers beyond the plan's names, all in the appended test-file block: `_store_gates`
   (holds the function-level import, so the test can monkeypatch the same module object),
   `_head_names`, `_quote_body`, `claim_bindings`, CLAIM_QUALIFIERS, CLAIM_RULING_ID_RE,
   SELECTION_LINE_MARK, SELFKEY_RULE_MARKER and SELFKEY_RULE_PLAN. In the module, the helper
   `_qualifier_word` builds QUALIFIER_WORDS.
6. `render_disclosures_section` gained two inserted lines (a comment and the `lines +=` line).
   The plan says "a line ..., with a comment".

## Scratch paths (S14)

The threat rows whose Mitigation Plan cites a scratchpad path: none. T-51-129..T-51-139 cite
tests, commands and the committed `51-SHARD-FLOOR-PROBE.py.txt` only. The scratch scripts
(`p51-15-measure.py`, `p51-15-t1-plant-red.py`, `p51-15-bytecheck.py`,
`p51-15-selfkey-probe.py`, `p51-15-disclosure-sweep.py`, `p51-15-write-packet.py`,
`p51-15-append.py`) are supporting evidence only.

## Self-Check: PASSED

Both commits exist. The four modified files are committed. This SUMMARY is left for the
orchestrator to commit.
