---
phase: 43-terminal-records-the-run-entry
plan: 12
subsystem: run-service entry (post-build bound-file recheck, SEALED replay bound-file check)
tags: [gap-closure, GC43-WR-01, R43-22, R43-24]
status: complete
requires: [43-11]
key-files:
  modified:
    - src/hayes_verify/run_service_terminal.py (commit A)
    - schemas/run_service_terminal_record.schema.json (commit A)
    - src/hayes_verify/run_service_entry.py (commit A)
    - tests/test_run_service_terminal.py (commit A)
    - tests/test_run_service_entry.py (commit A)
    - tests/test_run_service_replay.py (commit A)
    - tests/suite_estimates.json (commit A)
completed: 2026-10-23
---

# Phase 43 Plan 12: bound-file recheck after build_document (FAILED) and in SEALED replay (GC43-WR-01)

## Outcome

- **GC43-WR-01 is closed by commit A.**
  - `run` re-runs the bound-file chain through `_bound_files_unchanged` after `build_document`
    returns and before the SEALED record is built or any package is published. A mismatch seals
    FAILED `SVC_BOUND_FILES_CHANGED_DURING_RUN` with a null cause at EVALUATING, no package, and
    exit 31.
  - Replay's SEALED branch reports `REPLAY_BOUND_FILES_NOT_PINNED` before any rebuild.
- Each new check goes RED when disarmed in memory. Probe PF (SEALED `09f45171...`) and probe PA
  (`{}` schema replays `()`) reappear only while disarmed.
- The goldens are byte-identical. The schema matches option A's pre-registered row.
- Gate (a) reads `523 passed`. Gate (b) reads `4 failed, 1115 passed`, and the checker prints
  `UNEXPECTED []` and `ERRORS []`.
- No developer stop was hit, and there was no runtime denial.

## N0 and commits

- N0: `268` (measured first, before any edit).
- Commit A: `86a67fd93e` (`86a67fd93e0f45915bf29c996ba52623ed06314c`), `fix(43-12): recheck the
  bound files after build_document (FAILED) and in SEALED replay (REPLAY_BOUND_FILES_NOT_PINNED)
  (R43-22, R43-24 GC43-WR-01)`.
- `git show --name-status --format= HEAD`, verbatim:

  ```
  M	schemas/run_service_terminal_record.schema.json
  M	src/hayes_verify/run_service_entry.py
  M	src/hayes_verify/run_service_terminal.py
  M	tests/suite_estimates.json
  M	tests/test_run_service_entry.py
  M	tests/test_run_service_replay.py
  M	tests/test_run_service_terminal.py
  ```

- Porcelain: `275` before commit A (N0 plus 7 edited); `268` after commit A; `268` after both
  gates. It is `269` once this uncommitted SUMMARY exists.

## Task 1 (the checkpoint) and Task 2 step 1 (R43-24 verified)

Task 1 was performed by the orchestrator at its own AskUserQuestion, header "WR-01 code". The
continuation carried the R43-24 commit id `3c18a76070f89ebcecc62540dff718e5be3cfc5a`. Every check
was run against that id, and each output is verbatim:

```
$ git rev-list HEAD | grep -cx 3c18a76070f89ebcecc62540dff718e5be3cfc5a
1
$ git show --name-status --format= 3c18a76070f89ebcecc62540dff718e5be3cfc5a
M	.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md
$ git show <id> -- .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md | grep -c '^+## R43-24'
1
$ grep -c "^## R43-24" .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md
1
$ git diff --quiet -- .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md; echo EXIT=$?
EXIT=0
$ awk '/^## R43-24/{f=1;print;next} f&&/^## /{f=0} f' <file> | grep -F '**Selection (verbatim):**' | grep -c SVC_BOUND_FILES_CHANGED_DURING_RUN
1
```

The orchestrator's disclosure was read as stated:
- `e920c8680c` committed the file empty, and `3c18a76070` restores it and appends R43-24.
- `git diff --numstat 13012a4f10 3c18a76070 -- <file>` prints `28	0	...43-RULINGS-REVIEW.md`.

R43-24 as recorded: **Selection (verbatim):** "SVC_BOUND_FILES_CHANGED_DURING_RUN (Recommended)".
Option description (verbatim): "Names what happened: a bound file changed between the run's pin
check and the end of build_document. Distinct from the BLOCKED SVC_BOUND_FILES_NOT_PINNED (refused
before CONSUMED). Schema becomes 85877 B, e1f08fb6..."

RULED_CODE = `SVC_BOUND_FILES_CHANGED_DURING_RUN`. This is a prepared option, so the free-text
checks do not apply.

Backups are in `$SP/43-12/`, with sha256 values in `backup-sha256.txt`:

| File | Backup sha256 |
|------|---------------|
| `src/hayes_verify/run_service_terminal.py` | `7e737465...de53` |
| `schemas/run_service_terminal_record.schema.json` | `f35cc78a...85d9` |
| `src/hayes_verify/run_service_entry.py` | `4b45389e...b273` |
| `tests/test_run_service_terminal.py` | `d2b24c42...0696` |
| `tests/test_run_service_entry.py` | `37fbaaa9...ba38` |
| `tests/test_run_service_replay.py` | `f9a31143...6458` |
| `tests/suite_estimates.json` | `979e2a35...6fb1` |

No restore was needed.

## Schema figures

- Before: 84609 B, sha256 `f35cc78a0018034508f515c03dfdf32398c32c6732ef86d83f8ac9717acf85d9`. This
  equals the pre-registered value.
- `$SP/43-12/schema-edit.py`, run with `./.venv/Scripts/python.exe -I`. It asserts that the file
  equals `canonical_text` of itself and that exactly 22 lists were appended. Its output:

  ```
  appended 22
  bytes 85877
  sha256 e1f08fb6bf692fee8b71b0894d549f6ab8ca2483f6af469a5a951a58a0dc7056
  ```

  This equals option A's row.
- `git diff --numstat -- schemas/run_service_terminal_record.schema.json`: `44	22`.

## RED / GREEN evidence (verbatim summary lines; every RED is an assertion, none an import error)

- **RED-1** (`43-12-red-1.txt`): the terminal module edited, the schema not yet edited.
  `tests/test_run_service_terminal.py::test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at`
  - `E           AssertionError: SVC_BOUND_FILES_CHANGED_DURING_RUN`
  - `E           assert (False, True) == (True, True)`: the schema refuses and the hand validator
    accepts.
  - Summary: `1 failed in 0.42s`.
- **RED-2** (`43-12-red-2.txt`): before the `run` edit.
  `tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing` fails on leg 1's
  first assertion, for the first variant:
  - `E       AssertionError: ('PER_CONTROL_DESIGN_RECORD.json', {... 'package_sha256': 'fc7408e7ddb48c4c00dc1f4891e769f55dd14747b7128fe11c19bea6ac0cc114', 'reason_code': None, ...})`
  - `E       assert 'SEALED' == 'FAILED'`
  - Summary: `1 failed in 3.00s`. The package `fc7408e7...c114` equals the pre-registered value
    for this variant.
- **GREEN-2** (`43-12-green-2.txt`): `1 passed in 2.86s`. Leg 2 is the in-memory proof. With
  `_bound_files_unchanged` rebound to True, the criteria change seals SEALED with exit 0 and
  `DISARMED_PACKAGE_SHA256` `09f45171...8bc5`.
- **Task 2 verify** (`43-12-verify-2.txt`; the terminal, terminal_gates, entry and entry_gates
  files): `72 passed in 36.25s`, 0 failed.
  - Terminal 14 PASSED, entry 36 PASSED.
  - It includes `test_every_stop_code_the_entry_seals_is_in_the_table`,
    `test_the_entry_catches_exception_once_and_never_base_exception` and
    `test_every_stop_path_seals_exactly_once[failed_bound_files_changed]`.
- **RED-3** (`43-12-red-3.txt`): before the replay edit.
  `tests/test_run_service_replay.py::test_the_sealed_replay_bound_file_check_is_load_bearing`
  fails on leg 1's first assertion, which is the `PER_CONTROL_DESIGN_RECORD.json` + newline
  variant:
  - `E           AssertionError: PER_CONTROL_DESIGN_RECORD.json`
  - `E           assert ('REPLAY_PACK...INAL_DIFFERS') == ('REPLAY_BOUN..._NOT_PINNED',)`
  - `At index 0 diff: 'REPLAY_PACKAGE_DIFFERS' != 'REPLAY_BOUND_FILES_NOT_PINNED'`; `Left contains
    one more item: 'REPLAY_TERMINAL_DIFFERS'`.
  - Summary: `1 failed in 2.01s`.
- **E5/E6, expected failing before the replay edit** (recorded, not the RED;
  `43-12-red-3-e5e6.txt`):
  - `test_the_replay_codes_equal_their_names` raised `AttributeError: module
    'hayes_verify.run_service_entry' has no attribute 'REPLAY_BOUND_FILES_NOT_PINNED'`.
  - Summary: `1 failed in 0.35s`.
- **GREEN-3** (`43-12-green-3.txt`, the two new replay tests): `2 passed in 3.59s`.
- **Single-file runs:**
  - terminal: `14 passed in 0.83s`;
  - entry: `36 passed in 23.70s`;
  - replay: `9 passed in 8.12s`.

  These replaced the three estimate entries. The seconds are 0.83, 23.7 and 8.12. The loader
  compares the figure and the summary line as floats.
- **Precommit** (`43-12-precommit.txt`; the lint line-length regression, shard partition and
  six-tools files): `44 passed in 30.54s`, 0 failed, 0 errors.
- **Task 3 verify** (`43-12-a.txt`): `103 passed in 50.61s`, 0 failed, 0 errors. All four named
  nodes PASSED:
  - `test_a_clean_run_is_sealed_with_21_evaluated_rows`;
  - `test_a_sealed_run_replays_byte_for_byte`;
  - `test_the_terminal_golden_is_independently_consistent`;
  - `test_every_command_outcome_prints_one_json_envelope`.

Lint: `ruff check` on the five edited Python files printed `All checks passed!`, and `ruff format
--check` printed `5 files already formatted`.

## Commit A acceptance checks (verbatim)

- `git diff --quiet HEAD~1 HEAD -- docs; echo EXIT=$?`: `EXIT=0`.
- `git diff --quiet HEAD~1 HEAD -- schemas/run_service_manifest.schema.json; echo EXIT=$?`: `EXIT=0`.
- `grep -c "with .* as monkeypatch"` prints `0` for each of the three test files.
- `awk 'length > 100' src/hayes_verify/run_service_entry.py src/hayes_verify/run_service_terminal.py | wc -l`:
  `0`.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?`: `EXIT=0`.
- `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"`: `0`.
- `git ls-files --eol` shows `i/lf w/lf` for all seven paths.
- The commit deletes no file.
- Goldens after commit A and after both gates:
  - `docs/demo3/FIXTURE_RUN_PACKAGE.json`: `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`;
  - `docs/run_service/TERMINAL_RECORD_GOLDEN.json`: 9862 B,
    `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874`.

## Task 4: phase gate

Each gate run was started with `run_in_background`. Before each one, the venv-python process
count was `0` and the porcelain count was `268`.

- **Gate (a)** (`43-12-gate-a.txt`): the 21 `tests/test_run_service_*.py` files plus the 12 named
  files and nodes of 43-11 Task 3. Summary: `523 passed in 799.12s (0:13:19)`, with 0 failed and 0
  errors.
- **Gate (b)** (`43-12-gate-b.txt`, `tests/test_demo0_*.py`): started 2026-10-23T03:12:57Z.
  Summary: `4 failed, 1115 passed in 5376.88s (1:29:36)`. The pytest exit code was 1, which the
  four expected failures produce. The run was judged from the summary line, not from the exit
  code.
- **Checker output** (`sweep_check.py <gate-b> scripts/suite_shard_tools.py`), verbatim:

  ```
  SUMMARY 4 failed, 1115 passed in 5376.88s (1:29:36)
  FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
  UNEXPECTED []
  ERRORS []
  ```

- **`pyproject.toml`:** `git diff --quiet -- pyproject.toml; echo EXIT=$?` prints `EXIT=0`.
- After the gates, `git log -1 --format=%H` is commit A, `86a67fd93e0f45915bf29c996ba52623ed06314c`.
- **Kernel-Power 506/507 (System log) inside the gate-(b) window.** The window ran from 03:12:57Z
  to about 04:42:34Z.
  - There was one event: 506 (standby entry) at `2026-10-23T03:30:39.2079093Z`.
  - No 507 was logged after it, up to the query at 04:46Z.
  - The run still produced its final summary line, so it was not cut off.
  - Note: `wevtutil /f:text` prints local time (EDT) followed by a `Z`. The figure above is the
    XML `SystemTime`, which is true UTC.

## Removed lines of E1-E7 (every removed line in the five edited code files)

- E1, `tests/test_run_service_terminal.py`:
  - `    assert states == {"BLOCKED": 4, "FAILED": 3}`
  - `    assert len(codes) == 7 + 6 + 13`
  - `    assert [terminal.STATE_OF_CODE[c] for c in terminal.FAILED_CODES] == ["FAILED"] * 3`
- E2: insertion only, the `failed_bound_files_changed` row after `failed_raised_unexpectedly`.
- E3, `tests/test_run_service_entry.py`:
  `assert (len(MATRIX), len(POST_ACCEPTANCE), len(PRE_RUN)) == (16, 10, 6)`
- E4: insertion only, the `failed_bound_files_changed` branch in `_drive`.
- E5: insertion only, `"REPLAY_BOUND_FILES_NOT_PINNED"` in `CODE_NAMES`.
- E6, `tests/test_run_service_replay.py`: `    assert len(set(values)) == 12`
- E7, `src/hayes_verify/run_service_entry.py`, reflowed to three lines:
  - `            # SVC_PACKAGE_PUBLISH_REFUSED and SVC_RUN_RAISED_UNEXPECTEDLY depend on store or`
  - `            # exception state no input reproduces; the cross-check binds them (T-43-50).`
- Exception (a), `src/hayes_verify/run_service_terminal.py`, the comment:
  `# Written out by hand, seven entries, no loop or comprehension (the LEGAL_TRANSITIONS pattern): a`
  (now "eight entries").

No other line was removed. `git diff -U0 | grep '^-[^-]'` over the five files lists exactly these
eight lines. In `tests/suite_estimates.json` only the three entries' `seconds` and `summary_line`
values changed.

## Deviations

1. **[Choice inside the new test, no existing line edited]** The replay file does not import
   `BOUND_FILES` or `DISARMED_PACKAGE_SHA256`. Adding them to its import block would edit an
   existing line outside E5/E6. So `test_the_sealed_replay_bound_file_check_is_load_bearing`:
   - spells the five bound file names literally, in `test_run_service_entry.BOUND_FILES` order;
   - spells the digest `09f4517152e8...8bc5` literally.

   This follows the file convention of literal expected values.
2. **[Wording]** The E7 comment now reads "depend on store, exception or mid-run state no input
   reproduces". That is three lines within 100 columns, and it names RULED_CODE as the plan asks.

Otherwise the plan was executed as written. There was no developer stop, no runtime denial and no
rerun.

## Supersedes (W4; no old file edited)

| Reference | Was | Now |
|-----------|-----|-----|
| `43-09-PLAN.md` truth | "STATE_OF_CODE (seven entries)" | eight entries (`SVC_BOUND_FILES_CHANGED_DURING_RUN` added, R43-24) |
| `43-09-PLAN.md` T-43-65 | the bound-file pin before CONSUMED | extended by T-43-79/T-43-80 to the post-build window and to SEALED replay |
| `43-10-PLAN.md` truth and E3 | `(16, 10, 6)` | `(17, 11, 6)` |
| `test_the_replay_codes_equal_their_names` | 12 codes | 13 codes |
| `43-REVIEW-GAPCLOSURE.md` GC43-WR-01 | "At minimum, add an accept threat row" | superseded by the `mitigate` rows T-43-79/T-43-80 and the accept row T-43-84 |

## Deferred and unruled

- GC43-IN-05, GC43-IN-06, GC43-IN-07, GC43-IN-08 (no disposition).
- CR43-07, CR43-08, CR43-09, CR43-10, CR43-11 (no disposition).

## Self-Check: PASSED

- FOUND: commit `86a67fd93e` (`git rev-list HEAD | grep -cx` prints 1).
- FOUND: `def _bound_files_unchanged(` in `src/hayes_verify/run_service_entry.py`.
- FOUND: `def test_the_bound_file_recheck_is_load_bearing` in `tests/test_run_service_entry.py`.
- FOUND: `def test_the_sealed_replay_bound_file_check_is_load_bearing` and
  `def test_a_bound_file_changed_failed_run_replays_its_terminal_record_only` in
  `tests/test_run_service_replay.py`.
- Gate (a) reads 523 passed. Gate (b) reads `UNEXPECTED []` and `ERRORS []`.
