"""Phase 55 packet tests (55-04): the v6.1 packet primitives by import, the Q11 figures computed
from code two ways, and the packet sweeps, each with an in-memory disarm leg (KGATE-01, Q11).

No test writes the packet and none states a developer ruling. Every planted text below is a
synthetic test input held in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v62_closing_packet.py
"""

from __future__ import annotations

import copy
import functools
import importlib
import importlib.machinery
import importlib.util
import json
import re
import subprocess
import sys
import types
from pathlib import Path
from typing import Any, Final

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


# ---------------------------------------------------------------------------------------------
# 55-04 Task 2: the suite, EMS and run-condition sections keyed on the suite state (R55-06,
# D55-04, D55-06), the EMS record skeleton and its check. The measurement record below is the
# committed Phase 51 record reshaped in memory with phase 55, the nine known ids and a synthetic
# run commit; every record here is a synthetic test input held in memory.
# ---------------------------------------------------------------------------------------------

SECTION_COPY_ADAPTED: Final[tuple[str, ...]] = (
    "measure_command",
    "_measured_run",
    "_measured_figs",
    "render_suite_section",
    "suite_figure_problems",
    "_ems_figs",
    "render_ems_section",
    "ems_figure_problems",
)
PHASE51_RECORD_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-51.json"
EMS53_RECORD_PATH: Final[str] = (
    ".planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/"
    "53-EMS-RECORD.md"
)
COMMAND_HEADING: Final[bytes] = b"## Command prepared for the developer (agent-prepared text)"
SYNTHETIC_RUN_COMMIT: Final[str] = "55" * 20
SYNTHETIC_MISMATCH: Final[str] = (
    "# Synthetic mismatch record -- test input\n\n"
    f"**Run commit F:** {SYNTHETIC_RUN_COMMIT}\n\n"
    "```\nREFUSED union check: failed set differs: unexpected [] absent ['tests/x.py::test_y']\n"
    "```\n"
)
SUITE: Final[str] = p.SUITE_HEADING
EMS: Final[str] = p.EMS_HEADING
RUN: Final[str] = p.RUN_HEADING
RECORD_STATES: Final[frozenset[str]] = frozenset({"NOT PERFORMED", "TAKEN"})
FENCE: Final[str] = "`" * 3


@functools.cache
def _phase51_text() -> str:
    return p.blob_at(p.REPO_ROOT, "HEAD", PHASE51_RECORD_PATH).decode("utf-8")


def _record(seconds: dict[str, float] | None = None) -> dict[str, Any]:
    record = json.loads(_phase51_text())
    record["phase"] = "55"
    record["known_failed_ids"] = list(p.v62_expected_failed_ids())
    (run,) = [run for run in record["runs"] if run["pass"] == record["measured_pass"]]
    run["run_commit"] = SYNTHETIC_RUN_COMMIT
    run["failed_ids"] = list(p.v62_expected_failed_ids())
    for shard in run["shards"]:
        shard["seconds"] = (seconds or {}).get(shard["name"], shard["seconds"])
    run["shards_at_or_over_ceiling"] = [
        shard["name"] for shard in run["shards"] if shard["seconds"] >= 3600
    ]
    return record


def _json(record: dict[str, Any]) -> str:
    return json.dumps(record, indent=2, sort_keys=True) + "\n"


def _packet(*sections: str) -> str:
    return "\n\n".join(
        ["# Synthetic packet", p.PACKET_OPENING, *_code_lines(), *sections, "## Last section",
         "Tail."]
    ) + "\n"


def _figs(section: str) -> list[tuple[str, str]]:
    return [(fig.name, fig.value) for fig in p.fig_lines(section)]


def _ems_records() -> dict[str, bytes]:
    ems = p.ems_check()
    printed = [ems.SIM_HEAD, ems.SIM_BRANCH, ems.SIM_COUNT]
    taken = ems._taken(printed)
    return {
        "before": ems._text(ems._not_performed(), ems._not_performed()),
        "record_1_only": ems._text(taken, ems._not_performed()),
        "equal": ems._text(taken, copy.copy(taken)),
        "differ": ems._text(taken, ems._taken([b"3" * 40, ems.SIM_BRANCH, ems.SIM_COUNT])),
    }


def _command_block(data: bytes) -> bytes:
    """The one fenced block under the prepared-command heading of an EMS record file."""
    lines = data.split(b"\n")
    assert lines.count(COMMAND_HEADING) == 1
    following = lines[lines.index(COMMAND_HEADING) + 1:]
    section = following[: next(i for i, x in enumerate(following) if x.startswith(b"## "))]
    fences = [i for i, line in enumerate(section) if line.startswith(FENCE.encode("ascii"))]
    assert len(fences) == 2, fences
    return b"\n".join(section[fences[0]: fences[1] + 1])


def _run_template(events: dict[int, int] | None = None) -> str:
    """A run record built from the grammar of `run_record_problems`; a synthetic test input."""
    lines = [
        p.RUN_TITLE,
        "",
        "Status: synthetic test input, written in memory; it rules on nothing.",
        "",
        f"**Run commit F:** {SYNTHETIC_RUN_COMMIT}",
        "",
        p.KEEP_AWAKE_HEADING,
        "",
        "Command: powershell.exe -NoProfile -File keepawake.ps1 -Hours 6",
        "",
        FENCE,
        "PID 4242 start 2026-11-19T08:00:00 deadline 2026-11-19T14:00:00",
        FENCE,
        "",
        "Stopped: 2026-11-19T12:30:00",
        "",
    ]
    for number in range(1, 7):
        count = (events or {}).get(number, 0)
        lines += [
            f"## shard-{number}",
            "",
            f"- Started: 2026-11-19T0{number + 2}:00:00",
            f"- Ended: 2026-11-19T0{number + 2}:30:00",
            "- Summary line: `57 passed in 271.98s`",
            f"- Kernel-Power 506/507 events: {count}",
            "",
            "Command: Get-WinEvent -FilterHashtable synthetic",
            "",
            FENCE,
            f"EVENTS {count}",
            *(f"EVENT 506 2026-11-19T0{number + 2}:10:0{i}" for i in range(count)),
            FENCE,
            "",
        ]
    return "\n".join(lines)


def _load_wrapper() -> types.ModuleType:
    path = g.PHASE_DIR / "55-EMS-CHECK.py.txt"
    loader = importlib.machinery.SourceFileLoader("v62_ems_check_wrapper", str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


def test_the_suite_section_renders_each_state_and_fails_closed() -> None:
    for name in SECTION_COPY_ADAPTED:
        assert name in p.COPY_ADAPTED, name
    assert p.SUITE_PHASE == "55"
    assert len(p.v62_expected_failed_ids()) == 9
    measured_json = _json(_record())

    # PENDING: no suite record committed.
    assert p.suite_state(None, None) == "PENDING"
    pending_section = p.render_suite_section("PENDING", None, None)
    assert pending_section == f"{SUITE}\n\n{p.PENDING_LINE}"

    # MEASURED: every figure names the v62 measure-record command, never --write-manifest.
    measured_section = p.render_suite_section("MEASURED", measured_json, None)
    assert p.fig_problems(measured_section) == []
    figs = dict(_figs(measured_section))
    assert len(figs) == 3 + 9 + 6 * 5 + 2
    assert figs["suite_run_commit"] == SYNTHETIC_RUN_COMMIT
    assert figs["suite_failed_id_count"] == "9"
    assert figs["suite_shards_at_or_over_ceiling"] == "none"
    blob = p.short(p.blob_id(measured_json.encode("utf-8")))
    for fig in p.fig_lines(measured_section):
        assert (fig.path, fig.ident) == (g.MEASURE_RELATIVE_PATH, blob), fig.name
        assert fig.command.startswith(f"{p.MEASURE_TOOL} --expected v62 "), fig.name
        assert "--write-manifest" not in fig.command, fig.name
        assert " --phase 55 " in fig.command, fig.name
        assert fig.command.endswith(f" --write-record {g.MEASURE_RELATIVE_PATH}"), fig.name
    assert g.MEASURE_RELATIVE_PATH == ".planning/suite-runtime/SUITE-MEASURE-PHASE-55.json"
    assert p.CEILING_STATEMENT in measured_section

    # MISMATCH: the statement and the mismatch record quoted whole, cited by its blob id.
    mismatch_section = p.render_suite_section("MISMATCH", None, SYNTHETIC_MISMATCH)
    assert p.MISMATCH_STATEMENT in mismatch_section
    (block,) = p.find_quote_blocks(mismatch_section)
    assert (block.ident, block.path, block.where) == (
        p.MISMATCH_QUOTE_ID, g.MISMATCH_RELATIVE_PATH, "1"
    )
    assert block.commit == p.short(p.blob_id(SYNTHETIC_MISMATCH.encode("utf-8")))
    assert packet46.unquote(block.lines) == SYNTHETIC_MISMATCH.rstrip("\n")

    # Fails closed: both records, a phase-51 record, the thirteen known ids, no state.
    with pytest.raises(p.SuiteStateError):
        p.suite_state(measured_json, SYNTHETIC_MISMATCH)
    with pytest.raises(p.SuiteStateError, match="phase is not 55"):
        p.render_suite_section("MEASURED", _phase51_text(), None)
    thirteen = _record()
    thirteen["known_failed_ids"] = json.loads(_phase51_text())["known_failed_ids"]
    assert len(thirteen["known_failed_ids"]) == 13
    with pytest.raises(p.SuiteStateError, match="known set"):
        p.render_suite_section("MEASURED", _json(thirteen), None)
    with pytest.raises(p.SuiteStateError):
        p.render_suite_section("MEASURED", None, None)
    with pytest.raises(p.SuiteStateError):
        p.render_suite_section("MISMATCH", None, None)
    with pytest.raises(p.SuiteStateError):
        p.render_suite_section("RUNNING", None, None)

    # The rendered sections pass every packet sweep; the mismatch quote's blob is checked at
    # HEAD, where no mismatch record exists, so only the blocks sweep reports it here.
    assert _problems(_packet(pending_section)) == []
    assert _problems(_packet(measured_section)) == []
    found = _problems(_packet(mismatch_section))
    assert found and all(problem.startswith("blocks: ") for problem in found), found


def test_the_suite_figure_judge_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    measured_json = _json(_record())
    measured = _packet(p.render_suite_section("MEASURED", measured_json, None))
    pending = _packet(p.render_suite_section("PENDING", None, None))
    assert p.suite_figure_problems(measured, measured_json, None) == []
    assert p.suite_figure_problems(pending, None, None) == []
    assert len(p.suite_figure_problems(pending, measured_json, None)) == 1
    assert p.suite_figure_problems(measured, None, None) != []

    old = next(line for line in measured.split("\n") if line.startswith("FIG shard_3_seconds = "))
    value = old.split(" = ")[1].split(" | ")[0]
    tampered = measured.replace(old, old.replace(f" = {value} |", f" = {value}1 |"))
    assert tampered != measured
    found = p.suite_figure_problems(tampered, measured_json, None)
    assert len(found) == 1 and f"{value}1" in found[0], found

    # A shard at 3600.5 s is carried exactly as measured and is in the ceiling list (R55-03).
    over_json = _json(_record({"shard-4": 3600.5}))
    over_section = p.render_suite_section("MEASURED", over_json, None)
    assert dict(_figs(over_section))["suite_shards_at_or_over_ceiling"] == "shard-4"
    assert p.suite_figure_problems(_packet(over_section), over_json, None) == []
    assert p.suite_figure_problems(measured, over_json, None) != []
    assert p.suite_figure_problems(_packet(), None, None) == [
        f"{SUITE}: the packet holds it 0 times"
    ]

    # Disarmed in memory, the judge passes the tampered figure.
    monkeypatch.setattr(p, "SUITE_FIGURES_ARMED", False)
    assert p.suite_figure_problems(tampered, measured_json, None) == []
    monkeypatch.undo()
    assert len(p.suite_figure_problems(tampered, measured_json, None)) == 1

    # The v6.1 short-source flag, disarmed in memory: every source cites the full blob id, so
    # the section rendered while armed no longer equals the render.
    monkeypatch.setattr(p61, "FIG_SOURCE_SHORT_ARMED", False)
    unarmed = p.render_suite_section("MEASURED", measured_json, None)
    assert all(len(fig.ident) == 40 for fig in p.fig_lines(unarmed))
    assert p.suite_figure_problems(measured, measured_json, None) != []
    monkeypatch.undo()
    assert p.suite_figure_problems(measured, measured_json, None) == []


def test_the_ems_section_reads_the_55_record_through_the_51_check() -> None:
    ems = p.ems_check()
    assert ems.check.__code__.co_filename.endswith("51-EMS-CHECK.py.txt")
    records = _ems_records()
    committed = p.blob_at(p.REPO_ROOT, "HEAD", g.EMS_RECORD_RELATIVE_PATH)
    pending_text = f"{EMS}\n\n{p.EMS_PENDING_LINE}"

    # PENDING whatever the EMS record holds, so committing Record 1 (F) or 2 (E2) moves nothing.
    for data in [*records.values(), committed, b"not a record"]:
        assert p.render_ems_section("PENDING", data) == pending_text
        assert p.ems_figure_problems(_packet(pending_text), None, None, data) == []

    measured_json = _json(_record())
    expected_rows = {
        "equal": [
            ("ems_record_1_state", "TAKEN"),
            ("ems_record_2_state", "TAKEN"),
            ("ems_verdict", "RECORDS_EQUAL"),
        ],
        "differ": [
            ("ems_record_1_state", "TAKEN"),
            ("ems_record_2_state", "TAKEN"),
            ("ems_verdict", "RECORDS_DIFFER"),
            ("ems_differs_head", f"'{'1' * 40}'->'{'3' * 40}'"),
        ],
        # Record 2 declined (plan 55-08): the two states, no verdict, no statement (W7).
        "record_1_only": [
            ("ems_record_1_state", "TAKEN"),
            ("ems_record_2_state", "NOT_PERFORMED"),
        ],
    }
    for name, rows in expected_rows.items():
        data = records[name]
        for state in ("MEASURED", "MISMATCH"):
            section = p.render_ems_section(state, data)
            assert _figs(section) == rows, (name, state)
            for fig in p.fig_lines(section):
                assert fig.path == g.EMS_RECORD_RELATIVE_PATH, name
                assert fig.ident == p.short(p.blob_id(data)), name
                assert fig.command == p.EMS_COMMAND, name
            assert (p.EMS_DIFFER_STATEMENT in section) == (name == "differ"), name
        packet = _packet(p.render_ems_section("MEASURED", data))
        assert p.ems_figure_problems(packet, measured_json, None, data) == [], name
        assert _problems(packet) == [], name

    # Once measured, Record 1 not taken is a problem; a section from other records differs.
    found = p.ems_figure_problems(_packet(pending_text), measured_json, None, records["before"])
    assert len(found) == 1 and found[0].startswith(f"{EMS}: the EMS record check reports "), found
    equal_packet = _packet(p.render_ems_section("MEASURED", records["equal"]))
    assert p.ems_figure_problems(equal_packet, measured_json, None, records["differ"]) != []
    assert p.EMS_COMMAND == (
        "./.venv/Scripts/python.exe .planning/phases/"
        "55-closing-gate-review-packet-governed-suite-blocking-ruling/55-EMS-CHECK.py.txt"
    )


def test_the_ems_check_wrapper_reports_the_committed_55_record(
    capsys: pytest.CaptureFixture[str],
) -> None:
    relative = f"{g.PHASE_RELATIVE_DIR}/55-EMS-CHECK.py.txt"
    assert (g.PHASE_DIR / "55-EMS-CHECK.py.txt").read_bytes() == p.blob_at(
        p.REPO_ROOT, "HEAD", relative
    )
    wrapper = _load_wrapper()
    check_51 = g.PHASE_DIR.parent / (
        "51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-CHECK.py.txt"
    )
    assert wrapper.CHECK_PATH.resolve() == check_51.resolve()
    assert wrapper.RECORD_PATH.resolve() == (g.PHASE_DIR / "55-EMS-RECORD.md").resolve()
    assert wrapper.load_check().check.__code__.co_filename == str(wrapper.CHECK_PATH)

    # The committed record, state-tolerant: true at P, at F and at E2.
    data = p.blob_at(p.REPO_ROOT, "HEAD", g.EMS_RECORD_RELATIVE_PATH)
    assert b"\r" not in data
    report, problems = wrapper.check_record(data)
    assert problems == []
    states = [line.removeprefix(f"RECORD {n} ") for n, line in zip((1, 2), report[:2])]
    assert [line[: len("RECORD 1 ")] for line in report[:2]] == ["RECORD 1 ", "RECORD 2 "]
    assert set(states) <= RECORD_STATES, states
    assert states[1] != "TAKEN" or states[0] == "TAKEN", states

    # The D55-06 command, copied byte for byte from the committed 53 record.
    source = p.blob_at(p.REPO_ROOT, "HEAD", EMS53_RECORD_PATH)
    assert _command_block(data) == _command_block(source)

    # The wrapper's self-test is the 51 one.
    assert wrapper.main(["--self-test"]) == 0
    last = capsys.readouterr().out.strip().split("\n")[-1]
    passed, total = last.removeprefix("SELF-TEST ").split("/")
    assert last.startswith("SELF-TEST ") and passed == total, last


def test_the_run_record_grammar_accepts_the_template_and_refuses_defects() -> None:
    template = _run_template({2: 1, 5: 2})
    assert p.run_record_problems(template) == []
    assert p.run_record_problems(_run_template()) == []
    assert p.standby_counts(template) == (0, 1, 0, 0, 2, 0)

    lines = template.split("\n")
    start = lines.index("## shard-4")
    end = lines.index("## shard-5")
    no_shard_4 = "\n".join(lines[:start] + lines[end:])
    extra_event = template.replace(
        "EVENT 506 2026-11-19T04:10:00\n",
        "EVENT 506 2026-11-19T04:10:00\nEVENT 507 2026-11-19T04:20:00\n",
    )
    no_commit = "\n".join(line for line in lines if not line.startswith("**Run commit F:**"))
    with_cr = template.replace("\n", "\r\n", 1)
    for name, text in (
        ("missing shard-4", no_shard_4),
        ("EVENTS disagrees with its EVENT lines", extra_event),
        ("no Run commit F line", no_commit),
        ("a carriage return", with_cr),
    ):
        assert text != template, name
        found = p.run_record_problems(text)
        assert len(found) == 1, (name, found)
        with pytest.raises(p.SuiteStateError):
            p.standby_counts(text)
    assert "shard-2: the event counts disagree" in p.run_record_problems(extra_event)[0]


def test_the_run_conditions_section_is_pending_until_the_suite_is_measured(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    pending_text = f"{RUN}\n\n{p.RUN_PENDING_LINE}"
    record = _run_template({2: 1, 5: 2}).encode("utf-8")
    assert p.render_run_section("PENDING", None) == pending_text
    assert p.render_run_section("PENDING", record) == pending_text
    assert p.run_figure_problems(_packet(pending_text), None, None, None) == []
    assert _problems(_packet(pending_text)) == []

    measured_json = _json(_record())
    expected = [("standby_events_total", "3")] + [
        (f"shard_{n}_standby_events", str({2: 1, 5: 2}.get(n, 0))) for n in range(1, 7)
    ]
    for state in ("MEASURED", "MISMATCH"):
        section = p.render_run_section(state, record)
        assert _figs(section) == expected, state
        for fig in p.fig_lines(section):
            assert (fig.path, fig.ident) == (
                g.RUN_RECORD_RELATIVE_PATH, p.short(p.blob_id(record))
            ), fig.name
            assert fig.command == p.RUN_COMMAND, fig.name
        (block,) = p.find_quote_blocks(section)
        assert (block.ident, block.path, block.where) == (
            p.RUN_QUOTE_ID, g.RUN_RECORD_RELATIVE_PATH, "1"
        )
        assert packet46.unquote(block.lines) == record.decode("utf-8").rstrip("\n")
        found = _problems(_packet(section))
        assert all(problem.startswith("blocks: ") for problem in found), found

    measured = _packet(p.render_run_section("MEASURED", record))
    assert p.run_figure_problems(measured, measured_json, None, record) == []
    assert p.run_figure_problems(_packet(pending_text), measured_json, None, record) != []
    assert p.run_figure_problems(measured, None, None, record) != []
    found = p.run_figure_problems(measured, measured_json, None, None)
    assert found == [f"{RUN}: the measured suite needs the run record"], found
    with pytest.raises(p.SuiteStateError):
        p.render_run_section("MEASURED", None)
    with pytest.raises(p.SuiteStateError):
        p.render_run_section("MEASURED", p.run_record_problems.__name__.encode("ascii"))

    # The figures' command prints the same values from the record at HEAD (served in memory).
    def served(root: Path, commit: str, path: str) -> bytes:
        assert (commit, path) == ("HEAD", g.RUN_RECORD_RELATIVE_PATH)
        return record

    monkeypatch.setattr(p, "blob_at", served)
    p.print_run_figures()
    printed = capsys.readouterr().out.strip().split("\n")
    assert printed == [f"{name} {value}" for name, value in expected]


# ---------------------------------------------------------------------------------------------
# 55-05 Task 1: the item sections (KGATE-01, KROUTE-01, R55-05). Each section quotes its source
# records, states one agent-prepared outcome line and shows its question and options as pinned.
# The outcome lines are the agent's reading of committed records; no test states a ruling.
# ---------------------------------------------------------------------------------------------

CR5129_COUNT: Final[str] = "41"
PICK_COUNT: Final[int] = 24
SUITE_ITEM_IDS: Final[tuple[str, ...]] = ("RUN_FAILED", "RUN_CEILING", "RUN_STANDBY", "EMS55")
MEASURED_INPUTS: Final[dict[str, Any]] = {"record_json": "{}", "mismatch_text": None}


@functools.cache
def _item_sections() -> str:
    return p.render_item_sections()


def _section_of(text: str, item: str) -> str:
    """The item's section, or "" when the text does not hold its heading exactly once."""
    heading = p.SECTION_HEADING_PREFIX + item
    if text.split("\n").count(heading) != 1:
        return ""
    return p.packet_section(text, heading).rstrip("\n")


def _token_in(ident: str, text: str) -> bool:
    return re.search(rf"(?<![A-Za-z0-9-]){re.escape(ident)}(?![A-Za-z0-9-])", text) is not None


def section_problems(item: str, section: str, pending: bool = True) -> list[str]:
    """Why `section` is not item `item`'s section: heading, title and Covers lines, every Covers
    id, its quote blocks in order, exactly one outcome line of its own, and for a suite item the
    pending reading with no figure and no quote."""
    lines = section.split("\n")
    problems: list[str] = []
    if lines[0] != p.SECTION_HEADING_PREFIX + item:
        problems.append(f"{item}: the section does not open with its heading")
    for line in (p.title_line(item), g.covers_line(item)):
        if lines.count(line) != 1:
            problems.append(f"{item}: {line[:40]!r} is not held exactly once")
    problems += [f"{item}: {i} is absent" for i in g.COVERS[item] if not _token_in(i, section)]
    quoted = [block.ident for block in p.find_quote_blocks(section)]
    if quoted != list(p.item_quote_ids(item)):
        problems.append(f"{item}: its quote blocks are {quoted}")
    outcomes = [line for line in lines if line.startswith(p.OUTCOME_PREFIX)]
    rows = p.outcome_rows(item)
    want = rows[0] if pending or item not in SUITE_ITEM_IDS else rows[-1]
    if outcomes != [p.outcome_line(*want)]:
        problems.append(f"{item}: its outcome lines are {outcomes}")
    if item in SUITE_ITEM_IDS and pending and (p.fig_lines(section) or quoted):
        problems.append(f"{item}: a pending suite item holds a figure or a quote")
    return problems


def test_every_item_section_quotes_its_source_and_states_one_outcome_per_id() -> None:
    text = _item_sections()
    for item in g.ITEM_IDS:
        assert section_problems(item, _section_of(text, item)) == [], item
    outcomes = [line for line in text.split("\n") if line.startswith(p.OUTCOME_PREFIX)]
    assert len(outcomes) == len(g.ITEM_IDS) == 40
    assert set(p.ITEM_QUALIFIERS) | set(SUITE_ITEM_IDS) == set(g.ITEM_IDS)
    for item in SUITE_ITEM_IDS:
        assert p.outcome_rows(item)[0] == ("not yet measured", "pending, measured after F")
        assert p.outcome_rows(item)[1] == ("recorded", "recorded as measured at F")
    kinds = {
        g.PICK: {p.AGENT_PICK, p.ORCHESTRATOR_PICK, p.PLANNER_PICK},
        g.NEXT_PAIR: {p.NEXT_QUALIFIER},
    }
    for item, qualifier in p.ITEM_QUALIFIERS.items():
        if g.ITEM_KINDS[item] in kinds:
            assert qualifier in kinds[g.ITEM_KINDS[item]], item
    for name in ("assessment", "preference", "conclusion", "authorizing", "bare_word"):
        assert getattr(p, f"{name}_problems")("\n".join(outcomes)) == [], name

    # KROUTE-01: G_CR5129 names the 41 ids with a FIG line for the count, and T_50_98 names the
    # D55-01 test and quotes its plan row and the agent-reading line.
    cr5129 = _section_of(text, "G_CR5129")
    (fig,) = p.fig_lines(cr5129)
    assert (fig.name, fig.value, fig.path) == (
        "cr5129_distinct_id_count", CR5129_COUNT, g.CR5129_SOURCE_PATH
    )
    assert fig.ident == p.short(p.blob_id(p.blob_at(
        p.REPO_ROOT, g.CR5129_SOURCE_COMMIT, g.CR5129_SOURCE_PATH
    )))
    assert len(g.COVERS["G_CR5129"]) == int(CR5129_COUNT)
    t5098 = _section_of(text, "T_50_98")
    assert p.D55_01_TEST in t5098 and "| T-50-98 |" in t5098
    assert "Agent reading, not a ruling: the store side of rule (c)" in t5098

    # Measured inputs: each suite item points at its section and reads as measured.
    for item in SUITE_ITEM_IDS:
        measured = p.render_item_section(item, MEASURED_INPUTS)
        assert section_problems(item, measured, pending=False) == [], item
        pointer = f"{p.POINTER_PREFIX}{p.SUITE_ITEM_SECTIONS[item].removeprefix('## ')}."
        assert measured.split("\n").count(pointer) == 1, item

    # Planted: an outcome line doubled, a Covers id dropped, a quote block dropped.
    section = _section_of(text, "R52_02")
    line = p.outcome_line(*p.outcome_rows("R52_02")[0])
    doubled = section.replace(line, line + "\n\n" + line)
    assert section_problems("R52_02", doubled) == [f"R52_02: its outcome lines are {[line] * 2}"]
    covers = _section_of(text, "G_CR5129")
    dropped = covers.replace(g.covers_line("G_CR5129"), "**Covers ids:** CR5129-W1")
    found = section_problems("G_CR5129", dropped)  # the question names the ids too
    assert len(found) == 1 and found[0].startswith("G_CR5129: '**Covers"), found
    lines = _section_of(text, "W52_01").split("\n")
    begin = next(n for n, x in enumerate(lines) if "(quote W52_01-Q2):**" in x)
    end = lines.index("**End of quote W52_01-Q2.**")
    cut = "\n".join(lines[:begin] + lines[end + 1:])
    assert section_problems("W52_01", cut) == ["W52_01: its quote blocks are ['W52_01-Q1']"]


def test_every_quote_block_equals_its_source() -> None:
    text = _item_sections()
    blocks = p.find_quote_blocks(text)
    assert [block.ident for block in blocks] == [
        quote for item in g.ITEM_IDS for quote in p.item_quote_ids(item)
    ]
    assert all(block.kind == "quote" for block in blocks)
    assert len(blocks) == len(p.ITEM_QUOTES) + len(p.ITEM_BLOB_QUOTES)
    assert all(p.QUOTES[quote] == p.ITEM_QUOTES[quote] for quote in p.ITEM_QUOTES)
    assert all(p.BLOB_QUOTES[q] == p.ITEM_BLOB_QUOTES[q] for q in p.ITEM_BLOB_QUOTES)
    assert p.block_problems(text) == []
    for block in blocks:
        assert "\r" not in "\n".join(block.lines), block.ident

    # Planted: one byte of a quote body, its cited commit, its line, and the blob quote's body.
    section = _section_of(text, "V50R3_01")
    body = "> - **V50R3-01.**"
    assert section.count(body) == 1
    edited = section.replace(body, "> - **V50R3-01!**")
    assert p.block_problems(edited) == [
        "quote V50R3_01-Q1: body differs from its source at cited commit",
        "quote V50R3_01-Q1: body differs from its source at HEAD",
    ]
    (block,) = p.find_quote_blocks(section)
    moved = section.replace(f" at {block.commit} line ", " at 0000000000 line ", 1)
    assert p.block_problems(moved) == [
        "quote V50R3_01-Q1: commit 0000000000 is not the earliest holding its start"
    ]
    shifted = section.replace(f" line {block.where} (", f" line {int(block.where) + 1} (", 1)
    assert p.block_problems(shifted) == [
        f"quote V50R3_01-Q1: line {int(block.where) + 1} is not its start marker's line"
    ]
    ems = _section_of(text, "EMS53")
    (first, *_) = p.find_quote_blocks(ems)
    assert first.ident == "EMS53-Q1" and first.where == "1"
    target = first.lines[1]
    edited = ems.replace(target, target + "!", 1)
    assert p.block_problems(edited) == ["quote EMS53-Q1: body differs from its source at HEAD"]
    unknown = section.replace("(quote V50R3_01-Q1)", "(quote V50R3_01-Q9)").replace(
        "**End of quote V50R3_01-Q1.**", "**End of quote V50R3_01-Q9.**"
    )
    assert p.block_problems(unknown) == ["quote V50R3_01-Q9: not in the quote table"]


def _options_after(section: str) -> list[str]:
    lines = section.split("\n")
    return lines[lines.index(p.OPTIONS_LABEL) + 2:]


def question_problems(item: str, section: str) -> list[str]:
    """The question, labels and descriptions exactly as the gate module pins them."""
    lines = section.split("\n")
    problems: list[str] = []
    at = lines.index(p.QUESTION_LABEL) if p.QUESTION_LABEL in lines else -1
    if at < 0 or lines[at + 2] != g.QUESTIONS[item] or lines.count(g.QUESTIONS[item]) != 1:
        problems.append(f"{item}: the question is not QUESTIONS[{item}] after its label")
    want = [
        f"- `{label}` -- {g.OPTION_DESCRIPTIONS[item][label]}" for label in g.OFFERED_OPTIONS[item]
    ]
    if p.OPTIONS_LABEL not in lines or _options_after(section) != want:
        problems.append(f"{item}: the options are not OFFERED_OPTIONS[{item}] in order")
    if packet46.RECOMMENDED_MARK in p.scannable_text(section):  # quoted records may hold it
        problems.append(f"{item}: an option is marked (Recommended)")
    return problems


def test_the_questions_appear_exactly_as_pinned() -> None:
    text = _item_sections()
    for item in g.ITEM_IDS:
        assert question_problems(item, _section_of(text, item)) == [], item
    # Each section shows what the orchestrator's call carries: question, labels, descriptions.
    for index, call in enumerate(g.ASK_CALLS):
        for item, entry in zip(call, g.ask_payload(index)):
            section = _section_of(text, item)
            assert entry["question"] in section.split("\n"), item
            for option in entry["options"]:
                line = f"- `{option['label']}` -- {option['description']}"
                assert section.split("\n").count(line) == 1, item
    assert packet46.RECOMMENDED_MARK not in p.scannable_text(text)
    for item in g.ITEM_IDS:
        for line in [g.QUESTIONS[item], *p.option_lines(item)]:
            assert packet46.RECOMMENDED_MARK not in line, item

    # Planted: one word of a question, two options swapped, a preference mark.
    section = _section_of(text, "R55_01")
    question = g.QUESTIONS["R55_01"]
    changed = section.replace(question, question.replace("ratified", "approved"), 1)
    assert question_problems("R55_01", changed) == [
        "R55_01: the question is not QUESTIONS[R55_01] after its label"
    ]
    first, second = p.option_lines("R55_01")[:2]
    swapped = section.replace(first, "SWAP").replace(second, first).replace("SWAP", second)
    assert question_problems("R55_01", swapped) == [
        "R55_01: the options are not OFFERED_OPTIONS[R55_01] in order"
    ]
    marked = section.replace("- `Ratify` --", "- `Ratify (Recommended)` --", 1)
    assert question_problems("R55_01", marked) == [
        "R55_01: the options are not OFFERED_OPTIONS[R55_01] in order",
        "R55_01: an option is marked (Recommended)",
    ]


def test_the_pick_display_is_the_packets_pick_sections_verbatim() -> None:
    picks = p.pick_items()
    assert len(picks) == PICK_COUNT
    assert picks == tuple(item for item in g.ITEM_IDS if g.ITEM_KINDS[item] == g.PICK)
    text = _item_sections()
    for item in picks:
        assert text.split("\n").count(p.SECTION_HEADING_PREFIX + item) == 1, item
    display = p.picks_display(text)
    assert display == "\n\n".join(p.render_item_section(item) for item in picks)
    headings = [line for line in display.split("\n") if line.startswith("## ")]
    assert headings == [p.SECTION_HEADING_PREFIX + item for item in picks]
    for item in g.ITEM_IDS:
        assert (p.SECTION_HEADING_PREFIX + item in headings) == (item in picks), item
    # Planted: one pick section edited in the shown text no longer equals the packet's.
    assert p.picks_display(text.replace(g.QUESTIONS["R52_01"], "Edited.", 1)) != display
    # 55-05 Task 3: the committed packet's pick sections, verbatim, in call order.
    committed = p.committed_packet_text()
    assert committed.startswith(p.PACKET_TITLE + "\n")
    assert p.picks_display(committed) == display
    assert display == "\n\n".join(_section_of(committed, item) for item in picks)


# ---------------------------------------------------------------------------------------------
# 55-05 Task 2: the KCARRY guard with both controls in memory (KCARRY-01, start ruling Q17), and
# the SC1 rule for the v6.1 modules (R55-02, R53-03). Every planted text is a synthetic test
# input held in memory.
# ---------------------------------------------------------------------------------------------

CARRIED_ID_COUNT: Final[int] = 27
PLANTED_RECORD: Final[dict[str, str]] = {"x.md": "**Carried to the packet:** R99-99"}
V61_PACKET_LINES: Final[int] = 2309
SC1_LINES: Final[tuple[int, ...]] = (690, 725)


@functools.cache
def _carry_texts() -> dict[str, str]:
    return g.committed_carry_texts("HEAD")


@functools.cache
def _head_render() -> str:
    """The packet rendered in memory over the records at HEAD (PENDING suite inputs)."""
    inputs = {
        "record_json": None,
        "mismatch_text": None,
        "ems_record": b"",
        "run_record": None,
        "carry_texts": _carry_texts(),
    }
    return p.render_packet(inputs)


def _without(ident: str, text: str) -> str:
    return re.sub(rf"(?<![A-Za-z0-9-]){re.escape(ident)}(?![A-Za-z0-9-])", "R00-XX", text)


def test_every_carried_id_is_in_the_packet() -> None:
    texts = _carry_texts()
    text = p.committed_packet_text()  # 55-05 Task 3: the committed packet at HEAD
    carried = g.carried_ids(texts)
    assert p.carry_problems(text, texts) == []
    ids = sorted({ident for ident, _, _ in carried})
    assert len(ids) == CARRIED_ID_COUNT and tuple(ids) == g.CARRY_PIN_IDS
    # The rule is live: an empty text reports every carry line once.
    assert len(p.carry_problems("", texts)) == len(carried)
    # The carried-ids section: one FIG line per id, each reading its own record's blob.
    section = p.packet_section(text, p.CARRIED_HEADING)
    figs = [fig for fig in p.fig_lines(section) if fig.name.startswith("carried_")]
    assert [fig.name for fig in figs] == [
        "carried_" + ident.lower().replace("-", "_") for ident in dict.fromkeys(
            ident for ident, _, _ in carried
        )
    ]
    assert len(figs) == CARRIED_ID_COUNT and all(fig.value == "True" for fig in figs)
    rows = {row[0]: row for row in p.carried_fig_rows(texts)}
    at: dict[str, frozenset[str]] = {}
    for ident, path, commit, _ in rows.values():
        at.setdefault(commit, g.carried_at(commit))
        assert ident in at[commit], ident
        assert f"{path}@{p.short(p.blob_id(p.blob_at(p.REPO_ROOT, commit, path)))}" in section
    assert not any(line.startswith(p.CARRY_PHRASE) for line in text.split("\n"))


def test_the_carry_guard_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    texts = _carry_texts()
    text = _head_render()
    carried = g.carried_ids(texts)
    once = sorted(i for i in {x for x, _, _ in carried} if [y for y, _, _ in carried].count(i) == 1)
    ident = once[0]
    ((_, path, line),) = [row for row in carried if row[0] == ident]
    assert p.carry_problems(text, texts) == []
    # Negative control 1: every occurrence of one carried id removed from the packet.
    removed = _without(ident, text)
    assert removed != text
    assert p.carry_problems(removed, texts) == [
        f"{ident}: carried at {path}:{line}, absent from the packet"
    ]
    # Negative control 2: a planted record line naming an id the packet does not hold.
    planted = dict(texts, **PLANTED_RECORD)
    assert p.carry_problems(text, planted) == [
        "R99-99: carried at x.md:1, absent from the packet"
    ]
    # Disarmed in memory, both controls pass; restored, both report again.
    monkeypatch.setattr(p, "CARRY_ARMED", False)
    assert p.carry_problems(removed, texts) == []
    assert p.carry_problems(text, planted) == []
    monkeypatch.undo()
    assert len(p.carry_problems(removed, texts)) == 1
    assert len(p.carry_problems(text, planted)) == 1


def test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled() -> None:
    """R55-02 (orchestrator pick, not a developer selection): tests/v61_closing_gate.py equals
    its blob at the v6.2 opening commit 8e8c6c0773; tests/v61_closing_packet.py differs from its
    blob there at exactly lines 690 (KWR-04) and 725 (R53-03, selected verbatim "Fix it too,
    line-neutral (Recommended)"), both changed in a25cadc197, line count 2309. R55-04 discloses
    the wording gap in the packet."""
    opening_gate, head_gate, opening_packet, head_packet, commits = p.sc1_inputs()
    assert p.sc1_problems(opening_gate, head_gate, opening_packet, head_packet, commits) == []
    assert opening_gate == head_gate
    assert head_packet.count(b"\n") == opening_packet.count(b"\n") == V61_PACKET_LINES
    assert p.sc1_changed_lines(opening_packet, head_packet) == SC1_LINES == p.SC1_ALLOWED_LINES
    assert len(commits) == 1 and commits[0].startswith(p.SC1_COMMIT)
    # The rule is live: the opening packet read against itself has no changed line.
    found = p.sc1_problems(opening_gate, head_gate, opening_packet, opening_packet, commits)
    assert len(found) == 1, found


def test_the_sc1_line_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    opening_gate, head_gate, opening_packet, head_packet, commits = p.sc1_inputs()
    lines = head_packet.split(b"\n")
    lines[99] = lines[99] + b" # planted"
    variants = {
        "a third changed line": (head_gate, b"\n".join(lines), commits),
        "a changed gate blob": (head_gate + b"# planted\n", head_packet, commits),
        "a changed line count": (head_gate, head_packet + b"# planted\n", commits),
        "a second commit": (head_gate, head_packet, [*commits, "0" * 40]),
    }
    for name, (gate, packet, log) in variants.items():
        found = p.sc1_problems(opening_gate, gate, opening_packet, packet, log)
        assert len(found) == 1, (name, found)
    monkeypatch.setattr(p, "SC1_ARMED", False)
    for name, (gate, packet, log) in variants.items():
        assert p.sc1_problems(opening_gate, gate, opening_packet, packet, log) == [], name
    monkeypatch.undo()
    for name, (gate, packet, log) in variants.items():
        assert len(p.sc1_problems(opening_gate, gate, opening_packet, packet, log)) == 1, name


# ---------------------------------------------------------------------------------------------
# 55-05 Task 3: the committed packet, bound byte for byte to its renderer over the committed
# inputs, opened as agent-prepared, its disclosures present, and clean under every sweep and the
# three section judges (KGATE-01, SC1). Every read is of git at HEAD.
# ---------------------------------------------------------------------------------------------

DISCLOSURE_QUOTE_IDS: Final[tuple[str, ...]] = (
    "DISC-R53-03",
    "DISC-PROCEDURE",
    "DISC-D55-02",
    "DISC-D55-04",
    "DISC-D55-07",
    *(p.nyq_quote_id(row) for row in p.NYQ_ROWS),
    "DISC-R53-08",
    "DISC-W3",
)
DISCLOSURE_TOKENS: Final[tuple[str, ...]] = (
    "R55-04",
    "R53-03",
    "a25cadc197",
    "D55-02",
    "D55-04",
    "R55-03",
    "no automatic second pass",
    "`--write-manifest`",
    (
        "`tests/test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_"
        "only_as_ruled`"
    ),
    (
        "`tests/test_v62_closing_gate.py::test_the_gate_fails_unperformed_and_passes_only_on_a_"
        "relayed_answer`"
    ),
    "`test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`",
    "is not edited",
)
D55_07_SELECTION: Final[str] = '"40, one per item, as ruled (Recommended)"'
KINDS_TOKEN: Final[str] = "finding:14,next_pair:2,pick:24"
SC1_TOKEN: Final[str] = "690,725"
PENDING_SECTIONS: Final[dict[str, str]] = {
    p.SUITE_HEADING: p.PENDING_LINE,
    p.EMS_HEADING: p.EMS_PENDING_LINE,
    p.RUN_HEADING: p.RUN_PENDING_LINE,
}
JUDGES: Final[tuple[tuple[str, str, str], ...]] = (
    ("SUITE_FIGURES_ARMED", "suite", p.PENDING_LINE),
    ("EMS_FIGURES_ARMED", "ems", p.EMS_PENDING_LINE),
    ("RUN_FIGURES_ARMED", "run", p.RUN_PENDING_LINE),
)


def _part(text: str, heading: str) -> str:
    """The section under `heading`, to the next heading of its level or higher; "" when the
    heading is not there exactly once."""
    if text.split("\n").count(heading) != 1:
        return ""
    return p.packet_section(text, heading).rstrip("\n")


def opening_problems(text: str) -> list[str]:
    lines = text.split("\n")
    problems: list[str] = []
    if lines[:3] != [p.PACKET_TITLE, "", p.PACKET_OPENING]:
        problems.append("the packet does not open with its title and the agent-prepared opening")
    if [line for line in lines if line.startswith("# ")] != [p.PACKET_TITLE]:
        problems.append("the packet holds another top-level heading")
    if tuple(line for line in lines if line.startswith("## ")) != p.PACKET_HEADINGS:
        problems.append("the section headings are not PACKET_HEADINGS in order")
    return problems


def test_the_packet_opens_as_agent_prepared() -> None:
    text = p.committed_packet_text()
    assert opening_problems(text) == []
    assert p.PACKET_OPENING.startswith("Prepared by an agent. It rules on nothing.")
    assert len(p.PACKET_HEADINGS) == len(set(p.PACKET_HEADINGS)) == 7 + len(g.ITEM_IDS)
    assert p.PACKET_TITLE == "# Phase 55 -- v6.2 Closing Gate Review Packet"
    # Planted: the opening cut to its first sentence, a section heading dropped, a second title.
    cut = text.replace(p.PACKET_OPENING, "Prepared by an agent.", 1)
    assert opening_problems(cut) == [
        "the packet does not open with its title and the agent-prepared opening"
    ]
    dropped = text.replace("\n" + p.CODE_HEADING + "\n", "\n\n", 1)
    assert opening_problems(dropped) == ["the section headings are not PACKET_HEADINGS in order"]
    titled = text.replace("\n" + p.DISCLOSURES_HEADING + "\n", "\n# Ruled\n\n"
                          + p.DISCLOSURES_HEADING + "\n", 1)
    assert opening_problems(titled) == ["the packet holds another top-level heading"]


def disclosure_problems(text: str) -> list[str]:
    """Each quote, statement and token of the Disclosures section that is missing, and a
    carried-ids section without one FIG line per carried id."""
    section = _part(text, p.DISCLOSURES_HEADING)
    problems: list[str] = []
    try:
        quoted = [block.ident for block in p.find_quote_blocks(section)]
    except p.QuoteMarkerError as error:
        quoted = [str(error)]
    if quoted != list(DISCLOSURE_QUOTE_IDS):
        problems.append(f"the disclosure quotes are {quoted}")
    statements = (
        p.SC1_STATEMENT,
        p.EXPECTED_STATEMENT,
        p.KEEP_AWAKE_STATEMENT,
        p.CEILING_DISCLOSURE,
        p.GATE_TEST_STATEMENT,
        p.D55_07_STATEMENT,
        p.NOT_ASKED_STATEMENT,
    )
    lines = section.split("\n")
    problems += [f"statement absent: {s[:40]!r}" for s in statements if lines.count(s) != 1]
    problems += [f"token absent: {token!r}" for token in DISCLOSURE_TOKENS if token not in section]
    figs = {fig.name: fig.value for fig in p.fig_lines(section)}
    if figs != {"v61_packet_changed_lines": SC1_TOKEN, "gate_item_kinds": KINDS_TOKEN}:
        problems.append(f"the disclosure figures are {figs}")
    carried = [line for line in _part(text, p.CARRIED_HEADING).split("\n")
               if line.startswith("FIG carried_")]
    if len(carried) != CARRIED_ID_COUNT:
        problems.append(f"the carried-ids section holds {len(carried)} FIG lines")
    return problems


def test_the_disclosures_are_present() -> None:
    text = p.committed_packet_text()
    assert disclosure_problems(text) == []
    section = _part(text, p.DISCLOSURES_HEADING)
    blocks = {block.ident: packet46.unquote(block.lines) for block in p.find_quote_blocks(section)}
    assert D55_07_SELECTION in blocks["DISC-D55-07"]
    assert "--expected v62" in blocks["DISC-D55-02"]
    assert blocks["DISC-PROCEDURE"].startswith("appears in two runs; the failed set equals")
    assert "it cannot see free prose" in _part(text, p.CARRIED_HEADING)
    # Each disclosure figure's command, run as written, prints its value.
    figs = {fig.name: fig for fig in p.fig_lines(section)}
    sc1 = figs["v61_packet_changed_lines"]
    assert sc1.command == "git diff -U0 8e8c6c0773 HEAD -- tests/v61_closing_packet.py"
    hunks = _git_text(*sc1.command.split()[1:])
    starts = [line.split(" ")[1].split(",")[0].lstrip("-") for line in hunks.split("\n")
              if line.startswith("@@ ")]
    assert ",".join(starts) == sc1.value
    kinds = figs["gate_item_kinds"]
    assert kinds.command.startswith(PYTHON_C_PREFIX) and kinds.command.endswith('"')
    interpreter = p.REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    done = subprocess.run(
        [str(interpreter), "-c", kinds.command[len(PYTHON_C_PREFIX):-1]],
        cwd=p.REPO_ROOT, capture_output=True, check=True,
    )
    assert done.stdout.decode("utf-8").strip() == kinds.value == p.item_kind_token()
    # Planted: one quote dropped, one statement cut, one figure changed.
    lines = text.split("\n")
    begin = next(n for n, x in enumerate(lines) if "(quote DISC-W3):**" in x)
    no_w3 = "\n".join(lines[:begin] + lines[lines.index("**End of quote DISC-W3.**") + 1:])
    assert disclosure_problems(no_w3) == [
        f"the disclosure quotes are {list(DISCLOSURE_QUOTE_IDS[:-1])}"
    ]
    cut = text.replace(p.CEILING_DISCLOSURE, p.CEILING_DISCLOSURE[:-1], 1)  # tokens kept
    assert disclosure_problems(cut) == [f"statement absent: {p.CEILING_DISCLOSURE[:40]!r}"]
    changed = text.replace(f"= {SC1_TOKEN} |", "= 690,725,726 |", 1)
    assert len(disclosure_problems(changed)) == 1


def test_the_committed_packet_is_the_render_of_the_committed_inputs(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    text = p.committed_packet_text()
    assert text.startswith(p.PACKET_TITLE + "\n")
    data = p.blob_at(p.REPO_ROOT, "HEAD", g.PACKET_RELATIVE_PATH)
    rendered = p.render_packet(p.head_inputs())
    assert data == rendered.encode("utf-8") == text.encode("utf-8")
    assert b"\r" not in data
    assert data.endswith(b"\n") and not data.endswith(b"\n\n")
    assert packet46.packet_problems(text, rendered) == []
    # The carry texts are read at the last commit touching the packet.
    assert p.packet_commit() == _git_text("log", "-1", "--format=%H", "--", g.PACKET_RELATIVE_PATH)
    # Planted: one byte of a copy changed.
    index = rendered.index("It rules on nothing.")
    planted = rendered[:index] + "i" + rendered[index + 1:]
    assert len(planted) == len(rendered) and planted != rendered
    assert packet46.packet_problems(planted, rendered) == [
        f"line 3: {planted.split(chr(10))[2]!r} != {p.PACKET_OPENING!r}"
    ]
    # No commit touching the packet: head_inputs raises its named error.
    monkeypatch.setattr(p, "PACKET_RELATIVE_PATH", f"{g.PHASE_RELATIVE_DIR}/no-such-packet.md")
    with pytest.raises(p.PacketNotCommittedError):
        p.head_inputs()
    monkeypatch.undo()


def test_the_committed_packet_passes_every_sweep(monkeypatch: pytest.MonkeyPatch) -> None:
    text = p.committed_packet_text()
    inputs = p.head_inputs_without_carry()
    assert p.packet_problems(text, inputs=inputs, commit=p.packet_commit()) == []
    assert text.startswith(p.PACKET_TITLE + "\n")
    # The suite-dependent item sections and the three state-keyed sections follow the committed
    # suite state: pending before REC, rendered from the records after it (55-POSTREC-RULING.md).
    state = p.suite_state(inputs["record_json"], inputs["mismatch_text"])
    assert state in ("PENDING", "MEASURED", "MISMATCH")
    pending = state == "PENDING"
    for item in SUITE_ITEM_IDS:
        assert section_problems(item, _section_of(text, item), pending) == [], item
    for heading, line in PENDING_SECTIONS.items():
        part = _part(text, heading)
        assert (part == f"{heading}\n\n{line}") if pending else (part and line not in part), heading
    suite_line = p.MEASURED_INTRO if state == "MEASURED" else p.MISMATCH_STATEMENT
    measured = (suite_line, p.EMS_INTRO, p.RUN_INTRO)
    judges = JUDGES if pending else tuple((f, n, m) for (f, n, _), m in zip(JUDGES, measured))
    # The section judges sit outside SWEEP_FLAGS, each load-bearing in memory.
    assert not set(p.SECTION_JUDGE_FLAGS) & set(p.SWEEP_FLAGS)
    assert tuple(flag for flag, _, _ in JUDGES) == p.SECTION_JUDGE_FLAGS
    for flag, name, line in judges:
        tampered = text.replace(line, line + " Edited.", 1)
        assert tampered != text, flag

        def judged(found: list[str], prefix: str = name) -> list[str]:
            return [problem for problem in found if problem.startswith(f"{prefix}: ")]

        assert len(judged(p.packet_problems(tampered, inputs=inputs))) == 1, flag
        assert judged(p.packet_problems(tampered)) == [], flag  # no inputs, no judge
        monkeypatch.setattr(p, flag, False)
        assert judged(p.packet_problems(tampered, inputs=inputs)) == [], flag
        monkeypatch.undo()
    # The packet's own pinned line is an exact form: armed it is blanked; emptied, it is read.
    assert p.PACKET_PINNED_LINES == frozenset({p.CODE_HEADING})
    assert p.number_problems(p.CODE_HEADING, EMPTY_REFERENCES) == []
    assert p.number_problems(p.CODE_HEADING + " Again.", EMPTY_REFERENCES) != []
