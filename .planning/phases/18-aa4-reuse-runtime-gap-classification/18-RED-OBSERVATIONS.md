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
