---
phase: 43-terminal-records-the-run-entry
plan: 05
subsystem: run-service
tags: [run-service, replay, terminal-record, golden, missing-source, TERM-03, TERM-04]
requires:
  - 43-04 (run(), _applicability_bound, _first_refusal, _acceptance_digest, the SC1 matrix helpers)
  - 43-02 (terminal_record_for, terminal_record_problems, seal_problems)
provides:
  - "run_service_entry.replay(run_id, *, request, authorization, applicability_records, fixture_directory, store_root, repository_root) -> tuple[str, ...]"
  - "run_service_entry.REPLAY_FINDING_CODES (12 REPLAY_* codes)"
  - docs/run_service/TERMINAL_RECORD_GOLDEN.json
  - tests/test_run_service_entry_sources.py
  - tests/test_run_service_replay.py
affects:
  - 43-06 (main/CLI may expose replay)
tech-stack:
  added: []
  patterns:
    - "replay re-derives a BLOCKED/FAILED stop from the supplied inputs and rebuilds the terminal record only (R43-12)"
    - "replay is total over a named set of exception classes; any other exception from build_document propagates (T-43-54)"
key-files:
  created:
    - docs/run_service/TERMINAL_RECORD_GOLDEN.json
    - tests/test_run_service_entry_sources.py
    - tests/test_run_service_replay.py
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
key-decisions:
  - "Replay parses the final event and the stored terminal record with chain._canonical_document (the parser run_service_terminal already uses). The entry imports no json, and the plan forbids an import change."
  - "In the D43-04 agreement test, 'the seam-stamped set' is covered twice: the seam supplier's records (both checks False) and the pinned records restamped TEST_ONLY_SEAM (entry False, launcher True)."
metrics:
  started: "2026-10-21T23:59Z (approx.)"
  completed: "2026-10-22T01:38:31Z (DEMO-0 sweep end)"
  tasks: 2
  commits: 2
  files: 6
---

# Phase 43 Plan 05: Missing sources through the run, and byte-for-byte replay -- Summary

This plan adds `replay()` and its twelve `REPLAY_*` finding codes to the entry. It commits the
terminal-record golden, which has the pre-registered 9862 bytes and sha256 `f92ab076...7874`. It
proves that a missing source is never PASS or FAIL when it goes through the run: every row is
masked as UNSUPPORTED / EVALUATOR_NOT_INVOKED, and that masking is pinned. A dropped supplied class
FAILS with FIXTURE_MANIFEST_UNUSABLE. A sealed run replays its package and terminal record byte for
byte against both goldens. Every planted difference is reported with its own code.

## Baseline

- N0 = 268, measured at the start (`git status --porcelain | wc -l`). HEAD was `48aadf2a1e`.
- After commit A, the porcelain count was 268. After commit B, it was 268. After the DEMO-0 sweep,
  it was still 268.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` printed
  `EXIT=0` after A and after B. The plan's B form, without `src` and `schemas`, also printed
  `EXIT=0`.
- `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` printed `0`.

## Commits

| Task | Commit | Message | `git show --name-status --format= HEAD` |
|------|--------|---------|------------------------------------------|
| 1 | `56c3ee4130` | test(43-05): missing-source conditions through the run and the applicability-check agreement (R43-02) | `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_entry_sources.py` |
| 2 | `0013881118` | feat(43-05): byte-for-byte replay of package and terminal record with the terminal golden (D43-05, R43-09, R43-12) | `A docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `M src/hayes_verify/run_service_entry.py`, `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_replay.py` |

Each commit staged only its named paths, with `git add -- <paths>`.

## Summary lines (verbatim)

All of these were background runs with `-p tests.aa4_suite_netblock`, one process at a time. `$SP`
is `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-05`.

| File | What | Summary line |
|------|------|--------------|
| `$SP/43-05-sources-try.txt` | first development run of the sources file (before the shard row) | `9 passed in 4.86s` |
| `$SP/43-05-sources-single.txt` | sources file alone; this is its estimate | `9 passed in 1.89s` |
| `$SP/43-05-a.txt` | Task 1 verify command | `70 passed in 29.90s` |
| `$SP/43-05-replay-try.txt` | first development run of the replay file | `1 failed, 5 passed in 4.42s` (a test bug, see Deviations 3) |
| `$SP/43-05-replay-try2.txt` | after the test fix | `6 passed in 4.95s` |
| `$SP/43-05-replay-single.txt` | replay file alone; this is its estimate | `6 passed in 5.44s` |
| `$SP/43-05-b.txt` | Task 2 verify command | `58 passed in 91.16s (0:01:31)` |
| `$SP/43-05-post.txt` | post-commit-B run, every listed path | `469 passed in 214.21s (0:03:34)` |
| `$SP/43-05-post-b.txt` | DEMO-0 sweep, `-rA`, every `tests/test_demo0_*.py` | `4 failed, 1115 passed in 4860.95s (1:21:00)` |

DEMO-0 sweep checker (`scratchpad/sweep_check.py` against `scripts/suite_shard_tools.py`):

```
SUMMARY 4 failed, 1115 passed in 4860.95s (1:21:00)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

All four failures are the expected four. Both `test_demo0_summary.py` failures are the
`ems_commit` provenance assertion. Both `test_demo0_terminal_determinism.py` failures are
`subprocess.TimeoutExpired` ("timed out after 180 seconds") on `python -m hayes_verify.demo0_summary`.
Those two ids are in `S13_TIMEOUT_IDS`, which is part of `EXPECTED_FAILED_IDS`, so the timeout is
their registered failure mode. 43-04's sweep recorded no TimeoutExpired; that difference is
noted here, and nothing was rerun.

### TimeoutExpired timestamps and standby evidence

- Sweep window: `2026-10-22T00:17:29Z` to `2026-10-22T01:38:31Z`.
- `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`: its tmp
  directory `.pytest-temp/test_two_seeded_subprocess_bui0` was created at 2026-10-21 21:18:03 -0400
  (01:18:03Z). With the 180 s timeout, it timed out at about 01:21:03Z.
- `test_a_non_volatile_or_sibling_difference_between_builds_is_detected`: its tmp directory
  `.pytest-temp/test_a_non_volatile_or_sibling0` was created at 21:21:04 -0400 (01:21:04Z). It
  timed out at about 01:24:04Z.
- System log, Microsoft-Windows-Kernel-Power, during the sweep:
  - 506 "entering Modern Standby" (Idle Timeout) at 20:46:30 -0400 (00:46:30Z);
  - 507 "exiting Modern Standby" (Input Mouse) at 21:11:03 -0400 (01:11:03Z).
- So standby ran from 00:46:30Z to 01:11:03Z, and both timeouts began about 7 to 10 minutes after
  standby ended. By these timestamps, the timeouts did not overlap a standby interval.
- The ~25-minute standby falls inside the 81-minute sweep. It is the likely reason the sweep ran
  longer than the planned ~77 minutes. That is inference, not a measurement.

## Ground truth: confirmed, not derived

These figures were pre-registered in the plan. Each one was measured here and equals the plan's
figure.

- Golden script `$SP/43-05-golden.txt`:
  - `terminal length 9862`
  - `terminal sha256 f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874`
  - `manifest sha256 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687`
  - `package sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 33734`
  - `run id SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09`
  - `golden written f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874`
  - The script writes the golden only when length and digest both equal the pre-registered
    values. It also asserted that `hayes_verify` loaded from `C:\temp\standars\hayes-verify\src`
    (T-1-28).
- The acceptance one-liner over `docs/run_service/TERMINAL_RECORD_GOLDEN.json` exited 0.
- Clean corpus: 20 records (17 `EMS_REPOSITORY_EVIDENCE`, 3 `EMS_PLATFORM_EVIDENCE`) and 4
  supplied entries. `test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail`
  asserts these counts.
- R43-02 (i): each of the four plants gives 21 x (UNSUPPORTED, EVALUATOR_NOT_INVOKED) through
  `run()`, sealed.
- R43-02 (iii): dropping one supplied entry gives FAILED, with cause FIXTURE_MANIFEST_UNUSABLE.

## Planted-difference tuples as observed

Every tuple equals the tuple the plan derived. No non-reproducing tuple occurred.

| Plant | Observed |
|-------|----------|
| request with reversed `control_ids` | `("REPLAY_REQUEST_MISMATCH",)` |
| authorization `window_end_utc` 2026-10-31T00:00:00Z | `("REPLAY_AUTHORIZATION_MISMATCH",)` |
| `MISMATCH_DIRECTORY` corpus | `("REPLAY_CORPUS_MISMATCH",)` |
| seam-stamped records | `("REPLAY_APPLICABILITY_NOT_BOUND",)` |
| stored package re-canonicalised with `controls[0].cited_records += ["EV-9999"]` | `("REPLAY_PACKAGE_DIFFERS",)` |
| stored package removed | `("REPLAY_PACKAGE_ABSENT",)` |
| `build_document` raises FixtureRunRefusedError during replay | `("REPLAY_PACKAGE_UNREBUILDABLE",)` |
| `build_document` returns a copy with `controls[0]...unresolved_condition.detail` changed | `("REPLAY_PACKAGE_DIFFERS", "REPLAY_TERMINAL_DIFFERS")` |
| `build_document` returns a copy with `record_kind` set to the TEST_ONLY kind | `("REPLAY_PACKAGE_DIFFERS", "REPLAY_TERMINAL_UNREBUILDABLE")` |
| `build_document` raises KeyError during replay | KeyError propagates; store snapshot unchanged |
| BLOCKED run (seam) replayed with its own inputs | `()`, 0 `build_document` calls |
| FAILED run (dropped supplied class) replayed with its own inputs | `()`, 1 call refusing FIXTURE_MANIFEST_UNUSABLE |
| BLOCKED and FAILED runs, each with a planted `package.json` beside the record | `()` (the package is not compared) |
| BLOCKED run replayed with the pinned (bound) records | `("REPLAY_STOP_DIFFERS",)` |
| FAILED run replayed with the clean corpus | `("REPLAY_STOP_DIFFERS",)` |
| BLOCKED record rewritten with `stopped_at` VALIDATED, final event re-cited | `seal_problems` gives `("TERMINAL_STOPPED_AT_MISMATCH",)`; replay gives `("REPLAY_SEAL_INCONSISTENT",)` |
| FAILED SVC_RUN_RAISED_UNEXPECTEDLY run | `()`, 0 `build_document` calls |
| final event `0007-SEALED.json` removed | `seal_problems` gives `("TERMINAL_RECORD_ORPHANED",)`; replay gives `("REPLAY_SEAL_INCONSISTENT",)` |
| terminal bytes overwritten (`sealed_at_utc` changed, canonical) | `seal_problems` gives `("TERMINAL_CITATION_MISMATCH", "TERMINAL_INSTANT_MISMATCH")`; replay gives `("REPLAY_SEAL_INCONSISTENT",)` |
| unknown run id `SVC-` + 64 zeros; malformed run id | `("REPLAY_RECORDS_UNREADABLE",)` each |

## Acceptance checks

- Task 1:
  - `grep -c "^def test_"` printed 4.
  - `EVALUATOR_NOT_INVOKED` occurs 2 times and `FIXTURE_MANIFEST_UNUSABLE` 2 times.
  - `with .* as monkeypatch` occurs 0 times.
  - Name-status was exact, as listed under Commits.
- Task 2:
  - `REPLAY_STOP_DIFFERS` occurs 4 times in the replay test file.
  - `grep -c "^def test_"` printed 6, and `grep -c "^def replay("` printed 1.
  - The import-line diff count printed 0, and `except Exception` occurs once.
  - `with .* as monkeypatch` occurs 0 times.
  - `git ls-files --eol` shows `i/lf w/lf` for all three new files.
- Lint:
  - `ruff check` and `ruff format --check` were run on the three edited Python files only, and
    all were clean.
  - `tests/test_lint_line_length_regression.py` passed inside `$SP/43-05-post.txt` after both
    commits.

## Deviations from Plan

1. **[Choice inside the plan's limits] Parsing the final event and stored record.** The entry has
   no `json` import, and the plan forbids an import change. Replay therefore parses the final event
   and the stored terminal record with `chain._canonical_document`, the parser
   `run_service_terminal._event_documents` and `_bound_problems` already use. Both are non-None
   whenever `seal_problems` is `()`.
2. **[Interpretation] "The seam-stamped set" in the D43-04 agreement test.** Under that name, the
   seam supplier's records are asserted False for both checks; these are the records
   `test_unbound_applicability_is_blocked_before_consumption` and the 43-04 matrix use. A second set
   is also asserted: the pinned records restamped `TEST_ONLY_SEAM` give entry False and launcher
   True, which is the kind-check difference. The one-missing set gives entry False and launcher
   True. Each declared value is an explicit literal in `DIFFERING_SETS`.
3. **[Rule 1, test-only, before commit] Cross-check leg.** In the first draft, the terminal bytes
   were overwritten with non-JSON bytes. The imported `_sealed_state` json-parses the record, so
   the test errored (`$SP/43-05-replay-try.txt`). The leg now overwrites with the canonical record
   with `sealed_at_utc` changed, and asserts the exact `seal_problems` tuple. The plan only asks for
   "bytes overwritten", so this stays within the plan.
4. **[Additive] Extra assertions.**
   - The package-not-compared check: a planted `package.json` beside a BLOCKED or FAILED record
     changes nothing.
   - A malformed run id gives REPLAY_RECORDS_UNREADABLE.
   - The golden test asserts the golden equals its own canonical bytes.
5. **TDD ordering (`tdd="true"`).**
   - Task 1's behaviour was already implemented by 43-04, so its first run was GREEN. Task 2's
     tests were written after `replay`, against the committed design, and their first run was 5 of
     6 GREEN; the one failure was the test bug in item 3.
   - There is no RED commit, and no RED evidence was synthesized.
   - RED-equivalent evidence comes from a scratch in-memory disarm probe, `$SP/disarm_probe.py`,
     output `$SP/43-05-disarm-probe.txt`. Each predicate was rebound in memory and then restored;
     no file was edited. The output, verbatim:
     ```
     seal_problems armed ('REPLAY_SEAL_INCONSISTENT',) disarmed ('REPLAY_TERMINAL_UNREBUILDABLE',) restored ('REPLAY_SEAL_INCONSISTENT',)
     applicability armed ('REPLAY_APPLICABILITY_NOT_BOUND',) disarmed ('REPLAY_PACKAGE_DIFFERS', 'REPLAY_TERMINAL_UNREBUILDABLE') restored ('REPLAY_APPLICABILITY_NOT_BOUND',)
     acceptance_digest armed ('REPLAY_CORPUS_MISMATCH',) disarmed ('REPLAY_PACKAGE_DIFFERS', 'REPLAY_TERMINAL_DIFFERS') restored ('REPLAY_CORPUS_MISMATCH',)
     first_refusal armed () disarmed ('REPLAY_STOP_DIFFERS',) restored ()
     ```
6. **Golden line length.** `docs/run_service/TERMINAL_RECORD_GOLDEN.json` has lines longer than
   100 columns; the longest is 235. Its bytes are fixed by the pre-registered digest. It is JSON,
   not Python, so the line-length gate does not cover it. It is LF and ASCII, with no tab.
7. **Module docstring.** The module docstring of `run_service_entry.py` was not changed; the plan
   allows nothing else in that file. `replay` carries its own docstring, which states the totality
   classes.

## TDD Gate Compliance

There is no `test(...)` RED commit before the `feat(...)` commit of Task 2 (see Deviation 5). The
`test(43-05)` commit A covers behaviour that already existed.

## Not run / not established

- No full suite was run; the plan does not call for one.
- The probe output is in the scratchpad only, not committed.
- `replay` is not exposed through any command (`main` is 43-06's).

## Threat register: mitigations as executed

| Threat | As executed |
|--------|-------------|
| T-43-13 | accepted as planned; masking pinned by the four-plant test, passed |
| T-43-39 | `test_a_dropped_supplied_class_fails_with_its_demo3_cause` passed |
| T-43-07b | `test_the_applicability_check_agrees_with_the_launcher_original` and `test_unbound_applicability_is_blocked_before_consumption` (3 sets) passed |
| T-43-40 | `test_a_sealed_run_replays_byte_for_byte` and `test_replay_reports_each_planted_difference` passed |
| T-43-41 | `test_the_terminal_golden_is_independently_consistent` passed; the golden was written only on a digest match |
| T-43-11b | `test_replay_reads_the_cross_check` passed |
| T-43-42 | store snapshot unchanged by replay (and by the KeyError leg); import-line diff count 0 |
| T-43-51 | both REPLAY_STOP_DIFFERS controls passed |
| T-43-50, T-43-54 | accepted as planned; the raised-run leg and the KeyError leg passed |
| T-43-15 | DEMO-0 sweep: UNEXPECTED [] / ERRORS [] |
| T-43-55 | the TERMINAL_UNREBUILDABLE leg and `test_the_replay_codes_equal_their_names` passed |
| T-43-34b | the REPLAY_CORPUS_MISMATCH leg passed |
| T-43-27 | `tests/test_run_service_pins.py` and `tests/test_demo3_fixture_run_goldens.py` passed in B and post |
| T-43-28 | partition and six-tools tests passed in A and post |
| T-43-10 | every command used `./.venv/Scripts/python.exe`; the golden script asserted the in-repo module origin |
| T-43-16 | porcelain was 268 after each commit; name-status was exact |

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: commits `56c3ee4130` and `0013881118`; HEAD is `0013881118`.
- FOUND: `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `tests/test_run_service_entry_sources.py`
  and `tests/test_run_service_replay.py`, each `i/lf w/lf`.
- FOUND: complete `$SP/43-05-post-b.txt` with its final summary line.
- After the sweep, no venv python process was running (`ps` count 0).
- This SUMMARY is left uncommitted for the orchestrator.
