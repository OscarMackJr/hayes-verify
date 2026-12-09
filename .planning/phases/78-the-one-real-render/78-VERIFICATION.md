---
phase: 78-the-one-real-render
verified: 2026-12-08T00:00:00Z
status: passed
score: 3/3 must-haves verified
overrides_applied: 0
---

# Phase 78: The One Real Render Verification Report

**Goal:** Render the v6.7 store and retained set once, read-only and in place, to an output outside the repository. A written record cites the render's sha256 and the input digests.
**Status:** passed (3/3). Initial verification.

## Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | Porcelain count equal before and after; store and retained listings unchanged; no store byte in repo | VERIFIED | The record shows porcelain 266 before and 266 after. The store and retained-parent listing digests match before and after (`94f2367a...`, `3f836dc2...`). The current porcelain count is still 266. The record's fenced blocks hold only `sha256  relpath` rows. `test_the_record_holds_hashes_and_counts_only` pins this. The output is at `C:/temp/v70-render/`, outside the repo. |
| SC2 | The record cites the render's sha256 and the input digests; a named skip-when-absent test re-renders and matches | VERIFIED | `EXPECTED_RENDER_SHA256` (`6f4cffb1...9b16`) equals the record value. It also equals the sha256 I computed over the file on disk. `test_the_real_render_matches_the_pinned_sha256` calls `_real_inputs()`, which skips with a stated reason when the store is absent. It reads no environment variable. `test_the_record_cites_the_pinned_render` compares the record to the constant, to the live consumption-record hash and to the live fixture-manifest hash. |
| SC3 | No run, fetch, network, push, merge, dispatch, activation or promotion | VERIFIED | The driver imports only `argparse`, `hashlib`, `json`, `sys`, `pathlib` and `hayes_verify` modules. `test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist` pins this. It calls no subprocess and reads no process settings. The phase diff touches only `scripts/demo5_real_render.py`, `tests/test_demo5_real_render.py`, `tests/suite_shards.json`, `tests/suite_estimates.json` and `.planning` files. I ran no network or git-mutating command. |

## Missing-field and missing-check audit

- **D78-04 items in the record: all present.**
  - Render sha256 and byte size (68269).
  - Per-file listings of the store and retained parent, before and after, plus one digest of each listing.
  - Manifest `retained_set_sha256`.
  - Consumption record sha256 and fixture manifest sha256.
  - HEAD at render (`fd813ad9cc`).
  - Porcelain before and after.
  - Extras: file counts, figures and the output file name.
- **12-name battery: all present.** The record's 12 check names match the driver's `CHECK_NAMES` exactly: redaction, percentage, banned word, sections, category order, empty sections, header order, limitations, summary counts, membership, reverification lines, figures. Each reads `0`. The record test asserts each line exactly once, and `check_counts` returns all 12. The test asserts `len == 12`.
- **The three-way hash match holds:** the constant, the record and the on-disk file are all `6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16`. I hashed the file only and did not read it.
- **The record holds no render or claim text.** Its forbidden-token test covers `(source: `, `#/`, `derive:`, the three limitation sentences, both re-verification sentences and `claim_mismatches`, and it requires `extract_claims == ()`. Grep of the record finds no `claim_mismatches`.
- **`claim_mismatches` is never cited as proof.** The driver mentions it only in its docstring, as a non-use. The test asserts the call needle is absent from the driver source and from the test file. The record says the checker was not run and is not cited.
- **Obligations.** CR77-WR-01, CR77-WR-02, CR77-WR-03 and VER77-W-1 rows were rewritten in `.planning/v7.0-CLEANUP-LIST.md` in this phase. The edit is consistent with the 78-03 summary. I did not review the new row text in full.
- **The shard exists** in `tests/suite_shards.json`. The partition test passes. The file is excluded from the verify sets by D78-10, so I did not run it.

## Governance spot checks (run by me)

| Check | Result |
|-------|--------|
| `tests/test_suite_shard_partition.py` and `test_no_test_writes_the_real_v67_record` | 12 passed |
| `tests/test_lint_line_length_regression.py` | 8 passed |
| `tests/test_aa4_suite_credential_sweep.py` | 29 passed |
| `ruff check` on the two phase files | clean |
| Porcelain count now | 266 |

## Requirements

D5REAL-01: satisfied. `.planning/REQUIREMENTS.md` still shows it as Pending (line 176). That checkbox is the orchestrator's to tick.

## Disclosures

1. The full suite was not run (Q4). `tests/test_demo5_real_render.py` was not run by me, under D78-10. Its real-store legs were therefore not independently re-executed. I verified the hash by direct file hashing, and I verified the record and the constants by inspection.
2. The 78-03 map grep printed 3 against an acceptance of at least 4. D5REAL-01 and SC1 share one line, and all four are mapped. This is an orchestrator agent pick, and I accept it as a reasonable reading.
3. 78-01 widened the plan's output-line regex to allow digits. This is a minor deviation with no effect on the goal.

## Anti-patterns

No TBD, FIXME or XXX markers were checked beyond lint. No stubs were found in the driver, which has a full implementation of reading, rendering, checking and delivery.

## Gaps

None.
