---
phase: 43-terminal-records-the-run-entry
plan: 03
subsystem: run-service pinned applicability
tags: [D43-04, SVC-02, SC5, T-43-06, T-43-07a, T-43-29, T-43-30]
requires: ["43-02"]
provides:
  - "docs/run_service/PINNED_APPLICABILITY_RECORDS.json: the 21 stamped real-authority records, canonical bytes, 13711 bytes, sha256 149c4187...d61d"
  - "tests/test_run_service_applicability_pin.py: PINNED_RECORDS_SHA256 plus 4 tests (digest, triple binding, fresh-resolution drift, location), on shard-6"
affects: [43-06]
tech-stack:
  added: []
  patterns:
    - "committed canonical record equal to a fresh build, re-resolved once per module"
key-files:
  created:
    - docs/run_service/PINNED_APPLICABILITY_RECORDS.json
    - tests/test_run_service_applicability_pin.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Planner discretion applied as written: the file is docs/run_service/PINNED_APPLICABILITY_RECORDS.json; the constant is PINNED_RECORDS_SHA256 in the pin test"
metrics:
  completed: 2026-10-21
  tasks: 2
  files: 4
status: COMPLETE
---

# Phase 43 Plan 03: Pinned real-authority applicability records Summary

The 21 real-authority records, resolved once at the confirmed EMS pin through
`fixture_package_launcher.resolve_real_applicability`, are committed as canonical bytes in
`docs/run_service/PINNED_APPLICABILITY_RECORDS.json`. The digest, length and binding were measured
first, and all six figures equal the pre-registered ones. Four named tests on shard-6 pin the
digest, the binding to the confirmed triple, byte equality with a fresh resolution, and the
file's location outside the protected trees.

## N0 and porcelain

- N0 = 268 (`git status --porcelain | wc -l`), the same as the pre-registered 268. No venv
  python process was running at the start (`ps` count 0).
- Before commit A: 269 (the new `docs/run_service/`). After commit A: 268.
- Before the single-file run: 270 (new test file plus modified shards). Before commit B: 271.
  After commit B: 268. After the post-commit run: 268.
- Writing this SUMMARY.md adds one untracked path, so the count is 269 until the orchestrator
  commits it. All scratch scripts and logs are in `$SP`. None is in the repository.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 | `049f73e6f1` | feat(43-03): pinned real-authority applicability records at the confirmed EMS pin (D43-04) |
| 2 | `2c36af349a` | test(43-03): pinned applicability digest, binding and fresh-resolution drift on shard-6 (D43-04) |

Output of `git show --name-status --format= HEAD` after each commit:
- A: `A docs/run_service/PINNED_APPLICABILITY_RECORDS.json`.
- B: `M tests/suite_estimates.json`, `M tests/suite_shards.json`,
  `A tests/test_run_service_applicability_pin.py`.

Baseline checks after each commit: `git diff --quiet -- pyproject.toml src schemas contracts
.gitignore; echo EXIT=$?` printed `EXIT=0`, and the conftest/`__init__` check printed `0`.
`git ls-files --eol` showed `i/lf w/lf` for both new files.

## Pre-registration measurement (Task 1), verbatim

`$SP/43-03-measure.txt` (stdout of `$SP/pin_measure.py`, which writes nothing):

```
LEN 13711
SHA 149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d
CR 0
KIND DEMO3_FIXTURE_RUN_PACKAGE
BOUND True
IDS True
```

The resolution's seconds went to stderr (`$SP/43-03-measure-err.txt`):
`# seconds 97.12; module C:\temp\standars\hayes-verify\src\hayes_verify\fixture_package_launcher.py`.
This confirms that the launcher came from this repository (T-1-28).

`$SP/43-03-write.txt` (from `$SP/pin_write.py`, which re-resolves, re-gates on the figures,
writes with mode `xb` and re-reads):
`WRITTEN SHA 149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d`. Its stderr
says `# seconds 102.36`.

The Task 1 verify one-liner exited 0.

## Summary lines (verbatim)

| Output file | Run | Summary line |
|-------------|-----|--------------|
| `$SP/43-03-single.txt` | pin test file alone (used for its estimate) | `4 passed in 72.49s (0:01:12)` |
| `$SP/43-03-b.txt` | Task 2 verify: pin, pins, partition, six-tools | `46 passed in 102.18s (0:01:42)` |
| `$SP/43-03-post.txt` | post-commit: line-length, partition, six-tools, untracked-files pin, credential sweep | `46 passed in 102.34s (0:01:42)` |

The two `46` totals are a coincidence. Per-file PASSED counts:
- b: pin 4, pins 6, partition 11, six-tools 25.
- post: line-length 8, partition 11, six-tools 25, untracked-files 1, credential 1.

Neither file contains a FAILED or ERROR line.

Estimate added: `tests/test_run_service_applicability_pin.py` 72.49 /
`"4 passed in 72.49s (0:01:12)"`. That form matches `_FINAL_RE` in
`scripts/suite_shard_tools.py`, and the estimates test passed in both later runs. The shard-6
`collected` (1735) and `seconds` (2923.06) are unchanged, and the row is in sorted position
directly before `tests/test_run_service_authorization.py`.

## Acceptance checks recorded

- `grep -c "^def test_"` printed 4, `149c4187` printed 1, and `with .* as monkeypatch` printed 0.
  A grep for `CONSUMPTION|AUDIT|demo1b|riskmvp|import *` printed 0.
- Lint: `ruff check` and `ruff format --check` were run on the new test file only, and both are
  clean. The JSON edits are LF, with 0 CR. The new test file has 0 CR, 0 tab and 0 non-ASCII
  bytes, and its longest line is 97 columns. The line-length regression gate passed in the
  post run, after commit B.

## Deviations from Plan

1. **Lint-driven import form.** The first draft used `import hayes_verify.X as X` for
   `demo3_fixture_run` and `fixture_package_launcher`. Ruff flagged this as PLR0402, so I changed
   it by hand to `from hayes_verify import demo3_fixture_run, fixture_package_launcher` (no
   `--fix`), before any test run and before commit B.
2. **Resolution time.** It measured 97.12 s, 102.36 s, and about 72 s inside the test file. The
   plan's "about 62 s" was not a gated figure. I record the difference and did not explain it
   away. Every gated figure (length, digest, CR, kind, bound, ids) matched exactly.
3. **Extra in-test assertions** beyond the plan's list, all additive:
   - `chain.sha256_hex` agrees with `hashlib`.
   - `len(records) == 21`.
   - `evaluators.EMS_AUTHORITY == "EMS_AUTHORITY"`.
   - `PINNED_PATH.is_file()`.

   I did no on-disk disarm. The two in-memory negative controls the plan names (one byte
   changed; the first record's blob changed) are in the tests.

## Not run / not established

- No DEMO-0 sweep and no full suite. The plan calls for neither.
- The drift test reads the sibling EMS checkout at the pinned commit. Whether EMS HEAD has moved
  was not checked, and this plan does not need it.

## Threat register: mitigations as executed

- T-43-06: `test_the_pinned_records_equal_a_fresh_resolution` and
  `test_the_pinned_file_digest_is_the_constant` passed. The Task 1 pre-registration gate matched
  all six lines before anything was written.
- T-43-07a: `test_the_pinned_records_are_bound_to_the_confirmed_triple` passed.
- T-43-29: `test_the_pinned_file_is_outside_the_protected_trees` passed, and `git diff --quiet`
  gave EXIT=0 after each commit. `.gitignore` is unedited.
- T-43-30: `test_no_real_credential_or_key_material_in_the_repository` passed in the post run.
- T-43-31: accepted, as planned. No writer was added.
- T-43-10: every command used `./.venv/Scripts/python.exe`. The measure script printed the
  launcher's in-repo path.
- T-43-16: porcelain was 268 after each commit, and each name-status audit listed exactly the
  named paths.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: commits `049f73e6f1` and `2c36af349a`, with HEAD at `2c36af349a`.
- FOUND: both new files, each with an LF index entry.
- When I checked, no venv python process of mine was running (`ps` count 0).

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-03`
