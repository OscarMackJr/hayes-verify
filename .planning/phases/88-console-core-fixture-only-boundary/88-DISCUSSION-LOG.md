# Phase 88: Console Core & Fixture-Only Boundary - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-16
**Phase:** 88-console-core-fixture-only-boundary
**Areas discussed:** Workspace & sandbox, Run call & commit stamp, Approval record & ids, Corpus & store scope

The developer selected all four offered areas. Every question was asked in the main session through
`AskUserQuestion`, with no subagent between question and answer. Each selection below was the Recommended option, and
the developer added no free-text notes.

---

## Workspace & sandbox

**Location (OQ-2)**

| Option | Description | Selected |
|--------|-------------|----------|
| Path given at launch (Recommended) | Absolute workspace path passed at launch; inside-repo, link and relative paths refused | ✓ |
| Fixed default path | A constant such as C:/temp/hayes-console | |
| Fresh temp dir per launch | tempfile.mkdtemp each launch; nothing survives a restart | |

**Creation**

| Option | Description | Selected |
|--------|-------------|----------|
| Create + console marker (Recommended) | Create on first start if the parent exists, write a marker, reopen only with the marker, refuse a non-empty unmarked directory | ✓ |
| Must pre-exist, empty | The developer creates it; missing or non-empty is refused on first use | |

**Sandbox**

| Option | Description | Selected |
|--------|-------------|----------|
| One per workspace (Recommended) | Built once at creation, next to a single store; listing and ledger in one place | ✓ |
| One per run | A fresh sandbox and store per start; listing walks many stores; ledger split | |

---

## Run call & commit stamp

**Run call (OQ-10)**

| Option | Description | Selected |
|--------|-------------|----------|
| main(argv) under a lock (Recommended) | Workspace files, redirect_stdout under a single-flight lock; every pre-check stays in service code | ✓ |
| run(...) in memory | No files or capture; the console re-implements main's pre-checks | |

**Commit (OQ-3)**

| Option | Description | Selected |
|--------|-------------|----------|
| Read .git files (Recommended) | HEAD, then the ref or packed-refs, as plain files; coded refusal if unresolvable | ✓ |
| Recorded stand-in | A fixed constant as in the tests | |
| Given at launch | The developer types it; unchecked | |

**Busy**

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse, coded (Recommended) | Single-flight; a second start is refused, nothing is queued | ✓ |
| Queue it | Starts wait on the lock | |

**Errors**

| Option | Description | Selected |
|--------|-------------|----------|
| Catch at stage, C7 form (Recommended) | Every stage boundary returns `error <stage>: <ExcType>`, no traceback, path or value | ✓ |
| Let the adapter catch | The core raises; Phase 89 turns exceptions into a page | |

---

## Approval record & ids

**Id minting**

| Option | Description | Selected |
|--------|-------------|----------|
| Fresh per review (Recommended) | RSA-CONSOLE-<UTC stamp>-<8 random hex>; ledger and spent-id refusal before any start | ✓ |
| Workspace counter | RSA-CONSOLE-0001, ... from a counter file | |

**Approver**

| Option | Description | Selected |
|--------|-------------|----------|
| Typed on approve (Recommended) | Required non-empty text, stored as given, escaped at render | ✓ |
| OS user name | From the login account via getpass/env | |

**Window**

| Option | Description | Selected |
|--------|-------------|----------|
| 1 hour (Recommended) | Approval instant to one hour later; the run service's check refuses a late start | ✓ |
| 24 hours | A longer stale-approval window | |

**Record**

| Option | Description | Selected |
|--------|-------------|----------|
| New closed JSON schema (Recommended) | CONSOLE_APPROVAL kind, five fields, additionalProperties:false, negative control, write-once per review | ✓ |
| Key-set check in code | No schema file; an exact key-set check with a named test | |

---

## Corpus & store scope

**Corpus (OQ-6)**

| Option | Description | Selected |
|--------|-------------|----------|
| Clean and mismatch (Recommended) | Reviewer picks one at review creation; the review records it | ✓ |
| Clean only | One fixed corpus | |

**Corpus source**

| Option | Description | Selected |
|--------|-------------|----------|
| Read repo path (Recommended) | tests/demo3_run_fixtures/<name> passed by path, as scripts/demo5_real_render.py does | ✓ |
| Snapshot into workspace | Copy at creation; can go stale | |

**Stores (OQ-7)**

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse, coded (Recommended) | Only a marked console workspace opens; the sealed v6.7 store is refused | ✓ |
| Read-only open | View other stores read-only | |

**Listing**

| Option | Description | Selected |
|--------|-------------|----------|
| Walk store via read_run (Recommended) | Enumerate runs/<run_id>, read each through store.read_run; no second index | ✓ |
| Console index file | The console appends each run to its own index | |

---

**Done:** "I'm ready for context". The developer did not explore more areas.

## Claude's Discretion

These are agent picks under Q8, not discussed:
- the module split and names, within RESEARCH § 5.1 and § 7, with the pin bumped per plan (OQ-9);
- the review record's shape;
- the workspace layout and the marker's name;
- the test file names and shard placement;
- the core's function-level API.

## Deferred Ideas

None.
