---
phase: 25-deterministic-collectors-evaluators
reviewed: 2026-09-23T00:00:00Z
depth: standard
files_reviewed: 9
files_reviewed_list:
  - src/hayes_verify/demo1a_control_collectors.py
  - src/hayes_verify/demo1a_control_evaluators.py
  - src/hayes_verify/demo1a_profile_ancestry.py
  - tests/test_demo1a_control_collectors.py
  - tests/test_demo1a_control_evaluators.py
  - tests/test_demo1a_control_results_end_to_end.py
  - tests/test_demo1a_phase_governance.py
  - tests/test_demo1a_profile_ancestry.py
  - tests/test_demo1a_profile_boundaries.py
findings:
  critical: 1
  warning: 2
  info: 2
  total: 5
status: issues_found
---

# Phase 25: Code Review Report

**Reviewed:** 2026-09-23
**Depth:** standard (full read of all nine in-scope files, plus targeted reads of
`src/hayes_verify/demo1a_evidence_acquisition.py` for the data-shape context needed to verify the
collectors' input contract — that file is not itself in review scope and carries no findings here)
**Files Reviewed:** 9
**Status:** issues_found

## Summary

The two new modules (`demo1a_control_collectors.py`, `demo1a_control_evaluators.py`) are carefully
built to the letter of D25-01/04/05/06/07 and OQ1-3: the import boundary is real and RED-observed,
every predicate and builder is total, the D25-01 precedence chain is walked in the ruled order and
each position is independently reachable, the D25-05 applicability gate genuinely prevents
evaluator invocation on every unresolved/malformed/absent/not-applicable path I traced, and
`_ordered_results`/`canonical_json_bytes` give real determinism over the paths exercised by the
test suite. I could not make any public entry point raise for any input shape I constructed by
reading the code (non-dict bundles, non-string ids, unhashable digest values, non-sequence
`records`, malformed applicability records, duplicate applicability control ids).

The one genuine correctness defect I found (CR-01) is real, traced end-to-end through both modules
and the seam they consume, and is **not exercised by any test in this phase's own file set** — every
fixture bundle in `tests/test_demo1a_control_evaluators.py` sets `missing_paths=()` by hand, and
`tests/test_demo1a_control_results_end_to_end.py`'s only test that invokes all 21 evaluators
(`test_the_invocation_counter_is_not_vacuous`) runs over `_real_seams(tmp_path)`'s default fixture,
which also produces an empty `missing_paths`. The defect is currently masked in the real DEMO-1A run
by D22-07 (every control stops at applicability before its evaluator is ever reached), which is
exactly the condition the review prompt asked me to look past.

I also found one inconsistency between this phase's own two sibling modules (WR-01), one
defense-in-depth gap in record-uniqueness handling that appears to be closed by an upstream gate
rather than by this layer itself (WR-02), and two minor documentation-drift items (IN-01, IN-02).

## Critical Issues

### CR-01: The collectors module broadcasts the whole run's repository `missing_paths` to every control regardless of evidence-source class, so a platform-evidence control can be judged `EVIDENCE_MISSING` on the strength of an unrelated repository path

**Files:**
- `src/hayes_verify/demo1a_control_collectors.py:227-229, 238`
- `src/hayes_verify/demo1a_control_evaluators.py:341-354` (`_missing_evidence`)
- `src/hayes_verify/demo1a_control_evaluators.py:587-607` (`_unresolved_condition_of`)

**Issue.** `demo1a_evidence_acquisition.acquire_repository_evidence` returns exactly one
`missing_paths` value per run (verified by reading that module: `state["repository_missing_paths"]`
is set once, from `_missing_paths_of(repository_result)` — the **repository** evidence provider's
own report of declared evidence paths absent at the contracted commit; `demo1a_evidence_acquisition.py:687-692`
documents this scope explicitly: "the repository seam's own report of declared evidence paths
absent"). `ACQUIRED_EVIDENCE_SOURCE_CLASSES` names two classes, `EMS_REPOSITORY_EVIDENCE` and
`EMS_PLATFORM_EVIDENCE` (`demo1a_evidence_acquisition.py:118-121`); the approved profile binds two
controls (EMS-CTRL-022, EMS-CTRL-042) to the platform class, which is acquired through a completely
different provider (`PlatformEvidenceProvider`) and has nothing to do with the repository.

`_class_evidence_bundle` (the one function every one of the 21 `collector_ems_ctrl_*` functions
delegates to) reads this single run-wide value unconditionally and copies it into **every** control's
bundle, with no scoping by `evidence_source_class`:

```python
missing_paths = result.get("missing_paths")
missing_paths = tuple(missing_paths) if isinstance(missing_paths, (tuple, list)) else ()
...
return {
    ...
    "missing_paths": missing_paths,
    ...
}
```

Contrast this with `records`, which the same function correctly scopes per control through
`_matching_partition_entry`/`acquired_entry` — records are shared only among sibling controls of the
*same* evidence-source class (the module's own documented, accepted "stated limit"). `missing_paths`
receives no equivalent scoping at all: it is the same tuple for all 21 controls, including the two
whose evidence source is `EMS_PLATFORM_EVIDENCE` and the four with no provider at all.

On the evaluator side, `_missing_evidence` treats any non-empty `missing_paths` on the bundle as
proof of the `EVIDENCE_MISSING` condition, with no check that the control's own
`evidence_source_class` is `EMS_REPOSITORY_EVIDENCE`:

```python
missing_paths = _bundle_get(bundle, "missing_paths")
return isinstance(missing_paths, (tuple, list)) and len(missing_paths) > 0
```

`_unresolved_condition_of` then quotes the same repository paths verbatim in the rationale detail
for whichever control triggered on them — so a platform-evidence control's own `unresolved_condition`
would read "declared evidence paths absent: <repository path>", naming a path that has nothing to do
with that control's own evidence source.

**Concrete triggering sequence.** Once applicability ever resolves `APPLICABLE`/`RESOLVED_APPLICABLE`
for EMS-CTRL-022 or EMS-CTRL-042 (the state D25-05 explicitly anticipates a later phase reaching,
and the exact state `test_the_invocation_counter_is_not_vacuous` already exercises with synthetic
records for all 21 controls): if the repository evidence provider reports even one declared-but-absent
path anywhere in the run (a state `_real_seams` can already produce — see
`tests/test_demo1a_evidence_acquisition.py:1475` for the fixture shape), every control in the run,
including the two platform-class ones, inherits that same non-empty `missing_paths` and is judged
`EVIDENCE_MISSING` regardless of whether its own platform evidence is complete. The rationale for a
platform-evidence control would then cite a repository path as its reason for being incomplete,
misstating its own basis exactly as the review brief's citation-correctness question anticipates.

**Why no test caught this.** Every fixture bundle built by `_bundle()` in
`tests/test_demo1a_control_evaluators.py` sets `missing_paths=()` explicitly, so the evaluator's own
unit tests never see a nonempty value flow in from a genuinely shared source.
`tests/test_demo1a_control_results_end_to_end.py::test_the_invocation_counter_is_not_vacuous` is the
only test in scope that drives all 21 real collector-built bundles through all 21 real evaluators,
and it only asserts the call tally and the result count — it never inspects `condition_codes` — and
`_real_seams(tmp_path)`'s default repository fixture happens to report an empty `missing_paths`, so
the cross-contamination path is silently never reached even there.

**Confidence.** High on the mechanism — I traced the exact assignment in the collector, the exact
predicate in the evaluator, and the source-level documentation in `demo1a_evidence_acquisition.py`
confirming `missing_paths` is scoped to the repository provider only. Medium on present-day
reachability in the shipped DEMO-1A run specifically, because D25-05/D22-07 currently stop every
control before any evaluator runs — but this is exactly the "what a passing test would not catch"
question the review was asked to answer, and the defect is real, latent, and will fire the moment
applicability resolution changes (which Phase 26+ is expected to do) or the moment any fixture used
for a synthetic resolved-applicable run carries a nonempty `missing_paths`.

**Suggested fix.** Scope `missing_paths` to the control's own evidence-source class the same way
`records` already is — carry it through only when `evidence_source_class == "EMS_REPOSITORY_EVIDENCE"`
(the only class the value is documented to describe), and pass `()` for every other class:

```python
missing_paths = result.get("missing_paths")
missing_paths = (
    tuple(missing_paths)
    if evidence_source_class == "EMS_REPOSITORY_EVIDENCE" and isinstance(missing_paths, (tuple, list))
    else ()
)
```

and add a test (in `tests/test_demo1a_control_collectors.py` or
`tests/test_demo1a_control_evaluators.py`) that drives a nonempty `missing_paths` through
`_real_seams`/`assemble_control_evidence` and asserts the platform-class controls' bundles carry an
empty `missing_paths` while the repository-class ones carry the real value.

## Warnings

### WR-01: `demo1a_control_collectors.py` carries a bare `assert` for a load-bearing invariant, unlike its sibling module and the phase's own established doctrine

**File:** `src/hayes_verify/demo1a_control_collectors.py:99`

**Issue.** `assert len(CONTROL_BINDINGS) == 21` is a bare `assert` statement at module import time,
enforcing exactly the kind of cardinality invariant this same codebase has already been burned by:
`src/hayes_verify/demo1a_profile_ancestry.py`'s own docstring (§ "The cardinality pins are raises,
not asserts (IN-06)") states plainly that "An `assert` statement is stripped under an optimised
interpreter, and these pins are load-bearing," and that module uses `_require_cardinality`, which
`raise`s `PathSetCardinalityError` instead. The sibling module built one plan later in this same
phase, `demo1a_control_evaluators.py`, was verified by its own author to carry zero `ast.Assert`
nodes (25-02-SUMMARY.md's verification: `sum(isinstance(n, ast.Assert) ...)` → `0`), but no
equivalent check exists for `demo1a_control_collectors.py`, and it does carry one.

Under a Python invocation with `-O`/`-OO` (optimisation flags strip `assert`), `CONTROL_BINDINGS`
could silently diverge from the approved profile's 21 entries with no import-time signal, and
`assemble_control_evidence`'s `for control_id, collector_id, _evaluator_id in CONTROL_BINDINGS` loop
would just process however many entries happen to be present.

**Impact today.** Low: CLAUDE.md pins interpreter invocation to `./.venv/Scripts/python.exe` with no
`-O` flag anywhere in this project's own commands, so this is not observed to fire in practice. It is
nonetheless a real inconsistency with a pattern this project has explicitly named and fixed once
already in a sibling module of the very same phase.

**Suggested fix.** Replace the bare `assert` with a `raise`-based check (matching
`demo1a_profile_ancestry._require_cardinality`'s shape, or a local equivalent), and add a test
asserting `ast.Assert` count is `0` for `demo1a_control_collectors.py`, mirroring the check already
made (informally, in a SUMMARY verification command rather than a standing test) for
`demo1a_control_evaluators.py`.

### WR-02: `_usable_records` does not de-duplicate by `evidence_record_id`, so two literal-duplicate records could clear `EVIDENCE_MINIMUM_RECORD_COUNT` while `evidence_citations` reports only one distinct id

**File:** `src/hayes_verify/demo1a_control_evaluators.py:299-316` (`_usable_records`),
`:388-392` (`_insufficient_evidence`), `:341-354` (`_missing_evidence`)

**Issue.** `_usable_records` counts every record that is individually well-formed; it does not check
that `evidence_record_id` values are unique within the bundle. `_insufficient_evidence` and
`_missing_evidence` both key their thresholds off `len(_usable_records(bundle))`. Two records that
are byte-identical (same `evidence_record_id`, same every other field) are not flagged by
`_conflicting_evidence` either, since its own duplicate-id check only fires when two records sharing
an id *differ* in some other field (`record_id in seen_by_id and seen_by_id[record_id] != record`).
So a bundle carrying the same evidence record twice would read as 2 usable records — clearing
`EVIDENCE_MINIMUM_RECORD_COUNT = 2` — while `_control_result_of`'s
`evidence_citations = sorted(set(usable_ids))` collapses them to a single id. The evaluator would
report no evidence-quality condition at all (falling through to
`EVALUATION_CRITERION_UNDECLARED`) for a control that, in substance, has only one distinct piece of
evidence behind it.

**Reachability.** I could not find a path for this to occur through the real collector pipeline: the
acquisition seam's own `_every_record_id_is_unique` gate (`demo1a_evidence_acquisition.py`, chain
position 10) refuses the entire acquisition if any two merged records share an `evidence_record_id`,
so genuinely duplicate-id records should never reach `assemble_control_evidence`'s output today. This
is therefore a defense-in-depth gap in the evaluator module itself (which does not defend against
this shape on its own, unlike its careful defense against unhashable/malformed fields elsewhere)
rather than a demonstrated live defect. Flagging for verification rather than asserting it is
currently reachable.

**Suggested fix.** If this layer's totality is meant to hold independent of the seam's own gate
(consistent with this module's stated principle that "every predicate is total" and defends against
malformed input generally), de-duplicate `_usable_records`'s count by `evidence_record_id` before
comparing against `EVIDENCE_MINIMUM_RECORD_COUNT`, or explicitly document that record-id uniqueness
is an upstream-only invariant this module trusts rather than checks.

## Info

### IN-01: Test comment and RED-observation ledger name a function, `_build_control_result`, that does not exist in the module under test

**Files:** `tests/test_demo1a_control_evaluators.py:1056, 1065`,
`.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md` (§ "25-04 Task 1")

**Issue.** Both the test file's own comment block above
`test_an_evidence_quality_result_cites_the_record_ids_it_considered` and the RED-observations ledger
entry for the same test describe the citation-derivation logic as living in a function named
`_build_control_result`. The real function in `src/hayes_verify/demo1a_control_evaluators.py` is
named `_control_result_of` (see its definition and the `evidence_citations = sorted(set(usable_ids))`
line inside it). This does not affect test correctness — the test drives the public entry point, not
the private helper by name — but it is a stale/incorrect internal reference that would send a future
reader searching the source for a name that is not there.

**Suggested fix.** Update both references to `_control_result_of`.

### IN-02: An `EVIDENCE_MISSING` result can still carry non-empty `evidence_citations`, which reads as an internally inconsistent rationale in the narrow case of a partially-unusable record set

**File:** `src/hayes_verify/demo1a_control_evaluators.py:341-354` (`_missing_evidence`),
`:539-563` (`_control_result_of`)

**Issue.** `_missing_evidence` fires (among other cases) when `len(usable) != len(records)` — i.e.
some records are present but at least one is unusable (malformed shape, wrong id format, etc.).
`_control_result_of`'s default `evidence_citations` is computed unconditionally from
`_usable_records(bundle)` regardless of which condition won. So a bundle with, say, one usable and
one malformed record resolves `EVIDENCE_MISSING` while still citing the one usable record's id — a
rationale reading "resolved UNSUPPORTED with condition codes [EVIDENCE_MISSING], citing 1 evidence
record(s)" is a plausible, slightly self-contradictory-looking output (claiming evidence is "missing"
while simultaneously citing evidence).

**Reachability.** Low under the real pipeline: the acquisition seam validates every record's
well-formedness before returning it (`_every_record_is_well_formed`, `_every_record_class_is_in_scope`,
etc.), so a genuinely mixed usable/unusable record set should not reach `evaluate_control_evidence`
via `assemble_control_evidence` in practice — this is reachable today only through directly
constructed (test) bundles that bypass the collector. Flagging as a design note for verification with
the developer, not as a confirmed defect: whether "cite the usable subset even under MISSING" is the
intended semantic, or whether `evidence_citations` should be forced empty whenever `EVIDENCE_MISSING`
wins (mirroring how an applicability stop forces `evidence_citations` to `[]`), is a judgement call
the module's own docstrings do not explicitly settle.

---

_Reviewed: 2026-09-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
