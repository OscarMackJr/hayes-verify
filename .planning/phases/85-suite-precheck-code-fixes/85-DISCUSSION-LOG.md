# Phase 85: Suite Precheck & Code Fixes - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-12
**Phase:** 85-suite-precheck-code-fixes
**Areas discussed:** 18 carried Ph-84 findings, Driver exit codes, Read-model refusal codes, AUD71-5 fix + scripts

Every question below was asked through the orchestrator's own AskUserQuestion in the main session. "(Recommended)"
marks the orchestrator's recommendation. No answer carried free text.

---

## 18 carried Ph-84 findings

| Option | Description | Selected |
|--------|-------------|----------|
| Fix all 18, RED first (Recommended) | A fix and an in-memory plant per finding (84-05/84-06 pattern); no sitting | ✓ |
| Fix 10 WR, sitting on 8 IN | Warnings fixed; IN items proposed for ACCEPT at a blocking sitting | |
| Sitting on all 18 first | Blocking Fix/Accept sitting before planning | |

| Option | Description | Selected |
|--------|-------------|----------|
| Edit in place in Phase 85 (Recommended) | DEBT72/SIT84 edited additively with self-test plants; ruled records still PROBLEMS 0 | ✓ |
| Successor checkers in Phase 85 | New .py.txt files; DEBT72/SIT84 byte-frozen | |
| Move them to Phase 86 | The checker phase; Phase 85 fixes the 11 test-file findings | |

| Option | Description | Selected |
|--------|-------------|----------|
| New CDFIX-04 (Recommended) | Added by hand to REQUIREMENTS and ROADMAP Phase 85, listing the 18 ids | ✓ |
| No new id | Tracked by SUMMARY RULE lines and VERIFICATION only | |

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, 32 + 18 = 50 rows (Recommended) | One disposition table (Q6); Phase 86 ROWS becomes 50 | ✓ |
| Separate record | ROWS 32 stays; the 18 are closed by Phase 85's records | |

**User's choice:** Fix all 18, RED first; edit in place in Phase 85; new CDFIX-04; 50 rows.

---

## Driver exit codes

| Option | Description | Selected |
|--------|-------------|----------|
| One new code each, 7-10 (Recommended) | resolve 7, listing 8, build_inputs 9, manifest-parse 10 | ✓ |
| One shared new code 7 | Stage told apart by the output line | |
| Reuse 5 | No new code | |

| Option | Description | Selected |
|--------|-------------|----------|
| Reuse _error_entry (Recommended) | `error <stage> <ExcType>: <msg>`, as the deliver path does (D82-02) | ✓ |
| refusal: <CODE> token | Like the shadow and output-dir guards | |

| Option | Description | Selected |
|--------|-------------|----------|
| Per-stage guard, no write (Recommended) | Each call wrapped in place; leg asserts the output dir stays empty | ✓ |
| You decide | Planner picks the guard shape | |

**User's choice:** 7-10; reuse _error_entry; per-stage guard, no write.

---

## Read-model refusal codes

| Option | Description | Selected |
|--------|-------------|----------|
| Reuse READ_RECORDS_UNREADABLE (Recommended) | Extend _records_shape_problem; a fixed detail per key | ✓ |
| New code READ_RECORD_KEY_MISSING | One new code naming the key | |

| Option | Description | Selected |
|--------|-------------|----------|
| Same as non-JSON, case b (Recommended) | Catch (ValueError, RecursionError), mirroring _loads | ✓ |
| Refuse READ_RECORDS_UNREADABLE | Stricter than for non-JSON bytes | |

| Option | Description | Selected |
|--------|-------------|----------|
| 5 plants, in memory (Recommended) | Three terminal keys, control_id (two legs) and deep nesting | ✓ |
| You decide | Planner picks the grouping | |

**User's choice:** Reuse READ_RECORDS_UNREADABLE; case b; 5 plants in memory.

---

## AUD71-5 fix + scripts

| Option | Description | Selected |
|--------|-------------|----------|
| Unlink in a finally (Recommended) | Existing assertions kept; a new test fails on any dangling link left | ✓ |
| Point links at a real target, then delete | More moving parts | |

| Option | Description | Selected |
|--------|-------------|----------|
| Port both to Python (Recommended) | Dangling walk and precheck under scripts/, args not a hard-coded cd | ✓ |
| Walk in Python, precheck stays .sh | Closer to v7.1 | |

| Option | Description | Selected |
|--------|-------------|----------|
| Both, with fixture trees (Recommended) | One shard-assigned test file; injected runner, no real git mutation | ✓ |
| Walk only | Precheck checked by running it in Phase 86 | |

**User's choice:** Unlink in a finally; port both to Python; test both.

---

## Claude's Discretion

- Plan order and wave shape; exact detail strings, test names and script names; the testable form of the precheck's
  venv-process count.

## Deferred Ideas

None.
