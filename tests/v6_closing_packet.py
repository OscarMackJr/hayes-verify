"""Phase 46 closing review packet (46-05): quote and derived blocks, read at a commit by code.

Not a test file. The packet is prepared by an agent and rules on nothing. Every passage it quotes
is sliced by code from a committed source, between a start and an end marker that each occur
exactly once, and every list it derives is recomputed from a committed source by a named locator.
Both kinds of block are fenced by marker lines, so that the wording sweeps read only the
agent-prepared text (`scannable_text`). Nothing here paraphrases, shortens or annotates a quote.

`subprocess` is used only to run read-only `git` verbs (`show`, `log`, `diff --quiet`, `ls-tree`)
as argument lists; it is the only process-capable import, and nothing here is network-capable.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import v6_closing_packet as p; print(p.render_review_packet(repository_root=p.REPO_ROOT))"
"""

from __future__ import annotations

import fnmatch
import functools
import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Final, NamedTuple

import demo3_run_request_builder as builder
import v6_closing_gate as g

from hayes_verify import (
    run_service_entry,
    run_service_lifecycle,
    run_service_request,
    run_service_terminal,
)

REPO_ROOT: Final[Path] = g.REPO_ROOT

# The src modules a `py` locator may name, bound by static import; nothing is imported by name.
PY_MODULES: Final[dict[str, object]] = {
    "hayes_verify.run_service_entry": run_service_entry,
    "hayes_verify.run_service_lifecycle": run_service_lifecycle,
    "hayes_verify.run_service_request": run_service_request,
    "hayes_verify.run_service_terminal": run_service_terminal,
}


class QuoteMarkerError(ValueError):
    """A start or end marker that does not occur exactly once, or a source holding a CR."""


class LocatorError(ValueError):
    """A locator that does not parse, or names something it may not read."""


# ---------------------------------------------------------------------------------------------
# Read-only git
# ---------------------------------------------------------------------------------------------


@functools.cache
def _git(root: str, *args: str) -> tuple[int, bytes]:
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", root, *args],
        capture_output=True,
        check=False,
        timeout=120,
    )
    return completed.returncode, completed.stdout


def _git_out(root: Path, *args: str) -> bytes:
    code, out = _git(str(root), *args)
    if code != 0:
        raise OSError(f"git {args[0]} exited {code}")
    return out


def blob_at(root: Path, commit: str, path: str) -> bytes:
    """The bytes of `path` as committed at `commit`."""
    return _git_out(root, "show", f"{commit}:{path}")


def short(commit: str) -> str:
    return commit[:10]


def last_commit(root: Path, path: str) -> str:
    """The last commit touching `path`, full hex."""
    found = _git_out(root, "log", "-1", "--format=%H", "--", path).decode("ascii").strip()
    if not found:
        raise OSError(f"no commit touches {path}")
    return found


def earliest_commit_holding(root: Path, path: str, marker: str) -> str:
    """The earliest commit whose blob of `path` holds `marker` (`git log -S`), full hex."""
    found = _git_out(
        root, "log", f"-S{marker}", "--format=%H", "--reverse", "--", path
    ).decode("ascii").split()
    if not found:
        raise QuoteMarkerError(f"no commit holds {marker!r} in {path}")
    return found[0]


def is_clean(root: Path, path: str) -> bool:
    """True when the working file equals HEAD (`git diff --quiet HEAD -- <path>` exits 0)."""
    return _git(str(root), "diff", "--quiet", "HEAD", "--", path)[0] == 0


def tracked_paths(root: Path, commit: str, prefix: str) -> tuple[str, ...]:
    out = _git_out(root, "ls-tree", "-r", "--name-only", commit, "--", prefix)
    return tuple(out.decode("utf-8").split("\n")[:-1])


# ---------------------------------------------------------------------------------------------
# Quote slicing (the Phase 38 shape, with the CR refusal inside the slicer)
# ---------------------------------------------------------------------------------------------


def _matching(lines: list[str], marker: str) -> list[int]:
    return [index for index, line in enumerate(lines) if line.startswith(marker)]


def slice_quote(source_text: str, start: str, end: str | None) -> str:
    """The lines from the one line starting with `start` up to, not including, the one line
    starting with `end` after it (to the end when `end` is None), trailing blank lines removed.
    A source holding a CR is refused."""
    if "\r" in source_text:
        raise QuoteMarkerError("the source holds a carriage return")
    lines = source_text.split("\n")
    starts = _matching(lines, start)
    if len(starts) != 1:
        raise QuoteMarkerError(f"start marker {start!r} occurs {len(starts)} times")
    first = starts[0]
    stop = len(lines)
    if end is not None:
        ends = _matching(lines, end)
        if len(ends) != 1:
            raise QuoteMarkerError(f"end marker {end!r} occurs {len(ends)} times")
        if ends[0] <= first:
            raise QuoteMarkerError(f"end marker {end!r} does not follow {start!r}")
        stop = ends[0]
    kept = lines[first:stop]
    while kept and not kept[-1].strip():
        kept.pop()
    return "\n".join(kept)


def start_line(source_text: str, start: str) -> int:
    """The one-based line of the one line starting with `start`."""
    starts = _matching(source_text.split("\n"), start)
    if len(starts) != 1:
        raise QuoteMarkerError(f"start marker {start!r} occurs {len(starts)} times")
    return starts[0] + 1


def _decoded(raw: bytes) -> str:
    if b"\r" in raw:
        raise QuoteMarkerError("the source holds a carriage return")
    return raw.decode("utf-8")


# ---------------------------------------------------------------------------------------------
# Locators (shared by derived blocks and, from Task 2, FIG lines)
# ---------------------------------------------------------------------------------------------

LOCATOR_KINDS: Final[tuple[str, ...]] = (
    "py",
    "json",
    "regex",
    "glob",
    "blob_sha256",
    "blob_bytes",
)
_PY_LOCATOR_RE: Final[re.Pattern[str]] = re.compile(
    r"^(len\()?([a-z_][a-z0-9_]*(?:\.[a-z_][a-z0-9_]*)+)\.([A-Z][A-Z0-9_]*)(\)?)$"
)
_JSON_LOCATOR_RE: Final[re.Pattern[str]] = re.compile(
    r"^(len\()?([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*|\[[0-9]+\])*)(\)?)$"
)
_JSON_STEP_RE: Final[re.Pattern[str]] = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)|\[([0-9]+)\]")


def _py_value(locator: str, path: str) -> object:
    match = _PY_LOCATOR_RE.match(locator)
    if match is None or bool(match.group(1)) != bool(match.group(4)):
        raise LocatorError(f"py locator does not parse: {locator!r}")
    module_name, name = match.group(2), match.group(3)
    if module_name not in PY_MODULES:
        raise LocatorError(f"py locator names an unlisted module: {module_name}")
    if path != "src/" + module_name.replace(".", "/") + ".py":
        raise LocatorError(f"py locator module {module_name} is not {path}")
    value = getattr(PY_MODULES[module_name], name)
    return len(value) if match.group(1) else value


def _json_value(locator: str, text: str) -> object:
    match = _JSON_LOCATOR_RE.match(locator)
    if match is None or bool(match.group(1)) != bool(match.group(3)):
        raise LocatorError(f"json locator does not parse: {locator!r}")
    value: object = json.loads(text)
    for key, index in _JSON_STEP_RE.findall(match.group(2)):
        value = value[int(index)] if index else value[key]  # type: ignore[index]
    return len(value) if match.group(1) else value  # type: ignore[arg-type]


def locate(kind: str, locator: str, path: str, commit: str, *, repository_root: Path) -> object:
    """The value a locator names in `path` as committed at `commit`. `regex` gives every match
    (group one when the pattern has a group), `glob` every tracked path at the commit under
    `path`; `py` reads an attribute of a listed src module, which the caller binds to the commit
    by requiring the path clean against HEAD and the commit its last touch."""
    if kind not in LOCATOR_KINDS:
        raise LocatorError(f"unknown locator kind: {kind}")
    if kind == "py":
        return _py_value(locator, path)
    if kind == "glob":
        return [
            name
            for name in tracked_paths(repository_root, commit, path)
            if fnmatch.fnmatchcase(name, locator)
        ]
    raw = blob_at(repository_root, commit, path)
    if kind == "blob_bytes":
        return len(raw)
    if kind == "blob_sha256":
        return hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8")
    if kind == "json":
        return _json_value(locator, text)
    return re.findall(locator, text, re.MULTILINE)


# ---------------------------------------------------------------------------------------------
# Quote and derived blocks
# ---------------------------------------------------------------------------------------------

QUOTE_BEGIN_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Quoted verbatim from (\S+) at ([0-9a-f]{10}) line ([0-9]+) "
    r"\(quote ([A-Za-z0-9_-]+)\):\*\*$"
)
QUOTE_END_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*End of quote ([A-Za-z0-9_-]+)\.\*\*$")
DERIVED_BEGIN_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Derived from (\S+) at ([0-9a-f]{10}) by ([a-z0-9_]+):(.+) "
    r"\(derived ([A-Za-z0-9_-]+)\):\*\*$"
)
DERIVED_END_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*End of derived ([A-Za-z0-9_-]+)\.\*\*$"
)


# quote id -> (path, start marker, end marker or None); filled by 46-05 Task 3 and 46-06.
QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {}


class Block(NamedTuple):
    """One fenced block: its kind (`quote` or `derived`), id, path, commit (ten hex), the quoted
    start line (quote) or `kind:locator` (derived), and its lines including both markers."""

    kind: str
    ident: str
    path: str
    commit: str
    where: str
    lines: list[str]


def _body(text: str) -> list[str]:
    return [">" if line == "" else "> " + line for line in text.split("\n")]


def quote_lines(quote_id: str, path: str, commit: str, line: int, text: str) -> list[str]:
    return [
        f"**Quoted verbatim from {path} at {short(commit)} line {line} (quote {quote_id}):**",
        *_body(text),
        f"**End of quote {quote_id}.**",
    ]


def derived_lines(
    derived_id: str, path: str, commit: str, kind: str, locator: str, items: list[str]
) -> list[str]:
    return [
        f"**Derived from {path} at {short(commit)} by {kind}:{locator} (derived {derived_id}):**",
        *_body("\n".join(items)),
        f"**End of derived {derived_id}.**",
    ]


def quote_block(
    quote_id: str, path: str, start: str, end: str | None, *, repository_root: Path
) -> list[str]:
    """The quote, sliced at the earliest commit holding `start`, its line computed there."""
    commit = earliest_commit_holding(repository_root, path, start)
    source = _decoded(blob_at(repository_root, commit, path))
    text = slice_quote(source, start, end)
    return quote_lines(quote_id, path, commit, start_line(source, start), text)


def derived_items(value: object) -> list[str]:
    if not isinstance(value, (list, tuple)):
        raise LocatorError("a derived block needs a list")
    return [str(item) for item in value]


def derived_block(
    derived_id: str, path: str, kind: str, locator: str, *, repository_root: Path
) -> list[str]:
    """The list a locator names in `path` at its last-touch commit."""
    commit = last_commit(repository_root, path)
    value = locate(kind, locator, path, commit, repository_root=repository_root)
    return derived_lines(derived_id, path, commit, kind, locator, derived_items(value))


def _begin(line: str) -> tuple[str, re.Match[str]] | None:
    for kind, pattern in (("quote", QUOTE_BEGIN_RE), ("derived", DERIVED_BEGIN_RE)):
        match = pattern.match(line)
        if match:
            return kind, match
    return None


def _end(kind: str, line: str) -> re.Match[str] | None:
    return (QUOTE_END_RE if kind == "quote" else DERIVED_END_RE).match(line)


def _any_end(line: str) -> bool:
    return QUOTE_END_RE.match(line) is not None or DERIVED_END_RE.match(line) is not None


def unquote(block_lines: list[str]) -> str:
    """The body of a block; raises `QuoteMarkerError` when the block is malformed."""
    begun = _begin(block_lines[0]) if block_lines else None
    if begun is None:
        raise QuoteMarkerError("block has no begin marker")
    kind, match = begun
    ident = match.group(4) if kind == "quote" else match.group(5)
    end = _end(kind, block_lines[-1])
    if end is None or end.group(1) != ident:
        raise QuoteMarkerError("block is not fenced by matching marker lines")
    inner: list[str] = []
    for line in block_lines[1:-1]:
        if line == ">":
            inner.append("")
        elif line.startswith("> "):
            inner.append(line[2:])
        else:
            raise QuoteMarkerError(f"line outside the block prefix: {line!r}")
    return "\n".join(inner)


def find_quote_blocks(text: str) -> list[Block]:
    """Every quote and derived block, in order. An unclosed block raises."""
    blocks: list[Block] = []
    current: list[str] | None = None
    kind = ""
    match: re.Match[str] | None = None
    for line in text.split("\n"):
        if current is None:
            begun = _begin(line)
            if begun:
                kind, match = begun
                current = [line]
            continue
        assert match is not None
        ident = match.group(4) if kind == "quote" else match.group(5)
        if line.startswith(">"):
            current.append(line)
            continue
        if _end(kind, line):
            current.append(line)
            where = match.group(3) if kind == "quote" else f"{match.group(3)}:{match.group(4)}"
            blocks.append(Block(kind, ident, match.group(1), match.group(2), where, current))
            current = None
            continue
        raise QuoteMarkerError(f"{kind} {ident} is not closed before {line!r}")
    if current is not None:
        raise QuoteMarkerError(f"{kind} block is not closed")
    return blocks


def _strip_blocks(text: str, *, keep_markers: bool) -> str:
    """`text` without the body lines of quote and derived blocks. A line inside a block that does
    not start with `>` and is not an end marker is kept, so an unclosed block hides nothing."""
    kept: list[str] = []
    inside = False
    for line in text.split("\n"):
        if not inside:
            if _begin(line):
                inside = True
                if keep_markers:
                    kept.append(line)
            else:
                kept.append(line)
        elif _any_end(line):
            inside = False
            if keep_markers:
                kept.append(line)
        elif not line.startswith(">"):
            inside = False
            kept.append(line)
    return "\n".join(kept)


def scannable_text(text: str) -> str:
    """The packet with the body of every quote and derived block removed (marker lines stay): the
    agent-prepared text, which every sweep reads."""
    return _strip_blocks(text, keep_markers=True)


def text_without_blocks(text: str) -> str:
    """The packet with every block removed, marker lines included."""
    return _strip_blocks(text, keep_markers=False)


def block_problems(
    text: str,
    *,
    repository_root: Path,
    quotes: dict[str, tuple[str, str, str | None]] | None = None,
) -> list[str]:
    """One problem per block whose body, commit or line differs from what code computes. Quote
    ids are looked up in `quotes` (default `QUOTES`)."""
    root = repository_root
    table = QUOTES if quotes is None else quotes
    try:
        blocks = find_quote_blocks(text)
    except QuoteMarkerError as error:
        return [str(error)]
    problems: list[str] = []
    for block in blocks:
        name = f"{block.kind} {block.ident}"
        try:
            body = unquote(block.lines)
            if block.kind == "quote":
                problems.extend(_quote_block_problems(name, block, body, root, table))
            else:
                problems.extend(_derived_block_problems(name, block, body, root))
        except (QuoteMarkerError, LocatorError, OSError, KeyError, ValueError) as error:
            problems.append(f"{name}: {error}")
    return problems


def _quote_block_problems(
    name: str, block: Block, body: str, root: Path, quotes: dict[str, tuple[str, str, str | None]]
) -> list[str]:
    if block.ident not in quotes:
        return [f"{name}: not in the quote table"]
    path, start, end = quotes[block.ident]
    if block.path != path:
        return [f"{name}: path {block.path} is not {path}"]
    commit = earliest_commit_holding(root, path, start)
    problems: list[str] = []
    if short(commit) != block.commit:
        problems.append(f"{name}: commit {block.commit} is not the earliest holding its start")
    at_commit = _decoded(blob_at(root, commit, path))
    if str(start_line(at_commit, start)) != block.where:
        problems.append(f"{name}: line {block.where} is not its start marker's line")
    for label, source in (("cited commit", at_commit),
                          ("HEAD", _decoded(blob_at(root, "HEAD", path)))):
        if slice_quote(source, start, end) != body:
            problems.append(f"{name}: body differs from its source at {label}")
    return problems


def _derived_block_problems(name: str, block: Block, body: str, root: Path) -> list[str]:
    kind, _, locator = block.where.partition(":")
    commit = last_commit(root, block.path)
    problems: list[str] = []
    if short(commit) != block.commit:
        problems.append(f"{name}: commit {block.commit} is not the last touching {block.path}")
    if not is_clean(root, block.path):
        problems.append(f"{name}: {block.path} differs from HEAD")
    items = derived_items(locate(kind, locator, block.path, commit, repository_root=root))
    if body != "\n".join(items):
        problems.append(f"{name}: body differs from its recomputation")
    return problems


# ---------------------------------------------------------------------------------------------
# FIG lines (46-05 Task 2, D46-10): one number per line, with its source, commit and command
# ---------------------------------------------------------------------------------------------

FIG_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^- FIG ([a-z0-9_]+): (.+?) \| source: (\S+)@([0-9a-f]{10}) "
    r"\| locate: ([a-z0-9_]+):(.*?) \| command: (.+)$"
)
_PYTHON: Final[str] = "./.venv/Scripts/python.exe -I -c"
_COMMAND_UNSAFE: Final[re.Pattern[str]] = re.compile(r"['\"|\n]")


class Fig(NamedTuple):
    ident: str
    value: str
    path: str
    commit: str
    kind: str
    locator: str
    command: str


def parse_fig_line(line: str) -> Fig | None:
    match = FIG_LINE_RE.match(line)
    return None if match is None else Fig(*match.groups())


def _git_show_expression(commit: str, path: str) -> str:
    return (
        f"subprocess.run(['git', 'show', '{commit}:{path}'], capture_output=True, "
        f"check=True).stdout"
    )


def _json_expression(locator: str) -> str:
    match = _JSON_LOCATOR_RE.match(locator)
    if match is None or bool(match.group(1)) != bool(match.group(3)):
        raise LocatorError(f"json locator does not parse: {locator!r}")
    expression = "d"
    for key, index in _JSON_STEP_RE.findall(match.group(2)):
        expression += f"[{index}]" if index else f"[{key!r}]"
    return f"len({expression})" if match.group(1) else expression


def fig_command(kind: str, locator: str, path: str, commit: str) -> str:
    """The command that reproduces a FIG value from `path` at `commit` (ten hex), generated from
    the locator. A locator or path holding a quote, a bar or a line break is refused."""
    if _COMMAND_UNSAFE.search(locator) or _COMMAND_UNSAFE.search(path):
        raise LocatorError("a locator or path holds a quote, a bar or a line break")
    show = _git_show_expression(commit, path)
    if kind == "py":
        match = _PY_LOCATOR_RE.match(locator)
        if match is None or bool(match.group(1)) != bool(match.group(4)):
            raise LocatorError(f"py locator does not parse: {locator!r}")
        attribute = f"m.{match.group(3)}"
        shown = f"len({attribute})" if match.group(1) else attribute
        return f'{_PYTHON} "import {match.group(2)} as m; print({shown})"'
    if kind == "json":
        return (
            f'{_PYTHON} "import json, subprocess; d = json.loads({show}); '
            f'print({_json_expression(locator)})"'
        )
    if kind == "regex":
        return (
            f'{_PYTHON} "import re, subprocess; t = {show}.decode(); '
            f"print(len(re.findall(r'{locator}', t, re.M)))\""
        )
    if kind == "glob":
        listing = (
            f"subprocess.run(['git', 'ls-tree', '-r', '--name-only', '{commit}', '--', "
            f"'{path}'], capture_output=True, check=True).stdout.decode().split()"
        )
        return (
            f'{_PYTHON} "import fnmatch, subprocess; n = {listing}; '
            f"print(sum(fnmatch.fnmatchcase(x, '{locator}') for x in n))\""
        )
    if kind == "blob_sha256":
        return f'{_PYTHON} "import hashlib, subprocess; print(hashlib.sha256({show}).hexdigest())"'
    if kind == "blob_bytes":
        return f'{_PYTHON} "import subprocess; print(len({show}))"'
    raise LocatorError(f"unknown locator kind: {kind}")


def fig_value(kind: str, value: object) -> str:
    """A located value as FIG text: a count for `regex` and `glob`, else the value itself, which
    must be a number or a string."""
    if kind in ("regex", "glob"):
        return str(len(value))  # type: ignore[arg-type]
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise LocatorError(f"a FIG value is a number or a string, not {type(value).__name__}")
    return str(value)


def fig_line(ident: str, kind: str, locator: str, path: str, *, repository_root: Path) -> str:
    """The FIG line for a value located in `path` at its last-touch commit."""
    commit = short(last_commit(repository_root, path))
    value = fig_value(kind, locate(kind, locator, path, commit, repository_root=repository_root))
    return (
        f"- FIG {ident}: {value} | source: {path}@{commit} | locate: {kind}:{locator} "
        f"| command: {fig_command(kind, locator, path, commit)}"
    )


def _fig_problems(fig: Fig, root: Path) -> list[str]:
    name = f"FIG {fig.ident}"
    if fig.kind not in LOCATOR_KINDS:
        return [f"{name}: unknown locator kind {fig.kind}"]
    problems: list[str] = []
    last = short(last_commit(root, fig.path))
    if fig.commit != last:
        problems.append(f"{name}: commit {fig.commit} is not the last touching {fig.path}")
    if not is_clean(root, fig.path):
        problems.append(f"{name}: {fig.path} differs from HEAD")
    if fig.command != fig_command(fig.kind, fig.locator, fig.path, fig.commit):
        problems.append(f"{name}: the command is not the one its locator generates")
    value = fig_value(fig.kind, locate(fig.kind, fig.locator, fig.path, last,
                                       repository_root=root))
    if fig.value != value:
        problems.append(f"{name}: value {fig.value} != {value}")
    return problems


def figure_problems(packet_text: str, *, repository_root: Path) -> list[str]:
    """One problem per FIG line that does not parse, repeats an id, names an unknown kind, cites a
    commit other than its source's last touch, sits on a source that differs from HEAD, carries a
    command other than the generated one, or holds a value its locator does not recompute."""
    problems: list[str] = []
    seen: set[str] = set()
    for line in packet_text.split("\n"):
        if not line.startswith("- FIG "):
            continue
        fig = parse_fig_line(line)
        if fig is None:
            problems.append(f"FIG line does not parse: {line}")
            continue
        if fig.ident in seen:
            problems.append(f"FIG {fig.ident}: id repeated")
        seen.add(fig.ident)
        try:
            problems.extend(_fig_problems(fig, repository_root))
        except (LocatorError, OSError, KeyError, IndexError, TypeError, ValueError) as error:
            problems.append(f"FIG {fig.ident}: {error}")
    return problems


# ---------------------------------------------------------------------------------------------
# The unmeasured-number sweep (D46-10, SC1)
# ---------------------------------------------------------------------------------------------

# Identifier shapes removed before the digit check, each with a planted leg in the tests.
# The finding shape runs first, so that `IN-06` is not taken out of `GC43-IN-06` alone.
ID_SHAPES: Final[tuple[str, ...]] = (
    r"\b[A-Z]{2}[0-9]{2}[A-Z0-9]*(?:-[A-Z]{2})?-[A-Z]?[0-9]{1,2}\b",
    r"\b(?!SHARD-|DEMO-)[A-Z]{2,8}-[0-9]{2}\b",
    r"\b[DR][0-9]{2}-[0-9]{2,3}\b",
    r"\bT-[0-9]{1,2}-[0-9]{1,3}[a-z]?\b",
    r"\bPhase [0-9]{1,2}\b",
    r"\bv[0-9]+\.[0-9]+\b",
    r"\bDEMO-[0-9]+[A-Z]?\b",
    r"\bSHARD-[0-9]{2}\b",
    r"\b(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b",
    r"\b[0-9]{4}-[0-9]{2}-[0-9]{2}\b",
)
DIGIT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]")
_CODE_SPAN_RE: Final[re.Pattern[str]] = re.compile(r"`([^`\n]+)`")
_REFERENCE_SPAN_RE: Final[re.Pattern[str]] = re.compile(
    r"/|::|^\./|\.(?:py|json|md)\b|^-m |^git "
)


def _is_marker(line: str) -> bool:
    return _begin(line) is not None or _any_end(line)


def _without_references(line: str) -> str:
    line = _CODE_SPAN_RE.sub(
        lambda match: "" if _REFERENCE_SPAN_RE.search(match.group(1)) else match.group(0), line
    )
    for shape in ID_SHAPES:
        line = re.sub(shape, "", line)
    return line


def unmeasured_number_problems(scannable: str) -> list[str]:
    """One problem per line of agent-prepared text that still holds a digit once quote and derived
    markers, FIG lines, headings, fenced command blocks, path, node and command code spans and the
    ID_SHAPES are removed."""
    problems: list[str] = []
    fenced = False
    for number, line in enumerate(scannable.split("\n"), 1):
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced or line.startswith("#") or _is_marker(line) or FIG_LINE_RE.match(line):
            continue
        if DIGIT_RE.search(_without_references(line)):
            problems.append(f"line {number}: unmeasured number: {line}")
    return problems


# ---------------------------------------------------------------------------------------------
# The no-ruling sweeps (D46-10, SC1, T-1-07)
# ---------------------------------------------------------------------------------------------

RULING_CLAIM_RE: Final[re.Pattern[str]] = re.compile(
    r"\bthe developer (?:rules|ruled|accepts|accepted|selects|selected|approves|approved"
    r"|decides|decided)\b|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)
RECOMMENDED_MARK: Final[str] = "(Recommended)"
CLAUDE_PATH: Final[str] = "CLAUDE.md"


def opening_claude_text(repository_root: Path) -> str:
    """CLAUDE.md as committed at the v6.0 opening commit (`git show`), never the working file."""
    return blob_at(repository_root, g.OPENING_COMMIT, CLAUDE_PATH).decode("utf-8")


def ruling_text_problems(scannable: str, claude_text: str) -> list[str]:
    """Every authorizing term, the v4.1 approval words, a preference, an agent conclusion, a
    claim that the developer ruled, and an option marked `(Recommended)`, in agent-prepared
    text."""
    problems = list(builder.authorizing_text_problems(scannable))
    problems.extend(builder.approval_text_problems(scannable, claude_text))
    problems.extend(f"preference: {m.group(0)}" for m in g.PREFERENCE_RE.finditer(scannable))
    problems.extend(
        f"agent conclusion: {m.group(0)}" for m in g.AGENT_CONCLUSION_PATTERN.finditer(scannable)
    )
    problems.extend(f"ruling claim: {m.group(0)}" for m in RULING_CLAIM_RE.finditer(scannable))
    if RECOMMENDED_MARK in scannable:
        problems.append(f"option marked {RECOMMENDED_MARK}")
    return problems


# ---------------------------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------------------------


class _Out:
    """Paragraph accumulator: each `add` appends its lines and one blank line."""

    def __init__(self) -> None:
        self.lines: list[str] = []

    def add(self, *lines: str) -> None:
        self.lines.extend(lines)
        self.lines.append("")

    def text(self) -> str:
        while self.lines and self.lines[-1] == "":
            self.lines.pop()
        return "\n".join(self.lines) + "\n"


def packet_section(text: str, heading: str) -> str:
    """From `heading` to the next heading of the same or a higher level."""
    lines = text.split("\n")
    start = lines.index(heading)
    level = len(heading) - len(heading.lstrip("#"))
    end = len(lines)
    for index in range(start + 1, len(lines)):
        match = re.match(r"^(#{1,6}) ", lines[index])
        if match and len(match.group(1)) <= level:
            end = index
            break
    return "\n".join(lines[start:end])


TITLE: Final[str] = "# Phase 46 -- v6.0 Closing Gate Review Packet"
PACKET_OPENING: Final[str] = "Prepared by an agent. It rules on nothing."
OPENING_STATEMENTS: Final[tuple[str, ...]] = (
    "No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist.",
    (
        "Every figure sits on a FIG line naming its source, its commit and the command that "
        "reproduces it."
    ),
    (
        "Text between quote or derived markers is quoted or derived by code from its source; "
        "every other line is agent-prepared."
    ),
)


def render_review_packet(*, repository_root: Path) -> str:
    """The packet, LF-joined with one trailing LF. Plan 46-06 adds the remaining sections."""
    out = _Out()
    out.add(TITLE)
    out.add(PACKET_OPENING)
    for statement in OPENING_STATEMENTS:
        out.add(statement)
    _service(out, repository_root)
    _criteria(out, repository_root)
    _shard(out, repository_root)
    return out.text()


# ---------------------------------------------------------------------------------------------
# 46-05 Task 3: the service as built, the Phase 41-45 success criteria, the SHARD-05 record
# ---------------------------------------------------------------------------------------------

ENTRY_PATH: Final[str] = "src/hayes_verify/run_service_entry.py"
LIFECYCLE_PATH: Final[str] = "src/hayes_verify/run_service_lifecycle.py"
TERMINAL_PATH: Final[str] = "src/hayes_verify/run_service_terminal.py"
REQUEST_PATH: Final[str] = "src/hayes_verify/run_service_request.py"
RETAINED_PATH: Final[str] = "src/hayes_verify/run_service_retained.py"
SCHEMAS_DIR: Final[str] = "schemas"
SCHEMA_GLOB: Final[str] = "schemas/run_service_*.schema.json"
SUITE_45_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-45.json"
FLAG_COUNT_PATTERN: Final[str] = r"\x22--[a-z-]+\x22: \x22"
FLAG_LIST_PATTERN: Final[str] = r"\x22(--[a-z-]+)\x22: \x22"
EXIT_NAME_PATTERN: Final[str] = r"^(EXIT_[A-Z_]+): Final\[int\] = [0-9]+$"
_PHASES: Final[str] = ".planning/phases"
_SC42_START: Final[str] = (
    "| 1 | The manifest is written once when a request is accepted and binds the digest of "
    "every input the run reads; a named test shows a second write is refused and leaves the "
    "first byte-identical | VERIFIED (regression)"
)

SERVICE_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "SVC-COMMAND": (
        ENTRY_PATH,
        "The command (SVC-02, D43-15..17).",
        "It reads its arguments with a closed",
    ),
    "SVC-RETAINED-FLAG": (
        ENTRY_PATH,
        (
            "exactly once as `--flag value`, in any order, and nothing else, plus one "
            "optional eighth flag"
        ),
        "Any other argument list",
    ),
    "RETAINED-REPLAY": (RETAINED_PATH, "What it decides.", "What it touches."),
}
SC_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "SC-41": (
        f"{_PHASES}/41-run-request-contract-pure-lifecycle-core/41-VERIFICATION.md",
        "### Observable Truths (ROADMAP success criteria, verbatim contract)",
        "### Required Artifacts",
    ),
    "SC-42": (
        f"{_PHASES}/42-run-store-persistent-lifecycle/42-VERIFICATION.md",
        _SC42_START,
        "**Score:**",
    ),
    "SC-43": (
        f"{_PHASES}/43-terminal-records-the-run-entry/43-VERIFICATION.md",
        "## Goal achievement: success criteria",
        "## Deferred items (Phase 44)",
    ),
    "SC-44": (
        f"{_PHASES}/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md",
        "| # | Criterion (ROADMAP.md, Phase 44)",
        "**Score:**",
    ),
    "SC-45": (
        (
            f"{_PHASES}/45-live-entry-on-recorded-responses-closing-re-measurement/"
            "45-VERIFICATION.md"
        ),
        "## Observable truths (ROADMAP success criteria)",
        "## Requirements coverage",
    ),
}
QUOTES.update(SERVICE_QUOTES)
QUOTES.update(SC_QUOTES)

# (FIG id, kind, locator, path), in packet order.
_TERMINAL_CODES: Final[tuple[str, ...]] = (
    "BLOCKED_CODES",
    "FAILED_CODES",
    "STOP_CODES",
    "VALIDATOR_FINDING_CODES",
    "SEAL_FINDING_CODES",
)
_ENTRY_CODES: Final[tuple[str, ...]] = ("REPLAY_FINDING_CODES", "APPLICABILITY_FILE_CODES")
_REQUEST_CODES: Final[tuple[str, ...]] = (
    "REQUEST_REFUSAL_CODES",
    "PROFILE_REFUSAL_CODES",
    "AUTHORIZATION_REFUSAL_CODES",
)
EXIT_NAMES: Final[tuple[str, ...]] = (
    "EXIT_RUN_SEALED",
    "EXIT_RUN_BLOCKED",
    "EXIT_RUN_FAILED",
    "EXIT_REQUEST_JOURNALED",
    "EXIT_STORE_REFUSED",
    "EXIT_APPLICABILITY_FILE_REFUSED",
    "EXIT_ARGUMENTS_REFUSED",
)


def _py(module: str, name: str, *, count: bool) -> str:
    dotted = f"hayes_verify.{module}.{name}"
    return f"len({dotted})" if count else dotted


HEADING_SERVICE: Final[str] = "## The service as built"
HEADING_CRITERIA: Final[str] = "## Success criteria of Phases 41-45 and the tests that prove them"
HEADING_SHARD: Final[str] = "## SHARD-05 record"
SHARD_POSTDATE_STATEMENT: Final[str] = (
    "The Phase 46 packet and gate files postdate this record and are not in its counts."
)
CRITERIA_INTRO: Final[str] = (
    "Each block below is quoted from that phase's verification report, from the table that maps "
    "each success criterion to the tests that prove it. No assessment is added."
)
UNRESOLVED_INTRO: Final[str] = (
    "Test names in the quote above with no definition under tests/ at HEAD, listed as quoted:"
)
# Test names quoted from the Phase 41-45 reports with no `def test_<name>` under tests/ at HEAD,
# measured; the packet lists them under their phase's quote, with no assessment.
UNRESOLVED_TEST_NAMES: Final[tuple[str, ...]] = ()
_TEST_TOKEN_RE: Final[re.Pattern[str]] = re.compile(r"\btest_[A-Za-z0-9_]+\b(?!\.py)")
_TEST_DEF_RE: Final[re.Pattern[str]] = re.compile(r"\bdef (test_[A-Za-z0-9_]+)")


def quoted_test_names(text: str) -> tuple[str, ...]:
    """The `test_<name>` tokens of `text`, in first-seen order, file names excluded."""
    return tuple(dict.fromkeys(_TEST_TOKEN_RE.findall(text)))


@functools.cache
def defined_test_names(root: Path) -> frozenset[str]:
    """Every `def test_<name>` under tests/ as committed at HEAD (`git grep`)."""
    code, out = _git(str(root), "grep", "-h", "-o", "-E", r"def test_[A-Za-z0-9_]+", "HEAD",
                     "--", "tests")
    if code not in (0, 1):
        raise OSError(f"git grep exited {code}")
    return frozenset(_TEST_DEF_RE.findall(out.decode("utf-8")))


def unresolved_test_names(text: str, root: Path) -> tuple[str, ...]:
    defined = defined_test_names(root)
    return tuple(name for name in quoted_test_names(text) if name not in defined)


def _quote(out: _Out, quote_id: str, root: Path) -> str:
    path, start, end = QUOTES[quote_id]
    lines = quote_block(quote_id, path, start, end, repository_root=root)
    out.add(*lines)
    return unquote(lines)


def _derived(out: _Out, derived_id: str, path: str, kind: str, locator: str, root: Path) -> None:
    out.add(*derived_block(derived_id, path, kind, locator, repository_root=root))


def _figs(out: _Out, root: Path, rows: list[tuple[str, str, str, str]]) -> None:
    out.add(*(fig_line(ident, kind, locator, path, repository_root=root)
              for ident, kind, locator, path in rows))


def _service(out: _Out, root: Path) -> None:
    out.add(HEADING_SERVICE)
    out.add("The command, quoted from the docstring of the entry module:")
    _quote(out, "SVC-COMMAND", root)
    out.add("The optional input flag, quoted from the same docstring:")
    _quote(out, "SVC-RETAINED-FLAG", root)
    out.add("The flags of the closed parser, derived from its two flag tables:")
    _derived(out, "FLAGS", ENTRY_PATH, "regex", FLAG_LIST_PATTERN, root)
    _figs(out, root, [("command_flags", "regex", FLAG_COUNT_PATTERN, ENTRY_PATH)])
    out.add("The lifecycle states:")
    _derived(out, "STATES", LIFECYCLE_PATH, "py", _py("run_service_lifecycle", "STATES",
                                                       count=False), root)
    _figs(out, root, [("lifecycle_states", "py",
                       _py("run_service_lifecycle", "STATES", count=True), LIFECYCLE_PATH)])
    out.add("The terminal codes and the finding codes of the terminal record:")
    for name in _TERMINAL_CODES:
        _derived(out, name, TERMINAL_PATH, "py", _py("run_service_terminal", name, count=False),
                 root)
    _figs(out, root, [(name.lower(), "py", _py("run_service_terminal", name, count=True),
                       TERMINAL_PATH) for name in _TERMINAL_CODES])
    out.add("The replay finding codes and the applicability-file codes of the entry:")
    for name in _ENTRY_CODES:
        _derived(out, name, ENTRY_PATH, "py", _py("run_service_entry", name, count=False), root)
    _figs(out, root, [(name.lower(), "py", _py("run_service_entry", name, count=True),
                       ENTRY_PATH) for name in _ENTRY_CODES])
    out.add("The request-side refusal codes, in their three groups, and their total:")
    for name in _REQUEST_CODES:
        _derived(out, name, REQUEST_PATH, "py", _py("run_service_request", name, count=False),
                 root)
    _figs(out, root, [(name.lower(), "py", _py("run_service_request", name, count=True),
                       REQUEST_PATH) for name in (*_REQUEST_CODES, "REFUSAL_CODES")])
    out.add("The exit codes of the command, by name:")
    _derived(out, "EXIT_NAMES", ENTRY_PATH, "regex", EXIT_NAME_PATTERN, root)
    _figs(out, root, [(name.lower(), "py", _py("run_service_entry", name, count=False),
                       ENTRY_PATH) for name in EXIT_NAMES])
    out.add("The run service schemas:")
    _derived(out, "SCHEMAS", SCHEMAS_DIR, "glob", SCHEMA_GLOB, root)
    _figs(out, root, [("schema_files", "glob", SCHEMA_GLOB, SCHEMAS_DIR)])
    out.add("The retained-replay path, quoted from the docstring of the retained-set module:")
    _quote(out, "RETAINED-REPLAY", root)


def _criteria(out: _Out, root: Path) -> None:
    out.add(HEADING_CRITERIA)
    out.add(CRITERIA_INTRO)
    for quote_id in SC_QUOTES:
        out.add(f"### Phase {quote_id.removeprefix('SC-')}")
        body = _quote(out, quote_id, root)
        unresolved = unresolved_test_names(body, root)
        if unresolved:
            out.add(UNRESOLVED_INTRO)
            out.add(*(f"- `{name}`" for name in unresolved))


def _shard(out: _Out, root: Path) -> None:
    out.add(HEADING_SHARD)
    out.add(f"The record is `{SUITE_45_PATH}`.")
    _figs(out, root, [
        ("shard05_unsharded_collected", "json", "unsharded_collected", SUITE_45_PATH),
        ("shard05_known_failed_ids", "json", "len(known_failed_ids)", SUITE_45_PATH),
        ("shard05_ceiling_seconds", "json", "ceiling_seconds", SUITE_45_PATH),
        ("shard05_run_commit", "json", "runs[0].run_commit", SUITE_45_PATH),
    ])
    out.add("The known failed ids of the record:")
    _derived(out, "KNOWN_FAILED_IDS", SUITE_45_PATH, "json", "known_failed_ids", root)
    out.add(SHARD_POSTDATE_STATEMENT)
