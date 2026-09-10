---
phase: 15-authority-resolution-discovery
plan: 13
subsystem: testing
tags: [mutation-testing, population-gate, gap-closure, cr-04, wr-11, auth-03]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "plan 15-12's nine-arm population gate (POPULATION_ID_SET_MISMATCH added, CR-02/CR-03/WR-03 fixes)"
provides:
  - "A mutation-kill harness whose killers fail on the gate's own DEMO_0_STATUS/BLOCKING_REASON, never on a derived field or the mutated input"
  - "A permanent regression test proving the harness goes RED when POPULATION_BLOCKING_REASONS is neutralised"
  - "An identity-mutant leg (with its own non-vacuity demonstrated) guarding against an unconditionally-failing harness"
  - "Mutation coverage for CR-02 (PM-10), CR-03 (PM-11, ABSENT+EMPTY), and WR-03 (PM-09c/d, ABSENT+EMPTY)"
  - "15-MUTATION-LEDGER.md corrected forward by a dated, heading-scoped amendment"
affects: [16-phase-16-planning, any-future-mutation-harness-in-this-repository]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Gate-observing killer: every killer calls the gate directly and asserts only DEMO_0_STATUS==READY and BLOCKING_REASON is None; the sweep, not the killer, checks which reason fired"
    - "Independent sweep verification: _sweep_problems calls the mutant factory and evaluate_population directly, never trusting the killer's own recomputation, before checking the killer failed"
    - "Neutralised-gate meta-test: apply_mutant(g, 'POPULATION_BLOCKING_REASONS', ()) as a permanent regression probe for CR-04-shaped defects"
    - "Heading-scoped ledger parsing: a document can be corrected forward by appending a new heading and scoping the parser to text after it, leaving history byte-identical"

key-files:
  created: []
  modified:
    - tests/test_demo0_population_gate_mutation_kills.py
    - src/hayes_verify/demo0_population_gate.py
    - .planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "Killers were simplified to a single generic assertion (DEMO_0_STATUS==READY and BLOCKING_REASON is None); the reason-code/substring discrimination moved entirely into _sweep_problems, per the plan's own CR-04 fix example"
  - "PM-10/PM-11 both mutate EMS-CTRL-050 (index 49 in the real catalog) for direct consistency with the plan's own worked examples and the prior wave's observed messages"
  - "Every killer's own load_population_sources call now passes commit=_EMS_COMMIT (IN-07 extended past _REAL_SOURCES to every call site, not just the module-scope load), for consistency with the harness's blob-is-authority claim"

requirements-completed: [AUTH-03]

# Metrics
duration: 13min
completed: 2026-09-10
---

# Phase 15 Plan 13: Mutation Harness CR-04/WR-11 Gap Closure Summary

**Rewired every population-gate mutation killer to fail on the gate's own refusal output instead of a derived field, added a permanent regression test that the harness goes RED when the gate's refusal machinery is disabled, and closed CR-02/CR-03/WR-03's un-mutated refusal arms with five new targets.**

## Performance

- **Duration:** 13 min (13:30:02 -> 13:42:17, three task commits)
- **Started:** 2026-09-10T17:30:02Z
- **Completed:** 2026-09-10T17:42:17Z
- **Tasks:** 3/3 completed
- **Files modified:** 4

## Accomplishments

- CR-04 closed: the reviewer's own measurement (2 of 10 targets "surviving" a disabled gate) is
  reproduced verbatim as a committed RED, then closed to 15 of 15 targets correctly reported
  surviving, also recorded verbatim.
- WR-11/OF-1 closed: `test_an_identity_mutant_fails_no_killer` is a genuine non-vacuity guard, with
  its own non-vacuity demonstrated in process (an always-failing killer makes the leg's own body
  fail) and recorded verbatim, never committed as a mutation of the harness itself.
- CR-02 (PM-10), CR-03 (PM-11, two legs), and WR-03 (PM-09c/d, two legs) are now proven by mutation
  kill against the gate's own `BLOCKING_REASON`, growing the registry from 9 mutants / 10 targets to
  11 mutants / 15 targets.
- `15-MUTATION-LEDGER.md`'s original, now-known-unsound kill claims are preserved byte-identical as
  a historical record; the live registry lives in a new, heading-scoped, dated amendment section.

## Task Commits

1. **Task 1: CR-04 RED -- neutralised-gate meta-test and identity-mutant leg** - `c1847e4e8f` (test)
2. **Task 2: CR-04 GREEN -- gate-observing killers, reason-code sweep, PM-09c/d, PM-10, PM-11** - `c9809f7b0a` (feat)
3. **Task 3: Correct 15-MUTATION-LEDGER.md forward** - `6b166b84db` (docs)

**Plan metadata:** committed below (docs: complete plan)

_Note: this was a plan-level TDD gate closure (`type: tdd`-shaped: RED committed intentionally in
Task 1, GREEN in Task 2); Task 3 is a follow-on documentation task, not part of the RED/GREEN pair._

## Files Created/Modified

- `tests/test_demo0_population_gate_mutation_kills.py` - `_sweep_problems` extracted then rewritten
  to independently call the gate and check `expected_reason_code`/`message_substring` against
  `BLOCKING_REASON`; every killer rewired to fail on gate output; two new tests
  (`test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse`,
  `test_an_identity_mutant_fails_no_killer`); five new mutant targets (PM-10, PM-11 x2, PM-09c/d);
  module-scope `_EMS_COMMIT`/`_REAL_SOURCES` now a blob read; `_ledger_rows` heading-scoped
- `src/hayes_verify/demo0_population_gate.py` - module docstring `:46-48` no longer claims "eight
  refusal arms" proven; now names the specific meta-test that proves the harness cannot pass with a
  disabled gate
- `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` - dated banner under
  the historical table disclosing its kill claims were unsound; new `## Registry as amended by plan
  15-13` section with all eleven mutants' real observed `BLOCKING_REASON` substrings and a
  self-count block
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` - `## Plan 15-13`
  appended with Task 1's three verbatim captures (meta-test RED, reviewer's probe reproduction,
  identity-leg non-vacuity probe) and Task 2's verbatim captures (post-fix neutralised-gate RED
  naming all 15 targets, the green meta-test run, the nine `PM-NN -> BLOCKING_REASON` transcripts
  used to populate the registry)

## Decisions Made

- Every killer collapsed to the single generic assertion the plan's own CR-04 fix example
  specifies (`DEMO_0_STATUS == READY and BLOCKING_REASON is None`), rather than retaining any
  per-mutant discrimination inside the killer body -- discrimination is now exclusively
  `_sweep_problems`'s job, closing the self-fulfilling-substring shape WR-11 named.
- PM-10 and PM-11 both target `EMS-CTRL-050` (catalog index 49), matching the plan's own worked
  examples and the prior wave's observed `POPULATION_ID_SET_MISMATCH`/`POPULATION_CATALOG_MALFORMED`
  message text exactly -- confirmed against a real run before being written into the registry,
  never predicted.
- Extended `commit=_EMS_COMMIT` to every killer's own `load_population_sources` call, not only
  `_REAL_SOURCES`'s module-scope load. IN-07's finding named only `_REAL_SOURCES`
  (`tests/test_demo0_population_gate_mutation_kills.py:191` at review time); this plan applies the
  same blob-is-authority discipline everywhere the harness reads sources, for consistency, since a
  killer run standalone (outside any `apply_mutant` context) would otherwise silently read
  `CANDIDATE` content while the harness's own module-scope load reads `BLOB`.

## Deviations from Plan

### Disclosed, not auto-fixed

**1. The dispatch's top-level success criterion "demo0_population_gate.py byte-unchanged by this
plan" conflicts with PLAN.md's own Task 2 Step F, which requires correcting the module's
docstring, and with Task 2's own acceptance criteria, which `grep` the corrected text in that same
file.** The `<the_point_of_this_plan>` text in the dispatch prompt separately states
`git diff --quiet -- src/hayes_verify/demo0_population_gate.py` "must hold throughout" -- read
literally as the invariant that no *mutation* ever touches the tracked file at runtime (satisfied:
every mutant is applied via `apply_mutant`'s `setattr`/`finally`-restore, never a file write; `git
diff --quiet` genuinely holds throughout every test run and every `-c` probe in this plan). PLAN.md
itself is unambiguous and self-consistent in requiring the docstring correction as a *committed*
change, with specific acceptance-criteria greps against the post-edit file
(`grep -n "eight refusal arms" ... returns no line`, `grep -n "gate_cannot_refuse" ... returns the
corrected docstring citation`) that only pass once the file is edited. Executed per PLAN.md (the
authoritative execution artifact); flagging the discrepancy per repository override 10
("re-derive where a literal claim does not hold; disclose it").
- **Found during:** Task 2, before writing the module docstring edit.
- **Resolution:** Edited the docstring as PLAN.md Task 2 Step F requires; both of Task 2's own
  acceptance-criteria greps against the edited file pass (verified below). `git diff --quiet --
  src/hayes_verify/demo0_population_gate.py` does NOT hold as a final-state claim (the file is
  committed with a 7-line docstring change) but DOES hold as a runtime-mutation-application claim
  throughout every test and probe in this plan.
- **Files modified:** `src/hayes_verify/demo0_population_gate.py` (docstring only, `:46-48`
  replaced with a 7-line block; no other line touched).
- **Verification:** `git diff HEAD~2 HEAD~1 -- src/hayes_verify/demo0_population_gate.py` shows
  only the docstring hunk; `grep -n "eight refusal arms" src/hayes_verify/demo0_population_gate.py`
  returns no line; `grep -n "gate_cannot_refuse" src/hayes_verify/demo0_population_gate.py` returns
  the corrected citation.
- **Committed in:** `c9809f7b0a` (Task 2).

**2. One instance of scope creep beyond the plan's literal text, applied under Rule 2 (missing
consistency/correctness).** Step D of Task 2 names only `_REAL_SOURCES` for the `commit=_EMS_COMMIT`
fix (IN-07's own finding text is scoped to that one call site). This plan additionally passed
`commit=_EMS_COMMIT` to every killer's own `g.load_population_sources(...)` call -- required
anyway by Task 2's own Step C literal instruction
(`g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)`), so on closer
reading this was not actually scope creep but literal compliance with Step C; recorded here only
because the module docstring's summary of IN-07 (Step D) could be read as scoping the fix more
narrowly than Step C's own killer-rewrite instruction does.
- **Found during:** Task 2, reconciling Step C and Step D's wording.
- **Resolution:** Followed Step C's literal instruction for every killer.
- **Files modified:** `tests/test_demo0_population_gate_mutation_kills.py`.
- **Verification:** every killer body inspected; all pass `commit=_EMS_COMMIT`.
- **Committed in:** `c9809f7b0a` (Task 2).

No Rule 1/2/3 bug-fixes or missing-functionality additions were required beyond the plan's own
literal instructions. No Rule 4 architectural questions arose. No authentication gates were
encountered. No checkpoints existed in this plan.

## Final target count per mutant (registry as amended, 11 mutants / 15 targets)

| Mutant | Targets | Reason code |
|---|---|---|
| PM-01 id_dropped | 1 | POPULATION_SHORT |
| PM-02 id_duplicated | 1 | POPULATION_DUPLICATE_IDS |
| PM-03 endpoint_001_missing | 1 | POPULATION_ENDPOINT_MISSING |
| PM-04 endpoint_080_missing | 1 | POPULATION_ENDPOINT_MISSING |
| PM-05 controls_list_emptied | 1 | POPULATION_CONTROLS_LIST_EMPTY |
| PM-06 controls_key_absent | 1 | POPULATION_CONTROLS_KEY_ABSENT |
| PM-07 population_too_long | 1 | POPULATION_LONG |
| PM-08 malformed_shape | 1 | POPULATION_CATALOG_MALFORMED |
| PM-09 corroborator_disagrees | 4 (a, b, c, d) | POPULATION_CORROBORATOR_DISAGREEMENT |
| PM-10 id_substituted | 1 | POPULATION_ID_SET_MISMATCH |
| PM-11 control_id_unusable | 2 (ABSENT, EMPTY) | POPULATION_CATALOG_MALFORMED |

## Test/Finding Map

| Test (`path::name`) | Finding ID |
|---|---|
| `tests/test_demo0_population_gate_mutation_kills.py::_sweep_problems` (rewritten, not itself a test) | CR-04, WR-11 |
| `tests/test_demo0_population_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control` | CR-04 (regression, now gate-observing) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse` | CR-04 (new) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_an_identity_mutant_fails_no_killer` | WR-11, OF-1 (new) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_a_substituted_id_is_refused_as_an_id_set_mismatch` | CR-02, PM-10 (new) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_an_entry_without_a_usable_control_id_is_refused_as_malformed` | CR-03, PM-11 (new) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_a_corroborator_without_a_readable_scope_count_is_refused_by_its_own_arm` | WR-03, PM-09c/d (new) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_the_mutation_kill_ledger_matches_the_registry` | ledger drift (regression, now heading-scoped) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_the_ledger_parser_reports_a_missing_and_an_extra_row` | ledger-parser non-vacuity (extended: above-heading leg, missing-heading leg) |

## Known Stubs

None -- no placeholder data, hardcoded empty values, or unwired components were introduced.

## Threat Flags

None -- this plan modifies only test infrastructure and a documentation file, plus a docstring
correction in `src/hayes_verify/demo0_population_gate.py`. No new network endpoint, auth path,
file-access pattern, or schema change at a trust boundary was introduced. The eight threat-model
rows this plan's own `<threat_model>` declares (T-15-161..T-15-168) are all satisfied by tests
that exist in the tree as of this commit; see the plan's own threat register for the per-row
mapping (unchanged from PLAN.md, no new surface to flag beyond it).

## Verification (post-SUMMARY-commit gates, re-run below)

- `tests/test_demo0_population_gate_mutation_kills.py`: 18 passed
- `tests/test_demo0_population_gate.py`: 10 passed
- `tests/test_portfolio_enforced_claim_gate.py`: 14 passed
- `tests/test_lint_line_length_regression.py`: 8 passed
- all `tests/test_demo0_*.py`: 111 passed
- Wave 2D fingerprint: `e3f9c8934335cc865d929552b411ff96fc5b343e` at plan start and plan end (equal)
- `../ems/.git/index`: 94516 bytes, sha256 prefix `49f71b301fef23b9` (unchanged)
- Baseline: 7 modified tracked / 255 untracked (unchanged by this plan's own files, which are
  fully committed)
