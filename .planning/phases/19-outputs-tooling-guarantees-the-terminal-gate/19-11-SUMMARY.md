---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 11
subsystem: reconciliation-tooling
tags: [demo0-report, cr-01, citation-confinement, path-traversal, mutation-testing, gap-closure]

requires:
  - phase: 19-05
    provides: "hayes_verify.demo0_report (resolve_citation, claim_mismatches, Demo0ReportRefusedError, CITATION_OUTSIDE_CITABLE_DIR, CITABLE_ARTIFACT_DIR)"
  - phase: 19-06
    provides: "tests/test_demo0_summary_mutation_kills.py's harness (Mutant, apply_constant_mutant, observe_red, LEDGER_PATH), 19-MUTATION-LEDGER.md (M19-01..M19-31, target_module=r pattern from M19-30/M19-31)"
  - phase: 19-10
    provides: "19-RED-OBSERVATIONS.md and 19-MUTATION-LEDGER.md in their post-CR-02 state (M19-01..M19-34)"
provides:
  - "CR-01 closed: a citation whose path half contains a backslash, or whose resolved path leaves generated/demo/ (including through a directory junction), is refused CITATION_OUTSIDE_CITABLE_DIR before any file is opened"
  - "hayes_verify.demo0_report: CITATION_FORBIDDEN_PATH_CHARACTERS (new, a one-tuple holding a backslash), _citation_resolves_inside_citable_dir (new, Path.resolve().parents membership, never a string prefix), resolve_citation (two new refusals before is_file(), both looked up by module-global name at call time)"
  - "tests/test_demo0_report.py: five new pytest.param confinement cases (backslash-traversal, mixed-separator-traversal, mixed-separator-subdirectory-traversal, backslash-inside-citable-dir, empty-path-half), the existing three parameters strengthened to match=CITATION_OUTSIDE_CITABLE_DIR, and a new junction-based link test proving Path.parents membership over a string-prefix check"
  - "tests/test_demo0_summary_mutation_kills.py: M19-35..M19-36, two genuine (kind: function, target_module=r) mutation kills proving the separator rule and the resolved-path confinement are neither one inert"
affects: [19-12, 19-13]

actuals:
  tokens: 5732
  tasks: 2
  commits: 2
  plan_head_before: d054837467

tech-stack:
  added: []
  patterns:
    - "A citation's confinement is judged two ways, independently: a textual character check (CITATION_FORBIDDEN_PATH_CHARACTERS, catching a backslash before any filesystem call) and a resolved-path check (_citation_resolves_inside_citable_dir, catching what Path.resolve() actually does with a link or junction) -- the second exists specifically because the first cannot see through a symlink/junction, and the first exists specifically because the second alone would still open a backslash-shaped path that happens to resolve inside (see backslash-inside-citable-dir, RESOLVED_INSIDE_WITH_A_BACKSLASH in the RED record)"
    - "Directory confinement is Path.parents membership, never a string-prefix test -- proven by a sibling directory (generated/demo-sibling) whose name textually extends the citable directory's own (generated/demo); a prefix check would wrongly admit it, membership in .parents does not"
    - "Both new names (CITATION_FORBIDDEN_PATH_CHARACTERS, _citation_resolves_inside_citable_dir) are referenced by bare module-global name inside resolve_citation, not captured in a local alias at import time, so a mutation-kill harness can swap either module attribute via setattr and have resolve_citation observe the swap on its next call -- the same pattern M19-30/M19-31 established for _DIGIT_PATTERN and _validate_summary_schema"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_report.py
    - tests/test_demo0_report.py
    - tests/test_demo0_summary_mutation_kills.py
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md

key-decisions:
  - "The developer's 2026-09-15 ruling ('Authorize gap-closure fix (Recommended)', 19-CHECKPOINT-DEMO0-REVIEW.md Question 2) authorized exactly 'reject backslashes; confine the resolved path' -- implemented as two independent refusals in resolve_citation, both before full_path.is_file() and any read, neither replacing the other. T-19-35's low severity is unchanged (G-6); WR-02 and IN-01 were not touched."
  - "The RED grid was observed exactly once per this task's own D19-26/D19-29 requirement, against the unmodified module at HEAD d626dcdc6b's descendant (no other src/hayes_verify/demo0_report.py edit existed yet): 5 failed, 30 passed -- an exact match to this plan's own pre-registered prediction, with no override-15 disagreement to record. The junction succeeded without privileges on this machine (Python 3.12.10, matching the planner's own measurement), so the link test's fallback to os.symlink was never exercised in this run; both branches are covered by the killer's own try/except structure regardless."
  - "M19-36's killer is the link test, not a same-file duplicate assertion, and not a second textual payload -- the ledger records why: once CITATION_FORBIDDEN_PATH_CHARACTERS exists, no backslash-shaped payload can reach _citation_resolves_inside_citable_dir at all (it is refused one line earlier), so only a link/junction escape -- which contains no forbidden character -- can exercise the confinement check on its own."
  - "A near-miss, self-caught before any judgment was made from it: the CR-01 tracer one-liner was first run piped through tee (\`... | tee \"$S/tracer_task1_pre.txt\"; echo EXIT=$?\`), which prints tee's own exit status, not python's -- CLAUDE.md's own 'Piped pytest exit code is tail's, not pytest's' anti-pattern, generalised to any piped command. The RED reading printed by the one-liner itself (NOT_REFUSED [...4 names...] CONTROL_RESOLVES True) was never in doubt -- only the exit-code text needed a second, unpiped run to be trusted. Re-run with output redirected (not piped) and \$? read directly: real exit code 1 pre-fix, 0 post-fix, both matching the printed NOT_REFUSED/CONTROL_RESOLVES readings exactly. No RED or GREEN judgment in this SUMMARY, the RED-OBSERVATIONS record, or either commit rests on the piped reading."

requirements-completed: [OUT-02]

coverage:
  - id: D1
    description: "The three new path-traversal shapes (backslash-traversal, mixed-separator-traversal, mixed-separator-subdirectory-traversal) and the three pre-existing confinement parameters are each refused CITATION_OUTSIDE_CITABLE_DIR before any file is opened"
    requirement: OUT-02
    verification:
      - kind: integration
        ref: "CR-01 tracer one-liner (Task 1's first <verify>), run before the fix (NOT_REFUSED with all four payloads, exit 1) and after (NOT_REFUSED [] CONTROL_RESOLVES True, exit 0)"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused (8 parameters, all pass, match=CITATION_OUTSIDE_CITABLE_DIR)"
        status: pass
    human_judgment: false
  - id: D2
    description: "Edge OUT-02 encoding: backslash-inside-citable-dir (a backslash that stays inside generated/demo/) is refused on the forbidden character alone, whatever the operating system would do with that path"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused[backslash-inside-citable-dir]"
        status: pass
    human_judgment: false
  - id: D3
    description: "Edge OUT-02 adjacency: a directory junction under generated/demo/ resolving into generated/demo-sibling (a name that textually extends the citable directory's own) is refused by Path.resolve().parents membership, never a string-prefix test -- with an in-fixture positive control proving the confinement check does not also refuse a legitimate citation"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused"
        status: pass
    human_judgment: false
  - id: D4
    description: "Edge OUT-02 empty: a citation whose path half is empty (#/DEMO_0_STATUS) is refused CITATION_OUTSIDE_CITABLE_DIR"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused[empty-path-half]"
        status: pass
    human_judgment: false
  - id: D5
    description: "The committed report is still a fresh build byte for byte, and every one of its claims still resolves to its printed value -- the two new rules change no committed citation (135 claims, 0 containing a backslash, all under generated/demo/, per the planner's own pre-registered measurement)"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte, ::test_every_report_claim_resolves_to_its_printed_value (both in the 11-node targeted verify, 11 passed)"
        status: pass
    human_judgment: false
  - id: D6
    description: "No existing report test, assertion or parametrize line was removed or relaxed while adding the five new parameters and the link test"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_report.py full file: 35 passed (was 29 before this task's first edit)"
        status: pass
      - kind: other
        ref: "git diff --no-color d626dcdc6b -- tests/test_demo0_report.py: REMOVED_ASSERTING_LINES 0"
        status: pass
    human_judgment: false
  - id: D7
    description: "The backslash, mixed-separator and link cases were observed RED against the unfixed resolver and recorded verbatim in 19-RED-OBSERVATIONS.md, each classified RESOLVED_OUTSIDE or RESOLVED_INSIDE_WITH_A_BACKSLASH, before the fix existed -- pytest's real summary line (5 failed, 30 passed) and every FAILED line captured verbatim"
    requirement: OUT-02
    verification:
      - kind: integration
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md 'Plan 19-11 Task 1' section, verbatim command and output"
        status: pass
      - kind: other
        ref: "Task 1's fifth verify one-liner: SECTION True FAILED_SUMMARY_LINES 1 RED_CASES 5 [...5 names...] CR 0"
        status: pass
    human_judgment: false
  - id: D8
    description: "The separator rule and the resolved-path confinement are each proven non-inert by a named mutant (M19-35, M19-36) killed by a named report test, ledgered with its observed RED line -- neither forced or recorded surviving without cause"
    requirement: OUT-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-35], [M19-36]"
        status: pass
      - kind: integration
        ref: "Ledger verify one-liner: LEDGER 36 M19-36 NEW_KINDS ['function','function'] OBSERVED_RED ['M19-35','M19-36'] NEW_OK True CR 0"
        status: pass
    human_judgment: false
  - id: D9
    description: "Regression: no existing DEMO-0 or portfolio-gate test broke across either commit. DEMO-0 regression (two-pass, per orchestrator note): terminal_determinism alone 14 passed; the other 30 test_demo0_*.py files plus test_portfolio_enforced_claim_gate.py 1117 passed. Combined mutation-file-plus-report-file verify 81 passed. Line-length regression gate 8 passed after each task. ruff clean on every edited .py file."
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_terminal_determinism.py: 14 passed in 82.79s"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py <30 other test_demo0_*.py files>: 1117 passed in 665.14s"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_summary_mutation_kills.py tests/test_demo0_report.py: 81 passed in 213.06s"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py: 8 passed (both tasks)"
        status: pass

duration: ~70min
completed: 2026-09-15
status: complete
---

# Phase 19 Plan 11: CR-01 Citation Confinement Fix Summary

**A backslash-forbidding character check and a `Path.resolve().parents`-membership confinement check, added to `demo0_report.resolve_citation` before any file is opened, close CR-01 / T-19-35 -- proven by five RED-first parametrized cases, a junction-based link test, and two genuine mutation kills (M19-35, M19-36).**

## Performance

- **Duration:** ~70 min (dominated by two multi-minute background pytest runs: the DEMO-0
  regression pass 2, 665.14s, and the combined mutation-file-plus-report-file verify, 213.06s --
  both launched `run_in_background: true` and polled per G-3)
- **Started:** 2026-09-15 (session start)
- **Completed:** 2026-09-15T12:25:20Z
- **Tasks:** 2
- **Files modified:** 5 (0 created)

## Accomplishments

- **Task 1 -- the RED-first confinement grid and the fix.** Five new `pytest.param` cases were
  added to `tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused`
  (`backslash-traversal`, `mixed-separator-traversal`, `mixed-separator-subdirectory-traversal`,
  `backslash-inside-citable-dir`, `empty-path-half`), its `pytest.raises` strengthened to
  `match=demo0_report.CITATION_OUTSIDE_CITABLE_DIR`, and a new junction-based test
  (`test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused`) was
  written -- all observed RED against the unmodified `src/hayes_verify/demo0_report.py` first
  (`5 failed, 30 passed`, an exact match to this plan's own pre-registered prediction, recorded
  verbatim in `19-RED-OBSERVATIONS.md`). Only then was `CITATION_FORBIDDEN_PATH_CHARACTERS`
  (a one-tuple holding a backslash) and `_citation_resolves_inside_citable_dir` (resolved-path
  `.parents` membership, never a string prefix) added to `demo0_report.py`, with `resolve_citation`
  gaining two new refusals before `full_path.is_file()`. Re-run green: the CR-01 tracer one-liner
  exits 0, the 11-node targeted verify passes, the whole report file passes (`35 passed`, up from
  `29` before this task's first edit), no existing assertion or parametrize line was removed
  (`REMOVED_ASSERTING_LINES 0`), `git status --porcelain -- generated/demo docs/demo` prints
  nothing, and the two-pass DEMO-0 regression (`14 passed` + `1117 passed`) and the line-length
  regression (`8 passed`) both hold. Committed at `66c3cb9be4`.
- **Task 2 -- mutation kills for both new rules.** `M19-35` (`CITATION_FORBIDDEN_PATH_CHARACTERS`
  emptied to `()`) and `M19-36` (`_citation_resolves_inside_citable_dir` replaced with a function
  that always returns `True`) were added to the mutation registry in
  `tests/test_demo0_summary_mutation_kills.py`, each `target_module=r` (the `demo0_report` module,
  the same pattern `M19-30`/`M19-31` established), and each killed by a Task 1 test invoked
  in-process (`_kill_m19_35` calls the parametrized confinement test directly with the
  `backslash-inside-citable-dir` citation; `_kill_m19_36` calls the link test with a fresh
  `tempfile.TemporaryDirectory()`), both wrapped to translate `pytest.fail.Exception` into
  `AssertionError("DID NOT RAISE ...")` exactly as `_kill_m19_18_writer_disagreement_guard` does.
  Both were observed genuinely RED (`AssertionError: DID NOT RAISE Demo0ReportRefusedError: ...`)
  before being trusted. `19-MUTATION-LEDGER.md` gained two rows, two bullets and two Observed RED
  lines, inserted only after the last existing `M19-34` entry (G-8) -- `git diff --no-color
  d626dcdc6b -- <ledger>` shows zero removed lines. The combined mutation-file-plus-report-file
  verify passed at `81 passed` (46 mutation-file nodes, up from 44, plus 35 report nodes), the
  ledger verify one-liner confirmed `LEDGER 36 M19-36`, and the line-length regression held.
  Committed at `88e0c2c0b5`.

## Deviations from Plan

None -- plan executed exactly as written, in the lettered A-E order Task 1's own action steps
specify (RED-first, then the fix, then GREEN).

## Issues Encountered

- **A self-caught near-miss on the "never judge pass/fail from a piped command" rule.** The CR-01
  tracer one-liner was first run piped through `tee` to capture output while also printing it,
  which reports `tee`'s own exit status via `$?`, not the one-liner's own -- CLAUDE.md's
  "Piped pytest exit code is tail's, not pytest's" anti-pattern, generalised beyond pytest. This
  was caught before any RED/GREEN judgment was made from the exit code: the one-liner was re-run
  with output redirected (never piped) both before and after the fix, and the real exit codes
  (`1` pre-fix, `0` post-fix) were read directly from `$?` and match the printed `NOT_REFUSED`/
  `CONTROL_RESOLVES` readings exactly in both runs. No RED or GREEN claim in this SUMMARY or in
  `19-RED-OBSERVATIONS.md` rests on the piped reading.
- **Two multi-minute background pytest runs, both launched `run_in_background: true`, output
  redirected to a file outside the repository, and polled repeatedly until pytest's own summary
  line appeared** (665.14s for the DEMO-0 regression pass 2; 213.06s for the combined Task 2
  verify). No pytest run was ever judged by a piped exit code. No second pytest process was ever
  started while a background run was alive (confirmed via `tasklist` before each new invocation).
  A wrong file list was used for the first DEMO-0 pass-2 attempt (11 hand-picked files instead of
  the full `tests/test_demo0_*.py` glob minus `test_demo0_terminal_determinism.py`) -- caught
  before it completed, the stray python process was killed (`taskkill //F //PID 38392`, confirmed
  gone via `tasklist`), and the run was restarted with the correct 30-file list plus the portfolio
  gate. No result from the wrong-scope run was recorded anywhere.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- CR-01 is closed: T-19-35 (the open finding this plan closed) is addressed by the fix, proven by
  six new report-test nodes (five parameters plus the link test) and two mutation kills. T-19-35's
  own severity (`low`) is unchanged, per G-6 and the developer's own ruling -- this plan closed the
  finding, not its severity classification.
- `CITATION_FORBIDDEN_PATH_CHARACTERS` and `_citation_resolves_inside_citable_dir` are the two
  names a later plan extending `resolve_citation`'s confinement rules would extend or replace --
  both looked up by module-global name at call time inside `resolve_citation`, matching the
  pattern `_DIGIT_PATTERN`/`_validate_summary_schema` (M19-30/M19-31) already established.
- Out of scope, recorded and not fixed (per G-6, no developer authorization to go further):
  `19-REVIEW.md` WR-02 and IN-01; any change to T-19-35's severity; OUT-02 `ordering` and
  `concurrency` (flagged assumptions, unchanged, per the accounting table in `19-10-PLAN.md`).
- Ready for plan `19-12` (D17-03/D17-02 re-runs, fresh-build comparison, recorded DEMO-0 gate --
  the close measurements this plan's fix and plan `19-10`'s fix together make possible).

## Self-Check: PASSED

- `src/hayes_verify/demo0_report.py` FOUND
- `tests/test_demo0_report.py` FOUND
- `tests/test_demo0_summary_mutation_kills.py` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md` FOUND
- Commit `66c3cb9be4` FOUND in `git log --oneline --all`
- Commit `88e0c2c0b5` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD` (Task 2, `88e0c2c0b5`) lists exactly two files, no
  deletions; `git show --name-status --format= HEAD~1` (Task 1, `66c3cb9be4`) lists exactly three
  files, no deletions
- `git rev-list --count d054837467..HEAD` measures `2` -- matches `actuals.commits`
- CR bytes confirmed `0` in every file this plan wrote or modified
- `git status --porcelain --untracked-files=no` after both commits matches this plan's own
  pre-task baseline exactly (override 16) -- only the pre-existing, unrelated Wave 2D
  modifications remain (`examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`)
  -- none of this plan's own paths
- `git status --porcelain -- generated/demo docs/demo` prints nothing after both commits -- no
  committed input or output changed
- Re-ran all acceptance criteria from both tasks: pass (ruff clean on both edited files each
  task, `git show --name-status --format= HEAD` scoped to declared files each task, the RED
  section holds all required content, the ledger diff shows zero removed lines)

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-15*
