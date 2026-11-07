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
from typing import Any, Final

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
    blob = packet46.blob_id(measured_json.encode("utf-8"))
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
            ident = packet46.blob_id(record)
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
