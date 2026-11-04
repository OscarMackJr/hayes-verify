# Phase 48 -- developer rulings during execution

Each ruling below was asked through the orchestrator's own `AskUserQuestion` in the main session; no
subagent sat between any question and its answer. An option marked "(Recommended)" was the
orchestrator's recommendation; a selection of it is the developer's ruling.

## R48-07, header "Dup test" (2026-11-04)

**Context.** The 48-01 executor committed its src change alone (3df70246c3; every rehearsed structural
figure matched) and stopped at Task 1 (D) under template rule 14: the background red-set run
(`58 failed, 1281 passed in 700.51s`) failed one node outside the pre-registered set,
`tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing` (`:393`,
`assert disarmed["reason_code"] == "STORE_RECORD_EXISTS"`; observed `SVC_AUTHORIZATION_ALREADY_CONSUMED`).
The orchestrator confirmed the cause at `:383-398` (the disarmed leg re-runs with the stale default
`consumed_ids=frozenset()`) and that the other test files passing `consumed_ids=frozenset()` passed the
same run.

**Question as asked:** 48-01 stopped after its src commit (3df70246c3): one test outside the pre-registered red set failed. tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing (:383-398) disarms _existing_run and re-runs with a stale empty consumed set. At HEAD the store refused it with STORE_RECORD_EXISTS (exit 33); now D48-06's fresh ledger read journals it as SVC_AUTHORIZATION_ALREADY_CONSUMED (exit 32, and it writes a journal entry). It is the same class as F5 (stale-set callers), which research's list missed. The file is not on 48-01's permitted paths. How should it be handled?

**Options offered, in order:**

- `F5-style stand-in (Recommended)` -- "Add tests/test_run_service_duplicate.py to 48-01's permitted paths for one change: wrap the disarmed _run (:391) in the same stale-read stand-in for store.read_consumed_ids that F5 uses, with every assertion unchanged. 48-01 resumes at Task 2 with this node added to the predicted red set."
- `Change its assertions` -- "Authorize the disarmed leg's assertions to expect the journal entry: reason SVC_AUTHORIZATION_ALREADY_CONSUMED, exit 32, and a snapshot that grows by that one journal file."
- `Revisit D48-06 placement` -- "Stop 48-01 here; reconsider where run()'s fresh ledger read sits (for example only when the caller's set is empty), as a new ruling before resuming."

**Option selected (verbatim):** "F5-style stand-in (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator, stated so it can be corrected:** one set-up change in
`tests/test_run_service_duplicate.py`, around the disarmed `_run` at `:391` only; no assertion in that
file changes, and no other file or test is added to 48-01's permitted paths.
