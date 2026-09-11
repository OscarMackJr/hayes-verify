"""T-15-18: the interpreter-binding gate over Phase 15's own plans, summaries and test files.

**Scope, stated exactly (OF-4).** `_scanned_files()` reaches every `15-*-PLAN.md`, every
`15-*-SUMMARY.md`, and every `tests/test_demo0_*.py` file under this phase's own directory and
this repository's `tests/` directory respectively -- including this file's own path, and
including every gap-closure plan and summary written after the original nine waves.

Plans `15-01` through `15-06` each mitigated T-15-18 (CLAUDE.md's interpreter-binding rule,
T-1-28) by citing a runnable `grep` a reader could run -- but no such gate existed anywhere in
this tree scoped to Phase 15 until this file. `tests/test_portfolio_phase_governance.py` and
`tests/test_stream_phase_governance.py` and `tests/test_d8_closure_interpreter_binding.py` are
each scoped, by name, to phases 6, 7, 8 and 9; none of their globs reach a `15-*` path.

**Copy-and-scope, not import, not extend.** This file reproduces the detector shape those three
files already use (a regex requiring an argument to follow the interpreter token, which is what
distinguishes a real invocation from prose that merely names the interpreter), following the
same discipline D15-03 applies to the git reader and 15-RESEARCH.md Guidance #1 applies to the
mutation harness. It does not import from either governance file, and it does not widen either
file's own phase-scoped glob.

**Why `_bare_python_invocations` takes text, not paths.** Unlike the imported analogs, this
module's detector is driven directly against a string -- both the real files `_scanned_files()`
collects and the synthetic in-memory lines the false-positive control and the deliberate-break
check build. That is what lets both the real scan and the synthetic legs share one function.

**What the detector catches, in words (WR-12, and GC-WR-08's residual of it).** Beyond the bare
interpreter word next to a module or script argument, the detector also catches: the short
launcher word on its own, either with a module flag or with a version-select flag ahead of a
script path; the interpreter word preceded by an unbuffered-output or isolation-mode flag ahead of
its own argument; and any of those forms reached through a path that is NOT the repository-relative
`.venv/Scripts/` segment -- an absolute system install, or (the T-1-28 hazard itself) a sibling
worktree's own venv. GC-WR-08 widens this further: the interpreter word and its launcher are now
matched in any letter case, and the windowless suffix of the interpreter word is caught alongside
the plain form; the test-runner console script itself, or the uv wrapper launching it, is caught
when either opens a command as its first word (resolving through `PATH`, which is the T-1-28
hazard directly); and a relative `.venv/Scripts/` interpreter is no longer treated as bound when an
earlier directory change shares its line, since that changes which venv the relative path actually
reaches. It still accepts every spelling of the repository-relative interpreter Phase 15's own
documents use, including inside `<automated>` tags and backticks and the backslash spelling, still
accepts the runner console script's name reached only through the interpreter's own module flag,
and still ignores prose that only names the interpreter, the launcher, or the runner with no
command-shaped argument after it.

**GC2-WR-04 widens the runner rule further.** The runner console script's own name is now matched
in any letter case, alongside its legacy dotted-alias spelling and the uv/poetry/pdm/hatch/pipx
wrapper words that can launch it. A command opening it may now also start at a Markdown list-item
marker (a dash, star, plus, or a digit-and-dot, each at the true start of a physical line), an
opening subshell parenthesis, a dollar-parenthesis command substitution, a double-bar chain, or a
single ampersand call operator, in addition to every start the rule already recognised. The
argument that follows it may now also be a directory token ending in its own path separator, or a
node-id token carrying a double colon, alongside the flag and `.py`-suffixed shapes already
recognised.

**GC2-WR-04 also widens directory-change unbinding and tightens the soft-wrap guard.** A relative
`.venv/Scripts/` interpreter is unbound after any of several directory-change spellings sharing
its line, in any letter case -- a parenthesised opening, `pushd`, `chdir`, `Set-Location`,
`Push-Location`, and the short `sl` alias, not only the lowercase `cd` word alone. The soft-wrap
guard that exempts a line-start runner after a previous line's trailing module flag now honours
that exemption only when the module flag itself follows a bound interpreter token, with at most
leading option flags between them -- a trailing module flag belonging to any other command, such
as a version-control commit's own message flag, no longer exempts the line that follows it.

**Self-scanning discipline.** `_scanned_files()` globs this phase's own `test_demo0_*.py` files,
which includes this file's own path. Every synthetic offender string this file constructs is
therefore built by concatenating short fragments at test time (the interpreter word, the launcher
word, the runner console script's name, and the wrapper that launches it are each split across two
joined literals), never written contiguously with a following command argument -- writing any of
those words directly next to a real command's arguments in this file's own source would be exactly
the offender this gate exists to catch, in its own fixture. This paragraph itself paraphrases the
offending shapes rather than quoting them contiguously, for the same reason.

**Six pinned historical lines (GC-WR-08, developer ruling 2026-09-10, second entry; STATE.md §
Decisions).** Widening the bare-runner rule exposed six already-committed lines, across five
`15-*-SUMMARY.md` documents this file's own scanning tests may never edit, that read as the
runner console script bare -- historical records of verification runs those plans already
completed, not live instructions. Rather than editing history or weakening the rule, the ruling
pins each line by exact (document name, line number, sha256 of that physical line's text)
triple in `_PINNED_HISTORICAL_RUNNER_LINES` -- the same accept-and-pin shape Phase 12's Q12-A
ruling used for its own nine irreducible marker lines. Only a hit whose triple is an exact
member is exempted; the rule stays full-strength everywhere else, including every other line in
those same five documents. A pinned line that changes, moves, or is deleted un-pins itself (its
hash no longer matches), and a pin whose line stops being an offender is caught as vacuous by
this module's own dedicated test -- so the pin can never silently widen into a blanket exemption.
"""

from __future__ import annotations

import hashlib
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

# GC-WR-08 scope (T-15-373): every phase document, not only plans and summaries -- this is what
# `_scanned_files()` widens to reach in Task 2, so executors recording commands in documents like
# `15-VALIDATION.md` or this plan's own `15-GAP-RED-OBSERVATIONS.md` are guarded too.
_DOCUMENT_GLOB: Final[str] = "15-*.md"

# The only two documents exempted from the widened scan by name -- both quote offenders by
# design (past review findings) rather than instructing a reader to run anything. Pinned to
# exactly these two names by `test_every_phase_fifteen_document_is_reached_by_the_scanner`, so
# widening this set to hide a future hit would itself fail that test.
_REVIEW_DOCUMENTS_QUOTING_OFFENDERS: Final[frozenset[str]] = frozenset(
    {"15-REVIEW.md", "15-REVIEW-GAPCLOSURE.md"}
)

_EXPECTED_MINIMUM_PLAN_COUNT: Final[int] = 9

# A `python`/`python3`/`python3.12`/`pythonw` interpreter token, or the `py` launcher, optionally
# `.exe`-suffixed, that is NOT part of a longer identifier (`python_files`, `bare_python`) --
# enforced by the negative lookbehind for a preceding word character or dot. Widened for WR-12
# (T-15-184) to also catch the `py` launcher, which the prior pattern missed entirely. Widened
# again for GC-WR-08 (T-15-371): compiled case-insensitively, since Windows resolves the
# interpreter name case-insensitively too, and the alternation now also admits the windowless
# suffix -- the prior pattern's `\b` failed to separate the plain word from that suffix, since
# both are word characters.
_INTERPRETER_TOKEN: Final[re.Pattern[str]] = re.compile(
    r"(?<![\w.])(?:python(?:w|3(?:\.\d+)?)?|py)(?:\.exe)?\b",
    re.IGNORECASE,
)

# The token is "bound" -- and therefore not an offender -- ONLY when the text immediately before
# it is the repository-relative `.venv/Scripts/` or `.venv\Scripts\` segment, spelled either bare
# or `./`-/`.\`-prefixed, with nothing else path-shaped ahead of it. Narrowed for WR-12
# (T-15-184/T-15-185): the prior rule bound ANY `Scripts/`-prefixed interpreter, including a
# sibling worktree's own venv (`../hayes-aa4-runtime-promotion/.venv/Scripts/...`) and an
# unrelated system install (`C:/Python312/Scripts/...`) -- exactly the T-1-28 hazard this gate
# exists to catch. The character class excluding `[^\w./\\-]` before an optional `./`/`.\` is
# what refuses a preceding path segment (`../x/.venv/Scripts/` and `../.venv/Scripts/` both stay
# unbound), while still accepting a line start, a backtick, a quote, whitespace, or `<` as
# whatever comes before the repository-relative form.
_BOUND_PREFIX: Final[re.Pattern[str]] = re.compile(
    r"(?:^|[^\w./\\-])(?:\.[/\\])?\.venv[/\\][Ss]cripts[/\\]\Z"
)

# What must follow the token (after whitespace) for it to read as a command rather than prose
# naming the interpreter: any number of leading option flags (`-X`/`-W`, which each consume a
# following value, or any other short `-x` flag), then `-m`, `-c`, or a path-shaped argument
# (contains a path separator or ends `.py`). Widened for WR-12 (T-15-184): the prior pattern
# admitted no leading option flags at all, so an unbuffered-output flag ahead of the module flag,
# or an isolation flag ahead of a script path, both read as prose rather than as invocations.
_ARGUMENT_SHAPE: Final[re.Pattern[str]] = re.compile(
    r"^(?:-[XW]\s+\S+\s+|-[\w.]+\s+)*(?:-m\b|-c\b|\S*[/\\]\S+|\S+\.py\b)"
)

# GC-WR-08 (T-15-371): the test-runner console script itself, split into fragments so this
# file's own source never carries the word contiguously next to a command argument (see the
# module docstring's "Self-scanning discipline" paragraph), and the wrapper that can launch it.
_RUNNER_WORD: Final[str] = "py" + "test"
_UV_WORD: Final[str] = "u" + "v"

# GC2-WR-04: the legacy dotted-alias spelling of the runner, and the uv tool-runner word, split
# into fragments for the same reason.
_DOTTED_RUNNER_ALIAS: Final[str] = "py" + "." + "test"
_UV_TOOL_RUNNER_WORD: Final[str] = _UV_WORD + "x"

# Where a command can start, for the bare-runner rule below: the line start, right after a
# backtick or an `<automated>` tag, right after a shell prompt's `$ `, or right after a chained
# command's `&&`, `;` or `|`. GC2-WR-04 widens this further: a Markdown list-item marker (a dash,
# star, plus, or digits-and-dot, with optional leading indentation) only at the true start of a
# physical line, an opening subshell parenthesis, a dollar-parenthesis command substitution, a
# double-bar chain (checked ahead of the single bar so both characters are consumed together), or
# a single ampersand call operator followed by whitespace. The runner reached through the
# interpreter's own module flag is never preceded by any of these, so it is never matched by this
# rule.
_COMMAND_START: Final[re.Pattern[str]] = re.compile(
    r"(?:\A\s*(?:[-*+]|\d+\.)\s+|\A|`|<automated>|\$\(|\$ |&&|\|\||;|\||\(|&\s)\s*"
)

# The runner console script's name -- or its legacy dotted-alias spelling -- optionally
# `.exe`-suffixed, optionally reached through a tool-runner wrapper (uv's own `run` subcommand,
# its `uvx` shortcut, or the poetry/pdm/hatch/pipx `run` subcommands), as the first word of a
# command (see `_COMMAND_START`). GC2-WR-04: compiled case-insensitively, for the same reason
# `_INTERPRETER_TOKEN` is (Windows resolves a console script name case-insensitively too).
_WRAPPER_PREFIX: Final[str] = (
    rf"{_UV_WORD}\s+run|{_UV_TOOL_RUNNER_WORD}|poetry\s+run|pdm\s+run|hatch\s+run|pipx\s+run"
)
_RUNNER_INVOCATION: Final[re.Pattern[str]] = re.compile(
    rf"(?:(?:{_WRAPPER_PREFIX})\s+)?(?:{re.escape(_DOTTED_RUNNER_ALIAS)}|{_RUNNER_WORD})"
    rf"(?:\.exe)?(?=\s)",
    re.IGNORECASE,
)

# What must follow the runner word (after whitespace) for it to read as a command rather than
# prose naming the runner: a single flag, a token carrying a path separator (GC2-WR-04: including
# one with nothing after the separator, e.g. a bare directory argument), a token ending `.py`, or
# a node-id token carrying a double colon (GC2-WR-04).
_RUNNER_ARGUMENT_SHAPE: Final[re.Pattern[str]] = re.compile(
    r"^(?:-\S+|\S*[/\\]\S*|\S+\.py\b|\S*::\S+)"
)

# GC-WR-08 (T-15-371): an earlier `cd` command sharing the same line as a relative
# `.venv/Scripts/` interpreter invalidates `_BOUND_PREFIX`'s binding -- the relative path then
# reaches whatever directory the `cd` changed into, not this repository's own venv. GC2-WR-04
# widens this further: recognised case-insensitively, with a leading opening-parenthesis class
# added, and the command word widened to an alternation of `cd`, `pushd`, `chdir`, `Set-Location`,
# `Push-Location` and the short `sl` alias -- each still required to be its own command word
# (preceded by a line start, an opening parenthesis, a chain separator, or whitespace), never a
# substring of a longer word.
_DIRECTORY_CHANGE: Final[re.Pattern[str]] = re.compile(
    r"(?:^|[`;&|(]|\s)(?:cd|pushd|chdir|Set-Location|Push-Location|sl)\s+\S",
    re.IGNORECASE,
)

# A line ending in a lone module flag, with nothing after it -- a paragraph in a Markdown
# document soft-wrapped mid-command, where the interpreter and `-m` are the last thing on one
# physical line and the module argument (the runner's own name) continues as the first word of
# the next. Guards the bare-runner rule below against exactly this shape (measured in
# `15-11-PLAN.md`/`15-12-PLAN.md`/`15-13-PLAN.md`): the two physical lines are one already-bound
# logical command, not a fresh unbound one starting mid-paragraph. GC2-WR-04 (T-15-433) tightens
# the guard built on this constant below: it no longer honours every trailing module flag, only
# one that itself follows a bound interpreter token.
_MODULE_FLAG_AT_LINE_END: Final[re.Pattern[str]] = re.compile(r"-m\s*$")


def _previous_line_ends_in_a_bound_module_flag(previous_line: str) -> bool:
    """T-15-433's own predicate (GC2-WR-04): `True` only when all three hold -- `previous_line`
    ends in the module flag; the text before it ends with an `_INTERPRETER_TOKEN` match followed
    only by zero or more option flags, in `_ARGUMENT_SHAPE`'s own option-flag form; and the text
    before that token satisfies `_BOUND_PREFIX` and not `_DIRECTORY_CHANGE`. A trailing module
    flag belonging to any other command -- a version-control commit's own message flag, an
    unbound interpreter's own `-m`, or a bare launcher's own `-m` -- no longer exempts the line
    that follows it."""
    end_match = _MODULE_FLAG_AT_LINE_END.search(previous_line)
    if end_match is None:
        return False

    head = previous_line[: end_match.start()].rstrip()
    last_token_match = None
    for token_match in _INTERPRETER_TOKEN.finditer(head):
        last_token_match = token_match
    if last_token_match is None:
        return False  # no interpreter token at all on this line -- prose, not a bound command

    between = head[last_token_match.end() :]
    if not re.fullmatch(r"(?:\s+(?:-[XW]\s+\S+|-[\w.]+))*\s*", between):
        return False  # something other than option flags sits between the token and `-m`

    prefix = head[: last_token_match.start()]
    return bool(_BOUND_PREFIX.search(prefix)) and not _DIRECTORY_CHANGE.search(prefix)


def _line_has_offending_interpreter(line: str) -> bool:
    """True if `line` carries an interpreter or `py`-launcher invocation not spelled
    `./.venv/Scripts/python.exe` (or an equivalent repository-relative `.venv/Scripts/`-bound
    form) -- or spelled that way but reached after an earlier directory change on the same line
    (GC-WR-08)."""
    for match in _INTERPRETER_TOKEN.finditer(line):
        prefix = line[: match.start()]
        if _BOUND_PREFIX.search(prefix) and not _DIRECTORY_CHANGE.search(prefix):
            continue  # bound: immediately preceded by the repository-relative .venv/Scripts/,
            # with no earlier directory change on the same line invalidating that binding

        rest = line[match.end() :]
        argument_match = re.match(r"\s+(\S.*)$", rest)
        if argument_match is None:
            continue  # nothing follows the token -- prose naming the interpreter, not a call

        argument = argument_match.group(1)
        if not _ARGUMENT_SHAPE.match(argument):
            continue  # followed by whitespace but not by a command-shaped argument

        return True
    return False


def _line_has_offending_runner(line: str, previous_line: str = "") -> bool:
    """True if `line` opens a command with the bare runner console script (optionally reached
    through the uv wrapper) as its first word, resolving through `PATH` -- the T-1-28 hazard
    itself (GC-WR-08). `previous_line` guards the naked line-start case against a soft-wrapped
    continuation of the previous line's own module flag -- GC2-WR-04 tightens this guard to
    honour the exemption only when that trailing module flag itself follows a bound interpreter
    token (see `_previous_line_ends_in_a_bound_module_flag`)."""
    continues_a_wrapped_module_flag = _previous_line_ends_in_a_bound_module_flag(previous_line)
    for start_match in _COMMAND_START.finditer(line):
        if (
            continues_a_wrapped_module_flag
            and start_match.start() == 0
            and start_match.group().strip() == ""
        ):
            continue  # this line's first word continues the previous line's own module flag --
            # one already-bound command soft-wrapped across two physical lines, not a fresh start

        rest = line[start_match.end() :]
        runner_match = _RUNNER_INVOCATION.match(rest)
        if runner_match is None:
            continue  # not the runner (or uv-wrapped runner) as this command's first word

        after = rest[runner_match.end() :]
        argument_match = re.match(r"\s+(\S.*)$", after)
        if argument_match is None:
            continue  # nothing follows the runner word -- prose naming it, not a call

        if not _RUNNER_ARGUMENT_SHAPE.match(argument_match.group(1)):
            continue  # followed by whitespace but not by a command-shaped argument

        return True
    return False


# GC-WR-08, developer ruling 2026-09-10 (second entry; STATE.md § Decisions), same accept-and-pin
# shape as Phase 12's Q12-A ruling: exactly six already-committed lines, across five
# `15-*-SUMMARY.md` documents this file's own scanning tests may never edit, are historical
# records of verification runs those plans already completed -- not live instructions -- and are
# exempted from the bare-runner rule ONLY by this exact (document name, 1-based line number,
# sha256 hex of that physical line's text, no line terminator) triple. Hashes only, never the
# line text itself (self-scanning discipline) -- see `test_the_venv_interpreter_is_the_one...`'s
# sibling, `test_the_pinned_historical_runner_lines_are_exact_and_still_offending`, for the
# non-vacuity proof that every pin here is both exact and still needed.
_PINNED_HISTORICAL_RUNNER_LINES: Final[frozenset[tuple[str, int, str]]] = frozenset(
    {
        (
            "15-01-SUMMARY.md",
            115,
            "444c24e47eaf237d86e140f050a92bfe6b1f0012548d43edf6cafb02576969a6",
        ),
        (
            "15-02-SUMMARY.md",
            175,
            "8ae80b7ef29c872690c96204c8985e5c1924e574a07bb3f8e2bdb56d50462c98",
        ),
        (
            "15-03-SUMMARY.md",
            165,
            "f1f2ace1afd5a25dfff49a94b7568868f543a3c46e74badea388eb28f40f7bc5",
        ),
        (
            "15-06-SUMMARY.md",
            248,
            "40ec2c179adbd62d43c08a0e8e621167f4225906db8b26280b167fce53f68dac",
        ),
        (
            "15-06-SUMMARY.md",
            257,
            "ce370ac381da0cbc7e5fcfcf13dfd475140c16f1914a80e93513bbcbcec8288a",
        ),
        (
            "15-11-SUMMARY.md",
            229,
            "8cc70a0d8006a00cc395f72defd9a4de3cccb66013be582c16cf44db2b0ababa",
        ),
    }
)


def _is_pinned_historical_runner_line(name: str, lineno: int, line: str) -> bool:
    """True only when (`name`, `lineno`, sha256-of-`line`) is an exact member of
    `_PINNED_HISTORICAL_RUNNER_LINES`. A changed or moved line -- even a single character, even a
    shift of one line number -- is not pinned and still reports as an offender."""
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    return (name, lineno, digest) in _PINNED_HISTORICAL_RUNNER_LINES


def _scanned_files() -> tuple[Path, ...]:
    """Every `15-*.md` document under this phase's own directory -- not only plans and
    summaries -- except exactly the two review documents in
    `_REVIEW_DOCUMENTS_QUOTING_OFFENDERS`, plus every `tests/test_demo0_*.py` file (including
    this one). Widened for GC-WR-08 scope (T-15-373) from the prior plans-and-summaries-only
    surface."""
    documents = sorted(
        path
        for path in _PHASE_FIFTEEN_DIR.glob(_DOCUMENT_GLOB)
        if path.name not in _REVIEW_DOCUMENTS_QUOTING_OFFENDERS
    )
    demo0_tests = sorted(_TESTS_DIR.glob(_TEST_GLOB))
    files = tuple(documents + demo0_tests)
    assert files, "phase fifteen scan surface derivation found nothing -- vacuous derivation"
    return files


def _is_plan_or_summary(path: Path) -> bool:
    """True for `15-*-PLAN.md` and `15-*-SUMMARY.md` documents -- the two document classes that
    keep full-strength scanning (TEST-03), fenced blocks included, under `_scannable_text`."""
    return path.match(_PLAN_GLOB) or path.match(_SUMMARY_GLOB)


_FENCE_DELIMITER: Final[re.Pattern[str]] = re.compile(r"^(?:```|~~~)")


def _scannable_text(path: Path) -> str:
    """The text `_bare_python_invocations` should scan for `path` (GC-WR-08 scope). Plans,
    summaries, and `.py` test files are scanned in full -- their history must stay unbound-free
    without exception (TEST-03), and a `.py` file has no Markdown fencing to speak of. Every
    other phase document has its fenced transcript blocks (delimited by ``` or ~~~) blanked --
    line numbers preserved -- before scanning, since those blocks quote commands an executor
    already ran rather than instructing a fresh one to run anything."""
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".py" or _is_plan_or_summary(path):
        return text

    fenced = False
    kept_lines: list[str] = []
    for line in text.splitlines():
        if _FENCE_DELIMITER.match(line.strip()):
            fenced = not fenced
            kept_lines.append("")
            continue
        kept_lines.append("" if fenced else line)
    return "\n".join(kept_lines)


def _bare_python_invocations(text: str) -> tuple[tuple[int, str], ...]:
    """Every line in `text` carrying an interpreter or `py`-launcher invocation not spelled
    `./.venv/Scripts/python.exe` (or an equivalent repository-relative `.venv/Scripts/`-bound
    form), OR opening a command with the bare runner console script -- optionally reached
    through the uv wrapper -- as its first word (GC-WR-08).

    Returns `(line_number, line)` pairs, 1-indexed to match an editor's own line numbering.
    """
    offenders: list[tuple[int, str]] = []
    previous_line = ""
    for lineno, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            offenders.append((lineno, line))
        previous_line = line
    return tuple(offenders)


# ---- The gate ------------------------------------------------------------------------------


def test_no_phase_fifteen_plan_invokes_a_bare_python() -> None:
    """T-15-18's enforcing check, named by every `T-15-18` threat row in plans `15-01`
    through `15-06`: no scanned Phase 15 document -- every `15-*-PLAN.md`, every
    `15-*-SUMMARY.md`, and every `tests/test_demo0_*.py` file -- instructs a reader to run an
    unbound interpreter or launcher, in any of the forms this module docstring's "What the
    detector catches" paragraph describes, on a path other than the repository-relative
    `.venv/Scripts/` interpreter -- the T-1-28 sibling-worktree shadowing hazard CLAUDE.md's own
    § Environment invariants documents (WR-12). Exactly the six pinned historical lines this
    module docstring's "Six pinned historical lines" paragraph names are exempted, by exact
    (document, line, hash) match only -- every other hit anywhere still fails this test."""
    files = _scanned_files()
    offenders: list[str] = []
    for path in files:
        text = _scannable_text(path)
        for lineno, line in _bare_python_invocations(text):
            if _is_pinned_historical_runner_line(path.name, lineno, line):
                continue
            offenders.append(f"{path.name}:{lineno}: {line}")

    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(offenders)


def test_the_pinned_historical_runner_lines_are_exact_and_still_offending() -> None:
    """GC-WR-08's exactly-six pin (developer ruling 2026-09-10, second entry; STATE.md §
    Decisions; same accept-and-pin shape as Phase 12's Q12-A ruling): the five `15-*-SUMMARY.md`
    documents this file's own scanning tests may never edit stay byte-unchanged, and this test is
    the pin's own non-vacuity proof instead. For each of the exactly six pinned entries: the
    named document exists; the named line still exists; that line's current sha256 still equals
    the pinned hash (a changed, moved, or deleted line un-pins itself and reverts to failing the
    scanning test above); and the line still actually reads as an offender under the widened
    detector (a pin that stopped being needed would be dead weight hiding a future rule
    regression, rather than a record of a real historical exemption)."""
    assert len(_PINNED_HISTORICAL_RUNNER_LINES) == 6, (
        f"expected exactly six pinned historical lines, found "
        f"{len(_PINNED_HISTORICAL_RUNNER_LINES)}: {sorted(_PINNED_HISTORICAL_RUNNER_LINES)}"
    )

    for name, lineno, expected_digest in sorted(_PINNED_HISTORICAL_RUNNER_LINES):
        path = _PHASE_FIFTEEN_DIR / name
        assert path.is_file(), f"pinned document does not exist: {name}"

        lines = path.read_text(encoding="utf-8").splitlines()
        assert lineno <= len(lines), f"{name} no longer has {lineno} lines"

        line = lines[lineno - 1]
        actual_digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
        assert actual_digest == expected_digest, (
            f"{name}:{lineno} no longer hashes to its pinned value -- the line changed or moved"
        )

        offenders = _bare_python_invocations(line)
        assert offenders, f"{name}:{lineno} is pinned but is no longer flagged -- vacuous pin"


def test_every_phase_fifteen_plan_is_reached_by_the_scanner() -> None:
    """The scan surface is non-empty and non-vacuous, derived independently of
    `_scanned_files()`'s own return value -- a scanner whose glob silently stopped matching
    would otherwise pass the test above over nothing (T-15-57). Strengthened for WR-12 / OF-4
    (T-15-186): the summaries leg is now independent of the plans and tests legs above, rather
    than folded silently into `_scanned_files()`'s own combined return -- a scanner that dropped
    `_SUMMARY_GLOB` from its own glob list would previously have passed this function with the
    tests and plans legs alone covering for it."""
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

    independent_summaries = set(_PHASE_FIFTEEN_DIR.glob(_SUMMARY_GLOB))
    assert independent_summaries, (
        f"{_SUMMARY_GLOB} derivation under {_PHASE_FIFTEEN_DIR} found nothing"
    )
    missing_summaries = independent_summaries - scanned
    assert not missing_summaries, (
        f"summary files not reached by the scanner: {sorted(p.name for p in missing_summaries)}"
    )

    independent_tests = set(_TESTS_DIR.glob(_TEST_GLOB))
    assert independent_tests, f"{_TEST_GLOB} derivation under {_TESTS_DIR} found nothing"
    missing_tests = independent_tests - scanned
    assert not missing_tests, (
        f"test_demo0_*.py files not reached by the scanner: "
        f"{sorted(p.name for p in missing_tests)}"
    )


def test_every_phase_fifteen_document_is_reached_by_the_scanner() -> None:
    """T-15-373's enforcing check (GC-WR-08 scope): every `15-*.md` document under this phase's
    own directory -- not only plans and summaries -- is reached by `_scanned_files()`, except
    exactly the two review documents that quote offenders by design. The exemption constant is
    pinned to exactly that two-name set, so widening it to hide a future hit would itself fail
    here. RED on current code: `_scanned_files()` reaches only plans, summaries and test files, so
    every other phase document -- including this plan's own RED-observations record and the
    validation and pattern documents executors write commands into -- is unreached."""
    assert _REVIEW_DOCUMENTS_QUOTING_OFFENDERS == frozenset(
        {"15-REVIEW.md", "15-REVIEW-GAPCLOSURE.md"}
    )

    scanned = {p.name for p in _scanned_files()}
    all_documents = {p.name for p in _PHASE_FIFTEEN_DIR.glob(_DOCUMENT_GLOB)}
    assert all_documents, f"{_DOCUMENT_GLOB} derivation under {_PHASE_FIFTEEN_DIR} found nothing"

    expected = all_documents - _REVIEW_DOCUMENTS_QUOTING_OFFENDERS
    missing = expected - scanned
    assert not missing, f"phase document(s) not reached by the scanner: {sorted(missing)}"


def test_fence_exemption_never_applies_to_plans_or_summaries(tmp_path) -> None:
    """T-15-374's enforcing check (TEST-03): `_scannable_text`'s fence exemption applies only to
    documents that are NOT plans or summaries -- widening the scan must not weaken the coverage
    those two classes already had. Over synthetic text holding an offending line inside a fenced
    block, a plan-named document still reports it; the identical text under a non-plan,
    non-summary name does not. This exercises a brand-new helper, so its own RED cannot be a
    pre-fix behavioural failure (`_scannable_text` did not exist before Task 2's Step B) -- Step D
    below records the neutralised control instead: with the exemption applied regardless of
    document class, the plan-named leg here fails."""
    interpreter = "py" + "thon"
    fenced_text = (
        "prose before\n```\n" + interpreter + " -m pytest tests/\n```\nprose after\n"
    )

    plan_path = tmp_path / "15-99-PLAN.md"
    plan_path.write_text(fenced_text, encoding="utf-8")
    plan_offenders = _bare_python_invocations(_scannable_text(plan_path))
    assert plan_offenders, "a fenced offender inside a plan document must still be reported"

    notes_path = tmp_path / "15-99-NOTES.md"
    notes_path.write_text(fenced_text, encoding="utf-8")
    notes_offenders = _bare_python_invocations(_scannable_text(notes_path))
    assert notes_offenders == (), (
        "a fenced offender inside a non-plan, non-summary document must be exempt"
    )


def test_the_detector_flags_option_flags_the_py_launcher_and_foreign_interpreters() -> None:
    """T-15-184's enforcing check (WR-12): the reviewer's own seven measured unflagged forms.
    Each offender is built by joining short fragments at test time -- the interpreter word and
    the launcher word are each split across two literals -- so this file's own source never
    carries a contiguous unbound invocation of its own (see the module docstring's
    "Self-scanning discipline" paragraph). RED on current code: none of these seven is flagged."""
    interpreter = "py" + "thon"
    launcher = "p" + "y"

    offending_lines = (
        interpreter + " -u -m pytest tests/",
        launcher + " -m pytest tests/",
        launcher + " -3 scripts/x.py",
        interpreter + " -X utf8 scripts/x.py",
        "../hayes-aa4-runtime-promotion/.venv/Scripts/" + interpreter + ".exe -m pytest tests/",
        "C:/Python312/Scripts/" + interpreter + " -m pytest",
        "../.venv/Scripts/" + interpreter + ".exe -m x",
    )
    for line in offending_lines:
        offenders = _bare_python_invocations(line)
        assert offenders, f"expected an offender for: {line!r}"


def test_the_detector_binds_only_the_repository_relative_venv() -> None:
    """T-15-185's false-positive control (WR-12): the widened detector must still accept every
    spelling of the repository-relative `./.venv/Scripts/...` interpreter Phase 15's own
    documents use -- including inside `<automated>` tags and backticks, and the backslash
    spelling -- and must still ignore prose naming the interpreter, and an identifier built from
    the interpreter word. This must stay green both before and after the widening in Task 2 Step
    C: it is what proves the widened rules add no false positive on the immutable historical
    surface."""
    interpreter = "py" + "thon"
    launcher = "p" + "y"

    bound_lines = (
        "<automated>./.venv/Scripts/" + interpreter + ".exe -m pytest -q",
        "run `./.venv/Scripts/" + interpreter + ".exe -m pytest`",
        ".venv/Scripts/" + interpreter + ".exe -c 'x'",
        ".\\.venv\\Scripts\\" + interpreter + ".exe -m pytest",
        "never invoke `" + interpreter + "` bare",
        "the " + launcher + " launcher token",
        "copy.py and pytest",
        "_bare_" + interpreter + "_pattern = re.compile(...)",
    )
    for line in bound_lines:
        offenders = _bare_python_invocations(line)
        assert offenders == (), f"unexpected offender for: {line!r}: {offenders}"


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


def test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes() -> None:
    """T-15-371's enforcing check (GC-WR-08, residual of WR-12; GC2-WR-04 extends this further,
    Task 1 and Task 2). Each offender is built by joining short fragments at test time -- the
    interpreter word, the runner console script's name, its legacy dotted-alias spelling, and the
    wrapper words that launch it are each split across joined literals -- so this file's own
    source never carries a contiguous unbound invocation of its own (see the module docstring's
    "Self-scanning discipline" paragraph). RED on current code: none of these is flagged."""
    interpreter = "py" + "thon"
    runner = "py" + "test"
    wrapper = "u" + "v"
    dotted_alias = "py" + "." + "test"
    sibling = "../hayes-aa4-runtime-promotion"

    offending_lines = (
        interpreter.capitalize() + " -m " + runner + " tests/",
        interpreter.upper() + ".EXE -m " + runner + " tests/",
        interpreter + "w -m " + runner + " tests/",
        interpreter + "w.exe scripts/x.py",
        runner + " tests/test_demo0_git_reader.py",
        "`" + runner + " tests/test_demo0_git_reader.py`",
        "<automated>" + runner + " tests/x.py</automated>",
        wrapper + " run " + runner + " tests/test_demo0_git_reader.py",
        "cd ../hayes-aa4-runtime-promotion && .venv/Scripts/" + interpreter + ".exe -m " + runner,
        # GC2-WR-04 Task 1 -- case variants, the dotted alias, and the wrapper words.
        runner.upper() + " tests/x.py",
        runner.capitalize() + " -q tests/",
        dotted_alias + " tests/x.py",
        wrapper + "x " + runner + " tests/",
        "poetry run " + runner + " tests/",
        wrapper + " run " + runner + " tests/",
        # GC2-WR-04 Task 1 -- list-item, subshell, command-substitution, double-bar and
        # call-operator command starts.
        "- " + runner + " tests/x.py",
        "* " + runner + " -q",
        "+ " + runner + " -q",
        "1. " + runner + " -q",
        "  10. " + runner + " -q",
        "(" + runner + " -q",
        "$(" + runner + " -q",
        "a || " + runner + " -q",
        "& " + runner + " tests/x.py",
        # GC2-WR-04 Task 1 -- a node-id argument (a file path, a double colon, a test name).
        runner + " tests/x.py::test_a",
        # GC2-WR-04 Task 1 -- a node-id argument with no path separator or `.py` suffix at all,
        # isolating the double-colon argument-shape widening from the separator-shape one above.
        runner + " governance::test_case",
        # GC2-WR-04 Task 2 -- directory-change spellings sharing a line with the relative venv
        # interpreter, invalidating its binding: a parenthesised cd, pushd, Set-Location,
        # Push-Location, an upper-cased cd, and chdir.
        "(cd " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner + ")",
        "pushd " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner,
        "Set-Location " + sibling + "; .venv/Scripts/" + interpreter + ".exe -m " + runner,
        "Push-Location " + sibling + "; .venv/Scripts/" + interpreter + ".exe -m " + runner,
        "CD " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner,
        "chdir " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner,
    )
    for line in offending_lines:
        offenders = _bare_python_invocations(line)
        assert offenders, f"expected an offender for: {line!r}"


def test_the_detector_still_ignores_prose_and_the_bound_runner() -> None:
    """T-15-372's false-positive control (GC-WR-08; GC2-WR-04 extends this further, Task 1): the
    widened detector must still accept the bound interpreter followed by the module flag and the
    runner console script's name (which is never a first word there), must still ignore the
    runner's name used in prose with no command-shaped argument after it, and must still leave
    `pyproject.toml` and a version number following the interpreter word alone. Every offending
    fragment is joined at test time -- see the module docstring's "Self-scanning discipline"
    paragraph -- and this must stay green both before and after the widening in Task 1 Step B."""
    interpreter = "py" + "thon"
    runner = "py" + "test"

    bound_lines = (
        "./.venv/Scripts/" + interpreter + ".exe -m " + runner + " tests/",
        "one " + runner + " process at a time, the fixed basetemp",
        runner + " is the name of the runner console script",
        "`pyproject.toml`",
        interpreter.capitalize() + " 3.12",
        # GC2-WR-04 Task 1 -- new false-positive legs.
        "- " + runner + " run",
        "1. Run the whole governance file",
        "`" + runner + "` word",
        "the & " + runner + " word",
        "the slow tests/ directory takes a while",
    )
    for line in bound_lines:
        offenders = _bare_python_invocations(line)
        assert offenders == (), f"unexpected offender for: {line!r}: {offenders}"


def test_the_soft_wrap_guard_honours_only_a_bound_module_flag() -> None:
    """T-15-433's enforcing check (GC2-WR-04): the soft-wrap guard that exempts a line-start
    runner after a previous line's trailing module flag now honours that exemption only when the
    module flag itself follows a bound interpreter token, with at most leading option flags
    between them. Each case is a two-line text, fragment-joined -- see the module docstring's
    "Self-scanning discipline" paragraph. RED on current code for legs (a)-(d): the old guard
    exempts any line ending in a module flag, whatever precedes it."""
    interpreter = "py" + "thon"
    runner = "py" + "test"
    launcher = "p" + "y"
    sibling = "../hayes-aa4-runtime-promotion"

    # (a) Prose ending with a commit command's own message flag, then a runner line. Flagged on
    # line 2 only -- line 1 carries no interpreter token at all. RED on current code: exempt.
    leg_a = "Record the change with git commit -m\n" + runner + " tests/x.py"
    offenders_a = {n for n, _ in _bare_python_invocations(leg_a)}
    assert offenders_a == {2}, f"leg (a): expected line 2 only, got {offenders_a}"

    # (b) A sibling worktree's venv interpreter ending in the module flag, then a runner line.
    # Flagged on both lines -- the interpreter is unbound (T-1-28); the guard must not borrow
    # its trailing -m to exempt line 2 either. RED on current code: line 2 exempt.
    leg_b = sibling + "/.venv/Scripts/" + interpreter + ".exe -m\n" + runner + " -q"
    offenders_b = {n for n, _ in _bare_python_invocations(leg_b)}
    assert offenders_b == {1, 2}, f"leg (b): expected both lines, got {offenders_b}"

    # (c) A directory change sharing the line with the relative venv interpreter's own module
    # flag, then a runner line. Flagged on both lines -- the directory change unbinds the
    # relative interpreter (GC-WR-08). RED on current code: line 2 exempt.
    leg_c = "cd " + sibling + " && ./.venv/Scripts/" + interpreter + ".exe -m\n" + runner + " -q"
    offenders_c = {n for n, _ in _bare_python_invocations(leg_c)}
    assert offenders_c == {1, 2}, f"leg (c): expected both lines, got {offenders_c}"

    # (d) A bare launcher word ending in its own module flag, then a runner line. Flagged on
    # both lines -- the bare launcher is unbound (no .venv/Scripts/ prefix at all). RED on
    # current code: line 2 exempt.
    leg_d = launcher + " -m\n" + runner + " -q"
    offenders_d = {n for n, _ in _bare_python_invocations(leg_d)}
    assert offenders_d == {1, 2}, f"leg (d): expected both lines, got {offenders_d}"

    # (e)-(g): the genuinely bound soft-wrap pairs must stay unflagged, both before and after --
    # proving the three historical soft-wrap lines in the 15-11, 15-12 and 15-13 PLANs stay
    # exempt.
    unflagged_pairs = (
        "./.venv/Scripts/" + interpreter + ".exe -m\n" + runner + " -q",
        "./.venv/Scripts/" + interpreter + ".exe -X utf8 -m\n" + runner + " -q",
        ".\\.venv\\Scripts\\" + interpreter + ".exe -m\n" + runner + " -q",
    )
    for pair in unflagged_pairs:
        offenders = _bare_python_invocations(pair)
        assert offenders == (), f"unexpected offender for bound pair: {pair!r}: {offenders}"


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
        for lineno, line in enumerate(_scannable_text(path).splitlines(), start=1):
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
