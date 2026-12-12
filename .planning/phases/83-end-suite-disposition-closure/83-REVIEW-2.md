---
phase: 83-end-suite-disposition-closure
reviewed: 2026-12-11T00:00:00Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - .planning/v7.1-END-DISPOSITION-CHECK.py.txt
findings:
  critical: 0
  warning: 3
  info: 2
  total: 5
status: issues_found
---

# Phase 83: Code Review Report (gap plan 83-11, review 2)

**Reviewed:** 2026-12-11
**Depth:** standard (diff 04ae4eb032..7257e33bc0 plus whole file at 7257e33bc0)
**Files Reviewed:** 1
**Status:** issues_found

## Summary

The four fixes hold for the cases they name. `--self-test` prints 36/36 and
`--check .planning/v7.1-DISPOSITION.md` prints PROBLEMS 0, both re-run. I probed these in memory:
- A row citing a ruling whose heading subject is another item fires `END.ruling_subject`.
- A row citing the wrong R83-T ruling fires both `END.ruling_subject` and `END.type_disagrees`.
- A CLOSED row with a ruling cell fires `END.closed_evidence`.
- `load_sitcheck` hashes `raw` and executes `compile(raw, ...)` on those same bytes. No second read and no TOCTOU there.

There is no new critical bypass of the four named rules. I found three residual gaps in the neighbourhood of
the fixes and two info items.

## Warnings

### CR83G-WR-01: an R83-T ruling with no selection line passes silently when the row cites no ruling

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:367-373` (type check), `:381`, `:251-259` (`check_section`)
**Issue:** For a T row (OA-SUITE, SHARD3-RESHARD), `check_section(tid, None, ...)` skips the verbatim
comparison because `cell is None`. When `tsec["sel"]` is empty, the `if tsec and tsec["sel"]` guard skips the
type check without adding a problem. If the row's Ruling cell is `-`, the function then returns early.
Probe: with `env["rul"]["R83-T01"]["sel"] = []` and the OA-SUITE row set to ruling `-`, `check_table`
returns `[]` (PROBLEMS 0). An unanswered row-type ruling is therefore read as satisfied. That is the same
class as CR83-CR-01, where an R83-T row bypasses its type check. It is reached when the ruling cell is
dropped rather than when it is cited, and it is not covered by a plant. A selection containing both
"FIXED" and "ACCEPTED" is also silently resolved to FIXED (`want_type` branch order).
**Fix:** In the `tid` block, add a problem when `tsec["sel"]` is empty or does not have exactly one line,
and when `want_type is None`. For example:
```python
if tsec is not None and len(tsec["sel"]) != 1:
    add("END.accept_no_ruling", rid, tid + " has no single recorded selection")
```
Add a self-test plant that empties the T selection with the row's ruling cell set to `-`.

### CR83G-WR-02: `load_class72` has the hash-then-reread defect that WR-05 fixed for SITCHECK

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:133-136`
**Issue:** `load_class72` hashes `raw`, then calls `runpy.run_path(str(ROOT / CLASS72))`, which re-reads
the file from disk. The executed bytes are not the hashed bytes. This is the TOCTOU defect that
`load_sitcheck` was rewritten to remove, and CLASS72 is also executed code. The fix is only half-applied
across the two pinned loaders.
**Fix:** Reuse the `load_sitcheck` pattern: `exec(compile(raw, path, "exec"), {"__name__": "class72", "__file__": path})`.
Share one `_load_pinned(path, pin, name)` helper.

### CR83G-WR-03: no self-test proves that the executed bytes are the hashed bytes

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:633-649`
**Issue:** The two loader cases only prove that planted bytes are refused and that the real bytes load.
A regression to `sha_bytes(raw)` followed by `exec(read_bytes())`, which is the exact WR-05 defect, would
still pass all 36 cases. The refusal case never reaches exec, and the real-bytes case cannot tell which read was executed.
**Fix:** Make the pin injectable (a `pin` parameter on `load_sitcheck`). Call it with the sha256 of a small
snippet, `raw` set to that snippet, and the on-disk file differing. Assert that a marker global set by the
snippet is present in the returned dict.

## Info

### CR83G-IN-01: `closed_evidence` clauses are only exercised in combination

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:359-364`, plants at `:620-627`
**Issue:** The three plants cover the commit-set and touch clauses. The `not r["tests"]` and
`r["ruling"] == "-"` clauses have no plant of their own. In my probe, a CLOSED row with a ruling cell did
fire `closed_evidence`, but along with other problems. If either clause were deleted, no plant would fail.
**Fix:** Add two plants (CLOSED with a test cell, CLOSED with ruling `-` replaced) that expect `END.closed_evidence`.

### CR83G-IN-02: the SITCHECK pin is duplicated

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:58`, `:650-654`
**Issue:** `SITCHECK_SHA256` repeats CHECK83's `SIT_C`. The self-test keeps them equal, which is good, but the
test reads CHECK83 by regex (`SIT_C: "..."`). If CHECK83's formatting changes, the test reports "none" and
fails with a misleading message.
**Fix:** Have the failure message say that the regex did not match, as distinct from a pin mismatch.

---

_Reviewed: 2026-12-11_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
