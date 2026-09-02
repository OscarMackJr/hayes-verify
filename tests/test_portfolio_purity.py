"""Purity pins for `src/hayes_verify/portfolio_coverage_matrix.py`, and the schema round-trip
(Task 3 of plan 09-02).

`assert_pure` and `import_closure` are **imported** from `tests/test_aa4_launcher_purity.py`,
never reimplemented here -- `tests/test_stream_adapters_purity.py:39` is the shipped precedent for
this exact cross-file import, and `test_the_purity_helpers_are_imported_not_copied` below is this
file's own copy of that file's `test_the_helpers_are_imported_not_copied` guard, mirroring its
assembled-fragment discipline so this file's own source (which necessarily discusses both helper
names in prose) is never its own first offender.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure

from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix
from hayes_verify.stream_portfolio_reader import read_all_streams

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
MATRIX_MODULE = SRC / "portfolio_coverage_matrix.py"
READER = SRC / "stream_portfolio_reader.py"
MATRIX_SCHEMA = REPO_ROOT / "schemas" / "portfolio_coverage_matrix.schema.json"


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
