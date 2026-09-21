---
phase: 24-target-resolution-fixture-acquisition
plan: 08
subsystem: testing
tags: [refusal-chain, reachability, load-bearing-leg, credential-sweep, fixture-coverage, demo1a, acquire-03, acquire-04, claude-md-threat-rule]

# Dependency graph
requires:
  - phase: 24-target-resolution-fixture-acquisition
    plan: 02
    provides: "tests/test_demo1a_phase24_governance.py, the document sweep this plan extends with ACQUIRE-04's fixture-coverage tests"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 03
    provides: "tests/fixtures/demo1a/target_repositories, the first of the two declared fixture directories, and TARGET_RESOLUTION_REFUSAL_CODES"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 04
    provides: "tests/fixtures/demo1a/platform, the second declared fixture directory and its two recorded responses"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 07
    provides: "src/hayes_verify/demo1a_evidence_acquisition.py -- ACQUISITION_REFUSAL_CODES, _ACQUISITION_CHECKS and the _real_seams composition every driver here degrades"
provides:
  - "tests/test_demo1a_evidence_acquisition.py: eighteen new tests -- seven named drivers, one per declared acquisition refusal code, the reachability sweep comparing the collected set against set(ACQUISITION_REFUSAL_CODES), seven load-bearing legs, the chain leg, the reason-list agreement test and the check-entry test"
  - "tests/test_demo1a_phase24_governance.py: six new tests -- ACQUIRE-04's named fixture-coverage test, its gitignored-directory leg, the fixture credential scan and its planted-token leg, the helper-identity pin, and T-24-113's enforcing check"
  - "ACQUIRE-03's refusal half closed: a package containing unmarked evidence is refused, proven in both directions and with a leg that fires"
  - "ACQUIRE-04 closed entirely: a named test proves the credential sweep reaches every file in both Phase 24 fixture directories, and a named test proves no recorded fixture carries credential material"
  - "Every one of the seven declared acquisition codes measured individually reachable and individually load-bearing, with the before/after table recorded in the phase RED ledger"
affects: ["25"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A driver per declared code, defined at module level and shared by its own named test and its own leg, so a leg and the test it is the leg for can never be about different degradations"
    - "A leg asserts a *named* follow-on answer -- a state and a reason -- rather than mere inequality, so it cannot pass because an unrelated failure moved the result"
    - "A coverage claim over a directory is proved by the sweep's own imported surface function plus a planted file in a gitignored sibling location, so the asymmetry is measured on one run rather than argued"
    - "A source-reading assertion reads through `inspect.getsource` of the function under test, never the whole file, when the assertion itself carries the literal being searched for"
    - "A plan's stated fact about the tree is measured before it is written into a test, and a measurement that contradicts it is recorded as the finding rather than worked around silently"

key-files:
  created: []
  modified:
    - tests/test_demo1a_evidence_acquisition.py
    - tests/test_demo1a_phase24_governance.py
    - .planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md
    - .planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md

key-decisions:
  - "`git check-ignore -q generated` exits 1 in this tree, not 0 as the plan's acceptance criterion states, because check-ignore consults the index and generated/ holds 26 tracked files; the helper passes --no-index, which asks the question the leg is actually about"
  - "The plan's assertion that no member of _scanned_surface() begins generated/ is false -- all 26 of those tracked paths are in the surface -- so the leg asserts the true statement instead: every scanned entry under an ignored prefix is there by virtue of being tracked, and the untracked half returns nothing under either prefix"
  - "The leg is strengthened beyond the plan's no-planting form with a file written under the gitignored in-repo basetemp, absent from the surface on the same run that finds all three fixture files present -- one function, two placements, opposite answers"
  - "_seams_with builds each composition under its own numbered child of tmp_path rather than relaxing plan 24-07's _real_seams to exist_ok=True, which would let two compositions silently share one throwaway repository"
  - "T-24-113 was dispositioned mitigate with no named enforcing check; rather than leave the plan's own register in the shape CLAUDE.md forbids, the check was written"

patterns-established:
  - "Every mitigate row of the plan under execution is audited against the tree by the executor, in full rather than by sample, and a row describing a shape instead of naming a check is closed by writing the check"
  - "When a driving test is written against a control that already shipped, the RED ledger says so plainly and points at the leg that carries the real negative evidence, rather than presenting a first-run green as a RED"

requirements-completed: [ACQUIRE-03, ACQUIRE-04]

# Metrics
duration: ~75min (four task commits spanning 00:57 to 01:37 local, plus a 22m44s backgrounded demo1a glob)
completed: 2026-09-21
---

# Phase 24 Plan 08: Acquisition Reachability and ACQUIRE-04 Summary

**All seven declared acquisition refusal codes measured individually reachable and individually load-bearing -- the before/after table taken independently of the test runner -- ACQUIRE-03's unmarked-evidence refusal proven in both directions, and ACQUIRE-04 closed by a named test that the credential sweep reaches every file in both Phase 24 fixture directories, whose leg plants a file under the gitignored in-repo basetemp and finds it absent from the same surface derivation that finds all three fixtures present.**

## Performance

- **Duration:** ~75 min (four task commits at 00:57, 01:02, 01:08 and 01:37 local on 2026-09-21;
  the wall clock is dominated by one backgrounded `tests/test_demo1a_*.py` glob at 1364.69s)
- **Tasks:** 3 of 3, each committed atomically, plus one deviation commit
- **Files created:** 0
- **Files modified:** 4
- **Tests added:** 24 (8 + 10 + 5 + 1)

## Accomplishments

- **Every one of the seven declared acquisition refusal codes has a named driving test**, each
  degrading exactly one seam of plan 24-07's real four-seam composition and leaving the rest real,
  so the code it produces is produced by that degradation and not by a broken neighbour.
- **`test_each_declared_acquisition_code_is_individually_reachable`** compares the collected code
  set against `set(ACQUISITION_REFUSAL_CODES)` -- the module's own derived declaration, never a
  retyped list -- and asserts no two drivers return the same code. A code added to the chain with
  no driver fails it on the next run.
- **Every one of the seven, and the chain tuple itself, has a leg that fires when the control is
  removed.** The before/after was measured independently of the test runner and is recorded in the
  RED ledger. Two consequences are worth naming: with the fixture-marker check neutralised the
  acquisition hands **five** records downstream, one of them sourced `live:platform/response`;
  with the repository-seam check neutralised it succeeds while returning **two** records instead
  of six -- a seam that never answered becoming a silently smaller acquisition rather than a
  refusal.
- **ACQUIRE-03's refusal is proven in both directions.** The unmarked record and the marked one
  differ in exactly one key -- asserted, not assumed -- the marked one validates clean against the
  frozen `$defs/evidence_record` and the unmarked one does not, the first is refused with
  `EVIDENCE_RECORD_NOT_FIXTURE_MARKED` and the second is acquired.
- **ACQUIRE-04 has its named test, not an argument.** Every file under both declared fixture
  directories appears in the credential sweep's own `_scanned_surface()`; the three-file count is
  pinned so a deletion is visible; no fixture carries credential material, measured through the
  sweep's own `_is_offender`; and both claims have legs that fire.
- **The detectors are imported, never reimplemented**, and
  `test_the_credential_sweep_helpers_are_the_suite_sweeps_own` asserts object identity on all five
  imported helpers, so a future local copy fails loudly instead of substituting weaker detectors.
- **Two of the plan's own stated facts about this tree were measured false before either was
  written into a test**, and the true statements were asserted instead. Both are recorded in the
  ledger with the measurements.
- **The plan's own threat register was audited in full, not sampled**, and its one `mitigate` row
  that named no enforcing check now has one.
- `src/hayes_verify/demo1a_evidence_acquisition.py` is byte-unchanged; so is the whole of `src/`.

## Task Commits

1. **Task 1: drive every declared acquisition refusal code, including ACQUIRE-03's** --
   `9b4fa7a350` (test)
2. **Task 2: a load-bearing leg for every acquisition code, and for the chain** -- `399ee30697`
   (test)
3. **Task 3: ACQUIRE-04's named fixture-coverage tests and their legs** -- `52b0b872b5` (test)
4. **Deviation: name T-24-113's enforcing check instead of describing a shape** -- `a87ec3e02c`
   (test)

Each commit enumerated its files explicitly. `git show --name-status` was audited after each and
showed no deletion and no unrelated path. `git status --porcelain` piped to a line count read
`265` -- this phase's baseline -- after every one of the four.

## Files Created/Modified

- `tests/test_demo1a_evidence_acquisition.py` (modified) -- eighteen new tests across Tasks 1 and
  2, plus the `_stub_seam` / `_raising_seam` / `_seams_with` / `_well_formed_record` /
  `_platform_envelope` helpers, the seven module-level drivers and the
  `_ACQUISITION_CODE_DRIVERS` table. 14 tests before, 32 after.
- `tests/test_demo1a_phase24_governance.py` (modified) -- `PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES`,
  `PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT`, the hardened `_git_check_ignore` helper and six new
  tests; module docstring rewritten to state its three scopes and ACQUIRE-04's limit. 8 tests
  before, 14 after.
- `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md` (modified) --
  four new dated sections. `git diff --numstat` deleted-lines column `0` on each of the four
  commits (51/0, 53/0, 59/0, 35/0): append-only, as the standing constraint requires.
- `.planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md` (modified) --
  item 5 added, 38 lines, deleted-lines column `0`.

## Requirement coverage: which named check closes each

Every requirement this phase carries, with a check that exists in the tree now. Names were read
from the test files, not recalled.

| Requirement | Named check(s) that close it | Where |
|---|---|---|
| **TARGET-01** | `test_a_short_commit_sha_is_refused_before_any_git_call`, `test_an_unregistered_repository_name_is_refused`, `test_a_substituted_repository_is_refused`, `test_a_missing_object_is_refused`, `test_a_moved_identity_ref_is_refused`, `test_each_declared_code_is_individually_reachable`, and the five `test_the_*_refusal_is_load_bearing` legs | `tests/test_demo1a_target_resolution.py` (plans 24-03, 24-05) |
| **TARGET-02** | `test_the_three_pinned_allowlists_are_byte_unchanged` with `test_the_byte_unchanged_pin_fires_on_a_planted_revision` and `test_the_pin_revision_is_an_ancestor_of_head`; `test_the_target_resolver_declares_no_verb_allowlist_of_its_own` and `test_the_target_resolver_reaches_subprocess_only_through_the_four_verb_reader` under D24-07's reuse reading | `tests/test_demo1a_target_allowlist_pins.py` (plan 24-01) |
| **ACQUIRE-01** | `test_the_seam_returns_one_record_per_declared_evidence_path`, `test_the_provider_reads_the_contracted_commit_and_not_the_working_tree`, `test_the_record_digest_is_recomputed_from_the_blob_bytes`, `test_the_acquisition_writes_nothing_to_the_fixture_repository`; `test_the_composed_acquisition_returns_every_fixture_marked_record` and `test_the_four_other_class_controls_have_no_acquisition_attempted` for D24-06's two-class scope | `tests/test_demo1a_repository_evidence_provider.py` (24-06), `tests/test_demo1a_evidence_acquisition.py` (24-07) |
| **ACQUIRE-02** | `test_the_seam_returns_one_record_per_committed_fixture`, `test_a_fixture_path_outside_the_bound_directory_is_refused`, `test_the_platform_provider_import_closure_carries_no_network_capable_import` with `test_the_import_closure_check_fires_on_a_planted_network_import`, `test_the_network_block_is_installed_in_this_run`, `test_the_platform_provider_acquires_under_the_network_block` | `tests/test_demo1a_platform_evidence_provider.py` (plan 24-04) |
| **ACQUIRE-03** | **Provenance half:** `test_the_composed_acquisition_returns_every_fixture_marked_record` (24-07) and `test_the_record_digest_is_recomputed_from_the_blob_bytes` (24-06). **Refusal half, this plan:** `test_an_unmarked_evidence_record_refuses_the_acquisition`, `test_a_malformed_evidence_record_refuses_the_acquisition`, `test_two_records_sharing_an_identifier_refuse_the_acquisition`, `test_each_declared_acquisition_code_is_individually_reachable`, and the seven `test_the_<code>_check_is_load_bearing` legs plus `test_the_declared_acquisition_chain_is_load_bearing` | `tests/test_demo1a_evidence_acquisition.py` |
| **ACQUIRE-04** | **This plan:** `test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory` with `test_the_fixture_coverage_check_would_miss_a_gitignored_directory`; `test_no_phase_twenty_four_fixture_carries_credential_material` with `test_the_fixture_credential_scan_fires_on_a_planted_token`; `test_the_credential_sweep_helpers_are_the_suite_sweeps_own`. Beside them, the repository-wide `test_no_real_credential_or_key_material_in_the_repository` | `tests/test_demo1a_phase24_governance.py`, `tests/test_aa4_suite_credential_sweep.py` |

`.planning/REQUIREMENTS.md` is deliberately untouched and its six boxes are unticked -- the
orchestrator ticks requirements by hand with a written derivation, and doing it here would stale
the phase's verification digest.

## Verification, as measured in this run

Every figure below was measured in this session. A check not run is named as not run.

| Check | Result |
|---|---|
| `tests/test_demo1a_evidence_acquisition.py` alone, plugin loaded | `32 passed in 97.18s`, no failure and no skip |
| The reachability sweep selected alone | `1 passed, 21 deselected in 13.60s` |
| Both this plan's files together (plan verification step 1) | `45 passed in 94.43s (0:01:34)`, no failure and no skip |
| `tests/test_demo1a_phase24_governance.py` with `tests/test_demo1a_phase_governance.py`, after the T-24-113 addendum | `22 passed in 12.08s` |
| The T-24-113 check selected alone | `1 passed, 13 deselected in 0.09s` |
| `tests/test_aa4_suite_credential_sweep.py` alone (**ACQUIRE-04**) | `29 passed in 1.21s` -- unchanged from dispatch, green with this phase's fixtures and this plan's files in its surface |
| `tests/test_aa4_suite_offline.py` beside it | the pair read `57 passed in 46.88s`; run because Task 3 adds `import subprocess` to a test file, and no `demo1a` path is on that sweep's derived surface, so nothing needed widening |
| `tests/test_demo1a_profile_boundaries.py` | `23 passed in 3.33s` |
| `tests/test_lint_line_length_regression.py` | `1 failed, 7 passed in 2.11s` -- the phase's stated carried-debt baseline, unchanged in count; the failure read in full, see deviation 3 and deferred item 5 |
| `ruff check` over both edited test files | `All checks passed!` on each |
| `git diff --quiet HEAD -- src/hayes_verify/demo1a_evidence_acquisition.py` | exit `0` after every task |
| `git diff --quiet 6fcee920e1 -- src/` | exit `0` -- the whole of `src/` is byte-unchanged since dispatch |
| `git diff --quiet b2abf6084a -- aa4_git_object_provider.py stream_git_object_provider.py demo0_git_reader.py` | exit `0` (ROADMAP criterion 2) |
| `.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md` | `git diff --quiet` exit `0` on each; untouched |
| `git status --porcelain` piped to a line count | `265` after each of the four commits |
| Raw bytes of all four edited files | CR `0`, NUL `0` on each, compared in Python on raw bytes rather than through a CR-stripping tool |
| Full `tests/test_demo1a_*.py` glob (backgrounded, alone) | see below |
| Full DEMO-0 set plus the portfolio claim gate | **NOT RUN** -- see below |
| Full suite | **NOT RUN** -- the plan schedules it before `/gsd-verify-work`, which the orchestrator owns |

### The demo1a glob, and what its figure does and does not establish

Measured in this run, backgrounded and alone with no other runner process live:
**`12 failed, 1100 passed, 151 errors in 1364.69s (0:22:44)`.**

Plan 24-07 measured `12 failed, 1077 passed, 151 errors` at the same 36-file glob. The passed count
has risen by exactly **23** -- this plan's first twenty-three tests -- and the failed and error
counts are unchanged. The twenty-fourth test, T-24-113's addendum, was written after this run's
collection and is therefore *not* in the 1100; its own two figures are in the table above.

Not one of the 163 reported failures or errors names either file this plan edits: a count over the
run's own `FAILED`/`ERROR` lines returns `0` for `tests/test_demo1a_evidence_acquisition.py` and
`0` for `tests/test_demo1a_phase24_governance.py`. They fall in exactly the six files
`deferred-items.md` item 4 names, in exactly its proportions:

    ERROR tests/test_demo1a_reconciliation.py                  84
    ERROR tests/test_demo1a_adoption_manifest.py               23
    ERROR tests/test_demo1a_capability_figures.py              21
    ERROR tests/test_demo1a_demo0_byte_unchanged.py            17
    ERROR tests/test_demo1a_readonly_proof.py                   6
    FAILED tests/test_demo1a_reconciliation_mutation_kills.py   9
    FAILED tests/test_demo1a_reconciliation_markdown.py         2
    FAILED tests/test_demo1a_reconciliation.py                  1

That is item 4: `demo1a_readonly_proof.parse_reflog_line` treats a tab-less reflog line as
malformed while git itself omits the tab when a ref update carries no message. It is a latent
Phase 20/21 defect the developer has ruled DEFERRED. **The 1188-passed baseline plan 24-04 recorded
was not reproduced and is not claimed.** Nothing in `src/hayes_verify/demo1a_readonly_proof.py` was
touched, and nothing under `.git/logs/` was read for repair or written to at any point.

### Why the DEMO-0 set was not run, stated rather than implied

The plan's verification step 3 (`tests/test_demo0_*.py` plus the portfolio claim gate, baseline
1133) exists because D24-01's banned discovery tokens are matched against the **content of
`src/hayes_verify` modules**, so a new shipped module can silently reclassify an AUTH-04 component
-- the Phase 15 collision is the precedent. This plan ships no module: constraint 12 forbids one,
and `git diff --quiet 6fcee920e1 -- src/` exits `0`, so the entire `src/` tree is byte-identical to
the dispatch HEAD that plan 24-07 measured `1133 passed` against. The set was therefore not re-run,
and it is recorded here as NOT RUN with that reason rather than reported as green.

## Threat coverage, as it stands at plan end

Every row of `24-08-PLAN.md`'s register, audited in full against the tree rather than sampled.

| Threat | Disposition | Enforcing check, as it exists now |
|---|---|---|
| T-24-102 | mitigate | `test_each_declared_acquisition_code_is_individually_reachable`, comparing against `set(ACQUISITION_REFUSAL_CODES)` and asserting no two drivers return the same code; measured `rows measured: 7` |
| T-24-103 | mitigate | The seven `test_the_<code>_check_is_load_bearing` legs plus `test_the_declared_acquisition_chain_is_load_bearing`, which rebinds `_ACQUISITION_CHECKS` to a single pair and asserts **both** that the dropped position stops refusing and that the surviving one still does |
| T-24-104 | mitigate | `test_an_unmarked_evidence_record_refuses_the_acquisition` (both directions, one-key difference asserted, schema validation of each half) and `test_the_evidence_record_not_fixture_marked_check_is_load_bearing` |
| T-24-105 | mitigate | `test_a_malformed_evidence_record_refuses_the_acquisition` -- the missing-field, sixty-three-character and uppercase-digit cases, plus a sweep over every member of `EVIDENCE_RECORD_REQUIRED_FIELDS` -- and `test_the_evidence_record_malformed_check_is_load_bearing` |
| T-24-106 | mitigate | `test_two_records_sharing_an_identifier_refuse_the_acquisition` (both directions) and `test_the_evidence_record_id_not_unique_check_is_load_bearing` |
| T-24-107 | mitigate | `test_the_reason_list_and_the_primary_reason_agree` (`primary_reason == reasons[0]`, both codes in chain order by declared index) and `test_every_check_entry_records_its_predicate_answer`, asserted over an acquired result and a refused one |
| T-24-108 | mitigate | `test_no_phase_twenty_four_fixture_carries_credential_material` with `test_the_fixture_credential_scan_fires_on_a_planted_token`; the repository-wide `test_no_real_credential_or_key_material_in_the_repository` run as this plan's own verification, `29 passed` |
| T-24-109 | mitigate | `test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory` with `test_the_fixture_coverage_check_would_miss_a_gitignored_directory` -- see deviation 2 for the two arms the plan specified that measured false and what replaced them |
| T-24-110 | mitigate | `test_the_credential_sweep_helpers_are_the_suite_sweeps_own`, object identity on all five imported helpers; the identity probe printed `True True` |
| T-24-111 | mitigate | The planted token is written only under `tmp_path`; `test_the_fixture_coverage_check_would_miss_a_gitignored_directory` now *plants a file there and asserts it is absent from `_scanned_surface()`*, which is stronger than the plan's assertion that the exclusion exists. `--basetemp` was never passed |
| T-24-112 | mitigate | `git diff --quiet HEAD -- src/hayes_verify/demo1a_evidence_acquisition.py` exits `0` after every task, and `git diff --quiet 6fcee920e1 -- src/` exits `0` for the whole tree |
| T-24-113 | mitigate | **Was a description of a shape, naming no check.** Now `test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection` -- see deviation 4 |
| T-24-114 | mitigate | Every command in this plan spelled `./.venv/Scripts/python.exe`; `test_no_phase_twenty_four_document_invokes_an_unbound_interpreter` green after every ledger append and after this SUMMARY existed; porcelain `265` after each commit; no `git clean`, `reset`, `stash`, `checkout --` or `restore` was run at any point |
| T-24-115 | accept | The fixture-coverage test reuses `_scanned_surface()` rather than adding a second repository walk, and its `rglob` covers two directories holding three files. Cost accepted, as the row states |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] `_real_seams` cannot be called twice against one `tmp_path`**

- **Found during:** Task 1.
- **Issue:** `_real_seams` (plan 24-07) reaches `_init_throwaway`, which does a bare
  `repo.mkdir()` with no `exist_ok`. Every plan 24-07 test called it once; every driver here
  composes at least one acquisition and the reachability sweep composes seven. The first run read
  `7 failed, 15 passed in 27.06s`, every failure a `FileExistsError` on
  `.pytest-temp/<test>/demo1a-fixture-repository`.
- **Fix:** `_seams_with` builds under its own numbered child of `tmp_path` (`seam-build-N`, from a
  per-process `itertools.count`) and calls `_real_seams` there. `_real_seams` itself is untouched;
  relaxing it to `exist_ok=True` would let two compositions silently share one throwaway
  repository, which is a worse defect than the one it would hide.
- **Files modified:** `tests/test_demo1a_evidence_acquisition.py`.
- **Verification:** `22 passed in 64.03s` after the fix;
  `git diff --quiet HEAD -- src/hayes_verify/demo1a_evidence_acquisition.py` exits `0`.
- **Committed in:** `9b4fa7a350`.

**2. [Rule 1 - Bug] Two of the plan's stated facts about this tree are false, and the leg it
specifies would have failed**

- **Found during:** Task 3, by measuring both before writing either into a test.
- **Issue:** (a) The acceptance criterion "`git check-ignore -q generated` exits `0`" is wrong:
  measured, it exits **`1`**, because `check-ignore` consults the index unless told not to and
  reports a tracked path as not ignored, and `generated/` holds 26 tracked files. With
  `--no-index` it exits `0`. (b) The action text requires asserting "no member of
  `_scanned_surface()` begins `generated/` or `evidence/`". Measured through the sweep's own
  functions: surface size 1926, **26** entries under those prefixes, all 26 tracked, 0
  untracked-only. Ignoring a directory does not remove already-committed content from a surface
  whose first half is `git ls-files`.
- **Fix:** The helper passes `--no-index`, with the measurement recorded in its docstring, because
  the question the leg asks is about the ignore *rules* -- which are what
  `git ls-files --others --exclude-standard` applies to an untracked fixture. The false assertion
  is replaced by the true one the claim actually needs: the untracked half returns nothing under
  either prefix, and every scanned entry under an ignored prefix is there by virtue of being
  tracked. The leg is then strengthened past what the plan asked for: a file is planted under
  `tmp_path` -- inside `pyproject.toml`'s fixed, `.gitignore:9`-excluded `.pytest-temp` basetemp,
  inside this repository -- and asserted absent from `_scanned_surface()` on the same run that
  finds all three declared fixture files present. One function, two placements, opposite answers.
  The other two criteria on the same line hold as written: both fixture directories exit non-zero.
- **Files modified:** `tests/test_demo1a_phase24_governance.py`.
- **Verification:** `13 passed in 1.16s` on that file; both measurements are in the ledger with
  their commands.
- **Committed in:** `52b0b872b5`.

**3. [Rule 1 - Bug] The lint gate's carve-out drift is partly plan 24-07's, and 24-07's SUMMARY
says otherwise**

- **Found during:** Task 2 verification.
- **Issue:** `tests/test_lint_line_length_regression.py` reads the stated baseline
  `1 failed, 7 passed`, but its failure names **three** arrived carve-outs, two of them lines 405
  and 418 of the `6fcee920e1` blob of `tests/test_demo1a_evidence_acquisition.py` -- plan 24-07's
  own docstrings. That plan's SUMMARY attributes the failure solely to
  `src/hayes_verify/demo1a_reconciliation.py`, "outside this plan's surface". The count it reported
  was right; the cause it named was not the whole cause.
- **Fix:** Logged as deferred item 5 rather than fixed. The repair needs an edit to the pinned
  identity set in `tests/test_lint_line_length_regression.py`, which is in no Phase 24 plan's
  `files_modified`, and the two lines are 24-07's. Measured both ways: the over-length line set is
  identical in the committed blob and in the working copy after this plan's commits -- exactly
  those two lines, at 108 and 117 characters. This plan added none, and `ruff check` over both of
  its files reports `All checks passed!`, which is precisely why a ruff-clean file is not the lint
  contract.
- **Files modified:**
  `.planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md`.
- **Verification:** `git diff --numstat` on `deferred-items.md` reads `38 0`.
- **Committed in:** `52b0b872b5`.

**4. [Rule 2 - Missing critical] T-24-113 is dispositioned `mitigate` and names no enforcing
check**

- **Found during:** Post-Task-3 audit of every `mitigate` row against the tree -- in full, not by
  sample.
- **Issue:** T-24-113's Mitigation Plan cell describes a *shape* ("a fixed verb literal with an
  allowlist-rebuilt environment") and names no test, no schema constraint and no runnable command.
  Under CLAUDE.md § Threat models that is a description of an intention and must not be written --
  and this plan's entire subject is that rule. Twelve of the thirteen `mitigate` rows name a real
  check; this was the thirteenth.
- **Fix:** Added
  `test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection`, one arm per
  mechanism the row names: three flag-shaped probes must raise `ValueError` before reaching argv; a
  planted `GIT_DIR`/`GIT_WORK_TREE` must be absent from the child environment, with nothing outside
  `ALLOWED_GIT_ENV_NAMES` plus the three forced names, restored in a `finally`; and the verb
  literal read through `inspect.getsource` of the helper -- never this file's whole text, since the
  assertion carries the literal and a whole-file scan would let the arm satisfy itself -- with the
  helper's parameter list asserted to be exactly `("path",)`.
- **Files modified:** `tests/test_demo1a_phase24_governance.py`.
- **Verification:** `22 passed in 12.08s` across both governance files; the new test alone
  `1 passed, 13 deselected in 0.09s`.
- **Committed in:** `a87ec3e02c`.

---

**Total deviations:** 4 auto-fixed (1 blocking, 2 bugs, 1 missing critical).
**Impact on plan:** No scope creep, and no change to `src/`. Deviation 1 was necessary for Task 1
to be runnable at all. Deviation 2 is the plan's own leg corrected against measurement and then
strengthened -- writing it as specified would have shipped a red test, or worse, a test quietly
weakened until it passed. Deviation 3 is a correction to a prior plan's attribution, logged rather
than fixed because the repair lies outside this phase's surface. Deviation 4 applies to this plan's
own register the rule the plan exists to enforce.

## Issues Encountered

- **Writing a driving test for a control that already shipped cannot produce a RED that shows the
  control is load-bearing.** The seven drivers pass on their first run against plan 24-07's chain;
  the only genuine RED Task 1 produced was the harness failure of deviation 1. Rather than present
  a first-run green as a RED, the ledger says so plainly and points at Task 2's legs, whose
  before/after table was then measured **independently of the test runner** by a scratchpad script
  driving the test module's own drivers and the same `_neutralised` predicate, restoring each
  predicate in a `finally` and asserting the restore by object identity.
- The full `demo1a` glob was already red at dispatch for `deferred-items.md` item 4 and remains
  unusable as a pass/fail regression signal. The per-file and per-sweep runs above are what this
  plan's verification rests on; the glob is used only for its pass-count delta, which is exactly
  +23.
- The glob took 1364.69s against plan 24-07's 1169.94s in the same tree -- the known 8.5-to-30
  minute spread. It was backgrounded and run alone, with no second runner process live at any
  point, and pytest's own summary line was read from the output file rather than inferred from a
  piped exit code.
- No checkpoint was reached; this plan is autonomous and declares none.

## Not done here, deliberately

- `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched and
  byte-unchanged (`git diff --quiet` exit `0` on each). The orchestrator owns those writes for this
  phase, and no `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper was called. No
  `ACQUIRE-0x` or `TARGET-0x` box was ticked.
- `deferred-items.md` items 3 and 4 are untouched as defects; neither is this plan's to fix.
  Nothing under `.git/logs/` was read for repair or written to at any point, and
  `src/hayes_verify/demo1a_readonly_proof.py` was not edited.
- No `src/hayes_verify` module was added or edited, so the shipped-module count pin stays at 15 and
  needed no widening -- which constraint 12 names as the signal that something unexpected shipped.
- No live run, no network, no dispatch, no push, no merge, no GitHub App use (CLAUDE.md § Scope).
- The full suite and the DEMO-0 set were not run; see the verification table for each reason.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- **Phase 24's six requirements each have at least one named check in the suite**, tabulated above
  with the file each lives in. The orchestrator can tick them by hand against that table.
- **D24-01 through D24-07 are each implemented as ruled**, and nothing in this plan widens
  acquisition to a third evidence-source class, introduces a fifth git-verb allowlist, or
  introduces a banned discovery token.
- **Phase 25 must add its own fixture directory to `PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES`'s
  successor in the phase that creates it.** The repository-wide sweep covers a new fixture from its
  first commit regardless -- that is what `test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory`
  measures -- but the phase-scoped claim names only what is declared, and the module docstring says
  so rather than implying wider coverage.
- **Two items are open for whoever picks them up:** deferred item 5 (the lint carve-out identity
  set) and items 3 and 4 (the throwaway-git helper's ambient environment, and
  `parse_reflog_line`'s rejection of valid git output). Item 4 is what keeps the `demo1a` glob red
  and will keep every later plan's glob figure unusable as a pass/fail signal until it is fixed.
- The full suite has not been run in this session. The plan schedules it before
  `/gsd-verify-work`, and the orchestrator owns that step.

---
*Phase: 24-target-resolution-fixture-acquisition*
*Completed: 2026-09-21*

## Self-Check: PASSED

Every claimed file found on disk; every claimed commit hash found in `git log --oneline --all`.

- FOUND: `tests/test_demo1a_evidence_acquisition.py`
- FOUND: `tests/test_demo1a_phase24_governance.py`
- FOUND: `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md`
- FOUND: `.planning/phases/24-target-resolution-fixture-acquisition/deferred-items.md`
- FOUND: `.planning/phases/24-target-resolution-fixture-acquisition/24-08-SUMMARY.md`
- FOUND: `9b4fa7a350`
- FOUND: `399ee30697`
- FOUND: `52b0b872b5`
- FOUND: `a87ec3e02c`

Raw bytes of this file: CR `0`, NUL `0`, 408 lines -- measured in Python on the raw bytes, not
through a CR-stripping tool. `tests/test_demo1a_phase24_governance.py` was re-run against this
SUMMARY before it was committed and read `22 passed` alongside
`tests/test_demo1a_phase_governance.py`.
