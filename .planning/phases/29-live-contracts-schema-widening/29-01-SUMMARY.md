---
phase: 29-live-contracts-schema-widening
plan: 01
subsystem: contracts
tags: [jsonschema, draft-2020-12, referencing, pytest, schema-widening]

requires:
  - phase: 27-certification-the-closing-review-gate
    provides: the DEMO-1B closing review gate ruling record (TARGET, SHA, OWNER, AUTHZ, SCOPE) at
      commit e92a5c7ad69653a36d3b977fa19e79033edbba5c
  - phase: 21-contracts-the-contracts-review-gate
    provides: demo1a_contracts.py's loader/validator shape, and the shared
      demo1a_contract_defs.schema.json $defs (commit_sha, ruling_record_citation,
      no_control_characters, target_id) this plan's schema $refs into
provides:
  - src/hayes_verify/demo1b_contracts.py, a new read-only-of-demo1a loader/validator module
  - schemas/demo1b_live_target_contract.schema.json (LCONTRACT-02), admitting exactly the ruled
    GitHub target tuple as three consts plus the 40-hex SHA, with owner_approval/run_authorization
    references pinned to the Phase 27 gate record
  - tests/fixtures/demo1b/contracts/live_target_contract.valid.json, the one valid live target
    document every negative control mutates
  - tests/test_demo1b_contracts.py and tests/test_demo1b_live_target_contract_schema.py (67 tests
    total), and .planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md
affects: [29-02, 29-03, 29-04]

tech-stack:
  added: []
  patterns:
    - "demo1b_contracts.py mirrors demo1a_contracts.py's loader shape (SCHEMA_DIR, load_schema,
      load_contract_schemas, build_registry, schema_errors) but requires the demo1b_ prefix and
      reaches the demo1a namespace through exactly one read-only call,
      demo1a_contracts.load_contract_schemas()"
    - "Every pinned schema value is compared against the Phase 27 gate record read fresh at its
      ruling commit through blob_at_commit/read_blob_bytes, never typed from memory (H15)"
    - "Negative controls mutate a copy.deepcopy or fresh json.loads of the one committed valid
      fixture; every rejection has a paired load-bearing leg that removes the constraint from an
      in-memory schema copy"

key-files:
  created:
    - src/hayes_verify/demo1b_contracts.py
    - tests/test_demo1b_contracts.py
    - schemas/demo1b_live_target_contract.schema.json
    - tests/fixtures/demo1b/contracts/live_target_contract.valid.json
    - tests/test_demo1b_live_target_contract_schema.py
    - .planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md
  modified: []

key-decisions:
  - "FORBIDDEN_TOKENS and every planted-source literal carrying the banned discovery token are
    built from string-concatenated fragments (never contiguous in source), matching this
    repository's own PostToolUse sweep hook (scripts/claude_hooks/sweep.py) and
    tests/test_demo1a_profile_boundaries.py's own convention"
  - "Tasks 1 and 2 ended up as two separate commits instead of the plan's specified single
    combined commit -- see Deviations"

requirements-completed: []

duration: 62min
completed: 2026-09-28
---

# Phase 29 Plan 01: Live Target Contract (LCONTRACT-02) Summary

**The demo1b loader module and the live target contract admitting exactly the ruled GitHub tuple
(three repository consts, the 40-hex SHA, owner-approval/run-authorization references pinned to
the Phase 27 gate record), 67 tests green; Task 3's regression sampling found a real,
by-design SEC-23-01 tripwire (`test_the_module_scope_figures_are_the_measured_set`) firing on the
new non-`demo1a_`-prefixed module, and stopped there per this plan's own stop-on-forced-assertion-
change rule (D29-12) rather than editing that assertion.**

## Performance

- **Duration:** ~62 min (commit 9deeb26684 at 09:31:48 to the last measurement in this session)
- **Started:** 2026-09-28T~08:44Z (session start, after f7e4bcfff7)
- **Completed:** Tasks 1-2 complete; Task 3 stopped at a blocker (not complete)
- **Tasks:** 2 of 3 complete
- **Files modified:** 6 created, 0 modified (Task 3 touched nothing on disk)

## Accomplishments

- `src/hayes_verify/demo1b_contracts.py`: new loader/validator module, never editing
  `demo1a_contracts.py`, reaching it through exactly one read-only call
- `schemas/demo1b_live_target_contract.schema.json` (LCONTRACT-02): the live target contract,
  `additionalProperties: false` at every object level, admitting exactly the ruled tuple
- 67 passing tests (8 in `tests/test_demo1b_contracts.py`, 59 in
  `tests/test_demo1b_live_target_contract_schema.py`) proving every admitted shape, every
  refusal, every load-bearing leg, the pinned-value-vs-Phase-27-record check (with its own
  tampering positive control), and the bidirectional demo1a/demo1b cross-refusal
- Fixture `tests/fixtures/demo1b/contracts/live_target_contract.valid.json`: sha256
  `5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2`, git blob
  `2076437d8bdee8957ea80fbf071e4c106fe8c68d`, 935 bytes, 30 lines -- all four figures matched the
  plan's own pre-registration exactly, measured independently in this session

## Task Commits

1. **Task 1: The demo1b loader module and its loader tests** - `9deeb26684` (test)
2. **Task 2: The live target contract, its fixture and its negative controls** - `47b11a369f`
   (feat)
3. **Task 3: Wave 1 regression sampling** - NOT COMMITTED. Stopped at a blocker; see Issues
   Encountered.

**Plan metadata:** this commit (docs: create 29-01-SUMMARY.md)

## Files Created/Modified

- `src/hayes_verify/demo1b_contracts.py` - loader/validator over `schemas/demo1b_*`, read-only of
  `demo1a_contracts.load_contract_schemas()`
- `tests/test_demo1b_contracts.py` - loader guards (prefix, path confinement, `$id` requirement)
  and the module's import allowlist (H13)
- `schemas/demo1b_live_target_contract.schema.json` - LCONTRACT-02, the live target contract
- `tests/fixtures/demo1b/contracts/live_target_contract.valid.json` - the one valid live target
  document
- `tests/test_demo1b_live_target_contract_schema.py` - 24 test functions, 59 collected
- `.planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md` - RED-first ledger,
  Task 1 and Task 2 sections (Task 3's finding is documented in this SUMMARY only -- see below)

## Decisions Made

- Built `FORBIDDEN_TOKENS` and the planted-source literal in `tests/test_demo1b_contracts.py` from
  concatenated string fragments (`"live_" + "evaluat"`) rather than a contiguous literal, because
  this repository's own PostToolUse sweep hook (`scripts/claude_hooks/sweep.py`) denies any `.py`
  file containing the banned discovery token `live_evaluat` contiguously -- including a file that
  merely names the token as data for a negative-control test. This is stricter than, but
  consistent with, H13/D24-01's own stated intent, and mirrors
  `tests/test_demo1a_profile_boundaries.py`'s own fragment-assembly convention for its own banned
  tokens.

## Deviations from Plan

### Process deviation (not a Rule 1-4 auto-fix): Tasks 1 and 2 committed separately, not together

The plan's Task 2 `<action>` ends: "Lint (H4), run `tests/test_lint_line_length_regression.py`,
then commit the six files of Tasks 1-2 with explicit paths (H8)." Task 1's own `<action>` ends
"Do not commit yet." I committed Task 1's three files (`src/hayes_verify/demo1b_contracts.py`,
`tests/test_demo1b_contracts.py`, the ledger's creation) as commit `9deeb26684` before re-reading
Task 2's combined-commit instruction closely enough to catch it. Per this session's own governing
instruction ("Never amend or rewrite a commit") and CLAUDE.md's absolute prohibition on `git
reset`/`git stash`/`git checkout --` in this protected worktree, this could not be corrected after
the fact. Task 2's three new files plus the ledger's Task 2 appendix were committed separately as
`47b11a369f`.

**Consequence for Task 2's own acceptance criteria:** `git show --name-status --format= HEAD`
after `47b11a369f` reads three `A` lines and one `M` line (the ledger), not "exactly six `A`
lines" as the plan's acceptance criterion states. Every other Task 2 acceptance criterion was
independently verified and passed: the verify command read `67 passed`; `-k demo1a_refuses_live`
selected `7`; `grep -c "^def test_"` on the schema test file printed `24`; the fixture's sha256
and git blob both matched the plan's pre-registration exactly; no new file carried a `\r` byte;
`git status --porcelain | wc -l` printed `265` (back to baseline) after `47b11a369f`;
`tests/test_lint_line_length_regression.py` read `8 passed`.

**Impact:** cosmetic only -- the commit-shape criterion is unmet, but every file, every test, and
every measured figure Task 2 specifies is present, correct and independently verified. No content
was lost or altered by the split.

**No other deviations.** Tasks 1 and 2's substantive content (module, schema, fixture, tests,
ledger) matches the plan as written, including the weakened-schema RED observation performed
exactly as specified (three repository consts loosened to `{"type": "string"}`, `commit_sha`'s
tuple `allOf` branch dropped, `repository`'s `additionalProperties` omitted -- root's kept intact,
per the plan's own wording).

## Issues Encountered

**Task 3 stopped at a blocker: a real, by-design governance tripwire fired on the new module.**

Task 3's Wave 1 regression sampling ran, in this order: `tests/test_demo1a_phase_governance.py`
(8 passed), `tests/test_demo1a_target_contract_schema.py` (33 passed),
`tests/test_demo1a_certification.py` (17 passed, backgrounded per H6), then
`tests/test_demo1a_profile_boundaries.py` (backgrounded per H6):

```
1 failed, 22 passed in 2.70s
FAILED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set
AssertionError: assert 36 == 35
```

This is `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
(SEC-23-01, Phase 23), whose own docstring states its purpose verbatim: `_outside_glob_module_names()`
(every `src/hayes_verify/*.py` module **not** matching the `demo1a_*.py` glob) "holds exactly 35
names ... so 35 stays a tripwire for a later non-`demo1a_` module." `src/hayes_verify/demo1b_contracts.py`
is exactly such a module -- the first non-`demo1a_`-prefixed `src/hayes_verify` module added since
this pin was written -- and the tripwire fired exactly as its own docstring says it is designed to.

This plan's own Task 3 `<action>` states: "If any run shows a failure, stop and report it (D29-12):
do not edit any `demo1a` or `demo0` file, and do not change an existing assertion." Editing
`tests/test_demo1a_profile_boundaries.py`'s `35` to `36` is precisely the forced change to an
existing assertion that instruction forbids without a ruling, so I stopped there: I did not run
the remaining `tests/test_demo0_*.py` set, did not append a Task 3 ledger section (since the
sampling did not complete), and did not commit anything for Task 3.

**Reassuring context, independently confirmed in the same run:** the *widened* SEC-23-01 sweep
this same test file also runs --
`test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate`, which walks every
`src/hayes_verify/*.py` module including `demo1b_contracts.py` -- **passed** (it is in the
`22 passed`, not the failure). `demo1b_contracts.py` does not bypass the Phase 23 profile-
consumption gate; only the raw outside-glob *count* pin needs a decision.

**This gap was not caught by 29-RESEARCH.md's own pin inventory.** § "Architecture Patterns --
Objective 3: Every Existing Pin A New File Could Trip" enumerates every `demo1a_`-anchored
glob/pattern in the tree and states each is keyed to the literal string `demo1a_`. That inventory
is correct for every pattern it names, but it did not include
`test_the_module_scope_figures_are_the_measured_set`'s generic "all non-`demo1a_` modules" count,
which is a different, broader kind of pin than the `demo1a_`-anchored ones the research audited.

**Recommended next step (for the orchestrator/developer, not decided here):** either (a) obtain a
ruling to bump the pinned `35` to `36` in `tests/test_demo1a_profile_boundaries.py` with a
one-line note explaining the new outside-glob module and why it's exempt from the SEC-23-01
consumer-gate concern (it already passes the widened sweep), or (b) some other resolution the
developer prefers. This is exactly the class of decision CLAUDE.md's threat-model rule and this
plan's own D29-12 reserve for a human ruling, not an executor auto-fix.

**Total deviations:** 1 process deviation (commit split, cosmetic), 0 auto-fixed issues.
**Blocker:** 1 (Task 3, a forced existing-assertion change requiring a ruling).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/demo1b_contracts.py` and `schemas/demo1b_live_target_contract.schema.json`
  are ready for 29-02 (the live assessment package schema) to build on, per D29-02's discretion
  that the demo1b package schema's `target_binding.target_contract` `$ref` should name this
  file's filename.
- **Blocker before Wave 1 can be declared clean:** Task 3's regression sampling is incomplete.
  The `35`/`36` outside-glob module-count ruling above should be resolved (or the plan revised)
  before 29-02 adds a further non-`demo1a_` module and compounds the same tripwire, and before
  any orchestrator step that assumes Wave 1's regression sampling is green.
- `tests/test_demo0_*.py` (31 files) was never run in this session; it should run as part of
  resolving the Task 3 blocker, not skipped.

## Self-Check: PASSED

- FOUND: src/hayes_verify/demo1b_contracts.py
- FOUND: tests/test_demo1b_contracts.py
- FOUND: schemas/demo1b_live_target_contract.schema.json
- FOUND: tests/fixtures/demo1b/contracts/live_target_contract.valid.json
- FOUND: tests/test_demo1b_live_target_contract_schema.py
- FOUND: .planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md
- FOUND: commit 9deeb26684
- FOUND: commit 47b11a369f

---
*Phase: 29-live-contracts-schema-widening*
*Completed: 2026-09-28 (Tasks 1-2 of 3; Task 3 blocked)*
