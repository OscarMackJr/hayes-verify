# 53-TIMEOUT-MEASURE -- DEMO-0 summary build timed once in Phase 53

Agent-written, plan 53-06 Task 1. Rules on nothing. It records one measurement and the value derived
from it by the rule pinned in plan 53-06.

## Ruling

D53-04, `53-DISCUSSION-LOG.md`:

- Option selected (verbatim): "Raise the timeout (Recommended)"
- Its description (verbatim): "Authorizes changing only the timeout constant at :33 to a value measured in the phase (about 1.5x the measured build), with the shard runtime re-measured; expected set loses #10 and #11 (count change authorized)."

## Sample

Date: 2026-11-17. HEAD at the sample: 7767b41db1ffd31da2f6804eb1729d0af32e888e (PLAN_BASE).

Command exactly as run (Bash `run_in_background`, one venv Python process, process check 0 beforehand), with
`SCRATCH=/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/da116460-eb6d-4d13-9716-ffd91aea5d61/scratchpad/p53`:

```
./.venv/Scripts/python.exe .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-BUILD-TIMING.py.txt --output "$SCRATCH/53-06-summary.json" > "$SCRATCH/53-06-timing.txt" 2>&1
```

The background wrapper reported exit code 0.

Printed lines, exactly as printed:

```
INTERPRETER C:\temp\standars\hayes-verify\.venv\Scripts\python.exe
HEAD 7767b41db1ffd31da2f6804eb1729d0af32e888e
GENERATED_EVIDENCE_BEFORE 6c15eaddfcf18c539154aac2a44a3d05025de53c91af9c644b06fb15f2fe899b
BUILD seconds=517.50 rc=0
GENERATED_EVIDENCE_AFTER 6c15eaddfcf18c539154aac2a44a3d05025de53c91af9c644b06fb15f2fe899b
TIMEOUT 780
```

## Rule and result

Plan 53-06 pins this reading of "about 1.5x the measured build": `T = ceil(1.5 x S / 10) x 10`, with S the
two-decimal sample in seconds.

S = 517.50; 1.5 x S = 776.25; ceil(776.25 / 10) x 10 = 780.

TIMEOUT 780

The STOP rules do not fire: rc = 0; S = 517.50 is at most 600; T = 780 is above 180 and at most 900; the
generated/evidence porcelain hashes before and after are equal.

Prior samples, for comparison only: 178.6-190.6 s (before v6.1); 333.37 s (Phase 50, 50-XF-DIAGNOSIS.md).
This sample (517.50 s) is the slowest of the three.

## Node run

Run after line 33 was set to `_SUMMARY_BUILD_TIMEOUT = 780` (Bash `run_in_background`, process check 0
beforehand). Command exactly as run, with SCRATCH as above:

```
./.venv/Scripts/python.exe -m pytest -q -rA --durations=0 -p tests.aa4_suite_netblock "tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected" "tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist" > "$SCRATCH/53-06-nodes.txt" 2>&1
```

pytest's final line, verbatim:

```
2 passed in 1244.12s (0:20:44)
```

The two `call` duration lines, verbatim:

```
707.48s call     tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
536.05s call     tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
```

Observation, not a ruling: the single-build test (#10) took 536.05 s against T = 780 (about 69% of the timeout).
The two-build test (#11) took 707.48 s for two builds, and the per-build timeout applies to each.
