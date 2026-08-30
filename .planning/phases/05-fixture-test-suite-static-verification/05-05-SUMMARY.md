---
phase: 05-fixture-test-suite-static-verification
plan: 05
subsystem: testing
tags: [pytest, ruff, credential-sweep, checkpoint-gate, git-subprocess, regex]

requires:
  - phase: 05-fixture-test-suite-static-verification (plans 01-04)
    provides: the netblock/import-confinement gate (05-01), the coverage analyser (05-02), the
      suite-wide reason-code coverage gate and governed-stops gate (05-03), and the derived
      AA4 lint-surface gate with the D5-04 extended pin (05-04)
provides:
  - a repository-wide, shape-tightened credential/key-material sweep (D5-11) covering every
    tracked-plus-untracked path, discriminating on payload shape rather than bare prefix
  - a re-derived, equality-pinned exclusion set with a per-file content guard so an exemption
    cannot become a hiding place for a real key (D5-12)
  - four mandatory controls proving the sweep fires on real-shaped material at a temp path and
    stays quiet on prose that merely discusses a prefix
  - a Phase-5-scoped copy of the checkpoint-record gate (D5-13), ready for plan 05-06's
    blocking human checkpoint
affects: [05-06-fixture-test-suite-static-verification]

tech-stack:
  added: []
  patterns:
    - "repository-wide file-content sweep derived from git ls-files + git ls-files --others --exclude-standard, read-only"
    - "shape-tightened regex (prefix + minimum payload length; PEM header with backreferenced matching END) replacing bare-prefix substring matching"
    - "expected-control assembly from fragments at call time, so no complete offending literal exists in the sweep's own source"
    - "phase-scoped copy (not parameterized share) of a governance-record gate, reusing the shared marker vocabulary"

key-files:
  created:
    - tests/test_aa4_suite_credential_sweep.py
    - tests/test_aa4_suite_checkpoint_record.py
  modified:
    - tests/test_aa4_suite_offline.py

key-decisions:
  - "Widened tests/test_aa4_suite_offline.py's _SANCTIONED_NETWORK_CAPABLE_IMPORTS from eight entries to nine, sanctioning tests/test_aa4_suite_credential_sweep.py's subprocess import (two read-only git ls-files invocations needed to derive the repository-wide surface), hardened via aa4_git_object_provider's own ALLOWED_GIT_ENV_NAMES/GIT_CONFIG_OVERRIDES rather than duplicating that allowlist."
  - "Re-derived the D5-12 exclusion set at execution time rather than trusting any prior document: observed 5 offenders, not CONTEXT's stated 3 -- the two additions are this phase's own 05-PATTERNS.md and 05-RESEARCH.md, which quote the control while documenting this very sweep."
  - "The known synthetic control, as it is actually embedded in the five excluded files, carries a literal two-character backslash-n escape sequence between segments (the raw source form of a quoted Python/Markdown string), not an actual newline byte -- this sweep's exclusion-equality check reconstructs that exact byte form, not the evaluated one."
  - "Both the exclusion-equality control and the two real-shaped mandatory controls assemble their expected strings from separately-declared fragments (an f-string with an interpolated key-type placeholder, or explicit chr(92) construction) so no complete PEM header-and-matching-END pair, and no complete >=36-character token, exists as a contiguous literal anywhere in this sweep's own source."
  - "Documented, rather than silently worked around: the plan's literal AST enforcing-check for the CR-06 pytest.skip placement (`n not in [getattr(f.body[-1],'value',None)]`) does not account for the skip call being the sole statement of a guarding `if unexecuted:` block -- the correct, precedented CR-06 shape. The same command returns the identical non-empty, exit-1 result against the already-shipped Phase 4 original it is modeled on, proving the defect is in the check's own design, not in this copy. The underlying property was instead verified by direct code reading, by the already-passing CR-06 regression test (`test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary`), and by a corrected structural check (recorded below) that flags Phase 3's genuinely pre-CR-06 loop-nested skip but not Phase 4's or this file's fixed shape."

patterns-established:
  - "Fragment-assembled expected-control strings (never quoted whole) as the standard way a sweep's own test file proves a detector fires without becoming its own offender."
  - "Reuse a sibling module's public git-hardening constants (ALLOWED_GIT_ENV_NAMES, GIT_CONFIG_OVERRIDES) rather than re-declaring a second allowlist when a new file needs a bounded git subprocess call."

requirements-completed: [TEST-03]

duration: 55min
completed: 2026-08-30
---

# Phase 5 Plan 05: Repository-Wide Credential Sweep and Phase 5 Checkpoint-Record Gate Summary

**Repository-wide, shape-tightened credential sweep (978→980-path surface, 5 pinned exclusions, 4 mandatory controls) plus a Phase-5-scoped copy of the checkpoint-record gate, ready for plan 05-06's blocking human ruling.**

## Performance

- **Duration:** ~55 min
- **Tasks:** 3 completed
- **Files modified:** 3 (2 created, 1 modified)

## Accomplishments

- Turned criterion 3 from a vacuous fixtures-only formality into a repository-wide sweep: derived
  surface is the sorted union of `git ls-files` and `git ls-files --others --exclude-standard`,
  read only, covering both tracked and untracked halves.
- Tightened the three patterns from bare prefixes to payload-shape-discriminating regexes: a
  `gh[ps]_`/`github_pat_` prefix bound to a minimum payload length, and a PEM header bound to a
  backreferenced matching END line for the same key type.
- Re-derived the D5-12 exclusion set at execution time (5 files, not CONTEXT's stated 3), pinned
  it by equality, and proved every excluded file's every match equals the known synthetic control
  and nothing else -- so a real key added to an excluded file still fails the gate.
- Proved the sweep fires on real-shaped material written to a `tempfile.TemporaryDirectory()` path
  (a PEM key and a token, neither ever enumerated by the sweep's own construction) and stays quiet
  on a bare prefix and an unmatched header.
- Built `tests/test_aa4_suite_checkpoint_record.py` as a Phase-5-scoped copy of Phase 4's
  checkpoint-record gate: `PHASE_DIR` and `RULING_HEADING` re-pointed, the non-vacuity guard
  re-pointed to `05-06-PLAN.md`, the four-state classifier, all seven non-vacuity controls, and
  the CR-06 loop-skip-as-final-statement structure carried over unmodified.

## Task Commits

1. **Task 1: The repository-wide shape-tightened credential sweep, its pinned exclusions, and its mandatory control** - `4654660c90` (test)
2. **Task 2: Copy Phase 4's checkpoint-record gate and re-scope it to Phase 5** - `2b65867351` (test)
3. **Task 3: Close the plan green and record the observed sweep and pin results** - `c600bebebf` (test)

## Files Created/Modified

- `tests/test_aa4_suite_credential_sweep.py` (313 lines) - the repository-wide sweep, its pinned
  exclusions, and its six tests (`test_no_real_credential_or_key_material_in_the_repository`,
  `test_the_exclusion_set_is_exactly_the_pinned_tuple`,
  `test_every_excluded_file_carries_only_the_known_synthetic_control`,
  `test_the_sweep_reports_real_shaped_material_written_to_a_temp_path`,
  `test_the_sweep_ignores_a_bare_prefix_and_an_unmatched_header`,
  `test_the_scanned_surface_reaches_untracked_paths`)
- `tests/test_aa4_suite_checkpoint_record.py` (349 lines) - Phase 5's checkpoint-record gate,
  the sibling of `tests/test_aa4_run_orchestration_checkpoint_record.py`
- `tests/test_aa4_suite_offline.py` - widened `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` 8 → 9

## Decisions Made

See `key-decisions` in frontmatter. In brief: the exclusion set drifted from CONTEXT's stated 3 to
an observed 5 (two of this phase's own planning documents now quote the control); the sanctioned
network-capable-import mapping was widened by one entry to accommodate the new sweep's bounded
`git ls-files` subprocess calls; and a defect in the plan's own literal CR-06 enforcing-check
command was found, reproduced against the already-shipped Phase 4 original, and documented rather
than worked around.

## Observed Measurements (recorded per plan's `<output>` block)

**Interpreter-origin preflight (T-1-28), run first:** resolved `hayes_verify` package location is
this repository's `src/hayes_verify`; exit 0.

**Scanned surface (measured at Task 3, after both new files were committed):**

| Measurement | Observed |
|---|---|
| `git ls-files` (tracked) | 708 |
| `git ls-files --others --exclude-standard` (untracked) | 272 |
| Sorted union (the scanned surface) | 980 |

**Offender set (re-derived at execution time, all five carrying only the known synthetic
control, zero token/fine-grained-PAT matches):**

- `.planning/phases/04-run-orchestration/04-08-SUMMARY.md`
- `.planning/phases/05-fixture-test-suite-static-verification/05-PATTERNS.md`
- `.planning/phases/05-fixture-test-suite-static-verification/05-RESEARCH.md`
- `tests/test_aa4_launcher_purity.py`
- `tests/test_aa4_run_orchestration_purity.py`

**Drift from 05-CONTEXT.md's stated three, noted explicitly:** CONTEXT names only the first, fourth,
and fifth of the above. The two additions -- this phase's own `05-PATTERNS.md` and `05-RESEARCH.md`
-- quote the known control verbatim while documenting this very sweep, exactly the reason the
05-CONTEXT.md `<exclusion_set_drift>` section anticipated re-deriving would find more than three.
**The control itself is described here, never reproduced:** an RSA-labeled PEM-fenced
header/synthetic-body/footer triple, identical in all five files, already used as the non-vacuity
proof by three prior-phase gates before this plan existed.

**`RULING_HEADING` (exact string, for plan 05-06 Task 3 to match byte-for-byte):**

```
## Checkpoint — Phase 5 vocabulary completeness (blocking human ruling on the D5-01 residual)
```

Verified present verbatim inside `05-06-PLAN.md`'s own `<ruling_heading>` block via the named
Python one-liner; exit 0.

**CR-06 loop-structure confirmation:** `pytest.skip` appears exactly once in
`tests/test_aa4_suite_checkpoint_record.py`, as the sole statement of an `if unexecuted:` block
that is itself the final top-level statement of
`test_every_phase_five_checkpoint_summary_is_in_a_permissible_state` -- never inside the
classification `for` loop. Confirmed three independent ways: (1) direct reading of the copied
function body; (2) the already-passing CR-06 regression test,
`test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary`, which
constructs exactly the pre-fix failure shape and asserts the gate still catches a later DEFECT;
(3) a corrected structural AST check (below) that recognises a skip nested inside a guarding `if`
as its branch's own final statement, run against all three checkpoint-record files.

**On the plan's literal enforcing-check command for this property** (`n not in
[getattr(f.body[-1],'value',None)]`): run exactly as specified, it printed
`['test_every_phase_five_checkpoint_summary_is_in_a_permissible_state']` and exited 1 -- not the
`[]`/exit-0 the acceptance criteria predicted. Investigated rather than worked around: the same
command, run unmodified against the already-shipped `tests/test_aa4_run_orchestration_checkpoint_
record.py` (Phase 4's original, which this task explicitly copies), printed
`['test_every_phase_four_checkpoint_summary_is_in_a_permissible_state']` and also exited 1. The
check's shallow `f.body[-1].value` comparison never matches when the last top-level statement is an
`If` node (which has no `.value` attribute at all), so it cannot distinguish the correct, guarded
CR-06 shape from a genuine defect. A corrected version, walking into the guarding `If`'s own
branches, printed `[]` for both Phase 4's original and this Phase 5 copy, and correctly flagged
Phase 3's pre-CR-06 file (`tests/test_aa4_real_evidence_checkpoint_record.py`, whose `pytest.skip`
genuinely sits inside the `for` loop) as bad. This is a bug in the plan's own literal acceptance
criterion, not in either copied file -- recorded per Rule 1, in the same shape 05-04-SUMMARY.md
recorded its `grep -c noqa` finding.

**Full suite:** `619 passed, 1 skipped` (baseline 610 + 5 new credential-sweep tests in Task 1 + 1
more in Task 3 + 4 new checkpoint-record tests in Task 2, one of which skips because
`05-06-SUMMARY.md` does not yet exist -- expected and correct per D3-29/D4-15's completion
semantics). 0 failed, 0 errors.

**Blocked run (`-p tests.aa4_suite_netblock`):** `619 passed, 1 skipped` -- identical count. 0
failed, 0 errors.

**Lint command** (`ruff check src/hayes_verify/aa4_*.py tests/aa4_*.py tests/test_aa4_*.py
tests/fixtures/aa4_*/**/*.py`): exit 0, "All checks passed!". Observed `ruff --version`:
`ruff 0.16.3`.

**D5-04 extended pin, both forms:**

| Form | Command | Exit |
|---|---|---|
| Working-tree | `git diff --quiet -- <21 paths>` | 0 |
| Committed-edit (against `PHASE_START` `586dd3d65f`) | `git diff --quiet 586dd3d65f -- <21 paths>` | 0 |

**`evidence/` absence (D4-16):** `ls evidence` reports "No such file or directory". Absent, as
required.

**`git status --porcelain \| wc -l`:** 255 before this plan's first task and 255 after the final
task commit (256 transiently, mid-Task-3, while `tests/test_aa4_suite_credential_sweep.py` carried
an uncommitted edit) -- the protected Wave 2D worktree was not shrunk or altered.

**Three prior-phase file-surface gates (D5-16):** confirmed passing as part of the 619-passed full
suite run above; no prior-phase file surface derivation changed.

**Post-SUMMARY sweep re-run:** `./.venv/Scripts/python.exe -m pytest -q
tests/test_aa4_suite_credential_sweep.py` re-run after this SUMMARY was written -- see
`## Self-Check` below.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Widened `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` to admit the new sweep's `subprocess` import**
- **Found during:** Task 1
- **Issue:** `tests/test_aa4_suite_credential_sweep.py` must run two read-only `git ls-files`
  invocations to derive the repository-wide scanned surface, which requires importing
  `subprocess`. `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_
  confined` asserts the derived offender mapping equals a pinned eight-entry dict by exact
  equality -- an unlisted ninth importer fails that gate outright.
- **Fix:** Widened `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` from eight entries to nine, adding
  `"tests/test_aa4_suite_credential_sweep.py": frozenset({"subprocess"})`, with an inline comment
  explaining the widening (the same shape of grant `aa4_git_object_provider.py` and
  `test_aa4_git_object_provider.py` already have, for the same reason: shelling out to `git`).
- **Files modified:** `tests/test_aa4_suite_offline.py`
- **Verification:** `test_suite_wide_network_capable_imports_are_confined` passes; full suite
  619 passed, 1 skipped, 0 failed.
- **Committed in:** `4654660c90` (Task 1 commit)

**2. [Rule 2 - Missing Critical] Hardened the new sweep's `git ls-files` subprocess calls against ambient-environment redirection**
- **Found during:** Task 1
- **Issue:** A naive `subprocess.run(["git", "ls-files"], ...)` inherits the calling process's
  entire environment. `src/hayes_verify/aa4_git_object_provider.py`'s own docstring documents
  (CR-02/CR-03, a real Phase 2 code-review finding, not a hypothetical) that ambient
  `GIT_DIR`/`GIT_WORK_TREE` silently override `-C`, and an injected `core.fsmonitor` can make an
  allowlisted read-only verb execute an arbitrary program.
- **Fix:** Reused (not duplicated) that module's public `ALLOWED_GIT_ENV_NAMES` and
  `GIT_CONFIG_OVERRIDES` constants: the child git's environment is rebuilt from the allowlist and
  the seven `-c` config overrides are passed before the verb, exactly as
  `aa4_git_object_provider._run_git` does. The verb itself is the fixed literal `"ls-files"`, never
  a caller-supplied string, so no separate verb allowlist was needed.
- **Files modified:** `tests/test_aa4_suite_credential_sweep.py`
- **Verification:** `test_no_real_credential_or_key_material_in_the_repository` and
  `test_the_scanned_surface_reaches_untracked_paths` both pass, deriving the surface through the
  hardened call path.
- **Committed in:** `4654660c90` (Task 1 commit)

**3. [Rule 1 - Bug in plan's literal acceptance criterion] The CR-06 `pytest.skip`-placement AST check does not match the correct, precedented shape**
- **Found during:** Task 2
- **Issue:** The plan's stated enforcing check for "pytest.skip is the last statement of its
  function, not inside a loop" compares the skip `Call` node against
  `getattr(f.body[-1], 'value', None)`. When the skip is (correctly) the sole statement of a
  guarding `if unexecuted:` block that is itself the function's final top-level statement -- the
  exact CR-06 shape both Phase 4's original and this Phase 5 copy use -- `f.body[-1]` is an `ast.If`
  node, which has no `.value` attribute at all, so the comparison can never succeed and the check
  always reports the function as bad.
- **Fix:** Did not alter the copied file to satisfy a flawed check. Verified the underlying
  property three independent ways (direct reading, the pre-existing CR-06 regression test, and a
  corrected AST check that walks into the guarding `If`'s branches) -- see "Observed Measurements"
  above for the full account, including the corrected check's output against all three
  checkpoint-record files.
- **Files modified:** none (investigation and documentation only)
- **Verification:** the corrected structural check prints `[]` for both
  `tests/test_aa4_run_orchestration_checkpoint_record.py` (Phase 4's original) and
  `tests/test_aa4_suite_checkpoint_record.py` (this file), and correctly flags Phase 3's genuinely
  pre-CR-06 file as bad.
- **Committed in:** `2b65867351` (Task 2 commit; the finding itself is documentation, recorded here
  and not as a code change)

---

**Total deviations:** 3 (1 blocking-issue fix, 1 missing-critical-functionality addition, 1
documented plan-text defect with no code change).
**Impact on plan:** All three necessary for correctness (the sanction widening) or security
consistency (the git-invocation hardening) or accuracy (the AST-check finding). No scope creep --
each deviation was required to keep an existing, already-shipped gate green or to avoid silently
mis-stating a verification result.

## Issues Encountered

None beyond the three deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

Plan 05-06 can now build `tests/aa4_suite_structural_map.py` and its golden-comparison gate,
citing `tests/test_aa4_suite_checkpoint_record.py::RULING_HEADING` byte-for-byte for its own
checkpoint task's SUMMARY heading. The checkpoint-record gate itself is fully in place and
currently ends in one expected `pytest.skip` (no `05-06-SUMMARY.md` yet); plan 05-06's blocking
human checkpoint, once its SUMMARY lands, will resolve that skip to either `RULED` or
`NOT PERFORMED` -- both are permissible completion states per D3-29/D4-15/D5-13's unchanged
semantics, and neither blocks Phase 6.

No blockers.

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*

## Self-Check: PASSED

- FOUND: `tests/test_aa4_suite_credential_sweep.py`
- FOUND: `tests/test_aa4_suite_checkpoint_record.py`
- FOUND commit: `4654660c90` (Task 1)
- FOUND commit: `2b65867351` (Task 2)
- FOUND commit: `c600bebebf` (Task 3)
- Post-SUMMARY re-run of `tests/test_aa4_suite_credential_sweep.py`: 6 passed, 0 failed -- this
  SUMMARY does not carry a match on any of the three tightened patterns.
- Full suite after SUMMARY was written: 619 passed, 1 skipped, 0 failed.
