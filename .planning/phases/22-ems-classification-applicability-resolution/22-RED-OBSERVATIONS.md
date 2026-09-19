# Phase 22 -- RED Observations

This file collects RED-first evidence for negative controls in this phase: a check asserted before
the code or condition it defends against is believed to actually catch what it claims to catch.
Sections are appended in the order the underlying work happened; earlier sections are historical
record and are not edited by later ones. The orchestrator audits this file by removed-line count,
which must always be zero.

Every command below spells `./.venv/Scripts/python.exe`. A bare `python` here analyses a sibling
worktree that shadows `hayes_verify` on the system interpreter (T-1-28, measured), so a bare-`python`
observation would be evidence about the wrong repository.

## 22-01 Task 1 -- D22-08's vacuity control, observed against an input-ignoring stub

**Context.** `src/hayes_verify/demo1a_applicability_resolution.py` was temporarily replaced, on
disk and never committed, with a stub whose `resolve_control_applicability` returned a hardcoded
`APPLICABILITY_UNRESOLVED` / `EMS_NOT_APPLICABLE_RULE_ABSENT` record identical to the real pinned
commit's honest answer, ignoring every argument entirely -- exactly the vacuity D22-08's synthetic
reachability fixture exists to catch: a resolver that ignores its input would otherwise pass every
test written against the real EMS data, since the honest answer there is always unresolved. The
committed test module, `tests/test_demo1a_applicability_resolution.py`, was run against that stub
unmodified.

**RED command (2026-09-18):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
10 failed, 2 passed in 6.29s
```

The two tests that passed were `test_the_real_pinned_commit_resolves_every_leg_unresolved_for_the_
first_control` and `test_the_citation_validates_against_the_shipped_applicability_rule_citation_
definition` -- the real-data-only legs, which the stub's hardcoded record happened to satisfy
because the honest real-pin answer and the stub's constant are identical. Both D22-08 synthetic
reachability legs and the delegation proof failed, which is the evidence this control exists to
produce.

**One failing assertion, verbatim** (`test_the_resolver_delegates_classification_rather_than_
re_deriving_it` -- the delegation proof, ROADMAP criterion 1's load-bearing leg):

```
    monkeypatch.setattr(classifier_module, "classify_source", _always_candidate)

    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
>   assert got["code"] == r.EMS_SOURCE_REFUSED_AS_AUTHORITY
E   AssertionError: assert 'EMS_NOT_APPL...E_RULE_ABSENT' == 'EMS_SOURCE_R..._AS_AUTHORITY'
E
E     - EMS_SOURCE_REFUSED_AS_AUTHORITY
E     + EMS_NOT_APPLICABLE_RULE_ABSENT

tests\test_demo1a_applicability_resolution.py:319: AssertionError
```

A resolver that ignored its input could never be told apart from a correct one by this delegation
proof -- and, before this run, it was not: this is the RED observation that closes that gap. The
full failing test list from the same run:

```
FAILED tests/test_demo1a_applicability_resolution.py::test_a_synthetic_rule_reaches_not_applicable
FAILED tests/test_demo1a_applicability_resolution.py::test_a_synthetic_rule_reaches_applicable
FAILED tests/test_demo1a_applicability_resolution.py::test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable[explicit_unknown]
FAILED tests/test_demo1a_applicability_resolution.py::test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable[absent_field]
FAILED tests/test_demo1a_applicability_resolution.py::test_a_source_absent_from_the_pinned_tree_is_refused_with_no_citation
FAILED tests/test_demo1a_applicability_resolution.py::test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing[short_sha]
FAILED tests/test_demo1a_applicability_resolution.py::test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing[upper_case_sha]
FAILED tests/test_demo1a_applicability_resolution.py::test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing[branch_name]
FAILED tests/test_demo1a_applicability_resolution.py::test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing[unconfirmed_root]
FAILED tests/test_demo1a_applicability_resolution.py::test_the_resolver_delegates_classification_rather_than_re_deriving_it
```

After this RED run was captured, the stub was discarded (never committed) and the real
implementation was restored; `tests/test_demo1a_applicability_resolution.py` then passed in full
(12 passed) before the Task 1 commit.

## 22-01 Task 2 -- the pin-equality and import-closure checks, observed firing on in-memory perturbations

**Context.** Both of Task 2's new negative controls assert that a checker fires correctly on a bad
input, so their own RED evidence is the checker demonstrably firing against an in-memory
perturbation -- neither leg edits a committed file, and no hand-revert is needed.

**RED leg 1 (2026-09-18) -- the pin-equality comparison, run against a one-character-perturbed
copy of the ruling record's own pin:**

```
./.venv/Scripts/python.exe -c "
import re
from pathlib import Path
text = Path('.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md').read_text(encoding='utf-8')
match = re.search(r'## D1 .*?\n(.*?)\n## D2', text, re.DOTALL)
section = match.group(1)
candidates = set(re.findall(r'[0-9a-f]{40}', section))
(only,) = candidates
perturbed = only[:-1] + ('0' if only[-1] != '0' else '1')
print('ruling_pin       =', only)
print('perturbed_pin    =', perturbed)
print('perturbed == real:', perturbed == only)
"
```

**Output, verbatim:**

```
ruling_pin       = 62a8955dc28d9458cd1167fad314926e057c31fc
perturbed_pin    = 62a8955dc28d9458cd1167fad314926e057c31f0
perturbed == real: False
```

The comparison reports inequality for the perturbed copy, proving
`test_the_pin_equality_check_is_load_bearing` is load-bearing rather than vacuously true.

**RED leg 2 (2026-09-18) -- the import-closure checker, run against the real module's text with a
synthetic `import subprocess` line prepended in memory:**

```
./.venv/Scripts/python.exe -c "
import ast
from pathlib import Path
source = Path('src/hayes_verify/demo1a_applicability_resolution.py').read_text(encoding='utf-8')

GIT_SURFACE = {
    'hayes_verify.demo1a_git_reader',
    'hayes_verify.demo0_git_reader',
    'hayes_verify.stream_git_object_provider',
}
PERMITTED = 'hayes_verify.demo1a_git_reader'

def import_module_names(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names

def violations(text):
    tree = ast.parse(text)
    imported = import_module_names(tree)
    v = (imported & GIT_SURFACE) - {PERMITTED}
    if 'subprocess' in imported:
        v = v | {'subprocess'}
    return v

clean = violations(source)
print('clean module violations:', clean)
injected = violations('import subprocess\n' + source)
print('injected module violations:', injected)
assert clean == set()
assert 'subprocess' in injected
print('checker fires on injected import: True')
"
```

**Output, verbatim:**

```
clean module violations: set()
injected module violations: {'subprocess'}
checker fires on injected import: True
```

The checker reports zero violations against the real, unmodified module and one violation
(`subprocess`) against the same text with a forbidden import injected, proving
`test_the_import_closure_check_fires_on_an_injected_import` is load-bearing rather than vacuously
true.

After both RED legs were captured, `tests/test_demo1a_applicability_resolution.py` and
`tests/test_demo1a_phase_governance.py` were run together and passed in full (26 passed) before
the Task 2 commit.

## 22-02 Task 1 -- the structural and rule-side refusal codes (committed at d524bec8f5)

**Context and provenance.** This section is written by the resuming 22-02 executor, not by the
executor that ran Task 1. That earlier executor ran Task 1's RED and GREEN, committed d524bec8f5,
and was then killed by the stream watchdog before it wrote this file, so its raw pytest output was
not kept. The counts below were relayed through the orchestrator's dispatch prompt and the
`.planning/STATE.md` `stopped_at` record. This executor did not observe them. **No failing
assertion from that RED run is quoted here, because none was preserved; quoting one reconstructed
after the fact would be fabricated evidence.** This deviation from override 21's "one failing
assertion verbatim" is disclosed in `22-02-SUMMARY.md`.

**RED command (2026-09-18, as run by the Task 1 executor):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py
```

**RED counts, as relayed (not re-observed):** 12 failed, 19 passed, run before the four new codes
and `applicability_refusal` existed. After implementation: 31 passed. Commit d524bec8f5 carries
exactly the module and its test file, and its message records the DEMO-0 regression as 1133 passed
in 1576.73s (0:26:16).

**Which tests failed.** The 12 are the tests Task 1 added: the two
`test_an_unreadable_registry_document_refuses_with_one_citation` parameters, the entry-absent leg,
the four `test_an_unrecognised_rule_shape_refuses_rather_than_guessing` parameters, the
authority-absent leg, and the four `..._is_load_bearing` legs
(31 - 19 = 12). This executor inferred that list from the test file's contents at d524bec8f5, not
from any pytest output. Two facts are consistent with it. First, the module as 22-01 committed it
at 459a4813fc defines none of `applicability_refusal`, `_recognised_rule_when` or
`EMS_SOURCE_DOCUMENT_UNREADABLE`, as `git show 459a4813fc:<module>` measures, so every leg that
names one of them fails. Second, 22-01's own 14 top-level test `def`s collect 18 items, and 18 plus
the schema guard makes 19. `test_no_classification_field_is_added_to_the_target_contract_schema`
passes against both the old and the new module, because it guards a file no task edits.

## 22-02 Task 2 -- the EMS-declared-semantics gate and the default-applicability refusal

**Context.** The Task 2 tests were appended to `tests/test_demo1a_applicability_resolution.py` and
run against the module exactly as d524bec8f5 left it, before any Task 2 production code existed.

**RED command (2026-09-18):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
36 failed, 32 passed in 36.31s
```

The 32 that passed are Task 1's 31 plus `test_the_unperturbed_semantics_fixture_reaches_not_applicable`,
the control confirming that the unperturbed fixture really does resolve. That control passing is
the point: every perturbed leg starts from a document that genuinely reaches `NOT_APPLICABLE`.

**One failing assertion, verbatim** (`test_a_control_default_other_than_unresolved_refuses[not_applicable_token]`):

```
        entry = _with(_synthetic_control(when=_SYN_WHEN), default_applicability_result=default)
        got = _resolve_perturbed(tmp_path, entry=entry)
>       assert got["code"] == r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'hayes_verify.demo1a_applicability_resolution' has no attribute 'EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED'
```

All 36 failures are `AttributeError`s on a code, a predicate or `ems_semantics_problems` that did
not yet exist. An `AttributeError` alone does not show the fall-through these codes close, so the
same pre-implementation module was also probed directly. Each of the four perturbed documents
below was given a resolving rule, a confirmed authority and a matching target classification, and
`applicability_refusal` was called on it. The probe ran from the session scratchpad, never from the
repository:

```
./.venv/Scripts/python.exe <scratchpad>/t2_behavioural_red.py
```

**Output, verbatim:**

```
vocabulary_unresolved_token_dropped -> None
semantics_explicit_rule_flag_false -> None
classification_unknown_is_false -> None
control_default_not_applicable -> None
RESOLUTION_CODES 9
```

`None` means "this entry resolves". Before Task 2, a document could drop the unresolved token from
its vocabulary, set `requires_explicit_controlled_rule` false, declare unknown-is-false, or declare
`NOT_APPLICABLE` as the control's default, and it still resolved to `NOT_APPLICABLE` in every case.
After implementation the file passed in full (68 passed in 37.74s). The real pinned document
returned `ems_semantics_problems(...) == []` with `len(RESOLUTION_CODES) == 13`. The DEMO-0
regression read `1133 passed in 1363.16s (0:22:43)`. Committed at bc2e1a6cf8.

## 22-02 Task 3 -- the capability-control binding and the observed-codes equality gate

**RED leg 1 (2026-09-18): the `ast` binding, run before `CAPABILITY_CONTROL_GATES` existed.**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py
```

**RED summary line, verbatim:**

```
1 failed, 73 passed in 45.18s
```

**Failing assertion, verbatim** (`test_every_declared_capability_control_names_a_gate_that_exists`):

```
E       AttributeError: module 'hayes_verify.demo1a_applicability_resolution' has no attribute 'CAPABILITY_CONTROL_GATES'
```

The other new Task 3 legs passed in this run: the precedence proof, the partition, the
reachability re-exercise and the equality gate. They assert behaviour Task 2 had already built,
and the equality gate's own RED is leg 2.

**RED leg 2 (2026-09-18): the observed-codes equality gate, run against a `RESOLUTION_CODES` with
one deliberately unreachable member appended in memory.** A scratch pytest plugin that lives only
in the session scratchpad rebinds
`r.RESOLUTION_CODES = (*r.RESOLUTION_CODES, "EMS_DELIBERATELY_UNREACHABLE_CODE")` at load time.
No committed file was edited and no hand-revert was needed.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p t3_red_widen_plugin tests/test_demo1a_applicability_resolution.py \
    -k test_every_declared_resolution_code_is_observed_by_a_named_leg
```

**RED summary line, verbatim:**

```
1 failed, 73 deselected in 7.40s
```

**Failing assertion, verbatim:**

```
>       assert _observed_code_gate_problems(r.RESOLUTION_CODES, observed) == {
            "declared_but_never_observed": [],
            "observed_but_undeclared": [],
        }
E       AssertionError: assert {'declared_bu...declared': []} == {'declared_bu...declared': []}
E         
E         Omitting 1 identical items, use -vv to show
E         Differing items:
E         {'declared_but_never_observed': ['EMS_DELIBERATELY_UNREACHABLE_CODE']} != {'declared_but_never_observed': []}
```

The gate names the unreachable member exactly. After `CAPABILITY_CONTROL_GATES` was added, the
file passed in full with no plugin (74 passed in 40.69s).

## 22-03 Task 1 -- the eighty-control sweep and its varying-field witness

**RED (2026-09-18): the Task 1 tests, run against a constant-authority sweep.** The tests were
written before `resolve_every_control` existed. A scratch pytest plugin that lives only in the
session scratchpad installs a `resolve_every_control` in memory. It reads the pinned document once
and returns eighty records. Each record carries the entry's own `control_id` and
`unresolved_reason`, and every record carries the first entry's
`required_non_repository_authority`. So the sweep ignores each control's own authority field. No
committed file was edited and no hand-revert was needed.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p t1_red_constant_sweep_plugin tests/test_demo1a_applicability_resolution.py \
    -k "eighty or authority_distribution or unresolved_reason_verbatim or \
single_control_entry_point_agree or walks_the_tree_once"
```

**RED summary line, verbatim:**

```
2 failed, 4 passed, 74 deselected in 10.28s
```

**Failing assertion, verbatim** (`test_the_eighty_resolutions_carry_the_measured_authority_distribution`):

```
>       assert len(distinct) > 1, distinct
E       AssertionError: {'ORGANIZATION'}
E       assert 1 > 1
E        +  where 1 = len({'ORGANIZATION'})
```

**The contrast is the evidence.** In the same run,
`test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable` **passed**:
the uniform-applicability assertion cannot tell the constant sweep from a real one. Only the
distribution assertion **failed**. That is why the authority distribution is the non-vacuity
witness over the real data. The uniform unresolved result alone proves nothing about whether each
entry was read.

The second failure, `test_the_sweep_and_the_single_control_entry_point_agree`, also exposed a
defect in 22-01's single-control entry point:

```
E             Differing items:
E             {'ems_required_non_repository_authority': None} != {'ems_required_non_repository_authority': 'ORGANIZATION'}
```

`resolve_control_applicability` filled `ems_required_non_repository_authority` from the entry's
`not_applicable_authority`, which is `null` for all 80 entries. It did not use
`required_non_repository_authority`. Task 1 corrected this: both entry points now share
`_resolve_from_document`, which reads `required_non_repository_authority`. The load-bearing leg
and the walk-count spy passed against the stub. The stub was uniform too, and it also made one
walk and one read. Their own firing is shown in GREEN: the load-bearing leg asserts that the
neutralised real sweep is reported.

GREEN, single file: `80 passed in 62.26s (0:01:02)`.

## 22-03 Task 2 -- the planted-removal leg and the independent blob re-resolution

**RED leg 1 (2026-09-18): an `uncited_resolutions` that returns an empty tuple unconditionally.**
A scratch plugin installs it in memory. At this point `SOURCE_READ_CODES` and
`SOURCE_UNREAD_CODES` did not yet exist.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p t2_red_empty_uncited_plugin tests/test_demo1a_applicability_resolution.py \
    -k "exactly_one_citation or validates_against_the_shipped_definition or \
independent_tree_walk or citation_removed or never_read or uncited_partition"
```

**RED summary line, verbatim:**

```
2 failed, 4 passed, 80 deselected in 7.85s
```

**Failing assertion, verbatim** (`test_a_resolution_with_its_citation_removed_is_reported_uncited`):

```
>       assert [record["control_id"] for record in reported] == ["EMS-CTRL-018"]
E       AssertionError: assert [] == ['EMS-CTRL-018']
E         
E         Right contains one more item: 'EMS-CTRL-018'
```

The other failure was `test_the_uncited_partition_is_derived_from_the_declared_code_tuple`, with
`AttributeError: ... has no attribute 'SOURCE_READ_CODES'`.

**RED leg 2 (2026-09-18): the independent re-resolution leg.** This leg never consults
`uncited_resolutions`. So the plan's wording, that both legs fail against the empty-tuple stub,
cannot hold for it, and in leg 1 it passed. Its own RED uses a second scratch plugin instead. The
plugin wraps the real `resolve_every_control` in memory and rewrites every citation's `blob` to the
blob of a different path at the same commit:
`schemas/archive_assessment_applicability_authority.schema.json`.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p t2_red_wrong_blob_plugin tests/test_demo1a_applicability_resolution.py -k "<same -k>"
```

**RED summary line, verbatim:**

```
5 failed, 1 passed, 80 deselected in 8.64s
```

**Failing assertion, verbatim** (`test_the_citation_blob_is_confirmed_by_an_independent_tree_walk`):

```
>               assert citation["blob"] == independent_blob, record["control_id"]
E               AssertionError: EMS-CTRL-001
E               assert '968fcba099e8...6138f494b700c' == '26197f68f4d6...e1bc7389dc99b'
```

The one test that passed in leg 2 was `test_every_citation_validates_against_the_shipped_definition`.
A wrong blob is still a well-formed 40-hex id, so shape validation alone cannot catch a citation
that names the wrong blob. The independent walk can. The other three failures in leg 2 were
`AttributeError`s for the not-yet-written `uncited_resolutions` and partition constants.

GREEN, single file: `86 passed in 64.58s (0:01:04)`.

## 22-03 Task 3 -- the control catalog is never read as applicability authority

**RED (2026-09-18): the catalog-never-read control, run against a catalog-reading variant.** A
scratch plugin sets `EMS_CONTROL_CATALOG_PATH` in memory. It then wraps the real
`resolve_every_control` so that the wrapper also reads the catalog blob through
`read_blob_bytes` and appends a citation for it to every record. No committed file was edited and
no hand-revert was needed.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p t3_red_catalog_reading_plugin tests/test_demo1a_applicability_resolution.py \
    -k "catalog or turn_the_resolver_constant"
```

**RED summary line, verbatim:**

```
2 failed, 2 passed, 86 deselected in 18.76s
```

**Failing assertion, verbatim** (`test_the_control_catalog_is_never_read_as_applicability_authority`):

```
>       assert _catalog_behaviour_problems(monkeypatch) == []
E       AssertionError: assert ['EMS-CTRL-00...catalog', ...] == []
E         
E         Left contains 81 more items, first extra item: 'EMS-CTRL-001 cites the catalog'
```

That is 80 catalog citations plus one catalog blob read. The behavioural half reported the
variant. The `ast` half is asserted second and never ran in this test.
`test_the_catalog_read_ban_is_load_bearing` also failed, but only because the committed module did
not yet define the constant that the `ast` half checks:
`AssertionError: the catalog constant is not defined exactly once`.
`test_the_declared_catalog_lineage_is_recorded_as_measured` and
`test_the_population_work_did_not_turn_the_resolver_constant` passed. They are a measurement and
the D22-08 re-exercise, and neither depends on the constant being absent.

**Measured lineage (2026-09-18, reproduced by this executor through `demo1a_git_reader` alone).**
17 commits are reachable from the pin, and exactly one distinct catalog blob appears among them:
`03c9faa44af37860fe268a74bcb4468e8bfd34c4`, present in 14 of the 17. It is 31763 bytes, with
sha256 `12bb1a9d2476e4b0208ff51f9296f51462395f01af8d0543ad3c7eae9f039477` both raw and
LF-normalised. The declared digest `edd9b7c346159201f6d1444d69f439882cb771b4f576ed97969d90c1a4ccdaa7`
matches no catalog blob in that ancestry. This is recorded, not repaired.

## 22-04 Task 1 -- test_no_phase_twenty_two_document_invokes_a_bare_python, observed firing on an in-memory injection

**Date:** 2026-09-18 (21:55 UTC).

**The deliberately incomplete state.** `tests/test_demo1a_phase22_governance.py` was written, then
run with a scratchpad plugin that patched `pathlib.Path.read_text` so that reading `22-CONTEXT.md`
returned its real text plus one appended unbound-interpreter line (the interpreter's bare name, the
module flag, the test runner and `-q tests`). The injection lived in memory only. No committed
document was edited, and no hand-revert was needed.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p p4_red_inject_plugin tests/test_demo1a_phase22_governance.py -k "invokes_a_bare_python"
```

**RED summary line, verbatim:**

```
1 failed, 5 deselected in 0.13s
```

**Failing assertion, verbatim except for one elision.** The offending text of the injected line is
replaced here by `<injected line>`. Quoting it contiguously would make this record trip the very
sweep it documents, because this file is inside that sweep:

```
>       assert offenders == [], "unbound interpreter invocation(s) found:\n" + "\n".join(offenders)
E       AssertionError: unbound interpreter invocation(s) found:
E         22-CONTEXT.md:242: <injected line>
E       assert ['22-CONTEXT....est -q tests'] == []
```

The sweep reported the injected line at its line number (242, one past the real document's last
line). Without the plugin, the same file ran `6 passed`.

## 22-04 Task 2 -- the origin/main record equality test, observed failing on a record missing one row

**Date:** 2026-09-18 (21:59 UTC).

**The deliberately incomplete state.** `22-ORIGIN-MAIN-ROWS.md` was first written with five of the
six rows. The row for `tests/test_onboarding_classification.py` was deliberately omitted. The five
new tests were then run against it.

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py -k "origin_main or phase_closes"
```

**RED summary line, verbatim:**

```
4 failed, 1 passed, 90 deselected in 3.53s
```

**Failing assertion, verbatim** (`test_the_origin_main_record_names_every_classification_and_applicability_row`):

```
>       assert set(_recorded_rows(record_text)) == set(family)
E       AssertionError: assert {'onboarding_...icability.py'} == {'onboarding_...ification.py'}
E         
E         Extra items in the right set:
E         'tests/test_onboarding_classification.py'
```

The equality check named the omitted path. The other three failures had the same cause.
`test_the_origin_main_record_equality_check_fires_on_an_omitted_row` reported
`Left contains one more item: 'omitted from the record: tests/test_onboarding_classification.py'`,
because it found two omissions where one was expected.
`test_every_recorded_origin_main_row_carries_a_non_empty_reason` and
`test_no_shipped_demo1a_module_draws_on_an_origin_main_row` each failed `assert 5 == 6` on the
count. `test_the_phase_closes_with_both_resolving_branches_still_reachable` passed. It is the
D22-08 re-exercise and does not read the record. The missing row was then written, and the same
command ran green.

## 22-05 Task 1 -- CR-03, CR-04 and CR-05 reproduced through the real module

**RED run (2026-09-18), against the committed module at `16c9a3431e`, before any production edit.**
The six new tests of 22-05-PLAN.md section B were appended to
`tests/test_demo1a_applicability_resolution.py` and selected with `-k`; the module was untouched. No
new code or constant was referenced outside a test body, so collection succeeded for every item.

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py -k "test_duplicate_control_ids_refuse_as_\
ambiguous_in_both_entry_points or test_the_review_malformed_entries_reproduction_refuses_as_\
malformed or test_every_malformed_element_kind_refuses_as_malformed or test_a_requested_\
control_id_that_is_not_a_non_empty_string_raises or test_a_sweep_with_no_enumerable_population_\
returns_one_cited_refusal or test_a_sweep_over_a_refused_source_returns_one_uncited_refusal"
```

(The `-k` expression is wrapped here for width; it was one line when run.)

**RED summary line, verbatim** -- the pre-registered figure was 35 failed, and it matched:

```
35 failed, 95 deselected in 28.17s
```

**CR-03, the wrong answer, verbatim** (`test_duplicate_control_ids_refuse_as_ambiguous_in_both_entry_points[a_then_b]`,
the orchestrator's reproduction -- the rule-absent second `SYN-1` entry reported with the first
entry's `RESOLVED_NOT_APPLICABLE` where `EMS_CONTROL_ENTRY_AMBIGUOUS` was expected):

```
>           assert record["applicability"] == r.APPLICABILITY_UNRESOLVED, record["code"]
E           AssertionError: RESOLVED_NOT_APPLICABLE
E           assert 'NOT_APPLICABLE' == 'APPLICABILITY_UNRESOLVED'
```

`a_then_c` and `three_copies` failed on the same assertion with the same message. `b_then_a` and
`non_adjacent` are the wrong-*reason* items: the committed module refused every duplicated record
with the first entry's `EMS_NOT_APPLICABLE_RULE_ABSENT` (fail-closed, but hiding the resolving
entry), so they failed on the new code's absence:

```
E           AttributeError: module 'hayes_verify.demo1a_applicability_resolution' has no attribute 'EMS_CONTROL_ENTRY_AMBIGUOUS'. Did you mean: 'EMS_CONTROL_ENTRY_ABSENT'?
```

**CR-04, the wrong answer, verbatim** (`test_the_review_malformed_entries_reproduction_refuses_as_malformed`,
the orchestrator's four elements -- `RESOLVED_NOT_APPLICABLE` under `control_id` `None`, which the
preceding assertion had already confirmed, where `EMS_CONTROL_ENTRY_MALFORMED` was expected):

```
>           assert record["applicability"] == r.APPLICABILITY_UNRESOLVED, (position, record["code"])
E           AssertionError: (0, 'RESOLVED_NOT_APPLICABLE')
E           assert 'NOT_APPLICABLE' == 'APPLICABILITY_UNRESOLVED'
```

`test_every_malformed_element_kind_refuses_as_malformed` failed on its whole-list comparison; the
first row reads `('string_garbage', None, 'APPLICABILITY_UNRESOLVED',
'EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED')`, because in that document the first id-less
mapping is the bare `{}`, which carries no default -- the fail-closed-for-the-wrong-reason outcome
the plan's scope measured. The requested-id reproduction, seven items, each reported what the
committed module did instead of raising:

```
E           Failed: requested None resolved to RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE instead of raising
E           Failed: requested '' resolved to EMS_CONTROL_ENTRY_ABSENT / APPLICABILITY_UNRESOLVED instead of raising
E           Failed: requested 1 resolved to RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE instead of raising
E           Failed: requested True resolved to RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE instead of raising
E           Failed: requested 1.0 resolved to RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE instead of raising
E           Failed: requested ['x'] resolved to EMS_CONTROL_ENTRY_ABSENT / APPLICABILITY_UNRESOLVED instead of raising
E           Failed: requested {} resolved to EMS_CONTROL_ENTRY_ABSENT / APPLICABILITY_UNRESOLVED instead of raising
```

**CR-05, the wrong answer, verbatim** (`test_a_sweep_with_no_enumerable_population_returns_one_cited_refusal[unparseable]`,
one of the orchestrator's four -- `()` where a one-record tuple was expected):

```
>       assert len(swept) == 1, swept
E       AssertionError: ()
E       assert 0 == 1
E        +  where 0 = len(())
```

All twenty admitted shapes, and `test_a_sweep_over_a_refused_source_returns_one_uncited_refusal`,
failed with the same `AssertionError: ()`. Item tally: 5 duplicate layouts, 1 reproduction, 1
nineteen-kind document, 7 requested ids, 20 admitted shapes and 1 refused source -- 35.

**GREEN, after the module edit** (same file, no `-k`, backgrounded): `130 passed in 103.00s
(0:01:43)`, the pre-registered 95 plus 35. Committed at `d76f3f8067`.

## 22-05 Task 2 -- the four load-bearing legs, each observed failing against an input-ignoring stub and against its neutralised check

**RED runs (2026-09-18), against the committed module at `d76f3f8067`.** Eight scratch pytest
plugins, generated into the session scratchpad and never into the repository, each rebinding one
module attribute at load time, per the 22-02 Task 3 and 22-03 Task 1 precedent. No committed file
was edited to observe these, and no hand-revert was needed. Each stub plugin rebinds the entry point
its leg exercises to an input-ignoring function returning what the real module returns for the
leg's input; each neutralise plugin rebinds the leg's predicate to its neutralised form.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p <plugin> tests/test_demo1a_applicability_resolution.py -k <leg>
```

| Leg | Plugin (mode) | Summary line, verbatim |
|-----|---------------|------------------------|
| `test_the_control_entry_well_formedness_check_is_load_bearing` | `g5_stub_wellformed` (stub) | `1 failed, 133 deselected in 1.07s` |
| `test_the_control_entry_well_formedness_check_is_load_bearing` | `g5_neutral_wellformed` (neutralise) | `1 failed, 133 deselected in 0.68s` |
| `test_the_control_id_sharing_check_is_load_bearing` | `g5_stub_shared` (stub) | `1 failed, 133 deselected in 0.49s` |
| `test_the_control_id_sharing_check_is_load_bearing` | `g5_neutral_shared` (neutralise) | `1 failed, 133 deselected in 0.71s` |
| `test_the_requested_control_id_precondition_is_load_bearing` | `g5_stub_precondition` (stub) | `1 failed, 133 deselected in 0.50s` |
| `test_the_requested_control_id_precondition_is_load_bearing` | `g5_neutral_precondition` (neutralise) | `1 failed, 133 deselected in 1.27s` |
| `test_the_population_refusal_is_load_bearing` | `g5_stub_population` (stub) | `1 failed, 133 deselected in 0.52s` |
| `test_the_population_refusal_is_load_bearing` | `g5_neutral_population` (neutralise) | `1 failed, 133 deselected in 0.69s` |

Eight runs, eight failures. The stubs: `resolve_every_control` returning a constant one-record
tuple for the well-formedness and population legs, a constant two-record tuple for the sharing leg
(the real answer for that leg's `[A, B]` input is two records), and `resolve_control_applicability`
raising `ApplicabilityPreconditionError` unconditionally for the precondition leg.

**One failing assertion per mode, verbatim.** Stub mode, the sharing leg -- the stub passes the
real half and the neutralised half then sees the same constant:

```
>       assert neutralised == [
E       AssertionError: assert [('SYN-1', 'E...Y_AMBIGUOUS')] == [('SYN-1', 'R...RULE_ABSENT')]
E         
E         At index 0 diff: ('SYN-1', 'EMS_CONTROL_ENTRY_AMBIGUOUS') != ('SYN-1', 'RESOLVED_NOT_APPLICABLE')
```

Neutralise mode, the well-formedness leg -- the real half already gives the wrong answer:

```
>       assert real == [(None, r.EMS_CONTROL_ENTRY_MALFORMED)]
E       AssertionError: assert [(None, 'RESO..._APPLICABLE')] == [(None, 'EMS_...Y_MALFORMED')]
E         
E         At index 0 diff: (None, 'RESOLVED_NOT_APPLICABLE') != (None, 'EMS_CONTROL_ENTRY_MALFORMED')
```

The other six failed at the analogous assertion: the precondition stub raised again in the
neutralised half (`ApplicabilityPreconditionError: control_id stub always raises`), the precondition
neutralisation gave `Failed: DID NOT RAISE`, the population stub's constant record was not `()`, the
population neutralisation's real half was `[]`, and the sharing neutralisation's real half began
`('SYN-1', 'RESOLVED_NOT_APPLICABLE')`. Without any plugin the four legs pass: `4 passed, 130
deselected in 5.67s`.

## 22-06 Task 1 -- CR-01, CR-02, WR-01 and WR-07 reproduced through the real module

**RED run (2026-09-18), against the committed module at `67d61b89fc`, before any production edit.**
Section B of 22-06-PLAN.md was appended to `tests/test_demo1a_applicability_resolution.py`, and
`fields` was added to `_valid_document` and `_VALID_CLASSIFICATION_VOCABULARY`. The committed
module ignores both. Nothing else was changed yet. The new code
`EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` was referenced only inside a test body, and
`_SYN_AUTHORITY` did not exist yet, so collection succeeded for every item (override 26). The
selection was confirmed first with `--collect-only`: `21/155 tests collected (134 deselected)`.

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py -k "test_an_unrecognised_not_applicable_\
authority_refuses or extra_key or test_a_rule_naming_an_unknown_state_or_an_undeclared_field_\
is_unrecognised or extra_flag or fields_absent or fields_empty or fields_not_a_list or \
field_name_empty or field_name_unstripped or field_names_duplicated"
```

(The `-k` expression is wrapped here for width. It was one line when run.)

**RED summary line, verbatim.** The pre-registered figure was 21 failed, and it matched:

```
21 failed, 134 deselected in 17.21s
```

Item tally: 3 authority targets, 7 rule shapes, 4 `when` cases and 7 vocabulary cases, 21 in all.

**CR-01, the wrong answer, verbatim.** The first item is
`test_an_unrecognised_not_applicable_authority_refuses[known_and_matching]`. Every one of the 26
values resolved `RESOLVED_NOT_APPLICABLE`. That includes the string `"null"`, 22-REVIEW.md's own
reproduction:

```
>       assert answered == [], answered
E       AssertionError: [('', 'RESOLVED_NOT_APPLICABLE'), (False, 'RESOLVED_NOT_APPLICABLE'), (0, 'RESOLVED_NOT_APPLICABLE'), ([], 'RESOLVED_NOT_APPLICABLE'), ({}, 'RESOLVED_NOT_APPLICABLE'), ('null', 'RESOLVED_NOT_APPLICABLE'), ...]
E       assert [('', 'RESOLV...ICABLE'), ...] == []
E         
E         Left contains 26 more items, first extra item: ('', 'RESOLVED_NOT_APPLICABLE')
```

The second item is `[known_and_mismatching]`. All 26 values resolved `RESOLVED_APPLICABLE`,
`false` among them, so a rule was *applied* with no authority:

```
>       assert answered == [], answered
E       AssertionError: [('', 'RESOLVED_APPLICABLE'), (False, 'RESOLVED_APPLICABLE'), (0, 'RESOLVED_APPLICABLE'), ([], 'RESOLVED_APPLICABLE'), ({}, 'RESOLVED_APPLICABLE'), ('null', 'RESOLVED_APPLICABLE'), ...]
E       assert [('', 'RESOLV...ICABLE'), ...] == []
E         
E         Left contains 26 more items, first extra item: ('', 'RESOLVED_APPLICABLE')
```

`[unknown_fact]` is the one wrong-*reason* item. Every record was already unresolved, refused
`TARGET_CLASSIFICATION_UNKNOWN`, so it passed the first assertion. It then failed on the new
code's absence, because the authority gate must come before the target check:

```
E       AttributeError: module 'hayes_verify.demo1a_applicability_resolution' has no attribute 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED'
```

**CR-02, the wrong answer, verbatim.** The item is
`test_an_unrecognised_rule_shape_refuses_rather_than_guessing[extra_keys_unless_and_match]`, the
review's reproduction: the recognised `rule_kind` and `_SYN_WHEN`, plus
`unless: {contains_customer_data: KNOWN_TRUE}` and `match: any`. The rule resolved with both
extra keys dropped:

```
>       assert got["code"] == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
E       AssertionError: assert 'RESOLVED_NOT_APPLICABLE' == 'EMS_NOT_APPL..._UNRECOGNISED'
E         
E         - EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
E         + RESOLVED_NOT_APPLICABLE
```

The other six extra-key variants failed on the same assertion with the same `+
RESOLVED_NOT_APPLICABLE`: `extra_key_unless`, `extra_key_match_any`, `extra_key_negate`,
`extra_key_empty_name`, `extra_key_null_valued` and `extra_key_when_v2`.

**WR-01, the wrong answer, verbatim.** The item is
`test_a_rule_naming_an_unknown_state_or_an_undeclared_field_is_unrecognised[when_unknown_state]`.
The rule `{"production": "UNKNOWN"}` can never match, and under a `KNOWN_TRUE` target it resolved
`APPLICABLE`:

```
>       assert got["applicability"] == r.APPLICABILITY_UNRESOLVED, got["code"]
E       AssertionError: RESOLVED_APPLICABLE
E       assert 'APPLICABLE' == 'APPLICABILITY_UNRESOLVED'
```

`when_empty_field_name`, `when_unstripped_field_name` and `when_undeclared_field` failed on the
same assertion with `AssertionError: RESOLVED_NOT_APPLICABLE`. Each target supplied exactly the
named key as `KNOWN_FALSE`.

**WR-07, the wrong answer, verbatim.** The item is
`test_an_unrecognised_classification_vocabulary_refuses[extra_flag]`, the review's
`unknown_is_false_for: ["production"]`:

```
>       assert got["code"] == r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED
E       AssertionError: assert 'RESOLVED_NOT_APPLICABLE' == 'EMS_CLASSIFI..._UNRECOGNISED'
E         
E         - EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED
E         + RESOLVED_NOT_APPLICABLE
```

`fields_absent`, `fields_empty`, `fields_not_a_list`, `field_name_empty`, `field_name_unstripped`
and `field_names_duplicated` failed the same way.

**Correction to T-22-17.** T-22-17's Mitigation Plan cell in 22-02-PLAN.md says that rule
recognition "admits exactly one mapping shape and refuses everything else". At HEAD `bc9ae13ff4`
that was false, and it was still false at `67d61b89fc`, where this RED ran. The review's
`unless`/`match` rule resolved `RESOLVED_NOT_APPLICABLE`, as quoted above under CR-02. That cell's
enforcement claim is superseded by 22-06-PLAN.md's T-22-63 row. The enforcing checks are now the
seven extra-key cases of `::test_an_unrecognised_rule_shape_refuses_rather_than_guessing` and
`::test_the_rule_key_set_check_is_load_bearing`. 22-02-PLAN.md is not edited. This paragraph is
the correction.

**GREEN, after the module edit.** This is the same file with no `-k`, backgrounded:
`155 passed in 124.27s (0:02:04)`, which is the 134 at plan start plus the 21 new items. The
code-index check printed `(16, 16, 11, 12, 13, True, True)` and `EXIT=0`. Committed at
`e9494265aa`.

## 22-06 Task 2 -- seven legs and the provenance guard

**RED runs (2026-09-18), against the committed module at `e9494265aa`.** Thirteen scratch pytest
plugins were generated into the session scratchpad, never into the repository. Each one rebinds a
single module attribute at load time, following the 22-05 Task 2 precedent. No committed file was
edited to observe them, and no hand-revert was needed. Each stub plugin rebinds
`applicability_refusal` to an input-ignoring function that always returns the real module's answer
for its leg's input. Each neutralise plugin rebinds the leg's predicate to always pass. The
provenance plugin rebinds `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` to
`NOT_APPLICABLE_AUTHORITY_V1`, which has no `HAYES_HYPOTHETICAL_` prefix.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p <plugin> tests/test_demo1a_applicability_resolution.py -k <leg>
```

| Leg | Plugin (mode) | Summary line, verbatim |
|-----|---------------|------------------------|
| `test_the_not_applicable_authority_recognition_check_is_load_bearing` | `g6_stub_authority` (stub) | `1 failed, 161 deselected in 0.22s` |
| `test_the_not_applicable_authority_recognition_check_is_load_bearing` | `g6_neutral_authority` (neutralise) | `1 failed, 161 deselected in 0.22s` |
| `test_the_rule_key_set_check_is_load_bearing` | `g6_stub_rulekeys` (stub) | `1 failed, 161 deselected in 0.49s` |
| `test_the_rule_key_set_check_is_load_bearing` | `g6_neutral_rulekeys` (neutralise) | `1 failed, 161 deselected in 0.26s` |
| `test_the_known_state_check_on_a_rule_is_load_bearing` | `g6_stub_knownstate` (stub) | `1 failed, 161 deselected in 0.22s` |
| `test_the_known_state_check_on_a_rule_is_load_bearing` | `g6_neutral_knownstate` (neutralise) | `1 failed, 161 deselected in 0.22s` |
| `test_the_declared_field_check_is_load_bearing` | `g6_stub_declared` (stub) | `1 failed, 161 deselected in 0.23s` |
| `test_the_declared_field_check_is_load_bearing` | `g6_neutral_declared` (neutralise) | `1 failed, 161 deselected in 0.23s` |
| `test_the_classification_vocabulary_key_set_check_is_load_bearing` | `g6_stub_vocabkeys` (stub) | `1 failed, 161 deselected in 0.50s` |
| `test_the_classification_vocabulary_key_set_check_is_load_bearing` | `g6_neutral_vocabkeys` (neutralise) | `1 failed, 161 deselected in 0.39s` |
| `test_the_classification_fields_check_is_load_bearing` | `g6_stub_fields` (stub) | `1 failed, 161 deselected in 0.21s` |
| `test_the_classification_fields_check_is_load_bearing` | `g6_neutral_fields` (neutralise) | `1 failed, 161 deselected in 0.21s` |
| `test_the_recognised_kinds_are_labelled_hypothetical_and_absent_from_the_pinned_document` | `g6_provenance_unprefixed` (rebind) | `1 failed, 161 deselected in 0.22s` |

Thirteen runs, thirteen failures. Every run's own `EXIT=1` was recorded beside its output.

**One failing assertion per mode, verbatim.** Stub mode, the fields leg. The stub passes the real
half, and the neutralised half then sees the same constant:

```
>       assert neutralised == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
E       AssertionError: assert 'EMS_CLASSIFI..._UNRECOGNISED' == 'EMS_NOT_APPL..._UNRECOGNISED'
E         
E         - EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
E         + EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED
```

Neutralise mode, the authority leg. The real half already gives the wrong answer, and the `""`
authority resolves:

```
>       assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED
E       AssertionError: assert None == 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED'
```

The provenance rebind:

```
>           assert kind.startswith("HAYES_HYPOTHETICAL_"), kind
E           AssertionError: NOT_APPLICABLE_AUTHORITY_V1
```

The other ten failed at the analogous assertion. Each stub reached the neutralised half and failed
there, as in `assert 'EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED' is None` for the rule-key-set
stub. Each neutralisation failed on its real half, as in `assert None ==
'EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED'` for the declared-field neutralisation. Without any
plugin, the seven new legs and the existing load-bearing legs pass together:
`23 passed, 139 deselected in 19.75s` (`-k "load_bearing or labelled_hypothetical"`).

## 22-07 Task 1 -- WR-03, WR-04 and WR-05 reproduced through real throwaway repositories

**RED run (2026-09-18), against the committed module at `e7009398ab`.** The seventeen new items
of the 22-07 section, with the two new helpers `_throwaway_repository_with_registry_entry` and
`_throwaway_repository_with_missing_registry_tree`, were written first and run before any edit to
`src/hayes_verify/demo1a_applicability_resolution.py`. Every item references only attributes the
committed module already declares. Every missing object id is synthetic, and every object was
built inside a throwaway repository under the test's own `tmp_path` through `_throwaway_git`.

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py -k "malformed_target_classification_raises or \
    pure_walk_treats_a_non_string or deeply_nested_registry or \
    git_read_failure_after_the_precondition or non_regular_tree_entry or executable_regular_file"
```

Summary line, verbatim: `16 failed, 1 passed, 162 deselected in 12.13s` (`EXIT=1`). Pre-registered
as `16 failed, 1 passed`; measured equal. The one pass is
`test_an_executable_regular_file_at_the_authority_path_is_admitted`, the `100755` control, which
is not a finding.

**WR-03, the raw `TypeError`.** `test_a_malformed_target_classification_raises_the_precondition_error[list_value]`,
the orchestrator's reproduction, and `test_the_pure_walk_treats_a_non_string_fact_as_unknown[list_value]`:

```
>           if actual_state not in _KNOWN_CLASSIFICATION_STATES:
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           TypeError: unhashable type: 'list'
```

The two `mapping_value` items raised `TypeError: unhashable type: 'dict'` at the same line. The
other six malformed targets returned a record instead of raising. `integer_value`, `null_value`,
`out_of_vocabulary_state`, `whole_target_a_list` and `whole_target_a_string` each gave:

```
E       Failed: resolve_control_applicability returned ('TARGET_CLASSIFICATION_UNKNOWN', 'APPLICABILITY_UNRESOLVED', 1) instead of raising
```

and `non_string_key` gave:

```
E       Failed: resolve_control_applicability returned ('RESOLVED_NOT_APPLICABLE', 'NOT_APPLICABLE', 1) instead of raising
```

**WR-03, the raw `RecursionError`.** Both `test_a_deeply_nested_registry_document_refuses_as_unreadable`
items, depths 5000 and 100000:

```
>           obj, end = self.scan_once(s, idx)
                       ^^^^^^^^^^^^^^^^^^^^^^
E           RecursionError: maximum recursion depth exceeded while decoding a JSON array from a unicode string
```

**WR-04, the raw `GitReadError`.** `test_a_git_read_failure_after_the_precondition_raises_rather_than_refusing[blob_object_missing]`,
the orchestrator's reproduction:

```
E           hayes_verify.demo1a_git_reader.GitReadError: cat-file blob deadbeefdeadbeefdeadbeefdeadbeefdeadbeef failed
```

**WR-04, the source-refused record for the missing subtree.** `[subtree_object_missing]`:

```
E       Failed: resolve_control_applicability returned ('EMS_SOURCE_REFUSED_AS_AUTHORITY', 'APPLICABILITY_UNRESOLVED', 0) instead of raising
```

**WR-05, `RESOLVED_NOT_APPLICABLE` for the symlink.** `test_a_non_regular_tree_entry_at_the_authority_path_is_refused_as_authority[symlink_120000]`,
the orchestrator's reproduction:

```
E       AssertionError: assert ('RESOLVED_NO...PPLICABLE', 1) == ('EMS_SOURCE_...NRESOLVED', 0)
E         
E         At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_SOURCE_REFUSED_AS_AUTHORITY'
```

`[gitlink_160000]` raised the raw
`hayes_verify.demo1a_git_reader.GitReadError: cat-file blob c0ffee00c0ffee00c0ffee00c0ffee00c0ffee00 failed`.

Every one of the sixteen failed on a wrong *answer* or a raw exception, not on a wrong reason: no
item needed a new module attribute to fail. After the module change the whole file read
`179 passed in 133.19s (0:02:13)`, committed at `9159fc6576`.

## 22-07 Task 2 -- six load-bearing legs

**RED runs (2026-09-18), against the committed module at `9159fc6576`.** Twelve scratch pytest
plugins were generated into the session scratchpad, never into the repository, following the
22-05 and 22-06 Task 2 precedent. Each one rebinds a single module attribute at load time. No
committed file was edited to observe them, and no hand-revert was needed. Each stub plugin rebinds
the entry point its leg exercises to an input-ignoring function. For five legs that is
`resolve_control_applicability`; for the pure-walk leg it is `applicability_refusal`. The stub
returns, or raises, exactly what the real module gives for that leg's input. Each neutralise plugin
rebinds the leg's attribute to its neutralised form. `_target_classification_well_formed`,
`_regular_file_entry` always pass. `_source_read_failed` always reports false. `_target_fact_known`
is restored to the bare set-membership test. `_DOCUMENT_PARSE_FAILURES` is narrowed to
`(UnicodeDecodeError, json.JSONDecodeError)`. `_read_source_bytes` is replaced by the reader's
unwrapped `read_blob_bytes`.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p <plugin> tests/test_demo1a_applicability_resolution.py -k <leg>
```

| Leg | Plugin (mode) | Summary line, verbatim |
|-----|---------------|------------------------|
| `test_the_target_classification_precondition_is_load_bearing` | `g7_stub_target` (stub) | `1 failed, 184 deselected in 2.44s` |
| `test_the_target_classification_precondition_is_load_bearing` | `g7_neutral_target` (neutralise) | `1 failed, 184 deselected in 0.86s` |
| `test_the_pure_walk_fact_type_check_is_load_bearing` | `g7_stub_purewalk` (stub) | `1 failed, 184 deselected in 0.22s` |
| `test_the_pure_walk_fact_type_check_is_load_bearing` | `g7_neutral_purewalk` (neutralise) | `1 failed, 184 deselected in 0.25s` |
| `test_the_document_parse_catch_is_load_bearing` | `g7_stub_parse` (stub) | `1 failed, 184 deselected in 0.61s` |
| `test_the_document_parse_catch_is_load_bearing` | `g7_neutral_parse` (neutralise) | `1 failed, 184 deselected in 1.66s` |
| `test_the_read_failure_raise_is_load_bearing` | `g7_stub_readfail` (stub) | `1 failed, 184 deselected in 0.53s` |
| `test_the_read_failure_raise_is_load_bearing` | `g7_neutral_readfail` (neutralise) | `1 failed, 184 deselected in 0.57s` |
| `test_the_blob_read_wrap_is_load_bearing` | `g7_stub_blobwrap` (stub) | `1 failed, 184 deselected in 0.52s` |
| `test_the_blob_read_wrap_is_load_bearing` | `g7_neutral_blobwrap` (neutralise) | `1 failed, 184 deselected in 1.67s` |
| `test_the_regular_file_mode_check_is_load_bearing` | `g7_stub_mode` (stub) | `1 failed, 184 deselected in 0.55s` |
| `test_the_regular_file_mode_check_is_load_bearing` | `g7_neutral_mode` (neutralise) | `1 failed, 184 deselected in 0.64s` |

Twelve runs, twelve failures. Every run's own `EXIT=1` was recorded beside its output.

**One failing assertion per mode, verbatim.** Stub mode, the mode-check leg. The stub passes the
real half, and the neutralised half then sees the same refusal:

```
>       assert neutralised == (r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE, 1)
E       AssertionError: assert ('EMS_SOURCE_...NRESOLVED', 0) == ('RESOLVED_NO...PPLICABLE', 1)
```

Neutralise mode, the read-failure leg. The real half already gives the wrong answer, and the
missing subtree does not raise:

```
>       with pytest.raises(r.ApplicabilityPreconditionError):
E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_applicability_resolution.ApplicabilityPreconditionError'>
```

The other ten failed at the analogous point. Each stub reached the neutralised half and failed
there. The stubs for the target, read-failure and blob-wrap legs raised
`ApplicabilityPreconditionError: input-ignoring stub` where the neutralised module answers or
raises `GitReadError`. The parse and pure-walk stubs failed as `DID NOT RAISE <class
'RecursionError'>` and `DID NOT RAISE <class 'TypeError'>`. Each neutralisation failed on its real
half. The parse neutralisation let `RecursionError` escape. The pure-walk neutralisation raised
`TypeError: unhashable type: 'list'`. The blob-wrap neutralisation let `GitReadError: cat-file blob
deadbeefdeadbeefdeadbeefdeadbeefdeadbeef failed` escape. The target neutralisation failed `DID NOT
RAISE`. The mode neutralisation read `RESOLVED_NOT_APPLICABLE` for the symlink.

## 22-08 Task 1 -- WR-02 reproduced, and WR-06 reproduced by six legs passing against input-ignoring stubs

**WR-06 RED (2026-09-18), against the committed module and test file at `6384db2678`, before any
file changed.** Six scratch pytest plugins were written into the session scratchpad, never into the
repository, following the 22-05..22-07 precedent. Each rebinds, at load time, what its old leg
claims to hold to an input-ignoring stub returning the answer the leg's real half expects.
`g8_stub_unreadable`, `g8_stub_entryabsent` and `g8_stub_authabsent` rebind
`r.applicability_refusal` to return `EMS_SOURCE_DOCUMENT_UNREADABLE`, `EMS_CONTROL_ENTRY_ABSENT`
and `EMS_NOT_APPLICABLE_AUTHORITY_ABSENT` respectively. `g8_stub_ruleshape` rebinds
`r._recognised_rule_when` to return `None`. `g8_stub_truthiness` rebinds `r.ems_semantics_problems`
to return `[EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED]`. `g8_stub_pin` rebinds, through a
`pytest_runtest_setup` hook, the test module's own `_ruling_record_pin` to return
`r.CONFIRMED_EMS_PIN` without reading the ruling record. No committed file was edited to observe
them, and no hand-revert was needed.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p <plugin> tests/test_demo1a_applicability_resolution.py -k <leg>
```

| Old leg | Plugin | Summary line, verbatim |
|---------|--------|------------------------|
| `test_the_pin_equality_check_is_load_bearing` | `g8_stub_pin` | `1 passed, 184 deselected in 0.16s` |
| `test_the_document_unreadable_check_is_load_bearing` | `g8_stub_unreadable` | `1 passed, 184 deselected in 0.16s` |
| `test_the_entry_absent_check_is_load_bearing` | `g8_stub_entryabsent` | `1 passed, 184 deselected in 0.17s` |
| `test_the_rule_shape_recognition_check_is_load_bearing` | `g8_stub_ruleshape` | `1 passed, 184 deselected in 0.22s` |
| `test_the_not_applicable_authority_absent_check_is_load_bearing` | `g8_stub_authabsent` | `1 passed, 184 deselected in 0.26s` |
| `test_a_non_bool_flag_is_not_coerced_by_truthiness_is_load_bearing` | `g8_stub_truthiness` | `1 passed, 184 deselected in 0.16s` |

Six runs, six passes, each with its own `EXIT=0` recorded -- the pre-registered figure. A leg that
passes against a module that ignores its input is not load-bearing: that is WR-06, reproduced. The
sixth leg, the truthiness leg, is the one the review did not name.

**The stubs were live.** So that a pass cannot be read as a plugin that failed to load, each stub
was also run under a leg its stub must break, and each such run failed:

| Plugin | Leg it must break | Summary line, verbatim |
|--------|-------------------|------------------------|
| `g8_ctl_pinzero` (the pin hook returning `"0" * 40`) | `test_the_confirmed_pin_equals_the_developer_ruling_record` | `1 failed, 184 deselected in 0.22s` |
| `g8_stub_unreadable` | `test_the_entry_absent_check_is_load_bearing` | `1 failed, 184 deselected in 0.23s` |
| `g8_stub_entryabsent` | `test_the_document_unreadable_check_is_load_bearing` | `1 failed, 184 deselected in 0.24s` |
| `g8_stub_authabsent` | `test_the_document_unreadable_check_is_load_bearing` | `1 failed, 184 deselected in 0.23s` |
| `g8_stub_ruleshape` | `test_a_synthetic_rule_reaches_not_applicable` | `1 failed, 184 deselected in 3.38s` |
| `g8_stub_truthiness` | `test_the_real_pinned_document_passes_every_declared_semantics_check` | `1 failed, 184 deselected in 3.56s` |

**WR-02 RED (2026-09-18), against the committed module at `6384db2678`.** The fifteen-list
reproduction and the contract-agreement test were written into the test file first, and run before
the module changed:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py \
    -k "test_a_citation_that_is_not_the_authority_shape_is_reported_uncited or
        test_every_citation_the_uncited_check_accepts_validates_against_the_shipped_definition"
```

Summary line, verbatim: `16 failed, 185 deselected in 5.22s` -- the pre-registered figure: the
fifteen lists and the agreement test. One assertion, verbatim, the review's `[{}]` accepted as
cited on both read codes:

```
>       assert reported == tuple(records), [record["code"] for record in reported]
E       AssertionError: []
E       assert () == ({'applicabil...RULE_ABSENT'})
E         Right contains 2 more items, first extra item: {'applicability': 'NOT_APPLICABLE', 'applicability_rule_citations': [{}], 'code': 'RESOLVED_NOT_APPLICABLE'}
```

The agreement test failed on its second assertion, after its floor of eighty-two accepted records
held: `Left contains 30 more items, first extra item: ('RESOLVED_NOT_APPLICABLE', {})` -- thirty
accepted citations that do not validate against `$defs.applicability_rule_citation` or do not name
the authority path.

**GREEN.** After `_citation_well_formed` and the three predicates: the file reads `201 passed in
135.89s (0:02:15)`; the DEMO-0 regression reads `1133 passed in 1391.65s (0:23:11)`.

## 22-08 Task 2 -- the six legs rewritten, the stand-in guard, and the correction to T-22-06

**Two failure modes per leg (2026-09-18), against the module committed at `b840f04eb0`.** The same
six stub plugins as Task 1, plus `g8_stub_citation` (`r.uncited_resolutions` returning `()`), and
seven neutralise plugins: `_document_readable`, `_control_entry_present`, `_rule_kind_recognised`,
`_not_applicable_authority_present` and `_citation_well_formed` rebound to always pass;
`_is_exactly_true` rebound to `bool`; and, for the pin leg, the test module's `_d1_section_text`
rebound through a `pytest_runtest_setup` hook to ignore its argument and read the committed record.
Same command shape as Task 1.

| Leg | Old leg, Task 1 stub | Stub, after | Neutralise, after |
|-----|----------------------|-------------|-------------------|
| `test_the_pin_equality_check_is_load_bearing` | `1 passed, 184 deselected in 0.16s` | `1 failed, 203 deselected in 0.58s` | `1 failed, 203 deselected in 0.38s` |
| `test_the_document_unreadable_check_is_load_bearing` | `1 passed, 184 deselected in 0.16s` | `1 failed, 203 deselected in 0.22s` | `1 failed, 203 deselected in 0.22s` |
| `test_the_entry_absent_check_is_load_bearing` | `1 passed, 184 deselected in 0.17s` | `1 failed, 203 deselected in 0.23s` | `1 failed, 203 deselected in 0.22s` |
| `test_the_rule_shape_recognition_check_is_load_bearing` | `1 passed, 184 deselected in 0.22s` | `1 failed, 203 deselected in 0.34s` | `1 failed, 203 deselected in 0.29s` |
| `test_the_not_applicable_authority_absent_check_is_load_bearing` | `1 passed, 184 deselected in 0.26s` | `1 failed, 203 deselected in 0.22s` | `1 failed, 203 deselected in 0.22s` |
| `test_a_non_bool_flag_is_not_coerced_by_truthiness_is_load_bearing` | `1 passed, 184 deselected in 0.16s` | `1 failed, 203 deselected in 0.23s` | `1 failed, 203 deselected in 0.22s` |
| `test_the_citation_shape_check_is_load_bearing` (new, WR-02) | -- | `1 failed, 203 deselected in 0.30s` | `1 failed, 203 deselected in 0.87s` |

Fourteen runs, fourteen failures, each with its own `EXIT=1`. Under the same stubs the old legs
passed and the rewritten ones fail. Each failure is at the intended assertion. One per mode,
verbatim. Stub mode, the pin leg -- the stubbed extraction ignores the perturbed text:

```
>       assert extracted == perturbed_pin
E       AssertionError: assert '62a8955dc28d...4926e057c31fc' == '62a8955dc28d...4926e057c31f0'
```

Neutralise mode, the entry-absent leg -- with `_control_entry_present` always passing, the real
half already gives the wrong answer:

```
>       assert real == r.EMS_CONTROL_ENTRY_ABSENT
E       AssertionError: assert 'EMS_CONTROL_ENTRY_MALFORMED' == 'EMS_CONTROL_ENTRY_ABSENT'
```

**The stand-in guard.** `test_no_load_bearing_leg_defines_a_stand_in_it_never_installs` and
`test_the_stand_in_guard_fires_on_a_planted_leg` pass on this file (`4 passed, 200 deselected in
1.40s`, run together with the pin-record test and the one leg edited below). The planted leg
asserts that of three planted legs exactly the uninstalled stand-in is reported. The guard's helper
was also applied, in memory, to the test file as committed at `6384db2678`. It reported five
nested functions:

```
('test_the_document_unreadable_check_is_load_bearing', '_neutralised')
('test_the_entry_absent_check_is_load_bearing', '_neutralised')
('test_the_rule_shape_recognition_check_is_load_bearing', '_neutralised_when')
('test_the_not_applicable_authority_absent_check_is_load_bearing', '_neutralised')
('test_the_requested_control_id_precondition_is_load_bearing', '_request_none')
```

The first four are WR-06's stand-ins. The fifth is 22-05's `_request_none`, a call helper that
invoked the real module twice and was never a stand-in. The guard's rule as the plan specifies it
cannot tell a call helper from a stand-in. The two requests were inlined into that leg, unchanged,
rather than admitting an exemption to the guard. This is a deviation from the plan's "nothing else
changes", disclosed in 22-08-SUMMARY.md.

**Correction to T-22-06.** T-22-06's Mitigation Plan cell in `22-01-PLAN.md` names
`::test_the_pin_equality_check_is_load_bearing` as "proving the comparison fires on a
one-character perturbation". At HEAD `bc9ae13ff4`, and still at `6384db2678`, that test asserted
`perturbed != r.CONFIRMED_EMS_PIN` and never ran the extraction on the perturbed value. It passed
against a stub that ignored the record: `1 passed, 184 deselected in 0.16s`, quoted from Task 1
above. The rewritten test now feeds a one-character-perturbed copy of the record's text through
`_d1_section_text` and `_ruling_record_pin`, and a copy with a second distinct commit in D1 through
the one-candidate assertion. The cell is superseded by 22-08-PLAN.md's T-22-78 row.
`22-01-PLAN.md`, `22-01-SUMMARY.md` and the 22-01 RED sections are not edited.

## 22-09 Task 1 -- IN-01 reproduced: an installed reorder passes the four-member proof

**RED (2026-09-19 UTC), against the committed module and test file at `1f19b68114`, before any
file changed.** One scratch pytest plugin, `g9_reorder`, was written into the session scratchpad,
never into the repository. At load time it rebinds `r._entry_refusal` to a reorder that checks
authority presence (`_not_applicable_authority_present`) before rule-shape recognition
(`_recognised_rule_when` with `_rule_fields_declared`). The reorder is assembled from the module's
own predicates and is otherwise the committed order. No committed file was edited to observe it,
and no hand-revert was needed.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p g9_reorder tests/test_demo1a_applicability_resolution.py \
    -k test_the_refusal_precedence_is_first_match_wins
```

Summary line, verbatim: `1 passed, 203 deselected in 6.53s` (`EXIT=0`). Pre-registered: `1 passed`.

This assertion held under the reorder:

```
    assert observed == [*four_causes, r.RESOLVED_NOT_APPLICABLE]
```

The old proof walks rule-absent then authority-absent. It never presents an unrecognised rule
together with a `null` authority, the one input on which the two orders differ. So it cannot see
this reorder. That is 22-REVIEW.md IN-01, observed. The test stays exactly as the review found it.

## 22-09 Task 2 -- the nineteen-pair chain

**Three runs of the 21 new items (2026-09-19 UTC)**, after Task 1's tests were written and before
they were committed at `86fcf46ef0`. The module was the committed one throughout. The second
plugin, `g9_stub`, rebinds `r.applicability_refusal` to return `r.EMS_NOT_APPLICABLE_RULE_ABSENT`
for every input. That is the real pinned data's honest answer, and the constant 22-01's own vacuity
stub returned.

```
[PYTHONPATH=<scratchpad>] ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    [-p g9_reorder | -p g9_stub] tests/test_demo1a_applicability_resolution.py -rA \
    -k "test_the_precedence_stage_table_matches_the_declared_code_tuple or
        test_every_adjacent_precedence_stage_is_observed_in_order or
        test_the_stage_chain_fires_on_an_installed_reorder"
```

| Run | Pre-registered | Summary line, verbatim | Failing items |
|-----|----------------|------------------------|---------------|
| Committed module | `21 passed` | `21 passed, 204 deselected in 16.24s` (`EXIT=0`) | none |
| `g9_reorder` | `2 failed, 19 passed` | `2 failed, 19 passed, 204 deselected in 10.43s` (`EXIT=1`) | `[row15-EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED-EMS_NOT_APPLICABLE_AUTHORITY_ABSENT]`; `test_the_stage_chain_fires_on_an_installed_reorder` |
| `g9_stub` | `18 failed, 3 passed` | `18 failed, 3 passed, 204 deselected in 12.40s` (`EXIT=1`) | the pair items `row01`-`row05`, `row07`, `row08` and `row10`-`row19`; `test_the_stage_chain_fires_on_an_installed_reorder` |

Under `g9_stub` the three passing items are
`test_the_precedence_stage_table_matches_the_declared_code_tuple`,
`test_every_adjacent_precedence_stage_is_observed_in_order[row06-EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED-EMS_CONTROL_ENTRY_MALFORMED]`
and
`test_every_adjacent_precedence_stage_is_observed_in_order[row09-EMS_CONTROL_ENTRY_MALFORMED-EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED]`.
The pair items alone read 17 failed, 2 passed. Every figure matched the pre-registration.

Row 15 under `g9_reorder`, verbatim. The unrecognised rule with a `null` authority is now reported
for the authority:

```
>       assert observed == (first, second)
E       AssertionError: assert ('EMS_NOT_APP...ORITY_ABSENT') == ('EMS_NOT_APP...ORITY_ABSENT')
E         
E         At index 0 diff: 'EMS_NOT_APPLICABLE_AUTHORITY_ABSENT' != 'EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED'
```

The reorder leg under `g9_reorder`, verbatim. It fails at its baseline assertion:

```
>       assert _stage_pair_problems(pairs, tmp_path) == []
E       AssertionError: assert [(('EMS_NOT_A...ITY_ABSENT'))] == []
E         
E         Left contains one more item: (('EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED', 'EMS_NOT_APPLICABLE_AUTHORITY_ABSENT'), ('EMS_NOT_APPLICABLE_AUTHORITY_ABSENT', 'EMS_NOT_APPLICABLE_AUTHORITY_ABSENT'))
```

Under `g9_stub` the same baseline assertion reads `Left contains 17 more items`.

**Why the reorder leg fails under `g9_reorder`.** The plugin installed the reorder before any test
ran, so the leg's baseline call, made before its own `monkeypatch`, already reports row 15. That is
the leg's non-vacuity precondition doing its job, not a defect.

**Why rows 6 and 9 pass under `g9_stub`.** They observe through `resolve_every_control`, whose
per-element path composes `_document_refusal` and `_entry_refusal` directly and never calls
`applicability_refusal` (22-05 design decision 2), so the stub never reaches them.

Row 1 fails under `g9_stub` although its first code, `EMS_SOURCE_REFUSED_AS_AUTHORITY`, is decided
before the walk. Its second input reaches the stubbed walk and observes the constant rather than
`EMS_SOURCE_DOCUMENT_UNREADABLE`.

## 22-10 Task 1 -- GC-CR-01, GC-IN-01, GC-WR-02 and GC-WR-03 reproduced through the real module

**RED (2026-09-19 UTC), against the committed module at `ed95c411aa`, before any module edit.**
The 43 new items of 22-10-PLAN.md section B were written into the test file first and run with
`-k` against the committed `src/hayes_verify/demo1a_applicability_resolution.py`, which
`git diff --quiet` confirmed unchanged (`MODULE_UNCHANGED_EXIT=0`). Every new test referenced only
attributes the committed module already had, so collection did not error: the file collected
`268 tests` (225 + 43).

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py -rA \
    -k "test_a_repeated_member_name_at_any_depth_refuses_as_unreadable or
        test_a_non_standard_json_constant_refuses_as_unreadable or
        test_a_json_null_registry_document_is_read_rather_than_unreadable or
        test_an_unhashable_record_code_is_reported_rather_than_raising or
        test_an_unread_code_record_that_is_not_unresolved_is_reported or
        test_the_real_pinned_blob_has_no_repeated_member_or_non_standard_constant"
```

Summary line, verbatim: `41 failed, 2 passed, 225 deselected in 29.78s`. Pre-registered:
`41 failed, 2 passed`. It matched.

The two passing items are the two the plan pre-registered:

- `test_an_unhashable_record_code_is_reported_rather_than_raising[set_of_unread_code]` passes
  because the committed module never raised on it. `frozenset.__contains__` converts a `set`
  argument to a temporary `frozenset` for the lookup, so the set code is looked up, not found, and
  the zero-citation record is reported. It is the measured-unaffected control.
- `test_the_real_pinned_blob_has_no_repeated_member_or_non_standard_constant` passes because it
  measures unaffected data. The pinned blob `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b` carries no
  repeated member name and no non-standard constant in any of its objects, so a strict parse of
  it equals the plain parse. This is the planner's measurement (87 objects, zero repeated names,
  zero non-standard constants), now held by a test.

The 41 failures fall into exactly the four pre-registered groups, one per finding. Each is the
committed module's wrong answer, not a missing attribute.

**GC-CR-01: `RESOLVED_NOT_APPLICABLE` where `EMS_SOURCE_DOCUMENT_UNREADABLE` was expected.** This
covers all 32 items: the 29 repetitions and the 3 non-standard constants. Every one of the 32
failed at its first assertion with the same diff. Quoted from
`test_a_repeated_member_name_at_any_depth_refuses_as_unreadable[control_not_applicable_authority]`,
the orchestrator's row 1, verbatim:

```
>       assert _outcome_summary(single) == (
E       AssertionError: assert ('RESOLVED_NO...PPLICABLE', 1) == ('EMS_SOURCE_...NRESOLVED', 1)
E         
E         At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_SOURCE_DOCUMENT_UNREADABLE'
```

**GC-IN-01: `EMS_SOURCE_DOCUMENT_UNREADABLE` where `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED` was
expected.** One item, `test_a_json_null_registry_document_is_read_rather_than_unreadable`,
verbatim:

```
>       assert single_null == (
E       AssertionError: assert ('EMS_SOURCE_...NRESOLVED', 1) == ('EMS_APPLICA...NRESOLVED', 1)
E         
E         At index 0 diff: 'EMS_SOURCE_DOCUMENT_UNREADABLE' != 'EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED'
```

**GC-WR-02: `TypeError: unhashable type`.** Three items: `list_empty`, `mapping_empty` and
`list_of_unread_code`. From `[list_empty]`, verbatim, raised inside the committed module's
exemption line:

```
>       assert r.uncited_resolutions([cited, refused, bad]) == (bad,)
>           if record.get("code") in SOURCE_UNREAD_CODES:
E           TypeError: unhashable type: 'list'
src\hayes_verify\demo1a_applicability_resolution.py:1034: TypeError
```

`mapping_empty` raised `TypeError: unhashable type: 'dict'`, and `list_of_unread_code` raised
`TypeError: unhashable type: 'list'`.

**GC-WR-03: `()` where a one-record tuple was expected.** Five items: `not_applicable`,
`applicable`, `applicability_missing`, `applicability_null` and
`applicability_out_of_vocabulary`. From `[not_applicable]`, verbatim:

```
>       assert r.uncited_resolutions([record]) == (record,)
E       AssertionError: assert () == ({'applicabil...d': 'SYN-1'},)
```

**GREEN**, after the module edit, with the same command without `-k` and `-rA` (backgrounded),
summary line verbatim: `268 passed in 188.96s (0:03:08)`. Committed at `0940af6538`.

## 22-10 Task 2 -- the five load-bearing legs, each observed failing against an input-ignoring stub and against its neutralised check

**Ten scratch-plugin runs (2026-09-19 UTC), against the committed module at `0940af6538`**, after the
five legs were appended to the test file and before they were committed. Ten plugins were written
into the session scratchpad, never into the repository. Each rebinds one module attribute at load
time, and no committed file was edited to observe them.

- The **stub** plugins rebind the entry point the leg exercises to an input-ignoring function that
  returns what the real module returns for the leg's input. For the first three legs,
  `resolve_control_applicability` returns a constant record carrying the leg's real code and
  applicability and one placeholder citation. For the last two, `uncited_resolutions` returns a
  one-tuple holding a dict equal to the leg's record. Each leg's first assertion therefore passes
  and it fails at its neutralised assertion.
- The **neutralise** plugins rebind the leg's own attribute to its neutralised form, so each leg
  fails at its first assertion: `_refuse_duplicate_members` to `dict`,
  `_refuse_non_standard_constant` to `float`, `_document_readable` to
  `lambda document: document is not None`, `_code_is_source_unread` to
  `lambda code: code in r.SOURCE_UNREAD_CODES`, and `_is_unresolved_applicability` to
  `lambda _value: True`.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p <plugin> tests/test_demo1a_applicability_resolution.py -k <leg>
```

The same five legs against the committed module, with no plugin: `5 passed, 268 deselected in
4.51s`.

| Leg | Plugin | Summary line, verbatim | Fails at |
|-----|--------|------------------------|----------|
| `test_the_repeated_member_refusal_is_load_bearing` | `r10_stub_repeated` | `1 failed, 272 deselected in 0.58s` | the neutralised assertion |
| `test_the_repeated_member_refusal_is_load_bearing` | `r10_neutral_repeated` | `1 failed, 272 deselected in 2.84s` | the real assertion |
| `test_the_non_standard_constant_refusal_is_load_bearing` | `r10_stub_constant` | `1 failed, 272 deselected in 0.57s` | the neutralised assertion |
| `test_the_non_standard_constant_refusal_is_load_bearing` | `r10_neutral_constant` | `1 failed, 272 deselected in 0.64s` | the real assertion |
| `test_the_parse_failure_sentinel_is_load_bearing` | `r10_stub_sentinel` | `1 failed, 272 deselected in 0.53s` | the neutralised assertion |
| `test_the_parse_failure_sentinel_is_load_bearing` | `r10_neutral_sentinel` | `1 failed, 272 deselected in 1.54s` | the real assertion |
| `test_the_unread_code_type_check_is_load_bearing` | `r10_stub_codetype` | `1 failed, 272 deselected in 0.32s` | `pytest.raises(TypeError)`: `DID NOT RAISE` |
| `test_the_unread_code_type_check_is_load_bearing` | `r10_neutral_codetype` | `1 failed, 272 deselected in 0.24s` | the real assertion, by `TypeError` |
| `test_the_unread_record_applicability_check_is_load_bearing` | `r10_stub_applicability` | `1 failed, 272 deselected in 0.25s` | the neutralised assertion |
| `test_the_unread_record_applicability_check_is_load_bearing` | `r10_neutral_applicability` | `1 failed, 272 deselected in 0.23s` | the real assertion |

Pre-registered: `1 failed` in every one of the ten runs. It matched: ten runs, ten failures.

`test_the_repeated_member_refusal_is_load_bearing` under `r10_neutral_repeated`, verbatim. With the
last-wins `dict` reader restored, the orchestrator's row 1 resolves:

```
>       assert real == (r.EMS_SOURCE_DOCUMENT_UNREADABLE, r.APPLICABILITY_UNRESOLVED, 1)
E       AssertionError: assert ('RESOLVED_NO...PPLICABLE', 1) == ('EMS_SOURCE_...NRESOLVED', 1)
E         
E         At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_SOURCE_DOCUMENT_UNREADABLE'
```

`test_the_unread_code_type_check_is_load_bearing` under `r10_neutral_codetype`, verbatim:

```
>       assert r.uncited_resolutions([record]) == (record,)
>   r._code_is_source_unread = lambda code: code in r.SOURCE_UNREAD_CODES
E   TypeError: unhashable type: 'list'
```

The stand-in guard now scans 34 legs and reports none uninstalled: the plan's stand-in verify
printed `(34, True, [])` and `EXIT=0`. Every neutralised form is a builtin, a lambda or
`_always_passes`, so no leg defines a nested function.

## 22-11 Task 1 -- GC-WR-01 reproduced by three mutants surviving the whole file, and GC-WR-04 and GC-WR-05 reproduced

**GC-WR-01 reproduced first (2026-09-19 UTC), against the committed file and module at
`1b872b326c`, before any test was written.** The reviewer's plugin `gc_mutant_plugin.py` was read
from the session scratchpad unchanged. Each run installed one in-memory copy of
`_not_applicable_authority_recognised` that omits one clause; no committed file was edited. The
three runs were backgrounded and ran one at a time.

```
GC_MUTANT=<mutant> PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q \
    -p tests.aa4_suite_netblock -p gc_mutant_plugin tests/test_demo1a_applicability_resolution.py
```

| Mutant | Install line, verbatim | Summary line, verbatim |
|--------|------------------------|------------------------|
| `no_kind_check` | `[gc-mutant] installed no_kind_check over r._not_applicable_authority_recognised` | `273 passed in 200.57s (0:03:20)` |
| `no_ref_check` | `[gc-mutant] installed no_ref_check over r._not_applicable_authority_recognised` | `273 passed in 199.01s (0:03:19)` |
| `no_keyset_check` | `[gc-mutant] installed no_keyset_check over r._not_applicable_authority_recognised` | `273 passed in 196.74s (0:03:16)` |

Pre-registered: `273 passed` under each mutant, each output carrying the install line. It matched.
Every clause of the recogniser could be deleted with the whole file green.

**RED (2026-09-19 UTC), against the committed module at `1b872b326c`.** The 17 new items of
22-11-PLAN.md section B were appended to the test file and run with `-k` against the committed
module. Every new module attribute was referenced only inside a test body, as a string passed to
`_load_bearing_pair`, so collection did not error: 290 items collected.

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py \
    -k "test_a_mapping_authority_outside_the_recognised_shape_refuses or
        test_the_authority_kind_clause_is_load_bearing or
        test_the_authority_ref_clause_is_load_bearing or
        test_the_authority_key_set_clause_is_load_bearing or
        test_the_authority_kind_control_is_gated_by_the_leg_that_reads_the_kind or
        test_a_resolved_record_names_the_hayes_hypothetical_shapes_it_applied or
        test_every_record_carries_exactly_the_seven_record_keys or
        test_a_document_refusal_attributes_no_passthrough_to_a_shared_or_id_less_element"
```

**A first attempt is disclosed, not counted.** The first run of this command read
`17 failed, 273 deselected in 23.12s`. All seven reproduction items failed at their sweep
assertion, because the test compared the sweep's `_outcome_summary` -- a three-tuple
`(control_id, code, citation count)` -- with a four-tuple that also carried the applicability:

```
E       AssertionError: assert [('SYN-CTRL-0...COGNISED', 1)] == [('SYN-CTRL-0...RESOLVED', 1)]
E         At index 0 diff: ('SYN-CTRL-001', 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED', 1) != ('SYN-CTRL-001', 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED', 'APPLICABILITY_UNRESOLVED', 1)
```

The committed module's answer in that diff is the correct one. The defect was the test's own
shape, and it would have failed against any module. The assertion was rewritten to compare
`(control_id, _outcome_summary(record))` per record against `(_SYN_CONTROL_ID, expected)`, with no
module edit and no change to any expected value. The RED below is the rerun.

Summary line, verbatim: `10 failed, 7 passed, 273 deselected in 22.27s`. Pre-registered:
`10 failed, 7 passed`. It matched.

The seven passing items are the seven reproduction values of
`test_a_mapping_authority_outside_the_recognised_shape_refuses`, because the committed recogniser
is correct. The ten failing items, one assertion each, verbatim:

- **GC-WR-04, both branches** (`test_a_resolved_record_names_the_hayes_hypothetical_shapes_it_applied[not_applicable]`
  and `[applicable]`): the record carries no `HAYES_HYPOTHETICAL_` token.

  ```
  >       assert r.RECOGNISED_NOT_APPLICABLE_RULE_KIND in json.dumps(single), single
  E       assert 'HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1' in '{"control_id": "SYN-CTRL-001", "applicability": "NOT_APPLICABLE", "code": "RESOLVED_NOT_APPLICABLE", "applicability_r...4c76763"}], "ems_unresolved_reason": "SYNTHETIC_FIXTURE_RESOLVING_LEG", "ems_required_non_repository_authority": null}'
  ```
- **GC-WR-04, the seven-key test** (`test_every_record_carries_exactly_the_seven_record_keys`):
  all 96 records have six keys.

  ```
  >       assert wrong_keys == []
  E         Left contains 96 more items, first extra item: ('EMS_SOURCE_REFUSED_AS_AUTHORITY', ['resolution_basis'])
  ```
- **GC-WR-05, all three semantics codes**
  (`test_a_document_refusal_attributes_no_passthrough_to_a_shared_or_id_less_element[applicability_vocabulary]`,
  `[not_applicable_semantics]`, `[classification_vocabulary]`): `SYN-FIRST` where `None` was
  expected.

  ```
  >       assert [_passthrough(record) for record in swept[:4]] == [(None, None)] * 4
  E         At index 0 diff: ('SYN-FIRST', 'EMS') != (None, None)
  ```
- **The binding test** (`test_the_authority_kind_control_is_gated_by_the_leg_that_reads_the_kind`):
  the pair still names the old gate. This is the binding check observed firing on the committed
  binding.

  ```
  >       assert gate == "test_the_authority_kind_clause_is_load_bearing"
  E         - test_the_authority_kind_clause_is_load_bearing
  E         + test_an_unrecognised_not_applicable_authority_refuses
  ```
- **The three clause legs** (`test_the_authority_kind_clause_is_load_bearing`,
  `test_the_authority_ref_clause_is_load_bearing`, `test_the_authority_key_set_clause_is_load_bearing`)
  failed in this RED only because their predicates did not exist yet: `raising=True` in
  `_load_bearing_pair` raised
  `AttributeError: <module 'hayes_verify.demo1a_applicability_resolution' ...> has no attribute '_authority_kind_recognised'`
  (and `'_authority_ref_recognised'`, `'_authority_keys_recognised'`). That RED says nothing about
  the clauses; their two failure modes are observed in the 22-11 Task 2 section.

**The reproduction values under each mutant (2026-09-19 UTC)**, still against the committed
module, with the same plugin and `-k test_a_mapping_authority_outside_the_recognised_shape_refuses`:

| Mutant | Summary line, verbatim | Failing ids |
|--------|------------------------|-------------|
| `no_kind_check` | `2 failed, 5 passed, 283 deselected in 4.60s` | `wrong_kind`, `rule_kind_as_authority_kind` |
| `no_ref_check` | `3 failed, 4 passed, 283 deselected in 5.36s` | `empty_ref`, `unstripped_ref`, `integer_ref` |
| `no_keyset_check` | `1 failed, 6 passed, 283 deselected in 5.12s` | `extra_scope_key` |

Pre-registered: `2 failed, 5 passed`, `3 failed, 4 passed` and `1 failed, 6 passed`, with the ids by
the objective's table. It matched. Each output carried its install line. Under `no_kind_check`,
`wrong_kind` resolved:

```
E       AssertionError: assert ('RESOLVED_NO...PPLICABLE', 1) == ('EMS_NOT_APP...NRESOLVED', 1)
E         At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED'
```

`kind_only` failed under none of the three, as the table derives: only deleting two clauses
together lets it through. It stays as a refusal regression value.

**The correction to T-22-59.** T-22-59's Mitigation Plan cell in `22-06-PLAN.md`, and the
`CAPABILITY_CONTROL_GATES` binding, named `test_an_unrecognised_not_applicable_authority_refuses`
as the enforcing check for `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND`. That test never compared
the kind: all twenty-six of its values fail `isinstance(authority, dict)` or the key-set test
before the kind or the ref is read, and the three whole-file runs above are the measurement. Under
CLAUDE.md § Threat models that was a named gate that did not enforce what was claimed for it.
T-22-101 in `22-11-PLAN.md` supersedes that cell's enforcement claim for the kind, ref and key-set
clauses. `22-06-PLAN.md` is not edited: `git diff --quiet` over it printed `EXIT=0` after Task 1's
commit `fd1c085eec`.

## 22-11 Task 2 -- the five legs and the mutant matrix

**Ten scratch-plugin runs (2026-09-19 UTC), against the module at `fd1c085eec`**, after the two
Task 2 legs were appended to the test file and before they were committed. The ten plugins were
written into the session scratchpad, never into the repository. Each rebinds one module attribute
at load time, and each output carries the plugin's own `[r11-plugin]` line.

- The **stub** plugins rebind the entry point the leg exercises to an input-ignoring function that
  returns what the real module returns for the leg's input. For the three clause legs,
  `applicability_refusal` returns the constant `r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`. For
  the basis leg, `resolve_control_applicability` returns a constant seven-key record carrying the
  expected basis. For the attribution leg, `resolve_every_control` returns a constant two-record
  tuple whose projection is the real one. Each leg's real assertion passes, and it fails at its
  neutralised assertion.
- The **neutralise** plugins rebind the leg's predicate at load: `_authority_kind_recognised`,
  `_authority_ref_recognised` and `_authority_keys_recognised` to `lambda _authority: True`,
  `_resolution_basis` to `lambda _entry: None`, and `_entry_attributable` to
  `lambda _entry, _document: True`. Each leg fails at its real-answer assertion.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p <plugin> tests/test_demo1a_applicability_resolution.py -k <leg>
```

The same five legs with no plugin: `5 passed, 287 deselected in 2.34s`.

| Leg | Plugin | Summary line, verbatim | Fails at |
|-----|--------|------------------------|----------|
| `test_the_authority_kind_clause_is_load_bearing` | `r11_stub_kind` | `1 failed, 291 deselected in 0.25s` | `assert neutralised is None` |
| `test_the_authority_kind_clause_is_load_bearing` | `r11_neutral_kind` | `1 failed, 291 deselected in 0.34s` | `assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` |
| `test_the_authority_ref_clause_is_load_bearing` | `r11_stub_ref` | `1 failed, 291 deselected in 0.42s` | `assert neutralised is None` |
| `test_the_authority_ref_clause_is_load_bearing` | `r11_neutral_ref` | `1 failed, 291 deselected in 0.24s` | `assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` |
| `test_the_authority_key_set_clause_is_load_bearing` | `r11_stub_keyset` | `1 failed, 291 deselected in 0.24s` | `assert neutralised is None` |
| `test_the_authority_key_set_clause_is_load_bearing` | `r11_neutral_keyset` | `1 failed, 291 deselected in 0.24s` | `assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` |
| `test_the_resolution_basis_is_load_bearing` | `r11_stub_basis` | `1 failed, 291 deselected in 0.62s` | `assert neutralised["resolution_basis"] is None` |
| `test_the_resolution_basis_is_load_bearing` | `r11_neutral_basis` | `1 failed, 291 deselected in 1.05s` | `assert real["resolution_basis"] == _expected_resolution_basis()` |
| `test_the_entry_attributability_check_is_load_bearing` | `r11_stub_attribution` | `1 failed, 291 deselected in 0.56s` | the neutralised projection assertion |
| `test_the_entry_attributability_check_is_load_bearing` | `r11_neutral_attribution` | `1 failed, 291 deselected in 0.65s` | the real projection assertion |

Pre-registered: `1 failed` in every one of the ten runs. It matched: ten runs, ten failures.

`test_the_entry_attributability_check_is_load_bearing` under `r11_neutral_attribution`, verbatim.
With attribution decided without the element, the duplicates pass their declarations through:

```
>       assert _passthrough_projection(repo, commit) == [(_DUPLICATED_ID, None, None)] * 2
E       AssertionError: assert [('SYN-1', 'S...RGANIZATION')] == [('SYN-1', No..., None, None)]
E         At index 0 diff: ('SYN-1', 'SYN-FIRST', 'EMS') != ('SYN-1', None, None)
```

`test_the_resolution_basis_is_load_bearing` under `r11_neutral_basis`, verbatim:

```
>       assert real["resolution_basis"] == _expected_resolution_basis()
E       AssertionError: assert None == {'authority_kind': 'HAYES_HYPOTHETICAL_NOT_APPLICABLE_AUTHORITY_V1', 'authority_ref': 'SYN-AUTHORITY-001', 'rule_kind': 'HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1'}
```

**The binding test observed firing.** Its firing on the committed old gate is the 22-11 Task 1
RED above: `- test_the_authority_kind_clause_is_load_bearing` /
`+ test_an_unrecognised_not_applicable_authority_refuses`.

**The whole-file mutant matrix (2026-09-19 UTC), 292 items**, with the reviewer's
`gc_mutant_plugin.py`, backgrounded and one run at a time, as in Task 1:

| Mutant | Install line present | Summary line, verbatim | Failing items, and the assertion each fails at |
|--------|----------------------|------------------------|-----------------------------------------------|
| `no_kind_check` | yes | `5 failed, 287 passed in 208.67s (0:03:28)` | `[wrong_kind]`, `[rule_kind_as_authority_kind]`; the kind leg at `assert real == ...`; the ref and key-set legs at `assert neutralised is None` |
| `no_ref_check` | yes | `6 failed, 286 passed in 206.65s (0:03:26)` | `[empty_ref]`, `[unstripped_ref]`, `[integer_ref]`; the ref leg at `assert real == ...`; the kind and key-set legs at `assert neutralised is None` |
| `no_keyset_check` | yes | `4 failed, 288 passed in 211.95s (0:03:31)` | `[extra_scope_key]`; the key-set leg at `assert real == ...`; the kind and ref legs at `assert neutralised is None` |

The bracketed ids are items of `test_a_mapping_authority_outside_the_recognised_shape_refuses`.
Pre-registered: `5 failed, 287 passed`, `6 failed, 286 passed` and `4 failed, 288 passed`, failing
exactly as the objective derives. It matched. Every other item passed under each mutant, including
22-10's items, the provenance and attribution items and the binding test.

The stand-in guard scans 39 legs and reports none uninstalled: the closure audit printed
`(24, [], 39, [])` and `EXIT=0`. Every neutralised form in the two new legs is a lambda, and the
sweep projection is the module-level helper `_passthrough_projection`, so no leg defines a nested
function.

## 22-12 Task 1 -- GC2-WR-02 reproduced by the ref_without_printable mutant surviving the whole file, then killed by three non-printable refs

**GC2-WR-02 reproduced first (2026-09-19 UTC), against the committed test file and module at
`a3cc514455`.** The round-3 reviewer's plugin `gc2_mutant_plugin.py` was read from the session
scratchpad unchanged. At import it installs one in-memory copy of `_authority_ref_recognised` that
keeps the `str`, non-empty and `strip()` conjuncts and drops `isprintable()`; no committed file was
edited to observe it. The run was backgrounded, one test-runner process at a time.

```
GC2_MUTANT=ref_without_printable PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q \
    -p tests.aa4_suite_netblock -p gc2_mutant_plugin tests/test_demo1a_applicability_resolution.py
```

Install line, verbatim: `[gc2-mutant] installed ref_without_printable over r._authority_ref_recognised`.
Summary line, verbatim: `292 passed in 215.21s (0:03:35)`. Pre-registered: `292 passed`, with the
install line. It matched. The ref clause's printable conjunct could be deleted with the whole file
green.

**The edit.** Three labelled values were appended to `_MAPPING_SHAPED_AUTHORITY_VALUES` after
`extra_scope_key`, each with the recognised authority kind `_K`: `newline_in_ref` (`"x\ny"`),
`nul_in_ref` (`"x\x00y"`) and `line_separator_in_ref` (`"x\u2028y"`), each written as an escape
sequence in an ordinary string literal. The raw-bytes check over the test file printed
`(0, 0, 0)` and `EXIT=0`: no raw NUL, no raw U+2028, no CR. The comment above the tuple and the last
sentence of the mapping test's docstring were corrected to the measured figures; no other line and
no module changed.

**The mapping subset under each mutant (2026-09-19 UTC)**, after the edit, one run at a time:

```
[GC2_MUTANT=<mutant> PYTHONPATH=<scratchpad>] ./.venv/Scripts/python.exe -m pytest -q \
    -p tests.aa4_suite_netblock [-p gc2_mutant_plugin] tests/test_demo1a_applicability_resolution.py \
    -k test_a_mapping_authority_outside_the_recognised_shape_refuses
```

| Module | Summary line, verbatim | Failing ids |
|--------|------------------------|-------------|
| real (no plugin) | `10 passed, 285 deselected in 12.18s` | none |
| `ref_without_printable` | `3 failed, 7 passed, 285 deselected in 7.42s` | `newline_in_ref`, `nul_in_ref`, `line_separator_in_ref` |
| `no_kind_check` | `2 failed, 8 passed, 285 deselected in 7.50s` | `wrong_kind`, `rule_kind_as_authority_kind` |
| `no_ref_check` | `6 failed, 4 passed, 285 deselected in 8.67s` | `empty_ref`, `unstripped_ref`, `integer_ref`, `newline_in_ref`, `nul_in_ref`, `line_separator_in_ref` |
| `no_keyset_check` | `1 failed, 9 passed, 285 deselected in 9.15s` | `extra_scope_key` |

Each mutant output carried its install line (`[gc2-mutant] installed <mutant> over
r._authority_ref_recognised` for `ref_without_printable`, `... over
r._not_applicable_authority_recognised` for the other three). Pre-registered: `10 passed`,
`3 failed, 7 passed`, `2 failed, 8 passed`, `6 failed, 4 passed` and `1 failed, 9 passed`, each with
285 deselected. It matched, with the ids as the objective's table derives.

`[newline_in_ref]` under `ref_without_printable`, verbatim. With the printable conjunct gone, the
synthetic entry resolves:

```
>       assert _single_code(repo, commit, target_classification=dict(_SYN_WHEN)) == expected
E       AssertionError: assert ('RESOLVED_NO...PPLICABLE', 1) == ('EMS_NOT_APP...NRESOLVED', 1)
E         At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED'
```

**The whole file after the edit (2026-09-19 UTC)**, backgrounded, one at a time:

- real module: `295 passed in 211.48s (0:03:31)`. Pre-registered `295 passed`. It matched.
- `ref_without_printable`, with its install line: `3 failed, 292 passed in 211.76s (0:03:31)`,
  failing exactly `test_a_mapping_authority_outside_the_recognised_shape_refuses[newline_in_ref]`,
  `[nul_in_ref]` and `[line_separator_in_ref]`. Pre-registered `3 failed, 292 passed`. It matched.

**A measured exclusion, the planner's.** An ASCII-space ref `"x y"` is printable and resolves at
HEAD (`p12_probe_ref.txt`, row `PROBE_ascii_space_in_ref`), because the module is right to accept
it. It cannot be a refusal value, so the third value is U+2028 LINE SEPARATOR.

**The correction to T-22-100.** T-22-100's Mitigation Plan cell in `22-11-PLAN.md` named the
mapping values and the clause legs as enforcing the authority-ref clause. They did not reach its
printable conjunct: the reproduction above is the measurement. Under CLAUDE.md § Threat models that
was a named check that did not enforce what was claimed for it. T-22-109 in `22-12-PLAN.md`
supersedes that cell's claim for the printable conjunct. `22-11-PLAN.md` is not edited.

**Disclosed.** The three test-file edits were applied while the reproduction run was in progress,
after its collection had finished (its progress line stood at 24%); the run had already imported
the committed file, and its summary above is the committed file's. The first edit wrote the third
value's character raw rather than as its escape; the raw-bytes check was run, the one raw
U+2028 sequence was replaced by the six-character escape before any test run over the edited file,
and the check then printed `(0, 0, 0)`.

## 22-12 Task 2 -- IN-06 reproduced by the withheld-plan leg passing under an input-ignoring scanner, then two legs that observe the scanner

**IN-06 reproduced first (2026-09-19 UTC), against the committed governance file at `b36e0dc23d`,
before any edit.** The planner's plugin `p12_gov_stub_scanner.py` was read from the session
scratchpad unchanged. After collection it rebinds the module's `_scanned_paths` to a function that
ignores its argument and returns the real phase directory's `22-*.md` paths. No committed file was
edited to observe it.

```
PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    -p p12_gov_stub_scanner tests/test_demo1a_phase22_governance.py
```

Install line, verbatim: `[p12-gov] installed input-ignoring scanner over test_demo1a_phase22_governance._scanned_paths`.
Summary line, verbatim: `6 passed in 0.15s`. Pre-registered: `6 passed`, with the install line.
It matched. The committed withheld-plan leg passed against a scanner that cannot see its input.

The probe of the committed declared set (Task 2's step-2 one-liner, bound interpreter) printed
`(8, 19)`: eight globbed plans outside `_EXPECTED_PLAN_FILES` and nineteen globbed non-plan
documents, none declared. Pre-registered: `(8, 19)`. It matched.

**The edit.** `_EXPECTED_PLAN_FILES` became the twelve plans over `range(1, 13)`;
`_EXPECTED_RECORD_DOCUMENTS` names the nineteen records; `_globbed_paths` and `_scanned_paths` take
`directory: Path = _PHASE_TWENTY_TWO_DIR`; `_unreached(expected, directory)` looks the scanner up by
name at call time; `_directory_holding` writes empty files. Both reach tests call `_unreached` on
the phase directory, and both legs call it over a `tmp_path` directory, first complete, then
altered. `_offenders`, `_EXCLUDED_DOCUMENTS` and the three sweep tests are unchanged.

**The file after the edit, and under each plugin (2026-09-19 UTC)**, one run at a time:

| Plugin | Install line, verbatim | Summary line, verbatim | Failing ids |
|--------|------------------------|------------------------|-------------|
| none (real) | -- | `8 passed in 4.46s` | none |
| `p12_gov_stub_scanner` | `[p12-gov] installed input-ignoring scanner over test_demo1a_phase22_governance._scanned_paths` | `2 failed, 6 passed in 0.20s` | `test_the_scanner_reach_check_fires_on_a_withheld_plan`, `test_the_scanner_reach_check_fires_on_a_record_renamed_out_of_the_glob` |
| `p12_gov_neutral_unreached` | `[p12-gov] installed neutralised _unreached over test_demo1a_phase22_governance._unreached` | `2 failed, 6 passed in 0.23s` | the same two legs |

Pre-registered: `8 passed`, `2 failed, 6 passed` and `2 failed, 6 passed`, the failures exactly the
two `reach_check_fires` legs, each at its altered-directory assertion after its complete-directory
assertion passed. It matched. Under the stub scanner, verbatim:

```
E       AssertionError: assert [] == ['22-03-PLAN.md']
E         Right contains one more item: '22-03-PLAN.md'
```

Under the neutralised `_unreached`, verbatim:

```
E       AssertionError: assert [] == ['22-CONTEXT.md']
E         Right contains one more item: '22-CONTEXT.md'
```

(Each plugin run failed both legs with these two assertions; one is quoted from each.)

**The completeness and audit tuples.** The completeness one-liner (Task 2's second verify) printed
`(12, 19, [])` and `EXIT=0`: the declared sets equal the phase directory's `22-*.md` names. The
threat-row closure audit (the third verify) printed `(13, [])` and `EXIT=0`: all thirteen `::test_`
names in 22-12-PLAN.md's threat register are top-level functions in the two test files. Both
pre-registered. Both matched.

**The superseding rows' checks.** The named-row run of the five existing tests T-22-111 and
T-22-112 name:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_applicability_resolution.py -k "<the five names>"
```

Summary line, verbatim: `5 passed, 290 deselected in 2.63s`. Pre-registered:
`5 passed, 290 deselected`. It matched.

T-22-111's named command,
`git log --format= --numstat -- .planning/phases/22-ems-classification-applicability-resolution/22-CONTEXT.md`,
redirected, exited 0 and held three lines, verbatim:

```
26	0	.planning/phases/22-ems-classification-applicability-resolution/22-CONTEXT.md
67	0	.planning/phases/22-ems-classification-applicability-resolution/22-CONTEXT.md
148	0	.planning/phases/22-ems-classification-applicability-resolution/22-CONTEXT.md
```

Every deleted-lines column is `0`. Pre-registered: three lines, each `0`. It matched.

**Three corrections, each superseding a committed cell without editing it.**

- T-22-40's Mitigation Plan cell (`22-04-PLAN.md`) named a withheld-plan leg that could not observe
  the scanner: the reproduction above is the measurement. T-22-110 in `22-12-PLAN.md` supersedes it.
- T-22-25's cell (`22-02-PLAN.md`) named no executable check. T-22-111 supersedes it, naming the
  three tests and the CONTEXT numstat command above.
- T-22-42's cell (`22-04-PLAN.md`) named no executable check although `_origin_main_record_problems`
  enforces it. T-22-112 supersedes it, naming the two origin-main tests run above.

`22-02-PLAN.md`, `22-04-PLAN.md` and `22-11-PLAN.md` are not edited.
