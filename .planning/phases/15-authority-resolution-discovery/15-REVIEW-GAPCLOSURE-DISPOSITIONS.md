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

## Round-2 full-suite run

**Task 1's ruling.** The developer authorised the run in a genuine turn, through the
orchestrator's own `AskUserQuestion` in this session, on 2026-09-10 -- presented after gap-closure
round 2 (plans `15-18`..`15-26`) was verified and ticked at `f5a45f2fa3`, with this plan's
what-built / how-to-verify text quoted verbatim in the orchestrator's message. The developer's
reply, verbatim: "authorise round-2 full-suite run" -- selecting the option text "Exactly one
backgrounded run (8.5-30 min), launched only after two zero-python-process checks. Acceptance:
failed set exactly RED-2 + RED-3; passed = collected - 2; passed = 1362 + N (N = measured demo0
collect count). Any other failure is recorded verbatim and reported as a gap, not fixed. No retry
is covered." This is not a relayed authorisation -- it is a genuine developer turn in this
session, recorded here by reference per `CLAUDE.md` § "Human checkpoints": the ruling was given by
the developer, not by any agent, and is recorded exactly as given, covering exactly one run, no
retry.

**The command** (venv interpreter, never bare `python`, T-1-28), backgrounded per the plan's own
notes (measured runtime range in this tree: 8.5-30 minutes; the Bash tool's foreground cap is 10
minutes):

```
./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp
```

**Pre-launch process check (T-15-246).** `tasklist 2>/dev/null | grep -ic python`, run once before
collect-only and again immediately before the backgrounded launch -- both printed `0`:

- Before collect-only: `0`
- Immediately before launch: `0`

**Collect-only total (whole suite, run before the full run):** `1554 tests collected in 1.36s`.

**The verbatim final summary line:**

```
2 failed, 1552 passed in 322.35s (0:05:22)
```

**The failed node IDs, verbatim:**

```
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

**Reconciliation.** The failed set is exactly `{RED-2, RED-3}` -- the D2 accepted residual named in
this plan's own `<interfaces>` block, never re-opened by this run. Two independent arithmetic paths
agree:

- Whole-suite: `passed == collected - 2` -> `1554 - 2 == 1552`. Holds.
- Scoped: `passed == 1362 + N`, where `N` is a separate, targeted `--collect-only` count of
  `tests/test_demo0_*.py` alone (run after the full-suite process had fully exited, `tasklist`
  confirmed `0` immediately before it), giving `190 tests collected in 0.47s`. `1362 + 190 ==
  1552`. Holds.

No failure other than RED-2/RED-3 appeared.

**Post-run environment checks, all confirmed unchanged from before the run:**

- `tasklist 2>/dev/null | grep -ic python` immediately after the run exited: `0`.
- Protected-worktree baseline: `7` modified tracked / `255` untracked, both before and after.
- Wave 2D fingerprint (the seven named paths, `git diff | git hash-object --stdin`):
  `e3f9c8934335cc865d929552b411ff96fc5b343e`, equal to plan start and to every prior gap-closure
  plan in this wave (round 1 and round 2 alike).
- `../ems/.git/index`: `94516` bytes, sha256 prefix `49f71b301fef23b9` -- unchanged from the
  orchestrator's own baseline and from round one's own run. This run never touched `../ems`
  directly; the suite's own `../ems`-reading tests are all read-only per CR-01's own fix (plan
  `15-10`), and this measurement is the evidence, not an assumption.

**Standing evidence updated.** Phase 15's full-suite evidence is now this run --
`2 failed, 1552 passed in 322.35s`, both failures the D2 accepted residual -- superseding plan
`15-17`'s `2 failed, 1509 passed in 229.55s` as the most recent full-suite confirmation. This run's
own budget covered exactly one run, spent by this section; no further run is authorised by this
record.

---
*Phase: 15-authority-resolution-discovery*
*Written: 2026-09-10*

---

## Correction: gap-closure round 3 (15-REVIEW-GAPCLOSURE-2.md)

**2026-09-11, plan `15-32` Task 2.** `15-REVIEW-GAPCLOSURE-2.md` (`6c03d2b095`), the round-2
re-review of this record's own 15 gap-closure findings, measured that eight prose claims above --
never the 15-row table's own cells, which stay byte-unchanged, exactly as written, enforced by
`tests/test_demo0_review_dispositions.py::test_the_gap_closure_disposition_record_only_grows` --
did not hold, or that a re-review-path constraint the record itself states also applies to its own
successor document. This section corrects them forward, without rewriting a byte above it. Full
disposition of all 11 round-2 findings lives in the standalone
`15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`; this section carries only the corrections that land on
this record's own 15-row table and its own "Re-review path" section.

| Correction | Corrects | What the record said | What is true | Enforcing check or source |
|---|---|---|---|---|
| C3-07 | GC-WR-01 row | "its new signature -- it performs its own blob read at a validated full-40-hex commit" | `_FULL_COMMIT_RE` validates the object name's own 40-hex shape only, never that the object it names is a commit rather than a tree or another object type, and never that it is HEAD or any other resolved EMS identity. Not reachable at HEAD, because build_authority_record passes evaluate_authoritative_population exactly the EMS identity's own rev-parse HEAD commit. Accepted in writing (GC2-IN-03), confirmed by the developer ruling of 2026-09-10 recorded in .planning/STATE.md section Decisions, entry "Round-3 planner choices confirmed" | 15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md, row GC2-IN-03 |
| C3-08 | GC-WR-02 row | "the reader-backed resolver and its AST call-site guard (plan 15-22)" closes GC-WR-02 in full | Closed only the exact self-naming spelling; a canonicalised or case-differing spelling still reached ACTIVATED through the reader-backed resolver (GC2-WR-01). Closed in turn by 15-28 | tests/test_demo0_source_classifier.py::test_an_activation_record_naming_itself_never_activates, tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path |
| C3-09 | GC-WR-03 row | "the raising os.walk-based _walk_files replacing every rglob call site" | One rglob remained, in demo0_authority_record.py's own _discovered_path_classifications, outside component discovery's own call sites 15-23 replaced. Closed in turn by 15-30, which replaced it with the raising _walk_files | tests/test_demo0_authority_record.py::test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed, ::test_no_demo0_module_expands_a_directory_with_rglob |
| C3-10 | GC-WR-05 row | Cites the two GC-WR-05 tests, and 15-19's own disclosure that the sixth shape is "covered by the unit test's own assertions", as closing the row with six independently-checked disagreement shapes | Both cited tests stayed green with unusable-entry detection (shape d) neutralised; only the uncited mutation-kill sweep test failed. 15-19's own disclosure is itself false: shape (f) can never fire alone (GC2-IN-01), so nothing covers it in isolation, not even the unit test. "Six independently-checked" is corrected to five independent shapes plus a proven-subsumed sixth detail line. 15-29 rewrote the unit test to assert each shape's exact BLOCKING_REASON text and added a new isolation and grid test | tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused, ::test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees, ::test_the_entry_count_shape_never_fires_alone, tests/test_demo0_population_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control |
| C3-11 | GC-WR-06 and GC-WR-07 rows | States the byte-exact-checksum neutralised-control disclosure named under GC-WR-02 above applies to each row's own REDs too | The checksum disclosure covers only 15-21 Task 2's own GC-WR-02 neutralised controls. The GC-WR-06 and GC-WR-07 REDs were pre-fix behavioural pytest failures, captured by running the unfixed code directly, never a neutralised-control harness | 15-21-SUMMARY.md lines 240-256; 15-GAP-RED-OBSERVATIONS.md lines 2891-2935 |
| C3-12 | GC-WR-08 row | "the widened detector (case-insensitive, windowless suffix, bare-runner-as-first-word, cd-invalidation)" closes WR-12 in full | Still missed ten measured forms: runner-name case variants, the legacy dotted alias, the uv/poetry/pdm/hatch/pipx tool-runner wrappers, five command-start shapes, and five of six directory-change spellings beyond cd. The soft-wrap guard also exempted a line after any trailing -m, not only one following a bound interpreter. Closed in turn by 15-31 | tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes, ::test_the_soft_wrap_guard_honours_only_a_bound_module_flag, ::test_the_detector_still_ignores_prose_and_the_bound_runner |
| C3-13 | GC-IN-04 row | "both docstrings now derive rather than hard-code the figure" | The mutation-kills module docstring still hard-coded "11 mutants and 17 targets" and called the figures derived without any test asserting either number, and separately hard-coded a stale "three distinct killers" where the registry carries four. 15-29 added a pinning test deriving both counts from _MUTANTS itself and corrected the killer count | tests/test_demo0_population_gate_mutation_kills.py::test_the_module_docstring_figures_match_the_registry |
| C3-14 | Re-review path section | Directs any further review of this record's own gap-closure surface to a new, standalone document with a distinct ID prefix, without stating that document is itself scanned by the widened interpreter-binding gate | That new document matches 15-*.md and is therefore scanned; the gate's own scan exemption is pinned to exactly the review documents named at the time, and must never be widened by name. A successor review stays green only by fencing every quoted offending command form and never spelling a real command with anything other than ./.venv/Scripts/python.exe. 15-REVIEW-GAPCLOSURE-2.md itself followed this constraint, and it is restated in 15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md's own re-review path section | tests/test_demo0_phase_governance.py::test_every_phase_fifteen_document_is_reached_by_the_scanner; 15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md, section "The re-review path (GC2-IN-06)" |

None of these eight corrections rewrites a byte above this heading. The 15-row table above stays
exactly as written, protected by
`tests/test_demo0_review_dispositions.py::test_the_gap_closure_disposition_record_only_grows` (the
`44c7a936be` anchor, added by this same plan). A reader who wants the current state of GC-WR-01,
GC-WR-02, GC-WR-03, GC-WR-05, GC-WR-06, GC-WR-07, GC-WR-08 or GC-IN-04, or of the re-review path's
own scanning constraint, reads this section, not the table above it.
