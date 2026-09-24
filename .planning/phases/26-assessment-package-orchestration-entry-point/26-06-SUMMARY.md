---
phase: 26-assessment-package-orchestration-entry-point
plan: 06
subsystem: phase-26 governance
tags: [governance, gap-closure, append-only-ledger, raw-bytes, gitattributes]
requires: []
provides:
  - "_raw_byte_paths(): the unfiltered 26-*.md raw-byte scope, ledger included (CR-03)"
  - "_ledger_prefix_problems() / _ledger_suffix_text(): the ledger's reviewed prefix byte-pinned and its suffix swept (WR-09)"
  - "D26_05_RULING_RECORD_REVISION pin over 26-DECISION-RUN-ID.md (IN-04)"
  - "GITATTRIBUTES_PRE_PHASE_REVISION pin over an LF-only .gitattributes (WR-12)"
affects: [26-07, 26-08, 26-09, 26-10, 26-11, 26-12]
tech-stack:
  added: []
  patterns:
    - "Append-only file enforced by a byte-pinned reviewed prefix plus a detector sweep over the suffix"
key-files:
  created: []
  modified:
    - tests/test_demo1a_phase26_governance.py
    - .gitattributes
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "The ledger prefix pin moves forward only, in a commit that names the review, and never to absorb an offender (documented in _ledger_prefix_problems)."
  - "_scanned_paths() keeps excluding the whole ledger; the prefix pin plus the suffix sweep replace that exclusion inside the interpreter test."
metrics:
  duration: "about 20 minutes"
  completed: 2026-09-24
  tasks: 3
  files: 3
---

# Phase 26 Plan 06: Governance gap closure (CR-03, WR-09, IN-04, WR-12) Summary

The phase-26 governance file now reads the append-only ledger on the raw-byte check, byte-pins the
ledger's 39569-byte reviewed prefix and sweeps every byte appended after it, byte-pins the D26-05
ruling record with a discrimination leg that never skips, and pins `.gitattributes` as its LF
pre-phase blob plus the three phase-26 `-text` lines. `.gitattributes` itself was restored from
CRLF to LF on raw bytes.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `4190da0a98` | test(26-06): RED - six governance legs the current file cannot pass |
| 2 (GREEN) | `04d529fedd` | test(26-06): GREEN - unfiltered raw-byte scope, prefix-pinned ledger sweep, D26-05 pin |
| 3 | `e492d4e979` | fix(26-06): restore .gitattributes to LF - the pre-phase blob plus the 12 appended lines |

## Ground truth re-measured before the first edit

Every figure in the plan's `<measured_ground_truth>` held at HEAD `b696a73212`:

- Ledger: 39569 bytes, 0 CR, first 39569 bytes sha256
  `97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a`, byte 39568 is LF.
- `.gitattributes`: 4169 bytes, 58 CR, 58 LF. Its CRLF-to-LF form is 4111 bytes, sha256
  `cab3c8ff6eec9cf2db6ab1b444a106fb270f43a06859b491d455502470f230b2`, and starts with the
  3167-byte, 0-CR pre-phase blob at `2bca79e1a9`. The remainder is the blank line, eight comment
  lines and three `-text` lines.
- `26-DECISION-RUN-ID.md`: `git diff --quiet` exits 0 against `a33aa00587` and 1 against
  `d91e15c2b7`. Both are ancestors of HEAD, measured by a scratch script. The verbatim ruling line
  is at line 49.
- `core.autocrlf` is `false` in `.git/config`.

## Task 1: RED

Six tests were added, with no constant or helper they reference yet declared.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py

    6 failed, 11 passed in 5.55s

| Test | Failing line |
|------|--------------|
| `test_the_raw_byte_sweep_fires_on_a_carriage_return_appended_to_the_ledger` | `Failed: DID NOT RAISE <class 'AssertionError'>` (CR-03 reproduced) |
| `test_the_raw_byte_sweep_reads_the_append_only_ledger` | `NameError: name '_raw_byte_paths' is not defined` |
| `test_the_ledger_suffix_is_swept_for_unbound_commands` | `Failed: DID NOT RAISE <class 'AssertionError'>` (WR-09 reproduced) |
| `test_the_ledger_reviewed_prefix_is_byte_pinned` | `NameError: name '_LEDGER_REVIEWED_PREFIX_LENGTH' is not defined` |
| `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded` | `NameError: name 'D26_05_RULING_RECORD_REVISION' is not defined` |
| `test_gitattributes_is_lf_and_extends_the_pre_phase_blob` | `AssertionError: 58 CR byte(s) in .gitattributes` |

## Task 2: GREEN for five legs

- **CR-03.** `_raw_byte_paths()` returns the unfiltered glob. The raw-byte test reads it and asserts
  the ledger is a member. The comment above `_APPEND_ONLY_LEDGER_NAME`, the `_scanned_paths`
  docstring and the module docstring now describe that scope, and no longer claim the old test read
  the unfiltered glob.
- **WR-09.** `_LEDGER_REVIEWED_PREFIX_LENGTH` (39569), `_LEDGER_REVIEWED_PREFIX_SHA256`,
  `_LEDGER_REVIEWED_PREFIX_REVISION` (provenance only), `_ledger_prefix_problems()` and
  `_ledger_suffix_text()`. The interpreter test asserts the prefix first, then adds the suffix's
  offenders to its unchanged set-equality check.
- **IN-04.** `D26_05_RULING_RECORD_REVISION` and `D26_05_RULING_RECORDING_COMMIT`, with a comment
  citing D26-05 and `26-DECISION-RUN-ID.md`. The comment states that the pin never re-rules or
  rewrites the record.
- **WR-12.** `GITATTRIBUTES_PRE_PHASE_REVISION` and `_git_blob_bytes()`, sharing
  `_run_read_only_git()` with `_git_is_ancestor_of_head()`. Both use `_hardened_git_env()`, the
  `GIT_CONFIG_OVERRIDES` `-c` arguments and `_GIT_SUBPROCESS_TIMEOUT_SECONDS`, and both guard the
  revision with `_REVISION_RE`.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py

    1 failed, 24 passed in 2.34s

The one failure was `test_gitattributes_is_lf_and_extends_the_pre_phase_blob`, as the plan
expected. The linter reported `All checks passed!` for the edited file.
`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` still holds 24 members.

## Task 3: `.gitattributes` restored

The CRLF bytes were first saved to a scratch file outside the repository. Then:

| | Bytes | CR | sha256 |
|---|---|---|---|
| before | 4169 | 58 | `7ffa1ea057898f6852ba56122f5a6fb00770eda5146846a0083f82cea809abdd` |
| after | 4111 | 0 | `cab3c8ff6eec9cf2db6ab1b444a106fb270f43a06859b491d455502470f230b2` |

The committed blob at `e492d4e979` reads back with the same after-figures.
`git check-attr text` still reports `text: unset` for
`phase26-fixture-repository-run/package.json`.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_lint_line_length_regression.py

    2 failed, 29 passed in 19.47s

Results per file:

- the governance file: 17 passed
- the golden sweep-coverage file: 6 passed
- the line-length file: 2 failed, 6 passed

The line-length file failed on the same two ids as before this plan's first edit
(`2 failed, 6 passed in 2.63s`), with byte-identical assertion text:

- `test_no_tracked_python_file_carries_an_over_length_line`, the single-token carve-out drift
  recorded in 26-05-SUMMARY.
- `test_the_gate_surface_and_the_ruff_config_reach_agree`, DI-25-03.

Neither names a file this plan edits.

**DI-26-04 stays open.** The `.gitattributes` blob still differs from the one recorded against
`BRANCH_MEASUREMENT_COMMIT`, so
`tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_measurement_commit`
keeps failing, as the developer ruled. It was not re-pinned, and that file was not touched.

## Ledger

Three sections were appended to `26-RED-OBSERVATIONS.md`, each by a bound-interpreter scratch
script in binary append mode. After every append:

- the first 39569 bytes still hashed to the pinned value;
- the file held 0 CR, NUL, U+2028 and U+2029 bytes;
- the detectors found no offender in the suffix;
- `git diff --numstat` showed 0 deleted lines.

The ledger is now 45085 bytes.

## Deviations from Plan

1. **Formatting (my own line only).** `ruff format --check` flagged a missing second blank line
   after `_ledger_suffix_text`. I added it by hand. The file's other three format hunks were
   already present at `b696a73212`, so I left them. `ruff check` passes, and that is the plan's
   lint contract.
2. **An unexpected staged index entry for `.gitattributes`.** Right after the raw-byte write and
   the single-path index refresh, `git status` showed `.gitattributes` as `M ` (staged), with the
   index already holding the new LF blob `f609b4c594`. A stat refresh should not stage content, and
   I could not find the cause. It did not change what was committed: Task 3 staged and committed
   that same path by explicit name. The porcelain count went 265 to 266 during the task and back
   to 265 after the commit. Recorded here so it is not rediscovered as a surprise.
3. **Helper shape.** The plan asks for one read-only blob helper. I wrote it as
   `_git_blob_bytes()` over a shared `_run_read_only_git()`, which the Test 5 ancestry check also
   uses. `_git_blob_bytes()` also guards the path with the existing `_PROBE_PATH_RE`, and raises
   on any git failure so that a missing blob cannot read as an empty prefix. Neither addition
   changes behaviour the plan specifies.
4. **Not done by this executor, on the orchestrator's instruction.** STATE.md, ROADMAP.md and
   REQUIREMENTS.md were not updated or committed, and no state helper was run.

## Threat register

| Threat | Status |
|--------|--------|
| T-26-62 | Enforced by `test_no_phase_twenty_six_document_carries_a_raw_byte_offence`, with its two non-vacuity legs. |
| T-26-63 | Enforced by `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`, with its non-vacuity leg `test_the_ledger_suffix_is_swept_for_unbound_commands`. |
| T-26-64 | Enforced by `test_the_ledger_reviewed_prefix_is_byte_pinned`. |
| T-26-66 | Enforced by `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded`. |
| T-26-67 | Enforced by `test_gitattributes_is_lf_and_extends_the_pre_phase_blob`. |
| T-26-70 | Enforced by the same interpreter test. |

T-26-65, T-26-68 and T-26-69 are accepted, as the plan's register states.

## Known Stubs

None.

## Self-Check: PASSED

- The three task commits (`4190da0a98`, `04d529fedd`, `e492d4e979`) exist on the branch.
- All three modified files exist.
- The six new tests exist in `tests/test_demo1a_phase26_governance.py` and pass.
