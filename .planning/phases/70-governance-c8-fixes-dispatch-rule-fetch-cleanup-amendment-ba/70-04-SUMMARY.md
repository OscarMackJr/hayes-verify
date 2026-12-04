---
phase: 70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba
plan: 04
subsystem: v67-run-package
tags: [RFIX-02, RFIX-03, CR69-WR-03, CR69-WR-04, D70-02, D70-05, D70-06, R70-02, load-bearing]
requires: [70-01, 70-02, 70-03]
provides:
  - "docs/v67_run_package/: RUN_PACKAGE.md, WALKTHROUGH.md, CLAUDE_MD_AMENDMENT_DRAFT.md (base named by 8091 bytes + sha256 0555b210...; distinct placeholders)"
  - "tests/test_v67_run_package.py: 15 nodes; base, base-statement, placeholder and retained-set pair checks with four in-memory load-bearing legs"
  - "tests/suite_shards.json: shard-6 +test_v67_run_package.py, collected 3506, unsharded_collected 9556"
affects: [Phase 72 (RPKG-01 adds the request and authorization drafts to docs/v67_run_package/), Phase 73 (RAMD-01 append; the base test allows appended bytes)]
tech-stack:
  added: []
  patterns: ["lexical Windows path compare via PureWindowsPath(ntpath.normcase(ntpath.normpath(p)))", "in-memory disarm via pytest.MonkeyPatch.context() as patch on THIS module"]
key-files:
  created:
    - docs/v67_run_package/RUN_PACKAGE.md
    - docs/v67_run_package/WALKTHROUGH.md
    - docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md
    - tests/test_v67_run_package.py
  modified:
    - tests/suite_shards.json
decisions:
  - "D70-02, D70-05, D70-06, R70-02 implemented as ruled"
  - "Agent pick (not a ruling): placeholder spelling <ABS RETAINED PARENT>, <ABS STORE ROOT>, <ABS INPUTS DIR>"
metrics:
  completed: 2026-12-04
  tasks: 3
  files: 5
---

# Phase 70 Plan 04: v6.7 run package with a named CLAUDE.md base and a refused retained-set pair (RFIX-02, RFIX-03) Summary

The new `docs/v67_run_package/` names the amendment base by length and sha256 ("appended at the end
of CLAUDE.md, whose committed base is 8091 bytes, sha256
`0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`"), with no bare byte offset.
Its two `!` commands keep the fetch output, the store root and the inputs on distinct placeholders,
and the run's `--retained-set` equals the fetch's `--out`. `tests/test_v67_run_package.py` enforces
the base, the statement and the pair, each with a load-bearing leg that works in memory. It also
shows that the committed v66 package fails the v67 checks. The v66 package and its test are
byte-unchanged.

## Commits

| Id | Hash | Subject | Files |
|----|------|---------|-------|
| C70-DOCS | a9492a6785552cf6c5de29fc4345510732e46521 | docs(70-04): v6.7 run package docs -- named amendment base, disjoint directories (RFIX-02, RFIX-03, D70-02) | A docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md, A docs/v67_run_package/RUN_PACKAGE.md, A docs/v67_run_package/WALKTHROUGH.md |
| C70-PKG | 6c649c0d956cbb9fcfe7cb850759bf00a10ab045 | test(70-04): v6.7 package checks -- named CLAUDE.md base, retained-set pair (RFIX-02, RFIX-03) | M tests/suite_shards.json, A tests/test_v67_run_package.py |

PLAN_BASE 6378d368916ee54967ddb9e590ee258450b63430. Plan sha256
`15baaa77596de66727e7124035255a3c21162db946df3c85cbb46669fb895021` matched at start.

## Pre-registered facts (Step 0, `70-04-start.txt`): all matched

- `e1d67fed21:CLAUDE.md` and `HEAD:CLAUDE.md`: 8091 B, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- `1673c996d8:CLAUDE.md`: 9477 B, sha256 `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`, first 8091 B sha256 `2752cadac727fd8890334261ddca374fd40e3d136191369808262816890f324f`.
- `e1d67fed21^` = `1673c996d801602c33cd48438fcc0d44299df653`; last CLAUDE.md commit = `e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1`.
- `tests/suite_shards.json` blob `2031d849969c9dd526d70c04b84f19cb085d3e6d`; shard-6 99 files, collected 3485; unsharded 9535 = 57+1534+1656+1498+1305+3485; shard-6 sorted, with test_v66_run_package / test_v67_repin / test_v6_closing_gate at indices 95/96/97.
- `docs/v66_run_package/` holds 5 files.

## Task 2 evidence

- `70-04-pkg.txt` (`-s`): `15 passed in 0.97s`; four RED lines:
  - `RED test_the_claude_md_base_check_is_load_bearing AssertionError`
  - `RED test_the_base_statement_check_is_load_bearing AssertionError`
  - `RED test_the_retained_set_clause_is_load_bearing AssertionError`
  - `RED test_the_overlap_clause_is_load_bearing AssertionError`
- Load-bearing (in memory, `pytest.MonkeyPatch.context() as patch`, no on-disk disarm). Each leg is armed green, then disarmed with `pytest.raises(AssertionError)`, then the `is` identity of the restored attribute is checked and the leg is green again:
  - `_prefix_sha256` set to `lambda _blob: CLAUDE_BASE_SHA256`: the flipped-byte cases (offsets 100 and 8090) are no longer refused, so the leg turns red.
  - `base_statement_problems` set to `lambda *_: []`: the planted "past byte 8091" text and the v66 draft are no longer refused, so the leg turns red.
  - `retained_set_mismatch` set to `lambda *_: False`: the planted `<ABS INPUTS DIR>` retained set is no longer refused, so the leg turns red.
  - `paths_overlap` set to `lambda *_: False`: the equal, parent, child and case-variant store roots, and the v66 pair, are no longer refused, so the leg turns red.
- RED evidence (the task is not TDD). There is no RED run of the new file, because the docs it reads were committed in Task 1. The RED proxy runs in memory: tests 4 and 12 assert that the committed v66 texts fail the v67 base, placeholder and pair checks (v66 pair returns `["store root and retained set overlap"]`), and the four legs above turn their planted cases red when disarmed. No ImportError was used as RED.
- Collect: `70-04-collect-fetch.txt` `44 tests collected` (38 before 70-03, a delta of +6); `70-04-collect-pkg.txt` `15 tests collected`.
- Manifest: shard-6 collected 3485 + 6 + 15 = 3506; unsharded_collected 9535 + 21 = 9556 (sum of the six shards = 9556); shard-6 has 100 files and is sorted; seconds unchanged; LF only. `70-04-collect-shard6.txt`: `3506 tests collected in 12.45s`.
- `70-04-partition.txt`: `11 passed in 2.35s`. `70-04-lint.txt`: `8 passed in 3.43s`. `ruff check tests/test_v67_run_package.py`: `All checks passed!`.
- Acceptance greps: the two named defs, count 2; `^import subprocess|as monkeypatch|as inspect|len\(.*\) == 8091`, count 0; lines over 100 columns, 0; tabs, 0.
- Dispatch check: `PLANS 4` / `PROBLEMS 0`.

## Phase-end targeted gate (Task 3; one pytest at a time, background, `-p tests.aa4_suite_netblock`)

| k | Run | Summary line (file `70-04-gate-k.txt`) |
|---|-----|------|
| 1 | the 8 D70-01 node ids | `8 passed in 64.10s (0:01:04)` |
| 2 | tests/test_riskmvp_fetch.py | `44 passed in 3.45s` |
| 3 | tests/test_v67_run_package.py | `15 passed in 0.86s` |
| 4 | tests/test_suite_shard_partition.py | `11 passed in 1.72s` |
| 5 | tests/test_lint_line_length_regression.py | `8 passed in 2.79s` |
| 6 | tests/test_v61_closing_gate.py + tests/test_v62_closing_gate.py | `61 passed in 143.43s (0:02:23)` |
| 7 | tests/test_v61_closing_packet.py | `41 passed in 390.97s (0:06:30)` |
| 8 | test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled | `1 passed in 0.95s` |
| 9 | tests/test_v66_run_package.py + tests/test_v66_gate_records.py | `15 passed in 0.67s` |
| 10 | tests/test_aa4_suite_credential_sweep.py | `29 passed in 74.25s (0:01:14)` |
| 11 | test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record | `1 passed in 28.31s` |
| 12 | tests/test_demo1a_profile_boundaries.py | `23 passed in 3.09s` |

No full suite was run and no network was used. No `!` command was run.

## Records (measured by bytes, `70-04-records.txt`)

- RFIX-02 precondition: `e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1:CLAUDE.md` is 8091 B, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`. HEAD:CLAUDE.md is 8091 B with the same sha256, and the sha256 of its first 8091 B is `0555b210...3d7ee2`. `git rev-parse e1d67fed21^` = `1673c996d801602c33cd48438fcc0d44299df653`. `git log --format=%H -n 1 -- CLAUDE.md` = `e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1`.
- SC1 order: FIRST_SRC = `3a1865df5204f14269715c8d1a10b9d240494921` (test(70-02)) sits at line 9 of `git rev-list --reverse e1d67fed21..HEAD`, and C70-RULE `35b1578a6e89a0cd8e66776323183004418152db` sits at line 7. `git rev-list FIRST_SRC | grep -cx C70-RULE` prints `1`, and C70-RULE != FIRST_SRC.
- Phase surface, `git diff --name-only e1d67fed21 HEAD -- . ':!.planning'`, is exactly the ten R70-04 paths: docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md, docs/v67_run_package/RUN_PACKAGE.md, docs/v67_run_package/WALKTHROUGH.md, src/hayes_verify/riskmvp_fetch.py, tests/suite_shards.json, tests/test_riskmvp_fetch.py, tests/test_v61_closing_gate.py, tests/test_v61_closing_packet.py, tests/test_v62_closing_gate.py, tests/test_v67_run_package.py.
- Frozen and never-edited paths: `git diff --quiet e1d67fed21 HEAD -- docs/v66_run_package tests/test_v66_run_package.py CLAUDE.md .gitignore pyproject.toml tests/v61_closing_gate.py tests/v61_closing_packet.py tests/v62_closing_gate.py tests/v62_closing_packet.py tests/test_v62_closing_packet.py` exits 0, and each path also exits 0 on its own.
- Dispatch check: `PLANS 4`, `PROBLEMS 0`; `--self-test` last line `SELF-TEST 70/70`.
- `git status --porcelain | wc -l`: 266, equal to PORC0.

## SC5: outcome changes named by the plan

- The 8 D70-01 nodes went from red to green (70-02).
- `test_riskmvp_fetch.py::test_an_existing_output_directory_is_refused` stays green through its plan-named edit (70-03).
- `test_suite_shard_partition.py` stays green through the manifest edit in C70-PKG.
- All other changes are additions only: 6 new fetch nodes (70-03) and 15 new v67 package nodes. Every other gate run was green and unchanged.

## Agent picks (each an agent pick, not a ruling)

- The "appended at the end of CLAUDE.md ... base" wording, and the test that fails when the committed first 8091 bytes differ (agent pick, not a ruling).
- The pair check lives in the v67 package test helper, not in a new `src/` command (agent pick, not a ruling).
- The placeholder spelling `<ABS RETAINED PARENT>`, `<ABS STORE ROOT>`, `<ABS INPUTS DIR>` (agent pick, not a ruling).
- The request and authorization drafts are not created here; they come in Phase 72 (RPKG-01), and the docs say so (agent pick, not a ruling).
- The v66 package is read through committed blobs (never written) to show that it fails the v67 checks (agent pick, not a ruling).

## Deviations from Plan

- [Minor] The test imports `re` in addition to the listed imports. `placeholder_problems` reads raw command tokens in which a `<...>` placeholder contains spaces, so `shlex` cannot keep it as one token. The regex `(?:<[^<>]*>|[^\s<])+` keeps it whole. The pair itself is still taken only from the real parsers.
- [Minor] Constants `PRE_SWAP_LENGTH`, `RETAINED_PARENT`, `STORE_ROOT`, `INPUTS_DIR`, `FETCH_MODULE`, `RUN_MODULE`, `MISMATCH` and `OVERLAP` were added for readability. `V66_PACKAGE_DIR` is a repository-relative string that is read only through `packet46.blob_at` at HEAD, never as a working-tree Path.
- [Minor] The lint-regression run in Task 2 was backgrounded with a shell `&` instead of run_in_background. It ran alone (process check showed 1 pytest, then 0), and its summary was read from `70-04-lint.txt`.
- `ruff format --check` would reflow the parenthesised hex literals. That is not the lint contract, which is ruff check plus the line-length regression gate (both green). The v66 style of parenthesised literals was kept on purpose.

## Self-Check: PASSED

The three docs, the test file and the manifest edit are present at HEAD. Commits a9492a6785 and 6c649c0d95 are in `git log`.
