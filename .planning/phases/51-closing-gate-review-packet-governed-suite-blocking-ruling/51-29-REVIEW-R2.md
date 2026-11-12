---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-11T00:00:00Z
plan: 51-39
round: R2
base: ca8f0dc202b2b01758c0a1576b1369d49eb13ebb
head: 0285679f5dfe87cb2ef6485037ac97ff6946f6ed
depth: deep
files_reviewed: 8
files_reviewed_list:
  - src/hayes_verify/demo0_summary.py
  - tests/test_demo0_summary.py
  - tests/test_demo0_summary_mutation_kills.py
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-10-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
findings:
  critical: 0
  warning: 1
  info: 9
  total: 10
status: issues_found
---

# Phase 51: Code Review Report (plan 51-39, round R2 of the 51-29 loop)

**Reviewed:** 2026-11-11. The diff is ca8f0dc202..0285679f5d, limited to the eight paths the brief
names and read path by path with `git diff B H -- <path>`. The git-diff fallback was not used.
`51-RED-OBSERVATIONS.md`, including its CR5129-I3 record, is out of scope (R51-130), as are the
SUMMARYs, the new plan files and `51-38-AMEND-CHECK.py.txt`. Those were read only for context. The
worktree bytes of the three plans equal their bytes at H.
**Depth:** deep
**Files Reviewed:** 8
**Status:** issues_found

## Summary

I found no Critical defect. Each fix does what its ruling names: R51-122, R51-123, R51-124,
R51-125, R51-126 (the 51-10 half), R51-127 and R51-128, plus the R51-121 glob. None of the findings
below would make a 51-30, 51-09, 51-10 or 51-11 step fail after the new F. The one Warning is about
how a 51-30 gate selects its file; it is not about any value that gate reads today. The developer
disposes of each finding, and none is marked as recommended.

Checks that held, so no finding was filed for them:

- **W1 / R51-122, key contents.** `_walk_memo_key` (`src/hayes_verify/demo0_summary.py:1315-1348`)
  gained exactly the 9 entries the disposition lists: `_require_walk_sha`, `_WALK_COMMIT_SHA_RE`,
  `WALK_GIT_TIMEOUT_ATTEMPTS`, `_WALK_GIT_TIMEOUT_ERRORS`, the provider's `ALLOWED_GIT_VERBS`,
  `GIT_CONFIG_OVERRIDES`, `GIT_SUBPROCESS_TIMEOUT_SECONDS` and `_git_env`, and
  `tuple(sorted(_git_env().items()))`. Every entry is read at call time.
  `stream_git_object_provider.py` is not in the diff (R51-106).
- **W1, docstring.** I traced every name the walk reaches from `_default_walk`: the two lambdas,
  `_read_commit_parents`, `_is_ancestor_of`, `_run_walk_git`, `_run_git` and `_git_env`. Each one
  is either in the key or named in the exclusion paragraph with a reason that holds.
  `repository_root_confirmed` runs before the lookup on every call. `Demo0SummaryRefusedError`
  only shapes a refusal, and a refusal is never stored. `ALLOWED_GIT_ENV_NAMES` acts only through
  the snapshot. A few names are left unlisted, and none of them can change a stored walk:
  `WALK_GIT_TIMEOUT` and `UnsupportedGitVerbError` appear only on raising paths, and `_copy_walk`
  and `_walk_root_confirmed` run on every call. The docstring is now true for the real objects.
  For edge values, see CR5129R2-I1.
- **W1, hashability, equality and determinism.** On the real path every entry is hashable:
  functions, a compiled `re.Pattern`, an `int`, a tuple of exception classes, a `frozenset`, a
  tuple of `str`, and a tuple of `(str, str)` pairs. `re.Pattern` compares by pattern and flags,
  so "an equal value keeps the key" holds for it. A function compares by identity, which is why
  `_same_git_env` changes the key. The snapshot is `sorted` over string pairs, and neither
  `demo0_summary` nor the provider writes `os.environ` (grep found no `os.environ` writes,
  `putenv` or `setenv`), so two calls in one process build equal keys. The pin test's last
  assertion, a memo hit under an unchanged environment, shows this.
- **W1, the 2 tests.** `test_a_rebound_walk_path_constant_or_git_env_is_never_served_a_memoized_walk`
  (`tests/test_demo0_summary.py:1455`) rebinds all 8 named objects one at a time, each to an
  *unequal* value: a different regex, `+1`, a longer tuple, a 3-verb frozenset, a longer override
  tuple, and a distinct function object. It undoes each rebinding before the next. It then changes
  the snapshot alone through `TMPDIR`, which is in `ALLOWED_GIT_ENV_NAMES`. Dropping any one entry
  from the key turns one of its assertions red. The load-bearing leg `test_walk_memo_key_reach_is_load_bearing`
  (`:1499`) swaps in the pre-R51-122 9-tuple, makes three unequal rebindings, and shows that the
  stale walk is served. The armed half shows it is not. All four new `test_demo0_summary.py` tests
  passed when run as single nodes (0.20-0.25 s each).
- **I1 / R51-124.** `_copy_walk` (`:1309-1312`) returns `{k: tuple(v) for k, v in walk.items()}`.
  On the real path the values are already tuples, so the bytes are identical. The pin
  (`test_a_list_returning_walk_is_never_shared_through_the_memo`, `:1524`) fails under the old
  `dict(walk)`, because it serves lists and the producer's later `append` would leak. The leg
  (`test_walk_memo_tuple_copy_is_load_bearing`, `:1541`) shows the leak with `_copy_walk = dict`
  and its absence once restored.
- **I2 / R51-125.** Both src refusal texts carry the prefix: `_run_walk_git` (`:1195`) and
  `_walk_root_confirmed` (`:1207`) both begin `walk_milestone_commits: {WALK_GIT_TIMEOUT}: `.
  `_walk_timeout_failure` (`tests/test_demo0_summary_mutation_kills.py:1180`) carries the prefix
  too, so the existing retry tests still exercise the key.
  `test_an_assertion_quoting_the_walk_timeout_token_is_not_environmental` would fail under the
  old bare-token match, and it passed as a single node. I found no remaining bare-token key.
- **Test counts.** At B, `test_demo0_summary.py` has 61 `def test_`, and 65 at H. The mutation-kill
  file has 18 at B and 19 at H. That is 4 + 1 = 5, which matches R51-122/124/125 (2 + 2 + 1). The
  collect-only runs give `65 tests collected` and `57 tests collected`, which agree with the
  recorded `2 failed, 63 passed` and `57 passed`. 51-30 :72's `2853 + 5 = 2858` is consistent.
  `tests/suite_estimates.json` has no row for either file.
- **Full-suite-only sweep.** The new tests use `mp = pytest.MonkeyPatch()` and never rebind
  `monkeypatch`. `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`
  passed as a single node at H (29.3 s).
- **W2 / R51-123.** `N0 = 268` is gone. `add_argument(` counts 4 at both B and H, so no argument
  was added. The porcelain read moved from `refusal` into `main` (`:830-835`), and a git failure
  there still refuses with exit 2. The count is printed `(measured at start)` and re-checked
  after each leg and at `FINAL` (`:842-865`). Any change, or an unreadable git, becomes a
  `PORCELAIN:` reason and the verdict is `REHEARSAL FAIL`. The clones path is refused inside the
  repository, so `clones.mkdir` cannot move the count.
- **I4 / R51-119.** `_mark_explained` explains a template mark only when the text before the fixed
  suffix fully matches `_ITEM_ID_RE` (`:458-468`). All 25 of `tests/v61_closing_gate.py`'s
  `ITEM_IDS` fullmatch it (checked with the venv interpreter), so the real marks still classify as
  explained, and the 51-40 re-run's `UNEXPLAINED 0` is not put at risk.
- **I5 / R51-127.** `--independent` (`:168-198`) runs two separate `--build` children, one after
  the other, each with a fresh process and therefore a fresh `_WALK_MEMO`. Both output paths go
  through `require_outside_repository` before any child starts. `--double` prints `MEMO-HIT CHECK:`
  first, and that label is accurate: nothing on the build path writes the environment, so build 2
  does hit the memo. `_git_env` strips every `GIT_*` variable, and it is passed to
  `committed_summary`'s `git diff` and to both children (`env=_git_env()` appears twice). The
  self-test plants `GIT_DIR`, `GIT_WORK_TREE` and `GIT_INDEX_FILE` in memory, restores them, and
  has a disarm case. The self-test count of 14 is the plan revision's restatement, which R51-131
  allows.
- **Self-tests, re-run here.** The driver printed `SELF-TEST 59/59`. The build check printed
  `SELF-TEST 14 passed`. Porcelain was 268 before this report was written.
- **I3 / R51-126 (the 51-10 half).** 51-10 :129 is changed only in its middle (prefix 46 bytes,
  suffix 1 byte). It now runs `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants`
  alone after the records commit, reports it by id, and treats a failure as a stop.
  `grep -c '51-28 G2 clears after commit' 51-10-PLAN.md` prints `2`, so 51-30 precondition (d)
  still holds. The selfkey test passed as a single node in this worktree (9.05 s).
- **I6 / R51-121.** 51-29 :92 now globs `51-3[1-5]-PLAN.md`. Run as written at H, it prints
  `REVIEW SURFACE True [] ['0'] [...8 CR5129- ids]` and exits 0. See CR5129R2-I7 for :95.
- **R51-128.** 51-30 :5 is `wave: 36`, :6 is `depends_on: ["51-40"]`, :72 is `4 failed, 2858
  passed`, and :135 adds "(and, whatever the ruling, for each of 51-36..51-38)". The chain
  51-36 (31) → 51-37 (32) → 51-38 (33) → 51-39 (34) → 51-40 (35) → 51-30 (36) is consistent in
  every plan's frontmatter.
- **Line-neutrality.** Comparing bytes at B and H: 51-10 has 230/230 lines, 51-29 200/200 and
  51-30 260/260, with no CR in any of them. The only changed lines are 51-10 :129, 51-29 :92 and
  51-30 :5, :6, :72 and :135. Each keeps its prefix and suffix and changes only its middle. 51-29
  :95 is unchanged, as R51-132 requires.
- **Id script compatibility.** 51-29 Task 2's id script matches `### (CR5129(?:R\d+)?-[CWI]\d+)`,
  so this report's headings are picked up as `CR5129R2-*`. This report contains exactly one line
  beginning `  critical: `.

## Warnings

### CR5129R2-W1: 51-30 precondition (b) reads "the newest `51-29-REVIEW*.md`", which a name sort resolves to round 1

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md:136-137`.
The mitigation cell of threat row T-51-125 at `:251` relies on it. This line is not among the
amended lines.
**Issue:** Precondition (b) checks `critical: 0` only "for the newest `51-29-REVIEW*.md` file", and
it does not say how "newest" is decided. Now that two round files exist, the obvious mechanical
readings disagree. In a byte or name sort, `51-29-REVIEW-R2.md` comes before `51-29-REVIEW.md`,
because `-` (0x2D) sorts before `.` (0x2E). So "the last in sorted order" is round 1, whose
`critical: 0` is already settled, and a Critical filed in R2 or any later round would pass (b)
unseen. Round numbers would also sort `R10` before `R2`. T-51-125, "an open Critical of the gap
review at F", names this check as its enforcing gate, so a misreading leaves that gate open. The
51-29 Task 2 loop, which ends only when the newest round reports `critical: 0`, uses the same
undefined word.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none with this report, because R2
is `critical: 0`. The gap would matter only if a later round filed a Critical.
**Fix:** Name the file deterministically. Either check every round file, for example
`for f in $PH/51-29-REVIEW*.md; do grep -cx '  critical: 0' "$f"; done`, each printing `1`, or
select the highest `round:` frontmatter value numerically. Making the line edit line-neutral
would need its own ruling.

## Info

### CR5129R2-I1: the widened key turns some rebindings into a `TypeError`, and treats equal values of a different type as the same

**File:** `src/hayes_verify/demo0_summary.py:1315-1348`, looked up at `:1364`
**Issue:** The key is now hashed on every `_default_walk`. Three edge cases follow:
- A test that rebinds a covered name to an unhashable but natural value now gets a bare
  `TypeError: unhashable type` from `key in _WALK_MEMO` instead of a walk or a refusal. Examples
  are `ALLOWED_GIT_VERBS = {"cat-file"}` (a `set`), `GIT_CONFIG_OVERRIDES = [...]`, and
  `_WALK_GIT_TIMEOUT_ERRORS = [TimeoutExpired]`.
- A `_git_env` rebound to something that does not return a mapping fails at `.items()`.
- Because the key compares values for equality, `WALK_GIT_TIMEOUT_ATTEMPTS = 3.0` or `True` keeps
  the key built from `3` or `1`. A memo hit would then hide the `TypeError` that `range(3.0)`
  raises.
No current test does any of these. A grep of `tests/` finds no rebinding of these names outside
the new pin.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Optional. Extend the docstring's "rebinding a name to an equal value keeps the key" with
"(of the same type; covered names must stay hashable)". Alternatively, key the scalars as
`(type(x), x)`.

### CR5129R2-I2: `_copy_walk`'s "whatever function produced it" overstates a shallow, coercing copy

**File:** `src/hayes_verify/demo0_summary.py:1309-1312`
**Issue:** `tuple(v)` copies only one level, so a substitute that returns
`{"commits": ([...],)}` still shares the inner list. It also coerces some shapes silently: a
`str` value becomes a tuple of characters, a `dict` value becomes a tuple of its keys, and a
non-iterable value raises `TypeError`. On a tuple input, `tuple(v)` returns the same object, not
"a new tuple". None of this affects the real walk, whose values are tuples of `str`.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Optional. Reword the docstring to "each value is converted with `tuple()`; a
`walk_milestone_commits` substitute must return flat sequences of str".

### CR5129R2-I3: the porcelain guard compares counts, and its start value is no longer anchored

**File:** `51-28-REHEARSAL.py.txt:259-269`, `:830-865`, and the self-test case at `:1092`
**Issue:** `porcelain_problem` compares only counts. A leg that removes one untracked path and
creates another leaves the count unchanged and passes, even though the driver already holds the
`git status --porcelain` bytes it could compare. Separately, measuring at start (R51-123, as
ruled) means the driver no longer notices a worktree that starts in an unexpected state, such as
a leftover scratch path. That anchor now lives only in 51-40's record check
(`all(x.split()[-1] == '268' ...)`). The self-test case "no N0 literal in the driver" matches only
`^N0 = \d+$`, so it would miss `N0: int = 268` or `N0=268`.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Optional. Compare the sorted porcelain lines measured at start with those at each check,
and widen the literal case to `(?m)^N0\b.*=\s*\d+`.

### CR5129R2-I4: the item-id rule checks the shape of the prefix, not that it is a real item id

**File:** `51-28-REHEARSAL.py.txt:458-468`
**Issue:** `_ITEM_ID_RE = [A-Z][A-Z0-9_]*` accepts any upper-case token, including `X` or
`SOMETHING_ELSE`. A foreign problem shaped `<TOKEN>: provenance is dated
SYNTHETIC_PROVENANCE_DATE, the rehearsal's date` would still be explained. All 25 real ids
fullmatch the pattern, so this is the narrowing R51-119 asked for, but it is not exact.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none, because the classifier is
rehearsal-only.
**Fix:** Optional. Have the clone's `root` probe also return `g.ITEM_IDS`, and require
membership in that set.

### CR5129R2-I5: `--independent` and `--compare` accept the same output path twice

**File:** `51-31-BUILD-CHECK.py.txt:168-198` (`mode_independent`), `:201-211` (`mode_compare`)
**Issue:** Neither mode requires its outputs to be distinct. `--independent X X` runs two children
that both write `X`, then compares `X` with itself, so it prints `INDEPENDENT EQUAL True` even if
the two builds differed. Also, if a child exits 0 without writing its file, `out.read_text` at
`:193` raises an uncaught `FileNotFoundError`. That prints a traceback instead of a
`BUILD CHECK REFUSED` line. The recorded 51-37 run used two distinct paths, so its
`INDEPENDENT EQUAL True` stands.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none, because no later plan invokes
this script.
**Fix:** Optional. Raise `Refused` when `len(set(outs)) != len(outs)`, and when an output is
missing after its child exits 0.

### CR5129R2-I6: the build check does not show which `hayes_verify` its children import

**File:** `51-31-BUILD-CHECK.py.txt:117-119` (`_git_env`), `:163-165`, `:177-187`
**Issue:** The children inherit everything except `GIT_*`, including `PYTHONPATH`, which comes
before the venv's editable-install path. A `PYTHONPATH` that points at the sibling worktree, the
T-1-28 shadow, would make both children, and the parent's `build_once`, build from the wrong
repository. Two such builds would still compare equal. `interpreter_ok` checks only
`sys.executable`. By contrast, the rehearsal driver records `hayes_verify.__file__` and refuses
on a mismatch. This predates R51-127, but the new child mode widens it.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none.
**Fix:** Optional. In `build_once`, refuse unless `Path(demo0_summary.__file__).resolve()` lies
under `ROOT / "src"`, and print it.

### CR5129R2-I7: 51-29 :95 still says `51-31..51-39`, while :92 now globs `51-3[1-5]`

**File:** `51-29-PLAN.md:95` against `:92`
**Issue:** After R51-121, the verify at :92 adds the `files_modified` of 51-31..51-35 only. The
acceptance prose at :95 still describes "any fix plan `51-31..51-39`". R51-132 left :95 alone
deliberately and invited R2 to raise it. A reader who checks the acceptance against the prose
would expect 51-36..51-38's `files_modified` in the round-1 surface, and it is not there.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none, because the verify is what
runs and it passes at H.
**Fix:** A line-neutral edit of :95 to `51-31..51-35`, or record that the prose is accepted as
stale.

### CR5129R2-I8: the new 51-10 selfkey step has no counterpart in that task's verify or acceptance, and does not name its command

**File:** `51-10-PLAN.md:129`, against `:131-140`
**Issue:** The step added at :129 ("run ... alone and report its result by that id ... a failure
there is a stop") does not appear in the task's `<verify>`, which lists 6 other node ids, or in
its `<acceptance_criteria>`. A verifier that checks acceptance would therefore not notice if the
step were skipped. The step also does not give the interpreter or the plugin. The task's verify
uses `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`. The surrounding
steps leave the command implicit in the same way, so this follows the existing style. R51-126
authorized only the :129 line.
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none expected. The test passes in
this worktree. If it failed at 51-10, the step stops, which is as ruled.
**Fix:** Optional. Write the command in full at :129
(`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <id>`), and, with a ruling,
add an acceptance line that names the id and requires `1 passed`.

### CR5129R2-I9: 51-30 still pins the porcelain count as the literal 268

**File:** `51-30-PLAN.md:134` ("Record P0 and N0 (268)"), `:167` and `:208` ("porcelain 268")
**Issue:** This is the same pattern as CR5129-W2. R51-123 removed it from the driver, but 51-30
keeps it, and so does 51-40, which is out of scope. These lines were not amended. Unlike the
driver, here the literal acts as a pre-registered baseline for the protected worktree, which may
be intended. Any untracked path left over when 51-30 runs breaks it, and so does this report
until 51-39 commits it (porcelain is 269 while the report is uncommitted).
**Effect on 51-30, 51-09, 51-10 and 51-11 after the new F:** none expected, provided 51-39
commits this report and leaves no other path behind. Porcelain was 268 at H.
**Fix:** None required. If it is kept, record that the literal is a deliberate baseline rather
than a measured value, as distinct from the driver after R51-123.

---

_Reviewed: 2026-11-11_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
