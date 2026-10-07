---
phase: 35-acquisition-for-the-four-classes
plan: 12
subsystem: acquisition
tags: [gap-closure, CR35R4-W1, D35-05, R35-G8, R35-G9, R35-G10]
requires: [35-11]
provides:
  - "_plain memo keyed by (id(value), depth): the boundary copy is independent of key order"
  - "SuppliedArtifactSeam keeps two facts of the artifact bytes and never the bytes"
key-files:
  modified:
    - src/hayes_verify/demo2_evidence_acquisition.py
    - src/hayes_verify/demo2_supplied_artifact_seam.py
    - tests/test_demo2_evidence_acquisition.py
    - tests/test_demo2_acquisition_output.py
    - tests/test_demo2_supplied_artifact_seam.py
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
metrics:
  tasks: 3
  completed: 2026-10-06
---

# Phase 35 Plan 12: Round-4 gap closure Summary

The boundary-copy memo is keyed by identity and depth, so the review's three key-order answers read ACQUIRED in both key orders. The seam now keeps only the exact-bytes type fact and the recomputed sha256, never the bytes.

## Commits

- `80fa5c7551` fix(35-12): boundary copy memo keyed by identity and depth (CR35R4-W1)
- `edddee0359` fix(35-12): the seam keeps two facts of the artifact bytes, never the bytes (R35-G9, CR35R4-W2)
- `c163f8d25f` test(35-12): phase gate after round-4 gap closure

## Task 1 (W1)

- Test-first RED at B12: 6 failed in 0.42s, at the registered nodes and assertions. Service status was `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`, `EVIDENCE_RECORD_NOT_FIXTURE_MARKED` and `EVIDENCE_SUPPLIED_METADATA_MALFORMED`; the three independence tests failed on `forward == backward`.
- The output-test guard passed at B12.
- GREEN: evidence and output files `194 passed`; nine files `512 passed`.
- `_plain` call counts equal the pre-registered figures. Baseline 164. Shared cases 286, 286, 278, 286, 291, 1907 (`cyclic-envelope`), 286, 286. Key order forward and reversed: annex-first 1907 / 1907, records 228 / 228, disclosure 233 / 233.
- Disarms: R12-W1a failed both registered nodes; R12-K1 failed with `assert 5004 <= 5000`. sha256 restored equal after each.

## Task 2 (R35-G9)

- Runtime test first at B12: 4 failed, each on `['artifact_bytes'] == []`.
- After the seam edit the seam file read `139 passed`. After the static rules and their stubs, `148 passed`; the four-file verify `240 passed`; nine files `525 passed`.
- Static rules test-first: 2 failed on `assert [] != []`, and the two stub-state passes held.
- Status comparison: 73 inputs x 8 settings = 584 envelope pairs, 0 differences. Acquisition statuses equal over the recorded fixtures (all ACQUIRED) and tampered (all `EVIDENCE_ARTIFACT_REFUSED`).
- Byte-route demonstration: B12 reads `[]` from all four gates for the five named forms and the forms parse content at run time. The new source raises `IndexError` or `AttributeError`, and the new scan reports all five. The real source reads `([], 2)` and `{'state': 14, 'self': 31}`.
- Disarms R12-S1, R12-S2, R12-S3, R12-W2a and R12-W2b each failed at the registered node for the registered reason, with sha256 equal after restore.
- The only existing test line changed is `assert allowed >= 6, allowed` -> `assert allowed == 2, allowed` (numstat 187 added, 1 removed).

## Task 3 (gate)

- (a) nine demo2 files: `525 passed in 10.69s`.
- (b) demo3 files: `100 passed in 457.83s (0:07:37)`.
- (c) governance subset: `1 failed, 249 passed in 377.17s (0:06:17)`. The failed id is exactly `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`.
- (d) DEMO-0: `2 failed, 1117 passed in 3849.56s (1:04:09)`. The failed ids are exactly S13's two, both in `tests/test_demo0_terminal_determinism.py`.
- S5 `EXIT=0`, unchanged-files check `EXIT=0`, schema sha256 `fbd90ebe...babc`, demo2 module count `2`, porcelain 265 = N0, process check 0 at the end.
- The `35-RED-OBSERVATIONS.md` diffs are append-only: 0 removed lines in each of the three commits.

## Deviations

- [Rule 3 - lint] Ruff ISC004 flagged six planted-form tuples in the new seam-test section for unparenthesised implicit string concatenation. Each string was wrapped in parentheses. This is a formatting-only change inside the new section; no existing line was touched.
- The new section's separator is a single-line comment, matching the file's existing 35-07 style, not the three-line dash block.
- The first attempt to append the Task 2 ledger section failed on a shell heredoc parse error and ran nothing. The ledger text was re-appended from a scratch file.

No developer stops. No guard or runtime denials.

## Threat Flags

None. No new network, auth or file-access surface.

## Known Stubs

None. The two `RED stub` lines were deleted (`grep -c` prints 0).

## Self-Check: PASSED

The three commits are in `git log`; the ledger and the five edited files exist; STATE.md, ROADMAP.md and REQUIREMENTS.md were untouched.
