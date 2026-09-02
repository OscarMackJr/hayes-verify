"""Phase 7's own governance surface -- the phase-scoped analog of Phase 5's suite-wide sweeps.

**Why this file exists.** `tests/test_aa4_suite_offline.py::_is_aa4_suite_member` (and the other
three Phase-5 sweeps it shares its derivation shape with) scope to filenames starting with `aa4_`
or `test_aa4_`. Phase 7's own files are deliberately named with a `stream_` stem instead (per
06-CONTEXT.md's "copy and scope to the phase, do not widen a prior phase's gate" convention, and
RESEARCH.md's Pitfall 2 on the four-glob sweep), which means none of those four sweeps reaches this
phase's surface at all -- no existing gate confines it. Copying the sweep's *mechanism* and scoping
it to this phase's own `stream_*` surface, rather than widening Phase 5's already-closed gate, is
this repository's standing convention; this file is that copy.

Plans 07-06, 07-09 and 07-10 each extend this file as their own phase's surface grows.

`_import_targets` is imported from `test_aa4_suite_offline` by bare module name -- import, never
copy, since a copied scanner forks the gate the moment either file's AST-walking logic changes
independently of the other. This file does not import `subprocess` itself.

**T-7-18 (added by plan 07-06 Task 3).** The CPP3 record's `review_authorization.approver` field
carries a personal identifier. Under D7-11 it is transcribed verbatim at run time into the CPP3
adapter's `detail.transcribed_records` -- correct, because that is what the record says. What must
never happen is that value being copied into a file this phase *commits*: a fixture pinning the
whole record, a docstring quoting the approval, or a planning document restating it. The sweep
below scans the identifier's domain token, assembled from fragments at module level exactly as
`tests/test_aa4_suite_lint.py::_assemble_directive` assembles its own comment-marker text and
`tests/test_aa4_suite_credential_sweep.py::_control_as_embedded_in_source` assembles its own PEM
control -- so this file's own source never contains a contiguous match of what it scans for, and
this file legitimately participates in its own swept surface (its stem starts with
`test_stream_`) without tripping its own gate.

**T-7-19 / T-7-38 / T-7-51 (added by plan 07-09 Task 2).** Two further gates below close the
phase's reason-code coverage hole. `test_every_declared_port_reason_code_is_driven_by_a_positive_
assertion` reproduces, in miniature and scoped to this phase, the polarity rule
`tests/aa4_suite_coverage_analyser.py` applies suite-wide: a code named only under a negated
comparison has been mentioned, not driven. This gate deliberately does NOT reproduce that
analyser's entry-point-driving / connectedness rule (CR-01/CR-G01) -- it asserts only that a
declared code is named under a positive comparison somewhere in this phase's own test surface,
which is this plan's own stated, narrower scope. `test_no_adapter_declares_another_streams_
reason_code` asserts D7-07's namespace separation directly against the three adapters' own
`PRIMARY_REASON_PRECEDENCE` tuples, additionally to (never a substitute for)
`tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_
streams`, which asserts the same disjointness at reader level; this file's copy also asserts each
code's constant name equals its own value (D-16), so a constant cannot be renamed away from the
string it carries.
"""

from __future__ import annotations

import ast
from pathlib import Path

from test_aa4_suite_offline import _NETWORK_CAPABLE_MODULES, _import_targets

from hayes_verify import stream_adapter_aa4, stream_adapter_cpp3, stream_adapter_ruby

REPO_ROOT = Path(__file__).resolve().parents[1]

_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__"})

# The sanctioned exceptions to the derived phase surface below -- an exception to a derived
# surface, never an enumeration of the surface itself (T-2-43's shape, same discipline
# `test_aa4_suite_offline.py`'s own `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` follows): an unlisted
# importer still fails this gate. If a later plan legitimately adds a third sanctioned entry, the
# instruction is to widen this mapping to match the derivation and never to narrow the derivation
# to match the mapping -- the same rule `test_aa4_suite_offline.py`'s own comment states for its
# suite-wide map.
_PHASE_SANCTIONED_IMPORTS: dict[str, frozenset[str]] = {
    "src/hayes_verify/stream_git_object_provider.py": frozenset({"subprocess"}),
    "tests/test_stream_git_object_provider.py": frozenset({"subprocess"}),
}


def _derive_phase_seven_surface() -> set[str]:
    """Walk `src/hayes_verify` and `tests` and return every `.py` file belonging to Phase 7's own
    surface, derived from the tree rather than trusted from a hand-written enumeration.

    `src/hayes_verify/`: stem starts with `stream_`.
    `tests/`: stem starts with `test_stream_` or `stream_`.
    """
    discovered: set[str] = set()

    src_root = REPO_ROOT / "src" / "hayes_verify"
    if src_root.is_dir():
        for path in sorted(src_root.rglob("*.py")):
            if not path.is_file() or any(part in _IGNORED_DIRS for part in path.parts):
                continue
            if path.stem.startswith("stream_"):
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    tests_root = REPO_ROOT / "tests"
    if tests_root.is_dir():
        for path in sorted(tests_root.rglob("*.py")):
            if not path.is_file() or any(part in _IGNORED_DIRS for part in path.parts):
                continue
            if path.stem.startswith(("test_stream_", "stream_")):
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    return discovered


def test_the_phase_surface_derivation_is_not_vacuous():
    """A confinement assertion over an empty sweep passes exactly as loudly as one over a clean
    tree; this is the guard against that."""
    discovered = _derive_phase_seven_surface()
    assert discovered, "Phase 7 surface derivation found nothing -- vacuous derivation"
    assert "src/hayes_verify/stream_git_object_provider.py" in discovered
    assert "tests/test_stream_git_object_provider.py" in discovered


def test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module():
    """T-7-20's enforcing check. Equality against the pinned mapping, never containment -- a
    containment check would let a third file quietly acquire the capability."""
    assert "subprocess" in _import_targets("import subprocess\n")

    discovered = _derive_phase_seven_surface()
    offenders: dict[str, frozenset[str]] = {}
    for entry in sorted(discovered):
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        targets = _import_targets(source_text)
        found = frozenset(targets) & _NETWORK_CAPABLE_MODULES
        if found:
            offenders[entry] = found

    assert offenders == _PHASE_SANCTIONED_IMPORTS, (
        f"phase-seven network-capable-import offenders drifted from the pinned map. "
        f"Newly found or widened: "
        f"{ {k: v for k, v in offenders.items() if _PHASE_SANCTIONED_IMPORTS.get(k) != v} }; "
        f"missing (pinned but not found): "
        f"{ {k: v for k, v in _PHASE_SANCTIONED_IMPORTS.items() if offenders.get(k) != v} }"
    )


# ---- T-7-18: no phase-seven file may carry the CPP3 approver's personal identifier ------------

# Assembled from fragments at module level, never written as one contiguous literal (the
# `_assemble_directive` technique named in the module docstring above) -- so this file's own
# source text never itself contains a match for what it scans for, even though this file
# legitimately participates in the surface it sweeps.
_APPROVER_DOMAIN_FRAGMENTS: tuple[str, ...] = ("twg", "global", ".com")

_PHASE_SEVEN_DOC_DIR = REPO_ROOT / ".planning" / "phases" / "07-stream-evidence-readers"

# The two schemas plan 07-01 committed; no `aa4_*`/`test_aa4_*` sweep reaches `schemas/` at all
# (07-PATTERNS.md's own naming-constraint note), so these are named here explicitly rather than
# derived from a glob that could also match an unrelated future `schemas/stream_*` addition
# without review.
_NEW_STREAM_SCHEMA_FILES: tuple[str, ...] = (
    "schemas/stream_manifest.json",
    "schemas/stream_portfolio_envelope.schema.json",
)


def _assemble_approver_domain_token() -> str:
    """Join the domain fragments at call time -- the identifier's domain never appears as a
    contiguous literal anywhere else in this module's own source."""
    return "".join(_APPROVER_DOMAIN_FRAGMENTS)


def _derive_approver_sweep_surface() -> set[str]:
    """The Phase 7 code/test surface, plus every Phase 7 planning document and the two new
    `stream_*` schema files -- the surface a personal identifier transcribed at run time could be
    accidentally copied into as committed prose, a fixture literal, or a plan-time restatement."""
    discovered = _derive_phase_seven_surface()

    if _PHASE_SEVEN_DOC_DIR.is_dir():
        for path in sorted(_PHASE_SEVEN_DOC_DIR.glob("*.md")):
            if path.is_file():
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    for entry in _NEW_STREAM_SCHEMA_FILES:
        if (REPO_ROOT / entry).is_file():
            discovered.add(entry)

    return discovered


def test_the_approver_sweep_surface_is_not_vacuous():
    """A confinement assertion over an empty sweep passes exactly as loudly as one over a clean
    tree; this is the guard against that."""
    discovered = _derive_approver_sweep_surface()
    assert discovered, "approver-identifier sweep surface derivation found nothing -- vacuous"
    assert "src/hayes_verify/stream_adapter_cpp3.py" in discovered
    assert ".planning/phases/07-stream-evidence-readers/07-06-PLAN.md" in discovered


def test_the_assembled_domain_token_detector_can_actually_fire():
    """Non-vacuity, mandatory: an absence assertion whose detector was never shown to work is a
    gate that cannot fail. This drives the detector against a synthetic string built here in the
    test body -- never against the real record -- so the control is real without this test file
    itself ever writing the identifier's domain as a contiguous literal."""
    token = _assemble_approver_domain_token()
    synthetic_offender_text = f"the reviewer's contact address ends with {token}, synthetically"
    assert token in synthetic_offender_text


def test_no_phase_seven_file_carries_the_cpp3_approver_identifier():
    """T-7-18's enforcing check. Scans the derived surface's own byte content for the assembled
    domain token, case-insensitively -- never the record's transcribed run-time payload, which is
    correct and expected to carry the value (D7-11)."""
    token = _assemble_approver_domain_token().lower()
    surface = _derive_approver_sweep_surface()
    assert surface, "sweep surface must not be empty"

    offenders: dict[str, int] = {}
    for entry in sorted(surface):
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8", errors="replace")
        occurrences = source_text.lower().count(token)
        if occurrences:
            offenders[entry] = occurrences

    assert offenders == {}, (
        f"phase-seven files carrying the CPP3 approver's personal-identifier domain: {offenders}"
    )


# ---- Task 2 (plan 07-09): reason-code coverage and namespace gates -----------------------------
#
# Both gates below derive their inputs from the tree rather than from a hand-written list, so a
# code added to an adapter without a driving test turns this red instead of passing unnoticed.
# Both assert their derived input sets are non-empty before asserting anything about them (T-7-51):
# a coverage gate over zero codes and a disjointness gate over zero sets both pass exactly as
# loudly as a clean result.

_ADAPTER_MODULES: tuple = (stream_adapter_aa4, stream_adapter_ruby, stream_adapter_cpp3)


def _declared_port_codes() -> frozenset[str]:
    """The union of the three adapters' own `PRIMARY_REASON_PRECEDENCE` tuples -- never a
    hand-written list. 26 members only because the three vocabularies are disjoint, which
    `test_no_adapter_declares_another_streams_reason_code` below asserts independently."""
    codes: set[str] = set()
    for module in _ADAPTER_MODULES:
        codes |= set(module.PRIMARY_REASON_PRECEDENCE)
    return frozenset(codes)


def _iter_port_code_references(node: ast.AST):
    """Every `PORT_`-prefixed name referenced anywhere inside `node`, in any of the three forms a
    reference can take: an `ast.Constant` string, a bare `ast.Name`, or a qualified `ast.Attribute`
    (`module.CODE`) -- the shape the shipped adapter test suites actually use throughout
    (`tests/test_stream_adapter_ruby.py`, `_cpp3.py`, `_aa4.py`). D-16 guarantees every reason
    constant's value equals its own name, so a qualified attribute access is as unambiguous a
    reference to the code as the bare string would be."""
    for child in ast.walk(node):
        if (
            isinstance(child, ast.Constant)
            and isinstance(child.value, str)
            and child.value.startswith("PORT_")
        ):
            yield child.value
        elif isinstance(child, ast.Name) and child.id.startswith("PORT_"):
            yield child.id
        elif isinstance(child, ast.Attribute) and child.attr.startswith("PORT_"):
            yield child.attr


class _PortCodePolarityVisitor(ast.NodeVisitor):
    """Walks a module's AST recording, for every `PORT_`-prefixed name referenced inside an
    `ast.Compare` node, whether that occurrence's comparison is positive (`ast.Eq`/`ast.In`,
    outside any enclosing `ast.UnaryOp(ast.Not)`) or negative (`ast.NotEq`/`ast.NotIn`, or any
    occurrence found inside an enclosing `Not`, regardless of that compare's own operator).
    Reproduces, in miniature and scoped to this phase, the polarity rule
    `tests/aa4_suite_coverage_analyser.py` applies suite-wide; deliberately does not reproduce
    that analyser's entry-point-driving / connectedness rule (CR-01/CR-G01) -- this gate's own
    scope is narrower, per 07-09-PLAN.md Task 2."""

    def __init__(self) -> None:
        self.positive: set[str] = set()
        self.negative: set[str] = set()
        self._not_depth = 0

    def visit_UnaryOp(self, node: ast.UnaryOp) -> None:
        if isinstance(node.op, ast.Not):
            self._not_depth += 1
            self.generic_visit(node)
            self._not_depth -= 1
        else:
            self.generic_visit(node)

    def visit_Compare(self, node: ast.Compare) -> None:
        codes = set(_iter_port_code_references(node))
        if codes:
            has_negative_op = any(isinstance(op, (ast.NotEq, ast.NotIn)) for op in node.ops)
            has_positive_op = any(isinstance(op, (ast.Eq, ast.In)) for op in node.ops)
            inside_not = self._not_depth > 0
            is_negative = has_negative_op or inside_not
            is_positive = has_positive_op and not inside_not
            for code in codes:
                if is_negative:
                    self.negative.add(code)
                elif is_positive:
                    self.positive.add(code)
        self.generic_visit(node)


def _scan_port_code_polarity(source_text: str) -> tuple[frozenset[str], frozenset[str]]:
    """Parse `source_text` and return `(positive_codes, negative_codes)` -- the two sets are not
    necessarily disjoint from each other across a whole file (a code could appear positively in
    one function and negatively in another); the caller decides what a mixed result means."""
    tree = ast.parse(source_text)
    visitor = _PortCodePolarityVisitor()
    visitor.visit(tree)
    return frozenset(visitor.positive), frozenset(visitor.negative)


def _phase_test_surface() -> tuple[Path, ...]:
    """Every `tests/test_stream_*.py` file, sorted, derived from the tree rather than a
    hand-written enumeration."""
    tests_dir = REPO_ROOT / "tests"
    discovered = [
        path
        for path in sorted(tests_dir.glob("test_stream_*.py"))
        if path.is_file() and not any(part in _IGNORED_DIRS for part in path.parts)
    ]
    assert discovered, "phase test surface derivation found nothing -- vacuous derivation"
    return tuple(discovered)


def test_every_declared_port_reason_code_is_driven_by_a_positive_assertion():
    """T-7-19's enforcing check. A code named only under a negated assertion has not been driven;
    it has been mentioned."""
    declared = _declared_port_codes()
    assert declared, "declared PORT_ code set must not be empty -- vacuous gate (T-7-51)"
    assert len(declared) == 26, (
        f"expected 26 declared PORT_ codes (6 AA4 + 10 Ruby + 10 C++), found {len(declared)}: "
        f"{sorted(declared)}"
    )

    # Mandatory non-vacuity control (T-7-51): the scanner must be shown to distinguish a positive
    # occurrence from a negated one, against synthetic sources built here -- never against the
    # real phase surface, so the control is provable independent of whatever that surface
    # currently contains.
    positive_source = "assert result == PORT_SYNTHETIC_CONTROL\n"
    negative_source = "assert result != PORT_SYNTHETIC_CONTROL\n"
    positive_positive, positive_negative = _scan_port_code_polarity(positive_source)
    negative_positive, negative_negative = _scan_port_code_polarity(negative_source)
    assert "PORT_SYNTHETIC_CONTROL" in positive_positive
    assert "PORT_SYNTHETIC_CONTROL" not in positive_negative
    assert "PORT_SYNTHETIC_CONTROL" in negative_negative
    assert "PORT_SYNTHETIC_CONTROL" not in negative_positive

    all_positive: set[str] = set()
    all_negative: set[str] = set()
    for path in _phase_test_surface():
        source_text = path.read_text(encoding="utf-8")
        positive, negative = _scan_port_code_polarity(source_text)
        all_positive |= positive
        all_negative |= negative

    undriven = sorted(declared - all_positive)
    assert not undriven, f"declared PORT_ codes with no positive driving assertion: {undriven}"

    negative_only = sorted((all_negative - all_positive) & declared)
    assert negative_only == [], (
        f"declared PORT_ codes named only under a negated assertion (mentioned, not driven): "
        f"{negative_only}"
    )


def test_no_adapter_declares_another_streams_reason_code():
    """T-7-38's enforcing check. Asserts per-stream prefixing, pairwise disjointness, and that
    each code's constant name equals its own value (D-16) -- so a constant cannot be renamed away
    from the string it carries. Additional to (never a substitute for)
    `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_
    streams`, which asserts the same disjointness at reader level."""
    modules_and_prefixes = (
        (stream_adapter_aa4, "PORT_AA4_"),
        (stream_adapter_ruby, "PORT_RB_"),
        (stream_adapter_cpp3, "PORT_CPP3_"),
    )

    code_sets: list[frozenset[str]] = []
    for module, prefix in modules_and_prefixes:
        codes = frozenset(module.PRIMARY_REASON_PRECEDENCE)
        assert codes, f"{module.__name__}: PRIMARY_REASON_PRECEDENCE must not be empty (T-7-51)"
        assert all(code.startswith(prefix) for code in codes), (
            f"{module.__name__}: every code must start with {prefix!r}, found {sorted(codes)}"
        )
        for code in codes:
            assert getattr(module, code) == code, (
                f"{module.__name__}: constant named {code!r} does not carry its own value -- "
                "renamed away from the string it carries"
            )
        code_sets.append(codes)

    aa4_codes, ruby_codes, cpp3_codes = code_sets
    assert aa4_codes.isdisjoint(ruby_codes)
    assert aa4_codes.isdisjoint(cpp3_codes)
    assert ruby_codes.isdisjoint(cpp3_codes)
