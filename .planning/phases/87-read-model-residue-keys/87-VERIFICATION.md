---
phase: 87-read-model-residue-keys
verified: 2026-12-16T16:02:02Z
status: passed
score: 13/13 must-haves verified (3 ROADMAP success criteria + 10 PLAN truths)
overrides_applied: 0
deferred:
  - truth: "The pinned real render is unchanged by the 11 presence checks (T-87-11, accepted)"
    addressed_in: "Phase 91"
    evidence: "Phase 91 goal: 'Human Journey Checkpoint & End Suite' -- one governed end suite; D87-08 and D78-10 keep test_the_real_render_matches_the_pinned_sha256 out of phase verify sets"
---

# Phase 87: Read-Model Residue Keys Verification Report

**Phase Goal:** Each of the 11 read-model keys carried by v7.2 C6 yields a coded `READ_RECORDS_UNREADABLE` refusal
with a literal detail when missing, using the AUD71-6 pattern, with no new import in the demo5 closure (Q4).
**Verified:** 2026-12-16T16:02:02Z
**Status:** passed (one review warning, WR-01, disclosed below and judged not a gap against the goal)
**Re-verification:** No -- initial verification

Phase commits checked: BASE `1b86c5fd0e`; `40a64434e8` (test only, `M tests/test_demo5_read_model.py`, numstat
`55 0`); `fb4a0975d8` (source only, `M src/hayes_verify/demo5_read_model.py`, numstat `22 0`); `8b075ade7b` (SUMMARY);
`40b311195e` (REVIEW). `src/` and `tests/` are unchanged between `fb4a0975d8` and HEAD, and the three files have no
working-tree modification.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | Eleven in-memory plants on `plain`, one per key, RED by `AssertionError` before the fix and green after; the two load-bearing legs cover all of them (RCKEY-01) | VERIFIED | `MISSING_KEY_PLANTS` has 16 entries (5 + 11), every new id has a `EXPECTED_MISSING_KEY_DETAIL` row and a `_missing_key_plant` branch; plants are in memory (`json.loads`/`_package` + `copy.deepcopy`, `_rebound` for package side). Executor RED file (`87-01-red.txt`, written 10:54:20, commit 10:54:41 -0500): exit 1, `13 failed, 61 passed`, each of the 11 ids has exactly 1 FAILED node id and >=1 `E   AssertionError: ('<id>', "KeyError(...")` line, forbidden-kind grep 0. **Independently reproduced** by the verifier: HEAD tests with `_records_shape_problem` rebound in memory to its BASE body -> `11 failed, 5 passed`, each of the 11 failing at `:1613` with `AssertionError: ('<id>', "KeyError('<key>')")`. Green: verifier re-run `88 passed`. Both legs iterate `MISSING_KEY_PLANTS` unedited, so cover 16 plants; both were RED (by assertion) in the RED run and pass now. |
| SC2 | The demo5 closure pins in `tests/test_demo5_purity.py` pass unchanged (RCKEY-01) | VERIFIED | `git diff --quiet 1b86c5fd0e HEAD -- tests/test_demo5_purity.py` exit 0; source diff adds no `import`/`from`/module-level assignment (22 added lines, all inside `_records_shape_problem`); purity's 14 tests are inside the verifier's `88 passed`. |
| SC3 | The phase record lists every uncoded `KeyError` site beyond the 11 from research § 3 by name, as carried (RCKEY-02) | VERIFIED | One-to-one check below (§ Carried vs RESEARCH § 3): all 8 § 3 items present, each at the § 3 line + 22 in the read model (lines re-read at HEAD hold the named reads), labels/report lines unchanged; D87-06 wrong-typed row present and marked as a disclosed addition. |
| D87-01 | Six row-level keys required on every row by `any("<key>" not in row for row in ...)` | VERIFIED (code) / see WR-01 | Source `:213-226` uses `any(...)` over `terminal["control_accounting"]` and `package["controls"]`. Verifier behavioural probe calling `_records_shape_problem` directly with a 2-row record and the key removed from the **last** row returned the right detail for all six keys. The property is true in code; it is not test-enforced (WR-01). |
| D87-02 | Presence only, no type check | VERIFIED | The 22 added lines contain only `"<key>" not in ...` tests; no added `isinstance`. |
| D87-03 | Each missing key refuses `READ_RECORDS_UNREADABLE` with its own literal detail, no value/path | VERIFIED | Each of the 11 details occurs exactly once as a quoted literal in source and once in the test table (`1 1` x11); the parametrised test asserts type, code, prefix, `_source_strings()` membership and exact equality. |
| D87-04 | Grouped by record, RCKEY-01 order, package side guarded, precedence terminal/accounting/package | VERIFIED | Source order read directly: terminal_state -> reason_code, stopped_at, cause_code, known_limitations -> accounting control_id -> accounting_state, outcome, unresolved_condition, reason_code -> package control_id -> evaluator_output, cited_records -> fixture_statement -> events. All three package-side checks begin `package is not None and`; probe with `package=None` returns None. |
| D87-05 | SUMMARY Carried section one-to-one with § 3, with file:line | VERIFIED | See one-to-one table below. |
| D87-06 | Carried names the wrong-typed class as a disclosed addition | VERIFIED | Carried row 9, "disclosed addition to § 3 (D87-06)". Treated as an addition, not a mismatch. |
| D87-07 | Each of 11 RED by own AssertionError on a committed test-only commit before any source edit; no forbidden kind | VERIFIED | `40a64434e8` touches only the test file; source first touched in `fb4a0975d8`. Per-id evidence as SC1; `terminal_no_reason_code` shows 2 AssertionError lines (its own test plus the refusals leg) -- within criterion. |
| D87-07 legs | Refusals leg gives KeyError for all 16 when disarmed; details leg keeps exactly one survivor | VERIFIED | Both legs pass at HEAD over the 16-entry table (in the 88 passed); the refusals leg asserts `type(disarmed) is KeyError` per plant, the details leg asserts `survived == [control_plant]`. |
| D87-08 | Verify set green; real-render pin not run | VERIFIED (executor evidence) | `87-01-set.txt` exit 0, `168 passed`; `real_render` grep in it 0. Verifier did not re-run the set (only the targeted 88). |
| RCKEY-01 pins | No import and no module-level constant added | VERIFIED | As SC2. |

**Score:** 13/13 truths verified.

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

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `src/hayes_verify/demo5_read_model.py` | 11 presence checks returning literal details; contains "the package lacks fixture_statement" | VERIFIED | Exists, substantive (22 lines), wired: `_records_shape_problem` runs first in `build_results`, before `_check_binding`; detail surfaces as `ReadModelRefused(READ_RECORDS_UNREADABLE, ...)` (proved by the green parametrised test). |
| `tests/test_demo5_read_model.py` | 16-entry `MISSING_KEY_PLANTS`; contains `package_no_fixture_statement` | VERIFIED | Present; pure insertion (55 0); consumed by the parametrised test and both legs. |
| `87-01-SUMMARY.md` | RED evidence, green evidence, `## Carried` | VERIFIED | All present; `requirements-completed: [RCKEY-01, RCKEY-02]` line exists exactly once. |

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| `_records_shape_problem` | `_build` / `build_results` | returned detail -> `ReadModelRefused(READ_RECORDS_UNREADABLE, detail)` | WIRED (green test asserts code and exact detail through `_build`) |
| `MISSING_KEY_PLANTS` | parametrised test + both legs | `@pytest.mark.parametrize("plant", MISSING_KEY_PLANTS)`, `for plant in MISSING_KEY_PLANTS` (x2) | WIRED |

### Data-Flow Trace (Level 4)

Not applicable (no rendering artifact; the refusal path is exercised end to end by the parametrised test through `_build`).

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Targeted green | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo5_read_model.py tests/test_demo5_purity.py` | `88 passed in 7.38s`, exit 0 (`C:/temp/v80-p87/87-V-green.txt`) | PASS |
| RED reproduced independently | same interpreter, `-p v87_base_shape` (scratch plugin rebinding `_records_shape_problem` to its BASE body in memory) on `::test_a_missing_run_record_key_refuses_with_a_code` | `11 failed, 5 passed`, each new id by `AssertionError: ('<id>', "KeyError('<key>')")` (`C:/temp/v80-p87/87-V-red.txt`) | PASS |
| Every-row behaviour | direct call of `_records_shape_problem` with the key removed from the last of 2 rows/controls | correct detail for all 6 row-level keys; `None` for a clean record and for `package=None` | PASS |
| Interpreter binding (T-1-28) | `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` | PASS |

Process check printed 0 before each pytest. The real-render pin and the full suite were not run.

### Probe Execution

Not applicable: no probe scripts are declared by the phase.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|---|---|---|---|---|
| RCKEY-01 | 87-01 | 11 keys refuse coded with literal detail; one in-memory plant per key RED by AssertionError; two legs extended; closure pins unchanged | SATISFIED | SC1, SC2, D87-03, D87-07 rows above |
| RCKEY-02 | 87-01 | Sites beyond the 11 listed by name in the phase record, carried; checked against RESEARCH § 3 by VERIFICATION | SATISFIED | One-to-one table above |

REQUIREMENTS.md maps only RCKEY-01 and RCKEY-02 to Phase 87; both are claimed by 87-01. No orphaned requirement.
(Both boxes are still `[ ]` / Pending in REQUIREMENTS.md; ticking is by hand and was not done here, per instruction.)

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| phase diff (src, tests) | -- | TBD/FIXME/XXX/TODO | none added | -- |
| `tests/test_demo5_read_model.py` | 1568-1597 | row-level plants delete from index `[0]` only (REVIEW WR-01) | Warning | Every-row strictness of D87-01 is true in code but not test-enforced; a row-0-only regression would pass the suite. Does not affect the goal as stated. |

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
- **IN-01** (stale docstring), **IN-02** (half table-driven builder), **IN-04** (`c` naming): cosmetic, no bearing on
  the goal.
- **IN-03** (a keyless and unbound package now refuses UNREADABLE rather than NOT_BOUND): consistent with the Phase 85
  precedence and with D87-04's shape-check-first placement; no bearing on the goal, worth recording for Phase 90's
  refusal views.

### Human Verification Required

None. (The real-render pin is deferred to the Phase 91 end suite by D87-08/D78-10 and T-87-11; recorded under
`deferred`, not as a human item.)

### Gaps Summary

No gaps. All three ROADMAP success criteria and all ten PLAN must-have truths hold in the codebase; RED was
reproduced independently, not taken from the SUMMARY. One disclosed warning (WR-01: D87-01 every-row is true in code
but not test-enforced).

---

_Verified: 2026-12-16T16:02:02Z_
_Verifier: Claude (gsd-verifier)_
