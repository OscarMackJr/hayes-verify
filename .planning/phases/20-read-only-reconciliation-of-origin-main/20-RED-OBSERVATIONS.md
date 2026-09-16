# Phase 20 -- RED Observations

This file collects RED-first evidence for checks in this phase that assert a behavior before the
code that satisfies it is believed. Sections are appended in the order the underlying work
happened; earlier sections are historical record and are not edited by later ones.

Every command below spells `./.venv/Scripts/python.exe`. A bare `python` here analyses a sibling
worktree that shadows `hayes_verify` on the system interpreter (T-1-28, measured), so a bare-`python`
observation would be evidence about the wrong repository.

## Plan 20-02 Task 1 -- the new guards were RED before they were implemented

**Context.** Task 1 was executed test-first. `tests/test_demo1a_reconciliation_schema.py` and the
appended block of `tests/test_demo1a_reconciliation.py` were written and committed
(`1f7a0f97e7`, `test(20-02)`) before a single line of `src/hayes_verify/demo1a_reconciliation.py`
was touched.

**RED command:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_reconciliation_schema.py tests/test_demo1a_reconciliation.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
15 failed, 60 passed, 1 error in 69.70s (0:01:09)
```

**The two behavioural REDs -- a real code path running and not refusing.** These are the strongest
evidence in this section, because they are not "the attribute does not exist yet": the builder ran
end to end over all 289 rows against a `reuse` judgement it should have refused, and returned a
record instead.

```
>       with pytest.raises(m.ReconciliationRefusedError) as excinfo:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_reconciliation.ReconciliationRefusedError'>
```

observed twice -- once for `test_reuse_is_refused_for_code_with_a_first_party_import` and once for
`test_reuse_is_refused_for_code_that_imports_subprocess`.

**The remaining thirteen failures and the one error** are absent-API REDs on the surface Task 1
creates, each naming the symbol it expected:

```
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'ruling_claim_hits'
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'pinned_blob_maps'
E       TypeError: write_record() got an unexpected keyword argument 'repository_root'
```

plus `python_import_facts` and `derive_authority_blocked`, each reported the same way.

**Disclosure -- the twelve schema negative controls were GREEN from the first run, deliberately.**
`tests/test_demo1a_reconciliation_schema.py` passed 24 of 24 parametrized cases at RED time, because
plan 20-01 already wrote every D20-07 constraint into
`schemas/demo1a_reconciliation_record.schema.json`. Those tests are not a RED-then-GREEN cycle and
are not claimed as one: they are the negative controls CLAUDE.md requires beside a structural
constraint -- the proof that a constraint already in the tree actually *fires*, which nothing before
this plan established. Their non-vacuity rests on two legs in the same file:
`test_the_unmutated_committed_record_validates` (the schema does not reject everything) and the
accept-leg inside `test_the_fifth_state_cannot_be_judged_as_a_technical_state` (the same slot
accepts all four judgeable states). No schema byte was changed by this plan, which is why the
committed record's bytes are unchanged by it.

## Plan 20-02 Task 1 -- the ruling-claim sweep is non-vacuous (CLAUDE.md, T-20-19)

**Context.** `ruling_claim_hits` returning `[]` for the committed record is the claim that no
agent-authored text in it asserts a developer ruling. That claim is worth nothing unless the sweep
has been observed firing on a real violation. Run uncaught, outside pytest, before the pytest
assertion was trusted.

**RED command:**

```
./.venv/Scripts/python.exe -c "import json, hayes_verify.demo1a_reconciliation as m; d=json.load(open('docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json',encoding='utf-8')); print('HITS', m.ruling_claim_hits(d)); d['rows'][[r['judgement'] is not None for r in d['rows']].index(True)]['judgement']['rationale'] += ' approved by the developer'; print('INJECTED', len(m.ruling_claim_hits(d)))"
```

**Output, verbatim:**

```
HITS []
INJECTED 1
```

**Reading.** The clean, committed record produces zero hits -- the positive control that the sweep
is not firing on everything. Injecting the single phrase `approved by the developer` into a real
judgement's rationale produces exactly one hit. The sweep can fail, and it does not fail on the
record as written.

## Plan 20-02 Task 1 -- the first-party reuse refusal fires (D20-04, D20-11, T-20-17)

**Context.** `judgement_consistency_refusals` claims that a `reuse` judgement of a `.py` origin blob
carrying a first-party import is refused. Run uncaught against the behaviour case's own tmp slice --
a slice written under the interpreter's temporary directory, never inside this repository.

**RED command:**

```
./.venv/Scripts/python.exe -c "
import json, pathlib, tempfile
import hayes_verify.demo1a_reconciliation as m
d = pathlib.Path(tempfile.mkdtemp())
(d / 'red.json').write_text(json.dumps({'schema_version': '1.0.0', 'slice': 'red', 'judgements': [{'path': 'tests/test_aa4_live_evaluator.py', 'technical_state': 'reuse', 'rationale': 'A rationale long enough to satisfy the schema forty-character floor.', 'charter_clause': 'deterministic-collectors-and-evaluators', 'charter_relation': 'serves', 'depends_on_unheld_authority': False, 'authority_dependency_reason': None, 'citations': [{'role': 'classified-artifact', 'commit': 'ee9aa255451591e1e64c611b2ffbcb6e60e43ede', 'path': 'tests/test_aa4_live_evaluator.py', 'blob': 'a4814dc186579b7b6bf279aa7f6d91c924d108ac'}]}]}), encoding='utf-8')
m.build_record(repository_root=pathlib.Path('.'), judgements_dir=d)
print('BUILD_RETURNED_NORMALLY')
"
```

**Output, verbatim:**

```
Traceback (most recent call last):
  File "<string>", line 6, in <module>
  File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_reconciliation.py", line 704, in build_record
    raise ReconciliationRefusedError(
hayes_verify.demo1a_reconciliation.ReconciliationRefusedError: JUDGEMENT_CONTRADICTS_ORIGIN_BLOB: REUSE_REQUIRES_IMPORT_REWRITE: tests/test_aa4_live_evaluator.py
```

Exit code `1`, and `BUILD_RETURNED_NORMALLY` was never printed.

**Reading.** The refusal names its code and its path, and it reaches the caller rather than being
swallowed. The same slice under the unmutated builder before this task's implementation returned a
record with `final_state: reuse` -- that is the `DID NOT RAISE` pair in the first section above. The
non-vacuity leg on the other side is
`tests/test_demo1a_reconciliation.py::test_reuse_stays_available_for_code_with_neither_import`,
which proves the refusal is not simply refusing every `reuse` judgement.

## Disclosure -- `gsd_run check tdd-red-evidence` cannot classify a pytest run

Carried forward from plan 20-01's own disclosure, and re-confirmed here rather than assumed. The
gate parses its `output` field as `node --test` TAP (`^# tests (\d+)`, `^not ok \d+ - (.+)$`);
pytest emits none of those tokens, so a perfectly valid pytest RED returns `INVALID_RED` /
`zero_tests_discovered`. It also expects camelCase record keys (`command`, `exitCode`,
`targetTest`) that `tdd.md` does not document.

**What was not done.** No TAP lines were synthesized into an evidence record. Hand-writing
`not ok 1 - <test name>` would fabricate exactly the artifact the gate exists to verify, and would
turn its verdict green on invented evidence. The real RED is recorded above instead, read from
pytest's own summary line and from two uncaught interpreter runs.
