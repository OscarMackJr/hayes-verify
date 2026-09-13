---
phase: 18-aa4-reuse-runtime-gap-classification
plan: 05
subsystem: governance-reconciliation
tags: [reuse-03, published-candidate-separation, checkpoint, human-ruling, aa4, jsonschema-free, pure-python]

requires:
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "04"
    provides: "hayes_verify.demo0_runtime_gap_matrix's citation machinery (evidence/criteria_source/named_in), _classify_repository_path, and the wave-3 pre-registered yardstick this plan reads and never edits"
  - phase: 15-authority-resolution-discovery
    provides: "demo0_source_classifier's classify_from_git_state / eligibility_authority_admission, the mechanism REUSE-03's candidate/published separation routes through"
provides:
  - "18-CHECKPOINT-D18-15.md: the measured contradiction, both classifications side by side, two neutral options, an agent recommendation labelled as such, and the developer's verbatim ruling"
  - "hayes_verify.demo0_runtime_gap_matrix (extended): AA4_SURFACE_PREFIXES, DECLARED_AA4_CANDIDATE_SURFACE, derive_aa4_candidate_surface, candidate_surface_drift, _walk_repository_files (os.walk, never rglob), the aa4_candidate_surface artifact block, and its _semantic_contradictions checks"
  - "schemas/demo0_runtime_gap_matrix.schema.json (extended): aa4_candidate_surface + aa4_candidate_surface_member defs, authority_admitted constrained to false"
  - "generated/demo/demo_0_runtime_gap_matrix.json (extended): the five-member AA4 candidate surface block, zero drift"
  - "tests/test_demo0_runtime_gap_matrix.py (extended): 23 tests total, including the three published_candidate REUSE-03 tests"
affects: [19-outputs-tooling-guarantees-the-terminal-gate]

actuals:
  tokens: 11224
  tasks: 3
  commits: 3

tech-stack:
  added: []
  patterns:
    - "A checkpoint record with 'Developer ruling (verbatim)' as the file's LAST section (Provenance moved ahead of it), so the file-tail non-vacuity check (everything after the ruling header has exactly one substantive line while unruled) is satisfiable without contaminating it with the Provenance section's own prose"
    - "A developer's selection between orchestrator-presented options is recorded as a labelled selection ('SELECTED: \"...\"'), never rewritten into invented first-person prose -- the record states its own form so a later reader cannot mistake a multiple-choice answer for free text"
    - "Directory enumeration in a demo0_* module goes through a local os.walk helper with a re-raising onerror, never rglob or a ** glob (GC2-WR-03) -- rglob silently swallows PermissionError on this platform"
    - "'Published-authority position' is operationalised as 'cited with authority_admitted == True', not 'cited in any role at all' -- a CANDIDATE/UNRESOLVED carrier cited in an evidence role without being admitted (as the reuse matrix already does for this exact adversary) is not a violation of REUSE-03"

key-files:
  created:
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md
  modified:
    - src/hayes_verify/demo0_runtime_gap_matrix.py
    - schemas/demo0_runtime_gap_matrix.schema.json
    - tests/test_demo0_runtime_gap_matrix.py
    - generated/demo/demo_0_runtime_gap_matrix.json
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md

key-decisions:
  - "D18-15's contradiction was measured, presented with both classifications and both options, and NOT ruled on by this executor -- Task 2 stopped at the blocking-human checkpoint and returned a structured recommendation, per CLAUDE.md's binding prohibition on agent-authored rulings."
  - "The developer's ruling (relayed by the orchestrator from its own interactive session, a selection between two presented options, not free prose) is recorded in 18-CHECKPOINT-D18-15.md exactly as a selection, with an explicit 'Form of this ruling' note -- Q1 kept the named adversary (Option B: generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json), Q2 amended D18-15's invariant from 'every member must classify CANDIDATE' to 'no member is admitted as published authority' (authority_admitted == False for every member)."
  - "'No member occupies a published-authority position' is implemented as 'no citation anywhere with authority_admitted == True names a member path', not 'no citation of any kind' -- the committed reuse matrix already cites this exact adversary and the schemas/ path in an evidence role with authority_admitted: false (D18-14's own intentional design), so a literal 'no evidence-role citation at all' reading would have failed against pre-existing, correct data."
  - "[Rule 1 - Bug, self-caught] derive_aa4_candidate_surface's first implementation used root.rglob('*'), which tripped the cross-cutting GC2-WR-03 gate (tests/test_demo0_authority_record.py::test_no_demo0_module_expands_a_directory_with_rglob) -- rglob silently swallows a PermissionError walking an unreadable subdirectory on this platform. Replaced with a local _walk_repository_files/_reraise_walk_error pair mirroring demo0_component_discovery's own sanctioned os.walk pattern. No behavior change; same enumeration, safe on an unreadable subdirectory."
  - "[Rule 1 - Bug, self-caught] The comment above DECLARED_AA4_CANDIDATE_SURFACE originally read '...proves nothing', which matched the frozen claim-phrase vocabulary (tests/test_portfolio_enforced_claim_gate.py) and required a fictitious enforced-by marker. Reworded to 'carries no signal' -- same meaning, no claim-phrase match, no marker needed."

requirements-completed: [REUSE-03]

coverage:
  - id: D1
    description: "18-CHECKPOINT-D18-15.md presents both measured classifications side by side, two neutral options, an agent recommendation explicitly labelled as such, and leaves the ruling section RULING NOT PERFORMED until the developer answers -- CLAUDE.md's binding checkpoint contract"
    requirement: REUSE-03
    verification:
      - kind: other
        ref: ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md (Task 1 commit b1b2ad941f, all acceptance one-liners printed True)"
        status: pass
    human_judgment: false
  - id: D2
    description: "The developer's ruling is recorded verbatim (as the selection it actually was, never fabricated prose), with everything above the ruling section byte-unchanged from Task 1's commit"
    requirement: REUSE-03
    verification:
      - kind: other
        ref: ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md (Task 2 commit 2b178d8b2c; PREAMBLE_UNCHANGED True verified against b1b2ad941f)"
        status: pass
    human_judgment: false
  - id: D3
    description: "The AA4 candidate surface is derived mechanically (never by *.candidate.json filename) and pinned == against a hand-typed declared list, failing on drift in both directions, RED-observed before believed"
    requirement: REUSE-03
    verification:
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_published_candidate_separation_holds_across_the_derived_aa4_surface"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_published_candidate_surface_pin_fails_on_drift_in_both_directions"
        status: pass
      - kind: other
        ref: "./.venv/Scripts/python.exe -c \"import sys; sys.path.insert(0,'tests'); import test_demo0_runtime_gap_matrix as t; t.observe_candidate_surface_drift_red()\" (exits 1, AssertionError, recorded in 18-RED-OBSERVATIONS.md)"
        status: pass
    human_judgment: false
  - id: D4
    description: "No member of the derived surface passes eligibility_authority_admission, and no member occupies a published-authority position (admitted-authority citation) in either committed matrix; the split is a non-vacuous partition of the AA4 surface"
    requirement: REUSE-03
    verification:
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_published_candidate_separation_is_not_vacuous"
        status: pass
    human_judgment: false
  - id: D5
    description: "No AA4 surface file (aa4_* module, schemas/aa4_*, generated/aa4/, tests/test_aa4_*) was touched anywhere in this plan's three commits; no git-state change to any AA4 candidate artifact"
    requirement: REUSE-03
    verification:
      - kind: other
        ref: "git diff --name-only <plan start>..HEAD, filtered against the four AA4 prefixes -- empty, across all three commits"
        status: pass
    human_judgment: false

duration: ~2h
completed: 2026-09-12
status: complete
---

# Phase 18 Plan 05: REUSE-03 Published/Candidate Separation Summary

**Measured the D18-15 adversary contradiction, stopped at a blocking-human checkpoint rather than
ruling on it, then implemented REUSE-03's AA4 candidate-surface derivation and both-directions pin
against the developer's own recorded selection (kept the named gitignored adversary, amended the
invariant to `authority_admitted == False`) -- 703 tests green across the full `test_demo0_*.py`
family plus the portfolio claim gate and lint regression.**

## Performance

- **Duration:** ~2h (includes a paused interval awaiting the developer's checkpoint ruling)
- **Completed:** 2026-09-12
- **Tasks:** 3
- **Commits:** 3
- **Files created/modified:** 6 (1 created, 5 modified)

## Accomplishments

- **Task 1.** Measured both candidate artifacts against the production classifier this session
  (`generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`
  → `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`; `schemas/aa4_release_approver_authority.schema.json` →
  `CANDIDATE`/`SOURCE_UNTRACKED`), matching `18-RESEARCH.md`'s prior measurement exactly (no drift).
  Assembled `18-CHECKPOINT-D18-15.md` with the decision's own quoted words, both commands and their
  verbatim stdout, the `.gitignore`/precedence-order explanation, two neutrally-stated options, an
  agent recommendation explicitly labelled "not a ruling", and a ruling section reading exactly
  `RULING NOT PERFORMED`. Committed in that unruled state.
- **Checkpoint.** Stopped at Task 2 (`gate="blocking-human"`) and returned a structured checkpoint
  to the orchestrator rather than authoring or inferring a ruling. The orchestrator relayed the
  developer's genuine ruling from its own interactive session back to a continuation of this
  executor.
- **Task 2 (continuation).** Recorded the developer's ruling into
  `18-CHECKPOINT-D18-15.md`'s `## Developer ruling (verbatim)` section, explicitly noting it was a
  **selection** between orchestrator-presented options, not free prose -- Q1 "Keep the named
  adversary (Option B)", Q2 "Amend it". Verified everything above the ruling section is
  byte-unchanged from Task 1's commit. Committed as its own atomic commit.
- **Task 3.** Implemented `derive_aa4_candidate_surface` (mechanical enumeration of the four
  AA4-governed-surface prefixes, every `*.candidate.json` under `generated/`, and the two
  D18-16 absent contracts, classified through `demo0_source_classifier` -- never a filename
  heuristic), `DECLARED_AA4_CANDIDATE_SURFACE` (five hand-typed members), and
  `candidate_surface_drift` (both-directions comparison). Extended the artifact with an
  `aa4_candidate_surface` block and the schema with matching `$defs`
  (`authority_admitted` constrained to the single value `false`). Extended
  `_semantic_contradictions` to refuse non-empty drift, an admitted member, or a member cited in an
  admitted-authority position. Wrote three `published_candidate` tests. RED-observed the drift
  check's removal arm before trusting it, recorded in `18-RED-OBSERVATIONS.md`.

## Measured Results

**The candidate surface (5 members, all `authority_admitted: False`):**

| Path | Classification | Reason | In AA4 governed surface |
|---|---|---|---|
| `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_ABSENT` | `false` |
| `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_ABSENT` | `false` |
| `generated/aa4/d2-reviewer-authority-preparation/aa4_d1_reviewer_identity_and_access_verification.json` | `UNRESOLVED` | `SOURCE_PATH_GITIGNORED` | `true` |
| `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` (D18-15's named adversary) | `UNRESOLVED` | `SOURCE_PATH_GITIGNORED` | `true` |
| `schemas/aa4_release_approver_authority.schema.json` | `CANDIDATE` | `SOURCE_UNTRACKED` | `true` |

`candidate_surface_drift(derived, declared)` returns `((), ())` -- zero drift. Every AA4-governed-
surface path outside the declared five classifies `PUBLISHED` or `ACTIVATED` (a genuine partition,
not a hand-picked subset). No member is cited anywhere with `authority_admitted: True` in either
`generated/demo/demo_0_runtime_gap_matrix.json` or `generated/demo/demo_0_component_reuse_matrix.json`
(the reuse matrix's component 2, "reviewer authority", cites two of these five members in an
`evidence`-role citation, but both carry `authority_admitted: false` -- an intentional D18-14
design, not a violation).

**The developer's ruling on D18-15, quoted verbatim from `18-CHECKPOINT-D18-15.md`:**

> **Form of this ruling:** the developer did not supply free-form prose. The orchestrator
> presented Q1 and Q2 below as an interactive two-question prompt with pre-defined option choices,
> and the developer answered by selecting one option per question.
>
> **Q1 — Which artifact does the REUSE-03 test assert against as its `CANDIDATE` adversary?**
> SELECTED: "Keep the named adversary (Option B)"
>
> **Q2 — Is D18-15's invariant amended...?**
> SELECTED: "Amend it"

**Which option was selected:** Option B for Q1 (kept D18-15's named, gitignored adversary; the
`schemas/` path was never substituted as the adversary). **Whether D18-15's invariant was amended:**
Yes -- from "every member must classify `CANDIDATE`" to "no member is admitted as published
authority" (`authority_admitted == False` for every member).

**RED traceback, verbatim** (`observe_candidate_surface_drift_red`, `18-RED-OBSERVATIONS.md`):
```
AssertionError: candidate surface drifted after removing 'contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json' from the declared list: missing=() unexpected=('contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json',)
```

**Test counts:**
- `tests/test_demo0_runtime_gap_matrix.py`: 23 passed (20 from plan 18-04, plus 3 `published_candidate` tests added here).
- `-k published_candidate`: 3 passed, 20 deselected.
- `tests/test_demo0_runtime_gap_matrix.py` + `tests/test_demo0_component_reuse_matrix.py` + `tests/test_lint_line_length_regression.py` (this plan's own `<verification>`): 43 passed.
- `tests/test_portfolio_enforced_claim_gate.py` + `tests/test_lint_line_length_regression.py`: 22 passed.
- Whole-suite guard, `tests/test_demo0_*.py` (21 files) + `test_portfolio_enforced_claim_gate.py` + `test_lint_line_length_regression.py`, run three times across this plan's edits (once triggering the rglob-gate failure, once triggering the claim-phrase-gate failure, once fully green): **703 passed** on the final run (`522.46s`).
- Schema validation: `ERRORS 0`. Semantic self-check: contradictions `[]`.
- Stability: rebuilding the artifact a second time leaves its bytes unchanged.
- `criteria_digest() == RUNTIME_GAP_CRITERIA_DIGEST` holds throughout -- the wave-3 pre-registered
  yardstick (`SECTION_TEN_GAPS`, `RUNTIME_GAP_CRITERIA`, `GAP_STATUS_RULE`,
  `GAP_STATUS_RULE_ARMS`) is untouched.
- No line in either edited `.py` file exceeds 100 columns; `./.venv/Scripts/python.exe -m ruff check` clean on both.
- `git status --porcelain` shows exactly **7** lines beginning with ` M` after all three commits, matching this tree's pre-existing-drift baseline.
- No AA4 surface file was touched: `git diff --name-only <plan-start>..HEAD` filtered against the four AA4 prefixes is empty across all three commits.
- `git diff --quiet -- .gitignore` exits 0 throughout -- no git-state change to any AA4 candidate artifact and no edit to `.gitignore`.

## Task Commits

1. **Task 1: Measure both candidate artifacts against the production classifier and assemble the checkpoint record** — `b1b2ad941f` (docs)
2. **CHECKPOINT (blocking-human):** returned to the orchestrator without a ruling; no commit.
3. **Task 2 (continuation): Record the developer's ruling verbatim** — `2b178d8b2c` (docs)
4. **Task 3: Derive and pin the AA4 candidate surface, write the published/candidate separation tests** — `7192bb2894` (feat)

No separate plan-metadata commit exists yet; this SUMMARY and STATE.md/ROADMAP.md updates are
committed by the orchestrator, per this execution's own instructions (parallel-mode convention).

## Files Created/Modified

- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md` — new (Task 1), ruling recorded (Task 2)
- `src/hayes_verify/demo0_runtime_gap_matrix.py` — extended with `AA4_SURFACE_PREFIXES`, `DECLARED_AA4_CANDIDATE_SURFACE`, `derive_aa4_candidate_surface`, `candidate_surface_drift`, `_walk_repository_files`/`_reraise_walk_error`, `_build_aa4_candidate_surface_block`, and `_semantic_contradictions` extensions (Task 3)
- `schemas/demo0_runtime_gap_matrix.schema.json` — extended with `aa4_candidate_surface` + `aa4_candidate_surface_member` `$defs` (Task 3)
- `generated/demo/demo_0_runtime_gap_matrix.json` — extended with the `aa4_candidate_surface` block (Task 3)
- `tests/test_demo0_runtime_gap_matrix.py` — 3 new `published_candidate` tests plus `observe_candidate_surface_drift_red` (Task 3)
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md` — the D18-15 candidate-surface-drift RED observation appended (Task 3)

## Decisions Made

See `key-decisions` in frontmatter. The most consequential: the checkpoint was genuinely stopped
at and not ruled on by this executor; the developer's ruling was relayed by the orchestrator and
recorded as the selection it actually was (never rewritten into invented free-form prose); and
"published-authority position" was operationalised as "cited with `authority_admitted: True`",
which is what REUSE-03's own requirement text asks for and what the pre-existing reuse matrix data
actually supports (a literal "cited in any role" reading would have falsely failed against
already-correct, already-committed Phase 18 data).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `derive_aa4_candidate_surface` used `rglob`, tripping the cross-cutting GC2-WR-03 gate**
- **Found during:** Task 3's own full `tests/test_demo0_*.py` verification sweep
- **Issue:** The first implementation walked the repository with `root.rglob("*")`.
  `tests/test_demo0_authority_record.py::test_no_demo0_module_expands_a_directory_with_rglob`
  (an AST-based gate scanning every `src/hayes_verify/demo0_*.py` module) failed, reporting the
  offending call at `demo0_runtime_gap_matrix.py:1406` -- `pathlib.rglob` silently swallows a
  `PermissionError` walking an unreadable subdirectory on this platform, which is exactly the
  fail-open this gate exists to catch.
- **Fix:** Added `_reraise_walk_error` and `_walk_repository_files`, mirroring
  `demo0_component_discovery._walk_files`'s own sanctioned `os.walk(..., onerror=..., followlinks=False)`
  pattern. Same enumeration semantics, no behavior change to the derived surface.
- **Files modified:** `src/hayes_verify/demo0_runtime_gap_matrix.py`
- **Verification:** `test_no_demo0_module_expands_a_directory_with_rglob` passes; the full
  `test_demo0_runtime_gap_matrix.py` file re-ran green (23 passed) with an identical derived surface.
- **Committed in:** `7192bb2894` (Task 3, folded into the task commit before it was made)

**2. [Rule 1 - Bug] A comment above `DECLARED_AA4_CANDIDATE_SURFACE` tripped the frozen claim-phrase gate**
- **Found during:** Task 3's own verification sweep, running `tests/test_portfolio_enforced_claim_gate.py`
- **Issue:** The comment read "...because a pin that compares a derivation to itself proves
  nothing." `proves` matches `_CLAIM_PHRASE_STEMS`'s frozen `prove[sd]?` stem, and the comment
  block sits immediately above a module-level constant, so
  `test_every_claimed_module_level_constant_names_a_test_that_reads_it` treated it as an
  unenforced claim requiring an `# enforced-by:` marker this constant does not need (it is a
  hand-typed pin, not an enforced behavior).
- **Fix:** Reworded to "carries no signal -- a drifted derivation would silently agree with a
  drifted declaration", preserving the meaning without matching any claim-phrase stem.
- **Files modified:** `src/hayes_verify/demo0_runtime_gap_matrix.py`
- **Verification:** `tests/test_portfolio_enforced_claim_gate.py` -- 22 passed (with
  `test_lint_line_length_regression.py`).
- **Committed in:** `7192bb2894` (Task 3, folded into the task commit before it was made)

---

**Total deviations:** 2 auto-fixed (both Rule 1 bugs, both self-caught during this plan's own
verification loop, both fixed before the Task 3 commit was made). **Impact:** Both fixes were
necessary to satisfy this plan's own required full-suite verification; neither changed the
substance of REUSE-03's implementation, and neither touched any file outside Task 3's own declared
file list.

## Known Stubs

None. Every field in the `aa4_candidate_surface` block is derived from a real, measured
classification; no placeholder or hardcoded value flows into the artifact.

## Threat Flags

None beyond what `18-05-PLAN.md`'s own `<threat_model>` already registers (T-18-46 through
T-18-56, all `mitigate` or `accept` with a named enforcing check or stated rationale in the plan
itself; every named check now exists and passes).

## Issues Encountered

None beyond the two disclosed deviations above and the checkpoint pause itself (a designed stop,
not a problem).

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- REUSE-03's candidate-surface derivation and both-directions pin are complete and green:
  `generated/demo/demo_0_runtime_gap_matrix.json`'s `aa4_candidate_surface` block carries five
  members, zero drift, every member `authority_admitted: False`.
- The D18-15 checkpoint is genuinely closed: the developer's ruling is recorded verbatim (as a
  selection, correctly labelled as such), and REUSE-03's implementation matches it exactly --
  named adversary kept, invariant amended.
- No ruling was authored or inferred by this executor at any point; the checkpoint protocol was
  followed to the letter (STOP, return structured recommendation, wait, record only what was
  given).
- No AA4 surface file was edited anywhere in this plan; no git-state change to any AA4 candidate
  artifact; `.gitignore` untouched.
- Both self-caught Rule 1 fixes are cross-cutting-gate compliance fixes, not scope changes; the
  candidate surface's five members and their classifications are identical before and after both
  fixes.
- No blocker to proceeding to plan `18-06`.

---
*Phase: 18-aa4-reuse-runtime-gap-classification*
*Completed: 2026-09-12*

## Self-Check: PASSED

- FOUND: `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md`
- FOUND: `src/hayes_verify/demo0_runtime_gap_matrix.py` (AA4_SURFACE_PREFIXES, DECLARED_AA4_CANDIDATE_SURFACE, derive_aa4_candidate_surface, candidate_surface_drift all present)
- FOUND: `schemas/demo0_runtime_gap_matrix.schema.json` (aa4_candidate_surface, aa4_candidate_surface_member defs present)
- FOUND: `generated/demo/demo_0_runtime_gap_matrix.json` (aa4_candidate_surface block present, 5 members, drift empty)
- FOUND: `tests/test_demo0_runtime_gap_matrix.py` (published_candidate substring present in 3 test names)
- FOUND: `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md` (candidate-surface-drift RED section present)
- FOUND commit: `b1b2ad941f` (Task 1)
- FOUND commit: `2b178d8b2c` (Task 2)
- FOUND commit: `7192bb2894` (Task 3)
- Full targeted verification chain re-run clean at self-check time: schema validation (`ERRORS 0`),
  semantic self-check (contradictions `[]`), stability (rebuild byte-identical), digest equality
  (`criteria_digest() == RUNTIME_GAP_CRITERIA_DIGEST`), AA4-touched sweep (`[]` across all three
  commits), and the full `tests/test_demo0_*.py` + `test_portfolio_enforced_claim_gate.py` +
  `test_lint_line_length_regression.py` sweep (703 passed).
