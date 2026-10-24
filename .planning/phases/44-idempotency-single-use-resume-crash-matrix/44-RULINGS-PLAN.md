---
phase: 44-idempotency-single-use-resume-crash-matrix
date: 2026-10-24
source: the orchestrator's own AskUserQuestion, one call of one question, in the /gsd-plan-phase 44 session, before plan 44-06 was dispatched
covers: R44-11, the developer stop DS-4 raised by the planner in 44-06-PLAN.md; R44-12..R44-14, the stops DS-5..DS-7 raised by the plan-checker (one call of one question each); and nothing else
---

# Phase 44 — developer rulings on stops raised during planning

The planner raised DS-4 in `44-06-PLAN.md`. Before asking, the orchestrator re-checked the three sites at
HEAD `724e1b3043`: `tests/test_run_service_entry.py:1207` (`assert cause is None` under
`if row[2] == "BLOCKED":`), `tests/test_run_service_terminal.py:262` (the `causes` dict, two FAILED
entries) and `tests/test_run_service_terminal.py:400` (`HAND_STRICTER`, four members).

Per 44-06's objective, this record satisfies its Task 2; Task 1 (re-verification) still runs. The
ruling covers only the three sites its question named. The selection was the first option, marked
"(Recommended)", which was the planner's recommendation relayed by the orchestrator; selecting it is the
developer's ruling. No free-text note was given. The option descriptions below are the text shown to
the developer.

## R44-11, header "DS-4 causes" (verbatim)

**Question:** DS-4 (new stop found by the planner): D44-10 and R44-04 put a cause on the two BLOCKED
resume seals (SVC_RESUME_INPUT_CHANGED, SVC_RESUME_AUTHORIZATION_REFUSED). Three pinned Phase 43
assertions outside D44-17 and R44-01 still say BLOCKED has no cause: (1)
tests/test_run_service_entry.py::test_the_causes_are_copied_untouched, BLOCKED leg `assert cause is
None` (:1207) — exempt the two resume codes and add a leg asserting their cause is a non-None
UPPER_SNAKE code; (2)
tests/test_run_service_terminal.py::test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at,
its `causes` dict (:262) — add the two resume codes with sample causes; (3)
tests/test_run_service_terminal.py::test_the_builder_agrees_with_the_schema, HAND_STRICTER (:400) — add
"cause_code:set" (4 members -> 5; mutation count 46 unchanged), since with BLOCKED cause typed
string-or-null the schema accepts what the hand check refuses. All three additive. Authorize?

**Options offered:** "Authorize the three edits (Recommended)" — Keeps D44-10 and R44-04 exactly as
ruled; each edit is additive; the mutation count 46 and the object-node count 67 stay; plan 44-07
proceeds as written. / "Authorize only some" — Name the sites in a note. Any site left pinned cannot
pass with a caused BLOCKED code; plan 44-07 is re-planned around it (a re-design question for D44-10 /
R44-04). / "Stop and re-discuss" — Reopens how a BLOCKED resume seal reports its cause. Plan 44-07 and
everything after it waits.

**Selection (verbatim):** "Authorize the three edits (Recommended)"

# Rulings on stops raised by the plan-checker

The plan-checker's first pass raised B-1, W-1 and W-2. The orchestrator confirmed each in the plans
(44-03 rule R6 `{THIS_RUN, ABSENT}`; 44-05's pinned `TERMINAL_PACKAGE_PRESENCE_MISMATCH` against 44-04's
`seal_intact`; 44-04's T-44-18 naming only the library change) and put them as DS-5, DS-6 and DS-7, one
question per call. Each ruling covers only what its question named. Every selection was the first
option, marked "(Recommended)" by the orchestrator; selecting it is the developer's ruling. No
free-text notes were given.

## R44-12, header "DS-5 legacy" (verbatim)

**Question:** DS-5 (found by the plan-checker): a run created before Phase 44 reached EVALUATING and
published package.json, has a CONSUMED event but no ledger record, and has no terminal record. R44-08
ruled FAILED interrupted for a legacy CONSUMED-without-ledger run but its question named no package;
D44-14 says a durable package is verified by rebuild and "no run ends FAILED beside a valid package".
Plan 44-03 rule R6 currently sends this shape to the rebuild path on the planner's own call. What does
recovery do?

**Options offered:** "D44-14 rebuild path (Recommended)" — Rebuild through _rebuild_document; bytes
match -> seal SEALED from the package; differ -> FAILED interrupted. Keeps D44-14's
no-FAILED-beside-a-valid-package; no ledger record is ever written (R44-08 still holds for that part).
R6 stays {THIS_RUN, ABSENT}. / "R44-08 FAILED interrupted" — Narrow R6 to THIS_RUN; a legacy run with a
package seals FAILED interrupted beside its package (which then reads TERMINAL_PACKAGE_PRESENCE_MISMATCH,
as W-1).

**Selection (verbatim):** "D44-14 rebuild path (Recommended)"

## R44-13, header "DS-6 stray" (verbatim)

**Question:** DS-6 (plan-checker W-1): when D44-14's rebuild does not match a durable package, the run
seals FAILED interrupted and the stray package.json stays (no deletes, R42-01). Its seal check then
reports TERMINAL_PACKAGE_PRESENCE_MISMATCH, so under 44-04 every later duplicate of that run returns
STORE_LOG_NOT_INTACT, exit 33, not the FAILED outcome's 31 (D44-07). Nothing is re-run and nothing is
consumed again either way. What does a duplicate of that run return?

**Options offered:** "Exit 33, accepted and tested (Recommended)" — Keep 44-04's strict check: an
inconsistent run is reported not intact. Add a named test that the duplicate gives 33 and writes
nothing, and an `accept` threat row citing this ruling. No special case in the verifier. / "Exit 31,
carve-out" — The duplicate verifier treats a FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION record whose
only problem is TERMINAL_PACKAGE_PRESENCE_MISMATCH as intact and returns the original 31; a named test
pins the carve-out to exactly that code pair.

**Selection (verbatim):** "Exit 33, accepted and tested (Recommended)"

## R44-14, header "DS-7 order" (verbatim)

**Question:** DS-7 (plan-checker W-2): plan 44-04 changes refusal precedence in two places R44-10 did
not name. (1) Library run(): the duplicate probe reads the store root first, so a bad store root answers
33 before a 34 or 35 refusal of the same call. (2) main(): the new ledger read (D44-03) sits after the
34 checks and before run(), so a bad store root or malformed ledger answers 33 before run()'s 35 for an
unreadable fixture manifest. No existing test combines these cases. Accept both?

**Options offered:** "Accept both, documented (Recommended)" — Both orders stay as planned; the entry
and main docstrings state them, threat row T-44-18 (accept) names both, and one named test per change
pins the new precedence. / "Keep 35 ahead in main" — Move main's ledger read after the fixture-manifest
check (needs run()'s 35 check hoisted or duplicated into main); library run() order as planned. /
"Re-plan both" — Restore Phase 43 precedence everywhere; the planner finds a probe placement that
answers 34/35 first.

**Selection (verbatim):** "Accept both, documented (Recommended)"
