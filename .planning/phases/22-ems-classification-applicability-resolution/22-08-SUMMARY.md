---
phase: 22-ems-classification-applicability-resolution
plan: 08
subsystem: applicability-resolution
tags: [gap-closure, wr-02, wr-06, d22-06, d22-07, d22-08, load-bearing, tdd]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-07's module and test file: uncited_resolutions, _rule_kind_recognised, _not_applicable_authority_present, _is_exactly_true, _load_bearing_pair with its keyword-only replacement; 22-REVIEW.md's WR-02 and WR-06"
provides:
  - "_citation_well_formed and _CITATION_KEYS: uncited_resolutions reports a read record unless every citation is exactly {ems_commit, path, blob}, 40-lowercase-hex commit and blob, and path == EMS_APPLICABILITY_AUTHORITY_PATH"
  - "Three behaviour-preserving predicates factored out of inline checks: _document_readable, _control_entry_present, _not_applicable_rule_present"
  - "CAPABILITY_CONTROL_GATES binds uncited_resolutions to test_a_citation_that_is_not_the_authority_shape_is_reported_uncited"
  - "Six rewritten load-bearing legs (names kept), a text-taking pin extraction, a WR-02 leg, and a structural guard against uninstalled stand-ins"
  - "The T-22-06 correction recorded as 22-08-PLAN.md's T-22-78 row and a RED paragraph; 22-01-PLAN.md untouched"
affects: [22-09, 23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 9700
  tasks: 2
  commits: 2
  plan_head_before: 6384db26781e295fbce264b67e5be33d6d124f90

tech-stack:
  added: []
  patterns:
    - "A load-bearing leg installs its neutralised check into the module (monkeypatch.setattr or _load_bearing_pair) and observes the module's own output change; a nested function it never installs fails the stand-in guard"
    - "A test helper that reads a committed record takes the record text as an argument, so a leg can feed it a perturbed in-memory copy"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-08-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "The five design decisions of 22-08-PLAN.md were implemented as written. None was re-decided."
  - "The citation check is direct, with no demo1a_contracts import in the module. The agreement test proves it is at least as strict as $defs.applicability_rule_citation."
  - "The stand-in guard flagged 22-05's _request_none, a call helper and not a stand-in. Its two requests were inlined, unchanged, instead of adding a guard exemption (deviation 1)."

patterns-established:
  - "_INSTALLING_CALLS is the only place a new installing helper may be admitted, and it needs a planted case of its own"

requirements-completed: [APPLIC-02, APPLIC-03]

duration: 51min
completed: 2026-09-18
---

# Phase 22 Plan 08: WR-02 and WR-06 Gap Closure Summary

**What changed.** The D22-06 citation gate used to count a read record's citations without reading
them. `uncited_resolutions` now inspects every citation and pins the path to the authority. A record
passes only when each citation is exactly `ems_commit`, `path` and `blob`, the commit and blob are
40-lowercase-hex, and the path is `EMS_APPLICABILITY_AUTHORITY_PATH`. The review's four
reproductions are reported uncited: `[{}]`, `[None]`, `["x"]` and a catalog-path citation. So are
the planner's eleven further lists.

Six legs used to claim to be load-bearing while computing their wrong answer in test-only code.
Each now neutralises the module's own check, or feeds a perturbed record text through the real
extraction. Each is observed failing both under an input-ignoring stub and under its neutralised
check. A structural guard stops the nested-stand-in shape coming back.

## Performance

- **Duration:** about 51 min, including a 23.2-min DEMO-0 regression and an 11.8-min glob
- **Started:** 2026-09-19T03:03:59Z (UTC; 2026-09-18 local, the date the RED records carry)
- **Completed:** 2026-09-19T03:55Z (UTC)
- **Tasks:** 2
- **Files modified:** 3 (plus this SUMMARY)

## Task Commits

| Task | Commit | Files (`git show --name-status --format= HEAD`) |
|------|--------|--------------------------------------------------|
| 1 -- WR-02 in the gate, three predicates, WR-02 tests | `b840f04eb0` | `M src/hayes_verify/demo1a_applicability_resolution.py`, `M tests/test_demo1a_applicability_resolution.py` |
| 2 -- six legs rewritten, the guard, the RED records | `a9a2916c33` | `M .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`, `M tests/test_demo1a_applicability_resolution.py` |

`commits: 2` is measured as `git rev-list --count 6384db2678..HEAD` before this SUMMARY's own
commit.

## RED, against the pre-registered figures

| Pre-registered | Measured | Source |
|----------------|----------|--------|
| WR-06: six old legs under input-ignoring stubs, each `1 passed` | six runs, each `1 passed, 184 deselected` (0.16s-0.26s), each `EXIT=0` | `22-RED-OBSERVATIONS.md` § 22-08 Task 1 |
| WR-02: `16 failed` | `16 failed, 185 deselected in 5.22s` | same |
| Task 2: fourteen runs, each `1 failed` | fourteen runs, each `1 failed, 203 deselected`, each `EXIT=1`, each at the intended assertion | § 22-08 Task 2 |

Every figure matched. Each Task 1 stub was also shown to be live: under a leg it must break, each
failed (`1 failed, 184 deselected` six times). So the six passes are not a plugin that failed to
load.

**The sixth leg.** `test_a_non_bool_flag_is_not_coerced_by_truthiness_is_load_bearing` was not
named by the review. It asserted `all(bool(v) ...) is True`, a local expression true by
construction. It passed against a stub `ems_semantics_problems`. It now replaces
`_is_exactly_true` in the module with a truthiness reading and observes `[]` for both `"true"` and
`1`.

**The review's `[{}]`, accepted as cited on the committed module, verbatim:**

```
E       assert () == ({'applicabil...RULE_ABSENT'})
E         Right contains 2 more items, first extra item: {'applicability': 'NOT_APPLICABLE', 'applicability_rule_citations': [{}], 'code': 'RESOLVED_NOT_APPLICABLE'}
```

The orchestrator's pre-registered repro was `uncited_content`: `[{}]`, `[None]`, `["x"]` and a
catalog-path citation. Each is a parametrized case (`empty_mapping`, `null_element`, `bare_string`,
`catalog_path_only`), and each is now reported uncited on both read codes.

## Verification (summary lines verbatim)

| Run | Summary line |
|-----|--------------|
| Task 1 verify, applicability file (backgrounded) | `201 passed in 135.89s (0:02:15)` |
| Task 1 second verify | `(0, 1, 1, 1)` then `EXIT=0` |
| Line-length gate after Task 1 | `1 failed, 7 passed in 2.04s`; `arrived:` names only `src/hayes_verify/demo1a_reconciliation.py`, `left: []` (override 25 baseline) |
| DEMO-0 regression (`tests/test_demo0_*.py`, 31 files, + `tests/test_portfolio_enforced_claim_gate.py`), after the Task 1 commit, backgrounded | `1133 passed in 1391.65s (0:23:11)` |
| Guard legs, the pin-record test and the inlined leg | `4 passed, 200 deselected in 1.40s` |
| Task 2 verify, applicability + phase-22 governance (backgrounded) | `210 passed in 139.68s (0:02:19)` |
| Task 2 second verify (names kept, no nested stand-in) | `[] {... all six: []}` then `EXIT=0` |
| Line-length gate after Task 2 | `1 failed, 7 passed in 1.34s`; same `arrived`/`left` as the baseline |
| Plan-end glob, 22 `tests/test_demo1a_*.py` files (backgrounded) | `877 passed in 710.02s (0:11:50)` |

The applicability file collects 204 items (185 + 16 + 3), and 210 with the governance file. Both
match the orchestrator's pre-registered 201, 204 and 210. The glob is `877`, as predicted. Ruff
reported `All checks passed!` for both edited files after each task. D22-08's reachability legs
and D22-07's real sweep are inside every run above and stayed green. `uncited_resolutions` over the
real sweep is still `()`.

**Guard evidence beyond the plan.** The guard's helper was applied in memory to the test file as
committed at `6384db2678`. It reported the four WR-06 stand-ins, plus 22-05's `_request_none`.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] The stand-in guard, as specified, flagged a sound 22-05 leg**
- **Found during:** Task 2, dry-running the guard's helper on the file before the first pytest run.
- **Issue:** Design decision 5 requires every nested function in an `_is_load_bearing` leg to be
  passed to an installing call. `test_the_requested_control_id_precondition_is_load_bearing` (22-05)
  defined `_request_none`, a helper that called the real `resolve_control_applicability` twice. It
  was never a stand-in, and the plan's scope walk rightly classed the leg as sound. But the guard's
  rule cannot tell it from one, so the guard would have failed on this file.
- **Fix:** The two identical requests were inlined into the leg. The leg's name, requests,
  `monkeypatch.setattr` and assertions are unchanged, and its docstring records the inlining. I
  chose this over an exemption in the guard, or turning the helper into a lambda the guard cannot
  see: either would weaken the guard or game it.
- **Scope:** This is a change to a previously green test outside the plan's list of deliberate
  changes ("Nothing else changes"). It can be reverted by hand. Reverting it requires either an
  exemption mechanism in the guard or dropping the guard's pass on this file.
- **Files modified:** `tests/test_demo1a_applicability_resolution.py`
- **Commit:** `a9a2916c33`

**2. [Ordering] The capability-gate tuple was extended after the WR-02 RED, not before it**
- The plan's section B lists the tuple change beside the reproductions. It was made after the RED
  run, together with section A, because the module's `CAPABILITY_CONTROL_GATES` gains the entry at
  the same time. Adding it first would have made the RED `17 failed` against a pre-registered
  `16`. The committed Task 1 contains both.

**3. [Ordering] Task 2's edits were written while the DEMO-0 regression ran**
- The DEMO-0 regression ran backgrounded after the Task 1 commit. While it ran, Task 2's edits to
  `tests/test_demo1a_applicability_resolution.py` were applied, but no second pytest process was
  started. The DEMO-0 suite does not collect that file. The regression's subject, the committed
  module at `b840f04eb0`, was not changed during the run.

**4. [Floor] The guard's scanned-leg floor is 29, not an invented 30**
- The file holds exactly 29 `_is_load_bearing` legs. The non-vacuity floor was set to `>= 29`, the
  measured count.

## Threat Register Closure (this plan's rows)

- **T-22-76 (WR-02).** Closed by `::test_a_citation_that_is_not_the_authority_shape_is_reported_uncited`
  (15 cases), `::test_every_citation_the_uncited_check_accepts_validates_against_the_shipped_definition`
  and `::test_the_citation_shape_check_is_load_bearing` (stub and neutralise both `1 failed`).
  `CAPABILITY_CONTROL_GATES` is enforced by `::test_every_declared_capability_control_names_a_gate_that_exists`.
- **T-22-77 (WR-06).** Six before/after stub runs: `1 passed` before and `1 failed` after, plus
  six neutralise runs, `1 failed`. The second verify exits 0.
- **T-22-78 (T-22-06 correction).** The rewritten pin leg is observed failing under the stub and
  the neutralised extraction. `git diff --quiet` over 22-01-PLAN.md, 22-01-SUMMARY.md,
  22-CONTEXT.md, 22-REVIEW.md, 21-DECISION-RECORD.md, STATE.md, ROADMAP.md and REQUIREMENTS.md
  printed `EXIT=0`.
- **T-22-79.** Covered by the guard and its planted leg. Stated limit: the guard does not see a
  tautological local expression. The truthiness and pin legs are held by their own rewrites.
- **T-22-80 / T-22-81.** Every direct refusal leg, the real sweep, and D22-08's reachability legs
  pass in the 201/210/877 runs. DEMO-0 `1133 passed`.
- **T-22-82.** Porcelain was 265 at start and after each commit, and `diff` against the start
  snapshot showed no change. `../ems` gave `EXIT=0` and 116. The RED numstat reads `143 0`: 0
  deleted lines, 18 `## 22-` sections, `CR 0`. `git diff --quiet -- pyproject.toml schemas/` gave
  `EXIT=0`.

## Open, not claimed closed

- **Planner observation (open).** An `EMS_SOURCE_REFUSED_AS_AUTHORITY` record carrying any citation
  list, even a valid one, is never reported by `uncited_resolutions`. That is a record claiming
  provenance for a source that was never read. It is outside WR-02, and this plan leaves it
  unchanged: unread records are skipped exactly as before.
- **IN-02, IN-03, IN-04, IN-05 and IN-06 stay open as information.** IN-06 is WR-06's weakness in
  the governance file: its withheld-plan leg tests set subtraction, not the scanner. This plan's
  guard does not scan that file.
- CR-01..CR-05, WR-01, WR-03, WR-04, WR-05 and WR-07 belong to 22-05..22-07. IN-01 belongs to 22-09.

## Known Stubs

None. The "stubs" in this plan are scratch-plugin input-ignoring stubs in the session scratchpad,
never committed.

## Threat Flags

None. The module gained no import, no I/O and no new entry point. `_citation_well_formed` and the
three predicates are pure.

## Self-Check: PASSED

- FOUND: `src/hayes_verify/demo1a_applicability_resolution.py` (`_citation_well_formed`, `_CITATION_KEYS`, `_document_readable`, `_control_entry_present`, `_not_applicable_rule_present`)
- FOUND: `tests/test_demo1a_applicability_resolution.py` (`test_no_load_bearing_leg_defines_a_stand_in_it_never_installs`)
- FOUND: commits `b840f04eb0`, `a9a2916c33`
- No STATE.md, ROADMAP.md or REQUIREMENTS.md edit, and no state/roadmap/requirements helper call. That tracking is the orchestrator's.
