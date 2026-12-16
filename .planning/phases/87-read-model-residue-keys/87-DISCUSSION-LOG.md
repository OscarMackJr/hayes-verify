# Phase 87: Read-Model Residue Keys - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-16
**Phase:** 87-read-model-residue-keys
**Areas discussed:** Row-key strictness, Detail wording & order, RCKEY-02 carry record, Plan split (all four offered, all four selected)

---

## Row-key strictness

| Option | Description | Selected |
|--------|-------------|----------|
| Every row (Recommended) | `any(key not in row ...)` like the existing control_id checks; matches both writers | ✓ |
| Only where read | Mirror each read path; per-state plants | |

| Option | Description | Selected |
|--------|-------------|----------|
| Presence only (Recommended) | RCKEY-01 and AUD71-6 cover a missing key; a wrong-typed value is carried | ✓ |
| Presence and type | Also refuse a wrong-typed value; widens Phase 87 beyond Q4 | |

**User's choice:** Every row; Presence only.

---

## Detail wording & order

| Option | Description | Selected |
|--------|-------------|----------|
| Existing form (Recommended) | 'the terminal record lacks <key>' etc., as in Phase 85 | ✓ |
| Name the stage too | Append the read stage; breaks the Phase 85 style | |

| Option | Description | Selected |
|--------|-------------|----------|
| Grouped by record (Recommended) | Each check next to its record's existing checks; precedence unchanged | ✓ |
| Appended at the end | Smallest diff; fixture/event problems would win over missing terminal keys | |

**User's choice:** Existing form; Grouped by record.

---

## RCKEY-02 carry record

| Option | Description | Selected |
|--------|-------------|----------|
| SUMMARY + VERIFICATION (Recommended) | List under "Carried" in the SUMMARY; VERIFICATION checks it against RESEARCH § 3 | ✓ |
| Also a carry file | Standalone 87-CARRIED-RESIDUE.md | |
| Also a pinning test | Assert the carried sites still raise an uncoded KeyError | |

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, carry it (Recommended) | Add the wrong-typed-value class to the carried list as a disclosed addition | ✓ |
| No, § 3 only | Keep the list strictly one-to-one with § 3 | |

**User's choice:** SUMMARY + VERIFICATION; Yes, carry the type gap.

---

## Plan split

| Option | Description | Selected |
|--------|-------------|----------|
| One plan, RED task first (Recommended) | As 85-02: Task 1 RED by AssertionError, committed; Task 2 the fix | ✓ |
| Two plans | RED tests in 87-01, fix in 87-02; the tree is red in between | |

| Option | Description | Selected |
|--------|-------------|----------|
| Research set as is (Recommended) | read_model, purity, profile_boundaries, report*, the two consumption sweeps; real-render pin out | ✓ |
| Add all test_demo5_* | Broader per-phase coverage; longer | |

**User's choice:** One plan, RED task first; Research set as is.

---

## Claude's Discretion

- The plant-builder structure and the shape of the leg extension, within the constraints in CONTEXT.md.

## Deferred Ideas

- Type checks on residue keys (carried, D87-06).
- The residue beyond the 11 per research § 3 (carried, D87-05).
