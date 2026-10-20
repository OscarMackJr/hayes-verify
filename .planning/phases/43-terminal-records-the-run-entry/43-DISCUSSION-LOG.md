# Phase 43: Terminal Records & the Run Entry - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-20
**Phase:** 43-terminal-records-the-run-entry
**Areas discussed:** What a run executes; Terminal vocabulary; Blocked/failed detail; The -m command

**Relay path.**
- The developer typed "start the phase 43 discussion" in the main session.
- Every question was asked through the orchestrator's own `AskUserQuestion` in the main session, one
  question per call, and no subagent was used.
- Before asking, the orchestrator read the code, the v6.0 research and the Phase 41/42 contexts.
  That reading informed the option text only.

**How to read the selections.**
- An option marked "(Recommended)" was the orchestrator's recommendation. Selecting it is the
  developer's ruling.
- The option descriptions below are abridged from the text as offered.
- There were no free-text notes on any question.

**One correction during the discussion.** The orchestrator's recommended option for D43-04 ("Inject;
resolve in the -m module") missed that the resolver reaches `os.environ` through
`demo1a_git_reader.py:257`, which conflicts with SC5. The orchestrator found this while preparing the
`-m` questions and said so to the developer. It then put the question again, stating that it
revisits the earlier choice, and the developer's second selection supersedes the first one's
resolver half.

---

## Area selection

**Question:** Which areas do you want to discuss for Phase 43 (Terminal Records & the Run Entry)? (multi-select)

| Option | Selected |
|--------|----------|
| Terminal vocabulary | ✓ |
| Blocked/failed detail | ✓ |
| What a run executes | ✓ |
| The -m command | ✓ |

---

## What a run executes

**D43-01. How should a completed run produce its 21-control package?**

| Option | Description | Selected |
|--------|-------------|----------|
| build_document + store publish (Recommended) | Certified build_document writes nothing; the store's exclusive publish writes into runs/<run_id>/, one write path under the Phase 42 gates | ✓ |
| run_fixture into the run dir | demo3 writes through its own certified writer, a second write path | |
| Service builds its own package | Collectors and evaluators called directly, with a new package kind and schema | |

**User's choice:** "build_document + store publish (Recommended)"

**D43-02. "Replays byte for byte from its manifest": the Phase 42 manifest doesn't bind the fixture corpus the run read. How should the corpus be bound?**

| Option | Description | Selected |
|--------|-------------|----------|
| Add a manifest field (Recommended) | fixture_corpus_sha256 in the manifest and its schema; edits the Phase 42 schema, chain builder and submit_request under this ruling | ✓ |
| Bind it in the terminal record | Manifest unchanged; replay reads manifest plus terminal record | |
| A separate inputs record | A new write-once inputs.json beside the manifest | |

**User's choice:** "Add a manifest field (Recommended)"

**D43-03. Phase 44 owns the consumed-authorization ledger (IDEM-03). What does consumption mean in Phase 43's entry?**

| Option | Description | Selected |
|--------|-------------|----------|
| CONSUMED event only (Recommended) | CONSUMED event written; library takes consumed_ids; -m passes an empty set until Phase 44; identical requests already refused by STORE_RECORD_EXISTS; stated as a known limitation | ✓ |
| Derive consumed ids from the store | Scan runs/*/ for CONSUMED events, an interim mechanism | |
| Pull the ledger into Phase 43 | Moves IDEM-03 work out of Phase 44 | |

**User's choice:** "CONSUMED event only (Recommended)"

**D43-04 (first question). A completed run needs real-authority applicability records, but resolving them reaches subprocess, which the run_service_* sweep forbids. How should the entry get them?**

| Option | Description | Selected |
|--------|-------------|----------|
| Inject; resolve in the -m module (Recommended) | Library takes stamped records; -m module outside the run_service_* glob calls launcher.resolve_real_applicability, gate pins its forbidden tops to the resolver's | ✓ |
| Stand-in records only | Yields demo3's TEST_ONLY artifact kind, not a package | |
| Widen the run_service sweep | Edits the Phase 41 SVC-05 gate's forbidden set | |

**User's choice:** "Inject; resolve in the -m module (Recommended)". Its resolver half was superseded
by the second D43-04 question below.

**D43-05. What does the TERM-04 replay prove, and what gets a committed golden?**

| Option | Description | Selected |
|--------|-------------|----------|
| Package + terminal record (Recommended) | Both rebuilt and compared byte for byte; two goldens at fixed injected now and Hayes commit | ✓ |
| Package only | One golden; terminal record not byte-pinned | |
| Package golden + record schema | Terminal record validated by schema and field assertions only | |

**User's choice:** "Package + terminal record (Recommended)"

---

## Terminal vocabulary

**D43-06. Which tokens should the terminal record's terminal_state field use?**

| Option | Description | Selected |
|--------|-------------|----------|
| SEALED / BLOCKED / FAILED (Recommended) | The lifecycle's own final states, one vocabulary | ✓ |
| A separate run_outcome vocabulary | New tokens with a mapping table to lifecycle states | |

**User's choice:** "SEALED / BLOCKED / FAILED (Recommended)"

**D43-07. What does each of the 21 control_accounting rows hold?**

| Option | Description | Selected |
|--------|-------------|----------|
| EVALUATED / NOT_EVALUATED (Recommended) | EVALUATED rows copy the evaluator's outcome untouched; NOT_EVALUATED rows carry reason_code and stopped_at; outside CONTROL_OUTCOMES; profile order from the manifest's control_ids | ✓ |
| NOT_REACHED + opaque outcome | ARCHITECTURE's source_status form | |
| Three accounting states | PITFALLS' EVALUATED / NOT_REACHED / NOT_EVALUATED_BLOCKED | |

**User's choice:** "EVALUATED / NOT_EVALUATED (Recommended)"

**D43-08. Should the terminal record carry counts?**

| Option | Description | Selected |
|--------|-------------|----------|
| No counts; rows only (Recommended) | Exactly 21 rows by schema, ids checked against the manifest; no tally, so no outcome token is spelled | ✓ |
| Evaluated / not-evaluated counts | Two integers summing to 21 | |
| Per-outcome counts keyed from data | FEATURES' tally plus not_evaluated | |

**User's choice:** "No counts; rows only (Recommended)"

**D43-09. What should the terminal record's kind, file and schema be named?**

| Option | Description | Selected |
|--------|-------------|----------|
| RUN_SERVICE_TERMINAL_RECORD (Recommended) | runs/<run_id>/terminal.json, schemas/run_service_terminal_record.schema.json; AA4 schema rejects it | ✓ |
| DEMO4_RUN_TERMINAL_RECORD | Milestone-named kind, same file and schema location | |

**User's choice:** "RUN_SERVICE_TERMINAL_RECORD (Recommended)"

---

## Blocked/failed detail

**D43-10. In Phase 43, which stops are BLOCKED (before CONSUMED) and which are FAILED (after it)?**

| Option | Description | Selected |
|--------|-------------|----------|
| Check inputs, then spend (Recommended) | Input checks run before CONSUMED and BLOCK; build_document onward FAILS | ✓ |
| Consume first, everything FAILS | CONSUMED right after AUTHORIZED; a bad input spends the authorization | |

**User's choice:** "Check inputs, then spend (Recommended)"

**D43-11. What should stopped_at hold in a BLOCKED or FAILED record?**

| Option | Description | Selected |
|--------|-------------|----------|
| Last entered lifecycle state (Recommended) | Derived from the log by current_state; schema ties BLOCKED and FAILED to their three states each | ✓ |
| A gate trail | Ordered gates, each PASSED / REFUSED / NOT_REACHED | |

**User's choice:** "Last entered lifecycle state (Recommended)"

**D43-12. D42-15 requires an SVC_* reason code on BLOCKED and FAILED events. How should a stop raised by demo3, such as FIXTURE_MANIFEST_UNUSABLE, be coded?**

| Option | Description | Selected |
|--------|-------------|----------|
| SVC_ code + cause_code (Recommended) | Closed, complete code-to-state table; cause_code copies the underlying code untouched | ✓ |
| One SVC_ code per underlying code | A larger table tracking demo3's code list | |
| Underlying code directly | Breaks D42-15's pattern; event schema would change | |

**User's choice:** "SVC_ code + cause_code (Recommended)"

**D43-13. TERM-03: a missing source must appear as a named condition, never absent and never PASS or FAIL. How should the record show it?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per-control conditions (Recommended) | EVALUATED rows copy demo3's unresolved_condition untouched; planted missing-source fixtures tested; no second acquisition | ✓ |
| Six per-class source rows | source_accounting per evidence class; needs a second acquisition call | |
| Both | Per-control plus per-class, with the same cost | |

**User's choice:** "Per-control conditions (Recommended)"

**D43-14. Do you adopt this field list for RUN_SERVICE_TERMINAL_RECORD? Every key is required, nulls where a field doesn't apply, with one closed oneOf branch per terminal_state.**

| Option | Description | Selected |
|--------|-------------|----------|
| Adopt as listed (Recommended) | The field list in 43-CONTEXT.md D43-14, shown as a preview | ✓ |
| Adopt, drop sealed_at_utc | No instant in the record | |
| Adopt, add authorization_id | Plus the run authorization id | |

**User's choice:** "Adopt as listed (Recommended)", with the preview selected as shown in D43-14.

---

## The -m command

**D43-04 (second question, revisits the first). Resolving real EMS authority reaches os.environ through the certified git reader (demo1a_git_reader.py:257), so the -m module's closure can't meet SC5's "reads no environment variable" if it resolves. How should this be handled? (This revisits your earlier "Inject; resolve in the -m module" choice.)**

| Option | Description | Selected |
|--------|-------------|----------|
| Pinned committed records (Recommended) | Resolve once at the confirmed pin, commit one file with a pinned sha256; -m reads only that file; a test re-resolves through the launcher and asserts byte equality; the -m module is run_service_* under the existing sweeps; replaces the earlier selection | ✓ |
| Resolver; narrow SC5's env clause | Keep resolving; -m gate allows exactly the git reader's allowlisted child-git env rebuild; ROADMAP unchanged | |
| Resolver; amend SC5 in ROADMAP | As above, with the SC5 wording edited | |

**User's choice:** "Pinned committed records (Recommended)"

**D43-15. Which new src modules should Phase 43 add?**

| Option | Description | Selected |
|--------|-------------|----------|
| terminal (pure) + entry (Recommended) | run_service_terminal.py pure; run_service_entry.py impure with run(...) and main(); tripwire 56 → 57 → 58 | ✓ |
| terminal + entry + command | A thin third run_service_command.py; tripwire 56 → 59 | |
| One run_service_entry module | Builders and orchestration together; no pure closure | |

**User's choice:** "terminal (pure) + entry (Recommended)"

**D43-16. Where do the command's inputs come from, given that it reads no clock, no environment and no git?**

| Option | Description | Selected |
|--------|-------------|----------|
| All explicit flags (Recommended) | --request, --authorization, --fixture-dir, --store-root, --repository-root, --now, --hayes-commit; nothing from __file__, cwd, clock or git | ✓ |
| Flags, but read the clock | now from the system clock when --now is absent | |

**User's choice:** "All explicit flags (Recommended)"

**D43-17. Do you adopt this exit-code table and JSON envelope? The codes are disjoint from 2, 6-14 and 20-27 in use elsewhere, and 0 keeps its usual meaning.**

| Option | Description | Selected |
|--------|-------------|----------|
| Adopt as listed (Recommended) | 0 / 30-35 and the envelope in 43-CONTEXT.md D43-17, shown as a preview | ✓ |
| Fewer codes | 0, 30 for any sealed stop, 31 for everything else | |

**User's choice:** "Adopt as listed (Recommended)", with the preview selected as shown in D43-17.

---

## Area-transition and closing questions

- After each area, the developer chose "Next area" each time it was offered.
- At the end, the question was "We've covered all four areas: execution, vocabulary, blocked/failed
  detail and the -m command. Which gray areas remain unclear?" The developer selected "I'm ready for
  context".

## Claude's Discretion

These were named in the closing question:
- the exact SVC code names;
- the location of the pinned-records file;
- the package file name;
- the plan split.

`43-CONTEXT.md` adds one more: the event write order around the package publish, bounded by D42-14.

## Deferred Ideas

- the consumed-authorization ledger (Phase 44);
- per-class source rows (not selected);
- resolving inside the -m command (superseded).
