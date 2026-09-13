---
phase: 18-aa4-reuse-runtime-gap-classification
reviewed: 2026-09-13T00:00:00Z
depth: standard
id_prefix: GC-
diff_base: d02adcfd45
files_reviewed: 8
files_reviewed_list:
  - src/hayes_verify/demo0_component_reuse_matrix.py
  - src/hayes_verify/demo0_runtime_gap_matrix.py
  - schemas/demo0_component_reuse_matrix.schema.json
  - tests/test_demo0_component_reuse_matrix.py
  - tests/test_demo0_component_reuse_matrix_schema.py
  - tests/test_demo0_component_reuse_matrix_mutation_kills.py
  - tests/test_demo0_runtime_gap_matrix.py
  - tests/test_demo0_runtime_gap_matrix_mutation_kills.py
findings:
  critical: 0
  warning: 3
  info: 1
  total: 4
status: issues_found
---

# Phase 18 Gap-Closure Re-Review Report

**Reviewed:** 2026-09-13
**Depth:** standard
**Files Reviewed:** 8
**Diff base:** `d02adcfd45` (plans 18-08, 18-09)
**Status:** issues_found

## Summary

This is a re-review of the diff from `d02adcfd45` to HEAD — plan 18-08 (CR-02 set-aggregation
closure in `demo0_component_reuse_matrix.py`) and plan 18-09 (WR-01..WR-05/IN-01 structural
fact-extraction closure in `demo0_runtime_gap_matrix.py`).

The headline claims hold up under direct code reading, not just the SUMMARY narrative. CR-02 is
substantively closed: `carrier_facts`, `frozen_binding_facts_over_set` and
`aggregate_carrier_inputs` genuinely derive `carrier_authority_admitted` (conjunction),
`aa4_governed_surface` (disjunction) and `hard_bound_to_frozen_target` (any-hit) from every
discovered path of a `cardinality="set"` row, not `discovered_paths[0]` alone, and the writer's
`_semantic_contradictions` re-derives and refuses a record whose stored conjunction/disjunction
disagrees with its own recorded `carrier_facts`. WR-01 through WR-05 and IN-01 are each closed by a
genuine, non-decorative test and, for WR-01/02/04/05, a genuine replacement of the previously
substring/co-occurrence-based heuristic with real `ast` structural tracing — confirmed by reading
the extractor functions themselves, not merely the tests that exercise them.

Two residual issues survive close reading and are reported below. First, `carrier_classification` —
one of the four values `aggregate_carrier_inputs` computes and one of the four CR-02 explicitly
named as closed — is the one aggregate the writer's `_semantic_contradictions` never re-checks
against the row's own recorded `carrier_facts`; only `carrier_authority_admitted` and
`aa4_governed_surface` are re-derived and gated. Second, the two leads supplied for this re-review
were investigated directly: the `CRITERIA_PRE_REGISTRATION_COMMIT` comment split across two lines
turns out to name a real, existing, genuinely-enforcing test (verified by reading the test itself,
not just its name) — that lead does not survive; but the `criterion_entry.facts` schema looseness
does survive as a real (pre-existing, out-of-diff) gap, reported as Info since it is unmodified by
this diff and was already true before `d02adcfd45`.

## Structural Findings (fallow)

None supplied for this re-review invocation (`<structural_findings>` block was absent).

## Prior findings — closure check

| ID | Verdict | Evidence |
|---|---|---|
| CR-02 | **Closed**, with one residual gap (see GC-WR-01) | `demo0_component_reuse_matrix.py:757-822` (`carrier_facts`, `frozen_binding_facts_over_set`, `aggregate_carrier_inputs`) now derive `carrier_authority_admitted` (conjunction, line 810), `aa4_governed_surface` (disjunction, line 811) and `hard_bound_to_frozen_target` (any-hit, line 812) from every path in `discovered_paths`, not `discovered_paths[0]`. `row_inputs` (line 856-900) calls these instead of inspecting a single path. `_semantic_contradictions` (line 1098-1152) re-derives `carrier_authority_admitted` and `aa4_governed_surface` from the row's own recorded `carrier_facts` and refuses on disagreement (line 1141-1152), and `test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused` (`tests/test_demo0_component_reuse_matrix.py:336-354`) proves that refusal fires, not merely exists. Item 4's three real carriers are all visible in the output `carrier_facts` array (verified: `test_a_set_cardinality_row_derives_every_declared_carrier`, same file, lines 268-280) — no member of a mixed set is hidden. |
| WR-01 | **Closed** | `_function_code_text_excluding_comments_and_docstrings` (`demo0_runtime_gap_matrix.py:832-877`) now drops docstring `STRING` tokens via `_docstring_start_positions` (line 810-829), not only `#`-comments. `test_a_disclaiming_docstring_is_never_read_as_authorization_evidence` (`tests/test_demo0_runtime_gap_matrix.py:897-927`) proves a disclaiming docstring no longer counts as evidence while genuine code still does. |
| WR-02 | **Closed** | `_returned_credential_value_keys` (`demo0_runtime_gap_matrix.py:930-968`) now resolves a bare `return <name>` back to any dict literal assigned to that name in the same function (lines 951-959), not only a literal appearing directly in the `Return` node. `test_a_credential_dict_returned_through_a_variable_is_detected` (`tests/test_demo0_runtime_gap_matrix.py:930-943`) proves the variable-returned case is now caught. |
| WR-03 | **Closed** | `criteria_pre_registration_commit` in `build_runtime_gap_matrix`'s output now reads `CRITERIA_PRE_REGISTRATION_COMMIT` (a named constant, `demo0_runtime_gap_matrix.py:599`) rather than the hand-typed literal string the diff shows it replacing (`git diff d02adcfd45..HEAD` hunk at old line 1626). `test_the_pre_registration_commit_carries_the_frozen_yardstick_byte_for_byte` (`tests/test_demo0_runtime_gap_matrix.py:1101-1134`) resolves the historical blob via `demo0_git_reader.read_blob_bytes_at` and compares five `ast` source segments byte for byte against the current file — read directly and confirmed to be a real, non-vacuous check, not a name-only placeholder. |
| WR-04 | **Closed** | `_test_is_collectable` (`demo0_runtime_gap_matrix.py:699-701`) now searches `tree.body` only, not `ast.walk(tree)`. `test_only_a_top_level_test_function_is_collectable` (`tests/test_demo0_runtime_gap_matrix.py:946-966`) proves a nested function and a class method are both reported not-collectable while a real top-level function is. |
| WR-05 | **Closed**, with two narrower residual soundness caveats (not blocking; see body) | G2-C1 (`representation_carries_two_or_more_typed_sources`, line 1144-1195), G2-C2 (`representation_distinguishes_sources_by_type`, line 1244-1295) and G3-C2 (`blocked_run_persistence_is_fail_closed`, line 1562-1604) each now walk real `ast` structure (`_typed_sources_combined_in_function`, `_exact_type_guarded_typed_sources`, `_combiner_output_keys`, `_walk_not_reached_branches`) instead of the prior whole-file substring/co-occurrence checks. `test_an_annotation_only_typed_source_is_not_counted_as_combined` and `test_a_branch_reaching_the_sink_is_not_an_unpersisted_path` (`tests/test_demo0_runtime_gap_matrix.py:969-1030ish`) exercise the new tracers on synthetic sources the old substring check could not have distinguished correctly. |
| IN-01 | **Closed** | `test_the_aa4_surface_prefixes_match_the_component_reuse_matrix_module` (`tests/test_demo0_runtime_gap_matrix.py:1137-1144`) pins `demo0_runtime_gap_matrix.AA4_SURFACE_PREFIXES == demo0_component_reuse_matrix.AA4_SURFACE_PREFIXES`, added by this diff. (The `AA4_SURFACE_PREFIXES` declaration itself, at `demo0_runtime_gap_matrix.py:1824-1829`, predates this diff — added by plan 18-07 for REUSE-03 — but the equality *test* closing IN-01 is new here.) |

## Warnings

### GC-WR-01: `_semantic_contradictions` never re-checks `carrier_classification` against its own aggregation rule

**File:** `src/hayes_verify/demo0_component_reuse_matrix.py:1098-1152` (see also `794-822`)

**Issue:** `aggregate_carrier_inputs` computes four governance-relevant outputs from a row's carrier
set: `carrier_classification`, `carrier_authority_admitted`, `aa4_governed_surface`, and
`hard_bound_to_frozen_target`. Plan 18-08's own SUMMARY and this module's docstrings describe all
four as now derived from every declared carrier (closing CR-02). But
`_semantic_contradictions` — the writer's own re-derivation gate — only recomputes and checks two of
them against the row's own recorded `carrier_facts`:

```python
recomputed_carrier_authority_admitted = (
    all(fact.get("authority_admitted") for fact in carrier_facts_list)
    if carrier_facts_list else True
)
recomputed_aa4_governed_surface = any(
    fact.get("aa4_governed_surface") for fact in carrier_facts_list
)
...
if component.get("carrier_authority_admitted") != recomputed_carrier_authority_admitted:
    problems.append(...)
if component.get("aa4_governed_surface") != recomputed_aa4_governed_surface:
    problems.append(...)
```

There is no corresponding recomputation of `carrier_classification` (the "first non-admitted
carrier's classification in sorted path order, else the first carrier's classification" rule
`aggregate_carrier_inputs` implements at lines 813-816) and no check that the stored value agrees
with it. A record whose `carrier_classification` is edited independently of its `carrier_facts` —
by a future refactor, a hand-edit, or a defect in some future caller — passes schema validation (the
field only needs to be one of the four enum values or `null`) and passes every existing semantic
check. This is confirmed by direct test: `test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused`
(`tests/test_demo0_component_reuse_matrix.py:336-354`) only mutates `carrier_authority_admitted` and
never exercises a `carrier_classification`-only divergence; no test in the required-reading file
does. `derive_component_reuse_state` does not consume `carrier_classification` (its precedence arms
key off `carrier_authority_admitted`, `governing_authority_admitted`, `hard_bound_to_frozen_target`,
etc. — never `carrier_classification`), so this gap cannot flip a row's `classification`/
`precedence_arm`. But `carrier_classification` is published, schema-required, narrative-facing
governance data, and CR-02's own stated scope was "every governance-relevant fact ...  is derived
from every declared carrier ... never from `discovered_paths[0]` alone" — a check that silently
tolerates this one field drifting from its own carrier facts falls short of that stated scope.

**Fix:** Add a fifth recomputation alongside the existing two, mirroring `aggregate_carrier_inputs`'s
own rule:

```python
non_admitted = [f for f in carrier_facts_list if not f.get("authority_admitted")]
recomputed_carrier_classification = (
    non_admitted[0].get("classification") if non_admitted
    else (carrier_facts_list[0].get("classification") if carrier_facts_list else None)
)
if component.get("carrier_classification") != recomputed_carrier_classification:
    problems.append(
        f"spec_item {spec_item}: carrier_classification "
        f"{component.get('carrier_classification')!r} does not equal the aggregation rule applied "
        f"to carrier_facts ({recomputed_carrier_classification!r})"
    )
```
and add a negative-control test analogous to `test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused`
that mutates only `carrier_classification`.

### GC-WR-02: G2-C3's discovery scan and G2-C1/G2-C2's typed-source tracer overcount a called-but-unused return value as "combined"

**File:** `src/hayes_verify/demo0_runtime_gap_matrix.py:1110-1141`

**Issue:** `_typed_sources_combined_in_function` (used by G2-C1, G2-C2, and — via
`_combines_two_or_more_typed_sources` — G2-C3's discovery walk) counts a typed-source class as
"combined" in a function either when it is referenced by a body-level `ast.Name`, or — one level of
indirection — when the function calls a same-module top-level function whose *return annotation*
names that class:

```python
for callee_name in called_names:
    callee = module_functions.get(callee_name)
    if callee is None or callee.returns is None:
        continue
    for candidate in typed_source_classes:
        if candidate not in combined and _annotation_names_class(callee.returns, candidate):
            combined.add(candidate)
```

This only checks that the callee is *called*, never that its return value is captured, inspected, or
combined with anything. A function that calls `helper_that_returns_class_x()` and discards the
result (e.g. for a side effect) would still have `class_x` added to `combined`, contributing toward
"two or more typed sources genuinely combined" even though nothing in the caller actually holds or
uses that value. This does not currently mis-fire against `aa4_live_runtime.py` (the real combiner
calls its typed-source-returning helpers and does use their results), so it is reported as a warning
rather than a critical, matching this project's own convention (see the original review's WR-05) for
a sound-in-principle-but-unsound-in-generality heuristic.

**Fix:** Require the call's result to be captured (an `ast.Assign`/`ast.AnnAssign` target, or used
directly as an argument/return value) before crediting the callee's return-annotation class, e.g. by
tracking `ast.Call` nodes that are the `.value` of an `ast.Assign`/`ast.Return` rather than any
`ast.Call` reachable via `ast.walk`.

## Info

### GC-IN-01: `criterion_entry.facts` in `schemas/demo0_runtime_gap_matrix.schema.json` validates no shape (pre-existing, not part of this diff)

**File:** `schemas/demo0_runtime_gap_matrix.schema.json:114-129` (`$defs.criterion_entry.properties.facts`)

**Issue:** Every criterion's `facts` field is declared only as `{ "type": "object" }`, with no
`required`/`properties`/`additionalProperties` constraint at all — unlike the sibling
`demo0_component_reuse_matrix.schema.json`'s `carrier_facts` array items, which fully constrain
their shape (`additionalProperties: false`, a `required` list, and per-key type/enum constraints).
This means a fact-extractor bug that returns an empty `facts` dict, a `facts` dict with the wrong
key names, or a `facts` dict whose values have drifted type would still validate — the schema layer
cannot catch a malformed or degenerate `facts` payload for any of the nine criteria. This is
confirmed unchanged by this diff: `git diff d02adcfd45..HEAD -- schemas/demo0_runtime_gap_matrix.schema.json`
produces no output, and this file is not part of the `files:` scope the workflow passed for this
re-review; it predates plans 18-08/18-09 and is reported here only because it was one of the two
supplied leads. Reported as Info rather than Warning because it is outside the diff under review and
the module-level Python tests (e.g. `test_the_combined_typed_sources_reason_names_exactly_its_own_facts`,
`test_a_credential_dict_returned_through_a_variable_is_detected`) do assert specific `facts` keys and
values directly against the fact functions, which provides real (if not schema-level) coverage.

**Fix:** If tightened, use a `oneOf` keyed on `criterion_id` (each of the nine criteria has a fixed,
known `facts` shape per its own fact function), or at minimum require `additionalProperties` false
with a documented per-criterion key allowlist. Out of scope for the current gap-closure plans since
the schema was not touched by either.

---

_Reviewed: 2026-09-13_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
