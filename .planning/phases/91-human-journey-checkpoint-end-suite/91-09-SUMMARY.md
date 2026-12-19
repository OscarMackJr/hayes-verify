---
phase: 91-human-journey-checkpoint-end-suite
plan: 09
subsystem: end-suite classifier (CHECK91)
tags: [gap-closure, classify83, reason_changed, run-rulings, R91-E04, RCEND-02]
requires: [91-05]
provides: [reason_changed routed through red_case, six 91-09 self-test cases]
affects: [91-06 re-classification over $SR/effective, 91-07 CHECK91_SAME and CHECK91_GATE]
tech-stack:
  added: []
  patterns: ["a registered red whose first E line changed is judged by the run rulings, as an unregistered red is"]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-09-SUMMARY.md
  modified:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt
requirements-completed: []
requirements-contributed: [RCEND-02]
key-decisions:
  - "Case 6 calls classify83 directly, the way judge does, rather than adding a judge keyword, so the only removed line in the diff is the branch line -- agent pick (not a ruling)"
metrics:
  duration: "about 15 min"
  completed: 2026-12-18
---

# Phase 91 Plan 09: CHECK91 reason_changed through the run rulings Summary

Under ruling R91-E04 ("Extend CHECK91, RED first"), `classify83` now sends its reason_changed branch through
`red_case`. A registered red whose first E line changed, and whose node is named by exactly one Accept run ruling,
is tallied `CLASS83 RULED <node> FAILED ## <ruling id>`. A Fix ruling on it gives `P91.ruled_fix_still_red`. No
ruling, a ruling on another node, or a node ruled twice leaves it `P91.reason_changed`.

## Change

- `classify83` (CHECK91 :845, formerly :842): the `else` arm changed from
  `finds.append((f"{n} {e['id']} {o}, {why}", "P91.reason_changed"))` to
  `red_case(n, o, f"{n} {e['id']} {o}, {why}", "P91.reason_changed")`.
- One header comment block added after the 91-04 block (3 lines).
- Six self-test cases added after the inherited case "classify: registered red failing with a new exception class".
  No existing case, rule body or constant changed.

## Self-test cases

| # | Case | Seen RED |
|---|------|----------|
| 1 | reason_changed: an Accept run ruling on the node is RULED | yes |
| 2 | reason_changed: an Accept (Recommended) run ruling on the node is RULED | yes |
| 3 | reason_changed: a Fix run ruling keeps it a finding | yes |
| 4 | reason_changed: an Accept on another node does not clear it | no (control, ok before and after) |
| 5 | reason_changed: a node ruled twice is ruled by neither | no (control, ok before and after) |
| 6 | reason_changed: the Accept is tallied RULED with the ruling id | yes |

Cases 4 and 5 are controls that pass before and after the change. They were never seen RED, and that is disclosed
here.

## Evidence (`$SP` = `C:/temp/v80-p91/plan`)

- **RED leg** (`$SP/91-09-red.txt`, branch unchanged): `EXIT=1`, last line `SELF-TEST 159/163`. These are the only
  FAIL lines:
  - `FAIL reason_changed: an Accept run ruling on the node is RULED: got ['P91.reason_changed'] want []`
  - `FAIL reason_changed: an Accept (Recommended) run ruling on the node is RULED: got ['P91.reason_changed'] want []`
  - `FAIL reason_changed: a Fix run ruling keeps it a finding: got ['P91.reason_changed'] want ['P91.ruled_fix_still_red']`
  - `FAIL reason_changed: the Accept is tallied RULED with the ruling id: got ['ruled-lines 0'] want ['ruled-line']`

  Every inherited case printed `ok`. Each RED failure is a wrong result, not an exception.
- **GREEN leg** (`$SP/91-09-green.txt`): `EXIT=0`, last line `SELF-TEST 163/163`, no line starting `FAIL`.
- **Diff scope** (`$SP/91-09-diff.txt`): there is one removed line, the branch's `finds.append(...
  "P91.reason_changed"))`. There are three hunks: `-7,0 +8,3` (header), `-842 +845` (the branch) and `-1725,0
  +1729,32` (self-test). `DIFF_SCOPE OK` is recorded in `$SP/91-09-start.txt`.
- **C91C_NEW** `c8816794d7c356aba89e1c156fcdf886dda2503b`. It was committed alone, and `--name-status` printed exactly
  `M	.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt`.
- **CHECK91 sha256**: before `3023411c99186a393dc5c99ce0028b203baf1cd72fb1f940cf43e54ca93ecbfd` (C91C e1689213c8,
  backup `$SP/91-09-check-before.py.txt`), after `f5e73f45915133a44c0be818775f8dac5b01e74cc3773b499188480f9a36ff50`.
- The porcelain count was 266 at the start and 266 after the CHECK91 commit.
- The only program run was CHECK91 `--self-test`, twice. No pytest process, shard or network was used.

## Disclosures

- (a) CHECK91 was edited after the freeze FROZEN1 641da05b57, under R91-E04. 91-07's CHECK91_SAME and CHECK91_GATE
  must therefore compare against C91C_NEW `c8816794d7` and `SELF-TEST 163/163`, not against e1689213c8 and
  `SELF-TEST 157/157`.
- (b) The orchestrator runs the re-classification over `$SR/effective` after the review, and the FINDINGS figure
  is its result. This plan does not claim either one.

## Deviations from Plan

None. Case 6 uses the "call `classify83` directly the way `judge` does" option that the plan offers. A first attempt
at the additive `judge` keyword was reverted by hand with the Edit tool before any run, and the sha256 was confirmed
equal to the backup.

## Self-Check: PASSED

- CHECK91 and this SUMMARY exist. Commit c8816794d7 exists, and `$SP/91-09-start.txt`, `91-09-red.*`,
  `91-09-green.*` and `91-09-diff.txt` exist.
