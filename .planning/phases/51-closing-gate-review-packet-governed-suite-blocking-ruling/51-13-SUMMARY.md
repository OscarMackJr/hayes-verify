---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 13
subsystem: closing-gate
tags: [gap-closure, governance-tests, checkpoint-record, ruling-chain]
requires: ["51-12"]
provides:
  - "rehearsal_problems (CR46-01 ported; CR51-C2)"
  - "LATER_RECORD_RULE_ARMED / SKELETON_REVERT_RULE_ARMED, reverted_record_problems (CR51-C3)"
  - "MORE_RUN_ACTION_WORDS, wider_action_hits, question_action_hits (CR51-I3)"
  - "open_after_ruling (CR51-I6)"
affects: ["51-14", "51-15", "51-08", "51-11"]
key-files:
  modified:
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-08
  tasks: 2
  files: 4
---

# Phase 51 Plan 13: Phase 46 restored for the record and the ruling chain Summary

A record at HEAD carrying a rehearsal mark (the synthetic date, an out-of-window date or the
REHEARSAL_TEXT tag) now turns the gate file red. Every commit after R that changes the record is
now a chain problem, and a ruled record reverted to the skeleton at HEAD is refused. The run-action
word list is wider and also sweeps QUESTIONS. `open_after_ruling` names the Reopen and Fix-later
ids. All changes are additive, apart from the two R51-23 assertion edits. The packet was
re-rendered to cite the new gate blob.

## Baseline

P0 `f6fd7b8566`; N0 `268` (full porcelain). S1 printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. Pre-registered figures reproduced:
gate module blob `eb8bef2a79`, packet 3717 lines, sha256 `9616483c...a21a`, 101 citations of
`tests/v61_closing_gate.py at eb8bef2a79`, and 24 commits from the record's parent to the planning
HEAD `3ec725e0d4`. At P0 the chain is 36 commits, and `4863889d0d` is still the only commit touching
the record.

## Commit

`6bda261a9c` test(51-13): Phase 46 restored for the record and the ruling chain; wider no-action
words; open-after-ruling ids (R51-23, R51-25, CR51-C2, CR51-C3, CR51-I3, CR51-I6)

```text
M	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
M	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
M	tests/test_v61_closing_gate.py
M	tests/v61_closing_gate.py
```

## The two R51-23 edits, as made

`git diff --numstat f6fd7b8566 HEAD`:

```text
92	0	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
101	101	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
195	2	tests/test_v61_closing_gate.py
159	0	tests/v61_closing_gate.py
```

These are the `-` lines of `git diff -U0 f6fd7b8566 HEAD -- tests/test_v61_closing_gate.py`, with
the `--- a/` header line left out. They are exactly the "before" lines of Edit B and Edit A:

```text
-    assert _sim_problems([*_sim_chain(), later]) == []
-        assert _record_check_problems(form) == [], name
```

Edit A was replaced by the plan's two lines (`_committed_record_problems(form, rehearsal=True) ==
[]` and `_committed_record_problems(form) != []  # CR46-01 restored (R51-23)`). Edit B was replaced
by the plan's comment line plus `!= []`.

## RED and GREEN

- Task 1 RED (stub `rehearsal_problems` returning `[]`): `3 failed, 1 passed in 0.86s`. All three
  failures were the tests' own assertions (`assert [] != []` at :1102, :1124, :1058).
- Task 1 GREEN: `4 passed in 1.00s`.
- Task 2 RED, in memory (`p51-13-red2.py`, `pytest.MonkeyPatch()` undone in `finally`). Each of
  LATER_RECORD_RULE_ARMED, SKELETON_REVERT_RULE_ARMED and WIDER_ACTION_RULE_ARMED was disarmed, and
  `open_after_ruling` was stubbed. Each named test then failed on its own AssertionError, and passed
  again once restored. The lines are verbatim in the ledger.
- Gate file whole: `34 passed in 12.70s` before the commit and `34 passed in 12.60s` after it.
  `grep -c '^def test_'` gives 34.

## B2 proof (`p51-13-b2.py`)

```text
SKELETON armed-names-4863889d0d True disarmed []
RULED armed-names-4863889d0d True disarmed []
```

## Packet

- Render output: `gate disk blob 60da90c117`,
  `packet lines 3717 sha256 198577e6c7234fcf23f8d55ce0f979cbf29bafe98d2db7f46a1a7b646ade722f`.
- `git diff --numstat f6fd7b8566 HEAD -- $PH/51-REVIEW-PACKET.md` gives `101	101`. With the blob id
  masked, the removed and added lines are equal in order.
- `PACKET_PATH.read_bytes() == render_packet().encode('utf-8')` after the commit: `True`.
- `tests/test_v61_closing_packet.py`, run in background: `21 passed in 142.96s (0:02:22)`.
- Items check: `PROBLEMS 0` in the default, `--packet-table` and `--packet` modes (exit 0 each).
- `git diff --quiet f6fd7b8566 HEAD -- src scripts tests/v6_closing_gate.py
  tests/v6_closing_packet.py tests/v61_closing_packet.py tests/test_v61_closing_packet.py
  tests/suite_shards.json tests/suite_estimates.json` gives `EXIT=0`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 2.79s`.
- Floor probe: `shard-6 recorded 1735 floor 1717 margin 18`.

## W4 disclosure

Three correction comments were added, and the lines they correct stay in place (0 lines removed):

- after the `ruling_commit_problems` docstring:
  `# Correction (CR51-C3, R51-23): a commit after R that changes the record is a problem.`
- after the `committed_ruling_problems` docstring:
  `# Correction (CR51-C3, R51-23): a skeleton at HEAD after a ruled record is a problem.`
- after test line 997:
  `# Correction (CR51-C3, R51-23): commits after R that change the record are examined.`

## For the orchestrator

- **W6 (the second half of CR51-I6).** 51-11 cannot be edited. Its dispatch prompt must therefore
  carry `g.open_after_ruling(text)` beside `closed_ids`, and quote both id sets from the ruled
  record.
- **W8 (for 51-08; a figure to re-measure, not a result).** T is 142.96 s, the packet file's time
  from pytest's final line in this plan's background run. The CR51-I1 projection is
  3074.73 + 142.96 = 3217.69 s, a margin of 3600 - 3217.69 = 382.31 s.

## Deviations (reported, none ruled on)

1. **Unnamed test-file additions.** The appended test block adds things the plan does not name: a
   helper `_all_accept_at_today(name)`, and the constants `SIM_EXTRA_2`, `RECORD_COMMIT`,
   `PLANTED_WIDER_DESCRIPTION` and `CLOSED_ID_COUNTS`. All are additive, and no existing name
   changed.
2. **Task 2 RED was taken in memory.** The plan names a RED only for Task 1. For Task 2 I took the
   RED in memory with a scratch script: the flags were disarmed, and `open_after_ruling` was stubbed
   with MonkeyPatch. Nothing was edited on disk.
3. **Question plant.** For the "planted question line with `launched`", I used
   `monkeypatch.setitem(g.QUESTIONS, "CR49", ... + "\nWhich one was launched?")`. This is in
   memory only, and `undo` restores it.
4. **I6 single-item check.** It runs over all 25 items, where the plan says one item. Every
   item's second offered label maps to FIX_LATER or REOPENED, and the test asserts that too.
5. **Tabs in the ledger.** The new ledger section holds 5 tab characters, from verbatim `numstat`
   output. The ledger had held none before; other phases' RED ledgers do hold tabs. It is LF-only
   and ASCII, and 0 lines were removed.
6. **ruff format.** `ruff format --check` reports that both edited Python files "would be
   reformatted". Every reported hunk is in pre-existing lines. The files were not formatted, and
   `ruff check` is clean.
7. **S14 and the scratchpad scripts.** T-51-107 cites `$SP/p51-13-b2.py`. S14 says a scratchpad path
   never counts as a mitigation script, but `$PH/*.py.txt` is not in this plan's permitted paths,
   so the B2, render and Task 2 RED scripts are not committed. Their outputs are in the ledger.
   This conflict is for the developer.
8. **Duplicated skeleton comparison.** `committed_ruling_problems` now compares against the skeleton
   twice: in the new armed branch, and in the original line, which is kept unedited. When disarmed,
   the original line returns `[]` as before.
9. **Leftover temp entries.** `.pytest-temp` holds leftover entries
   (`test_a_namespace_bound_in_a_cl0`, ...). Porcelain is unchanged at 268.

## Known Stubs

None.

## Self-Check: PASSED

- Commit `6bda261a9c` exists and lists exactly the four files.
- `def rehearsal_problems` and `def open_after_ruling` are in `tests/v61_closing_gate.py`.
- `def test_the_record_at_head_carries_no_mark_of_a_rehearsal` is in
  `tests/test_v61_closing_gate.py`.
