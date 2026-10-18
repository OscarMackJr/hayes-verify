# Phase 41: Run Request Contract & Pure Lifecycle Core - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-17
**Phase:** 41-run-request-contract-pure-lifecycle-core
**Areas discussed:** Request identity & fields, Authorization record & checks, Lifecycle state
vocabulary, Modules, tripwire & pins

**Relay path.** The developer typed `/gsd-discuss-phase 41` in the main session. Every question was
asked through the orchestrator's own `AskUserQuestion` in the main session, one question per call. No
subagent sat between any question and its answer. A read-only Explore subagent scouted the code before
the questions were asked, and its findings informed the option text only. An option marked
"(Recommended)" was the orchestrator's recommendation; a selection of it is the developer's ruling.
Option descriptions below are abridged from the text as offered. Free-text notes: none, on any
question.

---

## Area selection

**Question:** Which areas do you want to discuss for Phase 41 (Run Request Contract & Pure Lifecycle Core)? (multi-select)

| Option | Selected |
|--------|----------|
| Request identity & fields | ✓ |
| Authorization record & checks | ✓ |
| Lifecycle state vocabulary | ✓ |
| Modules, tripwire & pins | ✓ |

---

## Request identity & fields

### Q1 — How should a run request's identity be derived? (→ D41-01)

| Option | Description | Selected |
|--------|-------------|----------|
| Digest only (Recommended) | Full sha256 of the canonical JSON of one declared decision-input tuple (the five bound fields plus the requested profile/control set), with no volatile field | ✓ |
| Key + digest | Caller-supplied request_key plus a computed digest; same key with a different digest is refused (IDEMPOTENCY_KEY_CONFLICT) | |
| Composite readable id | Identity assembled from readable parts, e.g. repository + SHA prefix + authorization id | |

**Developer's selection (verbatim):** "Digest only (Recommended)"

### Q2 — May the run_id be a truncated form of the request digest? (→ D41-02)

| Option | Description | Selected |
|--------|-------------|----------|
| Full digest, no truncation (Recommended) | run_id carries the full 64-hex digest | ✓ |
| Truncated display id | "SVC-" + 16 hex, with the full digest stored beside it and compared | |
| Defer to Phase 42 | Phase 41 fixes only the digest; the run_id format is ruled with the store layout | |

**Developer's selection (verbatim):** "Full digest, no truncation (Recommended)"

### Q3 — What is the request's 'EMS authority pin' field? (→ D41-03)

| Option | Description | Selected |
|--------|-------------|----------|
| The full triple (Recommended) | Closed object {ems_commit, authority_path (const), authority_blob}; each missing or empty sub-field has its own code; a mismatch is refused | ✓ |
| Commit only | One 40-hex string; the path and blob stay as code constants | |
| Single digest of the triple | One sha256 over the canonical triple | |

**Developer's selection (verbatim):** "The full triple (Recommended)"

### Q4 — How do the profile digest and the requested control set relate in the request? (→ D41-04)

| Option | Description | Selected |
|--------|-------------|----------|
| Digest + explicit control list (Recommended) | profile_digest must equal 347364b8…; the list must equal the 21 ids exactly; two distinct codes | ✓ |
| Digest only | Control set implied by the approved profile; one check, one code | |
| Digest + list + class names | Adds the six class names; three codes | |

**Developer's selection (verbatim):** "Digest + explicit control list (Recommended)"

**Continue check:** "Next area" (offered: Next area / More questions)

---

## Authorization record & checks

### Q5 — What does a run authorization look like? (→ D41-05)

| Option | Description | Selected |
|--------|-------------|----------|
| New closed record, aa4-shaped (Recommended) | New run_service_authorization schema with its own record_kind; id with a pattern, window, scope {repository, SHA, profile digest}; out of scope = scope differs from the request | ✓ |
| Reuse aa4 schema as-is | aa4_one_run_authorization.json: no scope fields, single control_id, kind trips discovery item 14 | |
| Minimal: id + expiry only | Leaves 'out of scope' with nothing to compare | |

**Developer's selection (verbatim):** "New closed record, aa4-shaped (Recommended)"

### Q6 — When a request or authorization has several defects at once, what does the check return? (→ D41-06)

| Option | Description | Selected |
|--------|-------------|----------|
| First match, ordered chain (Recommended) | One code from an ordered (CODE, predicate) chain, the demo3_fixture_run pattern; order: request schema, profile, authorization | ✓ |
| All applicable codes | Every applicable code, as aa4 evaluate_run_authorization does | |
| First match per stage | Up to three codes, one per failing stage | |

**Developer's selection (verbatim):** "First match, ordered chain (Recommended)"

### Q7 — How are time and expiry handled in the pure authorization check? (→ D41-07)

| Option | Description | Selected |
|--------|-------------|----------|
| Injected now; bad window = malformed (Recommended) | `now` is one UTC string argument; a missing or unparseable window is MALFORMED; outside the window is EXPIRED; one code covers both 'not yet valid' and 'past' | ✓ |
| Injected now; separate not-yet-valid code | Adds a NOT_YET_VALID code (six authorization codes) | |
| Absent expiry = expired | Pitfall 11: a missing expiry is EXPIRED rather than MALFORMED | |

**Developer's selection (verbatim):** "Injected now; bad window = malformed (Recommended)"

### Q8 — What shape is the ledger-state input for 'already consumed'? (→ D41-08)

| Option | Description | Selected |
|--------|-------------|----------|
| Set of consumed authorization ids (Recommended) | A frozenset of consumed authorization_id strings; Phase 44 decides how it is read | ✓ |
| Mapping id → consuming request digest | Lets Phase 44 tell a same-request duplicate apart from another request | |
| Optional consumed_by string | consumed_by: str or None for this one authorization | |

**Developer's selection (verbatim):** "Set of consumed authorization ids (Recommended)"

**Continue check:** "Next area" (offered: Next area / More questions)

---

## Lifecycle state vocabulary

### Q9 — Which lifecycle state set should the pure transition table declare? (→ D41-09)

| Option | Description | Selected |
|--------|-------------|----------|
| Consumption explicit (Recommended) | RECEIVED → VALIDATED → AUTHORIZED → CONSUMED → ACQUIRING → EVALUATING → SEALED, plus BLOCKED and FAILED; SEALED, not COMPLETED | ✓ |
| ARCHITECTURE set | REQUESTED → VALIDATED → AUTHORIZED → ACQUIRING → EVALUATING → SEALED, plus BLOCKED and FAILED; consumption as an event | |
| FEATURES set | Adds SEALING and ends at COMPLETED (contains COMPLETE, a success-shaped word) | |

**Developer's selection (verbatim):** "Consumption explicit (Recommended)"

### Q10 — Where may BLOCKED and FAILED be entered from? (→ D41-10)

| Option | Description | Selected |
|--------|-------------|----------|
| Split at consumption (Recommended) | BLOCKED only before CONSUMED; FAILED only from CONSUMED onward | ✓ |
| Either from any non-final | Spend is read from the consumption record, not from the state | |
| Defer meaning to Phase 43 | Both allowed everywhere now, narrowed later (edits the Phase 41 table) | |

**Developer's selection (verbatim):** "Split at consumption (Recommended)"

### Q11 — How does the pure core derive current state from write-once records? (→ D41-11)

| Option | Description | Selected |
|--------|-------------|----------|
| Fold over an event sequence (Recommended) | A pure function folds an ordered tuple from RECEIVED; any illegal step refuses; no status field | ✓ |
| From record presence | State from which write-once records exist; coarser | |
| Both, cross-checked | Fold plus a record-presence check; couples Phase 41 to unruled record kinds | |

**Developer's selection (verbatim):** "Fold over an event sequence (Recommended)"

### Q12 — How should Phase 41 handle the event vocabulary routed to Phase 42? (→ D41-12)

| Option | Description | Selected |
|--------|-------------|----------|
| Transitions named by target state (Recommended) | Table keyed (from_state, to_state); Phase 42 maps each event name to one target state | ✓ |
| Rule event names now | Fixes VALIDATE/AUTHORIZE/CONSUME/… now; takes part of a Phase 42 fork | |
| Provisional names, re-ruled in 42 | A later rename is a pinned edit | |

**Developer's selection (verbatim):** "Transitions named by target state (Recommended)"

**Continue check:** "Next area" (offered: Next area / More questions)

---

## Modules, tripwire & pins

### Q13 — How many new src modules, and how pure is each one? (→ D41-13)

| Option | Description | Selected |
|--------|-------------|----------|
| Two modules (Recommended) | run_service_lifecycle (closure {__future__, typing}) and run_service_request (allowlist {__future__, typing, json, hashlib, re, datetime}, no jsonschema, no I/O; agreement with the schemas proven in tests); tripwire 52→54 | ✓ |
| One module | run_service_core under the wider allowlist; 52→53 | |
| Two, request uses jsonschema | jsonschema's closure must pass the network gate (unverified) | |

**Developer's selection (verbatim):** "Two modules (Recommended)"

### Q14 — How is the module-scope tripwire edit ruled? (→ D41-13)

| Option | Description | Selected |
|--------|-------------|----------|
| Rule it now, exactly two names (Recommended) | This answer is the ruling: 52→54, new set +run_service_lifecycle +run_service_request (17→19), 35 unchanged, docstring paragraph; anything else is a new stop | ✓ |
| Blocking checkpoint in the plan | Full pinned-edit list put to the developer at a blocking checkpoint, as D40-05 did | |
| Both | Rule the bump now, plus a checkpoint for any other pinned edit | |

**Developer's selection (verbatim):** "Rule it now, exactly two names (Recommended)"

### Q15 — How should the SVC-05 pins be made? (→ D41-15)

| Option | Description | Selected |
|--------|-------------|----------|
| Blob map at v6.0 opening (Recommended) | Glob-enumerated set; each working-tree blob equals its blob at the v6.0 opening commit; completeness leg; in-memory planted-drift leg; no literal hash list | ✓ |
| Literal sha256 table | Committed literal hashes, as in ORCHESTRATOR_PINS | |
| git diff --quiet only | One diff command; a planted leg is harder to show | |

**Developer's selection (verbatim):** "Blob map at v6.0 opening (Recommended)"

### Q16 — Which schemas does Phase 41 write? (→ D41-14)

| Option | Description | Selected |
|--------|-------------|----------|
| Request + authorization only (Recommended) | run_service_request and run_service_authorization; manifest, event and terminal wait for Phases 42-43 | ✓ |
| All five now | Pre-empts fields Phases 42-43 rule | |
| Request only | The authorization shape lives only in code | |

**Developer's selection (verbatim):** "Request + authorization only (Recommended)"

---

## Close

**Question:** We've discussed all four areas. Which gray areas remain unclear?
**Options offered:** "I'm ready for context" (unasked details recorded as planner discretion within
the rulings); "Explore more gray areas"
**Developer's selection (verbatim):** "I'm ready for context"

## Claude's Discretion

These items were named in the close question's option text as becoming planner discretion:
- the reason-code prefix and names;
- how the planted "EMS authority supplied as run authorization" case is refused;
- the target repository field form;
- the return shape of the pure functions;
- the test file layout.

## Deferred Ideas

None. Forks routed to later phases stay there: event names (42), terminal fields (43), the
consumption boundary (44).

**Orchestrator-derived fact, not a ruling:** the v6.0 opening commit used by D41-15 is
`ba327723bc234c68ba6e935f6d896cd445424098`. On 2026-10-17, `git diff --stat ba327723bc HEAD` over the
pinned set was empty.

## Planning-time rulings (2026-10-17, /gsd-plan-phase 41)

After research, the orchestrator asked three questions, each by its own AskUserQuestion call in the
main session. No subagent sat between any question and its answer. Options are quoted as offered; the
selection is the developer's.

### P41-01 Tripwire bump step
Question: "D41-13 rules the tripwire end state (len(outside) 52 -> 54, new_since_phase_23 gains
run_service_lifecycle.py and run_service_request.py, outside-new stays 35). The two modules land in
different plans (41-02 lifecycle, 41-03 request), and the tripwire is red in any commit that adds a
module without bumping. How should the bump be made?"
- "Two steps 52->53->54 (Recommended)" -- 41-02 bumps to 53 adding run_service_lifecycle.py; 41-03
  bumps to 54 adding run_service_request.py; one docstring paragraph citing D41-13.
- "One step 52->54 in one plan"

**Selected: "Two steps 52->53->54 (Recommended)"**

### P41-02 Pin set extension
Question: "D41-15's pin set is globbed as aa4_*, demo1a_*, demo1b_*, demo2_*, demo3_* plus
schemas/aa4_sealed_run_record.schema.json (44 files). src/hayes_verify/fixture_package_launcher.py is
Phase 37 certified demo3-layer code (it holds BOUND_AUTHORITY_BLOB) but matches none of those globs,
so SC5 does not pin it as byte-unchanged. Extend the pin set?"
- "Add it by name (Recommended)" -- the five globs plus fixture_package_launcher.py named explicitly
  (45 files); the completeness leg covers the named file too.
- "Keep D41-15 as ruled"

**Selected: "Add it by name (Recommended)"**

### P41-03 Unruled stage-3 inputs
Question: "Stage 3 (authorization) keeps exactly five defect codes: ABSENT, MALFORMED, EXPIRED,
OUT_OF_SCOPE, ALREADY_CONSUMED. Two inputs are unruled: an unparseable injected `now`, and an
authorization record whose id differs from the request's run_authorization_id. How should they
refuse?"
- "Clock code + ABSENT (Recommended)" -- unparseable `now` -> a sixth caller-error code
  SVC_CLOCK_INSTANT_INVALID, checked first and tested as outside the five; id mismatch ->
  SVC_AUTHORIZATION_ABSENT.
- "Fold both into the five"
- "Clock code + OUT_OF_SCOPE"

**Selected: "Clock code + ABSENT (Recommended)"**
