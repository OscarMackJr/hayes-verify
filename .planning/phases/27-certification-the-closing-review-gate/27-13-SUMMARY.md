---
phase: 27-certification-the-closing-review-gate
plan: 13
subsystem: testing
tags: [pytest, certification-gate, ledger-integrity, git-hash-object, autocrlf]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate
    provides: 27-12's replay-driver fix and R27-01/WR-07 closure; the digested certification file
      still names the pre-fix replay blob (the pre-registered G5 window)
provides:
  - "WR-02: `_markdown_problems(view_text, record)`, a genuine comparison against
    `render_certification_markdown`, replacing a tautological negative control"
  - "WR-03: `_debt_register_coverage_problems(register)`, binding every register entry to one of
    the two pinned rule maps and to the closed `DISPOSITIONS` vocabulary"
  - "WR-04: `_ledger_disposition_problems(text)`, reporting any failure id or node id carrying more
    than one column-0 `DISPOSITION` line"
  - "WR-08: `_pinned_hash_object`/`_hash_object_of_bytes` pinned to `-c core.autocrlf=true`
    (D27-12), plus `_untracked_demo0_problems`, removing CERTIFY-03's dependence on the index stat
    cache and the ambient, untracked `core.autocrlf` value"
affects: [27-14, 27-15, 27-16, 27-17]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "G8 RED shape: a stub modelling today's behaviour, so RED is an AssertionError on the
      planted input, never a NameError"
    - "G11: every edit to a pre-existing test file is an inserted line; a diff against the plan's
      own BASE (not the task's own start point) is the check that actually proves it"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification.py
    - tests/test_demo1a_phase27_governance.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "WR-08's two new checks re-derive the DEMO-0 tracked path set at v3.0 via `git ls-tree`,
    compare it to the HEAD `git ls-files` set, then re-hash each path under `-c
    core.autocrlf=true` -- never the working-tree stat entry the existing check trusts."
  - "The load-bearing control for WR-08 feeds the criteria file's raw bytes through
    `hash-object --stdin` under explicit `true` and explicit `false`, proving the pin picks a
    different answer than the ambient setting, not just a plausible one."

requirements-completed: [CERTIFY-01, CERTIFY-03]

# Metrics
duration: 8min
completed: 2026-09-26
---

# Phase 27 Plan 13: Certification view, register, ledger and DEMO-0 checks Summary

**Four tautological or absent Phase 27 review checks (WR-02, WR-03, WR-04, WR-08) replaced with
genuine, RED-proven comparisons: a Markdown-view diff, a debt-register coverage/vocabulary sweep, a
one-DISPOSITION-per-failure ledger rule, and a `-c core.autocrlf=true`-pinned DEMO-0 re-hash that no
longer depends on the index stat cache.**

## Performance

- **Duration:** 8 min (2026-09-26T13:09:42-04:00 to 2026-09-26T13:17:27-04:00, commit timestamps)
- **Tasks:** 2 (RED, GREEN)
- **Files modified:** 3 (two test files, one ledger)
- **Net new tests:** 6 (3 in `tests/test_demo1a_certification.py`, 3 in
  `tests/test_demo1a_phase27_governance.py`)

## Accomplishments

- `_markdown_problems(view_text, record)` (WR-02) replaces the tautological
  `edited + "EDITED BY HAND\n" != edited` assertion with a real diff against
  `render_certification_markdown(record)`, naming the first differing line number. Wired into both
  `test_the_markdown_view_is_generated_from_the_record` (positive) and
  `test_the_markdown_check_fires_on_an_edited_view` (negative), beside their existing assertions.
- `_debt_register_coverage_problems(register)` (WR-03) asserts the union of `_DEBT_ITEM_FAILURE_IDS`
  and `_DEBT_ITEM_DISPOSITIONS_WITHOUT_FAILURES` keys equals `set(register)` in both directions,
  and every register disposition is in the closed `DISPOSITIONS` vocabulary. Wired into
  `test_every_deferred_item_appears_once_in_the_debt_register`.
- `_ledger_disposition_problems(text)` (WR-04) collects every column-0 `DISPOSITION` line's failure
  id and non-`-` node id into counts, reporting anything appearing more than once by name -- the
  duplicate-silently-overwrites failure mode `_ledger_dispositions`'s dict build could not surface.
  Wired into `test_every_close_run_failure_has_exactly_one_disposition`, before its existing map is
  built.
- `_pinned_hash_object`/`_hash_object_of_bytes` (WR-08) now pin `-c core.autocrlf=true` explicitly
  on every `hash-object` read, the same D27-12 pin `tests/test_demo1a_demo0_byte_unchanged.py`
  uses, defined again locally per design decision 1. `_untracked_demo0_problems` reports every
  path in a `git ls-files --others` listing (without `--exclude-standard`, stricter than the
  reviewer's suggestion). Three new tests: the per-file re-hash against the `v3.0` blob, the
  load-bearing control (explicit `true` vs explicit `false` disagree), and the untracked-file
  sweep.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED - the view check, the register coverage, the one-disposition rule and the
   stat-cache-free DEMO-0 check** - `52ee7c3065` (test)
2. **Task 2: GREEN - implement the helpers; add them to the real tests beside the old assertions**
   - `cd83f2d47d` (test)

No separate plan-metadata commit: per the dispatch instructions, this SUMMARY is committed alone,
and STATE.md/ROADMAP.md/REQUIREMENTS.md are explicitly out of scope for this executor.

## RED (Task 1) -- verbatim

Command (bound form):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py tests/test_demo1a_phase27_governance.py

Runner summary line: `7 failed, 19 passed in 19.55s`. Split by file: certification file `4 failed,
11 passed`; governance file `3 failed, 8 passed` -- exactly the plan's acceptance criteria.

Each failing test's first `E ` line:

- `test_every_digest_matches_the_committed_blob_at_head` (pre-registered G5 window, not new):
  `E               assert head_blob == commit_blob, path`
- `test_the_markdown_problems_helper_fires_on_an_edit_anywhere` (WR-02):
  `E       assert _markdown_problems(appended, record) != []`
- `test_every_debt_register_entry_is_covered_by_a_rule_and_the_closed_vocabulary` (WR-03):
  `E       assert any("DI-26-11" in problem for problem in problems), problems`
- `test_the_ledger_carries_exactly_one_disposition_per_failure` (WR-04):
  `E       assert any("DI-25-03b" in problem for problem in problems), problems`
- `test_every_tracked_demo0_artifact_hashes_to_its_v3_0_blob_under_the_pinned_clean_filter`
  (WR-08): `E           assert _pinned_hash_object(path) == pinned_blob, path` (`8e696abd...` !=
  `9be5952c...`)
- `test_the_pinned_clean_filter_is_load_bearing_for_the_demo0_tree` (WR-08):
  `E       assert _hash_object_of_bytes(data, path=path, autocrlf="true") == pinned_blob`
  (`8e696abd...` != `9be5952c...`)
- `test_no_untracked_file_exists_under_the_demo0_directories` (WR-08):
  `E       assert _untracked_demo0_problems("generated/demo/planted.json\n") != []`

`git diff --numstat HEAD~1 HEAD -- tests/test_demo1a_certification.py
tests/test_demo1a_phase27_governance.py` (post-commit) -> `81 0` and `102 0`: `0` deleted, both
files. `git show --name-status --format= HEAD` lists exactly the three files.

## GREEN (Task 2) -- verbatim

Command (bound form):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py tests/test_demo1a_phase27_governance.py tests/test_demo1a_phase_governance.py tests/test_lint_line_length_regression.py

Runner summary line: `1 failed, 41 passed in 21.66s`. Split by file: certification file `1 failed,
14 passed`, governance file `11 passed`, the other two files `0 failed` -- exactly the plan's
acceptance criteria. The one failure is the same pre-registered G5 window,
`test_every_digest_matches_the_committed_blob_at_head` (`AssertionError:
tests/test_demo1a_certification_replay.py`, `4f88a9c416a2...` != `80cf1d1a9eac...`), expected until
27-14 re-certifies.

`git diff --numstat dd7277958ec12332701483f811646e16d8d9b728 HEAD -- tests/test_demo1a_certification.py
tests/test_demo1a_phase27_governance.py` (the plan's own BASE, post-commit):

    133  0  tests/test_demo1a_certification.py
    110  0  tests/test_demo1a_phase27_governance.py

`0` deleted, both files, measured against the plan's true starting point (not Task 2's own start),
per G11. `git config --get core.autocrlf` -> `false`, unchanged. `git diff --quiet HEAD --
generated/demo docs/demo; echo "EXIT=$?"` -> `EXIT=0`. `git show --name-status --format= HEAD`
lists exactly the three files.

## Files Created/Modified

- `tests/test_demo1a_certification.py` - three new helpers (`_markdown_problems`,
  `_debt_register_coverage_problems`, `_ledger_disposition_problems`), three new tests, and three
  existing tests each gaining one inserted assertion.
- `tests/test_demo1a_phase27_governance.py` - `_pinned_hash_object` and `_hash_object_of_bytes`
  now pin `-c core.autocrlf=true`/explicit `autocrlf`; new `_untracked_demo0_problems` and
  `_demo0_v3_0_tracked_paths`; three new tests; module docstring's "What each check enforces" list
  extended.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - two new
  append-only sections, `## 27-13 Task 1` and `## 27-13 Task 2`, each with baselines, the RED/GREEN
  runner lines, the `E ` lines, and the numstat evidence.

## Decisions Made

- Implemented exactly design decisions 1 and 2 from `27-13-PLAN.md`: WR-08's pinned re-hash plus
  its load-bearing `true`/`false` control, and WR-04's failure-id/node-id duplicate count. No
  deviation from the plan's design.
- Kept `_pinned_hash_object`/`_hash_object_of_bytes` as local definitions in the governance file
  rather than importing them from `test_demo1a_demo0_byte_unchanged.py`, per design decision 1's
  explicit instruction that test files here do not import each other's private helpers.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] A restructured pre-existing assertion line briefly violated G11's zero-deletion
rule**
- **Found during:** Task 2, before committing (the G11 numstat check against the plan's own BASE,
  not Task 2's own start point)
- **Issue:** The first draft of the edit to `test_the_markdown_view_is_generated_from_the_record`
  replaced the pre-existing line `assert CERTIFICATION_MD_PATH.read_text(encoding="utf-8") ==
  rendered` with a `view = ...` assignment and a rewritten `assert view == rendered` -- textually a
  changed line, not a pure insertion, even though logically equivalent. `git diff --numstat
  dd7277958ec12332701483f811646e16d8d9b728 -- tests/test_demo1a_certification.py` read `134 1` (one
  deletion), which the plan's G11 constraint (no relaxation, no changed pre-existing line) forbids.
- **Fix:** Restored the original line byte-for-byte and added the `view = ...` read and the
  `_markdown_problems(view, record) == []` assertion as two new lines after it (the committed
  Markdown file is read twice, which is harmless -- both reads are the same immutable path).
- **Files modified:** `tests/test_demo1a_certification.py`
- **Verification:** `git diff --numstat dd7277958ec12332701483f811646e16d8d9b728 --
  tests/test_demo1a_certification.py` re-read `133 0` after the fix; the GREEN summary line above
  (`1 failed, 41 passed`) was measured after the fix.
- **Committed in:** `cd83f2d47d` (Task 2 commit; the mistake itself never reached a commit)

---

**Total deviations:** 1 auto-fixed (1 bug, caught before commit by the plan's own G11 check)
**Impact on plan:** No scope creep; the fix restores the exact plan-mandated shape (insertions
only against a pre-existing test).

## Issues Encountered

None beyond the deviation above.

## User Setup Required

None - no external service configuration required.

## Environment and Ledger Checks (per dispatch's project_overrides)

- Deleted count `0` in both test files, measured against `dd7277958ec12332701483f811646e16d8d9b728`
  (the plan's true BASE) after both commits: `tests/test_demo1a_certification.py` `133 0`,
  `tests/test_demo1a_phase27_governance.py` `110 0`.
- Ledger append-only: `git diff --diff-filter=D --name-only HEAD~1 HEAD` empty after each commit;
  no line removed from `27-RED-OBSERVATIONS.md`.
- Porcelain count: `265` at dispatch, `265` after each commit (measured 268 mid-task before each
  commit, from the two test files plus the ledger, as expected).
- `evidence/` absent throughout (`ABSENT` measured before Task 1, after Task 2, and at hand-off).
- No `./.venv/Scripts/python.exe` process left running (`ps -W | grep -ci "\.venv"` -> `0` at every
  checkpoint).
- WR-08's RED was an `AssertionError` via the ambient-hash stub, as specified: the ambient
  `hash-object` of `generated/demo/demo_0_external_target_criteria.json` measured `8e696abd...`,
  the `v3.0` blob `9be5952c...` -- reproduced independently before writing any test, matching the
  dispatch prompt's pre-registered figures. `core.autocrlf` unchanged (`false` throughout); no
  DEMO-0 file touched.
- Of the two pre-registered 27-12 stale-window failures, this plan's own verify commands exercise
  `tests/test_demo1a_certification.py`, which carries
  `test_every_digest_matches_the_committed_blob_at_head`: it failed identically, on the same
  `E ` line, in both RED and GREEN, matching 27-12's own GREEN measurement. This plan's commands
  never run `tests/test_demo1a_certification_gate_record.py`, so the second named failure
  (`test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification`) was not
  observed here; it is unaffected by this plan's edits and is recorded, not fixed, per
  instruction.
- No divergence from the plan's pre-registered figures (certification file collected count moved
  12 -> 15 as planned; governance file 8 -> 11 as planned).

## Next Phase Readiness

- WR-02, WR-03, WR-04 and WR-08 are closed in the undigested certification and governance files,
  each by a check that failed first against the reviewer's own reproduction shape, with no
  pre-existing assertion removed or weakened.
- The pre-registered G5 window (`test_every_digest_matches_the_committed_blob_at_head`) is
  unchanged and still expected until 27-14's re-certifying commit.
- 27-14 can now rely on WR-04's one-disposition-per-failure guarantee and WR-08's stat-cache-free
  DEMO-0 check when it re-certifies.

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-26*

## Self-Check: PASSED

- `tests/test_demo1a_certification.py` -- FOUND
- `tests/test_demo1a_phase27_governance.py` -- FOUND
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- FOUND
- Commit `52ee7c3065` (Task 1, RED) -- FOUND in `git log --oneline --all`
- Commit `cd83f2d47d` (Task 2, GREEN) -- FOUND in `git log --oneline --all`
