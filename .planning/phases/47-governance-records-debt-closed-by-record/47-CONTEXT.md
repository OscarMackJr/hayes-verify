# Phase 47: Governance Records & Debt Closed by Record - Context

**Gathered:** 2026-11-04
**Status:** Ready for planning

<domain>
## Phase Boundary

Records only, no code. Before any v6.1 code phase: record that the Phase 40 rule-4 exception has
lapsed for v6.1 and how every v6.1 dispatch names its permitted paths (HGOV-01); close by written
record the DEBT_ALL ids that are already closed at HEAD (HGOV-02); fix the stale test name in
`43-VALIDATION.md` and add the missing `requirements-completed` SUMMARY metadata for the 27 v6.0
requirement ids (HGOV-03). Nothing under `src/`, `schemas/` or `tests/` changes in this phase.

</domain>

<decisions>
## Implementation Decisions

All four answers below were given by the developer through the orchestrator's own `AskUserQuestion`
in the main session on 2026-11-04 (verbatim selections in `47-DISCUSSION-LOG.md`). An option marked
"(Recommended)" was the orchestrator's recommendation; selecting it is the developer's ruling.

### The rule-4 record (HGOV-01)
- **D47-01:** "New record, template untouched (Recommended)". A new file,
  `.planning/v6.1-DISPATCH-RULE.md`, records that rule 4's exception ("an edit the signed record of
  Phase 40 names") has lapsed for v6.1 under start ruling Q7, and states the v6.1 rule: each plan
  names the exact `src/`, `schemas/` and `tests/` paths it may edit, and its dispatch prompt carries
  that list; `pyproject.toml`, `.gitignore`, any `conftest.py`, `tests/__init__.py`, `generated/`,
  `contracts/` and `../ems` stay forbidden. Every later v6.1 dispatch prompt cites this file.
  `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` stays byte-unchanged, because
  `tests/test_suite_shard_partition.py:489` reads its text, `tests/test_suite_shard_completeness.py:583`
  admits a template edit only under signed item E10, and `tests/test_suite_shard_signed_list.py:251`
  lists it whole-file.

### Debt closed by record (HGOV-02)
- **D47-02:** Only scoping group **B11** is closed by record in this phase: T-43-12, T-43-14, T-43-52,
  R5-IN42-01 and CR43-09. Each closure cites a current file:line at HEAD and the test or record that
  shows it closed (scoping evidence to re-verify, not to trust: `44-VERIFICATION.md:261-283`,
  `44-02-PLAN.md:409`, `tests/test_run_service_store_gates.py:17`). If re-verification finds any of
  the five still open, it is not closed; it is listed against the phase that owns its code.
- **D47-03:** B6 (stale prose and superseded figures: CR40R5-07/08/10, CR40R8-01/03/04, the shard-4
  3586.83 s figure, CR40-21, CR40-22) and B12 (accepted residuals with a ruling and a pinning test:
  T-43-13/31/34/38/50/54/57/68/72/77/84/86/89, R44-99, R44-105) are **not** closed in this phase.
  The developer selected "Phase 51 gate (Recommended)": both groups are quoted in the v6.1 review
  packet with their current state and ruled on at the closing checkpoint; no phase edits them first.
  (The developer was offered B6 and B12 for closing by record and did not select them.)
- **D47-04:** Every other DEBT_ALL id (all groups except B11) is listed in the Phase 47 record against
  the v6.1 phase that owns it (48, 49, 50 or the 51 gate), per roadmap criterion 2, so that no id that
  still needs code is closed by record. The owning phase comes from the roadmap's requirement mapping
  and the scoping table; where an id has no clear owner, it goes to the 51 gate and is named as such.

### SUMMARY metadata (HGOV-03)
- **D47-05:** "Add the key to the earning SUMMARY (Recommended)". Each of the 27 v6.0 requirement ids
  missing from any `requirements-completed` key goes into the frontmatter of the one SUMMARY that its
  REQUIREMENTS.md traceability row and its phase VERIFICATION name as completing it (usually the
  phase's last plan). Insert-only: no other line of any SUMMARY changes. Edited by hand, never through
  `requirements.mark-complete`. Where a SUMMARY already has `requirements-completed: []`, the list is
  filled in place.
- **D47-06 (no question asked; mechanical):** `43-VALIDATION.md:65` is corrected to name
  `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`
  (`tests/test_run_service_entry_sources.py:191`) instead of the pre-43-08 name, by a line-neutral edit
  (W3 / GC43-IN-08). Phase 50's Nyquist pass may later rewrite the file; this fix does not wait for it.

### Claude's Discretion
- Whether Phase 47 is one plan or two, and whether it is executed by a gsd-executor or by hand in the
  main session: records only, so either is fine, provided the permitted-path rule of D47-01 is
  followed in the dispatch itself (allowed: the new `.planning/v6.1-DISPATCH-RULE.md`, the Phase 47
  record, `43-VALIDATION.md`, and the frontmatter of the named v6.0 SUMMARY files; nothing else).
- Format of the Phase 47 record of closures and owners (one file, for example
  `47-DEBT-DISPOSITION.md`, is suggested).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings
- `.planning/v6.1-MILESTONE-START-RULINGS.md` — Q1-Q13; Q7 (rule-4 lapse, per-plan path lists), Q8
  (ruled forks pre-authorize only what they name), Q9 (forks at each phase), Q10 (phase shape), Q11.
- `.planning/REQUIREMENTS.md` — HGOV-01..03 and the traceability table.
- `.planning/ROADMAP.md` § Phase 47 — the four success criteria.
- `CLAUDE.md` — environment invariants, threat-model rule, protected worktree, § Scope.

### What is carried
- `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md` § DEBT_ALL
  (lines ~1838-1991) — the DEBT_ALL list as ruled at the v6.0 gate.
- `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md` — the
  gate record (R `c89791251b`).
- `.planning/v6.0-MILESTONE-AUDIT.md` — § 2 (the 27 partial requirement ids and their SUMMARY gaps),
  § 6 W3.
- `.planning/milestones/v6.0-ROADMAP.md` § Known Gaps at Close.

### Files this phase reads or edits
- `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` — rule 4 at :24-27; read only, never edited.
- `.planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md` — line 65 (W3).
- `.planning/phases/4[0-6]-*/4[0-6]-*-SUMMARY.md` — frontmatter only, for the 27 ids.
- `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md:261-283`,
  `44-02-PLAN.md:409`, `tests/test_run_service_store_gates.py:17` — B11 evidence to re-verify.

</canonical_refs>

<code_context>
## Existing Code Insights

### Established Patterns
- Hand edits to planning files are byte-level Python scripts run with `./.venv/Scripts/python.exe`,
  insert-only, with line endings measured before and after; the Edit tool normalizes mixed endings.
  `.planning/ROADMAP.md` is CRLF with 2 pre-existing bare CRs; most other planning files are LF.
- Tracking is written by hand: the guard hook denies `gsd-sdk` tracking verbs and any Bash command
  naming them, and `requirements.mark-complete` / `phase.complete` / `state.*` are not used.
- Tests read packet quotes and SUMMARY blobs at pinned commits (`tests/test_v6_closing_packet.py`
  `_blob_at`), so later edits to v6.0 SUMMARY files do not move those pins; still, the phase's verify
  step should run the v6 closing packet and gate tests and the three shard tests once.

### Integration Points
- `.planning/v6.1-DISPATCH-RULE.md` is cited by every later v6.1 dispatch prompt (phases 48-51).
- The Phase 47 disposition record feeds the Phase 51 review packet (B6, B12 and every owner listing).

</code_context>

<specifics>
## Specific Ideas

- The working tree carries the developer's uncommitted CLAUDE.md swap and
  `tests/demo3_run_request_draft.py` re-pin (` M`); never stage or commit either. Porcelain baseline
  is 268 paths.
- Roadmap criterion 4 uses `<phase-start commit>`; bind it to the commit that records this context
  (or the last commit before Phase 47 execution starts) in the plan.

</specifics>

<deferred>
## Deferred Ideas

- B6 and B12 — to the Phase 51 gate (D47-03).
- Every design fork in the scoping table — asked in phases 48-50 (start ruling Q9).

</deferred>

---

*Phase: 47-governance-records-debt-closed-by-record*
*Context gathered: 2026-11-04*
