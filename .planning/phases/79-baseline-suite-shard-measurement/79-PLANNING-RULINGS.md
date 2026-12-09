# Phase 79 planning rulings (2026-12-09)

The orchestrator asked these two questions in the main session through its own `AskUserQuestion`, in one call,
`multiSelect` false. They were asked after plan-checker round 1 and before any plan was committed. "(Recommended)"
marks the orchestrator's recommendation.

**Measured by the orchestrator before asking:**
- `scripts/suite_shard_tools.py:58` defines `V61_EXPECTED_FAILED_IDS`, and `:118` defines `V62_EXPECTED_FAILED_IDS`.
  The measure-record paths (`:709`, `:798`, `:802`) refuse unless the failed set equals one of them.
- `tests/suite_shards.json:3` reads `"measured": true`.

## R79-01 -- Manifest write route (header "Write route")

**Question as asked:** Phase 79, manifest write route. CLBASE-02 says to write the measured seconds into tests/suite_shards.json with scripts/suite_shard_tools.py measure-record. That tool refuses unless the run's failed set exactly equals one of two hard-coded sets: V61 (13 ids) or V62 (11 ids, suite_shard_tools.py:58/118). I confirmed this in the code. Neither set holds R66-C01 or R71-E1, so the expected baseline red profile will always be refused, and Phase 79 may not edit scripts/. How should the seconds be written?

**Options offered, in order:**
- `Rebind in memory (Recommended)` -- "Run measure-record with V62_EXPECTED_FAILED_IDS replaced in memory (main.__globals__) by the run's failed set. The 79-03 checker first checks that set against the pre-registration. No file in scripts/ changes."
- `Write by script (72-10 way)` -- "A one-off script writes only the seconds fields, as 72-10 did. measure-record is not used."
- `Carry to Phase 82` -- "Leave the manifest unwritten; ROADMAP SC4 and half of CLBASE-02 stay open until a later phase fixes the tool."

**Option selected (verbatim):** "Rebind in memory (Recommended)"

**Free-text notes (verbatim):** none

## R79-02 -- Freeze flag (header "Freeze flag")

**Question as asked:** Phase 79, freeze flag: the shard procedure's Freeze bullet expects the frozen manifest to read "measured": false. tests/suite_shards.json reads true at HEAD, which is how 72-10 also ran. CLBASE-01 forbids any tests/ edit before the freeze, so it can't be flipped first. How should this be treated?

**Options offered, in order:**
- `Accept, record it (Recommended)` -- "Freeze with measured: true as 72-10 did. Record this ruling in 79-RULINGS.md and the pre-registration; measure-record sets it after the run."
- `Stop and redesign` -- "Don't run the baseline until the procedure and CLBASE-01 are reconciled."

**Option selected (verbatim):** "Accept, record it (Recommended)"

**Free-text notes (verbatim):** none

**Effect (only what R79-01 and R79-02 named):**
- 79-03 runs `measure-record` with `V62_EXPECTED_FAILED_IDS` rebound in memory to the run's failed set, after the
  79-03 checker has matched that set against the pre-registration.
- The route question in 79-03 Task 2 is no longer a checkpoint.
- The freeze runs at `"measured": true`, and the pre-registration cites R79-02.

## R79-01a -- R79-01 re-asked after a misstatement (header "R79-01 again")

Plan-checker round 2 found that the R79-01 question misstated V62's size. The orchestrator measured it
(`runpy.run_path('scripts/suite_shard_tools.py')`): V61 has 13 ids and V62 has 9. The 9 are seven demo1a
certification, readonly and reconciliation ids plus two `test_demo0_summary.py` provenance ids. V62 holds neither
DEMO0-TIMEOUT id, nor R66-C01, nor R71-E1. The orchestrator asked again, in one `AskUserQuestion` call,
`multiSelect` false.

**Question as asked:** Correction to R79-01: my question said V62 has "11 ids". I measured it now: V62 has 9 ids (7 demo1a certification/readonly/reconciliation ids plus 2 demo0_summary provenance ids). It holds neither DEMO0-TIMEOUT id, nor R66-C01, nor R71-E1. The point the ruling rested on still holds: measure-record always refuses the expected baseline red profile. Does your R79-01 ruling (rebind V62 in memory to the run's failed set, after the 79-03 checker matches it against the pre-registration) stand?

**Options offered, in order:**
- `Stands as ruled (Recommended)` -- "Keep the in-memory rebind; the correction is recorded next to R79-01, and the plan's prediction text is corrected to 9 ids before the freeze."
- `Write by script (72-10 way)` -- "Switch to a one-off script that writes only the seconds fields."
- `Carry to Phase 82` -- "Leave the manifest unwritten; SC4 stays open."

**Option selected (verbatim):** "Stands as ruled (Recommended)"

**Free-text notes (verbatim):** none
