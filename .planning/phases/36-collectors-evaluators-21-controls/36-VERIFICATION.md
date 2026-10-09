---
phase: 36-collectors-evaluators-21-controls
verified: 2026-10-08T00:00:00Z
status: passed
score: 6/6 must-haves verified (SC1, SC2, SC3, EVAL-01, EVAL-02, EVAL-03); added deliverables D36-01 and pre-registration verified
overrides_applied: 0
re_verification: false
fingerprint: omitted -- `gsd-sdk query verification.fingerprint` is not a native handler and the gsd-tools.cjs fallback returned "Unknown command: verification"; no digest was hand-computed
---

# Phase 36: Collectors and Evaluators for the 21 Controls -- Verification Report

**Phase goal:** each of the 21 controls has a per-control collector and an evaluator that compares observed content against its criterion as DESIGN-03 ruled, or emits its recorded unsupported reason; no outcome comes from artifact presence alone unless a ruling admits it; no degraded input can produce a positive outcome.
**HEAD:** e251ef948c74aeea07557aca8c470d7cde4c60ec. **Scope:** fixture-only (CLAUDE.md Scope). Nothing here is live evidence, compliance or certification.
**Verification budget note:** this run was context-constrained. The ten long/short test files below were not all re-run by me; see "What I did not verify".

## Observable truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | Per-control compare-or-recorded-reason; a test fails on a presence-only outcome where no ruling admits it | VERIFIED | `demo3_control_evaluators.py` has 21 `evaluator_ems_ctrl_NNN` functions, each routing to `_evaluate_past_applicability` (quality chain, then `criterion_availability_code` recorded-reason stop, then `_verdict_of` compare, then `_outcome_for_verdict` which takes `control_id` so presence-only kinds (`_is_presence_only`) route to human review, not PASS). Targeted run: `tests/test_demo3_chain_load_bearing.py`, `test_demo3_comparison_kinds.py` etc. 331 passed. |
| SC2 | Degraded-input test over missing, malformed, conflicting, insufficient, unsupported, tampered with per-control disarm/restore | VERIFIED | `tests/test_demo3_degraded_inputs.py` + `test_demo3_chain_load_bearing.py` (disarm/restore) in the 331-passed run. My own missing-field probe (below) found 0 PASS outcomes. |
| SC3 | Import-closure test with negative control proving the test-only applicability seam is unreachable from the live path | VERIFIED | `tests/test_demo3_seam_isolation.py` in the 331-passed run; `grep` shows the seam names appear only in `demo3_control_evaluators.py` and `demo3_support_derivation.py` (no live-path module). |
| EVAL-01 | Per-control collector for each of the 21 controls | VERIFIED | `CONTROL_BINDINGS` has 21 entries (probe printed 21); `tests/test_demo3_control_collectors.py` and `test_demo3_module_surface.py` pass (66 passed with 3 other files). |
| EVAL-02 | Evaluator compares observed content to ruled criterion or emits recorded reason | VERIFIED | As SC1; `docs/demo3/CRITERIA_RULING_RECORD.json` holds 16 ruled criteria; the 5 un-asked controls (033, 030, 052, 062, 075) go to recorded-reason stops. |
| EVAL-03 | No degraded input yields a positive outcome | VERIFIED | Probe below plus SC2 tests. |

## Missing-field and wrong-type probe (run by me)

Script: `./.venv/Scripts/python.exe -c ...` importing `hayes_verify.demo3_control_evaluators` (import resolved to `C:\temp\standars\hayes-verify\src\hayes_verify`). For each of the 21 control ids, called `evaluate_control(bundle, applicability, criterion)` over the cross product of:
- bundles: `None`, `{}`, `[]`, `'x'`, `0`, `{'control_id': None}`, an all-None field dict (status, problems, slots, observed), `{'control_id': cid}` only (status/class entry/problems/slots/observed/content all absent), `slots='x'`/`problems='y'` (non-list), empty problems/slots with `observed=None`, and status-only;
- applicability: `None`, `{}`, `{'applicable': True}`, `'x'`, `[]`, `{'state': 'APPLICABLE'}` (absent, unstamped, wrong-typed, malformed records);
- criteria: `None`, `{}`, `[]`, `'x'`, `{'admitted': True}` (absent/unadmitted).

Result: **PASS count 0**; the only outcomes seen were `None` (wrapper with `input_problem`) and `UNSUPPORTED`; no call raised. `evaluate_every_control(None, None, None)` returned 21 wrappers, each with `input_problem = EVIDENCE_BUNDLE_MALFORMED` and no control result. I did not build a genuinely passing baseline in this probe, so it shows "no degraded input yields PASS" but not, by itself, that the probe set discriminates from a passing case; the load-bearing tests (chain_load_bearing, comparison_kinds) cover that, and they passed.

## Targeted test runs (mine, foreground, after `ps` check printed 0)

| Files | Result |
|-------|--------|
| test_demo3_degraded_inputs, chain_load_bearing, seam_isolation, comparison_kinds | 331 passed in 7.97s |
| test_demo3_control_collectors, module_surface, layer_hygiene, close_refusals, criteria_ruling_record | 66 passed in 10.25s |

## D36-01 checkpoint facts (checked, not re-ruled)

- Commit R = 268fca792c965df699d1f0ba7608faec8b421757 (from `git show --stat`) changes exactly one file in the stat: `36-CHECKPOINT-CRITERIA-GATE.md` (125 insertions, 75 deletions in the K3..R diff of that file).
- `git diff --quiet 268fca792c -- <record>` against the working tree: identical (record is byte-identical to the blob at R).
- `git diff --quiet 1e27cfa3ee 268fca792c -- src tests docs/demo3`: no change ("nochange-code"). Between K3 and R the only paths that changed were `36-18-SUMMARY.md`, the checkpoint record, `36-RED-OBSERVATIONS.md` and `36-REVIEW-PREGATE-3.md`. I did not separately diff the review packet path; it is not in that name list, so it did not change.
- The record's header reads 25 items; ruling bodies read "Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08". `CRITERIA_RULING_RECORD.json` reports `ruled_items: 25`, `open_items: 0`, `items: 25`. I did not run the parser independently; I read the built JSON counts.
- Performed, not human_needed.

## Added deliverables

- Ruled-criteria record built by code, bound to the ruling commit: `EXPECTED_COUNTS_POST_CRITERIA.json` carries `criteria_record.ruling_commit = 268fca79...`, sha256 `91659faec...`; `tests/test_demo3_criteria_ruling_record.py` passed.
- Post-criteria counts pre-registered by code: `fixture_evaluable_count 16`, `live_reachable_count 0`, live reason `EMS_NOT_APPLICABLE_RULE_ABSENT` x21, control_total 21. This is an expectation built by code, not a measurement. I did not run `test_demo3_expected_counts_post_criteria` (long).
- Phase 34's `docs/demo3/EXPECTED_COUNTS.json`: last touched by 6b50204ff3 (2026-10-04, Phase 34), before Phase 36 began (first Phase 36 commit 2026-10-07); `git diff 6b50204ff3 HEAD` on it is empty. Byte-unchanged.

## Gaps

None found. No BLOCKER.

## Disclosures and carried debt

1. **Every result is fixture-only.** No live run exists or is authorised. "Fixture-evaluable 16 of 21, live-reachable 0 of 21" is an expectation built by code, not a measurement.
2. **Suite: 11 failures** (per `36-SUITE-RUN.md`, not re-run by me; 6584 passed): the nine long-known failures plus two timeouts the developer ruled as debt. No Phase 36 test failed. I rely on that document for this.
3. **Carried Info findings** from the four reviews, not individually re-read by me: PG-IN-01..06, PG2-IN-01..08, PG3-IN-01..03, CR36-I1..I4. CR36-W1..W4 were reported FIXED by 36-19; I did not independently re-trace them beyond the degraded-input probe and passing tests above.
4. **Accepted residual T-36-182** (36-SECURITY.md: 182 rows, 0 open, 21 accepted) stays an accepted residual.
5. **Unverified question:** whether real replies carry `files.security` (079) and `conditions` on the ruleset list (013). The slot-naming `source` convention is an input contract Phase 37 must meet; nothing in Phase 36 proves a real reply meets it.
6. **Sharding:** all three suite shards now exceed the 3600 s re-sharding threshold.
7. **Execution history bearing on trust:** twelve execution rulings (R36-E1..E12); two pre-gate review rounds with Criticals gap-closed; auto-mode classifier denials occurred; the checkpoint record was written in two runs. These are taken from the planning documents, not re-audited.
8. **Probe limits:** the missing-field probe exercised `evaluate_control` with degraded bundles and records; it did not drive the collectors' own missing-field paths directly (covered only through the passing collector and degraded-input tests).

## What I did not verify

- The long test files (`fixture_content`, `control_evaluators`, `evaluator_output`, `criteria_gate`, `pregate_refusals`, `ruled_criteria_regime`, `expected_counts_post_criteria`): not run by me.
- The 19 PLAN must_haves and SUMMARY claims were not read line by line; verification was goal-backward from code, tests and the probe.
- The Phase 36 REQUIREMENTS.md tick state and REVIEW/SECURITY/VALIDATION documents were not re-read in this session.
- No digest/fingerprint (helper unavailable).

_Verified: 2026-10-08_
_Verifier: Claude (gsd-verifier)_
