"""Purity pins for `src/hayes_verify/portfolio_coverage_matrix.py` and
`src/hayes_verify/portfolio_certification_gate.py`, the schema round-trip for each, and D9-15's
capability leg proving no writer exists anywhere in the Phase 9 source surface (Task 3 of plans
09-02 and 09-04).

`assert_pure` and `import_closure` are **imported** from `tests/test_aa4_launcher_purity.py`,
never reimplemented here -- `tests/test_stream_adapters_purity.py:39` is the shipped precedent for
this exact cross-file import, and `test_the_purity_helpers_are_imported_not_copied` below is this
file's own copy of that file's `test_the_helpers_are_imported_not_copied` guard, mirroring its
assembled-fragment discipline so this file's own source (which necessarily discusses both helper
names in prose) is never its own first offender.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure

from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification
from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix
from hayes_verify.stream_portfolio_reader import read_all_streams

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
MATRIX_MODULE = SRC / "portfolio_coverage_matrix.py"
CERTIFICATION_GATE_MODULE = SRC / "portfolio_certification_gate.py"
READER = SRC / "stream_portfolio_reader.py"
MATRIX_SCHEMA = REPO_ROOT / "schemas" / "portfolio_coverage_matrix.schema.json"
CERTIFICATION_OUTCOME_SCHEMA = (
    REPO_ROOT / "schemas" / "portfolio_certification_outcome.schema.json"
)


def test_the_purity_helpers_are_imported_not_copied():
    """A future edit that inlines a copy of either helper fails here, loudly, rather than silently
    substituting an unproved analyser for the one `tests/test_aa4_launcher_purity.py` already
    proved non-vacuous. The two forbidden needles are assembled from fragments at call time, never
    written as a contiguous literal, mirroring `tests/test_stream_adapters_purity.py::
    test_the_helpers_are_imported_not_copied`."""
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in ("assert_pure", "import_closure"):
        assert def_keyword + helper_name not in source
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"


def test_portfolio_coverage_matrix_import_closure_is_allowlisted():
    """The matrix module's transitive import closure is exactly `{__future__, typing}`, proved by
    `assert_pure` imported verbatim (D9-04)."""
    assert_pure(MATRIX_MODULE, "hayes_verify.portfolio_coverage_matrix")


def test_portfolio_coverage_matrix_closure_is_exactly_the_two_allowed_modules():
    """`assert_pure` checks a subset relation (`tops <= ALLOWED_IMPORTS`); this is the exact-set
    half of the module docstring's "exactly" claim, citing 08-REVIEW.md WR-03 as the reason both
    halves exist -- a docstring claiming "exactly" enforced by only the weaker subset check is the
    unenforced-claim pattern CLAUDE.md forbids, and `stream_identity_authority.py`'s own docstring
    carried exactly that gap until WR-03 closed it."""
    tops, dynamic = import_closure(MATRIX_MODULE, "hayes_verify.portfolio_coverage_matrix")
    assert tops == frozenset({"__future__", "typing"}), sorted(tops)
    assert dynamic == [], dynamic
    # Sanity: the imported ALLOWED_IMPORTS is the same set this exact-set pin is measured against.
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})


def test_the_purity_gate_rejects_an_impure_module():
    """The mandatory non-vacuity control for the purity gate itself: `assert_pure` must be shown to
    reject something genuinely impure. `src/hayes_verify/stream_portfolio_reader.py` legitimately
    imports the git-object provider and reads a manifest from disk, so it is genuinely impure --
    the same real-impure-module control `tests/test_stream_adapters_purity.py::
    test_the_purity_gate_rejects_the_reader` already established for Phase 7, reused here rather
    than inventing a synthetic fixture."""
    with pytest.raises(AssertionError, match="disallowed imports"):
        assert_pure(READER, "hayes_verify.stream_portfolio_reader")


def test_the_built_matrix_validates_against_its_own_schema():
    """Closes the loop between Task 1's schema and Task 2's module: the matrix built from the three
    real envelopes validates against `schemas/portfolio_coverage_matrix.schema.json`. Asserts the
    built matrix is not `None` first, so a refusal cannot make this pass vacuously."""
    aa4_envelope, ruby_envelope, cpp3_envelope = read_all_streams()
    matrix = build_coverage_matrix(aa4_envelope, ruby_envelope, cpp3_envelope)
    assert matrix is not None, "the real three envelopes must build a matrix, never refuse"

    schema = json.loads(MATRIX_SCHEMA.read_text(encoding="utf-8-sig"))
    Draft202012Validator(schema).validate(matrix)


# ---- Task 3 of plan 09-04: purity pins for the certification gate, and its own round-trip -------


def test_portfolio_certification_gate_import_closure_is_allowlisted():
    """The certification gate module's transitive import closure is exactly
    `{__future__, typing}`, proved by `assert_pure` imported verbatim (D9-15's capability leg)."""
    assert_pure(CERTIFICATION_GATE_MODULE, "hayes_verify.portfolio_certification_gate")


def test_portfolio_certification_gate_closure_is_exactly_the_two_allowed_modules():
    """`assert_pure` checks a subset relation (`tops <= ALLOWED_IMPORTS`); this is the exact-set
    half of the module docstring's "exactly" claim. It exists because `assert_pure` proves only a
    subset relation -- 08-REVIEW.md WR-03's finding -- and is the reason plan 09-02's decision was
    to duplicate the shared tables rather than import a pure sibling and rest the "exactly" claim on
    transitivity; this module follows the identical discipline."""
    tops, dynamic = import_closure(
        CERTIFICATION_GATE_MODULE, "hayes_verify.portfolio_certification_gate"
    )
    assert tops == frozenset({"__future__", "typing"}), sorted(tops)
    assert dynamic == [], dynamic
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})


def test_the_gate_outcome_validates_against_its_own_schema():
    """Closes the loop between plan 09-04's Task 1 schema and Task 2 module: the outcome built from
    the three real envelopes validates against
    `schemas/portfolio_certification_outcome.schema.json`. Asserts the outcome is not `None` first,
    so a malformed evaluation could never make this pass vacuously."""
    aa4_envelope, ruby_envelope, cpp3_envelope = read_all_streams()
    outcome = evaluate_portfolio_certification(aa4_envelope, ruby_envelope, cpp3_envelope)
    assert outcome is not None, "the gate must always return a well-formed outcome object"

    schema = json.loads(CERTIFICATION_OUTCOME_SCHEMA.read_text(encoding="utf-8-sig"))
    Draft202012Validator(schema).validate(outcome)


# ---- Task 3 of plan 09-04: D9-15's capability leg -- no writer anywhere in the Phase 9 surface ---

# The write-capable callee names D9-15's own action text pins by name. `len` is deliberately absent
# -- both Phase 9 modules count with `len()` alone, and it carries no filesystem or process
# capability. Pinned by measured equality (`test_no_writer_exists_anywhere_in_the_phase_nine_
# source_surface` below), so a future addition to this set is a considered change.
_WRITE_CAPABLE_CALLEE_NAMES = frozenset(
    {
        "open",
        "write",
        "write_text",
        "write_bytes",
        "mkdir",
        "unlink",
        "rename",
        "replace",
        "rmtree",
        "dump",
        "dumps",
    }
)


class _WriteCapableCallVisitor(ast.NodeVisitor):
    """Walks a module's AST recording every call site whose callee is write-capable
    (`_WRITE_CAPABLE_CALLEE_NAMES`, matched as a bare `ast.Name` or as an `ast.Attribute`'s own
    `attr`) or is a `subprocess.*` call or an `os.system` call -- the same class of finding
    `tests/test_portfolio_phase_governance.py::_PortfolioArithmeticVisitor` (plan 09-03) records for
    arithmetic, applied here to filesystem/process capability instead."""

    def __init__(self) -> None:
        self.found: list[str] = []

    def visit_Call(self, node: ast.Call) -> None:
        callee = node.func
        if isinstance(callee, ast.Name) and callee.id in _WRITE_CAPABLE_CALLEE_NAMES:
            self.found.append(callee.id)
        elif isinstance(callee, ast.Attribute):
            if callee.attr in _WRITE_CAPABLE_CALLEE_NAMES:
                self.found.append(callee.attr)
            elif isinstance(callee.value, ast.Name) and callee.value.id == "subprocess":
                self.found.append(f"subprocess.{callee.attr}")
            elif (
                isinstance(callee.value, ast.Name)
                and callee.value.id == "os"
                and callee.attr == "system"
            ):
                self.found.append("os.system")
        self.generic_visit(node)


def _scan_write_capable_calls(source_text: str) -> tuple[str, ...]:
    tree = ast.parse(source_text)
    visitor = _WriteCapableCallVisitor()
    visitor.visit(tree)
    return tuple(visitor.found)


def _phase_nine_source_files() -> tuple[Path, ...]:
    """Every `src/hayes_verify/portfolio_*.py` module, derived from the tree rather than a
    hand-written enumeration -- both modules this phase ships today, and any later wave's module
    covered automatically."""
    files = tuple(sorted(SRC.glob("portfolio_*.py")))
    assert files, "phase nine source surface derivation found nothing -- vacuous derivation"
    return files


def test_no_writer_exists_anywhere_in_the_phase_nine_source_surface():
    """D9-15's capability leg, first half: the set of write-capable call sites found anywhere in
    the Phase 9 source surface is exactly empty, by `==`. `src/hayes_verify/aa4_run_record_sink.py`
    remains the layer's only sink; Phase 9 does not touch it."""
    findings: dict[str, tuple[str, ...]] = {}
    for path in _phase_nine_source_files():
        found = _scan_write_capable_calls(path.read_text(encoding="utf-8"))
        if found:
            findings[path.resolve().relative_to(REPO_ROOT).as_posix()] = found
    assert findings == {}, (
        f"write-capable call site(s) found in the Phase 9 source surface: {findings}"
    )


def test_the_writer_detector_fires_on_a_synthetic_writer():
    """The mandatory non-vacuity control (CLAUDE.md's threat-model rule): an empty-set assertion
    over a broken scanner passes exactly as loudly as over a genuinely writer-free module, so the
    same scanner is first driven against a synthetic source string built here, in the test body,
    containing a genuine write call and a genuine subprocess call, before it is trusted to assert an
    absence over the real Phase 9 source surface."""
    synthetic_source = (
        "import subprocess\n"
        "\n"
        "def write_report(path):\n"
        "    handle = open(path, 'w')\n"
        "    handle.write('synthetic')\n"
        "    subprocess.run(['echo', 'synthetic'])\n"
    )
    found = _scan_write_capable_calls(synthetic_source)
    assert "open" in found, found
    assert "write" in found, found
    assert "subprocess.run" in found, found
