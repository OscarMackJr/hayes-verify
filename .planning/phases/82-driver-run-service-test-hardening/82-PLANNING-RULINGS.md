# Phase 82 planning rulings

Asked by the orchestrator through AskUserQuestion on 2026-12-10, during /gsd-plan-phase 82, after
82-RESEARCH.md reported three collisions and two open assumptions (§ Open Questions Q-A..Q-D). The
selections below are the developer's, verbatim. The agent prepared the questions and options, but did
not rule on them. Each ruling closes only what its question named.

## R82-P1: Q-A, the CR78-IN-01 helper edit

- **Question:** CR78-IN-01 makes absent figures a hit. That turns three existing non-store tests in
  `tests/test_demo5_real_render.py` red unless their `_result`/`_counts` helpers supply figures:
  `test_the_battery_passes_every_fixture_render`, `test_each_check_fires_on_its_plant` and
  `test_a_clean_result_is_written_once_as_bytes`. D82-05 lets only two nodes of that file run in 82-01.
  How should the helper edit be verified?
- **Options, in order:**
  1. Run 14 non-store legs (Recommended)
  2. Phase 83 suite first
  3. STOP in 82-01
- **Selection:** "Run 14 non-store legs (Recommended)"
- **Effect:** 82-01 edits `_result`/`_counts` to supply fixture-derived figures. Its verify set runs the
  file's 14 non-store tests with
  `-k "not real_render_matches and not two_real_renders and not inputs_are_unchanged"` (14 passed in
  3.24 s at HEAD, no store read). This extends D82-05 for those non-store nodes only. Every store leg
  except the D82-05 probe stays suite-only.

## R82-P2: Q-B, the D82-08 attribute set

- **Question:** D82-08 says `demo5_labels.py` reads only `WORKFLOW_SLOTS` from
  `run_service_retained`. At HEAD it reads three constants and calls none of them: `WORKFLOW_SLOTS`
  (:299), `RETAINED_SOURCE_PREFIX` (:316) and `ORIGIN_RETAINED` (:453), all present since
  `4847ce7a97`. Which set should the AST assertion pin?
- **Options, in order:**
  1. Pin three constants (Recommended)
  2. Read-only, any attribute
  3. STOP in 82-03
- **Selection:** "Pin three constants (Recommended)"
- **Effect:** 82-03's AST assertion is that `demo5_labels.py` reads exactly
  {`WORKFLOW_SLOTS`, `RETAINED_SOURCE_PREFIX`, `ORIGIN_RETAINED`} from `run_service_retained`, as
  attributes, calls none of them, and calls neither the demo3 build nor `build_document`. This
  supersedes D82-08's "only `WORKFLOW_SLOTS`" wording, and nothing else in D82-08. demo5 src is still
  not edited.

## R82-P3: Q-C, the CR72-IN-02 fixture rename

- **Question:** The CR72-IN-02 fix removes the `len(remove_calls) > 1 and` guard. On its own that turns
  8 existing tests red (7 in `test_run_service_store_gates.py`, 1 in `test_v67_consumption_record.py`)
  because the synthetic `_CLEAN_STORE`'s single caller, `publish`, is not on the allowlist. A rename to
  `_publish_exclusive` in `_CLEAN_STORE` (:1144) and `_PUBLISH_DEF` (consumption :183) was simulated at
  148/148. Approve the fixture rename?
- **Options, in order:**
  1. Rename the fixture caller (Recommended)
  2. Add publish to allowlist
  3. STOP in 82-02
- **Selection:** "Rename the fixture caller (Recommended)"
- **Effect:** 82-02 removes the guard and renames `def publish(` to `def _publish_exclusive(` in
  `_CLEAN_STORE` (`tests/test_run_service_store_gates.py`) and in `_PUBLISH_DEF`
  (`tests/test_v67_consumption_record.py`). Both are named edits to existing fixture text, and this
  ruling covers exactly those two. The production allowlist is not changed.

## R82-P4: Q-D, the `main` keywords and render-function exceptions (A1/A2)

- **Question:** To drive exits 0/4/6 over `tmp_path`, `main()` needs keyword parameters beyond the
  roots: `run_id`, `retained_child_name`, `figures`, `module_file` and `render_fn`, each defaulting to
  today's value. The shadow check stays bound to the driver's own `REPO_ROOT`. If the render function
  itself raises a non-refusal exception, should that be a hit?
- **Options, in order:**
  1. Wide keywords; render error = exit 3 (Recommended)
  2. Wide keywords; render error uncaught
  3. Roots only (narrow D82-04)
- **Selection:** "Wide keywords; render error = exit 3 (Recommended)"
- **Effect:** 82-01 gives `main` the full keyword set (A1), with defaults equal to today's module values.
  The shadow check stays bound to the driver's own `REPO_ROOT`. A non-refusal exception raised by the
  render function counts as one hit (exit 3), and only its class name is printed (A2). The exit set
  0/2/3/4/5/6 stays exact. A3 (uncaught `build_inputs`/`listing` failures) was not asked and is not
  ruled. It stays out of Phase 82.
