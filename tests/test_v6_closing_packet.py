"""Phase 46 review packet tests (46-05): every quote and derived block equals its committed source,
and the packet opens as agent-prepared (SGATE-01, D46-07, D46-09).

Every test reads `render_review_packet(repository_root=ROOT)` in memory; no packet file is written.
Nothing here states a developer ruling. The sources are re-read here by an independent route:
`git log` for the commits and the repository's own read-only git reader for the blobs.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v6_closing_packet.py
"""

from __future__ import annotations

import fnmatch
import functools
import hashlib
import importlib.util
import json
import locale
import re
import shlex
import subprocess
import sys
import tempfile
import types
from collections.abc import Callable
from pathlib import Path
from typing import Final

import demo3_fixture_run_hygiene as hygiene
import demo3_run_request_builder as builder
import pytest
import test_demo2_layer_confinement as confinement
import v6_closing_packet as p

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import run_service_entry as service_entry
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request
from hayes_verify import run_service_terminal as terminal

ROOT: Final[Path] = p.REPO_ROOT
PLANTED_QUOTE: Final[tuple[str, str, str]] = (
    "src/hayes_verify/run_service_retained.py",
    "What it decides.",
    "What it touches.",
)
LIFECYCLE_PATH: Final[str] = "src/hayes_verify/run_service_lifecycle.py"
STATES_LOCATOR: Final[str] = "hayes_verify.run_service_lifecycle.STATES"


def _git(*args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, check=True, timeout=120
    )
    return completed.stdout.decode("utf-8")


def _entry(tree: str, name: str, mode: str) -> str:
    for entry in reader.read_tree(tree, repository_root=ROOT):
        if entry.name == name and entry.mode == mode:
            return entry.object_id
    raise KeyError(name)


def _blob_at(commit: str, path: str) -> str:
    """The committed text of `path` at the full commit `commit`, walked one tree at a time."""
    tree = reader.read_commit(commit, repository_root=ROOT)["tree"]
    *directories, name = path.split("/")
    for part in directories:
        tree = _entry(tree, part, "40000")
    raw = reader.read_blob_bytes(_entry(tree, name, "100644"), repository_root=ROOT)
    assert b"\r" not in raw, path
    return raw.decode("utf-8")


def _earliest(path: str, marker: str) -> str:
    return _git("log", f"-S{marker}", "--format=%H", "--reverse", "--", path).split()[0]


def _head() -> str:
    return reader.resolve_head_commit(repository_root=ROOT)


def _rendered() -> str:
    return p.render_review_packet(repository_root=ROOT)


def _check_quote(block: p.Block, path: str, start: str, end: str | None) -> None:
    commit = p.QUOTE_COMMITS.get(block.ident) or _earliest(path, start)
    assert block.commit == commit[:10], block.ident
    source = _blob_at(commit, path)
    lines = source.split("\n")
    starts = [index for index, line in enumerate(lines) if line.startswith(start)]
    assert len(starts) == 1 and block.where == str(starts[0] + 1), block.ident
    body = p.unquote(block.lines)
    assert body == p.slice_quote(source, start, end), block.ident
    assert body == p.slice_quote(_blob_at(_evaluation(), path), start, end), block.ident


def test_every_quote_block_equals_its_source() -> None:
    rendered = _rendered()
    assert p.block_problems(rendered, repository_root=ROOT) == []
    for block in p.find_quote_blocks(rendered):
        if block.kind == "quote":
            _check_quote(block, *p.QUOTES[block.ident])

    planted_quote = p.quote_block("PLANTED-Q", *PLANTED_QUOTE, repository_root=ROOT)
    planted_derived = p.derived_block(
        "STATES", LIFECYCLE_PATH, "py", STATES_LOCATOR, repository_root=ROOT
    )
    text = rendered + "\n" + "\n".join(planted_quote) + "\n\n" + "\n".join(planted_derived) + "\n"
    blocks = {block.ident: block for block in p.find_quote_blocks(text)}
    assert {"PLANTED-Q", "STATES"} <= set(blocks)
    _check_quote(blocks["PLANTED-Q"], *PLANTED_QUOTE)
    derived = blocks["STATES"]
    assert derived.kind == "derived" and derived.where == f"py:{STATES_LOCATOR}"
    assert derived.commit == _object(LIFECYCLE_PATH)[:10]
    assert p.unquote(derived.lines).split("\n") == list(_states())
    table = {**p.QUOTES, "PLANTED-Q": PLANTED_QUOTE}
    assert p.block_problems(text, repository_root=ROOT, quotes=table) == []

    scanned = p.scannable_text(text).split("\n")
    for block in blocks.values():
        assert block.lines[0] in scanned and block.lines[-1] in scanned
        assert not any(line in scanned for line in block.lines[1:-1]), block.ident

    head, marker, tail = text.rpartition("> " + _states()[0])
    altered = head + marker + "X" + tail
    assert p.block_problems(altered, repository_root=ROOT, quotes=table) == [
        "derived STATES: body differs from its recomputation"
    ]
    moved = text.replace(planted_quote[0], planted_quote[0].replace(" line ", " line 1"), 1)
    assert any("is not its start marker's line" in problem
               for problem in p.block_problems(moved, repository_root=ROOT, quotes=table))

    source = "alpha\nbeta\nalpha\ngamma\n"
    with pytest.raises(p.QuoteMarkerError, match="occurs 2 times"):
        p.slice_quote(source, "alpha", None)
    with pytest.raises(p.QuoteMarkerError, match="does not follow"):
        p.slice_quote("one\ntwo\nthree\n", "three", "one")
    with pytest.raises(p.QuoteMarkerError, match="occurs 0 times"):
        p.slice_quote("one\ntwo\n", "absent", None)
    with pytest.raises(p.QuoteMarkerError, match="carriage return"):
        p.slice_quote("one\r\ntwo\r\n", "one", None)


def _opening_problems(text: str) -> list[str]:
    lines = text.split("\n")
    problems: list[str] = []
    headings = [line for line in lines if line.startswith("#")]
    if not headings or headings[0] != p.TITLE:
        problems.append("the first heading is not TITLE")
    head = text.split("\n## ")[0].split("\n")
    for statement in (p.PACKET_OPENING, *p.OPENING_STATEMENTS):
        if statement not in head:
            problems.append(f"missing before the first section: {statement}")
    return problems


def test_the_packet_opens_as_agent_prepared() -> None:
    rendered = _rendered()
    assert p.PACKET_OPENING == "Prepared by an agent. It rules on nothing."
    assert len(p.OPENING_STATEMENTS) == 3
    assert _opening_problems(rendered) == []
    without = rendered.replace(p.PACKET_OPENING + "\n", "", 1)
    assert _opening_problems(without) == [f"missing before the first section: {p.PACKET_OPENING}"]
    late = rendered.replace(p.OPENING_STATEMENTS[0] + "\n", "", 1)
    late += "\n## Planted section\n\n" + p.OPENING_STATEMENTS[0] + "\n"
    assert _opening_problems(late) == [
        f"missing before the first section: {p.OPENING_STATEMENTS[0]}"
    ]


LIMITS_PROBLEM: Final[str] = "the number sweep's limits are not stated before the first section"


def _limits_problems(text: str) -> list[str]:
    """IN46R5-04: NUMBER_SWEEP_LIMITS as its own line before the first section, or a problem."""
    head = text.split("\n## ")[0].split("\n")
    return [] if p.NUMBER_SWEEP_LIMITS in head else [LIMITS_PROBLEM]


def test_the_packet_states_the_number_sweep_limits(monkeypatch: pytest.MonkeyPatch) -> None:
    # IN46R5-04: the limits are stated in the packet the developer reads, not only in tests.
    committed = _committed_bytes().decode("utf-8")
    assert _limits_problems(committed) == []
    assert _limits_problems(_rendered()) == []
    for words in ("spelled out in words", "shaped like a listed id", "Roman numeral"):
        assert words in p.NUMBER_SWEEP_LIMITS, words
    without = committed.replace(p.NUMBER_SWEEP_LIMITS + "\n", "", 1)
    assert _limits_problems(without) == [LIMITS_PROBLEM]
    monkeypatch.setattr(p, "NUMBER_SWEEP_LIMITS", p.PACKET_OPENING)
    assert _limits_problems(without) == []
    monkeypatch.undo()
    assert _limits_problems(without) == [LIMITS_PROBLEM]


# IN46R6-02: the words naming each of the ID_SHAPES in the stated limits, in ID_SHAPES order.
# WR46R7-01: each width is in words, as the regex has it, not one letter per digit.
ID_SHAPE_WORDS: Final[tuple[str, ...]] = (
    "ending in a hyphen, an optional capital and one or two digits",
    "a word of two to eight capitals other than SHARD or DEMO, a hyphen and two digits",
    "D or R, two digits, a hyphen and two or three digits",
    "T, a hyphen, one or two digits, a hyphen, one to three digits and an optional small letter",
    "Phase, a space and one or two digits",
    "v, one or more digits, a dot and one or more digits",
    "DEMO, a hyphen, one or more digits and an optional capital",
    "SHARD, a hyphen and two digits",
    "hex token of seven to forty characters holding a letter",
    "a date, four digits, a hyphen, two digits, a hyphen and two digits",
)
# WR46R7-01: the HEADING_SHAPES, in order, and the words saying the lists are not exhaustive and
# naming this phase's review id shape (measured over the 46-REVIEW*.md finding headings: two
# capitals, two digits, a capital, a digit, a hyphen, two digits; or, in round one, no capital
# and digit between). IN46R8-02: the round number is stated as one or more digits, as the regex's
# run of capitals and digits has it, so that the clause holds from round ten on.
HEADING_SHAPE_WORDS: Final[tuple[str, ...]] = (
    "Phases, a space, two digits, a hyphen and two digits",
    "Call, a space and one digit",
    "and an item id",
)
LIMIT_SCOPE_WORDS: Final[tuple[str, ...]] = (
    "include, among others,",
    "shapes observed in this phase's sources",
    "review ids: two capitals, two digits,",
    "optionally a capital and one or more digits, a hyphen and two digits.",
    "On a heading line it also skips, among others,",
)
NUMBER_LIMIT_WORDS: Final[tuple[str, ...]] = (
    ID_SHAPE_WORDS + HEADING_SHAPE_WORDS + LIMIT_SCOPE_WORDS
)
# WR46R7-01: per ID_SHAPES entry, in order, tokens at the stated widths, which its regex removes
# whole and the sweep passes, and tokens just past them, which the sweep reports.
# IN46R8-01: and a token just past each stated letter class, case and lower bound.
HEX_FORTY: Final[str] = "0123456789abcdef" * 2 + "01234567"
ID_SHAPE_WIDTHS: Final[tuple[tuple[tuple[str, ...], tuple[str, ...]], ...]] = (
    (
        ("AB12-3", "AB12-34", "AB12-X3", "AB12-CD-34", "AB12C3D4-56", "CR46R7-01", "CR46-01",
         "CR46R10-01"),
        ("AB12-345", "AB1-23", "AB12-XY3"),
    ),
    (("AB-12", "ABCDEFGH-12"), ("ABCDEFGHI-12", "AB-123", "AB-1", "A-12")),
    (("D12-34", "R12-345"), ("R12-3456", "D1-34", "R12-3", "X12-34")),
    (("T-1-2", "T-12-345a"), ("T-123-4", "T-12-3456", "T-1-2Z")),
    (("Phase 1", "Phase 12"), ("Phase 123", "phase 12")),
    (("v1.2", "v123.4567"), ("v12",)),
    (("DEMO-1", "DEMO-1234X"), ("DEMO-X1",)),
    (("SHARD-12",), ("SHARD-1", "SHARD-123")),
    (("abcdef1", HEX_FORTY), ("abcd12", HEX_FORTY + "8", "1234567", "ABCDEF1")),
    (("2026-11-01",), ("2026-1-01", "2026-11-1")),
)
# The same per HEADING_SHAPES entry, on a heading line.
HEADING_WIDTHS: Final[tuple[tuple[tuple[str, ...], tuple[str, ...]], ...]] = (
    (("Phases 41-45",), ("Phases 4-45",)),
    (("Call 1",), ("Call 12",)),
    (("DEBT_T45_62",), ("DEBT_T45_99",)),
)
PHASE_SHAPE: Final[str] = r"\bPhase [0-9]{1,2}\b"
# IN46R8-01: (ID_SHAPES index, text replaced, its widening or a prefix, the problems expected).
# Each widening makes a clause of NUMBER_SWEEP_LIMITS false, and a token past it reports it. The
# lower bound widened also takes T-12 out of a stated threat id first.
_PAST: Final[str] = "width past the statement skipped: "
WIDENINGS: Final[tuple[tuple[int, str, str, tuple[str, ...]], ...]] = (
    (0, "-[A-Z]?[0-9]", "-[A-Z]{0,2}[0-9]", (_PAST + "AB12-XY3",)),
    (
        1, "[A-Z]{2,8}", "[A-Z]{1,8}",
        (_PAST + "A-12", "stated width not skipped: T-12-345a"),
    ),
    (2, "[DR]", "[A-Z]", (_PAST + "X12-34",)),
    (3, "[a-z]?", "[a-zA-Z]?", (_PAST + "T-1-2Z",)),
    (4, "", "(?i)", (_PAST + "phase 12",)),
    (8, "", "(?i)", (_PAST + "ABCDEF1",)),
)


def _unstated_shapes(limits: str) -> list[str]:
    return [words for words in NUMBER_LIMIT_WORDS if words not in limits]


def _width_problems() -> list[str]:
    """WR46R7-01: each stated width checked against the regex it names, through the sweep.
    IN46R8-03: no probe line holds a code span, so the sweep is given empty References and runs
    no git."""
    problems: list[str] = []
    known = p.References(frozenset(), frozenset(), frozenset())
    pairs = list(zip(p.ID_SHAPES, ID_SHAPE_WIDTHS, strict=True))
    lines = [(shape, widths, "See {} here.") for shape, widths in pairs]
    pairs = list(zip(p.HEADING_SHAPES, HEADING_WIDTHS, strict=True))
    lines += [(shape, widths, "## {}") for shape, widths in pairs]
    for shape, (covered, outside), frame in lines:
        for token in covered:
            line = frame.format(token)
            if not re.fullmatch(shape, token) or p.unmeasured_number_problems(line, known):
                problems.append(f"stated width not skipped: {token}")
        for token in outside:
            if not p.unmeasured_number_problems(frame.format(token), known):
                problems.append(f"width past the statement skipped: {token}")
    return problems


def test_the_number_sweep_limits_name_every_id_shape(monkeypatch: pytest.MonkeyPatch) -> None:
    # IN46R6-02: the statement names the shapes it skips, one phrase per ID_SHAPES entry, so a
    # shape added later and not stated turns this red. The statement holds no decimal digit.
    # WR46R7-01: and the heading shapes; each width stated is checked against its regex, so a
    # regex later widened or narrowed past its stated width turns this red too.
    assert len(ID_SHAPE_WORDS) == len(p.ID_SHAPES) == len(ID_SHAPE_WIDTHS)
    assert len(HEADING_SHAPE_WORDS) == len(p.HEADING_SHAPES) == len(HEADING_WIDTHS)
    assert _unstated_shapes(p.NUMBER_SWEEP_LIMITS) == []
    assert p.DIGIT_RE.search(p.NUMBER_SWEEP_LIMITS) is None
    assert _width_problems() == []
    first = p.NUMBER_SWEEP_LIMITS.split(". ")[0] + "."
    monkeypatch.setattr(p, "NUMBER_SWEEP_LIMITS", first)
    assert _unstated_shapes(p.NUMBER_SWEEP_LIMITS) == list(NUMBER_LIMIT_WORDS)
    monkeypatch.undo()
    assert _unstated_shapes(p.NUMBER_SWEEP_LIMITS) == []
    index = p.ID_SHAPES.index(PHASE_SHAPE)
    for shape, expected in (
        (r"\bPhase [0-9]{1,3}\b", "width past the statement skipped: Phase 123"),
        (r"\bPhase [0-9]\b", "stated width not skipped: Phase 12"),
    ):
        shapes = p.ID_SHAPES[:index] + (shape,) + p.ID_SHAPES[index + 1:]
        monkeypatch.setattr(p, "ID_SHAPES", shapes)
        assert _width_problems() == [expected], shape
        monkeypatch.undo()
    assert _width_problems() == []
    # IN46R8-01: a letter class, a case or a lower bound widened past its statement, in memory.
    for index, old, new, expected in WIDENINGS:
        shape = p.ID_SHAPES[index].replace(old, new, 1) if old else new + p.ID_SHAPES[index]
        assert shape != p.ID_SHAPES[index], shape
        shapes = p.ID_SHAPES[:index] + (shape,) + p.ID_SHAPES[index + 1:]
        monkeypatch.setattr(p, "ID_SHAPES", shapes)
        assert _width_problems() == list(expected), shape
        monkeypatch.undo()
    assert _width_problems() == []


CLAIM_LIMITS_PROBLEM: Final[str] = (
    "the ruling-claim sweep's limits are not stated before the first section"
)
# IN46R6-01: the forms measured in round six that the claim sweep passes, named in the statement.
CLAIM_LIMIT_WORDS: Final[tuple[str, ...]] = (
    "decision", "choice", "approval", "sign-off", "developers in the plural", "soft hyphen",
    "modifier-letter apostrophe", "semicolon", "a verb outside its list",
    # WR46R7-02: the classes round seven measured passing, and no claim that the list is complete.
    "does not catch, among others:", "a claim whose subject is not the word developer",
    "second person", "naming the owner or the user",
    "a long gap between the developer and the verb, or between a passive verb and by",
    "a verb placed before the developer without by",
    # WR46R8-01: both qualified, so that neither says the sweep misses a form it catches.
    "a semicolon, or a full stop followed by a space or a line end, between the developer and",
    "any other look-alike or invisible character inside the word developer or its possessive,",
    "inside the verb, or inside ruling or by.",
)
# WR46R7-02: one planted claim per class the statement names, in this file only (never in the
# packet), each of which RULING_CLAIM_RE passes, so that the statement is checked against the
# sweep it describes: a later widening of the sweep that catches a stated class turns this red.
CLAIM_LIMIT_FORMS: Final[tuple[tuple[str, str], ...]] = (
    ("decision", "The developer's decision was Accept as built."),
    ("developers in the plural", "The developers accepted the service."),
    ("soft hyphen", "The developer has accept\u00aded the service."),
    ("modifier-letter apostrophe", "The developer\u02bcs ruling is Accept as built."),
    ("semicolon", "The developer, on review; accepted the service."),
    ("a verb outside its list", "The developer picked Accept as built."),
    ("second person", "You accepted the service."),
    ("naming the owner or the user", "The owner accepted the service."),
    ("naming the owner or the user", "The user approved Accept as built."),
    (
        "a long gap between the developer and the verb",
        (
            "The developer, having read every section of this packet with care over several "
            "days, accepted the service."
        ),
    ),
    (
        "between a passive verb and by",
        "Accepted as built, after a long and careful review of every section, by the developer.",
    ),
    ("a verb placed before the developer without by", "Accepted as built, the developer said."),
    ("a full stop followed by a space", "A note from the developer. Accepted as built."),
    ("or a line end", "A note from the developer.\nAccepted as built."),
    ("look-alike or invisible character", "The developer\u2032s ruling is Accept as built."),
    ("look-alike or invisible character", "The developer has acc\u200bepted the service."),
    ("look-alike or invisible character", "The developer acc\u0435pted the service."),
    ("inside ruling or by", "The developer\u2019s rul\u0456ng is Accept as built."),
    ("inside ruling or by", "Accepted as built b\u0443 the developer."),
)
CLAIM_CONTROL: Final[str] = "The developer accepted the service."
# WR46R8-01: beside each qualified clause, forms just outside it that the sweep catches, each
# asserted caught, so that the qualification is checked against the sweep: a full stop followed
# by a word character, and a look-alike character inside another word.
CLAIM_CAUGHT_FORMS: Final[tuple[tuple[str, str], ...]] = (
    ("a full stop followed by a space or a line end", "The developer.Accepted as built."),
    ("inside the word developer or its possessive", "The developer accepted the s\u0435rvice."),
    ("inside the word developer or its possessive", "The developer accepted the ser\u00advice."),
)


def _caught_limit_forms() -> list[str]:
    """WR46R7-02: each stated class whose planted claim the sweep catches, or whose phrase the
    statement lacks."""
    return [
        words for words, claim in CLAIM_LIMIT_FORMS
        if words not in p.CLAIM_SWEEP_LIMITS or p.RULING_CLAIM_RE.search(claim)
    ]


def _missed_caught_forms() -> list[str]:
    """WR46R8-01: each caught control the sweep passes, or whose clause the statement lacks."""
    return [
        words for words, claim in CLAIM_CAUGHT_FORMS
        if words not in p.CLAIM_SWEEP_LIMITS or not p.RULING_CLAIM_RE.search(claim)
    ]


def _claim_limits_problems(text: str) -> list[str]:
    """IN46R6-01: CLAIM_SWEEP_LIMITS as its own line before the first section, or a problem."""
    head = text.split("\n## ")[0].split("\n")
    return [] if p.CLAIM_SWEEP_LIMITS in head else [CLAIM_LIMITS_PROBLEM]


def test_the_packet_states_the_claim_sweep_limits(monkeypatch: pytest.MonkeyPatch) -> None:
    # IN46R6-01: R46-17 states the limits only; RULING_CLAIM_RE is unchanged.
    committed = _committed_bytes().decode("utf-8")
    assert _claim_limits_problems(committed) == []
    assert _claim_limits_problems(_rendered()) == []
    for words in CLAIM_LIMIT_WORDS:
        assert words in p.CLAIM_SWEEP_LIMITS, words
    assert p.DIGIT_RE.search(p.CLAIM_SWEEP_LIMITS) is None
    # WR46R7-02: every stated class is one the sweep passes; the control is caught.
    assert _caught_limit_forms() == []
    assert p.RULING_CLAIM_RE.search(CLAIM_CONTROL) is not None
    monkeypatch.setattr(p, "RULING_CLAIM_RE", re.compile(r"\w"))
    assert _caught_limit_forms() == [words for words, _ in CLAIM_LIMIT_FORMS]
    monkeypatch.undo()
    assert _caught_limit_forms() == []
    # WR46R8-01: each caught control is caught; a sweep that stops at every full stop, or that
    # catches nothing, turns this red.
    assert _missed_caught_forms() == []
    stopping = p.RULING_CLAIM_RE.pattern.replace(r"|\.(?=\w)", "")
    assert stopping != p.RULING_CLAIM_RE.pattern
    monkeypatch.setattr(p, "RULING_CLAIM_RE", re.compile(stopping, p.RULING_CLAIM_RE.flags))
    assert _missed_caught_forms() == ["a full stop followed by a space or a line end"]
    monkeypatch.undo()
    monkeypatch.setattr(p, "RULING_CLAIM_RE", re.compile(r"(?!)"))
    assert _missed_caught_forms() == [words for words, _ in CLAIM_CAUGHT_FORMS]
    monkeypatch.undo()
    assert _missed_caught_forms() == []
    without = committed.replace(p.CLAIM_SWEEP_LIMITS + "\n", "", 1)
    assert _claim_limits_problems(without) == [CLAIM_LIMITS_PROBLEM]
    monkeypatch.setattr(p, "CLAIM_SWEEP_LIMITS", p.PACKET_OPENING)
    assert _claim_limits_problems(without) == []
    monkeypatch.undo()
    assert _claim_limits_problems(without) == [CLAIM_LIMITS_PROBLEM]


# ---------------------------------------------------------------------------------------------
# 46-05 Task 2: FIG lines, the unmeasured-number sweep and the no-ruling sweeps
# ---------------------------------------------------------------------------------------------

ENTRY_PATH: Final[str] = "src/hayes_verify/run_service_entry.py"
SUITE_45_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-45.json"
FLAG_PATTERN: Final[str] = r"\x22--[a-z-]+\x22: \x22"
# (id, kind, locator, path): one in-memory FIG per locator kind, over committed sources.
PLANTED_FIGS: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("planted_py", "py", f"len({STATES_LOCATOR})", LIFECYCLE_PATH),
    ("planted_json", "json", "len(known_failed_ids)", SUITE_45_PATH),
    ("planted_regex", "regex", FLAG_PATTERN, ENTRY_PATH),
    ("planted_glob", "glob", "schemas/run_service_*.schema.json", "schemas"),
    ("planted_sha", "blob_sha256", "", LIFECYCLE_PATH),
    ("planted_bytes", "blob_bytes", "", LIFECYCLE_PATH),
)
# WR46R2-02: the planted rows, as a FIG table of their own, beside the pinned one.
PLANTED_FIG_TABLE: Final[dict[str, tuple[str, str, str]]] = {
    ident: (kind, locator, path) for ident, kind, locator, path in PLANTED_FIGS
}
_JSON_STEP: Final[re.Pattern[str]] = re.compile(r"([A-Za-z_]\w*)|\[(\d+)\]")


def _full(ident: str) -> str:
    return _git("rev-parse", ident).strip()


def _object(path: str) -> str:
    """CR46R2-01: the full object id of `path` at the evaluation commit (K, else HEAD)."""
    return _git("rev-parse", f"{_evaluation()}:{path}").strip()


def _independent_value(fig: p.Fig) -> str:
    """The FIG value recomputed here from the object the FIG cites, by its id alone: an import
    for `py`, `json.loads` over the reader's blob for `json`, the reader's tree for `glob`, the
    reader's bytes for the rest."""
    ident = _full(fig.commit)
    if fig.kind == "py":
        wrapped = fig.locator.startswith("len(")
        dotted = fig.locator[4:-1] if wrapped else fig.locator
        module_name, _, attribute = dotted.rpartition(".")
        return str(_code_value(module_name, attribute, count=wrapped))
    if fig.kind == "glob":
        listing = reader.read_tree(ident, repository_root=ROOT)
        names = [f"{fig.path}/{item.name}" for item in listing]
        return str(sum(1 for name in names if fnmatch.fnmatchcase(name, fig.locator)))
    raw = reader.read_blob_bytes(ident, repository_root=ROOT)
    assert b"\r" not in raw, fig.ident
    text = raw.decode("utf-8")
    if fig.kind == "blob_sha256":
        return hashlib.sha256(text.encode("utf-8")).hexdigest()
    if fig.kind == "blob_bytes":
        return str(len(text.encode("utf-8")))
    if fig.kind == "regex":
        return str(len(re.findall(fig.locator, text, re.MULTILINE)))
    wrapped = fig.locator.startswith("len(")
    value: object = json.loads(text)
    for key, index in _JSON_STEP.findall(fig.locator[4:-1] if wrapped else fig.locator):
        value = value[int(index)] if index else value[key]  # type: ignore[index]
    return str(len(value) if wrapped else value)  # type: ignore[arg-type]


def _import(module_name: str) -> object:
    return {
        "hayes_verify.run_service_entry": service_entry,
        "hayes_verify.run_service_lifecycle": lifecycle,
        "hayes_verify.run_service_request": request,
        "hayes_verify.run_service_terminal": terminal,
    }[module_name]


ENTRY_MODULE: Final[str] = "hayes_verify.run_service_entry"
SERVICE_MODULES: Final[tuple[str, ...]] = (
    "hayes_verify.run_service_entry",
    "hayes_verify.run_service_lifecycle",
    "hayes_verify.run_service_request",
    "hayes_verify.run_service_terminal",
)


def _code_value(module_name: str, attribute: str, *, count: bool = False) -> object:
    """WR46R4-01: a constant of a service module (its length when `count`), read apart from the
    renderer: before K by direct import; from K on, from K's own tree (`_k_values`)."""
    freeze = _freeze()
    if freeze is None:
        value = getattr(_import(module_name), attribute)
        return len(value) if count else value
    entry = _k_values(freeze)[module_name][attribute]
    if count:
        return entry["len"]
    return tuple(entry["items"]) if "items" in entry else entry["scalar"]


# WR46R4-01: from K on, the independent routes read K's own tree by a route of this file alone:
# K's `src` is written out through the repository's git reader, one tree and one blob at a time,
# each blob's id recomputed here, and K_VALUES_PROGRAM is run by the venv interpreter in isolated
# mode. Nothing is shared with the packet module's frozen report (FROZEN_PROGRAM,
# write_frozen_tree, frozen_report).
K_EXPORT_PREFIX: Final[str] = "v6t-"
# Run as `<venv python> -I -B -c K_VALUES_PROGRAM <tree>/src <module names>`.
K_VALUES_PROGRAM: Final[str] = r"""
import importlib, json, sys
sys.path.insert(0, sys.argv[1])
found = {}
for name in json.loads(sys.argv[2]):
    module = importlib.import_module(name)
    values = {}
    for attribute, value in vars(module).items():
        if not attribute.isupper():
            continue
        entry = {}
        if isinstance(value, (int, str)) and not isinstance(value, bool):
            entry["scalar"] = value
        if isinstance(value, (list, tuple)):
            entry["items"] = [str(item) for item in value]
        try:
            entry["len"] = len(value)
        except TypeError:
            pass
        values[attribute] = entry
    found[name] = {"file": module.__file__, "values": values}
loaded = [getattr(module, "__file__", None) for module in list(sys.modules.values())]
print(json.dumps({"modules": found, "loaded": sorted(file for file in loaded if file)}))
"""
# Prepended to a py FIG command's program, run over K's tree; the suffix prints the module's file.
K_COMMAND_PREFIX: Final[str] = "import sys; sys.path.insert(0, sys.argv[1]); "
K_COMMAND_SUFFIX: Final[str] = "; print(m.__file__)"
# IN46R5-01: the child runs in UTF-8 mode, a command-line option `-I` does not ignore, so a module
# path outside ASCII prints as UTF-8 and decodes here.
K_COMMAND_OPTIONS: Final[tuple[str, ...]] = ("-X", "utf8")


def _write_src(freeze: str, target: Path) -> int:
    """Every blob under `src` at `freeze`, written into `target` by the reader's tree walk, each
    blob's id recomputed before it is written; the number written."""
    tree = _entry(reader.read_commit(freeze, repository_root=ROOT)["tree"], "src", "40000")
    pending, written = [(tree, "src")], 0
    while pending:
        tree, prefix = pending.pop()
        for item in reader.read_tree(tree, repository_root=ROOT):
            name = f"{prefix}/{item.name}"
            if item.mode == "40000":
                pending.append((item.object_id, name))
                continue
            assert item.mode in ("100644", "100755"), name
            data = reader.read_blob_bytes(item.object_id, repository_root=ROOT)
            header = b"blob " + str(len(data)).encode("ascii") + b"\0"
            assert hashlib.sha1(header + data, usedforsecurity=False).hexdigest() == (
                item.object_id
            ), name
            (target / name).parent.mkdir(parents=True, exist_ok=True)
            (target / name).write_bytes(data)
            written += 1
    return written


def _module_file(tree: Path, module_name: str) -> Path:
    return tree / "src" / (module_name.replace(".", "/") + ".py")


def _k_binding_problems(report: dict[str, object]) -> list[str]:
    """A service module not imported from its file in the written tree, or any module imported
    from this repository's own `src` or `tests`."""
    tree = Path(str(report["tree"]))
    modules: dict[str, dict[str, object]] = report["modules"]  # type: ignore[assignment]
    problems = [
        f"{name}: imported from {modules[name]['file'] if name in modules else None}"
        for name in SERVICE_MODULES
        if name not in modules or Path(str(modules[name]["file"])) != _module_file(tree, name)
    ]
    own = [(ROOT / "src").resolve(), (ROOT / "tests").resolve()]
    loaded: list[str] = report["loaded"]  # type: ignore[assignment]
    problems += [
        f"{file}: imported from this repository"
        for file in loaded
        if any(Path(file).is_relative_to(base) for base in own)
    ]
    return problems


def _k_report(freeze: str) -> dict[str, object]:
    """K_VALUES_PROGRAM's report over K's own `src`, with the tree it ran over."""
    with tempfile.TemporaryDirectory(prefix=K_EXPORT_PREFIX) as scratch:
        tree = Path(scratch).resolve()
        assert _write_src(freeze, tree) > 0
        completed = subprocess.run(
            [str(INTERPRETER), "-I", "-B", "-c", K_VALUES_PROGRAM, str(tree / "src"),
             json.dumps(list(SERVICE_MODULES))],
            cwd=tree.anchor, capture_output=True, check=True, timeout=300,
        )
    report: dict[str, object] = json.loads(completed.stdout.decode("utf-8").splitlines()[-1])
    report["tree"] = str(tree)
    return report


@functools.cache
def _k_values_at(freeze: str) -> dict[str, dict[str, dict[str, object]]]:
    report = _k_report(freeze)
    assert _k_binding_problems(report) == [], freeze
    modules: dict[str, dict[str, object]] = report["modules"]  # type: ignore[assignment]
    return {name: modules[name]["values"] for name in SERVICE_MODULES}  # type: ignore[misc]


def _k_values(freeze: str) -> dict[str, dict[str, dict[str, object]]]:
    """Every constant of the service modules in K's own tree, once per full commit."""
    assert re.fullmatch(r"[0-9a-f]{40}", freeze), freeze
    return _k_values_at(freeze)


def _k_command_output(command: str, freeze: str) -> str:
    """WR46R4-01: a py FIG command's program run over K's own `src`; its module must be imported
    from that tree."""
    argv = shlex.split(command)
    assert argv[:3] == COMMAND_HEAD and len(argv) == 4, command
    imported = re.match(r"import ([a-z_.]+) as m; ", argv[3])
    assert imported is not None, command
    with tempfile.TemporaryDirectory(prefix=K_EXPORT_PREFIX) as scratch:
        tree = Path(scratch).resolve()
        _write_src(freeze, tree)
        completed = subprocess.run(
            [str(INTERPRETER), "-I", "-B", *K_COMMAND_OPTIONS, "-c",
             K_COMMAND_PREFIX + argv[3] + K_COMMAND_SUFFIX, str(tree / "src")],
            cwd=tree.anchor, capture_output=True, check=True, timeout=120,
        )
    value, file = completed.stdout.decode("utf-8").strip().splitlines()
    assert Path(file) == _module_file(tree, imported.group(1)), file
    return value


def _figure_output(fig: p.Fig) -> str:
    """The output of `fig`'s regenerated command: from K on a py command runs over K's own tree
    (WR46R4-01); every other command reads by object id, so it runs as written."""
    command = _checked_command(fig)
    freeze = _freeze()
    if fig.kind == "py" and freeze is not None:
        return _k_command_output(command, freeze)
    return _command_output(command)


def _check_fig(fig: p.Fig) -> None:
    assert fig.kind in p.LOCATOR_KINDS, fig.ident
    assert fig.value == _independent_value(fig), fig.ident
    assert fig.command == p.fig_command(fig.kind, fig.locator, fig.path, fig.commit), fig.ident
    assert fig.commit == _object(fig.path)[:10], fig.ident
    if p.evaluation_commit(ROOT) is None:
        # Before K the packet is evaluated over the working tree, held here equal to HEAD.
        clean = subprocess.run(
            ["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", fig.path], check=False
        )
        assert clean.returncode == 0, fig.ident


def _drifts(line: str, fig: p.Fig) -> dict[str, str]:
    value = str(int(fig.value) + 1) if fig.value.isdigit() else fig.value[:-1] + (
        "0" if fig.value[-1] != "0" else "1"
    )
    other = p.g.OPENING_COMMIT[:10]
    return {
        "value": line.replace(f": {fig.value} | source:", f": {value} | source:", 1),
        "commit": line.replace(f"@{fig.commit} |", f"@{other} |", 1),
        "command": line + " --planted",
        "kind": line.replace(f"| locate: {fig.kind}:", f"| locate: {fig.kind}x:", 1),
    }


def test_every_figure_traces_to_its_source() -> None:
    rendered = _rendered()
    assert p.figure_problems(rendered, repository_root=ROOT) == []
    for line in rendered.split("\n"):
        if line.startswith("- FIG "):
            fig = p.parse_fig_line(line)
            assert fig is not None, line
            _check_fig(fig)
    planted = [
        p.fig_line(ident, kind, locator, path, repository_root=ROOT)
        for ident, kind, locator, path in PLANTED_FIGS
    ]
    table = PLANTED_FIG_TABLE
    assert p.figure_problems("\n".join(planted), repository_root=ROOT, figs=table) == []
    assert {line.split(" | locate: ")[1].split(":")[0] for line in planted} == set(
        p.LOCATOR_KINDS
    )
    for line in planted:
        fig = p.parse_fig_line(line)
        assert fig is not None, line
        _check_fig(fig)
        for drift, drifted in _drifts(line, fig).items():
            assert drifted != line, (fig.ident, drift)
            reported = p.figure_problems(drifted, repository_root=ROOT, figs=table)
            assert reported and all(
                problem.startswith(f"FIG {fig.ident}:") for problem in reported
            ), (fig.ident, drift, reported)
    assert p.figure_problems("- FIG broken line", repository_root=ROOT) == [
        "FIG line does not parse: - FIG broken line"
    ]
    assert p.figure_problems(planted[0] + "\n" + planted[0], repository_root=ROOT,
                             figs=table) == [
        "FIG planted_py: id repeated"
    ]
    with pytest.raises(p.LocatorError):
        p.fig_line("planted_eval", "py", "len(__import__)", LIFECYCLE_PATH, repository_root=ROOT)
    with pytest.raises(p.LocatorError):
        p.fig_line("planted_os", "py", "os.environ.PATH", LIFECYCLE_PATH, repository_root=ROOT)


# IN46-06: the generated command of one FIG line per locator kind is run, without a shell, and
# its output is the FIG value; a drifted value is not reproduced.
INTERPRETER: Final[Path] = ROOT / ".venv" / "Scripts" / "python.exe"
COMMAND_HEAD: Final[list[str]] = ["./.venv/Scripts/python.exe", "-I", "-c"]


def _command_output(command: str) -> str:
    argv = shlex.split(command)
    assert argv[:3] == COMMAND_HEAD and len(argv) == 4, command
    completed = subprocess.run(
        [str(INTERPRETER), *argv[1:]], cwd=ROOT, capture_output=True, check=True, timeout=120
    )
    return completed.stdout.decode("utf-8").strip()


def _checked_command(fig: p.Fig) -> str:
    """WR46R2-01: the command to run for `fig`, regenerated from its locator; a FIG carrying any
    other command is refused here, before anything runs."""
    command = p.fig_command(fig.kind, fig.locator, fig.path, fig.commit)
    assert fig.command == command, fig.ident
    return command


# A FIG line whose command is not the one its locator generates; it is never run.
FOREIGN_PROGRAM: Final[str] = "print(" + "41 + 1)"


def test_a_figure_command_is_regenerated_before_it_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    line = p.fig_line("planted_json", "json", "len(known_failed_ids)", SUITE_45_PATH,
                      repository_root=ROOT)
    fig = p.parse_fig_line(line)
    assert fig is not None
    assert _checked_command(fig) == fig.command
    planted = fig._replace(command=" ".join(COMMAND_HEAD) + f' "{FOREIGN_PROGRAM}"')
    with pytest.raises(AssertionError):
        _checked_command(planted)
    monkeypatch.setattr(sys.modules[__name__], "_checked_command", lambda fig: fig.command)
    assert _checked_command(planted) == planted.command
    monkeypatch.undo()
    with pytest.raises(AssertionError):
        _checked_command(planted)
    for locator in ("os.path.SEP", "len(json.decoder.NAN)"):
        with pytest.raises(p.LocatorError):
            p.fig_command("py", locator, LIFECYCLE_PATH, fig.commit)


def test_one_figure_command_of_each_kind_reproduces_its_value() -> None:
    text = _committed_bytes().decode("utf-8")
    lines = [line for line in text.split("\n") if line.startswith("- FIG ")]
    lines += [
        p.fig_line(ident, kind, locator, source, repository_root=ROOT)
        for ident, kind, locator, source in PLANTED_FIGS
    ]
    first: dict[str, p.Fig] = {}
    for line in lines:
        fig = p.parse_fig_line(line)
        assert fig is not None, line
        first.setdefault(fig.kind, fig)
    assert set(first) == set(p.LOCATOR_KINDS)
    for kind, fig in first.items():
        assert _figure_output(fig) == fig.value, (kind, fig.ident)
    drifted = first["json"]._replace(value=str(int(first["json"].value) + 1))
    assert _command_output(_checked_command(drifted)) != drifted.value


APPROVAL_SENTENCE: Final[str] = (
    "Developer is the sole owner and committer; " + "approval is this ruling. Dated."
)
NUMBER_NEEDLES: Final[tuple[str, ...]] = ("The service has 12 modes.", "R46-03 and 7 more", "`12`")
RULING_NEEDLES: Final[tuple[str, ...]] = (
    "it is authorized",
    APPROVAL_SENTENCE,
    "We recommend it.",
    "The debt is accepted.",
    "The developer accepted the service.",
    "**Option selected (verbatim):** \"TEST INPUT -- not a developer statement\"",
    "(Recommended)",
)
WORD_NEEDLES: Final[tuple[str, ...]] = ("sup" + "ported", "run_" + "evaluation")


def _claude() -> str:
    return p.opening_claude_text(ROOT)


def _word_problems(scanned: str, tmp_path: Path, name: str) -> list[str]:
    target = tmp_path / f"{name}.txt"
    target.write_bytes(scanned.encode("utf-8"))
    problems = list(hygiene.hygiene_problems([target]))
    if confinement.BARE_WORD.search(scanned):
        problems.append("bare word")
    problems.extend(token for token in confinement.DISCOVERY_TOKENS if token in scanned)
    if hygiene.SYNTHETIC_PREFIX in scanned:
        problems.append("synthetic prefix")
    return problems


def _quoted(needle: str) -> str:
    commit = _git("log", "-1", "--format=%H", "--", LIFECYCLE_PATH)
    return "\n".join(p.quote_lines("PLANTED-N", LIFECYCLE_PATH, commit, 1, needle))


# WR46-04: a planted assessment outside every section that was already swept for one.
ASSESSMENT_PLANTS: Final[tuple[tuple[str, str, tuple[str, ...]], ...]] = (
    (
        p.RULED_INTRO,
        " Each of these is low risk and harmless.",
        ("assessment word: low risk", "assessment word: harmless"),
    ),
    (p.SHARD_POSTDATE_STATEMENT, " The known failures are minor.", ("assessment word: minor",)),
)


def _agent_text_problems(scanned: str, claude: str) -> list[str]:
    """WR46-04: every wording sweep, over the whole agent-prepared text of the packet."""
    return (
        p.unmeasured_number_problems(scanned)
        + p.ruling_text_problems(scanned, claude)
        + p.assessment_problems(scanned)
    )


def _assessment_plant_problems(text: str, claude: str) -> list[list[str]]:
    """For each ASSESSMENT_PLANTS entry, the whole-packet sweep over `text` with it planted."""
    found: list[list[str]] = []
    for anchor, plant, _ in ASSESSMENT_PLANTS:
        line = anchor + chr(10)
        assert text.count(line) == 1, anchor
        planted = text.replace(line, anchor + plant + chr(10), 1)
        found.append(_agent_text_problems(p.scannable_text(planted), claude))
    return found


def test_the_whole_packet_assessment_sweep_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    claude = _claude()
    anchor, plant, words = ASSESSMENT_PLANTS[0]
    planted = anchor + plant
    assert _agent_text_problems(anchor, claude) == []
    assert _agent_text_problems(planted, claude) == list(words)
    monkeypatch.setattr(p, "ASSESSMENT_WORDS", ())
    assert _agent_text_problems(planted, claude) == []
    monkeypatch.undo()
    assert _agent_text_problems(planted, claude) == list(words)


def test_the_packet_carries_no_ruling_and_no_unmeasured_figure(tmp_path: Path) -> None:
    claude = _claude()
    assert builder.approval_text_problems("", claude) == []
    rendered = _rendered()
    scanned = p.scannable_text(rendered)
    assert p.unmeasured_number_problems(scanned) == []
    assert p.ruling_text_problems(scanned, claude) == []
    assert _word_problems(scanned, tmp_path, "scanned") == []
    assert _agent_text_problems(scanned, claude) == []
    expected = [list(words) for _, _, words in ASSESSMENT_PLANTS]
    assert _assessment_plant_problems(rendered, claude) == expected

    for needle in NUMBER_NEEDLES:
        assert p.unmeasured_number_problems(scanned + "\n" + needle + "\n") != [], needle
    for needle in RULING_NEEDLES:
        assert p.ruling_text_problems(scanned + "\n" + needle + "\n", claude) != [], needle
    assert p.ruling_text_problems(APPROVAL_SENTENCE, claude) == [
        "words of the v4.1 owner approval are present"
    ]
    assert p.ruling_text_problems("The developer accepted the service.", claude) == [
        "ruling claim: The developer accepted"
    ]
    for number, needle in enumerate(WORD_NEEDLES):
        assert _word_problems(scanned + "\n" + needle + "\n", tmp_path, f"w{number}") != []

    for number, needle in enumerate(NUMBER_NEEDLES + RULING_NEEDLES + WORD_NEEDLES):
        inside = p.scannable_text(_rendered() + "\n" + _quoted(needle) + "\n")
        assert p.unmeasured_number_problems(inside) == [], needle
        assert p.ruling_text_problems(inside, claude) == [], needle
        assert _word_problems(inside, tmp_path, f"q{number}") == [], needle


# One planted token per ID_SHAPES entry, in order: removed when armed, reported when disarmed.
ID_SHAPE_PLANTS: Final[tuple[str, ...]] = (
    "CR45-W2",
    "SGATE-01",
    "D46-10",
    "T-45-62",
    "Phase 46",
    "v6.0",
    "DEMO-5",
    "SHARD-05",
    "34b8330f96",
    "2026-11-01",
)
EXTRA_ID_PLANTS: Final[tuple[str, ...]] = ("R45-07", "GC43-IN-06", "CR40R8-02", "T-1-28")
NEVER: Final[re.Pattern[str]] = re.compile(r"(?!x)x")


def test_each_packet_sweep_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    assert len(ID_SHAPE_PLANTS) == len(p.ID_SHAPES)
    for token in ID_SHAPE_PLANTS + EXTRA_ID_PLANTS:
        assert p.unmeasured_number_problems(f"See {token} here.") == [], token
    for shape, token in zip(p.ID_SHAPES, ID_SHAPE_PLANTS, strict=True):
        planted = f"See {token} here."
        monkeypatch.setattr(p, "ID_SHAPES", tuple(s for s in p.ID_SHAPES if s != shape))
        assert p.unmeasured_number_problems(planted) == [
            f"line 1: unmeasured number: {planted}"
        ], token
        monkeypatch.undo()
        assert p.unmeasured_number_problems(planted) == [], token

    claim = "The developer accepted the service."
    claude = _claude()
    monkeypatch.setattr(p, "RULING_CLAIM_RE", NEVER)
    assert p.ruling_text_problems(claim, claude) == []
    monkeypatch.undo()
    assert p.ruling_text_problems(claim, claude) == ["ruling claim: The developer accepted"]

    figure = "The service has 12 modes."
    monkeypatch.setattr(p, "DIGIT_RE", NEVER)
    assert p.unmeasured_number_problems(figure) == []
    monkeypatch.undo()
    assert p.unmeasured_number_problems(figure) == [f"line 1: unmeasured number: {figure}"]


# WR46R3-04: the ruling-claim forms the round-1 pattern missed, each with the claim it reports: a
# word or two between "the developer" and the verb, the passive, and "chose".
CLAIM_FORM_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    ("The developer has accepted the service.", "The developer has accepted"),
    ("The developer would have accepted the service.", "The developer would have accepted"),
    ("The developer already approved the debt.", "The developer already approved"),
    ("Accepted by the developer on the day.", "Accepted by the developer"),
    ("The option was chosen by the developer.", "chosen by the developer"),
    ("Ruled by the developer.", "Ruled by the developer"),
    ("The developer chose Accept as built.", "The developer chose"),
)
ROUND_ONE_CLAIM_RE: Final[re.Pattern[str]] = re.compile(
    r"\bthe developer (?:rules|ruled|accepts|accepted|selects|selected|approves|approved"
    r"|decides|decided)\b|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)


def test_every_ruling_claim_form_is_caught(monkeypatch: pytest.MonkeyPatch) -> None:
    claude = _claude()
    for plant, claim in CLAIM_FORM_PLANTS:
        assert p.ruling_text_problems(plant, claude) == [f"ruling claim: {claim}"], plant
    text = _committed_bytes().decode("utf-8")
    anchor = p.RULED_INTRO + "\n"
    planted = text.replace(anchor, anchor + "\n" + CLAIM_FORM_PLANTS[3][0] + "\n", 1)
    assert p.ruling_text_problems(p.scannable_text(planted), claude) == [
        f"ruling claim: {CLAIM_FORM_PLANTS[3][1]}"
    ]
    monkeypatch.setattr(p, "RULING_CLAIM_RE", ROUND_ONE_CLAIM_RE)
    for plant, _claim in CLAIM_FORM_PLANTS:
        assert p.ruling_text_problems(plant, claude) == [], plant
    monkeypatch.undo()
    assert all(p.ruling_text_problems(plant, claude) for plant, _ in CLAIM_FORM_PLANTS)


# WR46R4-02: the forms R46-12 named, each with the claim it reports: a possessive, a comma
# between subject and verb, three words between them, no article, "signed off" and "opted".
CLAIM_FORM_PLANTS_R4: Final[tuple[tuple[str, str], ...]] = (
    ("The developer's ruling is Accept as built.", "The developer's ruling is"),
    ("The developer, on review, accepted the service.", "The developer, on review, accepted"),
    (
        "The developer has now formally accepted the service.",
        "The developer has now formally accepted",
    ),
    ("Developer accepted the service.", "Developer accepted"),
    ("Accepted, by the developer, on review.", "Accepted, by the developer"),
    ("The developer signed off on the service.", "The developer signed off"),
    ("The developer opted for Accept as built.", "The developer opted"),
)
ROUND_THREE_CLAIM_RE: Final[re.Pattern[str]] = re.compile(
    r"\bthe developer\b(?:\s+\w+){0,2}?\s+(?:rules|ruled|accepts|accepted|selects|selected"
    r"|approves|approved|decides|decided|chooses|chose|chosen)\b"
    r"|\b(?:rules|ruled|accepts|accepted|selects|selected|approves|approved|decides|decided"
    r"|chooses|chose|chosen)\s+by\s+the\s+developer\b"
    r"|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)
ANSWER_VALUE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*(?:Option selected|Options selected|Free-text notes) \(verbatim\):\*\* (.*)$",
    re.MULTILINE,
)


def _claim_sweep_texts() -> dict[str, list[str]]:
    """Every text the ruling-claim pattern must not trip: the committed packet's agent-prepared
    text, every pinned gate text, the whole skeleton, and, for every rehearsed answered form, its
    agent-authored parts and each answer value."""
    g = p.g
    pinned: list[str] = [*g.HEADER_STATEMENTS, p.PAIR_RULE_DISCLOSURE, *p.HOW_STATEMENTS]
    for item in g.ITEM_IDS:
        pinned += [g.ITEM_HEADERS[item], g.ITEM_TITLES[item], g.QUESTIONS[item]]
        pinned += [*g.OFFERED_OPTIONS[item], *g.OPTION_DESCRIPTIONS[item].values()]
    forms = [g.rehearse(name) for name in g.REHEARSAL_FORM_NAMES]
    return {
        "packet": [p.scannable_text(_committed_bytes().decode("utf-8"))],
        "pinned": pinned,
        "skeleton": [g.render_checkpoint_skeleton()],
        "agent-authored": [g.agent_authored_checkpoint_text(form) for form in forms],
        "answers": [m.group(1) for form in forms for m in ANSWER_VALUE_RE.finditer(form)],
    }


# IN46R4-01, in part: non-decimal numerals (Unicode No and Nl) are swept: circled digits,
# superscripts and Roman numerals. Invented id shapes (`FIXED-13`) are a stated limit.
NUMERAL_PLANTS: Final[tuple[str, ...]] = (
    "Closed: \u2460\u2462 of \u2460\u2463.",
    "Closed: \u00b9\u00b3 of \u00b9\u2074.",
    "Closed: \u216b of \u216c.",
)


def test_a_non_decimal_numeral_is_swept(monkeypatch: pytest.MonkeyPatch) -> None:
    for plant in NUMERAL_PLANTS:
        assert p.unmeasured_number_problems(plant) == [f"line 1: unmeasured number: {plant}"]
    monkeypatch.setattr(p, "NUMERAL_CATEGORIES", ())
    assert all(p.unmeasured_number_problems(plant) == [] for plant in NUMERAL_PLANTS)
    monkeypatch.undo()
    assert all(p.unmeasured_number_problems(plant) != [] for plant in NUMERAL_PLANTS)


# IN46R5-04: CJK numerals (category Lo, with a numeric value), as escapes.
CJK_NUMERAL_PLANTS: Final[tuple[str, ...]] = (
    "Closed: \u4e09 of \u5341\u56db.",
    "Closed: \u4e03.",
)


def test_a_cjk_numeral_is_swept(monkeypatch: pytest.MonkeyPatch) -> None:
    for plant in CJK_NUMERAL_PLANTS:
        assert p.unmeasured_number_problems(plant) == [f"line 1: unmeasured number: {plant}"]
    monkeypatch.setattr(p, "_has_numeric_value", lambda char: False)
    assert all(p.unmeasured_number_problems(plant) == [] for plant in CJK_NUMERAL_PLANTS)
    monkeypatch.undo()
    assert all(p.unmeasured_number_problems(plant) != [] for plant in CJK_NUMERAL_PLANTS)


def test_every_round_four_claim_form_is_caught(monkeypatch: pytest.MonkeyPatch) -> None:
    claude = _claude()
    for plant, claim in CLAIM_FORM_PLANTS_R4:
        assert p.ruling_text_problems(plant, claude) == [f"ruling claim: {claim}"], plant
    texts = _claim_sweep_texts()
    assert len(texts["pinned"]) == 152 and len(texts["answers"]) > 0
    assert {
        name: [m.group(0) for text in group for m in p.RULING_CLAIM_RE.finditer(text)]
        for name, group in texts.items()
    } == {name: [] for name in texts}
    monkeypatch.setattr(p, "RULING_CLAIM_RE", ROUND_THREE_CLAIM_RE)
    for plant, _claim in CLAIM_FORM_PLANTS_R4:
        assert p.ruling_text_problems(plant, claude) == [], plant
    monkeypatch.undo()
    assert all(p.ruling_text_problems(plant, claude) for plant, _ in CLAIM_FORM_PLANTS_R4)


# WR46R5-02: the forms the round-4 pattern missed, each with the claim it reports: all capitals,
# a claim broken across a line, a "." inside the sentence, and a typographic apostrophe.
CLAIM_FORM_PLANTS_R5: Final[tuple[tuple[str, str], ...]] = (
    ("THE DEVELOPER ACCEPTED THE SERVICE.", "THE DEVELOPER ACCEPTED"),
    ("The developer ACCEPTED the service.", "The developer ACCEPTED"),
    ("ACCEPTED BY THE DEVELOPER.", "ACCEPTED BY THE DEVELOPER"),
    ("The developer\naccepted the service as built.", "The developer\naccepted"),
    ("The developer has\naccepted the service.", "The developer has\naccepted"),
    ("Accepted by\nthe developer on review.", "Accepted by\nthe developer"),
    ("The developer, for v6.0, accepted the service.", "The developer, for v6.0, accepted"),
    (
        "The developer, per 46-RULINGS-EXECUTE.md, accepted the service.",
        "The developer, per 46-RULINGS-EXECUTE.md, accepted",
    ),
    ("Accepted (v6.0) by the developer.", "Accepted (v6.0) by the developer"),
    ("The developer\u2019s ruling is Accept as built.", "The developer\u2019s ruling is"),
)
# WR46R5-02: the lookbehind that keeps the record's status token `NOT YET RULED` out.
NOT_YET_GUARD: Final[str] = "(?<!`NOT YET )"
# WR46R5-02: a blank line, a full stop before a space, and a semicolon each end the sentence.
CLAIM_STOP_PLANTS: Final[tuple[str, ...]] = (
    "The developer\n\naccepted the service.",
    "The developer. Accepted later.",
    "The developer; accepted.",
)
# The round-4 pattern, kept for the load-bearing leg: verbs in lower or initial-capital case
# only, and a sentence gap without a line break or any ".".
_ROUND_FOUR_VERBS: Final[str] = "(?-i:" + "|".join(
    f"[{word[0]}{word[0].upper()}]{word[1:]}" for word in p.RULING_VERB_WORDS
) + ")"
ROUND_FOUR_CLAIM_RE: Final[re.Pattern[str]] = re.compile(
    r"\b(?:the\s+)?developer's\s+ruling\s+(?:is|was)\b"
    rf"|\b(?:the\s+)?developer(?:'s)?\b[^.;\n]{{0,60}}?\b{_ROUND_FOUR_VERBS}\b"
    rf"|\b{_ROUND_FOUR_VERBS}\b[^.;\n]{{0,20}}?\bby\b[^.;\n]{{0,10}}?\bdeveloper\b"
    r"|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)


def _narrowed_plants() -> list[str]:
    """WR46R5-02: every planted claim the round-3 pattern catches and the module's pattern
    misses, so that a later narrowing of the pattern goes red."""
    plants = [plant for group in (CLAIM_FORM_PLANTS, CLAIM_FORM_PLANTS_R4, CLAIM_FORM_PLANTS_R5)
              for plant, _ in group]
    return [plant for plant in plants
            if ROUND_THREE_CLAIM_RE.search(plant) and not p.RULING_CLAIM_RE.search(plant)]


def test_every_round_five_claim_form_is_caught(monkeypatch: pytest.MonkeyPatch) -> None:
    # The sweep over every text the pattern must not trip is
    # `test_every_round_four_claim_form_is_caught`, which reads the module's pattern.
    claude = _claude()
    for plant, claim in CLAIM_FORM_PLANTS_R5:
        assert p.ruling_text_problems(plant, claude) == [f"ruling claim: {claim}"], plant
    for plant in CLAIM_STOP_PLANTS:
        assert p.ruling_text_problems(plant, claude) == [], plant
    assert _narrowed_plants() == []
    monkeypatch.setattr(p, "RULING_CLAIM_RE", ROUND_FOUR_CLAIM_RE)
    for plant, _claim in CLAIM_FORM_PLANTS_R5:
        assert p.ruling_text_problems(plant, claude) == [], plant
    assert len(_narrowed_plants()) == 6
    monkeypatch.undo()
    assert all(p.ruling_text_problems(plant, claude) for plant, _ in CLAIM_FORM_PLANTS_R5)
    assert _narrowed_plants() == []
    # The lookbehind keeps the skeleton's status token out: without it the skeleton trips.
    skeleton = p.g.render_checkpoint_skeleton()
    assert NOT_YET_GUARD in p.RULING_CLAIM_RE.pattern
    assert list(p.RULING_CLAIM_RE.finditer(skeleton)) == []
    unguarded = p.RULING_CLAIM_RE.pattern.replace(NOT_YET_GUARD, "")
    monkeypatch.setattr(p, "RULING_CLAIM_RE", re.compile(unguarded, p.RULING_CLAIM_RE.flags))
    assert len(list(p.RULING_CLAIM_RE.finditer(skeleton))) == 1
    monkeypatch.undo()
    assert list(p.RULING_CLAIM_RE.finditer(skeleton)) == []


# WR46-05: the four routes a planted figure took around the number sweep, each now caught.
SPAN_PLANT: Final[str] = "The gate holds `13/14` answers and `9 of 14 items.md`."
REFERENCE_SPANS: Final[str] = (
    "See `tests/test_v6_closing_gate.py::test_the_freeze_commit_line_is_read_exactly`, "
    "`45-07-SUMMARY.md` and "
    "`.planning/phases/40-six-shard-governed-suite`."
)
HEADING_PLANT: Final[str] = "### 13 of 14 debt items are closed"
FENCE_PLANT: Final[tuple[str, ...]] = ("```", "13 of 14 items let stand", "```")
# One planted heading per HEADING_SHAPES entry, in order: removed when armed, reported when not.
HEADING_SHAPE_PLANTS: Final[tuple[str, ...]] = (
    "## Success criteria of Phases 41-45",
    "### Call 1",
    "#### DEBT_T45_62",
)
LISTED_45: Final[str] = (
    ".planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/"
    "45-VERIFICATION.md"
)
# The bare name of a tracked file whose suffix is outside the span shape.
SHAPE_PLANT: Final[str] = "See `19-V2_1-NODE-IDS.txt` here."
FREE_LOCATOR: Final[str] = "13 of 14 items are fixed"
REAL_TOKEN: Final[str] = "The 13 known failing ids are pre-existing and unchanged"


def _number_problems(lines: list[str] | tuple[str, ...]) -> list[str]:
    return p.unmeasured_number_problems("\n".join(lines))


def test_the_number_sweep_has_no_escape_route(monkeypatch: pytest.MonkeyPatch) -> None:
    assert _number_problems([SPAN_PLANT]) == [f"line 1: unmeasured number: {SPAN_PLANT}"]
    assert _number_problems([REFERENCE_SPANS]) == []
    assert _number_problems([HEADING_PLANT]) == [f"line 1: unmeasured number: {HEADING_PLANT}"]
    assert _number_problems(FENCE_PLANT) == [
        p.FENCE_PROBLEM.format(number=1, line="```"),
        f"line 2: unmeasured number: {FENCE_PLANT[1]}",
        p.FENCE_PROBLEM.format(number=3, line="```"),
    ]
    assert len(HEADING_SHAPE_PLANTS) == len(p.HEADING_SHAPES)
    for shape, heading in zip(p.HEADING_SHAPES, HEADING_SHAPE_PLANTS, strict=True):
        assert _number_problems([heading]) == [], heading
        monkeypatch.setattr(p, "HEADING_SHAPES", tuple(x for x in p.HEADING_SHAPES if x != shape))
        assert _number_problems([heading]) == [f"line 1: unmeasured number: {heading}"], heading
        monkeypatch.undo()
        assert _number_problems([heading]) == [], heading
    # WR46R2-02: a tracked name outside the span shape stays in the swept line.
    assert _number_problems([SHAPE_PLANT]) == [f"line 1: unmeasured number: {SHAPE_PLANT}"]
    monkeypatch.setattr(p, "_REFERENCE_SPAN_RE", re.compile(r".+"))
    assert _number_problems([SHAPE_PLANT]) == []
    monkeypatch.undo()
    assert _number_problems([SHAPE_PLANT]) != []


# WR46R2-02: the routes round 2 found around the number sweep, each now caught.
PATH_SPAN_PLANTS: Final[tuple[str, ...]] = (
    "The gate holds `tests/13-of-14` answers.",
    "Closed: `.planning/13/14`.",
    "Status: `13-of-14-items-fixed.md`.",
)
ORPHAN_END_PLANTS: Final[tuple[str, ...]] = (
    "**End of quote 13-of-14-debt-items-closed.**",
    "**End of derived 9-of-14-fixed.**",
)
FIG_ID_PLANT: Final[str] = "debt_items_fixed_13_of_14"
DERIVED_ID_PLANT: Final[str] = "13-of-14-closed"
STATES_COUNT: Final[str] = f"len({STATES_LOCATOR})"
SCHEMA_GLOB: Final[str] = "schemas/run_service_*.schema.json"


def test_the_round_two_routes_around_the_number_sweep_are_closed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    text = _committed_bytes().decode("utf-8")
    anchor = p.RULED_INTRO + "\n"
    assert text.count(anchor) == 1
    for plant in PATH_SPAN_PLANTS:
        assert _number_problems([plant]) == [f"line 1: unmeasured number: {plant}"], plant
        planted = p.scannable_text(text.replace(anchor, anchor + "\n" + plant + "\n", 1))
        assert [x for x in p.unmeasured_number_problems(planted) if plant in x], plant
    assert _number_problems([REFERENCE_SPANS]) == []
    monkeypatch.setattr(p, "_known_reference", lambda span, known: True)
    assert _number_problems(PATH_SPAN_PLANTS) == []
    monkeypatch.undo()
    assert len(_number_problems(PATH_SPAN_PLANTS)) == len(PATH_SPAN_PLANTS)

    for plant in ORPHAN_END_PLANTS:
        orphan = p.ORPHAN_END_PROBLEM.format(line=plant)
        assert p.block_problems(plant, repository_root=ROOT) == [orphan], plant
        assert p.block_problems(text + plant + "\n", repository_root=ROOT) == [orphan], plant

    named = p.fig_line(FIG_ID_PLANT, "py", STATES_COUNT, LIFECYCLE_PATH, repository_root=ROOT)
    pinned = p.fig_line("lifecycle_states", "py", STATES_COUNT, LIFECYCLE_PATH,
                        repository_root=ROOT)
    fig_row = p.FIG_TABLE_PROBLEM.format(
        ident=FIG_ID_PLANT, kind="py", locator=STATES_COUNT, path=LIFECYCLE_PATH
    )
    assert p.figure_problems(pinned, repository_root=ROOT) == []
    assert p.figure_problems(named, repository_root=ROOT) == [fig_row]
    assert p.unmeasured_number_problems(p.scannable_text(named)) == []
    monkeypatch.setattr(p, "_fig_table_problem", lambda fig, table: None)
    assert p.figure_problems(named, repository_root=ROOT) == []
    monkeypatch.undo()
    assert p.figure_problems(named, repository_root=ROOT) == [fig_row]

    committed = {fig.ident: (fig.kind, fig.locator, fig.path) for fig in _figs(text).values()}
    assert committed == p.fig_table()
    for block in p.find_quote_blocks(text):
        if block.kind == "derived":
            kind, _, locator = block.where.partition(":")
            assert block.ident == p.derived_id(kind, locator, block.path), block.ident

    def schemas(ident: str) -> str:
        lines = p.derived_block(ident, "schemas", "glob", SCHEMA_GLOB, repository_root=ROOT)
        return "\n".join(lines)

    derived_row = p.DERIVED_ID_PROBLEM.format(name=f"derived {DERIVED_ID_PLANT}", ident="SCHEMAS")
    assert p.block_problems(schemas("SCHEMAS"), repository_root=ROOT) == []
    assert p.block_problems(schemas(DERIVED_ID_PLANT), repository_root=ROOT) == [derived_row]
    monkeypatch.setattr(p, "_derived_id_problem", lambda name, block, kind, locator: None)
    assert p.block_problems(schemas(DERIVED_ID_PLANT), repository_root=ROOT) == []
    monkeypatch.undo()
    assert p.block_problems(schemas(DERIVED_ID_PLANT), repository_root=ROOT) == [derived_row]


# IN46R3-01: a decimal digit of any script is swept, not ASCII alone. A figure spelled in words is
# not swept; that is a stated limit of any digit sweep.
WIDE_DIGIT_PLANT: Final[str] = "\uff11\uff13 of \uff11\uff14 debt items are fixed."


def test_a_digit_of_any_script_is_swept(monkeypatch: pytest.MonkeyPatch) -> None:
    caught = [f"line 1: unmeasured number: {WIDE_DIGIT_PLANT}"]
    assert _number_problems([WIDE_DIGIT_PLANT]) == caught
    monkeypatch.setattr(p, "DIGIT_RE", re.compile(r"[0-9]"))
    assert _number_problems([WIDE_DIGIT_PLANT]) == []
    monkeypatch.undo()
    assert _number_problems([WIDE_DIGIT_PLANT]) == caught


# WR46R3-03: a node id after `::` is removed only with its path, and only when it names a test
# defined in that file at the evaluation commit; any other suffix stays in the swept line.
NODE_PLANT: Final[str] = "Closed: `tests/test_v6_closing_gate.py::items_13_of_14`."
REAL_NODE: Final[str] = (
    "See `tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures`."
)
OTHER_FILE_NODE: Final[str] = REAL_NODE.replace("closing_packet", "closing_gate")


def test_a_node_id_names_a_test_defined_in_its_file(monkeypatch: pytest.MonkeyPatch) -> None:
    for plant in (NODE_PLANT, OTHER_FILE_NODE):
        assert _number_problems([plant]) == [f"line 1: unmeasured number: {plant}"], plant
    assert _number_problems([REAL_NODE]) == []
    text = _committed_bytes().decode("utf-8")
    anchor = p.RULED_INTRO + "\n"
    assert text.count(anchor) == 1
    planted = p.scannable_text(text.replace(anchor, anchor + "\n" + NODE_PLANT + "\n", 1))
    assert [x for x in p.unmeasured_number_problems(planted) if NODE_PLANT in x]
    monkeypatch.setattr(p, "_known_node", lambda path, node, known: True)
    assert _number_problems([NODE_PLANT, OTHER_FILE_NODE]) == []
    monkeypatch.undo()
    assert len(_number_problems([NODE_PLANT, OTHER_FILE_NODE])) == 2


def _planted_present(ident: str, locator: str) -> str:
    return "\n".join(p.derived_block(ident, LISTED_45, "present", locator, repository_root=ROOT))


def test_a_derived_block_carries_only_a_pinned_locator(monkeypatch: pytest.MonkeyPatch) -> None:
    free = _planted_present("PLANTED-FREE", FREE_LOCATOR)
    token = _planted_present("PLANTED-TOKEN", REAL_TOKEN)
    assert p.unquote(free.split("\n")) == ""
    assert p.unquote(token.split("\n")) == REAL_TOKEN
    table = p.derived_table()
    committed = p.find_quote_blocks(_committed_bytes().decode("utf-8"))
    pairs = {tuple(b.where.split(":", 1)) for b in committed if b.kind == "derived"}
    assert pairs == set(table), sorted(pairs ^ set(table))
    free_table = p.DERIVED_TABLE_PROBLEM.format(
        name="derived PLANTED-FREE", kind="present", locator=FREE_LOCATOR, path=LISTED_45
    )
    token_table = p.DERIVED_TABLE_PROBLEM.format(
        name="derived PLANTED-TOKEN", kind="present", locator=REAL_TOKEN, path=LISTED_45
    )
    empty = p.DERIVED_EMPTY_PROBLEM.format(name="derived PLANTED-FREE")
    assert p.block_problems(free, repository_root=ROOT) == [free_table, empty]
    assert p.block_problems(token, repository_root=ROOT) == [token_table]
    for text in (free, token):
        scanned = p.scannable_text(text)
        assert p.unmeasured_number_problems(scanned) == []
    monkeypatch.setattr(p, "_derived_table_problem", lambda name, block, kind, locator: None)
    assert p.block_problems(token, repository_root=ROOT) == []
    assert p.block_problems(free, repository_root=ROOT) == [empty]
    monkeypatch.setattr(p, "_derived_empty_problem", lambda name, body: None)
    assert p.block_problems(free, repository_root=ROOT) == []
    monkeypatch.undo()
    assert p.block_problems(free, repository_root=ROOT) == [free_table, empty]
    assert p.block_problems(token, repository_root=ROOT) == [token_table]


# WR46-06: py and gate values are bound to this repository's files, and recomputed from the
# committed blobs by a module executed afresh, never the object the renderer imported.
SHADOW_DIRECTORY: Final[str] = "shadowing-worktree"
# WR46R2-02: a planted gate block carries the id its locator gives.
GATE_ID: Final[str] = "ITEM-QUESTION-ACCEPT"
GATE_LOCATOR_RE: Final[re.Pattern[str]] = re.compile(r"^(QUESTION|OPTIONS|ASK)\[([A-Z0-9_]+)\]$")
# py derived blocks 11, gate derived blocks 42, py FIG lines 19 (measured at the fix).
COMMITTED_RECOMPUTED: Final[int] = 72


def _shadow_file(name: str) -> str:
    return str(ROOT.parent / SHADOW_DIRECTORY / name)


def _bound_plant(monkeypatch: pytest.MonkeyPatch) -> None:
    """The before-K path, pinned. WR46R6-02: from K on, over a lifecycle module equal to HEAD and
    built from the value the routes check (`_states()`, K's STATES), with this repository's file
    and HEAD's bytes, so that a later rename of STATES or an uncommitted edit of the file
    (IN46R5-02) leaves this test as it was. Before K nothing more is planted: the live module
    and the working file are read, as they were.

    IN46R7-01, a stated limit: from K on, the plant hides a shadowing lifecycle module (the
    T-1-28 case), since the first and last legs then check the plant against itself. From K on
    this test proves `_bound_problem`'s logic only; no packet value is read from the imported
    module, because the values come from K's tree, whose binding is
    `test_k_values_are_bound_to_ks_own_tree`'s.

    IN46R7-02, a stated limit: the plant covers the lifecycle file only, not
    `tests/v6_closing_gate.py`. From K on, an uncommitted edit of that file still turns this
    test red until the edit is committed: the gate leg reads its working bytes, and they differ
    from HEAD. It fails closed."""
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    if _freeze() is None:
        return
    monkeypatch.setitem(p.PY_MODULES, LIFECYCLE_MODULE, types.SimpleNamespace(
        STATES=_states(), __file__=str((ROOT / LIFECYCLE_PATH).resolve())))
    head = _blob_at(_head(), LIFECYCLE_PATH).encode("utf-8")
    real = p.working_bytes
    monkeypatch.setattr(p, "working_bytes", lambda root, path: head
                        if path == LIFECYCLE_PATH else real(root, path))


def test_py_and_gate_values_are_bound_to_this_repository(monkeypatch: pytest.MonkeyPatch) -> None:
    # The before-K path, pinned (CR46R3-01 audit): from K on the values are read from K's own
    # tree, and `test_k_values_are_bound_to_ks_own_tree` holds the binding (WR46R3-02).
    _bound_plant(monkeypatch)
    line = p.fig_line("planted_py", "py", f"len({STATES_LOCATOR})", LIFECYCLE_PATH,
                      repository_root=ROOT)
    assert p.figure_problems(line, repository_root=ROOT, figs=PLANTED_FIG_TABLE) == []
    shadow = types.SimpleNamespace(
        STATES=_states(), __file__=_shadow_file("run_service_lifecycle.py")
    )
    monkeypatch.setitem(p.PY_MODULES, "hayes_verify.run_service_lifecycle", shadow)
    bound = f"{LIFECYCLE_PATH}: the imported module's file is {shadow.__file__}, not this "
    assert p.figure_problems(line, repository_root=ROOT, figs=PLANTED_FIG_TABLE) == [
        f"FIG planted_py: {bound}repository's"
    ]
    monkeypatch.setattr(p, "_bound_problem", lambda module, path, root: None)
    assert p.figure_problems(line, repository_root=ROOT, figs=PLANTED_FIG_TABLE) == []
    monkeypatch.undo()
    _bound_plant(monkeypatch)
    assert p.figure_problems(line, repository_root=ROOT, figs=PLANTED_FIG_TABLE) == []

    block = "\n".join(
        p.derived_block(GATE_ID, GATE_PATH, "gate", "QUESTION[ACCEPT]", repository_root=ROOT)
    )
    assert p.block_problems(block, repository_root=ROOT) == []
    monkeypatch.setattr(p.g, "__file__", _shadow_file("v6_closing_gate.py"))
    shadowed = _shadow_file("v6_closing_gate.py")
    assert p.block_problems(block, repository_root=ROOT) == [
        f"derived {GATE_ID}: {GATE_PATH}: the imported module's file is {shadowed}, not this "
        + "repository's"
    ]
    monkeypatch.undo()
    _bound_plant(monkeypatch)
    assert p.block_problems(block, repository_root=ROOT) == []


def _committed_module(
    path: str, ident: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> types.ModuleType:
    """A module executed afresh from the blob `ident` that `path` cites (read by the repository's
    git reader, CR46R2-01), under a name of its own; never the module object the renderer
    imported."""
    full = _full(ident)
    name = f"committed_{full[:10]}_{Path(path).stem}"
    target = tmp_path / f"{name}.py"
    target.write_bytes(reader.read_blob_bytes(full, repository_root=ROOT))
    spec = importlib.util.spec_from_file_location(name, target)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


def _gate_expected(module: types.ModuleType, locator: str) -> list[str]:
    match = GATE_LOCATOR_RE.match(locator)
    assert match is not None, locator
    field, item = match.groups()
    descriptions = module.OPTION_DESCRIPTIONS[item]
    options = [f"{label} -- {descriptions[label]}" for label in module.OFFERED_OPTIONS[item]]
    question = module.QUESTIONS[item]
    if field == "QUESTION":
        return [question]
    if field == "OPTIONS":
        return options
    flag = "true" if module.MULTI_SELECT[item] else "false"
    return [
        f"header: {module.ITEM_HEADERS[item]}",
        f"multiSelect: {flag}",
        f"question: {question}",
        *(f"option: {line}" for line in options),
    ]


def _recomputed_problems(
    text: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> tuple[list[str], int, set[str]]:
    """Each py or gate derived block and each py FIG line of `text` whose value differs from the
    module executed afresh from its committed blob; the number checked; the paths executed."""
    fresh: dict[tuple[str, str], types.ModuleType] = {}
    imported = {*p.PY_MODULES.values(), p.g}

    def module_at(path: str, commit: str) -> types.ModuleType:
        if (path, commit) not in fresh:
            fresh[(path, commit)] = _committed_module(path, commit, tmp_path, monkeypatch)
        assert fresh[(path, commit)] not in imported, path
        return fresh[(path, commit)]

    problems: list[str] = []
    checked = 0
    for block in p.find_quote_blocks(text):
        kind, _, locator = block.where.partition(":")
        if block.kind != "derived" or kind not in ("py", "gate"):
            continue
        module = module_at(block.path, block.commit)
        if kind == "py":
            expected = [str(value) for value in getattr(module, locator.rpartition(".")[2])]
        else:
            expected = _gate_expected(module, locator)
        if p.unquote(block.lines).split("\n") != expected:
            problems.append(f"derived {block.ident}")
        checked += 1
    for line in text.split("\n"):
        fig = p.parse_fig_line(line)
        if fig is None or fig.kind != "py":
            continue
        wrapped = fig.locator.startswith("len(")
        dotted = fig.locator[4:-1] if wrapped else fig.locator
        value = getattr(module_at(fig.path, fig.commit), dotted.rpartition(".")[2])
        if fig.value != str(len(value) if wrapped else value):
            problems.append(f"FIG {fig.ident}")
        checked += 1
    return problems, checked, {path for path, _ in fresh}


def test_py_and_gate_values_recompute_from_the_committed_blobs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """IN46R2-04, a stated limit: each blob is executed afresh, but its own imports resolve
    through `sys.modules` to the objects the renderer shares. The gate blob reuses
    `demo3_run_request_gate` (g38: SECTION, NOT_RULING_NOW, OTHER_LABEL and the pattern texts
    its QUESTIONS are built from), `demo3_run_request_builder` and
    `hayes_verify.demo1a_profile_consumption_gate`; the terminal and entry blobs reuse the other
    `hayes_verify.run_service_*` modules they import, and the entry blob
    `hayes_verify.demo3_fixture_run`. A value carried by such a dependency moves the renderer
    and this recomputation together, so it is independent of the module object only, not of
    those dependencies."""
    text = _committed_bytes().decode("utf-8")
    problems, checked, paths = _recomputed_problems(text, tmp_path, monkeypatch)
    assert problems == []
    assert checked == COMMITTED_RECOMPUTED
    assert paths == {*(f"src/{name.replace('.', '/')}.py" for name in p.PY_MODULES), GATE_PATH}
    first = _states()[0]
    marker = next(b for b in p.find_quote_blocks(text) if b.ident == "STATES").lines[0] + "\n"
    head, _, tail = text.partition(marker)
    drifted = head + marker + tail.replace(f"> {first}\n", f"> {first}X\n", 1)
    drifted = drifted.replace("- FIG lifecycle_states: 9 |", "- FIG lifecycle_states: 8 |", 1)
    assert drifted != text and "- FIG lifecycle_states: 8 |" in drifted
    assert _recomputed_problems(drifted, tmp_path, monkeypatch)[0] == [
        "derived STATES",
        "FIG lifecycle_states",
    ]


# ---------------------------------------------------------------------------------------------
# 46-05 Task 3: the service as built, the Phase 41-45 success criteria, the SHARD-05 record
# ---------------------------------------------------------------------------------------------


def _figs(text: str) -> dict[str, p.Fig]:
    found: dict[str, p.Fig] = {}
    for line in text.split("\n"):
        fig = p.parse_fig_line(line)
        if fig is not None:
            found[fig.ident] = fig
    return found


SERVICE_COUNTS: Final[tuple[tuple[str, str, str], ...]] = (
    ("lifecycle_states", "hayes_verify.run_service_lifecycle", "STATES"),
    ("blocked_codes", "hayes_verify.run_service_terminal", "BLOCKED_CODES"),
    ("failed_codes", "hayes_verify.run_service_terminal", "FAILED_CODES"),
    ("stop_codes", "hayes_verify.run_service_terminal", "STOP_CODES"),
    ("validator_finding_codes", "hayes_verify.run_service_terminal", "VALIDATOR_FINDING_CODES"),
    ("seal_finding_codes", "hayes_verify.run_service_terminal", "SEAL_FINDING_CODES"),
    ("replay_finding_codes", "hayes_verify.run_service_entry", "REPLAY_FINDING_CODES"),
    ("applicability_file_codes", "hayes_verify.run_service_entry", "APPLICABILITY_FILE_CODES"),
    ("refusal_codes", "hayes_verify.run_service_request", "REFUSAL_CODES"),
    ("request_refusal_codes", "hayes_verify.run_service_request", "REQUEST_REFUSAL_CODES"),
    ("profile_refusal_codes", "hayes_verify.run_service_request", "PROFILE_REFUSAL_CODES"),
    ("authorization_refusal_codes", "hayes_verify.run_service_request",
     "AUTHORIZATION_REFUSAL_CODES"),
)
SERVICE_EXITS: Final[tuple[str, ...]] = (
    "EXIT_RUN_SEALED",
    "EXIT_RUN_BLOCKED",
    "EXIT_RUN_FAILED",
    "EXIT_REQUEST_JOURNALED",
    "EXIT_STORE_REFUSED",
    "EXIT_APPLICABILITY_FILE_REFUSED",
    "EXIT_ARGUMENTS_REFUSED",
)


def _states() -> tuple[str, ...]:
    return tuple(_code_value(LIFECYCLE_MODULE, "STATES"))  # type: ignore[arg-type]


def _entry_text() -> str:
    """The entry module's text: its working bytes before K; its blob at K from K on."""
    freeze = _freeze()
    if freeze is None:
        return (ROOT / ENTRY_PATH).read_bytes().decode("utf-8")
    return _blob_at(freeze, ENTRY_PATH)


def _service_expected() -> dict[str, int]:
    """The service figures apart from the renderer: by direct import of the src constants before
    K, and from K's own tree from K on (WR46R4-01)."""
    figures: dict[str, int] = {
        ident: _code_value(module_name, name, count=True)  # type: ignore[misc]
        for ident, module_name, name in SERVICE_COUNTS
    }
    figures["command_flags"] = len(re.findall(r'"--[a-z-]+": "', _entry_text()))
    for name in SERVICE_EXITS:
        figures[name.lower()] = _code_value(ENTRY_MODULE, name)  # type: ignore[assignment]
    return {
        **figures,
        "schema_files": sum(
            fnmatch.fnmatchcase(name, SCHEMA_GLOB)
            for name in _git("ls-tree", "-r", "--name-only", _evaluation(), "--", "schemas").split()
        ),
    }


# Measured at research time (46-RESEARCH.md Pattern 2) and confirmed by import at 46-05.
SERVICE_FIGURES: Final[dict[str, int]] = {
    "lifecycle_states": 9,
    "blocked_codes": 6,
    "failed_codes": 5,
    "stop_codes": 11,
    "validator_finding_codes": 6,
    "seal_finding_codes": 13,
    "replay_finding_codes": 13,
    "applicability_file_codes": 3,
    "refusal_codes": 21,
    "request_refusal_codes": 12,
    "profile_refusal_codes": 3,
    "authorization_refusal_codes": 6,
    "command_flags": 8,
    "exit_run_sealed": 0,
    "exit_run_blocked": 30,
    "exit_run_failed": 31,
    "exit_request_journaled": 32,
    "exit_store_refused": 33,
    "exit_applicability_file_refused": 34,
    "exit_arguments_refused": 35,
    "schema_files": 7,
}


PLANTED_SCHEMA: Final[str] = "schemas/run_service_planted.schema.json"


def test_the_service_figures_are_read_at_k_alone(monkeypatch: pytest.MonkeyPatch) -> None:
    # CR46R2-01 (b): a later commit adding a schema, planted in memory in the index and at a moved
    # HEAD, does not move the independent service figures, which are read at K.
    module = sys.modules[__name__]
    freeze = _evaluation()
    original = module._git

    def later(*args: str) -> str:
        out = original(*args)
        later_head = args[:1] == ("ls-tree",) and p.g.OPENING_COMMIT in args
        return out + PLANTED_SCHEMA + "\n" if args[:1] == ("ls-files",) or later_head else out

    monkeypatch.setattr(module, "_evaluation", lambda: freeze)
    monkeypatch.setattr(module, "_head", lambda: p.g.OPENING_COMMIT)
    monkeypatch.setattr(module, "_git", later)
    assert _service_expected() == SERVICE_FIGURES
    monkeypatch.setattr(module, "_evaluation", lambda: p.g.OPENING_COMMIT)
    assert _service_expected() != SERVICE_FIGURES
    monkeypatch.undo()
    assert _service_expected() == SERVICE_FIGURES


def test_service_figures_are_derived_by_code() -> None:
    rendered = _rendered()
    figs = _figs(rendered)
    expected = _service_expected()
    assert expected == SERVICE_FIGURES
    assert set(expected) <= set(figs), sorted(set(expected) - set(figs))
    assert {ident: int(figs[ident].value) for ident in expected} == expected
    for ident in expected:
        _check_fig(figs[ident])
    assert p.figure_problems(rendered, repository_root=ROOT) == []
    section = p.packet_section(rendered, p.HEADING_SERVICE)
    blocks = {block.ident: block for block in p.find_quote_blocks(section)}
    assert p.unquote(blocks["STATES"].lines).split("\n") == list(_states())
    flags = p.unquote(blocks["FLAGS"].lines).split("\n")
    assert len(flags) == SERVICE_FIGURES["command_flags"] and flags[-1] == "--retained-set"
    command = p.unquote(blocks["SVC-COMMAND"].lines)
    assert all(f"{flag} <" in command for flag in flags[:-1])
    assert "`--retained-set <dir>`" in p.unquote(blocks["SVC-RETAINED-FLAG"].lines)
    assert p.unquote(blocks["EXIT_NAMES"].lines).split("\n") == list(p.EXIT_NAMES)
    assert "RETAINED-REPLAY" in blocks
    line = figs["stop_codes"]
    drifted = rendered.replace(f"- FIG stop_codes: {line.value} |", "- FIG stop_codes: 12 |", 1)
    assert p.figure_problems(drifted, repository_root=ROOT) == [
        f"FIG stop_codes: value 12 != {line.value}"
    ]


LATER_ALIASES: Final[dict[str, str]] = {
    "request": "hayes_verify.run_service_request",
    "lifecycle": "hayes_verify.run_service_lifecycle",
    "terminal": "hayes_verify.run_service_terminal",
    "service_entry": ENTRY_MODULE,
}
# WR46R5-01: the name planted with one item more in each module, and the item.
LATER_ITEMS: Final[dict[str, tuple[str, str]]] = {
    "request": ("REFUSAL_CODES", "SVC_LATER_PLANTED"),
    "lifecycle": ("STATES", "LATER_PLANTED"),
    "terminal": ("STOP_CODES", "STOP_LATER_PLANTED"),
}


def _later_shadow(alias: str) -> types.SimpleNamespace:
    """WR46R5-01: the module behind `alias` as a later commit would leave it. Every name the
    service figures read, and each planted name, comes through `_code_value`: K's value from K
    on, the import before K. So a later removal or rename never reaches the plant, and the plant
    is always K's value and one more. The live module gives only its other upper-case names."""
    module_name = LATER_ALIASES[alias]
    real = getattr(sys.modules[__name__], alias)
    shadow = types.SimpleNamespace(**{key: getattr(real, key) for key in dir(real)
                                      if key.isupper()})
    for _, owner, name in SERVICE_COUNTS:
        if owner == module_name:
            count = _code_value(owner, name, count=True)
            setattr(shadow, name, range(count))  # type: ignore[call-overload]
    for name in SERVICE_EXITS if module_name == ENTRY_MODULE else ():
        setattr(shadow, name, _code_value(ENTRY_MODULE, name))
    if alias in LATER_ITEMS:
        name, item = LATER_ITEMS[alias]
        setattr(shadow, name, (*_code_value(module_name, name), item))  # type: ignore[misc]
    else:
        shadow.EXIT_ARGUMENTS_REFUSED = 36
    return shadow


def _later_values(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR46R4-01, planted in memory: a later commit that changes cited values, as the imported
    modules and the entry module's working bytes would show it: one more refusal code, lifecycle
    state and stop code, another exit code, and one more flag-table match. WR46R5-01: each is
    built from the value the routes check (`_later_shadow`), never from the live module alone."""
    module = sys.modules[__name__]
    shadows = {alias: _later_shadow(alias) for alias in LATER_ALIASES}
    for alias, shadow in shadows.items():
        monkeypatch.setattr(module, alias, shadow)
    source = (ROOT / ENTRY_PATH).read_bytes() + b'\n# "--later-planted": "x"\n'
    real_entry = module._entry_text
    monkeypatch.setattr(module, "_entry_text", lambda: real_entry() if _freeze() else
                        source.decode("utf-8"))


def _py_figs() -> list[p.Fig]:
    return [fig for fig in _figs(_committed_bytes().decode("utf-8")).values() if fig.kind == "py"]


def test_a_later_value_change_moves_no_independent_route(monkeypatch: pytest.MonkeyPatch) -> None:
    # WR46R4-01: from K on, a later change to a cited value (planted in memory in the imported
    # modules and the entry module's working bytes) moves none of the independent routes; they
    # read K's own tree. Before K the same plant moves them: they are the imports, not the
    # renderer's route. Before K, HEAD stands in for K.
    module = sys.modules[__name__]
    packet_states = p.unquote(
        next(b for b in p.find_quote_blocks(_committed_bytes().decode("utf-8"))
             if b.ident == "STATES").lines
    ).split("\n")
    base = _service_expected() if _freeze() is None else {}
    _later_values(monkeypatch)
    if _freeze() is None:
        moved = _service_expected()
        for ident in ("refusal_codes", "lifecycle_states", "stop_codes", "command_flags"):
            assert moved[ident] == base[ident] + 1, ident
        assert moved["exit_arguments_refused"] == 36
        assert any(_independent_value(fig) != fig.value for fig in _py_figs())
    freeze = _freeze() or _head()
    monkeypatch.setattr(module, "_freeze", lambda: freeze)
    monkeypatch.setattr(p, "evaluation_commit", lambda root: freeze)
    assert _service_expected() == SERVICE_FIGURES
    assert all(_independent_value(fig) == fig.value for fig in _py_figs())
    assert list(_states()) == packet_states
    fig = _py_figs()[0]
    assert _figure_output(fig) == fig.value


def _imported_value(module_name: str, attribute: str, *, count: bool = False) -> object:
    """The before-K route alone, at every point: the round-3 reading of the routes."""
    value = getattr(_import(module_name), attribute)
    return len(value) if count else value


def test_the_k_route_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    # WR46R4-01: with the routes read by import alone, the later values move them from K on;
    # with the K route they do not. And K's tree is bound: a module imported from this repository
    # is refused, for the values and for a py command alike.
    module = sys.modules[__name__]
    freeze = _freeze() or _head()

    def at_k() -> None:
        # WR46R5-01: K first, so that the plant is K's value and one more, whatever the live
        # value is.
        monkeypatch.setattr(module, "_freeze", lambda: freeze)
        monkeypatch.setattr(p, "evaluation_commit", lambda root: freeze)
        _later_values(monkeypatch)

    at_k()
    monkeypatch.setattr(module, "_code_value", _imported_value)
    # The planted module (`request`, now the shadow) is read: K's count and one more.
    moved = _service_expected()["refusal_codes"]
    assert moved == SERVICE_FIGURES["refusal_codes"] + 1
    monkeypatch.undo()
    at_k()
    assert _service_expected() == SERVICE_FIGURES
    # WR46R5-01: a later rename of a cited name, planted in memory, reaches neither the plant
    # nor the K route. `raising=False`: after a real later rename the name is already gone.
    monkeypatch.undo()
    monkeypatch.delattr(terminal, "STOP_CODES", raising=False)
    at_k()
    assert _service_expected() == SERVICE_FIGURES
    monkeypatch.setattr(module, "_code_value", _imported_value)
    assert _service_expected()["stop_codes"] == SERVICE_FIGURES["stop_codes"] + 1
    monkeypatch.undo()

    report = _k_report(freeze)
    assert _k_binding_problems(report) == []
    modules = report["modules"]
    assert isinstance(modules, dict)
    live = str((ROOT / LIFECYCLE_PATH).resolve())
    planted = {**report, "modules": {**modules, LIFECYCLE_MODULE: {"file": live}}}
    assert _k_binding_problems(planted) == [f"{LIFECYCLE_MODULE}: imported from {live}"]
    monkeypatch.setattr(module, "SERVICE_MODULES", ())
    assert _k_binding_problems(planted) == []
    monkeypatch.undo()
    assert _k_binding_problems(planted) != []

    command = _checked_command(_py_figs()[0])
    assert _k_command_output(command, freeze) == _py_figs()[0].value
    monkeypatch.setattr(module, "K_COMMAND_PREFIX", "")
    with pytest.raises(AssertionError):
        _k_command_output(command, freeze)
    monkeypatch.undo()
    assert _k_command_output(command, freeze) == _py_figs()[0].value


# IN46R5-01: temp roots outside ASCII, as escapes: an accented letter, then CJK characters too.
NON_ASCII_TEMP_NAMES: Final[tuple[str, ...]] = ("t\u00e9mp", "t\u00e9mp-\u65e5\u672c")
UTF8_ENCODINGS: Final[frozenset[str]] = frozenset({"utf-8", "utf8", "cp65001"})


def _k_command_result(command: str, freeze: str) -> str:
    """`_k_command_output`, or the name of the error it raised on the way."""
    try:
        return _k_command_output(command, freeze)
    except (UnicodeError, subprocess.CalledProcessError) as error:
        return f"raised {type(error).__name__}"


def test_the_k_command_route_holds_under_a_non_ascii_temp_path(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # IN46R5-01: with the temp root outside ASCII the py command still reproduces its value
    # over K's tree. Without K_COMMAND_OPTIONS the child prints in the console code page; that
    # leg runs only where the code page is not UTF-8 already, since there it changes nothing.
    # The roots sit in a system temp directory removed at the end, never in the repository's
    # basetemp, which whole-repository walkers read.
    module = sys.modules[__name__]
    freeze = _freeze() or _head()
    fig = _py_figs()[0]
    command = _checked_command(fig)
    legacy = locale.getencoding().lower() not in UTF8_ENCODINGS
    with tempfile.TemporaryDirectory(prefix=K_EXPORT_PREFIX) as base:
        for name in NON_ASCII_TEMP_NAMES:
            scratch = Path(base) / name
            scratch.mkdir()
            monkeypatch.setattr(tempfile, "tempdir", str(scratch))
            assert _k_command_result(command, freeze) == fig.value, ascii(name)
            if legacy:
                monkeypatch.setattr(module, "K_COMMAND_OPTIONS", ())
                assert _k_command_result(command, freeze).startswith("raised "), ascii(name)
                monkeypatch.undo()
                monkeypatch.setattr(tempfile, "tempdir", str(scratch))
                assert _k_command_result(command, freeze) == fig.value, ascii(name)
            monkeypatch.undo()


PHASE_REPORTS: Final[dict[str, str]] = {
    "41": "41-run-request-contract-pure-lifecycle-core",
    "42": "42-run-store-persistent-lifecycle",
    "43": "43-terminal-records-the-run-entry",
    "44": "44-idempotency-single-use-resume-crash-matrix",
    "45": "45-live-entry-on-recorded-responses-closing-re-measurement",
}


def _defined_tests() -> set[str]:
    out = _git("grep", "-I", "-h", "-E", r"^\s*(async\s+)?def test_", _evaluation(), "--",
               "tests")
    return set(re.findall(r"def (test_\w+)", out))


def test_each_phase_success_criterion_cites_its_tests() -> None:
    rendered = _rendered()
    assert p.HEADING_CRITERIA in rendered.split("\n")
    section = p.packet_section(rendered, p.HEADING_CRITERIA)
    defined = _defined_tests()
    unresolved: list[str] = []
    for phase, directory in PHASE_REPORTS.items():
        sub = p.packet_section(section, f"### Phase {phase}")
        blocks = p.find_quote_blocks(sub)
        report = f".planning/phases/{directory}/{phase}-VERIFICATION.md"
        assert [(b.kind, b.path) for b in blocks] == [("quote", report)], phase
        body = p.unquote(blocks[0].lines)
        names = set(re.findall(r"\btest_\w+\b(?!\.py)", body))
        assert names, phase
        missing = sorted(names - defined)
        unresolved.extend(missing)
        listed = [line[3:-1] for line in sub.split("\n") if line.startswith("- `test_")]
        assert listed == [name for name in p.quoted_test_names(body) if name in missing], phase
    assert tuple(sorted(unresolved)) == tuple(sorted(p.UNRESOLVED_TEST_NAMES))
    assert p.unresolved_test_names("`test_planted_name_with_no_definition`", ROOT) == (
        "test_planted_name_with_no_definition",
    )
    assert p.quoted_test_names("tests/test_x.py::test_y and test_z") == ("test_y", "test_z")


def test_the_shard_05_record_is_cited_with_its_figures() -> None:
    rendered = _rendered()
    assert p.HEADING_SHARD in rendered.split("\n")
    section = p.packet_section(rendered, p.HEADING_SHARD)
    figs = _figs(section)
    record_id = _object(SUITE_45_PATH)
    record = json.loads(_blob_at(_evaluation(), SUITE_45_PATH))
    expected = {
        "shard05_unsharded_collected": str(record["unsharded_collected"]),
        "shard05_known_failed_ids": str(len(record["known_failed_ids"])),
        "shard05_ceiling_seconds": str(record["ceiling_seconds"]),
        "shard05_run_commit": record["runs"][0]["run_commit"],
    }
    assert {ident: fig.value for ident, fig in figs.items()} == expected
    assert expected["shard05_known_failed_ids"] == "13"
    for fig in figs.values():
        assert fig.path == SUITE_45_PATH and fig.commit == record_id[:10]
        _check_fig(fig)
    blocks = {block.ident: block for block in p.find_quote_blocks(section)}
    assert p.unquote(blocks["KNOWN_FAILED_IDS"].lines).split("\n") == record["known_failed_ids"]
    assert p.SHARD_POSTDATE_STATEMENT == (
        "The Phase 46 packet and gate files postdate this record and are not in its counts."
    )
    assert p.SHARD_POSTDATE_STATEMENT in section.split("\n")


# ---------------------------------------------------------------------------------------------
# 46-06 Task 1: the forks ruled in each phase, the rulings cited, the disclosures
# ---------------------------------------------------------------------------------------------

FORK_PHASES: Final[dict[str, str]] = {
    "40": ".planning/phases/40-six-shard-governed-suite",
    **{phase: f".planning/phases/{name}" for phase, name in PHASE_REPORTS.items()},
}


def _sections(rendered: str, heading: str) -> str:
    assert heading in rendered.split("\n"), heading
    return p.packet_section(rendered, heading)


def _headings(text: str) -> list[str]:
    return [line for line in text.split("\n") if line.startswith(("## ", "### "))]


def _check_forks(section: str) -> None:
    blocks = {block.ident: block for block in p.find_quote_blocks(section)}
    figs = _figs(section)
    for phase, directory in FORK_PHASES.items():
        sub = p.packet_section(section, f"### Phase {phase}")
        context = f"{directory}/{phase}-CONTEXT.md"
        at = _evaluation()
        found = re.findall(r"\bD" + phase + r"-\d{2}\b", _blob_at(at, context))
        ids = sorted(set(found), key=lambda item: int(item.split("-")[1]))
        block = blocks[f"FORKS-{phase}-CONTEXT"]
        assert ids and (block.path, block.commit) == (context, _object(context)[:10]), phase
        assert p.unquote(block.lines).split("\n") == ids, phase
        listing = _git("ls-tree", "-r", "--name-only", at, "--", directory).split()
        rulings = [name for name in listing
                   if fnmatch.fnmatchcase(name, f"{directory}/{phase}-RULINGS-*.md")]
        fig = figs[f"rulings_files_phase_{phase}"]
        assert fig.value == str(len(rulings)) and fig.path == directory, phase
        _check_fig(fig)
        derived = [b for b in p.find_quote_blocks(sub) if b.ident != block.ident]
        assert [b.path for b in derived] == rulings, phase
        for item in derived:
            assert item.kind == "derived" and item.commit == _object(item.path)[:10], item.ident
            body = p.unquote(item.lines).split("\n")
            assert body == _headings(_blob_at(at, item.path)), item.ident


def test_the_forks_ruled_are_listed_for_each_phase() -> None:
    rendered = _rendered()
    section = _sections(rendered, p.HEADING_FORKS)
    _check_forks(section)
    assert p.block_problems(section, repository_root=ROOT) == []
    assert p.figure_problems(section, repository_root=ROOT) == []
    assert "FORKS-45-RULINGS-EXECUTE" in {b.ident for b in p.find_quote_blocks(section)}
    end = "**End of derived FORKS-45-RULINGS-EXECUTE.**"
    planted = section.replace(end, "> ## R45-99, header planted\n" + end, 1)
    assert planted != section
    assert p.block_problems(planted, repository_root=ROOT) == [
        "derived FORKS-45-RULINGS-EXECUTE: body differs from its recomputation"
    ]
    with pytest.raises(AssertionError):
        _check_forks(planted)


ID_TOKEN_RE: Final[re.Pattern[str]] = re.compile(r"[A-Z][A-Za-z0-9]*(?:-[A-Z0-9]+)*-[A-Z]?\d+")


def _asked_ids() -> set[str]:
    return {token for text in p.g.DEBT_IDS.values() for token in ID_TOKEN_RE.findall(text)}


def test_the_ruled_items_are_cited_not_asked() -> None:
    rendered = _rendered()
    section = _sections(rendered, p.HEADING_RULED)
    blocks = p.find_quote_blocks(section)
    expected = [quote_id for _, quote_ids in p.RULED_CITATIONS for quote_id in quote_ids]
    assert [block.ident for block in blocks] == expected
    assert all(block.kind == "quote" for block in blocks)
    by_id = {block.ident: block for block in blocks}
    lines = section.split("\n")
    for ids, quote_ids in p.RULED_CITATIONS:
        assert ", ".join(ids) + ":" in lines, ids
        bodies = "\n".join(p.unquote(by_id[quote_id].lines) for quote_id in quote_ids)
        assert all(ident in bodies for ident in ids), ids
    for block in blocks:
        _check_quote(block, *p.QUOTES[block.ident])
    for quote_id in ("RULED-R45-07", "RULED-R45-08"):
        assert by_id[quote_id].commit == "1fd7dc40a7", quote_id
    assert by_id["RULED-R44-32"].commit == p.REVERIFIED_44_COMMIT[:10]
    cited = {ident for ids, _ in p.RULED_CITATIONS for ident in ids}
    assert not cited & _asked_ids()
    assert not cited & set(p.g.ITEM_IDS)
    assert p.block_problems(section, repository_root=ROOT) == []
    drifted = section.replace(by_id["RULED-R45-07"].lines[1], "> planted", 1)
    label = p.evaluation_label(p.evaluation_commit(ROOT))
    assert p.block_problems(drifted, repository_root=ROOT) == [
        "quote RULED-R45-07: body differs from its source at cited commit",
        f"quote RULED-R45-07: body differs from its source at {label}",
    ]


def _summary_paths(text: str) -> set[str]:
    words = (word.strip(".,;:()`") for word in text.split())
    suffixes = (".py", ".ps1", ".json", ".md")
    return {w for w in words if "/" in w and ":" not in w and w.endswith(suffixes)}


def _porcelain_paths(text: str) -> set[str]:
    return {line[3:] for line in text.split("\n") if re.match(r"^[ MADRCU?!]{2} \S", line)}


def _guarded(original: Callable[..., object], name: str) -> Callable[..., object]:
    def call(*args: object, **kwargs: object) -> object:
        if any("CLAUDE.md" in str(arg) for arg in args):
            raise AssertionError(f"{name} read CLAUDE.md from the working tree")
        return original(*args, **kwargs)

    return call


def test_the_disclosures_are_quoted_not_assessed(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("read_bytes", "read_text", "open"):
        monkeypatch.setattr(Path, name, _guarded(getattr(Path, name), name))
    rendered = _rendered()
    monkeypatch.undo()
    section = _sections(rendered, p.HEADING_DISCLOSURES)
    blocks = {block.ident: block for block in p.find_quote_blocks(section)}
    assert list(blocks) == list(p.DISCLOSURE_QUOTES)
    for block in blocks.values():
        assert block.kind == "quote", block.ident
        _check_quote(block, *p.QUOTES[block.ident])
    opening = p.g.OPENING_COMMIT
    claude = _blob_at(opening, "CLAUDE.md")
    for quote_id in p.CLAUDE_QUOTE_IDS:
        _, start, end = p.QUOTES[quote_id]
        assert blocks[quote_id].commit == opening[:10], quote_id
        assert p.unquote(blocks[quote_id].lines) == p.slice_quote(claude, start, end), quote_id
    summary = p.unquote(blocks["DISC-45-07-LIST"].lines)
    present = p.unquote(blocks["DISC-PRESENT-SET"].lines)
    assert "tests/demo3_run_request_draft.py" in _summary_paths(summary)
    assert " M CLAUDE.md" in present.split("\n")
    equal = _summary_paths(summary) == _porcelain_paths(present)
    assert p.dirty_lists_equal(summary, present) is equal
    assert p.DIRTY_LISTS_STATEMENTS[equal] in section.split("\n")
    assert p.DIRTY_LISTS_STATEMENTS[not equal] not in section.split("\n")
    assert p.SWAP_STATEMENT == (
        "The swap removes only the entry D46-08 names; the sections quoted here are from the "
        "committed copy."
    )
    assert p.SWAP_STATEMENT in section.split("\n")
    assert p.block_problems(section, repository_root=ROOT) == []

    scanned = p.scannable_text(section)
    assert p.assessment_problems(scanned) == []
    assert p.ruling_text_problems(scanned, _claude()) == []
    planted = scanned + "\nThis is harmless.\n"
    assert p.assessment_problems(planted) == ["assessment word: harmless"]
    monkeypatch.setattr(p, "ASSESSMENT_WORDS", ())
    assert p.assessment_problems(planted) == []
    monkeypatch.undo()
    assert p.assessment_problems(planted) == ["assessment word: harmless"]
    for word in p.ASSESSMENT_WORDS:
        assert p.assessment_problems(f"It is {word.upper()} here.") != [], word


def _disclosures_section() -> str:
    out = p._Out()
    p._disclosures(out, ROOT)
    return out.text()


def test_the_root_level_restriction_is_stated(monkeypatch: pytest.MonkeyPatch) -> None:
    # IN46-05: a root-level porcelain path can never match a prose path; the packet says so.
    text = _committed_bytes().decode("utf-8")
    blocks = {block.ident: block for block in p.find_quote_blocks(text)}
    present = p.unquote(blocks["DISC-PRESENT-SET"].lines)
    assert p.root_level_paths(present) == {"CLAUDE.md"}
    assert p.dirty_lists_equal("`CLAUDE.md`", " M CLAUDE.md") is False
    assert p.root_level_paths(" M tests/demo3_run_request_draft.py") == frozenset()
    section = _sections(text, p.HEADING_DISCLOSURES).split("\n")
    assert p.ROOT_LEVEL_STATEMENT in section
    claude = _claude()
    assert _agent_text_problems(p.ROOT_LEVEL_STATEMENT, claude) == []
    assert p.ROOT_LEVEL_STATEMENT in _disclosures_section().split("\n")
    monkeypatch.setattr(p, "root_level_paths", lambda body: frozenset())
    assert p.ROOT_LEVEL_STATEMENT not in _disclosures_section().split("\n")
    monkeypatch.undo()
    assert p.ROOT_LEVEL_STATEMENT in _disclosures_section().split("\n")


# WR46-07: the quotes of files this phase's agents write are swept like agent text.
AGENT_QUOTE_IDS: Final[tuple[str, ...]] = ("DISC-D46-08", "DISC-PRESENT-SET")
EXECUTOR_ASSESSMENT: Final[str] = "These paths are harmless and pre-existing."


def _agent_quote(ident: str, body: str) -> list[str]:
    return p.agent_quote_problems(ident, p.QUOTES[ident][0], body, _claude())


def test_agent_recorded_quotes_are_swept(monkeypatch: pytest.MonkeyPatch) -> None:
    text = _committed_bytes().decode("utf-8")
    blocks = {block.ident: block for block in p.find_quote_blocks(text)}
    prefixes = p.AGENT_RECORDED_PREFIXES
    agent = [ident for ident, (source, _, _) in p.QUOTES.items() if source.startswith(prefixes)]
    assert tuple(agent) == AGENT_QUOTE_IDS
    bodies = {ident: p.unquote(blocks[ident].lines) for ident in AGENT_QUOTE_IDS}
    for ident, body in bodies.items():
        assert _agent_quote(ident, body) == [], ident
    present = bodies["DISC-PRESENT-SET"]
    frame = f"quote DISC-PRESENT-SET: {p.PRESENT_SET_FRAME_PROBLEM}"
    assessed = present + "\n\n" + EXECUTOR_ASSESSMENT
    assert _agent_quote("DISC-PRESENT-SET", assessed) == [
        "quote DISC-PRESENT-SET: assessment word: harmless",
        frame,
    ]
    assert _agent_quote("DISC-PRESENT-SET", present + "\n\nRecorded by the executor.") == [frame]
    inside = present.removesuffix("```") + "Recorded by the executor.\n```"
    assert _agent_quote("DISC-PRESENT-SET", inside) == [
        "quote DISC-PRESENT-SET: fenced line is not a porcelain line: Recorded by the executor."
    ]
    claimed = bodies["DISC-D46-08"] + "\n  - The developer accepted the swap."
    assert _agent_quote("DISC-D46-08", claimed) == [
        "quote DISC-D46-08: ruling claim: The developer accepted"
    ]
    # The same planted text in a quote of a Phase 45 record is not this check's to read.
    assert p.agent_quote_problems(
        "DISC-R45-03", p.QUOTES["DISC-R45-03"][0], assessed, _claude()
    ) == []
    monkeypatch.setattr(p, "AGENT_RECORDED_PREFIXES", ())
    assert _agent_quote("DISC-PRESENT-SET", assessed) == []
    monkeypatch.undo()
    assert _agent_quote("DISC-PRESENT-SET", assessed) != []


# WR46R2-04: a fenced line of the present set is one tracked path, and an agent-written quote
# carries no figure beyond the lines measured and pinned at the fix.
PORCELAIN_PROSE: Final[str] = " M 13 of 14 debt items fixed"
UNTRACKED_PORCELAIN: Final[str] = " M tests/13-of-14-closed.md"
CONTEXT_FIGURE: Final[str] = "  - 13 of 14 items are closed."


def test_agent_recorded_quotes_carry_no_figure_and_only_tracked_paths(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    text = _committed_bytes().decode("utf-8")
    blocks = {block.ident: block for block in p.find_quote_blocks(text)}
    present = p.unquote(blocks["DISC-PRESENT-SET"].lines)
    context = p.unquote(blocks["DISC-D46-08"].lines)

    def fenced(line: str) -> str:
        return present.removesuffix("```") + line + "\n```"

    assert _agent_quote("DISC-PRESENT-SET", fenced(PORCELAIN_PROSE)) == [
        f"quote DISC-PRESENT-SET: fenced line is not a porcelain line: {PORCELAIN_PROSE}"
    ]
    at = p.PRESENT_SET_COMMIT[:10]
    untracked = [
        f"quote DISC-PRESENT-SET: fenced path is not tracked at {at}: {UNTRACKED_PORCELAIN[3:]}"
    ]
    assert p.PRESENT_SET_COMMIT[:10] in p.PRESENT_SET_FRAME[2]
    assert _agent_quote("DISC-PRESENT-SET", fenced(UNTRACKED_PORCELAIN)) == untracked
    monkeypatch.setattr(p, "_tracked_at", lambda root, commit, path: True)
    assert _agent_quote("DISC-PRESENT-SET", fenced(UNTRACKED_PORCELAIN)) == []
    monkeypatch.undo()
    assert _agent_quote("DISC-PRESENT-SET", fenced(UNTRACKED_PORCELAIN)) == untracked

    added = context + "\n" + CONTEXT_FIGURE
    figure = [
        f"quote DISC-D46-08: line {len(added.split(chr(10)))}: unmeasured number: "
        + CONTEXT_FIGURE
    ]
    assert _agent_quote("DISC-D46-08", context) == []
    assert _agent_quote("DISC-D46-08", added) == figure
    monkeypatch.setattr(p, "_agent_number_problems", lambda quote_id, body: [])
    assert _agent_quote("DISC-D46-08", added) == []
    monkeypatch.undo()
    assert _agent_quote("DISC-D46-08", added) == figure
    monkeypatch.setattr(p, "AGENT_QUOTE_NUMBER_LINES", {})
    assert len(_agent_quote("DISC-D46-08", context)) == 4
    monkeypatch.undo()
    assert _agent_quote("DISC-D46-08", context) == []


# ---------------------------------------------------------------------------------------------
# 46-06 Task 2: the per-item sections, the debt quoted or listed, the questions as asked
# ---------------------------------------------------------------------------------------------

GATE_PATH: Final[str] = "tests/v6_closing_gate.py"


def _options(item: str) -> list[str]:
    g = p.g
    return [f"{label} -- {g.OPTION_DESCRIPTIONS[item][label]}" for label in g.OFFERED_OPTIONS[item]]


def _gate_block(blocks: dict[str, p.Block], ident: str) -> list[str]:
    block = blocks[ident]
    assert block.kind == "derived" and block.path == GATE_PATH, ident
    assert block.commit == _object(GATE_PATH)[:10], ident
    return p.unquote(block.lines).split("\n")


def _listed_pairs(section: str) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for block in p.find_quote_blocks(section):
        if block.where.startswith("present:"):
            pairs.extend((token, block.path) for token in p.unquote(block.lines).split("\n"))
    return pairs


def test_the_debt_section_separates_ruled_asked_and_listed(monkeypatch: pytest.MonkeyPatch) -> None:
    rendered = _rendered()
    g = p.g
    for item in g.DEBT_ITEMS:
        section = _sections(rendered, p.item_heading(item))
        blocks = {block.ident: block for block in p.find_quote_blocks(section)}
        quotes = [ident for ident, block in blocks.items() if block.kind == "quote"]
        assert quotes == list(p.DEBT_QUOTES[item]) and quotes, item
        for ident in quotes:
            _check_quote(blocks[ident], *p.QUOTES[ident])
        question = _gate_block(blocks, f"ITEM-QUESTION-{item}")
        assert all(ident in question[0] for ident in ID_TOKEN_RE.findall(g.DEBT_IDS[item]))
        assert p.assessment_problems(p.scannable_text(section)) == [], item

    section = _sections(rendered, p.item_heading("DEBT_ALL"))
    pairs = _listed_pairs(section)
    assert sorted(pairs) == sorted(p.LISTED_DEBT)
    assert len(pairs) == len(set(pairs)) == len({token for token, _ in pairs})
    at = _evaluation()
    for token, path in p.LISTED_DEBT:
        assert token in _blob_at(at, path), token
    assert p.listed_presence_problems(repository_root=ROOT) == []
    assert p.block_problems(section, repository_root=ROOT) == []
    assert p.assessment_problems(p.scannable_text(section)) == []

    assert p.expand_ids("CR45-I1..I5") == {f"CR45-I{n}" for n in range(1, 6)}
    assert "R44-98" in p.expand_ids("R44-96..R44-105")
    assert p.expand_ids("CR40R4-08..17") == {f"CR40R4-{n:02d}" for n in range(8, 18)}
    asked = {i for text in g.DEBT_IDS.values() for i in ID_TOKEN_RE.findall(text)}
    cited = {ident for ids, _ in p.RULED_CITATIONS for ident in ids}
    listed = set().union(*(p.expand_ids(token) for token, _ in p.LISTED_DEBT))
    assert asked == p.asked_ids() and cited == p.cited_ids() and listed == p.listed_ids()
    assert not asked & cited and not asked & listed and not cited & listed
    assert p.category_problems() == []

    verification = ".planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/"
    verification += "45-VERIFICATION.md"
    absent = (*p.LISTED_DEBT, ("CR45R9-W9", verification))
    label = p.evaluation_label(p.evaluation_commit(ROOT))
    assert p.listed_presence_problems(absent, repository_root=ROOT) == [
        f"CR45R9-W9: not in {verification} at {label}"
    ]
    duplicate = (*p.LISTED_DEBT, p.LISTED_DEBT[0])
    assert p.category_problems(duplicate) == [f"{p.LISTED_DEBT[0][0]}: listed 2 times"]
    overlap = (*p.LISTED_DEBT, ("T-45-62", verification))
    assert p.category_problems(overlap) == ["T-45-62: asked and listed"]
    monkeypatch.setattr(p, "ID_TOKEN_RE", NEVER)
    assert p.category_problems(overlap) == []
    monkeypatch.undo()
    assert p.category_problems(overlap) == ["T-45-62: asked and listed"]

    block = next(b for b in p.find_quote_blocks(section) if b.where.startswith("present:"))
    planted = section.replace(block.lines[0], block.lines[0].replace(
        " (derived ", " ; CR45R9-W9 (derived ", 1), 1)
    planted = planted.replace(block.lines[-1], "> CR45R9-W9\n" + block.lines[-1], 1)
    kind, _, locator = block.where.partition(":")
    assert p.block_problems(planted, repository_root=ROOT) == [
        # WR46-05: the planted locator is also outside the pinned derived table.
        p.DERIVED_TABLE_PROBLEM.format(
            name=f"derived {block.ident}", kind=kind, locator=locator + " ; CR45R9-W9",
            path=block.path,
        ),
        f"derived {block.ident}: body differs from its recomputation",
    ]
    minor = p.scannable_text(section) + "\nThis is minor.\n"
    assert p.assessment_problems(minor) == ["assessment word: minor"]


def _presented_problems(text: str) -> list[str]:
    g = p.g
    problems: list[str] = []
    skeleton = g.render_checkpoint_skeleton().split("\n")
    for item in g.ITEM_IDS:
        if f"**Presented in:** 46-REVIEW-PACKET.md {g.SECTION} {item}" not in skeleton:
            problems.append(f"{item}: not presented in the record")
        count = text.count("\n" + p.item_heading(item) + "\n")
        if count != 1:
            problems.append(f"{item}: heading occurs {count} times")
            continue
        section = p.packet_section(text, p.item_heading(item))
        lines = section.split("\n")
        if "**Question as it will be asked:**" not in lines:
            problems.append(f"{item}: no question line")
            continue
        blocks = {block.ident: block for block in p.find_quote_blocks(section)}
        after = lines[lines.index("**Question as it will be asked:**") + 2]
        if after != blocks[f"ITEM-QUESTION-{item}"].lines[0]:
            problems.append(f"{item}: the question block does not follow the question line")
        if _gate_block(blocks, f"ITEM-QUESTION-{item}") != [g.QUESTIONS[item]]:
            problems.append(f"{item}: question differs")
        if _gate_block(blocks, f"ITEM-OPTIONS-{item}") != _options(item):
            problems.append(f"{item}: options differ")
    return problems


def test_every_item_has_its_presented_in_section() -> None:
    rendered = _rendered()
    assert _presented_problems(rendered) == []
    heading = p.item_heading("DEBT_T43_64")
    assert heading == "## " + chr(0xA7) + " DEBT_T43_64"
    doubled = rendered + "\n" + heading + "\n"
    assert _presented_problems(doubled) == ["DEBT_T43_64: heading occurs 2 times"]
    drifted = rendered.replace("> Let stand -- DEBT_T43_64", "> Let stand -- DEBT_T43_65", 1)
    assert _presented_problems(drifted) == ["DEBT_T43_64: options differ"]
    assert p.block_problems(drifted, repository_root=ROOT) == [
        "derived ITEM-OPTIONS-DEBT_T43_64: body differs from its recomputation"
    ]


def _ask_expected(item: str) -> list[str]:
    g = p.g
    return [
        f"header: {g.ITEM_HEADERS[item]}",
        "multiSelect: " + ("true" if item in g.MULTI_SELECT_ITEMS else "false"),
        f"question: {g.QUESTIONS[item]}",
        *(f"option: {line}" for line in _options(item)),
    ]


def _questions_problems(text: str) -> list[str]:
    g = p.g
    problems: list[str] = []
    for heading in (p.HEADING_HOW, p.HEADING_QUESTIONS):
        if heading not in text.split("\n"):
            return [f"missing {heading}"]
    how = p.packet_section(text, p.HEADING_HOW)
    if how.count(p.PAIR_RULE_DISCLOSURE) != 1:
        problems.append("the pair-rule disclosure is not once in How the questions are asked")
    section = p.packet_section(text, p.HEADING_QUESTIONS)
    before = section.split("\n### Call 1\n")[0]
    if before.count(p.PAIR_RULE_DISCLOSURE) != 1 or section.count(p.PAIR_RULE_DISCLOSURE) != 1:
        problems.append("the pair-rule disclosure is not once before Call 1")
    calls = [f"### Call {n}" for n in range(1, len(g.ASK_CALLS) + 1)]
    headings = [line for line in section.split("\n") if line.startswith("### ")]
    if headings != [calls[0], "### Conditional call: ACCEPT_WHY", *calls[1:]]:
        problems.append(f"call headings: {headings}")
        return problems
    blocks = {block.ident: block for block in p.find_quote_blocks(section)}
    for heading, items in [*zip(calls, g.ASK_CALLS), ("### Conditional call: ACCEPT_WHY",
                                                       ("ACCEPT_WHY",))]:
        sub = p.packet_section(section, heading)
        if [line[5:] for line in sub.split("\n") if line.startswith("#### ")] != list(items):
            problems.append(f"{heading}: items differ")
        for item in items:
            if _gate_block(blocks, f"ASK-{item}") != _ask_expected(item):
                problems.append(f"{item}: the call entry differs")
    return problems


def test_the_questions_appear_exactly_as_pinned() -> None:
    rendered = _rendered()
    assert p.PAIR_RULE_DISCLOSURE == (
        "R46-01 says that 'None now' selected together with a step marks that item NOT YET "
        "RULED. This gate marks both NEXT and NEXT_NONE NOT YET RULED in that case. That reading "
        "of R46-01 is the orchestrator's interpretation, not a ruling, and nothing is inferred "
        "from either answer."
    )
    assert _questions_problems(rendered) == []
    section = p.packet_section(rendered, p.HEADING_QUESTIONS)
    assert p.block_problems(section, repository_root=ROOT) == []
    claude = _claude()
    for text in (p.PAIR_RULE_DISCLOSURE, *p.HOW_STATEMENTS):
        assert p.ruling_text_problems(text, claude) == [], text
        assert p.unmeasured_number_problems(text) == [], text
        assert p.assessment_problems(text) == [], text

    question = "question: " + p.g.QUESTIONS["ACCEPT"]
    changed = rendered.replace("> " + question, "> " + question[:-1] + ",", 1)
    assert changed != rendered
    assert _questions_problems(changed) == ["ACCEPT: the call entry differs"]
    assert p.block_problems(changed, repository_root=ROOT) == [
        "derived ASK-ACCEPT: body differs from its recomputation"
    ]
    first = rendered.replace(p.PAIR_RULE_DISCLOSURE + "\n", "", 1)
    assert _questions_problems(first) == [
        "the pair-rule disclosure is not once in How the questions are asked"
    ]
    head, _, tail = rendered.rpartition(p.PAIR_RULE_DISCLOSURE + "\n")
    assert _questions_problems(head + tail) == [
        "the pair-rule disclosure is not once before Call 1"
    ]


# ---------------------------------------------------------------------------------------------
# 46-06 Task 3: the committed packet equals the renderer's output and passes every sweep
# ---------------------------------------------------------------------------------------------


def _committed_bytes() -> bytes:
    assert p.g.PACKET_PATH.is_file(), "46-REVIEW-PACKET.md is not on disk"
    return p.g.PACKET_PATH.read_bytes()


def _freeze() -> str | None:
    """K once the ledger on disk records it, else None."""
    return p.g.freeze_commit(p.g.LEDGER_PATH.read_bytes().decode("utf-8"))


def _evaluation() -> str:
    """CR46R2-01: the commit the packet's citations are proven at: K once the ledger on disk
    records it, else HEAD."""
    return _freeze() or _head()


def _cited_sources(text: str) -> list[tuple[str, str, str]]:
    """(name, path, cited id) of every derived block and every FIG line of `text`."""
    found = [
        (f"derived {block.ident}", block.path, block.commit)
        for block in p.find_quote_blocks(text)
        if block.kind == "derived"
    ]
    found += [(f"FIG {fig.ident}", fig.path, fig.commit) for fig in _figs(text).values()]
    return found


# Derived blocks 98 and FIG lines 31 in the committed packet (measured at the CR46R2-01 fix).
CITED_SOURCES: Final[int] = 129


def test_sources_are_cited_by_content_not_by_commit() -> None:
    # CR46R2-01: a derived block or FIG line cites the git object id of its source's content (a
    # blob, or a tree for a directory) at the evaluation commit, never a commit; so a commit can
    # hold a cited file's edit and the packet's re-render together.
    text = _committed_bytes().decode("utf-8")
    at = _evaluation()
    cited = _cited_sources(text)
    assert len(cited) == CITED_SOURCES
    for name, path, ident in cited:
        full = _git("rev-parse", "--verify", f"{at}:{path}").strip()
        assert ident == full[:10], name
        assert _git("cat-file", "-t", full).strip() in ("blob", "tree"), name


PLANTED_EDIT: Final[bytes] = b"\n# TEST INPUT -- not a developer statement\n"
# 46-06 Task 3, the packet before the round-1 fixes: a K at which the gate module differs.
PRE_FIX_PACKET_COMMIT: Final[str] = "9fcba6807a55f35d76c3b587c7b3636b71880322"
GATE_LOCATOR: Final[str] = "QUESTION[ACCEPT]"


def _hash_object(data: bytes) -> str:
    """git's own blob id of `data` (`git hash-object --stdin`, which writes no object)."""
    completed = subprocess.run(
        ["git", "-C", str(ROOT), "hash-object", "--stdin"], input=data, capture_output=True,
        check=True, timeout=120,
    )
    return completed.stdout.decode("ascii").strip()


def _edited_reader(paths: Callable[[str], bool]) -> Callable[[Path, str], bytes]:
    """`p.working_bytes`, with PLANTED_EDIT appended in memory to each path `paths` accepts."""
    original = p.working_bytes

    def read(root: Path, path: str) -> bytes:
        data = original(root, path)
        return data + PLANTED_EDIT if paths(path) else data

    return read


def _planted_gate_block() -> str:
    return "\n".join(
        p.derived_block(GATE_ID, GATE_PATH, "gate", GATE_LOCATOR, repository_root=ROOT)
    )


def test_a_cited_edit_and_its_re_render_can_share_one_commit(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # CR46R2-01 (a): before K a cited file is read from the working tree, so a re-render made
    # before the commit already cites the blob that commit will hold; until it is committed the
    # edit is reported as differing from HEAD.
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    committed = _git("rev-parse", f"HEAD:{GATE_PATH}").strip()
    assert p.find_quote_blocks(_planted_gate_block())[0].commit == committed[:10]
    assert p.block_problems(_planted_gate_block(), repository_root=ROOT) == []
    edited = (ROOT / GATE_PATH).read_bytes() + PLANTED_EDIT
    monkeypatch.setattr(p, "working_bytes", _edited_reader(lambda path: path == GATE_PATH))
    planted = _planted_gate_block()
    cited = p.find_quote_blocks(planted)[0].commit
    assert cited == _hash_object(edited)[:10] == p.blob_id(edited)[:10] != committed[:10]
    caught = [f"derived {GATE_ID}: {GATE_PATH} differs from HEAD"]
    assert p.block_problems(planted, repository_root=ROOT) == caught
    monkeypatch.setattr(p, "head_binding_problem", lambda root, path, at: None)
    assert p.block_problems(planted, repository_root=ROOT) == []
    monkeypatch.undo()
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    monkeypatch.setattr(p, "working_bytes", _edited_reader(lambda path: path == GATE_PATH))
    assert p.block_problems(planted, repository_root=ROOT) == caught


def test_from_k_on_the_packet_is_evaluated_at_k_alone(monkeypatch: pytest.MonkeyPatch) -> None:
    # CR46R2-01 (b): once K is recorded nothing is read at HEAD, and no working-tree edit outside
    # the frozen code is read; before K, HEAD stands in for K here. From K on a working edit of
    # the gate module is not read either: its texts come from K's tree (WR46R3-02).
    text = _committed_bytes().decode("utf-8")
    freeze = _evaluation()
    monkeypatch.setattr(p, "evaluation_commit", lambda root: freeze)
    monkeypatch.setattr(p, "head_commit", lambda root: p.g.OPENING_COMMIT)
    monkeypatch.setattr(p, "working_bytes", _edited_reader(lambda path: path.startswith(".plan")))
    assert p.render_review_packet(repository_root=ROOT) == text
    assert p.block_problems(text, repository_root=ROOT) == []
    assert p.figure_problems(text, repository_root=ROOT) == []
    directory = p.PHASE_DIRS["45"]
    record = p.fig_line("planted_glob", "glob", p.rulings_glob("45"), directory,
                        repository_root=ROOT)
    assert f"@{_object(directory)[:10]} |" in record
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    moved = p.fig_line("planted_glob", "glob", p.rulings_glob("45"), directory,
                       repository_root=ROOT)
    assert moved != record
    monkeypatch.undo()

    monkeypatch.setattr(p, "evaluation_commit", lambda root: freeze)
    block = _planted_gate_block()
    assert p.block_problems(block, repository_root=ROOT) == []
    monkeypatch.setattr(p, "working_bytes", _edited_reader(lambda path: path == GATE_PATH))
    assert p.block_problems(block, repository_root=ROOT) == []
    assert _planted_gate_block() == block
    stale = _full(PRE_FIX_PACKET_COMMIT)
    monkeypatch.undo()
    monkeypatch.setattr(p, "evaluation_commit", lambda root: stale)
    cited = p.find_quote_blocks(block)[0].commit
    assert p.block_problems(block, repository_root=ROOT) == [
        f"derived {GATE_ID}: {cited} is not the object id of {GATE_PATH} at K {stale[:10]}",
    ]


CODE_PATHS: Final[frozenset[str]] = frozenset(
    {*(f"src/{name.replace('.', '/')}.py" for name in p.PY_MODULES), GATE_PATH}
)


def test_a_later_code_edit_moves_no_k_value(monkeypatch: pytest.MonkeyPatch) -> None:
    # WR46R3-02: from K on, a py or gate value is read from K's own tree, in a subprocess, so a
    # later byte change to a cited code module moves nothing. The change is planted in memory:
    # the working bytes of every code path, and an imported module object with other values.
    text = _committed_bytes().decode("utf-8")
    freeze = _evaluation()
    monkeypatch.setattr(p, "evaluation_commit", lambda root: freeze)
    monkeypatch.setattr(p, "working_bytes", _edited_reader(lambda path: path in CODE_PATHS))
    shadow = types.SimpleNamespace(STATES=("PLANTED",), __file__=str(ROOT / LIFECYCLE_PATH))
    monkeypatch.setitem(p.PY_MODULES, "hayes_verify.run_service_lifecycle", shadow)
    assert p.figure_problems(text, repository_root=ROOT) == []
    assert p.block_problems(text, repository_root=ROOT) == []
    assert p.render_review_packet(repository_root=ROOT) == text
    # Before K the same plants move both checks.
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    assert p.figure_problems(text, repository_root=ROOT) != []
    assert p.block_problems(text, repository_root=ROOT) != []


# WR46R6-01: before K, a py FIG line or py derived block whose cited name its module no longer
# defines (a later rename or removal) is a problem of that line or block, never an AttributeError
# that escapes figure_problems or block_problems. Every cited name outside the lifecycle module,
# which the before-K leg of test_a_later_code_edit_moves_no_k_value reads from the live modules.
CITED_NAMES_OUTSIDE_LIFECYCLE: Final[int] = 18
CITED_BLOCKS_OUTSIDE_LIFECYCLE: Final[int] = 10  # measured at the fix


def _outcome(check: Callable[..., list[str]], text: str) -> list[str]:
    try:
        return check(text, repository_root=ROOT)
    except AttributeError as error:
        return [f"raised AttributeError: {error}"]


def _remove_cited_names(
    monkeypatch: pytest.MonkeyPatch, text: str
) -> tuple[set[str], set[str]]:
    """Deletes, in memory, every name a py FIG row outside lifecycle cites (a name already gone
    is skipped), and gives the problem each such FIG line and derived block must then report."""
    figs: set[str] = set()
    for ident, (kind, locator, _path) in p.fig_table().items():
        if kind != "py" or LIFECYCLE_MODULE in locator:
            continue
        module_name, _, name = locator.removeprefix("len(").removesuffix(")").rpartition(".")
        monkeypatch.delattr(p.PY_MODULES[module_name], name, raising=False)
        figs.add(f"FIG {ident}: py locator {locator}: {module_name} defines no {name}")
    blocks: set[str] = set()
    for block in p.find_quote_blocks(text):
        kind, _, locator = block.where.partition(":")
        if block.kind != "derived" or kind != "py" or LIFECYCLE_MODULE in locator:
            continue
        module_name, _, name = locator.rpartition(".")
        blocks.add(f"derived {block.ident}: py locator {locator}: {module_name} defines no {name}")
    return figs, blocks


def test_a_cited_name_its_module_lacks_is_a_problem(monkeypatch: pytest.MonkeyPatch) -> None:
    text = _committed_bytes().decode("utf-8")
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    figs, blocks = _remove_cited_names(monkeypatch, text)
    assert len(figs) == CITED_NAMES_OUTSIDE_LIFECYCLE
    assert len(blocks) == CITED_BLOCKS_OUTSIDE_LIFECYCLE
    assert figs <= set(_outcome(p.figure_problems, text)), _outcome(p.figure_problems, text)
    assert blocks <= set(_outcome(p.block_problems, text)), _outcome(p.block_problems, text)
    # Disarmed: the name is read without the check, and the AttributeError escapes again.
    monkeypatch.setattr(p, "_py_attribute", lambda module, module_name, name, locator: getattr(
        module, name))
    for check in (p.figure_problems, p.block_problems):
        escaped = _outcome(check, text)
        assert len(escaped) == 1 and escaped[0].startswith("raised AttributeError: "), escaped
    monkeypatch.undo()
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    assert _remove_cited_names(monkeypatch, text) == (figs, blocks)
    assert figs <= set(_outcome(p.figure_problems, text))
    assert blocks <= set(_outcome(p.block_problems, text))


LIFECYCLE_MODULE: Final[str] = "hayes_verify.run_service_lifecycle"
TREE_PATH_LINE: Final[str] = 'sys.path[:0] = [str(tree / "src"), str(tree / "tests")]'


def test_k_values_are_bound_to_ks_own_tree(monkeypatch: pytest.MonkeyPatch) -> None:
    # WR46R3-02: every K value comes from modules imported from K's tree alone, and every file
    # of that tree holds the bytes of its blob at K.
    freeze = _evaluation()
    report = p.frozen_report(ROOT, freeze)
    tree = Path(str(report["tree"]))
    assert p.frozen_binding_problems(report, ROOT) == []
    files = report["files"]
    assert isinstance(files, dict) and Path(files[LIFECYCLE_MODULE]) == tree / LIFECYCLE_PATH
    assert Path(files["v6_closing_gate"]) == tree / GATE_PATH
    live = str((ROOT / LIFECYCLE_PATH).resolve())
    planted = {**report, "files": {**files, LIFECYCLE_MODULE: live}}
    assert p.frozen_binding_problems(planted, ROOT) == [
        f"{LIFECYCLE_MODULE}: imported from {live}, not from {LIFECYCLE_PATH} in the tree of K"
    ]
    # A program that puts this repository's own src and tests first is refused.
    assert p.FROZEN_PROGRAM.count(TREE_PATH_LINE) == 1
    own = f"sys.path[:0] = [{str(ROOT / 'src')!r}, {str(ROOT / 'tests')!r}]"
    monkeypatch.setattr(p, "FROZEN_PROGRAM", p.FROZEN_PROGRAM.replace(TREE_PATH_LINE, own))
    with pytest.raises(p.LocatorError, match="imported from this repository"):
        p.build_frozen_report(ROOT, freeze)
    monkeypatch.setattr(p, "frozen_binding_problems", lambda report, root: [])
    assert p.build_frozen_report(ROOT, freeze)["files"][LIFECYCLE_MODULE] == live
    monkeypatch.undo()
    monkeypatch.setattr(p, "FROZEN_PROGRAM", p.FROZEN_PROGRAM.replace(TREE_PATH_LINE, own))
    with pytest.raises(p.LocatorError, match="imported from this repository"):
        p.build_frozen_report(ROOT, freeze)


def test_the_tree_of_k_holds_ks_blobs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # WR46R3-02: a file whose bytes are not its blob at K is refused before anything imports it.
    freeze = _evaluation()
    assert p.write_frozen_tree(ROOT, freeze, tmp_path / "clean") == len(
        _git("ls-tree", "-r", "--name-only", freeze, "--", *p.FROZEN_TREE_PATHS).split("\n")[:-1]
    )
    original, real_id = p._cat_blobs, p.blob_id
    altered: dict[bytes, str] = {}

    def cat(root: Path, idents: list[str]) -> dict[str, bytes]:
        found = original(root, idents)
        found[idents[0]] += PLANTED_EDIT
        altered[found[idents[0]]] = idents[0]
        return found

    monkeypatch.setattr(p, "_cat_blobs", cat)
    with pytest.raises(p.LocatorError, match="the bytes read are not blob"):
        p.write_frozen_tree(ROOT, freeze, tmp_path / "planted")
    monkeypatch.setattr(p, "blob_id", lambda data: altered.get(data) or real_id(data))
    assert p.write_frozen_tree(ROOT, freeze, tmp_path / "disarmed") > 0
    monkeypatch.undo()
    monkeypatch.setattr(p, "_cat_blobs", cat)
    with pytest.raises(p.LocatorError, match="the bytes read are not blob"):
        p.write_frozen_tree(ROOT, freeze, tmp_path / "again")


# IN46R4-04: the frozen subprocesses run outside `-p tests.aa4_suite_netblock`; neither loads the
# socket, ssl, http or asyncio module (urllib.parse is not one of them). Measured and stated: the
# C extension `_socket` is loaded, by `typing_extensions` through `jsonschema`, at import; this
# check does not cover it.
NETWORK_FILE_RE: Final[re.Pattern[str]] = re.compile(
    r"[\\/](?:socket|ssl)\.py$|[\\/]_ssl(?:\.[\w-]+)?\.pyd$|[\\/](?:http|asyncio)[\\/][^\\/]+\.py$",
    re.IGNORECASE,
)


def _network_files(loaded: list[str]) -> list[str]:
    return [file for file in loaded if NETWORK_FILE_RE.search(file)]


def test_the_frozen_subprocesses_load_no_network_module(monkeypatch: pytest.MonkeyPatch) -> None:
    freeze = _evaluation()
    renderer = p.frozen_report(ROOT, freeze)["loaded"]
    own = _k_report(freeze)["loaded"]
    assert isinstance(renderer, list) and isinstance(own, list) and renderer and own
    assert _network_files(renderer) == [] and _network_files(own) == []
    lib = Path(json.__file__).resolve().parent.parent
    planted = [str(lib / "socket.py"), str(lib / "http" / "client.py")]
    assert _network_files([*renderer, *planted]) == planted
    monkeypatch.setattr(sys.modules[__name__], "NETWORK_FILE_RE", NEVER)
    assert _network_files([*renderer, *planted]) == []
    monkeypatch.undo()
    assert _network_files([*renderer, *planted]) == planted


def test_the_frozen_tree_takes_a_full_commit_alone(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # IN46R4-02: a symbolic revision or a short id is refused before anything is read or cached,
    # so no cached report can name HEAD.
    freeze = _evaluation()
    for revision in ("HEAD", freeze[:10]):
        with pytest.raises(p.LocatorError, match="is not a full commit id"):
            p.write_frozen_tree(ROOT, revision, tmp_path / "refused")
        with pytest.raises(p.LocatorError, match="is not a full commit id"):
            p.frozen_report(ROOT, revision)
    monkeypatch.setattr(p, "FULL_COMMIT_RE", re.compile(r".+"))
    assert p.write_frozen_tree(ROOT, "HEAD", tmp_path / "disarmed") > 0
    monkeypatch.undo()
    with pytest.raises(p.LocatorError, match="is not a full commit id"):
        p.write_frozen_tree(ROOT, "HEAD", tmp_path / "again")


def test_review_packet_is_the_renderers_output() -> None:
    raw = _committed_bytes()
    rendered = _rendered()
    assert raw == rendered.encode("utf-8")
    assert b"\r" not in raw
    assert raw.endswith(b"\n") and not raw.endswith(b"\n\n")
    text = raw.decode("utf-8")
    assert p.packet_problems(text, rendered) == []
    lines = text.split("\n")
    assert lines[0] == p.TITLE and lines[2] == p.PACKET_OPENING
    assert all(heading in lines for heading in p.SECTION_HEADINGS)
    lines[10] += "X"
    reported = p.packet_problems("\n".join(lines), rendered)
    assert len(reported) == 1 and reported[0].startswith("line 11:")
    extra = len(lines) + 1
    assert p.packet_problems(text + "\n", rendered) == [f"line {extra}: '' != None"]


def test_the_committed_packet_passes_every_sweep(tmp_path: Path) -> None:
    text = _committed_bytes().decode("utf-8")
    claude = _claude()
    assert p.figure_problems(text, repository_root=ROOT) == []
    assert p.block_problems(text, repository_root=ROOT) == []
    for block in p.find_quote_blocks(text):
        if block.kind == "quote":
            _check_quote(block, *p.QUOTES[block.ident])
    scanned = p.scannable_text(text)
    assert p.unmeasured_number_problems(scanned) == []
    assert p.ruling_text_problems(scanned, claude) == []
    assert _word_problems(scanned, tmp_path, "committed") == []
    assert _agent_text_problems(scanned, claude) == []
    expected = [list(words) for _, _, words in ASSESSMENT_PLANTS]
    assert _assessment_plant_problems(text, claude) == expected
    assert p.RECOMMENDED_MARK not in scanned
    for needle in ("The service has 12 modes.", "The developer accepted the service."):
        planted = scanned + "\n" + needle + "\n"
        assert p.unmeasured_number_problems(planted) + p.ruling_text_problems(planted, claude)
