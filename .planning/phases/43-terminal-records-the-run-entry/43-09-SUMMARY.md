---
phase: 43-terminal-records-the-run-entry
plan: 09
subsystem: run-service-entry
tags: [gap-closure, CR43-02, R43-18, D43-12, R43-12]
gap_closure: true
requires: [43-08]
provides:
  - "PINNED_BOUND_FILE_SHA256S: a closed hand-written table of the five bound files read from --repository-root"
  - "_bound_files_pinned; _BOUND_FILE_CHECKS in main (exit 34 SVC_BOUND_FILE_DIGEST_MISMATCH, nothing written)"
  - "_RUN_BOUND_FILE_CHECKS in run, before _INPUT_CHECKS and CONSUMED (BLOCKED SVC_BOUND_FILES_NOT_PINNED at AUTHORIZED); replay re-derives that stop"
  - "SVC_BOUND_FILES_NOT_PINNED in BLOCKED_CODES, STATE_OF_CODE (seven entries) and all 22 BLOCKED enums of the terminal schema"
affects: [src/hayes_verify/run_service_entry.py, src/hayes_verify/run_service_terminal.py, schemas/run_service_terminal_record.schema.json]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_terminal.py
    - schemas/run_service_terminal_record.schema.json
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_terminal.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_command.py
    - tests/test_run_service_replay.py
    - tests/suite_estimates.json
decisions:
  - "The terminal docstring sentence was added as two new lines after the existing bullet's last line, so no existing docstring line was removed (the 43-08 precedent)"
  - "Each disarm-leg driver takes an optional `seen` list that receives the envelope, so the disarmed leg's package_sha256 is read through the same driver as the before and restored legs"
metrics:
  duration: "~13 min (09:23-09:36 local)"
  completed: 2026-10-22
  tasks: 2
  files: 8
---

# Phase 43 Plan 09: the five bound files read from --repository-root are pinned (R43-18, CR43-02)

`run_service_entry` now holds a closed, hand-written `PINNED_BOUND_FILE_SHA256S` table of the five
files `build_document` reads from the repository root. `main` checks it after the pinned
applicability file and before submission. A mismatch, an absent file or an unreadable file is exit
34 `SVC_BOUND_FILE_DIGEST_MISMATCH`, with nothing written. `run` checks the same table after the
run opens and before `_INPUT_CHECKS` and CONSUMED. A mismatch there seals BLOCKED
`SVC_BOUND_FILES_NOT_PINNED` at AUTHORIZED, so the authorization is never spent. Replay re-derives
that stop. The manifest schema is unchanged. A substituted tree can no longer seal SEALED with
exit 0. With the check disarmed in memory, it seals SEALED with package `09f45171...`, which is
the CR43-02 defect, through both `main` and `run`.

## Ruling as read (verbatim, from 43-RULINGS-REVIEW.md)

R43-18, header "CR43-02".
- **Question (verbatim):** "CR43-02: the criteria ruling, the design record, the design ruling and
  both package schemas are read from `--repository-root` with no pin, so a substituted tree seals
  SEALED with exit 0. How should they be pinned?"
- **Selection (verbatim):** "Entry pin table (Recommended)"
- **Option description (verbatim):** "A closed `PINNED_BOUND_FILE_SHA256S` table in
  run_service_entry (five digests measured from the tree at HEAD). `main` checks it before
  submission (exit 34, nothing written), as for the applicability file. `run` checks it before
  CONSUMED (BLOCKED). The manifest schema is unchanged."

## N0, commit, porcelain

- N0 (`git status --porcelain | wc -l`, first step, HEAD 09ccf35341): **268**
- Before commit A, with 7 of the 8 files edited (estimates not yet): 275 (= N0 + 7)
- Commit A: **a35b022a05** `fix(43-09): pin the five bound files read from --repository-root;
  exit 34 before submission, BLOCKED before CONSUMED (R43-18 CR43-02)`
- After commit A: **268** (= N0)
- `git show --name-status --format= HEAD`: exactly the eight paths, each `M`:
  `schemas/run_service_terminal_record.schema.json`, `src/hayes_verify/run_service_entry.py`,
  `src/hayes_verify/run_service_terminal.py`, `tests/suite_estimates.json`,
  `tests/test_run_service_command.py`, `tests/test_run_service_entry.py`,
  `tests/test_run_service_replay.py`, `tests/test_run_service_terminal.py`
- Baseline checks after commit A:
  - `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` printed
    `EXIT=0`.
  - `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` printed `0`.
  - `git diff --quiet HEAD~1 HEAD -- docs; echo EXIT=$?` printed `EXIT=0`.
  - `git diff --quiet HEAD~1 HEAD -- schemas/run_service_manifest.schema.json; echo EXIT=$?`
    printed `EXIT=0` (T-43-69).
  - `git ls-files --eol` shows `i/lf w/lf` for all eight committed paths.
  - `git diff --diff-filter=D --name-only HEAD~1 HEAD` printed nothing, so the commit deleted no
    file.
- `git diff --numstat HEAD~1 HEAD`: schema `44 22`, entry src `63 3`, terminal src `6 1`,
  estimates `8 8`, command tests `129 0`, entry tests `93 1`, replay tests `25 0`, terminal tests
  `3 3`.

## Re-measured ground truth (all equal to the plan's pre-registered figures)

The five bound files, measured at HEAD 09ccf35341 (worktree equal to HEAD, `git diff --quiet HEAD
-- docs` exit 0):

| File | Size | sha256 |
|------|------|--------|
| docs/demo3/PER_CONTROL_DESIGN_RECORD.json | 38881 | 275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60 |
| docs/demo3/DESIGN_RULING_RECORD.json | 7879 | b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9 |
| docs/demo3/CRITERIA_RULING_RECORD.json | 26495 | 91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6 |
| docs/demo3/FIXTURE_RUN_PACKAGE.schema.json | 22769 | 6e3d57ce7f6ccaacfcf50bd423f7fa29d881a94baa903043c15590ad2ec0ab00 |
| docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json | 22913 | fcb175a1c9e87907a49c97724a352f006f5e59ef447807f6ada08ccd6dd56fa3 |

Terminal schema, before the edit (scratch `$SP/43-09-measure.py`):

```
size 83517
sha256 e9054cac1f30a3120ed986f6c36265602e90c263ba915e82ef3e3496474ed02e
canonical_equal True
object_nodes 67
blocked3 22
blocked4 0
failed 22
svc_lists 44
crlf False
```

The schema-edit script (`$SP/43-09-schema-edit.py`, run with `-I`) printed:

```
appended 22
size 84609
sha256 f35cc78a0018034508f515c03dfdf32398c32c6732ef86d83f8ac9717acf85d9
```

Terminal schema after the edit, re-measured:

```
size 84609
sha256 f35cc78a0018034508f515c03dfdf32398c32c6732ef86d83f8ac9717acf85d9
canonical_equal True
object_nodes 67
blocked3 0
blocked4 22
failed 22
svc_lists 44
crlf False
```

`git diff --numstat -- schemas/run_service_terminal_record.schema.json` printed `44	22`. All 22
removed lines are `"SVC_FIXTURE_CORPUS_MISMATCH"` (21 at 20-space indentation, 1 at 12-space).

Disarmed-leg digest: with `entry._bound_files_pinned` rebound to True, a tree whose criteria copy
has one appended `b"\n"` seals SEALED with `package_sha256`
`09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5`. This holds through `run`
(`test_the_run_bound_file_check_has_one_load_bearing_leg`, outcome `(None, True)`) and through
`main` (`test_every_bound_file_check_has_exactly_one_leg`, outcome `(None, 0)`). Both assert the
literal digest and both passed.

## RED and GREEN evidence (verbatim summary lines)

- `$SP/43-09-red-1.txt` (Task 1 step 3, terminal src edited, schema not yet edited):
  `FAILED tests/test_run_service_terminal.py::test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at`
  with `AssertionError: SVC_BOUND_FILES_NOT_PINNED` / `assert (False, True) == (True, True)`.
  Index 0 is `VALIDATOR.is_valid(record)`, so the schema rejected the new code while the hand
  validator accepted it. Summary line: `1 failed in 0.65s`.
- `$SP/43-09-green-1.txt` (schema edited, E1 applied): `14 passed in 1.07s`.
- Task 1 verify (`test_run_service_terminal.py test_run_service_terminal_gates.py`):
  `22 passed in 2.76s`.
- `$SP/43-09-red-2.txt` (Task 2 step 3, tests written, entry src not yet edited): `2 failed in 0.88s`.
  - `test_a_substituted_bound_file_blocks_the_run_before_consumption` failed on its first
    behavioural assertion: `('PER_CONTROL_DESIGN_RECORD.json', 'appended', {... 'package_sha256':
    'fc7408e7ddb48c4c00dc1f4891e769f55dd14747b7128fe11c19bea6ac0cc114', 'reason_code': None, ...})`
    / `assert 'SEALED' == 'BLOCKED'`.
  - `test_the_bound_files_are_checked_before_submission` failed on its first assertion:
    `('PER_CONTROL_DESIGN_RECORD.json', 'appended', (None, 0))`, so the run went to SEALED with exit 0.
  - Neither failure is an AttributeError or an ImportError.
- `$SP/43-09-green-2.txt` (the seven new nodes, `-rA`): `7 passed in 7.56s`.
- `$SP/43-09-a.txt` (Task 2 verify: entry, command, replay, terminal, entry_gates,
  entry_sources, pins; `-rA`): `95 passed in 54.28s`. The golden tests are among its PASSED lines:
  `test_a_clean_run_is_sealed_with_21_evaluated_rows`, `test_a_sealed_run_replays_byte_for_byte`,
  `test_the_terminal_golden_is_independently_consistent` and
  `test_every_command_outcome_prints_one_json_envelope`. So are
  `test_every_stop_code_the_entry_seals_is_in_the_table` and
  `test_the_entry_spells_no_discovery_or_outcome_token`.
- Single-file runs, used for the estimates. Each matches the plan's predicted count:
  - terminal `14 passed in 1.59s`
  - entry `31 passed in 22.00s`
  - command `15 passed in 11.24s`
  - replay `7 passed in 5.93s`
- `$SP/43-09-precommit.txt` (line length, partition, six tools): `44 passed in 19.91s`.
- `$SP/43-09-post.txt` (after commit A; the ten step-9 targets, which include the line-length
  regression test after the commit): `89 passed in 60.83s (0:01:00)`, with 0 failed and 0 errors.

Goldens: package `94826fc0...` and terminal 9862 B `f92ab076...` are unchanged. The golden tests
above passed, and `docs` has no diff in commit A.

## Removed lines (every one, from `git diff HEAD~1 HEAD`)

- E1 (`tests/test_run_service_terminal.py`):
  - `    assert states == {"BLOCKED": 3, "FAILED": 3}`
  - `    assert len(codes) == 6 + 6 + 13`
  - `    assert [terminal.STATE_OF_CODE[c] for c in terminal.BLOCKED_CODES] == ["BLOCKED"] * 3`
- E3 (`tests/test_run_service_entry.py`):
  `assert (len(MATRIX), len(POST_ACCEPTANCE), len(PRE_RUN)) == (13, 9, 4)`
- E2, E4, E5, E6 and E7 are insertions only, with no line removed.
- Exception (a), `src/hayes_verify/run_service_terminal.py`: `# Written out by hand, six entries,
  no loop or comprehension (the LEGAL_TRANSITIONS pattern): a`. It became "seven entries".
- Exception (c), `src/hayes_verify/run_service_entry.py`, three lines:
  - in `run`: `        code = _first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)`.
    It now runs under `if code is None:` after `_RUN_BOUND_FILE_CHECKS`.
  - in `exit_code_of`: `    if reason in APPLICABILITY_FILE_CODES:`. It became
    `... or reason in BOUND_FILE_CODES:`.
  - in `replay`: `        derived = _first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)`.
    It now runs under `if derived is None:` after `_RUN_BOUND_FILE_CHECKS`.
- Exception (b), the schema: the 22 `"SVC_FIXTURE_CORPUS_MISMATCH"` lines that gained a trailing
  comma.
- `tests/suite_estimates.json`: the four `seconds` and `summary_line` pairs, replaced by the
  single-file figures above.

`_INPUT_CHECKS`, `_PINNED_CHECKS`, `_parse_arguments`, `_seal` and the `except Exception` handler
are untouched. `_INPUT_CHECKS` still has three entries.

## Acceptance greps

- `awk 'length > 100' src/hayes_verify/run_service_entry.py | wc -l` printed `0`. The table
  uses the wrapped layout: entry line, digest line at 8 spaces, then `),`. The widest table line
  is 74 columns.
- `grep -c "def _drive_svc_bound_file"`: command `1`, entry `1`.
- `grep -c "with .* as monkeypatch"`: `0` in each of the four edited test files.
- `ruff check` and `ruff format --check` passed on the six edited Python files, run file by file.
  No file has a tab or a non-ASCII character.

## Deviations from Plan

**1. [Rule 3 - Blocking] A shell-quoting slip, fixed before any test ran.** The heredoc-driven
edit scripts wrote `b"\n"` as a literal newline inside the bytes literal in three places (E4, and
two in the new command tests), and `ruff check` reported a syntax error. A scratch script
(`$SP/fix-newline.py`) replaced exactly those three occurrences (count-asserted) with the escaped
`b"\n"`. ruff then passed. Nothing ran against the broken text.

**2. E4 spelling.** E4 is written as two lines (`criteria = ...` and then
`criteria.write_bytes(criteria.read_bytes() + b"\n")`) so that it stays under 100 columns. The
behaviour is the one E4 names.

Otherwise the plan was executed as written. There was no runtime denial, no red test outside the
plan's files and no measured figure off the ground truth.

## Observations (not acted on)

- The module docstring of `run_service_entry.py` still says "Before submission it reads only the
  pinned applicability file under the repository root". That sentence is now incomplete, because
  `main` also reads the five bound files. The plan allows one new docstring paragraph, which is
  the R43-18 bullet under "Rulings applied", and it does not allow edits to existing docstring
  lines. So the old sentence was left as it is. The same applies to `main`'s "Order:" docstring.
- R43-18 places the `run`-side check after the run opens (accept row T-43-68). A library caller's
  substituted tree therefore occupies that request's run id with a BLOCKED record. As planned,
  this placement is listed for plan 43-10's developer checkpoint.

## Threat Flags

None. No surface was added beyond the plan's threat model.

## Known Stubs

None.

## Self-Check: PASSED

- Commit a35b022a05 exists (`git log --oneline --all`).
- All eight modified files exist; no venv Python process is running (`ps -W` count 0).
- Porcelain is 269 = N0 + this uncommitted SUMMARY.md, left for the orchestrator to commit.
