---
phase: 24-target-resolution-fixture-acquisition
plan: 03
subsystem: testing
tags: [git-reader-reuse, refusal-chain, fixture-repository, target-identity, demo1a]

# Dependency graph
requires:
  - phase: 24-target-resolution-fixture-acquisition
    plan: 01
    provides: "the populated PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS set (this plan's three paths were already pinned members) and TARGET-02's byte-unchanged check for the three legacy allowlists"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 02
    provides: "the widened boundary sweeps (all 46 src/hayes_verify modules, five-arm consumer predicate) that cover this plan's new module from its first commit, and tests/test_demo1a_phase24_governance.py"
provides:
  - "src/hayes_verify/demo1a_target_resolution.py: TargetRegistration, the five-code _TARGET_CHECKS chain (TARGET_SHA_TOO_SHORT, TARGET_REPOSITORY_NOT_REGISTERED, TARGET_REPOSITORY_SUBSTITUTED, TARGET_OBJECT_MISSING, TARGET_REF_MOVED), root_commit_of, target_resolution_refusal, require_resolved_target"
  - "the committed fixture-repository recipe (tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json) and its test-time throwaway builder, importable by later plans"
  - "TARGET-01 satisfied: a read-only resolver answers, at read time, whether a fixture repository's declared identity resolves to exactly the contracted SHA"
  - "TARGET-02's second half prepared: the module declares no verb allowlist of its own and names the two verbs it reaches (structural proof is plan 24-05's)"
affects: ["24-05", "24-06", "24-07", "24-08"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "First-match-wins refusal chain with a declared tuple derived from the enforced order (the demo1a_profile_approval_gate._APPROVAL_CHECKS shape), applied to a target-identity resolver rather than a profile-approval gate"
    - "A fixture-repository recipe as committed plain data, replayed into a tmp_path throwaway repository at test time through the existing _init_throwaway/_commit_files_in_throwaway helpers, so no git object is ever committed"
    - "An identity fingerprint (the parentless root commit, reached by walking first parents) recorded on a TargetRegistration at registration time, compared against a live measurement at resolution time -- the substitution check's whole mechanism"

key-files:
  created:
    - src/hayes_verify/demo1a_target_resolution.py
    - tests/test_demo1a_target_resolution.py
    - tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json
    - .planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md
  modified:
    - .planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md
    - tests/test_demo1a_phase_governance.py

key-decisions:
  - "TARGET_REPOSITORY_NOT_REGISTERED disclosed in the module docstring as an orchestrator decision, not a developer ruling, per D24-04's one-code-per-failure-mode principle applied to a mode D24-04 does not name -- the plan's own required disclosure, carried through verbatim"
  - "A second real defect found by this plan's own overall verification (a stale module-count pin in tests/test_demo1a_phase_governance.py, directly caused by shipping a twelfth demo1a_*.py module) was fixed in place; a third finding (24-02-SUMMARY.md tripping its own document sweep) was logged to deferred-items.md rather than fixed, since it predates this plan and touches no file in its scope"

patterns-established:
  - "A fixture-repository recipe document (schema_version, record_kind, repositories[]) as the committed, replayable source of truth for a throwaway git history, rather than a committed .git directory"

requirements-completed: [TARGET-01]

# Metrics
duration: ~105min (including three governed full-suite background runs totalling ~65 minutes)
completed: 2026-09-20
---

# Phase 24 Plan 03: Target Resolver and Fixture-Repository Recipe Summary

**A five-code first-match-wins target-identity resolver (`demo1a_target_resolution.py`) built directly on `demo1a_git_reader`'s existing four-verb reader, proven against a committed, test-time-rebuilt fixture-repository recipe rather than any committed `.git` directory.**

## Performance

- **Duration:** ~105 min (three governed full-suite background verification runs accounted for most of the wall-clock time: `tests/test_demo0_*.py`, 2175.05s; `tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`, 1996.34s; `tests/test_demo1a_*.py`, run twice, 1372.52s then 1348.85s after the deviation fix)
- **Tasks:** 3 (all autonomous, TDD)
- **Files modified:** 1 (`tests/test_demo1a_phase_governance.py`, the deviation fix)
- **Files created:** 4 (`src/hayes_verify/demo1a_target_resolution.py`, `tests/test_demo1a_target_resolution.py`, the fixture recipe, `deferred-items.md`)

## Accomplishments

- `src/hayes_verify/demo1a_target_resolution.py` exists: five refusal-code constants
  (`TARGET_SHA_TOO_SHORT`, `TARGET_REPOSITORY_NOT_REGISTERED`, `TARGET_REPOSITORY_SUBSTITUTED`,
  `TARGET_OBJECT_MISSING`, `TARGET_REF_MOVED`), `TargetRegistration` (a `NamedTuple` of
  `repository_root`, `root_commit_sha`, `identity_refname`), `_TARGET_CHECKS` (the five-pair
  enforced-order tuple), `TARGET_RESOLUTION_REFUSAL_CODES` (derived, never hand-written twice --
  IN-01's already-repaired defect class), `root_commit_of`, `target_resolution_refusal` and
  `require_resolved_target`.
- The module declares no `ALLOWED_GIT_VERBS` of its own (D24-07's confirmed reuse reading):
  `grep -c "ALLOWED_GIT_VERBS *:"` reads `0`, it imports only `read_commit`, `resolve_ref`,
  `GitReadError` and `OBJECT_NAME_PATTERN` from `demo1a_git_reader`, and
  `TARGET_REACHED_GIT_VERBS == {"cat-file", "for-each-ref"}` is proven a subset of
  `demo1a_git_reader.ALLOWED_GIT_VERBS` both by direct assertion and by
  `test_the_resolver_reaches_only_the_two_declared_verbs` recording every `_run_git` call made
  during one full resolution.
- The fixture-repository recipe
  (`tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`) declares exactly
  two synthetic repositories -- the positive-path fixture (two commits, four evidence files on its
  final tree) and a substituted repository (one commit, a differing root) -- as plain committed
  data; no git object is committed anywhere (`find tests/fixtures -name '.git'` finds nothing).
  `tests/test_demo1a_target_resolution.py` rebuilds either at test time from the recipe through
  `_init_throwaway`/`_commit_files_in_throwaway` (imported by basename, not reimplemented).
- The identity fingerprint is proven to be the parentless commit
  (`test_the_root_commit_fingerprint_is_the_parentless_commit`), and the two fixture repositories'
  root commits are proven to differ -- what makes the substitution check reachable rather than
  nominal (that per-code reachability proof itself is plan 24-05's own scope; this plan proves only
  the positive path and the fingerprint mechanism).
- A registered repository at the contracted SHA resolves without refusal
  (`test_a_registered_repository_at_the_contracted_sha_is_not_refused`, asserting identity on
  `require_resolved_target`'s return, not merely equality), reaches exactly two verbs, and writes
  nothing to the repository it reads (`test_the_resolution_writes_nothing_to_the_fixture_repository`,
  a before/after digest comparison, the resolution run once first so git's own read caching is not
  mistaken for a write).
- All DEMO-0 discovery tests pass after the new module exists: `tests/test_demo0_*.py` alone,
  **1119 passed**; combined with `tests/test_portfolio_enforced_claim_gate.py`, **1133 passed**
  (the plan's own stated baseline, matched exactly) -- no banned-discovery-token collision from the
  new module.
- The full `tests/test_demo1a_*.py` glob (32 files, the phase's own gate) reads **1174 passed, 1
  failed** after this plan's own deviation fix -- the one remaining failure is pre-existing,
  outside this plan's scope, and logged (see Deviations below).

## Task Commits

Each task was committed atomically:

1. **Task 1: The committed fixture-repository recipe, and the test-time builder that replays it** - `4448044371` (test)
2. **Task 2: The target resolver module and its five-code first-match-wins chain** - `10686d2bd2` (feat)
3. **Task 3: The positive path -- a registered repository at the contracted SHA is not refused** - `2e2679f38c` (test)

**Deviation fix commit** (found during this plan's own overall `<verification>` step, not part of
any single task's own scope): `4502b17708` (fix)

## Files Created/Modified

- `src/hayes_verify/demo1a_target_resolution.py` (new) - the five-code target-identity resolver:
  `TargetRegistration`, `TargetResolutionRefusedError`, `TargetResolutionPreconditionError`,
  `root_commit_of`, `_TARGET_CHECKS`, `TARGET_RESOLUTION_REFUSAL_CODES`,
  `CAPABILITY_CONTROL_GATES`, `target_resolution_refusal`, `require_resolved_target`. Reaches
  subprocess only through `demo1a_git_reader`.
- `tests/test_demo1a_target_resolution.py` (new) - the recipe loader (`_load_recipe`,
  `_recipe_entry`, `_repository_name_pattern`), the throwaway builder (`_point_ref_at`,
  `_build_fixture_repository`, `_contract_for`), the registration helper (`_registration_for`),
  and seven named tests across the three tasks.
- `tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json` (new) - the
  committed recipe: two synthetic repositories, `schema_version`/`record_kind` frontmatter,
  `$comment` provenance on each entry.
- `tests/test_demo1a_phase_governance.py` (modified, deviation fix) - the shipped-module count pin
  widened from 11 to 12, `demo1a_target_resolution.py` added to `expected_modules`, the docstring's
  provenance note extended.
- `.planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md` (new) - the
  pre-existing `24-02-SUMMARY.md` self-trip finding, logged rather than fixed, and a
  cross-reference note for the module-count fix.
- `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md` (append-only)
  - three new dated sections, one per task; deleted-lines column `0` on every commit's diff.

## Decisions Made

- `TARGET_REPOSITORY_NOT_REGISTERED`'s disclosure is recorded in the module docstring in the
  "orchestrator decision, not a developer ruling" style `demo1a_profile_approval_gate.py` already
  uses, exactly as the plan's `<objective>` requires -- this is Claude's Discretion per
  `24-CONTEXT.md`, not a developer selection.
- The chain order (SHA-too-short, not-registered, substituted, object-missing, ref-moved) follows
  the plan's own stated reasoning verbatim: a pure string check first (validate before subprocess),
  registration before any repository read, repository identity before any object claim, object
  existence before the narrowest ref-currency claim.
- `require_resolved_target` returns the input `contract` object unchanged (identity, not a copy),
  mirroring `demo1a_profile_approval_gate.require_approved_profile`'s own contract.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] A stale shipped-module-count pin, directly caused by this plan's own new module**
- **Found during:** This plan's own overall `<verification>` step 2, the full
  `tests/test_demo1a_*.py` glob (backgrounded, 1372.52s, `2 failed, 1173 passed`).
- **Issue:** `tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`
  hardcoded the count of shipped `src/hayes_verify/demo1a_*.py` modules at 11 and named them in an
  `expected_modules` set. Task 2 of this plan shipped a twelfth (`demo1a_target_resolution.py`),
  so the pin was stale the moment that module landed -- the test's own docstring explicitly
  documents each prior plan's addition and states "the pin stays at equality", so widening it is
  exactly what shipping a new module requires.
- **Fix:** Added `demo1a_target_resolution.py` to `expected_modules`, raised the count assertion
  from 11 to 12, and extended the docstring's provenance note to name plan 24-03's addition.
- **Files modified:** `tests/test_demo1a_phase_governance.py`
- **Verification:** `tests/test_demo1a_phase_governance.py` alone, 8 passed. The full
  `tests/test_demo1a_*.py` glob re-run after the fix read `1174 passed, 1 failed` (the one
  remaining failure is item 2 below, pre-existing and out of scope).
- **Committed in:** `4502b17708`

---

**Total deviations:** 1 auto-fixed (Rule 1, directly caused by this plan's own new module), plus 1
pre-existing issue found and deliberately **not** auto-fixed (see below).
**Impact on plan:** The auto-fix was necessary and in-scope -- it is a direct, mechanical
consequence of shipping a twelfth module, exactly what the fixed test's own docstring anticipates.
No plan behavior beyond the one file was touched.

### Deferred, Not Fixed

**`24-02-SUMMARY.md` trips its own document sweep.** Found during the same verification run as the
deviation above. `tests/test_demo1a_phase24_governance.py::test_no_phase_twenty_four_document_invokes_an_unbound_interpreter`
fails against `24-02-SUMMARY.md` (lines 73, 91, 106, 107, 113), which narrates plan 24-02's own RED
evidence using prose that quotes the bare-runner/bare-interpreter shapes the sweep detects. Both
the offending file and its enforcing test are plan 24-02 artifacts, committed before this plan was
dispatched, and neither is in this plan's `files_modified`. Confirmed in isolation: the failure is
identical whether run alone or as part of the full glob, and names only `24-02-SUMMARY.md` lines --
nothing from any file this plan created or edited. Per the scope-boundary rule ("only auto-fix
issues directly caused by the current task's changes"), this is logged to
`.planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md` with a recommended
byte-level remedy (the same code-span-split technique plan 24-02 itself applied to
`24-VALIDATION.md:129`), rather than fixed here.

## Issues Encountered

- **A transient Windows file-locking error** on the credential sweep's own
  `test_the_skip_accounting_reports_a_path_that_cannot_be_read` setup, trying to `rmtree` a stale
  `.pytest-temp` subdirectory left over from this plan's own immediately-prior test runs (Windows
  read-only bits on git-object files under a throwaway repository). Self-resolved on the very next
  run once pytest's own basetemp rotation cleared the stale directory; no code change involved, no
  `--basetemp` was ever passed, and no destructive git command was used to work around it.
- **Three governed full-suite background runs** were required by this plan's own `<verification>`
  section and CLAUDE.md's `test_gate_timeout`/pytest-hygiene rules (background anything over ~60s,
  read the runner's own summary line, one pytest process at a time): `tests/test_demo0_*.py`
  (2175.05s, 1119 passed), the combined `tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`
  (1996.34s, 1133 passed, matching the plan's own stated baseline exactly), and
  `tests/test_demo1a_*.py` (run twice: 1372.52s pre-fix finding two failures, 1348.85s post-fix
  finding the one pre-existing, deferred failure).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- TARGET-01 is satisfied and measured: the resolver answers, at read time, whether a fixture
  repository's declared identity resolves to exactly the contracted SHA, with a five-code
  first-match-wins chain derived from a single enforced tuple.
- TARGET-02's second half (the resolver declares no verb allowlist of its own) is structurally
  true today (`grep -c "ALLOWED_GIT_VERBS *:"` reads `0`; the module reaches subprocess only
  through `demo1a_git_reader`) but its own structural import-closure proof is explicitly plan
  24-05 Task 3's scope, per this plan's `<objective>` and the module's own
  `CAPABILITY_CONTROL_GATES` naming tests plan 24-05 creates
  (`tests/test_demo1a_target_allowlist_pins.py`).
- The four per-code refusal tests and their load-bearing negative controls (D24-04's
  "per-code reachability must be provable") are plan 24-05's own scope, named in this module's
  `CAPABILITY_CONTROL_GATES` but not yet created: `test_the_sha_too_short_refusal_is_load_bearing`,
  `test_the_not_registered_refusal_is_load_bearing`, `test_the_substituted_refusal_is_load_bearing`,
  `test_the_object_missing_refusal_is_load_bearing`, `test_the_ref_moved_refusal_is_load_bearing`.
  This is a stated limit, not an oversight: the plan's own `<tasks>` scope this plan to the
  positive path only.
- The fixture-repository recipe and its builder (`_build_fixture_repository`, `_registration_for`,
  `_contract_for`) are ready for plan 24-05's refusal-driving tests to import by basename, the same
  precedent this plan itself followed for `_init_throwaway`/`_commit_files_in_throwaway`.
- `deferred-items.md`'s one open item (`24-02-SUMMARY.md`'s self-trip) remains for a later plan or
  housekeeping pass; it does not block any Phase 24 acceptance criterion this plan owns.

---
*Phase: 24-target-resolution-fixture-acquisition*
*Completed: 2026-09-20*

## Self-Check: PASSED

All claimed files found on disk; all four claimed commit hashes found in `git log --oneline --all`.

- FOUND: `src/hayes_verify/demo1a_target_resolution.py`
- FOUND: `tests/test_demo1a_target_resolution.py`
- FOUND: `tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`
- FOUND: `.planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md`
- FOUND: `tests/test_demo1a_phase_governance.py`
- FOUND: `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md`
- FOUND: `4448044371`
- FOUND: `10686d2bd2`
- FOUND: `2e2679f38c`
- FOUND: `4502b17708`
