---
phase: 82-driver-run-service-test-hardening
plan: 82-04 (gap closure for CR82-CR-01, CR82-CR-02)
reviewed: 2026-12-10T00:00:00Z
depth: deep
diff_range: f946713432..3585aa8a6e
commits:
  - 7b10162d99
  - cca898e64a
files_reviewed: 4
files_reviewed_list:
  - scripts/demo5_real_render.py
  - src/hayes_verify/run_service_entry.py
  - tests/test_demo5_real_render_driver.py
  - tests/test_v67_run_package.py
findings:
  critical: 0
  warning: 1
  info: 5
  total: 6
status: issues_found
---

# Phase 82 gap plan 82-04: Code Review Report

**Reviewed:** 2026-12-10
**Depth:** deep (both fixes probed against the real filesystem on scratch directories)
**Files Reviewed:** 4
**Status:** issues_found (no critical)

## Summary

Both critical findings are closed.

**CR82-CR-01 is closed for the output-directory side.** I copied `output_overlap_problems` verbatim
from 3585aa8a6e and measured it with `./.venv/Scripts/python.exe` (3.12.10). The input root was a
real directory under the session scratchpad. Every one of these spellings produced at least one
problem: the `\\?\`, `\\.\` and `\\.\C:` forms, the `\\localhost\C$` and `\\127.0.0.1\C$` forms,
`\\?\UNC\localhost\C$`, the forward-slash forms `//?/C:/` and `//localhost/C$/`, `\\?\GLOBALROOT\...`,
a lower-case drive, an upper-case path, a relative path, a drive-relative `C:name`, a root-relative
`\path`, `..` segments, a trailing dot, a trailing space, `::$INDEX_ALLOCATION`,
`:$I30:$INDEX_ALLOCATION`, the 8.3 short-name spelling (8.3 names are enabled on this volume), the
root itself, and an existing child.

Some spellings were not measured; I worked them out from `ntpath.realpath` instead:

- A `subst` drive resolves to the underlying `C:\...` and is caught.
- A mapped network drive resolves to UNC and is refused.
- A symlink to UNC resolves to UNC and is refused.

The test file's junction leg covers junctions.

**CR82-CR-02 is closed, with no fail-open left on this volume.** I measured NTFS name equivalence
for all 63,447 creatable BMP code points on C: (the store's volume). The probe created `k<c>k` with
`O_EXCL` in code-point order and took each collision's stored name from `realpath`.

- New `_fold`: 0 pairs where NTFS equates two names and `_fold` separates them.
- Old `_fold`: exactly 27 such pairs, the ones CR82-CR-02 named.
- Over-folding: the fix adds none. It merges exactly 27 fold groups (1,136 to 1,163), and each merge
  is a pair NTFS equates.
- U+00DF is kept.
- Supplementary-plane code points were not probed. NTFS does not fold surrogate pairs, and Python
  does, so any difference there can only be fail-closed (reasoned).

**Driver purity holds.** There is no new import and no subprocess, environment or clock reach. The
only new module name is `_NOT_DRIVE_LETTER`.

**Banned forms.** The tests use no `as monkeypatch`, no new `sys.modules`, no `importlib` and no
`exec`. Calls to `DRIVER["main"]` go only through `_run_main`, and no `DRIVER` root constant is
read. `pytest.MonkeyPatch.context() as patch` is the pattern this repository already uses
(`tests/test_v67_run_package.py:363`, `tests/test_demo1a_golden_package_sweep_coverage.py:293`).

**The RED legs and load-bearing proofs are real.**

- The lexical branch is load-bearing through the device legs. At BASE, `resolve()` reduces `\\.\C:`
  to `C:`, so the device legs already overlapped and only the phrase assertion can fail.
- The resolved branch is load-bearing through the patched-`resolve` leg.
- The allow case is pinned by the root-relative leg.
- Both `_fold` disarms fail their assertions. The old fold fails the partner sweep. The always-title
  fold fails `_fold("ß") == "ß"`.

The findings below are robustness gaps next to the fix. None reopens CR-01 or CR-02 on any reachable
path I could find.

The probe scripts are `C:\Users\OMack\AppData\Local\Temp\claude\s\642017794684\scratchpad\probe_drive.py`
and `C:\Users\OMack\AppData\Local\Temp\claude\s\642017794684\scratchpad\probe_fold.py`. Every scratch
directory they created was removed. Nothing in the repository was written except this report, and
no pytest was run.

## Narrative Findings (AI reviewer)

## Warnings

### CR82G-WR-01: The drive-letter rule applies only to the output directory. A non-plain root spelling still fails open inside `output_overlap_problems`

**File:** `scripts/demo5_real_render.py:455-467` (roots built at `:523`)

**Issue:** The new rule checks `spelled.drive` and `target.drive` of the output directory only.
Each root is still compared through `target.is_relative_to(Path(root).resolve())`. `resolve()` keeps
a `\\?\` prefix and a UNC spelling, so a root spelled that way never matches a plain-spelled output
directory.

Measured against the verbatim copy of the function:

| root | output dir | result |
|---|---|---|
| `\\?\C:\...\root` | `C:\...\root\out` | `[]` |
| `\\localhost\C$\...\root` | `C:\...\root\out` | `[]` |

So the fix is asymmetric. It makes the guarantee "cannot be shown not to overlap, so refuse" for one
argument only.

Reachability through `main` is low (reasoned, not measured, because the driver was not launched):

- `STORE_ROOT` and `RETAINED_PARENT` are plain constants.
- `REPO_ROOT = Path(__file__).resolve().parents[1]` does become verbatim when the script is launched
  by a `\\?\` path. Measured: `Path(r'\\?\C:\temp\standars\hayes-verify\scripts\demo5_real_render.py').resolve().parents[1]`
  is `\\?\C:\temp\standars\hayes-verify`.
- In that case, though, `shadow_problems(module_file, REPO_ROOT)` compares a plain
  `hayes_verify.__file__` against a verbatim `src` and refuses with exit 6 first.

The function's correctness therefore rests on an unstated and untested precondition: every root must
be plain. The keyword-injected roots in tests, or any future caller, can break it.

**Fix:** apply the same rule to every resolved root and refuse when any root is not plain. One
example, keeping the inline style the plan required:

```python
resolved_roots = [Path(root).resolve() for root in roots]
drives = ([spelled.drive] if spelled.drive else []) + [target.drive] + [r.drive for r in resolved_roots]
...
if target.is_relative_to(resolved_root)
```

Add one leg to `test_the_output_dir_may_not_overlap_an_input_root` that passes a `\\?\`-prefixed
root with a plain output directory and asserts that `_NOT_DRIVE_LETTER` appears.

## Info

### CR82G-IN-01: A colon-bearing part (`root:x`) passes the check; no write follows, but `main` ends in an unhandled traceback that carries the path

**File:** `scripts/demo5_real_render.py:455-467`, `:402` (`deliver`)

**Issue:** For `<root>:x` and `<root>:x\out` (an alternate-data-stream spelling), `output_overlap_problems`
returns `[]`. The part `root:x` is not `root`, and `resolve()` keeps it, so the rule does not
"refuse what cannot be shown not to overlap". This was measured on scratch.

The consequence was also measured on scratch: `mkdir` raises `NotADirectoryError` (winerror 267),
no stream or file is created, and `rglob` of the root is empty afterwards. So nothing lands in the
root.

The driver would still take the listings, render, and then die in `deliver` with an uncaught
exception whose message is the path. This step is outside D82-02's list of steps, but it is the only
path-printing exit left. `root::$INDEX_ALLOCATION` resolves back to the root and is caught.

**Fix:** also refuse when any part of `spelled` or `target` after the drive contains `:`, using the
same fixed phrase.

### CR82G-IN-02: The `path_key` docstring still claims NTFS equivalence, which the measured volume contradicts in the fail-closed direction

**File:** `src/hayes_verify/run_service_entry.py:987-991`

**Issue:** The `path_key` docstring still says the fold is "one code point to one code point (NTFS
compares through its upcase table)". CR82-CR-02's second half said this holds for length only. The
gap plan closed the fail-open half and left the sentence as it was.

On C:, 215 groups fold equal under the new `_fold` but are distinct NTFS names (measured). Examples:

- U+0049/U+0131
- U+0053/U+017F
- U+00B5/U+039C
- U+0345/U+0399/U+1FBE
- U+01C4/U+01C5
- Georgian Mkhedruli and Mtavruli (U+10D0.../U+1C90...)
- U+0524..U+052F

All of these are fail-closed. Each can only refuse a valid store or retained pair. The R72-07 test
docstring sentence "U+017F and U+0131 fold as NTFS does" is CR82-IN-02 and is routed to Phase 83 by
R82-E2. It is not re-reported here; the measurement only confirms it.

**Fix:** reword the sentence to "a superset of NTFS's upcase equivalence on the store volume (it may
merge names NTFS keeps distinct; it never separates names NTFS equates, measured over the BMP)". Or
carry the reword with CR82-IN-02 in Phase 83.

### CR82G-IN-03: The junction leg can leave a junction in the in-repository `.pytest-temp/` if the process dies between creation and `finally`

**File:** `tests/test_demo5_real_render_driver.py:239-253`

**Issue:** `finally: link.rmdir()` covers assertion failures. It does not cover a process kill, such
as the executor watchdog, Modern Standby or Ctrl-C. Both are documented as happening in this
repository's memory notes.

It also does not cover an `rmdir` that raises, for example because antivirus holds a handle. In that
case the junction stays in the in-repository basetemp, pointing at the module-scoped fixture store.
A dangling `.pytest-temp` junction has already broken whole-repo walkers once.

The window is small: two pure calls. This was reasoned, not measured.

**Fix:** none is needed for correctness. Optionally, check at the start of the leg for a leftover
`junctions/to-store` from an earlier session and remove it.

### CR82G-IN-04: The `isascii()` guard in the plain-drive test has no leg

**File:** `scripts/demo5_real_render.py:461`

**Issue:** No test feeds a non-ASCII-letter drive such as `é:`, or a digit drive such as `1:`. A
mutant that drops `drive[0].isascii()` survives every new assertion (reasoned).

Removing the guard could not fail open on a real system, because Windows drive letters are A-Z.
This is coverage only.

**Fix:** optionally add an `overlap(Path("1:/x"), roots)` leg asserting `_NOT_DRIVE_LETTER`, plus an
equivalent leg for a non-ASCII letter drive.

### CR82G-IN-05: A component with a trailing space resolves to a `\\?\` form and is refused even when it lies outside every root

**File:** `scripts/demo5_real_render.py:456-463`

**Issue:** Measured on scratch: `Path(r"C:\...\root \out").resolve()` returns `\\?\C:\...\root\out`.
`ntpath.realpath` keeps the prefix because the stripped form does not round-trip. The resolved-drive
branch then refuses.

The direction is fail-closed. The write location was checked too: `mkdir` of that spelling raises
`FileNotFoundError`, and Win32 does not strip a trailing space from an intermediate part, so it
never reached the root. This was not a hidden fail-open before the fix.

It is worth knowing about because it is the only real-world trigger of the resolved branch I found.
The test drives that branch only through the patched `Path.resolve`.

**Fix:** none is required. Optionally add a real trailing-space leg next to the patched one, so the
resolved branch is pinned by an unpatched input as well.

---

_Reviewed: 2026-12-10_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
