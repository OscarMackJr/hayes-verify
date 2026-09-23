---
phase: 25-deterministic-collectors-evaluators
verified: 2026-09-23T12:54:31Z
status: human_needed
score: 3/3 must-haves verified
overrides_applied: 0
human_verification:
  - test: "Confirm the 'developer ruling 2026-09-23' cited in deferred-items.md (DI-25-04 / WR-02) and its IN-02 sibling (DI-25-05) for deferring code-review Warning/Info findings was an actual interactive ruling, not an agent-authored record of a ruling that was not given."
    expected: "Either a verbatim developer selection (in the style D25-01..07 use) exists somewhere in the session record, or the developer confirms verbatim here that the deferral was theirs."
    why_human: "CLAUDE.md's Human Checkpoints rule forbids an agent recording a ruling that was not given. Unlike D25-01..07, which each quote the developer's verbatim AskUserQuestion selection, deferred-items.md's DI-25-04/DI-25-05 entries assert 'developer ruling 2026-09-23' with no verbatim quote or reference to an interactive session anywhere in the phase's files. The technical rationale for deferring both (upstream uniqueness gate for WR-02, genuine design ambiguity for IN-02) is sound and independently checkable by code inspection — that part is not in question — but the *authorization* to defer rather than fix is not itself independently verifiable from the tree. This does not block EVALUATE-01/02/03 (WR-02/IN-02 are code-review Warning/Info items, not roadmap success criteria), so it is raised as a governance question rather than a phase blocker."
---

# Phase 25: Deterministic Collectors & Evaluators Verification Report

**Phase Goal:** Collectors and evaluators run deterministically over the approved profile's
controls, consuming evidence only through Phase 24's provider seam, and every governed
evidence-quality outcome is fail-closed and proven RED-first rather than assumed.

**Verified:** 2026-09-23T12:54:31Z
**Status:** human_needed
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths (Roadmap Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Collectors and evaluators run deterministically over the approved profile's controls, consuming evidence only through the Phase 24 seam | ✓ VERIFIED | `demo1a_control_collectors.assemble_control_evidence` calls `acquisition.acquire_repository_evidence` exactly once per run (`demo1a_control_collectors.py:433-438`), proven non-vacuous by `test_the_collectors_call_the_acquisition_seam_once_per_run`. Import boundary is a real, RED-observed AST check: `test_the_collector_direct_first_party_imports_are_the_declared_seam`, `test_the_collector_import_closure_is_allowlisted`, firing leg `test_the_import_set_check_fires_on_a_planted_stray_import` (RED quoted in 25-RED-OBSERVATIONS.md § 25-01 Task 1). Evaluator side mirrors this with `test_the_evaluator_import_closure_is_the_measured_set` / `test_the_evaluators_do_not_import_the_collectors_or_any_provider`. Determinism is a named check, not a claim: `test_two_runs_over_unchanged_fixtures_are_byte_identical`, with a genuine RED on the unsorted leg (`test_the_determinism_check_fires_on_an_unsorted_emission`, 25-RED-OBSERVATIONS.md § 25-03 Task 2). End-to-end demonstration `test_the_demo1a_run_stops_every_control_at_applicability` drives the real profile/seam/resolver and asserts 21 controls, 21 stops, `NO_CONTROL_RESOLVED`. |
| 2 | Missing, unsupported, conflicting and insufficient evidence each yield their own governed outcome; each proven RED-first; a named check proves none raises uncaught | ✓ VERIFIED | Four condition codes exist as named constants (`EVIDENCE_UNSUPPORTED`, `EVIDENCE_MISSING`, `EVIDENCE_CONFLICTING`, `EVIDENCE_INSUFFICIENT`, `demo1a_control_evaluators.py:126-129`), walked first-match-wins in the ruled D25-01 precedence order (`_EVIDENCE_QUALITY_CHECKS`, lines 184-189, verified to read UNSUPPORTED→MISSING→CONFLICTING→INSUFFICIENT). Each of the four has its own committed `_defective_` case and its own RED in 25-RED-OBSERVATIONS.md §§ 25-02 Task 2 (four sub-sections), each quoting the real failing assertion before the chain entry existed. Precedence itself has its own RED (`test_a_class_without_a_provider_yields_evidence_unsupported` / `test_unsupported_outranks_missing`, same section). The named "none raises uncaught" check is `test_no_governed_outcome_raises_uncaught` (`tests/test_demo1a_control_evaluators.py:576`), which discovers all `_defective_`-prefixed callables by name, pins their count, and drives every one through the public entry, asserting a result mapping and never an exception — confirmed present and substantive, not aspirational text. |
| 3 | Every per-control result carries machine-readable rationale citing the evidence-record IDs and eligibility conditions behind it | ✓ VERIFIED (closed by 25-04 gap closure) | `_control_result_of`'s `evidence_citations = sorted(set(usable_ids))` (`demo1a_control_evaluators.py:556-563`) is now exercised by `test_an_evidence_quality_result_cites_the_record_ids_it_considered` (`tests/test_demo1a_control_evaluators.py:1061`), added in a documented gap-closure pass (25-04 Task 1) after a requirement-coverage audit found the clause structurally unproven — confirmed by reading the schema (`schemas/demo1a_assessment_package.schema.json:235-247`): RESULT-02's `evidence_citations: {"minItems": 1}` fires only `if outcome in ["PASS", "FAIL"]`, which Phase 25 never emits, so the schema genuinely could not have caught an empty-citations bug. The RED for this closure (25-RED-OBSERVATIONS.md § 25-04 Task 1) is the ledger's sanctioned "neutralised check" form rather than a pre-existence RED, which is disclosed honestly in the ledger text itself rather than dressed up as a pre-existence RED. Eligibility-condition citation was already proven by the pre-existing 18 `condition_codes` assertions across the evaluator test module. |

**Score:** 3/3 truths verified.

### Deferred Items

None deferred to a later phase for the roadmap success criteria. (DI-25-01, DI-25-02, DI-25-03 are pre-existing, out-of-scope failures unrelated to this phase's own surface — see Anti-Patterns / Gaps Summary below. DI-25-04, DI-25-05 are code-review Warning/Info items explicitly deferred by the phase's own record; see Human Verification.)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1a_control_collectors.py` | `assemble_control_evidence`, `control_binding`, `CONTROL_BINDINGS`, 21 `collector_ems_ctrl_NNN` functions | ✓ VERIFIED | 460 lines. All 21 collector functions present (EMS-CTRL-009 through -079), each a one-line delegation to `_class_evidence_bundle`. `CONTROL_BINDINGS` cardinality enforced by `_require_binding_cardinality` (raises, not asserts — WR-01 fixed). |
| `src/hayes_verify/demo1a_control_evaluators.py` | `evaluate_control_evidence`, `evaluate_control`, `evaluate_every_control`, 21 `evaluator_ems_ctrl_NNN` functions, D25-01 precedence chain | ✓ VERIFIED | 919 lines. All 21 evaluator functions present. Precedence chain, D25-05 applicability gate (`_is_resolved_applicable`), D25-07 result builder (`_control_result_of`) all present and match the ruled decisions. |
| `tests/test_demo1a_control_collectors.py` | Import-set, binding-table, seam-call, no-raise, CR-01/WR-01 gap-closure tests | ✓ VERIFIED | 18 top-level tests. CR-01 fix test (`test_repository_missing_paths_do_not_reach_other_class_bundles`) and WR-01 fix test (`test_no_phase_twenty_five_module_carries_a_bare_assert`, `test_the_binding_cardinality_pin_rejects_a_short_and_a_long_table`) confirmed present and substantive. |
| `tests/test_demo1a_control_evaluators.py` | D25-01 chain tests, D25-06 RED-observation named checks, D25-05 gate tests, EVALUATE-03 citation test | ✓ VERIFIED | 36 top-level tests, including `test_no_governed_outcome_raises_uncaught` and the 25-04 gap-closure citation test. |
| `tests/test_demo1a_control_results_end_to_end.py` | Composed DEMO-1A run demonstration | ✓ VERIFIED | 4 top-level tests, including the 21-controls/21-stops/`NO_CONTROL_RESOLVED` demonstration and its non-vacuity proof. |
| `.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md` | Append-only RED ledger, ≥5 sections per D25-06 | ✓ VERIFIED | 14 dated sections (exceeds the 5-section floor), each with command, runner summary line, and verbatim failing assertion. Append-only property spot-checked: the IN-01 name-drift correction is recorded as a new appended note rather than an edit to the original section, exactly as the ledger claims. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `demo1a_control_collectors.assemble_control_evidence` | `demo1a_evidence_acquisition.acquire_repository_evidence` | one seam call per run, looked up as module attribute | ✓ WIRED | Confirmed at `demo1a_control_collectors.py:433`; call count proven by `test_the_collectors_call_the_acquisition_seam_once_per_run`. |
| `demo1a_control_evaluators.evaluate_control` | `demo1a_control_evaluators.evaluate_control_evidence` | delegates only when `_is_resolved_applicable(applicability)` is `True` | ✓ WIRED | Confirmed at `demo1a_control_evaluators.py:801-802`; non-vacuity of both branches proven by `test_an_unresolved_applicability_stops_before_the_evaluator` (0 calls) and `test_a_resolved_applicable_control_invokes_its_evaluator_exactly_once` / `test_the_invocation_counter_is_not_vacuous` (21 calls). |
| Collectors' `missing_paths` | Evaluators' `_missing_evidence` | class-scoped narrowing (CR-01 fix) | ✓ WIRED | `_class_evidence_bundle` narrows `missing_paths` to `_REPOSITORY_EVIDENCE_CLASS` only (`demo1a_control_collectors.py:269-274`); drift-guarded against the acquisition seam's own vocabulary by `test_the_repository_evidence_class_token_agrees_with_the_acquisition_seam`. |
| `_control_result_of` | `evidence_citations` field | `sorted(set(usable_ids))` over `_usable_records(bundle)` | ✓ WIRED (now proven) | Confirmed live at `demo1a_control_evaluators.py:556-563` and exercised by `test_an_evidence_quality_result_cites_the_record_ids_it_considered`, which was RED against a neutralised copy before being trusted. |

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|--------------|--------|----------|
| EVALUATE-01 | 25-01, 25-03 | Collectors/evaluators run deterministically over the approved profile, evidence only through the provider seam | ✓ SATISFIED | See Truth 1 above. |
| EVALUATE-02 | 25-02 | Four evidence-quality conditions, each RED-first, none raises uncaught | ✓ SATISFIED | See Truth 2 above. |
| EVALUATE-03 | 25-02, 25-03, 25-04 (gap closure) | Machine-readable rationale citing evidence-record IDs and eligibility conditions | ✓ SATISFIED | See Truth 3 above; closed by the 25-04 gap-closure pass rather than by an original plan. |

No orphaned requirements found — REQUIREMENTS.md's Phase 25 row set (EVALUATE-01/02/03) matches exactly the union of `requirements:` fields across 25-01/25-02/25-03-PLAN.md.

### Threat Model Audit (CLAUDE.md mitigation-naming rule)

Read all threat rows in 25-01-PLAN.md (T-25-01..16), 25-02-PLAN.md (T-25-17..34) and 25-03-PLAN.md
(T-25-35..51) — 51 rows total, not a sample. Every `mitigate` row names a specific test function (or,
for a small number of rows, a specific command with its expected output, e.g. `git status --porcelain
| wc -l` reading `265`). Two rows carry `accept` (T-25-34, T-25-51), both with a stated rationale and
both cross-referenced to a pinning test that makes a future change to the accepted behavior visible
(`test_a_resolved_not_applicable_record_is_recorded_as_a_stop_not_an_outcome` for T-25-51). No row
reads as prose asserting a control with nothing behind it.

Spot-checked 33 of the 51 named enforcing test functions by name against the test tree (all rows'
core mitigation tests, not merely a sample of rows): all 33 exist. This includes the two gap-closure
fixes' own enforcing tests (`test_repository_missing_paths_do_not_reach_other_class_bundles` for
CR-01, `test_no_phase_twenty_five_module_carries_a_bare_assert` for WR-01), both confirmed present
and substantive by direct reading, not merely by name existence.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| — | — | No TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER found in any of the five phase-owned source/test files | — | None |

Pre-existing, out-of-scope failures (not this phase's anti-patterns, confirmed by reading their own
disclosure entries and by `git log`/`git status` on the named files):
- DI-25-01 (×2): `demo_0_external_target_criteria.json` byte-unchanged drift, last touched Phase 17, weeks before Phase 25.
- DI-25-02 (×1): an unrelated Wave 2D file's untracked-row hash mismatch, dirty since before this session per the session-start `git status`.
- DI-25-03 (×1): `.claude/hooks/guard.py`/`sweep.py` ungated-surface drift, committed same day by unrelated tooling infrastructure before 25-01 was dispatched; the actual pre-25-01 baseline was already `2 failed, 6 passed`, not the plan's assumed `1 failed, 7 passed` — this is disclosed honestly in DI-25-03's own text rather than concealed.

These four failures' attribution checks out: none of the four named files were read, written, or
cited by any Phase 25 task (confirmed by grep against the phase's own source/test file set), and
`git log -1` / `git status --porcelain` on each cited file corroborates the stated pre-existence
dates. None is a Phase 25 file per the line-length gate's own arrivals list, which is unchanged at
three.

### Human Verification Required

### 1. The "developer ruling 2026-09-23" cited for deferring WR-02/IN-02

**Test:** Ask the developer to confirm, or point to, the actual interactive ruling behind
`deferred-items.md`'s DI-25-04 and DI-25-05 entries, both of which state "deferred by developer
ruling 2026-09-23."

**Expected:** Either a verbatim developer selection exists (matching the rigor D25-01 through D25-07
already model — each quotes the developer's own words), or the developer confirms here, verbatim,
that this deferral was theirs.

**Why human:** CLAUDE.md's Human Checkpoints section states plainly: "It is never satisfied by
agent-authored text. An agent may prepare a recommendation; it may not rule, and it may not record a
ruling that was not given." Unlike every other ruling in this phase's record, DI-25-04/DI-25-05 carry
no verbatim quote, no reference to an `AskUserQuestion` session, and no line number into any
transcript — only the bare assertion that a ruling happened. The *technical* rationale for deferring
(WR-02: no demonstrated reachable path past the seam's own uniqueness gate; IN-02: a genuine design
ambiguity, not a proven defect) is sound and independently verifiable by code reading, which is why
this is not classified as a phase-blocking gap — WR-02 and IN-02 are code-review Warning/Info items,
not roadmap success criteria, and REQUIREMENTS.md's EVALUATE-01/02/03 do not depend on their
resolution. But the *authorization to defer rather than fix* is exactly the kind of claim this
project's own CLAUDE.md was written to make un-trustable without a name to check.

## Gaps Summary

No gap was found against any of the three roadmap success criteria for Phase 25. All three are
backed by named, existing, substantive tests — including the two-item code-review closure (CR-01,
WR-01) and the requirement-coverage closure for EVALUATE-03's evidence-citation clause (25-04 Task
1) — each with a genuine RED observation recorded and independently confirmed by reading the actual
diff/ledger content, not merely trusting the SUMMARY's narrative. The CR-01 fix (scoping
`missing_paths` to the repository evidence class) and the WR-01 fix (raise instead of assert) were
both read directly in `demo1a_control_collectors.py` and confirmed to match exactly what the RED
ledger and code review describe — this is not a case of a SUMMARY claiming a fix that isn't there.

The one open item — the unververified provenance of the "developer ruling" language attached to
deferring WR-02/IN-02 — routes this report to `human_needed` rather than `passed`, per this
workflow's own decision rule that human-verification items take priority over an otherwise-complete
score. It does not indicate that EVALUATE-01, EVALUATE-02, or EVALUATE-03 are unmet.

---

_Verified: 2026-09-23T12:54:31Z_
_Verifier: Claude (gsd-verifier)_
