# Phase 55: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling - Context

**Gathered:** 2026-11-18
**Status:** Ready for planning

<domain>
## Phase Boundary

KGATE-01, KCARRY-01, KROUTE-01, KGATE-02, KGATE-03 (ROADMAP Phase 55 SC1-SC5). An agent-prepared v6.2 review
packet built by new `tests/v62_*` modules that import the v6.1 primitives; FIG lines for the 14th seal code and exit
36 computed at a frozen commit F; a `**Carried to the packet:**` guard; the governed six-shard full suite run
serially at F with its failed ids compared to the nine-id v6.2 expected set (KXF-01); and a blocking
`checkpoint:human-verify` at which the developer, not an agent, rules each carried item. Until performed, the record
says it has not been performed.

Not in this phase: any live run, run preparation, push, merge, binding activation (CLAUDE.md § Scope); editing
CLAUDE.md (`git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` must exit 0); editing `tests/v61_closing_gate.py` (its
v6.1 packet carries 102 blob citations); `tests/v61_closing_packet.py` beyond the KWR-04 comment line already made.
</domain>

<decisions>
## Implementation Decisions

Asked through the orchestrator's own `AskUserQuestion` on 2026-11-18 in two calls (four questions, then one);
selections verbatim in `55-DISCUSSION-LOG.md`. Under start ruling Q8 only sub-forks were asked.

### T-50-98 (KROUTE-01 sub-fork, Q16)
- **D55-01:** "Add the fail-closed case (Recommended)".
  - One committed test case in the existing rule-(c) test file (shard-listed; no src change) asserting that a
    namespace call assigned under a `global`/`nonlocal` declaration on the store side is reported "bound more than
    once". T-50-98 itself is still put to the developer at the gate (its "accept" was an agent reading).

### Expected-set wiring (R53-01 form)
- **D55-02:** "--expected v62 option (Recommended)".
  - `scripts/suite_shard_tools.py` union-check and measure-record gain `--expected {v61,v62}`; V61 stays the default,
    so v6.1 records and the v6.1 packet are unaffected; the v6.2 gate passes `--expected v62`. A named scripts/
    change, pinned by tests, landed before F (the R53-01 hazard sites recorded in 53-XF-RECORD.md).

### Timeout risk at F
- **D55-03:** "Run as is, report (Recommended)".
  - No timeout change before F. If #10/#11 time out in the governed run, the failed set differs from the nine and
    is reported to the developer at the gate as measured -- never adjusted, never re-run to match.

### Keeping the machine awake
- **D55-04:** "Keep-awake helper (Recommended)".
  - The orchestrator runs a small keep-awake process outside the repository (Windows SetThreadExecutionState) only
    for the governed run's duration. It does not stop a lid-close or power-button sleep; Kernel-Power 506/507 events
    are still read per shard and any standby is reported with that shard's result.

### Gate shape
- **D55-05:** "One question per item (Recommended)".
  - Every carried item is its own gate question with fixed options, so a partial ruling closes exactly the items it
    names. The CR5129* findings stay one grouped question (start ruling Q16 "CR5129* grouped"); T-50-98 and
    NEXT/NEXT_NONE are single questions (Q16, Q19).

### EMS bracket (asked after research, 2026-11-18)
- **D55-06:** "Bracket with your ! records (Recommended)".
  - The developer runs the same EMS command as 53-EMS-RECORD.md with `!` immediately before the first shard and
    after the last shard of the governed run; both printed blocks are recorded verbatim. If they differ, the
    difference is its own gate item. EMS is left untouched during the run. No agent command contains the EMS path.

### Gate size (asked after plan-check round 1, 2026-11-18)
- **D55-07:** "40, one per item, as ruled (Recommended)".
  - D55-05 was asked with the orchestrator's estimate "likely 15-25 questions"; planned faithfully the gate is 40
    questions in 10 calls of four (13 findings/items + NEXT + NEXT_NONE + 27 carried planning picks). Every carried
    id stays its own question. The gate-shape picks (R55-01, R55-05, R55-07) are asked in call 1.

### Already ruled, carried here (not re-asked)
- Q4 (blocking gate at the end), Q11 "FIG lines in v6.2 packet (Recommended)", Q16 "Gate items (Recommended)",
  Q17 (KCARRY guard), Q19 extras (NEXT/NEXT_NONE again), R53-01 "Wire it in Phase 55 (Recommended)", R53-08 the
  nine ids, KXF-01's nine-id expected set = `V62_EXPECTED_FAILED_IDS`.
- The v6.2 dispatch rule (`.planning/v6.2-DISPATCH-RULE.md`): every plan lists its permitted paths.

### Carried items the packet must quote (each with source record and outcome) -- non-exhaustive, the planner
### re-derives the full list from every v6.2 record carrying `**Carried to the packet:**` and the phase SUMMARYs
- V50R3-01 (50-SC5-RECONFIRM-CHECK PROBLEMS 321 at HEAD) and W52-01 / R52-03 (Phase 52).
- EMS Records 1/2/3 all differ (53-EMS-RECORD.md; rulings "Disclose and continue", "Take Record 3 now
  (Recommended)", "Disclose, close Phase 53").
- #11 timeout headroom (560 s of 780 s in 53 shard-3 run 3).
- Phase 54 verification warnings W1/W2 (substitute lists for 49:48 / 49:59 narrower than their behaviour cells;
  stale scratch commands) and W4 (54-VALIDATION.md nyquist_compliant false); the seven Phase 54 residuals already
  ruled (fe62f369bf) are quoted with their outcome, not re-asked.
- R52-*, R53-*, R54-* picks marked `**Carried to the packet:** yes`.
- CR5129* (41, grouped), T-50-98 (singly), NEXT/NEXT_NONE (v6.0 gate).

### Claude's Discretion
- Module split of `tests/v62_*`, the packet layout, the freeze point F (after the last tests/scripts change), plan
  split and wave order.
</decisions>

<specifics>
## Specific Ideas

- v6.1's Phase 51 closing gate is the template (`tests/v61_closing_packet.py`, `tests/v61_closing_gate.py`,
  51-* records, SUITE-SHARD-PROCEDURE.md). Rehearse the gate tests over an answered record in memory before asking
  (memory: Phase 39 had 19 of 40 gate tests fail once answered).
- Record checks must handle CRLF source files (`.planning/ROADMAP.md` is CRLF; Phase 54's 54-08 gap).
- The full suite is about 6 serial shards of 50-60 min; run only in the background, one shard at a time, judged by
  pytest's own final line; DEMO-0 provenance tests read the live EMS HEAD (#12, #13 are among the nine).
</specifics>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

- `.planning/ROADMAP.md` -- `### Phase 55:` goal and SC1-SC5
- `.planning/REQUIREMENTS.md` -- KGATE-01, KCARRY-01, KROUTE-01, KGATE-02, KGATE-03
- `.planning/v6.2-MILESTONE-START-RULINGS.md` -- Q4, Q8, Q11, Q16, Q17, Q19
- `.planning/v6.2-DISPATCH-RULE.md`
- `.planning/phases/52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line/52-RULINGS-PLAN.md`, `52-VERIFICATION.md`, (W52-01); `.planning/phases/50-test-governance-expected-failures-nyquist/50-VERIFICATION-R3.md` (V50R3-01)
- `.planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-RECORD.md` (nine-id set, R53-01 hazard sites), `53-EMS-RECORD.md`, `53-SHARD3-MEASURE.md`, `53-RULINGS-PLAN.md`, `53-VERIFICATION.md`
- `.planning/phases/54-nyquist-validation-of-phases-48-51/54-VERIFICATION.md` (W1-W4), `54-RULINGS-PLAN.md`, `54-CHECKPOINT-NYQ.md`
- `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/` -- the v6.1 gate records (template), R51-114..209 (CR5129*)
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-13-PLAN.md` / `50-13-SUMMARY.md` (T-50-98)
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `tests/suite_shards.json`, `scripts/suite_shard_tools.py`
- `tests/v61_closing_packet.py`, `tests/v61_closing_gate.py` (imported, never edited)
- `CLAUDE.md`
</canonical_refs>

<code_context>
## Existing Code Insights

- `scripts/suite_shard_tools.py` holds `V61_EXPECTED_FAILED_IDS` and `V62_EXPECTED_FAILED_IDS`; union-check and
  measure-record compare against V61 (53-XF-RECORD.md hazard sites).
- New test modules must be listed in `tests/suite_shards.json`; adding one trips partition/floor tests unless the
  manifest is re-recorded (`measure-record --write-manifest`), and a new `run_service_*` module trips four
  crash-matrix name lists -- name new modules `tests/v62_*` / `tests/test_v62_*`.
</code_context>

<deferred>
## Deferred Ideas

None raised.
</deferred>

---

*Phase: 55-closing-gate-review-packet-governed-suite-blocking-ruling*
*Context gathered: 2026-11-18*
