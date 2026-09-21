---
phase: 24-target-resolution-fixture-acquisition
plan: 04
subsystem: testing
tags: [fixture-evidence-provider, zero-argument-seam, import-closure, network-block, demo1a, acquire-02]

# Dependency graph
requires:
  - phase: 24-target-resolution-fixture-acquisition
    plan: 01
    provides: "the populated declared-path set and the byte-unchanged proof for the three legacy git-verb allowlists"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 02
    provides: "the widened boundary sweeps (all module names, five-arm consumer predicate) that cover this plan's new module from its first commit, and tests/test_demo1a_phase24_governance.py"
provides:
  - "src/hayes_verify/demo1a_platform_evidence_provider.py: PlatformEvidenceSource, build_platform_evidence_record, PlatformFixturePathOutsideDirectoryError, CAPABILITY_CONTROL_GATES -- a new demo1a-namespace, transport-agnostic provider seam for exactly the approved profile's two EMS_PLATFORM_EVIDENCE controls"
  - "tests/fixtures/demo1a/platform/: two authored, recorded-response fixtures, one per EMS_PLATFORM_EVIDENCE control (EMS-CTRL-022, EMS-CTRL-042)"
  - "tests/test_demo1a_platform_evidence_provider.py: the fixture-correspondence test, the positive-path test, the zero-argument seam control and its leg, the directory-confinement control, the never-trust-the-declared-digest control, the read-failure classification control, the capability-gate existence test, and both no-network proofs (import-closure and socket-block) with their legs"
  - "ACQUIRE-02 satisfied: platform evidence acquired only from authored, recorded fixture responses behind a zero-argument seam"
affects: ["24-06", "24-07", "24-08"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Re-implementation over reuse across a namespace boundary (D24-02): the new module is read against an existing AA4-namespace fixture-evidence provider as reference shape only, never imported, and its own source carries no literal reference to that module's name"
    - "Two independent, non-overlapping no-network proofs (import-closure over an allowlist wider than the pure-orchestrator case, plus the in-process socket block), each test's docstring stating only the channel it covers"
    - "A shared cross-module analyser (test_aa4_launcher_purity.import_closure) imported by basename and pinned by object identity, never re-implemented locally"
    - "Digest recomputation from a fixture's own response member, with the fixture's declared digest field read by nothing in production code -- proven by a planted-wrong-digest test"

key-files:
  created:
    - src/hayes_verify/demo1a_platform_evidence_provider.py
    - tests/test_demo1a_platform_evidence_provider.py
    - tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json
    - tests/fixtures/demo1a/platform/platform_response_ems_ctrl_042.json
  modified:
    - .planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md
    - tests/test_demo1a_phase_governance.py

key-decisions:
  - "The module's own docstring and the two capability-boundary docstrings never spell the reference provider's module name as a literal substring, because D24-02's own acceptance command greps this file's source for that literal and requires zero occurrences -- the design intent (re-implementation, not reuse) had to be true of the file's bytes, not just its behaviour"
  - "test_the_network_block_is_installed_in_this_run catches OSError rather than the precise NetworkAccessBlockedError, because under -p tests.aa4_suite_netblock the block is installed by the plugin module identity (tests.aa4_suite_netblock), a different module object than the aa4_suite_netblock identity this file imports bare -- the same CR-G03 identity split tests/aa4_suite_netblock.py's own docstring documents and tests/test_aa4_suite_offline.py already works around"

patterns-established:
  - "A module-count governance pin (test_every_shipped_demo1a_module_is_reached_by_the_scanner) is expected to go stale the moment a plan ships a new demo1a_*.py module, and widening it in the same plan is the correct response, not a deviation to avoid"

requirements-completed: [ACQUIRE-02]

# Metrics
duration: ~120min (including a governed DEMO-0 background run at 2082.78s and two governed full demo1a-glob background runs at 1410.84s and 1379.94s)
completed: 2026-09-20
---

# Phase 24 Plan 04: Platform Evidence Provider Summary

**A re-implemented (never imported), demo1a-namespace, transport-agnostic platform-evidence provider seam serving exactly the approved profile's two `EMS_PLATFORM_EVIDENCE` controls from two authored, recorded-response fixtures, proven by two independent no-network controls that each name only the channel they cover.**

## Performance

- **Duration:** ~120 min (three governed background test runs accounted for most of the wall-clock
  time: the DEMO-0 discovery set plus the portfolio claim gate, 2082.78s; the full `demo1a` glob
  before the deviation fix, 1410.84s; the same glob re-run after the fix, 1379.94s)
- **Tasks:** 3 (all autonomous, TDD)
- **Files created:** 4 (the provider module, its test file, two recorded-response fixtures)
- **Files modified:** 2 (the phase's append-only RED ledger, one deviation fix)

## Accomplishments

- `src/hayes_verify/demo1a_platform_evidence_provider.py` exists: `PLATFORM_FIXTURE_DIR`,
  `PLATFORM_FIXTURE_GLOB`, `FIXTURE_SOURCE_PREFIX`, `PLATFORM_EVIDENCE_SOURCE_CLASS`,
  `PLATFORM_ACQUISITION_METHOD`, `PLATFORM_EVIDENCE_RECORD_ID_START`,
  `PlatformFixturePathOutsideDirectoryError`, `_require_in_fixture_dir`,
  `build_platform_evidence_record`, `PlatformEvidenceSource` and `CAPABILITY_CONTROL_GATES`.
  Imports only `__future__`, `hashlib`, `json`, `pathlib` and `typing` -- measured by an
  import-closure test, not merely asserted.
- Never imports the earlier AA4-namespace fixture-evidence provider or its neighbouring contract
  module (D24-02): a source-level grep for either module's literal name over this file returns
  nothing, including inside the docstring, which paraphrases the reference material instead of
  naming it.
- Two committed, authored recorded-response fixtures
  (`tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json`,
  `..._ems_ctrl_042.json`) correspond to exactly the approved profile's two controls whose
  `evidence_source_classes` is `["EMS_PLATFORM_EVIDENCE"]` -- `EMS-CTRL-022` and `EMS-CTRL-042` --
  derived from the profile through `demo1a_profile_approval_gate.load_approved_profile` rather than
  retyped, so a fixture that stops corresponding to a platform control is red. Neither fixture
  carries a token, key, credential, bearer string, URL or hostname; the credential sweep (29
  passed) reaches the new directory and both files pass.
- `PlatformEvidenceSource()` returns two schema-valid evidence records (`EV-1001`, `EV-1002`, in
  sorted fixture order), each validated against the frozen `$defs/evidence_record` shape through
  `demo1a_contracts.definition_errors`, each carrying the `fixture:` source marker.
- Every `__call__` this module declares takes only `self`, proven by
  `test_every_platform_seam_call_signature_is_zero_argument` with a planted one-argument leg that
  the identical computation reports. A fixture path outside the bound directory is refused with a
  named error; the same call bound to the file's own directory succeeds. A wrong-but-well-formed
  `declared_content_sha256` planted on a copy of a committed fixture is proven never read: the
  produced `content_sha256` is the test's own recomputation, and the two values are proven to
  differ. An unparseable fixture is classified through `read_error`, never raised.
- Two independent, non-overlapping no-network proofs exist. The import-closure proof
  (`test_the_platform_provider_import_closure_carries_no_network_capable_import`) reuses
  `test_aa4_launcher_purity.import_closure` by basename -- proven the same object, not a local
  copy, by `test_the_purity_analyser_is_the_launcher_gates_analyser` -- with its own leg planting a
  network import in a throwaway module under `tmp_path`. The socket-block proof
  (`test_the_platform_provider_acquires_under_the_network_block`) is backed by
  `test_the_network_block_is_installed_in_this_run`, itself proven non-vacuous by failing when run
  without `-p tests.aa4_suite_netblock`. Neither test's docstring, nor this plan's threat model,
  claims that either proof alone establishes "no network call is possible."
- All DEMO-0 discovery tests plus the portfolio claim gate pass with the new module present:
  **1133 passed** -- the plan's own stated baseline, matched exactly.
- The full `tests/test_demo1a_*.py` glob reads **1188 passed, 0 failed** after this plan's own
  deviation fix (see Deviations below); the credential sweep and the carried-debt lint regression
  gate both read exactly as the plan's `<verification>` section states (29 passed;
  1 failed / 7 passed, the one failure pre-existing in `src/hayes_verify/demo1a_reconciliation.py`,
  outside this plan's scope).

## Task Commits

Each task was committed atomically:

1. **Task 1: The recorded-response fixtures and the impure platform provider module** - `5496f91e3e` (test)
2. **Task 2: The capability controls -- zero-argument seams, directory confinement, recomputed digests** - `0256e599c4` (feat)
3. **Task 3: Both no-network proofs, each named for the channel it actually covers** - `4fabc311ed` (test)

**Deviation fix commit** (found during this plan's own overall `<verification>` step, not part of
any single task's own scope): `aac00c5deb` (fix)

## Files Created/Modified

- `src/hayes_verify/demo1a_platform_evidence_provider.py` (new) - the platform-evidence provider
  seam: `PlatformEvidenceSource`, `build_platform_evidence_record`,
  `PlatformFixturePathOutsideDirectoryError`, `CAPABILITY_CONTROL_GATES`. Reaches no capability
  beyond the local filesystem.
- `tests/test_demo1a_platform_evidence_provider.py` (new) - thirteen named tests across the three
  tasks, covering the fixture/profile correspondence, the positive acquisition path, three
  capability controls plus a read-failure classification test, and both no-network proofs with
  their legs.
- `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json` (new) and
  `..._ems_ctrl_042.json` (new) - the two committed, authored recorded-response fixtures, each
  carrying a `$comment` disclosing it is authored rather than live-captured and that its
  `declared_content_sha256` field is for human inspection only.
- `tests/test_demo1a_phase_governance.py` (modified, deviation fix) - the shipped-module count pin
  widened from 12 to 13, `demo1a_platform_evidence_provider.py` added to `expected_modules`, the
  docstring's provenance note extended.
- `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md` (append-only)
  - three new dated sections, one per task; deleted-lines column `0` on every commit's diff.

## Decisions Made

- The module's own docstring paraphrases the reference AA4-namespace provider's shape rather than
  naming it, because D24-02's own acceptance command requires a literal-string search over this
  file's source to find nothing -- prose describing "the earlier fixture-evidence provider" without
  its module name satisfies both the intent and the letter of the check.
- `test_the_network_block_is_installed_in_this_run` catches `OSError`, not the precise
  `NetworkAccessBlockedError`, because the block active under `-p tests.aa4_suite_netblock` was
  installed by the plugin's own module identity, whose exception class is a distinct object from
  the one this file's bare `import aa4_suite_netblock` binds -- discovered as a genuine failure
  while writing this task (see Deviations below), resolved by following
  `tests/test_aa4_suite_offline.py`'s own precedent for this exact situation.
- `CAPABILITY_CONTROL_GATES` pairs exactly three entries (the zero-argument seam check, the
  directory-confinement check, the never-trust-the-digest check); the read-failure classification
  control is deliberately not a fourth entry, since it is a correctness property of `__call__` as a
  whole rather than a capability boundary owned by one named function or class.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] A wrong exception class caught against the already-installed network block**
- **Found during:** Task 3, writing `test_the_network_block_is_installed_in_this_run`.
- **Issue:** The test initially caught the precise `aa4_suite_netblock.NetworkAccessBlockedError`
  and failed even with `-p tests.aa4_suite_netblock` loaded: the block active in that run was
  installed by the plugin's own module identity (`tests.aa4_suite_netblock`), whose exception class
  is a distinct object from the one this file's bare import binds, even though both are defined
  identically -- exactly the CR-G03 identity split `tests/aa4_suite_netblock.py`'s own docstring
  names.
- **Fix:** Catch `OSError` (the base class `NetworkAccessBlockedError` subclasses) instead, matching
  `tests/test_aa4_suite_offline.py`'s own precedent for exercising an already-installed block under
  a different module identity than the one that installed it.
- **Files modified:** `tests/test_demo1a_platform_evidence_provider.py`
- **Verification:** the full test file, 13 passed.
- **Committed in:** `4fabc311ed` (Task 3 commit -- found and fixed before the task's own commit, not
  a separate correction)

**2. [Rule 1 - Bug] A stale shipped-module-count pin, directly caused by this plan's own new module**
- **Found during:** This plan's own overall `<verification>` step 2, the full
  `tests/test_demo1a_*.py` glob (backgrounded, 1410.84s, `1 failed, 1187 passed`).
- **Issue:** `tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`
  hardcoded the count of shipped `src/hayes_verify/demo1a_*.py` modules at 12 and named them in an
  `expected_modules` set. Task 1 of this plan shipped a thirteenth
  (`demo1a_platform_evidence_provider.py`), so the pin was stale the moment that module landed --
  the same defect class, same fix shape, as plan 24-03's own module-count deviation fix
  (`4502b17708`).
- **Fix:** Added `demo1a_platform_evidence_provider.py` to `expected_modules`, raised the count
  assertion from 12 to 13, and extended the docstring's provenance note to name this plan's
  addition.
- **Files modified:** `tests/test_demo1a_phase_governance.py`
- **Verification:** `tests/test_demo1a_phase_governance.py` alone, 8 passed. The full
  `tests/test_demo1a_*.py` glob re-run after the fix read `1188 passed, 0 failed`.
- **Committed in:** `aac00c5deb`

---

**Total deviations:** 2 auto-fixed (both Rule 1). The first was caught and corrected inside Task 3's
own RED/GREEN cycle before that task's commit; the second is a direct, mechanical consequence of
shipping a thirteenth module, exactly what the fixed test's own docstring anticipates.
**Impact on plan:** Both fixes were necessary and in-scope. No plan behaviour beyond the two
affected files was touched.

## Issues Encountered

- The module-identity split documented in `tests/aa4_suite_netblock.py`'s own docstring (CR-G03) is
  real and was hit directly while writing Task 3, not merely read about -- see Deviation 1 above.
- Three governed background test runs were required by this plan's own `<verification>` section and
  CLAUDE.md's pytest-hygiene rules (background anything over ~60s, read the runner's own summary
  line, one process at a time): the DEMO-0 discovery set plus the portfolio claim gate (2082.78s,
  1133 passed, matching the plan's own stated baseline exactly), the full `demo1a` glob before the
  deviation fix (1410.84s, 1 failed / 1187 passed), and the same glob re-run after the fix (1379.94s,
  1188 passed, 0 failed).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- ACQUIRE-02 is satisfied and measured: platform evidence for exactly the approved profile's two
  `EMS_PLATFORM_EVIDENCE` controls is acquired only from authored, recorded fixture responses behind
  a zero-argument seam, with a digest recomputed rather than trusted and two independent,
  non-overlapping no-network proofs.
- `CAPABILITY_CONTROL_GATES` on the new module and the `test_every_declared_capability_control_names_a_gate_that_exists`
  test are ready for a later plan to extend if a further capability control is added to this
  provider -- unlikely within D24-06's bound scope, but the shape is in place.
- Every `mitigate` row this plan's threat model names is backed by a test or command confirmed to
  exist and pass in the tree at plan end (spot-checked directly, not merely cited): T-24-41,
  T-24-42, T-24-43, T-24-44, T-24-45, T-24-47, T-24-48, T-24-50 and T-24-55's named tests all exist
  and pass in `tests/test_demo1a_platform_evidence_provider.py`; T-24-46's named credential-sweep
  test exists and passes; T-24-49's and T-24-53's named grep/diff commands both return the required
  result; T-24-51's boundary-sweep predicates both return `False` against this module's source;
  T-24-52's DEMO-0 discovery run passed at the plan's own stated baseline; T-24-54's porcelain count
  read `265` after every commit in this plan.

---
*Phase: 24-target-resolution-fixture-acquisition*
*Completed: 2026-09-20*

## Self-Check: PASSED

All claimed files found on disk; all four claimed commit hashes found in `git log --oneline --all`.

- FOUND: `src/hayes_verify/demo1a_platform_evidence_provider.py`
- FOUND: `tests/test_demo1a_platform_evidence_provider.py`
- FOUND: `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json`
- FOUND: `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_042.json`
- FOUND: `tests/test_demo1a_phase_governance.py`
- FOUND: `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md`
- FOUND: `5496f91e3e`
- FOUND: `0256e599c4`
- FOUND: `4fabc311ed`
- FOUND: `aac00c5deb`
