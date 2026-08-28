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

from hayes_verify.aa4_github_app_launcher import (
    APP_ID,
    INSTALLATION_ID,
    REPOSITORY_REGISTRY_IDENTITY,
    REQUIRED_PERMISSIONS,
    build_github_app_binding,
)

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


# ---- Launcher-facing structural assertions (LAUNCH-01, LAUNCH-02, LAUNCH-05, D-02) -------------


def _compliant_state(**extra: object) -> dict:
    """A module-local stub installation state that passes identity, scope, and permissions."""
    return {
        "app_id": APP_ID,
        "installation_id": INSTALLATION_ID,
        "repository_selection": "selected",
        "repositories": [REPOSITORY_REGISTRY_IDENTITY],
        "permissions": dict(REQUIRED_PERMISSIONS),
        **extra,
    }


def _compliant_provenance(**extra: object) -> dict:
    """A module-local stub provenance dict carrying the five allowlisted keys."""
    return {
        "collector": "test_aa4_launcher_purity",
        "collector_version": "1.0.0",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-28T00:00:00Z",
        "command_or_method": "test",
        **extra,
    }


def test_launcher_import_closure_is_allowlisted():
    """One assertion, four requirements -- do not read this as a narrow import check.

    - LAUNCH-05, no network call: socket/urllib/http/httpx/requests are outside ALLOWED_IMPORTS,
      so no network capability can exist. D-19's proof is this assertion itself; there is no
      call site to monkeypatch.
    - D-02, no subprocess: subprocess is outside the allowlist, transitively as well as
      directly -- hayes_verify.provenance is the measured real-source instance of that hazard.
    - LAUNCH-01, no key file can be read: pathlib/os/io are outside the allowlist and builtin
      open is in FORBIDDEN_CALLS, so the module cannot read a private-key file at all.
    - LAUNCH-02 structural half (D-18.1): logging is outside the allowlist, so the module
      cannot log, and print is in FORBIDDEN_CALLS, so it cannot echo.

    Non-vacuous by construction: the same assert_pure is proved in plan 01-01 to reject all
    seven violator fixtures, accept the clean control, and refuse a first-party origin resolved
    outside this repository.
    """
    assert_pure(LAUNCHER, "hayes_verify.aa4_github_app_launcher")


_FORBIDDEN_RECORD_KEYS = frozenset(
    {"client", "token", "jwt", "private_key", "secret", "credential_path"}
)


def _walk_keys(value: object):
    """Yield every dict key found anywhere in `value`, however deeply nested."""
    if isinstance(value, dict):
        for key, sub in value.items():
            yield key
            yield from _walk_keys(sub)
    elif isinstance(value, list):
        for item in value:
            yield from _walk_keys(item)


def test_no_token_artifacts():
    """Two independent absence proofs, source-level and record-level.

    The schema's root `additionalProperties: false` (plan 01-02) is the second, independent
    rejection of the same class of key; together with the import allowlist above, an
    unauthenticated fallback client has no HTTP capability to be built with and nowhere in a
    valid record to live.
    """
    source = LAUNCHER.read_text(encoding="utf-8")
    stripped = "\n".join(
        line for line in source.splitlines() if not line.strip().startswith("#")
    ).lower()

    for literal in ("api.github.com", "/access_tokens", "https://"):
        assert literal not in stripped, f"forbidden literal present in launcher source: {literal}"
    for fragment in ("jwt", "private_key"):
        assert fragment not in stripped, f"forbidden identifier fragment present: {fragment}"

    def installation_state_provider():
        return _compliant_state()

    def credential_provider():
        return {"available": True}

    record = build_github_app_binding(
        installation_state_provider=installation_state_provider,
        credential_provider=credential_provider,
        provenance=_compliant_provenance(),
    )

    found_keys = {key.lower() for key in _walk_keys(record)}
    assert found_keys.isdisjoint(_FORBIDDEN_RECORD_KEYS)


PHASE_FILES_OWNED: tuple[str, ...] = (
    "src/hayes_verify/aa4_github_app_launcher.py",
    "schemas/aa4_governed_result.schema.json",
    "tests/test_aa4_launcher_purity.py",
    "tests/test_aa4_governed_result_schema.py",
    "tests/fixtures/aa4_purity/clean_control.py",
    "tests/fixtures/aa4_purity/violator_toplevel_network.py",
    "tests/fixtures/aa4_purity/violator_function_local_subprocess.py",
    "tests/fixtures/aa4_purity/violator_transitive_first_party.py",
    "tests/fixtures/aa4_purity/violator_aliased_from_import.py",
    "tests/fixtures/aa4_purity/violator_dynamic_import.py",
    "tests/fixtures/aa4_purity/violator_logging.py",
    "tests/fixtures/aa4_purity/violator_file_write.py",
)
assert len(PHASE_FILES_OWNED) == 12

_KEY_MATERIAL_PATTERNS: tuple[str, ...] = (
    "BEGIN RSA PRIVATE KEY",
    "BEGIN PRIVATE KEY",
    "BEGIN OPENSSH PRIVATE KEY",
    "ghs_",
    "ghp_",
    "github_pat_",
)

# This file's own repo-relative path -- excluded from the byte-content scan in
# test_no_key_material_in_repository below, never from the existence/set-equality checks there.
# See that test's docstring for why: this module necessarily carries the six pattern strings
# above as literal Python constants (to detect them elsewhere) plus a synthetic PEM-header
# control (below), so scanning its own source for those same substrings always finds them --
# not a key-material leak, a guaranteed false positive from the detector's own definition.
_THIS_FILE_ENTRY = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()


def _contains_key_material(text: str) -> bool:
    return any(pattern in text for pattern in _KEY_MATERIAL_PATTERNS)


def test_no_key_material_in_repository():
    """Sweeps the twelve phase files this plan can itself guarantee are on disk when it runs.

    The thirteenth phase file, tests/test_aa4_github_app_launcher.py, is plan 01-04's own-wave
    sibling output and is deliberately excluded from PHASE_FILES_OWNED -- see PLAN 01-05
    <decisions_settled_here>. Plan 01-06 Task 1 enumerates all thirteen, in wave 4, after both
    plans have landed. This test advances TEST-03 ahead of Phase 5's repository-wide sweep.

    This file itself (tests/test_aa4_launcher_purity.py) is skipped in the byte-content loop
    only, for the reason recorded at _THIS_FILE_ENTRY's definition above; it still participates
    fully in the existence and set-equality assertions below.
    """
    existing = {entry for entry in PHASE_FILES_OWNED if (REPO_ROOT / entry).is_file()}
    assert existing == set(PHASE_FILES_OWNED), (
        f"missing phase files: {set(PHASE_FILES_OWNED) - existing}"
    )

    fixture_dir_entries = {p.relative_to(REPO_ROOT).as_posix() for p in FIXTURES.glob("*.py")}
    fixture_owned = {
        entry for entry in PHASE_FILES_OWNED if entry.startswith("tests/fixtures/aa4_purity/")
    }
    assert fixture_dir_entries == fixture_owned

    for entry in PHASE_FILES_OWNED:
        if entry == _THIS_FILE_ENTRY:
            continue
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert not _contains_key_material(text), f"key material pattern found in {entry}"

    # Non-vacuity, mandatory: prove the scanner itself detects a synthetic positive control.
    synthetic_control = (
        "-----BEGIN RSA PRIVATE KEY-----\nMIIsyntheticControlOnly\n-----END RSA PRIVATE KEY-----"
    )
    assert _contains_key_material(synthetic_control)
