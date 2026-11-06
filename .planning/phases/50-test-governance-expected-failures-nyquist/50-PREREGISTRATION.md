# Phase 50 -- pre-registered ground truth

Written by the planner on 2026-11-05, before any `tests/`, `scripts/` or planning-record edit of
Phase 50, for the orchestrator to commit with the plan files. Each figure below was measured by the
read-only research at HEAD `356174b047` and is cited to its `50-RESEARCH.md` line. The planner then
re-measured the cheap figures at HEAD `cf519f5e0b` with `./.venv/Scripts/python.exe` and the
research's own scripts (`floor50.py`, `crlf50.py`, `nyq50.py` in the session scratchpad's
`50-research/`). Between those two commits `git diff --quiet 356174b047 cf519f5e0b -- src schemas
tests scripts` exits 0, and every re-measured figure agrees.

This record rules on nothing. An executor re-measures the figures its plan names and compares
them with this record. It never derives a figure and then confirms it. A figure that differs is a
stop (template rule 14), which is reported to the orchestrator and never absorbed.

## Worktree

| Figure | Value | Source |
|---|---|---|
| Porcelain `git status --porcelain \| wc -l` (`N0`), with the plan files committed | `268` | `50-RESEARCH.md:674`; planner re-measured `268` at `cf519f5e0b` |
| `sha256sum CLAUDE.md` | `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2` | `50-RESEARCH.md:675` (prefix); planner re-measured in full |
| `git status --porcelain -- CLAUDE.md tests/demo3_run_request_draft.py` | both ` M` | `50-RESEARCH.md:304`; planner re-measured |
| venv interpreter | 3.12.10; `hayes_verify` resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` | `50-RESEARCH.md:298`, `:332` |
| pytest | 8.4.2, always `-p tests.aa4_suite_netblock`, never `--basetemp` | `50-RESEARCH.md:333` |
| `core.autocrlf` | `false` | `50-RESEARCH.md:334`, `:649` |

## A. The 13 expected ids (HXF-01; prior measurement, made before the EMS bracket)

One background run of the 13 node ids (`-p tests.aa4_suite_netblock -rA -q`) at HEAD `356174b047`
gave **`13 failed in 1137.64s (0:18:57)`**, EXIT 1 (`50-RESEARCH.md:587`). The observed first
failure of each id is in `50-RESEARCH.md:589-603`. This run was made by research before EMS record
#1 (R50-05). It is a prior measurement for comparison only, and plan 50-01's own run is not
replaced by it (`50-RESEARCH.md:605`).

| # | Node | Cluster (D50-03) | Observed first failure (research) |
|---|---|---|---|
| 1 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | DEMO-1A certification | `evidence/demo1a_runs` exists (`:591`) |
| 2 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | DEMO-1A certification | `(REPO_ROOT / 'evidence').exists()` is True (`:592`) |
| 3 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | DEMO-1A certification | same as #2 (`:593`) |
| 4 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | reflog | `assert None is not None` (`:594`) |
| 5 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | reflog | `assert False is True` (`:595`) |
| 6 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | reflog | "the reflog line carries no identity segment" (`:596`) |
| 7 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | reflog | bytes differ, "At index 4381 diff: b'f' != b't'" (`:597`) |
| 8 | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` | fence-mask | `14-14-SUMMARY.md :: 118` and `:: 124` hidden (`:598`) |
| 9 | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | fence-mask | unmutated baseline not green, because of #8 (`:599`) |
| 10 | `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` | S13 timeouts | `subprocess.TimeoutExpired` on the `demo0_summary --output` build (`:600`) |
| 11 | `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` | S13 timeouts | same as #10 (`:601`) |
| 12 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | provenance | 2-item list starting `'ems_commit'`, ending `'EXTERNAL_REPOSITORIES_MODIFIED'` (`:602`) |
| 13 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | provenance | same as #12 (`:603`) |

Cluster sizes are 3, 4, 2, 2, 2 (`50-CONTEXT.md:73-75`). The cluster of each row is the planner's
reading of the D50-03 sizes over the tuple order of `scripts/suite_shard_tools.py:17-55` and
`:239-258`, not a ruling. Plan 50-01's diagnosis confirms each row's cluster from its cause; a row
whose cause places it in another cluster is a stop before 50-02.

Other figures for 50-01:
- `.git/logs/refs/remotes/origin/main` is **0 bytes** (planner, `wc -c`, at `cf519f5e0b`; DI-28-SUITE-01,
  `28-w1-diagnosis-blocking-ruling/deferred-items.md:113`).
- `evidence/demo1a_runs` **exists** (planner, `ls -d`; `50-RESEARCH.md:591`).
- S13 timing measured earlier: 178.6 to 190.6 s against `_SUMMARY_BUILD_TIMEOUT = 180`
  (`50-CONTEXT.md:311`; `tests/test_demo0_terminal_determinism.py:33`). The timed build's seconds
  are a measurement, not a prediction. Only its return code `0` and its output file under the
  scratchpad are predicted.
- `tests/test_demo0_terminal_determinism.py` alone: `2 failed, 12 passed in 380.18s` (R49-06 solo
  run, `50-RESEARCH.md:636`).

## B. Collected and passed counts of every file Phase 50 touches (HEAD `356174b047`)

Collected: one combined `--collect-only` over 24 files gave 1400 tests in 3.19 s
(`50-RESEARCH.md:608`). Passed: one background run of 13 governance and run-service files gave
`273 passed in 176.37s (0:02:56)` (`50-RESEARCH.md:609`). Table `50-RESEARCH.md:612-637`:

| File | Collected | Passed | After the initial plans (predicted) |
|---|---|---|---|
| `tests/test_run_service_crash_matrix.py` | 691 | all (Phase 49 gate) | 694 (50-03: +3) |
| `tests/test_run_service_pins.py` | 6 | 6 | 8 (50-03: +2) |
| `tests/test_run_service_command.py` | 20 | 20 | 21 (50-05: +1) |
| `tests/test_run_service_store_gates.py` | 105 | 105 | 107 (50-05: +2) |
| `tests/test_run_service_retained_recovery.py` | 8 | 8 | 8 (rename only) |
| `tests/test_run_service_retained_gates.py` | 14 | 14 | 14 (docstring only) |
| `tests/test_suite_shard_six_tools.py` | 26 | 26 | 35 (50-04: +9) |
| `tests/test_suite_shard_partition.py` | 11 | 11 | 11 |
| `tests/test_suite_shard_signed_list.py` | 9 | 9 | 9 (docstrings only) |
| `tests/test_suite_shard_completeness.py` | 4 | 4 | 4 (docstrings only) |
| `tests/test_suite_shard_completeness_bound.py` | 1 | 1 | 1 |
| `tests/test_suite_shard_six_measurement.py` | 18 | 18 | 18 |
| `tests/test_suite_shard_phase45_measurement.py` | 9 | 9 | 9 |
| `tests/test_demo3_debt_suite_measurement.py` | 42 | 42 | 42 |
| `tests/test_v6_closing_packet.py` | 50 | all (Phase 49 gate) | 50 |
| `tests/test_v6_closing_gate.py` | 63 | all (Phase 49 gate) | 63 |

The eight 13-id files (`50-RESEARCH.md:630-637`) have "inferred" passed counts, not measured
whole. They are first run whole in the D50-15 gate, which is planned in the re-plan.

## C. Estimate suffix rows (HTST-05, D50-12)

Four rows carry ` (h:mm:ss)` (`50-RESEARCH.md:515-519`, `:642`); the other 45 do not. Planner
re-measured at `cf519f5e0b` with `grep -nE '\([0-9]+:[0-9]{2}:[0-9]{2}\)"' tests/suite_estimates.json`:

| Line | Text at HEAD | After D50-12 |
|---|---|---|
| 18 | `"summary_line": "4 passed in 72.49s (0:01:12)"` | `"summary_line": "4 passed in 72.49s"` |
| 48 | `"summary_line": "687 passed in 264.25s (0:04:24)"` | `"summary_line": "687 passed in 264.25s"` |
| 243 | `"summary_line": "63 passed in 72.36s (0:01:12)"` | `"summary_line": "63 passed in 72.36s"` |
| 248 | `"summary_line": "50 passed in 270.05s (0:04:30)"` | `"summary_line": "50 passed in 270.05s"` |

The file is 251 LF lines, 49 entries, no CR, blob `e0b38e7db7a32a5fc13c1e4222d45c5cba5e05ce`
(`50-RESEARCH.md:520`; planner re-measured). After D50-12 it stays 251 lines.

## D. CRLF src files and the pinned set (HTST-03, D50-07)

`git ls-files --eol -- src` (`50-RESEARCH.md:382`, `:645-647`; planner re-measured): 75 `i/lf
w/lf`, 7 `i/lf w/crlf`, 1 `i/none w/none`. The 7 are, in sorted order:
`src/hayes_verify/aa4_git_object_provider.py`, `src/hayes_verify/aa4_github_app_launcher.py`,
`src/hayes_verify/aa4_live_runtime.py`, `src/hayes_verify/aa4_real_evidence.py`,
`src/hayes_verify/aa4_run_orchestration.py`, `src/hayes_verify/stream_adapter_aa4.py`,
`src/hayes_verify/stream_adapter_cpp3.py`.

| Figure | Value | Source |
|---|---|---|
| src `.py` files at HEAD | 83 | `50-RESEARCH.md:385` |
| raw match / strip-only match / drift | 76 / 7 / 0 | `50-RESEARCH.md:385`; `crlf50.py` re-run |
| strip-only set equals the D50-07 tuple | True | `50-RESEARCH.md:386` |
| pinned set | 45 (`PINNED_COUNT`, `tests/test_run_service_pins.py:39`) | `50-RESEARCH.md:395` |
| pinned raw / strip-only / drift | 40 / 5 / 0; the 5 are the five `aa4_*` CRLF files | `50-RESEARCH.md:396`; re-run |
| pinned HEAD blob differing from the opening blob | 0 of 45 | `50-RESEARCH.md:399`; re-run |

## E. T-44-119 at HEAD (HTST-02, D50-06)

| Figure | Value | Source |
|---|---|---|
| `FRAME_INTROSPECTION_NAMES` | 21 | `50-RESEARCH.md:358` |
| `FRAME_INTROSPECTION_SAMPLES` | 30 (33 after 50-03: one per new rule, D50-06; samples are data, not test defs, so the floor is unaffected) | `50-RESEARCH.md:361` |
| current sites over the 82 non-entry tracked src modules | 0 | `50-RESEARCH.md:374`, `:652` |
| widened sites over the same modules | 0 | `50-RESEARCH.md:374`, `:652` |
| `pdb` / `bdb` / `breakpoint` occurrences in `src/*.py` (`git grep -nE`) | 0 | `50-RESEARCH.md:374`; `50-CONTEXT.md:123` |
| `\btraceback\b` in src | prose only: `demo0_authority_record.py:94,148,656`, `demo1b_run.py:419`, `run_service_entry.py:2039,2085,2099` (entry excluded) | `50-RESEARCH.md:374` |
| existing samples still one site each under the widened rules | 30 of 30 | `50-RESEARCH.md:366` |
| candidate samples one site each | 6 of 6: `import pdb`; `from bdb import Bdb`; `from pdb import set_trace`; `import pdb as debugger`; `breakpoint()` (kind `name`); `logging.traceback.walk_stack(None)` (one `attribute` site, text `logging.traceback`) | `50-RESEARCH.md:367-373` |

## F. R5-IN42 in memory (D50-11, R50-03)

Of 80 cases (the real store plus 79 `MUTATION_PLANTS`), exactly 1 differs under the scoped and
de-duplicated rule: `namespace_bound_twice` goes from 2 messages to 1. 79 of 79 plants keep their
expected message (`50-RESEARCH.md:495-496`, `:655`). The review's reproduction
(`def g2(namespace): return namespace.get('x')` nested beside `namespace = globals()`) gives
`['namespace name bound more than once: namespace', 'attribute of a namespace: get']` at HEAD
(`50-RESEARCH.md:498`). Under R50-03, with both the load resolution and `_bindings_of`'s walk
scoped, the prediction is `[]`. The `:1826` leg (`monkeypatch.setattr(module, "_bindings_of",
lambda name, scope: 1)` then `record_mutation_problems(twice) == []`) still holds.

## G. The seven VALIDATION files (HNYQ-01; read by the re-plan, not by the initial plans)

Measured in Python on raw bytes (`50-RESEARCH.md:658-668`; planner re-ran `nyq50.py`, which
agrees on every figure below). All seven are LF with no CR.

| File | LF lines | nyquist_compliant | wave_0_complete | pending | green | red | `- [ ]` |
|---|---|---|---|---|---|---|---|
| 40 | 110 | false | false | 1 | 49 | 1 | 6 |
| 41 | 86 | false | false | 1 | 1 | 1 | 8 |
| 42 | 86 | false | false | 1 | 1 | 1 | 13 |
| 43 | 109 | true | false | 28 | 1 | 1 | 9 |
| 44 | 112 | false | false | 24 | 7 | 18 | 14 |
| 45 | 98 | true | false | 19 | 9 | 9 | 12 |
| 46 | 90 | true | false | 15 | 3 | 13 | 10 |

`43-VALIDATION.md` holds `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`
exactly once, on line 65 (`50-RESEARCH.md:532-535`). No initial plan opens any of these files.

## H. Other pins (planner re-measured at `cf519f5e0b`)

| Path | Blob | Lines | Source |
|---|---|---|---|
| `scripts/suite_shard_tools.py` | `fd2733a3d4098a6f1546cb8c68be5362b2d71155` | 892 LF | `50-RESEARCH.md:676` |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` | `98f38d8ecf8f8c08bec752fa5e4aee23e8024bf6` | 265 LF | `50-RESEARCH.md:465`, `:676` |
| `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` | `6de48d7211c95dfedc017f5e04a99a8aa6ee85a7` (never edited) | 82 | `50-RESEARCH.md:466`, `:676` |
| `tests/suite_estimates.json` | `e0b38e7db7a32a5fc13c1e4222d45c5cba5e05ce` | 251 LF | `50-RESEARCH.md:520` |

- `EXPECTED_FAILED_IDS` is 13 long (`scripts/suite_shard_tools.py:249-258`), made of
  `KNOWN_FAILED_IDS` (9, `:57`) and `S13_TIMEOUT_IDS` (2, `:239-248`) and the two DEMO-0
  provenance ids (`50-RESEARCH.md:443-446`). Initial plans leave all three byte-unchanged (D50-04).
- Real `xfail` markers in `tests/` at HEAD: 0 (`50-RESEARCH.md:460`).
- Duplicate junit stems over the 288 manifest files: 0 (`50-RESEARCH.md:462`).
- `tests/test_run_service_retained_recovery.py` and `tests/test_suite_shard_six_tools.py` are absent
  at `409ceff8a2` (`50-RESEARCH.md:482`; planner re-ran `git cat-file -e`), so the D40-07 check
  (`tests/test_suite_shard_completeness.py:712-722`) cannot see the two D50-11 renames.

## I. Shard floor (the partition test's own `ast_floor`)

Manifest `measured: true`, `unsharded_collected` 7227, 288 files (`50-RESEARCH.md:556-565`;
planner re-ran `floor50.py`, same figures).

| Shard | Recorded collected | Floor at HEAD | Margin | Floor after the initial plans (predicted) |
|---|---|---|---|---|
| shard-1 | 46 | 8 | 38 | 8 |
| shard-2 | 1493 | 746 | 747 | 755 (50-04: +9 in `tests/test_suite_shard_six_tools.py`) |
| shard-3 | 1151 | 751 | 400 | 751 |
| shard-4 | 1497 | 896 | 601 | 896 |
| shard-5 | 1305 | 806 | 499 | 806 |
| shard-6 | 1735 | 1661 | **74** | 1669 (50-03: +5 to 1666; 50-05: +3 to 1669) |

AST test-function defs per touched file at HEAD (`50-RESEARCH.md:567-577`): crash matrix 123,
pins 6, command 19, store_gates 21, retained_recovery 8, retained_gates 14 (all shard-6);
six_tools 26 and signed_list 9 (shard-2); completeness 4 (shard-3). No new test file is created,
so no manifest row and no estimate entry is needed (`50-RESEARCH.md:580`).

## J. What the initial plans leave to the re-plan

These depend on the 50-02 answers and are planned after them (`50-CONTEXT.md:80-81`, R50-06): the
HXF fix plans, the D50-04 constant and its tests, EMS record #2 (D50-14), the R50-07 extra run,
the D50-15 gate and the D50-13 Nyquist pass with its end-of-phase checkpoint. Their expected
failures and figures are pre-registered by the re-plan, not here.
