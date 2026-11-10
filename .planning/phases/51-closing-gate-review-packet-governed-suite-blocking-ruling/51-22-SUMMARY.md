---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 22
subsystem: closing-gate tests (v6.1)
tags: [gap-closure, CR51R6-W1, R51-75, R51-76, R51-77, R51-78, HGATE-01, HGATE-04]
requires: ["51-21"]
provides:
  - "prefix allowlist for ruling-block headings (PREFIX_RULING_HEADING_ARMED, prefix_names_other_ruling_id)"
  - "record-pin mechanism removed (51-20 SKELETON_BLOB_IDS / SKELETON_PIN_ARMED / skeleton_blob_id and tests; 51-21 C1 elif and test)"
  - "51-22-REHEARSAL.py.txt (HEAD, LOST, PREFIX, LIMIT, RULED, GROWN)"
affects: [51-08, 51-11, code review round 7]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-22-REHEARSAL.py.txt
  modified:
    - tests/test_v61_closing_packet.py
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-20-REHEARSAL.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-21-REHEARSAL.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "R51-78 (agent pick under the unattended instruction, filed by the orchestrator): the 51-22 rehearsal's pass count is 6, not the plan's 7"
metrics:
  completed: 2026-11-09
  tasks: 2
---

# Phase 51 Plan 22: CR51R6-W1 prefix allowlist and R51-76 record-pin removal Summary

A ruling block now opens only at a heading whose text before its first `(`, ` -- ` or
`, header` names no other ruling id, whatever joins the ids. Separately, the 51-20/51-21
record-pin mechanism is removed exactly as R51-76 authorized, which puts the record back on
51-19's fail-closed rule. The CR51R4-W1 limit is accepted and shown by the LIMIT line.

## Starting point and commits

- **Starting point:** P0 `3110d5ec08`, N0 `268`. S1 printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- **Authority lines:** all five printed `1`: two for R51-75 (Task 1) and three for R51-76
  (Task 1 and Task 2).
- **Commits:**
  - `a353d7d0ed` `test(51-22): a ruling block does not open at a heading whose prefix names another
    ruling (R51-75, CR51R6-W1)`. It touches the packet test file (M) and the ledger (M).
  - `6e09c36734` is the orchestrator's R51-78 filing (rulings file only, +20/-0). It was not
    made by this executor.
  - `d245c6a8bd` `test(51-22): remove the record-pin mechanism (R51-76); correct stale comments;
    trim the 51-20/51-21 pin legs`. It touches the gate module, the gate test file, the packet,
    the 51-20 and 51-21 rehearsals and the ledger (all M), plus the 51-22 rehearsal (A).

## Task 1 (CR51R6-W1)

- **RED:** the clause was written as its two comment lines only, with the block appended. The
  test failed with `1 failed in 11.81s` at `>           assert bindings() == armed`
  (`At index 1 diff: 'named' != 'unbound'`).
- **GREEN:** the five verify node ids gave `5 passed in 65.40s (0:01:05)`.
- **Lint:** ruff printed `All checks passed!`.
- **Shape:** numstat `173	0` in 2 hunks; 38 `def test_`; the inserted clause occurs once.
- **Post-commit checks:**
  - the whole packet test file gave `38 passed in 273.08s (0:04:33)`;
  - the line-length test gave `8 passed in 3.15s`;
  - the floor probe gave shard-3 `margin 362`.

## Task 2 (R51-76)

- **Range hashes:** all 15 quoted ranges matched their plan sha256 at P0. They were checked with
  the plan's `awk | sha256sum` commands and again inside the removal script.
- **Removal audit:** a post-commit audit (`p51-22-ex-removed-audit.py`) found every line removed
  P0..HEAD inside a quoted range. The packet's 101 removed lines are all `tests/v61_closing_gate.py
  at 0fd8a9e43c` citations. The audit printed `PROBLEMS 0`.
- **Numstat P0..HEAD:**

| File | Added / Removed | Hunks |
|---|---|---|
| `tests/test_v61_closing_packet.py` | 173 / 0 | 2 |
| `tests/v61_closing_gate.py` | 4 / 22 | 4 |
| `tests/test_v61_closing_gate.py` | 0 / 271 | 1 |
| `$PH/51-20-REHEARSAL.py.txt` | 3 / 24 | 7 |
| `$PH/51-21-REHEARSAL.py.txt` | 3 / 21 | 7 |
| `$PH/51-REVIEW-PACKET.md` | 101 / 101 | 101 |
| `$PH/51-RED-OBSERVATIONS.md` | 168 / 0 | 1 |
| `$PH/51-22-REHEARSAL.py.txt` | 269 / 0 (new) | 1 |

- **Removed-name grep:** it printed exactly the three kept comment lines.

```text
tests/v61_closing_gate.py:2011:    # from 51-20 a blob in SKELETON_BLOB_IDS does not; "a ruled form" in the two texts means that.
tests/v61_closing_gate.py:2037:    # Correction (CR51R5-I2, R51-72): "not the skeleton" excludes a 51-20 SKELETON_BLOB_IDS blob
tests/v61_closing_gate.py:2038:    # (while SKELETON_PIN_ARMED); record_ruled_in_history counts it if TOUCHED_HISTORY_RULED_ARMED.
```

- **Other greps:**
  - `prior.simulate\|EXPECTED_SIM_LINE` counts `0` in each trimmed rehearsal;
  - `# Correction (R51-76)` counts 2 in the gate module and 1 at line start in each rehearsal.
- **Lint:** ruff printed `All checks passed!` on the two gate files and on the three rehearsals.
- **Packet:** the re-render gave numstat `101	101`. The new citation is
  `tests/v61_closing_gate.py at ec4ed8f081`, which equals `git hash-object`. The packet is 3723
  lines, sha256 `565e33350db2ada30db56b2bb93869ba966d0e3a8fbe00b4a4d9604d474cf6d1`. After the
  commit the render byte check printed `True`.
- **GREEN:**
  - the whole gate test file gave `38 passed in 25.65s`;
  - the four verify node ids gave `4 passed in 17.26s`.
- **B2:** `ok 'SKELETON armed-names-4863889d0d True disarmed []'`, then
  `ok 'RULED armed-names-4863889d0d True disarmed []'`, then `SELF-CHECK OK`; exit 0.
- **Post-commit checks:**
  - the whole packet test file gave `38 passed in 269.15s (0:04:29)`, so **T = 269.15 s** for
    51-08;
  - the items check printed `PROBLEMS 0` in its default, `--packet-table` and `--packet` modes,
    each exit 0;
  - B3 printed `ok 'PRE differs True raises none'`, `ok 'POST differs True raises none'`,
    `ok 'CONTROL raises SuiteStateError'` and `SELF-CHECK OK`;
  - the line-length test gave `8 passed in 3.42s`;
  - the floor probe gave shard-6 `margin 7` (floor 1728) and shard-3 `margin 362`.

### Rehearsals (verbatim)

51-19 (read-only), exit 0:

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

Trimmed 51-20, exit 0:

```text
HEAD test_a_ruling_block_opens_only_at_its_own_heading passed
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_its_own_heading passed
GROWN rulings +14 own ['### R51-59, header "R3 warns"'] coarse 3 pair unbound split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

Trimmed 51-21, exit 0. It was run again after R51-78 was filed, and the output was
byte-identical:

```text
HEAD test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-97, header "rehearsal one"'] pair unbound coarse 2 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

51-22 after the R51-78 correction, exit 0. The first run, with `len(results) == 7`, printed the
same eleven lines and then `REHEARSAL FAIL`, exit 1:

```text
HEAD test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
PREFIX changed [] lost []
LIMIT head [False, False] re-rendered [True, True]
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-997, header "rehearsal one"'] pair unbound coarse 2 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

## Developer's files

- CLAUDE.md sha256 is `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`. The
  HEAD blob is `615e609ad7988ff8...`. `SC4=0`.
- CLAUDE.md and `tests/demo3_run_request_draft.py` are both ` M` and were never staged.
- STATE.md is unchanged against HEAD.
- Porcelain is 268 after both commits, and 269 with this SUMMARY uncommitted.

## Deviations from Plan (reported, not ruled on)

1. **The stop on the rehearsal count.**
   - The plan says the 51-22 rehearsal passes on "exactly seven test lines", printing thirteen
     lines.
   - The legs it specifies run six tests (HEAD 1, RULED 2, GROWN 3), and its own listed output
     has six test lines and twelve lines in all.
   - Written as planned, the rehearsal printed every pre-registered line exactly, then
     `REHEARSAL FAIL`, exit 1.
   - The executor stopped and reported before committing Task 2.
   - The orchestrator filed **R51-78**, an agent pick under the unattended instruction, at
     `6e09c36734`.
   - The correction, in `$PH/51-22-REHEARSAL.py.txt` only: line 254 `len(results) == 7` became
     `== 6`, and docstring line 26 "exactly seven" became "exactly six". Nothing else changed.
   - It was then re-linted and re-run (`REHEARSAL OK`, exit 0), and the 51-21 rehearsal was
     re-run (output identical) before the commit.
2. **The plan-literal unchanged-path check reads `EXIT=1`.** Task 2's acceptance check
   `git diff --quiet a353d7d0ed HEAD -- ... $PH/51-RULINGS-EXECUTE.md` gives `EXIT=1`. The only
   cause is the orchestrator's R51-78 append (`20	0`). Without the rulings file the same check
   gives `EXIT=0`.
3. **The Write tool rewrote an escape in a scratch copy.** In the executor's scratch copy of the
   Task 1 block, the Write tool turned the `"\u2013"` escape into a literal en dash. The edit
   script took its text from the plan bytes instead, so the committed file keeps the escape and is
   ASCII.
4. **The floor probe prints an extra line.** After the six margins it prints a trailing
   `['shard-6']` line, both before Task 2 (margin 4) and after it (margin 7).
5. **The edit scripts wrote temp files beside their targets.** Each wrote a `*.p51-22-tmp` file
   before `os.replace` (S14). None remains.
6. **One CR probe was misleading.** A Git Bash `od -c | grep -c '\\r'` probe printed a
   non-zero count. Raw-byte checks in Python show 0 CR in every edited file.
7. **There were no denials.**

## Notes for review round 7 (from the plan's § Before this plan starts)

- **Kept, as used elsewhere or not plainly part of the mechanism:**
  - `_record_blob_pin_problems` and `record_blob_problems` (51-17);
  - `import hashlib`, which the CLAUDE.md digest check also uses;
  - `re`, `sys`, `packet` and `Final` in the gate test file;
  - the names the 51-19 tests and rehearsal use (`_all_accept_at_today`, `RECORD_COMMIT`,
    `_committed_over_a_simulated_chain`, `_record_ruled_over_a_skeleton_history`,
    `TOUCHED_HISTORY_RULED_ARMED`, `record_touched_in_history`, `simulate`).
- **Historical records that name the removed tests were not edited:** the 51-20 and 51-21 plans,
  summaries and reviews, R5 and R6, revision 1 of this plan, and the ledger.
- **Count lines:** the rehearsal count lines were replaced (7 to 3 and 7 to 4), as R51-77 confirmed.
- **Shard records:** `tests/suite_shards.json` was not edited. Shard-6's recorded `collected` of
  1735 is now 3 above what pytest collects, so the margin rose from 4 to 7. 51-08 re-measures it.
- **Not built:** R51-75's C1 allowlist and its I3 comments (superseded by R51-76). CR51R6-I1, I2
  and I4 stay accepted.

## Self-Check: PASSED

- **Files:** the 51-22 rehearsal and every modified path are present at HEAD.
- **Commits:** `a353d7d0ed` and `d245c6a8bd` are in the log.
