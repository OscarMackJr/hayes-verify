---
phase: 02-ctrl-039-live-runtime-frozen-binding
plan: 03
subsystem: runtime
tags: [governed-envelope, frozen-binding, ctrl-039, protocol-seam, namedtuple]
dependency-graph:
  requires:
    - "schemas/aa4_ctrl039_target_binding.json (plan 02-01) -- the committed frozen tuple + reviewer identity"
    - "schemas/aa4_governed_result.schema.json's widened check enum (plan 02-01)"
    - "hayes_verify.aa4_git_object_provider.GitObjectSnapshotProvider (plan 02-02) -- the seam's real implementation, injected at call time, never imported"
  provides:
    - "src/hayes_verify/aa4_live_runtime.py -- the pure CTRL-039 runtime: frozen constants, fifteen-code reason vocabulary, four checks, two distinct frozen types, and the governed envelope"
    - "build_ctrl039_runtime_binding -- the six-keyword-only-parameter public entry point"
    - "GitObjectProvider / OperatorIdentityProvider / EvidenceDispatcher Protocol seams"
    - "FrozenTargetBinding / LiveEnvironmentSource / EvidenceRequest field-disjoint NamedTuple types"
  affects:
    - "plan 02-04 (behavioural fixture suite imports every RUNTIME_* constant, PRIMARY_REASON_PRECEDENCE, and build_ctrl039_runtime_binding by name)"
    - "plan 02-05 (structural gates: import-closure purity, no-target-literal sweep, build-function-signature check)"
tech-stack:
  added: []
  patterns:
    - "typing.NamedTuple for field-disjoint frozen types, chosen over dataclasses (not import-allowlisted) and over dict (trivially substitutable)"
    - "exact type() identity guards (not isinstance) so a same-shaped anonymous tuple cannot substitute for a frozen type"
    - "reconstruction-code propagation parameter (reconstruction_codes, defaulted to ()) so a binding failure surfaces through revision_match and identity_collision instead of a silent pass"
key-files:
  created: []
  modified:
    - src/hayes_verify/aa4_live_runtime.py
decisions:
  - "reconstruct_frozen_target_binding's own detail dict is reused unchanged as the 'binding' merge-target detail in build_ctrl039_runtime_binding's additive merge, alongside the tuple_reconstruction check's own identically-valued entry -- two distinct check-name keys over the same evidence object, satisfying the 'more than one check keeps its own evidence' requirement without inventing new content"
  - "live_source envelope sub-dict is derived from live_environment_source's own attributes only when type(live_environment_source) is LiveEnvironmentSource; otherwise None/empty defaults, since the request_method check already names the substitution refusal by its own code"
metrics:
  duration: 20min
  tasks_completed: 3
  files_changed: 1
  completed: 2026-08-28
---

# Phase 2 Plan 3: CTRL-039 Live Runtime Summary

Wrote `src/hayes_verify/aa4_live_runtime.py`: a two-import-statement, never-raising governance
module that reconstructs the frozen CTRL-039 target binding exclusively from a committed Git
blob handed over by an injected seam, keeps a live environment source structurally unable to be
confused with that binding, and emits one of four named governed stops (or none) into the shared
D-15 envelope.

## What Was Built

**Task 1 — Module skeleton.** The two-statement import block (`from __future__ import
annotations`; `from typing import Final, NamedTuple, Protocol`), nine frozen identity/shape
constants (`MODULE_NAME`, `SCHEMA_VERSION`, `MODE`, `CONTROL_IDENTITY`, `LIVE_SOURCE_IDENTITY`,
`BINDING_SOURCE_REF`, `PERMITTED_EVIDENCE_METHODS`, `CHECK_NAMES`, `TARGET_TUPLE_FIELDS` — none a
narrative-sourced target value), the fifteen `RUNTIME_*` reason codes each equal to its own name
(D-16), the fourteen-entry `PRIMARY_REASON_PRECEDENCE` tuple, `ALL_REASON_CODES`, `_MESSAGES` /
`_message`, three `Protocol` seams (`GitObjectProvider`, `OperatorIdentityProvider`,
`EvidenceDispatcher`), three field-disjoint `NamedTuple` types (`FrozenTargetBinding`,
`LiveEnvironmentSource`, `EvidenceRequest`), and the two constructors
(`build_live_environment_source`, `build_evidence_request`) plus the two exact-type substitution
guards (`describe_frozen_target_binding`, `describe_live_environment_source`).

**Task 2 — Provider call sites and the four checks.** `_call_git_object_provider` /
`_call_operator_identity_provider` clone the launcher's never-raise `try`/`except Exception as
exc: # noqa: BLE001` + `isinstance(result, dict)` shape exactly. `reconstruct_frozen_target_binding`
classifies in four ordered steps (provider failure → artifact absent from `HEAD` → artifact
unparsable → worktree drift), never substituting a placeholder tuple on failure and building the
real `FrozenTargetBinding` from the committed blob even when drift fires, because `HEAD` is the
source of record (D2-03). `_check_revision_match`, `_check_request_method`, and
`_check_identity_collision` implement the three remaining named stops: case/whitespace-insensitive
revision comparison that never restates the frozen revision, case-sensitive `GET`-only method
membership, and case-insensitive/whitespace-trimmed identity collision with its own
could-not-verify code for a malformed operator identity (D2-14) ranked above the collision code
in `PRIMARY_REASON_PRECEDENCE`. `_validate_provenance` is a direct clone of the launcher's
provenance coercion.

**Task 3 — Envelope assembly.** `build_ctrl039_runtime_binding` takes exactly six keyword-only
parameters (`git_object_provider`, `operator_identity_provider`, `live_environment_source`,
`evidence_request`, `supplied_revision`, `provenance`) — none of which can carry any element of
the target tuple. Every check is evaluated unconditionally; reconstruction codes are threaded
into `_check_revision_match` and `_check_identity_collision` via their `reconstruction_codes`
parameter so a reconstruction failure surfaces in all three related checks rather than a silent
pass. The additive `detail_by_code` merge (`_merge_detail`, `setdefault`/`setdefault`, never
assignment) keys per-check evidence by check name and additionally merges reconstruction detail
under `"binding"` and provenance detail under `"provenance"`. `reasons` is built by iterating
`PRIMARY_REASON_PRECEDENCE`, so ordering is structural. The function never calls
`live_environment_source` or any dispatcher on any path.

## The Fifteen Reason Codes (precedence position)

Could-not-verify group (1–10, each outranks every code below it):

1. `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`
2. `RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE`
3. `RUNTIME_GIT_OBJECT_RESULT_MALFORMED`
4. `RUNTIME_OPERATOR_IDENTITY_MALFORMED`
5. `RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD`
6. `RUNTIME_BINDING_ARTIFACT_UNPARSABLE`
7. `RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED`
8. `RUNTIME_EVIDENCE_REQUEST_MALFORMED`
9. `RUNTIME_SUPPLIED_REVISION_MALFORMED`
10. `RUNTIME_PROVENANCE_MALFORMED`

Verified-and-failed group (11–14, ranked below every code above):

11. `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT`
12. `RUNTIME_TARGET_REVISION_MISMATCH`
13. `RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED`
14. `RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION`

Outside the precedence tuple (never emitted by `build_ctrl039_runtime_binding`; returned only by
`describe_frozen_target_binding` on substitution refusal):

15. `RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED`

## The Four Check Names

`tuple_reconstruction`, `revision_match`, `request_method`, `identity_collision` — added to
`schemas/aa4_governed_result.schema.json`'s `check` enum by plan 02-01, consumed here in exactly
this order in every `checks[]` array.

## Public Surface

Six public functions/constructors plus `build_ctrl039_runtime_binding`:

- `build_ctrl039_runtime_binding(*, git_object_provider, operator_identity_provider, live_environment_source, evidence_request, supplied_revision, provenance) -> dict`
- `reconstruct_frozen_target_binding(git_object_provider) -> tuple[FrozenTargetBinding | None, list[str], dict]`
- `build_live_environment_source(dispatcher: EvidenceDispatcher | None = None) -> LiveEnvironmentSource`
- `build_evidence_request(method: object, path: object) -> EvidenceRequest`
- `describe_frozen_target_binding(value: object) -> dict`
- `describe_live_environment_source(value: object) -> dict`

Three types with their field lists (pairwise-disjoint, verified in Task 1):

- `FrozenTargetBinding`: `repository_registry_identity`, `repository_identity`,
  `immutable_repository_revision`, `scope`, `reviewer_identity`, `binding_source_path`,
  `binding_source_ref`
- `LiveEnvironmentSource`: `source_identity`, `control_identity`, `permitted_methods`,
  `dispatcher_supplied`
- `EvidenceRequest`: `method`, `path`

## Verification Results

- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_live_runtime.py` → clean, after
  every task.
- Full suite: 175 → 175 passed throughout (no new tests in this plan; plan 02-04 adds the
  behavioural suite).
- Import-closure AST check: exactly 2 import statements, top-level packages `{'__future__',
  'typing'}` — re-verified after every task.
- Forbidden-call AST sweep: empty set, after every task.
- No module-level mutable `Dict`/`List`/`Set` assignment: confirmed.
- Real end-to-end reconstruction against the committed artifact (`schemas/aa4_ctrl039_target_binding.json`)
  produced a `FrozenTargetBinding` with a 40-character revision and zero codes.
- Provider-failure, non-dict-result, and empty-dict-result paths each yielded their own
  single-element code list; none raised.
- Three-snapshot drift criterion (`worktree_matches_head` `True`/`False`/absent) yielded `[]`,
  `['RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT']`, `['RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT']`,
  with a real `FrozenTargetBinding` carrying the stub's own revision in both non-clean cases.
- `"get"` refused, `"GET"` accepted, `"POST"` refused (case-sensitivity control), with `"GET"`
  proving non-vacuity.
- Operator-identity malformation (`{}`) → `RUNTIME_OPERATOR_IDENTITY_MALFORMED`; `"  JO2082 "` →
  collision; `"someone-else"` → `[]`; malformed ranks above collision in
  `PRIMARY_REASON_PRECEDENCE`.
- Revision: `None` → `RUNTIME_SUPPLIED_REVISION_MALFORMED`; `'b'*40` → mismatch; `'A'*40` (case-
  differing match) → `[]`, and the match detail does not contain the frozen lowercase revision
  string.
- Seven adversarial values (`None, 0, '', [], {}, object(), (1, 2)`) driven through every public
  and check function raised nothing.
- A compliant `build_ctrl039_runtime_binding` call produced a schema-valid `READY_STATIC` record
  (`Draft202012Validator` against `schemas/aa4_governed_result.schema.json`) with `checks` in
  `tuple_reconstruction, revision_match, request_method, identity_collision` order.
- A `POST` request produced a schema-valid `BLOCKED` record with
  `primary_reason == 'RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED'`.
- Three simultaneous stops (malformed operator identity + mismatched revision + refused method)
  resolved `primary_reason` to the could-not-verify `RUNTIME_OPERATOR_IDENTITY_MALFORMED` (D-11).
- The build function's signature is exactly the six documented keyword-only parameters; none
  names a tuple element.
- Zero dispatcher invocations across four evidence-request methods (`GET`, `POST`, `get`,
  `DELETE`) with a call-recording dispatcher injected.
- The additive merge proved non-last-write-wins: `RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD`'s
  detail carries four check-name keys (`binding`, `identity_collision`, `revision_match`,
  `tuple_reconstruction`).
- A produced record's `json.dumps` lowercased form contains none of `oscarmackjr`, `bluto`,
  `controlled_non_production`, `jo2082`.
- `git diff --quiet -- pyproject.toml` → exit 0 (byte-unchanged, zero packages installed).

## Deviations from Plan

None — plan executed exactly as written. All three tasks matched their `<action>` specifications
and every named acceptance criterion passed on first attempt. The one point of genuine discretion
the plan left open — the exact shape of each check's returned `detail` dict, and the exact shape
of `reconstruct_frozen_target_binding`'s own detail — was resolved as documented in this
frontmatter's `decisions` list, consistent with the plan's explicit instruction that check details
"record outcomes and comparison rules, never the compared values" (D2-30) and are otherwise
Claude's Discretion.

## Threat Model Enforcement Check

Per this plan's own `<threat_model>`, every `mitigate` row names an executable check. This plan's
own verify commands are that check for eleven of them (T-2-09, T-2-27, T-2-10, T-2-11, T-2-28,
T-2-12, T-2-13, T-2-29, T-2-30, T-2-31, T-2-32, T-2-SC); all were run above and passed. The
remaining named enforcing tests (`test_runtime_import_closure_is_allowlisted`,
`test_no_target_literal_in_runtime_module`, `test_dispatcher_is_never_invoked`,
`test_primary_reason_precedence_is_frozen`, `test_binding_and_live_source_are_not_interchangeable`,
`test_git_object_provider_exception_is_converted`, `test_artifact_drift_between_head_and_worktree_blocks`,
`test_unrelated_repository_dirt_is_not_a_stop`) are created by plans 02-04 and 02-05, as the
threat register's own Mitigation Plan cells state; this plan does not create them and does not
claim to.

## Self-Check: PASSED

- FOUND: src/hayes_verify/aa4_live_runtime.py
- FOUND: commit d1ab68acb6 (Task 1)
- FOUND: commit f5a3ceb7a8 (Task 2)
- FOUND: commit e5c47ed769 (Task 3)
