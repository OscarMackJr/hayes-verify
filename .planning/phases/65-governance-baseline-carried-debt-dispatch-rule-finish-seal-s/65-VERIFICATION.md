---
phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
verified: 2026-11-26T00:00:00Z
status: gaps_found
score: 3/5 success criteria verified (SC2, SC4, SC5); SC3 PARTIAL (one ruled, disclosed red, routed to 65.1); SC1 NEEDS HUMAN (OQ4 reading is an agent pick)
overrides_applied: 0
gaps:
  - truth: "SC3 / DDEBT-01: no existing refusal code or outcome changes beyond what the FINISH_SEAL test names"
    status: partial
    reason: >-
      tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration was PASSED in the
      65-03 baseline (65-WREG-BASELINE.txt:2741) and is FAILED at HEAD d225e6f780. It byte-pins
      tests/test_run_service_crash_matrix.py, which the ruled R65-01 edit (C65-M edc3132a4c) changed. The node is
      outside the 35 nodes R65-01 named. It was put to the developer per test: R65-E1 ruled "Gap plan: admit R65-01
      (Recommended)", and R65-E2 ruled that the gap plan runs as Phase 65.1 with an appended seam. The exception is
      ruled and disclosed. It is not closed.
    artifacts:
      - path: "tests/test_ems_v2_output_regen.py"
        issue: "byte pin rejects the R65-01 crash-matrix bytes: '420671 B sha256 3b472071a99952a5 is not 419580 B sha256 78cc8cd01e1a7c9b' (tests\\test_ems_v2_output_regen.py:1435)"
    missing:
      - "Phase 65.1 (R65-E1, R65-E2): before its first plan, append `## Seam -- Phase 65.1` to .planning/v6.6-DISPATCH-RULE.md (existing line widened by R65-E3). Then edit tests/test_ems_v2_output_regen.py only, so the pin admits the R65-01 crash-matrix bytes, with a load-bearing leg. No Phase 64 record is edited."
    routing: "Phase 65.1, per R65-E1 + R65-E2 (65-RULINGS-EXECUTE.md)"
  - truth: "SC3 / DDEBT-01: FINISH_SEAL refuses (exit 34) an applicability set that does not bind -- refusal, never an exception"
    status: partial
    reason: >-
      CR65-W1 (65-REVIEW.md). `_applicability_bound` is documented "Never raises", but a record key whose `__lt__`
      raises a non-TypeError, or a citation whose `__eq__` raises, propagates out of the new FINISH_SEAL stop
      (run_service_entry.py:1438-1447) and out of run(), instead of returning the SVC_APPLICABILITY_NOT_BOUND
      envelope. Nothing is written, so it fails closed. It is reachable only through in-process run(), and main is
      unaffected. The verifier did not re-measure it; the evidence is the review's in-memory probe.
    artifacts:
      - path: "src/hayes_verify/run_service_entry.py"
        issue: "comparisons at the citation/control_ids checks are not exception-total; only TypeError around sorted() is caught"
    missing:
      - "Phase 65.1 (R65-E3): make the predicate total (refusal, not exception), with a FINISH_SEAL test that uses a raising key or value and asserts exit 34 and an unchanged store"
    routing: "Phase 65.1, per R65-E3 (seam existing line widened to run_service_entry.py and test_run_service_applicability_pin.py)"
  - truth: "DDEBT-02 load-bearing coverage: each exact-type clause of `_applicability_bound` is shown to matter"
    status: partial
    reason: >-
      CR65-W2 (65-REVIEW.md). test_the_exact_type_check_is_load_bearing loosens all five exact-type clauses at once.
      Three clauses (top-level records type, citations list type, citations[0] type) are each the sole guard against
      a plant no test drives. The DDEBT-02 text itself is met (a named test drives a dict subclass with an
      overridden .get through run() and is refused). This is a strength gap, ruled into 65.1.
    artifacts:
      - path: "tests/test_run_service_applicability_pin.py"
        issue: "EXACTLEG disarms all five clauses together; there are no per-clause legs with driven plants"
    missing:
      - "Phase 65.1 (R65-E3): per-clause load-bearing legs, each with a driven plant"
    routing: "Phase 65.1, per R65-E3"
human_verification:
  - test: "Confirm the OQ4 reading of SC1 / DGOV-01's 'all 14 requirements'"
    expected: >-
      The developer confirms (or rejects) that 'records the v6.6 seam for all 14 requirements' is satisfied by the
      Phase 65 seam plus the never-edited set, with DRED-01, DPIN-01/02, DOUT-01, DFETCH-01, DE2E-01, DSYN-01,
      DPKG-01, DGATE-01 and DREG-01's end half recorded as 'seam to be appended by ruling' (D65-07).
    why_human: "The reading is an agent pick (OQ4, 65-PLAN-RULINGS.md 'Not asked'; v6.6-DISPATCH-RULE.md 'Agent reading, not a ruling' (b)), not a developer ruling. No test can settle what the roadmap wording intended."
---

# Phase 65: Governance, Baseline & Carried Debt -- Verification Report

**Phase Goal:** `.planning/v6.6-DISPATCH-RULE.md` records the v6.6 seam for all 14 requirements, and a committed
check holds every v6.6 plan to it. The full governed six-shard suite runs as the DREG-01 baseline before the first
source edit. The carried debt is then closed first: FINISH_SEAL refuses an unbound applicability set, a dict
subclass with an overridden `.get` cannot pass the binding check through `run()` (CR641-W1), and the 64.1 binding
clause gets a clause-specific load-bearing leg (CR641-W2).
**Verified:** 2026-11-26, at HEAD `d225e6f780`
**Status:** gaps_found. Every gap is ruled and routed to gap Phase 65.1 (R65-E1, R65-E2, R65-E3). Phase 65.1 is not
yet in ROADMAP.md, so none of them is a deferred item.
**Re-verification:** No. This is the initial verification.

## Goal Achievement

### Success Criteria

| # | Criterion | Status | Evidence |
|---|-----------|--------|----------|
| SC1 | Rule states the seam per requirement and the never-edited set. A committed check asserts the permitted-paths section and in-seam paths, with a self-test whose negative controls refuse an out-of-seam path. | NEEDS HUMAN (mechanically met; OQ4 reading unconfirmed) | `v6.6-DISPATCH-RULE.md` § Seam per requirement lists all 14 ids. Phase 65's five ids carry named paths. The other nine, plus DREG-01's end half, carry "seam to be appended by ruling". § The v6.6 rule lists the never-edited set: 45 pinned files, `docs/demo1a/**`, `docs/demo1b/**`, `schemas/demo1a_*`, `schemas/demo1b_*`, `.gitignore`, the v4.1 consumption record and audit markers, and CLAUDE.md (sha256 0555b210...). The check `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` printed 5 `PLAN ... OK` lines, `PLANS 5`, `PROBLEMS 0`, exit 0. `--self-test` printed `CASE out-of-seam D.seam ok`, `CASE out-of-seam D.new ok`, `CASE crash matrix in a Phase 66 plan -> D.seam ok`, `COVERAGE OK`, `SELF-TEST 56/56`, exit 0. Every Phase 65 plan has the heading `## Permitted paths (v6.6 dispatch rule)` (65-01:157, 65-02:78, 65-03:84, 65-04:109, 65-05:66). Since its first commit e9b763ae88 the rule has only been appended to: +11/-0 lines, the rename amendment. The remaining question is whether "all 14 requirements" is met by the Phase 65 seam plus the never-edited set. That reading is agent pick OQ4, not a ruling. |
| SC2 | DREG-01 baseline committed as a written record before the first v6.6 source-edit commit, as `git log` order shows | VERIFIED | Commit order is rule e9b763ae88 (13:08), then pre-register 389f0992e1 / 29920e2f7f (13:26/13:27), then baseline eeb7e6e813 (17:05, 65-WREG-BASELINE.txt + 65-WREG-RESULT.md + 65-RUN-RECORD.md), then the first source commit 375367d930 (17:14, tests/). Ancestry checked with `git rev-list <child> \| grep -cx <parent>`: rule<prereg `1`, prereg<baseline `1`, baseline<firstsrc `1`, firstsrc<baseline `0`. `git log --reverse fdd84a4be9..HEAD -- . ':!.planning'` gives first commit `375367d930`. All checked commits are ancestors of HEAD (`1` each). 65-WREG-RESULT.md: six shards, Kernel-Power `READ events 0` for each shard, `COUNTS ... NAMED=8 PRIOR=15 ... BASELINED=9372`, `Classifier finding lines: none`, `FINDINGS 0`. The baseline holds exactly 15 `^FAILED` lines, all PRIOR. |
| SC3 | A named test shows FINISH_SEAL refusing a non-2.0.3 citation set, and an in-memory load-bearing leg shows the clause matters. No existing refusal code or outcome changes beyond what that test names. | PARTIAL (gaps G1, G2) | The refusal and the leg exist and pass. `run_service_entry.py:1438-1447` returns `_envelope(reason_code=terminal.SVC_APPLICABILITY_NOT_BOUND)` before either arm. Named tests `test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms` (asserts exit 34, an unchanged store snapshot, neither arm consulted, then a finish with the bound set), `test_the_finish_seal_applicability_stop_is_load_bearing` (counting stand-in, exactly 1 call, restored leg refuses again) and `test_the_finish_seal_stop_precedes_both_arms` (AST) all PASSED. `pytest tests/test_run_service_applicability_pin.py` gave `24 passed in 4.60s`. No new refusal code: the stop reuses the existing SVC_APPLICABILITY_NOT_BOUND. The 35 R65-01 nodes (65-CRASH-MATRIX-35.txt) pass at HEAD: `35 passed in 35.68s`. **Exception (G1):** `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` was PASSED in the baseline and is FAILED at HEAD. Re-run gave `1 failed`, with `'tests/test_run_service_crash_matrix.py: 420671 B sha256 3b472071a99952a5 is not 419580 B sha256 78cc8cd01e1a7c9b'` at tests\test_ems_v2_output_regen.py:1435. It is ruled by R65-E1/R65-E2 and closes in 65.1. **G2:** under CR65-W1, a raising key or citation makes the stop raise instead of refusing (review-measured). This is ruled into 65.1 by R65-E3. |
| SC4 | A named test drives a dict subclass with overridden `.get` through `run()` and asserts the binding check refuses it (CR641-W1) | VERIFIED | `test_a_dict_subclass_with_an_overridden_get_is_refused_through_run` PASSED. It asserts `type(records[first]) is _LyingRecord`, that `.get` lies while `dict.get` does not, `reason_code == "SVC_APPLICABILITY_NOT_BOUND"`, exit 34, and an empty store. The predicate is exact-type (`run_service_entry.py:580` `type(applicability_records) is not dict`, `:590` `type(record) is not dict`, `:592` `dict.get(record, ...)`, `:594-596` exact list and dict types). `test_the_exact_type_check_is_load_bearing` (loosened copy reaches SEALED) and `test_applicability_bound_uses_no_isinstance_on_its_inputs` PASSED. The launcher agreement node `tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original` gave `1 passed in 0.26s`. The per-clause strength gap CR65-W2 is G3 (65.1). |
| SC5 | The 64.1 binding-clause leg disarms only that clause, asserts the call count, and carries the assertions CR641-W2 found missing. Any changed existing test is named by a plan or put to the developer per test. | VERIFIED (the per-test clause is met through R65-E1; the red itself is open as G1) | `test_the_verify_applicability_binding_check_is_load_bearing` (pin:420-473) PASSED. It disarms only the clause, through `_verified_rebuild_with_clause_stood_in` (pin:379-401): an exec'd copy of `_verified_rebuild` with only `_applicability_bound` rebound, and the module global untouched. The same test runs a RESUME under the disarm that still seals BLOCKED NOT_BOUND, so the disarm does not leak. It asserts `len(calls) == 1` both inside and after the disarm (:458, :461), and adds the assertions CR641-W2 named: `rebuilt == [1]` (:466) and `state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()` (:467). It also asserts the positional arguments (:462-465) and armed legs before and after (:439-440, :472-473). Clause location is pinned by `test_the_verify_binding_clause_sits_only_in_verified_rebuild` (PASSED). The one changed node outside the 35 was put to the developer per test (R65-E1), which meets the literal SC5 clause. It is still red and is closed in 65.1 (G1). |

**Score:** 3/5 VERIFIED (SC2, SC4, SC5). SC3 is PARTIAL. SC1 NEEDS HUMAN.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| DGOV-01 | 65-01 | NEEDS HUMAN | The same evidence as SC1. Rule, check, self-test (56/56, out-of-seam refusals) and `PLANS 5`/`PROBLEMS 0` are verified. The "rule that an existing file is edited only when the plan that edits it lists it" is in § The v6.6 rule. The "all 14" reading is OQ4, an agent pick. |
| DREG-01 (baseline half) | 65-02, 65-03, 65-04 | VERIFIED (Phase 65 half) | The same evidence as SC2. The baseline is FINDINGS 0, with six shards and Kernel-Power reads of 0 per shard. Targeted run at phase end, per the 65-05 SUMMARY: `5 failed, 1744 passed` = 4 PRIOR + the R65-E1 node. Every change against the baseline is named (the 35 R65-01 nodes) or ruled per test (R65-E1). The end-of-milestone half belongs to Phase 69 (REQUIREMENTS.md:139 maps DREG-01 to Phase 69). |
| DDEBT-01 | 65-04 | PARTIAL | The same evidence as SC3. The refusal, the named test and the in-memory leg are verified. "Neither an existing refusal code nor an existing outcome changes beyond what this test names" holds only with the ruled, disclosed R65-E1 exception (G1). CR65-W1 (G2) is open. Both are routed to 65.1. |
| DDEBT-02 | 65-05 | VERIFIED | The same evidence as SC4. The strength item CR65-W2 is carried as G3 (65.1, R65-E3). It does not contradict the requirement text. |
| DDEBT-03 | 65-05 | VERIFIED | The same evidence as SC5. |

Orphaned requirements: none. REQUIREMENTS.md traceability maps DGOV-01 and DDEBT-01..03 to Phase 65, and every plan
claims one of them. DREG-01 maps to Phase 69, and Phase 65 carries its baseline half by roadmap design.

### Seam Check

`git diff --name-only fdd84a4be90902d9365e6bfad4857f6ca974ddb8 HEAD -- . ':!.planning'` printed exactly:

```
src/hayes_verify/run_service_entry.py
tests/test_run_service_applicability_pin.py
tests/test_run_service_crash_matrix.py
```

These are the three paths on the `## Seam -- Phase 65` existing line. CLAUDE.md is not in the committed diff. The
working-copy CLAUDE.md first 8091 bytes hash to `0555b210...3d7ee2`, matching R65-03. The crash-matrix diff is
confined to rows 46/47 (`R65_01_BOUND_FINISH_ROWS`) and to the `finish_blocked` set-up for rows 101/102, as R65-01
ruled.

### Behavioral Spot-Checks

All Python runs used `./.venv/Scripts/python.exe`. Before each pytest run, the venv-python process count printed `0`.

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Dispatch check | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` | `PLANS 5` / `PROBLEMS 0`, exit 0 | PASS |
| Check self-test | `... v6.6-DISPATCH-CHECK.py.txt --self-test` | `SELF-TEST 56/56`, `COVERAGE OK`, exit 0 | PASS |
| Applicability pin file | `pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py` | `24 passed in 4.60s` | PASS |
| Launcher agreement | `pytest ... tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original` | `1 passed in 0.26s` | PASS |
| The 35 R65-01 nodes | `pytest ... <35 node ids from 65-CRASH-MATRIX-35.txt>` | `35 passed in 35.68s` | PASS |
| Lint gate after rename | `pytest ... tests/test_lint_line_length_regression.py` | `8 passed in 2.68s` | PASS |
| R65-E1 node | `pytest ... tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` | `1 failed in 16.34s`; `420671 B sha256 3b472071a99952a5 is not 419580 B sha256 78cc8cd01e1a7c9b` | FAIL (ruled, G1) |

The full suite was not run, as instructed. The baseline evidence is the committed 65-03 record.

### Anti-Patterns

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| src/hayes_verify/run_service_entry.py | 577 (docstring), 594-602 | "Never raises" is not true for adversarial in-process keys and values (CR65-W1) | Warning | Fails closed (nothing written), but the stop raises instead of returning exit 34. G2, routed to 65.1. |
| tests/test_run_service_applicability_pin.py | EXACTLEG | five clauses loosened together (CR65-W2) | Warning | Three clauses are not individually proven load-bearing. G3, routed to 65.1. |

There are no TBD/FIXME/XXX/TODO/HACK markers in the lines this phase added to the three seam files.

### Carried, Not Gaps

- CR65-IN-01..05 (65-REVIEW.md) are carried and recorded only, per R65-E3. They include the OQ6 `str`-subclass
  residual, which the review measured as reachable.
- 15 PRIOR reds (F641) are Phase 66's work (DRED-01). They are unchanged in the baseline.
- The orchestrator instruction in the 65-05 SUMMARY treats `COMPARE_DIFFERS`, with the R65-E1 node as the sole
  CHANGED node, as COMPARE_OK met. This is recorded as an orchestrator instruction, not a ruling. The verifier does
  not treat it as a pass of SC3. It is G1.

### Human Verification Required

#### 1. OQ4 reading of SC1 / DGOV-01

**Test:** Decide whether "records the v6.6 seam for all 14 requirements" is met by the Phase 65 seam plus the
never-edited set, with Phases 66-69 seams "to be appended by ruling" (D65-07).
**Expected:** The developer confirms or rejects the reading.
**Why human:** OQ4 is an agent pick, not a ruling (65-PLAN-RULINGS.md § Not asked; v6.6-DISPATCH-RULE.md § Agent
reading (b)).

### Gaps Summary

The goal's mechanics are delivered and independently re-measured: the rule, the base-relative check with negative
controls, the baseline committed in the ruled order with FINDINGS 0, the FINISH_SEAL stop, the exact-type
predicate, and the clause-specific 64.1 leg. The phase is not clean, for one root cause and one review follow-up:

- **G1 (root cause: the R65-01 crash-matrix edit against a byte pin).** One existing test outside the 35 named nodes
  changed from PASSED to FAILED. It is ruled (R65-E1) and routed to gap Phase 65.1 (R65-E2). The gap plan edits
  `tests/test_ems_v2_output_regen.py` only, after the 65.1 seam is appended.
- **G2 and G3 (CR65-W1, CR65-W2).** The predicate is not exception-total at the new stop, and the exact-type
  clauses are not covered by per-clause load-bearing legs. Both are ruled into Phase 65.1 by R65-E3, with the seam's
  existing line widened to `run_service_entry.py` and `test_run_service_applicability_pin.py`.

SC1 meets its mechanical checks. Whether it is met as written depends on the developer confirming the OQ4 reading.

---

_Verified: 2026-11-26_
_Verifier: Claude (gsd-verifier)_
