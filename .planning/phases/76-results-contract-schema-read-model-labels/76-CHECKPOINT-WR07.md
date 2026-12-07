# Phase 76 checkpoint: WR-07 ruling (plan 76-02 Task 1)

**Source.** Asked 2026-12-07 by the orchestrator's own AskUserQuestion in the main session (`multiSelect` false), with
no subagent between question and answer. It was asked while the 76-01 executor ran, as 76-02's objective permits (the
question does not depend on 76-01's result). This record was written by the orchestrator after the answer and after
76-01 committed (f021c7183c, 19d95098e2), before any edit for 76-02.

**Question (verbatim):**

How is WR-07 closed, given that its prescribed fix changes the existing T1 plant's outcome (D76-03)?

WR-07 (75-REVIEW.md): `derive_status("C1", "Adopt as drafted", None)` returns `adopted` whatever was typed, and T1 refuses a record whose genuinely typed answer equals a label, so the recorder must relabel a typed answer as `option` to write it. The prescribed fix: pass `answer_type` into `derive_status` and return `amendment requested (unconfirmed)` for any typed answer; make T1 check only that the answer type is `option` or `typed`, and that `option` implies the selection is an offered label. After that fix the existing T1 plant is reported by U1 and N1, so `test_each_record_rule_is_load_bearing[T1]` would fail unless its plant changes. The committed sitting 1 has `option` answers only, so its ruled rows do not change under any option.

**Options offered, in order:**

1. `Apply the review's fix and change the T1 plant (Recommended)` -- Pros: Closes WR-07 fully: a typed answer is never adopted, and the record can carry it truthfully. The T1 plant becomes an off-vocabulary answer type (`bogus`), which only T1 reports, so the T1 case stays load-bearing. Cons: Changes what one existing test case asserts (its plant). A new test pins the typed-equals-label case to amendment.
2. `Additive part only; record the grammar issue as not fixed` -- Pros: No existing assertion changes. A new test proves a typed answer never counts as adopted in the closure. Cons: T1 still forces the relabel the review describes; that part of WR-07 stays open, which D76-02 says should not happen.
3. `Leave unruled` -- Pros: Nothing changes now. Cons: WR-07 stays open and this plan stops.

**Selected (verbatim):** Apply the review's fix and change the T1 plant (Recommended)

**Free-text notes (verbatim):** none
