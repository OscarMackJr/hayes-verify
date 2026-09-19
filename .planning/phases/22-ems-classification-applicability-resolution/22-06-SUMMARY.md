---
phase: 22-ems-classification-applicability-resolution
plan: 06
subsystem: applicability-resolution
tags: [gap-closure, cr-01, cr-02, wr-01, wr-07, d22-07, d22-08, load-bearing, tdd]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-05's split precedence walk (_document_refusal / _entry_refusal), the fifteen-code tuple, _load_bearing_pair and the D22-08 synthetic fixture; 22-REVIEW.md's CR-01, CR-02, WR-01 and WR-07"
provides:
  - "RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND = HAYES_HYPOTHETICAL_NOT_APPLICABLE_AUTHORITY_V1: the one recognised authority shape, a mapping of exactly authority_kind and authority_ref"
  - "EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED at RESOLUTION_CODES index 12 (sixteen codes: fourteen refusals, two resolving)"
  - "An exact rule key set, known-only rule states and declared-field membership for a rule's when"
  - "An exact classification_vocabulary key set and a validated fields list"
  - "Seven new tests (28 items), including six load-bearing legs and a provenance guard"
affects: [22-07, 22-08, 22-09, 23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 10400
  tasks: 2
  commits: 2
  plan_head_before: 67d61b89fcf659c9bdcea6017538ae4e371f7362

tech-stack:
  added: []
  patterns:
    - "Every EMS value that carries meaning is recognised in exactly one declared shape, with an exact key set; anything else refuses by name"
    - "Each recogniser is a separate module-level predicate, so a load-bearing leg can neutralise it on its own"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-06-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "The seven design decisions of 22-06-PLAN.md were implemented as written. None was re-decided."
  - "The recognised authority shape is a Hayes-declared hypothetical. It is an orchestrator/planner decision, not a developer ruling. It exists only so D22-08's fixture can reach NOT_APPLICABLE, and it never occurs in the real pinned blob."

patterns-established:
  - "No bare value is ever authority. A future real EMS authority shape refuses as unrecognised until a developer rules on it."

requirements-completed: [APPLIC-02]

duration: 51min
completed: 2026-09-18
---

# Phase 22 Plan 06: CR-01, CR-02, WR-01 and WR-07 Gap Closure Summary

**`not_applicable_authority` is now recognised only as the Hayes-declared hypothetical mapping
`{authority_kind: HAYES_HYPOTHETICAL_NOT_APPLICABLE_AUTHORITY_V1, authority_ref: <printable token>}`.
All twenty-six enumerated non-null values refuse the new `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`.
A rule must carry exactly `rule_kind` and `when`, and may read only declared fields in known states.
`classification_vocabulary` must carry exactly its four measured keys and a well-formed `fields`
list.**

## Performance

- **Duration:** about 51 min, 21:08 to 21:59 local on 2026-09-18. About 23 min of that was the
  backgrounded DEMO-0 regression, and about 11.5 min the backgrounded glob.
- **Tasks:** 2 of 2
- **Files modified:** 3, plus this SUMMARY

## Commits

| Task | Commit | Files (exactly, per `git show --name-status --format= HEAD`) |
|------|--------|---------------|
| 1 | `e9494265aa` feat(22-06): recognise one authority shape and exact rule and vocabulary keys | `M src/hayes_verify/demo1a_applicability_resolution.py`, `M tests/test_demo1a_applicability_resolution.py` |
| 2 | `16bf57d847` test(22-06): load-bearing legs for the four new recognisers and the provenance guard | `M .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`, `M tests/test_demo1a_applicability_resolution.py` |

`git rev-list --count 67d61b89fc..HEAD` read `2` before this SUMMARY's own commit.

## Pre-registered figures against measured figures

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| Applicability file at plan start | 134 | `134 tests collected in 0.15s` |
| Task 1 RED over the new items | 21 failed | `21 failed, 134 deselected in 17.21s` |
| Applicability file after Task 1 | 155 | `155 passed in 124.27s (0:02:04)` |
| Applicability + governance after Task 2 | 168 (162 + 6) | `168 passed in 122.80s (0:02:02)` |
| `tests/test_demo1a_*.py` glob | at least 835, 22 files | `835 passed in 693.89s (0:11:33)`, 22 files |
| DEMO-0 regression | 1133 | `1133 passed in 1381.62s (0:23:01)` (31 `test_demo0_*.py` files + `test_portfolio_enforced_claim_gate.py`) |
| Code-index tuple | `(16, 16, 11, 12, 13, True, True)` | `(16, 16, 11, 12, 13, True, True)`, `EXIT=0` |
| Task 2 plugin runs | 13 runs, each `1 failed` | 13 runs, each `1 failed, 161 deselected` |
| Porcelain after each commit | 265 | 265 at start, 265 after Task 1, 265 after Task 2; no new `??` |
| `../ems` porcelain | 116 | 116 at start, 116 after Task 1, 116 after Task 2 |

Every measured figure matched its pre-registration, so override 13 did not trigger.

## RED evidence per finding

The full record is in `22-RED-OBSERVATIONS.md`, § `22-06 Task 1` and § `22-06 Task 2`. RED ran
against the committed module at `67d61b89fc`, before any production edit. Only section B's tests
and the `fields` additions were in place when it ran, and the committed module ignores both. The
command was
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_applicability_resolution.py -k "<the new items>"`.
Its summary line was `21 failed, 134 deselected in 17.21s`.

- **CR-01.** Under `[known_and_matching]`, all 26 values resolved `RESOLVED_NOT_APPLICABLE`. The
  string `"null"` was among them: `AssertionError: [('', 'RESOLVED_NOT_APPLICABLE'), (False, 'RESOLVED_NOT_APPLICABLE'), ..., ('null', 'RESOLVED_NOT_APPLICABLE'), ...]`.
  Under `[known_and_mismatching]`, all 26 resolved `RESOLVED_APPLICABLE`, including
  `(False, 'RESOLVED_APPLICABLE')`. `[unknown_fact]` gave the wrong *reason*: the module refused
  `TARGET_CLASSIFICATION_UNKNOWN`, so the item failed on the new code's absence
  (`AttributeError: ... no attribute 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED'`).
- **CR-02.** The review's `unless`/`match` rule gave
  `AssertionError: assert 'RESOLVED_NOT_APPLICABLE' == 'EMS_NOT_APPL..._UNRECOGNISED'`. The other
  six extra-key variants failed the same way.
- **WR-01.** `when_unknown_state` gave `AssertionError: RESOLVED_APPLICABLE`. The empty, unstripped
  and undeclared field names each gave `AssertionError: RESOLVED_NOT_APPLICABLE`.
- **WR-07.** `extra_flag` and the six `fields` cases each gave
  `assert 'RESOLVED_NOT_APPLICABLE' == 'EMS_CLASSIFI..._UNRECOGNISED'`.

The orchestrator's `scratchpad/repro.py` was not used as post-fix evidence. It builds documents
without `classification_vocabulary.fields`, so after this plan it reports
`EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED` for every case. CR-01, CR-02, WR-01 and WR-07 are
shown closed by the named tests above, each of which passes in the 168-item run.

## Why a new code instead of reusing `EMS_NOT_APPLICABLE_AUTHORITY_ABSENT`

The review suggested refusing an unrecognised authority as *absent*. That would report a future
`{"authority_kind": <a real EMS kind>, ...}` as if no authority were present. 22-05 applied the
same standard to CR-04: failing closed with the wrong reason is itself part of the defect. So
`EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` sits at index 12, immediately after the absent code.
This mirrors the rule side's `EMS_NOT_APPLICABLE_RULE_ABSENT` followed by
`EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED`. The two codes are mutually exclusive (`null` against
non-null), so their relative order cannot be observed, and the tuple comment says so.

The review's suggested predicate, a non-empty, stripped, printable string, would still have
admitted `"null"`, `"NULL"`, `"None"`, `"false"`, `"0"` and `"SYN-AUTH"`. No bare string is
admitted, and `test_an_unrecognised_not_applicable_authority_refuses` sweeps all six.

## The recognised authority shape is Hayes' own hypothetical, not an EMS shape

`RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` was declared by the orchestrator and planner, not ruled
by the developer. It is neither D22-07 nor D22-08, and neither of those rulings was re-opened. It
exists only so that D22-08's synthetic fixture can still reach `NOT_APPLICABLE`. Every real
authority at the pin is `null`, and EMS's schema pins the field to `type: null`. Two checks enforce
this. `test_the_recognised_kinds_are_labelled_hypothetical_and_absent_from_the_pinned_document`
asserts that both kinds carry `HAYES_HYPOTHETICAL_`. It also asserts that neither string's bytes
occur in the real pinned authority blob. A real EMS authority in any other shape will refuse as
unrecognised until a developer rules on it.

## The six deliberate changes to previously green tests (each is the fix)

1. `_synthetic_control`'s authority moved from the bare string `"SYN-AUTHORITY-001"` to
   `dict(_SYN_AUTHORITY)`, the recognised mapping, keeping that string as its `authority_ref`. This
   was made after the RED run, in the same edit as the module change (override 26).
2. `_valid_document` and `_VALID_CLASSIFICATION_VOCABULARY` gained
   `"fields": list(_EMS_PREREQUISITE_FIELD_NAMES)`, matching the real document. This was made
   before the RED run, because the committed module ignores it.
3. `test_every_refusal_member_carries_a_terminal_unresolved_applicability`: `(13, 2)` became
   `(14, 2)`. `test_the_expanded_tuple_still_reaches_both_resolving_branches`: `15` became `16`.
   The docstrings of both tests were updated to match.
4. `test_every_declared_capability_control_names_a_gate_that_exists`: the control-name tuple gained
   `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND`, and the docstring's "six" became "seven".
   `CAPABILITY_CONTROL_GATES` binds the new kind to
   `test_an_unrecognised_not_applicable_authority_refuses`.
5. `_SWEEP_DOCUMENT_SCENARIOS` gained `authority_unrecognised`, whose authority is the string
   `"null"`. As a result, `test_every_declared_resolution_code_is_observed_by_a_named_leg` observes
   the new code.
6. `_load_bearing_pair` gained the keyword-only `replacement` (default: the module-level
   `_always_passes`, the same always-true one-argument function) and `target_classification`
   (default `_SYN_WHEN`, passed as `dict(...)` to both calls, as before). Its four existing users
   are unchanged, and they pass.

## The T-22-17 correction

T-22-17's Mitigation Plan cell in 22-02-PLAN.md says that rule recognition "admits exactly one
mapping shape and refuses everything else". That was false at `bc9ae13ff4`, and still false at
`67d61b89fc`, where this plan's RED ran. The review's `unless`/`match` rule resolved
`RESOLVED_NOT_APPLICABLE`, as quoted above. The correction is a new paragraph in the
`22-06 Task 1` RED section. 22-06-PLAN.md's T-22-63 row supersedes the cell. 22-02-PLAN.md was not
edited: `git diff --quiet` over 22-01-PLAN.md, 22-02-PLAN.md, 22-CONTEXT.md, 22-REVIEW.md,
STATE.md, ROADMAP.md and REQUIREMENTS.md printed `EXIT=0`.

## D22-07 and D22-08

Both are unchanged, both were green in every run above, and neither was re-opened.
`test_the_real_pinned_document_passes_every_declared_semantics_check`,
`test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable` and
`test_the_eighty_resolutions_carry_the_measured_authority_distribution` pass, so all 80 real
controls are still unresolved and the tightened vocabulary check passes the real document (D22-07).
`test_a_synthetic_rule_reaches_not_applicable`, `test_a_synthetic_rule_reaches_applicable` and
`test_the_phase_closes_with_both_resolving_branches_still_reachable` pass through the moved fixture
(D22-08).

## Lint and guards

- `./.venv/Scripts/python.exe -m ruff check` on both edited `.py` files printed
  `All checks passed!` after each task.
- `tests/test_lint_line_length_regression.py` printed `1 failed, 7 passed in 1.64s` after Task 1
  and `1 failed, 7 passed in 1.31s` after Task 2. Both times `arrived:` named only
  `src/hayes_verify/demo1a_reconciliation.py` and `left: []`, which is the carried baseline.
- `git diff --quiet -- pyproject.toml schemas/ src/hayes_verify/demo1a_git_reader.py src/hayes_verify/demo0_source_classifier.py`
  printed `EXIT=0`.
- RED file: `git show --format= --numstat HEAD` read `189	0`, so 0 lines were deleted. The file has
  14 `## 22-` sections and `CR 0`. Both edited `.py` files also have `CR 0`.
- Override 7: the grep count of the five discovery tokens in the module is `0`.

## Deviations from Plan

### Auto-fixed Issues

None. No bug, missing check or blocker outside the plan was found.

### Implementation choices the plan left open, disclosed

1. **The authority reproduction asserts over all 26 records at once.** The plan asks for "per
   record, assert first that applicability is unresolved, with the value and the observed code in
   the message", and only then the code. The test builds the list of `(value, code)` pairs that
   are not unresolved and asserts that list is empty. It then does the same for the code. The
   order is the one the plan gives. The difference is that the RED quote shows every wrong answer,
   `"null"` and `false` included, rather than stopping at the first value.
2. **One extra constant.** `_RECOGNISED_AUTHORITY_KEYS` (`authority_kind`, `authority_ref`) sits
   beside `_RECOGNISED_RULE_KEYS`. The plan names the key set but not a constant for it.
3. **`_always_passes`** is the named module-level default for `_load_bearing_pair`'s
   `replacement`. It keeps the behaviour of the lambda it replaces.
4. **`_REVIEW_EXTRA_KEY_RULE`.** This test-module constant is read out of
   `_UNRECOGNISED_RULE_SHAPES` by its case id, so the rule-key-set leg and the reproduction share
   one spelling of the review's rule. The leg deep-copies it before use.
5. **Fixture values the plan left unspecified.** `fields_not_a_list` is the eight names joined by
   commas into one string. `field_name_empty` and `field_name_unstripped` append `""` and
   `" owner_group"` to the eight real names. `field_names_duplicated` appends a second
   `"production"`. Each case keeps every field `_SYN_WHEN` reads declared, so the malformation is
   the only defect. `extra_key_empty_name` adds `"": "x"`, and `extra_key_when_v2` adds
   `when_v2: {"production": "KNOWN_TRUE"}`.
6. **Stale docstring figures corrected.** The partition, tuple-length and capability-gate tests'
   docstrings named the old counts. They were updated in the same edit as the assertions.
7. **Commit ledger.** No `gsd-plan-head-before` ledger file was written. `commits: 2` was measured
   directly with `git rev-list --count 67d61b89fc..HEAD`, and `plan_head_before` records that
   base.
8. **Line-wrapped RED commands.** The `-k` expression quoted in the Task 1 RED section is wrapped
   for width, and the section says so. It was one line when run.

## Still open, not claimed closed

- **IN-02** (duplicate JSON keys resolve last-wins, and `NaN` is accepted), **IN-03** (passthrough
  under a semantics refusal), **IN-04** (`_with` shadows `copy`), **IN-05** (three blank lines
  before the 22-04 RED section) and **IN-06** (the governance reach check declares only four plans)
  are still open. No task here edited their code.
- WR-03 (target facts are not type-safe; the target loop was deliberately left as it is), WR-04 and
  WR-05 belong to 22-07. WR-02 and WR-06 belong to 22-08, which rewrites the two old legs that call
  `_recognised_rule_when`. IN-01 belongs to 22-09. CR-03, CR-04 and CR-05 were closed by 22-05.

## Known Stubs

None.

## Threat Flags

None. There is no new network endpoint, auth path, file access pattern or schema. The only new
input handling tightens how the existing registry document is read.

## Self-Check: PASSED

- FOUND: `src/hayes_verify/demo1a_applicability_resolution.py`, `tests/test_demo1a_applicability_resolution.py`, `.planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`
- FOUND commits: `e9494265aa`, `16bf57d847`
