"""Structural tests for the Phase 21 contracts decision record (CONTRACT-04, D21-13).

`21-DECISION-RECORD.md` proposes seven items -- the EMS commit pin, the fixture source marker,
the volatile-field allowlist, the golden and ignored package locations with their sweep coverage,
the frozen Wave 2D `contracts/` bundle reference, origin/main reuse for the contracts, and the
canonical JSON form -- and defaults none of them (D21-13). A `mitigate` threat-row citing "the
record proposes and chooses nothing" is not a mitigation unless something enforces it (CLAUDE.md
§ Threat models). This module is that enforcing check: `_parse_items` parses the record and the
tests below assert every item carries at least two alternatives, measured facts each naming their
source, exactly one agent-labelled recommendation naming one of its own alternatives, and a ruling
section that points only at `21-CHECKPOINT-CONTRACTS-REVIEW.md` -- never a recorded ruling.

Reproduction:
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_decision_record.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final, NamedTuple

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "21-contracts-the-contracts-review-gate"
    / "21-DECISION-RECORD.md"
)


class DecisionItem(NamedTuple):
    """One parsed `## D<n> — <title>` section of the decision record."""

    id: str
    title: str
    block: str
    alternatives: dict[str, str]
    facts: tuple[str, ...]
    recommendations: tuple[str, ...]
    ruling_body: str
    extra: dict[str, str]


_ITEM_HEADER: Final[re.Pattern[str]] = re.compile(r"^## (D[1-9]) — (.+)$", re.MULTILINE)
_SUBHEADING: Final[re.Pattern[str]] = re.compile(r"^### (.+)$", re.MULTILINE)
_ALT_LINE: Final[re.Pattern[str]] = re.compile(r"^- \*\*(A\d+):\*\*\s*(.+)$", re.MULTILINE)
_RECOMMENDATION_LINE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Recommended alternative:\*\*.*$", re.MULTILINE
)
_RECOMMENDATION_ID: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Recommended alternative:\*\*\s*(A\d+)\b"
)
_FACT_LINE: Final[re.Pattern[str]] = re.compile(r"^- .+$", re.MULTILINE)
# Anchored ($) form -- used per single already-extracted fact line, never against a multi-line
# subsection (an unanchored `$` there would only ever match the true end of the whole span).
_FACT_SOURCE_TAG: Final[re.Pattern[str]] = re.compile(r"\[(?:measured|cited): [^\]]+\]\s*$")
# Unanchored form -- used to strip exactly one source tag out of a multi-line subsection when
# building an injected negative-control variant.
_FACT_SOURCE_TAG_ANY: Final[re.Pattern[str]] = re.compile(r"\s*\[(?:measured|cited): [^\]]+\]")


def _subsection_spans(block: str) -> dict[str, tuple[int, int]]:
    """Maps each `### <heading>` in `block` to its content span (start, end), both offsets
    relative to `block` -- the text between that heading line and the next `###` heading, or the
    end of `block` if there is none."""
    matches = list(_SUBHEADING.finditer(block))
    spans: dict[str, tuple[int, int]] = {}
    for index, match in enumerate(matches):
        heading = match.group(1).strip()
        start = match.end() + 1 if match.end() < len(block) else match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(block)
        spans[heading] = (start, end)
    return spans


def _parse_items(text: str) -> tuple[DecisionItem, ...]:
    """A pure parser: every `## D<n> — <title>` section in `text`, decomposed into its
    alternatives, measured facts, agent-recommendation line(s) and ruling body. Reads nothing,
    writes nothing -- `text` is the whole input and the only input."""
    headers = list(_ITEM_HEADER.finditer(text))
    items: list[DecisionItem] = []
    for index, header in enumerate(headers):
        item_id = header.group(1)
        title = header.group(2).strip()
        start = header.end() + 1 if header.end() < len(text) else header.end()
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        block = text[start:end]
        spans = _subsection_spans(block)

        def _content(
            name: str, _block: str = block, _spans: dict[str, tuple[int, int]] = spans
        ) -> str:
            span = _spans.get(name)
            return _block[span[0] : span[1]] if span else ""

        alternatives = {
            match.group(1): match.group(2).strip()
            for match in _ALT_LINE.finditer(_content("Alternatives"))
        }
        facts = tuple(line.strip() for line in _FACT_LINE.findall(_content("Measured facts")))
        recommendations = tuple(line.strip() for line in _RECOMMENDATION_LINE.findall(block))
        ruling_body = _content("Ruling").strip()
        extra = {
            heading: block[span[0] : span[1]]
            for heading, span in spans.items()
            if heading not in ("Alternatives", "Measured facts", "Agent recommendation", "Ruling")
        }
        items.append(
            DecisionItem(
                id=item_id,
                title=title,
                block=block,
                alternatives=alternatives,
                facts=facts,
                recommendations=recommendations,
                ruling_body=ruling_body,
                extra=extra,
            )
        )
    return tuple(items)


def _record_text() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _items() -> tuple[DecisionItem, ...]:
    return _parse_items(_record_text())


def _count_problems(item: DecisionItem) -> list[str]:
    problems = []
    if len(item.alternatives) < 2:
        problems.append(f"{item.id}: fewer than two alternatives ({len(item.alternatives)})")
    if len(item.recommendations) != 1:
        problems.append(
            f"{item.id}: {len(item.recommendations)} recommendation line(s), want exactly 1"
        )
    return problems


def _recommendation_alternative_problems(item: DecisionItem) -> list[str]:
    problems = []
    for line in item.recommendations:
        match = _RECOMMENDATION_ID.match(line)
        if match is None:
            problems.append(f"{item.id}: recommendation line names no alternative id: {line!r}")
            continue
        if match.group(1) not in item.alternatives:
            problems.append(
                f"{item.id}: recommendation names {match.group(1)!r}, "
                f"not one of {sorted(item.alternatives)!r}"
            )
    return problems


def _fact_source_problems(item: DecisionItem) -> list[str]:
    problems = []
    if not item.facts:
        problems.append(f"{item.id}: no measured facts")
    for fact in item.facts:
        if not _FACT_SOURCE_TAG.search(fact):
            problems.append(f"{item.id}: fact carries no source tag: {fact!r}")
    return problems


def _ruling_problems(item: DecisionItem) -> list[str]:
    expected = f"Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § {item.id}. Not recorded here."
    if item.ruling_body != expected:
        return [f"{item.id}: ruling body {item.ruling_body!r} != {expected!r}"]
    return []


def _item_problems(item: DecisionItem) -> list[str]:
    return (
        _count_problems(item)
        + _recommendation_alternative_problems(item)
        + _fact_source_problems(item)
        + _ruling_problems(item)
    )


def test_every_item_lists_at_least_two_alternatives_and_exactly_one_agent_recommendation() -> None:
    problems = [problem for item in _items() for problem in _count_problems(item)]
    assert problems == []


def test_every_recommendation_names_one_of_its_listed_alternatives() -> None:
    problems = [
        problem for item in _items() for problem in _recommendation_alternative_problems(item)
    ]
    assert problems == []


def test_every_measured_fact_names_its_source() -> None:
    problems = [problem for item in _items() for problem in _fact_source_problems(item)]
    assert problems == []


def test_no_item_records_a_ruling_and_each_points_at_the_checkpoint_record() -> None:
    problems = [problem for item in _items() for problem in _ruling_problems(item)]
    assert problems == []


def _item_block_span(text: str, item_id: str) -> tuple[int, int]:
    headers = list(_ITEM_HEADER.finditer(text))
    for index, header in enumerate(headers):
        if header.group(1) != item_id:
            continue
        start = header.end() + 1 if header.end() < len(text) else header.end()
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        return start, end
    raise AssertionError(f"{item_id} heading not found")


def _inject_d1_variant(text: str, variant: str) -> str:
    """Returns `text` with exactly one structural defect injected into D1's own section --
    never any other item's -- so `test_the_structural_check_fires_on_a_defaulted_item` can prove
    each check actually rejects the shape it claims to reject."""
    item_start, item_end = _item_block_span(text, "D1")
    block = text[item_start:item_end]
    spans = _subsection_spans(block)

    def _abs(name: str) -> tuple[int, int]:
        span = spans[name]
        return item_start + span[0], item_start + span[1]

    if variant == "recommendation_line_removed":
        sub_start, sub_end = _abs("Agent recommendation")
        content = _RECOMMENDATION_LINE.sub("", text[sub_start:sub_end], count=1)
        return text[:sub_start] + content + text[sub_end:]

    if variant == "second_recommendation_line_added":
        sub_start, sub_end = _abs("Agent recommendation")
        content = text[sub_start:sub_end]
        match = _RECOMMENDATION_LINE.search(content)
        assert match is not None
        duplicate = match.group(0)
        content = content[: match.end()] + "\n" + duplicate + content[match.end() :]
        return text[:sub_start] + content + text[sub_end:]

    if variant == "alternatives_reduced_to_one":
        sub_start, sub_end = _abs("Alternatives")
        content = re.sub(
            r"^- \*\*A2:\*\*.*\n?", "", text[sub_start:sub_end], count=1, flags=re.MULTILINE
        )
        return text[:sub_start] + content + text[sub_end:]

    if variant == "facts_removed":
        sub_start, sub_end = _abs("Measured facts")
        content = re.sub(r"^- .*\n?", "", text[sub_start:sub_end], flags=re.MULTILINE)
        return text[:sub_start] + content + text[sub_end:]

    if variant == "fact_with_no_source_tag":
        sub_start, sub_end = _abs("Measured facts")
        content = _FACT_SOURCE_TAG_ANY.sub("", text[sub_start:sub_end], count=1)
        return text[:sub_start] + content + text[sub_end:]

    if variant == "recommendation_naming_A9":
        sub_start, sub_end = _abs("Agent recommendation")
        content = re.sub(
            r"(\*\*Recommended alternative:\*\*\s*)A1\b",
            r"\1A9",
            text[sub_start:sub_end],
            count=1,
        )
        return text[:sub_start] + content + text[sub_end:]

    if variant == "ruling_body_replaced":
        sub_start, sub_end = _abs("Ruling")
        return text[:sub_start] + "Approved.\n" + text[sub_end:]

    raise AssertionError(f"unknown variant: {variant}")


@pytest.mark.parametrize(
    "variant",
    [
        "recommendation_line_removed",
        "second_recommendation_line_added",
        "alternatives_reduced_to_one",
        "facts_removed",
        "fact_with_no_source_tag",
        "recommendation_naming_A9",
        "ruling_body_replaced",
    ],
)
def test_the_structural_check_fires_on_a_defaulted_item(variant: str) -> None:
    injected = _inject_d1_variant(_record_text(), variant)
    items_by_id = {item.id: item for item in _parse_items(injected)}
    assert _item_problems(items_by_id["D1"]) != []


def test_the_ems_pin_item_proposes_a_full_forty_hex_commit_and_no_working_tree_state() -> None:
    items_by_id = {item.id: item for item in _items()}
    d1 = items_by_id["D1"]
    spans = _subsection_spans(d1.block)
    rec_start, rec_end = spans["Agent recommendation"]
    recommendation_text = d1.block[rec_start:rec_end]
    assert re.search(r"[0-9a-f]{40}", recommendation_text) is not None
    dirty_facts = [
        fact
        for fact in d1.facts
        if re.search(r"dirty", fact, re.IGNORECASE) and re.search(r"\d+", fact)
    ]
    assert dirty_facts, f"no dirty-path fact carrying an integer found in {d1.facts!r}"
    assert "**Excluded, not offered:**" in d1.block
    for alternative_text in d1.alternatives.values():
        lowered = alternative_text.lower()
        assert "working tree" not in lowered
        assert "working-tree" not in lowered
        assert "candidate" not in lowered


def test_the_canonical_json_item_names_both_in_repository_serializers() -> None:
    items_by_id = {item.id: item for item in _items()}
    d7 = items_by_id["D7"]
    assert "aa4_run_record_sink" in d7.block
    assert "serialize_record" in d7.block
    assert "demo1a_reconciliation" in d7.block
    assert "write_record" in d7.block
