---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 07
subsystem: reconciliation-tooling
tags: [determinism, ordering, hash-seed, jsonschema, demo0, phase-19]

requires:
  - phase: 19-01
    provides: "hayes_verify.demo0_summary (VOLATILE_FIELD_POINTERS, the eight-pointer allowlist populated as a home for this plan to widen), hayes_verify.demo0_report (render_claim/extract_claims/CLAIM_PATTERN)"
  - phase: 19-04
    provides: "measure_pushes/measure_merges (the PUSHES/MERGES commit walk this plan's real seeded builds re-run each time)"
  - phase: 19-06
    provides: "load_summary_inputs' full defect-order pipeline and load_summary, both untouched by this plan's list-ordering changes"
provides:
  - "_sorted_unique: the single sorting helper every builder-emitted list in demo0_summary.py now routes through, raising on a duplicate key and removing dependence on interpreter hash randomization or dict/set iteration order"
  - "strip_volatile_fields: deep-copies a built summary and removes each of the eight pinned VOLATILE_FIELD_POINTERS, raising on an unresolvable pointer"
  - "hayes_verify.demo0_report.mask_volatile_claims: replaces the printed value of any claim citing a volatile summary pointer with the literal <volatile>, leaving every other claim untouched"
  - "ORDERING_KEY_PRIORITY / ordering_violations / NO_DECLARED_ORDERING_KEY: a walker recursing through every array reachable from a built record, enforcing one pinned ordering rule; write_summary's fourth guard refuses on any violation"
  - "tests/test_demo0_terminal_determinism.py: seeded-subprocess equivalence modulo the allowlist, the allowlist's exactness and non-vacuity, a non-volatile/sibling difference detector, a deliberately-unsorted-build non-vacuity leg, the full walker test suite, and (CORRECTED, see key-decisions) the D19-24 prior-artifact sweep and its non-vacuity leg, both reading committed bytes via stream_git_object_provider.read_blob_bytes_at"
affects: [19-08, 19-09]

actuals:
  tokens: 18447
  tasks: 2
  commits: 4
  plan_head_before: de218c681ae74095f1c22fa4670e35a5a15a91d8

tech-stack:
  added: []
  patterns:
    - "One choke-point sorting function (_sorted_unique) that every builder-emitted list routes through, so a hash-seed-dependent mutation test can swap exactly one function and observe every downstream list's order become non-deterministic in a single move"
    - "The ordering walker classifies each array by element shape (all-scalar, all-dict via a declared priority key, or mixed) rather than by field name, so a collection added later is covered automatically -- the same 'derive from structure, not from a name list' discipline this phase's other gates already use"
    - "A seeded subprocess build that must ALSO regenerate a citation-checked report needs its own private generated/demo/ replica (the six other real inputs copied in, the fresh summary written to the same relative path) and an explicit --repository-root pointing at it -- demo0_report's citation resolver and artifact inventory always read from --repository-root, never from wherever --summary happens to point"

key-files:
  created:
    - tests/test_demo0_terminal_determinism.py
  modified:
    - src/hayes_verify/demo0_summary.py
    - src/hayes_verify/demo0_report.py
    - generated/demo/demo_0_summary.json
    - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md

key-decisions:
  - "CORRECTED 2026-09-14 (orchestrator measurement + developer ruling 'add sweep'): this decision originally read the prior-artifact ordering sweep (D19-24) as NOT added, because measuring the three invariants against the WORKING-TREE copy of the seven prior generated/demo/*.json artifacts found demo_0_external_target_criteria.json carrying 137 CRLF line endings. The orchestrator measured the COMMITTED blob (git show HEAD:<path>) at 0 CRLF: this repository's core.autocrlf=true converts LF to CRLF on checkout, so the working-tree read was of the wrong copy -- the artifact, as committed by Phase 17, was never defective. Re-applying the three invariants to all seven artifacts' COMMITTED bytes (read via hayes_verify.stream_git_object_provider.read_blob_bytes_at, one of this phase's two sanctioned subprocess readers, never Path.read_bytes()) finds all seven CONFORM. The developer ruled 'Resume 19-07, add sweep (Recommended)'; both tests/test_demo0_terminal_determinism.py::test_every_prior_demo_artifact_keeps_its_ordering_invariants and its non-vacuity leg ::test_the_prior_artifact_sweep_flags_a_reversed_control_id_array are now added, reading every prior artifact's committed bytes rather than its working-tree copy so a future core.autocrlf checkout can never reproduce this false positive. No prior artifact, schema, or Phase 15-18 test was touched by this correction. See 19-RED-OBSERVATIONS.md's 'Plan 19-07 correction' section for the full re-measurement and non-vacuity evidence."
  - "The Task 1 non-vacuity mutant script additionally neutralises the module's ordering_violations (s.ordering_violations = lambda record: []) once Task 2 added write_summary's own ordering guard in the same session. Without this, the correctly-functioning Task 2 guard would refuse to write the deliberately-unsorted mutant record before the equivalence check could ever observe it -- a real interaction between the two tasks' own controls, disclosed rather than silently patched around, and scoped to this one isolated test (Task 2's own tests independently prove the writer guard fires on a real, unmutated build)."
  - "Every seeded subprocess build in _build_pair writes its summary directly into a private tmp_path/repo_N/generated/demo/ replica (the six other real, unchanged input artifacts copied alongside it), and the report CLI is invoked with an explicit --repository-root pointing at that same replica. demo0_report's citation resolver (resolve_citation) and artifact-inventory builder both derive every path from --repository-root, never from --summary's own location -- an earlier attempt that passed only --summary against the real repository root produced a genuine claim_mismatches failure on hayes_verify_commit, because the citation resolved against the STALE, real committed summary instead of the one just built."
  - "Every builder-emitted list in demo0_summary.py (ID lists, component/gap rows, next_specifications, input_digests, key_provenance, counter_evidence, partition_mapping, volatile_field_pointers, departures, review_items, and each counter record's own enforcing_checks/commands) now routes through _sorted_unique rather than a bare sorted()/.sort() call. Two of these were previously built in insertion order rather than sorted at all -- the gate record's review_items and EXTERNAL_REPOSITORIES_MODIFIED's two-entry commands list -- so regenerating the summary with this plan's code genuinely reordered both in the committed artifact; this is disclosed as an intentional consequence of D19-25's ordering rule, not an accidental diff. filtered_path_patterns (a hand-authored git-reader pattern list, not something this builder derives from a hash-ordered collection) and terminal_precedence (a single object, never a list) are the two deliberate exclusions, each with an inline comment stating why."

requirements-completed: [TEST-01]

coverage:
  - id: D1
    description: "Two real seeded subprocess builds (PYTHONHASHSEED 0 and 4242) of both the summary and the report are proven equivalent modulo strip_volatile_fields/mask_volatile_claims"
    requirement: TEST-01
    verification:
      - kind: integration
        ref: "tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist"
        status: pass
    human_judgment: false
  - id: D2
    description: "VOLATILE_FIELD_POINTERS is pinned to exactly its declared eight pointers, and the pin is proven non-vacuous: it fires on both a widened (ninth-pointer) and a prefixed (parent-path) candidate allowlist"
    requirement: TEST-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_the_volatile_allowlist_is_exactly_the_declared_set"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_the_allowlist_pin_fires_on_a_widened_or_prefixed_allowlist"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected"
        status: pass
    human_judgment: false
  - id: D3
    description: "The seeded-equivalence assertion has genuinely been observed to fail: a deliberately unsorted build (via a hash-seed-dependent _sorted_unique replacement) produces different stripped output under two PYTHONHASHSEED values, observed RED before the corresponding pytest test was trusted"
    requirement: TEST-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_an_unsorted_build_differs_under_two_hash_seeds"
        status: pass
      - kind: integration
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md 'Plan 19-07 Task 1' section, verbatim RED command and output"
        status: pass
    human_judgment: false
  - id: D4
    description: "One pinned ordering rule (ORDERING_KEY_PRIORITY, ordering_violations) is enforced over every array in the committed summary; write_summary's fourth guard refuses an unsorted record and writes nothing; the walker's own RED was observed against the stale, pre-regeneration summary before being trusted"
    requirement: TEST-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_the_ordering_key_priority_is_exactly_the_declared_tuple"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_every_array_in_the_committed_summary_is_sorted_under_the_one_rule"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_the_walker_reports_an_unsorted_array"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_the_walker_visits_empty_and_nested_arrays"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_an_object_array_with_no_declared_ordering_key_is_a_violation"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_equal_ordering_keys_within_one_array_are_a_violation"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_the_writer_refuses_an_unsorted_summary"
        status: pass
      - kind: integration
        ref: "acceptance command: VIOLATIONS [] RED 1 against the regenerated generated/demo/demo_0_summary.json"
        status: pass
    human_judgment: false
  - id: D5
    description: "CORRECTED: the seven prior generated/demo/*.json artifacts are measured, never rebuilt, against three ordering invariants read from their COMMITTED bytes (via stream_git_object_provider.read_blob_bytes_at, never the working-tree copy); all seven CONFORM, and the sweep test plus its control-ID-reversal and CRLF-conversion non-vacuity legs are added. The originally-recorded CRLF finding on demo_0_external_target_criteria.json was a core.autocrlf checkout artifact of the working-tree read, not a defect in the committed blob -- resolved by the orchestrator's own measurement and a developer ruling to add the sweep."
    requirement: TEST-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_every_prior_demo_artifact_keeps_its_ordering_invariants"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_determinism.py::test_the_prior_artifact_sweep_flags_a_reversed_control_id_array"
        status: pass
      - kind: integration
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md 'Plan 19-07 correction' section"
        status: pass
      - kind: integration
        ref: "git diff --quiet 1f1d46ed45 -- <the seven prior artifacts> exits 0 (none rebuilt or touched)"
        status: pass
    human_judgment: false
  - id: D6
    description: "Regression: no existing DEMO-0 or portfolio-gate test broke across either task's commit. 1073 passed after Task 1, 1080 passed after Task 2 (tests/test_portfolio_enforced_claim_gate.py plus every tests/test_demo0_*.py, the latter now including this plan's own seven-test determinism file); line-length regression gate 8 passed after each task; ruff clean on every edited .py file"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19"
        status: pass
    human_judgment: false

duration: ~165min
completed: 2026-09-14
status: complete
---

# Phase 19 Plan 07: Determinism -- Seeded Equivalence Modulo a Pinned Allowlist, and One Ordering Rule Enforced at Write Time Summary

**Two real subprocess builds under different `PYTHONHASHSEED` values are now proven equivalent modulo an exactly-pinned, non-vacuous eight-pointer volatile-field allowlist, every array the summary/report builders emit is enforced under one pinned ordering rule at write time, and the seven prior artifacts are now swept for the same invariants over their COMMITTED bytes -- after a working-tree read of one artifact briefly reported a CRLF defect that turned out to be this repository's own `core.autocrlf` checkout behavior, not a real one.**

## Performance

- **Duration:** ~165 min (dominated by real subprocess builds: each full `demo0_summary` build re-runs the ~378-commit PUSHES/MERGES walk, ~60-90s; the DEMO-0 regression after each task ran 1824s and 1957s respectively; the post-close correction's own full-file re-run took 187.55s; all launched `run_in_background: true` and polled via until-loops rather than blocked on in the foreground)
- **Tasks:** 2
- **Files created:** 1 (`tests/test_demo0_terminal_determinism.py`)
- **Files modified:** 5
- **Commits:** 3 (`1c4bc320f1`, `744888f230`, `56d24197d4`)

## Accomplishments

- **Task 1 -- seeded equivalence, the allowlist pin, and the unsorted-build non-vacuity leg.**
  `_sorted_unique` is now the single sorting choke-point every builder-emitted list in
  `demo0_summary.py` routes through (ID lists, component/gap rows, `next_specifications`,
  `input_digests`, `key_provenance`, `counter_evidence`, `partition_mapping`,
  `volatile_field_pointers`, `departures`, `review_items`, and every counter record's own
  `enforcing_checks`/`commands`), raising `Demo0SummaryInvalidError` on a duplicate key.
  `strip_volatile_fields` deep-copies a built summary and deletes each of the eight already-
  declared `VOLATILE_FIELD_POINTERS`, raising if a pointer does not resolve.
  `demo0_report.mask_volatile_claims` replaces the printed value of any claim citing one of those
  eight pointers with the literal `<volatile>`. `tests/test_demo0_terminal_determinism.py`'s
  `_build_pair` runs the real CLIs in fresh subprocesses (`sys.executable`, never a bare `python`)
  against a private `generated/demo/` replica per seed (needed because `demo0_report`'s citation
  resolver and artifact inventory always read from `--repository-root`, never from wherever
  `--summary` points -- discovered as a genuine failure on the first real run and fixed before
  trusting the test). Two real seeded builds (0, 4242) compare equal after stripping; the
  allowlist is pinned exact and proven to fire on a widened or prefixed candidate; a non-volatile
  or sibling field difference is independently detected; and a deliberately unsorted build (via a
  hash-seed-dependent `_sorted_unique` replacement in a `-c` mutant script) is proven to differ
  under the same two seeds -- observed genuinely RED (a real `AssertionError`) before the
  corresponding pytest test was trusted.
- **Task 2 -- the ordering walker, the writer's fourth guard, and the prior-artifact sweep.**
  `ORDERING_KEY_PRIORITY` (ten candidate keys, most-specific first) and `ordering_violations`
  recurse through every object and array reachable from a built record: a scalar array not
  strictly ascending, an object array with no declared key present in every element
  (`NO_DECLARED_ORDERING_KEY`), an object array not ascending by its declared key, or a
  mixed-type array are each reported by JSON path; arrays of length 0 or 1 are visited (their
  contents still walked) but are never violations. `write_summary` gained its fourth guard,
  refusing on any violation. Regenerating the summary with Task 1+2's code exposed that two lists
  -- the gate record's `review_items` and `EXTERNAL_REPOSITORIES_MODIFIED`'s two-entry `commands`
  -- had never actually been sorted (built in declaration/insertion order); both are now correctly
  ordered in the committed artifact, and the walker's own RED (observed against the stale,
  pre-regeneration file: two pre-existing violations, three after injecting a third) is recorded
  before the clean, post-regeneration state (zero violations, one after injection) is trusted.
  Measuring the three D19-24 invariants against the seven prior `generated/demo/*.json` artifacts
  (before writing any sweep test, per this task's own instruction) initially found six clean and
  one -- `demo_0_external_target_criteria.json`, a Phase 17 artifact -- carrying 137 CRLF line
  endings, over a WORKING-TREE read. **Corrected post-close**, per an orchestrator measurement and
  a developer ruling: this repository's `core.autocrlf=true` converts the committed LF bytes to
  CRLF on checkout, so the committed blob (`git show HEAD:<path>`, and equivalently
  `stream_git_object_provider.read_blob_bytes_at`) has 0 CRLF and CONFORMS to all three
  invariants, as do all seven artifacts. `test_every_prior_demo_artifact_keeps_its_ordering_
  invariants` and its non-vacuity leg `test_the_prior_artifact_sweep_flags_a_reversed_control_id_
  array` are now added, reading every prior artifact's committed bytes through the sanctioned
  reader rather than the working-tree copy, so a future checkout can never reproduce this false
  positive. See `19-RED-OBSERVATIONS.md`'s "Plan 19-07 correction" section for the full
  re-measurement.

## Task Commits

1. **Task 1: Seeded equivalence modulo a pinned allowlist, and the unsorted branch it must
   catch** - `1c4bc320f1` (feat)
2. **Task 2: One pinned ordering rule enforced by a walker at write time, and the prior-artifact
   ordering sweep** - `744888f230` (feat)
3. **Post-close correction: add the D19-24 prior-artifact sweep, reading committed bytes** (
   orchestrator measurement + developer ruling "add sweep", 2026-09-14) - `56d24197d4` (fix)

_Note: both tasks carry `tdd="true"`; this repository's `workflow.tdd_mode` is not configured and
the plan's own frontmatter is `type: execute` (not `type: tdd`), so the formal `gsd_run check
tdd-red-evidence` plan-level gate does not apply here -- the same disposition every prior Phase 19
SUMMARY recorded. Both tasks' explicit "observed RED first" requirements were followed literally:
the unsorted-build comparison, the widened/prefixed allowlist pin, and the ordering walker's own
RED were each run uncaught before the corresponding pytest assertions were written or trusted, and
are recorded verbatim in `19-RED-OBSERVATIONS.md`. Tests and implementation were written and
verified together in a single `feat` commit per task rather than split into separate `test`/`feat`
commits, matching every prior Phase 19 plan's disposition. The post-close correction's own two new
tests and their non-vacuity RED were likewise run and observed before being trusted, and are
recorded in `19-RED-OBSERVATIONS.md`'s "Plan 19-07 correction" section._

## Files Created/Modified

- `tests/test_demo0_terminal_determinism.py` - `_build_pair`, `_allowlist_pin_failure`, the five
  Task 1 tests, the seven Task 2 walker tests, and (post-close correction) the two prior-artifact
  sweep tests plus `_prior_artifact_violations`/`_read_committed_prior_artifact` (fourteen tests
  total)
- `src/hayes_verify/demo0_summary.py` - `_sorted_unique`, `strip_volatile_fields`,
  `_delete_json_pointer`, `ORDERING_KEY_PRIORITY`, `NO_DECLARED_ORDERING_KEY`, `_is_scalar`,
  `_array_violation`, `ordering_violations`; every builder-emitted list routed through
  `_sorted_unique`; `write_summary`'s fourth guard
- `src/hayes_verify/demo0_report.py` - `mask_volatile_claims`, `_SUMMARY_CITATION_PREFIX`
- `generated/demo/demo_0_summary.json` - regenerated: `review_items` and one counter's `commands`
  now genuinely sorted; `hayes_verify_commit`/`built_at_utc`/commit-walk-count drift is the
  expected volatile-field movement (override 16's regeneration rule)
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` - regenerated to match
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` - two
  new sections, "Plan 19-07 Task 1" and "Plan 19-07 Task 2" (the latter split into the walker's
  own RED and the prior-artifact findings)

## Decisions Made

See `key-decisions` in the frontmatter for the four decisions made during execution (the
CRLF-driven sweep-test omission, the mutant script's `ordering_violations` neutralisation, the
per-seed `generated/demo/` replica needed for report citation resolution, and the disclosed
reordering of `review_items`/`commands` as an intentional consequence of the ordering rule).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The report CLI resolved citations against the real repository root, not the
seeded build's own summary**
- **Found during:** Task 1, first real run of
  `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- **Issue:** `_build_pair`'s first draft wrote each seed's summary to a standalone `tmp_path`
  file and invoked the report CLI with only `--summary`/`--output` overridden. `demo0_report`'s
  `claim_mismatches`/`resolve_citation` and `_build_artifact_inventory_rows` all derive their
  paths from `--repository-root` (default: the real repository), never from `--summary`'s own
  location, so every citation to `hayes_verify_commit` (and any other field that legitimately
  moves between builds) resolved against the STALE, real committed
  `generated/demo/demo_0_summary.json` instead of the one just built -- a genuine
  `Demo0ReportInvalidError: claim_mismatches found 1 mismatch(es)` on the first real run.
- **Fix:** Each seed now gets a private `tmp_path/repo_N/generated/demo/` directory: the six
  other real, unchanged input artifacts are copied in, the summary CLI writes its own output
  directly to that directory's `demo_0_summary.json`, and the report CLI is invoked with an
  explicit `--repository-root` pointing at that same directory.
- **Files modified:** `tests/test_demo0_terminal_determinism.py`
- **Verification:** both real-subprocess tests
  (`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`,
  `test_a_non_volatile_or_sibling_difference_between_builds_is_detected`) pass; the full
  twelve-test file passes twice (once before, once after restoring Task 2's ordering guard)
- **Committed in:** `1c4bc320f1` (Task 1 commit)

**2. [Rule 1 - Bug] Task 2's own writer guard would refuse the Task 1 non-vacuity mutant before
it could be observed**
- **Found during:** the first full-file run after Task 2's ordering walker and `write_summary`
  guard were added in the same working session
- **Issue:** `test_an_unsorted_build_differs_under_two_hash_seeds`'s mutant script corrupts
  `_sorted_unique` to produce hash-seed-dependent list order. Once Task 2's `ordering_violations`
  guard existed in `write_summary`, it correctly caught the resulting unsorted arrays and refused
  to write the file (`Demo0SummaryInvalidError: ordering violation`), so the mutant subprocess
  exited non-zero and the test's own `assert returncode == 0` failed -- a genuine, disclosed
  interaction between the two tasks' controls, not a bug in either guard.
- **Fix:** The mutant script additionally sets `s.ordering_violations = lambda record: []`,
  neutralising only that one guard for this isolated observation; Task 2's own seven tests
  independently prove the guard fires correctly on a real, unmutated build.
- **Files modified:** `tests/test_demo0_terminal_determinism.py`
- **Verification:** `test_an_unsorted_build_differs_under_two_hash_seeds` passes with the guard
  present; the RED command in `19-RED-OBSERVATIONS.md` was re-run with the final (neutralising)
  script before being trusted
- **Committed in:** `744888f230` (Task 2 commit, since the neutralisation line only makes sense
  once Task 2's guard exists)

**3. [Rule 1 - Bug, corrected post-close] The D19-24 prior-artifact measurement read the
working-tree copy instead of the committed blob**
- **Found during:** post-close review; the orchestrator measured `git show
  HEAD:generated/demo/demo_0_external_target_criteria.json` directly against the working-tree
  file this plan's Task 2 had read via `Path.read_bytes()`.
- **Issue:** This repository's `core.autocrlf` is `true`. Git converts the committed LF bytes of
  `demo_0_external_target_criteria.json` (a Phase 17 artifact, unchanged since `020ee79804`) to
  CRLF on checkout. Task 2's original measurement opened the working-tree file directly and found
  137 CRLF bytes, concluding -- incorrectly -- that the committed artifact itself was defective.
  The committed blob has 0 CRLF and conforms to all three D19-24 invariants, as do all seven prior
  artifacts.
- **Fix:** `_read_committed_prior_artifact` reads every prior artifact's bytes through
  `hayes_verify.stream_git_object_provider.read_blob_bytes_at` at live HEAD -- never
  `Path.read_bytes()` on the working-tree copy -- so a future `core.autocrlf` checkout can never
  reproduce this false positive. `test_every_prior_demo_artifact_keeps_its_ordering_invariants`
  and its non-vacuity leg `test_the_prior_artifact_sweep_flags_a_reversed_control_id_array` are
  now added.
- **Files modified:** `tests/test_demo0_terminal_determinism.py`,
  `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md`
  (a dated correction section appended, the original mistaken measurement left unedited per that
  file's own append-only policy)
- **Verification:** both new tests pass; the non-vacuity leg's two RED observations (a reversed
  control-ID array, and an LF-to-CRLF conversion of the same committed bytes) were each run
  uncaught before being trusted; the full fourteen-test file passes (187.55s)
- **Committed in:** `56d24197d4` (post-close correction commit, per the developer's ruling "add
  sweep")

---

**Total deviations:** 3 auto-fixed (2 Rule 1 bugs found during the plan's own two tasks, plus this
one Rule 1 bug found and corrected post-close). **Impact:** All three were necessary for the
plan's own tests and findings to be genuinely correct; none expanded scope beyond what Task 1/2
already declared, and the post-close correction touched no prior artifact, schema, or Phase 15-18
test.

## Issues Encountered

- **Two long DEMO-0 regressions, watched via until-loop polling.** Both
  `tests/test_portfolio_enforced_claim_gate.py` + `tests/test_demo0_*.py` runs (1824.75s after
  Task 1, 1957.17s after Task 2 -- the latter now also re-running this plan's own seven-test
  determinism file inside the glob) were launched `run_in_background: true`, output redirected to
  a log file, and polled via bounded `until`-style wait loops (`grep` for a pytest summary line,
  `sleep 10`, capped at 60 iterations per loop, chained across multiple loop invocations) rather
  than blocked on in a single foreground call, per this plan's own wave note and the orchestrator's
  standing guidance about prior plans' watchdog interruptions on multi-minute runs.
- **A CRLF finding that was a checkout artifact, not a defect -- corrected post-close.** The
  original Task 2 measurement of `generated/demo/demo_0_external_target_criteria.json` (Phase 17)
  read the working-tree copy (137 CRLF) rather than the committed blob (0 CRLF), because this
  repository's `core.autocrlf=true` converts LF to CRLF on checkout. The orchestrator's own
  measurement and a developer ruling ("add sweep") corrected this; see Deviation 3 above. The
  artifact remains unchanged by this plan throughout (`git diff --quiet 1f1d46ed45 -- <the seven
  prior artifacts>` exits 0 both before and after the correction).
- None beyond the three auto-fixed deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `_sorted_unique` and `ordering_violations` are now the two mechanisms any later plan adding a
  new list-valued field to the summary must be aware of: a new list should route through
  `_sorted_unique` with an appropriate key, and the walker will independently catch it if it does
  not (via `NO_DECLARED_ORDERING_KEY` if no declared key is present, or an ordering violation if
  it is present but the list is not actually sorted).
- `strip_volatile_fields`/`mask_volatile_claims` are available for any later plan needing to
  compare two builds' outputs modulo the volatile allowlist without re-deriving the comparison.
- **Resolved, no longer open:** the D19-24 prior-artifact sweep is now complete for all seven
  artifacts. Any later plan reading a `generated/demo/*.json` artifact's bytes for a similar
  invariant check should read them through `stream_git_object_provider.read_blob_bytes_at` (or an
  equivalent committed-bytes read), never `Path.read_bytes()` directly on this repository's
  `core.autocrlf=true` working tree, to avoid reproducing this same false positive.
- No blockers. `.planning/STATE.md`, `.planning/ROADMAP.md`, and `.planning/REQUIREMENTS.md` were
  not touched by this plan, per repository override 7 and this execution's explicit instruction --
  the orchestrator owns those writes at phase close. No `state.*` helper, `roadmap.*` mutator,
  `requirements.mark-complete`, or `phase.complete` was called. No piped pytest judgement was used
  to determine pass/fail (pytest's own summary line was read from the redirected log file in
  every case). No full-suite run was performed (that belongs to plan `19-09` alone, per override
  3) -- both regressions were scoped to `tests/test_portfolio_enforced_claim_gate.py` plus every
  `tests/test_demo0_*.py`. Nothing in `../ems` was written, staged, fetched, or configured. No
  checkpoint was presented, ruled on, or auto-approved.

## Self-Check: PASSED

- `tests/test_demo0_terminal_determinism.py` FOUND
- `src/hayes_verify/demo0_summary.py` FOUND
- `src/hayes_verify/demo0_report.py` FOUND
- `generated/demo/demo_0_summary.json` FOUND
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` FOUND
- Commit `1c4bc320f1` FOUND in `git log --oneline --all`
- Commit `744888f230` FOUND in `git log --oneline --all`
- Commit `56d24197d4` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD` (post-close correction commit) lists exactly two files,
  no deletions; Task 2 commit (`744888f230`) lists exactly five files, no deletions; Task 1 commit
  (`1c4bc320f1`) lists exactly four files, no deletions
- CR bytes confirmed 0 in every file this plan wrote or modified
  (`generated/demo/demo_0_summary.json`, `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md`,
  `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md`,
  `src/hayes_verify/demo0_summary.py`, `src/hayes_verify/demo0_report.py`,
  `tests/test_demo0_terminal_determinism.py`)
- `ordering_violations` over the committed `generated/demo/demo_0_summary.json` returns `[]`
- `_prior_artifact_violations` over each of the seven prior artifacts' committed bytes (via
  `stream_git_object_provider.read_blob_bytes_at`) returns `[]`
- `git status --porcelain --untracked-files=no` after all three commits shows only the
  pre-existing, unrelated Wave 2D modifications (`examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`)
  -- none of this plan's own paths
- `git diff --quiet 1f1d46ed45 -- generated/demo/demo_0_authority_record.json
  generated/demo/demo_0_control_support_matrix.json
  generated/demo/demo_0_execution_path_reconciliation.json
  generated/demo/demo_0_external_target_criteria.json
  generated/demo/demo_0_evaluator_code_manifest.json
  generated/demo/demo_0_component_reuse_matrix.json generated/demo/demo_0_runtime_gap_matrix.json`
  exits 0 (none of the seven prior artifacts touched)

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-14*
