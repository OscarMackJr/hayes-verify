# Phase 45 Plan 06: measure-record --phase and the phase gate Summary

`measure-record` gains one additive `--phase` argument (default "40") and the phase gate ran clean outside the 13 `EXPECTED_FAILED_IDS`; the code-final commit is declared.

## Result

- N0 = 268 (porcelain count), unchanged after the task commit.
- Task 1 commit: `feat(45-06): measure-record --phase, default 40 (D45-11)` (see `git log`; this is the code-final commit).
- **Code-final commit: b9a02e0eb11cab02be3bd7fbd4e39cc8b165757d**
- Plan 45-07's `FROZEN_COMMIT` must equal this commit in `src`, `tests`, `scripts`, `schemas` and `docs`; any later change there voids the measurement.

## Task 1

- `scripts/suite_shard_tools.py`: `measurement_record(..., phase="40")`, `"phase": phase`, `phase=args.phase` in `_cmd_measure_record`, `p_rec.add_argument("--phase", default="40")`. `git diff HEAD~1 HEAD --numstat` shows `4 3` (3 removed lines: the signature, the call-arguments line, the literal). `grep -c EXPECTED_FAILED_IDS` over that diff prints 0.
- `tests/test_suite_shard_six_tools.py`: `test_measure_record_phase_flag_defaults_to_40` (no flag and `--phase 40` byte-identical; `--phase 45` differs only in `phase`).
- `tests/suite_estimates.json`: estimate for the six_tools file refreshed to the single-file run: `26 passed in 8.92s`. (The previous entry read `15 passed in 10.59s`; the file had grown.)
- `git show --name-status --format= HEAD` lists exactly the three paths. Ruff check passes on both files (`ruff format --check` reports pre-existing differences in both files, untouched).
- Verify run (six_tools + six_measurement), verbatim: `44 passed in 26.35s`. Single-file run: `26 passed in 8.92s`.

## Task 2: the phase gate (outputs under the p45-06 scratchpad)

Run (a), all 39 `tests/test_run_service_*.py` (includes `test_run_service_retained_gaps.py` and `test_run_service_retained_gaps_two.py`):
`1339 passed in 480.20s (0:08:00)`

Run (b), 31 `tests/test_demo0_*.py` + `test_demo3_seam_isolation.py`, `test_demo2_layer_confinement.py`, `test_demo1b_phase30_governance.py`, with `-rA`:
`4 failed, 1150 passed in 3937.47s (1:05:37)`
Failures: `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`, `test_demo0_summary.py::test_a_stale_provenance_value_is_detected`, `test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`, `test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`. All four are members of `EXPECTED_FAILED_IDS`.

Run (c), lint line-length, shard partition/completeness/bound/signed-list, demo3 debt suite measurement/pins, demo1a profile boundaries, aa4 suite offline:
`144 passed in 80.81s (0:01:20)`

Compare script output, verbatim:

```
a final: ['1339 passed in 480.20s (0:08:00)']
b final: ['4 failed, 1150 passed in 3937.47s (1:05:37)']
c final: ['144 passed in 80.81s (0:01:20)']
UNEXPECTED []
ERRORS []
```

Preconditions (taken after the runs): process count `0`, porcelain `268`, `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` `EXIT=0`, conftest/`__init__` listing count `0`, `.pytest-temp` walked: `dangling 0`.

`git diff --quiet -- src tests scripts schemas docs` prints EXIT=1 in this working tree, solely because of four pre-existing, unrelated Wave 2D modifications that were already ` M` in the session-start status: `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`, `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`, `tests/demo3_run_request_draft.py`. Tracked content at the commit is unchanged by this plan beyond the three Task 1 paths (`git diff HEAD~1 HEAD -- docs schemas src` is empty).

## Deviations from Plan

None. No STATE.md, ROADMAP.md or REQUIREMENTS.md edits.

## Self-Check: PASSED
