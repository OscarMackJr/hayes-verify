---
phase: 40-six-shard-governed-suite
reviewed: 2026-10-16T00:00:00Z
depth: standard
scope: "git diff 5859d89200 HEAD -- scripts/suite_shard_tools.py tests/test_suite_shard_six_tools.py 40-07-PLAN.md 40-08-PLAN.md SUITE-SHARD-PROCEDURE.md (round 8: plan 40-09, X1 to X5; ROADMAP X6 noted)"
files_reviewed: 5
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_six_tools.py
  - .planning/phases/40-six-shard-governed-suite/40-07-PLAN.md
  - .planning/phases/40-six-shard-governed-suite/40-08-PLAN.md
  - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
findings:
  critical: 0
  warning: 1
  info: 3
  total: 4
status: issues_found
---

# Phase 40: Code Review Report, round 8 (plan 40-09: de0044a49c, cbe95ceff5, d57da809cf)

**Reviewed:** 2026-10-16
**Depth:** standard, with in-memory mutants and read-only comparator runs
**Files Reviewed:** 5
**Status:** issues_found (0 Critical)

## Summary

The range holds five commits after 5859d89200: the ruling record RE (76c8e683f3), the RED test
commit, the GREEN tool commit, the plan-text commit, and two ROADMAP/STATE commits. The ruling
record `40-RULINGS-EXPECTED-IDS.md` was read for scope only. Nothing in it is judged here.

Checks made:

1. **X1 is one node.** `changed_nodes(RE:tool, HEAD:tool)` returns `['EXPECTED_FAILED_IDS']`.
   `git diff --name-only RE HEAD -- scripts tests` lists only the tool and the six-tools test
   file. The value is `KNOWN_FAILED_IDS + S13_TIMEOUT_IDS + (stale, every)`: 13 distinct ids.
   `KNOWN_FAILED_IDS` keeps 9 and `S13_TIMEOUT_IDS` keeps 2.
2. **The Phase 39 test keeps its eleven.** `tests/test_demo3_debt_suite_measurement.py` is
   unchanged. `_known_ids()` (`:304-305`) is `KNOWN_FAILED_IDS | S13_TIMEOUT_IDS`, so it is
   still 11. That module does not read `EXPECTED_FAILED_IDS` anywhere.
3. **The completeness comparator reports nothing.** At HEAD 6ead31fc83,
   `completeness_problems(*tree_facts(OPENING_COMMIT, HEAD), ITEMS, approved_items(R40))` returns
   `[]`. `EXPECTED_FAILED_IDS` is still signed under E7a. `tests/test_suite_shard_signed_list.py`
   holds no count of the expected ids. The partition test reads the procedure only for its
   pytest command lines (`test_suite_shard_partition.py:487-499`), so procedure lines 171-172
   are not pinned.
4. **The new tests are load-bearing.** The six-tools module was loaded in memory and six mutants
   applied to its `TOOLS` dict. No file was edited and no pytest process ran. Results, in the
   order (`test_the_eleven_…`, `test_the_expected_ids_add_exactly_…`,
   `test_the_demo0_provenance_ids_rule_is_load_bearing`):

   | Mutant | Result |
   |---|---|
   | clean | pass, pass, pass |
   | value set to the eleven | FAIL, FAIL, FAIL |
   | `union_problems` ignores `expected_failed` | pass, pass, FAIL |
   | default bound to the eleven | pass, pass, FAIL |
   | absent-only difference suppressed | pass, pass, FAIL |
   | value reordered | pass, FAIL, FAIL |
   | one id dropped | FAIL, FAIL, FAIL |

   Every mutant is killed by at least one test. The load-bearing test is the only one that
   kills the three `union_problems` mutants.

   The literal pins really pin. The tool and the test hold independent literals, compared as
   ordered tuples, and each name is checked by `ast` as a top-level def of
   `tests/test_demo0_summary.py` (`:403`, `:407`). The plant figures 14/19/20 and `failed 13`
   are literals, so they fail if X1 is reverted.
5. **Lint.** `ruff check` passes on both Python files. No physical line in either file is over
   100 columns. Procedure lines 171 and 172 are 100 and 99 columns.
6. **The plan-text edits are line-neutral.** Comparing d57da809cf~1 with HEAD:
   - each file keeps its line count;
   - the changed lines are exactly 40-07 {17, 257, 271, 279, 300}, 40-08
     {5, 6, 18, 135, 138, 161, 301, 309, 336} and procedure {171, 172};
   - there are 0 CRs on either side.

   The 40-08 Task 1 verify (`:135`) now expects `(True, [], [], [], True, 13, [], 0, True)`.
   That matches `measurement_record`'s `failed_ids` with 13 ids. 40-07's commands contain no
   count, because the route command and Task 2 verify call `union_problems` with its default.
   No document in scope cites the shifted tool or test line numbers.
7. **ROADMAP (out of code scope).** X6 replaces only the ruled phrase. The CR and LF counts of
   `.planning/ROADMAP.md` are 2186/2184 at 5859d89200, af8b627ccc and 6ead31fc83, so line
   endings are unchanged.

No Critical finding. The one Warning is a contradiction inside the edited 40-08 must-haves, on a
route that the rulings in RE do not cover.

## Warnings

### CR40R8-01: 40-08's must-have now fixes the measured pass as "the fifth pass 1", which contradicts its own D40-14 must-have and 40-07's two-pass route

**File:** `.planning/phases/40-six-shard-governed-suite/40-08-PLAN.md:18` (against `:21`,
and 40-07-PLAN.md's route, exit 0)

**Issue:** Line 18 now ends `the measured pass is the fifth pass 1 after plan 40-09`. The rest
of the plans still allow a second pass:
- Line 21 of the same must-have block still says "D40-14: when two passes ran, the record holds
  both as measured".
- 40-07's route still sends a fifth pass 1 that exits 0 (a shard at 3600 s or more, M2
  approved) into one automatic pass 2. On that route the measured pass is pass 2.
- RE Q6 rules only the case "PROBLEMS 0 and the route command EXIT 3".

So on the exit-0 route, the plans say three things:
- 40-07 says run pass 2 and measure it;
- 40-08:18 says the measured pass is pass 1;
- no ruling says which applies.

**Failure scenario:** The fifth pass 1 puts one shard over 3600 s and exits 0. The orchestrator
runs pass 2, which is clean (EXIT 3). It then dispatches 40-08, whose must-have names pass 1 as
the measured pass. The executor either:
- records pass 1, which has a shard over the ceiling. Task 1's verify catches that
  (`ceiling_problems` and `shards_at_or_over_ceiling`), so it fails closed but wastes a round; or
- treats line 18 as a stop and line 21 as permission, and resolves the conflict on its own
  reading.

Neither outcome is ruled.

**Fix:** Do not edit the plan unasked. Before the fifth pass starts, take one of the following
to the developer:
- (a) A fifth-pass exit 0 is a stop for the developer, with no automatic pass 2 under 40-09.
  Record this in 40-07-SUMMARY's new section before launch.
- (b) A ruled one-line, line-neutral amendment of `40-08-PLAN.md:18` to "the measured pass is
  the fifth pass 1 after plan 40-09, or its pass 2 under D40-14".

Either way, state the exit-0 case before pass 1 starts, not after it routes.

## Info

### CR40R8-02: The local `eleven` in the forged-prior-record test now holds 13

**File:** `tests/test_suite_shard_six_tools.py:951` (used at `:952` and `:965`)

**Issue:** `eleven = len(TOOLS["EXPECTED_FAILED_IDS"])` is computed, so the test stays correct.
But the name now says 11 while the value is 13. A reader checking the "failed" figure against the
name would be misled. X2's scope ("every assertion that pins eleven pins thirteen … nothing
else") did not cover renaming a local.

**Fix:** None needed now. If a later ruled edit touches the file, rename the local to `expected`
(or `thirteen`).

### CR40R8-03: 40-08 Task 2 points its executor at the Phase 39 predicate that hard-codes eleven

**File:** `.planning/phases/40-six-shard-governed-suite/40-08-PLAN.md:151`; the predicate is at
`tests/test_demo3_debt_suite_measurement.py:213-214`

**Issue:** The `read_first` list names `measurement_problems` from the Phase 39 module as the
pattern to follow. That predicate refuses any `known_failed_ids` whose length is not 11, with the
message "known_failed_ids is not a sorted list of eleven distinct ids". Line 161, after X4, asks
for thirteen. If an executor copies the pattern literally, it writes a predicate that fails on the
real 13-id record. This fails closed, but costs a fix round.

**Fix:** Do not edit the plan. In the 40-08 dispatch prompt, state that the Phase 40 known-id
count is `len(EXPECTED_FAILED_IDS)` (13) and is never the literal 11 copied from Phase 39.

### CR40R8-04: Three edited plan-prose lines and the X6 ROADMAP line run past the files' ~100-column wrap

**File:** `40-07-PLAN.md:279`, `40-08-PLAN.md:309`, `.planning/ROADMAP.md` (Phase 40 criterion
3, the X6 line)

**Issue:** The line-neutral constraint was met by lengthening single lines. No test or lint gate
reads these Markdown files for line length: the regression gate covers Python only, and the
procedure lines that are read stay at 100 or fewer. This is cosmetic only.

**Fix:** None. Re-wrapping would break the line-neutral rule and the line citations it protects.

---

Mutant script (scratch, untracked, outside the repository):
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/7233efb6-4194-4e1f-b97b-d1084e69d5a5/scratchpad/r8_mutants.py`.
It loads the test module with `runpy` and rebinds `TOOLS` entries in memory. No pytest process
was started, and no tracked file other than this review was written.

_Reviewed: 2026-10-16_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
