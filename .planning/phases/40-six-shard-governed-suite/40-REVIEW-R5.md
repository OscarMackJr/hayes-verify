---
phase: 40-six-shard-governed-suite
reviewed: 2026-10-14T00:00:00Z
depth: deep
diff_base: eca0900ebd
head: 367092641a
files_reviewed: 3
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_six_tools.py
  - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
findings:
  critical: 0
  warning: 2
  info: 8
  total: 10
status: issues_found
---

# Phase 40: Code Review Report, round 5 (the round-4 fixes)

**Reviewed:** 2026-10-14
**Depth:** deep (the tool, its tests and the procedure, traced against plans 40-07 and 40-08)
**Files Reviewed:** 3
**Status:** issues_found
**Finding prefix:** `CR40R5-`. This is a new file. Earlier review files are not touched.

## Summary

**Scope.** The diff `eca0900ebd..367092641a`: five commits, from `d533970e9d` to `367092641a`,
over the three files listed. These were read as context only and not reviewed:

- `40-RULINGS-REVIEW-R4.md`, which holds the rulings. Each fix was measured against them.
- `40-REVIEW-R4.md`, `40-07-PLAN.md`, `40-08-PLAN.md`, `40-CHECKPOINT-SHARD-EDITS.md`,
  `40-RUN-PREREGISTRATION.md`, `CLAUDE.md` and the dispatch template.

No ruling is re-ruled here.

**No Critical.** Nothing found blocks the 40-07 frozen commit. The plans' actual two-pass flow
works end to end against real-shaped outputs (probe `probe_e2e.py`, B to D). The two Warnings
are in the standing procedure and in test strength. Neither changes what 40-07 or 40-08 do as
written.

### What holds (each checked by a probe I ran)

**CR40R4-01.** The estimates test passes when `ESTIMATES_PATH` points at the file left by the
step-(2) trim, which holds `entries: []` (`mutants_r5.py`, last line: `PASS`).

**CR40R4-02.** I extracted the procedure's fenced trim command from the procedure text and ran it
verbatim in a copy root (`probe_trim.py`):

- **Over the three real Phase 39 junit files:** the command leaves the estimates file
  byte-identical, because no estimated file is timed there. The tool still loads the file.
- **Over six junit files that time every manifest file:** the command writes `entries: []`, LF
  only. `load_estimates` then returns `{}`.

**CR40R4-05.** `union_problems` refuses any skipped id outside a literal one-id set in its body,
and nothing else changed. The fix matches Q4 exactly. The known id was tested both ways:

- `SKIPPED` in pass 1: accepted.
- `PASSED` in pass 2: also accepted, rc 0, `MANIFEST measured` (`probe_e2e.py` C).

So a known id that does not skip is not a false refusal. A known id that fails or errors is still
refused, through the failed-set and error conditions.

**CR40R4-07.** Each check the ruling names is present:

- an ISO date checked by `fromisoformat`;
- 40 lowercase hex characters plus `git cat-file -e <id>^{commit}`;
- a permutation of `shard-1` to `shard-6`;
- a pass number of 1 or 2;
- a prior record whose pass is 1 and whose single run re-checks.

Everything is inside the existing bodies, with no new top-level name in the tool. `ruff` is
clean, and no line is longer than 100 characters.

**`git cat-file` from the repository root and from elsewhere.** `root` comes from `__file__`.
The 40-08 form, `scripts/suite_shard_tools.py` run from the repository root, works (B and C). An
absolute script path run from a foreign cwd also works (D).

**A genuine CEILING pass 1, then pass 2** (`probe_e2e.py` B and C):

- CRLF outputs with `=` padding, the `(h:mm:ss)` suffix and a `3 warnings` term.
- A re-assigned pass-2 manifest.
- The pass-1 call uses the pass-1 blob manifest and no `--write-manifest`. It prints
  `RECORD pass 1 collected 24` / `CEILING shard-1`, with rc 1.
- The pass-2 call has `--prior-record` and `--write-record` on the same path. It prints
  `RECORD pass 2 collected 24` / `MANIFEST measured`, with rc 0.
- The resulting record holds passes `[1, 2]` and ceiling lists `[['shard-1'], []]`.

So the prior-record re-check accepts a genuine pass-1 record built by the same tool.

**The six-tools file.** It runs `21 passed in 14.01s` (`review-r5/six-tools.txt`).

**The procedure's fixed lines.** `D4 answer: "Every case"` (line 204) and
`D5 answer: "Next lightest"` (line 97) each appear exactly once. The file has no CR byte.

**The procedure's commit-composition prose matches the record.** M1 `c4480549e7` holds the
manifest, the weights record and three test files. 40-07 F2 holds four paths.

**Porcelain count.** It was 266 before this report and is 267 with it.

## Probes run

Everything is under `C:/temp/standars/hayes-verify-run40-outputs/review-r5/` and was run with
`./.venv/Scripts/python.exe`. The only repository file written is this report. The only pytest
process was a single run of the six-tools file, in the foreground, under one minute, with no
other test process running.

| Probe | What it does | Result |
|-------|--------------|--------|
| `probe_e2e.py` (`.out`) | Two-pass CEILING flow as subprocesses, with real-shaped outputs. A: the procedure's fenced pass-1 command after pass 2. B and C: the 40-08 flow. D: a foreign cwd. E1 and E2: a no-ceiling pass 1 used as the prior. F: pass 2 at pass 1's commit and order | A `REFUSED shard-2 ran an id outside its files`. B rc 1, `CEILING shard-1`. C rc 0, `MANIFEST measured`. D rc 1, `CEILING shard-1`. E2 rc 0. F rc 0 |
| `probe_literal.py` (`.out`) | The procedure's § Record followed literally after two passes. `$SP/shard-<n>.txt` and the live manifest then hold pass-2 data | Both calls rc 0. Pass-1 seconds and sha256 equal pass 2's. Pass-1 ceiling list `[]`. `MANIFEST measured` |
| `probe_trim.py` (`.out`) | The procedure's fenced trim command, extracted from the procedure text and run in a copy root | real39: unchanged, loads. six-all-timed: `entries: []`, CR 0, loads `{}` |
| `mutants_r5.py` (`.out`) | 20 single-text mutants of the new code, in memory, against 10 measure-record and union tests. Also the CR40R4-01 test run over the trimmed file | Killed: N01, N02, N05, N19, N21, N22, N23, N24, N25. Survived: N06 (equivalent under the test cwd), N10, N11, N12, N13, N14, N15, N17, N18, N20. CR40R4-01 test: `PASS` |
| `tag/` | `measure-record --run-commit 9dc15b01a5…` (an annotated tag object) | `RECORD pass 1 collected 24`, rc 0. The record's `run_commit` is a `tag` object |

## Warnings

### CR40R5-01: After the CR40R4-03 rewrite, the procedure's two-pass record flow records pass 2 twice, and the tool accepts it silently

**Severity:** Warning. This does not block 40-07, because plans 40-07 and 40-08 do not follow
the procedure's paths here.

**File:**

- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:170-181`, with `:113`, `:133` and `:158` (the
  `$SP` output names)
- `scripts/suite_shard_tools.py:735-811`

**Issue.** The round-4 fix moved every `measure-record` call to after the last pass (lines
170-177), which matches the ruling. Three things in the procedure were not changed to suit that
move:

1. **Shared output paths.** Every pass writes the same `$SP/collect-whole.txt` and
   `$SP/shard-<n>.txt`/`.xml` (lines 113, 133). A second pass therefore overwrites pass 1's
   outputs before the pass-1 call that now has to read them.
2. **The live manifest.** The fenced pass-1 command reads `--manifest tests/suite_shards.json`
   (line 180). After a re-assignment, that file is the pass-2 manifest. Plan 40-08 Task 1 handles
   this correctly by reading `git show <F>:tests/suite_shards.json`. The procedure never says to.
3. **`--write-manifest`.** The fenced pass-1 command carries `--write-manifest`, while line 176
   says it is given only on the measured (last) pass's call.

The tool does not catch the result. The prior-record re-check accepts a pass 1 with no shard at
the ceiling. It also accepts a pass 1 whose commit, order or output hashes give it away as pass
2's data.

**Failure scenario, reproduced.**

- **Pass-1 outputs kept, live manifest used (`probe_e2e.py` A).** This is a false refusal:
  `REFUSED shard-2 ran an id outside its files`.
- **Literal flow, outputs overwritten (`probe_literal.py`).** The pass-1 call over pass-2's
  outputs and pass-2's manifest, with pass 1's commit `409ceff8a2`, gives rc 0. The pass-2 call
  then gives rc 0 and `MANIFEST measured`. The record holds two passes with identical seconds and
  identical `output_sha256`, and pass 1's `shards_at_or_over_ceiling` is `[]`.

The CEILING measurement that justified pass 2 is gone from the record. D40-14 requires "both
runs ... recorded as measured, never adjusted". A later phase that follows the procedure, such
as SHARD-05 in Phase 45, would hit this.

**Fix.**

- **Procedure, E9 edit, needs a ruling.**
  - Write each pass under its own directory, `$SP/pass-<p>/`, as 40-07 does.
  - In § Record, say that the pass-1 call reads `--manifest` from
    `git show <F1>:tests/suite_shards.json`, as 40-08 Task 1 does.
  - Remove `--write-manifest` from the fenced pass-1 command, or add a separate fenced pass-2
    command.
- **Code, optional, needs a ruling** (it is a new condition on CR40R4-07). The prior-record
  re-check could also require all of:
  - `one["shards_at_or_over_ceiling"] != []`;
  - `one["run_commit"] != args.run_commit`;
  - no overlap between the prior's `output_sha256` values and the current ones.

### CR40R5-02: Nine sub-conditions of the prior-record re-check have no planted control

**Severity:** Warning (the CR40R4-07 ruling says "Planted controls added")

**File:**

- `scripts/suite_shard_tools.py:747`, `:770`, `:779`, `:781-784`, `:793-803`, `:480`
- `tests/test_suite_shard_six_tools.py:793-878`

**Issue.** Each of the 19 forged cases in
`test_the_measure_record_command_refuses_a_prior_record_that_does_not_recheck` breaks one field.
Several checks are compound, though, and only one limb of each is ever exercised. Each mutant
below survives every measure-record and union test (`mutants_r5.py`):

| Mutant | What it removes |
|--------|-----------------|
| N10 | `type(old["measured_pass"]) is not int`, so a `measured_pass` of `true` is accepted as 1 |
| N11 | `== old["unsharded_collected"]` from the collected-total chain |
| N12 | `one["collected_total"] ==` from the same chain |
| N13 | `== old["known_failed_ids"]` |
| N14 | `sum(row["failed"]) == len(EXPECTED_FAILED_IDS)` |
| N15 | the collect-only `output_sha256` from the sha256 check |
| N17 | the order of the six names (a `sorted(...)` comparison passes too) |
| N18 | the `files != listed` coverage check in `measurement_record`, which is the only check on a prior run's file lists (round 4's M16 still survives) |
| N20 | `set(only) == {"source","collected","output_sha256"}` |

N06 (dropping `cwd=root`) is equivalent under pytest's cwd. Probe D shows that `cwd=root` is
what makes a foreign cwd work.

Under CLAUDE.md § Threat models, a check that no test exercises is an intention, not a
mitigation.

**Fix (additive, in the same test's `cases` tuple).** Add one forged case per limb:

- `set_in("unsharded_collected", n + 1)` gives "the collected total".
- `set_in("runs", 0, "collected_total", n + 1)` gives "the collected total".
- `set_in("known_failed_ids", [])` gives "the failed ids".
- `set_in("runs", 0, "shards", 0, "failed", 0)`, with `passed` raised by 1 so the shard count
  still holds, gives "the failed ids".
- `set_in("runs", 0, "collect_only", "output_sha256", "x")` gives "the sha256 values".
- Swapping `shards[0]` and `shards[1]` gives "the six shards".
- `set_in("runs", 0, "collect_only", "extra", 1)` gives the run-shape message.
- `set_in("measured_pass", True)` gives the measured-pass message.
- Moving one file between two prior shards' `files`, or dropping one, gives the
  `measurement_record` message.

No assertion changes.

## Info

### CR40R5-03: A prior record from a pass that needed no second pass is accepted

**File:** `scripts/suite_shard_tools.py:735-811`

**Issue.** The re-check checks that the pass-1 record is consistent with itself. It does not
check that the record is a pass that warranted a second one. Two probes show this:

- `probe_e2e.py` E2: a pass-1 record with every shard under 3600 s is accepted as the prior. The
  result is rc 0, a two-pass record.
- `probe_e2e.py` F: pass 2 at pass 1's commit and in pass 1's order is accepted.

Plan 40-07's route command (exit 0 only on `SECOND_PASS True`) and its reverse-order rule are
the gates that actually apply here. The ruling did not ask for these conditions, so the code is
as ruled.

**Fix.** See CR40R5-01, code part. It needs a ruling.

### CR40R5-04: `commit_ok` accepts an annotated tag object id, and does not scrub `GIT_*`

**File:** `scripts/suite_shard_tools.py:647-657`

**Issue.** `git cat-file -e <id>^{commit}` peels tags, so a tag object's id passes.
`measure-record --run-commit 9dc15b01a5cff1906950b36871f3996d321bb7bd` (a `tag`) gives
`RECORD pass 1`, rc 0, and the record's `run_commit` is a tag id.

The ruling's literal wording, "a 40-hex object in the repo", is met. The docstring, "resolves as
a commit", is not.

The subprocess also inherits `GIT_DIR` and `GIT_WORK_TREE`. The repository's own provider tests
treat an unscrubbed git as a known hazard (`tests/test_aa4_git_object_provider.py:290-297`).

**Fix.** Use `git cat-file -t <id>` and compare its output with `commit`, or use
`rev-parse --verify <id>^{commit}` and compare its output with `<id>`. Pass `env` with the
`GIT_*` variables removed.

### CR40R5-05: The procedure does not state the new refusals

**File:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:161-165`, `:184-186`

**Issue.**

- **§ Union check** lists four requirements and says `PROBLEMS 0` appears "only when every
  requirement holds". The ruled fifth requirement, no skipped id outside the one Phase 39 id, is
  not stated. A reader learns that a new skip is a stop only from the code.
- **§ Record's refusal list** omits the date, commit, order, pass-number and prior-record
  refusals.

The rulings routed CR40R4-05 and CR40R4-07 to code only, so this edit was not asked for.

**Fix.** At the next E9 opportunity, add one sentence to each section. This needs a ruling.

### CR40R5-06: The tool's docstring says "Launches nothing", but it now starts `git`

**File:** `scripts/suite_shard_tools.py:1`

**Issue.** `measure-record` now runs `git cat-file`. The first docstring line, which `main` also
uses as the argparse description, says it launches nothing. The claim that it never starts
pytest and never touches the network still holds.

**Fix.** Change the line to "Launches no test run". This is a docstring-only edit.

### CR40R5-07: The six-tools estimate is out of date, with negligible impact

**File:** `tests/suite_estimates.json:21-23`

**Issue.** The entry reads `15 passed in 10.59s`. The file now holds 21 tests and ran
`21 passed in 14.01s` here; the fixer measured `18.90s`.

**Impact.** The 40-05 assignment gave the file a weight of 10.59 s on shard-2 (`2698.95` LOAD).
The real cost is about 3.4 to 8.3 s more, which is 0.1 to 0.3 % of the shard. That is
immaterial against the roughly 900 s of ceiling headroom.

Neither pass is affected:

- **Pass 1** is timed by junit and judged on the summary line, so the estimate never enters the
  measured figures.
- **Pass 2** trims the entry, because the file is then timed.

The entry no longer meets the literal D40-09 rule ("the file's own single-file run") for the
committed file. No test notices.

**Fix.** None before 40-07; the 40-05 assignment is committed and must not be re-derived. State
the drift in the 40-07 SUMMARY. A later re-estimate happens only through the procedure.

### CR40R5-08: Threat row T-40-28 still names the test that cannot tell the two counts apart

**File:** `.planning/phases/40-six-shard-governed-suite/40-04-PLAN.md:316` (context, not edited)

**Issue.** The row still cites
`test_the_measure_record_command_builds_a_canonical_record_from_the_outputs`, where 17 equals
17. The threat is now actually enforced by two tests:

- `test_the_measure_record_command_refuses_shard_counts_that_miss_the_collect_only_count`: the
  refusal makes the shard sum and the collect-only count equal at command level.
- `test_unsharded_collected_is_the_collect_only_count_not_the_shard_sum`: the unit-level 9
  against 7.

**Fix.** Record the corrected citation in the phase's disposition or SUMMARY. Do not rewrite an
executed plan.

### CR40R5-09: The `RUN_COMMIT` deviation is acceptable

**File:** `tests/test_suite_shard_six_tools.py:518-527`

**Issue.** Several points support it:

- It is required: a planted all-`a` id now fails `commit_ok`.
- `409ceff8a2` is an ancestor of HEAD (`git rev-list HEAD | grep -cx` gives 1), and its type is
  `commit`.
- No pre-existing assertion read `run_commit`, so this is a change to the plant input, not to
  an assertion.
- The negative controls are sound: zeros, a pinned blob id, and the upper-case form.

**Cost.** The measure-record tests now need `git` on `PATH` and that object in the repository's
object store. Rewriting history, or making a shallow copy, would turn them red. Nothing asserts
that the record holds the `--run-commit` it was given.

**Fix.** None required. Optionally, assert `record["runs"][0]["run_commit"] == RUN_COMMIT` in
the canonical-record test. That would be an additive assertion.

### CR40R5-10: 40-08's route gate wording does not name the two-pass route

**File:** `.planning/phases/40-six-shard-governed-suite/40-08-PLAN.md:115-116` (context, not
edited)

**Issue.** Task 1 says: "Confirm from `40-07-SUMMARY.md` that the route was 'all six under
3600 s'; otherwise stop." Plan 40-07 names the two-pass route "two passes, all six of pass 2
under 3600 s". An executor that matches the phrase literally would stop in the very case
CR40R4-03 was fixed for. The intent is clear from the rest of Task 1, which builds pass 2 with
`--prior-record`.

**Fix.** In the 40-08 dispatch prompt, name both accepted route phrases. The plan text needs no
edit.

---

_Reviewed: 2026-10-14_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
