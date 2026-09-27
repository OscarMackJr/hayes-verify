# Phase 28: W1 Diagnosis & Blocking Ruling - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md. This log preserves the alternatives considered.

**Date:** 2026-09-27
**Phase:** 28-w1-diagnosis-blocking-ruling
**Areas discussed:** Diagnosis reach & EMS pin, Request register handling, Prediction form, Checkpoint packet shape

Every question was asked by the orchestrator's own `AskUserQuestion` call in the main session. "(Recommended)" marks the orchestrator's recommendation, labelled "Agent recommendation" in its description.

---

## Diagnosis reach & EMS pin

| Option | Description | Selected |
|--------|-------------|----------|
| Resolver + fallback (Recommended) | Resolve the 21 profiled controls at the EMS pin with target_classification=None, then apply the profile's outcome_when_authority_absent mapping, naming file:function and code at each step down to UNSUPPORTED | ✓ |
| Resolver only | Stop at the refusal code per control | |
| Also the fixture entry point | Resolver + fallback, plus a cross-check against the fixture entry-point golden; can't use the ruled SHA | |

| Option | Description | Selected |
|--------|-------------|----------|
| Both legs (Recommended) | Leg 1: all 8 facts known, still position 4 (Path C alone moves nothing). Leg 2: an in-memory Hayes-hypothetical rule moves a control past position 4 (Path A is the lever) | ✓ |
| Path C leg only | Prove that classification alone changes nothing; no simulated EMS rule | |
| No counterfactuals | As-published chain only | |

| Option | Description | Selected |
|--------|-------------|----------|
| Pin + recorded HEAD note (Recommended) | Tests at pin 62a8955 only; the record notes, once and dated, whether ../ems HEAD differs and has any non-null rule | ✓ |
| Confirmed pin only | Nothing about later EMS commits | |

**User's choice:** Resolver + fallback; Both legs; Pin + recorded HEAD note.

---

## Request register handling

| Option | Description | Selected |
|--------|-------------|----------|
| No change, proven (Recommended) | Register byte-stable; a new test asserts each of the 21 controls has an EMSREQ-APPLIC-RULES row | ✓ |
| Separate v4.1 addendum | A new addendum file for DEMO-1B-specific requests | |
| Amend the generated register | Change the generator and regenerate; re-pins a DEMO-1A record | |

| Option | Description | Selected |
|--------|-------------|----------|
| Classify + mark non-viable (Recommended) | Keep B as EMS governance; record that the resolver refuses it at position 3 per EMS's requires_explicit_controlled_rule; proven by a counterfactual assertion; not requested | ✓ |
| Drop Path B | Omit it from the table | |
| Keep B as research drafted | Unchanged | |

| Option | Description | Selected |
|--------|-------------|----------|
| Named AST/no-write test (Recommended) | A test inspects the phase's new files for write-capable calls reaching the EMS root | ✓ |
| Code-inspection note only | Would have to be an `accept` threat row | |

**User's choice:** No change, proven; Classify + mark non-viable; Named AST/no-write test.

---

## Prediction form

| Option | Description | Selected |
|--------|-------------|----------|
| Per-control + run-level (Recommended) | Per-control state, code and position, plus per_state_counts, exit code and falsifying conditions | ✓ |
| Per-control only | No run-level figures | |
| Counts only | per_state_counts only | |

| Option | Description | Selected |
|--------|-------------|----------|
| JSON + prose, digest-pinned (Recommended) | Machine-readable JSON plus dated prose; sha256 pinned by a named test | ✓ |
| Prose record only | Compared by hand at Phase 32 | |

| Option | Description | Selected |
|--------|-------------|----------|
| Named commit-order test (Recommended) | The prediction commit is an ancestor of every transport/live-path commit; committed alone | ✓ |
| Recorded commit hashes | git log reading, no test | |

| Option | Description | Selected |
|--------|-------------|----------|
| Before the checkpoint (Recommended) | Committed and pinned before the gate; any later prediction is a new record | ✓ |
| After a 'proceed' ruling | Written only on proceed | |

**User's choice:** Per-control + run-level; JSON + prose, digest-pinned; Named commit-order test; Before the checkpoint.

---

## Checkpoint packet shape

| Option | Description | Selected |
|--------|-------------|----------|
| Measured options, no label (Recommended) | Phase 23/27 style; alternatives with consequences, no recommendation label | ✓ |
| Options + agent recommendation | One option marked "(Recommended)" | |
| Plain yes/no | Binary questions, consequences in prose | |

| Option | Description | Selected |
|--------|-------------|----------|
| Independent (Recommended) | Each asked and recorded separately; partial ruling closes only its item | ✓ |
| Pass-criterion only if proceeding | Second item asked only after "proceed" | |

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 21/23/27 pattern (Recommended) | Packet plus skeleton NOT YET ASKED/NOT YET RULED record; verbatim answers; record committed alone; never auto-approved | ✓ |
| Packet + record in one file | Single file | |

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, stop only at the gate (Recommended) | Run plan → execute → review/gap-close unattended; stop at the blocking checkpoint | ✓ |
| No, pause after planning | Stop for plan review | |

**User's choice:** Measured options, no label; Independent; Phase 21/23/27 pattern; Yes, stop only at the gate.

---

## Claude's Discretion

- File naming and the diagnosis record's location
- The JSON shape of the prediction
- Gate option labels and consequence text (no recommendation labels; pinned by a test)
- How the AST test enumerates the phase's new files

## Deferred Ideas

None. The discussion stayed within the phase scope.
