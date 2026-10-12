"""D38-16 / D38-14 quote table (38-06): the passages the review packet quotes, sliced by code.

Not a test file. Each quote is the text of one committed Phase 37 record, from the line that starts
with its start marker up to, not including, the line that starts with its end marker (or to the end
of the file). Markers are located by text, never by line number, and each must occur exactly once.
Nothing here paraphrases, shortens or annotates a quote, and no quote is executed or interpreted.

From plan 38-07 the module also renders the GATE-02 review packet (`render_review_packet`). The
packet is prepared by an agent and rules on nothing: every figure, digest, commit and statement is
read by code from a committed record, quotes are fenced by two marker lines so that the wording
scans can tell them from agent-authored text, and `figure_problems` re-reads the sources itself.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_run_request_packet as p; print(p.quote_problems(p.g.REPO_ROOT))"
"""

from __future__ import annotations

import hashlib
import json
import re
from itertools import zip_longest
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_draft as draft
import demo3_run_request_gate as g

REPO_ROOT: Final[Path] = g.REPO_ROOT
P37_DIR: Final[str] = ".planning/phases/37-fixture-end-to-end-package"

# quote id -> (file under P37_DIR, start marker, end marker or None)
QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "CR37-W2": ("37-REVIEW.md", "### CR37-W2:", "### CR37-W3:"),
    "CR37-W3": ("37-REVIEW.md", "### CR37-W3:", "### CR37-W4:"),
    "CR37-W7": ("37-REVIEW.md", "### CR37-W7:", "### CR37-W8:"),
    "KNOWN-ITEMS": ("37-REVIEW.md", "## Known items", "## What was probed and held"),
    "CR37G-W1": ("37-REVIEW-GAP.md", "### CR37G-W1:", "### CR37G-W2:"),
    "CR37G-I3": ("37-REVIEW-GAP.md", "### CR37G-I3:", "### CR37G-I4:"),
    "G5-CARRIED": (
        "37-10-SUMMARY.md",
        "## Carried for the developer",
        "4. Every network output location is now refused",
    ),
    "E4": (
        "37-EXECUTION-RULINGS.md",
        "## E4 -- the two Warnings of the re-review",
        "## Orchestrator decisions made without a developer instruction",
    ),
    "ORCHESTRATOR-DECISIONS": (
        "37-EXECUTION-RULINGS.md",
        "## Orchestrator decisions made without a developer instruction",
        None,
    ),
    "SUITE-RESULTS": ("37-SUITE-RUN.md", "## Results", "## Failed ids, by id"),
    "KNOWN-FAILURES": ("37-SUITE-RUN.md", "## Failed ids, by id", "## After the run"),
    "REPAIR-NOTE": (
        "37-SUITE-RUN.md",
        "## Earlier runs in this phase, superseded",
        "## Notes",
    ),
    "RESHARD-NOTE": ("37-SUITE-RUN.md", "## Notes", None),
}

# packet section -> the quote ids it carries, in order
SECTION_QUOTES: Final[dict[str, tuple[str, ...]]] = {
    "WEAKNESS_G2": ("CR37-W2",),
    "WEAKNESS_G5": ("G5-CARRIED", "CR37G-I3"),
    "WEAKNESS_G7": ("CR37-W3",),
    "WEAKNESS_W1": ("CR37G-W1", "E4"),
    "WEAKNESS_FAILURES": ("SUITE-RESULTS", "KNOWN-FAILURES"),
    "CARRIED_RESHARD": ("RESHARD-NOTE",),
    "CARRIED_CODE": ("ORCHESTRATOR-DECISIONS",),
    "CARRIED_CRLF": ("ORCHESTRATOR-DECISIONS", "KNOWN-ITEMS"),
    "CARRIED_WARNINGS": ("ORCHESTRATOR-DECISIONS", "CR37-W7"),
    "CARRIED_REPAIR": ("ORCHESTRATOR-DECISIONS", "REPAIR-NOTE"),
}

# The audit's ids against the review ids, printed by the packet so that both are visible.
AUDIT_ID_MAP: Final[dict[str, str]] = {
    "G2": "CR37-W2",
    "G3": "CR37-W7",
    "G5": "the replace-ref items of 37-10-SUMMARY.md and CR37G-I3",
    "G7": "CR37-W3",
}


class QuoteMarkerError(ValueError):
    """A start or end marker that does not occur exactly once, or a source holding a CR."""


def _matching(lines: list[str], marker: str, first: int = 0) -> list[int]:
    return [i for i in range(first, len(lines)) if lines[i].startswith(marker)]


def slice_quote(source_text: str, start: str, end: str | None) -> str:
    """The lines from the one line starting with `start` up to, not including, the one line
    starting with `end` after it (to the end when `end` is None), trailing blank lines removed."""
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


def quote_block(quote_id: str, *, repository_root: Path) -> str:
    """The quote's text, sliced from its committed source."""
    relative, start, end = QUOTES[quote_id]
    raw = (repository_root / P37_DIR / relative).read_bytes()
    if b"\r" in raw:
        raise QuoteMarkerError(f"{relative} holds a carriage return")
    return slice_quote(raw.decode("utf-8"), start, end)


def quote_problems(repository_root: Path) -> list[str]:
    """One problem per quote whose slice raises."""
    problems: list[str] = []
    for quote_id in QUOTES:
        try:
            quote_block(quote_id, repository_root=repository_root)
        except (QuoteMarkerError, OSError) as error:
            problems.append(f"{quote_id}: {error}")
    return problems


# ---------------------------------------------------------------------------------------------
# The review packet (38-07)
# ---------------------------------------------------------------------------------------------

SECTION: Final[str] = g.SECTION
TITLE: Final[str] = "# Phase 38 -- GATE-02 Review Packet"
PACKET_OPENING: Final[str] = "Prepared by an agent. It rules on nothing."
ASK_STRUCTURE: Final[str] = (
    "The eleven items are asked by the orchestrator's own AskUserQuestion in the main session, "
    "in three calls of four, four and three items. No subagent asks, relays, pre-fills, infers "
    "or records an answer. Each item is independent: nothing is inferred for one item from "
    "another. Each offers Not ruling now, which leaves the item open. No option carries a "
    "preference. On REQUEST, text typed under Other is recorded verbatim and the item stays "
    "not ruled; on every other item, text typed under Other is recorded verbatim as your "
    "answer. A ruling covers only what its question named."
)
WEAKNESS_INTRO: Final[str] = (
    "Each passage below is quoted from the committed phase record named above it. No "
    "assessment is added. The rest of the milestone's disclosed debt is not reproduced here."
)
W7_CHANGE_LINE: Final[str] = (
    "Plan 38-01 tightened the rule CR37-W7 describes, at commit {commit}. The "
    "CARRIED_WARNINGS question names the seven others."
)
SCOPE_OTHER_LINE: Final[str] = (
    "D38-13 gives three choices for the draft's wording: adopt as drafted, adopt with edits, "
    "or not adopt now. The choice to adopt with edits is given by typing the edits or the "
    "edited wording under Other; no option label carries that name."
)
WARNINGS_CARRIED_LINE: Final[str] = (
    "Eight Warnings of 37-REVIEW.md were carried as disclosed debt. The CARRIED_WARNINGS "
    "question names seven of them, every one other than CR37-W7, whose rule plan 38-01 "
    "tightened."
)
QUESTION_LABEL: Final[str] = "**Question as it will be asked:**"

QUOTE_BEGIN_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Quoted verbatim from (.+) \(quote ([A-Za-z0-9_-]+)\):\*\*$"
)
QUOTE_END_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*End of quote ([A-Za-z0-9_-]+)\.\*\*$")

START_RULINGS_PATH: Final[str] = ".planning/v5.0-MILESTONE-START-RULINGS.md"
REVIEW_PATH: Final[str] = f"{P37_DIR}/37-REVIEW.md"
DRAFT_QUOTE_ID: Final[str] = "DRAFT"
CALL_NAMES: Final[tuple[str, ...]] = ("Call 1", "Call 2", "Call 3")
WEAKNESS_KEYS: Final[tuple[str, ...]] = tuple(
    key for key in SECTION_QUOTES if key.startswith("WEAKNESS_")
)
CARRIED_KEYS: Final[tuple[str, ...]] = tuple(
    key for key in SECTION_QUOTES if key.startswith("CARRIED_")
)


def item_heading(item: str) -> str:
    return f"## {SECTION} {item}"


HEADING_RULED: Final[str] = "## Already ruled and not asked again"
HEADING_HOW: Final[str] = "## How the questions are asked"
HEADING_FIGURES: Final[str] = "## Figures carried from Phase 37"
HEADING_WEAKNESSES: Final[str] = "## Weaknesses that bear on a live run (D38-16)"
HEADING_QUESTIONS: Final[str] = "## Questions as they will be asked"
SECTION_HEADINGS: Final[tuple[str, ...]] = (
    HEADING_RULED,
    HEADING_HOW,
    HEADING_FIGURES,
    *(item_heading(item) for item in g.ITEM_IDS),
    HEADING_WEAKNESSES,
    HEADING_QUESTIONS,
)


def quote_heading(key: str) -> str:
    """The packet heading under which the quotes of `SECTION_QUOTES[key]` sit."""
    return item_heading(key) if key in CARRIED_KEYS else f"### {key}"


def expected_quote_headings() -> dict[str, tuple[str, ...]]:
    """Heading -> the quote ids the packet carries under it, in order."""
    found = {quote_heading(key): ids for key, ids in SECTION_QUOTES.items()}
    found[item_heading("SCOPE")] = (DRAFT_QUOTE_ID,)
    return found


def quote_lines(quote_id: str, relative_path: str, text: str) -> list[str]:
    """A quote block: the begin marker, each quoted line prefixed `> ` (`>` when empty), the end
    marker."""
    body = [">" if line == "" else "> " + line for line in text.split("\n")]
    return [f"**Quoted verbatim from {relative_path} (quote {quote_id}):**", *body,
            f"**End of quote {quote_id}.**"]


def unquote(block_lines: list[str]) -> str:
    """The inverse of `quote_lines`; raises `QuoteMarkerError` when the block is malformed."""
    begin = QUOTE_BEGIN_RE.match(block_lines[0]) if block_lines else None
    end = QUOTE_END_RE.match(block_lines[-1]) if block_lines else None
    if begin is None or end is None or begin.group(2) != end.group(1):
        raise QuoteMarkerError("block is not fenced by matching marker lines")
    inner: list[str] = []
    for line in block_lines[1:-1]:
        if line == ">":
            inner.append("")
        elif line.startswith("> "):
            inner.append(line[2:])
        else:
            raise QuoteMarkerError(f"line outside the quote prefix: {line!r}")
    return "\n".join(inner)


def find_quote_blocks(text: str) -> list[tuple[str, str, list[str]]]:
    """Every quote block as (id, path, lines including both markers). An unclosed block raises."""
    blocks: list[tuple[str, str, list[str]]] = []
    current: list[str] | None = None
    ident = path = ""
    for line in text.split("\n"):
        if current is None:
            begin = QUOTE_BEGIN_RE.match(line)
            if begin:
                current, path, ident = [line], begin.group(1), begin.group(2)
            continue
        if line.startswith(">") or QUOTE_END_RE.match(line):
            current.append(line)
            if QUOTE_END_RE.match(line):
                blocks.append((ident, path, current))
                current = None
            continue
        raise QuoteMarkerError(f"quote {ident} is not closed before {line!r}")
    if current is not None:
        raise QuoteMarkerError(f"quote {ident} is not closed")
    return blocks


def _strip_quote_blocks(text: str, *, keep_markers: bool) -> str:
    """`text` without quote-block lines. A line inside a block that does not start with `>` and is
    not the end marker is kept, so an unclosed block hides nothing."""
    kept: list[str] = []
    inside = False
    for line in text.split("\n"):
        if not inside:
            if QUOTE_BEGIN_RE.match(line):
                inside = True
                if keep_markers:
                    kept.append(line)
            else:
                kept.append(line)
        elif QUOTE_END_RE.match(line):
            inside = False
            if keep_markers:
                kept.append(line)
        elif not line.startswith(">"):
            inside = False
            kept.append(line)
    return "\n".join(kept)


def scannable_text(text: str) -> str:
    """The packet with every quote block's lines removed (the marker lines stay): the
    agent-authored text, which every wording scan reads."""
    return _strip_quote_blocks(text, keep_markers=True)


def text_without_quotes(text: str) -> str:
    """The packet with every quote block removed, marker lines included."""
    return _strip_quote_blocks(text, keep_markers=False)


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


def packet_problems(text: str, expected: str) -> list[str]:
    """Empty when equal; else one entry naming the first differing line."""
    for number, (got, want) in enumerate(zip_longest(text.split("\n"), expected.split("\n")), 1):
        if got != want:
            return [f"line {number}: {got!r} != {want!r}"]
    return []


def _read_text(root: Path, relative: str) -> str:
    return (root / relative).read_bytes().decode("utf-8")


def _file_sha256(root: Path, relative: str) -> str:
    return hashlib.sha256((root / relative).read_bytes()).hexdigest()


def draft_quote_text(repository_root: Path) -> str:
    """The committed draft's text, less its one final line feed."""
    text = _read_text(repository_root, draft.DRAFT_RELATIVE_PATH)
    return text.removesuffix("\n")


def expected_quote(quote_id: str, repository_root: Path) -> tuple[str, str]:
    """(path, text) of a quote id from its committed source."""
    if quote_id == DRAFT_QUOTE_ID:
        return draft.DRAFT_RELATIVE_PATH, draft_quote_text(repository_root)
    relative = f"{P37_DIR}/{QUOTES[quote_id][0]}"
    return relative, quote_block(quote_id, repository_root=repository_root)


def packet_quote_problems(text: str, *, repository_root: Path) -> list[str]:
    """Problems of the quote blocks of a packet: unclosed blocks, an id set that differs from the
    expected one, a block whose text differs from its source, a block under the wrong heading."""
    try:
        blocks = find_quote_blocks(text)
    except QuoteMarkerError as error:
        return [str(error)]
    problems: list[str] = []
    expected_ids = {quote_id for ids in expected_quote_headings().values() for quote_id in ids}
    if {ident for ident, _, _ in blocks} != expected_ids:
        problems.append("quote ids differ from the expected set")
    for ident, path, lines in blocks:
        if ident not in expected_ids:
            continue
        want_path, want_text = expected_quote(ident, repository_root)
        try:
            got = unquote(lines)
        except QuoteMarkerError as error:
            problems.append(f"quote {ident}: {error}")
            continue
        if path != want_path:
            problems.append(f"quote {ident}: path {path!r} != {want_path!r}")
        if got != want_text:
            problems.append(f"quote {ident}: text differs from its source")
    for heading, ids in expected_quote_headings().items():
        try:
            section = packet_section(text, heading)
        except ValueError:
            problems.append(f"heading missing: {heading}")
            continue
        found = tuple(ident for ident, _, _ in find_quote_blocks(section))
        if found != ids:
            problems.append(f"{heading}: quotes {found} != {ids}")
    return problems


# --- rendering -------------------------------------------------------------------------------


def _cell(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    cell = str(value)
    if "|" in cell or "\n" in cell:
        raise ValueError(f"table cell holds a bar or a line break: {cell!r}")
    return cell


def _row(*cells: object) -> str:
    return "| " + " | ".join(_cell(cell) for cell in cells) + " |"


def _table(header: list[str], rows: list[list[object]]) -> list[str]:
    return [_row(*header), "|" + "|".join(" --- " for _ in header) + "|",
            *(_row(*row) for row in rows)]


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


def _quote(out: _Out, quote_id: str, root: Path) -> None:
    path, text = expected_quote(quote_id, root)
    out.add(*quote_lines(quote_id, path, text))


def _bound_line(label: str, bound: dict) -> str:
    return f"- {label}: `{bound['path']}`, sha256 `{bound['sha256']}`"


def _already_ruled(out: _Out, root: Path, request: dict) -> None:
    rulings = _read_text(root, START_RULINGS_PATH)
    numbers = [int(n) for n in re.findall(r"(?m)^## Q(\d+) ", rulings)]
    design = json.loads(_read_text(root, "docs/demo3/DESIGN_RULING_RECORD.json"))["checkpoint"]
    criteria = json.loads(_read_text(root, "docs/demo3/CRITERIA_RULING_RECORD.json"))["checkpoint"]
    consumption = request["target_proposal"]["read_from"]["consumption_record"]
    out.add(HEADING_RULED)
    out.add(
        f"- Start rulings Q{min(numbers)} to Q{max(numbers)}: `{START_RULINGS_PATH}`, sha256 "
        f"`{_file_sha256(root, START_RULINGS_PATH)}`",
        f"- DESIGN-03: `{design['path']}`, ruling commit `{design['ruling_commit']}`, "
        f"checkpoint sha256 `{design['sha256_at_ruling_commit']}`",
        f"- D36-01: `{criteria['path']}`, ruling commit `{criteria['ruling_commit']}`, "
        f"checkpoint sha256 `{criteria['sha256_at_ruling_commit']}`",
        f"- The v4.1 consumption: `{consumption['path']}`, sha256 `{consumption['sha256']}`. "
        f"{request['owner_approval']['prior_approval_statement']}",
    )


def _figures(out: _Out, root: Path) -> None:
    comparison = json.loads(_read_text(root, builder.COMPARISON_PATH))
    out.add(HEADING_FIGURES)
    out.add(f"- comparison record: {builder.COMPARISON_PATH} sha256 "
            f"{_file_sha256(root, builder.COMPARISON_PATH)}")
    out.add("**Count pairs:**")
    out.add(*_table(["Count name", "Expected from", "Expected", "Observed", "Mark"],
                    [[p["count_name"], p["expected_from"], p["expected_count"],
                      p["observed_count"], p["mark"]] for p in comparison["count_pairs"]]))
    out.add(f"- control_total: {comparison['control_total']}",
            *(f"- differ_marks.{name}: {count}"
              for name, count in comparison["differ_marks"].items()))
    out.add("**Limitations:**")
    out.add(*(f"- {item['code']}: {item['statement']}" for item in comparison["limitations"]))
    mismatch = comparison["mismatch_run"]
    out.add("**Mismatch run:**")
    out.add(
        f"- mismatch_run.statement: {mismatch['statement']}",
        *(f"- failing control {row['control_id']}: {row['condition_code']}"
          for row in mismatch["failing_controls"]),
        f"- mismatch_run.document_sha256: {mismatch['document_sha256']}",
        f"- mismatch_run.fixture_corpus_sha256: {mismatch['fixture_corpus_sha256']}",
    )
    out.add("**Inputs:**")
    out.add(*(f"- input {name}: {bound['path']} sha256 {bound['sha256']}"
              for name, bound in comparison["inputs"].items()))
    out.add("**Pre-registrations and what Phase 37 observed:**")
    lines: list[str] = []
    for name in ("phase_34_counts", "post_criteria_counts"):
        bound = comparison["inputs"][name]
        counts = json.loads(_read_text(root, bound["path"]))
        seen = {p["count_name"]: p["observed_count"]
                for p in comparison["count_pairs"] if p["expected_from"] == name}
        lines.append(
            f"- pre-registration {name}: {bound['path']} sha256 {_file_sha256(root, bound['path'])}"
            f"; live_reachable_count {counts['live_reachable_count']}; fixture_evaluable_count "
            f"{counts['fixture_evaluable_count']}; observed live_reachable "
            f"{seen['live_reachable']}; observed fixture_evaluable {seen['fixture_evaluable']}"
        )
    out.add(*lines)


def _runs_table(request: dict) -> list[str]:
    runs = {run["run_id"]: run for run in request["candidate_runs"]}
    return _table(["Field", "Run A", "Run B"],
                  [[key, runs["RUN_A"][key], runs["RUN_B"][key]] for key in builder.RUN_KEYS])


def _item_request(out: _Out, root: Path, request: dict) -> None:
    runs = {run["run_id"]: run for run in request["candidate_runs"]}
    run_a, run_b = runs["RUN_A"], runs["RUN_B"]
    for key in ("fixture_evaluable_count", "fixture_evaluable_basis",
                "fixture_evaluable_statement", "control_total"):
        if run_a[key] != run_b[key]:
            raise ValueError(f"the two runs differ on {key}")
    list_a = request["endpoints"]["list_a"]
    out.add("**Candidate runs:**")
    out.add(*_runs_table(request))
    out.add(f"- fixture_evaluable, apart from live_reachable: {run_a['fixture_evaluable_count']} "
            f"of {run_a['control_total']}; basis {run_a['fixture_evaluable_basis']}. "
            f"{run_a['fixture_evaluable_statement']}")
    out.add(request["statements"]["two_counts"])
    out.add("**List A:**")
    out.add(
        f"- methods: {', '.join(list_a['methods'])}",
        f"- host: {list_a['host']}",
        *(f"- path {name}: {template}"
          for name, template in zip(list_a["path_names"], list_a["path_templates"],
                                    strict=True)),
        f"- transport file: `{list_a['transport_source']['path']}`, sha256 "
        f"`{list_a['transport_source']['sha256']}`",
        f"- {list_a['pinned_statement']}",
    )
    endpoints = request["endpoints"]
    out.add(f"**Grouping label:** {endpoints['grouping_label']}")
    groups: list[str] = []
    for entry in endpoints["source_entries"]:
        if entry["group"] not in groups:
            groups.append(entry["group"])
    for group in groups:
        out.add(f"**{group}:**")
        lines: list[str] = []
        for entry in endpoints["source_entries"]:
            if entry["group"] != group:
                continue
            lines.append(f"- {entry['source_code']} ({entry['status']}): controls "
                         f"{', '.join(entry['controls'])}; slots {', '.join(entry['slot_ids'])}")
            lines.extend(f"  - note: {note}" for note in entry["notes"])
        out.add(*lines)
    profile = request["profile_and_classes"]
    out.add("**Supplied-artifact controls:**")
    out.add(
        profile["supplied_statement"],
        *(f"- {row['control_id']}: {row['row_class']}; {row['shape_basis']}; "
          f"{row['source_code']}" for row in profile["supplied_artifact_controls"]),
        f"- {profile['supplied_limitation']['code']}: "
        f"{profile['supplied_limitation']['statement']}",
    )


def _item_target(out: _Out, root: Path, request: dict) -> None:
    proposal = request["target_proposal"]
    read_from = proposal["read_from"]
    out.add(
        f"- label: {proposal['label']}",
        f"- repository: {proposal['repository']}",
        f"- target_id: {proposal['target_id']}",
        _bound_line("read_from acceptance_packet", read_from["acceptance_packet"]),
        _bound_line("read_from consumption_record", read_from["consumption_record"]),
        f"- read_from scope_amendment: `{read_from['scope_amendment']['path']}`, section "
        f"`{read_from['scope_amendment']['section']}`",
    )
    out.add(proposal["lookup_statement"])
    out.add(request["endpoints"]["list_a"]["pinned_statement"])


def _item_sha(out: _Out, root: Path, request: dict) -> None:
    proposal = request["target_proposal"]
    out.add(f"- commit: `{proposal['commit']}`", f"- pinned_on: {proposal['pinned_on']}")
    out.add(proposal["staleness_statement"])


def _item_owner(out: _Out, root: Path, request: dict) -> None:
    owner = request["owner_approval"]
    out.add(owner["prior_approval_statement"])
    out.add(owner["asked_at_statement"])
    out.add(f"- slot: `{owner['slot']}`", f"- status: {owner['status']}")


def _item_scope(out: _Out, root: Path, request: dict) -> None:
    out.add(SCOPE_OTHER_LINE)
    out.add(f"- draft: `{draft.DRAFT_RELATIVE_PATH}`, sha256 "
            f"`{_file_sha256(root, draft.DRAFT_RELATIVE_PATH)}`")
    _quote(out, DRAFT_QUOTE_ID, root)


def _item_w1(out: _Out, root: Path, request: dict) -> None:
    w1 = request["w1_request"]
    out.add(f"- W1 request: `{w1['path']}`, sha256 `{w1['sha256']}`",
            f"- transmission_status: {w1['transmission_status']}")
    out.add(w1["sending_statement"])
    out.add(w1["precondition_statement"])


WARNING_IDS_TEMPLATE: Final[str] = "Carried Warnings, by id: {ids}."
WARNING_TITLES_LINE: Final[str] = (
    "Their titles and text are in 37-REVIEW.md under the headings of the same ids."
)


def warning_ids(root: Path) -> list[str]:
    """The ids of the `### CR37-W<n>:` headings of the committed review, sorted by number."""
    found = re.findall(r"(?m)^### (CR37-W(\d+)):", _read_text(root, REVIEW_PATH))
    return [name for name, _ in sorted(found, key=lambda pair: int(pair[1]))]


def _item_carried(out: _Out, root: Path, item: str) -> None:
    for quote_id in SECTION_QUOTES[item]:
        _quote(out, quote_id, root)
        if item == "CARRIED_WARNINGS" and quote_id == "ORCHESTRATOR-DECISIONS":
            out.add(WARNINGS_CARRIED_LINE)
            out.add(WARNING_IDS_TEMPLATE.format(ids=", ".join(warning_ids(root))))
            out.add(WARNING_TITLES_LINE)
    if item == "CARRIED_WARNINGS":
        out.add(W7_CHANGE_LINE.format(commit=g.CR37_W7_FIX_COMMIT))


def _items(out: _Out, root: Path, request: dict) -> None:
    for item in g.ITEM_IDS:
        out.add(item_heading(item))
        if item in CARRIED_KEYS:
            _item_carried(out, root, item)
        else:
            {"REQUEST": _item_request, "TARGET": _item_target, "SHA": _item_sha,
             "OWNER": _item_owner, "SCOPE": _item_scope, "W1": _item_w1}[item](out, root, request)
        out.add(QUESTION_LABEL, g.QUESTIONS[item])


def _weaknesses(out: _Out, root: Path) -> None:
    out.add(HEADING_WEAKNESSES)
    out.add(WEAKNESS_INTRO)
    out.add(*_table(["Audit id", "Record"], [[k, v] for k, v in AUDIT_ID_MAP.items()]))
    for key in WEAKNESS_KEYS:
        out.add(quote_heading(key))
        for quote_id in SECTION_QUOTES[key]:
            _quote(out, quote_id, root)


def _questions(out: _Out) -> None:
    out.add(HEADING_QUESTIONS)
    for name, call in zip(CALL_NAMES, g.ASK_CALLS, strict=True):
        out.add(f"### {name}")
        for item in call:
            out.add(f"#### {item}")
            out.add(f"- Header: {g.ITEM_HEADERS[item]}", f"- Question: {g.QUESTIONS[item]}",
                    "- Options offered, in order:",
                    *(f"  - `{label}`: {g.OPTION_DESCRIPTIONS[item][label]}"
                      for label in g.OFFERED_OPTIONS[item]))


def render_review_packet(*, repository_root: Path) -> str:
    """The packet, LF-joined with one trailing LF, every figure read from a committed record."""
    request = g.load_request(repository_root / builder.REQUEST_RELATIVE_PATH)
    out = _Out()
    out.add(TITLE)
    out.add(PACKET_OPENING)
    out.add(builder.NO_RUN_STATEMENT)
    out.add(builder.GATE_SCOPE_STATEMENT)
    out.add(builder.NO_EMS_VALUE_STATEMENT)
    out.add(builder.NO_LIVE_ENTRY_STATEMENT)
    _already_ruled(out, repository_root, request)
    out.add(HEADING_HOW)
    out.add(ASK_STRUCTURE)
    _figures(out, repository_root)
    _items(out, repository_root, request)
    _weaknesses(out, repository_root)
    _questions(out)
    return out.text()


def figure_problems(packet_text: str, *, repository_root: Path) -> list[str]:
    """Problems of the packet's `Figures carried from Phase 37` section against the committed
    comparison record and the two pre-registrations, which are re-read here with `json.load`.
    It does not call `render_review_packet`; each problem names the field that differs."""
    root = repository_root
    try:
        section = packet_section(packet_text, HEADING_FIGURES)
    except ValueError:
        return ["figures section missing"]
    found = set(section.split("\n"))
    comparison_path = "docs/demo3/FIXTURE_RUN_COMPARISON.json"
    comparison = json.loads(_read_text(root, comparison_path))
    problems: list[str] = []

    def need(field: str, line: str) -> None:
        if line not in found:
            problems.append(f"{field}: line not found")

    need("comparison record", f"- comparison record: {comparison_path} sha256 "
         f"{_file_sha256(root, comparison_path)}")
    for pair in comparison["count_pairs"]:
        row = (f"| {pair['count_name']} | {pair['expected_from']} | {pair['expected_count']} | "
               f"{pair['observed_count']} | {pair['mark']} |")
        if re.search(r"(?m)^" + re.escape(row) + "$", section) is None:
            problems.append(f"count pair {pair['count_name']} {pair['expected_from']}: row differs")
    need("control_total", f"- control_total: {comparison['control_total']}")
    for name, count in comparison["differ_marks"].items():
        need(f"differ_marks.{name}", f"- differ_marks.{name}: {count}")
    for item in comparison["limitations"]:
        need(f"limitation {item['code']}", f"- {item['code']}: {item['statement']}")
    mismatch = comparison["mismatch_run"]
    need("mismatch_run.statement", f"- mismatch_run.statement: {mismatch['statement']}")
    for row in mismatch["failing_controls"]:
        need(f"failing control {row['control_id']}",
             f"- failing control {row['control_id']}: {row['condition_code']}")
    for key in ("document_sha256", "fixture_corpus_sha256"):
        need(f"mismatch_run.{key}", f"- mismatch_run.{key}: {mismatch[key]}")
    for name, bound in comparison["inputs"].items():
        need(f"input {name}", f"- input {name}: {bound['path']} sha256 {bound['sha256']}")
    for name in ("phase_34_counts", "post_criteria_counts"):
        bound = comparison["inputs"][name]
        counts = json.loads(_read_text(root, bound["path"]))
        seen = {pair["count_name"]: pair["observed_count"]
                for pair in comparison["count_pairs"] if pair["expected_from"] == name}
        need(f"pre-registration {name}",
             f"- pre-registration {name}: {bound['path']} sha256 "
             f"{_file_sha256(root, bound['path'])}; live_reachable_count "
             f"{counts['live_reachable_count']}; fixture_evaluable_count "
             f"{counts['fixture_evaluable_count']}; observed live_reachable "
             f"{seen['live_reachable']}; observed fixture_evaluable {seen['fixture_evaluable']}")
    return problems


def write_packet() -> None:
    """Write the packet as LF-only UTF-8 bytes."""
    g.write_lf(g.PACKET_PATH, render_review_packet(repository_root=REPO_ROOT))
