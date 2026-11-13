---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 45
subsystem: build-check
tags: [gap-closure, CR5129R3-I1, CR5129R3-I2, build-check, self-test]
requires: ["51-44"]
provides:
  - "51-31-BUILD-CHECK.py.txt --independent refuses an existing output path before any child starts (R51-163)"
  - "51-31-BUILD-CHECK.py.txt main checks the hayes_verify import root before every mode; --independent prints each child's IMPORT ROOT line (R51-164)"
affects: ["51-46", "51-47"]
tech-stack:
  added: []
  patterns: ["in-memory disarm legs through globals() restored in finally", "probe mode added to MODES in memory and popped in finally"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-45-SUMMARY.md
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "R51-171 Adapt the fixtures applied exactly; Insert-only not applied"
metrics:
  tasks: 2
  files: 2
  completed: 2026-11-12
requirements: [HGATE-02]
---

# Phase 51 Plan 45: build check existing-output refusal and import root in every mode Summary

`--independent` now refuses an output path that already exists before any child starts, and
deletes nothing (CR5129R3-I1, R51-163). `main` now checks the `hayes_verify` import root once before
it dispatches any mode, and `--independent` records each child's `IMPORT ROOT` line
(CR5129R3-I2, R51-164). Self-test goes from 23 to 26 to 31 cases (R51-170).

## Commits

- P0: `f90482c592087b5d11f40dcbe6fe9537c402bdff`
- Fix: `b4057137c7fc3d91ff7129fd3c8e143be2fbd851`. Message: `fix(51-45): build check refuses
  existing output paths and checks the import root before every mode; --independent prints each
  child's IMPORT ROOT line (R51-163, R51-164, R51-170)`. Files: `M 51-31-BUILD-CHECK.py.txt`,
  `M 51-RED-OBSERVATIONS.md`.

Build-check commit: b4057137c7fc3d91ff7129fd3c8e143be2fbd851
Build-check self-test: SELF-TEST 31 passed

## Fixture ruling applied

R51-171 `Adapt the fixtures` (Q-R3-1):
- In the 51-37 block, the differing run's argument `outside` became
  `[str(Path(scratch) / "c.json"), str(Path(scratch) / "d.json")]`.
- In the 51-43 block, the disarm leg became `run_independent_any([fresh, fresh], pair)`, with
  `fresh = str(Path(scratch) / "g.json")` added before the `real_distinct` line.

No existing label, assertion or expected outcome changed. `Insert-only` was not applied.

## Self-test final lines

- old (`r51-45-old-selftest.txt`): `SELF-TEST 23 passed`
- fixtures adapted (`r51-45-fixtures.txt`): `SELF-TEST 23 passed`
- Task 1 RED (`r51-45-red-1.txt`): `SELF-TEST 23 passed, 2 failed`, no Traceback. FAILED:
  `independent refuses an existing second output path before any child starts, deleting nothing`,
  `independent refuses an existing first output path before any child starts, deleting nothing`
- Task 1 GREEN (`r51-45-green-1.txt`): `SELF-TEST 26 passed`
- Task 2 RED (`r51-45-red-2.txt`): `SELF-TEST 26 passed, 3 failed`, no Traceback. FAILED:
  `main refuses a foreign import root before dispatching any mode`,
  `compare under a foreign import root is refused before reading`,
  `independent prints each child's IMPORT ROOT line before its EXIT line`
- Task 2 GREEN (`r51-45-green-2.txt`): `SELF-TEST 31 passed`

## KEPT lines

- `KEPT 23 []` (old against green-1)
- `KEPT 23 []` (old against green-2)
- `KEPT 26 []` (green-1 against green-2)

## Command-line refusal (Task 1)

    BUILD CHECK REFUSED: output path already exists: <SP>\r51-45-stale.json

The command exited 2. `ls <SP>/r51-45-new.json` failed. The sha256 of `<SP>/r51-45-stale.json`
stayed `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` before and after.

Under a foreign root `main` refuses before `build_once`, so `--build` and the `--independent`
children print no `IMPORT ROOT` line, and the refusal text names the path.

## Acceptance checks

- `def existing_outputs` 1. `existing_outputs(` 2. `unlink(` 0. `Path(scratch) / "g.json"` 1.
- `def import_root_refusal` 1. `print(f"BUILD {exit_code} {seconds:.2f}")` 1.
- `print(f"CHILD {index} EXIT {done.returncode} {last}")` 1.
- The `COMMITTED_SUMMARY_SHA256 = "e25c85e5..."` line 1. `except NameError` 0.
- `git diff P0 -- 51-31-BUILD-CHECK.py.txt` was read. Its removed lines are only:
  - the docstring's `outside this repository` line;
  - the four-line "Every build ..." docstring paragraph, which was amended;
  - the two R51-171 fixture lines.

  No line was removed inside `build_once`, `mode_build` or `mode_double`.
- The script is LF-only and ASCII, with a longest line of 98 columns. ruff (this file only) prints
  `All checks passed!`.
- Ledger: `^## 51-45 -- CR5129R3-I1, I2` 1, `^\*\*51-28 rehearsal HEAD` 1,
  `^\*\*51-28 G2 clears after commit:\*\*` 1.
- `git show --name-status --format= <fix>` lists exactly `M` for the script and the ledger.

## Porcelain counts

- N0 at dispatch: 268
- After Task 1: 269 (the script)
- Before the fix commit: 270 (the script and the ledger)
- After the fix commit: 268

## Deviations from Plan

- **R51-171 edit 1 wrapped over three lines.** On one line, the new argument list makes that line
  118 columns, and the plan sets a 100-column limit. The call
  `run_independent([str(Path(scratch) / "c.json"), str(Path(scratch) / "d.json")], differ)` is
  therefore wrapped. The tokens are exactly the ruled edit.
- **Two new labels parenthesized.** The r1 and r2 labels are implicit string concatenations, and
  ruff ISC004 flagged them. They are now wrapped in parentheses. The label text is unchanged, and
  `r51-45-green-1.txt` was re-recorded after the change.
- **One long line split before RED-2 was recorded.** A line in r4 was 101 columns (ruff E501). It
  was split with no change in meaning, and `r51-45-red-2.txt` was then re-recorded. The recorded
  RED is the one above.

There were no Q8 stops.

## Threat Flags

None. No new surface: the change refuses more, and every new case writes only under
`tempfile.TemporaryDirectory(prefix="r51-45-")`.

## Self-Check: PASSED

- The fix commit `b4057137c7` exists, and the script and the ledger are on disk.
