# Phase 19 -- RED Observations

This file collects RED-first evidence for tests in this phase that assert a behavior before the
code that satisfies it is believed. Sections are appended in the order the underlying work
happened; earlier sections are historical record and are not edited by later ones.

## Plan 19-01 Task 2 -- the ruling-vocabulary sweep is non-vacuous (D19-12)

**Context.** `tests/test_demo0_terminal_gate_no_ruling.py::
test_the_ruling_vocabulary_sweep_fires_on_an_injected_ruling` asserts that
`hayes_verify.demo0_summary.ruling_vocabulary_hits` returns a non-empty list when a term from the
declared `RULING_VOCABULARY` is injected into the committed summary, across three container
shapes: a nested string leaf, a list element, and an object key. Before trusting that assertion
inside pytest, the sweep was run directly and uncaught against the real committed
`generated/demo/demo_0_summary.json`, per the plan's own instruction ("Before believing the sweep,
run the non-vacuity function once uncaught").

**RED command, run before the pytest assertion was trusted:**

```
./.venv/Scripts/python.exe -c "
import json, hayes_verify.demo0_summary as m
d = json.load(open('generated/demo/demo_0_summary.json', encoding='utf-8'))
print('HITS_ON_CLEAN_RECORD', m.ruling_vocabulary_hits(d))
d['ems_branch'] = 'approved'
print('HITS_ON_INJECTED_STRING_VALUE', m.ruling_vocabulary_hits(d))
d2 = json.load(open('generated/demo/demo_0_summary.json', encoding='utf-8'))
d2['unsupported_for_demo'] = list(d2['unsupported_for_demo']) + ['rejected']
print('HITS_ON_INJECTED_LIST_ELEMENT', m.ruling_vocabulary_hits(d2))
d3 = json.load(open('generated/demo/demo_0_summary.json', encoding='utf-8'))
d3['reconciliation_evidence']['ruled'] = 'x'
print('HITS_ON_INJECTED_OBJECT_KEY', m.ruling_vocabulary_hits(d3))
"
```

**RED output, verbatim:**

```
HITS_ON_CLEAN_RECORD []
HITS_ON_INJECTED_STRING_VALUE ['$.ems_branch: approved']
HITS_ON_INJECTED_LIST_ELEMENT ['$.unsupported_for_demo[80]: rejected']
HITS_ON_INJECTED_OBJECT_KEY ['$.reconciliation_evidence.<key:ruled>: ruled']
```

**Reading.** The clean, committed record produces zero hits -- the positive control that the
sweep is not simply firing on everything. Each of the three injected shapes (a nested string
value, a new list element, and a new object key) is independently detected, each naming the exact
JSON path and the matched term. This is the non-vacuity leg D19-12 requires: a sweep that never
observably fires on a real violation proves nothing about the clean-record result meaning
anything. `tests/test_demo0_terminal_gate_no_ruling.py::
test_the_ruling_vocabulary_sweep_fires_on_an_injected_ruling` is parametrized over the same three
shapes and is the permanent, collected form of this observation.

Run at `generated/demo/demo_0_summary.json` as written by plan 19-01 Task 1 (before Task 2's
writer guards were wired in -- the sweep function itself has no dependency on the writer, so this
observation is valid regardless of write-time enforcement order).

## Plan 19-03 Task 1 -- the partition mapping and cross-list duplication checks fire on injected
defects (D19-32)

**Context.** Before trusting `tests/test_demo0_summary.py::test_a_mapping_missing_a_state_is_
detected` and `::test_a_duplicated_control_id_across_partition_lists_is_detected`, both injected
defects were run once, uncaught, per the plan's own instruction.

**RED command 1 -- a state removed from `SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY`:**

```
./.venv/Scripts/python.exe -c "
import json
import hayes_verify.demo0_summary as m
mutated = dict(m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY)
del mutated[('PARTIAL', False)]
print('GAPS', m.partition_mapping_gaps(mutated))
m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY = mutated
rows = json.load(open('generated/demo/demo_0_control_support_matrix.json', encoding='utf-8'))['rows']
m.derive_partition_lists(rows)
"
```

**RED output, verbatim:**

```
Traceback (most recent call last):
  File "<string>", line 9, in <module>
  File "C:\temp\standars\hayes-verify\src\hayes_verify\demo0_summary.py", line 466, in derive_partition_lists
    raise Demo0SummaryInvalidError(
hayes_verify.demo0_summary.Demo0SummaryInvalidError: SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY is not total over the nine states and both eligibility values: ['PARTIAL|False']
GAPS ['PARTIAL|False']
```

**Reading.** `partition_mapping_gaps` names the exact missing combination, and
`derive_partition_lists` raises uncaught -- a nonzero exit with the named gap in the traceback,
never a silent pass-through of an incomplete mapping.

**RED command 2 -- the same control ID planted in both partition lists:**

```
./.venv/Scripts/python.exe -c "
import hayes_verify.demo0_summary as m
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_IDS
lists = {'demo_eligible_control_ids': ['EMS-CTRL-001'], 'unsupported_for_demo': ['EMS-CTRL-001', 'EMS-CTRL-002'], 'human_review_control_ids': []}
print('PROBLEMS', m.partition_integrity(lists, expected_ids=EXPECTED_CONTROL_IDS))
"
```

**RED output, verbatim:**

```
PROBLEMS ["demo_eligible_control_ids and unsupported_for_demo overlap: ['EMS-CTRL-001']", "demo_eligible_control_ids and unsupported_for_demo do not exactly cover expected_ids: missing=['EMS-CTRL-003', 'EMS-CTRL-004', 'EMS-CTRL-005', 'EMS-CTRL-006', 'EMS-CTRL-007', 'EMS-CTRL-008', 'EMS-CTRL-009', 'EMS-CTRL-010', 'EMS-CTRL-011', 'EMS-CTRL-012', 'EMS-CTRL-013', 'EMS-CTRL-014', 'EMS-CTRL-015', 'EMS-CTRL-016', 'EMS-CTRL-017', 'EMS-CTRL-018', 'EMS-CTRL-019', 'EMS-CTRL-020', 'EMS-CTRL-021', 'EMS-CTRL-022', 'EMS-CTRL-023', 'EMS-CTRL-024', 'EMS-CTRL-025', 'EMS-CTRL-026', 'EMS-CTRL-027', 'EMS-CTRL-028', 'EMS-CTRL-029', 'EMS-CTRL-030', 'EMS-CTRL-031', 'EMS-CTRL-032', 'EMS-CTRL-033', 'EMS-CTRL-034', 'EMS-CTRL-035', 'EMS-CTRL-036', 'EMS-CTRL-037', 'EMS-CTRL-038', 'EMS-CTRL-039', 'EMS-CTRL-040', 'EMS-CTRL-041', 'EMS-CTRL-042', 'EMS-CTRL-043', 'EMS-CTRL-044', 'EMS-CTRL-045', 'EMS-CTRL-046', 'EMS-CTRL-047', 'EMS-CTRL-048', 'EMS-CTRL-049', 'EMS-CTRL-050', 'EMS-CTRL-051', 'EMS-CTRL-052', 'EMS-CTRL-053', 'EMS-CTRL-054', 'EMS-CTRL-055', 'EMS-CTRL-056', 'EMS-CTRL-057', 'EMS-CTRL-058', 'EMS-CTRL-059', 'EMS-CTRL-060', 'EMS-CTRL-061', 'EMS-CTRL-062', 'EMS-CTRL-063', 'EMS-CTRL-064', 'EMS-CTRL-065', 'EMS-CTRL-066', 'EMS-CTRL-067', 'EMS-CTRL-068', 'EMS-CTRL-069', 'EMS-CTRL-070', 'EMS-CTRL-071', 'EMS-CTRL-072', 'EMS-CTRL-073', 'EMS-CTRL-074', 'EMS-CTRL-075', 'EMS-CTRL-076', 'EMS-CTRL-077', 'EMS-CTRL-078', 'EMS-CTRL-079', 'EMS-CTRL-080'] extra=[]"]
```

**Reading.** `partition_integrity` fires two independent findings on the injected fixture: the
overlap between the two partition lists (the duplicated `EMS-CTRL-001`), and the coverage gap the
tiny fixture necessarily also carries (it does not name all 80 controls). The overlap message is
the one `tests/test_demo0_summary.py::
test_a_duplicated_control_id_across_partition_lists_is_detected` asserts on; both are shown here
verbatim as actually produced, including the coverage message the small fixture also triggers.

## Plan 19-03 Task 2 -- a stale provenance value is detected against the committed summary
(D19-19)

**Context.** Before trusting `tests/test_demo0_summary.py::
test_a_stale_provenance_value_is_detected`, `provenance_mismatches` was run once, uncaught,
against the real committed summary and again against a deep copy with `machine_ready_count`
incremented by one.

**RED command, run before the pytest assertion was trusted:**

```
./.venv/Scripts/python.exe -c "
import copy, json
from pathlib import Path
import hayes_verify.demo0_summary as m
d = json.load(open('generated/demo/demo_0_summary.json', encoding='utf-8'))
r = Path('.').resolve()
clean = m.provenance_mismatches(d, inputs_dir=r/'generated'/'demo', hayes_repository_root=r, ems_repository_root=r.parent/'ems')
print('MISMATCHES_ON_CLEAN_RECORD', clean)
stale = copy.deepcopy(d)
stale['machine_ready_count'] = stale['machine_ready_count'] + 1
mism = m.provenance_mismatches(stale, inputs_dir=r/'generated'/'demo', hayes_repository_root=r, ems_repository_root=r.parent/'ems')
print('MISMATCHES_ON_STALE_RECORD', mism)
"
```

**RED output, verbatim:**

```
MISMATCHES_ON_CLEAN_RECORD []
MISMATCHES_ON_STALE_RECORD ['machine_ready_count']
```

**Reading.** The clean, committed record resolves every one of its 39 provenance entries with
zero mismatches -- the positive control that the resolver is not simply always agreeing. The
single injected staleness (`machine_ready_count` off by one from the artifact it is pinned to) is
independently detected and named. `tests/test_demo0_summary.py::
test_a_stale_provenance_value_is_detected` is the permanent, collected form of this observation.

## Plan 19-05 Task 2 -- a drifted claim, a stale artifact, and a narrative digit are each
observed RED

**Context.** Before trusting `tests/test_demo0_report.py::test_a_stale_claim_value_is_detected`,
`::test_a_changed_artifact_without_regeneration_is_detected`, and
`::test_a_digit_in_a_narrative_region_is_detected`, each defect was run once, uncaught, per the
plan's own instruction ("Before the pytest assertions are believed, run the three RED defects ...
once, uncaught").

**RED command 1 -- a printed claim value mutated `0` -> `1` (the mismatch check's own positive
control against the clean record is included):**

```
./.venv/Scripts/python.exe -c "
from hayes_verify import demo0_report
from pathlib import Path
text = demo0_report.REPORT_PATH.read_text(encoding='utf-8')
matches = list(demo0_report.CLAIM_PATTERN.finditer(text))
target = next(m for m in matches if m.group(1) == '0')
start, end = target.span(1)
mutated = text[:start] + '1' + text[end:]
mismatches = demo0_report.claim_mismatches(mutated, repository_root=Path('.').resolve())
print('MISMATCHES_ON_CLEAN_RECORD', demo0_report.claim_mismatches(text, repository_root=Path('.').resolve()))
print('MISMATCHES_ON_MUTATED_RECORD', mismatches)
"
```

**RED output, verbatim:**

```
MISMATCHES_ON_CLEAN_RECORD []
MISMATCHES_ON_MUTATED_RECORD ['8375: generated/demo/demo_0_control_support_matrix.json#/derived_counts/machine_support_state_counts/COLLECTOR_GAP: printed 1 resolved 0']
```

**Reading.** The clean, committed report resolves every claim with zero mismatches. The single
printed-digit mutation (a `0` claim rewritten to `1` in the text, its citation untouched) is
independently detected and named with the exact offset, citation, printed value and resolved
value. `tests/test_demo0_report.py::test_a_stale_claim_value_is_detected` is the permanent,
collected form of this observation.

**RED command 2 -- the committed report's citations resolved against a `tmp_path` copy of the
inputs whose `machine_ready_count` was changed, the committed report itself left untouched:**

```
./.venv/Scripts/python.exe -c "
import json, shutil, tempfile
from pathlib import Path
from hayes_verify import demo0_report

repo_root_real = Path('.').resolve()
tmp = Path(tempfile.mkdtemp())
repo_root = tmp / 'repo'
demo_dir = repo_root / 'generated' / 'demo'
demo_dir.mkdir(parents=True)
for p in (repo_root_real / 'generated' / 'demo').glob('*.json'):
    shutil.copy2(p, demo_dir / p.name)

summary_path = demo_dir / 'demo_0_summary.json'
summary = json.loads(summary_path.read_text(encoding='utf-8'))
summary['machine_ready_count'] = summary['machine_ready_count'] + 1
summary_path.write_text(json.dumps(summary), encoding='utf-8')

text = demo0_report.REPORT_PATH.read_text(encoding='utf-8')
clean = demo0_report.claim_mismatches(text, repository_root=repo_root_real)
mismatches = demo0_report.claim_mismatches(text, repository_root=repo_root)
print('MISMATCHES_ON_CLEAN_REPO_ROOT', clean)
print('MISMATCHES_ON_CHANGED_ARTIFACT_REPO_ROOT', mismatches)
"
```

**RED output, verbatim:**

```
MISMATCHES_ON_CLEAN_REPO_ROOT []
MISMATCHES_ON_CHANGED_ARTIFACT_REPO_ROOT ['9672: generated/demo/demo_0_summary.json#/machine_ready_count: printed 0 resolved 1']
```

**Reading.** The committed report's own bytes are never touched -- only the artifact it cites is
changed, in a throwaway copy. `claim_mismatches` still catches the drift, naming the exact key
whose printed value (from the unregenerated report) no longer agrees with the resolved value
(from the changed artifact). `tests/test_demo0_report.py::
test_a_changed_artifact_without_regeneration_is_detected` is the permanent, collected form of
this observation.

**RED command 3 -- a digit inserted immediately after the `current-architecture` narrative
region's begin marker:**

```
./.venv/Scripts/python.exe -c "
import re
from hayes_verify import demo0_report

text = demo0_report.REPORT_PATH.read_text(encoding='utf-8')
outside_clean = demo0_report.text_outside_generated_regions(text)
print('DIGITS_ON_CLEAN_RECORD', re.findall(r'\d', outside_clean))

marker = f'{demo0_report.NARRATIVE_BEGIN_PREFIX}current-architecture -->\n'
index = text.index(marker) + len(marker)
mutated = text[:index] + '7' + text[index:]
outside_mutated = demo0_report.text_outside_generated_regions(mutated)
print('DIGITS_ON_MUTATED_RECORD', re.findall(r'\d', outside_mutated)[:5])
"
```

**RED output, verbatim:**

```
DIGITS_ON_CLEAN_RECORD []
DIGITS_ON_MUTATED_RECORD ['7']
```

**Reading.** The clean, committed report has no digit anywhere outside its generated regions --
the positive control that `text_outside_generated_regions` is not vacuously excluding everything.
A single digit inserted at the very start of a narrative block's text is independently detected.
`tests/test_demo0_report.py::test_a_digit_in_a_narrative_region_is_detected` is the permanent,
collected form of this observation.

## Plan 19-06 Task 1 -- the refusal grid, observed RED before any branch existed

**Context.** `tests/test_demo0_terminal_refusals.py` was written in full BEFORE any of Task 1's
Part C production changes (`INPUT_ROOT_NOT_OBJECT`, `INPUT_REQUIRED_FIELD_ABSENT`,
`INPUT_REQUIRED_FIELD_EMPTY`, `INPUT_SCHEMA_INVALID`, `INPUT_DEFECT_ORDER`, `INPUT_SCHEMAS`,
`INPUT_REQUIRED_FIELDS`, `INPUT_CONTRADICTION_CHECKS` and the seven `_..._contradictions`
functions in `demo0_summary.py`; `SUMMARY_MISSING`, `SUMMARY_UNPARSEABLE`, `SUMMARY_SCHEMA_INVALID`
and `SUMMARY_SEMANTICALLY_CONTRADICTORY` in `demo0_report.py`) were implemented.

**RED command, run before any Part C branch existed:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo0_terminal_refusals.py --basetemp=.pytest-temp-19 -rf
```

**RED output, verbatim:**

```
=================================== ERRORS ====================================
___________ ERROR collecting tests/test_demo0_terminal_refusals.py ____________
tests\test_demo0_terminal_refusals.py:242: in <module>
    "root_not_object": demo0_summary.INPUT_ROOT_NOT_OBJECT,
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'hayes_verify.demo0_summary' has no attribute 'INPUT_ROOT_NOT_OBJECT'
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.37s
```
Exit code: `2` (pytest's own collection-error exit).

**Reading.** The grid's own module-level constants (`_EXPECTED_REASON_BY_DEFECT`, which is built
by dict-literal at import time, and `_REQUIRED_FIELD_CASES`, built from
`demo0_summary.INPUT_REQUIRED_FIELDS.items()`) reference every one of Part C's new symbols
directly, so the entire file fails to COLLECT with a single `AttributeError` the moment the first
missing symbol is touched (`INPUT_ROOT_NOT_OBJECT`, alphabetically/positionally first in the
dict-literal) -- a maximally severe RED across the whole grid at once, not a graduated per-arm
one. This is the task's own documented fallback ("If that is not possible, record the case as not
observed RED, with the reason"): a more granular RED -- letting the seven inputs' EXISTING
`INPUT_MISSING`/`INPUT_UNPARSEABLE` handling (already present since plan 19-01's tracer) show as
already-green while only the NEW reasons show red -- was not separately observable, because the
same module-level parametrize-table construction that needs `INPUT_REQUIRED_FIELDS` also needs
`INPUT_ROOT_NOT_OBJECT`/`INPUT_SCHEMA_INVALID` to exist before a single test can even be
collected, let alone run. No branch satisfying any of the new reasons existed when this command
was run: `git grep -n INPUT_ROOT_NOT_OBJECT -- src/hayes_verify/demo0_summary.py` matched nothing,
confirmed immediately before this command.

**Per-`SECTION_FOURTEEN_ARM_MAP`-case RED status**, recorded individually as the task requires,
given the single collection-level failure above prevented any of them from running in isolation:

| Arm | Case | Observed RED? |
|---|---|---|
| malformed registry | `[evaluator_code_manifest-schema_invalid]` | Not observed RED separately -- collection failure (above) blocked it; `_validate_input_schema`/`INPUT_SCHEMAS` do not exist yet |
| malformed registry | `[control_support_matrix-schema_invalid]` | Not observed RED separately -- same collection failure; `INPUT_SCHEMA_INVALID` does not exist yet |
| missing required source | all seven `-missing` cases | Not observed RED separately via this grid's own collection -- but each one's underlying mechanism (`INPUT_MISSING` raised by `load_summary_inputs`) already exists and passes today (plan 19-01), confirmed by the existing, currently-green `tests/test_demo0_summary.py` input-loading tests; these seven cases are expected to go green immediately upon Part C's implementation, without Part C changing the `INPUT_MISSING` branch itself |
| missing required source | `tests/test_demo0_summary.py::test_an_unresolvable_ems_repository_is_refused` | Already collected and passing today (pre-existing plan 19-03 test, unmodified by this plan) -- confirmed via `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo0_summary.py::test_an_unresolvable_ems_repository_is_refused" --basetemp=.pytest-temp-19` returning `1 passed` |
| unknown control ID | `tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused` | Already collected and passing today (pre-existing plan 19-03 test, unmodified by this plan) -- confirmed via `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused" --basetemp=.pytest-temp-19` returning `1 passed` |
| unparseable catalog | `[control_support_matrix-unparseable]` | Not observed RED separately via this grid's own collection -- underlying `INPUT_UNPARSEABLE` mechanism already exists and passes today (plan 19-01); expected green immediately upon Part C's implementation without a new branch for this specific reason |
| unparseable catalog | `[authority_record-unparseable]` | Same as above |

The two pre-existing-test rows were verified as already-green independently of this grid (a
positive control that they are not vacuously absent); the five `-missing`/`-unparseable`
sub-cases inside this grid could not be collected in isolation from the `AttributeError` above, so
their pre-existing-mechanism status is recorded from direct inspection of the unmodified
`load_summary_inputs` (plan 19-01), not from a passing pytest run of the isolated case.

## Plan 19-06 correction -- runtime_gap_matrix's `contradictory` case is schema-valid, M19-26 killed

**Context.** 19-06-SUMMARY.md's first draft (commit `cb7ed05c46`) disclosed `runtime_gap_matrix`
as a third input whose `contradictory` case is schema-shadowed, on the assumption that
`gap_number` is position-pinned like `component_reuse_matrix`'s `spec_item`. The orchestrator
measured `schemas/demo0_runtime_gap_matrix.schema.json` directly against `Draft202012Validator`
and found `gap_number` is a bare `enum: [1, 2, 3]` with no `uniqueItems` on the `gaps` array and
no per-position `const` -- only `gap_count`'s `const: 3` and the array's own
`minItems`/`maxItems: 3` are locked. A record with `gaps[1].gap_number` set equal to
`gaps[0].gap_number` (gap numbers `[1, 1, 3]`) therefore validates with zero schema errors. The
developer's ruling, relayed by the orchestrator from its own `AskUserQuestion` result on
2026-09-14: "Resume 19-06, kill M19-26 (Recommended)".

**RED command, run with `INPUT_CONTRADICTION_CHECKS['runtime_gap_matrix']` neutralised (M19-26's
own mutation), before trusting the corrected grid case:**

```
./.venv/Scripts/python.exe -c "
import sys, tempfile
sys.path.insert(0, 'tests')
from pathlib import Path
import test_demo0_terminal_refusals as refusals
from hayes_verify import demo0_summary as m

mutated = dict(m.INPUT_CONTRADICTION_CHECKS)
mutated['runtime_gap_matrix'] = lambda _record: []
original = m.INPUT_CONTRADICTION_CHECKS
m.INPUT_CONTRADICTION_CHECKS = mutated
try:
    with tempfile.TemporaryDirectory() as tmp_dir:
        refusals.test_a_defective_summary_input_is_refused_and_writes_nothing(
            'runtime_gap_matrix', 'contradictory', Path(tmp_dir)
        )
    print('NO_EXCEPTION_RAISED -- unexpected')
except AssertionError as exc:
    print('RED (AssertionError):', exc)
finally:
    m.INPUT_CONTRADICTION_CHECKS = original
"
```

**RED output, verbatim:**

```
RED (AssertionError): ('runtime_gap_matrix', 'contradictory', 0, '')
```

**Reading.** With the duplicate-`gap_number` check disabled, nothing else in the pipeline catches
the corruption (the record is schema-valid and no other check reads `gap_number` uniqueness), so
`main()` proceeds all the way to a real, successful write (`exit_code == 0`) instead of refusing
-- exactly the failure this check exists to prevent.

**GREEN, run against the real (unmutated) `_runtime_gap_matrix_contradictions`:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    "tests/test_demo0_terminal_refusals.py::test_a_defective_summary_input_is_refused_and_writes_nothing[runtime_gap_matrix-contradictory]" \
    --basetemp=.pytest-temp-19
```

```
1 passed in 1.38s
```

`tests/test_demo0_terminal_refusals.py::_apply_contradictory`'s `runtime_gap_matrix` branch is
the permanent, collected form of this observation; `M19-26` is now a killed mutant, not a
surviving one -- see `19-MUTATION-LEDGER.md`.

## Plan 19-07 Task 1 -- the unsorted-build comparison and the widened-allowlist pin

**Context.** Before trusting
`tests/test_demo0_terminal_determinism.py::test_an_unsorted_build_differs_under_two_hash_seeds`,
the equivalence assertion (`stripped_a == stripped_b`) was applied once, uncaught, to two real
subprocess builds produced by `_UNSORTED_MUTANT_SCRIPT` (which swaps `demo0_summary._sorted_unique`
for a set-order function, stubs `measure_counters` to skip the live commit walk, and neutralises
`ordering_violations` so Task 2's own writer guard -- added later in this same plan -- does not
refuse the deliberately-corrupted build before it can be observed) under `PYTHONHASHSEED` 0 and
4242.

**RED command, run before the pytest assertion was trusted:**

```
./.venv/Scripts/python.exe -c "
import sys, os
sys.path.insert(0, 'tests')
import test_demo0_terminal_determinism as t
from pathlib import Path
import hayes_verify.demo0_summary as m

tmp = Path(os.environ.get('TEMP', '/tmp')) / 'red_check_19_07_v2'
if tmp.exists():
    import shutil
    shutil.rmtree(tmp)
tmp.mkdir(parents=True)

pairs = t._build_pair(tmp, (0, 4242), mutant_script=t._UNSORTED_MUTANT_SCRIPT)
(mutant_a, _), (mutant_b, _) = pairs
stripped_a = m.strip_volatile_fields(mutant_a)
stripped_b = m.strip_volatile_fields(mutant_b)
try:
    assert stripped_a == stripped_b
    print('NO_EXCEPTION_RAISED -- unexpected')
except AssertionError:
    print('RED: strip_volatile_fields(mutant_a) == strip_volatile_fields(mutant_b) raised AssertionError')
    for key in stripped_a:
        if stripped_a[key] != stripped_b.get(key):
            print('  FIRST_DIFFERING_TOP_KEY:', key)
            break
"
```

**RED output, verbatim:**

```
RED: strip_volatile_fields(mutant_a) == strip_volatile_fields(mutant_b) raised AssertionError
  FIRST_DIFFERING_TOP_KEY: human_review_control_ids
```

**Reading.** With `_sorted_unique` swapped for a genuine set-iteration-order function and the
commit walk stubbed out, the two subprocess builds under different `PYTHONHASHSEED` values
produce summaries that disagree even after `strip_volatile_fields` -- proving the equivalence
assertion `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` is not
vacuous: it has genuinely been seen to fail against a build whose list order depends on hash
randomization. `test_an_unsorted_build_differs_under_two_hash_seeds` is the permanent, collected
form of this observation (D19-23).

**The widened-allowlist RED**, run before trusting
`test_the_allowlist_pin_fires_on_a_widened_or_prefixed_allowlist`:

```
./.venv/Scripts/python.exe -c "
import sys
sys.path.insert(0, 'tests')
import test_demo0_terminal_determinism as t
import hayes_verify.demo0_summary as m

print('CLEAN', t._allowlist_pin_failure(m.VOLATILE_FIELD_POINTERS))
widened = set(m.VOLATILE_FIELD_POINTERS) | {'/hayes_verify_commit'}
print('WIDENED', t._allowlist_pin_failure(widened))
prefixed = (set(m.VOLATILE_FIELD_POINTERS) - {'/ems_dirty_path_count'}) | {'/reconciliation_evidence'}
print('PREFIXED', t._allowlist_pin_failure(prefixed))
"
```

**Output, verbatim (truncated for readability -- both `WIDENED` and `PREFIXED` printed a
non-`None` message naming the mismatch, which is the pass condition):**

```
CLEAN None
WIDENED allowlist [...9 pointers, includes '/hayes_verify_commit'...] != declared [...8 pointers...]
PREFIXED allowlist [...8 pointers, includes '/reconciliation_evidence' instead of '/ems_dirty_path_count'...] != declared [...8 pointers...]
```

**Reading.** The clean, declared allowlist produces `None` -- the positive control that the pin
does not fire on the real set. Both a widened candidate (a ninth pointer added) and a prefixed
candidate (a parent path substituted for a leaf) are independently detected and reported, never
silently accepted as equivalent to the declared eight-pointer set.

## Plan 19-07 Task 2 -- the walker's RED (an unsorted array observed before being trusted)

**Context.** Before trusting `tests/test_demo0_terminal_determinism.py::
test_every_array_in_the_committed_summary_is_sorted_under_the_one_rule`, `ordering_violations` was
run once, uncaught, against the (at that point still stale, pre-Task-1-regeneration) committed
summary, then again after reversing `unsupported_for_demo` in a copy -- exactly the acceptance
command this task's own `<verify>` block specifies.

**RED command, run against the stale (pre-regeneration) committed summary:**

```
./.venv/Scripts/python.exe -c "import json, hayes_verify.demo0_summary as s; d=json.load(open('generated/demo/demo_0_summary.json',encoding='utf-8')); v=s.ordering_violations(d); print('VIOLATIONS', v); d['unsupported_for_demo']=list(reversed(d['unsupported_for_demo'])); print('RED', len(s.ordering_violations(d)))"
```

**Output, verbatim (pre-regeneration -- two pre-existing violations from before Task 1's
`_sorted_unique` routing was applied to `review_items` and `commands`, plus the one freshly
injected):**

```
VIOLATIONS ["$/next_gate_record/RECOMMENDATION_PREPARED/review_items: object array is not strictly ascending by 'item_id'", "$/reconciliation_evidence/counter_evidence/0/commands: object array is not strictly ascending by 'command'"]
RED 3
```

**Re-run after regenerating the summary with Task 1+2's code (the walker guard passing on the
real build, per this task's own action item D):**

```
./.venv/Scripts/python.exe -c "import json, hayes_verify.demo0_summary as s; d=json.load(open('generated/demo/demo_0_summary.json',encoding='utf-8')); v=s.ordering_violations(d); print('VIOLATIONS', v); d['unsupported_for_demo']=list(reversed(d['unsupported_for_demo'])); print('RED', len(s.ordering_violations(d)))"
```

```
VIOLATIONS []
RED 1
```

**Reading.** The stale, pre-regeneration summary genuinely had two ordering violations (the
`review_items` and `commands` lists Task 1 did not yet route through `_sorted_unique` in the
committed artifact) -- itself independent confirmation the walker is not vacuously reporting
zero on everything. After regeneration, `VIOLATIONS` is empty and a deliberately reversed array is
still caught (`RED 1`, not `RED 0`), proving the walker fires on a real defect and not merely on
the class of defect that happened to already exist in the stale file.
`tests/test_demo0_terminal_determinism.py::test_the_walker_reports_an_unsorted_array` is the
permanent, collected, synthetic-fixture form of this observation, covering all six violation
shapes `<behavior>` names plus the two non-violation shapes (`[]`, `[[]]`) in one place.

## Plan 19-07 Task 2 -- prior-artifact ordering findings (D19-24's sweep recorded as unmet)

**Context.** Before writing `test_every_prior_demo_artifact_keeps_its_ordering_invariants`, the
three invariants `<behavior>` names (canonical `json.dumps(..., indent=2, ensure_ascii=False)`
byte-form modulo one trailing LF; every all-control-ID scalar array strictly ascending; every
all-`control_id`-carrying object array strictly ascending by it) were measured against each of the
seven prior `generated/demo/*.json` artifacts, per this task's own instruction to measure before
writing the sweep test.

**Measurement command, run before any sweep test was written:**

```
./.venv/Scripts/python.exe -c "
import json, re
from pathlib import Path

files = [
    'demo_0_authority_record.json',
    'demo_0_control_support_matrix.json',
    'demo_0_execution_path_reconciliation.json',
    'demo_0_external_target_criteria.json',
    'demo_0_component_reuse_matrix.json',
    'demo_0_runtime_gap_matrix.json',
    'demo_0_evaluator_code_manifest.json',
]
ctrl_re = re.compile(r'^EMS-CTRL-[0-9]{3}\$')

def walk_arrays(node):
    if isinstance(node, dict):
        for v in node.values():
            yield from walk_arrays(v)
    elif isinstance(node, list):
        yield node
        for item in node:
            yield from walk_arrays(item)

for name in files:
    path = Path('generated/demo') / name
    raw = path.read_bytes()
    obj = json.loads(raw)
    canonical = json.dumps(obj, indent=2, ensure_ascii=False).encode('utf-8')
    trimmed = raw[:-1] if raw.endswith(b'\n') else raw
    byte_ok = trimmed == canonical
    violations = []
    if not byte_ok:
        violations.append('BYTE_FORM_MISMATCH')
    for arr in walk_arrays(obj):
        if not arr:
            continue
        if all(isinstance(x, str) and ctrl_re.match(x) for x in arr):
            if arr != sorted(arr):
                violations.append(f'UNSORTED_CONTROL_ID_ARRAY: {arr}')
        if all(isinstance(x, dict) and 'control_id' in x for x in arr):
            ids = [x['control_id'] for x in arr]
            if ids != sorted(ids):
                violations.append(f'UNSORTED_BY_CONTROL_ID: {ids}')
    print(name, ':', violations)
"
```

**Output, verbatim:**

```
demo_0_authority_record.json : []
demo_0_control_support_matrix.json : []
demo_0_execution_path_reconciliation.json : []
demo_0_external_target_criteria.json : ['BYTE_FORM_MISMATCH']
demo_0_component_reuse_matrix.json : []
demo_0_runtime_gap_matrix.json : []
demo_0_evaluator_code_manifest.json : []
```

**Follow-up measurement isolating the byte-form finding** (confirming it is a genuine CRLF
artifact, not a canonicalization-script bug):

```
./.venv/Scripts/python.exe -c "
from pathlib import Path
raw = Path('generated/demo/demo_0_external_target_criteria.json').read_bytes()
print('CR count', raw.count(b'\r'))
print('LF count', raw.count(b'\n'))
"
```

```
CR count 137
LF count 137
```

**Reading.** Six of the seven prior artifacts are clean against all three invariants. The
seventh, `generated/demo/demo_0_external_target_criteria.json` (a Phase 17 artifact), carries 137
CRLF line endings -- every line ends `\r\n`, not `\n` -- which is exactly why the byte-form
comparison fails (137 extra bytes, one per line) while every ordering check on its own arrays
independently passes. Per this task's own instruction ("If any is not [clean], do not add the
sweep test and do not touch the artifact"), `test_every_prior_demo_artifact_keeps_its_ordering_
invariants` and its non-vacuity leg `test_the_prior_artifact_sweep_flags_a_reversed_control_id_
array` are **not added**. The artifact is not modified -- override 9 (closed Phase 15-18 surface)
and this task's own instruction both forbid it, and CLAUDE.md's Protected Worktree constraint
(T-1-11) forbids any repo-wide reformatting pass that might touch it incidentally. D19-24's sweep
is recorded here as **unmet** for `demo_0_external_target_criteria.json` specifically -- a finding
for human review, not a defect this plan repairs -- and stated in 19-07-SUMMARY.md.

## Plan 19-07 correction -- the CRLF finding was a checkout artifact, not a defect in the
committed blob; sweep added

**Context.** The measurement immediately above (`open(path).read_bytes()` on the working-tree
copy of `generated/demo/demo_0_external_target_criteria.json`) is preserved verbatim above,
unedited -- this section corrects the *conclusion drawn from it*, per this file's own header
policy (earlier sections are historical record; a correction is appended, never rewritten in).

The orchestrator measured, at HEAD `ad300523e4` (this plan's own prior commit): `git show
HEAD:generated/demo/demo_0_external_target_criteria.json` (the COMMITTED blob) has **0** CRLF
bytes; the working-tree copy has 137. `git config core.autocrlf` is `true` in this repository, so
git converts the committed LF bytes to CRLF on checkout -- the artifact itself, as committed by
Phase 17 (`020ee79804`), was never defective. The measurement this file recorded above was taken
against the wrong copy: the working tree, not the git object.

**Re-run against the COMMITTED bytes, read through `stream_git_object_provider.read_blob_bytes_at`
(one of this phase's two sanctioned subprocess readers) rather than `Path.read_bytes()`:**

```
./.venv/Scripts/python.exe -c "
import json, re
from pathlib import Path
from hayes_verify import stream_git_object_provider as g
from hayes_verify.demo0_git_reader import resolve_head_commit

REPO_ROOT = Path('.').resolve()
commit = resolve_head_commit(repository_root=REPO_ROOT)['commit']

files = [
    'demo_0_authority_record.json',
    'demo_0_control_support_matrix.json',
    'demo_0_execution_path_reconciliation.json',
    'demo_0_external_target_criteria.json',
    'demo_0_component_reuse_matrix.json',
    'demo_0_runtime_gap_matrix.json',
    'demo_0_evaluator_code_manifest.json',
]
ctrl_re = re.compile(r'^EMS-CTRL-[0-9]{3}\$')

def walk_arrays(node):
    if isinstance(node, dict):
        for v in node.values():
            yield from walk_arrays(v)
    elif isinstance(node, list):
        yield node
        for item in node:
            yield from walk_arrays(item)

for name in files:
    path = f'generated/demo/{name}'
    raw = g.read_blob_bytes_at(commit, path, repository_root=REPO_ROOT)
    obj = json.loads(raw)
    canonical = json.dumps(obj, indent=2, ensure_ascii=False).encode('utf-8')
    trimmed = raw[:-1] if raw.endswith(b'\n') else raw
    byte_ok = trimmed == canonical
    violations = []
    if not byte_ok:
        violations.append('BYTE_FORM_MISMATCH')
    for arr in walk_arrays(obj):
        if not arr:
            continue
        if all(isinstance(x, str) and ctrl_re.match(x) for x in arr):
            if arr != sorted(arr):
                violations.append(f'UNSORTED_CONTROL_ID_ARRAY: {arr}')
        if all(isinstance(x, dict) and 'control_id' in x for x in arr):
            ids = [x['control_id'] for x in arr]
            if ids != sorted(ids):
                violations.append(f'UNSORTED_BY_CONTROL_ID: {ids}')
    print(name, 'CR', raw.count(b'\r'), ':', violations)
"
```

**Output, verbatim:**

```
demo_0_authority_record.json CR 0 : []
demo_0_control_support_matrix.json CR 0 : []
demo_0_execution_path_reconciliation.json CR 0 : []
demo_0_external_target_criteria.json CR 0 : []
demo_0_component_reuse_matrix.json CR 0 : []
demo_0_runtime_gap_matrix.json CR 0 : []
demo_0_evaluator_code_manifest.json CR 0 : []
```

**All seven artifacts CONFORM against their committed bytes.** The developer's ruling, relayed by
the orchestrator from its own `AskUserQuestion` result on 2026-09-14: "Resume 19-07, add sweep
(Recommended)".

**Non-vacuity legs, run before trusting
`tests/test_demo0_terminal_determinism.py::test_the_prior_artifact_sweep_flags_a_reversed_control_
id_array`:**

```
./.venv/Scripts/python.exe -c "
import sys
sys.path.insert(0, 'tests')
import test_demo0_terminal_determinism as t
import json

raw = t._read_committed_prior_artifact('demo_0_control_support_matrix.json')
print('CLEAN', t._prior_artifact_violations(raw))

mutated = json.loads(raw)
mutated['rows'] = list(reversed(mutated['rows']))
reversed_bytes = json.dumps(mutated, indent=2, ensure_ascii=False).encode('utf-8') + b'\n'
print('REVERSED', t._prior_artifact_violations(reversed_bytes)[:1])

crlf_bytes = raw.replace(b'\n', b'\r\n')
print('CRLF', t._prior_artifact_violations(crlf_bytes))
"
```

**Output, verbatim (the reversed-rows list truncated here for readability; the full 80-entry
descending list is what the test itself asserts against):**

```
CLEAN []
REVERSED ["UNSORTED_BY_CONTROL_ID: ['EMS-CTRL-080', 'EMS-CTRL-079', ..., 'EMS-CTRL-001']"]
CRLF ['BYTE_FORM_MISMATCH']
```

**Reading.** The committed control support matrix is clean. Reversing its `rows` array
independently trips `UNSORTED_BY_CONTROL_ID` -- the control-ID ordering leg is not vacuous.
Converting the same committed bytes' LF to CRLF (reproducing exactly the checkout artifact that
caused the original, mistaken finding above) independently trips `BYTE_FORM_MISMATCH` -- the
byte-form leg is not vacuous either, and is specifically proven to catch the very defect class
that turned out not to be a real one this time.

`tests/test_demo0_terminal_determinism.py::test_every_prior_demo_artifact_keeps_its_ordering_
invariants` and `::test_the_prior_artifact_sweep_flags_a_reversed_control_id_array` are now added,
reading every prior artifact through `stream_git_object_provider.read_blob_bytes_at` rather than
the working-tree copy so a future `core.autocrlf` checkout can never reproduce this false
positive. D19-24's sweep is **met** for all seven prior artifacts, corrected from the **unmet**
recorded above. No prior artifact, schema, or Phase 15-18 test was touched by this correction.

---

## Plan 19-10 Task 1 -- the null and non-list grid, observed RED before the fix existed

Observed 2026-09-15, against `src/hayes_verify/demo0_summary.py` as committed at HEAD `d626dcdc6b`
(unmodified by this observation -- the CR-02 fix does not exist yet).

**Git grep confirming the fix does not yet exist:**

```
git grep -n INPUT_NULL_PERMITTED_POINTERS -- src/hayes_verify/demo0_summary.py
```

Output: nothing (grep exit 1, no match).

**Command (backgrounded per G-3, no `--basetemp` argument, `pyproject.toml`'s gitignored
`.pytest-temp` default applies):**

```
./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock tests/test_demo0_terminal_refusals.py
```

**Pytest's verbatim final summary line:**

```
32 failed, 104 passed in 167.40s (0:02:47)
```

This matches this plan's own pre-registered prediction (`<interfaces>`, "32 failed, 104 passed")
exactly -- no measured disagreement to record under override 15.

**Every `FAILED` line, verbatim, each at column 1:**

```
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/ems/resolved_commit]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/ems/branch]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/ems/dirty_path_count_raw]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/ems/dirty_path_count_filtered]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/source_ledger]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/component_inventory]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/population_gate_result/DEMO_0_STATUS]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/population_gate_result/VALIDATED_CONTROL_IDS]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[control_support_matrix-/validation/UNIQUE_CONTROL_IDS]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[control_support_matrix-/validation/DISCOVERED_CONTROL_COUNT]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[control_support_matrix-/rows]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[control_support_matrix-/derived_counts/demo_eligible_count]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[control_support_matrix-/derived_counts/machine_ready_count]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[control_support_matrix-/derived_counts/machine_support_state_counts]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[control_support_matrix-/derived_counts/demo_eligible_control_ids]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[execution_path_reconciliation-/generic_cli_demo_ready]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[execution_path_reconciliation-/answers]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[external_target_criteria-/external_target_class]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[external_target_criteria-/criteria]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[external_target_criteria-/candidates]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[evaluator_code_manifest-/file_count]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[evaluator_code_manifest-/files]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[component_reuse_matrix-/component_count]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[component_reuse_matrix-/components]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[runtime_gap_matrix-/gap_count]
FAILED tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[runtime_gap_matrix-/gaps]
FAILED tests/test_demo0_terminal_refusals.py::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[files-null-file_count-zero]
FAILED tests/test_demo0_terminal_refusals.py::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[files-string-length-equal-to-file_count]
FAILED tests/test_demo0_terminal_refusals.py::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[files-object-with-file_count-keys]
FAILED tests/test_demo0_terminal_refusals.py::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[files-integer]
FAILED tests/test_demo0_terminal_refusals.py::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[files-boolean]
FAILED tests/test_demo0_terminal_refusals.py::test_null_is_permitted_only_where_the_input_schema_accepts_null
```

**The tracer's printed line (CR-02 reproduction, against the unfixed module):**

```
EXIT_CODE 0 STDERR  WRITTEN True
```

Run via the same one-liner as this task's first `<verify>` (files null, file_count 0); pre-fix, the
build accepts the record and writes a summary -- exit 0, no stderr, `WRITTEN True`. This is the
CR-02 defect this task closes.

**Classification table.** `WROTE_A_SUMMARY` means the pre-fix build accepted the input and wrote a
summary (`exit_code == 0`, verified against the captured tracebacks in the full run output).
`RAISED_UNCAUGHT` means an uncaught `TypeError` propagated out of `_evaluator_code_manifest_
contradictions`'s `len(files)` call before any refusal or write. `REFUSED_UNDER_ANOTHER_REASON`
means the pre-fix build refused the record, but under `INPUT_SCHEMA_INVALID` or
`INPUT_SEMANTICALLY_CONTRADICTORY` rather than the new `INPUT_REQUIRED_FIELD_EMPTY`/`_ABSENT`
reason this task's assertions require -- so the case still fails the new test even though the
build itself refused.

| Case | Classification | Reason (pre-fix) |
|---|---|---|
| `files-null-file_count-zero` | `WROTE_A_SUMMARY` | `exit_code == 0`, no refusal (CR-02) |
| `files-string-length-equal-to-file_count` | `WROTE_A_SUMMARY` | `exit_code == 0`, no refusal |
| `files-object-with-file_count-keys` | `WROTE_A_SUMMARY` | `exit_code == 0`, no refusal |
| `files-integer` | `RAISED_UNCAUGHT` | `TypeError: object of type 'int' has no len()` at `demo0_summary.py:405` inside `_evaluator_code_manifest_contradictions` |
| `files-boolean` | `RAISED_UNCAUGHT` | `TypeError: object of type 'bool' has no len()` at `demo0_summary.py:405` inside `_evaluator_code_manifest_contradictions` |
| `authority_record-/ems/resolved_commit` .. `runtime_gap_matrix-/gaps` (26 leaf null cases, listed above) | `REFUSED_UNDER_ANOTHER_REASON` | Refused pre-fix under `INPUT_SCHEMA_INVALID` (24 schema-backed leaves) or `INPUT_SEMANTICALLY_CONTRADICTORY` (the two manifest leaves, `/file_count` and `/files`) -- never the new `INPUT_REQUIRED_FIELD_EMPTY` reason this task's assertion requires |
| `test_null_is_permitted_only_where_the_input_schema_accepts_null` | Absent symbol, not a behaviour RED | `AttributeError: module 'hayes_verify.demo0_summary' has no attribute 'INPUT_NULL_PERMITTED_POINTERS'` -- the constant does not exist yet; section 5.1's measured set is its evidence, not a runtime behaviour |

**Already green pre-fix (not in the FAILED list, confirmed by their absence above).** The four
parent-pointer null cases (`authority_record-/ems`, `authority_record-/population_gate_result`,
`control_support_matrix-/validation`, `control_support_matrix-/derived_counts`) already refuse
`INPUT_REQUIRED_FIELD_ABSENT` naming their first declared child -- unrelated to `_is_empty_value`,
this happens because walking a child pointer through a `None` parent raises `TypeError`, already
caught by the pre-existing except clause in `_required_field_defects`. And
`authority_record-/ems/latest_tag` already accepts (exit 0, output written) pre-fix, because no
null check exists at all yet -- this is the case CR-02's fix must keep accepting, not a case it
newly makes pass.

**Reading.** 32 failed, 104 passed -- an exact match to this plan's pre-registered prediction. The
CR-02 defect (a null `files` beside `file_count: 0` producing a written summary) and its four
sibling manifest-files shapes are proven, from a real run against the unfixed module, before any
production code in this task exists.

## Plan 19-11 Task 1 -- backslash, mixed-separator and link citations, observed RED before the fix existed

**Git grep, confirming no fix existed before this task's tests were written:**

```
$ git grep -n CITATION_FORBIDDEN_PATH_CHARACTERS -- src/hayes_verify/demo0_report.py
```

Prints nothing (exit 1, no match) -- `CITATION_FORBIDDEN_PATH_CHARACTERS` does not exist anywhere
in `demo0_report.py` at this point.

**Command:**

```
$ ./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock tests/test_demo0_report.py
```

**Pytest's verbatim final summary line:**

```
5 failed, 30 passed in 9.80s
```

**Every `FAILED` line, verbatim, at column 1:**

```
FAILED tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused[backslash-traversal]
FAILED tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused[mixed-separator-traversal]
FAILED tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused[mixed-separator-subdirectory-traversal]
FAILED tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused[backslash-inside-citable-dir]
FAILED tests/test_demo0_report.py::test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused
```

Each failure's own assertion line read `Failed: DID NOT RAISE <class
'hayes_verify.demo0_report.Demo0ReportRefusedError'>` -- the unfixed `resolve_citation` split only
on `/` and so never raised for a backslash-shaped or junction-shaped escape.

**The CR-01 tracer's printed line, run once against the unfixed module (this task's first verify
one-liner):**

```
$ ./.venv/Scripts/python.exe -c "import sys,pathlib; from hayes_verify import demo0_report as r; ..."
NOT_REFUSED ['backslash-traversal', 'mixed-separator-traversal', 'mixed-separator-subdirectory-traversal', 'backslash-inside-citable-dir'] CONTROL_RESOLVES True
```

Real (unpiped) exit code: `1`. This is an exact match to this plan's own pre-registered prediction
(§ "Pre-registered ground truth"): all four payloads in `NOT_REFUSED` with `CONTROL_RESOLVES True`.

**Classification.**

| Case | Classification | Reason |
|------|-----------------|--------|
| `[backslash-traversal]` | `RESOLVED_OUTSIDE` | `generated/demo/..\..\schemas\demo0_summary.schema.json#/title` resolved to `schemas/demo0_summary.schema.json#/title`'s value, escaping `generated/demo/` entirely |
| `[mixed-separator-traversal]` | `RESOLVED_OUTSIDE` | same escape, forward slash only before the filename |
| `[mixed-separator-subdirectory-traversal]` | `RESOLVED_OUTSIDE` | same escape via `generated/demo/sub\..\..\..\schemas/...` |
| `test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused` | `RESOLVED_OUTSIDE` | the unfixed resolver read straight through the `generated/demo/link` junction into `generated/demo-sibling/outside.json`, returning `outside-value` instead of refusing |
| `[backslash-inside-citable-dir]` | `RESOLVED_INSIDE_WITH_A_BACKSLASH` | `generated/demo/.\demo_0_summary.json#/DEMO_0_STATUS` resolved `BLOCKED` -- the citation stays inside `generated/demo/`, but only because a backslash happened not to escape it; the new separator rule refuses it on the character alone, whatever the OS would do with it |

**Already green pre-fix (not in the FAILED list, confirmed by their absence above).**
`[empty-path-half]` (`#/DEMO_0_STATUS`) was already refused `CITATION_OUTSIDE_CITABLE_DIR` by the
existing `not path_part.startswith(f"{CITABLE_ARTIFACT_DIR}/")` check (an empty path half never
starts with `generated/demo/`). The three existing parameters
(`docs/demo/x.json#/a`, `generated/demo/../../pyproject.toml#/a`, `generated/other/x.json#/a`)
were already refused under the pre-existing checks; strengthening their assertion to
`match=CITATION_OUTSIDE_CITABLE_DIR` did not change their pass/fail status, only what reason string
is now pinned.

**Reading.** 5 failed, 30 passed -- an exact match to this plan's pre-registered prediction. The
backslash, mixed-separator and junction escapes are proven live, from a real run against the
unfixed resolver, before `CITATION_FORBIDDEN_PATH_CHARACTERS` or
`_citation_resolves_inside_citable_dir` exist anywhere in the module.

**GREEN, after `CITATION_FORBIDDEN_PATH_CHARACTERS` and `_citation_resolves_inside_citable_dir`
were implemented in `src/hayes_verify/demo0_report.py` per the developer's ruling "reject
backslashes; confine the resolved path".**

The CR-01 tracer one-liner, re-run against the fixed module:

```
NOT_REFUSED [] CONTROL_RESOLVES True
```

Real (unpiped) exit code: `0`.

The eleven-node targeted verify (the four citation-confinement tests, the link test, and the
round-trip / claim-resolution pair):

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused" "tests/test_demo0_report.py::test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused" "tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte" "tests/test_demo0_report.py::test_every_report_claim_resolves_to_its_printed_value"
11 passed in 0.63s
```

The whole report file:

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_report.py
35 passed in 1.71s
```

`--collect-only -q tests/test_demo0_report.py` (G-10), before this task's first edit: `29 tests
collected in 0.14s`. After this task's last edit: `35 tests collected in 0.12s` (5 new
`test_a_citation_outside_the_citable_directory_is_refused` parameters plus the new link test, `29
+ 5 + 1 = 35`).
