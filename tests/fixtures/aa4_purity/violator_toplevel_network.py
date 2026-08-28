from __future__ import annotations

# Top-level network import: `import socket` at module scope.
import socket


def address_family() -> int:
    return socket.AF_INET
