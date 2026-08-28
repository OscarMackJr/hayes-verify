from __future__ import annotations

# CR-04: a top-level import whose package is NOT installed on the running interpreter.
# `requests` is deliberately never added as a dependency of this project (see
# pyproject.toml -- it must stay uninstalled for this fixture to mean anything). Before the
# CR-04 fix, `import_closure` skipped any import it could not resolve via `find_spec`,
# so this module passed `assert_pure` cleanly despite importing an HTTP client.
import requests


def fetch(url: str):
    return requests.get(url)
