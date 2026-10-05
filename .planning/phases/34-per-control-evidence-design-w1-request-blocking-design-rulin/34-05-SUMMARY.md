---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
plan: 05
subsystem: demo3 DESIGN-03 gate preparation
tags: [DESIGN-03, DESIGN-01, D34-10, D34-12, D34-20, fixture-only]
requires: [34-04]
provides:
  - tests/demo3_design_gate.py (frozen digest, seven pinned questions, packet and skeleton renderers, record parser)
  - 34-REVIEW-PACKET.md (built by code from derive's figures)
  - 34-CHECKPOINT-DESIGN-GATE.md (committed entirely unruled)
  - tests/test_demo3_design_gate.py (15 tests), shard-2 row
key-files:
  created:
    - tests/demo3_design_gate.py
    - tests/test_demo3_design_gate.py
    - .planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-REVIEW-PACKET.md
    - .planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-CHECKPOINT-DESIGN-GATE.md
  modified:
    - tests/suite_shards.json (one shard-2 row, appended sorted)
    - 34-RED-OBSERVATIONS.md (append-only)
requirements: [DESIGN-03, DESIGN-01]
---

# Phase 34 Plan 05: DESIGN-03 gate preparation Summary

The design record is frozen by digest, the review packet is built by code from the derivation's
figures with no agent conclusion, the seven questions are pinned verbatim, and the checkpoint
record is committed with every item NOT YET ASKED and NOT YET RULED. Nothing was asked and no
fork was answered.

## Commits

- 29391826c97e58ae39b83481c8e16de149520449  feat(34-05): freeze the design record digest and build the DESIGN-03 review packet (Task 1, 3 files)
- df2d97b4cf85c156b507c27edc3d65e0f8c97704  test(34-05): prove the review packet is computed, neutral and frozen, and the record unruled (Task 2, 3 files)
- 6e7974d7f93c974bd10740fcc8a56af32984f4d6  docs(34-05): record the pre-gate regression sample in the RED ledger (**K**, ledger only, last commit)

**K = 6e7974d7f93c974bd10740fcc8a56af32984f4d6.**
`FROZEN_DESIGN_RECORD_SHA256` = `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`
(equals `sha256sum docs/demo3/PER_CONTROL_DESIGN_RECORD.json` and the HEAD blob; present in the
packet and the checkpoint record).
With `PS` = `src tests docs/demo3 <packet> <record>`, `git diff --quiet "$K" HEAD -- $PS` exits 0
(measured at the end of the plan, HEAD = K).

## Results

- Gate file: `15 passed in 58.41s`.
- Sample 1, six demo3 files: `74 passed in 137.50s (0:02:17)`; 0 failed, 0 skipped (registered 74).
- Sample 2, governance files: `1 failed, 227 passed in 211.66s (0:03:31)`; the failed id
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` is a member
  of the known nine (32-VERIFICATION.md line 86).
- `tests/test_lint_line_length_regression.py`: `8 passed in 1.77s` after Task 1; it was also inside
  Sample 2 after Task 2 (green).
- Computed figures (not typed): SEAM, CRITERIA_SOURCE, VOCABULARY, PRESENCE_ONLY and CTRL_033 move
  fixture-evaluable counts in the permissive view; NO_CRITERION_OUTCOME and EMS_ACQUISITION give
  identical figures for every value, so the packet's `NO_MOVEMENT_LINE` appears in exactly those two
  sections and the questions' "does not change either count" sentence holds. Live-reachable is 0
  everywhere (all 21 real records refuse; 0 of 21 rows carry a catalog description).

## RED / GREEN

Seven real disarms, each restored byte-equal (sha256 compared) and each followed by a green full
file run (`15 passed`), all verbatim in 34-RED-OBSERVATIONS.md section 34-05 Task 2: `packet_problems`
disarmed, `moves_no_count` disarmed, `AGENT_CONCLUSION_PATTERN` disarmed, the exclusion of ruling
sections disarmed (the twin sentence is then found), `FROZEN_DESIGN_RECORD_SHA256` one hex digit
changed, the asked-question comparison disarmed, the unoffered-selection check disarmed.

## Deviations from Plan

**1. [Rule 1 - Bug] Test-side digit check.** The first full run was 14 passed, 1 failed: the new
test's "no count wording" check flagged the digits of `Phase 36` and `EMS-CTRL-033`. Repaired in
`tests/test_demo3_design_gate.py` (bare numbers only, `Phase 36` removed) before the Task 2 commit.
No helper, packet or record changed. It is disclosed in the ledger.

**2. [Rule 1 - Bug] Control names exempt from the preference scan.** The real control name
"Security Advisory Monitoring" contains `Advis`, which `PREFERENCE_RE` matches. The packet lists
rows by id and name as the plan requires, so `scannable_text` in the helper replaces each exact
design-record control name with a fixed token before the scan; every other word is still scanned.
The conclusion test uses `scannable_text` for the packet. This is an exemption for quoted record
data, disclosed here for the orchestrator.

**3. Fork-count reading.** `moves_no_count` is read as "every value of the fork gives the same
baseline and permissive figures" (across values), the only reading under which the plan's
EMS_ACQUISITION / NO_CRITERION_OUTCOME claim can hold; it does hold.

**4. Foreground runs.** The line-length gate (1.77 s) ran in the foreground; every other run over
one file ran in the background and was read from its own summary line.

## Disclosures

- The helper imports `demo3_field_measurement`, which resolves the real applicability records from
  `m.EMS_ROOT` as git objects at the pin through the resolver; no Bash command names that tree.
- No sweep-hook token appears in any file; no split literal was needed.
- `QUESTIONS` keep the plan's wording exactly; each is built as the pinned text plus the shared
  tail (`+`, not implicit concatenation across the tail), and the test retypes all seven.
- No network, credential, transmission or `demo1b_run`; no `(Recommended)` anywhere (counts 0 in
  the packet and the record); both new `.md` files and the ledger carry 0 CR bytes.
- Ledger commits show 0 removed lines (95/0 then 16/0).

## Threat Flags

None. No new network, auth, file-access or trust-boundary surface; the helper reads only committed
files and git objects at the pin.

## Orchestrator reminders

- Make no write to `.planning/STATE.md`, `ROADMAP.md` or `REQUIREMENTS.md` between K and the
  ruling-record commit R; only 34-06 Task 1's ledger commit and the orchestrator's SUMMARY commits
  may fall between, all outside `PS`.
- Tell the developer, before asking, that D34-20's six topics are asked as seven items: topic four
  (VOCABULARY / PRESENCE_ONLY) is two questions, each answered and recorded separately. Ask in two
  calls (`ASK_CALLS`): SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME; then VOCABULARY, PRESENCE_ONLY,
  EMS_ACQUISITION, CTRL_033. The checkpoint record is never auto-approvable and is written only by
  the orchestrator, verbatim.

## Self-Check

Three commits exist; porcelain 265 = N0 after each; S5 pinned-file diff EXIT=0 after each;
conftest and `tests/__init__.py` check 0; K is the last commit; PS diff K..HEAD exit 0; no
background python process alive.
