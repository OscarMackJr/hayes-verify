---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-11T00:00:00Z
plan: 51-29
base: c9d56ce9f4
head: 73ea3f787c
depth: deep
files_reviewed: 16
files_reviewed_list:
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-09-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-10-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD-PASS-1.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH-PASS-1.md
  - src/hayes_verify/demo0_summary.py
  - tests/suite_estimates.json
  - tests/test_demo0_summary.py
  - tests/test_demo0_summary_mutation_kills.py
  - tests/test_v61_closing_packet.py
  - tests/v61_closing_packet.py
findings:
  critical: 0
  warning: 2
  info: 6
  total: 8
status: issues_found
---

# Phase 51: Code Review Report (plan 51-29)

**Reviewed:** 2026-11-11. The diff is c9d56ce9f4..73ea3f787c, limited to the 16 paths the brief
names. The git-diff fallback was not used. The worktree bytes of the five amended plans equal
their bytes at 73ea3f787c.
**Depth:** deep
**Files Reviewed:** 16
**Status:** issues_found

## Summary

I found no Critical defect. Nothing found here would make a 51-09, 51-10 or 51-11 step fail after
the new F. The developer disposes of each finding; none is marked as recommended.

Checks that held, so no finding was filed for them:

- **G1 (51-26).** The checkers (`fig_source_problems` at `tests/test_v61_closing_packet.py:838`
  and the HEAD-blob variant near `:1205`) are not in the diff. The only changed expected values
  are `:312` and `:450`, both now `packet46.short(packet46.blob_id(...))`. `_fig_source`
  (`tests/v61_closing_packet.py:471`) reads `FIG_SOURCE_SHORT_ARMED` when called. The in-memory
  disarm leg expects 49 problems with full ids and restores state through `monkeypatch.undo()`.
  No other consumer compares a suite or EMS FIG ident against a full id. The two new tests bring
  the packet file from 39 to 41 tests, which matches `tests/suite_estimates.json:247-248`.
- **51-25 byte claims.** `git rev-parse 73ea3f787c:<path>` and `git hash-object` give the same
  ids: `51-SUITE-MISMATCH-PASS-1.md` = `17bb4e550a7051d1…`, `51-EMS-RECORD-PASS-1.md` =
  `1c27d8c006b0adc6…` (the same blob as `51-EMS-RECORD.md` at base), and `51-EMS-RECORD.md` =
  `3eec12319b0629a7…` (the skeleton). The rehearsal constants check out:
  `EMS_RECORD_2_COMMIT a01c5f0331` holds `1c27d8c006`, and `EMS_RECORD_1_COMMIT bd406f0e99` holds
  `cf522f42d2`.
- **Line-neutral amendments.** A byte-level comparison of base and head shows the same line
  count and no CRLF in all five plans. The only changed lines are exactly the ones the brief
  lists: 51-09 lines 51, 65, 86, 186 and 224; 51-10 lines 125, 137 and 226; 51-28 lines 5, 6 and
  43; 51-29 lines 5, 45, 92, 95 and 195; 51-30 lines 5, 72 and 135. Every edit keeps the line's
  prefix and suffix and changes only its middle.
- **`_copy_walk` (brief question).** `walk_milestone_commits`
  (`src/hayes_verify/demo0_summary.py:1285-1289`) returns three `tuple[str, ...]` values, so a
  shallow `dict(walk)` shares nothing mutable. A caller that replaces a key, which is what
  `test_walk_memo_copy_is_load_bearing` does, cannot reach the memo. No value is a mutable
  container on the real path. See CR5129-I1 for the substituted-walk case.
- **51-31 retry and refusal.** `_run_walk_git` (`:1181`) re-issues only on
  `_WALK_GIT_TIMEOUT_ERRORS`, which it reads when called. A non-zero return code is returned on
  the first attempt. `_walk_root_confirmed` (`:1200`) converts a timeout without retrying it.
  `repository_root_confirmed` catches only `OSError`, so its `TimeoutExpired` does reach the
  conversion. A targeted run of `tests/test_demo0_summary.py -k "memo or walk_git or timeout"`
  gave 15 passed in 1.51s.
- **51-33 harness.** `_run_leg` cannot turn a timeout into a kill. A timeout that persists
  raises `_KillerLegTimeoutPersisted`, a `RuntimeError` that `pytest.raises(AssertionError)` at
  `tests/test_demo0_summary_mutation_kills.py:948` does not swallow. Input-kind killers
  (M19-01..12) are pure `derive_terminal_status` calls, so a timeout cannot hide in a return
  value. The diff converts all six `killer()` call sites.
- **Test counts.** The diff adds 17 test functions to `tests/test_demo0_summary.py` and 10 to
  `tests/test_demo0_summary_mutation_kills.py`, which is the 27 that 51-30 line 72 states
  (2826 + 27 = 2853).
- **Carried item.** None of the 16 files reads, imports or cites `51-21-REHEARSAL.py.txt`. The
  only "51-21" strings in the test and packet modules are provenance comments for 51-21 Task 1.
  None of the 51-09, 51-10, 51-29 or 51-30 plans invokes it. Its REHEARSAL FAIL, caused by the
  synthetic R51-97 colliding with the real R51-97 heading, affects nothing in this surface.
- **G2.** `51-RED-OBSERVATIONS.md:3643` reads `**51-28 G2 clears after commit:** yes`, which is
  the condition 51-10 lines 125 and 137 gate on.

## Warnings

### CR5129-W1: the memo key does not cover every name the walk reaches, despite its docstring

**File:** `src/hayes_verify/demo0_summary.py:1315-1329` (`_walk_memo_key`) and `:1306`
(`_WALK_MEMO`)
**Issue:** The docstring says the key holds "the objects currently bound to every name the walk
reaches", and R51-106 fix 4 relies on that. It does not. The key leaves out names in the
module's own walk path:

- `_require_walk_sha` and `_WALK_COMMIT_SHA_RE`, called by `_read_commit_parents` and
  `_is_ancestor_of`;
- `WALK_GIT_TIMEOUT_ATTEMPTS` and `_WALK_GIT_TIMEOUT_ERRORS`, read by `_run_walk_git`;
- the provider globals that `_run_git` reads: `ALLOWED_GIT_VERBS`, `GIT_CONFIG_OVERRIDES`,
  `GIT_SUBPROCESS_TIMEOUT_SECONDS` and `_git_env` (and through it `os.environ`).

`_WALK_MEMO` is process-wide and never evicted. A caller that changes any omitted name, for
example a test that narrows `ALLOWED_GIT_VERBS` or `_WALK_COMMIT_SHA_RE` and expects the walk to
refuse, gets an earlier walk back without git being asked again. Mutants are protected
separately: `_WALK_PATH_SYMBOLS` (`tests/test_demo0_summary_mutation_kills.py:1038`) refuses any
declared mutant on `_require_walk_sha`, `_WALK_COMMIT_SHA_RE` and the timeout constants. That
protection is a static name list, though, and it does not cover the provider's globals. No
current test patches an omitted name and then goes through `_default_walk`. The existing timeout
tests at `tests/test_demo0_summary.py:1060-1100` call the helpers directly.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Either make the docstring state the actual coverage ("the names this module and
`_run_git` rebind in tests"), or add the omitted objects to the key. For example:

```python
        _require_walk_sha, _WALK_COMMIT_SHA_RE, WALK_GIT_TIMEOUT_ATTEMPTS,
        _WALK_GIT_TIMEOUT_ERRORS, stream_git_object_provider._git_env,
        stream_git_object_provider.ALLOWED_GIT_VERBS,
        stream_git_object_provider.GIT_CONFIG_OVERRIDES,
```

Pin the result with a test that changes one omitted name and asserts the walk runs again.

### CR5129-W2: the rehearsal hardcodes the porcelain count N0 = 268

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt:79`,
checked at `:776-777`
**Issue:** The rehearsal refuses unless `git status --porcelain` counts exactly 268 entries. That
was true at 73ea3f787c. Writing this review file makes it 269 until the file is committed, and
any later untracked scratch path changes it too. So the rehearsal cannot be re-run to
re-establish G2 without editing the driver. The G2 `yes` it recorded stands as recorded, but it
is not reproducible as written.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none. 51-10 reads only the recorded
`**51-28 G2 clears after commit:**` line, not a fresh rehearsal run.
**Fix:** Take N0 from an argument or from a measurement at the start of the run, and keep the
check as "unchanged across the run" rather than equal to a literal.

## Info

### CR5129-I1: `_copy_walk`'s "values are tuples" holds only for the real walk

**File:** `src/hayes_verify/demo0_summary.py:1309-1312`, `:1352`
**Issue:** The memo stores whatever `walk_milestone_commits` returns. When that function is
replaced (the key changes, so this cannot poison the real walk's entry), a substitute that
returns lists would have its stored lists shared with every caller, because the copy is shallow.
No current caller mutates a walk value.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Use `{k: tuple(v) for k, v in walk.items()}`, or say in the docstring that the guarantee
is conditional.

### CR5129-I2: `_is_environmental_timeout` matches the token anywhere in the exception text

**File:** `tests/test_demo0_summary_mutation_kills.py:1146-1152`
**Issue:** `m.WALK_GIT_TIMEOUT in str(exc)` treats as environmental any `Exception` whose text
merely contains the token, including a genuine killer assertion that quotes refusal names. Every
failure mode is safe: a retried leg that fails each time ends in `_KillerLegTimeoutPersisted`,
an error that never counts as a kill. A genuine deterministic failure that mentions the token
costs two extra runs and is reported as a persisted timeout rather than as its own message,
which can mislead triage.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Match the refusal prefix `walk_milestone_commits: WALK_GIT_TIMEOUT:`.

### CR5129-I3: the rehearsal's G2 `yes` rests on one excused test and one substituted M19-34 pass

**File:** `51-28-REHEARSAL.py.txt:98-104` (SUBSTITUTIONS), `:210` (`substitute_shard_1`),
`:309-358` (`is_clone_limitation` and `limitation_ids`), `:475` (`g2_outcome`)
**Issue:** The rehearsal leaves two things unproven. First, the shard-1 input has M19-34 changed
from FAILED to PASSED by substitution, so the EQUAL leg was never rehearsed against real pass-2
bytes. Second, `test_the_selfkey_outcome_also_needs_the_round_two_plants` is excused in both
PRE-COMMIT and POST-COMMIT as the named clone limitation (R51-113), so the rehearsal never showed
that test passing after the records commit. Both are disclosed and both are tightly bounded:
`ids_pin`, the exact first and second `E ` lines, and the allowed-items set. In the real
worktree the import resolves in-repo, so the test runs normally there.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none expected. If that test fails in the
real 51-10 run, it is "any other failure" under 51-10 line 125 and stops as designed.
**Fix:** None required. Record in 51-10's ledger that this test was never rehearsed after the
commit.

### CR5129-I4: the rehearsal classifier explains an item by suffix alone

**File:** `51-28-REHEARSAL.py.txt:443-453` (`section_explained`)
**Issue:** `item.endswith(suffixes)` explains any item that ends with the fixed suffix of the
date or window template, whatever comes before it. An unrelated problem that happens to end with
the same suffix text would be classified as a rehearsal mark. `full_diff_items` already insists
on a `[]` minus side and a list-of-str parse, which narrows this.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none, since the classifier is rehearsal-only.
**Fix:** Also match the prefix shape (for example the problem name followed by the expected
separator).

### CR5129-I5: 51-31-BUILD-CHECK compares builds whose second build is served from the memo

**File:** `51-31-BUILD-CHECK.py.txt:72-77` (`build_once`), `:123-133` (`mode_double`)
**Issue:** `--double` runs `main` twice in one process. After 51-32, the second build's walk
comes from `_WALK_MEMO`. "BUILD EQUAL True" between the two outputs therefore shows that a memo
hit reproduces the build. It does not show that two independent walks agree. Separately,
`committed_summary` (`:102-113`) runs `git diff` with the inherited environment instead of the
provider's `_git_env` hygiene, so an exported `GIT_DIR` could redirect it.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Pair `--double` with two separate `--build` processes, and run `git` with `GIT_DIR` and
`GIT_WORK_TREE` removed from the environment.

### CR5129-I6: the 51-29 surface check is stricter than its prose

**File:** `51-29-PLAN.md:92`
**Issue:** The amended expression is `fixed | (extra - {ph + '51-RED-OBSERVATIONS.md'})`, where
`extra` comes from `glob('51-3[1-9]-PLAN.md')`. A future 51-36..51-39 plan that names another
`files_modified` path would make this already-closed check fail on re-run. That differs from the
"of 51-31..51-35" scope stated at `:45` and `:95`. This is line-neutral and correct at
73ea3f787c.
**Effect on 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Glob `51-3[1-5]-PLAN.md`.

---

_Reviewed: 2026-11-11_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
