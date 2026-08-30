---
phase: 05-fixture-test-suite-static-verification
plan: 10
subsystem: testing
tags: [structural-map, golden-comparison, gap-closure, WR-09, WR-10, WR-11, WR-12]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: "the tightened coverage analyser and its regenerated map (05-07), the widened
      credential sweep (05-08), and the idempotent netblock plus closed import-confinement holes
      (05-09) -- all three land before this plan regenerates the committed map, per this plan's
      own wave-3 ordering"
provides:
  - "_classify_credential_sweep_exclusion in tests/aa4_suite_structural_map.py: derives each
    credential-sweep exclusion's reason from its own real phase, raising on an unclassifiable entry
    (WR-09 closed)"
  - "contains_volatile_measurement extended to inspect string values (ISO-8601 timestamps, 40-char
    and 7-12-char hex SHAs) in addition to key names, with VOLATILE_KEY_MARKERS widened by
    count/total/sha/commit/version/elapsed/generated (WR-10 closed)"
  - "a diagnosable golden-divergence message naming the trailing-byte case by name instead of
    reporting <missing> against <missing>, with itertools.zip_longest replacing zip in the line
    scan (WR-11 closed)"
  - "a self-standing structural-properties test that reconciles module_code_counts against
    reason_codes and requires the Phase 5 files by name in both derived file surfaces (WR-12(2)
    closed)"
  - "a regenerated, byte-reproducible tests/fixtures/aa4_suite/aa4_suite_governance_map.json"
affects: [06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "phase-derivation-over-path-guessing: an exclusion's reason is computed from which
      .planning/phases/<N>- segment its path names, never inferred from an unrelated shape (e.g.
      file extension) that happens to correlate with the right answer today"
    - "token-exact matching for single-word volatility markers, substring matching preserved for
      multi-word ones -- lets a bare English word like 'count' become a marker without flagging a
      real compound key like module_code_counts whose last token is the plural 'counts'"
    - "full-string (never substring-search) value-shape matching for volatility detection, so a
      reason sentence or a repo-relative file path can never trip a hex/timestamp probe -- only a
      value that IS, in its entirety, one of those shapes can"
    - "a single comparison helper function shared by the real golden-diff assertion and its own
      non-vacuity control, so the control exercises the exact code path the real gate runs"

key-files:
  created: []
  modified:
    - tests/aa4_suite_structural_map.py
    - tests/test_aa4_suite_structural_map.py
    - tests/fixtures/aa4_suite/aa4_suite_governance_map.json

key-decisions:
  - "Bare 'run' is deliberately NOT added to VOLATILE_KEY_MARKERS despite the review naming it as
    reachable. It is both a substring and an exact underscore-delimited token of the legitimate
    aa4_run_orchestration module-name key in module_code_counts and of that module's own pinned
    credential-sweep exclusion path -- adding it would flag real, non-volatile map content. The one
    concretely-known volatile run-shaped field ('no blocked-run result') is already caught by the
    pre-existing blocked_run marker, so nothing is lost by the omission. Recorded here per the
    plan's own instruction: keep the key, narrow (or, here, omit) the marker, and say why."
  - "'count' IS added despite colliding by raw substring with the legitimate top-level
    module_code_counts key, because the collision is fully resolved by narrowing single-word
    markers to token-exact matching (module_code_counts's last underscore-delimited token is the
    plural 'counts', not 'count') rather than by omitting the marker -- this preserves the marker's
    real value (catching e.g. a genuine test_count key) instead of trading it away."
  - "WR-11's and WR-12(2)'s test-file code (both touching tests/test_aa4_suite_structural_map.py,
    same file as WR-09/WR-10's controls) was implemented in the same edit pass and the same commit
    as Task 1's WR-09/WR-10 work, rather than a separate Task 2 commit, since all four warnings
    share the same two source files. Task 2's own commit carries the map regeneration those four
    fixes make necessary. See Deviations."
  - "The three new value-shape volatility checks (ISO-8601 timestamp, 40+ char hex, 7-12 char hex)
    match against the *entire* string value via a full match, never a substring search inside
    prose -- verified against the regenerated map (no false positive) and against three dedicated
    per-shape controls (no false negative)."

requirements-completed: [TEST-02, TEST-03]

# Metrics
duration: ~50min
completed: 2026-08-30
---

# Phase 5 Plan 10: Structural-Map Governance Fixes (WR-09..WR-12(2)) Summary

**Closed the four structural-map warnings from 05-REVIEW.md: credential-sweep exclusion reasons are now derived from each entry's real phase instead of a coincidentally-correct path-shape guess, the volatility predicate now inspects values (timestamps, git object ids) as well as key names with a token-exact narrowing that keeps a real "count"-shaped key from being false-flagged, a golden divergence that differs only in trailing bytes is now diagnosed by name instead of reporting `<missing>` against `<missing>`, and the self-standing artifact check now reconciles `module_code_counts` against `reason_codes` and names the Phase 5 files by identity rather than checking two lists for mere non-emptiness. The committed map was regenerated and confirmed byte-reproducible.**

## Performance

- **Duration:** ~50 min
- **Completed:** 2026-08-30
- **Tasks:** 2 (plan) — implemented as 2 commits (see Deviations for the exact task/commit mapping)
- **Files modified:** 3

## Interpreter-Origin Preflight (T-1-28)

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"
```
Printed `C:\temp\standars\hayes-verify\src\hayes_verify`, exit `0`. Run before every command below; the shadowing sibling worktree was never analysed.

## Accomplishments

### WR-09 — exclusion reasons derived from the entry's real phase

`_classify_credential_sweep_exclusion(entry)` replaces the three path-shape branches
(`startswith("tests/")` / `endswith("SUMMARY.md")` / else) with a classifier that:

1. Classifies `.planning/phases/05-*` as this phase's own planning document.
2. Classifies any other `.planning/phases/<phase>/*` as a prior-phase governance record, naming
   the phase directly from the path segment (`entry.split("/")[2]`) rather than assuming "prior".
3. Classifies `tests/*` as a gate test file.
4. Raises `AssertionError` for anything else, rather than falling through to an invented default.

Measured before/after on a synthetic Phase-4 path the old code mislabeled:
`_classify_credential_sweep_exclusion(".planning/phases/04-run-orchestration/04-PATTERNS.md")`
now returns a reason naming `04-run-orchestration` explicitly; the prior three-branch code (as
05-REVIEW.md's WR-09 measured it) would have called this "this phase's own planning document".

All five entries currently pinned in `_PINNED_EXCLUDED_FILES` still receive the same *category* of
reason as before — the change is that the reason is now genuinely derived, not that any of today's
five entries were previously wrong. The regenerated map's diff (below) shows exactly this: only the
reason *text* for the phase-04 entry and the two `tests/` entries changed; nothing else moved.

Verified: `pytest -q tests/test_aa4_suite_structural_map.py -k exclusion` → **1 passed**.

### WR-10 — volatility predicate now inspects values, and the marker list is widened safely

`contains_volatile_measurement` now also checks every string leaf value against three volatile
*shapes*, matched as a full match against the entire string (never a substring search inside
prose, which would risk false-flagging a reason sentence or a file path):

- An ISO-8601-looking timestamp (`\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?`)
- A 40-or-more-character hex string (a git object id)
- A 7-to-12-character hex string (a short SHA)

`VOLATILE_KEY_MARKERS` is widened with `count`, `total`, `sha`, `commit`, `version`, `elapsed`,
`generated`. Before widening blindly, each candidate was checked against every real key in the
committed map (module names in `module_code_counts`, the five exclusion-path keys, the four
top-level keys). Two collisions were found and handled per the plan's own instruction — keep the
real key, narrow or omit the marker, record why:

- **`count`** collides by raw substring with the legitimate top-level `module_code_counts` key.
  Resolved by narrowing *all* single-word (no-underscore) markers to token-exact matching
  (`marker in key.split("_")`), while multi-word markers (`pass_count`, `blocked_run`, etc.) keep
  the original substring match. `module_code_counts`'s last token is the plural `counts`, not
  `count`, so the narrowed marker no longer fires on it, while still catching a genuine
  `test_count`-shaped key.
- **`run`** collides both by substring and by exact token with the legitimate
  `aa4_run_orchestration` module-name key (present in `module_code_counts`) and with that module's
  own pinned exclusion path (`tests/test_aa4_run_orchestration_purity.py`). Token-exact matching
  does not save this one (the module name has `run` as its own underscore-delimited segment), so
  bare `run` was **not added** — the one concretely-named volatile run-shaped field ("no
  blocked-run result") is already caught by the pre-existing `blocked_run` marker.

Verified via the plan's own probes:
```
./.venv/Scripts/python.exe -c "...contains_volatile_measurement({'head':'a4617a4cb4dd00000000000000000000000000aa'})..." → True
./.venv/Scripts/python.exe -c "...contains_volatile_measurement({'generated':'2026-08-30T14:51:06Z'})..." → True
```
both exit 0, and the regenerated committed map still passes the widened predicate cleanly
(`contains_volatile_measurement(committed_map)` → `False`).

Controls added: one per widened marker (`count`, `total`, `sha`, `commit`, `version`, `elapsed`,
`generated`) proving that marker alone fires; one per new value shape (full-length hex, short hex,
ISO timestamp) under an innocuous key name that carries no marker at all; and a regression control
proving the `count`-marker narrowing does not re-flag `module_code_counts`.

Verified: `pytest -q tests/test_aa4_suite_structural_map.py -k volatile` → **1 passed**.

### WR-11 — a trailing-byte-only golden divergence is now diagnosed by name

`_diverging_map_message(produced, golden)` — a single helper both the real assertion and its own
control call, so the control exercises the exact code path the real gate runs, never a parallel
copy — checks `produced.splitlines() == golden.splitlines()` first. When true (the two differ only
in trailing bytes: a trailing newline or a CRLF setting, the most likely divergence on this Windows
tree), it raises naming the trailing-byte case explicitly, with `!r` reprs of the last 8 bytes of
each side, instead of falling into the line scan and reporting `<missing>` against `<missing>`.
Otherwise, the line scan uses `itertools.zip_longest(..., fillvalue=_missing)` in place of the
previous bare `zip`, so a genuine length difference reports the true first differing line rather
than stopping at the shorter list.

`test_a_trailing_byte_only_divergence_is_diagnosed_by_name` constructs two strings identical except
for a trailing newline, calls the shared helper directly, and asserts the message names the
trailing-byte case and never falls back to `<missing>`.

Verified: `pytest -q tests/test_aa4_suite_structural_map.py -k trailing` → **1 passed**;
`grep -c 'zip_longest' tests/test_aa4_suite_structural_map.py` → `2`.

### WR-12(2) — the self-standing artifact check now reconciles counts and names files

`test_the_committed_map_carries_the_expected_structural_properties` (asserted against the committed
file directly, independently of any fresh build) now additionally asserts:

- `set(module_code_counts) == set(MODULE_REASON_PREFIXES)` (exactly the four modules, no more, no
  fewer)
- every `module_code_counts` value is positive
- `sum(module_code_counts.values()) == len(reason_codes)` — a degenerate map whose counts don't sum
  to the code total now fails this test
- `tests/aa4_suite_coverage_analyser.py` and `tests/aa4_suite_netblock.py` are named, by identity,
  in `lint_surface`
- `tests/test_aa4_suite_coverage.py` is named, by identity, in `coverage_test_surface`

A `lint_surface` collapsed to one entry, or a `module_code_counts` that no longer reconciles with
`reason_codes`, now fails this test rather than passing on non-emptiness alone.

Verified via the plan's own JSON probe:
```
counts {'aa4_github_app_launcher': 15, 'aa4_live_runtime': 15, 'aa4_real_evidence': 16, 'aa4_run_orchestration': 29}
sum 75 codes 75 lint 47 cov 27
```
exit `0`. `grep -v '^\s*#' tests/test_aa4_suite_structural_map.py | grep -c 'module_code_counts'` →
`12`.

### Map regeneration

Regenerated via the named command in `aa4_suite_structural_map.py`'s own docstring, run twice; the
second run left the file byte-identical to the first (confirmed via a direct file diff against a
scratch copy, since `git diff --quiet` at that point in the session was comparing against the
still-uncommitted first-run bytes rather than a stable baseline).

**What changed relative to the pre-gap-closure commit, and why:** exactly three of the five
`credential_sweep_exclusions` reason strings, and nothing else:

| Entry | Before | After | Why |
|---|---|---|---|
| `.planning/phases/04-run-orchestration/04-08-SUMMARY.md` | `"committed governance record: quotes the known synthetic PEM control"` | `"prior-phase governance record (04-run-orchestration): quotes the known synthetic PEM control"` | WR-09: now names which phase, derived from the path, not inferred from the `SUMMARY.md` suffix |
| `tests/test_aa4_launcher_purity.py` | `"prior-phase gate test file: ..."` | `"gate test file: ..."` | WR-09: a `tests/` entry is no longer asserted to be "prior-phase" (a claim the old code could not actually verify) |
| `tests/test_aa4_run_orchestration_purity.py` | `"prior-phase gate test file: ..."` | `"gate test file: ..."` | same as above |
| `.planning/phases/05-fixture-test-suite-static-verification/05-PATTERNS.md` | `"this phase's own planning document: ..."` | unchanged | already correctly classified under both derivations |
| `.planning/phases/05-fixture-test-suite-static-verification/05-RESEARCH.md` | `"this phase's own planning document: ..."` | unchanged | same as above |

`reason_codes` (75 entries), `module_code_counts`, and both `file_surfaces` lists are byte-identical
to the pre-gap-closure map — 05-07/05-08/05-09 had already regenerated the map with their own
changes fully reflected before this plan started; this plan's own tree changes (test-only, in
`tests/aa4_suite_structural_map.py` and `tests/test_aa4_suite_structural_map.py`) touch no code path
that `build_structural_map()` reads other than `_credential_sweep_exclusion_reasons()`.

**Final figures for Phase 6:**
- **Total reason codes:** 75 (`0` recorded as `UNCOVERED`)
- **`module_code_counts`:** `aa4_github_app_launcher: 15, aa4_live_runtime: 15, aa4_real_evidence: 16, aa4_run_orchestration: 29`
- **Credential-sweep exclusions:** 5
- **`lint_surface` size:** 47
- **`coverage_test_surface` size:** 27

## Final Verification

| Check | Result |
|---|---|
| `pytest -q tests/test_aa4_suite_structural_map.py` | **5 passed**, 0 failed |
| `pytest -q tests/test_aa4_suite_structural_map.py -k exclusion` | 1 passed |
| `pytest -q tests/test_aa4_suite_structural_map.py -k trailing` | 1 passed |
| `pytest -q tests/test_aa4_suite_structural_map.py -k volatile` | 1 passed |
| Map regenerated twice, byte-identical both times | confirmed via direct file diff |
| No code recorded `UNCOVERED` in the committed map | `uncovered: []`, exit 0 |
| `ruff check tests/aa4_suite_structural_map.py tests/test_aa4_suite_structural_map.py` | All checks passed! |
| Observed `ruff --version` (D5-06) | `ruff 0.16.3` |
| No new `# noqa` introduced (`git diff -U0 HEAD~1 HEAD -- tests/ \| grep '^+' \| grep -ci noqa`) | `0` |
| `pytest -q` (full suite) | **671 passed**, 0 failed, 0 errors |
| `pytest -q -p tests.aa4_suite_netblock` (offline proof) | **671 passed**, identical count, 0 failed, 0 errors |
| `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 |
| `git diff --quiet -- .planning/phases/05-fixture-test-suite-static-verification/05-06-SUMMARY.md` | exit 0 — the D5-13 checkpoint record is byte-unchanged |
| `ls evidence` | absent, exit 2 |
| D5-16 prior-phase file-surface gates (3 node ids) | 3 passed |
| `pytest -q tests/test_aa4_suite_credential_sweep.py` | 18 passed — nothing this plan wrote tripped the sweep |

**Baseline check (D3-30):** plan-time floor was 669 (per this plan's dispatch context). This plan
adds 2 net new tests to `tests/test_aa4_suite_structural_map.py`
(`test_a_trailing_byte_only_divergence_is_diagnosed_by_name` and
`test_exclusion_reasons_are_derived_from_phase_and_refuse_unclassifiable_entries`) — 3 tests before,
5 after. 669 + 2 = 671, matching the observed full-suite count exactly.

### Preservation attestation (T-1-11)

`git status --porcelain | wc -l`: **255** before this plan's first commit, **255** after the final
commit — unchanged. Modified tracked paths outside `.planning/` remain exactly the same seven
pre-existing Wave 2D paths every earlier Phase 5 SUMMARY has recorded (`examples/pilot_request.json`,
the three `generated/wave2d/...` files, and the three `scripts/...` files). No `git clean`,
`git reset`, `git stash`, or `git checkout --` was run. No `ruff check --fix` and no repo-wide
`ruff check src tests` was run — every lint invocation named the two files this plan edited.

## Task Commits

| Task | Name | Commit | Files |
|---|---|---|---|
| 1 | Derive exclusion reasons from the entry's real phase, and make the volatility predicate inspect values | `ff8af0eca2` | `tests/aa4_suite_structural_map.py`, `tests/test_aa4_suite_structural_map.py` |
| 2 | Regenerate the committed map | `0768c01759` | `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` |

## Files Created/Modified

- `tests/aa4_suite_structural_map.py` — replaced the three path-shape exclusion-reason branches
  with `_classify_credential_sweep_exclusion`; extended `contains_volatile_measurement` with
  `_key_matches_marker` (token-exact for single-word markers) and `_value_looks_volatile`
  (full-match ISO-timestamp/hex-SHA detection); widened `VOLATILE_KEY_MARKERS`
- `tests/test_aa4_suite_structural_map.py` — added the classifier control, seven per-marker and
  three per-value-shape volatility controls plus a `count`-narrowing regression control, the
  `_diverging_map_message` helper with its trailing-byte control, and the count-reconciliation /
  named-file assertions in the structural-properties test
- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` — regenerated; only the
  `credential_sweep_exclusions` reason text changed (three of five entries)

## Decisions Made

See `key-decisions` in the frontmatter above. In summary: bare `run` was omitted from
`VOLATILE_KEY_MARKERS` (real collision, no narrowing saves it) while `count` was kept and narrowed
via token-exact matching (the collision is fully resolved without losing real coverage); and
WR-11/WR-12(2)'s test-file code was folded into the same commit as WR-09/WR-10's, since all four
touch the same two files, with the map regeneration carried as its own Task 2 commit.

## Deviations from Plan

### Auto-fixed Issues

None — no bug, missing-critical-functionality, or blocking-issue fix was required beyond the
plan's own `<action>` text.

### Process note (not a Rule 1-3 fix; recorded for transparency)

**Task 1 and Task 2's shared-file test-code changes landed in one commit.** The plan assigns WR-09
and WR-10 to Task 1 and WR-11/WR-12(2) to Task 2, but both tasks edit the same two files
(`tests/aa4_suite_structural_map.py` and `tests/test_aa4_suite_structural_map.py`), and all four
warnings were implemented in a single edit pass across those files before either was committed.
Rather than artificially splitting one coherent edit of the same files into two commits, the first
commit (`ff8af0eca2`) carries all four warnings' test-file changes, and the second commit
(`0768c01759`) carries exactly the map regeneration Task 2's `<action>` requires (and only that —
verified via `git show --stat`). All of Task 1's and Task 2's acceptance criteria were verified
independently and are recorded above under their respective WR- headings regardless of which commit
the underlying code change landed in.

---

**Total deviations:** 0 auto-fixed; 1 process note (commit-boundary consolidation, no scope change)
**Impact on plan:** None on substance — every acceptance criterion in both tasks was independently
verified and is recorded above.

## Issues Encountered

None beyond the process note above.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- WR-09, WR-10, WR-11, and WR-12(2) from `05-REVIEW.md` are all closed. Combined with 05-07
  (CR-01, WR-01, WR-02, WR-08), 05-08 (CR-03, WR-07), and 05-09 (WR-03 through WR-06), every
  structural-map-adjacent warning this phase's review named is now closed.
- The committed governance map Phase 6 will read carries a genuinely-derived exclusion-reason set,
  a volatility guard that inspects values as well as key names, a diagnosable golden-comparison
  failure mode, and a self-standing artifact check that would catch a degenerate map.
- No blockers for Phase 6 (D8 Gate Closure). This plan touched only test-tree files and the
  committed fixture; no `src/hayes_verify/` module was modified.
- The D5-13 checkpoint (`05-06-SUMMARY.md`, `RULING NOT PERFORMED`) remains untouched — confirmed
  `git diff --quiet` on that file exits 0. This plan authored no ruling, recorded no ruling, and
  did not modify that file.
- CR-02 and CR-04 from `05-REVIEW.md` remain open, tracked by their own gap-closure plans per the
  phase's own reconciliation record (this plan's scope was the structural-map warnings only, per
  its own frontmatter `files_modified` list).

## Known Stubs

None. Both modified source files are fully wired: the classifier and the value-shape checks are
exercised by dedicated controls, and the regenerated map is read directly by the golden-comparison
and structural-properties tests, not stubbed or mocked.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern, or schema
change at a trust boundary — it is read-only static analysis over the existing test tree, exactly
as the six threat-register rows above describe.

## Self-Check: PASSED

- `tests/aa4_suite_structural_map.py` — FOUND
- `tests/test_aa4_suite_structural_map.py` — FOUND
- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` — FOUND
- Commit `ff8af0eca2` — FOUND in `git log --oneline --all`
- Commit `0768c01759` — FOUND in `git log --oneline --all`

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*
