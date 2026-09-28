# Phase 29: Live Contracts (Schema Widening) - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-28
**Phase:** 29-live-contracts-schema-widening
**Areas discussed:** Certification impact, Marker & live package, Target tuple refs, Contract review gate

Each question was asked by the orchestrator's own AskUserQuestion in the main session. Selections
are verbatim; no free-text notes were given. Option labels carrying "(Recommended)" were the
orchestrator's recommendation, shown to the developer as such.

---

## Certification impact

| Option | Description | Selected |
|--------|-------------|----------|
| Separate demo1b schemas (Recommended) | Leave the demo1a schemas and demo1a_contracts.py byte-identical; add new demo1b live schemas | ✓ |
| Widen in place, re-certify | Edit the demo1a schemas (closed oneOf), then a dated superseding re-certification (R27-01 pattern) | |
| You decide | Research/planning picks | |

**User's choice:** "Separate demo1b schemas (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Mirror, differ only in marker (Recommended) | demo1b package = demo1a shape field for field except declared paths; a structural-equality test | ✓ |
| Independent live schema | Designed on its own terms, no equality test | |

**User's choice:** "Mirror, differ only in marker (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Leave demo1a untouched (Recommended) | No description edit; demo1b descriptions cite demo1a | ✓ |
| Edit descriptions, re-certify | Prose-only change, with a re-certification | |

**User's choice:** "Leave demo1a untouched (Recommended)"

---

## Marker & live package

| Option | Description | Selected |
|--------|-------------|----------|
| live_github_api: (Recommended) | Names the kind and the channel; closed, one exact prefix, same rules as fixture: | ✓ |
| live: | Short, channel-neutral | |
| github: | Channel only | |

**User's choice:** "live_github_api: (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| One marker for both (Recommended) | Repository and platform records share live_github_api:; the path distinguishes them | ✓ |
| Two markers now | Separate repo/platform markers | |

**User's choice:** "One marker for both (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| By schema, both ways (Recommended) | Each schema admits only its own marker; negative controls both ways | ✓ |
| Schema plus a code gate | Also a Python validator | |

**User's choice:** "By schema, both ways (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| DEMO1B_LIVE_ASSESSMENT_PACKAGE (Recommended) | Distinct package_kind; schema_version 1.0.0 | ✓ |
| You decide | Planning picks | |

**User's choice:** "DEMO1B_LIVE_ASSESSMENT_PACKAGE (Recommended)"

---

## Target tuple refs

| Option | Description | Selected |
|--------|-------------|----------|
| Record path + ruling commit (Recommended) | Point at 27-CHECKPOINT-DEMO1B-GATE.md plus its ruling commit; no new identifier | ✓ |
| Mint an ID now | e.g. DEMO1B-ONE-RUN-001 as a const | |

**User's choice:** "Record path + ruling commit (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Same record, its own item (Recommended) | Same record and commit plus the owner-approval item id | ✓ |
| Verbatim text as const | Pin the approval sentence itself | |

**User's choice:** "Same record, its own item (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| owner + name as two consts (Recommended) | repository_owner / repository_name / repository_host consts | ✓ |
| Full URL const | repository_url exactly as ruled | |

**User's choice:** "owner + name as two consts (Recommended)"

---

## Contract review gate

| Option | Description | Selected |
|--------|-------------|----------|
| Blocking gate, per contract (Recommended) | Phase 21 pattern: packet with named tests and RED evidence; one blocking gate; one item per contract | ✓ |
| Named tests + code review only | No human gate | |
| Blocking gate, one item | A single approve/reject item for both contracts | |

**User's choice:** "Blocking gate, per contract (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Unattended to the gate (Recommended) | Run without stopping except for rulings; stop at the blocking gate | ✓ |
| Stop after planning | Pause after the plans are checked | |

**User's choice:** "Unattended to the gate (Recommended)"

Close: "Write the context".

## Claude's Discretion

- The demo1b file names; whether the demo1b schemas `$ref` or copy the demo1a `$defs`; the
  module that loads them (never `demo1a_contracts.py`); the negative-control fixture layout.

## Deferred Ideas

- The Phase 28 held items (R3-WR-01 follow-on, WR-09, ALLOWED_HAYES_ATTRIBUTES, DI-28-SUITE-01).
- The transport client, credential, platform endpoint and definition of "started": Phases 30-31.
