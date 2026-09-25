---
phase: 26-assessment-package-orchestration-entry-point
verified: 2026-09-24T15:30:00Z
status: human_needed
score: 10/11 must-haves verified (1 uncertain, 0 failed)
overrides_applied: 0
human_verification:
  - test: "Rule on DI-26-07: platform recorded-response evidence records carry the contracted commit's committer instant"
    expected: "The developer accepts the orchestrator's choice, or picks one of the two alternatives DI-26-07 lists (a per-fixture authored instant, or the run clock under a new D3 ruling). Either alternative changes the three committed goldens."
    why_human: "It is an orchestrator decision (2026-09-24), not a developer ruling. No test can decide which instant a platform record should carry."
  - test: "Decide how PACKAGE-02's first clause is read: 'Fixture-run packages are written under the gitignored evidence/demo1a_runs/ root'"
    expected: "Either (a) accept that the clause is met by 'the D4 run root is gitignored and proven off the credential sweep', or (b) require the entry point to default to or confine --run-root under evidence/demo1a_runs/ (IN-05). Under (b) this is a gap and PACKAGE-02's tick is premature."
    why_human: "Nothing in the tree writes a package under evidence/demo1a_runs/. --run-root is required, has no default, and is unconstrained (IN-05, carried open). Which reading the contract means is a scope judgement, not something a test can settle."
  - test: "Record the DI-26-04 developer ruling verbatim"
    expected: "The ruling the orchestrator reports ('closes open; re-pinning rejected') is written into deferred-items.md DI-26-04 verbatim, with its date and provenance."
    why_human: "The phase directory records the ruling only as an agent statement: 26-06-PLAN.md:337 says 'The developer ruled it closed-open', and T-26-69 says the same. deferred-items.md DI-26-04 still ends 'Not fixed here; not silently re-pinned either' and quotes no ruling. The verifier does not treat the ruling as suspect. Only a human can supply the verbatim text."
  - test: "Acknowledge the carried-open review findings WR-10, IN-01, IN-03 and IN-05"
    expected: "The developer accepts that these four stay open. The scope choice that left them open is an orchestrator decision under the standing ruling, recorded in STATE.md, and not a developer ruling."
    why_human: "Leaving review findings open is a governance judgement. The four ids are recorded as open only in ROADMAP.md and STATE.md, not in deferred-items.md."
  - test: "Accept or register the caller-supplied trust inputs that remain after CR-01 and WR-07"
    expected: "A decision on whether the registry (repository root, root commit, identity refname) and --ems-repository-root need threat rows. No Phase 26 threat row names either one."
    why_human: "These are designed inputs (TARGET-01/02 and the EMS pin), but a caller still chooses them. Whether that is acceptable is a threat-model judgement."
---

# Phase 26: Assessment Package & Orchestration Entry Point Verification Report

**Phase Goal:** A schema-valid assessment package is sealed atomically under a confined root, with the
package-writer defect classes closed by test. One stable orchestration entry point runs the whole
transaction with machine-readable JSON output and proven deterministic replay.
**Verified:** 2026-09-24, at HEAD 41686f483f
**Status:** human_needed
**Re-verification:** No. There is no earlier 26-VERIFICATION.md, so this is the initial verification.
It covers the 5 original plans and the 7 gap-closure plans (26-06..26-12) raised against
26-REVIEW.md.

## Method, and what was re-checked here versus carried on the record

Re-checked in this session, in the verifier's own process:

- The source of `src/hayes_verify/demo1a_run_entrypoint.py` (915 lines) and
  `src/hayes_verify/demo1a_assessment_package_writer.py` (412 lines), read in full.
- Three targeted test files, run one at a time and never concurrently:
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py`
    gave `34 passed in 10.09s`.
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py`
    gave `37 passed, 1 skipped in 119.16s`.
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py`
    gave `13 passed in 18.33s`.
  - The phase governance file ran once, after this report was written. Its result is in the
    orchestrator hand-back.
- `git diff --quiet 0e49dc43a7dc79f74b7e582b3a3f1a99187c2c9d -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml`
  exits 0 against both HEAD and the working tree. No commit since the pin touches any of the three
  paths.
- The run_id derivation (`build_input_digest`, `build_run_id` and their one call site) is
  byte-identical at 06dd636c9b (26-03 GREEN), 592f10232c and HEAD.
- The ledger's first 39569 bytes hash to `97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a`.
  The ledger is 93480 bytes with 0 CR bytes. The porcelain count is 265, and the phase directory is
  clean against HEAD.
- An audit of the threat register. It parsed the last `<threat_model>` block of all 12 plans
  (125 rows, 108 `mitigate`), extracted every cited test name, and resolved each one against the
  2366 `def test_*` names in the tree.

Carried forward on the record, not re-run here:

- The full-suite result at 41686f483f (`8 failed, 3917 passed, 1 skipped in 27844.49s`). The
  orchestrator measured it. No full-suite run was authorised for this verification.
- The orchestrator's pre-fix and post-fix reproductions of CR-01..CR-05 through the real modules.
- The DI-26-06 timing measurements (178.6 s, 190.6 s, 181.2 s).
- The DI-26-05 post-execution audit of rows T-26-01..T-26-61 (corpus of 7,013,705 characters).

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1: the writer seals a schema-valid package atomically under a confined root; named tests refuse path traversal, a case-variant junction escape and a symlink cycle | VERIFIED | `seal_package` validates before touching the filesystem, confines the target through a per-hop link walk, creates the temporary file with `mkstemp` (O_EXCL), fsyncs it, and publishes by `os.link`. These tests passed in this session: `test_a_traversal_segment_is_refused_before_any_filesystem_call` (6 cases), `test_a_junction_escape_to_a_case_variant_sibling_is_refused_as_path_outside_root`, `test_a_case_variant_root_confines_a_junction_to_the_on_disk_root`, `test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check`, `test_a_symlink_cycle_is_refused_as_path_link_cycle`, `test_a_junction_cycle_is_refused_as_path_link_cycle`, `test_a_self_referential_symlink_is_refused_as_path_link_cycle`, `test_a_schema_invalid_package_is_refused_before_the_filesystem_is_touched`. None of them skipped. |
| 2 | SC2: fixture-run packages are written under the gitignored `evidence/demo1a_runs/` root; one golden per scenario is committed under a non-ignored fixtures path; a named test proves the credential sweep covers the golden directory | UNCERTAIN (partial) | **Golden half: VERIFIED.** Three goldens are tracked under `tests/fixtures/demo1a/golden/phase26-*/package.json`. `git check-ignore` exits 1 for each, and each holds 0 CR bytes. `test_every_golden_package_file_is_on_the_credential_sweep_surface` and `test_a_marker_planted_in_the_golden_directory_fails_the_repository_wide_sweep` passed, as did the governance file's `test_the_credential_sweep_covers_every_phase_twenty_six_fixture_directory`. **Run-root half: not enforced.** `evidence/demo1a_runs/` is gitignored (`.gitignore:12`) and proven off the sweep surface. But `main`'s `--run-root` is required, has no default, and accepts any path. No code or test writes a package under `evidence/demo1a_runs/`, and every test run writes to its own temporary directory. This is IN-05, carried open. See human item 2. |
| 3 | SC3: two runs over unchanged fixtures are byte-identical in canonical JSON except fields on an exactly pinned, non-vacuous volatile allowlist; the named test includes an unsorted-order RED leg | VERIFIED | `PACKAGE_VOLATILE_FIELD_POINTERS` holds exactly three pointers: `/run_manifest/run_id`, `/run_manifest/started_at_utc` and `/run_manifest/finished_at_utc`. `_require_pointer_cardinality(..., 3)` enforces that count at import. `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` drives `main` twice, 1.1 s apart, with the production clock. It asserts the stripped packages agree, `started_at_utc` differs, the run_id digest suffixes are equal, and every evidence instant equals a test-side `git log -1 --format=%ct` measurement. `test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants` and `test_the_determinism_check_fires_against_an_unsorted_emission` (the RED leg) also passed. |
| 4 | SC4: one stable entry point runs target contract through sealed package and emits machine-readable JSON; a check proves `cli.py` and `orchestration.py` byte-unchanged | VERIFIED | `run_assessment` and `main` compose target resolution, the Phase 23 gate, the collectors, the evaluators, `run_status_of` and `seal_package`. A sealed run writes the exact sealed bytes to `sys.stdout.buffer`. `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file` compares a real child process's stdout, read as bytes, and passed. `test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` pins revision `0e49dc43a7dc79f74b7e582b3a3f1a99187c2c9d`. `test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` proves the pin can fail, and never skips (WR-11). The verifier's own `git diff --quiet` also exits 0. |
| 5 | SC5: the entry point replays a sealed package's manifest and reproduces its results under PACKAGE-03's rule | VERIFIED | `replay_sealed_package` reads the two content inputs from the sealed package and calls the same `_run_pipeline`. `test_replay_of_a_sealed_package_reproduces_it_under_the_byte_rule`, `test_replay_re_executes_rather_than_re_reading_the_stored_results` and `test_replay_reproduces_the_input_digest_component_of_the_run_id` passed. |
| 6 | CR-01: the pipeline runs on what the gates approved; no caller-supplied profile seam, target seam, applicability records or repository root | VERIFIED (structural only) | `_run_pipeline` builds `_profile_seam` and `_target_seam` as closures over `approved_profile` and `resolved_contract`, and derives applicability from the gated profile's EMS pin. The signature tests, `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` (which asserts that the TypeError names the forbidden keyword), and the two recording tests all passed. See the CR-01 analysis below for what a caller can still supply. |
| 7 | CR-02: a planted hard link or symlink at a temporary name cannot redirect the write | VERIFIED | Temporary files come from `mkstemp` with an unpredictable name and O_EXCL, and publication is by hard link. `test_a_planted_hard_link_at_the_old_temporary_name_is_never_written_through`, `test_a_planted_file_symlink_at_the_old_temporary_name_is_never_written_through` and `test_the_temporary_file_is_fsynced_before_it_is_published` passed. The orchestrator's post-fix reproduction left the victim file untouched (on the record). |
| 8 | CR-03: the append-only ledger is under the raw-byte check, and its reviewed prefix is pinned | VERIFIED | `_raw_byte_paths` reads the unfiltered `26-*.md` glob. `_LEDGER_REVIEWED_PREFIX_LENGTH = 39569` and its sha256 are pinned in `tests/test_demo1a_phase26_governance.py:125-128`. The verifier's own hash of the ledger prefix matches. `test_the_raw_byte_sweep_reads_the_append_only_ledger`, `test_the_ledger_reviewed_prefix_is_byte_pinned` and `test_the_raw_byte_sweep_fires_on_a_carriage_return_appended_to_the_ledger` exist in the governance file. |
| 9 | CR-04: module-execution stdout is byte-identical to the sealed file on Windows | VERIFIED | `main` writes `canonical_json_bytes(package)` to `sys.stdout.buffer`. An unsealed run writes nothing to stdout and one JSON marker to stderr. The child-process byte test passed. The orchestrator measured 39754 bytes with 0 CR, equal to the sealed file (on the record). |
| 10 | CR-05: two real runs agree outside D3; no evidence record is stamped from the run clock | VERIFIED | `fixture_evidence_recorded_at_utc` reads the contracted commit's `committer_epoch`. `test_no_evidence_timestamp_is_read_from_the_run_clock` is an AST check that `default_clock` is never called and is passed exactly once as `clock=`. Truth 3's two-real-run test covers the rest. |
| 11 | D3 stays exactly three pointers, and D26-05's run_id derivation is unchanged | VERIFIED | The pointer set and its cardinality raise are as described in truth 3. `build_run_id` computes `RUN-` + compacted `started_at_utc` + `-` + `input_digest[:8]`, and `input_digest` is `document_sha256` over the target contract, the profile and the evidence records. This matches the option the developer selected in `26-DECISION-RUN-ID.md`, "A — Digest suffix, clock prefix". The functions and their call site are byte-identical from 26-03 GREEN to HEAD. The evidence records' content changed in 26-11, so the digest values changed; the derivation did not. `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded` pins the record. |

**Score:** 10/11 truths verified. 1 is uncertain (SC2's run-root half), and none failed.

### CR-01: what a caller can still supply (weak point 1)

- **No observed outcome difference is claimed anywhere.** `26-09-SUMMARY.md:43` says "This plan
  claims no observed outcome difference". The docstring of
  `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` says it "does not, and must not,
  assert any difference in outcome". STATE.md says "its proof is structural". Every document the
  verifier checked is consistent on this.
- **The tests would go red if a disagreeing seam became suppliable.**
  - Re-adding any of `profile_provider`, `target_provider`, `applicability_records` or
    `repository_root` as a parameter fails the signature tests.
  - Adding a `**` catch-all to `replay_sealed_package` fails the VAR_KEYWORD assertion.
  - Adding one to `run_assessment` would swallow the extra keyword, so the TypeError-by-name test
    would fail.
  - A seam under a new name is not caught by the name lists. The recording test would catch it
    only if the collectors actually received a different object.
  - **Limit:** the recording test compares the seam's answer with the caller's `profile`, which is
    the same object the gate returns. So it cannot tell "built from the gate's return" apart from
    "built from the ungated argument". For the ungated-argument case the structural closure is the
    only proof.
- **What a caller can still supply** to `run_assessment` and to `replay_sealed_package`:
  - `registry`: the repository root, root commit and identity refname that target resolution
    authenticates the contract against.
  - `repository_evidence_provider`: bound to the resolved commit by D24-10, which T-26-93 cites.
  - `platform_evidence_provider`: not bound to anything the pipeline can verify.
  - `ems_repository_root`: content-addressed by the pinned EMS commit.
  - `clock`: validated, and able to reach only D3's three pointers.
  - `run_root`: unconstrained, which is IN-05.

  `main` exposes `--registry` and `--ems-repository-root` as flags.
- **How honestly this is described.**
  - The two evidence seams are described honestly: the module docstring says they "stay
    caller-injected capability holders", and T-26-94 accepts forged records from a
    caller-constructed seam object.
  - The module docstring's sentence "No caller can supply a disagreeing seam" is accurate for the
    profile and target seams it refers to.
  - Nothing in 26-09 describes the **registry** or the **EMS repository root** as caller-controlled
    trust inputs, and no Phase 26 threat row names either one. This is an omission, not a false
    claim. See human item 5.

### Deferred Items

None. Phase 27 (Certification & the Closing Review Gate) does not name the SC2 run-root enforcement,
so SC2's partial status is not deferred.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1a_assessment_package_writer.py` | confined atomic writer, 8 refusal codes | VERIFIED | 412 lines; `SEAL_REFUSAL_CODES` pinned at 8 by a raise; imported by the entry point |
| `src/hayes_verify/demo1a_run_entrypoint.py` | library function, `-m` surface, replay | VERIFIED | 915 lines; `main` is guarded by `__main__`; imported by 7 test files |
| `tests/fixtures/demo1a/golden/phase26-*/package.json` (3) | tracked, LF, reproducible goldens | VERIFIED | tracked, 0 CR, pinned `-text` in `.gitattributes`; reproduction test passed |
| `tests/test_demo1a_assessment_package_writer.py` | PACKAGE-01 named tests | VERIFIED | 34 passed |
| `tests/test_demo1a_run_entrypoint.py` | ENTRY-01/02, PACKAGE-03 | VERIFIED | 37 passed, 1 skipped (the root-commit skip WR-11 documents; superseded by a non-skipping leg) |
| `tests/test_demo1a_golden_package_sweep_coverage.py` | PACKAGE-02, WR-08 | VERIFIED | 13 passed |
| `tests/test_demo1a_phase26_governance.py` | document, ledger and pin governance | VERIFIED (exists, substantive) | run once after this report was written; the result is in the hand-back |
| `.gitattributes` | 3 appended `-text` pins, LF | VERIFIED | 0 CR bytes; the diff against the pin revision is purely additive (12 lines) |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `run_assessment` / `replay_sealed_package` | `_run_pipeline` | a direct call, one composition | WIRED | both are thin callers; there is no second pipeline |
| `_run_pipeline` | `require_resolved_target`, `require_approved_profile` | a try block naming two refusal types | WIRED | a refusal is sealed into `known_limitations` |
| `_run_pipeline` | collectors | closures over the gated documents | WIRED | CR-01 |
| `_run_pipeline` | `seal_package` | `segments=("package.json",)`, `root=run_root` | WIRED | a seal refusal is reported beside the stage refusal (WR-05) |
| `main` | stdout | `sys.stdout.buffer.write(canonical_json_bytes(...))` | WIRED | CR-04 |
| `packages_agree_except_volatile` | `demo0_summary.strip_volatile_fields` | an import, with D3's pointers | WIRED | an unresolved pointer raises and is never read as disagreement |
| golden reproduction | `_pinned_fixture_commit_clock` | a `MonkeyPatch.context()` over `readonly_proof_tests._allowlisted_git_env` | WIRED, scoped | see weak point 4 |

### Weak point 4: the goldens and the commit-clock pin

- `_GOLDEN_REPRODUCTION_IGNORED_POINTERS` is D3's three plus `/run_manifest/hayes_commit`, which
  is 4. `test_the_golden_reproduction_ignores_exactly_four_pointers` pins it. The target commit
  SHA and `target_contract_sha256` are therefore compared, not stripped. Each golden's
  `commit_sha` is a fixed value (`395b6eb86e...` and `83bb900f71...`).
- **The pin cannot leak.**
  - It lives only in `tests/test_demo1a_golden_package_sweep_coverage.py`, and no other file
    references it.
  - It is a `MonkeyPatch.context()` over a module attribute, restored on exit and on
    exception.
  - `test_the_pinned_commit_clock_is_scoped_to_its_context` asserts that the original function
    object is back afterwards and emits no `GIT_*_DATE`.
  - The shared builder `_commit_files_in_throwaway` is not edited, so the other 8 importers
    (checkpoint_ancestry, evidence_acquisition, profile_ancestry, profile_approval_gate,
    profile_consumption_gate, repository_evidence_provider, run_entrypoint, target_resolution)
    are unaffected.
  - `GIT_COMMITTER_DATE` in `tests/test_demo1a_checkpoint_ancestry.py` is pre-existing Phase 21
    code and unrelated.
- **INFO, not disclosed anywhere.** The pinned commit epoch `1790121600` is
  `2026-09-23T00:00:00Z`, the same instant as the goldens' run clock `_FIXED_GOLDEN_INSTANT`. So
  the goldens alone cannot tell an evidence instant taken from the run clock apart from one taken
  from the commit clock. CR-05 is enforced by the entry-point tests (truths 3 and 10), not by the
  goldens.

### Data-Flow Trace (Level 4)

| Artifact | Data Variable | Source | Produces Real Data | Status |
|----------|---------------|--------|--------------------|--------|
| sealed `package.json` | `control_results`, `evidence_records` | `evaluate_every_control` over `assemble_control_evidence` output | Yes: golden fixture-repository-run has 6 evidence records | FLOWING |
| `run_manifest.run_id` | `input_digest` | `document_sha256` over contract, profile and records | Yes | FLOWING |
| evidence `recorded_at_utc` | committer epoch | `demo1a_git_reader.read_commit` | Yes, checked against test-side `git log` | FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Writer refusals | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py` | 34 passed | PASS |
| Entry point, determinism, replay, stdout bytes | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py` | 37 passed, 1 skipped | PASS |
| Goldens, sweep coverage, pin scope | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py` | 13 passed | PASS |
| Frozen surface | `git diff --quiet 0e49dc43a7 -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml` | exit 0 | PASS |

### Probe Execution

Not applicable. No probe script is declared by any Phase 26 plan or SUMMARY.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| PACKAGE-01 | 26-02, 26-07, 26-08 | confined atomic seal; traversal, case-variant junction and cycle refusals | SATISFIED | truths 1, 7 |
| PACKAGE-02 | 26-05, 26-12 | goldens tracked and sweep-covered; run output under `evidence/demo1a_runs/` | NEEDS HUMAN (partial) | truth 2; the run-root clause is not enforced |
| PACKAGE-03 | 26-04, 26-11 | byte-identical except a pinned non-vacuous allowlist; unsorted RED leg | SATISFIED | truths 3, 10, 11 |
| ENTRY-01 | 26-03, 26-09, 26-10 | one entry point, JSON output, frozen `cli.py` and `orchestration.py` | SATISFIED | truths 4, 6, 9 |
| ENTRY-02 | 26-04 | replay reproduces under PACKAGE-03's rule | SATISFIED | truth 5 |

No orphaned requirement: REQUIREMENTS.md maps exactly these five ids to Phase 26.

**Tracking (weak point 8).** ROADMAP.md shows Phase 26 `[x]`, 12/12, Complete, 2026-09-24, and all
12 plans ticked. REQUIREMENTS.md shows all five ticked and marked `Complete` in the traceability
table. STATE.md reads 7 of 8 phases complete and 75/75 plans. This agrees with what was delivered,
with one exception: PACKAGE-02's tick holds only under reading (a) of human item 2. STATE.md's
`last_updated` still reads `2026-09-17` while `last_activity` reads `2026-09-24` (INFO).

### Threat-register audit (weak point 5)

- 125 rows in total, 108 of them `mitigate`.
- **Disclosed register defects, re-confirmed:**
  - T-26-55 (DI-26-05) cites a name that does not exist. The real test is
    `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`.
  - T-26-03 (DI-26-05) cites Task 2's automated check only.
  - T-26-12 (DI-26-08) cites `test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable`,
    which is absent from the tree. Its two replacements exist and passed.
- **26-06..26-12 spot-check.**
  - Every `mitigate` row that names a test function resolves to a `def` in the tree. That includes
    `test_a_repository_seam_bound_to_another_commit_refuses_the_acquisition`,
    `test_read_commit_reports_the_committer_epoch`,
    `test_the_credential_sweep_covers_every_phase_twenty_six_fixture_directory` and
    `test_a_filesystem_write_failure_seals_nothing_and_exits_with_the_seal_code`.
  - **One row names no function, and this is NOT previously disclosed:** T-26-110 (26-11-PLAN.md)
    cites "the committer-instant leg of the rewritten acceptance test". The control exists: it is
    the `%ct` leg of `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`. But
    the row does not name it, which is the same class as DI-26-05 (WARNING).
- **Consistency note (INFO).** T-26-01 and T-26-02 have the same task-scoped citation shape that
  DI-26-05 flagged for T-26-03, but DI-26-05 does not list them. They are now durably covered by
  `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded` and the raw-byte test.
- Rows in 26-01..26-05 that cite a named command (for example `git diff --quiet -- pyproject.toml`
  or porcelain count 265) satisfy CLAUDE.md's "named command with its assertion" clause.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `src/hayes_verify/demo1a_run_entrypoint.py` | 819-821 | `--run-root` required, unconstrained, no default | WARNING | SC2's run-root clause is not enforced (IN-05, carried open) |
| `src/hayes_verify/demo1a_run_entrypoint.py` | 388-403, 424-428 | last-wins de-duplication | INFO | IN-03, carried open |
| `src/hayes_verify/demo1a_assessment_package_writer.py` | 165-172 | no NUL, trailing-dot or device-name refusal | INFO | IN-01, carried open; the entry point passes only a constant segment |
| `tests/test_demo1a_phase26_governance.py` | 217-321 | exemption set keyed on text only | WARNING | WR-10, carried open: any `26-*.md` may repeat an exempted line |
| both source files | - | TBD / FIXME / XXX | none found | - |

## Every disclosure, carried forward

| Id | What | Classification | Re-checked here? |
|----|------|----------------|------------------|
| DI-25-01 | 2 failures in `tests/test_demo1a_demo0_byte_unchanged.py[demo_0_external_target_criteria.json]` | inherited from Phase 25, not Phase 26's | carried on the record (full suite) |
| DI-25-02 | `test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row` | inherited | carried on the record |
| DI-25-03 | 2 failures in `tests/test_lint_line_length_regression.py` | inherited | carried on the record |
| DI-26-01 | the Phase 14 fence mask hides two real headings in `14-14-SUMMARY.md` | pre-existing, Phase 14 | carried on the record |
| DI-26-02 | mutation harness baseline non-green, downstream of DI-26-01 | pre-existing | carried on the record |
| DI-26-03 | stale cardinality numbers in `demo1a_profile_ancestry.py`'s docstring | pre-existing, untested prose | carried on the record |
| DI-26-04 | `.gitattributes` pin moved a RECON-01/02 population blob; `test_no_tracked_population_path_has_moved_since_the_measurement_commit` fails | Phase 26's own required edit. The orchestrator reports a developer ruling: closes open, re-pinning rejected. The phase directory holds no verbatim ruling (human item 3). | `.gitattributes` LF and append-only re-checked; the failing test carried on the record |
| DI-26-05 | T-26-55 name drift; T-26-03 task-scoped citation | disclosed register defect | re-confirmed by the verifier's own audit |
| DI-26-06 | `test_demo0_terminal_determinism` timeouts: the inherited 180 s budget margin, measured at 178.6 s before Phase 26 | inherited; passed in the 41686f483f run | carried on the record |
| DI-26-07 | platform evidence records carry the contracted commit's committer instant | **ORCHESTRATOR DECISION, NOT a developer ruling.** Labelled that way in the module docstring, in `fixture_evidence_recorded_at_utc`'s docstring, in deferred-items.md, 26-11-PLAN, 26-11-SUMMARY, the ledger and STATE.md. The verifier found no document that calls it a ruling. `26-12-SUMMARY.md` does not mention that the regenerated goldens embed the choice (INFO). | re-checked; flagged for the developer (human item 1) |
| DI-26-08 | T-26-12 cites a test 26-08 removed | disclosed register defect | re-confirmed: absent from the tree; both replacements exist and passed |
| WR-10, IN-01, IN-03, IN-05 | review findings left open | open, and **no SUMMARY claims any of them closed**. Recorded as open only in ROADMAP.md and STATE.md, not in deferred-items.md. The scope choice is an orchestrator decision under the standing ruling. | re-checked (human item 4) |
| D26-05 | run_id derivation | **developer-ruled 2026-09-23** ("A — Digest suffix, clock prefix") | re-checked against source; not re-ruled |
| T-26-110 | threat row names no test function | **new**, undisclosed register weakness; the control exists | found by this verification |
| Registry / EMS root | caller-supplied trust inputs with no threat row | **new**, omission | found by this verification (human item 5) |
| Golden instant coincidence | pinned commit epoch equals the golden run clock | **new**, INFO | found by this verification |

Full suite at 41686f483f (orchestrator's run, carried on the record): `8 failed, 3917 passed,
1 skipped in 27844.49s`. The 8 are DI-25-01 x2, DI-25-02 x1, DI-26-04 x1, DI-26-01 and DI-26-02,
and DI-25-03 x2. None is attributed to a Phase 26 regression other than DI-26-04. That one is the
consequence of a required edit, and the developer ruling the orchestrator reports keeps it open.

## Human Verification Required

### 1. DI-26-07: which instant platform evidence records carry

**Test:** Read DI-26-07 in deferred-items.md and decide.
**Expected:** Accept the committer-instant choice, or choose one of the two listed alternatives.
**Why human:** It is an orchestrator decision, not a ruling. Either alternative changes the goldens.

### 2. PACKAGE-02: the run-root clause

**Test:** Decide whether "the run root is gitignored and off the sweep" satisfies "fixture-run
packages are written under `evidence/demo1a_runs/`".
**Expected:** Accept that reading, or reopen IN-05 as a gap (default or confine `--run-root`).
**Why human:** A contract-reading judgement. The absence of any enforcement is measured, not
inferred.

### 3. DI-26-04: record the ruling verbatim

**Test:** Supply the verbatim ruling text for deferred-items.md.
**Expected:** A dated verbatim entry.
**Why human:** Only the developer can supply the text of a ruling. An agent may not author it.

### 4. Carried-open WR-10, IN-01, IN-03, IN-05

**Test:** Acknowledge that the four stay open.
**Expected:** An acknowledgement, and optionally an entry in deferred-items.md.
**Why human:** The scope choice was an orchestrator decision.

### 5. Caller-supplied registry and EMS root

**Test:** Decide whether to register them as threats (accept or mitigate).
**Expected:** A decision.
**Why human:** Threat-model judgement.

## Gaps Summary

No must-have FAILED. Every Critical in 26-REVIEW.md (CR-01..CR-05) is closed in code and by named,
passing tests. CR-01's closure is structural, and every document says so. D3 is exactly three
pointers, the D26-05 derivation is unchanged since 26-03, and the frozen surface is byte-unchanged
at the pin.

The phase is not `passed` for three reasons:

- One must-have is UNCERTAIN: SC2's run-root clause.
- One orchestrator decision needs a developer ruling: DI-26-07.
- One reported developer ruling has no verbatim record in the phase directory: DI-26-04.

Two new, non-blocking register observations (T-26-110, and the unregistered registry/EMS-root
inputs) are recorded for the developer.

---

_Verified: 2026-09-24_
_Verifier: Claude (gsd-verifier)_
