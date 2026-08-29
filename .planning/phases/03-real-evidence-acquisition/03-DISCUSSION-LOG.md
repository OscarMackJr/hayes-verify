# Phase 3: Real Evidence Acquisition - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-08-28
**Phase:** 03-real-evidence-acquisition
**Areas discussed:** Authorization gate vs. static mode; Where the authorization record lives;
Contracts-layer conformance; Fixture source + non-promotion proof

**How this discussion ran.** Four gray areas were presented three times — twice via
`AskUserQuestion` (both returned empty) and once as a plain-text numbered list, per the workflow's
answer-validation fallback. Between the second and third presentation, a background
`gsd-phase-researcher` task from an earlier session completed and wrote `03-RESEARCH.md`; its
measured findings were relayed to the user and materially sharpened two of the four framings. The
user then answered **"go with recommended"** — a single instruction to take Claude's recommended
option in every area. Every selection below is therefore Claude's recommendation, adopted under that
instruction, not an option the user picked individually.

---

## Authorization gate vs. static mode

| Option | Description | Selected |
|--------|-------------|----------|
| Gate covers every path | EVIDENCE-02 is unconditional. The real-world answer is always BLOCKED (002 expired); the record-producing path is reachable only in tests via a fixture authorization synthesized as active. | ✓ |
| Static is a separate lane | Fixture evidence is always producible; the authorization gate governs only a live lane that has no implementation. | |

**User's choice:** "go with recommended" → Gate covers every path (D3-01 … D3-04).
**Notes:** The framing that resolved the apparent EVIDENCE-02 / EVIDENCE-06 conflict was that
authorization governs *whether* acquisition proceeds and mode governs *where* records come from —
two independent constraints, not competing ones. A sub-decision was taken on whether the fixture
provider is invoked at all on a blocked path: it is not, matching Phase 2's
`test_dispatcher_is_never_invoked` precedent. The alternative — widening the envelope's
`checks[].verdict` enum to represent "not evaluated" — was rejected as a cross-phase schema change
to a field Phases 1 and 2 already emit, for a distinction the reason code already carries.

---

## Where the authorization record lives

| Option | Description | Selected |
|--------|-------------|----------|
| Committed git-provenanced artifact only | Phase 2's D2-01/D2-02 pattern; tamper-evident, auditable through git history. | |
| Injected provider seam only | Phase 1's D-04 pattern; nothing committed, everything supplied by the caller. | |
| Both, with distinct roles | Committed artifact is the authorization *of record*; the pure module reads it only through an injected `AuthorizationProvider`. | ✓ |

**User's choice:** "go with recommended" → Both, with distinct roles (D3-05 … D3-10).
**Notes:** Research measured that `datetime` is rejected by `assert_pure`, so the clock cannot live
in the pure module — it forces a fourth Protocol seam. Normalization was chosen in the impure
provider (research option (a)) over integer-tuple comparison (option (b)), for consistency with the
existing character-predicate discipline. The `Z` vs `+00:00` sort hazard got its own named test.
Six distinctly-named stops across two tiers were fixed, so an absent authorization can never be
reported as expired and a broken clock never as unexpired.

**Open item, deliberately not settled:** the grantee of `AA4-BLUTO-ONE-RUN-002` is recorded nowhere.
The research agent correctly refused to invent one. D3-07 records attribution as explicitly absent
(`granted_to: null`, key required so a *missing* key is malformed/tier-1 while explicit null is
verified-unattributable/tier-2), and flags it for a `checkpoint:human-verify`.

---

## Contracts-layer conformance

| Option | Description | Selected |
|--------|-------------|----------|
| Emit Wave 2D records against the existing frozen schema | `wave: "2D"`, `control_id: "EMS-CTRL-039"`, validated against `contracts/schemas/wave2d_evidence_record.schema.json`; add `validate_evidence()` to `ContractBundle`. | ✓ |
| Author a parallel AA4 evidence schema | Avoids touching the contracts layer, but satisfies EVIDENCE-04's words while evading its intent. | |

**User's choice:** "go with recommended" → Wave 2D records against the existing schema (D3-11 … D3-17).
**Notes:** The parallel-schema option was rejected because it recreates the WR-04 failure mode — a
schema nothing in `src/` references, whose constraints are inert. Three measured findings shaped
this area: the two provenance shapes are mutually incompatible (so the phase stamps two objects, not
one); the evidence schema's `$ref` is unresolvable by default and carries a precise vacuity trap
where a record *missing* provenance validates cleanly while a well-formed one crashes; and
`format: date-time` is completely inert. A fourth decision was added that no option had raised:
Phase 3 must never enter `wave2d_evaluation_result.schema.json`, whose required
`result_state` enum structurally forces the inferred verdict EVIDENCE-03 forbids.

---

## Fixture source + non-promotion proof

| Option | Description | Selected |
|--------|-------------|----------|
| Injected zero-argument seams + committed fixtures + four-mechanism non-promotion proof | Pure module plus one impure provider; AST gate, existing schema const, contract-freeze check, and a human checkpoint. | ✓ |
| Wrap or reuse `collect_repository_evidence` / `github_collectors` | Reuses existing collector code, but pulls a `subprocess` network path into the phase closure. | |

**User's choice:** "go with recommended" → seams + committed fixtures + four mechanisms (D3-18 … D3-24).
**Notes:** The reuse option is foreclosed by EVIDENCE-06, and by `REQUIREMENTS.md` marking the Wave
2D workstream "must be preserved untouched"; only the record shape is copied. The sharpest finding
here was that an injected `Path` with `.read_text()` **passes** `assert_pure` — the same defect
class as Phase 2's CR-03 — which is why every seam is constrained to a zero-argument callable.
Widening `FORBIDDEN_CALLS` to close the gap generally was considered and deferred: it is
cross-phase, `ALLOWED_IMPORTS` is pinned by an equality assertion, and the regression risk is
untested. Gate F-2 was taken in a form *stronger* than Phase 2's, because Phase 3's impure provider
is filesystem-only and needs no network-capable import at all.

---

## Claude's Discretion

Recorded in CONTEXT.md `<decisions>` § Claude's Discretion: exact `EVIDENCE_*` code spelling and the
full precedence ordering; the authorization artifact's filenames and placement; whether
`promotion_boundary` ships as a fifth check name (8 → 13) or folds into the structural gates
(8 → 12); Protocol signatures beyond the zero-argument constraint; test file organisation and plan
decomposition; whether provenance arrives as an injected dict or callable.

By the nature of the "go with recommended" instruction, every decision in CONTEXT.md is Claude's
judgement rather than a user selection. The four areas above are the ones where a different ruling
would have produced materially different code, and they are the ones worth revisiting first if the
user disagrees with any outcome.

## Deferred Ideas

- The grantee of `AA4-BLUTO-ONE-RUN-002` — needs a human ruling, not an invention.
- Widening `FORBIDDEN_CALLS` to close the injected-`Path` capability gap generally.
- A live `EvidenceDispatcher` and a live `AuthorizationProvider`.
- A generated cross-module reason-code index (raised in Phase 1; Phase 6's review is the right
  place to judge it).
- Measuring the baseline suite. The research flagged it as unmeasured but attributed it to HEAD
  being a `wip` commit; HEAD is actually `9e0cdc45e6 docs(02): SEC-12 …`. The caution stands on its
  own — the phase's first wave should measure rather than assume 310 passing.
