---
phase: 20-read-only-reconciliation-of-origin-main
plan: 13
subsystem: security
tags: [cr-01, u-01, wr-02, in-05, demo1a, capability-control-audit, repository-root-confinement, claude-md-threat-models]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's demo1a_git_reader (D20-14, four-verb allowlist) and its already-implemented but never-wired repository_root_confirmed; plan 20-01's demo1a_reconciliation build_record/write_record; 20-REVIEW.md's CR-01 (BLOCKER) and 20-SECURITY.md's U-01/WR-02; D20-19, the developer's gap-closure authorization"
provides:
  - CAPABILITY_CONTROL_GATES in demo1a_git_reader, pairing each declared capability control with the test that gates it, audited by ast rather than by eye
  - REPOSITORY_ROOT_UNCONFIRMED, and build_record / write_record refusing before any git read when the given repository_root is not git's own reported toplevel
  - authored_input_paths / default_output_paths, resolving the group rules, narrative, judgements directory and the two output paths from the given repository_root argument rather than from the module constant, with the module constants now defined as members of those functions
  - the interpreter-binding sweep in tests/test_demo1a_phase_governance.py widened to reach the four shipped src/hayes_verify/demo1a_*.py modules
affects: [phase-21]

actuals:
  tokens: 5823
  tasks: 3
  commits: 4
  plan_head_before: 8219282f6f6b972870069a89ccefbe3ac43272de

tech-stack:
  added: []
  patterns:
    - "A declared-control-to-gate map, audited by ast against a real top-level def, is the general shape for closing a CLAUDE.md 'mitigation must name what enforces it' violation -- the same shape demo1a_adoption_manifest.ADOPTION_ENFORCING_TESTS and its test_every_named_enforcing_test_is_defined_in_this_file already established, applied here to declared module capabilities rather than to a record's cited checks."
    - "Resolve authored inputs and default outputs as functions of the given root, then define the module's own defaults as members of those functions applied to the module constant, so the 'this repository's own build is unchanged' property is structural rather than something a second code path could drift from."
    - "A test whose only new assertion is already true given existing code (repository_root_confirmed's own correctness) is not a deviation and not forced into an artificial failure -- it is disclosed, exactly as 20-12-SUMMARY.md's precedent records for its own two already-green-at-RED tests."

key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_git_reader.py
    - src/hayes_verify/demo1a_reconciliation.py
    - tests/test_demo1a_git_reader.py
    - tests/test_demo1a_reconciliation.py
    - tests/test_demo1a_phase_governance.py

key-decisions:
  - "Widen the control (wire repository_root_confirmed), not narrow the docstring -- per the plan's own objective, because T-1-28's sibling-worktree hazard binds the interpreter but not the repository root, and demo1a_reconciliation.main accepts --repository-root from the command line. This was the plan's own decision, not a fresh ruling by this executor; no checkpoint existed in this plan to re-open."
  - "The confinement test's three assertions (True for this repository's root, False for a subdirectory, False for a tmp_path) were already true given the existing, previously-untested repository_root_confirmed implementation -- confirmed by running the test before any src/ change. Documented rather than forced: the two AttributeError-driven tests and the two behaviour-driven tests in the reconciliation file are what carry the genuine RED for this plan."
  - "GIT_CONFIG_OVERRIDES' gate-name string in CAPABILITY_CONTROL_GATES is split across two implicitly-concatenated string literals, each under 100 characters, wrapped in an extra pair of parentheses to satisfy ruff's ISC004 (unparenthesized implicit concatenation in a collection) -- not a new E501 single-token carve-out entry, per CLAUDE.md's lint-contract rule against growing that set."

requirements-completed: [RECON-01, RECON-02]

coverage:
  - id: D1
    description: "repository_root_confirmed is wired into build_record and write_record as their first confinement check, before any git read; a root git does not call its own toplevel is refused with REPOSITORY_ROOT_UNCONFIRMED"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_record_builder_refuses_a_root_git_does_not_call_its_own_toplevel"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_writer_refuses_a_root_git_does_not_call_its_own_toplevel"
        status: pass
      - kind: integration
        ref: "RED observed: build_record(repository_root=tmp_path) raised AdoptionManifestRefusedError (a full, near-complete build reaching its last step before crashing on a missing manifest file under tmp_path) rather than the expected refusal; write_record raised nothing at all (DID NOT RAISE). GREEN: 209 passed across the reconciliation-family suite."
        status: pass
    human_judgment: false
  - id: D2
    description: "Every entry in CAPABILITY_CONTROL_GATES names an attribute the reader module actually defines and a gate that is a real top-level def in tests/test_demo1a_git_reader.py, checked by ast rather than by substring search; the tuple is pinned to exactly its three declared control names"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_git_reader.py#test_every_declared_capability_control_names_a_gate_that_exists"
        status: pass
      - kind: integration
        ref: "RED observed: AttributeError: module 'hayes_verify.demo1a_git_reader' has no attribute 'CAPABILITY_CONTROL_GATES'. GREEN: 35 passed in tests/test_demo1a_git_reader.py."
        status: pass
    human_judgment: false
  - id: D3
    description: "authored_input_paths and default_output_paths resolve the group rules, narrative, judgements directory and the two output paths from the given repository_root argument, equal to the module constants for this repository's own root and contained under a foreign root"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_authored_input_is_resolved_under_the_given_repository_root"
        status: pass
      - kind: integration
        ref: "RED observed: AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'authored_input_paths'. GREEN: same 209-pass run."
        status: pass
    human_judgment: false
  - id: D4
    description: "Behaviour for repository_root == REPOSITORY_ROOT -- every build this repository takes -- is unchanged: the committed record stays byte-identical, the four-verb allowlist is untouched, and ./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation --summary-only exits 0 with no refusal"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "git diff --stat -- docs/demo1a empty (measured before and after both commits); sorted(ALLOWED_GIT_VERBS) == ['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']; --summary-only printed the summary JSON and exited 0; tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build passed in the 251-pass plan-level suite"
        status: pass
    human_judgment: false
  - id: D5
    description: "The interpreter-binding sweep's scan surface contains all four src/hayes_verify/demo1a_*.py modules by name, the sweep over the widened surface reports no offender, and the non-vacuity leg still fires on an injected line -- the widening did not weaken the detector"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_every_shipped_demo1a_module_is_reached_by_the_scanner"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_no_phase_twenty_document_or_test_invokes_a_bare_python"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_the_bare_python_sweep_fires_on_an_injected_line"
        status: pass
      - kind: integration
        ref: "RED observed: 1 failed, 6 passed (AssertionError naming all four modules missing from the scanner). GREEN: 7 passed. Measured surface: _scanned_paths() returns 50 entries, 4 of them under src/hayes_verify."
        status: pass
    human_judgment: false

duration: ~35 min
completed: 2026-09-17
status: complete
---

# Phase 20 Plan 13: Wiring `repository_root_confirmed` and Argument-Resolved Authored Inputs

**`demo1a_git_reader.repository_root_confirmed` is now called by `demo1a_reconciliation.build_record` and `write_record` as their first statement, gated by a declared-control-to-test audit; the group rules, narrative, judgements directory and the two output paths resolve from the caller's `repository_root` argument instead of the module constant; and the interpreter-binding sweep now reaches all four shipped `demo1a_*.py` modules.**

## Performance

- **Duration:** ~35 min
- **Started:** 2026-09-16T~20:00:00-04:00 (session start; first commit 20:23:27 -0400)
- **Completed:** 2026-09-17T00:38:00Z
- **Tasks:** 3 of 3
- **Files modified:** 5 (0 created)
- **Commits:** 4, measured by `git rev-list --count 8219282f6f..HEAD` against the dispatch-recorded
  base `8219282f6f6b972870069a89ccefbe3ac43272de`

## Accomplishments

- **CR-01 closed by wiring, not by narrowing the docstring.** `repository_root_confirmed` had exactly
  two references tree-wide before this plan (its own `def` and one docstring mention), zero call
  sites, zero tests. It is now called as the first statement of both `build_record` and
  `write_record`, before any git read, and refuses with `REPOSITORY_ROOT_UNCONFIRMED` when the given
  `repository_root` is not git's own reported toplevel for that path.
- **The declared-control audit makes the CR-01 shape structurally unable to recur silently.**
  `CAPABILITY_CONTROL_GATES` pairs `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES` and
  `repository_root_confirmed` with the test that gates each one;
  `test_every_declared_capability_control_names_a_gate_that_exists` walks the tuple, resolves every
  control against the module and every gate against a real top-level `def` in
  `tests/test_demo1a_git_reader.py` by `ast`, and pins the tuple to exactly its three declared names
  by `==` -- the same shape `demo1a_adoption_manifest.ADOPTION_ENFORCING_TESTS` and its own audit test
  already established for the record's cited checks, applied here to the reader's own declared
  capabilities.
- **WR-02 closed: authored inputs and default outputs resolve from the argument.**
  `authored_input_paths(repository_root)` returns the group rules, narrative and judgements-directory
  paths joined onto the given root; `default_output_paths(repository_root)` does the same for the
  record and markdown paths. The module's own `GROUP_RULES_PATH`, `NARRATIVE_PATH`, `JUDGEMENTS_DIR`,
  `RECORD_PATH` and `MARKDOWN_PATH` constants are now defined as members of those two functions
  applied to `REPOSITORY_ROOT`, so the "this repository's own build is unchanged" property cannot
  drift out of sync with a second, independent definition. `SCHEMA_PATH` stays module-resolved on
  purpose, with a comment recording why (a validator is a property of the shipped code, not of the
  tree being measured) -- unchanged from before this plan.
- **No verb was added.** `repository_root_confirmed` uses `rev-parse`, already on
  `ALLOWED_GIT_VERBS`. `sorted(ALLOWED_GIT_VERBS)` still prints
  `['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']` after both source commits.
- **The record did not move.** `git diff --stat -- docs/demo1a` is empty at every measurement point
  in this plan, and `test_the_committed_record_equals_a_fresh_build` passed in the final 251-test
  run -- behaviour for `repository_root == REPOSITORY_ROOT` (every build this repository takes) is
  unchanged.
- **IN-05 closed: the interpreter-binding sweep now reaches all four shipped `demo1a_*.py`
  modules.** `_MODULE_GLOB` and the widened `_scanned_paths()` add
  `src/hayes_verify/demo1a_git_reader.py`, `demo1a_reconciliation.py`, `demo1a_readonly_proof.py` and
  `demo1a_adoption_manifest.py` to the existing document-and-test scan surface (previously 46 entries,
  now 50, 4 of them modules). The widening lands green -- all four were already clean -- and the
  non-vacuity leg (`test_the_bare_python_sweep_fires_on_an_injected_line`) still fires, proving the
  widening did not weaken the detector.
- **The plan-level verification suite is fully green:** 251 passed, 0 failed, across
  `test_demo1a_git_reader.py`, `test_demo1a_reconciliation.py`,
  `test_demo1a_reconciliation_schema.py`, `test_demo1a_reconciliation_markdown.py`,
  `test_demo1a_readonly_proof.py`, `test_demo1a_adoption_manifest.py` and
  `test_demo1a_phase_governance.py`.

## RED Observations (quoted verbatim, per task)

**Task 1 -- `tests/test_demo1a_git_reader.py`:**

```
..................................F                                      [100%]
================================== FAILURES ===================================
_______ test_every_declared_capability_control_names_a_gate_that_exists _______
...
>       gates = reader.CAPABILITY_CONTROL_GATES
E       AttributeError: module 'hayes_verify.demo1a_git_reader' has no attribute 'CAPABILITY_CONTROL_GATES'
...
1 failed, 34 passed in 1.31s
```

`test_the_repository_root_confinement_check_refuses_a_foreign_root` was already green at this RED,
because `repository_root_confirmed` itself was already fully implemented and correct -- only unwired
and untested. This is disclosed rather than forced, per the precedent
`20-12-SUMMARY.md` records for its own two already-green-at-RED tests: "the plan's own acceptance
criteria require only that every failure observed be one of the new tests, not that every new test
fail." All 34 passes and the 1 AttributeError failure are accounted for: 33 pre-existing tests plus
the confinement test passed; the audit test failed.

**Task 1 -- `tests/test_demo1a_reconciliation.py`** (backgrounded, 133.84s):

```
E       hayes_verify.demo1a_adoption_manifest.AdoptionManifestRefusedError: ADOPTION_MANIFEST_UNREADABLE: DEMO_1A_ADOPTION_MANIFEST.json: [Errno 2] No such file or directory: 'C:\\temp\\standars\\hayes-verify\\.pytest-temp\\test_the_record_builder_refuse0\\docs\\demo1a\\DEMO_1A_ADOPTION_MANIFEST.json'
...
E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_reconciliation.ReconciliationRefusedError'>
...
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'authored_input_paths'
...
3 failed, 109 passed in 133.84s (0:02:13)
```

The builder's RED leg failed via `AdoptionManifestRefusedError`, not by completing successfully: with
`repository_root=tmp_path` and no guard, `build_record` ran nearly to its last step (rows built,
narrative loaded, capability figures built) before crashing on a missing manifest file under
`tmp_path` -- a full, near-complete build ending without the expected `REPOSITORY_ROOT_UNCONFIRMED`
refusal, exactly the "record about a tree nobody audited" shape the plan's pre-registration warned
of. The writer's leg raised nothing at all against the same `tmp_path`, because it re-reads the
*already-built, valid* record and the enclosing repository still resolves every blob it asks for. All
109 pre-existing tests still passed; only the three new tests failed.

**Task 3 -- `tests/test_demo1a_phase_governance.py`:**

```
..F....                                                                  [100%]
_________ test_every_shipped_demo1a_module_is_reached_by_the_scanner __________
...
E       AssertionError: shipped demo1a modules not reached by the scanner: ['demo1a_adoption_manifest.py', 'demo1a_git_reader.py', 'demo1a_readonly_proof.py', 'demo1a_reconciliation.py']
...
1 failed, 6 passed in 0.23s
```

## Task Commits

1. **Task 1 RED -- the confinement control, its call site, and the declared-control audit** -
   `d6653befa5` (test)
2. **Task 2 GREEN -- wire the third control, resolve the authored inputs from the argument** -
   `f2e1f3fb71` (feat)
3. **Task 3 RED -- widen the interpreter sweep to the four shipped demo1a modules** - `e52508a73d`
   (test)
4. **Task 3 GREEN -- widen the interpreter sweep to the four shipped demo1a modules** - `93f802e984`
   (feat)

`git diff --name-only 8219282f6f..HEAD` lists exactly the plan's five declared files and nothing
else. Each commit's own `git show --name-status --format=` listed exactly that task's declared
files (verified individually for all four commits).

## Files Modified

- `src/hayes_verify/demo1a_git_reader.py` - `CAPABILITY_CONTROL_GATES`; docstring bullet 3 rewritten
  to state the control, name its gate, and name where it is applied; the docstring's gate list now
  names eleven gates (was ten)
- `src/hayes_verify/demo1a_reconciliation.py` - `REPOSITORY_ROOT_UNCONFIRMED`; the confinement guard
  in `build_record` (first statement) and `write_record` (after resolving its default root);
  `AUTHORED_INPUT_RELATIVE_PATHS`, `DEFAULT_OUTPUT_RELATIVE_PATHS`, `authored_input_paths`,
  `default_output_paths`; the five existing path constants redefined as members of those two
  functions applied to `REPOSITORY_ROOT`; `main`'s two output defaults now resolved from
  `default_output_paths(repository_root)` after `--repository-root` is parsed
- `tests/test_demo1a_git_reader.py` - `test_the_repository_root_confinement_check_refuses_a_foreign_root`,
  `test_every_declared_capability_control_names_a_gate_that_exists`
- `tests/test_demo1a_reconciliation.py` -
  `test_the_record_builder_refuses_a_root_git_does_not_call_its_own_toplevel`,
  `test_the_writer_refuses_a_root_git_does_not_call_its_own_toplevel`,
  `test_every_authored_input_is_resolved_under_the_given_repository_root`
- `tests/test_demo1a_phase_governance.py` - `_MODULE_GLOB`, widened `_scanned_paths()`,
  `test_every_shipped_demo1a_module_is_reached_by_the_scanner`, and the module docstring's Scope
  paragraph corrected to name the four shipped modules

## Decisions Made

- **Widen, not narrow** (the plan's own objective, not a fresh ruling by this executor): wiring the
  existing `repository_root_confirmed` costs two guard statements and one test the copy sources
  already carry, and closes the live hazard T-1-28 names (the sibling-worktree shadow binds the
  interpreter, not the repository root, and `main` accepts `--repository-root` from the CLI).
- **The confinement test's already-true assertions are disclosed, not forced.** Rather than inventing
  an artificial pre-guard bug in `repository_root_confirmed` to manufacture a failure, the RED
  observation records plainly that this particular new test was already green, following the
  `20-12-SUMMARY.md` precedent for the same situation.
- **The `GIT_CONFIG_OVERRIDES` gate name is split across two implicitly-concatenated string
  literals, wrapped in parentheses** to satisfy both the 100-character line limit and ruff's ISC004
  (unparenthesized implicit string concatenation in a collection) -- confirmed the concatenated value
  still equals the real test name exactly, and confirmed this is not a new E501 single-token
  carve-out entry (CLAUDE.md's lint-contract rule).
- **`authored_input_paths` and `default_output_paths` return `dict[str, Path]` keyed `"group_rules"`
  / `"narrative"` / `"judgements_dir"` and `"record"` / `"markdown"`** respectively -- not specified
  exactly by the plan text beyond "the record and markdown paths", so this executor chose the most
  natural keys matching the existing constant names.

## Deviations from Plan

None -- plan executed exactly as written. The confinement test being already-green at RED (see
"RED Observations" above) is not a deviation: it documents an invariant that already held before
this plan (the standalone function's own correctness), and the plan's Task 1 action text itself
anticipated a mixed RED ("which legs failed on AttributeError ... and which failed on behaviour")
without requiring every new test to fail.

## Issues Encountered

None. `ruff check` on the two source files caught one ISC004 (unparenthesized implicit string
concatenation) after the `GIT_CONFIG_OVERRIDES` gate-name split; fixed by wrapping in an extra pair
of parentheses before the first commit needing it (Task 2's GREEN), verified with a second ruff run
and a re-run of `tests/test_lint_line_length_regression.py` (8 passed).

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- CR-01 (BLOCKER in `20-REVIEW.md`) is closed: `repository_root_confirmed` is called, tested, and
  named by its gate in `CAPABILITY_CONTROL_GATES`; a declared capability control with no gate now
  fails a test.
- U-01 (unregistered surface in `20-SECURITY.md`) is closed: the caller-supplied `--repository-root`
  is confined before any git read.
- WR-02 (`20-REVIEW.md`) is closed: `build_record` and `main` resolve their authored inputs and
  default outputs from the `repository_root` argument; the two schemas' module resolution is stated
  rather than implied.
- IN-05 is closed: the four shipped `demo1a_*.py` modules are inside the interpreter-binding sweep.
- No verb was added to `ALLOWED_GIT_VERBS`; no fetch, merge, checkout, cherry-pick or push of
  `origin/main` occurred; no `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper was
  called; `STATE.md`, `ROADMAP.md` and `REQUIREMENTS.md` are untouched by this plan
  (per `<project_tracking_override>` -- phase tracking is the orchestrator's, by hand, at close).
- `git status --porcelain` measured 265 lines / 258 untracked at the end of this plan, identical to
  the phase-start baseline and to the value at the start of this dispatch -- nothing of this plan's
  work is uncommitted, and none of the unrelated Wave 2D work was disturbed.
- Dispatch base HEAD: `8219282f6f` (`8219282f6f6b972870069a89ccefbe3ac43272de`). Commit count
  measured by `git rev-list --count 8219282f6f..HEAD`: **4**.

## Self-Check: PASSED

All five key files confirmed on disk with `[ -f ]`; all five task/GREEN/RED commits plus this
SUMMARY's own metadata commit confirmed in `git log --oneline --all`; `git status --porcelain`
measured 265 lines / 258 untracked (matches the phase-start and dispatch-start baseline);
`git diff --quiet -- pyproject.toml` exits 0.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-17*
