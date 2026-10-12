# Phase 39 Plan 06: Byte-unchanged pins Summary

One test file, `tests/test_demo3_debt_pins.py`, pins the cited CLAUDE.md Scope amendment section, the 210 shipped records of Phases 33-38, `35-UAT.md`, and the manifest's recorded figures; one `files` row added to shard-3.

## Commits
- dbe3d33731304eba430ce5c4b0556fdd06aa7165: Task 1 (A tests/test_demo3_debt_pins.py, M tests/suite_shards.json)
- 9f5636d976980d877fcd3e255416c9e40f391294: Task 2 (M tests/test_demo3_debt_pins.py)

## Measured figures (all equal the pre-registration)
- N0 265; CLAUDE.md commit de26f2aedd in `git rev-list HEAD` once; whole file 9477 bytes, no CR.
- Section: 1830 bytes, sha256 dc46a693d4548420e862b335f0b13bbaf28e2d80964a38125e7eb32e06746927.
- Base shipped records: 210 (asserted by test); the only addition at HEAD is `35-UAT.md`, blob b676614dc317b1b1cf6023f4cfcaae127b1ed18c.
- Manifest: version 1, measured true, unsharded 4995; collected 1985/1443/1567; seconds 2375.44/2321.62/2423.84.

## Criterion 1 manifest clause
Checked as parsed values (`recorded_figures`) of the on-disk manifest against the blob at BASE and the literals, not by whole-file `git diff --quiet`, which cannot hold once `files` rows are added. ROADMAP text not edited.

## Verification
- `tests/test_demo3_debt_pins.py`: 6 passed after Task 1; 15 passed after Task 2.
- `test_suite_shard_partition.py` plus the line-length node: 12 passed. Reader-callers, line-length node, consumption-record node: 10 passed.
- Planted controls are in-memory (one_byte, heading_removed, heading_duplicated, text_appended_without_a_heading, appended section passes; changed blob, removed path, extra path; moved seconds, collected, unsharded; added files row passes).

## Deviations
None. The em dash is written as `chr(0x2014)` because a `—` escape typed into the editor was converted to the literal character; the file is pure ASCII (max byte < 128).

## Self-Check: PASSED
