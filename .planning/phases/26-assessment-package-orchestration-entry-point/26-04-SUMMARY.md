---
phase: 26-assessment-package-orchestration-entry-point
plan: 04
subsystem: api
tags: [determinism, non-vacuity, volatile-allowlist, replay, canonical-json, run-id]

# Dependency graph
requires:
  - phase: 26-assessment-package-orchestration-entry-point (plan 01)
    provides: D26-05's run_id-derivation ruling (26-DECISION-RUN-ID.md) -- constrains what the
      byte-identity proof may assert about run_id
  - phase: 26-assessment-package-orchestration-entry-point (plan 02)
    provides: demo1a_assessment_package_writer.seal_package, reused unchanged by replay's own seal
  - phase: 26-assessment-package-orchestration-entry-point (plan 03)
    provides: demo1a_run_entrypoint.run_assessment, build_run_id, build_input_digest -- the
      pipeline this plan extracts into _run_pipeline and reuses for replay
provides:
  - "demo1a_run_entrypoint.PACKAGE_VOLATILE_FIELD_POINTERS: the exact three D3 pointers, raise-
    on-cardinality-drift (PackageVolatilePointerCardinalityError)"
  - "demo1a_run_entrypoint.packages_agree_except_volatile: PACKAGE-03's byte rule, reusing
    demo0_summary.strip_volatile_fields by import with the new pointer tuple"
  - "demo1a_run_entrypoint.replay_sealed_package: ENTRY-02's self-contained replay, re-executing
    _run_pipeline from the sealed package's own target_binding/authority_binding"
  - "demo1a_run_entrypoint._run_pipeline: the one stage composition run_assessment and
    replay_sealed_package both call, extracted so a divergent second pipeline cannot exist"
affects: [27-certification]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Non-vacuity proven by two distinct tests, never one: an injected-clock mechanism test that
      asserts an allowlisted pointer genuinely differs, and a separate real-clock acceptance test
      that never doubles as the non-vacuity proof"
    - "Building a throwaway fixture repository once and driving it multiple times (never rebuilding
      it a second time) when a test needs the 'same' fixtures more than once -- rebuilding embeds a
      fresh real-clock commit timestamp and so a fresh, non-deterministic commit SHA"
    - "A stage composition extracted into one internal function (_run_pipeline) called by both the
      primary entry point and its replay path, so a divergent second pipeline cannot exist"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_run_entrypoint.py
    - tests/test_demo1a_run_entrypoint.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md

key-decisions:
  - "No test asserts two runs produce an equal run_id (D26-05: the timestamp component is a real
    clock read and varies between runs in different seconds). The byte-identity proof always strips
    all three D3 pointers via packages_agree_except_volatile, per the plan's own binding decision
    and the developer's D26-05 ruling."
  - "replay_sealed_package's self-containment is narrow and explicit: it reads only the two content
    inputs (target_contract, profile) from the sealed package. Every other seam (registry,
    repository_root, the four provider seams, applicability_records) remains a caller-supplied
    keyword, because replay cannot and must not read a fixture repository's own filesystem location
    out of the sealed document itself."
  - "The non-vacuity mechanism test and the PACKAGE-03 acceptance test each build their fixture
    repository exactly once via a shared _fixture_set helper and drive it twice with different
    clocks/run roots, rather than building two separate repositories -- a RED-phase bug (rebuilding
    twice produces two different, real-clock-embedded commit SHAs) forced this design, and it is
    documented as such in 26-RED-OBSERVATIONS.md rather than silently corrected."

patterns-established:
  - "Pattern: packages_agree_except_volatile never catches Demo0SummaryInvalidError and never
    returns False in its place -- an allowlist entry that stops resolving is a broken allowlist,
    never a disagreement between two packages (D3's raise-on-unresolved, T-26-38)."

requirements-completed: [PACKAGE-03, ENTRY-02]

# Metrics
duration: ~3h (including a ~2h2m backgrounded full-suite run)
completed: 2026-09-23
---

# Phase 26 Plan 04: Determinism, Non-Vacuity and Replay Summary

**A three-pointer volatile allowlist proven non-vacuous under an injected clock (never a real-clock
race), a canonical-JSON byte-identity comparison that raises rather than silently disagreeing on a
broken allowlist entry, and self-contained replay that re-executes the same pipeline `run_assessment`
uses via one shared `_run_pipeline`.**

## Performance

- **Duration:** ~3h wall clock (includes a ~2h2m backgrounded full-suite run, the wave's mandated
  gate)
- **Completed:** 2026-09-23
- **Tasks:** 3
- **Files modified:** 3 (0 created)

## Accomplishments
- `PACKAGE_VOLATILE_FIELD_POINTERS`: exactly the three D3 pointers
  (`/run_manifest/run_id`, `/run_manifest/started_at_utc`, `/run_manifest/finished_at_utc`), guarded
  by `_require_pointer_cardinality` raising `PackageVolatilePointerCardinalityError` -- a raise,
  never an assert (IN-06).
- `packages_agree_except_volatile`: reuses `demo0_summary.strip_volatile_fields` by import with the
  new pointer tuple (never restates `_delete_json_pointer`), compares via
  `demo1a_contracts.canonical_json_bytes`, and never catches `Demo0SummaryInvalidError`.
- Non-vacuity proven by two distinct tests: `test_the_allowlist_is_non_vacuous_under_two_distinct_
  injected_instants` (the mechanism test, injected clock, asserts an allowlisted pointer genuinely
  differs) and `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` (the real
  acceptance test PACKAGE-03 literally asks for, explicitly disclaiming itself as the non-vacuity
  proof).
- `test_the_determinism_check_fires_against_an_unsorted_emission`: PACKAGE-03's required
  unsorted-order RED leg, proving `sort_keys=True` is load-bearing by comparing a key-reversed copy's
  naive `json.dumps` (differs) against `canonical_json_bytes` (agrees).
- `replay_sealed_package`: reads `target_contract`/`profile` from the sealed package's own
  `target_binding`/`authority_binding`, re-executes `_run_pipeline` (the same composition
  `run_assessment` uses, extracted rather than duplicated), and reproduces the sealed package under
  PACKAGE-03's byte rule. `test_replay_re_executes_rather_than_re_reading_the_stored_results` proves
  replay reaches the real `evaluate_every_control`, not merely stored results (D26-03).
- 19 tests in `tests/test_demo1a_run_entrypoint.py` pass (plus one pre-existing explicit-reason
  skip): all 8 new PACKAGE-03/ENTRY-02 tests plus plan 26-03's original 11.
- The wave's mandated full-suite gate ran to completion: `7 failed, 3863 passed, 1 skipped in
  7355.61s (2:02:35)`. All seven failures attributed by name in `26-RED-OBSERVATIONS.md`; none
  touch a file this plan declares.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED -- determinism, non-vacuity, unsorted-order and replay tests** -
   `ff01225` (test)
2. **Task 2: GREEN -- the pinned volatile allowlist and stripped comparison** -
   `d29fb2b1a0` (feat)
3. **Task 3: GREEN -- self-contained replay, and the wave's full-suite gate** -
   `4f51e9b887` (feat)

**Plan metadata:** (see final commit, made by the orchestrator after this summary)

## Files Created/Modified
- `src/hayes_verify/demo1a_run_entrypoint.py` - `PACKAGE_VOLATILE_FIELD_POINTERS`,
  `_require_pointer_cardinality`, `PackageVolatilePointerCardinalityError`,
  `packages_agree_except_volatile`, `_run_pipeline` (extracted from `run_assessment`),
  `replay_sealed_package`
- `tests/test_demo1a_run_entrypoint.py` - eight new tests plus `_fixture_set`/`_drive_fixture_set`/
  `_seal_and_seams` helpers
- `.planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md` - three
  new dated sections appended (Task 1 RED, Task 2 GREEN, Task 3 GREEN plus the full-suite gate)

## Decisions Made
- No test asserts two runs produce an equal `run_id`, per D26-05's own recorded consequence and this
  plan's binding decision -- the byte-identity proof always strips all three D3 pointers.
- `replay_sealed_package`'s self-containment is narrow: only `target_contract`/`profile` come from
  the sealed package; every other seam remains caller-supplied, since replay cannot read a fixture
  repository's own filesystem location out of the sealed document.
- The non-vacuity mechanism test and the acceptance test build their fixture set exactly once
  (`_fixture_set`) and drive it twice, rather than building two separate repositories -- see
  Deviations below.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Two separately-built throwaway fixture repositories are not byte-identical**
- **Found during:** Task 1's own RED-phase debugging, before any production code existed.
- **Issue:** My own first draft of the non-vacuity mechanism test and the PACKAGE-03 acceptance test
  built two independent throwaway git repositories (one per run root) from the same committed
  recipe, then compared the resulting packages. `_commit_files_in_throwaway`'s `commit-tree` embeds
  a real-clock author/committer timestamp, and no helper in this tree pins
  `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE`, so the two "identical" repositories produced two different,
  real, non-deterministic commit SHAs -- and so two genuinely different `target_binding`s. This was
  a bug in my own test design, not in `run_assessment` or `packages_agree_except_volatile`, both of
  which correctly reported a real (non-volatile) difference.
- **Fix:** Introduced `_fixture_set` (builds the fixture repository once) and `_drive_fixture_set`
  (drives an already-built fixture set through `run_assessment` with a given clock/run_root),
  refactoring both the non-vacuity mechanism test and the acceptance test to build their fixtures
  exactly once and drive them twice.
- **Files modified:** `tests/test_demo1a_run_entrypoint.py`
- **Verification:** Both tests pass; `test_the_allowlist_is_non_vacuous_under_two_distinct_injected_
  instants`'s three assertions (stripped-equal, unstripped-not-equal, named pointer differing) all
  hold under the injected clock, and the acceptance test's real-clock run agrees end to end.
- **Committed in:** `ff01225` (Task 1 commit; the bug was found and fixed before the RED observation
  was recorded, so the committed test file already reflects the fix -- documented in
  `26-RED-OBSERVATIONS.md`'s Task 1 section rather than folded away).

---

**Total deviations:** 1 auto-fixed (Rule 1 - bug), found and fixed entirely within this plan's own
Task 1 before any production code existed.
**Impact on plan:** No scope creep. The fix is a test-infrastructure correction internal to this
plan's own new tests; it did not touch `src/hayes_verify/demo1a_run_entrypoint.py` and did not alter
what PACKAGE-03/ENTRY-02 require.

## Issues Encountered

**The wave's full-suite gate ran far longer than the historical 8.5-50 minute range.** Task 3's
`<action>` explicitly warns of this measured variance; this run completed in 7355.61s (2:02:35),
above the upper end previously observed. It was backgrounded throughout per the plan's own
instruction, polled via repeated `run_in_background: true` checks and periodic process-CPU/child-
process inspection (never a foreground `sleep`, never judged from a piped exit code), and completed
cleanly with its own summary line read from the redirected file. No commits or file state were at
risk during the wait; it cost wall-clock time, not correctness. Three of the seven failures it
surfaced were not previously named in this plan's `<known_state_you_inherit>` and are newly recorded
in `26-RED-OBSERVATIONS.md` with their own attribution (two are demonstrably pre-existing: one by
git history predating Phase 26 by nine phases, one by having no git history at all as untracked
Wave 2D scaffolding CLAUDE.md's own Protected Worktree section already discloses).

## Known Stubs
None. `packages_agree_except_volatile` and `replay_sealed_package` are fully wired: both call the
real `demo0_summary.strip_volatile_fields`/`demo1a_contracts.canonical_json_bytes` and the real
`_run_pipeline`/`evaluate_every_control` respectively, with no placeholder or hardcoded-empty path.

## Threat Flags
None. Every threat row in this plan's `<threat_model>` names a test that now exists in the tree and
passes (`tests/test_demo1a_run_entrypoint.py`); no new network endpoint, auth path, or schema change
was introduced. `replay_sealed_package` reads only from a document already produced by this
project's own pipeline, over the same fixture-only surface CLAUDE.md's Scope section already
permits.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness
PACKAGE-03 and ENTRY-02 are closed: two runs agree except an exactly-pinned, non-vacuous volatile
allowlist, the determinism check is shown to fire against an unsorted emission, and a sealed package
replays by re-execution and reproduces itself under the same byte rule. Phase 27's certification
work can cite `packages_agree_except_volatile` and `replay_sealed_package` directly. Seven
pre-existing, unrelated full-suite failures are attributed by name in `26-RED-OBSERVATIONS.md`; none
are this plan's to fix and none block Phase 27.

---
*Phase: 26-assessment-package-orchestration-entry-point*
*Completed: 2026-09-23*

## Self-Check: PASSED

- FOUND: `src/hayes_verify/demo1a_run_entrypoint.py`
- FOUND: `tests/test_demo1a_run_entrypoint.py`
- FOUND: `.planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md`
- FOUND commit `ff01225` (Task 1, test)
- FOUND commit `d29fb2b1a0` (Task 2, feat)
- FOUND commit `4f51e9b887` (Task 3, feat)
- Porcelain: `265` (confirmed via `git status --short | wc -l`, before this SUMMARY's own commit)
- `src/hayes_verify/cli.py`: `1298` bytes (unchanged)
- `src/hayes_verify/orchestration.py`: `544` bytes (unchanged)
- `git diff --quiet -- pyproject.toml` exits 0
