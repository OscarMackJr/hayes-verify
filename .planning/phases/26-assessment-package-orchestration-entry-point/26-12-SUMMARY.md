---
phase: 26-assessment-package-orchestration-entry-point
plan: 12
subsystem: demo1a-assessment-package
tags: [golden, determinism, disclosure, WR-08, WR-01, gap-closure]
requires:
  - "26-07: the hard-link publish in the package writer"
  - "26-11: fixture_evidence_recorded_at_utc, the committer-instant evidence derivation"
provides:
  - "_pinned_fixture_commit_clock: a context-scoped author/committer clock and identity pin for Phase 26 fixture rebuilds"
  - "A four-pointer golden reproduction strip that compares the target identity binding"
  - "PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED in every real package's known_limitations"
  - "Three phase-26 goldens with reproducible target commit SHAs"
affects:
  - tests/test_demo1a_golden_package_sweep_coverage.py
  - src/hayes_verify/demo1a_run_entrypoint.py
  - tests/fixtures/demo1a/golden/phase26-*
tech-stack:
  added: []
  patterns:
    - "Pin a helper's environment by replacing the module attribute its caller resolves at call time, inside a MonkeyPatch context, never ambient environment variables"
key-files:
  created: []
  modified:
    - tests/test_demo1a_golden_package_sweep_coverage.py
    - src/hayes_verify/demo1a_run_entrypoint.py
    - tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json
    - tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json
    - tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "The fixture commit-clock pin is scoped to the Phase 26 golden file's own context manager; the shared builder is not edited."
  - "The directory-swap residual is disclosed from _BASE_KNOWN_LIMITATIONS, so every real package carries it; the golden-only os.replace statement is removed."
metrics:
  duration: "about 43 minutes (13:15 to 13:58 local)"
  completed: 2026-09-24
  tasks: 3
  files: 6
---

# Phase 26 Plan 12: Pinned fixture commit clock, the four-pointer golden strip, and the seal directory-swap disclosure

The Phase 26 goldens now pin the target commit they were bound to. Fixture rebuilds commit under a
context-scoped author/committer clock and identity, so the two target-identity pointers are
compared instead of stripped. Every real package now discloses the seal's directory-swap residual
from `_BASE_KNOWN_LIMITATIONS`, and no golden still carries the stale `os.replace` statement.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | `77e926b43b` | test(26-12): RED - pinned fixture commit clock, its scope, the four-pointer strip, the seal disclosures (WR-08, WR-01) |
| 2 | `0a39f236be` | fix(26-12): GREEN - scoped fixture commit-clock pin, four-pointer strip, base seal disclosure (WR-08, WR-01) |
| 3 | `49dace57dd` | test(26-12): regenerate the three phase-26 goldens under the pinned fixture commit clock (WR-08, WR-01) |

## What changed

- **`_pinned_fixture_commit_clock(*, epoch=1790121600)`**, in the golden test file. Inside a
  MonkeyPatch context it replaces `test_demo1a_readonly_proof._allowlisted_git_env` with a wrapper.
  The wrapper adds `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE` = `@<epoch> +0000`, and the author and
  committer name and email (`Throwaway Author`, `throwaway@example.invalid`). The docstring records
  why the pin is scoped here and why ambient variables cannot pin anything.
- **`_golden_fixture_seams`** takes the evidence instant from
  `entrypoint.fixture_evidence_recorded_at_utc`, and fails loudly on `None`.
  `_FIXED_GOLDEN_RECORDED_AT_UTC` is deleted.
- **The reproduction test** rebuilds every scenario inside the pin.
- **`_GOLDEN_REPRODUCTION_IGNORED_POINTERS`** is D3's three plus `/run_manifest/hayes_commit`.
- **`_BASE_KNOWN_LIMITATIONS`** gains `PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED`. It cites
  T-26-21, T-26-78 and plan 26-07.

## Counted pins moved

Each RED was observed at the old value, before the change (ledger, `## 26-12 Task 1`):

| Pin | Old | New | RED at the old value |
|-----|-----|-----|----------------------|
| `_GOLDEN_REPRODUCTION_IGNORED_POINTERS` | 6 | 4 | `Extra items in the left set: '/target_binding/target_contract/repository/commit_sha' '/target_binding/target_contract_sha256'` |
| `_PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS` | 2 | 1 | `Left contains one more item: 'PACKAGE_SEAL_TOCTOU_RESIDUAL_ACCEPTED'` |
| `_BASE_KNOWN_LIMITATIONS` | 1 | 2 | `assert 'PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED' in ('FIXTURE_EVIDENCE_ONLY',)` |

These did not move: `EXPECTED_GOLDEN_FILES` at 4, golden directories at 4, the phase-26 fixture
file count at 3, D3 at 3, and `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` at 24.

## Test evidence

Golden file collected count: 6 before, 13 after.

- **RED (Task 1):** 6 failed, 7 passed. The failing set was exactly the six planned REDs: three
  `NameError: name '_pinned_fixture_commit_clock' is not defined`, plus the three count REDs
  above. The LF test passed.
- **Task 2:** 2 failed, 48 passed, 1 skipped. The golden file had 11 passed and 2 failed. The
  failures were the stale-golden reproduction and the committed-golden leg of the disclosure test.
  The entry-point file had 37 passed and 1 skipped, of 38.
- **Task 3 verify command:** 2 failed, 73 passed. Per file: golden 13/13, phase-26 governance
  17/17, credential sweep 29/29, phase governance 8/8. The line-length gate had 6 passed and 2
  failed.

The command:

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py tests/test_aa4_suite_credential_sweep.py tests/test_demo1a_phase_governance.py tests/test_lint_line_length_regression.py

**Line-length gate.** Before the first edit and after Task 3 it failed on the same two ids:
`test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`. No file this plan edits is named in the
output. The linter reported `All checks passed!` for the two edited Python files.

## Goldens regenerated

| Golden | Bytes old -> new | sha256 old | sha256 new | Leaf commit bound |
|--------|------------------|------------|------------|-------------------|
| `phase26-fixture-repository-run` | 40438 -> 40536 | `b2788129…4edd31` | `b31a0b1b68f2c739c5c8bd0f292f2419049e19e79407906ba733172bc44cbc20` | `f5dcee48…` -> `395b6eb86e2ff50a47531ab76d7629d596c8c148` |
| `phase26-substituted-repository-run` | 39330 -> 39428 | `e7ed4b47…2b8d49c` | `1793448e9ed4509191e41571d93fffc432b1e0b344a4d4e1a0f9116e4fc97aa8` | `12d3adb7…` -> `83bb900f7166c2f9005500db6f1f51601209f8be` |
| `phase26-target-not-registered-refusal` | 11903 -> 12001 | `a47dcff2…970b01295` | `eda601d4edfaab9ada1833bacb26f88a99ad82f58c41e38cbec4f9412cbb6ba8` | `5dead06e…` -> `395b6eb86e2ff50a47531ab76d7629d596c8c148` |

The ledger's `## 26-12 Task 3` section carries the full old digests.

- **What differs.** A pointer-level diff against the saved bytes found only four kinds of change:
  the `known_limitations` entries, `/run_manifest/hayes_commit`, `/run_manifest/run_id`, and the
  two target identity pointers.
- **Evidence timestamps.** Every evidence `recorded_at_utc` in the two positive goldens reads
  `2026-09-23T00:00:00Z`. The refusal golden has no evidence records.
- **Line endings.** All four goldens are LF with exactly one trailing newline, and
  `git check-attr text` reports `unset`. The Phase 21 golden has no diff.
- **Refusal golden's commit.** The refusal golden is built over the fixture recipe, so it now binds
  the same leaf as the fixture-run golden. Under the old unpinned clock the two leaves differed.

## known_limitations codes: a real package versus a golden

- **A real package** (what `run_assessment` returns, before the golden amendment):
  `FIXTURE_EVIDENCE_ONLY`, `PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED`. A refused run also
  carries its stage refusal, for example `TARGET_REPOSITORY_NOT_REGISTERED`.
- **A golden:** the same codes followed by `FIXTURE_RUN_NOT_A_REAL_ASSESSMENT`.

## Blast radius: other phases' pinned figures did not move

The golden file ran first, then the ten files that own or import the shared throwaway builder, all
in one session. A leaked pin would therefore have reached every later file. The files:
`profile_consumption_gate`, `readonly_proof`, `checkpoint_ancestry`, `profile_ancestry`,
`profile_approval_gate`, `target_resolution`, `evidence_acquisition`,
`repository_evidence_provider`, `applicability_resolution` and `run_entrypoint`, each
`tests/test_demo1a_*.py`.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p no:randomly -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_profile_consumption_gate.py tests/test_demo1a_readonly_proof.py tests/test_demo1a_checkpoint_ancestry.py tests/test_demo1a_profile_ancestry.py tests/test_demo1a_profile_approval_gate.py tests/test_demo1a_target_resolution.py tests/test_demo1a_evidence_acquisition.py tests/test_demo1a_repository_evidence_provider.py tests/test_demo1a_applicability_resolution.py tests/test_demo1a_run_entrypoint.py

    594 passed, 1 skipped in 1252.44s (0:20:52)

Per file:

| File | Passed | Skipped |
|------|--------|---------|
| golden | 13 | 0 |
| `profile_consumption_gate` | 27 | 0 |
| `readonly_proof` | 33 | 0 |
| `checkpoint_ancestry` | 24 | 0 |
| `profile_ancestry` | 25 | 0 |
| `profile_approval_gate` | 51 | 0 |
| `target_resolution` | 21 | 0 |
| `evidence_acquisition` | 45 | 0 |
| `repository_evidence_provider` | 23 | 0 |
| `applicability_resolution` | 295 | 0 |
| `run_entrypoint` | 37 | 1 |

The run_entrypoint skip is the existing root-commit skip.

`git diff --quiet` over those ten files, against the plan's starting commit `5812877447`, exits 0.
`test_the_pinned_commit_clock_is_scoped_to_its_context` proves that the original function object is
restored on exit, and that its output carries no `GIT_*_DATE` key.

## Porcelain

Measured before the first edit: 265 entries, untracked included. The full listing was saved to the
session scratchpad. Before the Task 3 commit, the only new entries were the three goldens. After the
Task 3 commit it read 265 again.

## Side observation (measured fact 7), not acted on

`tests/test_demo1a_checkpoint_ancestry.py::test_ancestry_not_timestamps_decides_predating` sets
`GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE` through `monkeypatch.setenv`. `_allowlisted_git_env`
rebuilds the child environment from an allowlist that admits neither, so those values never reach
git. The test's "2030" and "2001" commits therefore carry real-clock dates, and its dating leg is
vacuous.

That finding comes from reading the code, not from running a date probe. The test passed in the
blast-radius run above, because it asserts graph position. The file was not edited (T-26-124,
accepted). Whether to fix it is the owning phase's call.

## Deviations from Plan

### Adaptations to the current source

**1. [Rule 3 - Blocking] Regeneration scratch roots shortened for Windows MAX_PATH**
- **Found during:** Task 3
- **Issue:** The first regeneration run failed before writing any golden. Git reported
  `unable to write file .git/objects/...: Filename too long`, because the long session-scratchpad
  prefix plus `phase26-...-fixtures/demo1a-fixture-repository/.git/objects/..` exceeded the path
  limit.
- **Fix:** The scratch script's fixture and run roots were renamed to `f0`/`r0`, `f1`/`r1` and
  `f2`/`r2`, under a short `g*` temporary directory. Builder inputs are otherwise identical. The
  script lives in the scratchpad and is not committed.
- **Commit:** none; the script is not tracked.

**2. [Rule 2 - Correctness] The LF test asserts it sees exactly 3 goldens**
- **Found during:** Task 1
- **Issue:** The test derives its file list by filtering `EXPECTED_GOLDEN_FILES`. An empty filter
  result would have passed the test without checking anything.
- **Fix:** The test first asserts that the filtered tuple holds exactly 3 entries.
- **Commit:** `77e926b43b`

**3. [Adaptation] The new limitation's comment cites T-26-78 as well as T-26-21 and plan 26-07**
- **Reason:** 26-07-PLAN.md's threat register names the narrowed window "re-confirmation to
  exclusive create" as T-26-78, in T-26-21's lineage. The statement text makes exactly the plan's
  four assertions.

**4. [Adaptation] The plan's premise on the evidence instant was already true at HEAD**
- **Reason:** The plan assumed the golden builders injected a constant evidence instant. They did,
  so Task 2 replaced it exactly as written. The resulting instants equal the old constant, so no
  evidence record in any golden changed.

**5. [Environment] Git Bash crashed with the `add_item ... errno 1` fork error three times**
- **Reason:** One ledger append, one staging command and one background run were affected. Each
  time the state was re-checked; nothing had been written or committed, and the command was re-run.

No other deviations. The plan's `files_modified` list was followed exactly. No state or roadmap
helper was run, and ROADMAP.md, REQUIREMENTS.md and STATE.md were not touched.

## Threat register

| Threat | Enforcing check |
|--------|-----------------|
| T-26-117 | `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` and `test_the_golden_reproduction_ignores_exactly_four_pointers`, both passing |
| T-26-118 | `test_the_phase_twenty_six_fixture_rebuild_is_deterministic_under_the_pinned_commit_clock`, including its different-epoch leg, passing |
| T-26-119 | `test_the_pinned_commit_clock_is_scoped_to_its_context`, passing; the porcelain comparison and the blast-radius run above |
| T-26-120 | `test_the_base_limitations_disclose_the_seal_directory_swap_residual`, `test_the_golden_only_limitation_tuple_holds_exactly_one_entry` and `test_every_real_package_discloses_the_seal_directory_swap_residual`, all passing |
| T-26-121 | Regeneration went only through `_GOLDEN_SCENARIO_BUILDERS`; the reproduction test passes |
| T-26-122 | `test_every_phase_twenty_six_golden_is_lf_and_ends_with_one_newline`, passing |
| T-26-123 | The credential sweep file, 29/29 in the Task 3 run |
| T-26-124 | Accepted; recorded above |
| T-26-125 | The phase-26 governance file, 17/17 after each ledger append |

## Known Stubs

None.

## Self-Check: PASSED

- All six modified files exist.
- Commits `77e926b43b`, `0a39f236be` and `49dace57dd` exist on `planning/aa4-d8-milestone`.
