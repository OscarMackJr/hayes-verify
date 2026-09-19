---
phase: 22-ems-classification-applicability-resolution
plan: 05
subsystem: applicability-resolution
tags: [gap-closure, cr-03, cr-04, cr-05, d22-06, d22-07, d22-08, load-bearing, tdd]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-01..22-04's resolver, sweep, uncited check, D22-08 synthetic fixture helpers and the observed-codes gate; 22-REVIEW.md's CR-03, CR-04 and CR-05"
provides:
  - "EMS_CONTROL_ENTRY_MALFORMED and EMS_CONTROL_ENTRY_AMBIGUOUS at RESOLUTION_CODES indices 6 and 7 (fifteen codes)"
  - "A requested-id precondition: resolve_control_applicability raises ApplicabilityPreconditionError for a control_id that is not a non-empty string, before any git read"
  - "Per-element sweep resolution (_resolve_entry): no record is ever built from a second id lookup"
  - "A sweep that is never empty: one uncited source-refused record, or one cited population record"
  - "Ten new tests (39 items) including four load-bearing legs, each observed failing against an input-ignoring stub and against its neutralised check"
affects: [22-06, 22-07, 22-08, 22-09, 23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 11000
  tasks: 2
  commits: 2
  plan_head_before: 16c9a3431e4e6b2c00dbd8cd490b9e109cdd9d6e

tech-stack:
  added: []
  patterns:
    - "The precedence walk split into a document half and an entry half; the single-control path composes them around absence, the sweep applies them to the element in hand"
    - "One record builder (_entry_resolution_record) shared by both entry points, so a found entry's single-control record and its sweep record come from the same code"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-05-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "The six design decisions of 22-05-PLAN.md were implemented as written; none was re-decided"
  - "Passthrough is withheld under the malformed and ambiguous codes only (design decision 3), keyed on the code; IN-03 is not touched"

patterns-established:
  - "A sweep refusal that is not about any one element is still exactly one cited record, never an empty result"

requirements-completed: [APPLIC-01, APPLIC-02, APPLIC-03]

duration: 53min
completed: 2026-09-18
---

# Phase 22 Plan 05: CR-03, CR-04 and CR-05 Gap Closure Summary

**Duplicate ids now refuse `EMS_CONTROL_ENTRY_AMBIGUOUS`, malformed elements refuse
`EMS_CONTROL_ENTRY_MALFORMED` in place, and a malformed requested id raises. The sweep never returns
`()`: a source refused before admission gives one uncited record, and a read source with no population
gives one cited population record.**

## Performance

- **Duration:** about 53 min (from 20:07 to 21:00 local, 2026-09-18). About 22.5 min of that was the backgrounded DEMO-0 regression and about 11 min the backgrounded glob.
- **Tasks:** 2 of 2
- **Files modified:** 3, plus this SUMMARY

## Commits

| Task | Commit | Files (exactly, per `git show --name-status --format= HEAD`) |
|------|--------|---------------|
| 1 | `d76f3f8067` feat(22-05): refuse ambiguous and malformed control entries and never return an empty sweep | `M src/hayes_verify/demo1a_applicability_resolution.py`, `M tests/test_demo1a_applicability_resolution.py` |
| 2 | `a6cd2a930d` test(22-05): load-bearing legs for the malformed, ambiguous, requested-id and population refusals | `M .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`, `M tests/test_demo1a_applicability_resolution.py` |

`git rev-list --count 16c9a3431e..HEAD` read `2` before this SUMMARY's own commit.

## Pre-registered figures against measured figures

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| Task 1 RED over the 35 new items | 35 failed | `35 failed, 95 deselected in 28.17s` |
| Applicability file after Task 1 | 130 | `130 passed in 103.00s (0:01:43)` |
| Applicability + governance after Task 2 | 140 (134 + 6) | `140 passed in 107.92s (0:01:47)` |
| `tests/test_demo1a_*.py` glob | at least 807, 22 files | `807 passed in 672.98s (0:11:12)`, 22 files |
| DEMO-0 regression | 1133 | `1133 passed in 1352.64s (0:22:32)` (31 `test_demo0_*.py` files + `test_portfolio_enforced_claim_gate.py`) |
| Task 2 plugin runs | 8 runs, 8 × `1 failed` | 8 runs, 8 × `1 failed` |
| Code-index tuple | `(15, 15, 5, 6, 7, 8, True, True)` | `(15, 15, 5, 6, 7, 8, True, True)`, `EXIT=0` |
| Porcelain after each commit | 265 | 265 after Task 1, 265 after Task 2 |
| `../ems` porcelain | 116 | 116 (start), 116 (Task 1), 116 (Task 2) |

No figure differed from its pre-registration. Override 13 did not trigger.

## RED evidence per finding

The full record is in `22-RED-OBSERVATIONS.md` § `22-05 Task 1` and § `22-05 Task 2`. RED ran
against the committed module at `16c9a3431e`, before any production edit. The command was
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_applicability_resolution.py -k "<the six new test names>"`,
and its summary line was `35 failed, 95 deselected in 28.17s`.

- **CR-03** (`[a_then_b]`, the orchestrator's reproduction): `E           AssertionError: RESOLVED_NOT_APPLICABLE` / `E           assert 'NOT_APPLICABLE' == 'APPLICABILITY_UNRESOLVED'`. `a_then_c` and `three_copies` failed the same way. `b_then_a` and `non_adjacent` gave the wrong *reason* only: every duplicated record was the first entry's fail-closed `EMS_NOT_APPLICABLE_RULE_ABSENT`. Those two failed on `AttributeError: ... no attribute 'EMS_CONTROL_ENTRY_AMBIGUOUS'`.
- **CR-04** (the orchestrator's four elements): `E           AssertionError: (0, 'RESOLVED_NOT_APPLICABLE')`, on the assertion that follows the one confirming `control_id` is `None`. Each of the seven requested ids reported what the committed module returned instead of raising. For example: `Failed: requested None resolved to RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE instead of raising`. `1`, `True` and `1.0` did the same, and `""`, `['x']` and `{}` refused `EMS_CONTROL_ENTRY_ABSENT`.
- **CR-05** (all 20 admitted shapes and the refused source): `E       AssertionError: ()` / `E       assert 0 == 1`.

## The orchestrator's reproductions, re-run after the fix

`./.venv/Scripts/python.exe <scratchpad>/repro.py <case>`:

```
=== duplicate
SYN-1 EMS_CONTROL_ENTRY_AMBIGUOUS APPLICABILITY_UNRESOLVED
SYN-1 EMS_CONTROL_ENTRY_AMBIGUOUS APPLICABILITY_UNRESOLVED
single: EMS_CONTROL_ENTRY_AMBIGUOUS
=== nondict_entries
None EMS_CONTROL_ENTRY_MALFORMED APPLICABILITY_UNRESOLVED
None EMS_CONTROL_ENTRY_MALFORMED APPLICABILITY_UNRESOLVED
None EMS_CONTROL_ENTRY_MALFORMED APPLICABILITY_UNRESOLVED
None EMS_CONTROL_ENTRY_MALFORMED APPLICABILITY_UNRESOLVED
uncited: ()
hayes_verify.demo1a_applicability_resolution.ApplicabilityPreconditionError: control_id None is not a non-empty string
=== empty_sweep (each sweep one record; citations elided here, one each in the raw output)
unparseable ... 'code': 'EMS_SOURCE_DOCUMENT_UNREADABLE' ... uncited= () single_code= EMS_SOURCE_DOCUMENT_UNREADABLE single_cites= 1
controls_empty ... 'code': 'EMS_CONTROL_ENTRY_ABSENT' ... uncited= () single_code= EMS_CONTROL_ENTRY_ABSENT single_cites= 1
controls_not_list ... 'code': 'EMS_CONTROL_ENTRY_ABSENT' ... uncited= () single_code= EMS_CONTROL_ENTRY_ABSENT single_cites= 1
bad_semantics_and_no_controls ... 'code': 'EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED' ... uncited= () single_code= EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED single_cites= 1
```

None of these inputs produces a `RESOLVED_*` record, and every sweep is non-empty. Every
empty-sweep record carries `control_id` `None` and one citation naming its commit,
`registry/archive_assessment_applicability_authority.json` and a blob. For example, `unparseable`
cites blob `f2602dc9c00d1f05055705120cc07f3c64e91853`. The `nondict_entries` script exits 1. That
is expected: its last line calls `resolve_control_applicability(None, ...)`, which now raises. The
traceback is the CR-04 precondition working, and nothing else failed.

## The six deliberate changes to previously green tests (each is the fix)

1. `test_the_uncited_check_does_not_report_a_source_that_was_never_read` pinned `resolve_every_control(...) == ()`, which was CR-05's ambiguity. It now asserts one record: `(EMS_SOURCE_REFUSED_AS_AUTHORITY, None, [])`, which `uncited_resolutions` does not report. The docstring's "no population to enumerate" sentence was corrected in the same edit.
2. `test_the_authority_distribution_witness_is_load_bearing` used to neutralise `_matching_control_entry`, which the sweep no longer calls. It is re-targeted to `_resolve_entry`, still with `raising=True`, using a wrapper that resolves `document["controls"][0]` in place of every element. Every existing assertion is kept (T-22-54). The committed hunk shows `monkeypatch.setattr(r, "_resolve_entry", _first_entry, raising=True)`, and the leg passed in every verify run.
3. `test_every_refusal_member_carries_a_terminal_unresolved_applicability`: `(11, 2)` became `(13, 2)`. T-22-16's "eleven-and-two" in 22-02-PLAN.md is not edited. 22-05's T-22-53 supersedes it.
4. `test_the_expanded_tuple_still_reaches_both_resolving_branches`: `13` became `15`.
5. `test_every_declared_capability_control_names_a_gate_that_exists`: the control-name tuple gained `resolve_every_control`, and `CAPABILITY_CONTROL_GATES` binds it to `test_a_sweep_with_no_enumerable_population_returns_one_cited_refusal`.
6. `_sweep_every_resolution_scenario` gained `control_entry_ambiguous` (a single call over a document holding the synthetic control twice) and `control_entry_malformed` (the first sweep record over `controls: ["garbage"]`). As a result, `test_every_declared_resolution_code_is_observed_by_a_named_leg` observes both new codes.

## D22-07 and D22-08

Both are unchanged and still green in every run above, and neither was re-opened.
`test_a_synthetic_rule_reaches_not_applicable`, `test_a_synthetic_rule_reaches_applicable` and
`test_the_phase_closes_with_both_resolving_branches_still_reachable` still pass through both entry
points (D22-08). `test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable`
and `test_the_eighty_resolutions_carry_the_measured_authority_distribution` still hold for the 80
real controls (D22-07).

## Lint and guards

- `./.venv/Scripts/python.exe -m ruff check` on both edited `.py` files printed `All checks passed!` after each task.
- `tests/test_lint_line_length_regression.py` printed `1 failed, 7 passed in 1.35s` after Task 1 and `1 failed, 7 passed in 1.31s` after Task 2. In both runs `arrived:` names only `src/hayes_verify/demo1a_reconciliation.py` and `left: []`, which is the carried baseline.
- `git diff --quiet -- pyproject.toml schemas/ src/hayes_verify/demo1a_git_reader.py src/hayes_verify/demo0_source_classifier.py` printed `EXIT=0`.
- `git diff --quiet` over `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`, `22-CONTEXT.md`, `22-REVIEW.md`, `21-DECISION-RECORD.md` and `02-06-SUMMARY.md` printed `EXIT=0`.
- RED file: `git show --format= --numstat HEAD` read `143	0`, so 0 lines were deleted. The file has 12 `## 22-` sections and `CR 0`.
- Override 7: none of the five discovery tokens appears in the module (grep count `0`).

## Deviations from Plan

### Auto-fixed Issues

None. No bug, missing check or blocker outside the plan was found.

### Implementation choices the plan left open, disclosed

1. **Sharing-leg stub shape.** The plan says the stub `resolve_every_control` returns "a constant one-record tuple for three of the legs". For the sharing leg, the real answer to its `[A, B]` input is two records. That leg's stub therefore returns a constant *two*-record tuple, so the stub passes the real half and fails only the neutralised half, which is the plan's stated intent. It still failed (`1 failed`).
2. **Names the plan did not fix.** The plan asked for one shared record helper without naming it; it is `_entry_resolution_record`. Design decision 3's code set is the constant `_UNATTRIBUTABLE_ENTRY_CODES`. Neither name contains an override-7 token.
3. **An extra guard.** `_matching_control_entry` checks `isinstance(candidate, dict)` before calling `_control_entry_well_formed`. This keeps it from raising if the predicate is neutralised. It changes no behaviour of the unneutralised module.
4. **`ApplicabilityPreconditionError` docstring** now names the requested `control_id` among the caller arguments. This follows from design decision 6.
5. **The nineteen-kind document.** Section B says every mapping kind is built from `_synthetic_control`. Following that, the null-id kind is the resolving synthetic control with `control_id: None`, not a bare `{"control_id": null}`. The empty-mapping kind stays a bare `{}`, because it has no id slot to build around.
6. **Line-wrapped RED command.** The `-k` expression quoted in the RED section is wrapped for width, and the section says so. It was one line when run.
7. **Commit ledger.** No `gsd-plan-head-before` ledger file was written. `commits: 2` was measured directly with `git rev-list --count 16c9a3431e..HEAD`, and `plan_head_before` records that base.

### Observed, not fixed (outside this plan's scope)

- **Single/sweep equality under a semantics refusal.** When a document's semantics blocks are unrecognised, the walk stops at the semantics code before the malformed or ambiguous check. The passthrough fields then follow the pre-existing rule, which is IN-03's territory and was left untouched. In that case a duplicated id's sweep records carry each element's own `unresolved_reason` and `required_non_repository_authority`, while the single call carries the first match's. The must-have "single record equals every sweep record carrying that id" therefore holds whenever semantics are recognised, and every test here exercises that case. With unrecognised semantics and duplicated ids that declare *different* passthrough values, the passthrough can differ. Code and applicability never differ. This is recorded for IN-03, not closed.

## Still open, not claimed closed

- **IN-02** (duplicate JSON keys last-wins, `NaN` accepted), **IN-03** (passthrough under a semantics refusal), **IN-04** (`_with` shadowing `copy`), **IN-05** (three blank lines before the 22-04 RED section) and **IN-06** (the governance reach check declares only four plans) are still open. No task here edited their code. This plan's RED append used one blank-line separator and did not touch the IN-05 gap.
- CR-01, CR-02, WR-01 and WR-07 belong to 22-06. WR-03, WR-04 and WR-05 belong to 22-07. WR-02 and WR-06 belong to 22-08. IN-01 belongs to 22-09.

## Known Stubs

None.

## Threat Flags

None. No new network endpoint, auth path, file access pattern or schema. The only new input
handling hardens how the existing registry document and caller argument are read.

## Self-Check: PASSED

- FOUND: `src/hayes_verify/demo1a_applicability_resolution.py`, `tests/test_demo1a_applicability_resolution.py`, `.planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`
- FOUND commits: `d76f3f8067`, `a6cd2a930d`
