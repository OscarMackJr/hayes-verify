---
phase: 82-driver-run-service-test-hardening
reviewed: 2026-12-10T20:02:02Z
depth: standard
diff_range: bb177324a2..HEAD
files_reviewed: 9
files_reviewed_list:
  - scripts/demo5_real_render.py
  - src/hayes_verify/run_service_entry.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_demo5_real_render.py
  - tests/test_demo5_real_render_driver.py
  - tests/test_run_service_retained_gates.py
  - tests/test_run_service_store_gates.py
  - tests/test_v67_consumption_record.py
  - tests/test_v67_run_package.py
findings:
  critical: 2
  warning: 5
  info: 5
  total: 12
known_not_counted: 2
status: issues_found
---

# Phase 82: Code Review Report

**Reviewed:** 2026-12-10T20:02:02Z
**Depth:** standard
**Files Reviewed:** 9 (only what changed in `bb177324a2..HEAD`)
**Status:** issues_found

## Summary

The driver now checks everything before it writes. Every exit-2/3/4 return and all four `listing` calls
come before the single `deliver` call. The step and detector exceptions that are guarded print only
`error <step>: <ClassName>`. The CR72 test legs (IN-02 single-caller, IN-07 undecodable file, IN-08 HEAD
drafts) are load-bearing as written. The CLRS-03 pin bumps match the decisions.

Two defects fail open and are new in this range:

1. **The D82-03 overlap check can be bypassed by path spelling.** A `\\?\` verbatim prefix or a UNC
   admin-share spelling of the store root, the retained parent or the repository root passes the check.
   The driver then writes into that root *after* the after-listings, so exit 4 cannot see the write.
2. **The CR72-IN-01 `_fold` is not one-to-one with NTFS.** It regresses 27 Greek code points that the old
   `name.upper()` matched. NTFS treats each of them as equal to its titlecase partner. This was measured
   on this volume.

The other problems are uncaught failure paths outside the 0/2/3/4/5/6 exit set (not A3) and test vacuity.
The fixture layout nests the store and the repository inside the retained parent, so no `main`-level leg
can tell which root, or which listing, fired. Several new checks also have rules that no plant ever
exercises.

How the findings were established: by reading the code, and by in-memory probes through
`./.venv/Scripts/python.exe`. These were `output_overlap_problems` and `paths_overlap` on prefixed
spellings, a full code-point scan of `_fold`, and NTFS equality measured by creating a name and checking
whether its case partner exists, done in a scratch directory outside the repository. No pytest was run,
and no source file was modified.

## Known items (listed, not counted)

- **K-1:** `check_counts` evaluates `claim_values(text)` outside `_guarded`, at
  `scripts/demo5_real_render.py:290`. CR82-WR-02 below covers the *other* unguarded statements around it,
  which are a separate defect.
- **K-2:** the `_two_caller_store` docstring is stale. It still says "with `publish` renamed", but the
  fixture def is now `_publish_exclusive` (`tests/test_v67_consumption_record.py:189`).

A3 (uncaught `build_inputs`/`listing` failures) is out of scope by ruling and is not reported.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR82-CR-01: The output-dir overlap check is bypassed by `\\?\` and UNC spellings, so the render lands inside an input root after the listings

**File:** `scripts/demo5_real_render.py:445-455` (called at `:510-513`); untested in
`tests/test_demo5_real_render_driver.py:181-203`

**Issue:** `output_overlap_problems` compares `Path(output_dir).resolve()` with
`Path(root).resolve()` using `is_relative_to`. On this interpreter `resolve()` keeps a `\\?\` verbatim
prefix and keeps a `\\localhost\C$\...` admin-share spelling. Neither spelling is then relative to the
`C:\...` root. Measured against the real driver function, with the default roots:

| `--output-dir` | problems |
|---|---|
| `C:\temp\v67-run\store\out` | 1 |
| `\\?\C:\temp\v67-run\store\out` | **0** |
| `\\localhost\C$\temp\v67-run\store\out` | **0** |
| `\\?\C:\temp\standars\hayes-verify\out` | **0** |

A directory that does not exist yet also passes the not-empty check at `:507`. The run then goes through
the listings and `render_checked`, and the after-listings are taken at `:526-527`. Then `deliver` runs
`mkdir` and writes the render inside the store, or inside the protected worktree. The exit-4 comparison
has already run, so this mutation of an input root is invisible and the driver exits 0. This is exactly
the failure D82-03 exists to refuse.

The repository already has a normaliser that handles the verbatim prefix, `run_service_entry.paths_overlap`
(D71-02). For the `\\?\` spelling of the store path it returns `True`. The driver does not use it.
Case, a junction, a non-existent child under a junction, `..`-relative paths and a trailing dot are all
caught correctly. Those were measured too.

**Fix:** refuse any output dir that does not spell a plain drive-letter path, and compare through the
shared normaliser:
```python
def output_overlap_problems(output_dir, roots):
    target = Path(output_dir).resolve()
    if not target.drive or len(target.drive) != 2 or target.drive[1] != ":":
        return ["output directory is not a drive-letter path"]  # \\?\, \\.\, UNC
    return [
        f"output directory overlaps input root {position}"
        for position, root in enumerate(roots)
        if target.is_relative_to(Path(root).resolve())
        or entry.paths_overlap(str(Path(root).resolve()), str(target))
    ]
```
Add `\\?\`, `\\.\` and `\\localhost\C$` legs, plus a junction leg, to
`test_the_output_dir_may_not_overlap_an_input_root`.

### CR82-CR-02: `_fold` fails open for 27 code points that NTFS equates and that `name.upper()` used to match

**File:** `src/hayes_verify/run_service_entry.py:979-981`, `:1013`

**Issue:** `_fold` keeps a code point unchanged whenever `c.upper()` is longer than one character. For
27 code points that is the wrong answer:

- Which code points: the Greek forms with ypogegrammeni, U+1F80–1F87, U+1F90–1F97, U+1FA0–1FA7, U+1FB3,
  U+1FC3 and U+1FF3.
- Why: each has a single-code-point simple uppercase, its titlecase form (U+1F88..., U+1FBC, ...). Their
  full uppercase is two characters, so `_fold` keeps both members of each pair as they are, and they stay
  different.
- What NTFS does, measured on this volume by creating `nᾀ` and testing whether `nᾈ` exists: `ᾀ`≡`ᾈ` and
  `ᾳ`≡`ᾼ`.
- Before this phase: `name.upper()` mapped both members of each pair to the same two-character string, so
  they overlapped (`'\u1f80'.upper() == '\u1f88'.upper()` is `True`).
- Now: `paths_overlap("C:\\a\u1f80", "C:\\A\u1f88\\x")` returns `False`.

The CR72-IN-01 fix therefore turned a correct match into a miss. The miss is in the fail-open direction,
in the guard that keeps the retained set out of the store root.

The fold is also not injective in the other direction:

- `ſ`/`s`, `ı`/`I`, `µ`/`Μ`, `ς`/`Σ`, `ǅ`/`Ǆ` and `ͅ`/`Ι` all fold equal, but NTFS keeps every one of
  these pairs distinct (measured).
- This direction is fail-closed only.

So the docstring's claim of "one code point to one code point (NTFS compares through its upcase table)"
holds for length only. It does not hold as an equivalence with NTFS. No `OVERLAP_TABLE` row covers the
iota-subscript pairs, so the regression is green.

**Fix:** where the full uppercase is longer than one character, fall back to the single-character
titlecase before keeping the code point. That is the simple uppercase mapping for every one of the 27
code points:
```python
def _fold(name: str) -> str:
    def one(c: str) -> str:
        upper, title = c.upper(), c.title()
        if len(upper) == 1:
            return upper
        return title if len(title) == 1 else c  # simple uppercase via titlecase
    return "".join(one(c) for c in name)
```
Both members of each of the 27 pairs then map to the titlecase form, and `ß` (title `Ss`) is still kept.
Add rows `("C:/s/\u1f80", "C:/s/\u1f88/retained", True)` and `("C:/s/\u1fb3", "C:/s/\u1fbc/retained", True)`
to `OVERLAP_TABLE` (`tests/test_v67_run_package.py:577-603`) and bump the pinned count at `:639`.

## Warnings

### CR82-WR-01: `deliver` failures and a file-valued `--output-dir` escape the exit set with a traceback that carries a path

**File:** `scripts/demo5_real_render.py:400-411`, `:507`, `:543`

**Issue:** The exit set is meant to be exactly 0/2/3/4/5/6 (SC1), and nothing should print a traceback,
a path or a value (D82-02). Three reachable paths in this range break that, and none of them is A3:

- **`deliver` raises out of `main`, at `:543`.** The `mkdir` at `:400`, the `write_bytes` at `:406` and
  the `Path.replace` at `:409` can each raise `OSError`, and the hash mismatch raises `RuntimeError` at
  `:408`. Nothing in `deliver` or `main` catches any of these, so the interpreter prints a traceback and
  exits 1. An `OSError` message includes the full path, for example `[WinError 5] ...:
  'C:\\temp\\v70-render\\.riskmvp-...partial' -> ...`. The `.partial`/`replace` code is new in this
  range.
- **A file-valued `--output-dir`, at `:507`.** When `--output-dir` names an existing regular file,
  `output_dir.iterdir()` raises `NotADirectoryError(path)` before any check. That gives the same
  traceback, the same path, and exit 1, and a single typo is enough to trigger it.

**Fix:** keep the D82-01 order, but contain the write and the directory probe:
```python
if output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir())):
    print("refusal: OUTPUT_DIR_NOT_EMPTY"); return 5
...
try:
    outcome = deliver(result, output_dir, OUTPUT_NAME)
except Exception as error:  # noqa: BLE001
    print("error deliver: " + type(error).__name__); return 5
return 0 if outcome == "written" else 5
```
Add a leg that monkeypatches `Path.replace` (in memory) to raise. It should assert exit 5, no
`Traceback`, no `str(tmp_path)` in the output, and an empty output dir.

### CR82-WR-02: Statements around the guarded detectors still raise uncaught, and the guarded `derived_figures` step is unreachable for malformed results

**File:** `scripts/demo5_real_render.py:248-278`, `:358`, `:365-373`, `:374-379`

**Issue:** K-1 covers the unguarded `claim_values(text)` call. The rest of `check_counts` is also
unguarded, and `render_checked` calls it with no `try`:

- **`check_counts`.** The imports at `:249-259` are unguarded. So is the whole derivation at `:261-278`:
  `results["controls"]`, `row["evidence_origin"]`, `row["category"]["category"]`,
  `semantics.load_table()` and the `zip(..., strict=True)` calls.
- **The render encode.** In `render_checked`, `first.encode("utf-8")` at `:358` is also unguarded. A
  `render_fn` that returns a non-`str` raises `AttributeError` there, and a lone surrogate raises
  `UnicodeEncodeError`, whose message carries a position.
- **Consequences.** Every one of these exceptions prints a traceback and exits 1, which D82-02 forbids for
  "the figure, re-verification or results step of the checks".
- **Dead guard.** Lines `:263-265` compute the same origin and category counts that `derived_figures`
  computes. A malformed `results` therefore raises inside `check_counts` before the guarded
  `derived_figures` at `:374-379` is ever reached, so that guard never fires for the case it was written
  for.
- **Coverage.** The "figures" leg in `test_an_unexpected_exception_is_a_hit_not_a_traceback` plants its
  exception in `expected.get`, so it never exercises this.

**Fix:** move the preamble into a guarded step, and guard the `check_counts` call itself:
```python
try:
    counts = check_counts(first, ..., errors=errors)
except Exception as error:  # noqa: BLE001
    return _errored("checks", error)
```
Also move `encoded = first.encode("utf-8")` inside the render `try`, after a `isinstance(first, str)`
check.

### CR82-WR-03: Nested fixture roots make the `main`-level overlap and listing legs unable to tell the roots apart

**File:** `tests/test_demo5_real_render_driver.py:123-157` (layout), `:196-202`, `:227-232`,
`:309-313`, `:319-321`, `:331-336`

**Issue:** `runs.retained_run(base)` puts the store at `base/retained/caseN/store`, and `_driver_case`
puts the repository at `base/retained/caseN/repo`. Both are therefore inside `retained_parent =
base/retained`. As a result:

- **The overlap legs.** Every `main` overlap leg (`root / "out-not-yet"` for each position, `inside`, and
  `overlap_dir`) also lies inside the retained parent. A `main` whose `roots` list (`:510`) dropped
  `store_root` and `repository_root` would still return 5 on every leg.
- **The exit-4 legs.** The store writer plants into the store, which is also inside the retained parent,
  so both listings change. A `main` that never compared `store before`/`store after` (`:539-540`) would
  still return 4.

The 82-01 SUMMARY's Deviation 2 acknowledges the nesting only for the sibling and upper-case unit legs.
At the `main` level, the decisions' per-root requirements (D82-03 names three roots, D82-01 names "store or
retained listing changed") are asserted more weakly than they read.

**Fix:** build a layout with sibling roots, for example by copying the store and the repository out to
`base/store` and `base/repo`. Then add, per root, a `main` leg with only that root overlapping, and one
exit-4 leg that changes only the store and another that changes only the retained parent. Each should
be checked against a `main` with that root or comparison disarmed in memory.

### CR82-WR-04: The `.partial` cleanup and the errors-only refusal in `deliver` are never exercised

**File:** `scripts/demo5_real_render.py:397-411`; no leg in `tests/test_demo5_real_render_driver.py`
or `tests/test_demo5_real_render.py`

**Issue:** The D82-01 docstring says the temporary name never outlives the call, and the SUMMARY repeats
it. No test supports either claim: no test file references `.partial`. Nothing plants a failing write, a
hash mismatch or a failing `replace` and then asserts that the output directory holds neither the
`.partial` file nor the target. Likewise, the new `or result.errors` refusal at `:398` is never tested
alone, with errors present and every count zero. In `main` that case is shadowed by the exit-3 return, so
a mutant that drops `or result.errors` from `deliver` survives.

**Fix:** add `test_deliver_leaves_no_partial_on_failure`. It should monkeypatch, in memory,
`Path.replace` to raise and `_sha256` to return a wrong digest. Each time it should assert that `deliver`
raises or refuses and that `sorted(output.iterdir()) == []`. Add a `deliver(result._replace(errors=("x:
E",)), ...) == "refused: not clean"` leg.

### CR82-WR-05: `labels_retained_use_problems` has eight rules, but the plants prove only four, and one plant fires two rules at once

**File:** `tests/test_run_service_retained_gates.py:126-191`, `:272-286`

**Issue:** The checker refuses eight things:

1. another import form;
2. an alias count other than one;
3. a non-Load attribute context;
4. a call through the alias;
5. a read set that is not the pinned three;
6. any other use of the alias;
7. a demo3 build (`_callers_of_the_build`);
8. a `build_document` call.

The load-bearing test plants a fourth read (5), a call (4), a bare use (6) and a build call. Nothing
plants rules 1, 2 or 3, or a *missing* read (a subset of the three). The build-call plant
`fixture_run.build_document(...)` inside `def _sneak` fires rules 7 and 8 together, so neither rule is
proven load-bearing on its own. Separately, `importlib.import_module("hayes_verify.run_service_retained")`
evades both `_imports_retained` (`:115-123`) and this checker, because neither looks at string
arguments. An `R82-P2` pin that reads "exactly three constants, read-only" is weaker than it looks.

**Fix:** add plants for `import hayes_verify.run_service_retained`, a second aliased import,
`retained.WORKFLOW_SLOTS = ()`, and a source whose `ORIGIN_RETAINED` read is removed. Split the build
plant into a `build_document` call outside any function (rule 8 only) and a demo3 build that does not
name `build_document` (rule 7 only). Also flag any `Constant` string that contains `run_service_retained`
in the labels module.

## Info

### CR82-IN-01: Non-figure step failures are reported as `check figures: 1`, and a second figures failure discards the detector results

**File:** `scripts/demo5_real_render.py:331-334`, `:374-379`

**Issue:** `_errored` books a results, render or reverification failure as a `figures` hit, so the
summary shows `check figures: 1` for a render crash. The `error` line names the real step, but the check
line is misleading. In addition, if `derived_figures` raises in `check_counts` (counted, with an error
entry), the call at `:375` raises again, and `_errored("figures")` replaces the whole result. That drops
every other detector count and error that was already gathered. Exit 3 still holds, so this is
diagnostic only.

**Fix:** compute `derived` once, before `check_counts`, and pass it in. Book step failures under a
named step in `errors` without relabelling them as the figures check.

### CR82-IN-02: The R72-07 rows and docstring assert an NTFS equivalence that does not hold on this volume

**File:** `tests/test_v67_run_package.py:600-601`, `:633-637`; `src/hayes_verify/run_service_entry.py:985-987`

**Issue:** The docstring says "U+017F and U+0131 fold as NTFS does ... U+017F is `S` and U+0131 is `I`".
That was measured false here: NTFS keeps `nſ` and `ns` distinct, and `nı` and `nI` distinct. The rows
still pass because `_fold` over-folds, which is fail-closed. The stated rationale is nevertheless wrong,
and Phase 82 re-asserted it in its rewrite of the docstring.

**Fix:** reword the rows as deliberate over-folds ("refused conservatively, though NTFS keeps them
distinct"), and add the iota-subscript rows from CR82-CR-02.

### CR82-IN-03: The real-tree untracked-bypass test does not assert that its population is non-empty

**File:** `tests/test_demo1a_profile_boundaries.py:1218-1223`

**Issue:** The docstring says Wave 2D's `evaluator_registry.py` is in the population, but the test only
asserts `untracked_fallback_bypasses() == []`. In a clean checkout, or if `_tracked_module_names()`
someday counted the file, the population would be empty and the test green by vacuity, with nothing to
show it.

**Fix:** if D82-06 permits it, record the population size alongside the assertion, or assert
`"evaluator_registry.py" in untracked` with a skip message when it is absent.

### CR82-IN-04: The T-82-07 guard exempts calls inside any function named `_run_main`, matched by name

**File:** `tests/test_demo5_real_render_driver.py:384-414`

**Issue:** `_inside(tree, "_run_main")` collects nodes from *every* `FunctionDef` named `_run_main`. A
second, nested or later `def _run_main` that calls `DRIVER["main"]([])` without roots is exempt, and no
plant covers this.

**Fix:** exempt only the single top-level `_run_main` (`tree.body`), and assert that exactly one exists.

### CR82-IN-05: `_draft_bytes` turns every `OSError` from git into "draft absent"

**File:** `tests/test_v67_run_package.py:1044-1051`

**Issue:** A missing `git`, a corrupt repository or a failure of `rev-parse HEAD` all surface as the
"missing draft" `AssertionError`, which points the reader at the wrong cause. This is fail-closed, so
it is diagnostic only.

**Fix:** catch only the `cat-file` failure for a missing path (check `head_commit` first, outside the
`try`), and let other `OSError`s propagate.

---

_Reviewed: 2026-12-10T20:02:02Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
