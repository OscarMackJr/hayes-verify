---
phase: 24-target-resolution-fixture-acquisition
plan: 07
subsystem: testing
tags: [evidence-acquisition, pure-orchestrator, zero-argument-seam, protocol, import-closure, refusal-chain, demo1a, acquire-01, acquire-03, d24-06]

# Dependency graph
requires:
  - phase: 24-target-resolution-fixture-acquisition
    plan: 03
    provides: "the committed fixture-repository recipe, its test-time builder and the target resolver whose successful resolution the composed target seam closes over"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 04
    provides: "the platform-evidence seam this orchestrator composes, its committed recorded-response fixtures and its record-id range (1001+)"
  - phase: 24-target-resolution-fixture-acquisition
    plan: 06
    provides: "the repository-evidence seam this orchestrator composes, its commit-bound read path and its record-id range (1+)"
provides:
  - "src/hayes_verify/demo1a_evidence_acquisition.py: acquire_repository_evidence, four zero-argument Protocol seams (ProfileProvider, TargetProvider, RepositoryEvidenceProvider, PlatformEvidenceProvider), the seven-code first-match-wins chain, and D24-06's two-class acquisition scope"
  - "tests/test_demo1a_evidence_acquisition.py: fourteen tests -- the derived-chain pin, the composed happy path over both real seams, D24-06's boundary proven in both directions, the seams-called-once and never-raises controls, and the purity, non-import, zero-argument-seam, analyser-identity and docstring gates with their two planted legs"
  - "ACQUIRE-01 and ACQUIRE-03 satisfied at the orchestration layer: every record the composed acquisition returns is fixture-marked, uniquely identified and valid against the frozen $defs/evidence_record"
  - "D24-06 measured rather than asserted: exactly two acquisition classes, four out-of-scope controls with no acquisition attempted and no refusal code naming them"
affects: ["24-08", "25"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A pure orchestrator whose capability claim is carried jointly by two checks that each state what they do not prove: the import closure bounds imports and call sites, the zero-argument seam contract bounds capability, and neither docstring claims the other's ground"
    - "A docstring's named gates and its stated limit turned into a test: each named check must be a real top-level def in the test module, and the limit sentence must still be present"
    - "An out-of-scope set derived from the governing record first and only then pinned against literals, so the test and the record cannot drift while the literals still catch a change to the record"
    - "A shared exception-containing seam wrapper parameterised by the caller's own refusal code, so four seams need one wrapper and each still reports its own chain position"
    - "A mutation that did not mutate recorded as such: an all-green round from an ineffective edit is evidence about the harness, not about the control, and is re-run rather than counted"

key-files:
  created:
    - src/hayes_verify/demo1a_evidence_acquisition.py
    - tests/test_demo1a_evidence_acquisition.py
  modified:
    - tests/test_demo1a_phase_governance.py
    - .planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md

key-decisions:
  - "The plan spells the seam wrapper `_call_seam(seam)` with one argument while also requiring it to return the relevant unavailable code, and four seams share it; a one-argument wrapper cannot know which code is relevant, so it is implemented as `_call_seam(seam, unavailable_code)` with the reason stated at the function"
  - "All four seams are called unconditionally, once each, rather than short-circuiting after an early chain position fails -- so `checks` records a real answer for every position, and every predicate is written total so a later position can never raise because an earlier one failed"
  - "`acquired_classes` is derived from the classes actually present among the returned records rather than restating `ACQUIRED_EVIDENCE_SOURCE_CLASSES`, so the happy-path assertion that the two are equal is a measurement; mutation round 6 of Task 2 is the proof that it is"
  - "The `checks` entries record each predicate's boolean answer rather than a verdict token, because a verdict vocabulary would drag this module into the glob-scoped routing sweep it must satisfy with `_assigns_an_outcome` returning False"
  - "A control the plan describes but names no check for -- the import-closure gate's narrower true claim -- was given one, following the precedent the plan itself cites, rather than left as prose"

patterns-established:
  - "When a plan's own spelling of a helper cannot satisfy the plan's own requirement for that helper, the departure is implemented, stated at the code, recorded in the RED ledger and recorded again in the SUMMARY -- never silently reconciled"
  - "A mutation harness restores its target byte-identically and asserts the restore after every round, and its own pristine re-run is reported alongside the rounds"

requirements-completed: [ACQUIRE-01, ACQUIRE-03]

# Metrics
duration: ~120min (three task commits spanning 23:35 to 23:47 local, plus three governed background runs: twelve mutation rounds, the full demo1a glob at 1169.94s and the DEMO-0 set at 2109.35s)
completed: 2026-09-21
---

# Phase 24 Plan 07: Evidence Acquisition Orchestrator Summary

**A genuinely pure orchestrator -- import closure measured as exactly `__future__` and `typing`, neither provider imported under any alias -- that composes plan 24-06's repository seam and plan 24-04's platform seam through four zero-argument injected Protocols, refuses through one seven-code chain derived from its own enforced order, and proves D24-06's two-class boundary in both directions: no acquisition attempted for the four out-of-scope controls, and each of them resolving through the existing authority-absent fallback with no new refusal code naming it.**

## Performance

- **Duration:** ~120 min (three task commits at 23:35, 23:40 and 23:47 local on 2026-09-20; the
  wall clock is dominated by three governed background runs -- twelve mutation rounds across two
  harnesses, the full `demo1a` glob at 1169.94s, and the DEMO-0 set at 2109.35s)
- **Tasks:** 3 of 3, each committed atomically
- **Files created:** 2
- **Files modified:** 2

## Accomplishments

- `acquire_repository_evidence` exists in `src/hayes_verify/demo1a_evidence_acquisition.py` --
  D24-01's two fixed names -- keyword-only, four injected zero-argument seams, one dict return, and
  never a raise for a governance-relevant condition.
- **The module is genuinely pure, and no carve-out was needed.** Its measured import closure is
  exactly `{'__future__', 'typing'}` with an empty dynamic-call-site list, proven by the launcher
  gate's own `assert_pure` with the launcher's own unmodified
  `ALLOWED_IMPORTS = {"__future__", "typing"}`. This is the outcome plan 24-06's repository seam
  could not have: that module legitimately reaches `subprocess` through the sanctioned reader and
  needed a bounded carve-out. Nothing here needed one, and none was written.
- It imports neither provider, nor the target resolver, nor the Phase 23 approval gate, nor the
  contracts module, under any alias -- proven by an AST scan using
  `test_aa4_launcher_purity._targets` rather than a re-implementation, with a planted-import leg
  that fires.
- The purity claim is carried by two checks that each state what they do **not** prove, in the
  shape `tests/test_aa4_real_evidence_purity.py` set: the closure gate bounds imports and call
  sites and says so; the zero-argument seam contract bounds the capability an injected `Path` would
  otherwise smuggle in, and has its own planted one-argument leg.
- The composed happy path runs over **both real seams**: six schema-valid records, every `source`
  carrying the `fixture:` marker, every `evidence_record_id` unique, and `acquired_classes` equal
  to `ACQUIRED_EVIDENCE_SOURCE_CLASSES` as a measurement of what came back rather than a
  restatement of the declaration.
- **D24-06 is proven in both directions.** The out-of-scope set is derived from the approved
  profile through the Phase 23 gate -- every control whose single `evidence_source_classes` member
  falls outside the two acquired classes -- and only then pinned against `EMS-CTRL-030`,
  `EMS-CTRL-052`, `EMS-CTRL-062` and `EMS-CTRL-075`. Each carries `acquisition_attempted` of
  `False`; the other seventeen carry `True`; no member of `ACQUISITION_REFUSAL_CODES` names any of
  the four ids or their four classes, in either the hyphenated or the underscored spelling; and
  each of the four is shown to resolve through `outcome_when_authority_absent` for **every** member
  of `AUTHORITY_ABSENT_REASONS` and to return `None` for every member of
  `AUTHORITY_PRESENT_REASONS`.
- Every new control has a leg that fires when the control is removed: twelve mutation rounds across
  the two harnesses, each killing the intended test and no other, with the mutated file restored
  byte-identically after every round and the restore asserted.
- No banned discovery token, no outcome literal, no fifth verb allowlist, no bare `assert` in
  `src/`, no new fixture file, and no schema edit.

## Task Commits

1. **Task 1: the pure orchestrator, its four seams, and the seven-code chain** -- `b0e80e6488`
   (feat)
2. **Task 2: the composed happy path, and D24-06's acquisition-scope test** -- `f262598a6c` (test)
3. **Task 3: the purity proof and the non-import proof** -- `6d4fc61f76` (test)

Each commit enumerated its files explicitly; `git show --name-status` was audited after each and
showed no deletion and no unrelated path. `git status --porcelain` piped to a line count read
`265` -- this phase's baseline -- after every one of the three.

## Files Created/Modified

- `src/hayes_verify/demo1a_evidence_acquisition.py` (created) -- the pure orchestrator:
  `acquire_repository_evidence`, the four `Protocol` seams, `_call_seam`, the seven chain
  predicates, `ACQUIRED_EVIDENCE_SOURCE_CLASSES`, `_ACQUISITION_CHECKS` and the
  `ACQUISITION_REFUSAL_CODES` derived from it.
- `tests/test_demo1a_evidence_acquisition.py` (created) -- fourteen tests across the three tasks.
- `tests/test_demo1a_phase_governance.py` (modified) -- shipped-`demo1a_` module count pin widened
  from 14 to 15, the new module added to `expected_modules`, the docstring's provenance note
  extended.
- `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md` (modified) --
  three new dated sections, one per task; `git diff --numstat` deleted-lines column `0` on each of
  the three commits (62/0, 75/0, 92/0).

## Verification, as measured in this run

Every figure below was measured in this session. A check not run is named as not run.

| Check | Result |
|-------|--------|
| The plan's own single-file command, plugin loaded | `14 passed in 12.91s`, no failure and no skip |
| The D24-06 pair selected alone | `2 passed, 4 deselected in 3.69s` |
| `tests/test_demo1a_profile_boundaries.py` alongside this plan's file | `24 passed in 3.57s` |
| `tests/test_demo1a_phase_governance.py` and `tests/test_demo1a_phase24_governance.py` | `16 passed in 0.75s` |
| `tests/test_demo1a_phase24_governance.py` alone, re-run after each ledger append and again after this SUMMARY existed | `8 passed` |
| `tests/test_aa4_real_evidence_purity.py`, the precedent file this plan follows | `12 passed in 0.60s` |
| `tests/test_demo0_component_discovery.py`, the file that classifies on the banned tokens | `13 passed in 1.67s` |
| Full DEMO-0 set plus the portfolio claim gate (backgrounded, alone) | `1133 passed in 2109.35s (0:35:09)` -- the plan's stated 1133 baseline, all green |
| `tests/test_lint_line_length_regression.py` | `1 failed, 7 passed in 2.14s` -- the plan's stated baseline; the failure read in full and confirmed to be the pre-existing single-token carve-out drift in `src/hayes_verify/demo1a_reconciliation.py`, outside this plan's surface |
| `ruff check` over this plan's two files | `All checks passed!` |
| The module's measured import closure | exactly `{'__future__', 'typing'}`; dynamic call sites `[]` |
| The four seam signatures | `[['self'], ['self'], ['self'], ['self']]` |
| Analyser identity probe | `True` -- the same `assert_pure` object as the launcher gate's |
| `test_demo1a_profile_boundaries._assigns_an_outcome` / `._consumes_a_profile` over the module | `False False` |
| `ast.Assert` count in the module (IN-06) | `0` |
| Banned-token grep over the module | no match, exit `1` |
| `.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md` | `git diff --quiet` exit `0` on each; untouched by this plan |
| `git status --porcelain` piped to a line count | `265` after each of the three task commits |
| Full `tests/test_demo1a_*.py` glob (backgrounded, alone) | see below |
| `tests/test_aa4_suite_credential_sweep.py` (ACQUIRE-04) | **NOT RUN** -- plan 24-08 Task 3 owns it; this plan's two files are inside its surface by virtue of being tracked from their first commit |

### The demo1a glob is red for a reason that is not this plan's

Measured in this run, backgrounded and alone with no other runner process live:
**`12 failed, 1077 passed, 151 errors in 1169.94s (0:19:29)`.**

Plan 24-06 measured `12 failed, 1063 passed, 151 errors` at the same glob. The passed count has
risen by exactly 14 -- this plan's own fourteen tests -- and the failed and error counts are
unchanged. Not one of the 163 reported failures or errors names
`tests/test_demo1a_evidence_acquisition.py`; a count over the run's own summary lines returns `0`
for that file. They fall in exactly the six files `deferred-items.md` item 4 names, and nowhere
else:

    ERROR tests/test_demo1a_reconciliation.py          84
    ERROR tests/test_demo1a_adoption_manifest.py       23
    ERROR tests/test_demo1a_capability_figures.py      21
    ERROR tests/test_demo1a_demo0_byte_unchanged.py    17
    ERROR tests/test_demo1a_readonly_proof.py           6
    FAILED tests/test_demo1a_reconciliation_mutation_kills.py   9
    FAILED tests/test_demo1a_reconciliation_markdown.py         2
    FAILED tests/test_demo1a_reconciliation.py                  1

The cause was probed directly in this session rather than assumed:
`tests/test_demo1a_readonly_proof.py` alone reads `23 passed, 6 errors in 25.34s`, every error
raising

    ReadOnlyProofRefusedError: REFLOG_LINE_MALFORMED: no tab separator: '2dfb848bf0...

-- the commit pair `deferred-items.md` item 4 attributes to `.git/logs/HEAD:1737`, the original
corruption. That is a latent Phase 20/21 defect in `demo1a_readonly_proof.parse_reflog_line`, which
treats a tab-less reflog line as malformed while git itself omits the tab when a ref update carries
no message. The developer has ruled it DEFERRED.

**The 1188-passed baseline plan 24-04 recorded was not reproduced and is not claimed.** The
shortfall is item 4's, not this plan's. Nothing in `src/hayes_verify/demo1a_readonly_proof.py` was
touched, and nothing under `.git/logs/` was read for repair or written to at any point.

## Threat coverage, as it stands at plan end

Every `mitigate` row of `24-07-PLAN.md`'s register, with the check that now exists in the tree.

| Threat | Enforcing check, as it exists now |
|--------|-----------------------------------|
| T-24-86 | chain position 5 `EVIDENCE_RECORD_NOT_FIXTURE_MARKED` + `test_the_composed_acquisition_returns_every_fixture_marked_record`; the code's own driving test and its leg belong to plan 24-08 Tasks 1 and 2, as the row states |
| T-24-87 | chain position 6 `EVIDENCE_RECORD_MALFORMED` + the same happy-path test's `$defs/evidence_record` validation of every record; driving test and leg in plan 24-08 |
| T-24-88 | chain position 7 `EVIDENCE_RECORD_ID_NOT_UNIQUE` + the happy-path test's uniqueness assertion over the merged tuple; the two providers' id ranges (1+ and 1001+) keep a collision from arising by construction; driving test and leg in plan 24-08 |
| T-24-89 | `test_evidence_acquisition_import_closure_is_allowlisted` (mutation round 1 of Task 3 kills it) + `test_every_acquisition_seam_call_signature_is_zero_argument` (round 3, corrected, kills it) + `test_the_zero_argument_seam_check_fires_on_a_planted_one_argument_seam` |
| T-24-90 | `test_evidence_acquisition_does_not_import_its_providers` (round 2 kills it) + `test_the_non_import_check_fires_on_a_planted_provider_import`; Task 1's acceptance criterion prints the whole import set and requires exactly `['__future__', 'typing']` |
| T-24-91 | `test_the_module_docstring_names_both_enforcing_checks` (round 5, corrected, kills it) |
| T-24-92 | `test_the_four_other_class_controls_have_no_acquisition_attempted` (rounds 1 and 2 of Task 2 each kill it) |
| T-24-93 | `test_the_four_other_class_controls_resolve_through_the_existing_authority_absent_fallback`, over every member of both reason tuples |
| T-24-94 | `_call_seam`'s containment + `test_the_acquisition_never_raises_when_a_seam_raises` (rounds 3, 4 and 5 of Task 2 each kill it) |
| T-24-95 | `test_the_seams_are_each_called_exactly_once` (round 4 of Task 2 kills it) |
| T-24-96 | `ACQUISITION_REFUSAL_CODES` derived by comprehension + `test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain` (round 1 of Task 2 kills it) |
| T-24-97 | the five-token banned grep, no match; `tests/test_demo0_component_discovery.py` `13 passed`; the full DEMO-0 set `1133 passed` |
| T-24-98 | `_assigns_an_outcome` and `_consumes_a_profile` over the module source both `False`; the carried profile field is keyed `declared_when_authority_absent`; `tests/test_demo1a_profile_boundaries.py` green |
| T-24-99 | every command in this plan spelled `./.venv/Scripts/python.exe`; `tests/test_demo1a_phase24_governance.py` `8 passed`, re-run after this SUMMARY existed; porcelain `265` after each commit |
| T-24-100 | `test_the_composed_acquisition_returns_every_fixture_marked_record` asserts `acquired_classes` and makes no per-control claim; `test_the_module_docstring_names_both_enforcing_checks` asserts the stated per-class limit sentence is present (round 4 of Task 3 kills it) |
| T-24-101 | both files are tracked from their first commit and are therefore inside `test_no_real_credential_or_key_material_in_the_repository`'s `git ls-files`-derived surface; **the sweep itself was not run here** -- plan 24-08 Task 3 runs it as ACQUIRE-04's named coverage check |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] The plan's one-argument `_call_seam` cannot carry the code the plan also requires of it**

- **Found during:** Task 1.
- **Issue:** The plan spells the exception-containing wrapper
  `_call_seam(seam) -> tuple[object, str | None]` and, in the same sentence, requires it to return
  "the relevant unavailable code". Four seams share the wrapper and each has its own chain
  position and code; a one-argument wrapper has no way to know which is relevant.
- **Fix:** Implemented as `_call_seam(seam, unavailable_code)`, with the reason stated in the
  function's own docstring. The caller names the code, and every code it names is a member of
  `ACQUISITION_REFUSAL_CODES`.
- **Files modified:** `src/hayes_verify/demo1a_evidence_acquisition.py`.
- **Verification:** `test_the_acquisition_never_raises_when_a_seam_raises` exercises all four
  seams and asserts each produces its own code; Task 2's mutation round 3 removes the containment
  and the test goes red.
- **Committed in:** `b0e80e6488`.

**2. [Rule 3 - Blocking] The shipped-module count pin was stale the moment the module existed**

- **Found during:** Task 1.
- **Issue:** `test_every_shipped_demo1a_module_is_reached_by_the_scanner` pins the count of
  `src/hayes_verify/demo1a_*.py` modules at equality (14); this plan ships the fifteenth.
- **Fix:** Count widened to 15, the new module added to `expected_modules`, the docstring's
  provenance note extended -- the same in-place fix plans 24-03, 24-04 and 24-06 each made.
- **Files modified:** `tests/test_demo1a_phase_governance.py`.
- **Verification:** `16 passed` across that file and the phase-24 document sweep.
- **Committed in:** `b0e80e6488`.

**3. [Rule 2 - Missing critical] A docstring requirement the plan states but names no check for**

- **Found during:** Task 3.
- **Issue:** The plan requires the import-closure gate's docstring to state the narrower true claim
  and name the other half of the capability claim, but names no check over that requirement. Under
  CLAUDE.md's threat-model rule that is a description of an intention: delete the sentence and
  nothing fails. The plan itself cites the precedent that fixes this shape,
  `test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half`.
- **Fix:** Added
  `test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half`, with the
  precedent's three arms: the claim is stated; the other half is named and resolves to a real
  top-level `def`; and the claim is still factually true, `read_text` remaining absent from the
  nine `FORBIDDEN_CALLS`.
- **Files modified:** `tests/test_demo1a_evidence_acquisition.py`.
- **Verification:** Task 3's mutation round 6 removes the claim from the gate's own docstring and
  this test, alone, goes red.
- **Committed in:** `6d4fc61f76`.

**4. [Rule 1 - Bug] A mutation round that did not mutate, recorded rather than counted**

- **Found during:** Task 3.
- **Issue:** Round 3's first attempt inserted a second `__call__` ahead of
  `RepositoryEvidenceProvider`'s class docstring. The original definition still won in the class
  `__dict__`, so the seam's signature never changed and the round read `14 passed` -- an all-green
  result from an unmutated module, which is evidence about the harness and not about the control.
  Round 5's first attempt used a needle occurring zero times and was skipped.
- **Fix:** Both re-run against the real text -- the seam's own `__call__` signature widened in
  place, and the docstring's second named gate renamed to a name the test file does not define.
  Both then fired, killing exactly their intended test. Both attempts, the ineffective one and the
  corrected one, are recorded in the RED ledger.
- **Files modified:** none in the repository (the harnesses live in the session scratchpad; every
  mutated file was restored byte-identically and the restore asserted).
- **Verification:** `1 failed, 13 passed in 13.30s` and `1 failed, 13 passed in 13.09s`
  respectively; the harness's closing pristine run read `14 passed`, and `git diff --quiet` over
  the orchestrator exited `0` afterwards.
- **Committed in:** `6d4fc61f76` (the ledger section recording both attempts).

---

**Total deviations:** 4 auto-fixed (2 blocking, 1 missing critical, 1 bug).
**Impact on plan:** No scope creep. Deviation 1 was necessary for the plan's own Task 1 to be
implementable at all; 2 is the expected in-place governance fix every plan in this phase that ships
a module has made; 3 turns a stated requirement into a gate, which is what CLAUDE.md requires of a
control; 4 is a correction to this executor's own evidence, made before the evidence was recorded
as sound.

## Issues Encountered

- The full `demo1a` glob was already red at dispatch for `deferred-items.md` item 4 and remains
  unusable as a regression signal for this plan; the per-file and per-sweep runs above are what
  this plan's verification rests on. The item-4 file set and the unchanged 12/151 counts were both
  re-measured here rather than carried from plan 24-06's report.
- The plan's Task 1 names the four `Protocol` classes in its acceptance criterion but the seam
  contract is only fully stated in the action text; the acceptance criterion's names
  (`ProfileProvider`, `TargetProvider`, `RepositoryEvidenceProvider`, `PlatformEvidenceProvider`)
  were taken as governing, and the module uses exactly those.
- No checkpoint was reached; this plan is autonomous and declares none.

## Not done here, deliberately

- `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched and
  byte-unchanged: the orchestrator owns those writes for this phase.
- `deferred-items.md` items 3 and 4 are untouched; neither is this plan's to fix. Nothing under
  `.git/logs/` was read for repair or written to.
- The credential sweep (ACQUIRE-04) was not run; plan 24-08 Task 3 owns it.
- No live run, no network, no dispatch, no push, no GitHub App use (CLAUDE.md scope section).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Plan 24-08 can write the three record-predicate driving tests and their legs against a chain that
  already declares all seven codes and derives its declared tuple from its enforced order; the
  three codes it needs (`EVIDENCE_RECORD_NOT_FIXTURE_MARKED`, `EVIDENCE_RECORD_MALFORMED`,
  `EVIDENCE_RECORD_ID_NOT_UNIQUE`) are positions 5, 6 and 7 and each has a total predicate
  reachable by handing the orchestrator a substituted seam.
- Plan 24-08 Task 3 owns the credential sweep; this plan's two files are inside its surface by
  virtue of being tracked.
- Phase 25's evaluators can consume evidence through `acquire_repository_evidence`'s seams without
  changing orchestration, which is ACQUIRE-02's own wording -- the module holds no capability to
  re-bind, and the per-control association that phase needs is explicitly named as this phase's
  stated limit rather than implied to exist.
- D24-06 remains bound: nothing here widens acquisition to a third class, and a later phase that
  needs one must obtain a fresh developer ruling.

---
*Phase: 24-target-resolution-fixture-acquisition*
*Completed: 2026-09-21*

## Self-Check: PASSED

Every claimed file found on disk; every claimed commit hash found in `git log --oneline --all`.

- FOUND: `src/hayes_verify/demo1a_evidence_acquisition.py`
- FOUND: `tests/test_demo1a_evidence_acquisition.py`
- FOUND: `tests/test_demo1a_phase_governance.py`
- FOUND: `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md`
- FOUND: `b0e80e6488`
- FOUND: `f262598a6c`
- FOUND: `6d4fc61f76`
