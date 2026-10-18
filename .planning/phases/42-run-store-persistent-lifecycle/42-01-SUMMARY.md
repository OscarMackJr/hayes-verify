---
phase: 42-run-store-persistent-lifecycle
plan: 01
subsystem: run-service run store (pure half)
tags: [run-store, hash-chain, LIFE-02, LIFE-03, LIFE-05, D42-07, D42-08, D42-09, D42-10, D42-11, D42-12, D42-13, D42-14, D42-15, D42-16, D42-18, D42-19, D42-20, R42-02, R42-03, R42-04, shard-6]
requires: [41-03, 41-04]
provides:
  - "src/hayes_verify/run_service_chain.py: manifest/event/journal-entry builders, record_bytes, sha256_hex, verify_chain, verify_journal, current_state"
  - "schemas/run_service_manifest.schema.json, run_service_event.schema.json (closed oneOf), run_service_journal_entry.schema.json"
  - "tests/test_run_service_chain_gates.py: exact closure, first-party allowlist, network, clock and token gates with planted controls"
  - "tests/test_run_service_chain.py: manifest, event, chain behaviour, SC2 planted controls, schema agreement, tail limit"
affects: [tests/test_demo1a_profile_boundaries.py, tests/suite_shards.json, tests/suite_estimates.json]
tech-stack:
  added: []
  patterns:
    - "set-based chain verification: gaps/reorders/duplicates on content sequence numbers, links and transitions only between consecutive present sequences"
    - "an event is well formed only if event_for rebuilds it unchanged from its own fields and its file name is event_name(sequence, state)"
key-files:
  created:
    - src/hayes_verify/run_service_chain.py
    - schemas/run_service_manifest.schema.json
    - schemas/run_service_event.schema.json
    - schemas/run_service_journal_entry.schema.json
    - tests/test_run_service_chain_gates.py
    - tests/test_run_service_chain.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "A verifier handed a container that is not a tuple reports (MALFORMED, 0) and does not raise; an element that is not a (name, bytes) pair is MALFORMED at its position. A non-bytes manifest gives CHAIN_MANIFEST_MISMATCH. Fail-closed, never ()"
  - "event_name and journal_entry_name validate their inputs (sequence range, state in EVENT_KINDS, reason code matching REASON_CODE_PATTERN) and raise ValueError"
  - "verify_journal also checks, beyond the ruled conditions: the exact eight keys, sequence range, both digests 64-hex, a calendar-valid instant, and authorization_id null or well formed. These only add MALFORMED cases. The 42-03 pre-registered tuples are unaffected"
  - "current_state requires only UTF-8 JSON dicts with a str entered_state (not canonical bytes), as the plan words it; callers verify the chain first"
  - "The event schema inlines its leaf constraints (no $defs/$ref); every instant, digest and run id carries min/maxLength, so a trailing newline is refused by length as well as by the builder"
requirements: [LIFE-02, LIFE-03, LIFE-05]
metrics:
  completed: 2026-10-18
  duration: "about 2 h 05 min, including the 1 h 19 min DEMO-0 sweep"
  tasks: 3
  files: 9
---

# Phase 42 Plan 01: Run store pure half (chain module, schemas, gates) Summary

The pure run-store module `run_service_chain.py` builds the D42-18 manifest, the nine-state
lifecycle events and the rejected-request journal entries as canonical bytes. It verifies a
hash-chained log with exactly one finding code per planted middle-event defect. Its three closed
schemas agree with its builders, and its gates pin its import closure to exactly
`{__future__, datetime, hashlib, hayes_verify, json, re, typing}`.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | `069d195d72` | feat(42-01): pure run-service chain module and three closed schemas; tripwire 54->55 (D42-08, D42-09) |
| 2 | `93ce7716c9` | test(42-01): chain gates -- exact closure, first-party allowlist, network, clock and token sweeps on shard-6 (D42-08) |
| 3 | `6731a51ef1` | test(42-01): manifest, event and chain behaviour with SC2 planted controls and schema agreement on shard-6 |

Name-status audits, as the plan requires:
- A: `A` the three schemas and the module, `M tests/test_demo1a_profile_boundaries.py`.
- B: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_chain_gates.py`.
- C: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_chain.py`.

`git log -2` after B showed B directly above A.

## Tripwires and counts

- N0 (porcelain count at start) = **268**. It was 268 after commits A, B and C, and 268 again
  after the post-commit runs.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave `EXIT=0` after A, B
  and C.
- No `conftest.py`, `tests/conftest.py` or `tests/__init__.py` exists (count `0`).
- `git ls-files --eol` gives `i/lf w/lf` for all six new files.

## Summary lines (verbatim)

| Run | File | Summary line |
|-----|------|--------------|
| Task 1 verify, before commit A | `$SP/chain-a.txt` | `48 passed in 10.96s` |
| Task 1 verify, after commit A | `$SP/chain-a-after.txt` | `48 passed in 14.42s` |
| Line-length gate + manifest untracked pin, after A | `$SP/chain-a-post.txt` | `9 passed in 7.87s` |
| Gates file alone (estimate) | `$SP/chain-gates-single.txt` | `7 passed in 0.93s` |
| Task 2 verify, before commit B | `$SP/chain-b.txt` | `91 passed in 24.51s` |
| Task 2 verify, after commit B | `$SP/chain-b-after.txt` | `91 passed in 22.24s` |
| Line-length gate + manifest untracked pin, after B | `$SP/chain-b-post.txt` | `9 passed in 8.30s` |
| Behaviour file alone (estimate) | `$SP/chain-single.txt` | `14 passed in 0.28s` |
| Task 3 verify (plus partition and six-tools files), before C | `$SP/chain-c.txt` | `77 passed in 18.72s` |
| Post-commit run (a) | `$SP/chain-post-a.txt` | `195 passed in 29.77s` |
| Post-commit run (b), the DEMO-0 sweep, `-rA` | `$SP/chain-post-b.txt` | `4 failed, 1153 passed in 4752.61s (1:19:12)` |

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\bcd33ae8-6438-4cee-bc04-25e03cae835c\scratchpad`.

Estimate entries added: `tests/test_run_service_chain.py` 0.28 / `"14 passed in 0.28s"` and
`tests/test_run_service_chain_gates.py` 0.93 / `"7 passed in 0.93s"`. Shard-6 `collected` and
`seconds` are unchanged.

### Run (b) scratch-script output (`$SP/check_post_b.py`)

```
SUMMARY 4 failed, 1153 passed in 4752.61s (1:19:12)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

All four failures are in `EXPECTED_FAILED_IDS`:
- The two `test_demo0_summary` ids are the live-EMS-HEAD provenance drift
  (`assert ['ems_branch'...IES_MODIFIED'] == []`).
- The two `test_demo0_terminal_determinism` ids are `S13_TIMEOUT_IDS`
  (`subprocess.TimeoutExpired ... timed out after 180 seconds`).

## Pre-registered figures, as confirmed

- Tripwire before: `== 54`; 19 names, ending `"run_service_lifecycle.py",` then
  `"run_service_request.py",`; `== 35`. After A: `== 55`, 20 names (`"run_service_chain.py",`
  added after `"run_service_request.py",`), `== 35` untouched.
- `git diff --numstat HEAD~1 HEAD -- tests/test_demo1a_profile_boundaries.py` gave `9	2`. Each of
  the four acceptance greps counts `1`.
- Closure: `import_closure` tops are exactly
  `['__future__', 'datetime', 'hashlib', 'hayes_verify', 'json', 're', 'typing']`, dynamic `[]`
  (pinned by `test_the_chain_closure_is_exactly_the_declared_set`).
- `STAGE_OF_CODE` 20, `JOURNAL_REASON_CODES` 20, clock code absent, `EVENT_KINDS == STATES`, codes
  equal names. The acceptance one-liner printed `20 20 False True True`.
- Schema scratch check (`$SP/check_a.py`): `[] [] [] [] True` and `True` (check_schema) for each
  of the three schemas.
- SC2 tuples on the four-event log R, V, A, C, every one reproduced exactly as pre-registered:
  - clean `()`;
  - #2 removed `(('CHAIN_EVENT_MISSING', 2),)`;
  - 2 and 3 swapped `(('CHAIN_EVENT_REORDERED', 2),)`;
  - #2 instant altered `(('CHAIN_EVENT_ALTERED', 2),)`;
  - manifest bytes changed `(('CHAIN_MANIFEST_MISMATCH', 1),)`;
  - a second `0002-BLOCKED` file appended `(('CHAIN_EVENT_DUPLICATED', 2),)`;
  - R, CONSUMED `(('CHAIN_TRANSITION_ILLEGAL', 2),)`;
  - V, A `(('CHAIN_TRANSITION_ILLEGAL', 1),)`;
  - R, V, A, BLOCKED, CONSUMED `(('CHAIN_TRANSITION_ILLEGAL', 5),)`;
  - R, R `(('CHAIN_TRANSITION_ILLEGAL', 2),)`;
  - the last event altered `()`; the tail truncated `()`.
- Derived (not measured) pair: a misnamed event at position 2, and non-canonical bytes at
  position 2, each gave `(('CHAIN_EVENT_MALFORMED', 2), ('CHAIN_EVENT_MISSING', 2))`, as derived.

## Planted-control evidence

- **Gates (in the committed tests):**
  - `closure_problems` reports `extra imports: ['os']`, `extra imports: ['jsonschema']`,
    `dynamic/IO call sites: ['open']` and `dynamic/IO call sites: ['compile']` on `tmp_path`
    plants made of the chain module's own import lines plus one fragment-built line.
  - `first_party_problems` reports a plant adding `from hayes_verify import demo1a_contracts`, and
    a relative import.
  - `network_reach_problems` reports a `socket` plant.
  - `clock_reads` gives `["clock_plant.py:3: call now"]` and `["time_plant.py:1: import time"]`.
  - `discovery_token_hits` and `outcome_token_hits` report fragment-built plants.
  - The real module gives `[]` for every check.
- **Behaviour tests, in-memory disarm legs** (`$SP/disarm_check.py`, rule 7). No tracked file was
  edited. Each named test passed armed, failed disarmed, and passed again restored:
  - `verify_chain` rebound to always return `()`: `RED as expected` for
    `test_verify_chain_reports_each_planted_defect_with_its_own_code`.
  - `event_for` rebound to accept SEALED without a terminal digest: `RED as expected` for
    `test_final_events_cite_the_terminal_record_and_only_they_do`.
  - `current_state` rebound to skip the RECEIVED check: `RED as expected` for
    `test_current_state_folds_the_entered_states_after_received`.
  - `manifest_for` rebound to bind a fixed commit: `RED as expected` for
    `test_the_manifest_binds_every_ruled_input`.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The terminal-record test derived its expectation from the code under test**
- **Found during:** Task 3, the first disarm leg run.
- **Issue:** The test computed the ruled combination from `lifecycle.FINAL_STATES`, the same object
  `event_for` reads. Swapping that set therefore moved the expectation together with the code, and
  the leg read `NOT LOAD-BEARING`.
- **Fix:** The test now spells `TERMINAL_STATES = {SEALED, BLOCKED, FAILED}` and
  `REASON_STATES = {BLOCKED, FAILED}` literally, asserts `lifecycle.FINAL_STATES == TERMINAL_STATES`,
  and judges against the literals. The disarm leg was redone on the behaviour itself (`event_for`
  accepting SEALED without a terminal digest) and reads `RED as expected`.
- **Files modified:** `tests/test_run_service_chain.py` (before commit C).
- **Commit:** `6731a51ef1`.

### Acceptance-command defect (reported, not tuned)

The Task 1 grep is
`grep -cE "re\.compile|\\\\d|json\.dumps|^import (os|io|pathlib|tempfile|jsonschema)|aa4_run_record_sink"`.
Inside double quotes its `\\\\d` reaches GNU grep 3.0 as `\d`, which grep treats as a literal
`d`. The command therefore counts every line containing a `d` (261), not `0`. The intent was
checked instead:
- `grep -cF '\d'` on the module gives `0`;
- the same grep without the `\d` alternative gives `0`;
- `grep -c "R42-04"` gives `3`.

### Additions under Claude's discretion (no plan conflict)

- `MANIFEST_FIELDS` and `JOURNAL_FIELDS` constants are in the module.
- The gates file has a `first_party_problems` helper beside `first_party_imports`. The plan asks
  that the real module give `[]` for both checks, so a list-valued check was needed.
- The manifest schema has no `uniqueItems` on `control_ids`. The plan did not list it, and stage 2
  already refuses duplicates before a manifest is built.

## Threat Flags

None. The module has no I/O, network, process or clock surface. The schemas are new contracts
that the plan's threat register already covers (T-42-19, T-42-23, T-42-24).

## Known Stubs

None. Per the plan, the journal builder's agreement test and `verify_journal`'s behaviour tests
belong to plan 42-03. Only the journal schema's closedness is checked here.

## TDD Gate Compliance

Tasks 2 and 3 carry `tdd="true"`, but the plan puts the module in commit A, ahead of its tests,
by design (D42-08/D42-09). So no `test(...)` commit precedes a `feat(...)` commit for these tests.
RED evidence is instead the planted negative controls in each test and the in-memory disarm legs
above, each shown red then restored green.

## Self-Check: PASSED

- All six created files exist, and each is `i/lf w/lf` in `git ls-files --eol`.
- `069d195d72`, `93ce7716c9` and `6731a51ef1` are present in `git log`.
- No pytest process was running when this file was written (`ps -W ... | grep -ic` gave `0`).
