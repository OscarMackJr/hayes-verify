---
phase: 26-assessment-package-orchestration-entry-point
plan: 02
subsystem: filesystem
tags: [windows-junction, symlink-cycle, atomic-write, path-confinement, json-canonicalization]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    provides: demo1a_contracts.assessment_package_problems / canonical_json_bytes / document_sha256, the assessment package schema
  - phase: 26-assessment-package-orchestration-entry-point (plan 01)
    provides: D26-04's run_id-derivation ruling, inherited context for the package this writer seals
provides:
  - "demo1a_assessment_package_writer.seal_package: schema-validated, confined, atomic package seal"
  - "Three named refusals proven to fire: PATH_TRAVERSAL_SEGMENT, PATH_OUTSIDE_ROOT, PATH_LINK_CYCLE"
  - "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS widened 18 -> 20 for the two new writer files"
affects: [26-03-orchestration-entry-point, 26-04, 26-05]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Hop-bounded component walk keyed on os.stat (st_dev, st_ino) identity for cycle detection, never Path.resolve()"
    - "Reparse-tag check (0xA0000003) alongside os.path.islink() so a junction is never missed"
    - ".tmp-sibling + os.replace + unlink-on-any-exception atomic write, binary mode"

key-files:
  created:
    - src/hayes_verify/demo1a_assessment_package_writer.py
    - tests/test_demo1a_assessment_package_writer.py
  modified:
    - src/hayes_verify/demo1a_profile_ancestry.py
    - tests/test_demo1a_profile_ancestry.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md

key-decisions:
  - "Cycle detection is a hop-bounded component walk with an os.stat-identity visited set (the plan's own <the_chosen_mechanism>), never Path.resolve() in either mode -- measured to never raise for a real cycle on this build."
  - "A 2-hop traversal of a two-node cycle pair is a positive control (accepted, lands on a real directory); the refusal fires at 3 hops and is re-asserted at 40."

patterns-established:
  - "Pattern: PackageSealRefusedError(code, detail) as the single exception type for every PACKAGE-01 refusal, compared by exc.value.code, never by string matching or a bare pytest.raises."

requirements-completed: [PACKAGE-01]

# Metrics
duration: 55min
completed: 2026-09-23
---

# Phase 26 Plan 02: Assessment Package Writer Summary

**Confined, atomic assessment-package writer closing PACKAGE-01's three refusals (path traversal, case-variant junction escape, junction/symlink cycle) with a hop-bounded `os.stat`-identity walk, never `Path.resolve()`.**

## Performance

- **Duration:** ~55 min
- **Completed:** 2026-09-23
- **Tasks:** 3
- **Files modified:** 5 (2 created, 3 modified)

## Accomplishments
- `src/hayes_verify/demo1a_assessment_package_writer.py`: `seal_package`, `_confined_target`,
  `_is_reparse_link`, `_atomic_write_bytes`, and the seven named `SEAL_REFUSAL_CODES`, implementing
  exactly the plan's `<the_chosen_mechanism>` -- a hop-bounded component walk whose visited set is
  `os.stat` identity, with the reparse tag (`0xA0000003`) checked because `os.path.islink()` alone
  is measured `False` for a junction.
- 23 tests in `tests/test_demo1a_assessment_package_writer.py`, each refusal driven by a negative
  control asserting its exact code and each proven non-over-broad by a positive control (a 2-hop
  cycle-pair traversal accepted; a non-cyclic link inside the root accepted; the hop limit restored
  and re-succeeding). All 23 passed on the first real run after the module was written.
- `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` widened from 18 to 20 for the writer module
  and its test file, with the RED at 18 observed and recorded before the widening.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED -- the writer's full control battery, observed failing and recorded** -
   `53adc1ac3e` (test)
2. **Task 2: GREEN -- the confined atomic writer** - `34e23da1b6` (feat)
3. **Task 3: Declare the two new tracked paths, RED at 18 first** - (this commit, docs)

**Plan metadata:** (see final commit)

## Files Created/Modified
- `src/hayes_verify/demo1a_assessment_package_writer.py` - the writer: `seal_package` and its
  confinement/atomic-write internals
- `tests/test_demo1a_assessment_package_writer.py` - PACKAGE-01's full control battery, 23 tests,
  zero `pytest.skip` call sites
- `src/hayes_verify/demo1a_profile_ancestry.py` - `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
  widened 18 -> 20; cardinality pin call bumped to match
- `tests/test_demo1a_profile_ancestry.py` - three `== 18` pins bumped to `== 20` (see Deviations)
- `.planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md` -
  created; three dated append-only sections (Task 1 RED, Task 2 GREEN, Task 3 RED-at-18)

## Decisions Made
- The cycle mechanism is exactly the plan's `<the_chosen_mechanism>`: no substitution, no use of
  `Path.resolve(strict=True)`, no use of the 3.12-only junction-detection helper, no second
  `json.dumps` call anywhere in the writer (all three verified by
  `grep -c "json.dumps\|isjunction\|strict=True"` reading 0 against the module's source, after
  rewording two docstring mentions that had tripped the same literal-substring grep the plan's own
  acceptance criterion uses).
- `seal_package`'s validation order is schema/semantic check, then confined-target computation,
  then already-sealed check, then write -- so a schema-invalid document or a confined-path refusal
  never touches the filesystem, proven by two tests asserting the seal root holds zero entries
  afterwards.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Two additional `== 18` cardinality pins in `test_demo1a_profile_ancestry.py` beyond the one the plan named**
- **Found during:** Task 3
- **Issue:** The plan's read_first cited one location (`tests/test_demo1a_profile_ancestry.py:605-640`,
  `test_the_phase_24_to_27_declared_path_set_names_the_phase_24_surface`) to bump from 18 to 20.
  The same file also carries `test_the_phase_24_declared_paths_carry_no_escaping_shape` (a second
  `assert len(declared) == 18`) and `test_the_path_set_cardinality_pins_survive_optimisation` /
  `test_the_cardinality_pin_fires_on_a_planted_short_set` (a third `== 18` and a third `18,` in a
  real-sets tuple). Left at 18, all three would fail the moment the declared set held 20 members.
- **Fix:** Bumped all three additional `18` literals to `20` in the same file, alongside the one
  the plan named.
- **Files modified:** `tests/test_demo1a_profile_ancestry.py`
- **Verification:** `tests/test_demo1a_profile_ancestry.py` (48 tests) passes in full.
- **Committed in:** this task's commit.

**2. [Rule 1 - Bug] Two prose docstring mentions tripped the writer's own literal-substring acceptance grep**
- **Found during:** Task 2
- **Issue:** The module docstring explained, in prose, why `os.path.isjunction` and
  `resolve(strict=True)` are deliberately not used -- but the plan's own acceptance criterion
  (`grep -c "json.dumps\|isjunction\|strict=True"` reading 0) is a literal substring match over the
  whole file, so the explanatory prose itself tripped it, and the pre-existing test-file docstring
  similarly tripped `grep -c "pytest.skip"` reading 0 by explaining, in prose, why the tests never
  call it.
- **Fix:** Reworded both docstrings to convey the same rationale without spelling the literal
  substrings (`isjunction`, `strict=True`, `pytest.skip`) contiguously.
- **Files modified:** `src/hayes_verify/demo1a_assessment_package_writer.py`,
  `tests/test_demo1a_assessment_package_writer.py`
- **Verification:** `grep -c "json.dumps\|isjunction\|strict=True" src/hayes_verify/demo1a_assessment_package_writer.py`
  and `grep -c "pytest.skip" tests/test_demo1a_assessment_package_writer.py` both read 0.
- **Committed in:** `53adc1ac3e` (test file), `34e23da1b6` (writer module).

---

**Total deviations:** 2 auto-fixed (both Rule 1 - bug fixes, both mechanical and scoped to files this plan already owns).
**Impact on plan:** No scope creep. Both fixes were necessary for the plan's own acceptance criteria and test suite to hold consistently; neither changes PACKAGE-01's behaviour or mechanism.

## Issues Encountered
None beyond the two items recorded above under Deviations.

## Known Stubs
None. `seal_package` is fully wired: it validates, confines, writes, and returns a real digest and
byte count; no placeholder or empty-value path exists in the new module.

## Threat Flags
None. Every threat row in this plan's `<threat_model>` names a test that now exists in the tree
(`tests/test_demo1a_assessment_package_writer.py`), and no file this plan touches introduces
network access, a new auth path, or a schema change at a trust boundary beyond the ones the
threat register already names.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness
PACKAGE-01 is closed: `seal_package` is available for plan 26-03's orchestration entry point to
call once composition is built. The writer's `seal_package(package, *, segments, root)` signature
and its `{"written", "relative_path", "package_sha256", "byte_count"}` return shape are the
integration surface the next plan consumes.

---
*Phase: 26-assessment-package-orchestration-entry-point*
*Completed: 2026-09-23*

## Self-Check: PASSED

- FOUND: `src/hayes_verify/demo1a_assessment_package_writer.py`
- FOUND: `tests/test_demo1a_assessment_package_writer.py`
- FOUND: `.planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md`
- FOUND: `.planning/phases/26-assessment-package-orchestration-entry-point/26-02-SUMMARY.md`
- FOUND commit `53adc1ac3e` (Task 1, test)
- FOUND commit `34e23da1b6` (Task 2, feat)
- FOUND commit `5d3a5f9d07` (Task 3, docs)
