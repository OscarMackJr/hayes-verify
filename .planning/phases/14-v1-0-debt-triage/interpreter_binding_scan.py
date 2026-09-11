"""T-14-56 / T-14-68: the interpreter-binding scan over phase 14's gap-closure plan documents.

**Why this file exists rather than an inline `-c` one-liner.** Plans `14-10` and `14-11` originally
named, as the enforcing check for those two threat rows, a `./.venv/Scripts/python.exe -c '...'`
one-liner whose regex contained the lookbehind `(?<![./\\])`. On win32 that command does not run:
list-form `subprocess`/`CreateProcess` argv reconstruction mangles a backslash immediately preceding
`]` inside a quoted `-c` argument that itself contains embedded double quotes, so the pattern
arrives at Python as an unterminated character class and the command raises
`re.error: unterminated character set` instead of reporting a count. The plan-checker reproduced
that three independent ways in this environment. Under `CLAUDE.md` -- "Threat models: a mitigation
must name what enforces it", a `mitigate` row whose named check does not run is not a mitigation.
Putting the pattern in a file takes the regex text out of the argv re-quoting path entirely.

**Why it delegates to `tests/test_d8_closure_interpreter_binding.py` rather than re-deriving the
pattern.** That module's `_INVOCATION` / `_BOUND_PREFIX` / `_python_invocations` triple is already
the tested definition of "an interpreter used as a command, and whether its prefix binds to
`.venv/Scripts/`" in this repository, driven red and green by four named controls in that file --
including `test_prose_naming_bare_python_is_not_read_as_an_invocation`, which is what keeps a
sentence *naming* the threat from being read as an offender. Re-deriving the pattern here would
create a second, untested definition that could drift from the first. This script imports the
predicate; it does not copy it.

**The non-vacuity floor, which the retired one-liner did not have.** `unbound-interpreter-lines 0`
over a file the scanner never opened, or over a file carrying no commands at all, is
indistinguishable from `0` over a clean file. This script therefore requires each scanned file to
contribute at least one *bound* invocation before its zero-offender result is reported as a pass --
copying `test_every_plan_contributes_at_least_one_bound_invocation`'s per-file discipline.

**RED direction.** `--selftest` builds a synthetic plan in a temporary directory carrying one bound
and one bare invocation and requires the scanner to report exactly one offender, at the right line.
Mutating `_BOUND_PREFIX` to match anything, or dropping the offender assertion, turns that red.

Usage, from the repository root:

    ./.venv/Scripts/python.exe .planning/phases/14-v1-0-debt-triage/interpreter_binding_scan.py \
        .planning/phases/14-v1-0-debt-triage/14-10-PLAN.md

Exit code 0 with `unbound-interpreter-lines 0` is the pass. Any other exit code, and any traceback,
is a failure -- a traceback is not a pass.

This script imports only the standard library and, indirectly through the module above, `pytest`.
It reads the paths named on its command line and writes nothing outside a temporary directory it
creates for `--selftest`.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
TESTS_DIR = REPO_ROOT / "tests"

if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))

from test_d8_closure_interpreter_binding import (  # noqa: E402
    _bare_python_invocations,
    _python_invocations,
)


def scan(paths: tuple[Path, ...]) -> int:
    """Print the offender count for `paths` and return the process exit code.

    Fails loudly, rather than returning a clean zero, when the input set is empty, when a named
    path does not exist or is empty, or when a scanned file contributes no bound invocation.
    """
    if not paths:
        print("interpreter-binding-scan FAILED: no paths given -- a scan over nothing passes")
        return 2

    for path in paths:
        if not path.is_file():
            print(f"interpreter-binding-scan FAILED: {path} is not a file")
            return 2
        if not path.read_text(encoding="utf-8").strip():
            print(f"interpreter-binding-scan FAILED: {path} is empty")
            return 2

    invocations = _python_invocations(paths)
    per_file_bound = {
        path.name: sum(1 for i in invocations if i.path == path and i.bound) for path in paths
    }
    unreached = sorted(name for name, count in per_file_bound.items() if count == 0)
    if unreached:
        print(
            f"interpreter-binding-scan FAILED: no bound invocation found in {unreached} -- "
            f"a zero-offender result over these files would be vacuous. Per-file bound counts: "
            f"{per_file_bound}"
        )
        return 2

    offenders = _bare_python_invocations(paths)
    print(f"unbound-interpreter-lines {len(offenders)}")
    print([offender.located() for offender in offenders])
    print(f"bound-invocations {sum(per_file_bound.values())} {per_file_bound}")
    return 0 if not offenders else 1


def selftest() -> int:
    """Drive the scanner red on a synthetic plan, so its silence elsewhere means something."""
    with tempfile.TemporaryDirectory() as temporary_directory:
        plan = Path(temporary_directory) / "14-99-PLAN.md"
        plan.write_text(
            "# Synthetic plan\n"
            "\n"
            "Bound: `./.venv/Scripts/python.exe -m pytest -q`\n"
            "Bare: `python -m pytest -q`\n"
            "Prose naming the threat: a bare `python` resolves the wrong tree.\n",
            encoding="utf-8",
        )
        offenders = _bare_python_invocations((plan,))
        if len(offenders) != 1:
            print(f"selftest FAILED: expected exactly 1 offender, got {len(offenders)}: "
                  f"{[o.located() for o in offenders]}")
            return 2
        if offenders[0].lineno != 4:
            print(f"selftest FAILED: offender reported at line {offenders[0].lineno}, expected 4")
            return 2
        print("selftest OK: 1 offender at line 4; the bound line and the prose line are not flagged")
        return 0


def main(argv: list[str]) -> int:
    if argv and argv[0] == "--selftest":
        return selftest()
    return scan(tuple(Path(argument) for argument in argv))


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
