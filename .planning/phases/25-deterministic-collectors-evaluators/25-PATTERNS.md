# Phase 25: Deterministic Collectors & Evaluators - Pattern Map

**Mapped:** 2026-09-22
**Files analyzed:** 6 (2 new src modules, 2 new test modules, 1 existing test module widened twice, 1 new append-only doc)
**Analogs found:** 6 / 6

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo1a_control_collectors.py` | service (seam consumer / thin orchestrator) | transform (dict-in, dict-out over an injected seam) | `src/hayes_verify/demo1a_evidence_acquisition.py` | exact — same "one seam call, narrow-typed Protocol/return-dict, no capability" shape D25-04 explicitly asks for |
| `src/hayes_verify/demo1a_control_evaluators.py` | service (governed-outcome evaluator) | transform (chain-of-predicates over a record set, first-match-wins) | `src/hayes_verify/demo1a_applicability_resolution.py` (precedence-chain style) + `demo1a_evidence_acquisition.py` (`_ACQUISITION_CHECKS`/`_call_seam` mechanics) | exact — `demo1a_applicability_resolution.py` is the closest role match (evaluates one control, returns a coded record, RESOLUTION_CODES precedence, never raises for a governance-relevant input); the acquisition module supplies the derived-tuple and exception-containment idioms D25-01/D25-06 ask for |
| `tests/test_demo1a_control_collectors.py` | test (unit + import-closure + governance) | request-response (pytest) | `tests/test_demo1a_evidence_acquisition.py` (import-closure/no-providers pair) + `tests/test_demo1a_platform_evidence_provider.py` (wider-allowlist `import_closure` pattern) | exact |
| `tests/test_demo1a_control_evaluators.py` | test (unit, parametrized precedence + RED-observed defectives) | request-response (pytest) | `tests/test_demo1a_applicability_resolution.py` (`CAPABILITY_CONTROL_GATES`, precedence test, "never raises" style) | exact |
| `tests/test_demo1a_phase_governance.py` (widen module-count pin, twice) | test (governance pin) | batch (module-set comparison) | itself — `test_every_shipped_demo1a_module_is_reached_by_the_scanner` at lines 199-238 | exact — this is an edit to the existing analog, not a new file |
| `.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md` | doc (append-only evidence record) | event-driven (one dated section per RED observation) | `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md` | exact |

## Pattern Assignments

### `src/hayes_verify/demo1a_control_collectors.py` (service, transform)

**Analog:** `src/hayes_verify/demo1a_evidence_acquisition.py`

**Module docstring / purity-claim pattern** (lines 1-23): states the entry point's name and
capability claim up front, names the two enforcing tests by name, and is explicit that an
import-closure check alone does not prove zero capability — the zero-argument seam contract is the
other half. Copy this two-part-claim shape: the collector module's docstring should name its own
import-set test (D25-04 Task 1, this phase creates it) and, if it accepts any callable seam,
state the same "import closure ≠ capability" caveat.

**Imports pattern** (lines 65-71 of `demo1a_evidence_acquisition.py`):
```python
from __future__ import annotations

from typing import Final, Protocol
```
Per RESEARCH.md's Pitfall 1 / Open Question 1, `demo1a_control_collectors.py` should keep this same
narrow shape plus one first-party import:
```python
from __future__ import annotations

from typing import Final

from hayes_verify import demo1a_evidence_acquisition as acquisition
```

**Core pattern — reading the seam's public return value, not re-deriving it** (measured,
`demo1a_evidence_acquisition.py:664-757`, the `acquire_repository_evidence` entry point and its
return dict): the collector calls `acquisition.acquire_repository_evidence(...)` exactly once per
run and reads `result["acquired_controls"]` / `result["unacquired_controls"]` / `result["records"]`
/ `result["missing_paths"]` — never an underscored helper. The return-dict shape to iterate:
```python
# Source: src/hayes_verify/demo1a_evidence_acquisition.py:742-757
{
    "state": "ACQUIRED" | "REFUSED",
    "records": tuple[dict, ...],
    "missing_paths": tuple[str, ...],
    "acquired_classes": tuple[str, ...],
    "acquired_controls": tuple[dict, ...],    # {control_id, evidence_source_class,
                                               #  acquisition_attempted: True, evidence_record_ids}
    "unacquired_controls": tuple[dict, ...],  # {control_id, evidence_source_class,
                                               #  acquisition_attempted: False,
                                               #  declared_when_authority_absent}
}
```

**Chain-of-named-predicates, derived-tuple pattern** (measured, `demo1a_evidence_acquisition.py:176-194`)
— reuse this shape if the collector layer itself needs any per-control eligibility gate (most
collector logic is a lookup, not a chain, but the derived-tuple discipline still applies to any
frozen binding table D25-02 asks for):
```python
_ACQUISITION_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_TARGET_NOT_RESOLVED, "_target_resolved"),
    # ... cheapest / most consequential first
)
ACQUISITION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _ACQUISITION_CHECKS
)
```

**Exception-containment pattern to reuse verbatim in spirit (not by copy)** (measured,
`demo1a_evidence_acquisition.py:291-310`):
```python
def _call_seam(seam: object, unavailable_code: str) -> tuple[object, str | None]:
    try:
        result = seam()  # type: ignore[operator]
    except Exception as exc:  # noqa: BLE001
        return {"provider_exception_type": type(exc).__name__}, unavailable_code
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, unavailable_code
    return result, None
```
This is the direct precedent for D25-06's `test_no_governed_outcome_raises_uncaught`: any collector
call into the seam, or into a per-control lookup function, must go through an equivalent total
wrapper.

**Zero-argument / narrow-seam Protocol style** (measured, `demo1a_evidence_acquisition.py:214-289`):
if the collector module itself exposes any injected seam (unlikely — D25-04 says it should call
`acquisition.acquire_repository_evidence` directly), follow this `Protocol` docstring shape: state
what fields are read with `.get()`, and why the signature is zero-argument or narrow.

---

### `src/hayes_verify/demo1a_control_evaluators.py` (service, transform — the phase's one genuinely new logic)

**Analog:** `src/hayes_verify/demo1a_applicability_resolution.py` (role/shape match) +
`demo1a_evidence_acquisition.py` (mechanics to reuse)

**Module docstring pattern — naming the ruling behind an "always X" design choice** (measured,
`demo1a_applicability_resolution.py:18-28`): when a module's output looks suspiciously uniform (here:
every evidence-quality stop resolves to outcome `UNSUPPORTED`), the docstring should name the
developer ruling behind it (D25-01) and the falsifiability check that proves the branches are
genuinely reachable (D25-06's `_defective_`-prefixed RED cases play the role
`RECOGNISED_NOT_APPLICABLE_RULE_KIND`'s reachability fixture plays here).

**Closed-vocabulary-with-derived-half pattern** (measured, `demo1a_applicability_resolution.py:226-251`):
```python
RESOLUTION_CODES: Final[tuple[str, ...]] = (
    EMS_SOURCE_REFUSED_AS_AUTHORITY,
    EMS_SOURCE_DOCUMENT_UNREADABLE,
    # ...
    RESOLVED_NOT_APPLICABLE,
    RESOLVED_APPLICABLE,
)
SOURCE_UNREAD_CODES: Final[frozenset[str]] = frozenset({EMS_SOURCE_REFUSED_AS_AUTHORITY})
SOURCE_READ_CODES: Final[frozenset[str]] = frozenset(RESOLUTION_CODES) - SOURCE_UNREAD_CODES
```
Copy this shape exactly for D25-01's four condition codes: declare
`EVIDENCE_MISSING, EVIDENCE_UNSUPPORTED, EVIDENCE_CONFLICTING, EVIDENCE_INSUFFICIENT` as a single
`Final[tuple[str, ...]]` **in the fixed precedence order the ruling states** (UNSUPPORTED > MISSING >
CONFLICTING > INSUFFICIENT), and derive any subset (e.g. "codes requiring
`unresolved_conditions`") from that tuple rather than restating it.

**`CAPABILITY_CONTROL_GATES` — pairing every declared capability with its enforcing test by name**
(measured, `demo1a_applicability_resolution.py:253-286`):
```python
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("applicability_refusal", "test_the_refusal_precedence_is_first_match_wins"),
    ("RESOLUTION_CODES", "test_every_declared_resolution_code_is_observed_by_a_named_leg"),
    # ...
)
```
This is the direct, already-built precedent for CLAUDE.md's threat-model rule ("a mitigation must
name what enforces it") made executable inside the module itself, not just in the plan's threat
register. `demo1a_control_evaluators.py` should carry the same table, naming D25-01's four
condition-code precedence, D25-06's `test_no_governed_outcome_raises_uncaught`, and D25-07's
determinism check by real top-level test-function names.

**Precedence-walk, first-match-wins, one governed-record-per-call pattern** (measured,
`demo1a_applicability_resolution.py:911-1011`, `resolve_control_applicability`): the function
signature, keyword-only optional inputs, "walks `RESOLUTION_CODES` in precedence order, first match
wins" docstring sentence, and the terminal-return contract are the exact shape D25-01's
`(condition_code, predicate)` chain over MISSING/CONFLICTING/INSUFFICIENT/UNSUPPORTED should follow:
```python
def resolve_control_applicability(
    control_id: str,
    *,
    ems_commit: str,
    ems_repository_root: Path,
    target_classification: dict[str, str] | None = None,
) -> dict:
    """... Otherwise walks `RESOLUTION_CODES` in precedence order, first match wins, and returns
    a record carrying `control_id`, `applicability`, `code`, `applicability_rule_citations`, ...
    """
```
Note the sharp distinction this module draws between a **precondition failure** (raises
`ApplicabilityPreconditionError` for a malformed *caller* argument, before any refusal code is
decided) and a **governed refusal** (returns a coded record, never raises). D25-06's
"none raises uncaught" requirement is about the second category only — a malformed evaluator input
from the seam itself (not the caller's control_id/commit arguments) must still resolve to a governed
condition code per EVALUATE-02, so do not import the precondition-exception shape for evidence-record
malformation; that case is exactly what `EVIDENCE_MISSING`/`EVIDENCE_CONFLICTING` exist to express
as a *result*, not an exception.

**Derived-tuple pattern reused for the D25-01 chain** — same shape as the collectors' analog, applied
to evaluators (measured, `demo1a_evidence_acquisition.py:176-194,728-736`):
```python
namespace = globals()
for code, predicate in _ACQUISITION_CHECKS:
    answer = bool(namespace[predicate](state))
    checks.append({"code": code, "predicate": predicate, "answer": answer})
    if not answer and primary_reason is None:
        primary_reason = code
```
Apply this exact walk-and-first-match idiom to D25-01's four-condition chain, with the caveat that
here `not answer` should mean "this condition's predicate fired" (i.e. the predicate returns True
when the condition applies, not when it passed), so name the predicates and their polarity
explicitly in the evaluator module — do not silently invert the acquisition module's "passed"
polarity.

**Closed-vocabulary outcome import** (measured, `src/hayes_verify/demo1a_contracts.py:274-285`
region, `import` block lines 29-40): `CONTROL_OUTCOMES` is the single source of truth for the
`"UNSUPPORTED"` literal. RESEARCH.md's Open Question 1 leaves the choice between importing
`demo1a_contracts` (wide closure) or a local literal (narrow closure, D25-04's "narrow inputs"
spirit) to the plan — cite this exact tradeoff in the module's own import-allowlist docstring
sentence, the way every other `demo1a_*` module states its rationale.

---

### `tests/test_demo1a_control_collectors.py` (test, request-response — import-closure + binding-table)

**Analog:** `tests/test_demo1a_evidence_acquisition.py` (import-closure + no-providers pair) and
`tests/test_demo1a_platform_evidence_provider.py` (wider-allowlist variant)

**Import pattern** (measured, `tests/test_demo1a_evidence_acquisition.py:12-45`):
```python
from __future__ import annotations

from pathlib import Path
from typing import Final, Protocol

from test_aa4_launcher_purity import (
    # ALLOWED_IMPORTS, FORBIDDEN_CALLS, assert_pure, import_closure, etc.
)
from test_demo1a_target_resolution import (
    # shared helper imports, if any are reused
)

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_evidence_acquisition as acquisition
```
The collectors test file needs the equivalent: `from test_aa4_launcher_purity import FIRST_PARTY,
import_closure` (RESEARCH.md's Pattern 3), and `from hayes_verify import demo1a_control_collectors
as collectors`.

**Wider-allowlist import-closure test** (measured verbatim,
`tests/test_demo1a_platform_evidence_provider.py:247-276`, the pattern RESEARCH.md's own excerpt
already identifies as the correct precedent — NOT `assert_pure`'s hardcoded
`{"__future__", "typing"}`):
```python
PLATFORM_PROVIDER_ALLOWED_IMPORTS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "json", "hashlib", "pathlib"}
)
_NETWORK_CAPABLE_MODULES: Final[frozenset[str]] = frozenset(
    {"socket", "ssl", "http", "urllib", "urllib3", "requests", "httpx",
     "ftplib", "smtplib", "asyncio", "subprocess"}
)

def test_the_platform_provider_import_closure_carries_no_network_capable_import() -> None:
    tops, _dynamic = import_closure(_PROVIDER_SOURCE_PATH, _PROVIDER_MODULE_NAME)
    assert tops <= PLATFORM_PROVIDER_ALLOWED_IMPORTS, tops - PLATFORM_PROVIDER_ALLOWED_IMPORTS
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES


def test_the_purity_analyser_is_the_launcher_gates_analyser() -> None:
    assert import_closure is test_aa4_launcher_purity.import_closure
```
For the collectors module, per RESEARCH.md's Pattern 3: `COLLECTOR_ALLOWED_IMPORTS = frozenset(
{"__future__", "typing", "hayes_verify"})`, plus a RED leg from a planted disallowed import
(`test_the_import_closure_check_fires_on_a_planted_network_import`, measured,
`tests/test_demo1a_evidence_acquisition.py:286-297`, same tmp_path-fragment-built-source technique).

**"Does not import its providers" direct-statement test** (measured verbatim,
`tests/test_demo1a_evidence_acquisition.py:480-491`):
```python
def test_evidence_acquisition_does_not_import_its_providers() -> None:
    """T-24-90: the direct statement of the fact the import-closure gate proves by implication."""
    source = _ACQUISITION_SOURCE_PATH.read_text(encoding="utf-8")
    assert _provider_imports(source) == set()
    assert "demo1a_profile_approval_gate" in source
```
This is the exact precedent for T-25-04 in RESEARCH.md's threat register — a
`test_the_collector_does_not_import_the_repository_or_platform_providers_directly`-style test, with
its own non-vacuity leg
(`test_the_non_import_check_fires_on_a_planted_provider_import`, lines 493-505, tmp_path-fragment
technique).

**Docstring-honesty enforcement pattern (the narrow-claim / other-half discipline)** (measured,
`tests/test_demo1a_evidence_acquisition.py:413-478`): both
`test_evidence_acquisition_import_closure_is_allowlisted`'s own docstring stating precisely what the
gate does and does not prove, and a **second test**
(`test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half`) that reads
`__doc__` and asserts the exact sentences are present. Copy this pair if the collectors' import gate
similarly needs a stated caveat about what it does not see.

---

### `tests/test_demo1a_control_evaluators.py` (test, request-response — parametrized precedence, RED-observed defectives)

**Analog:** `tests/test_demo1a_applicability_resolution.py`

**`CAPABILITY_CONTROL_GATES` cross-check pattern** — copy the discipline (not the literal table)
from `demo1a_applicability_resolution.py:253-286`: every capability constant/function the evaluator
module declares must be paired with a real top-level test function name, checked by `ast` rather
than substring search (per that module's own comment at line 256-258: "checked by `ast` rather than
by substring search"). This is the enforcing mechanism the plan should point every CLAUDE.md
threat-model `mitigate` row at.

**Determinism test precedent** (cited in RESEARCH.md, `tests/test_aa4_run_record_sink.py:250-270`,
not independently re-read this session since RESEARCH.md already measured it directly): a
"two runs over the same input produce byte-identical canonical JSON, with an unsorted-order RED leg"
test. D25-07's determinism check over the evaluator's `control_result` tuple should follow this
exact shape, using `demo1a_contracts.canonical_json_bytes` (measured present,
`src/hayes_verify/demo1a_contracts.py:515`).

**RED-observed `_defective_`-prefixed case + `test_no_governed_outcome_raises_uncaught` pattern**
(D25-06, mechanically modeled on `_call_seam`'s total-wrapper contract, `demo1a_evidence_acquisition.py:291-310`
above): commit a deliberately broken evaluator/fixture under a name prefixed `_defective_`, never
register it in the binding table, and drive it through the public entry point in a parametrized test
asserting a result object, never a raised exception. Quote each such RED observation's failing
assertion and runner summary line verbatim in `25-RED-OBSERVATIONS.md` before turning it GREEN
(see below).

---

### `tests/test_demo1a_phase_governance.py` (existing file, module-count pin widened twice)

**This is an edit to an existing analog, not a new-file pattern.** The exact test to widen is
`test_every_shipped_demo1a_module_is_reached_by_the_scanner` (measured,
`tests/test_demo1a_phase_governance.py:199-238`):
```python
def test_every_shipped_demo1a_module_is_reached_by_the_scanner() -> None:
    reached = {path.name for path in _scanned_paths()}
    expected_modules = {
        "demo1a_git_reader.py",
        # ... 14 more, alphabetically unordered, one per line, each with a "plan NN-NN added" comment
        "demo1a_evidence_acquisition.py",
    }
    missing = sorted(expected_modules - reached)
    assert missing == [], f"shipped demo1a modules not reached by the scanner: {missing}"

    module_paths = [
        path for path in _scanned_paths()
        if path.suffix == ".py" and path.parent.name == "hayes_verify"
    ]
    assert len(module_paths) == 15, sorted(p.name for p in module_paths)
```
D25-03's ruling requires this widened **twice**, each time in the plan that ships the module, RED
first: add `"demo1a_control_collectors.py"` to `expected_modules` and bump `== 15` to `== 16` in the
collectors plan (observe the RED — `missing == ["demo1a_control_collectors.py"]` and
`assert 15 == 16` failing — before the module file exists, quote it in `25-RED-OBSERVATIONS.md`);
repeat for `"demo1a_control_evaluators.py"` and `16 -> 17` in the evaluators plan. Follow the
existing table's own style: one new set-literal line, plus a one-clause addition to the docstring's
"plan NN-NN added `module.py`" enumeration (lines 200-211) naming the new plan.

**Non-vacuity precedent already in the same file** (measured, lines 186-196,
`test_the_scanner_reach_check_fires_on_a_withheld_plan`): if the plan wants an equivalent
non-vacuity leg for the module-count pin itself, this withheld-name technique is the file's own
established shape — `reached - {withheld}`, then assert the withheld name is reported missing.

---

### `.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md` (doc, append-only)

**Analog:** `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md`

**Header and append-only contract** (measured verbatim, lines 1-9):
```markdown
# Phase 25 RED observations

This file is Phase 25's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, and one failing assertion verbatim.

The file is append-only (standing constraint per D25-06 / every Phase 25 plan). A later task adds a
dated `## 25-NN Task M -- <test names>` section at the end and never edits an earlier one; each
commit's `git diff --numstat HEAD~1 -- <this file>` deleted-lines column reads `0`.
```

**Per-observation section shape** (measured verbatim, lines 11-51, one instance shown; repeat this
exact four-part shape — dated header naming the executor and pre-task HEAD, the command, the
runner's own summary line, one verbatim failing assertion, then the post-fix summary line):
```markdown
## 25-01 Task 1 -- <test names>

Date: 2026-09-22. Executor: gsd-executor for plan 25-01, HEAD `<sha>` before the task.

`<test_function_name>` was added to `tests/test_demo1a_control_collectors.py` before
`<production symbol>` existed in `src/hayes_verify/demo1a_control_collectors.py`, then run against
the tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_collectors.py -k "<filter>"

The runner's own summary line:

    N failed, M deselected in S.SSs

The failing assertion, verbatim:

    >       assert <expression>
    E       AssertionError: ...

After `<production symbol>` was implemented, the same command read:

    N passed in S.SSs
```
D25-06 requires a minimum of five such sections this phase (the four evidence-quality conditions
plus the D25-01 precedence fixture), each quoting its condition code in the failing assertion.

## Shared Patterns

### Exception containment (never raise a governed outcome)
**Source:** `src/hayes_verify/demo1a_evidence_acquisition.py:291-310` (`_call_seam`)
**Apply to:** Both new `src/` modules and `test_no_governed_outcome_raises_uncaught` in
`tests/test_demo1a_control_evaluators.py`. Every call that could raise on malformed evaluator input
(a record with an unhashable field, a non-string id) is wrapped so `Exception` never escapes; the
result is always a coded record.

### Import-closure proof, reused not re-implemented
**Source:** `tests/test_aa4_launcher_purity.py::import_closure` / `assert_pure`, reused via
`tests/test_demo1a_platform_evidence_provider.py:247-283`'s wider-allowlist pattern (not
`assert_pure`'s hardcoded `{"__future__", "typing"}` — the two new modules import `hayes_verify`
first-party, so `assert_pure` is too narrow; see RESEARCH.md Pattern 3 / Assumption A1).
**Apply to:** Both `tests/test_demo1a_control_collectors.py` and
`tests/test_demo1a_control_evaluators.py`, each pinning
`assert import_closure is test_aa4_launcher_purity.import_closure`.

### Chain-of-named-predicates, derived declaration, first-match-wins
**Source:** `src/hayes_verify/demo1a_evidence_acquisition.py:176-194,728-736` and
`src/hayes_verify/demo1a_applicability_resolution.py:226-251,955-983`
**Apply to:** `demo1a_control_evaluators.py`'s D25-01 four-condition precedence chain
(UNSUPPORTED > MISSING > CONFLICTING > INSUFFICIENT). Declare the code tuple once, in ruled
precedence order; derive any subset by comprehension; walk it through `globals()` so a rebinding is
observed at call time, first falsey/matching predicate wins.

### Capability-to-test cross-reference table (the CLAUDE.md threat-model rule, made executable)
**Source:** `src/hayes_verify/demo1a_applicability_resolution.py:253-286`
(`CAPABILITY_CONTROL_GATES`, `ast`-checked against real top-level test names)
**Apply to:** Both new `src/` modules. This is the strongest available precedent for satisfying
CLAUDE.md's "a mitigation must name what enforces it" rule inside the code itself, not only in the
plan's `<threat_model>` prose — every plan's STRIDE register `mitigate` row should cite one of these
table entries (existing or newly added) rather than free prose.

### Module-count governance pin, widened RED-first
**Source:** `tests/test_demo1a_phase_governance.py:199-238`
**Apply to:** Two commits this phase (collectors plan, then evaluators plan), each observed RED in
`25-RED-OBSERVATIONS.md` before the widening commit, per D25-03.

### Append-only RED-observation ledger
**Source:** `.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md`
**Apply to:** `25-RED-OBSERVATIONS.md`, minimum five sections per D25-06, `git diff --numstat
HEAD~1 -- 25-RED-OBSERVATIONS.md` deleted-lines column must read `0` at every commit.

### Banned discovery-scanner token constraint (D24-01) — never restate, always locate
**Source:** `src/hayes_verify/demo0_component_discovery.py`'s `DECLARED_COMPONENTS` table
(measured location only, ~lines 184-280; tokens deliberately not quoted here per D24-01's own
stated hazard and this task's explicit instruction)
**Apply to:** Both new `src/` modules, every function/constant/field name in them, and this
PATTERNS.md itself (already compliant — no token quoted above). Enforcement command: run the full
`tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py` set after each new module exists
(measured baseline **1133 passed**; re-verify at each module addition per RESEARCH.md Pitfall 2/3).

## No Analog Found

None. Every file in this phase's surface has a strong, directly-measured, same-role analog already
in the tree (Phases 22 and 24 built exactly this "frozen-seam-in, coded-result-out" shape twice
before). This phase's only genuinely novel logic — the D25-01 four-condition evidence-quality
judgement itself — has no prior analog in this codebase (per RESEARCH.md's own Summary: "no existing
result vocabulary in `src/hayes_verify/` names any of the four evidence-quality conditions"), so its
precedence-chain *mechanics* are copied from `demo1a_applicability_resolution.py` /
`demo1a_evidence_acquisition.py` while its actual condition logic is new, phase-25 domain work with
no codebase precedent to crib from.

## Metadata

**Analog search scope:** `src/hayes_verify/demo1a_*.py`, `tests/test_demo1a_*.py`,
`tests/test_aa4_launcher_purity.py`, `.planning/phases/24-*/24-RED-OBSERVATIONS.md`,
`.planning/phases/25-*/25-{CONTEXT,RESEARCH}.md`
**Files scanned (read or grepped directly this session):**
`src/hayes_verify/demo1a_evidence_acquisition.py`,
`src/hayes_verify/demo1a_applicability_resolution.py`,
`src/hayes_verify/demo1a_contracts.py` (import block + symbol locations only),
`tests/test_demo1a_phase_governance.py`,
`tests/test_demo1a_platform_evidence_provider.py`,
`tests/test_demo1a_evidence_acquisition.py`,
`.planning/phases/24-target-resolution-fixture-acquisition/24-RED-OBSERVATIONS.md`,
`.planning/phases/25-deterministic-collectors-evaluators/25-CONTEXT.md`,
`.planning/phases/25-deterministic-collectors-evaluators/25-RESEARCH.md`
**Pattern extraction date:** 2026-09-22
