# Phase 82: Driver & Run-Service Test Hardening - Context

**Gathered:** 2026-12-10
**Status:** Ready for planning

<domain>
## Phase Boundary

The real-render driver `scripts/demo5_real_render.py` fails closed, and its exit codes are tested over `tmp_path`
fixture stores, never the real store. `tests/test_demo5_real_render.py` checks what it claims. The CR72 run-service
and governance-test gaps are closed. The four Phase 79 baseline pins ruled "Fix in Phase 82" (R80-33..R80-36) are
updated.

The row set is fixed. The Phase 80 sitting accepted all 32 ACCEPT rows and declined none (C80-S 1f7073b217), so the
scope is exactly CLDRV-01, CLDRV-02, CLRS-01 and CLRS-03 as written in `.planning/REQUIREMENTS.md`:

- CR78-WR-01..05; CR78-IN-01, CR78-IN-02, CR78-IN-03
- CR72-WR-03; CR72-IN-01, CR72-IN-02, CR72-IN-07, CR72-IN-08
- R66-C07 (R80-33), R66-C08 (R80-34), RSG-STAGE-TWO (R80-35), RSG-GATE (R80-36)

CR81-WR-01..05 and CR81-IN-01..07 are NOT in scope (D82-10).

</domain>

<decisions>
## Implementation Decisions

### Driver: order and exit codes (CLDRV-01)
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

### Real-render test (CLDRV-02)
- **D82-05:** Both new legs in `tests/test_demo5_real_render.py` run in 82-01's verify set, once each:
  - `test_each_imported_detector_is_called` (no store) with `-k`;
  - `test_the_inputs_are_unchanged_by_the_render` (a read-only store leg) once, as a probe in 82-01's last verify
    set, the way D81-06 probed the pin.

  This overrides D78-10 for those two nodes in that one place only. Every other store leg stays suite-only. If the
  store leg skips or fails, the executor STOPs and the developer rules.

### CR72-WR-03 Wave 2D exposure (CLRS-01)
- **D82-06:** Written as REQUIREMENTS states. `test_no_untracked_module_bypasses_the_fallback` asserts
  `untracked_fallback_bypasses() == []` over the real tree. Its docstring names the exposure: Wave 2D's untracked
  `evaluator_registry.py` is in the population, and unrelated Wave 2D work could turn the test red. It is green at
  HEAD (RESEARCH.md row CR72-WR-03).

### Stale pins (CLRS-03)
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

### Plan split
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

### Out of scope
- **D82-10:** CR81-WR-01..05 and CR81-IN-01..07 stay out of Phase 82. Each is FIXED or ACCEPTED by developer ruling
  at the Phase 83 disposition table (CLEND-02).

### Carried forward (not re-asked)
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

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope and rulings
- `.planning/ROADMAP.md` § Phase 82: the goal and SC1-SC4.
- `.planning/REQUIREMENTS.md` § CLDRV, § CLRS and § CLGOV: the named tests per row, and the CLGOV-01 gate list.
- `.planning/research/v7.1/RESEARCH.md` rows CR78-WR-01..05, CR78-IN-01..03, CR72-WR-03, CR72-IN-01/02/07/08
  (file:line evidence and fix shape), § 7 uncertain points, and the traps list (traps 1-7, 11-13).
- `.planning/phases/80-disposition-sitting-record-only-retirement/80-SITTING-RULINGS.md` and `80-SITTING-PACKET.md`
  P80-33..P80-36: the CLRS-03 routing.
- `.planning/phases/79-baseline-suite-shard-measurement/`: the baseline findings for the four CLRS-03 nodes.
- `.planning/v7.1-MILESTONE-START-RULINGS.md`: Q6 and Q8.
- `CLAUDE.md`: threat-model rule, environment invariants, scope.

### Source review records
- `.planning/phases/78-the-one-real-render/78-REVIEW.md`: CR78-*.
- The Phase 72 review: CR72-*, as cited in RESEARCH.md.
- `.planning/phases/81-demo5-contract-hardening/81-CONTEXT.md`: D81-06, the probe precedent for D82-05.

### Code
- `scripts/demo5_real_render.py`:
  - `_guarded` :208;
  - `check_counts` :216;
  - `render_checked` :296;
  - `deliver` :329;
  - `shadow_problems` :358;
  - `main` :391-436;
  - `STORE_ROOT` :36.
- `tests/test_demo5_real_render.py`:
  - `test_the_detectors_are_imported_not_copied` :476;
  - `test_the_inputs_are_unchanged_by_the_render` :539.
- `src/hayes_verify/run_service_entry.py` :1007 (`name.upper()`); `paths_overlap`.
- `tests/test_v67_run_package.py` :633-641 (the R72-07 table), :1041-1045 (`_draft_bytes`), :1109.
- `tests/test_v67_consumption_record.py` :202, :728-756.
- `tests/test_run_service_store_gates.py` :1010-1014.
- `tests/test_demo1a_profile_boundaries.py`:
  - :1086 (outside-glob exemptions);
  - :1141-1200 (`untracked_fallback_bypasses` and its stubs);
  - :1433 (module-scope figures and the Phase 29 bump precedent in its docstring).
- `tests/test_run_service_retained_gates.py` :129-151 (importers == []), :160.
- `src/hayes_verify/demo5_labels.py` :88 (`from hayes_verify import run_service_retained as retained`).

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `run_service_entry.paths_overlap` already implements the win32 overlap check. CR78-WR-01 can call it, or the
  driver can carry its own check.
- `packet46.blob_at(REPO_ROOT, "HEAD", ...)`, as `_v66_text` uses it, is the HEAD-read pattern for CR72-IN-08.
- `untracked_fallback_bypasses()` already exists, with stub legs. CR72-WR-03 adds only the real-tree assertion.

### Established Patterns
- The driver prints hashes, counts, codes and listing rows only, never render text.
- `runpy.run_path` returns a copy of the globals, so patching them does not reach `main`. That is why D82-04 uses
  injectable roots.
- Tripwire pins are bumped by ruling with the new names pinned (Phase 29, Phase 30 D30-06).

### Integration Points
- Only `demo5_labels.py` imports `run_service_retained` outside the run-service pair (measured 2026-12-10).
- The new driver test file must be placed in shard-1 and given an estimates entry, or `test_suite_shard_partition.py`
  goes red.

</code_context>

<specifics>
## Specific Ideas

- Every exit code keeps its existing meaning. The fixes change when the driver writes, not what any exit means.
- The store leg probe in 82-01 exists so that a broken WR-05 render-between-listings shows up within this phase,
  not hours into the Phase 83 suite.

</specifics>

<deferred>
## Deferred Ideas

- CR81-WR-01..05 and CR81-IN-01..07: to the Phase 83 disposition table (D82-10).

</deferred>

---

*Phase: 82-driver-run-service-test-hardening*
*Context gathered: 2026-12-10*
