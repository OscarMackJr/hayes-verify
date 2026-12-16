---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-16T02:24:59Z
depth: standard
files_reviewed: 22
files_reviewed_list:
  - tests/suite_shards.json
  - .planning/phases/86-end-suite-disposition-closure/86-FIXED-LEDGER.json
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG.json
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG-PASS2.json
  - .planning/phases/86-end-suite-disposition-closure/86-ASSIGNMENT-WEIGHTS-PASS2.json
  - .planning/phases/86-end-suite-disposition-closure/86-WREG-END.txt
  - .planning/phases/86-end-suite-disposition-closure/86-CLASS-END.txt
  - .planning/phases/86-end-suite-disposition-closure/86-RUN-RECORD.md
  - .planning/phases/86-end-suite-disposition-closure/86-RUN-RULINGS.md
  - .planning/phases/86-end-suite-disposition-closure/86-WHOLE-RULING.md
  - .planning/phases/86-end-suite-disposition-closure/86-REQCOV-RULING.md
  - .planning/v7.2-DISPOSITION.md
  - .planning/phases/86-end-suite-disposition-closure/86-17-SUMMARY.md
  - .planning/phases/86-end-suite-disposition-closure/86-18-SUMMARY.md
  - .planning/phases/86-end-suite-disposition-closure/86-19-SUMMARY.md
  - .planning/phases/86-end-suite-disposition-closure/86-20-SUMMARY.md
  - .planning/phases/86-end-suite-disposition-closure/86-21-SUMMARY.md
  - .planning/phases/86-end-suite-disposition-closure/86-18-PLAN.md
  - .planning/phases/86-end-suite-disposition-closure/86-19-PLAN.md
  - .planning/phases/86-end-suite-disposition-closure/86-20-PLAN.md
  - .planning/phases/86-end-suite-disposition-closure/86-21-PLAN.md
  - .planning/phases/86-end-suite-disposition-closure/86-17-PLAN.md
findings:
  critical: 1
  warning: 2
  info: 6
  total: 9
status: issues_found
---

# Phase 86: Code Review Report, round 7 (round-2 plans 86-17..21)

**Reviewed:** 2026-12-16T02:24:59Z
**Depth:** standard
**Files Reviewed:** 22 (the 20 files changed in `3075ca1a0a~1..5d3db7ac3f`, plus 86-17-PLAN.md and 86-21-PLAN.md read
as context for the SUMMARY claims; the two plans were not changed in the range)
**Status:** issues_found

## Summary

The scope was explicit: the round-2 range `3075ca1a0a~1..5d3db7ac3f` (16 commits) and the file list given in the
dispatch. No git-diff or commit-message fallback was used. Finding ids use the `R7-` prefix. This report is the only
file written in the repository. 86-REVIEW.md, -R2..R6 and -SIT were not touched. Their sha256 values at the time of
review were: -R2 `7876d6f2…`, -R3 `4682211e…`, -R4 `f3ac437e…`, -R5 `4eef8d4b…`, -R6 `d98532a8…`, -SIT `89f6ffea…`,
86-REVIEW.md `2623261f…`. Scratch probes are under `C:/temp/v72-p86/review86r7/` only. Porcelain was 266 before and
after.

All interpreter calls used `C:/temp/standars/hayes-verify/.venv/Scripts/python.exe`. Round 2 changed no checker code,
so CHECK86 and END72 were treated as context. The question here is whether the records they accepted are true and
consistent with each other.

Overall, the numbers hold. Every checker invocation that a SUMMARY reports reproduces exactly. All counts and shas agree
across records, every evidence cell resolves, and the shard manifest is internally consistent and matches the run
record. Every repo test that pins it passes at HEAD. The defects are in ruling attribution:

- One Critical: § E of the disposition table names R86-STOP-01 as the route ruling for three round-2 plan-check items
  that it does not cover.
- One Warning: 86-21-SUMMARY labels SHARD3-CEILING's commit cell as ruled, which no ruling names.
- One Warning: the run record makes a false keep-awake timing claim.

The rest is Info.

### Q1: checker re-runs (all read-only; each mode was checked for writes before it ran)

Driver: `C:/temp/v72-p86/review86r7/run_checks.sh`. Outputs are in the same directory.

| Invocation | SUMMARY claim | Re-run result |
|---|---|---|
| `86-17-write.py --check-only` (ledger; this mode writes nothing, per 86-17-PLAN.md:207 and the script's `:82` guard) | ENTRIES 94, TEST 56, CHECK 38, IDS 41, A 17 B 18 C 0 D 6, KEYSETS_OK, CANONICAL_OK, LEDGER_PROBLEMS 0 | identical, EXIT=0 |
| CHECK86 `--check-record PH/86-PREREG.json` | PROBLEMS 0 | `PROBLEMS 0`, EXIT=0 |
| CHECK86 `--check-record PH/86-PREREG-PASS2.json` | (FREEZE_OK via `--freeze --pass 2`) | `PROBLEMS 0`, EXIT=0; also `--at 3186ef00ca5850b5…` `PROBLEMS 0` |
| CHECK86 `--classify --prereg PH/86-PREREG-PASS2.json --pass-dir C:/temp/v72-p86/run/effective --baseline …/83-WREG-END.txt --run-rulings PH/86-RUN-RULINGS.md` | `… RULED 2 nodes 10117` / `FINDINGS 0` | `COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 2 nodes 10117`, `FINDINGS 0`, EXIT=0; CR-stripped output byte-equal to committed 86-CLASS-END.txt (`diff` empty) |
| END72 `--check .planning/v7.2-DISPOSITION.md` | ROWS 62, EXTRA 6, PROBLEMS 0, NODEPASS 56 | `ROWS 62`, `EXTRA 6`, `PROBLEMS 0`, 56 NODEPASS lines all `PASS 2 PASSED`, EXIT=0 |
| `86-21-echeck.py` (no writes; in-memory negatives) | E_IDS 43 … ECHECK_OK, four NEG_*_FIRES | identical, plus `REVIEW_IDS 56 CLOSED_TSV 27 RULING_HEADS 53`, EXIT=0 |

### Q2: cross-record values (probe `xrec_probe.py`, `evidence_probe.py`)

- WHOLE 10117: PREREG and PASS2 `predictions.whole_collected`, run-record collect lines (both passes), CLASS `nodes
  10117`, C86-M `unsharded_collected`, WREG pass-2 node lines 10117 (no duplicate ids). All agree.
- NEW 67, GONE 0, PARAM 8, expected_pass 38 (35 ledger TEST nodes + 3 store legs), expected_red 11: these agree in both
  PREREGs and in CLASS. `PASS_OK 40` = 38 + the 2 DEMO0 timeout-only nodes that passed (CHECK86 :859).
- Ledger: ENTRIES 94, IDS 41, TEST 56 entries over 35 distinct nodes. NODEPASS 56 = A 23 + B 21 + D 12 TEST entries.
  This was checked by hand.
- FIXED_PASSED 35/35: every distinct ledger TEST node and all 3 store legs are PASSED in the pass-2 blocks of
  86-WREG-END.txt. The 12 blocks have counts identical to the run record's 12 summary lines. Pass-2 FAILED is 13 = the
  11 registered reds + R86-E02 + R86-E03.
- FROZEN1 732965c3af and FROZEN_R 3186ef00ca agree across RUN-RECORD, WREG line 1, PASS2 `frozen1`, and both SUMMARYs.
  Shard seconds agree across RUN-RECORD, 86-19-SUMMARY, `86-windows.txt` and C86-M's manifest.
- sha256 of WREG `2de8b7ee…`, CLASS `13766da0…`, table `95997b1a…`, ledger `7deb844b…` and PREREG `dd3d0408…`
  (22106 B) equal the SUMMARY values.
- Every disposition-table FIXED evidence cell resolves at HEAD: `TEST_CELLS 36 CHECK_CELLS 38 UNRESOLVED 0` (each TEST
  is exactly one `def`; each CHECK plant label is present in its checker). All 19 cited commits are commit objects.
  ACCEPTED commits 93e438c85c and 25d5251c83 are the add commits of the two sitting-ruling files. All 27 Selection cells
  equal the `**Selection (verbatim):**` lines.
- § E holds 43 ids. That is the 24 that R86-P2-01's question names, plus E2 (15) and E3 (R2P-01, R2C-I-a/b/d). Every
  E1/E2 cell matches R86-P2-09's accepted texts or its route ruling's heading and § Not ruled text. Source shas are
  the add commits of their files. See R7-CR-01 for the E3 cells.

### Q3: `tests/suite_shards.json` (probe `manifest_probe.py`)

- At HEAD (= C86-M 1f9bb9e0db): 327 file entries, 327 distinct, no duplicates. The set is exactly the 327
  `tests/test_*.py` on disk. Shards have 49/54/54/57/56/57 files. collected is 1194/1272/2290/2401/1247/1713 (sum
  10117 = `unsharded_collected`). seconds is 2062.52/2681.43/2129.42/1803.02/1803.57/1747.43; the maximum is 2681.43
  < 3600.
- File→shard assignment: FROZEN_R → C86-M has 0 moves, so the pass-2 seconds were measured on exactly this
  assignment. FROZEN1 → FROZEN_R has 276 moves. Each predicted shard sum is 1804.64 from 86-ASSIGNMENT-WEIGHTS-PASS2.json,
  which equals the run record. `tests/suite_estimates.json` at C86-M is byte-equal to FROZEN1 (`e089c818…`, 9439 B).
- Tests that pin the file (`grep -l suite_shards tests/*.py`) were run at HEAD with the venv interpreter:
  `tests/test_suite_shard_{completeness,completeness_bound,partition,signed_list,six_measurement,six_tools,phase45_measurement}.py`,
  `tests/test_demo3_debt_pins.py`, `tests/test_demo3_debt_suite_measurement.py`, `tests/test_v66_ruled_reds.py`, plus
  `tests/test_planning_record_frontmatter.py` (the R86-P2-13 gate). Result: `217 passed in 189.49s`, EXIT=0. The two
  R86-E02/E03 reds pass on the committed manifest.

## Critical Issues

### R7-CR-01: § E cites R86-STOP-01 as the route ruling for the round-2 plan-check items R2C-I-a, R2C-I-b and R2C-I-d, which it does not cover

**File:** `.planning/v7.2-DISPOSITION.md:149-151`

**Issue:** § E's own header says each row carries "the route ruling that carried it". Each of the three rows has the
Route ruling cell `R86-STOP-01; 86-R2C-RULINGS.md § Not ruled`. That claim is false:

- R86-STOP-01 (86-R6-STOP-RULINGS.md) covers only "a review finding about the round-1 checkers (CHECK86, END72,
  SIT86)". I-a (run-record wording and SHARD3-CEILING's commits), I-b (86-19's interpreter and basetemp greps) and I-d
  (the frozen `predictions.measure_record` text) are round-2 *plan-check info items* about plans 86-19 and 86-21 and
  86-PREREG.json. None of them is about a round-1 checker.
- The developer has already treated this extension as something that needs its own question. 86-QR2A-RULING.md § Not
  ruled lists "Applying R86-STOP-01 to the planner-found R2P-01" as unruled. R86-P2-05 then had to rule it ("Treat it
  like R86-STOP-01"). No question was asked for I-a/b/d.
- 86-R2C-RULINGS.md § Not ruled says of them only "They are carried and disclosed, and none is ruled here."
- R86-P2-09 accepted the `R86-STOP-01; … § Not ruled` text only for the rows its question named (CR86-IN-01..08,
  CR86S-IN-01..06).
- 86-21-PLAN.md:127-128 shows that these three cells came from the orchestrator's dispatch prompt ("with the Route
  ruling cell the dispatch prompt gives for it"). 86-21-SUMMARY.md calls the ids and route cells "the orchestrator's
  agent pick (not a ruling)". The committed table does not say so. A reader of the table sees a ruling where none was
  given.

The echeck accepts these cells only because its token rule needs some `## R86-…` heading. It does not test whether that
ruling's question named the item.

**Reproduce:**
```
$ grep -n 'R2C-I-' .planning/v7.2-DISPOSITION.md | cut -c1-110
149:| R2C-I-a | 86-R2C-RULINGS.md e001044521 | R86-STOP-01; 86-R2C-RULINGS.md § Not ruled | plan-check info I-a: "(no p
150:| R2C-I-b | 86-R2C-RULINGS.md e001044521 | R86-STOP-01; 86-R2C-RULINGS.md § Not ruled | plan-check info I-b: the A1
151:| R2C-I-d | 86-R2C-RULINGS.md e001044521 | R86-STOP-01; 86-R2C-RULINGS.md § Not ruled | plan-check info I-d: the fr
$ grep -n 'round-1 checkers' PH/86-R6-STOP-RULINGS.md
…From this ruling on, a review finding about the round-1 checkers (CHECK86, END72, SIT86) gets a gap plan only if it
$ grep -n 'Applying R86-STOP-01' PH/86-QR2A-RULING.md
56:- Applying R86-STOP-01 to the planner-found R2P-01 (CHECK86 pass-1 `--freeze` cannot succeed in v7.2).
$ grep -ln 'R2C-I' PH/86-*RULING*.md
(no output: no ruling file names R2C-I-a/b/d)
```

**Fix:** Do not edit around this. Ask the developer, as R86-P2-09 did for the E1/E2 cells, whether the three cells may
read `R86-STOP-01; …`. Alternatively, ask whether they should cite only the disclosing section with an explicit
unruled marker, for example `UNRULED; 86-R2C-RULINGS.md § Not ruled (agent pick, not a ruling)`. If the token rule needs
a ruling id, the answer to that question supplies it. Then regenerate § E and re-run the echeck. END72 is unaffected,
because it does not read § E.

## Warnings

### R7-WR-01: 86-21-SUMMARY records SHARD3-CEILING's Commit(s) cell (FROZEN_R 3186ef00ca, C86-M 1f9bb9e0db) as a ruling, but no ruling names that cell

**File:** `.planning/phases/86-end-suite-disposition-closure/86-21-SUMMARY.md` § "Rulings applied (not agent picks)"
(first bullet); the source is `86-21-PLAN.md:285`.

**Issue:** The SUMMARY says: "SHARD3-CEILING's commits are FROZEN_R 3186ef00ca and C86-M 1f9bb9e0db", under the heading
"Rulings applied (not agent picks)", citing R86-P2-03 and R86-P2-Q2A. Neither ruling covers it:

- R86-P2-Q2A rules how the manifest closes.
- R86-P2-03 rules the row's *evidence* ("Cite the A1 commit's confirmation"). At most this reaches C86-M, as the commit
  whose confirmation is cited. It does not reach FROZEN_R.
- 86-QR2A-RULING.md § Not ruled says "no question named that row's evidence". No ruling names the commit cell.

The same SUMMARY's frontmatter also lists "SHARD3-CEILING commits written as 10-character abbreviations … (agent
pick)". So one record calls the same cell both ruled and an agent pick. This is a ruling extended past its question,
which is the class CLAUDE.md § Human checkpoints and "A ruling covers only what its question named" forbid. It is not
Critical, because the table itself makes no ruling claim for this cell (its Ruling cell is `-`).

**Reproduce:**
```
$ grep -n "Rulings applied" -A3 PH/86-21-SUMMARY.md
- SHARD3-CEILING's commits are FROZEN_R 3186ef00ca and C86-M 1f9bb9e0db. Its FIXED evidence is the A1 confirmation, …
$ grep -n "no question named that row's evidence" PH/86-QR2A-RULING.md
… A1 implies the confirmation run of the ceiling test on the measured manifest, but no question named that row's evidence.
$ grep -c 'FROZEN_R' PH/86-R2P-RULINGS.md PH/86-QR2A-RULING.md
PH/86-R2P-RULINGS.md:0
PH/86-QR2A-RULING.md:0
```

**Fix:** In a follow-up SUMMARY note or the phase verification, re-label the commit choice as an agent pick (planner's,
86-21-PLAN.md:84-86) and keep "ruled" for the evidence only (R86-P2-03). If the developer should own it, ask.

### R7-WR-02: The run record says keep-awake was stopped "after the last test process", but the four A1 confirmation processes ran after the stop

**File:** `.planning/phases/86-end-suite-disposition-closure/86-RUN-RECORD.md` § Keep-awake disclosure (D79-01), line
"Stopped with TaskStop (that task id only) after the last test process"

**Issue:** `KEEPAWAKE_STOP_TASK` is epoch 1797380145, which is 2026-12-15T19:15:45-05:00. The last log line is
19:15:30. The R86-P2-03 confirmation, which is the SHARD3-CEILING row's FIXED evidence, ran afterwards. That is
`86-19-confirm-manifest.py` and three pytest processes, whose `.exit` files are stamped 19:18:33, 19:18:38, 19:18:48
and 19:19:01. 86-19-PLAN.md Part B step 1 orders the stop before C86-M, so the procedure was followed. The record's
sentence is still false as written.

The impact is small, because the four processes ran about 30 s on an awake machine. That is why this is not Critical.
But the record states a D79-01 fact that does not hold for the evidence the SHARD3-CEILING row depends on.

**Reproduce:**
```
$ grep KEEPAWAKE_STOP_TASK C:/temp/v72-p86/run/86-windows.txt
KEEPAWAKE_STOP_TASK bbcyr6u4j epoch 1797380145 lines 635 last 2026-12-15T19:15:30.1642723-05:00 2147483651
$ ./.venv/Scripts/python.exe -c "import datetime as d; print(d.datetime.fromtimestamp(1797380145, d.timezone(d.timedelta(hours=-5))))"
2026-12-15 19:15:45-05:00
$ ls -l --time-style=full-iso C:/temp/v72-p86/run/86-19-confirm-*.exit
… 19:18:33 …confirm-manifest.exit / 19:18:38 …confirm-partition.exit / 19:18:48 …confirm-six-tools.exit / 19:19:01 …confirm-six-measurement.exit
```

**Fix:** Disclose this in the phase verification or a follow-up note: "stopped after the last end-suite shard; the
four A1 confirmation processes (R86-P2-03) ran after the stop, about 30 s". Do not rewrite the run record in place
unless the developer asks.

## Info

### R7-IN-01: 86-21-SUMMARY calls the 56 TEST entries "the ledger's 56 TEST nodes"; 86-20-SUMMARY records 35 distinct nodes

**File:** `86-21-SUMMARY.md` § END72 `--check` ("That equals the ledger's 56 TEST nodes (A 23, B 21, D 12)")

**Issue:** 56 is the number of (id, node) TEST *entries*. The ledger has 35 distinct TEST nodes (86-20-SUMMARY: "56
TEST entries covering 35 distinct nodes"). The count is right, but the unit is wrong.

**Reproduce:** `xrec_probe.py` prints `LEDGER distinct TEST nodes 35` and `Counter({'TEST': 56, 'CHECK': 38})`.

**Fix:** Say "56 TEST entries" in any later restatement.

### R7-IN-02: END72 judges SHARD3-CEILING FIXED on a vacuous pass-2 PASSED (checker robustness; disclosed and ruled)

**File:** `.planning/v7.2-DISPOSITION.md` (SHARD3-CEILING row, `## Notes (R86-P2-03)`); END72 NODEPASS line

**Issue:** `NODEPASS SHARD3-CEILING tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling PASS 2 PASSED`.
At FROZEN_R the manifest was `measured: false`, and the test's last assertion
(`tests/test_suite_shard_partition.py:416`) makes an unmeasured manifest pass. END72 cannot tell a vacuous pass from a
real one. The real evidence is the A1 confirmation, which is disclosed in the Notes per R86-P2-03 and R86-P2-08. This
is Info under R86-STOP-01.

### R7-IN-03: Mixed date conventions in the round-2 frontmatter

**Files:** `86-21-SUMMARY.md:25` (`completed: 2026-12-15`, date only, local), `86-20-SUMMARY.md:26`
(`2026-12-16T01:51:37Z`, UTC), `86-18-SUMMARY.md` (no top-level `completed:`; `metrics.completed: 2026-12-15`),
`86-REQCOV-RULING.md` (`ruled: 2026-12-16`, the UTC date; the sitting was 2026-12-15 local, like `86-WHOLE-RULING.md`).

**Issue:** C86-T 7ba5036991 is 2026-12-15T20:59:09-05:00, which is 2026-12-16T01:59Z. Under the UTC convention of
86-17/19/20, 86-21's date is a day behind. `tests/test_planning_record_frontmatter.py` passes, because it does not judge
these fields.

**Fix:** Use one convention (UTC instant) in later records.

### R7-IN-04: The manifest assigns 13 untracked test files (46 nodes) (pre-existing, not introduced by round 2)

**File:** `tests/suite_shards.json`

**Issue:** 13 of the 327 manifest files are not tracked at any of PRE, FROZEN1, FROZEN_R, C86-M or HEAD (for example
`tests/test_evaluator_registry.py` and `tests/test_release_integrity_family.py`). They are the developer's Wave 2D
files. They hold 46 of the 10117 pass-2 nodes. So the measured `collected` figures and `unsharded_collected 10117`
cannot be reproduced from a clean checkout. The completeness tests pass only in this tree. The condition predates the
range (the FROZEN1 manifest is the same) and is disclosed in the run record's opening paragraph.

**Reproduce:** `manifest_probe.py` prints `not_tracked … (13)`. In the pass-2 WREG blocks, nodes whose file is in `git
ls-files --others --exclude-standard tests/` number `46`.

### R7-IN-05: CHECK86 `--check-record … --at <abbreviated sha>` fails closed (checker robustness)

**Issue:** `--at 732965c3af` prints `PROBLEM P86.record … is not added by exactly the commit 732965c3af` and `PROBLEMS
1`. The full 40-hex sha prints `PROBLEMS 0`. The cause is a string compare against `log_adds` (CHECK86 :583). No
SUMMARY claims an `--at` result, so no record is affected. This is Info under R86-STOP-01.

### R7-IN-06: The RED commit f4e1b050c0 appears in CR84G2-WR-03's Commit(s) cell only, not in the other rows that share it

**File:** `.planning/v7.2-DISPOSITION.md` § B

**Issue:** 85-VERIFICATION.md:59/65/66 name f4e1b050c0 as the RED commit for CR84-IN-04, CR84G2-IN-01 and CR84G2-IN-02
too. Only CR84G2-WR-03 lists it, because 86-21-PLAN.md:81 and `86-21-rows.py:59` special-case it for the D86-03 note.
The commit-cell rule is therefore not uniform. This is plan-directed and harmless to END72.

---

_Reviewed: 2026-12-16T02:24:59Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
