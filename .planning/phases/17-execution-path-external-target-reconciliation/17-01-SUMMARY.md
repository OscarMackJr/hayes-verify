---
phase: 17-execution-path-external-target-reconciliation
plan: 01
subsystem: governance-tooling
tags: [ast, closure-analysis, sha256-manifest, git-forensics, pytest]

# Dependency graph
requires:
  - phase: 16-control-support-matrix
    provides: demo0_git_reader (read_blob_bytes_at/path_git_state/resolve_head_commit), demo0_source_classifier (classify_from_git_state/UNRESOLVED/PUBLISHED), the atomic-writer and discovery-perturbation-guard patterns
  - phase: 15-authority-resolution-discovery
    provides: demo0_component_discovery.discover_all_components and the 17-component authority record this plan's discovery guard compares against
provides:
  - "src/hayes_verify/demo0_execution_path_reconciliation.py: mechanically-derived evaluate import closure (AST walk from cli.main, pinned == a declared tuple), tracked-closure byte identity against the v2.1 blobs, and the untracked evaluator-code manifest (build/write/compare/check, D17-01/D17-03)"
  - "generated/demo/demo_0_evaluator_code_manifest.json: the Phase 17 SHA-256 baseline for the untracked evaluator registry + 9 family modules (11 files), committed once, write-once refusal enforced"
  - "tests/test_demo0_execution_path_reconciliation.py: 14 tests pinning the closure two independent ways, its forbidden-reach non-vacuity (RED captured first), tracked byte identity, the manifest's write/compare/check behavior, no-network reach with firing negative controls, and the Phase 15 discovery-perturbation guard"
  - "tests/test_portfolio_enforced_claim_gate.py: widened to 15 swept modules (added demo0_execution_path_reconciliation)"
affects: [17-02, 17-03, 17-04, 17-05, 17-06, Phase 19]

# Actuals (#2632)
actuals:
  tokens: 15400
  tasks: 2
  commits: 2

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Mechanically-derived closure pinned by == against a declared tuple, cross-checked by a second, independent import-based walker (never trust one derivation)"
    - "Write-once SHA-256 manifest baseline with atomic write + refuse-to-overwrite, mirroring demo0_control_support_matrix's atomic writer"
    - "Four-state classification honesty: UNRESOLVED recorded explicitly rather than rounding an unknown up to a match"
    - "Named re-check command (--manifest-check) deliberately kept out of the permanent test suite, per D17-03"

key-files:
  created:
    - src/hayes_verify/demo0_execution_path_reconciliation.py
    - generated/demo/demo_0_evaluator_code_manifest.json
    - tests/test_demo0_execution_path_reconciliation.py
    - .planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md
  modified:
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "Manifest committed as the first Phase 17 execution commit (same commit as the module and the claim-gate widening), recorded_at_head_commit=735d7fc77717357ac3d7ff8101e6606cbe42d7c2 -- the commit immediately preceding this plan's own work"
  - "derive_first_party_closure is pure path resolution (Path.joinpath, never importlib), so it is safe to run against synthetic trees for the non-vacuity tests; the import-based cross-check (purity.import_closure/_spec_path) is reserved for the real, installed tree only"
  - "_import_targets is copied (not imported) from test_aa4_launcher_purity.py's _targets, per the plan's own read_first instruction -- production code must never import test code"
  - "assert_no_network_reach checks two legs: the whole closure's top-level import set disjoint from NETWORK_MODULES, and a direct (non-recursive) subprocess-import scan per first-party module reached, restricted to hayes_verify.demo0_git_reader -- this is what actually catches violator_transitive_first_party.py, since 'subprocess' is not itself a network module"

patterns-established:
  - "Pattern: mechanically-derived closure, pinned by == to a declared tuple, and independently cross-checked by a second walker built on a different mechanism (path resolution vs. import resolution)"
  - "Pattern: an on-disk SHA-256 manifest as an immutable baseline, refusing any second write, with a separate named (non-suite) re-check command"

requirements-completed: []

coverage:
  - id: D1
    description: "The untracked evaluator registry + family module baseline is snapshotted once as generated/demo/demo_0_evaluator_code_manifest.json, and a second --write-manifest attempt refuses rather than moving the baseline"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_manifest_writer_refuses_to_overwrite_a_baseline"
        status: pass
      - kind: other
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --write-manifest (second run, exit 4, bytes unchanged)"
        status: pass
    human_judgment: false
  - id: D2
    description: "The evaluate import closure is derived mechanically (AST walk from cli.main), pinned == EVALUATE_CLOSURE_MODULES, and independently cross-checked against the shipped purity walker's own recorded first-party set"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_evaluate_closure_is_derived_from_cli_main_and_pinned"
        status: pass
    human_judgment: false
  - id: D3
    description: "The forbidden-reach check (registry/families/pilots) fires on a synthetic importer for each of the three forbidden prefixes, observed RED first, and the real closure never reaches any of them"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_closure_walker_fires_on_a_synthetic_importer"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots"
        status: pass
      - kind: other
        ref: "17-RED-OBSERVATIONS.md (three RED captures, one per forbidden prefix)"
        status: pass
    human_judgment: false
  - id: D4
    description: "Every tracked closure file (cli.py, orchestration.py, collectors.py, evaluators.py, contracts.py, provenance.py, __init__.py) is byte-identical to its v2.1 blob -- a permanent test"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_baseline_pin_is_the_v2_1_tag_commit"
        status: pass
    human_judgment: false
  - id: D5
    description: "The named D17-03 --manifest-check command reports MATCH, refuses on a modified/untracked baseline, and correctly reports changed/added/removed over a synthetic tree"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_manifest_comparison_reports_changed_added_and_removed_files"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_manifest_check_refuses_a_modified_or_untracked_baseline"
        status: pass
      - kind: other
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check (post-commit, status MATCH, exit 0)"
        status: pass
    human_judgment: false
  - id: D6
    description: "The new module has no network reach and reaches subprocess only through demo0_git_reader, proven with two firing negative controls"
    requirement: TGT-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_no_network_import_in_the_execution_path_reconciliation_module"
        status: pass
    human_judgment: false
  - id: D7
    description: "The new module does not perturb Phase 15's component discovery, and the claim gate's swept-module surface was widened from 14 to 15 modules in the same commit"
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_reconciliation_module_does_not_perturb_phase_fifteen_component_discovery"
        status: pass
      - kind: unit
        ref: "tests/test_portfolio_enforced_claim_gate.py (14 tests, all pass at 15 modules)"
        status: pass
    human_judgment: false

# Metrics
duration: 30min
completed: 2026-09-12
status: complete
---

# Phase 17 Plan 01: Execution Path Closure, Byte Identity & Evaluator-Code Manifest Summary

**Mechanically-derived `evaluate` closure pinned two independent ways, permanent v2.1 byte-identity test, and a write-once SHA-256 baseline for the untracked evaluator registry and family modules**

## Performance

- **Duration:** ~30 min
- **Started:** 2026-09-12T01:53:23Z (STATE.md's own last_updated at spawn)
- **Completed:** 2026-09-12T02:23:00Z
- **Tasks:** 2
- **Files modified:** 5 (4 created, 1 modified)

## Accomplishments

- Built `src/hayes_verify/demo0_execution_path_reconciliation.py`: a path-based AST walker
  (`derive_first_party_closure`) that follows `hayes_verify.cli.main`'s import closure and pins it
  `== EVALUATE_CLOSURE_MODULES` (the package plus `cli`, `collectors`, `contracts`, `evaluators`,
  `orchestration`, `provenance`) -- verified equal on first measurement, no tuning required.
- `forbidden_closure_reach` proves the closure never touches `hayes_verify.evaluator_registry`,
  `hayes_verify.evaluator_families`, or `hayes_verify.pilots`; a synthetic-importer non-vacuity
  control was observed RED first for all three prefixes (`.planning/phases/
  17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md`).
- `compare_tracked_closure_to_baseline` proves every tracked closure file is byte-identical to its
  `v2.1` blob (`85ddb92825ec5f6484c425fdd9d34ec68057b6d9`) -- a permanent test, not a re-check.
- Built and committed `generated/demo/demo_0_evaluator_code_manifest.json` as the first Phase 17
  execution commit: SHA-256 + size for the untracked `evaluator_registry.py` and all 9
  `evaluator_families/*.py` modules (11 files total), `recorded_at_head_commit
  =735d7fc77717357ac3d7ff8101e6606cbe42d7c2` (HEAD immediately before this plan started).
  `pre_milestone_identity` is recorded as `UNRESOLVED` with an explicit reason (untracked, no
  pre-milestone commit exists) and no modification time anywhere in the file.
  `write_evaluator_code_manifest` refuses a second write; measured: a second `--write-manifest`
  exits 4 and the manifest's bytes are unchanged.
- `--manifest-check` (D17-03's named command) reports, verbatim, after the commit:
  `{"added": [], "changed": [], "checked_at_head_commit":
  "f4d92d80707885ad2e2454557913032e88cae10a", "claim_scope": "unchanged since the Phase 17 snapshot
  at 735d7fc77717357ac3d7ff8101e6606cbe42d7c2; identity to pre-milestone state remains UNRESOLVED
  (D17-01)", "file_count_now": 11, "file_count_recorded": 11, "manifest_recorded_at_head_commit":
  "735d7fc77717357ac3d7ff8101e6606cbe42d7c2", "removed": [], "status": "MATCH"}`, exit 0.
- Widened `tests/test_portfolio_enforced_claim_gate.py`'s `_SWEPT_MODULE_STEMS` to 15 modules
  (added `demo0_execution_path_reconciliation`) in the same commit as the new module, per the
  gate's own discipline; both `len(...) == 14` pins moved to 15, and the historical
  "fourteen"/"14" narration lines were left untouched, with a new sentence recording the Phase 17
  addition alongside them.
- New `tests/test_demo0_execution_path_reconciliation.py`: 14 tests -- the closure pin (two
  independent walkers), the synthetic-importer non-vacuity control (parametrized over all three
  forbidden prefixes), the real closure's non-reach, permanent byte identity, the `v2.1` tag/commit
  pin, raw-byte comparison edge cases (LF vs CRLF, empty-vs-empty, absence states), the manifest
  writer's refusal, the manifest comparison's changed/added/removed arms (including "every family
  file deleted" giving `DIFFERENT` with everything removed, never a vacuous `MATCH`), the manifest
  check's refusal on a modified/untracked/incomplete baseline, the committed manifest's
  `UNRESOLVED` state and absence of any modification-time key, no-network reach with two firing
  negative controls, and the Phase 15 discovery-perturbation guard (all 17 components unperturbed).
- Full `tests/test_demo0_*.py` sweep (14 files) run after adding the module: **388 passed**.

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer - snapshot the untracked evaluator code, derive the closure, compare it to
   v2.1, expose the named check** - `f35d7cd362` (feat)
2. **Task 2: Pin the closure, its non-vacuity, byte identity, the manifest and no-network reach
   with tests** - `f4d92d8070` (test)

_Note: the manifest (`generated/demo/demo_0_evaluator_code_manifest.json`) was built and written
before Task 1's commit, in the order the plan specifies (sections A/B/E first, `--write-manifest`
run once, then sections C/D added), and staged into the same Task 1 commit alongside the module
and the claim-gate widening._

## Files Created/Modified

- `src/hayes_verify/demo0_execution_path_reconciliation.py` - closure derivation, byte identity,
  untracked-code manifest build/write/compare/check, `main()` CLI entry point
- `generated/demo/demo_0_evaluator_code_manifest.json` - the Phase 17 snapshot baseline (11 files,
  `UNRESOLVED` pre-milestone identity)
- `tests/test_demo0_execution_path_reconciliation.py` - 14 tests covering every must-have in this
  plan's frontmatter
- `tests/test_portfolio_enforced_claim_gate.py` - `_SWEPT_MODULE_STEMS` widened 14 -> 15 modules
- `.planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md` - the
  three RED captures for the synthetic-importer non-vacuity leg

## Decisions Made

- `derive_first_party_closure` uses pure `Path` resolution (never `importlib`), so it is safe to
  drive against synthetic trees built under `tmp_path`/`tempfile.mkdtemp()` without any risk of
  accidentally resolving against the real, installed `hayes_verify` package. The import-based
  cross-check (`purity.import_closure`/`_spec_path`, which genuinely calls
  `importlib.util.find_spec`) is reserved for the real tree only -- it would silently resolve
  against the real installed package if pointed at a synthetic one, which is exactly the hazard
  17-RESEARCH.md's Pitfall 1 discussion of `assert_pure` warns about for a related reason.
- `_import_targets` is a copy (not an import) of `test_aa4_launcher_purity.py`'s `_targets`,
  per the plan's own instruction -- production code under `src/` must never import from `tests/`.
- `assert_no_network_reach`'s second leg (a direct, non-recursive subprocess-import scan per
  first-party module reached) is what actually catches `violator_transitive_first_party.py`
  (imports `hayes_verify.provenance`, which imports `subprocess`) -- the first leg alone
  (`tops.isdisjoint(NETWORK_MODULES)`) cannot catch it, since `subprocess` is not itself in
  `NETWORK_MODULES`.
- No literal `applicability_state`/`live_evaluat` substring, and no `def run_evaluation`/
  `def collect_repository_evidence`/`class EvaluatorRegistry` line, appears anywhere in the new
  module's source (verified by the plan's own one-liner) -- the Phase 15 discovery-token hazard
  (17-RESEARCH.md Pitfall 2) is confirmed avoided, not merely hoped avoided.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `Path.write_text`'s default newline translation defeated a CRLF-conversion test leg**
- **Found during:** Task 2, first pytest run of the new test file
- **Issue:** `test_the_manifest_comparison_reports_changed_added_and_removed_files`'s synthetic
  family files were written with `Path.write_text(..., encoding="utf-8")` (no `newline` argument).
  On this Windows environment, `Path.write_text`'s default `newline=None` silently translates every
  `\n` to `\r\n` on write, so the "original" family files were already CRLF before the test's
  explicit CRLF-conversion step ran -- that step then wrote the *same* bytes already on disk,
  so the comparison reported `MATCH` instead of the expected `DIFFERENT`.
- **Fix:** Every synthetic-tree write in this test file that participates in a byte-level
  comparison now passes `newline=""` explicitly (disables the translation; writes exactly the
  characters given), in `_build_evaluator_code_tree` and every restore/mutation write inside
  `test_the_manifest_comparison_reports_changed_added_and_removed_files`.
- **Files modified:** `tests/test_demo0_execution_path_reconciliation.py`
- **Verification:** Full file re-run, 14 passed; the CRLF-conversion assertion now genuinely
  exercises a changed-bytes path.
- **Committed in:** `f4d92d8070` (part of Task 2's commit; caught and fixed before the commit was
  made, so no separate fix-up commit was needed)

---

**Total deviations:** 1 auto-fixed (1 bug, Rule 1)
**Impact on plan:** Necessary for the test to actually exercise the CRLF-difference case it names;
no scope creep, no change to production code.

## Issues Encountered

- **Porcelain `' M'` modified-file count is 8, not the plan's literal-7 acceptance criterion.**
  The plan's Task 1 acceptance criterion (`git status --porcelain` count of lines starting `' M'`
  prints `7`) was written against a plan-time baseline of exactly the 7 Wave 2D modified paths
  (`examples/pilot_request.json`, three `generated/wave2d/evaluator-expansion/*.json` files, and
  three `scripts/*` files). Between plan authoring and this execution, the orchestrator's own
  phase-start bookkeeping wrote `.planning/STATE.md` (visible in its own frontmatter:
  `stopped_at: Phase 17 planned...`, `last_activity_desc: Phase 17 execution started`), adding an
  8th `' M'` entry that already existed *before* this plan's Task 1 began (confirmed: the
  conversation's own initial git-status snapshot, taken before I read any file, shows exactly the
  7 Wave 2D paths and no `.planning/STATE.md` entry; by the time I ran the check it was 8). This
  plan's own two commits touch none of the 7 Wave2D paths and do not touch `.planning/STATE.md`
  (I do not update STATE.md per this plan's binding constraints -- the orchestrator owns it), so
  the Wave 2D baseline itself is unperturbed; the count discrepancy is a timing artifact of the
  orchestrator's own legitimate write, not a defect in this plan's work. Recorded here rather than
  silently reported as 7.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `EXEC-01`, `EXEC-02`, and `TGT-01` are each **partially** advanced by this plan (the closure,
  byte-identity, and manifest slice of `EXEC-02`, plus the D17-05-test-1/D17-07 evidence
  `EXEC-01`'s six-question answers will cite); none is complete. `requirements-completed` is
  deliberately left empty in this SUMMARY's frontmatter -- the six-question answers (D17-06),
  the conclusion and gap list (D17-09..D17-12), and the TGT-01 criteria artifact (D17-13..D17-17)
  are plan 17-02's and later plans' own deliverables, and `requirements.mark-complete` was not
  invoked, per this plan's binding constraint against calling GSD tracking helpers.
- `EVALUATE_CLOSURE_MODULES`, `EVALUATE_CLOSURE_PATHS`, `BASELINE_COMMIT`,
  `compare_tracked_closure_to_baseline`, and the manifest's `check_evaluator_code_manifest` are all
  ready for plan 17-02 to build the six-question answers and the JSON artifact on top of.
- The Wave 2D baseline (7 pre-existing modified paths, ~250-260 pre-existing untracked paths) is
  intact aside from this plan's own five files; no `.planning/STATE.md`, `.planning/ROADMAP.md`, or
  `.planning/REQUIREMENTS.md` write was made by this plan.
- No blockers for plan 17-02.

## Self-Check: PASSED

All created files confirmed present on disk (`demo0_execution_path_reconciliation.py`,
`demo_0_evaluator_code_manifest.json`, `test_demo0_execution_path_reconciliation.py`,
`17-RED-OBSERVATIONS.md`, `17-01-SUMMARY.md`); both task commit hashes (`f35d7cd362`,
`f4d92d8070`) confirmed present in `git log --oneline --all`. This SUMMARY's own metadata
commit hash is necessarily not self-referenceable here; see the orchestrator's completion
report for it.

---
*Phase: 17-execution-path-external-target-reconciliation*
*Completed: 2026-09-12*
