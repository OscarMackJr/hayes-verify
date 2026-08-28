---
phase: 01-github-app-launcher
plan: 06
subsystem: testing
tags: [phase-gate, preservation-attestation, human-code-inspection, roadmap-criterion-4]

# Dependency graph
requires:
  - phase: 01-github-app-launcher
    provides: "All five prior plans (01-01..01-05): purity substrate, envelope schema, launcher module, behavioural suite, structural purity/secret-canary assertions"
provides:
  - "The phase gate record: interpreter binding, suite result, scoped lint result, the out-of-scope pre-existing F401 finding, and the preservation attestation with its numeric baseline"
  - "The human half of ROADMAP Phase 1 success criterion 4 — verbatim code-inspection ruling, including the explicit D-10 governance ratification Phase 6's implementation review will cite"
affects: [phase-6-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Preservation attestation compared byte-for-byte against a pre-phase-recorded numstat baseline, not against an unwritten memory"
    - "Execution-mode precondition (workflow.use_worktrees == false) asserted before the preservation comparison, since the comparison only has meaning on the main working tree"

key-files:
  created:
    - .planning/phases/01-github-app-launcher/01-06-SUMMARY.md
  modified: []

key-decisions:
  - "D-10 governance ratification: the human explicitly approved the launcher's permission check as intentionally stricter than LAUNCH-03's literal wording (refusing over-grant, level escalation, and unrecognized permission keys in addition to shortfall), ruling verbatim: \"Approve as intentional — ratify the stricter-than-LAUNCH-03 behavior under D-10. Phase 6's implementation review will cite this ruling.\""

requirements-completed: [LAUNCH-01, LAUNCH-02, LAUNCH-03, LAUNCH-04, LAUNCH-05, LAUNCH-06]

# Metrics
duration: 10min
completed: 2026-08-28
---

# Phase 01 Plan 06: Phase Gate — Sweep, Preservation Attestation, and Human Code Inspection Summary

**Closes Phase 1: automated gate (interpreter binding, 123-test suite, scoped lint, config-drift and preservation attestation) independently re-run green, paired with the human's explicit code-inspection approval and a verbatim D-10 governance ratification for Phase 6 to cite.**

## Performance

- **Duration:** ~10 min (continuation agent; Task 1 gates originally run by the prior executor, independently re-verified here before Task 2 was closed)
- **Completed:** 2026-08-28
- **Tasks:** 2 completed
- **Files modified:** 0 source files (plan declares `files_modified: []`; the only artifact is this SUMMARY)

## Accomplishments

### Task 1: Phase gate sweep

All six gate outcomes (0 through 5), independently re-run by this continuation agent — not assumed from the prior executor's report:

0. **Interpreter binding.** `./.venv/Scripts/python.exe -c "...find_spec('hayes_verify').origin..."` → resolves to
   `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, exit 0, prefixed under the repository root.
   Bare `python` was not used (it resolves `hayes_verify` into a sibling worktree and cannot even collect the suite).
1. **Full suite, offline.** `./.venv/Scripts/python.exe -m pytest -q` → **123 passed**, 0 failed, 0 errors.
2. **Scoped lint.** `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_github_app_launcher.py tests/test_aa4_*.py tests/fixtures/aa4_purity/` → **All checks passed.**
3. **Configuration drift.** `git diff --quiet -- pyproject.toml .github/workflows/ci.yml .github/workflows/validate.yml` → exit 0 (byte-unchanged).
4. **Preservation attestation, against the recorded baseline.**
   - Execution-mode precondition: `.planning/config.json` → `workflow.use_worktrees` = `False`. Confirmed before comparing anything.
   - `git status --short` → exactly **7 modified** tracked paths outside `.planning/`, **248 untracked** paths.
   - `git diff --numstat` over the seven protected paths reproduced the `<preservation_baseline>` table byte-identically:

     ```
     5    5   examples/pilot_request.json
     2    28  generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json
     3    73  generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json
     5    7   generated/wave2d/evaluator-expansion/priority2_remaining_summary.json
     1    1   scripts/Build-Wave2DPriority2RemainingBacklog.ps1
     11   4   scripts/Protect-HayesVerifyDefaultBranch.ps1
     21   13  scripts/build_priority2_remaining_backlog.py
     ```

   - No `git clean`, `git reset`, `git stash`, or `git checkout --` was run at any point in this plan or its continuation.
5. **Phase-boundary attestation.** No live run, live evidence acquisition, result persistence, assessment, GitHub App use against Bluto, workflow dispatch, push, merge, or binding activation occurred anywhere in the phase. Authorization ledger unchanged: AA4 executions `0`, `AA4-BLUTO-ONE-RUN-002` expired and unused.

**Pre-existing, out-of-scope finding (not a regression):** `./.venv/Scripts/python.exe -m ruff check tests/test_repository_filesystem_registry_promotion.py` still reports exactly one `F401 pathlib.Path imported but unused` at line 2, column 21. `git diff --quiet -- tests/test_repository_filesystem_registry_promotion.py` exits 0 — the file is untouched. This finding pre-dates the phase and is documented here so Phase 5's criterion 4 ("`ruff check` passes clean on all four modules and their test suites") is correctly read as scoped to each phase's own files, not repo-wide.

**Thirteen new phase files** (verified present by name, no `conftest.py`/`__init__.py` added under `tests/`):

- `src/hayes_verify/aa4_github_app_launcher.py`
- `schemas/aa4_governed_result.schema.json`
- `tests/test_aa4_github_app_launcher.py`
- `tests/test_aa4_governed_result_schema.py`
- `tests/test_aa4_launcher_purity.py`
- `tests/fixtures/aa4_purity/clean_control.py`
- `tests/fixtures/aa4_purity/violator_aliased_from_import.py`
- `tests/fixtures/aa4_purity/violator_dynamic_import.py`
- `tests/fixtures/aa4_purity/violator_file_write.py`
- `tests/fixtures/aa4_purity/violator_function_local_subprocess.py`
- `tests/fixtures/aa4_purity/violator_logging.py`
- `tests/fixtures/aa4_purity/violator_toplevel_network.py`
- `tests/fixtures/aa4_purity/violator_transitive_first_party.py`

**Six decisions recorded for Phase 6's implementation review to cite:**

1. D-10's exact-contract permission strictness — an intentional widening of an existing refusal (over-grant, level escalation, and unrecognized keys refused alongside shortfall), not scope drift. **See the verbatim human ruling in Task 2 below.**
2. D-16's reason-vocabulary refinement, settled in plan `01-03`.
3. D-20's test-file header reinterpretation, settled in plan `01-01`: the `from __future__ import annotations` rule read as a `src/` rule, with fixtures carrying the header and the three new flat test files omitting it.
4. The frozen `primary_reason` precedence and its "could not verify outranks verified-and-failed" rule.
5. The dict-only provenance seam.
6. The registry-identity reading of `repositories`, whose only executable proof is plan `01-04`'s `["OscarMackJr/bluto"]` scope-refusal case.

### Task 2: Human code inspection of the launcher (ROADMAP success criterion 4)

The developer read `src/hayes_verify/aa4_github_app_launcher.py` end to end and ruled on all eight inspection points named in the plan's `<how-to-verify>`:

1. Imports — exactly two lines (`from __future__ import annotations`, `from typing import Final, Protocol`); no network/subprocess/logging/os/pathlib/etc.
2. No network call site — no URL literal, no `api.github.com`, no `/access_tokens` pattern.
3. No token issuance — no JWT construction, no signing, no key-bytes/secret-path holding variable.
4. No fallback on credential failure — every provisioning failure returns a named `BLOCKED` record.
5. No `raise` on a governance condition — every path returns a dict.
6. No mutable module state — all module-level names are `Final`.
7. No Phase-2 material — `OscarMackJr/bluto`, the target SHA, and `CONTROLLED_NON_PRODUCTION` appear nowhere in the launcher module itself (the slug's single, intentional appearance is in `tests/test_aa4_github_app_launcher.py`'s scope-refusal parameter list, where it exists to be refused).

**Ruling: APPROVED** on all eight points.

**Verbatim ruling on inspection point 8** (D-10's widened permission refusal — the sole governance judgment among the eight points, distinct from the mechanically re-verifiable points 1–7):

> "Approve as intentional — ratify the stricter-than-LAUNCH-03 behavior under D-10. Phase 6's implementation review will cite this ruling."

This is recorded here verbatim, as instructed, so it stands as the authority Phase 6's implementation review can cite for the launcher's deliberate over-strictness at `_check_permissions` (line 250): the module refuses not only permission shortfall (what LAUNCH-03 literally requires) but also over-grant, level escalation, and unrecognized permission keys.

**Context on how the ruling was informed:** before presenting the checkpoint, the orchestrator independently re-verified inspection points 1–7 mechanically — imports confirmed at exactly lines 21 and 23; no network/token vocabulary found outside docstring prose; no `raise` statements (the three grep hits are a docstring line and two reason-description string literals); every module-level constant confirmed `Final`; no Phase-2 material found. Point 8 was presented to the human as the sole point requiring a governance ruling rather than a mechanical check, with the `_check_permissions` code at line 250 surfaced verbatim for review.

## Task Commits

Both tasks are verification-only (`files_modified: []` at the plan level). No per-task source commits were required:

1. **Task 1: Phase gate sweep** — no commit required (pure verification against already-committed state; zero files changed).
2. **Task 2: Human code inspection** — no source-file commit required (zero files changed); the verbatim ruling is recorded in this SUMMARY, committed as the plan's sole artifact commit.

## Files Created/Modified

- `.planning/phases/01-github-app-launcher/01-06-SUMMARY.md` — this file, the plan's sole artifact per its own frontmatter (`files_modified: []`)

## Decisions Made

- D-10 ratified by explicit human ruling (see verbatim quote above) as an intentional widening of an existing refusal, not scope drift — authoritative for Phase 6's implementation review.

## Deviations from Plan

None — plan executed exactly as written. Task 1's gates were re-run independently by this continuation agent (not merely re-cited from the prior executor's report) and reproduced identical results in every dimension: interpreter origin, suite pass count (123), scoped-lint clean result, config-drift absence, the seven-row numstat table, the 7/248 preservation counts, the pre-existing `F401` finding, and the thirteen-file enumeration.

## Issues Encountered

None. The plan's Task 2 checkpoint was a blocking human-verify gate by design (`gate="blocking"`, not auto-approvable); it was correctly held open across executor sessions until the human's response arrived, then closed with the verbatim ruling recorded per the plan's explicit acceptance criteria.

## User Setup Required

None — no external service configuration required.

## Prior-Plan Deviations Carried Forward

For completeness, the deviations auto-fixed across plans `01-01` through `01-05` (each already committed and documented in its own SUMMARY) are restated here since this plan is the phase's closing record:

- **01-01:** Fixture module header/comment ordering corrected to satisfy ruff `I001` — `from __future__ import annotations` / blank / `# comment` / import block with no blank line between comment and import (the only ordering ruff 0.16.3 accepts without a conflicting auto-fix).
- **01-02:** The synthetic stray-token negative control's placeholder value was replaced from a `ghs_`-prefixed literal to the neutral literal `"STRAY-TOKEN-SHOULD-NOT-BE-HERE"`, after the plan's own credential-material sweep correctly flagged the original as credential-shaped even though it carried no real secret entropy.
- **01-03:** One ruff `RUF019` (unnecessary key check before dict access) fixed manually in `_check_permissions`, replacing a redundant `code in classified` guard with `classified.get(code)` — identical semantics, one fewer dict lookup.
- **01-04:** Detail-field assertions written against the module's real field names (`shortfall`/`over_grant`/`level_escalated`/`unrecognized`) rather than the plan's literal `"LAUNCH_PERMISSION_SHORTFALL"`-as-key wording, since the already-shipped `01-03` module (outside `01-04`'s file scope) names `detail["permissions"]` fields after the deviation class, not the reason-code constant.
- **01-05:** `test_no_key_material_in_repository` excludes its own file path (`_THIS_FILE_ENTRY`) from the byte-content key-material scan only — it still participates fully in the existence and fixture-directory set-equality checks. This was necessary because the file's own detector-pattern constants and its mandated synthetic PEM-header non-vacuity control both necessarily contain literal matches for its own sweep patterns, which would otherwise make the test permanently self-failing regardless of any real leak.

## Next Phase Readiness

- Phase 1 (GitHub App Launcher) is complete. All six ROADMAP success criteria are satisfied:
  1. Fixture-driven proof of client construction binding to App `4738698` / installation `157004879` with no private-key bytes anywhere — `01-03`/`01-04`.
  2. Fixture proof credential resolution goes only through the mocked secure-edit helper path with no logging/echoing/persisting — `01-03`/`01-04`/`01-05`.
  3. Fixture proof of governed `BLOCKED` on permission/scope shortfall — `01-04`.
  4. **Code inspection and fixture test together confirm zero network calls/token issuance** — the fixture half (`test_launcher_import_closure_is_allowlisted`) from `01-01`/`01-05`, the human half from this plan's Task 2, including the ratified D-10 ruling.
  5. Fixture proof of governed `BLOCKED` on credential provisioning failure (including simulated DPAPI `0x8009000B`) — `01-03`/`01-04`.
- The D-10 ratification recorded verbatim above is the authority Phase 6's implementation review should cite for the launcher's deliberate over-strictness in `_check_permissions`.
- No live run, live evidence, result persistence, assessment, GitHub App use, workflow dispatch, push, merge, or binding activation occurred at any point in the phase. `AA4-BLUTO-ONE-RUN-002` remains expired and unused; AA4 execution count remains `0`.
- Phase 2 (CTRL-039 Live Runtime & Frozen Binding) has no dependency on Phase 1 and may begin independently.

---
*Phase: 01-github-app-launcher*
*Completed: 2026-08-28*

## Self-Check: PASSED

All gate figures in this SUMMARY were independently re-measured by this continuation agent (not copied from the prior executor's report): interpreter origin, `use_worktrees` value, full-suite pass count (123), scoped-lint result, config-drift absence, the seven-row numstat table, the 7/248 preservation counts, the pre-existing `F401` finding and its file's unchanged status, the thirteen-file enumeration, and the absence of `conftest.py`/`__init__.py` under `tests/`. All figures matched the prior executor's reported results exactly.
