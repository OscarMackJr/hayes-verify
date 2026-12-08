# Phase 77 -- Planning rulings

**Date:** 2026-12-08
**Sitting:** `/gsd-plan-phase 77`, after the phase research (`77-RESEARCH.md`), before the planner ran.
**Relay path:** the orchestrator asked one question through its own `AskUserQuestion` (`multiSelect` false). No
subagent stood between the question and its answer. The developer gave no free-text notes.

**Why this was asked and not picked.** U1 ("continue unattended using recommendations") covers workflow steps and
warning-level items. It does not cover the meaning of a requirement's words. Here the milestone research
(`.planning/research/v7.0/RESEARCH.md:90-91`) and the phase research read D5RPT-01's "support and applicability
dimensions" differently, which is a real divergence.

---

## R77-P1 -- support and applicability dimensions (header "Support dims"; D5RPT-01, D77-13)

**Question (verbatim):** Phase 77 control detail must show "the support and applicability dimensions" (D5RPT-01, D77-13). Nothing defines those words. The milestone research (.planning/research/v7.0/RESEARCH.md:90-91) treats support as demo3_support_derivation's fixture_evaluable/live_reachable + reason, and applicability as the EMS applicability record. Neither is in the run package; both are derivable from docs/demo3/PER_CONTROL_DESIGN_RECORD.json and DESIGN_RULING_RECORD.json. The phase research instead proposes using only read-model fields: support = category, condition codes and unresolved_condition; applicability = applicability_source, authority_gap_reason and input_problem. Which should the report print?

**Options:**
- Read-model fields (Recommended) -- Support = category + condition codes + unresolved_condition; applicability = applicability_source, authority_gap_reason, input_problem. Every value is cited into the store or as a derive: value. No new input.
- Demo3 design records -- Support = fixture_evaluable/live_reachable + reason from demo3_support_derivation; applicability = EMS applicability record. This adds repo docs as a new citation target and a new renderer input outside the read model.
- Both -- Print the read-model fields and the demo3 design-record dimensions, each cited. Most complete, but the largest scope.

**Selected (verbatim):** Read-model fields (Recommended)

**Binding effect.** Control detail prints the support dimension as the control's category, condition codes and
`unresolved_condition`, and the applicability dimension as `applicability_source`, `authority_gap_reason` and
`input_problem`. Each value is cited per D77-01/D77-02. The renderer takes no input beyond the read model's inputs.

---

## Agent picks under U1 (not rulings)

Each is the phase research's recommendation. None changes a ruled word.

- **AP77-01, null `fixture_statement` on unsealed runs.** When there is no package to point into, the D77-09 record
  text is cited as a named derivation (`derive:fixture_statement`, `derive:known_limitations`).
- **AP77-02, summary counts.** The executive summary lists seven category counts: the six ruled categories plus
  "no category", read from `docs/demo5/SEMANTICS_TABLE.json`.
- **AP77-03, D77-07 on BLOCKED/FAILED runs.** The ruled sentence renders unchanged with zero counts ("Of 21 controls,
  0 ... 0 ... 0 ... 0"). That is accurate, and the wording is ruled, so it is not reworded.
- **AP77-04, research, Nyquist validation and pattern mapping** run as the workflow's default steps.
