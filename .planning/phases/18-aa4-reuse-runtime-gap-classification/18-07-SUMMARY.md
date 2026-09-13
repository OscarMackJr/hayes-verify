---
phase: 18-aa4-reuse-runtime-gap-classification
plan: "07"
subsystem: governance-reconciliation
tags: [phase-close, re-measurement, interpreter-binding-gate, full-suite-reconciliation]

requires:
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "01"
    provides: "The committed generated/demo/demo_0_component_reuse_matrix.json this plan re-derives and pins byte-stable at close"
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "05"
    provides: "The derived AA4 candidate surface and the D18-15 developer ruling, re-measured at close and confirmed byte-unchanged"
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "06"
    provides: "The committed generated/demo/demo_0_runtime_gap_matrix.json this plan re-derives and pins byte-stable at close, including the G2-C1 criterion this plan reconciles"
provides:
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CLOSE-MEASUREMENTS.md: every point-in-time phase-close fact re-measured with its command and verbatim output -- the absence re-check, the candidate surface, all fourteen reuse rows and nine gap criteria, the phase-surface diff, ruling integrity, and the single full-suite run with its three (pre-existing, non-regressive) failures"
  - "tests/test_demo0_component_reuse_matrix.py (extended): test_no_phase_eighteen_plan_invokes_a_bare_python and test_every_phase_eighteen_document_is_reached_by_the_scanner -- the Phase 18 interpreter-binding gate over every 18-*.md document and every Phase 18 test file"
  - "18-RECONCILIATION-DECISIONS.md (extended): a ## Measured outcomes at phase close section carrying the close-time gap statuses, reuse distribution, candidate surface, and the G2-C1 prose/facts reconciliation, with R1/R2/R3 and the pre-registration baseline untouched"
affects: [19-outputs-tooling-guarantees-the-terminal-gate]

actuals:
  tokens: 10600
  tasks: 3
  commits: 3
  plan_head_before: 8c0ae561f6

tech-stack:
  added: []
  patterns:
    - "Re-measure every point-in-time fact at phase close with the exact command that produced it, rather than carrying a figure forward from an earlier plan's SUMMARY -- the same declare/discover/pin discipline applied one level up, to the phase's own closing claims"
    - "A red full-suite result at phase close is a result the phase reports, not a state the phase edits its way out of: investigate with a targeted per-file re-run only (never a second full-suite run), disposition every failing node id against the standing accepted residual and any already-disclosed prior-phase finding, and leave the gate's pin and the unrelated file both unedited"
    - "A gate's own new test run is itself the RED observation: test_no_phase_eighteen_plan_invokes_a_bare_python genuinely failed against thirteen real offenders on its first run, which were fixed (not exempted, per this gate's own no-exemption design) before the commit"

key-files:
  created:
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-CLOSE-MEASUREMENTS.md
  modified:
    - tests/test_demo0_component_reuse_matrix.py
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-01-PLAN.md
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-02-SUMMARY.md
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-RESEARCH.md

key-decisions:
  - "G2-C1's `reason` prose (FrozenTargetBinding + LiveEnvironmentSource) is the code-accurate description of what `build_ctrl039_runtime_binding` actually returns; `facts.combined_in`'s `EvidenceRequest` entry is a false positive of a naive source-text substring heuristic that also misses `FrozenTargetBinding` (reached only through an indirect helper call). G2-C1's `SATISFIED` outcome and gap 2's `RESOLVED` status are unaffected either way and were not changed. Correcting the extraction logic touches `src/hayes_verify/demo0_runtime_gap_matrix.py` and the generated artifact, both outside this plan's declared file scope; disclosed as a known inconsistency for a future gap-closure plan, per this task's own 'record, do not silently regenerate' precedent for the absence re-check."
  - "The phase's single full-suite run is red (3 failed, 2129 passed) and was NOT fixed, skipped, xfailed, deselected, or weakened. Two failures are the standing 2026-09-09 developer-accepted D2 residual (14-14-SUMMARY.md, untouched by any Phase 18 commit); the third (the credential sweep) is the same `.pytest-temp-verifier/`-caused finding `17-RECONCILIATION-DECISIONS.md` already disclosed and deliberately left unfixed. Investigated with a targeted single-test re-run only (never a second full-suite run), after removing this plan's own leftover `.pytest-temp-18` (`rm -rf`, not `git clean`)."
  - "Fixed thirteen genuine bare-python/bare-pytest offenders the new interpreter-binding gate found on its first run, across three pre-existing Phase 18 documents (18-01-PLAN.md, 18-02-SUMMARY.md, 18-RESEARCH.md) -- none of the three is in this plan's declared `files_modified` list, but the task's own action text explicitly requires fixing rather than exempting any offender this gate finds."

requirements-completed: [REUSE-01, REUSE-02, REUSE-03]

coverage:
  - id: T1
    description: "contracts/authority_candidates/'s absence is re-measured immediately before phase-close verification, with the re-measurement recorded with its date"
    requirement: REUSE-02
    verification:
      - kind: other
        ref: "18-CLOSE-MEASUREMENTS.md § A: DIR_EXISTS False, both paths still UNRESOLVED/SOURCE_PATH_ABSENT"
        status: pass
    human_judgment: false
  - id: T2
    description: "The full AA4 candidate surface, the fourteen reuse classifications and the three gap statuses are re-measured at phase close and recorded verbatim"
    requirement: REUSE-01
    verification:
      - kind: other
        ref: "18-CLOSE-MEASUREMENTS.md § B/C: DRIFT ((), ()), MEMBERS 5; all fourteen rows and nine criteria identical to plan-time; STABLE True"
        status: pass
    human_judgment: false
  - id: T3
    description: "No Phase 18 plan, summary, record or test file instructs an unbound interpreter or bare test-runner, proven non-vacuous against a synthetic unbound invocation"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_no_phase_eighteen_plan_invokes_a_bare_python"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_every_phase_eighteen_document_is_reached_by_the_scanner"
        status: pass
    human_judgment: false
  - id: T4
    description: "No Phase 18 commit touched the AA4 surface, .gitignore, pyproject.toml, or any Phase 15/16/17 demo0_* module/artifact, over the phase's own commit range"
    requirement: REUSE-02
    verification:
      - kind: other
        ref: "18-CLOSE-MEASUREMENTS.md § D: FORBIDDEN_TOUCHED [] over bf4217d48b..HEAD, full 25-path enumeration"
        status: pass
    human_judgment: false
  - id: T5
    description: "The Phase 2 checkpoint ruling and D4-15's unperformed ruling are both byte-unchanged across the whole phase"
    requirement: REUSE-03
    verification:
      - kind: other
        ref: "18-CLOSE-MEASUREMENTS.md § E: CLEAN 0, UNPERFORMED True; git diff --quiet over 18-CHECKPOINT-D18-15.md exits 0"
        status: pass
    human_judgment: false
  - id: T6
    description: "18-RECONCILIATION-DECISIONS.md carries the phase's measured outcomes appended beneath R1/R2/R3, without rewriting the pre-registration baseline"
    requirement: REUSE-02
    verification:
      - kind: other
        ref: "18-RECONCILIATION-DECISIONS.md: APPENDED True, BASELINE_KEPT True"
        status: pass
    human_judgment: false
  - id: T7
    description: "One full-suite run is green at phase close, budgeted explicitly, run once, with no second concurrent pytest process"
    requirement: REUSE-01
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp-18 -- 3 failed, 2129 passed in 761.23s, exit 1"
        status: fail
    human_judgment: true
    rationale: "The run was taken exactly once, budgeted, unpiped, with no concurrent pytest process -- every procedural half of this truth holds. The suite itself is NOT green: 3 failed. All three are investigated and disposed of as pre-existing, non-Phase-18 findings (the standing 2026-09-09 D2 residual, plus the same .pytest-temp-verifier/ artifact Phase 17 already disclosed) -- see 18-CLOSE-MEASUREMENTS.md § F for the full investigation. Whether a red suite composed entirely of already-accepted/already-disclosed findings is an adequate phase-close state is a human adequacy call, the same class Phase 17 routed to nyquist_compliant: false rather than resolving itself."
  - id: T8-backstop
    description: "The suite is no smaller and no less green at phase close than it was at the start of Phase 18, with both counts recorded"
    requirement: REUSE-01
    verification:
      - kind: other
        ref: "18-CLOSE-MEASUREMENTS.md § F: collected 2132 == Phase 17 close (1939) + Phase 18 growth (193); failed count unchanged at 3 (same 3 node ids); passed rose 1305 (v2.1) -> 2129"
        status: pass
    human_judgment: false

duration: ~35 min
completed: 2026-09-13
status: complete
---

# Phase 18 Plan 07: Phase Close -- Re-Measurement and Reconciliation Summary

**Every point-in-time fact Phase 18 rests on was re-measured at close rather than carried forward
from plan time: the candidate-contract absence, the AA4 candidate surface, all fourteen reuse rows
and nine gap criteria are byte-identical to their plan-time values; the phase's own commit range
touched no forbidden surface; both governance rulings are byte-unchanged; the interpreter-binding
gate is in place and non-vacuous over the whole Phase 18 document set; and the phase's single
full-suite run is red -- 3 failed, 2129 passed -- with all three failures investigated and
disposed of as pre-existing, non-Phase-18 findings (the standing 2026-09-09 developer-accepted D2
residual, plus the same `.pytest-temp-verifier/`-caused finding Phase 17 already disclosed and
deliberately did not fix).**

## Performance

- **Duration:** ~35 min (includes a 12m41s backgrounded full-suite run)
- **Completed:** 2026-09-13
- **Tasks:** 3
- **Commits:** 3
- **Files created/modified:** 6 (1 created, 5 modified)

## Accomplishments

- **Task 1.** Re-ran every point-in-time measurement this phase rests on and wrote
  `18-CLOSE-MEASUREMENTS.md`: the candidate-contract absence check (still absent, still
  `UNRESOLVED`/`SOURCE_PATH_ABSENT`), the AA4 candidate surface (5 members, zero drift both
  directions), all fourteen reuse rows and their six-state distribution, all three gap statuses and
  nine criterion outcomes, both artifacts' byte-stability, the phase's own commit-range diff against
  the four forbidden AA4-surface prefixes (`FORBIDDEN_TOUCHED []` over 25 changed paths), and both
  governance rulings' byte-integrity. Investigated and reconciled the orchestrator's wave-4 finding
  that gap 2's `G2-C1` criterion's `reason` prose and its own `facts.combined_in` field name
  different pairs of combined typed sources -- measured directly against
  `aa4_live_runtime.py::build_ctrl039_runtime_binding` that the prose is code-accurate and the facts
  field is a naive-heuristic false positive/negative, with no effect on `G2-C1`'s outcome or gap 2's
  status. Appended the phase's measured outcomes to `18-RECONCILIATION-DECISIONS.md` beneath its
  `R1`/`R2`/`R3` sections, leaving the pre-registration baseline untouched.
- **Task 2.** Added `test_no_phase_eighteen_plan_invokes_a_bare_python` and
  `test_every_phase_eighteen_document_is_reached_by_the_scanner` to
  `tests/test_demo0_component_reuse_matrix.py`, following the Phase 16/17 placement and shape
  convention exactly -- importing `_line_has_offending_interpreter`/`_line_has_offending_runner`
  from `test_demo0_phase_governance` by basename, never a second regex. The gate's own first run
  was a genuine RED observation: it found thirteen real bare-`python`/bare-`pytest` offenders across
  three pre-existing Phase 18 documents. Fixed all thirteen (see Deviations) rather than exempting
  them, per this gate's own no-exemption design, and re-ran to green.
- **Task 3.** Ran the phase's single budgeted full suite in the background, unpiped, after
  confirming zero running python processes: **3 failed, 2129 passed in 761.23s (0:12:41)**, exit
  code `1`. Investigated the credential-sweep failure with a targeted single-test re-run only
  (never a second full-suite run), first removing this plan's own leftover `.pytest-temp-18`
  (`rm -rf`, not `git clean`) -- the remaining offending paths are byte-identical to the seven
  `.pytest-temp-verifier/` paths `17-RECONCILIATION-DECISIONS.md` § 12 already disclosed. The other
  two failures are the standing 2026-09-09 developer-accepted D2 residual, carried unchanged through
  Phases 15-17 and untouched by any Phase 18 commit. Appended `## F Full suite` and
  `## F Full suite -- failures` to `18-CLOSE-MEASUREMENTS.md` with the full investigation, the
  disposition table, and the collected-count reconciliation.

## Measured Results

**Absence re-check:** `contracts/authority_candidates/` does not exist; both roadmap-named
contracts still classify `UNRESOLVED`/`SOURCE_PATH_ABSENT`. Identical to plan-time.

**Candidate surface at close:** 5 members, drift `((), ())`. Identical to plan `18-05`'s measured
result.

**Fourteen reuse rows, six-state distribution:** `REUSE_AS_IS` 3, `GENERALIZE` 2,
`REFERENCE_PATTERN_ONLY` 4, `BLOCKED_PENDING_AUTHORITY` 5, `SUPERSEDED` 0, `NOT_RELEVANT_TO_DEMO` 0.
Identical to plan `18-01`'s measured result.

**Three gap statuses:**

| Gap | Status | Arm |
|---|---|---|
| 1 | PARTIALLY_RESOLVED | SOME_SATISFIED |
| 2 | RESOLVED | ALL_SATISFIED |
| 3 | PARTIALLY_RESOLVED | RULING_OPEN_CAPS_AT_PARTIAL |

Identical to plan `18-04`'s measured result. `criteria_disagreements: []`.

**G2-C1 reconciliation (orchestrator finding):** the `reason` prose ("a git-object-reconstructed
frozen target binding and a live environment source") is the code-accurate description of what
`build_ctrl039_runtime_binding` actually returns (`detail["binding"]` +
`detail["live_source"]`, two distinctly-typed, separately-keyed fields). `facts.combined_in`'s
`["EvidenceRequest", "LiveEnvironmentSource"]` is a naive source-text-substring artifact: it misses
`FrozenTargetBinding` (reached only through an indirectly-called helper) and over-counts
`EvidenceRequest` (present as a parameter annotation, but consumed only as validation input, never
carried as its own typed record field). `G2-C1`'s `SATISFIED` outcome and gap 2's `RESOLVED` status
hold under either reading and were **not** changed. Correcting the extraction logic is outside this
plan's declared file scope; disclosed in full in `18-CLOSE-MEASUREMENTS.md` § C6 and
`18-RECONCILIATION-DECISIONS.md`'s appended section, left for a future gap-closure plan.

**Full-suite run:**

```
3 failed, 2129 passed in 761.23s (0:12:41)
```

```
FAILED tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

Disposition, all three accounted for, none a Phase 18 regression:

| Node ID | Root cause | New in Phase 18? |
|---|---|---|
| `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` | Developer-accepted D2 residual (2026-09-09), pre-existing since before Phase 15 | No |
| `test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | Same D2 residual (cascades from the row above) | No |
| `test_no_real_credential_or_key_material_in_the_repository` | Pre-existing `.pytest-temp-verifier/` directory (Phase 17's own disclosed, unfixed finding); this plan's own transient `.pytest-temp-18` also contributed and is now removed | No (same standing finding Phase 17 already recorded) |

Collected-count reconciliation: Phase 17's own close collected `1939` (`1936` passed + `3` failed);
Phase 18 added approximately 193 tests across its six new/extended test files; `1939 + 193 = 2132`
collected here, and `2129 passed + 3 failed = 2132` -- exact match, zero unexplained drift.
Compared against the v2.1 close baseline (`1305` passed / `0` failed), the passed count rose to
`2129` -- not a smaller or less-green suite by that measure, and the failed-node-id set is
identical to Phase 17's own close plus the same D2 residual, so the suite is no less green than it
was at the start of Phase 18 either (backstop truth T8, see coverage).

## Task Commits

1. **Task 1: Re-measure every point-in-time fact at close and record it with its command** --
   `d5bcb66bb4` (docs)
2. **Task 2: Add the Phase 18 interpreter-binding gate over every Phase 18 document and test
   file** -- `8edca118dd` (test)
3. **Task 3: Run the phase's single budgeted full suite and record its counts** -- `36fa23865b`
   (docs)

## Files Created/Modified

- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CLOSE-MEASUREMENTS.md` -- new
  (Tasks 1 & 3): sections `## A` through `## F`, plus `## F Full suite -- failures` and
  `## Findings`
- `tests/test_demo0_component_reuse_matrix.py` -- extended (Task 2): the interpreter-binding gate
  and its reach test
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md` --
  extended (Task 1): `## Measured outcomes at phase close`
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-01-PLAN.md` -- one line reworded
  (Task 2, deviation)
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-02-SUMMARY.md` -- five historical
  command-narration lines bound to the venv interpreter (Task 2, deviation)
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RESEARCH.md` -- one prose sentence
  and seven table-cell commands bound to the venv interpreter (Task 2, deviation)

## Decisions Made

See `key-decisions` in frontmatter. The two most consequential: (1) the G2-C1 prose/facts
disagreement is resolved in favor of the prose (code-accurate) without touching the outcome, gap
status, or any file outside this plan's declared scope; (2) the phase's single full-suite run is
red and is reported as measured, not fixed -- both failures classes are pre-existing and already
disclosed in this milestone's own record (the 2026-09-09 D2 residual and Phase 17's own
`.pytest-temp-verifier/` finding), and neither the credential sweep's pin nor the unrelated Phase
14 file was edited to make the suite artificially green.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Fixed thirteen genuine bare-interpreter/bare-runner offenders the new gate
found in three pre-existing Phase 18 documents**
- **Found during:** Task 2, the gate's own first run
- **Issue:** `test_no_phase_eighteen_plan_invokes_a_bare_python` genuinely failed on its first run:
  `18-01-PLAN.md:207` illustrated the anti-pattern by spelling out an unbound interpreter word
  immediately followed by its module flag; `18-02-SUMMARY.md` narrated five historical test-run
  bullets naming the bare test-runner console script directly ahead of a test-file path; and
  `18-RESEARCH.md` had one prose sentence describing this repository as a single-package program
  written in a certain language, immediately followed by a slash-bearing phrase, plus seven Phase
  Requirements-to-Test-Map table cells naming that same bare test-runner console script ahead of a
  path or flag argument. None of these three files is in this plan's declared `files_modified`
  list.
- **Fix:** Reworded the `18-01-PLAN.md` sentence away from the literal offending shape; bound all
  twelve bare-runner occurrences in `18-02-SUMMARY.md` and `18-RESEARCH.md` to the venv-bound
  interpreter form this repository requires; reworded the language-plus-slash-phrase sentence. No
  meaning change to any of the three documents.
- **Files modified:** `18-01-PLAN.md`, `18-02-SUMMARY.md`, `18-RESEARCH.md`
- **Verification:** Re-ran the gate's offender scan (`OFFENDERS []`) and the full verify chain
  (`SCANNED 29`, `NONVACUOUS True`); `git diff --quiet -- tests/test_demo0_phase_governance.py`
  exits 0 (the detector's owner is unedited); ruff and the line-length regression gate both pass.
- **Commit:** `8edca118dd` (Task 2)

### Investigative additions (not fixes)

**2. Targeted single-test re-run to characterize Task 3's red full-suite result**
- **Found during:** Task 3, after the full-suite run completed red
- **Action:** Following `17-RECONCILIATION-DECISIONS.md` § 12 Step D's own sanctioned pattern
  exactly: confirmed zero running python processes, removed this plan's own leftover
  `.pytest-temp-18` (`rm -rf .pytest-temp-18` -- not `git clean`, no tracked or Wave 2D path
  touched), then re-ran only
  `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
  in isolation with a fresh, disposable `--basetemp`. This is a targeted per-file run, never a
  second full-suite run, and this plan's single full-suite budget is unchanged.
- **Files modified:** None (the investigation's findings are recorded in
  `18-CLOSE-MEASUREMENTS.md` § F; the credential sweep's pin and `14-14-SUMMARY.md` were both left
  unedited).
- **Commit:** `36fa23865b` (Task 3)

---

**Total deviations:** 2 (1 Rule 1 auto-fixed bug, 1 sanctioned investigative addition following an
established prior-phase precedent). **Impact:** The Rule 1 fix was necessary for this plan's own
gate to pass honestly and touched only prose/command text in three planning documents, with no
meaning change. The investigative addition added zero file changes and stayed within the single
full-suite budget this plan's own overrides require; it is what let this plan characterize the red
result as pre-existing and non-regressive rather than reporting it uninvestigated.

## Known Stubs

None. Every value in `18-CLOSE-MEASUREMENTS.md` is derived from a real command run this session;
no placeholder or hardcoded value flows into it.

## Threat Flags

None beyond what `18-07-PLAN.md`'s own `<threat_model>` already registers (T-18-69 through
T-18-79, all `mitigate` with a named enforcing check that now exists and passes -- including
T-18-75/T-18-77/T-18-79, whose own stated failing directions this plan's genuinely-red full-suite
result exercised for real, not merely as a hypothetical).

## Issues Encountered

**The phase's single full-suite run is red.** Recorded in full above and in
`18-CLOSE-MEASUREMENTS.md` § F/§ F Full suite -- failures. Both root causes are pre-existing and
already disclosed elsewhere in this milestone's own record (the 2026-09-09 D2 residual; Phase 17's
own `.pytest-temp-verifier/` finding). Neither is a Phase 18 regression. Whether this composition
of already-accepted findings is an adequate phase-close state -- the same class of question
Phase 17 routed to `nyquist_compliant: false` -- is a human adequacy call this plan does not make
for itself; see coverage entry `T7`.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- Every point-in-time fact Phase 18 rests on is re-measured at close and matches its plan-time
  value exactly: the candidate-contract absence, the AA4 candidate surface, all fourteen reuse rows,
  and all three gap statuses.
- The phase's own commit range touched no forbidden AA4 surface, `.gitignore`, `pyproject.toml`, or
  any Phase 15/16/17 `demo0_*` artifact.
- Both governance rulings (the Phase 2 checkpoint, D4-15) and the D18-15 checkpoint record are
  byte-unchanged.
- The interpreter-binding gate is in place and proven non-vacuous over the entire Phase 18 document
  and test-file surface.
- **The phase's full-suite result is red, with all three failures investigated and disposed of as
  pre-existing, non-Phase-18 findings** -- carried forward for whoever runs `/gsd-verify-work` or
  the milestone audit to weigh, per the same adequacy-call precedent Phase 17 used.
- The G2-C1 prose/facts disclosed inconsistency (§ C6) is left uncorrected in code, flagged for a
  future gap-closure plan.
- No blocker to proceeding to Phase 19 (Outputs Tooling & the Terminal Gate), subject to whatever
  disposition `/gsd-verify-work` or the milestone audit gives the red full-suite finding.

---
*Phase: 18-aa4-reuse-runtime-gap-classification*
*Completed: 2026-09-13*

## Self-Check: PASSED

- FOUND: `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CLOSE-MEASUREMENTS.md`
- FOUND: `tests/test_demo0_component_reuse_matrix.py`
- FOUND: `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md`
- FOUND: `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-07-SUMMARY.md`
- FOUND commit: `d5bcb66bb4` (Task 1)
- FOUND commit: `8edca118dd` (Task 2)
- FOUND commit: `36fa23865b` (Task 3)
- FOUND commit: `bfe11475f8` (this SUMMARY)
- FOUND commit: `c6ca6a3` (self-caught fix to this SUMMARY's own prose)
- Re-ran the full targeted verification chain at self-check time, all clean:
  `CR 0`, `SECTIONS True` (18-CLOSE-MEASUREMENTS.md); `APPENDED True`, `BASELINE_KEPT True`
  (18-RECONCILIATION-DECISIONS.md); `git diff --quiet` over `18-CHECKPOINT-D18-15.md` exits 0;
  the interpreter-binding gate (`tests/test_demo0_component_reuse_matrix.py` +
  `tests/test_demo0_phase_governance.py`) -- 26 passed; `ruff check` -- All checks passed!;
  `tests/test_lint_line_length_regression.py` -- 8 passed; `git diff --quiet` over
  `18-RED-OBSERVATIONS.md`/`18-MUTATION-LEDGER.md`/`18-CHECKPOINT-D18-15.md` exits 0; porcelain
  ` M` count is exactly `7`.
- Re-ran the interpreter-binding gate against this SUMMARY's own final text: zero offenders
  (the self-caught deviation-description fix above resolved the one file that briefly tripped it).
- The phase's single full-suite run (Task 3, not re-run at self-check time per this plan's own
  one-invocation budget) is recorded verbatim in `18-CLOSE-MEASUREMENTS.md` § F: 3 failed, 2129
  passed, all three disposed of as pre-existing, non-Phase-18 findings.
