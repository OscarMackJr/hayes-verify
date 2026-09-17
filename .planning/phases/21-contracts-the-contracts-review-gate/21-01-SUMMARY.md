---
phase: 21-contracts-the-contracts-review-gate
plan: 01
subsystem: contracts
tags: [jsonschema, referencing, draft-2020-12, contract-01, demo1a]

# Dependency graph
requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: demo1a_ path convention (D20-11), the four shipped demo1a_*.py modules and their
      governance sweep, demo1a_reconciliation_record.schema.json's $id/$ref precedent
provides:
  - "schemas/demo1a_contract_defs.schema.json: the shared $defs schema (commit_sha, sha256_hex, target_id), reused by 21-02 and 21-03"
  - "schemas/demo1a_target_contract.schema.json: CONTRACT-01 target contract schema, additionalProperties:false at every level"
  - "src/hayes_verify/demo1a_contracts.py: load_schema/load_contract_schemas/build_registry/schema_errors/target_contract_errors/canonical_json_bytes/document_sha256"
  - "A referencing.Registry keyed by each schema's own $id, resolving cross-file $ref -- the call shape 21-02/21-03 extend"
  - "One canonical-JSON definition for the DEMO-1A contracts, delegated to aa4_run_record_sink.serialize_record (D21-05)"
affects: [21-02-profile-and-package-defs, 21-03-package-schema, 21-04-checkpoint-and-decision-record]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 10215
  tasks: 2
  commits: 3
  plan_head_before: 3fd2934734db54fc8e0ca15b889419c1e193f0a7

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Draft202012Validator + referencing.Registry, registry keyed by each schema's own $id (not bare filename) -- required because demo1a_ $ids are full https://hayes-verify.local/schemas/... URIs and relative $refs resolve against that base"
    - "Every negative control mutates a copy.deepcopy of a single committed valid fixture by exactly one targeted change, never a hand-typed document"
    - "A load-bearing leg for every structural constraint: an in-memory _weakened_defs / additionalProperties-deleted copy proves the constraint, not just its presence, is what rejects the mutation"

key-files:
  created:
    - schemas/demo1a_contract_defs.schema.json
    - schemas/demo1a_target_contract.schema.json
    - src/hayes_verify/demo1a_contracts.py
    - tests/fixtures/demo1a/contracts/target_contract.valid.json
    - tests/test_demo1a_target_contract_schema.py
    - .planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md
    - .planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md
  modified:
    - tests/test_demo1a_phase_governance.py

key-decisions:
  - "Registry keyed by each schema's own $id string (not the bare filename aa4_evidence_contract.py's registry uses), because demo1a_* $ids are full https://hayes-verify.local/schemas/<name> URIs and a relative $ref only resolves correctly against that base -- measured working via registry.resolver(base_uri=...).lookup(ref)."
  - "commit_sha shipped temporarily as {\"type\": \"string\"} for the Task 1 RED run, then restored to pattern+minLength+maxLength before commit -- the branch-rejection control was observed failing (3 failed, 3 passed) before it was believed."
  - "repository.additionalProperties:false removed by hand for the Task 2 RED run (undeclared-key controls: 3 failed, 21 passed), then restored by hand with git diff --quiet confirming byte-identity before commit."

patterns-established:
  - "Pattern 1 (D21-06): shared $defs schema + per-contract schema + $ref, validated via schema_errors(name, doc, schemas=None) with an optional schemas override -- the seam every load-bearing negative-control leg uses."

requirements-completed: [CONTRACT-01]

coverage:
  - id: D1
    description: "Target contract schema binds repository identity to an exact 40-hex commit SHA via a cross-file $ref to the shared $defs schema, rejecting branch names, tags, refs/ names, HEAD and short SHAs, each by its own named negative control"
    requirement: "CONTRACT-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_a_target_contract_naming_a_branch_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_a_target_contract_naming_a_tag_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_a_target_contract_naming_a_short_sha_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_the_commit_sha_constraint_is_load_bearing"
        status: pass
    human_judgment: false
  - id: D2
    description: "Edge adjacency: 40-hex accepted, 39/41-hex rejected, a 40-hex value followed by a newline rejected (minLength/maxLength close the Python re trailing-newline acceptance measured 2026-09-17), uppercase and full-width-digit SHAs rejected"
    requirement: "CONTRACT-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_a_forty_hex_sha_boundary_accepts_forty_and_rejects_thirty_nine_and_forty_one"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_a_forty_hex_sha_followed_by_a_newline_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_an_uppercase_or_full_width_digit_sha_is_rejected"
        status: pass
    human_judgment: false
  - id: D3
    description: "Empty, null and missing commit_sha, and an entirely empty document, are rejected; an undeclared key (e.g. branch) is rejected at every object level, with a load-bearing leg proving the ban fires because of additionalProperties:false"
    requirement: "CONTRACT-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_an_empty_null_or_missing_commit_sha_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_every_object_level_rejects_an_undeclared_key"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_every_object_schema_declares_additional_properties_false"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_the_undeclared_key_ban_is_load_bearing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_a_branch_field_beside_the_sha_is_rejected"
        status: pass
    human_judgment: false
  - id: D4
    description: "The $ref vacuity trap is closed: every $ref in the contract schemas resolves through the explicit registry, and canonical-JSON/document_sha256 are insertion-order independent and delegate to the single aa4_run_record_sink serializer (D21-05)"
    requirement: "CONTRACT-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_every_ref_in_the_contract_schemas_resolves_through_the_registry"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_document_sha256_is_independent_of_key_insertion_order"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_canonical_json_bytes_equal_the_run_record_sink_serializer"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_target_contract_schema.py::test_the_commit_sha_pattern_is_defined_once_in_the_shared_defs"
        status: pass
    human_judgment: false

duration: 47min
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 01: Target Contract Schema Summary

**CONTRACT-01 target-contract schema binding repository identity to an exact 40-hex commit SHA via a shared `$defs` schema, a `referencing.Registry`-backed validator module, and 21 named negative controls each observed RED before being trusted.**

## Performance

- **Duration:** 47 min (dominated by two full-suite regression runs: 930s + 354s)
- **Started:** 2026-09-17T00:00:00Z (approx, session start)
- **Completed:** 2026-09-17
- **Tasks:** 2
- **Files modified:** 8 (7 created, 1 modified)

## Accomplishments

- `schemas/demo1a_contract_defs.schema.json`: the single shared `$defs` schema (`commit_sha`,
  `sha256_hex`, `target_id`) that 21-02 and 21-03 will extend with the profile/approval/package
  definitions.
- `schemas/demo1a_target_contract.schema.json` (CONTRACT-01): `additionalProperties: false` at
  every object level, `target_id` and `repository.commit_sha` each reached through a relative
  cross-file `$ref` into the shared defs.
- `src/hayes_verify/demo1a_contracts.py`: `load_schema`, `load_contract_schemas`,
  `build_registry` (keyed by each schema's own `$id`, closing the `$ref` vacuity trap by always
  passing `registry=`), `schema_errors`/`target_contract_errors`, `canonical_json_bytes`
  (delegates to `aa4_run_record_sink.serialize_record`, D21-05), `document_sha256`.
- 21 CONTRACT-01 negative controls across two RED-first cycles: branch/tag/short-SHA/`HEAD`
  rejection, the 40-hex boundary (39/40/41), the Python-`re` trailing-newline acceptance closed
  by `minLength`/`maxLength`, uppercase and full-width-digit encoding rejection, empty/null/missing
  `commit_sha`, an undeclared `branch` field and undeclared keys at every object level (each with
  its own load-bearing leg), `$ref`-resolution proof, insertion-order-independent digests, and a
  shared-`$defs`-uniqueness sweep across every `demo1a_*.schema.json` file.
- Both RED cycles recorded verbatim in `21-RED-OBSERVATIONS.md`: Task 1's weakened `commit_sha`
  (`3 failed, 3 passed`) and Task 2's weakened `repository.additionalProperties`
  (`3 failed, 21 passed`), each followed by the restoring edit and a GREEN re-run.

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer — shared defs, target contract schema, registry-backed validator, valid fixture, branch-name negative control observed RED** - `6e4129b70` (feat)
2. **Task 2: The full CONTRACT-01 negative-control set, the every-level undeclared-key controls, the Phase 20 module pin, and the RED record** - `aa1ad6c10` (test)

**Plan metadata:** `pending` (docs: complete plan — this SUMMARY and `deferred-items.md`; per Repository override 10, STATE.md/ROADMAP.md/REQUIREMENTS.md are untouched and no `state.*`/`roadmap.*`/`requirements.*`/`phase.complete` helper was called)

_Note: both tasks carried `tdd="true"`; Task 1 committed once (after RED was observed and quoted to
the scratchpad, then GREEN restored) rather than as a separate RED commit, because the plan's own
action text schedules the RED record's commit into Task 2 ("the section for this task is written
in Task 2's commit, since that file is Task 2's")._

## Files Created/Modified

- `schemas/demo1a_contract_defs.schema.json` - shared `$defs`: `commit_sha`, `sha256_hex`, `target_id`
- `schemas/demo1a_target_contract.schema.json` - CONTRACT-01 target contract schema
- `src/hayes_verify/demo1a_contracts.py` - loader, `$id`-keyed registry, error-list validators, canonical JSON, digest
- `tests/fixtures/demo1a/contracts/target_contract.valid.json` - synthetic valid fixture (canonical bytes)
- `tests/test_demo1a_target_contract_schema.py` - 24 tests: 4 from Task 1, 17 appended by Task 2 (some parametrized)
- `tests/test_demo1a_phase_governance.py` - module-count pin moved 4 → 5 (`demo1a_contracts.py` added, the one sanctioned Phase 20 edit)
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` - both RED runs, quoted verbatim
- `.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md` - one out-of-scope discovery, logged not fixed (see below)

## Decisions Made

- **Registry keyed by `$id`, not filename.** `aa4_evidence_contract.py`'s precedent keys its
  registry by bare filename, which works there only because the frozen Wave 2D schemas' own `$id`
  fields *are* their bare filenames. The `demo1a_*` schemas carry full
  `https://hayes-verify.local/schemas/<name>` URIs as `$id`, and the plan's own action text
  (component C) explicitly specifies "register every schema under its own `$id` string." Measured
  working: `registry.resolver(base_uri=schema["$id"]).lookup("demo1a_contract_defs.schema.json#/$defs/commit_sha")`
  resolves correctly relative to that `$id` base.
- **`commit_sha` shipped weakened, then restored, for the Task 1 RED cycle**, matching the plan's
  explicit RED-first instruction; the weakening was never committed.
- **`repository.additionalProperties: false` removed and restored by hand for the Task 2 RED
  cycle**; `git diff --quiet` confirmed byte-identical restoration before commit (override 2).

## Deviations from Plan

### Auto-fixed Issues

None — no Rule 1/2/3 auto-fixes were needed; every structural piece was specified precisely
enough by the plan's action text to implement directly.

### Out-of-scope discovery (logged, not fixed)

**1. `test_lint_line_length_regression.py`'s single-token carve-out pin has drifted, unrelated to
this plan.**
- **Found during:** Task 2, running override 8's lint gate after appending tests.
- **Issue:** `test_no_tracked_python_file_carries_an_over_length_line` fails its carve-out
  *identity* assertion: `src/hayes_verify/demo1a_reconciliation.py` now carries a new
  over-length single-token line, while two previously-pinned lines
  (`src/hayes_verify/portfolio_certification_gate.py`,
  `tests/test_stream_identity_authority.py`) no longer appear. The gate's primary assertion
  (`assert not offenders` — no non-exempt over-length line anywhere in the tracked surface)
  **passed**, confirming none of this plan's own files introduced an over-length line.
- **Why not fixed:** `demo1a_reconciliation.py` is a closed surface under this plan's own
  Repository override 15 ("Do not modify ... `src/hayes_verify/demo1a_reconciliation.py`").
  `test_lint_line_length_regression.py` is not in plan 21-01's `files_modified` list or either
  task's `<files>`. Fixing either would exceed this plan's declared scope.
- **Disposition:** Logged verbatim in
  `.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md` per the executor's
  SCOPE BOUNDARY rule (override 13, "measurement wins" — the measured `1 failed, 7 passed` is
  recorded rather than silently tuned toward Task 2's acceptance criteria expecting a clean pass).
  Left for whichever phase or session owns the drift in those two files.

---

**Total deviations:** 0 auto-fixed; 1 out-of-scope discovery logged and deferred.
**Impact on plan:** None on CONTRACT-01's own correctness. The deferred item is a pre-existing
carve-out-pin drift in files this plan never touches; Task 2's acceptance criterion "no failed" for
that one gate is unmet for a reason outside this plan's control or permitted edit surface.

## Issues Encountered

- The DEMO-0 regression (Task 1, `tests/test_demo0_*.py` + `test_portfolio_enforced_claim_gate.py`)
  took 930.09s (15m30s) and the plan-end full `demo1a` suite (Task 2) took 353.53s (5m53s), both
  run backgrounded per override 5/CLAUDE.md's watchdog note. Both reported clean summary lines
  (`1133 passed`, `395 passed`) with no failed and no error.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `schemas/demo1a_contract_defs.schema.json` and the `$id`-keyed registry call shape
  (`demo1a_contracts.build_registry`) are ready for 21-02 (profile schema, `control_outcome`
  enum, approval block) and 21-03 (package schema) to extend by appending to `$defs` and to
  `CONTRACT_SCHEMA_NAMES` respectively.
- The one deferred item (line-length carve-out pin drift in two files this plan never touched)
  is not a blocker for 21-02/21-03; it is out of this plan's scope and does not affect
  CONTRACT-01's own artifacts or tests.
- STATE.md, ROADMAP.md and REQUIREMENTS.md remain untouched per Repository override 10; the
  orchestrator writes phase-end tracking by hand.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*

## Self-Check: PASSED

All created files confirmed present on disk (`schemas/demo1a_contract_defs.schema.json`,
`schemas/demo1a_target_contract.schema.json`, `src/hayes_verify/demo1a_contracts.py`,
`tests/fixtures/demo1a/contracts/target_contract.valid.json`,
`tests/test_demo1a_target_contract_schema.py`, `21-RED-OBSERVATIONS.md`, `deferred-items.md`).
Both task commits (`6e4129b70f`, `aa1ad6c10c`) confirmed present in `git log --oneline --all`.
