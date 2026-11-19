"""Phase 55 closing review packet machinery (55-04): the v6.1 packet primitives by import, the
Q11 figures computed from code, and the copy-adapted packet sweeps (KGATE-01, Q11, D55-06,
R55-06).

Not a test file. It holds no ruling and states or presumes no answer to any gate item. The packet
it checks is prepared by an agent and rules on nothing. The v6.1 packet primitives that read no
v6.1-bound global are used by import, never by copy (IMPORTED_PRIMITIVES, each the
v61_closing_packet or v6_closing_packet object itself); every name bound to a v6.1 path,
constant or table is copy-adapted here instead and listed in COPY_ADAPTED with its reason. No
v6.1 module is edited or monkeypatched at import.

Every figure sits in a FIG line in the v6.1 grammar naming its value, its source and the command
that reproduces it; a number outside a FIG line or a quote block is a problem. The seal finding
codes and the exit codes are FIG lines computed from the committed source (Q11), and a test
computes each value a second way, by import. Each sweep of `packet_problems` sits behind a module
flag named in SWEEP_FLAGS, so that a test can disarm it in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v62_closing_packet.py
"""

from __future__ import annotations

import ast
import datetime
import functools
import json
import re
import runpy
from pathlib import Path
from typing import Any, Final

import demo3_run_request_builder as builder
import v6_closing_packet as packet46
import v61_closing_packet as p61
import v62_closing_gate as g

REPO_ROOT: Final[Path] = g.REPO_ROOT
PACKET_RELATIVE_PATH: Final[str] = g.PACKET_RELATIVE_PATH
PACKET_PATH: Final[Path] = g.PHASE_DIR / g.PACKET_NAME
PACKET_OPENING: Final[str] = (
    "Prepared by an agent. It rules on nothing. Every figure in it names the command that "
    "reproduces it, and every carried item is quoted from its source with its recorded outcome."
)

# ---------------------------------------------------------------------------------------------
# The v6.1 packet primitives, by import (KGATE-01, research Pattern 1). Each name below is the
# v61_closing_packet or v6_closing_packet object itself;
# test_the_packet_primitives_are_imported_not_copied asserts the identity.
# ---------------------------------------------------------------------------------------------

FIG_PREFIX: Final[str] = p61.FIG_PREFIX
FIG_LINE_RE: Final[re.Pattern[str]] = p61.FIG_LINE_RE
FIG_SEGMENT_KEYS: Final[tuple[str, ...]] = p61.FIG_SEGMENT_KEYS
Fig = p61.Fig
fig_lines = p61.fig_lines
fig_problems = p61.fig_problems
preference_problems = p61.preference_problems
conclusion_problems = p61.conclusion_problems
authorizing_problems = p61.authorizing_problems
bare_word_problems = p61.bare_word_problems
whole_file_quote = p61.whole_file_quote
blob_quote_lines = p61.blob_quote_lines
quote_block = p61.quote_block
SuiteStateError = p61.SuiteStateError
suite_state = p61.suite_state
ems_section_state = p61.ems_section_state
ems_check = p61.ems_check
# Reads the v6.1 gate's OPENING_COMMIT (1e84ed5e89), which is also the v6.2 SC5 base.
opening_claude_text = p61.opening_claude_text
_section_problems = p61._section_problems

slice_quote = packet46.slice_quote
find_quote_blocks = packet46.find_quote_blocks
scannable_text = packet46.scannable_text
assessment_problems = packet46.assessment_problems
unmeasured_number_problems = packet46.unmeasured_number_problems
blob_at = packet46.blob_at
earliest_commit_holding = packet46.earliest_commit_holding
short = packet46.short
blob_id = packet46.blob_id
packet_section = packet46.packet_section
QuoteMarkerError = packet46.QuoteMarkerError
References = packet46.References

IMPORTED_PRIMITIVES: Final[tuple[str, ...]] = (
    "FIG_PREFIX",
    "FIG_LINE_RE",
    "FIG_SEGMENT_KEYS",
    "Fig",
    "fig_lines",
    "fig_problems",
    "preference_problems",
    "conclusion_problems",
    "authorizing_problems",
    "bare_word_problems",
    "whole_file_quote",
    "blob_quote_lines",
    "quote_block",
    "SuiteStateError",
    "suite_state",
    "ems_section_state",
    "ems_check",
    "opening_claude_text",
    "_section_problems",
    "slice_quote",
    "find_quote_blocks",
    "scannable_text",
    "assessment_problems",
    "unmeasured_number_problems",
    "blob_at",
    "earliest_commit_holding",
    "short",
    "blob_id",
    "packet_section",
    "QuoteMarkerError",
    "References",
)

# name -> why it is copy-adapted rather than imported (research Pattern 1, the bind probe).
COPY_ADAPTED: Final[dict[str, str]] = {
    "number_problems": "calls blank_pinned_forms, which v6.1 binds to its own pinned forms",
    "no_ruling_problems": "calls blank_pinned_forms, which v6.1 binds to its own pinned forms",
    "pinned_form_lines": "v6.1 reads its gate's ITEM_IDS and its own outcome qualifiers",
    "blank_pinned_forms": "v6.1 reads its own pinned forms, used forms and packet lines",
    "packet_problems": "v6.1 reads its own module flags, quote tables and item outcome tables",
    "references": "the v6.0 default reads the Phase 46 K; this reads HEAD",
    "measure_command": "adds --expected v62 and writes the Phase 55 record path",
    "_measured_run": "phase 55, and the known set is the nine ids of V62_EXPECTED_FAILED_IDS",
    "_measured_figs": "cites the Phase 55 measurement record path",
    "render_suite_section": "the Phase 55 statements, items and mismatch record path",
    "suite_figure_problems": "renders through this module's render_suite_section",
    "_ems_figs": "Phase 55 paths and command; requires only Record 1 taken (D55-06)",
    "render_ems_section": "the Phase 55 statements, check path and command",
    "ems_figure_problems": "renders through this module's render_ems_section",
}

# ---------------------------------------------------------------------------------------------
# The figures from code (Q11, ROADMAP SC2): the seal finding codes and the exit codes, read by
# AST from the committed blobs. The test computes each value a second way, by import.
# ---------------------------------------------------------------------------------------------

TERMINAL_RELATIVE_PATH: Final[str] = "src/hayes_verify/run_service_terminal.py"
ENTRY_RELATIVE_PATH: Final[str] = "src/hayes_verify/run_service_entry.py"
SEAL_TUPLE_NAME: Final[str] = "SEAL_FINDING_CODES"
SEAL_MEMBER: Final[str] = "TERMINAL_PACKAGE_CONTENT_MISMATCH"
EXIT_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^(EXIT_[A-Z_]+): Final\[int\] = [0-9]+$")
_PYTHON_C: Final[str] = './.venv/Scripts/python.exe -c "'
SEAL_COUNT_COMMAND: Final[str] = (
    _PYTHON_C + "import hayes_verify.run_service_terminal as t; print(len(t.SEAL_FINDING_CODES))"
    '"'
)
SEAL_MEMBER_COMMAND: Final[str] = (
    _PYTHON_C + "import hayes_verify.run_service_terminal as t; "
    "print('TERMINAL_PACKAGE_CONTENT_MISMATCH' in t.SEAL_FINDING_CODES)"
    '"'
)
EXIT_CODES_COMMAND: Final[str] = (
    _PYTHON_C + "import hayes_verify.run_service_entry as e; "
    "print(','.join(str(v) for v in sorted(getattr(e, n) for n in dir(e) "
    "if n.startswith('EXIT_'))))"
    '"'
)
EXIT_COUNT_COMMAND: Final[str] = (
    _PYTHON_C + "import hayes_verify.run_service_entry as e; "
    "print(len([n for n in dir(e) if n.startswith('EXIT_')]))"
    '"'
)
CODE_FIGURE_NAMES: Final[tuple[str, ...]] = (
    "seal_finding_code_count",
    "seal_has_terminal_package_content_mismatch",
    "exit_codes",
    "exit_code_count",
)
CODE_FIGURES_ARMED: bool = True


class CodeFigureError(ValueError):
    """A committed source the code figures cannot be read from."""


def _is_final(annotation: ast.expr, kind: str) -> bool:
    return ast.unparse(annotation) == f"Final[{kind}]"


def _final_strings(tree: ast.Module) -> dict[str, str]:
    """Every module-level `<NAME>: Final[str] = "<value>"` of `tree`."""
    found: dict[str, str] = {}
    for node in tree.body:
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and _is_final(node.annotation, "str")
            and isinstance(node.value, ast.Constant)
            and type(node.value.value) is str
        ):
            found[node.target.id] = node.value.value
    return found


def seal_finding_codes(source: str) -> tuple[str, ...]:
    """The resolved string values of the SEAL_FINDING_CODES tuple of `source` (INFO-1): each
    element is an `ast.Name`, resolved to the module-level Final[str] constant it names. An
    element that is not a name, or a name with no such constant, raises."""
    tree = ast.parse(source)
    constants = _final_strings(tree)
    nodes = [
        node
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == SEAL_TUPLE_NAME
    ]
    if len(nodes) != 1 or not isinstance(nodes[0].value, ast.Tuple):
        raise CodeFigureError(f"{SEAL_TUPLE_NAME} is not one module-level tuple assignment")
    values: list[str] = []
    for element in nodes[0].value.elts:
        if not isinstance(element, ast.Name) or element.id not in constants:
            raise CodeFigureError(f"unresolved {SEAL_TUPLE_NAME} element: {ast.unparse(element)}")
        values.append(constants[element.id])
    return tuple(values)


def exit_codes(source: str) -> dict[str, int]:
    """Each exit name of `source` (a line matching EXIT_LINE_RE) and its integer value, read from
    the module-level Final[int] assignment of that name."""
    names = [match.group(1) for match in map(EXIT_LINE_RE.match, source.split("\n")) if match]
    if len(names) != len(set(names)):
        raise CodeFigureError("an exit name is assigned on more than one line")
    values: dict[str, int] = {}
    for node in ast.parse(source).body:
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id in names
            and _is_final(node.annotation, "int")
            and isinstance(node.value, ast.Constant)
            and type(node.value.value) is int
        ):
            values[node.target.id] = node.value.value
    if sorted(values) != sorted(names):
        raise CodeFigureError("an exit line is not a module-level Final[int] assignment")
    return values


def _source(path: str, data: bytes) -> str:
    return f"{path}@{short(blob_id(data))}"


def code_figure_lines(commit: str = "HEAD") -> list[str]:
    """The four Q11 FIG lines, computed by AST from the blobs of `commit`."""
    terminal = blob_at(REPO_ROOT, commit, TERMINAL_RELATIVE_PATH)
    entry = blob_at(REPO_ROOT, commit, ENTRY_RELATIVE_PATH)
    seals = seal_finding_codes(terminal.decode("utf-8"))
    exits = sorted(exit_codes(entry.decode("utf-8")).values())
    seal_source = _source(TERMINAL_RELATIVE_PATH, terminal)
    exit_source = _source(ENTRY_RELATIVE_PATH, entry)
    rows = (
        (CODE_FIGURE_NAMES[0], str(len(seals)), seal_source, SEAL_COUNT_COMMAND),
        (CODE_FIGURE_NAMES[1], str(SEAL_MEMBER in seals), seal_source, SEAL_MEMBER_COMMAND),
        (CODE_FIGURE_NAMES[2], ",".join(map(str, exits)), exit_source, EXIT_CODES_COMMAND),
        (CODE_FIGURE_NAMES[3], str(len(exits)), exit_source, EXIT_COUNT_COMMAND),
    )
    return [
        f"FIG {name} = {value} | source: {source} | command: {command}"
        for name, value, source, command in rows
    ]


def code_figure_problems(packet_text: str, commit: str = "HEAD") -> list[str]:
    """[] when the packet holds each of the four code figure lines exactly once, exactly as
    `code_figure_lines(commit)` renders it and with no other line for that name; otherwise one
    problem per missing or differing figure."""
    if not CODE_FIGURES_ARMED:
        return []
    lines = packet_text.split("\n")
    problems: list[str] = []
    for name, expected in zip(CODE_FIGURE_NAMES, code_figure_lines(commit)):
        held = [line for line in lines if line.startswith(f"{FIG_PREFIX}{name} = ")]
        if held != [expected]:
            problems.append(
                f"code figure {name}: the packet holds {len(held)} line(s) for it, not exactly "
                f"the line computed from {commit}"
            )
    return problems


# ---------------------------------------------------------------------------------------------
# Pinned forms: lines a ruling or the gate pins verbatim, blanked before the number and
# no-ruling sweeps, as a well-formed FIG line is blanked before the number sweep. Plan 55-05
# extends the set with the packet's outcome lines.
# ---------------------------------------------------------------------------------------------

SECTION_HEADING_PREFIX: Final[str] = "## Section "
PINNED_FORMS_ARMED: bool = True


@functools.cache
def pinned_form_lines() -> frozenset[str]:
    """Each item's section heading, question text, Covers line and options line, as the v6.2
    gate pins them."""
    forms: set[str] = set()
    for item in g.ITEM_IDS:
        forms.add(SECTION_HEADING_PREFIX + item)
        forms.add(g.QUESTIONS[item])
        forms.add(g.covers_line(item))
        forms.add(g._expected_options_line(item))
    return frozenset(forms)


def blank_pinned_forms(text: str) -> str:
    """`text` with each pinned-form line made empty, line numbers kept."""
    if not PINNED_FORMS_ARMED:
        return text
    forms = pinned_form_lines() | SECTION_PINNED_LINES  # 55-04 Task 2: the section statements
    return "\n".join("" if line in forms else line for line in text.split("\n"))


def references(repository_root: Path = REPO_ROOT) -> packet46.References:
    """What a code span may name, at HEAD. The v6.0 default reads the Phase 46 K, so the number
    sweep is always given these explicitly."""
    root = repository_root
    return packet46._references_at(root, packet46.head_commit(root))


def number_problems(text: str, known: packet46.References) -> list[str]:
    """The v6.0 number sweep over the agent-prepared text, every well-formed FIG line and every
    pinned-form line blanked first; line numbers are kept."""
    lines = [
        "" if FIG_LINE_RE.match(line) else line for line in scannable_text(text).split("\n")
    ]
    return unmeasured_number_problems(blank_pinned_forms("\n".join(lines)), known)


def no_ruling_problems(scannable: str, claude_text: str) -> list[str]:
    """The v4.1 approval words, a claim that the developer ruled, and an option marked
    `(Recommended)`, over the text with its pinned-form lines blanked."""
    scannable = blank_pinned_forms(scannable)
    problems = list(builder.approval_text_problems(scannable, claude_text))
    problems.extend(
        f"ruling claim: {m.group(0)}" for m in packet46.RULING_CLAIM_RE.finditer(scannable)
    )
    if packet46.RECOMMENDED_MARK in scannable:
        problems.append(f"option marked {packet46.RECOMMENDED_MARK}")
    return problems


# ---------------------------------------------------------------------------------------------
# The packet sweeps: the nine of v6.1 and the code-figure sweep, each behind its own flag.
# ---------------------------------------------------------------------------------------------

# quote id -> (path, start marker, end marker or None); plan 55-05 fills it.
QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {}
MISMATCH_QUOTE_ID: Final[str] = "SUITE-MISMATCH"
RUN_QUOTE_ID: Final[str] = "RUN-RECORD"
# Whole-file quotes of records committed with the packet, cited by blob id. quote id -> path.
BLOB_QUOTES: Final[dict[str, str]] = {
    MISMATCH_QUOTE_ID: g.MISMATCH_RELATIVE_PATH,
    RUN_QUOTE_ID: g.RUN_RECORD_RELATIVE_PATH,
}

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
    "CODE_FIGURES_ARMED",
)


def packet_problems(
    text: str,
    *,
    repository_root: Path = REPO_ROOT,
    quotes: dict[str, tuple[str, str, str | None]] | None = None,
    known: packet46.References | None = None,
    claude_text: str | None = None,
    commit: str = "HEAD",
) -> list[str]:
    """Every problem of every armed sweep, each prefixed with its sweep's name. The wording
    sweeps read `scannable_text(text)`, so quote and derived block bodies are excluded. The
    blocks sweep runs the v6.1 block checker over this module's quote tables."""
    root = repository_root
    scannable = scannable_text(text)
    problems: list[str] = []

    def add(name: str, found: list[str]) -> None:
        problems.extend(f"{name}: {problem}" for problem in found)

    if FIG_ARMED:
        add("fig", fig_problems(scannable))
    if BLOCKS_ARMED:
        table = QUOTES if quotes is None else quotes
        add(
            "blocks",
            p61.block_problems(text, repository_root=root, quotes=table, blob_quotes=BLOB_QUOTES),
        )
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
    if CODE_FIGURES_ARMED:
        add("code", code_figure_problems(text, commit))
    return problems


# ---------------------------------------------------------------------------------------------
# 55-04 Task 2: the suite, EMS and run-condition sections, keyed on the suite state the committed
# records give (PENDING, MEASURED, MISMATCH), so that committing EMS Record 1 (F) or Record 2
# (E2) moves nothing the packet renders until a suite record commits (R55-06, D55-04, D55-06).
# Every input is a committed text (None when absent); nothing here reads the working tree.
# ---------------------------------------------------------------------------------------------

SUITE_HEADING: Final[str] = "## Governed suite at F"
EMS_HEADING: Final[str] = "## EMS records before and after the suite"
RUN_HEADING: Final[str] = "## Run conditions at F"
SUITE_PHASE: Final[str] = "55"
PENDING_LINE: Final[str] = (
    "Not yet measured: the governed six-shard suite is measured at F after this packet is "
    "frozen (R55-06)."
)
MEASURED_INTRO: Final[str] = (
    "Measured at F. Each figure below is read from the committed measurement record, and each "
    "names the command that wrote that record."
)
CEILING_STATEMENT: Final[str] = (
    "Each shard's seconds is carried exactly as measured. A shard at or over the ceiling is put "
    "to the developer as item RUN_CEILING; nothing is adjusted (R55-03)."
)
MISMATCH_STATEMENT: Final[str] = (
    "The failed-id set differs from the nine ids of KXF-01. It is reported as measured and put "
    "to the developer as item RUN_FAILED; nothing is re-run to match (D55-03, R55-03). The "
    "mismatch record is quoted whole below."
)
MEASURE_TOOL: Final[str] = p61.MEASURE_TOOL
EXPECTED_FLAG: Final[str] = "--expected v62"
SHARD_TOOLS_PATH: Final[Path] = REPO_ROOT / "scripts" / "suite_shard_tools.py"
SUITE_FIGURES_ARMED: bool = True


@functools.cache
def v62_expected_failed_ids() -> tuple[str, ...]:
    """V62_EXPECTED_FAILED_IDS of scripts/suite_shard_tools.py, sorted, read by running the
    script's module body with runpy (anchored on REPO_ROOT, INFO-6; nothing imports it)."""
    namespace = runpy.run_path(str(SHARD_TOOLS_PATH))
    return tuple(sorted(namespace["V62_EXPECTED_FAILED_IDS"]))


def measure_command(record: dict[str, Any], run: dict[str, Any]) -> str:
    """The measure-record command that wrote `record` (55-RESEARCH governed run, step 6), from
    the record's own fields; `$SP` is the scratch directory and the pass directory is under it.
    It names `--expected v62` and never `--write-manifest` (D55-02, R55-03).

    Copy-adapted from v61_closing_packet.measure_command, which omits --expected v62."""
    number = run["pass"]
    order = list(run["run_order"])
    directory = f"$SP/pass-{number}"
    return " ".join(
        [
            MEASURE_TOOL,
            EXPECTED_FLAG,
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
    """Copy-adapted from v61_closing_packet._measured_run: phase 55, and the record's known set
    must be the nine ids of V62_EXPECTED_FAILED_IDS."""
    if record.get("phase") != SUITE_PHASE:
        raise SuiteStateError(f"the measurement record's phase is not {SUITE_PHASE}")
    if record.get("known_failed_ids") != list(v62_expected_failed_ids()):
        raise SuiteStateError("the measurement record's known set is not V62_EXPECTED_FAILED_IDS")
    runs = [run for run in record["runs"] if run["pass"] == record["measured_pass"]]
    if len(runs) != 1:
        raise SuiteStateError("the measured pass is not exactly one run of the record")
    run = runs[0]
    ceiling = record["ceiling_seconds"]
    over = [shard["name"] for shard in run["shards"] if shard["seconds"] >= ceiling]
    if over != run["shards_at_or_over_ceiling"]:
        raise SuiteStateError("the record's ceiling list is not its shards at or over the ceiling")
    return run


def _fig(name: str, value: object, source: str, command: str) -> str:
    return f"FIG {name} = {p61._token(value)} | source: {source} | command: {command}"


def _measured_figs(record_json: str) -> list[str]:
    """Copy-adapted from v61_closing_packet._measured_figs: the Phase 55 record path and this
    module's measure_command and _measured_run."""
    try:
        record = json.loads(record_json)
        run = _measured_run(record)
        command = measure_command(record, run)
        source = p61._fig_source(g.MEASURE_RELATIVE_PATH, record_json.encode("utf-8"))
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
        figs = [_fig(name, value, source, command) for name, value in rows]
    except SuiteStateError:
        raise
    except (KeyError, TypeError, AttributeError, ValueError) as error:
        raise SuiteStateError(f"the measurement record is malformed: {error!r}") from error
    return figs


def render_suite_section(
    state: str, record_json: str | None, mismatch_text: str | None
) -> str:
    """The packet's suite section for `state`, without a trailing newline.

    Copy-adapted from v61_closing_packet.render_suite_section: the Phase 55 statements."""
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
        lines = [
            MISMATCH_STATEMENT, "", *blob_quote_lines(MISMATCH_QUOTE_ID, g.MISMATCH_RELATIVE_PATH,
                                                      data)
        ]
    else:
        raise SuiteStateError(f"no suite state {state!r}")
    return "\n".join([SUITE_HEADING, "", *lines])


def suite_figure_problems(
    packet_text: str, record_json: str | None, mismatch_text: str | None
) -> list[str]:
    """Pure: the packet's suite section must equal `render_suite_section` for the state the
    committed records give. Copy-adapted to render through this module."""
    if not SUITE_FIGURES_ARMED:
        return []
    try:
        expected = render_suite_section(
            suite_state(record_json, mismatch_text), record_json, mismatch_text
        )
    except (SuiteStateError, QuoteMarkerError) as error:
        return [f"{SUITE_HEADING}: {error}"]
    return _section_problems(packet_text, SUITE_HEADING, expected)


# The EMS section: the committed 51 check (loaded by the imported `ems_check`) over the committed
# 55 record; the figures name the 55 wrapper, which applies that check to that record.
EMS_PENDING_LINE: Final[str] = (
    "Not yet compared: the two EMS records are compared once the governed suite is measured "
    "(D55-06)."
)
EMS_INTRO: Final[str] = (
    "Computed by the committed EMS check over the committed record file; each figure names "
    "that check."
)
EMS_DIFFER_STATEMENT: Final[str] = (
    "The two records differ; this packet discloses it, and item EMS55 puts it to the developer "
    "(D55-06)."
)
EMS_CHECK_RELATIVE_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/55-EMS-CHECK.py.txt"
EMS_CHECK_PATH: Final[Path] = g.PHASE_DIR / "55-EMS-CHECK.py.txt"
EMS_COMMAND: Final[str] = f"./.venv/Scripts/python.exe {EMS_CHECK_RELATIVE_PATH}"
# Record 2 may be declined (plan 55-08), so only Record 1 is required once the suite is measured.
EMS_REQUIRED: Final[frozenset[int]] = frozenset({1})
_TAKEN: Final[str] = "TAKEN"


def _ems_figs(ems_record: bytes) -> list[str]:
    """The record-state figures first, then the verdict and one figure per difference only when
    both records are TAKEN. Copy-adapted from v61_closing_packet._ems_figs, which requires both
    records and cites the Phase 51 paths."""
    report, problems = ems_check().check(ems_record, EMS_REQUIRED)
    if problems:
        raise SuiteStateError(f"the EMS record check reports {problems}")
    source = p61._fig_source(g.EMS_RECORD_RELATIVE_PATH, ems_record)
    states = []
    for number, line in zip((1, 2), report[:2]):
        prefix = f"RECORD {number} "
        if not line.startswith(prefix):
            raise SuiteStateError(f"an EMS check line is not record {number}'s state: {line!r}")
        states.append(line.removeprefix(prefix))
    rows = [(f"ems_record_{n}_state", state.replace(" ", "_")) for n, state in zip((1, 2), states)]
    both = states == [_TAKEN, _TAKEN]
    if both:
        verdict = report[2]
        rows.append(("ems_verdict", verdict.replace(" ", "_")))
        for line in report[3:]:
            _, field, one, arrow, two = line.split(" ")
            if arrow != "->":
                raise SuiteStateError(f"an EMS check line is not one difference: {line!r}")
            rows.append((f"ems_differs_{field.lower()}", f"{one}->{two}"))
    elif len(report) != 2:
        raise SuiteStateError(f"the EMS check compared records not both taken: {report!r}")
    figs = [_fig(name, value, source, EMS_COMMAND) for name, value in rows]
    differ = both and report[2] == "RECORDS DIFFER"
    return figs + (["", EMS_DIFFER_STATEMENT] if differ else [])


def render_ems_section(state: str, ems_record: bytes) -> str:
    """The packet's EMS section, keyed on the suite state alone: PENDING renders the same line
    whatever the EMS record holds, so that committing EMS Record 1 (F) moves nothing.
    Copy-adapted from v61_closing_packet.render_ems_section: the Phase 55 texts."""
    if ems_section_state(state) == "PENDING":
        lines = [EMS_PENDING_LINE]
    else:
        lines = [EMS_INTRO, "", *_ems_figs(ems_record)]
    return "\n".join([EMS_HEADING, "", *lines])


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
# The run conditions at F (D55-04): the keep-awake helper and the Kernel-Power 506/507 reads per
# shard, from the run record the orchestrator writes in plan 55-08. `run_record_problems` is the
# record's grammar; it is pure.
# ---------------------------------------------------------------------------------------------

RUN_PENDING_LINE: Final[str] = (
    "Not yet recorded: the keep-awake helper and the Kernel-Power 506/507 reads are recorded "
    "with the suite (D55-04)."
)
RUN_INTRO: Final[str] = (
    "Read from the committed run record; each figure names the command that prints it, and the "
    "record is quoted whole below."
)
RUN_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe -c \"import sys; sys.path.insert(0, 'tests'); "
    'import v62_closing_packet as p; p.print_run_figures()"'
)
RUN_TITLE: Final[str] = "# Phase 55 -- Governed run conditions (D55-04)"
RUN_COMMIT_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Run commit F:\*\* [0-9a-f]{40}$")
KEEP_AWAKE_HEADING: Final[str] = "## Keep-awake helper"
SHARD_NAMES: Final[tuple[str, ...]] = tuple(f"shard-{n}" for n in range(1, 7))
RUN_HEADINGS: Final[tuple[str, ...]] = (
    KEEP_AWAKE_HEADING, *(f"## {name}" for name in SHARD_NAMES)
)
COMMAND_PREFIX: Final[str] = "Command: "
_ISO: Final[str] = (
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
    r"(?:\.[0-9]+)?(?:Z|[+-][0-9]{2}:[0-9]{2})?"
)
STOPPED_RE: Final[re.Pattern[str]] = re.compile(rf"^Stopped: ({_ISO})$")
PID_RE: Final[re.Pattern[str]] = re.compile(r"\bPID [0-9]+\b")
STARTED_RE: Final[re.Pattern[str]] = re.compile(rf"^- Started: ({_ISO})$")
ENDED_RE: Final[re.Pattern[str]] = re.compile(rf"^- Ended: ({_ISO})$")
SUMMARY_RE: Final[re.Pattern[str]] = re.compile(r"^- Summary line: `([^`]+)`$")
EVENTS_BULLET_RE: Final[re.Pattern[str]] = re.compile(
    r"^- Kernel-Power 506/507 events: ([0-9]+)$"
)
EVENTS_RE: Final[re.Pattern[str]] = re.compile(r"^EVENTS ([0-9]+)$")
EVENT_RE: Final[re.Pattern[str]] = re.compile(rf"^EVENT (?:506|507) ({_ISO})$")


def _is_iso(value: str) -> bool:
    try:
        datetime.datetime.fromisoformat(value)
    except ValueError:
        return False
    return True


def _run_sections(lines: list[str]) -> tuple[list[str], list[str], dict[str, list[str]]]:
    """The preamble, the `## ` headings in order, and each heading's lines (first occurrence)."""
    preamble: list[str] = []
    headings: list[str] = []
    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in lines:
        if line.startswith("## "):
            headings.append(line)
            current = sections.setdefault(line, []) if line not in headings[:-1] else []
        elif current is None:
            preamble.append(line)
        else:
            current.append(line)
    return preamble, headings, sections


def _fenced(lines: list[str]) -> tuple[list[list[str]], bool]:
    """The fenced blocks of `lines`, and whether every fence is closed."""
    blocks: list[list[str]] = []
    inside: list[str] | None = None
    for line in lines:
        if line.startswith("```"):
            if inside is None:
                inside = []
            else:
                blocks.append(inside)
                inside = None
        elif inside is not None:
            inside.append(line)
    return blocks, inside is None


def _one(lines: list[str], pattern: re.Pattern[str]) -> re.Match[str] | None:
    found = [match for match in map(pattern.match, lines) if match]
    return found[0] if len(found) == 1 else None


def _command_and_block(name: str, lines: list[str]) -> tuple[list[str], list[str] | None]:
    problems: list[str] = []
    commands = [line for line in lines if line.startswith(COMMAND_PREFIX)]
    if len(commands) != 1 or not commands[0].removeprefix(COMMAND_PREFIX).strip():
        problems.append(f"{name}: {len(commands)} Command: line(s), not one with a command")
    blocks, closed = _fenced(lines)
    if not closed or len(blocks) != 1:
        problems.append(f"{name}: {len(blocks)} closed fenced block(s), not one")
        return problems, None
    return problems, blocks[0]


def _keep_awake_problems(lines: list[str]) -> list[str]:
    name = KEEP_AWAKE_HEADING.removeprefix("## ")
    problems, block = _command_and_block(name, lines)
    if block is not None and not any(PID_RE.search(line) for line in block):
        problems.append(f"{name}: the fenced block holds no PID line")
    stopped = _one(lines, STOPPED_RE)
    if stopped is None or not _is_iso(stopped.group(1)):
        problems.append(f"{name}: not one Stopped: line with an ISO time")
    return problems


def _shard_problems(name: str, lines: list[str]) -> tuple[list[str], int | None]:
    problems: list[str] = []
    for label, pattern in (("Started", STARTED_RE), ("Ended", ENDED_RE)):
        match = _one(lines, pattern)
        if match is None or not _is_iso(match.group(1)):
            problems.append(f"{name}: not one - {label}: line with an ISO time")
    if _one(lines, SUMMARY_RE) is None:
        problems.append(f"{name}: not one - Summary line: line")
    bullet = _one(lines, EVENTS_BULLET_RE)
    if bullet is None:
        problems.append(f"{name}: not one - Kernel-Power 506/507 events: line")
    found, block = _command_and_block(name, lines)
    problems.extend(found)
    if block is None:
        return problems, None
    head = EVENTS_RE.match(block[0]) if block else None
    if head is None:
        problems.append(f"{name}: the fenced block does not start with an EVENTS line")
        return problems, None
    events = block[1:]
    bad = [line for line in events if not (EVENT_RE.match(line) and _is_iso(line.split(" ")[2]))]
    problems.extend(f"{name}: not an EVENT line: {line!r}" for line in bad)
    counts = (int(bullet.group(1)) if bullet else None, int(head.group(1)), len(events))
    if bullet is not None and len(set(counts)) != 1:
        problems.append(
            f"{name}: the event counts disagree: bullet {counts[0]}, EVENTS {counts[1]}, "
            f"EVENT lines {counts[2]}"
        )
        return problems, None
    return problems, counts[1]


def _run_record(text: str) -> tuple[list[str], dict[str, int]]:
    problems: list[str] = []
    if "\r" in text:
        problems.append("the run record holds a carriage return")
        text = text.replace("\r", "")
    lines = text.split("\n")
    preamble, headings, sections = _run_sections(lines)
    if not preamble or preamble[0] != RUN_TITLE:
        problems.append(f"line 1 is not {RUN_TITLE!r}")
    if sum(1 for line in lines if RUN_COMMIT_RE.match(line)) != 1:
        problems.append("not exactly one **Run commit F:** line with a full commit")
    status = [line for line in preamble[1:] if line.strip() and not RUN_COMMIT_RE.match(line)]
    if not status:
        problems.append("no status paragraph")
    if tuple(headings) != RUN_HEADINGS:
        problems.append(f"the headings are {headings}, not {list(RUN_HEADINGS)}")
    if KEEP_AWAKE_HEADING in sections:
        problems.extend(_keep_awake_problems(sections[KEEP_AWAKE_HEADING]))
    counts: dict[str, int] = {}
    for name in SHARD_NAMES:
        if f"## {name}" in sections:
            found, count = _shard_problems(name, sections[f"## {name}"])
            problems.extend(found)
            if count is not None:
                counts[name] = count
    return problems, counts


def run_record_problems(text: str) -> list[str]:
    """Pure: every way `text` departs from the run record grammar (plan 55-04)."""
    return _run_record(text)[0]


def standby_counts(text: str) -> tuple[int, ...]:
    """The Kernel-Power 506/507 event count of each of the six shards, in shard order."""
    problems, counts = _run_record(text)
    if problems:
        raise SuiteStateError(f"the run record is malformed: {problems}")
    return tuple(counts[name] for name in SHARD_NAMES)


def _run_rows(text: str) -> list[tuple[str, int]]:
    counts = standby_counts(text)
    rows = [("standby_events_total", sum(counts))]
    rows += [
        (f"{name.replace('-', '_')}_standby_events", n) for name, n in zip(SHARD_NAMES, counts)
    ]
    return rows


def print_run_figures(repository_root: Path = REPO_ROOT) -> None:
    """Print each run figure (`<name> <value>`) from the run record committed at HEAD."""
    text = p61._decoded(blob_at(repository_root, "HEAD", g.RUN_RECORD_RELATIVE_PATH))
    for name, value in _run_rows(text):
        print(f"{name} {value}")


def render_run_section(state: str, run_record: bytes | None) -> str:
    """The packet's run-conditions section: the pending line while the suite is PENDING; once
    it is MEASURED or MISMATCH, the standby figures and the run record quoted whole."""
    if ems_section_state(state) == "PENDING":
        lines = [RUN_PENDING_LINE]
    else:
        if run_record is None:
            raise SuiteStateError("the measured suite needs the run record")
        text = p61._decoded(run_record)
        source = p61._fig_source(g.RUN_RECORD_RELATIVE_PATH, run_record)
        figs = [_fig(name, value, source, RUN_COMMAND) for name, value in _run_rows(text)]
        quote = blob_quote_lines(RUN_QUOTE_ID, g.RUN_RECORD_RELATIVE_PATH, run_record)
        lines = [RUN_INTRO, "", *figs, "", *quote]
    return "\n".join([RUN_HEADING, "", *lines])


def run_figure_problems(
    packet_text: str,
    record_json: str | None,
    mismatch_text: str | None,
    run_record: bytes | None,
) -> list[str]:
    """Pure: the packet's run-conditions section must equal `render_run_section` for the suite
    state the committed records give."""
    try:
        state = suite_state(record_json, mismatch_text)
        expected = render_run_section(state, run_record)
    except (SuiteStateError, QuoteMarkerError) as error:
        return [f"{RUN_HEADING}: {error}"]
    return _section_problems(packet_text, RUN_HEADING, expected)


# The two section statements the number sweep would read (an item id with digits, the event ids
# 506/507): blanked before the number and no-ruling sweeps, like the gate's pinned lines. The
# other statements pass every sweep unpinned (measured in plan 55-04).
SECTION_PINNED_LINES: Final[frozenset[str]] = frozenset({EMS_DIFFER_STATEMENT, RUN_PENDING_LINE})
