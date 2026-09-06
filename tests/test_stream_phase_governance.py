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

**T-8-34 (added by plan 08-05).** Phase 8's IDENT-02 requirement has three verbs -- MERGED,
AVERAGED, COLLAPSED -- each requiring its own red observation (D8-08). MERGED and COLLAPSED are
`tests/test_stream_portfolio_reader.py`'s `PortfolioStreamProvenanceError` binding and
`_collapse_offenders` (plan 08-04). AVERAGED is here: a static gate proving no transcribed value in
any pure `stream_*` module is computed rather than carried, over a surface `_derive_pure_stream_
module_surface` derives from the tree (never an enumerated list). `_ArithmeticVisitor` is the first
leg, driving `test_no_pure_stream_module_derives_a_value_by_arithmetic` (no `ast.BinOp`/
`ast.AugAssign` arithmetic operator, no call to a forbidden derivation callee, anywhere in the
derived surface, modulo the equality-pinned `_ARITHMETIC_EXEMPTIONS` set-difference exception in
`stream_adapter_cpp3.py`); `test_the_arithmetic_visitor_fires_on_synthetic_offenders` is its
mandatory non-vacuity control, required green before either visitor is ever pointed at real source
(CLAUDE.md's threat-model rule). `_TranscriptionValueVisitor` is the second, sharper leg, driving
`test_every_transcribed_entry_value_is_carried_not_computed`: every dict literal shaped like a
`stream_recorded_state`/`identity` entry must bind its `"value"` key to a bare name or an explicit
`None`, never a computed expression. This is `tests/test_stream_adapters_purity.py`'s AST-walker
shape (`_import_targets`) and this file's own `_PortCodePolarityVisitor` shape, applied to a
genuinely new target -- no arithmetic-detection precedent existed in this repository before this
plan (`08-RESEARCH.md` Assumptions Log A1).
"""

from __future__ import annotations

import ast
from pathlib import Path

from test_aa4_suite_offline import _NETWORK_CAPABLE_MODULES, _import_targets
from test_d8_closure_interpreter_binding import (
    Invocation,
    _bare_python_invocations,
    _python_invocations,
)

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
    # Third sanctioned entry (plan 08-07), the third this map's own comment above anticipated.
    # `tests/test_stream_mutation_proof.py`'s `subprocess` capability is needed only to `git init`,
    # `git add` and `git commit` inside a throwaway repository under `tmp_path` -- never against
    # this repository. D8-17 chose that route precisely because a real git repository is what
    # `tests/test_stream_git_object_provider.py`'s own non-git `tmp_path` decoys (07-08's original
    # form) lacked. `src/hayes_verify/stream_git_object_provider.py` remains the only module in
    # this repository that touches this repository's own git.
    "tests/test_stream_mutation_proof.py": frozenset({"subprocess"}),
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

# Every phase directory this milestone's `stream_*` work spans. Widened from a single Phase 7
# constant by 08-REVIEW.md WR-04: Phase 8 is the plan that *newly binds*
# `review_authorization.approver` as the `reviewer` identity (`stream_adapter_cpp3.py`'s own
# IDENTITY_SOURCES, `schemas/stream_manifest.json`'s cpp3.identity block), so Phase 8's
# RESEARCH/PLAN/SUMMARY/REVIEW documents are exactly the prose most likely to restate the value
# while explaining the binding -- and none of them was swept by this or any other gate.
# `stream_adapter_cpp3.py`'s docstring names the test below as the enforcing check for "a comment,
# a docstring, or a constant", which was accurate for source and silent for this phase's plans.
#
# A phase directory added to this tuple must also be pinned in
# `test_the_approver_sweep_surface_is_not_vacuous`, so a future phase whose directory exists but is
# never added here turns that non-vacuity guard red rather than shrinking this sweep in silence.
_STREAM_PHASE_DOC_DIRS: tuple[Path, ...] = (
    REPO_ROOT / ".planning" / "phases" / "07-stream-evidence-readers",
    REPO_ROOT / ".planning" / "phases" / "08-identity-preservation-non-substitution",
)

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
    """The Phase 7 code/test surface, plus every planning document under each of
    `_STREAM_PHASE_DOC_DIRS` and the two new `stream_*` schema files -- the surface a personal
    identifier transcribed at run time could be accidentally copied into as committed prose, a
    fixture literal, or a plan-time restatement."""
    discovered = _derive_phase_seven_surface()

    for doc_dir in _STREAM_PHASE_DOC_DIRS:
        if doc_dir.is_dir():
            for path in sorted(doc_dir.glob("*.md")):
                if path.is_file():
                    discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    for entry in _NEW_STREAM_SCHEMA_FILES:
        if (REPO_ROOT / entry).is_file():
            discovered.add(entry)

    return discovered


def test_the_approver_sweep_surface_is_not_vacuous():
    """A confinement assertion over an empty sweep passes exactly as loudly as one over a clean
    tree; this is the guard against that.

    One named document per entry in `_STREAM_PHASE_DOC_DIRS` (08-REVIEW.md WR-04), so a phase
    directory that is added to the tree but never added to that tuple turns this red instead of
    being silently unswept -- which is exactly the state Phase 8's own twenty markdown documents
    were in until WR-04 found it.
    """
    discovered = _derive_approver_sweep_surface()
    assert discovered, "approver-identifier sweep surface derivation found nothing -- vacuous"
    assert "src/hayes_verify/stream_adapter_cpp3.py" in discovered
    assert ".planning/phases/07-stream-evidence-readers/07-06-PLAN.md" in discovered
    assert (
        ".planning/phases/08-identity-preservation-non-substitution/08-CONTEXT.md" in discovered
    )

    swept_dirs = {
        entry.rsplit("/", 1)[0] for entry in discovered if entry.startswith(".planning/phases/")
    }
    expected_dirs = {
        doc_dir.resolve().relative_to(REPO_ROOT).as_posix()
        for doc_dir in _STREAM_PHASE_DOC_DIRS
        if doc_dir.is_dir()
    }
    assert swept_dirs == expected_dirs, (
        f"the swept planning directories drifted from _STREAM_PHASE_DOC_DIRS: swept={swept_dirs}, "
        f"declared={expected_dirs}"
    )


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
    hand-written list. 28 members only because the three vocabularies are disjoint, which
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
    assert len(declared) == 28, (
        f"expected 28 declared PORT_ codes (6 AA4 + 12 Ruby + 10 C++), found {len(declared)}: "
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


# ---- Task 3 (plan 07-10): interpreter binding over this phase's own ten plan documents ---------
#
# `Invocation`, `_python_invocations` and `_bare_python_invocations` are imported from
# `test_d8_closure_interpreter_binding` -- import, never copy, per that module's own docstring and
# this plan's action text: a copied scanner forks the gate and the prose-versus-invocation
# distinction that module measured would have to be re-derived here. `PHASE_DIR`, `PLAN_GLOB` and
# `EXPECTED_PLAN_COUNT` there are scoped to Phase 6's own seven plans and are deliberately not
# touched -- this phase declares its own scoping constants below rather than widening a closed
# phase's gate (06-CONTEXT.md's "copy and scope to the phase" convention).

_PHASE_SEVEN_DIR = REPO_ROOT / ".planning" / "phases" / "07-stream-evidence-readers"
_PLAN_GLOB = "07-*-PLAN.md"
_EXPECTED_PLAN_COUNT = 10


def _phase_seven_plan_files() -> tuple[Path, ...]:
    """The phase's own ten plan documents, or fail loudly rather than scan a short or empty set.

    Mirrors `test_d8_closure_interpreter_binding._plan_files`'s own discipline: a scan over zero or
    a shrunken input set is indistinguishable, at the final assertion, from a scan over a genuinely
    clean set. The input set is checked here, before anything is scanned.
    """
    plans = tuple(sorted(_PHASE_SEVEN_DIR.glob(_PLAN_GLOB)))
    if len(plans) != _EXPECTED_PLAN_COUNT:
        raise AssertionError(
            f"expected exactly {_EXPECTED_PLAN_COUNT} {_PLAN_GLOB} documents under "
            f"{_PHASE_SEVEN_DIR}, found {len(plans)}: {[plan.name for plan in plans]} -- a scan "
            "over a missing or shrunken input set passes vacuously and proves nothing"
        )
    empty = [plan.name for plan in plans if not plan.read_text(encoding="utf-8").strip()]
    if empty:
        raise AssertionError(
            f"these plan documents are empty and would contribute nothing to the scan: {empty}"
        )
    return plans


def _phase_seven_python_invocations() -> list[Invocation]:
    """Every `python`-as-a-command occurrence across the phase's own ten plan documents."""
    return _python_invocations(_phase_seven_plan_files())


def test_no_phase_seven_plan_invokes_a_bare_python():
    """T-7-12's enforcing check. No `07-*-PLAN.md` instructs a reader to run an unbound
    interpreter -- a sibling worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src`
    shadows `hayes_verify` on the system interpreter (T-1-28), so a bare `python` invocation would
    silently analyse and test the wrong repository."""
    invocations = _phase_seven_python_invocations()

    bound = [invocation for invocation in invocations if invocation.bound]
    assert bound, (
        "the scan found no bound `./.venv/Scripts/python` invocation in any of the ten Phase 7 "
        "plans -- the scanner reached nothing, so the offender assertion below would pass "
        "vacuously"
    )

    offenders = _bare_python_invocations(_phase_seven_plan_files())
    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(
        f"  {offender.located()}" for offender in offenders
    )


def test_every_phase_seven_plan_contributes_at_least_one_bound_invocation():
    """The sweep reached all ten documents, not one document ten times.

    A global count floor is satisfied by a scanner that reads a single plan deeply and the other
    nine not at all. Per-file coverage is what makes the gate's silence meaningful; it also fails
    if the plan count ever drifts from ten, which is deliberate -- a gap-closure plan added later
    to this phase must be a visible, considered change to `_EXPECTED_PLAN_COUNT`, not a silent
    widening `_phase_seven_plan_files` would otherwise absorb without comment.
    """
    plans = _phase_seven_plan_files()
    invocations = _phase_seven_python_invocations()

    per_plan = {
        plan.name: sum(1 for i in invocations if i.path == plan and i.bound) for plan in plans
    }
    unreached = sorted(name for name, count in per_plan.items() if count == 0)
    assert not unreached, (
        f"no bound interpreter invocation was found in {unreached} -- either the plan carries no "
        f"command at all or the scanner is not reading it. Per-plan counts: {per_plan}"
    )


# ---- 08-SECURITY.md: interpreter binding over Phase 8's own seven plan documents ---------------
#
# Closes T-8-04, T-8-13, T-8-21, T-8-32, T-8-43, T-8-54 and T-8-66. Each of those seven rows names
# an interpreter-binding gate as its mitigation, but no gate was ever scoped to this phase: the
# Phase 7 block above is hard-scoped to `07-*-PLAN.md` and `test_d8_closure_interpreter_binding` to
# Phase 6's. The invariant held anyway -- the security audit grepped all seven `08-*-PLAN.md` and
# found zero unbound invocations -- which is exactly why this was worth writing. CLAUDE.md records
# three Phase 1 threats whose mitigation text asserted a gate that was never written; all three
# invariants happened to hold, so nothing failed and nothing noticed. A holding invariant with no
# enforcing check is not a mitigation.
#
# Same convention as the Phase 7 block: import the scanner, never copy it, and declare this phase's
# own scoping constants rather than widening a closed phase's gate.

_PHASE_EIGHT_DIR = REPO_ROOT / ".planning" / "phases" / "08-identity-preservation-non-substitution"
_PHASE_EIGHT_PLAN_GLOB = "08-*-PLAN.md"
_PHASE_EIGHT_EXPECTED_PLAN_COUNT = 7


def _phase_eight_plan_files() -> tuple[Path, ...]:
    """The phase's own seven plan documents, or fail loudly rather than scan a short or empty set.

    Same discipline as `_phase_seven_plan_files`: a scan over zero or a shrunken input set is
    indistinguishable, at the final assertion, from a scan over a genuinely clean set. The input set
    is checked here, before anything is scanned.
    """
    plans = tuple(sorted(_PHASE_EIGHT_DIR.glob(_PHASE_EIGHT_PLAN_GLOB)))
    if len(plans) != _PHASE_EIGHT_EXPECTED_PLAN_COUNT:
        raise AssertionError(
            f"expected exactly {_PHASE_EIGHT_EXPECTED_PLAN_COUNT} {_PHASE_EIGHT_PLAN_GLOB} "
            f"documents under {_PHASE_EIGHT_DIR}, found {len(plans)}: "
            f"{[plan.name for plan in plans]} -- a scan over a missing or shrunken input set "
            "passes vacuously and proves nothing"
        )
    empty = [plan.name for plan in plans if not plan.read_text(encoding="utf-8").strip()]
    if empty:
        raise AssertionError(
            f"these plan documents are empty and would contribute nothing to the scan: {empty}"
        )
    return plans


def _phase_eight_python_invocations() -> list[Invocation]:
    """Every `python`-as-a-command occurrence across the phase's own seven plan documents."""
    return _python_invocations(_phase_eight_plan_files())


def test_no_phase_eight_plan_invokes_a_bare_python():
    """The enforcing check for T-8-04/13/21/32/43/54/66. No `08-*-PLAN.md` instructs a reader to run
    an unbound interpreter -- a sibling worktree at
    `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the system
    interpreter (T-1-28), so a bare `python` invocation would silently analyse and test the wrong
    repository."""
    invocations = _phase_eight_python_invocations()

    bound = [invocation for invocation in invocations if invocation.bound]
    assert bound, (
        "the scan found no bound `./.venv/Scripts/python` invocation in any of the seven Phase 8 "
        "plans -- the scanner reached nothing, so the offender assertion below would pass "
        "vacuously"
    )

    offenders = _bare_python_invocations(_phase_eight_plan_files())
    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(
        f"  {offender.located()}" for offender in offenders
    )


def test_every_phase_eight_plan_contributes_at_least_one_bound_invocation():
    """The sweep reached all seven documents, not one document seven times.

    A global count floor is satisfied by a scanner that reads a single plan deeply and the other six
    not at all. Per-file coverage is what makes the gate's silence meaningful; it also fails if the
    plan count ever drifts from seven, which is deliberate -- a gap-closure plan added later to this
    phase must be a visible, considered change to `_PHASE_EIGHT_EXPECTED_PLAN_COUNT`, not a silent
    widening `_phase_eight_plan_files` would otherwise absorb without comment.
    """
    plans = _phase_eight_plan_files()
    invocations = _phase_eight_python_invocations()

    per_plan = {
        plan.name: sum(1 for i in invocations if i.path == plan and i.bound) for plan in plans
    }
    unreached = sorted(name for name, count in per_plan.items() if count == 0)
    assert not unreached, (
        f"no bound interpreter invocation was found in {unreached} -- either the plan carries no "
        f"command at all or the scanner is not reading it. Per-plan counts: {per_plan}"
    )


# ---- Task 3 (plan 07-10): the anchor-fragility recommendation gates ----------------------------

_ANCHOR_RECOMMENDATION_PATH = (
    _PHASE_SEVEN_DIR / "07-ANCHOR-FRAGILITY-RECOMMENDATION.md"
)

_RUBY_PINNED_COMMIT = "01954bdfa33b9413c1c279dd82eee15bc243d0ef"
_CPP3_PINNED_COMMIT = "b51c050f639b1c8dfe9440296021b928f6f8aec6"
_ANCHORING_WORKTREE = "hayes-rb0-benchmark"


def test_the_anchor_recommendation_states_the_fragility_and_the_action_not_taken():
    """T-7-16's positive half. Asserts positively on presence -- the document exists, names both
    non-AA4 commits by full 40-character name, names the anchoring worktree, and states that no
    ref was created -- so the gate cannot be satisfied by an empty or near-empty file."""
    assert _ANCHOR_RECOMMENDATION_PATH.is_file(), (
        f"the anchor-fragility recommendation does not exist at {_ANCHOR_RECOMMENDATION_PATH}"
    )
    text = _ANCHOR_RECOMMENDATION_PATH.read_text(encoding="utf-8")

    assert _RUBY_PINNED_COMMIT in text, (
        "the Ruby pinned commit is not named by its full 40-char name"
    )
    assert _CPP3_PINNED_COMMIT in text, (
        "the C++ pinned commit is not named by its full 40-char name"
    )
    assert _ANCHORING_WORKTREE in text, "the anchoring worktree is not named"

    lowered = text.lower()
    no_ref_statements = (
        "no ref was created",
        "no tag, branch, or other ref was created",
    )
    assert any(needle in lowered for needle in no_ref_statements), (
        "the document does not state that no ref was created to make the objects durable"
    )


# The ruling-marker detector's own vocabulary, assembled from fragments at module level rather than
# written as contiguous literals anywhere in this file (T-7-16's anti-fabrication half) -- so this
# file's own source text, which legitimately discusses rulings and their absence in prose and in
# docstrings, never itself contains a contiguous match for what it scans for. Mirrors the fragment-
# assembly shape `tests/test_aa4_suite_lint.py::_assemble_directive` and
# `tests/test_aa4_suite_credential_sweep.py::_control_as_embedded_in_source` already use for the
# same reason.
_APPROVAL_WORD_FRAGMENTS: tuple[str, ...] = ("appro", "v", "ed")
_DECLINE_WORD_FRAGMENTS: tuple[str, ...] = ("decl", "in", "ed")
_RULED_WORD_FRAGMENTS: tuple[str, ...] = ("rul", "ed")
_VERBATIM_HEADING_FRAGMENTS: tuple[str, ...] = ("DEVELOPER RESPONSE (", "VERBATIM", ")")
_NOT_PERFORMED_MARKER_FRAGMENTS: tuple[str, ...] = ("RULING", " NOT ", "PERFORMED")


def _assembled_ruling_marker_tokens() -> tuple[str, ...]:
    """Join each fragment tuple above at call time, returning the five tokens a genuine ruling
    record would carry: an approval word, a decline word, a ruling verb, the verbatim-response
    heading, and the not-performed marker string. None of the five appears contiguously anywhere
    else in this module's own source."""
    return (
        "".join(_APPROVAL_WORD_FRAGMENTS),
        "".join(_DECLINE_WORD_FRAGMENTS),
        "".join(_RULED_WORD_FRAGMENTS),
        "".join(_VERBATIM_HEADING_FRAGMENTS),
        "".join(_NOT_PERFORMED_MARKER_FRAGMENTS),
    )


def _contains_a_ruling_marker(text: str) -> bool:
    """`True` if `text` contains any of the five assembled tokens, case-insensitively for the two
    word-shaped tokens (approval/decline/ruled) and exactly for the two heading/marker strings."""
    approved, declined, ruled, verbatim_heading, not_performed = _assembled_ruling_marker_tokens()
    lowered = text.lower()
    return (
        approved.lower() in lowered
        or declined.lower() in lowered
        or ruled.lower() in lowered
        or verbatim_heading in text
        or not_performed in text
    )


def test_the_anchor_recommendation_records_no_ruling():
    """T-7-16's enforcing check. The anti-fabrication half: the recommendation document contains no
    approval word, no decline word, no ruling verb, no verbatim-response heading, and not the
    not-performed marker string this repository uses in a plan's own SUMMARY.

    Mandatory non-vacuity control (CLAUDE.md's threat-model rule): the same detector is first
    driven against a synthetic string built here, in the test body, containing every one of the
    five assembled tokens -- proving the detector can actually fire -- before it is trusted to
    assert an absence in the real document. An absence gate whose detector was never shown to work
    is a gate that cannot fail.
    """
    tokens = _assembled_ruling_marker_tokens()
    assert len(tokens) == 5, f"expected exactly five assembled tokens, found {len(tokens)}"

    synthetic_offender = (
        "This synthetic control sentence exists only to prove the detector fires. It states the "
        f"outcome was {tokens[0]} by the reviewer, then, in a separate synthetic sentence, that a "
        f"different reviewer {tokens[1]} to act. A third synthetic sentence states the developer "
        f"{tokens[2]} on the matter. A fourth line reads:\n\n"
        f"## {tokens[3]}\n\n"
        f"A fifth synthetic line reads exactly: {tokens[4]}\n"
    )
    for token in tokens:
        assert token in synthetic_offender, (
            f"non-vacuity control is broken: assembled token {token!r} does not even appear in "
            "the synthetic offender string constructed to contain it"
        )
    assert _contains_a_ruling_marker(synthetic_offender), (
        "non-vacuity control failed: the detector did not fire against a synthetic string built "
        "to contain every one of the five assembled ruling-marker tokens"
    )

    assert _ANCHOR_RECOMMENDATION_PATH.is_file(), (
        f"the anchor-fragility recommendation does not exist at {_ANCHOR_RECOMMENDATION_PATH}"
    )
    real_text = _ANCHOR_RECOMMENDATION_PATH.read_text(encoding="utf-8")
    assert not _contains_a_ruling_marker(real_text), (
        "the anchor-fragility recommendation contains a ruling-marker token -- it must record no "
        "ruling, no approval, no decline, and not the not-performed marker string"
    )


# ---- T-8-34 (plan 08-05 Task 1): the AST no-arithmetic gate -- build and prove it fires, before --
# ---- it ever touches real source -----------------------------------------------------------------
#
# D8-08 requires each of IDENT-02's three verbs (MERGED, AVERAGED, COLLAPSED) to carry its own red
# observation. MERGED and COLLAPSED landed in `tests/test_stream_portfolio_reader.py` (plan 08-04).
# AVERAGED is this gate. `08-RESEARCH.md` Assumptions Log A1 flags it as the phase's one genuinely
# new mechanism: neither existing AST-walker precedent in this repository (`_import_targets`,
# imported above from `test_aa4_suite_offline`; `_PortCodePolarityVisitor`, above in this same file)
# inspects `ast.BinOp`, `ast.AugAssign`, or any arithmetic operator -- grep confirmed zero
# `ast.BinOp` references anywhere under `tests/` before this section was added.
#
# Because the gate asserts an *absence*, it carries a mandatory non-vacuity control
# (`test_the_arithmetic_visitor_fires_on_synthetic_offenders`, immediately below) that must be
# green, against synthetic source strings built in the test body only, before either visitor is
# ever pointed at a real file under `src/`. This is CLAUDE.md's own threat-model rule -- a
# `mitigate` disposition with no named enforcing check, or an absence gate never shown able to
# fire, is exactly the CR-01 shape plan 08-01 spent a wave repairing. Plan 08-05 Task 2 is the one
# that points these two visitors at real source; this task (Task 1) deliberately does not.

_ARITHMETIC_OPS: tuple[type[ast.operator], ...] = (
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.MatMult,
)

# `len` and `sorted` are deliberately absent from this set. Both compute cardinality/ordering over
# sets of field *names* (D7-19's cardinality checks, CPP3's own `sorted(declared_fields -
# pinned_fields)` divergence detail), never over transcribed *values* -- and the second leg below
# (`_TranscriptionValueVisitor`) covers the value path directly and precisely, so a derivation
# expressed purely through ordering is still caught there. Widen this set to match a genuinely new
# forbidden callee; never narrow it to make a legitimate one pass (T-8-41's accepted-risk row names
# this same reasoning).
_FORBIDDEN_DERIVATION_CALLEES: frozenset[str] = frozenset(
    {"sum", "mean", "median", "fmean", "average", "round", "abs", "min", "max"}
)

_ARITHMETIC_GATE_MODULE_SCOPE: str = "<module>"


class _ArithmeticVisitor(ast.NodeVisitor):
    """Walks a module's AST collecting every arithmetic `BinOp`, every arithmetic `AugAssign`, and
    every call whose callee resolves to a name in `_FORBIDDEN_DERIVATION_CALLEES` (a bare
    `ast.Name` callee, or an `ast.Attribute` callee resolved by its `.attr`, so `statistics.mean`
    is caught the same way a bare `mean` would be).

    Each finding is recorded as `(enclosing_function_name, kind, operator_or_callee_name)`, where
    `kind` is one of `"BinOp"`, `"AugAssign"`, `"Call"` and the third element is the operator
    class's own name (e.g. `"Sub"`) or the callee's bare name (e.g. `"mean"`). The enclosing
    function is tracked with a name stack pushed and popped in `visit_FunctionDef`/
    `visit_AsyncFunctionDef`; `_ARITHMETIC_GATE_MODULE_SCOPE` stands in for module-level code, so a
    module-level derivation (never inside any function) is still attributable to a stable key.
    Every override calls `self.generic_visit(node)` so traversal continues into nested nodes --
    the same discipline `_PortCodePolarityVisitor` above uses.
    """

    def __init__(self) -> None:
        self.found: list[tuple[str, str, str]] = []
        self._function_stack: list[str] = [_ARITHMETIC_GATE_MODULE_SCOPE]

    def _enclosing(self) -> str:
        return self._function_stack[-1]

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_BinOp(self, node: ast.BinOp) -> None:
        if isinstance(node.op, _ARITHMETIC_OPS):
            self.found.append((self._enclosing(), "BinOp", type(node.op).__name__))
        self.generic_visit(node)

    def visit_AugAssign(self, node: ast.AugAssign) -> None:
        if isinstance(node.op, _ARITHMETIC_OPS):
            self.found.append((self._enclosing(), "AugAssign", type(node.op).__name__))
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        callee_name: str | None = None
        if isinstance(node.func, ast.Name):
            callee_name = node.func.id
        elif isinstance(node.func, ast.Attribute):
            callee_name = node.func.attr
        if callee_name is not None and callee_name in _FORBIDDEN_DERIVATION_CALLEES:
            self.found.append((self._enclosing(), "Call", callee_name))
        self.generic_visit(node)


class _TranscriptionValueVisitor(ast.NodeVisitor):
    """The gate's second, sharper leg -- the precise on-target check the whole-module sweep above
    cannot make on its own. Walks a module's AST and, for every `ast.Dict` literal whose keys
    include both string constants `"declared_by"` and `"field_path"` (the shape every
    `stream_recorded_state` entry and every `identity` entry carries -- see 08-05-PLAN.md's
    `<interfaces>` block), locates the value node paired with the string key `"value"`. An offender
    is recorded unless that node is a bare `ast.Name` (a carried value) or an explicit
    `ast.Constant` whose `.value is None` (the structural literal a `NOT_DECLARED`/`DECLARED_NULL`
    entry carries). Offenders are recorded as `(enclosing_function_name, node_class_name)`.
    """

    def __init__(self) -> None:
        self.offenders: list[tuple[str, str]] = []
        self._function_stack: list[str] = [_ARITHMETIC_GATE_MODULE_SCOPE]

    def _enclosing(self) -> str:
        return self._function_stack[-1]

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_Dict(self, node: ast.Dict) -> None:
        string_keys = [
            key.value
            for key in node.keys
            if isinstance(key, ast.Constant) and isinstance(key.value, str)
        ]
        if "declared_by" in string_keys and "field_path" in string_keys:
            for key_node, value_node in zip(node.keys, node.values, strict=True):
                if isinstance(key_node, ast.Constant) and key_node.value == "value":
                    is_carried_name = isinstance(value_node, ast.Name)
                    is_explicit_none = (
                        isinstance(value_node, ast.Constant) and value_node.value is None
                    )
                    if not (is_carried_name or is_explicit_none):
                        self.offenders.append((self._enclosing(), type(value_node).__name__))
        self.generic_visit(node)


def test_the_arithmetic_visitor_fires_on_synthetic_offenders():
    """T-8-35's enforcing check -- the mandatory non-vacuity control. Every offender below is a
    source string built in this test body; none is read from any file under `src/`. This is the
    entire point of Task 1's own boundary: both visitors must be proven capable of firing before
    Task 2 ever trusts either of them to assert an absence against real adapter source."""

    def _findings(source: str) -> list[tuple[str, str, str]]:
        visitor = _ArithmeticVisitor()
        visitor.visit(ast.parse(source))
        return visitor.found

    def _offenders(source: str) -> list[tuple[str, str]]:
        visitor = _TranscriptionValueVisitor()
        visitor.visit(ast.parse(source))
        return visitor.offenders

    # Offender 1: a plain addition of two names.
    addition_findings = _findings("computed = declared_value_one + declared_value_two\n")
    assert (_ARITHMETIC_GATE_MODULE_SCOPE, "BinOp", "Add") in addition_findings

    # Offender 2: an augmented subtraction.
    aug_assign_findings = _findings(
        "computed = declared_value_one\ncomputed -= declared_value_two\n"
    )
    assert (_ARITHMETIC_GATE_MODULE_SCOPE, "AugAssign", "Sub") in aug_assign_findings

    # Offenders 3 and 4: a division of a sum(...) by a len(...) must report both the Div and the
    # sum callee -- and must NOT report len, proving _FORBIDDEN_DERIVATION_CALLEES' deliberate
    # omission of len holds even with len sitting directly beside a real offender.
    sum_len_findings = _findings("def build():\n    return sum(values) / len(values)\n")
    assert ("build", "BinOp", "Div") in sum_len_findings
    assert ("build", "Call", "sum") in sum_len_findings
    assert not any(name == "len" for _enc, _kind, name in sum_len_findings)

    # Offender 5: a statistics.mean(...) attribute call -- T-8-40's own driving case, proving the
    # callee leg resolves ast.Attribute callees, not only bare ast.Name ones.
    mean_findings = _findings("computed = statistics.mean(values)\n")
    assert (_ARITHMETIC_GATE_MODULE_SCOPE, "Call", "mean") in mean_findings

    # Offender 6: a dict literal carrying declared_by, field_path, and a computed value.
    computed_dict_offenders = _offenders(
        "entry = {'declared_by': artifact_path, 'field_path': field_path, "
        "'value': declared_value_one + declared_value_two}\n"
    )
    assert (_ARITHMETIC_GATE_MODULE_SCOPE, "BinOp") in computed_dict_offenders

    # Negative half of the control: the identical dict shape with a bare-name value must produce
    # no offender -- proving the second leg distinguishes a carried value from a computed one, not
    # merely the presence of the two marker keys.
    carried_dict_offenders = _offenders(
        "entry = {'declared_by': artifact_path, 'field_path': field_path, "
        "'value': declared_value_one}\n"
    )
    assert carried_dict_offenders == []

    # Independence check: sorted(a - b) must report the Sub but not the sorted callee, proving the
    # operator leg and the callee leg fire independently of each other.
    sorted_findings = _findings("computed = sorted(a - b)\n")
    assert (_ARITHMETIC_GATE_MODULE_SCOPE, "BinOp", "Sub") in sorted_findings
    assert not any(name == "sorted" for _enc, _kind, name in sorted_findings)


# ---- T-8-34 (plan 08-05 Task 2): apply the proven detector to the derived pure-module surface ---
#
# Only after Task 1's non-vacuity control (above) is green does either visitor look at real source.
# This section derives the pure `stream_*` module surface from the tree -- never an enumerated
# list, so plan 08-06's new pure module is covered the moment it exists (T-8-39) -- and asserts the
# equality-pinned exemption both visitors' findings must match.

# The exclusion is a pinned exception to a derived surface, never an enumeration of the surface --
# the same discipline `_PHASE_SANCTIONED_IMPORTS` above uses: an unlisted module still gets
# scanned. If a later plan legitimately adds a third exempt module, the instruction is to widen
# this mapping to match the derivation and never to narrow the derivation to match the mapping.
#
# Measured this session (08-05-PLAN.md's own `<planner_ruling>`):
#   - `stream_portfolio_reader.py` carries `ast.Div` nodes at its module constant `MANIFEST_PATH`
#     and inside `load_manifest`'s own `manifest_path` local, all `pathlib.Path` division building
#     a file path, plus `len()` calls implementing D7-19's cardinality checks.
#   - `stream_git_object_provider.py` is the one module Phase 7 sanctioned to touch git/paths at
#     all; REF-02's capability leg (`ALLOWED_GIT_VERBS`) already confines it, and it constructs no
#     `stream_recorded_state`/`identity` entry for this gate's second leg to reach. The RED
#     observation for this exemption (08-05-SUMMARY.md) additionally measured one `ast.Add` in
#     `_run_git` -- `config_args += ["-c", override]`, list concatenation building a subprocess
#     argv, never numeric addition over a transcribed value.
# Neither reason is derivation of a *transcribed value* -- the thing this gate exists to catch.
_IMPURE_MODULES_EXEMPT_FROM_THE_ARITHMETIC_GATE: frozenset[str] = frozenset(
    {
        "src/hayes_verify/stream_portfolio_reader.py",
        "src/hayes_verify/stream_git_object_provider.py",
    }
)


def _derive_pure_stream_module_surface() -> set[str]:
    """Walk `src/hayes_verify` for every `.py` file whose stem starts with `stream_`, skip
    `__pycache__`, and subtract `_IMPURE_MODULES_EXEMPT_FROM_THE_ARITHMETIC_GATE`. Returns
    repo-relative POSIX strings, mirroring `_derive_phase_seven_surface`'s own shape above."""
    discovered: set[str] = set()
    src_root = REPO_ROOT / "src" / "hayes_verify"
    if src_root.is_dir():
        for path in sorted(src_root.rglob("*.py")):
            if not path.is_file() or any(part in _IGNORED_DIRS for part in path.parts):
                continue
            if path.stem.startswith("stream_"):
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())
    return discovered - _IMPURE_MODULES_EXEMPT_FROM_THE_ARITHMETIC_GATE


def test_the_pure_stream_module_surface_is_not_vacuous():
    """T-8-36's enforcing check. A confinement assertion over an empty sweep passes exactly as
    loudly as one over a clean tree -- three named members must be present, and both exempt
    modules must be absent."""
    discovered = _derive_pure_stream_module_surface()
    assert discovered, "pure stream module surface derivation found nothing -- vacuous derivation"
    assert "src/hayes_verify/stream_adapter_aa4.py" in discovered
    assert "src/hayes_verify/stream_adapter_ruby.py" in discovered
    assert "src/hayes_verify/stream_adapter_cpp3.py" in discovered
    assert "src/hayes_verify/stream_portfolio_reader.py" not in discovered
    assert "src/hayes_verify/stream_git_object_provider.py" not in discovered


# Keyed by (repo_relative_path, enclosing_function_name, operator_name), mapping to an occurrence
# count. Asserted by EQUALITY below (never containment), so a third `Sub` in this function -- or a
# `Sub` anywhere else -- fails. Line numbers are deliberately not part of the key: they drift, and
# a gate keyed on them breaks on unrelated edits.
#
# Populated by running `_ArithmeticVisitor` over the derived surface and reading what it reported
# this session, per 08-05-PLAN.md's own instruction, not assumed from the plan's figures. The
# single key below is `build_cpp3_stream_envelope`'s two `Sub` nodes -- `declared_fields -
# pinned_fields` and `pinned_fields - declared_fields` -- both **set differences** over sets of
# field *names* (`declared_fields`, `pinned_fields`), never arithmetic over a transcribed value.
# Python's `ast` cannot distinguish set difference from numeric subtraction (both are
# `ast.BinOp`/`ast.Sub`), which is why this exemption exists at all rather than `Sub` being dropped
# from `_ARITHMETIC_OPS` entirely.
#
# The second key was added by 08-REVIEW.md CR-02's repair and has exactly the same justification as
# the first, because it is the same mechanism: `build_ruby_stream_envelope` now carries the Ruby
# twin of CPP3's citation-set divergence check, whose two `Sub` nodes are `declared_fields -
# pinned_fields` and `pinned_fields - declared_fields` -- both **set differences** over sets of
# citation field *names*, never arithmetic over a transcribed value. This is the widening this
# map's own comment above sanctions: the counts stay exact, so a third `Sub` in either function
# still fails, and the surface is not narrowed to make anything pass.
_ARITHMETIC_EXEMPTIONS: dict[tuple[str, str, str], int] = {
    ("src/hayes_verify/stream_adapter_cpp3.py", "build_cpp3_stream_envelope", "Sub"): 2,
    ("src/hayes_verify/stream_adapter_ruby.py", "build_ruby_stream_envelope", "Sub"): 2,
}


def test_no_pure_stream_module_derives_a_value_by_arithmetic():
    """T-8-34's enforcing check. Equality, never containment, against `_ARITHMETIC_EXEMPTIONS` --
    a containment check would let a fourth arithmetic node quietly appear."""
    # One-line re-assertion (self-contained; does not depend on Task 1's own test having run):
    synthetic_visitor = _ArithmeticVisitor()
    synthetic_visitor.visit(ast.parse("computed = declared_value_one + declared_value_two\n"))
    assert (_ARITHMETIC_GATE_MODULE_SCOPE, "BinOp", "Add") in synthetic_visitor.found

    surface = _derive_pure_stream_module_surface()
    assert surface, "pure stream module surface must not be empty"

    findings: dict[tuple[str, str, str], int] = {}
    for entry in sorted(surface):
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        visitor = _ArithmeticVisitor()
        visitor.visit(ast.parse(source_text))
        for enclosing, _kind, name in visitor.found:
            key = (entry, enclosing, name)
            findings[key] = findings.get(key, 0) + 1

    assert findings == _ARITHMETIC_EXEMPTIONS, (
        f"arithmetic findings drifted from the pinned exemption map. "
        f"Newly found or widened: "
        f"{ {k: v for k, v in findings.items() if _ARITHMETIC_EXEMPTIONS.get(k) != v} }; "
        f"missing (pinned but not found): "
        f"{ {k: v for k, v in _ARITHMETIC_EXEMPTIONS.items() if findings.get(k) != v} }"
    )


def test_every_transcribed_entry_value_is_carried_not_computed():
    """T-8-34's second-leg enforcing check -- the precise on-target check the whole-module
    arithmetic sweep above cannot make."""
    # One-line re-assertion (self-contained; does not depend on Task 1's own test having run):
    synthetic_visitor = _TranscriptionValueVisitor()
    synthetic_visitor.visit(
        ast.parse(
            "entry = {'declared_by': artifact_path, 'field_path': field_path, "
            "'value': declared_value_one + declared_value_two}\n"
        )
    )
    assert synthetic_visitor.offenders

    surface = _derive_pure_stream_module_surface()
    assert surface, "pure stream module surface must not be empty"

    offenders: dict[str, list[tuple[str, str]]] = {}
    for entry in sorted(surface):
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        visitor = _TranscriptionValueVisitor()
        visitor.visit(ast.parse(source_text))
        if visitor.offenders:
            offenders[entry] = visitor.offenders

    assert offenders == {}, (
        f"pure stream module(s) carry a transcribed entry whose value is computed rather than "
        f"carried: {offenders}"
    )
