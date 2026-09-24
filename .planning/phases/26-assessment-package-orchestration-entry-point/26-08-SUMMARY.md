---
phase: 26-assessment-package-orchestration-entry-point
plan: 08
subsystem: assessment-package writer
tags: [package-01, gap-closure, confinement, link-walk, refusal-vocabulary, wr-02, wr-03]
requires: [26-07]
provides:
  - "_confined_target: a one-level os.readlink walk; PATH_LINK_CYCLE fires only on a real resolution cycle (winerror 1921 or ELOOP from os.stat, or a repeated link lstat identity within one segment)"
  - "PATH_LINK_HOP_LIMIT counted per link followed, across the whole walk"
  - "A case-variant root pin with a case-sensitive-containment discriminator (WR-02)"
affects: [26-12]
tech-stack:
  added: []
  patterns:
    - "Follow a link one level at a time with lexical normpath; confirm containment on the realpath of every hop's target"
key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_assessment_package_writer.py
    - tests/test_demo1a_assessment_package_writer.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "The location is realpath-normalised and confirmed after each segment's links, not only once after the last segment. The next segment is then joined onto a resolved directory."
  - "An os.readlink OSError is not given its own refusal. seal_package's 26-07 guard still maps it to PACKAGE_WRITE_FAILED."
  - "test_a_two_hop_traversal_of_a_cycle_pair_is_accepted keeps its name, because T-26-08 cites it. Its docstring now says the construct is a link pair."
metrics:
  duration: "about 20 minutes"
  completed: 2026-09-24
  tasks: 2
  files: 3
---

# Phase 26 Plan 08: Real-cycle link walk and case-variant root pin (WR-03, WR-02) Summary

The writer's confinement walk now follows links one level at a time, with `os.readlink` and lexical
normalisation. It refuses `PATH_LINK_CYCLE` only on a real resolution cycle, which means one of:

- `os.stat` on the link failing with winerror 1921 or `ELOOP`;
- the link's own `lstat` identity repeating inside one segment's chain.

A dangling link is `PATH_LINK_UNRESOLVABLE`. The hop limit counts every link followed. A finite path
through a two-node link pair is accepted at 3 hops and refused `PATH_LINK_HOP_LIMIT` at 40, where it
used to be called a cycle. The case-variant root leg that PACKAGE-01 names is pinned, and a
monkeypatched case-sensitive containment check proves the pin discriminates.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `6606dac0e9` | test(26-08): RED - real mutual cycles, link-pair hops, per-link hop count, case-variant root |
| 2 (GREEN) | `091a516e52` | fix(26-08): GREEN - one-level link walk with real-cycle detection and per-link hops |

## RED (Task 1)

The writer test file collected 30 tests before this plan and 34 after it.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py

    6 failed, 28 passed in 0.89s

The failing set was exactly the six the plan names:

- `test_a_junction_cycle_is_refused_as_path_link_cycle`: `AssertionError: assert 'PATH_LINK_UNRESOLVABLE' == 'PATH_LINK_CYCLE'`
- `test_a_symlink_cycle_is_refused_as_path_link_cycle`: `AssertionError: assert 'PATH_LINK_UNRESOLVABLE' == 'PATH_LINK_CYCLE'`
- `test_a_self_referential_symlink_is_refused_as_path_link_cycle`: `AssertionError: assert 'PATH_LINK_UNRESOLVABLE' == 'PATH_LINK_CYCLE'`
- `test_a_three_hop_traversal_of_a_link_pair_is_accepted`: `PackageSealRefusedError: PATH_LINK_CYCLE: cycle detected at <tmp>\confined_root\node_a\link`
- `test_a_forty_hop_traversal_of_a_link_pair_is_refused_as_path_link_hop_limit`: `AssertionError: assert 'PATH_LINK_CYCLE' == 'PATH_LINK_HOP_LIMIT'`
- `test_the_hop_limit_counts_each_link_followed_not_each_segment`: `Failed: DID NOT RAISE <class 'hayes_verify.demo1a_assessment_package_writer.PackageSealRefusedError'>`

Three new tests passed at RED, as the plan predicts:

- the dangling-link test, because a missing target already mapped to `PATH_LINK_UNRESOLVABLE`;
- the case-variant pin, because realpath returns the on-disk case;
- its discriminator, which proves the pin would fail under a case-sensitive containment check.

The ledger section `## 26-08 Task 1` records each assertion with its grounding in measured facts 1 to 4.
After the edit, a grep for the removed test's definition in the test file counts 0.

## GREEN (Task 2)

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py tests/test_demo1a_run_entrypoint.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py

    78 passed, 1 skipped in 81.23s (0:01:21)

Per file:

- writer: 34 passed. It was re-run as `34 passed in 1.46s` on the final bytes, after a
  docstring-only re-wrap.
- entry point: 19 passed, 1 skipped. The skip is the existing root-commit skip at
  `tests/test_demo1a_run_entrypoint.py:209`.
- phase-26 governance: 17 passed
- phase governance (`tests/test_demo1a_phase_governance.py`): 8 passed

`SEAL_REFUSAL_CODES` still holds 8 codes: `PATH_TRAVERSAL_SEGMENT`, `PATH_OUTSIDE_ROOT`,
`PATH_LINK_CYCLE`, `PATH_LINK_HOP_LIMIT`, `PATH_LINK_UNRESOLVABLE`, `PACKAGE_ALREADY_SEALED`,
`PACKAGE_SCHEMA_INVALID` and `PACKAGE_WRITE_FAILED`. `_MAX_LINK_HOPS` is still 8. 26-07's publish
path (`mkstemp`, fsync, `os.link`, `PACKAGE_WRITE_FAILED`) was not touched, and all of its tests pass.

The line-length gate:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py

    2 failed, 6 passed in 2.05s

It showed the same result before this plan: `2 failed, 6 passed in 1.56s`. The failing ids are the
same known pair, `test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`. Neither output names a file this plan edits.

The linter reported `All checks passed!` for both edited files. All three edited files hold 0 CR
bytes. The ledger gained two sections, of 75 and 62 added lines, with 0 deleted lines. Its
39569-byte reviewed prefix hashes to
`97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a` before and after each append.

## Rename map (T-26-12, T-26-86)

`26-02-PLAN.md`'s T-26-12 row cites
`test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable`. That test is
removed. It is succeeded by:

- `test_a_self_referential_symlink_is_refused_as_path_link_cycle`, for the self-referential shape.
  This shape is a real cycle (winerror 1921).
- `test_a_dangling_symlink_to_a_missing_target_is_refused_as_path_link_unresolvable`, for the
  dangling shape (winerror 2).

The rename map for the other cited names:

- T-26-08 and T-26-09 keep `test_a_junction_cycle_is_refused_as_path_link_cycle` and
  `test_a_symlink_cycle_is_refused_as_path_link_cycle`. Their bodies now build real mutual cycles,
  with no hop parametrisation, so each collects one test instead of two.
- T-26-08's positive control, `test_a_two_hop_traversal_of_a_cycle_pair_is_accepted`, keeps its
  name.
- The helper `_two_node_cycle` is renamed `_two_node_link_pair`.

## Deviations from Plan

**1. [Documentation] The test module's docstring and the two-hop test's docstring are corrected**

- **Found during:** Task 1.
- **Issue:** The test file's module docstring said the cycle refusal fires from 3 hops. The two-hop
  test's docstring called the pair a cycle. After this plan, both statements are false.
- **Fix:** Both docstrings now describe a link pair versus a real cycle. The test name is unchanged.
- **Commit:** `6606dac0e9`.

**2. [Test structure] A small shared helper and two extra assertions**

- `_case_variant_root(tmp_path)` builds the root and its upper-cased variant, and asserts that
  they differ. The case-variant test and its discriminator both use it.
- The case-variant test also asserts that the outside sibling stays empty.
- The per-link hop test also asserts that the second seal's file exists under `real`. It uses the
  fresh leaf name `second.json`.
- **Commit:** `6606dac0e9`.

**3. [Interpretation] Where the post-loop normalisation happens**

- The plan's step 4 says "after the loop". This is applied after each segment's link loop, so every
  later segment is joined onto a realpath-resolved, confirmed directory. A final confinement check
  after all segments remains.
- **Commit:** `091a516e52`.

**4. [Rule 3 - Lint] A docstring line was over the length limit**

- The reflowed module docstring briefly carried an E501 line. It was re-wrapped in the same task.
- That re-wrap changed only the docstring. It landed while the four-file run was in flight, so
  the writer file was re-run on the final bytes (34 passed).
- **Commit:** `091a516e52`.

No other deviations. The format checker reports formatting differences in the test file. They
include lines that existed before this plan, and formatting was not applied: the lint contract is
the linter check plus the line-length gate. `os.readlink` failures still surface as
`PACKAGE_WRITE_FAILED` through 26-07's guard in `seal_package`, and are not given their own code.

## Threat register

Each row, with the test that covers it:

- T-26-80: `test_a_junction_cycle_is_refused_as_path_link_cycle`
- T-26-81: `test_a_symlink_cycle_is_refused_as_path_link_cycle` and
  `test_a_self_referential_symlink_is_refused_as_path_link_cycle`
- T-26-82: `test_a_three_hop_traversal_of_a_link_pair_is_accepted` and
  `test_a_forty_hop_traversal_of_a_link_pair_is_refused_as_path_link_hop_limit`
- T-26-83: `test_the_hop_limit_counts_each_link_followed_not_each_segment`
- T-26-84: `test_a_dangling_symlink_to_a_missing_target_is_refused_as_path_link_unresolvable`
- T-26-85: `test_a_case_variant_root_confines_a_junction_to_the_on_disk_root`, with its
  discriminator `test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check`

All of these tests exist and pass. T-26-86 stays accepted, and the rename map above records the
successors. T-26-87's sweep, `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`,
passes.

## Known Stubs

None.

## Self-Check: PASSED

- Both task commits exist on the branch: `6606dac0e9` and `091a516e52`.
- The three modified files are present.
