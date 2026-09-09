---
phase: 13-governance-coverage
plan: 07
subsystem: governance-records
tags: [gov-04, cert-03, non-binding-recommendation, d13-13, d13-14, re-measurement]

# Dependency graph
requires:
  - phase: 09-coverage-matrix-portfolio-certification-gate
    plan: 07
    provides: >-
      09-CERTIFICATION-RECOMMENDATION.md (the document superseded by citation, never edited) and
      09-07-SUMMARY.md (the 2026-09-03 checkpoint record this plan reads but does not re-rule)
provides:
  - "`13-CERTIFICATION-RECOMMENDATION.md` -- the new, non-binding CERT-03 recommendation: seven
    sections, RECOMMENDATION ONLY on its first heading line, a 12-row section-1 table with every
    Bound command cell re-measured this task and beginning `./.venv/Scripts/python.exe` or `git `,
    the three prior judgements (D4-15/D5-13/D7-02) cited and confined to section 3 alone, and the
    full-suite row explicitly deferred to plan 13-08 Task 2"
affects: [13-08 (builds the copy-and-scope gate sibling pointed at this document), 13-09 (holds the
  blocking checkpoint this document's section 5 puts)]

tech-stack:
  added: []
  patterns:
    - "Every section-1 figure re-measured fresh in this task rather than copied from
      09-CERTIFICATION-RECOMMENDATION.md or 13-RESEARCH.md, following that document's own
      row-level before/after precedent for a figure that moved (the untracked-path-count row)"
    - "Closed-judgement citations bounded to one named, heading-delimited section (## 3. Prior
      judgements, closed), verified after the fact by splitting the document on level-two headings
      and asserting none of the three identifiers appears in any section but that one"
    - "Ruling-marker literals referred to by constant name (VERBATIM_MARKER, NOT_PERFORMED_MARKER)
      never by their literal string value, anywhere in this document or this SUMMARY"

key-files:
  created:
    - .planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md
  modified: []

key-decisions:
  - "The three 2026-09-03 fail-open fixes (indeterminable anchor, unconstrained read_state, unbound
    module) are described by content and commit hash in section 2, not by their Phase-9-review
    CR-01/CR-02/CR-03 labels -- Phase 10's own review used the same CR-01..CR-04 label shape for
    unrelated findings, and reusing the labels here risked conflating two different phases' finding
    registers under one abbreviation"
  - "Section 3's D7-02 bullet states the developer's 2026-09-03 re-opening and enforcement choice
    (\"Enforce, don't repair -- create no ref\") in substance rather than verbatim, because the
    verbatim quote is already recorded in STATE.md and 07-10-SUMMARY.md; restating it here is
    citation, not a fresh presentation, and no new reading of it is offered"
  - "The full-suite section-1 row states plainly that it is not measured in this plan and names
    plan 13-08 Task 2 as where it will be, rather than carrying forward Phase 12's last-known
    figure as if it were current -- the plan's own instruction and this phase's standing full-suite
    budget discipline (measure once, last, in the phase)"

requirements-completed: [GOV-04]

# Metrics
duration: ~40min
completed: 2026-09-07
---

# Phase 13 Plan 7: Governance Coverage — CERT-03 Re-Put (Section 1 + Sections 2-7) Summary

> **Frontmatter corrected 2026-09-09.** `requirements-completed` read `[CERT-03]` and now reads
> `[GOV-04]`. CERT-03 is a **v2.0** REQ-ID; it is not one of milestone v2.1's fifteen requirements,
> so the field named a requirement that does not exist in this milestone's `REQUIREMENTS.md` and the
> coverage signal it feeds was unusable for this plan. The v2.1 requirement this plan actually
> serves is GOV-04, exactly as its own `13-07-PLAN.md:10` declares (`requirements: [GOV-04]`), and
> as sibling `13-09-SUMMARY.md` already declares. Recorded by the v2.1 milestone audit as a stale
> record and corrected here.
>
> The confusion is understandable and is not itself an error in the work: this plan's *subject* is
> the CERT-03 recommendation, re-put under GOV-04's authority. The subject and the requirement are
> different things, and only the requirement belongs in this field. Nothing about the CERT-03
> recommendation, the 2026-09-03 decline, or the 2026-09-07 ruling is touched by this correction —
> no ruling is re-opened, re-ruled, or re-recorded.

**Wrote a new, non-binding `13-CERTIFICATION-RECOMMENDATION.md` superseding `09-CERTIFICATION-RECOMMENDATION.md` by citation: every cheap section-1 figure re-measured fresh against the current tree and found unchanged except the untracked-path-count drift (249 → 250), the certification-gate outcome JSON's new `schema_version`/`outcome_kind` keys, and the full-suite row explicitly deferred to plan 13-08; the three prior judgements (D4-15, D5-13, D7-02) cited and bounded strictly inside one named section; no ruling authored, inferred, or recorded anywhere in the document.**

## Performance

- **Duration:** ~40 min
- **Started:** 2026-09-07
- **Completed:** 2026-09-07
- **Certification-record gate (Phase 9's own, confirming this new document introduces no
  regression):** `./.venv/Scripts/python.exe -m pytest -q -x tests/test_portfolio_certification_record.py`
  → **18 passed**, no skip, no change from `09-07-SUMMARY.md`'s own measured figure.
- **This plan did not run the full suite.** Per the plan's own environment invariants, that single
  run belongs to plan `13-08` Task 2, after this phase's last test file lands.

## Accomplishments

### Task 1 — Header, non-binding marker, and section 1 re-measured against the current tree

- Created `.planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md`. First line:
  `# Phase 13 — re-put portfolio certification recommendation — **RECOMMENDATION ONLY**`. Immediately
  below it, a blockquoted banner restating `CLAUDE.md` § Human checkpoints: an agent may prepare a
  recommendation, it may not rule, and if the decision is not made the correct record is that it has
  not been made.
- Section 1 (`## 1. What is actually true today, re-measured rather than restated`) carries a
  12-data-row table (header + 12 data rows = 13 table rows total, confirmed by the plan's own
  verification script). Every row's Bound command cell, stripped of whitespace and backticks, begins
  `./.venv/Scripts/python.exe` or `git `, confirmed by the same predicate `_row_names_a_bound_command`
  in `tests/test_portfolio_certification_record.py` implements — verified directly in this task, not
  merely asserted.
- **Every command was run in this task and its output recorded verbatim in the table.** Reproduced
  below, per the plan's output instruction:

  | Command | Output |
  |---|---|
  | `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` |
  | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification; import json; print(json.dumps(evaluate_portfolio_certification(*read_all_streams())))"` | `{"schema_version": "1.0.0", "outcome_kind": "portfolio_certification_outcome", "outcome": "BLOCKED", "refusals": [{"stream_id": "aa4", "code": "CERTIFICATION_STREAM_BLOCKED"}, {"stream_id": "ruby", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}, {"stream_id": "cpp3", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}]}` |
  | AA4 read_state/status/anchor one-liner | `RESOLVED expired True True` |
  | Ruby read_state/status/anchor one-liner | `RESOLVED CERTIFIED False False` |
  | CPP3 read_state/status/anchor one-liner | `RESOLVED COMPLETE False False` |
  | AA4 coverage-matrix one-liner | `{'pinned': 0, 'resolved': 0} {'target': 'DECLARED', 'authorization': 'DECLARED', 'reviewer': 'DECLARED_NULL', 'evidence': 'NOT_DECLARED', 'certification': 'DECLARED'}` |
  | Ruby coverage-matrix one-liner | `{'pinned': 2, 'resolved': 2} {'target': 'NOT_DECLARED', 'authorization': 'NOT_DECLARED', 'reviewer': 'NOT_DECLARED', 'evidence': 'DECLARED', 'certification': 'DECLARED'}` |
  | CPP3 coverage-matrix one-liner | `{'pinned': 7, 'resolved': 7} {'target': 'NOT_DECLARED', 'authorization': 'DECLARED', 'reviewer': 'DECLARED', 'evidence': 'DECLARED', 'certification': 'NOT_DECLARED'}` |
  | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 |
  | `git status --porcelain \| grep -vc "^??"` | `7` |
  | `git status --porcelain \| grep -c "^??"` | `250` |

  **What differs from `09-CERTIFICATION-RECOMMENDATION.md`'s 2026-09-03 figures:** the certification
  gate's JSON now carries `schema_version` and `outcome_kind` keys the Phase 9 output did not have
  (verdict and refusal codes unchanged); the untracked path count drifted from 249 to 250 (modified
  path count unchanged at 7). Every other re-measured row is byte-identical to the Phase 9 document's
  own row. **What differs from `13-RESEARCH.md`'s row-by-row prediction:** nothing — every figure
  this task measured matches that document's prediction exactly, including the 249→250 drift it
  flagged as the worked example of why a figure must be re-measured, not copied.
  - The full-suite row states plainly that it was not run in this task, names plan `13-08` Task 2 as
    where it will be measured, and does not carry forward Phase 12's last-known figure (1291 passed,
    commit `ca043e7122`) as if it were current for this phase.

### Task 2 — Sections 2 through 7, with the closed judgements cited inside one bounded section

- Added sections 2–7 to the same document, following the Phase 9 skeleton with new content
  throughout. Confirmed by `grep -c "^## "` returning exactly 7: `## 1. What is actually true today,
  re-measured rather than restated`, `## 2. What Phase 9 built, and what Phases 10-12 then changed`,
  `## 3. Prior judgements, closed`, `## 4. What is not true today, and what a reader should know
  before ruling`, `## 5. Recommendation`, `## 6. Proposed replacement text`, `## 7. What I did not
  do`.
- **Section 2** names, by content and commit hash (`5e60ddf61d`, `9a07ef8ac2`, `e19566e534`), the
  three fail-opens closed the same day as the 2026-09-03 checkpoint, then names what the
  envelope-boundary-agreement, controls-that-actually-enforce, and lint-enforcement phases each
  landed on top, without re-arguing any of it.
- **Section 3** is the one bounded span naming D4-15, D5-13 and D7-02. Verified after the fact by
  splitting the document's text on every `^## ` heading and asserting none of the three identifiers
  appears in any section but the one starting `3.` — the check found zero hits outside that section.
  `grep -c "D4-15"` returns 1, entirely inside section 3. The section also records the CERT-03-only
  scoping selection the developer made on 2026-09-07, stated plainly as a scoping choice, not a
  ruling on any of the three judgements or on CERT-03 itself.
- **Section 5** contains the sentence *"That is a complete and correct record — not a placeholder
  awaiting a later answer"* (`grep -in "not a placeholder"` matches), preserving the Phase 9
  document's instruction that a decline is never treated as a failure state.
- **Section 6** refers to the checkpoint SUMMARY's marker vocabulary by constant name
  (`VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`) and never by literal value, matching this plan's own
  output instruction and avoiding the self-inclusion problem a literal marker in this document would
  create for a future anti-fabrication sweep.
- **Self-correction found and fixed before commit:** an early draft of section 3 used the literal
  ruling-marker string (referred to here only by its constant name, `NOT_PERFORMED_MARKER`) twice,
  in the D4-15 and D5-13 bullets, to describe how those two judgements were recorded in
  `06-07-SUMMARY.md`. Because this document's own acceptance criteria require that literal string's
  count to be zero — it is a document whose entire identity is that no ruling is recorded in it —
  both bullets were rewritten to describe the outcome in substance (*"a checkpoint the developer
  explicitly chose to leave unperformed rather than rule on the substance"*) rather than by quoting
  the marker. Re-verified at zero occurrences before commit. This is exactly the shape
  `13-06-SUMMARY.md`'s own prior-wave hazard note warned about — a draft reproducing the exact
  string its own acceptance criterion greps for and requires absent — caught here before the commit
  that would have shipped it.

## Task Commits

- Task 1 — `0608041f5c` `docs(13-07): re-put CERT-03 sec 1, non-binding marker, re-measured against current tree`
- Task 2 — `9a52131ec4` `docs(13-07): add sections 2-7, closed judgements bounded inside sec 3`

## Files Created/Modified

- **Created** `.planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md` — both
  tasks.

## Decisions Made

See `key-decisions` above.

## Deviations from Plan

None — plan executed exactly as written, task order and scope unchanged. The self-correction noted
above (removing two literal ruling-marker occurrences from a section-3 draft) happened before either
task's commit and is disclosed here rather than filed as a Rule 1 bug, since no incorrect file state
was ever committed.

## Issues Encountered

None.

## Known Stubs

None. The document's full-suite row is an intentional, explicitly-named deferral to plan `13-08`
Task 2 — not a stub, since the plan's own environment invariants forbid running the full suite in
this plan and the row states exactly why and where it will be measured.

## Threat Flags

None found beyond what the plan's own threat register (T-13-40..T-13-46, T-13-SC) already names and
this plan's own acceptance criteria enforce. No new network endpoint, auth path, file-access pattern,
or schema change at a trust boundary was introduced — this plan writes one markdown file.

## User Setup Required

None.

## Next Phase Readiness

- GOV-04 is **not** complete after this plan. Plan `13-08` must build the copy-and-scope gate
  sibling pointed at this document and take the single full-suite run this phase still owes; plan
  `13-09` must then hold the blocking human checkpoint this document's section 5 puts, inline, per
  the developer's standing precedent for this class of checkpoint. No checkbox in `ROADMAP.md` or
  `REQUIREMENTS.md` was ticked by this plan, and none should be until plan `13-09` closes.
- `09-CERTIFICATION-RECOMMENDATION.md`, `09-07-SUMMARY.md`, and
  `tests/test_portfolio_certification_record.py` are confirmed byte-identical
  (`git diff --quiet` against all three, run after both tasks) — the Phase 9 checkpoint record this
  document supersedes by citation remains exactly as it was when the developer read it end to end.

## Self-Check: PASSED

- FOUND: `.planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md`
- FOUND: commit `0608041f5c` (Task 1)
- FOUND: commit `9a52131ec4` (Task 2)
- MEASURED: `head -1` of the new document contains `RECOMMENDATION ONLY`
- MEASURED: `grep -c "^## "` returns 7
- MEASURED: the `VERBATIM_MARKER` and `NOT_PERFORMED_MARKER` literal-string counts both return 0
- MEASURED: none of the three closed-judgement identifiers appears outside section 3
- MEASURED: `git diff --quiet` exits 0 for `09-CERTIFICATION-RECOMMENDATION.md`, `09-07-SUMMARY.md`,
  `tests/test_portfolio_certification_record.py`, `tests/test_d8_closure_checkpoint_d4_15.py`,
  `tests/test_d8_closure_checkpoint_d5_13.py`, and for `src/ tests/ pyproject.toml schemas/` as a
  whole
- MEASURED: `./.venv/Scripts/python.exe -m pytest -q -x tests/test_portfolio_certification_record.py`
  → 18 passed
