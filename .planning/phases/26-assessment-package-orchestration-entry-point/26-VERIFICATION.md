---
phase: 26-assessment-package-orchestration-entry-point
verified: 2026-09-25T12:00:00Z
status: passed
score: 11/11 must-haves verified (0 uncertain, 0 failed)
overrides_applied: 0
re_verification:
  previous_status: human_needed
  previous_score: 11/11
  previous_report_commit: 982ac337aa
  earlier_report_commit: e801df0688
  gaps_closed:
    - "SC2 / PACKAGE-02 run-root clause: IN-05 gap-closed by plan 26-13 under developer ruling R26-02 (closed at 982ac337aa)"
    - "Run-output root link residual: gap-closed by plan 26-14 under developer ruling R26-05"
  human_items_resolved_by_ruling:
    - "DI-26-07 platform evidence instant: R26-01 'Accept commit instant (Recommended)'"
    - "PACKAGE-02 run-root reading: R26-02 'Gap-close IN-05 (Recommended)', implemented by 26-13"
    - "DI-26-04 verbatim ruling: R26-03 'Confirmed as stated'"
    - "WR-10, IN-01, IN-03, T-26-110, caller-controlled registry / EMS root: R26-04 'Carry as disclosed (Recommended)'"
    - "Run-output root itself as a link: R26-05 'Gap-close it (Recommended)', implemented by 26-14"
    - "Golden time coincidence, T-26-01/T-26-02 citation shape, 26-12-SUMMARY note: R26-06 'Carry as disclosed (Recommended)', recorded as DI-26-10"
  gaps_remaining: []
  regressions: []
---

# Phase 26: Assessment Package & Orchestration Entry Point Verification Report

**Phase Goal:** A schema-valid assessment package is sealed atomically under a confined root, with the
package-writer defect classes closed by test. One stable orchestration entry point runs the whole
transaction with machine-readable JSON output and proven deterministic replay.
**Verified:** 2026-09-25, at HEAD 371791fb07
**Status:** passed
**Re-verification:** Yes, the second. There have been three reports:

| Report | Commit | Status | Score |
|--------|--------|--------|-------|
| Initial | e801df0688 | `human_needed` | 10/11 |
| First re-verification | 982ac337aa | `human_needed` | 11/11, with two new decision items |
| This report | - | `passed` | 11/11 |

Since 982ac337aa:

- the developer's rulings R26-05 and R26-06 were recorded verbatim in `26-CLOSE-RULINGS.md` §
  "Second round" (committed alone, 2b6e33d6ec);
- `deferred-items.md` corrected DI-26-09's scope and recorded DI-26-10 (d26101892a);
- gap-closure plan 26-14 was planned (80f68123da) and executed (28d606be5e, d45ccb5246 and
  f45826b6cf);
- tracking was updated by hand (371791fb07).

## What counts as a ruling here

Only `26-CLOSE-RULINGS.md` (R26-01..R26-06, 2026-09-24 and 2026-09-25) and
`26-DECISION-RUN-ID.md` (D26-05, 2026-09-23) are treated as developer rulings. The "Effect"
paragraphs, `deferred-items.md`'s "Close rulings applied" section, the DI-26-09 correction note and
DI-26-10 are orchestrator records of those rulings' effect. Each was checked against the verbatim
question, option and selection texts, and none was treated as a ruling itself.

The selections, quoted verbatim:

- R26-01 "Accept commit instant (Recommended)"
- R26-02 "Gap-close IN-05 (Recommended)"
- R26-03 "Confirmed as stated", with option text "DI-26-04 closes open; the remedy is a dated
  supersession record by the baseline's next owner; re-pinning stays rejected."
- R26-04 "Carry as disclosed (Recommended)"
- R26-05 "Gap-close it (Recommended)", with option text "One small plan: refuse unless the
  run-output root and its ancestors resolve to themselves (no link), RED-first, reusing
  PATH_OUTSIDE_ROOT with exit 8. Then close the phase."
- R26-06 "Carry as disclosed (Recommended)", with option text "Record all three as open, as
  information, under this new ruling. The R26-04 heading is corrected so it names only what R26-04
  covered."

**The corrected scope matches the rulings.** R26-06's question names items (a), (b) and (c)
explicitly and says that (a) had been filed under R26-04 in error. DI-26-09 now lists only what
R26-04's question named: WR-10, IN-01, IN-03, T-26-110 and the registry / EMS root. IN-05 is
excluded, because R26-02 gap-closed it. DI-26-10 lists (a), (b) and (c) under R26-06. Both previous
human items are therefore resolved by verbatim rulings.

## Method, and what was re-checked here versus carried on the record

Re-checked in this re-verification, in the verifier's own process:

- The 26-14 source diff (`git diff 80f68123da 371791fb07`). It touches only
  `src/hayes_verify/demo1a_run_entrypoint.py` and `tests/test_demo1a_run_entrypoint.py`.
  - `_require_unlinked_output_root` walks `abspath(output_root)` and every ancestor up to the drive
    root, skipping components that do not exist.
  - It refuses `PATH_OUTSIDE_ROOT` on `os.path.islink`, on the junction reparse tag `0xA0000003`, on
    a `realpath` that differs from the `abspath` under `normcase`, or on an `lstat` failure.
  - It is the first statement inside `_run_pipeline`'s seal `try`. So its refusal maps to
    `EXIT_SEAL_REFUSED`, a stage exit code still governs, and nothing is written.
- Three test files, run one at a time, in the background, with output to files, and never
  concurrently:
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py`
    gave `60 passed, 1 skipped in 265.85s` (61 collected, up from 49).
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py`
    gave `18 passed in 3.63s`.
  - `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_aa4_run_record_sink.py`
    gave `19 passed in 0.23s`.
  - Afterwards `evidence/` is absent from the repository root and porcelain reads 265.
  - The governance file ran once more after this report was written. Its result is in the
    orchestrator hand-back.
- **The earlier scratch probe, reproduced against 26-14.** Every link was created only under the
  verifier's `scratchpad/verify26/` directory, never at or above the real `evidence/`. The probe
  mirrors `_run_pipeline`'s seal block exactly: `_require_unlinked_output_root`, then
  `_run_root_segments` or `(run_id,)`, then `seal_package(..., root=output_root)`.
  - The earlier case, a run-output root that is itself a junction to an outside folder:
    `REFUSED PATH_OUTSIDE_ROOT` for both an explicit run root and the default. Nothing was written
    in the outside folder. At 982ac337aa this case was `SEALED r/package.json` outside the root.
  - An ancestor (`evidence/`) that is a junction: `REFUSED PATH_OUTSIDE_ROOT`. Nothing was written
    through the link; the only entry under the outside folder is the directory the probe itself
    pre-created.
  - A plain run-output root that does not exist yet (the positive control):
    `SEALED RUN-probe/package.json`, with the parents created as real directories.
  - Every link was removed and the scratch tree deleted. Porcelain reads 265 afterwards.
- Regression invariants, re-run:
  - `git diff --quiet 0e49dc43a7dc79f74b7e582b3a3f1a99187c2c9d -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml`
    exits 0.
  - The goldens are unchanged since 49dace57dd.
  - The writer, the golden test file and the governance test file are byte-unchanged since
    982ac337aa.
  - The run_id derivation (`build_input_digest`, `build_run_id` and their call site) is
    byte-identical to 06dd636c9b.
  - D3 holds exactly three `/run_manifest/` pointers.
- The ledger:
  - its first 39569 bytes still hash to `97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a`;
  - it is 110537 bytes with 0 CR bytes;
  - `git diff --numstat 982ac337aa HEAD` reads 133 added and 0 deleted, so it stays append-only;
  - its 26-14 Task 1 figures are consistent: 49 to 61 collected, and 10 failed at RED, with the two
    `test_a_plain_run_output_root_still_seals` positive controls passing.
- An audit of the 26-14 threat register: 12 rows, 10 `mitigate` and 2 `accept` (T-26-145 and
  T-26-146, each with a rationale). Every cited test function resolves in the tree. T-26-147 and
  T-26-149 also cite test files by name; both files exist.
- `26-CLOSE-RULINGS.md` holds 0 CR bytes. The `deferred-items.md` diff since 982ac337aa is 29 added
  and 3 deleted; the 3 deleted lines are the DI-26-09 golden-coincidence entry, replaced by a
  correction note.
- The tracking diff since 982ac337aa in ROADMAP.md and STATE.md.

Carried forward on the record, not re-run here:

- The full suite at 371791fb07, measured by the orchestrator: `8 failed, 3941 passed, 1 skipped in
  6692.48s`, with the same 8 attributed failures. Porcelain was 265 and `evidence/` absent
  afterwards.
- The full suite at 7c405ac928: `8 failed, 3929 passed, 1 skipped in 6084.48s`.
- The full suite at 41686f483f: `8 failed, 3917 passed, 1 skipped in 27844.49s`.
- All three runs had the same attribution: DI-25-01 x2, DI-25-02, DI-26-04, DI-26-01, DI-26-02 and
  DI-25-03 x2.
- The orchestrator's probe of `_require_unlinked_output_root` with scratchpad junctions. The
  verifier's own probe above agrees with it.
- The orchestrator's probe of `_run_root_segments`. It refused a tracked path, the repository root,
  a traversal and a prefix-sibling, and accepted a path inside the root, the root itself and a
  case-variant path.
- The orchestrator's pre-fix and post-fix reproductions of CR-01..CR-05.
- The DI-26-06 timing measurements (178.6 s, 190.6 s, 181.2 s).
- The DI-26-05 post-execution audit of T-26-01..T-26-61.

Regression-checked only, because their bytes are unchanged since 982ac337aa:

- the writer (34 passed at e801df0688);
- the golden test file (13 passed at 982ac337aa);
- CR-01's structural controls, CR-02, and CR-05 (whose tests are in the entry-point file, which
  passed).

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1: the writer seals a schema-valid package atomically under a confined root; named tests refuse path traversal, a case-variant junction escape and a symlink cycle | VERIFIED (regression) | The writer is byte-unchanged since 982ac337aa (34 passed at e801df0688). Its named tests: `test_a_traversal_segment_is_refused_before_any_filesystem_call`, `test_a_junction_escape_to_a_case_variant_sibling_is_refused_as_path_outside_root`, `test_a_case_variant_root_confines_a_junction_to_the_on_disk_root`, `test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check`, `test_a_symlink_cycle_is_refused_as_path_link_cycle`, `test_a_junction_cycle_is_refused_as_path_link_cycle`, `test_a_self_referential_symlink_is_refused_as_path_link_cycle`. |
| 2 | SC2: fixture-run packages are written under the gitignored `evidence/demo1a_runs/` root; one golden per scenario is committed under a non-ignored fixtures path; a named test proves the credential sweep covers the golden directory | VERIFIED (UNCERTAIN at e801df0688; closed by 26-13 under R26-02; root-link residual closed by 26-14 under R26-05) | **Run-root half.** 26-13's `RUN_OUTPUT_ROOT`, the default `<root>/<run_id>/package.json`, and the lexical refusal of an outside run root, all unchanged. 26-14 adds the refusal of a linked root or ancestor. Passed in this session: every 26-13 test, plus `test_a_linked_run_output_root_is_refused` (junction and symlink, each with a default and an explicit run root), `test_a_run_output_root_under_a_linked_ancestor_is_refused` (junction and symlink), `test_a_stage_refused_run_under_a_linked_run_output_root_keeps_the_stage_exit_code`, `test_main_under_a_linked_run_output_root_refuses_and_prints_nothing`, `test_replay_under_a_linked_run_output_root_is_refused`, `test_the_output_root_link_check_refuses_without_writing`, and `test_a_plain_run_output_root_still_seals` (existing and absent). The governance file's `test_the_run_output_root_is_the_gitignored_run_root` also passed. The verifier's scratch reproduction now refuses (see Method). **Golden half.** Unchanged and VERIFIED. |
| 3 | SC3: two runs over unchanged fixtures agree byte for byte except fields on an exactly pinned, non-vacuous volatile allowlist; unsorted-order RED leg | VERIFIED | `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`, `test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants` and `test_the_determinism_check_fires_against_an_unsorted_emission` passed. D3 is three pointers. |
| 4 | SC4: one stable entry point, machine-readable JSON, `cli.py` and `orchestration.py` byte-unchanged | VERIFIED | The child-process stdout byte test passed, and `evidence/` was absent afterwards. `test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` and the never-skipping `test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` passed. The verifier's `git diff --quiet` exits 0. |
| 5 | SC5: replay reproduces under PACKAGE-03's rule | VERIFIED | The replay tests passed. Replay under a linked root is now refused (`test_replay_under_a_linked_run_output_root_is_refused`). |
| 6 | CR-01: the pipeline runs on what the gates approved | VERIFIED (structural only, unchanged) | The signature, TypeError-by-name and recording tests passed. |
| 7 | CR-02: a planted link at a temporary name cannot redirect the write | VERIFIED (regression) | The writer is unchanged. |
| 8 | CR-03: the ledger is under the raw-byte check, and its reviewed prefix is pinned | VERIFIED | The prefix hash was re-measured and matches; the governance file passed 18. |
| 9 | CR-04: module-execution stdout is byte-identical to the sealed file | VERIFIED | The child test passed. |
| 10 | CR-05: two real runs agree outside D3; no evidence record is stamped from the run clock | VERIFIED | `test_no_evidence_timestamp_is_read_from_the_run_clock` and the two-real-run test passed. |
| 11 | D3 stays exactly three pointers, and D26-05's run_id derivation is unchanged | VERIFIED | Byte-identical to 06dd636c9b. D26-05 is developer-ruled ("A — Digest suffix, clock prefix") and was not re-ruled. |

**Score:** 11/11 truths verified. None failed and none is uncertain. There are no open human items.

### The run-output root link residual (WARNING at 982ac337aa; now CLOSED by 26-14 under R26-05)

**The finding, carried from 982ac337aa.** `_run_root_segments` is lexical by design, and the
writer's `_confined_target` normalises its root with `os.path.realpath`. So a junction at
`evidence/` or `evidence/demo1a_runs/` sealed a package outside the repository's run root and
reported success. The earlier scratch probe:

- built a junction `runs -> outside`;
- found that `_run_root_segments(runs / "r", output_root=runs)` returned `('r',)`;
- found that `seal_package(..., segments=("r", "package.json"), root=runs)` returned
  `SEALED r/package.json`, with the file physically at `outside/r/package.json`.

T-26-127 covered links **under** the root only. Planting such a junction needs local write access,
which is T-26-136's class.

**Closure.** R26-05 selected "Gap-close it (Recommended)", and 26-14 implemented it:

- `_require_unlinked_output_root` runs before segmenting and sealing, on every run (default,
  explicit and replay).
- The verifier's reproduction now returns `REFUSED PATH_OUTSIDE_ROOT`, with nothing written outside,
  for the root-is-junction case and for the ancestor-is-junction case.
- T-26-139..T-26-143 name the enforcing tests, all of which passed.

**Residuals after closure. Both are disclosed `accept` rows with a rationale, so neither is a new
human item:**

- **T-26-145.** A component swapped for a link between the check and the writer's create is
  T-26-136's lineage. It is disclosed in every package as
  `PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED`. R26-05's question itself places this class as
  local tampering.
- **T-26-146.** A legitimate root reached through an 8.3 short name or a `subst` drive is refused.
  This fails closed and never writes outside.

**INFO (new, verifier observation).** The guard lives in the entry point, not in the writer.
`seal_package` still trusts its `root` argument. Today `_run_pipeline` is its only caller in `src/`
(verified by grep), so every package this phase seals is covered. A future direct caller of
`seal_package` would not inherit the guard.

### CR-01: what a caller can still supply (weak point 1, carried forward)

- **No observed outcome difference is claimed anywhere.** `26-09-SUMMARY.md:43`, the docstring of
  `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` and STATE.md all describe the
  proof as structural. This is unchanged.
- **The tests would go red if a disagreeing seam became suppliable.** The signature tests, the
  VAR_KEYWORD assertion on replay and the TypeError-by-name test are unchanged and passing.
- **Recording-test limit (carried).** The recording test compares the seam's answer with the
  caller's `profile`, which is the same object the gate returns. So it cannot tell "built from the
  gate's return" apart from "built from the ungated argument".
- **What a caller can still supply:**
  - `registry` and `ems_repository_root` (`main` exposes `--registry` and `--ems-repository-root`).
    Carried open under R26-04, recorded as DI-26-09.
  - Both evidence seams. The repository seam is bound to the resolved commit by D24-10, which
    T-26-93 cites. The platform seam is bound to nothing the pipeline can verify. T-26-94 accepts
    forged records from a caller-constructed seam object.
  - Not the authority anchor: that is always `REPOSITORY_ROOT`, and `--repository-root` is an
    argparse usage error (WR-07).
  - `clock`, validated and reaching only D3's pointers.
  - `run_root`, confined lexically to `evidence/demo1a_runs/` by 26-13. **Status changed:** the
    root-link residual is now closed by 26-14.

### Weak point 4: the goldens and the commit-clock pin (carried forward)

- The reproduction strip is exactly 4 pointers: D3's three plus `/run_manifest/hayes_commit`. The
  target commit binding is compared.
- The pin is scoped by `MonkeyPatch.context()` to the golden file only, and the shared builder was
  not edited.
- 26-13's autouse `_redirect_run_output_root` points the golden file at `tmp_path`. The goldens are
  unchanged since 49dace57dd.
- **Golden time coincidence (INFO).** The pinned commit epoch `1790121600` is
  `2026-09-23T00:00:00Z`, the same instant as `_FIXED_GOLDEN_INSTANT`. So the goldens alone cannot
  catch evidence stamped from the run clock, and the entry-point tests enforce CR-05. **Status
  changed:** carried open by R26-06, recorded as DI-26-10 (a). DI-26-09's R26-04 listing of it was
  removed, with an orchestrator correction note.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1a_assessment_package_writer.py` | confined atomic writer, 8 refusal codes | VERIFIED | unchanged by 26-13 and 26-14; the vocabulary is still 8 (T-26-134, T-26-148) |
| `src/hayes_verify/demo1a_run_entrypoint.py` | library function, `-m` surface, replay, run-output root, unlinked-root guard | VERIFIED | `RUN_OUTPUT_ROOT` and `_run_root_segments` (26-13); `_require_unlinked_output_root` (26-14), called first in the seal `try` |
| `tests/fixtures/demo1a/golden/phase26-*/package.json` (3) | tracked, LF, reproducible | VERIFIED | unchanged since 49dace57dd |
| `tests/test_demo1a_run_entrypoint.py` | ENTRY-01/02, PACKAGE-03, R26-02, R26-05 | VERIFIED | 60 passed, 1 skipped (the root-commit skip; the non-skipping WR-11 leg passed) |
| `tests/test_demo1a_golden_package_sweep_coverage.py` | PACKAGE-02 goldens, WR-08 | VERIFIED (regression) | byte-unchanged since 982ac337aa, where it gave 13 passed |
| `tests/test_demo1a_phase26_governance.py` | governance, run-output-root pin | VERIFIED | 18 passed |
| `tests/test_aa4_run_record_sink.py` | `evidence/` never left behind | VERIFIED | 19 passed, including `test_full_suite_never_writes_the_real_evidence_root` |
| `.gitattributes` | 3 appended `-text` pins, LF | VERIFIED | `test_gitattributes_is_lf_and_extends_the_pre_phase_blob` passed |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `run_assessment` / `replay_sealed_package` | `_run_pipeline` | a direct call | WIRED | one composition |
| `_run_pipeline` | `_require_unlinked_output_root` | first statement in the seal `try` | WIRED | 26-14; its refusal maps to `EXIT_SEAL_REFUSED`, and a stage exit code governs (WR-05) |
| `_run_pipeline` | `_run_root_segments` | an explicit `run_root` only | WIRED | 26-13 |
| `_run_pipeline` | `seal_package` | `root=_run_output_root()` | WIRED | the writer's confinement walk covers links under the root |
| `main` | `run_assessment` | `--run-root` optional | WIRED | a linked-root refusal prints nothing to stdout (T-26-142) |
| `main` | stdout | `sys.stdout.buffer.write(canonical_json_bytes(...))` | WIRED | CR-04 |
| golden reproduction | `_pinned_fixture_commit_clock` | a `MonkeyPatch.context()` over `readonly_proof_tests._allowlisted_git_env` | WIRED, scoped | |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Entry point, run-output root, linked-root refusal, determinism, replay, stdout bytes | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py` | 60 passed, 1 skipped | PASS |
| Governance | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py` | 18 passed | PASS |
| `evidence/` never left behind | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_aa4_run_record_sink.py` | 19 passed; `evidence/` absent afterwards | PASS |
| Frozen surface | `git diff --quiet 0e49dc43a7 -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml` | exit 0 | PASS |
| Run-output root as a junction (scratch reproduction) | the verifier's scratch-only probe | REFUSED `PATH_OUTSIDE_ROOT`, with nothing written outside (was SEALED outside at 982ac337aa) | PASS |
| Ancestor as a junction (scratch) | the same probe | REFUSED `PATH_OUTSIDE_ROOT` | PASS |
| Plain, absent root (scratch, positive control) | the same probe | SEALED | PASS |

### Probe Execution

Not applicable. No probe script is declared by any Phase 26 plan or SUMMARY. The junction probes
above are verifier spot-checks.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| PACKAGE-01 | 26-02, 26-07, 26-08 | confined atomic seal; traversal, case-variant junction and cycle refusals | SATISFIED | truths 1, 7 |
| PACKAGE-02 | 26-05, 26-12, 26-13, 26-14 | goldens tracked and sweep-covered; run output under `evidence/demo1a_runs/` | SATISFIED (NEEDS HUMAN at e801df0688) | truth 2; R26-02 via 26-13, R26-05 via 26-14 |
| PACKAGE-03 | 26-04, 26-11 | byte-identical except a pinned, non-vacuous allowlist; unsorted RED leg | SATISFIED | truths 3, 10, 11 |
| ENTRY-01 | 26-03, 26-09, 26-10, 26-13, 26-14 | one entry point, JSON, frozen `cli.py` and `orchestration.py` | SATISFIED | truths 4, 6, 9 |
| ENTRY-02 | 26-04, 26-13, 26-14 | replay reproduces under PACKAGE-03's rule | SATISFIED | truth 5 |

No orphaned requirement.

**Tracking (weak point 8).**

- ROADMAP.md shows Phase 26 at 14/14, Complete, 2026-09-25, with 26-14 ticked and attributed to
  R26-05.
- STATE.md reads 77/77 plans and names R26-01..06 and 26-14.
- REQUIREMENTS.md is unchanged, with all five ticked.

This agrees with what was delivered. STATE.md's `last_activity_desc` still says "a final
re-verification remaining", which this report now supplies. **INFO, carried:** STATE.md's
`last_updated` still reads `2026-09-17`.

### Threat-register audit (weak point 5, carried forward and extended)

- **Earlier audits (125 rows through 26-12, plus 13 rows for 26-13).** Their findings are carried
  unchanged:
  - T-26-55 (DI-26-05) is miscited. The real test is
    `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`.
  - T-26-03 (DI-26-05) cites a task-scoped check.
  - T-26-12 (DI-26-08) cites the removed
    `test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable`. Its
    replacements exist.
  - Every other named test resolves to one in the tree.
- **T-26-110** names no test function. The control is the `%ct` leg of
  `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`. Carried open under
  R26-04 (DI-26-09).
- **T-26-01 and T-26-02 citation shape (INFO).** They use the same task-scoped shape DI-26-05
  flagged for T-26-03. They are durably covered by
  `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded` and the raw-byte test.
  **Status changed:** carried open by R26-06 (DI-26-10 (b)).
- **26-13 register.** T-26-126..T-26-138 all resolve. T-26-132 cites
  `tests/test_aa4_run_record_sink.py` by file, and that file passed again (19 passed).
- **26-14 register (new).** T-26-139..T-26-149: 12 rows, 10 `mitigate` and 2 `accept` (T-26-145
  and T-26-146, both with a rationale). Every named test resolves and passed.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `src/hayes_verify/demo1a_run_entrypoint.py` | `_run_root_segments` together with the writer's realpath of its root | a run-output root that was itself a link was followed | CLOSED | the root-link residual, gap-closed by 26-14 under R26-05 |
| `src/hayes_verify/demo1a_assessment_package_writer.py` | `seal_package` | trusts its `root`; the unlinked-root guard is in the entry point | INFO | new observation; `_run_pipeline` is the only `src/` caller |
| `src/hayes_verify/demo1a_run_entrypoint.py` | `_evidence_records_of`, `_split_conditions` | last-wins de-duplication | INFO | IN-03, carried open by R26-04 (DI-26-09) |
| `src/hayes_verify/demo1a_assessment_package_writer.py` | `_segment_is_malformed` | no NUL, trailing-dot or device-name refusal | INFO | IN-01, carried open by R26-04 (DI-26-09). A caller-supplied `--run-root` becomes writer segments, which the lexical check confines under the root. |
| `tests/test_demo1a_phase26_governance.py` | `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` | exemption set keyed on text only | WARNING | WR-10, carried open by R26-04 (DI-26-09) |
| (was) `src/hayes_verify/demo1a_run_entrypoint.py` | `--run-root` | required, unconstrained | CLOSED | IN-05, gap-closed by 26-13 under R26-02 |
| both source files | - | TBD / FIXME / XXX | none found | - |

## Every disclosure, carried forward (status updated where a ruling or plan changed it)

| Id | What | Status now | Changed since 982ac337aa? | Re-checked here? |
|----|------|-----------|---------------------------|------------------|
| DI-25-01 | 2 failures in `tests/test_demo1a_demo0_byte_unchanged.py[demo_0_external_target_criteria.json]` | inherited from Phase 25, not Phase 26's; still failing at 371791fb07 | no | carried on the record (full suite) |
| DI-25-02 | `test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row` | inherited; still failing | no | carried on the record |
| DI-25-03 | 2 failures in `tests/test_lint_line_length_regression.py` | inherited; still failing | no | carried on the record |
| DI-26-01 | the Phase 14 fence mask hides two real headings in `14-14-SUMMARY.md` | pre-existing; still failing | no | carried on the record |
| DI-26-02 | mutation harness baseline non-green, downstream of DI-26-01 | pre-existing; still failing | no | carried on the record |
| DI-26-03 | stale cardinality numbers in `demo1a_profile_ancestry.py`'s docstring | pre-existing, untested prose | no | carried on the record |
| DI-26-04 | `.gitattributes` pin moved a RECON-01/02 population blob; `test_no_tracked_population_path_has_moved_since_the_measurement_commit` fails | developer-ruled, closed open: R26-03 "Confirmed as stated" ("DI-26-04 closes open; the remedy is a dated supersession record by the baseline's next owner; re-pinning stays rejected."). Before R26-03 the phase directory held only agent statements of the ruling (26-06-PLAN.md:337, T-26-69). | no (changed at 982ac337aa) | the failing test is carried on the record |
| DI-26-05 | T-26-55 name drift; T-26-03 task-scoped citation | disclosed register defect, open | no | unchanged |
| DI-26-06 | `test_demo0_terminal_determinism` timeouts: the inherited 180 s budget margin, measured at 178.6 s before Phase 26 | inherited; passed at 41686f483f, 7c405ac928 and 371791fb07 | no | carried on the record |
| DI-26-07 | platform evidence records carry the contracted commit's committer instant | DEVELOPER-ACCEPTED: R26-01 "Accept commit instant (Recommended)". It had been an orchestrator decision. | no (changed at 982ac337aa) | ruling text read |
| DI-26-08 | T-26-12 cites a test 26-08 removed | disclosed register defect, open | no | unchanged |
| DI-26-09 | items carried open under R26-04: WR-10, IN-01, IN-03, T-26-110, caller-controlled registry / EMS root | open by developer ruling ("Carry as disclosed (Recommended)"). **Scope corrected:** the golden time coincidence was removed, with an orchestrator correction note, and it now matches R26-04's question exactly. | **yes**: the misattribution the verifier flagged at 982ac337aa is corrected | re-checked against the verbatim question |
| DI-26-10 | items carried open under R26-06: (a) the golden time coincidence, (b) the T-26-01/T-26-02 citation shape, (c) the 26-12-SUMMARY note | open by developer ruling R26-06 ("Carry as disclosed (Recommended)") | **new** | re-checked against the verbatim question |
| WR-10 | exemption set keyed on text only | carried open by R26-04 (DI-26-09) | no | re-checked |
| IN-01 | segment check ignores Win32 name normalisation | carried open by R26-04 (DI-26-09) | no | re-checked |
| IN-03 | last-wins de-duplication | carried open by R26-04 (DI-26-09) | no | re-checked |
| IN-05 | run root unconstrained | CLOSED: gap-closed by 26-13 under R26-02 "Gap-close IN-05 (Recommended)" | no (changed at 982ac337aa) | 26-13 tests passed again |
| D26-05 | run_id derivation | developer-ruled 2026-09-23 ("A — Digest suffix, clock prefix"); not re-ruled | no | re-checked against source |
| T-26-110 | threat row names no test function | carried open by R26-04 (DI-26-09) | no | re-checked |
| Registry / EMS root | caller-supplied trust inputs with no threat row | carried open by R26-04 (DI-26-09) | no | re-checked |
| Golden instant coincidence | pinned commit epoch equals the golden run clock | carried open by R26-06, recorded as DI-26-10 (a) | **yes**: was recorded under R26-04 without being named by it | re-checked |
| T-26-01 / T-26-02 citation shape | same task-scoped shape as T-26-03, not listed in DI-26-05 | INFO; carried open by R26-06, recorded as DI-26-10 (b) | **yes**: was in no ruling and no deferred item | re-checked |
| 26-12-SUMMARY note | 26-12-SUMMARY does not mention that the regenerated goldens embed DI-26-07's choice | INFO; carried open by R26-06, recorded as DI-26-10 (c). The underlying choice is developer-accepted (R26-01). | **yes**: was in no ruling and no deferred item | re-checked |
| CR-01 recording-test limit | the recording test cannot distinguish gated from ungated profile objects | INFO, structural proof only | no | carried |
| STATE `last_updated` | reads 2026-09-17 | INFO | no | re-checked |
| Ledger erratum (7c405ac928) | 26-13 Task 1 said "nine new test functions (eleven cases)"; the erratum corrects this to eight new functions plus one rewritten function, eleven failing cases | consistent with the ledger's own figures (38 to 49 collected; 10 + 1 failures at RED); appended, with 0 lines deleted | no | re-checked at 982ac337aa; the ledger is still append-only |
| Run-output root as a link | a junction at `evidence/` or `evidence/demo1a_runs/` redirected the seal outside, with success reported | **CLOSED**: gap-closed by 26-14 under R26-05 "Gap-close it (Recommended)". The verifier's scratch reproduction now refuses `PATH_OUTSIDE_ROOT`. Residuals T-26-145 and T-26-146 are accepted with a rationale. | **yes** | reproduced in scratch |
| Guard location (new) | `_require_unlinked_output_root` lives in the entry point; `seal_package` still trusts its root | INFO; the only `src/` caller is guarded | **new** | found by this re-verification |
| deferred-items.md in-place correction (new) | DI-26-09's correction removed 3 lines of an earlier item, replaced by a correction note | INFO; disclosed by the note itself | **new** | measured (29 added, 3 deleted) |
| R26-01..R26-04 | the developer's first-round close rulings | recorded verbatim in `26-CLOSE-RULINGS.md` (e614b2e6e0) | no | read |
| R26-05, R26-06 | the developer's second-round close rulings | recorded verbatim in `26-CLOSE-RULINGS.md` § "Second round" (2b6e33d6ec) | **new** | read in full |

Full suite at 371791fb07 (the orchestrator's run, carried on the record): `8 failed, 3941 passed,
1 skipped in 6692.48s`. The failures are DI-25-01 x2, DI-25-02, DI-26-04, DI-26-01, DI-26-02 and
DI-25-03 x2. None is a Phase 26 regression other than DI-26-04, which is developer-ruled closed open
(R26-03). Earlier runs: 7c405ac928 read `8 failed, 3929 passed, 1 skipped in 6084.48s`, and
41686f483f read `8 failed, 3917 passed, 1 skipped in 27844.49s`, both with the same set.

## Human Verification Required

None. Both items from 982ac337aa are resolved by verbatim rulings in `26-CLOSE-RULINGS.md`:

1. The run-output root itself as a link: R26-05 "Gap-close it (Recommended)", implemented by 26-14
   and reproduced as refused here.
2. The three items R26-04 did not name: R26-06 "Carry as disclosed (Recommended)", recorded as
   DI-26-10. DI-26-09's scope is corrected to match R26-04's question.

The two new observations in this report (the guard's location, and the in-place correction of
`deferred-items.md`) are INFO. Neither affects a must-have or needs a decision.

## Gaps Summary

None. All 11 must-haves are verified. PACKAGE-01..03 and ENTRY-01..02 are satisfied. Every Critical
in 26-REVIEW.md is closed by named, passing tests. IN-05 and the run-output root link residual are
gap-closed under developer rulings R26-02 and R26-05. Every open item is carried by a verbatim
developer ruling:

- DI-26-04 by R26-03;
- DI-26-07 by R26-01;
- DI-26-09 by R26-04;
- DI-26-10 by R26-06.

The inherited DI-25-0x and DI-26-01/02/03/05/06/08 disclosures are carried on the record.

---

_Verified: 2026-09-25_
_Verifier: Claude (gsd-verifier)_
