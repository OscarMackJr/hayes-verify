---
phase: 33-governed-suite-runtime-sharded-full-suite
reviewed: 2026-10-04T00:00:00Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_partition.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 6
  info: 2
  total: 8
status: issues_found
---

# Phase 33: Code Review Report

**Reviewed:** 2026-10-04
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

The committed manifest is internally consistent: 59+60+60 files, no repeated stems, counts sum to 4995, and every shard is under 3600 s. The core `compare` logic does prove id-set equality for passed, failed and skipped, and it fails closed on a missing summary, a count mismatch and a duplicate id across shards. No blocker was found. The remaining defects are fail-open paths in the helper tooling, and one place where the partition test's mirrored discovery rule is already stale against the installed pytest. Findings were reproduced with read-only `./.venv/Scripts/python.exe` snippets.

## Warnings

### CR-33-01: Mirrored discovery rule omits `node_modules` from pytest's default norecursedirs

**File:** `tests/test_suite_shard_partition.py:31`
**Issue:** `NORECURSE_PATTERNS` lacks `"node_modules"`. The installed pytest 8.4.2 lists it among its defaults (`_pytest/main.py:195`). A `tests/node_modules/**/test_*.py` would be counted as on disk. The partition test would then demand it be assigned, although pytest never collects it. This is the opposite of D33-09's intent and makes the "disk set equals pytest set" claim false. `test_the_discovery_rule_matches_the_pytest_configuration` plants no such directory, so it cannot catch this. The `*.egg` pattern is in the tuple, but the layout control omits it too.
**Fix:** Add `"node_modules"` to the tuple and add `tests/node_modules/test_x.py` and `tests/foo.egg/test_x.py` to `layout`. Better, compare the tuple to `_pytest.main`'s default list in the test.

### CR-33-02: `compare` accepts any number of shard texts, including one, and empty shards

**File:** `scripts/suite_shard_tools.py:171-194` (CLI at `:288-293`, `--shard` is `action="append", required=True`)
**Issue:** Nothing requires exactly three shard runs, or that each shard run is non-empty. Reproduced: `compare(base, [base_text_copy], ())` returns `[]`. A single "shard" that is really the unsharded run therefore passes as a "sharded" run. This defeats SUITE-03's claim that the sharded runs are separate. The runs are also never tied to the manifest's per-shard file lists, so the shard-to-file mapping is unverified.
**Fix:** In `compare` (or `_cmd_compare`), refuse when `len(shard_texts) != 3`, or when any shard has zero passed ids. Optionally take the manifest and check that each shard's node-id file prefixes are a subset of that shard's `files`.

### CR-33-03: `collection_partition_problems` and `collect-check` pass on empty input

**File:** `scripts/suite_shard_tools.py:221-235`, `296-308`
**Issue:** `collection_partition_problems([], [[], []])` returns `[]`, so `collect-check` prints `PROBLEMS 0` and exits 0. A truncated or errored `--collect-only` capture gives exactly this. `_ids` keeps only lines containing `::` and never checks the "N tests collected" footer or collection errors. A module that fails to import in both the whole and the shard collection drops out of both lists, and the check passes silently. The shard count is not checked either.
**Fix:** Refuse when `whole` is empty or any shard list is empty, and require `len(shard_lists) == 3`. In `_ids`, parse the `N tests collected` footer and require it to equal the id count. Fail on any `ERROR` or `error` line.

### CR-33-04: `file_seconds_from_xml` silently mis-attributes time on stem collisions and accepts an empty junit

**File:** `scripts/suite_shard_tools.py:96-108`
**Issue:** (a) `stems = {Path(path).stem: path ...}` overwrites on a duplicate stem. With `tests/a/test_x.py` and `tests/b/test_x.py`, all seconds go to one file and the other is 0.0, so the assignment is wrong with no error. (b) A junit with zero `testcase` elements (a truncated or empty file that still parses) returns all zeros. `assign` then produces an arbitrary manifest, and `_cmd_assign` prints `largest file seconds 0.00` and exits 0. (c) `float(case.get("time"))` raises a bare `ValueError` on junk, not `RunOutputError`. (d) `_cmd_assign` raises `ValueError` from `max()` on an empty manifest.
**Fix:** Raise `RunOutputError` when `len(stems) != len(known_files)`. Raise when no testcase is seen, or when any known file totals 0.0 while the junit has cases. Wrap the `float()` call.

### CR-33-05: `_split_id` returns message text as part of the node id when the failure message contains `]`

**File:** `scripts/suite_shard_tools.py:111-118`
**Issue:** Reproduced: `_split_id("tests/t.py::test_x[a - b] - AssertionError: assert [1] == 2")` returns the whole line body, message included. `rfind("]")` finds the `]` in the message, not the id's closing bracket. The result still matches `_ID_RE` (`\S.*`), so it is accepted as a node id. Effect: a failed or skipped parametrized id whose id contains `" - "` and whose message contains `]` is recorded under a bogus id. `compare` then reports a failed-set difference (fail closed, but a spurious refusal). For a SKIPPED id with a bracketed reason, the same bogus string lands in both sets and the equality check compares message text instead of ids. No planted control exercises `_split_id`; the controls use only simple ids.
**Fix:** Find the id's closing bracket by bracket balance, scanning from the first `[` and stopping at the matching `]`. Alternatively, split at the first `" - "` that follows a balanced `[...]`. Add a control with `test_x[a - b]` and a `]` in the message.

### CR-33-06: Partition test's count and ceiling gates are self-referential, and a regression to an unmeasured manifest passes everything

**File:** `tests/test_suite_shard_partition.py:180-195`, `141-153`, `338-348`
**Issue:** If the committed manifest is changed to `measured: false` with null numbers, `test_every_measured_shard_is_under_the_sixty_minute_ceiling` and the count test both pass (`ceiling_problems` returns `[]`, and `count_problems` only checks positive floors). D33-06's ceiling thereby silently stops being enforced. Nothing asserts that the committed manifest is measured. In addition, the `seconds` values and `collected` are compared only to each other and to a lower bound, never to a recorded run, so a hand-edit of 2375.44 to 100.0 passes. This is inherent, but the test docstring does not say so.
**Fix:** Add `assert manifest["measured"] is True` to the real-manifest tests, or fail in `ceiling_problems` when the repository's committed state is unmeasured. State in the docstring that the numbers are recorded, not re-derived.

## Info

### IN-01: `compare` ignores xfail and xpass ids, and `deselected` and `warnings` counts

**File:** `scripts/suite_shard_tools.py:64-75`, `171-218`
**Issue:** The `xfail` and `xpass` sets are parsed but never compared or count-checked, and `xfailed`, `xpassed` and `deselected` map to `None`. A shard run that deselects tests, or that turns a pass into an xpass, is caught only through the passed-set diff. An id that appears only as an xfail or xpass in the shards, and not in the baseline, is not reported. The skipped-set, error and `failed set differs` branches of `compare` have no planted control, so deleting them would leave `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` green.
**Fix:** Compare the xfail and xpass sets as well. Refuse a final line that contains `deselected`. Add controls for a differing skipped set and for an `error` id.

### IN-02: Parser anchors on the first `short test summary info` occurrence

**File:** `scripts/suite_shard_tools.py:124`
**Issue:** The first line containing the phrase wins. A failing traceback that echoes source containing the phrase appears earlier, in a captured section. `_run_text` in the partition test contains that exact literal, so a failure inside that module would echo it. Parsing then starts too early. Mostly harmless because echoed lines are indented, but it is fragile.
**Fix:** Use the last line that matches `^=+ short test summary info =+$`.

---

_Reviewed: 2026-10-04_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
