---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 19
subsystem: closing-gate tests (store gates, gate module, packet claim readers)
tags: [gap-closure, review-round-3, HTST-04, HGATE-04, HGATE-01]
requires: [51-18]
provides:
  - match_class_problems, the starred-getattr leg, plant-text digests, the block-check test (W1-W3)
  - record_touched_in_history and the W5 clause; the W6 test on a simulated chain; I5 comment
  - related named binding, wide claim sweep, anchored and Hold-excluding selection (W4, W7, I3)
affects: [51-08, 51-11, code review round 4]
tech-stack:
  added: []
  patterns: [in-memory legs via monkeypatch, SourceFileLoader without bytecode, simulated git chain]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-19-W6-REHEARSAL.py.txt
  modified:
    - tests/test_run_service_store_gates.py
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  started: "2026-11-09 ~12:08 local"
  completed: "2026-11-09 13:29 local"
  tasks: 3
  commits: 3
---

# Phase 51 Plan 19: Code review round 3 gap closure (CR51R3-W1..W7, I3, I5) Summary

This plan adds an armed match-class rule, a leg for the starred-getattr clause, digest pins on all
five plant tuples and a test that runs the committed block check. A record whose history holds any
non-skeleton blob now counts as ruled. The revert test reads a simulated history and chain, and a
committed rehearsal proves it under a full, valid ruled chain after HEAD. A `named` claim must be
carried by its own ruling's block, any qualifier that cites a ruling is swept, and a `Hold for me`
line no longer counts as a selection. Only the four authorized W6 lines were removed.

Run in manual mode per R51-64, as the dispatch prompt states. Sequential, no worktree.

## P0, N0, rulings read

- P0 `b51468ad83`; N0 `268`. S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Ruling lines (T-51-193), each printed `1`: `R3 warns` (Tasks 1, 2, 3), `R3 info` (Tasks 2, 3),
  `W6 scope` (Task 2).

## Commits

| Task | Commit | Name-status |
|------|--------|-------------|
| 1 | `4e9803e2ef` | M `$PH/51-RED-OBSERVATIONS.md`, M `tests/test_run_service_store_gates.py` |
| 2 | `3a7fbef7a2` | A `$PH/51-19-W6-REHEARSAL.py.txt`, M `$PH/51-RED-OBSERVATIONS.md`, M `$PH/51-REVIEW-PACKET.md`, M `tests/test_v61_closing_gate.py`, M `tests/v61_closing_gate.py` |
| 3 | `8ae0453853` | M `$PH/51-RED-OBSERVATIONS.md`, M `tests/test_v61_closing_packet.py` |

## Numstat P0..HEAD (removed column against the authorized list)

```text
160	0	$PH/51-19-W6-REHEARSAL.py.txt          (new)
160	0	$PH/51-RED-OBSERVATIONS.md             (0, append only)
101	101	$PH/51-REVIEW-PACKET.md                (101 101, as authorized)
280	0	tests/test_run_service_store_gates.py   (0; 2 hunks)
117	4	tests/test_v61_closing_gate.py          (4, exactly P0 1355, 1383, 1389, 1395)
283	0	tests/test_v61_closing_packet.py        (0; 3 hunks)
26	0	tests/v61_closing_gate.py               (0)
```

`tests/v61_closing_packet.py` is byte-unchanged (`git diff --quiet P0 HEAD` exit 0).

## The W6 lines (old, new)

```text
-    assert g.record_ruled_in_history() is False
+    assert _record_ruled_over_a_skeleton_history() is False
-        assert g.committed_ruling_problems() == expected, label
+        assert _committed_over_a_simulated_chain() == expected, label
-    assert g.committed_ruling_problems() == control
+    assert _committed_over_a_simulated_chain() == control
-    assert g.committed_ruling_problems() == control
+    assert _committed_over_a_simulated_chain() == control
```

P0 1370-1372 and 1397 are unchanged at the same line numbers.

## RED and GREEN

| Task | RED | GREEN |
|------|-----|-------|
| 1 | `4 failed in 1.39s` (foreground; each on its own assertion) | `6 passed in 3.81s` |
| 2 | `1 failed in 0.90s` (at `record_touched_in_history() is True`) | `4 passed in 13.76s` |
| 3 | `2 failed in 6.61s` (background) | `4 passed in 21.54s` |

Whole files: store gates `125 passed in 25.52s`; gate `38 passed in 21.93s`; packet after Task 2
`33 passed in 207.62s (0:03:27)`; packet after Task 3 `35 passed in 222.19s (0:03:42)`.
**T (packet test file, last background run, for 51-08): 222.19 s.** Line-length test after each
commit: `8 passed in 5.61s`, `8 passed in 3.48s`, `8 passed in 2.96s`. Lint: `All checks passed!` on
each edited Python file.

## W1/W2 plants, digests, block check

- Plant bytes: `pos_match_args_globals_remove` `134f0685...7c9d2` (358), `pos_match_args_folded`
  `6a359dc2...f4fde` (321), `getattr_starred_default` `c8c0440f...8a8fe` (99); all as registered.
- Store 904 lines; `match_class_problems(store) == []`; alone 17/19 and 13/15; appended 922/924 and
  918/920; refusers `frozenset()` and `_reach_r2_appended == []` for both; hit among the nine:
  exactly `match_class_dunder_globals`, `match_class_globals_remove`; none of the 47 R51-27 plants.
- Starred: refusers `{"rule"}`; rule with the os line `['line 3: getattr name None is not pinned']`,
  alone line 2, appended line 908; leg gives `[]`/`frozenset()` and the nine rule lists unchanged.
- Digests: ATTRIBUTE_READ_PLANTS (9) `370bfb1c...2c127`; NAMESPACE_REACH_PLANTS (14)
  `80bbf9ff...3fd`; NAMESPACE_ALLOWLIST_PLANTS (33) `696f030d...7319d`; MATCH_CLASS_PLANTS (2)
  `8c6ad962...0495`; ATTRIBUTE_READ_STARRED_PLANTS (1) `5e0ed229...356a3`; weakened `c9491b33...d438`.
  All as registered.
- `test_the_block_check_binds_the_round_two_plant_text` passes (in the GREEN 6 and the whole file).
  Block check script: `BLOCK-MATCH 3/3`, `SWEEP-MATCH 6/6`, `PROBLEMS 0`, exit 0. Reach check:
  plain `PROBLEMS 0`, `--self-test` `SELF-TEST 2/2`, `--attribute-reads` `PROBLEMS 0`,
  `--attribute-reads --self-test` `SELF-TEST-R2 2/2`, each exit 0.

## W5

`test_a_reverted_malformed_record_is_held_as_ruled` passes. For MALFORMED and the extra-blank form it
asserts touched/ruled True and exactly the unreadable, absent, past-F and control lists. With the
TOUCHED_HISTORY_RULED_ARMED leg it asserts ruled False, `[]` for each of the three cases and the same
control. PERFORMED stays ruled under the leg. The B2 self-check's two `ok` lines are unchanged
(`armed-names-4863889d0d True disarmed []`).

## Rehearsal output (verbatim, exit 0; same at the closing checks)

```text
HEAD test_a_reverted_record_with_an_unread_f_is_refused passed
HEAD test_a_reverted_malformed_record_is_held_as_ruled passed
HEAD test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
HEAD test_the_record_at_head_is_the_blob_r_committed passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_reverted_record_with_an_unread_f_is_refused passed
SIM test_a_reverted_malformed_record_is_held_as_ruled passed
SIM test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
SIM test_the_record_at_head_is_the_blob_r_committed passed
REHEARSAL OK
```

Scratch control: the P0 text of the 51-17 test under the same SIM printed `failed at line 1355
assert g.record_ruled_in_history() is False`, and at HEAD it passed.

## W4, W7, I3 figures (asserted by the GREEN tests)

Related bindings: 45 rows, 19 selection / 8 named / 18 unbound. Named: `R50-17`, `R50-18`, `R50-25`,
`CR50R2-W1`, `CR50R2-I2`, `T-50-114`, `T-50-115`, `T-50-122`. Unbound: the 18 registered ids in
ID_OUTCOMES order. The keys equal `swept_claim_bindings()`'s. RELATED_NAMED_ARMED cleared gives
exactly the CR50R3-W1 and CR50R3-I3 `pinned as unbound, but bound (named)` lines. There are 40
qualifiers, 4 of which match: the three CLAIM_QUALIFIERS and ORCHESTRATOR_PICK. The four registered
qualifiers are selected wide and not by the old rule; `approved by the owner` is not selected. X-1..X-3
give old `[]`, three related messages, and `[]` with the wide flag cleared. The Hold strict binding is
`unbound`, plus R50-30 `named`. `claim_bindings` and `swept_claim_bindings` stay 19/10/16. The R99-01
block plants give False/False/True armed, and each leg gives True.

## Packet

sha256 `dd17b1a328d0dc7df524e1c6ff02182bcca7a166bd9cd4ce740dd70393064b15`, 3723 lines,
`render_packet()` equal `True` (after Task 2 and at close). The 101 changed lines all move
`tests/v61_closing_gate.py at 1adc060f17` to `8ea9841b26`. Items check: `PROBLEMS 0`, exit 0, in
the default, `--packet-table` and `--packet` modes (after Task 2 and at close).

## Counts, self-checks, margins

- Collected `def test_`: 41 / 38 / 35 (the whole-file runs read 125, 38 and 35 passed).
- B2 self-check: two `ok` lines, `SELF-CHECK OK`, exit 0. B3 self-check: three `ok` lines,
  `SELF-CHECK OK`, exit 0.
- Floor probe at close: shard-6 `recorded 1735 floor 1728 margin 7`; shard-3 `recorded 1151 floor
  786 margin 365`; shards 1, 2, 4, 5 margins 38, 735, 601, 499.
- Quiet diff P0..HEAD over src, scripts, `tests/v61_closing_packet.py`, the shard files and the four
  `$PH` check scripts: `EXIT=0`. The ledger has 0 lines starting `**HTST-04 tick commit:** ` or
  `**Newest review round:** `.
- S7: CLAUDE.md sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`;
  both developer paths ` M`; HEAD blob `615e609a...` (`615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`);
  `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` exit 0.
- Porcelain after each commit: 268. At return it is 269, the extra entry being this uncommitted SUMMARY.

## Deviations (reported, not ruled on)

1. **W5 clause position.** The clause text is exactly as specified
   (`if TOUCHED_HISTORY_RULED_ARMED and record_touched_in_history():` / `return True`, with a
   CR51R3-W5 / R51-59 comment). It sits between P0 lines 2010 and 2011, ahead of the loop, not
   between P0 2014 and 2015. At the specified position ruff reported `SIM103 Return the condition
   directly`. Inlining would have removed P0 line 2015, which is not authorized, and
   `test_the_only_ruff_suppression_is_the_documented_one` refuses noqa. The function's result is
   unchanged in kind: True when either predicate holds. The key-link pattern still matches.
2. **Acceptance count.** `git diff -U0 P0 HEAD -- tests/test_v61_closing_gate.py | grep -c -F '+
   assert _record_ruled_over_a_skeleton_history() is False'` prints `2`, not the registered `1`. The
   second line is the final assertion of `test_a_reverted_malformed_record_is_held_as_ruled`, which
   Task 2(e) specifies ("After `monkeypatch.undo()`: `_record_ruled_over_a_skeleton_history() is
   False`"). The P0 1355 replacement occurs once, at line 1355.
3. **Order of Task 1's post-commit checks.** The block check, the reach check's four modes and the
   floor probe were not run straight after Task 1's commit. They ran after Task 2's post-commit
   checks, with the store-gate file unchanged since `4e9803e2ef`. Shard-6 `margin 8` was therefore
   not measured at Task 1. Task 2 added one `def test_` to shard-6 and the measured margin was then
   7. The first reach-check pass was piped through `tail`, so it was re-run unpiped for its exit
   codes (each 0).
4. **Added names not in the frontmatter's provides list.** `WEAKENED_PLANT_SOURCE` and
   `_weakened_attribute_read_plants` (store-gate file) hold the reviewer's weakened plant, which
   two tests share. `_binding_counts` (packet test file) counts bindings for both new tests. All
   three are additive.
5. **W1 test extra assertion.** `test_a_positional_class_pattern_is_refused_by_the_match_class_rule`
   also asserts `namespace_attribute_read_problems(appended) == []` per plant. This is the
   registered "the existing rule on the appended text is `[]`".
6. **Rehearsal lint tidy before the commit.** A ruff pass over the script read via stdin gave
   BLE001 and SIM102. Before the first run, the `except` was narrowed to `AssertionError` (the
   form the plan specifies) and two nested `if`s were joined. The script is `.py.txt` and outside
   the repository's lint surface.
7. **Scratch control run.** Not in the plan: a scratch probe ran the P0 text of the 51-17 test
   under the rehearsal's SIM, from a copy in `$SP/p51-19-p0/`, and reproduced the planner's
   reference failure at line 1355.

## Residuals for review round 4 (as the plan names them)

- A qualifier with no ruling id and no `ruled`/`ruling` (for example `approved by the owner`) stays
  unselected.
- A selection line of another ruling inside a quoted span (CR51R3-I3's second half) is not addressed.
- CR51R3-I1, I2 and I4 stay accepted as recorded (R51-60).

## Known Stubs

None.

## Self-Check: PASSED

The created file `$PH/51-19-W6-REHEARSAL.py.txt` exists. Commits `4e9803e2ef`, `3a7fbef7a2` and
`8ae0453853` are on the branch (`git log b51468ad83..HEAD`).
