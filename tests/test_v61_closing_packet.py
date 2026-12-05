"""Phase 51 packet tests (51-05): the Phase 46 primitives by import, the FIG grammar and the
packet sweeps, each with an in-memory disarm leg (HGATE-01, D46-07, D46-10, research A5).

No test writes the packet and none states a developer ruling. Every planted text below is a
synthetic test input held in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v61_closing_packet.py
"""

from __future__ import annotations

import copy
import functools
import json
import re
import types
from typing import Any, Final

import pytest
import v6_closing_gate as g46
import v6_closing_packet as packet46
import v61_closing_gate as g
import v61_closing_packet as p

EMPTY_REFERENCES: Final[packet46.References] = packet46.References(
    frozenset(), frozenset(), frozenset()
)

# D70-01: the parent of the developer's 8091-B swap e1d67fed21, the last commit holding the
# 9477-B CLAUDE.md these pins describe; HEAD:CLAUDE.md is 8091 B since the swap and grows in
# Phase 73.
# D70-01 disclosure: the committed packet's sc4_exit figure reads
# `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`; these tests execute it with HEAD read as the
# pre-swap commit. The packet still describes the pre-swap state it recorded; no committed record
# changes.
CLAUDE_PRE_SWAP_COMMIT: Final[str] = "1673c996d801602c33cd48438fcc0d44299df653"
_REAL_BLOB_AT = p.blob_at
_REAL_SCOPE_SECTION = p.render_scope_section


def _pre_swap_blob_at(root, commit, path):
    pinned = CLAUDE_PRE_SWAP_COMMIT if (commit, path) == ("HEAD", "CLAUDE.md") else commit
    return _REAL_BLOB_AT(root, pinned, path)


def _pre_swap_sc4_exit(root=p.REPO_ROOT):
    return packet46._run_git(
        str(root), "diff", "--quiet", p.SC4_BASE, CLAUDE_PRE_SWAP_COMMIT, "--", "CLAUDE.md"
    )[0]


_SCOPE_REDIRECTS: Final[dict[str, object]] = {
    "blob_at": _pre_swap_blob_at,
    "sc4_exit": _pre_swap_sc4_exit,
}


def _pre_swap_scope_clone() -> types.FunctionType:
    """render_scope_section, cloned in memory over `_SCOPE_REDIRECTS` with CLAUDE.md read at the
    pre-swap commit; the module itself is never edited and p.blob_at / p.sc4_exit are never
    rebound (D70-01)."""
    return types.FunctionType(
        _REAL_SCOPE_SECTION.__code__,
        {**_REAL_SCOPE_SECTION.__globals__, **_SCOPE_REDIRECTS},
        "render_scope_section",
        _REAL_SCOPE_SECTION.__defaults__,
    )


def _pre_swap_scope_section(repository_root=p.REPO_ROOT):
    """render_scope_section, cloned in memory with CLAUDE.md read at the pre-swap commit; the
    module itself is never edited and p.blob_at / p.sc4_exit are never rebound (D70-01)."""
    return _pre_swap_scope_clone()(repository_root)


def _assert_clone_redirects() -> None:
    clone = _pre_swap_scope_clone()
    real = _REAL_SCOPE_SECTION.__globals__
    changed = {key for key in clone.__globals__ if clone.__globals__[key] is not real.get(key)}
    assert changed == {"blob_at", "sc4_exit"}
    assert clone.__globals__["blob_at"] is _pre_swap_blob_at
    assert clone.__globals__["sc4_exit"] is _pre_swap_sc4_exit


def test_the_scope_section_clone_redirects_the_names_the_real_function_reads(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """CR70-IN-03: the clone redirects exactly blob_at and sc4_exit, and nothing is rebound.
    CR71-IN-02 (R72-05): observes the clone actually built against an independently written
    key set, so a redirect added to or dropped from `_SCOPE_REDIRECTS` turns it red."""
    assert {"blob_at", "sc4_exit"} <= set(_REAL_SCOPE_SECTION.__code__.co_names)
    _assert_clone_redirects()
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(_SCOPE_REDIRECTS, "slice_quote", object())
        with pytest.raises(AssertionError) as caught:
            _assert_clone_redirects()
        with capsys.disabled():
            print(f"RED scope_redirects {caught.type.__name__}")
    _assert_clone_redirects()
    assert p.render_scope_section is _pre_swap_scope_section
    assert p.blob_at is _REAL_BLOB_AT


@pytest.fixture(autouse=True)
def _claude_pre_swap():
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(p, "render_scope_section", _pre_swap_scope_section)
        yield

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


# ---------------------------------------------------------------------------------------------
# 51-05 Task 2: the pure suite-figure judge (OD51-02, D51-07) and the F-stable EMS keying
# (D51-04, D51-05). The measurement record below is the committed Phase 45 record reshaped in
# memory with phase 51 and a synthetic run commit; no record of this phase exists or is written.
# ---------------------------------------------------------------------------------------------

PHASE45_RECORD_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-45.json"
SYNTHETIC_RUN_COMMIT: Final[str] = "51" * 20
SYNTHETIC_MISMATCH: Final[str] = (
    "# Synthetic mismatch record -- test input\n\n"
    f"**Run commit F:** {SYNTHETIC_RUN_COMMIT}\n\n"
    "```\nREFUSED union check: failed set differs: unexpected [] absent ['tests/x.py::test_y']\n"
    "```\n"
)
SUITE: Final[str] = p.SUITE_HEADING
EMS: Final[str] = p.EMS_HEADING


@functools.cache
def _phase45_text() -> str:
    return p.blob_at(p.REPO_ROOT, "HEAD", PHASE45_RECORD_PATH).decode("utf-8")


def _record(seconds: dict[str, float] | None = None) -> dict[str, Any]:
    record = json.loads(_phase45_text())
    record["phase"] = "51"
    run = record["runs"][-1]
    run["run_commit"] = SYNTHETIC_RUN_COMMIT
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
        ["# Synthetic packet", p.PACKET_OPENING, *sections, "## Last section", "Tail."]
    ) + "\n"


def _figs(section: str) -> list[tuple[str, str]]:
    return [(fig.name, fig.value) for fig in p.fig_lines(section)]


def test_the_suite_figure_judge_is_load_bearing() -> None:
    measured_json = _json(_record())
    assert p.SUITE_STATES == ("PENDING", "MEASURED", "MISMATCH")
    assert p.suite_state(None, None) == "PENDING"
    assert p.suite_state(measured_json, None) == "MEASURED"
    assert p.suite_state(None, SYNTHETIC_MISMATCH) == "MISMATCH"

    # PENDING: no measurement or mismatch record.
    pending_section = p.render_suite_section("PENDING", None, None)
    assert pending_section == f"{SUITE}\n\n{p.PENDING_LINE}"
    pending = _packet(pending_section)
    assert p.suite_figure_problems(pending, None, None) == []
    assert p.suite_figure_problems(pending, measured_json, None) == [
        f"{SUITE}: line 3: {p.PENDING_LINE!r} != {p.MEASURED_INTRO!r}"
    ]

    # MEASURED: every figure is a FIG line naming the record's blob and measure-record.
    measured_section = p.render_suite_section("MEASURED", measured_json, None)
    measured = _packet(measured_section)
    assert p.suite_figure_problems(measured, measured_json, None) == []
    assert p.fig_problems(measured_section) == []
    figs = dict(_figs(measured_section))
    assert len(figs) == 3 + 13 + 6 * 5 + 2
    assert figs["suite_run_commit"] == SYNTHETIC_RUN_COMMIT
    assert figs["suite_collected_total"] == "8586"
    assert figs["suite_failed_id_count"] == "13"
    assert figs["shard_3_seconds"] == "1648.17"
    assert figs["shard_6_skipped"] == "1"
    assert figs["suite_shards_at_or_over_ceiling"] == "none"
    blob = packet46.short(packet46.blob_id(measured_json.encode("utf-8")))
    for fig in p.fig_lines(measured_section):
        assert (fig.path, fig.ident) == (g.MEASURE_RELATIVE_PATH, blob), fig.name
        assert fig.command.startswith(p.MEASURE_TOOL + " "), fig.name
        assert f" --run-commit {SYNTHETIC_RUN_COMMIT} " in fig.command, fig.name
        assert " --phase 51 " in fig.command, fig.name

    # One shard's seconds changed by one digit is a problem.
    old = "FIG shard_3_seconds = 1648.17 |"
    assert measured.count(old) == 1
    tampered = measured.replace(old, "FIG shard_3_seconds = 1648.18 |")
    found = p.suite_figure_problems(tampered, measured_json, None)
    assert len(found) == 1 and "1648.18" in found[0] and "1648.17" in found[0]

    # A shard at 3600.5 s is carried exactly as measured and is in the ceiling list (D51-07).
    over_json = _json(_record({"shard-4": 3600.5}))
    over_section = p.render_suite_section("MEASURED", over_json, None)
    over_figs = dict(_figs(over_section))
    assert over_figs["shard_4_seconds"] == "3600.5"
    assert over_figs["suite_shards_at_or_over_ceiling"] == "shard-4"
    over = _packet(over_section)
    assert p.suite_figure_problems(over, over_json, None) == []
    assert p.suite_figure_problems(measured, over_json, None) != []
    claimed = over.replace(
        "FIG suite_shards_at_or_over_ceiling = shard-4 |",
        "FIG suite_shards_at_or_over_ceiling = none |",
    )
    assert claimed != over
    assert p.suite_figure_problems(claimed, over_json, None) != []
    unlisted = _record({"shard-4": 3600.5})
    unlisted["runs"][-1]["shards_at_or_over_ceiling"] = []
    assert p.suite_figure_problems(over, _json(unlisted), None) == [
        f"{SUITE}: the record's ceiling list is not its shards at or over the ceiling"
    ]

    # MISMATCH: the mismatch record quoted whole, cited by its blob id (D51-06).
    mismatch_section = p.render_suite_section("MISMATCH", None, SYNTHETIC_MISMATCH)
    assert p.MISMATCH_STATEMENT in mismatch_section
    (block,) = p.find_quote_blocks(mismatch_section)
    assert (block.ident, block.path, block.where) == (
        p.MISMATCH_QUOTE_ID, g.MISMATCH_RELATIVE_PATH, "1"
    )
    assert block.commit == packet46.short(packet46.blob_id(SYNTHETIC_MISMATCH.encode("utf-8")))
    assert packet46.unquote(block.lines) == SYNTHETIC_MISMATCH.rstrip("\n")
    mismatch = _packet(mismatch_section)
    assert p.suite_figure_problems(mismatch, None, SYNTHETIC_MISMATCH) == []
    assert p.suite_figure_problems(mismatch, measured_json, None) != []
    assert p.suite_figure_problems(pending, None, SYNTHETIC_MISMATCH) != []

    # Both records present, and a record of another phase, are problems.
    assert p.suite_figure_problems(measured, measured_json, SYNTHETIC_MISMATCH) == [
        f"{SUITE}: both the measurement record and the mismatch record are present"
    ]
    assert p.suite_figure_problems(measured, _phase45_text(), None) == [
        f"{SUITE}: the measurement record's phase is not 51"
    ]
    assert p.suite_figure_problems(_packet(), None, None) == [
        f"{SUITE}: the packet holds it 0 times"
    ]

    # The rendered sections pass every packet sweep; the mismatch quote's blob is checked at
    # HEAD, where no mismatch record exists, so only the blocks sweep reports it here.
    assert _problems(pending) == []
    assert _problems(measured) == []
    assert _problems(over) == []
    assert [found for found in _problems(mismatch) if not found.startswith("blocks: ")] == []
    path = g.EMS_RECORD_RELATIVE_PATH
    data = p.blob_at(p.REPO_ROOT, "HEAD", path)
    lines = p.blob_quote_lines("EMS-WHOLE", path, data)
    assert p.block_problems("\n".join(lines), blob_quotes={"EMS-WHOLE": path}) == []
    changed = [lines[0], lines[1] + " (changed)", *lines[2:]]
    assert p.block_problems("\n".join(changed), blob_quotes={"EMS-WHOLE": path}) == [
        "quote EMS-WHOLE: body differs from its source at HEAD"
    ]
    grown = data + b"x\n"
    other = p.blob_quote_lines("EMS-WHOLE", path, grown)
    wrong = packet46.short(packet46.blob_id(grown))
    assert p.block_problems("\n".join(other), blob_quotes={"EMS-WHOLE": path}) == [
        f"quote EMS-WHOLE: {wrong} is not the blob of {path} at HEAD",
        "quote EMS-WHOLE: body differs from its source at HEAD",
    ]


def test_the_packet_renders_identically_before_and_after_ems_record_1() -> None:
    ems = p.ems_check()
    printed = [ems.SIM_HEAD, ems.SIM_BRANCH, ems.SIM_COUNT]
    before = ems._text(ems._not_performed(), ems._not_performed())
    after = ems._text(ems._taken(printed), ems._not_performed())
    assert ems.check(before)[0] == ["RECORD 1 NOT PERFORMED", "RECORD 2 NOT PERFORMED"]
    assert ems.check(after)[0] == ["RECORD 1 TAKEN", "RECORD 2 NOT PERFORMED"]
    assert before != after

    state = p.suite_state(None, None)
    assert (state, p.ems_section_state(state)) == ("PENDING", "PENDING")
    rendered = {
        name: _packet(
            p.render_suite_section(state, None, None), p.render_ems_section(state, record)
        ).encode("utf-8")
        for name, record in (("before", before), ("after", after))
    }
    assert rendered["before"] == rendered["after"]
    assert p.render_ems_section(state, after) == f"{EMS}\n\n{p.EMS_PENDING_LINE}"

    packet = rendered["before"].decode("utf-8")
    committed = p.blob_at(p.REPO_ROOT, "HEAD", g.EMS_RECORD_RELATIVE_PATH)
    for record in (before, after, committed):
        assert p.suite_figure_problems(packet, None, None) == []
        assert p.ems_figure_problems(packet, None, None, record) == []
    assert _problems(packet) == []

    # The EMS section moves only once a suite record is committed.
    measured_json = _json(_record())
    found = p.ems_figure_problems(packet, measured_json, None, after)
    assert len(found) == 1 and found[0].startswith(f"{EMS}: the EMS record check reports ")


def test_the_ems_section_quotes_the_committed_check_verdict() -> None:
    ems = p.ems_check()
    printed = [ems.SIM_HEAD, ems.SIM_BRANCH, ems.SIM_COUNT]
    taken = ems._taken(printed)
    equal = ems._text(taken, copy.copy(taken))
    differ = ems._text(taken, ems._taken([b"3" * 40, ems.SIM_BRANCH, ems.SIM_COUNT]))
    assert ems.check(equal, p.EMS_REQUIRED) == (
        ["RECORD 1 TAKEN", "RECORD 2 TAKEN", "RECORDS EQUAL"], []
    )
    head_diff = f"'{'1' * 40}'->'{'3' * 40}'"
    measured_json = _json(_record())
    suite = p.render_suite_section("MEASURED", measured_json, None)

    for record, verdict, rows in (
        (equal, "RECORDS EQUAL", [("ems_verdict", "RECORDS_EQUAL")]),
        (differ, "RECORDS DIFFER",
         [("ems_verdict", "RECORDS_DIFFER"), ("ems_differs_head", head_diff)]),
    ):
        assert ems.check(record, p.EMS_REQUIRED)[0][2] == verdict
        section = p.render_ems_section("MEASURED", record)
        assert _figs(section) == rows
        for fig in p.fig_lines(section):
            ident = packet46.short(packet46.blob_id(record))
            assert (fig.path, fig.ident) == (g.EMS_RECORD_RELATIVE_PATH, ident)
            assert fig.command == p.EMS_COMMAND
        assert (p.EMS_DIFFER_STATEMENT in section) == (verdict == "RECORDS DIFFER")
        packet = _packet(suite, section)
        assert p.ems_figure_problems(packet, measured_json, None, record) == []
        assert _problems(packet) == []

    packet_equal = _packet(suite, p.render_ems_section("MEASURED", equal))
    assert p.ems_figure_problems(packet_equal, measured_json, None, differ) != []
    packet_differ = _packet(suite, p.render_ems_section("MEASURED", differ))
    dropped = "\n".join(
        line for line in packet_differ.split("\n") if not line.startswith("FIG ems_differs_")
    )
    assert dropped != packet_differ
    assert p.ems_figure_problems(dropped, measured_json, None, differ) != []

    # MISMATCH compares the records too; a record not taken is a problem once compared.
    mismatch = _packet(
        p.render_suite_section("MISMATCH", None, SYNTHETIC_MISMATCH),
        p.render_ems_section("MISMATCH", equal),
    )
    assert p.ems_figure_problems(mismatch, None, SYNTHETIC_MISMATCH, equal) == []
    one_only = ems._text(taken, ems._not_performed())
    found = p.ems_figure_problems(packet_equal, measured_json, None, one_only)
    assert len(found) == 1 and found[0].startswith(f"{EMS}: the EMS record check reports ")


# ---------------------------------------------------------------------------------------------
# 51-06 Task 3: the per-item sections (HGATE-01, SC1, D46-07). Each covered id is quoted from its
# source with its outcome line; the title, covered ids and question are gate-derived blocks. The
# planted defects below are edits of in-memory copies of the rendered text.
# ---------------------------------------------------------------------------------------------

PLAN_QUALIFIERS: Final[tuple[str, ...]] = (
    "fixed in Phase 51 (51-01)",
    "closed by record",
    "accepted by developer ruling",
    "carried open by developer ruling",
    "open, carried by developer ruling R50-30",
    "orchestrator pick, not a developer ruling",
    "agent reading, not confirmed by the developer",
    "developer's own uncommitted change",
)
Q11_LABEL: Final[str] = "(orchestrator under R44-95)"


@functools.cache
def _sections() -> str:
    return p.render_item_sections()


@functools.cache
def _section_sweep() -> tuple[str, ...]:
    return tuple(p.packet_problems(_sections()))


def _section_of(text: str, item: str) -> str:
    lines = text.split("\n")
    heading = p.SECTION_HEADING_PREFIX + item
    if lines.count(heading) != 1:
        return ""
    first = lines.index(heading)
    prefix = p.SECTION_HEADING_PREFIX
    rest = [n for n in range(first + 1, len(lines)) if lines[n].startswith(prefix)]
    return "\n".join(lines[first:rest[0] if rest else len(lines)]).rstrip("\n")


def _end_line(lines: list[str], kind: str, ident: str) -> int:
    marker = f"**End of {kind} {ident}.**"
    return lines.index(marker) if marker in lines else -1


def section_coverage_problems(text: str) -> list[str]:
    """Each item's section holds its three gate-derived blocks and, for each id of COVERS[item]
    in COVERS order, its quote (and outcome-record quote) followed by its one outcome line."""
    problems: list[str] = []
    for item in g.ITEM_IDS:
        section = _section_of(text, item)
        if not section:
            problems.append(f"{item}: no single section")
            continue
        lines = section.split("\n")
        blocks = p.find_quote_blocks(section)
        derived = [block.ident for block in blocks if block.kind == "derived"]
        if derived != [p.gate_derived_id(field, item) for field in p.GATE_DERIVED_FIELDS]:
            problems.append(f"{item}: gate-derived blocks {derived}")
        quoted = [block.ident for block in blocks if block.ident.startswith("ID-")]
        if quoted != [p.quote_id(ident) for ident in g.COVERS[item]]:
            problems.append(f"{item}: quoted ids are not COVERS[{item}] in order")
        for label in (p.COVERS_LABEL, p.QUESTION_LABEL):
            if lines.count(label) != 1:
                problems.append(f"{item}: {label} occurs {lines.count(label)} times")
        for ident in g.COVERS[item]:
            end = _end_line(lines, "quote", p.quote_id(ident))
            if ident in p.OUTCOME_RECORD_QUOTES:
                out = _end_line(lines, "quote", p.quote_id(ident, "OUT"))
                end = out if out == -1 or out > end else -1
            row = p.OUTCOME_ROWS[ident]
            expected = p.outcome_line(row[1], row[2])
            if end == -1 or end + 1 >= len(lines) or lines[end + 1] != expected:
                problems.append(f"{item}: {ident} is not quoted with its outcome line")
    return problems


def test_every_item_section_quotes_each_covered_id() -> None:
    text = _sections()
    assert section_coverage_problems(text) == []
    covered = [ident for item in g.ITEM_IDS for ident in g.COVERS[item]]
    assert sorted(covered + list(g.DISCLOSURE_ONLY)) == sorted(p.OUTCOME_ROWS)
    assert len(p.ID_OUTCOMES) == len(p.OUTCOME_ROWS) == 216
    assert len(p.ITEM_QUOTES) == 216 + len(p.OUTCOME_RECORD_QUOTES)
    assert set(p.OUTCOME_RECORD_QUOTES) <= {
        row[0] for row in p.ID_OUTCOMES if row[3] == p.DEBT_PATH
    }
    # Planted: R50-27's quote dropped, and two ids of one item swapped.
    lines = text.split("\n")
    begin = next(n for n, line in enumerate(lines) if "(quote ID-R50-27):**" in line)
    end = _end_line(lines, "quote", "ID-R50-27")
    dropped = "\n".join(lines[:begin] + lines[end + 1:])
    assert section_coverage_problems(dropped) == [
        "SELFKEY: quoted ids are not COVERS[SELFKEY] in order",
        "SELFKEY: R50-27 is not quoted with its outcome line",
    ]
    first, second = (p.quote_id(ident) for ident in g.COVERS["IN48"][:2])
    swapped = text.replace(f"quote {first})", "quote SWAP)")
    swapped = swapped.replace(f"quote {first}.", "quote SWAP.")
    swapped = swapped.replace(f"quote {second})", f"quote {first})")
    swapped = swapped.replace(f"quote {second}.", f"quote {first}.")
    swapped = swapped.replace("quote SWAP)", f"quote {second})")
    swapped = swapped.replace("quote SWAP.", f"quote {second}.")
    assert "IN48: quoted ids are not COVERS[IN48] in order" in section_coverage_problems(swapped)


def test_every_quote_block_equals_its_source(monkeypatch: pytest.MonkeyPatch) -> None:
    text = _sections()
    blocks = p.find_quote_blocks(text)
    quotes = [block for block in blocks if block.kind == "quote"]
    derived = [block for block in blocks if block.kind == "derived"]
    assert [block.ident for block in quotes] == [
        quote
        for item in g.ITEM_IDS
        for ident in g.COVERS[item]
        for quote in (p.quote_id(ident), p.quote_id(ident, "OUT"))
        if quote in p.ITEM_QUOTES
    ]
    assert len(quotes) == len(p.ITEM_QUOTES) - len(g.DISCLOSURE_ONLY)
    assert len(derived) == len(g.ITEM_IDS) * len(p.GATE_DERIVED_FIELDS)
    assert all(p.QUOTES[ident] == p.ITEM_QUOTES[ident] for ident in p.ITEM_QUOTES)
    assert [problem for problem in _section_sweep() if problem.startswith("blocks: ")] == []
    # Planted, on the SELFKEY section: one byte of a quote body, one byte of a derived body.
    section = p.render_item_section("SELFKEY")
    assert p.block_problems(section) == []
    quote_body = "> - R50-27-SELF-KEY An open Critical"
    assert section.count(quote_body) == 1
    edited = section.replace(quote_body, "> - R50-27-SELF-KEY An open critical")
    assert p.block_problems(edited) == [
        "quote ID-R50-27: body differs from its source at cited commit",
        "quote ID-R50-27: body differs from its source at HEAD",
    ]
    title = "> " + g.ITEM_TITLES["SELFKEY"]
    edited = section.replace(title, title[:-1] + title[-1].upper())
    assert p.block_problems(edited) == [  # the question line starts with the title
        "derived TITLE-SELFKEY: body differs from the gate module",
        "derived QUESTION-SELFKEY: body differs from the gate module",
    ]
    unknown = section.replace("by gate:TITLE[SELFKEY]", "by regex:TITLE[SELFKEY]")
    assert p.block_problems(unknown) == [p.DERIVED_PROBLEM.format(name="derived TITLE-SELFKEY")]
    # The v6.1 derived kind is load-bearing: disarmed, every derived block is a problem again.
    monkeypatch.setattr(p, "DERIVED_ARMED", False)
    assert p.block_problems(section) == [
        p.DERIVED_PROBLEM.format(name=f"derived {p.gate_derived_id(field, 'SELFKEY')}")
        for field in p.GATE_DERIVED_FIELDS
    ]
    monkeypatch.undo()
    assert p.block_problems(section) == []


def test_each_item_states_one_outcome_per_id() -> None:
    assert p.OUTCOME_WORDS == ("fixed", "recorded", "developer-accepted")
    assert set(PLAN_QUALIFIERS) <= set(p.OUTCOME_QUALIFIERS)
    assert len(set(p.OUTCOME_QUALIFIERS)) == len(p.OUTCOME_QUALIFIERS)
    assert {p.fixed_under(requirement) for requirement in p.FIX_REQUIREMENTS} <= set(
        p.OUTCOME_QUALIFIERS
    )
    assert p.assessment_problems("\n".join(p.OUTCOME_QUALIFIERS)) == []
    text = _sections()
    outcome_lines: list[str] = []
    for item in g.ITEM_IDS:
        found = [
            line
            for line in _section_of(text, item).split("\n")
            if line.startswith(p.OUTCOME_PREFIX)
        ]
        assert len(found) == len(g.COVERS[item]), item
        outcome_lines += found
    for line in outcome_lines:
        outcome, _, qualifier = line.removeprefix(p.OUTCOME_PREFIX).partition(p.OUTCOME_SEPARATOR)
        assert outcome in p.OUTCOME_WORDS, line
        assert qualifier in p.OUTCOME_QUALIFIERS, line
    assert p.assessment_problems("\n".join(outcome_lines)) == []
    assert p.assessment_problems(p.outcome_line("recorded", "harmless")) == [
        "assessment word: harmless"
    ]
    rows = p.OUTCOME_ROWS
    # OD51-01: the R50-30 rows are quoted open.
    for ident in ("T-50-114", "T-50-115", "T-50-122"):
        assert rows[ident][1:3] == ("recorded", "open, carried by developer ruling R50-30")
    # R51-04, D51-13: the twelve further picks and the eight Q11 picks are orchestrator picks.
    q11 = [g.COVERS[item][0] for item in g.Q11_ITEMS]
    for ident in (*g.R51_04_PICKS, *q11):
        assert rows[ident][1:3] == ("recorded", "orchestrator pick, not a developer ruling")
    for item in g.Q11_ITEMS:
        body = "\n".join(p._quote_lines(p.quote_id(g.COVERS[item][0])))
        assert (Q11_LABEL in body) == (item != "Q_R44_118"), item
    assert rows["W4"][1:3] == ("recorded", "developer's own uncommitted change")
    # SELFKEY: fixed in 51-01, the earliest commit holding the allowlist rule.
    assert rows["R50-27"][1:3] == ("fixed", "fixed in Phase 51 (51-01)")
    commit = p.earliest_commit_holding(p.REPO_ROOT, p.SELFKEY_FIX_PATH, p.SELFKEY_FIX_MARKER)
    subject = packet46._git_out(p.REPO_ROOT, "log", "-1", "--format=%s", commit)
    assert subject.decode("utf-8").startswith(f"test({p.SELFKEY_FIX_PLAN}): ")


def test_the_item_sections_pass_every_packet_sweep() -> None:
    assert list(_section_sweep()) == []


def test_the_pinned_form_blanking_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    pinned = "\n".join(
        [
            p.SECTION_HEADING_PREFIX + "G_V60_GATE",
            p.outcome_line("developer-accepted", "accepted by developer ruling"),
            p.outcome_line("fixed", "fixed in Phase 51 (51-01)"),
        ]
    )
    loose = "\n".join(
        [
            p.SECTION_HEADING_PREFIX + "G_V60_GATE and more",
            p.outcome_line("developer-accepted", "accepted by developer ruling") + " today",
            p.outcome_line("fixed", "fixed in Phase 51 (51-02)"),
        ]
    )
    expected = [
        "numbers: line 1: unmeasured number: ## Section G_V60_GATE",
        (
            "numbers: line 3: unmeasured number: **Outcome (agent-prepared reading):** fixed -- "
            "fixed in Phase 51 (51-01)"
        ),
        "no-ruling: ruling claim: developer-accepted",
        "no-ruling: ruling claim: accepted by developer",
    ]
    assert _problems(pinned) == []
    assert len(_problems(loose)) == 4
    monkeypatch.setattr(p, "PINNED_FORMS_ARMED", False)
    assert _problems(pinned) == expected
    monkeypatch.undo()
    assert _problems(pinned) == []


# ---------------------------------------------------------------------------------------------
# 51-07 Task 2: the packet as written, bound byte for byte to the renderer, swept whole, every
# figure traced, the freeze facts, the questions, the Q11 section and the disclosures (HGATE-01,
# SC1, D46-07..D46-10, D51-03, D51-12, D51-13, R51-04). The packet and the records are read from
# the working tree, as the renderer reads them: at a clean HEAD they are the committed bytes, and
# 51-08 and 51-10 run this file after write_packet() and before their commit.
# ---------------------------------------------------------------------------------------------

FIG_KINDS: Final[dict[str, tuple[str, ...]]] = {
    "scope": ("sc4_",),
    "suite": ("suite_", "shard_"),
    "ems": ("ems_",),
    "freeze": ("htst_04_", "newest_review_"),
}
FIG_COMMANDS: Final[tuple[str, ...]] = ("git ", "./.venv/Scripts/python.exe ")
# A commit that ticks HTST-03 and a review file with `  critical: 0` in its frontmatter: the
# positive leg of the freeze check, run with the tick, name and directory rebound in memory.
HTST_03_TICK: Final[str] = "5e125e911c"
P50_DIR: Final[str] = ".planning/phases/50-test-governance-expected-failures-nyquist"
P50_REVIEW: Final[str] = "50-REVIEW-R3.md"
R44_95_HEADING: Final[str] = "## R44-95, developer message (verbatim)"
R44_95_APPLIED: Final[str] = (
    '"Orchestrator selection under R44-95 (the recommended option)", never as a developer '
    "selection."
)
Q11_PICK_SENTENCE: Final[str] = "is an orchestrator pick under R44-95, not a developer ruling"
DISCLOSURE_TOKENS: Final[tuple[str, ...]] = (
    "`tests/demo3_run_request_draft.py`",
    "No agent edits, stages, commits or reverts either file",
    "They are orchestrator decisions, not developer rulings",
)


def _packet_bytes() -> bytes:
    return p.PACKET_PATH.read_bytes()


def _packet_text() -> str:
    return _packet_bytes().decode("utf-8")


@functools.cache
def _rendered() -> str:
    return p.render_packet()


@functools.cache
def _whole_sweep(text: str) -> tuple[str, ...]:
    return tuple(p.packet_problems(text))


def _part(text: str, heading: str) -> str:
    """The section under `heading`, to the next heading of its level or higher; "" when the
    heading is not there exactly once."""
    if text.split("\n").count(heading) != 1:
        return ""
    return packet46.packet_section(text, heading).rstrip("\n")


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
    text = _packet_text()
    assert p.PACKET_OPENING.startswith("Prepared by an agent. It rules on nothing.")
    assert opening_problems(text) == []
    assert len(p.PACKET_HEADINGS) == len(set(p.PACKET_HEADINGS)) == 7 + len(g.ITEM_IDS)
    # Planted: the opening cut to its first sentence, and one section heading dropped.
    cut = text.replace(p.PACKET_OPENING, "Prepared by an agent.", 1)
    assert opening_problems(cut) == [
        "the packet does not open with its title and the agent-prepared opening"
    ]
    dropped = text.replace("\n" + p.Q11_HEADING + "\n", "\n\n", 1)
    assert opening_problems(dropped) == ["the section headings are not PACKET_HEADINGS in order"]


def test_review_packet_is_the_renderers_output() -> None:
    data = _packet_bytes()
    rendered = _rendered()
    assert data == rendered.encode("utf-8")
    assert b"\r" not in data
    assert data.endswith(b"\n") and not data.endswith(b"\n\n")
    assert packet46.packet_problems(data.decode("utf-8"), rendered) == []
    # Planted: one byte of a rendered copy changed.
    index = rendered.index("It rules on nothing.")
    planted = rendered[:index] + "i" + rendered[index + 1:]
    assert len(planted) == len(rendered) and planted != rendered
    assert packet46.packet_problems(planted, rendered) == [
        f"line 3: {planted.split(chr(10))[2]!r} != {p.PACKET_OPENING!r}"
    ]


def test_the_committed_packet_passes_every_sweep(monkeypatch: pytest.MonkeyPatch) -> None:
    assert list(_whole_sweep(_packet_text())) == []
    # The packet's own two pinned lines are exact forms: armed they are blanked; with the set
    # emptied in memory both are number problems again; any other text on them stays swept.
    pinned = "\n".join(sorted(p.PACKET_PINNED_LINES))
    assert p.PACKET_PINNED_LINES == frozenset({p.Q11_HEADING, p.FREEZE_PENDING_LINE})
    assert p.number_problems(pinned, EMPTY_REFERENCES) == []
    assert p.number_problems(p.FREEZE_PENDING_LINE + " Again.", EMPTY_REFERENCES) != []
    assert p.number_problems(p.Q11_HEADING + "A", EMPTY_REFERENCES) != []
    monkeypatch.setattr(p, "PACKET_PINNED_LINES", frozenset())
    assert p.number_problems(pinned, EMPTY_REFERENCES) == [
        f"line {number}: unmeasured number: {line}"
        for number, line in enumerate(pinned.split("\n"), 1)
    ]
    monkeypatch.undo()
    assert p.number_problems(pinned, EMPTY_REFERENCES) == []


def fig_kind(name: str) -> str | None:
    kinds = [kind for kind, prefixes in FIG_KINDS.items() if name.startswith(prefixes)]
    return kinds[0] if len(kinds) == 1 else None


def _object_type(ident: str) -> str | None:
    code, out = packet46._run_git(str(p.REPO_ROOT), "cat-file", "-t", ident)
    return out.decode("ascii").strip() if code == 0 else None


def fig_source_problems(text: str) -> list[str]:
    """Each FIG line of a known kind names a venv or git command, and its source exists at its
    named object: a commit that holds the path, or the blob of the path at HEAD or on disk."""
    problems: list[str] = []
    for fig in p.fig_lines(text):
        if fig_kind(fig.name) is None:
            problems.append(f"{fig.name}: no FIG kind")
            continue
        if not fig.command.startswith(FIG_COMMANDS):
            problems.append(f"{fig.name}: the command is neither git nor the venv interpreter")
        if _object_type(fig.ident) == "commit":
            code, _ = packet46._run_git(str(p.REPO_ROOT), "cat-file", "-e",
                                        f"{fig.ident}:{fig.path}")
            if code != 0:
                problems.append(f"{fig.name}: {fig.path} is not at commit {fig.ident}")
            continue
        blobs: list[str] = []
        head = g._committed_blob(
            CLAUDE_PRE_SWAP_COMMIT if fig.path == "CLAUDE.md" else "HEAD", fig.path
        )
        if head is not None:
            blobs.append(packet46.short(packet46.blob_id(head)))
        if (p.REPO_ROOT / fig.path).exists():
            blobs.append(packet46.short(packet46.blob_id((p.REPO_ROOT / fig.path).read_bytes())))
        if fig.ident not in blobs:
            problems.append(f"{fig.name}: {fig.ident} is not the blob of {fig.path}")
    return problems


def _suite_values(record_json: str) -> dict[str, str]:
    record = json.loads(record_json)
    runs = [run for run in record["runs"] if run["pass"] == record["measured_pass"]]
    run = runs[0]
    return {
        "suite_run_commit": run["run_commit"],
        "suite_collected_total": str(run["collected_total"]),
        "suite_failed_id_count": str(len(run["failed_ids"])),
    }


def fig_value_problems(
    text: str, record_json: str | None, ems_record: bytes
) -> tuple[list[str], set[str]]:
    """The first FIG line of each kind present, its value recomputed from its source by its own
    command (git), or from the record it names; returns the problems and the kinds checked."""
    problems: list[str] = []
    checked: set[str] = set()
    for fig in p.fig_lines(text):
        kind = fig_kind(fig.name)
        if kind is None or kind in checked:
            continue
        checked.add(kind)
        if kind == "scope":
            argv = fig.command.split(" ")[1:]
            if fig.path == "CLAUDE.md":
                # D70-01 disclosure: HEAD in the packet's command is read as the pre-swap commit.
                argv = [CLAUDE_PRE_SWAP_COMMIT if token == "HEAD" else token for token in argv]
            code, _ = packet46._run_git(str(p.REPO_ROOT), *argv)
            if str(code) != fig.value:
                problems.append(f"{fig.name}: the command exits {code}, not {fig.value}")
        elif kind == "suite":
            values = {} if record_json is None else _suite_values(record_json)
            if values.get(fig.name) != fig.value:
                problems.append(f"{fig.name}: {fig.value} is not the record's value")
        elif kind == "ems":
            report, found = p.ems_check().check(ems_record, p.EMS_REQUIRED)
            if found or report[2].replace(" ", "_") != fig.value:
                problems.append(f"{fig.name}: {fig.value} is not the EMS check verdict")
        else:
            code, out = packet46._run_git(str(p.REPO_ROOT), *fig.command.split(" ")[1:])
            if code != 0 or (fig.name.startswith("htst_04_") and p.HTST_TICK_ADDED
                             not in out.decode("utf-8", "replace")):
                problems.append(f"{fig.name}: the command does not show the HTST-04 tick")
    return problems, checked


def test_every_figure_traces_to_its_source() -> None:
    text = _packet_text()
    record_json, _, ems_record = p.suite_inputs()
    figs = p.fig_lines(text)
    assert figs and len({fig.name for fig in figs}) == len(figs)
    assert p.fig_problems(p.scannable_text(text)) == []
    assert fig_source_problems(text) == []
    problems, checked = fig_value_problems(text, record_json, ems_record)
    assert problems == []
    assert checked == {fig_kind(fig.name) for fig in figs}
    assert "scope" in checked
    sc4 = next(fig for fig in figs if fig.name == "sc4_exit")
    assert (sc4.value, sc4.command) == ("0", p.SC4_COMMAND)
    # In memory: a measured suite section from a synthetic record recomputes its value, and a
    # changed value does not.
    synthetic = _json(_record())
    section = p.render_suite_section("MEASURED", synthetic, None)
    assert fig_value_problems(section, synthetic, b"")[0] == []
    wrong = section.replace(f"= {SYNTHETIC_RUN_COMMIT} |", "= " + "52" * 20 + " |", 1)
    assert fig_value_problems(wrong, synthetic, b"")[0] == [
        f"suite_run_commit: {'52' * 20} is not the record's value"
    ]
    # Planted: a FIG line with its command removed is no figure, and is a problem.
    line = next(row for row in text.split("\n") if row.startswith("FIG sc4_exit = "))
    planted = text.replace(line, line.split(" | command: ")[0], 1)
    assert "sc4_exit" not in {fig.name for fig in p.fig_lines(planted)}
    assert [problem for problem in p.fig_problems(planted) if "without a command" in problem]


def test_the_suite_figures_equal_the_measurement_record() -> None:
    text = _packet_text()
    record_json, mismatch_text, ems_record = p.suite_inputs()
    state = p.suite_state(record_json, mismatch_text)
    assert p.suite_figure_problems(text, record_json, mismatch_text) == []
    assert p.ems_figure_problems(text, record_json, mismatch_text, ems_record) == []
    lines = text.split("\n")
    assert lines.count(p.PENDING_LINE) == (1 if state == "PENDING" else 0)
    assert lines.count(p.EMS_PENDING_LINE) == (1 if state == "PENDING" else 0)
    # Planted, whatever the state: a line added to the suite section.
    section = _part(text, p.SUITE_HEADING)
    planted = text.replace(section, section + "\nOne more line.", 1)
    assert p.suite_figure_problems(planted, record_json, mismatch_text) != []


def _ledger(*lines: str) -> str:
    return "\n".join(["# Synthetic ledger -- test input", "", *lines, ""])


def test_the_freeze_facts_are_pending_or_verified(monkeypatch: pytest.MonkeyPatch) -> None:
    assert p.freeze_fact_problems() == []
    text = _packet_text()
    assert _part(text, p.FREEZE_HEADING) == p.render_freeze_section()
    ticks, rounds = p.freeze_facts()
    assert (len(ticks), len(rounds)) in ((0, 0), (1, 1))
    assert text.split("\n").count(p.FREEZE_PENDING_LINE) == (0 if ticks else 1)
    tick = packet46._git_out(p.REPO_ROOT, "rev-parse", HTST_03_TICK).decode("ascii").strip()
    tick_line = p.HTST_TICK_LABEL + tick
    round_line = p.REVIEW_ROUND_LABEL + P50_REVIEW
    one = "freeze: one freeze fact is recorded without the other"
    assert p.freeze_fact_problems(_ledger()) == []
    assert p.freeze_fact_problems(_ledger(tick_line)) == [one]
    assert p.freeze_fact_problems(_ledger(round_line)) == [one]
    with pytest.raises(p.QuoteMarkerError):
        p.render_freeze_section(_ledger(tick_line))
    assert p.freeze_fact_problems(_ledger(tick_line, tick_line, round_line)) == [
        "freeze: the HTST-04 tick commit is recorded 2 times"
    ]
    malformed = _ledger(p.HTST_TICK_LABEL + "abc", p.REVIEW_ROUND_LABEL + "../x.md")
    assert p.freeze_fact_problems(malformed) == [
        "freeze: the tick commit 'abc' is not a full commit",
        "freeze: the review round '../x.md' is not a phase-dir file name",
    ]
    both = _ledger(tick_line, round_line)
    assert p.freeze_fact_problems(both) == [
        f"freeze: {tick} does not add the HTST-04 tick once",
        f"freeze: the review round '{P50_REVIEW}' is not a phase-dir file name",
    ]
    # The positive leg: the HTST-03 tick and a phase 50 review rebound in memory verify, and
    # render two well-formed FIG lines in place of the pending line.
    monkeypatch.setattr(p, "HTST_TICK_ADDED", "+- [x] **HTST-03**")
    monkeypatch.setattr(p, "_REVIEW_NAME_RE", re.compile(r"50-[A-Za-z0-9-]+\.md"))
    monkeypatch.setattr(g, "PHASE_RELATIVE_DIR", P50_DIR)
    assert p.freeze_fact_problems(both) == []
    rendered = p.render_freeze_section(both)
    assert p.FREEZE_PENDING_LINE not in rendered
    assert [fig.name for fig in p.fig_lines(rendered)] == [
        "htst_04_tick_commit", "newest_review_round_open_c"
    ]
    assert p.fig_problems(rendered) == []
    assert fig_source_problems(rendered) == []
    critical = _ledger(tick_line, p.REVIEW_ROUND_LABEL + "50-REVIEW.md")
    assert p.freeze_fact_problems(critical) == [
        "freeze: 50-REVIEW.md has no single `critical: 0` line"
    ]
    monkeypatch.undo()
    assert p.freeze_fact_problems(both) != []


def question_problems(section: str) -> list[str]:
    """The ASK blocks in ASK_CALLS order under their call headings, each holding its pinned
    header, question, labels and descriptions, and the intro sentences each once."""
    problems: list[str] = []
    lines = section.split("\n")
    calls = [line for line in lines if line.startswith("### ")]
    if calls != [f"### Call {number}" for number in range(1, len(g.ASK_CALLS) + 1)]:
        problems.append(f"the call headings are {calls}")
    for number, call in enumerate(g.ASK_CALLS, 1):
        heading = f"### Call {number}"
        if heading not in lines:
            continue
        start = lines.index(heading) + 1
        stops = [n for n in range(start, len(lines)) if lines[n].startswith("### ")]
        part = "\n".join(lines[start:stops[0] if stops else len(lines)])
        idents = [block.ident for block in p.find_quote_blocks(part)]
        if idents != [p.gate_derived_id(p.ASK_FIELD, item) for item in call]:
            problems.append(f"{heading}: blocks {idents}")
    blocks = [block for block in p.find_quote_blocks(section) if block.kind == "derived"]
    if [block.ident for block in blocks] != [
        p.gate_derived_id(p.ASK_FIELD, item) for item in g.ITEM_IDS
    ]:
        problems.append("the ASK blocks are not ITEM_IDS in order")
    separator = p.OUTCOME_SEPARATOR
    for block in blocks:
        item = block.ident.removeprefix(p.ASK_FIELD + "-")
        if item not in g.ITEM_IDS:
            continue
        body = packet46.unquote(block.lines).split("\n")
        header = f"header: {g.ITEM_HEADERS[item]}"
        if body[:1] != [header] or body.count(header) != 1:
            problems.append(f"{block.ident}: the header is not ITEM_HEADERS[{item}] once")
        question = f"question: {g.QUESTIONS[item]}".split("\n")
        if body[1:1 + len(question)] != question:
            problems.append(f"{block.ident}: the question is not QUESTIONS[{item}]")
        options = [line.removeprefix("option: ") for line in body[1 + len(question):]]
        labels = tuple(option.split(separator, 1)[0] for option in options)
        if labels != g.OFFERED_OPTIONS[item]:
            problems.append(f"{block.ident}: the labels are not OFFERED_OPTIONS[{item}] in order")
        descriptions = [option.partition(separator)[2] for option in options]
        pinned = [g.OPTION_DESCRIPTIONS[item][label] for label in g.OFFERED_OPTIONS[item]]
        if descriptions != pinned:
            problems.append(f"{block.ident}: the descriptions are not OPTION_DESCRIPTIONS[{item}]")
    for sentence in p.QUESTIONS_INTRO:
        if lines.count(sentence) != 1:
            problems.append(f"the sentence {sentence!r} occurs {lines.count(sentence)} times")
    return problems


def test_the_questions_appear_exactly_as_pinned(monkeypatch: pytest.MonkeyPatch) -> None:
    section = _part(_packet_text(), p.QUESTIONS_HEADING)
    assert section == p.render_questions_section()
    assert question_problems(section) == []
    assert p.block_problems(section) == []
    assert sum(len(call) for call in g.ASK_CALLS) == len(g.ITEM_IDS) == 25
    for sentence in ("Text typed under Other is recorded verbatim and never mapped onto an option.",
                     "No option carries a preference.",
                     "A ruling covers only the ids its question names.",
                     "The developer may decline to be asked."):
        assert sentence in p.QUESTIONS_INTRO
    # Planted: the first two labels of SELFKEY reordered.
    item = "SELFKEY"
    first, second = (
        f"> option: {label}{p.OUTCOME_SEPARATOR}{g.OPTION_DESCRIPTIONS[item][label]}"
        for label in g.OFFERED_OPTIONS[item][:2]
    )
    planted = section.replace(f"{first}\n{second}", f"{second}\n{first}", 1)
    assert planted != section
    assert question_problems(planted) == [
        "ASK-SELFKEY: the labels are not OFFERED_OPTIONS[SELFKEY] in order",
        "ASK-SELFKEY: the descriptions are not OPTION_DESCRIPTIONS[SELFKEY]",
    ]
    assert p.block_problems(planted) == ["derived ASK-SELFKEY: body differs from the gate module"]
    # The ASK kind is load-bearing: with DERIVED_ARMED False every ASK block is a problem again.
    monkeypatch.setattr(p, "DERIVED_ARMED", False)
    assert p.block_problems(section) == [
        p.DERIVED_PROBLEM.format(name=f"derived {p.gate_derived_id(p.ASK_FIELD, item)}")
        for item in g.ITEM_IDS
    ]
    monkeypatch.undo()
    assert p.block_problems(section) == []


def test_the_q11_section_quotes_the_r44_95_delegation_verbatim() -> None:
    # Pre-registered: the delegation two lines below its heading; the application line later.
    source = p.blob_at(p.REPO_ROOT, "HEAD", g.Q11_SOURCE_PATH).decode("utf-8").split("\n")
    assert source.count(R44_95_HEADING) == 1
    heading = source.index(R44_95_HEADING)
    assert source[heading + 2] == f'"{g.R44_95_DELEGATION}"'
    rest = source[heading + 1:]
    body = rest[:next(n for n, line in enumerate(rest) if line.startswith("#"))]
    assert sum(R44_95_APPLIED in line for line in body) == 1
    section = _part(_packet_text(), p.Q11_HEADING)
    assert section == p.render_q11_section()
    blocks = p.find_quote_blocks(section)
    assert [block.ident for block in blocks] == ["R44-95-DELEGATION", "R44-95-APPLIED"]
    assert packet46.unquote(blocks[0].lines) == f'"{g.R44_95_DELEGATION}"'
    assert R44_95_APPLIED in packet46.unquote(blocks[1].lines)
    assert p.block_problems(section) == []
    picks = [g.COVERS[item][0] for item in g.Q11_ITEMS]
    sentences = [line for line in section.split("\n") if Q11_PICK_SENTENCE in line]
    assert len(sentences) == 1 and all(pick in sentences[0] for pick in picks)
    assert "(D51-12)" in section
    for item in g.Q11_ITEMS:
        assert "an orchestrator pick under R44-95" in g.QUESTIONS[item]
        row = p.OUTCOME_ROWS[g.COVERS[item][0]]
        assert row[1:3] == ("recorded", p.ORCHESTRATOR_PICK)
        item_section = _part(_packet_text(), p.SECTION_HEADING_PREFIX + item)
        assert p.outcome_line(row[1], row[2]) in item_section
    # Planted: one word of the delegation quote changed.
    planted = section.replace("go as far as you can", "go as far as you may", 1)
    assert p.block_problems(planted) == [
        "quote R44-95-DELEGATION: body differs from its source at cited commit",
        "quote R44-95-DELEGATION: body differs from its source at HEAD",
    ]


def disclosure_problems(section: str) -> list[str]:
    problems: list[str] = []
    blocks = p.find_quote_blocks(section)
    expected = [
        p.quote_id("W4"),
        p.gate_derived_id("TITLE", "G_P4445"),
        *dict.fromkeys(p.PICK_QUOTE_OF.values()),
        *p.B18_QUOTES,
        "DISC-D51-13",
        "DISC-R51-04",
        "DISC-R49-03",
        "DISC-R49-06",
        "DISC-OD51-01-02",
        "DISC-R51-05",
        "DISC-EXEMPT-SWEEPS",
    ]
    idents = [block.ident for block in blocks]
    if idents != expected:
        problems.append(f"the disclosure blocks are {idents}")
    bodies = {block.ident: packet46.unquote(block.lines) for block in blocks}
    for ident in g.R51_04_PICKS:
        if ident not in bodies.get(p.PICK_QUOTE_OF[ident], ""):
            problems.append(f"{ident}: not in its pick quote")
    for ident in p.B18_PICKS:
        if f"| `{ident}` | B18 |" not in bodies.get(p.quote_id(ident, "B18"), ""):
            problems.append(f"{ident}: no B18 row")
    for ident, quote in (("R49-03", "DISC-R49-03"), ("R49-06", "DISC-R49-06"),
                         ("OD51-01", "DISC-OD51-01-02"), ("OD51-02", "DISC-OD51-01-02"),
                         ("R51-05", "DISC-R51-05"), ("D51-13", "DISC-D51-13"),
                         ("R51-04", "DISC-R51-04"), ("W4", p.quote_id("W4"))):
        if ident not in bodies.get(quote, ""):
            problems.append(f"{ident}: not in quote {quote}")
    members = bodies.get("DISC-EXEMPT-SWEEPS", "").split("\n")[1:]
    if tuple(member.strip().strip(",").strip('"') for member in members) != (
        g.QUOTE_SPAN_EXEMPT_SWEEPS
    ):
        problems.append("the exempt members are not QUOTE_SPAN_EXEMPT_SWEEPS")
    if "ratify or reopen at the gate" not in bodies.get(p.quote_id(p.B18_PICKS[0], "B18"), ""):
        problems.append("the B18 wording is not quoted")
    lines = section.split("\n")
    w4 = p.OUTCOME_ROWS["W4"]
    end = f"**End of quote {p.quote_id('W4')}.**"
    if end not in lines or lines[lines.index(end) + 1] != p.outcome_line(w4[1], w4[2]):
        problems.append("W4: not quoted with its outcome line")
    scannable = p.scannable_text(section)
    for token in (*DISCLOSURE_TOKENS, *(f"`{path}`" for path in p.PROBE_COPIES)):
        if token not in scannable:
            problems.append(f"{token}: not stated")
    return problems


def test_the_disclosures_are_present() -> None:
    section = _part(_packet_text(), p.DISCLOSURES_HEADING)
    assert section == p.render_disclosures_section()
    assert disclosure_problems(section) == []
    assert p.block_problems(section) == []
    assert set(p.B18_PICKS) < set(g.R51_04_PICKS) and len(p.B18_PICKS) == 10
    assert list(p.PICK_QUOTE_OF) == list(g.R51_04_PICKS)
    # Planted: the R44-113 pick quote dropped.
    lines = section.split("\n")
    begin = next(n for n, line in enumerate(lines) if "(quote PICK-R44-113):**" in line)
    end = lines.index("**End of quote PICK-R44-113.**")
    dropped = "\n".join(lines[:begin] + lines[end + 1:])
    assert disclosure_problems(dropped)[1:] == ["R44-113: not in its pick quote"]
    assert disclosure_problems(dropped)[0].startswith("the disclosure blocks are ")


# ---------------------------------------------------------------------------------------------
# 51-14 Task 1 (CR51-W3, CR51-I4; R51-21 target 3, R51-24, R51-25): the committed packet is the
# render of the committed inputs, read from HEAD only, and the two readers of F agree. Every
# planted text and record below is a synthetic test input held in memory.
# ---------------------------------------------------------------------------------------------

SYNTHETIC_DISK_BYTES: Final[bytes] = b"synthetic disk bytes for the W3 plant\n"
W3_ABSENT_PATH: Final[str] = "tests/w3_plant_absent_at_head.txt"


def fig_source_head_problems(
    text: str, *, disk_bytes: dict[str, bytes] | None = None
) -> list[str]:
    """As fig_source_problems, but a non-commit ident must be the blob at HEAD whenever HEAD has
    the path; the disk is accepted only when HEAD has none. `disk_bytes` maps a path to the bytes
    read in place of its working-tree file."""
    problems: list[str] = []
    for fig in p.fig_lines(text):
        if fig_kind(fig.name) is None:
            problems.append(f"{fig.name}: no FIG kind")
            continue
        if not fig.command.startswith(FIG_COMMANDS):
            problems.append(f"{fig.name}: the command is neither git nor the venv interpreter")
        if _object_type(fig.ident) == "commit":
            code, _ = packet46._run_git(str(p.REPO_ROOT), "cat-file", "-e",
                                        f"{fig.ident}:{fig.path}")
            if code != 0:
                problems.append(f"{fig.name}: {fig.path} is not at commit {fig.ident}")
            continue
        data = g._committed_blob(
            CLAUDE_PRE_SWAP_COMMIT if fig.path == "CLAUDE.md" else "HEAD", fig.path
        )
        if data is None:
            data = (disk_bytes or {}).get(fig.path)
            if data is None and (p.REPO_ROOT / fig.path).exists():
                data = (p.REPO_ROOT / fig.path).read_bytes()
        if data is None or fig.ident != packet46.short(packet46.blob_id(data)):
            problems.append(f"{fig.name}: {fig.ident} is not the blob of {fig.path} at HEAD")
    return problems


def _ems_equal_record() -> bytes:
    """The equal EMS record, built as test_the_ems_section_quotes_the_committed_check_verdict
    builds it."""
    ems = p.ems_check()
    taken = ems._taken([ems.SIM_HEAD, ems.SIM_BRANCH, ems.SIM_COUNT])
    return ems._text(taken, copy.copy(taken))


def test_the_committed_packet_is_the_render_of_the_committed_inputs() -> None:
    packet_blob = g._committed_blob("HEAD", p.PACKET_RELATIVE_PATH)
    assert packet_blob is not None
    inputs = p.head_inputs()
    assert packet_blob == p.render_packet_from(**inputs).encode("utf-8")
    # No drift between the two renderers, and the EMS check the renderer loads from disk is the
    # committed script.
    assert p.render_packet_from(**p.disk_inputs()) == _rendered()
    assert p.EMS_CHECK_PATH.read_bytes() == g._committed_blob("HEAD", p.EMS_CHECK_RELATIVE_PATH)
    head_text = packet_blob.decode("utf-8")
    assert fig_source_head_problems(head_text) == []
    # Planted (B3): a fixed input set that reads no suite record at HEAD, with a mismatch record
    # that is not committed, renders without SuiteStateError and differs from the HEAD blob.
    assert inputs["mismatch_text"] != SYNTHETIC_MISMATCH
    planted = dict(
        inputs, record_json=None, mismatch_text=SYNTHETIC_MISMATCH, ems_record=_ems_equal_record()
    )
    assert p.render_packet_from(**planted).encode("utf-8") != packet_blob
    # CR70-IN-03: HEAD here is the post-swap HEAD that `fig_source_head_problems` reads; the
    # packet's scope section itself is rendered by the autouse pre-swap clone.
    # Planted (W2): a FIG source naming a synthetic blob of CLAUDE.md, tracked at HEAD, is refused,
    # though a disk-accepting check takes it; the same blob for a path HEAD lacks is accepted.
    ident = packet46.short(packet46.blob_id(SYNTHETIC_DISK_BYTES))
    claude_head = g._committed_blob("HEAD", p.CLAUDE_PATH)
    assert claude_head is not None
    accepted_by_disk = {packet46.short(packet46.blob_id(claude_head)), ident}
    assert ident in accepted_by_disk
    line = (
        f"FIG sc4_plant = 0 | source: {p.CLAUDE_PATH}@{ident} | command: git diff --quiet HEAD "
        f"-- {p.CLAUDE_PATH}"
    )
    refused = fig_source_head_problems(line, disk_bytes={p.CLAUDE_PATH: SYNTHETIC_DISK_BYTES})
    assert refused == [f"sc4_plant: {ident} is not the blob of {p.CLAUDE_PATH} at HEAD"]
    absent = line.replace(f"source: {p.CLAUDE_PATH}@", f"source: {W3_ABSENT_PATH}@", 1)
    assert g._committed_blob("HEAD", W3_ABSENT_PATH) is None
    on_disk = {W3_ABSENT_PATH: SYNTHETIC_DISK_BYTES}
    assert fig_source_head_problems(absent, disk_bytes=on_disk) == []


def test_the_two_readers_of_f_agree(monkeypatch: pytest.MonkeyPatch) -> None:
    assert p.FREEZE_READERS_ARMED is True
    assert p.freeze_reader_problems(g._committed_blob("HEAD", g.MEASURE_RELATIVE_PATH)) == []
    disk = p.REPO_ROOT / g.MEASURE_RELATIVE_PATH
    assert p.freeze_reader_problems(disk.read_bytes() if disk.exists() else None) == []
    assert p.freeze_reader_problems(_json(_record()).encode("utf-8")) == []
    # Planted: a second run appended while measured_pass stays 1, so runs[-1] is not the
    # measured pass.
    record = _record()
    second = copy.deepcopy(record["runs"][-1])
    second["pass"] = 2
    second["run_commit"] = "52" * 20
    record["runs"].append(second)
    assert record["measured_pass"] == 1
    planted = _json(record).encode("utf-8")
    assert p.freeze_reader_problems(planted) == [
        f"F readers disagree: {'52' * 20} != {SYNTHETIC_RUN_COMMIT}"
    ]
    monkeypatch.setattr(p, "FREEZE_READERS_ARMED", False)
    assert p.freeze_reader_problems(planted) == []
    monkeypatch.undo()
    assert len(p.freeze_reader_problems(planted)) == 1


# ---------------------------------------------------------------------------------------------
# 51-14 Task 2 (CR51-W4 with its named target 2, CR51-I5; R51-24, R51-25): the freeze facts are
# strict once the loose checks hold and due once F is read; the review-close condition is stated
# while Pending; the EMS count's scope is disclosed. Every plant is a synthetic test input.
# ---------------------------------------------------------------------------------------------

STRICT_TICK: Final[str] = "a1" * 20
STRICT_ADDED: Final[str] = "b2" * 20
STRICT_CLEAN: Final[tuple[Any, ...]] = (
    "51-REVIEW-R3.md",
    "51",
    ("51-REVIEW.md", "51-REVIEW-R2.md", "51-REVIEW-R3.md", "51-REVIEW-PACKET.md"),
    ("  critical: 0", "  warning: 2"),
    True,
    STRICT_ADDED,
    (STRICT_TICK, STRICT_ADDED),
)


def _strict(index: int, value: Any) -> list[str]:
    """strict_freeze_problems over STRICT_CLEAN with the input at `index` replaced."""
    inputs = list(STRICT_CLEAN)
    inputs[index] = value
    return p.strict_freeze_problems(*inputs)


def test_the_freeze_facts_are_strict_and_due_at_f(monkeypatch: pytest.MonkeyPatch) -> None:
    assert p.STRICT_FREEZE_ARMED is True and p.FREEZE_CONDITION_ARMED is True
    assert p.freeze_due_problems(g.freeze_commit(), *p.freeze_facts()) == []
    # Pure plants, each exactly one problem.
    assert p.strict_freeze_problems(*STRICT_CLEAN) == []
    assert _strict(0, "51-REVIEW-PACKET.md") == [
        "freeze: 51-REVIEW-PACKET.md is not a 51-REVIEW(-R<n>).md file"
    ]
    names = ("51-REVIEW.md", "51-REVIEW-R2.md", "51-REVIEW-R3.md")
    assert p.strict_freeze_problems("51-REVIEW-R2.md", "51", names, *STRICT_CLEAN[3:]) == [
        "freeze: 51-REVIEW-R2.md is not the newest review round committed"
    ]
    assert _strict(3, ["  critical: 0", "  blocker: 1"]) == [
        "freeze: 51-REVIEW-R3.md has the frontmatter line 'blocker: 1'"
    ]
    assert _strict(4, False) == ["freeze: the tick commit is not reachable from HEAD"]
    assert _strict(5, STRICT_TICK) == [
        "freeze: the tick commit is the commit that added 51-REVIEW-R3.md"
    ]
    assert p.freeze_due_problems("a1" * 20, [], []) == [(
        f"freeze: F {'a1' * 20} is read from the committed records, but the ledger holds 0 tick "
        "lines and 0 round lines, not one each"
    )]
    assert p.freeze_due_problems(None, [], []) == []
    # The git leg: the Phase 50 freeze facts of the existing positive leg pass the strict checks;
    # a newer round planted among the committed names is refused; disarmed, it is not.
    tick = packet46._git_out(p.REPO_ROOT, "rev-parse", HTST_03_TICK).decode("ascii").strip()
    both = _ledger(p.HTST_TICK_LABEL + tick, p.REVIEW_ROUND_LABEL + P50_REVIEW)
    real_inputs = p._strict_freeze_inputs
    monkeypatch.setattr(p, "HTST_TICK_ADDED", "+- [x] **HTST-03**")
    monkeypatch.setattr(p, "_REVIEW_NAME_RE", re.compile(r"50-[A-Za-z0-9-]+\.md"))
    monkeypatch.setattr(g, "PHASE_RELATIVE_DIR", P50_DIR)
    assert p.freeze_fact_problems(both) == []

    def with_r4(*args: Any) -> tuple[Any, ...]:
        inputs = list(real_inputs(*args))
        inputs[2] = (*inputs[2], "50-REVIEW-R4.md")
        return tuple(inputs)

    monkeypatch.setattr(p, "_strict_freeze_inputs", with_r4)
    assert p.freeze_fact_problems(both) == [
        f"freeze: {P50_REVIEW} is not the newest review round committed"
    ]
    monkeypatch.setattr(p, "STRICT_FREEZE_ARMED", False)
    assert p.freeze_fact_problems(both) == []
    monkeypatch.undo()
    assert p.STRICT_FREEZE_ARMED is True and p._strict_freeze_inputs is real_inputs
    assert p.freeze_fact_problems(both) != []
    # The W5 leg: the review-close condition is stated once in the freeze section, swept and
    # not blanked; disarmed in memory, the rendered section does not hold it.
    freeze = _part(_packet_text(), p.FREEZE_HEADING)
    assert freeze.split("\n").count(p.FREEZE_CONDITION_LINE) == 1
    assert _problems(p.FREEZE_CONDITION_LINE) == []
    assert p.FREEZE_CONDITION_LINE not in p.PACKET_PINNED_LINES
    monkeypatch.setattr(p, "FREEZE_CONDITION_ARMED", False)
    assert p.FREEZE_CONDITION_LINE not in p.render_freeze_section()
    monkeypatch.undo()
    assert p.render_freeze_section().split("\n").count(p.FREEZE_CONDITION_LINE) == 1


def test_the_ems_count_is_disclosed() -> None:
    section = _part(_packet_text(), p.DISCLOSURES_HEADING)
    assert section.split("\n").count(p.EMS_COUNT_DISCLOSURE) == 1
    assert _problems(p.EMS_COUNT_DISCLOSURE) == []
    # Planted: the section with the insertion removed in memory does not hold it.
    dropped = "\n".join(line for line in section.split("\n") if line != p.EMS_COUNT_DISCLOSURE)
    assert dropped != section
    assert p.EMS_COUNT_DISCLOSURE not in dropped


# ---------------------------------------------------------------------------------------------
# 51-15 Task 1 (CR51-W2 parts 1 and 2; R51-24): only the outcome forms in use are blanked, and
# each qualifier pins its outcome word. Every planted line and row is a synthetic test input.
# ---------------------------------------------------------------------------------------------


def test_only_the_outcome_forms_in_use_are_blanked(monkeypatch: pytest.MonkeyPatch) -> None:
    used = p.used_form_lines()
    assert len(used) == 58
    assert used <= p.pinned_form_lines()
    # Planted: a pinned but unused, contradictory outcome line is swept again.
    plant = p.outcome_line("developer-accepted", p.AGENT_READING)
    assert plant in p.pinned_form_lines() and plant not in used
    assert _problems(plant) != []
    monkeypatch.setattr(p, "USED_FORMS_ARMED", False)
    assert _problems(plant) == []
    monkeypatch.undo()
    assert _problems(plant) != []
    # The three used lines of the pinned-form test are still blanked.
    pinned = "\n".join(
        [
            p.SECTION_HEADING_PREFIX + "G_V60_GATE",
            p.outcome_line("developer-accepted", "accepted by developer ruling"),
            p.outcome_line("fixed", "fixed in Phase 51 (51-01)"),
        ]
    )
    assert _problems(pinned) == []


def test_each_qualifier_pins_its_outcome_word(monkeypatch: pytest.MonkeyPatch) -> None:
    assert set(p.QUALIFIER_WORDS) == set(p.OUTCOME_QUALIFIERS)
    assert p.qualifier_word_problems(p.ID_OUTCOMES) == []
    # Planted: two rows pairing a word with a qualifier that contradicts it.
    accepted = ("X-1", "developer-accepted", p.AGENT_READING, "", "", None)
    fixed = ("X-2", "fixed", p.CARRIED_BY_RULING, "", "", None)
    assert len(p.qualifier_word_problems([accepted])) == 1
    assert len(p.qualifier_word_problems([fixed])) == 1
    monkeypatch.setattr(p, "QUALIFIER_WORDS_ARMED", False)
    assert p.qualifier_word_problems([accepted]) == []
    assert p.qualifier_word_problems([fixed]) == []
    monkeypatch.undo()
    assert len(p.qualifier_word_problems([accepted, fixed])) == 2


# ---------------------------------------------------------------------------------------------
# 51-15 Task 2 (CR51-W2 part 3, CR51-W5; R51-24, R51-38 "Pin and disclose", R51-39 "Bind by
# test"): every outcome line claiming a developer ruling is bound to a selection line or a named
# ruling block, or pinned by id and disclosed; the SELFKEY outcome `fixed` follows the C1 fix.
# Every planted body below is a synthetic test input.
# ---------------------------------------------------------------------------------------------

CLAIM_QUALIFIERS: Final[tuple[str, ...]] = (
    p.ACCEPTED_BY_RULING, p.CARRIED_BY_RULING, p.OPEN_UNDER_R50_30
)
CLAIM_RULING_ID_RE: Final[re.Pattern[str]] = re.compile(r"R(?:4[4-9]|5[01])-[0-9]{2,3}")
SELECTION_LINE_MARK: Final[str] = "**Option selected (verbatim):**"
SELFKEY_RULE_MARKER: Final[str] = "def namespace_subscript_call_problems"
SELFKEY_RULE_PLAN: Final[str] = "51-12"


def _store_gates() -> Any:
    """The store-gate test module, imported here so that collection of this file is unchanged."""
    import test_run_service_store_gates as store_gates

    return store_gates


def _head_names(directory: str) -> list[str]:
    out = packet46._git_out(p.REPO_ROOT, "ls-tree", "--name-only", "HEAD", "--", f"{directory}/")
    return out.decode("utf-8").split()


@functools.cache
def _ruling_block_has_selection(rid: str) -> bool:
    """`R<NN>-<MM>`: a `## ` line of a `<NN>-RULINGS-*.md` committed at HEAD in the phase
    directory starting `<NN>-` holds `rid` as a whole word, and its block up to the next `## `
    line holds a selection line."""
    match = re.fullmatch(r"R([0-9]{2})-[0-9]{2,3}", rid)
    if match is None:
        return False
    number = match.group(1)
    word = re.compile(rf"\b{re.escape(rid)}\b")
    for directory in _head_names(".planning/phases"):
        if not directory.rsplit("/", 1)[-1].startswith(f"{number}-"):
            continue
        for path in _head_names(directory):
            if not re.fullmatch(rf"{number}-RULINGS-.*\.md", path.rsplit("/", 1)[-1]):
                continue
            data = g._committed_blob("HEAD", path)
            lines = [] if data is None else data.decode("utf-8").split("\n")
            for index, line in enumerate(lines):
                if not (line.startswith("## ") and word.search(line)):
                    continue
                block: list[str] = []
                for following in lines[index + 1:]:
                    if following.startswith("## "):
                        break
                    block.append(following)
                # CR51R3-I3 (R51-60): armed, only a line that opens with the selection mark and
                # is not a `Hold for me` selection counts.
                if ANCHORED_SELECTION_ARMED:
                    block = [text for text in block if is_selection_line(text)]
                if any(SELECTION_LINE_MARK in text for text in block):
                    return True
    return False


def claim_binding(body: str) -> str:
    """`selection` when `body` holds a selection line; `named` when it names a ruling id of
    Phases 44-51 whose block holds one; `unbound` otherwise."""
    if "Option selected" in body or "Options selected" in body:
        return "selection"
    if any(_ruling_block_has_selection(rid) for rid in CLAIM_RULING_ID_RE.findall(body)):
        return "named"
    return "unbound"


def _quote_body(quote: str) -> str:
    path, start, end = p.ITEM_QUOTES[quote]
    commit = p._first_commit_holding(path, start)
    return p.slice_quote(p._text_at(commit, path), start, end)


@functools.cache
def claim_bindings() -> dict[str, str]:
    """id -> binding, for each ID_OUTCOMES row that claims a developer ruling."""
    bindings: dict[str, str] = {}
    for ident, word, qualifier, _, _, _ in p.ID_OUTCOMES:
        if qualifier not in CLAIM_QUALIFIERS and word != "developer-accepted":
            continue
        bodies = [_quote_body(p.quote_id(ident))]
        if ident in p.OUTCOME_RECORD_QUOTES:
            bodies.append(_quote_body(p.quote_id(ident, "OUT")))
        bindings[ident] = claim_binding("\n".join(bodies))
    return bindings


def ruling_claim_problems() -> list[str]:
    """One problem per unbound claim not in UNBOUND_RULING_CLAIMS, and one per pinned id that is
    now bound."""
    problems: list[str] = []
    for ident, binding in claim_bindings().items():
        pinned = ident in p.UNBOUND_RULING_CLAIMS
        if binding == "unbound" and not pinned:
            problems.append(f"{ident}: a ruling claim bound to no selection line, not pinned")
        if binding != "unbound" and pinned:
            problems.append(f"{ident}: pinned as unbound, but bound ({binding})")
    return problems


def selfkey_outcome_problems() -> list[str]:
    """[] unless SELFKEY is `fixed`; then one problem each when the 51-12 rule is not committed
    under a `test(51-12): ` subject, when an R51-27 plant is not refused, when the store is not
    clean, or when recorded freeze facts do not verify."""
    if p.OUTCOME_ROWS["R50-27"][1] != "fixed":
        return []
    store_gates = _store_gates()
    problems: list[str] = []
    try:
        commit: str | None = p._first_commit_holding(p.SELFKEY_FIX_PATH, SELFKEY_RULE_MARKER)
    except p.QuoteMarkerError:
        commit = None
    if commit is None:
        problems.append(f"SELFKEY: no commit holds {SELFKEY_RULE_MARKER!r}")
    else:
        subject = packet46._git_out(p.REPO_ROOT, "log", "-1", "--format=%s", commit)
        if not subject.decode("utf-8").startswith(f"test({SELFKEY_RULE_PLAN}): "):
            problems.append(f"SELFKEY: {commit} is not a test({SELFKEY_RULE_PLAN}) commit")
    plants = (*store_gates.NAMESPACE_REACH_PLANTS, *store_gates.NAMESPACE_ALLOWLIST_PLANTS)
    for label, source in plants:
        if store_gates._reach_appended(source) == []:
            problems.append(f"SELFKEY: the plant {label} is not refused")
    if store_gates._reach_on(store_gates.STORE_MODULE.read_text(encoding="utf-8")) != []:
        problems.append("SELFKEY: the store is not clean under the namespace rules")
    ticks, rounds = p.freeze_facts()
    if (ticks or rounds) and p.freeze_fact_problems() != []:
        problems.append("SELFKEY: the recorded freeze facts do not verify")
    return problems


def test_every_ruling_claim_is_bound_or_pinned(monkeypatch: pytest.MonkeyPatch) -> None:
    assert ruling_claim_problems() == []
    bindings = claim_bindings()
    assert len(bindings) == 45
    counts = {kind: list(bindings.values()).count(kind) for kind in ("selection", "named")}
    assert counts == {"selection": 19, "named": 10}
    assert list(bindings.values()).count("unbound") == 16
    assert [ident for ident, kind in bindings.items() if kind == "unbound"] == list(
        p.UNBOUND_RULING_CLAIMS
    )
    # Planted bodies.
    assert claim_binding("a body with no selection line and no ruling id") == "unbound"
    assert claim_binding("carried under R50-99") == "unbound"
    assert claim_binding("carried under R50-30") == "named"
    # Leg: a pin dropped in memory names the id.
    first = p.UNBOUND_RULING_CLAIMS[0]
    monkeypatch.setattr(p, "UNBOUND_RULING_CLAIMS", p.UNBOUND_RULING_CLAIMS[1:])
    assert ruling_claim_problems() == [
        f"{first}: a ruling claim bound to no selection line, not pinned"
    ]
    monkeypatch.undo()
    assert ruling_claim_problems() == []
    # The disclosure, once in the packet's Disclosures section, and swept clean.
    section = _part(_packet_text(), p.DISCLOSURES_HEADING)
    assert section.split("\n").count(p.RULING_CLAIM_DISCLOSURE) == 1
    assert _problems(p.RULING_CLAIM_DISCLOSURE) == []


def test_the_selfkey_outcome_follows_the_c1_fix(monkeypatch: pytest.MonkeyPatch) -> None:
    store_gates = _store_gates()
    plants = (*store_gates.NAMESPACE_REACH_PLANTS, *store_gates.NAMESPACE_ALLOWLIST_PLANTS)
    assert len(plants) == 47 and len(store_gates.NAMESPACE_REACH_A_OPEN) == 11
    assert selfkey_outcome_problems() == []
    # Leg: R5 and the attribute-name allowlist disarmed on the imported module, in memory.
    monkeypatch.setattr(store_gates, "NAMESPACE_SUBSCRIPT_CALL_RULE_ARMED", False)
    monkeypatch.setattr(store_gates, "STORE_ATTRIBUTE_RULE_ARMED", False)
    assert selfkey_outcome_problems() == [
        f"SELFKEY: the plant {label} is not refused"
        for label in store_gates.NAMESPACE_REACH_A_OPEN
    ]
    monkeypatch.undo()
    assert selfkey_outcome_problems() == []


# ---------------------------------------------------------------------------------------------
# 51-16 Task 3 (R51-48 "Extend SELFKEY to the R2 plants", R51-49 "All 9 via the four-gate check",
# R51-39, CR51R2-C1): the SELFKEY outcome `fixed` also needs each of the nine round-2 plants
# refused by the four-gate check `attribute_read_refusers`. `selfkey_outcome_problems` and every
# name above are unchanged; the binding is wider, not altered.
# ---------------------------------------------------------------------------------------------

# Imported here, in the appended block, so that no line above it is edited (51-16, append only).
from pathlib import Path


def selfkey_round_two_problems(directory: Path) -> list[str]:
    """[] unless SELFKEY is `fixed`; then one problem per round-2 plant that the four-gate check
    refuses by no gate, and one when there are not nine round-2 plants."""
    if p.OUTCOME_ROWS["R50-27"][1] != "fixed":
        return []
    store_gates = _store_gates()
    plants = store_gates.ATTRIBUTE_READ_PLANTS
    problems: list[str] = [
        f"SELFKEY: the round-2 plant {label} is not refused"
        for label, source in plants
        if not store_gates.attribute_read_refusers(source, directory)
    ]
    if len(plants) != 9:
        problems.append(f"SELFKEY: {len(plants)} round-2 plants, not 9")
    return problems


def test_the_selfkey_outcome_also_needs_the_round_two_plants(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_gates = _store_gates()
    assert selfkey_outcome_problems() == []
    assert selfkey_round_two_problems(tmp_path) == []
    # Leg: the attribute-read rule disarmed on the imported module, in memory.
    monkeypatch.setattr(store_gates, "STORE_ATTRIBUTE_READ_RULE_ARMED", False)
    assert selfkey_round_two_problems(tmp_path) == [
        f"SELFKEY: the round-2 plant {label} is not refused"
        for label in store_gates.ATTRIBUTE_READ_RULE_ONLY
    ]
    monkeypatch.undo()
    assert selfkey_round_two_problems(tmp_path) == []


# ---------------------------------------------------------------------------------------------
# 51-18 Task 1 (CR51R2-W1, CR51R2-I7; R51-43 "Fix all three (Recommended)", R51-44 "Fix I4, I6,
# I7; accept rest (Recommended)"): a row is checked as a ruling claim when its qualifier, its
# word or its outcome line reads as one; a selection is a line that starts with the selection
# mark; every test that rebinds an input of a cached reader clears the caches. Every planted row
# and body below is a synthetic test input. Nothing above this block is edited.
# ---------------------------------------------------------------------------------------------

CLAIM_SWEEP_ARMED: bool = True
STRICT_SELECTION_ARMED: bool = True


def claim_row_selected(word: str, qualifier: str) -> bool:
    """True when the row's qualifier or word claims a developer ruling, or, armed, when its
    outcome line matches the ruling-claim sweep RULING_CLAIM_RE."""
    if qualifier in CLAIM_QUALIFIERS or word == "developer-accepted":
        return True
    if not CLAIM_SWEEP_ARMED:
        return False
    return packet46.RULING_CLAIM_RE.search(p.outcome_line(word, qualifier)) is not None


def strict_claim_binding(body: str) -> str:
    """Armed: `selection` only when a line of `body` starts with SELECTION_LINE_MARK, then
    `named` by the ruling-id test of claim_binding, else `unbound`. Disarmed: claim_binding."""
    if not STRICT_SELECTION_ARMED:
        return claim_binding(body)
    # CR51R3-I3 (R51-60): armed, a `Hold for me` selection line is no selection.
    if HOLD_NOT_SELECTION_ARMED:
        body = "\n".join(line for line in body.split("\n") if not _is_hold_selection(line))
    if any(line.startswith(SELECTION_LINE_MARK) for line in body.split("\n")):
        return "selection"
    if any(_ruling_block_has_selection(rid) for rid in CLAIM_RULING_ID_RE.findall(body)):
        return "named"
    return "unbound"


def swept_claim_bindings() -> dict[str, str]:
    """id -> strict binding, for each ID_OUTCOMES row that claim_row_selected selects; uncached,
    so that an in-memory rebinding is seen."""
    bindings: dict[str, str] = {}
    for ident, word, qualifier, _, _, _ in p.ID_OUTCOMES:
        if not claim_row_selected(word, qualifier):
            continue
        bodies = [_quote_body(p.quote_id(ident))]
        if ident in p.OUTCOME_RECORD_QUOTES:
            bodies.append(_quote_body(p.quote_id(ident, "OUT")))
        bindings[ident] = strict_claim_binding("\n".join(bodies))
    return bindings


def swept_ruling_claim_problems() -> list[str]:
    """ruling_claim_problems' two messages, over swept_claim_bindings and UNBOUND_RULING_CLAIMS."""
    problems: list[str] = []
    for ident, binding in swept_claim_bindings().items():
        pinned = ident in p.UNBOUND_RULING_CLAIMS
        if binding == "unbound" and not pinned:
            problems.append(f"{ident}: a ruling claim bound to no selection line, not pinned")
        if binding != "unbound" and pinned:
            problems.append(f"{ident}: pinned as unbound, but bound ({binding})")
    return problems


def _clear_claim_caches() -> None:
    p.used_form_lines.cache_clear()
    claim_bindings.cache_clear()
    _ruling_block_has_selection.cache_clear()


def test_every_swept_ruling_claim_is_bound_or_pinned(monkeypatch: pytest.MonkeyPatch) -> None:
    import sys

    module = sys.modules[__name__]
    assert swept_ruling_claim_problems() == []
    swept = swept_claim_bindings()
    assert len(swept) == 45
    regex_ids = {
        row[0] for row in p.ID_OUTCOMES
        if packet46.RULING_CLAIM_RE.search(p.outcome_line(row[1], row[2])) is not None
    }
    assert len(regex_ids) == 11
    assert regex_ids <= set(swept)
    assert swept == claim_bindings()
    # Plant: a row with a new ruling-claim qualifier, quoting CR49-W1's unbound source.
    planted = p.outcome_line("recorded", "accepted by the developer")
    source = p.ITEM_QUOTES[p.quote_id("CR49-W1")]
    p.used_form_lines()
    claim_bindings()
    try:
        monkeypatch.setattr(
            p, "ID_OUTCOMES",
            (*p.ID_OUTCOMES, ("X-9", "recorded", "accepted by the developer", *source)),
        )
        monkeypatch.setitem(p.ITEM_QUOTES, p.quote_id("X-9"), source)
        # I7: the filled cache does not see the rebinding until it is cleared.
        assert planted not in p.used_form_lines()
        _clear_claim_caches()
        assert planted in p.used_form_lines()
        # The fixed-tuple selection misses the planted row (the R2 escape); the sweep does not.
        assert ruling_claim_problems() == []
        assert swept_ruling_claim_problems() == [
            "X-9: a ruling claim bound to no selection line, not pinned"
        ]
        # Leg: the sweep clause disarmed in memory.
        monkeypatch.setattr(module, "CLAIM_SWEEP_ARMED", False)
        _clear_claim_caches()
        assert swept_ruling_claim_problems() == []
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    assert len(p.used_form_lines()) == 58
    assert len(claim_bindings()) == 45
    assert swept_ruling_claim_problems() == []
    # The reworded disclosure, once in the packet's Disclosures section, and swept clean.
    section = _part(_packet_text(), p.DISCLOSURES_HEADING)
    assert section.split("\n").count(p.RULING_CLAIM_DISCLOSURE) == 1
    assert _problems(p.RULING_CLAIM_DISCLOSURE) == []
    assert "added unseen" not in p.RULING_CLAIM_DISCLOSURE
    assert "added unseen" not in section


def test_a_selection_is_a_quoted_selection_line(monkeypatch: pytest.MonkeyPatch) -> None:
    import sys

    module = sys.modules[__name__]
    not_ruled = "No Option selected yet; the developer has not ruled."
    assert claim_binding(not_ruled) == "selection"
    assert strict_claim_binding(not_ruled) == "unbound"
    assert strict_claim_binding(SELECTION_LINE_MARK + ' "x"') == "selection"
    assert strict_claim_binding("carried under R50-30") == "named"
    assert strict_claim_binding("carried under R50-99") == "unbound"
    swept = swept_claim_bindings()
    values = list(swept.values())
    counts = {kind: values.count(kind) for kind in ("selection", "named", "unbound")}
    assert counts == {"selection": 19, "named": 10, "unbound": 16}
    assert [ident for ident, kind in swept.items() if kind == "unbound"] == list(
        p.UNBOUND_RULING_CLAIMS
    )
    # Leg: strict selection disarmed in memory.
    monkeypatch.setattr(module, "STRICT_SELECTION_ARMED", False)
    assert strict_claim_binding(not_ruled) == "selection"
    monkeypatch.undo()
    assert strict_claim_binding(not_ruled) == "unbound"


# ---------------------------------------------------------------------------------------------
# 51-18 Task 2 (CR51R2-W3; R51-43 "Fix all three (Recommended)"): a must-fail plant for each of
# selfkey_outcome_problems' commit-subject, store-clean and freeze-fact sub-checks, each rebound
# in memory through the monkeypatch fixture, each giving that sub-check's message alone. Every
# planted value below is a synthetic test input; no file is written.
# ---------------------------------------------------------------------------------------------


class _PlantedStoreText:
    """An in-memory stand-in for the store-gate module's STORE_MODULE: read_text returns the
    text it holds, so no file is written."""

    def __init__(self, text: str) -> None:
        self.text = text

    def read_text(self, encoding: str = "utf-8") -> str:
        return self.text


SELFKEY_PLANT_COMMIT: Final[str] = "7f3114cc8313df0d85c161e213ef1a4bd5bdd8eb"


def test_each_selfkey_sub_check_has_a_plant_of_its_own(monkeypatch: pytest.MonkeyPatch) -> None:
    store_gates = _store_gates()
    # (1) Commit subject: the rule marker read from a commit that is not a test(51-12) commit.
    monkeypatch.setattr(p, "_first_commit_holding", lambda path, marker: SELFKEY_PLANT_COMMIT)
    assert selfkey_outcome_problems() == [
        f"SELFKEY: {SELFKEY_PLANT_COMMIT} is not a test({SELFKEY_RULE_PLAN}) commit"
    ]
    monkeypatch.undo()

    def no_commit(path: str, marker: str) -> str:
        raise p.QuoteMarkerError("planted")

    monkeypatch.setattr(p, "_first_commit_holding", no_commit)
    assert selfkey_outcome_problems() == [f"SELFKEY: no commit holds {SELFKEY_RULE_MARKER!r}"]
    monkeypatch.undo()
    # (2) Store clean: the store text with one attribute read outside the pinned names.
    planted_store = (
        store_gates.STORE_MODULE.read_text(encoding="utf-8")
        + "\n_PLANTED = _planted.not_a_store_attribute_name\n"
    )
    monkeypatch.setattr(store_gates, "STORE_MODULE", _PlantedStoreText(planted_store))
    assert selfkey_outcome_problems() == [
        "SELFKEY: the store is not clean under the namespace rules"
    ]
    monkeypatch.undo()
    # (3) Freeze facts: recorded facts that do not verify, then a control that verifies.
    monkeypatch.setattr(p, "freeze_facts", lambda text=None: (["0" * 40], ["51-REVIEW-R9.md"]))
    monkeypatch.setattr(p, "freeze_fact_problems", lambda text=None, **kwargs: ["freeze: planted"])
    assert selfkey_outcome_problems() == ["SELFKEY: the recorded freeze facts do not verify"]
    monkeypatch.setattr(p, "freeze_fact_problems", lambda text=None, **kwargs: [])
    assert selfkey_outcome_problems() == []
    monkeypatch.undo()
    assert selfkey_outcome_problems() == []


# ---------------------------------------------------------------------------------------------
# 51-19 Task 3 (CR51R3-W4, CR51R3-W7, CR51R3-I3; R51-59, R51-60, R51-62 "New appended pin",
# R51-63 "Exempt that exact qualifier", R51-58's residual; HGATE-01): a `named` claim must cite a
# ruling whose own block holds the claim's id; a row whose qualifier names a ruling id, `ruled` or
# `ruling` is a claim; a `Hold for me` line is no selection, and a selection line opens with the
# mark. Every planted row and body below is a synthetic test input. Nothing above is edited
# except the two inserted clauses (I3).
# ---------------------------------------------------------------------------------------------

RELATED_NAMED_ARMED: bool = True
WIDE_CLAIM_SWEEP_ARMED: bool = True
HOLD_NOT_SELECTION_ARMED: bool = True
ANCHORED_SELECTION_ARMED: bool = True
HOLD_SELECTION_VALUE: Final[str] = '"Hold for me"'
# R51-62: two rows bound `named` through rulings that do not carry them. Their only ruling ids,
# R50-26 and R50-21, hold neither id in their own blocks (R50-28's block names CR50R3-W1).
UNRELATED_RULING_CLAIMS: Final[tuple[str, ...]] = ("CR50R3-W1", "CR50R3-I3")
# R51-63: the one qualifier the wide sweep skips, by exact text; it disclaims a ruling.
RULING_WORD_NON_CLAIMS: Final[tuple[str, ...]] = (p.ORCHESTRATOR_PICK,)
WIDE_RULING_CLAIM_RE: Final[re.Pattern[str]] = re.compile(
    r"\bR[0-9]{2}-[0-9]{2,3}\b|\bruled\b|\brulings?\b", re.IGNORECASE
)


def _is_hold_selection(line: str) -> bool:
    """A line that starts with the selection mark and selects HOLD_SELECTION_VALUE."""
    return (
        line.startswith(SELECTION_LINE_MARK)
        and line[len(SELECTION_LINE_MARK):].strip() == HOLD_SELECTION_VALUE
    )


def is_selection_line(line: str) -> bool:
    """A line that opens with the selection mark and, while HOLD_NOT_SELECTION_ARMED, is not a
    `Hold for me` selection."""
    return line.startswith(SELECTION_LINE_MARK) and not (
        HOLD_NOT_SELECTION_ARMED and _is_hold_selection(line)
    )


def _ruling_blocks(rid: str) -> list[list[str]]:
    """`R<NN>-<MM>`: every block of a `<NN>-RULINGS-*.md` committed at HEAD in a phase directory
    starting `<NN>-`, read as _ruling_block_has_selection reads. A block opens at a `## ` or
    `### ` line that holds `rid` as a whole word, includes that line, and runs to the next `## `
    line (for a `### ` opening, also to the next `### ` line)."""
    match = re.fullmatch(r"R([0-9]{2})-[0-9]{2,3}", rid)
    if match is None:
        return []
    number = match.group(1)
    word = re.compile(rf"\b{re.escape(rid)}\b")
    blocks: list[list[str]] = []
    for directory in _head_names(".planning/phases"):
        if not directory.rsplit("/", 1)[-1].startswith(f"{number}-"):
            continue
        for path in _head_names(directory):
            if not re.fullmatch(rf"{number}-RULINGS-.*\.md", path.rsplit("/", 1)[-1]):
                continue
            data = g._committed_blob("HEAD", path)
            lines = [] if data is None else data.decode("utf-8").split("\n")
            for index, line in enumerate(lines):
                third = line.startswith("### ")
                if not ((line.startswith("## ") or third) and word.search(line)):
                    continue
                # CR51R4-W2 (R51-67): armed, a block opens only at a heading that opens with `rid`
                # as its own ruling, not at a range heading's end or at a mention.
                if OWN_RULING_HEADING_ARMED and not opens_own_ruling_heading(line, rid):
                    continue
                # CR51R5-W1 (R51-72): armed, a heading that opens with `rid` but lists a second
                # ruling id by `,` or `and` is the siblings' shared heading, not rid's own block.
                if SOLE_RULING_HEADING_ARMED and names_second_ruling_id(line, rid):
                    continue
                # CR51R6-W1 (R51-75): armed, a heading whose text before its first `(`, ` -- ` or
                # `, header` names another ruling id is not rid's own block; list forms stay above.
                if (
                    PREFIX_RULING_HEADING_ARMED
                    and not names_second_ruling_id(line, rid)
                    and prefix_names_other_ruling_id(line, rid)
                ):
                    continue
                block = [line]
                for following in lines[index + 1:]:
                    if following.startswith("## ") or (third and following.startswith("### ")):
                        break
                    block.append(following)
                blocks.append(block)
    return blocks


def named_and_related(ident: str, body: str) -> bool:
    """Some ruling id of `body` (CLAIM_RULING_ID_RE) has a block that holds a selection line and
    `ident` as a whole token (not preceded or followed by a letter, digit or `-`)."""
    token = re.compile(rf"(?<![A-Za-z0-9-]){re.escape(ident)}(?![A-Za-z0-9-])")
    for rid in CLAIM_RULING_ID_RE.findall(body):
        for block in _ruling_blocks(rid):
            if any(is_selection_line(line) for line in block) and any(
                token.search(line) is not None for line in block
            ):
                return True
    return False


def related_claim_binding(ident: str, body: str) -> str:
    """strict_claim_binding, except that `named` becomes `unbound` while RELATED_NAMED_ARMED when
    no ruling `body` names carries `ident` in its own block (CR51R3-W4, R51-62)."""
    binding = strict_claim_binding(body)
    if binding == "named" and RELATED_NAMED_ARMED and not named_and_related(ident, body):
        return "unbound"
    return binding


def wide_claim_row_selected(word: str, qualifier: str) -> bool:
    """claim_row_selected, or, while WIDE_CLAIM_SWEEP_ARMED, a qualifier outside
    RULING_WORD_NON_CLAIMS that matches WIDE_RULING_CLAIM_RE (CR51R3-W7, R51-63)."""
    if claim_row_selected(word, qualifier):
        return True
    if not WIDE_CLAIM_SWEEP_ARMED or qualifier in RULING_WORD_NON_CLAIMS:
        return False
    return WIDE_RULING_CLAIM_RE.search(qualifier) is not None


def related_claim_bindings() -> dict[str, str]:
    """id -> related binding, for each ID_OUTCOMES row that wide_claim_row_selected selects;
    uncached, so that an in-memory rebinding is seen."""
    bindings: dict[str, str] = {}
    for ident, word, qualifier, _, _, _ in p.ID_OUTCOMES:
        if not wide_claim_row_selected(word, qualifier):
            continue
        bodies = [_quote_body(p.quote_id(ident))]
        if ident in p.OUTCOME_RECORD_QUOTES:
            bodies.append(_quote_body(p.quote_id(ident, "OUT")))
        bindings[ident] = related_claim_binding(ident, "\n".join(bodies))
    return bindings


def related_ruling_claim_problems() -> list[str]:
    """swept_ruling_claim_problems' two messages over related_claim_bindings, pinned being
    UNBOUND_RULING_CLAIMS plus UNRELATED_RULING_CLAIMS."""
    pinned_ids = (*p.UNBOUND_RULING_CLAIMS, *UNRELATED_RULING_CLAIMS)
    problems: list[str] = []
    for ident, binding in related_claim_bindings().items():
        pinned = ident in pinned_ids
        if binding == "unbound" and not pinned:
            problems.append(f"{ident}: a ruling claim bound to no selection line, not pinned")
        if binding != "unbound" and pinned:
            problems.append(f"{ident}: pinned as unbound, but bound ({binding})")
    return problems


def _binding_counts(bindings: dict[str, str]) -> dict[str, int]:
    values = list(bindings.values())
    return {kind: values.count(kind) for kind in ("selection", "named", "unbound")}


def test_every_wide_ruling_claim_is_bound_to_its_own_ruling_or_pinned(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import sys

    module = sys.modules[__name__]
    assert related_ruling_claim_problems() == []
    related = related_claim_bindings()
    assert len(related) == 45
    assert _binding_counts(related) == {"selection": 19, "named": 8, "unbound": 18}
    assert [ident for ident, kind in related.items() if kind == "named"] == [
        "R50-17", "R50-18", "R50-25", "CR50R2-W1", "CR50R2-I2", "T-50-114", "T-50-115", "T-50-122"
    ]
    unbound = [ident for ident, kind in related.items() if kind == "unbound"]
    assert unbound == [
        "CR49-W1", "CR49-W2", "CR49-W3", "CR49-W4", "CR49-W5", "CR49-I1", "CR49-I2", "CR49-I3",
        "CR50-I1", "CR50-I2", "CR50-I3", "CR50-I4", "CR50-I5", "CR50R3-W1", "CR50R3-I1",
        "CR50R3-I2", "CR50R3-I3", "The 13 known failing ids are pre-existing and unchanged",
    ]
    pinned = set(p.UNBOUND_RULING_CLAIMS) | set(UNRELATED_RULING_CLAIMS)
    assert unbound == [row[0] for row in p.ID_OUTCOMES if row[0] in pinned]
    assert list(related) == list(swept_claim_bindings())
    # W4 leg: the related binding disarmed in memory.
    monkeypatch.setattr(module, "RELATED_NAMED_ARMED", False)
    _clear_claim_caches()
    assert related_ruling_claim_problems() == [
        "CR50R3-W1: pinned as unbound, but bound (named)",
        "CR50R3-I3: pinned as unbound, but bound (named)",
    ]
    monkeypatch.undo()
    _clear_claim_caches()
    # W7: the wide sweep over the 40 qualifiers; the one exemption is pinned by its text.
    assert len(p.OUTCOME_QUALIFIERS) == 40
    matched = [q for q in p.OUTCOME_QUALIFIERS if WIDE_RULING_CLAIM_RE.search(q) is not None]
    assert sorted(matched) == sorted([*CLAIM_QUALIFIERS, p.ORCHESTRATOR_PICK])
    assert all(q in CLAIM_QUALIFIERS or q in RULING_WORD_NON_CLAIMS for q in matched)
    assert p.ORCHESTRATOR_PICK == "orchestrator pick, not a developer ruling"
    assert RULING_WORD_NON_CLAIMS == (p.ORCHESTRATOR_PICK,)
    planted = (
        "accepted under R51-41",
        "ruled accepted",
        "carried open under ruling R50-28",
    )
    for qualifier in (*planted, "carried open as ruled in R50-28"):
        assert wide_claim_row_selected("recorded", qualifier), qualifier
        assert not claim_row_selected("recorded", qualifier), qualifier
    assert not wide_claim_row_selected("recorded", "approved by the owner")
    # Plants: rows X-1..X-3 with the three qualifiers, quoting CR49-W1's unbound source.
    source = p.ITEM_QUOTES[p.quote_id("CR49-W1")]
    rows = tuple(
        (f"X-{number}", "recorded", qualifier, *source)
        for number, qualifier in enumerate(planted, 1)
    )
    try:
        monkeypatch.setattr(p, "ID_OUTCOMES", (*p.ID_OUTCOMES, *rows))
        for row in rows:
            monkeypatch.setitem(p.ITEM_QUOTES, p.quote_id(row[0]), source)
        _clear_claim_caches()
        assert swept_ruling_claim_problems() == []
        assert related_ruling_claim_problems() == [
            f"X-{number}: a ruling claim bound to no selection line, not pinned"
            for number in (1, 2, 3)
        ]
        # W7 leg: the wide sweep disarmed in memory.
        monkeypatch.setattr(module, "WIDE_CLAIM_SWEEP_ARMED", False)
        _clear_claim_caches()
        assert related_ruling_claim_problems() == []
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    assert related_ruling_claim_problems() == []
    assert len(claim_bindings()) == 45


def test_a_hold_selection_is_no_selection_and_the_block_check_is_anchored(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import sys

    module = sys.modules[__name__]
    hold = SELECTION_LINE_MARK + " " + HOLD_SELECTION_VALUE
    chosen = SELECTION_LINE_MARK + ' "x"'
    assert strict_claim_binding(hold) == "unbound"
    assert strict_claim_binding(hold + "\ncarried under R50-30") == "named"
    assert strict_claim_binding(chosen) == "selection"
    for line in (hold, "  " + chosen, "> " + chosen):
        assert is_selection_line(line) is False, line
    assert is_selection_line(chosen) is True
    for bindings in (claim_bindings(), swept_claim_bindings()):
        assert _binding_counts(bindings) == {"selection": 19, "named": 10, "unbound": 16}
    assert ruling_claim_problems() == []
    assert swept_ruling_claim_problems() == []
    # Block plants: one planted phase directory holding one planted rulings file.
    plant_directory = ".planning/phases/99-plant"
    plant_path = f"{plant_directory}/99-RULINGS-PLANT.md"
    real_names = _head_names
    real_blob = g._committed_blob
    bodies = {"mid-line": "> " + chosen, "hold": hold, "control": SELECTION_LINE_MARK + ' "Accept"'}
    current: dict[str, str] = {}

    def names(directory: str) -> list[str]:
        if directory == ".planning/phases":
            return [plant_directory]
        if directory == plant_directory:
            return [plant_path]
        return real_names(directory)

    def blob(commit: str, path: str) -> bytes | None:
        if path == plant_path:
            return current["text"].encode("utf-8")
        return real_blob(commit, path)

    def read(label: str) -> bool:
        current["text"] = '## R99-01, header "plant"\n\n' + bodies[label] + "\n"
        _clear_claim_caches()
        return _ruling_block_has_selection("R99-01")

    try:
        monkeypatch.setattr(module, "_head_names", names)
        monkeypatch.setattr(g, "_committed_blob", blob)
        _clear_claim_caches()
        assert [read(label) for label in ("mid-line", "hold", "control")] == [False, False, True]
        # Legs: each I3 clause disarmed in memory.
        monkeypatch.setattr(module, "ANCHORED_SELECTION_ARMED", False)
        assert read("mid-line") is True
        monkeypatch.setattr(module, "ANCHORED_SELECTION_ARMED", True)
        monkeypatch.setattr(module, "HOLD_NOT_SELECTION_ARMED", False)
        assert read("hold") is True
        assert strict_claim_binding(hold) == "selection"
        monkeypatch.setattr(module, "HOLD_NOT_SELECTION_ARMED", True)
        assert [read(label) for label in ("mid-line", "hold", "control")] == [False, False, True]
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    assert strict_claim_binding(hold) == "unbound"
    assert is_selection_line(hold) is False
    assert _ruling_block_has_selection("R99-01") is False


# ---------------------------------------------------------------------------------------------
# 51-20 Task 1 (CR51R4-W2, R51-67; HGATE-01): a ruling block opens only at a `## ` or `### `
# heading that opens with the ruling id as its own ruling, never at one end of a range heading
# or at a heading that only mentions the id. Every planted file and body below is a synthetic
# test input. Nothing above is edited except the one inserted clause in _ruling_blocks.
# ---------------------------------------------------------------------------------------------

OWN_RULING_HEADING_ARMED: bool = True


def opens_own_ruling_heading(line: str, rid: str) -> bool:
    """A `## ` or `### ` heading that opens with `rid` followed by `,`, whitespace or the line
    end (CR51R4-W2)."""
    return re.match(rf"#{{2,3}} {re.escape(rid)}(?:,|\s|$)", line) is not None


def test_a_ruling_block_opens_only_at_its_own_heading(monkeypatch: pytest.MonkeyPatch) -> None:
    import sys

    module = sys.modules[__name__]
    for line, rid in (
        ('### R51-59, header "R3 warns"', "R51-59"),
        ("## R46-04 -- ACCEPT_WHY", "R46-04"),
        ("## R51-67", "R51-67"),
    ):
        assert opens_own_ruling_heading(line, rid) is True, (line, rid)
    for line, rid in (
        ("## R51-59..R51-60, code review round 3 dispositions", "R51-59"),
        ("## R51-59..R51-60, code review round 3 dispositions", "R51-60"),
        ('## R50-12, header "R50-07 files"', "R50-07"),
        ("## Orchestrator selections under R44-95 (not developer rulings)", "R44-95"),
        ("## R51-590, x", "R51-59"),
        ("#### R51-59, x", "R51-59"),
    ):
        assert opens_own_ruling_heading(line, rid) is False, (line, rid)
    # Real tree, armed.
    _clear_claim_caches()
    openings = {
        "R51-59": ['### R51-59, header "R3 warns"'],
        "R51-60": ['### R51-60, header "R3 info"'],
        "R50-07": ['## R50-07, header "Nyq evidence"'],
        "R44-95": ["## R44-95, developer message (verbatim)"],
    }
    for rid, expected in openings.items():
        assert [block[0] for block in _ruling_blocks(rid)] == expected, rid
    pair = ("CR51R3-I1", "carried open under R51-59")
    assert named_and_related(*pair) is False
    assert related_claim_binding(*pair) == "unbound"
    assert named_and_related("CR51R3-I1", "accepted under R51-60") is True
    split = {"selection": 19, "named": 8, "unbound": 18}
    assert _binding_counts(related_claim_bindings()) == split
    assert related_ruling_claim_problems() == []
    # Plant: one planted phase directory holding one planted rulings file.
    plant_directory = ".planning/phases/51-plant"
    plant_path = f"{plant_directory}/51-RULINGS-PLANT.md"
    mark = SELECTION_LINE_MARK + ' "Accept"'
    plant_lines = (
        "## R51-901..R51-902, plant range", "",
        '### R51-901, header "one"', "", mark, "carries PX-1", "",
        '### R51-902, header "two"', "", mark, "carries PX-2", "",
        '## R51-903, header "R51-904 files"', "", mark, "carries PX-3", "",
        '## R51-904, header "four"', "", mark, "carries PX-4", "",
    )
    plant_text = "\n".join(plant_lines)
    real_names = _head_names
    real_blob = g._committed_blob

    def names(directory: str) -> list[str]:
        if directory == ".planning/phases":
            return [plant_directory]
        if directory == plant_directory:
            return [plant_path]
        return real_names(directory)

    def blob(commit: str, path: str) -> bytes | None:
        if path == plant_path:
            return plant_text.encode("utf-8")
        return real_blob(commit, path)

    claims = (
        ("PX-1", "R51-901"), ("PX-2", "R51-901"), ("PX-2", "R51-902"), ("PX-1", "R51-902"),
        ("PX-4", "R51-904"), ("PX-3", "R51-904"), ("PX-3", "R51-903"),
    )
    armed = ["named", "unbound", "named", "unbound", "named", "unbound", "named"]
    disarmed = ["named"] * 7
    armed_heads = {
        "R51-901": ['### R51-901, header "one"'],
        "R51-904": ['## R51-904, header "four"'],
    }
    disarmed_heads = {
        "R51-901": ["## R51-901..R51-902, plant range", '### R51-901, header "one"'],
        "R51-904": ['## R51-903, header "R51-904 files"', '## R51-904, header "four"'],
    }

    def bindings() -> list[str]:
        return [
            related_claim_binding(ident, "carried open under " + rid) for ident, rid in claims
        ]

    def heads() -> dict[str, list[str]]:
        return {rid: [block[0] for block in _ruling_blocks(rid)] for rid in armed_heads}

    try:
        monkeypatch.setattr(module, "_head_names", names)
        monkeypatch.setattr(g, "_committed_blob", blob)
        _clear_claim_caches()
        assert bindings() == armed
        assert heads() == armed_heads
        # Leg: the anchored opening disarmed in memory.
        monkeypatch.setattr(module, "OWN_RULING_HEADING_ARMED", False)
        _clear_claim_caches()
        assert bindings() == disarmed
        assert heads() == disarmed_heads
        monkeypatch.setattr(module, "OWN_RULING_HEADING_ARMED", True)
        _clear_claim_caches()
        assert bindings() == armed
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    # Leg on the real tree: the coarse opening restores the named pair and the coarse headings.
    assert named_and_related(*pair) is False
    monkeypatch.setattr(module, "OWN_RULING_HEADING_ARMED", False)
    _clear_claim_caches()
    try:
        assert named_and_related(*pair) is True
        assert related_claim_binding(*pair) == "named"
        assert [block[0] for block in _ruling_blocks("R51-59")][:2] == [
            "## R51-59..R51-60, code review round 3 dispositions",
            '### R51-59, header "R3 warns"',
        ]
        assert _binding_counts(related_claim_bindings()) == split
        assert related_ruling_claim_problems() == []
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    assert named_and_related(*pair) is False
    assert OWN_RULING_HEADING_ARMED is True


# ---------------------------------------------------------------------------------------------
# 51-21 Task 1 (CR51R5-W1, R51-72; HGATE-01): a ruling block opens only at a heading whose first
# id is the ruling and that names no second ruling id, joined by `,` (the comma-list form) or by
# `and` (the `and` form), outside double-quoted text. Every planted file and body below is a
# synthetic test input. Nothing above is edited except the one inserted clause in _ruling_blocks.
# ---------------------------------------------------------------------------------------------

SOLE_RULING_HEADING_ARMED: bool = True
LISTED_RULING_ID_RE: Final[re.Pattern[str]] = re.compile(
    r"(?:,|\band)\s+(R[0-9]{2}-[0-9]{2,3})(?![A-Za-z0-9-])"
)


def names_second_ruling_id(line: str, rid: str) -> bool:
    """A heading that opens with `rid` as its own ruling (opens_own_ruling_heading) and, outside
    double-quoted text, lists a second ruling id by `,` (the comma-list form) or by `and` (the
    `and` form) (CR51R5-W1)."""
    if not opens_own_ruling_heading(line, rid):
        return False
    rest = re.sub(r'"[^"]*"', "", line)
    return any(other != rid for other in LISTED_RULING_ID_RE.findall(rest))


def test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import sys

    module = sys.modules[__name__]
    r45_05 = "## R45-05 and R45-06 (one call, two questions), after the pre-freeze code review"
    r45_07 = (
        "## R45-07 and R45-08 (one call, two questions), on 45-VERIFICATION.md's two human"
        " items"
    )
    r48_08 = '## R48-08, header "Guard" and R48-09, header "Pre-check" (2026-11-04, one call)'
    r48_11 = "## R48-11, R48-12, R48-13 (2026-11-04, one call), after the code review"
    r51_05 = (
        "## R51-05 -- Further sweeps inside the Q11 quote span (raised by the planner;"
        " extends R51-02)"
    )
    for line, rid in ((r45_05, "R45-05"), (r48_08, "R48-08"), (r48_11, "R48-11")):
        assert names_second_ruling_id(line, rid) is True, (line, rid)
    for line, rid in (
        ('## R50-12, header "R50-07 files"', "R50-12"),
        (r51_05, "R51-05"),
        ('### R48-11, header "CR48-01"', "R48-11"),
        ("## R51-59..R51-60, code review round 3 dispositions", "R51-59"),
        (r48_11, "R48-12"),
        ("## R51-67", "R51-67"),
        ('## R51-903, header "R51-904 files"', "R51-903"),
    ):
        assert names_second_ruling_id(line, rid) is False, (line, rid)
    sib = (
        ("R48-09", "R48-08"),
        ("D48-07", "R48-11"),
        ("IN48-01", "R48-11"),
        ("IN48-02", "R48-11"),
    )
    armed_lists = {
        "R45-05": ['### R45-05, header "CR45 gaps" (verbatim)'],
        "R45-07": ['### R45-07, header "CR45R3-W1" (verbatim)'],
        "R48-08": ['### R48-08, header "Guard"'],
        "R48-11": ['### R48-11, header "CR48-01"'],
    }
    head_lists = {
        "R45-05": [r45_05, '### R45-05, header "CR45 gaps" (verbatim)'],
        "R45-07": [r45_07, '### R45-07, header "CR45R3-W1" (verbatim)'],
        "R48-08": [r48_08, '### R48-08, header "Guard"'],
        "R48-11": [r48_11, '### R48-11, header "CR48-01"'],
    }
    split = {"selection": 19, "named": 8, "unbound": 18}

    def first_lines(rid: str) -> list[str]:
        return [block[0] for block in _ruling_blocks(rid)]

    # Real tree, armed.
    _clear_claim_caches()
    for rid, expected in armed_lists.items():
        assert first_lines(rid) == expected, rid
    for ident, rid in sib:
        assert named_and_related(ident, "carried open under " + rid) is False, (ident, rid)
        assert related_claim_binding(ident, "carried open under " + rid) == "unbound"
    assert first_lines("R50-12") == ['## R50-12, header "R50-07 files"']
    assert first_lines("R51-05")[:1] == [r51_05]
    assert _binding_counts(related_claim_bindings()) == split
    assert related_ruling_claim_problems() == []
    # Plant: one planted phase directory holding one planted rulings file.
    plant_directory = ".planning/phases/51-plant"
    plant_path = f"{plant_directory}/51-RULINGS-PLANT.md"
    mark = SELECTION_LINE_MARK + ' "Accept"'
    plant_lines = (
        "## R51-911, R51-912 (plant, one call)", "",
        '### R51-911, header "one"', "", mark, "carries PY-1", "",
        '### R51-912, header "two"', "", mark, "carries PY-2", "",
        '## R51-913, header "three" and R51-914, header "four" (plant)', "",
        '### R51-913, header "three"', "", mark, "carries PY-3", "",
        '### R51-914, header "four"', "", mark, "carries PY-4", "",
        '## R51-915, header "R51-916 files"', "", mark, "carries PY-5", "",
    )
    plant_text = "\n".join(plant_lines)
    real_names = _head_names
    real_blob = g._committed_blob

    def names(directory: str) -> list[str]:
        if directory == ".planning/phases":
            return [plant_directory]
        if directory == plant_directory:
            return [plant_path]
        return real_names(directory)

    def blob(commit: str, path: str) -> bytes | None:
        if path == plant_path:
            return plant_text.encode("utf-8")
        return real_blob(commit, path)

    claims = (
        ("PY-1", "R51-911"), ("PY-2", "R51-911"), ("PY-2", "R51-912"), ("PY-3", "R51-913"),
        ("PY-4", "R51-913"), ("PY-4", "R51-914"), ("PY-5", "R51-915"),
    )
    armed = ["named", "unbound", "named", "named", "unbound", "named", "named"]
    disarmed = ["named"] * 7
    armed_heads = {
        "R51-911": ['### R51-911, header "one"'],
        "R51-912": ['### R51-912, header "two"'],
        "R51-913": ['### R51-913, header "three"'],
        "R51-915": ['## R51-915, header "R51-916 files"'],
    }
    disarmed_heads = {
        "R51-911": ["## R51-911, R51-912 (plant, one call)", '### R51-911, header "one"'],
        "R51-913": [
            '## R51-913, header "three" and R51-914, header "four" (plant)',
            '### R51-913, header "three"',
        ],
    }

    def bindings() -> list[str]:
        return [
            related_claim_binding(ident, "carried open under " + rid) for ident, rid in claims
        ]

    try:
        monkeypatch.setattr(module, "_head_names", names)
        monkeypatch.setattr(g, "_committed_blob", blob)
        _clear_claim_caches()
        assert bindings() == armed
        assert {rid: first_lines(rid) for rid in armed_heads} == armed_heads
        # Leg: the sole-ruling opening disarmed in memory.
        monkeypatch.setattr(module, "SOLE_RULING_HEADING_ARMED", False)
        _clear_claim_caches()
        assert bindings() == disarmed
        assert {rid: first_lines(rid) for rid in disarmed_heads} == disarmed_heads
        monkeypatch.setattr(module, "SOLE_RULING_HEADING_ARMED", True)
        _clear_claim_caches()
        assert bindings() == armed
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    # Leg on the real tree: the coarse opening restores the sibling bindings and the HEAD lists.
    monkeypatch.setattr(module, "SOLE_RULING_HEADING_ARMED", False)
    _clear_claim_caches()
    try:
        for ident, rid in sib:
            assert related_claim_binding(ident, "carried open under " + rid) == "named"
        for rid, expected in head_lists.items():
            assert first_lines(rid) == expected, rid
        assert _binding_counts(related_claim_bindings()) == split
        assert related_ruling_claim_problems() == []
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    for ident, rid in sib:
        assert related_claim_binding(ident, "carried open under " + rid) == "unbound"
    assert SOLE_RULING_HEADING_ARMED is True


# ---------------------------------------------------------------------------------------------
# 51-22 Task 1 (CR51R6-W1, R51-75; HGATE-01): a ruling block opens only at a heading whose text
# before its first `(`, ` -- ` or `, header` names no ruling id other than the ruling, whatever
# joins them (an allowlist, not a separator list); a comma-list or `and` heading stays the 51-21
# clause's. Every planted file and body below is a synthetic test input. Nothing above is edited
# except the one inserted clause in _ruling_blocks.
# ---------------------------------------------------------------------------------------------

PREFIX_RULING_HEADING_ARMED: bool = True
HEADING_PREFIX_END_RE: Final[re.Pattern[str]] = re.compile(r"\(| -- |, header")
WHOLE_RULING_ID_RE: Final[re.Pattern[str]] = re.compile(
    r"(?<![A-Za-z0-9-])R[0-9]{2}-[0-9]{2,3}(?![A-Za-z0-9-])"
)


def prefix_names_other_ruling_id(line: str, rid: str) -> bool:
    """A heading that opens with `rid` as its own ruling (opens_own_ruling_heading) and whose text
    before its first `(`, ` -- ` or `, header` names a ruling id other than `rid`, whatever
    joins them (CR51R6-W1)."""
    if not opens_own_ruling_heading(line, rid):
        return False
    end = HEADING_PREFIX_END_RE.search(line)
    prefix = line if end is None else line[: end.start()]
    return any(other != rid for other in WHOLE_RULING_ID_RE.findall(prefix))


def test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import sys

    module = sys.modules[__name__]
    dash = "\u2013"
    separators = (" & ", " / ", " + ", " And ", ",", f" {dash} ", " to ", " through ")
    for separator in separators:
        line = "## R51-75" + separator + "R51-76 (one call)"
        assert prefix_names_other_ruling_id(line, "R51-75") is True, line
    assert prefix_names_other_ruling_id('## R51-75 & R51-76, header "a"', "R51-75") is True
    r43_21 = '## R43-21, header "GC43 gaps" (verbatim, multi-select; superseded in part by R43-23)'
    r43_27 = '## R43-27, header "GC43B Info" (verbatim, multi-select; superseded by R43-28)'
    r51_05 = (
        "## R51-05 -- Further sweeps inside the Q11 quote span (raised by the planner;"
        " extends R51-02)"
    )
    r51_75 = (
        "## R51-75, code review round 6 dispositions (agent pick under the unattended"
        " instruction)"
    )
    for line, rid in (
        (r43_21, "R43-21"),
        (r43_27, "R43-27"),
        (r51_05, "R51-05"),
        (r51_75, "R51-75"),
        ('## R50-12, header "R50-07 files"', "R50-12"),
        ('## R51-903, header "R51-904 files"', "R51-903"),
        ('### R48-11, header "CR48-01"', "R48-11"),
        ("## R51-59..R51-60, code review round 3 dispositions", "R51-59"),
        ("## R51-67", "R51-67"),
        ("## R51-75, R51-75", "R51-75"),
        ('## R51-917, header "R51-918 and R51-919"', "R51-917"),
        ("## R51-75, round 6 (after R51-72 and R51-74)", "R51-75"),
        ("## R51-75 & R51-76 (one call)", "R51-76"),
    ):
        assert prefix_names_other_ruling_id(line, rid) is False, (line, rid)
    keep = {
        "R43-21": [r43_21],
        "R43-27": [r43_27],
        "R45-05": ['### R45-05, header "CR45 gaps" (verbatim)'],
        "R48-11": ['### R48-11, header "CR48-01"'],
        "R50-12": ['## R50-12, header "R50-07 files"'],
    }
    split = {"selection": 19, "named": 8, "unbound": 18}

    def first_lines(rid: str) -> list[str]:
        return [block[0] for block in _ruling_blocks(rid)]

    def real_tree() -> None:
        _clear_claim_caches()
        for rid, expected in keep.items():
            assert first_lines(rid) == expected, rid
        assert first_lines("R51-05")[:1] == [r51_05]
        assert _binding_counts(related_claim_bindings()) == split
        assert related_ruling_claim_problems() == []

    # Real tree, armed: no real heading changes opening.
    real_tree()
    # Plant: one planted phase directory holding one planted rulings file, one pair per joiner.
    plant_directory = ".planning/phases/51-plant-prefix"
    plant_path = f"{plant_directory}/51-RULINGS-PLANT.md"
    mark = SELECTION_LINE_MARK + ' "Accept"'
    joiners = [(separator, " (plant)") for separator in separators]
    joiners.append((" & ", ', header "pair"'))
    pairs: list[tuple[str, str, str]] = []
    plant_lines: list[str] = []
    for index, (separator, tail) in enumerate(joiners):
        first = f"R51-{921 + 2 * index}"
        second = f"R51-{922 + 2 * index}"
        head = f"## {first}{separator}{second}{tail}"
        pairs.append((first, second, head))
        plant_lines.extend((
            head, "",
            f'### {first}, header "a"', "", mark, f"carries PZ-{index}1", "",
            f'### {second}, header "b"', "", mark, f"carries PZ-{index}2", "",
        ))
    plant_text = "\n".join(plant_lines)
    real_names = _head_names
    real_blob = g._committed_blob

    def names(directory: str) -> list[str]:
        if directory == ".planning/phases":
            return [plant_directory]
        if directory == plant_directory:
            return [plant_path]
        return real_names(directory)

    def blob(commit: str, path: str) -> bytes | None:
        if path == plant_path:
            return plant_text.encode("utf-8")
        return real_blob(commit, path)

    claims: list[tuple[str, str]] = []
    for index, (first, second, _) in enumerate(pairs):
        claims.extend(
            ((f"PZ-{index}1", first), (f"PZ-{index}2", first), (f"PZ-{index}2", second))
        )
    armed = ["named", "unbound", "named"] * len(pairs)
    disarmed = ["named"] * len(claims)
    armed_heads = {first: [f'### {first}, header "a"'] for first, _, _ in pairs}
    disarmed_heads = {
        first: [head, f'### {first}, header "a"'] for first, _, head in pairs
    }

    def bindings() -> list[str]:
        return [
            related_claim_binding(ident, "carried open under " + rid) for ident, rid in claims
        ]

    try:
        monkeypatch.setattr(module, "_head_names", names)
        monkeypatch.setattr(g, "_committed_blob", blob)
        _clear_claim_caches()
        assert len(claims) == 27
        assert bindings() == armed
        assert {rid: first_lines(rid) for rid in armed_heads} == armed_heads
        # Leg: the prefix opening disarmed in memory.
        monkeypatch.setattr(module, "PREFIX_RULING_HEADING_ARMED", False)
        _clear_claim_caches()
        assert bindings() == disarmed
        assert {rid: first_lines(rid) for rid in disarmed_heads} == disarmed_heads
        monkeypatch.setattr(module, "PREFIX_RULING_HEADING_ARMED", True)
        _clear_claim_caches()
        assert bindings() == armed
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    # Leg on the real tree: disarmed, nothing real changes either.
    monkeypatch.setattr(module, "PREFIX_RULING_HEADING_ARMED", False)
    try:
        real_tree()
    finally:
        monkeypatch.undo()
        _clear_claim_caches()
    assert PREFIX_RULING_HEADING_ARMED is True


# ---------------------------------------------------------------------------------------------
# 51-23 (R51-81, R51-82, R51-83, R51-84): the Phase 51 review ids that no fix closed, pinned by id
# and by ruling, and listed once at the end of the Disclosures section of the packet, which is the
# render of its inputs; each row's review file, ruling and kind are read from the committed
# records. Every planted text and row below is a synthetic test input. Nothing above this block is
# edited.
# ---------------------------------------------------------------------------------------------

UNFIXED_IDS: Final[tuple[str, ...]] = (
    "CR51-I1",
    "CR51R2-I1", "CR51R2-I2", "CR51R2-I3", "CR51R2-I5",
    "CR51R3-I1", "CR51R3-I2", "CR51R3-I4",
    "CR51R4-W1", "CR51R4-I1", "CR51R4-I2", "CR51R4-I4", "CR51R4-I5", "CR51R4-I6",
    "CR51R5-I1", "CR51R5-I3", "CR51R5-I4", "CR51R5-I5",
    "CR51R6-I1", "CR51R6-I2", "CR51R6-I4",
    "CR51R7-W1", "CR51R7-I1", "CR51R7-I2", "CR51R7-I3", "CR51R7-I4",
)
# R51-84 (B2): each id's ruling, transcribed from R51-83's committed list, independent of the
# packet module's rows.
UNFIXED_RULING_OF: Final[dict[str, str]] = {
    "CR51-I1": "R51-25",
    "CR51R2-I1": "R51-44", "CR51R2-I2": "R51-44", "CR51R2-I3": "R51-44", "CR51R2-I5": "R51-44",
    "CR51R3-I1": "R51-60", "CR51R3-I2": "R51-60", "CR51R3-I4": "R51-60",
    "CR51R4-W1": "R51-76",
    "CR51R4-I1": "R51-67", "CR51R4-I2": "R51-67", "CR51R4-I4": "R51-67", "CR51R4-I5": "R51-67",
    "CR51R4-I6": "R51-67",
    "CR51R5-I1": "R51-72", "CR51R5-I3": "R51-82", "CR51R5-I4": "R51-72", "CR51R5-I5": "R51-72",
    "CR51R6-I1": "R51-75", "CR51R6-I2": "R51-75", "CR51R6-I4": "R51-75",
    "CR51R7-W1": "R51-80", "CR51R7-I1": "R51-80", "CR51R7-I2": "R51-80", "CR51R7-I3": "R51-80",
    "CR51R7-I4": "R51-80",
}
UNFIXED_KINDS: Final[dict[str, str]] = {
    "R51-25": p.DEVELOPER_SELECTION,
    "R51-44": p.DEVELOPER_SELECTION,
    "R51-60": p.DEVELOPER_SELECTION,
    "R51-67": p.AGENT_PICK,
    "R51-72": p.AGENT_PICK,
    "R51-75": p.AGENT_PICK,
    "R51-76": p.DEVELOPER_SELECTION,
    "R51-80": p.DEVELOPER_SELECTION,
    "R51-82": p.DEVELOPER_SELECTION,
}


def test_the_unfixed_review_ids_are_listed_with_their_rulings(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    rows = p.UNFIXED_REVIEW_IDS
    assert tuple(row[0] for row in rows) == UNFIXED_IDS
    assert len(UNFIXED_IDS) == len(set(UNFIXED_IDS)) == 26
    assert tuple(UNFIXED_RULING_OF) == UNFIXED_IDS
    assert {row[0]: row[2] for row in rows} == UNFIXED_RULING_OF
    assert rows[0][2:4] == ("R51-25", p.DEFERRED_TO_51_08)
    assert [row[3] for row in rows[1:]] == [p.ACCEPTED] * 25
    assert {row[2] for row in rows} == set(p.UNFIXED_RULINGS) == set(UNFIXED_KINDS)
    kinds = {rid: p.ruling_kind(p.unfixed_ruling_text(rid)) for rid in p.UNFIXED_RULINGS}
    assert kinds == UNFIXED_KINDS
    assert [problem for row in rows for problem in p.unfixed_row_problems(row)] == []
    # R51-81: listed in the packet, not in COVERS.
    covered = {ident for item in g.ITEM_IDS for ident in g.COVERS[item]}
    assert not covered & set(UNFIXED_IDS)
    # The packet is the render of its inputs and ends its Disclosures section with the list, each
    # id on one row naming its pinned ruling; the list passes every packet sweep. (After the
    # commit, test_the_committed_packet_is_the_render_of_the_committed_inputs binds HEAD.)
    data = _packet_bytes()
    assert data == _rendered().encode("utf-8")
    listed = p.unfixed_review_lines()
    section = _part(data.decode("utf-8"), p.DISCLOSURES_HEADING)
    assert section.endswith("\n\n" + "\n".join(listed))
    assert section.split("\n").count(p.UNFIXED_HEADING) == 1
    for row in rows:
        mark = f"- `{row[0]}` in `{row[1]}`: "
        ruling = UNFIXED_RULING_OF[row[0]]
        assert [line for line in section.split("\n") if line.startswith(mark)] == [
            f"{mark}{row[3]} under {ruling}, {kinds[ruling]}."
        ]
    assert list(_whole_sweep("\n".join(listed))) == []
    # Planted (R51-84, B2): two rows' rulings and phrases swapped pass every row check and render,
    # so only the pinned id-to-ruling map refuses them.
    first, last = rows[1], rows[-1]
    swapped = (
        rows[0],
        (first[0], first[1], last[2], first[3], last[4]),
        *rows[2:-1],
        (last[0], last[1], first[2], last[3], first[4]),
    )
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(p, "UNFIXED_REVIEW_IDS", swapped)
        assert [problem for row in swapped for problem in p.unfixed_row_problems(row)] == []
        assert p.unfixed_review_lines() != listed
        assert {row[0]: row[2] for row in p.UNFIXED_REVIEW_IDS} != UNFIXED_RULING_OF
    finally:
        patch.undo()
    assert p.UNFIXED_REVIEW_IDS is rows
    # Planted: the kind is read, not assumed; a Hold selection is no selection.
    selection = p._OPTION_SELECTED + '"Keep text, accept (Recommended)"'
    assert p.ruling_kind("## R51-990\n\n" + selection) == p.DEVELOPER_SELECTION
    pick = p._PICK_MARK + ', under "keep going unattended":** keep it'
    assert p.ruling_kind("## R51-990\n\n" + pick) == p.AGENT_PICK
    for planted in ("## R51-990", p._OPTION_SELECTED + '"Hold for me"', selection + "\n" + pick):
        with pytest.raises(p.QuoteMarkerError):
            p.ruling_kind(planted)
    # Planted rows: a phrase the ruling does not hold, an id its review file does not head, an
    # unlisted ruling and a status that does not match its phrase.
    ident, review, ruling, status, phrase = rows[1]
    assert p.unfixed_row_problems((ident, review, ruling, status, "CR51R2-I9 is accepted")) == [
        f"{ident}: {ruling} does not hold 'CR51R2-I9 is accepted' once"
    ]
    assert p.unfixed_row_problems(("CR51R2-I9", review, ruling, status, phrase)) == [
        f"CR51R2-I9: no `### CR51R2-I9: ` heading in {review}"
    ]
    assert p.unfixed_row_problems((ident, review, "R51-990", status, phrase)) == [
        f"{ident}: R51-990 is not a listed ruling"
    ]
    assert p.unfixed_row_problems((ident, review, ruling, p.DEFERRED_TO_51_08, phrase)) == [
        f"{ident}: the status {p.DEFERRED_TO_51_08!r} does not match {phrase!r}"
    ]
    # Rebound in memory, a row with a problem stops the render; undone, it renders again.
    monkeypatch.setattr(p, "UNFIXED_REVIEW_IDS", (*rows, ("CR51R2-I9", review, ruling, status,
                                                          phrase)))
    with pytest.raises(p.QuoteMarkerError):
        p.unfixed_review_lines()
    monkeypatch.undo()
    assert p.unfixed_review_lines() == listed


# ---------------------------------------------------------------------------------------------
# 51-26 (R51-94, G1): the suite and EMS FIG lines cite the short blob id fig_source_problems
# compares. The synthetic records are served as the HEAD blobs of their paths, in memory, as they
# will be once the records are committed; nothing is written.
# ---------------------------------------------------------------------------------------------


def _ems_records() -> tuple[bytes, bytes]:
    ems = p.ems_check()
    taken = ems._taken([ems.SIM_HEAD, ems.SIM_BRANCH, ems.SIM_COUNT])
    equal = ems._text(taken, copy.copy(taken))
    differ = ems._text(taken, ems._taken([b"3" * 40, ems.SIM_BRANCH, ems.SIM_COUNT]))
    return equal, differ


def _serve(monkeypatch: pytest.MonkeyPatch, served: dict[str, bytes]) -> None:
    original = g._committed_blob

    def committed_blob(commit: str, path: str) -> bytes | None:
        return served[path] if path in served else original(commit, path)

    monkeypatch.setattr(g, "_committed_blob", committed_blob)


def test_rendered_suite_and_ems_figures_trace_to_their_sources(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    measured_json = _json(_record())
    equal, differ = _ems_records()
    served = {g.MEASURE_RELATIVE_PATH: measured_json.encode("utf-8")}
    _serve(monkeypatch, served)
    suite = p.render_suite_section("MEASURED", measured_json, None)
    mismatch = p.render_suite_section("MISMATCH", None, SYNTHETIC_MISMATCH)

    served[g.EMS_RECORD_RELATIVE_PATH] = equal
    for state, section, count in (("MEASURED", suite, 49), ("MISMATCH", mismatch, 1)):
        text = "\n\n".join([section, p.render_ems_section(state, equal)])
        assert len(p.fig_lines(text)) == count, state
        assert fig_source_problems(text) == []

    served[g.EMS_RECORD_RELATIVE_PATH] = differ
    text = p.render_ems_section("MEASURED", differ)
    assert len(p.fig_lines(text)) == 2
    assert fig_source_problems(text) == []


def test_fig_source_short_ids_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    measured_json = _json(_record())
    equal, _ = _ems_records()
    served = {
        g.MEASURE_RELATIVE_PATH: measured_json.encode("utf-8"),
        g.EMS_RECORD_RELATIVE_PATH: equal,
    }

    def render() -> str:
        suite = p.render_suite_section("MEASURED", measured_json, None)
        return "\n\n".join([suite, p.render_ems_section("MEASURED", equal)])

    _serve(monkeypatch, served)
    armed = render()
    assert len(p.fig_lines(armed)) == 49
    assert all(len(fig.ident) == 10 for fig in p.fig_lines(armed))
    assert fig_source_problems(armed) == []

    # Disarmed in memory, every suite and EMS FIG cites the full id the checker cannot match.
    monkeypatch.setattr(p, "FIG_SOURCE_SHORT_ARMED", False)
    found = fig_source_problems(render())
    assert len(found) == 49
    paths = (g.MEASURE_RELATIVE_PATH, g.EMS_RECORD_RELATIVE_PATH)
    for problem in found:
        prefix = problem[: problem.index(" of ") + len(" of ")]
        assert re.fullmatch(r"[a-z0-9_]+: [0-9a-f]{40} is not the blob of ", prefix), problem
        assert problem[len(prefix):] in paths, problem

    monkeypatch.undo()
    assert p.FIG_SOURCE_SHORT_ARMED is True
    _serve(monkeypatch, served)
    assert fig_source_problems(render()) == []
