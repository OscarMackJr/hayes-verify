---
phase: 87-read-model-residue-keys
verified: 2026-12-16T16:48:47Z
status: passed
score: 20/20 must-haves verified (3 ROADMAP success criteria + 10 87-01 PLAN truths + 7 87-02 PLAN truths)
overrides_applied: 0
re_verification:
  previous_status: passed
  previous_score: 13/13
  previous_verified: 2026-12-16T16:02:02Z
  previous_commit: d4e87368de
  gaps_closed:
    - "87-REVIEW WR-01 (a warning in the initial report, not a gap): D87-01 every-row strictness is now test-enforced by tests/test_demo5_read_model.py::test_a_key_missing_from_the_last_row_refuses_with_a_code (8 ids) and ::test_the_every_row_checks_are_load_bearing (gap plan 87-02, d4b9f6d188)"
  gaps_remaining: []
  regressions: []
deferred:
  - truth: "The pinned real render is unchanged by the 11 presence checks (T-87-11, accepted)"
    addressed_in: "Phase 91"
    evidence: "Phase 91 goal: 'Human Journey Checkpoint & End Suite' -- one governed end suite; D87-08 and D78-10 keep test_the_real_render_matches_the_pinned_sha256 out of phase verify sets"
---

# Phase 87: Read-Model Residue Keys Verification Report

**Phase Goal:** Each of the 11 read-model keys carried by v7.2 C6 yields a coded `READ_RECORDS_UNREADABLE` refusal
with a literal detail when missing, using the AUD71-6 pattern, with no new import in the demo5 closure (Q4).
**Verified:** 2026-12-16T16:48:47Z (re-verification); initial verification 2026-12-16T16:02:02Z at `d4e87368de`
**Status:** passed. WR-01, the one review warning of the initial report, is closed by gap plan 87-02 (evidence in §
Re-verification after gap plan 87-02); no open warning remains from WR-01.
**Re-verification:** Yes -- after gap-closure plan 87-02 (commits `ef78b39a51` plan, `d4b9f6d188` test only,
`bb3533384e` SUMMARY). Initial verification: No -- initial verification (status passed, 13/13, one review warning
WR-01 disclosed and judged not a gap against the goal).

Phase commits checked: BASE `1b86c5fd0e`; `40a64434e8` (test only, `M tests/test_demo5_read_model.py`, numstat
`55 0`); `fb4a0975d8` (source only, `M src/hayes_verify/demo5_read_model.py`, numstat `22 0`); `8b075ade7b` (SUMMARY);
`40b311195e` (REVIEW). `src/` and `tests/` are unchanged between `fb4a0975d8` and HEAD, and the three files have no
working-tree modification.

(Re-verification addendum to the paragraph above, which held at `d4e87368de` and is carried verbatim: since then
`tests/` has changed by exactly one commit, `d4b9f6d188` (`M tests/test_demo5_read_model.py`, numstat `89 0` against
`d4e87368de`, removed-line grep `0`); `src/` is still unchanged (`git diff --quiet d4e87368de HEAD -- src` exit 0);
`tests/test_demo5_read_model.py` and `src/hayes_verify/demo5_read_model.py` have no working-tree modification.)

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | Eleven in-memory plants on `plain`, one per key, RED by `AssertionError` before the fix and green after; the two load-bearing legs cover all of them (RCKEY-01) | VERIFIED | `MISSING_KEY_PLANTS` has 16 entries (5 + 11), every new id has a `EXPECTED_MISSING_KEY_DETAIL` row and a `_missing_key_plant` branch; plants are in memory (`json.loads`/`_package` + `copy.deepcopy`, `_rebound` for package side). Executor RED file (`87-01-red.txt`, written 10:54:20, commit 10:54:41 -0500): exit 1, `13 failed, 61 passed`, each of the 11 ids has exactly 1 FAILED node id and >=1 `E   AssertionError: ('<id>', "KeyError(...")` line, forbidden-kind grep 0. **Independently reproduced** by the verifier: HEAD tests with `_records_shape_problem` rebound in memory to its BASE body -> `11 failed, 5 passed`, each of the 11 failing at `:1613` with `AssertionError: ('<id>', "KeyError('<key>')")`. Green: verifier re-run `88 passed`. Both legs iterate `MISSING_KEY_PLANTS` unedited, so cover 16 plants; both were RED (by assertion) in the RED run and pass now. |
| SC2 | The demo5 closure pins in `tests/test_demo5_purity.py` pass unchanged (RCKEY-01) | VERIFIED | `git diff --quiet 1b86c5fd0e HEAD -- tests/test_demo5_purity.py` exit 0; source diff adds no `import`/`from`/module-level assignment (22 added lines, all inside `_records_shape_problem`); purity's 14 tests are inside the verifier's `88 passed`. |
| SC3 | The phase record lists every uncoded `KeyError` site beyond the 11 from research § 3 by name, as carried (RCKEY-02) | VERIFIED | One-to-one check below (§ Carried vs RESEARCH § 3): all 8 § 3 items present, each at the § 3 line + 22 in the read model (lines re-read at HEAD hold the named reads), labels/report lines unchanged; D87-06 wrong-typed row present and marked as a disclosed addition. |
| D87-01 | Six row-level keys required on every row by `any("<key>" not in row for row in ...)` | VERIFIED (code) / see WR-01 -- **re-verification: VERIFIED (code and test); WR-01 closed by 87-02** | Source `:213-226` uses `any(...)` over `terminal["control_accounting"]` and `package["controls"]`. Verifier behavioural probe calling `_records_shape_problem` directly with a 2-row record and the key removed from the **last** row returned the right detail for all six keys. The property is true in code; it is not test-enforced (WR-01). **Re-verification:** the last sentence held at `d4e87368de` and no longer holds. At HEAD the property is test-enforced for the six keys and for the two Phase 85 `control_id` row checks by `test_a_key_missing_from_the_last_row_refuses_with_a_code` (8 ids) and `test_the_every_row_checks_are_load_bearing`; see rows 87-02/T1..T7. |
| D87-02 | Presence only, no type check | VERIFIED | The 22 added lines contain only `"<key>" not in ...` tests; no added `isinstance`. (Re-verification: source unchanged since, so still holds.) |
| D87-03 | Each missing key refuses `READ_RECORDS_UNREADABLE` with its own literal detail, no value/path | VERIFIED | Each of the 11 details occurs exactly once as a quoted literal in source and once in the test table (`1 1` x11); the parametrised test asserts type, code, prefix, `_source_strings()` membership and exact equality. |
| D87-04 | Grouped by record, RCKEY-01 order, package side guarded, precedence terminal/accounting/package | VERIFIED | Source order read directly: terminal_state -> reason_code, stopped_at, cause_code, known_limitations -> accounting control_id -> accounting_state, outcome, unresolved_condition, reason_code -> package control_id -> evaluator_output, cited_records -> fixture_statement -> events. All three package-side checks begin `package is not None and`; probe with `package=None` returns None. |
| D87-05 | SUMMARY Carried section one-to-one with § 3, with file:line | VERIFIED | See one-to-one table below. |
| D87-06 | Carried names the wrong-typed class as a disclosed addition | VERIFIED | Carried row 9, "disclosed addition to § 3 (D87-06)". Treated as an addition, not a mismatch. |
| D87-07 | Each of 11 RED by own AssertionError on a committed test-only commit before any source edit; no forbidden kind | VERIFIED | `40a64434e8` touches only the test file; source first touched in `fb4a0975d8`. Per-id evidence as SC1; `terminal_no_reason_code` shows 2 AssertionError lines (its own test plus the refusals leg) -- within criterion. |
| D87-07 legs | Refusals leg gives KeyError for all 16 when disarmed; details leg keeps exactly one survivor | VERIFIED | Both legs pass at HEAD over the 16-entry table (in the 88 passed); the refusals leg asserts `type(disarmed) is KeyError` per plant, the details leg asserts `survived == [control_plant]`. (Re-verification: both legs byte-unchanged by 87-02 -- removed-line grep `0` -- and pass in the re-run's `97 passed`.) |
| D87-08 | Verify set green; real-render pin not run | VERIFIED (executor evidence) | `87-01-set.txt` exit 0, `168 passed`; `real_render` grep in it 0. Verifier did not re-run the set (only the targeted 88). |
| RCKEY-01 pins | No import and no module-level constant added | VERIFIED | As SC2. |
| 87-02/T1 | D87-01 / WR-01: each of the eight row-level checks (accounting control_id, accounting_state, outcome, unresolved_condition, reason_code; package-control control_id, evaluator_output, cited_records) refuses READ_RECORDS_UNREADABLE with its own EXPECTED_MISSING_KEY_DETAIL literal when the key is missing from the LAST row or control only, with row 0 intact. Enforced by `::test_a_key_missing_from_the_last_row_refuses_with_a_code` (8 parametrised ids) | VERIFIED | Test read at `tests/test_demo5_read_model.py:1744-1751`: parametrised over `LAST_ROW_PLANTS`, asserts `type(raised) is read_model.ReadModelRefused`, `raised.code == "READ_RECORDS_UNREADABLE"` and `str(raised) == UNREADABLE_PREFIX + EXPECTED_MISSING_KEY_DETAIL[plant]`. `LAST_ROW_PLANTS` (`:1696-1699`) is the 8 ids in the plan's order. Verifier run `-rA` of the 9 new node ids: all 8 ids `PASSED`, `9 passed` (`C:/temp/v80-p87/87-V2-new.txt`). |
| 87-02/T2 | The last row is a different row from row 0: `_last_row_plant` asserts `len(rows) > 1` / `len(controls) > 1` and that row 0 still carries the key; `plain` has 21 accounting rows and 21 package controls | VERIFIED | `_last_row_plant` (`:1702-1722`) contains `assert len(rows) > 1`, `del rows[-1][key]`, `assert key in rows[0]`, `assert planted != terminal`, and the package-side mirror (`len(controls) > 1`, `controls[-1]`, `controls[0]`, `planted_package != package`); deep copies, terminal via `records._replace(terminal=_dumps(...))`, package via `_rebound`. The 21/21 count and `EMS-CTRL-009`/`EMS-CTRL-079` are executor probe evidence (`87-02-probe-exec.txt`); the verifier did not re-run the probe, but the `> 1` assertions run inside every one of the 8 passing ids, so the last row is not row 0 in every passing run. |
| 87-02/T3 | D87-01 is test-enforced: `::test_the_every_row_checks_are_load_bearing` swaps `_records_shape_problem` in memory (existing `monkeypatch` parameter only) for a per-check row-0-only mutant, one check at a time; under each of the 8 mutants the row-0 test still passes and the last-row plant escapes as `KeyError` with `args == (key,)`; restored, the last-row plant refuses with its detail | VERIFIED | Read at `:1754-1770`: asserts `len(LAST_ROW_PLANTS) == 8` and `set(LAST_ROW_PLANTS) <= set(MISSING_KEY_PLANTS)`; captures `original`; per plant `monkeypatch.setattr(read_model, "_records_shape_problem", _row_zero_only(original, plant))`, calls `test_a_missing_run_record_key_refuses_with_a_code(plain, plant)`, `mutated = _raised_by(_build, records)`, `monkeypatch.undo()`, asserts `type(mutated) is KeyError` and `mutated.args == (key,)`, then calls the last-row test restored; ends `assert read_model._records_shape_problem is original`. `_row_zero_only` (`:1725-1741`) deep-copies the terminal or package, `setdefault(key, None)` on rows/controls `[1:]` only, and calls `original` with the five positional arguments -- i.e. exactly the plant's own check sees row 0 only. Wiring: `_build` resolves `_records_shape_problem` by module-global lookup at call time (`src/hayes_verify/demo5_read_model.py:525`), so the swap takes effect. The leg passes (`9 passed`, and inside `97 passed`). |
| 87-02/T4 | The review's textual row-0-only mutant of each of the 8 checks gives exactly `2 failed, 81 passed` (own last-row id and the load-bearing leg); unmutated `83 passed` | VERIFIED -- **independently reproduced** | Executor run `87-02-textual-mutants-exec.txt` (nine lines, in SUMMARY). Verifier wrote its own plugin `C:/temp/v80-p87/v87v2_mutant.py` (rewrites the selected `any(...)` line of HEAD's `_records_shape_problem` to `...[:1])` in memory, asserting each target line occurs exactly once) and driver `v87v2_driver.py` (one sequential subprocess per choice, repo venv interpreter, `-p tests.aa4_suite_netblock`). Result (`C:/temp/v80-p87/87-V2-mutants.txt`): `none | exit 0 | 83 passed`; each of the 8 plants `exit 1 | 2 failed, 81 passed` with failures exactly `test_a_key_missing_from_the_last_row_refuses_with_a_code[<plant>]` and `test_the_every_row_checks_are_load_bearing`; additionally `all` (all 8 truncated at once) `9 failed, 74 passed` (the 8 ids + the leg). Every 87-01 row-0 test and both 87-01 legs passed under every mutant -- confirming the review's finding that they could not see the regression, and that the new tests can. |
| 87-02/T5 | Pure insertion: numstat `89 0`, sha256 `9b6ccdeb...cd20d`; `MISSING_KEY_PLANTS` keeps 16 entries and both existing legs byte-unchanged; source not touched | VERIFIED | `git diff --numstat d4e87368de HEAD -- src tests` prints only `89 0 tests/test_demo5_read_model.py`; `git diff -U0 ... | grep -cE '^-[^-]'` prints `0`; `sha256sum` at HEAD `9b6ccdeb550e0435f9014aa04ed363747d4b8f118cf708a38d1766e4255cd20d`; block starts at `:1684`, after the details leg (`:1652-1681`), so no table or leg line moved or changed; `git diff --quiet d4e87368de HEAD -- src` exit 0. Forbidden-construct grep (`exec(`, `eval(`, `sys.modules`, `importlib`, `as monkeypatch`) on the committed file: `0`. |
| 87-02/T6 | The verify set gives `107 passed`; the real-render pin is not run | VERIFIED -- **re-run by the verifier** | `C:/temp/v80-p87/87-V2-set.txt`: exit 0, `107 passed in 40.14s`; `real_render` grep `0`. |
| 87-02/T7 | 87-02-SUMMARY.md does not re-claim RCKEY-01: `requirements-completed: []` and `requirements-contributed: [RCKEY-01]`; `test_new_summaries_carry_a_requirements_completed_list` passes | VERIFIED | Greps: `requirements-completed: []` 1, `requirements-contributed: [RCKEY-01]` 1, frontmatter `^requirements` 2, frontmatter `contribut` 1. 87-01-SUMMARY.md still carries `requirements-completed: [RCKEY-01, RCKEY-02]` (line 27). Verifier run of `test_new_summaries_carry_a_requirements_completed_list` and `test_new_verified_and_reviewed_instants_are_real`: `2 passed` (`87-V2-post.txt`, before this report was written). |

**Score:** 13/13 truths verified (initial). **Re-verification score: 20/20** (the 13 above, regression-checked, plus
the 7 87-02 must-have truths).

### Carried section vs RESEARCH § 3 (one-to-one, D87-05)

| § 3 item (§ 3 line) | SUMMARY Carried row | Line at HEAD, re-read | Match |
|---|---|---|---|
| `control_result` (:344, :356) | row 1: `:366`, `:378` | `:366 result = output["control_result"]`; `:378 ...["evaluator_output"]["control_result"]` | yes |
| `unresolved_condition` (:304, :437) | row 2: `:326`, `:459` | `:326 ... output["unresolved_condition"]`; `:459 "unresolved_condition": output[...]` | yes |
| `mismatch_detail` (:438) | row 3: `:460` | `:460 "mismatch_detail": output["mismatch_detail"]` | yes |
| `input_problem` (:426) | row 4: `:448` | `:448 ... output["input_problem"]` | yes |
| `applicability_source` (:427) | row 5: `:449` | `:449 ... output["applicability_source"]` | yes |
| non-last event `entered_state` (:539; `.get` at :285) | row 6: `:561` (`.get` at `:307`) | `:561 [event["entered_state"] ...]`; `:307 events[-1][1].get("entered_state")` | yes |
| cited entry `evidence_record_id` (`demo5_labels.py:278`) | row 7 | `demo5_labels.py:278 [record["evidence_record_id"] ...]`, file unchanged since BASE | yes |
| `demo5_report.run_inputs` missing manifest/terminal (`demo5_report.py:609-610`) | row 8 | `:609 records[prefix + _MANIFEST]`, `:610 records[prefix + _TERMINAL]`, file unchanged since BASE | yes |
| (not in § 3) | row 9: wrong-typed value of any of the 11 keys, D87-06 | -- | disclosed addition |

No § 3 item is missing; no Carried row other than row 9 lacks a § 3 source. The section states the items are carried,
not fixed, under Q4, and that no test pins them.

(Re-verification: `src/` is unchanged since `d4e87368de`, so every source line cited in this table still holds; the
carried items remain carried, not fixed, and 87-02 adds no test for them.)

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `src/hayes_verify/demo5_read_model.py` | 11 presence checks returning literal details; contains "the package lacks fixture_statement" | VERIFIED | Exists, substantive (22 lines), wired: `_records_shape_problem` runs first in `build_results`, before `_check_binding`; detail surfaces as `ReadModelRefused(READ_RECORDS_UNREADABLE, ...)` (proved by the green parametrised test). |
| `tests/test_demo5_read_model.py` | 16-entry `MISSING_KEY_PLANTS`; contains `package_no_fixture_statement` | VERIFIED | Present; pure insertion (55 0); consumed by the parametrised test and both legs. |
| `87-01-SUMMARY.md` | RED evidence, green evidence, `## Carried` | VERIFIED | All present; `requirements-completed: [RCKEY-01, RCKEY-02]` line exists exactly once. |
| `tests/test_demo5_read_model.py` (87-02) | `LAST_ROW_ACCOUNTING_KEYS`, `LAST_ROW_PACKAGE_CONTROL_KEYS`, `LAST_ROW_PLANTS`, `_last_row_plant`, `_row_zero_only`, the 8-id last-row test and the per-check mutant leg; contains `def test_the_every_row_checks_are_load_bearing(` | VERIFIED | All seven names present at `:1688-1770`; substantive (89 lines, real assertions, no stub); wired (collected and run: 83 in the file, 9 new). |
| `87-02-SUMMARY.md` | commits, pre-registered figures as checked, leg and textual-mutant kill evidence, requirements choice; contains `requirements-contributed: [RCKEY-01]` | VERIFIED | All present; the nine textual-mutant lines match the verifier's independent run line for line on outcome and failing ids. |

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| `_records_shape_problem` | `_build` / `build_results` | returned detail -> `ReadModelRefused(READ_RECORDS_UNREADABLE, detail)` | WIRED (green test asserts code and exact detail through `_build`) |
| `MISSING_KEY_PLANTS` | parametrised test + both legs | `@pytest.mark.parametrize("plant", MISSING_KEY_PLANTS)`, `for plant in MISSING_KEY_PLANTS` (x2) | WIRED |
| `test_the_every_row_checks_are_load_bearing` | `src/hayes_verify/demo5_read_model.py::_records_shape_problem` | `monkeypatch.setattr(read_model, "_records_shape_problem", _row_zero_only(original, plant))` (`:1762`); `_build` looks the name up at call time (`:525`) | WIRED (pattern present; behaviour proved: the leg fails under each textual mutant, passes unmutated) |
| `LAST_ROW_PLANTS` | `EXPECTED_MISSING_KEY_DETAIL` and `MISSING_KEY_PLANTS` (87-01 tables, unchanged) | `assert set(LAST_ROW_PLANTS) <= set(MISSING_KEY_PLANTS)` (`:1758`); the last-row test indexes `EXPECTED_MISSING_KEY_DETAIL[plant]` | WIRED |

### Data-Flow Trace (Level 4)

Not applicable (no rendering artifact; the refusal path is exercised end to end by the parametrised test through `_build`).

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Targeted green | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo5_read_model.py tests/test_demo5_purity.py` | `88 passed in 7.38s`, exit 0 (`C:/temp/v80-p87/87-V-green.txt`) | PASS |
| RED reproduced independently | same interpreter, `-p v87_base_shape` (scratch plugin rebinding `_records_shape_problem` to its BASE body in memory) on `::test_a_missing_run_record_key_refuses_with_a_code` | `11 failed, 5 passed`, each new id by `AssertionError: ('<id>', "KeyError('<key>')")` (`C:/temp/v80-p87/87-V-red.txt`) | PASS |
| Every-row behaviour | direct call of `_records_shape_problem` with the key removed from the last of 2 rows/controls | correct detail for all 6 row-level keys; `None` for a clean record and for `package=None` | PASS |
| Interpreter binding (T-1-28) | `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` | PASS |
| Re-verification: targeted green at HEAD | same command as "Targeted green" | `97 passed in 5.88s`, exit 0 (`C:/temp/v80-p87/87-V2-green.txt`) (88 + 9 new) | PASS |
| Re-verification: the 9 new node ids | `... -rA "tests/test_demo5_read_model.py::test_a_key_missing_from_the_last_row_refuses_with_a_code" "tests/test_demo5_read_model.py::test_the_every_row_checks_are_load_bearing"` | 9 `PASSED` lines, `9 passed in 0.73s` (`87-V2-new.txt`) | PASS |
| Re-verification: textual mutants, independent | `./.venv/Scripts/python.exe -B C:/temp/v80-p87/v87v2_driver.py` | `none` 83 passed; each of 8 `2 failed, 81 passed` (own id + leg); `all` `9 failed, 74 passed` (`87-V2-mutants.txt`) | PASS |
| Re-verification: verify set | 87-02 Task 2 set command | `107 passed in 40.14s`, exit 0, real_render grep 0 (`87-V2-set.txt`) | PASS |
| Re-verification: frontmatter rules | `... tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list ...::test_new_verified_and_reviewed_instants_are_real` | `2 passed` (`87-V2-post.txt`) | PASS |
| Re-verification: lint, that file only | `./.venv/Scripts/python.exe -m ruff check tests/test_demo5_read_model.py` | `All checks passed!` | PASS |
| Re-verification: interpreter binding | as above | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` | PASS |

Process check printed 0 before each pytest. The real-render pin and the full suite were not run.
(Re-verification: the same holds -- process check `0` before each of the five pytest invocations, the driver's
subprocesses run sequentially, no `--basetemp`, real-render pin and full suite not run.)

### Probe Execution

Not applicable: no probe scripts are declared by the phase. (87-02's `p87_02_probe.py` is a planner scratch probe,
not a declared phase probe; its output is executor evidence cited under 87-02/T2.)

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|---|---|---|---|---|
| RCKEY-01 | 87-01 | 11 keys refuse coded with literal detail; one in-memory plant per key RED by AssertionError; two legs extended; closure pins unchanged | SATISFIED | SC1, SC2, D87-03, D87-07 rows above |
| RCKEY-02 | 87-01 | Sites beyond the 11 listed by name in the phase record, carried; checked against RESEARCH § 3 by VERIFICATION | SATISFIED | One-to-one table above |
| RCKEY-01 (contributed) | 87-02 | D87-01 every-row enforcement under RCKEY-01 | SATISFIED | 87-02/T1..T7 above; 87-02-SUMMARY lists it as contributed, not completed again |

REQUIREMENTS.md maps only RCKEY-01 and RCKEY-02 to Phase 87; both are claimed by 87-01. No orphaned requirement.
(Both boxes are still `[ ]` / Pending in REQUIREMENTS.md; ticking is by hand and was not done here, per instruction.)
(Re-verification: still `[ ]` / Pending at REQUIREMENTS.md lines 33, 40, 116, 117; not ticked here.)

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| phase diff (src, tests) | -- | TBD/FIXME/XXX/TODO | none added | -- |
| `tests/test_demo5_read_model.py` | 1568-1597 | row-level plants delete from index `[0]` only (REVIEW WR-01) | Warning -- **closed by 87-02 (re-verification)** | Every-row strictness of D87-01 is true in code but not test-enforced; a row-0-only regression would pass the suite. Does not affect the goal as stated. **Re-verification:** the row-0 plants are unchanged (by design), but a row-0-only regression of any of the 8 checks now fails two tests (independently shown above). |
| 87-02 insertion (`tests/test_demo5_read_model.py:1684-1770`) | -- | TBD/FIXME/XXX/TODO; stubs; forbidden constructs | none (grep 0 on added lines; forbidden-construct grep 0 on the file) | -- |

### Code review findings and the goal

- **WR-01 (row-0-only plants).** Considered explicitly. The phase goal and ROADMAP SC1-SC3 require that a missing key
  yields the coded refusal, each plant RED-then-green, and both legs covering the plants; all hold. The D87-01
  must-have truth is worded about the check form ("required on every row by an `any(...)` check"), and that is true
  in the code and confirmed behaviourally on a last-row plant. What is missing is a test that would fail if the
  check were narrowed to row 0. No PLAN threat row claims a test enforces every-row (T-87-01 names only the
  missing-key refusal), so there is no asserted-but-absent gate under the CLAUDE.md rule; it is an unenforced
  property, also shared by the two pre-existing Phase 85 `control_id` row checks. **Decision: WARNING, not a gap;
  status not downgraded.** Recommend carrying WR-01 to a later phase or a small gap plan (a last-row variant of each
  row-level plant, asserting `plain` has more than one row) if the developer wants D87-01 test-pinned.
  - **Re-verification disposition: CLOSED by gap plan 87-02** (developer ruling 2026-12-16 "write gap plan 87-02",
    as recorded in 87-02-PLAN.md § objective; not verified by the verifier beyond that record). The paragraph above
    is the initial report's text, carried verbatim; its "What is missing" sentence held at `d4e87368de` and no
    longer holds. Evidence: the 8 last-row ids and `test_the_every_row_checks_are_load_bearing` exist and pass
    (87-02/T1, T3); the review's own textual mutant, applied to each of the 8 checks in turn by the verifier's own
    plugin, fails exactly that check's last-row id and the leg, while all 74 pre-existing tests in the file (16
    row-0 ids and both 87-01 legs included) still pass (87-02/T4). The fix differs in form from the review's
    suggestion (a separate last-row table and test plus an in-memory per-check mutant leg, rather than an index
    parametrisation of `_missing_key_plant`); the plan records this as "agent pick (Q8), not a ruling", and the
    review's stated acceptance -- "so that a check limited to row 0 fails", with `plain` asserted to have more
    than one row -- is met. It also covers the two Phase 85 `control_id` row checks the review named.
- **IN-01** (stale docstring), **IN-02** (half table-driven builder), **IN-04** (`c` naming): cosmetic, no bearing on
  the goal. (Re-verification: untouched by 87-02, by its out-of-scope list; still open, still cosmetic.)
- **IN-03** (a keyless and unbound package now refuses UNREADABLE rather than NOT_BOUND): consistent with the Phase 85
  precedence and with D87-04's shape-check-first placement; no bearing on the goal, worth recording for Phase 90's
  refusal views. (Re-verification: untouched by 87-02; still worth recording for Phase 90.)

### Disclosures carried by the re-verification

- **Shard-count drift (from 87-02-SUMMARY, confirmed by count).** `tests/suite_shards.json` records a collected count
  for the shard holding `tests/test_demo5_read_model.py` that is now 9 short (74 -> 83 collected in the file). Not
  edited, per 87-02; the Phase 91 end suite re-measures. The verifier did not open `suite_shards.json`; the +9 is the
  collected-count difference measured in the runs above.
- **Known red outside scope.** `tests/test_planning_record_frontmatter.py::test_closed_new_phases_have_a_compliant_validation`
  is red on `87-VALIDATION.md` (draft). Not run, not fixed here; it is fixed at the by-hand phase close.
- **What was not re-run.** The 87-02 planner/executor probe (`p87_02_probe.py`, the `ROWS 21 CONTROLS 21` and
  `EMS-CTRL-009`/`EMS-CTRL-079` figures) and the dangling walk (`DANGLING 0`) are executor evidence only. The D87-08
  168-test 87-01 set was not re-run (as in the initial report); the 87-02 107-test set was.
- **Developer ruling cited, not adjudicated.** The ruling that ordered 87-02 is cited from 87-02-PLAN.md; the
  verifier did not see the ruling itself.

### Human Verification Required

None. (The real-render pin is deferred to the Phase 91 end suite by D87-08/D78-10 and T-87-11; recorded under
`deferred`, not as a human item.) (Re-verification: unchanged; 87-02 T-87-24 accepts the same, with no source line
changed.)

### Gaps Summary

No gaps. All three ROADMAP success criteria and all ten PLAN must-have truths hold in the codebase; RED was
reproduced independently, not taken from the SUMMARY. One disclosed warning (WR-01: D87-01 every-row is true in code
but not test-enforced).

**Re-verification:** No gaps. The 13 initial truths still hold (source unchanged since `d4e87368de`; the 87-01 tests
are byte-unchanged and pass), and all seven 87-02 must-have truths hold, with the verify set and the textual-mutant
kill matrix re-run by the verifier rather than taken from the SUMMARY. The one disclosed warning of the initial report,
WR-01, is closed by 87-02. Remaining open review items: IN-01..IN-04 (informational, unchanged).

---

_Verified: 2026-12-16T16:48:47Z (re-verification); initial 2026-12-16T16:02:02Z_
_Verifier: Claude (gsd-verifier)_
