from __future__ import annotations

# Aliased from-import: aliasing must not hide the top-level forbidden package.
from http import client as c


def describe_connection_type():
    return c.HTTPConnection
