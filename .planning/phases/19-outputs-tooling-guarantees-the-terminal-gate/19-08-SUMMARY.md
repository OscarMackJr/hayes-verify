---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 08
subsystem: reconciliation-tooling
tags: [close-measurements, node-id-survival, ast, git-archive, tests-diff-audit, demo0, phase-19]

requires:
  - phase: 19-07
    provides: "strip_volatile_fields/mask_volatile_claims (the exact allowlist comparison this plan's SS B regeneration re-uses), the VOLATILE_FIELD_POINTERS set this plan measured against and found does not (yet) cover the MERGES/PUSHES command-narration drift"
  - phase: 17
    provides: "check_evaluator_code_manifest / --manifest-check and compare_tracked_closure_to_baseline (D17-02/D17-03), re-run verbatim at Phase 19 close per D19-11"
  - phase: 13.1
    provides: "the 1305-passed / 0-failed v2.1 close baseline this plan's SS C measures the live v2.1-tag collection against"
provides:
  - "19-CLOSE-MEASUREMENTS.md SS A-D: the D17-03/D17-02 close re-runs (MATCH/EXIT=0/EXIT=0), the regeneration-at-close comparison (two differing, HEAD-dependent counter-narration pointers, disclosed not absorbed), v2.1 node-ID survival (1318 collected, 1 raw missing entry recorded as a finding, explained as a path-embedding parametrize artifact, not a real survival loss), and the tests/ diff audit since v2.1 (30 A, 1 M, 20 removed lines each classified within override 9's stem-set/count/narration-widening categories, no UNJUSTIFIED)"
  - "19-V2_1-NODE-IDS.txt: the 1318 v2.1-tag collected node IDs, sorted, LF, committed as the permanent survival baseline"
  - "tests/test_demo0_suite_baseline_survival.py: parse_node_id and survival_failures (ast-only, no subprocess, resolving file::function / file::function[param] / file::Class::method / module- and class-level def and async def), plus the permanent GREEN test, its own RED-leg test with three synthetic cases, and the baseline-count cross-check against SS C"
affects: [19-09]

actuals:
  tokens: 44469
  tasks: 2
  commits: 2
  plan_head_before: 5b3aa3744c983e0a17a3b6b8c340e5d20b5cec60

tech-stack:
  added: []
  patterns:
    - "ast-only survival check: parse each candidate file once (cached per call), walk only immediate module- or class-level FunctionDef/AsyncFunctionDef children -- no subprocess, no import of the test modules under check, so confirming a test still exists never executes any test code or re-collects via pytest"
    - "Obtain a frozen historical test tree via git archive into a mktemp -d scratch directory, extracted with tar, never git checkout/worktree add/stash/reset -- the only sanctioned route to old test bytes in this protected worktree (T-1-11)"
    - "Record a measured non-empty 'finding' rather than silently reconciling it to the expected empty result -- the raw v2.1-minus-live node-ID string diff (1 entry) is disclosed in full with its explanation, and separately logged to .planning/WINDOWS.md as kind unmet-truth, rather than treated as satisfying the must_haves criterion by narration alone"

key-files:
  created:
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-V2_1-NODE-IDS.txt
    - tests/test_demo0_suite_baseline_survival.py
  modified:
    - generated/demo/demo_0_summary.json
    - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md

key-decisions:
  - "SS B's regeneration comparison found two differing pointers beyond strip_volatile_fields's eight-pointer allowlist and the additionally-ignored hayes_verify_commit/hayes_identity.commit: reconciliation_evidence/counter_evidence/{2,3}/commands/0/command, the MERGES and PUSHES counters' own narration strings, which embed the live head_commit and the resulting walked-commit count. This is recorded as a disclosed, explained finding (HEAD moved from de218c68 to 5b3aa374 between builds, walked-commit count moved from 378 to 384, both counters' value/rung unchanged) rather than absorbed or silently treated as already covered by VOLATILE_FIELD_POINTERS -- widening that allowlist to cover this field is named as a candidate follow-up, not performed here (out of this plan's file list)."
  - "The raw v2.1-minus-live node-ID missing set is 1, not empty (the must_haves-stated criterion), and is recorded as a finding rather than resolved away: test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused's third parametrize case embeds the test module's own __file__ path as a parameter value, which necessarily differs between the v2.1 extraction scratch directory and the live repository root. The AST-level survival_failures (which drops the trailing [param] suffix before resolving by file+function) independently confirms the underlying function DOES survive -- so this is a measurement-methodology artifact of the raw collect-only node-ID string, disclosed in full in SS C and logged to .planning/WINDOWS.md (kind unmet-truth), not silently narrated as satisfied."
  - "The 20 tests/test_portfolio_enforced_claim_gate.py removed lines' classification into COUNT_LITERAL_WIDENING / STEM_SET_WIDENING / NARRATION_WIDENING is a judgement call this task records for a human reader to re-check, per T-19-60's threat-register disposition (no test independently adjudicates which of the three widening classes is correct -- only that every removed line is present, verbatim, with one of the four class tokens, which the third verify enforces). 10 lines classified NARRATION_WIDENING (comments/docstring prose), 3 STEM_SET_WIDENING (the actual two-glob tuple, the discovered-set union, and the tuple-equality assert), 7 COUNT_LITERAL_WIDENING (the literal 8 and its spelled-out/prose occurrences)."

requirements-completed: [TEST-03, OUT-04]

coverage:
  - id: D1
    description: "The D17-03 --manifest-check and D17-02 byte-identity closure diff are re-run at Phase 19 close and recorded verbatim with EXIT= lines; both report no difference (MATCH / EXIT=0 / EXIT=0)"
    requirement: OUT-04
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md SS A (verbatim command output); Task 1 verify 1-2 (automated re-run)"
        status: pass
      - kind: integration
        ref: "Task 1 verify 3 (T-19-50 one-liner, re-derives both checks read-only and asserts record agreement)"
        status: pass
    human_judgment: false
  - id: D2
    description: "The summary and report are regenerated at close and compared against their previous commit through strip_volatile_fields/mask_volatile_claims plus the additional commit-field exclusions; every non-volatile difference (two counter-narration command strings) is recorded, not absorbed"
    requirement: OUT-04
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md SS B (differing pointers listed verbatim, new terminal block, SEMANTICS_UNCHANGED: yes)"
        status: pass
      - kind: integration
        ref: "Task 1 verify 3 (T-19-50 one-liner; RECORD_AGREES True, PHASE19_CLOSURE_COMMITS [])"
        status: pass
    human_judgment: false
  - id: D3
    description: "The v2.1 tag's tests are extracted by git archive into a directory outside the repository (never checkout/worktree/stash) and collected; the live suite is collected; the v2.1-minus-live node-ID set is recorded as a count and a full list, with the one non-empty entry disclosed as a finding and explained, not absorbed"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md SS C (verbatim commands/EXIT= lines, 1318 v2.1 / 2432 live collected, missing=1 with full entry and explanation)"
        status: pass
      - kind: integration
        ref: "acceptance check: git status --porcelain --untracked-files=all -- . shows no new path from the archive/collection steps other than pre-existing .pytest-temp-19/ subdirectories"
        status: pass
    human_judgment: false
  - id: D4
    description: "The v2.1 node-ID list (1318 entries) is committed, and a permanent ast-only test (no subprocess) confirms every v2.1 node's file and function still exist; a deleted or renamed test is observed RED, with the RED leg run uncaught first and recorded"
    requirement: TEST-03
    verification:
      - kind: unit
        ref: "tests/test_demo0_suite_baseline_survival.py::test_every_v2_1_test_node_still_exists_in_the_live_tree"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_suite_baseline_survival.py::test_the_survival_check_reports_a_deleted_or_renamed_test"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_suite_baseline_survival.py::test_the_baseline_list_matches_the_recorded_v2_1_collection"
        status: pass
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md 'RED leg' subsection (three synthetic cases run uncaught, verbatim output)"
        status: pass
    human_judgment: false
  - id: D5
    description: "A git diff over tests/ from v2.1 to HEAD is recorded with every status (30 A, 1 M); the one M carries its per-commit justification and every removed line (20) is classified; no D/R status and no UNJUSTIFIED line exist, so no FINDING line is required, and the third verify (T-19-48) re-derives this read-only"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md SS D (verbatim name-status, commit log, 20 CLASSIFIED lines)"
        status: pass
      - kind: integration
        ref: "Task 2 verify 3 (T-19-48 one-liner; CLASSIFICATION_MATCH True, MISSING_FINDING [], UNLISTED [])"
        status: pass
    human_judgment: false
  - id: D6
    description: "The written record states whether existing evaluator or control semantics changed, citing SS A's two re-run checks and the regenerated SOURCE_CONTROL_SEMANTICS_CHANGED counter, not asserted independently"
    requirement: OUT-04
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md SS B ('Existing evaluator and control semantics unchanged: yes' with its derivation named; SEMANTICS_UNCHANGED: yes marker)"
        status: pass
    human_judgment: false
  - id: D7
    description: "Regression: no existing DEMO-0 or portfolio-gate test broke across either task's commit. 1082 passed after Task 1, 1085 passed after Task 2 (three more, this plan's own new survival-test file); line-length regression gate 8 passed; ruff clean on the one edited .py file"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19"
        status: pass
    human_judgment: false

duration: ~50min
completed: 2026-09-14
status: complete
---

# Phase 19 Plan 08: Close Measurements -- D17-03/D17-02 Re-runs, Regeneration Comparison, and v2.1 Node-ID/Tests-Diff Survival Audit Summary

**The Phase 19 close measurements D17-03 and TEST-03 require are now recorded: both close re-runs report no difference, the regenerated outputs' only non-volatile drift (two HEAD-dependent counter-narration strings) is disclosed, 1318 v2.1-tag test nodes are committed as a permanent ast-only survival baseline with one raw string-level "missing" entry honestly recorded as a measurement artifact rather than absorbed, and the tests/ diff since v2.1 (30 additions, 1 justified modification, 20 classified removed lines, zero unjustified) is fully audited.**

## Performance

- **Duration:** ~50 min (dominated by two ~10-minute DEMO-0 regressions, both launched
  `run_in_background: true` and polled via bounded wait loops per the orchestrator's standing
  guidance; the git-archive/tar/collect-only measurement sequence itself ran in under a minute)
- **Started:** 2026-09-14T23:04:08Z
- **Completed:** 2026-09-14T23:54:00Z (approx.)
- **Tasks:** 2
- **Files created:** 3
- **Files modified:** 2

## Accomplishments

- **Task 1 -- close re-runs and regeneration comparison.** `19-CLOSE-MEASUREMENTS.md` SS A records
  the D17-03 `--manifest-check` re-run (`status: MATCH`, `EXIT=0`) and the D17-02 tracked-closure
  byte-identity diff against `v2.1`'s `85ddb92825ec5f6484c425fdd9d34ec68057b6d9`
  (`git diff --quiet`, `EXIT=0`) verbatim, with the three required marker lines
  (`MANIFEST_CHECK_STATUS`, `MANIFEST_CHECK_EXIT`, `CLOSURE_DIFF_EXIT`). SS B regenerates both the
  summary and the report at close, compares them against the previously-committed versions through
  `strip_volatile_fields`/`mask_volatile_claims` plus the plan's additional `hayes_verify_commit`
  exclusions, and finds exactly two differing pointers beyond that allowlist -- the `MERGES` and
  `PUSHES` counters' own `commands[0].command` narration strings, which embed the live `head_commit`
  and walked-commit count and therefore legitimately move every time `HEAD` advances between builds.
  Both counters' `value`/`rung` are identical; only the narration text moved. This is disclosed in
  full (not absorbed into "no difference," and not silently treated as already covered by
  `VOLATILE_FIELD_POINTERS`, which does not currently name this field). `SEMANTICS_UNCHANGED: yes`,
  derived from SS A's two re-runs and the regenerated `SOURCE_CONTROL_SEMANTICS_CHANGED` counter
  (`0`), per this plan's requirement to derive that statement rather than assert it.
  `PHASE19_CLOSURE_COMMITS` (`git log 1f1d46ed45..HEAD -- <EVALUATE_CLOSURE_PATHS>`) is empty -- no
  Phase 19 commit touched the tracked evaluate closure. The third verify (T-19-50) re-derives all
  four markers read-only and passed.
- **Task 2 -- node-ID survival and the tests/ diff audit.** `v2.1`'s full tree was obtained only via
  `git archive` into a `mktemp -d` scratch directory outside the repository, extracted with `tar`
  (never checkout/worktree/stash/reset). `pytest --collect-only` against that extraction (importing
  this repository's *current* `hayes_verify`, per this task's own stated limitation) collected 1318
  node IDs, 13 more than the `13.1-02-SUMMARY.md` baseline of 1305 -- explained by 46 intervening
  test-adding commits between that earlier close commit and the `v2.1` tag point, not investigated
  function-by-function. The live tree collected 2432. The raw `v2.1 - live` string-set difference is
  1 entry, not the empty result the must_haves criterion names: a parametrize case in
  `test_aa4_evidence_contract.py` embeds the test module's own extraction-directory `__file__` path
  as one parameter value, which is necessarily different between the scratch extraction and the live
  repository root. This is recorded as a finding, not absorbed, and separately logged to
  `.planning/WINDOWS.md` (`kind: unmet-truth`) so it stays visible past this SUMMARY. The 1318 node
  IDs were committed verbatim (sorted, LF) as `19-V2_1-NODE-IDS.txt`.
  `tests/test_demo0_suite_baseline_survival.py` implements `parse_node_id` (resolving
  `file::function`, `file::function[param]`, and `file::Class::method` forms, dropping any trailing
  `[...]` suffix) and `survival_failures` (`ast`-only, no subprocess, resolving module-level and
  class-level `def`/`async def`, one parse per file regardless of how many node IDs share it). The
  permanent GREEN test (`survival_failures` over the full 1318-entry committed baseline against the
  live tree) returns `[]`, confirming that dropping the `[param]` suffix resolves the one raw-string
  "missing" entry above to a surviving function -- both facts are recorded, neither is used to
  quietly cancel the other. The RED leg (three synthetic cases: a non-existent function, a
  non-existent file, and a `tmp_path` copy of a real test file with a renamed function) was run
  uncaught first, observed to fail as expected, recorded verbatim in `19-CLOSE-MEASUREMENTS.md`, and
  then wrapped in its own permanent regression test. A third test cross-checks the committed
  baseline's line count against the collected-count figure `19-CLOSE-MEASUREMENTS.md` SS C records,
  parsed from the file rather than retyped. `git diff --name-status v2.1..HEAD -- tests/` shows 30
  `A` and 1 `M` (`tests/test_portfolio_enforced_claim_gate.py`, the single modification predicted at
  planning time and confirmed here by measurement); its commit log (7 commits) and all 20 removed
  lines (each classified `COUNT_LITERAL_WIDENING`, `STEM_SET_WIDENING`, or `NARRATION_WIDENING` --
  none `UNJUSTIFIED`) are recorded in SS D, matching override 9's allowed stem-set/count/narration
  widening exactly. No `D`/`R` status and no `UNJUSTIFIED` line exist, so no `FINDING` line is
  required. The third verify (T-19-48) re-derives the diff and removed-line classification read-only
  and passed.

## Task Commits

1. **Task 1: Close-time re-runs of the D17-03 and byte-identity checks, and regeneration compared
   modulo the allowlist** - `8d6d4aa104` (docs)
2. **Task 2: Node-ID survival against v2.1, the committed baseline list with a permanent survival
   test, and the tests/ diff audit** - `cb1f0e641a` (test)

_Note: Task 1 is `type="auto"` (no `tdd="true"`), so it carries a single `docs` commit rather than a
RED/GREEN split, matching the plan's own instruction to write, run, check and commit in one pass.
Task 2 carries `tdd="true"`; the RED leg (three synthetic cases) was run uncaught before being
trusted, per this task's own instruction, and the record of that observation lives in
`19-CLOSE-MEASUREMENTS.md`'s "RED leg" subsection rather than `19-RED-OBSERVATIONS.md` (that file is
not in Task 2's declared `<files>` list). This repository's `workflow.tdd_mode` is not configured
and this plan's frontmatter is `type: execute`, so the formal `gsd_run check tdd-red-evidence`
plan-level gate does not apply -- the same disposition every prior Phase 19 plan recorded. Test and
implementation were committed together in one `test` commit rather than split into separate
`test`/`feat` commits, matching that same prior disposition (the "test" prefix reflects that this
task's own files are entirely test/measurement artifacts, not production source)._

## Files Created/Modified

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` --
  created by Task 1 (SS A, SS B), extended by Task 2 (SS C, the RED-leg subsection, SS D)
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-V2_1-NODE-IDS.txt` -- the
  1318 v2.1-tag collected node IDs, sorted, one per line, LF
- `tests/test_demo0_suite_baseline_survival.py` -- `BASELINE_NODE_IDS_PATH`, `parse_node_id`,
  `survival_failures`, `test_every_v2_1_test_node_still_exists_in_the_live_tree`,
  `test_the_survival_check_reports_a_deleted_or_renamed_test`,
  `test_the_baseline_list_matches_the_recorded_v2_1_collection`
- `generated/demo/demo_0_summary.json` -- regenerated at close; the disclosed
  `counter_evidence[2,3].commands[0].command` drift is the expected consequence of `HEAD` advancing
  between builds (override 16's regeneration rule)
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` -- regenerated to match

## Decisions Made

See `key-decisions` in the frontmatter for the three decisions made during execution (the
MERGES/PUSHES command-narration drift disclosure, the raw-missing-node-ID finding and its
`.planning/WINDOWS.md` entry, and the removed-line classification judgement call).

## Deviations from Plan

None - plan executed exactly as written. The two findings recorded above (the two differing
regeneration pointers, and the one raw node-ID "missing" entry) are not deviations: this plan's own
action text explicitly anticipates and instructs the recording of exactly these kinds of results
("recorded... not absorbed"), and both were disclosed per that instruction rather than fixed,
excepted, or narrated away.

## Issues Encountered

- **The `git archive`/`--collect-only` measurement sequence, run against `v2.1`'s frozen tests
  importing this repository's live `hayes_verify`, produced one raw node-ID string mismatch that
  required careful, non-absorbing disclosure rather than a quick "0 missing" write-up.** Resolved by
  recording the finding in full in `19-CLOSE-MEASUREMENTS.md` SS C, cross-referencing the independent
  `ast`-level survival confirmation, and logging it to `.planning/WINDOWS.md`
  (`kind: unmet-truth`) so it remains visible to `/gsd-ship`'s open-ledger gate rather than being
  buried in this SUMMARY alone.
- **Two DEMO-0 regressions (~618s each), watched via until-loop polling.** Both
  `tests/test_portfolio_enforced_claim_gate.py` + `tests/test_demo0_*.py` runs (617.93s after Task 1,
  618.94s after Task 2, the latter now including this plan's own three-test survival file) were
  launched `run_in_background: true`, redirected to a log file outside the repository, and polled via
  bounded `until`-style wait loops reading pytest's own summary line -- never a piped command's exit
  code -- per this repository's standing orchestrator guidance. One polling call itself exceeded its
  600s foreground timeout and was moved to background by the harness; the underlying pytest process
  was unaffected and its summary line was read from the log file once complete.
- None beyond the two items above; no auto-fix deviations occurred.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- All four close-measurement sections (SS A-D) exist in `19-CLOSE-MEASUREMENTS.md`, each with its
  own re-derivable third verify already run and recorded as passing.
- **Open, visible finding for `19-09` and later readers (not this plan's to resolve):** the
  `VOLATILE_FIELD_POINTERS` allowlist does not currently cover
  `reconciliation_evidence/counter_evidence/*/commands/*/command`, so any future close-time
  regeneration comparison will keep surfacing the `MERGES`/`PUSHES` narration-string drift as a
  "differing pointer" unless that allowlist is deliberately widened in a later plan -- named here,
  not acted on, since widening it is outside this plan's file list.
- **Open, visible finding, logged to `.planning/WINDOWS.md`:** the raw v2.1-minus-live node-ID
  missing set is 1 (not empty), fully explained as a parametrize-value artifact of the extraction
  scratch directory's own path, with the underlying function's survival independently confirmed by
  the `ast`-level check. No later plan needs to fix this -- it is inherent to comparing raw
  collect-only node-ID strings across two different filesystem roots -- but it is recorded rather
  than silently narrated as satisfied.
- No `state.*` helper, `roadmap.*` mutator, `requirements.mark-complete`, or `phase.complete` was
  called; `.planning/STATE.md`, `.planning/ROADMAP.md`, and `.planning/REQUIREMENTS.md` were not
  touched by this plan, per this execution's explicit instruction -- the orchestrator owns those
  writes at phase close. No piped pytest judgement was used to determine pass/fail. No full-suite run
  was performed (that belongs to plan `19-09` alone). No `git checkout`, `worktree add`, `stash`, or
  `reset` was used at any point; the only route to `v2.1`'s historical tests was `git archive` into a
  `mktemp -d` scratch directory outside the repository, confirmed to have left no new untracked path
  in the repository beyond pre-existing `.pytest-temp-19/` subdirectories. No checkpoint was
  presented, ruled on, or auto-approved. No python process and no pytest run was left in flight at
  the end of this plan's execution.

## Self-Check: PASSED

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-V2_1-NODE-IDS.txt` FOUND
- `tests/test_demo0_suite_baseline_survival.py` FOUND
- `generated/demo/demo_0_summary.json` FOUND
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` FOUND
- Commit `8d6d4aa104` FOUND in `git log --oneline --all`
- Commit `cb1f0e641a` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD~1` (Task 1) lists exactly the three declared files, no
  deletions; `git show --name-status --format= HEAD` (Task 2) lists exactly the three declared
  files, no deletions
- `git status --porcelain --untracked-files=no` after both commits differs from the pre-plan
  snapshot only by the paths each task committed -- confirmed by diff, both times empty
- CR bytes confirmed 0 in every file this plan wrote or modified:
  `19-CLOSE-MEASUREMENTS.md`, `19-V2_1-NODE-IDS.txt`, `tests/test_demo0_suite_baseline_survival.py`
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_suite_baseline_survival.py --basetemp=.pytest-temp-19`
  -- 3 passed
- Full DEMO-0 regression after Task 2:
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19`
  -- **1085 passed in 618.94s (0:10:18)**, no failed, no error
- `./.venv/Scripts/python.exe -m ruff check tests/test_demo0_suite_baseline_survival.py` -- all
  checks passed
- `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp-19`
  -- 8 passed
- No python process running and no pytest run in flight at completion (`Get-Process python`
  returned empty)

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-14*
