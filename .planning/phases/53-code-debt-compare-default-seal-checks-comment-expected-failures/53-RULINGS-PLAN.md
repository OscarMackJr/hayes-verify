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
