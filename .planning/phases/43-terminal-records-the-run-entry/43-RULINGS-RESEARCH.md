---
phase: 43-terminal-records-the-run-entry
date: 2026-10-20
source: the orchestrator's own AskUserQuestion, four calls (4, 4, 4 and 1 questions), in the /gsd-plan-phase 43 session
covers: R43-01..R43-13, the open questions OQ-1..OQ-14 of 43-RESEARCH.md (OQ-7 and OQ-8 were put as one question and are ruled together as R43-07); and nothing else
---

# Phase 43 — developer rulings on the research open questions

The researcher raised these as open questions in 43-RESEARCH.md § Open Questions for the Developer.
Each ruling covers only what its own question named. Every selection was the first option, marked
"(Recommended)" where so labelled, which was the researcher's recommendation relayed by the
orchestrator; selecting it is the developer's ruling. Option descriptions below are the text shown to
the developer.

## R43-01, header "OQ-1 store" (verbatim)

**Question:** OQ-1 (blocks 43-04): the run store has no public way to write or read the package and
terminal record (`_publish_exclusive` is private). How should the entry write them?

**Options offered:** "Three public fns (Recommended)" — Add narrow public store functions with fixed
file names: publish package, publish terminal record, read both back. Root and link checks apply; no
unlink. The existing store gates (a)-(g) cover them unchanged. / "Call private fns" — The entry calls
store._publish_exclusive / _require_link_free directly, and the store is left untouched. Follows the
demo3→writer._atomic_write_bytes precedent, but the root and link checks sit in the caller. /
"Generic publish_record" — A single publish_record(run_id, name, bytes). Not recommended: any name
could be written.

**Selection (verbatim):** "Three public fns (Recommended)"

## R43-02, header "OQ-2 TERM-03" (verbatim)

**Question:** OQ-2 (blocks 43-04): under real EMS authority every control stops at the applicability
gate, so through run() a missing source shows as EVALUATOR_NOT_INVOKED on all 21 rows and is never
named as EVIDENCE_MISSING (measured). How should TERM-03 / SC3's missing-source clause be met?

**Options offered:** "Accept, 3 tests (Recommended)" — (i) each missing-source plant through run() is
SEALED with 21 rows, each with a non-null unresolved_condition and an outcome outside {PASS, FAIL};
(ii) a pure-builder test over a stand-in artifact shows EVIDENCE_MISSING/INSUFFICIENT copied
untouched; (iii) a dropped supplied class gives FAILED with cause_code FIXTURE_MANIFEST_UNUSABLE. The
masking is recorded in the plan and in a threat row. / "Mark SC3 clause unmet" — Treat the
missing-source clause as unmet until a later EMS re-pin.

**Selection (verbatim):** "Accept, 3 tests (Recommended)"

## R43-03, header "OQ-4 fixture" (verbatim)

**Question:** OQ-4 (blocks 43-04): what happens when the fixture manifest is unreadable before a run
exists (the acceptance digest needs it parsed)?

**Options offered:** "Exit 35, nothing written (Recommended)" — Refused before any run, with
reason_code SVC_FIXTURE_MANIFEST_UNREADABLE in the envelope. The BLOCKED unreadable/mismatch paths
stay reachable only if the corpus changes between acceptance and the input check; tests drive them by
in-memory rebinding of the entry's read predicate. / "Caller supplies digest" — run() takes the corpus
digest from its caller, so the BLOCKED paths are naturally reachable, but the library then trusts a
caller-supplied digest at acceptance.

**Selection (verbatim):** "Exit 35, nothing written (Recommended)"

## R43-04, header "OQ-5 raise" (verbatim)

**Question:** OQ-5 (blocks 43-04): what happens when an uncoded exception is raised after CONSUMED?

**Options offered:** "Seal FAILED (Recommended)" — Catch Exception (never BaseException) only after
CONSUMED; seal FAILED with a service code (name e.g. SVC_RUN_RAISED_UNEXPECTEDLY, at discretion) and
cause_code null. / "Let it propagate" — No seal; the run stays at EVALUATING until Phase 44 resume or
crash handling.

**Selection (verbatim):** "Seal FAILED (Recommended)"

## R43-05, header "OQ-3 anchor" (verbatim)

**Question:** OQ-3: Phase 42's R42-04 left a log 'head anchor' for Phase 43, but D43-14's field list
has no field that cites the log head. How is it anchored?

**Options offered:** "Named cross-check (Recommended)" — No new field. A named cross-check (used by
replay and the SC1 checker): terminal present ⇔ the last event is the single final event citing its
sha; reason_code equal; sealed_at_utc == entered_at_utc. The keyless-forger limit T-42-05 stays
accept. / "Add previous_event_sha256" — Amend D43-14 to add a previous_event_sha256 field to the
terminal record.

**Selection (verbatim):** "Named cross-check (Recommended)"

## R43-06, header "OQ-6 envelope" (verbatim)

**Question:** OQ-6: which envelope values go with exits 32-35 (D43-17 fixes the keys only), and does
the envelope get a schema file?

**Options offered:** "As drafted, no schema (Recommended)" — 32 = the journaled SVC_* code, with
journal_entry = the entry file name NNNNNN-<CODE>.json (a name, not a path); 33 = the STORE_* code
verbatim; 34 = SVC_APPLICABILITY_FILE_UNREADABLE / _DIGEST_MISMATCH / _NOT_BOUND; 35 =
SVC_ARGUMENTS_REFUSED. No schema file; a closed key-set test instead. / "As drafted + schema file" —
Same values, plus a committed JSON schema for the envelope.

**Selection (verbatim):** "As drafted, no schema (Recommended)"

## R43-07, header "OQ-7/8 args" (verbatim)

**Question:** OQ-7 and OQ-8 (the -m command's argument handling): how are --help and unreadable
--request/--authorization files handled?

**Options offered:** "Strict, exit 35 (Recommended)" — OQ-7: add_help=False, so -h is exit 35 with the
JSON envelope; allow_abbrev=False; fixed-width formatter. OQ-8: an unreadable or undecodable
--request/--authorization file exits 35 with nothing written. A JSON null authorization still reaches
SVC_AUTHORIZATION_ABSENT, journaled, exit 32. / "Keep --help; journal text" — OQ-7: keep --help
(prints non-JSON, exits 0). OQ-8: journal the decoded text as the submitted value (stage-1
SVC_REQUEST_NOT_AN_OBJECT). / "Strict help; journal text" — OQ-7 as recommended (add_help=False, exit
35); OQ-8 journals the decoded text as the submitted value.

**Selection (verbatim):** "Strict, exit 35 (Recommended)"

## R43-08, header "OQ-9 eval" (verbatim)

**Question:** OQ-9: how should D43-10's 'an evaluator problem' be coded?

**Options offered:** "No separate code (Recommended)" — demo3's post-evaluation
RESULT_COUNT_UNEXPECTED / DOCUMENT_SCHEMA_INVALID are FAILED SVC_FIXTURE_ASSEMBLY_REFUSED with that
demo3 code as cause_code. / "Own SVC_ code" — Split post-evaluation causes into their own SVC_ code.

**Selection (verbatim):** "No separate code (Recommended)"

## R43-09, header "OQ-10 golden" (verbatim)

**Question:** OQ-10: the service's clean-corpus package is byte-identical to the committed
docs/demo3/FIXTURE_RUN_PACKAGE.json (measured). Which golden does SC4's replay compare against?

**Options offered:** "Reuse demo3 golden (Recommended)" — Compare the package against the existing
docs/demo3/FIXTURE_RUN_PACKAGE.json; commit only the new terminal-record golden under
docs/run_service/. / "Second package golden" — Commit a second, identical package golden under
docs/run_service/ alongside the terminal golden.

**Selection (verbatim):** "Reuse demo3 golden (Recommended)"

## R43-10, header "OQ-11 target" (verbatim)

**Question:** OQ-11: the request's target (RiskMVP) is not checked against the fixture's target
(owner/repo). Add a check?

**Options offered:** "No check (Recommended)" — The D43-10 input-check list is closed; the existing
FIXTURE_STATEMENT limitation says the record is not an assessment of any target. / "Add 4th BLOCKED
check" — Add a fourth BLOCKED input check: request target must match the fixture's target.

**Selection (verbatim):** "No check (Recommended)"

## R43-11, header "OQ-12 SC1" (verbatim)

**Question:** OQ-12: SC1 says every refusal 'ends in exactly one sealed record', but journal, store,
pinned-file and usage refusals create no run. How does SC1 read for those?

**Options offered:** "Two-class reading (Recommended)" — Pre-run refusals assert zero run directories,
plus exactly one journal entry (exit 32) or no file at all (exits 33-35). Post-acceptance stops assert
exactly one sealed terminal record. / "Record as SC1 gap" — Keep SC1 literal; record the pre-run
refusals as a known SC1 gap for verification.

**Selection (verbatim):** "Two-class reading (Recommended)"

## R43-12, header "OQ-14 replay" (verbatim)

**Question:** OQ-14: replay's finding vocabulary, and how replay treats runs that did not end
SEALED-completed?

**Options offered:** "REPLAY_* tuple (Recommended)" — REPLAY_* finding codes returned as a tuple (the
D42-16 shape). Replay of a BLOCKED or FAILED run rebuilds and compares only the terminal record. /
"Refuse non-completed" — REPLAY_* tuple, but replay refuses BLOCKED or FAILED runs outright with a
REPLAY_* code.

**Selection (verbatim):** "REPLAY_* tuple (Recommended)"

## R43-13, header "OQ-13 text" (verbatim)

**Question:** OQ-13: wording of the terminal record's two known_limitations texts. Item 1 =
demo3_fixture_run.FIXTURE_STATEMENT verbatim (copied into the pure module, with an equality test).
Item 2 drafted: "This run's authorization is recorded as consumed only by this run's CONSUMED event;
no consumed-authorization ledger exists before Phase 44, so a different request naming the same
authorization is not refused as already consumed."

**Options offered:** "Approve both as drafted" — Use item 1 (FIXTURE_STATEMENT verbatim) and item 2
exactly as quoted. / "Item 1 only; reword 2" — Approve item 1; give item 2's wording yourself via
Other / notes.

**Selection (verbatim):** "Approve both as drafted"

## Not covered

The five items 43-RESEARCH.md lists as CONTEXT discretion (write order B, package file name, pinned
file location, stop-code names, the five-plan split) were not put as questions and are not ruled here;
they remain discretion under 43-CONTEXT.md.
