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

import functools
import importlib.machinery
import importlib.util
import json
import re
import sys
import types
from pathlib import Path
from typing import Any, Final, NamedTuple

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


# 51-05 Task 2: a whole-file quote cited by the blob id of its bytes at HEAD, for a record that is
# committed in the same commit as the packet, so that no commit of it can be named in the packet.
# quote id -> path.
MISMATCH_QUOTE_ID: Final[str] = "SUITE-MISMATCH"
BLOB_QUOTES: Final[dict[str, str]] = {MISMATCH_QUOTE_ID: g.MISMATCH_RELATIVE_PATH}


def whole_file_quote(text: str) -> str:
    """`text` with trailing blank lines removed; a carriage return is refused."""
    if "\r" in text:
        raise QuoteMarkerError("the source holds a carriage return")
    lines = text.split("\n")
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


def blob_quote_lines(quote_id: str, path: str, data: bytes) -> list[str]:
    """A quote block of all of `data`, cited by its blob id, from line one."""
    body = whole_file_quote(_decoded(data))
    return packet46.quote_lines(quote_id, path, packet46.blob_id(data), 1, body)


def _blob_quote_problems(
    name: str, block: packet46.Block, body: str, root: Path, table: dict[str, str]
) -> list[str]:
    path = table[block.ident]
    if block.path != path:
        return [f"{name}: path {block.path} is not {path}"]
    data = blob_at(root, "HEAD", path)
    problems: list[str] = []
    if packet46.short(packet46.blob_id(data)) != block.commit:
        problems.append(f"{name}: {block.commit} is not the blob of {path} at HEAD")
    if block.where != "1":
        problems.append(f"{name}: line {block.where} is not line one")
    if whole_file_quote(_decoded(data)) != body:
        problems.append(f"{name}: body differs from its source at HEAD")
    return problems


def block_problems(
    text: str,
    *,
    repository_root: Path = REPO_ROOT,
    quotes: dict[str, tuple[str, str, str | None]] | None = None,
    blob_quotes: dict[str, str] | None = None,
) -> list[str]:
    """One problem per quote block whose body, commit or line differs from what code computes
    at HEAD, and one per derived block (none is defined for this packet yet).

    Copy-adapted from v6_closing_packet.block_problems, which checks at evaluation_commit and
    runs agent_quote_problems over the Phase 46 tables."""
    table = QUOTES if quotes is None else quotes
    blob_table = BLOB_QUOTES if blob_quotes is None else blob_quotes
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
            if block.ident in blob_table:
                found = _blob_quote_problems(name, block, body, repository_root, blob_table)
            else:
                found = _quote_problems(name, block, body, repository_root, table)
            problems.extend(found)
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


# ---------------------------------------------------------------------------------------------
# 51-05 Task 2: the suite figures, judged by a pure function (OD51-02, D51-04, D51-06, D51-07),
# and the EMS section, keyed on the same state so that nothing the packet renders moves at F.
# The inputs are committed texts (None when the record is not committed); nothing here reads
# the disk except `ems_check`, which loads the committed check script.
# ---------------------------------------------------------------------------------------------

SUITE_STATES: Final[tuple[str, ...]] = ("PENDING", "MEASURED", "MISMATCH")
SUITE_HEADING: Final[str] = "## Governed suite at F"
EMS_HEADING: Final[str] = "## EMS records before and after the suite"
SUITE_PHASE: Final[str] = "51"
PENDING_LINE: Final[str] = (
    "Not yet measured: the governed suite runs at F after this packet is frozen (D51-04)."
)
MEASURED_INTRO: Final[str] = (
    "Measured at F. Each figure below is read from the committed measurement record, and each "
    "names the command that wrote that record."
)
CEILING_STATEMENT: Final[str] = (
    "Each shard's seconds is carried exactly as measured. A shard at or over the ceiling is "
    "reported, and nothing is adjusted (D51-07)."
)
MISMATCH_STATEMENT: Final[str] = (
    "The failed-id set differs from the known set. Under D51-06 this is a developer stop: the "
    "developer is asked whether to diagnose, fix and re-run, or carry it. The mismatch record "
    "is quoted whole below."
)
EMS_PENDING_LINE: Final[str] = (
    "Not yet compared: the two EMS records are compared once the governed suite is measured "
    "(D51-05)."
)
EMS_INTRO: Final[str] = (
    "Computed by the committed EMS check over the committed record file; each figure names "
    "that check."
)
EMS_DIFFER_STATEMENT: Final[str] = "The two records differ, and this packet discloses it (D51-05)."
EMS_CHECK_RELATIVE_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/51-EMS-CHECK.py.txt"
EMS_CHECK_PATH: Final[Path] = g.PHASE_DIR / "51-EMS-CHECK.py.txt"
EMS_COMMAND: Final[str] = f"./.venv/Scripts/python.exe {EMS_CHECK_RELATIVE_PATH}"
EMS_REQUIRED: Final[frozenset[int]] = frozenset({1, 2})
MEASURE_TOOL: Final[str] = "./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record"


class SuiteStateError(ValueError):
    """Inputs that give no single state, or a record the section cannot be rendered from."""


def suite_state(record_json: str | None, mismatch_text: str | None) -> str:
    """MEASURED if the measurement record is committed, else MISMATCH if the mismatch record is,
    else PENDING. Both committed is refused."""
    if record_json is not None and mismatch_text is not None:
        raise SuiteStateError("both the measurement record and the mismatch record are present")
    if record_json is not None:
        return "MEASURED"
    if mismatch_text is not None:
        return "MISMATCH"
    return "PENDING"


def _token(value: object) -> str:
    """A FIG value exactly as the record holds it: JSON numbers as JSON writes them."""
    token = value if isinstance(value, str) else json.dumps(value)
    if not token or re.search(r"\s", token):
        raise SuiteStateError(f"a record value is not a single token: {token!r}")
    return token


def measure_command(record: dict[str, Any], run: dict[str, Any]) -> str:
    """The measure-record command that wrote `record` (research section 4 step 7), from the
    record's own fields; `$SP` is the scratch directory and the pass directory is under it."""
    number = run["pass"]
    order = list(run["run_order"])
    directory = f"$SP/pass-{number}"
    return " ".join(
        [
            MEASURE_TOOL,
            f"--manifest $SP/manifest-pass-{number}.json",
            f"--whole {directory}/collect-whole.txt",
            *(f"--run {directory}/{name}.txt" for name in order),
            f"--run-commit {run['run_commit']}",
            f"--run-order {','.join(order)}",
            f"--measured-on {record['measured_on']}",
            f"--pass-number {number}",
            f"--phase {record['phase']}",
            f"--write-record {g.MEASURE_RELATIVE_PATH}",
        ]
    )


def _measured_run(record: dict[str, Any]) -> dict[str, Any]:
    if record.get("phase") != SUITE_PHASE:
        raise SuiteStateError(f"the measurement record's phase is not {SUITE_PHASE}")
    runs = [run for run in record["runs"] if run["pass"] == record["measured_pass"]]
    if len(runs) != 1:
        raise SuiteStateError("the measured pass is not exactly one run of the record")
    run = runs[0]
    ceiling = record["ceiling_seconds"]
    over = [shard["name"] for shard in run["shards"] if shard["seconds"] >= ceiling]
    if over != run["shards_at_or_over_ceiling"]:
        raise SuiteStateError("the record's ceiling list is not its shards at or over the ceiling")
    return run


def _measured_figs(record_json: str) -> list[str]:
    try:
        record = json.loads(record_json)
        run = _measured_run(record)
        command = measure_command(record, run)
        source = f"{g.MEASURE_RELATIVE_PATH}@{packet46.blob_id(record_json.encode('utf-8'))}"
        rows: list[tuple[str, object]] = [
            ("suite_run_commit", run["run_commit"]),
            ("suite_collected_total", run["collected_total"]),
            ("suite_failed_id_count", len(run["failed_ids"])),
        ]
        rows += [
            (f"suite_failed_id_{index:02d}", ident)
            for index, ident in enumerate(run["failed_ids"], 1)
        ]
        for shard in run["shards"]:
            stem = shard["name"].replace("-", "_")
            rows += [
                (f"{stem}_{key}", shard[key])
                for key in ("collected", "passed", "failed", "skipped", "seconds")
            ]
        rows.append(("suite_ceiling_seconds", record["ceiling_seconds"]))
        over = ",".join(run["shards_at_or_over_ceiling"]) or "none"
        rows.append(("suite_shards_at_or_over_ceiling", over))
    except SuiteStateError:
        raise
    except (KeyError, TypeError, AttributeError, ValueError) as error:
        raise SuiteStateError(f"the measurement record is malformed: {error!r}") from error
    return [
        f"FIG {name} = {_token(value)} | source: {source} | command: {command}"
        for name, value in rows
    ]


def render_suite_section(
    state: str, record_json: str | None, mismatch_text: str | None
) -> str:
    """The packet's `## Governed suite at F` section for `state`, without a trailing newline."""
    if state == "PENDING":
        lines = [PENDING_LINE]
    elif state == "MEASURED":
        if record_json is None:
            raise SuiteStateError("MEASURED needs the measurement record")
        lines = [MEASURED_INTRO, "", *_measured_figs(record_json), "", CEILING_STATEMENT]
    elif state == "MISMATCH":
        if mismatch_text is None:
            raise SuiteStateError("MISMATCH needs the mismatch record")
        data = mismatch_text.encode("utf-8")
        quote = blob_quote_lines(MISMATCH_QUOTE_ID, g.MISMATCH_RELATIVE_PATH, data)
        lines = [MISMATCH_STATEMENT, "", *quote]
    else:
        raise SuiteStateError(f"no suite state {state!r}")
    return "\n".join([SUITE_HEADING, "", *lines])


@functools.cache
def ems_check() -> types.ModuleType:
    """The committed 51-EMS-CHECK.py.txt, loaded without writing bytecode beside it."""
    loader = importlib.machinery.SourceFileLoader("v61_ems_check", str(EMS_CHECK_PATH))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None:
        raise ImportError("no spec for the EMS check")
    module = importlib.util.module_from_spec(spec)
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


def ems_section_state(state: str) -> str:
    """PENDING while the suite is PENDING; COMPARED once it is MEASURED or MISMATCH."""
    if state not in SUITE_STATES:
        raise SuiteStateError(f"no suite state {state!r}")
    return "PENDING" if state == "PENDING" else "COMPARED"


def _ems_figs(ems_record: bytes) -> list[str]:
    report, problems = ems_check().check(ems_record, EMS_REQUIRED)
    if problems:
        raise SuiteStateError(f"the EMS record check reports {problems}")
    source = f"{g.EMS_RECORD_RELATIVE_PATH}@{packet46.blob_id(ems_record)}"
    verdict = report[2]
    rows = [("ems_verdict", verdict.replace(" ", "_"))]
    for line in report[3:]:
        _, field, one, arrow, two = line.split(" ")
        if arrow != "->":
            raise SuiteStateError(f"an EMS check line is not one difference: {line!r}")
        rows.append((f"ems_differs_{field.lower()}", f"{one}->{two}"))
    figs = [f"FIG {name} = {_token(value)} | source: {source} | command: {EMS_COMMAND}"
            for name, value in rows]
    return figs + (["", EMS_DIFFER_STATEMENT] if verdict == "RECORDS DIFFER" else [])


def render_ems_section(state: str, ems_record: bytes) -> str:
    """The packet's EMS section, keyed on the suite state alone: PENDING renders the same line
    whatever the EMS record holds, so that committing EMS record 1 (F) moves nothing."""
    if ems_section_state(state) == "PENDING":
        lines = [EMS_PENDING_LINE]
    else:
        lines = [EMS_INTRO, "", *_ems_figs(ems_record)]
    return "\n".join([EMS_HEADING, "", *lines])


def _section_problems(packet_text: str, heading: str, expected: str) -> list[str]:
    count = packet_text.split("\n").count(heading)
    if count != 1:
        return [f"{heading}: the packet holds it {count} times"]
    got = packet46.packet_section(packet_text, heading).rstrip("\n")
    return [f"{heading}: {problem}" for problem in packet46.packet_problems(got, expected)]


def suite_figure_problems(
    packet_text: str, record_json: str | None, mismatch_text: str | None
) -> list[str]:
    """Pure: the packet's suite section must equal `render_suite_section` for the state the
    committed records give."""
    try:
        expected = render_suite_section(
            suite_state(record_json, mismatch_text), record_json, mismatch_text
        )
    except (SuiteStateError, QuoteMarkerError) as error:
        return [f"{SUITE_HEADING}: {error}"]
    return _section_problems(packet_text, SUITE_HEADING, expected)


def ems_figure_problems(
    packet_text: str, record_json: str | None, mismatch_text: str | None, ems_record: bytes
) -> list[str]:
    """Pure but for the committed check script: the packet's EMS section must equal
    `render_ems_section` for the suite state the committed records give."""
    try:
        state = suite_state(record_json, mismatch_text)
        expected = render_ems_section(state, ems_record)
    except SuiteStateError as error:
        return [f"{EMS_HEADING}: {error}"]
    return _section_problems(packet_text, EMS_HEADING, expected)
