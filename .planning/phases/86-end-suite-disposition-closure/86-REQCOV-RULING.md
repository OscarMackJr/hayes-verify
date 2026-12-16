---
phase: 86-end-suite-disposition-closure
ruled: 2026-12-16
---

# Phase 86 round-2 requirements-coverage ruling (86-REQCOV-RULING.md; named outside the REVIEW* record family)

The developer gave this ruling through AskUserQuestion on 2026-12-16, during 86-19 Task 3 Part B. It came after the
86-18 SUMMARY commit and before the run-record commit. The selection is copied verbatim. The orchestrator wrote only
the question and the options, and it did not rule.

## R86-P2-13 CDEND-01 in the SUMMARY frontmatter of 86-18, 86-19 and 86-20

Evidence as stated: plans 86-18, 86-19 and 86-20 list `requirements: [CDEND-02, CDEND-01]` (CDEND-01 "cited only"),
but pin the SUMMARY frontmatter to `requirements-contributed: [CDEND-02]`. The in-suite gate
`tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list` (CDREC-01, D80-09)
reports a plan id that is in neither list as `uncovered`. It has been red at HEAD since the 86-18 SUMMARY commit
68e4f8c289 (`sum .planning/phases/86-end-suite-disposition-closure/86-18-SUMMARY.md: uncovered: CDEND-01 at
68e4f8c289`; `1 failed, 14 passed`, `$SR/86-19-frontmatter.txt`). The end-suite run is unaffected, because both passes
ran before that commit.

Question as asked: "Phase 86: plans 86-18, 86-19 and 86-20 list `requirements: [CDEND-02, CDEND-01]` (CDEND-01 'cited
only') but pin the SUMMARY frontmatter to `requirements-contributed: [CDEND-02]`. The in-suite gate
tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list (CDREC-01, D80-09)
reports a plan id in neither list as `uncovered`, and is red at HEAD since the 86-18 SUMMARY commit 68e4f8c289
(`uncovered: CDEND-01`). The end-suite run is unaffected (both passes ran before that commit). The 86-19 SUMMARY is
written but not committed. Agent recommendation (not a ruling): list CDEND-01 as contributed -- it is not a tick
(requirements-completed stays []). How should this be handled?"

Options offered:
- "Add CDEND-01 to contributed (Recommended)": "86-18 SUMMARY gets `requirements-contributed: [CDEND-02, CDEND-01]` in
  a modify commit of that file alone; 86-19 is committed with the same line; 86-20's executor is told the same in its
  dispatch brief. requirements-completed stays []; nothing is ticked. Each SUMMARY discloses the deviation from its
  plan's pinned text, citing this ruling."
- "Keep the plan text; carry the red": "SUMMARYs keep `[CDEND-02]` as pinned; the frontmatter test stays red at HEAD (3
  uncovered lines after 86-20) and is carried to the phase verification and review as a disclosed finding."

Selection: "Add CDEND-01 to contributed (Recommended)"

Effect: the SUMMARY frontmatter of 86-18, 86-19 and 86-20 reads `requirements-contributed: [CDEND-02, CDEND-01]` with
`requirements-completed: []`. The plan files are not edited, and no requirement is ticked.

## Not ruled

86-21 lists `requirements: [CDEND-03, CDEND-02]`, so its pinned frontmatter is not affected and is not changed by this
ruling.
