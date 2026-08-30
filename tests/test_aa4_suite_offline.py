"""D5-08's non-vacuity control, no-rebinding gate, suite-wide import-confinement gate, and the
two-limits record.

**The pair this module and `tests/aa4_suite_netblock.py` write down together, as an asserted fact
rather than prose a reader has to trust (WR-G13: narrowed to what the block actually does, not
what would be flattering to claim):**
the socket block covers the seven named in-process entry points and not the subprocess channel, and not every in-process channel; the
import-confinement gate below bounds *who may import* a network-capable module and says nothing
about what any test *attempts at run time*. Neither mechanism alone supports the sentence "the
suite cannot reach the network," and the phase record must not contain that sentence.

This file supplies the cheap, always-running proof D5-10 requires: `tests/aa4_suite_netblock.py`
is only ever loaded via `-p tests.aa4_suite_netblock`, so its own hook never fires under a plain
`./.venv/Scripts/python.exe -m pytest -q` --
that opt-in limit is what keeps the block from silently becoming unconditional.
The channel tests below install the block directly, call it, and
restore it -- proving the block actually raises on every invocation, not merely on the expensive
whole-suite `-p` run recorded as a named command. The subprocess channel -- for example
`aa4_git_object_provider.py` shelling out to `git` -- crosses the in-process socket block
untouched; only `test_suite_wide_network_capable_imports_are_confined` below bounds it.
"""

from __future__ import annotations

import ast
import importlib.util
import socket
import sys
import uuid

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


def _invoke_channel(channel: str) -> None:
    """Exercise the named `_PATCH_TARGETS` channel. Every branch name here matches a suffix of an
    entry in `aa4_suite_netblock._PATCH_TARGETS`, so the parametrize list below and the patch
    targets tuple can be cross-checked mechanically -- a target added to one without the other is
    visible rather than silently unproved."""
    if channel == "connect":
        socket.socket().connect(("127.0.0.1", 1))
    elif channel == "connect_ex":
        socket.socket().connect_ex(("127.0.0.1", 1))
    elif channel == "sendto":
        socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(b"x", ("127.0.0.1", 1))
    elif channel == "bind":
        socket.socket().bind(("127.0.0.1", 0))
    elif channel == "create_connection":
        socket.create_connection(("127.0.0.1", 1))
    elif channel == "getaddrinfo":
        socket.getaddrinfo("127.0.0.1", 1)
    elif channel == "socketpair":
        socket.socketpair()
    else:
        raise AssertionError(f"_invoke_channel: unrecognised channel {channel!r}")


@pytest.mark.parametrize(
    "channel",
    [
        "connect",
        "connect_ex",
        "sendto",
        "bind",
        "create_connection",
        "getaddrinfo",
        "socketpair",
    ],
)
def test_network_block_raises_on_each_patched_channel(channel: str) -> None:
    """Each patch target is named individually so a silently-dropped patch target fails visibly,
    rather than being masked by the others still raising.

    CR-G03 note: under `-p tests.aa4_suite_netblock` the plugin identity has already installed the
    block, for the whole session, before this test runs -- and the installed-state flag is now
    shared across module identities (`aa4_suite_netblock._is_installed`), so calling
    `install_network_block()` again here would itself be refused. In that mode this test verifies
    the channel raises against the already-active block instead of installing its own copy; under
    a plain run (nothing pre-installed) it installs and restores its own copy exactly as before.

    The block's active stubs are then owned by whichever module identity actually installed it --
    under `-p` that is `tests.aa4_suite_netblock`, a different module *object* than the
    `aa4_suite_netblock` this file imports, so its raised exception is a different class object
    even though it is defined identically. `NetworkAccessBlockedError` subclasses `OSError`
    precisely so a caller need not know which identity is active (see its own docstring); this
    test catches `OSError` when it does not own the install, and the precise
    `NetworkAccessBlockedError` when it does.
    """
    already_installed = aa4_suite_netblock._is_installed()
    originals = None if already_installed else install_network_block()
    expected_exception: type[BaseException] = OSError if already_installed else NetworkAccessBlockedError
    try:
        with pytest.raises(expected_exception):
            _invoke_channel(channel)
    finally:
        if not already_installed:
            assert originals is not None
            restore_network_block(originals)


def test_restore_network_block_puts_the_originals_back() -> None:
    """WR-03: the control must never leave the suite in a patched state -- checked against every
    entry in `_PATCH_TARGETS`, resolved dynamically, not against `socket.getaddrinfo` alone. A
    dropped restore of any one target must fail this test, since its name claims all of them.

    CR-G03 note: under `-p tests.aa4_suite_netblock` the plugin identity has already installed the
    block by the time this test runs, and the installed-state flag is now shared across module
    identities, so this test's own `install_network_block()` call would itself be the nested call
    CR-G03 exists to refuse -- there is no fresh install/restore cycle to observe in that mode.
    This test's `__dict__`-membership arm is therefore vacuous under `-p`: it is non-vacuous only
    under a plain `pytest` run, where the plugin never loads.
    `test_the_absent_sentinel_branch_is_exercised_on_a_synthetic_owner` is what makes the
    inherited-attribute (`_ABSENT`) branch provable independent of run mode.
    """
    targets = aa4_suite_netblock._PATCH_TARGETS
    resolve = aa4_suite_netblock._resolve_owner_and_attr

    if aa4_suite_netblock._is_installed():
        with pytest.raises(RuntimeError, match="already installed"):
            install_network_block()
        return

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

    CR-G03 note: under `-p tests.aa4_suite_netblock` the plugin identity has already installed the
    block (the flag is now shared across module identities), so this test's own
    `install_network_block()` call is itself the nested call under test in that mode -- it asserts
    the refusal directly against the already-active state instead of installing a copy of its own
    first. `test_nested_install_is_refused_across_both_module_identities` is the dedicated control
    for the two-module-object shape this test's name might suggest but does not itself cover (it
    calls install twice through the same module object).
    """
    already_installed = aa4_suite_netblock._is_installed()
    originals = None if already_installed else install_network_block()
    try:
        with pytest.raises(RuntimeError, match="already installed"):
            install_network_block()
    finally:
        if not already_installed:
            assert originals is not None
            restore_network_block(originals)
    if not already_installed:
        assert socket.getaddrinfo is not aa4_suite_netblock._blocked_getaddrinfo


def test_nested_install_is_refused_across_both_module_identities() -> None:
    """CR-G03: reproduce the two-module-object configuration `-p tests.aa4_suite_netblock` creates
    directly, rather than the same-module-object shape `test_nested_install_is_refused` covers.
    Loads a second module object from the netblock's own source file under a synthetic name, so
    this control is deterministic in every run mode and does not depend on `tests` being
    importable as a package -- no `tests/__init__.py` exists, and D5-16 forbids adding one.

    This is CR-G03's own reverse-control: under the pre-fix module-scoped `_INSTALLED` global, the
    second identity's install is not refused, because each module object owns its own copy of the
    flag -- it would record the first identity's already-installed stubs as "originals". Against
    the process-anchored flag this fix installs, it is refused, and this test fails if the flag
    ever returns to a module global.
    """
    module_name = f"_aa4_suite_netblock_second_identity_probe_{uuid.uuid4().hex}"
    spec = importlib.util.spec_from_file_location(module_name, _NETBLOCK_SOURCE_PATH)
    assert spec is not None and spec.loader is not None
    second = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(second)
    assert second is not aa4_suite_netblock, (
        "the two-identity precondition no longer holds -- spec_from_file_location returned the "
        "already-imported module object rather than a genuinely second one"
    )

    pre_existing = aa4_suite_netblock._is_installed()
    originals: dict[str, object] | None = None
    if not pre_existing:
        originals = aa4_suite_netblock.install_network_block()
    try:
        with pytest.raises(RuntimeError, match="already installed"):
            second.install_network_block()
    finally:
        if not pre_existing:
            assert originals is not None
            aa4_suite_netblock.restore_network_block(originals)

    # Additionally, and without requiring it: when this session is genuinely running under
    # `-p tests.aa4_suite_netblock`, `sys.modules["tests.aa4_suite_netblock"]` is the real second
    # identity `pytest_configure` installed through -- assert the same refusal directly against
    # it, so this control covers the genuine configuration whenever the genuine configuration
    # exists, not only the synthetic one constructed above.
    real_plugin = sys.modules.get("tests.aa4_suite_netblock")
    if real_plugin is not None:
        assert real_plugin is not aa4_suite_netblock, (
            "the two-identity precondition no longer holds for the real -p plugin module"
        )
        with pytest.raises(RuntimeError, match="already installed"):
            aa4_suite_netblock.install_network_block()


def test_the_absent_sentinel_branch_is_exercised_on_a_synthetic_owner() -> None:
    """CR-G03, second order: under `-p tests.aa4_suite_netblock` the plugin identity has already
    put every class-attribute target into `socket.socket.__dict__` before any test runs, so
    `test_restore_network_block_puts_the_originals_back`'s `__dict__`-membership arm never
    observes the inherited-attribute (`_ABSENT`) branch in that mode. Driving the extracted
    `_snapshot_attribute`/`_restore_attribute` helpers against a synthetic two-class hierarchy
    defined here makes the branch provable independent of run mode: `Derived` never defines
    `greet`, so the inherited-attribute branch is taken unconditionally, whether or not the real
    netblock has already been installed elsewhere in this process.
    """

    class Base:
        def greet(self) -> str:
            return "base"

    class Derived(Base):
        pass

    assert "greet" not in Derived.__dict__, "precondition: greet must be inherited, not own"

    snapshot = aa4_suite_netblock._snapshot_attribute(Derived, "greet")
    assert snapshot is aa4_suite_netblock._ABSENT

    def _stub(self: object) -> str:
        return "stubbed"

    Derived.greet = _stub  # type: ignore[method-assign]
    assert "greet" in Derived.__dict__

    aa4_suite_netblock._restore_attribute(Derived, "greet", snapshot)
    assert "greet" not in Derived.__dict__, (
        "restoring an _ABSENT snapshot must delattr, not leave the attribute permanently present"
    )
    assert Derived().greet() == "base"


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
    wider, uncontrolled effect than patching the named methods and functions. This is D5-09's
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
        'subprocess',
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

_AA4_SUITE_SEARCH_DIRS: tuple[str, ...] = ("src/hayes_verify", "tests")
_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})

# WR-05's transitive case: a file can hold live capability to a network-capable module by
# importing another AA4-surface *module* by name, rather than importing the network-capable
# module directly -- invisible to a per-file first-level `Import`/`ImportFrom` scan.
#
# Recorded here as one named relationship at a time, not as a generic recursive closure over
# every AA4-surface sibling import. Measured this task: a generic closure that follows any
# sibling-name match pulls in a dozen unrelated files through `test_aa4_launcher_purity`'s own
# `import importlib.util` -- needed only to resolve `REPO_ROOT`'s module spec, not to grant any
# importer of `REPO_ROOT` a dynamic-import capability of its own. Sanctioning that whole set would
# be sanctioning incidental co-residence, not real capability, and would silently swallow a
# genuinely new offender inside phantom entries no one reviewed. The one relationship recorded
# below is real capability, not co-residence: `tests/aa4_suite_structural_map.py` imports
# `test_aa4_suite_credential_sweep` by name (for `_PINNED_EXCLUDED_FILES`), and that module holds
# a live, module-global `subprocess` binding reachable through the import.
_TRANSITIVE_NETWORK_CAPABLE_IMPORTS: dict[str, frozenset[str]] = {
    "test_aa4_suite_credential_sweep": frozenset({'subprocess'}),
}

# The sanctioned exceptions to the derived AA4 suite surface below -- each an exception to a
# derived surface, never an enumeration of the surface itself (T-2-43's shape): an unlisted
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
# correctly finds keeps the gate genuinely non-vacuous: an unlisted importer still fails it.
#
# Widened again, eight to nine, by plan 05-05's Task 1: `tests/test_aa4_suite_credential_sweep.py`
# imports `subprocess` to run two read-only `git ls-files` invocations deriving D5-11's
# repository-wide scanned surface -- the same shape of grant `aa4_git_object_provider.py` and
# `test_aa4_git_object_provider.py` already have, for the same reason (shelling out to `git`).
#
# Widened again, nine to thirteen, by plan 05-09's Task 2, closing WR-05's dynamic and transitive
# import holes: `tests/aa4_suite_coverage_analyser.py` calls `importlib.import_module` to read the
# four modules' own reason vocabularies at run time -- the analyser's core mechanism and the
# alternative to a hand-written vocabulary, T-2-43's shape; `tests/test_aa4_launcher_purity.py`
# imports `importlib.util` to resolve a module's spec origin for its own first-party import-closure
# analysis; `tests/fixtures/aa4_purity/violator_dynamic_import.py` is Phase 1's own deliberate
# dynamic-import purity-violator fixture, exercised only as inert text by that same analyser's
# non-vacuity control, never imported as a module by anything that runs; and
# `tests/aa4_suite_structural_map.py` holds transitive `subprocess` capability through
# `test_aa4_suite_credential_sweep`, recorded above in `_TRANSITIVE_NETWORK_CAPABLE_IMPORTS`.
#
# `tests/test_aa4_suite_offline.py`'s own entry widened from `{"socket"}` to also carry
# `"importlib"` by plan 05-12 (CR-G03): `test_nested_install_is_refused_across_both_module_
# identities` loads a second module object from the netblock's own source path via
# `importlib.util.spec_from_file_location` -- the only way to reproduce the two-identity
# configuration `-p tests.aa4_suite_netblock` creates without a `tests/__init__.py` (D5-16
# forbids adding one). No other mechanism reproduces that configuration deterministically.
_SANCTIONED_NETWORK_CAPABLE_IMPORTS: dict[str, frozenset[str]] = {
    "src/hayes_verify/aa4_git_object_provider.py": frozenset({'subprocess'}),
    "tests/aa4_suite_netblock.py": frozenset({"socket"}),
    "tests/test_aa4_suite_offline.py": frozenset({"socket", "importlib"}),
    "tests/test_aa4_git_object_provider.py": frozenset({'subprocess'}),
    "tests/test_aa4_suite_credential_sweep.py": frozenset({'subprocess'}),
    "tests/fixtures/aa4_purity/violator_toplevel_network.py": frozenset({"socket"}),
    "tests/fixtures/aa4_purity/violator_function_local_subprocess.py": frozenset({'subprocess'}),
    "tests/fixtures/aa4_purity/violator_aliased_from_import.py": frozenset({"http"}),
    "tests/fixtures/aa4_purity/violator_uninstalled_package.py": frozenset({"requests"}),
    "tests/aa4_suite_coverage_analyser.py": frozenset({"importlib"}),
    "tests/test_aa4_launcher_purity.py": frozenset({"importlib"}),
    "tests/fixtures/aa4_purity/violator_dynamic_import.py": frozenset({"importlib"}),
    "tests/aa4_suite_structural_map.py": frozenset({'subprocess'}),
}


def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string, plus WR-05's
    dynamic-import closure: an `ast.Call` to `importlib.import_module(...)` or `__import__(...)`
    is treated as reaching `importlib` itself, and -- when the call's first argument is a string
    literal -- as reaching that literal module name too, so
    `importlib.import_module('subprocess')` is detected the same as `import subprocess`.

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


def _import_targets_with_known_transitive_capability(source_text: str) -> set[str]:
    """`_import_targets`, widened by `_TRANSITIVE_NETWORK_CAPABLE_IMPORTS`: if a file's own
    first-level import heads name a sibling module recorded in that mapping, the sibling's known
    capability is merged in too. See the comment above `_TRANSITIVE_NETWORK_CAPABLE_IMPORTS` for
    why this is a named mapping rather than a generic recursive closure.
    """
    targets = _import_targets(source_text)
    heads = {target.split(".")[0] for target in targets}
    for head in heads:
        if head in _TRANSITIVE_NETWORK_CAPABLE_IMPORTS:
            targets |= _TRANSITIVE_NETWORK_CAPABLE_IMPORTS[head]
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
    subprocess channel the in-process socket block cannot touch, closed against WR-05's dynamic
    (`importlib.import_module`/`__import__`) and named-transitive import holes.
    """
    discovered = _derive_aa4_suite_surface()
    assert discovered, "AA4 suite surface derivation found nothing -- vacuous derivation"

    offenders: dict[str, frozenset[str]] = {}
    for entry in discovered:
        targets = _import_targets_with_known_transitive_capability(
            (REPO_ROOT / entry).read_text(encoding="utf-8")
        )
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
    assert 'subprocess' in _import_targets("import subprocess\n")
    assert "socket" in _import_targets("import socket\n")
    assert "urllib.request" in _import_targets("from urllib import request\n")
    assert "asyncio" in _import_targets("import asyncio\n")


def test_dynamic_import_call_is_detected_as_a_network_capable_reach() -> None:
    """WR-05's dynamic hole: `importlib.import_module('subprocess')` reaches `subprocess` without
    a static `Import`/`ImportFrom` node the old scan could see. Phase 1's own
    `violator_dynamic_import.py` fixture is the non-vacuity control -- it is known-real source,
    not an invented string, and `test_aa4_launcher_purity.py` already uses it to pin the identical
    class of violation for a different gate.
    """
    source = (
        REPO_ROOT / "tests" / "fixtures" / "aa4_purity" / "violator_dynamic_import.py"
    ).read_text(encoding="utf-8")
    assert "importlib" in _import_targets(source)

    literal_call_source = "import importlib\nm = importlib.import_module('subprocess')\n"
    found = _import_targets(literal_call_source)
    assert "importlib" in found
    assert 'subprocess' in found

    bare_dunder_import_source = "m = __import__('subprocess')\n"
    found_bare = _import_targets(bare_dunder_import_source)
    assert "importlib" in found_bare
    assert 'subprocess' in found_bare


def test_transitive_sibling_import_is_detected_as_a_network_capable_reach() -> None:
    """WR-05's transitive hole: `tests/aa4_suite_structural_map.py` imports
    `test_aa4_suite_credential_sweep` by name rather than importing `subprocess` directly, and the
    per-file first-level scan alone cannot see the `subprocess` capability that import carries.
    """
    source = (REPO_ROOT / "tests" / "aa4_suite_structural_map.py").read_text(encoding="utf-8")
    assert 'subprocess' not in _import_targets(source), (
        "this control assumes the direct first-level scan still cannot see the transitive "
        "capability; if it now can, the transitive mapping above may be redundant"
    )
    assert 'subprocess' in _import_targets_with_known_transitive_capability(source)


# ---- D5-08's write-the-narrower-true-claim requirement, enforced rather than merely written ----

# Long-form claim phrases, not bare words: deleting the sentence each phrase names deletes the
# match, unlike a single common word that can survive elsewhere in the same docstring (WR-06).
_NETBLOCK_REQUIRED_CLAIMS: tuple[str, ...] = (
    "This mechanism blocks exactly these channels:",
    "It does **not** cover the subprocess channel",
    "The pytest configuration in `pyproject.toml` is deliberately left unmodified",
)
_OFFLINE_REQUIRED_CLAIMS: tuple[str, ...] = (
    (
        "the socket block covers the seven named in-process entry points and not the subprocess "
        "channel, and not every in-process channel"
    ),
    "that opt-in limit is what keeps the block from silently becoming unconditional",
)

# WR-G13: the sentence the pinned claim above replaced. `_OFFLINE_REQUIRED_CLAIMS[0]` used to pin
# this sentence as present; it overclaimed relative to `aa4_suite_netblock.__doc__`'s own WR-04
# paragraph, which names `socket.socket.listen`, `socket.socket.accept`, and direct `_socket.socket`
# use as channels the block leaves open -- the block covers *part* of the in-process channel, not
# all of it. Asserted ABSENT below so a future edit that restores this flattering wording fails a
# named test rather than passing silently.
_RETIRED_OVERCLAIMING_SENTENCE = (
    "the socket block covers the in-process channel and not the subprocess channel"
)


def test_offline_claim_records_both_channels_and_their_limits() -> None:
    """Assert against `__doc__` attributes -- never file text -- so a comment cannot satisfy the
    check. This is the enforcing mechanism behind D5-08's "write the narrower true claim"
    requirement: removing any one of the named sentences from either module's docstring makes
    this test fail, because each assertion is the sentence itself, not a word drawn from it.

    WR-G13 also requires the retired overclaiming sentence to be absent from both docstrings --
    presence there previously contradicted `aa4_suite_netblock.__doc__`'s own WR-04 paragraph.
    """
    netblock_doc = aa4_suite_netblock.__doc__ or ""
    this_doc = __doc__ or ""

    for claim in _NETBLOCK_REQUIRED_CLAIMS:
        assert claim in netblock_doc, f"aa4_suite_netblock.__doc__ is missing claim: {claim!r}"
    for claim in _OFFLINE_REQUIRED_CLAIMS:
        assert claim in this_doc, f"test_aa4_suite_offline.__doc__ is missing claim: {claim!r}"

    assert _RETIRED_OVERCLAIMING_SENTENCE not in netblock_doc, (
        "aa4_suite_netblock.__doc__ has regained the retired overclaiming sentence (WR-G13)"
    )
    assert _RETIRED_OVERCLAIMING_SENTENCE not in this_doc, (
        "test_aa4_suite_offline.__doc__ has regained the retired overclaiming sentence (WR-G13)"
    )


def test_offline_claim_predicate_fails_when_the_sentence_is_removed() -> None:
    """Mandatory non-vacuity control for WR-06: the same substring predicate the assertion above
    uses must report failure against a docstring that never contained the load-bearing sentences
    -- proving the check can actually fail, not merely that today's real docstrings happen to
    contain some word.
    """
    stripped_doc = "This docstring intentionally says nothing about any channel or any limit."
    for claim in _NETBLOCK_REQUIRED_CLAIMS + _OFFLINE_REQUIRED_CLAIMS:
        assert claim not in stripped_doc
    assert _RETIRED_OVERCLAIMING_SENTENCE not in stripped_doc


def test_the_netblock_docstring_names_its_own_target_count() -> None:
    """WR-G12: the netblock docstring's target count is derived from `_PATCH_TARGETS` and
    asserted, so it can never again disagree with the tuple. Formatted at assertion time, not
    written as a literal, so adding or removing a patch target without updating the docstring
    fails this test.
    """
    doc = aa4_suite_netblock.__doc__ or ""
    correct_count = len(aa4_suite_netblock._PATCH_TARGETS)
    correct_probe = f"blocks {correct_count} in-process socket entry points"
    assert correct_probe in doc, f"aa4_suite_netblock.__doc__ is missing: {correct_probe!r}"

    # Non-vacuity: a deliberately wrong count must NOT be present, proving this assertion
    # discriminates on the real count rather than matching any prose about "entry points".
    wrong_count = correct_count + 1
    wrong_probe = f"blocks {wrong_count} in-process socket entry points"
    assert wrong_probe not in doc, f"unexpectedly found a wrong-count probe: {wrong_probe!r}"
