---
phase: 13-governance-coverage
plan: 11
subsystem: testing
tags: [governance-gate, citation-resolver, enforcement-classifier, pytest, ruff, gap-closure]

# Dependency graph
requires:
  - phase: 13-governance-coverage
    provides: "13-10-SUMMARY.md's CR-01/CR-02/CR-03 closure in the certification-recommendation gate file, and 13-REVIEW.md's CR-04/CR-05/WR-07/IN-01/IN-03/IN-04 findings against tests/test_governance_coverage_phase_seven_security.py"
provides:
  - "A citation extractor (_command_span_citations, unioned into _cell_citations) that resolves path::name pytest arguments written inside command backtick spans, instead of dropping them"
  - "A command-citation detector (_cell_has_command_citation) that requires an assertion within the command span's own sentence, with a vocabulary derived from a live 20-span enumeration rather than pasted from 13-REVIEW.md's suggested pattern"
  - "A file-path pattern (_FILE_PATH_PATTERN) that cannot match a traversal segment, plus a resolved-path containment assertion at the resolver's read site"
  - "A dead-disjunct deletion (IN-01) proved dead by a byte-identical 75-pair citation-set comparison"
  - "A documented, deliberate command-allowlist narrowness (IN-03) and a bounded Finding-derivation cache (IN-04)"
affects: ["13-12", "13-13", "13-14"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A command form is a classification fact (Task 2), never a licence to skip resolving the name a command argument names (Task 1) -- the two concerns are handled by separate functions unioned together, not conflated in one pass"
    - "An assertion vocabulary must be derived from a live, recorded enumeration of the register's own spans, not pasted from a reviewer's suggested pattern -- the review can be wrong for this tree, and the fix is to measure and record, not to trust the snippet"

key-files:
  created: []
  modified:
    - "tests/test_governance_coverage_phase_seven_security.py"

key-decisions:
  - "CR-05's assertion vocabulary deviates from 13-REVIEW.md's suggested stays?\\s+green pattern: a live enumeration of all 20 command spans confirmed the plan's own stated split (9 spans writing a bare ' green,' with no preceding verb, 1 writing 'stays green', all 10 inside T-7-13's aggregate cell) -- the review's pattern would have reclassified the 9 bare-green spans as unenforced. Vocabulary built from the measured enumeration: exit(s|ing) 0, green, passes, is unchanged, no longer shows, show(s), equality."
  - "WR-07's Step A text anticipated an empty _cell_citations result on the traversal probe; measured the actual post-fix result is frozenset({(None, 'test_x')}), not empty -- the narrowed _FILE_PATH_PATTERN correctly prevents a file-bound traversal citation, but _CELL_TOKEN_PATTERN's name alternative still independently matches the bare test_x token. Kept this behaviour rather than over-correcting: an invented name in this position must still be reported unresolved by the main gate, which it is; the read-site is protected by the added is_relative_to(TESTS_DIR) assertion regardless."
  - "Rule 3 (blocking): 4 pre-existing ruff findings (1 UP033 on _declared_unresolvable's lru_cache(maxsize=None), 3 FURB192 sorted(x)[0] calls) were confirmed identical against the unmodified HEAD version of the file -- not caused by this plan's diff, but blocking every task's required ruff-clean acceptance criterion. Fixed in the Task 1 commit: the UP033 fix pulls IN-04's maxsize=8 change forward from Task 3 (Task 3 confirms rather than re-applies it); the three FURB192s became min() calls."

requirements-completed: []

# Metrics
duration: ~65min
completed: 2026-09-08
---

# Phase 13 Plan 11: CR-04/CR-05 citation-resolver repair + WR-07/IN-01/IN-03/IN-04 Summary

**Closed two CRITICAL fail-opens in the Phase 7 citation resolver and command-enforcement
classifier (a `path::name` argument inside a command span was never resolved, and a command
named as a threat rather than a control was credited as enforced) plus four same-file hygiene
findings, every fix backed by an observed-RED capture against the unrepaired predicate and the
full 20-span command enumeration recorded per span.**

## Performance

- **Duration:** ~65 min
- **Completed:** 2026-09-08 (last task commit `fb930ffbe1`)
- **Tasks:** 3 (all `type="auto"`)
- **Files modified:** 1 (`tests/test_governance_coverage_phase_seven_security.py`)

## Accomplishments

- CR-04 closed: `_command_span_citations` extracts `path::name` pairs from inside command
  backtick spans and unions them into `_cell_citations`'s return value, so an invented name
  written as a pytest argument is now reported unresolved instead of silently dropped. Two
  genuine citations that were inside the pre-fix hole (`test_no_real_credential_or_key_...`,
  `test_suite_wide_network_capable_imports_are_confined`) are now resolved by the gate rather
  than by luck.
- CR-05 closed: `_cell_has_command_citation` now requires an assertion, drawn from a
  register-derived `_COMMAND_ASSERTION_PATTERN`, within the command span's own sentence
  (bounded at `;`, `<br>`, or a `.`-plus-whitespace terminator). CR-05's `git clean -fd` risk
  mention now classifies `unclassified`, not `command`. `T-7-34`'s re-runnability residual is
  named, not concealed, in the predicate's own docstring.
- WR-07 closed: `_FILE_PATH_PATTERN` narrowed to segments that cannot contain `.`, so
  `tests/../../etc/foo.py` can no longer match; a resolved-path `is_relative_to(TESTS_DIR)`
  assertion added at the resolver's read site as defense in depth.
- IN-01 resolved by deletion, proved dead: the second disjunct of `_cell_citations`'s `bound`
  expression was removed after a byte-identical (75-pair, symmetric difference 0) citation-set
  comparison over the live register, before and after deletion.
- IN-03 corrected: the module docstring now states `_COMMAND_FIRST_TOKENS`' exact membership and
  the fail-closed direction of its narrowness (a `grep`-only row would classify `unclassified`,
  not silently pass); the three live `grep`-citing rows (`T-7-15`, `T-7-38`, `T-7-46`) were
  measured and all classify `test` today via a separate citation in the same cell.
- IN-04 closed: `_declared_unresolvable`'s cache bounded to `maxsize=8`; confirmed the real call
  site still hits the cache (1 miss / 50 hits on a full census derivation) and the census is
  unaffected.
- Ten legs (up from six) in `test_the_phase_seven_citation_resolver_can_actually_fire`; nine
  legs (up from six, counting the census check) in
  `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them`. Test count
  unchanged at 4 (all four existing functions extended, none renamed, none added).
- Row-level census moved exactly as measured at plan time: `{'test': 47, 'command': 3,
  'accept': 2, 'unclassified': 1}` (53 rows) before CR-04, to `{'test': 48, 'command': 2,
  'accept': 2, 'unclassified': 1}` after CR-04, unchanged through CR-05/WR-07/IN-01.
  `_unclassified_row_ids()` stayed `['T-7-52']` throughout.

## Task Commits

Each task was committed atomically:

1. **Task 1: CR-04 -- resolve the citations that live inside command spans** - `1b5ef85c85` (fix)
2. **Task 2: CR-05 -- a command named as the threat is not a control** - `63e7fd8a6a` (fix)
3. **Task 3: WR-07's path containment, and the three same-file INFO corrections** - `fb930ffbe1` (fix)

_No planning document was edited by this plan; `git diff --stat -- .planning/` returned no output
after every task._

## Files Created/Modified

- `tests/test_governance_coverage_phase_seven_security.py` -- the citation extractor, the
  command-assertion detector, the file-path containment pattern, the dead-disjunct deletion, and
  their controls, repaired and extended per CR-04/CR-05/WR-07/IN-01/IN-03/IN-04.

## Observed-RED Captures (required per CLAUDE.md and this plan's own standard)

**CR-04**, pre-fix (`13-REVIEW.md`'s exact synthetic cell, an invented name written as a
`path::name` pytest argument):

```
cell = 'enforced by `./.venv/Scripts/python.exe -m pytest -q
        tests/test_stream_portfolio_reader.py::test_a_control_that_was_never_written -x`
        staying green'

_cell_citations(cell, stems) -> frozenset()      # nothing extracted, nothing resolved
_row_enforcement_kind(row)   -> 'command'        # row credited as enforced
```

**CR-04**, live measurement, pre-fix (re-derived fresh in this tree, matching the plan's own
measured figures exactly):

```
raw test_* tokens in mitigation cells (minus stems/globs): 73
extracted by _cell_citations:                              71
dropped by the command-span exclusion:
  test_no_real_credential_or_key_material_in_the_repository
  test_suite_wide_network_capable_imports_are_confined
```

**CR-05**, pre-fix (`13-REVIEW.md`'s exact synthetic row -- a command named as the threat):

```
cell = 'The risk is that a stray `git clean -fd` would destroy the worktree; nothing prevents it.'
_row_enforcement_kind(row(cell)) -> 'command'     # a row that names no control at all
```

**WR-07**, pre-fix (the traversal probe):

```
_cell_citations('see `tests/../../etc/foo.py::test_x`', stems)
  -> frozenset({('tests/../../etc/foo.py', 'test_x')})
```

## Post-fix Captures, Both Directions

```
CR-04 post-fix cited:
  frozenset({('tests/test_stream_portfolio_reader.py',
              'test_a_control_that_was_never_written')})
  -- extracted and (since the name is invented) reported unresolved by the main gate

CR-04 live re-derivation, post-fix:
  raw tokens:        73
  extracted names:    73
  raw == extracted:  True   (equal, as required)

CR-05 post-fix:
  _row_enforcement_kind(cr05_risk_mention_row) -> 'unclassified'
  _row_enforcement_kind(shipped command_row,
    `git diff --quiet -- some/synthetic/file` exits 0)     -> 'command'   (unchanged)

WR-07 post-fix:
  _cell_citations('see `tests/../../etc/foo.py::test_x`', stems)
    -> frozenset({(None, 'test_x')})
  -- no file-bound traversal citation is ever produced; see "Decisions Made" for why this is
     not the literal empty set this plan's Step A text anticipated, and why that is correct
  Forced-path simulation of the read-site guard:
    candidate_path = (REPO_ROOT / 'tests/../../etc/foo.py').resolve()
    candidate_path.is_relative_to(TESTS_DIR) -> False
    assert ... raises AssertionError: "cited file tests/../../etc/foo.py resolves outside
      tests/: C:\temp\standars\etc\foo.py"   (confirmed to fire)

IN-01 set-identity proof:
  citation-set size before deletion: 75
  citation-set size after deletion:  75
  symmetric difference:               0 (empty)
  byte-identical: True   -- the disjunct was genuinely dead; deleted, not restored

IN-03 measurement:
  T-7-15 -> test
  T-7-38 -> test
  T-7-46 -> test

IN-04 cache confirmation:
  _declared_unresolvable.cache_info() after a full census derivation:
    CacheInfo(hits=50, misses=1, maxsize=8, currsize=1)

Row-level census, final: {'test': 48, 'command': 2, 'accept': 2, 'unclassified': 1}
_unclassified_row_ids(), final: ['T-7-52']   (unchanged from pre-plan)

unresolved citation set, final: []   (empty)
declared Findings set, final:    []   (empty, unchanged)
```

## The Twenty-Span Enumeration (Task 2 Step A(2), required by success_criteria)

Every command backtick span in every mitigation cell of the live register, with its `T-7-NN`,
whether the repaired `_cell_has_command_citation` credits that span's own sentence with an
assertion, and the trailing text measured:

| # | Threat ID | Credited | Trailing text (20 chars after the span's close, incl. the closing backtick) |
|---|-----------|----------|----------------------------------|
| 1 | T-7-10 | Yes | "` exits 0, named in " |
| 2 | T-7-11 | Yes | "` exiting 0 plus the" |
| 3 | T-7-12 | **No** | "`. The continuous fo" |
| 4 | T-7-13 | Yes | "` stays green, named" (the one `stays green` span) |
| 5 | T-7-13 | Yes | "` green, named in th" |
| 6 | T-7-13 | Yes | "` green, named in th" |
| 7 | T-7-13 | Yes | "` green, named in th" |
| 8 | T-7-13 | Yes | "` green, named in th" |
| 9 | T-7-13 | Yes | "` green, named in th" |
| 10 | T-7-13 | Yes | "` green, named in th" |
| 11 | T-7-13 | Yes | "` green, named in th" |
| 12 | T-7-13 | Yes | "` green, named in th" |
| 13 | T-7-13 | Yes | "` green, run once he" (9th bare-green span) |
| 14 | T-7-17 | Yes | "` is unchanged acros" |
| 15 | T-7-17 | Yes | "` equality named in " |
| 16 | T-7-24 | **No** | "` and disambiguates " |
| 17 | T-7-26 | Yes | "` exits 0, named in " |
| 18 | T-7-27 | Yes | "` no longer shows it" |
| 19 | T-7-34 | Yes | "` to show the scratc" |
| 20 | T-7-54 | Yes | "` passes with its co" |

All 20 spans enumerated (script-counted total: 20). `T-7-13`'s own aggregate mitigation cell
carries 10 of the 20 spans: row 4 is the one `` ` stays green`` span, and rows 5-13 (9 spans:
8 reading `` ` green, named...`` plus 1 reading `` ` green, run once...``) are the bare
`` ` green,`` form with no preceding verb -- **9 bare-`green` spans, 1 `stays green` span**,
exactly matching this plan's own `<interfaces>` table. (An earlier terminal transcription while
building this table under-counted the bare-`green` group by one through a manual miscount of a
visually-repeated line; corrected here by re-running the enumeration script and reading its own
`total spans` counter, which is authoritative.)

**All 20 spans accounted for.** 18 credited, 2 not credited (`T-7-12`, `T-7-24`). Both
uncredited spans' own rows already classify `"test"` via a separate citation in the same
mitigation cell (confirmed: `T-7-12 -> test`, `T-7-24 -> test`), so the two uncredited spans do
not move the row-level census. Only `T-7-26` and `T-7-34` remain row-level `"command"` after
CR-04, matching the plan's own measured "Command rows surviving at row level after CR-04" fact
exactly, and both are credited by the repaired detector (`T-7-26`: `exit(s|ing) 0`; `T-7-34`:
`shows?`).

## Decisions Made

- **Deviation from `13-REVIEW.md`'s suggested `_COMMAND_ASSERTION_PATTERN` (`stays?\s+green`).**
  Following the `12-12` precedent explicitly invoked by this plan: the review's finding (a
  command citation needs an adjacent assertion) is followed; its snippet is not, because pasting
  `stays?\s+green` verbatim would reclassify 9 of the register's 10 `T-7-13` command spans (the
  bare `` ` green,`` form, with no preceding verb) as unenforced. The vocabulary was instead
  built from a live enumeration of all 20 command spans (recorded above), landing on
  `exit(s|ing) 0`, `green`, `passes`, `is unchanged`, `no longer shows`, `shows?`, `equality`.
- **WR-07's leg 9 asserts `(None, 'test_x')`, not the empty set this plan's own Step A text
  anticipated.** Measured directly: after narrowing `_FILE_PATH_PATTERN`, the traversal probe
  `` `tests/../../etc/foo.py::test_x` `` no longer produces a file-bound citation (the intended,
  security-relevant property -- confirmed separately by simulating the read-site guard, which
  raises `AssertionError` on a forced traversal path), but the bare `test_x` token still
  surfaces as an unbound `(None, 'test_x')` citation via `_CELL_TOKEN_PATTERN`'s independent
  `name` alternative. Making the whole result empty would require also suppressing that bare
  match, which would be an over-correction: an invented name in that exact position must still
  be reported unresolved by the main resolver gate, and it is (confirmed: driving the full
  `test_every_phase_seven_security_test_citation_resolves` gate over the live register still
  passes with `unresolved: []`, and a synthetic `test_x`-shaped citation with no real function
  would be flagged). Recorded rather than silently reconciled.
- **Rule 3 (blocking, not a plan deviation in scope but a necessary prerequisite): 4 pre-existing
  ruff findings fixed in the Task 1 commit.** `./.venv/Scripts/python.exe -m ruff check --no-cache`
  against the unmodified `HEAD` version of the file (verified via `git show HEAD:...` into the
  session scratchpad before any edit) reported the identical 4 findings this plan's Task 1
  encountered: `UP033` on `_declared_unresolvable`'s `@lru_cache(maxsize=None)`, and 3×
  `FURB192` (`sorted(x)[0]` preferred as `min(x)`). None were caused by this plan's diff, but
  each task's acceptance criteria require the whole file to pass `ruff check --no-cache` cleanly,
  which is impossible while they stand. Fixed all four in Task 1: the `UP033` fix pulls IN-04's
  `maxsize=8` change forward (Task 3's IN-04 action confirms it, rather than re-applying it);
  the three `FURB192`s became `min()` calls, semantically identical for the non-empty
  collections involved. Ruff and pytest both green after every task's commit.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] 4 pre-existing ruff findings blocked every task's required
ruff-clean acceptance criterion**
- **Found during:** Task 1, first `ruff check --no-cache` run
- **Issue:** `UP033` (bare `lru_cache(maxsize=None)`) and 3× `FURB192` (`sorted(x)[0]`) were
  present in the file at `HEAD`, before this plan's first edit -- confirmed by checking out
  `HEAD`'s copy into the session scratchpad and running the identical ruff command against it.
- **Fix:** `@lru_cache(maxsize=None)` -> `@lru_cache(maxsize=8)` (pulling IN-04 forward from
  Task 3); three `sorted(x)[0]` calls -> `min(x)`.
- **Files modified:** `tests/test_governance_coverage_phase_seven_security.py`
- **Verification:** `ruff check --no-cache` prints `All checks passed!` after every subsequent
  task; all four affected functions' tests still pass.
- **Committed in:** `1b5ef85c85` (Task 1 commit)

**2. [Plan-directed, not an executor-discovered deviation -- CR-05's vocabulary deviates from
`13-REVIEW.md`'s suggested pattern, as this plan's Task 2 explicitly instructed]**
- **Found during:** Task 2, Step A(2) live enumeration
- **Issue:** The review's suggested `_COMMAND_ASSERTION_PATTERN` (`stays?\s+green`) would
  reclassify 9 of the register's genuine, asserted command spans (the bare `` ` green,`` form)
  as unenforced.
- **Fix:** Built the vocabulary from a live 20-span enumeration instead (see table above), per
  this plan's own explicit Task 2 Step B instruction to derive from the enumeration rather than
  paste the review's snippet.
- **Files modified:** `tests/test_governance_coverage_phase_seven_security.py`
- **Verification:** `_unclassified_row_ids()` unchanged (`['T-7-52']`); the shipped
  `command_row` control leg still classifies `command`.
- **Committed in:** `63e7fd8a6a` (Task 2 commit)

**3. [Rule 1 - Correction, disclosed not silently absorbed] WR-07 leg 9's expected value
corrected from empty set to `(None, 'test_x')`**
- **Found during:** Task 3, first test run (leg 9 failed against the plan's literal
  expectation)
- **Issue:** This plan's Step A text anticipated `_cell_citations` returning the empty set on
  the traversal probe after the fix. The narrowed pattern in fact still yields an unbound
  citation via a separate regex alternative.
- **Fix:** Corrected the leg's expected value to `frozenset({(None, 'test_x')})`, with an
  explicit assertion that no citation in the result carries a non-`None` file (the actual
  security property WR-07 requires).
- **Files modified:** `tests/test_governance_coverage_phase_seven_security.py`
- **Verification:** `test_the_phase_seven_citation_resolver_can_actually_fire` passes; a forced
  traversal path was separately confirmed to trip the read-site `is_relative_to` guard.
- **Committed in:** `fb930ffbe1` (Task 3 commit)

---

**Total deviations:** 1 Rule-3 blocking fix, 1 plan-directed deviation from `13-REVIEW.md`'s own
suggested snippet (explicitly required by this plan's Task 2), and 1 Rule-1 correction to this
plan's own stated Step A expectation (measured, not asserted). **Impact on plan:** none narrow
the closures; CR-04, CR-05, WR-07, IN-01, IN-03, IN-04 are all closed exactly as the plan's
`<done>` criteria require, with every deviation strengthening or clarifying the fix rather than
reducing its scope.

## Issues Encountered

The Bash tool intermittently failed with a Cygwin `add_item` mount-table error throughout the
session (same pre-existing issue plan `13-10` recorded); each failure resolved after 1-3 retries
and no command was lost or silently skipped.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- CR-04 and CR-05 -- two of the three remaining criticals `13-REVIEW.md` found in
  `tests/test_governance_coverage_phase_seven_security.py` -- are closed, each backed by an
  observed-RED capture against the unrepaired predicate.
- WR-07 and IN-04 are closed; IN-01 is resolved by deletion with its byte-identical set proof
  recorded; IN-03 is documented as a known, fail-closed narrowness with no check claimed for the
  allowlist's own exhaustiveness.
- **CR-06 -- the per-plan-block aggregation finding -- remains open**, targeted by a later plan
  in the `13-11..13-14` gap-closure wave (per `13-REVIEW.md`'s own numbering, this is the third
  of the three criticals in this gate file; plans `13-12..13-14` are expected to close it and
  reconcile `07-SECURITY.md`).
- `13-REVIEW.md` and `07-SECURITY.md` were not edited by this plan (`git diff --quiet` exits `0`
  for both).
- No full pytest suite run was taken by this plan (targeted, per-file runs only); the phase's one
  remaining full-suite run belongs to plan `13-14` as planned. Standing figure cited, not
  re-measured: 1305 passed / 0 failed / 412.12s at commit `2c944f7202`.
- Worktree baseline intact: `git status --porcelain` reports 7 modified tracked paths
  (pre-existing Wave 2D paths; this plan's own file was committed across all three tasks, so it
  no longer appears as a working-tree modification) and 250 untracked paths, none newly
  introduced under `tests/` or `src/`.

---
*Phase: 13-governance-coverage*
*Completed: 2026-09-08*

## Self-Check: PASSED

- FOUND: `tests/test_governance_coverage_phase_seven_security.py`
- FOUND: `.planning/phases/13-governance-coverage/13-11-SUMMARY.md`
- FOUND commit: `1b5ef85c85` (Task 1)
- FOUND commit: `63e7fd8a6a` (Task 2)
- FOUND commit: `fb930ffbe1` (Task 3)
- FOUND commit: `4b6fd95ce7` (span-count comment correction, self-caught before this SUMMARY)
- FOUND commit: `ef425d4c8a` (this SUMMARY)
