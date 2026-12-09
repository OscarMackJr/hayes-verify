# Phase 78: The One Real Render - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-08
**Phase:** 78-the-one-real-render
**Areas discussed:** Who runs the render, Output + record, If the real render refuses, Skip-when-absent test

Every question was asked through the orchestrator's own AskUserQuestion in the main session. Each answer is quoted
verbatim. No free-text notes were given.

---

## Who runs the render

| Option | Description | Selected |
|--------|-------------|----------|
| Agent executor (Recommended) | Executor runs it in a plan task with porcelain and sha256 listing before/after; no credential or network involved | ✓ |
| You via `!` command | Agent prepares the command, the developer runs it, as for the v6.7 run | |

**User's choice:** "Agent executor (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| scripts/ script (Recommended) | scripts/demo5_real_render.py; src never reads .planning/; no new demo5_ module or closure pin | ✓ |
| New demo5_ src module | CLI module, new purity closure pin and governance tests | |
| Test file only | The skip-when-absent test writes the output itself | |

**User's choice:** "scripts/ script (Recommended)"

---

## Output + record

| Option | Description | Selected |
|--------|-------------|----------|
| C:/temp/v70-render/ (Recommended) | New folder beside, not inside, C:/temp/v67-run | ✓ |
| C:/temp/v67-run/demo5-render/ | Next to its inputs, inside the v6.7 run folder | |

**User's choice:** "C:/temp/v70-render/ (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Full digest set (Recommended) | Render sha256 and size, per-file listings before and after with a digest of each, retained_set_sha256, consumption and fixture-manifest sha256, HEAD, porcelain | ✓ |
| Minimal | Render sha256 plus a single digest per input tree | |

**User's choice:** "Full digest set (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Never, hashes only (Recommended) | No render text committed; counts only as re-derived from the read model | ✓ |
| Allow a summary excerpt | Paste the executive-summary counts; would need a new ruling beyond Q2 | |

**User's choice:** "Never, hashes only (Recommended)"

---

## If the real render refuses

| Option | Description | Selected |
|--------|-------------|----------|
| STOP and ask you (Recommended) | Executor stops with the code and the hit counts and classes, never record text; the developer rules | ✓ |
| Fix in a gap plan | Fix right away under Q4 and re-render | |
| Record refusal as outcome | A refused render counts as the phase's result | |

**User's choice:** "STOP and ask you (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| In the driver and the test (Recommended) | Driver runs every detector (imported, never retyped) and refuses to write on a hit; the test re-runs them; the record lists each; claim_mismatches == [] never cited as proof | ✓ |
| Test only | Driver only renders; the test runs the detectors | |

**User's choice:** "In the driver and the test (Recommended)"

---

## Skip-when-absent test

| Option | Description | Selected |
|--------|-------------|----------|
| Pinned path constants (Recommended) | Constants as in test_v67_outcome_record.py; skip with a stated reason; no env read | ✓ |
| Env var override | e.g. HAYES_V67_STORE, defaulting to the path | |

**User's choice:** "Pinned path constants (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Constant in the test (Recommended) | Pinned after the render in the same plan; a separate assertion checks it equals the sha256 cited in the record | ✓ |
| Parse the record | The test reads the sha256 from 78-RENDER-RECORD.md | |

**User's choice:** "Constant in the test (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Shard yes, verify sets no (Recommended) | Assigned to a shard (D5GOV-01); out of later verify sets (R75-01b) | ✓ |
| Shard and verify sets | Runs in every later verify set | |

**User's choice:** "Shard yes, verify sets no (Recommended)"

---

## Done check

"I'm ready for context". This was chosen over "Explore more gray areas", whose description named the plan split,
the code-review round and the v7.0 close.

## Claude's Discretion

- The driver's name and arguments, and where its helpers are imported from (never retyped).
- The listing format and its digest.
- The plan split, the record's headings and its commit grouping.
- The shard placement.

## Deferred Ideas

- Carried cleanup-list items that break no requirement.
- The v7.0 milestone close, by hand.
- Review supplements: DEMO-7.
