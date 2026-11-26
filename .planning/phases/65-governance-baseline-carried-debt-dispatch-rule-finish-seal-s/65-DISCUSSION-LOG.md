# Phase 65: Governance, Baseline & Carried Debt -- Dispatch Rule, FINISH_SEAL Stop, CR641-W1/W2 - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-11-26
**Phase:** 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
**Areas discussed:** FINISH_SEAL outcome, CR641-W1 fix shape, Dispatch check & seam, Baseline mechanics

**Relay path:** the orchestrator asked every question through its own `AskUserQuestion` in the main session, and no
subagent stood between a question and its answer. Each "(Recommended)" mark was the orchestrator's. The developer
gave no free-text notes on any question.

**Area selection (multiSelect):** all four were offered, and all four were selected: "FINISH_SEAL outcome, CR641-W1
fix shape, Dispatch check & seam, Baseline mechanics".

---

## FINISH_SEAL outcome

**Q (FS outcome):** At FINISH_SEAL, if the supplied applicability set is not bound to the 2.0.3 triple, what should
happen? The terminal record is already durable, so it can't be re-sealed the way VERIFY seals FAILED or RESUME seals
BLOCKED.

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse, exit 34 NOT_BOUND (Recommended) | Return the existing SVC_APPLICABILITY_NOT_BOUND envelope (exit 34), write nothing, and leave the run unfinished so a later call with the bound set can finish it. This reuses a code that means exactly this, and no new code is added. | ✓ |
| Refuse, exit 33 NOT_INTACT | Return the existing FINISH_SEAL refusal, STORE_LOG_NOT_INTACT (exit 33), and write nothing. One refusal path for FINISH_SEAL, but the code wrongly suggests the log is damaged. | |
| New refusal code | Add a FINISH_SEAL-specific code. It is the most explicit, but it adds to the code tables that tests pin. | |

**Q (FS arms):** FINISH_SEAL has two arms: the normal one (`_finishable`) and the FAILED-interrupted-beside-a-stray-package arm (`_finishable_beside_stray_package`, R44-106/R44-110). Which arms should the stop cover?

| Option | Description | Selected |
|--------|-------------|----------|
| Both arms (Recommended) | Check once, before either arm runs, so no FINISH_SEAL path finishes a miscited set. The named test covers each arm. | ✓ |
| Normal arm only | Leave the stray-package arm as ruled in R44-106 and record that it isn't covered. | |

---

## CR641-W1 fix shape

**Q (W1 fix):** CR641-W1: how should the dict-subclass `.get` bypass be closed? `_applicability_bound` also gates the fresh path (`_INPUT_CHECKS`, `_pre_run_applicability_refusal`) and replay, so any fix changes what a subclass input gets there as well. Each such change would be named in the plan.

| Option | Description | Selected |
|--------|-------------|----------|
| Exact-type predicate (Recommended) | The review's fix: `type(...) is dict/list` and `dict.get(record, ...)`, matching `_pinned_records_bound`. Every caller gets it at once, and it is one function. The agreement test with the launcher's `_citations_bound` must still pass. | ✓ |
| Canonicalise at run() | Turn applicability_records into plain JSON objects once (`json.loads(json.dumps(...))`) at entry, and feed the same object to the rebuild and the predicate. The predicate is unchanged, but run() gets a new transform. | |
| Both | Exact-type predicate plus canonicalising at entry, as defence in depth. More surface, and more tests whose outcome may change. | |

**Q (Info items, multiSelect):** 64.1-REVIEW also carried four Info items (CR641-I1..I4, carried under R641-E2). DDEBT-02/03 name only W1/W2. Should any be folded into Phase 65?

| Option | Description | Selected |
|--------|-------------|----------|
| I1: more STOPTEST plants | Parametrise the VERIFY stop test over two or three more plants: path in the last record, an appended second citation, the key removed. | |
| I2+I3: docstring fixes | Correct the `_verified_rebuild` 'None means only' docstring, and reflow the `_existing_run` paragraph. Comments only. | |
| None (Recommended) | Keep to what DDEBT-02/03 name. The Info items stay carried debt. | ✓ |

---

## Dispatch check & seam

**Q (Check home):** Where should the committed DGOV-01 check live?

| Option | Description | Selected |
|--------|-------------|----------|
| One .planning script (Recommended) | One milestone-level `.planning/v6.6-DISPATCH-CHECK.py`, self-test included, run over every v6.6 plan by the plan-checker and executor. It isn't a source edit, so it can commit before the baseline, and it doesn't touch tests/suite_shards.json. | ✓ |
| Per-phase .py.txt | The v6.5 pattern: each phase dir holds its own `6x-DISPATCH-CHECK.py.txt`. Familiar, but five copies that drift (the 62/63 copies now fail at HEAD). | |
| Test under tests/ | `tests/test_v6_6_dispatch_rule.py`, run in the governed suite. Strongest, but it is a source edit (so it must wait for the baseline) and needs a suite_shards row under an R62-01-style exception. | |

**Q (Check base):** The 62/63 dispatch checks fail at HEAD because later work moved what they measured. How should the v6.6 check judge whether a listed path is an 'existing file'?

| Option | Description | Selected |
|--------|-------------|----------|
| Against a pinned v6.6 base (Recommended) | 'Existing' means present at the v6.6 base commit (the opening commit fdd84a4be9, the analogue of v6.5's f46c390cc9). The check reads only plan text and `git ls-tree` at that base, so later commits can't turn it red. | ✓ |
| Against HEAD | Simpler, but it can turn red as phases add files: the 62/63 failure mode. | |

**Q (Later seams):** Phase 66's files can't be known until each red is diagnosed, and the Phase 67 profile file shape (new vs edit) is asked at Phase 67. How should DGOV-01's seam handle that?

| Option | Description | Selected |
|--------|-------------|----------|
| Append per phase by ruling (Recommended) | Phase 65 writes the seam for what is known (65's own files, and the fixed never-edited set). Phases 66-69 each append their own seam section, ruled verbatim by you, before their first plan. The rule file is append-only. | ✓ |
| Broad pre-allowance now | Grant classes up front: e.g. tests/** and src/hayes_verify/run_service_* for DRED-01. Less ceremony later, but a weaker seam. | |

---

## Baseline mechanics

**Q (Order):** Order of work in Phase 65: the dispatch rule and its .planning check aren't source edits. The debt fixes, including their RED tests, are. What sequence should the plans follow?

| Option | Description | Selected |
|--------|-------------|----------|
| Rule → pre-register → baseline → debt (Recommended) | (1) Commit the dispatch rule and check. (2) Commit the expected red set alone (F641's 15, node-level), before shard 1. (3) Run the full six-shard baseline in the background with Kernel-Power reads, and commit its record. (4) Only then the DDEBT-01..03 RED tests and fixes. `git log` shows the baseline before the first source edit. | ✓ |
| Baseline first of all | Run the suite before even the dispatch rule commits. Purest, but the rule work waits ~5.5 h for nothing. | |

**Q (Divergence):** If the baseline's red set differs from F641's 15 (a new red, or one of the 15 now passing), what does Phase 65 do?

| Option | Description | Selected |
|--------|-------------|----------|
| Record, rule per test, defer fixes (Recommended) | Classify every difference against the pre-registered set, and name Kernel-Power or live ../ems causes. Put each difference to you at a checkpoint, one test at a time, only to decide whether it joins Phase 66's list. No red is fixed in Phase 65. | ✓ |
| Stop the phase | Any divergence halts Phase 65 until it is understood, before the debt work starts. | |

---

**Close (Done):** "I'm ready for context".

## Claude's Discretion

- How the plans are split, within the D65-08 order.
- Driving the FINISH_SEAL test through `run()` in process.
- Reusing or adapting the 64.1 classifier.

## Deferred Ideas

- CR641-I1..I4 stay carried debt.
- Fixing baseline reds or divergences belongs to Phase 66.
- The seams for Phases 66-69 are appended per phase by ruling.
