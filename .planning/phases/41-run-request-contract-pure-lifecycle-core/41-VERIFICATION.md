---
phase: 41-run-request-contract-pure-lifecycle-core
verified: 2026-10-18T00:00:00Z
status: passed
score: 5/5 roadmap success criteria verified
overrides_applied: 0
human_verification:
  - test: "Rule on the four open code-review warnings WR41-01..04 (41-REVIEW-DISPOSITION.md)"
    expected: "Developer records a disposition for each: WR41-01 (stage-2 function does not itself check authority_path), WR41-02 (repository URL case / .git variants give distinct identities), WR41-03 (HAND_STRICTER_THAN_SCHEMA declares only Feb 30; six more hand-stricter window values), WR41-04 (inverted or zero-length window reads EXPIRED, not MALFORMED)"
    why_human: "Each is a contract or pinned-constant decision; no ruling exists and the disposition file records none. None defeats a Phase 41 success criterion end to end."
  - test: "Decide whether to run the governed six-serial-shard full suite before closing Phase 41"
    expected: "Either a recorded full-suite result or a recorded decision not to run it"
    why_human: "41-VALIDATION.md:24 makes it the developer's decision and not part of this phase's plans; it was not run. Only the affected-sweep phase gate (4 failed, 1584 passed, all 4 in EXPECTED_FAILED_IDS) and the seven phase files were run."
---

# Phase 41: Run Request Contract & Pure Lifecycle Core Verification Report

**Phase Goal:** A run request is accepted or refused on its own terms before any side effect: the closed
request schema, the profile and control-set check and the run-authorization check each refuse with a
distinct reason code, EMS applicability authority is kept apart from run authorization, and the
lifecycle's states and legal transitions exist as a pure, total table that touches no disk, network or
certified code. The request identity model, the state vocabulary, the module names and count, and any
tripwire or pinned-count bump are ruled by the developer in this phase's discussion or at a checkpoint.
**Verified:** 2026-10-18
**Status:** passed (was human_needed; both human items resolved 2026-10-18, see the end of this report)
**Re-verification:** No (initial verification; no prior 41-VERIFICATION.md existed)

## Goal Achievement

### Observable Truths (ROADMAP success criteria, verbatim contract)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Each of target repository, 40-hex commit SHA, profile digest, EMS authority pin, run authorization id, when missing or empty, is refused with its own code; a named test mutates each field; an unknown field is refused by the closed schema | VERIFIED | `src/hayes_verify/run_service_request.py:212-225` one first-match `(CODE, predicate)` per field and per pin sub-field. `tests/test_run_service_request.py::test_each_field_degenerate_value_is_refused_with_its_own_code` (parametrised over schema properties + pin sub-fields, >=10 degenerate values each incl. absent/None/""/blank) and `::test_an_unknown_field_is_refused_by_the_closed_schema` (root and pin, also checked against `Draft202012Validator`). Schema `additionalProperties:false` at both levels. Independent in-memory spot-check: deleting, emptying or nulling each of the five fields gives `SVC_TARGET_REPOSITORY_INVALID`, `SVC_COMMIT_SHA_INVALID`, `SVC_PROFILE_DIGEST_INVALID`, `SVC_EMS_PIN_INVALID`, `SVC_RUN_AUTHORIZATION_ID_INVALID`; extra field gives `SVC_REQUEST_UNKNOWN_FIELD`. |
| 2 | A profile or control set differing from the approved 21-control profile is refused with its own code before any side effect; a test asserts no file is created | VERIFIED | Stage 2 `_PROFILE_CHECKS` (`run_service_request.py:228-232`): `SVC_PROFILE_DIGEST_MISMATCH`, `SVC_CONTROL_SET_MISMATCH`, `SVC_EMS_PIN_MISMATCH`. `::test_profile_and_control_set_mismatches_have_their_own_codes` (extra, missing, duplicate, empty list, wrong digest). `::test_no_refusal_path_creates_a_file` patches `builtins.open`/`io.open` to raise, chdirs to `tmp_path`, and asserts no tmp/`evidence`/`generated` change; `test_run_service_authorization.py::test_no_refusal_path_of_any_stage_creates_a_file` covers stage 3. `::test_injected_constants_equal_their_sources` ties the 21 ids to `CONTROL_BINDINGS` and the digest to `document_sha256` of the profile. Spot-check: 20 controls gives `SVC_CONTROL_SET_MISMATCH`. |
| 3 | Absent, malformed, expired, out-of-scope, already-consumed (ledger as input) authorization each refused with five distinct codes; EMS applicability authority supplied in place of a run authorization is refused | VERIFIED | `_AUTHORIZATION_CHECKS` (`run_service_request.py:410-421`), `AUTHORIZATION_DEFECT_CODES` = the five; P41-03 clock code `SVC_CLOCK_INSTANT_INVALID` sits outside them. `test_run_service_authorization.py::test_five_defects_give_five_distinct_codes`, `::test_an_id_in_the_consumed_set_is_refused` (frozenset ledger arg), `::test_a_ledger_that_is_not_a_frozenset_is_a_type_error`, `::test_ems_authority_supplied_as_the_authorization_is_refused` (triple, the `applicability_basis` object, the request's own pin -> MALFORMED; EMS commit as request id -> stage-1 refusal; EMS commit as record id -> ABSENT), `::test_each_scope_member_mismatch_is_out_of_scope` (CR41-01 fix, one case per scope member). Spot-check reproduced all five codes and MALFORMED for the EMS pin as authorization. |
| 4 | A totality test enumerates every state/event pair and fails on an unclassified pair or an accepted illegal transition; current state derived from write-once record inputs, never a status file | VERIFIED | `src/hayes_verify/run_service_lifecycle.py`: nine states, `LEGAL_TRANSITIONS` a hand-written 12-pair literal, `derive_state` a fold over a tuple. `tests/test_run_service_lifecycle.py::test_every_ordered_state_pair_is_classified` (81 pairs, independent `classify_pair` rule), `::test_the_totality_check_fires_on_a_planted_unclassified_and_a_planted_accepted_pair` (planted extra state -> 19 unclassified; planted `(CONSUMED, BLOCKED)` -> accepted_illegal; removed legal pair -> refused_legal), `::test_the_legal_set_is_the_twelve_ruled_pairs` (AST: no loop/comprehension), `::test_state_is_a_fold_over_the_entered_states` (no `status` name in module). No status file is possible: closure is exactly `{__future__, typing}` with `dynamic == []` (`test_run_service_gates.py::test_lifecycle_module_closure_is_exactly_future_and_typing`). |
| 5 | Every new module has a network-import gate and a purity gate created in the same plan as the module; named pin tests prove AA4 sealed-record schema, `aa4_*`, and certified demo1a/1b/2/3 code byte-unchanged; each gate fails on a planted violation | VERIFIED | Same-commit creation confirmed by `git show --name-status`: `1309144b78` adds `run_service_lifecycle.py` + `tests/test_run_service_gates.py`; `02a22c5732` adds `run_service_request.py` + `tests/test_run_service_request_gates.py`. Planted violations: `::test_the_purity_gate_fires_on_planted_impure_modules`, `::test_the_network_sweep_fires_on_planted_violations` (direct, aliased, local, transitive, dynamic), `::test_the_exact_set_check_fires_on_planted_impure_modules`, `::test_the_request_module_is_in_the_swept_set` (planted socket). Pins: `tests/test_run_service_pins.py` (45 files by glob + 2 named, blob compare at `ba327723bc`, completeness leg, in-memory planted drift). Independent: `git diff --stat ba327723bc HEAD` over the pinned set prints 0 lines; only 4 src/schema files added since the opening commit, all `run_service_*`. |

**Score:** 5/5 truths verified

Developer-ruled items named in the goal (identity model D41-01/02, state vocabulary D41-09/10, module names and count D41-13, tripwire bump D41-13 + P41-01, pin count P41-02) are recorded in `41-DISCUSSION-LOG.md` with verbatim selections, committed at `fe94cdbeed` and `1c229f0dee`. The tripwire diff (`tests/test_demo1a_profile_boundaries.py`) is exactly 52 -> 54, two names added to `new_since_phase_23`, `== 35` untouched, one docstring paragraph citing the ruling (numstat 9/2 then 2/1).

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/run_service_lifecycle.py` | Pure total table + fold | VERIFIED | 81 lines; imported by lifecycle and gate tests |
| `src/hayes_verify/run_service_request.py` | Stages 1-3, identity, evaluate_request | VERIFIED | 454 lines; closure exactly `{__future__, typing, json, hashlib, re, datetime}`; no first-party import |
| `schemas/run_service_request.schema.json` | Closed Draft 2020-12 request schema | VERIFIED | closedness helpers empty; agreement test vs hand checks |
| `schemas/run_service_authorization.schema.json` | Closed authorization schema | VERIFIED | record_kind `RUN_SERVICE_AUTHORIZATION`; no `AUTHORIZATION_OF_RECORD` (grep 0) |
| `tests/test_run_service_pins.py` | D41-15/P41-02 pins | VERIFIED | 6 tests, no literal blob list, no process spawn |
| `tests/test_run_service_gates.py`, `tests/test_run_service_request_gates.py` | Purity + network gates | VERIFIED | helpers imported, not copied |
| `tests/test_run_service_lifecycle.py`, `tests/test_run_service_request.py`, `tests/test_run_service_authorization.py` | Behaviour tests | VERIFIED | all green |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `evaluate_request` | stages 1 -> 2 -> 3 | ordered calls | WIRED | `run_service_request.py:443-454`; `::test_stages_run_in_the_ruled_order` |
| `_first_refusal` | predicate functions | `globals()[name]` lookup | WIRED | enables in-memory disarm; `::test_every_*_code_has_exactly_one_load_bearing_leg` |
| gate tests | `assert_pure` / `import_closure` / `network_reach_problems` | import from `test_aa4_launcher_purity` / `test_demo2_layer_confinement` | WIRED | `::test_the_helpers_are_imported_not_copied` |
| network sweep | every `run_service_*.py` | glob | WIRED | both modules in swept set |
| `derive_state` | Phase 42 event log | tuple of entered states | N/A this phase | Integration point for Phase 42 |

### Data-Flow Trace (Level 4)

Not applicable: pure library functions with no rendered or persisted data. Constant injection traced instead: `APPROVED_PROFILE_DIGEST`, `APPROVED_CONTROL_IDS`, `CONFIRMED_EMS_COMMIT`, `CONFIRMED_AUTHORITY_BLOB`, `AUTHORITY_PATH` are each tested equal to their source of record by `::test_injected_constants_equal_their_sources`.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Seven phase files green | `./.venv/Scripts/python.exe -m pytest <6 test_run_service_*.py> tests/test_demo1a_profile_boundaries.py -q -p no:cacheprovider` | `126 passed in 11.24s`, exit 0 (123 orchestrator count + 3 CR41-01 cases) | PASS |
| Per-field codes, SC2/SC3 paths, fold split | in-memory script in the session scratchpad, importing from `src/hayes_verify` (path confirmed) | all expected codes; `derive_state(... CONSUMED, BLOCKED)` is None, `... CONSUMED, FAILED` is FAILED | PASS |
| Pinned set unchanged | `git diff --stat ba327723bc HEAD -- <5 globs> <2 named>` | 0 lines | PASS |
| `pyproject.toml`, `.gitignore`, `conftest.py` unedited | `git diff --stat ba327723bc HEAD -- ...` and `git diff --quiet` | empty / EXIT=0 | PASS |

### Probe Execution

Not applicable: the phase declares no `probe-*.sh`.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| SVC-01 | 41-03 | Closed request schema; each bound field missing/empty refused with its own code | SATISFIED | Truth 1 |
| SVC-03 | 41-03 | Profile and control set validated before any side effect, own code | SATISFIED | Truth 2 |
| SVC-04 | 41-04 | Five distinct authorization codes; EMS authority never read as run authorization | SATISFIED | Truth 3 |
| SVC-05 | 41-01, 41-02, 41-03 | Network + purity gates in the same plan; named pin tests | SATISFIED | Truth 5 |
| LIFE-01 | 41-02 | Declared states and transitions; illegal refused; state derived from write-once records | SATISFIED | Truth 4 |

All five IDs in the plans match exactly the five REQUIREMENTS.md maps to Phase 41. No orphaned requirement. No REQUIREMENTS.md box was ticked by this verifier.

### CLAUDE.md threat-model rule audit

Parsed the LAST `<threat_model>` block of each plan, excluding the block itself when resolving names. **58 rows parsed (non-zero), 52 `mitigate`, 6 `accept` (each with a rationale).** Every `tests/...::name` reference in a `mitigate` row (including `::name` continuations, which inherit the preceding file) resolves to a `def name(` in that file: 0 missing. Rows whose check is a command rather than a test:

- T-41-14 (x4): `git show --name-status --format= HEAD` per commit. Re-checked independently over all seven phase commits: each lists only its plan's named paths.
- T-41-20 (x2): tripwire numstat `9 2` (`1309144b78`) and `2 1` (`02a22c5732`). Re-checked: match.
- T-41-32: module numstat 0 removed lines. Re-checked: `164 0` at `8c093f6f78`.
- T-41-33: `AUTHORIZATION_OF_RECORD` absent from the schema, `FIXTURE-NOT-A-GRANT-` grep 0. Re-checked: both 0.
- T-41-25: `re.compile|.now(|utcnow|.today(|time.time` grep 0 in the module. Re-checked: 0.
- T-41-34: names the Task 3 affected-sweep command plus a membership check against `EXPECTED_FAILED_IDS` (exists, `scripts/suite_shard_tools.py:249`) with assertion `UNEXPECTED []` / `ERRORS []`. My regex first flagged this row as "no named check"; on reading it does name a command and its assertion, and the 41-04 SUMMARY records `UNEXPECTED []`, `ERRORS []`. I did not re-run the 77-minute sweep (per instruction); the result is the executor's record, which the orchestrator also cited.

No violation of the rule found.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (phase src/tests/schemas) | - | TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER | none found | - |
| `src/hayes_verify/run_service_request.py` | 250-252 | `check_profile_and_control_set` does not itself check `authority_path` (WR41-01) | Warning (open) | No fail-open through `evaluate_request`: confirmed in memory, a wrong path is refused at stage 1 (`SVC_EMS_AUTHORITY_PATH_INVALID`) while the stage-2 function called directly returns None |
| `src/hayes_verify/run_service_request.py` | 272-299 | URL case and `.git` variants produce different identities (WR41-02) | Warning (open) | Contract question for Phase 44 idempotency |
| `tests/test_run_service_authorization.py` | 114 | `HAND_STRICTER_THAN_SCHEMA` lists only Feb 30 (WR41-03) | Warning (open) | No fail-open; the declared set is incomplete |
| `tests/test_run_service_authorization.py` | 390-403 | Inverted or zero-length window pinned as EXPIRED, not MALFORMED (WR41-04) | Warning (open) | Unruled behaviour, pinned by test |

CR41-01 (critical, test gap) is fixed additively at `25140402d3` (+20 / -0 lines, test file only). IN41-01..07 stay open as information. IN41-04 and IN41-07 are contracts Phases 42 and 44 must honour.

### Disclosures

- **Full governed suite not run.** The six-serial-shard full suite (~5.5 h) was not run in this phase. `41-VALIDATION.md:24` makes it the developer's decision. This report does not count it as passed.
- **Phase-gate affected sweep.** Run by the 41-04 executor, not by this verifier: `4 failed, 1584 passed in 4605.38s`. All four failures are in `EXPECTED_FAILED_IDS`: 2 `test_demo0_summary` live-EMS-HEAD provenance and 2 `test_demo0_terminal_determinism` 180 s timeouts. I did not re-run it, as instructed.
- **What this verifier re-ran.** The seven phase files (126 passed), an in-memory behaviour script, the threat-row audit script and the git pin/numstat checks. The scripts live in the session scratchpad, outside the repository.
- **Working tree.** The working tree carries about 268 porcelain entries of unrelated Wave 2D and pending-developer work (for example `M CLAUDE.md`, `M tests/demo3_run_request_draft.py`). None of it is Phase 41's, and none of it touches the pinned set or the `run_service_*` surface.

### Human Verification Required

#### 1. Rule on WR41-01..04

**Test:** Read `41-REVIEW.md` and `41-REVIEW-DISPOSITION.md`, then record a disposition for each warning.
**Expected:** Each warning is accepted, deferred to a named phase, or scheduled for a fix.
**Why human:** These are contract and pinned-constant decisions, and no ruling exists for any of them.

#### 2. Decide on the governed full suite

**Test:** Choose whether to run the six-shard full suite before closing the phase.
**Expected:** A recorded result, or a recorded decision not to run it.
**Why human:** `41-VALIDATION.md` reserves this decision for the developer.

### Gaps Summary

No success criterion failed. All five roadmap success criteria and all five requirement IDs are backed by code and by named tests that pass now. Each gate is shown to fire on a planted violation, and the certified pinned set is byte-unchanged since `ba327723bc`. The status is human_needed, not passed, for two reasons. Four code-review warnings are open and unruled. The governed full suite has not been run, and its run is the developer's decision.

---

_Verified: 2026-10-18_
_Verifier: Claude (gsd-verifier)_

## Human verification resolved (2026-10-18, appended by the orchestrator)

Both items above are resolved. Everything earlier in this report is unchanged.

1. **WR41-01..04 ruled** by the developer at the orchestrator's own AskUserQuestion, one question per
   call, recorded verbatim in `41-RULINGS-WR.md` (c78276808f). WR41-01 is fixed at c295c2396f.
   WR41-02 is deferred to Phase 44. WR41-03 is declared at 8fbc6ab2df (test-only). WR41-04 is
   accepted as EXPIRED. The applied evidence is in `41-REVIEW-DISPOSITION.md` (a353365f67).
2. **Governed six-shard full suite run** at the developer's instruction, frozen at a353365f67:
   7336 passed, 13 failed, 1 skipped of 7350. The collection check and the union check both print
   `PROBLEMS 0`, the failed set equals the thirteen `EXPECTED_FAILED_IDS`, and the slowest shard ran
   2094.80 s. The record is `41-FULL-SUITE.md`. `measure-record` was not run, so the Phase 40
   measurement and the manifest are unchanged.

The two post-verification code changes (c295c2396f src+test, 8fbc6ab2df test) are inside the
full-suite frozen commit. Criteria 1-5 remain VERIFIED. Status: passed.
