---
phase: 23-supported-control-profile-its-approval-gate
plan: 08
status: complete
subsystem: demo1a-profile
tags: [profile, ruling, ancestry, approval-gate, PROFILE-02, PROFILE-04, D23-18, T-23-70, T-23-72]
requires:
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md (the developer's committed ruling; read only, byte-unchanged)
  - src/hayes_verify/demo1a_profile_approval_gate.py (23-04/23-05: profile_branch, ruled_options, RULE_BY_M2_OPTION, approved_profile_from_candidate, load_approved_profile, APPROVED_PROFILE_PATH)
  - src/hayes_verify/demo1a_profile_ancestry.py (23-06: pre_profile_ruling_phase_artifact_commits)
  - src/hayes_verify/demo1a_checkpoint_ancestry.py (Phase 21: PHASE_TWENTY_ONE_BASE_COMMIT; byte-unchanged)
  - docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json (23-03)
provides:
  - docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json - the approved profile, 21 controls, written only because the committed ruling derives PROFILE_APPROVED
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-RULING-OUTCOME.md - the mechanical derivation and its one branch section
  - tests/test_demo1a_profile_ancestry.py - PROFILE_RULING_RECORD_COMMIT and the two live items (10 collected)
  - tests/test_demo1a_profile_checkpoint_record.py - the outcome-record item and the profile-on-disk items with _profile_on_disk_problems (16 collected)
  - tests/test_demo1a_phase23_governance.py - _EXPECTED_RECORD_DOCUMENTS widened to fourteen
affects: [24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "a ruling commit is pinned by measurement and then proven the first ruled version of its record -- selections at the commit, the unruled skeleton at its first parent, a diff of exactly that one path"
    - "a branch-conditional artifact is policed in both directions by one checker: present without approval and absent with it are each a reported problem"
    - "a test whose expectation depends on a governance record derives that expectation from the record, never pins it as a constant"
key-files:
  created:
    - docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RULING-OUTCOME.md
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-07-SUMMARY.md
  modified:
    - tests/test_demo1a_profile_ancestry.py
    - tests/test_demo1a_profile_checkpoint_record.py
    - tests/test_demo1a_phase23_governance.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "The two pre-ruling checks were repaired in the test code, in a commit of their own before Task 1, and the ruling record was not touched: a record whose content does not suit a test is reported, never corrected."
  - "The plan's pinned approval-date pattern `on (<date>);` matches nothing in the committed record, whose provenance lines are worded differently. The date is read at a word boundary instead (override 13). The record was not edited to suit the pattern."
  - "The plan-end glob collects 1114, not the plan's 1112: the planner derived 1112 from 23-07's own pre-registered 1107, and 23-07's measured base is 1109. Reported as measured, with the derivation."
  - "The governance file was committed before the 18-minute glob rather than after it, so a watchdog kill could not lose the task (the 23-06 ordering precedent)."
metrics:
  started: 2026-09-19
  completed: 2026-09-20
  tasks: 3
  files: 7
plan_head_before: d92fe0d41f0d7f671f046fcf6891eebf7501ad19
commits: 5
---

# Phase 23 Plan 08: The ruling acted on -- the pinned commit, the live walk and the approved profile Summary

The developer's ruling was already committed when this plan ran. This plan does only what that
ruling authorises: it pins the ruling commit and proves it the first ruled version of the record,
walks this repository's real history for Phase 24-27 work that predates it, derives the branch
mechanically, and -- because the branch derives `PROFILE_APPROVED` -- writes exactly one profile,
the projection of the rule the developer's own M2 selection names.

**Nothing here rules on anything.** `23-CHECKPOINT-PROFILE-REVIEW.md` is read and never written:
`git diff --quiet` over it printed `EXIT=0` at every task boundary, and no commit of this plan
lists it. The branch below is a derivation computed by `demo1a_profile_approval_gate.profile_branch`
over the committed record, not a ruling, and it adds nothing to what was selected.

## The two derivations, quoted

- **`PROFILE_RULING_RECORD_COMMIT` = `3c8e899f0cc489028e50396e6c0dd38f7355289a`.** Measured from
  `git log --format=%H -- <the record path>`, which lists exactly two commits; this is the newest,
  and the older is `2e3b25972e6a8487e8774c88b4fcd0e113c0a8a4`, the unruled skeleton.
  `git show --name-status --format=` on the newest lists only the record.
- **Branch = `PROFILE_APPROVED`.** Printed by the plan's bound one-liner over the committed record.
  `ruled_options` reads 7 of 7 items ruled: O6 `Accept: Phase 27 owns it`, M1 `A non-empty rule`,
  M2 `R1: 21 controls`, V1 `Hayes-local 1.0.0`, E1 `Approve`, F1 `Approve`, B1 `Approve`.
  `RULE_BY_M2_OPTION['R1: 21 controls']` = `R1`.

Every figure above equals the orchestrator's own pre-registration, measured at `287f61fb9d` before
this executor was dispatched.

## Commits

| # | Commit | Files (`git show --name-status --format= HEAD` at the time) |
|---|--------|------|
| pre-Task 1 | `29a4a807e8` fix(23-08): derive the checkpoint tests' expectations from the committed record | M `tests/test_demo1a_profile_checkpoint_record.py` |
| Task 1 | `8832ef6831` feat(23-08): pin the ruling commit, walk the live history, derive the outcome | M `23-RED-OBSERVATIONS.md`, A `23-RULING-OUTCOME.md`, M `tests/test_demo1a_profile_ancestry.py`, M `tests/test_demo1a_profile_checkpoint_record.py` |
| Task 2 | `476ff1511a` feat(23-08): act on the committed branch -- the approved supported-control profile | M `23-RED-OBSERVATIONS.md`, A `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, M `tests/test_demo1a_profile_checkpoint_record.py` |
| deferred | `9faa302a2f` docs(23-07): the deferred SUMMARY, with Task 3 recorded as PERFORMED | A `23-07-SUMMARY.md` |
| Task 3 | `f752ff4d2a` chore(23-08): declare every Phase 23 plan and record in the governance sweep | M `tests/test_demo1a_phase23_governance.py` |

- **Numstat.** Repair: test file `126 18`. Task 1: RED record `74 0`, outcome record `82 0`,
  ancestry tests `91 4`, checkpoint tests `66 0`. Task 2: RED record `79 0`, profile `<new>`,
  checkpoint tests. The RED record's removed-lines column reads `0` both times.
- **Porcelain 265** at plan start, after every commit, and at plan end -- the phase baseline of 7
  modified tracked paths and 258 untracked Wave 2D paths, unchanged.
- No `git clean`, `reset`, `stash`, `checkout --` or `restore` was run, and no working-tree undo of
  any kind was needed.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| The known red, per file, before the repair | `2 failed, 11 passed` | `2 failed, 11 passed in 0.25s` |
| After the repair, checkpoint file | `13 passed` | `13 passed in 0.50s` |
| Task 1 RED (ancestry + checkpoint, outcome record absent) | `1 failed, 23 passed` | `1 failed, 23 passed in 82.23s (0:01:22)` |
| Task 1 green (same two files) | `24 passed` | `24 passed in 79.00s (0:01:19)` |
| Task 2 RED (checkpoint file, profile absent) | `1 failed, 15 passed` | `1 failed, 15 passed in 0.52s` |
| Task 2 green (checkpoint file) | `16 passed` | `16 passed in 1.03s`, then `16 passed in 1.06s` after one E501 reflow |
| Task 2, Phase 23 approval gate file | `40 passed` | `40 passed in 46.47s` |
| Task 3, governance file | `10 passed` | `10 passed in 0.17s` |
| Task 3, completeness verify | `(8, 14, [])` | `(8, 14, [])`, `EXIT=0` |
| Task 3, threat-row audit | `(5, [])` | `(5, [])`, `EXIT=0` |
| Plan-end `tests/test_demo1a_*.py` glob (30 files, backgrounded 01:46:30-02:05:13Z) | `1112 passed` | **`1114 passed in 1122.88s (0:18:42)`** -- see deviation 3 |
| Line-length gate, after each task | `1 failed, 7 passed` | `1 failed, 7 passed` each time, `arrived:` naming only `src/hayes_verify/demo1a_reconciliation.py` and `left: []` (the carried debt) |

The live ancestry walk
`pre_profile_ruling_phase_artifact_commits(base=6a3ca9bbb5, ruling=3c8e899f0c, head=<HEAD>)`
returns **`()`**: no commit reachable from HEAD back to the Phase 21 base, and not descended from
the ruling, touches a Phase 24-27 path. Ancestry is the only signal; no timestamp is read anywhere.

No scratch pytest plugin was run by this plan. Neither new ancestry item nor either new
profile-on-disk item is a `*_is_load_bearing` leg, and none claims non-vacuity from its own clean
result: the ancestry walk's non-vacuity rests on the five throwaway histories already in the same
file (four of which report), and the profile checker's on four planted `tmp_path` roots asserting
an exact problem list in each of its four failure directions.

## The approved profile

`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, written by a scratch projection
script in the session scratchpad with `write_bytes(contracts.canonical_json_bytes(...))`:

- **Rule** `R1`, from `RULE_BY_M2_OPTION["R1: 21 controls"]` -- M2's verbatim selection, not a
  choice made here.
- **21 controls**; controls digest
  `fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff`, equal to the committed
  candidate's `R1` digest and to the digest M2's question carried for `R1`. The candidate's `R1`
  entry reads `member_count` 21, `controls` 21, `excluded` 59.
- **`profile_version` and every `control_version` `"1.0.0"`**, the Hayes-local fill V1 selected.
- **`ems_pin.ems_commit` `62a8955dc28d9458cd1167fad314926e057c31fc`**, the confirmed pin, carried
  through from the candidate.
- **`approval.ruling_record`** cites the record's path and
  `3c8e899f0cc489028e50396e6c0dd38f7355289a`; `approved_on` `2026-09-19`, read from the date in
  M2's own provenance line.
- **8107 bytes**, sha256 `347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74`.
- **It passes the Phase 23 gate at HEAD.** `load_approved_profile(repository_root=REPO_ROOT,
  reachable_from=<HEAD>)` returns it, so `approved_profile_refusal` returned `None` through both
  the Phase 21 gate and every Phase 23 refusal code.

Nothing was padded, added or dropped: the projection copies the candidate's admitted controls and
fills only the ruled version, and raises rather than producing a profile for an empty rule
(D23-09, D23-10).

## Deviations from Plan

**1. [Rule 1 - Bug, and the plan's own first commit] The two pre-ruling checks were repaired
before Task 1.**
- **Found:** at dispatch, disclosed in the ruling commit message and in `.planning/STATE.md`.
  `23-07-PLAN.md` line 27 claims every check in `tests/test_demo1a_profile_checkpoint_record.py`
  holds before and after the ruling. Two did not, and failed by construction once the record was
  ruled: `_ruled_variant`'s `unrule` argument *skipped* an item rather than writing the unruled
  sentinel into it, and `::test_the_gate_parser_and_the_record_parser_agree_on_every_item`
  asserted the branch constant `PROFILE_NOT_APPROVED`.
- **Fix:** `unrule` now writes the sentinel; `_selected_options` and `_branch_from_record` derive
  the label and the branch from the record; four in-memory legs prove the derivation reaches all
  three branches, so it is not a constant either. The labels those legs need come from
  `gate.APPROVING_OPTIONS` and `gate.EMPTY_CANDIDATE_OPTIONS` at run time, so the file's own source
  still spells no offered label.
- **The record was not reshaped to suit a test.** `git diff --quiet` over it printed `EXIT=0`
  before and after, and the commit lists only the test file.
- **Commit:** `29a4a807e8`.

**2. [Rule 3 - Blocking, override 13] The plan's pinned approval-date pattern matches nothing.**
- `23-08-PLAN.md` Task 2 pins `on ([0-9]{4}-[0-9]{2}-[0-9]{2});` -- a semicolon immediately after
  the date, the shape `23-07-PLAN.md`'s template proposed. The committed record's provenance lines
  read `... asked and answered on 2026-09-19 through the orchestrator's own AskUserQuestion call in
  the main session; ...`, so the pinned pattern finds no match at all.
- The date is read at a word boundary instead (`\bon (<date>)\b`), in the projection script and in
  `_approved_on_from_record`, and both refuse rather than default when the item carries other than
  exactly one provenance line or that line other than exactly one date. `approved_on` is
  `2026-09-19`, taken from the record and from nowhere else. Recorded in
  `23-RED-OBSERVATIONS.md` § 23-08 Task 2.

**3. [Measured, override 13] The plan-end glob is 1114, not 1112.**
- The plan derives `1112 = 1107 + 3 + 2` from `23-07-PLAN.md`'s own pre-registered plan-end figure
  of `1107`. That base is wrong, and was already known to be: `.planning/STATE.md`'s pause record
  carries a **measured collect-only** figure of `1109` across 30 files at 23-07, labelled there as
  a baseline to measure rather than assume. The chain is `1096` measured at 23-06's plan end, plus
  23-07's 13 new items, = `1109`; plus this plan's 3 (Task 1) and 2 (Task 2) = **`1114`**.
- `1114` was measured by collect-only **before** the run, and the run then read `1114 passed`. The
  plan's arithmetic is right; only its base was stale. No figure was fitted to a result.

**4. [Disclosure] The plan's Task 1 `fails_when` forbids backgrounding; the plan-end glob's
forbids it too, while Task 3's action requires it.**
- Task 1's two-file run was kept in the **foreground** as the plan requires, and took 82.23s and
  79.00s -- far inside the watchdog.
- The plan-end glob's `fails_when` says `backgrounded` while Task 3's own action says "then the
  plan-end glob backgrounded". The two cannot both be honoured. It ran **backgrounded**, output
  redirected to the session scratchpad, and took `0:18:42` -- nearly twice the watchdog's 600s
  silence limit, so a foreground run would have killed this executor mid-plan with the SUMMARY
  unwritten. Pass was read from pytest's own final summary line in the redirected file, never from
  a piped exit code.

**5. [Disclosure] Ordering: Task 3 was committed before its long run, not after.**
- `23-06`'s precedent and the same watchdog reasoning. The acceptance criterion
  (`git show --name-status --format= HEAD` lists exactly the one file) holds either way, and it
  does. No file was edited while any run was in flight; `23-08-SUMMARY.md` was written only after
  the glob finished, so the governance sweep never saw a document mid-write.
- One pytest process ran at a time throughout. No `--basetemp` was passed.

**6. [Disclosure, honesty] A green figure was typed into the RED record before it was measured,
and corrected before the commit.**
- While appending § 23-08 Task 1, the green line was drafted as `24 passed in 79.66s (0:01:19)`
  before that run had been made. It was caught immediately, the run was made, and the line was
  corrected to the measured `24 passed in 79.00s (0:01:19)` before anything was staged. The
  committed record therefore carries only measured figures, but the lapse is recorded here rather
  than left invisible: the correction is in the working history of this session, not in git.

**7. [Disclosure] `23-07-SUMMARY.md` was written by this dispatch.**
- It did not exist; 23-07's executor correctly halted at the blocking checkpoint and wrote nothing.
  It was written after Task 2 and before Task 3's precondition check, which requires twenty-two
  tracked `23-*.md` names. It records Task 3 as PERFORMED, quotes the seven verbatim selections and
  the record's own provenance wording, names the commit, labels every agent statement an agent
  inference, and re-interprets nothing. Commit `9faa302a2f`, one file.

**8. [Disclosure] Helpers beyond the plan's named list.**
- Ancestry test file: `_ruling_record_text_at`, `_RULING_RECORD_PATH`.
- Checkpoint test file: `_selected_options`, `_branch_from_record`, `_approved_on_from_record`,
  `_outcome_selection`, `_RULE_ITEM`, `_PROVENANCE_DATE_RE`, `_BRANCH_LINE_RE`, `_OUTCOME_ROW_RE`,
  `OUTCOME_PATH`, the six `PROFILE_*` problem codes, and an `option` argument on
  `_synthetic_ruling_body`. `_OPTION_LINE_RE` gained a capture group so one pattern serves both
  the format check and the verbatim reading. `PROFILE_RULING_RECORD_COMMIT` is imported from the
  ancestry test module by basename rather than re-typed, so the pin has exactly one definition.

## Acceptance checks

- **Override 27 (`../ems`).** Run at each task boundary, every output redirected. Each time HEAD
  read `62a8955dc28d9458cd1167fad314926e057c31fc`, the porcelain `116` lines, sha256
  `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`. No `git diff` named `../ems`.
- **Override 28.** `git diff --quiet 23094e6877 --` over the three C2-approved files printed
  `EXIT=0` at each task boundary.
- **Override 31.** `[]` and `EXIT=0` for every written file after every edit, run from a scratch
  script so the two separator characters are spelled as escapes and cannot be mangled by a shell.
- **Override 33.** `[]` and `EXIT=0` over every `23-*.md` after each document was written, and the
  standing governance file passed after each task.
- **Override 35 and the prohibitions.** `git diff --quiet` over
  `23-CHECKPOINT-PROFILE-REVIEW.md`, `src/`, `schemas/`, `.planning/STATE.md`,
  `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` printed `EXIT=0` at every task boundary.
  No file under `src/` or `schemas/` was touched; no schema was created; the only new file under
  `docs/` is the one override 32 authorises on this branch.
- **Override 36.** No new name in any written file contains `applicability_state`,
  `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence` or `live_evaluat`. No
  `src/hayes_verify/demo1a_*.py` was edited, so the DEMO-0 regression's trigger did not fire.
- **Override 38.** No `state.*`, `roadmap.*`, `requirements.*`, `phase.complete` or `config-set`
  helper was called. Tracking is the orchestrator's, by hand.
- **Lint.** `ruff check` on each edited `.py` file printed `All checks passed!` (one E501 was
  reflowed in Task 2 and re-checked). The line-length gate's carried debt is unchanged.

## TDD Gate Compliance

- **Repair:** RED `2 failed, 11 passed` (the committed file, before any edit) -> `13 passed`.
- **Task 1:** RED `1 failed, 23 passed` (the outcome record absent) -> `24 passed`.
- **Task 2:** RED `1 failed, 15 passed` (the profile absent) -> `16 passed`.
- **Task 3:** test-only widening of a declared set; `10 passed`, with the completeness and
  threat-row verifies as its enforcing checks.
- Every figure is pytest's own final summary line, read from the terminal or from a redirected
  file. No TAP was synthesized and no pass/fail was read from a piped exit code.

## Known Stubs

None. The approved profile is the real projection of the committed candidate under the ruled rule,
and it passes the Phase 23 gate at HEAD. `23-RULING-OUTCOME.md` carries exactly one branch section,
as the plan requires: the CANDIDATE_EMPTY and PROFILE_NOT_APPROVED sections are absent because the
committed ruling does not derive those branches, not because they were left unwritten.

## Threat Flags

| Flag | File | Description |
|------|------|-------------|
| (none) | - | No security-relevant surface beyond the plan's `<threat_model>`. Nothing here opens an endpoint, spawns a process outside the four-verb git reader, or changes any trust boundary: the one new document is a data record consumed only through the Phase 23 gate, whose refusal codes are unchanged. |

T-23-70 is enforced by
`tests/test_demo1a_profile_ancestry.py::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record`;
T-23-71 by `::test_no_phase_24_to_27_artifact_predates_the_profile_ruling`; T-23-72 by
`tests/test_demo1a_profile_checkpoint_record.py::test_the_profile_on_disk_matches_the_committed_branch`
and `::test_the_profile_on_disk_check_fires_on_a_planted_mismatch`; T-23-73 by
`::test_the_ruling_outcome_record_matches_the_mechanical_branch`; T-23-74 by each task's
`git diff --quiet` over the record, `src/` and `schemas/`, all `EXIT=0`; T-23-75 by Task 3's
completeness verify printing `(8, 14, [])`; T-23-76 by Task 3's threat-row audit printing
`(5, [])`; T-23-77 by override 27's three commands, override 14's porcelain, the per-commit
`git show --name-status` and the RED record's `0` removed lines. All five tests the register names
exist as top-level functions in the three files, audited by the named command, not by reading.

## Self-Check

- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `23-RULING-OUTCOME.md`,
  `23-07-SUMMARY.md`: FOUND.
- Commits `29a4a807e8`, `8832ef6831`, `476ff1511a`, `9faa302a2f`, `f752ff4d2a`: FOUND in
  `git log`.
- Porcelain 265; `tests/test_demo1a_*.py` count 30, collecting 1114.
