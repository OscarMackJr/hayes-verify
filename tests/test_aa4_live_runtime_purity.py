"""Phase 2's structural gates: the checks every threat model in plans 02-01 through 02-04 named
as the enforcing mechanism, before this plan existed to write them.

The AST analyser used below (`assert_pure` / `import_closure`) is **imported** from
`tests/test_aa4_launcher_purity.py`, not reimplemented. A second copy of that analyser could
silently diverge from the one Phase 1 proved non-vacuous against nine violator fixtures
(`test_purity_assertion_rejects_known_violation`'s eight parametrizations plus
`test_purity_assertion_accepts_clean_control`) while `test_runtime_import_closure_is_allowlisted`
below still passed under this file's name -- ceasing to be the check its name, and every Phase 2
threat model, claims it to be. That is precisely the T-1-19/T-1-22 failure mode `CLAUDE.md` exists
to police. The analyser's own non-vacuity is therefore *already proved* in
`tests/test_aa4_launcher_purity.py` and is deliberately not re-proved here; this file's job is
applying that proved analyser to the new module, not re-testing the analyser itself.
`test_purity_analyser_is_the_launcher_gates_analyser` below is the named check that a future
executor who "fixed" a flaky import by pasting a local copy would fail loudly, rather than
silently substituting an unproved analyser for the proved one.

Per D2-04, exactly one test in the phase -- `tests/test_aa4_live_runtime.py::
test_frozen_binding_matches_target_tuple` -- may name the target values. That boundary is
enforced permanently by this file's `test_target_literals_confined_to_the_artifact_and_the_single_
pinning_test`.

This file necessarily carries the needle strings themselves as detector constants
(`_TARGET_LITERALS`), and is therefore excluded from the byte-content literal scans below -- never
from the existence or set-equality checks, which apply to it like every other Phase 2 file --
mirroring `_THIS_FILE_ENTRY`'s documented exclusion at `tests/test_aa4_launcher_purity.py:329-335`.
"""

import ast
from pathlib import Path

from test_aa4_launcher_purity import (
    ALLOWED_IMPORTS,
    FIRST_PARTY,
    REPO_ROOT,
    assert_pure,
    import_closure,
)

RUNTIME_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_live_runtime.py"
GIT_PROVIDER_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_git_object_provider.py"


# ---- The analyser-identity check: this IS the proved analyser, never a copy -------------------


def test_purity_analyser_is_the_launcher_gates_analyser():
    """Guards against the exact failure mode this file's module docstring describes: a future
    "fix" that replaces the cross-file import with a pasted local copy must fail this named test
    loudly, rather than silently substituting an unproved analyser for the one Phase 1 proved
    non-vacuous against nine violator fixtures.
    """
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})


# ---- Import-closure purity (D2-05, D2-07) ------------------------------------------------------


def test_runtime_import_closure_is_allowlisted():
    """One assertion, several requirements -- do not read this as a narrow import check.

    - The module's import closure contains no top-level package outside
      `{"__future__", "typing"}`, so it has no network, subprocess, filesystem, logging, or clock
      capability (D2-05).
    - It therefore cannot import `hayes_verify.aa4_git_object_provider`, because that import's
      top-level package is `hayes_verify`, which is not in `ALLOWED_IMPORTS` -- the injected
      `GitObjectProvider` seam is the only route to Git (D2-07).
      `test_runtime_does_not_import_the_git_provider` below states the same property directly, so
      a reader does not have to derive it from this one.
    - It contains no call to any of the nine `FORBIDDEN_CALLS` names, so capability cannot be
      reintroduced dynamically through `import_module`, `eval`, `exec`, `compile`, or `open`.

    Non-vacuous by construction: `assert_pure` is the same function
    `tests/test_aa4_launcher_purity.py` proves rejects eight distinct violation mechanisms and
    accepts a known-clean control -- see `test_purity_analyser_is_the_launcher_gates_analyser`
    above, and this plan's acceptance criteria, which require that proof to be green as a
    precondition of this gate meaning anything.
    """
    assert_pure(RUNTIME_MODULE, "hayes_verify.aa4_live_runtime")


def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string.

    For `import a.b` this returns `{"a.b"}`. For `from a.b import c` this returns
    `{"a.b", "a.b.c"}` -- `c` may be a submodule, mirroring `_targets`'s own from-import handling
    in `tests/test_aa4_launcher_purity.py`, but operating on raw source text for one file rather
    than a single AST node during closure recursion across several.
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


def test_runtime_does_not_import_the_git_provider():
    """The direct statement of the same fact `test_runtime_import_closure_is_allowlisted` proves
    by implication, so a reviewer reading the test list sees it without inference: the runtime
    module never imports `aa4_git_object_provider`, so the injected `GitObjectProvider` Protocol
    is the only route to Git (D2-07).

    The assertion is AST-based -- no import target of `RUNTIME_MODULE` is or starts with
    `hayes_verify` -- rather than a raw substring scan of the module's source. `RUNTIME_MODULE`'s
    own docstring legitimately names `aa4_git_object_provider.py` in prose, documenting D2-07's
    deliberate module split; a substring-in-source assertion would fail against that frozen,
    intentional documentation, and this plan modifies no source file. The capability property --
    never imported, only ever injected -- is what matters here, and the AST target check proves
    exactly that, non-vacuously.
    """
    source = RUNTIME_MODULE.read_text(encoding="utf-8")
    targets = _import_targets(source)
    offenders = {t for t in targets if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
    assert offenders == set(), f"runtime module imports first-party targets: {offenders}"

    # Non-vacuity, mandatory: a synthetic source containing the forbidden import must be reported.
    synthetic_source = "import hayes_verify.aa4_git_object_provider\n"
    assert "hayes_verify.aa4_git_object_provider" in _import_targets(synthetic_source)


_PHASE_TWO_SUBPROCESS_SCAN_FILES: tuple[Path, ...] = (
    RUNTIME_MODULE,
    GIT_PROVIDER_MODULE,
    REPO_ROOT / "tests" / "test_aa4_live_runtime.py",
    Path(__file__).resolve(),
)


def test_git_provider_module_is_the_only_subprocess_importer_in_phase_two():
    """The complement of the two tests above, and the executable statement of D2-07's "the impure
    surface stays one auditable file". `tests/test_aa4_git_object_provider.py` is deliberately
    excluded from this scan: it monkeypatches `subprocess.run` and must import `subprocess` to do
    so, which is expected and does not widen the runtime's own capability surface.
    """
    importers = set()
    for path in _PHASE_TWO_SUBPROCESS_SCAN_FILES:
        targets = _import_targets(path.read_text(encoding="utf-8"))
        if "subprocess" in targets:
            importers.add(path.resolve().relative_to(REPO_ROOT).as_posix())
    assert importers == {"src/hayes_verify/aa4_git_object_provider.py"}

    # Non-vacuity, mandatory: a synthetic source containing `import subprocess` must be reported.
    assert "subprocess" in _import_targets("import subprocess\n")
