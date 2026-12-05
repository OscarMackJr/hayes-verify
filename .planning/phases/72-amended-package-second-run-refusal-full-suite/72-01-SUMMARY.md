---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 01
subsystem: run-service (RREC-01 measure-first)
tags: [rrec-01, measurement, scratch-copy, verdict-stop]
requires: []
provides:
  - 72-RREC-MEASURE.md (measured red set of the D72-02 write point, VERDICT STOP)
affects:
  - plan 72-02 dispatch precondition (needs a developer ruling, options A-D)
tech-stack:
  added: []
  patterns: [scratch-copy prototype measurement, junit-XML node comparison]
key-files:
  created:
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-RREC-MEASURE.md
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-01-SUMMARY.md
  modified: []
decisions: []
metrics:
  completed: 2026-12-05
  tasks: 3
  files: 2
---

# Phase 72 Plan 01: RREC-01 write-point measurement Summary

The D72-02 design (v6.7 repository record written at the run service's D44-02 consumption point,
start refused for new starts only) was prototyped on a scratch copy. It turns 318 run-service nodes
red, 314 of them outside the seam (crash-matrix case-tree pins), so the verdict is **VERDICT STOP**.
The developer must rule before plan 72-02 is dispatched.

## Commits

- C72-MEAS `c6668d9ab298c21c52793f799fa2ffe79fe9fbca`: `docs(72-01): RREC-01 write-point measurement (research OQ1)`. Name-status is exactly
  `A .planning/phases/72-amended-package-second-run-refusal-full-suite/72-RREC-MEASURE.md`.

## Result

- **Verdict:** `VERDICT STOP` (the last line of 72-RREC-MEASURE.md).
- **P1 (D72-02 design) RED_SET 318:** 1574 nodes on each side.
  - OUT_OF_SEAM 314: `tests/test_run_service_crash_matrix.py` 310 (the case tree gains
    `.planning/v6.7-RISKMVP-CONSUMPTION.json`), `tests/test_run_service_command.py` 1,
    `tests/test_run_service_duplicate.py` 1, `tests/test_run_service_single_use.py` 2. In the last
    three, a later new start in the same repository is refused `SVC_CONSUMPTION_RECORD_EXISTS`.
  - IN_SEAM_PIN 4: `tests/test_run_service_store_gates.py`. All four come from one pin,
    `record_mutation_problems`, which reports `_remove_temporary call sites: 2`.
- **P3 (option B, the record written from `main()`) RED_SET 1:** 770 nodes over six files. The one
  red is `tests/test_run_service_command.py::test_the_command_reads_the_consumption_ledger`, which is
  OUT_OF_SEAM.
- **Option D** (write only under `RSA-V67-RISKMVP-42AA362C`): the red set is 0 OUT_OF_SEAM by
  construction. `grep -rn "RSA-V67"` over the copy's tests finds nothing. The 4 store-gate
  IN_SEAM_PIN nodes still apply.
- **Not measured here:** 87 nodes failed in both base and P1 because the copy has no `.git` and no
  `.planning`. They are listed in the record and left to 72-02 Task 2's run in the real tree.
- The probe `test_the_copy_imports_its_own_src` PASSED in all four runs.
- The dispatch check printed `PLANS 25` / `PROBLEMS 0`.

## Agent picks (each an agent pick, not a ruling)

- Record path `.planning/v6.7-RISKMVP-CONSUMPTION.json`.
- Close markers `.planning/v6.7-MILESTONE-AUDIT.md` and `.planning/milestones/v6.7-MILESTONE-AUDIT.md`.
- The store-side functions and entry wiring of Task 2.
- The record fields: no time field.
- The scratch-copy method.
- junit-XML node comparison.
- Extra option D.
- Classification of the 4 store-gate nodes as IN_SEAM_PIN, from their failure messages.
- The P3 adaptation described under Deviations.

## Deviations from Plan

1. **[Rule 3 - Blocking] P3 refusal moved into `main()`.** Taken literally, a record written in
   `main()` before `run()` would make `run()`'s P1 new-start refusal refuse every start `main()`
   makes, so the measurement would mean nothing. In P3 the refusal moves into `main()` with the
   write. The close marker is checked first. The publish is then idempotent for the same request
   bytes, and different bytes get `SVC_CONSUMPTION_RECORD_EXISTS`. `run()` carries no v6.7 code, so
   a caller of `run()` other than `main()` is neither recorded nor refused. 72-RREC-MEASURE.md § P3
   records this.
2. **The base re-run for P3 used a fresh unmodified copy, `SCRATCH/72-01-copy-base/`.** The first
   copy holds the P1 prototype, as the plan requires.
3. **Step-0 facts script.** It printed one `DIFF` for `STORE_ATTRIBUTE_NAMES` because `literal_eval`
   cannot evaluate a set union. A second command imported the test module and printed
   `COUNT 69`, which confirms the fact. Both outputs are in `SCRATCH/72-01-start.txt`.
4. **Pin-edit correction.** The IN_SEAM pin edit is stated as a call-site allowlist, not a count
   change. The `second_remove_temporary_call` plant uses a synthetic one-caller store, so a bare
   count of 2 would let that plant pass.

Tracked files, the real `src/`, `tests/` and `pyproject.toml`, and the real `.planning/` were not
touched beyond this plan's two files. `find .planning -name "v6.7-MILESTONE-*"` lists only the
tracked, pre-existing `.planning/v6.7-MILESTONE-START-RULINGS.md`, which is not a close marker. No
record was created.

## Scratch (kept for 72-02)

All under `C:/Users/OMack/AppData/Local/Temp/claude/s/108095367919/scratchpad/p72/`:

- `72-01-copy/`: the P1 prototype.
- `72-01-p1.diff`: P1 against the real src.
- `72-01-copy-p3/` and `72-01-p3-vs-p1.diff`: the P3 variant.
- `72-01-copy-base/`: the unmodified copy for the P3 base re-run.
- `72-01-{base,p1,p3,base3}.{txt,xml}`: run output and junit records.
- `72-01-diff-p1.txt`, `72-01-diff-p3.txt`, `72-01-diff-p1-both.txt`, `72-01-msgs-p1.txt`: comparisons
  and failure messages.

## Next step

STOP. The orchestrator asks the developer one question with options A-D, recorded in
72-RREC-MEASURE.md § Options for the developer, and records the ruling before plan 72-02 is
dispatched.

## Self-Check: PASSED

- 72-RREC-MEASURE.md exists, its last line is `VERDICT STOP`, and C72-MEAS c6668d9ab2 is in the log.
- Porcelain was 266 after C72-MEAS (equal to PORC0).
