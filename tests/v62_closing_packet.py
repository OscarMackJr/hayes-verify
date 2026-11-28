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
    gate pins them; 55-05 adds each item's title line, its outcome line (both forms of a
    suite-dependent item) and each of its option lines, and the packet's own pinned lines."""
    forms: set[str] = set()
    for item in g.ITEM_IDS:
        forms.add(SECTION_HEADING_PREFIX + item)
        forms.add(g.QUESTIONS[item])
        forms.add(g.covers_line(item))
        forms.add(g._expected_options_line(item))
        forms.add(title_line(item))  # 55-05 Task 1
        forms.update(outcome_line(*row) for row in outcome_rows(item))
        forms.update(option_lines(item))
    return frozenset(forms | PACKET_PINNED_LINES)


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
    inputs: dict[str, Any] | None = None,
) -> list[str]:
    """Every problem of every armed sweep, each prefixed with its sweep's name. The wording
    sweeps read `scannable_text(text)`, so quote and derived block bodies are excluded. The
    blocks sweep runs this module's block checker over its quote tables. 55-05 Task 3: given
    the committed record `inputs`, the suite, EMS and run-section judges run too, each behind its
    own flag (SECTION_JUDGE_FLAGS, outside SWEEP_FLAGS)."""
    root = repository_root
    scannable = scannable_text(text)
    problems: list[str] = []

    def add(name: str, found: list[str]) -> None:
        problems.extend(f"{name}: {problem}" for problem in found)

    if FIG_ARMED:
        add("fig", fig_problems(scannable))
    if BLOCKS_ARMED:
        table = QUOTES if quotes is None else quotes
        add("blocks", block_problems(text, repository_root=root, quotes=table))  # 55-05 Task 1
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
    if inputs is not None:  # 55-05 Task 3: the state-keyed section judges
        record_json = inputs.get("record_json")
        mismatch_text = inputs.get("mismatch_text")
        add("suite", suite_figure_problems(text, record_json, mismatch_text))
        if EMS_FIGURES_ARMED:
            ems_record = inputs.get("ems_record") or b""
            add("ems", ems_figure_problems(text, record_json, mismatch_text, ems_record))
        if RUN_FIGURES_ARMED:
            run_record = inputs.get("run_record")
            add("run", run_figure_problems(text, record_json, mismatch_text, run_record))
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


# ---------------------------------------------------------------------------------------------
# 55-05 Task 1: the item sections (KGATE-01, KROUTE-01, R55-05). Each item's section quotes its
# source records, states one outcome line and shows its question and options exactly as the
# gate pins them. The outcome line is the agent's reading of the committed records, labelled so;
# it rules on nothing. Every quote is sliced at the earliest commit holding its start marker and
# checked there and at HEAD by `block_problems`.
# ---------------------------------------------------------------------------------------------

ONE_LINE: Final[str] = packet46.ONE_LINE
PARAGRAPH: Final[str] = packet46.PARAGRAPH
_PH: Final[str] = ".planning/phases/"
P46: Final[str] = _PH + "46-closing-gate-review-packet-blocking-ruling"
P50: Final[str] = _PH + "50-test-governance-expected-failures-nyquist"
P51: Final[str] = _PH + "51-closing-gate-review-packet-governed-suite-blocking-ruling"
P52: Final[str] = _PH + "52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line"
P53: Final[str] = _PH + "53-code-debt-compare-default-seal-checks-comment-expected-failures"
P54: Final[str] = _PH + "54-nyquist-validation-of-phases-48-51"
START_RULINGS_PATH: Final[str] = ".planning/v6.2-MILESTONE-START-RULINGS.md"
EMS53_RECORD_PATH: Final[str] = f"{P53}/53-EMS-RECORD.md"
_EM: Final[str] = chr(0x2014)
_BT: Final[str] = chr(96)

QuoteSource = tuple[str, str, "str | None"]


def _chain(path: str, idents: tuple[str, ...], last: str | None) -> list[QuoteSource]:
    """Section quotes of `path`: each `## <id> -- ` heading up to the next one in `idents`, the
    last up to `## <last> -- ` (to the end of the file when `last` is None)."""
    ends: list[str | None] = [f"## {ident} -- " for ident in idents[1:]]
    ends.append(None if last is None else f"## {last} -- ")
    return [(path, f"## {ident} -- ", end) for ident, end in zip(idents, ends)]


def _through_carry(source: QuoteSource, carried: str) -> QuoteSource:
    """`source` ended through its own carry line: the next heading was added by a later commit,
    so the section is cut at the line both commits hold (a longer end marker, plan 55-05)."""
    return (source[0], source[1], packet46.through(f"**Carried to the packet:** {carried}"))


_R52: Final[list[QuoteSource]] = _chain(
    f"{P52}/52-RULINGS-PLAN.md", ("R52-01", "R52-02", "R52-03"), None
)
_R52[1] = _through_carry(_R52[1], "R52-01, R52-02")
_R53: Final[list[QuoteSource]] = _chain(
    f"{P53}/53-RULINGS-PLAN.md", ("R53-04", "R53-05", "R53-06", "R53-07"), "R53-08"
)
_R53[0] = _through_carry(_R53[0], "R53-01, R53-04")
_R54: Final[list[QuoteSource]] = _chain(
    f"{P54}/54-RULINGS-PLAN.md", tuple(f"R54-{n:02d}" for n in range(1, 11)), None
)
_R55: Final[list[QuoteSource]] = _chain(
    f"{g.PHASE_RELATIVE_DIR}/55-RULINGS-PLAN.md", tuple(f"R55-{n:02d}" for n in range(1, 8)),
    None,
)
_V54: Final[str] = f"{P54}/54-VERIFICATION.md"
_V53: Final[str] = f"{P53}/53-VERIFICATION.md"
_SHARD3: Final[str] = f"{P53}/53-SHARD3-MEASURE.md"
_GATE46: Final[str] = f"{P46}/46-CHECKPOINT-CLOSING-GATE.md"

# item -> its quote sources, in the order the section shows them (plan 55-05, "Sources and
# outcomes per item"). The EMS53 whole-file quote is a blob quote (ITEM_BLOB_SOURCES).
ITEM_QUOTE_SOURCES: Final[dict[str, tuple[QuoteSource, ...]]] = {
    "V50R3_01": ((f"{P52}/52-03-SUMMARY.md", "- **V50R3-01.**", PARAGRAPH),),
    "W52_01": (
        (
            f"{P52}/52-VERIFICATION.md",
            "### 1. Reading of the HEAD-red 52-RECORDS-CHECK (W52-01)",
            "### 2. v6.1 packet tests after the back-fill",
        ),
        (
            f"{P52}/52-VERIFICATION.md",
            "| " + _BT + "52-RECORDS-CHECK.py.txt --base 3c698a02d1..." + _BT,
            ONE_LINE,
        ),
    ),
    "R52_01": (_R52[0],),
    "R52_02": (_R52[1],),
    "R52_03": (_R52[2],),
    "R53_01": ((f"{P53}/53-RULINGS-PLAN.md", "## R53-01 -- ", "## R53-02 -- "),),
    "R53_04": (_R53[0],),
    "R53_05": (_R53[1],),
    "R53_06": (_R53[2],),
    "R53_07": (_R53[3],),
    "EMS53": ((_V53, "1. **SC4 EMS bracket.**", PARAGRAPH),),
    "T11_HEADROOM": (
        (_V53, "| `tests/test_demo0_terminal_determinism.py` | 33 |", ONE_LINE),
        (_SHARD3, "- Call durations as printed:", ONE_LINE),
        (_SHARD3, "Everywhere above, including the question text", PARAGRAPH),
    ),
    "P54_W1": ((_V54, "- **W1.", "- **W2."),),
    "P54_W2": ((_V54, "- **W2.", "- **W3."),),
    "P54_W4": ((_V54, "- **W4.", PARAGRAPH),),
    "G_CR5129": ((START_RULINGS_PATH, "## Q16 -- Routing", "## Q17 -- Carry guard"),),
    "T_50_98": (
        (f"{P50}/50-13-PLAN.md", "| T-50-98 |", ONE_LINE),
        (
            f"{P50}/50-13-SUMMARY.md",
            '  - "Agent reading, not a ruling: the store side of rule (c)',
            ONE_LINE,
        ),
    ),
    # The headings date from the skeleton (6cd832bce6) and the answers from c89791251b, so each
    # heading is quoted alone and the answered part from its question line (as v6.1's _gate46).
    "NEXT": (
        (_GATE46, f"## NEXT {_EM} Next steps after v6.0", ONE_LINE),
        (_GATE46, "**Question as asked:** Which next steps after v6.0", f"## NEXT_NONE {_EM}"),
    ),
    "NEXT_NONE": (
        (_GATE46, f"## NEXT_NONE {_EM}", ONE_LINE),
        (_GATE46, "**Question as asked:** Do you select 'None now", f"## ACCEPT {_EM}"),
    ),
    "RUN_FAILED": (),
    "RUN_CEILING": (),
    "RUN_STANDBY": (),
    "EMS55": (),
    **{f"R54_{n:02d}": (_R54[n - 1],) for n in range(1, 11)},
    **{f"R55_{n:02d}": (_R55[n - 1],) for n in range(1, 8)},
}
# Whole-file quotes of a record, cited by its blob at HEAD: item -> its paths, shown first.
ITEM_BLOB_SOURCES: Final[dict[str, tuple[str, ...]]] = {"EMS53": (EMS53_RECORD_PATH,)}


def item_quote_ids(item: str) -> tuple[str, ...]:
    """The quote ids of `item`, in section order: its blob quotes first, then its quotes."""
    count = len(ITEM_BLOB_SOURCES.get(item, ())) + len(ITEM_QUOTE_SOURCES[item])
    return tuple(f"{item}-Q{n}" for n in range(1, count + 1))


def _split_quote_ids(item: str) -> tuple[dict[str, str], dict[str, QuoteSource]]:
    ids = item_quote_ids(item)
    blobs = ITEM_BLOB_SOURCES.get(item, ())
    return (
        dict(zip(ids[: len(blobs)], blobs)),
        dict(zip(ids[len(blobs):], ITEM_QUOTE_SOURCES[item])),
    )


ITEM_QUOTES: Final[dict[str, QuoteSource]] = {
    quote: source for item in g.ITEM_IDS for quote, source in _split_quote_ids(item)[1].items()
}
ITEM_BLOB_QUOTES: Final[dict[str, str]] = {
    quote: path for item in g.ITEM_IDS for quote, path in _split_quote_ids(item)[0].items()
}
# The packet's quote tables (55-04: "plan 55-05 fills it").
QUOTES.update(ITEM_QUOTES)
BLOB_QUOTES.update(ITEM_BLOB_QUOTES)

# The outcome readings (agent-prepared, labelled so). Outcome words, then the pinned qualifiers.
RECORDED: Final[str] = "recorded"
NOT_YET_MEASURED: Final[str] = "not yet measured"
OUTCOME_WORDS: Final[tuple[str, ...]] = (RECORDED, NOT_YET_MEASURED)
OPEN_BY_SOURCE: Final[str] = "open, carried to this gate by its source record"
AGENT_PICK: Final[str] = "agent pick, not a developer selection"
ORCHESTRATOR_PICK: Final[str] = "orchestrator pick, not a developer selection"
PLANNER_PICK: Final[str] = "planner pick, not a developer selection"
R53_01_QUALIFIER: Final[str] = (
    "ruled in its source record; carried out in Phase 55 by D55-02 (plan 55-01)"
)
EMS53_QUALIFIER: Final[str] = (
    "ruled three times in its source record; the records differ; carried to this gate by "
    "53-VERIFICATION.md"
)
WARNING_BY_SOURCE: Final[str] = "open, a warning carried to this gate by its source record"
VERIFICATION_WARNING: Final[str] = "open, a verification warning carried to this gate"
CR5129_QUALIFIER: Final[str] = (
    "each id ruled in its R51 ruling in Phase 51; never put to the v6.1 gate"
)
D55_01_TEST: Final[str] = (
    "test_a_store_side_global_or_nonlocal_namespace_binding_is_reported_bound_more_than_once"
)
T5098_QUALIFIER: Final[str] = (
    "plan disposition accept, an agent reading, not a developer ruling; D55-01 added "
    f"`{D55_01_TEST}`"
)
NEXT_QUALIFIER: Final[str] = (
    "selections recorded in v6.0; the pair is contradictory and both items stay NOT YET RULED"
)
PENDING_QUALIFIER: Final[str] = "pending, measured after F"
MEASURED_QUALIFIER: Final[str] = "recorded as measured at F"
SUITE_ITEMS: Final[tuple[str, ...]] = ("RUN_FAILED", "RUN_CEILING", "RUN_STANDBY", "EMS55")
# A measured suite item points at the section that holds its figures.
SUITE_ITEM_SECTIONS: Final[dict[str, str]] = {
    "RUN_FAILED": SUITE_HEADING,
    "RUN_CEILING": SUITE_HEADING,
    "RUN_STANDBY": RUN_HEADING,
    "EMS55": EMS_HEADING,
}

ITEM_QUALIFIERS: Final[dict[str, str]] = {
    "V50R3_01": OPEN_BY_SOURCE,
    "W52_01": OPEN_BY_SOURCE,
    "R52_01": AGENT_PICK,
    "R52_02": AGENT_PICK,
    "R52_03": AGENT_PICK,
    "R53_01": R53_01_QUALIFIER,
    "R53_04": ORCHESTRATOR_PICK,
    "R53_05": ORCHESTRATOR_PICK,
    "R53_06": ORCHESTRATOR_PICK,
    "R53_07": ORCHESTRATOR_PICK,
    "EMS53": EMS53_QUALIFIER,
    "T11_HEADROOM": WARNING_BY_SOURCE,
    "P54_W1": VERIFICATION_WARNING,
    "P54_W2": VERIFICATION_WARNING,
    "P54_W4": VERIFICATION_WARNING,
    "G_CR5129": CR5129_QUALIFIER,
    "T_50_98": T5098_QUALIFIER,
    "NEXT": NEXT_QUALIFIER,
    "NEXT_NONE": NEXT_QUALIFIER,
    **{f"R54_{n:02d}": AGENT_PICK for n in range(1, 11)},
    **{f"R55_{n:02d}": ORCHESTRATOR_PICK for n in range(1, 5)},
    **{f"R55_{n:02d}": PLANNER_PICK for n in range(5, 8)},
}

TITLE_PREFIX: Final[str] = "**Title:** "
OUTCOME_PREFIX: Final[str] = "**Outcome (agent-prepared reading):** "
OUTCOME_SEPARATOR: Final[str] = " -- "
QUESTION_LABEL: Final[str] = "**Question as it will be asked:**"
OPTIONS_LABEL: Final[str] = "**Options offered, in order:**"
POINTER_PREFIX: Final[str] = "The measured figures are in the section "

# G_CR5129 (KROUTE-01): the count of its Covers ids, as a FIG line read from the Phase 51 record.
CR5129_FIG_NAME: Final[str] = "cr5129_distinct_id_count"
CR5129_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe -c \"import sys; sys.path.insert(0, 'tests'); import "
    'v62_closing_gate as g; print(len(g.cr5129_ids_at(g.CR5129_SOURCE_COMMIT)))"'
)


def title_line(item: str) -> str:
    return f"{TITLE_PREFIX}{g.ITEM_TITLES[item]}"


def outcome_line(outcome: str, qualifier: str) -> str:
    return f"{OUTCOME_PREFIX}{outcome}{OUTCOME_SEPARATOR}{qualifier}"


def outcome_rows(item: str) -> tuple[tuple[str, str], ...]:
    """Every (outcome, qualifier) `item` can state: one row, or two for a suite-dependent item
    (pending, then measured)."""
    if item in SUITE_ITEMS:
        return ((NOT_YET_MEASURED, PENDING_QUALIFIER), (RECORDED, MEASURED_QUALIFIER))
    return ((RECORDED, ITEM_QUALIFIERS[item]),)


def option_lines(item: str) -> list[str]:
    """Each offered label with its description, in order, exactly as the gate pins them."""
    return [
        f"- {_BT}{label}{_BT}{OUTCOME_SEPARATOR}{g.OPTION_DESCRIPTIONS[item][label]}"
        for label in g.OFFERED_OPTIONS[item]
    ]


@functools.cache
def _earliest(root: Path, path: str, start: str) -> str:
    """earliest_commit_holding, read once per (root, path, marker) in a process."""
    return earliest_commit_holding(root, path, start)


@functools.cache
def _item_quote_lines(quote: str, root: Path = REPO_ROOT) -> tuple[str, ...]:
    """The quote block of an item quote: a blob quote of the path's bytes at HEAD, or a slice at
    the earliest commit holding its start marker, as `quote_block` renders it."""
    if quote in ITEM_BLOB_QUOTES:
        path = ITEM_BLOB_QUOTES[quote]
        return tuple(blob_quote_lines(quote, path, blob_at(root, "HEAD", path)))
    path, start, end = QUOTES[quote]  # 55-05 Task 2: the item and packet quotes
    commit = _earliest(root, path, start)
    source = p61._decoded(blob_at(root, commit, path))
    text = slice_quote(source, start, end)
    return tuple(
        packet46.quote_lines(quote, path, commit, packet46.start_line(source, start), text)
    )


def cr5129_fig_line(root: Path = REPO_ROOT) -> str:
    """The G_CR5129 count, from 51-RULINGS-EXECUTE.md at g.CR5129_SOURCE_COMMIT."""
    data = blob_at(root, g.CR5129_SOURCE_COMMIT, g.CR5129_SOURCE_PATH)
    count = len(g.cr5129_ids(p61._decoded(data)))
    return _fig(CR5129_FIG_NAME, count, _source(g.CR5129_SOURCE_PATH, data), CR5129_COMMAND)


def _inputs_state(inputs: dict[str, Any] | None) -> str:
    """The suite state of the inputs; None is the PENDING inputs (no suite record)."""
    if inputs is None:
        return "PENDING"
    return suite_state(inputs.get("record_json"), inputs.get("mismatch_text"))


def render_item_section(item: str, inputs: dict[str, Any] | None = None) -> str:
    """One gate item's packet section, without a trailing newline. `inputs` None reads as the
    PENDING inputs."""
    out: list[str] = [SECTION_HEADING_PREFIX + item, "", title_line(item), ""]
    out += [g.covers_line(item), ""]
    for quote in item_quote_ids(item):
        out += [*_item_quote_lines(quote), ""]
    if item == "G_CR5129":
        out += [cr5129_fig_line(), ""]
    if item in SUITE_ITEMS:
        pending = ems_section_state(_inputs_state(inputs)) == "PENDING"
        outcome, qualifier = outcome_rows(item)[0 if pending else 1]
        if not pending:
            out += [f"{POINTER_PREFIX}{SUITE_ITEM_SECTIONS[item].removeprefix('## ')}.", ""]
    else:
        ((outcome, qualifier),) = outcome_rows(item)
    out += [outcome_line(outcome, qualifier), ""]
    out += [QUESTION_LABEL, "", g.QUESTIONS[item], ""]
    out += [OPTIONS_LABEL, "", *option_lines(item)]
    return "\n".join(out)


def render_item_sections(inputs: dict[str, Any] | None = None) -> str:
    """Every item section, in ASK_CALLS order, separated by one blank line."""
    return "\n\n".join(render_item_section(item, inputs) for item in g.ITEM_IDS)


def pick_items() -> tuple[str, ...]:
    """The PICK items, in ASK_CALLS order."""
    return tuple(item for item in g.ITEM_IDS if g.ITEM_KINDS[item] == g.PICK)


def picks_display(packet_text: str) -> str:
    """What the orchestrator shows the developer before the first call: the packet's
    `## Section <ITEM>` blocks of the PICK items, verbatim, in ASK_CALLS order, joined by one
    blank line. A section the text does not hold raises ValueError."""
    return "\n\n".join(
        packet_section(packet_text, SECTION_HEADING_PREFIX + item).rstrip("\n")
        for item in pick_items()
    )


def _quote_problems(
    name: str,
    block: packet46.Block,
    body: str,
    root: Path,
    table: dict[str, QuoteSource],
) -> list[str]:
    """Copy-adapted from v61_closing_packet._quote_problems: the earliest commit is read once per
    (path, marker) through `_earliest`."""
    if block.ident not in table:
        return [f"{name}: not in the quote table"]
    path, start, end = table[block.ident]
    if block.path != path:
        return [f"{name}: path {block.path} is not {path}"]
    commit = _earliest(root, path, start)
    problems: list[str] = []
    if short(commit) != block.commit:
        problems.append(f"{name}: commit {block.commit} is not the earliest holding its start")
    at_commit = p61._decoded(blob_at(root, commit, path))
    if str(packet46.start_line(at_commit, start)) != block.where:
        problems.append(f"{name}: line {block.where} is not its start marker's line")
    at_head = p61._decoded(blob_at(root, "HEAD", path))
    for label, source in (("cited commit", at_commit), ("HEAD", at_head)):
        if slice_quote(source, start, end) != body:
            problems.append(f"{name}: body differs from its source at {label}")
    return problems


DERIVED_PROBLEM: Final[str] = "{name}: no derived kind is defined for the v6.2 packet"


def block_problems(
    text: str,
    *,
    repository_root: Path = REPO_ROOT,
    quotes: dict[str, QuoteSource] | None = None,
    blob_quotes: dict[str, str] | None = None,
) -> list[str]:
    """One problem per quote block whose body, commit or line differs from what code computes,
    and one per derived block (none is defined for the v6.2 packet).

    Copy-adapted from v61_closing_packet.block_problems, which reads v6.1's quote tables and
    checks v6.1 gate-derived blocks."""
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
                found = p61._blob_quote_problems(name, block, body, repository_root, blob_table)
            else:
                found = _quote_problems(name, block, body, repository_root, table)
            problems.extend(found)
        except (QuoteMarkerError, OSError, KeyError, ValueError) as error:
            problems.append(f"{name}: {error}")
    return problems


# The packet's own pinned lines, blanked like the gate's forms (55-05 Task 2: the heading of the
# Q11 figures section, which names the start ruling).
CODE_HEADING: Final[str] = "## Figures from code (Q11)"
PACKET_PINNED_LINES: Final[frozenset[str]] = frozenset({CODE_HEADING})

COPY_ADAPTED.update(
    {
        "_quote_problems": "v6.1's reads the earliest commit per block, not once per marker",
        "block_problems": "v6.1's reads v6.1's quote tables and checks v6.1 gate-derived blocks",
        "render_item_section": "v6.1's reads v6.1's items, outcome rows and derived blocks",
        "render_item_sections": "v6.1's calls v6.1's render_item_section",
        "outcome_line": "v6.1's has no v6.2 outcome words",
    }
)


# ---------------------------------------------------------------------------------------------
# 55-05 Task 2: the KCARRY guard (KCARRY-01, start ruling Q17 "v6.2-only guard (Recommended)"),
# the SC1 rule for the v6.1 modules (R55-02, R53-03), and the scope, code-figure, carried-id and
# disclosure sections (R55-04, D55-02, D55-04, R55-03, D55-07). Nothing here holds a ruling.
# ---------------------------------------------------------------------------------------------

CARRY_ARMED: bool = True


def _carried_token_re(ident: str) -> re.Pattern[str]:
    return re.compile(rf"(?<![A-Za-z0-9-]){re.escape(ident)}(?![A-Za-z0-9-])")


def carry_problems(packet_text: str, texts: dict[str, str]) -> list[str]:
    """Pure: one problem per (id, carry line) of `g.carried_ids(texts)` whose id does not occur
    in `packet_text` as a whole token; `[]` when not armed. The guard sees only line-start carry
    lines; it cannot see free prose (start ruling Q17)."""
    if not CARRY_ARMED:
        return []
    return [
        f"{ident}: carried at {path}:{line}, absent from the packet"
        for ident, path, line in g.carried_ids(texts)
        if _carried_token_re(ident).search(packet_text) is None
    ]


CARRIED_HEADING: Final[str] = "## Carried ids"
CARRY_PHRASE: Final[str] = "**Carried to the packet:**"
CARRIED_INTRO: Final[str] = (
    "One FIG line per id named on a line-start carry line of a committed v6.2 record. Each "
    "source names the record by the blob of its first commit holding that carry line, and each "
    "command prints True when that commit carries the id."
)
CARRY_LIMIT_INTRO: Final[str] = (
    "The guard reads line-start carry lines only. Its limit, quoted from the option the start "
    "rulings record for the carry guard:"
)
CARRY_LIMIT_QUOTE: Final[str] = "CARRY-LIMIT"


def carried_command(ident: str, commit: str) -> str:
    return (
        "./.venv/Scripts/python.exe -c \"import sys; sys.path.insert(0, 'tests'); import "
        f"v62_closing_gate as g; print('{ident}' in g.carried_at('{short(commit)}'))\""
    )


def carried_fig_rows(
    texts: dict[str, str], root: Path = REPO_ROOT
) -> list[tuple[str, str, str, str]]:
    """(id, path, commit, FIG line) for each carried id, first carry line in path order: the
    commit is the earliest whose blob of the path holds that carry line."""
    rows: list[tuple[str, str, str, str]] = []
    seen: set[str] = set()
    for ident, path, number in g.carried_ids(texts):
        if ident in seen:
            continue
        seen.add(ident)
        carry = g._lines(texts[path])[number - 1]
        commit = _earliest(root, path, carry)
        name = "carried_" + ident.lower().replace("-", "_")
        source = _source(path, blob_at(root, commit, path))
        line = f"FIG {name} = True | source: {source} | command: {carried_command(ident, commit)}"
        rows.append((ident, path, commit, line))
    return rows


def render_carried_section(texts: dict[str, str], root: Path = REPO_ROOT) -> str:
    lines = [CARRIED_HEADING, "", CARRIED_INTRO, ""]
    lines += [row[3] for row in carried_fig_rows(texts, root)]
    lines += ["", CARRY_LIMIT_INTRO, "", *_item_quote_lines(CARRY_LIMIT_QUOTE)]
    return "\n".join(lines)


# --- the SC1 rule (R55-02): the v6.1 modules against the v6.2 opening commit ------------------

SC1_OPENING: Final[str] = "8e8c6c0773"
SC1_ALLOWED_LINES: Final[tuple[int, ...]] = (690, 725)
SC1_COMMIT: Final[str] = "a25cadc197"
SC1_ARMED: bool = True
V61_GATE_PATH: Final[str] = "tests/v61_closing_gate.py"
V61_PACKET_PATH: Final[str] = "tests/v61_closing_packet.py"


def sc1_changed_lines(opening: bytes, head: bytes) -> tuple[int, ...]:
    """The 1-based numbers of the lines whose text differs, over the lines both blobs hold (a
    line ends at LF; the empty text after a final LF is not a line)."""

    def lines(data: bytes) -> list[bytes]:
        found = data.split(b"\n")
        return found[:-1] if data.endswith(b"\n") else found

    pairs = zip(lines(opening), lines(head))
    return tuple(number for number, (a, b) in enumerate(pairs, 1) if a != b)


def sc1_problems(
    opening_gate: bytes,
    head_gate: bytes,
    opening_packet: bytes,
    head_packet: bytes,
    packet_commits: list[str],
) -> list[str]:
    """Pure. R55-02: tests/v61_closing_gate.py equals its blob at the v6.2 opening commit, and
    tests/v61_closing_packet.py differs from its blob there at exactly lines 690 (KWR-04, start
    ruling Q12) and 725 (R53-03, selected verbatim "Fix it too, line-neutral (Recommended)"),
    with the same line count, in exactly one commit, a25cadc197. One problem per broken leg;
    `[]` when not armed."""
    if not SC1_ARMED:
        return []
    problems: list[str] = []
    if opening_gate != head_gate:
        problems.append(f"{V61_GATE_PATH} differs from its blob at {SC1_OPENING}")
    counts = (opening_packet.count(b"\n"), head_packet.count(b"\n"))
    if counts[0] != counts[1]:
        problems.append(f"{V61_PACKET_PATH} holds {counts[1]} lines, not {counts[0]}")
    changed = sc1_changed_lines(opening_packet, head_packet)
    if changed != SC1_ALLOWED_LINES:
        problems.append(f"{V61_PACKET_PATH} changes lines {changed}, not {SC1_ALLOWED_LINES}")
    if len(packet_commits) != 1 or not packet_commits[0].startswith(SC1_COMMIT):
        problems.append(f"{V61_PACKET_PATH} is changed by {packet_commits}, not {SC1_COMMIT}")
    return problems


def sc1_inputs(
    root: Path = REPO_ROOT,
) -> tuple[bytes, bytes, bytes, bytes, list[str]]:
    """The arguments of sc1_problems, read from git: both modules at the opening commit and at
    HEAD, and the commits touching the v6.1 packet module after the opening commit."""
    log = packet46._git_out(
        root, "log", "--format=%H", f"{SC1_OPENING}..HEAD", "--", V61_PACKET_PATH
    )
    return (
        blob_at(root, SC1_OPENING, V61_GATE_PATH),
        blob_at(root, "HEAD", V61_GATE_PATH),
        blob_at(root, SC1_OPENING, V61_PACKET_PATH),
        blob_at(root, "HEAD", V61_PACKET_PATH),
        log.decode("ascii").split(),
    )


# --- the packet quotes outside the item sections ----------------------------------------------

CLAUDE_PATH: Final[str] = "CLAUDE.md"
CLAUDE_SCOPE_QUOTE: Final[str] = "CLAUDE-SCOPE"
_C55: Final[str] = f"{g.PHASE_RELATIVE_DIR}/55-CONTEXT.md"
_NYQ: Final[str] = f"{P54}/54-CHECKPOINT-NYQ.md"
NYQ_ROWS: Final[tuple[str, ...]] = (
    "48:46 (call 1)",
    "48:49 (call 1)",
    "49:51 (call 1)",
    "49:56 (call 1)",
    "49:62 (call 2)",
    "50:48 (call 2)",
    "51:61 (call 2)",
)


def nyq_quote_id(row: str) -> str:
    return "NYQ-" + re.sub(r"[^0-9]+", "-", row.split(" (")[0])


PACKET_QUOTES: Final[dict[str, QuoteSource]] = {
    CLAUDE_SCOPE_QUOTE: (CLAUDE_PATH, "No live run, live evidence acquisition", PARAGRAPH),
    CARRY_LIMIT_QUOTE: (START_RULINGS_PATH, "- `v6.2-only guard (Recommended)`", ONE_LINE),
    "DISC-R53-03": (f"{P53}/53-RULINGS-PLAN.md", "## R53-03 -- ", "## R53-04 -- "),
    "DISC-PROCEDURE": (
        ".planning/suite-runtime/SUITE-SHARD-PROCEDURE.md",
        "appears in two runs; the failed set equals the thirteen ids",
        ONE_LINE,
    ),
    "DISC-D55-02": (_C55, "- **D55-02:**", PARAGRAPH),
    "DISC-D55-04": (_C55, "- **D55-04:**", "### Gate shape"),
    "DISC-D55-07": (_C55, "- **D55-07:**", "### Already ruled, carried here"),
    **{
        nyq_quote_id(row): (
            _NYQ,
            f"## NYQ {row}",
            None if row == NYQ_ROWS[-1] else f"## NYQ {NYQ_ROWS[index + 1]}",
        )
        for index, row in enumerate(NYQ_ROWS)
    },
    "DISC-R53-08": (f"{P53}/53-RULINGS-PLAN.md", "## R53-08 -- ", None),
    "DISC-W3": (_V54, "- **W3.", ONE_LINE),
}
QUOTES.update(PACKET_QUOTES)


def _blocks(*quotes: str) -> list[str]:
    """The quote blocks named, each followed by one blank line."""
    out: list[str] = []
    for quote in quotes:
        out += [*_item_quote_lines(quote), ""]
    return out


# --- section: Scope and CLAUDE.md as committed (SC5) -------------------------------------------

SCOPE_HEADING: Final[str] = "## Scope and CLAUDE.md as committed"
SC5_BASE: Final[str] = short(g.OPENING_COMMIT)
SC5_COMMAND: Final[str] = f"git diff --quiet {SC5_BASE} HEAD -- {CLAUDE_PATH}"


def sc5_exit(root: Path = REPO_ROOT) -> int:
    """The exit code of SC5_COMMAND: committed trees only, never the working file."""
    code, _ = packet46._run_git(str(root), "diff", "--quiet", SC5_BASE, "HEAD", "--", CLAUDE_PATH)
    return code


def render_scope_section(root: Path = REPO_ROOT) -> str:
    """Copy-adapted from v61_closing_packet.render_scope_section: the v6.2 FIG name and wording;
    the base commit is the same (the v6.1 opening commit, also the v6.2 base for CLAUDE.md)."""
    _, start, end = PACKET_QUOTES[CLAUDE_SCOPE_QUOTE]
    block = _item_quote_lines(CLAUDE_SCOPE_QUOTE, root)
    if packet46.unquote(list(block)) != slice_quote(opening_claude_text(root), start, end):
        raise QuoteMarkerError("the Scope quote differs from CLAUDE.md at the base commit")
    claude_blob = short(blob_id(blob_at(root, "HEAD", CLAUDE_PATH)))
    lines = [
        SCOPE_HEADING,
        "",
        "CLAUDE.md section Scope, quoted from the committed copy and never from the working file:",
        "",
        *_blocks(CLAUDE_SCOPE_QUOTE),
        (
            "The renderer checks that the quote equals the same lines of CLAUDE.md as committed "
            "at the v6.1 opening commit, which is also the base the v6.2 check of CLAUDE.md "
            "reads, through `opening_claude_text`."
        ),
        "",
        (
            f"FIG sc5_claude_md_diff_exit = {sc5_exit(root)} | source: {CLAUDE_PATH}@"
            f"{claude_blob} | command: {SC5_COMMAND}"
        ),
        "",
        (
            "No run is prepared or started in v6.2, and no run request is drafted (CLAUDE.md "
            "section Scope)."
        ),
    ]
    return "\n".join(lines)


# --- section: the Q11 figures from code ------------------------------------------------------

CODE_INTRO: Final[str] = (
    "The seal finding codes and the exit codes, computed by code from the committed source; "
    "each line names the command that reproduces its value."
)


def render_code_section(commit: str = "HEAD") -> str:
    return "\n".join([CODE_HEADING, "", CODE_INTRO, "", *code_figure_lines(commit)])


# --- section: Disclosures --------------------------------------------------------------------

DISCLOSURES_HEADING: Final[str] = "## Disclosures"
SC1_TEST: Final[str] = (
    "tests/test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_"
    "ruled"
)
SC5_GATE_TEST: Final[str] = (
    "tests/test_v62_closing_gate.py::test_the_gate_fails_unperformed_and_passes_only_on_a_"
    "relayed_answer"
)
SC5_DISK_TEST: Final[str] = "test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it"
SC1_COMMAND: Final[str] = f"git diff -U0 {SC1_OPENING} HEAD -- {V61_PACKET_PATH}"
KINDS_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe -c \"import sys; sys.path.insert(0, 'tests'); import "
    "v62_closing_gate as g; import collections; c = collections.Counter(g.ITEM_KINDS[i] for i "
    "in g.ITEM_IDS); print(','.join('%s:%d' % (k.lower().replace(' ', '_'), v) for k, v in "
    'sorted(c.items())))"'
)
DISCLOSURES_INTRO: Final[str] = (
    "Each disclosure below is an agent-recorded statement or a quote from its record. Nothing "
    "is assessed."
)
SC1_STATEMENT: Final[str] = (
    "The wording of the first ROADMAP success criterion against the v6.1 modules (R55-04): the "
    "v6.1 packet module differs from its blob at the v6.2 opening commit at two lines, not only "
    "at the comment line that criterion names. The second change is the one R53-03 names, "
    f"quoted below. Both lines changed in commit {SC1_COMMIT}, and `{SC1_TEST}` measures the "
    "difference."
)
EXPECTED_STATEMENT: Final[str] = (
    "The shard procedure document reads that the failed set equals the thirteen ids of the "
    "tool's expected set. The document is not edited. Under D55-02 the governed run of this "
    "phase passes the expected-set option with its v6.2 value to union-check and measure-record, "
    "so it compares against the nine ids of the v6.2 expected set. The procedure line and "
    "D55-02, quoted:"
)
KEEP_AWAKE_STATEMENT: Final[str] = (
    "Whether the keep-awake helper of D55-04 holds off Modern Standby on this machine is a "
    "research assumption. It is checked only by the Kernel-Power reads of each shard, recorded "
    "in the run-conditions section. D55-04, quoted:"
)
CEILING_DISCLOSURE: Final[str] = (
    "Under R55-03 no automatic second pass is made, and measure-record is never given "
    "`--write-manifest`. A shard at or over the ceiling, a failed-id difference, a standby event "
    "and a difference between the two EMS records are each put to the developer as their own "
    "item."
)
GATE_TEST_STATEMENT: Final[str] = (
    "The criterion that a gate test fails while the checkpoint is unperformed is carried by the "
    f"pure legs of `{SC5_GATE_TEST}` and by the committed gate check script of this phase, "
    "which exits non-zero at READY and at REC. The on-disk test "
    f"`{SC5_DISK_TEST}` accepts the skeleton, so the suite at F gains no tenth failed id."
)
D55_07_STATEMENT: Final[str] = (
    "The composition the D55-07 question stated counts the two findings carried from Phase 52 "
    "twice, as findings and among the carried picks, and counts the developer ruling R53-01 as a "
    "pick, so its parts add up to more than the forty questions it offered. The selected option "
    "stands as ruled and is not edited. The findings include R53-01 and the two findings carried "
    "from Phase 52; the picks are the carried planning picks of Phase 52, Phase 53, Phase 54 and "
    "Phase 55; the count of R55-01 is the one D55-07 confirmed. The composition, computed from "
    "the gate module:"
)
NOT_ASKED_STATEMENT: Final[str] = (
    "Quoted with their recorded outcome and not asked: the seven Phase 54 residual rows, each "
    "answered at the Phase 54 checkpoint; R53-08, the v6.2 expected failed set; and the third "
    "warning of the Phase 54 verification, a disclosure."
)


def item_kind_token() -> str:
    """The value KINDS_COMMAND prints: each item kind, lowercased, with its count, sorted."""
    counts: dict[str, int] = {}
    for item in g.ITEM_IDS:
        counts[g.ITEM_KINDS[item]] = counts.get(g.ITEM_KINDS[item], 0) + 1
    return ",".join(
        f"{kind.lower().replace(' ', '_')}:{count}" for kind, count in sorted(counts.items())
    )


def render_disclosures_section(root: Path = REPO_ROOT) -> str:
    head_packet = blob_at(root, "HEAD", V61_PACKET_PATH)
    changed = sc1_changed_lines(blob_at(root, SC1_OPENING, V61_PACKET_PATH), head_packet)
    sc1_fig = (
        f"FIG v61_packet_changed_lines = {','.join(map(str, changed))} | source: "
        f"{_source(V61_PACKET_PATH, head_packet)} | command: {SC1_COMMAND}"
    )
    gate = blob_at(root, "HEAD", "tests/v62_closing_gate.py")
    kinds_fig = (
        f"FIG gate_item_kinds = {item_kind_token()} | source: "
        f"{_source('tests/v62_closing_gate.py', gate)} | command: {KINDS_COMMAND}"
    )
    lines = [
        DISCLOSURES_HEADING,
        "",
        DISCLOSURES_INTRO,
        "",
        SC1_STATEMENT,
        "",
        *_blocks("DISC-R53-03"),
        sc1_fig,
        "",
        EXPECTED_STATEMENT,
        "",
        *_blocks("DISC-PROCEDURE", "DISC-D55-02"),
        KEEP_AWAKE_STATEMENT,
        "",
        *_blocks("DISC-D55-04"),
        CEILING_DISCLOSURE,
        "",
        GATE_TEST_STATEMENT,
        "",
        "D55-07, quoted from the phase context:",
        "",
        *_blocks("DISC-D55-07"),
        D55_07_STATEMENT,
        "",
        kinds_fig,
        "",
        NOT_ASKED_STATEMENT,
        "",
        *_blocks(*(nyq_quote_id(row) for row in NYQ_ROWS), "DISC-R53-08", "DISC-W3"),
    ]
    return "\n".join(lines).rstrip("\n")


# --- the packet ------------------------------------------------------------------------------

PACKET_TITLE: Final[str] = "# Phase 55 -- v6.2 Closing Gate Review Packet"


def render_packet(inputs: dict[str, Any], root: Path = REPO_ROOT) -> str:
    """The whole packet, LF only, ending in one newline: pure over `inputs` (the measurement,
    mismatch, EMS and run records, each None or b"" when absent, and `carry_texts`) and the
    committed source blobs."""
    record_json = inputs.get("record_json")
    mismatch_text = inputs.get("mismatch_text")
    state = suite_state(record_json, mismatch_text)
    sections = [
        f"{PACKET_TITLE}\n\n{PACKET_OPENING}",
        render_scope_section(root),
        render_code_section(packet_commit(root)),
        render_carried_section(inputs["carry_texts"], root),
        render_disclosures_section(root),
        render_item_sections(inputs),
        render_suite_section(state, record_json, mismatch_text),
        render_ems_section(state, inputs.get("ems_record") or b""),
        render_run_section(state, inputs.get("run_record")),
    ]
    text = "\n\n".join(section.rstrip("\n") for section in sections) + "\n"
    if "\r" in text:
        raise QuoteMarkerError("the rendered packet holds a carriage return")
    return text


COPY_ADAPTED.update(
    {
        "render_scope_section": "v6.1's names sc4_exit and v6.1 wording",
        "render_disclosures_section": "v6.1's discloses the Phase 51 items",
        "render_packet": "v6.1's reads the v6.1 sections and the working tree",
    }
)


# ---------------------------------------------------------------------------------------------
# 55-05 Task 3: the committed inputs, the committed packet, and the section judges' flags
# (KGATE-01, SC1). The packet is written only by render_packet (plan 55-05 Task 3 and plan
# 55-08 build the carry texts with committed_carry_texts("HEAD") before their commit, WR2-2);
# every reader here reads git, never the working tree.
# ---------------------------------------------------------------------------------------------

EMS_FIGURES_ARMED: bool = True
RUN_FIGURES_ARMED: bool = True
# The section judges packet_problems runs when given the inputs; kept out of SWEEP_FLAGS.
SECTION_JUDGE_FLAGS: Final[tuple[str, ...]] = (
    "SUITE_FIGURES_ARMED",
    "EMS_FIGURES_ARMED",
    "RUN_FIGURES_ARMED",
)
PACKET_HEADINGS: Final[tuple[str, ...]] = (
    SCOPE_HEADING,
    CODE_HEADING,
    CARRIED_HEADING,
    DISCLOSURES_HEADING,
    *(SECTION_HEADING_PREFIX + item for item in g.ITEM_IDS),
    SUITE_HEADING,
    EMS_HEADING,
    RUN_HEADING,
)


class PacketNotCommittedError(LookupError):
    """No commit touches the packet, so head_inputs has no commit to read the carry texts at."""


def _committed(root: Path, commit: str, path: str) -> bytes | None:
    """The blob of `path` at `commit`, or None when the commit does not hold it."""
    code, _ = packet46._run_git(str(root), "cat-file", "-e", f"{commit}:{path}")
    return blob_at(root, commit, path) if code == 0 else None


def head_inputs_without_carry(root: Path = REPO_ROOT) -> dict[str, Any]:
    """The four record inputs of render_packet, read at HEAD: the measurement and mismatch
    records (text, None when absent), the EMS record (bytes, b"" when absent) and the run record
    (bytes, None when absent)."""
    measure = _committed(root, "HEAD", g.MEASURE_RELATIVE_PATH)
    mismatch = _committed(root, "HEAD", g.MISMATCH_RELATIVE_PATH)
    ems = _committed(root, "HEAD", g.EMS_RECORD_RELATIVE_PATH)
    return {
        "record_json": None if measure is None else p61._decoded(measure),
        "mismatch_text": None if mismatch is None else p61._decoded(mismatch),
        "ems_record": b"" if ems is None else ems,
        "run_record": _committed(root, "HEAD", g.RUN_RECORD_RELATIVE_PATH),
    }


def packet_commit(root: Path = REPO_ROOT) -> str:
    """The last commit reachable from HEAD touching the packet; PacketNotCommittedError when
    none does."""
    out = packet46._git_out(root, "log", "-1", "--format=%H", "HEAD", "--", PACKET_RELATIVE_PATH)
    commit = out.decode("ascii").strip()
    if not commit:
        raise PacketNotCommittedError(f"no commit touches {PACKET_RELATIVE_PATH}")
    return commit


def head_inputs(root: Path = REPO_ROOT) -> dict[str, Any]:
    """head_inputs_without_carry, plus the carry texts as committed at the last commit touching
    the packet: the texts the packet was rendered from when it was written."""
    return dict(head_inputs_without_carry(root), carry_texts=g.committed_carry_texts(
        packet_commit(root)
    ))


def committed_packet_text(commit: str = "HEAD", root: Path = REPO_ROOT) -> str:
    """The packet as committed at `commit`, decoded UTF-8; "" when the commit does not hold it."""
    data = _committed(root, commit, PACKET_RELATIVE_PATH)
    return "" if data is None else data.decode("utf-8")
