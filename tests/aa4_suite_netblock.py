"""A `-p`-loaded pytest plugin that blocks eight in-process socket entry points.

**What this covers, and what it does not (D5-08).** This mechanism blocks exactly these channels:
`socket.socket.connect`, `socket.socket.connect_ex`, `socket.socket.sendto`,
`socket.socket.bind`, `socket.create_connection`, `socket.getaddrinfo`,
and `socket.socketpair` -- the full `_PATCH_TARGETS` tuple below, each replaced with a stub that
raises. It does **not** cover the subprocess channel: a subprocess spawned by this process -- for
example `aa4_git_object_provider.py` shelling out to `git`, or `pilots/github_collectors.py`
shelling out to `gh` -- opens its own sockets in its own process and walks straight through this
block untouched. The subprocess channel is bounded separately, by the suite-wide
import-confinement gate in `tests/test_aa4_suite_offline.py`, not by anything in this module.

**What this does not cover, on the in-process side (WR-04).** `socket.socket.listen` and
`socket.socket.accept` remain open -- this module blocks outbound connection and pair-creation
entry points, never inbound-listening ones. Direct use of `_socket.socket`, the C-implemented base
class `socket.socket` subclasses, also remains open: only the `socket.socket` subclass attribute
is ever patched, never the base class it wraps. `socket.socket.sendmsg` also remains open, but not
by choice: this task attempted to add it to `_PATCH_TARGETS` and measured, against the live
interpreter, that `socket.socket` on this platform (Windows) does not define a `sendmsg` attribute
at all -- `AttributeError: type object 'socket' has no attribute 'sendmsg'` -- so there is nothing
on this platform for a stub to replace. Nothing in `tests/` or `src/` was found, this session, to
reach the network through any of these three holes -- measured, not assumed -- but a future caller
that does would walk straight through this block.

**The opt-in limit.** The guarantee this module provides holds only where the named command below
is actually run. The pytest configuration in `pyproject.toml` is deliberately left unmodified --
no `addopts` change, no `conftest.py` -- per D5-10 and TEST-04, so a plain
`./.venv/Scripts/python.exe -m pytest -q` never loads this module as a plugin and never installs
the block. The named command that does install it, for this and every later Phase 5 plan, is:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock

**On the class-replacement failure mode.** `05-CONTEXT.md` describes a `TypeError` from replacing
`socket.socket` itself, which `ssl.SSLSocket` subclasses. `05-RESEARCH.md` section A.2 attempted to
reproduce that `TypeError` this planning session, using three independent replacement techniques
against the two named files, and did **not** reproduce it. This module still never reassigns
`socket.socket` -- it patches methods on the class and module-level functions named above and
nothing else -- because that is the locked D5-09 decision and it is strictly narrower in effect
regardless of whether the specific `TypeError` reproduces, not because the `TypeError` was
reconfirmed. Do not read this docstring as asserting that `TypeError` as fact.

**Installation timing.** Installation happens only inside `pytest_configure`, never at module
import time. This is what keeps the opt-in property true even after `tests/test_aa4_suite_offline.py`
imports this module to test it: importing this module alone leaves `socket` untouched, because the
hook body -- not any module-level statement -- is what calls `install_network_block()`.

**Idempotence (WR-03/CR-G03).** `install_network_block()` refuses a nested call while already
installed, and `restore_network_block()` returns every patched target -- including
`socket.socket.__dict__` membership for the class-attribute targets that were inherited rather
than present before installation -- to its exact pre-install state. Both are driven from
`_PATCH_TARGETS` itself, so a target added later is installed and restored automatically. The
installed-state flag itself is anchored on the interpreter -- a single attribute on `sys`, see
`_STATE_KEY` -- rather than on a module object, because `-p tests.aa4_suite_netblock` creates
exactly two module identities for this file: `tests.aa4_suite_netblock` (the plugin identity
`pytest_configure` fires through) and `aa4_suite_netblock` (the identity
`tests/test_aa4_suite_offline.py` imports). A module-scoped flag would let each identity install
independently, defeating the nested-install refusal in precisely the configuration this module
exists for.
"""

from __future__ import annotations

import socket
import sys

_PATCH_TARGETS: tuple[str, ...] = (
    "socket.socket.connect",
    "socket.socket.connect_ex",
    "socket.socket.sendto",
    "socket.socket.bind",
    "socket.create_connection",
    "socket.getaddrinfo",
    "socket.socketpair",
)


class NetworkAccessBlockedError(OSError):
    """Raised by every stub this module installs in place of a real network call.

    Subclasses `OSError` so callers that catch `OSError` around a real network call behave the
    same way against the block as they would against a real connection failure.
    """


def _blocked_connect(self: object, *args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError("network access blocked by test harness: socket.socket.connect")


def _blocked_connect_ex(self: object, *args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError(
        "network access blocked by test harness: socket.socket.connect_ex"
    )


def _blocked_sendto(self: object, *args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError("network access blocked by test harness: socket.socket.sendto")


def _blocked_bind(self: object, *args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError("network access blocked by test harness: socket.socket.bind")


def _blocked_create_connection(*args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError(
        "network access blocked by test harness: socket.create_connection"
    )


def _blocked_getaddrinfo(*args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError("network access blocked by test harness: socket.getaddrinfo")


def _blocked_socketpair(*args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError("network access blocked by test harness: socket.socketpair")


_STUBS: dict[str, object] = {
    "socket.socket.connect": _blocked_connect,
    "socket.socket.connect_ex": _blocked_connect_ex,
    "socket.socket.sendto": _blocked_sendto,
    "socket.socket.bind": _blocked_bind,
    "socket.create_connection": _blocked_create_connection,
    "socket.getaddrinfo": _blocked_getaddrinfo,
    "socket.socketpair": _blocked_socketpair,
}


class _Absent:
    """Sentinel recorded in place of a class-attribute target's original value when that target
    was not present in `socket.socket.__dict__` at install time -- it was inherited from
    `_socket.socket` instead. `restore_network_block` `delattr`s a target recorded this way rather
    than reassigning the inherited value, so `__dict__` membership returns to exactly its
    pre-install state instead of becoming permanently `True` after every install/restore cycle
    (WR-03's second defect).
    """


_ABSENT = _Absent()

_STATE_KEY = "_hayes_verify_aa4_netblock_installed"


def _is_installed() -> bool:
    """True if the network block is currently installed, read from a single process-level flag on
    `sys` rather than a module-scoped global. `-p tests.aa4_suite_netblock` creates two distinct
    module objects for this file (`tests.aa4_suite_netblock` and `aa4_suite_netblock`); anchoring
    the flag on the interpreter is what lets both identities see the same state (CR-G03) instead of
    each keeping an independent copy.
    """
    return getattr(sys, _STATE_KEY, False)


def _set_installed(value: bool) -> None:
    """Set the process-level installed flag `_is_installed` reads. Nothing may keep a
    module-scoped copy of this value alongside it -- that is precisely the defect CR-G03 closes.
    """
    setattr(sys, _STATE_KEY, value)


def _snapshot_attribute(owner: object, attr: str) -> object:
    """Snapshot `owner.attr` for later restoration by `_restore_attribute`.

    When `owner` is a class and `attr` is not present in that class's own `__dict__` -- i.e. it is
    inherited from a base class rather than defined on `owner` itself -- returns the `_ABSENT`
    sentinel instead of the live (inherited) value, so restoration can `delattr` it back to
    inherited rather than leaving it permanently present in `owner.__dict__`.

    Generalised from `owner is socket.socket` to `isinstance(owner, type)` so this helper is
    drivable against a synthetic class hierarchy in a test, not only against `socket.socket`; this
    changes nothing for the seven real `_PATCH_TARGETS`, since `socket.socket` is the only class
    owner among them.
    """
    if isinstance(owner, type) and attr not in owner.__dict__:
        return _ABSENT
    return getattr(owner, attr)


def _restore_attribute(owner: object, attr: str, snapshot: object) -> None:
    """Restore `owner.attr` from a snapshot taken by `_snapshot_attribute`.

    `delattr`s when the snapshot is the `_ABSENT` sentinel (the attribute was inherited, not owned,
    before install), `setattr`s otherwise.
    """
    if snapshot is _ABSENT:
        delattr(owner, attr)
    else:
        setattr(owner, attr, snapshot)


def _resolve_owner_and_attr(target: str) -> tuple[object, str]:
    """Resolve a `_PATCH_TARGETS` entry to the `(owner, attr)` pair `getattr`/`setattr`/`delattr`
    operate on. `"socket.socket.connect"` resolves to `(socket.socket, "connect")`;
    `"socket.getaddrinfo"` resolves to `(socket, "getaddrinfo")`. Driving both install and restore
    from this one resolver, keyed by `_PATCH_TARGETS` itself, is what lets a target be added later
    without hand-wiring a new statement pair on each side.
    """
    parts = target.split(".")
    owner: object = socket
    for part in parts[1:-1]:
        owner = getattr(owner, part)
    return owner, parts[-1]


def install_network_block() -> dict[str, object]:
    """Replace every target in `_PATCH_TARGETS` with its raising stub.

    Refuses a nested call (WR-03/CR-G03): a second `install_network_block()` while already
    installed would snapshot the stubs this call is about to install as though they were the real
    originals, and the later `restore_network_block` call on that snapshot would then reinstall
    the stubs permanently while reporting success. The installed-state check is anchored on the
    interpreter (`_is_installed`/`_set_installed`), not on a module object, so this refusal holds
    across the two module identities `-p tests.aa4_suite_netblock` creates. Never assigns to
    `socket.socket` itself -- only to attributes *on* the class and to module-level functions --
    see `test_netblock_never_rebinds_the_socket_class`.

    Returns the pre-install value for every target, keyed by the stable strings in
    `_PATCH_TARGETS`. For a class-attribute target that was inherited rather than present in
    `socket.socket.__dict__`, the recorded value is the `_ABSENT` sentinel rather than the
    inherited callable, so `restore_network_block` can `delattr` it back to inherited rather than
    leaving it permanently present in `__dict__`.
    """
    if _is_installed():
        raise RuntimeError(
            "install_network_block() called while already installed; the call may be arriving "
            "through a second module object -- this file is importable as both "
            "`tests.aa4_suite_netblock` (the `-p`-loaded plugin identity) and "
            "`aa4_suite_netblock` (the identity tests import) -- and a nested install would "
            "record the stub functions as originals, and a later restore would leave the "
            "process permanently network-blocked while reporting success"
        )
    originals: dict[str, object] = {}
    for target in _PATCH_TARGETS:
        owner, attr = _resolve_owner_and_attr(target)
        originals[target] = _snapshot_attribute(owner, attr)
        setattr(owner, attr, _STUBS[target])
    _set_installed(True)
    return originals


def restore_network_block(originals: dict[str, object]) -> None:
    """Put every target in `_PATCH_TARGETS` back to what `install_network_block` recorded.

    A class-attribute target recorded as `_ABSENT` is `delattr`-ed rather than reassigned, so
    `"connect" in socket.socket.__dict__` returns to its exact pre-install state instead of
    becoming permanently `True` after every install/restore cycle (WR-03's second defect).
    """
    for target in _PATCH_TARGETS:
        owner, attr = _resolve_owner_and_attr(target)
        _restore_attribute(owner, attr, originals[target])
    _set_installed(False)


def pytest_configure(config: object) -> None:
    """The pytest hook this `-p`-loaded module is loaded for.

    Calling `install_network_block()` here, rather than at module import time, is the entire
    mechanism behind the opt-in property this module's docstring describes above.
    """
    install_network_block()
