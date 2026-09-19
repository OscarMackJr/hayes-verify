---
phase: 23-supported-control-profile-its-approval-gate
plan: 04
status: complete
subsystem: demo1a-profile
tags: [profile, approval-gate, ruling-record, content-binding, T-21-18, PROFILE-02]
requires:
  - src/hayes_verify/demo1a_profile_consumption_gate.py (profile_consumption_refusal, blob_at_commit, ruling_record_problems; composed, byte-unchanged)
  - src/hayes_verify/demo1a_profile_conditions.py (profile_controls_digest, load_json_strictly, EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT, CANDIDATE_RECORD_KIND)
  - src/hayes_verify/demo1a_applicability_resolution.py (CONFIRMED_EMS_PIN)
  - docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json (read by the projection item only)
provides:
  - approved_profile_refusal, require_approved_profile, load_approved_profile
  - ruled_options, question_as_asked, ruled_rule_digests, profile_branch, approved_profile_from_candidate
  - APPROVAL_GATE_REFUSAL_CODES, RULING_ITEM_IDS, OFFERED_OPTIONS, APPROVING_OPTIONS, CAPABILITY_CONTROL_GATES
  - tests/test_demo1a_profile_approval_gate.py (32 items)
affects: [23-05, 23-06, 23-07, 23-08]
tech-stack:
  added: []
  patterns:
    - "a new gate composes the C2-approved Phase 21 gate and returns its code unchanged first"
    - "verbatim-label matching against a pinned record grammar; no prose interpretation"
key-files:
  created:
    - src/hayes_verify/demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_approval_gate.py
  modified:
    - tests/test_demo1a_phase_governance.py
    - tests/test_demo1a_profile_boundaries.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "D23-16 is revised in 23-04-PLAN.md so the approving-option check covers all seven content items (O6, M1, M2, V1, E1, F1, B1), not only membership. This is orchestrator decision 2, an agent decision, not a developer ruling. It strengthens the gate and removes nothing."
  - "An item section with more than one Developer Ruling heading, or a ruling body carrying NOT YET RULED beside a selection line, reads unruled (fail-closed reading of the pinned grammar; executor choice, disclosed)."
  - "Root evidence_source_classes must equal the sorted set of classes the controls use, each in the six-token vocabulary, so order is also checked (executor reading of 'the ruled projection', disclosed)."
metrics:
  started: 2026-09-19T20:00:00Z
  completed: 2026-09-19T22:30:00Z
  tasks: 2
  files: 5
plan_head_before: a1eeffd7453288d7c2b92d2f0cfd37ef489fade1
commits: 2
actuals:
  tokens: 18102
  tasks: 2
  commits: 2
---

# Phase 23 Plan 04: The Phase 23 approval gate Summary

`demo1a_profile_approval_gate.approved_profile_refusal` calls the unchanged Phase 21 gate first
and returns its code unchanged. It then refuses a profile unless every one of the following holds:
- it is pinned to `CONFIRMED_EMS_PIN`;
- it cites the Phase 23 ruling record path;
- each of the seven content items in that record selects its pinned approving label, verbatim;
- its controls hash to the digest that the M2 question carried for the selected rule;
- it carries the Hayes-local `1.0.0` fill;
- its root classes are the ruled projection.

This closes T-21-18. Both Phase 21 gaps were reproduced first against the unchanged gate:
- an all-non-approving record is consumable there;
- a profile pinned elsewhere is consumable there.

Nothing in this plan rules on, records, or simulates a developer ruling. Every record and profile
in the tests is labelled SYNTHETIC. Each one lives in memory or in a throwaway repository under
`tmp_path`. No profile and no ruling record exist in this repository:
- `test -e` on `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` printed `EXIT=1`;
- `test -e` on `23-CHECKPOINT-PROFILE-REVIEW.md` printed `EXIT=1`.

**The D23-16 revision is an agent decision, not a developer ruling.** It is orchestrator decision 2
in 23-04-PLAN.md. D23-16 as written bound only the membership item. The revision binds all seven
content items. The digest and pin checks are unchanged from D23-16. An "approving" option means
only that a profile may be built from that content. It is not a recommendation, and every option
is the developer's to choose.

## Commits

| # | Commit | Files (`git show --name-status --format= HEAD` at the time) |
|---|--------|------|
| Task 1 | `738a796138` feat(23-04): composed Phase 23 approval gate -- pin, record path and seven ruled items | M `23-RED-OBSERVATIONS.md`, A `src/hayes_verify/demo1a_profile_approval_gate.py`, M `tests/test_demo1a_phase_governance.py`, A `tests/test_demo1a_profile_approval_gate.py`, M `tests/test_demo1a_profile_boundaries.py` |
| Task 2 | `071b0dfd7a` feat(23-04): digest, version-fill and source-class refusals, branch, projection, loader | M `23-RED-OBSERVATIONS.md`, M `src/hayes_verify/demo1a_profile_approval_gate.py`, M `tests/test_demo1a_profile_approval_gate.py` |

- **RED-file numstat, removed lines:** `57 0` and `60 0`, so both zero.
- **Porcelain:** 265 after each commit, and byte-identical to the start snapshot both times.
- **Commit count:** `git rev-list --count a1eeffd745..HEAD` read `2` before this SUMMARY's commit.
- **Boundary diff:** `git show --format= HEAD -- tests/test_demo1a_profile_boundaries.py >
  "$S/p2304_bnd.diff"` printed `EXIT=0`. It has two hunks and changes only
  `_PHASE_TWENTY_THREE_MODULES` and `_SANCTIONED_SUBPROCESS_READERS_BY_MODULE`.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| Task 1 step 1: reproduction items only | `2 passed` | `2 passed in 2.32s` |
| Task 1 step 2: import of the absent module | `1 error` | `1 error in 0.28s` (label differs, see Deviation 1) |
| Task 1 GREEN | `18 passed` | `18 passed in 17.01s` |
| Task 1 six leg runs | `1 failed, 17 deselected` each | `1 failed, 17 deselected` each (0.50s, 1.43s, 0.69s, 0.76s, 0.51s, 0.79s) |
| Task 1 verify: gate, boundary and Phase 20 governance files (backgrounded) | `33 passed` | `33 passed in 18.92s` |
| Task 1 DEMO-0 regression (backgrounded) | `1133 passed` | `1133 passed in 1585.95s (0:26:25)` |
| Task 2 precondition: collect-only | `18 tests collected` | `18 tests collected in 0.17s` |
| Task 2 RED | `12 failed, 20 passed` | `12 failed, 20 passed in 29.97s` |
| Task 2 GREEN | `32 passed` | `32 passed in 37.68s` |
| Task 2 six leg runs | `1 failed, 31 deselected` each | `1 failed, 31 deselected` each (2.25s, 0.85s, 0.50s, 0.78s, 0.96s, 0.79s) |
| Task 2 boundary + Phase 20 + Phase 23 governance (backgrounded) | 7 + 8 + 10 | `25 passed in 1.45s` |
| Task 2 DEMO-0 regression (backgrounded) | `1133 passed` | `1133 passed in 1617.26s (0:26:57)` |
| Plan-end `tests/test_demo1a_*.py` glob (backgrounded, 28 files) | `1072 passed` | `1072 passed in 955.97s (0:15:55)` |

Plugin install lines, one per plugin and leg (all twelve are quoted in `23-RED-OBSERVATIONS.md`
§ 23-04 Task 1 and § 23-04 Task 2):
- `[p23-04] installed approved_profile_refusal stub (input-ignoring, always <leg code>)` — six
  runs, one per leg: option, pin, path, digest, version, classes.
- `[p23-04] installed _option_approving neutral (accepts every label)`
- `[p23-04] installed _pin_confirmed neutral (accepts every pin)`
- `[p23-04] installed _record_path_is_phase_twenty_three neutral (accepts every path)`
- `[p23-04] installed _digest_as_ruled neutral (accepts every digest)`
- `[p23-04] installed _version_fill_as_ruled neutral (accepts every version)`
- `[p23-04] installed _source_classes_as_ruled neutral (accepts every class set)`

In every run the stub leaves the real answer in place, so the test's neutralised second assertion
fails. For example: `E       AssertionError: assert 'PROFILE_EMS_PIN_NOT_CONFIRMED' is None`.
Each neutral plugin changes the real answer, so the test's first assertion fails. For example:
`E       AssertionError: assert None == 'PROFILE_EMS_PIN_NOT_CONFIRMED'`.

All twelve Task 2 RED failures are the absent behaviour, not harness faults:
- Seven are `AssertionError`s where the Task 1 module returned `None`. Item 20 failed only at its
  digest-and-version case, after its pin, schema, path and option cases had passed.
- Five are `AttributeError`s, for the five absent names.

## Acceptance checks

- **Override 36.** `git grep -n` for each of `applicability_state`, `run_evaluation`,
  `EvaluatorRegistry`, `collect_repository_evidence` and `live_evaluat`, over the module and the
  test file, printed `EXIT=1` for each token. The grep ran before both commits.
- **Override 27 (`../ems`).** Checked at the start, after Task 1, and at plan end. Each time:
  - HEAD read `62a8955dc28d9458cd1167fad314926e057c31fc`;
  - the porcelain had 116 lines;
  - its sha256 was `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`.
- **Override 28.** The pinned-revision `git diff --quiet 23094e6877… --` over the three C2 files
  printed `EXIT=0` after each task and at plan end. The same command over the
  `demo1a_checkpoint_ancestry.py` and `demo1a_applicability_resolution.py` paths also printed
  `EXIT=0`. At plan end it was run over those two paths plus `demo1a_git_reader.py`.
- **C2 blob pins.** The following blob ids were measured before the test was written, both at HEAD
  and as working-tree sha1 values, and equal the plan's literals:
  - `645b68a7…`
  - `7797a652…`
  - `b8789686…`

  `test_the_c2_approved_contract_files_are_byte_unchanged` now pins them.
- **Override 31.** `[]` / `EXIT=0` for every written file after each edit.
- **Override 33.** `[]` / `EXIT=0` after each RED append.
- **Lint.** `ruff check` on each edited `.py` file printed `All checks passed!`. The line-length
  gate read `1 failed, 7 passed` after each task. `arrived:` named only
  `src/hayes_verify/demo1a_reconciliation.py`, and `left: []`. That is the carried baseline
  (override 25).
- **Override 38.** At plan end, `git diff --quiet a1eeffd745 HEAD --` over the files below printed
  `EXIT=0`:
  - STATE, ROADMAP and REQUIREMENTS;
  - 23-CONTEXT and 23-RESEARCH;
  - 23-04-PLAN.

  No `state.*`, `roadmap.*`, `requirements.*`, `phase.complete` or `config-set` helper was called.

## Deviations from Plan

**1. [Disclosure; label-only, hard rule 11] The collection error's label.**
- **Planned:** the plan calls the Task 1 step-2 error `ModuleNotFoundError`.
- **Measured:** `from hayes_verify import demo1a_profile_approval_gate` on an absent submodule
  raised `E   ImportError: cannot import name 'demo1a_profile_approval_gate' from 'hayes_verify'`.
- **Why it is label-only.** The count (`1 error`) and the cause (the module was absent) are
  identical. Before the module was written, `test -e` on its path printed `EXIT=1`, which
  corroborates this independently.

**2. [Disclosure] The import list in the module differs from the plan's list.**
- **Not imported: `demo1a_contracts`.** Nothing in the module uses it, and ruff F401 forbids an
  unused import. The test file imports it for `supported_control_profile_problems`.
- **Imported in Task 2 only: `demo1a_profile_conditions`.** Task 1's module needed nothing from
  it. The boundary allow-list comment written in Task 1 says so ("23-04 Task 2"). The sanctioned
  reader set is an allow-list, so it held in both tasks: `7 passed`.

**3. [Rule 2 / disclosure] Fail-closed parser and projection details.** The plan's grammar leaves
these open. Each one below reads as unruled or refuses:
- a second `Developer Ruling` heading inside one item section;
- a ruling body carrying `NOT YET RULED` beside a selection line;
- a projection from a record whose `record_kind` is not the candidate kind;
- a projection for an unknown rule (`R9`).

Root classes must also equal the controls' classes in sorted order. The item
`test_root_source_classes_other_than_the_ruled_projection_are_refused` covers the order case, and
the plan's figures did not move.

**4. [Disclosure] The test file's two helpers gained keyword parameters in Task 2.**
- `_committed_record_repo` gained `name`, and `_consumable_case` gained `name` and `controls`.
- Both are additive and default to Task 1's behaviour. All 18 Task 1 items passed at Task 2 RED,
  as the plan predicted.

**5. [Ordering, hard rule 4]** Each task was committed once its focused runs were green. The
DEMO-0 regressions and the glob then ran in the background, one pytest at a time. During the Task 1
regression, no `src/` file was edited: DEMO-0's discovery reads `src/`.

**6. [Disclosure] Two heredoc attempts failed to parse.** Neither touched any file: `wc -l` read
203 lines before and after. The content was applied with Edit and with Write-authored scratch
scripts instead.

## TDD Gate Compliance

- **Task 1:**
  - reproduction `2 passed`;
  - collection RED `1 error`;
  - GREEN `18 passed`;
  - six legs at `1 failed, 17 deselected`.
- **Task 2:**
  - RED `12 failed, 20 passed`;
  - GREEN `32 passed`;
  - six legs at `1 failed, 31 deselected`.
- All evidence is in `23-RED-OBSERVATIONS.md`, and no TAP was synthesized.

## Known Stubs

None. The gate is complete for what it declares. No profile exists yet. That is correct: the
ruling is plan 23-07's human checkpoint, and writing the profile is 23-08's job on the approved
branch only.

## Threat Flags

No new surface outside the plan's threat model:
- There is no network endpoint, no git write, and no schema.
- The gate's git reads go only through the Phase 21 gate's `blob_at_commit` and
  `demo1a_git_reader.read_blob_bytes`.
- `load_approved_profile` reads exactly one file, `APPROVED_PROFILE_PATH` under a caller-named
  root, with `Path.read_bytes`. The plan declares that read, and the boundary sweep's
  write/spawn check passes over it.

| Flag | File | Description |
|------|------|-------------|
| none | — | — |

Each `mitigate` row names a test, and every one of those tests exists and is green in the
`1072 passed` glob:
- **T-23-30:** items 1, 4, 5 (seven cases) and 6. Item 6 was observed under the `option` stub and
  `p2304_option_neutral.py`.
- **T-23-31:** items 2, 7 and 8. Item 8 was observed under the `pin` stub and
  `p2304_pin_neutral.py`.
- **T-23-32:** items 9 and 10. Item 10 was observed under the `path` stub and
  `p2304_path_neutral.py`.
- **T-23-33:** items 13, 14 and 15. Item 14 was observed under the `digest` stub and
  `p2304_digest_neutral.py`.
- **T-23-34:** items 16 to 19, each leg observed under its stub and neutral plugin.
- **T-23-35:** item 11, and item 5's `Other` case on M2.
- **T-23-36:** item 12. The existing
  `test_demo1a_profile_consumption_gate.py::test_a_fixture_approval_marker_is_never_accepted_as_developer_approval`
  is also green in the glob.
- **T-23-37:** item 24, plus override 28's `EXIT=0` in both tasks.
- **T-23-38:** items 20, 22 and 23. Item 22 includes the R0 and R4 raises.
- **T-23-39:** the override-27 commands, porcelain 265 with no new `??`, name-status exactly per
  task, and RED numstat `0` removed. The two `test -e` checks each printed `EXIT=1`.

## Self-Check: PASSED

- All five files exist:
  - `src/hayes_verify/demo1a_profile_approval_gate.py`
  - `tests/test_demo1a_profile_approval_gate.py`
  - `tests/test_demo1a_phase_governance.py`
  - `tests/test_demo1a_profile_boundaries.py`
  - `23-RED-OBSERVATIONS.md`
- Both commits, `738a796138` and `071b0dfd7a`, are present in `git log`.
