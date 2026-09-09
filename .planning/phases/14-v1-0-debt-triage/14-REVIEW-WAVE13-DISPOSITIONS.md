# Phase 14 — Wave 13 Review Dispositions

**Written:** 2026-09-09, plan `14-14` (wave 14) Task 6. A standalone, citable disclosure record
over `.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE13.md` (2 critical, 10 warning, 0 info,
12 total findings, reviewed 2026-09-09). It does not append to, edit, or overwrite that document —
its twelve `GE-` finding IDs are what this record cites, and `14-REVIEW-WAVE13.md` remains
byte-unchanged.

This document's own name matches neither `tests/test_aa4_suite_lint.py::_is_lint_surface_member`'s
`aa4_*.py` glob (not a `.py` file, no `aa4_` prefix) nor `_summary_paths`' `*-SUMMARY.md` glob
(does not end in `-SUMMARY.md`) — named in the same shape
`14-REVIEW-WAVE12-DISPOSITIONS.md` and `14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` already establish as
this phase's precedent for a follow-up review's disposition record.

## Why this record exists rather than answering all 12 findings only inside a plan SUMMARY

`13-REVIEW-DISPOSITIONS.md`, `14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` and
`14-REVIEW-WAVE12-DISPOSITIONS.md` all establish the same precedent: a review finding answered
only inside a plan SUMMARY is a finding no later reader looks for. This document is that
mitigation, applied to `14-REVIEW-WAVE13.md`'s twelve findings.

## The twelve findings, dispositioned

Two values only: `closed` (names the enforcing check and the task that created or amended it) and
`accept` (states the rationale for taking the risk). A `closed` row with no named check is not a
disposition and must not be written (`CLAUDE.md` § "Threat models: a mitigation must name what
enforces it"). Where a finding's fix was **partial**, that is said plainly in the row rather than
recorded as fully closed.

| Finding | Severity | Disposition | Enforcing check or reason |
|---|---|---|---|
| GE-01 | critical (BLOCKER) | closed | `_FENCE_CLOSE_RE` bounds the fence CLOSER to CommonMark's 0-3-space limit on `line.rstrip()`, declared fresh in both `tests/test_governance_coverage_phase_fourteen_checkpoint.py` and `tests/test_governance_coverage_phase_fourteen_debt_closure.py`. Two new negative spec cases, `four_space_indented_closer_does_not_close` and `tab_indented_closer_does_not_close`, in both modules' `_FENCE_SPEC_CASES`, driven by each module's own `test_the_fence_mask_conforms_to_the_declared_specification`. `test_the_opener_and_closer_indentation_bounds_are_symmetric` (new, both modules) proves the general principle behaviourally, needing no spec table. Mutant M-09 (`unbounded_closer_indent`) in `tests/test_governance_gate_mutation_kills.py` kills both the spec-conformance credit (both new cases) and the symmetry test, in both modules. Plan `14-14` Task 1 (repair) and Task 4 (mutant). |
| GE-02 | critical (BLOCKER) | closed | `_fenced_line_mask_with_openers` replaced by `_fence_opener_indices` (openers only, no mask) in `tests/test_governance_coverage_phase_fourteen_checkpoint.py`. `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` now takes its mask from a direct call to the real `_fenced_line_mask`, with an assertion that every index the opener helper calls an opener is masked by the real function. Mutant M-01 (`fence_blind`)'s new third target credits exactly this test. Plan `14-14` Task 2 (repair) and Task 4 (mutant credit). |
| GE-03 | warning | closed | `_ledger_rows` in `tests/test_governance_gate_mutation_kills.py` now masks the ledger's own lines with the checkpoint gate's real `_fenced_line_mask`, reached through the module attribute at call time, before matching row-shaped lines. A leg in `test_the_mutation_kill_ledger_matches_the_registry` proves a synthetic fenced row is not counted. `14-MUTATION-LEDGER.md` § "Self-count" is repaired with the same discipline in the same edit, printing `12 12`. Plan `14-14` Task 4 (parser) and Task 6 (ledger's own self-count). |
| GE-04 | warning | closed | `run_module_tests` in `tests/test_governance_gate_mutation_kills.py` now catches `BaseException` after the `pytest.skip.Exception` branch (pytest's own outcome exceptions derive from `BaseException`, not `Exception`), with the comment corrected to state why. A synthetic-module non-vacuity leg in `test_the_mutation_harness_is_not_vacuous_and_restores_every_module` proves a `pytest.raises` block that does not raise is recorded as a kill (`"DID NOT RAISE"`) rather than escaping. Plan `14-14` Task 4. |
| GE-05 | warning | closed | `_ALL_TARGET_MODULES` in `tests/test_governance_gate_mutation_kills.py` is now derived from `_MUTANTS` (`dict.fromkeys` over every target's module), so the sweep and the baseline-green assertion can no longer disagree. `test_all_target_modules_is_derived_from_the_registry_and_covers_every_mutant` (new) pins the derivation directly, with a synthetic-fifth-module non-vacuity leg. Plan `14-14` Task 4. |
| GE-06 | warning | closed | `test_the_mutation_kill_ledger_matches_the_registry` now parses the ledger's full five columns into a mapping keyed by mutant ID and asserts: the key set equals the registry's ID set; per mutant, the ledger's name equals the registry's name; the control column names **every** `killer_test` among that mutant's targets; and the message column contains **every** declared `message_substring` — not merely that two independent ID/name sets agree. Plan `14-14` Task 4 (test); Task 6 (the ledger content it now checks against). |
| GE-07 | warning | closed | `test_the_fence_mask_conforms_to_the_declared_specification` (both gate modules, plan `14-14` Task 1) now collects every mismatch and reports them in one message instead of asserting inside the loop, so the message is independent of `_FENCE_SPEC_CASES`' declaration order. The "sole named killer" claim is pinned executably by `_EXPECTED_BROKEN_SPEC_CASE_COUNT` in `tests/test_governance_gate_mutation_kills.py`, measured **directly** against each module's own spec table under the mutant (never by counting a substring in the raised exception's `str()`, which pytest's own assertion-rewrite import hook was measured to inflate). Plan `14-14` Task 1 (order-independence) and Task 4 (exclusivity pin). |
| GE-08 | warning | closed | `excluded_parametrized_test_names` (new companion function) in `tests/test_governance_gate_mutation_kills.py` reports the names `run_module_tests` excludes; the baseline-green assertion's message in `test_the_mutation_harness_is_not_vacuous_and_restores_every_module` now states the bound it actually checks ("zero-argument tests only -- parametrized tests {excluded!r} are excluded") rather than an unqualified "every targeted module". Plan `14-14` Task 4. |
| GE-09 | warning | closed | `_has_nonempty_response_after`'s paragraph boundary in `tests/test_governance_coverage_phase_fourteen_checkpoint.py` now matches `_HEADING_RE` against `following.rstrip()` (routing through the same module heading pattern GD-14/GE-10 bind), plus a dedicated `_INDENTED_CODE_LINE_RE` check so a 4+-space/tab-indented line still terminates the paragraph as CommonMark code — preserving the one direction the old unanchored `startswith("#")` happened to get right by accident. `test_the_response_paragraph_boundary_uses_the_module_heading_pattern` (new) pins a genuine `#`-opening response retained (classifying `RULED`) and an indented one still declined. Plan `14-14` Task 5. |
| GE-10 | warning | closed | `_HEADING_RE` widened to `^ {0,3}(#{1,6})(?:[ \t]+(.*))?$`, recognising CommonMark's empty ATX heading (a bare `##`) while still declining `#foo`. The corpus effect was measured before adoption: `0` newly recognised headings across every `*-SUMMARY.md` in the phase directory, and the corpus-wide ruling census unchanged (`14-14-PLAN.md` Task 5, step 2). Same new test as GE-09 pins both directions (`'##'` matched, `'##x'` still declined). Plan `14-14` Task 5. |
| GE-11 | warning | **closed, partial** | Both copies of `test_the_import_target_extractor_resolves_relative_imports` (`tests/test_aa4_evidence_contract.py`, `tests/test_aa4_live_runtime_purity.py`) gain an over-resolution assertion (first-party targets beyond `expected` must be empty, for every case) and a false-positive control (a non-relative stdlib-only source resolves to no first-party target). **Partial**: `_import_targets`' resolution logic is deliberately **not** changed — `node.level`'s magnitude is still ignored, both docstrings now state this bound explicitly, and the risk is `accept`ed as its own row (T-14-147 in this plan's `<threat_model>`) rather than fixed, because `hayes_verify` is flat (both scanned modules sit directly under it) and a resolution change would require revalidating offender sweeps this plan does not otherwise touch. Plan `14-14` Task 5. |
| GE-12 | critical-adjacent | closed | Both docstring sentences that asserted GE-01's defect as intended behaviour are replaced, in each module, with a sentence naming the CommonMark 0-3-space bound and the exact inclusive-edge/exclusive-edge spec cases that fail if it is removed (Task 1). Beyond the two sentences themselves, this wave adds the structural check the verifier made this wave's own condition of existing: `_DECLARED_BOUNDS` per module, `test_every_declared_bound_is_exercised_on_both_sides` (Half 1 — every registered bound is exercised on both sides, with a non-vacuity leg) and `test_no_unregistered_bound_claim_appears_in_the_fence_docstrings` (Half 2 — no unregistered Family-A/B sentence, with a non-vacuity leg). The pre-Task-1 census, reproduced this plan's own RED capture, shows the gate would have named both GE-01's docstring and GE-12's own sentence before either shipped. Mutants M-11 (`spec_case_deleted`) and M-12 (`uncited_bound_claim`) kill the two halves. Plan `14-14` Task 1 (the two sentences) and Task 3 (the structural check). |

**Twelve findings, all dispositioned: 11 `closed` with a named check, 1 `closed, partial` with the
partial half named and its residual `accept`ed as its own threat-register row (GE-11).** Both
BLOCKERs (GE-01, GE-02) are `closed`, each with a named enforcing check that exists in the tree,
each mutation-proved. Self-count, run against the table above:

```
./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE13-DISPOSITIONS.md').read_text(encoding='utf-8'); rows=re.findall(r'^\| (GE-\d\d) \|', t, re.M); print(len(rows), len(set(rows)))"
```

prints `12 12`.

## The structural check, named once more

`<the_structural_check>` in `14-14-PLAN.md` is the condition the developer set for this wave to
exist at all: a fifth wave that repairs GE-01/GE-02 without also adding a test asserting that every
docstring sentence naming a bound is accompanied by a spec case exercising that exact bound has no
stronger claim to being the last one than waves 9/10, 12, or 13 did. Its two halves
(`test_every_declared_bound_is_exercised_on_both_sides`, both gate modules;
`test_no_unregistered_bound_claim_appears_in_the_fence_docstrings`, both gate modules) are both
present, both non-vacuous (each carries its own synthetic-offender leg), and both mutation-proved
(M-11, M-12). The accepted residual it does not close — a prose bound claim phrased outside the two
narrowed sentence families (`<the_structural_check>`'s Family A/B) — is stated in Half 2's own
docstring, not concealed: the primary closure of the class is Task 1's behavioural symmetry test,
which needs no prose parsing at all.

## Named non-actions

1. **No `*-SUMMARY.md` was edited to suit a parser.** The repairs make the parsers correctly
   handle the over-indented and tab-indented closer forms and the empty ATX heading; no prose in
   any committed SUMMARY was reworded.
2. **`.planning/STATE.md` was not touched at all.** No task in this plan edits it, and no
   `state.*` SDK verb was invoked anywhere in this plan's execution.
3. **`14-DEBT-CLOSURE.md` was not edited.** Unlike wave 13, no task in plan `14-14` touches the
   closure record; it is inside Task 6's frozen-surfaces diff check.
4. **`_import_targets`' resolution logic was not changed (GE-11).** See the GE-11 row above and
   threat T-14-147: the risk is accepted, not fixed, and the reason is stated in both docstrings.
5. **The Phase 14 ROADMAP milestone checkbox was not ticked.** Phase completion is
   `/gsd:verify-work`'s determination, not this plan's.

---

*Phase: 14-v1-0-debt-triage*
*Plan: 14-14, Task 6*
*Written: 2026-09-09*
