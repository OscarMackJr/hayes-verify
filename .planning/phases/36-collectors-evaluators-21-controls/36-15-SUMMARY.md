---
phase: 36-collectors-evaluators-21-controls
plan: 15
subsystem: collectors-evaluators
tags: [gap-closure, R36-E8, R36-E9, PG-WR-04, PG-WR-05, PG-WR-08, PG-WR-09]
requires: [36-14]
provides: [schema-valid FAIL detail, digest reference for 013 and 079, stricter record parser, computed packet statements]
affects: [36-16]
key-files:
  modified:
    - src/hayes_verify/demo3_control_evaluators.py
    - tests/demo3_criteria_gate.py
    - tests/test_demo3_pregate_refusals.py
    - tests/test_demo3_control_evaluators.py
    - .planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
requirements-completed: [EVAL-01]
completed: 2026-10-08
---

# Phase 36 Plan 15: What a FAIL carries, the record parser, the packet statements Summary

A FAIL's detail now always validates against its own schema, controls 013 and 079 carry only a digest reference for
the observed value (R36-E9), the checkpoint-record parser reports what it cannot read, and the packet states the
reply-shape readings and three guarded statements by code, rendered by the renderer.

## Commits

N0 = 266; porcelain 266 after every commit; 267 with this SUMMARY.

| Commit | Kind | Files |
|---|---|---|
| `cbde0126a6` | fix, PG-WR-04 | `src/hayes_verify/demo3_control_evaluators.py` |
| `c863f7e444` | tests, Task 1 | `tests/test_demo3_pregate_refusals.py`, ledger |
| `1da69493c1` | fix, PG-WR-05 (R36-E9) | evaluators module, `tests/test_demo3_control_evaluators.py` |
| `3fd2b384ff` | tests, Task 2 | `tests/test_demo3_pregate_refusals.py`, ledger |
| `5e048935fb` | fix, PG-WR-08 (single commit) | `tests/demo3_criteria_gate.py`, `tests/test_demo3_pregate_refusals.py`, ledger |
| `67893975e7` | fix, PG-WR-09 (single commit) | `tests/demo3_criteria_gate.py`, `36-REVIEW-PACKET.md`, `tests/test_demo3_pregate_refusals.py`, ledger |
| `40e94c7e76` | ledger only | ledger (hashes and G7 lines); 12 added, 0 removed |

`git diff --stat 51eb562f5f HEAD -- src` lists only the evaluators module (27 insertions, 8 deletions); final sha256
`cc5dec0a418f712d3c525590529c519ba0e18723472fe94f45d92332ae7e55de`. Every ledger commit shows 0 removed lines.

## What changed

- **PG-WR-04.** `_needs_escape` (empty, edge whitespace by `str.isspace()`, control character); `_single_line` resolves it
  through `globals()`; `_mismatch_detail` clips `read`, `expected` and `observed` first and escapes second;
  `_observed_text` no longer normalises.
- **PG-WR-05 / R36-E9.** `_DIGEST_REFERENCE_CONTROLS = ("EMS-CTRL-013", "EMS-CTRL-079")`; `_observed_text` returns
  `sha256:` plus the sha256 of the canonical text for them. 013 mismatch case digest
  `sha256:36935aef57d6df5dcc80b698c0434c72dba4bd2000e39f1e5f4067ed36691eac`; 079 digests `[true,false]`; other controls
  unchanged. Pre-registered edit to `tests/test_demo3_control_evaluators.py`: `import hashlib`, `_detail_observed`, and the
  `"observed"` line (1 line removed).
- **PG-WR-08.** `tests/demo3_criteria_gate.py`: headings recognised only by the whole exact line
  `## <ITEM> <em dash> <title>`; a block runs to the next recognised heading of any item; the ruling body is every line
  after `### Developer Ruling` to the end of the block; `ruled_selection` reads the first non-blank line only; new
  `_heading_problem` (P3), `_ruling_body_problem` (P1, P2); `asked_item_problems` reports them; `checkpoint_state` is
  NOT_PERFORMED only with exactly one recognised heading per item and a sentinel body. The now-unused `_ITEM_HEADING_RE` and
  `_ANY_HEADING_RE` of that file were removed. Record behaviour unchanged: NOT_PERFORMED, 25 selections None, 25 asked
  questions None, `ruling_record_problems` count 25, `asked_item_problems` `[]`.
- **PG-WR-09.** `SHAPE_PROBES` (42 probes), `shape_readings` (through `collectors._read_fact`), three guarded statement
  functions that raise `ValueError` when the modules do not bear them out, the "How a reply's shape is read" table in the
  five criterion sections, the K line naming 36-16-SUMMARY.md, and `COVERING_TEST_FILES` gaining the pregate refusals file.
  Packet written only by `$SP/packet_sync.py --write` (66609 bytes, sha256
  `812707a076474c5ccc0b5323f3a1e1446b0d7960248a3cd21f4b78a230c6ec40`, no `\r`, 91 lines added, 1 removed); the dry run
  prints `[]`. Tally of the 42 rows: 28 refused, 3 MATCH, 4 MISMATCH, 3 empty member lists, 4 plain observed facts.

Computed statements as rendered: S014 in `## CRITERION_014` and `## READING_014`; S013 (two bullets) in `## READING_013`; S039
in `## REVIEW_COUNT_039`, each exactly the plan's fixed text. The READING_014 and REVIEW_COUNT_039 question sentences stay
exactly as pinned and are still inexact beside the computed statements (the plan's ORCHESTRATOR DECISION; undecided, for
the developer before the checkpoint).

## RED and GREEN (verbatim final lines; full text in `36-RED-OBSERVATIONS.md`)

| Fix | RED-A | GREEN | RED-B |
|---|---|---|---|
| PG-WR-04 | `1 failed in 0.36s` at `('empty', 'the wrapper does not validate', ...)` (validity, first row) | `1 passed in 0.22s` | `needs_escape`: `1 failed in 0.23s`, same row and assertion |
| PG-WR-05 | `1 failed in 0.48s` at `('013_mismatch_case', 'sha256:36935...')`, canonical text where the digest is expected | `60 passed in 91.29s (0:01:31)` | `digest_controls`: `1 failed in 0.23s`, same row |
| PG-WR-08 | node 1 `1 failed in 0.87s` at `('unparseable_body', [])`; node 2 `1 failed in 0.29s` at `option_line_in_note` (`None == 'Do not admit'`) | `2 passed in 0.29s`; with the gate and hygiene files `203 passed in 186.97s (0:03:06)` | `body_problem`: `1 failed in 0.29s` at `unparseable_body`; `heading_problem`: `1 failed in 0.30s` at `heading_missing` |
| PG-WR-09 | node 1 `1 failed in 0.38s` (first 013 probe row absent); node 2 `1 failed in 0.30s` (absent S014 statement) | `2 passed in 0.92s`; with the gate file `201 passed in 184.13s (0:03:04)` | `presence`: `1 failed in 0.34s` at the first 020 row; `insufficient`: `1 failed in 0.62s` at `(5, 'EVERY', 0, ('FAIL', ('FIELD_VALUE_MISMATCH',)))` |

G7 Phase 36 set with the new file: `654 passed in 465.67s (0:07:45)` before the first src commit, `655 passed in 465.94s
(0:07:45)` before the second, `659 passed in 529.31s (0:08:49)` after the last commit. Boundaries `23 passed in 3.09s`,
`23 passed in 3.22s`. Line-length gate after each src and tests commit: `8 passed` (2.09 to 3.82 s). The pregate refusals file
defines eighteen test functions (AST).

## Existing assertions changed

Only the pre-registered one in `tests/test_demo3_control_evaluators.py`. `tests/test_demo3_criteria_gate.py`, the
checkpoint record (9754 bytes, sha256 `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`),
`docs/demo3` (schema sha256 `5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`) and
`demo3_comparison_kinds.py` are byte-identical to K. Questions digest
`2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a` (asserted green in two tests).

## Deviations from Plan

None. No stop and no ledger-only Before-cell difference. Every pre-registered After value, text, digest and RED-A row was
reproduced at the first run. Notes: the K diff checks name `b75c7036e8bd8bd96aedc9259a4b30613b75fca9` as `$K`; the
checkpoint remains NOT_PERFORMED and no ruling was recorded or asked.

## Threat Flags

None. No new network, auth, file-access or schema surface. Control 013's and 079's observed values no longer reach the
output (T-36-117 mitigated); other controls' observed values are unchanged by design (T-36-118, accepted).

## Known Stubs

None.

## Self-Check

Commit hashes present in `git log`; the SUMMARY is untracked as instructed; `git diff --quiet HEAD -- src tests` `EXIT=0`;
S5 `EXIT=0`; conftest check `0`; `packet_sync.py` prints `[]`; `(Recommended)` 0 times in the packet and the record; no test
process alive. PASSED.
