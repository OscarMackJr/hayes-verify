from __future__ import annotations

# Dynamic import call site: `importlib.import_module(...)` is a forbidden call, not import.
import importlib


def load_module_dynamically(name: str):
    return importlib.import_module(name)
