# Phase 66 Discussion Log

**Date:** 2026-11-27
**Mode:** default (interactive). Every option was agent-prepared; "(Recommended)" marks the orchestrator's
recommendation. The developer gave no free-text notes.

This log is for human reference only. Downstream agents read `66-CONTEXT.md`.

## Areas selected

The developer selected all four presented areas: "Re-baseline mechanism", "Environmental reds", "Ruling checkpoint
shape" and "Phase-end evidence".

## Re-baseline mechanism

**Question:** "What should 're-baselined' physically mean in the tree?"

**Options:**
- `Ruled-reds registry (Recommended)` -- "A committed record (for example `.planning/v6.6-RULED-REDS.md` plus a test that parses it) lists each ruled node id, its ruling id and its cause. Compare and classify scripts treat a listed node as expected-red, and any unlisted red stays a STOP. The test files themselves are untouched, so no byte pin moves."
- `xfail(strict) markers` -- "Add `@pytest.mark.xfail(strict=True, reason='R66-..')` to each ruled test. The suite goes green, and a test that starts passing turns red. This edits test files, which may be regen byte-pin candidates, so each edit is a ruled edit."
- `Record-only` -- "The ruling is written down and the test stays FAILED in every run. Compares keep classing it as a PRIOR red. Simplest, but the suite never shows green."

**Selected:** "Ruled-reds registry (Recommended)". Recorded as D66-01.

## Environmental reds

**Question:** "How should the tests that read live state be handled?"

**Options:**
- `Diagnose; fix only inside hayes (Recommended)`
- `Re-baseline all environmental`
- `Fix all in hayes`

**Selected:** "Diagnose; fix only inside hayes (Recommended)". Recorded as D66-03.

## Ruling checkpoint shape

**Question:** "When and how are the per-test rulings asked?"

**Options:**
- `Diagnose all, then one checkpoint (Recommended)`
- `Per-cluster checkpoints`
- `Fix obvious first`

**Selected:** "Diagnose all, then one checkpoint (Recommended)". Recorded as D66-04.

## Phase-end evidence

**Question:** "What proves the phase end?"

**Options:**
- `Targeted 15 + BASE65 compare (Recommended)`
- `Full governed suite at 66 end`
- `Both`

**Selected:** "Targeted 15 + BASE65 compare (Recommended)". Recorded as D66-06.

## Close

**Question:** "Any gray areas still unclear?"

**Options:** `I'm ready for context`; `Explore more gray areas`.

**Selected:** "I'm ready for context".

## Derived, not asked

- **D66-02:** the 15-row count check. It follows from D66-01 and ROADMAP SC3.
- **D66-05:** a fix that moves a pinned file is ruled per file. This applies existing rules.

## Claude's discretion

- The record's location and format.
- How the diagnosis is measured.
- The plan split and wave order.

## Deferred

- The full suite, which belongs to Phase 69.
- The carried 65.1 review debt.
