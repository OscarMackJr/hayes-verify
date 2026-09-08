---
phase: 13-governance-coverage
plan: 13
subsystem: testing
tags: [governance-gate, enforcement-classifier, citation-resolver, gap-closure, pytest, ruff]

# Dependency graph
requires:
  - phase: 13-governance-coverage
    provides: "13-12-SUMMARY.md's CR-06/WR-03/WR-08 closure in tests/test_governance_coverage_phase_seven_security.py; 13-REVIEW.md's WR-01/WR-02/WR-04/WR-06/WR-09 findings against the same file's citation resolver and enforcement-kind classifier"
provides:
  - "_declared_threats_total: parses 07-SECURITY.md's own frontmatter threats_total, a source independent of _plan_blocks, giving the census's non-vacuity leg a falsifiable oracle"
  - "_EXPECTED_PER_PLAN_CENSUS: the exact measured per-kind split ({test:69, command:12, accept:6, unclassified:4}), pinned by == so the census cannot drift silently"
  - "_block_enforcement_kind: a declared-unresolvable-only citation now classifies unclassified, not test (WR-04)"
  - "_finding_subsections: returns () for an existing-but-empty ## Findings section instead of asserting non-empty (WR-09)"
  - "_register_rows: asserts every row carries the header's own cell count before returning, naming the offending row (WR-06)"
affects: ["13-14"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A non-vacuity assertion comparing two quantities derived by re-invoking the same function under test is tautological regardless of granularity -- WR-02's original row-level defect and the post-13-12 block-level 'fix' were the same shape; the cure is an oracle sourced from outside the function under test (the register's own frontmatter), not a second call to it"
    - "A declared gap suppresses a resolution failure, not an enforcement verdict -- the same distinction CLAUDE.md draws between recording a gap and closing it"
    - "Distinguish 'the section is missing' (loud, a renamed/deleted heading) from 'the section is empty' (fine, the desirable end state) at the derivation site, not by relaxing the assertion that catches the former"

key-files:
  created: []
  modified:
    - "tests/test_governance_coverage_phase_seven_security.py"
    - ".planning/STATE.md"

key-decisions:
  - "WR-04's fix keys strictly on non-existence in `collected`, never on presence in `declared` alone -- verified by a leg proving the same citation, when it genuinely resolves, still classifies test even though it is also present in a (contrived) declared set."
  - "WR-06's ragged-row test builds its own synthetic register using `T-7-\\d+`-shaped IDs, because `_REGISTER_ROW_PATTERN` requires that literal prefix to recognise a line as a register row at all -- a `T-99-NN` id (used elsewhere in this file's row-enforcement-kind synthetics, which bypass `_register_rows` entirely) would have made the synthetic document invisible to the function under test, silently passing a vacuous derivation instead of exercising the guard."
  - "The Step A tautology demonstration for WR-02 reproduces the *post-13-12* comparison (`sum(census.values()) == block_count`, both derived via `_plan_blocks`), not the pre-13-12 row-count comparison `13-REVIEW.md` originally measured -- the ground moved under this finding exactly as this plan's own predecessor-state note warned, and the demonstration was re-targeted at the code as it actually stands rather than at 13-REVIEW.md's now-superseded reproduction."

requirements-completed: []

# Metrics
duration: ~55min
completed: 2026-09-08
---

# Phase 13 Plan 13: WR-01/WR-02/WR-04/WR-06/WR-09 closure Summary

**Closed five of `13-REVIEW.md`'s remaining WARNING findings in
`tests/test_governance_coverage_phase_seven_security.py`: a declared-unresolvable citation no
longer manufactures a `"test"` verdict (WR-04), an empty `## Findings` section is now a valid
green state instead of erroring the whole gate (WR-09), a ragged register row now fails loudly
naming itself (WR-06), and the census's non-vacuity leg -- demonstrated tautological even in its
post-13-12 form -- is now pinned to `07-SECURITY.md`'s own frontmatter `threats_total` by two
falsifiable assertions plus an exact per-kind pin (WR-01/WR-02). No planning document other than
`.planning/STATE.md` was touched; `13-REVIEW.md` and `07-SECURITY.md` are both byte-unchanged.**

## Performance

- **Duration:** ~55 min
- **Completed:** 2026-09-08 (last task commit `62214531b2`)
- **Tasks:** 3 (all `type="auto"`)
- **Files modified:** 1 code file (`tests/test_governance_coverage_phase_seven_security.py`)

## Predecessor-state correction (WR-01/WR-02, as this plan's own context warned)

`13-REVIEW.md` wrote WR-01 and WR-02 against the *pre-13-12*, row-level census code (`table rows:
53`, `sum(census.values()) == real_row_count`). Plan `13-12` rewired the census to per-plan-block
granularity (denominator 91) and, as a disclosed Rule-1 fix, already replaced the stale
row-count-based non-vacuity leg with a block-count-based one: `sum(census.values()) ==
block_count`, where `block_count` was computed by summing `len(_plan_blocks(...))` over every row
independently. That comparison is **still tautological** -- both sides invoke `_plan_blocks` on
the same mitigation cells, so it cannot detect that `_plan_blocks` itself is splitting incorrectly.
This plan's Task 3 Step A demonstrates that directly (below) before replacing it, rather than
assuming WR-02's original row-level reproduction still applied verbatim.

## Task Commits

Each task was committed atomically:

1. **Task 1: WR-04 and WR-09** - `3122f760aa` (fix)
2. **Task 2: WR-06** - `3b1ffede97` (fix)
3. **Task 3: WR-01 and WR-02** - `62214531b2` (fix)

## Observed-RED Captures (required per CLAUDE.md and this plan's own standard)

### WR-04, pre-fix (Step A(1))

```
WR-04 declared set: frozenset({'test_wr04_synthetic_never_shipped'})
WR-04 pre-fix kind for declared-only citation: test
```

A citation existing only as a declared-unresolvable Finding was credited `"test"` -- the escape
hatch `CLAUDE.md` names first.

### WR-04, post-fix

```
WR-04 post-fix kind for declared-only citation: unclassified
WR-04 post-fix kind for the same name genuinely resolving: test
```

The fix keys on non-existence in `collected`, not on presence in `declared`: the identical name,
supplied via a `declared` set that also happens to contain it, still classifies `"test"` once it
genuinely resolves.

### WR-09, pre-fix (Step A(2))

```
WR-09 pre-fix AssertionError: no `### Finding N` subsections found -- vacuous derivation
```

An existing-but-empty `## Findings` section raised, exactly as `13-REVIEW.md` measured -- the
message names vacuity while the actual condition is "the register has nothing to declare".

### WR-09, post-fix (both directions)

```
WR-09 post-fix: empty-Findings declared set: frozenset() raised: False
WR-09 post-fix: missing-heading AssertionError: heading '## Findings' not found -- vacuous derivation
```

The empty-but-present case now returns the empty frozenset cleanly; a genuinely missing heading
still raises, at `_section_text`, before `_finding_subsections` is ever reached.

### Live register unaffected (all four printed, per acceptance criteria)

```
live _declared_unresolvable: []
live _unclassified_row_ids: ['T-7-21', 'T-7-52']
live _findings_declared_unclassifiable_row_ids: ['T-7-21', 'T-7-52']
equal: True
```

Unchanged from plan `13-12`'s close -- neither WR-04 nor WR-09's fix moves anything against the
real, unmodified `07-SECURITY.md` (its `declared` set is empty, so WR-04's split branch is never
taken live; its `## Findings` section is non-empty, so WR-09's relaxation is never exercised
live).

### WR-06, live distribution (Step A)

```
header cell count: 7
row count: 53
cell-count distribution: Counter({7: 53})
```

Recorded before the guard was added -- the guard is a demonstrated no-op against today's tree.

### WR-06, the guard discriminating in three directions (Step C, `-k ragged_register_row`)

```
1 passed, 4 deselected in 0.04s
```

A synthetic uniform-width register parses cleanly; a synthetic row with one extra unescaped
pipe raises `AssertionError` naming `T-7-902`; a synthetic row with one cell too few raises
naming `T-7-903`. All three built in the test's own body, never reading the real document.

### WR-02, the tautology demonstrated (Task 3 Step A), against the *post-13-12* comparison

```
real: sum(census.values())= 91 block_count= 91 equal= True

buggy (mis-split, 1 block/row instead of 91) census: {'test': 47, 'command': 2, 'accept': 2, 'unclassified': 2}
buggy: sum(census.values())= 53 block_count= 53 equal= True
```

A deliberately mis-split splitter (`_plan_blocks_buggy`, always returning exactly one block per
row -- CR-06's own pre-fix collapse) still satisfies `sum(census.values()) == block_count`,
because `block_count` was computed by re-invoking the same buggy splitter rather than an
independent oracle. This is WR-02's defect, reproduced at the granularity plan `13-12` actually
shipped, and it is what Task 3 replaces.

### WR-01/WR-02, the falsifiability demonstration (Task 3, throwaway snippet, no artefact left behind)

```
census: {'test': 69, 'command': 12, 'accept': 6, 'unclassified': 4}
sum(census.values()): 91
_declared_threats_total: 91
equal: True

perturbed census: {'test': 68, 'command': 12, 'accept': 6, 'unclassified': 5}
perturbed == _EXPECTED_PER_PLAN_CENSUS: False
perturbed-census comparison FAILED as expected: census {'test': 68, 'command': 12, 'accept': 6, 'unclassified': 5} no longer matches the measured per-plan split {'test': 69, 'command': 12, 'accept': 6, 'unclassified': 4}
```

`_declared_threats_total`, parsed from `07-SECURITY.md`'s own frontmatter, equals the census's
own sum -- printed and recorded separately, per the acceptance criteria. A one-block perturbation
of a copy of the real census fails the new `_EXPECTED_PER_PLAN_CENSUS` equality, proving the pin
can fail. No test file or register edit was made to produce this -- the demonstration ran against
in-memory copies only, via `./.venv/Scripts/python.exe -c`.

## `_EXPECTED_PER_PLAN_CENSUS`: derived value and agreement with plan `13-12`

Derived fresh in this session by running `_enforcement_kind_census()` directly, before writing
the constant:

```
{'test': 69, 'command': 12, 'accept': 6, 'unclassified': 4}
```

**This agrees exactly with plan `13-12`'s own recorded census** (`13-12-SUMMARY.md`'s Task 2
capture: `census {'test': 69, 'command': 12, 'accept': 6, 'unclassified': 4}`). No register row,
no cited test, and no `07-SECURITY.md` frontmatter field moved between plan `13-12`'s close and
this plan's measurement.

## Post-Task-3 Captures, Full `<verification>` Command

```
$ ./.venv/Scripts/python.exe -m pytest tests/test_governance_coverage_phase_seven_security.py -q
.....
5 passed in 0.42s

$ ./.venv/Scripts/python.exe -m pytest tests/test_governance_coverage_certification_recommendation.py -q
.........
9 passed in 0.06s

$ ./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q
........
8 passed in 0.90s
```

Combined (as Task 3's own `<verify>` command): `22 passed`, zero failures, zero errors -- matching
the plan's own per-file breakdown (5 / 9 / 8) exactly.

```
$ ./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_governance_coverage_phase_seven_security.py
All checks passed!
```

```
$ ./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import inspect,test_governance_coverage_phase_seven_security as g;print('_real_header_cells' in inspect.getsource(g._register_rows))"
False
```

`_register_rows` derives its width from `_header_cells(document_text)` directly -- its own
docstring was reworded specifically to avoid the literal name `_real_header_cells` after the
first draft's prose reference tripped this exact check (self-caught before commit; see
Deviations).

## Worktree Baseline and Planning-Document Isolation

```
$ git diff --quiet -- .planning/phases/13-governance-coverage/13-REVIEW.md && echo unchanged
13-REVIEW.md unchanged
$ git diff --quiet -- .planning/phases/07-stream-evidence-readers/07-SECURITY.md && echo unchanged
07-SECURITY.md unchanged
$ git diff --quiet -- .planning/REQUIREMENTS.md && echo unchanged
REQUIREMENTS.md unchanged
```

`.planning/ROADMAP.md` line-ending profile re-verified unchanged (this plan made no edit to it):
446 CRLF / 3 bare LF / 2 bare CR, exactly the required baseline.

`git status --porcelain | grep -c '^ M'` reports `8` at the moment of this measurement (7
pre-existing Wave 2D paths plus `.planning/STATE.md`, updated as this plan's own book-keeping,
not a target file) -- `tests/test_governance_coverage_phase_seven_security.py` is already clean
in `git status` because each task was committed atomically per this executor's own mandated
protocol, the same reconciliation `13-12-SUMMARY.md` recorded for the identical reason.
`git status --porcelain | grep -c '^??'` reports `250`, unchanged. Worktree baseline intact.

`requirements.mark-complete` was **not** called, per this plan's own binding constraint, despite
the plan's own frontmatter naming `GOV-01` -- whether GOV-01 is genuinely discharged remains the
open question `.planning/STATE.md` already records, unresolved by this plan and not asserted
resolved here.

## Decisions Made

- **WR-04's fix keys strictly on non-existence in `collected`, never on membership in `declared`
  alone.** Verified directly: the identical citation, supplied through a `declared` set that also
  happens to contain it, still classifies `"test"` once `collected` also contains it (leg 12) --
  the split is not "declared implies unclassified", it is "not-collected-and-declared implies
  unclassified".
- **WR-06's synthetic register uses `T-7-\d+`-shaped threat IDs** (`T-7-901`..`T-7-903`), not the
  `T-99-NN` IDs this file's existing row-enforcement-kind synthetics use elsewhere. Those existing
  synthetics are handed directly to `_row_enforcement_kind`/`_block_enforcement_kind`, bypassing
  `_register_rows` entirely, so their ID shape is irrelevant to them. `_register_rows` itself
  filters lines through `_REGISTER_ROW_PATTERN`, which requires the literal `T-7-` prefix -- a
  `T-99-NN` synthetic document would have produced zero matched lines and raised the *other*
  assertion (`"register-row derivation found nothing -- vacuous derivation"`), silently failing
  to exercise the ragged-row guard at all. Caught before commit by first-run failure, not assumed.
- **The WR-02 Step A tautology demonstration targets the *post-13-12* comparison, not
  `13-REVIEW.md`'s original pre-13-12 row-count reproduction.** As this plan's own predecessor-
  state note anticipated, plan `13-12` had already replaced the stale `sum(census.values()) ==
  real_row_count` leg with `sum(census.values()) == block_count` (a disclosed Rule-1 fix in
  `13-12-SUMMARY.md`), and that replacement is *itself* the same tautology shape one level down --
  both quantities derived via `_plan_blocks`. The demonstration was re-derived fresh against the
  code as it actually stands, not copied from the review's now-superseded reproduction.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_register_rows`'s WR-06 docstring initially cited the literal name
`_real_header_cells`, tripping the same acceptance criterion it was written to satisfy**
- **Found during:** Task 2, immediately after adding the ragged-row guard, running the plan's own
  `inspect.getsource(...)`-based acceptance check
- **Issue:** The first draft of `_register_rows`'s docstring explained the WR-06 guard's
  ordering constraint by naming `_real_header_cells()` in prose ("never `_real_header_cells()` --
  that would reintroduce the ambient-dependency shape WR-08 was fixed for"). `inspect.getsource`
  returns the full function source including its docstring, so the literal name's presence in
  prose made the acceptance criterion's `'_real_header_cells' in inspect.getsource(...)` check
  return `True` even though the *code* never calls it -- the same class of defect this plan's own
  standard (a mitigation must name what enforces it) exists to catch, self-inflicted in a comment.
- **Fix:** Reworded the docstring to describe the same constraint without the literal symbol name
  ("the module-level header parser" / "the cached real-document accessor"), preserving the
  explanation's content while making the acceptance check pass on the code's actual behaviour.
- **Files modified:** `tests/test_governance_coverage_phase_seven_security.py`
- **Verification:** `inspect.getsource(g._register_rows)` containing `'_real_header_cells'` now
  prints `False`; all five tests still pass; ruff still clean.
- **Committed in:** `3b1ffede97` (Task 2 commit)

**2. [Rule 1 - Bug] WR-06's synthetic register initially used `T-99-NN` threat IDs, invisible to
`_register_rows`'s own row-matching pattern**
- **Found during:** Task 2, first run of `test_a_ragged_register_row_is_a_loud_failure`
- **Issue:** `_REGISTER_ROW_PATTERN` requires a matched line to open `| T-7-\d+ |` literally.
  The synthetic document's first draft used `T-99-01`/`T-99-02`/`T-99-03`, borrowed by habit from
  this file's existing `_row_enforcement_kind` synthetics (which never go through
  `_register_rows`). Against `_register_rows`, those lines matched zero rows, so the clean-parse
  leg raised the wrong assertion (`"register-row derivation found nothing"`) instead of exercising
  the width guard at all.
- **Fix:** Renumbered the synthetic rows to `T-7-901`/`T-7-902`/`T-7-903`, which satisfy
  `_REGISTER_ROW_PATTERN` while remaining obviously synthetic (three-digit suffix, outside the
  live register's real ID range) and update the assertion messages accordingly.
- **Files modified:** `tests/test_governance_coverage_phase_seven_security.py`
- **Verification:** `-k ragged_register_row` reports `1 passed`; the too-wide and too-narrow legs
  both raise, naming `T-7-902`/`T-7-903` respectively.
- **Committed in:** `3b1ffede97` (Task 2 commit)

No other deviations. No Bash tool failures this session.

## Issues Encountered

None beyond the two disclosed Rule-1 fixes above.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- **WR-01, WR-02, WR-04, WR-06 and WR-09 are all closed in code**, each backed by an observed-RED
  capture against the unrepaired predicate. Test count in
  `tests/test_governance_coverage_phase_seven_security.py` grew 4 -> 5 (`test_a_ragged_register_row_is_a_loud_failure`,
  new); the other four findings extended existing functions -- no other test was renamed or
  removed.
- **`13-REVIEW.md`'s only remaining open finding is WR-05** (the anti-fabrication sweep's
  single-file scoping, in `tests/test_governance_coverage_certification_recommendation.py`),
  targeted by plan `13-14`, which also carries the phase's one remaining full-suite run (standing
  figure cited, not re-measured: 1305 passed / 0 failed / 412.12s at commit `2c944f7202`).
- `13-REVIEW.md` and `07-SECURITY.md` both confirmed byte-unchanged by this plan.
- `.planning/STATE.md` updated (frontmatter `stopped_at`/`last_updated`, Current Position, a new
  Decisions entry, and a "Update, plan 13-13" continuation inside the existing Phase-13-review
  blocker) and re-verified not clobbered by any `state.*` SDK call -- none was invoked; the update
  was made directly, per this plan's own binding constraint documenting that those verbs have
  clobbered this file on every invocation in all three prior waves.
- `.planning/ROADMAP.md` was not edited; its line-ending profile re-confirmed at the required
  446 CRLF / 3 bare LF / 2 bare CR baseline.
- `requirements.mark-complete` was not called, per this plan's own binding constraint.
- Worktree baseline intact: 7 pre-existing Wave 2D modified paths (now 8, counting this plan's
  own `.planning/STATE.md` update) and 250 untracked paths, unchanged in count.

---
*Phase: 13-governance-coverage*
*Completed: 2026-09-08*

## Self-Check: PASSED

- FOUND: `tests/test_governance_coverage_phase_seven_security.py`
- FOUND: `.planning/STATE.md`
- FOUND commit: `3122f760aa` (Task 1)
- FOUND commit: `3b1ffede97` (Task 2)
- FOUND commit: `62214531b2` (Task 3)
