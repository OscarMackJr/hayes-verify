# Phase 15 -- Gap-Closure Review Dispositions

**Written:** 2026-09-10, plan `15-26` Task 2. A standalone, citable disclosure record over
`.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE.md` (commit
`9b378754d6`) -- the re-review of gap-closure plans `15-10`..`15-17`'s own surface. It does not
append to, edit, or overwrite that document -- its 15 finding IDs (`GC-WR-01`..`GC-WR-09`,
`GC-IN-01`..`GC-IN-06`) are what this record cites, and `15-REVIEW-GAPCLOSURE.md` remains
byte-unchanged since that commit
(`tests/test_demo0_review_dispositions.py::test_the_gap_closure_review_is_byte_unchanged_since_its_commit`,
confirmed by `git hash-object` against the committed blob, both read-only `--no-optional-locks`
git calls). Following `15-REVIEW-DISPOSITIONS.md`'s own precedent (itself following
`13-REVIEW-DISPOSITIONS.md`'s), with the same five-column table shape (`| ID | Severity |
Disposition | Enforcing check or reason | Closing plan |`).

**Any further review of the round-two gap-closure surface (plans `15-18`..`15-27`) is directed to
a new document with its own distinct ID prefix, never to a re-review of `15-REVIEW.md` or
`15-REVIEW-GAPCLOSURE.md`.** Both are cited by ID throughout this record and must never be
overwritten; `test_the_original_review_is_byte_unchanged_since_its_commit` and
`test_the_gap_closure_review_is_byte_unchanged_since_its_commit` enforce that going forward.

## The fact a reader must not have to discover

`15-REVIEW-DISPOSITIONS.md` reported all 28 of `15-REVIEW.md`'s own findings `closed`. The
gap-closure re-review measured ten of those rows closed only for the exact shape `15-REVIEW.md`
tested, with a sibling shape of the same defect class left open. Two of the ten were CRITICAL
residuals:

- **The population authority gate still trusted a self-declared label (CR-05's own residual,
  GC-WR-01).** `evaluate_authoritative_population` checked a `read_mode` field the caller supplied
  and validated the commit only for `None` -- working-tree content relabelled `"blob"` with an
  unresolvable commit string still returned `READY_FOR_SPECIFICATION`. A test committed at the
  time asserted that relabelled shape as the passing leg.
- **The `ACTIVATED` predicate still trusted caller-supplied facts (CR-06's own residual,
  GC-WR-02).** It no longer trusted the record's self-declared classification, but it still took
  the record's content and its git state from the caller, binding neither to the record's own
  path -- a file naming itself as its own activation record, or a record at a nonexistent or
  `..`-escaping path, still reached `ACTIVATED`.

Stated plainly, not softened: this is the same "closed on the measured shape, open on the sibling"
pattern `CLAUDE.md`'s "Threat models: a mitigation must name what enforces it" section exists to
catch -- a disposition record cannot itself measure whether its own citations still cover the
whole defect class the finding named, only that they resolve to a real test. The gap-closure
review supplied that second measurement; this record is where its findings are dispositioned in
turn.

Neither CRITICAL residual reached wrong authority through the shipped build path at the time of
either review: `build_authority_record` passed the population gate only a blob read, and the
record builder never passed activation arguments to the classifier. That is why
`15-REVIEW-GAPCLOSURE.md` itself rated both residuals WARNING, in line with `15-REVIEW.md`'s own
severity for each one's parent finding, not CRITICAL.

## The 15 gap-closure findings, dispositioned

Three disposition values, matching `15-REVIEW-DISPOSITIONS.md`'s own vocabulary: `closed` (names a
check that now enforces it, confirmed present in the tree before the row was written), `corrected`
(prose-only -- the defect was a stale or false claim, not a missing control), and `accept` (states
the reason a residual risk is taken). Every `closed` row below was confirmed, before being
written, to resolve via `tests/test_demo0_review_dispositions.py::_defines_test` -- an `ast.parse`
module-level `FunctionDef` lookup, never a substring match -- and every citation in a `closed`
row's own cell resolves, not merely one
(`tests/test_demo0_review_dispositions.py::_closed_row_problems`, GC-IN-02's own closure below).

| ID | Severity | Disposition | Enforcing check or reason | Closing plan |
|---|---|---|---|---|
| GC-WR-01 | WARNING | closed | tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority, ::test_a_malformed_or_absent_commit_is_refused_before_any_read, ::test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised, ::test_the_authority_gate_accepts_no_population_content_from_its_caller, via evaluate_authoritative_population's new signature -- it performs its own blob read at a validated full-40-hex commit and accepts no caller-supplied population content or read_mode label | 15-18 |
| GC-WR-02 | WARNING | closed | tests/test_demo0_source_classifier.py::test_an_activation_record_naming_itself_never_activates, ::test_an_activation_record_path_outside_the_repository_never_activates, ::test_an_activation_record_git_state_measured_for_another_path_never_activates, tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_activates_only_a_committed_record_bound_to_the_source, ::test_only_the_reader_backed_resolver_supplies_activation_facts, via published_activation_record's three new pure-layer refusals (plan 15-21) plus the reader-backed resolver and its AST call-site guard (plan 15-22) -- 15-21's own SUMMARY discloses its neutralised-control REDs were proven non-mutating by byte-exact sha256/size comparison, not git diff --quiet, since the tracked files already carried uncommitted edits at harness time | 15-21, 15-22 |
| GC-WR-03 | WARNING | closed | tests/test_demo0_component_discovery.py::test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved, ::test_an_unreadable_directory_makes_the_search_unresolved_not_absent, via the fold branch's own status allowlist and the raising os.walk-based _walk_files replacing every rglob call site -- 15-23's own SUMMARY discloses leg (b) of the first test's RED was captured through a scratch-copy harness (override rule 7's own named exception), the tracked module never touched for that capture | 15-23 |
| GC-WR-04 | WARNING | closed | tests/test_demo0_authority_record_schema.py::test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected, ::test_a_non_canonical_validated_control_id_is_rejected, ::test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected, ::test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected, ::test_a_component_path_classification_whose_reason_contradicts_it_is_rejected, tests/test_demo0_authority_record.py::test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits, ::test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count, via six of the eight contradictory shapes rejected structurally in the schema and the remaining two refused by write_authority_record's own _semantic_contradictions check before any file is opened | 15-24 |
| GC-WR-05 | WARNING | closed | tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused, tests/test_demo0_population_gate_mutation_kills.py::test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm, via _corroborator_control_ids returning (ids, invalid_indices) and arm 9 widened to six independently-checked disagreement shapes -- 15-19's own SUMMARY discloses its own sixth shape (corroborator entry count vs. its own scope_count) is proven only by the unit test's own assertions, not by a dedicated PM-09 mutant leg, a gap disclosed there rather than left implicit | 15-19 |
| GC-WR-06 | WARNING | closed | tests/test_demo0_source_classifier.py::test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms, via the widened _DRAFT_NAME_RE (numbered, plural, and v-plus-digits draft forms) -- the same byte-exact-checksum neutralised-control disclosure named under GC-WR-02 above applies to this row's own REDs too | 15-21 |
| GC-WR-07 | WARNING | closed | tests/test_demo0_source_classifier.py::test_an_unmeasured_git_fact_is_a_read_failure_not_published, via classify_source's own new row 0 (bool-strict fact refusal), checked ahead of row 1, so a direct synthetic caller can no longer coerce an unmeasured fact by truthiness -- the same byte-exact-checksum neutralised-control disclosure named under GC-WR-02 above applies to this row's own REDs too | 15-21 |
| GC-WR-08 | WARNING | closed | tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes, ::test_every_phase_fifteen_document_is_reached_by_the_scanner, ::test_the_pinned_historical_runner_lines_are_exact_and_still_offending, via the widened detector (case-insensitive, windowless suffix, bare-runner-as-first-word, cd-invalidation) and the widened scan surface (every 15-*.md document except the two review documents) -- disposition detail, including the two developer rulings this closure rests on, recorded in 15-REVIEW-DISPOSITIONS.md's own "GC-WR-08 disposition detail" section, not restated here | 15-25 |
| GC-WR-09 | WARNING | closed | tests/test_demo0_git_reader.py::test_the_repository_roots_resolve_from_this_file_not_the_process_cwd, via _HAYES_ROOT/_EMS_ROOT resolved from Path(__file__), never the process cwd, proven by a chdir'd RED and an independent re-launch from the platform home directory | 15-20 |
| GC-IN-01 | INFO | closed | tests/test_demo0_git_reader.py::test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception, ::test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error, via a NUL-byte refusal in _path_is_repository_relative ahead of the separator split, plus ValueError added to _run_git's own except tuple | 15-20 |
| GC-IN-02 | INFO | closed | tests/test_demo0_review_dispositions.py::test_the_citation_checker_rejects_a_row_with_one_invented_citation, via _closed_row_problems's new every-citation rule (a full tests/<file>.py::<name> span, a bare ::<name> continuation, or a bare test_<name> token, each resolved against the nearest preceding file mention) replacing the old any-one-resolves rule -- this plan (15-26) is this finding's own closing plan | 15-26 |
| GC-IN-03 | INFO | closed | tests/test_demo0_population_gate.py::test_the_derived_count_agrees_with_an_independent_corroborator_declaration, ::test_the_two_population_sources_agree_on_the_exact_id_set, tests/test_demo0_population_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module, via all four legs (the two named tests, plus the mutation harness's own before/after baseline) now reading the blob at the resolved EMS commit instead of the working tree | 15-19 |
| GC-IN-04 | INFO | corrected | Prose-only, no missing control: the mutation-kills module's stale "Nine named mutants, PM-01..PM-09" docstring paragraph and its equally-stale "PM-09 carries TWO MutantTargets" claim were rewritten to name _sweep_problems steps 2-3 as the actual per-arm reason proof (never a killer's own text, since all eleven killer bodies are identical) and to state the current, code-derived counts (11 mutants, 17 targets at the time; both docstrings now derive rather than hard-code the figure) | 15-19 |
| GC-IN-05 | INFO | closed | tests/test_demo0_authority_record.py::test_an_interrupted_write_leaves_the_previous_record_intact, via write_authority_record's atomic .tmp-sibling-plus-os.replace write, with unlink-and-reraise on any exception during the write | 15-24 |
| GC-IN-06 | INFO | closed | tests/test_demo0_authority_record.py::test_an_unwritable_record_exits_with_a_named_code_not_a_traceback, via main() catching AuthorityRecordInvalidError, printing a one-line stderr message, and returning the new EXIT_AUTHORITY_RECORD_INVALID instead of letting the exception propagate as an uncaught traceback | 15-24 |

**15 findings dispositioned: 9 WARNING (GC-WR-01..GC-WR-09), 6 INFO (GC-IN-01..GC-IN-06). 14
`closed`, 1 `corrected` (GC-IN-04). No `accept` disposition was needed -- every gap-closure finding
now has either a named, tree-resolvable enforcing check, or (for GC-IN-04) a stated reason no new
check was needed.** Counted programmatically against the table above by
`tests/test_demo0_review_dispositions.py::test_every_gap_closure_review_finding_is_dispositioned_exactly_once`
and `::test_every_closed_gap_closure_disposition_names_only_tests_that_exist`.

## D15-19

`15-REVIEW-GAPCLOSURE.md`'s own "D15-19 (option C): verified" section re-confirmed the ruling
unchanged at review time (`demo0_source_classifier.py:208-259`, activation consulted only on the
row that would otherwise be `PUBLISHED`). Plans `15-21` and `15-22` each independently re-verified
it again, at both layers, during gap closure:

- `15-21` re-ran `tests/test_demo0_source_classifier.py::test_activation_precedence_matches_the_recorded_d15_19_ruling`
  after adding `published_activation_record`'s three new pure-layer refusals, confirming the new
  refusals change nothing about D15-19's own row-7-only placement.
- `15-22` added `tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19`,
  proving the new reader-backed resolver's own three CANDIDATE legs (draft-named, untracked,
  tracked-but-modified) stay CANDIDATE even with a valid, committed activation record bound to
  them.

D15-19 is unchanged by any plan in this wave; no D15 decision required re-ruling.

## Full-suite budget

`15-REVIEW-DISPOSITIONS.md`'s own "Gap-closure full-suite run" section records this phase's only
second full-suite run (round one, spent in plan `15-17`), authorised by the developer's genuine
2026-09-10 ruling and reconciled at `2 failed, 1509 passed`, both the D2 accepted residual. That
authorisation covered exactly that one run and no other. Plan `15-27` puts a new full-suite budget
item to the developer for round two's own surface; no result is claimed here, and this record
claims no full-suite evidence of its own.

## Re-review path

Any further review of the round-two gap-closure surface (plans `15-18`..`15-27`) goes to a new,
standalone document with its own distinct ID prefix -- never to a re-review of `15-REVIEW.md` or
`15-REVIEW-GAPCLOSURE.md`, and never by editing either. `test_the_original_review_is_byte_unchanged_since_its_commit`
and `test_the_gap_closure_review_is_byte_unchanged_since_its_commit` both enforce this going
forward.

---
*Phase: 15-authority-resolution-discovery*
*Written: 2026-09-10*
