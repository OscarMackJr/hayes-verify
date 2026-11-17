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
        # 51-06 Task 3 (R51-17): a derived block of the v6.1 gate kind is checked by code.
        if block.kind == "derived" and DERIVED_ARMED:
            try:
                problems.extend(derived_problems(name, block, repository_root))
            except (QuoteMarkerError, OSError, KeyError, ValueError) as error:
                problems.append(f"{name}: {error}")
            continue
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
    lines = blank_pinned_forms("\n".join(lines)).split("\n")  # 51-06 Task 3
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
    scannable = blank_pinned_forms(scannable)  # 51-06 Task 3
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
# R51-94, G1: suite and EMS FIG sources cite the 10-character blob id every checker compares.
FIG_SOURCE_SHORT_ARMED: Final[bool] = True


def _fig_source(path: str, data: bytes) -> str:
    """`<path>@<id>`: the short blob id of `data` while FIG_SOURCE_SHORT_ARMED, else the full
    id (read at call time, so a test can disarm it in memory)."""
    ident = packet46.blob_id(data)
    if FIG_SOURCE_SHORT_ARMED:
        ident = packet46.short(ident)
    return f"{path}@{ident}"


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
        source = _fig_source(g.MEASURE_RELATIVE_PATH, record_json.encode("utf-8"))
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
    source = _fig_source(g.EMS_RECORD_RELATIVE_PATH, ems_record)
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


# ---------------------------------------------------------------------------------------------
# 51-06: each carried id's outcome and source (HGATE-01, SC1, D46-07). The outcome table is the
# agent-prepared reading of the records, labelled as such; it rules on nothing. A row is
# (id, outcome, qualifier, source path, start anchor, end anchor): the anchors slice the id's line
# or row in its source as `slice_quote` does, the start found exactly once in the committed blob.
# A DEBT_ALL id is quoted from its DEBT-IDS row of 47-DEBT-DISPOSITION.md.
# ---------------------------------------------------------------------------------------------

OUTCOME_WORDS: Final[tuple[str, ...]] = ("fixed", "recorded", "developer-accepted")
# v6.1 requirements ticked when 51-06 wrote this; HTST-04 (D51-03) and HGATE-* were ticked later.
FIX_REQUIREMENTS: Final[tuple[str, ...]] = (
    "HGOV-01", "HGOV-02", "HGOV-03",
    "HSEAL-01", "HSEAL-02", "HSEAL-03", "HSEAL-04", "HSEAL-05", "HSEAL-06", "HSEAL-07",
    "HCON-01", "HCON-02", "HSTO-01", "HSTO-02", "HTRM-01", "HTRM-02",
    "HRET-01", "HRET-02", "HRET-03",
    "HTST-01", "HTST-02", "HTST-03", "HTST-05", "HXF-01", "HXF-02", "HNYQ-01",
)
FIXED_IN_PHASE_51: Final[str] = "fixed in Phase 51 (51-01)"
CLOSED_BY_RECORD: Final[str] = "closed by record"
ACCEPTED_BY_RULING: Final[str] = "accepted by developer ruling"
CARRIED_BY_RULING: Final[str] = "carried open by developer ruling"
OPEN_UNDER_R50_30: Final[str] = "open, carried by developer ruling R50-30"
ORCHESTRATOR_PICK: Final[str] = "orchestrator pick, not a developer ruling"
AGENT_READING: Final[str] = "agent reading, not confirmed by the developer"
DEVELOPER_OWN_CHANGE: Final[str] = "developer's own uncommitted change"
OPEN_BY_SOURCE: Final[str] = "open, carried to this gate by its source record"


def fixed_under(requirement: str) -> str:
    """The qualifier of an id whose fix a ticked v6.1 requirement records."""
    return f"fixed in v6.1 under {requirement}"


OUTCOME_QUALIFIERS: Final[tuple[str, ...]] = (
    *(fixed_under(requirement) for requirement in FIX_REQUIREMENTS),
    FIXED_IN_PHASE_51,
    CLOSED_BY_RECORD,
    ACCEPTED_BY_RULING,
    CARRIED_BY_RULING,
    OPEN_UNDER_R50_30,
    ORCHESTRATOR_PICK,
    AGENT_READING,
    DEVELOPER_OWN_CHANGE,
    OPEN_BY_SOURCE,
    # 51-06 Task 2: HTST-04 was open then (R50-29); its id map records fixes; and the ids a v6.1
    # record states as recorded, not fixed, under the requirement that owns them.
    fixed_under("HTST-04"),
    "recorded in v6.1 under HCON-02",
    "recorded in v6.1 under HTRM-02",
    "recorded in v6.1 under HRET-03",
    "recorded in v6.1 under HTST-04",
)

ONE_LINE: Final[str] = packet46.ONE_LINE
PARAGRAPH: Final[str] = packet46.PARAGRAPH
through = packet46.through

_PH: Final[str] = ".planning/phases/"
DEBT_PATH: Final[str] = _PH + "47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md"
GATE46_PATH: Final[str] = (
    _PH + "46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md"
)
CLOSE60_PATH: Final[str] = ".planning/v6.0-CLOSE-RULINGS.md"
DISPATCH_PATH: Final[str] = ".planning/v6.1-DISPATCH-RULE.md"
R48P_PATH: Final[str] = _PH + "48-entry-seal-path/48-RULINGS-PLAN.md"
R48E_PATH: Final[str] = _PH + "48-entry-seal-path/48-RULINGS-EXECUTE.md"
V48_PATH: Final[str] = _PH + "48-entry-seal-path/48-VERIFICATION.md"

OutcomeRow = tuple[str, str, str, str, str, "str | None"]
_DASH: Final[str] = chr(0x2014)
_SELECTED: Final[str] = "**Option selected (verbatim):** "


def _debt(ident: str, outcome: str, qualifier: str, start: str | None = None) -> OutcomeRow:
    """A DEBT_ALL id quoted from its DEBT-IDS row, the row alone."""
    return (ident, outcome, qualifier, DEBT_PATH, start or f"| `{ident}` |", ONE_LINE)


def _gate46(ident: str, outcome: str, qualifier: str, question: str, end: str | None) -> OutcomeRow:
    """A v6.0 gate item quoted from its question line up to the next item's heading."""
    start = "**Question as asked:** How do you rule on " + question
    return (ident, outcome, qualifier, GATE46_PATH, start, end)


def _heading(name: str) -> str:
    return f"## {name} {_DASH} "


_C4: Final[tuple[str, str]] = (
    "## C4 -- Open items the closing gate does not cover",
    through(_SELECTED + '"Close, carry them"'),
)
_C5: Final[tuple[str, str]] = (
    "## C5 -- Nyquist validation",
    through(_SELECTED + '"Close, carry it"'),
)


def _ruling(
    ident: str, outcome: str, qualifier: str, path: str, heading: str, selected: str
) -> OutcomeRow:
    """A ruling quoted from its heading through its selection line."""
    return (ident, outcome, qualifier, path, heading, through(selected))


_R48_13: Final[tuple[str, str]] = (
    '### R48-13, header "Info"',
    through(_SELECTED + '"Carry to the gate'),
)
_V48_ALIAS: Final[tuple[str, str]] = (
    '  - truth: "Alias-reference residue of the WR48-04 reader-reference pin',
    through('    evidence: "48-04-SUMMARY.md'),
)
_V48_READINGS: Final[tuple[str, str]] = (
    '  - truth: "Agent readings in 48-SEAL-PATH-RECORD.md',
    through('    evidence: "Phase 51 goal:'),
)

# 51-06 Task 1: the families whose sources are the v6.0 records and Phases 47-48.
_OUTCOMES_V60_47_48: Final[tuple[OutcomeRow, ...]] = (
    # G_V60_GATE: 46-CHECKPOINT-CLOSING-GATE.md, each answer; the fix per REQUIREMENTS.md.
    _gate46("CR45-W2", "fixed", fixed_under("HSEAL-01"), "debt item CR45-W2",
            _heading("DEBT_T45_62")),
    _gate46("T-45-62", "fixed", fixed_under("HRET-01"), "debt item T-45-62",
            _heading("DEBT_T43_63")),
    _gate46("T-43-63", "fixed", fixed_under("HTRM-01"), "debt item T-43-63",
            _heading("DEBT_T43_64")),
    _gate46("T-43-64", "fixed", fixed_under("HSTO-01"), "debt item T-43-64",
            _heading("DEBT_CR43_07")),
    _gate46("CR43-07", "fixed", fixed_under("HSEAL-03"), "debt item CR43-07",
            _heading("DEBT_T44_119")),
    _gate46("T-44-119", "recorded", AGENT_READING, "debt item T-44-119",
            _heading("DEBT_T44_120")),
    _gate46("T-44-120", "fixed", fixed_under("HTST-03"), "debt item T-44-120",
            _heading("DEBT_T44_118")),
    _gate46("T-44-118", "fixed", fixed_under("HTST-01"), "debt item T-44-118",
            _heading("DEBT_T44_136")),
    _gate46("T-44-136", "fixed", fixed_under("HSEAL-05"), "debt item T-44-136",
            _heading("DEBT_ALL")),
    _gate46("ACCEPT", "developer-accepted", ACCEPTED_BY_RULING, "the run service as built",
            _heading("ACCEPT_WHY")),
    _gate46("DEBT_ALL", "recorded", AGENT_READING, "the debt listed in the review packet", None),
    # G_V60_C4C5: v6.0-CLOSE-RULINGS.md C4 and C5; the fix per REQUIREMENTS.md.
    ("WR41-02", "fixed", fixed_under("HCON-01"), CLOSE60_PATH, *_C4),
    ("WR44-03", "fixed", fixed_under("HSEAL-04"), CLOSE60_PATH, *_C4),
    ("CR45R3-W1", "fixed", fixed_under("HRET-02"), CLOSE60_PATH, *_C4),
    ("W1", "fixed", fixed_under("HSEAL-06"), CLOSE60_PATH, *_C4),
    ("W2", "fixed", fixed_under("HSTO-02"), CLOSE60_PATH, *_C4),
    ("W3", "fixed", fixed_under("HGOV-03"), CLOSE60_PATH, *_C4),
    ("W4", "recorded", DEVELOPER_OWN_CHANGE, CLOSE60_PATH, *_C4),
    ("Nyquist", "recorded", AGENT_READING, CLOSE60_PATH, *_C5),
    # G_P47: the DEBT-IDS rows Phase 47 closed by record or fixed, and the dispatch rule.
    _debt("R5-IN42-01", "recorded", CLOSED_BY_RECORD),
    _debt("T-43-12", "recorded", CLOSED_BY_RECORD),
    _debt("T-43-14", "recorded", CLOSED_BY_RECORD),
    _debt("T-43-52", "recorded", CLOSED_BY_RECORD),
    _debt("GC43-IN-08", "fixed", fixed_under("HGOV-03"),
          "| `GC43-IN-08` | W3 | FIXED IN 47 (D47-06) |"),
    ("HGOV-01", "fixed", fixed_under("HGOV-01"), DISPATCH_PATH,
     "Written 2026-11-04 by an agent (plan 47-01 Task 1, D47-01, HGOV-01)", PARAGRAPH),
    # G_P48: the DEBT-IDS rows owned by 48, and the rulings R48-01..R48-13.
    _debt("CR43-08", "fixed", fixed_under("HSEAL-02")),
    _debt("CR43-09", "recorded", AGENT_READING),
    _ruling("R48-01", "fixed", fixed_under("HSEAL-04"), R48P_PATH,
            '## R48-01, header "WR44-03 code"', _SELECTED + '"35 for fixture/corpus/set'),
    _ruling("R48-02", "developer-accepted", ACCEPTED_BY_RULING, R48P_PATH,
            '## R48-02, header "F1-F9"', _SELECTED + '"Authorize all nine'),
    _ruling("R48-03", "developer-accepted", ACCEPTED_BY_RULING, R48P_PATH,
            '## R48-03, header "W2 residue"', _SELECTED + '"Accept the race residue'),
    _ruling("R48-04", "fixed", fixed_under("HSEAL-03"), R48P_PATH,
            '## R48-04, header "Handler"', _SELECTED + '"Design B'),
    _ruling("R48-05", "developer-accepted", ACCEPTED_BY_RULING, R48P_PATH,
            '## R48-05, header "Cause name"', _SELECTED + '"Keep the existing cause'),
    _ruling("R48-06", "developer-accepted", ACCEPTED_BY_RULING, R48P_PATH,
            '## R48-06, header "Replay code"', _SELECTED + '"Accept and pin it'),
    _ruling("R48-07", "fixed", fixed_under("HSEAL-06"), R48E_PATH,
            '## R48-07, header "Dup test"', _SELECTED + '"F5-style stand-in'),
    _ruling("R48-08", "recorded", AGENT_READING, R48E_PATH,
            '### R48-08, header "Guard"', _SELECTED + '"Script files, rest of v6.1'),
    _ruling("R48-09", "fixed", fixed_under("HSEAL-04"), R48E_PATH,
            '### R48-09, header "Pre-check"', _SELECTED + '"Fall through to rebuild'),
    _ruling("R48-10", "fixed", fixed_under("HSEAL-04"), R48E_PATH,
            '## R48-10, header "R48-09 redo"', _SELECTED + '"Fall through, pins 3 to 4'),
    _ruling("R48-11", "fixed", fixed_under("HSEAL-04"), R48E_PATH,
            '### R48-11, header "CR48-01"', _SELECTED + '"Refuse 35 as a set mismatch'),
    _ruling("R48-12", "recorded", AGENT_READING, R48E_PATH,
            '### R48-12, header "Warnings"', "**Options selected (verbatim):** "),
    ("R48-13", "recorded", CARRIED_BY_RULING, R48E_PATH, *_R48_13),
    # IN48: the five Info items, carried by R48-13.
    *(
        (f"IN48-0{n}", "recorded", CARRIED_BY_RULING, R48E_PATH, *_R48_13)
        for n in range(1, 6)
    ),
    # P48_VERIF: the deferred items of 48-VERIFICATION.md, under agent labels.
    ("WR48-04-ALIAS", "recorded", OPEN_BY_SOURCE, V48_PATH, *_V48_ALIAS),
    *((f"SEALPATH-{n}", "recorded", AGENT_READING, V48_PATH, *_V48_READINGS) for n in (1, 2, 3)),
    # DEBT_B6 and DEBT_NOOWN: the DEBT-IDS rows with owner 51 gate, open.
    *(
        _debt(ident, "recorded", OPEN_BY_SOURCE)
        for ident in (
            "CR40-21", "CR40-22", "CR40R4-16", "CR40R8-01", "CR40R8-03", "CR40R8-04",
            "The slowest shard, shard-4, ran 3586.83 s", "CR40R5-07", "CR40R5-08", "CR40R5-10",
            "CR45R2-I2", "45-07 amended its own commit before any other commit",
            "The 45-07 judge waives three Phase 40 binding messages",
        )
    ),
)

S5014_PATH: Final[str] = _PH + "50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md"
S5015_PATH: Final[str] = _PH + "50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md"
S5016_PATH: Final[str] = _PH + "50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md"
D49_PATH: Final[str] = (
    _PH + "49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md"
)
R49P_PATH: Final[str] = _PH + "49-contract-store-terminal-retained-hardening/49-RULINGS-PLAN.md"
R49E_PATH: Final[str] = _PH + "49-contract-store-terminal-retained-hardening/49-RULINGS-EXECUTE.md"
R50P_PATH: Final[str] = _PH + "50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md"
R50E_PATH: Final[str] = _PH + "50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md"
HARDENING49_PATH: Final[str] = (
    _PH + "49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md"
)
GOVERNANCE50_PATH: Final[str] = (
    _PH + "50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md"
)
Q11_PATH: Final[str] = g.Q11_SOURCE_PATH
# The test file and the definition whose earliest commit is the 51-01 fix of the self-key escape.
SELFKEY_FIX_PATH: Final[str] = "tests/test_run_service_store_gates.py"
SELFKEY_FIX_MARKER: Final[str] = "def namespace_allowlist_problems"
SELFKEY_FIX_PLAN: Final[str] = "51-01"


def _carry(ident: str, outcome: str, qualifier: str, path: str, start: str,
           end: str | None = ONE_LINE) -> OutcomeRow:
    """An id quoted from its carry line or lines in a Phase 50 SUMMARY."""
    return (ident, outcome, qualifier, path, start, end)


# (id, outcome, qualifier, header text, selected label): rulings quoted heading through selection.
_R49_RULINGS: Final[tuple[tuple[str, str, str, str, str], ...]] = (
    ("R49-01", "developer-accepted", ACCEPTED_BY_RULING, "F1-F7",
     "Authorize all seven as listed (Recommended)"),
    ("R49-02", "fixed", fixed_under("HTRM-02"), "B-01 read", "By name, 0 hits (Recommended)"),
    ("R49-03", "developer-accepted", ACCEPTED_BY_RULING, "Gate fails",
     "Pass if only those 2 fail (Recommended)"),
    ("R49-04", "recorded", "recorded in v6.1 under HTRM-02", "GC43-IN-05",
     "Closed by R44-14 (Recommended)"),
    ("R49-05", "fixed", fixed_under("HRET-02"), "replace gate",
     "Respell with re.sub (Recommended)"),
    ("R49-06", "developer-accepted", ACCEPTED_BY_RULING, "Gate timeouts",
     "Accept as known (Recommended)"),
)
_R50_RULINGS: Final[tuple[tuple[str, str, str, str, str], ...]] = (
    ("R50-01", "fixed", fixed_under("HTST-04"), "S2 count",
     "Print only when they differ (Recommended)"),
    ("R50-02", "fixed", fixed_under("HTST-04"), "S3 env",
     "New test, extend recorder; src read is a stop (Recommended)"),
    ("R50-03", "recorded", AGENT_READING, "S4 scope", "Scope both, keep :1826 leg (Recommended)"),
    ("R50-04", "recorded", AGENT_READING, "Prose", "Rewrite to match (Recommended)"),
    ("R50-05", "recorded", AGENT_READING, "S8 EMS", "Before 50-01 (Recommended)"),
    ("R50-06", "recorded", AGENT_READING, "S1 list", "Rule at the checkpoint (Recommended)"),
    ("R50-07", "recorded", AGENT_READING, "Nyq evidence", "One extra background run (Recommended)"),
    ("R50-08", "recorded", AGENT_READING, "More prose",
     "Rewrite to match, as R50-04 (Recommended)"),
    ("R50-09", "developer-accepted", ACCEPTED_BY_RULING, "50-01 stop",
     "Glob over-match; accept (Recommended)"),
    ("R50-10", "recorded", AGENT_READING, "Stale line",
     "Rewrite in a small follow-up commit (Recommended)"),
    ("R50-11", "recorded", AGENT_READING, "EMS #2", "After the gate (Recommended)"),
    ("R50-12", "recorded", AGENT_READING, "R50-07 files", "All 50, glob included (Recommended)"),
    ("R50-13", "recorded", AGENT_READING, "50-08 stop", "Add it as a measured home (Recommended)"),
    ("R50-14", "recorded", AGENT_READING, "CR50-C1", "Gap plan: fix in Phase 50 (Recommended)"),
    ("R50-15", "recorded", AGENT_READING, "Warnings",
     "Fix all three in the gap plan (Recommended)"),
    ("R50-16", "recorded", CARRIED_BY_RULING, "Info + rerun",
     "Carry info; rerun changed files (Recommended)"),
    ("R50-19", "recorded", AGENT_READING, "R2 Criticals", "Gap plan 50-15: fix both (Recommended)"),
    ("R50-20", "recorded", CARRIED_BY_RULING, "R2 W1 + info",
     "Carry W1, I1, I2 to Phase 51 (Recommended)"),
    ("R50-21", "recorded", AGENT_READING, "SC5 order", "Record-only re-confirmation (Recommended)"),
    ("R50-22", "recorded", AGENT_READING, "Ph49 debt",
     "Append to 49-REVIEW-DISPOSITION.md (Recommended)"),
    ("R50-23", "recorded", AGENT_READING, "Comp scope",
     "Add a comprehension-scope rule (Recommended)"),
    ("R50-24", "recorded", AGENT_READING, "B1 RED",
     "Accept the b1-guard substitute (Recommended)"),
    ("R50-26", "recorded", AGENT_READING, "Class attr",
     "Add one fail-closed rule in 50-15 (Recommended)"),
    ("R50-28", "recorded", AGENT_READING, "R3 findings",
     "Fix W2 in a tiny plan; carry W1, I1-I3 (Recommended)"),
    ("R50-29", "recorded", CARRIED_BY_RULING, "HTST-04",
     "Leave HTST-04 unticked; close Phase 50 (Recommended)"),
    ("R50-30", "recorded", CARRIED_BY_RULING, "Scratch rows",
     "Record it as Phase 51 governance debt (Recommended)"),
)


def _ruled(rows: tuple[tuple[str, str, str, str, str], ...], plan_path: str, execute_path: str,
           last_plan: int) -> tuple[OutcomeRow, ...]:
    return tuple(
        _ruling(ident, outcome, qualifier,
                plan_path if int(ident[4:]) <= last_plan else execute_path,
                f'## {ident}, header "{header}"', f'{_SELECTED}"{selected}"')
        for ident, outcome, qualifier, header, selected in rows
    )


# G_P49 DEBT-IDS rows: (id, outcome, qualifier), each read from its 49-HARDENING-RECORD.md entry.
_DEBT_49: Final[tuple[tuple[str, str, str], ...]] = (
    ("IN41-01", "recorded", "recorded in v6.1 under HCON-02"),
    ("IN41-02", "recorded", "recorded in v6.1 under HCON-02"),
    ("IN41-03", "fixed", fixed_under("HCON-02")),
    ("IN41-04", "recorded", "recorded in v6.1 under HCON-02"),
    ("IN41-06", "recorded", "recorded in v6.1 under HCON-02"),
    ("IN41-07", "recorded", "recorded in v6.1 under HCON-02"),
    ("R2-IN42-02", "fixed", fixed_under("HSTO-02")),
    ("CR43-10", "fixed", fixed_under("HTRM-02")),
    ("GC43-IN-05", "recorded", "recorded in v6.1 under HTRM-02"),
    ("GC43-IN-07", "recorded", "recorded in v6.1 under HTRM-02"),
    ("GC43B-IN-01", "fixed", fixed_under("HTRM-02")),
    ("GC43B-IN-02", "fixed", fixed_under("HTRM-02")),
    ("GC43C-IN-01", "fixed", fixed_under("HTRM-02")),
    ("GC43C-IN-02", "recorded", "recorded in v6.1 under HTRM-02"),
    ("GC43C-IN-03", "fixed", fixed_under("HTRM-02")),
    ("GC43D-IN-01", "fixed", fixed_under("HTRM-02")),
    ("GC43D-IN-02", "fixed", fixed_under("HTRM-02")),
    ("GC43D-IN-03", "fixed", fixed_under("HTRM-02")),
    ("GC43D-IN-04", "fixed", fixed_under("HTRM-02")),
    ("CR45-I1", "recorded", "recorded in v6.1 under HRET-03"),
    ("CR45-I2", "fixed", fixed_under("HRET-03")),
    ("CR45-I3", "fixed", fixed_under("HRET-03")),
    ("CR45-I4", "fixed", fixed_under("HRET-03")),
    ("CR45-I5", "fixed", fixed_under("HRET-03")),
    ("CR45R3-I1", "fixed", fixed_under("HRET-03")),
    ("CR45R3-I2", "recorded", "recorded in v6.1 under HRET-03"),
)
# G_P50 DEBT-IDS rows: (id, outcome, qualifier), each read from its row of the HTST-04 id map in
# 50-GOVERNANCE-RECORD.md, except the 13 known failing ids (REQUIREMENTS.md HXF-02).
_DEBT_50: Final[tuple[tuple[str, str, str], ...]] = (
    ("CR40-04", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-05", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-06", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-09", "recorded", AGENT_READING),
    ("CR40-14", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-15", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-16", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-17", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-18", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40-19", "fixed", fixed_under("HTST-04")),
    ("CR40-20", "fixed", fixed_under("HTST-04")),
    ("CR40R4-08", "fixed", fixed_under("HTST-04")),
    ("CR40R4-09", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R4-10", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R4-11", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R4-12", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R4-13", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R4-14", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R4-15", "recorded", AGENT_READING),
    ("CR40R4-17", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R7-02", "fixed", fixed_under("HTST-04")),
    ("CR40R7-03", "fixed", fixed_under("HTST-04")),
    ("CR40R7-04", "recorded", CLOSED_BY_RECORD),
    ("CR40R8-02", "fixed", fixed_under("HTST-04")),
    ("CR40R5-03", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR40R5-04", "fixed", fixed_under("HTST-04")),
    ("CR40R5-06", "fixed", fixed_under("HTST-04")),
    ("CR40R5-09", "recorded", CLOSED_BY_RECORD),
    ("IN41-05", "fixed", fixed_under("HTST-03")),
    ("R5-IN42-02", "recorded", AGENT_READING),
    ("R5-IN42-03", "recorded", AGENT_READING),
    ("CR43-11", "fixed", fixed_under("HTST-04")),
    ("UR44-07", "recorded", "recorded in v6.1 under HTST-04"),
    ("CR45R2-I1", "fixed", fixed_under("HTST-04")),
    ("CR45R2-I3", "recorded", AGENT_READING),
    ("The 13 known failing ids are pre-existing and unchanged", "developer-accepted",
     ACCEPTED_BY_RULING),
)
_T43_B12: Final[tuple[str, ...]] = (
    "T-43-13", "T-43-31", "T-43-34", "T-43-38", "T-43-50", "T-43-54", "T-43-57", "T-43-68",
    "T-43-72", "T-43-77", "T-43-84", "T-43-86", "T-43-89",
)
_P50_15_SELFKEY: Final[str] = "- R50-27-SELF-KEY An open Critical that predates Phase 50"

# 51-06 Task 2: the families whose sources are Phases 49-50, 44-45 and the Q11 picks.
_OUTCOMES_49_50_44_45: Final[tuple[OutcomeRow, ...]] = (
    # SELFKEY: the 50-15 carry line; fixed by the 51-01 allowlist (SELFKEY_FIX_*).
    _carry("R50-27", "fixed", FIXED_IN_PHASE_51, S5015_PATH, _P50_15_SELFKEY),
    # CR49: the carried-debt rows of 49-REVIEW-DISPOSITION.md (standing ruling of 2026-09-17).
    *(
        (ident, "recorded", CARRIED_BY_RULING, D49_PATH, f"| {ident} |", ONE_LINE)
        for ident in ("CR49-W1", "CR49-W2", "CR49-W3", "CR49-W4", "CR49-W5", "CR49-I1",
                      "CR49-I2", "CR49-I3")
    ),
    # G_P49: the DEBT-IDS rows owned by 49, and the rulings R49-01..R49-06.
    *(_debt(ident, outcome, qualifier) for ident, outcome, qualifier in _DEBT_49),
    *_ruled(_R49_RULINGS, R49P_PATH, R49E_PATH, 3),
    # P50_14: the 50-14 carry lines (R50-16, R50-17, R50-18).
    *(
        _carry(f"CR50-I{n}", "recorded", CARRIED_BY_RULING, S5014_PATH, f"- CR50-I{n} ")
        for n in range(1, 6)
    ),
    _carry("R50-17", "recorded", CARRIED_BY_RULING, S5014_PATH, "- R50-17 "),
    _carry("R50-18", "recorded", CARRIED_BY_RULING, S5014_PATH,
           "- R50-18 `from sys import breakpointhook`",
           through("- R50-18 a debugger module or breakpoint name")),
    # P50_15: the 50-15 carry lines other than the self-key escape.
    _carry("R50-25", "developer-accepted", ACCEPTED_BY_RULING, S5015_PATH,
           "- R50-25-R5-IN42-02 "),
    _carry("CR50R2-W1", "recorded", CARRIED_BY_RULING, S5015_PATH, "- CR50R2-W1 "),
    _carry("CR50R2-I1", "recorded", AGENT_READING, S5015_PATH, "- CR50R2-I1 "),
    _carry("CR50R2-I2", "recorded", CARRIED_BY_RULING, S5015_PATH, "- CR50R2-I2 "),
    # P50_16: the 50-16 carry bullets (R50-28).
    _carry("CR50R3-W1", "recorded", CARRIED_BY_RULING, S5016_PATH, "- CR50R3-W1 --",
           "- CR50R3-I1 --"),
    _carry("CR50R3-I1", "recorded", CARRIED_BY_RULING, S5016_PATH, "- CR50R3-I1 --",
           "- CR50R3-I2 --"),
    _carry("CR50R3-I2", "recorded", CARRIED_BY_RULING, S5016_PATH, "- CR50R3-I2 --",
           "- CR50R3-I3 --"),
    _carry("CR50R3-I3", "recorded", CARRIED_BY_RULING, S5016_PATH, "- CR50R3-I3 --",
           "- R50-30-SCRATCH-ROWS --"),
    # R50_30: the three rows of the R50-30 scratch-rows bullet, open (OD51-01).
    *(
        _carry(ident, "recorded", OPEN_UNDER_R50_30, S5016_PATH, "- R50-30-SCRATCH-ROWS --",
               PARAGRAPH)
        for ident in ("T-50-114", "T-50-115", "T-50-122")
    ),
    # G_P50: the DEBT-IDS rows owned by 50, and the rulings of Phase 50 not carried singly.
    *(_debt(ident, outcome, qualifier) for ident, outcome, qualifier in _DEBT_50),
    *_ruled(_R50_RULINGS, R50P_PATH, R50E_PATH, 8),
    # G_P4445: the B12 and B18 DEBT-IDS rows; the twelve R51-04 picks are orchestrator picks.
    *(_debt(ident, "recorded", OPEN_BY_SOURCE) for ident in _T43_B12),
    *(_debt(ident, "recorded", ORCHESTRATOR_PICK) for ident in g.R51_04_PICKS),
    # The eight Q11 picks: the slices the gate quotes (R51-07), each an orchestrator pick.
    *(
        (g.COVERS[item][0], "recorded", ORCHESTRATOR_PICK, Q11_PATH, g.Q11_ANCHORS[item][0],
         through(g.Q11_ANCHORS[item][1]))
        for item in g.Q11_ITEMS
    ),
)

ID_OUTCOMES: Final[tuple[OutcomeRow, ...]] = _OUTCOMES_V60_47_48 + _OUTCOMES_49_50_44_45

# The line of a later record naming a DEBT_ALL id and its outcome, quoted after the id's DEBT-IDS
# row (its first quote): the 49-HARDENING-RECORD.md entry or the 50-GOVERNANCE-RECORD.md id-map
# row. id -> (path, start, end).
OUTCOME_RECORD_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    **{
        ident: (HARDENING49_PATH, f"- {ident} (", ONE_LINE)
        for ident, _, _ in _DEBT_49
    },
    **{
        ident: (GOVERNANCE50_PATH, f"| {ident} |", ONE_LINE)
        for ident, _, _ in _DEBT_50
        if not ident.startswith("The ")
    },
}


# ---------------------------------------------------------------------------------------------
# 51-06 Task 3: the per-item packet sections. Each covered id is quoted from its ID_OUTCOMES row
# (and, for a DEBT_ALL id a later record names, from that record too) and followed by one
# outcome line; the item's title, covered ids and question are gate-derived blocks, read from
# tests/v61_closing_gate.py as committed at HEAD (R51-17: the v6.1 derived kind).
# ---------------------------------------------------------------------------------------------

SECTION_HEADING_PREFIX: Final[str] = "## Section "
COVERS_LABEL: Final[str] = "**Covers ids:**"
QUESTION_LABEL: Final[str] = "**Question as it will be asked:**"
OUTCOME_PREFIX: Final[str] = "**Outcome (agent-prepared reading):** "
OUTCOME_SEPARATOR: Final[str] = " -- "


def quote_id(ident: str, prefix: str = "ID") -> str:
    """The quote id of a carried id: `ID-` (its source) or `OUT-` (its outcome record), then the
    id with every run of other characters than letters and digits made one hyphen."""
    return f"{prefix}-" + re.sub(r"[^A-Za-z0-9]+", "-", ident).strip("-")


def outcome_line(outcome: str, qualifier: str) -> str:
    return f"{OUTCOME_PREFIX}{outcome}{OUTCOME_SEPARATOR}{qualifier}"


OUTCOME_ROWS: Final[dict[str, OutcomeRow]] = {row[0]: row for row in ID_OUTCOMES}
ITEM_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    **{quote_id(row[0]): (row[3], row[4], row[5]) for row in ID_OUTCOMES},
    **{quote_id(ident, "OUT"): source for ident, source in OUTCOME_RECORD_QUOTES.items()},
}
# QUOTES is the packet's quote table (51-05: "filled by later plans"); the item quotes join it.
QUOTES.update(ITEM_QUOTES)

# The v6.1 derived kind: `gate`, over the committed gate module, three fields per item.
DERIVED_ARMED: bool = True
GATE_RELATIVE_PATH: Final[str] = "tests/v61_closing_gate.py"
GATE_KIND: Final[str] = "gate"
GATE_DERIVED_FIELDS: Final[tuple[str, ...]] = ("TITLE", "COVERS", "QUESTION")
_GATE_LOCATOR_RE: Final[re.Pattern[str]] = re.compile(r"^([A-Z]+)\[([A-Za-z0-9_]+)\]$")


def gate_items(field: str, item: str) -> list[str]:
    """What a gate-derived block of `field` lists for `item`, read from the imported gate module:
    the title; the covered ids, one per entry; the question, then each offered label with its
    description, in order."""
    if field == "TITLE":
        return [g.ITEM_TITLES[item]]
    if field == "COVERS":
        return list(g.COVERS[item])
    if field == "QUESTION":
        return [
            g.QUESTIONS[item],
            *(
                f"{label}{OUTCOME_SEPARATOR}{g.OPTION_DESCRIPTIONS[item][label]}"
                for label in g.OFFERED_OPTIONS[item]
            ),
        ]
    raise KeyError(f"no gate-derived field {field}")


def gate_derived_id(field: str, item: str) -> str:
    return f"{field}-{item}"


def gate_derived_lines(field: str, item: str, *, repository_root: Path = REPO_ROOT) -> list[str]:
    """A gate-derived block citing the blob id of the gate module at HEAD."""
    data = blob_at(repository_root, "HEAD", GATE_RELATIVE_PATH)
    return packet46.derived_lines(
        gate_derived_id(field, item), GATE_RELATIVE_PATH, packet46.blob_id(data), GATE_KIND,
        f"{field}[{item}]", gate_items(field, item),
    )


def derived_problems(name: str, block: packet46.Block, root: Path = REPO_ROOT) -> list[str]:
    """A derived block of another kind, path, field or item; an id that is not the one its
    locator gives; a cited id that is not the gate module's blob at HEAD; a working gate module
    or an imported one that is not that blob; an empty body; a body that differs from the
    gate module's values."""
    kind, _, locator = block.where.partition(":")
    match = _GATE_LOCATOR_RE.match(locator)
    if kind == GATE_KIND and match is not None and match.group(1) == ASK_FIELD:  # 51-07 Task 1
        return ask_derived_problems(name, block, match.group(2), root)
    if kind != GATE_KIND or match is None or match.group(1) not in GATE_DERIVED_FIELDS:
        return [DERIVED_PROBLEM.format(name=name)]
    field, item = match.groups()
    if item not in g.ITEM_IDS:
        return [f"{name}: {item} is not a gate item"]
    if block.path != GATE_RELATIVE_PATH:
        return [f"{name}: path {block.path} is not {GATE_RELATIVE_PATH}"]
    problems: list[str] = []
    if block.ident != gate_derived_id(field, item):
        problems.append(f"{name}: the id is not {gate_derived_id(field, item)}")
    head = blob_at(root, "HEAD", GATE_RELATIVE_PATH)
    if packet46.short(packet46.blob_id(head)) != block.commit:
        problems.append(f"{name}: {block.commit} is not the blob of {GATE_RELATIVE_PATH} at HEAD")
    if (root / GATE_RELATIVE_PATH).read_bytes() != head:
        problems.append(f"{name}: {GATE_RELATIVE_PATH} differs from HEAD")
    if Path(g.__file__).resolve() != (root / GATE_RELATIVE_PATH).resolve():
        problems.append(f"{name}: the imported gate module is not {GATE_RELATIVE_PATH}")
    body = packet46.unquote(block.lines)
    if body == "":
        problems.append(f"{name}: the derived body is empty")
    if body != "\n".join(gate_items(field, item)):
        problems.append(f"{name}: body differs from the gate module")
    return problems


# Lines of a pinned form, blanked before the number and no-ruling sweeps, as a well-formed FIG
# line is blanked before the number sweep (51-05, R51-17): a section heading naming a gate item
# exactly, and an outcome line holding exactly one pinned outcome word and one pinned qualifier.
# Any other text on such a line is swept as usual.
PINNED_FORMS_ARMED: bool = True


@functools.cache
def pinned_form_lines() -> frozenset[str]:
    return frozenset(
        {SECTION_HEADING_PREFIX + item for item in g.ITEM_IDS}
        | {outcome_line(word, qualifier) for word in OUTCOME_WORDS for qualifier in
           OUTCOME_QUALIFIERS}
    )


def blank_pinned_forms(text: str) -> str:
    """`text` with each pinned-form line made empty, line numbers kept."""
    if not PINNED_FORMS_ARMED:
        return text
    forms = pinned_form_lines()
    forms = forms & used_form_lines() if USED_FORMS_ARMED else forms  # CR51-W2: forms in use
    forms = forms | PACKET_PINNED_LINES  # 51-07 Task 1: the packet's own two pinned lines
    return "\n".join("" if line in forms else line for line in text.split("\n"))


@functools.cache
def _path_commits(path: str) -> tuple[str, ...]:
    """The commits reachable from HEAD that touch `path`, oldest first."""
    out = packet46._git_out(REPO_ROOT, "log", "--format=%H", "--reverse", "HEAD", "--", path)
    return tuple(out.decode("ascii").split())


@functools.cache
def _text_at(commit: str, path: str) -> str:
    return _decoded(blob_at(REPO_ROOT, commit, path))


def _first_commit_holding(path: str, marker: str) -> str:
    """The oldest commit touching `path` whose blob holds `marker`: the commit
    `earliest_commit_holding` names for a marker that, once added, stays (`block_problems` checks
    each rendered block against that function), read once per commit instead of once per quote."""
    for commit in _path_commits(path):
        try:
            if marker in _text_at(commit, path):
                return commit
        except OSError:
            continue
    raise QuoteMarkerError(f"no commit holds {marker!r} in {path}")


@functools.cache
def _quote_lines(quote: str) -> tuple[str, ...]:
    """The quote block of an item quote, as `quote_block` renders it."""
    path, start, end = ITEM_QUOTES[quote]
    commit = _first_commit_holding(path, start)
    source = _text_at(commit, path)
    text = slice_quote(source, start, end)
    return tuple(packet46.quote_lines(quote, path, commit, packet46.start_line(source, start),
                                      text))


def render_item_section(item: str) -> str:
    """One gate item's packet section, without a trailing newline."""
    out: list[str] = [SECTION_HEADING_PREFIX + item, ""]
    out += [*gate_derived_lines("TITLE", item), ""]
    out += [COVERS_LABEL, "", *gate_derived_lines("COVERS", item), ""]
    for ident in g.COVERS[item]:
        _, outcome, qualifier, _, _, _ = OUTCOME_ROWS[ident]
        out += _quote_lines(quote_id(ident))
        if ident in OUTCOME_RECORD_QUOTES:
            out += _quote_lines(quote_id(ident, "OUT"))
        out += [outcome_line(outcome, qualifier), ""]
    out += [QUESTION_LABEL, "", *gate_derived_lines("QUESTION", item)]
    return "\n".join(out)


def render_item_sections() -> str:
    """Every item section, in ITEM_IDS order, separated by one blank line."""
    return "\n\n".join(render_item_section(item) for item in g.ITEM_IDS)


# ---------------------------------------------------------------------------------------------
# 51-07 Task 1: the whole packet, rendered by code and written only by write_packet (HGATE-01,
# SC1, D46-07..D46-10, D51-03, D51-04, D51-12, D51-13, R51-04, OD51-01). The renderer reads the
# working-tree copies of the ledger and of the suite and EMS records, so that a later plan can
# render before it commits them (51-08, 51-10); at a clean HEAD those are the committed bytes,
# and the tests compare the committed packet there. Every other input is read from git.
# ---------------------------------------------------------------------------------------------

PACKET_TITLE: Final[str] = "# Phase 51 -- v6.1 Closing Gate Review Packet"
SCOPE_HEADING: Final[str] = "## Scope and CLAUDE.md as committed"
DISCLOSURES_HEADING: Final[str] = "## Disclosures"
Q11_HEADING: Final[str] = "## Q11"
FREEZE_HEADING: Final[str] = "## Self-key fix and HTST-04"
QUESTIONS_HEADING: Final[str] = "## Questions as they will be asked"
PACKET_HEADINGS: Final[tuple[str, ...]] = (
    SCOPE_HEADING,
    DISCLOSURES_HEADING,
    Q11_HEADING,
    FREEZE_HEADING,
    *(SECTION_HEADING_PREFIX + item for item in g.ITEM_IDS),
    SUITE_HEADING,
    EMS_HEADING,
    QUESTIONS_HEADING,
)
FREEZE_PENDING_LINE: Final[str] = "Pending: recorded in 51-08 after review closes (D51-03)."
# The packet's own pinned lines, blanked before the number and no-ruling sweeps as the 51-06
# pinned forms are: the Q11 heading the gate questions name, and the pending freeze line.
PACKET_PINNED_LINES: Final[frozenset[str]] = frozenset({Q11_HEADING, FREEZE_PENDING_LINE})

RULINGS_PLAN_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/51-RULINGS-PLAN.md"
CONTEXT_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/51-CONTEXT.md"
V49_PATH: Final[str] = _PH + "49-contract-store-terminal-retained-hardening/49-VERIFICATION.md"
R45E_PATH: Final[str] = (
    _PH + "45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md"
)
LEDGER_RELATIVE_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/51-RED-OBSERVATIONS.md"
REQUIREMENTS_RELATIVE_PATH: Final[str] = ".planning/REQUIREMENTS.md"
PROBE_COPIES: Final[tuple[str, ...]] = (
    f"{g.PHASE_RELATIVE_DIR}/51-ALLOWLIST-PROBE.py.txt",
    f"{g.PHASE_RELATIVE_DIR}/51-SHARD-FLOOR-PROBE.py.txt",
    f"{g.PHASE_RELATIVE_DIR}/51-Q11-SWEEP-PROBE.py.txt",
)
_PICK_SELECTION: Final[str] = "**Selection (orchestrator under R44-95):** "


def _picked(heading: str, selection: str) -> tuple[str, str, str]:
    """An R44-95 pick quoted from its ruling heading through its orchestrator selection line."""
    return (Q11_PATH, heading, through(f'{_PICK_SELECTION}"{selection} (Recommended)"'))


# R51-04: the twelve further picks, each quoted from the record where it was made; the two
# CR45R2 picks share one paragraph. quote id -> (path, start, end).
PICK_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "PICK-R44-96": _picked('## R44-96, header "PR44-01"', "Fix in 44-22"),
    "PICK-R44-97": _picked('## R44-97, header "PR44-02"', "Fix additively in 44-22"),
    "PICK-R44-99": _picked('## R44-99, header "Full suite"', "After 44-22 and its review"),
    "PICK-R44-100": _picked('## R44-100, header "String args"', "Keep it"),
    "PICK-R44-103": _picked('## R44-103, header "All-threads names"', "Keep them"),
    "PICK-R44-105": _picked('## R44-105, header "Full suite"', "44-22 is last; run it now"),
    "PICK-R44-113": (Q11_PATH, "- R44-113 (", "- R44-114 ("),
    "PICK-R44-114": (Q11_PATH, "- R44-114 (", "- R44-115 ("),
    "PICK-R44-115": (Q11_PATH, "- R44-115 (", PARAGRAPH),
    "PICK-R44-119": (Q11_PATH, "- R44-119 (", PARAGRAPH),
    "PICK-CR45R2-W2-W3": (
        R45E_PATH, "**Agent selections under the standing delegation**", PARAGRAPH
    ),
}
# Which pick quote holds each R51-04 id, in R51_04_PICKS order.
PICK_QUOTE_OF: Final[dict[str, str]] = {
    ident: ("PICK-CR45R2-W2-W3" if ident.startswith("CR45R2-") else quote_id(ident, "PICK"))
    for ident in g.R51_04_PICKS
}
# The ten R51-04 ids whose DEBT-IDS row is in scoping group B18 ("ratify or reopen at the gate").
B18_PICKS: Final[tuple[str, ...]] = (
    "R44-96", "R44-97", "R44-100", "R44-103", "R44-113", "R44-114", "R44-115", "R44-119",
    "CR45R2-W2", "CR45R2-W3",
)
B18_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    quote_id(ident, "B18"): (DEBT_PATH, f"| `{ident}` | B18 |", ONE_LINE) for ident in B18_PICKS
}
_OPTION_SELECTED: Final[str] = "**Option selected (verbatim):** "
DISCLOSURE_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "DISC-D51-13": (
        CONTEXT_PATH, "- **D51-13 Only the eight named picks are covered:**", PARAGRAPH
    ),
    "DISC-R51-04": (
        RULINGS_PLAN_PATH,
        "## R51-04 -- The twelve further agent-only picks",
        through(_OPTION_SELECTED + '"Disclose, and name in a group ratify (Recommended)"'),
    ),
    "DISC-R49-03": (
        V49_PATH,
        "  These two are admitted by **R49-03**",
        through("  `AssertionError` on `ems_commit` first"),
    ),
    "DISC-R49-06": (V49_PATH, "  These two are admitted by **R49-06**", PARAGRAPH),
    "DISC-OD51-01-02": (RULINGS_PLAN_PATH, "- **OD51-01 (research Open Question 5).**", PARAGRAPH),
    "DISC-R51-05": (
        RULINGS_PLAN_PATH,
        "## R51-05 -- Further sweeps inside the Q11 quote span",
        through(_OPTION_SELECTED + '"Extend the span exemption (Recommended)"'),
    ),
    "DISC-EXEMPT-SWEEPS": (
        GATE_RELATIVE_PATH,
        "QUOTE_SPAN_EXEMPT_SWEEPS: tuple[str, ...] = (",
        through('    "ruling_text_problems",'),
    ),
}
Q11_SECTION_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "R44-95-DELEGATION": (Q11_PATH, f'"{g.R44_95_DELEGATION}"', ONE_LINE),
    "R44-95-APPLIED": (
        Q11_PATH,
        "**How the orchestrator applies it (its reading, not part of the message).**",
        through('  here as "Orchestrator selection under R44-95 (the recommended option)"'),
    ),
}
CLAUDE_SCOPE_QUOTE: Final[str] = "CLAUDE-SCOPE"
SCOPE_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    CLAUDE_SCOPE_QUOTE: (CLAUDE_PATH, "No live run, live evidence acquisition", PARAGRAPH),
}
PACKET_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    **SCOPE_QUOTES,
    **PICK_QUOTES,
    **B18_QUOTES,
    **DISCLOSURE_QUOTES,
    **Q11_SECTION_QUOTES,
}
QUOTES.update(PACKET_QUOTES)


@functools.cache
def _packet_quote_lines(quote: str) -> tuple[str, ...]:
    """The quote block of a packet quote, as `quote_block` renders it."""
    path, start, end = PACKET_QUOTES[quote]
    commit = _first_commit_holding(path, start)
    source = _text_at(commit, path)
    text = slice_quote(source, start, end)
    return tuple(packet46.quote_lines(quote, path, commit, packet46.start_line(source, start),
                                      text))


def _blocks(*quotes: str) -> list[str]:
    """The quote blocks named, each followed by one blank line."""
    out: list[str] = []
    for quote in quotes:
        out += [*_packet_quote_lines(quote), ""]
    return out


# --- section 2: Scope and CLAUDE.md as committed (D46-08, D46-09, SC4) ----------------------

SC4_BASE: Final[str] = packet46.short(g.OPENING_COMMIT)
SC4_COMMAND: Final[str] = f"git diff --quiet {SC4_BASE} HEAD -- {CLAUDE_PATH}"


def sc4_exit(repository_root: Path = REPO_ROOT) -> int:
    """The exit code of SC4_COMMAND: committed trees only, never the working file."""
    code, _ = packet46._run_git(
        str(repository_root), "diff", "--quiet", SC4_BASE, "HEAD", "--", CLAUDE_PATH
    )
    return code


def render_scope_section(repository_root: Path = REPO_ROOT) -> str:
    root = repository_root
    _, start, end = SCOPE_QUOTES[CLAUDE_SCOPE_QUOTE]
    block = _packet_quote_lines(CLAUDE_SCOPE_QUOTE)
    if packet46.unquote(list(block)) != slice_quote(opening_claude_text(root), start, end):
        raise QuoteMarkerError("the Scope quote differs from CLAUDE.md at the v6.1 opening commit")
    claude_blob = packet46.short(packet46.blob_id(blob_at(root, "HEAD", CLAUDE_PATH)))
    lines = [
        SCOPE_HEADING,
        "",
        "CLAUDE.md Section Scope, quoted from the committed copy and never from the working file:",
        "",
        *_blocks(CLAUDE_SCOPE_QUOTE),
        (
            "The renderer checks that the quote equals the same lines of CLAUDE.md as committed "
            "at the v6.1 opening commit, read by `opening_claude_text`."
        ),
        "",
        (
            f"FIG sc4_exit = {sc4_exit(root)} | source: {CLAUDE_PATH}@{claude_blob} | command: "
            f"{SC4_COMMAND}"
        ),
        "",
        "No run is prepared or started in v6.1, and no run request is drafted.",
    ]
    return "\n".join(lines)


# --- section 3: Disclosures (W4, the re-pin, R51-04, D51-13, R49-03/06, OD51, R51-05) -------


def render_disclosures_section() -> str:
    w4 = OUTCOME_ROWS["W4"]
    lines = [
        DISCLOSURES_HEADING,
        "",
        (
            "Each disclosure below is an agent-recorded statement or a quote from its record. "
            "Nothing is assessed."
        ),
        "",
        (
            "The developer's own change to CLAUDE.md is in the working tree and is not "
            "committed. The matching re-pin in `tests/demo3_run_request_draft.py` is not "
            "committed either. No agent edits, stages, commits or reverts either file, and this "
            "packet quotes CLAUDE.md only as committed. The carried id of that change, quoted "
            "from its source:"
        ),
        "",
        *_quote_lines(quote_id("W4")),
        outcome_line(w4[1], w4[2]),
        "",
        (
            "The twelve further picks of R51-04, each quoted from the record where it was made. "
            "No item asks them singly. The question of the item with the title below names all "
            "twelve, so an answer to that question covers them:"
        ),
        "",
        *gate_derived_lines("TITLE", "G_P4445"),
        "",
        *_blocks(*dict.fromkeys(PICK_QUOTE_OF.values())),
        (
            "The scoping-group rows of `47-DEBT-DISPOSITION.md` that route ten of the twelve "
            "picks to this gate:"
        ),
        "",
        *_blocks(*B18_QUOTES),
        "D51-13, quoted from the phase context, and R51-04, quoted from the planning rulings:",
        "",
        *_blocks("DISC-D51-13", "DISC-R51-04"),
        (
            "The two rulings that admitted known failures at the Phase 49 gate, quoted from the "
            "Phase 49 verification report:"
        ),
        "",
        *_blocks("DISC-R49-03", "DISC-R49-06"),
        (
            "Many review dispositions of Phase 49 and of Phase 50 were made by the orchestrator "
            "under the standing unattended ruling, and were not put to the developer one at a "
            "time. The item sections quote the records that state them."
        ),
        "",
        (
            "The orchestrator decisions OD51-01 and OD51-02, quoted from the planning rulings. "
            "They are orchestrator decisions, not developer rulings:"
        ),
        "",
        *_blocks("DISC-OD51-01-02"),
        (
            "R51-05, quoted from the planning rulings, and the five exempt members as the gate "
            "module holds them:"
        ),
        "",
        *_blocks("DISC-R51-05", "DISC-EXEMPT-SWEEPS"),
        (
            "Three reference copies in the phase directory are research or planner probes: "
            + ", ".join(f"`{path}`" for path in PROBE_COPIES[:2])
            + f" and `{PROBE_COPIES[2]}`. No threat row with a `mitigate` disposition relies on "
            "the first."
        ),
    ]
    # CR51-I5 (R51-25): the EMS count's scope, disclosed.
    lines += ["", EMS_COUNT_DISCLOSURE]
    # CR51-W2 (R51-24, R51-38): the ruling claims no selection line binds, disclosed.
    lines += ["", RULING_CLAIM_DISCLOSURE]
    # 51-23 (R51-81, R51-83): the Phase 51 review ids that no fix closed, listed.
    lines += ["", *unfixed_review_lines()]
    return "\n".join(lines)


# --- section 4: Q11 (D51-12, specifics) -----------------------------------------------------


def render_q11_section() -> str:
    picks = [g.COVERS[item][0] for item in g.Q11_ITEMS]
    lines = [
        Q11_HEADING,
        "",
        "The delegation R44-95, quoted from the Phase 44 review rulings:",
        "",
        *_blocks("R44-95-DELEGATION"),
        "The lines stating how the orchestrator applied it, quoted from the same record:",
        "",
        *_blocks("R44-95-APPLIED"),
        (
            "Each of the eight picks below is an orchestrator pick under R44-95, not a developer "
            f"ruling: {', '.join(picks[:-1])} and {picks[-1]}."
        ),
        "",
        (
            "Each is asked singly, as its own question (D51-12), in the last two calls under "
            "Questions as they will be asked."
        ),
    ]
    return "\n".join(lines)


# --- section 5: Self-key fix and HTST-04, the freeze facts (D51-03, D51-04) -----------------

HTST_TICK_LABEL: Final[str] = "**HTST-04 tick commit:** "
REVIEW_ROUND_LABEL: Final[str] = "**Newest review round:** "
HTST_TICK_ADDED: Final[str] = "+- [x] **HTST-04**"
CRITICAL_ZERO_LINE: Final[str] = "  critical: 0"
_FULL_COMMIT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
_REVIEW_NAME_RE: Final[re.Pattern[str]] = re.compile(r"51-[A-Za-z0-9-]+\.md")
FREEZE_INTRO: Final[str] = (
    "Item SELFKEY quotes R50-27 with its outcome line. Two facts exist only once review closes, "
    "and each is read from its own ledger line: the commit that ticks HTST-04, and the newest "
    "review round."
)


def _disk_text(path: Path) -> str | None:
    """The working-tree text of `path`, or None when it is absent; a CR is refused."""
    if not path.exists():
        return None
    return _decoded(path.read_bytes())


def ledger_text(repository_root: Path = REPO_ROOT) -> str:
    text = _disk_text(repository_root / LEDGER_RELATIVE_PATH)
    if text is None:
        raise QuoteMarkerError(f"{LEDGER_RELATIVE_PATH} is absent")
    return text


def freeze_facts(text: str | None = None) -> tuple[list[str], list[str]]:
    """The values of the ledger lines starting with HTST_TICK_LABEL and REVIEW_ROUND_LABEL."""
    text = ledger_text() if text is None else text
    lines = text.split("\n")
    ticks = [line.removeprefix(HTST_TICK_LABEL) for line in lines
             if line.startswith(HTST_TICK_LABEL)]
    rounds = [line.removeprefix(REVIEW_ROUND_LABEL) for line in lines
              if line.startswith(REVIEW_ROUND_LABEL)]
    return ticks, rounds


def _frontmatter(text: str) -> list[str] | None:
    lines = text.split("\n")
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return None
    return lines[1:lines.index("---", 1)]


def freeze_fact_problems(
    text: str | None = None, *, repository_root: Path = REPO_ROOT
) -> list[str]:
    """[] with neither fact recorded, or with both recorded once and verified against git: the
    tick commit's REQUIREMENTS.md diff adds the HTST-04 tick, and the review file is committed at
    HEAD with exactly one `  critical: 0` line in its frontmatter. One without the other, a fact
    recorded twice, or a value of the wrong form is a problem."""
    root = repository_root
    ticks, rounds = freeze_facts(text)
    problems: list[str] = []
    for label, values in (("HTST-04 tick commit", ticks), ("newest review round", rounds)):
        if len(values) > 1:
            problems.append(f"freeze: the {label} is recorded {len(values)} times")
    if bool(ticks) != bool(rounds):
        problems.append("freeze: one freeze fact is recorded without the other")
    if problems or not ticks:
        return problems
    tick, review = ticks[0], rounds[0]
    if not _FULL_COMMIT_RE.fullmatch(tick):
        problems.append(f"freeze: the tick commit {tick!r} is not a full commit")
    else:
        code, out = packet46._run_git(
            str(root), "show", "--format=", tick, "--", REQUIREMENTS_RELATIVE_PATH
        )
        added = [line for line in out.decode("utf-8", "replace").split("\n")
                 if line.startswith(HTST_TICK_ADDED)]
        if code != 0 or len(added) != 1:
            problems.append(f"freeze: {tick} does not add the HTST-04 tick once")
    if not _REVIEW_NAME_RE.fullmatch(review):
        problems.append(f"freeze: the review round {review!r} is not a phase-dir file name")
        return problems
    data = g._committed_blob("HEAD", f"{g.PHASE_RELATIVE_DIR}/{review}")
    if data is None:
        problems.append(f"freeze: {review} is not committed at HEAD")
        return problems
    front = _frontmatter(data.decode("utf-8", "replace"))
    if front is None or front.count(CRITICAL_ZERO_LINE) != 1:
        problems.append(f"freeze: {review} has no single `{CRITICAL_ZERO_LINE.strip()}` line")
    # CR51-W4 (R51-24): once the loose checks hold, the strict facts: a review file that is
    # the newest round, no non-zero critical or blocker line, a reachable tick after it.
    if problems or not STRICT_FREEZE_ARMED:
        return problems
    return strict_freeze_problems(*_strict_freeze_inputs(tick, review, root))
    return problems


def render_freeze_section(
    text: str | None = None, *, repository_root: Path = REPO_ROOT
) -> str:
    """Pending until 51-08 records both facts; then two FIG lines, once they verify."""
    root = repository_root
    problems = freeze_fact_problems(text, repository_root=root)
    if problems:
        raise QuoteMarkerError("; ".join(problems))
    ticks, rounds = freeze_facts(text)
    lines = [FREEZE_HEADING, "", FREEZE_INTRO, ""]
    # CR51-W4 named target 2 (R51-24): the review-close condition the pending line dropped,
    # restored in words.
    lines += [FREEZE_CONDITION_LINE, ""] if FREEZE_CONDITION_ARMED else []
    if not ticks:
        return "\n".join([*lines, FREEZE_PENDING_LINE])
    tick, review = ticks[0], f"{g.PHASE_RELATIVE_DIR}/{rounds[0]}"
    blob = packet46.short(packet46.blob_id(blob_at(root, "HEAD", review)))
    lines += [
        (
            f"FIG htst_04_tick_commit = {tick} | source: {REQUIREMENTS_RELATIVE_PATH}@"
            f"{packet46.short(tick)} | command: git show --format= {packet46.short(tick)} -- "
            f"{REQUIREMENTS_RELATIVE_PATH}"
        ),
        (
            f"FIG newest_review_round_open_c = 0 | source: {review}@{blob} | command: git show "
            f"HEAD:{review}"
        ),
    ]
    return "\n".join(lines)


# --- sections 7 and 8: the suite and EMS sections, from the working-tree records ------------


def suite_inputs(repository_root: Path = REPO_ROOT) -> tuple[str | None, str | None, bytes]:
    """The measurement record, the mismatch record (None when absent) and the EMS record."""
    root = repository_root
    ems = root / g.EMS_RECORD_RELATIVE_PATH
    return (
        _disk_text(root / g.MEASURE_RELATIVE_PATH),
        _disk_text(root / g.MISMATCH_RELATIVE_PATH),
        ems.read_bytes() if ems.exists() else b"",
    )


# --- section 9: Questions as they will be asked (the seven ASK_CALLS) -----------------------

ASK_FIELD: Final[str] = "ASK"
QUESTIONS_INTRO: Final[tuple[str, ...]] = (
    (
        "The orchestrator asks the items through its own AskUserQuestion calls in the main "
        "session, in the seven calls below, in that order."
    ),
    (
        "Each entry below is derived by code from the gate module: the header, the question, "
        "and each offered label with its description, as the call will carry them."
    ),
    "Text typed under Other is recorded verbatim and never mapped onto an option.",
    "No option carries a preference.",
    "A ruling covers only the ids its question names.",
    "An item answered `Not ruling now` stays NOT YET RULED.",
    "The developer may decline to be asked.",
)


def ask_items(item: str) -> list[str]:
    """What the ASK block of `item` lists: its header, its question, then each offered label
    with its description, in order, read from the imported gate module."""
    return [
        f"header: {g.ITEM_HEADERS[item]}",
        f"question: {g.QUESTIONS[item]}",
        *(
            f"option: {label}{OUTCOME_SEPARATOR}{g.OPTION_DESCRIPTIONS[item][label]}"
            for label in g.OFFERED_OPTIONS[item]
        ),
    ]


def ask_derived_lines(item: str, *, repository_root: Path = REPO_ROOT) -> list[str]:
    data = blob_at(repository_root, "HEAD", GATE_RELATIVE_PATH)
    return packet46.derived_lines(
        gate_derived_id(ASK_FIELD, item), GATE_RELATIVE_PATH, packet46.blob_id(data), GATE_KIND,
        f"{ASK_FIELD}[{item}]", ask_items(item),
    )


def ask_derived_problems(
    name: str, block: packet46.Block, item: str, root: Path = REPO_ROOT
) -> list[str]:
    """The checks of derived_problems, for an ASK block: a gate item, the gate module's path, the
    id its locator gives, the blob at HEAD (cited, working and imported), and a non-empty body
    equal to ask_items(item)."""
    if item not in g.ITEM_IDS:
        return [f"{name}: {item} is not a gate item"]
    if block.path != GATE_RELATIVE_PATH:
        return [f"{name}: path {block.path} is not {GATE_RELATIVE_PATH}"]
    problems: list[str] = []
    if block.ident != gate_derived_id(ASK_FIELD, item):
        problems.append(f"{name}: the id is not {gate_derived_id(ASK_FIELD, item)}")
    head = blob_at(root, "HEAD", GATE_RELATIVE_PATH)
    if packet46.short(packet46.blob_id(head)) != block.commit:
        problems.append(f"{name}: {block.commit} is not the blob of {GATE_RELATIVE_PATH} at HEAD")
    if (root / GATE_RELATIVE_PATH).read_bytes() != head:
        problems.append(f"{name}: {GATE_RELATIVE_PATH} differs from HEAD")
    if Path(g.__file__).resolve() != (root / GATE_RELATIVE_PATH).resolve():
        problems.append(f"{name}: the imported gate module is not {GATE_RELATIVE_PATH}")
    body = packet46.unquote(block.lines)
    if body == "":
        problems.append(f"{name}: the derived body is empty")
    if body != "\n".join(ask_items(item)):
        problems.append(f"{name}: body differs from the gate module")
    return problems


def render_questions_section() -> str:
    lines = [QUESTIONS_HEADING, ""]
    for sentence in QUESTIONS_INTRO:
        lines += [sentence, ""]
    for number, call in enumerate(g.ASK_CALLS, 1):
        lines += [f"### Call {number}", ""]
        for item in call:
            lines += [*ask_derived_lines(item), ""]
    return "\n".join(lines).rstrip("\n")


# --- the packet ------------------------------------------------------------------------------


def render_packet(*, repository_root: Path = REPO_ROOT) -> str:
    """The whole packet, LF only, ending in one newline."""
    root = repository_root
    record_json, mismatch_text, ems_record = suite_inputs(root)
    state = suite_state(record_json, mismatch_text)
    sections = [
        f"{PACKET_TITLE}\n\n{PACKET_OPENING}",
        render_scope_section(root),
        render_disclosures_section(),
        render_q11_section(),
        render_freeze_section(repository_root=root),
        render_item_sections(),
        render_suite_section(state, record_json, mismatch_text),
        render_ems_section(state, ems_record),
        render_questions_section(),
    ]
    text = "\n\n".join(section.rstrip("\n") for section in sections) + "\n"
    if "\r" in text:
        raise QuoteMarkerError("the rendered packet holds a carriage return")
    return text


def write_packet(path: Path = PACKET_PATH) -> None:
    """Write the packet from the renderer: encode first, then a temp file, then replace."""
    data = render_packet().encode("utf-8")
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes(data)
    temporary.replace(path)


# ---------------------------------------------------------------------------------------------
# 51-14 Task 1 (CR51-W3, CR51-I4; R51-21 target 3, R51-24, R51-25): the packet rendered from
# inputs given to it, so that a test can render it from the blobs at HEAD alone and bind the
# committed packet to its committed inputs; and the two readers of F pinned to agree.
# render_packet and suite_inputs are not edited.
# ---------------------------------------------------------------------------------------------


def render_packet_from(
    *,
    ledger: str,
    record_json: str | None,
    mismatch_text: str | None,
    ems_record: bytes,
    repository_root: Path = REPO_ROOT,
) -> str:
    """The nine sections of render_packet, in its order, joined as it joins them, with the
    ledger and the suite and EMS records given instead of read from the working tree."""
    root = repository_root
    state = suite_state(record_json, mismatch_text)
    sections = [
        f"{PACKET_TITLE}\n\n{PACKET_OPENING}",
        render_scope_section(root),
        render_disclosures_section(),
        render_q11_section(),
        render_freeze_section(ledger, repository_root=root),
        render_item_sections(),
        render_suite_section(state, record_json, mismatch_text),
        render_ems_section(state, ems_record),
        render_questions_section(),
    ]
    text = "\n\n".join(section.rstrip("\n") for section in sections) + "\n"
    if "\r" in text:
        raise QuoteMarkerError("the rendered packet holds a carriage return")
    return text


def _head_text(path: str) -> str | None:
    data = g._committed_blob("HEAD", path)
    return None if data is None else _decoded(data)


def head_inputs(repository_root: Path = REPO_ROOT) -> dict[str, Any]:
    """The inputs of render_packet_from read from the blobs at HEAD only: the ledger (absent
    raises QuoteMarkerError), the measurement and mismatch records (None when absent) and the
    EMS record (b"" when absent)."""
    ledger = _head_text(LEDGER_RELATIVE_PATH)
    if ledger is None:
        raise QuoteMarkerError(f"{LEDGER_RELATIVE_PATH} is absent at HEAD")
    ems = g._committed_blob("HEAD", g.EMS_RECORD_RELATIVE_PATH)
    return {
        "ledger": ledger,
        "record_json": _head_text(g.MEASURE_RELATIVE_PATH),
        "mismatch_text": _head_text(g.MISMATCH_RELATIVE_PATH),
        "ems_record": b"" if ems is None else ems,
        "repository_root": repository_root,
    }


def disk_inputs(repository_root: Path = REPO_ROOT) -> dict[str, Any]:
    """The inputs of render_packet_from as render_packet reads them, from the working tree."""
    record_json, mismatch_text, ems_record = suite_inputs(repository_root)
    return {
        "ledger": ledger_text(repository_root),
        "record_json": record_json,
        "mismatch_text": mismatch_text,
        "ems_record": ems_record,
        "repository_root": repository_root,
    }


FREEZE_READERS_ARMED: bool = True


def freeze_reader_problems(measure: bytes | None) -> list[str]:
    """[] when no record is given or the rule is disarmed; otherwise one problem when the gate's
    reader of F (`runs[-1]`) and the packet's (the measured pass) name different run commits."""
    if measure is None or not FREEZE_READERS_ARMED:
        return []
    gate = g._run_commit_of(measure)
    try:
        packet: Any = _measured_run(json.loads(measure.decode("utf-8")))["run_commit"]
    except (SuiteStateError, ValueError, KeyError, IndexError, TypeError):
        packet = None
    if gate != packet:
        return [f"F readers disagree: {gate} != {packet}"]
    return []


# ---------------------------------------------------------------------------------------------
# 51-14 Task 2 (CR51-W4 with its named target 2, CR51-I5; R51-24, R51-25): the freeze facts made
# strict once the loose checks hold, due once F is read from the committed records, the
# review-close condition stated in words while Pending, and the EMS count's scope disclosed.
# ---------------------------------------------------------------------------------------------

STRICT_FREEZE_ARMED: bool = True
FREEZE_CONDITION_ARMED: bool = True
FREEZE_CONDITION_LINE: Final[str] = (
    "The two facts are recorded only once the newest review round reports no finding of the "
    "top severity (D51-03)."
)
EMS_COUNT_DISCLOSURE: Final[str] = (
    "The EMS records count every line that git status prints for the EMS tree, so modified, "
    "staged and untracked paths are counted together, not untracked paths alone."
)
_FRONT_SEVERITY_KEYS: Final[tuple[str, ...]] = ("critical", "blocker")


def _review_round(name: str, prefix: str) -> int | None:
    """`<prefix>-REVIEW.md` is round 1, `<prefix>-REVIEW-R<n>.md` round n, anything else None."""
    if name == f"{prefix}-REVIEW.md":
        return 1
    match = re.fullmatch(rf"{re.escape(prefix)}-REVIEW-R([0-9]+)\.md", name)
    return int(match.group(1)) if match else None


def _git_lines(root: Path, *args: str) -> list[str]:
    """The non-empty output lines of an uncached git call (HEAD moves, so it is never cached)."""
    code, out = packet46._run_git(str(root), *args)
    if code != 0:
        raise QuoteMarkerError(f"git {args[0]} exited {code}")
    return [line for line in out.decode("utf-8", "replace").split("\n") if line]


def _strict_freeze_inputs(
    tick: str, review: str, root: Path
) -> tuple[str, str, tuple[str, ...], tuple[str, ...], bool, str | None, tuple[str, ...]]:
    """The inputs of strict_freeze_problems, read from git: the review, the phase prefix, the
    base names committed in the phase directory at HEAD, the review's frontmatter lines at HEAD,
    whether the tick is reachable from HEAD, the oldest commit that added the review, and the
    tick's ancestry (`git rev-list <tick>`, the tick first; no merge-base, the guard denies it)."""
    directory = g.PHASE_RELATIVE_DIR
    prefix = directory.rsplit("/", 1)[-1].split("-", 1)[0]
    listed = _git_lines(root, "ls-tree", "--name-only", "HEAD", "--", f"{directory}/")
    names = tuple(line.rsplit("/", 1)[-1] for line in listed)
    data = g._committed_blob("HEAD", f"{directory}/{review}")
    front = None if data is None else _frontmatter(data.decode("utf-8", "replace"))
    reachable = tick in _git_lines(root, "rev-list", "HEAD")
    added = _git_lines(
        root, "log", "--diff-filter=A", "--format=%H", "HEAD", "--", f"{directory}/{review}"
    )
    ancestry = tuple(_git_lines(root, "rev-list", tick))
    return (review, prefix, names, tuple(front or ()), reachable, added[-1] if added else None,
            ancestry)


def strict_freeze_problems(
    review: str,
    prefix: str,
    committed_names: tuple[str, ...] | list[str],
    front_lines: tuple[str, ...] | list[str],
    tick_reachable: bool,
    added_in: str | None,
    tick_ancestry: tuple[str, ...] | list[str],
) -> list[str]:
    """Pure: the review is a `<prefix>-REVIEW(-R<n>)?.md` file and the highest round among the
    committed names; no frontmatter `critical:` or `blocker:` line has a value other than 0; the
    tick is reachable; and the commit that added the review is in the tick's ancestry and is not
    the tick (the first line of `git rev-list <tick>`). One problem per failed check."""
    problems: list[str] = []
    number = _review_round(review, prefix)
    if number is None:
        problems.append(f"freeze: {review} is not a {prefix}-REVIEW(-R<n>).md file")
    else:
        rounds = [_review_round(name, prefix) for name in committed_names]
        newest = max((found for found in rounds if found is not None), default=None)
        if number != newest:
            problems.append(f"freeze: {review} is not the newest review round committed")
    for line in front_lines:
        key, colon, value = line.strip().partition(":")
        if colon and key in _FRONT_SEVERITY_KEYS and value.strip() != "0":
            problems.append(f"freeze: {review} has the frontmatter line {line.strip()!r}")
    if not tick_reachable:
        problems.append("freeze: the tick commit is not reachable from HEAD")
    tick = tick_ancestry[0] if tick_ancestry else None
    if added_in is None:
        problems.append(f"freeze: no commit at HEAD adds {review}")
    elif added_in == tick:
        problems.append(f"freeze: the tick commit is the commit that added {review}")
    elif added_in not in tick_ancestry:
        problems.append(f"freeze: the tick commit does not follow the commit that added {review}")
    return problems


def freeze_due_problems(
    freeze: str | None, ticks: list[str], rounds: list[str]
) -> list[str]:
    """Pure: once F is read from the committed records, the ledger holds one tick and one round,
    so the packet cannot stay Pending at F or at the gate."""
    if freeze is not None and (len(ticks), len(rounds)) != (1, 1):
        return [(
            f"freeze: F {freeze} is read from the committed records, but the ledger holds "
            f"{len(ticks)} tick lines and {len(rounds)} round lines, not one each"
        )]
    return []


# ---------------------------------------------------------------------------------------------
# 51-15 Task 1 (CR51-W2 parts 1 and 2; R51-24): only the outcome forms the packet uses are
# blanked before the number and no-ruling sweeps, and each qualifier pins the one outcome word
# it allows. Nothing above this block is changed but the one line inserted in blank_pinned_forms.
# ---------------------------------------------------------------------------------------------

USED_FORMS_ARMED: bool = True
QUALIFIER_WORDS_ARMED: bool = True


@functools.cache
def used_form_lines() -> frozenset[str]:
    """The section headings and the outcome line of each ID_OUTCOMES row: the forms in use."""
    return frozenset(
        {SECTION_HEADING_PREFIX + item for item in g.ITEM_IDS}
        | {outcome_line(row[1], row[2]) for row in ID_OUTCOMES}
    )


def _qualifier_word(qualifier: str) -> str:
    if qualifier.startswith("fixed in "):
        return "fixed"
    if qualifier == ACCEPTED_BY_RULING:
        return "developer-accepted"
    return "recorded"


QUALIFIER_WORDS: Final[dict[str, str]] = {
    qualifier: _qualifier_word(qualifier) for qualifier in OUTCOME_QUALIFIERS
}


def qualifier_word_problems(rows: tuple[OutcomeRow, ...] | list[OutcomeRow]) -> list[str]:
    """[] when disarmed; otherwise one problem per row whose outcome word is not the one its
    qualifier allows, or whose qualifier has no entry in QUALIFIER_WORDS."""
    if not QUALIFIER_WORDS_ARMED:
        return []
    problems: list[str] = []
    for row in rows:
        ident, word, qualifier = row[0], row[1], row[2]
        if qualifier not in QUALIFIER_WORDS:
            problems.append(f"{ident}: the qualifier {qualifier!r} pins no outcome word")
        elif word != QUALIFIER_WORDS[qualifier]:
            problems.append(
                f"{ident}: {word} is not the word {qualifier!r} allows "
                f"({QUALIFIER_WORDS[qualifier]})"
            )
    return problems


# ---------------------------------------------------------------------------------------------
# 51-15 Task 2 (CR51-W2 part 3; R51-24, R51-38): the outcome rows whose ruling claim no quoted
# source binds to a selection line or to a named ruling block, pinned by id in ID_OUTCOMES order,
# and the sentence that discloses them in the Disclosures section.
# ---------------------------------------------------------------------------------------------

UNBOUND_RULING_CLAIMS: Final[tuple[str, ...]] = (
    "CR49-W1", "CR49-W2", "CR49-W3", "CR49-W4", "CR49-W5", "CR49-I1", "CR49-I2", "CR49-I3",
    "CR50-I1", "CR50-I2", "CR50-I3", "CR50-I4", "CR50-I5", "CR50R3-I1", "CR50R3-I2",
    "The 13 known failing ids are pre-existing and unchanged",
)
# CR51R2-W1 (R51-43): reworded to state what the tests check.
RULING_CLAIM_DISCLOSURE: Final[str] = (
    "Some outcome lines carry a ruling claim that their quoted source does not tie to a selection "
    "line or to a named ruling block. The packet tests pin each such id by name, check any row "
    "whose qualifier or outcome line reads as a ruling claim, and count a selection only where a "
    "quoted line opens with the selection mark."
)


# ---------------------------------------------------------------------------------------------
# 51-23 (R51-81, R51-82, R51-83): the Phase 51 review ids that no fix closed, listed at the end of
# the Disclosures section, each with its review file, the ruling that accepted or deferred it, and
# that ruling's kind, read from the ruling's lines as first committed. No gate item, COVERS,
# ITEM_IDS or skeleton rendering changes (R51-76, R51-81). Nothing above this block is changed
# but the two lines inserted in render_disclosures_section.
# ---------------------------------------------------------------------------------------------

RULINGS_EXECUTE_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/51-RULINGS-EXECUTE.md"
UNFIXED_HEADING: Final[str] = "### Unfixed Phase 51 review ids"
UNFIXED_INTRO: Final[tuple[str, ...]] = (
    (
        "Each Phase 51 review id that no fix closed is listed below with its review file, the "
        "ruling that accepted it or, for one id, deferred it, and the kind of that ruling. These "
        "ids are not gate items: R51-81 lists them here and in the ledger instead."
    ),
    (
        "The kind is read from the ruling's lines in `51-RULINGS-EXECUTE.md` as first committed: "
        "a ruling holding the developer's option line is a developer selection, and a ruling "
        "holding an agent-pick line is an agent pick."
    ),
)
DEVELOPER_SELECTION: Final[str] = "a developer selection"
AGENT_PICK: Final[str] = "an agent pick, not a developer selection"
ACCEPTED: Final[str] = "accepted"
DEFERRED_TO_51_08: Final[str] = "deferred to `51-08-PLAN.md`"
_PICK_MARK: Final[str] = "**Agent pick (not a developer selection)"
_HOLD_SELECTION: Final[str] = _OPTION_SELECTED + '"Hold for me'
_PICK_HEADING: Final[str] = "dispositions (agent pick under the unattended instruction)"

# ruling -> (start marker, through marker) in RULINGS_EXECUTE_PATH: the ruling's lines from its
# heading through the line that accepts or defers its ids.
UNFIXED_RULINGS: Final[dict[str, tuple[str, str]]] = {
    "R51-25": (
        '### R51-25, header "Info"',
        _OPTION_SELECTED + '"Fix I2-I6, I1 to 51-08 (Recommended)"',
    ),
    "R51-44": (
        '### R51-44, header "R2 info"',
        "CR51R2-I1, I2, I3 and I5 are accepted as recorded (R51-44).",
    ),
    "R51-60": (
        '### R51-60, header "R3 info"',
        "CR51R3-I1, I2 and I4 are accepted as recorded.",
    ),
    "R51-67": (
        f"## R51-67, code review round 4 {_PICK_HEADING}",
        "CR51R4-I1, I2, I4, I5 and I6 are accepted as recorded and carried to the 51-11 packet.",
    ),
    "R51-72": (
        f"## R51-72, code review round 5 {_PICK_HEADING}",
        "needs a developer ruling and is carried to the 51-11 packet. I4 and I5 are accepted",
    ),
    "R51-75": (
        f"## R51-75, code review round 6 {_PICK_HEADING}",
        "CR51R6-I1, I2 and I4 are accepted as recorded.",
    ),
    "R51-76": (
        '### R51-76, header "Pin check"',
        "- **What is accepted.** CR51R4-W1 is accepted as a known fail-closed limit",
    ),
    "R51-80": (
        "## R51-80, code review round 7 dispositions (developer ruling)",
        "- CR51R7-W1 and CR51R7-I1..I4 are accepted limits",
    ),
    "R51-82": (
        "## R51-82, CR51R5-I3 problem-text wording (developer ruling)",
        "**Disposition.** The two problem texts stay unchanged. CR51R5-I3 is an accepted id",
    ),
}
_R2: Final[str] = "CR51R2-I1, I2, I3 and I5 are accepted as recorded"
_R3: Final[str] = "CR51R3-I1, I2 and I4 are accepted as recorded"
_R4: Final[str] = "CR51R4-I1, I2, I4, I5 and I6 are accepted as recorded"
_R5: Final[str] = "I4 and I5 are accepted as recorded"
_R6: Final[str] = "CR51R6-I1, I2 and I4 are accepted as recorded"
_R7: Final[str] = "CR51R7-W1 and CR51R7-I1..I4 are accepted limits"
_R4_W1: Final[str] = "What is accepted.** CR51R4-W1 is accepted as a known"
# (id, review file, ruling, status, phrase): the phrase occurs once in the ruling's lines.
UnfixedRow = tuple[str, str, str, str, str]
UNFIXED_REVIEW_IDS: Final[tuple[UnfixedRow, ...]] = (
    ("CR51-I1", "51-REVIEW.md", "R51-25", DEFERRED_TO_51_08, "I1 stays with 51-08"),
    ("CR51R2-I1", "51-REVIEW-R2.md", "R51-44", ACCEPTED, _R2),
    ("CR51R2-I2", "51-REVIEW-R2.md", "R51-44", ACCEPTED, _R2),
    ("CR51R2-I3", "51-REVIEW-R2.md", "R51-44", ACCEPTED, _R2),
    ("CR51R2-I5", "51-REVIEW-R2.md", "R51-44", ACCEPTED, _R2),
    ("CR51R3-I1", "51-REVIEW-R3.md", "R51-60", ACCEPTED, _R3),
    ("CR51R3-I2", "51-REVIEW-R3.md", "R51-60", ACCEPTED, _R3),
    ("CR51R3-I4", "51-REVIEW-R3.md", "R51-60", ACCEPTED, _R3),
    ("CR51R4-W1", "51-REVIEW-R4.md", "R51-76", ACCEPTED, _R4_W1),
    ("CR51R4-I1", "51-REVIEW-R4.md", "R51-67", ACCEPTED, _R4),
    ("CR51R4-I2", "51-REVIEW-R4.md", "R51-67", ACCEPTED, _R4),
    ("CR51R4-I4", "51-REVIEW-R4.md", "R51-67", ACCEPTED, _R4),
    ("CR51R4-I5", "51-REVIEW-R4.md", "R51-67", ACCEPTED, _R4),
    ("CR51R4-I6", "51-REVIEW-R4.md", "R51-67", ACCEPTED, _R4),
    ("CR51R5-I1", "51-REVIEW-R5.md", "R51-72", ACCEPTED, "CR51R5-I1 is accepted as recorded"),
    ("CR51R5-I3", "51-REVIEW-R5.md", "R51-82", ACCEPTED, "CR51R5-I3 is an accepted id"),
    ("CR51R5-I4", "51-REVIEW-R5.md", "R51-72", ACCEPTED, _R5),
    ("CR51R5-I5", "51-REVIEW-R5.md", "R51-72", ACCEPTED, _R5),
    ("CR51R6-I1", "51-REVIEW-R6.md", "R51-75", ACCEPTED, _R6),
    ("CR51R6-I2", "51-REVIEW-R6.md", "R51-75", ACCEPTED, _R6),
    ("CR51R6-I4", "51-REVIEW-R6.md", "R51-75", ACCEPTED, _R6),
    ("CR51R7-W1", "51-REVIEW-R7.md", "R51-80", ACCEPTED, _R7),
    ("CR51R7-I1", "51-REVIEW-R7.md", "R51-80", ACCEPTED, _R7),
    ("CR51R7-I2", "51-REVIEW-R7.md", "R51-80", ACCEPTED, _R7),
    ("CR51R7-I3", "51-REVIEW-R7.md", "R51-80", ACCEPTED, _R7),
    ("CR51R7-I4", "51-REVIEW-R7.md", "R51-80", ACCEPTED, _R7),
)


def ruling_kind(text: str) -> str:
    """DEVELOPER_SELECTION when the ruling's lines hold a selection line that is not a `Hold for
    me` selection (the CR51R3-I3 class), AGENT_PICK when they hold an agent-pick line; a ruling
    holding neither, or both, raises QuoteMarkerError."""
    lines = text.split("\n")
    selected = any(
        line.startswith(_OPTION_SELECTED) and not line.startswith(_HOLD_SELECTION)
        for line in lines
    )
    picked = any(line.startswith(_PICK_MARK) for line in lines)
    if selected == picked:
        raise QuoteMarkerError(f"the ruling holds {'both kinds' if selected else 'no kind'}")
    return DEVELOPER_SELECTION if selected else AGENT_PICK


def unfixed_ruling_text(ruling: str) -> str:
    """The ruling's lines, sliced from RULINGS_EXECUTE_PATH at the oldest commit holding its start
    marker, through its end marker."""
    start, end = UNFIXED_RULINGS[ruling]
    commit = _first_commit_holding(RULINGS_EXECUTE_PATH, start)
    return slice_quote(_text_at(commit, RULINGS_EXECUTE_PATH), start, through(end))


def unfixed_row_problems(row: UnfixedRow) -> list[str]:
    """One problem per failed check: the review file holds the id's `### <id>: ` heading, the
    ruling is a known one whose lines hold the phrase exactly once, and the status is `accepted`
    exactly when the phrase says so."""
    ident, review, ruling, status, phrase = row
    problems: list[str] = []
    try:
        _first_commit_holding(f"{g.PHASE_RELATIVE_DIR}/{review}", f"### {ident}: ")
    except QuoteMarkerError:
        problems.append(f"{ident}: no `### {ident}: ` heading in {review}")
    if ruling not in UNFIXED_RULINGS:
        problems.append(f"{ident}: {ruling} is not a listed ruling")
    elif unfixed_ruling_text(ruling).count(phrase) != 1:
        problems.append(f"{ident}: {ruling} does not hold {phrase!r} once")
    if status not in (ACCEPTED, DEFERRED_TO_51_08):
        problems.append(f"{ident}: the status {status!r} is not a listed status")
    elif (status == ACCEPTED) != ("accepted" in phrase):
        problems.append(f"{ident}: the status {status!r} does not match {phrase!r}")
    return problems


def unfixed_review_lines() -> list[str]:
    """The subsection: its heading, its two sentences, and one row per unfixed id in
    UNFIXED_REVIEW_IDS order; any row problem raises QuoteMarkerError."""
    problems = [problem for row in UNFIXED_REVIEW_IDS for problem in unfixed_row_problems(row)]
    if problems:
        raise QuoteMarkerError("; ".join(problems))
    lines = [UNFIXED_HEADING, ""]
    for sentence in UNFIXED_INTRO:
        lines += [sentence, ""]
    for ident, review, ruling, status, _ in UNFIXED_REVIEW_IDS:
        kind = ruling_kind(unfixed_ruling_text(ruling))
        lines.append(f"- `{ident}` in `{review}`: {status} under {ruling}, {kind}.")
    return lines
