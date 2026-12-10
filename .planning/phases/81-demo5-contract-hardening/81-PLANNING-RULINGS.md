# Phase 81 planning rulings

Asked by the orchestrator through AskUserQuestion on 2026-12-09, during /gsd-plan-phase 81, after
81-RESEARCH.md reported three collisions. The selections below are the developer's, verbatim. The
agent prepared the questions and options, but did not rule on them. Each ruling closes only what its
question named.

## R81-P1: IN-07 `$id` rename

- **Question:** IN-07 asks for the results schema's `$id` to be renamed. That collides with
  `tests/test_demo5_results_schema.py:387-388`, which lowercases `$id` and asserts 'result' is not in
  it. Phase 76-05 picked READ_MODEL on purpose. The discovery code it guards against is
  case-sensitive. How should IN-07 proceed?
- **Options, in order:**
  1. Rename; drop .lower() (Recommended)
  2. Keep READ_MODEL $id
  3. STOP in 81-03
- **Selection:** "Rename; drop .lower() (Recommended)"
- **Effect:** 81-03 renames `$id` and edits the assertion at :387-388 to a case-sensitive check that
  matches discovery. This is one forced assertion edit, and this ruling covers it.

## R81-P2: GI-05 and the R76-P3 `nulled` contrast leg

- **Question:** GI-05 refuses a changed cited digest under a null `retained_set_sha256`, with
  ORIGIN_RECORD_UNKNOWN. The R76-P3 'nulled' leg of `test_the_phase_75_origin_rule_contrast`
  (`tests/test_demo5_labels.py:836-839`) asserts that this case reads 'synthetic fixture' with no
  refusal, and `demo5_labels.py:41-48` documents 'no refusal is added'. How should GI-05 proceed?
- **Options, in order:**
  1. Refuse; amend the leg (Recommended)
  2. Keep R76-P3
  3. STOP in 81-02
- **Selection:** "Refuse; amend the leg (Recommended)"
- **Effect:** 81-02 makes the following changes:
  - The `nulled` leg now expects a refusal with code ORIGIN_RECORD_UNKNOWN.
  - The comment at :818-820 and the labels docstring at :41-48 are updated to match.
  - R76-P3 is superseded for that one leg only.

## R81-P3: real-render hygiene nodes

- **Question:** The ruled pin test (`test_the_real_render_matches_the_pinned_sha256`) checks only the
  refusal, the sha256 and the size. It therefore cannot catch a CR77-IN-06 hygiene-detector change
  that hits the real render. Three more nodes in `tests/test_demo5_real_render.py` would catch it:
  - :529, two real renders with every check clean;
  - :251, fixture-only;
  - :440, fixture-only.

  D81-06 and D78-10 keep that file out of verify sets, except for the pin. What do you want?
- **Options, in order:**
  1. Add 3 nodes to 81-03 last set (Recommended)
  2. Add 3 nodes + pin after 81-01
  3. Pin only; record the gap
- **Selection:** "Add 3 nodes to 81-03 last set (Recommended)"
- **Effect:** 81-03's final verify set runs the pin plus the nodes at :529, :251 and :440. The :529
  node reads the real store `C:/temp/v67-run/store`, read-only. No pin run is added after 81-01.
