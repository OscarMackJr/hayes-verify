# Phase 15 — Review Dispositions

**Written:** 2026-09-10, plan `15-17` Task 1. A standalone, citable disclosure record over
`.planning/phases/15-authority-resolution-discovery/15-REVIEW.md`. It does not append to, edit, or
overwrite that document — its 28 finding IDs (`CR-01`..`CR-06`, `WR-01`..`WR-15`, `IN-01`..`IN-07`)
are what this record cites, and `15-REVIEW.md` remains byte-unchanged since its commit `3df5b59574`
(`tests/test_demo0_review_dispositions.py::test_the_original_review_is_byte_unchanged_since_its_commit`,
confirmed by `git hash-object` against the committed blob, both read-only `--no-optional-locks` git
calls). Following `.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md`'s precedent,
with this plan's own five-column table shape (`| ID | Severity | Disposition | Enforcing check or
reason | Closing plan |`), because `15-REVIEW.md` — unlike Phase 13's register — assigns each
finding a stand-alone `### CR-NN:` / `### WR-NN:` / `### IN-NN:` heading rather than a per-plan
threat-register row, so severity is carried on the disposition row instead of being read back off a
threat table.

**Any further code review of this phase's gap-closure surface (plans `15-10`..`15-17`) is directed
to `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE.md` with a distinct
`GC-` ID prefix**, never to a re-review of `15-REVIEW.md` itself. `15-REVIEW.md` is cited by ID
throughout this record and must never be overwritten;
`test_the_original_review_is_byte_unchanged_since_its_commit` enforces that going forward.

## The fact a reader must not have to discover

Phase 15's own thesis — that authority resolution over the EMS control catalog and the wider
population gate produces claims that are actually enforced, not merely asserted — was itself
undermined by six CRITICAL findings in the phase's own code review, run against the phase's
committed surface before any gap-closure plan existed:

- **The mutation harness could not observe the gate it existed to prove (CR-04).** With
  `evaluate_population`'s refusal loop fully disabled, 7 of 9 declared mutants still reported
  "killed" — because most killer tests asserted on a derived field or the mutated input itself,
  never on the gate's own `BLOCKING_REASON`. The population-gate module's own docstring claimed
  this harness proved every refusal arm fires. It did not.
- **The population gate could report READY with a missing or malformed ID (CR-02, CR-03).** A
  substituted, non-canonical, or truncated control ID — or a catalog entry with no usable
  `control_id` at all — passed silently while the unique-ID count stayed at the expected 80.
- **The "read-only" reader wrote to the repository it read (CR-01).** Every `git status` call
  against `../ems` refreshed and rewrote `.git/index`, a measured effect (index mtime moved across
  one call), in a worktree this project's own `CLAUDE.md` marks protected. **CR-01's write
  capability never fired against the real `../ems` sibling worktree during this phase's own
  gap-closure work** — the orchestrator's own stat of `../ems/.git/index` (94516 bytes, mtime
  `2026-08-17 11:25:14.26 -0400`) was unchanged from before plan `15-10`'s fix to after plan
  `15-16`'s live record regeneration, the first real (non-scratch-fixture) exercise of the fixed
  reader against that repository.
- **Blob-is-authority could fail open to a working-tree read (CR-05).** When the EMS commit did
  not resolve, the population gate silently fell back to reading the working tree — labelled
  `CANDIDATE` internally, but the record never carried that label forward, so the fallback was
  invisible to any consumer.
- **A self-attested activation record could activate any path (CR-06).** The `ACTIVATED` predicate
  checked only that a record claimed `PUBLISHED`, never that it named the path being classified —
  a record for one path could activate an unrelated, absent, gitignored, or draft-named file.

Stated plainly, not softened: this is the same defect shape `CLAUDE.md`'s "Threat models: a
mitigation must name what enforces it" section exists to close, occurring inside the very module
(the mutation harness) built to prove the population gate's refusal arms actually fire.

## The 28 findings, dispositioned

Three disposition values, as `13-REVIEW-DISPOSITIONS.md` uses them: `closed` (names a check that
now enforces it, confirmed present in the tree by `grep`/AST resolution before the row was written),
`corrected` (prose-only; the defect was a false claim, not a missing control, so nothing new needed
creating), and `accept` (states the reason the residual risk is taken). Every `closed` row below was
confirmed, before being written, to resolve via
`tests/test_demo0_review_dispositions.py::_defines_test` — an `ast.parse` module-level
`FunctionDef` lookup, not a substring match.

| ID | Severity | Disposition | Enforcing check or reason | Closing plan |
|---|---|---|---|---|
| CR-01 | CRITICAL | closed | tests/test_demo0_git_reader.py::test_no_reader_call_writes_the_index_of_the_repository_it_reads and tests/test_demo0_git_reader.py::test_every_invocation_disables_optional_locks_before_the_verb, via `--no-optional-locks` preceding every verb and `GIT_OPTIONAL_LOCKS=0` forced in `_git_env` | 15-10 |
| CR-02 | CRITICAL | closed | tests/test_demo0_population_gate.py::test_a_substituted_id_is_refused_even_at_eighty_unique and tests/test_demo0_population_gate_mutation_kills.py::test_a_substituted_id_is_refused_as_an_id_set_mismatch (PM-10, gate-observing), via the new `POPULATION_ID_SET_MISMATCH` arm | 15-12, 15-13 |
| CR-03 | CRITICAL | closed | tests/test_demo0_population_gate.py::test_an_entry_without_a_usable_control_id_is_refused_as_malformed and tests/test_demo0_population_gate_mutation_kills.py::test_an_entry_without_a_usable_control_id_is_refused_as_malformed (PM-11), via `invalid_entry_indices` folded into `POPULATION_CATALOG_MALFORMED` | 15-12, 15-13 |
| CR-04 | CRITICAL | closed | tests/test_demo0_population_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control (rewritten to be gate-observing) and tests/test_demo0_population_gate_mutation_kills.py::test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse (a permanent regression probe: the neutralised-gate meta-test), via every killer now asserting on the gate's own `BLOCKING_REASON` | 15-13 |
| CR-05 | CRITICAL | closed | tests/test_demo0_authority_record.py::test_an_unresolved_ems_commit_blocks_the_population_gate and tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority, via `evaluate_authoritative_population` (`BLOCKED` unless the EMS commit resolved AND `read_mode == READ_MODE_BLOB`) | 15-16 |
| CR-06 | CRITICAL | closed | tests/test_demo0_source_classifier.py::test_an_activation_record_for_another_path_never_activates_this_one, tests/test_demo0_source_classifier.py::test_a_self_attested_activation_record_is_not_published_authority, tests/test_demo0_source_classifier.py::test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record, and tests/test_demo0_source_classifier.py::test_activation_precedence_matches_the_recorded_d15_19_ruling, via path-bound, git-derived `published_activation_record` per D15-19 -- RED corrected (**see § Orchestrator leads, OF-9**): three of these four were first captured only as `TypeError` (API-shape) REDs; behavioural REDs were added afterward (`aa7df35db3`), disclosed in `15-11-SUMMARY.md`'s dated amendment; the production fix itself is unchanged by that correction | 15-11 |
| WR-01 | WARNING | closed | tests/test_demo0_source_classifier.py::test_an_unmeasured_git_fact_is_a_read_failure_not_published, via `classify_from_git_state` treating any absent/`None`/non-`bool` fact as a read failure | 15-11 |
| WR-02 | WARNING | closed | tests/test_demo0_source_classifier.py::test_the_admission_gate_refuses_an_unnamed_or_non_string_source, via `AUTHORITY_REFUSED_UNNAMED_SOURCE` and the type check ahead of the `frozenset` membership check | 15-11 |
| WR-03 | WARNING | closed | tests/test_demo0_population_gate.py::test_an_unreadable_scope_count_is_a_corroborator_disagreement and tests/test_demo0_population_gate_mutation_kills.py::test_a_corroborator_without_a_readable_scope_count_is_refused_by_its_own_arm (PM-09c/d), via arm 9's `declared_count_unreadable` leg | 15-12, 15-13 |
| WR-04 | WARNING | closed | six of the schema's eleven negative controls in tests/test_demo0_authority_record_schema.py -- test_a_ready_record_with_a_blocking_reason_is_rejected, test_an_admitted_candidate_or_unresolved_row_is_rejected, test_a_non_null_provider_error_is_rejected, test_an_empty_or_short_source_ledger_is_rejected, test_a_non_canonical_validated_control_id_is_rejected, test_two_component_rows_with_the_same_spec_item_are_rejected -- plus tests/test_demo0_authority_record.py::test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes, via the schema's READY/BLOCKED and ledger-admission `allOf`/`if`/`then` invariants | 15-15, 15-16 |
| WR-05 | WARNING | closed | tests/test_demo0_git_reader.py::test_a_failed_resolution_emits_none_not_a_measured_default and tests/test_demo0_git_reader.py::test_every_sub_resolver_error_is_recorded, plus tests/test_demo0_authority_record_schema.py::test_a_non_null_provider_error_is_rejected, via `None`-not-measured-default semantics and the schema's `provider_error` `const: null` backstop | 15-10, 15-15 |
| WR-06 | WARNING | closed | tests/test_demo0_git_reader.py::test_the_dirty_count_ignores_repository_untracked_file_configuration and tests/test_demo0_authority_record.py::test_the_dirty_count_unit_is_named, via `--untracked-files=normal`/`--ignore-submodules=none` pinning and the record's own `dirty_path_count_unit` field | 15-10, 15-16 |
| WR-07 | WARNING | closed | tests/test_demo0_git_reader.py::test_a_glob_or_magic_pathspec_never_reads_as_tracked and tests/test_demo0_git_reader.py::test_a_directory_path_is_refused_before_any_git_call, plus tests/test_demo0_authority_record.py::test_every_component_carries_structured_path_classifications, via `GIT_LITERAL_PATHSPECS=1`, the directory refusal in `path_git_state`, and per-file `discovered_path_classifications` | 15-10, 15-16 |
| WR-08 | WARNING | closed | tests/test_demo0_git_reader.py::test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path, via the repository-root confirmation and non-relative-path refusal now applied inside `path_git_state` itself | 15-10 |
| WR-09 | WARNING | closed | tests/test_demo0_component_discovery.py::test_an_unreadable_symbol_file_is_unresolved_not_absent, ::test_a_non_utf8_file_is_unresolved_not_a_crash, ::test_an_unreadable_folded_sibling_is_unresolved_not_absent, ::test_an_empty_search_space_is_unresolved_even_without_assertions, via propagated read failures and the explicit `SEARCH_SPACE_EMPTY` sentinel | 15-14 |
| WR-10 | WARNING | closed | tests/test_demo0_source_classifier.py::test_the_draft_matcher_catches_hyphenated_draft_forms, via the widened `_DRAFT_NAME_RE` | 15-11 |
| WR-11 | WARNING | closed | tests/test_demo0_population_gate_mutation_kills.py::test_an_identity_mutant_fails_no_killer, an identity-mutant non-vacuity leg proven itself non-vacuous (an always-failing killer makes the leg's own body fail) | 15-13 |
| WR-12 | WARNING | closed | tests/test_demo0_phase_governance.py::test_the_detector_flags_option_flags_the_py_launcher_and_foreign_interpreters and tests/test_demo0_phase_governance.py::test_the_detector_binds_only_the_repository_relative_venv, via the widened `_INTERPRETER_TOKEN`/`_ARGUMENT_SHAPE` and the narrowed `_BOUND_PREFIX` | 15-14 |
| WR-13 | WARNING | closed | tests/test_demo0_git_reader.py::test_every_path_argument_is_fenced_behind_a_bare_double_dash (strengthened to reach `read_blob_bytes_at`'s two `cat-file` argvs, not only `path_git_state`'s) | 15-10 |
| WR-14 | WARNING | closed | tests/test_demo0_git_reader.py::test_git_runs_under_the_c_locale_regardless_of_ambient_locale (locale half) and tests/test_demo0_authority_record_schema.py::test_a_null_latest_tag_validates_and_an_empty_one_is_rejected (schema half), via `LC_ALL=C` and the nullable `latest_tag` with `minLength: 1` on the string branch | 15-10, 15-15 |
| WR-15 | WARNING | closed | tests/test_demo0_authority_record.py::test_a_population_load_failure_is_recorded_under_its_own_load_error, via the short-circuit to the named `load_error` instead of the generic `POPULATION_CATALOG_MALFORMED` | 15-16 |
| IN-01 | INFO | closed | tests/test_demo0_authority_record.py::test_the_writer_refuses_a_schema_invalid_record and tests/test_demo0_authority_record.py::test_the_record_is_reproducible_from_its_named_entry_point, via validation inside `write_authority_record` before the output path is ever opened and the new `main()` entry point -- neutralised-control RED added at gap closure (**see § Orchestrator leads, OF-11**): this plan's own neutralised-control probe (`15-GAP-RED-OBSERVATIONS.md` § Plan 15-17) confirms the writer's refusal fires on behaviour, not merely on an API shape | 15-16, 15-17 |
| IN-02 | INFO | closed | tests/test_demo0_population_gate.py::test_a_blob_read_and_a_working_tree_read_are_both_available_and_the_blob_is_the_authority, via the single `READ_MODE_BLOB`/`READ_MODE_WORKING_TREE` vocabulary declared once and used by the loader, the ledger, and the schema | 15-16 |
| IN-03 | INFO | closed | tests/test_demo0_git_reader.py::test_the_scratch_filter_matches_only_a_leading_pytest_segment, via `is_scratch_porcelain_entry` matching only a leading `.pytest*` path segment | 15-10 |
| IN-04 | INFO | closed | tests/test_demo0_authority_record.py::test_every_component_carries_structured_path_classifications, via the structured `discovered_path_classifications` field replacing free-text-only tracking notes | 15-16 |
| IN-05 | INFO | closed | tests/test_demo0_git_reader.py::test_a_timeout_or_missing_git_becomes_a_named_provider_error, via `_run_git` catching `TimeoutExpired`/`OSError` into a named `provider_error` | 15-10 |
| IN-06 | INFO | closed | tests/test_demo0_authority_record.py::test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes, via `_placeholder_offences`'s notes exemption restricted to exact-empty values whose own `DECLARED_COMPONENTS` declaration is also exact-empty | 15-15 |
| IN-07 | INFO | closed | tests/test_demo0_population_gate.py::test_the_real_catalog_passes_the_population_gate, via loading at the resolved EMS HEAD commit's blob rather than a working-tree read; the mutation harness's `_REAL_SOURCES` and every killer's own `load_population_sources` call were extended to `commit=_EMS_COMMIT` alongside it | 15-12, 15-13 |

**28 findings, all `closed`: 6 CRITICAL (CR-01..CR-06), 15 WARNING (WR-01..WR-15), 7 INFO
(IN-01..IN-07).** No `corrected`-only or `accept` disposition was needed — every finding this
phase's own review raised now has a named, tree-resolvable enforcing check. Counted
programmatically against the table above by
`tests/test_demo0_review_dispositions.py::test_every_review_finding_is_dispositioned_exactly_once`
and `::test_every_closed_disposition_names_a_test_that_exists`.

## Orchestrator leads (OF-1..OF-11): disposition

`15-REVIEW.md`'s own "Orchestrator leads (OF-1..OF-8): disposition" table already carries the
review's per-lead verdict against the code surface as it stood at review time; this section states
each lead's *closure* outcome as of this plan, plus the three process-level leads (OF-9, OF-10,
OF-11) the orchestrator raised after the review, during gap-closure re-checks.

- **OF-1.** Confirmed by the review (the mutation harness's non-vacuity test's own docstring
  credited a guard its body did not contain). Folded into WR-11's closure — `15-13`'s
  `test_an_identity_mutant_fails_no_killer`.
- **OF-2.** Confirmed consistent by the review, with one fail-open caveat (an unreadable
  `scope_count` silently disabled the declared-count comparison). The caveat is WR-03, closed above.
- **OF-3.** Confirmed for the code surface: components 4, 5, and 15 read `status: found` with their
  untracked/candidate state only in free-text `notes`. The code half is closed by IN-04 above
  (structured `discovered_path_classifications`). **PROJECT.md's own wording (the "Existing engine"
  paragraph naming `evaluator_registry.py` and the evaluator-family package as baseline, and
  assumption 1's `wave2d_evaluator_registry_v1_8.json` citation) is out of scope for code and is
  carried forward to the orchestrator's phase-end `PROJECT.md` update**, per this plan's own
  instruction — no plan in this wave edits `PROJECT.md`.
- **OF-4.** Fix confirmed for code by the review; the detector's own gaps (missed unbound forms,
  the sibling-worktree false-accept) are WR-12, closed above by `15-14`. The reach gap (summaries
  not independently proven scanned) is closed by `15-14`'s strengthened
  `test_every_phase_fifteen_plan_is_reached_by_the_scanner`.
- **OF-5.** Disclosure confirmed by the review (no full-suite re-measurement at review time). This
  plan's own Task 2/3 independently re-measures the full-suite arithmetic, if the developer
  authorises a new budget item — see the section Task 3 appends below the "Full-suite
  re-verification" heading above.
- **OF-6.** Confirmed by the review, with a slight widening (the exemption also covers
  whitespace-only notes, across all 17 rows). Closed as IN-06 above by `15-15`.
- **OF-7.** Refuted as a defect against production code by the review (the wrapped citation text is
  plain prose, not a marker, and does not parse as one). The genuine gap OF-7 also names — the
  enforced-claim gate never sweeps module docstrings — is **not one of the 28 findings** and is
  recorded here as a disclosed, carried-forward non-coverage. Its one known instance (the
  population-gate module docstring's CR-04-shaped "eight refusal arms ... proven" overclaim) **was
  corrected in plan `15-13`** (the docstring now names the specific meta-test that proves the
  harness cannot pass with a disabled gate, rather than asserting proof the mutation harness did not
  provide).
- **OF-8.** Partially confirmed by the review (no line over 100 columns at HEAD, review-time). Every
  gap-closure plan in this wave re-ran `tests/test_lint_line_length_regression.py` after its own
  changes (`15-10` through `15-16`, all green); this plan's own post-SUMMARY-commit gate re-runs it
  again. If Task 2 authorises a full-suite run, Task 3's reconciliation re-confirms it suite-wide.
- **OF-9 (process gap, not one of the 28 findings).** Plan `15-11`'s first three CR-06 regression
  tests were captured only as `TypeError` (API-shape) REDs — proving the new `source_path` keyword
  did not exist yet, not that the path-binding/precedence/D15-19-placement control actually governs
  the classification. The plan sanctioned a `TypeError` RED only for
  `test_a_self_attested_activation_record_is_not_published_authority`. Remediation landed in
  `aa7df35db3`: a throwaway monkeypatch harness (never committed) neutralised exactly one control
  per test, and all three then failed on a genuine classification assertion, never a `TypeError` —
  full transcript in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-11. The production fix
  (`ee3e83d343`) is unaffected — `git diff --quiet` on both the module and its test file held before
  and after the correction. CR-06's row above is marked "RED corrected" for this reason; the
  disposition remains `closed`, because the *behaviour* the four cited tests assert is, as of this
  correction, genuinely observed to fail without the fix.
- **OF-10 (process note, no damage).** Plan `15-15` edited the schema before capturing RED (a
  sequencing violation of the plan's own Step A → B → C order), caught itself, and restored the
  file to its exact last-committed byte state before capturing RED — confirmed via `git diff
  --quiet`. The restoration method was not stated in `15-15-SUMMARY.md`. No protected worktree path
  was involved (the file is `15-15`'s own in-plan schema edit, not one of the seven Wave 2D paths),
  and the append-only RED-observations file's pre-`15-15` content was confirmed a byte-exact prefix
  of the current file. Recorded here as a standing process observation for future gap-closure
  executors; no row in the table above depends on this having gone any particular way, and no
  further action is taken.
- **OF-11 (this plan's own remediation).** Plan `15-16`'s IN-01 REDs
  (`test_the_writer_refuses_a_schema_invalid_record`, `test_the_record_is_reproducible_from_its_
  named_entry_point`) were captured only as `AttributeError` (API-shape) REDs, with no
  neutralised-control backing — so the writer's refusal of an invalid record had never been
  observed failing on behaviour. This plan added exactly that: a throwaway harness (never
  committed) that runs a real invalid record through both the genuine `write_authority_record` (it
  refuses, nothing is written) and a locally re-implemented, validation-stripped version (it writes
  the same invalid record to disk) — full transcript in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-17,
  "IN-01 neutralised-control probe." IN-01's row above cites this probe by reference and remains
  `closed`.

## D15-19

Implemented by plan `15-11` (CR-06's closure above). Referenced here by ID only — its full text is
recorded in `15-CONTEXT.md` § "Rulings taken at gap closure — 2026-09-10," not restated in this
document.

## Full-suite re-verification

Task 2 put one new full-suite budget item to the developer. The section immediately below records
the ruling and, since it authorised the run, the run itself.

## Gap-closure full-suite run

**Task 2's ruling.** The developer authorised the run in a genuine user turn in the orchestrator's
own session on 2026-09-10, verbatim: "authorize the second full-suite run when 15-17 asks."
Provenance: `15-17-budget-authorisation-provenance.md` in the session scratchpad; also recorded in
`.planning/STATE.md`'s Decisions list (commit `7b8d7045c2`). This is a relayed genuine
authorisation, recorded here by reference and never authored or inferred by this executor — per
`CLAUDE.md` § "Human checkpoints," the ruling was given by the developer, not by any agent, and is
recorded exactly as given, covering exactly one run.

**The command** (venv interpreter, never bare `python`, T-1-28), backgrounded per the dispatch
notes (measured runtime range in this tree: 8.5-30 minutes; the Bash tool's foreground cap is 10
minutes):

```
./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp
```

**Pre-launch process check (T-15-246).** `tasklist 2>/dev/null | grep -ic python`, run once before
collect-only and again immediately before the backgrounded launch — both printed `0`:

- Before collect-only: `0`
- Immediately before launch: `0`

**Collect-only total (whole suite, run before the full run):** `1511 tests collected in 0.77s`.

**The verbatim final summary line:**

```
2 failed, 1509 passed in 229.55s (0:03:49)
```

**The failed node IDs, verbatim:**

```
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

**Reconciliation.** The failed set is exactly `{RED-2, RED-3}` -- the D2 accepted residual named in
this plan's own `<interfaces>` block, never re-opened by this run. Two independent arithmetic
paths agree:

- Whole-suite: `passed == collected - 2` → `1511 - 2 == 1509`. Holds.
- Scoped: `passed == 1362 + N`, where `N` is a separate, targeted
  `--collect-only` count of `tests/test_demo0_*.py` alone (run after the full-suite process had
  fully exited, `tasklist` confirmed `0` immediately before it), giving `147 tests collected in
  0.48s`. `1362 + 147 == 1509`. Holds.

No failure other than RED-2/RED-3 appeared. `tests/test_lint_line_length_regression.py`'s own
result is folded into the `1509 passed` total (it is not one of the two failed node IDs above), so
OF-8's own lint-drift concern is suite-wide re-confirmed clean by this run, not only by the
per-plan targeted runs already recorded in plans `15-10`..`15-16`.

**Post-run environment checks, all confirmed unchanged from before the run:**

- `tasklist 2>/dev/null | grep -ic python` immediately after the run exited: `0`.
- Protected-worktree baseline: `7` modified tracked / `255` untracked, both before and after.
- Wave 2D fingerprint (the seven named paths, `git diff | git hash-object --stdin`):
  `e3f9c8934335cc865d929552b411ff96fc5b343e`, equal to plan start and to every prior gap-closure
  plan in this wave.
- `../ems/.git/index`: `94516` bytes, sha256 prefix `49f71b301fef23b9`, `mtime_ns
  1786980314260298200` (`2026-08-17 11:25:14.26 -0400`) -- unchanged from the orchestrator's own
  baseline. This run never touched `../ems` directly; the suite's own `../ems`-reading tests
  (`tests/test_demo0_git_reader.py`, `tests/test_demo0_source_classifier.py`,
  `tests/test_demo0_population_gate.py`) are all read-only per CR-01's own fix (plan `15-10`), and
  this measurement is the evidence, not an assumption.

**Standing evidence updated.** Phase 15's full-suite evidence is now this run --
`2 failed, 1509 passed in 229.55s`, both failures the D2 accepted residual -- superseding
`3bf8c96426`'s `3 failed, 1446 passed` (whose one phase-caused failure was fixed in `22ce68cf26`
and re-verified only by targeted runs until now). This is the phase's only second full-suite run,
and no third is authorised by this record.

---

## Amendment: rows the gap-closure re-review found closed only for the measured shape

**2026-09-10, plan `15-26` Task 2.** `15-REVIEW-GAPCLOSURE.md` (`9b378754d6`), the gap-closure
re-review of plans `15-10`..`15-17`'s own surface, found ten of the rows above -- CR-03, CR-05,
CR-06, WR-01, WR-04, WR-09, WR-10, WR-12, IN-05 and IN-07 -- closed only for the exact shape
`15-REVIEW.md` measured, with a sibling shape of the same defect class left open. The ten rows
above are left byte-unchanged, exactly as written at the time: they remain the record of what was
believed closed at that point, and `test_the_round_one_disposition_record_only_grows` enforces
that no byte above this heading is ever rewritten. This section, and the standalone
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` record, are where a reader learns the current state of each
one. Stated plainly, not softened: the "28 findings, all `closed`" paragraph above is superseded
in that one respect -- ten of those twenty-eight rows closed a measured shape, not the whole class
of defect their own finding named.

| GC ID | Superseded row | Shape that stayed open | Closing check | Closing plan |
|---|---|---|---|---|
| GC-WR-01 | CR-05 | The population gate itself still trusted a caller-supplied `read_mode` label and never bound `commit` to the sources it read, so a public caller could still relabel a working-tree read as blob-authoritative | tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority, ::test_a_malformed_or_absent_commit_is_refused_before_any_read, ::test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised, ::test_the_authority_gate_accepts_no_population_content_from_its_caller | 15-18 |
| GC-WR-02 | CR-06 | `published_activation_record` bound the activated path to the classified source but not to the record's own content or its own measured git state, so a self-naming, absent, or escaping record path could still reach `ACTIVATED` | tests/test_demo0_source_classifier.py::test_an_activation_record_naming_itself_never_activates, ::test_an_activation_record_path_outside_the_repository_never_activates, ::test_an_activation_record_git_state_measured_for_another_path_never_activates, tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_activates_only_a_committed_record_bound_to_the_source, ::test_only_the_reader_backed_resolver_supplies_activation_facts | 15-21, 15-22 |
| GC-WR-03 | WR-09 | Two read-failure paths still collapsed to a component `absent`: a folded-into sibling's own unresolved/ambiguous status, and `pathlib.rglob` silently skipping an unreadable subdirectory | tests/test_demo0_component_discovery.py::test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved, ::test_an_unreadable_directory_makes_the_search_unresolved_not_absent | 15-23 |
| GC-WR-04 | WR-04 | The schema still validated eight contradictory shapes its own description said it rejected -- a non-canonical validated ID, a corroborator count other than 80 on a READY record, and a classification/reason mismatch on either the source ledger or the discovered-path classifications | tests/test_demo0_authority_record_schema.py::test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected, ::test_a_non_canonical_validated_control_id_is_rejected, ::test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected, ::test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected, ::test_a_component_path_classification_whose_reason_contradicts_it_is_rejected, tests/test_demo0_authority_record.py::test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits, ::test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count | 15-24 |
| GC-WR-05 | CR-03 | The corroborator's own unusable, duplicate, and extra entries were still silently dropped or collapsed by `frozenset`, so a malformed corroborator could still pass READY where a malformed catalog could not -- plan `15-18`'s SUMMARY discloses that its own added sixth disagreement shape (entry count vs. `scope_count`) is proven only by the unit test, not a dedicated mutant leg | tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused, tests/test_demo0_population_gate_mutation_kills.py::test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm | 15-19 |
| GC-WR-06 | WR-10 | The draft matcher still missed numbered, plural, and version-lettered `_draft` forms (`_draft2`, `_drafts`, `_draftv2`) -- plan `15-21`'s SUMMARY discloses its own neutralised-control REDs were proven non-mutating by byte-exact sha256/size comparison rather than `git diff --quiet`, since the tracked files already carried this plan's own uncommitted edits at harness time | tests/test_demo0_source_classifier.py::test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms | 15-21 |
| GC-WR-07 | WR-01 | `classify_source` itself, called directly rather than through `classify_from_git_state`, still coerced an unmeasured (`None`/non-`bool`) fact by truthiness -- the same checksum-proof disclosure named under GC-WR-06 above applies to this row's own neutralised-control REDs too | tests/test_demo0_source_classifier.py::test_an_unmeasured_git_fact_is_a_read_failure_not_published | 15-21 |
| GC-WR-08 | WR-12 | The interpreter-binding detector still missed case variants, the windowless interpreter suffix, a bare test-runner or its `uv` wrapper opening a command, and a `cd`-invalidated relative venv prefix, and its scan surface skipped twelve of the phase's own documents -- see the dedicated section below this table for the two developer rulings this closure rests on | tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes, ::test_every_phase_fifteen_document_is_reached_by_the_scanner, ::test_the_pinned_historical_runner_lines_are_exact_and_still_offending | 15-25 |
| GC-IN-01 | IN-05 | A NUL byte in a path still escaped `_run_git` as a raw `ValueError` rather than a named refusal, breaking the reader's own never-raises contract | tests/test_demo0_git_reader.py::test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception, ::test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error | 15-20 |
| GC-IN-03 | IN-07 | Four positive-path legs (two in the population-gate test file, two forming the mutation harness's own before/after baseline) still read the working tree instead of the resolved blob | tests/test_demo0_population_gate.py::test_the_derived_count_agrees_with_an_independent_corroborator_declaration, ::test_the_two_population_sources_agree_on_the_exact_id_set, tests/test_demo0_population_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module | 15-19 |

GC-WR-09, GC-IN-02, GC-IN-04, GC-IN-05 and GC-IN-06 have no superseded row above -- each names a
defect the gap-closure re-review found on its own, with no round-one finding to correct forward.
All fifteen `GC-` findings, including these five, are dispositioned only in
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`.

## GC-WR-08 disposition detail

`GC-WR-08` closes WR-12's residual: plan `15-25` widened both the interpreter-binding gate's own
detector (case-insensitive matching, the windowless interpreter suffix, a bare test-runner or its
`uv` wrapper as a command's first word, and a `cd`-invalidated relative venv prefix) and its scan
surface (every `15-*.md` phase document, except the two review documents that quote offenders by
design). Two pieces of phase history could not simply be swept clean by that widening, and neither
was edited to make the gate pass -- both were dispositioned in writing, per the developer's two
genuine rulings of 2026-09-10, recorded verbatim in `.planning/STATE.md` § Decisions and never
re-ruled or re-worded here:

- **Six historical SUMMARY lines: pinned by exact hash, not edited.** The widened detector found
  six genuine bare test-runner mentions across five already-committed `15-*-SUMMARY.md` documents
  (`15-01:115`, `15-02:175`, `15-03:165`, `15-06:248`, `15-06:257`, `15-11:229`) -- historical
  records of verification runs those plans already completed, in files this project's own
  append-only discipline forbids editing after the fact. Per the developer's verbatim ruling
  ("Pin them, don't edit (Recommended)"), those six lines stay byte-unchanged; the gate instead
  carries them as an exact `(document, line, sha256)` triple, proven exact and still-offending by
  `test_the_pinned_historical_runner_lines_are_exact_and_still_offending`, non-vacuous against two
  neutralised controls recorded in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-25. The rule stays at
  full strength for every other line in every other document, including every other line in those
  same five files.
- **`15-RESEARCH.md`'s ten bare-runner validation commands: corrected in place.** Per a separate
  developer ruling ("Correct in place (Recommended)"), plan `15-25` rewrote those ten command
  cells/spans to the repository-bound `./.venv/Scripts/python.exe` module-flag form and appended a
  dated correction note beneath the table; the table's substance is otherwise unchanged, and no
  other line in `15-RESEARCH.md` was touched.

Both are genuine developer rulings, relayed and cited here exactly as `.planning/STATE.md` records
them -- never authored, inferred, or re-worded by any executor.

---

## Correction: gap-closure round 3 (15-REVIEW-GAPCLOSURE-2.md)

**2026-09-11, plan `15-32` Task 2.** `15-REVIEW-GAPCLOSURE-2.md` (`6c03d2b095`), the round-2
re-review of gap-closure plans `15-18`..`15-27`'s own surface, measured that six prose claims in
the amendment above -- never the twenty-eight rows above the amendment, which stay byte-unchanged,
exactly as written, enforced by
`tests/test_demo0_review_dispositions.py::test_the_round_one_disposition_record_only_grows_past_its_amendment` --
did not hold. This section corrects them forward, without rewriting a byte above it. Full
disposition of all 11 round-2 findings lives in the standalone
`15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`; this section carries only the corrections that land on
this record's own amendment.

| Correction | Corrects | What the record said | What is true | Enforcing check or source |
|---|---|---|---|---|
| C3-01 | Amendment, GC-WR-05 row, plan citation | Credits the sixth disagreement shape's own disclosure to plan 15-18's SUMMARY | The disclosure is at 15-19-SUMMARY.md line 36, not 15-18. That disclosure's own claim, that the shape is covered by the unit test's own assertions, is itself false per GC2-IN-01: the shape can never fire alone, so nothing isolates it, not even the unit test | 15-19-SUMMARY.md line 36; tests/test_demo0_review_dispositions.py::test_the_round_two_rereview_is_byte_unchanged_since_its_commit reads 15-REVIEW-GAPCLOSURE-2.md's own GC2-IN-01 finding unchanged |
| C3-02 | Amendment, GC-WR-05 row, closing-check citations | Cites test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused and test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm as closing the row | Both cited tests stayed green with unusable-entry detection (shape d) neutralised in-process; only the uncited mutation-kill sweep test failed. 15-29 rewrote the unit test to assert each shape's exact BLOCKING_REASON text and added a new isolation test observing shapes (d) and (e) each alone, where shape (f) is silent | tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused, ::test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees, tests/test_demo0_population_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control |
| C3-03 | Amendment, GC-WR-06 and GC-WR-07 rows, checksum-proof clause | States the byte-exact checksum-proof disclosure named under GC-WR-06 applies to both rows' own neutralised-control REDs | The checksum disclosure covers only 15-21 Task 2's own GC-WR-02 neutralised controls. The GC-WR-06 and GC-WR-07 REDs were pre-fix behavioural pytest failures, captured by running the unfixed code directly, never a neutralised-control harness | 15-21-SUMMARY.md lines 240-256; 15-GAP-RED-OBSERVATIONS.md lines 2891-2935 |
| C3-04 | Amendment, GC-WR-02 row, shape scope | Closes CR-06's residual without qualifying which spelling | Closed only the exact self-naming spelling, activation_record_path equal to source_path by raw string comparison. A canonicalised, leading-dot-slash, doubled-separator, interior-dot, backslash, trailing-separator, trailing-dot-or-space, or case-differing spelling still reached ACTIVATED through the reader-backed resolver. Closed in turn by 15-28 | tests/test_demo0_source_classifier.py::test_an_activation_record_naming_itself_never_activates, tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path |
| C3-05 | Amendment, GC-WR-03 row, rglob scope | States GC-WR-03 replaced pathlib.rglob's own unreadable-subdirectory swallow | One rglob remained, in demo0_authority_record.py's own _discovered_path_classifications, silently dropping an unresolved subdirectory's own files from the record's structured classification field. Closed in turn by 15-30, which replaced it with the raising _walk_files | tests/test_demo0_authority_record.py::test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed, ::test_no_demo0_module_expands_a_directory_with_rglob |
| C3-06 | Amendment, GC-WR-08 row, detector scope | Names the widened interpreter-binding detector as closing WR-12's own residual | Still missed ten measured forms: runner-name case variants, the legacy dotted alias, the uv/poetry/pdm/hatch/pipx tool-runner wrappers, five command-start shapes (list item, subshell, substitution, double-bar chain, call operator), and five of six directory-change spellings beyond cd. The soft-wrap guard also exempted a line after any trailing -m, not only one following a bound interpreter. Closed in turn by 15-31 | tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes, ::test_the_soft_wrap_guard_honours_only_a_bound_module_flag, ::test_the_detector_still_ignores_prose_and_the_bound_runner |

None of these six corrections rewrites a byte above this heading. The round-one table's own 28
rows and the amendment's own 10-row table both stay exactly as written, protected by
`tests/test_demo0_review_dispositions.py::test_the_round_one_disposition_record_only_grows` (the
`3be830fedf` anchor) and `::test_the_round_one_disposition_record_only_grows_past_its_amendment`
(the stricter `2c853d1c8f` anchor, added by this same plan). A reader who wants the current state
of GC-WR-02, GC-WR-03, GC-WR-05, GC-WR-06, GC-WR-07 or GC-WR-08 reads this section, not the
amendment table above it.
