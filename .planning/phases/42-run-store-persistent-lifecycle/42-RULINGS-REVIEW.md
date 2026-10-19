# Phase 42 — code review rulings (CR42-01, CR42-02, WR42-01..05)

Recorded 2026-10-18. Each selection below was made by the developer at the orchestrator's own
AskUserQuestion, one question per call, after the orchestrator reproduced both Criticals by code
inspection (`run_service_store.py:291` is the only link check and covers the root alone; lines 457
and 578 create `runs/<id>/events` and `journal/` unchecked; `verify_chain` reads neither the
manifest's content nor any event's `run_id`). Source report: `42-REVIEW.md` (commit 5ab388ef63).
Info items IN42-01..06 were not asked about and carry no ruling.

## Q1, header "CR42-01" (verbatim)

**Question:** CR42-01 (Critical): the store only checks that the store ROOT is not a link. A junction
placed at <store_root>/runs or <store_root>/journal pointing into evidence/ makes submit_request
write records there, and no test plants such a link. How should it be closed?

**Options offered:** "New code, fix now (Recommended)" / "Reuse STORE_ROOT_IS_A_LINK" / "Defer to a
later phase"

**Selection (verbatim):** "Reuse STORE_ROOT_IS_A_LINK"

Meaning of the selected option as offered: same check below the root (every path component from the
store root down to the record: runs, <run_id>, events, journal), but raise the existing
STORE_ROOT_IS_A_LINK code instead of adding a new one.

## Q2, header "CR42-02" (verbatim)

**Question:** CR42-02 (Critical): verify_chain never ties the event log to its manifest. Non-manifest
bytes, events carrying another run's run_id, mixed run_ids in one chain, and verify_chain(None, ())
all return (). append_event/read_run never check that the manifest names the directory's run id, so
copying runs/A/ to runs/B/ verifies clean and can be extended. How should it be closed?

**Options offered:** "New code, fix now (Recommended)" / "Fix, reuse existing codes" / "Defer to a
later phase"

**Selection (verbatim):** "New code, fix now (Recommended)"

Meaning of the selected option as offered: verify_chain requires the manifest to parse as a canonical
manifest (else CHAIN_MANIFEST_MISMATCH, also when events is empty) and every event's run_id to equal
the manifest's run_id (new Final[str] CHAIN_RUN_MISMATCH at that event's position); the store also
refuses when the manifest's run_id differs from the directory name (via STORE_LOG_NOT_INTACT).
Planted-control tests for each probe case.

## Q3, header "Warnings" (verbatim, multi-select)

**Question:** Which of the five warnings should the same gap plan fix? Any warning you leave
unselected is recorded as open (not fixed, not accepted) for a later disposition. WR42-02 and WR42-04
fixes would reuse existing codes only (no new codes beyond the two you ruled).

**Options offered:** "WR42-01 write_manifest" / "WR42-02 repository_root" / "WR42-03 no-delete gate" /
"WR42-04/05 schemas, OSError"

**Selection (verbatim):** "WR42-01 write_manifest, WR42-02 repository_root, WR42-03 no-delete gate,
"WR42-04/05 schemas, OSError""

Meaning of each selected option as offered:
- WR42-01: validate the manifest's content against manifest_for's shape/schema before publishing.
- WR42-02: refuse unless repository_root is an existing directory containing .git, reusing
  STORE_ROOT_UNDER_PROTECTED_TREE.
- WR42-03: extend the R42-01 AST gate to globals()['_remove_temporary'](path), getattr(os,'unlink'),
  an aliased os.unlink and os.ftruncate, each as a planted control.
- WR42-04: tighten the manifest schema (repeated/unapproved control ids, wrong ems_commit) and the
  journal schema (stage not matching its reason code), with agreement tests.
- WR42-05: wrap read errors in StoreRefusedError (code fixed by Q4).

## Q4, header "WR42-05 code" (verbatim)

**Question:** WR42-05 clarification: you ruled no new codes beyond STORE_ROOT_IS_A_LINK reuse and
CHAIN_RUN_MISMATCH. Which existing code should a read failure (e.g. a directory named
events/0009-X.json makes read_run raise PermissionError) be wrapped in?

**Options offered:** "STORE_LOG_NOT_INTACT (Recommended)" / "STORE_WRITE_FAILED" / "New
STORE_READ_FAILED"

**Selection (verbatim):** "STORE_LOG_NOT_INTACT (Recommended)"

Meaning of the selected option as offered: an unreadable record under runs/<id>/events or journal/
means the log cannot be shown intact; journal reads use STORE_JOURNAL_NOT_INTACT. No new code.
