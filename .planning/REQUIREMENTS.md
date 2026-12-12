# Requirements: Hayes Verify — Post-Demo Cleanup

**Defined:** 2026-12-09
**Milestone:** v7.1 Post-Demo Cleanup
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v7.0 requirements are archived at `.planning/milestones/v7.0-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v7.1 start rulings Q1-Q8, `.planning/v7.1-MILESTONE-START-RULINGS.md` (9f10c402d5) | **Binding.** Post-demo cleanup (Q1) as v7.1 (Q2); every carried item in scope, the 14 audit-open items out (Q3); record-only debt retired by one ruling record with no cited file edited (Q4); the full suite as a baseline before the first source edit and once at the end (Q5); the done rule (Q6); one triage research (Q7); unattended, stopping at every gate and every accept-by-ruling disposition (Q8) |
| `.planning/milestones/v7.0-ROADMAP.md` § Known Gaps at Close (e47c138034) | The inventory Q3 refers to |
| `.planning/research/v7.1/RESEARCH.md` (45ea4b20c0) | Agent-written: the 65 in-scope rows reproduced at HEAD (§ 3), the record-only extents (§ 4), the phase grouping (§ 5), the traps (§ 2) and the uncertain points (§ 7). Every FIX or ACCEPT-BY-RULING in it is a proposal, not a ruling. Not binding |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` | The six-shard procedure, § A new test file between measurements, and § Re-sharding rule |
| CLAUDE.md § Scope | **Binding in full.** No run, fetch, network access, push, merge, dispatch, activation or evidence promotion. The v6.7 and v7.0 amendments are spent |

**Done rule (Q6).** v7.1 is done when each of the 65 in-scope rows is disposed of: fixed with a named test or check,
or accepted by a recorded developer ruling. In addition, the end-of-milestone suite must show no unregistered red. An
agent may propose acceptance but cannot record it (start-rulings scope note).

**Ids.** v7.1 ids carry a `CL` prefix (`CLBASE`, `CLREC`, `CLDISP`, `CLD5`, `CLGOV`, `CLDRV`, `CLRS`, `CLEND`). On
2026-12-09 none was used anywhere in the tree, tracked or untracked:
`git grep --untracked -E '(^|[^A-Za-z0-9-])CL[A-Z0-9]*-[0-9]'` printed nothing. The looser
`\bCL[A-Z]*-[0-9]` matches only `...-INTEGRATION-CLOSURE-1.0.0` in a Ruby certification id, which is preceded by a
hyphen and is not an id of this form.

**Enforcement.** Every requirement names the check that enforces it. If the check does not exist yet, the plan that
introduces the requirement creates it (CLAUDE.md threat-model rule). A test name marked *(proposed)* was not given by
the research. The plan may rename it and must record the rename.

**Row ids.** Row ids (IN-01, GI-05, CR72-WR-03, ...) are those of RESEARCH.md § 3. A row the developer accepts at the
Phase 80 sitting leaves its FIX requirement. A row the developer declines becomes a FIX in a later phase (CLDISP-02).

## v7.1 Requirements

### CLBASE — Baseline suite (Phase 79)

- [x] **CLBASE-01**: the full governed six-shard suite runs at a frozen commit **before any v7.1 source or test
  edit**. The orchestrator runs it in the background, never an executor in the foreground (Q5). Before the first
  shard starts, a committed pre-registration record lists the expected reds:
  - the ruled set R66-C01..C12 in `.planning/v6.6-RULED-REDS.json`, which includes OA-DEMO0-3's three ids;
  - the two DEMO0-TIMEOUT ids, as `subprocess.TimeoutExpired` only:
    - `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`;
    - `::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`;
  - the 72-10 CLASS findings carried forward (72-COMPARE.md).

  No commit lands while a shard runs (research trap 14). A baseline red outside the pre-registration is recorded as
  its own baseline finding and put to the developer at the Phase 80 sitting (Q8, divergence).

  Enforced by:
  - `git diff --quiet 45ea4b20c0 <frozen> -- src tests scripts`, which exits 0;
  - `git rev-list <frozen> | grep -cx <pre-registration commit>`, which prints 1;
  - the committed node record and CLASS output, which list every red as pre-registered or as a named finding;
  - the node record, which shows `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`,
    `::test_two_real_renders_are_byte_identical_and_every_check_is_clean` and
    `::test_the_inputs_are_unchanged_by_the_render` as PASSED, not skipped. This closes OA-D7810.

  This requirement closes the first half of OA-SUITE and supplies the AUD70-3 evidence. [Q5; OA-SUITE, OA-D7810]
- [x] **CLBASE-02**: the baseline's per-shard seconds are recorded as measured. If any shard is at 3600 s or more,
  `SUITE-SHARD-PROCEDURE.md` § Re-sharding rule applies:
  - one automatic re-assignment;
  - one re-run of all six shards at a new frozen commit, recorded with `measure-record --pass-number 2`.

  A shard still at or over 3600 s after the re-run stops the milestone for the developer (D40-14), at a blocking
  `checkpoint:human-verify`. `tests/suite_shards.json` then carries the measured seconds, including shard-1's after
  its 13 added files (GI-07(a)). Enforced by:
  - `tests/test_suite_shard_partition.py`, where `ceiling_problems(manifest) == []` over the measured, not the
    recorded, seconds;
  - `partition_problems` and `manifest_shape_problems`, which return `[]`;
  - `tests/test_suite_shard_six_measurement.py`.

  If every shard is under 3600 s, no reshard is triggered. The Phase 80 sitting then asks the developer whether
  closure by measurement satisfies R72-E23. [Q5; R72-E23; SHARD3-RESHARD, GI-07(a)]

### CLREC — Record-only retirement (Phase 80)

- [x] **CLREC-01**: one record, for example `.planning/v7.1-RECORD-DEBT-RULINGS.md`, retires the Q4 record-only debt.
  It states each item with the measured extent from RESEARCH.md § 4, re-measured at the commit that writes it:
  - **META-66**: 57 v6.6 SUMMARYs; 43 with no key, 7 with `requirements-completed: []`, 7 with a non-empty key.
  - **AUD67-3 (META-67)**: 31 v6.7 SUMMARYs; 21 / 2 / 8.
  - **AUD70-1 (META-70)**: 21 v7.0 SUMMARYs; 17 / 4 / 0.
  - **Nyquist VALIDATION state for phases 65-78**, covering NYQ-66, AUD67-4 and AUD70-2: 5 missing (73, 74, 74.1, 75,
    76), 6 draft, 5 planned, 0 fully compliant by frontmatter.
  - **Placeholder `verified:` instants**: AUD67-6 (74, 2026-12-06T00:00:00Z against 698f3c5441) and AUD70-4 (75-78
    against 2e09c94b37, 81b9e312c5, a05498dffd and 96e20f5f7d). The v6.6 placeholders on 65, 65.1, 67 and 68 are
    noted as measured, not carried.
  - **AUD67-1, no Phase 74 seam**: the v6.7 dispatch check prints `PLANS 31`, `PROBLEMS 7`. One is expected by
    R73-P2; six are unruled, on 74-01..03.
  - **AUD67-5, the 71-09 script**: absent from the tree and not reproducible. 71-VERIFICATION.md records
    `PROBLEMS 1`, and the fix is covered by `tests/test_demo1a_profile_boundaries.py`.

  Q4 ruled the method. The record's items and extents are put to the developer at the Phase 80 sitting (CLDISP-01)
  and are retired only by that ruling. **No cited SUMMARY, VALIDATION or VERIFICATION file is edited.** Enforced by:
  - `git diff --quiet 45ea4b20c0 HEAD -- '.planning/phases/6[5-9]*' '.planning/phases/7[0-8]*'`, which exits 0 at
    every v7.1 commit;
  - a read-only check committed with the record, for example `.planning/v7.1-RECORD-DEBT-CHECK.py.txt`, run as
    `./.venv/Scripts/python.exe -B`. Its printed figures equal the record's.

  Any recurrence check for phases 79 and later is a plan decision (Q4). [Q4; META-66, AUD67-3, AUD70-1, NYQ-66,
  AUD67-4, AUD70-2, AUD67-6, AUD70-4, AUD67-1, AUD67-5]

### CLDISP — Disposition sitting (Phase 80)

- [x] **CLDISP-01**: at a blocking `checkpoint:human-verify`, the developer rules on every row RESEARCH.md proposes as
  ACCEPT-BY-RULING. There are 32 rows:
  - the 10 CLREC-01 items;
  - IN-06, GI-04, DEMO0-TIMEOUT, CR77-IN-04, CR77-IN-05, CR77-IN-07 and CR78-IN-04;
  - OA-DEMO0-3, OA-7609, OA-I2, OA-78D2, OA-78D3 and AUD70-3;
  - CR72-CR-01, CR72-CR-02, CR72-WR-01, CR72-WR-02, CR72-WR-04, CR72-IN-03, CR72-IN-04, CR72-IN-05 and CR72-IN-06.

  The sitting also asks:
  - the IN-07 sub-points (label text tied to case, `outcome_display` tied to `outcome`);
  - every CLBASE-01 baseline finding.

  How the sitting is held:
  - Every question is asked through the orchestrator's own `AskUserQuestion`, with no subagent between the question
    and its answer.
  - The record states the question, the options in order, the selection verbatim and the relay path.
  - The checkpoint is never auto-approved and never answered by agent-authored text, whatever the Q8 pace.
  - A partial ruling closes only the rows it names.
  - The sitting may be prepared while Phase 79 runs. It is committed only after the baseline runs end (trap 14).

  The record also confirms OA-SYNTH as already closed (f925311a6a, e904ffacef). No ruling is asked for it.

  Enforced by the checkpoint itself and by a read-only check committed with the record, for example
  `.planning/v7.1-DISPOSITION-CHECK.py.txt`. Run as `./.venv/Scripts/python.exe -B`, it prints `ROWS 32` and
  `PROBLEMS 0` only when each of the 32 ids carries a verbatim selection line. [Q6, Q8; CLAUDE.md human checkpoints]
- [x] **CLDISP-02**: the sitting record names a later phase for each row the developer declines to accept, and for
  each baseline finding ruled "fix". There it becomes a FIX with a named test:
  - demo5 rows join Phase 81;
  - driver, run-service and governance-test rows join Phase 82;
  - a declined DEMO0-TIMEOUT gets its own inserted phase between 82 and 83. It is L and touches mutation-pinned
    code (trap 10). Its check: both terminal-determinism ids pass in the end suite, and
    `tests/test_demo0_summary_mutation_kills.py` still kills every M19 mutant.

  The same sitting asks:
  - how Phase 81 checks the real-render pin (trap 7): run `tests/test_demo5_real_render.py` in Phase 81's last
    verify set, overriding D78-10 for that file, or rely on the Phase 83 suite;
  - the R72-E23 question of CLBASE-02.

  ROADMAP and this file are updated by hand for every row that moves. Enforced by the CLDISP-01 check, which prints
  `PROBLEMS 0` only when every declined row names a phase, and by CLEND-02. [Q6]

### CLD5 — demo5 contract hardening (Phase 81)

Rows the developer accepts at Phase 80 drop out of this section. Declined demo5 rows join it.

- [x] **CLD5-01**: the read model refuses malformed input with a code instead of passing it on or raising an uncoded
  error:
  - **IN-02 and GI-01**: one coded refusal, for example `READ_RECORDS_UNREADABLE`, for parse and shape failures.
    Test: `test_malformed_inputs_refuse_with_a_code` in `tests/test_demo5_read_model.py`, parametrised over
    `provenance: null`, a bad JSON byte, `control_result` `{}`/`[]`/`0`/`"x"`, `condition_codes` as a dict, a
    non-str label, and a manifest without `fixture_corpus_sha256`.
  - **GI-02**: `test_a_null_or_repeated_condition_code_is_refused_before_lookup`.
  - **IN-03**: `test_the_overrides_are_private_or_checked`. The `:520` call is updated.
  - **IN-04**: `test_a_retained_set_for_a_non_sealed_run_is_refused`.
  - **GI-07(b)**: a `build_results` docstring note that `READ_RECORDS_NOT_BOUND` shadows `ORIGIN_FIXTURE_NOT_BOUND`.
    Test: `test_build_results_documents_the_shadowed_not_bound_code` *(proposed)*.

  [IN-02, GI-01, GI-02, IN-03, IN-04, GI-07]
- [x] **CLD5-02**: the labels module binds what it reads:
  - **IN-01**: the retained index is bound by its materialised-manifest digest. Test:
    `test_a_retained_index_for_another_materialised_manifest_is_refused` in `tests/test_demo5_labels.py`, with an
    in-memory disarm leg.
  - **IN-05 and GI-06**: control ids match whole, `\bEMS-CTRL-[0-9]{3}\b`. Test:
    `test_a_control_id_prefix_is_not_a_match`, covering `0301` and a non-ASCII digit in both functions.
  - **GI-05**: a non-fetched cited digest must equal the base record's digest. Test:
    `test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused`.

  [IN-01, IN-05, GI-06, GI-05]
- [x] **CLD5-03**: the report, the schema and the citations:
  - **IN-07**, the `$id` part: `$id` names `RESULTS.schema.json`. Test:
    `test_the_results_schema_id_names_its_file` *(proposed)*.
  - **CR77-WR-04**: `test_the_claim_form_parity_is_load_bearing`, in memory with `MonkeyPatch.context`, never on
    disk.
  - **CR77-IN-01**: the docstring count is corrected. Test:
    `test_the_report_docstring_does_not_miscount_derivations` *(proposed)*.
  - **CR77-IN-02**: one `content_digest` formula. Test: `test_one_content_digest_formula`.
  - **CR77-IN-03**: `test_render_report_raises_only_report_refused`.
  - **CR77-IN-06**: `test_a_one_segment_posix_path_is_caught` in `tests/test_demo5_report_hygiene.py`. The fixture
    renders still read 0.

  [IN-07, CR77-WR-04, CR77-IN-01, CR77-IN-02, CR77-IN-03, CR77-IN-06]
- [x] **CLD5-04**: the demo5 fixes leave the real render's bytes unchanged. They add no first-party import to demo5
  src and no `re.compile` of the claim pattern (R77-E1). Enforced by:
  - `tests/test_demo5_purity.py`, with the `CLOSURE_PINS` unchanged, and `tests/test_lint_line_length_regression.py`
    in every Phase 81 plan's verify set;
  - `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` (sha256 `6f4cffb1…`, 68269
    bytes), run where CLDISP-02 ruled: in Phase 81's last verify set, or first in the Phase 83 suite.
    Ruled at the Phase 80 sitting (R80-40): in Phase 81's last verify set.

  GI-05 and IN-01 are the rows most likely to trip on the real data. [trap 7]

### CLGOV — Governance (Phase 81, binding every later plan)

- [x] **CLGOV-01**: no v7.1 change:
  - adds or renames a `src/hayes_verify/run_service_*.py` module, or a module with a pinned prefix;
  - edits a byte-pinned output-regen candidate unless a WOUT table admits it;
  - edits `CLAUDE.md` or `.gitignore`;
  - names a Phase 15 discovery token in new src text.

  Every new test file is assigned to shard-1, the lowest recorded, with a `tests/suite_estimates.json` entry from its
  own single-file run. Enforced by `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py`,
  `tests/test_ems_v2_output_regen.py`, `tests/test_demo0_component_discovery.py`,
  `tests/test_suite_shard_partition.py` and `tests/test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`.
  The first four and the partition test are in the verify set of every plan that adds a module or a test file
  (D5GOV-01; the AUD70-3 lesson). `.gitignore` is covered by `tests/test_demo1a_reconciliation.py` in the end suite.
  [traps 1-6, 11, 12]

### CLDRV — Driver and real-render test hardening (Phase 82)

Rows the developer accepts at Phase 80 drop out of this section. Declined driver rows join it.

- [x] **CLDRV-01**: `scripts/demo5_real_render.py` fails closed. The tests go in a new
  `tests/test_demo5_real_render_driver.py`, which is in-memory and over `tmp_path` stores and never reads the real
  store. It is outside D78-10's exclusion and assigned per CLGOV-01.
  - **CR78-WR-01**: `test_the_output_dir_may_not_overlap_an_input_root`.
  - **CR78-WR-02**: write after the checks, to a temp name, then replace. Test:
    `test_a_failed_input_check_leaves_no_render`.
  - **CR78-WR-03**: `test_an_unexpected_exception_is_a_hit_not_a_traceback`.
  - **CR78-WR-04**: `main` gets injectable roots. Test: `test_main_exit_codes_and_fail_closed_order`, covering exits
    0/2/3/4/5/6.
  - **CR78-IN-01**: `test_absent_figures_are_not_a_clean_zero`.
  - **CR78-IN-03**: `test_a_missing_module_file_is_shadowed`.

  [CR78-WR-01..04, CR78-IN-01, CR78-IN-03]
- [x] **CLDRV-02**: `tests/test_demo5_real_render.py` checks what it claims:
  - **CR78-WR-05**: `test_the_inputs_are_unchanged_by_the_render` renders between a before-listing and an
    after-listing. This is a store leg, so it runs in the suite only (D78-10).
  - **CR78-IN-02**: `test_each_imported_detector_is_called`, a non-store leg.

  Enforced by those tests in the Phase 83 suite. A non-store leg also runs in the plan's verify set with `-k`, if
  CLDISP-02 ruled that the file may run. [CR78-WR-05, CR78-IN-02]

### CLRS — Run-service and governance-test hardening (Phase 82)

Rows the developer accepts at Phase 80 drop out of this section. Declined CR72 rows join it.

- [x] **CLRS-01**: the run-service and governance tests close their gaps:
  - **CR72-IN-01**: `run_service_entry.py:1007` folds case one-to-one. A `ß`/`SS` row, expected False, is added to
    `tests/test_v67_run_package.py::test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory`.
  - **CR72-IN-02**: the allowlist is checked at any call count. The extended
    `tests/test_v67_consumption_record.py::test_the_remove_temporary_allowlist_admits_only_the_two_named_callers`
    has a single-stray plant.
  - **CR72-IN-07**: an undecodable test file is reported, not raised. Test:
    `test_a_non_utf8_test_file_is_reported_not_raised` *(proposed)* in `tests/test_v67_consumption_record.py`.
  - **CR72-IN-08**: the drafts are read from `HEAD`. Tests: `test_the_v67_request_draft_is_proven_against_head`,
    `test_the_v67_authorization_draft_validates_under_the_derived_schema_only`, and a working-tree-only leg
    `test_a_working_tree_only_draft_change_does_not_pass` *(proposed)*.
  - **CR72-WR-03**: `test_no_untracked_module_bypasses_the_fallback` in
    `tests/test_demo1a_profile_boundaries.py`, over the real tree. Its docstring states its Wave 2D exposure.

  A `run_service_entry.py` edit puts these in its verify set: `tests/test_run_service_crash_matrix.py`,
  `tests/test_run_service_entry_gates.py`, `tests/test_ems_v2_output_regen.py`,
  `tests/test_run_service_applicability_pin.py`, and the closing packets that read the file. [CR72-IN-01, CR72-IN-02,
  CR72-IN-07, CR72-IN-08, CR72-WR-03]
- [x] **CLRS-03**: the Phase 79 baseline findings ruled "Fix in Phase 82 (Recommended)" at the Phase 80 sitting
  have their stale pins updated against the Phase 76 demo5 modules. Each named node passes in the Phase 83
  suite:
  - **R66-C07** (R80-33): `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`.
  - **R66-C08** (R80-34): `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`.
  - **RSG-STAGE-TWO** (R80-35): `tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path`.
  - **RSG-GATE** (R80-36): `tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing`.

  [R66-C07, R66-C08, RSG-STAGE-TWO, RSG-GATE]

### CLEND — End suite and disposition closure (Phase 83)

- [x] **CLEND-01**: after the last fix, the full governed six-shard suite runs again, in the background, at a frozen
  commit (Q5). It is compared node for node with the CLBASE-01 baseline. Every red must be one of:
  - pre-registered at CLBASE-01;
  - a baseline finding ruled at Phase 80;
  - ruled by the developer at a blocking checkpoint in Phase 83.

  No red may be unregistered (Q6). Enforced by the committed node record and the CLASS comparison output, which
  prints 0 unregistered findings. Each test named in CLD5, CLDRV and CLRS shows PASSED. This closes the second half
  of OA-SUITE. [Q5, Q6]
- [x] **CLEND-02**: a disposition table, for example `.planning/v7.1-DISPOSITION.md`, accounts for all 65 in-scope
  rows of RESEARCH.md § 3, plus any baseline finding. Each row gives one of:
  - FIXED, with its fixing commit and named test;
  - ACCEPTED, with its Phase 80 ruling commit and verbatim selection;
  - CLOSED, with its commit (OA-SYNTH only).

  Enforced by a read-only check, for example `.planning/v7.1-DISPOSITION-CHECK.py.txt` extended. Run as
  `./.venv/Scripts/python.exe -B`, it prints `ROWS 65` and `PROBLEMS 0` only when all of these hold:
  - the id set equals § 3's 65 ids exactly;
  - every cited commit resolves (`git cat-file -e`);
  - every named test function exists in the tree;
  - every ACCEPTED row's selection appears verbatim in the sitting record. [Q6]

## Out of Scope

| Item | Why |
|---|---|
| The 14 audit-open items (UAT 14 and 35; `human_needed` 20, 23, 39, 50, 52, 53, 55; the 65 `gaps_found`; three missing quick-task directories) | Q3 |
| Any run, fetch, network access, push, merge, dispatch, activation or evidence promotion; any second run under a spent authorization | CLAUDE.md § Scope (the v6.7 and v7.0 amendments are spent) |
| DEMO-6 Review Console and every later DEMO step | Q1 |
| Editing any cited SUMMARY, VALIDATION or VERIFICATION file | Q4 |
| Items already closed or ruled before v7.1: AUD67-2 (b86df7507a), GI-03 (GR76-03), GW-01 (81b9e312c5), GW-02 (GR76-02), CR77-WR-01/02/03 and VER77-W-1 (96e20f5f7d) | RESEARCH.md § 1.1, listed for completeness only |
| Editing `CLAUDE.md` or `.gitignore`; a new or renamed `run_service_*` module | CLGOV-01; research traps 1, 3, 11 |
| Why the run service bound synthetic records for 14 controls | DEMO-8 readiness (v7.0 Q7, Q11) |
| The Wave 2D paths and the developer's other modified tracked paths | The developer's own, left uncommitted |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| CLBASE-01 | Phase 79 | Complete |
| CLBASE-02 | Phase 79 | Complete |
| CLREC-01 | Phase 80 | Complete |
| CLDISP-01 | Phase 80 | Complete |
| CLDISP-02 | Phase 80 | Complete |
| CLD5-01 | Phase 81 | Complete |
| CLD5-02 | Phase 81 | Complete |
| CLD5-03 | Phase 81 | Complete |
| CLD5-04 | Phase 81 | Complete |
| CLGOV-01 | Phase 81 | Complete |
| CLDRV-01 | Phase 82 | Complete |
| CLDRV-02 | Phase 82 | Complete (delivered in Phase 82; enforced by the Phase 83 end suite, 83-VERIFICATION.md passed 3/3, 4b6203e35f SC1) |
| CLRS-01 | Phase 82 | Complete |
| CLRS-03 | Phase 82 | Complete (delivered in Phase 82; each node PASSED in the Phase 83 end suite, 83-VERIFICATION.md passed 3/3, 4b6203e35f SC1) |
| CLEND-01 | Phase 83 | Complete |
| CLEND-02 | Phase 83 | Complete |

**Row coverage (65).** The 32 FIX rows:
- Phase 79: OA-SUITE (first half), OA-D7810 and SHARD3-RESHARD, 3 rows. GI-07(a) is also measured here, but its row
  is counted with Phase 81;
- Phase 81: 16 rows;
- Phase 82: 13 rows.

OA-SUITE's second half closes at Phase 83. The 32 ACCEPT-BY-RULING rows are asked at Phase 80, and OA-SYNTH is
confirmed closed there. The count is 3 + 16 + 13 = 32 FIX, + 32 + 1 = 65.

**After the Phase 80 sitting (R80-01..R80-40).** Derived from the `--routes` output over `80-SITTING-RULINGS.md`
(`$SP/80-03-routes.txt`): 0 of the 32 ACCEPT-BY-RULING rows were routed, so accepted = 32 - 0 = 32, and FIX +
ACCEPTED + CLOSED = 32 + 32 + 1 = 65 is unchanged. The 4 ROUTE lines are baseline findings outside the 65, routed
to Phase 82 under CLRS-03.

---
*Requirements defined: 2026-12-09 under the v7.1 start rulings Q1-Q8. The wording is the orchestrator's and the
developer can amend it.*
