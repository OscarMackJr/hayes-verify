"""Phase 38 import-closure predicate: does a tests-side module reach a network-capable import.

The predicate parses source text and follows tests-side and `hayes_verify` siblings by file path.
It never imports anything it inspects, so the certified transport is only ever read as text.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

NETWORK_HEADS: Final[frozenset[str]] = frozenset(
    {
        "asyncio",
        "ftplib",
        "http",
        "httpx",
        "requests",
        "smtplib",
        "socket",
        "ssl",
        "telnetlib",
        "urllib",
    }
)
PROCESS_HEADS: Final[frozenset[str]] = frozenset({"subprocess", "importlib"})
TRANSPORT_MODULE: Final[str] = "demo1b_github_transport"
DYNAMIC_CALLS: Final[frozenset[str]] = frozenset({"__import__", "import_module", "exec", "eval"})


def _targets(tree: ast.AST) -> list[tuple[str, int]]:
    """Every dotted import target of a module, with its relative level."""
    found: list[tuple[str, int]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.extend((alias.name, 0) for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module:
                found.append((module, node.level))
            for alias in node.names:
                if alias.name != "*":
                    dotted = module + "." + alias.name if module else alias.name
                    found.append((dotted, node.level))
    return found


def _resolve(dotted: str, level: int, here: Path, repository_root: Path) -> Path | None:
    parts = dotted.split(".")
    if level > 0:
        return here.parent / (parts[0] + ".py") if parts[0] else None
    if parts[0] == "hayes_verify":
        if len(parts) < 2:
            return None
        return repository_root / "src" / "hayes_verify" / (parts[1] + ".py")
    return repository_root / "tests" / (parts[0] + ".py")


def _dynamic_calls(tree: ast.AST) -> list[str]:
    names: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in DYNAMIC_CALLS:
                names.append(func.id)
            elif isinstance(func, ast.Attribute) and func.attr in DYNAMIC_CALLS:
                names.append(func.attr)
    return names


def import_problems(module_path: Path, *, repository_root: Path, strict: bool) -> list[str]:
    """One sorted problem string per reached network head, transport reach or dynamic call."""
    problems: set[str] = set()
    queue = [module_path]
    seen: set[Path] = set()
    while queue:
        here = queue.pop()
        if here in seen:
            continue
        seen.add(here)
        tree = ast.parse(here.read_bytes().decode("utf-8"))
        if here == module_path:
            for name in _dynamic_calls(tree):
                problems.add(f"{here.name}: dynamic call {name}")
        for dotted, level in _targets(tree):
            parts = dotted.split(".")
            if level == 0 and parts[0] in NETWORK_HEADS:
                problems.add(f"{here.name}: network-capable import {parts[0]}")
            if level == 0 and strict and parts[0] in PROCESS_HEADS:
                problems.add(f"{here.name}: process-capable import {parts[0]}")
            if TRANSPORT_MODULE in parts:
                problems.add(f"{here.name}: reaches {TRANSPORT_MODULE}")
            target = _resolve(dotted, level, here, repository_root)
            if target is not None and target.is_file():
                queue.append(target)
    return sorted(problems)
