"""A `-p`-loaded pytest plugin that blocks the in-process network channel.

**What this covers, and what it does not (D5-08).** This mechanism blocks exactly one channel:
in-process socket calls made by the process pytest runs in. It replaces four attributes --
`socket.socket.connect`, `socket.socket.connect_ex`, `socket.create_connection`, and
`socket.getaddrinfo` -- with stubs that raise. It does **not** cover the subprocess channel: a
subprocess spawned by this process -- for example `aa4_git_object_provider.py` shelling out to
`git`, or `pilots/github_collectors.py` shelling out to `gh` -- opens its own sockets in its own
process and walks straight through this block untouched. The subprocess channel is bounded
separately, by the suite-wide import-confinement gate in `tests/test_aa4_suite_offline.py`, not by
anything in this module.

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
`socket.socket` -- it patches the two methods and the two module-level functions named above and
nothing else -- because that is the locked D5-09 decision and it is strictly narrower in effect
regardless of whether the specific `TypeError` reproduces, not because the `TypeError` was
reconfirmed. Do not read this docstring as asserting that `TypeError` as fact.

**Installation timing.** Installation happens only inside `pytest_configure`, never at module
import time. This is what keeps the opt-in property true even after `tests/test_aa4_suite_offline.py`
imports this module to test it: importing this module alone leaves `socket` untouched, because the
hook body -- not any module-level statement -- is what calls `install_network_block()`.
"""

from __future__ import annotations

import socket

_PATCH_TARGETS: tuple[str, ...] = (
    "socket.socket.connect",
    "socket.socket.connect_ex",
    "socket.create_connection",
    "socket.getaddrinfo",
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


def _blocked_create_connection(*args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError(
        "network access blocked by test harness: socket.create_connection"
    )


def _blocked_getaddrinfo(*args: object, **kwargs: object) -> None:
    raise NetworkAccessBlockedError("network access blocked by test harness: socket.getaddrinfo")


def install_network_block() -> dict[str, object]:
    """Replace the four patch targets with raising stubs.

    Never assigns to `socket.socket` itself -- only to two attributes *on* the class and two
    module-level functions. Returns the four originals keyed by the stable strings in
    `_PATCH_TARGETS`, so `restore_network_block` can put them back exactly.
    """
    originals: dict[str, object] = {
        "socket.socket.connect": socket.socket.connect,
        "socket.socket.connect_ex": socket.socket.connect_ex,
        "socket.create_connection": socket.create_connection,
        "socket.getaddrinfo": socket.getaddrinfo,
    }
    socket.socket.connect = _blocked_connect
    socket.socket.connect_ex = _blocked_connect_ex
    socket.create_connection = _blocked_create_connection
    socket.getaddrinfo = _blocked_getaddrinfo
    return originals


def restore_network_block(originals: dict[str, object]) -> None:
    """Put all four patch targets back to the values `install_network_block` recorded."""
    socket.socket.connect = originals["socket.socket.connect"]
    socket.socket.connect_ex = originals["socket.socket.connect_ex"]
    socket.create_connection = originals["socket.create_connection"]
    socket.getaddrinfo = originals["socket.getaddrinfo"]


def pytest_configure(config: object) -> None:
    """The pytest hook this `-p`-loaded module is loaded for.

    Calling `install_network_block()` here, rather than at module import time, is the entire
    mechanism behind the opt-in property this module's docstring describes above.
    """
    install_network_block()
