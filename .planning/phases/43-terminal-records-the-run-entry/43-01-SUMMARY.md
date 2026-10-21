---
phase: 43-terminal-records-the-run-entry
plan: 01
subsystem: run-service store and chain
tags: [D43-02, R43-01, TERM-01, TERM-04, run-store, manifest]
requires: []
provides:
  - "run manifest binds fixture_corpus_sha256 (builder, well-formedness check, schema, submit_request)"
  - "run store: publish_package, publish_terminal_record, read_sealed_files, PACKAGE_FILE_NAME, TERMINAL_FILE_NAME"
affects: [43-04, 43-05]
tech-stack:
  added: []
  patterns: ["both sealed publishes go through one private _publish_run_file into the existing _publish_exclusive"]
key-files:
  created:
    - tests/test_run_service_store_sealed.py
  modified:
    - src/hayes_verify/run_service_chain.py
    - schemas/run_service_manifest.schema.json
    - src/hayes_verify/run_service_store.py
    - tests/test_run_service_chain.py
    - tests/test_run_service_store.py
    - tests/test_run_service_store_records.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Package file name inside runs/<run_id>/ is package.json (planner discretion, as planned)"
  - "Schema `required` list kept in sorted order (fixture_corpus_sha256 inserted between ems_authority_pin and hayes_code_commit)"
metrics:
  completed: 2026-10-20
  tasks: 2
  files: 9
status: COMPLETE -- developer stop of 2026-10-20 (DEMO-0 sweep cut off) closed 2026-10-21 by a complete rerun, UNEXPECTED [] / ERRORS []; see Resolution
---

# Phase 43 Plan 01: Corpus-digest binding and sealed-file store surface Summary

The run manifest now binds an injected, validated `fixture_corpus_sha256` (D43-02). The run
store has three narrow public functions for the two sealed files (R43-01). Each sealed file is
published once under a fixed name, only into an opened run, behind the root and link checks,
through the existing exclusive publish. Both commits landed and every run that completed was
green. **But the plan's last step, the DEMO-0 sweep, was cut off before its summary line. That is
a developer stop (rule 14), so this plan is not complete. Plan 43-02 must not start until the
sweep has been read.**

## N0 and porcelain

- N0 = 268 (`git status --porcelain | wc -l`), the same as the pre-registered 268.
- After commit A: 268. After commit B: 268. After the cut-off sweep: 268.
- Writing this SUMMARY.md adds one untracked path, so the count is 269 until the orchestrator
  commits it. I created no other path in the repository. Scratch scripts and logs are in the
  session scratchpad.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 | `b4999cdd63` | feat(43-01): bind the fixture corpus digest in the run manifest (D43-02) |
| 2 | `938f5213f1` | feat(43-01): narrow sealed-file publish and read surface in the run store (R43-01) |

`git show --name-status --format= HEAD`:
- A: `M` for the six named files exactly.
- B: `M src/hayes_verify/run_service_store.py`, `M tests/suite_estimates.json`,
  `M tests/suite_shards.json`, `A tests/test_run_service_store_sealed.py`.

## Summary lines (verbatim)

| Output file | Run | Summary line |
|-------------|-----|--------------|
| `$SP/43-01-a.txt` | Task 1 verify (8 files) | `219 passed in 31.17s` |
| `$SP/43-01-sealed-single.txt` | new file alone (used for the estimate) | `10 passed in 4.67s` |
| `$SP/43-01-b.txt` | Task 2 verify (8 files) | `222 passed in 40.68s` |
| `$SP/43-01-post.txt` | line-length, shard partition, six-tools, untracked pin, consumption sweep | `46 passed in 155.24s (0:02:35)` |
| `$SP/43-01-post-b.txt` | every `tests/test_demo0_*.py` (31 files), `-rA` | **NONE: cut off** |

## Developer stop: DEMO-0 sweep cut off

- Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo0_*.py > "$SP/43-01-post-b.txt" 2>&1`.
  It was launched through `run_in_background` after commit B, at porcelain 268.
- The output file is 1006 bytes, last written at 23:42 local time. It holds 12 full progress
  lines up to `[ 77%]` and then a partial line of 34 dots. About 898 tests had reported. There is
  no `short test summary info` section and no final summary line. The background shell then
  printed `done` and exited 0, but by then the pytest process had gone.
- The progress line ending at `[ 77%]` shows two `F` characters. `-q` progress does not name
  them. The two `tests/test_demo0_summary.py` provenance ids in `EXPECTED_FAILED_IDS` are a
  plausible match, but **that is not established**. With no summary section, the scratch script
  `$SP/sweep_check.py` cannot produce `UNEXPECTED []` / `ERRORS []`.
- I did not establish the cause. Not established either way: whether something outside this plan
  ended the process. During the session, `C:\temp\standars\ems\.venv` python processes appeared
  and exited independently, and the guard once denied a launch because "a pytest is already
  running" (an EMS-side process). I did not rerun the sweep (rule 14: a cut-off run is never a
  result, and I explain no divergence away).
- **Needed to close the plan:** a complete DEMO-0 sweep whose `-rA` FAILED/ERROR ids, checked by
  `$SP/sweep_check.py` against `EXPECTED_FAILED_IDS`, print `UNEXPECTED []` and `ERRORS []`.

## Pre-registered figures as confirmed

- `manifest_for` call sites: 10 in `tests/test_run_service_chain.py` (the rewrite script asserted
  10 and rewrote 10), 1 in `tests/test_run_service_store.py`, 1 in
  `tests/test_run_service_store_records.py`, 1 in `src` (`run_service_store.py`). No other caller
  exists: `release_integrity.py` matched only as the substring `manifest_for_checksum_inventory`.
- `submit_request` direct sites in `tests/test_run_service_store.py`: 3 calls plus 2 `submitted`
  dicts, as registered. `tests/test_run_service_store_journal.py` needed no edit.
- Mutation count: `11 + 1 + 8 + 2 + 1 + 1 + 1 + 1` (26) became `12 + 1 + 10 + 2 + 1 + 1 + 1 + 1`
  (29), and `test_the_manifest_builder_agrees_with_its_schema` passed with the new count.
- Canonical manifest for `HAYES_COMMIT = sha1(b"phase 43 stand-in hayes commit")`, the clean
  corpus digest `37ef4b68...3f31`, `VALID_REQUEST` and `VALID_AUTHORIZATION`: 1482 bytes, sha256
  `570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687`. Both are confirmed by
  `test_an_opened_run_binds_the_corpus_digest_in_its_manifest`, which asserts the length and the
  digest.
- `PUBLIC_FUNCTIONS` was not edited. `git diff HEAD~1 HEAD -- tests/test_run_service_store.py | grep -c PUBLIC_FUNCTIONS`
  printed 0 for commit A, and `git diff --quiet HEAD~1 HEAD -- tests/test_run_service_store_gates.py tests/test_run_service_store.py`
  gave EXIT=0 for commit B.

## Phase 42 sites actually edited (commit A)

- `tests/test_run_service_chain.py`:
  - `FIXTURE_CORPUS_SHA256` added after `TERMINAL_SHA256`;
  - `"fixture_corpus_sha256"` added to `MANIFEST_KEYS` and `MANIFEST_DIGEST_KEYS`;
  - `fixture_corpus_sha256=FIXTURE_CORPUS_SHA256` added to the 10 `manifest_for` calls, each
    wrapped;
  - one assertion added after the `hayes_code_commit` assertion in
    `test_the_manifest_binds_every_ruled_input`;
  - pinned count changed to `12 + 1 + 10 + 2 + 1 + 1 + 1 + 1`.
- `tests/test_run_service_store.py`:
  - `FIXTURE_CORPUS_SHA256 = "c" * 64` added after `HAYES_COMMIT`;
  - keyword added to `_manifest()` and to the 3 direct `submit_request` calls;
  - key added to the 2 `submitted` dicts (each dict rewrapped to stay within 100 columns).
- `tests/test_run_service_store_records.py`:
  - `FIXTURE_CORPUS_SHA256` added after `OTHER_HAYES_COMMIT`;
  - keyword added to `_manifest`;
  - key added to the `arguments` dict of `_submit` before `**_roots(...)`.

No other existing assertion was edited, and no test outside these sites went red in any run that
completed.

## Acceptance checks recorded

- Task 1:
  - `grep -c fixture_corpus_sha256`: 6 in chain, 5 in store (at least 4 and 3 required);
  - `grep -c '"fixture_corpus_sha256"'` in the schema: 2;
  - new count string: 1, old count string: 0;
  - `fixture_corpus_sha256=FIXTURE_CORPUS_SHA256`: 10;
  - schema canonical check: exit 0;
  - `git diff --quiet -- pyproject.toml contracts .gitignore`: EXIT=0.
- Task 2:
  - `^def test_`: 10;
  - the four `^def` names: 4;
  - `os.unlink`: 1;
  - added mkdir/unlink/rename/replace/import lines: 0;
  - `with .* as monkeypatch`: 0;
  - the conftest/`__init__` check: 0;
  - `git ls-files --eol`: `i/lf w/lf`;
  - pyproject/contracts/.gitignore: EXIT=0.
- Lint: `ruff check` on the edited files only printed "All checks passed!" both times. The
  line-length regression gate passed in `$SP/43-01-post.txt`. All new and edited lines are LF, at
  most 100 columns, with no tab and no non-ASCII byte (checked on raw bytes).

## Deviations from Plan

1. **[Rule 3 - Blocking] Schema `required` order.** The scratch script first appended the key at
   the end of `required`. The existing list was sorted, so I re-sorted it before committing (the
   key now sits between `ems_authority_pin` and `hayes_code_commit`). The file is still exactly
   `json.dumps(schema, indent=2, sort_keys=True) + "\n"`.
2. **Concurrency wait (not a code change).** Before the first test launch, the guard denied
   `-m pytest` with "a pytest is already running". The running process was an EMS-venv python
   outside this repository. I waited for it to exit (about 3 minutes) and then launched. I made
   no workaround.
3. **TDD ordering.** Task 2 is `tdd="true"`. I wrote the store functions before the test file, so
   there is no separate RED commit and no RED observation for the ten new tests. Their first run
   was the GREEN `10 passed in 4.67s`. I did no on-disk disarm (rule 8). The read-failure leg is
   in-memory: `Path.read_bytes` is rebound through the `monkeypatch` parameter, the recorder
   proves `read_sealed_files`' own `except OSError` fires, and `monkeypatch.undo()` restores the
   read.
4. **Post-stop collection.** After the cut-off, I ran one read-only
   `--collect-only tests/test_demo0_summary.py` (`44 tests collected in 0.62s`) while gathering
   facts. It wrote nothing and ran no test.

## TDD Gate Compliance

There is no `test(...)` RED commit for Task 2, only `feat(...)` commits (see deviation 3). The
tdd-red-evidence gate cannot parse pytest in any case. I synthesized no TAP.

## Threat register: mitigations as executed

- T-43-01a..g: the named tests exist in `tests/test_run_service_store_sealed.py` and passed
  (`222 passed in 40.68s`). The existing `tests/test_run_service_store_gates.py` passed unchanged
  in the same run.
- T-43-15: **NOT CLOSED.** The DEMO-0 sweep was cut off, and its script did not print
  `UNEXPECTED []`.
- T-43-16: porcelain was 268 after each commit, and the name-status audits listed only the named
  paths.

## Known Stubs

None.

## Self-Check: FAILED

- FOUND: `tests/test_run_service_store_sealed.py`, commits `b4999cdd63` and `938f5213f1`.
- MISSING: a complete `$SP/43-01-post-b.txt` with a final summary line, and the scratch script's
  `UNEXPECTED []` / `ERRORS []`. Developer stop.

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f4fd3b16-b73f-4ae1-8574-cba7146bd4a9\scratchpad`

## Resolution (2026-10-21, orchestrator)

The sections above are kept as written at the stop. On resumption the developer was shown the
stop and said "resume", then "continue to 43-02 when it's clean". The orchestrator reran the
cut-off sweep once, unchanged, at HEAD `938f5213f1` with porcelain 269 (268 plus this file), and
no other pytest process for this repository running.

- Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock` over every
  `tests/test_demo0_*.py`, run in the background through PowerShell (a first launch through Git
  Bash hit the start-up crash, exit 5, `add_item`, and ran nothing).
- Output: `$SP2/43-01-post-b.txt`. Summary line, verbatim:
  `4 failed, 1115 passed in 5280.10s (1:28:00)`. pytest exit 1.
- Checker: `$SP2/sweep_check.py` (a byte-identical copy of `$SP/sweep_check.py`) against
  `EXPECTED_FAILED_IDS` of `scripts/suite_shard_tools.py` printed `UNEXPECTED []` and `ERRORS []`.
  The four FAILED ids, all in `EXPECTED_FAILED_IDS`:
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
  - `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`
  - `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- The cut-off run's cause is still not established. This rerun does not explain it; it replaces
  the missing result.
- T-43-15: **CLOSED** by this rerun.

### Self-Check (rerun): PASSED

- FOUND: a complete `$SP2/43-01-post-b.txt` with its final summary line, and `UNEXPECTED []` /
  `ERRORS []`.

`$SP2` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad`
