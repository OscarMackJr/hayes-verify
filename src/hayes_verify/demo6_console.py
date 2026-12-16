"""Phase 88 console core, part 1: the workspace, the sandbox repository root and the commit.

This is the impure half of the DEMO-6 review console core. It serves no HTTP; it is driven by
direct calls and answers with `ConsoleResult` values. It never prints. It reads the checkout's
`.git` as plain files and starts no child process (D88-05).

Agent pick (Q8), not a ruling: the workspace layout names `store`, `sandbox` and `reviews`, and
the console marker `console-workspace.json` written last, so a half-built workspace stays
unmarked and is refused, never reopened.
"""

from __future__ import annotations

from pathlib import Path
from typing import Final, NamedTuple

from hayes_verify import demo6_console_records as records

_REAL_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# Agent pick (Q8): the workspace layout names.
STORE_DIRECTORY_NAME: Final[str] = "store"
SANDBOX_DIRECTORY_NAME: Final[str] = "sandbox"
REVIEWS_DIRECTORY_NAME: Final[str] = "reviews"

# D88-03: the directories of the sandbox repository root.
SANDBOX_DIRECTORIES: Final[tuple[str, ...]] = (".git", "docs", "evidence", "generated", ".planning")


class Workspace(NamedTuple):
    """One console workspace: its root, run store, sandbox repository root and reviews."""

    root: Path
    store: Path
    sandbox: Path
    reviews: Path


def _is_link(path: Path) -> bool:
    return False  # 88-02 skeleton


def _workspace_path_problem(path: object, real_root: Path) -> str | None:
    return None  # 88-02 skeleton


def build_sandbox(sandbox: Path, real_root: Path) -> None:
    return None  # 88-02 skeleton


def _sandbox_problem(workspace: Workspace, real_root: Path) -> str | None:
    return None  # 88-02 skeleton


def open_workspace(path: str, *, real_root: Path = _REAL_ROOT) -> records.ConsoleResult:
    return records.ConsoleResult("CONSOLE_SKELETON", "", None)  # 88-02 skeleton


def read_commit(git_dir: Path) -> str | None:
    return None  # 88-02 skeleton
