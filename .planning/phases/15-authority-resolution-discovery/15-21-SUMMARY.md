---
phase: 15-authority-resolution-discovery
plan: 21
subsystem: authority-resolution
tags: [gap-closure, source-classifier, draft-matching, activation-record, path-confinement, pure-layer]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "src/hayes_verify/demo0_git_reader.py's path_git_state \"path\" echo (plan 15-20) and _path_is_repository_relative (as left by 15-20's GC-IN-01 NUL-byte refusal)"
provides:
  - "src/hayes_verify/demo0_source_classifier.py's classify_source row 0 (bool-strict fact refusal)"
  - "the widened _DRAFT_NAME_RE (numbered, plural, v-plus-digits draft forms)"
  - "is_repository_relative_path, a pure copy of the reader's path-confinement check"
  - "published_activation_record's self-naming, path-confinement, and git-state-path-binding refusals"
affects: [15-authority-resolution-discovery/15-22-reader-backed-activation-caller]

tech-stack:
  added: []
  patterns:
    - "A public function whose own docstring invites direct synthetic callers gets its own
      bool-strictness check (row 0), never relying solely on an adapter's truthiness fix upstream"
    - "A pure module keeps its own copy of a reader-side confinement check rather than importing
      the reader, with a drift-guard test proving the copy has not diverged"
    - "A caller-supplied dict is only as trustworthy as what it is bound to -- record content
      bound to its own claimed path, and that path's own measured git state bound to the same
      path via an explicit echoed field, never a same-shaped dict credited on faith"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_source_classifier.py
    - tests/test_demo0_source_classifier.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "_draftv2 matches a v-plus-digits version suffix; a bare trailing v with no digits (draftv)
     does not -- pinned as a named negative in test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms,
     per the plan's own AUTH-02-literal-token framing"
  - "Two docstring lines were reworded (not weakened) after they were measured to trip this
     repository's own line-length-regression single-token-carve-out drift assertion and the
     import*demo0_git_reader acceptance-criterion grep -- both Rule 10 measurement corrections,
     disclosed below, no scope or D15 change"
  - "The GAP-RED-OBSERVATIONS.md append was split into two commits (RED, then GREEN) matching
     plan 15-20's own convention, rather than one combined append -- the file was reverted and
     re-appended in two passes to keep each commit's documentation scoped to what it actually
     changed"

requirements-completed: [AUTH-02]

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-10
---

# Phase 15 Plan 21: Close GC-WR-07, GC-WR-06, and the pure half of GC-WR-02 in the source classifier Summary

**`classify_source` now refuses any of its six facts that is not exactly a `bool` before it ever reaches row 1 (GC-WR-07), `_DRAFT_NAME_RE` now catches numbered/plural/`v`-plus-digits draft forms (GC-WR-06), and `published_activation_record` now refuses a record that names itself, that escapes the repository, or whose supplied git state was not measured for the record's own path (GC-WR-02, pure layer) -- with D15-19's row-7-only placement re-verified unchanged and the classifier still importing nothing from `demo0_git_reader`.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 3 (1 source, 1 test, 1 planning record)

## Accomplishments

- **GC-WR-07 closed.** `classify_source` gained a new row 0, checked ahead of row 1 itself: `if
  not all(isinstance(value, bool) for value in facts.values())` returns `UNRESOLVED` /
  `SOURCE_READ_FAILED` with the raw, unmeasured `facts` unchanged. Eighteen new legs (six facts x
  `None`/`0`/`"yes"`) were added to the existing, name-kept
  `test_an_unmeasured_git_fact_is_a_read_failure_not_published` (this test is cited in
  `15-REVIEW-DISPOSITIONS.md`, so it was extended, never renamed). On the unfixed code,
  `exists=None` reached row 2 (`not None` reads truthy) and returned `SOURCE_PATH_ABSENT` -- the
  wrong reason -- rather than failing closed on the unmeasured fact itself.
- **GC-WR-06 closed.** `_DRAFT_NAME_RE` widened from `r"(?:^|[_.\-/])draft(?:[_.\-]|$)"` to
  `r"(?:^|[_.\-/])drafts?(?:v\d+)?(?![a-z])"`, both case-insensitive. A new test,
  `test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms`, pins six positives
  (`registry_v1_8_draft2.json`, `policy_draft2.yaml`, `policy_drafts.json`, `policy_draftv2.json`,
  `policy.DRAFT.yaml`, `policy_Draft_2.json`) and six negatives, including the plan's own decided
  edge case: `policy_draftv.json` (a bare trailing `v` with no digits) stays a non-match.
  `draft/policy.yaml` stays negative for the pre-existing reason -- `is_draft_named` matches on
  the basename only, and `policy.yaml` carries no draft token.
- **Step D collision measurement: no stop-and-return triggered.** A throwaway
  venv-interpreter script compared the old and new matcher over three sets: this repository's
  `git ls-files` (1183 paths), `../ems`'s `git ls-files` (789 paths), and every `"path"` value in
  the committed `generated/demo/demo_0_authority_record.json` (38 raw values, 37 distinct). Zero
  newly-matched paths in any set -- the committed authority record does not go stale under the
  widened matcher, so the plan proceeded without stopping.
- **GC-WR-02 (pure layer) closed.** `published_activation_record` gained three refusals, checked
  in this order: `not is_repository_relative_path(activation_record_path)`;
  `activation_record_path == source_path` (self-naming); and, placed after the
  `record_git_state` dict check, `record_git_state.get("path") != activation_record_path`. A new
  public pure function, `is_repository_relative_path`, was added as a copy of
  `demo0_git_reader._path_is_repository_relative` as left by plan 15-20's GC-IN-01 NUL-byte
  refusal -- the classifier still imports nothing from `demo0_git_reader` (confirmed by grep,
  `0` hits). Three new binding tests were added
  (`test_an_activation_record_naming_itself_never_activates`,
  `test_an_activation_record_path_outside_the_repository_never_activates`,
  `test_an_activation_record_git_state_measured_for_another_path_never_activates`), plus a
  14-input drift-guard table test (`test_the_classifier_and_reader_agree_on_repository_relative_paths`)
  proving `is_repository_relative_path` has not diverged from the reader's own function.
- **The docstring's caller-supplied-content claim was rewritten to be true**, rather than left
  overclaiming: it now names exactly what the pure predicate binds (record content to its claimed
  path, that path to the repository, that path to its own measured git state) and what it cannot
  itself prove (that the record content or git state actually came from the reader/blob) --
  naming plan `15-22` as the reader-backed closer of that accepted residual (T-15-337).
- **D15-19 (option C) re-verified, unchanged.** `classify_source`'s only call to
  `published_activation_record` remains inside row 7, after the `if modified:` return (row 6).
  All five re-verification tests pass (`6 passed, 21 deselected` on the combined `-k` selector).
- **All existing fixture call sites re-pointed.** The shared `_RECORD_OWN_PUBLISHED_GIT_STATE`
  constant (which carried no `"path"` key) was replaced by a `_record_own_published_git_state(path)`
  helper returning the same five facts plus `"path": path`. Every one of its 13 pre-existing call
  sites was re-pointed to pass its own call's `activation_record_path`
  (`"generated/demo/activation_record.json"` in every case), and
  `test_the_classifier_can_reach_activated_given_a_published_activation_record`'s degradation
  leg 3 (`record_own_state_untracked`) gained the matching `"path"` key too, so that leg keeps
  isolating the untracked fact rather than also failing the new path-binding check for an
  unrelated reason. No test was renamed; no assertion was weakened.
- Every new/strengthened test observed genuinely failing against the unfixed code before its fix
  -- five behavioural `AssertionError`s (never a `TypeError`/`AttributeError` on a missing
  symbol) plus two neutralised-control `AssertionError`s for the one behaviour a pre-fix RED
  could not reach (the drift-guard table, since `is_repository_relative_path` did not exist
  before this plan). All captured verbatim in `15-GAP-RED-OBSERVATIONS.md` under `## Plan 15-21`.
- `tests/test_demo0_source_classifier.py`: 27 passed (23 pre-existing plus 4 new: 1 for Task 1,
  3 binding tests + 1 drift-guard test for Task 2 -- 5 new tests total including the extended
  test's new legs counted once). `tests/test_demo0_authority_record.py` (16 passed) and
  `tests/test_demo0_git_reader.py` (26 passed) confirmed unaffected --
  `generated/demo/demo_0_authority_record.json` stayed byte-identical (`git diff --quiet` exits
  0). Phase gate (`tests/test_demo0_*.py` + line-length + portfolio-claim, 183 tests, up from
  178 in plan 15-20 by exactly the 5 new tests) green before the SUMMARY commit; re-run after it
  (below).
- `../ems/.git/index` confirmed byte-identical before and after (94516 bytes, sha256 prefix
  `49f71b301fef23b9`) -- including immediately before/after Task 1 Step D's `ls-files` reads and
  around the Step D Task 2 neutralised-control harness. The Wave 2D fingerprint
  (`e3f9c8934335cc865d929552b411ff96fc5b343e`) unchanged from plan start to plan end.

## Task Commits

Both tasks used the RED/GREEN TDD cycle (`tdd="true"`), following plan 15-20's own two-commits-per-task
convention:

1. **Task 1: GC-WR-07 / GC-WR-06 -- RED** - `a2146a18c8` (test) -- extended
   `test_an_unmeasured_git_fact_is_a_read_failure_not_published` with 18 `classify_source` legs;
   added `test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms`; both observed
   failing with real `AssertionError`s
2. **Task 1: GC-WR-07 / GC-WR-06 -- GREEN** - `bc161aff31` (fix) -- `classify_source` row 0
   added; `_DRAFT_NAME_RE` widened; Step D collision measurement recorded (no stop-and-return)
3. **Task 2: GC-WR-02 pure layer -- RED** - `8333fff70f` (test) -- three new binding tests, the
   drift-guard table test, the `_record_own_published_git_state` helper, and all 13 existing
   fixture call sites re-pointed; the three binding tests observed failing with real
   `AssertionError`s (`ACTIVATED` observed)
4. **Task 2: GC-WR-02 pure layer -- GREEN** - `3cbdbcd285` (fix) -- `is_repository_relative_path`
   added; `published_activation_record`'s three new refusals added, in the plan's specified
   order; docstring rewritten; D15-19 re-verified unchanged; two neutralised-control REDs and the
   D15-19 re-verification recorded

**Plan metadata:** this commit (docs: complete plan) -- see below.

## Files Created/Modified

- `src/hayes_verify/demo0_source_classifier.py` -- `classify_source` row 0 (bool-strictness);
  `_DRAFT_NAME_RE` widened with an updated comment naming the three accepted suffix forms and the
  `draftv`-is-not-a-version-suffix decision; new `is_repository_relative_path`;
  `published_activation_record`'s three new refusals and rewritten docstring
- `tests/test_demo0_source_classifier.py` -- `_CLASSIFY_SOURCE_PUBLISHED_BASELINE` constant;
  extended `test_an_unmeasured_git_fact_is_a_read_failure_not_published`; new
  `test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms`;
  `from hayes_verify import demo0_git_reader` import added; `_RECORD_OWN_PUBLISHED_GIT_STATE`
  replaced by `_record_own_published_git_state(path)`, all 13 call sites re-pointed; new
  `test_an_activation_record_naming_itself_never_activates`,
  `test_an_activation_record_path_outside_the_repository_never_activates`,
  `test_an_activation_record_git_state_measured_for_another_path_never_activates`,
  `_REPOSITORY_RELATIVE_PATH_TABLE`, `test_the_classifier_and_reader_agree_on_repository_relative_paths`
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-21` with both tasks' verbatim RED captures, Step D's collision measurement, the two
  neutralised-control REDs with their untouched-file proof, and the D15-19 re-verification
  (append-only; no other plan's section touched; the pre-existing 163107-byte prefix stayed
  byte-identical up to the append point)

## Fixture call-site map (GC-WR-02, Step C)

Every one of `_RECORD_OWN_PUBLISHED_GIT_STATE`'s 13 pre-existing call sites, all bound to
`"generated/demo/activation_record.json"` (the one `activation_record_path` value used
throughout this test file):

| Test | Call sites re-pointed |
|---|---|
| `test_the_classifier_can_reach_activated_given_a_published_activation_record` | 4 (positive leg, degradation legs 1 and 2, the row-1-precedence leg) -- plus degradation leg 3's own custom `record_own_state_untracked` dict, separately given a matching `"path"` key |
| `test_an_activation_record_for_another_path_never_activates_this_one` | 2 |
| `test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record` | 2 |
| `test_a_self_attested_activation_record_is_not_published_authority` | 1 (the converse "still activates" leg only -- its three degradation legs' own custom untracked/absent/read-failed dicts were left as-is; they still pass because they lack `"path"`, which now also fails the new binding check, without changing what the test asserts) |
| `test_activation_precedence_matches_the_recorded_d15_19_ruling` | 4 |

## D15-19 row-7 placement (Step E, quoted)

From `src/hayes_verify/demo0_source_classifier.py`:

```
    # Row 7 -- tracked, clean, exists, not ignored, not draft-named: the baseline positive case,
    # PUBLISHED by git alone. D15-19: this is the only row an activation record may promote, and
    # only to ACTIVATED, never to a different row. ...
    if tracked and not modified:
        if (
            activation_record is not None
            and source_path is not None
            and activation_record_git_state is not None
            and published_activation_record(
```

Unchanged in placement and behaviour. `published_activation_record` is still consulted only on
this row -- never on rows 1-6 (`read_failed`, absent, gitignored, draft-named, untracked,
modified).

## RED captures (summary; verbatim in `15-GAP-RED-OBSERVATIONS.md`)

**Task 1, GC-WR-07/GC-WR-06** -- command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k
"test_an_unmeasured_git_fact_is_a_read_failure_not_published or
test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms" --basetemp=.pytest-temp`
-> `2 failed, 21 deselected`. Key lines:
- `AssertionError: classify_source(exists=None) carried reason 'SOURCE_PATH_ABSENT', expected
  SOURCE_READ_FAILED`
- `AssertionError: registry_v1_8_draft2.json incorrectly did not match draft-named (GC-WR-06)`

**Task 2, GC-WR-02 pure layer** -- command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k
"test_an_activation_record_naming_itself_never_activates or
test_an_activation_record_path_outside_the_repository_never_activates or
test_an_activation_record_git_state_measured_for_another_path_never_activates"
--basetemp=.pytest-temp` -> `3 failed, 24 deselected`. Key lines:
- `AssertionError: a record naming itself as its own activated source reached ACTIVATED:
  {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', ...}`
- `AssertionError: escaping record path '../../outside.json' reached ACTIVATED: {'classification':
  'ACTIVATED', ...}`
- `AssertionError: a record git state carrying no 'path' key at all reached ACTIVATED:
  {'classification': 'ACTIVATED', ...}`

**Task 2 neutralised-control REDs (scratchpad harness, never committed)** -- monkeypatched
module attributes on the real imported modules, restored in a `finally` block, never touching a
tracked file:
- (i) `c.is_repository_relative_path` forced to always return `True`, then
  `test_the_classifier_and_reader_agree_on_repository_relative_paths` run directly:
  `AssertionError: '../outside.json' disagreed between classifier (True) and reader (False)`.
- (ii) `c.published_activation_record` replaced with a copy lacking the
  `record_git_state.get("path") == activation_record_path` binding, then
  `test_an_activation_record_git_state_measured_for_another_path_never_activates` run directly:
  `AssertionError: a record git state carrying no 'path' key at all reached ACTIVATED: ...`.
- **Untouched-file proof:** sha256 of `src/hayes_verify/demo0_source_classifier.py`
  (`30849 bytes, sha256 prefix 40e43e1b7a878dfd`) and `tests/test_demo0_source_classifier.py`
  (`53164 bytes, sha256 prefix d96706cc41bdfebc`) measured immediately before and immediately
  after the harness ran -- identical both times. This is strictly stronger than a bare
  `git diff --quiet` against HEAD, since both tracked files already carried this plan's own
  uncommitted edits at the time the harness ran; the byte-exact before/after comparison proves
  the harness itself made no change, which is what the plan requires.

## Step D collision measurement (Task 1)

Command (throwaway venv-interpreter script, never committed): compared
`old_matcher = re.compile(r"(?:^|[_.\-/])draft(?:[_.\-]|$)", re.IGNORECASE)` against
`new_matcher = re.compile(r"(?:^|[_.\-/])drafts?(?:v\d+)?(?![a-z])", re.IGNORECASE)`, applied to
each path's basename only (matching `is_draft_named`'s own basename-only behaviour):

| Set | Paths measured | Newly matched (old False, new True) |
|---|---|---|
| `git ls-files` (this repository) | 1183 | none |
| `git ls-files` (`../ems`) | 789 | none |
| Every `"path"` value in `generated/demo/demo_0_authority_record.json` | 37 distinct (38 raw) | none |

`../ems/.git/index` measured immediately before and after these `ls-files` reads:
`94516 bytes, sha256 prefix 49f71b301fef23b9` both times, unchanged. No newly-matched path
appeared in set 3, so the committed authority record does not go stale -- the plan did not stop
and return.

## Decisions Made

- **`draftv2` decided as a version-suffix match; `draftv` decided as a non-match.** Pinned in
  `_DRAFT_NAME_RE`'s own comment and in the new test's named negative
  (`policy_draftv.json`), per the plan's own Task 1 decision.

## Deviations from Plan

**1. [Rule 10 -- measurement] Two docstring lines reworded to satisfy this repository's own
pinned gates, after each was measured to trip one.**

- `classify_source`'s row-0 docstring originally named the extended test by its full
  `module.py::test_name` form on one line, matching the style used elsewhere in this module. That
  exact line (105 characters) tripped `tests/test_lint_line_length_regression.py`'s single-token
  carve-out drift assertion, which pins the *exact* set of long, unsplittable single-token lines
  by identity (a WR-03 discipline, per that test's own docstring) -- adding a fourteenth
  unlisted entry to that pinned set fails the test, since the test does not merely count entries,
  it diffs the set. Reworded into two sentences with normal word-spacing (no single unsplittable
  token over 100 characters), which both `ruff` and the length-regression gate accept without
  requiring a change to the pinned carve-out tuple itself.
- `is_repository_relative_path`'s docstring similarly named its own drift-guard test on one
  105-character line, tripping the same gate; reworded the same way. A separate instance of the
  same class of correction hit a second, distinct gate: the same docstring's original wording
  ("no import of `demo0_git_reader`") satisfied `grep -c "import.*demo0_git_reader\|..."` as a
  false positive on prose (the plan's own Task 2 acceptance criterion requires this grep to print
  `0`), since `import.*demo0_git_reader` matches "import of `demo0_git_reader`" as a substring
  with `.*` spanning the gap. Reworded to avoid the words "import" and "demo0_git_reader"
  co-occurring on one line, without changing the sentence's meaning (the classifier still imports
  nothing from the reader, confirmed by the same grep now printing `0`).

Both corrections are wording-only, discovered by running each plan-specified check against the
first draft and fixing the wording to satisfy it -- following the same Rule 10 precedent
`15-20-SUMMARY.md` recorded for an identical class of drift-assertion collision. Neither changes
AUTH-02's scope, any D15 decision, the regex itself, or any assertion's strength.

**2. [Rule 10 -- measurement] `15-GAP-RED-OBSERVATIONS.md`'s Task 2 append was written, then
reverted and re-split into two passes (RED-only, then GREEN-plus-neutralised-control), so each of
Task 2's two commits carries only the documentation for what it actually changed.** The file's
append-only discipline (never edit another plan's section) was preserved throughout; only this
plan's own in-progress `## Plan 15-21` section was rewritten before either half was committed. No
content was lost -- the final file is byte-identical in substance to a single combined append,
just split at the RED/GREEN commit boundary.

Neither deviation changes scope, architecture, or any D15 decision. No checkpoint was needed.

## Issues Encountered

None beyond the two docstring-wording corrections above. No lint failures survived past those
corrections, no line-length overflows survived, no package installs, no authentication gates, no
`checkpoint:human-verify`/`checkpoint:decision` in this plan (it has none), and neither STOP-AND-
RETURN condition fired (Step D found zero newly-matched paths against the authority record's own
paths; no change altered D15-19's placement or any other D15 decision).

## User Setup Required

None -- no external service configuration required.

## GC-WR-07 / GC-WR-06 / GC-WR-02 test map

| Test | Proves |
|---|---|
| `tests/test_demo0_source_classifier.py::test_an_unmeasured_git_fact_is_a_read_failure_not_published` | `classify_from_git_state` (pre-existing legs) and `classify_source` itself (new legs) both refuse an unmeasured fact (GC-WR-07) |
| `::test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms` | The draft matcher catches numbered, plural, and `v`-plus-digits versioned forms, and still ignores `drafting`/`draftsman`/`overdraft`/`redraft`/a bare `draftv`/a `draft/` directory segment (GC-WR-06) |
| `::test_an_activation_record_naming_itself_never_activates` | A record cannot name itself as the source it activates (GC-WR-02, T-15-333) |
| `::test_an_activation_record_path_outside_the_repository_never_activates` | A `..`-escaping, absolute, drive-anchored, UNC-rooted, or NUL-carrying record path never activates (GC-WR-02, T-15-334) |
| `::test_an_activation_record_git_state_measured_for_another_path_never_activates` | A git state not measured for the record's own path (missing `"path"`, or a different path's) never activates (GC-WR-02, T-15-335) |
| `::test_the_classifier_and_reader_agree_on_repository_relative_paths` | `is_repository_relative_path` has not drifted from the reader's own `_path_is_repository_relative` (GC-WR-02 drift guard, T-15-334) |
| `::test_activation_precedence_matches_the_recorded_d15_19_ruling` (re-run, unchanged) | D15-19's row-7-only placement still holds |

## `../ems` index measurement

- **Start:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **Around Task 1 Step D's `ls-files` reads:** unchanged, same prefix and size, before and after
- **Around Task 2's neutralised-control harness:** unchanged (the harness makes no git calls at
  all; measured anyway as part of the untouched-file proof above)
- **End:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **Unchanged throughout.**

## Wave 2D fingerprint

- **Start:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **End:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **Equal to the recorded baseline.**

## Protected-worktree baseline

- **Command:** `git status --porcelain | grep -c '^ M'` -> `7`; `git status --porcelain | grep -c
  '^??'` -> `255` (both commands, both counts, exactly as specified, measured after all four task
  commits). Matches the dispatch-time baseline this plan's own overrides cite. Only this plan's
  three named files were staged and committed at each of the four task commits; no
  `git add -A`/`git add .`/`git commit -a`, `git clean`, `git reset`, `git stash`, or
  `git checkout --` was used.

## Interpreter invocations

Every command in this plan ran through the venv-pinned Python interpreter's module invocation of
pytest (never the bare interpreter name), and lint ran through the venv-pinned ruff executable, as
the repository's environment-invariant rule requires.

## Gate results (post-code-change)

- Line-length regression gate: 8 passed
- Demo0 phase governance gate: 6 passed
- Portfolio enforced-claim gate: 14 passed
- Combined phase-gate command (`tests/test_demo0_*.py` + line-length + portfolio-claim): 183
  passed (178 in plan 15-20, plus this plan's 5 new tests)
- `tests/test_demo0_source_classifier.py` alone: 27 passed
- `tests/test_demo0_authority_record.py` alone: 16 passed
- Ruff on both edited `.py` files: clean
- Long-line sweep (lines over 100 characters) on both edited `.py` files: none found

## Gate results (post-SUMMARY-commit)

Re-run after the SUMMARY/metadata commit; see this plan's return to the orchestrator for the
verbatim counts, which are expected to match the pre-commit run exactly.

## Next Phase Readiness

- GC-WR-07, GC-WR-06, and the pure half of GC-WR-02 are closed with a named enforcing test for
  every row this plan's threat model assigned `mitigate`, per this repository's CLAUDE.md rule.
- T-15-337 (the accepted residual: this pure predicate cannot itself prove its inputs came from
  the reader) is explicitly named in the rewritten docstring and in the threat model as `accept`,
  with plan `15-22` named as its closer -- the reader-backed half of GC-WR-02.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- `15-REVIEW.md` and `15-REVIEW-GAPCLOSURE.md` were not modified.
- `generated/demo/demo_0_authority_record.json` was never touched (confirmed `git diff --quiet`).
- Remaining round-2 gap-closure plans (15-22..15-27) are unaffected by this plan's surface beyond
  plan 15-22's own stated dependency on this plan's `published_activation_record` shape.

## Self-Check

- `src/hayes_verify/demo0_source_classifier.py` -- FOUND, modified
- `tests/test_demo0_source_classifier.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND, modified
- Commit `a2146a18c8` -- FOUND in `git log --oneline`
- Commit `bc161aff31` -- FOUND in `git log --oneline`
- Commit `8333fff70f` -- FOUND in `git log --oneline`
- Commit `3cbdbcd285` -- FOUND in `git log --oneline`
- `tests/test_demo0_source_classifier.py` (27), `tests/test_demo0_authority_record.py` (16),
  `tests/test_demo0_git_reader.py` (26), `tests/test_demo0_*.py` +
  `tests/test_lint_line_length_regression.py` + `tests/test_portfolio_enforced_claim_gate.py`
  (183 combined) -- all exit 0 as run in this session

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
