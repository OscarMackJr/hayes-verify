---
phase: 32-demo-1-acceptance-certification
plan: 02
subsystem: testing
tags: [replay, demo1b, certifying-record, byte-identity, strict-identity, governance]

requires:
  - phase: 32-01
    provides: replay driver, sealed-package helper, skip-site and leak-scope checks, RED ledger
provides:
  - the named real-package test over the one sealed DEMO-1B package
  - docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json (digest-only record) and its closed schema
  - nine tests pinning the record (file total 25)
affects: [32-03, 32-04, 32-05]

key-files:
  created:
    - docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json
    - docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.schema.json
  modified:
    - tests/test_demo1b_live_package_replay.py
    - tests/test_demo1b_consumption_record.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md

requirements-completed: []  # ACCEPT-01's evidence is produced here; the orchestrator ticks it by hand after its own re-run

duration: ~2h (dominated by the 56-minute DEMO-0 sampling run)
completed: 2026-10-02
---

# Phase 32 Plan 02: The sealed package replays byte-identically Summary

**The one sealed DEMO-1B package replays byte for byte from its own retained responses under the netblock, under strict identity with the two clock readings and the HEAD identity injected and named, and the measurement is committed as a digest-only record bound to the printed report by sha256.**

## Baseline

N0 (`git status --porcelain | wc -l`) at start: **265** (required 265). After every commit: 265, `evidence` untracked count 0, protected-path diff `EXIT=0`. Final, after the summary commit: 265.

## Tasks and commits

| Task | Commit | Files |
| ---- | ------ | ----- |
| 1. Named real-package test (16 tests) | `8d8ff98f62` | replay test file, `tests/test_demo1b_consumption_record.py` (one line), ledger |
| 2. Schema, certifying measurement, record, binding tests (21) | `10515a776c` | schema, record, replay test file, ledger |
| 3. What the record may say (25) | `1aa6235065` | replay test file, ledger |

## Measurement

- `measured_at_head`: `8d8ff98f62afd5854cb86c59e3db20d41eb3399d`.
- Command (the record's `command`, the test file's `CERTIFYING_COMMAND`): `./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock "tests/test_demo1b_live_package_replay.py::test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses"`.
- Summary line: `1 passed in 8.09s`; exit code 0; netblock on.
- `output_sha256` (sha256 of the printed canonical report text): `ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c`. An earlier run at Task 1 printed the identical text, so the digest is deterministic.
- Record sha256: `71d73e2c4fe1795a0dc09c0db0d5fde32c1f5364f3082df692c96edc6ac78082`. Schema sha256: `fff7f76327cef40e591686035de36bfc0e2301bef8363b6186a35fbdb35ae20c`.
- Sealed and replayed package sha256, both: `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`, as pre-registered.
- Report: 12 artifacts, 24 retained files, 12 consumed, none unconsumed, 2 clock readings consumed, `package_differing_pointers` `[]`; 12 distinct `.json` and 6 distinct `.body` digests (25 sealed digests named). Injected: start `2026-10-01T22:22:30Z` (equal to the consumption record's `started_at_utc`), finish `2026-10-01T22:22:40Z`, `hayes_commit` `016d0e73d8e6e69054dd2dc7c1e4c0b89b0d2e54`, `head_injected` true. All sampled values match the orchestrator's pre-registered ground truth.
- The measured source equals the sealed run's source: no path under `src/`, `schemas/` or `tests/fixtures/demo1b/` differs between the sealed commit and `measured_at_head` (`test_no_source_or_schema_changed_between_the_sealed_commit_and_the_measured_commit`).

**CRLF note for the orchestrator's re-run.** Under `-s` on Windows the report lines are printed with CRLF line endings (stdout newline translation). Normalise CRLF to LF in the text between the two marker lines before hashing; then its sha256 equals `output_sha256`. Hashing the raw CRLF text will not match.

## Pytest summary lines (verbatim)

- Task 1: named test `1 passed in 7.25s`; file `16 passed in 76.40s (0:01:16)`; P32-S1 plus run-record sink after the ruling `65 passed in 23.97s` (the first attempt, before the ruling, was `1 failed, 64 passed in 25.63s`).
- Task 2: file `21 passed in 79.78s (0:01:19)`; verify run `63 passed in 101.12s (0:01:41)`.
- Task 3: file `25 passed in 80.37s (0:01:20)`; P32-S1 `42 passed in 23.69s`.
- P32-S2 (1): `92 passed in 9.33s`. P32-S2 (2), all `tests/test_demo0_*.py`: `1119 passed in 3391.71s (0:56:31)`.

## RED evidence

Twelve per-check REDs (4 per task), each a failing assertion of the named test (none an import or missing-file error), each followed by a restore whose sha256 equals the pre-mutation backup. All are in `32-RED-OBSERVATIONS.md`, which is append-only: each commit shows 0 removed lines.

## Deviations from Plan

**1. [Planning defect] `_RUN_BINDING_TEST_MODULES` not in `files_modified`; resolved by developer ruling "Add to pinned set (Recommended)".**
- **Found during:** Task 1 sampling (P32-S1). Importing the run entry module, as the plan prescribes, makes the replay test file a run-binding test module, so `tests/test_demo1b_consumption_record.py::test_the_binding_reach_sweep_fires_on_planted_sources` failed (`binders` held the extra item `test_demo1b_live_package_replay`).
- **Stopped under D32-17** and reported. The developer's selection, relayed by the orchestrator, was "Add to pinned set (Recommended)".
- **Fix:** one additive line, `"test_demo1b_live_package_replay",`, in `_RUN_BINDING_TEST_MODULES` (`git diff --numstat` read `1	0`), in Task 1's commit `8d8ff98f62`. Nothing else in that file changed. The new binder stays constrained by `test_the_replay_driver_never_references_the_run_entry_main` and the existing reach sweeps; both are green.

**2. [Plan interpretation] One assertion-order move in the named test.** In `test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses`, `package_differing_pointers == []` and `package_bytes_equal` are asserted before `identity_holds(report)`, so a failure prints the differing pointer keys (the plan's RED observations name them). No assertion was added, removed or weakened.

**3. [Plan interpretation] Constants in the schema.** `retained_file_count`, `consumed_artifact_count` and `clock_readings_consumed` carry `const` (24, 12, 2) in addition to the pinned constraints. Integers still appear only at the five named fields.

**4. [Process] Bash heredoc for Task 3's code failed to parse before writing anything; the same text was then added with the Edit tool.** No file was changed by the failed call. No forbidden command (`git clean`, `reset`, `stash`, `checkout --`, `restore`, bare `python`, `--basetemp`, `ruff --fix`, repo-wide ruff) was attempted. `.gitignore`, STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched.

## Auth gates

None.

## Known Stubs

None.

## Threat Flags

None. No new network endpoint, auth path or file access outside the replay's own OS temp directory; the record holds digests, commits, instants and pinned constants only (`test_the_replay_record_is_digest_only`).

## Notes for the orchestrator

Re-run `CERTIFYING_COMMAND` yourself, extract the text between the two marker lines, normalise CRLF to LF, and confirm its sha256 equals the committed record's `output_sha256` (`ca8e761f...c106c`). Record your own summary line and that digest. A mismatch stops the phase before 32-03.

## Self-Check: PASSED

Files present: `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json`, `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.schema.json`, `tests/test_demo1b_live_package_replay.py`, the ledger. Commits `8d8ff98f62`, `10515a776c`, `1aa6235065` are in the log.
