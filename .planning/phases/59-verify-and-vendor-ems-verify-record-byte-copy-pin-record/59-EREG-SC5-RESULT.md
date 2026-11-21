# 59-EREG-SC5-RESULT -- phase-end re-run after 59-07/59-08 (R59E-08)

Written by script by the orchestrator. It rules on nothing.

**Why.** The Phase 59 verifier (first round, 59-VERIFICATION.md) found SC5 partial. The ten-file phase-end run in
59-EREG-PHASE-END-RUN.txt was taken at 8afa7803ff, before plans 59-07 and 59-08. The developer ruled
"Re-run the ten files (Recommended)" (R59E-08, 59-RULINGS-EXECUTE.md, 91c719f9c7).

**What ran.** Runs A (the ten EREG-01 files) and B (the sweep watchlist) at run_commit 91c719f9c723b1c3c266bbde9258b7de2ce2b8a7, using the
59-06 method: one background pytest at a time, process count 0 before each, no --basetemp, and Kernel-Power 506/507
read for each window. The transcript is 59-EREG-SC5-RERUN.txt, written by code from pytest's own output.

- Run A: PYTEST_EXIT=0, window 2026-11-21T15:39:37Z 2026-11-21T15:50:14Z, Kernel-Power: none.
- Run B: PYTEST_EXIT=0, window 2026-11-21T15:50:45Z 2026-11-21T15:56:24Z, Kernel-Power: none.
- Worktree diff sha256 before and after: d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62 (unchanged).

**Disclosure.** Run B was not in R59E-08's option text. The orchestrator first compared run A alone, with
`--runs A --uncompared ""`. That printed the following (transcribed from the session output; that A-only record was overwritten by the A+B record). The one line is the run set, not an outcome:

```
FORMAT run B absent from the phase-end record [FORMAT.absent]
RUNS A
CHANGES 1
COMPARE_EXIT=1
```

So the orchestrator re-ran B as well, and compared in the pinned 4-argument form with no run-set options.

## Comparison

`./.venv/Scripts/python.exe -B 59-EREG-COMPARE.py.txt --baseline 59-EREG-BASELINE-RUN.txt --phase-end 59-EREG-SC5-RERUN.txt`

```
RUNS A B
CHANGES 0
COMPARE_EXIT=0
```

Self-test of the compare script at the same HEAD: `SELF-TEST 29/29`, `COVERAGE OK sub-rules=21 mutated=21 unreachable=0`.

No outcome changed, so no per-test question arose.
