"""Phase 55 packet tests (55-04): the v6.1 packet primitives by import, the Q11 figures computed
from code two ways, and the packet sweeps, each with an in-memory disarm leg (KGATE-01, Q11).

No test writes the packet and none states a developer ruling. Every planted text below is a
synthetic test input held in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v62_closing_packet.py
"""

from __future__ import annotations

import functools
import importlib
import subprocess
from pathlib import Path
from typing import Final

import pytest
import v6_closing_packet as packet46
import v61_closing_packet as p61
import v62_closing_gate as g
import v62_closing_packet as p

EMPTY_REFERENCES: Final[packet46.References] = packet46.References(
    frozenset(), frozenset(), frozenset()
)

# ---------------------------------------------------------------------------------------------
# 55-04 Task 1: the primitives by import, the Q11 code figures and the packet sweeps
# ---------------------------------------------------------------------------------------------

EXPECTED_FROM_V61: Final[tuple[str, ...]] = (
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
)
EXPECTED_FROM_V60: Final[tuple[str, ...]] = (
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
EXPECTED_COPY_ADAPTED: Final[tuple[str, ...]] = (
    "number_problems",
    "no_ruling_problems",
    "pinned_form_lines",
    "blank_pinned_forms",
    "packet_problems",
    "references",
)
OPENING_COMMIT_SHORT: Final[str] = "1e84ed5e89"

# Q11 / ROADMAP SC2: the value each code figure carries.
CODE_TOKENS: Final[dict[str, str]] = {
    "seal_finding_code_count": "14",
    "seal_has_terminal_package_content_mismatch": "True",
    "exit_codes": "0,30,31,32,33,34,35,36",
    "exit_code_count": "8",
}
FIG_PATHS: Final[dict[str, str]] = {
    "seal_finding_code_count": p.TERMINAL_RELATIVE_PATH,
    "seal_has_terminal_package_content_mismatch": p.TERMINAL_RELATIVE_PATH,
    "exit_codes": p.ENTRY_RELATIVE_PATH,
    "exit_code_count": p.ENTRY_RELATIVE_PATH,
}
PYTHON_C_PREFIX: Final[str] = './.venv/Scripts/python.exe -c "'

GOOD_FIG: Final[str] = (
    "FIG shard_3_seconds = 3074.73 | source: tests/suite_shards.json@abcdef1234 "
    "| command: ./.venv/Scripts/python.exe -m json.tool tests/suite_shards.json"
)
NO_COMMAND_FIG: Final[str] = GOOD_FIG.split(" | command: ")[0]
PROSE_NUMBER: Final[str] = "The review found 41 findings."
QUOTE_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/55-RULINGS-PLAN.md"

# sweep flag -> (a synthetic plant that only this sweep reports, the exact problems it gives).
# The four code figure lines follow every plant, so the code sweep reports only its own plant.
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
    "CODE_FIGURES_ARMED": (
        "The figures follow.",
        [
            (
                "code: code figure seal_finding_code_count: the packet holds 1 line(s) for it, "
                "not exactly the line computed from HEAD"
            )
        ],
    ),
}


@functools.cache
def _claude() -> str:
    return p.opening_claude_text()


@functools.cache
def _code_lines() -> tuple[str, ...]:
    return tuple(p.code_figure_lines("HEAD"))


def _with_code(text: str, lines: tuple[str, ...] | list[str] | None = None) -> str:
    return "\n".join([text, "", *(_code_lines() if lines is None else lines)])


def _seal_count_13() -> list[str]:
    lines = list(_code_lines())
    assert len(lines) == 4 and lines[0].startswith("FIG seal_finding_code_count = 14 |")
    lines[0] = lines[0].replace(" = 14 |", " = 13 |", 1)
    return lines


def _problems(text: str) -> list[str]:
    return p.packet_problems(text, known=EMPTY_REFERENCES, claude_text=_claude())


def _git_text(*args: str) -> str:
    done = subprocess.run(
        ["git", *args], cwd=p.REPO_ROOT, capture_output=True, check=True
    )
    return done.stdout.decode("utf-8").strip()


def test_the_packet_primitives_are_imported_not_copied() -> None:
    for name in EXPECTED_FROM_V61 + EXPECTED_FROM_V60:
        assert name in p.IMPORTED_PRIMITIVES, name
    for name in EXPECTED_COPY_ADAPTED:
        assert name in p.COPY_ADAPTED, name
    assert len(set(p.IMPORTED_PRIMITIVES)) == len(p.IMPORTED_PRIMITIVES)
    assert not set(p.IMPORTED_PRIMITIVES) & set(p.COPY_ADAPTED)
    for name in EXPECTED_FROM_V61:
        assert getattr(p, name) is getattr(p61, name), name
    for name in EXPECTED_FROM_V60:
        assert getattr(p, name) is getattr(packet46, name), name
    for name in p.IMPORTED_PRIMITIVES:
        obj = getattr(p, name)
        assert obj is getattr(p61, name, None) or obj is getattr(packet46, name, None), name
    for name, reason in p.COPY_ADAPTED.items():
        assert callable(getattr(p, name)), name
        assert getattr(p, name) is not getattr(p61, name, None), name
        assert getattr(p, name) is not getattr(packet46, name, None), name
        assert isinstance(reason, str) and reason.strip(), name

    # The reasons hold: the no-ruling sweep reads CLAUDE.md at the v6.1 opening commit, which is
    # also the v6.2 SC5 base; v6.1's pinned forms are v6.1's items, not these.
    assert g.OPENING_COMMIT.startswith(OPENING_COMMIT_SHORT)
    assert p.opening_claude_text() == p.blob_at(p.REPO_ROOT, g.OPENING_COMMIT, "CLAUDE.md").decode(
        "utf-8"
    )
    for item in g.ITEM_IDS:
        assert p.SECTION_HEADING_PREFIX + item in p.pinned_form_lines(), item
        assert g.QUESTIONS[item] in p.pinned_form_lines(), item
        assert p.SECTION_HEADING_PREFIX + item not in p61.pinned_form_lines(), item
    assert p.packet_problems is not p61.packet_problems
    assert p.SWEEP_FLAGS[: len(p61.SWEEP_FLAGS)] == p61.SWEEP_FLAGS


def test_the_seal_and_exit_figures_equal_the_code_two_ways() -> None:
    # T-1-28: the import route must analyse this repository's src, never a sibling worktree.
    hayes_verify = importlib.import_module("hayes_verify")
    expected_init = (p.REPO_ROOT / "src" / "hayes_verify" / "__init__.py").resolve()
    assert Path(hayes_verify.__file__).resolve() == expected_init
    terminal = importlib.import_module("hayes_verify.run_service_terminal")
    entry = importlib.import_module("hayes_verify.run_service_entry")
    assert Path(terminal.__file__).resolve().parent == expected_init.parent
    assert Path(entry.__file__).resolve().parent == expected_init.parent

    lines = p.code_figure_lines("HEAD")
    assert len(lines) == 4
    figs = p.fig_lines("\n".join(lines))
    assert [fig.name for fig in figs] == list(CODE_TOKENS)
    assert p.fig_problems("\n".join(lines)) == []

    # Route one, by import.
    exit_names = [name for name in dir(entry) if name.startswith("EXIT_")]
    by_import = {
        "seal_finding_code_count": str(len(terminal.SEAL_FINDING_CODES)),
        "seal_has_terminal_package_content_mismatch": str(
            "TERMINAL_PACKAGE_CONTENT_MISMATCH" in terminal.SEAL_FINDING_CODES
        ),
        "exit_codes": ",".join(str(v) for v in sorted(getattr(entry, n) for n in exit_names)),
        "exit_code_count": str(len(exit_names)),
    }
    # Route two, by AST over the committed blobs (what code_figure_lines renders).
    terminal_blob = p.blob_at(p.REPO_ROOT, "HEAD", p.TERMINAL_RELATIVE_PATH)
    entry_blob = p.blob_at(p.REPO_ROOT, "HEAD", p.ENTRY_RELATIVE_PATH)
    assert p.seal_finding_codes(terminal_blob.decode("utf-8")) == tuple(
        terminal.SEAL_FINDING_CODES
    )
    assert p.exit_codes(entry_blob.decode("utf-8")) == {n: getattr(entry, n) for n in exit_names}
    for fig in figs:
        assert fig.value == CODE_TOKENS[fig.name] == by_import[fig.name], fig.name
        blob = _git_text("rev-parse", f"HEAD:{FIG_PATHS[fig.name]}")
        assert (fig.path, fig.ident) == (FIG_PATHS[fig.name], blob[:10]), fig.name

    # Each FIG line's command, run as written with this repository's interpreter, prints the token.
    interpreter = p.REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    for fig in figs:
        assert fig.command.startswith(PYTHON_C_PREFIX) and fig.command.endswith('"'), fig.name
        code = fig.command[len(PYTHON_C_PREFIX):-1]
        done = subprocess.run(
            [str(interpreter), "-c", code], cwd=p.REPO_ROOT, capture_output=True, check=True
        )
        assert done.stdout.decode("utf-8").strip() == fig.value, fig.name

    # The seal tuple holds names, resolved to their values; an unresolved name raises.
    source = terminal_blob.decode("utf-8")
    broken = source.replace("    TERMINAL_RUN_UNSEALED,\n", "    TERMINAL_NOT_A_CONSTANT,\n", 1)
    assert broken != source
    with pytest.raises(p.CodeFigureError):
        p.seal_finding_codes(broken)


def test_the_code_figure_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    text = "\n".join(_code_lines())
    assert p.code_figure_problems(text) == []
    assert p.code_figure_problems(_with_code("# Synthetic packet")) == []

    stale = "\n".join(_seal_count_13())
    found = p.code_figure_problems(stale)
    assert len(found) == 1 and "seal_finding_code_count" in found[0], found

    lines = list(_code_lines())
    blob = p.short(p.blob_id(p.blob_at(p.REPO_ROOT, "HEAD", p.ENTRY_RELATIVE_PATH)))
    assert lines[2].count(f"@{blob} |") == 1
    lines[2] = lines[2].replace(f"@{blob} |", "@0000000000 |")
    found = p.code_figure_problems("\n".join(lines))
    assert len(found) == 1 and "exit_codes" in found[0], found

    missing = "\n".join(_code_lines()[1:])
    found = p.code_figure_problems(missing)
    assert len(found) == 1 and "seal_finding_code_count" in found[0], found
    found = p.code_figure_problems(text + "\n" + _code_lines()[3])
    assert len(found) == 1 and "exit_code_count" in found[0], found

    monkeypatch.setattr(p, "CODE_FIGURES_ARMED", False)
    assert p.code_figure_problems(stale) == []
    assert p.code_figure_problems("") == []
    monkeypatch.undo()
    assert len(p.code_figure_problems(stale)) == 1


def test_a_figure_without_a_command_is_a_problem() -> None:
    assert p.fig_problems(GOOD_FIG) == []
    assert p.fig_problems(NO_COMMAND_FIG) == ["line 1: FIG line without a command"]
    assert p.fig_problems(NO_COMMAND_FIG + " | command: ") == [
        "line 1: FIG line without a command"
    ]
    assert p.fig_lines(NO_COMMAND_FIG) == []
    for line in _code_lines():
        bare = line.split(" | command: ")[0]
        assert p.fig_problems(bare) == ["line 1: FIG line without a command"], bare
    assert "fig: line 1: FIG line without a command" in _problems(_with_code(NO_COMMAND_FIG))
    assert _problems(_with_code(GOOD_FIG)) == []


def test_a_number_outside_a_fig_line_is_a_problem(monkeypatch: pytest.MonkeyPatch) -> None:
    opening = p.PACKET_OPENING
    assert _problems(_with_code(opening)) == []
    assert _problems(_with_code(opening + "\n\n" + PROSE_NUMBER)) == [
        f"numbers: line 3: unmeasured number: {PROSE_NUMBER}"
    ]
    figure = (
        "FIG review_findings = 41 | source: tests/x.py@abcdef1234 | command: "
        "./.venv/Scripts/python.exe -c \"print(41)\""
    )
    assert p.number_problems(figure, EMPTY_REFERENCES) == []
    assert p.number_problems(PROSE_NUMBER, EMPTY_REFERENCES) == [
        f"line 1: unmeasured number: {PROSE_NUMBER}"
    ]
    quoted = "\n".join(packet46.quote_lines("Q55-N", QUOTE_PATH, "a" * 40, 1, PROSE_NUMBER))
    assert p.number_problems(quoted, EMPTY_REFERENCES) == []
    assert p.number_problems(quoted + "\n" + PROSE_NUMBER, EMPTY_REFERENCES) == [
        f"line 3: unmeasured number: {PROSE_NUMBER}"
    ]
    # A FIG line that is not well formed hides nothing from the number sweep.
    assert p.number_problems(NO_COMMAND_FIG, EMPTY_REFERENCES) == [
        f"line 1: unmeasured number: {NO_COMMAND_FIG}"
    ]
    # The gate's pinned lines are blanked; the blanking is load-bearing.
    pinned = "\n".join(sorted(p.pinned_form_lines()))
    assert p.number_problems(pinned, EMPTY_REFERENCES) == []
    monkeypatch.setattr(p, "PINNED_FORMS_ARMED", False)
    assert p.number_problems(pinned, EMPTY_REFERENCES) != []
    monkeypatch.undo()
    assert p.number_problems(pinned, EMPTY_REFERENCES) == []
    # The real references at HEAD are what packet_problems reads by default.
    assert p.packet_problems(_with_code(opening)) == []


def test_each_packet_sweep_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    assert tuple(SWEEP_PLANTS) == p.SWEEP_FLAGS
    assert _problems(_with_code(p.PACKET_OPENING)) == []
    for flag, (plant, expected) in SWEEP_PLANTS.items():
        lines = _seal_count_13() if flag == "CODE_FIGURES_ARMED" else None
        text = _with_code(plant, lines)
        assert getattr(p, flag) is True, flag
        assert _problems(text) == expected, flag
        monkeypatch.setattr(p, flag, False)
        assert _problems(text) == [], flag
        monkeypatch.undo()
        assert _problems(text) == expected, flag
