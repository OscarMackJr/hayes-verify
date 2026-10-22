---
phase: 43-terminal-records-the-run-entry
plan: 06
subsystem: run-service
tags: [run-service, cli, envelope, exit-codes, SVC-02, TERM-01, SC5, R43-14]
requires:
  - 43-04 (run(), exit_code_of(), _envelope(), _first_refusal(), the entry gates)
  - 43-05 (replay(); HEAD ad5c0faa11 at start)
  - 43-03 (docs/run_service/PINNED_APPLICABILITY_RECORDS.json, PINNED_RECORDS_SHA256)
provides:
  - "run_service_entry.main(argv: list[str] | None = None) -> int, and the __main__ guard"
  - "run_service_entry._parse_arguments, the R43-14 closed hand-written parser of the seven flags"
  - "run_service_entry.PINNED_APPLICABILITY_RELATIVE_PATH, PINNED_APPLICABILITY_SHA256, _PINNED_CHECKS"
  - tests/test_run_service_command.py (11 tests)
affects:
  - Phase 44 (consumed_ids is frozenset() until its ledger exists, D43-03)
tech-stack:
  added: []
  patterns:
    - "the command reads argv with a closed parser over exactly 14 tokens; no stdlib parser library"
    - "pinned-file checks as a (CODE, predicate_name) first-match chain over the file bytes"
key-files:
  created:
    - tests/test_run_service_command.py
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
key-decisions:
  - "The --hayes-commit check uses request_contract._matches(COMMIT_SHA_PATTERN, ...): importing re is outside standing-rule exception (a), and the module already uses chain._canonical_document."
  - "The parser's flag table is a local dict inside _parse_arguments, so no module name outside exception (a) is added."
metrics:
  started: "2026-10-22T01:44:14Z"
  completed: "2026-10-22T03:27:34Z (DEMO-0 sweep end)"
  tasks: 2
  commits: 1
  files: 4
---

# Phase 43 Plan 06: The one `-m` command over the run service -- Summary

This plan adds `main()` to `run_service_entry`, which makes it the service's one `-m` command. It
parses the seven explicit flags with the closed hand-written parser ruled in R43-14. It refuses an
unreadable or undecodable request or authorization file, a non-Z `--now` and a non-40-hex
`--hayes-commit` with exit 35, writing nothing. It checks the pinned applicability file before
submission: unreadable, digest mismatch or not bound is exit 34, again writing nothing. It then
calls the same library `run(...)` with `consumed_ids=frozenset()`. For every outcome it writes one
codes-only JSON envelope line to stdout. The runtime environment recorder saw zero reads on all
seven exit paths. The phase gate passed: the subset read 0 failed, and the final DEMO-0 sweep
failed only on the four `EXPECTED_FAILED_IDS`.

## Baseline

- N0 = 268, measured at start (`git status --porcelain | wc -l`). HEAD was `ad5c0faa11`.
- After commit A, the count was 268. After gate run (a) it was 268. After the DEMO-0 sweep it was
  268.
- `git diff --quiet -- pyproject.toml contracts .gitignore; echo EXIT=$?` printed `EXIT=0` before
  commit A.
- Pre-edit acceptance greps, both run before any edit:
  - The R43-14 source of truth:
    `grep -c 'Selection (verbatim):\*\* "Hand-written parser (Recommended)"' .../43-RULINGS-COMMAND.md`
    printed `1`.
  - T-43-48, plan 43-04's three entry gates:
    `grep -cE "^def (test_the_entry_reads_no_clock|test_the_entry_closure_reaches_no_process_and_no_network|test_the_entry_closure_reads_no_environment_variable)\(" tests/test_run_service_entry_gates.py`
    printed `3`.

## R43-14 as read

`43-RULINGS-COMMAND.md`, R43-14, header "Arg parser": **Selection (verbatim):** "Hand-written parser
(Recommended)". This covers only the argparse half of R43-07. R43-07's file-handling half was
implemented as ruled. An unreadable or undecodable `--request` or `--authorization` file is exit 35
with nothing written. A JSON null authorization is journaled as SVC_AUTHORIZATION_ABSENT with exit
32.

## Commits

| Task | Commit | Message | `git show --name-status --format= HEAD` |
|------|--------|---------|------------------------------------------|
| 1 | `05698434c6` (`05698434c61e3c17acff18a2fdde2d8dbc688e81`) | feat(43-06): one -m command over the run service with JSON envelope and ruled exit codes (SVC-02, D43-16, D43-17) | `M src/hayes_verify/run_service_entry.py`, `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_command.py` |

Task 2 edits no file and makes no commit. `git log -1 --format=%H` after Task 2 printed
`05698434c61e3c17acff18a2fdde2d8dbc688e81`, which is commit A. The commit staged only its four
paths, with `git add -- <paths>`, and has no deletions.

## Summary lines (verbatim)

All runs used `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, one process
at a time. `$SP` is
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-06`.

| File | What | Summary line |
|------|------|--------------|
| `$SP/43-06-single.txt` | `tests/test_run_service_command.py` alone (background); this is its estimate | `11 passed in 7.76s` |
| `$SP/43-06-recorder-alone.txt` | `::test_the_command_reads_no_environment_variable_at_run_time` alone, first test in a fresh process (an order-dependence check, not in the plan) | `1 passed in 1.36s` |
| `$SP/43-06-a.txt` | Task 1 verify command (background) | `74 passed in 58.32s` |
| `$SP/43-06-precommit.txt` | `tests/test_lint_line_length_regression.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py`, before commit A (background; not in the plan) | `44 passed in 38.18s` |
| `$SP/43-06-gate-a.txt` | Task 2 run (a): every `tests/test_run_service_*.py` (21 files) plus the plan's eleven named files/nodes (background, 01:54:14Z-02:02:34Z) | `501 passed in 498.60s (0:08:18)` |
| `$SP/43-06-gate-b.txt` | Task 2 run (b): `-rA`, every `tests/test_demo0_*.py` (31 files) plus `tests/test_demo3_seam_isolation.py tests/test_demo3_debt_seam_and_schema.py tests/test_demo2_layer_confinement.py` (background, 02:03:01Z-03:27:30Z) | `4 failed, 1151 passed in 5067.82s (1:24:27)` |

### DEMO-0 scratch script output (verbatim)

The checker is the existing
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\sweep_check.py`,
run over `$SP/43-06-gate-b.txt` with `scripts/suite_shard_tools.py`. Its output is saved in
`$SP/43-06-sweep-check.txt`:

```
SUMMARY 4 failed, 1151 passed in 5067.82s (1:24:27)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

The two `test_demo0_terminal_determinism.py` failures are `subprocess.TimeoutExpired` (a
`demo0_summary` subprocess). Both are in `S13_TIMEOUT_IDS` and so in `EXPECTED_FAILED_IDS`. Per the
dispatch rule, their timing is recorded here against the System log's Kernel-Power events (UTC):

- 506 (standby entered) at `2026-10-22T02:24:55.89Z`.
- 507 (standby exited) at `2026-10-22T02:43:54.71Z`.
- 506 at `2026-10-22T03:07:20.75Z`.

pytest prints no per-test timestamps. My progress polls show the `F..F` pair appeared between
03:01:48Z and 03:11:25Z, a window that contains the 03:07:20Z standby entry. The two
`test_demo0_summary.py` failures (the known live-EMS-HEAD provenance pair) appeared between
02:13:11Z and 02:22:51Z. They are not timeouts. Nothing was rerun.

### SC5: `pyproject.toml`

`git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml; echo EXIT=$?` printed
`EXIT=0` after the sweep.

## Pre-registered ground truth, confirmed

- Pinned file digest. `entry.PINNED_APPLICABILITY_SHA256 == PINNED_RECORDS_SHA256 == sha256(committed file)`
  is asserted by `test_the_entry_constant_is_the_pinned_file_digest`, which passed.
- Clean `main` run. A probe over the 43-04 fake repository plus a byte copy of the pinned file,
  with `--now 2026-10-17T12:00:00Z --hayes-commit 89f6a9846ceabc1740d1b50a8f76fd507305a191`,
  returned `0`. The envelope had `terminal_state` `SEALED`, `terminal_record_sha256`
  `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874` and `package_sha256`
  `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`. These are equal to the
  ground truth. Both digests are also asserted in `test_every_command_outcome_prints_one_json_envelope`.
- Entry closure tops after the edit (measured by the probe, and asserted by
  `test_the_entry_closure_holds_no_argument_parser_library`): exactly `['__future__',
  'collections', 'datetime', 'errno', 'hashlib', 'hayes_verify', 'json', 'jsonschema', 'os',
  'pathlib', 're', 'referencing', 'sys', 'tempfile', 'typing']`. This equals the pre-registered
  set, and contains none of `argparse`, `gettext` or `locale`. The dynamic sites are unchanged:
  `[('hayes_verify.aa4_run_record_sink', 'open')]`.
- `git diff --quiet -- pyproject.toml` exited 0 at start and at the end.

## Runtime environment recorder: observed reads

`test_the_command_reads_no_environment_variable_at_run_time` drives `main` on seven paths, with
`os.environ` replaced through the `monkeypatch` parameter: sealed (0), FAILED (31), journaled (32),
absent root (33), pinned file (34), `-h` (35), and BLOCKED (30), which runs last. It asserts the
per-path reads are exactly `[]` on every path and the whole recorded list is `[]`. It passed in the
file run, in the verify run, in gate (a), and alone as the first test in a fresh process. The
load-bearing leg's `os.environ.get("LANG")` inside the window was recorded as `[("get", "LANG")]`.

## Task 1 acceptance (after the edits)

- `grep -c "^def test_" tests/test_run_service_command.py`: `11`.
- `grep -c "def _drive_svc_applicability_file_"`: `3`.
- `grep -c "with .* as monkeypatch"`: `0`.
- `grep -cE "runpy|subprocess"`: `0`.
- `tail -n 2 src/hayes_verify/run_service_entry.py` printed `if __name__ == "__main__":` and
  `    raise SystemExit(main())`.
- `grep -c "consumed_ids=frozenset()"`: `1`.
- `grep -c "149c4187"`: `1`.
- `grep -cE "argparse|gettext" src/hayes_verify/run_service_entry.py`: `0`.
- Ruff check and ruff format check are clean on the two edited Python files.
- All four edited files are LF with no CR, no tab and no non-ASCII byte. No Python line is over
  100 columns.
- The line-length regression gate is green (in `43-06-precommit.txt` and in gate (a)).
- The 43-04 entry gates (`tests/test_run_service_entry_gates.py`, 12 tests) pass unchanged.

## Deviations from Plan

1. **TDD order.** The task is `tdd="true"`, but the plan specifies one commit A for code and tests.
   I wrote `main` first and the tests second, so no failing-first (RED) run of the new test file
   against the pre-edit module exists. The tests' load-bearing evidence is in memory, through the
   `monkeypatch` parameter:
   - each pinned-file check is disarmed, shows a different follow-on, and is restored;
   - the recorder's own read is recorded;
   - the planted `import argparse` copy is reported;
   - a planted `__main__` guard is counted.
   Nothing was edited on disk to disarm.
2. **The `--hayes-commit` check uses the private `request_contract._matches`.** Exception (a)
   allows only `json` and `sys` as new imports, so `re` could not be imported. This is the same
   pattern-match the store applies, so the command refuses exactly what `submit_request` would
   raise ValueError for.
3. **Additions to the tests beyond the behaviour block, nothing removed:**
   - the sealed case's two digests;
   - the journaled entry name;
   - a final clean run after all 24 refused argument lists in the refusal test, which shows the
     refusals are not a broken case;
   - 14-token variants of the repeated and unknown flag, besides the 16-token ones;
   - a non-string token case;
   - the duplicated and unlegged `leg_problems` negatives;
   - a planted guard control.
4. **Two extra runs**, `43-06-recorder-alone.txt` and `43-06-precommit.txt`, as listed above.
5. **The readers catch `TypeError` and `ValueError` as well as `OSError`.** For example, a path
   with an embedded NUL raises ValueError. This keeps every path to the envelope total. It is
   inside the named functions, and no other name was added.

No existing assertion was edited. No runtime denial occurred. Nothing was rerun to explain a
result.

## Known Stubs

None.

## Threat Flags

None. The command adds no network, process or write surface. Its only new reads are the two input
files and the pinned file, all named in the plan's threat model.

## Not done here (by design)

- The full suite was not run (the plan leaves it to a separate developer decision).
- No tracking helper was called. STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched.
- This SUMMARY is uncommitted, for the orchestrator.

## Self-Check: PASSED

- `src/hayes_verify/run_service_entry.py`, `tests/test_run_service_command.py`,
  `tests/suite_shards.json` and `tests/suite_estimates.json` all exist.
- Commit `05698434c6` exists on `planning/aa4-d8-milestone`, and it is HEAD.
- No pytest process remained (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`).
