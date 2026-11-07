"""Phase 51 closing review packet machinery (51-05): the FIG grammar and the packet sweeps.

Not a test file. The packet is prepared by an agent and rules on nothing. The Phase 46 packet
primitives are used by import, never by copy (research A5), and no Phase 46 module is edited. A
primitive bound to a Phase 46 path or constant is copy-adapted here instead, with a comment naming
the Phase 46 function; COPY_ADAPTED lists each one with its reason.

Every figure sits in a FIG line naming its value, its source and its command (HGATE-01); a
number outside a FIG line or a quote block is a problem. Each sweep of `packet_problems` sits
behind a module flag named `<SWEEP>_ARMED`, so that a test can disarm it in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v61_closing_packet.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final, NamedTuple

import demo3_run_request_builder as builder
import test_demo2_layer_confinement as confinement
import v6_closing_gate as g46
import v6_closing_packet as packet46
import v61_closing_gate as g

REPO_ROOT: Final[Path] = g.REPO_ROOT
PACKET_PATH: Final[Path] = g.PACKET_PATH
PACKET_RELATIVE_PATH: Final[str] = g.PACKET_RELATIVE_PATH
PACKET_OPENING: Final[str] = (
    "Prepared by an agent. It rules on nothing. Every figure in it names the command that "
    "reproduces it, and every item is quoted from its source."
)

# ---------------------------------------------------------------------------------------------
# The Phase 46 primitives, by import (research A5). Each name below is the v6_closing_packet
# object itself; test_the_packet_primitives_are_imported_not_copied asserts the identity.
# ---------------------------------------------------------------------------------------------

slice_quote = packet46.slice_quote
find_quote_blocks = packet46.find_quote_blocks
scannable_text = packet46.scannable_text
assessment_problems = packet46.assessment_problems
ruling_text_problems = packet46.ruling_text_problems
unmeasured_number_problems = packet46.unmeasured_number_problems
blob_at = packet46.blob_at
earliest_commit_holding = packet46.earliest_commit_holding
QuoteMarkerError = packet46.QuoteMarkerError
References = packet46.References

IMPORTED_PRIMITIVES: Final[tuple[str, ...]] = (
    "slice_quote",
    "find_quote_blocks",
    "scannable_text",
    "assessment_problems",
    "ruling_text_problems",
    "unmeasured_number_problems",
    "blob_at",
    "earliest_commit_holding",
)

# name -> why it is copy-adapted rather than imported (measured by the 51-05 import probe).
COPY_ADAPTED: Final[dict[str, str]] = {
    "quote_block": "slices at evaluation_commit, the K that the Phase 46 ledger records",
    "block_problems": "checks at evaluation_commit and runs the Phase 46 agent-quote tables",
    "opening_claude_text": "reads CLAUDE.md at the v6.0 opening commit, g46.OPENING_COMMIT",
}

CLAUDE_PATH: Final[str] = "CLAUDE.md"


def opening_claude_text(repository_root: Path = REPO_ROOT) -> str:
    """CLAUDE.md as committed at the v6.1 opening commit, never the working file.

    Copy-adapted from v6_closing_packet.opening_claude_text, which reads g46.OPENING_COMMIT."""
    return blob_at(repository_root, g.OPENING_COMMIT, CLAUDE_PATH).decode("utf-8")


def references(repository_root: Path = REPO_ROOT) -> packet46.References:
    """What a code span may name, at HEAD. The Phase 46 default reads the Phase 46 K, so the
    number sweep is always given these explicitly."""
    root = repository_root
    return packet46._references_at(root, packet46.head_commit(root))


# ---------------------------------------------------------------------------------------------
# Quote blocks, evaluated at HEAD
# ---------------------------------------------------------------------------------------------

# quote id -> (path, start marker, end marker or None); filled by later plans.
QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {}
DERIVED_PROBLEM: Final[str] = "{name}: no derived kind is defined for the v6.1 packet"


def _decoded(raw: bytes) -> str:
    if b"\r" in raw:
        raise QuoteMarkerError("the source holds a carriage return")
    return raw.decode("utf-8")


def quote_block(
    quote_id: str, path: str, start: str, end: str | None, *, repository_root: Path = REPO_ROOT
) -> list[str]:
    """The quote, sliced at the earliest commit reachable from HEAD that holds `start`.

    Copy-adapted from v6_closing_packet.quote_block, which slices at evaluation_commit."""
    root = repository_root
    commit = earliest_commit_holding(root, path, start)
    source = _decoded(blob_at(root, commit, path))
    text = slice_quote(source, start, end)
    return packet46.quote_lines(
        quote_id, path, commit, packet46.start_line(source, start), text
    )


def _quote_problems(
    name: str,
    block: packet46.Block,
    body: str,
    root: Path,
    table: dict[str, tuple[str, str, str | None]],
) -> list[str]:
    if block.ident not in table:
        return [f"{name}: not in the quote table"]
    path, start, end = table[block.ident]
    if block.path != path:
        return [f"{name}: path {block.path} is not {path}"]
    commit = earliest_commit_holding(root, path, start)
    problems: list[str] = []
    if packet46.short(commit) != block.commit:
        problems.append(f"{name}: commit {block.commit} is not the earliest holding its start")
    at_commit = _decoded(blob_at(root, commit, path))
    if str(packet46.start_line(at_commit, start)) != block.where:
        problems.append(f"{name}: line {block.where} is not its start marker's line")
    at_head = _decoded(blob_at(root, "HEAD", path))
    for label, source in (("cited commit", at_commit), ("HEAD", at_head)):
        if slice_quote(source, start, end) != body:
            problems.append(f"{name}: body differs from its source at {label}")
    return problems


def block_problems(
    text: str,
    *,
    repository_root: Path = REPO_ROOT,
    quotes: dict[str, tuple[str, str, str | None]] | None = None,
) -> list[str]:
    """One problem per quote block whose body, commit or line differs from what code computes
    at HEAD, and one per derived block (none is defined for this packet yet).

    Copy-adapted from v6_closing_packet.block_problems, which checks at evaluation_commit and
    runs agent_quote_problems over the Phase 46 tables."""
    table = QUOTES if quotes is None else quotes
    try:
        blocks = find_quote_blocks(text)
    except QuoteMarkerError as error:
        return [str(error)]
    problems: list[str] = []
    for block in blocks:
        name = f"{block.kind} {block.ident}"
        if block.kind != "quote":
            problems.append(DERIVED_PROBLEM.format(name=name))
            continue
        try:
            body = packet46.unquote(block.lines)
            problems.extend(_quote_problems(name, block, body, repository_root, table))
        except (QuoteMarkerError, OSError, KeyError, ValueError) as error:
            problems.append(f"{name}: {error}")
    return problems


# ---------------------------------------------------------------------------------------------
# The FIG grammar (HGATE-01)
# ---------------------------------------------------------------------------------------------

FIG_PREFIX: Final[str] = "FIG "
FIG_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^FIG ([a-z0-9_]+) = (\S+) \| source: ([^\s@|]+)@([0-9a-f]{7,40}) \| command: (\S.*)$"
)
_FIG_NAME_RE: Final[re.Pattern[str]] = re.compile(r"[a-z0-9_]+")
_FIG_SOURCE_RE: Final[re.Pattern[str]] = re.compile(r"[^\s@|]+@[0-9a-f]{7,40}")
FIG_SEGMENT_KEYS: Final[tuple[str, ...]] = ("source", "command")


class Fig(NamedTuple):
    """One well-formed FIG line: its line number, name, value, source path and object id, and
    the command that reproduces the value."""

    line: int
    name: str
    value: str
    path: str
    ident: str
    command: str


def fig_lines(text: str) -> list[Fig]:
    """Every well-formed FIG line of `text`, in order."""
    found: list[Fig] = []
    for number, line in enumerate(text.split("\n"), 1):
        match = FIG_LINE_RE.match(line)
        if match:
            found.append(Fig(number, *match.groups()))
    return found


def _malformed_fig_problems(number: int, line: str) -> list[str]:
    """Why a line starting with FIG_PREFIX is not a well-formed FIG line."""
    head, *segments = line.split(" | ")
    fields: dict[str, str] = {}
    problems: list[str] = []
    for segment in segments:
        key, colon, value = segment.partition(": ")
        if key in FIG_SEGMENT_KEYS and colon and key not in fields:
            fields[key] = value
        else:
            problems.append(f"line {number}: FIG segment is not source or command: {segment}")
    name, equals, value = head.removeprefix(FIG_PREFIX).partition(" = ")
    if not equals or not _FIG_NAME_RE.fullmatch(name):
        problems.append(f"line {number}: FIG line without a well-formed name")
    if not value or re.search(r"\s", value):
        problems.append(f"line {number}: FIG value is not a single token: {value!r}")
    if "source" not in fields:
        problems.append(f"line {number}: FIG line without a source")
    elif not _FIG_SOURCE_RE.fullmatch(fields["source"]):
        problems.append(f"line {number}: FIG source is not <path>@<blob or commit>")
    if not fields.get("command", "").strip():
        problems.append(f"line {number}: FIG line without a command")
    if not problems:
        problems.append(f"line {number}: malformed FIG line: {line}")
    return problems


def fig_problems(text: str) -> list[str]:
    """A FIG line without a command or source, a duplicate name, a value that is not a single
    token, and a line in the Phase 46 FIG form (which the Phase 46 number sweep would skip)."""
    problems: list[str] = []
    seen: set[str] = set()
    for number, line in enumerate(text.split("\n"), 1):
        if packet46.FIG_LINE_RE.match(line):
            problems.append(f"line {number}: a Phase 46 FIG line is not the v6.1 grammar")
            continue
        if not line.startswith(FIG_PREFIX):
            continue
        match = FIG_LINE_RE.match(line)
        if match is None:
            problems.extend(_malformed_fig_problems(number, line))
        elif match.group(1) in seen:
            problems.append(f"line {number}: duplicate FIG name {match.group(1)}")
        else:
            seen.add(match.group(1))
    return problems


def number_problems(text: str, known: packet46.References) -> list[str]:
    """The Phase 46 number sweep over the agent-prepared text, every well-formed FIG line blanked
    first (its value is measured, so it is known); line numbers are kept."""
    lines = [
        "" if FIG_LINE_RE.match(line) else line for line in scannable_text(text).split("\n")
    ]
    return unmeasured_number_problems("\n".join(lines), known)


# ---------------------------------------------------------------------------------------------
# The packet sweeps. The four parts of `ruling_text_problems` run as named sweeps of their own
# (no-ruling, authorizing terms, PREFERENCE_RE, AGENT_CONCLUSION_PATTERN), each with the same
# problem text as the imported whole, so that each part can be disarmed alone.
# ---------------------------------------------------------------------------------------------

FIG_ARMED: bool = True
BLOCKS_ARMED: bool = True
NUMBERS_ARMED: bool = True
NO_RULING_ARMED: bool = True
ASSESSMENT_ARMED: bool = True
PREFERENCE_ARMED: bool = True
CONCLUSION_ARMED: bool = True
AUTHORIZING_ARMED: bool = True
BARE_WORD_ARMED: bool = True

SWEEP_FLAGS: Final[tuple[str, ...]] = (
    "FIG_ARMED",
    "BLOCKS_ARMED",
    "NUMBERS_ARMED",
    "NO_RULING_ARMED",
    "ASSESSMENT_ARMED",
    "PREFERENCE_ARMED",
    "CONCLUSION_ARMED",
    "AUTHORIZING_ARMED",
    "BARE_WORD_ARMED",
)


def no_ruling_problems(scannable: str, claude_text: str) -> list[str]:
    """The v4.1 approval words, a claim that the developer ruled, and an option marked
    `(Recommended)`: the parts of ruling_text_problems the other sweeps do not run."""
    problems = list(builder.approval_text_problems(scannable, claude_text))
    problems.extend(
        f"ruling claim: {m.group(0)}" for m in packet46.RULING_CLAIM_RE.finditer(scannable)
    )
    if packet46.RECOMMENDED_MARK in scannable:
        problems.append(f"option marked {packet46.RECOMMENDED_MARK}")
    return problems


def preference_problems(scannable: str) -> list[str]:
    return [f"preference: {m.group(0)}" for m in g46.PREFERENCE_RE.finditer(scannable)]


def conclusion_problems(scannable: str) -> list[str]:
    return [
        f"agent conclusion: {m.group(0)}"
        for m in g46.AGENT_CONCLUSION_PATTERN.finditer(scannable)
    ]


def authorizing_problems(scannable: str) -> list[str]:
    return list(builder.authorizing_text_problems(scannable))


def bare_word_problems(scannable: str) -> list[str]:
    return [f"bare word: {m.group(0)}" for m in confinement.BARE_WORD.finditer(scannable)]


def packet_problems(
    text: str,
    *,
    repository_root: Path = REPO_ROOT,
    quotes: dict[str, tuple[str, str, str | None]] | None = None,
    known: packet46.References | None = None,
    claude_text: str | None = None,
) -> list[str]:
    """Every problem of every armed sweep, each prefixed with its sweep's name. The wording
    sweeps read `scannable_text(text)`, so quote and derived block bodies are excluded."""
    root = repository_root
    scannable = scannable_text(text)
    problems: list[str] = []

    def add(name: str, found: list[str]) -> None:
        problems.extend(f"{name}: {problem}" for problem in found)

    if FIG_ARMED:
        add("fig", fig_problems(scannable))
    if BLOCKS_ARMED:
        add("blocks", block_problems(text, repository_root=root, quotes=quotes))
    if NUMBERS_ARMED:
        add("numbers", number_problems(text, references(root) if known is None else known))
    if NO_RULING_ARMED:
        claude = opening_claude_text(root) if claude_text is None else claude_text
        add("no-ruling", no_ruling_problems(scannable, claude))
    if ASSESSMENT_ARMED:
        add("assessment", assessment_problems(scannable))
    if PREFERENCE_ARMED:
        add("preference", preference_problems(scannable))
    if CONCLUSION_ARMED:
        add("conclusion", conclusion_problems(scannable))
    if AUTHORIZING_ARMED:
        add("authorizing", authorizing_problems(scannable))
    if BARE_WORD_ARMED:
        add("bare-word", bare_word_problems(scannable))
    return problems
