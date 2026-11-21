# Phase 59 -- execution rulings (2026-11-21)

## What this record is

After the six Phase 59 plans ran, the code review `59-REVIEW.md` (committed alone at 0f69800767) reported 0 Critical, 9
Warning (WR59-01..09) and 10 Info (IN59-01..10). Before asking, the orchestrator reproduced WR59-02, WR59-03 and WR59-06
with the reviewer's in-memory probe, `scratchpad/rev59/probe_dispatch.py`:

- **WR59-02:** a seventh permission line is ignored (`P1 seventh line: []`).
- **WR59-03:** a `docs/ems_v2/../../src/...` path passes D4 (`P2 dot-dot path ... D4: []`).
- **WR59-06:** with sub-rules removed from D2, D4, D5 and D7, the self-test still prints `SELF-TEST 18/18`.

**Relay path.** The question was asked through the orchestrator's own `AskUserQuestion` in the main session on
2026-11-21, alone, `multiSelect` false. No subagent sat between the question and its answer. The option marked
"(Recommended)" was the orchestrator's recommendation. This file records it verbatim and is committed alone.

---

## R59E-01 -- The review findings

**Question as asked:** R59E-01: the Phase 59 code review (59-REVIEW.md, 0f69800767) found 0 Critical, 9 Warning and 10 Info. Nothing passes wrongly on today's committed state; these are gaps in what the checks would catch later. Warnings WR59-01..05 and 08..09 are fail-open paths. The worst, WR59-03: a plan listing `docs/ems_v2/../../src/...` passes D4, which I reproduced. WR59-06 and 07 are self-tests that prove less than they claim: the dispatch self-test still reads 18/18 with parts of D2, D4, D5 and D7 removed, which I also reproduced. Phases 60 and 61 rely on these checks. How should the findings be handled?

**Options offered, in order:**

- `Gap-close all 9 warnings (Recommended)` -- "A gap plan, 59-07, fixes WR59-01..09 additively in the three .py.txt checks and the two test files, using the same in-memory legs. It adds sub-rule mutants so that each sub-check is shown to matter. Then one re-review, to a new file 59-REVIEW-R2.md. The Info items stay as information."
- `Fail-open only, no re-review` -- "Fix WR59-01..05, 08 and 09 in 59-07. Carry the self-test strength gaps (WR59-06/07) and every Info item as known debt. No second review."
- `Carry everything` -- "Close Phase 59 as is. All 19 findings go to the milestone audit as known gaps."

**Option selected (verbatim):** "Gap-close all 9 warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope as read by the orchestrator, stated so it can be corrected

- **The gap plan.** 59-07 has `gap_closure: true` and fixes WR59-01..09 additively. It edits only:
  - the three committed checks (`59-DISPATCH-CHECK.py.txt`, `59-COPY-PRECHECK.py.txt`, `59-EREG-COMPARE.py.txt`);
  - the two v6.4 tests (`tests/test_ems_v2_verify_record.py`, `tests/test_ems_v2_pin_copy.py`).

  Both test paths are Q9 paths. No manifest row changes, because no new test file is added.
- **What the fixes add.** Sub-rule mutants are added so each sub-check is shown to matter. They stay in memory, armed
  then disarmed then restored.
- **After the fixes.** There is one re-review, written to a new file `59-REVIEW-R2.md` with a distinct ID prefix, so
  59-REVIEW.md is never overwritten. IN59-01..10 stay as information unless a fix touches them.
- **What does not change.** No existing assertion that a finding does not name is changed. Any forced change to one goes
  to the developer.
