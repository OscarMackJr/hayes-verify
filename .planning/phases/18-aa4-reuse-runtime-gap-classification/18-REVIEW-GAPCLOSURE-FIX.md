---
phase: 18-aa4-reuse-runtime-gap-classification
fixed_at: 2026-09-13T20:00:00Z
review_path: .planning/phases/18-aa4-reuse-runtime-gap-classification/18-REVIEW-GAPCLOSURE.md
iteration: 1
findings_in_scope: 2
fixed: 2
skipped: 0
status: all_fixed
---

# Phase 18 Gap-Closure Fix Report

**Fixed at:** 2026-09-13
**Source review:** `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-REVIEW-GAPCLOSURE.md`
**Iteration:** 1
**Scope:** GC-WR-01 and GC-WR-02 only (developer ruling 2026-09-13 via AskUserQuestion: "Both GC
warnings (Recommended)"). GC-IN-01 was left open as disclosed debt per the dispatch instructions;
`schemas/` was not touched.

**Summary:**
- Findings in scope: 2
- Fixed: 2
- Skipped: 0

## Fixed Issues

### GC-WR-01: `_semantic_contradictions` never re-checks `carrier_classification` against its own aggregation rule

**Files modified:** `src/hayes_verify/demo0_component_reuse_matrix.py`,
`tests/test_demo0_component_reuse_matrix.py`
**Commit:** `5cffdee4f8`
**Applied fix:** Added a fifth recomputation to `_semantic_contradictions` alongside the existing
`carrier_authority_admitted`/`aa4_governed_surface` checks, mirroring `aggregate_carrier_inputs`'s
own rule exactly (read directly from the function, not the review's sketch, including the
empty-`carrier_facts` case for row 13's `carrier_classification: None`): the first non-admitted
carrier's classification in sorted path order, else the first carrier's classification, else
`None` with no carrier at all. Added
`test_a_row_whose_carrier_classification_disagrees_with_its_carriers_is_refused`, modelled on
`test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused`: it mutates ONLY
`carrier_classification` on spec item 4 (leaving `carrier_authority_admitted` and every other
field untouched), proves the unmutated record is accepted first, then proves the mutated record
is refused with `carrier_classification` named in the error message.

### GC-WR-02: G2-C3's discovery scan and G2-C1/G2-C2's typed-source tracer overcount a called-but-unused return value as "combined"

**Files modified:** `src/hayes_verify/demo0_runtime_gap_matrix.py`,
`tests/test_demo0_runtime_gap_matrix.py`
**Commit:** `1ce3c6fdbe`
**Applied fix:** Added `_used_call_result_node_ids`, which marks an `ast.Call` node's id as "used"
only when its result is the value of an `Assign`/`AnnAssign`, a `Return` value, a positional or
keyword argument to another call, or an element of a `List`/`Tuple`/`Set`/`Dict` literal.
`_typed_sources_combined_in_function` now restricts its callee-indirection credit (the "calls a
same-module top-level function whose return annotation names a typed source" arm) to calls whose
result is marked used by this helper -- a bare expression statement `helper()` whose result is
discarded no longer credits the callee's return-annotation class. This helper is shared by G2-C1,
G2-C2, and (via `_combines_two_or_more_typed_sources`) G2-C3's discovery step, so all three moved
together as one code change. Added
`test_a_discarded_call_result_is_not_counted_as_combined`, modelled on
`test_an_annotation_only_typed_source_is_not_counted_as_combined`: a synthetic combiner calling
`make_c()` and discarding its result does not credit `SourceC`; the same call captured by an
assignment (`captured = make_c()`) does -- both directions asserted against the same fixed
baseline (`SourceA`, referenced directly in the body, independent of the callee-indirection path
under test).

## Skipped Issues

None — both in-scope findings were fixed.

## Pre-registered ground truth — post-fix measurement

Both fixes were verified not to move any pre-registered value. Artifacts were regenerated through
their own writers (`./.venv/Scripts/python.exe -m hayes_verify.demo0_component_reuse_matrix` and
`./.venv/Scripts/python.exe -m hayes_verify.demo0_runtime_gap_matrix`), never hand-edited.

| Artifact | Pre-registered sha256 | Post-fix sha256 | Moved? |
|---|---|---|---|
| `generated/demo/demo_0_component_reuse_matrix.json` | `578604bac59b0a5eddf145950aaa71762a7782fab98c7dc35522d3a6d576a692` | `578604bac59b0a5eddf145950aaa71762a7782fab98c7dc35522d3a6d576a692` | No — byte-identical |
| `generated/demo/demo_0_runtime_gap_matrix.json` | `2d93519968bdeeac908da7a766d7bf1f84959f7e01c0e3726ab22018723cb4c3` | `2d93519968bdeeac908da7a766d7bf1f84959f7e01c0e3726ab22018723cb4c3` | No — byte-identical |

Both regenerated artifacts are byte-identical to the pre-registered ground truth
(`git status --porcelain` reports no diff against either `generated/demo/*.json` file after
regeneration), so no criterion outcome (G1-C1..G3-C3), gap status, row classification, or
precedence arm moved. GC-WR-01 was expected to leave the reuse artifact byte-identical (it only
tightens a writer-side refusal check; it does not change what `aggregate_carrier_inputs` computes
or what any row's stored `carrier_classification` already was). GC-WR-02 was flagged as possibly
changing G2-C1/G2-C2 `facts`/`reason` text, but did not: the real `aa4_live_runtime.py` combiner
(`build_ctrl039_runtime_binding`) captures every call's result it makes -- the
`reconstruct_frozen_target_binding(...)` call that indirectly credits `FrozenTargetBinding` is the
value of a tuple-unpacking `Assign` (`binding, reconstruction_codes, reconstruction_detail = ...`),
and `LiveEnvironmentSource` is credited via a direct body-level `type(...) is LiveEnvironmentSource`
reference rather than through the callee-indirection path this fix touches at all. Neither existing
credit depended on the discarded-result loophole GC-WR-02 closed, so no discovered file's
classification against `AA4_SURFACE_PREFIXES` (G2-C3) changed either.

Since neither regenerated artifact differs from the version already committed at HEAD, no
artifact-regeneration commit was needed for either fix.

## Verification quoted

1. `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix.py tests/test_demo0_component_reuse_matrix_schema.py tests/test_demo0_component_reuse_matrix_mutation_kills.py -q -p no:cacheprovider`
   → `98 passed in 40.51s`
2. `./.venv/Scripts/python.exe -m pytest tests/test_demo0_runtime_gap_matrix.py tests/test_demo0_runtime_gap_matrix_schema.py tests/test_demo0_runtime_gap_matrix_mutation_kills.py -q -p no:cacheprovider`
   → `123 passed in 101.45s (0:01:41)`
3. `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -q -p no:cacheprovider`
   → `12 passed in 0.45s`

### RED/GREEN evidence for the two new tests

**GC-WR-01** (`test_a_row_whose_carrier_classification_disagrees_with_its_carriers_is_refused`):
- GREEN (fix in place, measured first): `1 passed in 9.61s`
- RED (production recomputation and its check temporarily removed via Edit):
  `1 failed in 8.68s` — `Failed: DID NOT RAISE <class 'hayes_verify.demo0_component_reuse_matrix.ComponentReuseMatrixInvalidError'>`
- GREEN (fix restored via Edit): `1 passed in 7.66s`

**GC-WR-02** (`test_a_discarded_call_result_is_not_counted_as_combined`):
- GREEN (fix in place, measured first): `1 passed in 0.32s`
- RED (production `used_call_ids` filter temporarily removed via Edit, reverting to unconditional
  crediting): `1 failed in 0.26s` — `AssertionError: assert ('SourceA', 'SourceC') == ('SourceA',)`
- GREEN (fix restored via Edit): `1 passed in 0.15s`

## Notes for the orchestrator

- Only the four files named above were modified: `src/hayes_verify/demo0_component_reuse_matrix.py`,
  `tests/test_demo0_component_reuse_matrix.py`, `src/hayes_verify/demo0_runtime_gap_matrix.py`,
  `tests/test_demo0_runtime_gap_matrix.py`. Neither `18-REVIEW.md` nor `18-REVIEW-GAPCLOSURE.md` was
  read for scope beyond `18-REVIEW-GAPCLOSURE.md`'s own findings, and neither was written, renamed,
  or modified.
- `schemas/demo0_runtime_gap_matrix.schema.json` (GC-IN-01) was not touched, per the dispatch
  instructions; it remains open, disclosed debt.
- `ruff format --check` reports pre-existing reformatting opportunities in both edited source files
  (confirmed against unmodified `git show HEAD:` copies staged read-only in the session scratchpad,
  never in the working tree) that predate this fix and are unrelated to it — consistent with the
  project's own recorded convention that ruff-format cleanliness is not the lint contract here;
  `ruff check` (lint) and `tests/test_aa4_suite_lint.py` (the actual E501 regression gate) both pass
  clean on every file this pass touched.
- Neither `git worktree`/isolation setup was performed for this run — this agent was dispatched
  directly against the working tree per its own prompt instructions (no `<config>` worktree
  directive was present), so all edits and commits above landed directly on
  `planning/aa4-d8-milestone`.
- No STATE.md, ROADMAP.md, REQUIREMENTS.md, 18-VERIFICATION.md, 18-SECURITY.md, 18-VALIDATION.md,
  18-MUTATION-LEDGER.md, or SUMMARY/PLAN file was edited by this fixer. This report is not
  committed by this agent; the orchestrator commits it separately.

## Orchestrator verification (independent of the fixer's own claims)

Measured by the orchestrator after the fixer returned, not copied from the sections above:

- `sha256` of `18-REVIEW.md` (`faa236f9...`) and `18-REVIEW-GAPCLOSURE.md` (`f637e450...`)
  unchanged against the pre-dispatch baseline taken at `81ae53ada1`; both generated artifacts
  unchanged (`578604ba...`, `2d935199...`).
- `git show --name-status 5cffdee4f8 1ce3c6fdbe`: exactly the two source and two test files named
  above, nothing else. No CRLF introduced (0 before, 0 after in all four files).
- One combined run, output redirected to a file rather than piped:
  `./.venv/Scripts/python.exe -m pytest` over the six `test_demo0_{component_reuse,runtime_gap}_matrix*.py`
  files plus `tests/test_aa4_suite_lint.py` -> `233 passed in 191.97s`, exit 0.
- `ruff check` on the four edited files -> `All checks passed!`.
- GC-WR-01's recomputation read against `aggregate_carrier_inputs` (`demo0_component_reuse_matrix.py:802-816`):
  same sort key, same non-admitted-first rule, same `None` for an empty carrier set.

**Residual, disclosed (fail-closed direction, not blocking).** `_used_call_result_node_ids` marks a
call's result as used only in assignment, return, call-argument and container-element positions.
A callee result consumed through an attribute access (`helper().field`), a subscript, a comparison,
a boolean test (`if helper():`), a binary operation, `yield`, or a comprehension is not marked, so
its return-annotation class would not be credited as combined. That errs toward reporting fewer
combined typed sources -- a G2-C1/G2-C2 `NOT_SATISFIED` rather than an inferred `SATISFIED` -- which
is the safe direction for this gap. It does not fire against the real tree (both artifacts are
byte-identical). Recorded here rather than fixed, because widening it was outside the ruled scope.

---

_Fixed: 2026-09-13_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
