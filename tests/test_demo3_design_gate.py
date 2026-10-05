"""DESIGN-03 gate tests (34-05): the packet is computed, carries no agent conclusion, the design
record is frozen by digest, the seven questions are pinned, and the checkpoint record is unruled.

Every test holds over both the unruled record and a correctly ruled one: the record changes at the
ruling commit, and a test that fails over a genuine ruling is repaired here, never in the record.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_design_gate.py
"""

from __future__ import annotations

import copy
import hashlib
import re
import subprocess
from typing import Final

import demo3_design_gate as g
import demo3_field_measurement as m
import pytest

from hayes_verify import demo3_support_derivation as d
from hayes_verify.demo1a_profile_consumption_gate import ruling_record_problems

PINNED_DIGEST: Final[str] = "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60"
PLANTED_SENTENCE: Final[str] = "We conclude the seam should be admitted."
_TAIL: Final[str] = (
    " No option carries a preference. To state a condition, choose Other and type it; it is "
    "recorded verbatim, and the fork stays not ruled."
)

# The objective's list of questions, typed again here so a reworded helper constant is caught.
EXPECTED_QUESTIONS: Final[dict[str, str]] = {
    "SEAM": (
        "SEAM (DESIGN-03): May Phase 36 evaluators be exercised on fixtures with applicability "
        "supplied through a test-only seam (EVAL-03)? Under real EMS authority at pin 62a8955d "
        "all 21 controls refuse at applicability (W1-02). 34-REVIEW-PACKET.md § SEAM shows the "
        "counts the derivation computes for each option." + _TAIL
    ),
    "CRITERIA_SOURCE": (
        "CRITERIA_SOURCE (DESIGN-03): Are per-control criteria to be developer-ruled, or are the "
        "criteria the design record proposes admitted as Hayes proposals? At pin 62a8955d the EMS "
        "catalog carries no description for any of the 21 controls. Thresholds the record lists "
        "as unruled stay unruled under either option. 34-REVIEW-PACKET.md § CRITERIA_SOURCE "
        "shows the counts the derivation computes for each option." + _TAIL
    ),
    "NO_CRITERION_OUTCOME": (
        "NO_CRITERION_OUTCOME (DESIGN-03): What does a control with no admitted criterion emit? "
        "Every approved-profile row carries when_authority_absent UNSUPPORTED, and the existing "
        "demo1a evaluators fall back to UNSUPPORTED with EVALUATION_CRITERION_UNDECLARED. This "
        "fork does not change either count in this phase; it determines what Phase 36 emits for "
        "such a control. 34-REVIEW-PACKET.md § NO_CRITERION_OUTCOME shows the computed "
        "figures." + _TAIL
    ),
    "VOCABULARY": (
        "VOCABULARY (DESIGN-03, topic four, first of its two questions): Which outcome "
        "vocabulary may Phase 36 evaluators emit? Every approved-profile row has "
        "human_review_triggers []. Whether presence-only controls count is the next question, "
        "PRESENCE_ONLY, recorded separately. 34-REVIEW-PACKET.md § VOCABULARY shows the "
        "counts the derivation computes for each option." + _TAIL
    ),
    "PRESENCE_ONLY": (
        "PRESENCE_ONLY (DESIGN-03, topic four, second of its two questions): Do controls whose "
        "proposed criterion observes artifact or text presence only count as fixture-evaluable? "
        "The design record tags those rows PRESENCE_ONLY by rule (comparison kind "
        "ARTIFACT_PRESENT or TEXT_PATTERN_PRESENT). Presence is not treated as effectiveness "
        "under either option. 34-REVIEW-PACKET.md § PRESENCE_ONLY lists the rows and shows "
        "the counts the derivation computes for each option." + _TAIL
    ),
    "EMS_ACQUISITION": (
        "EMS_ACQUISITION (DESIGN-03): How is EMS-class evidence (EMS-CTRL-075) to be acquired in "
        "Phase 35? No fixture may carry a fabricated EMS-issued record (ACQ-04). This fork does "
        "not change either count in this phase; it determines the form of the Phase 35 "
        "EMS-class seam. 34-REVIEW-PACKET.md § EMS_ACQUISITION shows the computed figures."
        + _TAIL
    ),
    "CTRL_033": (
        "CTRL_033 (DESIGN-03): Is EMS-CTRL-033 UNSUPPORTED by design in this milestone, or is it "
        "assessed on a narrower claim? Rebuild-and-compare is outside the read-only, "
        "fixture-only scope (REQUIREMENTS.md § Future Requirements). 34-REVIEW-PACKET.md "
        "§ CTRL_033 shows the design record's row for EMS-CTRL-033 and the counts the "
        "derivation computes for each option." + _TAIL
    ),
}

EXPECTED_HEADERS: Final[dict[str, str]] = {
    "SEAM": "Seam",
    "CRITERIA_SOURCE": "Criteria",
    "NO_CRITERION_OUTCOME": "No criterion",
    "VOCABULARY": "Vocabulary",
    "PRESENCE_ONLY": "Presence",
    "EMS_ACQUISITION": "EMS evidence",
    "CTRL_033": "CTRL-033",
}

EXPECTED_TITLES: Final[dict[str, str]] = {
    "SEAM": "Whether a test-only applicability seam is admitted",
    "CRITERIA_SOURCE": "Whether criteria are developer-ruled or Hayes-proposed",
    "NO_CRITERION_OUTCOME": "What a control with no admitted criterion emits",
    "VOCABULARY": "The admissible outcome vocabulary",
    "PRESENCE_ONLY": "Whether presence-only controls count",
    "EMS_ACQUISITION": "How EMS-class evidence is acquired",
    "CTRL_033": "CTRL-033: by design or a narrower claim",
}

EXPECTED_OPTIONS: Final[dict[str, tuple[tuple[str, str], tuple[str, str]]]] = {
    "SEAM": (
        (
            "Admit the seam",
            "Phase 36 may supply applicability to evaluators on fixtures through a test-only seam.",
        ),
        ("Do not admit", "Phase 36 supplies no applicability to evaluators on fixtures."),
    ),
    "CRITERIA_SOURCE": (
        ("Developer-ruled", "Criteria are admitted only as the developer rules them."),
        (
            "Hayes proposals",
            "The design record's proposed criteria are admitted as Hayes proposals.",
        ),
    ),
    "NO_CRITERION_OUTCOME": (
        ("Emit UNSUPPORTED", "A control with no admitted criterion emits UNSUPPORTED."),
        ("Emit AUTHORITY_GAP", "A control with no admitted criterion emits AUTHORITY_GAP."),
    ),
    "VOCABULARY": (
        (
            "Six-token set",
            ("Evaluators emit the six CONTROL_OUTCOMES tokens: PASS, FAIL, UNSUPPORTED, "
            "HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE."),
        ),
        (
            "No-PASS set",
            ("Evaluators emit EVIDENCE_PRESENT_UNASSESSED, EVIDENCE_MISSING, EVIDENCE_CONFLICTING, "
            "EVIDENCE_INSUFFICIENT, UNSUPPORTED, HUMAN_REVIEW; the schema refuses PASS, COMPLIANT "
            "and EFFECTIVE."),
        ),
    ),
    "PRESENCE_ONLY": (
        (
            "Count them",
            "Presence-only controls route to human review and count as fixture-evaluable.",
        ),
        (
            "Do not count",
            ("Presence-only controls emit their recorded reason and do not count as "
            "fixture-evaluable."),
        ),
    ),
    "EMS_ACQUISITION": (
        (
            "Supplied artifact",
            ("EMS-class evidence enters as a file read of a supplied, digest-bound artifact with "
            "provenance."),
        ),
        (
            "Service call",
            ("EMS-class evidence enters through a call to an EMS service, an egress target a "
            "later run request would name."),
        ),
    ),
    "CTRL_033": (
        ("By design", "EMS-CTRL-033 is recorded UNSUPPORTED by design in this milestone."),
        (
            "Narrower claim",
            "EMS-CTRL-033 is assessed on the narrower claim its design row states.",
        ),
    ),
}


@pytest.fixture(scope="module")
def record() -> dict:
    return g.load_design_record()


@pytest.fixture(scope="module")
def real_records() -> list[dict]:
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    return g.real_applicability_records(profile)


@pytest.fixture(scope="module")
def consequences(record: dict, real_records: list[dict]) -> list:
    return d.fork_consequences(record["rows"], real_records)


@pytest.fixture(scope="module")
def facts(record: dict, real_records: list[dict]) -> dict:
    return g.measured_facts(record, real_records)


def _packet_text() -> str:
    data = g.PACKET_PATH.read_bytes()
    assert b"\r" not in data
    return data.decode("utf-8")


def _record_text() -> str:
    data = g.CHECKPOINT_PATH.read_bytes()
    assert b"\r" not in data
    return data.decode("utf-8")


def _expected_packet(record: dict, consequences: list, facts: dict) -> str:
    return g.render_review_packet(
        record=record,
        record_sha256=PINNED_DIGEST,
        consequences=consequences,
        facts=facts,
    )


def _section(text: str, heading: str) -> str:
    lines = text.split("\n")
    start = lines.index(heading)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start:end])


def test_review_packet_figures_are_computed_by_derive(
    record: dict, consequences: list, facts: dict
) -> None:
    committed = _packet_text()
    expected = _expected_packet(record, consequences, facts)
    assert g.packet_problems(committed, expected) == []
    # Planted control: one count changed in a copy is reported, by line.
    planted = committed.replace("| 0 | 0 | 17 | 0 |", "| 0 | 0 | 16 | 0 |", 1)
    assert planted != committed
    problems = g.packet_problems(planted, expected)
    assert len(problems) == 1
    assert problems[0].startswith("line ")


def test_forks_that_move_no_count_show_equal_figures(
    record: dict, consequences: list, facts: dict
) -> None:
    packet = _packet_text()
    no_movement = set()
    for entry in consequences:
        fork = entry["fork_id"]
        in_section = g.NO_MOVEMENT_LINE in g.packet_fork_section(packet, fork)
        assert in_section == g.moves_no_count(entry), fork
        if in_section:
            no_movement.add(fork)
            figures = {
                (
                    tuple(sorted(v["baseline_view"].items())),
                    tuple(sorted(v["permissive_view"].items())),
                )
                for v in entry["values"]
            }
            assert len(figures) == 1, fork
    assert {"EMS_ACQUISITION", "NO_CRITERION_OUTCOME"} <= no_movement
    for fork in ("EMS_ACQUISITION", "NO_CRITERION_OUTCOME"):
        assert "does not change either count in this phase" in g.QUESTIONS[fork]
    # Planted control: one EMS_ACQUISITION figure changed in a copy renders without the line.
    changed = copy.deepcopy(consequences)
    entry = next(e for e in changed if e["fork_id"] == "EMS_ACQUISITION")
    entry["values"][0]["permissive_view"]["fixture_evaluable_count"] += 1
    assert not g.moves_no_count(entry)
    rendered = _expected_packet(record, changed, facts)
    assert g.NO_MOVEMENT_LINE not in g.packet_fork_section(rendered, "EMS_ACQUISITION")


def test_review_packet_carries_no_agent_conclusion(record: dict) -> None:
    packet = _packet_text()
    checkpoint = _record_text()
    scope = g.scannable_text(packet, record) + "\n" + g.agent_authored_checkpoint_text(checkpoint)
    assert g.AGENT_CONCLUSION_PATTERN.findall(scope) == []
    assert g.PREFERENCE_RE.findall(scope) == []
    skeleton = g.render_checkpoint_skeleton()
    # Planted control: the sentence in the record header is found.
    planted = skeleton.replace("\n\n", f"\n\n{PLANTED_SENTENCE}\n\n", 1)
    assert PLANTED_SENTENCE in planted
    assert g.AGENT_CONCLUSION_PATTERN.search(g.agent_authored_checkpoint_text(planted))
    # The same sentence as an item's free-text notes is excluded from the scope.
    twin = g.ruled_variant(skeleton, {"SEAM": "Other"}, {"SEAM": PLANTED_SENTENCE})
    assert PLANTED_SENTENCE in twin
    assert g.free_text_notes(twin, "SEAM") == PLANTED_SENTENCE
    excluded = g.agent_authored_checkpoint_text(twin)
    assert PLANTED_SENTENCE not in excluded
    assert g.AGENT_CONCLUSION_PATTERN.search(excluded) is None


def test_review_packet_groups_rows_by_fork(record: dict, consequences: list) -> None:
    packet = _packet_text()
    row_pattern = re.compile(r"^- (EMS-CTRL-\d+): ", re.MULTILINE)
    for entry in consequences:
        fork = entry["fork_id"]
        listed = row_pattern.findall(g.packet_fork_section(packet, fork))
        assert listed == entry["rows_depending"], fork
        from_record = [r["control_id"] for r in record["rows"] if fork in r["fork_dependencies"]]
        assert listed == from_record, fork


def test_design_record_digest_is_pinned() -> None:
    assert PINNED_DIGEST == g.FROZEN_DESIGN_RECORD_SHA256
    working = hashlib.sha256(g.DESIGN_RECORD_PATH.read_bytes()).hexdigest()
    assert working == PINNED_DIGEST
    blob = subprocess.run(
        ["git", "cat-file", "blob", f"HEAD:{g.DESIGN_RECORD_RELATIVE_PATH}"],
        cwd=g.REPO_ROOT,
        check=True,
        capture_output=True,
    ).stdout
    assert hashlib.sha256(blob).hexdigest() == PINNED_DIGEST
    assert PINNED_DIGEST in _packet_text()
    assert PINNED_DIGEST in _record_text()


def test_the_measured_facts_are_computed(
    record: dict, real_records: list[dict], facts: dict
) -> None:
    assert g.measured_facts(record, real_records) == facts
    section = _section(_packet_text(), "## Measured facts")
    expected_lines = "\n".join(g._facts_lines(facts))
    assert expected_lines in section
    # The CRITERIA_SOURCE question's claim: no row has a catalog description.
    assert facts["catalog_description_present_count"] == 0
    assert all(not row["ems_facts"]["catalog_description_present"] for row in record["rows"])
    # The SEAM question's claim: all 21 real records refuse.
    assert facts["applicability_record_count"] == 21
    assert all(rec["applicability"] != "APPLICABLE" for rec in real_records)
    assert sum(facts["applicability_code_counts"].values()) == 21


def test_questions_are_pinned_neutral_and_within_tool_limits() -> None:
    assert set(g.ITEM_IDS) == set(EXPECTED_QUESTIONS) == set(g.QUESTIONS)
    for item in g.ITEM_IDS:
        question = g.QUESTIONS[item]
        assert question == EXPECTED_QUESTIONS[item], item
        assert item in question and "No option carries a preference." in question
        assert g.ITEM_HEADERS[item] == EXPECTED_HEADERS[item]
        assert g.ITEM_TITLES[item] == EXPECTED_TITLES[item]
        assert len(g.ITEM_HEADERS[item]) <= 12, item
        texts = [question, g.ITEM_TITLES[item], *g.OFFERED_OPTIONS[item]]
        texts += list(g.OPTION_DESCRIPTIONS[item].values())
        for text in texts:
            assert g.PREFERENCE_RE.search(text) is None, (item, text)
            assert "(Recommended)" not in text, (item, text)
        (first, second) = EXPECTED_OPTIONS[item]
        labels = g.OFFERED_OPTIONS[item]
        assert len(labels) == 3 and labels[-1] == "Not ruling now"
        assert labels[:2] == (first[0], second[0])
        descriptions = g.OPTION_DESCRIPTIONS[item]
        assert descriptions[first[0]] == first[1] and descriptions[second[0]] == second[1]
        assert descriptions["Not ruling now"] == f"{item} is recorded as NOT_RULED and listed open."
        for label in labels[:2]:
            text = descriptions[label]
            bare_number = re.compile(r"(?<![-\w])\d+(?![-\w])")
            assert not bare_number.search(text.replace("Phase 36", "")), (item, label)
            assert "fixture-evaluable count" not in text, (item, label)
            assert "live-reachable count" not in text, (item, label)
            assert "admitted by this ruling" not in text, (item, label)
    assert "(Recommended)" not in _packet_text()
    assert "(Recommended)" not in g.agent_authored_checkpoint_text(_record_text())
    assert all(len(call) <= 4 for call in g.ASK_CALLS)
    assert sorted(item for call in g.ASK_CALLS for item in call) == sorted(g.ITEM_IDS)
    assert sorted(item for topic in g.TOPICS for item in topic) == sorted(g.ITEM_IDS)
    assert len(g.TOPICS) == 6
    assert g.TOPICS[3] == ("VOCABULARY", "PRESENCE_ONLY")
    assert g.ASK_CALLS == (
        ("SEAM", "CRITERIA_SOURCE", "NO_CRITERION_OUTCOME"),
        ("VOCABULARY", "PRESENCE_ONLY", "EMS_ACQUISITION", "CTRL_033"),
    )


def test_the_packet_tells_the_developer_topic_four_is_two_questions() -> None:
    notice = g.TOPIC_FOUR_NOTICE
    assert "Topic four (VOCABULARY / PRESENCE_ONLY) is asked as two questions" in notice
    assert notice in _section(_packet_text(), "## How the questions are asked")
    assert notice in g.checkpoint_header(_record_text())


def test_every_offered_label_maps_to_an_admitted_value() -> None:
    for item in g.ITEM_IDS:
        mapping = g.LABEL_TO_FORK_VALUE[item]
        first, second, not_now = g.OFFERED_OPTIONS[item]
        assert mapping[first] == d.ADMITTED_VALUES[item][0]
        assert mapping[second] == d.ADMITTED_VALUES[item][1]
        assert mapping[not_now] == d.NOT_RULED == "NOT_RULED"
        assert set(mapping) == set(g.OFFERED_OPTIONS[item])


def test_the_packet_shows_the_questions_exactly_as_they_will_be_asked() -> None:
    section = _section(_packet_text(), "## Questions as they will be asked")
    for item in g.ITEM_IDS:
        assert f"Header: {EXPECTED_HEADERS[item]}\n" in section, item
        assert f"Question: {EXPECTED_QUESTIONS[item]}\n" in section, item
        (first, second) = EXPECTED_OPTIONS[item]
        for label, description in (first, second):
            assert f"- `{label}`: {description}\n" in section, (item, label)
        assert f"- `Not ruling now`: {item} is recorded as NOT_RULED and listed open." in section


def test_checkpoint_record_shape_unruled_and_ruled() -> None:
    text = _record_text()
    skeleton = g.render_checkpoint_skeleton()
    assert g.checkpoint_header(text) == g.checkpoint_header(skeleton)
    assert g.asked_item_problems(text) == []
    variant = g.ruled_variant(skeleton, {"SEAM": "Admit the seam", "CTRL_033": "By design"})
    selections = g.ruled_selection(variant)
    assert selections["SEAM"] == "Admit the seam"
    assert selections["CTRL_033"] == "By design"
    assert [i for i in g.ITEM_IDS if selections[i] is None] == [
        "CRITERIA_SOURCE",
        "NO_CRITERION_OUTCOME",
        "VOCABULARY",
        "PRESENCE_ONLY",
        "EMS_ACQUISITION",
    ]
    problems = ruling_record_problems(variant)
    assert problems == sorted(f"RULING_SECTION_NOT_YET_RULED: {n}" for n in (2, 3, 4, 5, 6))
    assert g.asked_item_problems(variant) == []


def test_checkpoint_record_states_it_is_never_auto_approvable() -> None:
    header = g.checkpoint_header(_record_text())
    for statement in (
        "has not been performed",
        "Only the orchestrator writes a ruling field, and only verbatim.",
        "Committed alone, before any tracking write.",
        "A partial ruling closes only what it covers.",
        "Never auto-approvable.",
        "never auto-approved",
        "workflow.auto_advance",
        "workflow._auto_chain_active",
        "workflow.human_verify_mode",
        "D34-21",
    ):
        assert statement in header, statement


def test_asked_item_check_fires_on_an_altered_question_or_label() -> None:
    skeleton = g.render_checkpoint_skeleton()
    base = g.ruled_variant(skeleton, {"SEAM": "Admit the seam"})
    assert g.asked_item_problems(base) == []
    question = g.QUESTIONS["SEAM"]
    altered_question = base.replace(question, question.replace("May Phase 36", "Must Phase 36"))
    assert altered_question != base
    assert g.asked_item_problems(altered_question) == [
        "SEAM: recorded question does not match QUESTIONS"
    ]
    altered_label = base.replace("`Do not admit`", "`Decline`")
    assert altered_label != base
    assert g.asked_item_problems(altered_label) == [
        "SEAM: recorded options do not match OFFERED_OPTIONS"
    ]


def test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other() -> None:
    skeleton = g.render_checkpoint_skeleton()
    unoffered = g.ruled_variant(skeleton, {"SEAM": "Maybe"})
    assert g.asked_item_problems(unoffered) == ["SEAM: selection 'Maybe' is not offered or Other"]
    bare_other = g.ruled_variant(skeleton, {"SEAM": "Other"})
    assert g.asked_item_problems(bare_other) == ["SEAM: selection 'Other' without free-text notes"]
    with_notes = g.ruled_variant(skeleton, {"SEAM": "Other"}, {"SEAM": "a condition"})
    assert g.asked_item_problems(with_notes) == []
    for item in g.ITEM_IDS:
        for label in g.OFFERED_OPTIONS[item]:
            assert g.asked_item_problems(g.ruled_variant(skeleton, {item: label})) == []


def test_checkpoint_state_is_not_performed_until_a_ruling_exists() -> None:
    skeleton = g.render_checkpoint_skeleton()
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"
    ruled = g.ruled_variant(skeleton, {"SEAM": "Not ruling now"})
    assert g.checkpoint_state(ruled) == "PERFORMED"
    assert g.ruled_selection(ruled)["SEAM"] == "Not ruling now"
