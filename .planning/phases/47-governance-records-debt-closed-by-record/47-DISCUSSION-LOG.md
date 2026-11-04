# Phase 47: Governance Records & Debt Closed by Record - Discussion Log

> **Audit trail only.** Not consumed by downstream agents. Decisions are in `47-CONTEXT.md`.

**Date:** 2026-11-04
**Phase:** 47-governance-records-debt-closed-by-record
**Instruction (verbatim):** "/gsd-discuss-phase 47"
**Relay path:** every question was asked through the orchestrator's own `AskUserQuestion` in the main
session (three questions in one call, then one in a second call); no subagent sat between any question
and its answer.

---

## Rule 4

**Question as asked:** HGOV-01: where should the record that rule 4's Phase 40 exception has lapsed for v6.1 live? Three shard tests read or pin .planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md: test_suite_shard_partition.py:489 reads its text, test_suite_shard_completeness.py:583 lets a template edit through only under signed item E10, and test_suite_shard_signed_list.py:251 lists it whole-file.

| Option | Description | Selected |
|---|---|---|
| New record, template untouched (Recommended) | A new file, .planning/v6.1-DISPATCH-RULE.md, records the lapse and the per-plan path-list rule. Every v6.1 dispatch prompt cites it. The template and the three shard tests stay byte-unchanged. | ✓ |
| Edit template rule 4 | Rewrite rule 4 in the template itself. This goes through the shard procedure's signed-item path, and the three shard tests are re-checked. | |

**Selection (verbatim):** "New record, template untouched (Recommended)"

## Close by rec (multi-select)

**Question as asked:** HGOV-02: which DEBT_ALL groups does Phase 47 close by written record (current file:line plus the test that pins it, with no code change)? Scoping found three: B11, already closed at HEAD (T-43-12, T-43-14, T-43-52, R5-IN42-01, CR43-09); B6, stale prose and superseded figures (shard-4 3586.83 s, superseded by Phase 45's 1901.88 s max; CR40R5-07/08/10, CR40R8-01/03/04, CR40-21, CR40-22); and B12, accepted residuals that already have a ruling and a pinning test (13 T-43 rows, R44-99, R44-105).

| Option | Description | Selected |
|---|---|---|
| B11 already closed | Mark each id closed, citing the file:line and the test that shows it. | ✓ |
| B6 stale figures/prose | Close each as stale or superseded, with one disposition line per id. suite_estimates.json is not touched. | |
| B12 ruled residuals | Record each as closed by its existing ruling. T-43-34 and T-43-89 are kept open, because the CR43-08 and CR43-07 fixes in Phase 48 move them. | |

**Selection (verbatim):** "B11 already closed"

## SUMMARY meta

**Question as asked:** HGOV-03: 27 v6.0 requirement ids have no requirements-completed key in any SUMMARY. How should that be corrected?

| Option | Description | Selected |
|---|---|---|
| Add the key to the earning SUMMARY (Recommended) | Each id goes into the frontmatter of the one SUMMARY its traceability row and VERIFICATION name as completing it, usually the phase's last plan. Insert-only, line-neutral elsewhere, by hand. | ✓ |
| Every SUMMARY that names it | Add the id to every plan SUMMARY that lists it under the non-standard `requirements:` key, or mentions it, as worked on. | |
| One ledger file instead | Leave the executed SUMMARY files untouched. A new file maps each of the 27 ids to its completing plan, and HGOV-03's criterion is re-worded to accept that. | |

**Selection (verbatim):** "Add the key to the earning SUMMARY (Recommended)"

## B6 / B12

**Question as asked:** B6 (stale prose and superseded figures such as shard-4's 3586.83 s) and B12 (accepted residuals that already have a ruling and a pinning test) are not closed by record in Phase 47. Which phase owns them?

| Option | Description | Selected |
|---|---|---|
| Phase 51 gate (Recommended) | Both groups are quoted in the v6.1 review packet with their current state, and you rule on them at the closing checkpoint. No phase edits them before that. | ✓ |
| B6 to Phase 50, B12 to the gate | Phase 50 (test governance) re-checks the B6 figures and prose; B12 goes to the gate. | |
| Not carried | Leave both as they stood at the v6.0 close: recorded, but not part of v6.1's outcome list. | |

**Selection (verbatim):** "Phase 51 gate (Recommended)"

---

## Not asked (mechanical)

- The W3 fix to `43-VALIDATION.md:65` (stale test name): no fork; recorded as D47-06.

## Claude's Discretion

- One plan or two; executor or by hand; the record's file name (see `47-CONTEXT.md`).

## Deferred Ideas

- B6 and B12 to the Phase 51 gate; the design forks to phases 48-50.
