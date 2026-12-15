---
phase: 86-end-suite-disposition-closure
ruled: 2026-12-15
---

# Phase 86 round-2 rulings Q-R2-A and R86-P2-02 (86-QR2A-RULING.md; named outside the REVIEW* and RUN-RULINGS record families)

The developer gave these rulings through AskUserQuestion on 2026-12-15, before any round-2 plan was committed or
dispatched. Each selection is copied verbatim. The orchestrator wrote only the questions and the options, and it did
not rule. This file is not a run-rulings file: CHECK86 reads `86-RUN-RULINGS.md` only, and this file uses no
`## R86-E..` heading.

## R86-P2-Q2A Q-R2-A: how the shard manifest closes after a pass 2

Question as asked: "Q-R2-A: if pass 1 puts shard-3 at 3600 s or more, a pass 2 runs (D86-05). At the pass-2 freeze,
the shard manifest is left at measured: false and suite_estimates.json is emptied, which causes 2 certain reds. The
planner measured that the intended tool, measure-record, refuses on its union check, so it can't write the manifest.
How should the manifest close after a pass 2? (Roadmap success criterion 2 needs tests/suite_shards.json to carry
measured seconds with no shard at 3600 s or more.)"

Options offered:
- "A1: measured manifest (Recommended)": "Write the measured manifest from the pass-2 seconds through the tool's own
  measured_manifest function, restore suite_estimates.json to its FROZEN1 bytes, then confirm with the partition,
  six-tools and six-measurement test files. Meets success criterion 2 as written."
- "A2: revert to FROZEN1"
- "A3: leave as is"

Selection: "A1: measured manifest (Recommended)"

Effect: this applies only if a pass 2 runs. After pass 2, `tests/suite_shards.json` is written from the pass-2
seconds through `scripts/suite_shard_tools.py`'s own `measured_manifest` function, and `tests/suite_estimates.json`
is restored to its FROZEN1 bytes. Both happen in one commit after the last pass's end. The result is then confirmed by
running the partition, six-tools and six-measurement test files on the committed manifest. If no pass 2 runs, the
manifest and the estimates file are not touched.

## R86-P2-02 Two planner picks confirmed

Question as asked: "Two planner picks that may be rulings. (1) FIXED rows for checker plants cite
CHECK <path>::<plant> evidence: the 86-06 reading of CDEND-03's 'test or check'. (2) The 2 certain pass-2 reds are not
pre-registered; if pass 2 runs, each comes to you as its own Accept/Fix question (D86-04). Confirm both?"

Options offered: "Confirm both (Recommended)", "Pre-register the 2 reds", "Discuss".

Selection: "Confirm both (Recommended)"

Effect: (1) The CHECK form of FIXED evidence stands for checker plants. (2) The two predicted pass-2 reds
(`tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix` and
`tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them`)
are not pre-registered. If they occur, each is asked as its own D86-04 question.

## Not ruled

- The evidence form for the SHARD3-CEILING row after a pass 2. A1 implies the confirmation run of the ceiling test on
  the measured manifest, but no question named that row's evidence.
- What a Fix selection would mean for a red first seen in pass 2, when no third pass exists.
- Applying R86-STOP-01 to the planner-found R2P-01 (CHECK86 pass-1 `--freeze` cannot succeed in v7.2).

The orchestrator asks these separately if the revised plans still need them.
