---
phase: 28-w1-diagnosis-blocking-ruling
plan: 05
subsystem: testing
tags: [checkpoint-record, review-packet, human-checkpoint, demo1b, w1-gate, fixture-only]

# Dependency graph
requires:
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-01: tests/test_demo1a_w1_diagnosis.py (the W1 diagnosis tests DIAG-01 cites)"
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-02: docs/demo1b/DEMO_1B_W1_PREDICTION.json/.md, committed alone at
      bb3c009e3a385d1e6a369ffb99964934f5a84704, sha256
      33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704"
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-03: tests/test_demo1a_phase28_governance.py (no-write sweep,
      exit_code_paragraph_problems, PHASE_TWENTY_EIGHT_SCANNED_FILES)"
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-04: docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md (the written diagnosis record this
      packet quotes and points to)"
  - phase: 27-certification-the-closing-review-gate
    provides: "27-08/27-11: tests/test_demo1a_certification_gate_record.py's generic
      record/packet grammar helpers, reused unchanged"
provides:
  - "tests/test_demo1a_w1_gate_record.py: ITEM_IDS (TRANSPORT, CRITERION), their headers,
    titles, pinned QUESTIONS, OFFERED_OPTIONS and OPTION_DESCRIPTIONS (D28-11), and fifteen
    test_checkpoint_* structural tests that hold both before and after the orchestrator's ruling"
  - "28-REVIEW-PACKET.md: the agent-written packet for the two gate items, 'Prepared by an
    agent. It rules on nothing.'"
  - "28-CHECKPOINT-W1-GATE.md: the unruled skeleton record, both items NOT YET ASKED / NOT YET
    RULED, never auto-approvable, committed alone (packet commit 14cb7155a4) before any
    tracking write"
  - "tests/test_demo1a_phase28_governance.py: tests/test_demo1a_w1_gate_record.py added to
    PHASE_TWENTY_EIGHT_SCANNED_FILES (one added line)"
affects: [28-w1-diagnosis-blocking-ruling (28-06), 29-live-contracts,
  31-go-no-go-checkpoint-and-the-authorized-run]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Independent-item checkpoint grammar (D28-12): _asked_item_problems(text) checks each
      item's recorded question/options only when that item is actually asked
      (_record_asked_question returning non-None), and separately flags a ruled-but-never-asked
      item -- so a partial ruling on one item never silently passes or fails the other."
    - "Local, not-imported record/packet helpers when the Phase 27 originals take a
      certification-shaped dict: _ruled_variant, _synthetic_record, _record_shape_problems,
      _gate_packet_fidelity_problems and _synthetic_gate_packet are hand-written here, scoped to
      the module-level ITEM_IDS tuple, because their Phase 27 namesakes derive their item set
      from all_item_ids(certification), which this two-item gate has no equivalent of. The
      purely regex-driven helpers (_item_sections, ruled_selection, _question_item_sections,
      _record_asked_question, _record_offered_options_line, _option_lines,
      _ruling_body_problems, _synthetic_ruling_body) needed no local equivalent: none of them
      references a fixed item-id set."

key-files:
  created:
    - tests/test_demo1a_w1_gate_record.py
    - .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md
    - .planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md
  modified:
    - tests/test_demo1a_phase28_governance.py

key-decisions:
  - "One commit for both tasks (14cb7155a4), per Task 2's own action text ('Commit the four
    files together with explicit paths (H8)') -- Task 1's own action text defers the commit
    ('Do not commit yet')."
  - "ruled_notes was not imported, though the plan's action text lists it alongside the other
    eight reused names. None of the fifteen tests or their helpers needed an item's free-text
    notes (the pinned <behavior> list has no notes-matching requirement), and importing it
    unused would have failed ruff F401 -- confirmed by reading ruled_notes before deciding to
    drop it, per the plan's own 'confirm by reading each before use' instruction."

patterns-established:
  - "_asked_item_problems(text): generic 'was this item asked what it should have been asked,
    and is a ruled item's selection an offered label or Other' check, reusable by any later
    Phase 28-31 checkpoint that adds items to this same grammar."

requirements-completed: [DIAG-04]

# Metrics
duration: ~45min (approximate; PLAN_START_TIME was not captured at session start)
completed: 2026-09-27
---

# Phase 28 Plan 05: The W1 Blocking Gate's Packet and Unruled Skeleton Summary

**The pinned TRANSPORT/CRITERION gate constants and their fifteen-test structural family
(`tests/test_demo1a_w1_gate_record.py`), plus the agent-written `28-REVIEW-PACKET.md` and the
fully-unruled `28-CHECKPOINT-W1-GATE.md` skeleton -- no ruling asked, filled or inferred by this
plan.**

## Performance

- **Duration:** ~45 min (approximate)
- **Tasks:** 2 completed
- **Files modified:** 4 (3 created, 1 modified)

## Accomplishments

- `tests/test_demo1a_w1_gate_record.py` (new) -- pins `ITEM_IDS = ("TRANSPORT", "CRITERION")`,
  `ITEM_HEADERS`, `ITEM_TITLES`, `QUESTIONS`, `OFFERED_OPTIONS` and `OPTION_DESCRIPTIONS`
  verbatim from this plan's own `<gate_constants>` (D28-11 -- Claude's discretion on wording, no
  recommendation label), plus `PREDICTION_SHA256`, `NEVER_AUTO_APPROVED_STATEMENTS` (the seven
  strings the record's header text must name) and `PACKET_REQUIRED_STATEMENTS` (the fifteen
  strings the packet must carry). Fifteen `test_checkpoint_*` tests:
  1. names both items exactly once, in order
  2. exactly one `### Developer Ruling` section per item
  3. every ruling section unruled or carries verbatim provenance (holds on the committed
     skeleton; proven non-vacuous by test 4)
  4. the shape check fires on a malformed ruling (missing provenance, unquoted option, a
     dropped item section) -- in memory only
  5. the Phase 21 parser (`ruling_record_problems`) reads exactly the unruled items as
     `RULING_SECTION_NOT_YET_RULED`, including both one-item-ruled variants (D28-12): only
     TRANSPORT ruled reports exactly `RULING_SECTION_NOT_YET_RULED: 2`; only CRITERION ruled
     reports exactly `RULING_SECTION_NOT_YET_RULED: 1`
  6. every asked item records its pinned question and options (holds vacuously on the skeleton)
  7. the asked-item check fires on an altered question, an altered label, and a ruled-but-
     never-asked item -- in memory only
  8. no label, description or question carries a recommendation
  9. every header is at most twelve characters
  10. the record states it is never auto-approvable (all seven `NEVER_AUTO_APPROVED_STATEMENTS`)
  11. the packet opens "Prepared by an agent. It rules on nothing."
  12. the packet presents both items verbatim (fidelity, no recommend, no `%`)
  13. the packet fidelity check fires on a dropped item, an altered description and a
      reordered option pair -- in memory only
  14. the packet states exit code only beside `NO_CONTROL_RESOLVED`
      (`exit_code_paragraph_problems`, reused from 28-03/28-04)
  15. the packet carries every `PACKET_REQUIRED_STATEMENTS` entry
- `28-REVIEW-PACKET.md` (new) -- opens "Prepared by an agent. It rules on nothing."; states the
  item list (TRANSPORT, CRITERION), independence (D28-12) and the never-auto-approved rule
  (`workflow.auto_advance`, `workflow._auto_chain_active`, `workflow.human_verify_mode`, D28-14,
  the 2026-09-17 standing ruling); `## Already ruled, not asked again` (the Phase 27 gate
  rulings, v4.1 start rulings Q1-Q11 including Q2, D28-01 through D28-14, CLAUDE.md's protected
  02-06 ruling); `## What the diagnosis found` (the 21/21 rule-absent-at-position-4 finding, both
  legs in one sentence each, Path B's position-3 refusal, no new EMS request, the run-level
  reading with "A green pipeline is not acceptance.", the prediction's path/sha256/commit, the
  dated local EMS HEAD note quoted verbatim from 28-04-SUMMARY.md); `## Questions as they will be
  asked` with `### TRANSPORT` and `### CRITERION` reproducing the pinned grammar exactly;
  `## TRANSPORT` (each option's consequence, the single-use authorization's rules, "What counts
  as started is a question Phase 31 asks; this packet does not answer it."); `## CRITERION`
  (quoting `demo1a_control_evaluators.py`'s "No per-control pass criterion is declared anywhere
  in this milestone's source artifacts." verbatim, each option's consequence, and that the item
  is recorded even if TRANSPORT is ruled not to proceed).
- `28-CHECKPOINT-W1-GATE.md` (new) -- the unruled skeleton, mirroring
  `27-CHECKPOINT-DEMO1B-GATE.md`'s header-paragraph shape: written-by-an-agent, only-the-
  orchestrator-writes-a-ruling, committed-alone, partial-ruling-closes-only-what-it-covers, and
  never-auto-approvable paragraphs, then `## TRANSPORT` and `## CRITERION` sections each reading
  `NOT YET ASKED` / `NOT YET RULED`.
- `tests/test_demo1a_phase28_governance.py` -- one line added to
  `PHASE_TWENTY_EIGHT_SCANNED_FILES`; 0 lines removed.

## Task Commits

1. **Task 1: The gate constants and the structural checkpoint test family (RED until Task 2's
   files exist)** -- no commit made in this task, per its own instruction ("Do not commit yet").
2. **Task 2: Write the review packet and the unruled skeleton record, go green, commit** --
   `14cb7155a4` (test) -- `tests/test_demo1a_w1_gate_record.py` (created),
   `.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md` (created),
   `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md` (created),
   `tests/test_demo1a_phase28_governance.py` (one line added). This is the packet commit
   28-06 measures tracking order from.

**Plan metadata:** this SUMMARY's own commit (see Self-Check below) -- STATE.md/ROADMAP.md/
REQUIREMENTS.md and gsd-sdk state/roadmap/phase/requirements helpers are explicitly out of scope
for this plan, per plan hazard H7 and this dispatch's own objective.

## Verify Outputs (verbatim)

**Task 1 automated verify** (`-k "fires or recommendation or twelve"`, before Task 2's files
existed):
```
5 passed, 10 deselected in 0.27s
```

**Task 1 acceptance checks:**
```
grep -c "def test_checkpoint_" tests/test_demo1a_w1_gate_record.py  -> 15
grep -c "tests/test_demo1a_w1_gate_record.py" tests/test_demo1a_phase28_governance.py  -> 2
git diff --numstat -- tests/test_demo1a_phase28_governance.py  -> 1  0  (0 deleted lines)
ruff check tests/test_demo1a_w1_gate_record.py tests/test_demo1a_phase28_governance.py
  -> All checks passed!
CR-byte count of tests/test_demo1a_w1_gate_record.py -> 0
```

**Task 2 automated verify** (over the committed skeleton and packet):
```
(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2'],
 [('CRITERION', None), ('TRANSPORT', None)], [None, None], 0)
```
(exit 0 -- both items unruled, both questions `NOT YET ASKED`, no CR byte)

**Task 2 whole-file run** (`tests/test_demo1a_w1_gate_record.py`):
```
15 passed in 0.28s
```

**`tests/test_demo1a_phase28_governance.py`** (backgrounded, ~85s):
```
37 passed in 84.54s (0:01:24)
```

**`tests/test_lint_line_length_regression.py`:**
```
8 passed in 1.74s
```

**`ruff check tests/test_demo1a_w1_gate_record.py tests/test_demo1a_phase28_governance.py`:**
```
All checks passed!
```

**CR-byte count, both `.planning/phases/28-w1-diagnosis-blocking-ruling/*.md`:** `0` each.
**`grep -c "Option selected (verbatim)" 28-CHECKPOINT-W1-GATE.md`:** `0`.

**Post-commit acceptance:**
```
A	.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md
A	.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md
M	tests/test_demo1a_phase28_governance.py
A	tests/test_demo1a_w1_gate_record.py
```
`git diff --diff-filter=D --name-only HEAD~1 HEAD`: empty (no deletions).
`git status --porcelain | wc -l`: 269 before staging (baseline 265 + 3 new untracked files + 1
newly-modified tracked test file), 265 after commit -- baseline restored exactly.

## Files Created/Modified

- `tests/test_demo1a_w1_gate_record.py` -- new, ~610 lines, the pinned gate constants and the
  fifteen-test structural checkpoint family.
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md` -- new, the
  agent-written packet.
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md` -- new, the
  unruled skeleton record.
- `tests/test_demo1a_phase28_governance.py` -- +1 line (`PHASE_TWENTY_EIGHT_SCANNED_FILES` now
  names this plan's own test file), 0 deleted.

## Decisions Made

- **`ruled_notes` dropped from the import list.** The plan's action text names it alongside the
  other eight reused Phase 27 helpers, but none of the fifteen tests or their helpers needed an
  item's free-text notes -- the pinned `<behavior>` list has no notes-matching requirement.
  Confirmed by reading `ruled_notes` before deciding (per the plan's own "confirm by reading each
  before use" instruction); importing it unused would have failed `ruff` `F401`.
- **`_ruled_variant`, `_synthetic_record`, `_record_shape_problems`,
  `_gate_packet_fidelity_problems` and `_synthetic_gate_packet` are local, not imported**, exactly
  as the plan's action text specifies -- their Phase 27 namesakes take a `certification` dict and
  derive their item set via `all_item_ids(certification)`, which this two-item gate has no
  equivalent of. The purely regex-driven helpers the plan does list for import
  (`_item_sections`, `_option_lines`, `_question_item_sections`, `_record_asked_question`,
  `_record_offered_options_line`, `_ruling_body_problems`, `_synthetic_ruling_body`,
  `ruled_selection`) needed no local equivalent: each was confirmed, by reading it, to reference
  no fixed item-id set.
- **The packet's "A green pipeline is not acceptance." sentence is kept on one unbroken physical
  line** (see Deviations below) -- the identical pitfall 28-04-SUMMARY.md's Deviation 3 already
  named for a different sentence in the diagnosis record.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_ITEM_HEADING_RE` missing `re.MULTILINE`.**
- **Found during:** Task 2's first run of the gate-record test file, before the commit.
- **Issue:** `_ITEM_HEADING_RE = re.compile(r"^## (\S+) — ")` was defined without
  `re.MULTILINE`, so `.findall(text)` over the whole record matched nothing (`^` only anchored at
  the very start of the string), and `test_checkpoint_record_names_both_items_exactly_once_in_order`
  failed with an empty list.
- **Fix:** added `re.MULTILINE` to the compiled pattern, matching
  `test_demo1a_certification_gate_record.py`'s own `_ITEM_HEADING_RE` definition exactly.
- **Verification:** `tests/test_demo1a_w1_gate_record.py` -> `15 passed`.
- **Committed in:** `14cb7155a4` (the fix landed before the only commit).

**2. [Rule 1 - Bug] A line break inside the required verbatim sentence "A green pipeline is not
acceptance."**
- **Found during:** Task 2's first run of the gate-record test file, before the commit.
- **Issue:** the packet's `## What the diagnosis found` bullet wrapped this sentence across a
  Markdown line (`... A green\n  pipeline is not acceptance.`), so the exact-substring check for
  `PACKET_REQUIRED_STATEMENTS` failed on it -- the newline, not a space, separated the two halves.
  Identical shape to 28-04-SUMMARY.md's Deviation 3, in a different file.
- **Fix:** moved the line break to fall before the sentence rather than inside it, so "A green
  pipeline is not acceptance." sits on one unbroken physical line.
- **Verification:** `test_checkpoint_packet_carries_every_required_statement` re-run,
  `15 passed` for the whole file.
- **Committed in:** `14cb7155a4` (the fix landed before the only commit).

---

**Total deviations:** 2 (both Rule-1 bugs, both fixed before the only commit; the file was never
committed in its first-draft form). No scope creep; no `src/` file touched; no tracking file
touched, per this dispatch's explicit instruction. No ruling asked, filled or inferred anywhere
in this plan.

## Issues Encountered

- Backgrounded `tests/test_demo1a_phase28_governance.py` run took ~85s (H6 honoured: expected to
  exceed 60s, redirected to the session scratchpad, read from the log's own final summary line,
  never a piped exit code). No two pytest processes ran concurrently at any point (`ps -W`
  checked before each run).
- No bare `python` was used anywhere (T-1-28). No `--basetemp` was used anywhere. No `git clean`,
  `git reset`, `git stash`, `git checkout --` or `git restore` was used anywhere (H3). No
  repo-wide `ruff check` was run; only the two files this plan edits were linted (H4).

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- DIAG-04's packet and skeleton exist in the Phase 21/23/27 pattern: agent-prepared, rules on
  nothing, two independent items (D28-12) with measured, unlabelled options (D28-11),
  structurally tested to hold before and after the ruling.
- The packet commit `14cb7155a4` is the commit 28-06 measures tracking order from: it is the
  single commit that introduced `28-REVIEW-PACKET.md` and `28-CHECKPOINT-W1-GATE.md`, and it
  touched no tracking file.
- Both items in `28-CHECKPOINT-W1-GATE.md` read `NOT YET ASKED` / `NOT YET RULED`: no ruling has
  been asked, filled or inferred by this plan or any prior one. 28-06 is where the orchestrator
  performs the actual checkpoint (its own `AskUserQuestion`, one call per item, in the main
  session) and records the verbatim answers.
- No blockers to 28-06. `src/hayes_verify/*.py` remains entirely untouched by this plan.
- **Tracking files not updated by this executor, per explicit instruction (plan hazard H7):**
  `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are unchanged by
  this plan's own work; the orchestrator writes those by hand after this SUMMARY is committed --
  and, per this dispatch's own instruction, no tracking write may follow the packet commit until
  the developer's ruling-record commit (28-06).

---
*Phase: 28-w1-diagnosis-blocking-ruling*
*Completed: 2026-09-27*

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_w1_gate_record.py`
- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md`
- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md`
- FOUND: commit `14cb7155a4` (Task 2's packet + skeleton + test-family commit)
