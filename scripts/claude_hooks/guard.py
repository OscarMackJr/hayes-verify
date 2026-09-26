#!/usr/bin/env python
"""PreToolUse guard for hayes-verify. Exit 2 = deny with reason on stderr.

Registered in the USER-level ~/.claude/settings.json, so it runs for every repository;
it does nothing unless the tool call's cwd is inside REPO.

History:
  - original: deny-list on Bash commands and Edit/Write paths
  - 6103ce4290: PowerShell tool covered; `python` at end of line; `-m pytest` no longer
    self-denies; one-pytest check matches command lines containing `pytest` instead of
    counting python.exe images (which always counted this guard itself); fails closed
  - scrub(): removes commit-message arguments and heredoc bodies before
    matching, so prose that mentions an interpreter name no longer trips the guard
  - prefix class also matches after quote, paren or PowerShell call operator, so
    & "python" -V and (python --version) are caught; every call is logged to LOG
"""
import json, os, re, subprocess, sys

REPO = os.path.normcase(os.path.abspath("C:/temp/standars/hayes-verify"))

DENY_BASH = [
    (r"""(^|[\s;&|"'(`])python(3)?(\.exe)?(\s|$|["'])""",
     "Use ./.venv/Scripts/python.exe, never bare python (T-1-28)."),
    (r"""(^|[\s;&|"'(`])(?<!-m\s)pytest(\s|$|["'])""",
     "Use ./.venv/Scripts/python.exe -m pytest, never bare pytest."),
    (r"git\s+(clean|reset|stash|push|merge)\b", "Banned git verb (T-1-11). Hand-revert instead."),
    (r"git\s+(checkout|restore)\s+--", "Banned git verb (T-1-11). Hand-revert instead."),
    (r"ruff\s+check.*--fix", "ruff --fix is banned. Lint only the files this task edits."),
    (r"--basetemp", "Never pass your own --basetemp; pyproject.toml owns it."),
    (r"\.\./ems|standars[/\\]ems", "Never touch ../ems from a command."),
    (r"(?i:gsd[-_](?:tools|sdk|core)|get-shit-done|\bgsd)\b.*\b(state|roadmap|requirements|phase)\.|phase\.complete",
     "Tracking is written by hand in this project."),
]
DENY_PATHS = [
    (r"\.git[/\\]logs", "Never edit .git/logs; it is tamper evidence."),
    (r"(^|[/\\])pyproject\.toml$", "pyproject.toml must stay byte-unchanged through Phase 27."),
    (r"standars[/\\]ems[/\\]", "Hayes writes nothing to EMS, ever."),
    (r"standars[/\\]hayes-aa4-runtime-promotion", "Wrong repository."),
]

# Every call the guard sees, for diagnosing misses.
LOG = "C:/temp/standars/.hayes-scratch/guard.log"
# Seconds; raise to 15 (and the hook timeout in settings.json to 20) if CIM is slow.
PROCESS_QUERY_TIMEOUT = 8


def in_repo(cwd: str) -> bool:
    if not cwd:
        return False
    c = os.path.normcase(os.path.abspath(cwd))
    return c == REPO or c.startswith(REPO + os.sep)


def scrub(cmd: str) -> str:
    """Remove commit-message arguments and heredoc bodies so prose cannot trip command patterns.

    `git commit -m "note that bare python.exe is banned"` -> `git commit -m MSG`
    `cat <<'EOF' ... EOF` -> `cat HEREDOC`
    The command itself is untouched, so `python.exe -m pytest` is still seen and denied.
    """
    cmd = re.sub(r"""(?:-m|--message)(?:=|\s+)(?:"[^"]*"|'[^']*')""", " -m MSG ", cmd)
    cmd = re.sub(r"<<-?\s*['\"]?(\w+)['\"]?\n.*?\n\1(?=\n|$)", " HEREDOC ", cmd, flags=re.S)
    return cmd


def pytest_running() -> bool:
    """True if any python.exe command line contains 'pytest'. Matches command lines, not image
    names: this guard is itself a python.exe (twice, via the venv launcher), so counting images
    is never zero. Fails closed on error or timeout."""
    ps = ("Get-CimInstance Win32_Process -Filter \"Name='python.exe'\""
          " | ForEach-Object { $_.CommandLine }")
    try:
        out = subprocess.run(["powershell", "-NoProfile", "-Command", ps],
                             capture_output=True, text=True, timeout=PROCESS_QUERY_TIMEOUT).stdout
    except (OSError, subprocess.TimeoutExpired):
        return True
    return any("pytest" in line for line in out.splitlines())


def main() -> int:
    call = json.load(sys.stdin)
    if not in_repo(call.get("cwd", "")):
        return 0
    tool = call.get("tool_name", "")
    inp = call.get("tool_input", {})
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps({"tool": tool, "input": inp}) + "\n")
    except OSError:
        pass
    if tool in ("Bash", "PowerShell"):
        cmd = scrub(inp.get("command", ""))
        for pat, why in DENY_BASH:
            if re.search(pat, cmd):
                print(f"DENIED: {why}", file=sys.stderr); return 2
        if "-m pytest" in cmd and pytest_running():
            print("DENIED: a pytest is already running (or the process query timed out). "
                  "One pytest at a time. Wait ten seconds, then retry.", file=sys.stderr)
            return 2
    if tool in ("Edit", "Write", "MultiEdit"):
        path = inp.get("file_path", "")
        for pat, why in DENY_PATHS:
            if re.search(pat, path):
                print(f"DENIED: {why}", file=sys.stderr); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
