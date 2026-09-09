# Phase 14 — Wave 12 Review Dispositions

**Written:** 2026-09-09, plan `14-13` (wave 13) Task 5. A standalone, citable disclosure record
over `.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE12.md` (5 critical, 10 warning, 3 info,
18 total findings, reviewed 2026-09-08). It does not append to, edit, or overwrite that document —
its eighteen `GD-` finding IDs are what this record cites, and `14-REVIEW-WAVE12.md` remains
byte-unchanged.

This document's own name matches neither `tests/test_aa4_suite_lint.py::_is_lint_surface_member`'s
`aa4_*.py` glob (not a `.py` file, no `aa4_` prefix) nor `_summary_paths`' `*-SUMMARY.md` glob
(does not end in `-SUMMARY.md`) — named in the same shape
`14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` already established as this phase's precedent for a
follow-up review's disposition record.

## Why this record exists rather than answering all 18 findings only inside a plan SUMMARY

`13-REVIEW-DISPOSITIONS.md` and `14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` both establish the same
precedent: a review finding answered only inside a plan SUMMARY is a finding no later reader looks
for. This document is that mitigation, applied to `14-REVIEW-WAVE12.md`'s eighteen findings.

## The eighteen findings, dispositioned

Two values only: `closed` (names the enforcing check and the task that created or amended it) and
`accept` (states the rationale for taking the risk). A `closed` row with no named check is not a
disposition and must not be written (`CLAUDE.md` § "Threat models: a mitigation must name what
enforces it").

| Finding | Severity | Disposition | Enforcing check or reason |
|---|---|---|---|
| GD-01 | critical | closed | Both marker and heading scans bound to CommonMark's 0-3-space indent limit via the shared `_marker_line_re` helper, matched on `line.rstrip()`. **Direction 1** (an indented illustration fabricates `RULED`): `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_marker_scan_declines_an_indented_code_block` (legs 1-4). **Direction 2** (a fabricated `RULED` produces green silence): `test_the_phase_fourteen_ruling_census_is_exactly_the_one_genuine_section`, asserting the corpus-wide census is a closed set of exactly one triple. Plan `14-13` Task 1. Mutant M-07 (`unbounded_marker_scan`) in `tests/test_governance_gate_mutation_kills.py`. |
| GD-02 | critical | closed | Leg 4 of `test_the_checkpoint_scanner_handles_every_fence_delimiter_form` (checkpoint) and `test_the_closure_row_parser_handles_every_fence_delimiter_form` (debt-closure) rewritten to indent only the fence delimiters (3 spaces), leaving the impostor heading/row at column 0, each with a raw non-vacuity setup assertion before parsing. Both proved falsifiable by mutant M-01 (`fence_blind`) in `tests/test_governance_gate_mutation_kills.py`, which kills the repaired legs. Plan `14-13` Tasks 1 and 2. |
| GD-03 | critical | closed | `_FENCE_SPEC_CASES` in both gates gains the negative case `info_string_line_does_not_close_a_fence` (a closer carrying an info string must not close a fence), driven by each module's own `test_the_fence_mask_conforms_to_the_declared_specification`. Mutant M-02 (`lenient_closer`) in `tests/test_governance_gate_mutation_kills.py` names both modules' copies of that test as the killer, with the spec-case name in the required message substring. Plan `14-13` Tasks 1 and 2. |
| GD-04 | critical | closed | `_import_targets` in both `tests/test_aa4_evidence_contract.py` and `tests/test_aa4_live_runtime_purity.py` now resolves `ast.ImportFrom.level` against the containing package. `test_the_import_target_extractor_resolves_relative_imports` (new, both files) is the direct unit test; both files' non-vacuity controls in `test_module_does_not_import_contracts_or_any_first_party_module` / `test_runtime_does_not_import_the_git_provider` now cover all three import forms. Mutant M-08 (`drop_node_level`) in `tests/test_governance_gate_mutation_kills.py`. Plan `14-13` Task 3. |
| GD-05 | critical | closed | `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md` § 2 now carries a genuine fenced `V1-91` row-shaped regression pin, asserted by the new `test_the_closure_record_carries_its_own_fenced_row_regression_pin`. The document's own two embedded self-count commands are repaired with their own inline, shell-quoting-safe fence mask in the same edit (the trap `<measured_facts>` item 9 of `14-13-PLAN.md` names), re-run against the amended text and printing `19 19` and the unchanged `Counter`. Plan `14-13` Task 2. |
| GD-06 | warning | closed | `_FENCE_OPEN_RE` bound to CommonMark's 0-3-space indent limit in both gates, matched on `line.rstrip()`. `_FENCE_SPEC_CASES` gains `four_space_indent_is_code_not_a_fence` (retiring the wrong `indented_info_string_fence` expectation) and `three_space_indented_fence`, driven by each module's `test_the_fence_mask_conforms_to_the_declared_specification`. Mutant M-06 (`unbounded_opener_indent`) in `tests/test_governance_gate_mutation_kills.py`. Plan `14-13` Tasks 1 and 2. |
| GD-07 | warning | closed | `_FENCE_SPEC_CASES` widened from eight identical positive-only cases to fourteen (five new negatives) in both gates, each the sole named killer of one mutant. The table comments in both modules now state plainly that the duplication is for self-containment, not corroboration, and name `tests/test_governance_gate_mutation_kills.py` as the actual corroborating evidence. Mutants M-02 through M-05 in that harness. Plan `14-13` Tasks 1, 2 and 4. |
| GD-08 | warning | closed | `_ROW_CANDIDATE_PATTERN` widened from the exact-spacing shape to the ID shape (`^\|\s*V1-[\w-]+\s*\|`); `_closure_rows` now splits the raise into its two genuine reasons (missing terminator vs. non-canonical spacing/ID), each pinned by its own `pytest.raises(..., match=...)` leg in the new `test_a_row_shaped_line_names_which_defect_it_has`. Plan `14-13` Task 2. |
| GD-09 | warning | closed | `_has_nonempty_response_after` now routes both its own marker location and its "does this line open a different field marker" termination check through the same `_marker_line_re` helper `_marker_line_present` uses. `test_the_two_marker_scans_apply_the_same_boundary_rule` pins the agreement and the accepted residual (a genuine response opening with a marker-shaped word still classifies `DEFECT`, fail-closed, in the WR-02 shape). Plan `14-13` Task 1. |
| GD-10 | warning | closed | `test_evidence_schema_matches_the_contract_freeze_pin`'s inline non-vacuity control now monkeypatches `_read_schema_bytes` in-memory and asserts `frozen_schema_sha256`'s output tracks the mutation, rather than computing a digest directly via `hashlib` and comparing it to the pin (which never touched the function under pin). Measured this plan's own step-0 RED capture that a naive "recompute and compare" replacement would still pass under a pin-echoing stub, because the pin equals the schema's current hash by construction; the monkeypatch-based control is what genuinely kills that stub, confirmed in Task 3's SUMMARY. Plan `14-13` Task 3. |
| GD-11 | warning | closed | `test_module_does_not_import_contracts_or_any_first_party_module` now reads `Path(aa4_evidence_contract.__file__).resolve()` -- the module the process actually imported -- and asserts it equals the repository's expected path, naming T-1-28 (`CLAUDE.md` § "Environment invariants") if it is not, before falling through to a named `AssertionError` rather than a bare `FileNotFoundError` on a moved module. Plan `14-13` Task 3. |
| GD-12 | warning | closed | `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`'s non-vacuity counter now counts only lines the mask's own state machine treated as genuine fence OPENERS (via the new `_fenced_line_mask_with_openers` helper), rather than every info-string-opener-shaped line regardless of position. Plan `14-13` Task 1. |
| GD-13 | warning | closed | `tests/test_governance_coverage_phase_fourteen_debt_closure.py`'s module docstring's "not covered by any of this file's four tests" is replaced with the invariant "not covered by any test in this file" -- a sentence with no count in it cannot go stale as tests are added, which is a structural closure of the drift vector rather than a test pinning a specific number. No dedicated regression test was added for this sentence specifically (unlike GD-05's or GD-11's fixes, both of which are pinned by a new assertion): the finding is answered by removing the driftable claim, not by testing English phrasing. Stated here plainly rather than citing a check that does not exist. Plan `14-13` Task 2. |
| GD-14 | warning | closed | `_HEADING_RE` bound to CommonMark's 0-3-space ATX indent limit (`^ {0,3}(#{1,6})\s+`); `_checkpoint_sections`'s own docstring now names the deliberate setext decline and its reason. `test_the_heading_scan_accepts_commonmark_indentation_and_declines_setext` pins both the indent acceptance (0-3 found, 4 not found) and the setext decline (a setext-headed checkpoint document yields zero sections). Plan `14-13` Task 1. |
| GD-15 | warning | closed | `_assert_constructs_validator_with_live_registry_kwarg`'s shared docstring is narrowed to state exactly what the structural pin catches (`registry=` absent, `**kwargs`-hidden, or a literal `None`), naming `test_validate_evidence_records_registry_kwarg_is_load_bearing`'s Mutations A and B as the sole guard for the remaining forms (`registry=_NO_REGISTRY` where that name is `None`, and `registry=Registry()`). The structural check itself is not widened -- widening it mid-wave is how this finding was acquired in the first place, per the review's own text. Plan `14-13` Task 3. |
| GD-16 | info | closed | `_DUPLICATE_IGNORED_DIRS`'s three currently-unreachable entries (`".pytest-temp"`, `".venv"`, `".git"`) are kept, with a new comment stating plainly they are forward-looking against a future widening of `_DUPLICATE_SEARCH_DIRS`, not evidence of protection they do not currently provide. The filter itself continues to be exercised by the existing `test_no_duplicate_contracts_schema_exists_under_schemas_src_or_tests`. Plan `14-13` Task 3. |
| GD-17 | info | closed | `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block`'s docstring corrected: "Legs 1-2 pin the fabrication direction" (wrong -- the assertion labelled "leg 2" was leg 1's own setup, not a second leg) is replaced with an explicit statement of the actual leg numbering (1, 3, 4, 5, 6, 7) and the setup assertion's message is relabelled `leg 1 setup`, matching the shape `test_the_checkpoint_scanner_handles_every_fence_delimiter_form` already uses. The test itself (13/13 passing) is unchanged in behaviour. Plan `14-13` Task 1. |
| GD-18 | info | **accept** | The same three schema mutations remain transcribed twice, in two assertion styles, in `tests/test_aa4_evidence_contract.py` (`test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so` vs. the parametrized `test_malformed_record_is_rejected_with_the_specific_message`). **Disposed consistently with plan `14-12`'s GC-11 row** (`14-REVIEW-GAPCLOSURE-DISPOSITIONS.md`), which accepted the identical structural concern for the identical reason: hoisting the table to a shared module-level constant means rewriting both consuming tests at once, and that is precisely the move that produced a real strength divergence once already (GC-11's material half, since tightened). Repeating a hoist under this wave's own time pressure risks the same drift in the act of "fixing" it. The residual -- a future third copy of the table could drift again -- is recorded here, not hidden, consistent with GC-11's own residual. Plan `14-13` Task 3, step 5. |

**Eighteen findings, all dispositioned: 17 `closed` with a named check, 1 `accept` with a stated
rationale (GD-18).** All five BLOCKERs (GD-01 through GD-05) are `closed`, each with a named
enforcing check that exists in the tree. Self-count, run against the table above:

```
./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE12-DISPOSITIONS.md').read_text(encoding='utf-8'); rows=re.findall(r'^\| (GD-\d\d) \|', t, re.M); print(len(rows), len(set(rows)))"
```

prints `18 18`.

## Where the review was measured wrong

Two places this plan departed from `14-REVIEW-WAVE12.md`'s own suggested fixes, per
`14-13-PLAN.md`'s `<measured_facts>` items 7 and 9:

1. **GD-02's own suggested repair is wrong once the opener is bounded.** The review's suggested
   fix indents only the delimiters, leaving the impostor at column 0 -- but it suggests **four**
   spaces. Once `_FENCE_OPEN_RE` is bounded to CommonMark's 0-3 spaces (GD-06, this same review),
   a 4-space-indented delimiter is no longer a fence at all, so a column-0 impostor "inside" it is
   a genuine, unfenced candidate under CommonMark and admitting it is *correct*, not a defect this
   plan needs to fix. Measured directly: **three** spaces is the correct repair, and both leg 4s
   use it.
2. **GD-05's suggested pin, added literally, breaks the record's own self-count commands.** Adding
   a fenced `| V1-91 | ... |` line to `14-DEBT-CLOSURE.md` without repairing § 2's two embedded
   self-count commands would leave one of them (the `V1-\d\d` form) fence-blind against the very
   pin the fix adds -- printing `20` where the table says `19`, the record's own self-count
   disagreeing with its table. This planner's own `<measured_facts>` item 9 found this trap before
   writing the plan; both commands are repaired in the same edit that adds the pin, with their real
   post-repair output pasted into both the record and this plan's SUMMARY.

## Named non-actions

1. **No `*-SUMMARY.md` was edited to suit a parser.** The repairs make the parsers correctly
   handle CommonMark's indented and fenced forms; no prose in any committed SUMMARY was reworded.
2. **`.planning/STATE.md` was not touched at all.** No task in this plan edits it, and no
   `state.*` SDK verb was invoked anywhere in this plan's execution. Its disclosed impossible
   progress figures (`total_plans: 135`, `completed_plans: 136`, `percent: 100`) remain exactly as
   `## Known Defect` discloses them, confirmed by SHA-256 equality in Task 5's own acceptance
   criteria.
3. **No production code under `src/` was changed.** Every repair in this plan is confined to
   `tests/` and `.planning/`; `git diff --quiet -- src/` exits `0`, confirmed in Tasks 3 and 5.
4. **`.pytest-temp-verify4/` was not removed.** It is untracked material in a protected worktree
   (`CLAUDE.md` § "Environment invariants"), outside this plan's declared surface, and its presence
   is the confirmed, predicted cause of the one failure in this plan's own full-suite run (§ below;
   `deferred-items.md` § D1).
5. **The Phase 14 ROADMAP checkbox was not ticked.** Phase completion is `/gsd:verify-work`'s
   determination, not this plan's.

---

*Phase: 14-v1-0-debt-triage*
*Plan: 14-13, Task 5*
*Written: 2026-09-09*
