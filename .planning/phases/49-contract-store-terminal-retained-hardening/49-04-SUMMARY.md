---
phase: 49-contract-store-terminal-retained-hardening
plan: 04
subsystem: run-service terminal record / seal cross-check
tags: [D49-06, D49-07, CR43-10, T-43-63, GC43-IN-06, HTRM-01, HTRM-02, R49-01]
requires: [49-03]
provides:
  - TERMINAL_PACKAGE_CONTENT_MISMATCH (14th seal finding code, directly after TERMINAL_PACKAGE_PRESENCE_MISMATCH)
  - _package_content_ok (called via globals() in seal_problems)
  - _condition_matches_row (clause of _row_value_ok after _condition_ok)
affects: [seal_problems readers: replay, SC1 checker, entry finish/resume]
tech-stack:
  added: []
  patterns: [named seam predicate looked up at call time, in-memory load-bearing leg]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_terminal.py
    - tests/test_run_service_terminal.py
    - tests/test_run_service_replay.py
    - tests/test_run_service_resume.py
decisions:
  - "No ruling made. F2-F7 made exactly as 49-RESEARCH.md states them under R49-01; one new code under D49-06; one HAND_STRICTER label under D49-07."
metrics:
  started: 2026-11-05T15:57:16Z
  completed: 2026-11-05T16:36:41Z
  tasks: 3
  files: 4
requirements-completed: [HTRM-01]
---

# Phase 49 Plan 04: Seal content binding and row-condition rule Summary

`seal_problems` now refuses a SEALED run whose `package.json` is not the bytes its terminal record
cites. That refusal is TERMINAL_PACKAGE_CONTENT_MISMATCH, the phase's one new code, which makes 14
seal codes. `_row_value_ok` now refuses a row whose unresolved condition names another control,
reported as the existing TERMINAL_VALUE_MALFORMED. F2-F7 are made as ruled. No stop occurred.

All wall-clock durations below were measured **post-move and are not comparable** with earlier
phases. None of them is a pass/fail figure.

## Baseline

- P0 = `e6c99acc6d`; N0 = `git status --porcelain | wc -l` = **268** (matches the dispatch).
- venv python processes at start: 0. `sha256sum CLAUDE.md` = `0555b210...3ee2`; `CLAUDE.md` and
  `tests/demo3_run_request_draft.py` both ` M`.
- Backups (S3) are in `$SP/49-04/*.bak`. Their sha256 at P0:
  - terminal.py `29669437...27eb`
  - test_terminal `62ec7951...0b8c`
  - test_replay `807e1635...f6ce`
  - test_resume `73f66c6f...a1`
- All four files were LF/ASCII at P0 and still are (CR count 0, no line over 100 columns).

## Reader list (Task 1 grep)

`SEAL_FINDING_CODES` (matches pre-registration § H; no extra reader):
- `src/hayes_verify/run_service_terminal.py` (definition, docstring, `seal_problems` return)
- `tests/test_run_service_terminal.py:450` (code table), `:715` (presence test)
- `tests/test_v6_closing_packet.py:1597` (the `seal_finding_codes` figure triple, read at K)
- `tests/v6_closing_packet.py:1652`

`TERMINAL_PACKAGE_PRESENCE_MISMATCH` (recorded; none needed an edit, all stayed green):
- `src/hayes_verify/run_service_entry.py:1899`
- `src/hayes_verify/run_service_terminal.py`
- `tests/test_run_service_crash_matrix.py:4114,9240,9365`
- `tests/test_run_service_entry.py:268`
- `tests/test_run_service_resume.py:420,579,658,1681`
- `tests/test_run_service_terminal.py`

Docstring pin check (S11): `tests/` was grepped for 30-character substrings of both old sentences.
These substrings returned 0 hits each:
- "Presence only; the package's content"
- "presence is judged here, never the"
- "never the package's content"
- "is replay's REPLAY_PACKAGE_DIFFERS"
- "an unsealed run is not judged on it"

## Task 1: src (commit `d657f8d44f`)

Edits to `run_service_terminal.py`:
- **Constant.** `TERMINAL_PACKAGE_CONTENT_MISMATCH` was added after the presence constant, and as
  the last entry of `SEAL_FINDING_CODES`, which now has 14 entries.
- **`_package_content_ok(entered_state, package_bytes, terminal_bytes)`.** It is defined after
  `_package_presence_ok`. It returns True unless:
  - the state is SEALED;
  - `type(package_bytes) is bytes`;
  - `chain._parsed_dict(terminal_bytes)` is a dict with a str `package_sha256`;
  - and `chain.sha256_hex(package_bytes)` differs from that `package_sha256`.
- **`seal_problems`.** Its `else:` branch calls the helper through
  `globals()["_package_content_ok"]` after the presence check.
- **Docstrings.** Both docstrings were corrected as the plan words them.
- **`_condition_matches_row(row)`.** It is defined before `_row_value_ok` and joined with
  `and _condition_matches_row(row)` directly after the `_condition_ok(...)` clause.
- **Imports.** No import was added: the import-line count is 7 at P0 and 7 after.

Grep acceptance:
- `globals()["_package_content_ok"]`: 1
- `_condition_matches_row(row)`: 1
- `Presence only`: 0
- import lines: 7 (equal to P0)

`ruff check`: All checks passed. `git show --name-status --format= HEAD`:
`M	src/hayes_verify/run_service_terminal.py`.

Check script `$SP/49-04/p49-04-check.py` exited 0, with this output:

```
module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_terminal.py
len(SEAL_FINDING_CODES): 14
last two: ('TERMINAL_PACKAGE_PRESENCE_MISMATCH', 'TERMINAL_PACKAGE_CONTENT_MISMATCH')
swap: ('TERMINAL_PACKAGE_CONTENT_MISMATCH',)
golden: ()
FAILURES: []
```

What the script does:
- It puts `tests/` and `src/` on `sys.path` and asserts the module path.
- It builds a SEALED log from the test file's `_sealed`, `_BEFORE_BLOCK`, `_log`, `NOW` and
  `MANIFEST_BYTES`.
- It swaps the package for `chain.record_bytes({"other": "canonical package"})`.
- It holds every expected figure as a literal (14, the two last codes, the swap tuple and `()`),
  and exits 1 on any mismatch.

The first launch failed on the script's own import (`from hayes_verify import lifecycle`; the
module is `run_service_lifecycle`). That error is in the script, not a test result. It was fixed in
the script and rerun; the passing output is above.

### Predicted vs observed red set (`$SP/49-04/r49-04-red.txt`)

Final line: `5 failed, 1501 passed in 1022.44s (0:17:02)` (post-move, not comparable).

The observed failing functions are exactly the five predicted. Each first failing assertion:

| F | Node | First failing assertion |
|---|---|---|
| F2 | `test_run_service_replay.py::test_replay_reports_each_planted_difference` | `assert _replay(store_root, repository_root, run_id) == ("REPLAY_PACKAGE_DIFFERS",)` -> `('REPLAY_SEAL_INCONSISTENT',) == ('REPLAY_PACKAGE_DIFFERS',)` |
| F3 | `test_run_service_resume.py::test_the_finish_digest_check_is_load_bearing` | `assert disarmed["terminal_state"] == "SEALED", disarmed` -> `{'journal_entry': None, 'package_sha256': None, 'reason_code': 'STORE_LOG_NOT_INTACT', ...}`, `None == 'SEALED'` (matches research: `STORE_LOG_NOT_INTACT`, `terminal_state None`) |
| F6 | `test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21` | `assert problems == ("TERMINAL_ROWS_MISMATCH",), (label, problems)` -> `('22_rows', ('TERMINAL_VALUE_MALFORMED', 'TERMINAL_ROWS_MISMATCH'))` |
| F4 | `test_run_service_terminal.py::test_the_code_table_is_complete_and_shaped` | `assert len(codes) == 11 + 6 + 13` -> `31 == ((11 + 6) + 13)` |
| F5 | `test_run_service_terminal.py::test_seal_problems_binds_package_presence_to_terminal_state` | `assert terminal.SEAL_FINDING_CODES[-1] == terminal.TERMINAL_PACKAGE_PRESENCE_MISMATCH` -> `CONTENT` vs `PRESENCE` |

In that run, `tests/test_v6_closing_packet.py` gave 50 PASSED and `tests/test_v6_closing_gate.py`
gave 63 PASSED, with no failure.

## Task 2: terminal tests (commit `e02453ac76`)

Existing lines changed. These are `git diff -U0 P0 HEAD -- tests/test_run_service_terminal.py |
grep '^-[^-]'`, all five lines:

| F | Removed line | Replacement |
|---|---|---|
| F6 (set-up only) | `extra_row = dict(rows[-1], control_id="EMS-CTRL-999")` | `extra_condition = dict(rows[-1]["unresolved_condition"], control_id="EMS-CTRL-999")` + `extra_row = dict(rows[-1], control_id="EMS-CTRL-999", unresolved_condition=extra_condition)`; asserted problems unchanged |
| F7 | `assert len(mutations) == 46` | `== 47` |
| F7 | `assert len({label for label, _record in mutations}) == 46` | `== 47` |
| F4 | `assert len(codes) == 11 + 6 + 13` | `11 + 6 + 14` |
| F5 | `assert terminal.SEAL_FINDING_CODES[-1] == terminal.TERMINAL_PACKAGE_PRESENCE_MISMATCH` | `[-2] ==` the presence code, plus one added line `[-1] == terminal.TERMINAL_PACKAGE_CONTENT_MISMATCH` |

Pre-check for F6: `rows[-1]["unresolved_condition"] is None` was measured False, so no S11 stop.

Additions (no existing line removed):
- **The F7 mutation**, appended to `_sealed_mutations`. It is labelled
  `row_condition:control_id_differs`. The first conditioned row is measured at index 0, whose
  control is `EMS-CTRL-009`. The mutation sets that row's condition `control_id` to the first
  different profile control (`EMS-CTRL-010`).
- **`HAND_STRICTER`** gains that one label, making 6.
- **Helpers:** `_package_logs()`, `_package_problems(...)` and `SWAPPED_PACKAGE_BYTES`. These are
  not test functions.
- **`test_a_swapped_sealed_package_is_a_content_mismatch`** asserts:
  - the swap gives exactly `("TERMINAL_PACKAGE_CONTENT_MISMATCH",)`, and the golden package `()`;
  - a SEALED run with no package gives the presence code only;
  - BLOCKED and FAILED with a planted or a swapped package give the presence code only;
  - T-49-32: a str package and a record with `package_sha256 = 0` each return a tuple, and the
    latter does not carry the content code.
- **`test_the_package_content_check_is_load_bearing`**: `monkeypatch.setattr(terminal,
  "_package_content_ok", lambda *_arguments: True)` -> `()`; `undo()` -> the mismatch returns.
- **`test_the_row_condition_control_id_check_is_load_bearing`** runs over the F7 mutated record:
  - schema-valid, and the hand check answers `("TERMINAL_VALUE_MALFORMED",)`;
  - with `_condition_matches_row` rebound to `lambda _row: True` -> `()`;
  - after `undo()` the finding returns.

Grep acceptance:
- `11 + 6 + 14`: 1
- `== 47`: 2
- `"row_condition:control_id_differs"`: 2

`ruff check`: passed; `ruff format --check`: already formatted. No `with ... as monkeypatch:`.

`$SP/49-04/r49-04-t2.txt`: `25 passed in 13.18s` (post-move). It has PASSED lines for F4, F5, F6
and F7's functions (`test_the_code_table_is_complete_and_shaped`,
`test_seal_problems_binds_package_presence_to_terminal_state`,
`test_the_rows_follow_the_profile_and_number_exactly_21`,
`test_the_builder_agrees_with_the_schema`) and for the three new tests.

S8: `$SP/49-04/r49-04-lint-t2.txt` gave `8 passed in 2.66s`.

## Task 3: F2 and F3 (commit `0557b196a8`)

- **F2.** The one swapped-package assertion in `test_replay_reports_each_planted_difference` went
  from `("REPLAY_PACKAGE_DIFFERS",)` to `("REPLAY_SEAL_INCONSISTENT",)`, with a comment citing
  D49-06 and R49-01 F2. The other `REPLAY_PACKAGE_DIFFERS` assertions are untouched.
  `git diff -U0 P0 HEAD -- tests/test_run_service_replay.py | grep -c '^-[^-]'` = **1**.
- **F3 (set-up only).** The `pre_fix` stand-in now computes `findings = terminal.seal_problems(...)`
  and returns `tuple(code for code in findings if code != content) == ()`, where `content` is
  `terminal.TERMINAL_PACKAGE_CONTENT_MISMATCH`. It carries the plan's comment.
  `git diff -U0 P0 HEAD -- tests/test_run_service_resume.py | grep -c '^[-+].*assert'` = **0**.

`ruff check` and `ruff format --check` passed on both files.

`$SP/49-04/r49-04-t3.txt`: `65 passed in 29.33s` (post-move). Both
`test_replay_reports_each_planted_difference` and `test_the_finish_digest_check_is_load_bearing`
are PASSED.

## Plan-end runs

| Run | File | Final line (pytest's own) |
|---|---|---|
| all `tests/test_run_service_*.py` (39 files) + both v6 closing files, `-rA` | `$SP/49-04/r49-04-all.txt` | `1509 passed in 916.96s (0:15:16)` (post-move); 0 FAILED/ERROR lines; v6 packet 50 PASSED, v6 gate 63 PASSED, `test_run_service_pins.py` 6 PASSED |
| shard floor test + line-length regression | `$SP/49-04/r49-04-floor.txt` | `9 passed in 4.07s` |
| S13 shard-6 AST floor | stdout | **1649** (target 1649; 1646 + 3 new test functions) |

The count rose from 1506 (red-set run) to 1509 because of the three new tests.

## Byte-unchanged and baseline checks

- This command printed `EXIT=0`:
  `git diff --quiet P0 HEAD -- tests/v6_closing_packet.py tests/test_v6_closing_packet.py
  tests/test_run_service_crash_matrix.py tests/suite_shards.json schemas`.
- These held after each of the three commits:
  - porcelain = 268;
  - `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave EXIT=0;
  - the conftest/`__init__` ls count was 0;
  - `.planning/STATE.md` diff EXIT=0;
  - CLAUDE.md sha256 was `0555b210...3ee2`, with both developer files ` M`;
  - `git show --name-status --format= HEAD` listed exactly the task's files.
- No python process was running at the end. STATE.md, ROADMAP.md and REQUIREMENTS.md were not
  edited, and no gsd-sdk helper was called.

## Deviations from Plan

None that change behaviour or assertions:
- `_condition_matches_row` binds `row["unresolved_condition"]` to a local before the comparison.
  It is the same expression the plan gives.
- The F7 mutation picks the other control dynamically (the first profile control different from
  the row's own) instead of a hard-coded literal. Measured, that is `EMS-CTRL-010`, the research's
  suggestion.

Every measured figure matched the plan and 49-PREREGISTRATION.md: 14 codes, the reader list, the
5-function red set, F3's disarmed answer, both v6 files green and untouched, and the floor of 1649.

## Known Stubs

None.

## Self-Check: PASSED

- Commits present in `git log`: `d657f8d44f`, `e02453ac76`, `0557b196a8`.
- The four modified files are on disk with the edits shown above.
- This SUMMARY is uncommitted, as dispatch rule 1 requires.
