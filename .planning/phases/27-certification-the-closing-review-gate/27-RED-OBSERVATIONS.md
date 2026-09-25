# Phase 27 RED Observations

This is Phase 27's append-only RED ledger. Sections are appended at the end only, and are never
edited after they are committed (CLAUDE.md's threat-model rule; standing hazard H8). Every command
recorded in this ledger is spelled in the bound form: `./.venv/Scripts/python.exe`, never bare
`python` or `pytest` (H1, T-1-28).

## 27-01 Task 1 -- DI-25-01 and DI-25-02 pinned-read controls, RED

**Dated:** 2026-09-25 (UTC).

### Baselines recorded before this task's edit

- `git status --porcelain | wc -l` -> `265`.
- `tasklist //NH` filtered for a `python.exe` image -> none found (no python process running).
- `evidence/` -> absent.
- `git config --get core.autocrlf` -> `false` (the repository-local drift DI-25-01/DI-25-02's root
  cause; a repository-local override of the system-wide `true`).
- `HEAD` -> `030feb48b5fc0f8f1b971afd5300943a5f7a6b03`.

### Design decision 1, verbatim in substance (root cause, measured by the planner 2026-09-25 at HEAD `a7e177e9d7`)

- `git config --get core.autocrlf` reads `false` (a repository-local override of the system-wide
  `true`; `27-RESEARCH.md` SS DI-25-01 root cause dates the change to between Phase 23's close and
  2026-09-24, cause undetermined from the written record).
- `git -c core.autocrlf=true hash-object -- generated/demo/demo_0_external_target_criteria.json`
  prints `9be5952caf36c3b7b1ec71a3c1d2cace75acd585`, the pinned blob. The ambient read prints
  `8e696abd4ae2e4105ff5394247ee593033b5d015`.
- A one-byte append fed through `hash-object --stdin --path=<that path>` under the pinned setting
  prints `07534e1a949ea17f86c77e21a5862ea0b4b69e16`: a content change is still seen.
- For all 48 untracked population rows of `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`,
  the pinned read agrees with the recorded presence class on 48 of 48 rows; the ambient read
  disagrees on 24, the first being
  `generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json` (53 CRs on
  disk, recorded `UNTRACKED_SAME`, origin blob `a23e230fb4ccb3b4ccbe4a2ed4856703fb803317`, pinned
  read `a23e230f...`, ambient read `6143546d...`). **DI-25-02 is therefore the same config drift
  as DI-25-01, not a change to Wave 2D content.** It needs no Wave 2D path touched.

### Design decision 2, the D27-12 judgement, verbatim in substance

- **The Python-rederivation candidate (`27-RESEARCH.md` option 2 as written) is judged a
  weakening, and is not used.** It would replace git's own `hash-object` with an in-process
  computation. The Python-leg test exists precisely to check that the in-process computation and
  git's own agree. The module docstring also says "No second implementation of anything." Removing
  git as the independent second party would let the two sides drift into agreement.
- **The chosen fix is judged not a weakening.** It keeps `git hash-object` as the independent
  address and pins, on each test-code invocation, the clean-filter setting the module docstring
  names as its premise and under which every literal was measured. The reasons:
  - (a) every assertion keeps its operands and its literal;
  - (b) the semantics are identical to those under which these tests were written and passed
    through Phases 20-23;
  - (c) the leg that is sensitive to line endings, the raw carriage-return pins, is unchanged and
    still reads raw bytes;
  - (d) new controls prove that a content change still fails through the pinned read, and that the
    pin is load-bearing.
- So DI-25-01 is fixable within the rules and is **not** routed to the checkpoint. The disposition
  and this reasoning go into the ledger, and 27-05 carries both into the certification.
- The environment is not changed: `.git/config` is never written (27-RESEARCH option 3 is
  rejected).
- The DEMO-0 file is never written (option 1 is rejected, and the module forbids it).

### RED run

Command (bound form, H1):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py tests/test_demo1a_reconciliation.py

Runner summary line (verbatim):

    9 failed, 178 passed in 203.96s (0:03:23)

Failing node ids, verbatim, in the order pytest reported them:

    FAILED tests/test_demo1a_demo0_byte_unchanged.py::test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob[generated/demo/demo_0_external_target_criteria.json]
    FAILED tests/test_demo1a_demo0_byte_unchanged.py::test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact[generated/demo/demo_0_external_target_criteria.json]
    FAILED tests/test_demo1a_demo0_byte_unchanged.py::test_the_pinned_hash_object_reads_a_crlf_copy_as_the_committed_blob
    FAILED tests/test_demo1a_demo0_byte_unchanged.py::test_a_one_byte_change_is_detected_through_the_pinned_hash_object
    FAILED tests/test_demo1a_demo0_byte_unchanged.py::test_every_hash_object_read_in_this_file_pins_the_clean_filter
    FAILED tests/test_demo1a_reconciliation.py::test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row
    FAILED tests/test_demo1a_reconciliation.py::test_the_pinned_hash_object_reads_a_crlf_twin_as_its_lf_blob
    FAILED tests/test_demo1a_reconciliation.py::test_every_hash_object_read_in_this_file_pins_the_clean_filter
    FAILED tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_measurement_commit

This is exactly the four ground-truth ids (`27-01-PLAN.md`'s `<measured_ground_truth>`) plus the
five new tests this task added: `9 failed, 178 passed` matches the plan's pre-registered figure
exactly. No third, unexpected failure appeared.

### Deviation: a RED-phase stub was needed for `_hash_object_of_bytes`

The plan's Task 1 action says "Do not add the helpers yet," but also requires "ruff is clean on
both test files (H5)" as an acceptance criterion. Calling `_hash_object_of_bytes` (three call
sites: two in the DEMO-0 file, one in the reconciliation file) with no definition anywhere in the
module produces a genuine `F821 Undefined name` finding under this repository's actual ruff
configuration (measured directly: `ruff check` reported six `F821` errors before this stub was
added). `_pinned_hash_object` and `_pinned_hash_objects` needed no such stub: Task 1's tests only
check for their names as source-text substrings inside already-existing functions, never call
them, so no `F821` was produced for those two.

Resolved (Rule 3, blocking issue) by declaring a minimal `_hash_object_of_bytes(data, *, path,
autocrlf)` stub in each file that immediately `raise`s `NotImplementedError`, carrying none of
Task 2's real behavior (no git invocation, no clean-filter logic, no `ValueError` validation).
This satisfies ruff (`All checks passed!` on both files, confirmed) while keeping every caller's
RED genuine: each of the three new tests that call it fails via that exception, not via a missing
symbol. `git show --name-status --format= HEAD` after this task's commit lists exactly the three
declared files.
