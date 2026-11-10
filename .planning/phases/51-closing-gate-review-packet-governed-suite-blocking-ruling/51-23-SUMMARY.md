---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 23
subsystem: closing-gate review packet (records only)
tags: [gap-closure, packet, review-ids, critical-fix-pairs, R51-81, R51-82, R51-83, R51-84, R51-85]
requires: ["51-22"]
provides:
  - "packet Disclosures subsection `### Unfixed Phase 51 review ids` (26 rows, derived from committed records)"
  - "test_the_unfixed_review_ids_are_listed_with_their_rulings"
  - "51-REVIEW-FIX.md (7 Critical -> fix-commit rows)"
  - "51-REVIEW-FIX-CHECK.py.txt (the check 51-08 Task 1 runs; --self-test 16/16)"
affects: ["51-08 Task 1 preconditions (R51-81 amendment; Critical fix-commit pairs)", "code review round 8"]
tech-stack:
  added: []
  patterns: ["render-time derivation from committed records (_first_commit_holding / slice_quote / through)", "independent literal id->ruling map in the test (R51-84 B2)"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt
  modified:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-10
  tasks: 2
  files: 6
---

# Phase 51 Plan 23: Unfixed review ids in the packet; Critical fix-commit pairs Summary

The packet's Disclosures section now ends with the 26 unfixed Phase 51 review ids, each with its
review file, its accepting or deferring ruling and that ruling's kind, read at render time from the
committed review and rulings records and pinned by a new test; `51-REVIEW-FIX.md` pairs the 7
Criticals with their fix commits, and the committed check 51-08 Task 1 runs confirms both against
HEAD (`PROBLEMS 0`). Agent-prepared record; it rules on nothing.

## Start

- P0 `5906583666fec70cac70907c447c1149b2518be2` (R51-85); N0 `268`.
- S1: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7: `sha256sum CLAUDE.md` `0555b210...3d7ee2`; HEAD blob `615e609a...0e433da9cb1`; `SC4=0`; both
  developer files ` M`. `git diff --quiet HEAD -- tests/v61_closing_gate.py
  tests/test_v61_closing_gate.py` `EXIT=0`.
- Authority lines (T-51-283), each printed `1` at the start of Task 1 and again at the start of
  Task 2 (P0 `ea4fef40ef`): the R51-83 heading; the developer instruction line; `51-23 is
  packet-only and records-only` in R51-83; the R51-81 option line; the R51-82 option line; Task 2's
  `writes 51-REVIEW-FIX.md ...` line in R51-83.
- Anchors (module 1582/1583/2128, test file 2632) matched as whole lines; P0 packet sha256
  `565e3335...d474cf6d1` as pre-registered; 38 `def test_` in the packet test file.

## Commits

| Task | Commit | Message |
|---|---|---|
| 1 | `ea4fef40ef` | test(51-23): the unfixed Phase 51 review ids listed in the packet with their rulings (R51-81, R51-82, R51-83) |
| 2 | `c1e4c2e2cc` | docs(51-23): each Phase 51 Critical paired with its fix commits; the check 51-08 Task 1 runs (R51-83) |

`git show --name-status --format= HEAD` after Task 1: M the module, the test file, the packet, the
ledger. After Task 2: A `51-REVIEW-FIX.md`, A `51-REVIEW-FIX-CHECK.py.txt`, M the ledger. Porcelain
`268` after each commit; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`
`EXIT=0` after each.

## Task 1

- **RED** (blocks appended, the two `render_disclosures_section` lines not inserted, packet not
  re-rendered): `tests/test_v61_closing_packet.py::test_the_unfixed_review_ids_are_listed_with_their_rulings`
  `1 failed in 17.55s`, first failing line
  `>       assert section.endswith("\n\n" + "\n".join(listed))`,
  `tests\test_v61_closing_packet.py:2703: AssertionError` (the pre-registered assertion; no
  ImportError/NameError/AttributeError/collection error).
- After insertion: module sha256 `384480201c6c9eadb72d901cb14f52c7bb29598614eb9c8000636feca8fb26e3`,
  test file `b0a25dc5542ef569013dccfab1b310d216420e19e31546421b2fb59e158ebe63` (both as
  pre-registered).
- **Render** (`p.write_packet()`, no rebinding, 16.5 s): 3756 lines, sha256
  `b8a71f5646205e712edff718ffcf14a550e461be43e63a62645e68c968e619a0`, 0 CR,
  `p.packet_problems(text)` `[]`; numstat `33 0`; one hunk `@@ -299,0 +300,33 @@`.
- **GREEN** (the six verify node ids): `6 passed in 158.30s (0:02:38)`.
- Ruff on both edited Python files: `All checks passed!`; no line over 100 columns.
- Ledger section `## 51-23 Task 1 -- unfixed review ids in the packet (R51-81, R51-83)`: +82 lines,
  the 26 rows byte-identical to the packet's (`grep -c '^- `CR51'` on the ledger 0 -> 26).

### Post-commit runs (one process at a time)

1. Byte check `p.render_packet().encode('utf-8') == p.PACKET_PATH.read_bytes()`: `True`.
2. Whole packet test file: `39 passed in 353.36s (0:05:53)` (T = 353 s).
3. Whole gate test file: `38 passed in 27.94s`.
4. `tests/test_lint_line_length_regression.py`: `8 passed in 6.96s`.
5. Items check: default `PROBLEMS 0`, `--packet-table` `PROBLEMS 0`, `--packet` `PROBLEMS 0`, each
   exit 0.
6. B2: `ok 'SKELETON armed-names-4863889d0d True disarmed []'`, `ok 'RULED
   armed-names-4863889d0d True disarmed []'`, `SELF-CHECK OK`, exit 0. B3: `ok 'PRE differs True
   raises none'`, `ok 'POST differs True raises none'`, `ok 'CONTROL raises SuiteStateError'`,
   `SELF-CHECK OK`, exit 0.
7. Floor probe:

   ```text
   shard-1 recorded 46 floor 8 margin 38
   shard-2 recorded 1493 floor 758 margin 735
   shard-3 recorded 1151 floor 790 margin 361
   shard-4 recorded 1497 floor 896 margin 601
   shard-5 recorded 1305 floor 806 margin 499
   shard-6 recorded 1735 floor 1728 margin 7
   ['shard-6']
   ```

8. The four rehearsals (51-19 W6, 51-20, 51-21, 51-22): each exit 0, ending `REHEARSAL OK`, and
   each output byte-compared (`cmp`, CR stripped) equal to § Pre-registered's lines (`SAME` x4); no
   LOST, PREFIX or GROWN line changed.
9. `git diff --quiet P0 HEAD -- src schemas scripts .gitignore tests/v61_closing_gate.py
   tests/test_v61_closing_gate.py tests/suite_shards.json tests/suite_estimates.json
   $PH/51-CHECKPOINT-CLOSING-GATE.md $PH/51-RULINGS-EXECUTE.md $PH/51-ITEMS-CHECK.py.txt
   $PH/51-18-B2-SELFCHECK.py.txt $PH/51-18-B3-SELFCHECK.py.txt $PH/51-19-W6-REHEARSAL.py.txt
   $PH/51-20-REHEARSAL.py.txt $PH/51-21-REHEARSAL.py.txt $PH/51-22-REHEARSAL.py.txt` `EXIT=0`.
   `grep -c '^def test_'`: packet test file 39, gate test file 38. The inserted-line grep `1`; packet
   `^- `CR51`` `26`; `### Unfixed Phase 51 review ids` `1`; 0 CR in the three files.

## Task 2

- Both files written from § Planned text (Task 2): `51-REVIEW-FIX.md` 51 lines sha256
  `8ea6900775b0c193bdb0b821a3e4248c7244257df739d22b78f04f110579ef57`; `51-REVIEW-FIX-CHECK.py.txt`
  331 lines sha256 `098f495f870346563b07a2ce5477dc250d746358802a3c649bde165fae816398`; both
  ASCII, LF, 0 CR. `grep -c '^| CR51' 51-REVIEW-FIX.md` `7`.
- Ruff on the check: `All checks passed!`.
- Self-test (before the commit), exit 0, equal to § Pre-registered's seventeen lines:

  ```text
  ok fix clean: []
  ok fix Critical row missing: ["the rows [] are not the Criticals ['CR51-C9']"]
  ok fix short hash: ['CR51-C9: aaaaaaaaaa is not a full commit hash']
  ok fix unknown commit: ['CR51-C9: dddddddddd is not a commit']
  ok fix commit not reachable: ['CR51-C9: bbbbbbbbbb is not reachable from HEAD']
  ok fix subject names neither: ['CR51-C9: the subject of cccccccccc names neither the id nor a row ruling']
  ok fix ruling not a heading: ['CR51-C9: R51-999 is not a heading of 51-RULINGS-EXECUTE.md']
  ok fix closing round not later: ['CR51-C9: 51-REVIEW.md is not a later committed review round']
  ok unfixed clean: []
  ok unfixed ledger row missing: ["the ledger's 51-23 rows are not the packet's rows"]
  ok unfixed id not a review heading: ['CR51-I7: no `### CR51-I7: ` heading in 51-REVIEW.md']
  ok unfixed ruling not a heading: ['CR51R2-W9: R51-999 is not a heading of 51-RULINGS-EXECUTE.md']
  ok unfixed row dropped from packet and ledger: ['the listed ids are not the 2 pinned ids in order']
  ok unfixed wrong ruling in packet and ledger: ['CR51-I9: listed under R51-991, pinned under R51-990']
  ok unfixed list absent from packet and ledger: ['the packet holds no unfixed list', 'the listed ids are not the 2 pinned ids in order']
  ok unfixed duplicate row in packet and ledger: ['an unfixed id is listed twice', 'the listed ids are not the 2 pinned ids in order']
  SELF-TEST 16/16
  ```

- Ledger section `## 51-23 Task 2 -- Critical fix commits (R51-83)`: +46 lines, no line starting
  ``- `CR51``.
- Post-commit default run at HEAD `c1e4c2e2cc`, unpiped, exit 0, equal to § Pre-registered's ten
  lines:

  ```text
  PAIR CR51-C1 2e14f34eec 964c729494
  PAIR CR51-C2 6bda261a9c
  PAIR CR51-C3 6bda261a9c
  PAIR CR51R2-C1 3def60c227 2693b17c2d
  PAIR CR51R2-C2 79e919910a
  PAIR CR51R5-C1 1419eedb09 d245c6a8bd
  PAIR CR51R6-C1 d245c6a8bd
  CRITICALS 7
  UNFIXED 26
  PROBLEMS 0
  ```

- `git diff --quiet ea4fef40ef HEAD -- tests src scripts schemas $PH/51-REVIEW-PACKET.md
  $PH/51-RULINGS-EXECUTE.md` `EXIT=0`.

## Per-file numstat, plan P0 `5906583666` to HEAD `c1e4c2e2cc`

| File | Added / Removed | Hunks | sha256 at HEAD |
|---|---|---|---|
| `tests/v61_closing_packet.py` | 170 / 0 | 2 | `384480201c6c...26e3` |
| `tests/test_v61_closing_packet.py` | 127 / 0 | 1 | `b0a25dc5542e...be63` |
| `$PH/51-REVIEW-PACKET.md` | 33 / 0 | 1 | `b8a71f564620...19a0` |
| `$PH/51-RED-OBSERVATIONS.md` | 128 / 0 (82 + 46) | - | - |
| `$PH/51-REVIEW-FIX.md` | 51 / 0 (new) | - | `8ea6900775b0...ef57` |
| `$PH/51-REVIEW-FIX-CHECK.py.txt` | 331 / 0 (new) | - | `098f495f8703...6398` |

No line removed from any file. The ledger has 0 lines starting `**HTST-04 tick commit:** ` or
`**Newest review round:** `. HTST-04 is not ticked here.

## Deviations from Plan

Reported, never ruled on.

1. **Rulings file size at start (known difference, dispatch-sanctioned, not a stop).** The plan
   measured `51-RULINGS-EXECUTE.md` at 155708 bytes / 1973 lines at 4d681513f8. At P0 `5906583666`
   it was 156850 bytes / 1989 lines: only R51-85 had been appended (append-only, ASCII, LF). Every
   authority line printed `1`, N0 was `268`, and every other pinned figure reproduced, including
   the four rehearsals that read the rulings files (unchanged outputs) and the check's ten lines.
2. **How the planned texts reached disk.** The planned texts were not retyped. A scratch script
   (`p51-23-ex-prep.py`) extracted the six fenced blocks of § Planned text from the committed plan
   bytes. `p51-23-ex-edit.py` and `p51-23-ex-task2-write.py` (both written with the Write tool)
   then appended, inserted or wrote them: ASCII encode first, then a temp file, then `os.replace`.
   Every resulting sha256 equals § Pre-registered, which is the plan's exactness check. For the two
   new Task 2 files, this replaces the plan's "with the Write tool".
3. **Process-check form.** The plan's text has `ps -W | grep -i "hayes-verify" | grep -ic
   "pytho[n]"`. The dispatch prompt names `ps -W | grep -i venv | grep -ic "pytho[n]"`, and that
   form was used before every launch. It printed `0` each time.
4. **Sequential chaining.** Some post-commit steps were chained inside one background command, one
   process after another, never concurrently: the gate file and the line-length test; B2, B3 and
   the floor probe; the four rehearsals. Each had its own output file and final line.

No auto-fix (Rules 1-3) was needed; no stop condition fired; no existing line, assertion, test,
constant, gate-module line or skeleton changed.

## Notes for code review round 8

File list (never the git-diff fallback): `tests/v61_closing_packet.py`,
`tests/test_v61_closing_packet.py`, `$PH/51-REVIEW-PACKET.md`, `$PH/51-REVIEW-FIX.md`,
`$PH/51-REVIEW-FIX-CHECK.py.txt`, `$PH/51-RED-OBSERVATIONS.md`. Commits `ea4fef40ef`, `c1e4c2e2cc`.

- **Differences from the orchestrator's pre-registered disposition table** (from the plan's
  § Before this plan starts):
  - CR51-I1 is listed as deferred under R51-25, a developer selection, with the kind read from
    R51-25's own selection line; the table had "ruled by: UNCLEAR".
  - Each Critical row lists only the commits made for that id. Class-residual commits (3def60c227,
    2693b17c2d, cc59134546, 4e9803e2ef under CR51-C1; 79e919910a under CR51-C3; cc59134546 and
    4e9803e2ef under CR51R2-C1) are named in `51-REVIEW-FIX.md` § Notes or belong to their own ids.
  - The table's FIXED / SUPERSEDED-CLOSED classes are not used.
- **Known limits:**
  - The list covers rounds 1-7 only. A round-8 unfixed Warning or Info changes the pinned
    `UNFIXED_IDS`, so it needs its own ruling and a new packet-only gap plan.
  - A round-8 Critical turns `51-REVIEW-FIX-CHECK.py.txt` red until a row is added (it fails
    closed).
  - `51-08-PLAN.md` is not edited; R51-81 amends how its Task 1 is read.
- **I-R2-1 (R51-85, carried):** T-51-292's wording says the new test "undoes its one rebinding".
  It has two rebindings: the local `pytest.MonkeyPatch()` undone in `finally`, then checked by
  `assert p.UNFIXED_REVIEW_IDS is rows`; and the fixture rebinding undone by
  `monkeypatch.undo()`, then checked by `assert p.unfixed_review_lines() == listed`. This is
  wording only.
- `51-REVIEW-FIX.md`'s five table lines are over 100 columns. This is expected: the 100-column
  rule names the Python files only (R51-84 I1).

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: tests/v61_closing_packet.py, tests/test_v61_closing_packet.py, $PH/51-REVIEW-PACKET.md,
  $PH/51-RED-OBSERVATIONS.md, $PH/51-REVIEW-FIX.md, $PH/51-REVIEW-FIX-CHECK.py.txt (shas above).
- FOUND: commits `ea4fef40ef`, `c1e4c2e2cc` on `planning/aa4-d8-milestone`.
- This SUMMARY is written and not committed (the orchestrator commits it). Porcelain is N0 + 1.
