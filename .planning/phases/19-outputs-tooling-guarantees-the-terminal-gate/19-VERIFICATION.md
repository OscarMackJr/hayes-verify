---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
verified: 2026-09-15T14:47:33Z
status: human_needed
score: 5/5 must-haves verified
covered_files:
  - ".planning/REQUIREMENTS.md"
  - ".planning/ROADMAP.md"
  - ".planning/WINDOWS.md"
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
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-10-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-10-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-11-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-11-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-12-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-12-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-13-PLAN.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-13-SUMMARY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CHECKPOINT-DEMO0-REVIEW.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CHECKPOINT-GAPCLOSURE-REVIEW.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-REVIEW-GAPCLOSURE.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-REVIEW.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-SECURITY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-VALIDATION.md"
  - "docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md"
  - "generated/demo/demo_0_summary.json"
  - "src/hayes_verify/demo0_execution_path_reconciliation.py"
  - "src/hayes_verify/demo0_report.py"
  - "src/hayes_verify/demo0_summary.py"
  - "src/hayes_verify/stream_git_object_provider.py"
  - "tests/test_demo0_report.py"
  - "tests/test_demo0_suite_baseline_survival.py"
  - "tests/test_demo0_summary_mutation_kills.py"
  - "tests/test_demo0_terminal_determinism.py"
  - "tests/test_demo0_terminal_refusals.py"
covered_digest: "v1:sha256:2e22e4892cba44d80d3cf770747b966646a8b2f5bc79b581f4e82a3776359268"
behavior_unverified: 0
overrides_applied: 0
re_verification:
  previous_status: gaps_found
  previous_score: 3/5
  gaps_closed:
    - "SC4/TEST-02: CR-02 (null and non-list evaluator_code_manifest 'files') now refused by demo0_summary.py, RED-first, mutation-proven (M19-32..M19-34), fixed by gap-closure plan 19-10"
    - "SC5/TEST-03: run 2 (19-13, D19-38 amended by the developer 2026-09-15) measured 2 failed (both accepted-residual), 2481 passed, R2_D19_36_VERDICT MET"
  gaps_remaining: []
  regressions: []
human_verification:
  - test: "NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW"
    expected: "No outcome recorded or inferred — the gate is reached and not performed"
    why_human: "Per CLAUDE.md's Human checkpoints rule and this verification's own instructions: this gate must never be ruled on by an agent. Confirmed by direct read of generated/demo/demo_0_summary.json: DEMO_0_STATUS=BLOCKED, BLOCKING_REASON=LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED, next_gate_record.gate_state=REACHED_NOT_PERFORMED, RECOMMENDATION_PREPARED.label=PREPARED_FOR_THE_HUMAN_REVIEWER_NOT_PERFORMED. The developer explicitly deferred this review on 2026-09-15 ('Defer until gaps close (Recommended)', 19-CHECKPOINT-DEMO0-REVIEW.md Q1) and it has not since been performed. This verifier records that state and rules on nothing further; the actual review is the milestone's next human action, outside this phase's own delivery."
---

# Phase 19: Outputs, Tooling Guarantees & the Terminal Gate Verification Report

**Phase Goal:** The four required artifacts exist and are populated from measured values, the
reconciliation tooling is proven deterministic and fail-closed on malformed and missing inputs,
nothing existing is weakened to make DEMO-0 pass, and the terminal state — ready or blocked — is
recorded honestly at `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`, reached and not performed.

**Verified:** 2026-09-15
**Status:** human_needed
**Re-verification:** Yes — after gap closure (plans 19-10..19-13)

## Re-Verification Summary

The prior report (2026-09-14, `62afe41bf5`, gaps_found 3/5) found two FAILED truths, both now closed
by developer-authorized gap-closure work and independently re-confirmed live by this verifier:

1. **SC4/TEST-02 (CR-02) → now ✓ VERIFIED.** Re-probed the exact prior exploit (`files: null`,
   `file_count: 0` copy of the committed manifest) directly against the live code:
   `_validate_input_schema` now returns `['files is not a list (observed NoneType)']`,
   `_required_field_defects` returns `['INPUT_REQUIRED_FIELD_EMPTY: /files']` — both previously `[]`.
   An end-to-end `load_summary_inputs` probe against a scratch copy of the fixture tree with `files:
   null` raises `Demo0SummaryRefusedError: evaluator_code_manifest: INPUT_REQUIRED_FIELD_EMPTY:
   /files`; a `files: "not-a-list"` variant raises `INPUT_SCHEMA_INVALID: files is not a list
   (observed str)`. Independently re-ran `tests/test_demo0_terminal_refusals.py` (136 passed in
   95.26s) and the five newly-declared mutants `M19-32..M19-36` via
   `tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control`
   (5 passed, 31 deselected, 53.83s). `19-SECURITY.md`'s 2026-09-15 re-audit records `threats_open: 0`
   of 91 (`## SECURED`), closing T-19-38/T-19-39.
2. **SC5/TEST-03 (full-suite) → now ✓ VERIFIED.** `19-CLOSE-MEASUREMENTS.md` § N records run 2 (19-13,
   under D19-38 as the developer amended it 2026-09-15, no `--basetemp`): `2 failed, 2481 passed in
   927.23s`, both failures the pre-existing accepted-residual node IDs (`16-MATRIX-DECISIONS.md` §
   11, the developer's 2026-09-09 D2 ruling, carried unmodified through every phase since Phase 16),
   `R2_D19_36_VERDICT: MET`. This is not taken on trust: § H's original run and its
   `D19_36_VERDICT: UNMET` are recorded beside run 2, not overwritten — this verifier confirms both
   are still present in the record (below). No full-suite run was taken by this verifier (D19-38 as
   amended permits exactly one further run, already spent by 19-13).

I did **not** independently reproduce GC-WR-01 (case-variant junction bypass) or GC-WR-02 (symlink
cycle `RuntimeError`) — both require constructing NTFS junctions/case-sensitivity flags or symlink
cycles, both were already independently reproduced twice (the gap-closure code reviewer and the
orchestrator), and the developer has already ruled on their disposition ("Carry as disclosed debt
(Recommended)", `19-CHECKPOINT-GAPCLOSURE-REVIEW.md` Q1/Q2). Re-litigating an already-genuine,
already-reproduced developer ruling is exactly what CLAUDE.md's "Never re-open a genuinely-performed
checkpoint" anti-pattern forbids; I carry these forward as disclosed debt, unchanged.

Three of the prior report's four `human_verification` items are now resolved by explicit,
verbatim-recorded developer rulings and are removed from that section below (see "Resolved Since
Prior Verification"). The fourth — `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` — is carried
forward unchanged: it is, by design, the milestone's intended terminal state, not a defect, and no
agent may resolve it. Because this one item remains, overall status is `human_needed`, not `passed`
— all five truths are `✓ VERIFIED` and there are no `gaps_found`.

## Goal Achievement

### Observable Truths (ROADMAP.md Phase 19 Success Criteria, verbatim intent)

| # | Truth (SC) | Status | Evidence |
|---|------------|--------|----------|
| 1 | SC1: The four artifacts exist at the spec's paths (or documented deviation); report carries all fifteen § 13 sections with every quantitative claim naming its source; `demo_0_summary.json` carries every § 13 key populated from measured values with a check proving no field is left at template default | ✓ VERIFIED (regression, unchanged; naming caveat carried, see below) | Re-confirmed: report + `generated/demo/demo_0_*.json` (8 files) tracked (`git ls-files`); `grep -c "^## "` on the report = 15 |
| 2 | SC2: `DEMO_0_STATUS` recorded as `READY_FOR_SPECIFICATION` (with `CONTROL_POPULATION = 80_OF_80` and five zero counters) or `BLOCKED` with exact `BLOCKING_REASON`; `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` recorded reached and not performed, five counters measured not asserted, no ruling authored or inferred | ✓ VERIFIED (regression, unchanged) | Direct re-read of the committed `generated/demo/demo_0_summary.json`: `DEMO_0_STATUS: BLOCKED`, `BLOCKING_REASON: LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`, `NEXT_GATE: HUMAN_DEMO_0_RECONCILIATION_REVIEW`, `next_gate_record.gate_state: REACHED_NOT_PERFORMED`, `RECOMMENDATION_PREPARED.label: PREPARED_FOR_THE_HUMAN_REVIEWER_NOT_PERFORMED` — identical to the prior report; nothing in the gap-closure diff touched these fields |
| 3 | SC3: A test proves repeated execution over unchanged inputs produces semantically equivalent, deterministically ordered output — a test that would fail under set or dict iteration order | ✓ VERIFIED (regression re-run, since `demo0_summary.py` was touched by the gap closure) | Behavior-dependent (determinism/ordering invariant). Independently re-ran `tests/test_demo0_terminal_determinism.py` alone: `14 passed in 86.74s` — unaffected by the CR-02 null-handling change |
| 4 | SC4: Each of a malformed registry, a missing required source, an unknown control ID, and an unparseable catalog is observed RED against the defect it is meant to catch before its own governed-refusal test is trusted | ✓ VERIFIED (gap closed) | CR-02 fixed by plan 19-10. Re-probed live: null `files` and non-list `files` both now refused end-to-end via `load_summary_inputs` (see Re-Verification Summary above). `tests/test_demo0_terminal_refusals.py` 136 passed; mutants M19-32..M19-34 killed. `19-SECURITY.md` re-audit: `threats_open: 0`. Residual: GC-WR-03 (nulls nested *below* the 31 declared pointers of the schema-less `evaluator_code_manifest`, e.g. `files[*].size_bytes: null`) is disclosed, reproduced by the code reviewer, and carried as debt by developer selection ("Carry as disclosed debt (Recommended)", `19-CHECKPOINT-GAPCLOSURE-REVIEW.md` Q2) — not part of this truth's scope, which covers the declared required fields |
| 5 | SC5: A full-suite measurement shows the suite no smaller and no less green than the v2.1 close baseline (1305 passed, 0 failed); a written record confirms no existing evaluator or control semantics changed and no existing test was relaxed or deleted | ✓ VERIFIED (gap closed) | Run 2 (`19-CLOSE-MEASUREMENTS.md` § N, `19-13`): `2 failed, 2481 passed in 927.23s`, both failures the two node IDs of the pre-existing 2026-09-09 accepted residual (traced to `16-MATRIX-DECISIONS.md` § 11), `R2_D19_36_VERDICT: MET`. § H's original `3 failed, 2432 passed`, `D19_36_VERDICT: UNMET` stands unchanged beside it — confirmed present in `19-CLOSE-MEASUREMENTS.md` § H, not overwritten. § H's third failure was `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`, an unaccounted-for-skip failure caused by that run's own mandatory, non-gitignored `--basetemp=.pytest-temp-19-full` (45 newly unreadable paths under it; zero credential or key material found). Run 2 took no `--basetemp`, so the gitignored `.pytest-temp` applied instead, and that failure did not recur — run 2's two `FAILED` lines are only the accepted-residual pair. Independently re-ran `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` at current HEAD: `"status": "MATCH"`, `EXIT=0` — no evaluator/control semantics changed. Independently re-ran `tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte`: 1 passed. Checked the test-file diff since `d626dcdc6b` for relaxed/removed assertions: the only removed lines are two mutant-registry-count assertions widened from 31→36 mutants and 13→18 function-kind mutants (a strengthening, not a relaxation) |

**Score:** 5/5 truths verified (0 present, behavior-unverified)

**On SC1's naming caveat (carried forward, unchanged):** ROADMAP.md and REQUIREMENTS.md both say "the
four artifacts"/"the four required artifacts," but the spec's § 13 (and REQUIREMENTS.md's own OUT-01
bullet text) names more paths in practice: the human-readable report plus the `generated/demo/demo_0_*.json`
files (8 tracked at HEAD, up from 4 named in the original spec framing — the additional files predate
Phase 19 and are unaffected by it). All are tracked; this is a documentation/counting inconsistency
carried through ROADMAP and REQUIREMENTS from the prior report, not a missing artifact. Reported for
the developer's awareness, not scored as a gap.

### Resolved Since Prior Verification (developer rulings, verbatim; not re-adjudicated here)

These four items were the prior report's gaps and human-verification items. Three are now closed by
explicit, verbatim-recorded developer rulings at `19-CHECKPOINT-DEMO0-REVIEW.md` (2026-09-15); the
fourth (node-ID adequacy) is also resolved this way. All four selections were the developer's own
choice through the orchestrating session's own `AskUserQuestion`, relayed with no subagent between
question and answer — genuine rulings, not agent-authored text, per CLAUDE.md's Human checkpoints
rule.

1. **CR-01/CR-02 fix authorization (Q2):** `Authorize gap-closure fix (Recommended)` — resulted in
   plans 19-10 (CR-02) and 19-11 (CR-01), both RED-first, both independently re-confirmed live above.
2. **TEST-03 remediation route (Q3):** `One new governed run (Recommended)` — D19-38 amended to allow
   one further qualifying run; 19-13's run 2 performed it, `R2_D19_36_VERDICT: MET`.
3. **Node-ID survival adequacy (Q4):** `Pass: it survives (Recommended)` — the raw v2.1-minus-live
   difference of 1 (a `__file__`-embedding parametrize ID) is ruled adequate; `.planning/WINDOWS.md`
   entry 1 is waived with this ruling as its reason (confirmed by direct read of `WINDOWS.md`:
   `status: waived`).
4. **CR-01 severity re-examination** (`19-CHECKPOINT-GAPCLOSURE-REVIEW.md` Q3): `Keep low
   (Recommended)` — T-19-35 stays `low`, closed, per developer selection; the auditor's
   recommendation to reconsider it is recorded, not adopted.

### Disclosed Items Carried Forward (not independently overturned — see rules for this verification)

Carried from the prior report plus new items from the gap-closure re-review
(`19-REVIEW-GAPCLOSURE.md`), reported as they stand, not re-adjudicated by probing additional values:

- **CR-01 — closed 2026-09-15 by plan 19-11** (`66c3cb9be4`, `88e0c2c0b5`): backslash rejected and
  resolved-path `.parents` confinement. Re-probed the prior exploit live: `resolve_citation` now
  raises `Demo0ReportRefusedError: CITATION_OUTSIDE_CITABLE_DIR: '...\\..\\schemas\\...'`. T-19-35
  closed, severity kept `low` by developer selection (Q3 above).
- **GC-WR-01 (new, disclosed 2026-09-15):** the resolved-path confinement's `.parents` membership
  test compares case-insensitively on Windows; a junction into a case-variant `generated/DEMO` inside
  a case-sensitive directory escapes it. Reproduced by the code reviewer and independently by the
  orchestrator (`RESOLVED 'CASE-SIBLING'`). Carried as disclosed debt by developer selection ("Carry
  as disclosed debt (Recommended)", Q1) — not independently re-reproduced by this verifier (requires
  constructing an NTFS case-sensitive directory + junction; already reproduced twice, and re-opening
  a genuinely-performed developer ruling is the anti-pattern CLAUDE.md forbids).
- **GC-WR-02 (new, disclosed 2026-09-15):** a two-file symlink cycle makes `Path.resolve()` raise an
  uncaught `RuntimeError` instead of a governed refusal; fails closed (nothing written), but escapes
  as a traceback rather than `EXIT_REPORT_REFUSED`. Reproduced by the code reviewer and the
  orchestrator. Carried as disclosed debt by the same Q1 selection.
- **GC-WR-03 (new, disclosed 2026-09-15):** nulls nested *below* the 31 declared required-field
  pointers of the schema-less `evaluator_code_manifest` are still accepted (e.g. `files[*].size_bytes:
  null` returns a silent `MATCH` from `compare_manifest_to_tree`, never surfaced). Reproduced by the
  code reviewer; independently re-confirmed by this verifier via a direct probe: a `files[0].size_bytes:
  null` variant loaded through `load_summary_inputs` produced no refusal, exactly as disclosed.
  Carried as disclosed debt by developer selection ("Carry as disclosed debt (Recommended)", Q2).
  Beside it, an already-disclosed, out-of-scope finding from 19-10 (unfixed by design, per that
  plan's own G-6 scope boundary): `file_count` set to the float `11.0` silently passes the
  contradiction check (`11.0 != 11` evaluates `False` in Python) against an 11-entry `files` list;
  `file_count: true` beside a one-entry list passes the same way (`True == 1`). Recorded in
  `19-RECONCILIATION-DECISIONS.md` and `19-10-SUMMARY.md`, not re-reported as a new finding.
- **CR-02 — closed 2026-09-15 by plan 19-10** (`cafca14b45`, `21fed0fbd5`): `_is_empty_value` now
  treats `None` as empty (except `INPUT_NULL_PERMITTED_POINTERS`, currently only
  `/ems/latest_tag` — a tagless-repository legitimate null, D15-18); a non-list `files` is refused
  before any per-entry check. T-19-38, T-19-39 closed. Residual: GC-WR-03 above.
- **WR-01** (`demo0_summary.py:1096-1104`, unchanged, out of scope for the gap closure per G-6): the
  `no_contact` supporting-context command entry is unconditionally stamped `"measured_status":
  "MATCH"` regardless of what `no_contact` contains — no register row.
- **WR-02** (`demo0_summary.py`, `demo0_report.py`, unchanged, out of scope for the gap closure per
  G-6): a missing/unreadable `schemas/demo0_*.schema.json` raises an unhandled
  `FileNotFoundError`/`OSError` instead of the module's own governed refusal error — no register row.
  The gap-closure re-review notes GC-WR-02 is a *new* instance of this same ungoverned-exception
  class, introduced by the CR-01 fix.
- **IN-01** (unchanged): five input-artifact filename constants are duplicated verbatim between
  `demo0_summary.py` and `demo0_report.py` rather than imported once — DRY info item, no register row.
- **GC-IN-01..GC-IN-04** (new, informational, from the gap-closure re-review): an NTFS alternate data
  stream (`:`) in a citation path resolves hidden content without a directory escape; the
  confinement check and the file read use different, unrevalidated `Path` objects
  (check-then-use); M19-36's mutation killer converts a link-creation-failure `pytest.fail` into a
  false "kill" in the one-shot `observe_red` helper (the parametrized harness itself is not fooled);
  pre-existing unconstrained schema sub-objects (`candidate_field_diffs`, `facts`) accept null/loose
  shapes but are read by no Phase 19 code. None map to a register row; none block.
- **Node-ID survival raw diff = 1 — ruled adequate 2026-09-15** (Q4 above): the difference is a
  `__file__`-embedding parametrize ID; the underlying function and all three cases survive.
  `.planning/WINDOWS.md` entry 1 status is now `waived` with the ruling as its reason (confirmed by
  direct read).
- **`.planning/WINDOWS.md` added undeclared in `87b4a3377e` (19-08)** (unchanged): `19-08-SUMMARY.md`'s
  "Deviations from Plan" section still states "None," while the same SUMMARY documents creating a new
  file outside its declared surface. Reported as a documentation-accuracy finding, not a functional
  gap.
- **M19-23, M19-25 surviving mutants** (unchanged, `19-06`): recorded `kind: surviving` because their
  contradiction checks are structurally unreachable through a schema-valid record. Disclosed and
  rationalized in `19-06-SUMMARY.md`, not silently absorbed; not scored as a gap.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` | 15-section report | ✓ VERIFIED | Tracked, 15 `## ` headings; `test_the_committed_report_is_a_fresh_build_byte_for_byte` re-run: 1 passed |
| `generated/demo/demo_0_control_support_matrix.json` | 80-control matrix | ✓ VERIFIED | Tracked, unchanged by the gap closure |
| `generated/demo/demo_0_component_reuse_matrix.json` | reuse matrix | ✓ VERIFIED | Tracked, unchanged |
| `generated/demo/demo_0_runtime_gap_matrix.json` | gap matrix | ✓ VERIFIED | Tracked, unchanged |
| `generated/demo/demo_0_summary.json` | terminal summary | ✓ VERIFIED | Tracked; `DEMO_0_STATUS`, `NEXT_GATE` etc. re-confirmed populated by direct read, unchanged by the gap closure (per `19-CLOSE-MEASUREMENTS.md` § I, `git status --porcelain -- generated/demo docs/demo` empty) |
| `src/hayes_verify/demo0_summary.py` | summary builder + refusal grid | ✓ VERIFIED, gap closed | CR-02 fixed by plan 19-10; re-probed live (null `files`, non-list `files` both refused end-to-end); residual GC-WR-03 (nested nulls) carried as disclosed debt |
| `src/hayes_verify/demo0_report.py` | report builder + citation resolver | ✓ VERIFIED, gap closed | CR-01 fixed by plan 19-11; re-probed the prior exploit live (now refused); residual GC-WR-01/GC-WR-02 carried as disclosed debt |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `hayes_verify.demo0_summary` CLI | `generated/demo/demo_0_*.json` (7 inputs) | `load_summary_inputs` | ✓ WIRED | Re-confirmed by direct re-run: `--manifest-check` → `status: MATCH`, `EXIT=0` at current HEAD |
| `hayes_verify.demo0_report` CLI | `generated/demo/demo_0_summary.json` + `docs/demo/DEMO_0_REPORT_NARRATIVE.json` | `build_report`/`resolve_citation` | ✓ WIRED, confinement bypass fixed | `test_the_committed_report_is_a_fresh_build_byte_for_byte` re-run green; citation resolver now refuses the previously-successful backslash exploit |
| Refusal grid (`demo0_summary.load_summary_inputs`) | each of the seven required inputs | per-input defect checks | ✓ WIRED, gap closed | 136 of the grid's constructed defect cases pass (independently re-run); the `files: null` and non-list-`files` cases are now among them and refuse correctly (CR-02 closed) |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| CR-02 fix, low-level probe | `_validate_input_schema`/`_required_field_defects` against a `files: None, file_count: 0` copy of the committed manifest | `['files is not a list (observed NoneType)']`, `['INPUT_REQUIRED_FIELD_EMPTY: /files']` | ✓ PASS (confirms CR-02 fixed) |
| CR-02 fix, end-to-end probe | `load_summary_inputs` against a scratch fixture-tree copy with `files: null` | `Demo0SummaryRefusedError: evaluator_code_manifest: INPUT_REQUIRED_FIELD_EMPTY: /files` | ✓ PASS |
| CR-02 fix, non-list `files` | `load_summary_inputs` with `files: "not-a-list"` | `Demo0SummaryRefusedError: evaluator_code_manifest: INPUT_SCHEMA_INVALID: files is not a list (observed str)` | ✓ PASS |
| GC-WR-03 residual, confirmed present | `load_summary_inputs` with `files[0].size_bytes: null` | No refusal (matches the disclosed residual exactly) | ✓ PASS (confirms disclosed debt, not silently fixed nor silently worse) |
| CR-01 fix, prior exploit re-probed | `resolve_citation('generated/demo/..\\..\\schemas\\demo0_summary.schema.json#/title', repository_root=...)` | `Demo0ReportRefusedError: CITATION_OUTSIDE_CITABLE_DIR: '...'` | ✓ PASS (confirms CR-01 fixed) |
| Refusal grid, full re-run | `pytest tests/test_demo0_terminal_refusals.py` | `136 passed in 95.26s` | ✓ PASS |
| Mutation kills M19-32..M19-36 | `pytest tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control -k "M19-32 or M19-33 or M19-34 or M19-35 or M19-36"` | `5 passed, 31 deselected in 53.83s` | ✓ PASS |
| Report tests, full re-run | `pytest tests/test_demo0_report.py` | `35 passed in 2.04s` | ✓ PASS |
| Determinism, full re-run (regression, `demo0_summary.py` was touched) | `pytest tests/test_demo0_terminal_determinism.py` | `14 passed in 86.74s` | ✓ PASS |
| Terminal-gate no-ruling + summary schema, byte-exact report (regression) | `pytest "tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte" tests/test_demo0_terminal_gate_no_ruling.py tests/test_demo0_summary_schema.py` | `46 passed in 0.68s` | ✓ PASS |
| Manifest-check at current HEAD | `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` | `"status": "MATCH"`, `EXIT=0` | ✓ PASS |
| Test-diff strengthening check | `git diff d626dcdc6b..HEAD -- tests/test_demo0_terminal_refusals.py tests/test_demo0_report.py tests/test_demo0_summary_mutation_kills.py` — inspected all 5 removed lines | Two mutant-registry-count assertions widened (31→36 mutants, 13→18 function-kind); no assertion weakened or removed | ✓ PASS |
| The gap-closure surface declared debt-marker-free | `grep -nE "TBD\|FIXME\|XXX\|TODO\|HACK\|PLACEHOLDER" demo0_summary.py demo0_report.py test_demo0_terminal_refusals.py test_demo0_report.py test_demo0_summary_mutation_kills.py` | no matches | ✓ PASS |

**Full-suite run:** not taken by this verifier — D19-38 as amended permits exactly one further
qualifying run, already spent by 19-13 (`R2_D19_36_VERDICT: MET`). § H's original `UNMET` run and run
2's `MET` verdict are both taken as reported and cross-checked against `19-CLOSE-MEASUREMENTS.md`'s
own text (§§ H, N) — both are present, neither overwrites the other.

**Process note (self-disclosed):** all pytest commands in this re-verification ran without
`--basetemp` (per this task's instruction), so they used `pyproject.toml`'s gitignored
`.pytest-temp`. `ls -d .pytest-temp*` before and after every run showed exactly one directory,
`.pytest-temp`, at the repository root — no stray non-ignored directory was created. `tasklist` for
`python.exe` was checked before every run and returned no matching tasks both before and after.

### Requirements Coverage

| Requirement | Source Plan(s) | Status | Evidence |
|---|---|---|---|
| AUTH-01 | 19-01, 19-02, 19-03 | ✓ SATISFIED (regression, unchanged) | REQUIREMENTS.md: "Complete 2026-09-14"; untouched by the gap closure's two-file surface (`demo0_summary.py`, `demo0_report.py` changes are confined to the null/confinement checks) |
| OUT-01 | 19-01, 19-05 | ✓ SATISFIED (regression, unchanged) | Report + JSON artifacts tracked at spec paths, re-confirmed |
| OUT-02 | 19-01, 19-05, 19-11 | ✓ SATISFIED, gap closed | 15 sections confirmed; CR-01 fixed by 19-11, re-probed live; GC-WR-01/GC-WR-02 disclosed as carried debt, matching REQUIREMENTS.md's own text |
| OUT-03 | 19-01, 19-03, 19-05 | ✓ SATISFIED (regression, unchanged) | Provenance tests re-run green via the combined 46-passed spot-check above |
| OUT-04 | 19-01, 19-02, 19-04, 19-08, 19-09 | ✓ SATISFIED (regression, unchanged) | `DEMO_0_STATUS`/`BLOCKING_REASON`/`NEXT_GATE` confirmed by direct read, byte-identical to the prior verification |
| TEST-01 | 19-07 | ✓ SATISFIED (regression re-run) | `tests/test_demo0_terminal_determinism.py` re-run independently: 14 passed |
| TEST-02 | 19-03, 19-06, 19-10 | ✓ SATISFIED, gap closed | CR-02 fixed by 19-10, independently reproduced closed above; REQUIREMENTS.md ticked "Complete 2026-09-15" with a derivation citing the RED-first grid (32 failed, 104 passed) and M19-32..M19-34; this verifier judges the tick earned — GC-WR-03 is correctly disclosed as not part of this tick's scope |
| TEST-03 | 19-08, 19-09, 19-12, 19-13 | ✓ SATISFIED, gap closed | Run 2 `R2_D19_36_VERDICT: MET`; REQUIREMENTS.md ticked "Complete 2026-09-15" with a derivation citing run 2's measured summary, the manifest-check MATCH, and the test-diff audit; this verifier judges the tick earned — § H's `UNMET` verdict correctly stands unchanged beside run 2, not erased |

**Orphaned requirements check:** `grep -n "| 19 |" .planning/REQUIREMENTS.md` returns exactly the 8
IDs above, and every plan's `requirements:` frontmatter field (19-01 through 19-13) covers all 8
between them (19-10→TEST-02, 19-11→OUT-02, 19-12→TEST-03, 19-13→TEST-03). No orphaned requirement
rows found for Phase 19.

**On the stale ROADMAP tracking row:** `.planning/ROADMAP.md`'s Phase 19 phase-line checkbox (line
103) and its Progress-table row (line 942, `0/9 | Not Started`) are both stale — they predate the
gap-closure plans and this re-verification. Per this task's dispatch instructions, this is
deliberately deferred pending this result and is not treated as a gap in the phase's delivery.

### Anti-Patterns Found

| File | Line(s) | Pattern | Severity | Impact |
|------|---------|---------|----------|--------|
| `src/hayes_verify/demo0_summary.py` | 201-225, 290-293 | Nulls nested below the 31 declared required-field pointers of the schema-less manifest still accepted (GC-WR-03) | ⚠️ Warning | Disclosed debt, developer-carried; not a blocker per Q2 |
| `src/hayes_verify/demo0_report.py` | 343-348 | Case-insensitive `.parents` membership lets a case-variant junction escape (GC-WR-01) | ⚠️ Warning | Disclosed debt, developer-carried; not a blocker per Q1 |
| `src/hayes_verify/demo0_report.py` | 343-347, 389-393 | Symlink cycle raises uncaught `RuntimeError` instead of a governed refusal (GC-WR-02); fails closed | ⚠️ Warning | Disclosed debt, developer-carried; not a blocker per Q1; new instance of the WR-02 class |
| `src/hayes_verify/demo0_summary.py` | 1096-1104 | Hardcoded `"measured_status": "MATCH"` regardless of actual content (WR-01) | ⚠️ Warning | Unchanged, out of gap-closure scope, no register row |
| `src/hayes_verify/demo0_summary.py`, `demo0_report.py` | schema reads | Unwrapped `FileNotFoundError`/`OSError` on schema read (WR-02) | ⚠️ Warning | Unchanged, out of gap-closure scope, no register row |
| `src/hayes_verify/demo0_report.py` | 68, 370-379 | Denylist (backslash only) rather than allowlist on citation path characters; an NTFS ADS `:` resolves hidden content without a directory escape (GC-IN-01) | ℹ️ Info | No directory escape; informational |
| `src/hayes_verify/demo0_summary.py`, `demo0_report.py` | filename constants | Duplicated filename constants (IN-01) | ℹ️ Info | DRY violation, drift risk, unchanged |
| `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-08-SUMMARY.md` | "Deviations from Plan" | Claims "None" while the same SUMMARY documents creating an undeclared `.planning/WINDOWS.md` | ℹ️ Info | Documentation-accuracy inconsistency, unchanged |

No `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER` debt markers found in the five files most
centrally reviewed by the gap closure (`demo0_summary.py`, `demo0_report.py`,
`test_demo0_terminal_refusals.py`, `test_demo0_report.py`, `test_demo0_summary_mutation_kills.py`).

### Items Requiring Developer Judgment (not ruled on here)

All items previously listed here (node-ID adequacy, TEST-03 remediation route, CR-01 severity) have
been resolved by verbatim developer rulings — see "Resolved Since Prior Verification" above. One item
remains, and remains by design, not as an oversight:

1. **`NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`.** Confirmed reached and not performed by
   direct read of the committed `generated/demo/demo_0_summary.json`. No outcome is recorded and none
   is inferred by this verification. The developer explicitly deferred this review on 2026-09-15
   ("Defer until gaps close (Recommended)"); the gaps have now closed (this report), but performing
   the actual `HUMAN_DEMO_0_RECONCILIATION_REVIEW` itself remains a future action for the developer,
   outside the scope of what any phase-19 plan or this verification can perform or infer.

Two further items are carried as developer-selected disclosed debt, not open judgment calls (the
developer has already ruled on them, "Carry as disclosed debt (Recommended)"): GC-WR-01/GC-WR-02
(residual against the CR-01 fix) and GC-WR-03 (residual against the CR-02 fix). Nothing further is
asked of the developer regarding these three unless a later phase proposes a fix plan.

### Gaps Summary

**No gaps remain.** Both of the prior report's FAILED truths (SC4/TEST-02, SC5/TEST-03) are now
`✓ VERIFIED`, closed by developer-authorized gap-closure plans 19-10 through 19-13 and independently
re-confirmed live by this verifier — not taken on the SUMMARY narratives' word. All five ROADMAP
Success Criteria are met. `19-SECURITY.md` records `threats_open: 0` of 91 (re-audit 2026-09-15).

The phase's own stated goal is now fully achieved on the evidence: the required artifacts exist and
are populated from measured values (SC1, SC2); determinism is proven by a passing behavioral test
(SC3); the reconciliation tooling now fails closed on the malformed/missing inputs the gap closure
targeted (SC4); a full-suite measurement (run 2) shows the suite no less green than the v2.1 baseline,
with a written record confirming no evaluator/control semantics changed and no existing test was
relaxed (SC5, § H's original UNMET run preserved beside it, not erased).

The report is nonetheless `status: human_needed`, not `passed`, for exactly one reason: the terminal
gate `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` remains — correctly, by design — reached and not
performed. This is not a defect to close; it is the intended terminal state SC2 itself requires, and
no agent may resolve it. Three residual, developer-selected "carried as disclosed debt" findings
(GC-WR-01, GC-WR-02, GC-WR-03) remain in the record as informational items, not gaps — the developer
has already ruled on each, and none is a blocker.

---

_Verified: 2026-09-15_
_Verifier: Claude (gsd-verifier)_
