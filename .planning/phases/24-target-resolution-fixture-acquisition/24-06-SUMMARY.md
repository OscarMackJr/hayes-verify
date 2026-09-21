---
phase: 24-target-resolution-fixture-acquisition
plan: 06
subsystem: testing
tags: [repository-evidence-provider, contracted-sha, blob-read, zero-argument-seam, import-closure, network-block, demo1a, acquire-01, acquire-03]

# Dependency graph
requires:
  - phase: 24-target-resolution-fixture-acquisition
    plan: 02
    provides: "the widened boundary sweeps and tests/test_demo1a_phase24_governance.py, which cover this plan's new module and documents from their first commit"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 03
    provides: "the committed fixture-repository recipe and its test-time builder (_build_fixture_repository, _recipe_entry), replayed here under tmp_path"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 04
    provides: "the counterpart platform-evidence seam whose control shape this module follows, its record-id range (1001+), and the declared network-capable module set this plan imports rather than re-declares"
provides:
  - "src/hayes_verify/demo1a_repository_evidence_provider.py: RepositoryEvidenceSource, build_repository_evidence_record, RepositoryEvidencePreconditionError, REPOSITORY_REACHED_GIT_VERBS, CAPABILITY_CONTROL_GATES -- the commit-bound repository-evidence seam for exactly the approved profile's fifteen EMS_REPOSITORY_EVIDENCE controls (D24-06)"
  - "tests/test_demo1a_repository_evidence_provider.py: the contracted-SHA-not-working-tree proof, the digest-recomputation proof in both directions, the absent-declared-path report, the zero-argument seam control and its leg, the construction-precondition control, the call-time record-id-start control, the one-reached-verb control, the write-nothing proof, the capability-gate existence test, and the three no-network controls with their legs"
  - "ACQUIRE-01 satisfied for repository evidence: every read addressed by commit, proven against a working tree made to disagree with the contracted commit"
  - "ACQUIRE-03 satisfied for this seam: every content_sha256 recomputed from the blob bytes the record names, proven in both directions"
affects: ["24-07", "24-08"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A contracted-SHA read proven operationally: the fixture repository's working tree is made to disagree with its committed content by a plain filesystem write, and the record still carries the committed digest -- a verb allowlist alone does not establish 'at the contracted SHA'"
    - "An acquisition gap reported rather than dropped: a declared evidence path absent at the contracted commit lands in missing_paths with read_error still None, never silently omitted from the record set"
    - "A per-module import allowlist declared from measurement and asserted as a subset, so the constant is a gate rather than a decoration"
    - "A withheld member of a shared network-capable set (subprocess here) is asserted still present in the closure, so the carve-out cannot outlive its reason, and is bounded by a separate, stronger control"
    - "Mutation rounds as RED evidence when a task's tests cover an already-committed implementation: one mutation at a time, the module restored byte-identically and the restore asserted"

key-files:
  created:
    - src/hayes_verify/demo1a_repository_evidence_provider.py
    - tests/test_demo1a_repository_evidence_provider.py
  modified:
    - .planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md
    - tests/test_demo1a_phase_governance.py

key-decisions:
  - "The import-closure control could not assert an empty intersection with the platform seam's declared network-capable set as the plan's Task 3 text describes: that set contains subprocess, and this module's closure reaches subprocess through the sanctioned four-verb reader. Measured: the raw intersection is exactly {'subprocess'}. The control therefore asserts a subset of this module's own declared allowlist, an empty intersection with the network-capable set less subprocess, and that subprocess is genuinely in the closure -- three assertions where the plan named one"
  - "REPOSITORY_PROVIDER_ALLOWED_IMPORTS was declared from the measured closure (adding dataclasses and hayes_verify to the plan's seven names) and asserted as a subset bound, rather than declared as the plan spelled it and left unasserted -- a declared constant with no leg that fires it is the shape 24-PATTERNS forbids"
  - "The record-id start is resolved from the module global inside __call__ rather than in __init__ (the platform seam's shape), because the plan's words are 'resolved from the module global at call time'; a mutation round proves the difference is observable"
  - "Two controls the plan did not name were added: the construction-precondition refusal (the plan declares the error class but names no test for it) and the call-time record-id-start proof (the plan pairs REPOSITORY_EVIDENCE_RECORD_ID_START with a capability gate that does not test where the value comes from)"

patterns-established:
  - "When an inherited, uncommitted draft is picked up, each part is kept only after being read and agreed against the plan, and the SUMMARY states which parts were kept and which rewritten -- provenance is a recorded answer, not an implied one"
  - "RED evidence an executor did not personally observe is removed from the append-only ledger by hand, and the removal is recorded in the ledger itself"

requirements-completed: [ACQUIRE-01, ACQUIRE-03]

# Metrics
duration: ~135min (including a governed DEMO-0 background run at 2130.87s and a governed full demo1a-glob background run)
completed: 2026-09-20
---

# Phase 24 Plan 06: Repository Evidence Provider Summary

**A commit-bound, zero-argument repository-evidence seam that reads a fixture repository's content at the contracted SHA through the four-verb reader's `cat-file` alone -- proven by making the working tree disagree with the commit and watching the record keep the committed digest -- with every digest recomputed from the bytes it names, every absent declared path reported rather than dropped, and this module's import, subprocess and socket channels each bounded by its own named control.**

## Performance

- **Duration:** ~135 min (three task commits spanning 22:54 to 23:03 local, plus the governed background suite runs either side)
- **Tasks:** 3 of 3
- **Files created:** 2
- **Files modified:** 2

## Accomplishments

- `RepositoryEvidenceSource` reads one contracted commit's blob inventory (`walk_blobs`) and each declared path's blob by object id (`read_blob_bytes`), so the repository's working tree is never consulted. `test_the_provider_reads_the_contracted_commit_and_not_the_working_tree` plants different bytes in the working tree, asserts the two genuinely differ, and asserts the record's digest is unchanged and still equal to the committed blob's.
- Every record carries the frozen six-field `$defs/evidence_record` shape, validates against it through `demo1a_contracts.definition_errors`, carries the `fixture:` source marker, and carries a digest recomputed from the blob bytes it names -- proven positively against an independent recomputation and negatively by handing the builder substituted bytes.
- A declared evidence path absent at the contracted commit is reported in `missing_paths` with `read_error` still `None`, never dropped (T-24-72).
- The seam takes only `self`; a reader failure is classified into `read_error` rather than raised (both the not-a-repository and the malformed-commit paths); the acquisition reaches exactly `cat-file`, recorded by wrapping the reader's own `_run_git`; and the acquisition writes nothing to the fixture repository's `.git`.
- Three no-network controls, each naming only the channel it covers: the import closure carries no network-capable module; the only subprocess channel is the sanctioned four-verb reader; and no in-process socket is opened under the suite block. Each has a leg that fires when the control is removed or its subject changes.
- No fifth verb allowlist (D24-07), no outcome literal, no banned discovery token, and no new fixture file -- the committed 24-03 recipe is replayed under `tmp_path`.

## Task Commits

1. **Task 1: the repository evidence provider and its commit-bound read path** -- `c4d50952ef` (feat)
2. **Task 2: the contracted-SHA proof, the digest recomputation proof, and the seam controls** -- `e6a2ee952c` (test)
3. **Task 3: the same no-network controls, applied to this module's own closure** -- `f9f0f71d81` (test)

Each commit enumerated its files explicitly; `git show --name-status` was audited after each and showed no deletion and no unrelated path. `git status --porcelain` piped to a line count read `265` -- this phase's baseline -- after every one of the three.

## Inherited draft: what was kept, what was rewritten, and on what basis

A previous executor of this plan was stopped part-way through, leaving two untracked files and an
uncommitted ledger append. None of it had been committed and none of it had been proven green. It
was treated as an unverified draft. Both files were read in full and judged against `24-06-PLAN.md`
before anything was kept.

**Removed outright.** The draft's append to `24-RED-OBSERVATIONS.md` (5761 bytes, 106 lines)
described RED runs this executor did not observe. It was removed by hand before any work began, by
truncating the working copy back to its HEAD bytes after confirming the working copy was exactly
the HEAD bytes plus that suffix -- compared on raw bytes in Python, CR count 0 before and after,
retained text byte-identical to the HEAD blob. Removing a line this executor did not write is the
one exception to the ledger's append-only rule and is recorded inside the ledger itself. Every
figure in this SUMMARY and in the ledger's three new sections was measured in this run.

**Kept, after reading and agreeing.** The draft's shape for the module -- the purity-boundary and
verb-position docstring, the record builder taking bytes rather than a path, the sorted-path walk,
the `missing_paths` report, the classified reader failure, the four `CAPABILITY_CONTROL_GATES`
pairs -- and the bodies of seven of its tests (the positive path, the absent-path report, the
contracted-SHA proof, the digest proof, the classification test, the verb recorder, the
write-nothing proof). These were kept because reading them against the plan found them correct,
not because they were already on disk; each is asserted here as this executor's own work and each
was proved green and, where a mutation could falsify it, proved load-bearing in this run.

**Rewritten or added.**

- The draft's `collections.abc.Sequence` import contradicted the module's own stated import
  allowlist and the plan's "import only" list. Replaced with a `(tuple, list)` check; the module's
  declared allowlist is now true of its bytes.
- The draft resolved the record-id start in `__init__`. Moved into `__call__`, matching the plan's
  "resolved from the module global at call time", and given a test that rebinds the global after
  construction.
- The draft's Task 3 import-closure test would have **failed**: it asserted an empty intersection
  with a network-capable set containing `subprocess`, which this module's closure reaches.
  Measured in this run: that raw intersection is exactly `{'subprocess'}`. Rewritten as described
  under "Deviations" below.
- The draft declared `REPOSITORY_PROVIDER_ALLOWED_IMPORTS` and asserted nothing against it.
  Redeclared from the measured closure and asserted.
- Added: the construction-precondition test, the call-time record-id-start test, a
  planted-network-import leg, and an unsanctioned-reader leg.
- The draft's module docstring claimed "two independent controls" for the no-network claim while
  describing three; corrected to three throughout.

The draft's edit to `tests/test_demo1a_phase_governance.py` (the shipped-module count pin, 13 to
14) was read, agreed, and kept unchanged: it is exactly the in-place fix plans 24-03 and 24-04 each
made for their own module. Byte-compared against its HEAD blob before staging: CR count 0 on both
sides, no line-ending flip.

## Files Created/Modified

- `src/hayes_verify/demo1a_repository_evidence_provider.py` (created) -- the commit-bound seam, the pure record builder, the precondition error, the reached-verb and id-range constants, and the capability-gate declaration.
- `tests/test_demo1a_repository_evidence_provider.py` (created) -- nineteen tests across the three tasks.
- `tests/test_demo1a_phase_governance.py` (modified) -- shipped-`demo1a_` module count pin widened from 13 to 14, the new module added to `expected_modules`, the docstring's provenance note extended.
- `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md` (modified) -- three new sections, one per task; `git diff --numstat` deleted-lines column `0` on each of the three commits.

## Verification, as measured in this run

Every figure below was measured in this session; no figure is carried from the abandoned draft or
from any earlier plan.

| Check | Result |
|-------|--------|
| The plan's own single-file command, plugin loaded | `19 passed in 10.93s` |
| With the counterpart platform seam's file | `32 passed in 11.90s` |
| `tests/test_demo1a_profile_boundaries.py` and `tests/test_demo1a_phase_governance.py` | `31 passed in 3.01s` |
| `tests/test_demo0_*.py` and `tests/test_portfolio_enforced_claim_gate.py` (backgrounded) | `1133 passed in 2130.87s (0:35:30)` -- the plan's stated 1133 baseline, all green |
| `tests/test_demo1a_phase24_governance.py` (the phase document sweep) | `8 passed`, run after each ledger append and again after this SUMMARY existed |
| `tests/test_lint_line_length_regression.py` | `1 failed, 7 passed in 6.86s` -- the plan's stated baseline; the one failure is the pre-existing carve-out drift in `src/hayes_verify/demo1a_reconciliation.py`, outside this plan's surface |
| `ruff check` over this plan's two files | `All checks passed!` |
| `git diff --quiet b2abf6084aed39d72a2242fc6c3b806681e5daf5 -- src/hayes_verify/demo1a_git_reader.py schemas/demo1a_assessment_package.schema.json` | exit `0` |
| `.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md` | `git diff --quiet` exit `0` on each; untouched by this plan |
| `git status --porcelain` piped to a line count | `265` after each of the three task commits |
| Full `tests/test_demo1a_*.py` glob (backgrounded) | see "The demo1a glob is red for a reason that is not this plan's" below |

### The demo1a glob is red for a reason that is not this plan's

The full `tests/test_demo1a_*.py` glob was **already red at dispatch** and is red for
`deferred-items.md` item 4: `demo1a_readonly_proof.parse_reflog_line` treats a tab-less reflog line
as malformed, while git itself omits the tab when a ref update carries no message. That is a latent
Phase 20/21 defect the developer has ruled DEFERRED, and the affected tests read this repository's
real reflog as tamper evidence.

Measured in this run, after this plan's three commits (backgrounded, alone, no other runner
process live): `12 failed, 1063 passed, 151 errors in 1110.15s (0:18:30)`. The dispatch figure
measured by the orchestrator before this plan began was roughly 12 failed / 1044 passed /
151 errors; the passed count has risen by exactly 19 -- this plan's own nineteen tests -- and the
failed and error counts are unchanged. Not one of the 163 reported failures or errors names
`tests/test_demo1a_repository_evidence_provider.py`; they fall in exactly the six files
`deferred-items.md` item 4 names (`test_demo1a_adoption_manifest.py`,
`test_demo1a_capability_figures.py`, `test_demo1a_demo0_byte_unchanged.py`,
`test_demo1a_readonly_proof.py`, `test_demo1a_reconciliation.py` and its two downstream files).
Probed directly in this session to confirm the cause rather than assume it:
`tests/test_demo1a_readonly_proof.py` alone reads `23 passed, 6 errors in 33.65s`, every error
raising

    ReadOnlyProofRefusedError: REFLOG_LINE_MALFORMED: no tab separator:
    '2dfb848bf0c... c10105fd7f8... <author> 1789951242 -0400'

-- timestamp `1789951242`, which is item 4's own attribution for `.git/logs/HEAD:1737`.

This plan's own two files pass in isolation and inside the glob. The 1188-passed baseline recorded
by plan 24-04 was **not** reproduced and is not claimed; the shortfall is item 4's, not this
plan's. Nothing in `src/hayes_verify/demo1a_readonly_proof.py` was touched, and nothing under
`.git/logs/` was read for repair or written to at any point.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The plan's Task 3 import-closure assertion could not hold as written**

- **Found during:** Task 3.
- **Issue:** The plan asks for an empty intersection between this module's import closure and the
  network-capable set imported from `tests/test_demo1a_platform_evidence_provider.py`. That set
  contains `subprocess`, and this module's closure reaches `subprocess` through
  `hayes_verify.demo1a_git_reader` -- which the plan's own Task 3 text acknowledges two paragraphs
  later. Measured in this run: the raw intersection is exactly `{'subprocess'}`, so the assertion
  as described would have failed. The inherited draft carried it in exactly that failing form,
  which is consistent with its Task 3 never having been run.
- **Fix:** The set is still imported, never re-declared (one such list in the phase). The
  intersection is asserted against that set **less `subprocess`**, with the reason stated at the
  constant; `subprocess` is asserted still present in the closure, so the carve-out cannot outlive
  its reason; and the closure is additionally asserted to be a subset of this module's own
  declared allowlist. The withheld channel is bounded by
  `test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader`, which is a
  stronger statement about `subprocess` than an intersection could make, and that control now has
  its own leg.
- **Files modified:** `tests/test_demo1a_repository_evidence_provider.py`.
- **Verification:** A planted `socket` import in the provider module fails both controls
  (`2 failed, 1 passed, 16 deselected`), proving the carve-out did not blind them; the module was
  restored byte-identically.
- **Committed in:** `f9f0f71d81`.

**2. [Rule 2 - Missing critical] `REPOSITORY_PROVIDER_ALLOWED_IMPORTS` declared but never asserted**

- **Found during:** Task 3.
- **Issue:** The plan spells the constant's contents and names no assertion over it. Its spelled
  contents are also incomplete against measurement (`dataclasses` and `hayes_verify` are reached).
  A declared constant with no leg that fires it is the shape `24-PATTERNS.md` forbids and CLAUDE.md
  § Threat models exists to catch.
- **Fix:** Declared from the measured closure and asserted as a subset bound, so any new import --
  network-capable or not -- is red.
- **Files modified:** `tests/test_demo1a_repository_evidence_provider.py`.
- **Verification:** The planted-import round above fails on this assertion first.
- **Committed in:** `f9f0f71d81`.

**3. [Rule 2 - Missing critical] Two declared controls had no enforcing test**

- **Found during:** Task 2.
- **Issue:** `RepositoryEvidencePreconditionError` is declared by the plan with no test named for
  it, and `REPOSITORY_EVIDENCE_RECORD_ID_START` is paired in `CAPABILITY_CONTROL_GATES` with a test
  that observes the ids but not where the value is resolved from -- so the plan's own "at call
  time, never a default argument" requirement had nothing behind it.
- **Fix:** Added `test_a_malformed_construction_argument_is_refused` (three refusal cases plus a
  positive half) and `test_the_record_id_start_is_resolved_from_the_module_global_at_call_time`
  (rebinds the global after construction, and checks the explicit argument still wins). The
  capability-gate pair for the id-start constant now names the second of these.
- **Files modified:** `src/hayes_verify/demo1a_repository_evidence_provider.py`,
  `tests/test_demo1a_repository_evidence_provider.py`.
- **Verification:** Mutation rounds 3 and 4 kill exactly these tests and no others.
- **Committed in:** `e6a2ee952c`.

**4. [Rule 3 - Blocking] The shipped-module count pin was stale the moment the module existed**

- **Found during:** Task 1.
- **Issue:** `test_every_shipped_demo1a_module_is_reached_by_the_scanner` pins the count of
  `src/hayes_verify/demo1a_*.py` modules at equality (13); this plan ships the fourteenth.
- **Fix:** Count widened to 14, the new module added to `expected_modules`, the docstring's
  provenance note extended -- the same in-place fix plans 24-03 and 24-04 each made.
- **Files modified:** `tests/test_demo1a_phase_governance.py`.
- **Verification:** `31 passed` across that file and the boundary sweeps.
- **Committed in:** `c4d50952ef`.

**5. [Rule 1 - Bug] The module's own no-network paragraph miscounted its controls**

- **Found during:** Task 1 (inherited draft review).
- **Issue:** The draft docstring said "two independent controls" while describing three, in a
  paragraph whose whole purpose is to state the joint claim exactly.
- **Fix:** Corrected to three throughout, each named for its channel.
- **Files modified:** `src/hayes_verify/demo1a_repository_evidence_provider.py`.
- **Verification:** Reading; the three controls exist and are named in the threat table below.
- **Committed in:** `c4d50952ef`.

---

**Total deviations:** 5 auto-fixed (2 bugs, 2 missing critical, 1 blocking).
**Impact on plan:** No scope creep. Deviation 1 was necessary for the plan's Task 3 to pass at all;
2 and 3 turn declarations into gates, which is what CLAUDE.md requires of a control; 4 is the
expected in-place governance fix; 5 is a correctness fix to a claim.

## Threat coverage, as it stands at plan end

Every `mitigate` row of `24-06-PLAN.md`'s register names a check; each is listed here with the name
that now exists in the tree.

| Threat | Enforcing check, as it exists now |
|--------|-----------------------------------|
| T-24-70 | `test_the_provider_reads_the_contracted_commit_and_not_the_working_tree` (mutation round 2 kills it) |
| T-24-71 | `test_the_record_digest_is_recomputed_from_the_blob_bytes` (mutation round 5 kills it) |
| T-24-72 | `test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped` |
| T-24-73 | `test_every_repository_seam_call_signature_is_zero_argument` + `test_the_zero_argument_seam_check_fires_on_a_planted_one_argument_seam` (mutation round 6 kills the first) |
| T-24-74 | `test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader` + `test_the_sanctioned_reader_proof_fires_when_the_reader_is_not_sanctioned` |
| T-24-75 | `test_the_repository_provider_import_closure_carries_no_network_capable_import` + `test_the_import_closure_check_fires_on_a_planted_network_import` + `test_the_purity_analyser_is_the_launcher_gates_analyser` |
| T-24-76 | `test_the_repository_provider_acquires_under_the_network_block` + `test_the_network_block_is_installed_in_this_run` (proved non-vacuous by the plugin-absent run recorded in the ledger) |
| T-24-77 | `test_the_acquisition_writes_nothing_to_the_fixture_repository`, with two in-test vacuity guards |
| T-24-78 | `test_the_seam_classifies_a_reader_failure_instead_of_raising`, malformed-commit half |
| T-24-79 | `test_the_seam_classifies_a_reader_failure_instead_of_raising`, both halves (mutation round 4 kills it) |
| T-24-80 | `test_the_provider_reaches_only_the_declared_verb`, plus the zero-count allowlist grep and the boundary-sweep predicates |
| T-24-81 | the full `tests/test_demo0_*.py` set, `1133 passed`, plus the five-token grep |
| T-24-82 | `git diff --quiet b2abf6084aed39d72a2242fc6c3b806681e5daf5 -- ...` exit `0` |
| T-24-83 | `tests/test_demo1a_phase24_governance.py`, `8 passed`; porcelain `265` after each commit |
| T-24-84 | this plan's two files are tracked from their first commit, so they are inside the credential sweep's `git ls-files` surface (plan 24-08 Task 2 runs it; **not run here**) |
| T-24-85 | `accept` -- the recipe is unchanged by this plan |

One control in this plan has no mutation round and is named as such rather than implied:
`test_the_acquisition_writes_nothing_to_the_fixture_repository` asserts a property of the reader's
call pattern that no mutation of this module could falsify in isolation; it carries in-test vacuity
guards instead.

## Issues Encountered

- The inherited draft's Task 3 import-closure assertion was broken (deviation 1). It is the part of
  the draft that was never run, which is consistent with the previous executor having been stopped
  during Task 3's verification.
- The full demo1a glob's pre-existing RED (deferred item 4) makes that glob unusable as a
  regression signal for this plan; the per-file and per-sweep runs above are what this plan's
  verification rests on.
- No checkpoint was reached; this plan is autonomous and declares none.

## Not done here, deliberately

- `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched and
  byte-unchanged: the orchestrator owns those writes for this phase.
- `deferred-items.md` items 3 and 4 are untouched; neither is this plan's to fix.
- No live run, no network, no dispatch, no push, no GitHub App use (CLAUDE.md § Scope).

## Next Phase Readiness

- Plan 24-07 can compose this seam with the platform seam: both are zero-argument, both return
  `records` tuples of the frozen six-field shape, and their record-id ranges cannot collide
  (1+ here, 1001+ there, with the reason stated in both modules).
- Plan 24-07 still owns the D24-06 boundary proof: no acquisition attempted and no refusal code for
  EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075. Nothing in this plan widens
  acquisition to a third class.
- Plan 24-08 Task 2 owns the credential sweep (ACQUIRE-04); this plan's files are inside its
  surface by virtue of being tracked.

---
*Phase: 24-target-resolution-fixture-acquisition*
*Completed: 2026-09-20*
