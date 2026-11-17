# Phase 53 -- planning rulings

## What this record is

Three questions raised by the Phase 53 research (`53-RESEARCH.md`) that no earlier ruling names (start ruling
Q7: a ruled option pre-authorizes only the codes, counts and assertions it names; anything else is a developer
stop). They were asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-17, in
one call, `multiSelect` false; no subagent sat between any question and its answer. An option marked
"(Recommended)" was the orchestrator's recommendation. One further entry (R53-04) is an orchestrator pick.

## R53-01 -- Gate wiring

**Question as asked:** Phase 53 cuts the expected failed set from 13 to 9 (D53-03, D53-04) and will add a V62_EXPECTED_FAILED_IDS constant beside the untouched V61 one. But scripts/suite_shard_tools.py's union-check and measure-record always compare against V61 (default :457, call :700, hard-coded set :595, prior-record check :894-896): once #8-#11 pass, union-check reports them 'absent' and exits 1, and measure-record refuses (:785-787). Wiring the v6.2 set in is a scripts/ change no ruling names (Q7). What is authorized?

**Options offered, in order:**

- `Wire it in Phase 55 (Recommended)` -- "Phase 53 adds only the V62 constant and its pin test and records the hazard; Phase 55 plans the union-check/measure-record selection of the expected set (e.g. a --expected v62 option, V61 default kept) as a named, ruled change before freeze F."
- `Wire it in Phase 53` -- "Authorizes, in Phase 53, adding an explicit expected-set selection to union-check and measure-record (V61 stays the default) with its tests; nothing else in the tool changes."

**Option selected (verbatim):** "Wire it in Phase 55 (Recommended)"

**Free-text notes (verbatim):** none

## R53-02 -- WR1 test

**Question as asked:** KWR-01 (Q9 'Default to V61 ids') names the new default of compare() but no new assertion. CLAUDE.md's threat-model rule wants a named executable check for it. Is a new test asserting the default authorized?

**Options offered, in order:**

- `Add one test (Recommended)` -- "Authorizes one new test asserting compare's expected_failed default is V61_EXPECTED_FAILED_IDS by identity (registered in tests/suite_shards.json); no other assertion changes."
- `Inspection only` -- "No new test; the mitigation names an inspection command (an AST/grep one-liner in the plan's verify) instead."

**Option selected (verbatim):** "Add one test (Recommended)"

**Free-text notes (verbatim):** none

## R53-03 -- Line 725

**Question as asked:** Research found a second stale comment: tests/v61_closing_packet.py:725 also says 'HTST-04 is open'. Q12 named only line 690. What about line 725?

**Options offered, in order:**

- `Fix it too, line-neutral (Recommended)` -- "Same treatment as 690: rewrite that one comment line in place, same line count, nothing else in the file changes."
- `Record as residual` -- "Leave it; record it as a known stale comment carried to the Phase 55 packet."

**Option selected (verbatim):** "Fix it too, line-neutral (Recommended)"

**Free-text notes (verbatim):** none

**Provenance (R53-01..03):** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-17; not relayed through any subagent.

## R53-04 -- Research first (orchestrator pick)

Under the developer's "keep going unattended", the orchestrator selected "Research first" for Phase 53 at the
plan-phase research decision (a code phase touching pinned surfaces), instead of asking. An agent pick, not a
developer selection.

**Carried to the packet:** R53-01, R53-04

Plan-check revision picks R53-05..R53-07, made by the orchestrator during the Phase 53 plan-check revisions
(2026-11-17) under the developer's "keep going unattended"; agent picks, not developer selections, recorded
so they can be reviewed and reversed.

## R53-05 -- one new name (orchestrator pick)

- **R53-05 -- one new name.** R53-01's selected option says "Phase 53 adds only the V62 constant"; the plans
  add exactly one name, `V62_EXPECTED_FAILED_IDS = V61_EXPECTED_FAILED_IDS[:7] + V61_EXPECTED_FAILED_IDS[11:]`
  (the nine kept ids #1-#7, #12, #13), with no second `V62_FIXED_IDS` name.

## R53-06 -- EMS Record 1 moved (orchestrator pick)

- **R53-06 -- EMS Record 1 moved.** Record 1 is taken immediately before 53-06 (the first plan that reads the
  EMS identity), not at the phase start, to narrow the window in which another local session can move the
  EMS tree (in v6.1 the two records differed). Wave order: 53-02, 53-03, 53-04, 53-05, 53-01, 53-06, 53-07,
  53-08.

## R53-07 -- a differing EMS bracket is a developer stop (orchestrator pick)

- **R53-07 -- a differing EMS bracket is a developer stop.** If Record 2 does not equal Record 1, the
  orchestrator quotes both blocks to the developer and asks through its own AskUserQuestion; the verbatim
  ruling is appended to `53-EMS-RECORD.md` and committed alone before 53-08 runs; 53-08 states that SC4's
  "recorded equal" was not met and is settled by that ruling.

**Carried to the packet:** R53-05, R53-06, R53-07

## R53-08 -- the v6.2 expected failed set (developer ruling)

**Question as asked:** Confirm the v6.2 expected failed set (what Phase 55's governed suite is compared against under KGATE-02)? It follows from your D53-01..05 answers: kept and re-ruled #1 test_demo1a_certification_gate_record::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest, #2 test_demo1a_certification_replay::test_each_golden_replays_through_the_entry_point_and_reproduces, #3 test_demo1a_certification_replay::test_main_exits_non_zero_under_a_shadowed_hayes_verify, #4-#6 three test_demo1a_readonly_proof tests (reflog/layers/no-reflog-identity), #7 test_demo1a_reconciliation::test_the_committed_record_equals_a_fresh_build, #12-#13 the two test_demo0_summary provenance tests. Fixed in Phase 53: #8, #9 (fence mask) and #10, #11 (timeout). Phase 53 adds it as V62_EXPECTED_FAILED_IDS = the nine above; V61's thirteen stay unchanged.

**Options offered, in order:**

- `Confirm the nine` -- "Record this as the developer's verbatim ruling of the v6.2 expected set (KXF-01 / SC4 / KGATE-02)."
- `Adjust the set` -- "Say under Other which id to add or drop; the plans are revised before execution."

**Option selected (verbatim):** "Confirm the nine"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-17; not relayed through any subagent.
