---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 12
subsystem: reconciliation-tooling
tags: [demo0-summary, demo0-report, close-measurements, gap-closure, demo0-gate, evaluator-semantics]

requires:
  - phase: 19-10
    provides: "The CR-02 fix (src/hayes_verify/demo0_summary.py), committed cafca14b45/21fed0fbd5"
  - phase: 19-11
    provides: "The CR-01 fix (src/hayes_verify/demo0_report.py), committed 66c3cb9be4/88e0c2c0b5"
  - phase: 19-close-measurements
    provides: "19-CLOSE-MEASUREMENTS.md sections A-H (deef01b49c), including section H's D19_36_VERDICT: UNMET"
provides:
  - "Section I: Phase 17's --manifest-check (MATCH, EXIT=0) and the v2.1 evaluate-closure diff (EXIT=0) re-run at a HEAD carrying both fixes; git log over the seven EVALUATE_CLOSURE_PATHS since d626dcdc6b prints nothing; the gap closure's source surface since d626dcdc6b measured as exactly demo0_report.py and demo0_summary.py; a fresh summary build differs from the committed summary only at the four known build-time pointers; the committed report is still a fresh build byte for byte; no regeneration triggered"
  - "Section J: the DEMO-0 gate at the fixed HEAD, recorded leg by leg -- PASS1 (determinism alone) 14 passed, PASS2 (the rest of the DEMO-0 set) 1119 passed/14 deselected, LINE_LENGTH 8 passed, all green, matching the plan's pre-registered prediction exactly"
affects: [19-13]

actuals:
  tokens: 2742
  tasks: 2
  commits: 2
  plan_head_before: 65aad235be

tech-stack:
  added: []
  patterns:
    - "The differing-pointer comparison between a fresh summary build and the committed one (which section B originally did by hand) is now also reproducible mechanically: a small scratch script, run outside the repository, deep-walks both strip_volatile_fields records to leaf JSON-pointer/value pairs and diffs them -- confirming the known four-pointer build-time set is exhaustive rather than merely asserted"
    - "A gap-closure close-measurements plan re-runs the SAME two Phase 17 checks (D19-11) rather than re-deriving new ones, and treats any disagreement as a found result to record, never a target to reach -- the same discipline sections A-H already established"

key-files:
  created: []
  modified:
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md

key-decisions:
  - "No regeneration of generated/demo/demo_0_summary.json or docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md was triggered: the fresh-build comparison (step 5) exited 0 with the difference confined to the four known build-time pointers, and the byte-for-byte report test (step 6) passed 1 passed with no failure -- both conditions of 19-03's regeneration rule stayed unmet, so GAP_REGENERATED: no and git status --porcelain -- generated/demo docs/demo prints nothing."
  - "All three DEMO-0 gate legs measured exactly the plan's own pre-registered prediction (PASS1 14, PASS2 1119, LINE_LENGTH 8) -- no override-15 disagreement to record. The 1119 figure is the arithmetic sum the plan's <interfaces> derived (1071 baseline + 37 grid nodes from 19-10 Task 1 + 6 new report parameters from 19-11 Task 1 + 3 mutation kills from 19-10 Task 2 + 2 mutation kills from 19-11 Task 2), re-measured rather than assumed."

requirements-completed: [TEST-03]

coverage:
  - id: D1
    description: "Phase 17's two existing checks (D19-11) are re-run at a HEAD carrying both fixes and recorded, never assumed: --manifest-check reports status MATCH with EXIT=0, and git diff --quiet over the seven EVALUATE_CLOSURE_PATHS against the v2.1 tag exits 0"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "Task 1's first two <verify> one-liners (manifest-check and evaluate-closure diff), both EXIT=0"
        status: pass
      - kind: integration
        ref: "Task 1's record verify one-liner: MANIFEST ['MATCH'] ['0'], LIVE_MANIFEST MATCH, CLOSURE_DIFF_EXIT ['0']"
        status: pass
    human_judgment: false
  - id: D2
    description: "The gap closure's source changes since d626dcdc6b are exactly src/hayes_verify/demo0_report.py and src/hayes_verify/demo0_summary.py, and no commit since d626dcdc6b touched an EVALUATE_CLOSURE_PATHS file -- existing evaluator and control semantics are unchanged"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "git log --format=%h d626dcdc6b..HEAD over the seven EVALUATE_CLOSURE_PATHS: prints nothing"
        status: pass
      - kind: integration
        ref: "Task 1's third <verify> one-liner: SRC_CHANGED_SINCE_D626DCDC6B ['src/hayes_verify/demo0_report.py', 'src/hayes_verify/demo0_summary.py'] EQUALS_GAP_SURFACE True"
        status: pass
    human_judgment: false
  - id: D3
    description: "A fresh summary build equals the committed generated/demo/demo_0_summary.json after strip_volatile_fields and removal of exactly the four known build-time pointers, and the committed report is a fresh build byte for byte"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "Task 1's fourth <verify> one-liner: BUILD_EXIT 0 EQUAL_OUTSIDE_THE_KNOWN_BUILD_TIME_SET True"
        status: pass
      - kind: other
        ref: "Scratch diff-pointer script (outside the repository): DIFFERING_POINTERS_COUNT 4, all four equal to the plan's pre-registered set and section B's known set"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte: 1 passed"
        status: pass
    human_judgment: false
  - id: D4
    description: "Because neither comparison in D3 showed a difference outside the known set, nothing under generated/demo or docs/demo was regenerated -- GAP_REGENERATED: no, and git status --porcelain -- generated/demo docs/demo prints nothing"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "git status --porcelain -- generated/demo docs/demo: empty, EXIT=0"
        status: pass
    human_judgment: false
  - id: D5
    description: "The DEMO-0 gate is green at a HEAD carrying both fixes, recorded leg by leg: PASS1 (determinism alone) 14 passed, PASS2 (the rest of the DEMO-0 set, determinism deselected) 1119 passed/14 deselected, LINE_LENGTH 8 passed -- none report a failure or an error, and each leg's invocation carries no --basetemp with its output file outside the repository"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_terminal_determinism.py: 14 passed in 88.39s"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --deselect tests/test_demo0_terminal_determinism.py: 1119 passed, 14 deselected in 656.72s"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py: 8 passed in 1.17s"
        status: pass
      - kind: integration
        ref: "Task 2's record verify one-liner: TIED/FILE_AGREES/GREEN all True for all three legs, HEAD_IS_CURRENT_FOR_GAP_FILES True, HEAD_CONTAINS_GAP_FIXES True"
        status: pass
    human_judgment: false
  - id: D6
    description: "Sections A-H of 19-CLOSE-MEASUREMENTS.md, including section H's D19_36_VERDICT: UNMET, stay byte-identical -- the blob at deef01b49c is a byte prefix of the file after both commits"
    requirement: TEST-03
    verification:
      - kind: other
        ref: "Both tasks' record verify one-liners: PREFIX_UNCHANGED True (git show deef01b49c:<record> is a byte prefix of the working file), ORIGINAL_VERDICT ['UNMET']"
        status: pass
    human_judgment: false

duration: ~35min
completed: 2026-09-15
status: complete
---

# Phase 19 Plan 12: Gap-Closure Close Re-Runs -- Semantics Unchanged, Outputs Still Fresh, DEMO-0 Gate Green Summary

**Phase 17's two checks and a re-measured source-surface diff confirm the CR-01/CR-02 fixes moved no evaluator or control semantics; a fresh summary/report build still matches the committed outputs at exactly the four known build-time pointers, so nothing was regenerated; and the DEMO-0 gate is green leg by leg (14 / 1119 / 8 passed) at the fixed HEAD, exactly matching the plan's own pre-registered prediction.**

## Performance

- **Duration:** ~35 min (dominated by the ~11-minute PASS2 DEMO-0 regression leg, run in the
  background per G-3 and polled to completion; the ~88s PASS1 leg was similarly backgrounded)
- **Started:** 2026-09-15 (session start)
- **Completed:** 2026-09-15T13:13:00Z
- **Tasks:** 2
- **Files modified:** 1

## Accomplishments

- **Task 1 -- Phase 17's checks, the source surface and both fresh-build comparisons.** Re-ran
  `--manifest-check` (`status: MATCH`, `EXIT=0`) and the v2.1 evaluate-closure diff (`EXIT=0`)
  against the seven `EVALUATE_CLOSURE_PATHS`, printed from the constant rather than retyped.
  `git log --format=%h d626dcdc6b..HEAD` over those same seven paths printed nothing. The
  source-surface one-liner confirmed the gap closure's only `src/` changes since `d626dcdc6b` are
  `demo0_report.py` and `demo0_summary.py`. The summary build-comparison one-liner confirmed a
  fresh build equals the committed `generated/demo/demo_0_summary.json` after
  `strip_volatile_fields` and removal of the four known build-time pointers; a scratch script
  (run outside the repository) independently walked both records and confirmed exactly those four
  pointers differ, and no others -- re-measured, matching § B's known set exactly.
  `tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte` passed
  (1 passed). Since neither comparison showed a difference outside the known set, 19-03's
  regeneration rule was not triggered: nothing under `generated/demo` or `docs/demo` changed.
  Appended section I to `19-CLOSE-MEASUREMENTS.md`; sections A-H stayed byte-identical to
  `deef01b49c`. Committed `b9976b4b04`.
- **Task 2 -- the DEMO-0 gate at the fixed HEAD, recorded leg by leg.** With 17.7 GB free RAM
  (well above the 6 GB floor) and no python process running before each leg, three pytest legs
  ran strictly one after another, each backgrounded with its output at a drive-absolute path
  outside the repository: PASS1 (`tests/test_demo0_terminal_determinism.py` alone) `14 passed in
  88.39s`; PASS2 (`tests/test_portfolio_enforced_claim_gate.py` + `tests/test_demo0_*.py`,
  determinism deselected) `1119 passed, 14 deselected in 656.72s`; LINE_LENGTH
  (`tests/test_lint_line_length_regression.py`) `8 passed in 1.17s`. All three exactly matched
  the plan's own pre-registered prediction (14, 1119, 8) -- no disagreement to record. Appended
  section J to `19-CLOSE-MEASUREMENTS.md`; sections A-H and I stayed byte-identical. Committed
  `1b1aff6404`.

## Task Commits

1. **Task 1: Phase 17 re-runs and fresh-build comparison after the CR-01 and CR-02 fixes** -
   `b9976b4b04` (docs)
2. **Task 2: DEMO-0 gate at the fixed HEAD, recorded leg by leg** - `1b1aff6404` (docs)

## Files Created/Modified

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` -
  sections I and J appended after section H (append-only; sections A-H unchanged, confirmed a
  byte prefix of `deef01b49c` after both commits)

## Decisions Made

See `key-decisions` in the frontmatter: no regeneration was triggered (both regeneration-rule
conditions stayed unmet), and all three DEMO-0 gate legs matched the plan's own pre-registered
prediction exactly, with the 1119 figure's derivation re-measured against 19-10's and 19-11's own
recorded node-count deltas.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug, self-caught process deviation] A premature section-J placeholder heading was
appended to the record during Task 1, before Task 2 existed, and had to be reverted**
- **Found during:** Task 1, immediately after drafting section I's `Edit` call
- **Issue:** While appending section I, an extra `## J. Gap-closure DEMO-0 gate (G3 precondition)`
  heading with a `[appended by Task 2]` placeholder was mistakenly included in the same edit --
  outside Task 1's own action text, which specifies only section I's content for this task's
  commit.
- **Fix:** Caught before any verify or commit for Task 1. Removed the placeholder heading and
  placeholder text via a second `Edit` call, restoring the file to end exactly at section I's own
  last line, then re-ran the CR-byte check and Task 1's record verify one-liner before staging or
  committing.
- **Files modified:** `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md`
  (the placeholder was removed before any commit existed with it present)
- **Verification:** Task 1's record verify one-liner passed (`EXIT=0`) after the removal; `git
  status --porcelain --untracked-files=no` matched the pre-task baseline exactly before staging
- **Committed in:** No commit exists of the placeholder; it never reached git history. Section J
  was correctly authored and committed in Task 2 (`1b1aff6404`).
- **Second, minor near-miss in the same vein:** the first draft of section J's `GAP_GATE_HEAD`
  marker line carried trailing explanatory prose on the same line
  (`` GAP_GATE_HEAD: `<hash>` (Task 1's commit; ...) ``), which the record's own strict
  single-line marker parser (`.strip().strip(backtick).strip()`) does not separate from the
  marker value -- Task 2's verify one-liner failed with `fatal: bad revision` because the parsed
  "HEAD" string included the trailing prose. Caught immediately from the verify's own error
  output, before any commit: the prose was moved to its own sentence above the marker, leaving
  `` GAP_GATE_HEAD: `<hash>` `` alone on its line. Re-ran the full Task 2 verify one-liner, which
  then passed (`EXIT=0`). No commit exists of the malformed marker line.

---

**Total deviations:** 1 self-caught process deviation (Rule 1, two related near-misses), both
corrected before any commit existed with the defect present.
**Impact on plan:** None on the shipped result. Both were caught by this plan's own verify
one-liners or by re-reading the plan's own action text before staging, and neither reached git
history. No scope creep, no behavior difference from what the plan specified.

## Issues Encountered

- **Foreground `sleep` beyond a short duration is blocked in this runtime** ("Blocked: sleep 60
  ... To wait for a condition, use Monitor with an until-loop"). PASS1 was launched
  `run_in_background: true` and its completion was observed via the harness's own background-task
  notification. PASS2 (the ~11-minute leg) was polled with a single Bash call using a bounded
  `until grep -q "EXIT=" "$P2"; do sleep 5; done` loop inside one tool invocation (not chained
  foreground sleeps across separate calls), which completed and returned pytest's own final
  summary line and `EXIT=0` after 656.72s. No pytest run was ever judged from a piped exit code;
  pass/fail was read from each output file's own final summary line and its own `EXIT=` line,
  exactly as G-1/G-3 require.
- None beyond the two self-caught process deviations documented above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- The gap closure's semantics claim is now on the record, measured rather than assumed: no
  evaluator or control-semantics file moved since `d626dcdc6b`, the only `src/` surface touched
  is the two demo0 modules this closure was authorized to fix, and the committed summary and
  report are still exactly what the generator produces.
- The DEMO-0 gate is recorded green leg by leg at a HEAD carrying both fixes
  (`b9976b4b040bfb2d83d1400659c56be3721c8c95`), satisfying plan `19-13`'s G3 precondition. Plan
  `19-13`'s own Task 1 can re-run this plan's Task 2 verify one-liner directly against
  `GAP_GATE_HEAD` to confirm the precondition still holds at its own dispatch time.
- Sections A-H of `19-CLOSE-MEASUREMENTS.md`, including section H's `D19_36_VERDICT: UNMET`, are
  confirmed byte-identical to `deef01b49c` after both of this plan's commits -- the record only
  grew (G-8).
- No `state.*` helper, `roadmap.*` mutator, `requirements.mark-complete` or `phase.complete` was
  called by this plan (G-5, orchestrator override 7). `.planning/STATE.md`, `.planning/ROADMAP.md`,
  `.planning/REQUIREMENTS.md` and `.planning/WINDOWS.md` are untouched by this plan; the
  orchestrator owns those writes. No `--basetemp` argument was passed in any pytest invocation
  (G-1). No full-suite run was taken (G-4; that belongs to plan `19-13` alone). Every commit used
  explicit paths (`git add --`) and was verified against `git show --name-status --format= HEAD`
  listing exactly the one declared record file per commit (G-9). No pytest result was judged from
  a piped exit code (G-3). No python process was left running at any point this plan's own
  commands were not actively executing (confirmed via `tasklist` before each pytest invocation and
  again at the end of the plan). `git status --porcelain --untracked-files=no` after both commits
  matches this plan's own pre-task baseline exactly (override 16) -- only the pre-existing,
  unrelated Wave 2D modifications remain, none of this plan's own paths.
- Ready for plan `19-13` (the single new governed full-suite run, pre-registered and reconciled).

## Self-Check: PASSED

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md`
  FOUND
- Commit `b9976b4b04` FOUND in `git log --oneline --all`
- Commit `1b1aff6404` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD` (Task 2, `1b1aff6404`) lists exactly one file, no
  deletions; `git show --name-status --format= HEAD~1` (Task 1, `b9976b4b04`) lists exactly one
  file, no deletions
- `git rev-list --count 65aad235be..HEAD` measures `2` -- matches `actuals.commits`
- CR bytes confirmed `0` in the record file after both commits
- `git status --porcelain --untracked-files=no` after both commits matches this plan's own
  pre-task baseline exactly (override 16) -- only the pre-existing, unrelated Wave 2D
  modifications remain (`examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`)
  -- none of this plan's own paths
- `git status --porcelain -- generated/demo docs/demo` prints nothing after both commits -- no
  committed input or output changed
- Re-ran both tasks' record verify one-liners against the final committed file: both `EXIT=0`,
  `PREFIX_UNCHANGED True`, `ORIGINAL_VERDICT ['UNMET']`
- No python process running at end of plan (`tasklist //FI "IMAGENAME eq python.exe" //NH`:
  `INFO: No tasks are running which match the specified criteria.`)

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-15*
