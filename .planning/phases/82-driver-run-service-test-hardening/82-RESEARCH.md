# Phase 82: Driver & Run-Service Test Hardening - Research

**Researched:** 2026-12-10
**HEAD at measurement:** `7225f535062dc265628269163645cf4934fe1ca1` (porcelain 266 lines)
**Domain:** in-repo Python hardening of one script (`scripts/demo5_real_render.py`), one src line (`run_service_entry.py:1007`), and governance tests. No external libraries, no new packages.
**Confidence:** HIGH for code sites, exit-code map, and collisions. Every figure below was measured at HEAD in this session, and two fixes were simulated in memory against the existing tests. MEDIUM for the WR-05 store-leg probe, which was not run here because it reads the real store; that is the executor's probe under D82-05.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**Driver: order and exit codes (CLDRV-01)**
- **D82-01 (CR78-WR-02):** Check everything, then write. Every check runs first, in today's order:
  shadowed package 6, output dir 5, render refusal 2, hits 3, store or retained listing changed 4. The after-listings
  are taken before any write. Only a run that passes every check writes, to a temp name in the output dir, then
  replaces to the final name. Each exit code keeps its current meaning; only the write moves.
  `test_a_failed_input_check_leaves_no_render` proves no render file exists after a failed check.
- **D82-02 (CR78-WR-03, CR78-IN-01):** No new exit code. SC1's exit set 0/2/3/4/5/6 stays exact.
  - An unexpected exception in a detector, or in the figure, re-verification or results step of the checks, counts as
    one hit (exit 3). Only the exception's class name is printed, never a traceback, path or value.
  - Absent figures count as a hit, never a clean 0. `main` always supplies figures.
- **D82-03 (CR78-WR-01):** An `--output-dir` equal to or inside the store root, the retained parent or the
  repository root is refused with exit 5 and the refusal line `refusal: OUTPUT_DIR_OVERLAPS_INPUT`. It is checked
  right after the not-empty check, before any listing or render. The shadow check (exit 6) still runs first.
- **D82-04 (CR78-WR-04):** `main` gets injectable roots: keyword parameters that default to the module constants.
  `test_main_exit_codes_and_fail_closed_order` drives exits 0/2/3/4/5/6 over `tmp_path` stores and never reads
  `C:/temp/v67-run/...`.
- CR78-IN-03: a `None` module `__file__` is shadowed (exit 6), per REQUIREMENTS.

**Real-render test (CLDRV-02)**
- **D82-05:** Both new legs in `tests/test_demo5_real_render.py` run in 82-01's verify set, once each:
  - `test_each_imported_detector_is_called` (no store) with `-k`;
  - `test_the_inputs_are_unchanged_by_the_render` (a read-only store leg) once, as a probe in 82-01's last verify
    set, the way D81-06 probed the pin.

  This overrides D78-10 for those two nodes in that one place only. Every other store leg stays suite-only. If the
  store leg skips or fails, the executor STOPs and the developer rules.

**CR72-WR-03 Wave 2D exposure (CLRS-01)**
- **D82-06:** Written as REQUIREMENTS states. `test_no_untracked_module_bypasses_the_fallback` asserts
  `untracked_fallback_bypasses() == []` over the real tree. Its docstring names the exposure: Wave 2D's untracked
  `evaluator_registry.py` is in the population, and unrelated Wave 2D work could turn the test red. It is green at
  HEAD (RESEARCH.md row CR72-WR-03).

**Stale pins (CLRS-03)**
- **D82-07 (R66-C07, R66-C08):** Bump each count and pin each name, following the Phase 29 precedent ("Bump to 36,
  pin the name"). Each pinned figure rises to the value measured at HEAD. Every added `demo5_*` module is pinned by
  name in the set or docstring, citing the commit that added it, so the next unexplained module trips again. If any
  delta is not a demo5 module, the executor STOPs and the developer rules.
- **D82-08 (RSG-STAGE-TWO, RSG-GATE):** Allow `demo5_labels.py` by name. The importer assertion in
  `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` becomes exactly
  `['demo5_labels.py']`. Add an AST assertion that `demo5_labels.py` calls neither the demo3 build nor
  `build_document`, and uses `run_service_retained` only to read `WORKFLOW_SLOTS`. Any other importer stays red.
  `test_the_retained_path_gate_is_load_bearing` is brought to pass against the same measured source, and its plant
  still turns the gate red. demo5 src is not edited, so the `6f4cffb1` pin and `CLOSURE_PINS` cannot move.

**Plan split**
- **D82-09:** Three plans, run serially on the main tree:
  - **82-01 driver and real-render test (CLDRV-01, CLDRV-02).** Driver fixes, the new
    `tests/test_demo5_real_render_driver.py` (in memory, over `tmp_path`, assigned to shard-1 with a
    `tests/suite_estimates.json` entry from its own single-file run), and the two `test_demo5_real_render.py` legs.
    The verify set includes the CLGOV-01 gates, because 82-01 adds a test file: `test_run_service_pins.py`,
    `test_run_service_crash_matrix.py`, `test_ems_v2_output_regen.py`, `test_demo0_component_discovery.py` and
    `test_suite_shard_partition.py`.
  - **82-02 CR72 (CLRS-01).** The `run_service_entry.py:1007` one-to-one fold, and the CR72 test legs. Because it
    edits `run_service_entry.py`, its verify set includes `test_run_service_crash_matrix.py`,
    `test_run_service_entry_gates.py`, `test_ems_v2_output_regen.py`, `test_run_service_applicability_pin.py` and
    the closing packets that read the file.
  - **82-03 the four CLRS-03 pins.**

**Out of scope**
- **D82-10:** CR81-WR-01..05 and CR81-IN-01..07 stay out of Phase 82. Each is FIXED or ACCEPTED by developer ruling
  at the Phase 83 disposition table (CLEND-02).

**Carried forward (not re-asked)**
- CLGOV-01 binds every plan:
  - no new or renamed `run_service_*` module, or module with a pinned prefix;
  - no edit to `CLAUDE.md` or `.gitignore`;
  - no edit to a byte-pinned regen candidate. None of this phase's target files is in `64-WOUT-EDITS.json`.
  - no Phase 15 discovery token in new src text.
- Disarm legs run in memory, never on disk (`test_<rule>_is_load_bearing`, `MonkeyPatch.context`).
- The guard's rules apply:
  - `./.venv/Scripts/python.exe` only;
  - one pytest at a time;
  - no banned git verbs;
  - lint only the edited files, then run `tests/test_lint_line_length_regression.py`.
- Executors STOP before editing on any collision with an existing test the plan did not name (Phase 81 R81-E1/E2
  lesson). They check the pre-registered figures first.
- Threat-model rule (CLAUDE.md): every `mitigate` row names its enforcing test. An ACCEPT cites a developer ruling
  (v7.1 Q6/Q8).

### Claude's Discretion
- The temp-name scheme for D82-01, and whether the replace is `os.replace` or `Path.replace`.
- How CR72-IN-07 reports an undecodable file: a rule-(e) problem naming untracked files separately, per RESEARCH.md.
- The form of the CR72-IN-08 working-tree-only leg: an in-memory substitute for the disk read is enough.
- How CR78-IN-02 proves each detector is called: an AST check over `render_checked`/`check_counts`, or a
  per-detector in-memory disarm leg.

### Deferred Ideas (OUT OF SCOPE)
- CR81-WR-01..05 and CR81-IN-01..07: to the Phase 83 disposition table (D82-10).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CLDRV-01 | The driver fails closed. Six named tests go in the new `tests/test_demo5_real_render_driver.py`: WR-01..04, IN-01, IN-03 | § Driver map, § FIX row map rows 1-6, § Collision census C1-C6, § Pitfalls 1-6 |
| CLDRV-02 | `test_demo5_real_render.py` checks what it claims: WR-05 (store leg), IN-02 (non-store leg) | § FIX row map rows 7-8, § Collision census C1/C7, § Open question Q-A |
| CLRS-01 | CR72-IN-01, -IN-02, -IN-07, -IN-08, -WR-03 | § FIX row map rows 9-13; § Collision census C8-C12 (IN-02 simulated) |
| CLRS-03 | R66-C07, R66-C08, RSG-STAGE-TWO, RSG-GATE pins updated | § Pre-registered ground truth G1-G4; § Open question Q-B (D82-08 wording vs HEAD) |
| CLGOV-01 | binds every plan | § Pin, sweep and gate inventory; § Validation Architecture verify sets |
</phase_requirements>

## Summary

Every canonical file:line in 82-CONTEXT.md was re-read at HEAD `7225f53506`. None has drifted. One citation is
ambiguous: `test_v67_run_package.py:633-641` is the R72-07 test function, which runs from :632 to :641. The table it
reads is `OVERLAP_TABLE` at :577-602. All four CLRS-03 nodes are red at HEAD, as pre-registered, and each delta is
explained by demo5 modules only, so the D82-07 STOP is not triggered.
- R66-C07: the outside-glob count is 67 against the pinned 62. The delta is exactly the five tracked `demo5_*`
  modules.
- R66-C08: the bypass set is 13 against the pinned 11. The extras are `demo5_read_model.py` and
  `demo5_semantics.py`.
- RSG: the importers are `['demo5_labels.py']` against `[]`.

**Four findings change the plans. Each needs a decision before dispatch** (the Phase 81 R81-E1/E2 lesson):

1. **Q-A (CR78-IN-01 vs three existing non-store legs).** Simulated in memory: making absent figures a hit turns
   three existing tests in `tests/test_demo5_real_render.py` red:
   - `test_the_battery_passes_every_fixture_render`;
   - `test_each_check_fires_on_its_plant`;
   - `test_a_clean_result_is_written_once_as_bytes`.

   Their helpers `_result` (:170-173) and `_counts` (:176-185) pass `figures=None`, so the helpers must supply
   fixture-derived figures. That edit can only be verified inside the phase by running those non-store legs, and
   D82-05 authorizes exactly two nodes of that file. The developer must rule: run the 14 non-store legs with `-k` in
   82-01's verify set (measured 14 passed in 3.24 s, no store read), or let the Phase 83 suite be their first run.
2. **Q-B (D82-08's wording is contradicted by HEAD).** D82-08 says `demo5_labels.py` "uses `run_service_retained`
   only to read `WORKFLOW_SLOTS`". By AST at HEAD it reads three attributes and calls none of them:
   - `retained.WORKFLOW_SLOTS` (:299);
   - `retained.RETAINED_SOURCE_PREFIX` (:316);
   - `retained.ORIGIN_RETAINED` (:453).

   All three are `Final` str/tuple constants in `run_service_retained.py:59-62`, present since 76-04 `4847ce7a97`.
   An assertion written as ruled is red on the unedited source, and demo5 src may not be edited. The developer must
   re-rule the attribute set. Recommended: exactly these three constants, read as attributes and never called.
3. **CR72-IN-02 vs eight existing tests (simulated).** Removing the `len(remove_calls) > 1 and` guard alone turns 7
   tests in `test_run_service_store_gates.py` and 1 in `test_v67_consumption_record.py` red. The cause is that the
   synthetic `_CLEAN_STORE` (:1133-1151) has one caller, named `publish`, which is not on the allowlist. A variant was
   also simulated in memory: the guard removed, plus `_CLEAN_STORE`'s `def publish(` and `_PUBLISH_DEF` (consumption
   test :183) renamed to `_publish_exclusive`. Under it, 148/148 pass in both files, the 3 v6.1 SELFKEY nodes pass,
   and a single-stray plant reports `['_remove_temporary call sites: 1']`. The rename edits existing fixture text, so
   the plan must name it, and it should be put to the developer as a planning ruling.
4. **Exit 0/4/6 over `tmp_path` needs more than roots.** `main` also reads `RUN_ID`, `RETAINED_CHILD_NAME`,
   `PRE_REGISTERED`, `hayes_verify.__file__` and the real render function. A fixture run has its own run id and
   figures. Exit 4 needs the store to change between the listings, which only an injected `render_fn` can arrange
   in memory. Exit 6 needs an injectable module file (and `None` for IN-03). Separately, the shadow check must stay
   bound to the driver's own `REPO_ROOT`. If it follows the injected repository root, every tmp leg exits 6.
   Recommended keyword set below (Assumption A1).

**Primary recommendation:** before dispatch, put Q-A, Q-B and the CR72-IN-02 fixture rename to the developer. Then
plan 82-01 as a `main` restructure: check, list, render, list, decide, and only then write through temp plus
`Path.replace`. Inject keywords for the roots, run id, child name, figures, module file and render function. Add no
new import to the driver, because its import allowlist is pinned.

## Architectural Responsibility Map

Single-tier Python work. No browser, SSR, API, CDN or DB tiers.

| Capability | Primary | Secondary | Rationale |
|------------|---------|-----------|-----------|
| Fail-closed ordering, exit codes, the one write | `scripts/demo5_real_render.py` (`main`, `deliver`) | — | D82-01..04; the driver is the only writer |
| Detector battery, absent-figure and exception hits | `scripts/demo5_real_render.py` (`check_counts`, `_guarded`, `render_checked`) | detectors in `tests/demo5_report_support.py`, `test_demo5_report.py`, `test_demo5_results_schema.py`, `test_demo5_semantics_table.py` (imported, never edited) | D82-02 |
| Exit-code tests over fixture stores | new `tests/test_demo5_real_render_driver.py` | `tests/demo5_run_fixtures.py`, `tests/demo5_report_support.py` | CLDRV-01; never the real store |
| Win32 overlap normaliser | `src/hayes_verify/run_service_entry.py:979-1017` (`path_key`, `paths_overlap`) | `tests/test_v67_run_package.py` | CR72-IN-01, the only src edit |
| Governance sweeps | `tests/test_run_service_store_gates.py`, `tests/test_v67_consumption_record.py`, `tests/test_v67_run_package.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_run_service_retained_gates.py` | — | CLRS-01, CLRS-03 |

## Standard Stack

No new libraries. Everything is stdlib plus the existing venv test stack.

| Tool | Version (measured) | Use |
|------|--------------------|-----|
| Python (venv) | 3.12.10 | `./.venv/Scripts/python.exe` only (T-1-28) |
| pytest | 8.4.2 (from the `.pyc` tag `cpython-312-pytest-8.4.2`) | `-p tests.aa4_suite_netblock`, no `--basetemp` |
| `pathlib.Path.replace` / `Path.resolve` / `PurePath.is_relative_to` | stdlib 3.12 | temp+replace write; the overlap check (case-insensitive on Windows, measured) |
| `ast` | stdlib | the IN-02 detector-call check; the D82-08 labels assertion |

**Package Legitimacy Audit:** not applicable. This phase installs no external package.

## Project Constraints (from CLAUDE.md)

- Invoke Python only as `./.venv/Scripts/python.exe`. Never bare `python`/`pytest` (T-1-28; a sibling worktree shadows `hayes_verify`).
- Protected worktree (T-1-11):
  - never `git clean/reset/stash/checkout --/restore --/merge/push`;
  - never `ruff check --fix`;
  - never repo-wide ruff. Lint only the edited files.
- Scope: no live run, fetch, network, push, merge, dispatch, activation or evidence promotion. The v6.7 and v7.0 amendments are spent. Every success criterion must be checkable by fixture test, code inspection or written record.
- Threat models: every `mitigate` row names an executable check (a test name, a schema constraint, or a command with its assertion), or the row is `accept` with a rationale citing a developer ruling. A gate the plan needs must be created by a task in the same plan.
- Human checkpoints are never satisfied by agent text and never auto-approved. A partial ruling closes only what it named.
- Don't trust the code-review git-diff fallback. Scope a review by explicit files.
- Use absolute paths in verification commands, because the Bash cwd persists.
- `CLAUDE.md` and `.gitignore` are pinned. Do not edit either (CLGOV-01).

## Canonical-ref re-verification (HEAD `7225f53506`)

| Ref (82-CONTEXT.md) | At HEAD | Drift |
|---|---|---|
| `scripts/demo5_real_render.py` `_guarded` :208, `check_counts` :216, `render_checked` :296, `deliver` :329, `shadow_problems` :358, `main` :391-436, `STORE_ROOT` :36 | all exact | none (file 440 lines) |
| `tests/test_demo5_real_render.py` :476 `test_the_detectors_are_imported_not_copied`, :539 `test_the_inputs_are_unchanged_by_the_render` | exact | none (file 648 lines) |
| `run_service_entry.py` :1007 `name.upper()`; `paths_overlap` | :1007 exact; `path_key` :979, `paths_overlap` :1010 | none |
| `tests/test_v67_run_package.py` :633-641 | test function `test_the_overlap_normaliser_...` at :632-641 (`assert len(OVERLAP_TABLE) == 24` at :636); the table `OVERLAP_TABLE` itself is :577-602 | the cite is to the test, not the table |
| `tests/test_v67_run_package.py` :1041-1045 `_draft_bytes`, :1109 | exact; the authorization twin at :1123 | none |
| `tests/test_v67_consumption_record.py` :202, :728-756 | :202 exact; `_swept_names_by_rglob` :728, `_tracked_test_names` :736, test :746-756, the `read_text(encoding="utf-8")` at :755 | none |
| `tests/test_run_service_store_gates.py` :1010-1014 | exact (`elif len(remove_calls) > 1 and (` at :1010) | none |
| `tests/test_demo1a_profile_boundaries.py` :1086, :1141-1200, :1433 | exact; exemptions set at :585-599; `len(...) == 11` at :1101; `len(outside) == 62` at :1553 | none |
| `tests/test_run_service_retained_gates.py` :129-151, :160 | exact (`assert importers == []` at :151; the gate test fails at its :176 `real_gate()` call) | none |
| `src/hayes_verify/demo5_labels.py` :88 | exact | none |

## Pre-registered ground truth (measured at HEAD, not derived)

All runs: `./.venv/Scripts/python.exe -B -m pytest -q -p tests.aa4_suite_netblock -p no:cacheprovider <nodes>`, one process at a time (the process check read 0 before each).

### G1. R66-C07 `test_the_module_scope_figures_are_the_measured_set`. FAILED at HEAD
- `assert len(outside) == 62` → **67**. Tracked sets: all_source 86, globbed 19, outside 67.
- `outside - new_since_phase_23` = **40**; pinned 35. The extra five are exactly the tracked demo5 modules.
  `new_since_phase_23` (27 names) ⊆ outside holds.

| Module | Added by (git log --diff-filter=A) |
|---|---|
| `demo5_semantics.py` | `ff0fd01539` 2026-12-07 feat(76-03) |
| `demo5_labels.py` | `4847ce7a97` 2026-12-07 feat(76-04) |
| `demo5_read_model.py` | `e2cd9c0f1a` 2026-12-07 feat(76-06) |
| `demo5_citations.py` | `5f8e0587a4` 2026-12-08 feat(77-01) |
| `demo5_report.py` | `44b5b80e32` 2026-12-08 feat(77-02) |

- **Target pins:** `len(outside) == 67`. Add the five names to `new_since_phase_23` (27 → 32), so
  `len(outside - new_since_phase_23) == 35` still holds. Add a docstring paragraph "Phase 82 (R80-33, ...)" citing the
  five commits.
- **Non-demo5 delta: none.** The D82-07 STOP is not triggered.

### G2. R66-C08 `test_the_outside_glob_routing_exemptions_are_the_measured_set`. FAILED at HEAD
- The routing population is 67. `_fallback_bypasses` gives **13**: the 11 exemptions plus `demo5_read_model.py` and
  `demo5_semantics.py`. None of the exemptions is missing.
- Why they trip `_assigns_an_outcome` (AST, non-docstring constants):
  - `demo5_read_model.py:127` `AUTHORITY_GAP: Final[str] = "AUTHORITY_GAP"` and :128 `NOT_APPLICABLE`;
  - `demo5_semantics.py:32` `PASS_OUTCOME: Final[str] = "PASS"`.

  Neither routes through the fallback. `demo5_labels`, `demo5_report` and `demo5_citations` do not trip it.
- **Target pins:** add the two names to `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`, with a comment block in the existing
  style (D82-07: "Phase 82 (R80-34 ...): read/display constants of a pure render path; no control result is built")
  citing `e2cd9c0f1a` and `ff0fd01539`. Change `len(...) == 11` to `== 13`.
- The docstring at :1095-1098 says `untracked_fallback_bypasses` "is not run over the real worktree". That stops
  being true once CR72-WR-03 lands in 82-02. Amend it in 82-02 or 82-03, and name the edit in the plan.
- **Non-demo5 delta: none.**

### G3. RSG-STAGE-TWO. FAILED at HEAD
`assert ['demo5_labels.py'] == []` at :151. The importer glob is `SOURCE_DIRECTORY.glob("*.py")`, top-level and
including untracked files. The untracked `evaluator_registry.py` does not import `run_service_retained`. AST census
of `demo5_labels.py`:
- `retained` is used only as an attribute base, three times, and never called: `WORKFLOW_SLOTS` :299,
  `RETAINED_SOURCE_PREFIX` :316, `ORIGIN_RETAINED` :453.
- It makes no `build_document` call of any form.
- It uses `fixture_run` (`hayes_verify.demo3_fixture_run`) only for `fixture_corpus_sha256` (:262, :436).

See Q-B: D82-08's "only `WORKFLOW_SLOTS`" does not hold.

### G4. RSG-GATE. FAILED at HEAD
It fails at :176 (`real_gate()`) only because G3 fails. Once G3 is fixed, the rest of the leg needs no change:
- `importers` is computed over the constant `SOURCE_DIRECTORY` and is excluded by name;
- the plant swaps `entry.__file__`, so `retained_path_problems` still fires;
- the disarm still passes.

The new labels assertion must not read `entry.__file__`, or the plant would move it.

### G5. Baselines of the files the phase touches or must run (HEAD, measured)

| File / selection | Result | Time |
|---|---|---|
| `tests/test_demo1a_profile_boundaries.py` + `tests/test_run_service_retained_gates.py` | 4 failed (the four CLRS-03 nodes), 39 passed (29 + 14 collected) | 12.71 s |
| `tests/test_demo5_real_render.py -k "not real_render_matches and not two_real_renders and not inputs_are_unchanged"` | 14 passed, 3 deselected | 3.24 s |
| `tests/test_v67_run_package.py` | 40 passed | 4.39 s |
| `tests/test_run_service_store_gates.py` + `tests/test_v67_consumption_record.py` | 148 passed (128 + 20) | 41.84 s |
| `test_run_service_pins.py` (9), `test_demo0_component_discovery.py` (13), `test_suite_shard_partition.py` (11), `test_suite_shard_six_tools.py` (45), `test_run_service_entry_gates.py` (19), `test_lint_line_length_regression.py` (8), `test_demo5_purity.py` (14) | 119 passed | 41.70 s |
| heavy gates (crash matrix 696, regen 56, applicability pin 51, v6 closing packet 50, v62 closing packet 24, demo1b consumption 25, run_service_command 21) | 1 failed (R71-E1 pre-registered), 922 passed | 954.02 s (background) |

Collected counts per file (measured with `--co`): see the Validation Architecture table.

### G6. Heavy gate baseline
One background run of seven files: `test_demo1b_consumption_record.py`, `test_run_service_command.py`,
`test_ems_v2_output_regen.py`, `test_run_service_applicability_pin.py`, `test_v62_closing_packet.py`,
`test_v6_closing_packet.py` and `test_run_service_crash_matrix.py`. Result: **1 failed, 922 passed in 954.02 s
(0:15:54)**. The one red is
`tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`, the
pre-registered PRE red ruled at R71-E1 (CLAUDE.md swap; `79-BASELINE-FINDINGS.md:52`). It is unrelated to
this phase and expected red in every 82-02 verify run of that file. Every other node of the seven files is
green at HEAD, so any other red after an 82 edit is a new collision.

### G7. Shard and estimates facts (for the 82-01 shard assignment)
- `tests/suite_shards.json`: shard-1 holds 15 files, `collected` 303, seconds 545.67. It is the lowest-seconds shard,
  so the D40-12 rule picks it.
- AST floor 235 (headroom 68). `partition_problems`, `count_problems` and `ceiling_problems` each print `[]`.
- Precedent 78-02 `96e20f5f7d` added `test_demo5_real_render.py` to shard-1. It bumped shard-1 `collected` 298 → 303
  and `unsharded_collected` 9954 → 9959, and added an estimates entry.
- `test_suite_shard_six_tools.py` requires two things of each estimates entry:
  - `seconds` equals the ` in Xs` figure of its `summary_line`;
  - the line has no ` (h:mm:ss)` suffix.

  Its path must be in the manifest.

## Driver map: `scripts/demo5_real_render.py` at HEAD

### `main` today (:391-436), exact order and exit codes

| Step | Line | Behaviour | Exit |
|---|---|---|---|
| 1 | :396-398 | `shadow_problems(hayes_verify.__file__, REPO_ROOT)` → prints `refusal: SHADOWED_PACKAGE` | **6** |
| 2 | :399-401 | `output_dir.exists() and any(output_dir.iterdir())` → `refusal: OUTPUT_DIR_NOT_EMPTY` | **5** |
| 3 | :403-406 | listings before (store, retained parent) | — |
| 4 | :407-412 | `build_inputs(...)` (module constants) | uncaught exception gives exit 1 with a traceback |
| 5 | :413-415 | `render_checked(..., figures=PRE_REGISTERED)` | — |
| 6 | **:416** | **`deliver(...)` writes in place, before the after-listings (WR-02)** | — |
| 7 | :417-418 | listings after | — |
| 8 | :419-425 | digests; print `summary_lines` | — |
| 9 | :426-435 | `refusal` → **2**; `any(counts)` → **3**; deliver said not empty → **5**; store or retained listing differs → **4** | 2/3/5/4 |
| 10 | :436 | — | **0** |

Defects, each confirmed by reading the code:
- WR-02: an exit-4 run has already written the render (step 6 comes before step 7). `deliver` (:329-340) writes in
  place with `target.write_bytes`.
- WR-03:
  - `_guarded` (:208-213) catches only `(ValueError, KeyError, IndexError)`.
  - `"figures"` (:274-276) is unguarded.
  - `reverified_rows` (:310) and `derived_figures` (:325) are unguarded.
  - `read_model.build_results` (:302) sits inside a `try` that catches only `_REFUSALS`.

  Any other exception escapes as a traceback (exit 1), outside the SC1 set.
- IN-01: `"figures": 0 if figures is None` (:274-275).
- IN-03: `shadow_problems(None, ...)` → `Path(None)` raises `TypeError` (:361).
- WR-01: `--output-dir` is checked only for emptiness (:399).

### Target `main` (D82-01..04): recommended shape

```python
def main(
    argv: Sequence[str] | None = None,
    *,
    repository_root: Path = REPO_ROOT,      # inputs root (fixture manifest, .planning record)
    store_root: Path = STORE_ROOT,
    retained_parent: Path = RETAINED_PARENT,
    retained_child_name: str = RETAINED_CHILD_NAME,
    run_id: str = RUN_ID,
    figures: dict | None = PRE_REGISTERED,  # None is a hit (IN-01), never a clean 0
    module_file: str | None = _MODULE_FILE, # getattr(hayes_verify, "__file__", None) at import
    render_fn=None,                         # passed through to render_checked
) -> int:
    # 1. shadow: shadow_problems(module_file, REPO_ROOT)  -> 6   (REPO_ROOT, NOT repository_root; Pitfall 2)
    # 2. not empty                                         -> 5 OUTPUT_DIR_NOT_EMPTY
    # 3. overlap (output dir equal to / inside any of store_root, retained_parent, repository_root)
    #                                                      -> 5 OUTPUT_DIR_OVERLAPS_INPUT   (D82-03)
    # 4. listings before; 5. build_inputs; 6. render_checked(store_roots=[store_root, retained_parent,
    #    repository_root], figures=figures, render_fn=render_fn); 7. listings after   (all before any write)
    # 8. print summary lines
    # 9. refusal -> 2; any hit -> 3; a listing differs -> 4
    # 10. only now: deliver(result, output_dir, OUTPUT_NAME) (temp name, then Path.replace)
    #     -> "refused: output directory not empty" -> 5 (race only); "written" -> 0
```

Keep `deliver(result, output_dir, name) -> str` with its three return strings, its early `refused: not clean`
return before `mkdir`, and its byte re-check. Two existing tests call it directly (§ Collision census C3).

## FIX row map (current site → change → named test → file)

| # | Row | Current site (HEAD) | Change | Named test | File |
|---|---|---|---|---|---|
| 1 | CR78-WR-01 | `main` :399 (emptiness only) | Overlap refusal right after not-empty (D82-03). Use a driver-local pure helper over `Path.resolve()` and `is_relative_to`: case-insensitive on Windows, strips trailing dots and spaces, follows junctions. Measured: `C:/TEMP/V67-RUN/STORE/x` is inside `C:/temp/v67-run/store`, and `.../storex` is not | `test_the_output_dir_may_not_overlap_an_input_root` | new driver test |
| 2 | CR78-WR-02 | `main` :416 before :417-418; `deliver` :337 in place | Reorder per D82-01. Write `"." + name + ".partial"` (agent pick), re-check its sha256, then `Path.replace(target)`; on failure `unlink(missing_ok=True)`. Use pathlib only (Pitfall 1) | `test_a_failed_input_check_leaves_no_render` (exit 4 via a `render_fn` that adds a file to the tmp store; the output dir is then empty: no render, no temp) | new driver test |
| 3 | CR78-WR-03 | `_guarded` :208-213; :274-276; :302-325 | Catch `Exception` and count one hit. Record only `type(error).__name__`, and print it on a line such as `error <step>: <ClassName>`. Cover the figure, re-verification and results steps the same way. `ReadModelRefused` and the other `_REFUSALS` stay refusals (exit 2) | `test_an_unexpected_exception_is_a_hit_not_a_traceback` (a detector planted to raise with a message holding a tmp path and a value; assert exit 3, the class name printed, and no `Traceback`, path or value in captured output) | new driver test |
| 4 | CR78-WR-04 | `main` reads module constants | Keyword parameters (A1) | `test_main_exit_codes_and_fail_closed_order` (0/2/3/4/5/6 over `tmp_path`) | new driver test |
| 5 | CR78-IN-01 | :274-275 | `figures is None` gives 1 (one hit) | `test_absent_figures_are_not_a_clean_zero` | new driver test (+ C1 helper edits) |
| 6 | CR78-IN-03 | `shadow_problems` :358-363 | `module_file is None` gives a problem before `Path(...)`; signature `str \| None` | `test_a_missing_module_file_is_shadowed` (helper and `main(module_file=None)` → 6) | new driver test |
| 7 | CR78-WR-05 | `test_demo5_real_render.py:539-546` (no render between listings) | Before-listings, `_real_result()` (assert `refusal is None`), after-listings; assert both equal the pins (11 / 14 rows) and before == after | `test_the_inputs_are_unchanged_by_the_render` | existing file, store leg (probe once, D82-05) |
| 8 | CR78-IN-02 | :476-497 (imported, not called) | See Pitfall 4. Most detectors are passed to `_guarded(...)`, not called, and `section` and `store_records` are used outside `check_counts` | `test_each_imported_detector_is_called` | existing file, non-store leg |
| 9 | CR72-IN-01 | `run_service_entry.py:1007` `name.upper()` | A one-to-one fold, `c.upper() if len(c.upper()) == 1 else c` (102 code points have a multi-char upper). Reword the `path_key` docstring at :980-981. Agent pick: apply the same fold to `drive.upper()` on the same line | ß/SS row, expected False, in `OVERLAP_TABLE` (:577-602); `assert len(OVERLAP_TABLE) == 24` → 25 at :636; table test :632-641 | `run_service_entry.py`, `test_v67_run_package.py` |
| 10 | CR72-IN-02 | `test_run_service_store_gates.py:1010-1014` | Drop `len(remove_calls) > 1 and`, and rename the `_CLEAN_STORE` caller (C8) | extended `test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` + a single-stray plant (`publish_other`), expected `"_remove_temporary call sites: 1"` | both test files |
| 11 | CR72-IN-07 | `test_v67_consumption_record.py:755` | A reader `_swept_sources(names, root=REPO_ROOT, tracked=...)` returns `(sources, problems)`. An undecodable file gives `"(e) <name>: undecodable"`, with `" (untracked)"` appended when it is untracked. Do not add a sixth rule (Pitfall 7) | `test_a_non_utf8_test_file_is_reported_not_raised` (non-UTF-8 bytes in `tmp_path`, fed to the reader in memory) | `test_v67_consumption_record.py` |
| 12 | CR72-IN-08 | `test_v67_run_package.py:1041-1045` reads `PACKAGE_DIR / name` | Read `packet46.blob_at(REPO_ROOT, "HEAD", "docs/v67_run_package/" + name)`; map its `OSError` (missing path) to `None`, keeping the AssertionError contract | `test_the_v67_request_draft_is_proven_against_head`, `test_the_v67_authorization_draft_validates_under_the_derived_schema_only`, new `test_a_working_tree_only_draft_change_does_not_pass` | `test_v67_run_package.py` |
| 13 | CR72-WR-03 | `untracked_fallback_bypasses` :1141-1159 (stubs only) | Add the real-tree assertion; update the :1150-1151 and :1095-1098 docstrings | `test_no_untracked_module_bypasses_the_fallback` (green at HEAD: `[]`; population `['evaluator_registry.py']`) | `test_demo1a_profile_boundaries.py` |
| 14 | R66-C07/C08, RSG ×2 | § G1-G4 | § G1-G4 | the four nodes | profile_boundaries, retained_gates |

Measured for row 12: the working-tree and HEAD blob bytes of both drafts are identical (sha256 `86b47ad9...` and
`832b647e...`), `core.autocrlf` is `false`, and `docs/v67_run_package/` is clean. So the HEAD read is green at HEAD.

## Collision census (every existing test touched, read, or pinned by a planned edit)

"Breaks" means a change in result given the planned edit, not a guess. Where it says "simulated", the edit was
applied in memory and the existing tests were run in-process at HEAD. No file was edited.

| # | Planned edit | Existing test(s) | Breaks? | Resolution |
|---|---|---|---|---|
| **C1** | IN-01 absent figures give 1 | `test_demo5_real_render.py::test_the_battery_passes_every_fixture_render`, `::test_each_check_fires_on_its_plant`, `::test_a_clean_result_is_written_once_as_bytes` | **YES, simulated: 3 failed, 11 passed** | Change `_result` (:170-173) to pass fixture-derived figures, `DRIVER["derived_figures"](_results(f), DRIVER["reverified_rows"](_inputs(f)))`, and default `_counts` (:176-185) the same way. No assertion line changes. Q-A decides whether these legs run in 82-01 |
| C2 | driver imports | `::test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist` (IMPORT_ALLOWLIST :57-73: argparse, hashlib, json, sys, collections.abc, pathlib, typing, hayes_verify.*, 4 test helpers) | yes if `import os`, `tempfile`, `shutil`, ... is added | Use `Path.replace` / `Path.unlink` / `Path.resolve`. Add no import (a `hayes_verify.*` import is allowed but not needed) |
| C3 | `deliver` reshaped | `::test_a_refusal_or_a_nondeterministic_render_writes_nothing` (asserts `"refused: not clean"` and `not output.exists()`), `::test_a_clean_result_is_written_once_as_bytes` (`["r.md"]` only; second call `"refused: output directory not empty"`) | no, if the signature, return strings, no-`mkdir`-on-refusal and final single file are kept | Keep the contract; the temp must be replaced, never left |
| C4 | `RenderResult` gains a field (if chosen for WR-03) | `_refused` positional 6-arg build; tests call `._replace(counts=..)`/`._replace(figures=..)`; `summary_lines` forms test (:458-465) | no, if the new field has a default; a printed error line must not appear on a clean result | The form regex `^[a-z0-9_]+: (...\|[A-Z_]+)$` does not admit mixed-case class names. Test the error line's own form in the new file |
| C5 | `counts` keys | `::test_the_battery...` `list(result.counts) == list(CHECK_NAMES)`; `::test_two_real_renders...` `len(first.counts) == 12` (store leg) | yes if a 13th key is added | Never add a key to `counts`. Count a WR-03 hit into the failing step's existing check |
| C6 | detector names | `::test_the_detectors_are_imported_not_copied` (12 `(module, name)` ImportFrom pairs; no local def of those names; no `claim_` + `mismatches(` and no key-material pattern in the driver or this test file) | no, if the local `from ... import` lines in `check_counts`/`membership_problems`/`build_inputs` stay | Wrap at the call site only |
| C7 | new legs in `test_demo5_real_render.py` | the same `::test_the_detectors_are_imported_not_copied` (scans this file's own text for `claim_mismatches(` and `_KEY_MATERIAL_PATTERNS`) | yes if the new legs spell those | Fragment strings, as the file already does |
| **C8** | CR72-IN-02 guard removed | `test_run_service_store_gates.py::test_the_no_delete_gate_passes_a_clean_synthetic_store`, `::test_the_round_five_rules_are_load_bearing`, `::test_the_namespace_scope_rule_is_load_bearing`, `::test_every_scope_escape_found_in_review_is_reported_by_rule_c`, `::test_a_namespace_bound_in_a_class_body_is_reported`, `::test_the_module_allowlist_rules_are_load_bearing`, `::test_the_round_six_rules_are_load_bearing`; `test_v67_consumption_record.py::test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` | **YES, simulated: 8 failed, 140 passed** | Variant B, simulated: **148/148 passed**. Rename `"def publish(data, record_path):\n"` in `_CLEAN_STORE` (:1144) and `_PUBLISH_DEF` (consumption :183) to `_publish_exclusive`. Also passing: `test_v61_closing_packet.py -k selfkey` 3/3 (it imports store_gates) |
| C9 | CR72-IN-01 fold | `test_v67_run_package.py::test_the_overlap_normaliser...` (`len == 24`), `::test_the_win32_spelling_normalisation_is_load_bearing` (10 spelling rows, ASCII); `test_run_service_entry_gates.py` (closure, environment reads, writes, clock, discovery and outcome tokens over the entry source); `test_run_service_command.py` (reads ENTRY_PATH: AST, main-guard count, import closure); `test_run_service_applicability_pin.py::test_the_entry_cites_only_the_applicability_triple` and `::test_the_citation_source_check_is_load_bearing` (read the entry source); `tests/v62_closing_packet.py` code figures (`exit_codes` and the blob id of the entry at HEAD; self-consistent, and the committed-packet check is pinned at `packet_commit()`, not HEAD); `tests/v6_closing_packet.py` SERVICE_QUOTES (quoted entry text, none near `path_key`) | only `len == 24` → 25 | Fold with str methods only (no import, env read, clock or write). The docstring reword must not spell a discovery token (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`) or a bare outcome constant. All 24 existing rows keep their answers: ſ→S and ı→I are single-char uppers (measured) |
| C10 | CR72-IN-07 reader | `test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`, `::test_each_v67_sweep_rule_is_load_bearing` (both pin `len(V67_RULES) == 5` and pair rules with `V67_PLANTS`) | yes if a sixth rule is added | Report through the reader, not as a new rule |
| C11 | CR72-IN-08 HEAD read | `_draft`/`_draft_bytes` callers :1110, :1118, :1124, :1134, :1140 (`test_the_request_proof_is_load_bearing`) | no (HEAD bytes == working-tree bytes, measured) | Keep `None` → AssertionError |
| C12 | CR72-WR-03 real-tree leg | its own docstrings :1095-1098, :1150-1151 ("never asserted over the real worktree") | prose only | Amend the two docstrings in the same plan |
| C13 | R66-C07/C08 pins | other importers of profile_boundaries helpers: `test_demo1a_control_collectors.py:353-354`, `test_demo1a_control_evaluators.py`, `test_demo3_fixture_run_launcher.py`, `test_demo3_module_surface.py:30` (`_assigns_an_outcome`), `test_ems_v2_decision_reader_purity.py:261-268` (READER_NAMERS_TESTS, an exact set that includes profile_boundaries) | no (only constants, a set and a docstring change) | Keep the reader-name fragments (`"ems_v2_" + "decision_reader"`). Do not spell the reader name in a new file |
| C14 | RSG pins | `test_the_retained_path_gate_fires_on_a_planted_caller` | no | — |
| C15 | new test file | `test_suite_shard_partition.py` (every file in exactly one shard; collected ≥ AST floor), `test_suite_shard_six_tools.py` (estimates entry form), `test_run_service_pins.py`, `test_run_service_crash_matrix.py` (four run_service name lists), `test_ems_v2_output_regen.py`, `test_demo0_component_discovery.py` | yes if the file is not assigned or the estimates entry is malformed | shard-1 file list + estimates entry; 78-02 precedent for the `collected` bump |
| C16 | any test-file edit | `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (sweeps every `tests/**/*.py`; it bans a `monkeypatch` rebinding except as a parameter, so `with ... as monkeypatch` is out; `inspect`, `_state_of`/`_tree_state` rebinding; fragments `CONSUMPTION.json`, `AUDIT.md`, `demo1b-riskmvp-` outside homes; dynamic constructs in files naming `demo1b_run`); `test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` (string `v6.7-RISKMVP-CONSUMPTION`/`v6.7-MILESTONE-AUDIT`; fetch-module real path attributes; a `main`/`run`/`replay`/publish call by name with `repository_root=REPO_ROOT`) | yes, if violated | In the driver test, take the record name from `store.V67_CONSUMPTION_RECORD_NAME`, never pass `repository_root=REPO_ROOT` to a call named `main`, and use the `monkeypatch` fixture parameter or `MonkeyPatch.context() as patcher`. `test_demo1a_profile_boundaries.py` names `demo1b_run`, so no `sys.modules`/`globals`/`importlib`/`exec`/`eval`/`vars` there |
| C17 | any new src/test text | `test_lint_line_length_regression.py` (tracked `src/` and `tests/` lines ≤ 100 unless pinned) | yes on a long line | Lint the edited files; run the gate |
| C18 | `.planning/` and `CLAUDE.md` | `test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`; `.gitignore` is pinned by `test_demo1a_reconciliation.py` | yes on any edit | Do not touch either |

Byte-pinned regen candidates (computed by import at HEAD: `candidate_paths(committed_admission()[1])`, 19 paths). None
of the phase's targets is among them, and no `src/` path is either: `scripts/demo5_real_render.py`, both demo5 real
render tests, the new driver test, `run_service_entry.py`, `test_v67_run_package.py`,
`test_run_service_store_gates.py`, `test_v67_consumption_record.py`, `test_demo1a_profile_boundaries.py`,
`test_run_service_retained_gates.py`, `suite_shards.json`, `suite_estimates.json`.
`test_run_service_pins.py` byte-pins `{aa4_,demo1a_,demo1b_,demo2_,demo3_}*.py`, so `run_service_entry.py` is
outside it. Nothing else pins `run_service_entry.py` by line number or digest. The only blob-id use is the v62
packet's `@<blob10>`. It is computed from HEAD on both sides, and the committed packet is judged at
`packet_commit()`.

Bounded-history gates that do not see Phase 82 edits:
- `test_suite_shard_completeness_bound.py` (BOUND `e052f461...`) and `test_suite_shard_six_measurement.py` (past
  RUN_COMMITS);
- `test_suite_shard_completeness.py::removed_tests`, which reports a removed or renamed top-level `def test_*` under
  `tests/` and `scripts/`. So no plan renames or removes an existing test function.

## Architecture Patterns

### Pattern 1: the fixture driver run (for `test_main_exit_codes_and_fail_closed_order`)
- Build one retained run under a module-scoped `tmp_path_factory` directory with `demo5_run_fixtures.retained_run`.
  Also write the matching record with `write_matching_record(..., TEST_AUTHORIZATION)`. These are the same builders
  `demo5_report_support.build_fixture_renders` uses (about 2 s per run).
- Store root: `sorted((base/"retained").glob("case*/store"))[0]`. Case repository root: `store_root.parent/"repo"`
  (`_require_root` refuses a store inside the repository root, so keep them apart).
- `build_inputs` also reads `repository_root/tests/demo3_run_fixtures/clean/manifest.json` and
  `repository_root/.planning/<store.V67_CONSUMPTION_RECORD_NAME>`. Write the clean manifest bytes
  (`demo5_run_fixtures.CLEAN_MANIFEST_PATH.read_bytes()`) and the matching record bytes into the case repository.
- The retained child is `stage1.build_retained_set(...)["root"]`. Pass `retained_parent=root.parent` and
  `retained_child_name=root.name`.
- `figures` for exit 0: derive them in memory from the same inputs with `DRIVER["derived_figures"]` and
  `DRIVER["reverified_rows"]`.
- One plant per leg:
  - 0: clean;
  - 2: `render_fn` that differs per call (`RENDER_NOT_BYTE_IDENTICAL`, the existing pattern at :372-377);
  - 3: `figures={**derived, "controls": n + 1}`;
  - 4: `render_fn` that writes one file into the tmp store, then returns the real render;
  - 5: non-empty output dir, and output dir inside `store_root`;
  - 6: `module_file=str(tmp/"elsewhere"/"__init__.py")` and `module_file=None`.

  After every non-zero exit, assert the output dir holds no file, temp included. Assert the order too: a 6 plant
  that is also non-empty returns 6, and a 5 plant that would also be 4 returns 5 with no listing line printed.

### Pattern 2: in-memory detector-call proof (IN-02)
`check_counts` imports its detectors at call time (`from demo5_report_support import ...`, :227-237). Patching the
attribute on the home module (`support.redaction_problems`, `test_demo5_report.section_problems`, ...) with a counting
wrapper is therefore seen by the driver. The driver puts `tests/` on `sys.path`, so it shares the same module objects.
- Run `DRIVER["render_checked"]` on the `retained_matching` fixture with derived figures, and assert each wrapped name
  was called at least once.
- Pair it with an AST check over the whole driver module: each of the 12 names is either a `Call.func` or the first
  positional argument of a `_guarded(...)` call. A detector merely imported and never called fails both halves.

### Anti-patterns
- Rebinding module globals of a `runpy` copy. `DRIVER[...] = x` never reaches `main`: `run_path` returns a copy, so
  use injection.
- A blanket `except Exception` around the whole of `main`. It would swallow the exit-6/5 refusals' ordering and could
  hide `build_inputs` failures as hits, which goes beyond D82-02's list.
- `os.replace`/`tempfile` in the driver. They break C2.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Fixture stores | a hand-made store tree | `demo5_run_fixtures.retained_run`, `write_matching_record`, `stage1.build_retained_set` | real run-service output; `_require_root` and the store readers accept it |
| HEAD reads | a new `git show` wrapper | `packet46.blob_at` (`tests/v6_closing_packet.py:137`) | `text=True` decodes cp1252 (memory); `blob_at` returns bytes |
| Win32 overlap in src | a second normaliser | `run_service_entry.path_key` (edit :1007 in place) | one normaliser, pinned by R72-07 |
| Listing digests | — | the driver's own `listing`/`listing_digest` | pinned by the record legs |

## Common Pitfalls

1. **Driver import allowlist (C2).** A new `import os` turns
   `test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist` red. Warning sign: `os.replace` in the diff.
2. **The shadow check follows the injected root.** If `main` checks `shadow_problems(module_file, repository_root)`,
   every tmp leg returns 6. Check against the driver's own `REPO_ROOT`, and inject `module_file`.
3. **Absent figures (C1).** The IN-01 fix silently reds three non-store legs that are outside every verify set unless
   Q-A is ruled. Warning sign: `figures=None` in `_result`/`_counts`.
4. **"Called" vs "passed".** Ten detectors are passed to `_guarded`, not called. `section` is called in
   `membership_problems` and `store_records` in `build_inputs`. An AST check limited to `ast.Call.func` inside
   `check_counts` fails on HEAD.
5. **Exception text leaks.** Printing `repr(error)` or `str(error)` leaks paths and values. Print the class name only,
   and make the test plant a path and a value in the message.
6. **Real store touched by a test.** Never pass the module-constant roots in the new file, and never call `resolve()`
   on them there. Every leg passes `tmp_path` roots, and the file reads nothing under `C:/temp/v67-run`.
7. **A sixth v67 sweep rule (C10).** `len(V67_RULES) == 5` is pinned twice.
8. **The CR72-IN-02 synthetic store (C8).** The guard removal alone reds 8 tests.
9. **Profile-boundaries ordering.** 82-02 adds a node to `test_demo1a_profile_boundaries.py`, whose two CLRS-03 nodes
   stay red until 82-03. A whole-file run in 82-02 shows `2 failed`. Pre-register those two as expected red in
   82-02, or select with `-k`.
10. **Piped exit codes.** `| tail` hides pytest's exit (memory). Read the summary line, never a piped `$?`.
11. **Shard manifest form.** `partition_problems` requires each shard's `files` list to be sorted, so insert
    `tests/test_demo5_real_render_driver.py` right after `tests/test_demo5_real_render.py`.
    `discover_test_files` walks the disk, not the git index, so the file is unassigned from the moment it
    exists. Create it and its shard-1 entry in the same task.
    - The estimates entry's `summary_line` must parse as a passing run with no `failed`, for example
      `7 passed in 4.12s`.
    - Its `seconds` must equal that figure.
    - Its `path` must already be in the manifest.
    - Entries are kept in path order.
    - Both JSON files are LF-only with a trailing LF (measured). `test_suite_shard_six_tools.py` asserts
      `"\r" not in` the estimates file.
12. **The IN-03 docstring.** CR78-IN-03 notes that the shadow check runs after every `hayes_verify` import, so
    it reports a shadow but does not prevent the shadowing code from executing. Any docstring the plan writes
    for `shadow_problems` must not claim prevention.
13. **Long pytest in the foreground.** Crash matrix about 264 s, v6 closing packet about 270 s, regen and the
    applicability pin about 72 s each. Run anything over a minute in the background (executor watchdog), one at a time.

## Code Examples

```python
# CR72-IN-01, run_service_entry.py:1007 (shape)
def _fold(name: str) -> str:
    """Upper-case one code point to one code point; a code point whose upper case is longer is kept."""
    return "".join(c.upper() if len(c.upper()) == 1 else c for c in name)
# return (_fold(drive), *(_fold(name) for name in kept))
# New OVERLAP_TABLE row: ("C:/s/\u00df", "C:/s/SS/retained", False)
```

```python
# CR78-WR-02, deliver (shape; pathlib only)
target = output_dir / name
partial = output_dir / ("." + name + ".partial")
try:
    partial.write_bytes(result.text.encode("utf-8"))
    if _sha256(partial.read_bytes()) != result.sha256:
        raise RuntimeError("written bytes differ")
    partial.replace(target)
finally:
    partial.unlink(missing_ok=True)
```

## Runtime State Inventory

Not a rename or migration phase. Stored data: none. Live service config: none. OS-registered state: none.
Secrets/env: none read or written. The driver reads no environment, and the new test passes everything as keywords.
Build artifacts: none. The `tests/__pycache__` `.pyc` files regenerate. Verified by reading the edit list.

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|-------|---------|---------------|
| A1 | D82-04's "injectable roots" may include `run_id`, `retained_child_name`, `figures`, `module_file`, `render_fn` keywords, all defaulting to today's values | Driver map | Without them, exits 0, 4 and 6 cannot be driven over `tmp_path`. If the developer reads D82-04 narrowly, ask before 82-01 |
| A2 | A non-refusal exception raised by the render function itself (not a detector, figure, re-verification or results step) should also be a hit (exit 3) rather than exit 1 | FIX row 3 | D82-02 names only check steps. Exit 1 is outside the SC1 set. `[ASSUMED]`, so ask, or leave the render function uncaught and record it |
| A3 | Failures in `build_inputs`/`listing` (missing store file) stay uncaught (traceback, exit 1) | Driver map | Out of D82-02's list; a traceback can print a path. Not a Phase 82 row; carry it to the Phase 83 table if wanted |
| A4 | Bumping shard-1 `collected`/`unsharded_collected` by the new file's count follows the 78-01 precedent (`6152ebf1a8`: the file is added to shard-1, `collected` 286 → 298, `unsharded_collected` 9942 → 9954, and an estimates entry `12 passed in 2.40s` is inserted in path order). 78-02 bumped again for added legs; Phase 81 added legs without a bump | G7 | Neither bump is required by `count_problems` (headroom 68). Either choice passes |

## Open Questions (pre-dispatch; for the developer through the orchestrator) (RESOLVED)

All four were resolved by the developer on 2026-12-10: Q-A by R82-P1, Q-B by R82-P2, Q-C by R82-P3 and Q-D by
R82-P4, each in `82-PLANNING-RULINGS.md` (`236fe555b0`). A3 was not asked and is not ruled.

- **Q-A, the IN-01 collision (C1).**
  - What we know: 3 non-store legs go red unless `_result`/`_counts` supply figures, and D82-05 authorizes only two
    nodes of that file.
  - Recommendation: "Run the 14 non-store legs in 82-01 (Recommended)". The selection is
    `-k "not real_render_matches and not two_real_renders and not inputs_are_unchanged"`: 14 passed in 3.24 s at HEAD,
    no store read. The alternative is the Phase 83 suite as their first run.
- **Q-B, D82-08's attribute set.**
  - Measured: three constants are read (`WORKFLOW_SLOTS`, `RETAINED_SOURCE_PREFIX`, `ORIGIN_RETAINED`), and none is
    called.
  - Recommendation: "Pin the three measured constants (Recommended)". Otherwise the ruled assertion is red on
    unedited demo5 src.
- **Q-C, the CR72-IN-02 fixture rename (C8).**
  - Recommendation: "Rename `_CLEAN_STORE`'s caller to `_publish_exclusive` (Recommended)", simulated 148/148.
- **Q-D, A1/A2.** Confirm the `main` keyword set and the render-function exception handling.

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (never bare python) |
| git (read-only `cat-file`, `ls-files`) | IN-08 HEAD read, tracked-module sets | yes | — | — |
| Local store `C:/temp/v67-run/store`, `retained-parent` | the WR-05 probe only | directories present (Phase 79/81 runs). This session did not list them. While probing `Path.resolve` semantics, one `resolve()` call touched the store root's path metadata (no file read) | — | the leg skips. Under D82-05 a skip is a STOP |

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (venv), plugin `-p tests.aa4_suite_netblock` |
| Config file | repository pytest config (unchanged); no `--basetemp` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <node ids>` |
| Full suite | never in this phase (hours); Phase 83 owns it |

### Phase Requirements → Test Map

| Req / row | Behaviour | Test | Command (prefix `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`) | Exists? |
|---|---|---|---|---|
| CLDRV-01 WR-01 | overlap refused, exit 5 | `test_the_output_dir_may_not_overlap_an_input_root` | `tests/test_demo5_real_render_driver.py` | Wave 0: new file |
| CLDRV-01 WR-02 | no write after a failed check | `test_a_failed_input_check_leaves_no_render` | same | new |
| CLDRV-01 WR-03 | exception is a hit, class name only | `test_an_unexpected_exception_is_a_hit_not_a_traceback` | same | new |
| CLDRV-01 WR-04 | exits 0/2/3/4/5/6 and order over `tmp_path` | `test_main_exit_codes_and_fail_closed_order` | same | new |
| CLDRV-01 IN-01 | absent figures are a hit | `test_absent_figures_are_not_a_clean_zero` | same | new |
| CLDRV-01 IN-03 | `None` `__file__` is shadowed | `test_a_missing_module_file_is_shadowed` | same | new |
| CLDRV-02 IN-02 | each detector is called | `test_each_imported_detector_is_called` | `tests/test_demo5_real_render.py -k each_imported_detector_is_called` | new leg |
| CLDRV-02 WR-05 | render between listings | `test_the_inputs_are_unchanged_by_the_render` | `tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render` (once, last in 82-01; store read) | edit |
| CLRS-01 IN-01 | ß/SS row False | the R72-07 table test | `tests/test_v67_run_package.py::test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory` | edit |
| CLRS-01 IN-02 | single stray caught | `test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` | `tests/test_v67_consumption_record.py::test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` | edit |
| CLRS-01 IN-07 | undecodable reported | `test_a_non_utf8_test_file_is_reported_not_raised` | `tests/test_v67_consumption_record.py -k non_utf8` | new |
| CLRS-01 IN-08 | drafts from HEAD | the two `*_proven_against_head`/`..._derived_schema_only` + `test_a_working_tree_only_draft_change_does_not_pass` | `tests/test_v67_run_package.py -k "draft"` | edit + new |
| CLRS-01 WR-03 | real-tree bypass list empty | `test_no_untracked_module_bypasses_the_fallback` | `tests/test_demo1a_profile_boundaries.py::test_no_untracked_module_bypasses_the_fallback` | new |
| CLRS-03 | four pins | the four nodes (§ G1-G4) | `tests/test_demo1a_profile_boundaries.py tests/test_run_service_retained_gates.py` | edit (red at HEAD) |

### Per-plan verify sets (collected counts measured at HEAD)

**82-01** (driver; adds one test file):
1. `tests/test_demo5_real_render_driver.py` (new; it also supplies its own single-file run for the estimates entry).
2. `tests/test_demo5_real_render.py -k each_imported_detector_is_called` (D82-05). If Q-A is ruled "run",
   use the 14-leg non-store selection instead, which includes the new leg.
3. CLGOV-01 gates:
   - `tests/test_run_service_pins.py` (9);
   - `tests/test_demo0_component_discovery.py` (13);
   - `tests/test_suite_shard_partition.py` (11);
   - `tests/test_suite_shard_six_tools.py` (45, the estimates form);
   - `tests/test_ems_v2_output_regen.py` (56; background);
   - `tests/test_run_service_crash_matrix.py` (696; background, about 264 s);
   - `tests/test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`.
4. Sweeps over the new file:
   - `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`;
   - `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`.
5. `tests/test_lint_line_length_regression.py` (8). Lint only the driver and the two test files.
6. **Last:** `tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render`, once (D82-05). A skip or
   a fail is a STOP.

**82-02** (CR72; edits `run_service_entry.py` and four test files):
1. `tests/test_v67_run_package.py` (40 → 41 with the new leg; ß row inside the existing table test).
2. `tests/test_v67_consumption_record.py` (20 → 21).
3. `tests/test_run_service_store_gates.py` (128).
4. `tests/test_demo1a_profile_boundaries.py -k "untracked or routing_population"` (the new leg and the stub legs).
   The whole file shows the two pre-registered CLRS-03 reds until 82-03.
5. `tests/test_v61_closing_packet.py -k selfkey` (3; it imports store_gates).
6. Importers of `BANNED_CALLS`/`environment_reads` from store_gates: `tests/test_run_service_entry_gates.py` (19),
   `tests/test_run_service_recovery_gates.py`, `tests/test_run_service_terminal_gates.py`.
7. Entry-edit gates:
   - `tests/test_run_service_crash_matrix.py` (696; background);
   - `tests/test_ems_v2_output_regen.py` (56);
   - `tests/test_run_service_applicability_pin.py` (51; about 72 s);
   - `tests/test_run_service_command.py` (21; reads ENTRY_PATH);
   - `tests/test_v62_closing_packet.py` (24; about 96 s; expect exactly the R71-E1 red
     `test_the_committed_packet_is_the_render_of_the_committed_inputs`, 1 failed, 23 passed);
   - `tests/test_v6_closing_packet.py` (50; about 270 s; background);
   - `tests/test_demo0_component_discovery.py` (13; src text edited).
8. Both consumption sweeps (as in 82-01).
9. `tests/test_lint_line_length_regression.py`.

**82-03** (four pins):
1. `tests/test_demo1a_profile_boundaries.py` (29 → 30 after 82-02; all green).
2. `tests/test_run_service_retained_gates.py` (14; all green).
3. `tests/test_ems_v2_decision_reader_purity.py` (READER_NAMERS_TESTS includes profile_boundaries).
4. `tests/test_demo3_module_surface.py` and `tests/test_demo1a_control_collectors.py` (they import profile_boundaries
   helpers).
5. `tests/test_demo5_purity.py` (14; CLOSURE_PINS unchanged).
6. Both consumption sweeps.
7. `tests/test_lint_line_length_regression.py`.

### Sampling Rate
- **Per task commit:** the touched file's nodes plus the line-length gate.
- **Per plan:** the verify set above. Every run over a minute goes in the background, one pytest at a time.
- **Phase gate:** all verify sets green, and the 82-01 store-leg probe PASSED. The full suite is Phase 83's.

### Wave 0 Gaps
- [ ] `tests/test_demo5_real_render_driver.py`: created in 82-01. Shard-1 entry in `tests/suite_shards.json`, plus an
  estimates entry from its own single-file run.
- No framework or fixture gaps. `demo5_run_fixtures.py` and `demo5_report_support.py` exist.

## Security Domain

| ASVS | Applies | Control |
|------|---------|---------|
| V5 Input validation | yes | the output-dir overlap refusal; the store readers' `_require_root` |
| V7 Error handling/logging | yes | class-name-only error lines; no traceback, path or value (D82-02) |
| V12 Files/resources | yes | write only after every check, temp plus replace, never into an input root |
| V2/V3/V4/V6 | no | no auth, session, access control or new crypto (sha256 over content only) |

### Threat register (every `mitigate` row names its enforcing test)

| Threat | STRIDE | Disposition | Enforcing check |
|---|---|---|---|
| Render written into the store, retained parent or repo (an input changed by the output) | Tampering | mitigate | `test_the_output_dir_may_not_overlap_an_input_root` |
| Render written although an input changed during the run | Tampering / Repudiation | mitigate | `test_a_failed_input_check_leaves_no_render`; `test_main_exit_codes_and_fail_closed_order` |
| Partial render left at the final name | Tampering | mitigate | `test_a_clean_result_is_written_once_as_bytes` (single `r.md`, bytes re-hashed) + the new driver legs asserting an empty dir after each non-zero exit |
| Exception traceback leaks a path or value | Information disclosure | mitigate | `test_an_unexpected_exception_is_a_hit_not_a_traceback` |
| Absent figures read as clean | Tampering | mitigate | `test_absent_figures_are_not_a_clean_zero` |
| Shadowed or missing package runs the wrong code (T-1-28) | Spoofing | mitigate | `test_a_missing_module_file_is_shadowed`; `test_the_driver_refuses_a_shadowed_package` |
| A test reads the real store | Information disclosure / scope | mitigate | `test_main_exit_codes_and_fail_closed_order` (tmp roots); `test_no_test_writes_the_real_v67_record` (rule d: a `main(... repository_root=REPO_ROOT)` call is refused) |
| A detector imported but never run | Repudiation | mitigate | `test_each_imported_detector_is_called` |
| Render changes inputs unseen | Tampering | mitigate | `test_the_inputs_are_unchanged_by_the_render` (the store probe, D82-05) |
| ß/ﬁ full-case fold gives a false overlap | Denial of service (fail-closed false positive) | mitigate | the R72-07 table test with the ß/SS row |
| A stray `_remove_temporary` caller at count 1 | Tampering | mitigate | `test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` (single-stray plant) |
| A non-UTF-8 test file aborts the sweep | Denial of service | mitigate | `test_a_non_utf8_test_file_is_reported_not_raised` |
| An uncommitted draft passes as proven | Repudiation | mitigate | `test_a_working_tree_only_draft_change_does_not_pass` |
| An untracked outcome-assigning module bypasses the fallback | Elevation | mitigate | `test_no_untracked_module_bypasses_the_fallback` |
| Wave 2D work reddens CR72-WR-03 for unrelated reasons | — (availability of the gate) | accept | D82-06 ruling (82-CONTEXT, docstring states the exposure) |
| A non-demo5 module slips in under a bumped pin | Elevation | mitigate | `test_the_module_scope_figures_are_the_measured_set` (names pinned) + `test_the_outside_glob_routing_exemptions_are_the_measured_set` (set equality) |
| A new importer of the retained module | Elevation | mitigate | `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` (exactly `['demo5_labels.py']` + the labels AST assertion); `test_the_retained_path_gate_is_load_bearing` |
| Governance drift: a run_service module, a regen candidate, CLAUDE.md/.gitignore, Phase 15 token, a shard gap | Elevation (process) | mitigate | `test_run_service_pins.py`, `test_run_service_crash_matrix.py`, `test_ems_v2_output_regen.py`, `test_demo0_component_discovery.py`, `test_suite_shard_partition.py`, `test_claude_md_is_unchanged_over_committed_trees` |
| Banned constructs in a new test (`as monkeypatch`, record fragments, real-root runs) | Tampering | mitigate | `test_no_test_writes_the_real_consumption_record`; `test_no_test_writes_the_real_v67_record` |

## Sources

### Primary (HIGH; read or run in this session at HEAD `7225f53506`)
- `scripts/demo5_real_render.py` (whole), `tests/test_demo5_real_render.py` (whole), `tests/demo5_report_support.py`, `tests/demo5_run_fixtures.py`
- `src/hayes_verify/run_service_entry.py:970-1045`, `src/hayes_verify/demo5_labels.py` (AST census), `demo5_read_model.py:120-135`, `demo5_semantics.py:25-40`, `run_service_retained.py:59-62`, `run_service_store.py:337-341, 375-409, 620-715`
- `tests/test_demo1a_profile_boundaries.py:510-710, 1040-1210, 1425-1560`; `tests/test_run_service_retained_gates.py:1-195`; `tests/test_v67_run_package.py:225-275, 560-660, 1030-1150`; `tests/test_v67_consumption_record.py:180-240, 560-800`; `tests/test_run_service_store_gates.py:100-115, 975-1020, 1125-1170, 1300-1330, 1635-1685, 2300-2355, 3241-3265, 3525-3535`
- `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py:263-380`, `tests/test_suite_shard_completeness*.py`, `tests/v62_closing_packet.py`, `tests/v6_closing_packet.py`, `tests/test_v62_closing_packet.py`, `tests/test_v61_closing_packet.py`, `tests/test_demo1b_consumption_record.py`, `tests/test_ems_v2_output_regen.py:1374-1390`
- `.planning/REQUIREMENTS.md:197-268`, `.planning/ROADMAP.md:3740-3769`, `.planning/research/v7.1/RESEARCH.md` (§ 2 traps, § 3 rows, § 5, § 7), `80-SITTING-RULINGS.md` R80-33..R80-40, `79-BASELINE-FINDINGS.md`, `78-CONTEXT.md` D78-10, `81-EXECUTION-RULINGS.md`
- In-memory simulations (scratchpad scripts, no file edited): CR72-IN-02 naive (8 failed / 140 passed), variant B (148 passed; SELFKEY 3 passed); CR78-IN-01 (3 failed / 11 passed)

### Not verified
- The WR-05 store-leg probe, the 82-01 executor's to run.
- Whether the real store listing stays at 11/14 rows after a render. The Phase 79 baseline PASSED the existing leg.

## Metadata

**Confidence breakdown:**
- Code sites and drift: HIGH (re-read at HEAD).
- Collisions: HIGH. Two simulated, the rest read.
- CLRS-03 targets: HIGH (measured by import).
- Driver design: MEDIUM. Assumptions A1/A2 need confirmation.

**Research date:** 2026-12-10
**Valid until:** the next commit touching any listed file (pins are HEAD-specific)
