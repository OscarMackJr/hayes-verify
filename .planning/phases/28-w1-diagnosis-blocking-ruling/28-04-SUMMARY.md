---
phase: 28-w1-diagnosis-blocking-ruling
plan: 04
subsystem: testing
tags: [written-record, citation-honesty, demo1b, ems, diagnosis, fixture-only]

# Dependency graph
requires:
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-01: tests/test_demo1a_w1_diagnosis.py (9 tests + ems_head_observation),
      tests/test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row"
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-02: docs/demo1b/DEMO_1B_W1_PREDICTION.json and .md, committed alone at
      bb3c009e3a385d1e6a369ffb99964934f5a84704"
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-03: tests/test_demo1a_phase28_governance.py (31 tests: no-write sweep,
      prediction pins, commit-order walker)"
provides:
  - "docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md: the written W1 diagnosis record (DIAG-01, DIAG-02) --
    chain-position numbering, per-control refusal chain, both D28-02 counterfactual legs, the
    D28-05 Path B correction, the D28-04 register-coverage statement, run-level reading, the
    no-write proof, the prediction/commit-order summary, and the dated D28-03 local EMS HEAD note"
  - "tests/test_demo1a_phase28_governance.py: 6 new tests (37 total) proving every citation in
    the diagnosis record resolves to a real test, every required citation/statement is present,
    and the exit-code-without-NO_CONTROL_RESOLVED rule holds for the record and the prediction
    prose"
affects: [28-w1-diagnosis-blocking-ruling (28-05, 28-06), 29-live-read-only-transport,
  31-go-no-go-checkpoint, 32-demo-1-acceptance-certification]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Citation-honesty enforcement (T-28-25/26/27): a written record's claims are checked by a
      test that parses every `tests/<file>.py::<name>` citation with `re.findall`, then confirms
      by `ast.parse` that the named file exists and carries a top-level `FunctionDef` of that
      name -- CLAUDE.md's 'name what enforces it' rule applied to prose itself, not just to code."
    - "Paragraph-level exit-code rule: split LF-normalised text on blank lines, flag any paragraph
      matching `(?i)exit[ _]code` that lacks `NO_CONTROL_RESOLVED`, so the Pitfall-2 discipline
      (exit_code 0 is not evidence anything resolved) is enforced sentence-by-sentence, not just
      once at the top of the record."

key-files:
  created: [docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md]
  modified: [tests/test_demo1a_phase28_governance.py]

key-decisions:
  - "Both tasks' files were committed together in one commit (4760543a58), per the plan's own
    Task 2 action text ('Commit the record and this file together with explicit paths (H8)') and
    acceptance criteria (`git show --name-status` lists exactly the two files) -- Task 1 itself
    explicitly defers the commit to Task 2 ('Do not commit in this task; Task 2 commits the
    record with its tests')."
  - "Three citation strings in DIAGNOSIS_RECORD_REQUIRED_CITATIONS were wrapped in parenthesized
    two-line string concatenation to satisfy both ruff's ISC004 (parenthesize implicit
    concatenation in a collection) and the project's own line-length regression gate
    (tests/test_lint_line_length_regression.py), which pins the exact single-unsplittable-token
    carve-out set by identity, not merely by count -- three long citation-string literals that
    ruff alone did not flag would have silently drifted that pinned set had they landed unwrapped."

patterns-established:
  - "citation_problems(text) / exit_code_paragraph_problems(text): pure text-auditing helpers,
    reusable by any later Phase 28-30 written record that needs the same citation-honesty or
    exit-code discipline (the checkpoint packet and go/no-go packet are the next candidates)."

requirements-completed: [DIAG-01, DIAG-02]

# Metrics
duration: ~1h (approximate; PLAN_START_TIME was not captured at session start)
completed: 2026-09-27
---

# Phase 28 Plan 04: W1 Diagnosis Record and Its Honesty Tests Summary

**The written W1 diagnosis record (`docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`) citing 17 named tests for
every claim, plus 6 new tests (37 total in `tests/test_demo1a_phase28_governance.py`) proving every
citation resolves to a real test, every required citation/statement is present, and the exit-code
rule holds for the record and the prediction prose -- no `src/` file touched.**

## Performance

- **Duration:** ~1h (approximate)
- **Tasks:** 2 completed
- **Files modified:** 2 (1 created, 1 modified)

## Accomplishments

- `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` (new) -- the fixture-only W1 diagnosis record, with every
  required section in order:
  - `## Chain-position numbering` -- defined once: position N is the Nth of `_entry_refusal`'s
    nine sequential checks, counted after `_document_refusal` and the entry-presence check; the
    nine-row position/predicate/code table, citing
    `test_reach_position_numbering_indexes_the_entry_refusal_walk`.
  - `## The refusal chain, per control` -- the chain (`resolve_control_applicability` ->
    `_document_refusal` -> `applicability_refusal` -> `_entry_refusal` position 4
    `EMS_NOT_APPLICABLE_RULE_ABSENT` -> `outcome_when_authority_absent` -> `UNSUPPORTED`) plus a
    21-row per-control table, one row per profiled control id, all identical (same check, code,
    position 4, fallback UNSUPPORTED) -- no divergence from 28-RESEARCH.md's measurement found.
  - `## Counterfactual legs` -- Leg 1 (all eight facts known, still refuses at position 4, Path C
    moves nothing) and Leg 2 (an in-memory `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1` rule moves
    EMS-CTRL-009 past position 4), with the verbatim sentence "This rule is a Hayes hypothetical,
    never EMS data."
  - `## Candidate paths` -- the A/B/C/D table, correcting `.planning/research/v4.1/ARCHITECTURE.md`
    Part 1's Path B framing (refused at position 3 under
    `not_applicable_semantics.requires_explicit_controlled_rule`, "not requested of EMS") without
    editing that file.
  - `## EMS authority request register` -- "Phase 28 files no new or changed request," with the
    21/21 `EMSREQ-APPLIC-RULES` coverage reason.
  - `## Run-level reading` -- `per_state_counts` (UNSUPPORTED 21), `run_status:
    NO_CONTROL_RESOLVED` and `exit_code: 0` stated together, "A green pipeline is not acceptance."
  - `## Nothing writes to the EMS repository` -- citing the D28-06 no-write sweep tests.
  - `## Pre-registered prediction and commit order` -- naming the prediction's sha256, commit SHA
    and `TRANSPORT_LIVE_PATH_PATTERNS`.
  - `## Local EMS HEAD note (D28-03)` -- the dated (2026-09-27), verbatim printed observation dict
    (`ems_head_observation()`, measured this session): local `../ems` HEAD equals the confirmed
    pin (`head_differs_from_pin: False`), and `non_null_rule_control_ids: []` -- no profiled
    control carries a non-null `not_applicable_rule` there either. Labelled "an observation, not a
    test assertion."
  - `## Not answered here` -- routes the per-control-pass-criterion question to DIAG-04's
    checkpoint and the "started" question to Phase 31, per 28-RESEARCH.md § Open Questions.
- `tests/test_demo1a_phase28_governance.py` (extended, 31 -> 37 tests):
  1. `test_diagnosis_record_cites_only_tests_that_exist` -- `citation_problems(record) == []`;
     17 distinct citations found (>= 17).
  2. `test_diagnosis_record_cites_every_required_test` -- all 17
     `DIAGNOSIS_RECORD_REQUIRED_CITATIONS` present verbatim.
  3. `test_diagnosis_record_citation_check_fires_on_a_missing_test` -- a synthetic record citing
     `tests/test_demo1a_w1_diagnosis.py::test_does_not_exist` yields exactly one problem naming it.
  4. `test_diagnosis_record_carries_every_required_statement` -- all 13
     `DIAGNOSIS_RECORD_REQUIRED_STATEMENTS` and all 21 approved-profile control ids appear.
  5. `test_exit_code_is_never_stated_without_run_status` -- `exit_code_paragraph_problems([])` for
     both the diagnosis record and `docs/demo1b/DEMO_1B_W1_PREDICTION.md`.
  6. `test_exit_code_rule_fires_on_a_bare_exit_code_paragraph` -- the synthetic bare-exit-code
     paragraph is reported; the paired `NO_CONTROL_RESOLVED` paragraph is not.

## Task Commits

1. **Task 1: Measure the dated EMS HEAD note and write the diagnosis record (no commit, per its
   own instruction)** -- no commit made in this task.
2. **Task 2: Record-honesty tests and the commit** -- `4760543a58` (test) --
   `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` (created), `tests/test_demo1a_phase28_governance.py`
   (6 new tests added).

**Plan metadata:** this SUMMARY's own commit (see Self-Check below; not made by this executor per
the objective -- STATE.md/ROADMAP.md/REQUIREMENTS.md and gsd-sdk state/roadmap/phase/requirements
helpers are explicitly out of scope for this plan, per plan hazard H7 and this dispatch's own
instruction).

## Verify Outputs (verbatim)

**Task 1 automated verify** (over the just-written record):
```
[] 0
```
(empty miss-list, 0 CR bytes -- exit 0)

**Task 1 acceptance -- cited files unedited:**
```
EXIT=0
```
(`git diff --quiet` over `.planning/research/v4.1/ARCHITECTURE.md`,
`docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`, `docs/demo1b/DEMO_1B_W1_PREDICTION.json`,
`docs/demo1b/DEMO_1B_W1_PREDICTION.md`)

**Task 2 targeted verify** (`-k "diagnosis_record or exit_code"`):
```
6 passed, 31 deselected in 0.83s
```

**Task 2 whole-file run** (`tests/test_demo1a_phase28_governance.py`):
```
37 passed in 81.11s (0:01:21)
```

**`ruff check tests/test_demo1a_phase28_governance.py`:**
```
All checks passed!
```

**`tests/test_lint_line_length_regression.py`:**
```
8 passed in 1.63s
```

**Post-commit acceptance:**
```
A	docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md
M	tests/test_demo1a_phase28_governance.py
```
`git show --numstat --format= HEAD -- tests/test_demo1a_phase28_governance.py`: `160  0` (0
deleted lines). `git status --porcelain | wc -l`: 267 before staging (baseline 265 + 1 new
untracked doc + 1 newly-modified tracked test file), 265 after commit -- baseline restored exactly.

**28-01's diagnosis test file, re-run after this plan's edits (sampling, not a Task 2
requirement):**
```
9 passed in 150.10s (0:02:30)
```

**Known-issue wave sample** (`tests/test_demo1a_profile_ancestry.py`, per this dispatch's
`<known_issue>` instruction, not re-investigated or fixed):
```
1 failed, 24 passed in 286.39s (0:04:46)
```
The one failure is exactly
`test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`,
with the extra-items set exactly `{'tests/test_demo1a_w1_diagnosis.py',
'tests/test_demo1a_phase28_governance.py'}` -- the identical, already-logged DI-28-03-01 finding
(28-03-SUMMARY.md), unchanged by this plan's own edits (this plan added no new
`demo1a_`-namespaced path; it only extended the second of those two already-present files).

## Files Created/Modified

- `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` -- new, 165 lines, the written W1 diagnosis record.
- `tests/test_demo1a_phase28_governance.py` -- 6 new tests + 2 new module constants
  (`DIAGNOSIS_RECORD_PATH`, `DIAGNOSIS_RECORD_REQUIRED_CITATIONS`,
  `DIAGNOSIS_RECORD_REQUIRED_STATEMENTS`) + 2 new pure helpers (`citation_problems`,
  `exit_code_paragraph_problems`), +160 lines, 0 deleted.

## Decisions Made

- **HEAD note measured once, recorded verbatim.** Ran
  `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import
  test_demo1a_w1_diagnosis as d; print(d.ems_head_observation())"` exactly as Task 1's action text
  specifies, from the repository root, never naming `../ems` in the command string. The printed
  dict (`head_differs_from_pin: False`, `non_null_rule_control_ids: []`) is transcribed verbatim
  into the record's own `## Local EMS HEAD note` section, with the date `2026-09-27` from
  `date -u +%Y-%m-%d`.
- **No `not_applicable_rule` found non-null at local HEAD.** Because `head_differs_from_pin` is
  `False` (local `../ems` HEAD equals `CONFIRMED_EMS_PIN` exactly this session), the "HEAD note can
  contradict D28-04's premise" scenario the plan's own `<context>` flags did not arise: there is no
  divergence to weigh at the transport gate item. This is a measured fact, not an inference --
  recorded exactly as observed, with no interpretation added.
- **Line-wrapping to satisfy the pinned single-token carve-out identity set, not just ruff.**
  Three citation-string literals in `DIAGNOSIS_RECORD_REQUIRED_CITATIONS` were individually
  wrapped in parenthesized two-line concatenation after `tests/test_lint_line_length_regression.py`
  (run per Task 2's own action text, after lint) failed on their arrival into the pinned
  single-unsplittable-token carve-out set (project memory: "ruff clean is not the lint contract").
  `ruff check` alone had already passed before this was caught -- the regression gate is a
  separate, stricter check this repository runs specifically because ruff-clean long string
  literals can still drift that identity-pinned set silently.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 -- blocking, lint] `ISC004` on unparenthesized implicit string concatenation inside a
tuple literal.**
- **Found during:** Task 2's first `ruff check` run, before any test was executed.
- **Issue:** eight two-line implicit string concatenations inside `DIAGNOSIS_RECORD_REQUIRED_CITATIONS`
  (used to keep each citation string under 100 columns) were not individually parenthesized, which
  ruff's `ISC004` flags as ambiguous ("did you forget a comma?").
- **Fix:** wrapped each multi-line concatenation in its own parentheses; no content change.
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/test_demo1a_phase28_governance.py`
  prints `All checks passed!`.
- **Committed in:** `4760543a58` (the only task commit; the fix landed before the first commit).

**2. [Rule 3 -- blocking, line-length regression gate] Three citation strings landed in the pinned
single-unsplittable-token carve-out set unwrapped.**
- **Found during:** running `tests/test_lint_line_length_regression.py` per Task 2's own action
  text, after `ruff check` already passed clean.
- **Issue:** `"tests/test_demo1a_w1_diagnosis.py::test_reach_the_diagnosed_control_set_is_the_approved_profile"`,
  `"...test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin"` and
  `"...test_path_b_a_republished_default_refuses_at_position_three"` were each single string
  literals over 100 columns; the regression gate's own `_SINGLE_TOKEN_CARVE_OUT_LINES` pin is an
  exact identity set, and these three arrived as new members not in that pin.
- **Fix:** wrapped each in the same two-line parenthesized-concatenation shape already used for the
  other long citations in the same tuple, bringing all three under 100 columns rather than adding
  them to the pinned carve-out (which is `src`/pre-existing-file scoped and this executor is not
  authorised to widen for a Phase-28-only reason).
- **Verification:** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
  tests/test_lint_line_length_regression.py` -> `8 passed`; `citation_problems` and the targeted
  `-k "diagnosis_record or exit_code"` selector re-run afterward, still `6 passed` (wrapping a
  string literal does not change its runtime value).
- **Committed in:** `4760543a58` (the fix landed before the first commit).

**3. [Rule 1 -- bug, line wrap] A line break inside the required verbatim sentence.**
- **Found during:** Task 1's own automated verify command, first run.
- **Issue:** "This rule is a Hayes hypothetical, never EMS data." was written across a Markdown
  line wrap (`hypothetical,\nnever EMS data.`), so the exact-substring check for
  `"This rule is a Hayes hypothetical, never EMS data."` failed -- the newline, not a space,
  separated the two halves.
- **Fix:** joined the sentence onto one unbroken line in the source Markdown (a prose line-length
  concern the plan does not pin for `.md` files, unlike `.py`).
- **Verification:** Task 1's own verify command, re-run: `[] 0`.
- **Committed in:** `4760543a58` (the fix landed before the first commit; the file was never
  committed in its first-draft form).

---

**Total deviations:** 3 (2 Rule-3 lint/regression-gate fixes, 1 Rule-1 prose-wrap bug), all trivial,
all fixed before the first and only commit. No scope creep; no `src/` file touched; no tracking
file (STATE.md/ROADMAP.md/REQUIREMENTS.md) touched, per this dispatch's explicit instruction.

## Issues Encountered

- **Background-run log buffering / guard-hook WMI lag.** Two backgrounded
  `tests/test_demo1a_profile_ancestry.py` runs (the known-issue wave sample) appeared to finish
  (log file stopped growing, `ps -W | grep -ic "py[t]est"` returned `0`) while the process was, per
  `guard.py`'s own WMI-based check, still genuinely running -- a fresh `pytest` invocation was
  correctly denied with "a pytest is already running." This is a monitoring artifact, not a test
  result: waiting longer and re-reading the same background-task output file (via the tool's own
  `Read`, not a fresh `cat`) eventually surfaced the real final summary line
  (`1 failed, 24 passed in 286.39s`). No two pytest processes ran concurrently at any point (H5
  honoured); the apparent overlap was `ps -W`/log-flush lag, confirmed by `guard.py`'s own refusal
  acting as the authoritative signal.
- Every pytest run in this session (Task 1's implicit verify via `-c` script, not pytest itself;
  Task 2 targeted `6 passed`, whole-file `37 passed`, line-length-regression `8 passed`, 28-01's
  diagnosis file re-run `9 passed`, the known-issue `test_demo1a_profile_ancestry.py`
  `1 failed, 24 passed`) was read from its own log's final summary line, never judged from a piped
  exit code. No `--basetemp` was used anywhere. No bare `python` was used anywhere (T-1-28).

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- DIAG-01 and DIAG-02 are now backed by both the 28-01/28-03 test files and a written record
  citing them by name, with the citations themselves independently verified never to cite a
  non-existent test.
- The local EMS HEAD note (`head_differs_from_pin: False`, `non_null_rule_control_ids: []`,
  measured 2026-09-27) is available verbatim for 28-05's packet to quote -- no divergence from
  D28-04's premise was found this session.
- `DI-28-03-01` (the pre-existing `tests/test_demo1a_profile_ancestry.py` failure, logged by
  28-03) remains unfixed and unchanged by this plan, exactly as 28-03-SUMMARY.md's own "Next Phase
  Readiness" anticipated -- still not blocking for 28-05 or 28-06.
- `docs/demo1b/DEMO_1B_W1_PREDICTION.json` and `.md` remain byte-unchanged since 28-02's commit
  (not touched by this plan; the pre-registered digest was only read, never recomputed).
- No blockers to 28-05. `src/hayes_verify/*.py` remains entirely untouched by this plan.
- **Tracking files not updated by this executor, per explicit instruction (plan hazard H7):**
  `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are unchanged by
  this plan's own work; the orchestrator writes those by hand after this SUMMARY is committed.

---
*Phase: 28-w1-diagnosis-blocking-ruling*
*Completed: 2026-09-27*

## Self-Check: PASSED

- FOUND: `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
- FOUND: `tests/test_demo1a_phase28_governance.py`
- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/28-04-SUMMARY.md`
- FOUND: commit `4760543a58` (Task 2's diagnosis-record + honesty-tests commit)
