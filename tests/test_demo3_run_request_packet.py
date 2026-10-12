"""D38-16 / D38-14 quote table tests (38-06): each quote is a verbatim slice of a committed Phase 37
record, between heading markers that each occur exactly once.

Nothing here edits a source record or states a developer ruling.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_packet.py
"""

from __future__ import annotations

from pathlib import Path

import demo3_run_request_imports as imports
import demo3_run_request_packet as p
import pytest

ROOT = p.g.REPO_ROOT
SOURCE_DIR = ROOT / p.P37_DIR

EXPECTED_SECTIONS = (
    "WEAKNESS_G2",
    "WEAKNESS_G5",
    "WEAKNESS_G7",
    "WEAKNESS_W1",
    "WEAKNESS_FAILURES",
    "CARRIED_RESHARD",
    "CARRIED_CODE",
    "CARRIED_CRLF",
    "CARRIED_WARNINGS",
    "CARRIED_REPAIR",
)


def _source_text(relative: str) -> str:
    return (SOURCE_DIR / relative).read_bytes().decode("utf-8")


def _line_starts(text: str, marker: str) -> int:
    return sum(1 for line in text.split("\n") if line.startswith(marker))


def test_every_quote_marker_occurs_exactly_once_in_its_source(monkeypatch) -> None:
    for quote_id, (relative, start, end) in p.QUOTES.items():
        text = _source_text(relative)
        assert _line_starts(text, start) == 1, quote_id
        if end is not None:
            assert _line_starts(text, end) == 1, quote_id
    assert p.quote_problems(ROOT) == []
    table = dict(p.QUOTES)
    ambiguous = dict(table)
    ambiguous["CR37-W2"] = ("37-REVIEW.md", "### CR37-W", "### CR37-W3:")
    monkeypatch.setattr(p, "QUOTES", ambiguous)
    reported = p.quote_problems(ROOT)
    assert len(reported) == 1 and reported[0].startswith("CR37-W2:")
    unmatched = dict(table)
    unmatched["CR37-W2"] = ("37-REVIEW.md", "### A marker no line starts with", "### CR37-W3:")
    monkeypatch.setattr(p, "QUOTES", unmatched)
    reported = p.quote_problems(ROOT)
    assert len(reported) == 1 and reported[0].startswith("CR37-W2:")
    monkeypatch.undo()
    assert p.quote_problems(ROOT) == []


def test_each_quote_equals_an_independent_slice_of_its_source() -> None:
    assert len(p.QUOTES) == 13
    for quote_id, (relative, start, end) in p.QUOTES.items():
        text = _source_text(relative)
        first = text.index(start)
        assert first == 0 or text[first - 1] == "\n", quote_id
        stop = len(text) if end is None else text.index("\n" + end, first) + 1
        expected = text[first:stop].rstrip("\n")
        quote = p.quote_block(quote_id, repository_root=ROOT)
        assert quote == expected, quote_id
        assert quote.startswith(start) and quote != "", quote_id
        assert "\r" not in quote, quote_id


def test_a_changed_source_changes_the_quote() -> None:
    relative, start, end = p.QUOTES["CR37-W2"]
    text = _source_text(relative)
    committed = p.slice_quote(text, start, end)
    inside = text.index(start) + len(start) + 3
    changed = text[:inside] + ("X" if text[inside] != "X" else "Y") + text[inside + 1 :]
    assert changed != text
    assert p.slice_quote(changed, start, end) != committed
    with pytest.raises(p.QuoteMarkerError):
        p.slice_quote(text.replace(start, "### removed:", 1), start, end)
    with pytest.raises(p.QuoteMarkerError):
        p.slice_quote(text + "\n" + start + " again\n", start, end)
    with pytest.raises(p.QuoteMarkerError):
        p.slice_quote(text.replace(end, "### removed:", 1), start, end)
    with pytest.raises(p.QuoteMarkerError):
        p.slice_quote(text + "\n" + end + " again\n", start, end)


def test_the_quote_table_covers_the_weaknesses_and_the_carried_items() -> None:
    assert tuple(p.SECTION_QUOTES) == EXPECTED_SECTIONS
    assert p.SECTION_QUOTES == {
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
    used = {quote_id for ids in p.SECTION_QUOTES.values() for quote_id in ids}
    assert used == set(p.QUOTES)
    assert "**Developer (verbatim):**" in p.quote_block("E4", repository_root=ROOT)
    failures = p.quote_block("KNOWN-FAILURES", repository_root=ROOT).split("\n")
    assert sum(1 for line in failures if line.startswith("- `")) == 11
    for quote_id, (relative, start, end) in p.QUOTES.items():
        assert p.P37_DIR == ".planning/phases/37-fixture-end-to-end-package"
        assert (SOURCE_DIR / relative).is_file(), quote_id
        for name in (relative, start, end or ""):
            assert "MILESTONE-AUDIT" not in name.upper(), quote_id
    assert p.AUDIT_ID_MAP["G2"] == "CR37-W2" and p.AUDIT_ID_MAP["G7"] == "CR37-W3"
    module = Path(p.__file__).resolve()
    assert imports.import_problems(module, repository_root=ROOT, strict=False) == []


def test_the_exactly_once_requirement_is_load_bearing(monkeypatch) -> None:
    relative, _, end = p.QUOTES["CR37-W2"]
    text = _source_text(relative)
    with pytest.raises(p.QuoteMarkerError):
        p.slice_quote(text, "### CR37-W", end)
    real = p._matching

    def first_only(lines: list[str], marker: str, first: int = 0) -> list[int]:
        return real(lines, marker, first)[:1]

    monkeypatch.setattr(p, "_matching", first_only)
    assert p.slice_quote(text, "### CR37-W", end).startswith("### CR37-W1:")
    monkeypatch.undo()
    with pytest.raises(p.QuoteMarkerError):
        p.slice_quote(text, "### CR37-W", end)
