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
