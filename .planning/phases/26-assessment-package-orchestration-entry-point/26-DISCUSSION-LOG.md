# Phase 26: Assessment Package & Orchestration Entry Point — Discussion Log

**Date:** 2026-09-23
**Mode:** default (no flags)
**For human reference only.** Downstream agents read `26-CONTEXT.md`, not this file.

## Prior context loaded before asking anything

Read before generating gray areas, so already-decided questions were not re-asked:
`.planning/PROJECT.md`, `.planning/REQUIREMENTS.md`, `.planning/STATE.md`,
`.planning/ROADMAP.md` § Phase 26, Phase 21's `21-CHECKPOINT-CONTRACTS-REVIEW.md` and
`21-DECISION-RECORD.md`, Phase 25's `25-CONTEXT.md`, `25-VERIFICATION.md` and `deferred-items.md`.

**This materially changed the questions asked.** Three candidate gray areas — the volatile-field
allowlist, the golden/ignored storage split, and the canonical JSON form — were dropped **before
being put to the developer**, because Phase 21's contracts review already ruled all three on
2026-09-17 (D3, D4, D7), each recorded with a verbatim option selection. Asking again would have
re-opened a genuinely-performed ruling, which CLAUDE.md forbids.

Twenty of twenty Phase 21 items were ruled APPROVING; none was left NOT YET RULED.

## Codebase scouted

Measured at HEAD `2bca79e1a9` to ground the options in what is actually in the tree:

| Measured | Result |
|---|---|
| `src/hayes_verify/cli.py` | 1298 bytes — frozen byte-unchanged by ENTRY-01 |
| `src/hayes_verify/orchestration.py` | 544 bytes — frozen byte-unchanged by ENTRY-01 |
| `tests/fixtures/demo1a/golden/` | exists, holds only `phase21-sweep-coverage/package.json` |
| fixture target repositories | **2** — `demo1a-fixture-repository`, `demo1a-substituted-repository` |
| `GC-WR-01` precedent | cited in 4 existing modules |

The frozen-entry-point measurement is what established that Phase 26's entry point must be a **new
module**, which shaped the entry-point question rather than leaving it open-ended.

## Areas offered

Four, all selected by the developer:
Golden scenario set · Entry point shape · What replay proves · run_id derivation

## Questions and rulings

### 1. Golden packages: which scenarios get one?

Options offered, in order: `Two runs + one refusal (Recommended)`; `One per target repository (2)`;
`One golden only`; `Two runs, no refusal golden`

**Selected (verbatim):** "Two runs + one refusal (Recommended)"

Notes: the refusal golden pins the fail-closed package shape, which no successful-run golden
exercises. The Phase 21 sweep-coverage fixture stays as-is and is not one of the three.

### 2. Entry point: what surface, and where does the JSON go?

Options offered, in order: `Library fn + python -m, JSON both (Recommended)`;
`Library function only`; `python -m only, JSON to stdout`

**Selected (verbatim):** "Library fn + python -m, JSON both (Recommended)"

Notes: the library function keeps the phase fixture-testable; the runnable surface gives Phase 27's
certification packet something to cite. The `python -m only` option was noted as costly in a suite
whose full runs already take 30-50 minutes, because tests would have to drive it via subprocess.

### 3. ENTRY-02 replay: what must it actually prove?

Options offered, in order: `Re-execute from the manifest (Recommended)`; `Re-verify stored results`;
`Both legs, named separately`

**Selected (verbatim):** "Re-execute from the manifest (Recommended)"

Notes: the strong claim — pipeline determinism — rather than package self-consistency. The
unselected re-verification leg is recorded in `<deferred>` and would need its own ruling.

### 4. run_id: how is it generated?

Options offered, in order: `Deterministic digest of inputs (Recommended)`; `UUID4 per run`;
`Digest + wall-clock suffix`

**Selected (verbatim):** "Deterministic digest of inputs (Recommended)"

Notes: makes replay checkable end-to-end. The trade-off was stated in the option text — a
reproducible `run_id` leaves that allowlist entry near-vacuous, so PACKAGE-03's non-vacuity rests
on the two timestamps. See the derived-consequences block in `26-CONTEXT.md`.

## Provenance

All four rulings were given as named option selections in the orchestrator's own `AskUserQuestion`
in the main session on 2026-09-23. **None was relayed through a subagent.** Option labels are quoted
verbatim in `26-CONTEXT.md` and above.

## Orchestrator analysis recorded, NOT developer rulings

`26-CONTEXT.md` carries a "Derived consequences" block labelled explicitly as orchestrator analysis.
It is not a ruling and must not be cited as one. Its four items: the allowlist's non-vacuity now
rests on the timestamps and needs a named test showing a pointer actually differs; D3's
raise-on-unresolved means the writer must always emit all three pointers; replay can assert a
reproduced `run_id` as an addition but never as a substitute for the stripped comparison; and the
refusal golden must come from a refusal the real entry point can reach.

## Scope creep

None. Discussion stayed inside the phase boundary.

## Deferred

The unselected replay leg; DI-25-03, DI-25-04 and DI-25-05 carried forward from Phase 25.
