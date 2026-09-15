---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
verified: 2026-09-14T00:00:00Z
status: gaps_found
score: 3/5 must-haves verified
covered_files:
  - ".planning/REQUIREMENTS.md"
  - ".planning/ROADMAP.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-01-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-01-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-02-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-02-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-03-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-03-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-04-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-04-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-05-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-05-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-06-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-06-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-07-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-07-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-08-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-08-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-09-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-09-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-REVIEW.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-SECURITY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-VALIDATION.md"
  - "docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md"
  - "generated/demo/demo_0_summary.json"
  - "src/hayes_verify/demo0_execution_path_reconciliation.py"
  - "src/hayes_verify/demo0_report.py"
  - "src/hayes_verify/demo0_summary.py"
  - "src/hayes_verify/stream_git_object_provider.py"
  - "tests/test_demo0_suite_baseline_survival.py"
  - "tests/test_demo0_summary_mutation_kills.py"
  - "tests/test_demo0_terminal_determinism.py"
  - "tests/test_demo0_terminal_refusals.py"
covered_digest: "v1:sha256:de80ae1033d1bc710bac8066735d21a22fe068941496e60c7e8d87c930fba286"
behavior_unverified: 0
overrides_applied: 0
gaps:
  - truth: "Each of a malformed registry, a missing required source, an unknown control ID, and an unparseable catalog is observed RED against the defect it is meant to catch before its own governed-refusal test is trusted (ROADMAP SC4 / TEST-02)"
    status: failed
    reason: "CR-01/CR-02 (19-REVIEW.md), independently reproduced by this verifier: a demo_0_evaluator_code_manifest.json record with files: null and file_count: 0 passes _validate_input_schema, _required_field_defects and _evaluator_code_manifest_contradictions with zero problems reported — the malformed-registry arm does not fail closed for a present-but-null required field. Reproduced live: 'schema problems: []', 'required field defects: []', 'contradictions: []'. tests/test_demo0_terminal_refusals.py's 99-case grid passes in full (verified independently, 99 passed) but never constructs a null value, so the passing grid does not settle this gap. 19-SECURITY.md records T-19-38 and T-19-39 OPEN at high severity (blocking; threats_open: 2; status: blocked) for exactly this defect. REQUIREMENTS.md itself leaves TEST-02 unticked."
    artifacts:
      - path: "src/hayes_verify/demo0_summary.py"
        issue: "_is_empty_value (~293-298) never treats a present None as empty; the schema-less evaluator_code_manifest branch in _validate_input_schema (~206-222) only inspects 'files' when it is already a list, skipping validation for None; _evaluator_code_manifest_contradictions (~402-407) uses record.get('files') or [], collapsing None to [] before comparing against file_count"
    missing:
      - "Gap-closure plan (already scoped in 19-REVIEW.md's CR-02 fix and 19-SECURITY.md's remediation note): treat a present None as a defect in _is_empty_value for any field not explicitly empty_permitted; require 'files' to actually be a list in the schema-less manifest check; add a regression test driving load_summary_inputs against a copy of the fixture tree with demo_0_evaluator_code_manifest.json's 'files' set to null, asserting Demo0SummaryRefusedError"
  - truth: "A full-suite measurement shows the suite no smaller and no less green than the v2.1 close baseline (1305 passed, 0 failed, per 13.1-02-SUMMARY.md), and a written record confirms no existing evaluator or control semantics changed and no existing test was relaxed or deleted to make DEMO-0 pass (ROADMAP SC5 / TEST-03)"
    status: failed
    reason: "The phase's single D19-38-authorized full-suite run (19-CLOSE-MEASUREMENTS.md § H) measured '3 failed, 2432 passed in 776.17s', EXIT=1. Two failures are the accepted-residual node IDs; the third, tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository, is a new failure outside the residual (an unaccounted-for skip: 45 newly-unreadable paths, all under the run's own mandatory, non-gitignored --basetemp=.pytest-temp-19-full; zero credential/key material found). D19_36_VERDICT is explicitly recorded UNMET. This is a factual, already-measured non-satisfaction of the literal roadmap criterion ('no less green'), not merely an open judgement call. D19-38 forbids a second full-suite run within this phase, so closing this gap requires a developer decision on a remediation route (see Items Requiring Developer Judgment below). REQUIREMENTS.md leaves TEST-03 'Not met'."
    artifacts:
      - path: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md"
        issue: "§ H records FULL_SUITE_SUMMARY: 3 failed, 2432 passed in 776.17s and D19_36_VERDICT: UNMET"
    missing:
      - "A developer decision on whether/how to authorize a further governed run (e.g. with a gitignored basetemp) or another remediation for the credential-sweep unaccounted-skip finding, and under what record — this phase's one authorized full-suite run is already spent"
human_verification:
  - test: "Whether the raw v2.1-minus-live node-ID string difference (count 1: tests/test_aa4_evidence_contract.py's third parametrize case, which embeds the test module's own __file__ path) satisfies TEST-03's 'an empty result' criterion, given the AST-level survival check independently confirms the underlying function survives"
    expected: "A developer adequacy ruling on whether a path-embedding parametrize artifact counts as a genuine survival failure"
    why_human: "This is an explicitly flagged adequacy judgement (19-CLOSE-MEASUREMENTS.md § C, 19-VALIDATION.md Manual-Only Verifications, .planning/WINDOWS.md entry 1), not a fact this verifier can settle by measurement — the measurement itself (raw diff = 1) is already recorded honestly and is not in dispute"
  - test: "Whether to authorize a further governed test run (with a route around the credential-sweep's unaccounted-skip finding under a non-gitignored --basetemp) to close TEST-03, given D19-38 already consumed this phase's one authorized full-suite run"
    expected: "A developer decision on the remediation route and its record"
    why_human: "D19-38's one-run constraint is a phase-level authorization boundary this verifier must not exceed by taking or recommending a second full run"
  - test: "Whether CR-01's directory-confinement bypass (backslash-separated citation path escaping generated/demo/) should be re-classified above 'low' severity, as the security auditor's own text recommends re-examining"
    expected: "A developer decision on severity and whether a gap-closure plan is required before further work builds on demo0_report.py's citation resolver"
    why_human: "T-19-35 is currently OPEN but below the phase's high blocking threshold by the security audit's own disposition; REQUIREMENTS.md ticked OUT-02 while explicitly disclosing CR-01 as 'open, not part of this requirement' — overturning that disposition is a severity judgement, not a fact this verifier settles by re-running the exploit (which was independently reproduced and confirmed live)"
  - test: "NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW"
    expected: "No outcome recorded or inferred — the gate is reached and not performed"
    why_human: "Per CLAUDE.md's Human checkpoints rule and this verification's own instructions: this gate must never be ruled on by an agent. Confirmed in generated/demo/demo_0_summary.json: next_gate_record.gate_state == 'REACHED_NOT_PERFORMED', RECOMMENDATION_PREPARED.label == 'PREPARED_FOR_THE_HUMAN_REVIEWER_NOT_PERFORMED'. This verifier records that state and rules on nothing further."
---

# Phase 19: Outputs, Tooling Guarantees & the Terminal Gate Verification Report

**Phase Goal:** The four required artifacts exist and are populated from measured values, the
reconciliation tooling is proven deterministic and fail-closed on malformed and missing inputs,
nothing existing is weakened to make DEMO-0 pass, and the terminal state — ready or blocked — is
recorded honestly at `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`, reached and not performed.

**Verified:** 2026-09-14
**Status:** gaps_found
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths (ROADMAP.md Phase 19 Success Criteria, verbatim intent)

| # | Truth (SC) | Status | Evidence |
|---|------------|--------|----------|
| 1 | SC1: The four artifacts exist at the spec's paths (or documented deviation); report carries all fifteen § 13 sections with every quantitative claim naming its source; `demo_0_summary.json` carries every § 13 key populated from measured values with a check proving no field is left at template default | ✓ VERIFIED (with a naming caveat, see below) | All five files exist and are `git ls-files`-tracked (`docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` + the four `generated/demo/demo_0_*.json`). Report has exactly 15 `## ` headings (`grep -c "^## "` = 15), titles matching spec order. `OUT-03` row in REQUIREMENTS.md cites `tests/test_demo0_summary_schema.py` (key-set pin) and `tests/test_demo0_summary.py::test_every_top_level_key_has_exactly_one_provenance_entry`/`::test_every_provenance_entry_resolves_to_the_emitted_value`/`::test_no_section_thirteen_key_resolves_to_a_literal_in_the_builder`, all reported green in the Wave 8 gate |
| 2 | SC2: `DEMO_0_STATUS` recorded as `READY_FOR_SPECIFICATION` (with `CONTROL_POPULATION = 80_OF_80` and five zero counters) or `BLOCKED` with exact `BLOCKING_REASON`; `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` recorded reached and not performed, five counters measured not asserted, no ruling authored or inferred | ✓ VERIFIED | Read directly from the committed `generated/demo/demo_0_summary.json`: `DEMO_0_STATUS: BLOCKED`, `BLOCKING_REASON: LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`, `NEXT_GATE: HUMAN_DEMO_0_RECONCILIATION_REVIEW`, `next_gate_record.gate_state: REACHED_NOT_PERFORMED`, `RECOMMENDATION_PREPARED.label: PREPARED_FOR_THE_HUMAN_REVIEWER_NOT_PERFORMED`. All five counters present (`SOURCE_CONTROL_SEMANTICS_CHANGED=0`, `LIVE_ASSESSMENTS_EXECUTED=UNRESOLVED`, `EXTERNAL_REPOSITORIES_MODIFIED=0`, `PUSHES=0`, `MERGES=0`) with their rung/route documented in `19-RECONCILIATION-DECISIONS.md`. `tests/test_demo0_terminal_gate_no_ruling.py` + `tests/test_demo0_summary_schema.py` re-run independently: 45 passed |
| 3 | SC3: A test proves repeated execution over unchanged inputs produces semantically equivalent, deterministically ordered output — a test that would fail under set or dict iteration order | ✓ VERIFIED | Behavior-dependent (determinism/ordering invariant) — verified via a passing behavioral test, not presence alone. Re-ran independently: `tests/test_demo0_terminal_determinism.py tests/test_demo0_suite_baseline_survival.py` → `17 passed in 79.38s`. `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` and the deliberately-unsorted RED leg (`19-07`) are both among the passing set |
| 4 | SC4: Each of a malformed registry, a missing required source, an unknown control ID, and an unparseable catalog is observed RED against the defect it is meant to catch before its own governed-refusal test is trusted | ✗ FAILED | Independently reproduced CR-02 (`19-REVIEW.md`): a copy of the committed `demo_0_evaluator_code_manifest.json` with `files: None`, `file_count: 0` passes `_validate_input_schema`, `_required_field_defects` and `_evaluator_code_manifest_contradictions` with **zero** problems — `schema problems: []`, `required field defects: []`, `contradictions: []`. The 99-case refusal grid (`tests/test_demo0_terminal_refusals.py`) passes in full when re-run independently (99 passed) but never constructs this null value. `19-SECURITY.md`: T-19-38 and T-19-39 OPEN at `high`, blocking (`threats_open: 2`, `status: blocked`). REQUIREMENTS.md leaves TEST-02 unticked |
| 5 | SC5: A full-suite measurement shows the suite no smaller and no less green than the v2.1 close baseline (1305 passed, 0 failed); a written record confirms no existing evaluator or control semantics changed and no existing test was relaxed or deleted | ✗ FAILED | `19-CLOSE-MEASUREMENTS.md` § H, the phase's single D19-38-authorized run: `3 failed, 2432 passed in 776.17s`, `EXIT=1`, `D19_36_VERDICT: UNMET`. Collected total (2432+3=2435) matches the pre-registered prediction exactly, and two of the three failures match the accepted-residual IDs, but the third — `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` — is a genuine finding outside the residual (an unaccounted-for skip under the run's own mandatory basetemp; no credential material found). "No less green" than a 0-failed baseline is literally unmet. REQUIREMENTS.md records TEST-03 "Not met" |

**Score:** 3/5 truths verified (0 present, behavior-unverified)

**On SC1's naming caveat:** ROADMAP.md and REQUIREMENTS.md both say "the four artifacts"/"the four
required artifacts," but the spec's § 13 (and REQUIREMENTS.md's own OUT-01 bullet text) names **five**
paths: the human-readable report plus the four `generated/demo/demo_0_*.json` files. All five exist
and are tracked; this is a documentation/counting inconsistency carried through ROADMAP and
REQUIREMENTS, not a missing artifact. Reported for the developer's awareness, not scored as a gap.

### Disclosed Items Carried Forward (not independently overturned — see rules for this verification)

These were established by the code review (`19-REVIEW.md`) and security audit (`19-SECURITY.md`)
and are reported as they stand, not re-adjudicated by probing additional values:

- **CR-01** (`src/hayes_verify/demo0_report.py:341-353`): `resolve_citation`'s directory-confinement
  guard splits only on `/`; a backslash-separated citation
  (`generated/demo/..\..\schemas\demo0_summary.schema.json#/title`) escapes `generated/demo/` on
  Windows. Independently reproduced by this verifier: `EXPLOIT SUCCEEDED, resolved value: DEMO-0
  summary (Phase 19 plan 19-01, OUT-03, OUT-04, AUTH-01)`. Tracked as T-19-35, `OPEN, below high
  threshold (non-blocking)`; the auditor's own text recommends the developer re-examine that
  severity. REQUIREMENTS.md ticked OUT-02 while explicitly disclosing this as "open, not part of
  this requirement."
- **CR-02**: see SC4/gap above (T-19-38, T-19-39, blocking).
- **WR-01** (`demo0_summary.py:1096-1104`): the `no_contact` supporting-context command entry is
  unconditionally stamped `"measured_status": "MATCH"` regardless of what `no_contact` contains —
  no register row; recorded in `19-SECURITY.md`'s "Code-Review Findings Without a Threat Row".
- **WR-02** (`demo0_summary.py:224-226,2487`; `demo0_report.py:953`): a missing/unreadable
  `schemas/demo0_*.schema.json` raises an unhandled `FileNotFoundError`/`OSError` instead of the
  module's own governed refusal error — no register row.
- **IN-01**: five input-artifact filename constants are duplicated verbatim between
  `demo0_summary.py` and `demo0_report.py` rather than imported once — DRY info item, no register row.
- **Node-ID survival raw diff = 1** (`19-CLOSE-MEASUREMENTS.md` § C): `tests/test_aa4_evidence_
  contract.py`'s third parametrize case for `test_schema_path_outside_the_frozen_bundle_is_refused`
  embeds the test module's own `__file__` path, which necessarily differs between the `v2.1`
  extraction scratch directory and the live repository root. The AST-level survival check
  (`test_every_v2_1_test_node_still_exists_in_the_live_tree`) independently confirms the underlying
  function survives. Logged to `.planning/WINDOWS.md` (`kind: unmet-truth`). Whether this raw string
  difference satisfies TEST-03's "an empty result" is an adequacy judgement — see Items Requiring
  Developer Judgment.
- **`.planning/WINDOWS.md` added undeclared in `87b4a3377e` (19-08)**: `19-08-SUMMARY.md`'s
  "Deviations from Plan" section states "None — plan executed exactly as written," yet the same
  SUMMARY's own frontmatter and body repeatedly cite logging the node-ID finding to a new file,
  `.planning/WINDOWS.md`, which is not in `19-08-PLAN.md`'s declared file list. The file's own
  content is a legitimate, well-reasoned disclosure mechanism (not a stub or fabrication), but the
  "Deviations: None" framing is inaccurate on its own terms — a new file was created outside the
  plan's declared surface. Reported as a documentation-accuracy finding, not a functional gap.
- **M19-23, M19-25 surviving mutants** (`19-06`): two mutation-kill cases over `external_target_
  criteria` and `component_reuse_matrix` are recorded `kind: surviving` because their contradiction
  checks are structurally unreachable through a schema-valid record (the schema itself already
  const-pins the fields those checks would catch). Disclosed and rationalized in `19-06-SUMMARY.md`,
  not silently absorbed; not scored as a gap since the mechanism is documented defense-in-depth
  against a future schema loosening, not an inert/dead branch.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` | 15-section report | ✓ VERIFIED | Tracked, 15 `## ` headings, 263,692 bytes |
| `generated/demo/demo_0_control_support_matrix.json` | 80-control matrix | ✓ VERIFIED | Tracked |
| `generated/demo/demo_0_component_reuse_matrix.json` | reuse matrix | ✓ VERIFIED | Tracked |
| `generated/demo/demo_0_runtime_gap_matrix.json` | gap matrix | ✓ VERIFIED | Tracked |
| `generated/demo/demo_0_summary.json` | terminal summary | ✓ VERIFIED | Tracked; `DEMO_0_STATUS`, `NEXT_GATE` etc. confirmed populated (not template default) by direct read |
| `src/hayes_verify/demo0_summary.py` | summary builder + refusal grid | ⚠️ VERIFIED with gap | Exists, substantive, wired (imported by CLI, `demo0_report.py`, and 30+ test files); the CR-02 null-manifest gap lives here (see SC4) |
| `src/hayes_verify/demo0_report.py` | report builder + citation resolver | ⚠️ VERIFIED with gap | Exists, substantive, wired; CR-01 citation-confinement bypass lives here |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `hayes_verify.demo0_summary` CLI | `generated/demo/demo_0_*.json` (7 inputs) | `load_summary_inputs` | ✓ WIRED | Confirmed by direct re-run: `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` → `status: MATCH`; committed `demo_0_summary.json` carries live-measured values, not literals |
| `hayes_verify.demo0_report` CLI | `generated/demo/demo_0_summary.json` + `docs/demo/DEMO_0_REPORT_NARRATIVE.json` | `build_report`/`resolve_citation` | ⚠️ WIRED with a confinement bypass | Citations resolve to real committed values (report reproduces byte-for-byte per `test_the_committed_report_is_a_fresh_build_byte_for_byte`, cited green in REQUIREMENTS.md OUT-02), but the resolver's directory guard is bypassable (CR-01) |
| Refusal grid (`demo0_summary.load_summary_inputs`) | each of the seven required inputs | per-input defect checks | ⚠️ WIRED with a gap | 92 of the grid's constructed defect cases correctly refuse (99 passed independently re-run); the `files: null` case is never constructed, so the corresponding real-world defect is not caught (CR-02) |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Terminal-gate no-ruling guard + summary schema constraints | `pytest tests/test_demo0_terminal_gate_no_ruling.py tests/test_demo0_summary_schema.py` (re-run independently, `--basetemp=.pytest-temp-19`, this basetemp removed afterward — see Process Note) | `45 passed in 0.38s` | ✓ PASS |
| 99-case malformed/missing/schema-invalid/contradictory refusal grid | `pytest tests/test_demo0_terminal_refusals.py` | `99 passed in 61.77s` | ✓ PASS (but does not cover the null-manifest case — see SC4) |
| Determinism + baseline node-ID survival | `pytest tests/test_demo0_terminal_determinism.py tests/test_demo0_suite_baseline_survival.py` | `17 passed in 79.38s` | ✓ PASS |
| CR-01 exploit (citation-confinement bypass) | `resolve_citation('generated/demo/..\..\schemas\demo0_summary.schema.json#/title', repository_root=_REPOSITORY_ROOT)` | `EXPLOIT SUCCEEDED, resolved value: DEMO-0 summary (Phase 19 plan 19-01, OUT-03, OUT-04, AUTH-01)` | ✗ FAIL (confirms CR-01) |
| CR-02 exploit (`files: null` manifest) | `_validate_input_schema`, `_required_field_defects`, `_evaluator_code_manifest_contradictions` against a `files: None, file_count: 0` copy of the committed manifest | `[]`, `[]`, `[]` (no problems reported) | ✗ FAIL (confirms CR-02) |
| Report section count | `grep -c "^## " docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` | `15` | ✓ PASS |
| Terminal fields in committed summary | direct JSON read | `DEMO_0_STATUS=BLOCKED`, `BLOCKING_REASON=LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`, `NEXT_GATE=HUMAN_DEMO_0_RECONCILIATION_REVIEW`, `gate_state=REACHED_NOT_PERFORMED` | ✓ PASS |
| The 5 artifact/2 source files declared debt-marker-free | `grep -nE "TBD|FIXME|XXX|TODO|HACK|PLACEHOLDER" demo0_summary.py demo0_report.py` | no matches | ✓ PASS |

**Full-suite run:** not taken by this verifier (per instructions — D19-38 already consumed the
phase's one authorized run). The full-suite result is taken as reported and cross-checked against
`19-CLOSE-MEASUREMENTS.md` § H's own text: `3 failed, 2432 passed in 776.17s`, `D19_36_VERDICT:
UNMET`.

**Process note (self-disclosed):** three of this verifier's own re-runs above used
`--basetemp=.pytest-temp-19`, which — per `19-CLOSE-MEASUREMENTS.md` § E's own finding — is **not**
gitignored (unlike the `pyproject.toml` default `.pytest-temp`). This created a stray, non-ignored
`.pytest-temp-19/` directory in the protected worktree, contrary to this task's own instruction to
omit `--basetemp` for individual-file runs. It has been removed (`rm -rf .pytest-temp-19`,
confirmed absent afterward) before this report was finalized; nothing else in the worktree was
touched, and `.pytest-temp-19-full/` (19-09's own required, retained artifact) was left exactly as
found.

### Requirements Coverage

| Requirement | Source Plan(s) | Status | Evidence |
|---|---|---|---|
| AUTH-01 | 19-01, 19-02, 19-03 | ✓ SATISFIED | REQUIREMENTS.md: "Complete 2026-09-14" — Hayes/EMS commits, EMS branch/tag/dirty-path resolved from Git at build; `tests/test_demo0_summary.py` green in Wave 8 gate |
| OUT-01 | 19-01, 19-05 | ✓ SATISFIED | Report + four JSON artifacts tracked at spec paths (`git ls-files`, confirmed independently above) |
| OUT-02 | 19-01, 19-05 | ✓ SATISFIED (with disclosed non-blocking gap) | 15 sections confirmed; 135 claims / 0 mismatches per REQUIREMENTS.md; CR-01 disclosed and open at low/non-blocking severity, not part of this requirement per REQUIREMENTS.md's own text |
| OUT-03 | 19-01, 19-03, 19-05 | ✓ SATISFIED | All 14 § 13 keys present with per-key provenance, confirmed via direct read and cited named tests |
| OUT-04 | 19-01, 19-02, 19-04, 19-08, 19-09 | ✓ SATISFIED | `DEMO_0_STATUS`/`BLOCKING_REASON`/`NEXT_GATE` confirmed by direct read; five counters audited per `19-RECONCILIATION-DECISIONS.md` § 1 |
| TEST-01 | 19-07 | ✓ SATISFIED | Determinism test re-run independently, 14/14 passed within the 17-passed combined run |
| TEST-02 | 19-03, 19-06 | ✗ BLOCKED | CR-02 reproduced independently; T-19-38/T-19-39 OPEN blocking; REQUIREMENTS.md unticked |
| TEST-03 | 19-08, 19-09 | ✗ BLOCKED | D19_36_VERDICT UNMET, `3 failed, 2432 passed`; REQUIREMENTS.md "Not met" |

**Orphaned requirements check:** `grep -n "| 19 |" .planning/REQUIREMENTS.md` returns exactly the 8
IDs above, and every plan's `requirements:` frontmatter field (19-01 through 19-09) covers all 8
between them. No orphaned requirement rows found for Phase 19.

### Anti-Patterns Found

| File | Line(s) | Pattern | Severity | Impact |
|------|---------|---------|----------|--------|
| `src/hayes_verify/demo0_summary.py` | 293-298, 206-222, 402-407 | Silent acceptance of a `null` required field (CR-02) | 🛑 Blocker | Breaks SC4/TEST-02's fail-closed guarantee; T-19-38/T-19-39 OPEN blocking |
| `src/hayes_verify/demo0_report.py` | 341-353 | Directory-confinement bypass via backslash separator (CR-01) | ⚠️ Warning | Security-relevant but currently rated low/non-blocking by the standing security audit; auditor recommends re-examining severity |
| `src/hayes_verify/demo0_summary.py` | 1096-1104 | Hardcoded `"measured_status": "MATCH"` regardless of actual content (WR-01) | ⚠️ Warning | Misleading supporting-context field, no register row |
| `src/hayes_verify/demo0_summary.py`, `demo0_report.py` | 224-226, 2487, 953 | Unwrapped `FileNotFoundError`/`OSError` on schema read (WR-02) | ⚠️ Warning | Breaks the module family's "every refusal is a named, caught error" discipline; no register row |
| `src/hayes_verify/demo0_summary.py`, `demo0_report.py` | 1626-1630, 54-59 | Duplicated filename constants (IN-01) | ℹ️ Info | DRY violation, drift risk |
| `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-08-SUMMARY.md` | "Deviations from Plan" | Claims "None" while the same SUMMARY documents creating an undeclared `.planning/WINDOWS.md` | ℹ️ Info | Documentation-accuracy inconsistency, not a functional defect |

No `TBD`/`FIXME`/`XXX` debt markers found in the two files most centrally reviewed
(`demo0_summary.py`, `demo0_report.py`).

### Items Requiring Developer Judgment (not ruled on here)

1. **Node-ID survival adequacy.** The raw v2.1-minus-live diff is 1 (a `__file__`-embedding
   parametrize ID). The AST-level survival check confirms the underlying function survives. Whether
   this satisfies TEST-03's "an empty result" wording is a judgement call already flagged as open in
   `.planning/WINDOWS.md` and `19-VALIDATION.md`'s Manual-Only Verifications table. Not ruled on here.
2. **TEST-03 remediation route.** D19-38 permits exactly one full-suite run per this phase, already
   taken and recorded `UNMET`. Closing SC5/TEST-03 requires a developer decision on how to obtain a
   qualifying re-measurement (e.g., a gitignored basetemp) and under what record — not a decision
   this verifier can take or infer.
3. **CR-01 severity re-examination.** The security audit currently rates the citation-confinement
   bypass `low`/non-blocking; the auditor's own text invites the developer to reconsider that rating
   given the live-reproduced exploit. Not re-adjudicated here.
4. **`NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`.** Confirmed reached and not performed. No
   outcome is recorded and none is inferred by this verification.

### Gaps Summary

Phase 19 delivers a real, well-defended terminal-gate mechanism: the four/five required artifacts
exist, are tracked, and are built from measured values (SC1, SC2 verified); determinism is proven by
a passing behavioral test (SC3 verified); the no-ruling gate discipline is enforced and independently
confirmed. But the phase's own stated goal — "fail-closed on malformed and missing inputs" and "a
full suite no less green than the v2.1 close baseline" — is not met, on the evidence this phase's own
close-time measurements and code review produced and this verifier independently reproduced:

- **SC4 / TEST-02 is FAILED**, not merely disclosed: a malformed required input (`files: null`) is
  silently accepted rather than refused, contradicting the phase goal's explicit "fail-closed"
  clause. This is why `19-SECURITY.md` records `status: blocked` with `threats_open: 2` — the
  phase's own security gate, not this verifier, already reached this conclusion.
- **SC5 / TEST-03 is FAILED**, not merely disclosed: the one full-suite run this phase's own process
  authorized came back `3 failed` against a `0 failed` baseline, with `D19_36_VERDICT: UNMET` recorded
  in the phase's own close measurements.

Both gaps are already candidly recorded by the phase's own artifacts (`19-SECURITY.md`,
`19-CLOSE-MEASUREMENTS.md`, REQUIREMENTS.md's own unticked TEST-02/TEST-03 rows) — this verification
corroborates them by independent reproduction rather than discovering them fresh, and declines to
either soften or invent a resolution. The terminal record itself (`DEMO_0_STATUS: BLOCKED`,
`NEXT_GATE` reached and not performed) is consistent with, not contradicted by, these two open gaps:
the phase is honestly reporting itself as blocked.

---

_Verified: 2026-09-14_
_Verifier: Claude (gsd-verifier)_
