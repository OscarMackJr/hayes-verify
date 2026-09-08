---
phase: 14-v1-0-debt-triage
plan: 07
subsystem: governance
tags: [governance, debt-triage, closure-record, ast-resolver, full-suite]

# Dependency graph
requires:
  - phase: 14-v1-0-debt-triage
    provides: "14-01's 19-row 14-DEBT-TRIAGE.md census; 14-02's genuine developer ruling on V1-01/V1-12/V1-15; 14-03..14-06's seven discharging tests"
provides:
  - "14-DEBT-CLOSURE.md -- the 19-row final disposition record, DEBT-02's closing statement and ROADMAP Phase 14 Success Criterion 3's evidence"
  - "tests/test_governance_coverage_phase_fourteen_debt_closure.py -- a self-contained resolver proving every discharged row's citation exists and is collected, every accept row's rationale is non-empty, and every pending row names a date and a next action"
  - "The phase's one budgeted full-suite run: 1323 passed / 0 failed / 0 errors / 360.02s, reconciled exactly against 1307+16"
affects: ["/gsd:verify-work (phase completion, DEBT-02 status)", "a not-yet-written follow-up plan for V1-12"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Self-contained AST/Path.resolve() citation resolver over a disposition table, copying CR-03/CR-04/WR-07's repaired semantics in behaviour, not code (same discipline as tests/test_governance_coverage_phase_fourteen_checkpoint.py and tests/test_governance_coverage_phase_seven_security.py)"
    - "Optional discard_backtick_span_citations parameter built into the real resolver specifically to reproduce CR-04's original defect on demand for the mandatory RED capture, rather than maintaining a second throwaway copy of the function"

key-files:
  created:
    - .planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md
    - tests/test_governance_coverage_phase_fourteen_debt_closure.py
  modified: []

key-decisions:
  - "V1-12 recorded as requires-developer-disposition -- the closest of the four allowed values, not a clean fit -- because the developer's ruling ('Pin by test') directs a fix that remains unimplemented and unplanned; this document says so explicitly rather than mislabeling it accept (no risk was accepted) or silently letting the label's literal 'not answered' text stand uncorrected (an answer was given)."
  - "DEBT-02 is not ticked. On the evidence in 14-DEBT-CLOSURE.md, one of the ten still-true-and-actionable items (V1-12) is neither discharged nor accepted -- DEBT-02's own text requires one of those two outcomes for every such item. This plan does not tick it, and does not invoke requirements.mark-complete at all, per its own binding constraint."
  - "V1-01 and V1-15's accept rows quote the developer's verbatim ruling from 14-02-SUMMARY.md exactly, with no rationale attributed to the developer beyond those words; surrounding context (from 14-JUDGEMENT-CALLS.md's own prepared, non-binding recommendation) is labelled explicitly as this record's own framing, not the developer's."

requirements-completed: []

# Metrics
duration: ~55min
completed: 2026-09-08
---

# Phase 14 Plan 07: v1.0 Debt Triage Final Closure Summary

**Wrote the 19-row final disposition record over all of v1.0's `tech_debt` items, built and RED-observed a resolver proving every `discharged` row's citation genuinely exists and is collected, and took the phase's one budgeted full-suite run (1323 passed / 0 failed, exactly reconciling against the 1307 pre-phase baseline plus this phase's 16 new tests) -- closing the phase honestly, with one item (V1-12) recorded outstanding rather than papered over.**

## Performance

- **Duration:** ~55 min
- **Started:** 2026-09-08 (continuing directly from plan 14-06's close)
- **Completed:** 2026-09-08
- **Tasks:** 3
- **Files modified:** 2 (both created; `git diff --quiet -- src/` exits `0` for the whole plan)

## Accomplishments

- `14-DEBT-CLOSURE.md` -- all 19 of v1.0's `tech_debt` items given a final disposition drawn from
  exactly four allowed values (9 `already-closed-deliberately`, 7 `discharged`, 2 `accept`, 1
  `requires-developer-disposition`), with a programmatic self-count and per-disposition count
  derived from the same parse so the prose and the table cannot drift.
- `tests/test_governance_coverage_phase_fourteen_debt_closure.py` -- a self-contained, five-test
  resolver: `test_the_closure_record_covers_all_nineteen_items`, `test_every_discharged_row_cites_a_
  resolvable_test`, `test_every_accept_row_carries_a_nonempty_rationale`, `test_every_pending_row_
  names_a_date_and_a_next_action`, and `test_the_closure_record_resolver_can_actually_fire` (the
  mandatory non-vacuity gate, six failure controls plus one positive control).
- Two RED captures taken and recorded verbatim below, before the resolver was believed.
- The phase's one budgeted full-suite run: **1323 passed in 360.02s (0:06:00), exit code 0** --
  reconciling exactly against 1307 (pre-phase) + 16 (this phase's new tests): no discrepancy.
- V1-12 (N4) recorded honestly: the developer *did* rule ("Pin by test"), and that ruling directs a
  fix that remains unimplemented and unplanned -- this record does not mark it `discharged` (no test
  exists, verified this session) or `accept` (no risk was accepted).
- Two corrections carried/added in § 5 of the closure record (the `aa4_suite_coverage_analyser.py`
  path fix from plan `14-01`, and plan `14-06`'s `seal_blocked_run` gate-1/2/3 shape correction),
  plus a third, new one: this plan's own Task 1 instructions assumed only two outcomes for the
  routed-checkpoint items, and V1-12 does not fit that binary -- stated explicitly rather than
  smoothed into a false `accept` or a false "not answered."

## Task Commits

1. **Task 1: Write the final disposition record** -- `d991f039f5` (docs)
2. **Task 2: Build the resolver that proves the closure record's citations are real** -- `04b7b77e15` (test)
3. **Task 3: The one budgeted full-suite run and the closing assertions** -- `24b0e70ca2` (docs)

_No separate `feat`/`fix` commit exists: this plan touches no production file (`git diff --quiet --
src/` exits `0` for the whole plan)._

## Files Created/Modified

- `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md` -- the 19-row final disposition record,
  count reconciliation, Success Criterion 3 answer, three corrections, seven named non-actions, and
  the full-suite verification section (filled in by Task 3).
- `tests/test_governance_coverage_phase_fourteen_debt_closure.py` -- the resolver: table parsing
  (CR-03's repair -- a malformed row raises), citation extraction including backtick-span citations
  (CR-04's repair), and resolution via `Path.resolve()` containment (WR-07's repair) plus `ast`
  module-level `FunctionDef` lookup.

## The 19-row disposition table (verbatim summary)

| Disposition | Count | Rows |
|---|---|---|
| `already-closed-deliberately` | 9 | V1-06, V1-07, V1-09, V1-10, V1-13, V1-14, V1-17, V1-18, V1-19 |
| `discharged` | 7 | V1-02, V1-03, V1-04, V1-05, V1-08, V1-11, V1-16 |
| `accept` | 2 | V1-01, V1-15 |
| `requires-developer-disposition` | 1 | V1-12 |

**9 + 7 + 2 + 1 = 19.** Programmatic self-count over `14-DEBT-CLOSURE.md` itself:
`./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md').read_text(encoding='utf-8'); rows=re.findall(r'^\| (V1-(?:0[1-9]|1[0-9])) \|', t, re.M); print(len(rows), len(set(rows)))"`
prints `19 19`.

## V1-12 (N4) -- recorded honestly as outstanding, not papered over

**The developer's verbatim ruling** (`14-02-SUMMARY.md` § "Task 3 -- Status",
`DEVELOPER RESPONSE (VERBATIM):` block, given 2026-09-08): "V1-12: Pin by test". This directs a fix
-- a new test asserting `validate_evidence_record`'s own correctness, per `14-JUDGEMENT-CALLS.md`
§ V1-12 option (a). Plan `14-02`'s own binding constraint required that no fix be implemented in that
plan regardless of what was ruled. Verified **this session**, no later plan implemented it either:

```
./.venv/Scripts/python.exe -c "import subprocess; out = subprocess.run(['git','grep','-rn','--','validate_evidence_record','--','*.py'], capture_output=True, text=True, cwd='.'); print(out.stdout)"
src/hayes_verify/aa4_evidence_contract.py:162:def validate_evidence_record(record: dict) -> None:
```

Exactly one hit: the function's own `def`. No test file references the name anywhere in the tree.

**This closure record therefore does not mark V1-12 `discharged`** (no enforcing test exists) **and
does not mark it `accept`** (the developer directed engineering work; they did not accept the risk).
It is recorded under `requires-developer-disposition` as the closest of the four allowed values, with
the mismatch stated explicitly in the row itself and in § 3 (Success Criterion 3): a ruling *was*
given, and what remains outstanding is not a developer decision but an unimplemented, unplanned
engineering task the ruling directs. **Next action:** author a follow-up plan adding a test that
constructs `validate_evidence_record` directly and asserts (i) a valid record raises nothing, (ii) an
invalid record raises `jsonschema.exceptions.ValidationError`, and (iii) the `registry=` kwarg is
genuinely load-bearing. **This follow-up plan does not exist yet and is not created by this plan.**
Naming it here so `/gsd:verify-work` is not asked to infer it.

## Success Criterion 3 -- answered directly

Zero items remain unclassified or ambiguous: every one of the 19 rows carries exactly one of four
precisely defined values, reconciling programmatically. This is **not** the same claim as "every item
is closed" -- V1-12's row is a definite classification (a ruling given, quoted; a fix directed;
unimplemented; no follow-up plan), not an ambiguous one. **DEBT-02 is therefore not complete after
this plan.** `.planning/REQUIREMENTS.md`'s DEBT-02 checkbox and `.planning/ROADMAP.md`'s Phase 14
top-checklist checkbox are both left unticked by this plan, and `requirements.mark-complete` is not
invoked at all for this plan -- both per this plan's own binding constraints ("Do not tick any
ROADMAP or REQUIREMENTS checkbox... this plan does not invoke it and does not tick by hand").

## RED Captures (verbatim)

### Capture 1 -- CR-04's original defect reproduced: citations inside backtick spans discarded

The shipped resolver's `_cell_citations` function has a `discard_backtick_span_citations` parameter
(default `False`) built in specifically for this capture -- not a separate throwaway copy. Temporarily
edited line 267 of the test file from `_cell_citations(row1_parsed[3])` to
`_cell_citations(row1_parsed[3], discard_backtick_span_citations=True)`, then ran:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_debt_closure.py -k "resolver_can_actually_fire" --basetemp=.pytest-temp
```

```
F                                                                        [100%]
================================== FAILURES ===================================
_____________ test_the_closure_record_resolver_can_actually_fire ______________
    (row1_parsed,) = _closure_rows(row1)
    citations1 = _cell_citations(row1_parsed[3], discard_backtick_span_citations=True)
>   assert citations1, "control 1 setup produced no citations to test against"
E   AssertionError: control 1 setup produced no citations to test against
E   assert frozenset()

tests\test_governance_coverage_phase_fourteen_debt_closure.py:268: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_record_resolver_can_actually_fire
1 failed, 4 deselected in 0.13s
```

With the weakness active, the nonexistent-test citation -- written inside backticks, exactly as every
citation in `14-DEBT-CLOSURE.md` is -- vanishes entirely instead of being caught and failing loudly.
The control's own setup assertion is what fails, proving the weakened resolver would have silently
validated nothing for this row rather than catching the fabrication. Reverted immediately after (line
267 restored to `_cell_citations(row1_parsed[3])`); re-ran the full file, confirmed green (`5 passed`).

### Capture 2 -- a mangled scratch copy of the real closure record, held outside `.planning/`

A scratch script (`red_capture_2_mangled_closure.py`, written to this session's scratchpad directory,
never inside `.planning/` or `tests/`) read the **real, unmodified** `14-DEBT-CLOSURE.md` text into
memory, appended `_MANGLED_FOR_RED_CAPTURE` to one discharged row's (V1-02's) citation name, wrote the
mangled text to a scratch file in the same scratchpad directory, then drove the shipped resolver's own
`_closure_rows` / `_cell_citations` / `_resolve_citation` functions (imported directly from the
tracked test module, unmodified) against the mangled text:

```
problems found: 1
 - V1-02: tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site_MANGLED_FOR_RED_CAPTURE -- citation names a function not defined at module level in tests/test_aa4_run_orchestration.py: tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site_MANGLED_FOR_RED_CAPTURE
real 14-DEBT-CLOSURE.md confirmed byte-identical to before this script ran
```

The resolver caught the mangled citation and named the row (`V1-02`) exactly as the plan's acceptance
criteria require. The real, tracked `14-DEBT-CLOSURE.md` was confirmed byte-identical before and
after this script ran -- it was never touched, only read.

After both captures, `git diff --quiet -- tests/test_governance_coverage_phase_fourteen_debt_
closure.py` (against the version already committed at `04b7b77e15`) shows no residual change:
the shipped file is exactly as committed, with the real (unweakened) call restored.

## Full-suite verification (verbatim)

```
./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp
1323 passed in 360.02s (0:06:00)
```
Exit code `0`. No failures, no errors, no skips.

**Arithmetic against the 1307 pre-phase baseline:**

```
14-02:  3   (tests/test_governance_coverage_phase_fourteen_checkpoint.py)
14-03:  2   (N3 reverse leg; T-3-37 by_code test)
14-04:  2   (REVIEWED_MODULES totality; MODULE_ENTRY_POINTS totality)
14-05:  2   (Phase 1 forward correspondence; cross-module reverse totality)
14-06:  2   (W1 single-validation-site; W3/W4 interlock)
14-07:  5   (this plan's own resolver test file)
──────
   16  total added

1307 + 16 = 1323  -- exact match against this run's own total.
```

No discrepancy to investigate.

**The fsmonitor test's status this run.** `tests/test_aa4_git_object_provider.py::
test_injected_fsmonitor_config_cannot_execute_a_program` (V1-15's own enforcing gate) is not named
individually in `-q` output, but the summary line "1323 passed" carries **no skip count at all** --
pytest's own `-q` summary reports a nonzero skip count explicitly when one exists, and none appears
here, and the total also matches the reconciliation above exactly (which a skip-instead-of-pass would
have broken). **This run's observation: the fsmonitor test passed, not skipped.** Recorded as an
evidence update to V1-15's row in `14-DEBT-CLOSURE.md` only -- **not** a disposition change. A single
passing observation neither confirms nor refutes the flake's own non-determinism
(`14-RESEARCH.md` Open Question 2), any more than a single skip would have; V1-15 remains `accept`,
exactly as the developer ruled.

## Closing assertions (all re-run after the full-suite run)

| Assertion | Result |
|---|---|
| `git diff --quiet -- src/` | exit `0` |
| `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md pyproject.toml schemas/` | exit `0` |
| Worktree baseline | `untracked: 250 (>=245: True)`, `wave2d_modified_tracked: 7` -- same seven paths this plan started with |
| `ROADMAP.md` raw-byte profile | `CRLF 475 bareCR 2 bareLF 3` -- identical to the CLAUDE.md-stated baseline |
| `.planning/REQUIREMENTS.md` DEBT-02 | `- [ ] **DEBT-02**` (unticked) |
| `.planning/ROADMAP.md` Phase 14 top-checklist | `- [ ] **Phase 14: v1.0 Debt Triage**` (unticked) |
| `./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_governance_coverage_phase_fourteen_debt_closure.py` | `All checks passed!` |
| `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_debt_closure.py --basetemp=.pytest-temp` | `5 passed` |
| Self-count over `14-DEBT-CLOSURE.md` | `19 19` |
| Disposition-value check | `bad_dispositions: []` |
| `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md .planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md` | exit `0` (both prior records byte-unchanged) |

## Decisions Made

See frontmatter `key-decisions`. In prose: V1-12 is recorded under `requires-developer-disposition`
as the closest available value in this document's four-label vocabulary, with the mismatch (a
ruling *was* given) stated explicitly rather than silently accepted; DEBT-02 is not ticked, on the
evidence that one item is neither discharged nor accepted; and V1-01/V1-15's `accept` rows quote only
the developer's own verbatim words, with all surrounding context labelled as this record's own
framing, never attributed to the developer.

## Deviations from Plan

**None under Rules 1-4.** No bug fix, missing-functionality addition, blocking-issue fix, or
architectural change was made. `git diff --quiet -- src/` exits `0` for the whole plan; this plan adds
one Markdown record and one test file of pure assertions.

**Plan-vocabulary gap, disclosed rather than smoothed over (not a Rule 1-4 deviation):** this plan's
own Task 1 instructions assumed exactly two outcomes for V1-01/V1-12/V1-15 ("`accept` if a developer
ruling says so, verbatim; `requires-developer-disposition` otherwise"). That binary does not describe
V1-12, where a ruling was given but directs unimplemented, unplanned work. `14-DEBT-CLOSURE.md` § 5
(corrections) and this SUMMARY's own § "V1-12" both record the gap explicitly, per this phase's
founding CLAUDE.md rule that a mitigation (or, here, a disposition) must name what genuinely holds it,
not assert a shape that reads clean but does not fit.

## Issues Encountered

None beyond the disclosed vocabulary gap above.

## User Setup Required

None -- no external service configuration required.

## Known Stubs

None.

## Threat Flags

None -- this plan adds a written record and a test file that reads only `.planning/` Markdown and
`tests/*.py`, both already committed, and constructs its synthetic controls in memory. No new
network, credential, or live-evidence surface.

## Next Phase Readiness

- **Phase 14's engineering work is complete**: all seven `still-true-and-actionable` items with a
  clean discharge path (V1-02, V1-03, V1-04, V1-05, V1-08, V1-11, V1-16) are discharged by name, and
  the two items the developer accepted (V1-01, V1-15) carry their verbatim rulings.
- **One item remains genuinely open: V1-12.** A follow-up plan is needed to add a test pinning
  `validate_evidence_record`'s own correctness (per `14-JUDGEMENT-CALLS.md` § V1-12 option (a)). This
  plan does not create that follow-up plan.
- **DEBT-02 is not complete.** `/gsd:verify-work` (or whichever process next reads Phase 14's status)
  should read `14-DEBT-CLOSURE.md` § 3 directly for the reasoned evidence, rather than inferring
  completion from this plan having run.
- The phase's full-suite budget is spent (one run, this plan, Task 3). No further full-suite run
  should be taken against this same commit without new cause.

## Self-Check

- FOUND: `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md`
- FOUND: `tests/test_governance_coverage_phase_fourteen_debt_closure.py`
- FOUND: `d991f039f5` in `git log --oneline --all`
- FOUND: `04b7b77e15` in `git log --oneline --all`
- FOUND: `24b0e70ca2` in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_debt_closure.py --basetemp=.pytest-temp` -> `5 passed`
- `./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_governance_coverage_phase_fourteen_debt_closure.py` -> `All checks passed!`
- `git diff --quiet -- src/` -> exit `0`
- Worktree baseline unchanged: `untracked: 250 (>=245: True)`, `wave2d_modified_tracked: 7`
- ROADMAP.md byte profile unchanged: `CRLF 475 bareCR 2 bareLF 3`

## Self-Check: PASSED

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-08*
