---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 08
subsystem: ems_v2 run records builder / purity gates
tags: [gap-closure, cr62r2-wr-01, cr62r2-wr-02, cr62r2-wr-03, r62e-02, wbld-01]
requires: [62-07]
provides: [allowlist scope gate over the builder (OUTSIDE_ALLOWED / WRITER_ALLOWED), forbidden-name disjointness test, one in-memory leg per round-2 plant family]
key-files:
  created: []
  modified:
    - tests/test_ems_v2_run_records_purity.py
key-decisions:
  - "WRITER_ALLOWED is every name used in write_staged's body today (12), not only the writer-only difference (9): STAGED_PATH, name and control_ids are also in OUTSIDE_ALLOWED, matching the plan's enumeration"
  - "FORBIDDEN_SCOPE_NAMES is exactly the plan's 25-name list; no extra names were added"
  - "An extra plant family default_on_writer (a writer-allowed write_bytes in a write_staged default value) was added so the body-only region rule has a leg of its own"
requirements-completed: []
completed: 2026-11-23
---

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md (executor plan, sequential, main tree)

# Phase 62 Plan 08: allowlist scope gate (CR62R2-WR-01..03) Summary

**The FS_NAMES denylist in `tests/test_ems_v2_run_records_purity.py` is replaced by an allowlist. Every Attribute
attribute and every Name id in the builder must be in OUTSIDE_ALLOWED, with import aliases resolved to their imported
names. Inside a body statement of `write_staged`, OUTSIDE_ALLOWED | WRITER_ALLOWED applies instead. The decorators,
defaults, annotations and signature of `write_staged` count as outside. All four round-2 plant families, plus one
extra, are refused. The builder and the staged file are byte-unchanged.**

Ruling: R62E-02, "Allowlist gap plan 62-08 (Recommended)" (62-REVIEW-RULINGS.md, 1bdb1b17b4). The round-2 Info
findings CR62R2-IN-01..04 are carried and were not touched.

## Commits

| Task | Commit | Paths | numstat |
|------|--------|-------|---------|
| 1 (WR-01..03) | `a7148bd5d69c8f9d3501ec9e85b2e911f45012b9` | tests/test_ems_v2_run_records_purity.py | 149/47 |

`git show --name-status --format= HEAD` after the commit listed exactly that path.

## What changed

- **Removed:** `FS_NAMES`, `_in_writer`, `_filesystem_scope_problems`, `test_only_write_staged_touches_the_filesystem`
  and `test_the_filesystem_scope_check_is_load_bearing`. No dead code remains; the module docstring was updated.
- **Added helpers:** `_import_aliases`, `_writer_body_ids` (body statements only), `_allowed(name, in_writer)` (the
  membership test) and `_scope_problems(source)`. `_scope_problems` reports `scope: <name> at line <n>`.
- **Literal sets.** The sets were derived once from the builder (`<SCRATCH>/62-08-derive.py`, output in
  `62-08-derive-out.txt`; the builder has no import aliases) and pasted as literal frozensets:
  - OUTSIDE_ALLOWED (70): APPLICABLE, AUTHORITY_PATH_IN_EMS, BASIS_KEYS, COPIED_FIELDS, Decision, DecisionRead,
    EMS_COMMIT, EXPECTED_BLOB, Final, Mapping, Path, RESOLVED_CODE, ReaderInputs, RunRecordsRefusal, STAGED_PATH,
    STAMP, ValueError, `__init__`, _blob_problems, _copied_field_problems, _name, _non_applicable_problems,
    _selection_problems, append, authority_blob, bytes, canonical_bytes, control_id, control_ids, controls, count,
    counts, decision, decision_state, decisions, dict, doc, dumps, encode, entry, field, found, fromkeys, get, inputs,
    int, isinstance, items, join, json, list, name, object, parse_inputs, parse_problems, parsed, problems, read,
    read_decisions, record, records, resolution_condition, result, self, setdefault, str, super, translate, tuple,
    value.
  - WRITER_ALLOWED (12): STAGED_PATH, build_records_bytes, control_ids, data, load_inputs, name, replace, repo_root,
    target, tmp, with_name, write_bytes.
  - FORBIDDEN_SCOPE_NAMES (25, the plan's list): home, expanduser, cwd, environ, getenv, is_file, lstat, readlink,
    stat, exists, resolve, open, unlink, mkdir, rmdir, touch, chmod, symlink_to, hardlink_to, iterdir, glob, rglob,
    walk, read_bytes, read_text.
- **Tests:**
  - `test_the_builder_stays_within_its_scope_allowlist`: the real builder gives `[]`, and it has exactly one
    `write_staged`.
  - `test_no_scope_allowlist_admits_a_forbidden_name`: both sets are disjoint from FORBIDDEN_SCOPE_NAMES.
  - `test_each_round2_plant_is_refused[...]`: parametrized over five in-memory edits of the real builder text.
  - `test_the_scope_allowlist_is_load_bearing`: the 62-07 outside plant gives exactly
    `["scope: write_bytes at line 5"]`, the inside plant gives `[]`, and every round-2 plant gives a problem. When
    `_allowed` is blinded inside `pytest.MonkeyPatch.context()`, all of them give `[]`. After the restore they give
    problems again.

Plant results under the new gate (from `62-08-evidence-out.txt`):

| Plant | Problems |
|-------|----------|
| decorator_on_writer | `scope: f at line 190`, `scope: write_bytes at line 190` |
| default_on_writer (extra) | `scope: write_bytes at line 190` |
| alias_load_inputs_in_translate | `scope: load_inputs at line 129` |
| home_inside_writer | `scope: expanduser at line 194`, `scope: home at line 194` |
| is_file_in_translate | `scope: is_file at line 128`, `scope: lstat at line 129`, `scope: readlink at line 130` |
| clean builder | `[]` |

## RED/GREEN

- **RED, in the file, before the change.** The five plant legs were first written against the existing
  `_filesystem_scope_problems`. The run `-k round2` (`62-08-red-out.txt`) gave `5 failed`, and each failure was
  `AssertionError: []`, not an ImportError. The edits were applied, because the `count == 1` guard did not fire.
- **RED re-check for the changed default plant.** The first default plant was `Path.home()`. The evidence run showed
  that its leg is not load-bearing for the region rule: `home` is refused everywhere, so it is refused even when
  defaults count as inside. I replaced it with a writer-allowed `Path('x').write_bytes(b'')` default. All five final
  plants were then re-run in memory against the PLAN_BASE denylist, executed from the backed-up bytes
  (`62-08-purity-before.py.bak`, sha256 `4cecd605...09aae`). All five gave `[]` (RED).
- **GREEN.** `tests/test_ems_v2_run_records_purity.py` gives `19 passed` (`62-08-green-out.txt`, before the final
  default-plant edit). The plan's test set gave `45 passed` both before and after the commit.

## Load-bearing evidence (in memory only)

The script is `<SCRATCH>/62-08-evidence.py` and its output is `62-08-evidence-out.txt`, with `EVIDENCE_BAD 0`. Each
check was blinded with `pytest.MonkeyPatch.context()` and the leg was called; the leg was then called again after the
restore. Nothing was disarmed on disk.

| Blind | Leg(s) | Blinded | Restored |
|-------|--------|---------|----------|
| membership `_allowed -> True` | each of the 5 plant legs; `test_the_scope_allowlist_is_load_bearing` | FAIL (AssertionError) x6 | PASS x6 |
| region `_writer_body_ids` -> 62-07 whole-FunctionDef walk | decorator_on_writer, default_on_writer | FAIL x2 | PASS x2 |
| alias `_import_aliases -> {}` | alias_load_inputs_in_translate (gives only `scope: li ...`) | FAIL | PASS |
| `WRITER_ALLOWED \| {home, expanduser}` | home_inside_writer | FAIL | PASS |
| `OUTSIDE_ALLOWED \| {home}`; `WRITER_ALLOWED \| {read_bytes}` | disjointness test | FAIL x2 | PASS x2 |
| `_mod_text` -> builder text + `Path('x').is_file()` in translate | `test_the_builder_stays_within_its_scope_allowlist` | FAIL | PASS |

## Verification

- Ruff on the file: `All checks passed!` (never with --fix). The file has 0 CR, 0 tab and 0 non-ASCII characters,
  and its longest line is 100.
- Task 1 verify: `45 passed`. Staged sha256 `f1570977...7ccc6` is unchanged, `git diff --name-only HEAD~1 HEAD --
  src docs schemas scripts tests/suite_shards.json` is empty, `62-DISPATCH-CHECK.py.txt --end HEAD` gave `PLANS 8` /
  `PROBLEMS 0`, and the verify printed `TASK1_OK`.
- POST_BUILDER ran in the background after the commit. The pytest process count was 0 before each run:
  - P1 (run B's 19 files plus the 5 extras): `545 passed in 702.37s (0:11:42)`, PYTEST_EXIT=0.
  - P2 (crash matrix, `-k "tracked_src or swept_src"`): `11 passed, 685 deselected in 4.75s`, PYTEST_EXIT=0.
  - Compared against 62-WREG-BASELINE-RUN.txt (3373 nodes) on full node ids: ABSENT_COUNT 0, NEW_RED_COUNT 0 and
    CHANGED_COUNT 0. None of the three R62-B1 baseline reds is in this run set.
- Worktree: porcelain was 268 at the start and 268 after the task commit. `git diff | sha256sum` was `d84eeab9...8e62`
  both before and after.

## Deviations from Plan

1. **[Rule 2] An extra plant family, default_on_writer.** The plan names four round-2 families. CR62R2-WR-01 also
   covers default values, so a fifth plant puts a writer-allowed name in a `write_staged` default. With it, the
   body-only region rule has a leg that fails if the region is widened again (see the evidence table).
2. **WRITER_ALLOWED takes the plan's enumeration literally.** It holds every name used in the writer body (12), so
   STAGED_PATH, name and control_ids also appear in OUTSIDE_ALLOWED. Every name in it is one the writer uses today,
   and none is forbidden.
3. **The membership test is factored into `_allowed(name, in_writer)`.** This gives the in-memory blind a single
   seam.
4. **`62-08-post-compare.py` was derived from `62-07-post-compare.py` with `sed`** (only the label prefix changed),
   not written with the Write tool. It is a scratch file outside the repository.

## Threat register

| Threat | Enforced by |
|--------|-------------|
| T-62-80 | `_scope_problems`, `test_each_round2_plant_is_refused[*]` and `test_the_scope_allowlist_is_load_bearing` |
| T-62-81 | `test_no_scope_allowlist_admits_a_forbidden_name` |
| T-62-82 | the Task 1 verify (staged sha256, an empty `git diff --name-only`) and the dispatch check (`PROBLEMS 0`) |

## Self-Check: PASSED

Commit `a7148bd5d6` is on HEAD, the modified test file exists, the staged sha256 is unchanged, and the dispatch check
printed PROBLEMS 0.
