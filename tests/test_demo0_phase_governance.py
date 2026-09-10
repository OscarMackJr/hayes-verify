"""T-15-18: the interpreter-binding gate over Phase 15's own plans and test files.

Plans `15-01` through `15-06` each mitigated T-15-18 (CLAUDE.md's interpreter-binding rule,
T-1-28) by citing a runnable `grep` a reader could run -- but no such gate existed anywhere in
this tree scoped to Phase 15 until this file. `tests/test_portfolio_phase_governance.py` and
`tests/test_stream_phase_governance.py` and `tests/test_d8_closure_interpreter_binding.py` are
each scoped, by name, to phases 6, 7, 8 and 9; none of their globs reach a `15-*` path.

**Copy-and-scope, not import, not extend.** This file reproduces the detector shape those three
files already use (a regex requiring an argument to follow the `python` token, which is what
distinguishes a real invocation from prose that merely names the interpreter), following the
same discipline D15-03 applies to the git reader and 15-RESEARCH.md Guidance #1 applies to the
mutation harness. It does not import from either governance file, and it does not widen either
file's own phase-scoped glob.

**Why `_bare_python_invocations` takes text, not paths.** Unlike the imported analogs, this
module's detector is driven directly against a string -- both the real files `_scanned_files()`
collects and the synthetic in-memory lines the false-positive control and the deliberate-break
check build. That is what lets both the real scan and the synthetic legs share one function.

**Self-scanning discipline.** `_scanned_files()` globs this phase's own `test_demo0_*.py` files,
which includes this file's own path. Every synthetic offender string this file constructs is
therefore built by concatenating short fragments at test time (the interpreter word split across
two joined literals), never written contiguously with a following command argument -- writing the
interpreter word directly next to a real command's arguments in this file's own source would be
exactly the offender this gate exists to catch, in its own fixture.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

REPO_ROOT = Path(__file__).resolve().parents[1]

_PHASE_FIFTEEN_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "15-authority-resolution-discovery"
)
_TESTS_DIR: Final[Path] = REPO_ROOT / "tests"

_PLAN_GLOB: Final[str] = "15-*-PLAN.md"
_SUMMARY_GLOB: Final[str] = "15-*-SUMMARY.md"
_TEST_GLOB: Final[str] = "test_demo0_*.py"

_EXPECTED_MINIMUM_PLAN_COUNT: Final[int] = 9

# A `python`/`python3`/`python3.12` token, optionally `.exe`-suffixed, that is NOT part of a
# longer identifier (`python_files`, `bare_python`) -- enforced by the negative lookbehind for a
# preceding word character or dot.
_INTERPRETER_TOKEN: Final[re.Pattern[str]] = re.compile(
    r"(?<![\w.])python(?:3(?:\.\d+)?)?(?:\.exe)?\b"
)

# The token is "bound" -- and therefore not an offender -- when it is immediately preceded by a
# `Scripts/` or `Scripts\` segment, however that segment itself is reached (`./.venv/Scripts/`,
# `.venv/Scripts/`, an absolute path, or the Windows backslash spelling).
_BOUND_PREFIX_SUFFIX: Final[re.Pattern[str]] = re.compile(r"[Ss]cripts[/\\]\Z")

# What must follow the token (after whitespace) for it to read as a command rather than prose
# naming the interpreter: `-m`, `-c`, or a path-shaped argument (contains a path separator or
# ends `.py`).
_ARGUMENT_SHAPE: Final[re.Pattern[str]] = re.compile(r"^(?:-m\b|-c\b|\S*[/\\]\S+|\S+\.py\b)")


def _scanned_files() -> tuple[Path, ...]:
    """This phase's own `15-*-PLAN.md` and `15-*-SUMMARY.md` documents, plus every
    `tests/test_demo0_*.py` file (including this one)."""
    plans = sorted(_PHASE_FIFTEEN_DIR.glob(_PLAN_GLOB))
    summaries = sorted(_PHASE_FIFTEEN_DIR.glob(_SUMMARY_GLOB))
    demo0_tests = sorted(_TESTS_DIR.glob(_TEST_GLOB))
    files = tuple(plans + summaries + demo0_tests)
    assert files, "phase fifteen scan surface derivation found nothing -- vacuous derivation"
    return files


def _bare_python_invocations(text: str) -> tuple[tuple[int, str], ...]:
    """Every line in `text` carrying an interpreter invocation not spelled
    `./.venv/Scripts/python.exe` (or an equivalent `Scripts/`-bound form).

    Returns `(line_number, line)` pairs, 1-indexed to match an editor's own line numbering.
    """
    offenders: list[tuple[int, str]] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in _INTERPRETER_TOKEN.finditer(line):
            prefix = line[: match.start()]
            if _BOUND_PREFIX_SUFFIX.search(prefix):
                continue  # bound: immediately preceded by Scripts/ or Scripts\

            rest = line[match.end() :]
            argument_match = re.match(r"\s+(\S.*)$", rest)
            if argument_match is None:
                continue  # nothing follows the token -- prose naming the interpreter, not a call

            argument = argument_match.group(1)
            if not _ARGUMENT_SHAPE.match(argument):
                continue  # followed by whitespace but not by a command-shaped argument

            offenders.append((lineno, line))
            break  # one offender per line is enough to report it
    return tuple(offenders)


# ---- The gate ------------------------------------------------------------------------------


def test_no_phase_fifteen_plan_invokes_a_bare_python() -> None:
    """T-15-18's enforcing check, named by every `T-15-18` threat row in plans `15-01`
    through `15-06`: no scanned Phase 15 document instructs a reader to run an unbound
    interpreter -- the T-1-28 sibling-worktree shadowing hazard CLAUDE.md's own
    § Environment invariants documents."""
    files = _scanned_files()
    offenders: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        for lineno, line in _bare_python_invocations(text):
            offenders.append(f"{path.name}:{lineno}: {line}")

    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(offenders)


def test_every_phase_fifteen_plan_is_reached_by_the_scanner() -> None:
    """The scan surface is non-empty and non-vacuous, derived independently of
    `_scanned_files()`'s own return value -- a scanner whose glob silently stopped matching
    would otherwise pass the test above over nothing (T-15-57)."""
    scanned = set(_scanned_files())

    independent_plans = set(_PHASE_FIFTEEN_DIR.glob(_PLAN_GLOB))
    assert len(independent_plans) >= _EXPECTED_MINIMUM_PLAN_COUNT, (
        f"expected at least {_EXPECTED_MINIMUM_PLAN_COUNT} {_PLAN_GLOB} documents under "
        f"{_PHASE_FIFTEEN_DIR}, found {len(independent_plans)}: "
        f"{sorted(p.name for p in independent_plans)}"
    )
    missing_plans = independent_plans - scanned
    assert not missing_plans, (
        f"plan files not reached by the scanner: {sorted(p.name for p in missing_plans)}"
    )

    independent_tests = set(_TESTS_DIR.glob(_TEST_GLOB))
    assert independent_tests, f"{_TEST_GLOB} derivation under {_TESTS_DIR} found nothing"
    missing_tests = independent_tests - scanned
    assert not missing_tests, (
        f"test_demo0_*.py files not reached by the scanner: "
        f"{sorted(p.name for p in missing_tests)}"
    )


def test_prose_naming_the_interpreter_is_not_read_as_an_invocation() -> None:
    """The false-positive control: driving `_bare_python_invocations` over synthetic in-test
    strings, both directions. Every offending string is assembled by concatenation so this
    file's own source never carries a literal bare-interpreter invocation -- see the module
    docstring's "Self-scanning discipline" paragraph."""
    prose_line = "never use bare `python` `"
    assert _bare_python_invocations(prose_line) == ()

    bare_token = "py" + "thon"
    offending_line = bare_token + " -m pytest tests/"
    offenders = _bare_python_invocations(offending_line)
    assert len(offenders) == 1, f"expected exactly one offender, got: {offenders}"
    assert offenders[0] == (1, offending_line)

    bound_line = "./.venv/Scripts/" + bare_token + ".exe -m pytest tests/"
    assert _bare_python_invocations(bound_line) == ()

    identifier_line = "_bare_" + bare_token + "_pattern = re.compile(...)"
    assert _bare_python_invocations(identifier_line) == ()


def test_the_venv_interpreter_is_the_one_actually_spelled_in_every_scanned_command() -> None:
    """A file could avoid `_bare_python_invocations` entirely by writing no interpreter at all
    (e.g. a fenced code block whose command line was silently dropped) -- this leg catches that
    by requiring every `-m pytest`-carrying line that names an interpreter token at all to also
    spell the bound interpreter. Scoped to lines carrying an interpreter token (rather than every
    line containing the bare substring `-m pytest`) so this leg does not misfire on this phase's
    own plan prose, which quotes `-m pytest tests/` as an example argument string with no
    interpreter token on the same line at all -- a different condition from the one this leg
    checks."""
    files = _scanned_files()
    unbound: list[str] = []
    for path in files:
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if not _INTERPRETER_TOKEN.search(line):
                continue
            if "-m pytest" not in line:
                continue
            if ".venv/Scripts/python.exe" in line or ".venv\\Scripts\\python.exe" in line:
                continue
            unbound.append(f"{path.name}:{lineno}: {line}")

    assert not unbound, (
        "line(s) invoking `-m pytest` without the bound interpreter spelled on the same line:\n"
        + "\n".join(unbound)
    )
