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

## R48-10, header "R48-09 redo" (2026-11-04)

**Context.** Resuming under R48-09, the 48-02 executor rehearsed the fall-through in memory before any
edit (`exec4802-r4809-rehearse.txt`): it needs a fourth `except Exception` handler, so
`handler_profile` and the module count move from 3 to 4, which R48-09's option text ("no existing
assertion change") ruled out. The orchestrator's R48-09 option text was wrong on that point; the
executor stopped under template rule 14 with nothing edited.

**Question as asked:** R48-09 'Fall through to rebuild' can't be built as I described it. My option text wrongly said it needed no existing assertion change. The executor's rehearsal shows the fall-through needs a fourth except-Exception handler, so two pinned counts move from 3 to 4: tests/test_run_service_entry_gates.py:596 (handler_profile) and tests/test_run_service_ledger.py:635 (outside 48-02's permitted paths). Nothing was edited. How should it proceed?

**Options offered, in order:**

- `Fall through, pins 3 to 4 (Recommended)` -- "Keep the ruled behaviour: an uncoded pre-check error falls through to the rebuild and seals FAILED interrupted. Authorize both handler-count pins going from 3 to 4, and add test_run_service_ledger.py to 48-02's permitted paths for that one line. One new test pins the outcome."
- `Reuse _verified_rebuild's handler` -- "Route the pre-check through _verified_rebuild's existing handler: no new handler and no pin change, but its return contract changes, and stand-ins in the crash matrix (:1784) and resume (:1502) rebind it, so more tests are likely to go red, each a stop to rule on."
- `Keep exit 36, pin it` -- "Keep the committed behaviour (a planted pre-check error escapes to main's guard). One new test pins one envelope, SVC_COMMAND_RAISED_UNEXPECTEDLY, exit 36. No pin change."

**Option selected (verbatim):** "Fall through, pins 3 to 4 (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator, stated so it can be corrected:** R48-10 supersedes R48-09's
"no existing assertion change" clause only: it authorizes exactly two assertion changes,
`tests/test_run_service_entry_gates.py:596` (`handler_profile` exception 3 -> 4) and
`tests/test_run_service_ledger.py:635` (`== 3` -> `== 4`), and adds `tests/test_run_service_ledger.py` to
48-02's permitted paths for that one line. Everything else in R48-09 stands.

## R48-11, R48-12, R48-13 (2026-11-04, one call), after the code review

**Context.** The code review (`48-REVIEW.md`, committed alone at d1d7214e6f; 1 Critical, 4 Warning,
5 Info) reported CR48-01 as reproduced; the orchestrator re-ran the reviewer's reproduction script and
observed the same outcome (FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`, exit 31, beside the golden
package; the next bound call `STORE_LOG_NOT_INTACT`, exit 33).

### R48-11, header "CR48-01"

**Question as asked:** CR48-01 (Critical, reproduced by me): resuming a fixture-only run (no retained binding) with --retained-set supplied anyway passes the new pre-check, because _retained_target_problem returns None when the manifest's retained_set_sha256 is null. The rebuild then refuses the set, and the run seals FAILED beside a valid package (exit 31); every later call answers STORE_LOG_NOT_INTACT (33), so the run can't be recovered. This contradicts D48-05 / R48-01 and D44-14. How should it be fixed?

**Options offered, in order:**

- `Refuse 35 as a set mismatch (Recommended)` -- "Treat 'a set supplied for a run with no retained binding' as a retained-set mismatch under R48-01: the pre-check returns SVC_FIXTURE_MANIFEST_UNREADABLE (35) and leaves the run open (the CR45R2-W3 precedent). No new code. Add one named test, plus a load-bearing leg. Done as a gap plan, 48-04."
- `Ignore the extra set` -- "On a fixture-only run's resume, ignore a supplied set and rebuild from the fixture alone, so the run seals SEALED. No new code, but a supplied input is silently ignored."
- `Carry to the gate` -- "Record it as an open Critical for the Phase 51 gate; no fix in Phase 48."

**Option selected (verbatim):** "Refuse 35 as a set mismatch (Recommended)"

**Free-text notes (verbatim):** none

### R48-12, header "Warnings" (multi-select)

**Question as asked:** Which of the four warnings should the gap plan fix? WR48-01: _run_opened's docstring says uncoded errors are caught in 'three places only'; since R48-10 there are four. WR48-02: two docstring claims are false: 'a None means a bound rebuild differs' and the pre-check helpers 'do not raise'. WR48-03: test_the_rebuild_target_recheck_is_load_bearing no longer proves its rule; removing _verified_rebuild's backstop leaves it green. The fix is a new leg that disarms only the pre-check. WR48-04: the D48-07 read-list gate checks only which four functions read, so a new unnamed read inside one of them still passes; the fix pins the read call sites themselves.

**Options offered, in order:**

- `WR48-01 docstring` -- "Correct the handler list to four places."
- `WR48-02 docstrings` -- "Correct both false claims."
- `WR48-03 new leg` -- "Add a load-bearing leg that disarms only _verify_inputs_refusal, so the _verified_rebuild backstop is proved. This is a new test; selecting it authorizes it by name."
- `WR48-04 pin read sites` -- "Strengthen the read-list gate to pin each read call site (per function, by count), so a new unnamed read fails. This changes the gate's assertions; selecting it authorizes that by name."

**Options selected (verbatim):** "WR48-01 docstring, WR48-02 docstrings, WR48-03 new leg, WR48-04 pin read sites"

**Free-text notes (verbatim):** none

### R48-13, header "Info"

**Question as asked:** The five Info items (IN48-01: the R48-09 fall-through skips the whole pre-check chain; IN48-02: a document without bindings is re-coded, reachable only through a stand-in; IN48-03: one coded-seal test can't tell two sites apart; IN48-04: the placement rule sees only literal globals()["_seal"] calls; IN48-05: F6's second leg asserts less than a dedicated test does). How should they be handled?

**Options offered, in order:**

- `Carry to the gate (Recommended)` -- "List all five in the Phase 51 packet as disclosed; no change in Phase 48."
- `Fix IN48-03 too` -- "Also split the shared target key so the test distinguishes the two seal sites; the rest go to the gate."

**Option selected (verbatim):** "Carry to the gate (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator, stated so it can be corrected:** one gap plan, 48-04, makes the
CR48-01 fix (no new code; SVC_FIXTURE_MANIFEST_UNREADABLE / 35, run left open) with one named test and
its load-bearing leg, the WR48-01 and WR48-02 docstring corrections, the WR48-03 new leg, and the
WR48-04 read-site pin (the read-list gate's assertions change, authorized by name). No other assertion,
count, code or exit change. IN48-01..05 go to the Phase 51 packet as disclosed.
