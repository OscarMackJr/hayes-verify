# Phase 44: Idempotency, Single Use, Resume & Crash Matrix - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-24
**Phase:** 44-idempotency-single-use-resume-crash-matrix
**Areas discussed:** Consumption boundary; Duplicate handling; Resume rules; Crash matrix & recovery

**Relay path.**
- The developer typed `/gsd-discuss-phase 44` in the main session.
- Every question was asked through the orchestrator's own `AskUserQuestion` in the main session, one
  question per call, and no subagent was used.
- Before asking, the orchestrator read the code (`run_service_request.py`, `run_service_store.py`,
  `run_service_entry.py`), the v6.0 start rulings and the Phase 41/42/43 contexts. That reading
  informed the option text only.
- Before the area selection, the orchestrator listed what it was carrying forward, including the
  D41-01 identity model, which was therefore not asked again.

**How to read the selections.**
- An option marked "(Recommended)" was the orchestrator's recommendation. Selecting it is the
  developer's ruling.
- The option descriptions below are abridged from the text as offered.
- There were no free-text notes on any question.

**Pinned-assertion sites (D44-17).** Before asking D44-17, the orchestrator located the three sites by
grep and told the developer so, together with the rule that any other site a plan finds is a new
developer stop.

---

## Area selection

**Question:** Which areas do you want to discuss for Phase 44 (Idempotency, Single Use, Resume & Crash Matrix)? (multi-select)

| Option | Selected |
|--------|----------|
| Consumption boundary | ✓ |
| Duplicate handling | ✓ |
| Resume rules | ✓ |
| Crash matrix & recovery | ✓ |

---

## Consumption boundary

### D44-01 — What record proves a run authorization has been consumed?

| Option | Description | Selected |
|--------|-------------|----------|
| Ledger record by auth id (Recommended) | Write-once `<store_root>/consumed/<authorization_id>.json` via the exclusive os.link; a second consumption fails by name whichever run_id tries it | ✓ |
| CONSUMED event only | Keep D43-03; at-most-once across runs rests on identity + scope binding | |

### D44-02 — Order of the ledger record and the CONSUMED event; which is the boundary?

| Option | Description | Selected |
|--------|-------------|----------|
| Ledger first, it is the boundary (Recommended) | A crash between them reads as spent; it can lose a run, never double-spend | ✓ |
| CONSUMED event first | Recovery must scan every run's events to rebuild consumed_ids | |

### D44-03 — Where does consumed_ids come from?

| Option | Description | Selected |
|--------|-------------|----------|
| Store reads its ledger (Recommended) | New store read builds the frozenset from consumed/; run() keeps its argument | ✓ |
| Ledger read inside run() | Drop the argument; changes the pinned run() signature (developer stop) | |

### D44-04 — What does a ledger record hold?

| Option | Description | Selected |
|--------|-------------|----------|
| Minimal closed record (Recommended) | record_kind, schema_version, authorization_id, run_id, manifest_sha256, consumed_at_utc; unchained | ✓ |
| Chained like the journal | Adds previous_sha256 and a verifier | |
| You decide | Planner discretion inside the closed-schema rule | |

**Continue check:** "Next area".

---

## Duplicate handling

### D44-05 — Where does the duplicate check sit relative to request evaluation?

| Option | Description | Selected |
|--------|-------------|----------|
| Before evaluation (Recommended) | After stage 1, an existing runs/<run_id>/ takes the duplicate path; nothing journaled | ✓ |
| After evaluation (status quo) | A consumed or expired duplicate would be journaled, which is a new record | |

### D44-06 — A duplicate's authorization bytes differ from the manifest's binding. What happens?

| Option | Description | Selected |
|--------|-------------|----------|
| Return existing, ignore auth (Recommended) | Identity is the request alone; the supplied authorization is not read | ✓ |
| Refuse on mismatch | New SVC code; duplicate depends on something outside the identity | |

### D44-07 — What does a duplicate of a sealed run return, with which exit code?

| Option | Description | Selected |
|--------|-------------|----------|
| Same answer, new submission token (Recommended) | Existing fields, submission e.g. RUN_EXISTS, the original exit 0/30/31 | ✓ |
| Distinct exit code | e.g. 36 DUPLICATE regardless of outcome | |

### D44-08 — Does the duplicate path verify the stored run first?

| Option | Description | Selected |
|--------|-------------|----------|
| Verify read-only (Recommended) | verify_chain + citation checks; not intact gives STORE_LOG_NOT_INTACT, exit 33 | ✓ |
| Return as read | No chain check | |

**Continue check:** "Next area".

---

## Resume rules

### D44-09 — How is resume triggered?

| Option | Description | Selected |
|--------|-------------|----------|
| Implicit on resubmission (Recommended) | The same command continues an unsealed, unconsumed run; no new flag | ✓ |
| Explicit --resume / resume() | Plain resubmission refused with a needs-resume code | |

### D44-10 — A bound input has changed at resume. What happens to the run?

| Option | Description | Selected |
|--------|-------------|----------|
| Seal BLOCKED with a drift code (Recommended) | New SVC code, differing binding as cause; nothing consumed; final (Q10) | ✓ |
| Refuse, write nothing | Run stays at AUTHORIZED while drift lasts | |

### D44-11 — Is the authorization re-checked at resume time?

| Option | Description | Selected |
|--------|-------------|----------|
| Re-check at resume now (Recommended) | Closed window or ledger hit seals BLOCKED with the existing code | ✓ |
| Honour acceptance time | Could consume after the window closed | |

### D44-12 — Which pre-consumption states are resumable?

| Option | Description | Selected |
|--------|-------------|----------|
| Any pre-consumption state (Recommended) | Append the missing RECEIVED/VALIDATED/AUTHORIZED, then continue | ✓ |
| Only from AUTHORIZED | Shorter runs sealed BLOCKED as incompletely opened | |

**Continue check:** "Next area".

---

## Crash matrix & recovery

### D44-13 — Next invocation on a run with a ledger record but no terminal record?

| Option | Description | Selected |
|--------|-------------|----------|
| Seal FAILED, no re-run (Recommended) | New interrupted SVC code; append CONSUMED first if missing; no re-acquisition | ✓ |
| Refuse, leave for a human | Conflicts with SC5 | |

### D44-14 — A late crash leaves package.json or terminal.json without what follows. What then?

| Option | Description | Selected |
|--------|-------------|----------|
| Finish from what is durable (Recommended) | Append the final event citing an existing terminal; re-verify an orphan package by rebuild, then SEALED or FAILED | ✓ |
| Always seal FAILED interrupted | Fails when the terminal record already exists; FAILED beside a good package | |

### D44-15 — The crash-point set and its completeness test

| Option | Description | Selected |
|--------|-------------|----------|
| Both sides of every publish (Recommended) | Before and after each os.link, ~22 rows; completeness counted from a clean run; stray temp ignored, never deleted | ✓ |
| After-link only | ~11 rows; temp-only state never asserted | |

### D44-16 — Crash simulation and the "counting fixture transport"

| Option | Description | Selected |
|--------|-------------|----------|
| In-process crash + counting seam (Recommended) | Test-only BaseException at the publish seam; counting stand-in at build_document | ✓ |
| Real process kill | Subprocess plus sentinel hook in shipped code | |

**Continue check:** "More questions (Recommended)". The question named the three remaining items: the pinned Phase 43 tests, module placement and tripwire, and exit-code mapping.

### D44-17 — May Phase 44's plans supersede the three pinned Phase 43 assertions?

| Option | Description | Selected |
|--------|-------------|----------|
| Authorize exactly these three (Recommended) | test_run_service_entry.py:645-646 and :1073-1074; replace test_run_service_command.py::test_the_command_passes_an_empty_consumed_set; T-43-12/52 tests at :1096/:1131/:1155 byte-unchanged; any other site is a new stop | ✓ |
| Stop at planning | Planner lists every site and stops for a ruling | |

### D44-18 — Where does the new code live?

| Option | Description | Selected |
|--------|-------------|----------|
| One new pure module (Recommended) | run_service_recovery.py with a total next-action table; tripwire 58 → 59 | ✓ |
| No new module | Logic in run_service_entry; tripwire stays 58 | |

### D44-19 — Does the D43-17 exit-code table change?

| Option | Description | Selected |
|--------|-------------|----------|
| No new exit codes (Recommended) | New outcomes map onto 30/31/33 and the original codes | ✓ |
| Add a recovery exit code | e.g. 36; edits a pinned table (developer stop) | |

---

## Closing

**Question:** We've covered the consumption boundary, duplicates, resume, and the crash matrix with its pinned tests, modules and exit codes. Are any gray areas still unclear?
**Selection:** "I'm ready for context"

## Claude's Discretion
- Names of the new SVC codes, ledger store codes, the submission token and the recovery actions.
- Consumption-record schema field names and `$id`, within D44-04.
- The recovery table's state encoding, provided it is pure and total.
- Plan count and waves.

## Deferred Ideas
- Concurrent invocations on one store (not discussed).
- The non-selected options listed in CONTEXT.md § Deferred Ideas.
