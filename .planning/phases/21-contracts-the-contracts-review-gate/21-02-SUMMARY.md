---
phase: 21-contracts-the-contracts-review-gate
plan: 02
subsystem: contracts
tags: [jsonschema, referencing, draft-2020-12, contract-02, d21-07, d21-08, demo1a, git-reader]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 01
    provides: "schemas/demo1a_contract_defs.schema.json (shared $defs), demo1a_contracts.py's
      load_schema/load_contract_schemas/build_registry/schema_errors call shape, and
      CONTRACT_SCHEMA_NAMES -- this plan extends all three rather than restating them"
provides:
  - "schemas/demo1a_contract_defs.schema.json additions: calendar_date, control_id,
    semantic_version, evidence_source_class, condition_code, binding_id, the D21-01 six-token
    control_outcome enum, unresolved_fallback_outcome (allOf + $ref restriction), 
    repository_relative_path, ruling_record_citation -- reused by 21-03/21-04"
  - "schemas/demo1a_supported_control_profile.schema.json: CONTRACT-02 profile schema, the
    D21-07/D21-08 approval-kind-exclusivity $defs.approval shape 23's approval gate builds on"
  - "src/hayes_verify/demo1a_contracts.py additions: SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME,
    definition_errors (validate one named $defs entry), supported_control_profile_errors,
    PROFILE_SEMANTIC_PROBLEM_CODES, profile_semantic_problems, supported_control_profile_problems"
  - "src/hayes_verify/demo1a_profile_consumption_gate.py: the full D21-07 minimal profile-
    consumption refusal gate -- REFUSAL_CODES (7, precedence-ordered), approval_block_refusal,
    profile_consumption_refusal, blob_at_commit, ruling_record_problems,
    ProfileConsumptionRefusedError, require_consumable_profile -- the module Phase 23's own
    approval gate (PROFILE-02) is expected to build on"
affects: [21-03-package-schema, 21-04-checkpoint-and-decision-record, 23-supported-control-profile]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 19794
  tasks: 3
  commits: 4
  plan_head_before: 2c577902bcf0004558d75af7c36733f71749a985

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "definition_errors(schema_name, definition, document, schemas=None) -- a new seam in
      demo1a_contracts.py: validates against {\"$ref\": f\"{schema['$id']}#/$defs/{definition}\"}
      through the same registry= construction schema_errors uses, so a caller can validate one
      named sub-shape (the approval block) without re-validating the whole document. The gate
      module's approval_block_refusal is the first consumer."
    - "_schema_object_nodes walkers must match \"type\": \"object\" only, never a bare
      \"properties\" in node -- an if/then conditional's own properties clause (matching only one
      discriminator field's value) is not a full object schema and must not be required to carry
      additionalProperties. Measured directly: the D21-08 approval-kind-exclusivity allOf's two if
      blocks tripped the broader heuristic in an already-committed 21-01 test the moment this
      plan's profile schema entered the shared schema registry."
    - "The profile-consumption gate proves a ruling was recorded, never what it says (T-21-18):
      blob_at_commit resolves a citation to committed bytes through demo1a_git_reader alone (no
      path string ever built and passed to git -- every component is matched against tree-entry
      names already read into Python), and ruling_record_problems is a pure string function over
      those bytes. Content interpretation is explicitly deferred to Phase 23's PROFILE-02."
    - "Throwaway-repository test fixtures for git-backed refusal legs: _init_throwaway plus
      _commit_files_in_throwaway (hash-object -w --stdin per file, nested trees built bottom-up
      with mktree, commit-tree) -- every call routed through
      test_demo1a_readonly_proof._throwaway_git, so no write verb ever reaches this repository's
      own root."

key-files:
  created:
    - schemas/demo1a_supported_control_profile.schema.json
    - src/hayes_verify/demo1a_profile_consumption_gate.py
    - tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json
    - tests/test_demo1a_supported_control_profile_schema.py
    - tests/test_demo1a_profile_consumption_gate.py
  modified:
    - schemas/demo1a_contract_defs.schema.json
    - src/hayes_verify/demo1a_contracts.py
    - tests/test_demo1a_target_contract_schema.py
    - tests/test_demo1a_phase_governance.py
    - .planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md

key-decisions:
  - "The approval_kind FIXTURE_APPROVAL_MARKER check in approval_block_refusal runs strictly
    after the schema-validity (MALFORMED) check, so a fixture marker carrying a ruling_record too
    (which the schema's own exclusivity allOf already rejects) is reported MALFORMED, never
    FIXTURE -- matching the plan's own precedence text and proven by
    test_a_fixture_approval_marker_is_never_accepted_as_developer_approval's second leg."
  - "profile_consumption_refusal's committed-ruling-record branch (Task 3) reads
    profile['approval']['ruling_record'] unconditionally, with no further approval_kind guard --
    by the time execution reaches that line, ABSENT/MALFORMED/FIXTURE/SCHEMA_INVALID/
    SEMANTICALLY_INVALID have all already returned, so DEVELOPER_RULING_RECORD is the only
    remaining possibility. Kept as a direct read rather than a redundant isinstance/equality
    check, matching the plan's own \"Write no other refusal path\" instruction for the module."
  - "_schema_object_nodes walkers (both this plan's own new one and the fix to 21-01's existing
    one) match \"type\": \"object\" exclusively, not \"properties\" in node -- documented as a
    Rule 1 deviation below, with the full reasoning."

patterns-established:
  - "Pattern 2 (D21-07/D21-08): a pure approval-block check (approval_block_refusal) composed
    with a repository-backed committed-ruling-record check
    (blob_at_commit + ruling_record_problems), both folded into one ordered
    profile_consumption_refusal returning a single precedence-ranked code or None -- the shape
    Phase 23's own approval gate (PROFILE-02) is expected to extend rather than re-derive."

requirements-completed: [CONTRACT-02]

coverage:
  - id: D1
    description: "A versioned supported-control profile schema carries the EMS commit pin, exact
      control IDs and versions, per-control evidence-source classes and collector/evaluator
      binding, expected UNSUPPORTED/HUMAN_REVIEW_REQUIRED-only fallback behaviour, and a dated
      human approval record; a profile without an approval record cannot be consumed -- proven at
      both the schema and the gate"
    requirement: "CONTRACT-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_the_fixture_approved_profile_validates_with_zero_errors"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_a_profile_without_an_approval_block_is_schema_invalid"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_the_approval_requirement_is_load_bearing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_a_profile_without_an_approval_block_is_refused"
        status: pass
    human_judgment: false
  - id: D2
    description: "A fixture-approval marker is never accepted as a developer approval, even
      against a repository that genuinely holds a fully ruled record; a free-text approver field
      never satisfies the approval schema; the two approval kinds are mutually exclusive by
      construction (allOf), with a load-bearing leg proving the exclusivity fires"
    requirement: "CONTRACT-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_a_fixture_approval_marker_is_never_accepted_as_developer_approval"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_a_free_text_approver_field_does_not_satisfy_the_approval_schema"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_the_approval_kind_exclusivity_is_load_bearing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_an_approval_carrying_both_a_fixture_marker_and_a_ruling_record_is_rejected"
        status: pass
    human_judgment: false
  - id: D3
    description: "A DEVELOPER_RULING_RECORD approval must cite a committed ruling record by
      repository-relative .planning/ path and 40-hex commit; the gate proves the record was
      committed and carries a ruled (not-empty, not NOT-YET-RULED) Developer Ruling section,
      never reading what the ruling says -- each failure mode (short commit, escaping/absolute/
      outside-.planning path, path absent at commit, commit absent from repository, unruled,
      no section, partially ruled) has its own named negative control on a throwaway repository"
    requirement: "CONTRACT-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_a_ruling_record_citation_with_a_short_commit_or_escaping_path_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_an_approval_citing_a_path_absent_at_its_commit_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_an_approval_citing_a_commit_absent_from_the_repository_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_an_approval_citing_an_unruled_record_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_an_approval_citing_a_record_with_no_ruling_section_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_an_approval_citing_a_partially_ruled_record_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_a_developer_ruling_approval_citing_a_fully_ruled_committed_record_is_consumable"
        status: pass
    human_judgment: false
  - id: D4
    description: "The closed evidence-source class vocabulary is declared per profile and
      enforced post-schema; duplicate or unsorted control IDs are refused; the seven refusal
      codes are pinned as one precedence tuple with a named test for each; the gate reaches
      subprocess only through demo1a_git_reader, and the D21-01 outcome enum is defined exactly
      once with the fallback restricted by $ref"
    requirement: "CONTRACT-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_a_control_naming_an_undeclared_evidence_source_class_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_duplicate_or_unsorted_control_ids_are_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_the_refusal_codes_are_the_declared_precedence_tuple"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_profile_consumption_gate.py::test_the_gate_reaches_subprocess_only_through_the_git_reader"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_supported_control_profile_schema.py::test_the_outcome_enum_is_defined_once_and_the_fallback_restricts_it_by_ref"
        status: pass
    human_judgment: false

duration: 3h 5min
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 02: Supported-Control Profile Schema & Consumption Gate Summary

**CONTRACT-02 profile schema (`additionalProperties:false` throughout, D21-08's approval-kind
exclusivity `allOf`) plus a minimal D21-07 profile-consumption refusal gate with seven
precedence-ordered codes, the last two proving a `DEVELOPER_RULING_RECORD` approval cites a
committed, genuinely-ruled record on throwaway git repositories only.**

## Performance

- **Duration:** 3h 5min, dominated by three full-suite-or-near-full-suite regression runs run
  backgrounded per override 5/6 (see Issues Encountered)
- **Started:** 2026-09-17 (session start)
- **Completed:** 2026-09-17
- **Tasks:** 3
- **Files modified:** 10 (5 created, 5 modified)

## Accomplishments

- `schemas/demo1a_contract_defs.schema.json` additions: `calendar_date`, `control_id`,
  `semantic_version`, `evidence_source_class`, `condition_code`, `binding_id`, D21-01's six-token
  `control_outcome` enum (`PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`,
  `NOT_APPLICABLE`, no default), `unresolved_fallback_outcome` (restricted to
  `UNSUPPORTED`/`HUMAN_REVIEW_REQUIRED` by `allOf` + `$ref`, never a restated parallel enum),
  `repository_relative_path` (no `.`/`..` segment anywhere) and `ruling_record_citation`
  (`.planning/`-scoped path + 40-hex commit).
- `schemas/demo1a_supported_control_profile.schema.json` (CONTRACT-02): `additionalProperties:
  false` at every object level; `$defs.profiled_control` and `$defs.approval`, the latter's
  `allOf` making `DEVELOPER_RULING_RECORD`/`FIXTURE_APPROVAL_MARKER` mutually exclusive by
  construction, with no free-text approver field admitted anywhere.
- `src/hayes_verify/demo1a_contracts.py` additions: `definition_errors` (validate one named
  `$defs` entry through the same registry seam `schema_errors` uses),
  `supported_control_profile_errors`, `PROFILE_SEMANTIC_PROBLEM_CODES` (3 codes),
  `profile_semantic_problems`, `supported_control_profile_problems`.
- `src/hayes_verify/demo1a_profile_consumption_gate.py`: the full D21-07 gate -- `REFUSAL_CODES`
  (7, precedence-ordered), `approval_block_refusal`, `profile_consumption_refusal`,
  `blob_at_commit` (a raw tree walk through `hayes_verify.demo1a_git_reader` alone, no path
  string ever passed to git), `ruling_record_problems` (pure; `NO_RULING_SECTION`,
  `RULING_SECTION_EMPTY: <n>`, `RULING_SECTION_NOT_YET_RULED: <n>`), `ProfileConsumptionRefusedError`,
  `require_consumable_profile`.
- A synthetic fixture-approved profile (`tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json`,
  `PROFILE-demo1a-fixture`, controls `EMS-CTRL-901..906`) built with `canonical_json_bytes`.
- 63 CONTRACT-02/D21-07/D21-08 tests across two new test modules (37 schema, 17 gate; the
  remaining 9 are parametrize expansions of the 63 top-level test IDs pytest reports), each
  mutating a `copy.deepcopy` of the fixture or a throwaway git repository, never a hand-typed
  document.
- Two full RED-first cycles quoted verbatim in `21-RED-OBSERVATIONS.md`: Task 1's scratch probe
  (both new tests files, before the schema/module/fixture existed -- `1 error in 0.34s` /
  `2 failed in 0.20s`), Task 2's root `additionalProperties` hand-removal (`2 failed, 35 passed`),
  and Task 3's committed-ruling-record tests before `blob_at_commit`/`ruling_record_problems`
  existed (`7 failed, 10 passed`).

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer -- profile schema with its approval block, a fixture profile, and a profile
   with no approval refused by both the schema and the gate** - `51aeee8e58` (feat)
2. **Task 2: Profile schema negative controls, the closed class vocabulary, and their
   load-bearing legs** - `4c39389b6b` (test)
3. **Task 3: The committed-ruling-record check, the full refusal precedence on throwaway
   repositories, the import closure, and the module pin** - `0a2c41103b` (test)

**Plan metadata:** `pending` (docs: complete plan -- this SUMMARY; per Repository override 10,
STATE.md/ROADMAP.md/REQUIREMENTS.md are untouched and no `state.*`/`roadmap.*`/`requirements.*`/
`phase.complete` helper was called)

## Files Created/Modified

- `schemas/demo1a_contract_defs.schema.json` - shared `$defs` additions (see Accomplishments)
- `schemas/demo1a_supported_control_profile.schema.json` - CONTRACT-02 profile schema
- `src/hayes_verify/demo1a_contracts.py` - `definition_errors`, profile validator additions
- `src/hayes_verify/demo1a_profile_consumption_gate.py` - the full D21-07/D21-08 refusal gate
- `tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json` - synthetic
  fixture-approved profile
- `tests/test_demo1a_supported_control_profile_schema.py` - 37 test functions (some parametrized)
- `tests/test_demo1a_profile_consumption_gate.py` - 17 test functions (some parametrized)
- `tests/test_demo1a_phase_governance.py` - module-count pin moved 5 → 6
  (`demo1a_profile_consumption_gate.py` added, the one sanctioned Phase 20 edit for this plan)
- `tests/test_demo1a_target_contract_schema.py` - `_schema_object_nodes` walker narrowed (Rule 1
  deviation, see below)
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` - three RED
  runs appended (`21-02 Task 1`, `21-02 Task 2`, `21-02 Task 3`), quoted verbatim

## Decisions Made

- **`approval_kind == FIXTURE_APPROVAL_MARKER` checked only after schema validity.** A fixture
  marker carrying a `ruling_record` too is `PROFILE_APPROVAL_MALFORMED` (the schema's own
  exclusivity `allOf` already rejects it), never `PROFILE_APPROVAL_IS_FIXTURE_MARKER` -- matching
  the plan's stated precedence and proven by
  `test_a_fixture_approval_marker_is_never_accepted_as_developer_approval`'s second leg.
- **The committed-ruling-record branch reads `profile['approval']['ruling_record']` directly,
  with no further `approval_kind` guard**, because by that point in `profile_consumption_refusal`
  every other possibility (absent, malformed, fixture, schema-invalid, semantically invalid) has
  already returned -- `DEVELOPER_RULING_RECORD` is the only shape left. Matches the plan's "write
  no other refusal path" instruction for this module.
- **`_schema_object_nodes` walkers match `"type": "object"` exclusively**, both in this plan's
  own new test module and in the fix applied to `tests/test_demo1a_target_contract_schema.py`
  (see Deviations). A bare `"properties" in node` match also catches an `if`/`then` conditional's
  own `properties` clause, which is not a full object schema and correctly carries no
  `additionalProperties` key.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `tests/test_demo1a_target_contract_schema.py::test_every_object_schema_declares_additional_properties_false`
regressed the moment this plan's own new schema entered the shared registry.**
- **Found during:** Task 2, running the combined test-module check
  (`tests/test_demo1a_supported_control_profile_schema.py tests/test_demo1a_profile_consumption_gate.py tests/test_demo1a_target_contract_schema.py`)
  after writing the new schema's `$defs.approval` `allOf`.
- **Issue:** `_schema_object_nodes` (in the already-committed 21-01 test file) matched any dict
  node carrying a bare `"properties"` key, not just nodes declaring `"type": "object"`. That
  walker runs over every schema `c.load_contract_schemas()` returns; once Task 1 registered
  `demo1a_supported_control_profile.schema.json`, the walker also visited its `$defs.approval`
  `allOf`'s two `if` conditionals -- each of which carries its own `properties` clause (matching
  only `approval_kind`'s value) without being a full object schema. Neither `if` block declares,
  or should declare, `additionalProperties`, so the test's `assert node.get("additionalProperties")
  is False` failed on both.
- **Fix:** Narrowed the match condition to `node.get("type") == "object"` only, in both the
  already-committed 21-01 walker (`tests/test_demo1a_target_contract_schema.py`) and this plan's
  own new walker (`tests/test_demo1a_supported_control_profile_schema.py`, written correctly from
  the start once the bug was found). Every real object node in both files this test was written
  against already declares `"type": "object"` explicitly (root, `repository`,
  `ruling_record_citation`, and now `ems_pin`, `profiled_control`, `approval`), so no true
  positive is lost -- verified by re-running the full test module (`24 passed`).
- **Files modified:** `tests/test_demo1a_target_contract_schema.py` (outside Task 2's declared
  `<files>` list; committed alongside it in the same commit with the reasoning stated in the
  commit message).
- **Commit:** `4c39389b6b`
- **Disposition:** Resolved, not deferred -- this is a genuine regression this plan's own change
  introduced into an already-passing, already-committed test; it is not the pre-existing
  line-length carve-out drift (see Issues Encountered), which remains unrelated and untouched.

### Out-of-scope discovery (already logged by 21-01, not re-logged)

`test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
continues to fail with the identical drift message 21-01 recorded
(`.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md`,
`.planning/WINDOWS.md` entry 2): a single-token carve-out line in
`src/hayes_verify/demo1a_reconciliation.py` (closed surface, override 15) that was never added to
the test's pin, unrelated to this plan. Measured identically after every task in this plan
(`1 failed, 7 passed`), confirming no file this plan edited introduced the drift. Per the
dispatch's `<known_preexisting_failure>` block, this is the expected, accepted result and is not
logged again here.

---

**Total deviations:** 1 auto-fixed (Rule 1, a genuine regression this plan's own change caused in
an already-committed test); 0 newly deferred (the one pre-existing issue this plan measured is
already tracked by 21-01 and unrelated to this plan's own files).
**Impact on plan:** None on CONTRACT-02's own correctness -- the Rule 1 fix restored a real
assertion the plan's own schema addition had silently made vacuous for two nodes, and the fix is
itself proven correct (the test's own `assert len(nodes) >= 2` / `>= 5` non-vacuity checks still
pass with every true-positive node included).

## Issues Encountered

- **Three full/near-full regression runs, all backgrounded per override 5/6, together consuming
  most of this plan's wall-clock time.** The DEMO-0 regression
  (`tests/test_demo0_*.py` + `test_portfolio_enforced_claim_gate.py`) ran once per task with a
  `src/`/`schemas/` change: Task 1 took 973.10s (16m13s, `1133 passed`), Task 3 took 1391.44s
  (23m11s, `1133 passed`) -- confirming the memory note that this suite's runtime varies widely
  run to run on this machine (8.5-30 min observed across sessions). Task 2 did not touch `src/`
  or `schemas/` (test-file-only changes), so its own DEMO-0 regression was covered by Task 1's
  and Task 3's runs bracketing it; the plan-end full `demo1a` suite (Task 3, all 13
  `tests/test_demo1a_*.py` modules) took 425.57s (7m05s, `449 passed`). All three reported no
  failed and no error.
- An earlier working-tree ordering mistake (adding Task 3's `blob_at_commit`/
  `ruling_record_problems` logic to `demo1a_profile_consumption_gate.py` before Task 1's commit)
  was caught before committing: the combined-scope module content was backed up, the file was
  reverted to exactly Task 1's declared scope, Task 1 was committed, and Task 3's additions were
  then re-applied fresh for its own RED-first cycle and commit. No incorrect state reached any
  commit.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `schemas/demo1a_contract_defs.schema.json`'s new `$defs` (`control_outcome`,
  `unresolved_fallback_outcome`, `ruling_record_citation`, etc.) and
  `demo1a_contracts.definition_errors`'s validate-one-named-definition seam are ready for 21-03
  (package schema) and 21-04 (checkpoint/decision record) to reuse.
- `src/hayes_verify/demo1a_profile_consumption_gate.py`'s shape (pure approval-block check +
  repository-backed committed-ruling-record check, folded into one precedence-ranked refusal
  function) is the pattern Phase 23's PROFILE-02 approval gate is expected to build on -- it
  proves a ruling was *recorded*, deliberately not what it *says* (T-21-18, accepted).
- The one Rule 1 fix (`_schema_object_nodes` walker narrowing) is resolved in both files it
  touched; no follow-up action needed.
- The one deferred item (line-length carve-out pin drift, pre-existing, unrelated files) remains
  exactly as 21-01 measured and disclosed it; not a blocker for 21-03/21-04.
- STATE.md, ROADMAP.md and REQUIREMENTS.md remain untouched per Repository override 10; the
  orchestrator writes phase-end tracking by hand.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*

## Self-Check: PASSED

All created files confirmed present on disk
(`schemas/demo1a_supported_control_profile.schema.json`,
`src/hayes_verify/demo1a_profile_consumption_gate.py`,
`tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json`,
`tests/test_demo1a_supported_control_profile_schema.py`,
`tests/test_demo1a_profile_consumption_gate.py`). All three task commits (`51aeee8e58`,
`4c39389b6b`, `0a2c41103b`) confirmed present in `git log --oneline --all`.
