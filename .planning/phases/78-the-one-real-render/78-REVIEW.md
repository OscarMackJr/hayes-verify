---
phase: 78-the-one-real-render
reviewed: 2026-12-08T00:00:00Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - scripts/demo5_real_render.py
  - tests/test_demo5_real_render.py
  - tests/suite_shards.json
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 5
  info: 4
  total: 9
status: issues_found
---

# Phase 78: Code Review Report

**Reviewed:** 2026-12-08
**Depth:** standard
**Files Reviewed:** 4 (the two JSON files only as a diff against 4e069b2987)
**Status:** issues_found

## Summary

The driver is in good shape on the main questions.

- **Imports:** The detectors are imported from the test helpers, not retyped. `test_the_detectors_are_imported_not_copied` checks the import pairs and that no same-named function is defined.
- **Writes on refusal or a hit:** `deliver` writes only on a clean result. A refusal or a hit never reaches `mkdir`, and an output directory that is not empty is refused twice, in `main` and in `deliver`.
- **Listings and shadow check:** The listings only read bytes. `shadow_problems` uses `resolve().is_relative_to(src)` correctly.
- **Skip legs:** The skip legs skip only when the store directory or the retained child directory is absent. Any other fault raises.
- **Shard JSON:** The shard and estimate diffs are consistent. The count moves from 9942 to 9959 (+17) and shard-1 from 286 to 303 (+17). The estimate line says "17 passed".

No Critical issues were found. The weaknesses are in the exception handling, in an unvalidated `--output-dir`, and in thin coverage of `main()` itself.

## Warnings

### CR78-WR-01: `--output-dir` is not checked against the store, retained parent or repository

**File:** `scripts/demo5_real_render.py:393-401, 329-337`
**Issue:** The test pins the default `OUTPUT_DIR` as being outside the three roots. The CLI argument has no such guard. `--output-dir` can name a new or empty directory under `STORE_ROOT`, `RETAINED_PARENT` or the repository. `deliver` then writes there, which breaks D78-03 and the read-only guarantee. `main` only notices later, through the after-listing comparison. By then the file is written, and the driver just returns 4.
**Fix:** Refuse before any read, as a new refusal code with a distinct exit code:
```python
resolved = output_dir.resolve()
if any(resolved.is_relative_to(r.resolve()) for r in (STORE_ROOT, RETAINED_PARENT, REPO_ROOT)):
    print("refusal: OUTPUT_DIR_INSIDE_INPUTS"); return 7
```
Add a test that calls `main` with such a directory and asserts that nothing is created.

### CR78-WR-02: The file is written before the post-render listing and input checks, so exit 4 leaves a written render

**File:** `scripts/demo5_real_render.py:416-436, 338-339`
**Issue:** `deliver` runs before the "after" listings are taken. If the store or the retained set changed during the render, `main` returns 4 with the output file already on disk. D78-06 says nothing is written on a refusal. Likewise, `deliver` raises `RuntimeError` after writing when the read-back differs, and it leaves the bad file in place. The write is also non-atomic, so a crash mid-write leaves a partial file.
**Fix:** Take the "after" listings and compare them before `deliver`. Better still, write to a temp name inside the directory and `replace` it. On a read-back mismatch, remove the file.

### CR78-WR-03: `_guarded` catches only ValueError, KeyError and IndexError, and an escaping exception can print render text

**File:** `scripts/demo5_real_render.py:208-213`
**Issue:** A detector that raises `AssertionError`, `TypeError` or `AttributeError` on odd text escapes `_guarded`. `main` has no handler, so Python prints a traceback. An assertion message built from the render text would then reach stdout or stderr, against D78-05 ("hashes only"). Nothing is written, so it fails closed, but the report for a STOP would be in an unspecified form. The `figures` check is also unguarded: `derived_figures` can raise `KeyError` or `TypeError` on an unexpected results shape. `reverified_rows` and `build_results` are likewise unguarded for `json.JSONDecodeError`, which is a `ValueError`, and for other errors.
**Fix:** Wrap in `main` with `except Exception as exc: print("refusal: DRIVER_ERROR", type(exc).__name__); return 8`. Never print `str(exc)`.

### CR78-WR-04: `main()` carries the fail-closed sequencing and has no test

**File:** `tests/test_demo5_real_render.py` (absent); `scripts/demo5_real_render.py:391-436`
**Issue:** The tests cover `deliver`, `listing`, `shadow_problems` and `summary_lines` separately. Nothing calls `main`. These are untested:
- the exit-code mapping (2, 3, 4, 5, 6);
- the order of the shadow check, the non-empty check and the reads;
- that the pre-check refuses before any store read;
- that a refusal prints the `refusal:` line and writes nothing.

The driver's own constants (`STORE_ROOT` and the others) are pinned, and `main` uses them directly. It could therefore only be tested by monkeypatching the driver's globals, and the repository's purity rules discourage that. The structure invites the gap.
**Fix:** Give `main` injectable roots (keyword arguments defaulting to the constants). Add fixture-store tests for each exit code and for "output dir empty after refusal".

### CR78-WR-05: The test "the inputs are unchanged by the render" never renders

**File:** `tests/test_demo5_real_render.py:539-546`
**Issue:** The test only compares the current listing to the pinned digest. It does not render, so it proves the render read nothing only if another test ran first in the same process. The pinned digests also make the test fail on any later legitimate file addition in the store. In isolation, or under `-k`, the test proves nothing about the render.
**Fix:** List the store and retained set, call `_real_result()`, list again, and compare the before and after listings. Keep the pinned digests as a second assertion.

## Info

### CR78-IN-01: `figures=None` makes the "figures" check report zero hits

**File:** `scripts/demo5_real_render.py:274-276`
**Issue:** A skipped figure check returns 0, the same value as a clean one. `main` always passes `PRE_REGISTERED`, so the real run is safe. Any other caller that passes `None` gets a check that looks clean and ran nothing.
**Fix:** Make `figures` required for the real path, or have `None` report a distinct "not run" value, for example by omitting the key.

### CR78-IN-02: The import test checks that a detector is imported, not that it is used

**File:** `tests/test_demo5_real_render.py:476-497`
**Issue:** The test accepts a bare import that is never called. A later edit could remove a call from `check_counts` and still pass. The plant test (`test_each_check_fires_on_its_plant`) does catch this today, because each plant needs its detector. The import test alone is weaker than its name.
**Fix:** Assert that each detector name also appears as a `Name` or `Call` target in `check_counts`.

### CR78-IN-03: `shadow_problems` does not handle a missing `__file__`

**File:** `scripts/demo5_real_render.py:358-363, 396`
**Issue:** `hayes_verify.__file__` is `None` for a namespace package. `Path(None)` then raises `TypeError` instead of reporting a shadow. The shadow check also runs after every `hayes_verify` module is imported at the top of the file. A shadow is detected, but the shadowing code has already executed. This is acceptable for T-1-28 as a report, but the docstring should not suggest the check prevents execution.
**Fix:** `Path(module_file or "")`, and treat the empty string as a problem.

### CR78-IN-04: Minor tidiness

**File:** `scripts/demo5_real_render.py:247`, `tests/test_demo5_real_render.py:599`
**Issue:** The `values[:]` slice copy is pointless. `zip(..., strict=False)` in `_record_problems` follows a length check, but it is still the lenient form of a zip that should be strict. `_hits` is a trivial `len` alias.
**Fix:** Use `values` and `strict=True`, and call `len` directly.

---

_Reviewed: 2026-12-08_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
