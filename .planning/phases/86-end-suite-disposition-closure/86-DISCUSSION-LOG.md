# Phase 86: End Suite & Disposition Closure - Discussion Log

> **Audit trail only.** Do not use this log as input to planning, research or execution agents.
> The decisions are in CONTEXT.md. This log keeps the alternatives that were considered.

**Date:** 2026-12-13
**Phase:** 86-end-suite-disposition-closure
**Areas discussed:** The 12 new rows; Reds after the freeze; Table shape; Plan rounds & close

Every question was asked through the orchestrator's own AskUserQuestion in the main session. "(Recommended)" marks
the orchestrator's recommendation, not a ruling. The developer selected all four areas. Every selection was the
Recommended option, and there were no free-text notes.

---

## The 12 new rows

**How should the 12 rows R85-C1 carried into Phase 86 be disposed of?**

| Option | Description | Selected |
|--------|-------------|----------|
| Blocking sitting (Recommended) | The first plan writes a packet and a read-only check, committed alone. Then one Accept / Fix-in-86 question per item, never auto-approved. Declined items get RED-first fixes before the freeze (D83-01/D83-03). | ✓ |
| Fix all 12, no sitting | Every item becomes a RED-first fix before the freeze. | |
| Sit on IN-03..08, fix CR85G | A sitting for the six original Info items only; the six gap-review items are fixed outright. | |

**How should Phase 86 handle the verifier's two open items (the CR84G2-WR-03 mutant is scratch-only; the estimates row is stale)?**

| Option | Description | Selected |
|--------|-------------|----------|
| Notes, not rows (Recommended) | ROWS stays 62. The CR84G2-WR-03 row cites its committed plant and discloses the scratch mutant. The estimates row is handled by the end suite's re-shard. | ✓ |
| Ask them at the sitting | Make both extra sitting questions; ROWS 62 -> 64. | |

Orchestrator correction, recorded in CONTEXT D86-03: `measure-record` does not itself rewrite the estimates file.
The procedure's estimates cut does that, at a pass-2 re-shard. Without a re-shard, the stale row is disclosed instead.

## Reds after the freeze

**What happens to an unregistered red in pass 1?**

| Option | Description | Selected |
|--------|-------------|----------|
| Carry D83-04 (Recommended) | STOP, then one blocking Accept / Fix question per red. A Fix lands with a RED-first test; an Accept becomes a run-record note. | ✓ |
| Stop and replan | Any unregistered red halts the phase for a gap plan. | |

**How should red fixes and pass 2 interact?**

| Option | Description | Selected |
|--------|-------------|----------|
| One pass 2 for both (Recommended) | Rule the reds and land the fixes, then commit the pass-2 freeze. Pass 2 runs all six shards once. | ✓ |
| Keep them separate | Pass 2 is the re-shard at pass-1 code; fixes re-run as a further numbered pass. | |

**With no pass 2, how is a red fix confirmed in the suite?**

| Option | Description | Selected |
|--------|-------------|----------|
| Re-run touched shards (Recommended) | Only the shards holding the touched files re-run, as `--pass-number 2` (D83-04). | ✓ |
| Whole-suite pass 2 | Re-run all six shards at the fix commit (about 5.5 h). | |

**Which pass's node record counts as PASSED for a FIXED row?**

| Option | Description | Selected |
|--------|-------------|----------|
| Latest pass per node (Recommended) | The latest pass that ran the node decides; the checker states the pass for each node. | ✓ |
| Pass 1 only | Only pass 1 counts; a test that is green only in pass 2 needs a ruling. | |

## Table shape

**Layout of `.planning/v7.2-DISPOSITION.md`?**

| Option | Description | Selected |
|--------|-------------|----------|
| Sections by origin (Recommended) | § A 32 / § B 18 / § C 12, each id set checked separately. | ✓ |
| One flat table | 62 rows with an Origin column. | |

**Where does the ENDCHK successor get its expected ids?**

| Option | Description | Selected |
|--------|-------------|----------|
| Frozen list in the checker (Recommended) | The ids are written literally into the checker, with planted missing, extra and duplicate ids. It does not read REQUIREMENTS.md at check time (trap 6). | ✓ |
| Read from records | The ids are parsed at check time from RESEARCH, REQUIREMENTS and the rulings. | |

**Should the table list the six R85-E3 fixes?**

| Option | Description | Selected |
|--------|-------------|----------|
| EXTRA section (Recommended) | § D lists them as FIXED, counted as EXTRA 6, not in ROWS 62. | ✓ |
| Leave them out | They are closed in the 85 records only. | |

Orchestrator note: after this question, the Phase 84 sitting record showed a 16th Accept, R84-16 CHECK83-PIN. It was
an extra ask outside the 32 ids. Its place in the table was not asked about here. CONTEXT D86-10 routes it to the
D86-01 sitting as an extra ask.

## Plan rounds & close

**How should Phase 86 be planned?**

| Option | Description | Selected |
|--------|-------------|----------|
| Two rounds, checkers first (Recommended) | Round 1 covers the packet, the sitting and both successor checkers. Round 2 covers the fix plan, the freeze, the run and the table. | ✓ |
| Two rounds, strict D83-10 | Round 1 covers the packet and the sitting only. | |
| One round | Everything is planned up front, with conditional fix tasks. | |

**Go straight from the freeze into the background suite run?**

| Option | Description | Selected |
|--------|-------------|----------|
| Unattended to gates (Recommended) | The run starts after PRECHECK_OK and stops only at blocking gates. | ✓ |
| Go/no-go before freeze | Add a blocking checkpoint before the run starts. | |

**How does v7.2 close?**

| Option | Description | Selected |
|--------|-------------|----------|
| Carry D83-09 order (Recommended) | Audit, then close rulings, then close by hand with local tag v7.2 and no push. | ✓ |
| Stop after verification | The developer starts the close separately. | |

## Claude's Discretion

- File names, and the form of the packet, the pre-registration and the run record (each must be machine-checkable).
- The agent's recommendations at the sitting.
- Whether the classifier is reused or rewritten in the CHECK83 successor.
- Extracting the expected-PASS list.

## Deferred Ideas

None.
