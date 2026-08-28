from __future__ import annotations

# Forbidden-call violation with no forbidden import: isolates the FORBIDDEN_CALLS branch.


def write_marker_file(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("marker")
