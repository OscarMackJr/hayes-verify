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
