# Phase 14 — Gap-Closure Review Dispositions

**Written:** 2026-09-09, plan `14-12` Task 4. A standalone, citable disclosure record over
`.planning/phases/14-v1-0-debt-triage/14-REVIEW-GAPCLOSURE.md` (2 critical, 6 warning, 6 info,
14 total findings, reviewed 2026-09-08). It does not append to, edit, or overwrite that document —
its fourteen `GC-` finding IDs are what this record cites, and `14-REVIEW-GAPCLOSURE.md` remains
byte-unchanged (`git diff --quiet -- .planning/phases/14-v1-0-debt-triage/14-REVIEW-GAPCLOSURE.md`
exits `0`, confirmed at the close of this plan).

This document's own name matches neither `tests/test_aa4_suite_lint.py::_is_lint_surface_member`'s
`aa4_*.py` glob (this document is not a `.py` file at all, and carries no `aa4_` prefix) nor
`_summary_paths`' `*-SUMMARY.md` glob (`14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` does not end in
`-SUMMARY.md`) — checked by direct pattern inspection before this file was created, per
`<measured_facts>` item 14.

## Why this record exists rather than answering all 14 findings only inside a plan SUMMARY

Plan `14-12`'s two blockers (GC-01, GC-02) close `14-VERIFICATION.md`'s `gaps_found` 5/7 report.
The remaining twelve findings of `14-REVIEW-GAPCLOSURE.md` are narrower, but this phase's own
`13-REVIEW-DISPOSITIONS.md` precedent (cited by `14-PATTERNS.md` as this document's exact analog)
establishes that a review finding answered only inside a plan SUMMARY is a finding no later reader
looks for. T-14-100 in this plan's own threat register names this precisely: "a finding answered
only inside a plan SUMMARY, where no later reader looks for it." This document is the mitigation.

## The fourteen findings, dispositioned

Two values only: `closed` (names the enforcing check and the task that created or amended it) and
`accept` (states the rationale for taking the risk). A `closed` row with no named check is not a
disposition and must not be written (`CLAUDE.md` § "Threat models: a mitigation must name what
enforces it").

| Finding | Severity | Disposition | Enforcing check or reason |
|---|---|---|---|
| GC-01 | critical | closed | Both fence trackers now recognise an info-string, tilde-with-info, nested, indented, or unclosed-at-EOF opener, with the closing delimiter kept strictly bare. **Checkpoint gate** (`tests/test_governance_coverage_phase_fourteen_checkpoint.py`): `_FENCE_OPEN_RE` replacing `_FENCE_RE`, pinned by `test_the_checkpoint_scanner_handles_every_fence_delimiter_form` (six legs, including the inversion direction), `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` (the real-corpus sweep that would have caught `14-06-SUMMARY.md`'s 12 hidden headings), and `test_the_fence_mask_conforms_to_the_declared_specification` (this module's own `_FENCE_SPEC_CASES`). **Debt-closure gate** (`tests/test_governance_coverage_phase_fourteen_debt_closure.py`), the duplicate copy: the identical semantics, declared fresh, pinned by `test_the_closure_row_parser_handles_every_fence_delimiter_form` (six legs) and this module's own independently-declared `test_the_fence_mask_conforms_to_the_declared_specification`. Plan `14-12` Tasks 1 and 2. |
| GC-02 | critical | closed | `classify_checkpoint_section` and the text handed to `_looks_like_a_ruling_attempt` inside `_checkpoint_sections` are now fence-aware on the section's own body, via the new `_unfenced_text` helper, applied before any marker is looked for. `test_the_checkpoint_classifier_is_fence_aware_on_the_section_body` pins both the `DEFECT` leg (classification driven directly) and the `malformed checkpoint section` raise leg (driven through `_checkpoint_sections`), plus a converse no-over-suppression leg. Plan `14-12` Task 1. |
| GC-03 | warning | closed | `_fails_to_resolve`'s bare-boolean swallow is replaced by `_resolution_failure_message`, which returns the resolver's own `AssertionError` text. Controls 1, 2 and 5 of `test_the_closure_record_resolver_can_actually_fire` now assert their own measured substring (`does not exist`, `not defined at module level`, `escapes tests/`) rather than merely that some assertion fired. Plan `14-12` Task 2. |
| GC-04 | warning | closed | `_RETIRED_WORD_PATTERN` (banned only the inflection `collected`) is replaced by `_COLLECT_FAMILY_PATTERN` plus a named `_COLLECTION_QUALIFIERS` tuple and a sentence-scoped `_unqualified_collection_claims` helper. `test_the_citation_resolvers_own_claim_matches_what_it_enforces` is re-pinned with five legs: no unqualified claim in either real `__doc__`, none in the closure record's own evidence cells (narrowed per GC-04's own second half, guarded against `FileNotFoundError`), the retained non-vacuity anchor, and a new leg 5 proving the helper catches all four synthetic overclaims from `<measured_facts>` item 5 while passing three real qualified forms. The review's own suggested replacement regex was measured to ship RED (`<measured_facts>` item 5) and is not adopted. Plan `14-12` Task 2. |
| GC-05 | warning | closed | The CWD-dependent `Path("pyproject.toml").is_file()` assertion is deleted. `test_schema_path_outside_the_frozen_bundle_is_refused` is re-parametrized with a second `expected_target` argument anchored to `REPO_ROOT` (or to the test file's own resolved path for the third payload), asserted to exist before the refusal is driven. The review's own suggested replacement payload (`../schemas`) was measured, by direct inspection, to resolve back onto `CONTRACTS_SCHEMA_DIR` itself and not raise `SchemaPathOutsideContractsBundleError` at all, so it is not adopted; `../contract_freeze.json` (a real, existing file genuinely outside the bundle) is used in its place. Plan `14-12` Task 3. |
| GC-06 | warning | closed | The AST-walking body of `test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg` is extracted into `_assert_constructs_validator_with_live_registry_kwarg`, parametrised by function name. The cited test keeps its exact name (`<measured_facts>` item 7's binding constraint — `14-DEBT-CLOSURE.md`'s V1-12 row cites it by full `path::name`). A new sibling, `test_evidence_record_errors_constructs_its_validator_with_the_registry_kwarg`, closes the previously-unpinned second call site. Both now additionally assert the `registry` keyword's value is not a constant `None` — `registry=None` used to satisfy the original, keyword-name-only pin. Plan `14-12` Task 3. |
| GC-07 | warning | closed | `test_the_cr04_defect_reproduction_switch_still_reproduces_cr04` drives `_cell_citations` both ways over a backticked citation cell, making the `discard_backtick_span_citations=True` branch and its two helpers (`_backtick_spans`, `_inside_any_span`) executable rather than a docstring claim. Plan `14-12` Task 2. |
| GC-08 | warning | closed | `test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle` is renamed to `test_no_duplicate_contracts_schema_exists_under_schemas_src_or_tests`, stating the three directories `_DUPLICATE_SEARCH_DIRS` actually searches rather than a repository-wide guarantee it never delivered. The review's own repository-wide-`rglob` option is declined in writing, in the test's own docstring, on the grounds that widening a governance sweep across the protected Wave 2D material (`CLAUDE.md` § Environment invariants) mid-milestone risks failures this plan has no authority to resolve. The non-vacuity block now asserts every entry of `_DUPLICATE_SEARCH_DIRS` genuinely exists and is walked (closing the compounding half the review names); `schemas` and `tests` are additionally held to a "contributed at least one discovered file" bar, which `src` is not, because `src` measurably contains zero `.json` files today — documented rather than silently required to hold. Confirmed not cited by `14-DEBT-CLOSURE.md` before renaming (`<measured_facts>` item 7). Plan `14-12` Task 3. |
| GC-09 | info | closed | `_ROW_CANDIDATE_PATTERN` (`^\|\s*V1-\d\d\s*\|`) is added; `_closure_rows` now raises `AssertionError` naming the line for any unmasked line matching it but not the stricter, fully-terminated `_ROW_LINE_PATTERN`. `test_a_row_shaped_line_missing_its_terminator_raises_rather_than_vanishing` pins both the raise (unfenced) and its absence (the same shape inside a fence, per WR-01). The dead `re.MULTILINE` flag is dropped from `_ROW_LINE_PATTERN`. Plan `14-12` Task 2. |
| GC-10 | info | closed | The pure alias `ruling_claim = has_ruled` is deleted; `has_ruled` is used directly in the guard below it. Covered by the pre-existing `test_the_phase_fourteen_checkpoint_classifier_distinguishes_all_four_states`, which continues to pass unchanged (no behaviour change, a readability fix). Plan `14-12` Task 1. |
| GC-11 | info | **accept** (material half closed, structural half accepted — see below) | See § GC-11 below. |
| GC-12 | info | closed | The bare `40` in `_is_substantive_rationale` is replaced by a named `_MIN_RATIONALE_CHARS: Final[int] = 40` with a one-line rationale in its own comment. Boundary legs at 39 (rejected) and 40 (accepted) surviving characters are added to `test_the_closure_record_resolver_can_actually_fire`. Plan `14-12` Task 2. |
| GC-13 | info | closed | `_marker_line_present` now requires the marker to be followed by end-of-line, whitespace, or punctuation — a negative lookahead over `[A-Za-z0-9_]` after the escaped marker — so `RULED OUT: option A was discarded` no longer sets `has_ruled`. The dead trailing `\s*$` on the old `_FENCE_RE` disappeared when it was replaced by `_FENCE_OPEN_RE` (GC-01). Covered by the pre-existing four-state classifier test and the fence-form tests; no new synthetic leg was needed because the fix is a pure narrowing with no existing control depending on the old broad match. Plan `14-12` Task 1. |
| GC-14 | info | closed | Control 5 of `test_the_closure_record_resolver_can_actually_fire` now builds the traversal probe as a real evidence-cell string, extracts it with `_cell_citations` (asserting the extraction is non-empty with its own message), and only then asserts the containment-failure message via `_resolution_failure_message` — routing the control through the real path the comment above `_CITATION_PATTERN` describes, rather than handing the traversal string directly to the resolver. Plan `14-12` Task 2. |

**Fourteen findings, all dispositioned: 13 `closed` with a named check (GC-01, GC-02, GC-03,
GC-04, GC-05, GC-06, GC-07, GC-08, GC-09, GC-10, GC-12, GC-13, GC-14), 1 `accept` with a stated
rationale (GC-11).** Self-count, run against the table above:

```
./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-REVIEW-GAPCLOSURE-DISPOSITIONS.md').read_text(encoding='utf-8'); rows=re.findall(r'^\| (GC-\d\d) \|', t, re.M); print(len(rows), len(set(rows)))"
```

prints `14 14`.

### GC-11 — the one deliberate, non-bulk judgement

**`accept`**, for the duplicated mutation table itself — the structural half of the finding.
`test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so`'s three-mutation table
(`tests/test_aa4_evidence_contract.py`) duplicates the `@parametrize` table in
`test_malformed_record_is_rejected_with_the_specific_message`. **Why accepted rather than
repaired:** hoisting the table to a shared module-level constant means rewriting both consuming
tests at once, and the newer of the two copies is exactly where the weaker `control_id` expectation
already arrived once — a hoist performed under this plan's own time pressure risks repeating that
exact drift in the act of "fixing" it. The residual this leaves — a future third copy of the table
could drift again — is recorded here, not hidden.

**The material half is closed, not accepted.** The single *observable* consequence GC-11 names —
the newer `control_id` leg's regex (`r"does not match '\^EMS-CTRL-"`) dropping the `[0-9]{3}$`
anchor the older table already pins — is tightened in place to the fully anchored form
(`r"does not match '\^EMS-CTRL-\[0-9\]\{3\}\$'"`). This closes the one place the duplication had
already produced a real strength divergence, without touching the duplication's structure. Plan
`14-12` Task 3.

## Two places `14-REVIEW-GAPCLOSURE.md`'s own suggested fixes were measured wrong

A review is evidence, not an instruction set. `<measured_facts>` items 4 and 5 of `14-12-PLAN.md`
record two places this review's own suggested code was driven against the live tree and found not
to hold, both adopted with a different resolution instead of transcribed:

1. **GC-02's own fix, applied as literally suggested, is self-contradictory.** The review asks for
   `_unfenced_text` to be applied both inside `classify_checkpoint_section` and inside
   `_checkpoint_sections`' call to `_looks_like_a_ruling_attempt`, and then asks that its own
   fixture be pinned as classifying `"DEFECT"`. Measured directly: with the second change applied,
   that fixture's only markers are fenced, so `_checkpoint_sections` **raises**
   `malformed checkpoint section` before anything is classified — the fixture never reaches
   `classify_checkpoint_section` through that path. This plan adopts both changes (the raise is the
   louder, correct outcome, and the review explicitly wants it) and pins the fixture with **two**
   legs that are both true: `classify_checkpoint_section` driven *directly* on the fixture text
   returns `DEFECT`, and the same document through `_checkpoint_sections` raises. Neither leg is
   dropped in favour of the other.
2. **GC-04's own suggested replacement regex ships RED.** The review's suggested
   `\bcollect(?:s|ed|ing|ion|able)?\b(?![^.]*\bnot sufficient\b)` still matches this module's own
   `__doc__` three times (`collect`, `collect`, `collection`), because the lookahead searches
   forward for the qualifier and two of the three occurrences have their qualifier *preceding* the
   word. Not adopted. A sentence-scoped qualifier-proximity design (split into sentences; flag any
   sentence with a collect-family token and no qualifier from a named tuple) was measured green
   against both real `__doc__` values and against four synthetic overclaims, and is what plan
   `14-12` Task 2 ships instead.
3. **GC-05's own suggested replacement payload does not reach the guard it is meant to prove.** The
   review's suggested first traversal payload, `"../schemas"`, was measured by direct inspection to
   resolve back onto `CONTRACTS_SCHEMA_DIR` itself (not outside it), so
   `SchemaPathOutsideContractsBundleError` is never raised for it at all — `_read_schema_bytes`
   would instead fail with `IsADirectoryError` attempting to read a directory as schema bytes, which
   is not the exception this test asserts. `"../contract_freeze.json"` — a real, existing file that
   genuinely resolves outside the frozen bundle — is used in its place.

## Named non-actions

Four things this wave deliberately did not do, so a later reader does not mistake silence for
completion:

1. **`14-REVIEW-GAPCLOSURE.md` is not edited.** Its 14 finding IDs are what this record cites, and
   the source document remains byte-unchanged — verified by `git diff --quiet` at the close of this
   plan.
2. **`14-06-SUMMARY.md` is not edited.** It is the inversion's regression subject (GC-01(b)) and a
   committed record of a completed plan; the repair is proved *against* it, in place, per
   `<measured_facts>` item 15. Rewording a document to suit a parser is exactly what
   `14-02-SUMMARY.md` § "Deviations from Plan" records being done twice before, and this plan does
   not repeat it.
3. **`.planning/STATE.md` is not touched at all.** No task in this plan edits it, and no `state.*`
   SDK verb was invoked anywhere in this plan's execution — every one of them regenerates STATE.md's
   disclosed `progress:` block, including on no-ops, per `<measured_facts>` item 11. Its disclosed
   impossible progress figures (`total_plans: 135`, `completed_plans: 136`, `percent: 100`) remain
   exactly as `## Known Defect` discloses them, and its SHA-256 is unchanged by this plan
   (confirmed in `14-12-SUMMARY.md`).
4. **The Phase 14 checkbox in `.planning/ROADMAP.md`'s top checklist is not ticked.** Phase
   completion is `/gsd:verify-work`'s determination, not this plan's — the same discipline
   `13-REVIEW-DISPOSITIONS.md` § "Named non-actions" states for Phase 13.

---

*Phase: 14-v1-0-debt-triage*
*Plan: 14-12, Task 4*
*Written: 2026-09-09*
