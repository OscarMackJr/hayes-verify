---
phase: 40-six-shard-governed-suite
plan: 01
requirements: [SHARD-02, SHARD-03]
commit: 0bee44c6cd
---

# Phase 40 Plan 01: six-shard tool nodes Summary

Twelve additive top-level nodes in `scripts/suite_shard_tools.py` (estimate rule, junit merge,
union check, lightest shard, the eleven expected failed ids), nine named tests with in-memory
planted controls, the one-entry estimates file, and one `files` row in shard-1.

## Facts

- N0 = 265 (porcelain at HEAD 9979faf208). After the commit: 265. Before the commit: 269.
- Production commit: `0bee44c6cd` (one commit, four paths).
- Blobs re-derived: 27e9acbc.., 1e8a21cc.., 1a62803a.. all equal the registered values.
- Shard-1 AST floor after the row: about 1434 (1425 + 9), recorded 1985. Not near the limit.

## Task 1 verify command, both halves, verbatim

```
CHANGED [] LONG 0
ADDED 12 UNSIGNED [] ABSENT []
```
Also: `9 11 [1.0, 0.0, 0.0]`; ruff on both edited files `All checks passed!`;
`git diff --numstat` for the tool `143 0` (0 removed lines).

## Run summary lines, verbatim

- Pre-commit (tools test + partition test file): `20 passed in 10.52s`
- (a) Quick run (partition, pins, measurement, six_tools): `80 passed in 118.09s (0:01:58)`
- (b) Sweeps (five named targets): `12 passed in 26.05s`
- (c) New file alone: `9 passed in 8.44s`

## `git show --name-status --format= HEAD`

```
M	scripts/suite_shard_tools.py
A	tests/suite_estimates.json
M	tests/suite_shards.json
A	tests/test_suite_shard_six_tools.py
```

## Other checks

- `git ls-files --eol`: `i/lf w/lf` for all four paths.
- `git diff --quiet HEAD -- scripts/suite_shard_tools.py` EXIT=0.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0.
- conftest.py / tests/conftest.py / tests/__init__.py present count: 0.
- Manifest vs parent: `True ['tests/test_suite_shard_six_tools.py']` (figures unchanged, one row added).
- Deleted files in the commit: none.
- `grep -c "^def test_"` on the new file: 9.
- No test process left running (count 0).

## Deviations

- During Task 1 a private helper `_is_positive_number` was first written; it would have been a
  thirteenth top-level name. It was removed before any verify run and inlined. No stop was
  triggered because the verify command was never run with it present.
- Ruff ISC004 on one tuple in the new test file was fixed by parenthesising the string, before commit.

## Not verified

- The RED half of each planted control was exercised only as in-memory plants inside the tests
  (as instructed); no on-disk disarm was done, so a disarmed-tool run was not observed.
- Full suite and the other shards were not run.
- Whether the checkpoint (plan 40-03) will accept the tool additions and manifest row: not decided here.
