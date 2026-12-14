---
phase: 86-end-suite-disposition-closure
plan: 06
subsystem: planning-records
tags: [CDEND-03, D86-07, D86-11, END72, NODEPASS, CHECK-form, red-first]
requires: [86-05]
provides:
  - ".planning/v7.2-END-DISPOSITION-CHECK.py.txt (END72) part 2: latest pass per node (D86-07) with the deciding pass stated, and the CHECK <path>::<plant label> evidence form for FIXED rows"
affects: [round-2 table plan, 86-REVIEW.md code review]
tech-stack:
  added: []
  patterns:
    - "parse_nodes(text, c72) -> (nodes, probs) over the node record's run headers (pass-K shard-N); set_nodes(env, text, c72) fills env nodes, passes and node_probs"
    - "CHECK cells judged through env seams touches, head_equal and selftest; the default selftest seam runs `sys.executable -B <file> --self-test` read-only, cached per path"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-06-SUMMARY.md
  modified:
    - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
key-decisions:
  - "Latest pass per node from the highest K that ran it, wherever its block sits; a node twice in one pass or an outcome line before any run header is END.node_record (planner pick, not a ruling)"
  - "One NODEPASS line per node judged for a FIXED row, printed by --check before the PROBLEM lines (planner pick, not a ruling)"
  - "The CHECK evidence form, a planner reading of CDEND-03's \"test or check\" (planner pick, not a ruling; flagged for the developer)"
  - "An outcome line outside any pass counts as pass 0; a repeated node in one pass keeps the stronger CLASS72 outcome; a malformed run header line is END.node_record (executor picks, not rulings)"
requirements-completed: []
requirements-contributed: [CDEND-03]
duration: 15min
completed: 2026-12-14T03:03:30Z
---

# Phase 86 Plan 06: ENDCHK successor part 2 (latest pass per node, CHECK evidence form) Summary

END72 now decides each FIXED row's node by the latest pass that ran it (D86-07). It reads this from the node
record's `# run: pass-K shard-N` headers and states the deciding pass in one `NODEPASS` line per node. It also
accepts checker-plant evidence through the `CHECK <path>::<plant label>` form. Every 86-05 case stays `ok`.
ENDCHK and CHECK83 are byte-identical to 7a31b0fd21.

## Commits and hashes

| Name | Commit | Content |
|---|---|---|
| C86-E2 | 70c09f5510e8b777d8f07aebc9706c9f65fa9c92 | `M .planning/v7.2-END-DISPOSITION-CHECK.py.txt` (alone) |

- END72 sha256 at C86-E2: `5f7b5a27b5154337e02aa035a50c5d0a93d87e1c8e6fbdefd65c62aba1ea37ef` (C86-E1 value was
  `0f1b25aef22173422f3500b901902696d4457a29c2036e594cf793a434e83f68`).
- Round-1 commits: C86-K `53d05ba9d8daa998bf17a638c471a65e918b928a`, C86-S
  `25d5251c83ef3b8f4fce0fdaf38b250fc1d8a36b`, C86-P1 `f8f946b872c5042045b29680fc58650136821110`, C86-P2
  `5efaa0aeaea3db0d943e171abb07fb78fa20b7b4`, C86-E1 `dddb2572cc2eb138dd60639f0353d982f97f6bcc`, C86-E2
  `70c09f5510e8b777d8f07aebc9706c9f65fa9c92`.

## Flag: the CHECK evidence form (objective, verbatim)

**Flag for the verifier and the developer: the CHECK evidence form is a planner reading of CDEND-03's words "FIXED with
its test or check".** Many § A, § B and § D findings are fixed by `--self-test` plants inside `.py.txt` checkers
(85-VERIFICATION.md lists them; this phase's CDEND-01 and CDEND-03 fixes are such plants), and no pytest node runs a
`.py.txt` checker. Without this form those rows could not be FIXED and CDEND-03 could not be met as worded. The form is
implemented here, not narrowed; if the developer reads "check" as pytest nodes only, that is a developer question at
round 2's table plan, and no row is silently re-typed. The rule also departs from RESEARCH's clause (a): instead of
"the cited file's blob at the cited commit equals HEAD" (which would refuse any checker changed after its fixing commit,
for example CHECK86 between 86-03 and 86-04), it requires that one of the row's commits changed the file and that the
plant passes at HEAD; this is a planner pick, not a ruling.

## Step 0 (`$SP/86-06-start.txt`)

PLAN_BASE `b65f91a1b7`, N0 266, PLAN sha256 `4c905264...1865`, ENDCHK `a2c78e20...450f2`, CHECK83
`298380e2...78fa59`, END72 `0f1b25ae...e83f68` (equal to its C86-E1 blob, `END72_DIFF 0`), `FROZEN 0`, `PROC 0`,
`STEP0 OK`. Before self-test: `SELF-TEST 64/64`, 64 `ok` names in `$SP/86-06-old-cases.txt`.

## RED

OLD-side harness (`$SP/86-06-red.py`, Task 1; OLD = 7a31b0fd21 ENDCHK blob on the v7.1 table with the planted
83-WREG-END.txt record; NEW = END72 at C86-E1), EXIT=1:

```
PLANT P00 baseline | OLD - | NEW - | WANT -
PLANT P01 latest pass: a pass-2 FAILED printed before pass 1's PASSED is not passed | OLD - | NEW - | WANT END.test_not_passed
PLANT P02 latest pass: node twice in one pass | OLD - | NEW - | WANT END.node_record
PLANT P03 latest pass: an outcome line before any run header | OLD - | NEW - | WANT END.node_record
RED-SIDE 3/3
GREEN-SIDE 1/4
HARNESS NOT-GREEN
```

Self-test RED (`$SP/86-06-selftest-red.txt`; the 14 cases and 4 SUBIDS added, no rule code yet): EXIT=1,
`SELF-TEST 67/82`, 15 `^FAIL` lines, 0 `ImportError|SyntaxError|NameError|Traceback`, `RED_MISSING []`. FAIL names:

1. `latest pass: a pass-2 FAILED printed before pass 1's PASSED is not passed` (got `absent set_nodes`)
2. `latest pass: node twice in one pass` (got `absent set_nodes`)
3. `latest pass: an outcome line before any run header` (got `absent set_nodes`)
4. `latest pass: PASSED then FAILED is not passed` (got `absent set_nodes`)
5. `latest pass: FAILED then PASSED is passed` (got `absent set_nodes`)
6. `latest pass: SKIPPED in pass 2 is not passed` (got `absent set_nodes`)
7. `latest pass: the deciding pass is stated` (got `absent set_nodes`)
8. `check evidence: clean` (got `END.test_missing`, want `[]`)
9. `check evidence: no row commit changed the file` (got `END.test_missing`)
10. `check evidence: working tree differs from HEAD` (got `END.test_missing`)
11. `check evidence: self-test not full` (got `END.test_missing`)
12. `no case fires END.node_record`
13. `no case fires END.check_commit`
14. `no case fires END.check_stale`
15. `no case fires END.check_not_passed`

Three CHECK cases were already `ok` at RED: `check evidence: plant label absent`, `check evidence: plant label
twice` and `check evidence: path not a .py.txt under .planning`. Their want is `END.test_missing`, and the C86-E1
rules already give that result because they fail a CHECK cell closed. See Deviations.

## GREEN

- `--self-test`: EXIT=0, `SELF-TEST 78/78` (64 + 14), 0 `^FAIL`, `GREEN_MISSING []`.
- `--rehearse`: EXIT=0, `REHEARSE_OK`.
- 86-06 harness (`$SP/86-06-green.txt`): EXIT=0, P01 `NEW END.test_not_passed`, P02 and P03 `NEW END.node_record`,
  `RED-SIDE 3/3`, `GREEN-SIDE 4/4`, `HARNESS GREEN`.
- 86-05 harness re-run (`$SP/86-06-p1-green.txt`): EXIT=0, `RED-SIDE 8/8`, `GREEN-SIDE 9/9`, `HARNESS GREEN`.
- Probe of the default selftest seam on SIT86 (`$SP/86-06-probe.txt`): `PROBE LAST SELF-TEST 80/80`, `PROBE OK 80`.
- `LONG 0 TAB 0 CR 0`, non-ASCII 0. ruff on scratch copies of END72 before and after shows the same 7 existing
  findings and no new one.

## Round-1 gate at C86-E2

| Check | Exit | Line |
|---|---|---|
| END72 `--self-test` | 0 | `SELF-TEST 78/78` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| CHECK86 `--self-test` | 0 | `SELF-TEST 83/83` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record PH/86-SITTING-RULINGS.md --packet PH/86-SITTING-PACKET.md --rev 25d5251c83` | 0 | `UNRULED 0`, `PROBLEMS 0` |

FROZEN=0; CHECK83 `298380e2b5cce72616b08e5aed208ad0e7e069f6a37ebfb63ba515ccbf78fa59`, ENDCHK
`a2c78e208c20a96eb21256ac96ba3f35cf0e79efcd9c7f23c0b7d9b2abd450f2`. Process check 0. Credential sweep EXIT=0,
`1 passed`. Porcelain 266 = N0.

## Round-2 interfaces

**Node record form** (read by `parse_nodes`): `#` comment lines; a `# run: pass-<K> shard-<N>` header before each
shard's outcome lines; outcome lines `<OUTCOME> <node id>` with OUTCOME from CLASS72's `OUTCOMES`. The latest K that
ran a node decides it. A node twice under one pass, an outcome line before any run header, or a malformed `# run:`
line is `END.node_record` (row id `-`). `--check` prints `NODEPASS <row id> <node id> PASS <k> <OUTCOME>` for each
node judged for a FIXED row, before the PROBLEM lines.

**CHECK grammar**: a Test(s) entry `CHECK <path>::<plant label>`. The checks are:

- `<path>` must be a relative `.py.txt` that resolves inside `.planning/`, and the label must be non-empty. Otherwise
  the result is `END.test_missing`.
- At least one of the row's commits must change the file. Otherwise the result is `END.check_commit`.
- The working tree must equal HEAD for the file, and the file must exist at HEAD. Otherwise the result is
  `END.check_stale`.
- The `--self-test` stdout must hold the line `ok <plant label>` exactly once. Zero or two or more is
  `END.test_missing`.
- The last line must be `SELF-TEST n/n` with no `FAIL` line. Otherwise the result is `END.check_not_passed`.

A FIXED row may mix CHECK and pytest cells. In `--self-test` the seams are always injected, so no subprocess runs.

## Design decisions (each a planner pick, not a ruling)

- `parse_nodes(text, c72) -> (nodes, probs)` with `nodes[node] = (k, outcome)` from the highest K, wherever the
  block sits; `END.node_record` for a node twice in one pass or an outcome line before any run header. planner pick
  (not a ruling).
- `--check` prints one `NODEPASS` line per node judged for a FIXED row (D86-07 "states which pass it used"). planner
  pick (not a ruling).
- The CHECK cell rules above, with the default selftest seam running `sys.executable -B <ROOT/path> --self-test`,
  capturing stdout as UTF-8 and caching it per path. planner pick (not a ruling).
- New SUBIDS `END.node_record`, `END.check_commit`, `END.check_stale`, `END.check_not_passed`. planner pick (not a
  ruling).

Executor picks (not rulings) inside those decisions:

- `set_nodes(env, text, c72)` splits the parse into `env["nodes"]` (outcome), `env["passes"]` (k) and
  `env["node_probs"]`. This keeps every 86-05 case input unchanged, because those cases set `env["nodes"][node]` to
  an outcome string.
- An outcome line before any header still counts, as pass 0. This lets P03 report `END.node_record` alone.
- A node repeated in one pass keeps the stronger CLASS72 `STRENGTH` outcome.
- A malformed `# run:` line is `END.node_record`, and the lines after it count as outside any pass.
- The default seam has a 1800 s timeout, and an OSError or a timeout gives empty output. Empty output fails closed
  as `END.test_missing`.
- The synthetic env fails closed (`head_equal` False, `selftest` empty), and each case injects its own seams.

## Deviations from Plan

1. **Three CHECK cases were `ok` at RED.** The plan's behaviour list said "the 6 non-clean CHECK cases" would print
   FAIL at RED. Three of those six want `END.test_missing`: plant label absent, plant label twice, and path not a
   .py.txt under .planning. The C86-E1 rules already produce `END.test_missing` for any CHECK cell, as the plan's own
   § Self-test cases says, so those three print `ok` at RED. No case input or want was changed to make them fail. The
   RED acceptance threshold, at least 10 `^FAIL` lines plus the `no case fires` lines, is met with 11 + 4.
2. **The D86-07 cases were RED because `set_nodes` was absent.** They call `set_nodes` through
   `globals().get(...)`, and the plan says an absent name is a failed case. So each D86-07 case was RED at RED-time
   because `set_nodes` did not exist yet. The OLD-side behaviour (last-wins parse) is shown by the harness, where
   C86-E1 NEW equals OLD on P01..P03.
3. **A long comment line was fixed and the outputs re-run.** After the first GREEN run, one header comment line was
   over 100 columns. It was split with the Edit tool, and every GREEN output was re-run on the final bytes before
   the commit.

No frozen file was edited. No 86-05 case's input or want was changed. END72 was edited only with the Edit tool.

## Status

CDEND-03 is completed by hand after the round-2 table and verification; CDEND-02 is round 2. Round 1 (D86-11)
closes once the orchestrator's `/gsd-code-review` of the three checkers (to `PH/86-REVIEW.md`) is disposed.

## Self-Check: PASSED

- C86-E2 `70c09f5510` exists with name-status `M .planning/v7.2-END-DISPOSITION-CHECK.py.txt` only.
- Every `$SP/86-06-*` output named above exists with the exit stated.
