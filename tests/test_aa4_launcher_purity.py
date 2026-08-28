"""Recursive AST import-closure analyser for LAUNCH-05's structural purity assertion.

Scoping (locked, see PLAN 01-01 <decisions_settled_here>): the assertion under test is NOT
"the full transitive closure contains no network module" -- that is unsatisfiable, because
`typing` (required by D-04's Protocols) reaches `socket` through
`typing -> collections -> heapq -> doctest -> pdb -> pydoc -> platform -> socket`. The precise
assertion this module proves is: the launcher's own source, plus the transitive closure over
first-party `hayes_verify.*` modules it imports, imports only `__future__` and `typing`, and
contains no forbidden call site. Recursion stops at the stdlib/third-party boundary and never
follows into it.

Deliberate divergence from this project's existing negative-assertion idiom (D-19):
`tests/test_github_api_invocation.py` proves a negative with
`monkeypatch.setattr(subprocess, "run", fake_run)`. That idiom needs a call site to patch. The
launcher has none by design (D-02), and creating one purely to patch it would contradict D-02.
Substituting this import-graph assertion is a deliberate strengthening of the project's proof
technique, not unfamiliarity with the existing pattern.

Origin guard: first-party `find_spec` origins are asserted to resolve inside REPO_ROOT before
this analyser will recurse into them. Without this guard, an editable-install `.pth` on a
foreign interpreter can silently redirect `hayes_verify` resolution into a different checkout --
see this plan's `<shell_conventions>` for the measured foreign-worktree hazard this defeats.
Fixture modules are read by path with `ast.parse` and are never imported by this test module, so
`violator_file_write.py`'s `open(..., "w")` call site never executes.
"""

import ast
import importlib.util
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
LAUNCHER = REPO_ROOT / "src" / "hayes_verify" / "aa4_github_app_launcher.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "aa4_purity"

ALLOWED_IMPORTS = frozenset({"__future__", "typing"})
FORBIDDEN_CALLS = frozenset(
    {
        "__import__",
        "import_module",
        "eval",
        "exec",
        "compile",
        "open",
        "print",
        "input",
        "breakpoint",
    }
)
FIRST_PARTY = "hayes_verify"


def _require_in_repo(path: Path, name: str) -> Path:
    """Resolve `path` and assert it lies inside REPO_ROOT. Loud failure, never a silent pass."""
    resolved = path.resolve()
    assert str(resolved).startswith(str(REPO_ROOT)), (
        f"{name} resolved outside the repository root: {path}"
    )
    return resolved


def _spec_path(name: str) -> Path | None:
    try:
        spec = importlib.util.find_spec(name)
    except (ImportError, AttributeError, ValueError):
        return None
    if spec is None or not spec.origin or not spec.origin.endswith(".py"):
        return None
    path = Path(spec.origin)
    if name == FIRST_PARTY or name.startswith(FIRST_PARTY + "."):
        return _require_in_repo(path, name)
    return path


def _targets(node: ast.AST, module_name: str) -> list[str]:
    if isinstance(node, ast.Import):
        return [alias.name for alias in node.names]
    parts = module_name.split(".")
    if node.level:
        base = ".".join(parts[: max(len(parts) - node.level, 0)])
        head = f"{base}.{node.module}" if node.module else base
    else:
        head = node.module or ""
    if not head:
        return []
    # `from X import Y` -- Y may be a SUBMODULE, so emit X.Y as well as X.
    return [head] + [f"{head}.{a.name}" for a in node.names if a.name != "*"]


def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]:
    """Return (top-level packages imported, dynamic-call sites), following only into first-party
    source. Never follows into stdlib or third-party -- see module docstring's scoping note."""
    seen: set[str] = set()
    tops: set[str] = set()
    dynamic: list[tuple[str, str]] = []
    pending: list[tuple[str, Path]] = [(module_name, source)]
    while pending:
        name, path = pending.pop()
        if name in seen:
            continue
        seen.add(name)
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for target in _targets(node, name):
                    top = target.split(".")[0]
                    if top != "__future__" and importlib.util.find_spec(top) is None:
                        continue  # `from X import some_name` where some_name is an attribute
                    tops.add(top)
                    if target == FIRST_PARTY or target.startswith(FIRST_PARTY + "."):
                        child = _spec_path(target)
                        if child is not None:
                            pending.append((target, child))
            elif isinstance(node, ast.Call):
                fn = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
                if fn in FORBIDDEN_CALLS:
                    dynamic.append((name, fn))
    return tops, dynamic


def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)


# ---- NON-VACUITY: the assertion must REJECT each known violation, for the right reason -------
@pytest.mark.parametrize(
    ("fixture_name", "expected_match"),
    [
        ("violator_toplevel_network", "disallowed imports.*socket"),
        ("violator_function_local_subprocess", "disallowed imports.*subprocess"),
        ("violator_transitive_first_party", "disallowed imports.*subprocess"),
        ("violator_aliased_from_import", "disallowed imports.*http"),
        ("violator_dynamic_import", "dynamic/IO call sites.*import_module"),
        ("violator_logging", "disallowed imports.*logging"),
        ("violator_file_write", "dynamic/IO call sites.*open"),
    ],
)
def test_purity_assertion_rejects_known_violation(fixture_name, expected_match):
    with pytest.raises(AssertionError, match=expected_match):
        assert_pure(FIXTURES / f"{fixture_name}.py", f"fixtures.{fixture_name}")


# ---- NON-VACUITY, other direction: the assertion must ACCEPT a known-clean module -------------
def test_purity_assertion_accepts_clean_control():
    assert_pure(FIXTURES / "clean_control.py", "fixtures.clean_control")


# ---- Origin guard: a first-party module resolved outside REPO_ROOT is a loud error ------------
def test_first_party_origin_outside_repo_is_rejected():
    """Pins `_require_in_repo` in both directions.

    The concrete hazard: an editable-install `.pth` on a foreign interpreter resolves
    `hayes_verify` into a sibling worktree (`hayes-aa4-runtime-promotion`). Without this guard,
    `violator_transitive_first_party` could be "rejected" on the strength of another
    repository's `provenance.py`, which happens to also import `subprocess` -- passing the test
    for the wrong reason. The positive control (an in-repo path) proves the guard is not simply
    rejecting everything.
    """
    foreign = (
        REPO_ROOT.parent
        / "hayes-aa4-runtime-promotion"
        / "src"
        / "hayes_verify"
        / "provenance.py"
    )
    with pytest.raises(AssertionError, match="resolved outside the repository root"):
        _require_in_repo(foreign, "hayes_verify.provenance")

    # Positive control: an in-repository path must NOT raise.
    _require_in_repo(LAUNCHER, "launcher")
