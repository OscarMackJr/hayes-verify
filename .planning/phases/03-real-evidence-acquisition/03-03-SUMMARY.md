---
phase: 03-real-evidence-acquisition
plan: 03
subsystem: infra
tags: [jsonschema, draft-2020-12, referencing, registry, contracts, pytest]

# Dependency graph
requires:
  - phase: 03-real-evidence-acquisition
    provides: 03-01's widened checks[].check enum (8 -> 13) in schemas/aa4_governed_result.schema.json
  - phase: 03-real-evidence-acquisition
    provides: 03-02's AA4-BLUTO-ONE-RUN-002 authorization artifact and fixture layout under tests/fixtures/aa4_evidence/
provides:
  - "src/hayes_verify/aa4_evidence_contract.py — a registry-backed loader over contracts/schemas/wave2d_evidence_record.schema.json and wave2d_provenance_envelope.schema.json"
  - "evidence_record_errors / validate_evidence_record / contracts_provenance_errors / frozen_schema_sha256 / pinned_schema_sha256 / CONTROL_ID_EMS_FORM public surface"
  - "The D3-14 $ref vacuity trap closed in both directions, with a named enforcing test for each half"
  - "D3-27's freeze-pin assertion and no-duplicate-schema sweep, proving the module reads the frozen contracts layer rather than a parallel one"
  - "SchemaPathOutsideContractsBundleError and its enforcing test — T-3-18's schema-path traversal guard"
affects: [03-04-fixture-evidence-provider, 03-05-real-evidence-governance, 03-06-real-evidence-tests, 04-run-orchestration]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "referencing.Registry().with_resources([...]) binding both schema names to Resource.from_contents(...), constructed fresh per call from disk-read bytes — never an embedded schema literal (D3-27)"
    - "_require_in_repo-style resolve-and-contain guard applied at a module's own capability boundary (SchemaPathOutsideContractsBundleError), mirroring aa4_git_object_provider.py's UnsupportedGitVerbError precedent"
    - "Reusable offender predicate (_is_forbidden_duplicate) called by both the real sweep and its inline synthetic control, so the two cannot drift apart"

key-files:
  created:
    - src/hayes_verify/aa4_evidence_contract.py
    - tests/test_aa4_evidence_contract.py
  modified: []

key-decisions:
  - "Rephrased the module docstring to describe (never quote) the sibling ContractBundle method name and the forbidden schema filename, because the plan's own T-3-14 enforcing gate greps this file's raw text for those exact literal strings and requires an empty offender list — quoting them in prose would have tripped the gate the docstring exists to explain. See Deviations."
  - "test_naive_no_registry_form_is_the_trap_this_module_avoids matches on referencing.exceptions.Unresolvable (public, part of the raised exception's MRO) rather than a bare pytest.raises(Exception), narrower than the plan's minimum instruction and consistent with its own 'never a bare pytest.raises(Exception)' guidance for the sibling T-3-18 test"
  - "test_schema_path_outside_the_frozen_bundle_is_refused parametrized over the three traversal payloads (pytest.mark.parametrize) rather than a single test looping internally, so each payload counts individually toward the plan's 'at least 14 passed' floor — matches the plan's own parenthetical ('the parametrized malformation and traversal cases count individually')"

patterns-established:
  - "Docstring-vs-grep-gate discipline: when a threat-model mitigation greps a file's own raw text for forbidden literals, that file's prose must describe the forbidden construct without quoting its exact name, or the gate reports a false positive against the file whose docstring explains why the gate exists"

requirements-completed: [EVIDENCE-04]

# Metrics
duration: 35min
completed: 2026-08-29
---

# Phase 3 Plan 3: aa4_evidence_contract.py — Registry-Backed Contracts Validator Summary

**A new, deliberately impure `src/hayes_verify/aa4_evidence_contract.py` module resolves the frozen `wave2d_evidence_record.schema.json` -> `wave2d_provenance_envelope.schema.json` cross-file `$ref` through an explicit `referencing.Registry`, closing the `$ref` vacuity trap (a naive no-registry validator raises on every well-formed record while a lazy negative test still passes) in both directions with 14 new tests; `contracts.py` and `contracts/` stay byte-unchanged.**

## Performance

- **Duration:** ~35 min
- **Started:** 2026-08-29T13:10:00Z (session resume after 03-02)
- **Completed:** 2026-08-29T13:45:00Z
- **Tasks:** 2 completed
- **Files modified:** 2 (both new)

## Accomplishments
- `src/hayes_verify/aa4_evidence_contract.py` reads both frozen contracts schemas from disk on every call (never an embedded literal copy), builds a `referencing.Registry` binding both schema names to their loaded contents, and exposes `evidence_record_errors`, `validate_evidence_record`, `contracts_provenance_errors`, `frozen_schema_sha256`, `pinned_schema_sha256`, and the `EMS-CTRL-039`-form `CONTROL_ID_EMS_FORM` constant.
- The module imports no first-party module (never `hayes_verify.contracts`) and no network-capable module — confirmed by AST inspection (`hashlib`, `json`, `pathlib`, `typing`, `jsonschema`, `referencing`, `__future__` only) and by the offender-literal sweep (`validate_result`, `run_evaluation`, `PROMOTED`, `QUALIFIED_NOT_PROMOTED`, `wave2d_evaluation_result` all absent from the source text).
- `SchemaPathOutsideContractsBundleError`, raised by `_read_schema_bytes` after a resolve-and-contain check against `CONTRACTS_SCHEMA_DIR`, refuses three traversal-shaped payloads (`"../pyproject.toml"`, `"../../src/hayes_verify/contracts.py"`, and an absolute path) while the two legitimate schema names still return non-empty bytes — T-3-18's enforcing check.
- `tests/test_aa4_evidence_contract.py` (14 tests) closes the D3-14 `$ref` vacuity trap in both directions, proves D3-27's freeze-pin match against the literal digests recorded in the plan's `<interfaces>` with an inline one-byte-difference control, sweeps `schemas/`, `src/`, and `tests/` for a duplicated evidence-record or provenance-envelope schema with a per-directory non-emptiness assertion and a synthetic-offender control, and asserts the module's own import closure excludes every `hayes_verify` target.

## Task Commits

Each task was committed atomically:

1. **Task 1: Write aa4_evidence_contract.py — a registry-backed loader over the frozen contracts schemas** - `94c2fb6b1f` (feat)
2. **Task 2: Prove it — the $ref vacuity trap in both directions, the freeze pin, and the no-duplicate-schema sweep** - `2ff65e528e` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified
- `src/hayes_verify/aa4_evidence_contract.py` - the registry-backed loader over the two frozen contracts schemas; `CONTROL_ID_EMS_FORM`, `SchemaPathOutsideContractsBundleError`, `build_registry`, `evidence_record_errors`, `validate_evidence_record`, `contracts_provenance_errors`, `frozen_schema_sha256`, `pinned_schema_sha256`
- `tests/test_aa4_evidence_contract.py` - 14 tests: the D3-14 vacuity-trap pair, malformed-record message parametrization (3 cases), the contracts-provenance requirement, D3-27's freeze-pin and no-duplicate sweep, T-3-18's traversal-refusal parametrization (3 payloads), the first-party non-import AST gate, and the `EMS-CTRL-039` constant pin

## Decisions Made
- Docstring rephrased to *describe*, not quote, the sibling `ContractBundle` method's name and the forbidden evaluation-result schema's filename, because Task 1's own acceptance-criteria offender sweep (the named T-3-14 enforcing check) greps this exact file's raw text for those literal strings and requires an empty offender list. Quoting them verbatim in the docstring — as the plan's `<action>` text literally instructed — would have made the module trip the gate its own docstring exists to explain. Resolved in favor of the machine-checkable gate per `CLAUDE.md`'s precedence for named enforcing checks over prose instruction; documented under Deviations.
- `test_naive_no_registry_form_is_the_trap_this_module_avoids` matches on `referencing.exceptions.Unresolvable` (public, and part of the raised `jsonschema.exceptions._WrappedReferencingError`'s MRO) rather than a bare `pytest.raises(Exception)`, narrower than the module's private wrapper type would require importing.
- `test_schema_path_outside_the_frozen_bundle_is_refused` implemented as `pytest.mark.parametrize` over the three traversal payloads rather than one test looping internally, so pytest's own collected count reflects each payload individually — required to reach the plan's "at least 14 passed" floor.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Rephrased the module docstring to avoid tripping its own T-3-14 offender-literal gate**
- **Found during:** Task 1 verification (`./.venv/Scripts/python.exe -c "...bad=[x for x in ('validate_result','run_evaluation','PROMOTED','QUALIFIED_NOT_PROMOTED','wave2d_evaluation_result') if x in t]..."`)
- **Issue:** The plan's `<action>` text instructs the module docstring to name, verbatim, the reason D3-13 reversed adding `validate_evidence()` to `ContractBundle` — including the literal method name `validate_result` and the literal schema filename `wave2d_evaluation_result.schema.json`. But the plan's own third acceptance criterion for Task 1 (the named enforcing check for threat T-3-14) is a plain substring sweep of the *entire file text*, including docstrings, for exactly those two strings among others, requiring an empty offender list. Writing the docstring as instructed made the module's own file fail its own acceptance gate — the file quoting the forbidden names to explain why they must never appear as *callable* constructs was indistinguishable, to a raw substring sweep, from the file containing them as constructs.
- **Fix:** Rewrote the relevant docstring paragraph to describe the sibling method and forbidden schema by role ("a sibling validator method that loads the evaluation-result schema") rather than by exact name, and added one sentence noting explicitly that the names are described, not quoted, so the docstring does not trip its own gate. The full reasoning (eight importers, the forbidden-schema-one-attribute-away hazard, Gate B-1's AST-vs-capability limitation) is preserved; only the two literal strings are avoided.
- **Files modified:** `src/hayes_verify/aa4_evidence_contract.py`
- **Verification:** `./.venv/Scripts/python.exe -c "...bad=[...]..."` now prints `OFFENDERS: []` and exits 0; `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_evidence_contract.py` still exits 0; the primary `__file__`/`CONTROL_ID_EMS_FORM`/freeze-pin verify command still prints the same four expected lines.
- **Committed in:** `94c2fb6b1f` (Task 1 commit — fixed before commit, so the commit itself is already clean)

---

**Total deviations:** 1 auto-fixed (1 bug — a plan-internal contradiction between an authoring instruction and its own enforcing gate, resolved in favor of the gate)
**Impact on plan:** No scope creep. The resolved docstring conveys identical information to a human reader; only the exact substrings a machine gate forbids were avoided.

## Issues Encountered
None beyond the deviation above.

## Non-Vacuity Demonstration (Task 2 acceptance criterion)

Per the plan's fifth acceptance criterion, `registry=` was temporarily removed from `evidence_record_errors`'s `Draft202012Validator(...)` construction (line 158) and the suite re-run:

```
FAILED tests/test_aa4_evidence_contract.py::test_wellformed_record_validates_with_zero_errors
FAILED tests/test_aa4_evidence_contract.py::test_naive_no_registry_form_is_the_trap_this_module_avoids
FAILED tests/test_aa4_evidence_contract.py::test_malformed_record_is_rejected_with_the_specific_message[<lambda>-does not match '^EMS-CTRL-[0-9]{3}$']
FAILED tests/test_aa4_evidence_contract.py::test_malformed_record_is_rejected_with_the_specific_message[<lambda>-does not match '^[a-fA-F0-9]{64}$']
FAILED tests/test_aa4_evidence_contract.py::test_malformed_record_is_rejected_with_the_specific_message[<lambda>-Additional properties are not allowed]
FAILED tests/test_aa4_evidence_contract.py::test_control_id_constant_is_the_contracts_prefix_form
6 failed, 8 passed in 0.74s
```

`test_wellformed_record_validates_with_zero_errors` (the required assertion) failed, as expected — the observed traceback showed `jsonschema.exceptions._WrappedReferencingError: Unresolvable: wave2d_provenance_envelope.schema.json`, the exact naive-form crash the module's registry exists to avoid. The `registry=` keyword was then restored, and:

```
./.venv/Scripts/python.exe -m pytest tests/test_aa4_evidence_contract.py -q
..............                                                           [100%]
14 passed in 0.15s
```

confirmed the suite is green again. Both observed outcomes are recorded here per the plan's instruction; no committed state carried the broken form at any point (the edit-and-restore happened between the two task commits, with only the restored form ever staged).

## Verification Results

- `./.venv/Scripts/python.exe -c "import json,pathlib,sys; sys.path.insert(0,'src'); from hayes_verify import aa4_evidence_contract as m; print(m.__file__); print(m.CONTROL_ID_EMS_FORM); print(m.frozen_schema_sha256(m.EVIDENCE_RECORD_SCHEMA_NAME) == m.pinned_schema_sha256(m.EVIDENCE_RECORD_FREEZE_KEY)); print(m.frozen_schema_sha256(m.PROVENANCE_ENVELOPE_SCHEMA_NAME) == m.pinned_schema_sha256(m.PROVENANCE_ENVELOPE_FREEZE_KEY))"` printed:
  ```
  C:\temp\standars\hayes-verify\src\hayes_verify\aa4_evidence_contract.py
  EMS-CTRL-039
  True
  True
  ```
  — the resolved `__file__` is under this checkout's `src\hayes_verify\`, not the shadowing sibling worktree (T-1-28).
- AST import-target sweep printed `['__future__', 'hashlib', 'json', 'jsonschema', 'pathlib', 'referencing', 'typing']` — no first-party or network-capable import.
- Offender-literal sweep printed `OFFENDERS: []`, exit 0.
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_evidence_contract.py tests/test_aa4_evidence_contract.py` → `All checks passed!`.
- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_evidence_contract.py -q` → **14 passed**, 0 failed, 0 errors.
- `./.venv/Scripts/python.exe -m pytest -q` → **336 passed** (baseline 322 from 03-02 + 14 new, per D3-30's floor-not-ceiling policy — no regressions, no pre-existing test disturbed).
- `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` → `{"status": "PASS", "contract_count": 5, "errors": []}`.
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` → **exit 0** (both byte-unchanged, D3-28/D-01).
- `git status --porcelain contracts/` → no output (contracts/ byte-unchanged).
- Standalone named command (`SchemaPathOutsideContractsBundleError` refusal + positive reach): printed `REFUSED`, exit 0.

## Phase-Boundary Attestation

No live run, live evidence acquisition, result persistence, GitHub App use against `OscarMackJr/bluto`, workflow dispatch, push, merge, or binding activation occurred while executing this plan. This plan wrote one new impure Python module and one new pytest test file — nothing in either imports `hayes_verify` (any submodule), `subprocess`, `socket`, `http`, `urllib`, `requests`, `httpx`, `ftplib`, `telnetlib`, `smtplib`, or `asyncio`, and neither touches `contracts/` or `pyproject.toml`. The authorization ledger is unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired, unused; Ruby controlled runs `2`; C++ bounded demonstration runs `1`.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `aa4_evidence_contract.py`'s `evidence_record_errors` and `contracts_provenance_errors` are ready for plan 03-04's `aa4_fixture_evidence_provider.py` to call when validating fixture-built records against the frozen contracts layer, and for plan 03-05's pure `aa4_real_evidence.py` to reach only through that impure provider — never by importing `aa4_evidence_contract` itself into the pure module (that boundary is plan 03-05's own Gate F-1, not this plan's).
- `CONTROL_ID_EMS_FORM` (`"EMS-CTRL-039"`) is the constant plan 03-04's fixture-built records must use for `control_id`, so the fixture provider need not re-derive the `CTRL-039` -> `EMS-CTRL-039` translation independently.
- No blockers. Suite is green at 336 passed, `contracts/` and `pyproject.toml` are byte-unchanged, and the protected Wave 2D worktree's untracked/modified paths were not touched.

---
*Phase: 03-real-evidence-acquisition*
*Completed: 2026-08-29*

## Self-Check: PASSED

Both created files verified present on disk; both task commit hashes (`94c2fb6b1f`, `2ff65e528e`) verified present in `git log --oneline --all`.
