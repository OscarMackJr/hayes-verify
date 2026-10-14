---
phase: 40-six-shard-governed-suite
round: 6
reviewed: 2026-10-14T00:00:00Z
depth: standard
diff_base: d8f6b0d979
head: 3979335c7a
commits:
  - c6efa2b95c
  - 9bfb44ad10
  - 3979335c7a
files_reviewed: 2
files_reviewed_list:
  - tests/test_suite_shard_six_tools.py
  - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
context_read:
  - scripts/suite_shard_tools.py (unchanged in range)
  - .planning/phases/40-six-shard-governed-suite/40-REVIEW-R5.md
  - .planning/phases/40-six-shard-governed-suite/40-RULINGS-REVIEW-R4.md
  - .planning/phases/40-six-shard-governed-suite/40-07-PLAN.md
  - .planning/phases/40-six-shard-governed-suite/40-08-PLAN.md
  - .planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md
  - C:/temp/standars/hayes-verify-run40-outputs/fix-r5/
findings:
  critical: 0
  warning: 1
  info: 1
  total: 2
status: issues_found
---

# Phase 40: Code Review Report, round 6 (fixes of round 5)

**Reviewed:** 2026-10-14
**Depth:** standard
**Files Reviewed:** 2
**Status:** issues_found (0 Critical, 1 Warning, 1 Info)

## Summary

This round reviews only the three round-5 fix commits: CR40R5-02 (a new test), CR40R5-01 (per-pass
directories, and the pass-1 manifest read from its frozen commit) and CR40R5-05 (the skip-set and
measure-record refusals stated in prose). `scripts/suite_shard_tools.py` is unchanged in this range
and was read as context.

What holds:

- **Multi-pass flow.** Each pass's outputs go to their own directory. The pass-1 call reads the
  pass-1 manifest from `git show <FROZEN_COMMIT_1>:tests/suite_shards.json`. `--write-manifest`
  appears only on the measured pass: it is added to the pass-1 call when there is one pass, and
  appears only on the pass-2 call when there are two. This matches 40-07 (`$RUN` = `pass-1\` /
  `pass-2\`, both passes kept) and 40-08 Task 1 (the git-show scratch manifest for pass 1,
  `--write-manifest` only on the measured pass). I traced it against `_cmd_measure_record`:
  - A pass-2 call with no `--prior-record` is refused by `measurement_record` with "pass 2 is
    not pass 1".
  - The pass-1 `CEILING` writes the record and not the manifest.
  - The pass-2 call keeps pass 1's row unchanged, because `collected_total` and the ceiling list
    are recomputed and are required to match.
  - The prior run's coverage is checked against the pass-2 manifest's file set, which a
    re-assignment does not change.
- **Fenced commands.** Every interpreter token is `./.venv/Scripts/python.exe`. The new `git show`
  line has no python or pytest token. There is no base-temp flag, and no pytest token falls outside
  `ALLOWED_PYTEST_TOKENS`. The fixer's partition runs are green.
- **Fixed lines.** `D4 answer: "Every case"` (line 252) and `D5 answer: "Next lightest"`
  (line 104) each appear exactly once (`grep -c` = 1). They match the verbatim selections in
  `40-CHECKPOINT-SHARD-EDITS.md:109` and `:126`. The ruling labels quoted at lines 174 and 223-224
  ("Skips = known set (Recommended)", "Validate inputs (Recommended)") match
  `40-RULINGS-REVIEW-R4.md:59` and `:46`. The skip literal set the prose describes is the one in
  `union_problems` (`suite_shard_tools.py:403-411`).
- **New test.** It is purely additive: the diff only appends lines 879-958, and no existing node
  changes. Its ten cases map onto the nine round-5 mutants: N10 `passtrue`, N11 `unshard`, N12
  `run_total`, N13 `known`, N14 `shard_failed`, N15 `onlysha`, N17 `swapped`, N18
  `dropped`/`stray`, N20 `onlyextra`.
  - Each case changes one limb, and it is the limb named in the case. Each case asserts the exact
    refusal line and that nothing new was written. The case ends with a positive control (an
    unforged copy builds pass 2).
  - The limbs it does not plant are already covered by the round-4 test: `collect_only.collected`
    by `total`, `one["failed_ids"]` by `failed`, and the per-shard sha by `sha`.
  - The fixer's mutation run (`fix-r5/mutants_r5_fix.out`) shows all nine KILLED by this test.
    N06 still survives, and that is the documented equivalent mutant.
  - I re-ran the test on its own: `1 passed in 2.08s`.
  - The only external dependency is `git cat-file` on `RUN_COMMIT`, which the existing
    measure-record tests already use. The test adds no new environment dependency and nothing
    that could make it flaky.

No new fail-open was found. The one defect is a false stop: the procedure never says to create the
new pass directories, so its commands, run exactly as written, fail. It fails closed.

## Warnings

### CR40R6-01: No step creates `$SP/pass-1/` or `$SP/pass-2/`, so the fenced commands that write there fail as written

**File:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:25-28`, `:76`, `:120-122`, `:140`,
`:245-247`

**Issue.** Round 5 moved every run output from `$SP` (the session scratchpad, which always exists)
to the per-pass directories `$SP/pass-1/` and `$SP/pass-2/`. No step creates them. The procedure,
40-07 and 40-08 contain no `mkdir`.

**Failure scenario.** Two places fail, both as a stop:

1. The first command of a pass, `pytest --collect-only ... > "$P/collect-whole.txt" 2>&1`, fails in
   Git Bash at the redirect. The shell prints `No such file or directory` and exits 1, and pytest
   never starts. Probe: a redirect into a directory that does not exist printed that error and
   returned `redirect exit=1`.
2. The pass-2 re-assignment comes before any pass-2 output, so `$SP/pass-2/` does not exist yet
   when it runs. The fenced `assign ... --table-out "$P/durations.txt"` with `$P` = `$SP/pass-2`
   then raises an uncaught `FileNotFoundError` from `_write_text` (`suite_shard_tools.py:569`).
   The output is a traceback, not a `REFUSED` line. The table is written before the manifest, so
   neither the manifest nor the weights record is written. Probe
   `C:/temp/standars/hayes-verify-run40-outputs/review-r6/probe_missing_pass_dir.py` printed
   `ESCAPED FileNotFoundError ... pass-2-not-made\durations.txt` and
   `manifest written False weights written False`.

Both fail closed: no wrong figure is recorded, and the post-launch check (output file exists and is
not empty) catches case 1. But the commands do not run as written, and an orchestrator reading
case 2's traceback has to work out what went wrong in the middle of the automatic pass. The
fixer's own literal probe (`fix-r5/probe_literal_fixed.py:110`) runs `mkdir(parents=True)` on the
pass directories before replaying the fenced commands, so it never exercised this path.

**Fix.** Add a fenced command that creates the pass directory before anything writes into it, and
say when to run it. For example, at the end of the § Notation paragraph (after line 28):

````
Before the first command of a pass, and before the assignment for pass 2, create its directory:

```
mkdir -p "$P"
```
````

The `mkdir` line has no python or pytest token, so `command_problems` accepts it. Run
`tests/test_suite_shard_partition.py` after the edit.

## Info

### CR40R6-02: The pass-2 call rests on a premise that is false as stated, and it does not check the live manifest against pass 2's frozen commit

**File:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:205-207`, `:210`

**Issue.** Lines 205-207 say: "Nothing is committed between the end of pass 2 and the record, so
the live `tests/suite_shards.json` is the manifest of pass 2's frozen commit." The plans do commit
in between. 40-07 writes and commits `40-07-SUMMARY.md` and its tracking after the last pass, and
40-08 Task 1 records afterwards. The conclusion still holds today, because none of those commits
touches `tests/suite_shards.json`. But the procedure gives no command that checks it. Unlike the
pass-1 call, the pass-2 call takes `--manifest` from the live file rather than from
`<FROZEN_COMMIT_2>`.

**Failure scenario.** None reachable under the current plans. If a commit between F2 and the record
did change the manifest, `ran an id outside its files` or the coverage check would most likely
refuse, so this does not fail open. It is a false statement in prose, not a live defect.

**Fix.** Narrow the sentence to "Nothing that changes `tests/suite_shards.json` is committed
between...". Optionally, make pass 2 symmetric with pass 1:
`git show <FROZEN_COMMIT_2>:tests/suite_shards.json > "$SP/manifest-pass-2.json"`, then
`--manifest "$SP/manifest-pass-2.json"`. Keep `--write-manifest tests/suite_shards.json`.
`measured_manifest` builds from the `--manifest` input, so the written file is F2's manifest plus
the figures.

---

Scratch: `C:/temp/standars/hayes-verify-run40-outputs/review-r6/`. No repository file other than
this review was written. Porcelain count before and after: 266, not counting this new file.

_Reviewed: 2026-10-14_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
