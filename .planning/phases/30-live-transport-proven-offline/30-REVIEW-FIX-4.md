---
phase: 30-live-transport-proven-offline
fixed_at: 2026-09-29T20:40:00Z
review_path: .planning/phases/30-live-transport-proven-offline/30-REVIEW-3.md
iteration: 4
findings_in_scope: 6
fixed: 6
skipped: 0
not_in_scope: [P30R3-WR-03, P30R3-IN-02, P30R3-IN-03]
status: all_fixed
---

# Phase 30: Code Review Fix Report, round 4 (P30R3-)

**Fixed at:** 2026-09-29T20:40:00Z
**Source review:** .planning/phases/30-live-transport-proven-offline/30-REVIEW-3.md (at `fcc1579eaa`)
**Iteration:** 4

**Summary:**
- In scope: P30R3-WR-01, WR-02, WR-04, WR-05 and WR-06, plus P30R3-IN-01.
- Fixed: 6. Skipped: 0.
- Not in scope, by instruction: P30R3-WR-03 and P30R3-IN-03, which await a developer ruling on
  finish-clock precedence. The finish-clock code and the docstring at the old `:941-943` are
  untouched. P30R3-IN-02 is a planning-doc disclosure and was not in scope either.
- No existing test assertion was changed or deleted. Every change is additive.
- No new exit code, refusal code, src module or import. Nothing under `schemas/`, the demo1b
  contract fixtures or `demo1b_contracts.py` was touched.
- No network was used and no live run was made. The DEMO-1B authorization is unconsumed.

## How RED was shown

For each new test, the specific check was disarmed by hand in the working file, using an exact
single-occurrence byte swap from a scratchpad script. The test was then run and the failure
recorded, and the file was restored from a scratchpad copy of itself. `cmp` confirmed each
restore was byte-identical. No `git checkout`, `restore`, `stash` or `reset` was used. Every
failure below is an assertion or the planted exception escaping. None is an ImportError.

## Fixed Issues

### P30R3-WR-01: offline-knowable caller errors are checked only after live GETs

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** 7822c9e4ba
**Status:** fixed: requires human verification (it changes where a refusal lands)
**Applied fix:**
- Where: inside the WR-04 `try`, after `require_approved_profile` and before
  `require_resolved_live_target`. That is after the run-root check, and before `RetainingFetch`
  is ever called.
- What runs there:
  - `LiveRepositoryEvidenceSource(...)` is constructed at the contract's schema-pinned
    `commit_sha`, for validation only. Construction does no I/O.
  - `_resolve_profiled_applicability(approved_profile, ems_repository_root=...)` is called.
- A failure returns `_immediate_refusal(exit_code=EXIT_RUN_FAILED, run_refusal=None,
  stage_refusal=RUN_UNCLASSIFIED_FAILURE)`, with no package and zero GETs.
- Codes: the exit code and code are exactly what these inputs produced late before (exit 14,
  `stage_refusal=RUN_UNCLASSIFIED_FAILURE`, `run_refusal=None`). Nothing new was minted.
- `_resolve_profiled_applicability` is `_applicability_records_for`'s former body, moved out
  unchanged. `_applicability_records_for` now delegates to it. The pre-check therefore runs
  exactly the code the later stage runs, so it accepts exactly what the later code accepts.

**Why the pre-check does not reuse its result (a disclosed cost):**
- The review suggested computing `applicability_records` once, before the GETs. That would
  force an existing assertion to change.
- `test_an_unclassified_failure_is_a_governed_stop_never_a_crash` monkeypatches
  `acquisition._applicability_records_for` to raise. It asserts a written package with
  `statement_part="RuntimeError raised during evidence acquisition or evaluation"` and
  `evidence_records == []`.
- Moving that call before the GETs would turn the planted failure into a no-package pre-GET
  refusal.
- So the pre-check calls the shared body under a different name. The late call through
  `_applicability_records_for` stays where it was, and the resolution now runs twice per run
  that gets past the profile gate.
- Measured cost: a clean recorded run went from 2.14 s to 3.58 s. The run test file went from
  54 s for 30 tests to about 120 s for 31 tests.
- A developer may prefer to accept the assertion change and compute once.

**Evidence:**
- Recorded fixture run still gives exit 0 with 21 UNSUPPORTED. A scratchpad probe printed
  `PROBE exit 0 stage None {'UNSUPPORTED': 21}`.
- New test: `test_a_bad_offline_run_input_is_refused_before_any_fetch`. Its three cases are a
  `..` path, paths passed as a `list`, and a missing EMS root. It asserts:
  - `fetch.urls == []`;
  - exit 14 and `stage_refusal == RUN_UNCLASSIFIED_FAILURE`;
  - `package is None`, `written is False` and `package_sha256 is None`;
  - no retained ids, and no `retained_responses/` or `package.json`.
- GREEN: the run file gave 31 passed.
- RED, both checks disarmed: `AssertionError: a '..' acquisition path` / `assert ['https://api...?recursive=1'] == []` / `Left contains 3 more items`.
- RED, only the EMS check disarmed: the two path cases passed, then `AssertionError: a missing EMS repository root` / `Left contains 10 more items`.

### P30R3-WR-02: the `input_problems` join escapes after every GET

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** e28f4d029b
**Status:** fixed: requires human verification (precedence note below)
**Applied fix:**
- The whole `if run_failure / elif acquisition_refused / elif problems / else` classification
  block now runs under a `try`. The block's text is unchanged apart from one reflowed f-string,
  whose string value is identical.
- An exception there sets `classification_failure`. After the tally variables are initialised,
  that failure is passed to the existing `_record_late_failure`, which:
  - empties the result set;
  - appends a `RUN_UNCLASSIFIED_FAILURE` limitation, "... raised while classifying the
    evaluation result";
  - sets exit 14 only if no earlier stage code already governs (R2-WR-01's existing rule).
- The package is then assembled and written as usual.
- The problem join is now total: `"; ".join(str(problem) for problem in problems)`. A non-str
  problem is therefore the ordinary governed `EVALUATION_INPUT_INCOMPLETE` stop, which names it.

**Precedence note:** in the classification-failure test, the acquisition branch had already set
exit 13 before its `reasons` read raised. Under R2-WR-01's rule, exit 13 and the chain code
stand, and the test pins that. This reuses R2-WR-01's documented rule; it is not a new ruling.

**Evidence:**
- New tests:
  - `test_a_non_str_input_problem_is_a_governed_stop_after_every_get` (the reviewer's probe
    `input_problems_not_str`). It asserts exit 9 with `EVALUATION_INPUT_INCOMPLETE`, a statement
    containing "input problems: a str problem; 7301", a written package and all 10 retained ids.
  - `test_a_classification_failure_is_a_governed_stop_after_every_get`. A refused acquisition
    result has had its `reasons` removed. It asserts exit 13 with the primary code, a written and
    schema-valid package, empty results, and a limitation reading "KeyError raised while
    classifying the evaluation result".
- GREEN: 2 passed. The whole run file gave 33 passed.
- RED-1, only `str()` disarmed: the non-str test failed with `KeyError: 'EVALUATION_INPUT_INCOMPLETE'` at `_assert_a_governed_stop` line 621. The limitation is absent because the join raised and the backstop caught it.
- RED-2, both disarmed (the pre-fix code): `TypeError: sequence item 1: expected str instance, int found` and `KeyError: 'reasons'` both escape `run_live_assessment`, so both tests fail.
- RED-3, only the `try` disarmed (`except ZeroDivisionError`): the classification test failed with `KeyError: 'reasons'` escaping from `demo1b_evidence_acquisition.py:1162`.

### P30R3-WR-04: WR-01's `resolve_head_commit` catch has no test (W1c)

**Files modified:** `tests/test_demo1b_live_assessment_run.py`
**Commit:** 328cdc515d
**Applied fix:**
- Added `test_a_head_commit_failure_is_refused_before_any_fetch`. It asserts:
  - exit 14, `run_refusal == RUN_UNCLASSIFIED_FAILURE` and `stage_refusal is None`;
  - `fetch.urls == []`, no package and no retained ids.
- The test builds its kwargs before patching, because `_approved_profile()` itself reads the
  real HEAD. The reviewer's sketch patched first and would have raised inside the test helper.
- GREEN: 1 passed.
- RED, mutant W1c applied by hand (the `try` removed): `RuntimeError: planted head-commit failure` escapes from `demo1b_evidence_acquisition.py:974`.

### P30R3-WR-05: WR-07's gate works only on a host with a proxy configured (W7b, W7c)

**Files modified:** `tests/test_demo1b_github_transport.py`
**Commit:** 5b11c4886b
**Applied fix:** test only. No code defect was shown, and the transport module is unchanged.
- **Structural test:** `test_the_opener_is_bound_once_and_never_extended`.
  - `_opener_rebinding_problems` requires exactly one `_OPENER` binding (Assign, AnnAssign or
    AugAssign, anywhere in the module).
  - It rejects any `global _OPENER` and any `.add_handler(...)` call.
  - Planted controls: W7b's second binding, W7c's `add_handler(ProxyHandler())`, and a
    `global _OPENER` rebinding. Each is reported.
- **Runtime test:** `test_the_opener_carries_no_proxy_handler_even_with_a_proxy_configured`.
  - `monkeypatch.setenv` sets `https_proxy` and `HTTPS_PROXY` to `http://proxy.invalid:3128`.
  - The module's own module-level `_OPENER` statements are parsed from `MODULE_PATH` and re-run,
    in order, in a copy of `vars(transport)`.
  - The resulting opener must carry no `ProxyHandler` and no `https_proxy_open`.
  - The check fires on every host, and `transport._OPENER` itself is never touched.
  - Positive controls: the W7b and W7c shapes, re-run the same way, do carry a proxy handler.
    This proves the planted environment variable is load-bearing on this host.
- D30-07: the file still imports no `urllib`, `http`, `socket`, `subprocess`, `importlib` or
  `asyncio` name. `urllib` is reached only through the loaded module's own namespace.
- **Disclosure:** the runtime half uses `exec` of `compile(...)` over the module's own
  statements. The D30-07 gate checks imports, not `exec`. A developer may judge that
  `exec`-by-namespace is too close to the spirit of D30-07.
- GREEN: the transport file gave 26 passed (24 + 2).
- RED, W7b appended by hand to `demo1b_github_transport.py`: both new tests failed with `AssertionError: assert ['_OPENER is ...es, not once'] == []` and `assert not True`. The two existing opener and redirect tests passed, which confirms the review's survival finding.
- RED, W7c appended by hand: both new tests failed with `AssertionError: assert ['add_handler... at line 459'] == []` and `assert not True`. The existing tests again passed.
- The module was restored byte-identical after each mutant.

### P30R3-WR-06: CR-01's run-level refusal is tested for only 2 of 10 chain codes (C4)

**Files modified:** `tests/test_demo1b_live_assessment_run.py`
**Commit:** 58cece3b82
**Applied fix:** test only.
- Added `test_every_provider_reachable_chain_refusal_is_a_governed_stop_with_its_own_exit_code`.
- It monkeypatches a live provider class's `__call__` to rewrite the real envelope after its
  real GETs. It drives six codes:
  - `EVIDENCE_REPOSITORY_COMMIT_MISMATCH`;
  - `EVIDENCE_NOTHING_ACQUIRED`;
  - `EVIDENCE_RECORD_NOT_LIVE_MARKED`;
  - `EVIDENCE_RECORD_MALFORMED`;
  - `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE`;
  - `EVIDENCE_RECORD_ID_NOT_UNIQUE`.
- Each goes through the existing `_assert_a_governed_acquisition_stop`: exit 13,
  `stage_refusal` and `acquisition_primary_reason` equal to the code, a statement containing
  "failing checks: CODE", and a package that differs from the clean run.
- Not driven:
  - `EVIDENCE_TARGET_NOT_RESOLVED` and `EVIDENCE_PROFILE_UNUSABLE` come from the target and
    profile seams, not from a provider.
  - The two provider-unavailable codes were already pinned.
- GREEN: 1 passed.
- RED, mutant C4 applied by hand (`acquisition_refused` became membership in the two
  provider-unavailable codes): the new test failed with `assert 0 == 13`, where
  `13 = acquisition.EXIT_ACQUISITION_REFUSED`. The six existing `acquisition` tests passed,
  which confirms C4 survived them.

### P30R3-IN-01: a raising start clock escapes

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** 1528c12b65
**Status:** fixed: requires human verification (choice of code below)
**Applied fix:**
- The start `clock()` call is wrapped in a `try`. A raise returns
  `_immediate_refusal(exit_code=EXIT_RUN_FAILED, run_refusal=RUN_UNCLASSIFIED_FAILURE,
  stage_refusal=None)`, before the contract check and before any GET.
- This follows the review's suggested shape, which mirrors DI-30-R2-01's ruled finish-clock
  outcome.
- The alternative would be to route it like a malformed instant (exit 10,
  `RUN_CLOCK_INVALID`). That was not chosen, because the ruling sent a raising finish clock to
  exit 14 rather than 10.
- The finish-clock code is untouched.
- Added `test_a_raising_start_clock_is_refused_before_any_fetch`.
- GREEN: 2 passed (with the malformed-clock test).
- RED, the `try` removed by hand: `RuntimeError: planted start-clock failure` escapes from `demo1b_evidence_acquisition.py:956`.

## Not fixed (by instruction)

- **P30R3-WR-03** (finish-clock precedence over an earlier stage refusal; RC3 and RC4) and
  **P30R3-IN-03** (the docstring's "the stage's own exit code and code always govern") await
  the developer's ruling on finish-clock precedence.
- No code, test or docstring for either was touched.

## Final verification

These ran at HEAD `1528c12b65`, one pytest process at a time, each with
`-p tests.aa4_suite_netblock` and without `--basetemp`. Output went to scratchpad files, which
were read directly.

- `tests/test_demo1b_*.py` (14 files): **307 passed** in 148.53 s.
- `tests/test_aa4_suite_credential_sweep.py` and `tests/test_aa4_suite_offline.py`: **57 passed**.
- `ruff check` on the three edited files only: **All checks passed!**
- `tests/test_lint_line_length_regression.py` and `tests/test_aa4_suite_lint.py`: **20 passed**.
- `git status --porcelain`: **266** lines, against a baseline of 265. The one extra line is this
  untracked report. Every fix commit lists only its own paths.

---

_Fixed: 2026-09-29T20:40:00Z_
_Fixer: Claude (gsd-code-fixer), round 4_
_Iteration: 4_
