# Phase 25: Deterministic Collectors & Evaluators - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-22
**Phase:** 25-deterministic-collectors-evaluators
**Areas discussed:** D25-01 through D25-07 (all seven drafts in the pre-existing DRAFT 25-CONTEXT.md)

**Entry point.** A DRAFT 25-CONTEXT.md already existed, uncommitted, with seven decisions whose
Ruling lines read "not yet given". The developer chose "Update it (rule the drafts)".

**Pre-ruling fact check (agent).** Before the options were presented, the agent measured facts the
draft had left unchecked:
- The 15-module pin was confirmed.
- The seam function line numbers were confirmed.
- No existing vocabulary names the four evidence conditions.
- The Phase 21 `control_result` is `additionalProperties: false`, and `control_outcome` is a closed
  six-member enum.

The last finding showed that the draft's recommendations for D25-01 (add four outcome members) and
D25-07 (add ten fields) would each reopen the Phase 21 contract, which the draft itself declares
out of scope. The D25-01 and D25-07 options were revised accordingly before being presented.

---

## D25-01 — Evidence-quality outcomes

| Option | Description | Selected |
|--------|-------------|----------|
| Four condition codes (Recommended) | Outcome stays UNSUPPORTED; codes EVIDENCE_MISSING / _UNSUPPORTED / _CONFLICTING / _INSUFFICIENT in rationale.condition_codes plus the RESULT-04 unresolved_conditions entry; no contract change; precedence UNSUPPORTED > MISSING > CONFLICTING > INSUFFICIENT proven by a two-condition fixture | ✓ |
| Four new outcome members | Draft's original (a); reopens the Phase 21 contract | |
| One code plus a sub-reason | Draft's original (b); RED proves only the sub-reason | |

**User's choice:** Four condition codes (Recommended)

## D25-07 — Per-control rationale

| Option | Description | Selected |
|--------|-------------|----------|
| Map onto frozen shape (Recommended) | Emit exactly the Phase 21 control_result; record IDs → evidence_citations, conditions → rationale.condition_codes, IDs → provenance, missing paths → unresolved_conditions detail; drop evaluator_invoked; keep the canonical-JSON determinism test with an unsorted RED leg | ✓ |
| Internal record, projected later | Richer internal record plus a tested projection | |
| Amend Phase 21 contract | Add the fields to control_result | |

**User's choice:** Map onto frozen shape (Recommended)

## D25-05 — End-to-end run under D22-07

| Option | Description | Selected |
|--------|-------------|----------|
| Not invoked (Recommended) | Applicability stop recorded; evaluators exercised only by resolved-applicability fixtures; 21/21 stops, 0 resolved, NO_CONTROL_RESOLVED | ✓ |
| Invoked, recorded alongside | Two stops on one control | |

**User's choice:** Not invoked (Recommended)

## D25-02 — Naming and registration

| Option | Description | Selected |
|--------|-------------|----------|
| Two modules + binding table (Recommended) | demo1a_control_collectors.py and demo1a_control_evaluators.py, a frozen control_id map checked against the profile, an unknown id is a governed stop, and the banned-token sweep is re-run | ✓ |
| Class-based registry | Recreates the scanner's target shape | |

**User's choice:** Two modules + binding table (Recommended)

## D25-03 — Module-count pin

| Option | Description | Selected |
|--------|-------------|----------|
| Each shipping plan, RED first (Recommended) | 15→16 in the collectors plan, 16→17 in the evaluators plan, with the RED quoted before each widening | ✓ |
| Widen to 17 up front | The pin proves nothing for the second module | |

**User's choice:** Each shipping plan, RED first (Recommended)

## D25-04 — Import boundary

| Option | Description | Selected |
|--------|-------------|----------|
| One seam call, narrow inputs (Recommended) | One acquire_repository_evidence call per run, the seam's partition, narrow evaluator inputs, and an import-set test observed RED first | ✓ |
| Collectors call providers directly | A second seam | |
| Evaluators see the whole envelope | Ordering nondeterminism | |

**User's choice:** One seam call, narrow inputs (Recommended)

## D25-06 — RED-observation protocol

| Option | Description | Selected |
|--------|-------------|----------|
| Committed _defective_ cases (Recommended) | Committed defective cases, verbatim REDs in 25-RED-OBSERVATIONS.md, test_no_governed_outcome_raises_uncaught, at least 5 REDs | ✓ |
| One RED for shared machinery | Weaker against SC 2's "each" | |

**User's choice:** Committed _defective_ cases (Recommended)

---

## Claude's Discretion

None.

## Deferred Ideas

None.
