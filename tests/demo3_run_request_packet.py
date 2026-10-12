"""D38-16 / D38-14 quote table (38-06): the passages the review packet quotes, sliced by code.

Not a test file. Each quote is the text of one committed Phase 37 record, from the line that starts
with its start marker up to, not including, the line that starts with its end marker (or to the end
of the file). Markers are located by text, never by line number, and each must occur exactly once.
Nothing here paraphrases, shortens or annotates a quote, and no quote is executed or interpreted.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_run_request_packet as p; print(p.quote_problems(p.g.REPO_ROOT))"
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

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
