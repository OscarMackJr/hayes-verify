---
phase: 05-fixture-test-suite-static-verification
plan: 17
subsystem: testing
tags: [structural-map, golden-comparison, gap-closure, WR-G10, WR-G11]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: "05-16's widened MODULE_ENTRY_POINTS and the settled 75-code, 0-uncovered governance
      map this plan reads and re-verifies rather than regenerates"
provides:
  - "_value_looks_volatile in tests/aa4_suite_structural_map.py now recognises the numeric-offset
    timestamp form (with and without its colon), the space-separated timestamp form, and one
    continuous hex-id range with no upper bound and no 13-39-character hole (WR-G10 closed)"
  - "_first_differing_line_index in tests/test_aa4_suite_structural_map.py: the extracted
    first-differing-line computation with an explicit None default and its own reverse-control,
    ordinary-case, and ragged-length controls (WR-G11 closed)"
  - "_diverging_map_message's sentinel path is now an explicit named branch with an assertion
    naming why it is unreachable, rather than a trailing comma that raised StopIteration"
affects: [06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "value-shape widening measured against the live tree before any closing work, per the
      plan's own <expect_red> discipline -- the committed map's volatility verdict was checked
      and recorded before any control was written, confirming no red set existed"
    - "explicit-default extraction: a next(...) call whose missing default could raise is pulled
      into a named helper with an explicit None default, and the caller's remaining reliance on
      unreachability is stated as a checkable assertion rather than left implicit"

key-files:
  created: []
  modified:
    - tests/aa4_suite_structural_map.py
    - tests/test_aa4_suite_structural_map.py

key-decisions:
  - "The integer/float question (WR-G10) is decided by documentation, not by extending
    contains_volatile_measurement with a numeric shape check: only string values are inspected,
    stated explicitly in both the value-pattern comment block and _value_looks_volatile's
    docstring. No numeric volatile field has ever been observed in the committed map's history;
    every legitimate numeric field (module_code_counts's per-module integers) is derived content,
    not a measurement landmine, so widening to a numeric epoch-range check was judged to add risk
    without a corresponding observed gap."
  - "No false-positive allowlist was needed. The reverse negative-control (a test node id, a
    governed-stop reason-code name, a repo-relative POSIX path, and a credential-sweep reason
    sentence) all pass clean under the widened predicate, so <expect_red> item 2's pinned
    allowlist mechanism was not exercised."
  - "The committed governance map was NOT regenerated. The widened value-shape patterns are used
    only by contains_volatile_measurement, a test-time gate function that build_structural_map()
    never calls -- the generator's actual output-producing code path is unchanged, so
    regenerating would have produced a byte-identical file for no reason. Confirmed:
    test_structural_map_matches_the_golden_byte_for_byte remained green throughout without any
    regeneration step."

requirements-completed: [TEST-02, TEST-03]

# Metrics
duration: ~40min
completed: 2026-08-30
---

# Phase 5 Plan 17: Structural-Map Volatility and Diagnostic Gap Closure (WR-G10, WR-G11) Summary

**Widened the structural map's volatile-value predicate to the numeric-offset and space-separated timestamp forms and one continuous hex-id range this repository's fixtures actually use, decided and documented the integer/float boundary explicitly, and replaced the golden-diff diagnostic's trailing-comma `next()` call — which could raise `StopIteration` while constructing its own failure message — with a named helper carrying an explicit default and a checked unreachability assertion.**

## Performance

- **Duration:** ~40 min
- **Completed:** 2026-08-30
- **Tasks:** 2 (as planned), 2 commits
- **Files modified:** 2

## Interpreter-Origin Preflight (T-1-28)

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"
```
Printed `C:\temp\standars\hayes-verify\src\hayes_verify`, exit `0`. Re-run before each gate; the shadowing sibling worktree was never analysed.

## Accomplishments

### WR-G10 — the volatile-value predicate now sees the forms this repository writes

**Six-form measurement, before the widening (as stated in the plan, reproduced against the live tree):**

```
'2026-08-30T14:51:06Z'        -> True    <- the form the single prior control used
'2026-08-29T00:00:00+00:00'   -> False   <- the form this repo's own fixtures and provenance use
'2026-08-30 14:51:06Z'        -> False   <- space separator
'a4617a4cb4dd0000'  (16 hex)  -> False   <- the hole between the two hex ranges
'defaced'                     -> True    <- false positive: an ordinary word of hex letters
{'stamp': 1756500000}         -> False   <- integer epoch under an innocuous key
```

**After the widening**, measured directly against `_value_looks_volatile`:

```
'2026-08-30T14:51:06Z'        -> True
'2026-08-29T00:00:00+00:00'   -> True
'2026-08-29T00:00:00+0000'    -> True   (offset without its colon)
'2026-08-30 14:51:06Z'        -> True   (space separator)
'a4617a4cb4dd0000'  (16 hex)  -> True   (former hole, now covered)
'a4617a4cb4dd0000a4617a4cb4dd0000a4617a4c' (41 hex) -> True
{'stamp': 1756500000}         -> False  (unchanged — see integer/float decision below)
```

Implementation:

- `_ISO_TIMESTAMP_VALUE_PATTERN` widened to `\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?` — either date/time separator, either zone designator (Z or a numeric offset with or without its colon). `fullmatch` semantics kept throughout, so a reason sentence or a repo-relative path can never trip it.
- `_FULL_HEX_SHA_VALUE_PATTERN` and `_SHORT_HEX_SHA_VALUE_PATTERN` collapsed into one `_HEX_ID_VALUE_PATTERN = re.compile(r"[0-9a-fA-F]{7,}")` — one continuous range starting at the short lower bound with no upper bound, so the 13–39-character hole is gone.
- **Integer/float decision, made explicit (not silent):** only string values are inspected. Documented in both the module's value-pattern comment block and `_value_looks_volatile`'s docstring, with the rationale: no numeric volatile field has ever appeared in this map's history, and the map's only legitimate numeric content (`module_code_counts`'s per-module integers) is derived, not a landmine — widening risked flagging it for no observed gain. `contains_volatile_measurement({'stamp': 1756500000})` remains `False`, unchanged, and this is stated as an accepted bound rather than an oversight.

**Red-set measurement, taken before any closing work** (per `<expect_red>`):

```
./.venv/Scripts/python.exe -c "...print('volatile:', M.contains_volatile_measurement(d))"
volatile: False
```

The committed map does **not** trip the widened predicate. No content was removed and no allowlist was created — `<expect_red>` item 1 (remove volatile content) and item 2 (pinned allowlist) were both unnecessary. **No false-positive allowlist was needed**, stated explicitly per the plan's own instruction; the `defaced`-class false positive from the pre-widening measurement is unaffected by this widening (it was already `True` before and remains `True` — accepted per the plan's own T-5-208 threat-register row, disposition `accept`, bounded by the negative controls below).

**Negative-half reverse-control** — the four classes of value the map legitimately contains are asserted not to be flagged:

```
ok=['tests/test_aa4_suite_governed_stops.py::test_result_state_guard_refuses_a_non_result_state_value',
    'ORCH_AUTHORIZATION_NOT_ACTIVE', 'src/hayes_verify/aa4_real_evidence.py',
    'a carrier of the detector own synthetic control']
bad = [] -- exit 0
```

Controls added to `test_the_map_contains_no_volatile_measurement`: one for the offset form with a colon, one without a colon, one for the space-separated form, one for a 16-character hex id (the former hole), and four negative controls (test node id, reason-code name, repo-relative path, reason sentence) proving the widened predicate does not flag the map's own legitimate content.

Verified: `pytest -q tests/test_aa4_suite_structural_map.py -k volatile` continues to pass as part of the file's full run (8 passed total; the volatile test itself is not independently keyword-isolated by name in this file's naming scheme beyond the existing `-k volatile` selector already used in 05-10).

### WR-G11 — the golden-diff diagnostic's sentinel path is now explicit and controlled

`_first_differing_line_index(produced_lines, golden_lines) -> int | None` extracted from
`_diverging_map_message`, with an explicit `None` default on `next(...)` replacing the trailing-comma
form that raised `StopIteration` on an empty iterator. `_diverging_map_message` now calls the helper
and guards the result with `assert first_diff is not None, "unreachable: the line lists were
already known to differ ..."` — a checkable claim rather than an accident of the caller.

**Reverse-control**, run directly against the extracted helper:

```
./.venv/Scripts/python.exe -c "...r=T._first_differing_line_index(['a','b'],['a','b']); print('result',r)..."
result None
exit 0
```

Against the pre-fix inline `next(...)` this same call raised `StopIteration` — the extracted helper's
`None` default is the fix.

**Ordinary and ragged-length behaviour pinned:**

```
_first_differing_line_index(['a','b','c'], ['a','x','c']) == 1
_first_differing_line_index(['a'], ['a','b']) == 1
```
both exit 0.

**Both branches of the diagnostic exercised by named tests:**
- `test_a_trailing_byte_only_divergence_is_diagnosed_by_name` (pre-existing, from 05-10) — trailing-bytes branch.
- `test_a_diverging_line_divergence_names_the_line_and_shows_both_sides` (new) — differing-line branch, asserting the message names the line number and shows both sides.
- `test_first_differing_line_index_returns_none_for_identical_lists` and `test_first_differing_line_index_pins_ordinary_and_ragged_length_behaviour` (new) — the helper's own behaviour.

`pytest -q tests/test_aa4_suite_structural_map.py -k "diverging or first_differing"` → **3 passed**, 0 failed (meets the plan's at-least-3 floor).

## Final Verification

| Check | Result |
|---|---|
| `pytest -q tests/test_aa4_suite_structural_map.py` | **8 passed**, 0 failed |
| `pytest -q tests/test_aa4_suite_structural_map.py -k "diverging or first_differing"` | 3 passed |
| Six-form volatility reverse-control | exit 0 |
| Four-class negative control | exit 0 |
| `_first_differing_line_index` identical-inputs control | exit 0 |
| `test_structural_map_matches_the_golden_byte_for_byte` | green, no regeneration performed |
| `grep -v '^\s*#' tests/aa4_suite_structural_map.py \| grep -c '_SHORT_HEX_SHA_VALUE_PATTERN'` | `0` (hex hole gone) |
| `grep -c -i -E 'epoch\|only string values' tests/aa4_suite_structural_map.py` | `3` |
| `grep -v '^\s*#' tests/aa4_suite_structural_map.py \| grep -c 'assert len('` | `0` — no allowlist needed, stated explicitly |
| `grep -v '^\s*#' ... \| grep -c '_first_differing_line_index'` | `8` |
| `grep -c -i 'unreachable' tests/test_aa4_suite_structural_map.py` | `2` |
| `grep -v '^\s*#' ... \| grep -c -E 'xfail\|skipif\|pytest\.skip'` | `0` |
| `ruff check tests/aa4_suite_structural_map.py tests/test_aa4_suite_structural_map.py` | All checks passed! |
| Observed `ruff --version` (D5-06) | `ruff 0.16.3` |
| `pytest -q` (full suite) | **711 passed**, 0 failed — arithmetic: 708 baseline + 3 new test functions (`test_first_differing_line_index_returns_none_for_identical_lists`, `test_first_differing_line_index_pins_ordinary_and_ragged_length_behaviour`, `test_a_diverging_line_divergence_names_the_line_and_shows_both_sides`) = 711 |
| `pytest -q -p tests.aa4_suite_netblock` | **711 passed**, identical count |
| `pytest -q tests/test_aa4_live_runtime_purity.py tests/test_aa4_real_evidence_purity.py tests/test_aa4_run_orchestration_purity.py` | 32 passed, 0 failed |
| `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 |
| `ls evidence` | absent, exit 2 |

**Baseline check (D3-30):** measured pre-execution floor was 708 passed (matching the plan's stated
measured baseline exactly). This plan's own additions are 3 new test functions, all in
`tests/test_aa4_suite_structural_map.py`; no test was removed or renamed. 708 + 3 = 711, matching the
observed full-suite count exactly. **This plan does not end red.**

### Preservation attestation (T-1-11)

`git status --porcelain | wc -l`: **255** before this plan's first commit, **255** after the final
commit — unchanged. No `git clean`, `git reset`, `git stash`, or `git checkout --` was run. No
`ruff check --fix` and no repo-wide `ruff check src tests` was run — every lint invocation named
exactly the two files this plan edited.

## Task Commits

| Task | Name | Commit | Files |
|---|---|---|---|
| 1 | Widen the volatile-value predicate to the forms this repository writes, and give each one a control | `69ac8fb5ef` | `tests/aa4_suite_structural_map.py`, `tests/test_aa4_suite_structural_map.py` |
| 2 | Make the golden-diff diagnostic's sentinel path explicit and controlled | `3fcf453883` | `tests/test_aa4_suite_structural_map.py` |

## Files Created/Modified

- `tests/aa4_suite_structural_map.py` — `_ISO_TIMESTAMP_VALUE_PATTERN` widened to admit either
  separator and either zone designator; `_FULL_HEX_SHA_VALUE_PATTERN`/`_SHORT_HEX_SHA_VALUE_PATTERN`
  collapsed into one `_HEX_ID_VALUE_PATTERN` with no upper bound; the integer/float bound documented
  explicitly in the value-pattern comment block and `_value_looks_volatile`'s own docstring.
- `tests/test_aa4_suite_structural_map.py` — added four value-shape controls (offset with/without
  colon, space-separated, 16-char hex) and four negative controls to
  `test_the_map_contains_no_volatile_measurement`; extracted `_first_differing_line_index` with an
  explicit `None` default and an unreachability assertion in `_diverging_map_message`; added three
  new test functions covering the helper's `None`/ordinary/ragged-length behaviour and the
  differing-line branch of the diagnostic.

## Decisions Made

See `key-decisions` in the frontmatter above. In summary: the integer/float question is closed by
documentation (string-only inspection, explicit rationale) rather than a numeric shape check; no
false-positive allowlist was needed since the widened predicate's negative controls all pass clean;
and the committed governance map was not regenerated because the widened value-shape patterns are
consumed only by the test-time volatility gate, never by `build_structural_map()`'s own
output-producing path.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `ruff` I001 import-block formatting after inserting a module-level sentinel**
- **Found during:** Task 2
- **Issue:** Inserting `_MISSING_LINE = object()` with two blank lines after the import block (matching a generic PEP 8 top-level-statement convention) tripped `ruff`'s I001 import-sorting check, which expects exactly one blank line after the import block in this codebase's established layout (matching `aa4_suite_structural_map.py`'s own convention, one blank line between its import block and `REPO_ROOT = ...`).
- **Fix:** Reduced to a single blank line between the import block and `_MISSING_LINE = object()`.
- **Files modified:** `tests/test_aa4_suite_structural_map.py`
- **Commit:** `3fcf453883`

No other deviations. Both tasks were executed as the plan specified; the committed map required no
regeneration, and no architectural change or checkpoint was needed.

## Issues Encountered

None beyond the ruff formatting fix documented above.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- WR-G10 and WR-G11 from `05-REVIEW-GAP.md` are both closed. Combined with the prior gap-closure
  plans in this wave, the structural map's volatile-value predicate and its own golden-failure
  diagnostic are both now robust against the forms and failure modes the gap review measured.
- **Final state of `tests/fixtures/aa4_suite/aa4_suite_governance_map.json`: unchanged from 05-16.**
  Still 75 codes, 0 uncovered. This plan did not touch the committed map file — the widened
  predicate and the extracted diagnostic helper are both test-time gate code, not generator code,
  and the red-set measurement confirmed the committed content does not trip the widened predicate.
- No blockers for Phase 6 (D8 Gate Closure). This plan touched only test-tree files; no
  `src/hayes_verify/` module was modified.
- This plan is the final plan of Phase 5 per its `wave: 4` / final-plan framing in the dispatch
  context. Remaining open items tracked in `05-REVIEW-GAP.md` that this plan's `files_modified`
  scope does not cover (CR-G01, CR-G02, CR-G03, and the remaining warnings not assigned to this
  wave) are out of this plan's scope and are not claimed as closed here.

## Known Stubs

None. Both modified files are fully wired: every widened pattern and every extracted helper is
exercised by a dedicated control, and the committed map is read directly by the existing
golden-comparison and structural-properties tests.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern, or schema
change at a trust boundary — it is read-only static analysis over the existing test tree, exactly
as the plan's own threat-register rows (T-5-200 through T-5-209) describe.

## Self-Check: PASSED

- `tests/aa4_suite_structural_map.py` — FOUND
- `tests/test_aa4_suite_structural_map.py` — FOUND
- Commit `69ac8fb5ef` — FOUND in `git log --oneline --all`
- Commit `3fcf453883` — FOUND in `git log --oneline --all`

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*
