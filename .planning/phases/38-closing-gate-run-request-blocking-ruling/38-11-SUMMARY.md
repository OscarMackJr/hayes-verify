---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 11
requirements: [GATE-01, GATE-02]
completed: 2026-10-12
---

# Phase 38 Plan 11: Ruling record built from the blob at R, bound to R, GATE-01/02 ticked

Branch P (performed), case P-ruled: the plan's REQUEST command printed `PERFORMED REQUEST_RULED`.
The ruling record and its schema were written by `write_outputs(ruling_commit=R, packet_commit=K)`
and nothing else; a seven-test file binds the record to R.

K = `565dd1c750a6e01cd3d2d1096b522492d717193d`; R = `d667f67bdae58ed821e0758f7c6423d7d730e7a7`.
The checkpoint record was only read; it is byte-identical to its blob at R
(`git diff --quiet d667f67bda HEAD -- <record>` EXIT=0).

## Commits

- `92723e957c4c8cfc8536eb6150107315337f9d88` feat: record, schema, test file (A, A, A) and
  `tests/suite_shards.json` (M, +1 line, shard-2). Porcelain 267 after.
- `c1ff1e0a91041675ab008b07e1827b7542de3fd3` ledger, Task 1 section (27 added, 0 removed).
- `4972f0ca6bf333d76538e5d81d1c80739f4991bc` `.planning/REQUIREMENTS.md` only (4/4 lines).
- `bfcb8cdba269da21bf32242b81428896c201fa29` ledger, Task 2 section (39 added, 0 removed).

Task 2 H0 = `c1ff1e0a91041675ab008b07e1827b7542de3fd3`.

## Digests

- `docs/demo3/RUN_REQUEST_RULING_RECORD.json` sha256
  `38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0`
- `docs/demo3/RUN_REQUEST_RULING_RECORD.schema.json` sha256
  `f2b20edc54d48a116508528d30e32040d156dbad930506931ba568de388d051b`
- Checkpoint record at R sha256 `6655ae5c1ad4f661938700bc9b1a0982b9bc69b0ccd85ad718b1694de33d6eae`
  (the record cites it as `sha256_at_ruling_commit`; the binding test compares it).

## Test results (pytest summary lines)

- New file: `7 passed in 21.99s`; with -rA: `7 passed in 17.52s`, and
  `PASSED tests/test_demo3_run_request_ruling_record.py::test_run_request_record_binds_to_the_ruling_commit`.
- Eight-file background run (new file, ruling builder, hygiene, gate, w1 reach, shard partition,
  consumption record, credential sweep): `149 passed in 270.32s (0:04:30)`.
- `tests/test_lint_line_length_regression.py` after commit: `8 passed in 2.66s`.
- Close-out targeted run (19 files): `307 passed in 252.87s (0:04:12)`.
- Ruff check and format check on the new file clean; `_reach_offenders` -> `{}`.
- The hygiene sweep's all-present-or-all-absent rule passed with the three post-R files present;
  no pinned tuple was edited.

## Binding check output

Task 1 verify (builder `binding_problems` over the committed record) -> `[]`; Task 2 verify script:
`PERFORMED True True (1, 1, True, True) want 1`, EXIT=0. Preflight: R and K each present once in
`git rev-list HEAD`; R's name-status lists only the checkpoint record (`M`); diffs of K..HEAD over
`src tests docs/demo3` and the packet EXIT=0.

## Requirement derivations

GATE-01 ticked: the request record, its closed schema and view, the draft amendment, and the
no-run and not-applied tests are carried by the run_request test files inside the close-out run
(`307 passed`, 0 failed), with the transport allowlist tests of `test_demo1b_github_transport.py`.

GATE-02 ticked (all three conditions hold): the REQUEST command printed `PERFORMED REQUEST_RULED`;
R exists and `binding_problems` of the committed record is `[]`; the binding test file shows no
failed and no error count with the binding test on a PASSED line. Full derivation is in
`38-RED-OBSERVATIONS.md` under `## 38-11 Task 2 -- requirement derivations`.

`.planning/REQUIREMENTS.md` was edited by hand on raw bytes (all-LF at H0: 0 CRLF pairs, 155 bare
LF, unchanged after). `git diff --numstat` against H0 shows `4 4`; exactly one commit touches it
after H0. STATE.md and ROADMAP.md were not touched; no state, roadmap, requirements or phase helper
was called.

## GATE-02 status

Ticked, case P-ruled. Items reading ruled: REQUEST, TARGET, SHA, OWNER, SCOPE, W1, CARRIED_RESHARD,
CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS, CARRIED_REPAIR. Items reading open: none. This
summary quotes no answer text and states no view on any item; the checkpoint record is the
authority.

## Still open with the developer

No item id reads open. Nothing is prepared, started or proposed as a consequence of any recorded
answer: the record's `authorization_status` is `NO_RUN_AUTHORIZED`, its bound draft is
`NOT_APPLIED`, CLAUDE.md is unchanged (`git status --porcelain -- CLAUDE.md` -> 0 lines), the
transport allowlist is unchanged and nothing was sent.

## Deviations from Plan

None. The plan's counts were floors (new file 7 passed; the gate file, ruling-builder file, packet
and hygiene counts moved as the orchestrator noted and all passed). No RED/disarm leg applied: each
test carries its own in-memory planted control, and no new check function was created. The shard
manifest's recorded `collected` counts were not edited (the plan names only the file assignment);
the shard-partition test passed.

## Threat Flags

None. No new network endpoint, auth path, file access pattern or schema at a trust boundary beyond
the plan's threat model.

## Self-Check

PASSED. Record, schema and test file exist; all four commits exist in `git log`; the checkpoint
record equals its blob at R; CLAUDE.md, `src/`, `.gitignore`, `pyproject.toml`, `docs/demo1a`,
`docs/demo1b` and the comparison record are byte-unchanged; no test process left running; porcelain
267 (N0) before this uncommitted SUMMARY.
