---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 14
subsystem: closing-gate
tags: [gap-closure, governance-tests, review-packet, freeze-facts]
requires: ["51-13"]
provides:
  - "render_packet_from, head_inputs, disk_inputs (CR51-W3)"
  - "FREEZE_READERS_ARMED, freeze_reader_problems (CR51-I4)"
  - "STRICT_FREEZE_ARMED, strict_freeze_problems, freeze_due_problems, FREEZE_CONDITION_LINE (CR51-W4)"
  - "EMS_COUNT_DISCLOSURE (CR51-I5)"
affects: ["51-15", "51-08", "51-11"]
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

# Phase 51 Plan 14: HEAD-only packet binding, F readers, strict freeze facts, EMS disclosure Summary

Both tasks are committed (`5a6a035950`, `08081ced24`). Task 2 first stopped before its commit,
under template rule 14 / S11. The pre-commit whole-file run read `1 failed, 24 passed in 189.54s
(0:03:09)`, while the plan registered `25 passed`. Ruling R51-35 ("Commit, then re-run after
(Recommended)") then reordered the end of Task 2. After the commit, the whole file reads
`25 passed in 186.17s (0:03:06)`.

## Task 2 after R51-35

The steps ran in this order:

1. The Task 2 ledger section was appended. It cites the stop and R51-35 by id. The ledger
   numstat P0..HEAD is `117 0`; the file is LF, ASCII, with 0 CR.
2. `p.write_packet()` was run again. `git diff --numstat -- $PH/51-REVIEW-PACKET.md` gave `4	0`,
   and `render_packet()` equalled the packet on disk (`True`).
3. The items check gave `PROBLEMS 0` in the default, `--packet-table` and `--packet` modes (exit 0
   each). The line-length regression test gave `8 passed in 3.18s`. ruff gave `All checks passed!`.
4. Commit `08081ced24`, "test(51-14): strict freeze facts, due at F; the EMS count disclosed
   (R51-24, R51-25, R51-35, CR51-W4, CR51-I5)":

   ```text
   M	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
   M	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
   M	tests/test_v61_closing_packet.py
   M	tests/v61_closing_packet.py
   ```

5. The whole packet test file was run in the background against the commit:
   `25 passed in 186.17s (0:03:06)`.

Checks after the commit:

- Line-length regression test: `8 passed in 2.83s`.
- The render matches the packet on disk and at HEAD (`True`, `True`).
- Porcelain is `269` (N0 + this SUMMARY).
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gives `EXIT=0`.
- The P0..HEAD diff on src, scripts, the gate module and its test, and the shard and estimate
  files gives `EXIT=0`.

Numstat P0 `263ad8aa0e`..HEAD:

```text
117	0	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
4	0	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
204	0	tests/test_v61_closing_packet.py
207	0	tests/v61_closing_packet.py
```

The test file at P0 is a byte prefix of HEAD (`True 0`). The module is not a byte prefix, because
the plan inserts lines inside it; it still has 0 removed lines. The packet sha256 is
`0e5919be24efd2de67264afe21e42e449874b1fab6db2bb06b8d7ac170339909`, 3721 lines.

S7 after the commit:

- `sha256sum CLAUDE.md` prints `0555b210...a7d3ee2`.
- The HEAD blob is `615e609a...0f7b0e433da9cb1`.
- `SC4=0`.
- CLAUDE.md and `tests/demo3_run_request_draft.py` both show ` M`.

## Baseline

P0 `263ad8aa0e`; N0 `268`. S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
These pre-registered figures reproduced: 21 `def test_`; packet 3717 lines, sha256
`198577e6c7234fcf23f8d55ce0f979cbf29bafe98d2db7f46a1a7b646ade722f`; reviews `50-REVIEW.md`
(critical 1), `-R2` (critical 2) and `-R3` (critical 0, no `blocker:` line); R3 was added by
`00c6504ab1207060199a960c15b4bb29f81b3735`, which is in `git rev-list 5e125e911c`; the tick is in
`git rev-list HEAD`; the measurement and mismatch records are absent at HEAD and on disk.

## Commit

`5a6a035950` test(51-14): the committed packet is the render of the committed inputs; the two
readers of F agree (R51-24, R51-25, CR51-W3, CR51-I4)

```text
M	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
M	tests/test_v61_closing_packet.py
M	tests/v61_closing_packet.py
```

Numstat P0..HEAD: `39 0` ledger, `108 0` test file, `89 0` module. Both files at P0 are byte
prefixes of HEAD (`True 0`). The packet is unchanged P0..HEAD (`EXIT=0`). `render_packet()` equals
the packet on disk and at HEAD (`True`). The line-length regression test gave `8 passed in 2.66s`.

## Task 1 RED / GREEN / B3

- RED (stubs): `2 failed in 1.51s`. Each test failed on its own assertion: `assert b'# Phase 51
  ..._R44_118.**\n' == b''` and `assert [] == ['F readers d...515151515151']`.
- GREEN: `2 passed in 33.36s`. Verify, 3 node ids: `3 passed in 33.79s`.
- B3 proof (scratch `p51-14-b3.py`): `PRE differs True raises none`, `POST differs True raises
  none`, `CONTROL raises SuiteStateError`.
- ruff on both files: `All checks passed!`.

## Task 2 before the stop (as measured then)

- RED (strict and due stubs, before `write_packet()`): `2 failed in 1.00s`. The failures were
  `assert [] == ['freeze: 51-...<n>).md file']` and `assert 0 == 1` (disclosure count).
- In memory, `packet_problems` gives `[]` for FREEZE_CONDITION_LINE alone, for
  EMS_COUNT_DISCLOSURE alone and for the whole rendered packet.
- After `p.write_packet()`, `git diff --numstat -- $PH/51-REVIEW-PACKET.md` gives `4	0`. The packet
  is 3721 lines, sha256 `0e5919be24efd2de67264afe21e42e449874b1fab6db2bb06b8d7ac170339909`.
- Whole file, in background: `1 failed, 24 passed in 189.54s (0:03:09)`. The failed test is
  `test_the_committed_packet_is_the_render_of_the_committed_inputs` at `assert packet_blob ==
  p.render_packet_from(**inputs).encode("utf-8")` (`At index 21036 diff: b'#' != b'T'`).
  All four new tests apart from that one passed, and so did all 21 existing tests, including the
  positive Phase 50 freeze leg.
- Measured after the stop (scratch `p51-14-stopcheck.py`, read only): every HEAD input equals its
  disk input. The render of the HEAD inputs equals the packet on disk (`True`) and does not equal
  the packet at HEAD (`False`). `render_packet()` equals the packet on disk (`True`).
- Items check: `PROBLEMS 0` in all three modes (exit 0 each).
- Floor probe: `shard-3 recorded 1151 floor 776 margin 375`. `grep -c '^def test_'` gives `25`.
- ruff on both files: `All checks passed!`.

The sentences, as committed in `08081ced24`:

- EMS_COUNT_DISCLOSURE: `The EMS records count every line that git status prints for the EMS
  tree, so modified, staged and untracked paths are counted together, not untracked paths alone.`
- FREEZE_CONDITION_LINE: `The two facts are recorded only once the newest review round reports
  no finding of the top severity (D51-03).`

## Deviations (reported, none ruled on)

1. **The stop, and the reordering under R51-35.** The plan runs the whole packet file before
   Task 2's commit and expects `25 passed`. Task 1's HEAD-only test compares the HEAD packet with
   a render of the HEAD inputs by the working-tree module, so before the commit it fails: the
   result was `1 failed, 24 passed in 189.54s`. The executor stopped. R51-35 ordered commit first,
   then the run. The new order was: ledger, re-render, items check and lint, commit, then the
   whole-file run (`25 passed in 186.17s`). The verify step's five node ids were not run as a
   separate background run after the commit; all five are inside the post-commit whole-file
   `25 passed`.
2. **Unnamed additions.** Module: `_head_text`, `_git_lines`, `_FRONT_SEVERITY_KEYS`. Test file:
   `W3_ABSENT_PATH`, `_ems_equal_record`, `STRICT_TICK`, `STRICT_ADDED`, `STRICT_CLEAN`, `_strict`.
   The dicts returned by `head_inputs` and `disk_inputs` also carry `repository_root`.
3. **`_git_lines` uses the uncached `packet46._run_git`.** `packet46._git` (used by `_git_out`) is
   `functools.cache`d, and its own comment restricts it to calls naming a fixed object. The calls
   `ls-tree HEAD`, `rev-list HEAD` and `log ... HEAD` name HEAD.
4. **Where the tick comes from.** `strict_freeze_problems` has no tick parameter in the plan's
   signature, so it takes the tick from `tick_ancestry[0]`, the first line of `git rev-list
   <tick>`. The `added_in` check gives at most one problem, testing None first, then equal to the
   tick, then not in the ancestry.
5. **The final `return problems` of `freeze_fact_problems` is now unreachable.** The inserted
   `return strict_freeze_problems(...)` comes before it, and the plan requires that the line stay.
6. **Lint fix.** Two implicit string concatenations, one in the module and one in the test file,
   were wrapped in parentheses (ISC004). This was done in the scratch sources before the files
   were rebuilt.
7. **Extra assertion.** `test_the_ems_count_is_disclosed` also asserts
   `_problems(p.EMS_COUNT_DISCLOSURE) == []`.
8. **Line-length regression run after Task 1's commit.** S8 requires it. The plan names it only
   for Task 2.

## Threat rows citing a scratchpad path (S14)

- T-51-117: its Mitigation Plan cites `$SP/p51-14-b3.py`, the B3 proof. That script is not
  committed under `$PH`.

## For later plans

- 51-08 (W8, a figure to re-measure, not a result): T = 186.17 s, from pytest's final line in the
  post-commit background run (`25 passed in 186.17s (0:03:06)`). The projection is
  3074.73 + 186.17 = 3260.90 s, a margin of 339.10 s. The pre-commit run with 1 failure took
  189.54 s; it is superseded.
- Shard-3 floor margin is 375 (`recorded 1151 floor 776`).

## Self-Check

Commits `5a6a035950` and `08081ced24` exist on `planning/aa4-d8-milestone`. This SUMMARY is
uncommitted; porcelain is 269. `p51-14-b3.py` is not committed (R51-36, orchestrator).

## Self-Check: PASSED
