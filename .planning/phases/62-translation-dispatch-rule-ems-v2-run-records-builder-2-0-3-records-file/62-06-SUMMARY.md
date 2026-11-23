---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 06
subsystem: governance / dispatch check
tags: [gap-closure, wgov-01, r62-s1]
requires: [62-05]
provides: [tree-independent dispatch-check self-test]
key-files:
  created: []
  modified:
    - .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-DISPATCH-CHECK.py.txt
requirements-completed: []
completed: 2026-11-23
---

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

# Phase 62 Plan 06: dispatch-check self-test gap closure Summary

**62-DISPATCH-CHECK.py.txt self-test cases s88/s89 now plant a unique line, so `SELF-TEST 89/89` holds at HEAD and at
an end before plan 62-03; the check itself is unchanged and prints `PROBLEMS 0` with 6 plans.**

Ruling: R62-S1, "Gap plan 62-06 (Recommended)" (62-WREG-RULINGS.md, EV62-Q c5b3102bae). Running it in the main session
instead of dispatching an executor is an agent pick under the developer's "continue unattended using recommended
actions".

## Commit

- `1d8d508c3e4e1c4d924cbb8fc100590a5d24acc7` -- adds 62-06-PLAN.md, modifies 62-DISPATCH-CHECK.py.txt (numstat 2/2).

## Change (verbatim diff of the check)

```
     def mod_unlisted(t):
-        t["whole"] = t["whole"] + ["M\t" + MANIFEST]
+        t["whole"] = [x for x in t["whole"] if x != "M\t" + MANIFEST] + ["M\t" + MANIFEST]
...
     def add_unlisted_at_parent(t):
         p = "tests/test_ems_v2_run_records.py"
-        t["whole"] = t["whole"] + ["A\t" + p]
+        t["whole"] = [x for x in t["whole"] if x != "A\t" + p] + ["A\t" + p]
```

## Evidence

- `--self-test`, `--end HEAD --self-test`, `--end 702cd81c6113c2155dc798a30f0dffcb9f982898 --self-test`: each exit 0,
  `SELF-TEST 89/89`, no FAIL line (before the commit; the plan's verify re-ran all three after it, exit 0).
- `--end HEAD` after the commit: `PLANS 6`, `PROBLEMS 0`. `TASK1_OK`. Porcelain 268.

## Deviation from the offered option text (disclosed)

The option the developer selected was described as "s88/s89 plant paths that are never in the diff". A fresh path
cannot serve s89: D9 counts an `M` line as a modification only for the seam paths and the manifest, all of which can be
in the real diff. The fix instead removes any identical line before planting, so the planted path appears exactly once
whatever the tree holds. That achieves the ruled aim ("the self-test no longer depends on the tree") with the planted
paths unchanged. Orchestrator choice, not a ruling.

## Self-Check: PASSED
