---
phase: 28-w1-diagnosis-blocking-ruling
plan: 01
subsystem: testing
tags: [pytest, ast, applicability-resolver, ems, diagnosis, fixture-only]

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: demo1a_applicability_resolution (applicability_refusal, _document_refusal,
      _entry_refusal, resolve_control_applicability, CONFIRMED_EMS_PIN)
  - phase: 23-supported-control-profile-its-approval-gate
    provides: demo1a_profile_approval_gate (load_approved_profile,
      outcome_when_authority_absent), demo1a_profile_conditions (ems_authority_request_rows),
      the approved 21-control profile and the EMS authority request register
provides:
  - "tests/test_demo1a_w1_diagnosis.py: 9 named tests proving the 21-control reach, the
    per-step refusal chain, chain-position numbering by AST, both D28-02 counterfactual legs,
    and the D28-05 Path B counterfactual, all against the real EMS pin"
  - "tests/test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row
    proving D28-04's register-coverage claim"
affects: [28-w1-diagnosis-blocking-ruling (28-02..28-06), 29-live-read-only-transport,
  31-go-no-go-checkpoint, 32-demo-1-acceptance-certification]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "In-memory counterfactual leg (T-22-23 shape): copy.deepcopy the admitted document, mutate
      the copy's entry, call the pure applicability_refusal directly -- never
      resolve_control_applicability/resolve_every_control on a mutated document (both always
      read git)."
    - "AST return-order assertion (_return_names helper) to pin chain-position numbering to a
      named code, never a bare position number (CLAUDE.md: cite the test, not a paraphrase)."

key-files:
  created: [tests/test_demo1a_w1_diagnosis.py]
  modified: [tests/test_demo1a_profile_records.py]

key-decisions:
  - "Task 1's and Task 2's files were committed together in one commit (29f47a91e6), per the
    plan's own Task 2 action text and acceptance criteria ('git show --name-status lists exactly
    A tests/test_demo1a_w1_diagnosis.py and M tests/test_demo1a_profile_records.py'), overriding
    the generic 'commit each task atomically' default."

patterns-established:
  - "ems_head_observation(): a non-test helper reading local ../ems HEAD, defined but never
    called by any test in this file (HEAD moves); reserved for 28-04's diagnosis record to call."

requirements-completed: [DIAG-01, DIAG-02]

# Metrics
duration: ~40min (approximate; PLAN_START_TIME was not captured at session start)
completed: 2026-09-27
---

# Phase 28 Plan 01: W1 Diagnosis Tests (Reach, Chain, Legs, Path B, Register Coverage) Summary

**9 fixture-only tests proving all 21 approved controls refuse `EMS_NOT_APPLICABLE_RULE_ABSENT` at
position 4 of the real EMS pin, falling back to `UNSUPPORTED`, plus a register-coverage test
proving DIAG-02's "no new EMS request needed" claim -- no `src/` code changed.**

## Performance

- **Duration:** ~40 min (approximate)
- **Tasks:** 2 completed
- **Files modified:** 2 (1 created, 1 modified)

## Accomplishments

- `tests/test_demo1a_w1_diagnosis.py` (new, 9 tests, all green against the real `../ems` pin
  `62a8955dc28d9458cd1167fad314926e057c31fc`):
  1. `test_reach_the_diagnosed_control_set_is_the_approved_profile` -- the approved profile's 21
     control ids, in order, equal the pinned `DIAGNOSED_CONTROL_IDS` tuple.
  2. `test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported` -- all
     21 resolve to `EMS_NOT_APPLICABLE_RULE_ABSENT` / `APPLICABILITY_UNRESOLVED` /
     `UNSUPPORTED`; derived per-state counts equal `{AUTHORITY_GAP: 0, FAIL: 0,
     HUMAN_REVIEW_REQUIRED: 0, NOT_APPLICABLE: 0, PASS: 0, UNSUPPORTED: 21}`.
  3. `test_reach_every_step_of_the_chain_for_each_control` -- `_document_refusal` is `None`; each
     entry appears exactly once; `_entry_refusal` equals `applicability_refusal`'s answer.
  4. `test_reach_position_numbering_indexes_the_entry_refusal_walk` -- AST return order of
     `_entry_refusal`, `applicability_refusal` and `_document_refusal` matches the pinned tuples;
     position 4 names `EMS_NOT_APPLICABLE_RULE_ABSENT`, position 3 names
     `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`.
  5. `test_legs_one_all_eight_facts_known_still_refuses_at_position_four` -- Leg 1 (D28-02): all
     eight classification facts `KNOWN_TRUE` still refuses at position 4 for all 21 (Path C alone
     moves nothing).
  6. `test_legs_two_an_in_memory_hayes_hypothetical_rule_moves_past_position_four` -- Leg 2
     (D28-02): an in-memory Hayes-hypothetical rule/authority pair moves EMS-CTRL-009 past
     position 4 once a matching fact is supplied.
  7. `test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin` -- every pinned entry's
     `not_applicable_rule` is `None`; `RECOGNISED_NOT_APPLICABLE_RULE_KIND` is the Hayes
     hypothetical shape, never EMS data.
  8. `test_legs_leave_the_admitted_document_unmutated` -- the admitted document's
     `contracts.document_sha256` is unchanged after both legs and Path B run (all on deep copies)
     and equals a fresh re-read's.
  9. `test_path_b_a_republished_default_refuses_at_position_three` -- D28-05: mutating
     `default_applicability_result` directly refuses `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`
     at position 3; the pin's `not_applicable_semantics.requires_explicit_controlled_rule` is
     `True`.
  - `ems_head_observation()` (D28-03 helper): reads local `../ems` HEAD, the authority file there,
    and reports `head_differs_from_pin` and any non-null `not_applicable_rule` control ids.
    Defined, never called by any test in this file (a later diagnosis-record plan is the caller).
- `tests/test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row`
  (new, D28-04): the 21 profiled control ids are a proper subset of the `EMSREQ-APPLIC-RULES`
  rows; `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` is byte-unchanged
  (`git diff --quiet` exits 0).

## Task Commits

Both tasks landed in one commit, per the plan's own Task 2 instruction and acceptance criteria:

1. **Task 1: The W1 diagnosis test file** + **Task 2: Register-coverage test and wave sampling** -
   `29f47a91e6` (test) - `tests/test_demo1a_w1_diagnosis.py` (created, 9 tests),
   `tests/test_demo1a_profile_records.py` (1 new test added)

**Plan metadata:** this SUMMARY's own commit (see Self-Check below).

_Note: this plan carries `tdd="true"` on both tasks, but neither task changes any `src/` file --
every function under test already shipped in Phases 22-23 and this session's runs confirmed it
already behaves as the plan predicts. There is no separate RED-then-GREEN split to commit: the
tests were written directly against the already-correct, unmodified resolver and passed on first
run (`9 passed`, `4 passed` for the register test wave). This is a disclosed departure from the
literal RED/GREEN/REFACTOR commit sequence, consistent with 28-RESEARCH.md's own finding ("no new
`src/hayes_verify/*.py` module is structurally required... this phase's job is to write tests that
assert it... not to build anything new")._

## Files Created/Modified

- `tests/test_demo1a_w1_diagnosis.py` - new fixture-only diagnosis test file (9 tests + 1
  non-test helper `ems_head_observation`), 380 lines
- `tests/test_demo1a_profile_records.py` - one new test
  (`test_every_profiled_control_has_an_applic_rules_request_row`) and one new module constant
  (`APPROVED_PROFILE_PATH`), +13 lines, 0 deleted

## Decisions Made

- **Combined-commit override.** The plan's Task 2 action explicitly instructs "Commit Task 1's
  and Task 2's files in one commit with explicit paths (H8)," and Task 2's acceptance criteria
  hard-codes `git show --name-status --format= HEAD` listing exactly both files. I had initially
  committed Task 1's file alone (following the generic "commit each task atomically" default);
  once I reached Task 2's explicit instruction I corrected this with `git commit --amend` (adding
  Task 2's file to the same commit) rather than leaving two separate commits. `--amend` is not
  among CLAUDE.md's forbidden verbs (`git clean`/`reset`/`stash`/`checkout --`/`restore`); it
  creates a new commit object without discarding any working-tree state, and the amended commit's
  `git show --name-status` now matches the plan's acceptance criteria exactly (`A
  tests/test_demo1a_w1_diagnosis.py`, `M tests/test_demo1a_profile_records.py`, 0 deleted lines
  in the modified file). Porcelain count returned to the baseline 265 after the amend.
- **Leg 2's authority shape.** Used the exact literal dict the plan's action text specifies
  (`{"authority_kind": RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND, "authority_ref":
  "HAYES_HYPOTHETICAL_LEG2_PROBE"}`), confirmed by reading `_authority_keys_recognised` /
  `_authority_kind_recognised` / `_authority_ref_recognised` in
  `src/hayes_verify/demo1a_applicability_resolution.py` before writing the test: this shape is
  recognised on the first attempt (`_RECOGNISED_AUTHORITY_KEYS == {"authority_kind",
  "authority_ref"}`), so the plan's fallback instruction ("If the authority dict shape is refused,
  read `_not_applicable_authority_recognised` and use its one recognised shape") was not needed.
- **Two ruff fixes applied inline while writing the file** (Rule 1 -- bug, trivial): `TRY004`
  (raise `TypeError`, not `RuntimeError`, for a non-mapping document in `_admitted_document`) and
  two `E501` line-length wraps in docstrings. No behavior change; `ruff check` now prints `All
  checks passed!` for both files.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_admitted_document`'s type-check raised the wrong exception class**
- **Found during:** Task 1, while running `ruff check` per the acceptance criteria
- **Issue:** `raise RuntimeError(...)` for a non-mapping document trips `TRY004` (ruff: prefer
  `TypeError` for an invalid-type condition)
- **Fix:** Changed to `raise TypeError(...)`, same message
- **Files modified:** `tests/test_demo1a_w1_diagnosis.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/test_demo1a_w1_diagnosis.py`
  prints `All checks passed!`; full file re-run afterward still `9 passed`
- **Committed in:** `29f47a91e6` (combined commit)

**2. [Commit-structure correction, not a Rule 1-3 code fix] Task 1's file was committed alone,
then amended to match the plan's explicit combined-commit instruction**
- **Found during:** starting Task 2's action text ("Commit Task 1's and Task 2's files in one
  commit")
- **Issue:** the generic default of committing each task atomically produced a first commit
  (`4fe3502574`) containing only `tests/test_demo1a_w1_diagnosis.py`, which would have left Task
  2's acceptance criterion (`git show --name-status` listing both files at `HEAD`) unmet
- **Fix:** staged Task 2's file and ran `git commit --amend` to fold both files into one commit
- **Files modified:** none beyond the two already-planned files; only the commit structure changed
- **Verification:** `git show --name-status --format= HEAD` now reads exactly `M
  tests/test_demo1a_profile_records.py` / `A tests/test_demo1a_w1_diagnosis.py`; `git show
  --numstat --format= HEAD -- tests/test_demo1a_profile_records.py` shows `0` deleted lines;
  `git status --porcelain | wc -l` returned to the pre-task baseline `265`
- **Committed in:** `29f47a91e6` (the amended commit itself)

---

**Total deviations:** 2 (1 trivial lint auto-fix, 1 commit-structure correction to match the
plan's own explicit instruction). No scope creep; no `src/` file touched.

## Issues Encountered

None beyond the two items above. Every pytest run in this session (full file 9 passed twice,
`-k reach` 4, `-k legs` 4, `-k path_b` 1, register-test wave 4, phase-governance 8, profile
boundaries 23, line-length regression 8) was backgrounded per H6 and read from its own log's final
summary line, never judged from a piped exit code. No two pytest processes ran concurrently (H5).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- DIAG-01 and DIAG-02 are now backed by named, re-runnable tests at the confirmed EMS pin, ready
  for 28-04's written diagnosis record to cite directly (per-control reach, chain-position
  numbering, both legs, Path B, register coverage).
- `ems_head_observation()` is available for 28-04's dated HEAD-note observation; no test in this
  plan calls it, by design (D28-03: HEAD moves, so it is a recorded observation, not a test
  assertion).
- No blockers. `src/hayes_verify/demo1a_applicability_resolution.py` and
  `demo1a_profile_approval_gate.py` remain unedited, exactly as the research recommended.

---
*Phase: 28-w1-diagnosis-blocking-ruling*
*Completed: 2026-09-27*

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_w1_diagnosis.py`
- FOUND: `tests/test_demo1a_profile_records.py`
- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/28-01-SUMMARY.md`
- FOUND: commit `29f47a91e6` (combined Task 1 + Task 2 test commit)
- FOUND: commit `ce4d1d4f73` (this summary's own commit, prior to this amend)
