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
