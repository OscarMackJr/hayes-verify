---
phase: 44-idempotency-single-use-resume-crash-matrix
date: 2026-10-24
source: the orchestrator's own AskUserQuestion, one call of two questions, in the /gsd-execute-phase 44 session, after the 44-02 executor's S15 stop and before 44-02 resumed
covers: R44-15 (DS-8) and R44-16 (DS-9), the two items of the 44-02 executor's S15 stop; and nothing else
---

# Phase 44 — developer rulings on stops raised during execution

The 44-02 executor stopped under S15 (template rule 14) during Task 1 with nothing committed and one
uncommitted file, `src/hayes_verify/run_service_store.py` (sha256
`c6f1533c8dfe10a8e041a90b17fdccef15020630a37d8ae3952aba4a21591b6e`). Before asking, the orchestrator
re-measured at HEAD `d291294d1c`: `git show HEAD:src/hayes_verify/run_service_store.py | grep -n
"os.path.realpath(path)"` prints lines 166 (the `_normalised` docstring) and 167 (the code);
`.absolute()` prints 200 and 317; `tests/test_run_service_entry_gates.py:118` pins `realpath` at 167;
44-02-PLAN.md:160 lists "`RSA-` followed by 63 `A`" as refused.

Each ruling covers only what its question named. Each selection was the first option, marked
"(Recommended)" by the orchestrator; selecting it is the developer's ruling. No free-text notes were
given. The option descriptions below are the text shown to the developer.

## R44-15, header "DS-8 grep" (verbatim)

**Question:** DS-8 (44-02 executor S15 stop): 44-02's ground truth and Task 1 acceptance say `grep -n
"os.path.realpath(path)" src/hayes_verify/run_service_store.py | cut -d: -f1` prints `167`. At HEAD
d291294d1c it prints `166` and `167`. Line 166 is the docstring of `_normalised` ("`os.path.realpath(path)`
(non-strict)..."); 167 is the code site that tests/test_run_service_entry_gates.py:118 pins. Both lines
are unchanged since before Phase 44. How should 44-02 (and the later plans that repeat this grep) read
the figure?

**Options offered:** "Code site only (Recommended)" — 167 means the code line. The acceptance reads: the
grep prints exactly `166` (the unchanged docstring) and `167` (the code), each byte-identical to HEAD,
and the entry_gates pin passes. The executor records it as a plan-text deviation citing this ruling and
resumes from its work-in-progress. No file other than the plan's changes. / "Stop and re-plan" — The
grep text in 44-02 (and any later plan that repeats it) is corrected by re-planning before execution
resumes. The work-in-progress stays uncommitted until then.

**Selection (verbatim):** "Code site only (Recommended)"

## R44-16, header "DS-9 id len" (verbatim)

**Question:** DS-9 (44-02 executor S15 stop, same class as 44-01's deviation 1): 44-02's behaviour block
lists `RSA-` followed by 63 `A` as an id to refuse. `AUTHORIZATION_ID_PATTERN`
(`RSA-[A-Z0-9][A-Z0-9-]{2,62}`) accepts it, because up to 63 characters may follow `RSA-`. 44-01's
executor met the same text in a new test and used 64, pinning 63 as accepted, without a ruling. What
should the refused over-long case be?

**Options offered:** "64 refused, 63 accepted (Recommended)" — In 44-02's new test, `RSA-` + 64 `A` is
the refused case and `RSA-` + 63 is pinned as accepted, matching the pattern and schema maxLength 67,
which stay unchanged. This also ratifies 44-01's identical choice in tests/test_run_service_identity.py,
already committed at 411138a622. Recorded as a plan-text deviation. / "Drop the over-long case" — Remove
the over-long id from 44-02's refused list. 44-01's committed test stays as it is, ratified as written. /
"Stop and re-discuss" — The authorization id length bound is reopened. 44-02 waits.

**Selection (verbatim):** "64 refused, 63 accepted (Recommended)"
