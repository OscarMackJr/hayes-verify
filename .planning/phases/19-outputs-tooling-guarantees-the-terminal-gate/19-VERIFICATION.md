---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
verified: 2026-09-15T16:20:00Z
status: passed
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
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CHECKPOINT-DEMO0-REVIEW-2.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CHECKPOINT-DEMO0-REVIEW.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CHECKPOINT-GAPCLOSURE-REVIEW.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-REVIEW-GAPCLOSURE.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-REVIEW.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-SECURITY.md"
  - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-UAT.md"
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
covered_digest: "v1:sha256:d82dbf11c671e78e65af220a06d0dd6c6d5698cbf4f01bec4280a14427926634"
behavior_unverified: 0
overrides_applied: 0
re_verification:
  previous_status: human_needed
  previous_score: 5/5
  gaps_closed: []
  gaps_remaining: []
  regressions: []
---

# Phase 19: Outputs, Tooling Guarantees & the Terminal Gate Verification Report

**Phase Goal:** The four required artifacts exist and are populated from measured values, the
reconciliation tooling is proven deterministic and fail-closed on malformed and missing inputs,
nothing existing is weakened to make DEMO-0 pass, and the terminal state — ready or blocked — is
recorded honestly at `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`, reached and not performed.

**Verified:** 2026-09-15
**Status:** passed
**Re-verification:** Yes — final, after the developer's `HUMAN_DEMO_0_RECONCILIATION_REVIEW` ruling
(prior report `3a94a59c93`: human_needed, 5/5)

## Final Re-Verification Summary

This is the third and final verification pass for Phase 19. The prior report (`3a94a59c93`,
human_needed, 5/5) found all five ROADMAP Success Criteria `✓ VERIFIED` with exactly one open item:
the terminal human checkpoint `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`, which by design no
agent may resolve.

**Confirmed scope of change since `3a94a59c93`:** `git diff --name-only 3a94a59c93 HEAD` shows only
six paths, all under `.planning/`: `.planning/HANDOFF.json` (deleted — its remaining-tasks list was
fully consumed), `.planning/ROADMAP.md` (Phase 19 phase-line checkbox and Progress-table row ticked),
`.planning/STATE.md` (position/progress narrative updated by hand), the phase's
`.continue-here.md` (retired — no resume point remains), `19-CHECKPOINT-DEMO0-REVIEW-2.md` (new), and
`19-UAT.md` (test 1 now `pass`). No source file, test file, schema, or `generated/`/`docs/` artifact
changed. This means none of the five previously-verified truths, artifacts, key links, or behavioral
spot-checks have any new code surface to re-examine — this pass re-runs no tests and no probes, and
carries every prior finding forward unless this section says otherwise.

**The terminal checkpoint has now been performed by the developer.** On 2026-09-15, at the
orchestrating session's own `AskUserQuestion`, with no subagent relay between question and answer,
the developer selected, verbatim: **`Accept the BLOCKED record (Recommended)`** — recorded in full,
with its relay path and the exact state at the time of asking, in
`19-CHECKPOINT-DEMO0-REVIEW-2.md`, and confirmed independently in `19-UAT.md` test 1 (`result: pass`).
This selection is the developer's own ruling, not agent-authored text: the option marked
"(Recommended)" was the orchestrator's own labelled recommendation, and choosing it is what makes it
the developer's decision, per CLAUDE.md's "Human checkpoints" rule. I did not re-rule on it, did not
discard it, and did not treat its absence from my own transcript as evidence against it, per
CLAUDE.md's "Never re-open a genuinely-performed checkpoint" anti-pattern — I verified it exists,
verified its relay path, and moved it to resolved.

**What the ruling means, and what it does not.** The developer accepted `DEMO_0_STATUS: BLOCKED`
(`BLOCKING_REASON: LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`) as an honest record of current capability.
It does not change `DEMO_0_STATUS`, does not resolve `LIVE_ASSESSMENTS_EXECUTED`, and does not make
any control demo-eligible. The carried debt (GC-WR-01..03, WR-01, WR-02, IN-01, `file_count`
11.0/true, M19-23/M19-25 surviving) stays tracked separately and is **not** accepted as risk by this
ruling. **Explicitly: nothing beyond DEMO-0 is authorized by this acceptance** (spec §18; CLAUDE.md
scope) — no DEMO-1, no external target named, evaluated, contacted, or authorized, no live run,
evidence acquisition, result persistence, GitHub App use, workflow dispatch, push, merge, or binding
activation. **No agent ruled on this gate at any point** — the ruling is the developer's, given
directly, and is recorded as such.

By design, the generated artifacts remain byte-unchanged by this ruling: `demo_0_summary.json`'s
`next_gate_record.gate_state` stays `REACHED_NOT_PERFORMED` and `performable_by:
HUMAN_REVIEWER_ONLY`, confirmed by direct re-read (`generated/demo/demo_0_summary.json` lines
198-202). This is not a defect — `tests/test_demo0_summary_schema.py::test_the_gate_state_cannot_claim_the_gate_was_performed`
exists precisely so the generated record can never encode a ruling; the performed review lives in the
checkpoint record and 19-UAT.md, exactly where the schema requires it to live.

**ROADMAP tracking is now current.** The prior report's disclosed "stale ROADMAP tracking row" finding
is resolved: `git diff 3a94a59c93 HEAD -- .planning/ROADMAP.md` shows the Phase 19 phase-line checkbox
flipped `[ ]` → `[x]` and the Progress-table row changed from `0/9 | Not Started | -` to `13/13 |
Complete | 2026-09-15`. This is no longer carried as an open item.

With the sole remaining human-verification item now resolved by a genuine, verbatim-recorded
developer ruling, and no gap, no FAILED truth, no missing/stub artifact, and no unwired key link at
any point in this phase's history that was not itself already closed and independently re-confirmed,
overall status moves from `human_needed` to **`passed`**.

## Goal Achievement

### Observable Truths (ROADMAP.md Phase 19 Success Criteria, verbatim intent)

Unchanged from the prior report — no source, test, or artifact this table depends on changed since
`3a94a59c93`. Carried forward without re-probing (nothing executable changed to re-probe).

| # | Truth (SC) | Status | Evidence |
|---|------------|--------|----------|
| 1 | SC1: The four artifacts exist at the spec's paths (or documented deviation); report carries all fifteen § 13 sections with every quantitative claim naming its source; `demo_0_summary.json` carries every § 13 key populated from measured values with a check proving no field is left at template default | ✓ VERIFIED (regression, unchanged; naming caveat carried, see below) | Report + `generated/demo/demo_0_*.json` (8 files) tracked; report carries 15 `## ` headings |
| 2 | SC2: `DEMO_0_STATUS` recorded as `READY_FOR_SPECIFICATION` (with `CONTROL_POPULATION = 80_OF_80` and five zero counters) or `BLOCKED` with exact `BLOCKING_REASON`; `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` recorded reached and not performed, five counters measured not asserted, no ruling authored or inferred | ✓ VERIFIED (regression, unchanged) | Re-confirmed by direct read of the committed `generated/demo/demo_0_summary.json`: `DEMO_0_STATUS: BLOCKED`, `BLOCKING_REASON: LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`, `NEXT_GATE: HUMAN_DEMO_0_RECONCILIATION_REVIEW`, `next_gate_record.gate_state: REACHED_NOT_PERFORMED`, `performable_by: HUMAN_REVIEWER_ONLY` — byte-identical to both prior reports; nothing in this final round touched these fields (confirmed: `generated/demo/` does not appear in `git diff --name-only 3a94a59c93 HEAD`) |
| 3 | SC3: A test proves repeated execution over unchanged inputs produces semantically equivalent, deterministically ordered output — a test that would fail under set or dict iteration order | ✓ VERIFIED (regression, unchanged) | `tests/test_demo0_terminal_determinism.py` unchanged since the prior report's independent re-run (`14 passed in 86.74s`); no source it exercises changed in this round |
| 4 | SC4: Each of a malformed registry, a missing required source, an unknown control ID, and an unparseable catalog is observed RED against the defect it is meant to catch before its own governed-refusal test is trusted | ✓ VERIFIED (regression, unchanged) | CR-02 closed by 19-10, independently re-confirmed live in the prior report (`136 passed`, mutants M19-32..M19-34 killed); `19-SECURITY.md`: `threats_open: 0` of 91. No refusal-grid or summary-loader code changed in this round |
| 5 | SC5: A full-suite measurement shows the suite no smaller and no less green than the v2.1 close baseline (1305 passed, 0 failed); a written record confirms no existing evaluator or control semantics changed and no existing test was relaxed or deleted | ✓ VERIFIED (regression, unchanged) | Run 2 (`19-CLOSE-MEASUREMENTS.md` § N, `19-13`): `2 failed, 2481 passed in 927.23s`, both failures the pre-existing accepted-residual pair, `R2_D19_36_VERDICT: MET`; § H's original `3 failed, 2432 passed`, `D19_36_VERDICT: UNMET` stands unchanged beside it, not overwritten. § H's third failure was `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`, an unaccounted-for-skip failure caused by that run's own mandatory, non-gitignored `--basetemp=.pytest-temp-19-full` (45 newly unreadable paths under it; zero credential or key material found); run 2 took no `--basetemp`, so the gitignored `.pytest-temp` applied instead and that failure did not recur — run 2's two `FAILED` lines are only the accepted-residual pair. No test or reconciliation-tooling file changed in this round, so this verifier took no new full-suite run — none was needed or authorized (D19-38 as amended permitted exactly one further run, already spent by 19-13) |

**Score:** 5/5 truths verified (0 present, behavior-unverified)

**On SC1's naming caveat (carried forward, unchanged):** ROADMAP.md and REQUIREMENTS.md both say "the
four artifacts"/"the four required artifacts," but the spec's § 13 (and REQUIREMENTS.md's own OUT-01
bullet text) names more paths in practice: the human-readable report plus the `generated/demo/demo_0_*.json`
files (8 tracked at HEAD, up from 4 named in the original spec framing — the additional files predate
Phase 19 and are unaffected by it). All are tracked; this is a documentation/counting inconsistency
carried through ROADMAP and REQUIREMENTS from both prior reports, not a missing artifact. Reported for
the developer's awareness, not scored as a gap.

### Resolved Since Prior Verification (developer rulings, verbatim; not re-adjudicated here)

**The terminal checkpoint — `HUMAN_DEMO_0_RECONCILIATION_REVIEW` — is now performed and resolved.**
This was the prior report's single remaining `human_verification` item, carried from the phase's
design intent (not a defect). On 2026-09-15, at the orchestrating session's own `AskUserQuestion`,
with no subagent between question and answer:

1. **Q1 — how to proceed at resume:** `Do the DEMO-0 review now (Recommended)`.
2. **Q2 — the DEMO-0 gate ruling:** `Accept the BLOCKED record (Recommended)` — the DEMO-0
   reconciliation (`DEMO_0_STATUS BLOCKED`, `BLOCKING_REASON LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`) is
   accepted as an honest record of current capability; the carried debt stays tracked separately, not
   accepted as risk; nothing beyond DEMO-0 is authorized (spec §18).

Both selections are recorded verbatim, with the exact question text and every offered option, in
`19-CHECKPOINT-DEMO0-REVIEW-2.md`; the outcome is independently confirmed in `19-UAT.md` test 1
(`result: pass`). The generated record (`demo_0_summary.json`) is byte-unchanged by this ruling — its
`next_gate_record.gate_state` stays `REACHED_NOT_PERFORMED` by schema design
(`tests/test_demo0_summary_schema.py::test_the_gate_state_cannot_claim_the_gate_was_performed`); the
performed review is recorded only in the checkpoint file and 19-UAT.md, which is exactly where the
schema requires it to live, not a gap.

This checkpoint's earlier deferral, and the four items resolved at the prior verification round
(CR-01/CR-02 fix authorization, TEST-03 remediation route, node-ID survival adequacy, CR-01 severity
re-examination — all at `19-CHECKPOINT-DEMO0-REVIEW.md` and `19-CHECKPOINT-GAPCLOSURE-REVIEW.md`,
2026-09-15), are unchanged and not re-adjudicated here; see the prior report (`3a94a59c93`) for their
full verbatim text, which this report does not repeat.

### Disclosed Items Carried Forward (not independently overturned — see rules for this verification)

Every disclosed item from the prior report (`3a94a59c93`) is carried forward unchanged, because no
file any of them depends on changed in this round (confirmed by the six-path diff above). Reproduced
here in full so this report is self-contained and nothing is silently dropped:

- **CR-01 — closed 2026-09-15 by plan 19-11** (`66c3cb9be4`, `88e0c2c0b5`): backslash rejected and
  resolved-path `.parents` confinement. T-19-35 closed, severity kept `low` by developer selection.
- **GC-WR-01 (disclosed 2026-09-15):** the resolved-path confinement's `.parents` membership test
  compares case-insensitively on Windows; a junction into a case-variant `generated/DEMO` inside a
  case-sensitive directory escapes it. Reproduced twice (code reviewer, orchestrator). Carried as
  disclosed debt by developer selection ("Carry as disclosed debt (Recommended)",
  `19-CHECKPOINT-GAPCLOSURE-REVIEW.md` Q1) — accepting the DEMO-0 record does not accept this as risk;
  it stays tracked separately.
- **GC-WR-02 (disclosed 2026-09-15):** a two-file symlink cycle makes `Path.resolve()` raise an
  uncaught `RuntimeError` instead of a governed refusal; fails closed (nothing written), but escapes
  as a traceback rather than `EXIT_REPORT_REFUSED`. Reproduced twice. Carried as disclosed debt by the
  same Q1 selection.
- **GC-WR-03 (disclosed 2026-09-15):** nulls nested *below* the 31 declared required-field pointers of
  the schema-less `evaluator_code_manifest` are still accepted (e.g. `files[*].size_bytes: null`
  returns a silent `MATCH` from `compare_manifest_to_tree`, never surfaced). Reproduced by the code
  reviewer and independently re-confirmed live by the prior verification round. Carried as disclosed
  debt by developer selection ("Carry as disclosed debt (Recommended)", Q2). Beside it, an
  already-disclosed, out-of-scope finding from 19-10 (unfixed by design, per that plan's own G-6 scope
  boundary): `file_count` set to the float `11.0` silently passes the contradiction check (`11.0 != 11`
  evaluates `False` in Python) against an 11-entry `files` list; `file_count: true` beside a one-entry
  list passes the same way (`True == 1`). Recorded in `19-RECONCILIATION-DECISIONS.md` and
  `19-10-SUMMARY.md`, not re-reported as a new finding.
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
  GC-WR-02 is a *new* instance of this same ungoverned-exception class, introduced by the CR-01 fix.
- **IN-01** (unchanged): five input-artifact filename constants are duplicated verbatim between
  `demo0_summary.py` and `demo0_report.py` rather than imported once — DRY info item, no register row.
- **GC-IN-01..GC-IN-04** (informational, from the gap-closure re-review): an NTFS alternate data
  stream (`:`) in a citation path resolves hidden content without a directory escape; the confinement
  check and the file read use different, unrevalidated `Path` objects (check-then-use); M19-36's
  mutation killer converts a link-creation-failure `pytest.fail` into a false "kill" in the one-shot
  `observe_red` helper (the parametrized harness itself is not fooled); pre-existing unconstrained
  schema sub-objects (`candidate_field_diffs`, `facts`) accept null/loose shapes but are read by no
  Phase 19 code. None map to a register row; none block.
- **Node-ID survival raw diff = 1 — ruled adequate 2026-09-15** (Q4, prior round): the difference is a
  `__file__`-embedding parametrize ID; the underlying function and all three cases survive.
  `.planning/WINDOWS.md` entry 1 status is `waived` with the ruling as its reason (confirmed by direct
  read; unchanged since — `.planning/WINDOWS.md` does not appear in the six-path diff).
- **`.planning/WINDOWS.md` added undeclared in `87b4a3377e` (19-08)** (unchanged): `19-08-SUMMARY.md`'s
  "Deviations from Plan" section still states "None," while the same SUMMARY documents creating a new
  file outside its declared surface. Reported as a documentation-accuracy finding, not a functional
  gap.
- **M19-23, M19-25 surviving mutants** (unchanged, `19-06`): recorded `kind: surviving` because their
  contradiction checks are structurally unreachable through a schema-valid record. Disclosed and
  rationalized in `19-06-SUMMARY.md`, not silently absorbed; not scored as a gap.
- **`19-VALIDATION.md`: `nyquist_compliant: false`** (unchanged): the gap-closure validation re-audit
  left `nyquist_compliant` false because GC-WR-01..03 are uncovered by a passing test; this is
  consistent with all three being carried as disclosed debt rather than fixed, and is not itself a
  gap in this phase's delivery.

None of these items were re-probed in this final round — no file any of them depends on changed since
`3a94a59c93` (confirmed by the six-path diff). They are reported exactly as the prior round measured
them, per this task's own carry-forward instruction.

### Required Artifacts

Unchanged from the prior report — no artifact file changed in this round.

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` | 15-section report | ✓ VERIFIED | Tracked, 15 `## ` headings; unchanged since prior round's fresh-build byte-exact re-run |
| `generated/demo/demo_0_control_support_matrix.json` | 80-control matrix | ✓ VERIFIED | Tracked, unchanged |
| `generated/demo/demo_0_component_reuse_matrix.json` | reuse matrix | ✓ VERIFIED | Tracked, unchanged |
| `generated/demo/demo_0_runtime_gap_matrix.json` | gap matrix | ✓ VERIFIED | Tracked, unchanged |
| `generated/demo/demo_0_summary.json` | terminal summary | ✓ VERIFIED | Tracked; `DEMO_0_STATUS`, `NEXT_GATE`, `next_gate_record.gate_state` re-confirmed populated and unchanged by direct read |
| `src/hayes_verify/demo0_summary.py` | summary builder + refusal grid | ✓ VERIFIED, gap closed | CR-02 fixed by plan 19-10; unchanged since; residual GC-WR-03 (nested nulls) carried as disclosed debt |
| `src/hayes_verify/demo0_report.py` | report builder + citation resolver | ✓ VERIFIED, gap closed | CR-01 fixed by plan 19-11; unchanged since; residual GC-WR-01/GC-WR-02 carried as disclosed debt |

### Key Link Verification

Unchanged from the prior report — no wiring surface changed in this round.

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `hayes_verify.demo0_summary` CLI | `generated/demo/demo_0_*.json` (7 inputs) | `load_summary_inputs` | ✓ WIRED | Unchanged since prior round's `--manifest-check` → `status: MATCH`, `EXIT=0` |
| `hayes_verify.demo0_report` CLI | `generated/demo/demo_0_summary.json` + `docs/demo/DEMO_0_REPORT_NARRATIVE.json` | `build_report`/`resolve_citation` | ✓ WIRED, confinement bypass fixed | Unchanged since; citation resolver refuses the previously-successful backslash exploit |
| Refusal grid (`demo0_summary.load_summary_inputs`) | each of the seven required inputs | per-input defect checks | ✓ WIRED, gap closed | Unchanged since; `files: null` and non-list-`files` refuse correctly (CR-02 closed) |

### Behavioral Spot-Checks

**No new spot-checks were run in this round.** Per this task's binding rules, no pytest and no probes
were executed — nothing executable changed since `3a94a59c93` to justify re-running them (confirmed by
the six-path, `.planning/`-only diff above). The full set of spot-checks the prior round independently
re-ran (CR-02 fix probes, CR-01 fix probe, GC-WR-03 residual probe, the 136-case refusal grid, the
mutation-kill run, report/determinism/terminal-gate test re-runs, the manifest-check re-run, and the
test-diff strengthening check) stands as reported there and is not repeated here.

### Probe Execution

No probes declared for this phase (`scripts/*/tests/probe-*.sh` not referenced by any Phase 19 PLAN or
SUMMARY). Skipped, unchanged from the prior round.

**Full-suite run:** not taken by this verifier, in either the prior round or this one — D19-38 as
amended permitted exactly one further qualifying run, already spent by 19-13
(`R2_D19_36_VERDICT: MET`). § H's original `UNMET` run and run 2's `MET` verdict are both present in
`19-CLOSE-MEASUREMENTS.md` (§§ H, N) and neither overwrites the other — confirmed unchanged in this
round (`19-CLOSE-MEASUREMENTS.md` does not appear in the six-path diff).

**Process note (this round):** this verification read files and ran `git` commands only. `tasklist`
for `python.exe` returned no matching tasks before this round began. `git status --porcelain` at the
start of this round showed exactly the six `.planning/` paths already committed at HEAD `8dc05d1ad9`
beyond the file this report itself updates.

### Requirements Coverage

Unchanged from the prior report — no requirement's supporting evidence changed in this round.

| Requirement | Source Plan(s) | Status | Evidence |
|---|---|---|---|
| AUTH-01 | 19-01, 19-02, 19-03 | ✓ SATISFIED (regression, unchanged) | REQUIREMENTS.md: "Complete 2026-09-14"; untouched by this round |
| OUT-01 | 19-01, 19-05 | ✓ SATISFIED (regression, unchanged) | Report + JSON artifacts tracked at spec paths |
| OUT-02 | 19-01, 19-05, 19-11 | ✓ SATISFIED (regression, unchanged) | 15 sections confirmed; CR-01 fixed by 19-11; GC-WR-01/GC-WR-02 disclosed as carried debt |
| OUT-03 | 19-01, 19-03, 19-05 | ✓ SATISFIED (regression, unchanged) | Provenance tests unchanged since prior round's green re-run |
| OUT-04 | 19-01, 19-02, 19-04, 19-08, 19-09 | ✓ SATISFIED (regression, unchanged) | `DEMO_0_STATUS`/`BLOCKING_REASON`/`NEXT_GATE` confirmed by direct read, byte-identical to both prior reports |
| TEST-01 | 19-07 | ✓ SATISFIED (regression, unchanged) | `tests/test_demo0_terminal_determinism.py` unchanged since prior round's re-run: 14 passed |
| TEST-02 | 19-03, 19-06, 19-10 | ✓ SATISFIED, gap closed (prior round) | CR-02 fixed by 19-10; REQUIREMENTS.md ticked "Complete 2026-09-15" with a derivation |
| TEST-03 | 19-08, 19-09, 19-12, 19-13 | ✓ SATISFIED, gap closed (prior round) | Run 2 `R2_D19_36_VERDICT: MET`; REQUIREMENTS.md ticked "Complete 2026-09-15" with a derivation |

**Orphaned requirements check:** unchanged since the prior round — `grep -n "| 19 |"
.planning/REQUIREMENTS.md` still returns exactly the 8 IDs above, all covered by plans 19-01 through
19-13 between them. No orphaned requirement rows for Phase 19.

### Anti-Patterns Found

Unchanged from the prior report — same five source files, none modified in this round.

| File | Line(s) | Pattern | Severity | Impact |
|------|---------|---------|----------|--------|
| `src/hayes_verify/demo0_summary.py` | 201-225, 290-293 | Nulls nested below the 31 declared required-field pointers of the schema-less manifest still accepted (GC-WR-03) | ⚠️ Warning | Disclosed debt, developer-carried; not a blocker |
| `src/hayes_verify/demo0_report.py` | 343-348 | Case-insensitive `.parents` membership lets a case-variant junction escape (GC-WR-01) | ⚠️ Warning | Disclosed debt, developer-carried; not a blocker |
| `src/hayes_verify/demo0_report.py` | 343-347, 389-393 | Symlink cycle raises uncaught `RuntimeError` instead of a governed refusal (GC-WR-02); fails closed | ⚠️ Warning | Disclosed debt, developer-carried; not a blocker; new instance of the WR-02 class |
| `src/hayes_verify/demo0_summary.py` | 1096-1104 | Hardcoded `"measured_status": "MATCH"` regardless of actual content (WR-01) | ⚠️ Warning | Unchanged, out of gap-closure scope, no register row |
| `src/hayes_verify/demo0_summary.py`, `demo0_report.py` | schema reads | Unwrapped `FileNotFoundError`/`OSError` on schema read (WR-02) | ⚠️ Warning | Unchanged, out of gap-closure scope, no register row |
| `src/hayes_verify/demo0_report.py` | 68, 370-379 | Denylist (backslash only) rather than allowlist on citation path characters; an NTFS ADS `:` resolves hidden content without a directory escape (GC-IN-01) | ℹ️ Info | No directory escape; informational |
| `src/hayes_verify/demo0_summary.py`, `demo0_report.py` | filename constants | Duplicated filename constants (IN-01) | ℹ️ Info | DRY violation, drift risk, unchanged |
| `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-08-SUMMARY.md` | "Deviations from Plan" | Claims "None" while the same SUMMARY documents creating an undeclared `.planning/WINDOWS.md` | ℹ️ Info | Documentation-accuracy inconsistency, unchanged |

No `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER` debt markers in any of the six paths that changed
in this final round (`.planning/HANDOFF.json` deleted, `.planning/ROADMAP.md`, `.planning/STATE.md`,
`.continue-here.md`, `19-CHECKPOINT-DEMO0-REVIEW-2.md`, `19-UAT.md` — all planning-record prose, none
containing a debt marker).

### Scope Confirmation (spec §18)

Stated explicitly, per this task's dispatch instructions: **accepting the BLOCKED record authorizes
nothing beyond DEMO-0.** No DEMO-1 is authorized. No external target is named, evaluated, contacted,
or authorized. No live run, evidence acquisition, result persistence, GitHub App use against the
target repository, workflow dispatch, push, merge, or binding activation is authorized by this
acceptance or by this verification. **No agent — including this one — ruled on the
`HUMAN_DEMO_0_RECONCILIATION_REVIEW` gate at any point.** The ruling is, and remains, the developer's
own, given directly at the orchestrating session's own `AskUserQuestion` and recorded verbatim.

### Items Requiring Developer Judgment (not ruled on here)

None remain open. The one item that remained after the prior verification round —
`NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` — has been performed by the developer (see "Resolved
Since Prior Verification" above) and is not re-opened here. The three developer-selected disclosed-debt
items (GC-WR-01/GC-WR-02, GC-WR-03) remain tracked as carried debt, not open judgment calls — nothing
further is asked of the developer regarding them unless a later phase proposes a fix plan.

### Gaps Summary

**No gaps.** All five ROADMAP Success Criteria remain `✓ VERIFIED`, unchanged and unregressed since
the prior round (confirmed: no source, test, schema, or generated-artifact file changed since
`3a94a59c93`). `19-SECURITY.md` records `threats_open: 0` of 91. The phase's own stated goal is fully
achieved on the evidence: the required artifacts exist and are populated from measured values (SC1,
SC2); determinism is proven by a passing behavioral test (SC3); the reconciliation tooling fails
closed on the malformed/missing inputs the gap closure targeted (SC4); a full-suite measurement (run
2) shows the suite no less green than the v2.1 baseline, with a written record confirming no
evaluator/control semantics changed and no existing test was relaxed (SC5).

The sole remaining human-verification item from the prior round — `NEXT_GATE =
HUMAN_DEMO_0_RECONCILIATION_REVIEW` — is now resolved: the developer performed the review on
2026-09-15 and selected `Accept the BLOCKED record (Recommended)`, recorded verbatim in
`19-CHECKPOINT-DEMO0-REVIEW-2.md` and confirmed in `19-UAT.md` test 1 (`pass`). With that item
resolved and no gap outstanding, `.planning/ROADMAP.md`'s Phase 19 phase line and Progress row now
correctly ticked and read `13/13 | Complete | 2026-09-15`, overall status is **`passed`**. Phase 19 is
complete. Three residual, developer-selected "carried as disclosed debt" findings (GC-WR-01, GC-WR-02,
GC-WR-03) remain in the record as informational items, not gaps — the developer has already ruled on
each, and none is a blocker. Nothing beyond DEMO-0 is authorized by this result (spec §18).

---

_Verified: 2026-09-15_
_Verifier: Claude (gsd-verifier)_
