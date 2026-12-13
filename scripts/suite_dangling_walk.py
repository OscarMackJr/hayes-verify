"""Dangling-link walk over the repository's `.pytest-temp` (Phase 85, CDFIX-01, D85-12).

Ported from the Phase 83 scratch original `C:/temp/v71-p83/83-dangling.py` (79-01 Task 3 form).
It counts every link or junction under the root whose target does not exist, plus the root itself
when it is such a dangling link, and prints `DANGLING <n>`. It deletes nothing.

The default root is `<repository root>/.pytest-temp`, the repository root derived from this
file's location, never from the process working directory.

Run (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -B scripts/suite_dangling_walk.py [root]
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def _is_dangling(path: str) -> bool:
    return (os.path.islink(path) or os.path.isjunction(path)) and not os.path.exists(path)


def dangling_count(root) -> int:
    """Count dangling links and junctions under `root`, and `root` itself; delete nothing."""
    top = os.fspath(root)
    count = 0
    if os.path.lexists(top):
        for directory, dir_names, file_names in os.walk(top):
            for name in dir_names + file_names:
                if _is_dangling(os.path.join(directory, name)):
                    count += 1
        if _is_dangling(top):
            count += 1
    return count


def main(argv=None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    root = Path(arguments[0]) if arguments else REPO_ROOT / ".pytest-temp"
    print("DANGLING", dangling_count(root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
