# Phase 36: Collectors & Evaluators (21 Controls) - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-07
**Phase:** 36-collectors-evaluators-21-controls
**Areas discussed:** Criteria ruling path, Testing unrouted comparison, Applicability seam form, Module shape & run mode

Every question below was asked by the orchestrator's own AskUserQuestion in the main session. The
selection is quoted exactly as returned. No free-text notes were given. These are discussion selections
about how Phase 36 is built; none of them rules a per-control criterion. That happens only at the D36-01
checkpoint.

Area selection: "Criteria ruling path, Testing unrouted comparison, Applicability seam form, Module shape & run mode" (all four offered).

---

## Criteria ruling path

**Q1. CRITERIA_SOURCE was ruled "Developer-ruled" but no criterion is ruled yet. How should Phase 36 handle that?**

| Option | Description | Selected |
|--------|-------------|----------|
| Blocking checkpoint in 36 (Recommended) | Add a checkpoint:human-verify gate (orchestrator AskUserQuestion, verbatim, committed alone) where the developer rules each of the 17 proposed criteria (admit / reject / not now) and the 4 unruled thresholds; evaluators route only through admitted criteria; Phase 37 reports the difference from the pre-registered 0/21. | ✓ |
| Ship all UNSUPPORTED | Build collectors, evaluators and the degraded matrix; all 21 emit UNSUPPORTED, matching the pre-registered 0/21; defer the criteria ruling. | |
| Rule criteria here, now | Rule in this discussion; the ruling would live only in DISCUSSION-LOG.md, not a committed-alone checkpoint record. | |

**User's choice:** "Blocking checkpoint in 36 (Recommended)"

**Q2. At the criteria checkpoint, what granularity?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per control (Recommended) | One item per control (17, or 16 without CTRL-033): Admit as proposed / Do not admit / Not ruling now (+ Other). At most 4 per call. | ✓ |
| Grouped by comparison kind | One question per comparison kind; one answer binds several controls. | |

**User's choice:** "Per control (Recommended)"

**Q3. How are the 4 unruled thresholds (REVIEW_COUNT 010/039, TAG_PATTERN 013, SAMPLE_SIZE 014) asked?**

| Option | Description | Selected |
|--------|-------------|----------|
| Separate value questions (Recommended) | Each threshold its own question with concrete values + Other; an admitted criterion with an unruled threshold stays UNSUPPORTED under a distinct reason. | ✓ |
| Leave thresholds unruled | Don't ask; 010/013/014/039 stay UNSUPPORTED. | |

**User's choice:** "Separate value questions (Recommended)"

**Q4. Does CTRL-033 appear at the criteria checkpoint?**

| Option | Description | Selected |
|--------|-------------|----------|
| Exclude it (Recommended) | CTRL_033 was ruled "By design"; asking would re-open a closed ruling. | ✓ |
| Include it | Would conflict with the recorded ruling. | |

**User's choice:** "Exclude it (Recommended)"

**Q5. Where does the criteria checkpoint sit in Phase 36's wave order?**

| Option | Description | Selected |
|--------|-------------|----------|
| Mid-phase (Recommended) | Machinery, degraded matrix and packet built by code first; then the blocking checkpoint; then a ruled-criteria record bound to the ruling commit (34-05..07 pattern). | ✓ |
| First wave | Rule before any comparison code exists. | |

**User's choice:** "Mid-phase (Recommended)"

**Q6. Re-pre-register expected counts after the ruling, before Phase 37 compares?**

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, new record (Recommended) | New EXPECTED_COUNTS_POST_CRITERIA derived from the ruling, committed before Phase 37; Phase 34 record byte-unchanged; Phase 37 compares against both. | ✓ |
| No, compare to 0/21 only | Phase 37 compares only against the Phase 34 pre-registration. | |

**User's choice:** "Yes, new record (Recommended)"

---

## Testing unrouted comparison

**Q7. How are comparison kinds proven independent of what is admitted?**

| Option | Description | Selected |
|--------|-------------|----------|
| Pure functions + test-only criteria (Recommended) | Each kind a pure function of (observed, criterion); tests use synthetic criteria living only in tests/; a sweep proves none reach src/ or the ruled record. | ✓ |
| Only kinds you admit | Build/test a kind only if an admitted criterion uses it. | |

**User's choice:** "Pure functions + test-only criteria (Recommended)"

**Q8. Admitted presence-only control (011, 017, 020, 021, 042, 079) with artifact present emits?**

| Option | Description | Selected |
|--------|-------------|----------|
| HUMAN_REVIEW_REQUIRED (Recommended) | Literal reading of PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW; never PASS; a named test fails on PASS. | ✓ |
| PASS with a presence disclosure | Conflicts with the ruled value's name; would need explicit say-so. | |

**User's choice:** "HUMAN_REVIEW_REQUIRED (Recommended)"

**Q9. Admitted FIELD_* control with a mismatching observation emits?**

| Option | Description | Selected |
|--------|-------------|----------|
| FAIL with a reason code (Recommended) | Clean, well-formed mismatch → FAIL with field/expected/observed code; degraded inputs never reach the comparison. | ✓ |
| HUMAN_REVIEW_REQUIRED | Never FAIL from fixtures. | |

**User's choice:** "FAIL with a reason code (Recommended)"

**Q10. Which outcomes count as "positive" for EVAL-02?**

| Option | Description | Selected |
|--------|-------------|----------|
| PASS only (Recommended) | Degraded input never yields PASS; HUMAN_REVIEW_REQUIRED on degraded input is also refused since the chain stops it before comparison. | ✓ |
| PASS and HUMAN_REVIEW_REQUIRED | Both asserted absent. | |

**User's choice:** "PASS only (Recommended)"

**Q11. How is the degraded-input matrix kept non-vacuous?**

| Option | Description | Selected |
|--------|-------------|----------|
| Also run under test-only criteria (Recommended) | Six degraded kinds under the real ruled record and under a test-only all-admitted set; clean-input leg proves each control can reach PASS/HUMAN_REVIEW_REQUIRED; per-check disarm/restore. | ✓ |
| Real ruling only | Unadmitted controls tested only for UNSUPPORTED. | |

**User's choice:** "Also run under test-only criteria (Recommended)"

---

## Applicability seam form

**Q12. Where does the test-only applicability seam live?**

| Option | Description | Selected |
|--------|-------------|----------|
| tests/-only module (Recommended) | Evaluators take applicability as an argument; the test-only supplier lives under tests/; EVAL-03 import-closure walk over src/hayes_verify/demo3_* with a planted negative control. | ✓ |
| src/ module, guarded | Seam ships in src/ with a guard and closure test. | |

**User's choice:** "tests/-only module (Recommended)"

**Q13. How is a seam-supplied applicability value represented?**

| Option | Description | Selected |
|--------|-------------|----------|
| Stamped and refused outside tests (Recommended) | Closed marker (e.g. applicability_source TEST_ONLY_SEAM); can never validate as a live/package result. | ✓ |
| Unstamped | Isolation rests on the import closure alone. | |

**User's choice:** "Stamped and refused outside tests (Recommended)"

**Q14. Where does the real-EMS applicability refusal sit in the chain?**

| Option | Description | Selected |
|--------|-------------|----------|
| Applicability first (Recommended) | Before evidence quality and the criterion; matches W1-02 and live_reachable 0/21. | ✓ |
| Criterion first | Reason codes would diverge from the pre-registered live-reachable reasons. | |

**User's choice:** "Applicability first (Recommended)"

---

## Module shape & run mode

**Q15. How are the 21 collectors and evaluators structured?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per-control functions over a shared engine (Recommended) | Named per-control functions in demo3_*, delegating to shared pure comparison kinds and an evidence-quality chain copied (not imported) from demo1a. | ✓ |
| Table-driven only | One generic evaluator reading per-control rows. | |

**User's choice:** "Per-control functions over a shared engine (Recommended)"

**Q16. What do the collectors read?**

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 35 output only (Recommended) | Only the demo2 per-class status map and observations channel, validated against ACQUISITION_OUTPUT.schema.json; never re-acquire, never parse opaque artifact bytes. | ✓ |
| Also read raw fixtures | Bypasses the digest binding. | |

**User's choice:** "Phase 35 output only (Recommended)"

**Q17. Run mode for planning and executing Phase 36?**

| Option | Description | Selected |
|--------|-------------|----------|
| Unattended, stop at the checkpoint (Recommended) | As D35-16: stop only at the blocking criteria checkpoint, a forced assertion change, a pinned/certified-file edit, or a Critical finding. | ✓ |
| Stop between waves | Pause after each wave. | |

**User's choice:** "Unattended, stop at the checkpoint (Recommended)"

---

## Claude's Discretion

- Module, record, schema and test names; layout of the tests/-only seam and synthetic criteria; shard
  assignment.
- Reason-code spellings (threshold-unruled, mismatch, seam marker).
- Concrete value options for the threshold questions, offered without a preference.
- Excluding 030/052/062/075 from the criteria checkpoint (not asked; orchestrator reasoning from the
  design record, which records unsupported reasons rather than proposals for them).

## Deferred Ideas

- Phase 37's package schema must refuse a `TEST_ONLY_SEAM`-stamped result; Phase 37 compares against both
  pre-registrations.
