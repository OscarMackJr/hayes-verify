---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 21
subsystem: v6.1 closing gate tests
tags: [gap-closure, CR51R5-C1, CR51R5-W1, CR51R5-I2, R51-72]
requires: [51-20]
provides:
  - "test_a_pinned_blob_holding_a_ruling_line_is_refused"
  - "test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling"
  - "$PH/51-21-REHEARSAL.py.txt"
affects: [51-08]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-21-REHEARSAL.py.txt
  modified:
    - tests/test_v61_closing_packet.py
    - tests/test_v61_closing_gate.py
    - tests/v61_closing_gate.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-09
  tasks: 2
---

# Phase 51 Plan 21: Code review round 5 gap closure (CR51R5-C1, W1, I2) Summary

The pin check now refuses a pinned record blob holding any ruling line, whatever its headings
(C1). A ruling block no longer opens at a heading that lists a second ruling id by `,` or `and`
(W1). The stale `record_touched_in_history` docstring has a correction comment beside it (I2).
All of it is additive: no existing line was removed outside the packet's 101/101 re-render.

## Start

- P0 `cfdf361dea`, N0 `268`. S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- The three authority lines (T-51-238) printed `1` before each task.
- P0 anchors (packet test 1930/1931/2280, gate test 1547/1548/1549/1695, gate 2034/2035) all
  matched as whole lines.

## Commits

- `b6ce2ca269` test(51-21): a ruling block does not open at a heading that lists a second ruling
  (R51-72, CR51R5-W1). Files: M ledger, M `tests/test_v61_closing_packet.py`.
- `1419eedb09` test(51-21): the pin check refuses a pinned blob holding a ruling line; I2
  correction (R51-72, CR51R5-C1, CR51R5-I2). Files: A `51-21-REHEARSAL.py.txt`, M ledger, M
  `51-REVIEW-PACKET.md`, M `tests/test_v61_closing_gate.py`, M `tests/v61_closing_gate.py`.

## Task 1 -- W1

- RED (the clause as comment lines only, stub returning False): `1 failed in 1.43s`. The first
  assertion was `AssertionError: ('## R45-05 and R45-06 (one call, two questions), after the
  pre-freeze code review', 'R45-05')`.
- GREEN (4 verify node ids, background): `4 passed in 90.97s (0:01:30)`.
- Measured through the passing test's assertions:
  - armed openings R45-05/R45-07/R48-08/R48-11 are their own `###` lines, as pre-registered;
  - the SIB bindings (R48-09 via R48-08; D48-07, IN48-01, IN48-02 via R48-11) are `unbound`
    armed and `named` with the flag disarmed;
  - the split is 19/8/18 with problems `[]`, both armed and disarmed;
  - the plant gives `named, unbound, named, named, unbound, named, named` armed and seven `named`
    disarmed.
- Ruff: `All checks passed!`.
- Post-commit:
  - whole packet test file `37 passed in 528.68s (0:08:48)`;
  - line-length test `8 passed in 8.35s`;
  - floor probe shard-3 `margin 363`;
  - S7 held, porcelain 268.

## Task 2 -- C1, I2

- RED (the C1 clause as comment lines only, no `elif`): `1 failed in 2.31s`, at `AssertionError:
  F1` / `assert [] == ['4863889d0d:...ed selection']`.
- Ruff, first pass: SIM114 on the planned `elif` (see Deviation 1). After the fix, `All checks
  passed!`.
- Re-render: `101	101`. The changed lines are exactly the 101 gate-blob citations,
  `2785fc5cc3` -> `0fd8a9e43c`.
- GREEN (5 verify node ids, background): `5 passed in 31.95s`. Whole gate test file: `41 passed in
  54.29s`.
- B2 self-check: two `ok` lines, `SELF-CHECK OK`, exit 0.
- 51-19 rehearsal: `REHEARSAL OK`, exit 0 (ten lines, as in the ledger).
- 51-20 rehearsal: its eleven lines as in 51-20-SUMMARY.md, `REHEARSAL OK`, exit 0.
- 51-21 rehearsal, exit 0, verbatim:

```text
HEAD test_a_pinned_blob_holding_a_ruling_line_is_refused passed
HEAD test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_pinned_blob_holding_a_ruling_line_is_refused passed
SIM test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-97, header "rehearsal one"'] pair unbound coarse 2 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

- Post-commit:
  - Byte check `True`. Packet sha256
    `11e1b617fef75bb2f39be75ff11290a364a85d2e25e6910c48b064046b8f21ce`, 3723 lines.
  - Whole packet test file `37 passed in 582.64s (0:09:42)`. **T = 582.64 s** (for 51-08).
  - Items check `PROBLEMS 0` in the default, `--packet-table` and `--packet` modes, each exit 0,
    each run unpiped.
  - B3 self-check: `ok 'PRE differs True raises none'`, `ok 'POST differs True raises none'`,
    `ok 'CONTROL raises SuiteStateError'`, `SELF-CHECK OK`, exit 0.
  - Line-length test `8 passed in 10.38s`.
  - Floor probe: shard-6 `margin 4`, shard-3 `margin 363`. The other shards are unchanged (38,
    735, 601, 499).
  - Numstat P0..HEAD:
    - removed column 0 for both test files, the gate module, the ledger and the rehearsal;
    - the packet `101	101`;
    - hunks 2 / 2 / 1.
  - The Task 2 `git diff --quiet` printed `EXIT=0`.
  - The grep counts each printed `1`: `CR51R5-I2`, the `elif` line and the `SOLE` clause.
    `awk 'NR==2035'` holds the I2 tag, and P0 1547 is unchanged at 1547.
  - Ledger HTST-04/Newest-round lines: 0.
  - S7: CLAUDE.md sha256 `0555b210...3d7ee2`, HEAD blob sha256 `615e609a...da9cb1`, both
    developer paths ` M`, `SC4=0`.
  - Porcelain 269: N0 plus this uncommitted SUMMARY.

## Deviations from Plan

Reported, not ruled on.

1. **The `elif` body differs from the plan's text.** The plan's body,
   `problems.append(PINNED_RULED_PROBLEM.format(commit=commit[:10]))`, raised ruff SIM114.
   SIM114 is reported at P0 1547 (the existing `if`), and its fix rewrites that line. A
   `# noqa: SIM114` on the `elif` line does not suppress it (measured on a scratch file, since
   deleted). The body was written as
   `problems.extend([PINNED_RULED_PROBLEM.format(commit=commit[:10])])`. It appends the same
   single problem. The `elif` line matches the plan's key-link pattern exactly, P0 1547 is
   unedited, and the hunk count is still 2. No existing line or assertion changed.
2. **I2 wording.** The plan wanted two comment lines of at most 100 columns stating three things.
   The text written is: `# Correction (CR51R5-I2, R51-72): "not the skeleton" excludes a 51-20
   SKELETON_BLOB_IDS blob` / `# (while SKELETON_PIN_ARMED); record_ruled_in_history counts it if
   TOUCHED_HISTORY_RULED_ARMED.` The wording is compressed to fit two lines.
3. **W1 comment wording.** The plan has "not `rid`'s own block"; the second W1 comment line says
   "not rid's own block" (no backticks), to stay within 100 columns.
4. **Scratch file names.** The plan names `$SP/p51-21-render.py`. Under the dispatch's prefix
   rule it was written as `$SP/p51-21-ex-render.py`. Other scratch scripts:
   `p51-21-ex-append.py` (ledger append: encode first, temp file, then replace),
   `p51-21-ex-rehearsal-draft.py.txt` and the ledger section drafts.
5. **Rehearsal lint fix.** After the rehearsal was copied into `$PH`, ruff (run voluntarily on the
   `.py.txt`) flagged PIE810 on `line.startswith("## ") or line.startswith("### ")`. That line
   was changed to `line.startswith(("## ", "### "))` before the rehearsal's first run and before
   its commit.
6. **A process check launch failed.** The first Task 2 GREEN launch chained `ps ... | grep -ic` with
   `&&`. Because `grep -c` exits 1 when it prints 0, pytest never started. It was relaunched
   without the chain and nothing else changed.
7. **Stream-watchdog stop.** The executor was stopped once (600 s with no output) while waiting
   on the uncommitted Task 2 state, after every pre-commit result had been recorded. The
   orchestrator resumed it. All the result files postdated the last source edits (gate module
   18:11:57, gate test 18:13:50; GREEN 18:15:47, gate file 18:17:00, rehearsal 18:24:49), so
   nothing was re-run before the commit.
8. **Process count.** After the rehearsal, `ps -W | grep -i venv | grep -ic "pytho[n]"` printed
   `1`. The match was another session's scratchpad venv (a pip install), not this repository's
   .venv. Per the orchestrator, the check used `grep -i "hayes-verify"` from then on, and it
   printed 0 before each later launch.
9. **Split and SIB figures not printed directly.** In Task 1 they were measured through the
   passing test's exact assertions, not printed by a separate probe.

## Residuals for review round 6 (§ Before this plan starts)

- **W1 reading.** The LIST form was built: a second ruling id joined by `,` or `and`, outside
  double quotes, on a heading that already opens with `rid`. The BROAD form would drop the only
  block of R43-21, R43-27 and R51-05, and without the quote exclusion it would turn a 51-20
  assertion red. It needs a ruling if wanted.
- **Not built.**
  - The raw `SELECTION_LINE_MARK` substring match.
  - The `###`-block-only alternative.
  - R51-56 and R51-70, which each keep a single-id `##` block plus their own `###` sub-block.
  - CR51R5-I3 (Q1, carried to 51-11) and CR51R5-I4 (Q2).
- I1, I4 and I5 stay accepted as recorded. HTST-04 is not ticked here.
