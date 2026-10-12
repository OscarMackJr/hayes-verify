"""D38-16 / D38-14 quote table tests (38-06): each quote is a verbatim slice of a committed Phase 37
record, between heading markers that each occur exactly once.

Nothing here edits a source record or states a developer ruling.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_packet.py
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import demo3_run_request_imports as imports
import demo3_run_request_packet as p
import pytest
import test_demo3_run_request_gate as gate_tests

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


# ---------------------------------------------------------------------------------------------
# The review packet (38-07)
# ---------------------------------------------------------------------------------------------


def _committed() -> str:
    return p.g.PACKET_PATH.read_bytes().decode("utf-8")


def _rendered() -> str:
    return p.render_review_packet(repository_root=ROOT)


def _request() -> dict:
    return json.loads((ROOT / "docs/demo3/RUN_AUTHORIZATION_REQUEST.json").read_bytes())


def _run_cell(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _run_rows(section: str) -> dict[str, list[str]]:
    rows: dict[str, list[str]] = {}
    for line in section.split("\n"):
        if not line.startswith("| ") or line.startswith(("| Field |", "| ---")):
            continue
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        rows[cells[0]] = cells[1:]
    return rows


def _outside_lines(text: str, heading: str) -> list[str]:
    return p.text_without_quotes(p.packet_section(text, heading)).split("\n")


def test_review_packet_is_the_renderers_output() -> None:
    committed, rendered = _committed(), _rendered()
    assert committed == rendered
    assert "\r" not in committed
    assert committed.endswith("\n") and not committed.endswith("\n\n")
    assert p.packet_problems(committed, rendered) == []
    lines = committed.split("\n")
    lines[10] += "X"
    reported = p.packet_problems("\n".join(lines), rendered)
    assert len(reported) == 1 and reported[0].startswith("line 11:")
    assert all(heading in committed.split("\n") for heading in p.SECTION_HEADINGS)


def test_the_packet_shows_the_questions_exactly_as_they_will_be_asked() -> None:
    g = p.g
    assert gate_tests.EXPECTED_QUESTIONS == g.QUESTIONS
    committed = _committed()
    section = p.packet_section(committed, p.HEADING_QUESTIONS)
    assert re.findall(r"(?m)^### (Call \d)$", section) == list(p.CALL_NAMES)
    for number, call in enumerate(g.ASK_CALLS, start=1):
        sub = p.packet_section(section, f"### Call {number}")
        assert re.findall(r"(?m)^#### (\w+)$", sub) == list(call)
        for item in call:
            block = p.packet_section(sub, f"#### {item}").split("\n")
            assert f"- Header: {g.ITEM_HEADERS[item]}" in block
            assert f"- Question: {g.QUESTIONS[item]}" in block
            assert f"- Question: {gate_tests.EXPECTED_QUESTIONS[item]}" in block
            for label in g.OFFERED_OPTIONS[item]:
                assert f"  - `{label}`: {g.OPTION_DESCRIPTIONS[item][label]}" in block
    for item in g.ITEM_IDS:
        body = p.packet_section(committed, p.item_heading(item)).rstrip("\n")
        assert body.endswith(p.QUESTION_LABEL + "\n" + g.QUESTIONS[item])
    owner = g.QUESTIONS["OWNER"]
    altered = committed.replace(owner, owner + " x")
    shown = p.packet_section(altered, p.HEADING_QUESTIONS).split("\n")
    assert f"- Question: {owner}" not in shown


def test_the_packet_shows_both_runs_with_the_same_rows() -> None:
    runs = {run["run_id"]: run for run in _request()["candidate_runs"]}
    assert len(p.builder.RUN_KEYS) == 13
    for text in (_committed(), _rendered()):
        rows = _run_rows(p.packet_section(text, p.item_heading("REQUEST")))
        assert list(rows) == list(p.builder.RUN_KEYS)
        for key, cells in rows.items():
            assert len(cells) == 2, key
            assert cells == [_run_cell(runs["RUN_A"][key]), _run_cell(runs["RUN_B"][key])], key
        for key in (
            "fixture_evaluable_count",
            "fixture_evaluable_basis",
            "fixture_evaluable_statement",
        ):
            assert rows[key][0] == rows[key][1], key


def test_the_packet_embeds_the_draft_unchanged_and_marked_not_adopted() -> None:
    committed = _committed()
    file_bytes = (ROOT / p.draft.DRAFT_RELATIVE_PATH).read_bytes()
    file_text = file_bytes.decode("utf-8")
    assert file_text.endswith("\n") and not file_text.endswith("\n\n")
    section = p.packet_section(committed, p.item_heading("SCOPE"))
    blocks = [block for block in p.find_quote_blocks(section) if block[0] == "DRAFT"]
    assert len(blocks) == 1
    embedded = p.unquote(blocks[0][2])
    assert embedded + "\n" == file_text
    assert p.draft.NOT_ADOPTED_MARK in embedded
    assert p.draft.DRAFT_BANNER in embedded.split("\n")
    assert p.draft.DRAFT_RELATIVE_PATH in section
    assert hashlib.sha256(file_bytes).hexdigest() in section
    changed = committed.replace("Would permit, exactly once.", "Would permit, twice.", 1)
    assert changed != committed
    assert p.packet_quote_problems(changed, repository_root=ROOT) != []


def test_the_packet_discloses_the_scope_option_shape_and_the_carried_warning_count() -> None:
    g = p.g
    committed = _committed()
    scope = p.packet_section(committed, p.item_heading("SCOPE")).split("\n")
    marker_at = next(i for i, line in enumerate(scope) if "(quote DRAFT)" in line)
    assert p.SCOPE_OTHER_LINE in _outside_lines(committed, p.item_heading("SCOPE"))
    assert scope.index(p.SCOPE_OTHER_LINE) < marker_at
    assert all("edits" not in label.lower() for label in g.OFFERED_OPTIONS["SCOPE"])
    assert "under Other" in g.QUESTIONS["SCOPE"]
    warnings_heading = p.item_heading("CARRIED_WARNINGS")
    assert p.WARNINGS_CARRIED_LINE in _outside_lines(committed, warnings_heading)
    review = (ROOT / p.REVIEW_PATH).read_bytes().decode("utf-8")
    headings = re.findall(r"(?m)^### (CR37-W\d+):", review)
    others = [name for name in headings if name != "CR37-W7"]
    assert len(headings) == 8 and len(others) == 7
    question = g.QUESTIONS["CARRIED_WARNINGS"]
    named = question.split("names only the seven others:")[1].split(". ")[0]
    named_ids = re.findall(r"CR37-W\d+", named)
    assert sorted(named_ids) == sorted(others) and "CR37-W7" not in named_ids
    for constant in (p.SCOPE_OTHER_LINE, p.WARNINGS_CARRIED_LINE):
        assert g.AGENT_CONCLUSION_PATTERN.search(constant) is None
        assert g.PREFERENCE_RE.search(constant) is None
        assert "(Recommended)" not in constant
    no_scope = committed.replace(p.SCOPE_OTHER_LINE + "\n", "", 1)
    assert p.SCOPE_OTHER_LINE not in _outside_lines(no_scope, p.item_heading("SCOPE"))
    no_warnings = committed.replace(p.WARNINGS_CARRIED_LINE + "\n", "", 1)
    assert p.WARNINGS_CARRIED_LINE not in _outside_lines(no_warnings, warnings_heading)


def test_every_quote_block_in_the_packet_equals_its_source() -> None:
    committed = _committed()
    assert p.packet_quote_problems(committed, repository_root=ROOT) == []
    begin = re.findall(
        r"(?m)^\*\*Quoted verbatim from .+ \(quote ([A-Za-z0-9_-]+)\):\*\*$", committed
    )
    end = re.findall(r"(?m)^\*\*End of quote ([A-Za-z0-9_-]+)\.\*\*$", committed)
    wanted = {quote_id for ids in p.SECTION_QUOTES.values() for quote_id in ids} | {"DRAFT"}
    assert begin == end and set(begin) == wanted
    for quote_id, path, lines in p.find_quote_blocks(committed):
        if quote_id == "DRAFT":
            continue
        assert path == f"{p.P37_DIR}/{p.QUOTES[quote_id][0]}"
        assert p.unquote(lines) == p.quote_block(quote_id, repository_root=ROOT)
    for key, ids in p.SECTION_QUOTES.items():
        section = p.packet_section(committed, p.quote_heading(key))
        assert tuple(i for i, _, _ in p.find_quote_blocks(section)) == ids
    lines = committed.split("\n")
    first = next(i for i, line in enumerate(lines) if line.startswith("> "))
    lines[first] += " planted"
    assert p.packet_quote_problems("\n".join(lines), repository_root=ROOT) != []
    unclosed = committed.replace("**End of quote CR37-W2.**", "", 1)
    assert p.packet_quote_problems(unclosed, repository_root=ROOT) != []
