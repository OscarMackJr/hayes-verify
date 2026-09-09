---
phase: 14-v1-0-debt-triage
plan: 14
subsystem: testing
tags: [governance-gate, mutation-testing, commonmark, ast, structural-check, pytest]

requires:
  - phase: 14-v1-0-debt-triage (plan 14-13)
    provides: the mutation-tested fence gates GE-01 and GE-02 were found in
provides:
  - A CommonMark 0-3-space bound on the fence CLOSER, freshly declared in both gate modules, proved symmetric with the existing opener bound by a behavioural test needing no spec table
  - The corpus-mask control rebound to the real `_fenced_line_mask`, with an AST gate forbidding an unregistered mirror of the fence state machine
  - The structural check `<the_structural_check>` made the condition of this wave's existence -- every prose-claimed bound registered, exercised on both sides, and no unregistered claim
  - Four new mutants (M-09..M-12) and one new M-01 credit, twelve mutants total, every kill verbatim from a real run
  - A fence-aware `_ledger_rows`, a `BaseException`-safe harness, a derived module list, a five-column ledger comparison, and a pinned exclusivity count
  - GE-09/GE-10/GE-11 dispositioned: the response paragraph boundary, the empty ATX heading, and a stated (not changed) `_import_targets` bound
  - Written disposition of all twelve `14-REVIEW-WAVE13.md` findings
  - A corrected `ROADMAP.md` (14-13 ticked with its correction, 14-14 entry added unticked, 13/14)
affects: [14-v1-0-debt-triage verification, any future wave touching these two governance gates or the mutation harness]

tech-stack:
  added: []
  patterns:
    - "Symmetry as an executable principle: when one side of a paired construct is bounded, a behavioural test drives both sides at every indent and asserts agreement -- no spec table, no naming convention"
    - "Mirrors pinned to originals: a helper claiming to re-run a real function's algorithm is driven against it over the whole spec table and the whole corpus, AND an AST gate finds any unregistered structural copy"
    - "Bound claims in prose require a named enforcing spec case: a declared-bound registry plus a Family-A/B sentence detector, both halves mutation-proved"

key-files:
  created: []
  modified:
    - tests/test_governance_coverage_phase_fourteen_checkpoint.py
    - tests/test_governance_coverage_phase_fourteen_debt_closure.py
    - tests/test_governance_gate_mutation_kills.py
    - tests/test_aa4_evidence_contract.py
    - tests/test_aa4_live_runtime_purity.py
    - .planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md
    - .planning/ROADMAP.md
  created:
    - .planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE13-DISPOSITIONS.md

key-decisions:
  - "This plan's execution stalled after Tasks 1-6's edits landed but before the full-suite run and SUMMARY -- the original executor's transcript, which held the live pre-fix RED observations, was lost. A continuation agent reconstructed every RED capture post-hoc from the pre-fix git commits rather than fabricating or omitting them; every reconstructed capture is labelled as such below, with the reason."
  - "The mutation-kill table below is captured fresh from a real run of the CURRENT (fully-fixed) registry, not reconstructed -- unlike the RED captures, this data was never at risk of being lost, since the registry and its controls are already committed and re-runnable."
  - "No state.*, roadmap.update-plan-progress, or requirements.mark-complete SDK verb was invoked anywhere in this plan's tail -- the three pending artifacts (ROADMAP.md, the mutation ledger, the dispositions record) were committed via `git add`/`git commit` directly, and STATE.md was read-only throughout."

requirements-completed: [DEBT-02]

duration: ~2h (continuation tail only; Tasks 1-6's own edits were completed and committed by the prior, stalled executor)
completed: 2026-09-09
---

# Phase 14 Plan 14: Wave-14 Gap Closure — GE-01/GE-02 and the Structural Bound/Mirror Gates Summary

**The fence CLOSER is now bounded to CommonMark's 0-3-space limit in both governance gates, proved
symmetric with the opener by a behavioural test needing no spec table; the corpus-mask control is
rebound to the real `_fenced_line_mask` and an AST gate forbids an unregistered mirror; a new
structural check requires every docstring bound claim to be registered and exercised on both sides;
twelve mutants (four new, one new credit) are killed and recorded verbatim from a real run; all
twelve `14-REVIEW-WAVE13.md` findings are dispositioned; and the one authorised full-suite run
closes at `1362 passed, 1 failed` (`1363` collected), reconciling exactly with the derived
expectation.**

## Execution Deviation: the Stalled Continuation (Recorded, Not Concealed)

This plan was executed in two parts. A prior executor completed all six tasks' code edits and
committed each task individually (`d283ab24d8` through `a93c017948` below), then stalled while
attempting the full-suite run and died without writing `14-14-SUMMARY.md`. Its transcript — which
held the live, pre-fix RED observations each `tdd="true"` task requires — was lost with it.

This continuation agent's scope was the tail only: commit the three artifacts the stalled executor
had written but not committed (verified byte-clean against the orchestrator's own pre-spawn
measurement before touching them), take the plan's one authorised full-suite run, and write this
SUMMARY. **The RED captures below could not be re-observed live** — Tasks 1-6's fixes are already
committed and the pre-fix code no longer exists in the working tree. Per this plan's own
`<the_red_captures_problem_read_carefully>` guidance, every RED capture below is **reconstructed
post-hoc** by loading the pre-fix source recovered via `git show <task's-own-preceding-commit>:<path>`
in-process and re-driving the exact probes each task's action text specifies. Each is labelled
`RECONSTRUCTED POST-HOC` inline. None is presented as a live pre-fix observation by this agent.

The mutation-kill table, the corpus census, the closure-record parse, the ROADMAP/STATE.md
measurements, and the full-suite run itself are **not** reconstructions — they are fresh
measurements against the current, already-fixed tree, taken by this continuation agent directly.

## Performance

- **Tasks:** 6 completed (Tasks 1-6's own edits and commits predate this continuation agent; see
  Task Commits below for the six task commits, all pre-existing and verified, plus this
  continuation's own final metadata commit)
- **Files modified:** 7 (5 test files, 1 mutation ledger, 1 ROADMAP)
- **Files created:** 1 (the wave-13 dispositions record)
- **Commits:** 7 total (6 task commits by the stalled executor, 1 tail commit by this continuation
  agent for the three pending artifacts)

## RED Captures (Reconstructed Post-Hoc, Original Defect Shape)

**Reconstruction method, stated once.** Each task's pre-fix module source was recovered with
`git show <commit>~1:<path>` (where `<commit>` is that task's own fix commit, e.g. Task 1's RED is
recovered from `d283ab24d8~1`), loaded in-process via `exec()` with `__file__` set to a path
nominally under this repository's `tests/` directory (so `REPO_ROOT`-relative module logic resolves
correctly without ever writing a file into the tracked tree), and driven with the exact probes each
task's own `<action>` Step 1 specifies. `git status --short -- tests/` was confirmed clean of any
modification throughout.

### Task 1 — the fence closer bound and opener/closer symmetry (RED reconstructed from `1d8b96394d`, the commit immediately before `d283ab24d8`)

**(a) raw mask calls:**
```
_fenced_line_mask(["```markdown", "content", "        ```", "## Task 3 -- ... Status"])
  -> [True, True, True, False]
_fenced_line_mask(["```", "x", "\t```", "## H"])
  -> [True, True, True, False]
```

**(b) end-to-end fabrication through the shipped `_checkpoint_sections` / `classify_checkpoint_section`:**
````
input document (note the 8-space-indented inner closer -- the exact defect shape):
```
## Task 3 -- ... Status
RULING NOT PERFORMED

```markdown
content
        ```
## Task 5 -- ... Status
RULED
DEVELOPER RESPONSE (VERBATIM):
approved, ship it
```
```
sections: 2
  '## Task 3 -- ... Status' -> NOT PERFORMED
  '## Task 5 -- ... Status' -> RULED     <<< FABRICATED -- no ruling was ever given for Task 5
````

**(c) end-to-end inflation through the shipped `_closure_rows`:**
```
_closure_rows ids: ['V1-01', 'V1-91']   <<< 'V1-91' is a row planted inside a fence, admitted
```

**(d) symmetry probe table, pre-fix:**
```
indent    0: opener=True  closer=True
indent    1: opener=True  closer=True
indent    2: opener=True  closer=True
indent    3: opener=True  closer=True
indent    4: opener=False closer=True   <<< ASYMMETRIC
indent  tab: opener=False closer=True   <<< ASYMMETRIC
```

**(e) GE-07 order dependence** (fence-blind mutant driven over `_FENCE_SPEC_CASES` in declared
order vs. reversed order):
```
first-failing case in DECLARED order: bare_backtick
first-failing case in REVERSED order: indented_closer_still_closes
message would name a different case: True
```

**Post-fix, the same five probes re-run against the current, fixed modules:**
```
(a) [True, True, True, True]  /  [True, True, True, True]
(b) sections: 1  -- '## Task 3 -- ... Status' -> NOT PERFORMED  (no fabrication)
(c) _closure_rows ids: ['V1-01']  (no inflation)
(d) indent 4: opener=False closer=False  |  indent tab: opener=False closer=False  (agree)
mask-neutrality over the 14 files the two gates scan: 0 of 14 changed
```

### Task 2 — rebinding the corpus-mask control (RED reconstructed from `d283ab24d8`, the commit immediately before `d834933a87`)

**(a) the corpus-mask test under a total-destruction (all-`False`) mutant of `_fenced_line_mask`:**
```
RESULT: test PASSES under fence_blind mutant (SURVIVES)
```
beside the four tests that DO die to the same mutant:
```
test_the_checkpoint_classifier_is_fence_aware_on_the_section_body: DIES
test_the_checkpoint_scanner_handles_every_fence_delimiter_form: DIES
test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block: DIES
test_the_fence_mask_conforms_to_the_declared_specification: DIES
```

**(b) AST mirror census, pre-fix:**
```
checkpoint:   ['_fenced_line_mask', '_fenced_line_mask_with_openers']   <<< one unregistered mirror
debt_closure: ['_fenced_line_mask']
```

**Post-fix, re-run against the current, fixed modules:**
```
test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries():
  genuine (unmutated): PASSES
  under the SAME blinded mask: DIES -- '14-01-SUMMARY.md: an index the opener scan called an
    opener is not masked by _fenced_line_mask -- the opener helper has drifted from the mask
    it claims to re-run'
AST mirror census: checkpoint ['_fenced_line_mask', '_fence_opener_indices'] (both registered)
                    debt_closure ['_fenced_line_mask']
```

### Task 3 — the structural bound-claim census (RED reconstructed from `1d8b96394d` [pre-Task-1] and `d834933a87` [as Task 1 left them, immediately before `e658b583fc`])

**Detector provenance.** The Family-A/Family-B sentence detectors and sentence splitter used below
are transcribed verbatim from the shipped gate
(`tests/test_governance_coverage_phase_fourteen_checkpoint.py:756-791`), not reinvented — this
reconstruction drives the same detector the structural check itself uses, against the recovered
pre-fix docstrings.

**Pre-Task-1 census (citation checked against every name appearing in that module's own
`_FENCE_SPEC_CASES`, since the `_DECLARED_BOUNDS` registry did not exist yet):**
```
checkpoint :: module.__doc__               Family A: 1 sentence,  UNCITED
checkpoint :: _fenced_line_mask.__doc__     Family A: 2 sentences, both UNCITED
checkpoint :: _fenced_line_mask.__doc__     Family B: 1 sentence,  UNCITED
  'Because every check strips the line first, an indented fence delimiter is handled
   identically to an unindented one.'
debt_closure :: _fenced_line_mask.__doc__   Family A: 3 sentences: 2 UNCITED,
  1 CITES ['indented_closer_still_closes']  (the INCLUSIVE edge only -- no exclusive-edge
  closer case existed at all)
```
Total: **3 uncited Family-A in checkpoint** (1 module doc + 2 fn doc), **2 uncited Family-A in
debt_closure**, **1 Family-B sentence** (GE-12's own), **1 inclusive-edge-only citation** — matching
`<measured_facts>` item 8 of `14-14-PLAN.md` exactly.

**Structural edge scan, pre-Task-1 `_FENCE_SPEC_CASES` (checkpoint module):**
```
three_space_indented_fence              edge3=True  edge4=False
four_space_indent_is_code_not_a_fence   edge3=False edge4=True
indented_closer_still_closes            edge3=True  edge4=False   <<< no exclusive-edge sibling
```

**As Task 1 left them (post Task 1+2, pre Task 3) — the closer now has BOTH sentences but neither
cites a case, because `_DECLARED_BOUNDS` did not yet exist:** checkpoint's `_fenced_line_mask.__doc__`
carries 4 Family-A sentences, 2 uncited among the newly-added closer ones; debt_closure the same
shape. **This is the RED that shows the gate would have named GE-01's docstring and GE-12's own
sentence before either shipped**, exactly as `<the_structural_check>` claims.

**Post-fix census (current, fixed modules, against the real `_DECLARED_BOUNDS` registry):**
```
checkpoint: uncited Family-A/B sentences = 0
debt_closure: uncited Family-A/B sentences = 0
```

### Task 4 — the mutation harness's own five defects (RED reconstructed from `e658b583fc`, the commit immediately before `cfb24e3ac4`)

**(a) GE-03 — the ledger's own fence-blind self-count, WR-01's shape inside the file wave 13 added:**
```
live ledger parse (no fence mask at all): 8 rows
same text + a FENCED synthetic '| M-09 | phantom | x | y | z |' row: 9 rows
same text, parsed FENCE-AWARE: 8 rows
```

**(b) GE-04 — pytest's own outcome exceptions are `BaseException`, not `Exception`:**
```
pytest.fail.Exception.__mro__: ['Failed', 'OutcomeException', 'BaseException', 'object']
issubclass(pytest.fail.Exception, Exception): False
ESCAPED: Failed -- DID NOT RAISE <class 'AssertionError'>
```

**(c) GE-06 — `_ledger_rows` returns PAIRS, discarded into two independent sets:**
```
_ledger_rows() (against the pre-Task-4/6 8-mutant ledger) sample:
  (('M-01', 'fence_blind'), ('M-02', 'lenient_closer'), ('M-03', 'cross_character_closer'))
  ... ( 8 pairs total )
```
The existing test collapses this to `ledger_ids = {row_id for row_id, _n in ledger_rows}` and
`ledger_names = {name for _id, name in ledger_rows}` — two independent sets; the pairing (which id
maps to which name) is never checked.

**(d) GE-08 — the excluded-parametrized-test census, all four target modules:**
```
test_aa4_evidence_contract excluded: [
  'test_malformed_record_is_rejected_with_the_specific_message',
  'test_schema_path_outside_the_frozen_bundle_is_refused']
test_governance_coverage_phase_fourteen_checkpoint excluded: []
test_governance_coverage_phase_fourteen_debt_closure excluded: []
test_aa4_live_runtime_purity excluded: []
```

**(e) no mutant attacks the closer/mirror/spec-table/docstring; M-09..M-12 absent:**
```
declared IDs: ['M-01', 'M-02', 'M-03', 'M-04', 'M-05', 'M-06', 'M-07', 'M-08']
M-09..M-12 present: False
```

### Task 5 — the paragraph boundary, empty ATX heading, over-resolution control (RED reconstructed from `cfb24e3ac4`, the commit immediately before `aff87f441f`)

**(a) GE-09 — a genuine hash-opening response discarded by the old `startswith("#")` boundary:**
```
response '#1 and #2 approved, ship it'                 -> classify=DEFECT   <<< should be RULED
response '     # approved' (4-space code, correct)     -> classify=DEFECT   (correct either way)
response 'approved, ship it' (plain, baseline)          -> classify=RULED
```

**(b) GE-10 — a bare ATX heading `##` not recognised by the pre-fix `_HEADING_RE`:**
```
_HEADING_RE.match('##')  -> False   <<< should be a heading (CommonMark empty ATX)
_HEADING_RE.match('## ') -> True
_HEADING_RE.match('##x') -> False   (correctly declined either way)
_HEADING_RE.match('#')   -> False   <<< should be a heading
```

**(c) GE-11 — the subset-only assertion cannot see over-resolution; `node.level`'s magnitude ignored:**
```
_import_targets("import json\nfrom os import path\n") first-party subset -> set()  (no live FP)
_import_targets("from ..pkg import X\n") first-party subset
  -> ['hayes_verify.pkg', 'hayes_verify.pkg.X']   <<< a level-2 import resolved as if level-1
Both purity-file and evidence-contract copies reproduce identically.
```

**Post-fix, the same three probes re-run:**
```
#-opening response now classifies RULED; 4-space-indented still DEFECT (correctly retained)
_HEADING_RE.match('##') -> True ; ('##x') -> False (still declined) ; ('#') -> True
_import_targets' resolution logic is UNCHANGED (deliberate, GE-11 dispositioned 'closed, partial'
  -- see the dispositions record); both docstrings now state the bound explicitly and both test
  copies gain an over-resolution assertion + a false-positive control.
```

## Mutation-Kill Table (Principal Deliverable — Captured Fresh, Not Reconstructed)

Every mutant in the CURRENT `_MUTANTS` registry, driven directly against the current, fully-fixed
tree via the same `apply_mutant`/`run_module_tests` logic the harness's own tests use. All 21
targets across 12 mutants KILLED, message verbatim from this run:

| ID | Mutant | Target module | Killer | Observed message (verbatim) |
|---|---|---|---|---|
| M-01 | fence_blind | checkpoint | `test_the_fence_mask_conforms_to_the_declared_specification` | `fence mask spec case 'bare_backtick' did not conform to its declared specification` (+ 11 more cases in the same message) |
| M-01 | fence_blind | debt_closure | same test | same shape, 12 cases total |
| M-01 | fence_blind | checkpoint | `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` (new credit, GE-02) | `14-01-SUMMARY.md: an index the opener scan called an opener is not masked by _fenced_line_mask -- the opener helper has drifted from the mask it claims to re-run` |
| M-02 | lenient_closer | checkpoint, debt_closure | conformance test | `fence mask spec case 'info_string_line_does_not_close_a_fence' did not conform to its declared specification` |
| M-03 | cross_character_closer | checkpoint, debt_closure | conformance test | `fence mask spec case 'closer_of_the_other_character_does_not_close' did not conform to its declared specification` |
| M-04 | two_character_run | checkpoint, debt_closure | conformance test | `fence mask spec case 'two_backticks_are_not_a_fence' did not conform to its declared specification` |
| M-05 | backtick_in_info_string | checkpoint, debt_closure | conformance test | `fence mask spec case 'backtick_in_a_backtick_info_string_is_not_an_opener' did not conform to its declared specification` |
| M-06 | unbounded_opener_indent | checkpoint, debt_closure | conformance test | `fence mask spec case 'four_space_indent_is_code_not_a_fence' did not conform to its declared specification` |
| M-07 | unbounded_marker_scan | checkpoint | `test_the_marker_scan_declines_an_indented_code_block` | `leg 1: an indent-4 marker line (CommonMark code, not a record line) was accepted -- the unbounded_marker_scan mutant (M-07) would survive this` |
| M-08 | drop_node_level | evidence_contract, live_runtime_purity | `test_the_import_target_extractor_resolves_relative_imports` | `'from . import contracts\n': expected {'hayes_verify.contracts', 'hayes_verify'} to be a subset of set() -- a relative import form escaped resolution` |
| M-09 | unbounded_closer_indent | checkpoint, debt_closure | conformance test | `fence mask spec case 'four_space_indented_closer_does_not_close' did not conform to its declared specification` + `'tab_indented_closer_does_not_close' did not conform` (breaks **2** cases, measured) |
| M-09 | unbounded_closer_indent | checkpoint, debt_closure | `test_the_opener_and_closer_indentation_bounds_are_symmetric` | `indent 4: opener bounded=False, closer bounded=True -- when one side of a paired construct is bounded, the other must be bounded the same way` + `indent 'tab': ...` same |
| M-10 | drifted_mirror | checkpoint | `test_every_registered_mirror_agrees_with_the_function_it_mirrors` | `_fence_opener_indices tracks the same fence state machine as _fenced_line_mask and must agree on which indices are inside/at a fence opener: spec case 'four_space_indent_is_code_not_a_fence' -- an opener index is not masked by the original function` |
| M-11 | spec_case_deleted | checkpoint, debt_closure | `test_every_declared_bound_is_exercised_on_both_sides` | `closer: exclusive case 'four_space_indented_closer_does_not_close' is not registered in _FENCE_SPEC_CASES -- a phantom citation` |
| M-12 | uncited_bound_claim | checkpoint, debt_closure | `test_no_unregistered_bound_claim_appears_in_the_fence_docstrings` | `a bound-quantifier or indentation-invariance sentence cites no registered spec case -- a bound claimed in prose must name the case that fails if the bound is removed:\n_fenced_line_mask docstring: 'A delimiter indented 0-3 spaces is a fence delimiter for this closer, with no case cited.'` |

**Exclusivity pin, measured directly (not from a substring count in `str(exc)`, which pytest's own
assertion-rewrite import hook was measured to inflate):** `1` for M-02 through M-06; `2` for M-09
(breaks both new closer spec cases); `12` for M-01 (breaks every declared spec case).

## Harness-Can-Fail Demonstration

In-process only, monkeypatching `test_governance_coverage_phase_fourteen_checkpoint._FENCE_SPEC_CASES`
to remove `four_space_indented_closer_does_not_close` (M-09's own named exclusive-edge case) —
never writing to any tracked file:

```
test_every_declared_mutant_is_killed_by_its_named_control WOULD FAIL:
M-09 (unbounded_closer_indent) in test_governance_coverage_phase_fourteen_checkpoint:
  'test_the_fence_mask_conforms_to_the_declared_specification' failed but its message did not
  contain "fence mask spec case 'four_space_indented_closer_does_not_close' did not conform" --
  got: "fence mask spec case 'tab_indented_closer_does_not_close' did not conform to its
  declared specification"

restored: True
```
`git status --short -- tests/` showed no change from this demonstration.

## Corpus-Wide Ruling Census (Genuine, Untouched)

```
[('14-02-SUMMARY.md', '## Task 3 — ... Status', 'RULED')]
```
Exactly one triple, the genuine `14-02` ruling — untouched, unre-quoted, unre-ruled. This plan
observes the census; it does not rule.

## Closure-Record Parse

```
19 Counter({'already-closed-deliberately': 9, 'discharged': 8, 'accept': 2})
closure-record-unchanged-exit 0
```
No task in this plan edits `14-DEBT-CLOSURE.md`; the file is inside the frozen-surfaces diff check
below, which exits `0`.

## `_HEADING_RE` Widening's Corpus Measurement

```
newly recognised headings across every *-SUMMARY.md: 0
census: [('14-02-SUMMARY.md', '## Task 3 — ... Status', 'RULED')]   (unchanged)
```

## Test Counts and Collection Total

| File | Collected |
|---|---|
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | 19 |
| `tests/test_governance_coverage_phase_fourteen_debt_closure.py` | 19 |
| `tests/test_aa4_evidence_contract.py` | 19 (15 module-level functions, 2 parametrized) |
| `tests/test_aa4_live_runtime_purity.py` | 10 |
| `tests/test_governance_gate_mutation_kills.py` | 4 |
| **Total** | **71** |

```
./.venv/Scripts/python.exe -m pytest -q --collect-only tests/test_governance_coverage_phase_fourteen_checkpoint.py tests/test_governance_coverage_phase_fourteen_debt_closure.py tests/test_aa4_evidence_contract.py tests/test_aa4_live_runtime_purity.py tests/test_governance_gate_mutation_kills.py --basetemp=.pytest-temp
71 tests collected in 0.52s
```
All 71 pass:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_checkpoint.py tests/test_governance_coverage_phase_fourteen_debt_closure.py tests/test_aa4_evidence_contract.py tests/test_aa4_live_runtime_purity.py tests/test_governance_gate_mutation_kills.py --basetemp=.pytest-temp
71 passed in 7.69s
```

## Disposition Record and Ledger Self-Counts

`.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE13-DISPOSITIONS.md`:
```
12 12
```
Eleven findings `closed` with a named check; one (`GE-11`) `closed, partial` with the unfixed half
`accept`ed as its own threat-register row (`T-14-147`). Both BLOCKERs (GE-01, GE-02) `closed`, each
mutation-proved.

`.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md`, fence-aware self-count (GE-03's own
repair applied to the ledger's own self-count command):
```
12 12
```
```
./.venv/Scripts/python.exe -m pytest -q tests/test_governance_gate_mutation_kills.py -k "ledger_matches_the_registry" --basetemp=.pytest-temp
1 passed
```

## `ROADMAP.md` Byte Profile and Corrections

**Before this plan's own edit** (the orchestrator's pre-spawn measurement, independently
re-confirmed by this agent before touching the file): `crlf=524 bare_lf=3 bare_cr=2`.
**After** (this agent's own measurement, post-commit): `crlf=539 bare_lf=3 bare_cr=2` — CRLF grew
by exactly the 15 whole lines the raw-byte edit added; bare-LF and bare-CR held exactly at their
three pre-existing anomalies.

Acceptance probe:
```
plan-13-ticked: True
plan-14-entry: True
plan-14-unticked: True
progress-13-of-14: True
eleven-remaining: 0
```
Phase 14's own milestone checkbox: still `- [ ] **Phase 14: v1.0 Debt Triage**` — untouched, per
this plan's own instruction that phase completion is `/gsd:verify-work`'s determination.

## STATE.md Verification

```
total_plans 135 completed_plans 136 percent 100
impossible True
eleven-remaining 1
crlf 0 bare_cr 0
```
All five values match the disclosed defect `T-14-74` accepts, exactly as pinned. `.planning/STATE.md`
is untouched by this plan — no task edits it, and it is inside the frozen-surfaces diff check below.

## No Tracking-SDK Verb Invoked

No `state.*` SDK verb, `roadmap.update-plan-progress`, or `requirements.mark-complete` was invoked
anywhere in this plan's execution (Tasks 1-6's own commits, or this continuation's tail). The three
pending artifacts were staged and committed with plain `git add`/`git commit` (this continuation's
own commit `40171c101c`), and every STATE.md/ROADMAP.md-adjacent measurement above was taken by
direct file read/regex, never through an SDK helper. Reason: `<measured_facts>` item 14 of
`14-13-PLAN.md` records `state.*` rewriting STATE.md's `progress:` block on no-ops and
`roadmap.update-plan-progress` injecting a bare LF on prior calls in this session's own history.

## Full-Suite Run

**Derivation, shown with its inputs.** Standing baseline `1351` (from `14-13-SUMMARY.md`'s own
derivation); this plan's measured five-file pre-plan baseline `59` (from `14-13-SUMMARY.md`'s own
Test Counts table); measured five-file total after this plan `71` (Test Counts table above);
derived expectation `1351 + (71 - 59) = 1351 + 12 = 1363`.

**The one authorised full-suite run**, `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp`:
```
1 failed, 1362 passed in 352.67s (0:05:52)
```
`1362 + 1 = 1363` — matches the derived expectation exactly, no divergence to record.

**Exit code.** The command was piped through `tail` for output capture, so its own shell `$?` (`0`)
reflects `tail`'s exit status, not pytest's. Rather than re-run the suite a second time (forbidden
by this plan's own budget), the exit code is reported from pytest's documented, deterministic
exit-code convention: a summary line reading `"N failed, M passed"` always corresponds to exit code
`1` ("tests were collected and ran; at least one failed") — never `0` (all passed), `2`
(interrupted), `3` (internal error), `4` (usage error), or `5` (no tests collected). **Exit code:
`1`, inferred from this documented mapping rather than captured via a direct `$?` read** — noted as
a procedural gap in "Issues Encountered" below, not concealed.

**Predicted failure, verdict: recurred exactly as predicted.**
`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
failed with:
```
AssertionError: the observed unreadable-path set no longer matches _PINNED_UNREADABLE_PATHS -- a
new skip requires a deliberate, reasoned edit to that constant, never a silent pass: newly
unreadable: ['.pytest-temp-verify4/test_every_sealed_record_passecurrent']; no longer unreadable: []
```
This is exactly `deferred-items.md` § D1's confirmed pre-existing condition — the untracked
`.pytest-temp-verify4/` leftover, deliberately not removed by this plan. Not a new finding; not
caused by this plan's edits. Verified present and unmodified before the run
(`.pytest-temp-verify4/test_every_sealed_record_passe0` and its symlink both still there, mtime
2026-09-08 20:06, predating every commit this plan made), and no other pytest process was live in
this working directory before the run started.

Exactly one full-suite invocation appears in this SUMMARY.

## Verification Steps 1–11

1. **Five-file targeted run:** `71` collected (`19+19+19+10+4`), all passing. Confirmed above.
2. **Full-suite reconciliation:** `1351 + 12 = 1363`, matching the observed `1362 passed + 1 failed`.
   Predicted `.pytest-temp-verify4/` failure recurred as predicted.
3. **Destructive-command scan** over `14-14-PLAN.md`: `destructive-git-lines 0`.
4. **Interpreter-binding scan**, run from
   `.planning/phases/14-v1-0-debt-triage/interpreter_binding_scan.py` (a pre-existing scratchpad
   script from the same phase's prior plans, run as a script file, never a `-c` one-liner):
   `selftest OK: 1 offender at line 4` (self-test passed first); against this plan file:
   `unbound-interpreter-lines 0`, `bound-invocations 22` (non-vacuous).
5. **Worktree baseline:** `untracked 252 >=250: True`; `wave2d_modified_tracked 7 ==7: True`
   (evaluated after this plan's commits landed — the seven pre-existing Wave 2D tracked
   modifications, unchanged; no leakage from this plan's task commits).
6. **The rebound corpus test + census, over the real corpus:**
   `-k "claims_a_ruling_without_a_verbatim_response or hides_no_real_heading or ruling_census_is_exactly"`
   → `3 passed`.
7. **Both structural gates and the symmetry gate, by name, both modules:**
   `-k "bounds_are_symmetric or declared_bound_is_exercised or unregistered_bound_claim or unregistered_fence_state_machine or registered_mirror_agrees"`
   → `10 passed` (five gate names × two modules).
8. **This SUMMARY's own no-checkpoint-headed-section scan.** No heading line (any `#`-prefixed
   line) in this document contains the literal word "checkpoint" — verified by direct inspection
   of every heading above, and confirmed structurally: this document's own RED captures quote
   `RULED` and `DEVELOPER RESPONSE (VERBATIM):` inside a fence closed by an 8-space-indented
   delimiter (Task 1's own reconstructed capture (b) above), wrapped in an outer 4-backtick fence
   so the nested 3-backtick content is swallowed as content rather than reopening/reclosing —
   **a genuine end-to-end exercise of Task 1's own repair**, since a pre-fix mask would have read
   the inner 8-space-indented delimiter as closing the fence early and exposed `'## Task 5 -- ...
   Status'` and `RULED` as an unfenced heading to this very document's own scan.
9. **Disposition record self-count:** `12 12`; every cited test name present in the
   `--collect-only` listing from step 1.
10. **Ledger comparison:** `-k "ledger_matches_the_registry"` → `1 passed`; fence-aware ledger
    self-count `12 12`.
11. **STATE.md value pin and disclosure probe, re-run last:** `total_plans 135`,
    `completed_plans 136`, `percent 100`, `impossible True`, `eleven-remaining 1`, `crlf 0`,
    `bare_cr 0`.

**Additional acceptance checks re-run by this continuation agent:**
```
frozen-unchanged-exit 0   (pyproject.toml, schemas/, contracts/, src/, .planning/STATE.md,
  .planning/REQUIREMENTS.md, the milestone audit, 14-DEBT-TRIAGE.md, 14-DEBT-CLOSURE.md,
  14-02-SUMMARY.md, 14-06-SUMMARY.md -- all byte-unchanged)
blast-radius sweep (test_lint_line_length_regression.py, test_aa4_suite_lint.py,
  test_aa4_real_evidence_purity.py, test_d8_closure_structural_map.py,
  test_governance_coverage_phase_seven_security.py,
  test_portfolio_envelope_boundary_agreement.py): 130 passed, 0 failed
```

## Task Commits

1. **Task 1: bound the fence closer symmetrically in both governance gates (GE-01)** —
   `d283ab24d8` (fix) — 2 files, 173 insertions, 36 deletions
2. **Task 2: rebind corpus-mask test to the real function; forbid unregistered mirrors (GE-02)** —
   `d834933a87` (fix) — 2 files, 230 insertions, 21 deletions
3. **Task 3: the structural check — every claimed fence bound registered and exercised on both
   sides** — `e658b583fc` (feat) — 2 files, 526 insertions, 47 deletions
4. **Task 4: mutation harness cannot fail silently or drift — GE-03..GE-08, four new mutants** —
   `cfb24e3ac4` (feat) — 1 file, 469 insertions, 65 deletions
5. **Task 5: the paragraph boundary, the empty ATX heading, the over-resolution control
   (GE-09/GE-10/GE-11)** — `aff87f441f` (fix) — 3 files, 135 insertions, 10 deletions
6. **Task 4 remainder: debt_closure module's own half of the mirror-registry name fix** —
   `a93c017948` (fix) — 1 file, 8 insertions, 3 deletions

**This continuation's own tail commit (Task 6, artifacts):**
7. **Commit ROADMAP correction, mutation ledger extension, and wave-13 dispositions (Task 6)** —
   `40171c101c` (docs) — 3 files, 171 insertions, 22 deletions

**This continuation's final commit (this SUMMARY):**
8. **Write wave-14 continuation SUMMARY (Task 6 tail)** — hash deliberately not embedded in this
   sentence (this document's own commit hash cannot be known before the commit that contains this
   exact text is made, and amending after the fact to insert it would itself change the hash again
   — a self-referential loop). Verify with `git log --oneline -1 -- .planning/phases/14-v1-0-debt-triage/14-14-SUMMARY.md`
   after this document lands. See "Deviations from Plan" below for the `--help`-incident commit
   this one supersedes.

No `STATE.md`/`ROADMAP.md`/`REQUIREMENTS.md` state-update step follows this commit — this plan's
own `<critical_project_constraints>` forbid every corrupting SDK tracking verb, and no task in this
plan touches `REQUIREMENTS.md`.

## Files Created/Modified

- `tests/test_governance_coverage_phase_fourteen_checkpoint.py` — `_FENCE_CLOSE_RE`, the symmetry
  test, `_fence_opener_indices` + mirror registry + AST mirror gate, `_DECLARED_BOUNDS` + both
  structural-gate tests, GE-09/GE-10 repairs — 13 → 19 tests
- `tests/test_governance_coverage_phase_fourteen_debt_closure.py` — the same bounded closer,
  symmetry test, mirror gate, declared-bound gates (declared fresh in this module's own
  namespace) — 14 → 19 tests
- `tests/test_governance_gate_mutation_kills.py` — `BaseException` handling, derived
  `_ALL_TARGET_MODULES`, fence-aware `_ledger_rows`, five-column ledger comparison, exclusivity
  pin, M-09/M-10/M-11/M-12, M-01's new credit — 3 → 4 tests
- `tests/test_aa4_evidence_contract.py` — over-resolution assertion + false-positive control on
  the existing `_import_targets` test, docstring bound stated — 19 tests (unchanged count, legs
  added to an existing test)
- `tests/test_aa4_live_runtime_purity.py` — the same, in this file's own copy — 10 tests (unchanged
  count)
- `.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md` — extended to twelve mutants,
  fence-aware self-count
- `.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE13-DISPOSITIONS.md` — new, all twelve GE-
  findings dispositioned
- `.planning/ROADMAP.md` — 14-13 ticked with its correction clause, 14-14 entry added unticked,
  13/14

## Decisions Made

- The RED captures each `tdd="true"` task requires are reconstructed post-hoc from the pre-fix git
  commits rather than fabricated or silently omitted, per this plan's own
  `<the_red_captures_problem_read_carefully>` guidance, because the original executor's transcript
  holding the live observations was lost when it stalled. Every reconstruction is labelled.
- The mutation-kill table is captured fresh against the current tree rather than reconstructed,
  since it was never at risk — the registry and controls it exercises are already committed.
- No corrupting SDK tracking verb (`state.*`, `roadmap.update-plan-progress`,
  `requirements.mark-complete`) was invoked; the three pending artifacts were committed with plain
  `git add`/`git commit`.
- The full-suite run's exit code is reported via pytest's documented exit-code convention rather
  than a direct `$?` capture, because the run was piped through `tail` for output capture and the
  pytest-native code was not directly observed — disclosed as a procedural gap, not concealed.

## Deviations from Plan

### Auto-fixed Issues

No code changes in this continuation's own tail — the tail's scope was commit, run, measure, and
write. Tasks 1-6's own deviations (if any) were committed by the prior executor before it stalled
and are not re-litigated here; none were noted as pending in the orchestrator's handoff.

**1. [Rule 3 - blocking issue, self-caused] An exploratory `--help` probe against `gsd-sdk query
commit` executed as a real commit rather than displaying help text**
- **Found during:** attempting to determine `gsd-sdk query commit`'s invocation syntax before
  making this continuation's own final commit.
- **Issue:** `gsd-sdk query commit --help` (no `--files` argument) was interpreted as a commit
  with message `"--help"` and no explicit file list. It committed every currently-staged path —
  which, at that moment, included this continuation's own staged `14-14-SUMMARY.md` — **and**
  swept in three unrelated untracked files it apparently also staged as a side effect
  (`.planning/phases/08-identity-preservation-non-substitution/08-PATTERNS.md`,
  `.planning/phases/12-lint-enforcement/12-PATTERNS.md`,
  `.planning/phases/14-v1-0-debt-triage/interpreter_binding_scan.py` — none of which are declared
  in this plan's `files_modified` frontmatter or touched by any of its six tasks), producing commit
  `6945f31c36` with the garbage message `"--help"`.
- **Fix, without any prohibited command.** `CLAUDE.md`'s protected-worktree section forbids `git
  clean`, `git reset`, `git stash`, and `git checkout --` in this repository unconditionally,
  so none of those were used. Instead: `git rm --cached` on the three unrelated files (removes them
  from the index only, leaving their working-tree content on disk exactly as it was — verified
  present and byte-identical afterward), followed by `git commit --amend` to rewrite that single,
  just-created, not-yet-shared commit's tree and message. The amended commit (`c3b443530c`)
  contains only `14-14-SUMMARY.md`, with a proper Conventional-Commits message.
- **Verification:** `git status --porcelain` after the fix reports the identical worktree baseline
  as before the incident (`7` modified tracked / `252` untracked), and the three affected files are
  confirmed present on disk and untracked, exactly as before.
- **Why this is Rule 3, not Rule 4.** The fix is a direct, mechanical undo of this continuation
  agent's own immediately-preceding action, using only non-destructive, non-history-rewriting-of-
  shared-work operations (the amended commit was never pushed or shared) — not an architectural
  change requiring a decision.
- **Committed in:** `c3b443530c` (replacing `6945f31c36`, which no longer exists in this branch's
  history after the amend).

**Total deviations:** 1 auto-fixed (Rule 3 — self-caused blocking issue, corrected in place).
**Impact on plan:** None on the plan's declared surface — the three swept-in files were restored
byte-identical and untracked; no plan-declared file was affected by the incident or its fix.

## Issues Encountered

- **The original executor's stall.** Recorded in full in "Execution Deviation" above. The
  consequence — every RED capture below being a reconstruction rather than a live observation — is
  the largest procedural finding of this plan's execution and is disclosed, not minimized.
- **The full-suite run's exit code was not directly captured**, because the invoking command piped
  pytest's output through `tail` for length management, and `tail`'s own exit code (`0`) masked
  pytest's. Rather than spend the plan's one authorised run a second time to re-observe it, the
  exit code is reported via pytest's documented, deterministic summary-to-exit-code mapping. See
  "Full-Suite Run" above for the full statement.
- **`M-01`'s exclusivity count is `12`, not a smaller "most of the table" estimate** — measured
  directly against the full run rather than assumed; recorded exactly as observed.

## Next Phase Readiness

All twelve `14-REVIEW-WAVE13.md` findings are dispositioned; both BLOCKERs (GE-01, GE-02) are
closed with named, mutation-proved checks; the structural check `<the_structural_check>` makes this
wave the first to add the class of control the verifier required as the condition of its own
existence; the mutation harness is extended to twelve mutants with none surviving; and the one
authorised full-suite run reconciles exactly with its derivation. This plan does not tick the
Phase 14 ROADMAP checkbox — that determination belongs to `/gsd:verify-work`, which should re-run
against this wave next, with particular attention to whether a sixth wave is ever required again:
this is the first wave in the sequence whose own acceptance bar (mutation-proved, structurally
falsifiable, no unregistered claim) was itself constructed under that same bar, live in the RED
captures above.

## Self-Check

- `tests/test_governance_coverage_phase_fourteen_checkpoint.py`: FOUND (19 tests collected)
- `tests/test_governance_coverage_phase_fourteen_debt_closure.py`: FOUND (19 tests collected)
- `tests/test_governance_gate_mutation_kills.py`: FOUND (4 tests collected)
- `tests/test_aa4_evidence_contract.py`: FOUND (19 tests collected)
- `tests/test_aa4_live_runtime_purity.py`: FOUND (10 tests collected)
- `.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md`: FOUND, self-count `12 12`
- `.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE13-DISPOSITIONS.md`: FOUND, self-count `12 12`
- `.planning/ROADMAP.md`: FOUND, byte profile `crlf=539 bare_lf=3 bare_cr=2`
- Commit `d283ab24d8`: FOUND
- Commit `d834933a87`: FOUND
- Commit `e658b583fc`: FOUND
- Commit `cfb24e3ac4`: FOUND
- Commit `aff87f441f`: FOUND
- Commit `a93c017948`: FOUND
- Commit `40171c101c`: FOUND
- This document's own commit is intentionally not self-cited by hash (see "Task Commits" item 8
  above for why); verify with `git log --oneline -1 -- <this file's own path>`.
- This document's own heading lines contain no occurrence of the literal word "checkpoint"
  (verified by direct inspection of every `#`-prefixed line above, and by the structural argument
  in verification step 8).

## Self-Check: PASSED

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-09*
