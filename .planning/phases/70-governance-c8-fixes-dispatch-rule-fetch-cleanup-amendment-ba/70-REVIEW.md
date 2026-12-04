---
phase: 70
reviewed: 2026-12-04T17:36:18Z
depth: standard
diff_base: e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1
files_reviewed: 10
files_reviewed_list:
  - src/hayes_verify/riskmvp_fetch.py
  - tests/test_riskmvp_fetch.py
  - tests/test_v61_closing_gate.py
  - tests/test_v62_closing_gate.py
  - tests/test_v61_closing_packet.py
  - tests/test_v67_run_package.py
  - tests/suite_shards.json
  - docs/v67_run_package/RUN_PACKAGE.md
  - docs/v67_run_package/WALKTHROUGH.md
  - docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md
findings:
  critical: 0
  warning: 4
  info: 7
  total: 11
status: issues_found
---

# Phase 70: Code Review Report

**Reviewed:** 2026-12-04
**Depth:** standard
**Files Reviewed:** 10 (the whole phase surface, `git diff e1d67fed21 HEAD -- <file>` read against each full file)
**Status:** issues_found

## Summary

I reviewed the 10 files of the R70-04 seam against D70-01..06 and R70-01..04. Context: CLAUDE.md,
`.planning/v6.7-DISPATCH-RULE.md` (read only), 70-CONTEXT.md, 70-PLAN-RULINGS.md and the 70-01..04
PLAN/SUMMARY files. No pytest was run. One probe of `ntpath`/`PureWindowsPath` behaviour was run
with `./.venv/Scripts/python.exe -I -c`. It touched no repository file.

What holds:
- **Fetch cleanup (D70-03/D70-04).** `_remove_temp` retries over `RENAME_RETRY_WAITS_SECONDS`
  through `_sleep`: 8 calls and 7 waits. A leftover is named on the refusal path and on the
  non-refusal `Exception` path. The next fetch names `<out>.partial` through `_output_problem`.
- **Fetch load-bearing legs.** The three legs genuinely disarm what they claim.
  `_live_mutant` copies the patched `shutil`/`_sleep` into the namespace copy, so the `(None,)`
  mutant really reaches the planned `rmtree`. The `_with_leftover` and `_output_problem`
  replacements are looked up through module globals by `fetch_retained_set`/`main`.
- **D70-01 re-pin.** It is confined to the three ruled test files. `e1d67fed21^` measures
  `1673c996d801602c33cd48438fcc0d44299df653`, as pinned. The `render_scope_section` clone
  redirects only the exact `("HEAD", "CLAUDE.md")` read. It can fail but cannot widen what is
  accepted, because the blob-id/sha256/length pins are unchanged.
- **v67 pair check.** It covers both D70-05 clauses: equal, parent, child and case/separator
  variants. Each clause has a real in-memory disarm leg.

Four warnings remain:
1. **WR-01.** The D70-05/06 pair check is applied only to the template filled with fixed samples.
   The developer's real substituted values are checked by nothing: the run service has no such
   refusal. Yet RUN_PACKAGE.md tells the developer "the pair is checked".
2. **WR-02.** The lexical normalisation fails open on overlap for Win32-equivalent spellings:
   trailing dot/space, and the `\\?\` and `\\.\` prefixes.
3. **WR-03.** Once the v6.1/v6.2 pins moved to a fixed historical commit, no test pins HEAD's
   CLAUDE.md beyond its 8091-B prefix. An unruled scope amendment appended before Phase 73 would
   pass every test.
4. **WR-04.** The blocked-cleanup leg of the generic `Exception` branch is untested.

There are no Critical findings. Nothing here runs, and every gap needs a further mistake before it
does harm.

## Structural Findings (fallow)

No structural pre-pass was provided for this review.

## Narrative Findings (AI reviewer)

## Warnings

### CR70-WR-01: The retained-set pair check never sees the developer's real values, yet the package says the pair is checked

**File:** `docs/v67_run_package/RUN_PACKAGE.md:31-35`; `tests/test_v67_run_package.py:81-87`, `:227-236`, `:434-438`
**Issue:** `package_pair_problems` and `pair_problems` run only on `RUN_PACKAGE.md`, with the
placeholders replaced by `COMMAND_SAMPLES`. The samples are fixed and disjoint by construction:
`C:/sample/v67-retained` and `C:/sample/v67-store`. So the D70-05 refusal proves one thing only: the
template binds `--retained-set` and `--out` to the same placeholder. That is already what
`placeholder_problems` asserts.

The values the developer types at run time are never compared. Nothing stops `<ABS STORE ROOT>` and
`<ABS RETAINED PARENT>` being filled with the same directory, or one inside the other, or
`--retained-set` being mistyped:
- the run service has no overlap or mismatch refusal (a grep for
  `overlap|is_relative_to|retained_set.*store_root` over `src/hayes_verify/run_service_*.py` finds
  nothing);
- `_parse_arguments` / `_paths_absolute` check absoluteness only.

Even so, RUN_PACKAGE.md:31-35 says: "The pair is checked by `tests/test_v67_run_package.py`: it
refuses a `--retained-set` that is not the fetch's `--out`, and a store root and retained set that
overlap either way". An operator reads that as a guard on their own command. This is the
"prose asserting a control" pattern that CLAUDE.md § Threat models warns about. CR69-WR-04 is
fixed for the text, not for the pair the run will actually use.

**Fix:** Do both of the following.
1. Reword the RUN_PACKAGE.md bullet so it is true. Suggested wording: "The template is checked by
   `tests/test_v67_run_package.py`; the values you substitute are not checked by any command."
2. In Phase 72, give the developer an executable pre-run check over the two filled lines, and add it
   as a walkthrough step before step 4. The check must be read-only, start nothing and read no
   credential. For example, `pair_problems` exposed through a tiny `-m` entry point, or a
   documented one-liner over the filled `!` lines.

### CR70-WR-02: The overlap clause fails open for Win32-equivalent path spellings

**File:** `tests/test_v67_run_package.py:191-208`
**Issue:** `_normalised` is `PureWindowsPath(ntpath.normcase(ntpath.normpath(p)))`. Win32 path
normalisation treats several spellings as one directory, without touching the disk, but this
function does not. Measured with the venv interpreter:
- `paths_overlap('C:/s/r.', 'C:/s/r/retained')` is `False`. Win32 strips a trailing dot, so
  `C:\s\r.` is `C:\s\r`, which contains the retained set.
- `paths_overlap('C:/s/r ', 'C:/s/r/retained')` is `False`, for the same reason with a trailing
  space.
- `paths_overlap('//?/C:/s/r', 'C:/s/r/retained')` is `False`. Its parts are
  `('\\\\?\\c:\\', 's', 'r')` and its drive differs, yet `_absolute` accepts it as absolute. The
  same holds for `//./C:/s/r`.

So a store root spelled in any of these ways passes the D70-05 "overlap either way" clause while
being the same directory as, or a parent of, the retained set. That is a fail-open in the
normalisation D70-06 asks for: "compared as Windows paths with case and separators normalised".
The mismatch clause fails closed for the same inputs: `C:/a/out` against `C:/a/out.` is reported as
a mismatch.

**Fix:** Fail closed on the forms that cannot be normalised simply, and normalise the rest:

```python
def _absolute(path: str) -> bool:
    p = PureWindowsPath(path)
    if str(p).startswith(("\\\\?\\", "\\\\.\\")):
        return False  # device/extended prefixes refused, not normalised
    if any(part != part.rstrip(". ") for part in p.parts[1:]):
        return False  # Win32 strips trailing dots/spaces; refuse rather than guess
    return p.is_absolute()
```

Add `'C:/s/r.'`, `'C:/s/r '` and `'//?/C:/s/r'` as planted cases with their exact expected
problems.

### CR70-WR-03: After the D70-01 re-pin, no test detects bytes appended to HEAD's CLAUDE.md before Phase 73

**File:** `tests/test_v67_run_package.py:126-133`, `:364-365`; `tests/test_v61_closing_gate.py:850-882`; `tests/test_v62_closing_gate.py:889-925`
**Issue:** Before the swap, the v6.1/v6.2 gate tests pinned `HEAD:CLAUDE.md` to an exact length and
sha256. D70-01 moved them, as ruled, to `CLAUDE_PRE_SWAP_COMMIT`. Comparing two fixed historical
commits stays green whatever HEAD holds.

The only remaining HEAD guards are prefix checks:
- `claude_base_problems`, which by design "never asserts that CLAUDE.md is exactly 8091 bytes";
- `demo3_run_request_draft.claude_prefix_problems`, which is also prefix-only.

So between now and Phase 73, a commit that appends text to CLAUDE.md turns no test red. That
includes an agent appending the not-yet-adopted § Scope amendment, which is the very text that
authorizes the run. R70-02 rules that the prefix is guarded now and the append is guarded by Phase
73's test. It does not rule that the suffix is unguarded in Phases 70-72, and the re-pin is what
opened this window. The dispatch check refuses plans that list CLAUDE.md, but it does not see a
commit.

**Fix:** Add a phase-bounded exact check to `tests/test_v67_run_package.py`, which Phase 73's
append test replaces by ruling:

```python
def test_claude_md_has_no_suffix_before_the_amendment_is_ruled() -> None:
    head = packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")
    assert len(head) == CLAUDE_BASE_LENGTH, "CLAUDE.md grew before RAMD-01 (Phase 73)"
```

Give it an in-memory load-bearing leg, for example `base + b"x"`.

### CR70-WR-04: The blocked-cleanup leg of the generic `Exception` branch has no test

**File:** `src/hayes_verify/riskmvp_fetch.py:811-816`; `tests/test_riskmvp_fetch.py:1834-1990`
**Issue:** `fetch_retained_set` has three cleanup branches. The tests cover only the
`FetchRefusedError` branch with a blocked cleanup: the rename-exhaustion leg and the read-refusal
leg.

The `except Exception` branch rewrites a non-refusal exception, such as a `KeyError` from
`commit["commit"]["tree"]` or a `RuntimeError` from the opener, into
`FetchRefusedError(FETCH_FAILED, detail="<Type>; leftover <path>")` when the cleanup stays blocked.
No test reaches that leg:
- the existing `FETCH_FAILED` / `RuntimeError` test at `:724-726` runs with a working `rmtree`;
- no disarm leg covers it.

Removing the `if not _remove_temp(temp)` clause from this branch would leave the leftover silent
again on this path, which is the CR69-WR-01 defect. Every test would stay green.

**Fix:** Add a `_cleanup_case` run with a raising opener (the one used at `:724`) and
`rmtree_failures=None`. Assert
`["refusal: FETCH_FAILED", f"detail: RuntimeError; leftover {partial}"]` with 8 rmtree calls. Add it
as a third leg of `test_the_leftover_naming_is_load_bearing`.

## Info

### CR70-IN-01: The `BaseException` branch discards the cleanup result, so an interrupted fetch can leave a silent residue

**File:** `src/hayes_verify/riskmvp_fetch.py:817-819`, `:786-789`
**Issue:**
- On `KeyboardInterrupt` / `SystemExit`, the return value of `_remove_temp(temp)` is ignored. A
  blocked cleanup leaves `<out>.partial` and nothing names it.
- The docstring says "On any exception ... if it is still present the refusal's detail names it",
  which overstates what this branch does.
- The interrupt also waits up to 3.55 s inside `_remove_temp`.

D70-04 names the leftover on the next fetch, so the impact is low.

**Fix:** Narrow the docstring to "on any refusal or error". Optionally write
`leftover <path>` to stderr before re-raising when `_remove_temp` returns False.

### CR70-IN-02: `CLAUDE_PRE_SWAP_COMMIT` is pinned four times and its "parent of e1d67fed21" claim is asserted nowhere

**File:** `tests/test_v61_closing_gate.py:819-822`; `tests/test_v62_closing_gate.py:826-829`; `tests/test_v61_closing_packet.py:31-38`; `tests/test_v67_run_package.py:50-51`
**Issue:** Each comment says the commit is "the parent of the developer's 8091-B swap e1d67fed21".
The value is correct (`git rev-parse e1d67fed21^` = `1673c996d8...`), but no test checks it. No test
checks that it is an ancestor of HEAD either. The four copies can drift independently.
**Fix:** Add one assertion in `test_v67_run_package.py`: `git rev-parse SWAP_COMMIT^` equals
`PRE_SWAP_COMMIT` and both are ancestors of HEAD. Assert that the other three constants equal it.

### CR70-IN-03: The autouse clone means `test_v61_closing_packet.py` never executes the real `render_scope_section`, and a plant message still says "at HEAD"

**File:** `tests/test_v61_closing_packet.py:40-75`, `:1318-1322`
**Issue:** `_claude_pre_swap` is autouse, so every test in the module uses the clone. That is
acceptable under D70-01: the clone shares `__code__`, and the D70-01 disclosure is present.
Two consequences:
- If a later frozen-module change made `render_scope_section` read CLAUDE.md through a helper other
  than `blob_at`, the redirect would silently miss it. The tests would turn red, not falsely green,
  but the cause would be obscure.
- The W2 plant assertion still reads `"... is not the blob of CLAUDE.md at HEAD"`, although the data
  for CLAUDE.md is now read at `1673c996d8`.

**Fix:** Add a comment at `:1322` noting that the read is redirected. Optionally assert in the
fixture that `_REAL_SCOPE_SECTION.__code__.co_names` contains `blob_at` and `sc4_exit`, so a changed
lookup fails with a clear message.

### CR70-IN-04: Two v67 checks have weak negative controls

**File:** `tests/test_v67_run_package.py:393-400`, `:427-431`, `:472-476`
**Issue:**
- The base-statement leg disarms the whole `base_statement_problems` function, not each clause.
- `placeholder_problems` has no load-bearing leg. Its only negatives assert `!= []`, both for the
  STORE_ROOT swap and for v66, and v66 fails it for several reasons at once. Several of its clauses
  (`--retained-set` not the `--out` token, `<ABS NEW DIR>` present, samples not distinct) could
  become dead without any test noticing.

**Fix:** Assert exact problem lists for planted single-defect texts, one per clause.

### CR70-IN-05: `placeholder_problems` crashes rather than reporting on a malformed command line

**File:** `tests/test_v67_run_package.py:239-251`
**Issue:**
- `_RAW_TOKEN.findall(line[2:])[2]` raises `IndexError` on a `!` line with fewer than three tokens.
- `_flag_tokens` assumes strict flag/value alternation from token 3, so a stray token shifts every
  pairing.

Both fail the test with an error rather than a named problem.

**Fix:** Guard the token count and return a named problem, for example
`[f"command line too short: {line}"]`.

### CR70-IN-06: The package does not tell the developer how to spell paths for a `!` command under Git Bash

**File:** `docs/v67_run_package/RUN_PACKAGE.md:22-29`; `docs/v67_run_package/WALKTHROUGH.md:20-30`
**Issue:** The `!` lines run in Git Bash. An unquoted `C:\runs\store` becomes `C:runsstore`, and an
unquoted path with spaces splits into two tokens. Both are refused by the parsers, so this fails
closed. Still, nothing in the docs says "forward slashes, quote paths with spaces".
**Fix:** Add one sentence: "Fill each `<...>` with a forward-slash absolute path, quoted if it holds
a space."

### CR70-IN-07: `_LAST_RMTREE` is a module-global list that grows across tests and is read by position

**File:** `tests/test_riskmvp_fetch.py:1812`, `:1867`, `:2010`
**Issue:** `test_the_cleanup_retry_is_load_bearing` relies on `_LAST_RMTREE[-1]` being the stand-in
installed by its own disarmed run. It is correct today, but it is order-coupled hidden state.
**Fix:** Return the planned stand-in, or its call list, from `_cleanup_case` and assert on that.

---

_Reviewed: 2026-12-04T17:36:18Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
