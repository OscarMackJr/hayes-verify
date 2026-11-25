---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 15
subsystem: governance (gap-round re-review)
tags: [gap-closure, review, checkpoint]
gap_closure: true
requires: [64-11, 64-12, 64-13, 64-14]
provides: [64-REVIEW-R2.md]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-REVIEW-R2.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-15-SUMMARY.md
  modified: []
requirements: [WOUT-01, WREG-01]
completed: 2026-11-25
---

# Phase 64 Plan 15: gap-round re-review -- Summary

The re-review found 0 critical findings, 4 warnings and 2 info items. All 14 original findings are dispositioned, and
the developer ruled "Proceed to verification".

## Dispatch

- Orchestrator plan, run in the main session, governed by `.planning/v6.5-DISPATCH-RULE.md`.
- G0 `6868b854b451f22c33bfa418f67d033703b72200`; PLAN_BASE `04e0e3ae24f068b32c0f8a8f7008f21066a582f9`.
- The code reviewer was spawned by the orchestrator with an explicit file list and output path, not the git-diff fallback.

## Task 1 -- preconditions (verify as written, SELF_ARGS=--self-test per G03)

```
SUMMARY_11
SUMMARY_12
SUMMARY_13
SUMMARY_14
SELECTED 2 CHANGE [] BY {} ROUTED_OK
PROBLEMS 0
G03 Fixed-rev hybrid in R2 G03_ARGS_OK
R2SELF_EXIT=0
SELF-TEST 132/132
CSELF_EXIT=0
SELF-TEST 31/31
REVIEW_UNCHANGED
```

`64-REVIEW.md` sha256 at HEAD: `ac63101041463094b1bc0013dc0990b3a4a87b643ae1567aa21af6ad0c1799dc`. It is unchanged
since G0.

## Task 2 -- re-review and the developer's acknowledgement

`64-REVIEW-R2.md` was committed alone at `f4ab336e2e`:
- Frontmatter `critical: 0`; 4 warnings (WR64R2-01..04) and 2 info items (IN64R2-01..02).
- `files_reviewed_list` names CHECK64R2, CLASSIFY-R2, REGEN and the dispatch rule (`SURFACE_OK 4`).
- No original ID is reused (`^### (CR|WR|IN)64-` count 0).

The reviewer reproduced CR64-01 itself, in memory:
- In the WOUT record, a W13 Stop under a single-hyphen heading and under an en-dash heading each gave
  `D11.record_parse` + `D11.stop`.
- In the suite record, either heading gave `D7.record_heading`.
- In REGEN, `halt_reasons` gives the malformed reason followed by Stop, and `admitted_ids` raises RecordError.

Disposition table, one row per original ID:

| Disposition | IDs |
|---|---|
| closed | CR64-01, WR64-01, WR64-02, WR64-03, WR64-06, WR64-07, IN64-04 |
| ruled | WR64-04, IN64-01, IN64-02 (G01 "Carry as named debt"); WR64-05 (G02 "Carry, latent") |
| carried | IN64-03, IN64-05, IN64-06 |

**Step 3a, a blocking acknowledgement asked by the orchestrator's own AskUserQuestion on 2026-11-25:**

**Question as asked (verbatim):** "Phase 64 gap round re-review (64-REVIEW-R2.md, f4ab336e2e): 0 critical, 4 warnings (WR64R2-01: REGEN --apply exits 1 with a traceback rather than the exit-3 refusal on a malformed heading, fails safe; WR64R2-02: the appended rule sentence claims more coverage than CHECK64R2 has; WR64R2-03: CLASS.collected compares typed counts only; WR64R2-04: nothing keeps the check and classifier files unedited), 2 info. Disposition of the 14 original findings: 7 closed (CR64-01, WR64-01/02/03/06/07, IN64-04, reproduced by the reviewer), 4 ruled (WR64-04, IN64-01, IN64-02 under G01; WR64-05 under G02), 3 carried (IN64-03/05/06). Proceed to phase verification, or stop?"

**Options offered, in order:**

- `Proceed to verification` -- "The 4 R2 warnings and 2 info items are carried by name to the v6.5 milestone audit with the other carried items. I then tick WREC-01, WOUT-01 and WREG-01 by hand before running the verifier, and update STATE and ROADMAP by hand after it."
- `Stop` -- "Pause the phase here. Nothing is verified, ticked or closed."

**Option selected (verbatim):** "Proceed to verification"

**Free-text notes (verbatim):** none

## Carried to the v6.5 milestone audit (by name)

- From this re-review: WR64R2-01 (REGEN `--apply` gives an uncaught RecordError, exit 1, on a malformed heading; it
  fails safe), WR64R2-02, WR64R2-03, WR64R2-04, IN64R2-01 and IN64R2-02.
- From the first review: IN64-03, IN64-05 and IN64-06.
- Ruled carries: WR64-04, IN64-01 and IN64-02 (G01); WR64-05 (G02).
- Earlier carries: the N07 miscite-sealing question (64-06), the CHECK64 self-test D7 fixture (64-10, closed for R2
  under G03), and the D64-08 debt line (64-10).

## Deviations

- The plan's order puts the SUMMARY commit before the step 3a question. The SUMMARY was written after the answer, so
  that it records the answer verbatim.
- 64-14's verify-wording defect: its `grep -c 'FAIL'` counts the word `FAILED` in synthetic finding text. The orchestrator
  re-measured it (`^FAIL` count 0; SELF-TEST 31/31), and it is recorded here.

## Self-Check: PASSED
