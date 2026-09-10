---
phase: 15-authority-resolution-discovery
plan: 18
subsystem: authority-resolution
tags: [gap-closure, population-gate, blob-authority, mutation-harness, monkeypatch-seam]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "15-16's evaluate_authoritative_population (CR-05, the read_mode/commit-gated authority check) and 15-REVIEW-GAPCLOSURE.md's GC-WR-01 finding against it"
provides:
  - "evaluate_authoritative_population(*, ems_repository_root, commit) -- the gate now performs its own load_population_sources call and accepts no caller-supplied population content or read_mode label"
  - "A full-40-hex-object-name validation (_FULL_COMMIT_RE) ahead of any read, refusing None/empty/malformed/uppercase/non-str commits before load_population_sources is ever called"
  - "A refuse-not-raise loader-result contract: a non-dict or a dict missing catalog/corroborator/load_error/read_mode is BLOCKED by name, never a KeyError past the gate's own boundary"
  - "The enshrined bypass test rewritten to assert refusal, plus two new tests and a structural signature pin, all four non-vacuous by a neutralised-control RED per guard"
affects: [16-authority-matrix-and-eligibility, any-future-plan-calling-evaluate_authoritative_population]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Module-global call from inside the gate itself (load_population_sources(...), the bare name, not self.-qualified) so the mutation harness's apply_mutant seam (module-attribute setattr) still reaches the call from inside the now-impure evaluate_authoritative_population"
    - "Scratch-copy neutralisation of a whole function, swapped in via monkeypatch.setattr(module, 'evaluate_authoritative_population', <copy-with-one-arm-removed>), then the real, unmodified, on-disk test function is run against it in-process -- extends the CR-06-precedent pattern (module-attribute neutralisation) from a helper predicate to the gate function itself"
    - "sha256 content-hash proof of tracked-file non-mutation, used instead of git diff --quiet where a prior uncommitted, legitimate edit in the same task already makes git diff --quiet report dirty"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_population_gate.py
    - src/hayes_verify/demo0_authority_record.py
    - tests/test_demo0_population_gate.py
    - tests/test_demo0_authority_record.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "The public signature drops the caller-supplied sources dict entirely (*, ems_repository_root, commit) rather than adding a read-commit-binding field to it, per the plan's own D15-01 reading: 'blob authority must come from something the gate itself controls, not from a label' -- a bound-but-still-caller-supplied dict was rejected as still leaving a label the caller could fabricate"
  - "The trust boundary (in-process monkeypatch of g.load_population_sources, which the mutation harness depends on) is explicitly accepted, not mitigated -- T-15-305 in the threat model, carried from the plan; Python offers no in-process isolation against it, and the row-4 read_mode backstop still refuses a working-tree label reaching that same seam"
  - "Leg 3's neutralisation removes only the missing-key half of arm 3 (keeping the not-a-dict guard), because removing both would make the non-dict leg of the named test raise TypeError on list indexing before ever reaching a missing-key leg -- narrower neutralisation isolates the exact guard named in Task 2's own instruction"

requirements-completed: [AUTH-03]

# Metrics
duration: "~1h (Task 1 RED capture + fix + GREEN rewrite + verification; Task 2 signature pin + neutralised-control harness + verification)"
completed: 2026-09-10
---

# Phase 15 Plan 18: Close GC-WR-01 -- the gate performs its own blob read Summary

**`evaluate_authoritative_population` no longer accepts population content or a `read_mode` label from its caller; it validates a full-40-hex commit and reads the blob itself, closing the self-attestation bypass that let relabelled working-tree content reach `READY_FOR_SPECIFICATION`.**

## Performance

- **Duration:** ~1h
- **Completed:** 2026-09-10T20:38:35Z
- **Tasks:** 2
- **Files modified:** 5 (2 source, 2 test, 1 planning record)

## Accomplishments

- Closed GC-WR-01: `evaluate_authoritative_population`'s new signature is `(*, ems_repository_root, commit)` -- it performs its own `load_population_sources` call rather than trusting a caller-supplied `sources["read_mode"]` label, so no public caller can hand it relabelled or provenance-less content.
- A commit is validated as a full 40-hex object name (`_FULL_COMMIT_RE`, the same shape `resolve_head_commit` emits and the schema's `resolved_commit` pattern requires) before any read is attempted -- `None`, `""`, `"deadbeef"`, `"not-a-commit"`, a 39-char string, and an uppercase-hex string are all refused pre-read.
- A loader result that is not a complete blob read (non-dict, or missing any of `catalog`/`corroborator`/`load_error`/`read_mode`) is refused by name, never raises `KeyError` past the gate's own boundary -- the pre-fix defect the reviewer measured.
- `build_authority_record` no longer loads population sources itself or decides whether the commit resolved before calling the gate; it calls `evaluate_authoritative_population(ems_repository_root=..., commit=ems_identity["commit"])` directly, unconditionally.
- The enshrined bypass test (`test_a_non_blob_population_read_is_never_authority`, whose docstring previously said "the same content relabelled to the blob mode passes") is rewritten to five refusal/positive legs, none of which pass relabelled content.
- Two new tests (`test_a_malformed_or_absent_commit_is_refused_before_any_read`, `test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised`) and a structural signature pin (`test_the_authority_gate_accepts_no_population_content_from_its_caller`) are added, each shown non-vacuous by a neutralised-control RED.
- The mutation-kill harness (`tests/test_demo0_population_gate_mutation_kills.py`), which drives `g.evaluate_population` directly and never touches `evaluate_authoritative_population`, is unaffected -- confirmed by running it standalone (18 passed) both after Task 1 and after Task 2.

## Task Commits

1. **Task 1: GC-WR-01 -- rewrite the enshrined bypass test, observe RED, move blob authority inside the gate** - `df38eeeb69` (fix)
2. **Task 2: GC-WR-01 -- signature pin and neutralised-control REDs for the three new-contract guards** - `d386f9eda2` (test)

_No separate plan-metadata commit was made before this SUMMARY; the SUMMARY commit (below) is the plan's closing commit._

## Files Created/Modified

- `src/hayes_verify/demo0_population_gate.py` - `evaluate_authoritative_population` rewritten to `(*, ems_repository_root, commit)`, performs its own `load_population_sources` call, six checked arms (commit shape, loader-result dict-ness, missing keys, read_mode backstop, load_error, delegate), `_FULL_COMMIT_RE` constant added, module and function docstrings updated to name the two impure functions and the trust boundary
- `src/hayes_verify/demo0_authority_record.py` - `build_authority_record` no longer imports or calls `load_population_sources`; calls the gate unconditionally with `ems_repository_root=`/`commit=`; module docstring's CR-05 section rewritten to name GC-WR-01 and plan `15-18`
- `tests/test_demo0_population_gate.py` - `test_a_non_blob_population_read_is_never_authority` rewritten to five legs (TypeError on caller-supplied content, nonexistent-commit load failure, HEAD-commit READY, `commit=None` BLOCKED, loader-seam working-tree refusal); two new tests and the signature-pin test added; `import inspect`, `import pytest` added
- `tests/test_demo0_authority_record.py` - `test_a_population_load_failure_is_recorded_under_its_own_load_error`'s monkeypatch target moved from `demo0_authority_record.load_population_sources` (no longer an attribute of that module) to `demo0_population_gate.load_population_sources`; `demo0_population_gate` imported
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` - appended `## Plan 15-18` with Task 1's two behavioural RED runs (verbatim `AssertionError`/`KeyError` output against the pre-fix contract) and Task 2's four neutralised-control RED legs (never-committed scratchpad harness, sha256-proven non-mutating)

## Decisions Made

- Dropped the caller-supplied `sources` parameter entirely rather than adding a bound-commit field to it (see `key-decisions` above) -- the plan's own `<objective>` mandated this reading and no D15 decision changed.
- T-15-305 (in-process monkeypatch of `g.load_population_sources`) is accepted, not mitigated, per the plan's threat model -- the mutation harness depends on exactly that seam, and Python has no in-process isolation against it.
- Leg 3's neutralised-control RED removes only the missing-key half of arm 3, keeping the not-a-dict guard, so the named test's non-dict leg does not raise an unrelated `TypeError` before reaching the missing-key legs the leg is meant to isolate.

## Deviations from Plan

None - plan executed exactly as written. Both tasks matched their `<action>` and `<behavior>` blocks; all named acceptance-criteria greps and test-name checks were run and passed (see Self-Check below).

## Issues Encountered

None. The RED captures, the fix, the GREEN rewrite, and the neutralised-control REDs all behaved as the plan's `<interfaces>` and `<behavior>` blocks predicted on first attempt.

## User Setup Required

None - no external service configuration required.

## GC-WR-01 test map

| Test | Proves |
|---|---|
| `tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority` | Relabelled/caller-supplied content can never reach the gate (leg a); a nonexistent-but-well-formed commit fails with a named load error (leg b); the real HEAD commit is READY (leg c); `commit=None` is BLOCKED (leg d); even through the loader's own monkeypatch seam, a working-tree read cannot become authority (leg e) |
| `::test_a_malformed_or_absent_commit_is_refused_before_any_read` | Every malformed/absent/wrong-case commit shape is refused with zero calls to the loader (T-15-302) |
| `::test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised` | A non-dict or key-incomplete loader result is BLOCKED, never raises (T-15-303) |
| `::test_the_authority_gate_accepts_no_population_content_from_its_caller` | The signature is pinned to exactly `{ems_repository_root, commit}`, both keyword-only (T-15-301, non-vacuity via Task 2 leg 4) |
| `tests/test_demo0_authority_record.py::test_a_population_load_failure_is_recorded_under_its_own_load_error` | The named-`load_error` guarantee survives the seam moving from the record module to the gate module (T-15-304, WR-15) |

## `../ems` index measurement

- **Start:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **End:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **Unchanged.**

## Wave 2D fingerprint

- **Start:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **End:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **Equal to the recorded baseline.**

## Baseline discrepancy (disclosed per override rule 10)

The plan's `<standing_rules>` and repository overrides both cite a dispatch-time baseline of "7
modified tracked / 255 untracked". At this plan's own start, `git status --porcelain
--untracked-files=all` measured 7 modified tracked paths (matching) and **279** untracked paths,
not 255. The 7 modified tracked paths matched exactly (`examples/pilot_request.json` and the six
Wave 2D generated/script files the fingerprint command covers). The extra 24 untracked paths are
pre-existing files unrelated to this plan's surface (`.vs/`, various root-level `persist_*.py` /
`build_*.py` scratch scripts, `STATE.md`, `handoff.md`, and similar) that were already present in
the working tree before this plan started, per the environment's own git-status snapshot at
session start -- none were created or touched by this plan's own two tasks. No file this plan
edited or created falls outside the 5 tracked paths listed under `key-files.modified` above. This
is a measurement re-derivation, not a scope change, and no D15 decision is affected.

## Next Phase Readiness

- GC-WR-01 is closed with a named enforcing test for every row the plan's threat model assigned
  `mitigate`, per this repository's CLAUDE.md rule.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- `15-REVIEW.md` and `15-REVIEW-GAPCLOSURE.md` were not modified.
- Remaining round-2 gap-closure plans (15-19..15-27) are unaffected by this plan's surface; none
  of GC-WR-01's residual is scoped there per `15-REVIEW-GAPCLOSURE.md`.

## Self-Check

- `src/hayes_verify/demo0_population_gate.py` -- FOUND, modified
- `src/hayes_verify/demo0_authority_record.py` -- FOUND, modified
- `tests/test_demo0_population_gate.py` -- FOUND, modified
- `tests/test_demo0_authority_record.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND, modified
- Commit `df38eeeb69` -- FOUND in `git log --oneline`
- Commit `d386f9eda2` -- FOUND in `git log --oneline`
- `tests/test_demo0_population_gate.py`, `tests/test_demo0_authority_record.py`,
  `tests/test_demo0_population_gate_mutation_kills.py`, `tests/test_demo0_*.py` (combined, 172),
  `tests/test_lint_line_length_regression.py`, `tests/test_portfolio_enforced_claim_gate.py`,
  `tests/test_demo0_phase_governance.py` -- all exit 0 as run in this session (see task narration)

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
