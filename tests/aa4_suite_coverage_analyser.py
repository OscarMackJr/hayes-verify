"""D5-01/02/03's behaviour-coupled reason-code coverage analyser.

**What this module measures.** Every one of the four AA4 modules' own frozen reason-code
vocabularies (LAUNCH_/RUNTIME_/EVIDENCE_/ORCH_, D-16) is read from the imported module object at
run time -- never hand-enumerated (T-2-43's shape, the mistake this analyser exists to avoid). A
code counts as covered only when a single `test_*` function in the derived test surface both names
it -- in an `assert` in that function's own body, or in that function's own
`@pytest.mark.parametrize` decorator argument -- and drives the owning module's public governed
entry point, either directly or through exactly one level of same-file helper indirection (D5-03).
Anything short of that -- naming without driving, driving without naming, or naming only under a
negated comparison -- is not coverage; it is the exact `test_reason_vocabulary_is_internally_
consistent` false-green shape this analyser is built to refuse.

**CR-01's connectedness rule.** Naming and driving are not two independent predicates over the same
function body: a code named in an `assert` counts as positive only when that *same assert's* test
expression also references a name the function's own entry-point-driving call bound, or one of the
function's own parameters. The bound-name set is seeded from every `ast.Assign`/`ast.AnnAssign` in
the function's own body whose value calls an allowlisted entry point (directly, or through the same
one-level same-file helper indirection D5-03 already defines), then propagated to a fixpoint: any
assignment whose value references an already-bound name binds its own targets too. This transitive
step is local to one function body -- it does not resolve data flow through a helper's own return
value beyond the existing one-level call rule -- and it is load-bearing: without it, the genuine
`codes = _orch_codes(outcome)` shape (an assert two names away from the driving call) would be
misreported as disconnected. A `@pytest.mark.parametrize` reference is exempt from this per-assert
check and remains connected whenever the function drives, because the verified real case
`test_broken_clock_never_reports_unexpired` supplies its code that way with no assert-level data
dependency on it at all.

**Three AST node forms, not one (the correction to 05-RESEARCH.md/05-PATTERNS.md).** A code
reference can appear as an `ast.Constant` string, an `ast.Name` (bare import), or an `ast.Attribute`
(`module.CODE` / decorator-qualified access). `tests/test_aa4_real_evidence.py`'s parametrize-fed
clock case names its code as an `ast.Attribute`, not an `ast.Constant`; matching only `ast.Constant`
would report nearly every code in the suite as uncovered. All three forms are unambiguous references
to the same code because D-16 guarantees every reason constant's value equals its own name.

**A second necessary condition beyond D5-02/D5-03, stated and justified here rather than silently
applied.** ROADMAP criterion 2 requires each governed-stop condition to have "at least one
*dedicated* test -- not only a success-path test." `assert CODE not in codes` asserts that a stop
did *not* fire; it is a positive-path assertion wearing the target code's name, and it cannot be the
dedicated test for that stop. This analyser therefore records a name whose only assert-level
reference is negated (`not in`, `!=`, or wrapped in `ast.UnaryOp(ast.Not, ...)`) as
`CoverageReport.negative_only` rather than as covered, even when the same function also drives the
owning module's entry point. A `parametrize` decorator reference carries no polarity of its own --
it always counts as positive -- because the verified real case
(`tests/test_aa4_real_evidence.py::test_broken_clock_never_reports_unexpired`) supplies its codes
that way and is a genuine dedicated test.

**One level of same-file helper indirection, and no more (05-RESEARCH.md's explicit
recommendation).** A function is judged to drive an entry point when its own body calls it directly,
or when its own body calls a module-level helper defined in the same test file whose own body calls
it. This is the smallest rule that classifies `_run` (`tests/test_aa4_real_evidence.py:131`)
correctly without doing general call-graph resolution; two levels of indirection are deliberately
out of the rule's reach (a documented bound, not an oversight).

**No `__all__` exists in any of the four modules (confirmed by grep), so the public governed
entry-point allowlist below is a hand-maintained per-module set, not derived.** It was built from
the top-level functions each module's own existing tests actually call to drive a governed result,
deliberately excluding purely descriptive helpers that build or describe state without producing a
governed-stop outcome. `tests/test_aa4_suite_analyser.py` validates this allowlist empirically
against the live tree and pins its boundary with a named test asserting none of the excluded
descriptive helpers ever appears in it.

Import only the standard library and `hayes_verify`. No `pytest` import -- this is a support module
consumed by test modules, not a test module itself.
"""

from __future__ import annotations

import ast
import importlib
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})

MODULE_REASON_PREFIXES: dict[str, str] = {
    "aa4_github_app_launcher": "LAUNCH_",
    "aa4_live_runtime": "RUNTIME_",
    "aa4_real_evidence": "EVIDENCE_",
    "aa4_run_orchestration": "ORCH_",
}

# The per-module public governed entry-point allowlist (D5-03). Hand-maintained because no
# module defines `__all__`; validated empirically against the existing AA4 tests in
# tests/test_aa4_suite_analyser.py, which also pins the exclusion of the remaining
# deliberately-omitted descriptive helpers (build/describe functions that construct or narrate
# state without themselves producing a governed-stop outcome).
#
# Task 2 (05-07-PLAN.md CR-01 closure) widened this allowlist by three guard functions, each the
# sole producer of a governed-stop code CR-01's tightened connectedness rule found structurally
# unreachable via any *public* governed entry point:
#   - aa4_run_orchestration.describe_execution_state: sole producer of
#     ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED (aa4_run_orchestration.py:404); driven by
#     tests/test_aa4_run_orchestration.py::test_execution_state_and_result_state_are_not_interchangeable
#   - aa4_run_orchestration.describe_result_state: sole producer of
#     ORCH_RESULT_STATE_SUBSTITUTION_REFUSED (aa4_run_orchestration.py:415); driven by both
#     tests/test_aa4_run_orchestration.py::test_execution_state_and_result_state_are_not_interchangeable
#     and tests/test_aa4_suite_governed_stops.py::test_result_state_guard_refuses_a_non_result_state_value
#   - aa4_live_runtime.describe_frozen_target_binding: sole producer of
#     RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED (aa4_live_runtime.py:323); driven by
#     tests/test_aa4_live_runtime.py::test_binding_and_live_source_are_not_interchangeable
# Each of these three tests already binds the guard's own return value to a local name and asserts
# the refusal code against that bound name -- CR-01's connectedness rule was already satisfiable by
# the shipped tests; only the allowlist itself was too narrow to recognise the drive. This is the
# same pairing `tests/test_aa4_suite_analyser.py::test_the_entry_point_allowlist_excludes_the_
# descriptive_helpers`'s own docstring names as the sanctioned widening path -- removed from that
# exclusion set in the same commit as this widening.
MODULE_ENTRY_POINTS: dict[str, frozenset[str]] = {
    "aa4_github_app_launcher": frozenset({"build_github_app_binding"}),
    "aa4_live_runtime": frozenset(
        {
            "build_ctrl039_runtime_binding",
            "reconstruct_frozen_target_binding",
            "build_evidence_request",
            "describe_frozen_target_binding",
        }
    ),
    "aa4_real_evidence": frozenset({"acquire_governed_evidence"}),
    "aa4_run_orchestration": frozenset(
        {
            "seal_blocked_run",
            "evaluate_run_authorization",
            "classify_upstream_envelope",
            "aggregate_underlying_results",
            "evaluate_clock",
            "describe_execution_state",
            "describe_result_state",
        }
    ),
}


def module_owned_reason_codes(module_name: str) -> frozenset[str]:
    """Import `hayes_verify.<module_name>` and return every attribute name that starts with that
    module's own prefix and whose value equals its own name (D-16). Never a hand-written list."""
    prefix = MODULE_REASON_PREFIXES[module_name]
    module = importlib.import_module(f"hayes_verify.{module_name}")
    codes = frozenset(
        name for name in vars(module) if name.startswith(prefix) and getattr(module, name) == name
    )
    assert codes, f"{module_name}: derived reason-code vocabulary is empty -- vacuous derivation"
    return codes


def derive_test_surface() -> tuple[Path, ...]:
    """Every `tests/test_aa4_*.py`, sorted, derived from the tree -- excluding `__pycache__`,
    `.pytest-temp` (`--basetemp=.pytest-temp` puts `tmp_path` inside the repository and this
    construct has already bitten a tree derivation once, `tests/test_aa4_live_runtime_purity.py:265`),
    `.venv`, and `.git`."""
    tests_dir = REPO_ROOT / "tests"
    discovered = [
        path
        for path in sorted(tests_dir.rglob("test_aa4_*.py"))
        if path.is_file() and not any(part in _IGNORED_DIRS for part in path.parts)
    ]
    assert discovered, "test surface derivation found nothing -- vacuous derivation"
    return tuple(discovered)


def _codes_in_node(node: ast.AST, target_codes: frozenset[str]) -> list[str]:
    """Every code in `target_codes` referenced anywhere inside `node`, as an `ast.Constant` string,
    an `ast.Name`, or an `ast.Attribute` -- the three node forms `<correction_to_research>` in
    05-02-PLAN.md requires."""
    found: list[str] = []
    for child in ast.walk(node):
        if (
            isinstance(child, ast.Constant)
            and isinstance(child.value, str)
            and child.value in target_codes
        ):
            found.append(child.value)
        elif isinstance(child, ast.Name) and child.id in target_codes:
            found.append(child.id)
        elif isinstance(child, ast.Attribute) and child.attr in target_codes:
            found.append(child.attr)
    return found


def _polarity_refs(
    expr: ast.AST, target_codes: frozenset[str], negated: bool = False
) -> list[tuple[str, str]]:
    """Yield (code, polarity) for every code reference inside `expr`, tracking negation through
    `ast.UnaryOp(ast.Not, ...)`, `ast.BoolOp`, and `ast.Compare`'s `NotIn`/`NotEq` operators."""
    if isinstance(expr, ast.UnaryOp) and isinstance(expr.op, ast.Not):
        return _polarity_refs(expr.operand, target_codes, not negated)
    if isinstance(expr, ast.BoolOp):
        refs: list[tuple[str, str]] = []
        for value in expr.values:
            refs.extend(_polarity_refs(value, target_codes, negated))
        return refs
    if isinstance(expr, ast.Compare):
        refs = []
        operands = [expr.left, *expr.comparators]
        for index, op in enumerate(expr.ops):
            op_negates = isinstance(op, (ast.NotIn, ast.NotEq))
            polarity = "negative" if (negated ^ op_negates) else "positive"
            for operand in (operands[index], operands[index + 1]):
                for code in _codes_in_node(operand, target_codes):
                    refs.append((code, polarity))
        return refs
    polarity = "negative" if negated else "positive"
    return [(code, polarity) for code in _codes_in_node(expr, target_codes)]


_CONTROL_FLOW_BODY_FIELDS = ("body", "orelse", "finalbody")


def _statements_in_function(func_node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[ast.stmt]:
    """Every statement in `func_node`'s own body, recursing into control-flow blocks (`if`/`for`/
    `while`/`with`/`try`) but never into a nested function, async function, or class definition --
    "in that function's own body" (D5-02), not in a helper it calls."""
    statements: list[ast.stmt] = []
    stack: list[ast.stmt] = list(func_node.body)
    while stack:
        stmt = stack.pop()
        statements.append(stmt)
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        for field_name in _CONTROL_FLOW_BODY_FIELDS:
            stack.extend(getattr(stmt, field_name, None) or [])
        for handler in getattr(stmt, "handlers", None) or []:
            stack.extend(handler.body)
    return statements


def _is_parametrize_decorator(decorator: ast.expr) -> bool:
    return (
        isinstance(decorator, ast.Call)
        and isinstance(decorator.func, ast.Attribute)
        and decorator.func.attr == "parametrize"
    )


def _function_named_codes(
    func_node: ast.FunctionDef | ast.AsyncFunctionDef,
    target_codes: frozenset[str],
    connected_names: frozenset[str],
) -> tuple[set[str], set[str]]:
    """Return (positively_named, negative_only) codes for this one function, per D5-02/D5-03, this
    module's negative-only tightening, and CR-01's connectedness rule: a positive assert reference
    counts only when that same assert's own test expression also references a name in
    `connected_names` (a name bound, directly or transitively, from an entry-point-driving call, or
    one of the function's own parameters). A `parametrize` decorator reference is exempt from this
    per-assert check -- see the module docstring for why. Negative-polarity handling is unchanged: a
    code whose only assert reference is negated is never positive regardless of connectedness."""
    positive: set[str] = set()
    negative_candidates: set[str] = set()
    for stmt in _statements_in_function(func_node):
        if not isinstance(stmt, ast.Assert):
            continue
        referenced_names = {node.id for node in ast.walk(stmt.test) if isinstance(node, ast.Name)}
        connected = bool(referenced_names & connected_names)
        for code, polarity in _polarity_refs(stmt.test, target_codes):
            if polarity == "positive":
                if connected:
                    positive.add(code)
            else:
                negative_candidates.add(code)
    for decorator in func_node.decorator_list:
        if _is_parametrize_decorator(decorator):
            positive.update(_codes_in_node(decorator, target_codes))
    negative_only = negative_candidates - positive
    return positive, negative_only


def _called_names(func_node: ast.FunctionDef | ast.AsyncFunctionDef) -> set[str]:
    """Every callee name (`ast.Name.id`) or attribute (`ast.Attribute.attr`) called anywhere in
    `func_node`'s own body -- never inside a nested function, async function, or class definition.
    `_statements_in_function` appends a nested def to its result (for naming's own use) before
    refusing to descend into it; WR-01's fix is this loop skipping those statement types itself, so
    a defined-but-never-invoked nested function can never credit a drive it does not perform."""
    names: set[str] = set()
    for stmt in _statements_in_function(func_node):
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        for node in ast.walk(stmt):
            if not isinstance(node, ast.Call):
                continue
            target = node.func
            if isinstance(target, ast.Name):
                names.add(target.id)
            elif isinstance(target, ast.Attribute):
                names.add(target.attr)
    return names


def _call_drives_entry_point(
    name: str,
    top_level_funcs: dict[str, ast.FunctionDef | ast.AsyncFunctionDef],
    allowlist: frozenset[str],
    calling_func: ast.FunctionDef | ast.AsyncFunctionDef,
) -> bool:
    """True when `name` is itself an allowlisted entry point, or a same-file top-level helper
    (exactly one level, never more) whose own body calls one. The one shared definition of
    "drives an entry point", reused by both `_function_drives_entry_point` (whole-function driving)
    and `_entry_point_bound_names` (CR-01's per-assignment connectedness seed) so the two
    predicates can never silently diverge from each other again."""
    if name in allowlist:
        return True
    helper = top_level_funcs.get(name)
    if helper is None or helper is calling_func:
        return False
    return bool(_called_names(helper) & allowlist)


def _function_drives_entry_point(
    func_node: ast.FunctionDef | ast.AsyncFunctionDef,
    top_level_funcs: dict[str, ast.FunctionDef | ast.AsyncFunctionDef],
    allowlist: frozenset[str],
) -> bool:
    """True when `func_node`'s own body calls an allowlisted entry point directly, or calls a
    same-file top-level helper (exactly one level, never more) whose own body calls one."""
    called = _called_names(func_node)
    return any(_call_drives_entry_point(name, top_level_funcs, allowlist, func_node) for name in called)


def _own_parameter_names(func_node: ast.FunctionDef | ast.AsyncFunctionDef) -> set[str]:
    """Every name `func_node` binds as its own parameter (positional-only, positional-or-keyword,
    keyword-only, `*args`, `**kwargs`) -- part of CR-01's connectedness rule, per the plan."""
    args = func_node.args
    names = {arg.arg for arg in (*args.posonlyargs, *args.args, *args.kwonlyargs)}
    if args.vararg is not None:
        names.add(args.vararg.arg)
    if args.kwarg is not None:
        names.add(args.kwarg.arg)
    return names


def _assign_targets(stmt: ast.Assign | ast.AnnAssign) -> list[str]:
    """Every `ast.Name` target this one assignment binds -- a plain name, or a name inside a
    `ast.Tuple`/`ast.List` unpacking target (the real
    `binding, codes, _detail = reconstruct_frozen_target_binding(...)` shape)."""
    raw_targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
    names: list[str] = []
    for target in raw_targets:
        if isinstance(target, ast.Name):
            names.append(target.id)
        elif isinstance(target, (ast.Tuple, ast.List)):
            names.extend(elt.id for elt in target.elts if isinstance(elt, ast.Name))
    return names


def _entry_point_bound_names(
    func_node: ast.FunctionDef | ast.AsyncFunctionDef,
    top_level_funcs: dict[str, ast.FunctionDef | ast.AsyncFunctionDef],
    allowlist: frozenset[str],
) -> set[str]:
    """CR-01's connectedness seed. Names bound, directly or transitively, from an entry-point-
    driving call in `func_node`'s own body (never a nested scope -- `_statements_in_function`'s own
    rule). Seeded from every `ast.Assign`/`ast.AnnAssign` whose value contains an `ast.Call` that
    `_call_drives_entry_point` accepts; then propagated to a fixpoint -- any assignment whose value
    references an already-bound `ast.Name` binds its own targets too. This transitive step is what
    correctly classifies the genuine `codes = _orch_codes(outcome)` shape: without it, only the
    call's own immediate result name would be recognised."""
    assigns: list[ast.Assign | ast.AnnAssign] = [
        stmt
        for stmt in _statements_in_function(func_node)
        if isinstance(stmt, (ast.Assign, ast.AnnAssign)) and stmt.value is not None
    ]

    def _value_drives(value: ast.expr) -> bool:
        for node in ast.walk(value):
            if not isinstance(node, ast.Call):
                continue
            callee = node.func
            name = (
                callee.id
                if isinstance(callee, ast.Name)
                else callee.attr
                if isinstance(callee, ast.Attribute)
                else None
            )
            if name is not None and _call_drives_entry_point(
                name, top_level_funcs, allowlist, func_node
            ):
                return True
        return False

    bound: set[str] = set()
    for stmt in assigns:
        if _value_drives(stmt.value):
            bound.update(_assign_targets(stmt))

    changed = True
    while changed:
        changed = False
        for stmt in assigns:
            referenced = {node.id for node in ast.walk(stmt.value) if isinstance(node, ast.Name)}
            if not referenced & bound:
                continue
            for new_name in _assign_targets(stmt):
                if new_name not in bound:
                    bound.add(new_name)
                    changed = True

    return bound


@dataclass(frozen=True)
class CoverageReport:
    covered: dict[str, str]
    covered_by: dict[str, tuple[str, ...]]
    uncovered: tuple[str, ...]
    negative_only: tuple[str, ...]
    named_but_not_driven: tuple[str, ...]


def analyse_coverage() -> CoverageReport:
    """Derive the 75-code expected set from the four modules themselves, walk the derived test
    surface once, and classify every code as covered (first covering `"tests/<f>.py::<fn>"` in
    sorted file/function order, so `covered`'s value is deterministic -- `covered_by` records every
    crediting location, not only the first, per WR-08), negative-only, named-but-not-driven, or
    uncovered.

    Connectedness (CR-01) is evaluated per owning module, not once per function: a code's
    entry-point-bound-name set depends on that code's own module's allowlist, and a single test
    function could in principle reference codes from more than one module."""
    owning_module: dict[str, str] = {}
    for module_name in MODULE_REASON_PREFIXES:
        for code in module_owned_reason_codes(module_name):
            owning_module[code] = module_name
    target_codes = frozenset(owning_module)
    codes_by_module: dict[str, frozenset[str]] = {
        module_name: frozenset(code for code, owner in owning_module.items() if owner == module_name)
        for module_name in MODULE_REASON_PREFIXES
    }

    covered: dict[str, str] = {}
    covered_by: dict[str, list[str]] = {code: [] for code in target_codes}
    negative_only: set[str] = set()
    named_but_not_driven: set[str] = set()

    for path in derive_test_surface():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        top_level_funcs: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {
            node.name: node
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        rel = path.resolve().relative_to(REPO_ROOT).as_posix()
        for name in sorted(top_level_funcs):
            if not name.startswith("test_"):
                continue
            func_node = top_level_funcs[name]
            location = f"{rel}::{name}"
            param_names = _own_parameter_names(func_node)
            for module_name, module_codes in codes_by_module.items():
                if not module_codes:
                    continue
                allowlist = MODULE_ENTRY_POINTS[module_name]
                bound_names = _entry_point_bound_names(func_node, top_level_funcs, allowlist)
                connected_names = frozenset(bound_names | param_names)
                positive, neg_only = _function_named_codes(func_node, module_codes, connected_names)
                drives = _function_drives_entry_point(func_node, top_level_funcs, allowlist)
                for code in sorted(positive):
                    if drives:
                        covered_by[code].append(location)
                        if code not in covered:
                            covered[code] = location
                    else:
                        named_but_not_driven.add(code)
                negative_only.update(neg_only)

    uncovered = tuple(sorted(target_codes - set(covered)))
    return CoverageReport(
        covered=dict(sorted(covered.items())),
        covered_by={code: tuple(sorted(locs)) for code, locs in sorted(covered_by.items())},
        uncovered=uncovered,
        negative_only=tuple(sorted(negative_only)),
        named_but_not_driven=tuple(sorted(named_but_not_driven)),
    )
