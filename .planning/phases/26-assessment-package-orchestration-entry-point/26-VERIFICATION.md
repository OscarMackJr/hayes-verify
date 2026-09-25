---
phase: 26-assessment-package-orchestration-entry-point
verified: 2026-09-25T00:00:00Z
status: human_needed
score: 11/11 must-haves verified (0 uncertain, 0 failed)
overrides_applied: 0
re_verification:
  previous_status: human_needed
  previous_score: 10/11
  previous_report_commit: e801df0688
  gaps_closed:
    - "SC2 / PACKAGE-02 run-root clause: IN-05 gap-closed by plan 26-13 under developer ruling R26-02"
  human_items_resolved_by_ruling:
    - "DI-26-07 platform evidence instant: R26-01 'Accept commit instant (Recommended)'"
    - "PACKAGE-02 run-root reading: R26-02 'Gap-close IN-05 (Recommended)', implemented by 26-13"
    - "DI-26-04 verbatim ruling: R26-03 'Confirmed as stated'"
    - "WR-10, IN-01, IN-03, T-26-110, caller-controlled registry / EMS root: R26-04 'Carry as disclosed (Recommended)'"
  gaps_remaining: []
  regressions: []
human_verification:
  - test: "Decide the new run-output-root link residual: the run-output root itself (evidence/ or evidence/demo1a_runs/) being a junction or symlink"
    expected: "Accept it as a disclosed residual (T-26-136's local-tampering class), or gap-close it (refuse a run-output root or ancestor that is a reparse point, before sealing)."
    why_human: "Found by this re-verification and disclosed nowhere. The verifier's probe in scratch showed that a junction at the run-output root makes seal_package write the package outside that root and report success, with written=True and relative_path 'r/package.json'. The writer normalises its root with realpath, and 26-13's check is lexical by design. T-26-127 covers links under the root, not the root itself. Whether that is acceptable is a threat-model judgement."
  - test: "Confirm whether R26-04 covers three verifier items its question did not name"
    expected: "The developer confirms that 'Carry as disclosed' extends to (a) the goldens' time coincidence, (b) T-26-01/T-26-02's task-scoped citation shape, and (c) 26-12-SUMMARY's silence on DI-26-07 in the regenerated goldens. Or the developer rules on them separately."
    why_human: "R26-04's question text, verbatim in 26-CLOSE-RULINGS.md, names WR-10, IN-01, IN-03, IN-05, T-26-110 and the caller-controlled --registry / --ems-repository-root. deferred-items.md DI-26-09 nonetheless lists the golden time coincidence under the heading 'by developer ruling R26-04'. A partial ruling closes only the part ruled on (CLAUDE.md § Human checkpoints). Items (b) and (c) are in no ruling and no deferred item. All three are INFO severity. Only the developer can extend a ruling."
---

# Phase 26: Assessment Package & Orchestration Entry Point Verification Report

**Phase Goal:** A schema-valid assessment package is sealed atomically under a confined root, with the
package-writer defect classes closed by test. One stable orchestration entry point runs the whole
transaction with machine-readable JSON output and proven deterministic replay.
**Verified:** 2026-09-25, at HEAD 7c405ac928
**Status:** human_needed
**Re-verification:** Yes. The previous report (committed e801df0688) was `human_needed` at 10/11.
Since then:

- the developer's four close rulings R26-01..R26-04 were recorded verbatim in
  `26-CLOSE-RULINGS.md` (e614b2e6e0), and their effect was applied in `deferred-items.md`
  (cdb0aa1581, "Close rulings applied" and DI-26-09);
- gap-closure plan 26-13 was planned (413b262e4a) and executed (ff9ba97060, 76d0e5d0dc and
  d37b448f5c);
- tracking was updated by hand, with a ledger erratum (7c405ac928).

## What counts as a ruling here

Only `26-CLOSE-RULINGS.md` (R26-01..R26-04, 2026-09-24) and `26-DECISION-RUN-ID.md` (D26-05,
2026-09-23) are treated as developer rulings. The "Effect" paragraphs in `26-CLOSE-RULINGS.md`,
`deferred-items.md`'s "Close rulings applied" section and DI-26-09 are orchestrator records of those
rulings' effect. They were checked against the verbatim question and selection texts, and not
treated as rulings themselves. The selections, quoted verbatim:

- R26-01 "Accept commit instant (Recommended)"
- R26-02 "Gap-close IN-05 (Recommended)"
- R26-03 "Confirmed as stated", with option text "DI-26-04 closes open; the remedy is a dated
  supersession record by the baseline's next owner; re-pinning stays rejected."
- R26-04 "Carry as disclosed (Recommended)"

## Method, and what was re-checked here versus carried on the record

Re-checked in this re-verification, in the verifier's own process:

- The 26-13 source diff (`git diff 413b262e4a 7c405ac928`). It touches only
  `src/hayes_verify/demo1a_run_entrypoint.py` among source files, plus three test files.
  `RUN_OUTPUT_ROOT`, `_run_output_root` and `_run_root_segments` were read, along with the new seal
  call `seal_package(package, segments=(*segments, "package.json"), root=_run_output_root())`.
- Four test files, run one at a time, in the background, with output to files, and never
  concurrently:
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py`
    gave `48 passed, 1 skipped in 174.47s`.
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py`
    gave `13 passed in 18.16s`.
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py`
    gave `18 passed in 2.72s`.
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_aa4_run_record_sink.py`
    gave `19 passed in 0.26s`.
  - Afterwards `evidence/` is absent from the repository root and porcelain reads 265.
  - The governance file ran once more after this report was written. Its result is in the
    orchestrator hand-back.
- A probe of a run-output root that is itself a junction, written and run entirely under the
  verifier's scratch directory. Result: SEALED outside. See the new residual below.
- The frozen surface, re-run: `git diff --quiet 0e49dc43a7dc79f74b7e582b3a3f1a99187c2c9d -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml`
  exits 0.
- The goldens were last changed at 49dace57dd (26-12). 26-13 did not touch them.
- The run_id derivation (`build_input_digest`, `build_run_id` and their call site) is still
  byte-identical to 06dd636c9b (26-03 GREEN). D3 still holds exactly three `/run_manifest/`
  pointers.
- The ledger's first 39569 bytes still hash to
  `97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a`. The ledger is now 101912 bytes
  with 0 CR bytes, and `git diff --numstat e801df0688 HEAD` reads 127 added and 0 deleted, so it
  stays append-only.
- The ledger erratum, checked against the 26-13 Task 1 section's own figures (see the disclosure
  table).
- An audit of the 26-13 threat register: 13 rows, 12 `mitigate`, and every cited test function
  resolves in the tree. T-26-132 cites `tests/test_aa4_run_record_sink.py` by file, and that file
  passed.
- The tracking diff since e801df0688 in ROADMAP.md and STATE.md.

Carried forward on the record, not re-run here:

- The full suite at 7c405ac928, measured by the orchestrator: `8 failed, 3929 passed, 1 skipped in
  6084.48s`. The same 8 attributed failures as before: DI-25-01 x2, DI-25-02, DI-26-04, DI-26-01,
  DI-26-02 and DI-25-03 x2. The two DI-26-06 determinism tests passed. Porcelain was 265 and
  `evidence/` absent after the run.
- The full suite at 41686f483f, from the previous report: `8 failed, 3917 passed, 1 skipped in
  27844.49s`, with the same attribution.
- The orchestrator's probe of `_run_root_segments`. It refused a tracked path, the repository root,
  a traversal and a prefix-sibling, and accepted a path inside the root, the root itself and a
  case-variant path, writing nothing.
- The orchestrator's pre-fix and post-fix reproductions of CR-01..CR-05.
- The DI-26-06 timing measurements (178.6 s, 190.6 s, 181.2 s).
- The DI-26-05 post-execution audit of T-26-01..T-26-61.

Re-checked in the previous verification and regression-checked only in this one (their code did not
change in 26-13 beyond the seal call): the writer (34 passed at e801df0688; `demo1a_assessment_package_writer.py`
is unchanged by 26-13), CR-01's structural controls, CR-04's child-process byte test (rewritten by
26-13 and passing), and CR-05.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1: the writer seals a schema-valid package atomically under a confined root; named tests refuse path traversal, a case-variant junction escape and a symlink cycle | VERIFIED (regression) | The writer is unchanged since the previous report (34 passed at e801df0688). Its named tests: `test_a_traversal_segment_is_refused_before_any_filesystem_call`, `test_a_junction_escape_to_a_case_variant_sibling_is_refused_as_path_outside_root`, `test_a_case_variant_root_confines_a_junction_to_the_on_disk_root`, `test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check`, `test_a_symlink_cycle_is_refused_as_path_link_cycle`, `test_a_junction_cycle_is_refused_as_path_link_cycle`, `test_a_self_referential_symlink_is_refused_as_path_link_cycle`. |
| 2 | SC2: fixture-run packages are written under the gitignored `evidence/demo1a_runs/` root; one golden per scenario is committed under a non-ignored fixtures path; a named test proves the credential sweep covers the golden directory | VERIFIED (was UNCERTAIN; closed by 26-13 under R26-02) | **Run-root half.** `RUN_OUTPUT_ROOT = REPOSITORY_ROOT / "evidence" / "demo1a_runs"`. The writer is always rooted there. With no run root, the package seals at `<root>/<run_id>/package.json`. An explicit run root that does not resolve lexically to the root or below it is refused `PATH_OUTSIDE_ROOT` before the writer is called, with exit 8 unless a stage refusal governs. `--run-root` is now optional. Passed in this session: `test_a_run_without_a_run_root_seals_under_the_run_output_root_by_run_id`, `test_main_without_a_run_root_seals_under_the_run_output_root`, `test_a_run_root_outside_the_run_output_root_is_refused` (sibling, traversal and tracked-shape; each asserts nothing is created), `test_the_run_root_check_refuses_a_tracked_repository_path_without_io`, `test_a_stage_refused_run_outside_the_run_output_root_keeps_the_stage_exit_code`, `test_a_link_under_the_run_output_root_that_escapes_it_is_refused`, `test_a_run_root_inside_the_run_output_root_is_accepted` (plain and upper-cased), `test_two_same_second_default_runs_collide_and_the_second_is_refused`, and the governance file's `test_the_run_output_root_is_the_gitignored_run_root`. That last test lives in a file with no redirect, pins the shipped constant and runs `git check-ignore` on a per-run path. The real-process child test writes to the real gitignored root and cleans up; `evidence/` was absent after the run. **Golden half.** Unchanged and still VERIFIED: three tracked goldens, not ignored, 0 CR, sweep-covered. **Warning:** the root-itself-is-a-link residual (human item 1). |
| 3 | SC3: two runs over unchanged fixtures agree byte for byte except fields on an exactly pinned, non-vacuous volatile allowlist; unsorted-order RED leg | VERIFIED | `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`, `test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants` and `test_the_determinism_check_fires_against_an_unsorted_emission` passed. D3 is three pointers with a cardinality raise. |
| 4 | SC4: one stable entry point, machine-readable JSON, `cli.py` and `orchestration.py` byte-unchanged | VERIFIED | The child-process stdout byte test (rewritten by 26-13 to use the default root) passed. `test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` and the never-skipping `test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` passed. The verifier's own `git diff --quiet` exits 0. |
| 5 | SC5: replay reproduces under PACKAGE-03's rule | VERIFIED | `replay_sealed_package` now takes `run_root: Path \| None = None` and still calls `_run_pipeline`. The three replay tests passed. |
| 6 | CR-01: the pipeline runs on what the gates approved | VERIFIED (structural only, unchanged) | The signature, TypeError-by-name and recording tests passed. The CR-01 analysis below is carried forward. |
| 7 | CR-02: a planted link at a temporary name cannot redirect the write | VERIFIED (regression) | The writer is unchanged. |
| 8 | CR-03: the ledger is under the raw-byte check, and its reviewed prefix is pinned | VERIFIED | The prefix hash was re-measured and matches. The governance file passed 18. |
| 9 | CR-04: module-execution stdout is byte-identical to the sealed file | VERIFIED | The rewritten child test passed. It compares stdout with `evidence/demo1a_runs/<run_id>/package.json`. |
| 10 | CR-05: two real runs agree outside D3; no evidence record is stamped from the run clock | VERIFIED | `test_no_evidence_timestamp_is_read_from_the_run_clock` and the two-real-run test passed. |
| 11 | D3 stays exactly three pointers, and D26-05's run_id derivation is unchanged | VERIFIED | Byte-identical to 06dd636c9b. D26-05 is developer-ruled ("A — Digest suffix, clock prefix") and was not re-ruled. |

**Score:** 11/11 truths verified. None failed and none is uncertain. The status is `human_needed`
because of two new decision items, not because of any truth.

### New residual found in this re-verification: the run-output root itself as a link (WARNING)

`_run_root_segments` is lexical by design: its docstring says following links is the writer's job.
The writer's `_confined_target` normalises its **root** with `os.path.realpath`. So if
`evidence/` or `evidence/demo1a_runs/` is itself a junction or symlink, containment is checked
against the link's target. The package is then sealed outside the repository's gitignored run root,
and the result reports success.

The verifier's probe ran entirely in scratch and was cleaned up:

- It built a junction `runs -> outside` and called `_run_root_segments(runs / "r", output_root=runs)`,
  which returned `('r',)`.
- It then called `seal_package(..., segments=("r", "package.json"), root=runs)`, exactly as
  `_run_pipeline` calls it. The result was `SEALED r/package.json`, and the file was physically at
  `outside/r/package.json`.

T-26-127 covers "a junction or symlink **under** `evidence/demo1a_runs/`", not the root or its
ancestors. The same was true of the writer's root before 26-13, since it always trusted its root.
Planting such a junction needs local write access to the worktree, which is the class T-26-136
accepts (no live run, no concurrent writer). This is not classed as a failure of SC2. It is recorded
for a developer decision (human item 1), because R26-02's effect text says the plan "refuses a path
outside it".

### CR-01: what a caller can still supply (weak point 1, carried forward, status updated)

- **No observed outcome difference is claimed anywhere.** `26-09-SUMMARY.md:43`, the docstring of
  `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` and STATE.md all describe the
  proof as structural. This is unchanged.
- **The tests would go red if a disagreeing seam became suppliable.** The signature tests, the
  VAR_KEYWORD assertion on replay and the TypeError-by-name test are all unchanged and passing.
- **Recording-test limit (carried).** The recording test compares the seam's answer with the
  caller's `profile`, which is the same object the gate returns. So it cannot tell "built from the
  gate's return" apart from "built from the ungated argument".
- **What a caller can still supply:**
  - `registry` and `ems_repository_root` (`main` exposes `--registry` and `--ems-repository-root`).
    **Status changed:** carried open as disclosed under R26-04, recorded as DI-26-09.
  - Both evidence seams. The repository seam is bound to the resolved commit by D24-10, which
    T-26-93 cites. The platform seam is bound to nothing the pipeline can verify. T-26-94
    accepts forged records from a caller-constructed seam object.
  - Not the authority anchor: that is always `REPOSITORY_ROOT`, and `--repository-root` is an
    argparse usage error (WR-07).
  - `clock`, validated and reaching only D3's pointers.
  - `run_root`, which is **now confined** lexically to `evidence/demo1a_runs/` by 26-13, subject to
    the root-link residual above.

### Weak point 4: the goldens and the commit-clock pin (carried forward)

- The reproduction strip is exactly 4 pointers: D3's three plus `/run_manifest/hayes_commit`. The
  target commit binding is compared.
- The pin is scoped by `MonkeyPatch.context()` to the golden file only, and the shared builder was
  not edited.
- 26-13 added an autouse `_redirect_run_output_root` to the golden file, pointing it at `tmp_path`.
  It does not affect golden bytes: the relative path is not part of the package, and the goldens are
  unchanged since 49dace57dd.
- **Golden time coincidence (INFO).** The pinned commit epoch `1790121600` is
  `2026-09-23T00:00:00Z`, the same instant as `_FIXED_GOLDEN_INSTANT`. So the goldens alone cannot
  catch evidence stamped from the run clock, and the entry-point tests enforce CR-05. **Status
  changed:** recorded in deferred-items.md DI-26-09. But R26-04's question did not name it
  (human item 2).

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1a_assessment_package_writer.py` | confined atomic writer, 8 refusal codes | VERIFIED | unchanged by 26-13; the vocabulary is still 8 (T-26-134) |
| `src/hayes_verify/demo1a_run_entrypoint.py` | library function, `-m` surface, replay, run-output root | VERIFIED | `RUN_OUTPUT_ROOT` and `_run_root_segments` added; the seal is rooted at the run-output root |
| `tests/fixtures/demo1a/golden/phase26-*/package.json` (3) | tracked, LF, reproducible | VERIFIED | unchanged since 49dace57dd |
| `tests/test_demo1a_run_entrypoint.py` | ENTRY-01/02, PACKAGE-03, R26-02 | VERIFIED | 48 passed, 1 skipped (the root-commit skip; the non-skipping WR-11 leg passed) |
| `tests/test_demo1a_golden_package_sweep_coverage.py` | PACKAGE-02 goldens, WR-08 | VERIFIED | 13 passed |
| `tests/test_demo1a_phase26_governance.py` | governance, run-output-root pin | VERIFIED | 18 passed |
| `tests/test_aa4_run_record_sink.py` | `evidence/` never left behind | VERIFIED | 19 passed, including `test_full_suite_never_writes_the_real_evidence_root` |
| `.gitattributes` | 3 appended `-text` pins, LF | VERIFIED | `test_gitattributes_is_lf_and_extends_the_pre_phase_blob` passed |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `run_assessment` / `replay_sealed_package` | `_run_pipeline` | a direct call | WIRED | one composition |
| `_run_pipeline` | `_run_root_segments` | an explicit `run_root` only | WIRED | its refusal maps to `EXIT_SEAL_REFUSED`, and a stage exit code governs (WR-05) |
| `_run_pipeline` | `seal_package` | `root=_run_output_root()` | WIRED | the writer's confinement walk covers links under the root |
| `main` | `run_assessment` | `--run-root` optional; `None` means the default per-run directory | WIRED | |
| `main` | stdout | `sys.stdout.buffer.write(canonical_json_bytes(...))` | WIRED | CR-04 |
| golden reproduction | `_pinned_fixture_commit_clock` | a `MonkeyPatch.context()` over `readonly_proof_tests._allowlisted_git_env` | WIRED, scoped | |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Entry point, run-output root, determinism, replay, stdout bytes | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py` | 48 passed, 1 skipped | PASS |
| Goldens and sweep coverage | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py` | 13 passed | PASS |
| Governance | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py` | 18 passed | PASS |
| `evidence/` never left behind | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_aa4_run_record_sink.py` | 19 passed; `evidence/` absent afterwards | PASS |
| Frozen surface | `git diff --quiet 0e49dc43a7 -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml` | exit 0 | PASS |
| Run-output root as a junction | the verifier's scratch-only probe | sealed outside the root | WARNING (human item 1) |

### Probe Execution

Not applicable. No probe script is declared by any Phase 26 plan or SUMMARY. The junction probe above
was a verifier spot-check, not a declared probe.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| PACKAGE-01 | 26-02, 26-07, 26-08 | confined atomic seal; traversal, case-variant junction and cycle refusals | SATISFIED | truths 1, 7 |
| PACKAGE-02 | 26-05, 26-12, 26-13 | goldens tracked and sweep-covered; run output under `evidence/demo1a_runs/` | SATISFIED (was NEEDS HUMAN) | truth 2; R26-02 selected gap-closure and 26-13 delivered it; root-link residual is human item 1 |
| PACKAGE-03 | 26-04, 26-11 | byte-identical except a pinned, non-vacuous allowlist; unsorted RED leg | SATISFIED | truths 3, 10, 11 |
| ENTRY-01 | 26-03, 26-09, 26-10, 26-13 | one entry point, JSON, frozen `cli.py` and `orchestration.py` | SATISFIED | truths 4, 6, 9 |
| ENTRY-02 | 26-04, 26-13 | replay reproduces under PACKAGE-03's rule | SATISFIED | truth 5 |

No orphaned requirement.

**Tracking (weak point 8).** ROADMAP.md shows Phase 26 at 13/13, Complete, with 26-13 ticked and
attributed to R26-02. STATE.md reads 76/76 plans and 7 of 8 phases, and its `last_activity_desc`
names the rulings and 26-13. REQUIREMENTS.md is unchanged, with all five ticked. This agrees with
what was delivered. **INFO, carried:** STATE.md's `last_updated` still reads `2026-09-17`.

### Threat-register audit (weak point 5, carried forward and extended)

- The previous audit covered 125 rows, 108 of them `mitigate`. Its findings are carried unchanged:
  - T-26-55 (DI-26-05) is miscited. The real test is
    `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`.
  - T-26-03 (DI-26-05) cites a task-scoped check.
  - T-26-12 (DI-26-08) cites the removed
    `test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable`. Its
    replacements exist.
  - Every other 26-06..26-12 `mitigate` row that names a test function resolves to one in the tree.
- **T-26-110** names no test function. The control is the `%ct` leg of
  `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`. **Status changed:**
  carried open under R26-04, recorded as DI-26-09.
- **T-26-01 and T-26-02 citation shape (INFO).** They use the same task-scoped citation shape
  DI-26-05 flagged for T-26-03, but DI-26-05 does not list them. They are durably covered by
  `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded` and the raw-byte test.
  **Status unchanged:** in no ruling and no deferred item (human item 2).
- **26-13 register (new).** T-26-126..T-26-138: 13 rows, 12 `mitigate` and 1 `accept`
  (T-26-136). Every named test resolves and passed.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `src/hayes_verify/demo1a_run_entrypoint.py` | `_run_root_segments` together with the writer's realpath of its root | a run-output root that is itself a link is followed | WARNING | new residual, human item 1 |
| `src/hayes_verify/demo1a_run_entrypoint.py` | `_evidence_records_of`, `_split_conditions` | last-wins de-duplication | INFO | IN-03, carried open by R26-04 (DI-26-09) |
| `src/hayes_verify/demo1a_assessment_package_writer.py` | `_segment_is_malformed` | no NUL, trailing-dot or device-name refusal | INFO | IN-01, carried open by R26-04 (DI-26-09). A caller-supplied `--run-root` now becomes writer segments, so the "constant segment only" mitigation is narrower than before. The lexical check still confines those segments under the root. |
| `tests/test_demo1a_phase26_governance.py` | `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` | exemption set keyed on text only | WARNING | WR-10, carried open by R26-04 (DI-26-09) |
| (was) `src/hayes_verify/demo1a_run_entrypoint.py` | `--run-root` | required, unconstrained | CLOSED | IN-05, gap-closed by 26-13 under R26-02 |
| both source files | - | TBD / FIXME / XXX | none found | - |

## Every disclosure, carried forward (status updated where a ruling or plan changed it)

| Id | What | Status now | Changed since e801df0688? | Re-checked here? |
|----|------|-----------|---------------------------|------------------|
| DI-25-01 | 2 failures in `tests/test_demo1a_demo0_byte_unchanged.py[demo_0_external_target_criteria.json]` | inherited from Phase 25, not Phase 26's; still failing at 7c405ac928 | no | carried on the record (full suite) |
| DI-25-02 | `test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row` | inherited; still failing | no | carried on the record |
| DI-25-03 | 2 failures in `tests/test_lint_line_length_regression.py` | inherited; still failing | no | carried on the record |
| DI-26-01 | the Phase 14 fence mask hides two real headings in `14-14-SUMMARY.md` | pre-existing; still failing | no | carried on the record |
| DI-26-02 | mutation harness baseline non-green, downstream of DI-26-01 | pre-existing; still failing | no | carried on the record |
| DI-26-03 | stale cardinality numbers in `demo1a_profile_ancestry.py`'s docstring | pre-existing, untested prose | no | carried on the record |
| DI-26-04 | `.gitattributes` pin moved a RECON-01/02 population blob; `test_no_tracked_population_path_has_moved_since_the_measurement_commit` fails | **developer-ruled, closed open**: R26-03 "Confirmed as stated". Before R26-03 the phase directory held only agent statements of that ruling (26-06-PLAN.md:337, T-26-69) ("DI-26-04 closes open; the remedy is a dated supersession record by the baseline's next owner; re-pinning stays rejected."). The verbatim record now exists. | **yes**: the previous human item 3 is resolved | ruling text read; the failing test is carried on the record |
| DI-26-05 | T-26-55 name drift; T-26-03 task-scoped citation | disclosed register defect, open | no | re-confirmed previously; unchanged |
| DI-26-06 | `test_demo0_terminal_determinism` timeouts: the inherited 180 s budget margin, measured at 178.6 s before Phase 26 | inherited; passed at both 41686f483f and 7c405ac928 | no | carried on the record |
| DI-26-07 | platform evidence records carry the contracted commit's committer instant | **DEVELOPER-ACCEPTED**: R26-01 "Accept commit instant (Recommended)". It was an orchestrator decision, and it is no longer only one. | **yes**: the previous human item 1 is resolved | ruling text read |
| DI-26-08 | T-26-12 cites a test 26-08 removed | disclosed register defect, open | no | re-confirmed previously |
| DI-26-09 | items carried open at close under R26-04: WR-10, IN-01, IN-03, T-26-110, caller-controlled registry / EMS root, golden time coincidence | open by developer ruling ("Carry as disclosed (Recommended)"), except that the golden time coincidence is not named in R26-04's question | **new** | read against the verbatim question; misattribution flagged (human item 2) |
| WR-10 | exemption set keyed on text only | **carried open by R26-04** (DI-26-09) | **yes**: was an orchestrator scope choice | re-checked |
| IN-01 | segment check ignores Win32 name normalisation | **carried open by R26-04** (DI-26-09); see the anti-pattern note on run-root segments | **yes** | re-checked |
| IN-03 | last-wins de-duplication | **carried open by R26-04** (DI-26-09) | **yes** | re-checked |
| IN-05 | run root unconstrained | **CLOSED**: gap-closed by 26-13 under R26-02 "Gap-close IN-05 (Recommended)" | **yes**: the previous human item 2 is resolved | re-checked against code and tests |
| D26-05 | run_id derivation | developer-ruled 2026-09-23 ("A — Digest suffix, clock prefix"); not re-ruled | no | re-checked against source |
| T-26-110 | threat row names no test function | **carried open by R26-04** (DI-26-09) | **yes** | re-checked |
| Registry / EMS root | caller-supplied trust inputs with no threat row | **carried open by R26-04** (DI-26-09) | **yes**: the previous human item 5 is resolved | re-checked |
| Golden instant coincidence | pinned commit epoch equals the golden run clock | recorded in DI-26-09, but **not named in R26-04's question** | partly: recorded, but not ruled | re-checked; human item 2 |
| T-26-01 / T-26-02 citation shape | same task-scoped shape as T-26-03, not listed in DI-26-05 | INFO; in no ruling and no deferred item | no | re-checked; human item 2 |
| 26-12-SUMMARY note | 26-12-SUMMARY does not mention that the regenerated goldens embed DI-26-07's choice | INFO; the underlying choice is now developer-accepted (R26-01), and the SUMMARY's silence is in no ruling | no | carried; human item 2 |
| CR-01 recording-test limit | the recording test cannot distinguish gated from ungated profile objects | INFO, structural proof only | no | carried |
| STATE `last_updated` | reads 2026-09-17 | INFO | no | re-checked |
| Ledger erratum (7c405ac928) | 26-13 Task 1 said "nine new test functions (eleven cases)"; the erratum corrects this to eight new functions plus one rewritten function, eleven failing cases | **new**. Consistent with the ledger's own figures: entry-point file 38 to 49 collected (+11 cases from 8 functions), and 10 + 1 failures at RED. Appended, with 0 lines deleted. | **new** | re-checked |
| Run-output root as a link | a junction at `evidence/` or `evidence/demo1a_runs/` redirects the seal outside, with success reported | **new** WARNING, undisclosed | **new** | found by this re-verification (human item 1) |
| R26-01..R26-04 | the developer's close rulings | recorded verbatim in `26-CLOSE-RULINGS.md` (e614b2e6e0) | **new** | read in full |

Full suite at 7c405ac928 (the orchestrator's run, carried on the record): `8 failed, 3929 passed,
1 skipped in 6084.48s`. The failures are DI-25-01 x2, DI-25-02, DI-26-04, DI-26-01, DI-26-02 and
DI-25-03 x2. None is a Phase 26 regression other than DI-26-04, which is developer-ruled closed open
(R26-03). The previous run at 41686f483f read `8 failed, 3917 passed, 1 skipped in 27844.49s`, with
the same set.

## Human Verification Required

### 1. The run-output root itself as a link

**Test:** Decide the residual: a junction or symlink at `evidence/` or `evidence/demo1a_runs/`
makes the seal land outside the repository's run root, with success reported.
**Expected:** Accept it (T-26-136's local-tampering class, with no live run and no concurrent
writer), or gap-close it by refusing a reparse-point run-output root or ancestor before sealing.
**Why human:** It is new, and in no ruling or deferred item. It is a threat-model judgement.

### 2. Does R26-04 extend to three unnamed verifier items?

**Test:** Confirm that "Carry as disclosed" covers the golden time coincidence (already listed
under DI-26-09's R26-04 heading), T-26-01/T-26-02's citation shape, and 26-12-SUMMARY's silence on
DI-26-07. Or rule on them separately.
**Expected:** A confirmation or a ruling.
**Why human:** R26-04's verbatim question does not name them, and a partial ruling closes only the
part ruled on. All three are INFO.

## Gaps Summary

No must-have failed, and none is uncertain. Every earlier human item is resolved by a verbatim
ruling in `26-CLOSE-RULINGS.md`:

- DI-26-07 by R26-01;
- the PACKAGE-02 run-root reading by R26-02, delivered by 26-13 and verified here;
- the DI-26-04 verbatim record by R26-03;
- WR-10, IN-01, IN-03, T-26-110 and the registry / EMS root by R26-04.

Two new items still need the developer: the run-output-root link residual, found by probe, and the
scope of R26-04 over three INFO items its question did not name. Neither blocks the phase goal.

---

_Verified: 2026-09-25_
_Verifier: Claude (gsd-verifier)_
