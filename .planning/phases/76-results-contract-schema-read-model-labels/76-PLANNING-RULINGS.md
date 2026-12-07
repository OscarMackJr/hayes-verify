# Phase 76 -- Planning rulings (plan-check round 1)

**Date:** 2026-12-07
**Sitting:** `/gsd-plan-phase 76`, after the first gsd-plan-checker pass, which found 0 blockers, 8 warnings and 3 info.
**Relay path:** the orchestrator asked all four questions in one call of its own `AskUserQuestion` (each `multiSelect`
false). No subagent stood between any question and its answer. The developer gave no free-text notes.

**Why these were asked and not picked.** U1 ("continue unattended using recommendations") lets the orchestrator pick
warning-level items. It does not cover a real divergence from a locked decision, or a change to the ruled scope.
Checker warnings 1, 2 and 7 diverge from D76-07, D76-10 and D76-17. Warning 6 moves part of a requirement's
enforcement to Phase 77.

These rulings bind the plan revision. Every other checker item is an agent pick (not a ruling), listed at the end.

---

## R76-P1 -- purity rule (header "Purity rule"; checker warning 1, D76-07 vs D76-17)

**Question (verbatim):** Phase 76 purity tests (D76-07 says each new demo5 module's import closure has no clock, no network, no write). D76-17 requires importing run_service_retained.WORKFLOW_SLOTS, whose import closure contains datetime, tempfile and os, so a strict whole-closure check is impossible. The planner narrowed it: network is checked over the whole closure, clock/env/write on the demo5 module's own source only. How should this be handled?

**Options:**
- Narrow + pin closure (Recommended) -- Keep the narrowing and add a test pinning the closure's measured top-level module set, so any new clock or write module entering the closure turns red.
- Narrow as planned -- Accept the planner's narrowing with no extra closure pin.
- Strict, retype slots -- Keep the strict closure rule and stop importing WORKFLOW_SLOTS. This changes D76-17, which says imported, not retyped.

**Selected (verbatim):** Narrow + pin closure (Recommended)

## R76-P2 -- case b (header "Case b"; checker warning 2, D76-10/D76-12)

**Question (verbatim):** Phase 76 run label, case b. D76-10/D76-12 say a consumption record that is present but does not match counts as case b, and the label still renders without refusal. Plan 76-04 adds two refusals: (1) a record whose key set is not the exact seven expected keys is refused as malformed; (2) a record whose run_id and manifest_sha256 match but which names a different target or commit is refused. Which behaviour?

**Options:**
- Literal D76-10 + refuse contradiction (Recommended) -- A malformed or non-matching record gives case b, as ruled. Only a record that matches run_id and manifest_sha256 but contradicts the manifest's target or commit is refused, a case the ruling did not address.
- Keep both refusals -- Malformed records and target or commit contradictions are both refused, failing closed beyond the ruled wording.
- Literal D76-10 only -- No refusals at all: every non-matching, malformed or contradicting record gives case b.

**Selected (verbatim):** Literal D76-10 + refuse contradiction (Recommended)

## R76-P3 -- origin rule (header "Origin rule"; checker warning 7, D76-17)

**Question (verbatim):** Phase 76 evidence origin (D76-17 says to derive it 'by the same rule as the Phase 75 disclosure'). Plan 76-04 changes the rule for a fixture-only run (retained_set_sha256 null): a workflow slot counts as fetched from the target only when a retained set exists, so synthetic fixture records never read as target findings (D5LABEL-02). Under the unchanged Phase 75 rule, controls 033 and 042 would be labelled target-fetched in a plain fixture run. Which rule?

**Options:**
- Keep deviation + contrast test (Recommended) -- Use the planner's rule, and add a planted test showing the Phase 75 rule would have labelled 033 and 042 target-fetched in the plain run. The deviation is recorded in the SUMMARY.
- Phase 75 rule unchanged -- Apply the disclosure rule as-is, even when no material was retained.

**Selected (verbatim):** Keep deviation + contrast test (Recommended)

## R76-P4 -- D5SCH-02 Markdown clause (header "D5SCH-02"; checker warning 6)

**Question (verbatim):** D5SCH-02 has two clauses: no score-shaped property in the schema, and no percentage beside an outcome or category word in the rendered Markdown. Phase 76 has no renderer, so the Markdown clause cannot be enforced in Phase 76, yet REQUIREMENTS maps D5SCH-02 to Phase 76 only. How should the Markdown clause be handled?

**Options:**
- Carry to Phase 77 SC (Recommended) -- Record a partial close in 76, and add the Markdown clause by hand to the ROADMAP Phase 77 success criteria and the REQUIREMENTS traceability, so it cannot be ticked unenforced.
- Partial-close note only -- Note the partial close in the 76 SUMMARY, and raise it again at the Phase 77 discussion without editing ROADMAP now.

**Selected (verbatim):** Carry to Phase 77 SC (Recommended)

---

## Agent picks under U1 (not rulings)

- **Checker warning 3:** a per-path instance-level plant for every object node of a valid output. Each node gets an
  injected extra key, and validation must fail at each one (D76-08).
- **Checker warning 4:** the `tests/test_demo0_*.py` before-run is taken once at the pre-76-03 baseline. The failing ids
  are compared after 76-03, 76-04 and 76-06.
- **Checker warning 5:** the schema's conditional branches are resolved explicitly. Each conditional rule gets a planted
  instance that the schema must reject.
- **Checker warning 8:** the 76-06 binding refusals move to their own task.
- **Checker info 1:** threat cells name where the parametrised purity case comes from.
- **Checker info 2:** the orchestrator measures and pre-registers the BLOCKED-run figures before dispatching 76-06.
- **Checker info 3:** no change. The WR-07 question (76-02) is asked at the start of execution.
