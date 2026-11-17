# Phase 53: Code Debt -- Compare Default, Seal Checks, Comment & Expected Failures - Context

**Gathered:** 2026-11-17
**Status:** Ready for planning

<domain>
## Phase Boundary

The code phase of v6.2 DEMO-4 Debt Closure (KWR-01, KWR-02, KWR-04, KXF-01). WR1, WR2 and WR4 are fixed as
ruled at the milestone start, and each of the 13 `V61_EXPECTED_FAILED_IDS` is fixed or re-ruled as below;
the resulting expected failed set is what Phase 55's governed suite is compared against (KGATE-02).
Fixture-only (start ruling Q2): no run, no run request, nothing appended to CLAUDE.md. Each plan names its
permitted src/, schemas/, tests/ and scripts/ paths (`.planning/v6.2-DISPATCH-RULE.md`, Q6); a ruled option
pre-authorizes only the codes, counts and assertions it names, anything else is a developer stop (Q7).

- **KWR-01** (Q9 "Default to V61 ids (Recommended)"): `compare` in `scripts/suite_shard_tools.py` defaults
  `expected_failed` to `V61_EXPECTED_FAILED_IDS`; `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id`
  is kept, adjusted only as that option names; the removed-tests check passes. Note: the constant is defined
  at :270 and `compare` at :183, so the constant must be bound before `compare` is defined.
- **KWR-02** (Q10 "Keep both, prove each (Recommended)"; D53-06): both seal checks stay; two in-memory tests
  each disarm one check and show the other still refuses.
- **KWR-04** (Q12 "Line-neutral comment fix (Recommended)"): `tests/v61_closing_packet.py:690` comment
  corrected in place, same line count, nothing else in that file changes.
- **KXF-01** (Q19 "The 13 expected ids"; D53-01..05): see decisions. Result: 4 ids fixed (#8, #9, #10,
  #11), 9 ids kept and re-ruled (#1-#7, #12, #13).
</domain>

<decisions>
## Implementation Decisions

Asked under start ruling Q8 (sub-forks only) through the orchestrator's own AskUserQuestion in the main
session on 2026-11-17, in two calls (four, then two questions). Verbatim questions and options are in
`53-DISCUSSION-LOG.md`. Clusters and causes are from `.planning/phases/50-test-governance-expected-failures-nyquist/50-XF-DIAGNOSIS.md`
§ Clusters (an agent reading there, now ruled per cluster here).

### The 13 expected failures (KXF-01)
- **D53-01 (C1, #1-#3, DEMO-1A certification -- `evidence/` exists):** "Keep, re-ruled (Recommended)". No
  change; the three stay in the expected failed set, re-ruled for v6.2 with the cause recorded.
- **D53-02 (C2, #4-#7, DEMO-1A read-only proof / reconciliation -- empty origin/main reflog):** "Keep,
  re-ruled (Recommended)". No change; no reflog fabrication.
- **D53-03 (C3, #8, #9, fence-mask):** "Fix the mask test (Recommended)". Authorizes changing the mask/check in
  `tests/test_governance_coverage_phase_fourteen_checkpoint.py` so the fenced headings at
  `14-14-SUMMARY.md:118` and `:124` are handled, with a RED/GREEN proof that a real hidden heading is still
  caught; `14-14-SUMMARY.md` stays byte-unchanged. #9 (the mutation harness) is expected to pass once #8 does;
  the expected set loses #8 and #9 (count change authorized).
- **D53-04 (C4, #10, #11, DEMO-0 terminal determinism -- 180 s timeout):** "Raise the timeout
  (Recommended)". Authorizes changing only the timeout constant at `tests/test_demo0_terminal_determinism.py:33`
  to a value measured in the phase (about 1.5x the measured build; Phase 50 measured 333.37 s), with the
  holding shard's runtime re-measured; the expected set loses #10 and #11 (count change authorized).
- **D53-05 (C5, #12, #13, DEMO-0 summary vs live EMS identity):** "Keep, re-ruled (Recommended)". No change.

**Resulting expected failed set (for KGATE-02):** the 9 ids #1-#7, #12, #13. How that set is carried in code
(a new constant beside `V61_EXPECTED_FAILED_IDS`, which stays as the historical v6.1 record, versus a
parameter) is the planner's call within D53-03/D53-04's authorized count change; `V61_EXPECTED_FAILED_IDS`
itself and the historical 13 are not edited, and KWR-01's default stays `V61_EXPECTED_FAILED_IDS` exactly
as Q9 named. A count pin that reads 13 elsewhere is changed only where it measures the v6.2 expected set.

### Seal checks (KWR-02)
- **D53-06:** "Tests only first (Recommended)". Prove both checks with in-memory monkeypatching in `tests/`
  and no `src/` change; if that proves impossible, STOP and ask the developer before any `src/` edit.

### Already ruled, carried here (not re-asked)
- Q9 (KWR-01), Q10 (KWR-02), Q12 (KWR-04), Q19 (the 13 ids in scope), Q6/Q7 (path lists, code stops).

### Claude's Discretion
- Plan count and order (tests run one process at a time; background any run over a minute).
- How the new expected set is represented in code and which tests pin it (within D53-03/D53-04).
- The new timeout value, from a measurement taken in the phase.
</decisions>

<specifics>
## Specific Ideas

- New tests must be listed in `tests/suite_shards.json` and the shard partition test must pass (ROADMAP
  SC5). Adding tests changes the collected count; re-register it.
- The crash-matrix call-site and module-name lists pin `run_service_*` names; with D53-06 no src name is
  added. Grep the name lists before planning (R45-04).
- `tests/v61_closing_gate.py` must stay byte-unchanged (102 blob citations in the committed v6.1 packet);
  `tests/v61_closing_packet.py` changes only by the KWR-04 comment line.
- V50R3-01 and W52-01 (checks judged at HEAD after later changes) are carried to Phase 55, not fixed here.
  This phase's own checks should be designed so planned later commits (tracking) do not turn them red.
</specifics>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

- `.planning/v6.2-MILESTONE-START-RULINGS.md` -- Q6, Q7, Q8, Q9, Q10, Q12, Q19 (verbatim rulings)
- `.planning/v6.2-DISPATCH-RULE.md` -- permitted-path and code-stop rule for every v6.2 plan
- `.planning/REQUIREMENTS.md` -- KWR-01, KWR-02, KWR-04, KXF-01; `.planning/ROADMAP.md` § Phase 53
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-XF-DIAGNOSIS.md` -- the 13 ids, causes, clusters, fix paths
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-XF-KEPT-RECORD.md` and `50-CHECKPOINT-XF.md` -- the v6.1 keep ruling being superseded for #8-#11
- `.planning/v6.1-MILESTONE-AUDIT.md` Part B -- WR1 (`scripts/suite_shard_tools.py:183`), WR2 (`src/hayes_verify/run_service_entry.py:1031-1034`, `tests/test_run_service_resume.py:1347-1360`), WR4
- `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md:237` -- T-44-42's mitigation (keep valid under WR2)
- `tests/test_suite_shard_completeness.py:722-734` -- the removed-tests check (KWR-01)
- `.planning/phases/52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line/52-RULINGS-PLAN.md` -- R52-03 (do not let tracking commits redden phase checks)
</canonical_refs>

<code_context>
## Existing Code Insights

- `scripts/suite_shard_tools.py`: `compare` :183, `V61_EXPECTED_FAILED_IDS` :270, `KNOWN_FAILED_IDS` (9-id Phase 33 list).
- `src/hayes_verify/run_service_entry.py` `_sealed_consistent` :1031-1034; `src/hayes_verify/run_service_terminal.py` TERMINAL_PACKAGE_CONTENT_MISMATCH :213, :228, :640.
- `tests/test_demo0_terminal_determinism.py:33` timeout; `tests/test_governance_coverage_phase_fourteen_checkpoint.py` mask.
- Governed suite: six serial shards (`tests/suite_shards.json`), ~2 h; one pytest process at a time.
</code_context>

<deferred>
## Deferred Ideas

- Fixing #1-#7, #12, #13 (kept and re-ruled; their repair paths need `evidence/`, a fabricated reflog,
  re-certification, the EMS tree or `generated/`).
</deferred>

---

*Phase: 53-code-debt-compare-default-seal-checks-comment-expected-failures*
*Context gathered: 2026-11-17*
