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
import functools
import re
from pathlib import Path
from typing import Final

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
    forms = pinned_form_lines()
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
