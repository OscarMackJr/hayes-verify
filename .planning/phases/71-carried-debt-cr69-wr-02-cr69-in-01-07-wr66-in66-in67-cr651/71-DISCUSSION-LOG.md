# Phase 71: Carried Debt -- CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651 - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-12-04
**Phase:** 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
**Areas discussed:** Where CR70 debt goes, v6.7 gate-record tests, Ruling-needed items, Phase 70 agent picks

All questions were asked through the orchestrator's own AskUserQuestion in the main session. Every selection was
the option marked "(Recommended)", and no free-text notes were given.

---

## Area selection

**Question:** "Phase 71 (Carried Debt: CR69-WR-02, CR69-IN-01..07, and 28 older items) is about to be discussed.
Phase 70's code review also left new debt that ROADMAP does not place anywhere: CR70-WR-01..04 and
CR70-IN-01..07. Which areas do you want to discuss for Phase 71?" (multiSelect)

**Selected:** "Where CR70 debt goes", "v6.7 gate-record tests", "Ruling-needed items", "Phase 70 agent picks"

---

## Where CR70 debt goes

**D71-01.** "Where should the Phase 70 review debt (CR70-WR-01..04, CR70-IN-01..07) be fixed? ROADMAP Phase 71
currently names only the CR69/WR66/IN66/IN67/CR651 debt."

| Option | Description | Selected |
|--------|-------------|----------|
| Fold all into Ph 71 (Recommended) | Phase 71 is the debt phase and the files are fresh. Adds the 11 CR70 items to RDEBT (new id, e.g. RDEBT-04) and to Phase 71's goal and SC, recorded by ruling. WR-01 and WR-03 are closed before Ph 72/73 depend on them. | ✓ |
| Split by consumer | WR-01/02 go with RPKG-01 (Ph 72, which amends the package), WR-03 with RAMD-01 (Ph 73's append test), and WR-04 plus IN-01..07 into Ph 71. Each fix lands next to the work that uses it, but three phases take on new scope. | |
| Carry to a later milestone | Leave all CR70 items open through v6.7. Not advisable: WR-01 and WR-03 bear directly on the one live run. | |

**D71-02.** "How should CR70-WR-01 be closed? Today the retained-set/store-root pair check runs only over the
package template's sample paths; nothing checks the paths the developer actually types, while RUN_PACKAGE.md says
the pair 'is checked'."

| Option | Description | Selected |
|--------|-------------|----------|
| Refusal in run service (Recommended) | run_service_entry already receives store_root and retained_set. It refuses at start when the two overlap (with D70-06 normalisation and the WR-02 spellings fixed), backed by a named fixture test and a load-bearing leg. The RUN_PACKAGE.md text then names that refusal. Edits an existing src module, with no new run_service_* module (the crash matrix pins module names). | ✓ |
| Docs fix only | Reword RUN_PACKAGE.md so it claims only that the template is checked, and add a manual 'check your paths are disjoint' step to the walkthrough. No code change, but the real paths stay unenforced. | |
| Separate preflight check | A small local script or test the developer runs on the two filled commands before the run. It enforces the real values but adds one more manual step to the run walkthrough. | |

**D71-03.** "How should CR70-WR-03 be closed? Since the re-pin, nothing pins the full size of HEAD:CLAUDE.md; only
its first 8091 bytes are pinned, so text appended before Phase 73 would go undetected."

| Option | Description | Selected |
|--------|-------------|----------|
| Pin the whole file until Ph 73 (Recommended) | A test asserts that HEAD:CLAUDE.md is exactly 8091 B with sha256 0555b210… until RAMD-01. Phase 73's append test then replaces it, as prefix + exact ruled suffix, in the same plan that appends. Any unruled append is red in between. | ✓ |
| Pin the prefix only, as now | Accept the window. R70-02 ruled the prefix pin, and Phase 73 adds the suffix check. | |

---

## v6.7 gate-record tests

**D71-04.** "RDEBT-01 asks that the v6.7 gate records (RGATE-01 owner approval, RGATE-02 amendment adoption,
RGATE-03 go/no-go) get the same non-vacuous treatment as the v6.6 ones. Those records won't exist until Phase 73.
How should their Phase 71 tests behave?"

| Option | Description | Selected |
|--------|-------------|----------|
| Rehearse in memory, bind in Ph 73 (Recommended) | Phase 71 writes the record-checking helpers: presence, verbatim selection, and the order rules (go/no-go 'Go' requires an approving owner record and an adopted amendment). It rehearses them over answered record forms built in memory, including the refusal cases. Phase 73 adds the binding to the real committed files in the plan that records each gate. This follows the Ph 39 lesson: tests that passed while unruled went red once answered. | ✓ |
| Pin names now, absent = not performed | Fix the three record paths now. Tests treat an absent file as 'not performed' until Phase 73 flips them to required. This is the same vacuous-when-absent shape CR69-WR-02 criticised, so it needs a second edit later anyway. | |
| Defer RGATE part to Ph 73 | Phase 71 fixes only the v6.6 records (CR69-WR-02 proper). The RGATE treatment moves to Phase 73. This narrows RDEBT-01 and needs a REQUIREMENTS edit by ruling. | |

**D71-05.** "For the v6.6 records (69-CHECKPOINT-OWNER.md and 69-CHECKPOINT-GONOGO.md, both ruled and committed),
how should presence be pinned?"

| Option | Description | Selected |
|--------|-------------|----------|
| Bytes at the ruling commits (Recommended) | Assert the working bytes equal the blob at bc00f8ef1a (owner) and 24dbfe1c27 (go/no-go), as the review suggests. Add the order rule 'Go' requires 'Approve the run package', made load-bearing with the in-memory pair the file already builds. Missing-record legs are run in memory; the pinned records are never deleted. | ✓ |
| sha256 constants | Pin each record's sha256 as a literal in the test. Same strength, but a constant to maintain rather than a reference to the ruling commit. | |

---

## Ruling-needed items

**D71-06.** "RDEBT-03 says an item whose fix would leave the seam or change a byte-pinned file goes to you one item
at a time. When should those per-item questions be asked?"

| Option | Description | Selected |
|--------|-------------|----------|
| Plan time, after research (Recommended) | Research classifies all 28 items (plus the folded CR70 items) as in-seam or ruling-needed, with the exact file and pin each would move. I then ask one question per ruling-needed item before the planner writes plans, together with the Phase 71 seam ruling (R70-01). The same pattern as R70-01..04. | ✓ |
| During execution, at a checkpoint | Plans fix the in-seam items. A checkpoint plan asks the ruling-needed items mid-phase, then a second wave of plans fixes what was approved. Slower: two plan rounds. | |

**D71-07.** "For each ruling-needed item, which options should the per-item question offer?"

| Option | Description | Selected |
|--------|-------------|----------|
| Fix / carry / close (Recommended) | Fix: the seam is extended and the pinned file changes, with its byte pin moved in the same plan. Carry: leave it open to a later milestone. Close as won't-fix, with a stated reason. Each answer is recorded verbatim. | ✓ |
| Fix / carry only | No won't-fix closure. Every item is eventually fixed. | |

**D71-08.** "What is the default for an in-seam item (one that needs no ruling) where research finds the review's
suggested fix is wrong or no longer applies?"

| Option | Description | Selected |
|--------|-------------|----------|
| Ask me per item (Recommended) | Treat it like a ruling-needed item: the plan-time question offers fix-differently / close / carry, so no item is silently closed by an agent. | ✓ |
| Agent fixes it the right way | The planner picks the correct fix and records it as an agent pick. Faster, but the item's closure is not ruled. | |

---

## Phase 70 agent picks

**D71-09.** "Phase 70 Open Question 4 was never put to you. When the fetch's cleanup of <out>.partial is blocked,
the shipped code names the leftover on EVERY refusal path, not only after exhausted rename retries. An unexpected
exception plus a blocked cleanup becomes FETCH_FAILED with detail '<Type>; leftover <path>' (that leg is
CR70-WR-04, untested). Ratify it?"

| Option | Description | Selected |
|--------|-------------|----------|
| Ratify: every path (Recommended) | Keep the shipped behaviour (D70-03: 'a residue is never silent'). CR70-WR-04's missing test is added in Phase 71 under the folded CR70 debt. | ✓ |
| Only after exhausted rename | Narrow it to the rename path. The other refusal paths revert to the v6.6 cleanup, and a leftover there is named only by the next fetch's temp-sibling refusal (D70-04). Needs a src change in Phase 71. | |

**D71-10.** "Phase 70 also gave RGATE-01..03 the dispatch-rule line 'seam to be appended verbatim by ruling before
that phase's first plan', although R70-01's option text listed RDEBT/RREG/RPKG/RAMD/RRUN/RREC and not RGATE.
Ratify?"

| Option | Description | Selected |
|--------|-------------|----------|
| Ratify (Recommended) | RGATE gets the same seam-by-ruling treatment as every other later requirement. The rule file is append-only, so the ratification is recorded in this phase's CONTEXT and in the Phase 71 seam ruling, without editing the Phase 70 bytes. | ✓ |
| RGATE needs no seam | Gate records are new .planning paths only, so RGATE never edits an existing file. Record that RGATE's seam is 'none', and refuse any RGATE plan that lists an existing file. | |

---

## Close

**Question:** "We've covered all four areas: CR70 debt placement and the WR-01/WR-03 fixes, the v6.7 gate-record
tests, ruling-needed items, and the two Phase 70 picks. Folding CR70 in means editing REQUIREMENTS.md (a new
RDEBT-04) and ROADMAP Phase 71 (goal plus a new SC) by hand, citing this ruling. Anything else unclear, or write
the context?"

**Selected:** "I'm ready for context (Recommended)"

## Claude's Discretion

Plan count, waves and order; the D71-02 refusal code and wording; test and helper names. See 71-CONTEXT.md, which
marks each agent pick.

## Deferred Ideas

None.
