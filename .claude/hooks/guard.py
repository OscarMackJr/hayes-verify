#!/usr/bin/env python
"""PreToolUse guard for hayes-verify. Exit 2 = deny with reason on stderr.

Installed in the USER-level settings.json, so it runs for every repository.
It does nothing unless the tool call's cwd is inside REPO.
"""
import json, os, re, subprocess, sys

REPO = os.path.normcase(os.path.abspath("C:/temp/standars/hayes-verify"))

DENY_BASH = [
    (r"(^|[\s;&|])python(3)?(\.exe)?\s", "Use ./.venv/Scripts/python.exe, never bare python (T-1-28)."),
    (r"(^|[\s;&|])pytest(\s|$)", "Use ./.venv/Scripts/python.exe -m pytest, never bare pytest."),
    (r"git\s+(clean|reset|stash|push|merge)\b", "Banned git verb (T-1-11). Hand-revert instead."),
    (r"git\s+(checkout|restore)\s+--", "Banned git verb (T-1-11). Hand-revert instead."),
    (r"ruff\s+check.*--fix", "ruff --fix is banned. Lint only the files this task edits."),
    (r"--basetemp", "Never pass your own --basetemp; pyproject.toml owns it."),
    (r"\.\./ems|standars[/\\]ems", "Never touch ../ems from a command."),
    (r"gsd-tools.*\b(state|roadmap|requirements)\.|phase\.complete", "Tracking is written by hand in this project."),
]
DENY_PATHS = [
    (r"\.git[/\\]logs", "Never edit .git/logs; it is tamper evidence."),
    (r"(^|[/\\])pyproject\.toml$", "pyproject.toml must stay byte-unchanged through Phase 27."),
    (r"standars[/\\]ems[/\\]", "Hayes writes nothing to EMS, ever."),
    (r"standars[/\\]hayes-aa4-runtime-promotion", "Wrong repository."),
]


def in_repo(cwd: str) -> bool:
    if not cwd:
        return False
    c = os.path.normcase(os.path.abspath(cwd))
    return c == REPO or c.startswith(REPO + os.sep)


def python_processes() -> int:
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq python.exe"], capture_output=True, text=True).stdout
    return sum(1 for line in out.splitlines() if line.lower().startswith("python.exe"))


def main() -> int:
    call = json.load(sys.stdin)
    if not in_repo(call.get("cwd", "")):
        return 0
    tool = call.get("tool_name", "")
    inp = call.get("tool_input", {})
    if tool == "Bash":
        cmd = inp.get("command", "")
        for pat, why in DENY_BASH:
            if re.search(pat, cmd):
                print(f"DENIED: {why}", file=sys.stderr); return 2
        if "-m pytest" in cmd and python_processes() > 0:
            print("DENIED: a python process is already running. One pytest at a time. Wait, then retry.", file=sys.stderr); return 2
    if tool in ("Edit", "Write", "MultiEdit"):
        path = inp.get("file_path", "")
        for pat, why in DENY_PATHS:
            if re.search(pat, path):
                print(f"DENIED: {why}", file=sys.stderr); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
