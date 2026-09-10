---
phase: 15-authority-resolution-discovery
plan: 08
subsystem: infra
tags: [authority-record, composition, git-classification, population-gate, component-inventory]

# Dependency graph
requires: ["15-01", "15-02", "15-03", "15-04", "15-06", "15-07"]
provides:
  - "src/hayes_verify/demo0_authority_record.py -- build_authority_record composes the four demo0_*
    modules into D15-13's standalone precursor record; write_authority_record writes it deterministically"
  - "generated/demo/demo_0_authority_record.json -- D15-13's precursor, complete at phase close, 17
    component rows, 11 source-ledger rows, validates against the 15-07 schema"
  - "tests/test_demo0_authority_record.py -- schema conformance, placeholder sweep, drift/admission/
    ordering consistency, key-structure-only fresh-build comparison"
affects: [15-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Component-row notes augmentation from the existing reader+classifier: component_inventory's
      already-shipped `notes` field (schema: required string, no minLength) is populated with a
      git-tracking fragment computed generically from demo0_git_reader.path_git_state +
      demo0_source_classifier.classify_from_git_state for any component whose discovered path
      classifies other than PUBLISHED -- data-driven, not a hardcoded spec_item list, so it applies
      to whichever components diverge on a future re-run, not only 4/5/15"
    - "content_declared_status read via plain working-tree file read, matching the ledger row's own
      read_mode: working_tree, kept strictly separate from git-derived classification (D15-06)"

key-files:
  created:
    - src/hayes_verify/demo0_authority_record.py
    - generated/demo/demo_0_authority_record.json
    - tests/test_demo0_authority_record.py
  modified: []

key-decisions:
  - "generated/demo/demo_0_authority_record.json (like 18 other generated/ artifacts already in this
    tree) is covered by the repository's blanket `generated/` .gitignore rule and required `git add
    -f` to stage -- confirmed via `git check-ignore -v` before staging, following the existing
    force-add convention this tree already uses for generated/bootstrap/* and generated/wave2d/*."
  - "content_declared_status for registry/control_catalog.yaml and registry/control_scope_registry.yaml
    is read as a file-level rollup of their per-control classification_status only because both are
    measurably uniform across all 80 rows today (PROVISIONAL, APPROVED respectively) -- the helper
    (_uniform_control_classification_status) returns None rather than guessing if the 80 rows ever
    disagree, so a future divergence reports null (a real answer) rather than a wrong single value."
  - "source_ledger's read_mode is a constant 'working_tree' for every row, never 'blob' -- path_git_state
    (ls-files/status/check-ignore) is inherently a working-tree read; population_gate_result is the
    only part of this record read at the resolved EMS commit via blob mode, per D15-01's rule."

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: ~1h40min
completed: 2026-09-10
---

# Phase 15 Plan 08: DEMO-0 Authority Record Composition Summary

**`generated/demo/demo_0_authority_record.json` -- D15-13's standalone precursor, composed
(never transcribed) from the four `demo0_*` modules, 17 component rows and 11 source-ledger rows,
validating against the 15-07 schema, with the two untracked-evaluator/one-gitignored-candidate
findings surfaced through the schema's own `notes` field rather than a schema change.**

## Performance

- **Duration:** ~1h40min
- **Completed:** 2026-09-10
- **Tasks:** 2 / 2
- **Files created:** 3 (`src/hayes_verify/demo0_authority_record.py`,
  `generated/demo/demo_0_authority_record.json`, `tests/test_demo0_authority_record.py`)
- **Files modified:** 0

## Accomplishments

- **`build_authority_record` composes, never transcribes.** Calls
  `demo0_git_reader.resolve_repository_identity` twice (once per repository root),
  `demo0_source_classifier.classify_from_git_state` / `eligibility_authority_admission` once per
  cited source path, `demo0_population_gate.load_population_sources` (blob mode, at the resolved
  EMS commit) / `evaluate_population`, and `demo0_component_discovery.discover_all_components`. No
  literal value in the composed record except `SCHEMA_VERSION` and the declared
  `CITED_SOURCE_PATHS` constant.
- **The written record validates against `schemas/demo0_authority_record.schema.json`.**
  `ems.resolved_commit` = `62a8955dc28d9458cd1167fad314926e057c31fc` (equal to `recorded_pin`,
  `commit_drift_from_pin: false`). `population_gate_result.DEMO_0_STATUS` =
  `READY_FOR_SPECIFICATION` (measured against the real catalog at the resolved commit, not
  adjusted). 17 component rows, 11 source-ledger rows.
- **Both EMS dirty-path counts recorded, with the authoritative one named:**
  `dirty_path_count_raw = 116`, `dirty_path_count_filtered = 108`,
  `authoritative_dirty_path_count_field = "dirty_path_count_raw"`, `filtered_path_patterns =
  [".pytest"]`.
- **Component status counts: `{'found': 15, 'folded-into-sibling': 1, 'absent': 1}`** -- sums to
  17, agrees with `15-COMPONENT-INVENTORY.md` § 4's own table (proven by
  `test_the_record_agrees_with_the_written_component_inventory_document`, which parses the written
  table and requires 17 rows found before comparing).
- **Source-ledger classification distribution: `{'PUBLISHED': 5, 'CANDIDATE': 6}`** across the 11
  cited paths -- spans both classifications as the acceptance criteria require. The one
  `CANDIDATE`/`SOURCE_DRAFT_NAMED` row is `config/license_compliance_policy.draft.yaml`, confirmed
  by direct grep.
- **`content_declared_status` populated for the three cited paths that carry a genuinely
  file-level (or measurably-uniform) declared status:** `registry/control_catalog.yaml` ->
  `"PROVISIONAL"` (all 80 controls agree), `registry/control_scope_registry.yaml`  -> `"APPROVED"`
  (all 80 agree), `registry/wave2d/scope.json` -> `"PASS"` (genuinely file-level `status` field).
  The other 8 rows carry `content_declared_status: null` -- a real answer (D15-06), not a missing
  one.
- **`tests/test_demo0_authority_record.py`: 9 tests, all passing.** Schema conformance;
  placeholder sweep (60+ leaves visited, three stated null rules, one narrow empty-string exemption
  for `notes` -- see Deviations); drift-field self-consistency (never re-running git); both dirty
  counts present with the named field verified to exist on `ems`; every ledger row's admission
  recomputed via `eligibility_authority_admission` and compared; the 17-row inventory pinned
  `1..17`; agreement with the written inventory document; a fresh-build key-structure-only
  comparison (deliberately never values, so `../ems` advancing cannot redden this test); every
  collection proven sorted.
- **Orchestrator finding A resolved via the schema's existing `notes` field, not a schema
  change.** `component_inventory[].notes` is `type: string`, required, with no `minLength` -- the
  only such field in the schema -- so it was already able to carry this. `_component_git_tracking_
  note` reuses `demo0_git_reader.path_git_state` + `demo0_source_classifier.classify_from_git_
  state` (never re-derives tracked/untracked logic) and appends a fragment only when a component's
  discovered path classifies other than `PUBLISHED` -- data-driven over all 17 components, not a
  hardcoded list of spec-item numbers. It fired for exactly the three components the orchestrator's
  finding named:
  - Component 4 (`src/hayes_verify/evaluator_registry.py`): `CANDIDATE (SOURCE_UNTRACKED)`.
  - Component 5 (`src/hayes_verify/evaluator_families`): `CANDIDATE (SOURCE_UNTRACKED)`.
  - Component 15 (`generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_
    authority_1.0.0.candidate.json`): `UNRESOLVED (SOURCE_PATH_GITIGNORED)` -- **a refinement of
    15-COMPONENT-INVENTORY.md's own disclosure**, which called this file "untracked" from an
    `ls-files` check alone. Running the actual classifier (which also calls `check-ignore`) shows
    it is gitignored (`.gitignore:11: generated/`), not merely untracked -- `git status
    --porcelain --ignored -- generated/aa4/d2-reviewer-authority-preparation/` confirms `!!`. This
    is a measured refinement, disclosed here per repository override 10; it does not change the
    component's `found` status (the signature still resolves to the declared path), only sharpens
    which of `CANDIDATE`/`UNRESOLVED` its git state actually is.
- **Orchestrator finding B disclosed, ledger not widened.** `CITED_SOURCE_PATHS` kept at exactly
  the plan's declared eleven pairs (`registry/wave2d_evaluator_registry_v1_5.json` and
  `..._v1_8_draft.json`, not `..._v1_8.json`). Measured: `registry/wave2d_evaluator_registry_v1_8.json`
  is untracked on this branch (`git ls-files --error-unmatch` fails for it, same as `_v1_8_draft.json`),
  even though PROJECT.md names it the control-to-evaluator binding artifact. Had it been added to
  the ledger it would classify `CANDIDATE`/`SOURCE_UNTRACKED` (confirmed by running the same
  classifier against it ad hoc, not written to the record). Named here as a finding for Phase 16,
  per the orchestrator's instruction not to widen the ledger unilaterally.
- **Deliberate-break check performed and reverted, against a `tmp_path` copy only.** Set the first
  `CANDIDATE` row's (`registry/adjudication_rules.json`) `authority_admitted` to `True` in a
  `tmp_path`-written copy (never the committed file), reran
  `eligibility_authority_admission` against the reloaded copy. Observed failure, verbatim:
  ```
  AssertionError: {'authority_admitted': True, 'authority_refusal_reason':
  'AUTHORITY_REFUSED_CANDIDATE_SOURCE: registry/adjudication_rules.json', 'classification':
  'CANDIDATE', 'classification_reason': 'SOURCE_TRACKED_BUT_MODIFIED', ...}
  assert True == False
  ```
  Confirmed `git diff --quiet -- generated/demo/demo_0_authority_record.json` exits `0` immediately
  after.
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo0_authority_record.py
  tests/test_demo0_authority_record.py` -- `All checks passed!`.
- Combined `tests/test_demo0_*.py` suite (all eight files): **85 passed, 0 failed** (76 from prior
  waves + 9 new).

## Task Commits

1. **Task 1: Compose the record and write it** -- `883f0584f1` (feat)
2. **Task 2: Prove no field is a placeholder and the record is internally consistent** --
   `c9ea2ff063` (test)

No separate plan-metadata commit in this run -- STATE.md/ROADMAP.md/REQUIREMENTS.md are
orchestrator-owned per the repository overrides and are not touched by this executor.

## Files Created/Modified

- `src/hayes_verify/demo0_authority_record.py` (new) -- `SCHEMA_VERSION`, `CITED_SOURCE_PATHS`
  (11 hand-typed pairs), `build_authority_record`, `write_authority_record`, plus the private
  helpers `_content_declared_status` / `_uniform_control_classification_status` (D15-06),
  `_source_ledger`, `_component_git_tracking_note` / `_component_inventory` (orchestrator finding
  A).
- `generated/demo/demo_0_authority_record.json` (new) -- the written artifact. Note: this path
  falls under the repository's blanket `generated/` `.gitignore` rule (like 18 other already-
  tracked `generated/` files); staged with `git add -f`, matching the existing convention.
- `tests/test_demo0_authority_record.py` (new) -- 9 test functions (see Accomplishments).

## Decisions Made

See `key-decisions` in the frontmatter: the `git add -f` requirement for the gitignored `generated/`
target path; the uniform-rollup basis for `content_declared_status` on the two per-control YAML
sources, with a `None` fallback if the 80 rows ever disagree; and `read_mode` being a constant
`"working_tree"` across every source-ledger row (never `"blob"`), since `path_git_state` is
inherently a working-tree read and only `population_gate_result` reads at the resolved commit.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 -- bug, found live on the test file's first run] `test_no_required_field_is_a_placeholder`
false-positived on component 6's intentionally empty `notes`**
- **Found during:** Task 2, first live run of `tests/test_demo0_authority_record.py`.
- **Issue:** The blanket "no string value anywhere in the record is a placeholder token,
  case-insensitively" sweep matched `component_inventory[5].notes == ""` (spec_item 6, "generic
  collectors") against the empty-string member of `_PLACEHOLDER_TOKENS`. That empty string is not
  an unfilled placeholder -- it is `demo0_component_discovery.py`'s own `DECLARED_COMPONENTS[5]`
  entry (shipped in plan `15-06`), which intentionally carries `notes=""` because component 6 needs
  no additional annotation beyond its declared signature.
- **Fix:** Narrowed the empty-string leg of the placeholder check to skip only when the leaf's path
  ends in `.notes` -- the schema's only `type: string`, required, non-`minLength`-constrained field
  (every other string field is either nullable or has `minLength: 1` / a `pattern` / a `const`).
  Every *other* placeholder token (`TBD`, `TODO`, etc.) is still caught in `notes`, and empty
  string is still caught everywhere else in the record.
- **Files modified:** `tests/test_demo0_authority_record.py` (before its own single commit).
- **Verification:** re-run after the fix -- all 9 tests pass; confirmed the narrowed leg still
  catches a genuine placeholder token typed into `notes` (reasoned from the fact that the other
  eight tokens are still checked unconditionally for every leaf, `notes` included).
- **Committed in:** `c9ea2ff063` (Task 2).

### Disclosures (no code change)

**2. [Repository override 10 -- measurement refinement] Component 15's git state is `gitignored`,
not merely `untracked`**
- **Found during:** Task 1, classifying component 15's discovered path with the real
  `demo0_git_reader.path_git_state` / `demo0_source_classifier.classify_from_git_state`.
- **Measured:** `15-COMPONENT-INVENTORY.md`'s own disclosure (lines 411-437) calls all three of
  components 4/5/15 "untracked", based on an `ls-files --error-unmatch` check alone. Running the
  full classifier (which also calls `check-ignore`) on component 15's path
  (`generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`)
  shows `ignored: True` -- `git check-ignore -v` names `.gitignore:11: generated/` as the matching
  rule. The record therefore carries `UNRESOLVED`/`SOURCE_PATH_GITIGNORED` for this row's git
  note, not `CANDIDATE`/`SOURCE_UNTRACKED` as a naive untracked-only check would produce.
- **Disposition:** No schema or module change -- this is exactly what the existing reader and
  classifier compute when actually run, and orchestrator finding A instructed populating the notes
  field "from the existing reader+classifier" rather than from the inventory document's own
  disclosure text. Disclosed here so a later reader does not treat the inventory document's
  "untracked" wording as authoritative for component 15's precise classification.
- **Files modified:** None.
- **Committed in:** N/A (disclosure only).

**3. [Orchestrator finding B, per its own instruction] `registry/wave2d_evaluator_registry_v1_8.json`
absent from the ledger, ledger not widened**
- **Found during:** Task 1, before writing `CITED_SOURCE_PATHS`.
- **Measured:** `git ls-files --error-unmatch -- registry/wave2d_evaluator_registry_v1_8.json`
  fails (untracked), same as `..._v1_8_draft.json` which the plan's own eleven-pair table already
  includes. PROJECT.md names `..._v1_8.json` as the control-to-evaluator binding artifact, but the
  plan's declared `CITED_SOURCE_PATHS` table does not name it.
- **Disposition:** No change -- `CITED_SOURCE_PATHS` kept at exactly the plan's declared eleven
  pairs, per the orchestrator's explicit instruction not to widen the ledger unilaterally. Named
  here as a finding for Phase 16: were `..._v1_8.json` added, it would classify
  `CANDIDATE`/`SOURCE_UNTRACKED` (confirmed by running the classifier against it ad hoc; not
  written to the record).
- **Files modified:** None.
- **Committed in:** N/A (disclosure only).

---

**Total deviations:** 3 -- one auto-fixed test false positive (component 6's intentionally empty
`notes`, narrowed to a single documented exemption), and two disclosures with no code change (a
measurement refinement on component 15's precise git state, and confirmation that the v1.8 registry
remains outside the ledger per instruction). None narrows any control this plan ships.

## Issues Encountered

None beyond the three items above, all resolved or disclosed within this plan's own tasks.

## Measured baseline (repository overrides item 3)

- `git status --porcelain | grep -c "^ M"` -- **7** before this plan started, **7** after each of
  the two task commits. Never exceeded 7 at any point checked in this run.
- `git status --porcelain | grep -c "^??"` -- **255** throughout (this plan's three new files were
  each created, staged, and committed within their own task -- never left untracked across a
  checkpoint). `7 + 255 = 262` matches the dispatch-time baseline exactly.
- `git -C ../ems status --porcelain | wc -l` -- **116**, unchanged throughout. `../ems` was read
  only (via `path_git_state`, `resolve_repository_identity`, and blob reads at the resolved
  commit) -- never written.
- `git diff --diff-filter=D --name-only HEAD~1 HEAD` -- empty after both commits; no unexpected
  deletions.
- `git diff --quiet -- pyproject.toml` -- exits `0`; no install task, no dependency change.
- `generated/demo/demo_0_authority_record.json` required `git add -f` to stage (it falls under the
  blanket `generated/` `.gitignore` rule, like 18 other already-tracked `generated/` files in this
  tree) -- confirmed via `git check-ignore -v` before staging, not treated as an anomaly.

## Self-Check

- `src/hayes_verify/demo0_authority_record.py` -- FOUND, contains `build_authority_record`
- `generated/demo/demo_0_authority_record.json` -- FOUND, contains `schema_version`
- `tests/test_demo0_authority_record.py` -- FOUND, contains `demo_0_authority_record.json`
- Commit `883f0584f1` -- present in `git log --oneline --all`
- Commit `c9ea2ff063` -- present in `git log --oneline --all`

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

`generated/demo/demo_0_authority_record.json` is complete and self-contained: both repository
identities, the classified 11-row source ledger, the population-gate result
(`READY_FOR_SPECIFICATION`), and the full 17-row component inventory (with the three
non-`PUBLISHED` components' git state surfaced in their own `notes` field). Plan `15-09` (or a
later phase) can read this record directly. Two findings carried forward for Phase 16, both
disclosed above and neither requiring a schema or ledger change now: (a) `component_inventory`
still answers "does the signature resolve" rather than "is it committed" at the `status` level --
the `notes` field is the only place git state is recorded, so any Phase 16 consumer reading
`status` alone would still need to also read `notes` for components 4/5/15; (b)
`registry/wave2d_evaluator_registry_v1_8.json` is outside the ledger and would classify
`CANDIDATE` if added. No blockers identified for the remainder of Phase 15.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 08*
*Completed: 2026-09-10*
