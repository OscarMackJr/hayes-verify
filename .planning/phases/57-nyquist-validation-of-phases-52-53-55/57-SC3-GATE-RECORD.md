# Phase 57 -- the SC3 gate command (CR57R2-04; R57E-01)

Agent-written (plan 57-09 Task 3). It records a command and its measured output. It rules on nothing, and it records no answer of the developer's.

**SC3 gate command:** `./.venv/Scripts/python.exe .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD`

**Passes when:** exit 0, and the last two lines are `STATUS PERFORMED` then `PROBLEMS 0`.

**Measured at:** `5a0b5953d66a6e6a402ae19eba3317b5ac812258`, which was HEAD when the command ran.

**Measured exit:** 0

## Measured output (verbatim, 19 lines)

~~~text
OUTCOME NYQ 53:48 accept
OUTCOME NYQ 53:50 accept
OUTCOME NYQ 53:51 accept
OUTCOME NYQ 53:52 accept
OUTCOME NYQ 53:54 accept
OUTCOME NYQ 53:55 accept
OUTCOME NYQ 53:80 accept
OUTCOME NYQ 55:66 accept
OUTCOME NYQ 55:67 accept
OUTCOME NYQ 55:68 accept
OUTCOME NYQ 55:69 accept
OUTCOME NYQ 55:70 accept
OUTCOME NYQ 55:72 accept
OUTCOME NYQ 55:93 accept
OUTCOME NYQ 55:94 accept
OUTCOME NYQ 55:95 accept
RULED 16 CARRIED 0 NOT_RULED 0 TYPED 0
STATUS PERFORMED
PROBLEMS 0
~~~

## Why the default mode is not the SC3 gate

The default mode (`--base <B> --end HEAD`, with no flag) prints `PROBLEMS 0` and exits 0 over a NOT PERFORMED record (57-REVIEW.md CR57-05; 57-REVIEW-R2.md CR57R2-04). The third leg of case c20 asserts exactly this contrast in memory.

## What enforces the gate's behaviour

- `57-CHECKPOINT-NYQ-CHECK.py.txt --self-test` prints `SELF-TEST 20/20`. The relevant cases are c16 (performed_problems), c19 (require_performed_lines) and c20 (the main `--require-performed` branch).
- Plan 57-09's RED: `cp_rp` gives `SELF-TEST 18/20` (c19, c20) and `cp_flag` gives `SELF-TEST 19/20` (c20).

## Where this command is to be named (not edited by plan 57-09)

- `57-VALIDATION.md:50` (the SC3 row) is updated by the orchestrator at validate-phase, per R57E-01.
- The Phase 57 verification.
- The Phase 58 audit gate. No Phase 58 plan exists yet, so this record is what that gate cites.
- `57-06-PLAN.md:155` and `:177` are historical. They are not edited.

## Not in scope

CR57R2-05..12 (Info) are not covered by R57E-01. That includes IN57R2-03, the limit that a typed answer equal to an option label reads as a ruling.
