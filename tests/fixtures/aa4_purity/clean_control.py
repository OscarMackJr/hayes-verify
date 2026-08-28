from __future__ import annotations

# Known-clean control: imports only __future__ and typing, no forbidden call sites.
from typing import Final, Protocol

DEFAULT_TIMEOUT_SECONDS: Final = 30


class SupportsCheck(Protocol):
    def check(self) -> bool: ...


def describe_timeout() -> int:
    return DEFAULT_TIMEOUT_SECONDS
