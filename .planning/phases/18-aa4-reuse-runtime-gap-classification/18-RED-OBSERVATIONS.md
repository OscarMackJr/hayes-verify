# Phase 18 -- RED Observations

This file collects RED-first evidence for tests in this phase that assert a behavior before the
code that satisfies it is believed. Sections are appended in the order the underlying work
happened; earlier sections are historical record and are not edited by later ones.

## Plan 18-01 Task 2 -- the candidate-cannot-supersede refusal fires on a real CANDIDATE path (D18-08)

**Context.** `tests/test_demo0_component_reuse_matrix.py::test_a_candidate_can_never_supersede`
asserts that `hayes_verify.demo0_component_reuse_matrix.derive_component_reuse_state` raises
`ComponentReuseMatrixRefusedError` when a row's `superseded_by` names a path that does not classify
admitted authority. Before trusting that assertion inside pytest,
`observe_candidate_supersession_red(path)` was run directly (uncaught), per the plan's own
instruction, to observe the real refusal fire against a real path rather than a synthetic one.

**Path used and its measured classification.** `schemas/aa4_release_approver_authority.schema.json`
-- confirmed present, untracked (`git status --porcelain` shows `?? ` for it), and additionally
carrying an unstaged working-tree modification at RED-observation time. `path_git_state` /
`classify_from_git_state` measured it this session as:

```
{'path': 'schemas/aa4_release_approver_authority.schema.json', 'exists': True, 'tracked': False,
 'modified': True, 'ignored': False, 'provider_error': None}
{'classification': 'CANDIDATE', 'reason': 'SOURCE_UNTRACKED', 'facts': {'exists': True,
 'tracked': False, 'modified': True, 'ignored': False, 'draft_named': False,
 'read_failed': False}}
```

This is `CANDIDATE` / `SOURCE_UNTRACKED` -- a genuine, verified `CANDIDATE` example in the AA4
governed surface (matching `18-RESEARCH.md`'s own Critical Finding, which recommends this path over
the gitignored `.candidate.json` file named in `18-CONTEXT.md`'s D18-15, since the latter measures
`UNRESOLVED` / `SOURCE_PATH_GITIGNORED`, not `CANDIDATE`). This path is not named as "the" REUSE-03
adversary here -- that question is open and is ruled on in plan `18-05`.

**RED command, run before the pytest assertion was trusted:**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_component_reuse_matrix as t; t.observe_candidate_supersession_red('schemas/aa4_release_approver_authority.schema.json')"; echo "EXIT=$?"
```

**RED output, verbatim:**

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_component_reuse_matrix.py", line 102, in observe_candidate_supersession_red
    m.derive_component_reuse_state(inputs)
  File "C:\temp\standars\hayes-verify\src\hayes_verify\demo0_component_reuse_matrix.py", line 856, in derive_component_reuse_state
    raise ComponentReuseMatrixRefusedError(
hayes_verify.demo0_component_reuse_matrix.ComponentReuseMatrixRefusedError: superseded_by='schemas/aa4_release_approver_authority.schema.json' is not admitted authority -- a CANDIDATE or UNRESOLVED source can never supersede a published artifact (D18-08)
EXIT=1
```

*(Re-run and re-captured after a Rule 1 self-fix elsewhere in the module shifted line numbers by
nine; the refusal message and behaviour are unchanged.)*

**Reading.** The refusal fired exactly as `derive_component_reuse_state`'s `SUPERSEDED_BY_PUBLISHED`
arm specifies: a `CANDIDATE` classification (via `eligibility_authority_admission`'s
`AUTHORITY_REFUSED_CANDIDATE_SOURCE` arm) is not admitted, so the function raises rather than
falling through to a technical state. The positive control -- the same call with
`superseded_by_admitted=True` -- is exercised in the same test function and returns `SUPERSEDED` on
arm `SUPERSEDED_BY_PUBLISHED`, confirming the refusal is not merely "always raises".

## Plan 18-04 Task 2 -- the evidence-role refusal fires on the real September roadmap document (D18-13, REUSE-02's own required check)

**Context.** `tests/test_demo0_runtime_gap_matrix.py::test_an_evidence_citation_pointing_at_the_roadmap_is_refused`
asserts that `hayes_verify.demo0_runtime_gap_matrix.evidence_citation` raises
`RuntimeGapMatrixRefusedError` when an `evidence`-role citation points at
`EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md`. Before trusting that
assertion inside pytest, `observe_roadmap_evidence_red()` was run directly (uncaught), per this
plan's own instruction, to observe the real refusal fire against the real roadmap document.

**Path used and its measured classification, at the time of this run.**
`EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` -- confirmed present at
the repository root and untracked (`git status --porcelain` shows `?? ` for it). `path_git_state` /
`classify_from_git_state` measured it this session as `CANDIDATE` / `SOURCE_UNTRACKED`, matching
`18-04-PLAN.md`'s own interfaces block and `18-RESEARCH.md`'s prior measurement of the same file.

**RED command, run before the pytest assertion was trusted:**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_runtime_gap_matrix as t; t.observe_roadmap_evidence_red()"; echo "EXIT=$?"
```

**RED output, verbatim:**

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_runtime_gap_matrix.py", line 398, in observe_roadmap_evidence_red
    m.evidence_citation(ref, kind="source_line", repository_root=REPO_ROOT)
  File "C:\temp\standars\hayes-verify\src\hayes_verify\demo0_runtime_gap_matrix.py", line 706, in evidence_citation
    raise RuntimeGapMatrixRefusedError(
hayes_verify.demo0_runtime_gap_matrix.RuntimeGapMatrixRefusedError: evidence-role citation refused: 'EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md:102' classifies CANDIDATE (SOURCE_UNTRACKED); not admitted authority
EXIT=1
```

**Reading.** The refusal fired exactly as `evidence_citation`'s own admission check specifies: a
`CANDIDATE` classification (via `eligibility_authority_admission`'s `AUTHORITY_REFUSED_CANDIDATE_
SOURCE` arm) is not admitted, so the function raises rather than returning a citation an `evidence`
role could carry. The positive control -- the same ref through `named_in_citation` -- is exercised
in `test_an_evidence_citation_pointing_at_the_roadmap_is_refused` and returns a citation carrying
`classification: CANDIDATE` and `authority_admitted: False` without raising, confirming the refusal
is role-specific rather than a blanket rejection of the path. `evidence_citation`'s own function
body contains no literal of the roadmap's filename (`test_the_evidence_allowlist_is_structural_
not_a_filename_denylist` asserts this directly): the refusal is driven by the measured
classification, not by matching this or any other filename, so it would fire identically against
the roadmap under any other name.

**GREEN, re-run after the refusal was believed:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18
```

## Plan 18-05 Task 3 -- the AA4 candidate surface drift check fires on a genuinely shrunk declared list (D18-15, REUSE-03's own required check)

**Context.** `tests/test_demo0_runtime_gap_matrix.py::test_published_candidate_surface_pin_fails_on_drift_in_both_directions`
asserts that `hayes_verify.demo0_runtime_gap_matrix.candidate_surface_drift` reports a non-empty
`unexpected` tuple when a declared member is removed from the declared list while the real,
mechanically-derived surface still contains it. Before trusting that assertion inside pytest,
`observe_candidate_surface_drift_red()` was run directly (uncaught), per this plan's own
instruction, to observe the pin genuinely fire rather than assuming its shape.

**Date:** 2026-09-12. **Member removed:**
`contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json`
(the alphabetically-first entry of `DECLARED_AA4_CANDIDATE_SURFACE`, removed from the declared side
only -- the real derived surface is left untouched, so the removed path still appears there).

**RED command, run before the pytest assertion was trusted:**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_runtime_gap_matrix as t; t.observe_candidate_surface_drift_red()"; echo "EXIT=$?"
```

**RED output, verbatim:**

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_runtime_gap_matrix.py", line 838, in observe_candidate_surface_drift_red
    assert (missing, unexpected) == ((), ()), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: candidate surface drifted after removing 'contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json' from the declared list: missing=() unexpected=('contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json',)
EXIT=1
```

**Reading.** The pin fired exactly as `candidate_surface_drift`'s own contract specifies: shrinking
the declared side without touching the mechanically-derived side leaves the removed member present
in `derived - declared`, reported as `unexpected`, never silently absorbed as a subset relationship.
The companion direction (a declared member vanishing from the derived side, reported `missing`) and
the addition direction (a synthetic in-memory path added to the derived side, reported `unexpected`)
are both exercised as ordinary assertions (not uncaught) inside
`test_published_candidate_surface_pin_fails_on_drift_in_both_directions` itself, alongside the real
pair's two-empty-tuples positive control.

**GREEN, re-run after the pin was believed:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py -k published_candidate --basetemp=.pytest-temp-18
```
