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

## Agent picks from the plan-check rounds (not rulings)

The first gsd-plan-checker pass found 3 blockers, 4 warnings and 4 info. All were mechanical, and none diverged from
a ruled decision, so the orchestrator sent every item back to the planner as agent picks under U1. Round 2 passed
with one info note.

- **AP77-05, capitalised category headings.** The planner computes each category heading as the table word with
  its first letter upper-cased (`category_heading`). That makes the seventh heading read exactly "No category", as
  D77-12 names it. The other six read, for example, "## Blocked" and "## Criterion matched". Summary bullets,
  `derive:` citations, outcome displays and every sweep still use the table words unchanged. This is typography,
  not a word change. If the developer wants lowercase headings, it goes back to them (D76-14).
- **AP77-06, the round-1 fixes.** Each new file is staged by explicit path before its commit. The import and call
  checks are AST-based, so ruled docstring prose is not counted. The shard check matches the exact path. Planted
  controls were added to three 77-02 tests. The research open questions are marked RESOLVED, and VALIDATION is
  finalised.

---

## Execution rulings

### R77-E1 -- 77-01 Task 2 STOP: the claim pattern trips the purity closure (header "77-01 STOP")

Asked 2026-12-08 by the orchestrator's own AskUserQuestion after the 77-01 executor stopped under the STOP rule "the
closure differs from its pin". The plan's `CLAIM_PATTERN = re.compile(...)` measured dynamic
`{hayes_verify.demo5_citations:compile}` against the pre-registered empty set, because
`tests/test_aa4_launcher_purity.py::FORBIDDEN_CALLS` contains `compile` and the check matches a call's attribute name.
Task 1 (the cleanup list, 8bfae9a077) was committed; nothing of Task 2 remained in the tree (porcelain 266).

**Options offered, in order:**
- `Pattern as text (Recommended)` -- keep the pin and the purity check unchanged; demo5_citations holds
  `CLAIM_PATTERN_TEXT: Final[str]` and uses `re.finditer(CLAIM_PATTERN_TEXT, ...)`; the parity test compares it with
  `demo0_report.CLAIM_PATTERN.pattern`; the plan's parity wording and exact-names list are amended; D77-04's inline form
  is unchanged.
- `Widen the pin` -- re-pin with dynamic `{demo5_citations:compile}` and let `module_problems` allow `re.compile`.
- `Stop the phase here`.

**Option selected (verbatim):** "Pattern as text (Recommended)"

**Binding effect.** 77-01-PLAN.md is amended in place (must_haves D77-04 truth, Task 2 behaviour Parity line and
planted control, Task 2 action names list) to `CLAIM_PATTERN_TEXT`; the closure pin and every purity check stay as
registered. No other plan references the demo5_citations claim pattern.
