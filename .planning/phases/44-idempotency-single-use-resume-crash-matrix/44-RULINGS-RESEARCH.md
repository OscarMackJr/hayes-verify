---
phase: 44-idempotency-single-use-resume-crash-matrix
date: 2026-10-24
source: the orchestrator's own AskUserQuestion, ten calls of one question each, in the /gsd-plan-phase 44 session
covers: R44-01..R44-10, the developer stops DS-1 (a-d), DS-1e, DS-2, DS-3 and the open questions OQ-1, OQ-3, OQ-4, OQ-6, OQ-7, OQ-8 of 44-RESEARCH.md; and nothing else
---

# Phase 44 — developer rulings on the research stops and open questions

The researcher raised these in 44-RESEARCH.md § Open Questions and Developer Stops. Before asking, the
orchestrator re-checked each stop against source at HEAD `d7643fe6fc`:
`tests/test_run_service_entry.py:234-235` (module-level asserts), `tests/test_run_service_entry_gates.py:380-389`
(closure pins), `tests/test_run_service_terminal.py:460-463` (disjointness), the terminal schema's
BLOCKED branch `cause_code: {"type": "null"}`, and `src/hayes_verify/run_service_terminal.py:135-139`
(`LEDGER_LIMITATION`).

Each ruling covers only what its own question named. Every selection was the first option, marked
"(Recommended)", which was the researcher's recommendation relayed by the orchestrator; selecting it is
the developer's ruling. No free-text notes were given. OQ-2 (submission token for resume outcomes) and
OQ-5 were not asked: OQ-2 is naming under CONTEXT's Claude's Discretion, and OQ-5 is the same edit as
R44-01 (d). Option descriptions below are the text shown to the developer.

## R44-01, header "DS-1 a-d" (verbatim)

**Question:** DS-1 (a-d): D44-01..19 force edits to pinned assertions outside D44-17's three sites.
Extend D44-17 to cover: (a) tests/test_run_service_entry.py:234-235 module-level asserts (MATRIX gains
one row per new SVC code; the (17, 11, 6) count updates); (b) tests/test_run_service_entry_gates.py
ENTRY_FIRST_PARTY, MEASURED_CLOSURE and len(closure) == 16, for the entry's new run_service_recovery
import; (c) the terminal schema's reason enums, the BLOCKED cause_code (now null-only) and CAUSED_CODES,
so a resume BLOCKED seal can carry a cause (D44-10); (d) replay's non-reproducible class plus one replay
test per new code. All edits additive where possible.

**Options offered:** "Extend D44-17 to (a)-(d) (Recommended)" — Authorize exactly these four pin sets;
every plan editing one cites this ruling. Any further pin found is still a new stop. / "Authorize only
some" — Name which of (a)-(d) in a note; the rest become a re-design question. / "Stop and re-discuss" —
Do not plan; reopen the affected D44 decisions.

**Selection (verbatim):** "Extend D44-17 to (a)-(d) (Recommended)"

## R44-02, header "DS-1e" (verbatim)

**Question:** DS-1e: The Phase 43 LEDGER_LIMITATION sentence (R43-13, run_service_terminal.py:135-139)
reads "This run's authorization is recorded as consumed only by this run's CONSUMED event; no
consumed-authorization ledger exists before Phase 44, so a different request naming the same
authorization is not refused as already consumed." After D44-01 it understates new runs. It is a schema
const in 3 places, the golden TERMINAL_RECORD_GOLDEN.json, a validator equality and test digests. Keep
or amend?

**Options offered:** "Keep byte-unchanged (Recommended)" — No schema, golden or digest re-pin. "before
Phase 44" stays literally true; threat row T-44-15 is `accept` with this rationale and the new semantics
are documented in the entry docstring. / "Amend the sentence" — Re-pins 3 schema consts, the golden,
_scalars_ok and the SEALED/BLOCKED/FAILED digests in the entry tests; new text drafted by the planner,
shown to you at a checkpoint before commit.

**Selection (verbatim):** "Keep byte-unchanged (Recommended)"

## R44-03, header "DS-2 SC3" (verbatim)

**Question:** DS-2: ROADMAP SC3 says a second consumption attempt, an expired authorization and a
consumed authorization "are each refused and leave the store byte-identical". That cannot hold
literally: a fresh refused request is journaled (D42-19, one new journal entry), and the loser of a
ledger race has already written a manifest and three events. How is SC3's "byte-identical" to be read?

**Options offered:** "Scoped reading (Recommended)" — Refused-before-run cases: consumed/ and runs/
byte-identical, exactly one new journal entry. Ledger-race loser: consumed/ byte-identical and the
loser's run sealed BLOCKED. Recorded as the ruled reading of SC3. / "Literal: write nothing" — Read the
ledger ahead of submit_request for every request and do not journal consumed/expired refusals.
Contradicts D42-19; needs that ruling re-opened.

**Selection (verbatim):** "Scoped reading (Recommended)"

## R44-04, header "DS-3 codes" (verbatim)

**Question:** DS-3: D44-11 says a closed window or an already-consumed id at resume seals BLOCKED "with
the existing expired or already-consumed code". Putting SVC_AUTHORIZATION_EXPIRED /
SVC_AUTHORIZATION_ALREADY_CONSUMED into the terminal STATE_OF_CODE table breaks the pinned disjointness
`code not in taken` (tests/test_run_service_terminal.py:460-463). Which reading?

**Options offered:** "New reason, old code as cause (Recommended)" — Seal BLOCKED with reason
SVC_RESUME_AUTHORIZATION_REFUSED (or planner's equivalent name) and cause_code = the existing stage-3
code. Disjointness test unchanged. / "Existing code as reason" — Use the stage-3 codes directly as seal
reasons; the disjointness test at :460-463 is edited to exempt them (another pinned edit).

**Selection (verbatim):** "New reason, old code as cause (Recommended)"

## R44-05, header "OQ-1 acquire" (verbatim)

**Question:** OQ-1: D44-14 re-verifies a durable package by rebuilding it from manifest-bound inputs
(via build_document), but D44-16 says every crash-matrix row allows at most one acquisition in total,
counted at build_document (run_service_entry.py:734). Is the D44-14 rebuild an acquisition?

**Options offered:** "Rebuild is not an acquisition (Recommended)" — Split into two entry seams:
_acquire_document (counted, the D44-16 counter; Phase 45's real fetch goes here) and _rebuild_document
(not counted; Phase 45's retained-response replay goes here). Both call fixture_run.build_document at
call time so existing rebinding tests keep working. / "Rebuild counts" — One seam; rows where D44-14
rebuilds assert 2 acquisitions, so D44-16's 'at most one in total' gets an exception for the
finish-the-seal rows.

**Selection (verbatim):** "Rebuild is not an acquisition (Recommended)"

## R44-06, header "OQ-3 race" (verbatim)

**Question:** OQ-3: Two different requests naming the same authorization can both pass stage 3 and
open runs; the second ledger publish fails with STORE_RECORD_EXISTS (D44-01). What happens to the
loser's run?

**Options offered:** "Seal BLOCKED at once (Recommended)" — The loser seals BLOCKED with the DS-3
resume-authorization reason and cause SVC_AUTHORIZATION_ALREADY_CONSUMED, exit 30. Nothing consumed by
it; no accepted run left without an outcome. / "Store refusal, exit 33" — Return exit 33 with the loser
left at AUTHORIZED; its next invocation resumes, finds the id in the ledger and seals BLOCKED then
(D44-11).

**Selection (verbatim):** "Seal BLOCKED at once (Recommended)"

## R44-07, header "OQ-6 journal" (verbatim)

**Question:** OQ-6: The refused-request journal write (run_service_store.py:769) is a 12th exclusive
publish that D44-15's list does not name. Does the crash matrix cover it?

**Options offered:** "Add two rows, 24 total (Recommended)" — Before/after rows for the journal publish
on a refused-request path; the completeness test counts it like the other 11. / "Keep 22 rows, accept"
— Journal boundary excluded from the matrix; threat row T-44-17 carries `accept` with rationale (a
refused request has no run, no consumption).

**Selection (verbatim):** "Add two rows, 24 total (Recommended)"

## R44-08, header "OQ-7 legacy" (verbatim)

**Question:** OQ-7: A run created before Phase 44 can have a CONSUMED event but no ledger record (no
ledger existed). If such a run is unsealed when the next invocation reads it, what does recovery do?

**Options offered:** "Seal FAILED interrupted (Recommended)" — Treat CONSUMED as spent: seal FAILED
under the D44-13 interrupted code. Never write a retroactive ledger record. / "Write ledger, then seal
FAILED" — Back-fill a ledger record for the id first, then seal FAILED, so the ledger is complete for
old runs.

**Selection (verbatim):** "Seal FAILED interrupted (Recommended)"

## R44-09, header "OQ-4 order" (verbatim)

**Question:** OQ-4: On resume of a run that crashed inside submit_request (manifest with 0-2 of
RECEIVED/VALIDATED/AUTHORIZED), in what order do the D44-12 append and the D44-10/11 checks run?

**Options offered:** "Append, then drift, then auth (Recommended)" — Re-verify chain, append the missing
R/V/A events (D44-12 literally), then the manifest-binding drift compare (D44-10), then the
authorization re-check at resume now (D44-11). Any failure seals BLOCKED from AUTHORIZED. / "Drift
first, then append" — Compare bindings before appending anything; a drift seals BLOCKED from whatever
state the log holds (needs the fold to allow BLOCKED from RECEIVED/VALIDATED).

**Selection (verbatim):** "Append, then drift, then auth (Recommended)"

## R44-10, header "OQ-8 main" (verbatim)

**Question:** OQ-8: In the -m command, main() checks the pinned bound files and returns exit 34 before
run() is called. So a duplicate submission whose pinned files have changed gets 34, not the original
outcome's code (D44-07). Change main's order?

**Options offered:** "Leave main's order (Recommended)" — No D44 ruling reorders main; exit 34 precedes
the duplicate path and is documented in main's docstring plus a named test showing it writes nothing. /
"Duplicate check before 34" — Move the duplicate lookup ahead of the pinned-file check in main so a
duplicate always returns its original code.

**Selection (verbatim):** "Leave main's order (Recommended)"
