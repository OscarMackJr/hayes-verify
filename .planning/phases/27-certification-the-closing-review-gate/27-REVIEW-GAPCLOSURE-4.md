---
phase: 27-certification-the-closing-review-gate
reviewed: 2026-09-27T00:00:00Z
depth: standard
scope: gap plan 27-21 (GC2-WR-03 fix under R27-06), diff base 0a37c88de6..2b1d20c60c
files_reviewed: 1
files_reviewed_list:
  - tests/test_demo1a_phase27_governance.py
findings:
  critical: 0
  warning: 1
  info: 3
  total: 4
status: issues_found
---

# Phase 27: Code Review Report -- Confirmation review of 27-21 (GC4)

**Reviewed:** 2026-09-27
**Depth:** standard
**Files Reviewed:** 1
**Status:** issues_found (no Critical; GC2-WR-03 is closed)

## Summary

Scope: `tests/test_demo1a_phase27_governance.py`, diff `0a37c88de6..HEAD` -- the new helpers
`_scratch_tree_demo0_diff_exit`, `_crlf_pin_control_problems`, `_working_tree_eols`,
`_false_pinned_exit_must_be_nonzero`, the three new tests, and the two replaced assertions (old
lines 383 and 480).

### Q1 -- Is GC2-WR-03 closed? Yes.

- **Old line 383 -> new line 385.** `_crlf_pin_control_problems` takes its bytes only from the
  `v3.0` blob (`cat-file blob`) and synthesizes CRLF itself, so the working tree is not involved.
  The line kept above it (382, `true` over working-tree bytes) holds on an LF copy too, because
  `autocrlf=true` leaves LF bytes unchanged.
- **Old line 480 -> new lines 484-492.** The expected exit code is now derived from
  `ls-files --eol`. I simulated this outside the repo: the v3.0 DEMO-0 blobs were written to a
  scratch work tree with a scratch `GIT_INDEX_FILE`, and `ls-files --eol` was read against that
  tree.
  - All-LF (a fresh LF checkout): `must_nonzero=False`, and the diff exits `true=0`, `false=0`,
    `ambient=0`. The leg holds.
  - Criteria file CRLF (this checkout): `must_nonzero=True`, and the diff exits `true=0`,
    `false=1`. The leg holds.
  - No DEMO-0 file or `core.autocrlf` change is needed.
- **Still fails without the pin.**
  - `_crlf_pin_control_problems`: I read all four mutants (unpinned/ambient, always-true,
    always-false, returns-blob). Each one trips the helper. The unpinned mutant trips on either
    ambient value: under ambient `false` (this repo: `.git/config` false overrides the system
    true) the `true` leg misses the blob, and under ambient `true`/`input` the `false` leg
    matches the blob.
  - `_scratch_tree_demo0_diff_exit`: with its `-c` pin removed, the CRLF leg fails under either
    ambient value.
  - See GC4-WR-01 for the one pin this does not cover.
- **Targeted run:** `./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider
  tests/test_demo1a_phase27_governance.py -k "load_bearing or eol_parse or synthesized_crlf or
  scratch_work_tree"` gave **5 passed, 10 deselected** (4.66s).

### Q2 -- New fail-open? None found.

- **Vacuous eol parse.** An empty listing gives `{}`. Line 487 (`sorted(eols) ==
  list(_demo0_v3_0_tracked_paths())`) then fails, because the v3.0 set comes from a pinned commit
  and has 10 paths. A path-set mismatch fails the same way. A malformed line, a repeated path, or
  zero or two `w/` tokens raises `ValueError`, which fails closed.
- **Mis-predicting eol states fail closed.** A missing file (`w/`) and a `w/mixed` file were both
  measured: the `false` diff exits 1 while the expectation is `== 0`, so the leg goes red. That is
  fail-closed and disclosed as T-27-154 (GC4-IN-02).
- **Content changes are still caught.** When `must_nonzero` is True, a real content change also
  gives `!= 0`, so the `false` leg cannot tell the two apart. The pinned-`true` legs (466, 474) are
  unchanged and still catch the content change.
- **Synthesized CRLF control.** `crlf_bytes` is checked to contain CR, and the blob is checked to
  be CR-free. The one-byte change must miss under both settings. The returns-blob mutant proves
  the helper cannot pass for a constant hasher.
- **Index and `.git` state.**
  - `read-tree` writes only to the scratch `GIT_INDEX_FILE`.
  - Every diff runs with `--no-optional-locks` against a work tree the helper confirms is outside
    `REPO_ROOT`. The `work_tree=REPO_ROOT` negative leg raises before any git call.
  - The real index bytes are compared before and after the test.
  - Porcelain count was 265 before and after every command in this review. `evidence/` is absent.
- **Diff determinism.** 60 repeated scratch diffs (first-line-CRLF, all-CRLF, space+LF under
  `false`) all exited 1, with no flake. One run of my own simulation harness (not test code)
  printed exit 0 for the `mixed` case, before I fixed the harness's `ls-files` invocation.
  Re-running the corrected harness twice gave exit 1 both times. That single print was not
  reproduced and is not raised as a finding.

### Q3 -- Exactly two existing lines changed? Yes.

- `git diff --numstat` gives `327 2`.
- A `collections.Counter` multiset difference of the file at `0a37c88de6` minus the file at
  `HEAD` is exactly two lines: the old 383 (`... autocrlf="false") != pinned_blob`) and the old
  480 (`... autocrlf="false") != 0`).
- Positional checks:
  - Old lines 1-382 are byte-identical to new lines 1-382.
  - Old lines 384-479 are identical to new lines 386-481.
  - The old tail after line 480 is identical to the new tail.
- This is R27-06's scope.

## Narrative Findings (AI reviewer)

## Warnings

### GC4-WR-01: The scratch-tree test proves the pin on a duplicate helper, not on `_pinned_demo0_diff_exit`

**File:** `tests/test_demo1a_phase27_governance.py:506-540` (duplicate), `:420-452` (production helper), `:746-805` (test)
**Issue:** `test_the_false_pinned_demo0_diff_is_load_bearing_in_a_scratch_work_tree` shows that
`_scratch_tree_demo0_diff_exit` depends on its `-c core.autocrlf` pin. That helper is a separate
copy of `_pinned_demo0_diff_exit`. On an LF checkout, which is exactly the case GC2-WR-03 is
about, lines 466 and 474 read 0 whether or not a pin is present. Line 480 now expects 0 as well.
So deleting `"-c", f"core.autocrlf={autocrlf}"` from `_pinned_demo0_diff_exit` (lines 435-437)
turns none of the five tests red.

This does not fail open today. On LF bytes the pin makes no difference, and on a CRLF checkout
with ambient `false` the `true` legs would go red. But 27-21-SUMMARY.md:306-308 says "the
scratch-tree diff control still fail[s] when the `core.autocrlf=true` pin is removed". That claim
is about the copy. The pin in the helper that production-style legs 466/474/488 use has no
checkout-independent kill.

**Fix:** Make one helper, and have both call sites use it. For example, give
`_pinned_demo0_diff_exit` an optional `work_tree: Path | None = None` parameter, keep the
outside-`REPO_ROOT` guard, and have the scratch test call `_pinned_demo0_diff_exit(index_file=...,
work_tree=scratch, autocrlf=...)`. R27-06 may forbid editing the old helper. In that case, add an
additions-only AST or `inspect.getsource` check asserting that `_pinned_demo0_diff_exit` builds
`"-c", f"core.autocrlf={autocrlf}"`, and plant a negative control that proves the check fires.

## Info

### GC4-IN-01: Stale docstrings and "above" comments at both replacement points (T-27-155, accepted)

**File:** `tests/test_demo1a_phase27_governance.py:374-377`, `:383-384`, `:456-460`, `:482-483`
**Issue:**
- The docstrings of both edited tests still describe the removed working-tree `false` legs. This
  is disclosed and accepted as T-27-155.
- The new comments also say "the working-tree-bytes `false` leg above" (383) and "the
  unconditional `!= 0` above" (482). Neither line exists anymore, so a reader looking "above"
  finds nothing.

**Fix:** When a later ruling permits touching those lines, reword the comments to "the replaced
line" (formerly `...`) and update both docstrings.

### GC4-IN-02: The derived rule counts only `w/crlf`, so `w/mixed` and a missing file go red (T-27-154, accepted, confirmed by measurement)

**File:** `tests/test_demo1a_phase27_governance.py:603-608`
**Issue:**
- Measured in a scratch tree: criteria file with one CRLF line gives `w/mixed`,
  `must_nonzero=False`, and `false` exit 1, so the leg is red. Criteria file missing gives `w/`,
  `must_nonzero=False`, and exit 1, so the leg is red.
- Both fail closed, which matches the SUMMARY's disclosure at lines 317-320. They are
  mis-predictions, not fail-opens.

**Fix (optional):** `return any(eol != "lf" for eol in eols.values())` would predict `mixed`
correctly. The `true` legs (466/474) are unaffected and still catch a missing or changed file.

### GC4-IN-03: The CR-free-blob precondition behind the line-480 rule is only asserted in other tests

**File:** `tests/test_demo1a_phase27_governance.py:487-492`, `:777`, `:666-667`
**Issue:**
- `_false_pinned_exit_must_be_nonzero` is only correct if every v3.0 DEMO-0 blob is CR-free.
  That is asserted at line 777 (scratch test) and inside `_crlf_pin_control_problems` (criteria
  file only). The line-480 leg itself does not assert it.
- `assert sorted({}) != list(v3_0_paths)` (line 667) is tautological unless the pinned path set
  is empty, and it does not exercise line 487.
- Neither can currently fail open, because the pinned commit is immutable.

**Fix:** Before line 488, add `assert all(b"\r" not in _git_bytes(["cat-file", "blob",
f"{V3_0_TAG_COMMIT}:{p}"]) for p in eols)` and `assert eols`.

---

_Reviewed: 2026-09-27_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
