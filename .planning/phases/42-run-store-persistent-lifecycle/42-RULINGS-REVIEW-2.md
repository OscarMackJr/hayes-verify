# Phase 42 — round-2 review rulings (R2-WR42-01..04) and the full-suite decision

Recorded 2026-10-19. Each selection below was made by the developer at the orchestrator's own
AskUserQuestion, one question per call. Source report: `42-REVIEW-2.md` (commit 9335ec9598); the
items are the five pending entries of `42-HUMAN-UAT.md` (commit 84c050d22f). Info items in
42-REVIEW-2.md were not asked about and carry no ruling.

## Q1, header "R2-WR42-02" (verbatim)

**Question:** R2-WR42-02: the test that checks the store never deletes or overwrites a record misses
two simple forms: `from os import unlink as kill` followed by `kill(p)`, and `os.renames(p, q)`. Added
to the store, both still pass the test, and this decides SC3. How should it be closed?

**Options offered:** "Fix now, test-only (Recommended)" / "Accept as a threat row" / "Defer to a later
phase"

**Selection (verbatim):** "Fix now, test-only (Recommended)"

Meaning of the selected option as offered: A small gap plan teaches the test to recognise imported or
renamed os functions and the os.renames form, with a planted example of each that must fail. No source
changes. SC3 stays unverified until the fix lands, then gets verified again.

## Q2, header "R2-WR42-01" (verbatim)

**Question:** R2-WR42-01: the store checks for links before it writes, not after. A junction swapped in
between that check and the write let append_event report success while 0004-CONSUMED.json landed under
evidence/swapped. How should it be closed?

**Options offered:** "Accept, like T-42-07 (Recommended)" / "Fix: add a check after writing" / "Defer
to a later phase"

**Selection (verbatim):** "Accept, like T-42-07 (Recommended)"

Meaning of the selected option as offered: Add an 'accept' threat row: it needs someone actively
racing the store on the same machine, which is the concurrency risk you already accepted under
T-42-07. The docstrings will say so. No code change.

## Q3, header "R2-WR42-03" (verbatim)

**Question:** R2-WR42-03: the public write_manifest checks only that a manifest is correctly shaped,
not that it matches a real request. A correctly shaped manifest with a changed commit_sha and target,
written under a real run id, makes the genuine submit_request fail with STORE_RECORD_EXISTS. How should
it be closed?

**Options offered:** "Make write_manifest private (Recommended)" / "Bind it to request +
authorization" / "Accept, fix the docstring only"

**Selection (verbatim):** "Make write_manifest private (Recommended)"

Meaning of the selected option as offered: Rename it _write_manifest so the only public way in is
submit_request, which builds the manifest from the request itself. Fix the docstring at
run_service_store.py:531-532 and update the tests that call it. No new error codes.

## Q4, header "R2-WR42-04" (verbatim)

**Question:** R2-WR42-04: the manifest schema accepts some manifests that the code's own check
refuses: authority_blob = "1"*40, and a run_id that doesn't match its request digest. Your WR42-04
ruling named only ems_commit. How should it be handled?

**Options offered:** "Pin blob; declare run_id code-only (Recommended)" / "Declare both
code-stricter" / "Accept as is"

**Selection (verbatim):** "Pin blob; declare run_id code-only (Recommended)"

Meaning of the selected option as offered: Pin authority_blob in the schema with a const, the same way
ems_commit is pinned. The run_id/digest match can't be written in JSON Schema, so record that the
code's check is stricter and name the test that enforces it. Add agreement tests for both.

## Q5, header "Full suite" (verbatim)

**Question:** Full suite: should the governed six-shard suite (about 5.5 h, run in the background) run
before Phase 42 is marked Complete? 42-VALIDATION.md:33 places it before verify-work. The last
phase-gate sweep read 4 failed / 1726 passed, all 4 expected, with no errors.

**Options offered:** "Run it after the fixes (Recommended)" / "Phase-gate sweep only" / "Defer to the
milestone close"

**Selection (verbatim):** "Run it after the fixes (Recommended)"

Meaning of the selected option as offered: Make the R2 fixes, review them again, then run all six
shards once over the final tree before the final verification. It is the only thing that catches the
sweeps that run only in the full suite, such as the reserved-name sweep that tripped CR42-01's helper.
