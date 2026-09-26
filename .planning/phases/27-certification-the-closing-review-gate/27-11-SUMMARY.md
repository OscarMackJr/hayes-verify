---
phase: 27-certification-the-closing-review-gate
plan: 11
subsystem: testing
tags: [certification-gate, gap-closure, checkpoint-integrity, pytest]

requires:
  - phase: 27-certification-the-closing-review-gate
    provides: "27-REVIEW.md's Critical findings CR-04, CR-05 and Warnings WR-05, WR-06; the
      committed tests/test_demo1a_certification_gate_record.py 27-10 left at 34 tests; the
      developer's own ruling R27-03 (27-CLOSE-RULINGS.md)"
provides:
  - "_unrecorded_ruling_problems: pins every genuinely-ruled item at RULING_RECORD_COMMIT against
    the record at HEAD (selection, notes, whole Developer Ruling body, Question as asked, Options
    offered) -- CLAUDE.md's 'Never re-open a genuinely-performed checkpoint' now enforced by a
    named test (CR-04)"
  - "_offered_and_selected_problems and _derivation_table_problems: bind the record's offered-
    options line, selected label and mechanical derivation table to their own pinned/derived
    sources, closing the dead-code regex and the tautological derivation leg (CR-05)"
  - "_cert_bar_problems: binds the packet's v3.0-comparison line to the exact rendered booleans
    and residual list from the gate-time measurement, not any bare true/false token (WR-05)"
  - "_packet_fidelity_problems applied directly to the committed packet, and inserted into the
    three pre-existing inline-copy tests, over the gate-time (RULING_RECORD_COMMIT) records (WR-06)"
  - "R27-03 (2) applied: the CERT-section test now reads the measurement at RULING_RECORD_COMMIT,
    not the live one -- the one pre-existing line this plan changes"
affects: [27-12, 27-14, 27-16, 27-17]

tech-stack:
  added: []
  patterns:
    - "Gate-time readers (_git_show_text, _gate_time_certification, _gate_time_measurement) pin a
      check to a named commit rather than the live tree, decoding git show output as UTF-8
      explicitly rather than via subprocess's locale-preferred text=True decoding"
    - "Per-item derivation-table comparison (naming the item id in each mismatch) rather than one
      opaque whole-dict inequality message"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification_gate_record.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "_git_show_text decodes git show's raw stdout bytes as UTF-8 explicitly (mirrors the existing
    _git_show_bytes convention), rather than passing text=True to subprocess.run: measured
    directly that text=True decodes with this process's locale-preferred encoding (cp1252 on this
    Windows host), which corrupted the record's own em dash headings and made every item read as
    unruled -- a bug in this plan's own new function, fixed before it could hide a real regression"
  - "_derivation_table_problems reports per-item mismatches (naming the item id), not one opaque
    whole-dict-inequality message, so a single-item tamper (e.g. only the table row edited) is
    still reported as naming that item, matching the plan's other CR-05 checks' style"

patterns-established:
  - "Gate-time record readers pinned to a named ruling commit (R27-03 (2)), read alongside the
    live readers already in the file, so a byte-frozen artifact can be checked against the exact
    records its own developer ruling names"

requirements-completed: [CERTIFY-02]

duration: ~35min
completed: 2026-09-26
---

# Phase 27 Plan 11: CR-04/CR-05 (ruling-history, options, derivation table), WR-05/WR-06 (packet bar, fidelity helper), R27-03 (2) Summary

**Pinned the developer's 13-item ruling record to its own history (CLAUDE.md's "Never re-open a
genuinely-performed checkpoint"), bound its offered-options line and mechanical derivation table
to their own sources, bound the review packet's v3.0-comparison line to the exact gate-time
measurement instead of any bare `true`/`false` token, applied `_packet_fidelity_problems` to the
committed packet directly and to three pre-existing tests that had been restating its logic
inline, and applied developer ruling R27-03 (2) to its one named line.**

## Performance

- **Duration:** ~35 min
- **Started:** 2026-09-26T12:00:00Z (approx.)
- **Completed:** 2026-09-26T12:24:18-04:00
- **Tasks:** 2 completed
- **Files modified:** 2

## Accomplishments

- CR-04: `_unrecorded_ruling_problems` compares the record at `RULING_RECORD_COMMIT` with the
  record at HEAD, over every item genuinely ruled there, and reports any difference in selection,
  notes, the whole `### Developer Ruling` body, the `Question as asked` line, or the `Options
  offered` line -- naming the item. Un-recording a ruling (the reviewer's `repro3.py` shape) is now
  reported, not silently accepted.
- CR-05: `_offered_and_selected_problems` binds every asked item's offered-options line to
  `offered_options(item_id)` and every ruled selection to an offered label or `Other`.
  `_derivation_table_problems` binds the `## Disposition derivation` table's ids, selections and
  dispositions to `all_item_ids`, `ruled_selection` and `derive_dispositions`. The reviewer's
  `repro2.py` shape (an unoffered "Recommended" label accepted by the derivation, with the table
  silently disagreeing) is now reported on every one of its three edits, alone and combined.
- WR-05: `_cert_bar_problems` binds the packet's v3.0-comparison line to the exact rendered
  booleans and residual list computed from the gate-time measurement's own `v3_0_bar`, so an
  altered token or a removed line is reported even though five other unrelated `true` tokens
  remain elsewhere in the packet.
- WR-06: `_packet_fidelity_problems` is now applied to the committed packet directly, and inserted
  into the three pre-existing tests that had been restating its logic inline
  (`test_the_packet_presents_every_item_with_its_header_question_and_options_verbatim`,
  `test_the_profile_and_class_sections_list_every_excluded_control`,
  `test_every_phase_twenty_three_item_is_marked_not_a_demo1b_precondition`), so a later edit to
  one copy can no longer drift from the real helper unnoticed.
- R27-03 (2) applied to its one named line: `test_the_cert_section_quotes_the_certifying_summary_
  line_verbatim` now reads the measurement at `RULING_RECORD_COMMIT` (via
  `_gate_time_measurement()`) instead of the live one, and gained one inserted
  `_cert_bar_problems(...) == []` assertion.
- Net new tests: 9 (34 -> 43).

## Task Commits

Each task was committed atomically:

1. **Task 1: RED -- the record's history, its options, its table and the packet's bar line, each a
   failing control** - `695c2750fe` (test)
2. **Task 2: GREEN -- implement the four checks, apply R27-03 (2) to its one line, and audit that
   line** - `b3ff32f67c` (test)

**Plan metadata:** none committed by this executor (tracking is the orchestrator's, by hand;
STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched, per this plan's dispatch instructions).

## RED, verbatim

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_certification_gate_record.py`

Summary line: `3 failed, 40 passed in 5.38s`

Each failing test's first `E ` assertion line, verbatim:

- `test_the_unrecorded_ruling_check_fires_on_a_reverted_or_altered_ruling`:
  `E       AssertionError: []`
- `test_the_offered_selected_and_table_checks_fire_on_a_tampered_record`:
  `E       assert False`
- `test_the_cert_bar_check_fires_on_an_altered_comparison_line`:
  `E       assert [] != []`

Exactly the three failures the plan's acceptance criteria name (tests 2, 5 and 7); tests 1, 3, 4,
6, 8 and 9 passed against the RED stubs, as the plan predicted (each is a real check whose
committed-record assertion is trivially satisfied by a stub returning `[]`). Every failure was an
`AssertionError` on the tampered/stub input, never a `NameError` (G8).

## GREEN, verbatim

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase_governance.py
tests/test_demo1a_phase27_governance.py tests/test_lint_line_length_regression.py`

Summary line: `67 passed in 21.75s` (43 + 8 + 8 + 8; 0 failed in every file).

Solo run of the gate-record file: `./.venv/Scripts/python.exe -m pytest -q -p
tests.aa4_suite_netblock tests/test_demo1a_certification_gate_record.py` -> `43 passed in 5.42s`.

## R27-03 (2), applied

**R27-03's question as asked, verbatim (27-CLOSE-RULINGS.md):** "R27-01 says 'No relaxation of any
existing assertion'. Re-certifying in place forces two assertion changes (no alternative found by
planner, checker or orchestrator): (1) _measurement_problems admits exactly one pinned failure
class, MEASUREMENT-RECORD-PENDING, for the single window test [...] (2) The packet's CERT-section
test compares against the measurement at your ruling commit e92a5c7ad6 instead of the live one
(the packet you ruled from stays byte-frozen and pinned). Both would be audited line by line and
disclosed. How do you rule?"

**Option selected, verbatim:** "Allow both, scoped"

**The one line this plan changes, before and after:**

- Before: `    measurement = _measurement()`
- After: `    measurement = _gate_time_measurement()`

**Numstat against 27-11 BASE (`21935cd43b0b47a122587deafdf880acffb54222`), taken after the Task 2
commit:** `git diff --numstat 21935cd43b0b47a122587deafdf880acffb54222 HEAD --
tests/test_demo1a_certification_gate_record.py` -> `477   1
tests/test_demo1a_certification_gate_record.py` -- exactly **1 deleted**. `git diff -U0` against
the same base shows that removed line as `-    measurement = _measurement()`, and no other
pre-existing line differs.

**Design decision 3's accurate statement of the change's effect (quoted in substance):** at this
plan's HEAD the two records (the live measurement and the measurement at `RULING_RECORD_COMMIT`)
are byte-identical (the measurement last changed at 92176e20b2, before the ruling commit), so the
test's outcome is the same today; from 27-16 on, the test no longer reads the live measurement at
all, and the live measurement's summary line is not compared with the packet by this test. This is
the one change R27-03 (2) allows; no other line's assertion was relaxed.

## WR-06: no failing-first control for the new fidelity assertion

`_packet_fidelity_problems` applied to the committed packet has no failing-first control: the
committed packet already passes it (measured directly, both in Task 1's RED run and again in
Task 2's GREEN run). WR-06's own negative control is the pre-existing
`test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row`, which already proves the helper
fires on a dropped control id, an altered option label, a reordered option pair and a dropped
"Not a DEMO-1B precondition." marker -- unchanged by this plan.

## Each 27-REVIEW.md repro, reported after this plan

- **CR-04** (a genuine ruling could be un-recorded and every record-state test still passed, since
  3d976cda7d): now reported. The reviewer's `repro3.py` shape -- CERT's three ruled lines replaced
  by `NOT YET RULED` -- is reported by `_unrecorded_ruling_problems`, naming `CERT`. Altering
  OWNER's notes by one character, P23-5's provenance line, or SHA's selection are each reported
  too, naming their own item.
- **CR-05** (the offered options, the selected label and the mechanical derivation table were
  bound by no test): now reported. The reviewer's `repro2.py` shape -- CERT's offered line
  rewritten to include "(Recommended)", its selection changed to match, and its table row changed
  to "Accept" -- is reported by `_offered_and_selected_problems` and/or
  `_derivation_table_problems` on every one of its three edits, applied alone and combined.
  Dropping the UNFIXED-DI-25-03b table row entirely is reported as an id-list mismatch.
- **WR-05** (the packet's v3.0-bar pin was satisfied by any bare `true`/`false` anywhere in the
  packet): now reported. Altering the `passed_not_smaller` token inside the CERT section's own
  comparison line, or removing that line outright, is reported by `_cert_bar_problems`, even
  though five other unrelated `true` tokens remain elsewhere in the packet unmodified.
- **WR-06** (the packet-fidelity negative control exercised a helper no real-path test called): now
  reported/closed. `_packet_fidelity_problems` is applied to the committed packet directly and
  inserted into the three pre-existing tests that had been restating its logic inline; a later
  drift in any of those inline copies can no longer pass unnoticed.

## Files Created/Modified

- `tests/test_demo1a_certification_gate_record.py` -- 9 new tests; `RULING_RECORD_COMMIT`,
  `PACKET_SOURCE_MEASUREMENT_BLOB`, `_git_show_text`, `_gate_time_certification`,
  `_gate_time_measurement`, `_record_offered_options_line`, `_unrecorded_ruling_problems`,
  `_offered_and_selected_problems`, `_DERIVATION_ROW_RE`, `_derivation_table_problems`,
  `_cert_bar_problems` added; one pre-existing line changed and one assertion inserted in
  `test_the_cert_section_quotes_the_certifying_summary_line_verbatim` (R27-03 (2)); one
  `_packet_fidelity_problems(...) == []` assertion inserted into each of three pre-existing tests
  (WR-06). Net new test count: 9 (34 -> 43).
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- two
  append-only sections: `## 27-11 Task 1 -- the ruling record's history, options and table, RED`
  and `## 27-11 Task 2 -- GREEN: the ruling record is pinned to its own history, its options and
  its derivation; R27-03 (2) applied`.

## Decisions Made

- `_git_show_text` decodes `git show`'s raw stdout bytes as UTF-8 explicitly, rather than passing
  `text=True` to `subprocess.run` (which decodes with this process's locale-preferred encoding).
  See Deviations below -- this was a bug in this plan's own new function, found and fixed before
  committing Task 1.
- `_derivation_table_problems` reports per-item mismatches, naming the item id, rather than one
  opaque whole-dict-inequality message. See Deviations below.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_git_show_text` corrupted the record's em dashes under `text=True` decoding**
- **Found during:** Task 1, first RED run
- **Issue:** A first implementation of `_git_show_text` passed `text=True` to `subprocess.run`,
  which decodes the process's stdout using this process's locale-preferred encoding rather than
  UTF-8. Measured directly: the record's `## CERT` heading em dash (`\xe2\x80\x94`) decoded under
  `text=True` as three separate cp1252 characters instead of one `—`, so `_ITEM_HEADING_RE`
  matched nothing against text read this way, and `ruled_selection(at_ruling)` read every item as
  unruled -- failing the non-vacuity assertion in `test_no_recorded_ruling_has_been_unrecorded_or_
  altered_since_the_ruling_commit` (a test the plan expected to pass at RED).
- **Fix:** `_git_show_text` now calls `subprocess.run(..., capture_output=True, check=True)`
  without `text=True` and decodes `completed.stdout.decode("utf-8")` explicitly, mirroring the
  existing `_git_show_bytes` convention in `tests/test_demo1a_certification.py`.
- **Verification:** `ruled_selection(at_ruling)` over the pin-commit record now reads all 13 items
  ruled; the RED run returned to the plan's predicted `3 failed, 40 passed`.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `695c2750fe` (Task 1)

**2. [Rule 1 - Bug] `_derivation_table_problems`'s dict-equality messages did not name the
tampered item**
- **Found during:** Task 2, first GREEN run
- **Issue:** A first implementation compared `{id: selected}`/`{id: disposition}` as whole dicts
  and reported one opaque message per kind of mismatch (e.g. `derivation table selections {...}
  != ruled_selection {...}`), never naming which item differed. This made
  `test_the_offered_selected_and_table_checks_fire_on_a_tampered_record`'s `selection_only` leg
  fail: `_derivation_table_problems` was non-empty (a mismatch was correctly detected), but no
  reported problem started with `"CERT"`, so `any(problem.startswith("CERT") ...)` read `False`.
- **Fix:** Rewrote the two dict comparisons as a per-`item_id` loop, each mismatch reported as
  `"{item_id}: derivation table selection ... != ruled_selection ..."` or the disposition
  equivalent -- the same overall equality semantics (still checked over exactly `all_item_ids`),
  now naming the item, consistent with `_offered_and_selected_problems` and
  `_unrecorded_ruling_problems`'s own per-item message style.
- **Verification:** the full combined GREEN run (`67 passed`) and the solo gate-record run
  (`43 passed`) both pass; the `selection_only`, `table_only` and `combined` legs of
  `test_the_offered_selected_and_table_checks_fire_on_a_tampered_record` each assert a
  `"CERT"`-prefixed problem is present.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `b3ff32f67c` (Task 2)

---

**Total deviations:** 2 auto-fixed (both Rule 1 -- bugs in this plan's own new functions, found
and fixed before the corresponding commit; neither touched a pre-existing line or relaxed an
existing assertion).
**Impact on plan:** Both fixes were necessary for the new checks to do what CR-04/CR-05 require;
neither changed the plan's test count, its RED/GREEN shape, or any pre-existing assertion. No
scope creep.

## Carried

IN-05 is not implemented: widening the notes grammar changes what an existing shape assertion
accepts, and no ruling covers that change; disclosed and carried, per this plan's must_haves.

## Issues Encountered

None beyond the two auto-fixed deviations above.

## Authentication Gates

None.

## Known Stubs

None. All four RED-phase stubs (`_unrecorded_ruling_problems`, `_offered_and_selected_problems`,
`_derivation_table_problems`, `_cert_bar_problems`) were replaced with their full implementations
in Task 2, per the plan's own design (G8).

## Threat Flags

None. This plan's changes are additive checks and readers inside an existing test file's pure
helpers, plus one scoped, developer-ruled operand change (R27-03 (2)); no new network endpoint,
auth path, file-access pattern, or schema change at a trust boundary was introduced. The threat
register in `27-11-PLAN.md` (T-27-73..T-27-78) covers exactly this surface.

## Denied Commands

None encountered. No bare `python`, no forbidden git verb, no `--basetemp`, no repo-wide ruff, and
no state/roadmap/requirements/phase helper was invoked. `27-CHECKPOINT-DEMO1B-GATE.md`,
`27-REVIEW-PACKET.md`, `27-REVIEW.md` and `27-CLOSE-RULINGS.md` were read only, never edited
(verified: `git diff --quiet` against 27-11 BASE for the record and packet, `EXIT=0`).

## Next Phase Readiness

- `tests/test_demo1a_certification_gate_record.py` now reads 43 tests, all passing; CR-04, CR-05,
  WR-05 and WR-06 are closed, and R27-03 (2) is applied to exactly its one named line.
- 27-12 (the digested replay file) and 27-16 (the measurement rewrite) both depend on this plan's
  `_gate_time_certification`/`_gate_time_measurement` readers staying pinned to
  `RULING_RECORD_COMMIT`; 27-16's own measurement rewrite must not touch the gate-time readers or
  `PACKET_SOURCE_MEASUREMENT_BLOB`.
- No blockers.

## Self-Check: PASSED

- `tests/test_demo1a_certification_gate_record.py` exists and contains
  `_unrecorded_ruling_problems`, `_offered_and_selected_problems`, `_derivation_table_problems`,
  `_cert_bar_problems`, `RULING_RECORD_COMMIT` and `_gate_time_measurement`: confirmed by grep
  during editing and by the passing test run.
- Commit `695c2750fe` found in `git log --oneline --all`.
- Commit `b3ff32f67c` found in `git log --oneline --all`.
- Final porcelain count: `265` (matches the plan's start-of-dispatch baseline).
- `evidence/` absent at plan end.
- No `.venv` interpreter process running at plan end.
- `git diff --numstat 21935cd43b0b47a122587deafdf880acffb54222 HEAD --
  tests/test_demo1a_certification_gate_record.py` -> `477   1` -- exactly 1 deleted, matching the
  R27-03 (2) line quoted above.
- `git diff --quiet 21935cd43b0b47a122587deafdf880acffb54222 HEAD --
  .planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md
  .planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md` -> `EXIT=0`.
- `git diff --quiet 21935cd43b0b47a122587deafdf880acffb54222 HEAD -- docs/demo1a` -> `EXIT=0`.

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-26*
