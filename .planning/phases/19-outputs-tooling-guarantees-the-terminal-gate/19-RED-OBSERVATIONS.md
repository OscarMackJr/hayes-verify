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
