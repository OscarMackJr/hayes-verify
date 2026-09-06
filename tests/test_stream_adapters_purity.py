"""ROADMAP criterion 4's enforcing gate for all three Phase 7 stream adapters (T-7-14, T-7-15,
T-7-45, T-7-46).

`assert_pure` and `import_closure` are **imported** from `tests/test_aa4_launcher_purity.py`, never
reimplemented here. `tests/` carries no `__init__.py` and `pyproject.toml` sets no import mode, so
pytest's default prepend mode resolves this cross-file import without incident -- the mechanism
Phase 2's `02-05` plan established (`tests/test_aa4_live_runtime_purity.py` is the shipped
precedent) and this repository has used at every purity gate since. A pasted local copy of either
helper would fork the gate from the one Phase 1 proved non-vacuous against eight known violation
fixtures and a clean control -- ROADMAP criterion 4's citation of `assert_pure` "as written" would
stop being true the moment that happened. `test_the_helpers_are_imported_not_copied` below is the
named check that a future "fix" pasting a local copy would fail loudly.

Three separately named per-adapter closure tests, not one parametrized function: ROADMAP
criterion 4 and this phase's own validation map cite the per-adapter function name directly, and a
parametrized function would make each citation resolve to a parameter id rather than to a real,
independently-collected function.

`test_the_adapters_do_not_import_the_provider` is AST-based, never a raw substring scan over the
adapter source text. Each adapter's own module docstring legitimately discusses the provider's role
in prose (D7-09's seam-injection discipline), and a substring scan would turn that honest
documentation into a gate failure -- the same reasoning `tests/test_aa4_live_runtime_purity.py`'s
own `test_runtime_does_not_import_the_git_provider` recorded for the Phase 2 equivalent.

`test_the_purity_gate_rejects_the_reader` is the mandatory non-vacuity control for the gate itself
(T-7-45): the composition root `src/hayes_verify/stream_portfolio_reader.py` this phase's plan
07-07 also creates legitimately imports the provider and reads a manifest from disk, so it is
genuinely impure, and `assert_pure` must raise for it. A purity gate never observed to reject
anything proves nothing; using a real impure module rather than a synthetic fixture keeps the
control honest and durable against drift in either module.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
READER = SRC / "stream_portfolio_reader.py"

ADAPTERS: tuple[tuple[Path, str], ...] = (
    (SRC / "stream_adapter_aa4.py", "hayes_verify.stream_adapter_aa4"),
    (SRC / "stream_adapter_ruby.py", "hayes_verify.stream_adapter_ruby"),
    (SRC / "stream_adapter_cpp3.py", "hayes_verify.stream_adapter_cpp3"),
)

_PROVIDER_TARGETS = frozenset(
    {"hayes_verify.stream_git_object_provider", "stream_git_object_provider"}
)


# ---- The analyser-identity check: this IS the proved analyser, never a copy -------------------


def test_the_helpers_are_imported_not_copied():
    """A future edit that inlines a copy of either helper fails here, loudly, rather than silently
    substituting an unproved analyser for the one `tests/test_aa4_launcher_purity.py` already
    proved non-vacuous (T-7-46).

    The two forbidden needles are assembled from fragments at call time, never written as a
    contiguous literal, because this file's own source necessarily discusses both helper names --
    a literal `"def " + "assert_pure"` written whole would make this test its own first offender,
    mirroring `tests/test_stream_phase_governance.py`'s `_assemble_approver_domain_token`
    discipline.
    """
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in ("assert_pure", "import_closure"):
        assert def_keyword + helper_name not in source
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"


# ---- Per-adapter import-closure purity (T-7-14), one named function per adapter ---------------


def test_stream_adapter_aa4_import_closure_is_allowlisted():
    """The AA4 stream adapter's transitive import closure is exactly `{__future__, typing}`,
    proved by `assert_pure` imported verbatim (D7-09)."""
    assert_pure(SRC / "stream_adapter_aa4.py", "hayes_verify.stream_adapter_aa4")


def test_stream_adapter_ruby_import_closure_is_allowlisted():
    """The Ruby stream adapter's transitive import closure is exactly `{__future__, typing}`,
    proved by `assert_pure` imported verbatim (D7-09)."""
    assert_pure(SRC / "stream_adapter_ruby.py", "hayes_verify.stream_adapter_ruby")


def test_stream_adapter_cpp3_import_closure_is_allowlisted():
    """The C++ stream adapter's transitive import closure is exactly `{__future__, typing}`,
    proved by `assert_pure` imported verbatim (D7-09)."""
    assert_pure(SRC / "stream_adapter_cpp3.py", "hayes_verify.stream_adapter_cpp3")


def test_stream_identity_authority_import_closure_is_allowlisted():
    """D8-13: the IDENT-03 authority predicate's transitive import closure is exactly
    `{__future__, typing}`, proved by `assert_pure` imported verbatim. ROADMAP criterion 4 names
    `assert_pure` and `import_closure` by name, and both are imported verbatim here, never
    reimplemented -- `test_the_helpers_are_imported_not_copied` above is the enforcing check
    against exactly that hand-roll, applying equally to this new pure sibling of the three
    adapters."""
    assert_pure(
        SRC / "stream_identity_authority.py", "hayes_verify.stream_identity_authority"
    )


def test_each_adapter_closure_is_exactly_the_two_allowed_modules():
    """`assert_pure` checks a subset relation (`tops <= ALLOWED_IMPORTS`); this pins the exact set
    via `import_closure` directly, so an adapter that drops an import and gains nothing still reads
    as a change here rather than as silence."""
    for path, module_name in ADAPTERS:
        tops, dynamic = import_closure(path, module_name)
        assert tops == frozenset({"__future__", "typing"}), (module_name, sorted(tops))
        assert dynamic == [], (module_name, dynamic)
    # Sanity: the imported ALLOWED_IMPORTS is the same set every closure is pinned against above.
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})


def test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules():
    """08-REVIEW.md WR-03's enforcing check. `stream_identity_authority.py`'s own docstring claims
    its closure is *exactly* `{__future__, typing}`, and cited
    `test_stream_identity_authority_import_closure_is_allowlisted` above as the continuous form of
    that claim -- but `assert_pure` asserts a **subset** relation, which is the weaker half. The
    exact-set pin lived only in `test_each_adapter_closure_is_exactly_the_two_allowed_modules`,
    whose `ADAPTERS` tuple was not extended when the new pure module was added, so the module got
    the weaker check while its docstring cited the stronger claim.

    The claim happens to hold today, which is precisely the Phase 1 pattern CLAUDE.md records: the
    invariant holds, so nothing fails and nothing notices. A dedicated function rather than a
    fourth `ADAPTERS` entry, because this module is not an adapter -- `test_the_adapters_do_not_
    import_the_provider` iterates the same tuple and its name would stop being true.
    """
    tops, dynamic = import_closure(
        SRC / "stream_identity_authority.py", "hayes_verify.stream_identity_authority"
    )
    assert tops == frozenset({"__future__", "typing"}), sorted(tops)
    assert dynamic == [], dynamic


# ---- The adapters never import the provider (T-7-15), AST-based, not a substring scan ---------


def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string.

    For `import a.b` this returns `{"a.b"}`. For `from a.b import c` this returns
    `{"a.b", "a.b.c"}` -- `c` may be a submodule, mirroring `_targets`'s own from-import handling in
    `tests/test_aa4_launcher_purity.py` and `test_aa4_live_runtime_purity.py`'s own local copy of
    this helper for a single file's raw source text.
    """
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
    return targets


def test_the_adapters_do_not_import_the_provider():
    """None of the three adapters imports this phase's one deliberately impure provider module, by
    name or otherwise -- the injected zero-argument `StreamSnapshotSeam` is the only route to git
    (D7-09)."""
    for path, module_name in ADAPTERS:
        source = path.read_text(encoding="utf-8")
        targets = _import_targets(source)
        offenders = targets & _PROVIDER_TARGETS
        assert offenders == set(), f"{module_name} imports the provider: {offenders}"

    # Non-vacuity, mandatory: a synthetic source containing the forbidden import must be reported.
    synthetic_source = "from hayes_verify import stream_git_object_provider\n"
    assert "hayes_verify.stream_git_object_provider" in _import_targets(synthetic_source)


# ---- The purity gate must reject something genuinely impure (T-7-45) --------------------------


def test_the_purity_gate_rejects_the_reader():
    """The mandatory non-vacuity control: `src/hayes_verify/stream_portfolio_reader.py` (created by
    this same plan's Task 2) legitimately imports the provider and reads a manifest from disk, so
    it is genuinely impure, and `assert_pure` must raise for it. The produced `disallowed imports:`
    list is recorded verbatim in this plan's own SUMMARY, per this plan's acceptance criteria --
    that recording is the evidence the gate discriminates rather than the claim that it does.
    """
    with pytest.raises(AssertionError, match="disallowed imports"):
        assert_pure(READER, "hayes_verify.stream_portfolio_reader")
