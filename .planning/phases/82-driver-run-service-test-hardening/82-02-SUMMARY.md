---
phase: 82-driver-run-service-test-hardening
plan: 02
subsystem: run-service-entry-and-governance-tests
tags: [run-service, CLRS-01, CLGOV-01, CR72, overlap-normaliser, delete-gate, v67-sweep, fail-closed]
requires: [82-01]
provides:
  - "path_key folds case one code point to one code point through _fold; U+00DF/SS row is the 25th OVERLAP_TABLE row, False (CR72-IN-01)"
  - "the v6.7 drafts are read as committed at HEAD through packet46.blob_at; OSError maps to None (CR72-IN-08)"
  - "test_a_working_tree_only_draft_change_does_not_pass (CR72-IN-08)"
  - "the _remove_temporary allowlist is checked at any call count; single-stray plant reports 'call sites: 1' (CR72-IN-02, R82-P3)"
  - "_swept_sources reports an undecodable test file as '(e) <name>: undecodable[ (untracked)]' (CR72-IN-07)"
  - "test_no_untracked_module_bypasses_the_fallback over the real tree (CR72-WR-03, D82-06)"
affects: [82-03, 83]
tech-stack:
  added: []
  patterns:
    - "one-to-one case fold: c.upper() only when len(c.upper()) == 1"
    - "committed-bytes proof: read a draft through git cat-file at HEAD, never the working tree"
    - "reader returns (sources, problems) instead of raising"
key-files:
  created:
    - .planning/phases/82-driver-run-service-test-hardening/82-02-SUMMARY.md
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_v67_run_package.py
    - tests/test_run_service_store_gates.py
    - tests/test_v67_consumption_record.py
    - tests/test_demo1a_profile_boundaries.py
decisions:
  - "Agent pick (not a ruling): the fold is a module-private _fold helper right before path_key, applied to the drive too"
  - "Agent pick (not a ruling): the working-tree-only leg patches PACKAGE_DIR through THIS to a tmp_path dir; the HEAD read ignores it"
  - "Agent pick (not a ruling): _swept_sources returns (sources, problems); the sweep asserts problems == []; no sixth rule"
  - "Agent pick (not a ruling): the _two_caller_store docstring is left unedited (R82-P3 rules the two fixture strings only)"
  - "Agent pick (not a ruling): the two CR72-WR-03 docstrings are amended in this plan (C12)"
metrics:
  completed: 2026-12-10
  tasks: 3
  files_modified: 5
---

# Phase 82 Plan 02: CR72 run-service and governance-test hardening Summary

The overlap normaliser now folds case one code point to one code point, so `ß` no longer falsely
overlaps `SS`. The store's delete gate refuses a single stray `_remove_temporary` caller. The v6.7
sweep reports an undecodable test file instead of crashing. The v6.7 drafts are proven as committed
at HEAD. An untracked outcome-assigning module is now asserted absent over the real tree. CLRS-01
is closed with named tests. No requirement is ticked and no tracking helper was called.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | 92fee813dc | fix(82-02): fold path case one-to-one; read the v6.7 drafts from HEAD (CLRS-01; CR72-IN-01, CR72-IN-08) |
| 2 | ce3bf29d4e | fix(82-02): the delete-gate allowlist holds at any count; the v6.7 sweep reports undecodable files (CLRS-01; CR72-IN-02, CR72-IN-07, R82-P3) |
| 3 | 99e83a8083 | test(82-02): no untracked module bypasses the fallback, over the real tree (CLRS-01; CR72-WR-03, D82-06) |
| 3 (step 4) | this commit | docs(82-02): summary |

BASE `c08c64833e6f449b0d1ed26322c0dfb191229990`. Plan sha256
`21cc74d70929095671c4cdf50ccdf60ee057703b5bccd1a0e45322bfb5c95a2c`, checked at dispatch.

## Decisions and ruling applied (verbatim)

**D82-06** (82-CONTEXT.md):

> **D82-06:** Written as REQUIREMENTS states. `test_no_untracked_module_bypasses_the_fallback` asserts
> `untracked_fallback_bypasses() == []` over the real tree. Its docstring names the exposure: Wave 2D's untracked
> `evaluator_registry.py` is in the population, and unrelated Wave 2D work could turn the test red. It is green at
> HEAD (RESEARCH.md row CR72-WR-03).

**D82-09** (82-CONTEXT.md, the 82-02 item):

> **82-02 CR72 (CLRS-01).** The `run_service_entry.py:1007` one-to-one fold, and the CR72 test legs. Because it
> edits `run_service_entry.py`, its verify set includes `test_run_service_crash_matrix.py`,
> `test_run_service_entry_gates.py`, `test_ems_v2_output_regen.py`, `test_run_service_applicability_pin.py` and
> the closing packets that read the file.

**R82-P3** (82-PLANNING-RULINGS.md). Selection: "Rename the fixture caller (Recommended)". Effect:

> 82-02 removes the guard and renames `def publish(` to `def _publish_exclusive(` in
> `_CLEAN_STORE` (`tests/test_run_service_store_gates.py`) and in `_PUBLISH_DEF`
> (`tests/test_v67_consumption_record.py`). Both are named edits to existing fixture text, and this
> ruling covers exactly those two. The production allowlist is not changed.

Applied exactly. These two strings are the only fixture edits, and `REMOVE_TEMPORARY_CALLERS` is
unchanged.

## Pre-registered figures (checked before any measurement or edit)

All matched:

- Plan sha256 matches.
- `path_key` is at :979, its return at :1007, `paths_overlap` at :1010.
- The store-gates guard `elif len(remove_calls) > 1 and (` is at :1010.
- `_CLEAN_STORE`'s `"def publish(data, record_path):\n"` is at :1144; `_PUBLISH_DEF` is at consumption :183.
- `assert len(V67_RULES) == 5` and the `read_text(encoding="utf-8")` sweep line are present.
- The HEAD and working-tree bytes of both drafts are identical; `core.autocrlf` is `false`.
- Collected: v67 run package 40, store gates 128, consumption 20, profile boundaries 29
  (`217 tests collected in 0.75s`).

**BASE importer pass check** (before any edit): exit `0`, `158 passed in 130.34s (0:02:10)`.

## Task 1: CR72-IN-01 and CR72-IN-08

RED at BASE (exit 1, `2 failed in 1.29s`). Both failures are assertion failures:

```
E           AssertionError: ('C:/s/ß', 'C:/s/SS/retained')
E           assert True is False
```
```
E       AssertionError: assert ['profile_dig... the request'] == []
E         Left contains 3 more items, first extra item: 'profile_digest is not the sha256 of the HEAD profile blob'
```

Verify results:

- Exit file `0`; summary line `68 passed in 9.30s`.
- The `len(c.upper()) == 1` grep prints `1`.
- The `packet46.blob_at(REPO_ROOT, "HEAD", "docs/v67_run_package/" + name)` grep prints `1`.
- The discovery-token grep over the src diff prints `0`.
- ruff prints `All checks passed!`.

## Task 2: CR72-IN-02 and CR72-IN-07

RED 1, the single-stray plant before the guard removal (exit 1, `1 failed in 0.68s`):

```
E       AssertionError: assert ('_remove_temporary' + ' call sites: 1') in []
```

RED 2, `_swept_sources` in its BASE form (`1 failed, 1 passed in 0.77s`):

```
E       AssertionError: assert 'UnicodeDecodeError' == ({'tests/good.py': 'x = 1\n'}, ['(e) tests/bad.py: undecodable (untracked)'])
```

Verify results:

- Exit file `0`; summary line `160 passed in 85.37s (0:01:25)`.
- The guard grep prints `0`.
- The `"def publish(data, record_path)` grep prints `0` for each file.
- ruff prints `All checks passed!`.

The removed-line audit lists only the four lines the plan names:

```
-    elif len(remove_calls) > 1 and (
-    "def publish(data, record_path):\n"
-_PUBLISH_DEF: Final[str] = "def publish(data, record_path):\n"
-    sources = {name: (REPO_ROOT / name).read_text(encoding="utf-8") for name in sorted(swept)}
```

`len(V67_RULES)` stays 5.

## Task 3: CR72-WR-03, verify sets and governance

Pre-check: `['evaluator_registry.py'] []`, as expected.

Lint: ruff prints `All checks passed!`; the line-length gate is `8 passed in 3.28s`.

**Light set:** exit `0`, `363 passed in 278.94s (0:04:38)`.

**Heavy set:** exit `1`, `1 failed, 897 passed in 944.78s (0:15:44)`. The only FAILED line is the
pre-registered R71-E1 node:

```
FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
```

**Governance:**

```
GOV_DIFF=0
M	src/hayes_verify/run_service_entry.py
M	tests/test_demo1a_profile_boundaries.py
M	tests/test_run_service_store_gates.py
M	tests/test_v67_consumption_record.py
M	tests/test_v67_run_package.py
```

Porcelain count: `266`, equal to PORC0, after every commit.

## Deviations from Plan

1. **Agent pick (not a ruling).** In `test_a_working_tree_only_draft_change_does_not_pass`, the
   `request_proof_problems(...) == []` assertion comes before the `_draft_bytes(...) == head_request`
   assertion. This makes the RED line the non-empty proof problems, which is what the acceptance
   criteria name. Both assertions are present.
2. **Agent pick (not a ruling).** The test helper `_head_draft_bytes` takes a parameter called
   `draft`, not `name`. With `name`, the plan's HEAD-read grep printed `2`, because the helper
   repeated `_draft_bytes`'s text. After the rename it prints `1`.
3. **Agent pick (not a ruling).** The fold is a module-private `_fold(name: str) -> str` helper
   placed right before `path_key`, and it is applied to the drive as well as the parts. This is the
   plan's own agent pick. It adds no import, environment read, clock or write.
4. **Agent pick (not a ruling).** The undecodable report builds its ` (untracked)` suffix in a local
   variable first, to keep the line within 100 characters (ruff E501 fired once and was fixed before
   the commit).
5. **Agent pick (not a ruling).** The new test's docstring names `evaluator_registry.py`, as D82-06
   requires. A raw diff grep for the banned `eval` construct matches that substring; it is not an
   `eval` call. The demo1b and v6.7 sweeps in the light set passed.

## Process note: pause and resume

At the developer's request, the orchestrator paused the plan after Task 3 steps 1-3. At that point
the test commit, the light set, the heavy set and the governance checks were all done. The SUMMARY
was not written while paused. The heavy run in flight finished and its `.exit` file was read; it was
not killed. Nothing was uncommitted, so no hand-revert was needed.

During the pause, HEAD moved by one commit, `846d00da9e`, which touched only `.planning/STATE.md`
(the pause record). On resume only step 4 (this SUMMARY) was done. STATE.md was not touched.

## Phase 83 note

The `_two_caller_store` docstring in `tests/test_v67_consumption_record.py` still says "`_CLEAN_STORE`
with `publish` renamed `first_name`". Since R82-P3 renamed the fixture caller to `_publish_exclusive`,
this docstring is stale. It was left unedited because R82-P3 rules only the two fixture strings. It
goes to the Phase 83 table.

## Known Stubs

None.

## Self-Check: PASSED

- The commits 92fee813dc, ce3bf29d4e and 99e83a8083 exist on the branch.
- The five modified files are listed by the name-status against BASE.
- The named tests exist: `test_a_working_tree_only_draft_change_does_not_pass`,
  `test_a_non_utf8_test_file_is_reported_not_raised` and
  `test_no_untracked_module_bypasses_the_fallback`.
