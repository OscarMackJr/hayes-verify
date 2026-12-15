---
phase: 86-end-suite-disposition-closure
ruled: 2026-12-15
---

# Phase 86 round-2 collect-count ruling (86-WHOLE-RULING.md; named outside the REVIEW* record family)

The developer gave this ruling through AskUserQuestion on 2026-12-15, after plan 86-18 stopped at Task 1 and before
FROZEN1 was made. The selection is copied verbatim. The orchestrator wrote only the question and the options, and it
did not rule.

## R86-P2-12 The pinned whole count of 86-18, 86-19 and 86-20

Evidence as stated: 86-18 stopped on its STOP rule "`WHOLE` not 10072". The freeze-candidate collect-only at
e01eab1921 measured `10117 tests collected` (EXIT=0; `C:/temp/v72-p86/86-18-collect-whole.txt`, re-read by the
orchestrator). The plans' 10072 is the manifest's stored `unsharded_collected`; the stored counts run 45 below a real
collect in the same three shards as in v7.1 (shard-1 +38, shard-5 +1, shard-6 +6; v7.1 manifest 10005, real collect
10050, 83-PREREG `whole_collected` 10050). BASELINE 10050 and GONE 0 are as planned; NEW is 67, not 22; no new node is
in an untracked file. Nothing was committed; porcelain 266.

Question as asked: "How should I proceed?"

Options offered:
- "Amend plans, re-dispatch (Recommended)": "Change the pinned values in 86-18/19/20 to the measured WHOLE 10117 and
  NEW 67, using a checked byte-replace script and a commit containing only the plan files. Record the reason, then send
  86-18 again from Step 0. This follows v7.1's use of the real collect, and the 86-01 'Amend plan, re-dispatch'
  precedent."
- "List the 67 first"
- "Stop here"

Selection: "Amend plans, re-dispatch (Recommended)"

Effect: in 86-18-PLAN.md, 86-19-PLAN.md and 86-20-PLAN.md, every pinned whole count 10072 becomes 10117 and every
expected NEW 22 becomes 67. The manifest's own stored values (86-18 § Fixed values, "Manifest at HEAD") are facts about
the file and are not changed. The amended plans are committed alone, then 86-18 is dispatched again from Step 0.

## Not ruled

Nothing else is changed. The executor's collect-only ran without `-B` (its disclosed deviation); that is recorded, not
ruled.
