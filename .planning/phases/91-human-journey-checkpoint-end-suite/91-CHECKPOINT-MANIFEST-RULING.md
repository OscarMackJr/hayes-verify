# Phase 91 manifest-count ruling

The orchestrator asked this question on 2026-12-18, in the main session, through its own AskUserQuestion call
(multiSelect false), after the 91-05 executor stopped in Task 2 before FROZEN1 (BUILD_NOT_OK, nothing committed, HEAD
4ad6696bdd). The orchestrator first checked the executor's diagnosis against the repository itself:
- the manifest's shard 6 holds `tests/test_demo5_read_model.py` with `collected` 1984;
- `unsharded_collected` reads 10388;
- neither 40a64434e8 nor d4b9f6d188 touches `tests/suite_shards.json`.
No subagent asked, relayed or answered the question. The question and the option labels and descriptions below are
copied verbatim as asked, and the selection verbatim as the tool returned it. The ruling covers only the two count
fields it names in `tests/suite_shards.json` and the re-run of 91-05 Tasks 2-3 that follows. It changes no seconds and no other
STOP rule.

## R91-P02 -- shard-6 manifest undercount (header "Manifest")

**Question as asked:** R91-P02 (91-05 STOP before FROZEN1, nothing committed): the freeze-candidate collect gives 10408 tests, but tests/suite_shards.json says unsharded_collected 10388. The plan requires WHOLE == UNSHARDED, so the builder printed BUILD_NOT_OK. Shards 1-5 match exactly. Shard 6 collects 2004 against the manifest's 1984 (+20). The two Phase 87 test commits (40a64434e8, d4b9f6d188) added 20 nodes to tests/test_demo5_read_model.py without bumping the manifest, and every v8.0 bump since (88-01 to 91-08) carried the shortfall forward. The partition test only checks that the shards sum to unsharded_collected, so nothing caught it. Every other build check passed (BASELINE 10117, GONE 0, reasons, reds and keys OK; dry run PROBLEMS 0 with both negative controls firing). How should 91-05 proceed? (I lean towards the first option: the manifest is simply wrong by measurement, the count gate exists to catch this, and 91-06 compares each shard's counted output with the record. Seconds stay unchanged, and D91-16 is unaffected because it covers only console src. Neither option is marked recommended, because this STOP was not foreseen.)

**Options offered, in order:**
- "Correct the manifest counts first" -- "A fresh executor edits tests/suite_shards.json only: shard-6 collected 1984 -> 2004 and unsharded_collected 10388 -> 10408, seconds unchanged. It confirms with the partition and shard-tools test files and commits the edit alone, disclosed with a CR91-style ID. It then re-runs 91-05 Step 0, the collect, the build (expecting WHOLE = UNSHARDED = 10408, NEW 291) and Tasks 2-3 to FROZEN1 and PRECHECK_OK. It also records that the planner's figures were 20 low."
- "Freeze with the manifest as is" -- "Set aside the WHOLE == UNSHARDED rule for this freeze only. The builder's count expectation is changed to accept the measured 10408 against the manifest's 10388, the 20-node gap is disclosed in the record and SUMMARY, and the manifest is left wrong until the v8.0 close. Cost: an expected value is adjusted to fit, which the plan says never to do. Shard 6 would also read 2004 against the manifest's 1984 in 91-06."

**Selection (verbatim):** "Correct the manifest counts first"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
