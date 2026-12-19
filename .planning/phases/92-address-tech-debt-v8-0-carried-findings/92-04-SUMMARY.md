---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 04
subsystem: demo6-console tests
tags: [tech-debt, D92-06, console, boundary, security-headers]
requires: ["92-03"]
provides:
  - "named, load-bearing tests for CR91-IN-01, CR91-IN-02, CR90G2-IN-02, CR90-IN-01, CR90-IN-07, CR89G-IN-04"
affects:
  - tests/test_demo6_console_inspection.py
  - tests/test_demo6_console_boundary.py
  - tests/test_demo6_console_server.py
tech-stack:
  added: []
  patterns: ["in-memory load-bearing legs under pytest.raises(AssertionError) with _red"]
key-files:
  created: []
  modified:
    - tests/test_demo6_console_inspection.py
    - tests/test_demo6_console_boundary.py
    - tests/test_demo6_console_server.py
decisions:
  - "R92-S3 applied as ruled: six exact-pair exemptions added, widening the R90-P2 set (disclosed below)"
requirements-completed: []
metrics:
  completed: 2026-12-19
  tasks: 2
  files: 3
---

# Phase 92 Plan 04: D92-06 test-only console Info items Summary

Six D92-06 FIX items are now pinned by named tests, each with an in-memory leg that turns red: the non-fixture refusal
links, the Start result ledger explanation, the Export mismatch pair and the generic report-step error, the
case-insensitive reach sweep with the R92-S3 exemptions, the positional shape of the inspection arguments, and the
security headers on three more response kinds. No src file changed in this plan.

## Commits

| Commit | Hash | Files |
|--------|------|-------|
| C92-6A | 3fe9d5864e | `M tests/test_demo6_console_inspection.py` |
| C92-6B | ae082ad714 | `M tests/test_demo6_console_boundary.py`, `M tests/test_demo6_console_server.py` |

## Step 0 (`C:/temp/v80-p92/plan/92-04-start.txt`)

```
HEAD 799ec4f560
N0 266
PROC 0
ADDITIVE_SHA_OK 1
DEFS 29 21 54
EXEMPT_ONE 1
SRC_CLEAN 0
HITS 6
STEP0 OK
```

The plan file's sha256 matched the dispatch value (ea3884ef...786c). DEFS counts top-level `def test_` in inspection,
boundary and server.

Needle scratch sweep (`92-04-needles.py` -> `92-04-needles.txt`): lower-cased match plus `consumed`, over the five
`EXPECTED_MODULES`, current exempt set `{("consumption", "read_consumption")}`:

```
PAIR consumed read_consumed_ids demo6_console
PAIR consumption LABEL_CONSUMPTION_TARGET_DIFFERS demo6_console_views
PAIR retained ORIGIN_RETAINED_DISAGREES demo6_console_views
PAIR retained ORIGIN_RETAINED_NOT_BOUND demo6_console_views
PAIR retained ORIGIN_RETAINED_WITHOUT_DIGEST demo6_console_views
PAIR retained REPORT_RETAINED_DIGEST_DIFFERS demo6_console_views
HITS 6
```

These are exactly the six pairs in the Fixed values and in R92-S3.

## Items

| Item | Test(s) | Load-bearing leg |
|------|---------|------------------|
| CR91-IN-01 | `test_a_non_fixture_run_status_keeps_the_held_start_result_link` | `test_the_non_fixture_refusal_links_are_load_bearing`: `server._refuse_view` drops `links` (RED `non_fixture_refusal_links`) |
| CR91-IN-02 | `test_the_start_result_page_explains_a_refused_ledger_read_after_a_start` | `test_the_start_result_explanation_is_load_bearing`: `pages._run_line` drops the explanation (RED `start_result_explanation`) |
| CR90G2-IN-02 | `MISMATCH_PAIR` asserted beside both loose `">2<"` in `test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link`; new `test_the_export_page_withholds_the_report_on_a_generic_report_step_error` | the generic-error test asserts the planted text is absent (200, `CONSOLE_STAGE_ERROR`, results link present, report link absent) |
| CR90-IN-01 (R92-S3) | `consumed` needle, `needle in text.lower()`, six exemptions; new `test_the_forbidden_reach_exemptions_are_exactly_the_ruled_pairs` | `test_the_forbidden_reach_sweep_is_load_bearing` extended: `reach_consumed` plant and `reach_case_spelling` leg |
| CR90-IN-07 | `test_console_inspection_passes_no_retained_set_and_no_consumption` extended with `INSPECTION_POSITIONALS` (0/0/1) and a `str` check | `test_the_inspection_argument_shape_check_is_load_bearing`: `_keyword_moved_recorder` (RED `inspection_argument_shape`) |
| CR89G-IN-04 | `test_every_route_response_carries_the_security_headers` + start 500 (raising `entry.main`), result 200 after a `_MalformedMain` start (plus its 303), approve 400 (extra field) | each leg goes through `check(...)`, which asserts every security header once; `set(driven) == set(CASE_KEYS)` unchanged |

CR91-IN-05 is not touched (accepted under R92-S1, no code).

## R90-P2 widening disclosure (R92-S3)

R90-P2 ruled that the exempt set is exactly `("consumption", "read_consumption")`. Developer ruling R92-S3 ("Fix with
exemptions (Recommended)") adds six exact pairs, so the set now holds seven:
`("retained", "ORIGIN_RETAINED_WITHOUT_DIGEST")`, `("retained", "ORIGIN_RETAINED_NOT_BOUND")`,
`("retained", "ORIGIN_RETAINED_DISAGREES")`, `("consumption", "LABEL_CONSUMPTION_TARGET_DIFFERS")`,
`("retained", "REPORT_RETAINED_DIGEST_DIFFERS")` (coded-refusal constant names in `demo6_console_views`) and
`("consumed", "read_consumed_ids")` (the D88-09 spent-id ledger read in `demo6_console`). The exemption lookup is
still exact equality on the original text. `test_the_forbidden_reach_exemptions_are_exactly_the_ruled_pairs` pins the
seven pairs and the one module each text appears in. `test_the_only_consumption_reach_is_the_read_only_ledger_call`
was not edited. Its own match is case-sensitive, so it still passes.

## Verification

- Inspection file (`92-04-insp.txt`): exit 0, `34 passed in 17.60s`.
- Verify set (`92-04-vset.txt`; boundary, server, inspection, lint line-length regression, and
  `test_no_test_writes_the_real_consumption_record`): exit 0, `120 passed in 60.25s (0:01:00)`.
- Additive (`92-04-additive.txt`, base PLAN_BASE dfb6edff31): `ADDITIVE_OK` for inspection, boundary and server.
- Ruff on the three edited files: `All checks passed!`.
- `grep -c 'Mismatched claims</dt>\\n<dd>2</dd>'` inspection = 1. `("consumed", "read_consumed_ids")` count in
  boundary = 2. `R92-S3` count = 4.
- `git diff --name-only PLAN_BASE HEAD -- src` gives exactly `src/hayes_verify/demo6_console.py` and
  `src/hayes_verify/demo6_console_records.py` (92-02's). The working tree has no src change.
- Porcelain is 266 after each commit.

## Agent picks (not rulings)

- agent pick (not a ruling): the two new load-bearing tests take `capsys` as well as `monkeypatch`, so they can print
  `_red` lines the way the existing legs do.
- agent pick (not a ruling): the CR90G2-IN-02 pair is asserted on both the Export page and the report.md 409 view in
  the named test, wherever a loose `">2<"` stood. The pair is also held in a `MISMATCH_PAIR` constant.
- agent pick (not a ruling): the CR90-IN-07 mutant moves render_report's `package` keyword into the recorded
  positionals. The real call is left unchanged, so the leg can only fail on the shape check.
- agent pick (not a ruling): the CR89G-IN-04 malformed-envelope leg also checks the 303 start, and the start-500 leg
  uses an inline `raising_main`. `entry.main` is put back to `_StubMain()` before the approve leg.
- agent pick (not a ruling): `INSPECTION_POSITIONALS` is a module constant, and the `forbidden_reach_problems`
  docstring now says the match ignores case.

## Deviations from Plan

None. The plan was executed as written. No forbidden command was attempted, and STATE.md, ROADMAP.md and
REQUIREMENTS.md were not edited.

## Known Stubs

None.

## Self-Check: PASSED

The three modified test files exist. Commits 3fe9d5864e and ae082ad714 are on HEAD's history.
