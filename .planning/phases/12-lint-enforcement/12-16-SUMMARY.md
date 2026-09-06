---
phase: 12-lint-enforcement
plan: 16
subsystem: testing
tags: [ruff, noqa, pytest, lint-enforcement, gap-closure, tokenize]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    provides: "12-15's GR-01/GR-02 closure of the competing-config-file and E501-threshold-override
      fail-opens in the same file, and 11-test baseline this plan starts from"
provides:
  - "GR-03 closed: _NOQA_DIRECTIVE and _noqa_codes_in_source now read ruff's real code-separator
    vocabulary ([\\s,]+, not comma-only), with two-directional inline controls and the shipped
    no-punctuation prose control confirmed unbroken"
  - "GR-04 closed: _find_ruff_suppressions returns Counter[tuple[str, str]] rather than
    set[tuple[str, str]]; _DOCUMENTED_RUFF_SUPPRESSION_COUNTS pins the measured 22-occurrence,
    10-pair tree exactly, guarded by a total assert and a key-set-equals-frozenset assert"
  - "GW-02 closed: the dead tokenize.TokenizeError except clause replaced by a pure
    _noqa_codes_or_loud_failure(entry, source_text) helper naming tokenize.TokenError,
    SyntaxError, UnicodeDecodeError; test_an_untokenizable_surface_file_is_a_loud_failure drives
    it directly (no tmp_path, no new import) with a mandatory reverse control"
  - "Three false module-prose claims corrected: 'eight pre-existing ... suppressions' (20
    directives/8 files), 'the true, complete set found on disk' (a set of pairs cannot carry
    multiplicity), and the non-existent 'self-scan assertion' (GI-03, per Task 1 Step D)"
affects: [12-17, 12-18]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Counter-based multiset identity pin (collections.Counter), reused from
      tests/test_lint_line_length_regression.py's _multiset_symmetric_difference_message shape,
      for a second duplicate-carrying identity pin in this codebase"
    - "Pure guard-extraction: a try/except moved out of a set-scanning loop into a standalone,
      no-I/O function so a named test can drive the exception path directly with a literal
      string, never writing an untokenizable file into the protected worktree (Shape A,
      12-PATTERNS.md § 3½)"

key-files:
  created: []
  modified:
    - tests/test_aa4_suite_lint.py

key-decisions:
  - "_noqa_codes_or_loud_failure returns list[str], not the plan's sketched set[str] -- a set
    would immediately reintroduce GR-04's multiplicity bug one layer up, since
    _find_ruff_suppressions needs one entry per directive occurrence to build its Counter.
    Disclosed as a deviation; the function name, the named exception classes
    (tokenize.TokenError/SyntaxError/UnicodeDecodeError), and the AssertionError message shape
    all match the plan's interface exactly."
  - "_find_ruff_suppressions no longer calls _noqa_codes_in_comment_tokens (which dedupes into a
    whole-file set) -- it calls the new _noqa_codes_or_loud_failure instead, which preserves
    per-directive multiplicity. _noqa_codes_in_comment_tokens's docstring corrected to state this
    explicitly, since its own prior claim ('the one code path both the real scan and the
    quoted-directive reverse-control both call') became false the moment GR-04's fix landed;
    that function remains the exact code path the quoted-directive reverse-control drives."
  - "GI-03 (module docstring's non-existent 'self-scan assertion' parenthetical) closed by naming
    the real mechanism -- this module is itself a member of the derived lint surface, so a
    self-match would appear in the scan result and break the Counter equality assertion -- rather
    than adding a new assertion. Per plan Task 1 Step D this is recorded here for plan 12-18."

requirements-completed: [LINT-02]

# Metrics
duration: ~38min
completed: 2026-09-06
---

# Phase 12 Plan 16: GR-03/GR-04/GW-02 gap-closure (whitespace noqa codes, suppression multiplicity, dead tokenizer handler) Summary

**Closed GR-03, GR-04 and GW-02 — the noqa scanner now reads ruff's real whitespace-or-comma code
separator, the suppression pin counts 22 directive occurrences across 10 pairs instead of merely
their membership, and the tokenizer's loud-failure path now names an exception that exists and is
proven reachable by a driven test — all three confirmed against the live tree, not assumed.**

## Performance

- **Duration:** ~38 min (approx; first Read call to final verification)
- **Started:** 2026-09-06T22:38:00Z (approx)
- **Completed:** 2026-09-06T23:15:00Z
- **Tasks:** 3 completed
- **Files modified:** 1 (`tests/test_aa4_suite_lint.py`)

## Accomplishments

- `_NOQA_DIRECTIVE`'s codes group and `_noqa_codes_in_source`'s split widened from comma-only to
  `[\s,]+`, matching ruff 0.16.3's own whitespace-or-comma code-separator vocabulary (GR-03);
  two-directional inline controls added beside the existing WR-G06 pair, and the existing
  no-punctuation prose control confirmed still passing unchanged
- `_find_ruff_suppressions` converted from `set[tuple[str, str]]` to `Counter[tuple[str, str]]`;
  `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS` added, measured fresh from the post-GR-03 live tree (22
  occurrences, 10 pairs — matching the review's table exactly, no delta), guarded by a total
  assert and a key-set-equals-`_DOCUMENTED_RUFF_SUPPRESSIONS` assert so the three constants
  cannot drift apart (GR-04)
- `test_the_only_ruff_suppression_is_the_documented_one`'s equality assertion converted to
  `Counter` equality with a multiset symmetric-difference failure message, reusing the sister
  regression gate's message shape; observed RED in-process against a fabricated one-count
  decrement, with the module state confirmed restored afterward
- The dead `tokenize.TokenizeError` except clause (measured: `dir(tokenize)` names only
  `TokenError` on this interpreter) extracted into a pure `_noqa_codes_or_loud_failure` helper
  naming `tokenize.TokenError`, `SyntaxError`, `UnicodeDecodeError`; a new named test,
  `test_an_untokenizable_surface_file_is_a_loud_failure`, drives it directly on unterminated
  bracket source, with a mandatory reverse control proving the guard does not always fire (GW-02)
- Three false module-prose claims corrected (the "eight pre-existing suppressions" undercount,
  the "true, complete set found on disk" claim a set of pairs cannot support, and GI-03's
  non-existent "self-scan assertion" parenthetical)
- 11 → 12 tests in this file; combined six-file consumer-gate command passes at 92/92; the
  pair-file command (`test_aa4_suite_lint.py` + `test_lint_line_length_regression.py`) passes at
  exactly 20/20 as the plan's acceptance criterion states

## Task Commits

Each task was committed atomically:

1. **Task 1: GR-03 — let the scanner read the code separators ruff reads** — `cd28c56afc` (fix)
2. **Task 2: GR-04 — pin the suppressions by count, not by membership** — `e983dbea4e` (fix)
3. **Task 3: GW-02 — make the loud-failure path reachable, and drive it** — `b724414e12` (fix)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP/REQUIREMENTS update)

## Files Created/Modified

- `tests/test_aa4_suite_lint.py` — `_NOQA_DIRECTIVE`/`_noqa_codes_in_source` widened (GR-03);
  `_find_ruff_suppressions` converted to `Counter`, `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS` added
  (GR-04); `_noqa_codes_or_loud_failure` extracted and driven by a new test (GW-02); module prose
  corrected in three places

## Decisions Made

See `key-decisions` in frontmatter. In addition:

- Re-measured this plan's own test-count pin against the post-12-15 file rather than trusting the
  plan's pinned figure, per the prior-wave-context instruction: confirmed 11 tests before any edit
  in this plan (not 10 — 12-15 added one), 11 after Tasks 1 and 2 (each added assertions to an
  existing test, no new test function, exactly as both tasks' acceptance criteria state), and 12
  after Task 3 (one new test function). All three counts match every acceptance criterion in
  `12-16-PLAN.md` exactly.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_noqa_codes_or_loud_failure` returns `list[str]`, not the plan-sketched `set[str]`**
- **Found during:** Task 3, while extracting the tokenizer guard into a pure helper
- **Issue:** The plan's `<action>` text names the helper's return type `set[str]`. A `set` dedupes
  codes across the whole file, which is exactly the shape GR-04 (Task 2) closed one layer up in
  `_find_ruff_suppressions` — using a `set`-returning helper here would silently reintroduce the
  identical multiplicity bug at the layer directly below the fix.
- **Fix:** `_noqa_codes_or_loud_failure` returns `list[str]`, one entry per code per directive
  occurrence, with duplicates preserved. `_find_ruff_suppressions` builds its `Counter` from this
  list. The function's name, its two named-exception classes
  (`tokenize.TokenError`/`SyntaxError`/`UnicodeDecodeError`), its `AssertionError` message shape,
  and its purity (no `Path`, no I/O) all match the plan's interface exactly — only the container
  type differs, and the docstring states why in its own first paragraph.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Verification:** `test_an_untokenizable_surface_file_is_a_loud_failure`'s reverse control
  asserts `_noqa_codes_or_loud_failure(...) == ["BLE001"]` (a list), and
  `test_the_only_ruff_suppression_is_the_documented_one`'s `Counter` equality against
  `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS` (22 total) would fail immediately if any per-token dedup
  reappeared upstream of it — it does not.
- **Committed in:** `b724414e12` (Task 3 commit)

**2. [Rule 1 - Bug] `_noqa_codes_in_comment_tokens`'s own docstring claim corrected, one commit earlier than its cause**
- **Found during:** Task 2, while converting `_find_ruff_suppressions` to `Counter`
- **Issue:** `_noqa_codes_in_comment_tokens`'s shipped docstring claimed it was "the one code path
  both the real scan (`_find_ruff_suppressions`) and the quoted-directive reverse-control below
  call." That function unions every comment token's codes into one whole-file `set`, permanently
  losing the multiplicity GR-04 needs — so continuing to route the real scan through it would
  leave GR-04 unfixed. Once the real scan stopped calling it, the claim became false.
- **Fix:** Docstring reworded (Task 2) to state that the real scan no longer calls this function
  and why; re-worded again (Task 3) to name `_noqa_codes_or_loud_failure` as the real scan's
  actual code path once that helper existed. The quoted-directive reverse-control
  (`test_quoted_directive_is_not_scored_by_the_comment_token_path`) remains this function's one
  genuine caller and is unchanged.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Verification:** `test_quoted_directive_is_not_scored_by_the_comment_token_path` still passes
  unchanged; CLAUDE.md's threat-model rule ("a mitigation must name what enforces it") is why this
  was corrected immediately rather than left for a later plan to notice.
- **Committed in:** `e983dbea4e` (Task 2 commit); refined further in `b724414e12` (Task 3 commit)

---

**Total deviations:** 2 auto-fixed (both Rule 1 — bugs in the plan's own sketched interface or an
in-flight docstring claim, both caught and corrected before commit, both necessary for the fixes
to actually hold).
**Impact on plan:** Neither changes any acceptance criterion, grep pattern, or test name the plan
specifies. Both are documented here because CLAUDE.md requires a mitigation to name what actually
enforces it, and an unrevised docstring or a container-type mismatch would have been exactly the
kind of claim-not-matching-mechanism defect this whole gap-closure wave exists to close.

## Issues Encountered

None beyond the two deviations above.

## Task 1 Step A — Pre-fix fail-open, observed verbatim

Driven from the repository root, `./.venv/Scripts/python.exe -c` with
`sys.path.insert(0, "tests")`, against the pre-fix `_noqa_codes_in_source`:

```
d1 = _assemble_directive('noqa: BLE001 SIM103')
d1 repr: '# noqa: BLE001 SIM103'
result1: {'BLE001'}

d2 = _assemble_directive('noqa: BLE001 SIM103 -- classify, never propagate')
d2 repr: '# noqa: BLE001 SIM103 -- classify, never propagate'
result2: {'BLE001'}
```

The second, whitespace-separated code (`SIM103`) is invisible in both cases — matching
`12-REVIEW-GAPS.md`'s GR-03 measurement exactly, confirming the fail-open existed before any edit.

## Task 1 Step E — Post-fix live-tree pair set, unchanged

Driven after Steps B/C's widening, over `_lint_surface_paths()`:

```
found == documented: True
extra: set()
missing: set()
```

Widening the separator surfaced no new, previously-invisible suppression — the live tree carries
no whitespace-separated multi-code directive today. This is a negative result, stated rather than
assumed: had one existed, it would be a genuine undisclosed suppression for plan `12-18` to
disposition, not something to fold silently into the pin.

`grep -cF '[\s,]' tests/test_aa4_suite_lint.py` → `2` (the regex and the split, literal match —
the plan's own backslash-escaped grep invocation is shell-quoting-sensitive and undercounts; the
literal string count is the one that matters and is confirmed here).

## Task 2 Step A — Measured per-pair directive counts, matching the review exactly

Counted from the post-GR-03 scanner over `_lint_surface_paths()`, before any pin was written:

```
total: 22
('src/hayes_verify/aa4_fixture_evidence_provider.py', 'BLE001') 2
('src/hayes_verify/aa4_git_object_provider.py', 'BLE001') 1
('src/hayes_verify/aa4_github_app_launcher.py', 'BLE001') 2
('src/hayes_verify/aa4_live_runtime.py', 'BLE001') 2
('src/hayes_verify/aa4_real_evidence.py', 'BLE001') 4
('src/hayes_verify/aa4_real_evidence.py', 'SIM103') 1
('src/hayes_verify/aa4_run_orchestration.py', 'BLE001') 6
('src/hayes_verify/aa4_run_record_sink.py', 'BLE001') 2
('tests/test_aa4_run_orchestration_checkpoint_record.py', 'BLE001') 1
('tests/test_aa4_suite_checkpoint_record.py', 'BLE001') 1
```

**Matches `12-REVIEW-GAPS.md`'s ten-row table exactly — no delta.** `_DOCUMENTED_RUFF_SUPPRESSION_
COUNTS` was written from this measurement, not copied from the review's prose.

## Task 2 — Observed RED against a fabricated duplicate

In-process, module state mutated and restored inside a `try`/`finally`:

```
OBSERVED RED: arrived: [('src/hayes_verify/aa4_run_orchestration.py', 'BLE001')]; left: []
restored OK, test passes again
```

Decrementing one pair's pinned count by 1 (simulating a duplicate directive the pre-fix set-based
assertion could never see, since `set(_DOCUMENTED_RUFF_SUPPRESSIONS)` membership is unaffected by
count) turns the real test function red with a multiset-difference message naming exactly that
pair. The pre-fix `found == set(_DOCUMENTED_RUFF_SUPPRESSIONS)` assertion would have stayed green
under the identical mutation, since set membership does not encode counts at all.

## Task 3 Step A — Dead handler, observed verbatim

```
$ ./.venv/Scripts/python.exe -c "import tokenize; print([n for n in dir(tokenize) if 'rror' in n])"
['TokenError']
```

Driving the shipped pre-fix code path (`_noqa_codes_in_comment_tokens` inside the shipped
`except (tokenize.TokenizeError, SyntaxError)` tuple) on unterminated-bracket source `"x = (\n"`:

```
tokenize.TokenError: ('unexpected EOF in multi-line statement', (1, 0))

During handling of the above exception, another exception occurred:

AttributeError: module 'tokenize' has no attribute 'TokenizeError'. Did you mean: 'TokenError'?
```

The real `tokenize.TokenError` fires first (as expected on unterminated-bracket source), and the
`except` clause's own attribute lookup then raises `AttributeError` while resolving
`tokenize.TokenizeError` — proof the handler was dead code, not merely undertested. The post-fix
`_noqa_codes_or_loud_failure` raises the documented `AssertionError` naming the path and
"could not be tokenized" instead, driven directly by
`test_an_untokenizable_surface_file_is_a_loud_failure`.

## Consumer Gate Verification

```
$ ./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -q
............                                                             [100%]
12 passed in 0.42s

$ ./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -k untokenizable -q
1 passed, 11 deselected

$ ./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py tests/test_lint_line_length_regression.py -q
20 passed

$ ./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_coverage.py tests/test_aa4_suite_analyser.py -q
92 passed

$ ./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_aa4_suite_lint.py
All checks passed!
```

`grep -c "TokenizeError" tests/test_aa4_suite_lint.py` → `0` (every mention of the non-existent
attribute, including in explanatory prose, was reworded to avoid the literal string — the
acceptance criterion is strict about the string, not just the `except` clause).
`grep -c "tokenize.TokenError" tests/test_aa4_suite_lint.py` → `2`.
`grep -c "_DOCUMENTED_RUFF_SUPPRESSION_COUNTS" tests/test_aa4_suite_lint.py` → `9` (≥ 4 required).
`grep -c "eight pre-existing line-scoped BLE001 suppressions" tests/test_aa4_suite_lint.py` → `0`.

**No file was written inside the repository working tree by this task:**
`git status --porcelain -- 'src/*.py' 'tests/*.py' | grep -c '^??'` → `24` (unchanged Wave 2D
baseline). `git status --porcelain -- 'src/*.py' 'tests/*.py'` shows exactly one modified tracked
path throughout all three tasks: `tests/test_aa4_suite_lint.py`.

**The full pytest suite was not run.** D12-09's five-run budget plus one stated extension is
spent — run 6 of 6 measured **1291 passed / 0 failed / 0 errors in 425.71s** at commit
`ca043e7122` (plan `12-14`). That figure is cited as the standing full-suite evidence per this
plan's own binding constraint; every verification above is a targeted per-file pytest run.

## Self-Check: PASSED

- FOUND: `tests/test_aa4_suite_lint.py`
- FOUND: `.planning/phases/12-lint-enforcement/12-16-SUMMARY.md`
- FOUND: commit `cd28c56afc` (Task 1)
- FOUND: commit `e983dbea4e` (Task 2)
- FOUND: commit `b724414e12` (Task 3)

## Next Phase Readiness

GR-03, GR-04 and GW-02 are closed, confirmed against the live tree rather than assumed. Remaining
open findings from `12-REVIEW-GAPS.md` (GR-05/GW-01, and the written-disposition items GW-03..07,
GI-01..06 not already addressed) are plan `12-17`'s and `12-18`'s scope, not this plan's. The GI-03
note captured in this SUMMARY (module docstring's non-existent "self-scan assertion" corrected by
naming the derived-surface mechanism, not by adding a new assertion) is stated here for `12-18` to
record per the plan's own instruction.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*
