---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 02
subsystem: testing
tags: [gate-01, endpoint-lists, ast, import-closure]
requires: [38-01]
provides:
  - tests/demo3_run_request_imports.py (import_problems)
  - tests/demo3_run_request_endpoints.py (read_allowlist, list_a, source_entries, SOURCE_GROUPS)
affects: [38-03]
key-files:
  created:
    - tests/demo3_run_request_imports.py
    - tests/demo3_run_request_endpoints.py
    - tests/test_demo3_run_request_endpoints.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
requirements: [GATE-01]
completed: 2026-10-11
---

# Phase 38 Plan 02: Endpoint lists Summary

List A is read from the certified transport's source text by `ast` (never imported, fail-closed on
unknown nodes, bound to the file's sha256), and the eleven design `source` codes are listed once
each in three pinned groups labelled as an agent interpretation, with the GraphQL exception named.

## Commits
- ed1b1fd2d2 feat(38-02): List A read from the transport source text by ast (3 new files + tests/suite_shards.json)
- 9adfc4ac88 docs(38-02): task 1 ledger
- 6b7c5f3ca5 feat(38-02): the eleven design source codes in three labelled groups
- 3eba3d5624 docs(38-02): task 2 ledger

## Results (pytest's own lines)
- Task 1: `7 passed in 1.04s` (`-rA`, all named nodes PASSED)
- Task 2: `14 passed in 0.50s`
- Pin run (shard_partition, consumption_record, line_length_regression, demo3_w1_request,
  demo2_layer_confinement, run_request_endpoints): `84 passed in 37.25s`
- Ruff on the three new files: `All checks passed!`; `_reach_offenders` returned `{}` for each.
- `git diff --quiet 42720a0fa2 HEAD -- src docs .gitignore pyproject.toml CLAUDE.md`: EXIT=0.

## Measured vs pre-registered (all equal)
Transport sha256 47b45c97...0e6f0, methods ['GET'], host api.github.com, 4 templates in order;
design record 21 rows, 24 slots, 11 codes, slot counts as registered, groups 1/1/9, six row
classes, longest code 33; design record sha256 275c8f5c...8d60.

## Deviations from Plan

1. **Substituted RED leg (runtime denial).** The on-disk disarm of `import_problems` rule (b)
   (transport reach) was denied by the runtime (`[Security Test Removal]`); not retried. Per the
   orchestrator, replaced by `test_the_transport_reach_rule_is_load_bearing`, which blinds
   `TRANSPORT_MODULE` in memory through the `monkeypatch` parameter, asserts the planted import is
   not reported, calls `monkeypatch.undo()`, asserts it is reported. Passing floor for Task 1 is
   therefore 7 (not 6) and for Task 2 is 14 (not 13). Recorded in the ledger. This leg was never
   observed failing against a disarmed on-disk file.
2. **Narrowed textual check.** The independent check in
   `test_the_allowlist_is_read_from_the_transport_source_text` filters lines starting
   `    re.compile(rf"{_API_BASE}`; the plan's "lines containing `re.compile(rf"`" also matched
   `_FULL_SHA_RE = re.compile(rf"^{_SHA_PATTERN}$")`, giving a fifth, wrong template.
3. `test_the_reader_fails_closed_on_an_unknown_node` loops 11 planted sources inside one test
   (single node id, as the plan names it). The import-closure test also checks the test file
   itself in non-strict mode.

## Auth gates
None.

## Known Stubs
None.

## Threat Flags
None. No new network surface, endpoint, auth path or file access: the transport is read as bytes
and parsed, never imported; the helper modules import only stdlib `ast`, `hashlib`, `pathlib`,
`typing`; `sys.modules` after importing the endpoint module held no transport, urllib.request,
socket, http.client or ssl entry (printed `[]`).

## Tracking state
Porcelain count is N0 (267) at HEAD after the last commit; this uncommitted SUMMARY makes it 268.

## Self-Check: PASSED
Created files exist; commits ed1b1fd2d2, 9adfc4ac88, 6b7c5f3ca5, 3eba3d5624 are in history; no test
process left running.
