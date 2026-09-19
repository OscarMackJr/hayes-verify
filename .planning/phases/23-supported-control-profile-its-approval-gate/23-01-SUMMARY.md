---
phase: 23-supported-control-profile-its-approval-gate
plan: 01
status: complete
subsystem: demo1a-profile
tags: [profile, condition-map, membership-rules, digest, governance-sweep, synthetic-only]
requires:
  - src/hayes_verify/demo0_control_support_matrix.py (six pure evaluator functions, read only)
  - src/hayes_verify/demo1a_applicability_resolution.py (RESOLUTION_CODES and tokens, read only)
  - src/hayes_verify/demo1a_contracts.py (document_sha256, definition_errors)
provides:
  - src/hayes_verify/demo1a_profile_conditions.py (pure condition-map core, six rules, candidate controls, controls digest)
  - tests/test_demo1a_profile_conditions.py (19 synthetic items)
  - tests/test_demo1a_phase23_governance.py (10-item Phase 23 document sweep)
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md (sections 23-01 Task 1..3)
affects: [23-02, 23-03, 23-04, 23-06, 23-07, 23-08]
tech-stack:
  added: []
  patterns:
    - "DEMO-0 pure evaluators reached through the module object (d0.<fn>) at call time"
    - "load-bearing legs observed with scratch pytest plugins outside the repository"
key-files:
  created:
    - src/hayes_verify/demo1a_profile_conditions.py
    - tests/test_demo1a_profile_conditions.py
    - tests/test_demo1a_phase23_governance.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
  modified:
    - tests/test_demo1a_phase_governance.py (sanctioned module pin 8 to 9, override 32)
decisions:
  - "owner_for also refuses an unknown status and a non-DEMONSTRATED cell with an empty reason list (executor addition beyond the plan text; no pre-registered figure moved)"
  - "The six membership predicates read the owner stored in the row; they never recompute it"
metrics:
  started: 2026-09-19T13:36:34Z
  completed: 2026-09-19T14:56:04Z
  duration_minutes: 80
  tasks: 3
  files: 5
plan_head_before: 37be01906ebd1595451c33662c0226c70eaccd98
actuals:
  tokens: 17100
  tasks: 3
  commits: 3
---

# Phase 23 Plan 01: Pure profile-condition core and the Phase 23 document sweep Summary

A pure module now maps an already-read, DEMO-0-shaped sources dict plus Phase 22 resolver records to
a ten-condition map per control. Conditions 1, 3, 4, 5, 6 and 7-10 come from DEMO-0's own pure
evaluators, called unchanged. Condition 2 comes only from the resolver record. Every
non-demonstrated cell gets exactly one owner from a closed three-member vocabulary. The module also
carries the six pre-registered membership rules, complete exclusions, candidate controls in the C2
shape, and a controls digest that ignores `control_version`. All of it is tested over synthetic data
only, and all of it was committed before any real-data computation (D23-08). A new ten-item sweep
checks every `23-*.md` for an unbound interpreter and for raw CR, NUL, U+2028 and U+2029 bytes.

Every D23-NN cited here is an agent decision from `23-CONTEXT.md`, not a developer ruling. This plan
has no checkpoint. It decided nothing that belongs to the developer: membership, versions, classes,
fallbacks and condition 6 are all still open.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `e9a588a4fb` feat(23-01): pure profile-condition core | A `src/hayes_verify/demo1a_profile_conditions.py`, A `tests/test_demo1a_profile_conditions.py`, M `tests/test_demo1a_phase_governance.py`, A `23-RED-OBSERVATIONS.md` |
| 2 | `187cd78232` feat(23-01): owner reason closure and complete exclusions | M `src/hayes_verify/demo1a_profile_conditions.py`, M `tests/test_demo1a_profile_conditions.py`, M `23-RED-OBSERVATIONS.md` |
| 3 | `ea05851c41` test(23-01): Phase 23 document sweep | A `tests/test_demo1a_phase23_governance.py`, M `23-RED-OBSERVATIONS.md` |

After each commit, `git show --name-status --format= HEAD` listed exactly that task's files.
`git check-ignore -v` printed nothing for each new path. Porcelain read 265 lines, identical to the
pre-task snapshot, after every commit.

## Module public names (`src/hayes_verify/demo1a_profile_conditions.py`)

- **Owners:** `EMS_AUTHORITY`, `HAYES_BUILD`, `TARGET_GATE`, `CONDITION_OWNERS`,
  `OWNER_BY_CONDITION`.
- **Errors and reasons:** `ProfileConditionError`, `KNOWN_NON_DEMONSTRATED_REASONS`,
  `_reason_known`, `owner_for`.
- **Condition map:** `condition_map_from_sources`.
- **Membership rules:** `MEMBERSHIP_RULES` (`R0`, `R1`, `R2`, `R2P`, `R3`, `R4`),
  `MEMBERSHIP_RULE_TEXT`, `ACQUISITION_SCOPE_EVIDENCE_AUTHORITIES`, `candidate_control_ids`,
  `excluded_controls`.
- **Candidate controls:** `EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT` (six literal entries),
  `evidence_source_class_for`, `COLLECTOR_ID_PREFIX`, `EVALUATOR_ID_PREFIX`, `binding_slug`,
  `WHEN_AUTHORITY_ABSENT_DEFAULT` (`UNSUPPORTED`), `candidate_controls`.
- **Digest:** `profile_controls_digest`.

The module imports only `collections.abc`, `typing`, the DEMO-0 matrix module (as `d0`), the Phase
22 resolver module and `demo1a_contracts`. It performs no file, git, process or network I/O.
Condition 2's reason set is derived from `resolution.RESOLUTION_CODES`, never typed.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| Task 1 RED, test file with module absent | `1 error`, `ModuleNotFoundError` | `1 error in 0.31s`, reported as `ImportError: cannot import name 'demo1a_profile_conditions' from 'hayes_verify'` (see Deviations 1) |
| Task 1 verify: profile-conditions and phase-governance files | 19 passed | `19 passed in 0.40s` |
| Task 1 DEMO-0 regression (backgrounded) | 1133 passed | `1133 passed in 1552.12s (0:25:52)` |
| Task 2 precondition collect-only | `11 tests collected` | `11 tests collected in 0.13s` |
| Task 2 RED, against Task 1's committed module | `4 failed, 15 passed` (items 7, 8, 9, 12) | `4 failed, 15 passed in 0.25s`, the same four ids |
| Task 2 GREEN | 19 passed | `19 passed in 0.17s` |
| Task 2 plugin `p2301_owner_stub` | `1 failed, 1 passed`, 17 deselected | `1 failed, 1 passed, 17 deselected in 0.14s` |
| Task 2 plugin `p2301_owner_neutral` | `1 failed, 1 passed`, 17 deselected | `1 failed, 1 passed, 17 deselected in 0.10s` |
| Task 2 plugin `p2301_first_only` | `1 failed, 1 passed`, 17 deselected | `1 failed, 1 passed, 17 deselected in 0.10s` |
| Task 2 DEMO-0 regression (backgrounded) | 1133 passed | `1133 passed in 1603.38s (0:26:43)` |
| Task 3 real | 10 passed | `10 passed in 1.14s` |
| Task 3 plugin `p2301_gov_stub_scanner` | `2 failed, 8 passed` | `2 failed, 8 passed in 0.16s` |
| Task 3 plugin `p2301_gov_neutral_unreached` | `2 failed, 8 passed` | `2 failed, 8 passed in 0.17s` |
| Task 3 plugin `p2301_gov_neutral_bytes` | `1 failed, 9 passed` | `1 failed, 9 passed in 0.17s` |
| Task 3 completeness one-liner | `(8, 4, [])` | `(8, 4, [])` then `EXIT=0` |
| Plan-end `tests/test_demo1a_*.py` glob (backgrounded, 25 files) | 1001 passed (972 + 19 + 10) | `1001 passed in 844.05s (0:14:04)` |

Install lines, each seen in its run:
`[p23-01] installed owner_for stub (input-ignoring, always raises ProfileConditionError)`,
`[p23-01] installed _reason_known neutral (accepts every reason)`,
`[p23-01] installed excluded_controls first-only (keeps only the first blocking condition)`,
`[p23-01] installed _scanned_paths stub (ignores its directory, returns the real 23-*.md)`,
`[p23-01] installed _unreached neutral (always returns [])`,
`[p23-01] installed _raw_byte_offences neutral (always returns [])`.
Under both reach plugins, the two `reach_check_fires` legs each failed at the altered-directory
assertion (test file lines 198 and 214), after the complete-directory assertion had passed. The
plugins live only in the session scratchpad.

The Task 3 precondition's `git ls-files` listed exactly the twelve expected `23-*.md` names. No
`23-VALIDATION.md` or `23-PATTERNS.md` was tracked, so the declared record count stays at four.

## Acceptance checks

- **Lint:** ruff reported `All checks passed!` for each edited `.py` file after each task. After each
  task, `tests/test_lint_line_length_regression.py` read `1 failed, 7 passed`. `arrived:` named only
  `src/hayes_verify/demo1a_reconciliation.py` and `left: []`, which is the baseline carried-debt
  shape (override 25).
- **Override 31 (bytes):** printed `[]` and `EXIT=0` for every file written, after every edit.
- **Override 33 (interpreter one-liner):** printed `[]` and `EXIT=0` after Tasks 1 and 2.
- **Task 1 `git grep`:**
  - Tokens: `_evaluate_applicability_condition`, `evaluate_conditions`, `load_matrix_sources`,
    `path_git_state`, `generated/`, plus the five override-36 tokens.
  - Result: `EXIT=1` for both sets, with the module tracked, after commit `e9a588a4fb` (see
    Deviations 3).
  - Positive control: `_evaluate_identity_condition` matched (`EXIT=0`).
- **Task 2 `git grep`** for the quoted `"EMS_NOT_APPLICABLE_RULE_ABSENT"`: `EXIT=1`.
- **RED record (`23-RED-OBSERVATIONS.md`):** the numstat deleted-lines column read `0` at Task 2
  (`58 0`) and at Task 3 (`59 0`). The file carries three `## 23-01` sections.
- **Override 27 (`../ems`):** checked after every task and at plan end. HEAD was
  `62a8955dc28d9458cd1167fad314926e057c31fc`, the redirected porcelain had 116 lines, and its
  sha256 was `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`.
- **Override 28:** `git diff --quiet 23094e6877... -- <the three C2-approved files>` printed
  `EXIT=0` after every task.
- **Override 38:** `git diff --quiet` over STATE, ROADMAP, REQUIREMENTS, CONTEXT, RESEARCH and
  DISCUSSION-LOG printed `EXIT=0`. No `state.*`, `roadmap.*`, `requirements.*`, `phase.complete` or
  `config-set` helper was called.

## Deviations from Plan

**1. [Override 13, measured and recorded] The Task 1 RED exception label differs; the count does not.**
- **Found during:** Task 1 RED.
- **Pre-registered:** `1 error` naming `ModuleNotFoundError` for
  `hayes_verify.demo1a_profile_conditions`.
- **Measured:** `1 error in 0.31s`, a collection error, reported as
  `ImportError: cannot import name 'demo1a_profile_conditions' from 'hayes_verify'`. The
  `from hayes_verify import demo1a_profile_conditions` form raises that error when the submodule
  cannot be found.
- **Handling:** The test was not edited to make the label match. The cause was corroborated
  separately with the bound interpreter:
  `-c "import hayes_verify.demo1a_profile_conditions"` exited 1 with
  `ModuleNotFoundError: No module named 'hayes_verify.demo1a_profile_conditions'`.
- **Why the task continued:** I judged this a label difference, not a figure difference, because
  the error count and its cause matched. I did not stop. The RED record states it as measured. The
  orchestrator may take a stricter reading of hard rule 9.

**2. [Rule 2] `owner_for` refuses two extra inputs.**
- **What:** It also raises `ProfileConditionError` on a status outside
  `d0.CONDITION_STATUSES` (added in Task 1). It raises on a non-DEMONSTRATED cell with an empty
  reason list (added in Task 2).
- **Why:** Both are inputs the plan's "never defaults" requirement covers, but the plan text did not
  list them.
- **Effect:** No pre-registered figure moved.

**3. [Disclosure] The first Task 1 `git grep` was vacuous.**
- **What:** `git grep` without `--untracked` skips untracked files. The first pre-commit run
  therefore printed `EXIT=1` without reading the module.
- **Fix:** I re-ran it with `--untracked` before the commit, which printed `EXIT=1`, with a
  positive-control token matching. I ran it plain after the commit, which printed `EXIT=1` over the
  tracked module.

**4. [Ordering, per hard rule 3] Commit before the regression.** Each task was committed as soon as
its focused tests were green. The long DEMO-0 regression and the plan-end glob ran afterwards,
backgrounded. The plan's action text lists the regression before the commit.

## TDD Gate Compliance

- **Task 1:** RED as a collection error, then GREEN. See Deviation 1.
- **Task 2:** RED `4 failed, 15 passed` against the committed module, then GREEN.
- **Task 3:** The negative controls are the three plugin runs.
- **Records:** All RED evidence is in `23-RED-OBSERVATIONS.md`. No TAP-shaped evidence was
  synthesized.

## Known Stubs

None. `WHEN_AUTHORITY_ABSENT_DEFAULT` and the empty `human_review_triggers` are D23-14's declared
values. They are not placeholders.

## Threat Flags

None. The module has no I/O, no network endpoint, no auth path and no schema change. It adds no
security surface beyond the plan's `<threat_model>` (T-23-01..T-23-09). Each `mitigate` row's named
test or command exists and was run as recorded above:
- T-23-06 and T-23-07: through `tests/test_demo1a_phase23_governance.py`.
- T-23-09: through the plan-end glob, which includes `tests/test_demo1a_reconciliation.py`, and the
  two `1133 passed` DEMO-0 regressions.

## Self-Check: PASSED

- The five files exist: `src/hayes_verify/demo1a_profile_conditions.py`,
  `tests/test_demo1a_profile_conditions.py`, `tests/test_demo1a_phase23_governance.py`,
  `tests/test_demo1a_phase_governance.py` and `23-RED-OBSERVATIONS.md`.
- All three commits `e9a588a4fb`, `187cd78232` and `ea05851c41` are present in `git log`.
