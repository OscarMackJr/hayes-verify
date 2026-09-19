---
phase: 23-supported-control-profile-its-approval-gate
plan: 06
status: complete
subsystem: demo1a-profile
tags: [profile, ancestry, git-ancestry, consumer-sweep, PROFILE-02, D23-18, T-23-50, T-23-51]
requires:
  - src/hayes_verify/demo1a_checkpoint_ancestry.py (Phase 21 walker, PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS, is_demo1a_artifact_path, demo1a_artifact_paths_at; composed, byte-unchanged)
  - src/hayes_verify/demo1a_git_reader.py (resolve_head_commit, the four read verbs; read, byte-unchanged)
  - src/hayes_verify/demo1a_profile_approval_gate.py (23-04/23-05: APPROVED_PROFILE_PATH, load_approved_profile, approved_profile_refusal, require_approved_profile - named by the sweep, not called)
  - tests/test_demo1a_profile_consumption_gate.py (_init_throwaway, _commit_files_in_throwaway)
  - tests/test_demo0_summary.py (assert_reach_only_sanctioned_subprocess_readers)
provides:
  - src/hayes_verify/demo1a_profile_ancestry.py - pre_profile_ruling_phase_artifact_commits, is_phase_twenty_four_to_twenty_seven_path, PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DIRECTORY_PATTERN, PHASE_TWENTY_TWO_DEMO1A_PATHS (4), PHASE_TWENTY_THREE_DEMO1A_PATHS (15), PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS (71), CAPABILITY_CONTROL_GATES (2)
  - tests/test_demo1a_profile_ancestry.py items 1-8 (8 collected)
  - tests/test_demo1a_profile_boundaries.py items 9-13, _CONSUMER_ALLOWLIST (4), _consumes_a_profile, _consumes_through_the_gate, _gate_bypassing_consumers, _approved_path_consumption_offences (15 collected)
  - tests/test_demo1a_phase_governance.py module pin 10 to 11 (override 32)
affects: [23-07, 23-08, 24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "a later-phase ancestry check composes the earlier walker with a widened pinned path set and filters its findings, rather than forking it"
    - "an allowlist entry is earned by a named AST test that fails if the allowlisted module ever starts doing the thing it is exempted from"
key-files:
  created:
    - src/hayes_verify/demo1a_profile_ancestry.py
    - tests/test_demo1a_profile_ancestry.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/test_demo1a_phase_governance.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "The Phase 24-27 walker composes the Phase 21 walker with pinned_paths widened to Phases 20-23 and filters each finding's paths; the Phase 21 module is byte-unchanged (D23-18, plan-directed)."
  - "The consumer allowlist is four, not the planner's three: Task 1's own module is flagged by Task 2's predicate through the approved-profile path literal inside its pinned Phase 23 path set. Task 2 stopped under override 13 and the orchestrator made the design call (NOT a developer ruling)."
  - "The fourth allowlist entry is earned by test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it plus a planted-read leg, not by a comment (orchestrator's strengthening)."
  - "Fragmenting the literal in the shipped module so the sweep never flags it was available and is recorded as refused: a shipped module slipping past a standing sweep by spelling is the defect class CLAUDE.md threat models exists to prevent."
metrics:
  started: 2026-09-19T20:20:00Z
  completed: 2026-09-19T22:05:00Z
  tasks: 2
  files: 5
plan_head_before: 2abee8478d278d64796613750a8d8d4c21da9c5a
commits: 2
actuals:
  tokens: 21400
  tasks: 2
  commits: 2
---

# Phase 23 Plan 06: The Phase 24-27 ancestry walker and the consumer sweep Summary

ROADMAP criterion 2 asks for a check that only a developer-approved profile can be consumed by
Phase 24 onward. This plan builds both halves of it (D23-18).

**The ancestry half.** `demo1a_profile_ancestry.pre_profile_ruling_phase_artifact_commits` reports
every commit, reached from a head back to a base, that is **not** a descendant of a
caller-supplied ruling commit and whose first-parent diff touches a Phase 24-27 path: a
`.planning/phases/2[4-7]-*/` path, or a `demo1a_` namespace path outside the pinned Phase 20-23
set of 71. It composes the Phase 21 walker unchanged - calling it with the widened `pinned_paths`
and keeping only the paths the Phase 24-27 predicate accepts - so ancestry
(`merge-base --is-ancestor`) stays the only signal and no timestamp is read anywhere. **No ruling
commit is pinned here**: none exists, and the live walk belongs to plan 23-08.

**The consumer half.** A standing AST sweep in the boundary file checks every real
`src/hayes_verify/demo1a_*.py`. A module "consumes a profile" if it carries one of six consumer
names, attributes or import aliases, or a non-docstring string constant naming the approved-profile
document or the profile schema. It passes only if it imports `require_approved_profile`,
`load_approved_profile` or `approved_profile_refusal` from the Phase 23 gate and reaches neither
Phase 21 consume function. Four modules are flagged and allowlisted; every other module is clean,
so the moment Phase 24 adds a module that consumes a profile around the Phase 23 gate, a named
test fails.

**No approved profile exists, and none was written.** `test -e` on
`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` printed `EXIT=1` at plan start and at
plan end; the same for `23-CHECKPOINT-PROFILE-REVIEW.md`. Every ruling commit in the new tests is
SYNTHETIC, lives in a throwaway repository under `tmp_path`, and is labelled as such in the source.
Nothing here rules, records or simulates a developer ruling.

## Commits

| # | Commit | Files (`git show --name-status --format= HEAD` at the time) |
|---|--------|------|
| Task 1 | `d4772cdac6` feat(23-06): the Phase 24-27 ancestry walker by composition | M `23-RED-OBSERVATIONS.md`, A `src/hayes_verify/demo1a_profile_ancestry.py`, M `tests/test_demo1a_phase_governance.py`, A `tests/test_demo1a_profile_ancestry.py`, M `tests/test_demo1a_profile_boundaries.py` |
| Task 2 | `77e862b498` test(23-06): the consumer sweep around the Phase 23 approval gate | M `23-RED-OBSERVATIONS.md`, M `tests/test_demo1a_profile_boundaries.py` |

- **Numstat.** Task 1: RED file `50 0`, module `161 0`, governance file `5 4`, ancestry tests
  `238 0`, boundary file `4 0`. Task 2: RED file `70 0`, boundary file `325 0`. The RED file's
  removed-lines count is `0` both times.
- **Porcelain.** 265 at plan start, after each commit, and at plan end.
- **Commit count.** `git rev-list --count 2abee8478d..HEAD` read `2` before this SUMMARY's commit.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| Task 1 RED (test file only, no module) | `1 error` | `1 error in 0.35s` |
| Task 1 GREEN (ancestry + boundaries + governance) | `26 passed` (8 + 10 + 8) | `26 passed in 14.70s` |
| `p2306_anc_stub.py`, `-k test_the_phase_24_to_27_predicate_is_load_bearing` | `1 failed, 7 deselected` | `1 failed, 7 deselected in 2.84s` (first form `in 1.28s`) |
| `p2306_anc_neutral.py`, same `-k` | `1 failed, 7 deselected` | `1 failed, 7 deselected in 3.46s` |
| Task 1 DEMO-0 regression (backgrounded, 20:59:27-21:26:14Z) | `1133 passed` | `1133 passed in 1607.04s (0:26:47)` |
| Task 2 precondition: collect-only, boundary file | `10 tests collected` | `10 tests collected in 0.17s` |
| Task 2 boundary file | `15 passed` (derived, see below) | `15 passed in 0.92s` |
| `p2306_con_stub.py`, `-k test_the_consumer_sweep_fires_on_a_planted_consumer` | `1 failed, 14 deselected` | `1 failed, 14 deselected in 0.25s` |
| `p2306_con_neutral.py`, same `-k` | `1 failed, 14 deselected` | `1 failed, 14 deselected in 0.21s` |
| `p2306_just_neutral.py`, `-k test_the_ancestry_justification_check_fires_on_a_planted_read` | `1 failed, 14 deselected` | `1 failed, 14 deselected in 0.30s` |
| Plan-end `tests/test_demo1a_*.py` glob (backgrounded, 29 files, 21:37:22-21:53:34Z) | `1096 passed` (derived) | `1096 passed in 970.73s (0:16:10)` |
| Line-length gate, after each task | `1 failed, 7 passed` | `1 failed, 7 passed in 2.29s` / `in 9.07s` |

Install lines (all six quoted in `23-RED-OBSERVATIONS.md` § 23-06 Task 1 and § 23-06 Task 2):
- `[p23-06] installed pre_profile_ruling_phase_artifact_commits stub (input-ignoring, one Phase 24 finding)` (first form)
- `[p23-06] installed pre_profile_ruling_phase_artifact_commits stub (first real answer, then input-ignoring)`
- `[p23-06] installed is_phase_twenty_four_to_twenty_seven_path neutral (rejects every path)`
- `[p23-06] installed _module_sources stub (ignores both arguments, returns the real declared modules' sources)`
- `[p23-06] installed _consumes_through_the_gate neutral (every source consumes through the gate)`
- `[p23-06] installed _approved_path_consumption_offences neutral (reports nothing)`

**The two figures the plan did not pre-register, derived before they were run.** The plan predicted
the boundary file at `13 passed` and the glob at `1094` across 29 files, for its own three new
boundary items. The orchestrator's strengthening adds two more items (12 and 13), so the derived
figures are 10 + 5 = **15** for the boundary file and 1083 + 8 + 5 = **1096** for the glob. Both
were written down before either run (`e236_t2_prereg.txt`) and both measured exactly.

For items 12 and 13 the stub and the neutral coincide, since the justification checker's real
answer over the ancestry module is `[]`; one plugin was run, as override 30 allows.

## The Task 2 stop, and how it was resolved

Task 2 **stopped before writing anything** and reported, under override 13 and the dispatch's hard
rule 11. Applying the plan's own consumer predicate verbatim over every real `demo1a_*.py` (scratch
script, HEAD `d4772cdac6`) gave **four** flagged modules, not the planner's three:
`demo1a_contracts.py` (4 hits), `demo1a_profile_approval_gate.py` (7),
`demo1a_profile_consumption_gate.py` (5) and `demo1a_profile_ancestry.py` (1 - the
approved-profile path literal at line 90, which lives inside the pinned fifteen-path Phase 23 set
that the same plan's Task 1 requires). The planner's pinned three-name allowlist and its
`13 passed` could not both hold.

The orchestrator made a **design call, explicitly not a developer ruling**: allowlist the ancestry
module as a fourth name, and require that entry to be earned by a test. Two alternatives were
available and are recorded as refused, here and in the RED record:

1. **Fragmenting the literal in the shipped module** so its AST no longer carries the token and
   the sweep never flags it. Refused: making a shipped module slip past a standing sweep by
   spelling is precisely the defect class CLAUDE.md § Threat models exists to prevent - something
   that reads like a control while no control fires.
2. **Dropping the approved-profile path from the pinned Phase 23 set.** Refused on measurement:
   `test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
   would fail the moment 23-08's approved branch commits that document.

The entry is enforced, not asserted:
`test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it` proves by AST that
the module performs no file-read call, imports nothing from either gate or the contracts module,
and carries the approved-profile literal only as an element of a pinned collection - never as a
call argument. `test_the_ancestry_justification_check_fires_on_a_planted_read` plants a read of
that path onto an in-memory copy of the real module and requires the same computation to report
both offences. The day the ancestry module reads the path it names, the allowlist entry fails.

The phase's only human checkpoint remains plan 23-07 Task 3, unperformed.

## Acceptance checks

- **Override 36.** `git grep -n` and `grep -nE` for the five banned tokens over
  `src/hayes_verify/demo1a_profile_ancestry.py` (the only `src/` file this plan touches) printed
  `EXIT=1` before the Task 1 commit. Task 2 touched no `src/` file.
- **Override 27 (`../ems`).** Run after Task 1 and at plan end, each output redirected. Each time
  HEAD read `62a8955dc28d9458cd1167fad314926e057c31fc`, the porcelain 116 lines, sha256
  `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`. No `git diff` named `../ems`.
- **Override 28 and T-23-53.**
  `git diff --quiet 23094e6877a3a12e81c5facfd2c1212563a38d11 -- src/hayes_verify/demo1a_checkpoint_ancestry.py tests/test_demo1a_checkpoint_ancestry.py`
  printed `EXIT=0` after each task; the same over the three C2-approved files printed `EXIT=0`
  after each task.
- **Override 31.** `[]` and `EXIT=0` for every written file after every edit.
- **Override 33.** `[]` and `EXIT=0` after the RED appends; `tests/test_demo1a_phase23_governance.py`
  `10 passed` after each task.
- **Lint.** `ruff check` on each edited `.py` file printed `All checks passed!`. The line-length
  gate's `arrived:` named only `src/hayes_verify/demo1a_reconciliation.py` with `left: []` - the
  carried baseline (override 25).
- **Override 38.** `git diff --quiet 2abee8478d --` over STATE, ROADMAP, REQUIREMENTS, 23-CONTEXT,
  23-RESEARCH and 23-DISCUSSION-LOG printed `EXIT=0`. No `state.*`, `roadmap.*`, `requirements.*`,
  `phase.complete` or `config-set` helper was called.
- **Override 3 and T-23-55.** Every history operation ran in a throwaway repository under
  `tmp_path` through `_throwaway_git`. No commit, branch or tag was created in this repository
  beyond the two task commits. No `git clean`, `reset`, `stash`, `checkout --` or `restore`.

## Deviations from Plan

**1. [Rule 3 - Blocking, escalated] The consumer allowlist is four, not three; two items were
added.**
- **Found during:** Task 2, before any test was written.
- **Issue and resolution:** see § The Task 2 stop above. The executor stopped rather than adjust a
  pinned measured set; the orchestrator's design call added the fourth name and required items 12
  and 13. Derived figures moved from the plan's `13 passed` / `1094` to `15 passed` / `1096`, both
  pre-registered before running and both measured exactly.
- **Commit:** `77e862b498`.

**2. [Disclosure] The stub plugin for Task 1's leg was rewritten once.**
- Its first form returned a fixed all-zero commit id, so the leg failed at its real-answer
  assertion rather than at the neutralised one; a throwaway commit id cannot be known in advance.
  The final form answers its first call for real and ignores its inputs afterwards. Both runs, both
  install lines and the reason are in the RED record. The figure is the same either way.

**3. [Disclosure] Behaviour 4 was strengthened beyond the plan's wording.**
- The plan's fourth behaviour names a Phase 23 directory path and the conditions module. The test
  also plants a Phase 22 directory path and a pinned Phase 22 test path, and then asserts that the
  composed Phase 21 walker, given the same widened pinned set, **does** report the two planning
  directories - so the filter is shown to be what drops them, rather than the walk finding nothing.

**4. [Disclosure] Helpers and additions beyond the plan's named list.**
- Ancestry test file: `_base_files`, `_history` and `_walk`; `SANCTIONED_SUBPROCESS_READERS`.
- Boundary file: `_named_tokens`, `_consuming_modules`, `_approved_path_consumption_offences`,
  `_planted_consumer_modules`, `_SCHEMA_ERRORS_NAME`, and a fourth docstring bullet describing the
  new sweep (the boundary file's Task 2 numstat is `325 0`; the Task 1 docstring line and the two
  wiring entries are its `4 0`).
- The planted gated consumer imports `APPROVED_PROFILE_PATH` alongside `load_approved_profile`, so
  that it is genuinely flagged as a consumer and its exemption is earned by the gate import rather
  than by the predicate never seeing it.
- `CAPABILITY_CONTROL_GATES`'s second gate name is written as two adjacent string literals inside
  parentheses: the single token exceeds the 100-column limit, and `ruff`'s ISC004 rejects the
  unparenthesised form.

**5. [Ordering, hard rule 4]** Each task was committed before its long background run (Task 1
before the DEMO-0 regression, Task 2 before the plan-end glob). No pytest process ran concurrently
with another, and no file was edited while a run was in flight.

## TDD Gate Compliance

- **Task 1:** RED `1 error` (collection, the absent module) -> GREEN `26 passed`; two legs at
  `1 failed, 7 deselected`, each with its install line.
- **Task 2:** test-only. It characterises the real modules at `15 passed`; its RED evidence is its
  three legs, each at `1 failed, 14 deselected`, each with its install line.
- All evidence is taken from pytest's own summary lines in redirected files and quoted in
  `23-RED-OBSERVATIONS.md`. No TAP was synthesized, and no pass/fail was read from a piped exit
  code.

## Known Stubs

None. The approved-profile path is intentionally absent: the ruling is plan 23-07's human
checkpoint and writing the profile is 23-08's, on the approved branch only. The ancestry walker
deliberately ships with no live call - 23-08 pins the ruling commit and runs the live walk. That is
a declared sequencing gap, named in the plan and in T-23-51, not a stub.

## Threat Flags

| Flag | File | Description |
|------|------|-------------|
| (none) | - | No security-relevant surface was introduced beyond the plan's `<threat_model>`: the new module opens no endpoint, reads no file, spawns no process, and touches git only through the Phase 21 walker's four-verb reader. |

The `gate-absent` flag raised at the Task 2 stop (the ancestry module shipping while the sweep that
polices it did not exist) is **cleared**: T-23-50 is now enforced by
`tests/test_demo1a_profile_boundaries.py::test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate`,
`::test_the_consumer_sweep_fires_on_a_planted_consumer` and
`::test_the_consumer_allowlist_is_the_measured_set`, with the ancestry module's exemption itself
enforced by `::test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it` and
`::test_the_ancestry_justification_check_fires_on_a_planted_read`. T-23-51, T-23-52, T-23-53 and
T-23-54 are enforced by the Task 1 tests the register names; T-23-51's live leg over this
repository's own history is 23-08's, since the ruling commit does not yet exist.

## Self-Check

- `src/hayes_verify/demo1a_profile_ancestry.py`, `tests/test_demo1a_profile_ancestry.py`: FOUND.
- Commits `d4772cdac6`, `77e862b498`: FOUND in `git log`.
- Porcelain 265; `tests/test_demo1a_*.py` count 29.
