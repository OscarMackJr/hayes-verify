---
phase: 32-demo-1-acceptance-certification
plan: 10
subsystem: testing
tags: [acceptance-gate, review-packet, figure-fidelity, no-conclusion-check, ACCEPT-03]
requires:
  - phase: 32-06
    provides: the pinned gate constants and the unruled checkpoint record
  - phase: 32-05
    provides: the committed acceptance packet
provides:
  - 32-ACCEPTANCE-REVIEW-PACKET.md, the document the developer reads at the gate
  - the figure derivation and fidelity check, the question fidelity check and the no-conclusion check
affects: [32-07, 32-08]
key-files:
  created:
    - .planning/phases/32-demo-1-acceptance-certification/32-ACCEPTANCE-REVIEW-PACKET.md
  modified:
    - tests/test_demo1b_acceptance_gate_record.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md
requirements-completed: []
metrics:
  tasks: 3
  files: 3
  completed: 2026-10-03
---

# Phase 32 Plan 10: Acceptance review packet Summary

The review packet the developer will read at 32-08, with ten added tests (gate file 12 to 22) that
hold every figure in it equal to the committed acceptance packet and replay record, every question
and option equal to the pinned gate constants, and every non-Questions line free of an agent
conclusion, including a conclusion hidden in a quoted or backticked span.

N0 (`git status --porcelain | wc -l`) was 265 before the plan and 265 after every commit.

## Commits

- `0cdd0e650f` Task 1: `expected_review_figure_lines`, `review_packet_figure_problems`, two tests over synthetic records, ledger.
- `2ece3f7f74` Task 2: the packet, `PACKET_REQUIRED_*`, four tests, ledger.
- `af03f36585` Task 3: question fidelity and the no-conclusion rule, four tests, ledger.

## Test results (verbatim summary lines)

- Task 1 verify (gate file, governance, consumption record, line-length gate): `56 passed in 35.90s`
- Task 2 verify: `60 passed in 25.91s`
- Task 3 gate file alone: `22 passed in 0.68s`; Task 3 verify / P32-S1: `64 passed in 25.09s`
- P32-S2 invocation 1: `92 passed in 62.31s (0:01:02)`
- P32-S2 invocation 2 (`tests/test_demo0_*.py`): `1119 passed in 3392.38s (0:56:32)`

The 9 per-check disarm-and-restore REDs (2, 3 and 4 per task), none an import or missing-file error,
every restore sha256-equal, are in `32-RED-OBSERVATIONS.md` under `## 32-10 Task 1 -- figure
functions`, `## 32-10 Task 2 -- review packet` and `## 32-10 Task 3 -- fidelity and conclusions`.
The Task 3 acceptance one-liner printed `[] True True []`. The packet holds no CR byte, 12 level-two
headings, `NOT YET RUN BY THE ORCHESTRATOR` on exactly 2 lines and 21 control status lines.

## What the packet is

Generated, not typed: a scratchpad script (outside the repository) calls
`expected_review_figure_lines` over the two committed documents and copies the 13 disclosure titles
and statements, the pinned question blocks and the charter sentence from their committed sources.
The two orchestrator slots under Replay read exactly `NOT YET RUN BY THE ORCHESTRATOR` and are open.
The packet states no option preference and no conclusion on any item, says exit code 0, a
byte-identical replay and a sealed package are not acceptance, names the refusal position, refusing
check and exit code rows as `NOT_CARRIED_BY_THE_PACKAGE` (D32-18, D32-20), names the three rule rows
(D32-21), and says the acceptance state follows the ACCEPTANCE item alone (D32-13).
The Task 2 packet needed no correction in Task 3.

## Deviations from Plan

**1. [Interpretation] `RECORDED_SELECTION_PATTERN` reads `Selected, verbatim:` lines only.** The
plan names that line form for rule (iii) and lists the committed gate records among the sources,
but those records use a different line (`Option selected (verbatim):`). I followed the plan's
pattern literally, so the gate records contribute through rule (i) (verbatim substring of six or
more words) and rule (ii) (single tokens) only. No span in the packet needed otherwise.

**2. [Rule 1 - tooling] Escape handling.** A first heredoc patch wrote a raw CR and LF into two
string literals (the harness collapses `\\`); ruff reported it. Corrected before any commit by a
scratch script using `chr()`; no commit contains the defect. Python 3.12 `read_text` also translates
a lone CR, so the repair read with `open(..., newline="")`. No forbidden git command and no
hook-denied edit was attempted.

**3. [Scope note] P32-S1 after Tasks 1 and 3** was taken from the task's own verify run, which
runs the governance, consumption-record and line-length tests in the same invocation (gate file
added), so no separate S1 invocation was made. P32-S2 was run once, after the last task.

## No ruling recorded

Nothing in this plan asks, infers or pre-fills a ruling on ACCOUNTED, TRACEABLE or ACCEPTANCE.
`32-CHECKPOINT-ACCEPTANCE-GATE.md` is untouched. The packet repeats earlier rulings only as quotes
with their record and full commit SHA.

## Threat Flags

None. The test file reads tracked planning and docs files and one git commit object per cited
SHA through `read_commit`; it writes nothing.

## Self-Check: PASSED

Created and modified files exist; commits `0cdd0e650f`, `2ece3f7f74`, `af03f36585` exist; STATE.md,
ROADMAP.md, REQUIREMENTS.md and .gitignore untouched.
