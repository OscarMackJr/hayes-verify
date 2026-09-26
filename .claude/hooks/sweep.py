#!/usr/bin/env python
"""PostToolUse sweep for hayes-verify. Exit 2 = report a defect on the file just edited.

Installed in the USER-level settings.json, so it runs for every repository.
It does nothing unless the tool call's cwd is inside REPO. It never modifies a file.
"""
import json, os, sys

REPO = os.path.normcase(os.path.abspath("C:/temp/standars/hayes-verify"))
BANNED = [
    b"applicability_state",
    b"run_evaluation",
    b"EvaluatorRegistry",
    b"collect_repository_evidence",
    b"live_evaluat",
]


def in_repo(cwd: str) -> bool:
    if not cwd:
        return False
    c = os.path.normcase(os.path.abspath(cwd))
    return c == REPO or c.startswith(REPO + os.sep)


def main() -> int:
    call = json.load(sys.stdin)
    if not in_repo(call.get("cwd", "")):
        return 0
    if call.get("tool_name") not in ("Edit", "Write", "MultiEdit"):
        return 0
    path = call.get("tool_input", {}).get("file_path", "")
    if not path or "hayes-scratch" in path or not os.path.isfile(path):
        return 0
    data = open(path, "rb").read()
    problems = []
    if b"\xe2\x80\xa8" in data:
        problems.append("raw U+2028 inserted")
    if b"\r\n" in data and b"\n" in data.replace(b"\r\n", b""):
        problems.append("mixed CRLF/LF line endings (Edit tool normalised a line)")
    if "/src/" in path.replace("\\", "/") or path.endswith(".py"):
        for tok in BANNED:
            if tok in data:
                problems.append(
                    f"banned discovery token {tok.decode()} (D24-01 / Phase 15 collision)")
    if problems:
        print("SWEEP FAILED on " + path
              + ": " + "; ".join(problems) + ". Fix before continuing.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
