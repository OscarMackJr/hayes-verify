# Phase 79 run-time rulings

The planning rulings R79-01, R79-01a and R79-02 are recorded in
`.planning/phases/79-baseline-suite-shard-measurement/79-PLANNING-RULINGS.md` and are not repeated here. This file
holds the rulings asked while Phase 79 was being executed. The baseline run itself (79-02) triggered no STOP; the
ruling below was asked at the 79-03 Task 2 STOP `FAILED_SET_UNMATCHED 4`, after the last shard of the only pass had
ended (LASTEND pass-1 1796845664).

## R79-03 -- 79-03 Task 2 STOP: FAILED_SET_UNMATCHED 4 (manifest write route)

**Question as asked:** Phase 79, plan 79-03 STOP (FAILED_SET_UNMATCHED 4). The baseline run's failed set has 15 ids. 11 match the pre-registration. 4 do not, so under ruling R79-01 the in-memory rebind and the measure-record manifest write did not run. The 4 (measured by me from the shard outputs): (a) two test_demo1a_profile_boundaries pins, R66-C07/C08, registered as expected PASSED, now fail on the extra src modules demo5_read_model.py / demo5_semantics.py and a count of 67 vs 62; (b) two test_run_service_retained_gates tests, registered nowhere, now fail on demo5_labels.py. All three modules were added in Phase 76 (2026-12-07). These look like module-set pins that went stale in v7.0, but whether they are defects is Phase 80's call, not mine. They are already committed as baseline findings for Phase 80 in 79-BASELINE-FINDINGS.md (e484fc88c1). All six shard seconds are under 3600 s. How should the manifest seconds (CLBASE-02 / SC4) be written?

**Options offered, in order:**
- `Bind all 15, write (Recommended)` -- "Rebind V62 in memory to the run's full 15-id failed set, including the 4 findings, and run measure-record --write-manifest; Task 3 then runs as planned. The 4 stay open as baseline findings for Phase 80 and nothing about them is ruled. Recorded as R79-03."
- `Hold until Phase 80` -- "Leave tests/suite_shards.json unwritten. CLBASE-02's seconds half and SC4 stay open, so Phase 79 cannot close until Phase 80 rules on the 4 and 79-03 Tasks 2-3 resume."
- `Write by script (72-10)` -- "A one-off script writes only the six seconds fields, bypassing measure-record and its failed-set gate. The 4 stay as Phase 80 findings. Task 3's partition and six-measurement tests still run."

**Selection (verbatim):** "Bind all 15, write (Recommended)"

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

**Scope (only what the question named):** the in-memory rebind of V62_EXPECTED_FAILED_IDS for the measure-record call
may use the full 15-id failed set of pass 1 although `79-03-failedset.py` printed `FAILED_SET_UNMATCHED 4`. Nothing
about the 4 FINDING nodes is ruled; they remain open baseline findings for the Phase 80 sitting. Every other 79-03
STOP rule stands.
