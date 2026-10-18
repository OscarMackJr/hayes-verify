# Phase 42: Run Store & Persistent Lifecycle - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-18
**Phase:** 42-run-store-persistent-lifecycle
**Areas discussed:** Store root & refusals; Layout, writes, modules; Event vocabulary & chain;
Manifest & journal

**Relay path.** The developer typed `/gsd-discuss-phase 42` in the main session. Every question was
asked through the orchestrator's own `AskUserQuestion` in the main session, one question per call. No
subagent was used in this discussion. The orchestrator read the code and the v6.0 research before
asking, and that reading informed the option text only.

An option marked "(Recommended)" was the orchestrator's recommendation, and a selection of it is the
developer's ruling. The option descriptions below are abridged from the text as offered. There were no
free-text notes on any question.

---

## Area selection

**Question:** Which areas do you want to discuss for Phase 42 (Run Store & Persistent Lifecycle)? (multi-select)

| Option | Selected |
|--------|----------|
| Store root & refusals | ✓ |
| Layout, writes, modules | ✓ |
| Event vocabulary & chain | ✓ |
| Manifest & journal | ✓ |

---

## Store root & refusals

**D42-01. Which store roots should the run store refuse?**

| Option | Description | Selected |
|--------|-------------|----------|
| Protected + planning + repo root (Recommended) | evidence/ and generated/ (any spelling, as demo3), plus .planning/, the repository root itself, and a link/junction root | ✓ |
| Anywhere in the repository | Any root inside the working tree except the gitignored .pytest-temp/ | |
| Same as demo3 only | evidence/, generated/ and links only | |

**User's choice:** "Protected + planning + repo root (Recommended)"

**D42-02. Must the store root already exist, or may the store create it?**

| Option | Description | Selected |
|--------|-------------|----------|
| Must exist, never created (Recommended) | Missing root refused with its own code, as demo3's OUTPUT_ROOT_ABSENT | ✓ |
| Created if missing | mkdir parents after the protected-tree checks pass | |

**User's choice:** "Must exist, never created (Recommended)"

**D42-03. How should the store get the protected-tree identity walk that demo3_fixture_run already has?**

| Option | Description | Selected |
|--------|-------------|----------|
| Copy the pattern (Recommended) | Re-implement in the store module, extended with .planning/ and the repo root; keeps the closure free of jsonschema and the collector chain | ✓ |
| Import output_refusal | Call demo3_fixture_run.output_refusal and add the two extra checks; the store's closure then includes demo3's import chain | |

**User's choice:** "Copy the pattern (Recommended)"

**D42-04. How does the store know where the repository is?**

| Option | Description | Selected |
|--------|-------------|----------|
| Injected argument (Recommended) | repository_root a required keyword argument; tests pass the real root for refusals and a fake repo under tmp_path otherwise | ✓ |
| Derived from the package | From __file__; tests cannot fake a repo and a shadowing worktree (T-1-28) changes the answer | |

**User's choice:** "Injected argument (Recommended)"

**Continue?** "Next area"

---

## Layout, writes, modules

**D42-05. What on-disk layout should the store use under the root?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per-run directory (Recommended) | runs/<run_id>/manifest.json, runs/<run_id>/events/0001-<EVENT>.json; journal/ at the root | ✓ |
| Flat files by run id | <root>/<run_id>.manifest.json, <root>/<run_id>.events/, <root>/journal.* | |

**User's choice:** "Per-run directory (Recommended)"

**D42-06. How should each record file be written?**

| Option | Description | Selected |
|--------|-------------|----------|
| mkstemp + fsync + os.link (Recommended) | The repository's atomic publish idiom; no partial file under a final name; copied as a pattern | ✓ |
| Plain exclusive open ('x') | Simpler; a crash mid-write can leave a truncated file under the final name | |

**User's choice:** "mkstemp + fsync + os.link (Recommended)"

**D42-07. Where should the store get its canonical JSON bytes?**

| Option | Description | Selected |
|--------|-------------|----------|
| run_service_request.canonical_text (Recommended) | One serializer for every run-service digest; no aa4 import | ✓ |
| aa4 serialize_record | Same bytes; the closure enters the aa4 surface | |

**User's choice:** "run_service_request.canonical_text (Recommended)"

**D42-08. Which new src modules should Phase 42 add?**

| Option | Description | Selected |
|--------|-------------|----------|
| Two: pure chain + impure store (Recommended) | run_service_chain.py (pure) and run_service_store.py (impure); tripwire 54 -> 56 | ✓ |
| One: run_service_store.py | Everything impure; tripwire 54 -> 55; no purity gate for the verifier | |
| Three: chain, store, journal | Adds run_service_journal.py; tripwire 54 -> 57 | |

**User's choice:** "Two: pure chain + impure store (Recommended)"

**Continue?** "More questions"

**D42-09. How should the module-scope tripwire move from 54 to 56?**

| Option | Description | Selected |
|--------|-------------|----------|
| Two steps 54->55->56 (Recommended) | P41-01 pattern: each module's commit bumps by one and adds its name; 35 unchanged; one docstring paragraph | ✓ |
| One step 54->56 | Single edit when the second module lands; red between the module commits unless they share one | |

**User's choice:** "Two steps 54->55->56 (Recommended)"

**D42-10. Which new schemas should Phase 42 write?**

| Option | Description | Selected |
|--------|-------------|----------|
| Manifest, event, journal entry (Recommended) | Three closed schemas, each with a builder-agreement test | ✓ |
| Manifest and event only | Journal entry shape enforced by the builder and tests only | |

**User's choice:** "Manifest, event, journal entry (Recommended)"

**Continue?** "Next area"

---

## Event vocabulary & chain

**D42-11. What should the event records be called?**

| Option | Description | Selected |
|--------|-------------|----------|
| Event = state it enters (Recommended) | Event kind is the target state's name; files events/0001-RECEIVED.json; identity map | ✓ |
| Verb names mapped to states | REQUEST_RECEIVED, ... with a declared one-to-one map and a totality test | |

**User's choice:** "Event = state it enters (Recommended)"

**D42-12. What should the first event's 'previous digest' link to?**

| Option | Description | Selected |
|--------|-------------|----------|
| The manifest's digest (Recommended) | Event 0001 cites the manifest's sha256; later events cite their predecessor | ✓ |
| A fixed genesis constant | Proves the log's own order, not which manifest it belongs to | |

**User's choice:** "The manifest's digest (Recommended)"

**D42-13. Should each event carry a timestamp?**

| Option | Description | Selected |
|--------|-------------|----------|
| Injected UTC instant (Recommended) | entered_at_utc from an injected `now`, validated, part of the chained bytes | ✓ |
| No timestamps | Fully deterministic bytes; the log cannot say when anything happened | |

**User's choice:** "Injected UTC instant (Recommended)"

**D42-14. The last event cites the terminal record's digest, but its schema is Phase 43's. How should Phase 42 handle that?**

| Option | Description | Selected |
|--------|-------------|----------|
| Fix the citation field now (Recommended) | Final-state events require terminal_record_sha256, others forbid it; terminal written first; Phase 43 defines the terminal schema | ✓ |
| Pull the terminal schema into 42 | Write run_service_terminal.schema.json now | |
| Terminal cites the last event | Reverse the direction; changes what the roadmap states | |

**User's choice:** "Fix the citation field now (Recommended)"

**Continue?** "More questions"

**D42-16. What should the named chain-verification function return?**

| Option | Description | Selected |
|--------|-------------|----------|
| Every problem, coded (Recommended) | Tuple of (code, seq) findings over the whole log; empty means intact | ✓ |
| First problem only | First finding or None, D41-06 style | |

**User's choice:** "Every problem, coded (Recommended)"

**D42-15. Should BLOCKED and FAILED events carry the reason they ended?**

| Option | Description | Selected |
|--------|-------------|----------|
| Required reason_code (Recommended) | BLOCKED/FAILED require an SVC_* code, others forbid it | ✓ |
| Reason only in the terminal record | Events uniform; reason read from Phase 43's record | |

**User's choice:** "Required reason_code (Recommended)"

**Continue?** "Next area"

(D42-15 and D42-16 are numbered by topic in CONTEXT.md; they were asked in the order shown here.)

---

## Manifest & journal

**D42-17. When does a run come into existence, and where do Phase 41's three refusal stages go?**

| Option | Description | Selected |
|--------|-------------|----------|
| After all three stages pass (Recommended) | Run created only for an accepted request; every stage-1/2/3 refusal is a journal entry; BLOCKED reserved for post-acceptance pre-consumption failures | ✓ |
| After shape and profile pass | Stage-3 refusal creates a run that ends BLOCKED | |
| After shape passes | Profile and authorization refusals create BLOCKED runs | |

**User's choice:** "After all three stages pass (Recommended)"

**D42-18. Which input digests should the manifest bind?**

| Option | Description | Selected |
|--------|-------------|----------|
| Request, authorization, profile, EMS pin, Hayes commit (Recommended) | request_digest and request record sha256, authorization sha256, profile document_sha256, EMS pin, 21 control ids, target + SHA, injected Hayes commit | ✓ |
| Request and authorization only | Smaller; cannot show which Hayes code ran | |
| Add schema digests too | Also the sha256 of each run_service_* schema file | |

**User's choice:** "Request, authorization, profile, EMS pin, Hayes commit (Recommended)"

**D42-19. What form should the rejected-request journal take?**

| Option | Description | Selected |
|--------|-------------|----------|
| One file per entry, chained (Recommended) | journal/000001-<reason_code>.json, atomic exclusive publish, each citing the previous entry; verifier with coded findings | ✓ |
| One append-only file | Single append-mode file; rewrite detectable only by a chain or checksum | |

**User's choice:** "One file per entry, chained (Recommended)"

**D42-20. What should a journal entry record about the refused request?**

| Option | Description | Selected |
|--------|-------------|----------|
| Code, digest, time; no body (Recommended) | Reason code, stage, sha256 of canonical_text, authorization id when well-formed, injected time; body never stored | ✓ |
| Full request body too | Self-explanatory, but persists whatever a caller sent | |

**User's choice:** "Code, digest, time; no body (Recommended)"

**Continue?** "Next area"

---

**Closing question:** "We've discussed store root, layout/writes/modules, events and chain, and
manifest and journal. Which gray areas remain unclear?" — **"I'm ready for context"**

## Claude's Discretion

- The names of the refusal, chain and journal finding codes.
- The journal genesis constant.
- The sequence-number width.
- The read-back API shape.
- The plan split and wave order, within the constraints in CONTEXT.md.

## Deferred Ideas

- Repository URL canonicalisation, deferred to Phase 44 by WR41-02.
- Schema-file digests in the manifest, offered and not selected.
