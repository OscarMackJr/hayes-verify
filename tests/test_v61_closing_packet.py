"""Phase 51 packet tests (51-05): the Phase 46 primitives by import, the FIG grammar and the
packet sweeps, each with an in-memory disarm leg (HGATE-01, D46-07, D46-10, research A5).

No test writes the packet and none states a developer ruling. Every planted text below is a
synthetic test input held in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v61_closing_packet.py
"""

from __future__ import annotations

import functools
from typing import Final

import pytest
import v6_closing_gate as g46
import v6_closing_packet as packet46
import v61_closing_gate as g
import v61_closing_packet as p

EMPTY_REFERENCES: Final[packet46.References] = packet46.References(
    frozenset(), frozenset(), frozenset()
)

# ---------------------------------------------------------------------------------------------
# 51-05 Task 1: the primitives by import, the FIG grammar and the packet sweeps
# ---------------------------------------------------------------------------------------------

EXPECTED_IMPORTED: Final[tuple[str, ...]] = (
    "slice_quote",
    "find_quote_blocks",
    "scannable_text",
    "assessment_problems",
    "ruling_text_problems",
    "unmeasured_number_problems",
    "blob_at",
    "earliest_commit_holding",
)
EXPECTED_COPY_ADAPTED: Final[tuple[str, ...]] = (
    "quote_block",
    "block_problems",
    "opening_claude_text",
)
# The eleven primitives research A5 names.
RESEARCH_PRIMITIVES: Final[frozenset[str]] = frozenset(
    {
        "slice_quote",
        "quote_block",
        "find_quote_blocks",
        "scannable_text",
        "block_problems",
        "assessment_problems",
        "ruling_text_problems",
        "unmeasured_number_problems",
        "opening_claude_text",
        "blob_at",
        "earliest_commit_holding",
    }
)
PROBE_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/51-RULINGS-EXECUTE.md"
PROBE_START: Final[str] = "## R51-06, header"

GOOD_FIG: Final[str] = (
    "FIG shard_3_seconds = 3074.73 | source: tests/suite_shards.json@abcdef1234 "
    "| command: ./.venv/Scripts/python.exe -m json.tool tests/suite_shards.json"
)
NO_COMMAND_FIG: Final[str] = GOOD_FIG.split(" | command: ")[0]

# sweep flag -> (a synthetic plant that only this sweep reports, the exact problems it gives).
SWEEP_PLANTS: Final[dict[str, tuple[str, list[str]]]] = {
    "FIG_ARMED": (
        "FIG mode = open | source: tests/x.py@abcdef1",
        ["fig: line 1: FIG line without a command"],
    ),
    "BLOCKS_ARMED": (
        "**End of quote Q-A.**",
        ["blocks: end marker outside a block: **End of quote Q-A.**"],
    ),
    "NUMBERS_ARMED": (
        "The service has 12 modes.",
        ["numbers: line 1: unmeasured number: The service has 12 modes."],
    ),
    "NO_RULING_ARMED": (
        "The developer accepted the item.",
        ["no-ruling: ruling claim: The developer accepted"],
    ),
    "ASSESSMENT_ARMED": ("This is harmless.", ["assessment: assessment word: harmless"]),
    "PREFERENCE_ARMED": ("A third way is preferred.", ["preference: preference: prefer"]),
    "CONCLUSION_ARMED": (
        "Here we conclude it.",
        ["conclusion: agent conclusion: we conclude"],
    ),
    "AUTHORIZING_ARMED": ("It may proceed.", ["authorizing: term present: may proceed"]),
    "BARE_WORD_ARMED": (
        "It is " + "sup" + "ported.",
        ["bare-word: bare word: " + "sup" + "ported"],
    ),
}


@functools.cache
def _claude() -> str:
    return p.opening_claude_text()


def _problems(text: str) -> list[str]:
    return p.packet_problems(text, known=EMPTY_REFERENCES, claude_text=_claude())


def _ruling_parts(text: str) -> list[str]:
    scannable = p.scannable_text(text)
    return sorted(
        p.authorizing_problems(scannable)
        + p.no_ruling_problems(scannable, _claude())
        + p.preference_problems(scannable)
        + p.conclusion_problems(scannable)
    )


def test_the_packet_primitives_are_imported_not_copied() -> None:
    assert p.IMPORTED_PRIMITIVES == EXPECTED_IMPORTED
    assert tuple(p.COPY_ADAPTED) == EXPECTED_COPY_ADAPTED
    assert set(EXPECTED_IMPORTED) | set(EXPECTED_COPY_ADAPTED) == RESEARCH_PRIMITIVES
    assert not set(EXPECTED_IMPORTED) & set(EXPECTED_COPY_ADAPTED)
    for name in EXPECTED_IMPORTED:
        assert getattr(p, name) is getattr(packet46, name), name
    for name in EXPECTED_COPY_ADAPTED:
        assert callable(getattr(p, name)), name
        assert getattr(p, name) is not getattr(packet46, name), name
        assert p.COPY_ADAPTED[name], name

    # The reasons hold: Phase 46 evaluates at its own K and reads its own opening commit.
    assert packet46.evaluation_commit(p.REPO_ROOT) is not None
    assert g46.OPENING_COMMIT != g.OPENING_COMMIT
    assert p.opening_claude_text() == p.blob_at(p.REPO_ROOT, g.OPENING_COMMIT, "CLAUDE.md").decode(
        "utf-8"
    )
    with pytest.raises(packet46.QuoteMarkerError):
        packet46.quote_block(
            "Q51-PROBE", PROBE_PATH, PROBE_START, packet46.ONE_LINE,
            repository_root=p.REPO_ROOT,
        )
    table = {"Q51-PROBE": (PROBE_PATH, PROBE_START, packet46.ONE_LINE)}
    lines = p.quote_block("Q51-PROBE", PROBE_PATH, PROBE_START, packet46.ONE_LINE)
    assert p.block_problems("\n".join(lines), quotes=table) == []
    tampered = [lines[0], lines[1] + " (changed)", *lines[2:]]
    assert p.block_problems("\n".join(tampered), quotes=table) == [
        "quote Q51-PROBE: body differs from its source at cited commit",
        "quote Q51-PROBE: body differs from its source at HEAD",
    ]
    assert p.block_problems("\n".join(lines), quotes={}) == [
        "quote Q51-PROBE: not in the quote table"
    ]

    # The four ruling parts are the imported whole, problem for problem.
    texts = [plant for plant, _ in SWEEP_PLANTS.values()]
    for text in [*texts, "\n".join(texts), p.PACKET_OPENING]:
        assert _ruling_parts(text) == sorted(packet46.ruling_text_problems(text, _claude())), text


def test_a_figure_without_a_command_is_a_problem() -> None:
    assert p.fig_problems(GOOD_FIG) == []
    assert p.fig_lines(GOOD_FIG) == [
        p.Fig(
            1, "shard_3_seconds", "3074.73", "tests/suite_shards.json", "abcdef1234",
            "./.venv/Scripts/python.exe -m json.tool tests/suite_shards.json",
        )
    ]
    assert p.fig_problems(NO_COMMAND_FIG) == ["line 1: FIG line without a command"]
    assert p.fig_problems(NO_COMMAND_FIG + " | command: ") == [
        "line 1: FIG line without a command"
    ]
    assert p.fig_problems("FIG mode = open | command: git show") == [
        "line 1: FIG line without a source"
    ]
    assert p.fig_problems("FIG mode = open | source: tests/x.py | command: git show") == [
        "line 1: FIG source is not <path>@<blob or commit>"
    ]
    assert p.fig_problems(GOOD_FIG.replace("= 3074.73 |", "= 3074.73 s |")) == [
        "line 1: FIG value is not a single token: '3074.73 s'"
    ]
    assert p.fig_problems(GOOD_FIG + "\n" + GOOD_FIG) == [
        "line 2: duplicate FIG name shard_3_seconds"
    ]
    phase46_form = (
        "- FIG mode: open | source: tests/x.py@abcdef1234 | locate: py:X | command: git show"
    )
    assert p.fig_problems(phase46_form) == [
        "line 1: a Phase 46 FIG line is not the v6.1 grammar"
    ]
    assert p.fig_lines(NO_COMMAND_FIG) == []
    assert "fig: line 1: FIG line without a command" in _problems(NO_COMMAND_FIG)


def test_a_number_outside_a_fig_line_is_a_problem() -> None:
    assert _problems(p.PACKET_OPENING + "\n\n" + GOOD_FIG) == []
    prose = "Shard three took 3074.73 seconds."
    assert _problems(p.PACKET_OPENING + "\n\n" + prose) == [
        f"numbers: line 3: unmeasured number: {prose}"
    ]
    # A FIG line that is not well formed hides nothing from the number sweep.
    assert p.number_problems(NO_COMMAND_FIG, EMPTY_REFERENCES) == [
        f"line 1: unmeasured number: {NO_COMMAND_FIG}"
    ]
    # A quote block's body is excluded by scannable_text, as in Phase 46; line numbers count
    # the scannable text, so the body line is not counted.
    quoted = "\n".join(packet46.quote_lines("Q51-N", PROBE_PATH, "a" * 40, 1, prose))
    assert p.number_problems(quoted, EMPTY_REFERENCES) == []
    assert p.number_problems(quoted + "\n" + prose, EMPTY_REFERENCES) == [
        f"line 3: unmeasured number: {prose}"
    ]
    # The real references at HEAD are what packet_problems reads by default.
    assert p.packet_problems(p.PACKET_OPENING) == []


def test_each_packet_sweep_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    assert tuple(SWEEP_PLANTS) == p.SWEEP_FLAGS
    assert _problems(p.PACKET_OPENING) == []
    for flag, (plant, expected) in SWEEP_PLANTS.items():
        assert getattr(p, flag) is True, flag
        assert _problems(plant) == expected, flag
        monkeypatch.setattr(p, flag, False)
        assert _problems(plant) == [], flag
        monkeypatch.undo()
        assert _problems(plant) == expected, flag
