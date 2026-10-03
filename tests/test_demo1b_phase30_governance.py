"""Phase 30 governance: D30-07's demo1b network-import confinement gate, a per-module exact
import allowlist (the generalised Phase 29 CR-02 fix), an environment/log ban for every demo1b
source module, a check that every demo1b test file names the netblock, and a demo1b-side pin of
the landed module set (30-02).

This file is on its own demo1b surface (it matches `tests/test_demo1b_*.py`) and imports no
network-capable module itself: `__future__`, `ast`, `pathlib`, `typing`, and nothing else. It
does not import `tests/test_aa4_suite_offline.py` (that module imports `socket`): the AST
machinery below is a copy, by pattern, of that module's own mechanism, not a reuse of it.

D30-07 is additive: `tests/test_aa4_suite_offline.py`'s own
`test_suite_wide_network_capable_imports_are_confined` is untouched by this file.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_phase30_governance.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_NETBLOCK_REPRODUCTION_PREFIX: Final[str] = (
    "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock"
)

# The exact 11 members of tests/test_aa4_suite_offline.py's own _NETWORK_CAPABLE_MODULES set.
_NETWORK_CAPABLE_MODULES: Final[frozenset[str]] = frozenset(
    {
        "subprocess",
        "socket",
        "http",
        "urllib",
        "requests",
        "httpx",
        "ftplib",
        "telnetlib",
        "smtplib",
        "asyncio",
        "importlib",
    }
)

# Both markers are always offences (P30-H14 (a): fail closed on unparseable/malformed input).
_MARKER_TARGETS: Final[frozenset[str]] = frozenset({"<relative>", "<unparseable>"})

# D30-07: exactly one sanctioned entry for the whole phase.
_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS: Final[dict[str, frozenset[str]]] = {
    "src/hayes_verify/demo1b_github_transport.py": frozenset({"urllib"}),
}

# Phase 31 (D31-03, P30-H13): the one place os.environ may be read -- the run entry module, and
# only it. Each entry maps to the exact sorted tuple of `_environment_or_log_problems` strings the
# module produces now; 31-02 widens this tuple in the same commit that adds the read.
# 31-02 Task 2 (D31-03), measured from the module: exactly one `environ` attribute (main's one
# credential read), one `os` import, and one `print` call (`_emit`, the report and refusal lines).
_SANCTIONED_DEMO1B_ENVIRONMENT_READERS: Final[dict[str, tuple[str, ...]]] = {
    "src/hayes_verify/demo1b_run.py": (
        "disallowed attribute: 'environ'",
        "disallowed call: 'print'",
        "disallowed import: 'os'",
    ),
}

# The 30-02/30-03 row set: one row per landed module, measured from its own AST at this commit.
# `demo1b_github_transport.py`'s `hayes` is empty -- it imports no `hayes_verify` name at all.
# `demo1b_live_target_resolution.py` reads exactly the three transport reads it calls (D30-07:
# no alias on the `hayes_verify` import, so the bound name is the submodule's own name).
_PHASE_30_MODULE_IMPORTS: Final[dict[str, dict[str, object]]] = {
    "demo1b_github_transport.py": {
        "plain": frozenset(
            {"base64", "hashlib", "json", "re", "urllib.error", "urllib.parse", "urllib.request"}
        ),
        "from": frozenset({"__future__", "collections.abc", "typing"}),
        "hayes": {},
    },
    "demo1b_live_target_resolution.py": {
        "plain": frozenset({"re"}),
        "from": frozenset({"__future__", "collections.abc", "typing", "hayes_verify"}),
        "hayes": {
            "demo1b_github_transport": frozenset({"read_repository", "read_commit", "read_tree"})
        },
    },
    "demo1b_live_repository_evidence_provider.py": {
        "plain": frozenset({"hashlib", "re"}),
        "from": frozenset({"__future__", "typing", "hayes_verify"}),
        "hayes": {
            "demo1b_github_transport": frozenset(
                {
                    "REPOSITORY_OWNER",
                    "REPOSITORY_NAME",
                    "read_commit",
                    "read_tree",
                    "read_blob",
                    "TransportRefusedError",
                    "Fetch",
                }
            )
        },
    },
    "demo1b_live_platform_evidence_provider.py": {
        "plain": frozenset({"hashlib", "json"}),
        "from": frozenset({"__future__", "typing", "hayes_verify"}),
        "hayes": {
            "demo1b_github_transport": frozenset(
                {
                    "REPOSITORY_OWNER",
                    "REPOSITORY_NAME",
                    "read_repository",
                    "read_commit",
                    "read_tree",
                    "read_blob",
                    "TransportRefusedError",
                    "Fetch",
                }
            )
        },
    },
    "demo1b_retained_response_writer.py": {
        "plain": frozenset({"hashlib", "json", "re"}),
        "from": frozenset({"__future__", "pathlib", "typing", "hayes_verify"}),
        "hayes": {
            "demo1b_contracts": frozenset({"live_assessment_package_problems"}),
            "demo1b_github_transport": frozenset({"Fetch", "TransportResponse"}),
        },
    },
    "demo1b_retained_response_replay_provider.py": {
        "plain": frozenset({"hashlib", "json", "re"}),
        "from": frozenset({"__future__", "pathlib", "typing"}),
        "hayes": {},
    },
    "demo1b_evidence_acquisition.py": {
        "plain": frozenset({"re"}),
        "from": frozenset(
            {"__future__", "collections.abc", "pathlib", "typing", "hayes_verify"}
        ),
        "hayes": {
            "demo1a_applicability_resolution": frozenset({"resolve_every_control"}),
            "demo1a_contracts": frozenset({"CONTROL_OUTCOMES", "document_sha256"}),
            "demo1a_control_collectors": frozenset(
                {
                    "CONTROL_BINDINGS",
                    "collector_ems_ctrl_009",
                    "collector_ems_ctrl_010",
                    "collector_ems_ctrl_011",
                    "collector_ems_ctrl_012",
                    "collector_ems_ctrl_013",
                    "collector_ems_ctrl_014",
                    "collector_ems_ctrl_015",
                    "collector_ems_ctrl_017",
                    "collector_ems_ctrl_018",
                    "collector_ems_ctrl_019",
                    "collector_ems_ctrl_020",
                    "collector_ems_ctrl_021",
                    "collector_ems_ctrl_022",
                    "collector_ems_ctrl_030",
                    "collector_ems_ctrl_033",
                    "collector_ems_ctrl_039",
                    "collector_ems_ctrl_042",
                    "collector_ems_ctrl_052",
                    "collector_ems_ctrl_062",
                    "collector_ems_ctrl_075",
                    "collector_ems_ctrl_079",
                }
            ),
            "demo1a_control_evaluators": frozenset(
                {"evaluate_every_control", "run_status_of"}
            ),
            "demo1a_git_reader": frozenset({"resolve_head_commit"}),
            "demo1a_profile_approval_gate": frozenset(
                {"ProfileApprovalRefusedError", "require_approved_profile"}
            ),
            "demo1a_run_entrypoint": frozenset({"build_input_digest", "build_run_id"}),
            "demo1b_contracts": frozenset({"live_target_contract_errors"}),
            "demo1b_live_target_resolution": frozenset(
                {
                    "LiveTargetResolutionRefusedError",
                    "LiveTargetResolutionUnavailableError",
                    "require_resolved_live_target",
                }
            ),
            "demo1b_live_repository_evidence_provider": frozenset(
                {"LiveRepositoryEvidenceSource"}
            ),
            "demo1b_live_platform_evidence_provider": frozenset(
                {"LivePlatformEvidenceSource"}
            ),
            "demo1b_retained_response_writer": frozenset(
                {"RetainedWriteRefusedError", "RetainingFetch", "write_live_package"}
            ),
        },
    },
    # Phase 31 (D31-03): the run entry module, measured from its own AST at 31-01 and re-measured
    # at 31-02 Task 1 (the pinned run inputs: contract, profile route, registry, the run) and at
    # 31-02 Task 2 (`main`: the credential variable's name and `make_fetch`).
    "demo1b_run.py": {
        "plain": frozenset({"hashlib", "json", "os", "re", "tempfile"}),
        "from": frozenset(
            {"__future__", "collections.abc", "datetime", "pathlib", "typing", "hayes_verify"}
        ),
        "hayes": {
            "demo1a_git_reader": frozenset({"resolve_head_commit"}),
            "demo1a_profile_approval_gate": frozenset(
                {"ProfileApprovalRefusedError", "load_approved_profile"}
            ),
            "demo1b_evidence_acquisition": frozenset({"run_live_assessment"}),
            "demo1b_github_transport": frozenset(
                {
                    "CREDENTIAL_ENV_VAR_NAME",
                    "REPOSITORY_HOST",
                    "REPOSITORY_OWNER",
                    "REPOSITORY_NAME",
                    "make_fetch",
                }
            ),
            "demo1b_live_target_resolution": frozenset({"LiveTargetRegistration"}),
        },
    },
}

# The Phase 30 source modules on disk at this commit, in landing order (P30-H15).
PHASE_30_MODULES_LANDED: Final[tuple[str, ...]] = (
    "demo1b_github_transport.py",
    "demo1b_live_target_resolution.py",
    "demo1b_live_repository_evidence_provider.py",
    "demo1b_live_platform_evidence_provider.py",
    "demo1b_retained_response_writer.py",
    "demo1b_retained_response_replay_provider.py",
    "demo1b_evidence_acquisition.py",
    # Phase 31 (D31-03).
    "demo1b_run.py",
)

# For every demo1b test-surface file, the exact bare-name imports of sibling tests/ modules it
# makes -- so a transitive reach through a test helper is visible and pinned. The five Phase 29
# files and tests/demo1b_recorded_github.py are read, never edited.
_SANCTIONED_TEST_HELPER_IMPORTS: Final[dict[str, frozenset[str]]] = {
    "tests/test_demo1b_contracts.py": frozenset(),
    "tests/test_demo1b_contracts_hardening.py": frozenset(),
    "tests/test_demo1b_live_assessment_package_schema.py": frozenset(),
    "tests/test_demo1b_live_target_contract_schema.py": frozenset(
        {"test_demo1a_certification_gate_record"}
    ),
    "tests/test_demo1b_review_gate_record.py": frozenset(
        {"test_demo1a_certification_gate_record", "test_demo1b_live_assessment_package_schema"}
    ),
    "tests/test_demo1b_github_transport.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_phase30_governance.py": frozenset(),
    "tests/demo1b_recorded_github.py": frozenset(),
    "tests/test_demo1b_live_target_resolution.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_live_repository_evidence_provider.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_live_platform_evidence_provider.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_retained_response_writer.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_retained_response_replay_provider.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_evidence_acquisition.py": frozenset(
        {"demo1b_recorded_github", "test_demo1a_evidence_acquisition"}
    ),
    "tests/test_demo1b_live_assessment_run.py": frozenset(
        {
            "demo1b_recorded_github",
            "test_demo1a_evidence_acquisition",
            "test_demo1a_applicability_resolution",
        }
    ),
    # Phase 31 (D31-03).
    "tests/test_demo1b_consumption_record.py": frozenset(),
    "tests/test_demo1b_run.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_go_no_go_gate_record.py": frozenset(
        {"test_demo1a_certification_gate_record"}
    ),
    # Phase 32.
    "tests/demo1b_sealed_package.py": frozenset(),
    "tests/test_demo1b_live_package_replay.py": frozenset(
        {
            "demo1b_recorded_github",
            "demo1b_sealed_package",
            "test_demo1a_applicability_resolution",
            "test_demo1a_evidence_acquisition",
        }
    ),
    "tests/demo1b_acceptance_builder.py": frozenset(),
    "tests/test_demo1b_acceptance_packet.py": frozenset(
        {
            "demo1b_acceptance_builder",
            "demo1b_sealed_package",
        }
    ),
    "tests/test_demo1b_acceptance_gate_record.py": frozenset(
        {
            "test_demo1a_certification_gate_record",
        }
    ),
}


def _import_targets(source_text: str) -> set[str]:
    """A copy, by pattern, of `tests/test_aa4_suite_offline.py`'s `_import_targets`: every
    `Import`/`ImportFrom` target string, plus the `import_module`/`__import__` dynamic closure.
    Additionally: a relative `ImportFrom` (`node.level > 0`) adds the target `"<relative>"`; a
    `SyntaxError` returns `{"<unparseable>"}`.
    """
    try:
        tree = ast.parse(source_text)
    except SyntaxError:
        return {"<unparseable>"}
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                targets.add("<relative>")
            if node.module:
                targets.add(node.module)
                for alias in node.names:
                    if alias.name != "*":
                        targets.add(f"{node.module}.{alias.name}")
        elif isinstance(node, ast.Call):
            callee = node.func
            name = None
            if isinstance(callee, ast.Attribute):
                name = callee.attr
            elif isinstance(callee, ast.Name):
                name = callee.id
            if name in ("import_module", "__import__"):
                targets.add("importlib")
                if (
                    node.args
                    and isinstance(node.args[0], ast.Constant)
                    and isinstance(node.args[0].value, str)
                ):
                    targets.add(node.args[0].value)
    return targets


def _offending_targets(source_text: str) -> frozenset[str]:
    """`found = (targets | heads) & _NETWORK_CAPABLE_MODULES`, plus the two always-offending
    markers -- mirrors `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_
    are_confined`'s own offender computation.
    """
    targets = _import_targets(source_text)
    heads = {target.split(".")[0] for target in targets if target not in _MARKER_TARGETS}
    network = (targets | heads) & _NETWORK_CAPABLE_MODULES
    markers = targets & _MARKER_TARGETS
    return frozenset(network | markers)


def _is_demo1b_source_entry(entry: str) -> bool:
    return entry.startswith("src/hayes_verify/demo1b_")


def _derive_demo1b_surface(*, repo_root: Path = REPO_ROOT) -> set[str]:
    """Repo-relative POSIX paths of every `src/hayes_verify/demo1b_*.py`,
    `tests/test_demo1b_*.py` and `tests/demo1b_*.py`, from `Path.glob`.
    """
    discovered: set[str] = set()
    src_dir = repo_root / "src" / "hayes_verify"
    tests_dir = repo_root / "tests"
    if src_dir.is_dir():
        for path in src_dir.glob("demo1b_*.py"):
            if path.is_file():
                discovered.add(path.resolve().relative_to(repo_root).as_posix())
    if tests_dir.is_dir():
        for path in tests_dir.glob("test_demo1b_*.py"):
            if path.is_file():
                discovered.add(path.resolve().relative_to(repo_root).as_posix())
        for path in tests_dir.glob("demo1b_*.py"):
            if path.is_file():
                discovered.add(path.resolve().relative_to(repo_root).as_posix())
    return discovered


def _derive_demo1b_surface_by_listing(*, repo_root: Path = REPO_ROOT) -> set[str]:
    """The same set as `_derive_demo1b_surface`, rebuilt independently from `os`-free
    `Path.iterdir()` over the two directories with a `name.startswith(...)` filter on the bare
    file name (P30-H14 (c): compare a declared/derived set with an independently re-derived one).
    """
    discovered: set[str] = set()
    src_dir = repo_root / "src" / "hayes_verify"
    tests_dir = repo_root / "tests"
    if src_dir.is_dir():
        for entry in src_dir.iterdir():
            if entry.is_file() and entry.name.startswith("demo1b_") and entry.name.endswith(".py"):
                discovered.add(entry.resolve().relative_to(repo_root).as_posix())
    if tests_dir.is_dir():
        for entry in tests_dir.iterdir():
            if not entry.is_file() or not entry.name.endswith(".py"):
                continue
            if entry.name.startswith("test_demo1b_") or entry.name.startswith("demo1b_"):
                discovered.add(entry.resolve().relative_to(repo_root).as_posix())
    return discovered


def _module_import_problems(source: str, row: dict[str, object]) -> list[str]:
    """Pure, fail closed (P30-H14 (a), (b), (f); the generalised Phase 29 CR-02 fix).

    `row` is `{"plain": frozenset[str], "from": frozenset[str], "hayes": dict[str,
    frozenset[str]]}`. Reports `["unparseable"]` on a `SyntaxError`, `["empty source"]` for
    whitespace-only source, a problem for every plain import not in `row["plain"]` (exact dotted
    name), every `from` module not in `row["from"]`, every relative import, every `asname` on a
    `hayes_verify` import, every `from hayes_verify import <sub>` whose `<sub>` is not a key of
    `row["hayes"]`, every attribute read on a bound `hayes_verify` submodule outside its allowed
    set, every bare reference to such a bound name that is not the value of an attribute, every
    capability-widening call (`getattr`/`__import__`/`import_module`) whose first argument is
    such a bound name or any `hayes_verify` module, and every declared `hayes` attribute the
    source never reads (a stale row).
    """
    if not source.strip():
        return ["empty source"]
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["unparseable"]

    allowed_plain = row["plain"]
    allowed_from = row["from"]
    allowed_hayes: dict[str, frozenset[str]] = row["hayes"]  # type: ignore[assignment]

    problems: list[str] = []
    hayes_bindings: dict[str, str] = {}
    hayes_root_bindings: set[str] = set()
    read_attrs: dict[str, set[str]] = {}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_plain:
                    problems.append(f"disallowed import: {alias.name!r}")
                if alias.name.split(".")[0] == "hayes_verify":
                    hayes_root_bindings.add(alias.asname or "hayes_verify")
        elif isinstance(node, ast.ImportFrom):
            module_name = node.module or ""
            if node.level:
                problems.append("disallowed relative import")
            if module_name not in allowed_from:
                problems.append(f"disallowed import from: {module_name!r}")
            for alias in node.names:
                if module_name == "hayes_verify":
                    sub = alias.name
                    bound = alias.asname or sub
                    if alias.asname:
                        problems.append(
                            f"disallowed alias on a hayes_verify import: {alias.asname!r}"
                        )
                    if sub not in allowed_hayes:
                        problems.append(f"disallowed hayes_verify submodule: {sub!r}")
                    else:
                        hayes_bindings[bound] = sub

    parents: dict[int, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[id(child)] = parent

    def _resolve(value: ast.AST) -> str | None:
        if isinstance(value, ast.Name):
            return value.id
        if isinstance(value, ast.Attribute):
            base = _resolve(value.value)
            return None if base is None else f"{base}.{value.attr}"
        return None

    def _submodule_of(resolved: str) -> str | None:
        if resolved in hayes_bindings:
            return hayes_bindings[resolved]
        parts = resolved.split(".")
        if len(parts) == 2 and parts[0] in hayes_root_bindings:
            return parts[1]
        return None

    def _is_hayes_related(resolved: str | None) -> bool:
        if not resolved:
            return False
        head = resolved.split(".")[0]
        return (
            resolved == "hayes_verify" or head in hayes_bindings or head in hayes_root_bindings
        )

    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute):
            resolved_base = _resolve(node.value)
            submodule = _submodule_of(resolved_base) if resolved_base else None
            if submodule is not None:
                if node.attr not in allowed_hayes.get(submodule, frozenset()):
                    problems.append(
                        f"disallowed hayes_verify.{submodule} attribute: {node.attr!r}"
                    )
                else:
                    read_attrs.setdefault(submodule, set()).add(node.attr)
        elif isinstance(node, ast.Name) and (
            node.id in hayes_bindings or node.id in hayes_root_bindings
        ):
            parent = parents.get(id(node))
            if not (isinstance(parent, ast.Attribute) and parent.value is node):
                problems.append(f"bare reference to a hayes_verify-bound name: {node.id!r}")
        elif isinstance(node, ast.Call):
            callee = node.func
            name = None
            if isinstance(callee, ast.Attribute):
                name = callee.attr
            elif isinstance(callee, ast.Name):
                name = callee.id
            if name in ("getattr", "__import__", "import_module") and node.args:
                resolved_arg = _resolve(node.args[0])
                if _is_hayes_related(resolved_arg):
                    problems.append(
                        f"disallowed capability-widening call {name}({resolved_arg!r}, ...)"
                    )

    for submodule, declared in allowed_hayes.items():
        for attr in sorted(declared - read_attrs.get(submodule, set())):
            problems.append(f"stale hayes_verify.{submodule} attribute never read: {attr!r}")

    return problems


_BANNED_ENVIRONMENT_OR_LOG_NAMES: Final[frozenset[str]] = frozenset(
    {"environ", "getenv", "putenv"}
)


def _environment_or_log_problems(source: str) -> list[str]:
    """Fail closed: `["unparseable"]` on a `SyntaxError`. Otherwise a problem for every `os` or
    `logging` import (any form), every `environ`/`getenv`/`putenv` name or attribute, and every
    call to `print` (TRANSPORT-04's environment half).
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["unparseable"]
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in ("os", "logging"):
                    problems.append(f"disallowed import: {alias.name!r}")
        elif isinstance(node, ast.ImportFrom):
            module_name = node.module or ""
            if module_name.split(".")[0] in ("os", "logging"):
                problems.append(f"disallowed import from: {module_name!r}")
            for alias in node.names:
                if alias.name in _BANNED_ENVIRONMENT_OR_LOG_NAMES:
                    problems.append(f"disallowed import of {alias.name!r}")
        elif isinstance(node, ast.Name) and node.id in _BANNED_ENVIRONMENT_OR_LOG_NAMES:
            problems.append(f"disallowed name: {node.id!r}")
        elif isinstance(node, ast.Attribute) and node.attr in _BANNED_ENVIRONMENT_OR_LOG_NAMES:
            problems.append(f"disallowed attribute: {node.attr!r}")
        elif isinstance(node, ast.Call):
            callee = node.func
            if isinstance(callee, ast.Name) and callee.id == "print":
                problems.append("disallowed call: 'print'")
    return problems


def _environment_offenders(surface_sources: dict[str, str]) -> dict[str, tuple[str, ...]]:
    """Pure: `{entry: tuple(sorted(problems))}` for every entry of `surface_sources` (repo-relative
    path -> source) whose `_environment_or_log_problems` is non-empty -- the value compared, by
    exact equality, against `_SANCTIONED_DEMO1B_ENVIRONMENT_READERS`.
    """
    offenders: dict[str, tuple[str, ...]] = {}
    for entry in sorted(surface_sources):
        problems = _environment_or_log_problems(surface_sources[entry])
        if problems:
            offenders[entry] = tuple(sorted(problems))
    return offenders


def _real_demo1b_source_surface_sources() -> dict[str, str]:
    """Every real demo1b source module's text, keyed by its repo-relative POSIX path."""
    surface = {e for e in _derive_demo1b_surface() if _is_demo1b_source_entry(e)}
    return {entry: (REPO_ROOT / entry).read_text(encoding="utf-8") for entry in sorted(surface)}


def _docstring_names_the_netblock_flag(source: str) -> bool:
    """True when `source`'s module docstring has a line whose stripped text starts with the
    pinned netblock reproduction prefix. Fails closed: unparseable source or no docstring at
    all is `False`, never a vacuous pass.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return False
    doc = ast.get_docstring(tree)
    if doc is None:
        return False
    return any(line.strip().startswith(_NETBLOCK_REPRODUCTION_PREFIX) for line in doc.splitlines())


def _sibling_test_helper_imports(source: str, *, repo_root: Path = REPO_ROOT) -> frozenset[str]:
    """The set of `source`'s bare-name imports (plain `import <name>` or `from <name> import
    ...`, no dots) that resolve to an existing `tests/<name>.py` file.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return frozenset({"<unparseable>"})
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if "." not in alias.name and (repo_root / "tests" / f"{alias.name}.py").is_file():
                    names.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                continue
            module_name = node.module or ""
            if (
                module_name
                and "." not in module_name
                and (repo_root / "tests" / f"{module_name}.py").is_file()
            ):
                names.add(module_name)
    return frozenset(names)


# -------------------------------------------------------------------------------------------
# 1. D30-07's demo1b network-import confinement gate
# -------------------------------------------------------------------------------------------


def test_demo1b_network_capable_imports_are_confined() -> None:
    discovered = _derive_demo1b_surface()
    assert discovered, "demo1b surface derivation found nothing -- vacuous derivation"

    offenders: dict[str, frozenset[str]] = {}
    for entry in discovered:
        found = _offending_targets((REPO_ROOT / entry).read_text(encoding="utf-8"))
        if found:
            offenders[entry] = found

    unsanctioned_offenders = {
        k: v for k, v in offenders.items() if _SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS.get(k) != v
    }
    stale_sanctioned_entries = {
        k: v
        for k, v in _SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS.items()
        if offenders.get(k) != v
    }
    assert offenders == _SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS, (
        "demo1b network-capable-import offender mapping disagrees with the sanctioned "
        f"exceptions -- unsanctioned offenders: {unsanctioned_offenders}; "
        f"sanctioned entries no longer offending: {stale_sanctioned_entries}"
    )
    for entry in _SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS:
        assert (REPO_ROOT / entry).is_file(), f"sanctioned entry no longer exists: {entry}"


def test_the_network_import_gate_fires_on_planted_sources() -> None:
    cases: tuple[tuple[str, frozenset[str]], ...] = (
        ("import subprocess\n", frozenset({"subprocess"})),
        ("import socket as s\n", frozenset({"socket"})),
        ("from urllib import request\n", frozenset({"urllib"})),
        ("import http.client\n", frozenset({"http"})),
        ("import asyncio\n", frozenset({"asyncio"})),
        ('importlib.import_module("socket")\n', frozenset({"importlib", "socket"})),
        ('__import__("urllib")\n', frozenset({"importlib", "urllib"})),
        ("import importlib.util\n", frozenset({"importlib"})),
        ("from . import x\n", frozenset({"<relative>"})),
        ("def (\n", frozenset({"<unparseable>"})),
    )
    for source, expected in cases:
        assert _offending_targets(source) == expected, source
    assert _offending_targets("import json\n") == frozenset()


# -------------------------------------------------------------------------------------------
# 2. The surface derivation is independent and non-vacuous
# -------------------------------------------------------------------------------------------


def test_the_demo1b_surface_derivation_is_independent_and_non_vacuous(tmp_path: Path) -> None:
    glob_derived = _derive_demo1b_surface()
    listing_derived = _derive_demo1b_surface_by_listing()
    assert glob_derived == listing_derived
    assert glob_derived, "vacuous derivation"
    for expected in (
        "src/hayes_verify/demo1b_contracts.py",
        "src/hayes_verify/demo1b_github_transport.py",
        "tests/test_demo1b_github_transport.py",
        "tests/demo1b_recorded_github.py",
        "tests/test_demo1b_phase30_governance.py",
    ):
        assert expected in glob_derived, expected

    (tmp_path / "src" / "hayes_verify").mkdir(parents=True)
    (tmp_path / "tests").mkdir()
    planted = tmp_path / "src" / "hayes_verify" / "demo1b_x.py"
    planted.write_text("", encoding="utf-8")
    by_glob = _derive_demo1b_surface(repo_root=tmp_path)
    by_listing = _derive_demo1b_surface_by_listing(repo_root=tmp_path)
    assert "src/hayes_verify/demo1b_x.py" in by_glob
    assert "src/hayes_verify/demo1b_x.py" in by_listing


# -------------------------------------------------------------------------------------------
# 3. Every landed Phase 30 module imports only its pinned allowlist (Phase 29 CR-02 class)
# -------------------------------------------------------------------------------------------


def test_every_phase_30_module_imports_only_its_pinned_allowlist() -> None:
    on_disk = {
        path.name
        for path in (REPO_ROOT / "src" / "hayes_verify").glob("demo1b_*.py")
        if path.name != "demo1b_contracts.py"
    }
    assert set(_PHASE_30_MODULE_IMPORTS) == set(PHASE_30_MODULES_LANDED) == on_disk
    for name, row in _PHASE_30_MODULE_IMPORTS.items():
        source = (REPO_ROOT / "src" / "hayes_verify" / name).read_text(encoding="utf-8")
        assert _module_import_problems(source, row) == [], name


def test_the_import_allowlist_check_fires_on_planted_reaches() -> None:
    row: dict[str, object] = {
        "plain": frozenset(),
        "from": frozenset({"hayes_verify"}),
        "hayes": {"demo1b_github_transport": frozenset({"read_commit"})},
    }
    planted_sources = (
        "import hayes_verify.demo1a_git_reader\n",
        "from hayes_verify import demo1b_github_transport as t\n",
        (
            "from hayes_verify import demo1b_github_transport\n"
            "demo1b_github_transport._urllib_open(1)\n"
        ),
        (
            "from hayes_verify import demo1b_github_transport\n"
            'getattr(demo1b_github_transport, "read_commit")\n'
        ),
        ("from hayes_verify import demo1b_github_transport\nx = demo1b_github_transport\n"),
        ("import hayes_verify\nhayes_verify.demo1b_github_transport.read_commit\n"),
        "from hayes_verify import demo1a_contracts\n",
        "def (\n",
        "",
        # Stale row: the submodule is imported but its declared attribute is never read.
        "from hayes_verify import demo1b_github_transport\n",
    )
    for source in planted_sources:
        assert _module_import_problems(source, row) != [], source

    clean = (
        "from hayes_verify import demo1b_github_transport\ndemo1b_github_transport.read_commit\n"
    )
    assert _module_import_problems(clean, row) == []


# -------------------------------------------------------------------------------------------
# 4. No demo1b source module reads the environment, logs or prints (TRANSPORT-04)
# -------------------------------------------------------------------------------------------


def test_no_demo1b_module_reads_the_environment_logs_or_prints() -> None:
    surface = {e for e in _derive_demo1b_surface() if _is_demo1b_source_entry(e)}
    assert surface, "vacuous derivation"
    offenders = _environment_offenders(
        {entry: (REPO_ROOT / entry).read_text(encoding="utf-8") for entry in sorted(surface)}
    )
    assert offenders == _SANCTIONED_DEMO1B_ENVIRONMENT_READERS, offenders
    for entry in _SANCTIONED_DEMO1B_ENVIRONMENT_READERS:
        assert (REPO_ROOT / entry).is_file(), f"sanctioned entry no longer exists: {entry}"

    assert _environment_or_log_problems("import os\n") != []
    assert _environment_or_log_problems("import logging\n") != []
    assert _environment_or_log_problems("import os\nos.environ.get('X')\n") != []
    assert _environment_or_log_problems("print('hi')\n") != []


def test_the_environment_carve_out_admits_only_its_exact_problems() -> None:
    real = _real_demo1b_source_surface_sources()
    assert _environment_offenders(real) == _SANCTIONED_DEMO1B_ENVIRONMENT_READERS

    sanctioned = "src/hayes_verify/demo1b_run.py"
    assert sanctioned in real
    with_logging = {**real, sanctioned: real[sanctioned] + "import logging\n"}
    assert _environment_offenders(with_logging) != _SANCTIONED_DEMO1B_ENVIRONMENT_READERS
    with_print = {**real, sanctioned: real[sanctioned] + 'print("x")\n'}
    assert _environment_offenders(with_print) != _SANCTIONED_DEMO1B_ENVIRONMENT_READERS
    other_reader = {**real, "src/hayes_verify/demo1b_planted_reader.py": "import os\n"}
    assert _environment_offenders(other_reader) != _SANCTIONED_DEMO1B_ENVIRONMENT_READERS


# -------------------------------------------------------------------------------------------
# 5. Every demo1b test file names the netblock flag (Pitfall 5)
# -------------------------------------------------------------------------------------------


def test_every_demo1b_test_file_names_the_netblock_flag() -> None:
    surface = {
        e for e in _derive_demo1b_surface() if Path(e).name.startswith("test_demo1b_")
    }
    assert surface, "vacuous derivation"
    offenders: dict[str, str] = {}
    for entry in sorted(surface):
        source = (REPO_ROOT / entry).read_text(encoding="utf-8")
        if not _docstring_names_the_netblock_flag(source):
            offenders[entry] = "missing the netblock reproduction line"
    assert offenders == {}, offenders

    assert not _docstring_names_the_netblock_flag('"""No netblock line here."""\n')
    assert not _docstring_names_the_netblock_flag("# no docstring at all\n")


# -------------------------------------------------------------------------------------------
# 6. Test-helper imports are pinned (a transitive reach through a test helper is visible)
# -------------------------------------------------------------------------------------------


def test_the_test_helper_imports_are_pinned() -> None:
    surface = {e for e in _derive_demo1b_surface() if not _is_demo1b_source_entry(e)}
    assert surface == set(_SANCTIONED_TEST_HELPER_IMPORTS)
    for entry, expected in _SANCTIONED_TEST_HELPER_IMPORTS.items():
        source = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert _sibling_test_helper_imports(source) == expected, entry
