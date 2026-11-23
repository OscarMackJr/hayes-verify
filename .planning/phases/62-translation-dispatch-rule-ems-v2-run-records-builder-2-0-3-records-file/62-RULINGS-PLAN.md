# Phase 62 -- Planning Rulings

**Recorded:** 2026-11-22, during `/gsd-plan-phase 62`, before the researcher, planner or checker was spawned.

**How asked.** One question, asked by the orchestrator through its own `AskUserQuestion` call in the main session.
No subagent was relayed. The option marked "(Recommended)" was the orchestrator's recommendation; selecting it is the
developer's ruling. The question was asked because 62-CONTEXT.md, "Open items the planner must put to the developer,
not decide", names it.

**Relation to earlier records.** R62-01 is a narrow exception to the v6.5 seam (REQUIREMENTS.md "Seam"; start rulings
Q2/Q7). It follows the v6.4 precedent R59-01 and R59-03 (`59-RULINGS-PLAN.md`). Nothing else in Q0-Q13 or D62-01..05
is changed.

---

## R62-01 -- Shard rows

**Question as asked (verbatim):** "Phase 62 planning, R62-01 Shard rows: tests/suite_shards.json is outside the v6.5
seam (REQUIREMENTS.md 'Seam'), but each new tests/test_ems_v2_*.py file needs a row in it (suite_shards.json:110-116).
v6.4 handled the same case with R59-01 (append rows only) and R59-03 (sorted insert in shard-3). How should v6.5
handle it?"

**Options offered, in order:**

- `Allow row-append only (Recommended)` -- "Same as R59-01/R59-03, as a narrow v6.5 exception recorded in the dispatch rule. Each new tests/test_ems_v2_*.py path goes in as one added line at its sorted position in shard-3's files list, in the same commit as the file. No other byte of the manifest changes. A committed test checks that removing the v6.5 ems_v2 rows gives back the manifest at the v6.5 base. Any test the edit turns red comes to you."
- `New tests in seam files` -- "Add no new test files. The builder's tests go into existing test files inside the seam: tests of run_service_entry/run_service_request/PINNED_APPLICABILITY_RECORDS, or test_ems_v2_decision_reader_purity.py. suite_shards.json stays untouched."
- `Keep seam; tests outside test_*.py` -- "Name the new tests so pytest doesn't collect them by default (e.g. tests/ems_v2_run_records_checks.py) and run them only by explicit path. They would never run in the governed suite."
- `Keep seam; accept the red` -- "Add the new test files without shard rows, and leave the partition test red as a known failure you've ruled on."

**Option selected (verbatim):** "Allow row-append only (Recommended)"

**Free-text notes (verbatim):** none

**Not decided by this ruling.** The commit that is "the v6.5 base" for the manifest check is not named in the
question. The planner proposes it from the record (the last commit before v6.5's first source edit, or the commit that
opened v6.5) and states its derivation in the plan; it does not change what was ruled.
