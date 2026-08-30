"""D5-08's non-vacuity control, no-rebinding gate, suite-wide import-confinement gate, and the
two-limits record.

**The pair this module and `tests/aa4_suite_netblock.py` write down together, as an asserted fact
rather than prose a reader has to trust:** the socket block covers the in-process channel and not
the subprocess channel; the import-confinement gate below bounds *who may import* a
network-capable module and says nothing about what any test *attempts at run time*. Neither
mechanism alone supports the sentence "the suite cannot reach the network," and the phase record
must not contain that sentence.

This file supplies the cheap, always-running proof D5-10 requires: `tests/aa4_suite_netblock.py`
is only ever loaded via `-p tests.aa4_suite_netblock`, so its own hook never fires under a plain
`./.venv/Scripts/python.exe -m pytest -q` -- that opt-in limit is what keeps the block from
silently becoming unconditional. The four channel tests below install the block directly, call it,
and restore it -- proving the block actually raises on every invocation, not merely on the
expensive whole-suite `-p` run recorded as a named command. The subprocess channel -- for example
`aa4_git_object_provider.py` shelling out to `git` -- crosses the in-process socket block
untouched; only `test_suite_wide_network_capable_imports_are_confined` below bounds it.
"""

from __future__ import annotations

import ast
import socket

import aa4_suite_netblock
import pytest
from aa4_suite_netblock import (
    NetworkAccessBlockedError,
    install_network_block,
    restore_network_block,
)
from test_aa4_launcher_purity import REPO_ROOT

_NETBLOCK_SOURCE_PATH = REPO_ROOT / "tests" / "aa4_suite_netblock.py"


# ---- D5-10: the mandatory always-running non-vacuity control ----------------------------------


@pytest.mark.parametrize(
    "channel",
    ["connect", "connect_ex", "create_connection", "getaddrinfo"],
)
def test_network_block_raises_on_each_patched_channel(channel: str) -> None:
    """Each of the four patch targets is named individually so a silently-dropped patch target
    fails visibly, rather than being masked by the other three still raising.
    """
    originals = install_network_block()
    try:
        with pytest.raises(NetworkAccessBlockedError):
            if channel == "connect":
                socket.socket().connect(("127.0.0.1", 1))
            elif channel == "connect_ex":
                socket.socket().connect_ex(("127.0.0.1", 1))
            elif channel == "create_connection":
                socket.create_connection(("127.0.0.1", 1))
            else:
                socket.getaddrinfo("127.0.0.1", 1)
    finally:
        restore_network_block(originals)


def test_restore_network_block_puts_the_originals_back() -> None:
    """WR-03: the control must never leave the suite in a patched state -- checked against every
    entry in `_PATCH_TARGETS`, resolved dynamically, not against `socket.getaddrinfo` alone. A
    dropped restore of any one target must fail this test, since its name claims all of them.
    """
    targets = aa4_suite_netblock._PATCH_TARGETS
    resolve = aa4_suite_netblock._resolve_owner_and_attr

    before: dict[str, object] = {}
    had_dict_entry: dict[str, bool] = {}
    for target in targets:
        owner, attr = resolve(target)
        before[target] = getattr(owner, attr)
        if owner is socket.socket:
            had_dict_entry[target] = attr in socket.socket.__dict__

    originals = install_network_block()
    for target in targets:
        owner, attr = resolve(target)
        assert getattr(owner, attr) is not before[target], f"{target} was not patched by install"

    restore_network_block(originals)
    for target in targets:
        owner, attr = resolve(target)
        assert getattr(owner, attr) is before[target], f"{target} was not restored"
        if owner is socket.socket:
            assert (attr in socket.socket.__dict__) == had_dict_entry[target], (
                f"{target}'s socket.socket.__dict__ membership was not restored"
            )


def test_nested_install_is_refused() -> None:
    """WR-03's primary fix: a second `install_network_block()` call while already installed must
    be refused, not silently record the stub functions as "originals" and leave the process
    permanently blocked when a later restore reports success. The restore below runs in a
    `finally` so a failure in this test cannot leave the suite patched.
    """
    originals = install_network_block()
    try:
        with pytest.raises(RuntimeError, match="already installed"):
            install_network_block()
    finally:
        restore_network_block(originals)
    assert socket.getaddrinfo is not aa4_suite_netblock._blocked_getaddrinfo


# ---- D5-09: the socket class itself is never rebound -------------------------------------------


def _assigns_to_socket_attribute(source_text: str) -> list[ast.Assign]:
    """Return every `ast.Assign` node in `source_text` whose target is an `ast.Attribute` node
    named `socket` -- the shape of `socket.socket = ...`, regardless of which object the
    attribute is accessed on.
    """
    tree = ast.parse(source_text)
    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
        for target in node.targets
        if isinstance(target, ast.Attribute) and target.attr == "socket"
    ]


def test_netblock_never_rebinds_the_socket_class() -> None:
    """`ssl.SSLSocket` subclasses `socket.socket`; rebinding the class itself would be a far
    wider, uncontrolled effect than patching the four named methods and functions. This is D5-09's
    locked decision, checked structurally rather than trusted.
    """
    source = _NETBLOCK_SOURCE_PATH.read_text(encoding="utf-8")
    assert _assigns_to_socket_attribute(source) == []


def test_netblock_never_rebinds_the_socket_class_non_vacuity() -> None:
    """Mandatory non-vacuity control: a synthetic source string that does rebind `socket.socket`
    must be reported as an offender by the same predicate, proving the check above can actually
    fail.
    """
    offending_source = "import socket\nsocket.socket = object()\n"
    assert len(_assigns_to_socket_attribute(offending_source)) == 1


# ---- D5-08 mechanism 1: the suite-wide network-capable-import confinement gate -----------------

_NETWORK_CAPABLE_MODULES: frozenset[str] = frozenset(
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
    }
)

_AA4_SUITE_SEARCH_DIRS: tuple[str, ...] = ("src/hayes_verify", "tests")
_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})

# The nine sanctioned exceptions to the derived AA4 suite surface below -- each an exception to a
# derived surface, never an enumeration of the surface itself (T-2-43's shape): a tenth, unlisted
# importer fails this gate.
#
# This mapping was widened from three entries to eight after actually running the derivation
# below against the live tree (05-01's own execution, not the planning session): the tree-walk
# plus fixture-directory-membership rule this task specifies also reaches
# `tests/fixtures/aa4_purity/`, whose four `violator_*.py` files are Phase 1's own deliberate
# purity-violator fixtures -- inert text `test_aa4_launcher_purity.py`'s AST-based detector parses
# as a non-vacuity control, never imported as a module by anything that runs -- and
# `tests/test_aa4_git_object_provider.py`, whose own docstring already records the exception:
# "no purity constraint applies to it or to this test file" (D2-07), needed so it can monkeypatch
# `subprocess.run`. Narrowing the derivation instead, to force the count back to three, would mean
# excluding real files from the scan solely to make a number match -- the grep-gate shape
# `CLAUDE.md` exists to forbid. Widening the sanctioned list to what the derivation actually and
# correctly finds keeps the gate genuinely non-vacuous: a tenth importer still fails it.
#
# Widened again, eight to nine, by plan 05-05's Task 1: `tests/test_aa4_suite_credential_sweep.py`
# imports `subprocess` to run two read-only `git ls-files` invocations deriving D5-11's
# repository-wide scanned surface -- the same shape of grant `aa4_git_object_provider.py` and
# `test_aa4_git_object_provider.py` already have, for the same reason (shelling out to `git`).
_SANCTIONED_NETWORK_CAPABLE_IMPORTS: dict[str, frozenset[str]] = {
    "src/hayes_verify/aa4_git_object_provider.py": frozenset({"subprocess"}),
    "tests/aa4_suite_netblock.py": frozenset({"socket"}),
    "tests/test_aa4_suite_offline.py": frozenset({"socket"}),
    "tests/test_aa4_git_object_provider.py": frozenset({"subprocess"}),
    "tests/test_aa4_suite_credential_sweep.py": frozenset({"subprocess"}),
    "tests/fixtures/aa4_purity/violator_toplevel_network.py": frozenset({"socket"}),
    "tests/fixtures/aa4_purity/violator_function_local_subprocess.py": frozenset({"subprocess"}),
    "tests/fixtures/aa4_purity/violator_aliased_from_import.py": frozenset({"http"}),
    "tests/fixtures/aa4_purity/violator_uninstalled_package.py": frozenset({"requests"}),
}


def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string.

    For `import a.b` this returns `{"a.b"}`. For `from a.b import c` this returns
    `{"a.b", "a.b.c"}` -- `c` may be a submodule. Mirrors the identical helper in
    `tests/test_aa4_run_orchestration_purity.py` and its Phase 2/3 analogues, operating on raw
    source text for one file at a time.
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


def _is_aa4_suite_member(entry: str, name: str) -> bool:
    """True if `entry` (repo-relative POSIX path) belongs to the AA4 suite surface: its filename
    starts with `aa4_` or `test_aa4_`, or it sits under a `tests/fixtures/aa4_*/` directory.
    """
    if name.startswith(("aa4_", "test_aa4_")):
        return True
    parts = entry.split("/")
    if "fixtures" in parts:
        fixtures_index = parts.index("fixtures")
        if fixtures_index + 1 < len(parts) and parts[fixtures_index + 1].startswith("aa4_"):
            return True
    return False


def _derive_aa4_suite_surface() -> set[str]:
    """Walk `src/hayes_verify` and `tests` recursively and return every `.py` file belonging to
    the AA4 suite surface, derived from the tree rather than trusted from a hand-written
    enumeration (T-2-43's mitigation shape).
    """
    discovered: set[str] = set()
    for directory in _AA4_SUITE_SEARCH_DIRS:
        search_root = REPO_ROOT / directory
        if not search_root.is_dir():
            continue
        for path in sorted(search_root.rglob("*.py")):
            if not path.is_file():
                continue
            if any(part in _IGNORED_DIRS for part in path.parts):
                continue
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            if _is_aa4_suite_member(entry, path.name):
                discovered.add(entry)
    return discovered


def test_suite_wide_network_capable_imports_are_confined() -> None:
    """Gate F-2, widened from a single phase's surface (`PHASE_FOUR_FILES_OWNED`) to the whole
    derived AA4 suite surface (D5-08's mechanism 1). This is the mechanism that bounds the
    subprocess channel the in-process socket block cannot touch.
    """
    discovered = _derive_aa4_suite_surface()
    assert discovered, "AA4 suite surface derivation found nothing -- vacuous derivation"

    offenders: dict[str, frozenset[str]] = {}
    for entry in discovered:
        targets = _import_targets((REPO_ROOT / entry).read_text(encoding="utf-8"))
        heads = {target.split(".")[0] for target in targets}
        found = (targets | heads) & _NETWORK_CAPABLE_MODULES
        if found:
            offenders[entry] = frozenset(found)

    assert offenders == _SANCTIONED_NETWORK_CAPABLE_IMPORTS, (
        "network-capable-import offender mapping disagrees with the sanctioned exceptions -- "
        f"unsanctioned offenders: "
        f"{ {k: v for k, v in offenders.items() if _SANCTIONED_NETWORK_CAPABLE_IMPORTS.get(k) != v} }; "
        f"sanctioned entries no longer offending: "
        f"{ {k: v for k, v in _SANCTIONED_NETWORK_CAPABLE_IMPORTS.items() if offenders.get(k) != v} }"
    )

    for entry in _SANCTIONED_NETWORK_CAPABLE_IMPORTS:
        assert (REPO_ROOT / entry).is_file(), f"sanctioned entry no longer exists: {entry}"

    # Non-vacuity, mandatory: one synthetic control per forbidden family, carried over unchanged
    # in shape from the Phase 4 analog (`test_phase_four_network_capable_imports_are_confined`).
    assert "subprocess" in _import_targets("import subprocess\n")
    assert "socket" in _import_targets("import socket\n")
    assert "urllib.request" in _import_targets("from urllib import request\n")
    assert "asyncio" in _import_targets("import asyncio\n")


# ---- D5-08's write-the-narrower-true-claim requirement, enforced rather than merely written ----


def test_offline_claim_records_both_channels_and_their_limits() -> None:
    """Assert against `__doc__` attributes -- never file text -- so a comment cannot satisfy the
    check. This is the enforcing mechanism behind D5-08's "write the narrower true claim"
    requirement: removing either sentence from either module's docstring makes this test fail.
    """
    netblock_doc = aa4_suite_netblock.__doc__ or ""
    this_doc = __doc__ or ""

    for doc, label in ((netblock_doc, "aa4_suite_netblock"), (this_doc, "test_aa4_suite_offline")):
        assert "subprocess" in doc, f"{label}.__doc__ does not name the subprocess hole"
        assert "in-process" in doc, f"{label}.__doc__ does not name the in-process channel"
        assert "opt-in" in doc, f"{label}.__doc__ does not name the opt-in limit"
