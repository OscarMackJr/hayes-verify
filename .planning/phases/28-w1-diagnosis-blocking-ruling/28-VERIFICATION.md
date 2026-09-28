---
phase: 28-w1-diagnosis-blocking-ruling
verified: 2026-09-28T05:15:38Z
status: passed
score: 4/4 must-haves verified (ROADMAP Success Criteria 1-4; DIAG-01..04)
overrides_applied: 0
disclosed_known_failures:
  - id: DI-26-01
    test: tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
    disposition: V3_0_ACCEPTED_RESIDUAL, pre-existing, unrelated to Phase 28's own surface
  - id: DI-26-02
    test: tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
    disposition: V3_0_ACCEPTED_RESIDUAL, pre-existing, unrelated to Phase 28's own surface
  - id: DI-28-SUITE-01
    tests:
      - tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
      - tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
      - tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
      - tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
    disposition: origin/main remote-tracking reflog emptied by git housekeeping at 2026-09-27
      13:40:06, coinciding with a plan-phase commit, before any Phase 28 execution commit; a dated
      supersession record exists (docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json); no
      test reads it, so these four stay red by design pending a developer ruling on what to do
  - id: T-28-48
    disposition: "accept, developer ruling 'Fix 3, then close' (deferred-items.md): the D28-06
      no-write checks guard against accidental writes only, not deliberately adversarial test
      code; the diagnosis record states this bound explicitly"
---

# Phase 28: W1 Diagnosis & Blocking Ruling Verification Report

**Phase Goal:** A fixture-only diagnosis names the exact applicability-refusal chain the ruled
target would hit, classifies every candidate fix as EMS-governance action or Hayes code,
pre-registers the predicted per-control outcome before any transport code exists, and stops at a
blocking checkpoint for the developer's ruling on whether v4.1 proceeds to the transport and
whether a per-control pass criterion is within Hayes's own authority.

**Verified:** 2026-09-28T05:15:38Z (HEAD `ead91cbef4eff192627bdec2a59eb9dca30314d4`)
**Status:** passed
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths (ROADMAP § Phase 28 Success Criteria)

| # | Truth | Status | Evidence |
|---|---|---|---|
| 1 | A fixture-only test runs the applicability resolver against the ruled target tuple offline and names, for each of the 21 approved controls, the exact refusal-chain position and code (file:function), matching the measured `_entry_refusal` position-4 finding or explaining any divergence | ✓ VERIFIED | `tests/test_demo1a_w1_diagnosis.py` independently re-run this session: **13 passed in 168.35s**, 0 failed (plan specified 9; the file grew to 13 during review-fix rounds, all still green). Position-4/`EMS_NOT_APPLICABLE_RULE_ABSENT` asserted by AST return-order (`test_reach_position_numbering_indexes_the_entry_refusal_walk`) and by direct resolution (`test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported`). `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` § "The refusal chain, per control" gives the 21-row table, citing these tests by exact name; a governance test (`test_diagnosis_record_cites_only_tests_that_exist`, part of the 275-passed run below) proves every citation resolves to a real function. |
| 2 | A written table classifies every candidate path to resolving applicability as EMS-governance action or Hayes code, with any new or changed request recorded in the EMS authority request register; a code-inspection check confirms nothing in this phase writes to `../ems` | ✓ VERIFIED | `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` § "Candidate paths" (A/B/C/D table): A and B classified EMS governance, C Hayes code, D already-selected. Register: `tests/test_demo1a_profile_records.py -k "applic_rules_row or regeneration"` independently re-run: **4 passed in 27.02s**, 0 failed; register file byte-unchanged (`git diff --quiet` over `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` in every plan's acceptance criteria). No-write: `tests/test_demo1a_phase28_governance.py` independently re-run in full: **275 passed in 241.05s**, 0 failed (matches the commit message of `ead91cbef4`, "Phase 28 governance: 275 passed"), including the D28-06 AST no-write sweep, its 13+ forced-positive-control parametrizations, and the `_throwaway_git` runtime EMS-root refusal. The record itself states the bound honestly: accidental writes are guarded; deliberately adversarial test code is an accepted residual (T-28-48, developer-ruled). |
| 3 | A dated, written pre-registered prediction of the per-control outcome is committed before any Phase 29 or Phase 30 transport code exists, checkable by commit order | ✓ VERIFIED | `docs/demo1b/DEMO_1B_W1_PREDICTION.json`/`.md` committed alone at `bb3c009e3a385d1e6a369ffb99964934f5a84704` (`git show --name-status` shows exactly the two `A` paths). Digest independently reproduced this session: `sha256(working-tree bytes) == 33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`, 13199 bytes, 0 CR — matches the blob at that commit (`git show <commit>:...json \| sha256sum`) and the pre-registered value pinned in 28-02-PLAN.md before dispatch. Commit order: `test_commit_order_no_transport_path_commit_precedes_the_prediction` (part of the 275-passed governance run) asserts `()` over this repository's real history against `TRANSPORT_LIVE_PATH_PATTERNS`, with a proven-firing negative control. No `src/hayes_verify/demo1b_*` or transport-shaped file exists anywhere in the tree today (Phase 29/30 not yet planned; ROADMAP marks their Plans `TBD`). |
| 4 | A blocking `checkpoint:human-verify gate="blocking"` packet records the developer's verbatim ruling on whether v4.1 proceeds to the transport, and separately on whether declaring a per-control pass criterion is within Hayes's own authority; the ruling is never agent-authored and never auto-approved regardless of `workflow.auto_advance` | ✓ VERIFIED | `28-CHECKPOINT-W1-GATE.md` carries both items ruled, each with `**Option selected (verbatim):**`, `**Free-text notes (verbatim):**` and a `**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-27; not relayed through any subagent.` line — TRANSPORT "Proceed to transport", CRITERION "Only as a request to EMS", matching the orchestrator-disclosed facts exactly. Ruling-record commit `68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef` independently confirmed to touch exactly that one file. Tracking-order check independently re-run: `K` (last commit touching `28-REVIEW-PACKET.md`) = `14cb7155a4876c8a7b1c0278ee0959a9902d95bd`; `T` (last commit touching any of STATE.md/ROADMAP.md/REQUIREMENTS.md) = `59b8e0913de764a1edefb9d2c8671c0d15903a49`; `git rev-list --count "$K..$T"` = `0` — no tracking write intervened between the packet commit and the ruling. `tests/test_demo1a_w1_gate_record.py` independently re-run over the ruled record: **20 passed in 0.32s**, 0 failed (grew from 15 during review-fix rounds), including `test_checkpoint_record_states_it_is_never_auto_approvable` and the fidelity/asked-item tests. Record has 0 CR bytes. This is a genuine, orchestrator-performed AskUserQuestion ruling per CLAUDE.md § Human checkpoints and § Never re-open a genuinely-performed checkpoint — not re-ruled or discarded by this verification. |

**Score:** 4/4 ROADMAP success criteria verified; DIAG-01, DIAG-02, DIAG-03, DIAG-04 all satisfied.

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `tests/test_demo1a_w1_diagnosis.py` | 21-control reach, chain, numbering, Leg 1/2, Path B tests | ✓ VERIFIED | 13 tests, 13 passed independently re-run; wired to the real EMS pin via `demo1a_applicability_resolution` and `demo1a_profile_approval_gate`, never the entry point |
| `tests/test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row` | DIAG-02 register-coverage proof | ✓ VERIFIED | Part of the 4-passed targeted run; register file byte-unchanged |
| `docs/demo1b/DEMO_1B_W1_PREDICTION.json` / `.md` | Pre-registered, digest-pinned prediction | ✓ VERIFIED | Digest independently reproduced; committed alone at `bb3c009e3a`; unedited since (blob-equality test in the 275-passed governance run) |
| `tests/test_demo1a_phase28_governance.py` | No-write sweep, prediction pins, commit-order walker, diagnosis-record honesty, gate-packet honesty | ✓ VERIFIED | 275 tests, 275 passed independently re-run; `TRANSPORT_LIVE_PATH_PATTERNS` present and tested |
| `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` | Written diagnosis record: chain, numbering, legs, path table, register status, run-level reading, HEAD note | ✓ VERIFIED | Read in full; every claim cites a named test; the R4-WR-01 contradicting citation was dropped in `ead91cbef4` (confirmed at HEAD) |
| `.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md` | Agent-prepared packet, rules on nothing | ✓ VERIFIED | Opens "Prepared by an agent. It rules on nothing."; no recommendation language found; questions/options verbatim-match the pinned test constants |
| `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md` | Ruling record, orchestrator-written only | ✓ VERIFIED | Both items ruled with verbatim selection, notes and provenance; 0 CR bytes; commit touches only this file |
| `tests/test_demo1a_w1_gate_record.py` | Pinned items/questions/labels; structural checkpoint tests | ✓ VERIFIED | 20 tests, 20 passed independently re-run, over the ruled (not skeleton) record |

### Key Link Verification

| From | To | Via | Status | Details |
|---|---|---|---|---|
| `tests/test_demo1a_w1_diagnosis.py` | `src/hayes_verify/demo1a_applicability_resolution.py` | `resolve_control_applicability` at `CONFIRMED_EMS_PIN`; pure `applicability_refusal` on `copy.deepcopy` for the legs | ✓ WIRED | Confirmed by reading the test file and by the independent 13-passed re-run against the real pin |
| `tests/test_demo1a_w1_diagnosis.py` | `src/hayes_verify/demo1a_profile_approval_gate.py` | `outcome_when_authority_absent(control, code)` | ✓ WIRED | Asserted in `test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported`, passing |
| `tests/test_demo1a_profile_records.py` | `src/hayes_verify/demo1a_profile_conditions.py` | `ems_authority_request_rows` | ✓ WIRED | Confirmed by the 4-passed targeted re-run |
| `docs/demo1b/DEMO_1B_W1_PREDICTION.md` | `docs/demo1b/DEMO_1B_W1_PREDICTION.json` | names the JSON path and its sha256 | ✓ WIRED | Read directly; sha256 string present, matches the independently reproduced digest |
| `docs/demo1b/DEMO_1B_W1_PREDICTION.json` | `tests/test_demo1a_w1_diagnosis.py` | `measured_by` names the diagnosis test | ✓ WIRED | Present in the JSON's `measured_by` array |
| `tests/test_demo1a_phase28_governance.py` | `docs/demo1b/DEMO_1B_W1_PREDICTION.json` | sha256 pin, committed-alone diff, blob-unchanged check | ✓ WIRED | Part of the 275-passed run (`test_prediction_digest_is_the_pre_registered_value`, `test_prediction_commit_adds_exactly_the_two_prediction_files`, `test_prediction_files_are_unchanged_since_the_prediction_commit`) |
| `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` | `tests/test_demo1a_w1_diagnosis.py` | file::test citations, checked to exist by AST | ✓ WIRED | `test_diagnosis_record_cites_only_tests_that_exist` and `test_diagnosis_record_cites_every_required_test`, both part of the 275-passed run |
| `.planning/.../28-REVIEW-PACKET.md` | `tests/test_demo1a_w1_gate_record.py` | Questions section equals `QUESTIONS`/`OFFERED_OPTIONS`/`OPTION_DESCRIPTIONS` verbatim | ✓ WIRED | `test_checkpoint_packet_presents_both_items_verbatim`, part of the 20-passed gate-record run |
| `.planning/.../28-CHECKPOINT-W1-GATE.md` | `src/hayes_verify/demo1a_profile_consumption_gate.py` | `ruling_record_problems` reads each ruled item | ✓ WIRED | Independently confirmed this session: `ruling_record_problems(ruled_text) == []` (via the 20-passed gate-record run) |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|---|---|---|---|---|
| DIAG-01 | 28-01, 28-04 | Fixture-only diagnosis record traces the applicability refusal chain per control, naming the refusing check | ✓ SATISFIED | 13-passed diagnosis test file + written record with per-control table and citations |
| DIAG-02 | 28-01, 28-03, 28-04 | Every candidate path classified EMS-governance/Hayes code; register records new/changed requests (none needed) | ✓ SATISFIED | Candidate-path table + register-coverage test (4 passed) + no-write sweep (part of 275 passed) |
| DIAG-03 | 28-02, 28-03 | Predicted per-control outcome committed before any transport code exists | ✓ SATISFIED | Prediction committed alone at `bb3c009e3a`, digest-verified; commit-order tests (part of 275 passed) |
| DIAG-04 | 28-05, 28-06 | Blocking W1 checkpoint: developer rules on TRANSPORT and CRITERION, verbatim, never auto-approved | ✓ SATISFIED | Genuine orchestrator-performed AskUserQuestion ruling, commit `68e88ab4f3`, structural tests (20 passed) hold over the ruled record |

**Orphaned requirements check:** `.planning/REQUIREMENTS.md` maps only DIAG-01..04 to "Phase 28"; all four appear in at least one plan's `requirements:` frontmatter (28-01: DIAG-01/02; 28-02: DIAG-03; 28-03: DIAG-02/03; 28-04: DIAG-01/02; 28-05: DIAG-04; 28-06: DIAG-04). None orphaned.

### Anti-Patterns Found

No `TBD`/`FIXME`/`XXX` debt markers in any Phase 28 file (tests, diagnosis record, prediction, checkpoint record, packet). One incidental match for the string `"placeholder"` in `tests/test_demo1a_phase28_governance.py:3371`, but it is a synthetic `.gitkeep` file-content literal used to build a throwaway git tree fixture, not a stub or incomplete-work marker — info only, no action needed.

### Disclosed Known Failures (not gaps of this phase's own goal)

These are disclosed per the constraint, not treated as blockers, because none of them bears on
DIAG-01..04 or the four ROADMAP success criteria, and each already carries a developer ruling or a
dated record:

1. **DI-26-01 / DI-26-02** — `V3_0_ACCEPTED_RESIDUAL`, pre-existing since Phase 27's certifying
   run, unrelated to this phase's surface.
2. **DI-28-SUITE-01** — four `test_demo1a_readonly_proof.py` / `test_demo1a_reconciliation.py`
   failures, caused by `origin/main`'s remote-tracking reflog being emptied by git housekeeping at
   2026-09-27 13:40:06 (coinciding with a plan-phase commit, before any Phase 28 execution
   commit). A dated supersession record exists
   (`docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json`); no test reads it by design (a
   reconstructed reflog entry would be fabricated evidence), so these stay red pending a separate
   developer decision. This verifier did not re-run the full suite (per the orchestrator's
   disclosed final run: `6 failed, 4370 passed, 1 skipped in 5277.53s` at this same HEAD
   `ead91cbef4`) — the six failures are exactly these four plus the two V3.0 residuals.
3. **T-28-48** — the D28-06 no-write checks are an accepted residual against deliberately
   adversarial test code (never against accidental writes, which they do catch); the developer
   ruled "Fix 3, then close" after three review rounds progressively closed every discovered
   bypass class (1 → 2 → 3 Criticals, then 0). The diagnosis record states this bound honestly
   rather than overclaiming completeness.
4. **R4-IN-02** (held, informational) — the commit-order/no-write history checks' SHA-only window
   has no upper bound; the first Phase 29 `.py` or register commit will turn two Phase 28 checks
   red until a `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` is pinned. Orchestrator fact: this will be pinned
   before Phase 29 executes. Not a Phase 28 gap today.
5. **R4-IN-01 / held R3-WR-01 follow-on** — an unused, subject-aware membership helper and two
   test pins are held for a developer decision; not applied, not a blocker, recorded in
   `deferred-items.md`.

None of these affect the four ROADMAP success criteria or DIAG-01..04, all of which concern only
Phase 28's own fixture-only diagnosis, prediction and checkpoint surface.

### Human Verification Required

None. The phase's single human-judgement item — DIAG-04's blocking checkpoint — has already been
genuinely performed by the orchestrator's own `AskUserQuestion` calls in the main session on
2026-09-27 (TRANSPORT: "Proceed to transport"; CRITERION: "Only as a request to EMS"), recorded
verbatim with provenance in `28-CHECKPOINT-W1-GATE.md` and committed alone at `68e88ab4f3`. Per
CLAUDE.md § Never re-open a genuinely-performed checkpoint, this verification read and structurally
tested that record but did not re-rule it, discard it, or treat it as suspect.

### Gaps Summary

No gaps against this phase's own goal. All four ROADMAP success criteria and all four requirement
IDs (DIAG-01..04) are independently verified against the codebase at HEAD `ead91cbef4`, not merely
asserted by SUMMARY.md: the diagnosis test file (13 tests), the governance test file (275 tests,
including the no-write AST sweep, the prediction digest/commit-order pins, and the diagnosis-record
and gate-packet citation-honesty checks), the register-coverage test (4 targeted tests), and the
gate-record structural test file (20 tests, run over the actually-ruled record) were all
independently re-run this session and read 0 failed. The blocking checkpoint is a genuine,
verbatim, orchestrator-performed ruling, not agent-authored or auto-approved. Four known,
pre-existing or dated-record test failures exist elsewhere in the full suite (disclosed above) but
do not bear on this phase's goal. Tracking files (STATE.md, ROADMAP.md, REQUIREMENTS.md) remain
correctly unticked, to be updated by hand per this milestone's convention.

---

_Verified: 2026-09-28T05:15:38Z_
_Verifier: Claude (gsd-verifier)_
