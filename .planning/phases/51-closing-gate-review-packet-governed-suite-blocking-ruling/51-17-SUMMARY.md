---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 17
subsystem: closing-gate
tags: [gap-closure, ruling-chain, merge-files, blob-pin, revert-rule]
requires: [51-16]
provides:
  - FIRST_PARENT_FILES_ARMED branch in _commit_row (two-tree diff against parent 1)
  - RECORD_BLOB_PIN_ARMED, record_blob_problems, _record_blob_pin_problems, RECORD_BLOB_PIN_PROBLEM
  - FREEZE_ON_REVERT_ARMED, REVERT_PAST_F_ARMED, record_ruled_in_history, RULED_ONCE_FREEZE_PROBLEM, REVERT_PAST_F_PROBLEM
affects: [51-18, 51-08]
key-files:
  modified:
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements: [HGATE-04, HTST-04]
completed: 2026-11-08
---

# Phase 51 Plan 17: merge first-parent files, record blob pin, unread-F revert rule Summary

`_commit_row` now lists a merge's files as the two-tree diff against its first parent (5 paths for
25d92e4717, 0 at P0). An armed rule pins the record's blob at HEAD to the blob R committed. A
ruled record reverted to the skeleton is refused when F is unreadable, absent, or read from after
every touch. Each rule has an in-memory monkeypatch leg. The two stale "not examined" lines carry
additive correction comments. No line was removed from either Python file.

## Baseline

- P0 `e9b78be7b4c67433b9fe46fbfe2ef901d7e6028e`; N0 `268`.
- S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Ruling lines (header-scoped `awk | grep -cxF`):
  - `R2 C2`: `1`
  - `Merge files`: `1`
  - `R2 warns`: `1`
  - `R2 info`: `1`
  - `Revert F`: `1`
- Pre-registered figures, all reproduced at P0:
  - anchors by content;
  - file sizes 1921 and 1255 lines, LF only, 34 `def test_`;
  - record history: one commit, 4863889d0d, holding the skeleton (`NOT_PERFORMED`);
  - `freeze_commit()` None, `committed_ruling_problems()` `[]`;
  - packet: 3723 lines, sha256 7852f4ed...7099, 101 citations of `60da90c117`, 1 line quoting `a83ffb5c62`;
  - B2 proof: both lines as registered;
  - shard-6 margin 15;
  - `git rev-list --count 4863889d0d^..HEAD` printed 60 (the plan said 50 at planning and more at P0).

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 | 79e919910a | test(51-17): merge files against the first parent; the record at HEAD is R's blob (R51-42, CR51R2-C2) |
| 2 | 6d3dd632da | test(51-17): a ruled record reverted with an unread F is refused; I4 corrections (R51-43, R51-44, CR51R2-W2, CR51R2-I4) |

Each commit's name-status lists exactly these four files, all M:
- `51-RED-OBSERVATIONS.md`
- `51-REVIEW-PACKET.md`
- `tests/test_v61_closing_gate.py`
- `tests/v61_closing_gate.py`

Numstat from P0 to 6d3dd632da:

| File | Added | Removed |
|------|-------|---------|
| `51-RED-OBSERVATIONS.md` | 91 | 0 |
| `51-REVIEW-PACKET.md` | 101 | 101 |
| `tests/test_v61_closing_gate.py` | 142 | 0 |
| `tests/v61_closing_gate.py` | 94 | 0 |

`git diff --quiet P0 HEAD -- src scripts tests/v61_closing_packet.py tests/test_v61_closing_packet.py tests/test_run_service_store_gates.py tests/suite_shards.json tests/suite_estimates.json` gives `EXIT=0`.

## Merge 25d92e4717 (read at P0, git 2.54.0.windows.1)

- Parents `c7b48edbd0` and `e2c6d5693b`.
- The one-commit diff-tree prints 0 lines.
- The two-tree diff against parent 1 prints 5 paths:
  - `.planning/STATE.md`
  - `.planning/lanes/LaneD.md`
  - `.planning/lanes/README.md`
  - `.planning/phases/06-d8-gate-closure/06-SECURITY.md`
  - `tests/test_d8_closure_records.py`
- `-m --first-parent` prints 26 lines, 22 distinct (not used).
- `_commit_row(MERGE_COMMIT)` lists 5 files armed and 0 (`frozenset()`) disarmed.

## RED and GREEN

**Task 1 RED** (stubs, insertions (a) and (b) absent): `2 failed in 1.93s`.
- Merge test: `assert merge[2] == MERGE_FIRST_PARENT_FILES` failed with `frozenset() == frozenset({...})`.
- Pin test: its pure plant failed, `[] == ['R d4d4d4d4d4: ...']`.

**Task 1 GREEN:**
- the two node ids: `2 passed in 15.06s`;
- the whole gate file: `36 passed in 35.03s`;
- the five-node verify: `5 passed in 19.98s`.

**Task 2 RED** (stub `record_ruled_in_history` returning False, (a) and (b) absent): `1 failed in 2.05s`, at `assert g.record_ruled_in_history() is True`.

**Task 2 GREEN:**
- the node id: `1 passed in 19.09s`;
- the whole gate file: `37 passed in 35.41s`;
- `grep -c '^def test_'` prints `37`;
- line 997 is the P0 text and line 998 holds `CR51R2-I4`.

**B2 proof after Task 2:** `SKELETON armed-names-4863889d0d True disarmed []` and `RULED armed-names-4863889d0d True disarmed []`, unchanged.

## Packet

- Re-rendered twice by `write_packet()`, with `p.blob_at` rebound for `("HEAD", GATE_RELATIVE_PATH)` to the disk bytes.
- Final packet: 3723 lines, sha256 `8a28d041977115f6cd1d887e6b0bb893791e21dc08446e83ca0f44e67bd44c0f`.
- The 101 lines cite `tests/v61_closing_gate.py at 1adc060f17`. Numstat from P0 is `101	101`.
- `render_packet()` equalled the packet bytes (`True`) after both commits.

## Post-commit runs (after 6d3dd632da)

- `tests/test_v61_closing_packet.py`, whole file, in the background: `30 passed in 367.88s (0:06:07)`. **T = 367.88 s**, against 333.31 s at cc59134546.
- `51-ITEMS-CHECK.py.txt` printed `PROBLEMS 0` in all three modes: default, `--packet-table` and `--packet`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 8.17s` before the commit and `8 passed in 6.92s` after it.
- `51-SHARD-FLOOR-PROBE.py.txt`: `shard-6 recorded 1735 floor 1723 margin 12`.
- ruff on both Python files printed `All checks passed!`. Both files: 0 CR, ASCII only, no tab, longest line 100.

## S7 and porcelain

- `CLAUDE.md` sha256 is `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- Its HEAD blob is `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`.
- `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` gives `SC4=0`.
- `CLAUDE.md` and `tests/demo3_run_request_draft.py` both show ` M`; neither was staged.
- Porcelain is 268 after each commit and 269 with this SUMMARY.

## Deviations (reported, not ruled on)

1. In Task 1 RED, the blob-pin test failed first on its pure plant (`record_blob_problems(SIM_R, b"a", b"b")`), the test's first assertion, not on the git-leg pin line the plan names.
2. In Task 2, the executor wrote the full implementation first, saved it to a scratch backup, and hand-edited the module back to the stub state for RED, rather than writing stubs first.
3. The new tests carry things the plan does not name:
   - `test_the_record_at_head_is_the_blob_r_committed` has one extra assertion: with `RECORD_BLOB_PIN_ARMED` False, the pure plant gives `[]`.
   - The merge test uses local tuples `one_commit` and `two_tree` and a local `refused`, and it asserts parents and files as two separate assertions.
4. The I4 comment wording in the module is `# CR51R2-I4 (R51-44): "not examined" is superseded; every later touch is, R51-42 pins the blob.`, shortened to fit 100 columns.
5. The Task 1 packet re-render (a git-reading Python process, not pytest) ran while the background whole-gate-file run was alive.
6. The executor stopped after Task 2 RED, when an interrupted response hit hard rule 10. It left porcelain at 270 with the module in the stub state.
7. At that stop, `51-17-SUMMARY.md` was not written.
8. The orchestrator relayed a resumption, and the executor resumed from the stop. The implemented module was written back from `p51-17-gate-t2-impl.bak` with `cp`, sha256 `2b8b7848...35d7` confirmed.
9. The line-length regression test ran before the Task 2 commit, as the resumption instruction asked, and again after it, as S8 asks.
10. The packet test file took T = 367.88 s, against the 330 s the dispatch gave and 333.31 s at cc59134546.
11. The `EXIT=0` printed after each items-check mode is the exit code of a piped `tail`. The result was read from the `PROBLEMS 0` line.
12. The Task 2 ledger section records the stop and the resumption only as "resumed on the orchestrator's instruction". It quotes no ruling text, per template rule 10.

## Self-Check: PASSED

The commits 79e919910a and 6d3dd632da exist, and the four modified files are present at HEAD.
