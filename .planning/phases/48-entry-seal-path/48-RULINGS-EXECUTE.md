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

## R48-08, header "Guard" and R48-09, header "Pre-check" (2026-11-04, one call)

**Context.** The 48-02 executor committed Task 1 (7e9c323622; the background red-set run failed exactly
the three pre-registered nodes F6, F7, F8: `3 failed, 1360 passed in 553.64s`) and stopped under
template rule 13: the guard hook denied its own read-only search over 48-01's scratch files because the
search pattern contained the interpreter's bare name (`DENIED: Use ./.venv/Scripts/python.exe, never bare
python (T-1-28).`). It also flagged an unruled side effect of the committed src.

### R48-08, header "Guard"

**Question as asked:** 48-02 stopped after Task 1 (7e9c323622) on a guard denial: the executor's read-only grep over 48-01's scratch files had the interpreter's bare name in its search pattern, and the guard denies that word in any Bash command (as with R47-01's EMS literal). R47-01 covered Phase 47 only. How should executors proceed from here?

**Options offered, in order:**

- `Script files, rest of v6.1 (Recommended)` -- "For the rest of v6.1, any check or search whose text names a guarded literal (the bare interpreter name or the EMS tree path) goes in a scratchpad script file, and the command names only the file. Every guard rule still stands; a denial of anything else is still a stop."
- `Script files, 48-02 only` -- "The same, for plan 48-02 only; later plans ask again."
- `Stop Phase 48 here` -- "Leave 48-02 after Task 1; you decide later."

**Option selected (verbatim):** "Script files, rest of v6.1 (Recommended)"

**Free-text notes (verbatim):** none

### R48-09, header "Pre-check"

**Question as asked:** The executor flagged a side effect of the committed 48-02 src: the new unbound-inputs pre-check sits inside _existing_run's try, which catches only StoreRefusedError. An uncoded error raised in that pre-check (for example a planted error in _acceptance_digest that isn't one of _READ_ERRORS) now escapes run(), so main answers exit 36. At HEAD such an error sealed FAILED interrupted. The real helpers never raise, and no test exercises it. How should it be handled?

**Options offered, in order:**

- `Fall through to rebuild (Recommended)` -- "An uncoded error inside the pre-check is treated as 'no refusal', so the existing VERIFY rebuild runs and seals FAILED interrupted as at HEAD. A new test plants it and pins that. This is a src change in 48-02's permitted file, with no new code."
- `Accept, pin exit 36` -- "Keep the committed behaviour; a new test pins that a planted pre-check error gives one envelope with SVC_COMMAND_RAISED_UNEXPECTEDLY and exit 36."
- `Record only` -- "No code or test change; record it as a residue for the Phase 51 gate."

**Option selected (verbatim):** "Fall through to rebuild (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator, stated so it can be corrected:** R48-08 extends R47-01's
script-file form to every remaining v6.1 plan and to the two named literals only; it permits no command
that runs a bare interpreter or touches the EMS tree. R48-09 authorizes one further src change in
`src/hayes_verify/run_service_entry.py` (an uncoded error in the pre-check falls through to the
existing rebuild) and one new test pinning it; no existing assertion changes and no new code.
