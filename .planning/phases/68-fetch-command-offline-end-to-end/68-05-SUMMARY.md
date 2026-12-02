---
phase: 68-fetch-command-offline-end-to-end
plan: 05
subsystem: fetch transport tests (gap closure CR68-WR-01, CR68-WR-02)
tags: [gap-closure, R68-14, CR68-WR-01, CR68-WR-02, DFETCH-01, DE2E-01, BASE65]
requires: [68-04]
provides: [16 named fetch tests, re-recorded shard counts]
affects: []
tech-stack:
  added: []
  patterns: [in-memory disarm legs, AST copy pin, 67-12 grouped serial run, 66-04 judge against BASE65]
key-files:
  created:
    - .planning/phases/68-fetch-command-offline-end-to-end/68-05-SUMMARY.md
  modified:
    - tests/test_riskmvp_fetch.py
    - tests/suite_shards.json
decisions:
  - "None ruled here; R68-14 is the ruling in force; agent picks are labelled below"
metrics:
  duration: "about 30 min (runner 5 min 42 s)"
  completed: 2026-12-02
---

# Phase 68 Plan 05: CR68-WR-01 / CR68-WR-02 gap closure (tests only) Summary

Sixteen named tests in `tests/test_riskmvp_fetch.py` (21 -> 37 nodes) now reach all 15 read refusals of the fetch
through `riskmvp_fetch.main`. They pin the 29 copied definitions to their DEMO-1B origin and hold the Phase 30 TLS and
redirect-dispatch gates over the fetch's own `_OPENER`. Every disarm leg turned red in memory: 16 / 12 / 5 RED lines,
exactly as pre-registered. No source file changed. The 20-file targeted rerun at C68-G was judged `REAL_OK` against
BASE65.

Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md`. Rules: 68 § Common (68-01-PLAN.md), scratch prefix `68-05-`.

## Ruling in force

R68-14 (68-PLAN-RULINGS.md), verbatim. The selected option was "Add the tests now (Recommended)", with option text "A
gap plan 68-05 adds tests only, no source change, then reruns the affected test files and re-verifies." The ruling
covers CR68-WR-01 and CR68-WR-02 only. CR68-IN-01..08 are not covered and stay carried; none was touched.

## Fixed values

- P0 `ccf4ecec2de61029aec1de804fd0c8ff7c091d19`
- PLANS_COMMIT `4dc7326c6cc330d6941b2c05594d871b0e8fb25b`. It lists only `A 68-05-PLAN.md`, and its parent is P0.
- PLAN_BASE `4dc7326c6cc330d6941b2c05594d871b0e8fb25b`
- PLAN sha256 `fad583d1b53a3ee5b818d80db302f3ec7b095e9b4f95f5998383c021f49ff03a`
- P68 `c2ff829173032e6a317cd25e7fd4d03c9b30b9c7` (used only for the surface check)
- SCRATCH `.../scratchpad/p68g`

## Commits

| Id | Hash | Subject |
|---|---|---|
| C68-G | `e8abacaee78f09a62f10a0d35a8f4b87d35cff5e` | test(68-05): read refusals, DEMO-1B copy pin, TLS and redirect-dispatch gates for the fetch transport (CR68-WR-01, CR68-WR-02; R68-14) |
| 68-05 SUMMARY | this commit | docs(68-05): summary |

C68-G name-status: `M tests/suite_shards.json`, `M tests/test_riskmvp_fetch.py`. Commit window after PLANS_COMMIT: 0 at
start, 1 after C68-G, 2 after this commit.

## CR68-WR-01 -> tests and RED evidence

The 15 read-refusal cases are driven through `main`. Each asserts `refusal: FETCH_READ_REFUSED`, its detail, its exit
status, its request count and an empty output parent.

| Test | Case | Detail | Requests |
|---|---|---|---|
| test_a_body_that_is_not_a_json_object_is_refused_and_no_set_is_written | undecodable, not_json, array | `MalformedBody: not a JSON object` | 1 |
| test_a_commit_body_off_its_sha_or_tree_is_refused_and_no_set_is_written | commit_sha | `TARGET_REF_MOVED: commit sha drift` | 2 |
| (same) | tree_sha, commit_block | `MalformedBody: commit tree sha` | 2 |
| test_a_tree_body_off_its_sha_truncated_or_without_entries_is_refused | tree_sha | `TARGET_REF_MOVED: tree sha drift` | 3 |
| (same) | truncated_true, truncated_missing | `PaginationTruncated: tree truncated` | 3 |
| (same) | entries | `MalformedBody: tree entries` | 3 |
| test_a_blob_body_off_its_sha_encoding_content_or_size_is_refused | blob_sha | `TARGET_REF_MOVED: blob sha drift` | 4 |
| (same) | encoding / content / size | `MalformedBody: blob encoding` / `blob content` / `blob size` | 4 |
| test_a_blob_that_is_not_utf8_is_refused_and_no_set_is_written | not_utf8 | `MalformedBody: blob is not UTF-8` | 4 |

The load-bearing tests are `test_the_json_object_refusal_is_load_bearing`,
`test_the_commit_refusals_are_load_bearing`, `test_the_tree_refusals_are_load_bearing`,
`test_the_blob_refusals_are_load_bearing` and `test_the_utf8_refusal_is_load_bearing`. Between them they run 13
in-memory mutants and produce 16 family RED lines. Those include the review's two mutations:
`RED read_tree truncated_missing AssertionError` for `is True`, and `RED read_blob size AssertionError` for the deleted
size check.

The copy pin is `test_the_transport_copies_equal_the_demo1b_source`, which covers the 29 shared definitions with
docstrings dropped. It is proven by `test_the_transport_copy_pin_is_load_bearing`, which produces 12
`RED pin <function> AssertionError` lines.

## CR68-WR-02 -> tests and RED evidence

- `test_the_fetch_transport_never_disables_tls` finds no forbidden TLS spelling over the module, and each of the 4
  planted controls is reported. The `_OPENER` passes `_tls_problems`, and an unverified opener and a
  no-hostname-check opener are both reported.
- `test_the_fetch_opener_cannot_follow_a_redirect` drives 301/302/303/307/308 through the real `_OPENER` error
  dispatch, and none is followed. As a control, a stdlib-following opener reports the foreign target with the bearer
  header.
- `test_a_real_shaped_redirect_through_the_fetch_opener_is_never_followed` makes 30 GitHub-shaped drives through
  `_urllib_open` and `github_get`, with the netblock installed. The HTTPS context is unchanged afterwards.
- `test_the_fetch_transport_gates_are_load_bearing` has 5 legs, and each turns red: `RED status`, `RED follow`,
  `RED context`, `RED redirect` and `RED tls AssertionError`.

## RED evidence

- Task 1 run of the file alone gave `PYTEST_EXIT=0` and `37 passed in 3.22s`, with 0 FAILED/ERROR lines and 0
  ImportError/NameError/AttributeError/collection-error lines.
- The plan's `grep -o` extraction found 33 lines (family 16, pin 12, gate 5). Sorted, they equal the sorted
  `#### EXACT red-lines`: `RED_LINES_EXACT`.
- At C68-G, the same extraction over `68-05-run-G04-fetch.txt` gave `RED_AT_HEAD`.
- Note: the file also prints 2 RED lines from tests that existed before this plan (68-03's disarms,
  `RED AssertionError assert ...`). They fall outside the plan's three extraction patterns and are not part of the 33.

## Counts (old -> new)

- `tests/test_riskmvp_fetch.py`: 44468 B -> 71222 B. sha256 `977dae3a...78a2` -> `d9e80135...9a1`. Nodes 21 -> 37.
- `tests/suite_shards.json`: sha256 `258399a6...6f1a` -> `9c4ac39a...57fb`, still 16394 B. Shard-6 `collected` 3453 ->
  3469, and `unsharded_collected` 9492 -> 9508. Shards 1-5 are unchanged (57, 1534, 1645, 1498, 1305), as are every
  `files` and `seconds` value and the tripwire (62).
- The whole-tree collect gave `PYTEST_EXIT=0` and `9508 tests collected in 9.07s`, with `RC_WROTE_NOTHING`.
- The shards script printed `SHARD shard-1 57 57` through `SHARD shard-5 1305 1305`, then `SHARD shard-6 3453 3469`,
  `TOTAL 9492 9508`, `WROTE 16394 9c4ac39a95f53d284acd89344df948c17c55d16611ef47a053323a54ebc957fb` and `SHARDS_OK`.
- Pre-commit checks:
  - sweep: `66 passed in 58.92s`, exit 0
  - ruff on the one file: `All checks passed!`
  - line-length gate: `8 passed in 2.95s`, exit 0

## Run table (runner at HEAD e8abacaee7, 2026-12-02T10:36:33 -> 10:42:15 -08:00)

Every group had 0 venv python processes before it started. There were no WAIT lines, no kill files and no
CAP_EXCEEDED, and the done file reads `DONE`.

| Group | Result line | Seconds / cap | Exit |
|---|---|---|---|
| G04-fetch | 37 passed in 3.13s | 5 / 900 | 0 |
| G05-regen | 200 passed in 218.11s (0:03:38) | 223 / 900 | 0 |
| G08-purity | 100 passed in 16.87s | 20 / 900 | 0 |
| G09-aa4 | 66 passed in 4.22s | 5 / 900 | 0 |
| G10-sweep | 25 passed in 46.37s | 51 / 900 | 0 |
| G24-adopt | 35 passed in 34.53s | 36 / 900 | 0 |

The merge log reports `MERGED 6 groups NODES 463 SUMMARY 463 passed in 323.23s` and `MERGE_OK`.

## Judge output (66-04 judge against BASE65, `#### EXACT options`)

```text
SUMMARY 463 passed in 323.23s
NODES BASE65 408 RUN 463 NEW 55 FLIPS 1 DESELECTED 0
REAL_OK
JUDGE_EXIT=0
```

DIFF lines: 0.

## Delta checks

- `SOURCE_SAME` (src, schemas, docs, pyproject.toml, .gitignore vs P0) and `DEMO1B_SAME`.
- `riskmvp_fetch.py` sha256 is `a6daf9fa...ca1c`, unchanged.
- The P0 surface outside `.planning/` is exactly `tests/suite_shards.json` and `tests/test_riskmvp_fetch.py`.
- The P68 surface is exactly `src/hayes_verify/riskmvp_fetch.py`, `tests/suite_shards.json`,
  `tests/test_demo1a_profile_boundaries.py` and `tests/test_riskmvp_fetch.py`.
- No src files were added (`0`), so the tripwire stays 62.
- `PORC_SAME`: 268 before and 268 after. `REFS_SAME` (`ee9aa255...`) and `SCRIPTS_SAME`.
- The working-tree diff under src/tests/schemas/docs is only `tests/demo3_run_request_draft.py`.
- The `../ems` count over the 68-05 scripts is 0.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched.

## Agent picks (not rulings)

The plan's `## Method` picks were applied as written, each labelled "Agent pick (not a ruling)" in the plan:

- both CR68-WR-01 remedies: 15 cases in five tests, plus the 29-definition AST pin
- in-memory `exec` disarm legs under `pytest.MonkeyPatch.context()`, with B1 restore checks
- the DEMO-1B Phase 30 helpers imported unchanged
- the `https_open`-only canned replacement
- shard-6 `seconds` not re-measured
- the 20-file targeted set in 6 groups
- W1: `Unprocessable: status=422`, the two undriven `commit tree sha` paths and the hash-mismatch test are guarded only
  by the AST pin
- W2: the fixed text-check script
- W3: socket guard

Executor picks:

- Agent pick (not a ruling): I ran the Task 2 collect, sweep, ruff and line-length gate from two small wrapper scripts
  in SCRATCH (`68-05-collect.sh`, `68-05-sweep.sh`). Each does the process check and writes unpiped output and exit
  files, and both ran via `run_in_background`. Their commands are the plan's, unchanged.
- Agent pick (not a ruling): SCRATCH did not exist when I started. I created it as a new empty directory, and its
  parent holds no `ems` entry. The first setup attempt wrote nothing because the directory was missing.

## Deviations from Plan

None in substance. Every STOP condition was checked and none fired.

## Statements

- CR68-IN-01..08 stay carried.
- The full suite belongs to Phase 69 (Q8) and was not run.
- The re-verification is the orchestrator's verifier run, not this plan's.
- No requirement box is ticked here.

## Scratch sha256 (selected)

- Extracted blocks:
  - apply `a12183155c55709982fbfac09a2c9bc5d42d0821125a5a5d433bd6f7777f2f9d`
  - shards `586f0ebf225e504dba0fc506beb58ae2a25e494d4da7a0ab9f72bd876b73d61b`
  - run.sh `38d9c5c1c9b730bb7156897fe93ff3ea6b59bd8fa9c60f72cf57bdeef33ca123`
  - groups `aeb1a75b052344d104998f8290d699f0b4462e0a2ed87d419b56f305e1700044`
  - fileset `914cecba581b32a90f5a7fe68fbf73f721d19f4621f4bd9a1b5f9be407eccd93`
  - options `c7de0967196a5c5e7f31fdb7f99dc4394d091a03e82364390347c77dce407959`
  - test-append `023936feda64dcd02c7b7dbd7366e29d6053893ec25785efa02842c8b155601d`
  - red-lines `0e8d2fa2c383cbfcd0304e53206d28709a4859ce3b6d3ecc16040a1d3c502bf4`
  - judge `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84`
  - merge `a15493a683e2aa101a9bcd3a7e6c37bb375dec3ce9d576de64a45126b2ab7de7`
  - text-check `556014c1ca01a4cb2be2c2869fac17dc12ec8e08b5fe60249d528883f4a6482a`
- Candidate `d9e801354e3a5553f24e78ebe6de6b7c1b2a872dd6c33d0732dfc93dc86139a1`
- Outputs:
  - collect `4e96b4e41feaeb71df4c4086423dd76e1bb9ae41387bcd7f87529d14f852fd21`
  - fetch run `46b669f472c04a758fae6a510eee81c6a112748598ed363db5804e4b9a1b3a51`
  - merged run `997a2ddc305926d8b49f1efc7d3a697c34692851d740c8a0220cd6d85adb7e58`
  - judge-out `d3a7a595065ca76d8aae363615d715a38e05b60121ec3b8b78ced91d986c8365`
  - text `6e3d4af0846af3b4d18444cb082753af98d8695714e734800a9fb7b937b7de37`
  - shards-out `e0ff71488eda9994440936bef0b4b845ab1d5b43517122424b347d95fa4b4c78`

## Self-Check: PASSED

C68-G `e8abacaee7` exists with exactly the two test-side files. Both files carry their pre-registered digests.
`REAL_OK` and `RED_AT_HEAD` are recorded above.
