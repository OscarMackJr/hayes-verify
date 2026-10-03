---
phase: 32-demo-1-acceptance-certification
plan: 11
subsystem: testing
tags: [acceptance-packet, renderer, markdown-view]
requires:
  - phase: 32-04
    provides: build_packet and the synthetic packet
provides:
  - render_packet_markdown and markdown_problems in the acceptance builder
affects: [32-05]
key-files:
  modified:
    - tests/demo1b_acceptance_builder.py
    - tests/test_demo1b_acceptance_packet.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md
requirements-completed: [ACCEPT-02]
duration: short
completed: 2026-10-03
---

# Phase 32 Plan 11: The packet renderer Summary

One pure renderer owns the packet's `.md` view, and `markdown_problems` fires on any appended, deleted or edited line.

## What was built
- `render_packet_markdown(packet)`: a function of the packet alone; sections in the plan's order; each comparison row shows rule and observed source beside status; the four not-acceptance statements sit in the first screen. It computes nothing (rows are grouped only by consecutive `control_id`).
- `markdown_problems(view, packet)`: exact comparison, reports the first differing line number; no import added to the builder.
- Three tests (packet file now 26): view generated from the packet (including template purity: with every packet-derived string, key and scalar removed, the leftover template matches none of the banned vocabulary and the view has no `%`), edit-anywhere detection, and the not-acceptance sentence in the packet, the disclosure and the first 30 lines.

## Evidence
- N0 = 265 before the task and 265 after.
- Three per-check REDs (disclosures loop emptied; first-line-only compare; sentence dropped), each a real assertion failure with sha256-equal restore; recorded in the ledger under `## 32-11 Task 1 -- renderer`.
- `tests/test_demo1b_acceptance_packet.py`: `26 passed in 1.77s`.
- Verify command (packet, governance, consumption record, line length): `68 passed in 27.75s`.
- `tests/test_demo1a_profile_boundaries.py`: `23 passed in 2.16s`.
- P32-H9 after the commit: `265`, `0`, `EXIT=0`; ledger diff `29 0` (0 removed lines).
- Commit: `2133d15a6e` (three files, all `M`).

## Deviations from Plan
None - plan executed as written. No forbidden command was attempted.

## Threat Flags
None. T-32-29 is enforced by `test_the_packet_states_that_exit_zero_a_replay_and_a_seal_are_not_acceptance`; T-32-30 by `test_the_markdown_view_is_generated_from_the_packet` and `test_the_markdown_problems_helper_fires_on_an_edit_anywhere`.

## Self-Check: PASSED
