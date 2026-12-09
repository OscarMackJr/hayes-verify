---
phase: 78-the-one-real-render
plan: 02
subsystem: demo5-real-render
tags: [D5REAL-01, render, pin, record]
requires: [78-01]
provides: [the one real render, 78-RENDER-RECORD.md, EXPECTED_RENDER_SHA256 pin]
key-files:
  created: [.planning/phases/78-the-one-real-render/78-RENDER-RECORD.md]
  modified: [tests/test_demo5_real_render.py, tests/suite_shards.json, tests/suite_estimates.json]
metrics:
  completed: 2026-12-08
---

# Phase 78 Plan 02: The one real render Summary

The driver ran once over the real v6.7 store and retained set. Every figure matched its pre-registration, the
inputs were byte-unchanged, and the render's sha256 is recorded (hashes and counts only) and pinned.

## Render

- HEAD at render: fd813ad9ccc47c228748b1e640baeb90435ff61b. PORC0 266; porcelain after the render 266.
- Render sha256: 6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16, 68269 bytes, 0 CR bytes,
  one file `riskmvp-42aa362c-report.md` under the output directory (absent before; outside the repository).
- Driver exit 0, no refusal line, 12 checks at 0, `(source: ` count in driver output 0.
- Every figure as pre-registered: SEALED; 21/7/2; origin 14/2/1/4; categories 0/5/5/0/1/10/0; 3 re-verified
  rows; run label case `authorized` (equals `labels.RUN_CASE_AUTHORIZED`).
- Store listing 94f2367a9dbce1caf843752e0a7c5c69d04bd0d6f2f9f1fe08e403072960707f (11 files) before = after;
  retained listing 3f836dc2b0a896e0ad72f50180aa04aed7fa90756344429bd4d8ea22933b31f0 (14 files) before = after;
  retained_set_sha256 aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d; consumption
  4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477; fixture manifest
  37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31.
- `git diff --quiet -- src tests scripts/demo5_real_render.py` exited 0; the `scripts/` diff digest was equal
  before and after.

## Checkpoint

- D78-06 checkpoint: not triggered (exit 0, no refusal, 12 checks at 0, every figure as pre-registered)

Task 2 did not fire. No ruling is recorded or implied.

## Commits

- 96e20f5f7d `test(78-02): record and pin the one real render (D5REAL-01, D78-04, D78-09)`. Audit: A record;
  M tests/suite_estimates.json, M tests/suite_shards.json, M tests/test_demo5_real_render.py. Porcelain after: 266.

## Pinned constants

`EXPECTED_RENDER_SHA256` (6f4cffb1...9b16), `EXPECTED_RENDER_BYTES` 68269, `STORE_LISTING_SHA256`,
`RETAINED_LISTING_SHA256`, `RETAINED_SET_SHA256`, plus `RECORD_PATH`, `CONSUMPTION_PATH` (built from the store
constant), `FIXTURE_MANIFEST_PATH`, `CITED_LINES`.

## Tests, estimates, shards

- 17 tests collected (12 -> 17); the single-file run was `17 passed in 10.40s`, 0 skipped. The estimates entry is
  now 10.4 s / `17 passed in 10.40s`.
- Shard-1 collected 298 -> 303, unsharded 9954 -> 9959, seconds 2992.53 unchanged.
- Verify set (background, one process): exit 0, `148 passed in 58.09s`, no failed, no skipped.
- Ruff clean on the edited test file; maximum line length 99.

## Agent picks (not rulings)

- AP78-07: record committed together with the pin, tests, shard and estimate edits - agent pick (not a ruling).
- AP78-08: record headings and label lines exactly as in Task 3 - agent pick (not a ruling).
- AP78-09: redaction check over the record uses the store root, retained parent and repository root - agent pick
  (not a ruling).

## Disclosures

- The store legs re-rendered the real data in memory during the single-file run and the verify run, writing
  nothing.
- The full suite was not run (Q4, as in Phases 76 and 77).
- The render test leaves later verify sets (D78-10, R75-01b).
- The record and this SUMMARY hold no render text. No requirement is ticked and no tracking helper was called.

## Deviations from Plan

None - plan executed as written.

## Self-Check: PASSED
