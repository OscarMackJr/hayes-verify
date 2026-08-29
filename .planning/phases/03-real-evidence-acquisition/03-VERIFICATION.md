---
phase: 03-real-evidence-acquisition
verified: 2026-08-29T16:26:52Z
status: passed
score: 4/4 roadmap success criteria verified (6/6 requirement IDs satisfied)
overrides_applied: 0
---

# Phase 3: Real Evidence Acquisition Verification Report

**Phase Goal:** Operator can exercise a single governed evidence-acquisition surface —
static/fixture-only — that stamps provenance on every record, validates against the existing
contracts layer, never promotes evidence into the EMS authoritative set, and returns a governed
BLOCKED result (never an inferred PASS/FAIL) whenever an active, unexpired, attributable one-run
authorization is absent.

**Verified:** 2026-08-29T16:26:52Z
**Status:** passed
**Re-verification:** No — initial verification

**Interpreter binding confirmed:** `./.venv/Scripts/python.exe` resolves `hayes_verify` to
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (not the sibling worktree). All
commands below were run with this interpreter.

**Full suite:** `./.venv/Scripts/python.exe -m pytest -q` → **421 passed, 0 failed** (6.79s),
matching the count stated in `03-REMEDIATION.md`'s post-fast-forward measurement.

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | A fixture test proves every evidence record carries a provenance stamp and validates against the contracts-layer schema | ✓ VERIFIED | `test_records_validate_against_the_contracts_evidence_schema`, `test_every_record_carries_a_seven_key_contracts_provenance`, `test_evidence_provenance_and_envelope_provenance_are_distinct_shapes` all pass against a real `READY_STATIC` envelope built from committed fixtures (`_ready_static_envelope()`), through `aa4_evidence_contract.evidence_record_errors` — a loader over the frozen `contracts/schemas/` bundle, pinned by `test_evidence_schema_matches_the_contract_freeze_pin`. `scripts/validate_contract_bundle.py --root .` independently confirms `{"status": "PASS", "contract_count": 5, "errors": []}`. See WR-02 caveat below — narrows but does not invalidate this criterion for the delivered fixtures. |
| 2 | A fixture test proves the surface returns governed BLOCKED — never PASS/FAIL — for both "absent" and "expired" authorization | ✓ VERIFIED | `test_absent_authorization_is_a_tier_one_governed_stop` and `test_expired_authorization_yields_blocked_never_a_verdict` independently re-run (both PASS) against the real committed `AA4-BLUTO-ONE-RUN-002` record (`schemas/aa4_one_run_authorization.json`, `"status": "expired"`, confirmed by direct read). `test_absent_and_expired_are_distinct_reason_codes` proves the two causes are not collapsed. Structurally, the shared envelope schema's `state` enum is `["READY_STATIC", "BLOCKED"]` only (`schemas/aa4_governed_result.schema.json:23`) — PASS/FAIL is not a representable value, confirmed by direct schema read. |
| 3 | Code inspection confirms no call path promotes evidence into the EMS authoritative set, per `AUTHORITY.md` | ✓ VERIFIED (automated half + human checkpoint both discharged) | Automated: `test_no_phase_three_file_reaches_a_promotion_surface` (Gate B-1, AST-based, sweeps imports/calls/literals against `AUTHORITY.md:16`'s named boundary), `test_promotion_state_const_rejects_both_other_vocabulary_values`, `test_phase_three_network_capable_imports_are_confined` (Gate F-2) — all independently re-run, all PASS. Direct import inspection of all three phase modules confirms zero imports beyond `__future__`/`typing` (pure module) and `hashlib`/`json`/`pathlib`/`typing`/`jsonschema`/`referencing`/`collections.abc`/`datetime` (impure modules) — no `hayes_verify.orchestration`/`evaluators`/`evaluator_registry` import anywhere. Human half: the `checkpoint:human-verify gate="blocking"` in `03-08-PLAN.md` Task 3 was genuinely ruled by the developer on 2026-08-29, recorded verbatim in `03-08-SUMMARY.md` under `DEVELOPER RESPONSE (VERBATIM):` — all four inspection points closed ("Forbidden set is correct," "Evidence boundary is correct," "New module satisfies," "Keep promotion boundary as is"). Per this task's instructions this ruling is recorded as performed and satisfied, not re-litigated. `tests/test_aa4_real_evidence_checkpoint_record.py`'s classifier independently confirms `03-08-SUMMARY.md` classifies as `"RULED"` (verified by direct execution: `_summary_state(...)` → `RULED`), and CR-03's fix (below) confirms this classifier is not vacuously satisfiable by an empty response. |
| 4 | A fixture test proves the surface produces evidence only from local fixtures in static mode and makes zero network calls | ✓ VERIFIED | `test_every_record_source_is_a_declared_local_fixture` (Gate F-3) independently re-run, PASS — derives the declared fixture set from the filesystem (`EVIDENCE_FIXTURE_DIR.glob("evidence_*.json")`, independent of any module-declared list), runs the real `acquire_governed_evidence` path to `READY_STATIC`, and asserts every produced record's `source` field names a member of that independently-derived set, with a synthetic `github:...` negative control proving the check is non-vacuous. `test_phase_three_network_capable_imports_are_confined` (Gate F-2) independently re-run, PASS — AST-scans all Phase 3 files for `subprocess`/`socket`/`http`/`urllib`/`requests`/`httpx`/`ftplib`/`telnetlib`/`smtplib`/`asyncio`, none found; four synthetic per-family positive controls confirm the scanner itself works. |

**Score:** 4/4 ROADMAP success criteria verified; 6/6 requirement IDs (EVIDENCE-01..06) satisfied.

### Critical Findings Remediation (03-REVIEW.md → 03-REMEDIATION.md)

The post-execution code review found 3 Critical, 3 Warning, 1 Info issue. All three Criticals bore
directly on this phase's central invariant ("no evidence must ever produce an inferred PASS") and
have been independently reproduced by this verification, not merely trusted from the remediation
narrative:

| Finding | Independent reproduction (this verification) | Status |
|---------|-----------------------------------------------|--------|
| CR-01 — fixture `read_error` silently reported as clean `READY_STATIC` | Ran the exact pre-fix repro input (active authorization + evidence-provider seam returning `{"records": [], "record_validation_errors": [], "read_error": "JSONDecodeError"}`) directly against the checked-out module. Result: `state="BLOCKED"`, `primary_reason="EVIDENCE_FIXTURE_RESULT_MALFORMED"` — the invariant now holds. Code at `aa4_real_evidence.py:485-487` reads the `read_error` key exactly as `03-REMEDIATION.md` describes. Regression test `test_fixture_read_error_is_a_governed_stop_not_an_inferred_pass` re-run: PASS. | ✓ CLOSED |
| CR-02 — character-shape-only timestamp validation lets calendar-invalid values pass | Ran `module.normalize_utc_instant("9999-99-99T99:99:99+00:00")` directly: now returns `None` (matches `provider.normalize_utc_instant`'s rejection — no divergence). Also directly confirmed leap-year handling (`2024-02-29` accepted, `2023-02-29` rejected) and hour-24 rejection. Regression/extended parametrize tests re-run: PASS. | ✓ CLOSED |
| CR-03 — checkpoint gate satisfiable by an empty verbatim response | Ran the exact pre-fix repro text (`RULING_HEADING` + `VERBATIM_MARKER` + blank line + unrelated later `## Verification` heading with content) directly against the current `_summary_state` classifier: now returns `"DEFECT"` (was `"RULED"` pre-fix). Confirmed in the same run that the real `03-08-SUMMARY.md` (genuine non-empty ruling) still classifies as `"RULED"` — no false negative introduced. | ✓ CLOSED |

Commits `4c6469adb3` (CR-01), `900ecc7b10` (CR-02), `31c52ed4e9` (CR-03) all present in `git log`.

### Open Warnings (deliberately left unremediated — recorded, not treated as verification failures)

| Finding | Independently confirmed still present | Materiality assessment |
|---------|------------------------------------------|-------------------------|
| WR-01 — `CommittedAuthorizationSource` raises uncaught `ValueError` for an out-of-repo path | Confirmed: `_read_authorization_contract` (`aa4_fixture_evidence_provider.py:223`) still calls `_repository_relative(artifact_path)` before the existence check and outside any `try`/`except`. | Low — the class is never constructed with an out-of-repo path anywhere in the shipped code (`CommittedAuthorizationSource()`'s default resolves inside the repo); this is a latent robustness gap, not a reachable defect in the delivered surface. |
| WR-02 — whitespace-only `repository_path_or_url` passes both `_check_provenance_stamp` and contract conformance | Confirmed by direct call: `_check_provenance_stamp([{"evidence_id": "x", "provenance": {"repository_path_or_url": "   "}}], None)` returns `codes=[]` — no `EVIDENCE_PROVENANCE_STAMP_MISSING`. | **Bears directly on criterion 1's "carries a provenance stamp" claim, but does not currently invalidate it.** The two committed evidence fixtures (`evidence_workflow_ci.json`, `evidence_branch_protection.json`) that the surface actually reads carry genuine non-empty `repository_path_or_url` values — confirmed by `test_every_record_carries_a_seven_key_contracts_provenance` and this verification's independent record inspection. The gap is in the *check's own rigor*, not in the *fixtures currently delivered*: a future or hand-crafted fixture with a whitespace-only value would pass undetected. This is the same D-11 conflation pattern (key-presence vs. `.strip()`-non-emptiness) already fixed for `granted_to` elsewhere in the same file, left open here by explicit developer scope decision (`03-REMEDIATION.md`: "WR-01, WR-02, WR-03, and IN-01 are unchanged... as scoped by the developer"). Recommend closing in a future gap-closure or Phase 5 pass, but it is not a phase-goal blocker today. |
| WR-03 — `GovernedProvenanceProvider` failures collapse three distinct causes into one reason code | Confirmed: `_call_governed_provenance_provider` still reports `EVIDENCE_PROVENANCE_MALFORMED` for both "provider raised" and "provider returned non-dict." | Low — does not change the governed outcome (still blocks in all three cases); purely a diagnostic-granularity inconsistency versus the module's own stated D3-10 discipline elsewhere. |
| IN-01 — bare `"fixture:"` prefix accepted with empty remainder | Confirmed: `_check_evidence_source` (`aa4_real_evidence.py:684`) still uses bare `source.startswith(_FIXTURE_SOURCE_PREFIX)` with no non-empty-remainder check. | Very low — the real `FixtureEvidenceSource` always appends a genuine relative path; unreachable via the shipped provider. |

None of WR-01/02/03/IN-01 are must-have gaps under this phase's ROADMAP success criteria. They are
recorded here as known open debt per the task instructions, not omitted.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/aa4_real_evidence.py` | Pure decision module, zero-argument seams, governed envelope | ✓ VERIFIED | Import closure confirmed `{__future__, typing}` only (`test_real_evidence_import_closure_is_allowlisted` PASS; direct import-statement inspection confirms). Contains `acquire_governed_evidence`, the five named checks, CR-01/CR-02 fixes present and independently reproduced. |
| `src/hayes_verify/aa4_fixture_evidence_provider.py` | Impure module: fixture reads, clock, digests, contracts-shaped provenance | ✓ VERIFIED | Imports confirmed filesystem/schema-only (`hashlib`, `json`, `datetime`, `pathlib`, `typing`, own contract module) — no network-capable import. `FixtureEvidenceSource`, `CommittedAuthorizationSource`, `GovernedProvenanceSource` all present and exercised by real tests. |
| `src/hayes_verify/aa4_evidence_contract.py` | Contracts validator: loader over frozen schemas, no parallel schema | ✓ VERIFIED | Imports `jsonschema.Draft202012Validator` and `referencing.Registry/Resource` over `contracts/schemas/` — confirmed by direct import read and `scripts/validate_contract_bundle.py --root .` PASS (5 contracts, 0 errors). |
| `schemas/aa4_one_run_authorization.json` | Committed record of `AA4-BLUTO-ONE-RUN-002` | ✓ VERIFIED | Read directly: `"status": "expired"`, `"granted_to": null`, `"consumed": false` — matches the real-world current state the ROADMAP criterion 2 requires. |
| Behavioural/structural test suites (9 test files under `tests/`) | One dedicated test per governed stop plus structural gates | ✓ VERIFIED | 421/421 passing; key tests for every ROADMAP criterion independently re-run above, not merely trusted from SUMMARY counts. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `acquire_governed_evidence` | `aa4_evidence_contract.evidence_record_errors` | schema validation of every produced record | ✓ WIRED | `test_records_validate_against_the_contracts_evidence_schema` runs the real path and asserts zero errors per record; independently re-run, PASS. |
| `acquire_governed_evidence` | `FixtureEvidenceSource` / `CommittedAuthorizationSource` / `GovernedProvenanceSource` | four injected zero-argument seams | ✓ WIRED | `test_every_seam_call_signature_is_zero_argument`, `test_fixture_provider_is_never_invoked_when_authorization_blocks` (precedence honored — fixture provider is genuinely skipped, not merely ignored, when authorization blocks) both re-run, PASS. |
| Phase 3 modules | `hayes_verify.orchestration` / `evaluators` / `evaluator_registry` (forbidden promotion surfaces) | none — deliberately absent | ✓ CONFIRMED ABSENT | Direct import-statement inspection of all three modules; `test_no_phase_three_file_reaches_a_promotion_surface` (AST-based, non-vacuous by its own positive/negative control) re-run, PASS. |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| EVIDENCE-01 | 03-01, 03-04, 03-05, 03-06, 03-08 | Single governed surface stamps provenance on every record | ✓ SATISFIED | Criterion 1 evidence above. |
| EVIDENCE-02 | 03-02, 03-05, 03-06, 03-08 | Refuses to run without active/unexpired/attributable authorization | ✓ SATISFIED | `test_unattributable_authorization_is_named_distinctly`, `test_whitespace_only_grantee_is_unattributable`, `test_expired_authorization_yields_blocked_never_a_verdict` all re-run PASS. |
| EVIDENCE-03 | 03-01, 03-05, 03-06, 03-08 | Governed BLOCKED, never inferred PASS/FAIL | ✓ SATISFIED | Criterion 2 evidence above; structural schema enum confirmed. |
| EVIDENCE-04 | 03-03, 03-04, 03-06, 03-08 | Records schema-conformant against existing contracts layer | ✓ SATISFIED | Criterion 1/3 evidence above; contract freeze PASS. |
| EVIDENCE-05 | 03-05, 03-07, 03-08 | Never promotes evidence into EMS authoritative set | ✓ SATISFIED | Criterion 3 evidence above (automated + human checkpoint). |
| EVIDENCE-06 | 03-04, 03-07, 03-08 | Static mode: fixtures only, zero network calls | ✓ SATISFIED | Criterion 4 evidence above. |

No orphaned requirements — all 6 EVIDENCE-01..06 IDs appear in at least one plan's `requirements:`
frontmatter, and REQUIREMENTS.md's Phase 3 row for each maps cleanly to this phase.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| — | — | No `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER` markers found in any of the 9 Phase 3 source/test files | ℹ️ Info | Debt-marker gate clean. |
| `src/hayes_verify/aa4_real_evidence.py:653` | 653 | WR-02 — key-presence-only provenance-stamp check (open by design) | ⚠️ Warning | See WR-02 materiality assessment above; does not invalidate criterion 1 for delivered fixtures. |
| `src/hayes_verify/aa4_fixture_evidence_provider.py:223` | 223 | WR-01 — unguarded `.relative_to()` before existence check (open by design) | ⚠️ Warning | Unreachable via shipped provider construction; latent robustness gap only. |
| `src/hayes_verify/aa4_real_evidence.py:414-423` | 414-423 | WR-03 — collapsed reason codes for one of four seams (open by design) | ℹ️ Info | Diagnostic granularity only; governed outcome unaffected. |
| `src/hayes_verify/aa4_real_evidence.py:684` | 684 | IN-01 — bare prefix check with no non-empty remainder (open by design) | ℹ️ Info | Unreachable via shipped provider. |

All four are pre-existing, explicitly documented, developer-scoped-open items from
`03-REVIEW.md`/`03-REMEDIATION.md` — not newly discovered by this verification, and none blocks a
ROADMAP success criterion.

### Documentation Drift (non-blocking, informational)

`.planning/ROADMAP.md`'s Phase 3 checkbox (`- [ ]`) and Progress table
(`3. Real Evidence Acquisition | 7/8 ... | Blocked on checkpoint (03-08 Task 3) | -`) both still
reflect the pre-checkpoint, pre-remediation state and predate the developer's 2026-08-29 ruling and
the subsequent CR-01/02/03 fixes. This is a stale-documentation finding, not a code or goal-
achievement gap — the underlying code and test evidence are current and green. Recommend the
orchestrator update ROADMAP.md's Phase 3 checkbox/progress row alongside this verification's commit.

### Human Verification Required

None. The one blocking human checkpoint this phase requires (ROADMAP criterion 3's inspection of
the promotion boundary) has already been genuinely performed and recorded verbatim by the developer
on 2026-08-29 in `03-08-SUMMARY.md`, and is not re-litigated per this verification's instructions.
No other `checkpoint:human-verify` or deferred `<human-check>` items exist anywhere in the phase's
plans.

### Gaps Summary

No gaps block phase-goal achievement. All four ROADMAP success criteria are independently
reproduced against the checked-out code (not merely trusted from SUMMARY narrative), the three
Critical review findings are confirmed fixed by direct reproduction of both the pre-fix defect and
the post-fix correction, the blocking human checkpoint has a genuine non-fabricated ruling, and the
full suite is green (421 passed, 0 failed). Four Warning/Info findings (WR-01, WR-02, WR-03, IN-01)
remain open by explicit developer scope decision; WR-02 narrows but does not invalidate criterion
1's provenance-stamp guarantee for the fixtures this phase actually delivers, and is flagged for a
future closure pass rather than treated as a blocker. ROADMAP.md's own Phase 3 checkbox/progress row
is stale and should be updated to reflect this passing verification.

---
_Verified: 2026-08-29T16:26:52Z_
_Verifier: Claude (gsd-verifier)_
