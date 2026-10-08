"""D36-01 gate tests (36-07): the packet is computed, carries no agent conclusion, the design
record is frozen by digest, the 25 questions are pinned, and the checkpoint record is unruled.

Every test holds over both the unruled record and a correctly ruled one: the record changes at the
ruling commit, and a test that fails over a genuine ruling is repaired here, never in the record.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_criteria_gate.py
"""

from __future__ import annotations

import hashlib
import itertools
import json
import re
from typing import Final

import demo3_criteria_gate as g
import demo3_field_measurement as m
import pytest

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo3_comparison_kinds as kinds
from hayes_verify import demo3_control_collectors as collectors
from hayes_verify import demo3_control_evaluators as ev
from hayes_verify import demo3_support_derivation as d
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit, ruling_record_problems

PINNED_DIGEST: Final[str] = "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60"
QUESTIONS_DIGEST: Final[str] = (
    "2c948647815a6758ba49a54e8f0f3360"
    "d70155ef041c2250d94978f6190edf5a"
)
PLANTED_SENTENCE: Final[str] = "We conclude the first criterion should be admitted."
TAIL: Final[str] = (
    " No option carries a preference. To state a condition, choose Other and type it; it is "
    "recorded verbatim, and the item stays not ruled."
)
NOT_RULING_NOW: Final[str] = "Not ruling now"
SECTION: Final[str] = "§"

CRITERION_CONTROLS: Final[tuple[str, ...]] = (
    "009",
    "010",
    "011",
    "012",
    "013",
    "014",
    "015",
    "017",
    "018",
    "019",
    "020",
    "021",
    "022",
    "039",
    "042",
    "079",
)
NOT_ASKED: Final[tuple[str, ...]] = ("030", "033", "052", "062", "075")

# The plan's nine value and reading items, typed again here so a reworded helper is caught.
# Each: (header, title, question before the tail, ((label, description), ...)).
EXPECTED_VALUE_ITEMS: Final[dict[str, tuple[str, str, str, tuple[tuple[str, str], ...]]]] = {
    "REVIEW_COUNT_010": (
        "Count 010",
        "Minimum approving review count for EMS-CTRL-010",
        (
            "REVIEW_COUNT_010 (D36-03): What minimum required_approving_review_count must "
            "EMS-CTRL-010's branch protection reply show? This value is used only if "
            "CRITERION_010 is admitted; while it is not ruled, EMS-CTRL-010 emits UNSUPPORTED "
            "with THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (("1", "The minimum is 1."), ("2", "The minimum is 2."), ("3", "The minimum is 3.")),
    ),
    "REVIEW_COUNT_039": (
        "Count 039",
        "Minimum environment reviewer count for EMS-CTRL-039",
        (
            "REVIEW_COUNT_039 (D36-03): What minimum reviewer count must an environment show "
            "for EMS-CTRL-039? An environment's count is the number of reviewers entries "
            "across its protection_rules. This value is used only if CRITERION_039 is "
            "admitted; while it is not ruled, EMS-CTRL-039 emits UNSUPPORTED with "
            "THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (("1", "The minimum is 1."), ("2", "The minimum is 2."), ("3", "The minimum is 3.")),
    ),
    "TAG_PATTERN_013": (
        "Tag 013",
        "Tag pattern EMS-CTRL-013's tag-target rulesets name",
        (
            "TAG_PATTERN_013 (D36-03): Which tag pattern must EMS-CTRL-013's tag-target "
            "rulesets name? Each conditions.ref_name.include entry of a ruleset whose target "
            "is tag is compared with the ruled pattern as an exact string; READING_013 asks "
            "how the entries combine. This value is used only if CRITERION_013 is admitted; "
            "while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED with "
            "THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (
            ("refs/tags/*", "The ruled pattern is refs/tags/*."),
            ("refs/tags/v*", "The ruled pattern is refs/tags/v*."),
            ("~ALL", "The ruled pattern is ~ALL."),
        ),
    ),
    "SAMPLE_SIZE_014": (
        "Sample 014",
        "Pull request sample size for EMS-CTRL-014",
        (
            "SAMPLE_SIZE_014 (D36-03): How many pull requests form EMS-CTRL-014's sample? The "
            "first N pull request nodes of the recorded reply are taken in recorded order; "
            "fewer than N recorded is EVIDENCE_INSUFFICIENT. This value is used only if "
            "CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED "
            "with THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (
            ("5", "The sample is the first 5 pull requests."),
            ("10", "The sample is the first 10 pull requests."),
            ("25", "The sample is the first 25 pull requests."),
        ),
    ),
    "LINK_MINIMUM_014": (
        "Link 014",
        "Minimum linked issues per sampled pull request",
        (
            "LINK_MINIMUM_014 (Open Question 3): What minimum "
            "closingIssuesReferences.totalCount must a sampled pull request show for "
            "EMS-CTRL-014? The design record lists only SAMPLE_SIZE as unruled, but the "
            "comparison also needs this value. It is used only if CRITERION_014 is admitted; "
            "while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with "
            "THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (("1", "The minimum is 1."), ("2", "The minimum is 2.")),
    ),
    "READING_013": (
        "Reading 013",
        "How EMS-CTRL-013's tag patterns combine",
        (
            "READING_013 (Open Question 3): How do the include entries of EMS-CTRL-013's "
            "tag-target rulesets combine? The design record states no rule. With no tag-target "
            "ruleset the comparison does not match under either option. Used only if "
            "CRITERION_013 is admitted; while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED "
            "with READING_NOT_DEVELOPER_RULED."
        ),
        (
            (
                "Every entry",
                "Every include entry of every tag-target ruleset must equal the ruled pattern.",
            ),
            (
                "Any entry",
                "At least one include entry of a tag-target ruleset must equal the ruled pattern.",
            ),
        ),
    ),
    "READING_014": (
        "Reading 014",
        "How EMS-CTRL-014's sampled pull requests combine",
        (
            "READING_014 (Open Question 3): How do the sampled pull requests of EMS-CTRL-014 "
            "combine? The design record states no rule. With an empty sample the comparison "
            "does not match under either option. Used only if CRITERION_014 is admitted; "
            "while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with "
            "READING_NOT_DEVELOPER_RULED."
        ),
        (
            ("Every pull request", "Every sampled pull request must meet LINK_MINIMUM_014."),
            ("Any pull request", "At least one sampled pull request must meet LINK_MINIMUM_014."),
        ),
    ),
    "READING_039": (
        "Reading 039",
        "How EMS-CTRL-039's environments combine",
        (
            "READING_039 (Open Question 3): How do the environments of EMS-CTRL-039 combine? "
            "The design record states no rule. With no environment the comparison does not "
            "match under either option. Used only if CRITERION_039 is admitted; while it is "
            "not ruled, EMS-CTRL-039 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED."
        ),
        (
            ("Every environment", "Every environment must meet REVIEW_COUNT_039."),
            ("Any environment", "At least one environment must meet REVIEW_COUNT_039."),
        ),
    ),
    "PATTERN_042": (
        "Pattern 042",
        "Literal EMS-CTRL-042's workflow text must contain",
        (
            "PATTERN_042 (Open Question 3): Which literal must EMS-CTRL-042's workflow text "
            "contain? The design record's expected value, infrastructure scanner name, is a "
            "description, not a literal. The ruled literal is matched as an exact, "
            "case-sensitive substring. Used only if CRITERION_042 is admitted; while it is "
            "not ruled, EMS-CTRL-042 emits UNSUPPORTED with PATTERN_NOT_DEVELOPER_RULED."
        ),
        (
            ("checkov", "The literal is checkov."),
            ("tfsec", "The literal is tfsec."),
            ("trivy", "The literal is trivy."),
        ),
    ),
}

EXPECTED_TARGETS: Final[dict[str, tuple[str, str]]] = {
    "REVIEW_COUNT_010": ("EMS-CTRL-010", "REVIEW_COUNT"),
    "REVIEW_COUNT_039": ("EMS-CTRL-039", "REVIEW_COUNT"),
    "TAG_PATTERN_013": ("EMS-CTRL-013", "TAG_PATTERN"),
    "SAMPLE_SIZE_014": ("EMS-CTRL-014", "SAMPLE_SIZE"),
    "LINK_MINIMUM_014": ("EMS-CTRL-014", "LINK_MINIMUM"),
    "READING_013": ("EMS-CTRL-013", "AGGREGATION"),
    "READING_014": ("EMS-CTRL-014", "AGGREGATION"),
    "READING_039": ("EMS-CTRL-039", "AGGREGATION"),
    "PATTERN_042": ("EMS-CTRL-042", "PATTERN"),
}


@pytest.fixture(scope="module")
def record() -> dict:
    return g.load_design_record()


@pytest.fixture(scope="module")
def ruling() -> dict:
    return g.load_design_ruling()


@pytest.fixture(scope="module")
def real_records() -> list[dict]:
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    return g.real_applicability_records(profile)


@pytest.fixture(scope="module")
def expected_packet(record: dict, ruling: dict, real_records: list[dict]) -> str:
    return g.render_review_packet(
        record=record, record_sha256=PINNED_DIGEST, ruling=ruling, records=real_records
    )


def _packet_text() -> str:
    data = g.PACKET_PATH.read_bytes()
    assert b"\r" not in data
    return data.decode("utf-8")


def _record_text() -> str:
    data = g.CHECKPOINT_PATH.read_bytes()
    assert b"\r" not in data
    return data.decode("utf-8")


def _criterion_item(number: str) -> str:
    return f"CRITERION_{number}"


def test_review_packet_is_the_renderers_output(expected_packet: str) -> None:
    committed = _packet_text()
    assert g.packet_problems(committed, expected_packet) == []
    # Planted control: one figure changed in a copy is reported, by line.
    planted = committed.replace("Fixture-evaluable: 16 of 21", "Fixture-evaluable: 15 of 21", 1)
    assert planted != committed
    problems = g.packet_problems(planted, expected_packet)
    assert len(problems) == 1
    assert problems[0].startswith("line ")


def test_the_hypothetical_views_do_not_depend_on_which_offered_value(
    record: dict, ruling: dict, real_records: list[dict]
) -> None:
    rows = record["rows"]
    reference = g.hypothetical_views(rows, ruling, real_records, 0)
    for pick in (1, 2, 3, 4):
        assert g.hypothetical_views(rows, ruling, real_records, pick) == reference, pick
    # A mixed choice, a different offered value for each value item, gives the same figures.
    mixed = g.hypothetical_values(admitted=True)
    for index, item in enumerate(g.VALUE_ITEMS):
        offered = g.offered_values(item)
        mixed[item] = offered[(index * 2 + 1) % len(offered)]
    derived = g._derive_from_values(rows, ruling, real_records, mixed)
    assert g._figures(derived) == reference["every_criterion_admitted"]
    # The views are not constants: the figures follow the criterion answers.
    assert reference["every_criterion_admitted"]["fixture_evaluable_count"] == 16
    assert reference["no_criterion_admitted"]["fixture_evaluable_count"] == 0
    assert reference["every_criterion_admitted"]["live_reachable_count"] == 0
    assert reference["no_criterion_admitted"]["live_reachable_count"] == 0
    one_out = g.hypothetical_values(admitted=True)
    one_out["CRITERION_009"] = ev.NOT_ADMITTED
    moved = g._figures(g._derive_from_values(rows, ruling, real_records, one_out))
    assert moved["fixture_evaluable_count"] == 15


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
    # Planted control: the sentence in the packet is found.
    planted_packet = packet.replace("\n\n", f"\n\n{PLANTED_SENTENCE}\n\n", 1)
    assert g.AGENT_CONCLUSION_PATTERN.search(g.scannable_text(planted_packet, record))
    # The same sentence as an item's free-text notes is excluded from the scope.
    twin = g.ruled_variant(
        skeleton, {"CRITERION_009": "Other"}, {"CRITERION_009": PLANTED_SENTENCE}
    )
    assert PLANTED_SENTENCE in twin
    assert g.free_text_notes(twin, "CRITERION_009") == PLANTED_SENTENCE
    excluded = g.agent_authored_checkpoint_text(twin)
    assert PLANTED_SENTENCE not in excluded
    assert g.AGENT_CONCLUSION_PATTERN.search(excluded) is None


def test_design_record_digest_is_pinned() -> None:
    assert PINNED_DIGEST == g.FROZEN_DESIGN_RECORD_SHA256
    working = hashlib.sha256(g.DESIGN_RECORD_PATH.read_bytes()).hexdigest()
    assert working == PINNED_DIGEST
    head = reader.resolve_head_commit(repository_root=m.REPO_ROOT)
    blob = blob_at_commit(head, g.DESIGN_RECORD_RELATIVE_PATH, repository_root=m.REPO_ROOT)
    assert blob is not None
    raw = reader.read_blob_bytes(blob, repository_root=m.REPO_ROOT)
    assert hashlib.sha256(raw).hexdigest() == PINNED_DIGEST
    assert PINNED_DIGEST in _packet_text()
    assert PINNED_DIGEST in _record_text()


def test_the_packet_states_each_reading_from_the_evaluators_own_constants(
    record: dict,
    ruling: dict,
    real_records: list[dict],
    expected_packet: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    packet = _packet_text()
    rows = {row["control_id"]: row for row in record["rows"]}
    for number in CRITERION_CONTROLS:
        control = f"EMS-CTRL-{number}"
        section = g.packet_section(packet, f"## {_criterion_item(number)}")
        kind, expected = ev.CRITERION_DESIGN[control]
        proposal = rows[control]["proposal"]
        assert (kind, expected) == (proposal["comparison_kind"], proposal["expected"]), control
        assert f"- Comparison kind: {kind}." in section, control
        reads = rows[control]["observation"]["reads"]
        assert f"- Read, quoted from the design record: {reads}\n" in section
        assert collectors.READ_DESCRIPTIONS[control] in section, control
        for slot, basis in collectors.CONTROL_SLOTS[control]:
            assert f"`{slot}` ({basis})" in section, (control, slot)
        for verdict in (kinds.MATCH, kinds.MISMATCH, kinds.NOT_COMPARABLE):
            outcome, code = ev._outcome_for_verdict(verdict, control)
            assert f"{verdict} gives {outcome} with {code}" in section, (control, verdict)
        presence = "a match routes to human review and is never the pass outcome"
        assert (presence in section) == (kind in kinds.PRESENCE_KINDS), control
        function = getattr(kinds, kinds.KIND_FUNCTION_NAMES[kind])
        assert " ".join(function.__doc__.split()) in section, control
        if kind == kinds.FIELD_EQUALS:
            value = kinds.expected_value(expected)[1]
            assert f"is read as the JSON {g._TYPE_NAMES[type(value)]} " in section, control
    for codes in (ev.APPLICABILITY_CODES, ev.EVIDENCE_QUALITY_CODES, ev.CRITERION_CODES):
        assert ", ".join(codes) in packet
    for control, reason in ev.RECORDED_REASONS.items():
        assert f"- {control}: {reason}\n" in packet, control
    # Each value question's stated reason is the code the evaluators emit for that item unruled.
    for item in g.VALUE_ITEMS:
        control = g.ITEM_TARGETS[item][0]
        values = {_criterion_item(control[-3:]): ev.ADMITTED}
        for other in g.value_items_of(control):
            values[other] = g.offered_values(other)[0]
        values[item] = ev.NOT_RULED
        entry = g.criteria_from_values(values, record["rows"])[control]
        code = ev.criterion_availability_code(control, entry)
        assert f"{control} emits UNSUPPORTED with {code}." in g.QUESTIONS[item], item
        assert f"emits {ev.STOP_OUTCOME} with {code}." in g.packet_section(packet, f"## {item}")
    # Planted control: a changed slot constant changes the rendered section, so the packet is
    # computed from the constants and not typed.
    planted_slots = (("S009_PLANTED", collectors.PUBLISHED_API_SHAPE),)
    monkeypatch.setitem(collectors.CONTROL_SLOTS, "EMS-CTRL-009", planted_slots)
    rendered = g.render_review_packet(
        record=record, record_sha256=PINNED_DIGEST, ruling=ruling, records=real_records
    )
    assert rendered != expected_packet
    assert "`S009_PLANTED`" in g.packet_section(rendered, "## CRITERION_009")
    assert g.packet_problems(packet, rendered) != []


def test_questions_are_pinned_neutral_and_within_tool_limits() -> None:
    assert len(g.ITEM_IDS) == 25 and len(set(g.ITEM_IDS)) == 25
    for mapping in (g.QUESTIONS, g.ITEM_HEADERS, g.ITEM_TITLES, g.OFFERED_OPTIONS):
        assert set(mapping) == set(g.ITEM_IDS)
    count_phrases = ("fixture-evaluable", "live-reachable", "admitted by this ruling", "moves")
    for item in g.ITEM_IDS:
        question = g.QUESTIONS[item]
        assert question.endswith(TAIL), item
        assert question.startswith(f"{item} ("), item
        assert len(g.ITEM_HEADERS[item]) <= 12, item
        labels = g.OFFERED_OPTIONS[item]
        assert len(labels) in (3, 4) and labels[-1] == NOT_RULING_NOW, item
        assert len(set(labels)) == len(labels), item
        descriptions = g.OPTION_DESCRIPTIONS[item]
        assert set(descriptions) == set(labels), item
        assert descriptions[NOT_RULING_NOW] == f"{item} is recorded as NOT_RULED and listed open."
        texts = [question, g.ITEM_TITLES[item], *labels, *descriptions.values()]
        for text in texts:
            assert g.PREFERENCE_RE.search(text) is None, (item, text)
            assert "(Recommended)" not in text, (item, text)
        for label in labels[:-1]:
            for phrase in count_phrases:
                assert phrase not in descriptions[label], (item, label)
    assert "(Recommended)" not in _packet_text()
    assert "(Recommended)" not in g.agent_authored_checkpoint_text(_record_text())
    assert all(len(call) <= 4 for call in g.ASK_CALLS)
    assert [len(call) for call in g.ASK_CALLS] == [4, 4, 4, 4, 4, 4, 1]
    assert [item for call in g.ASK_CALLS for item in call] == list(g.ITEM_IDS)
    blob = json.dumps(
        [g.ITEM_IDS, g.ITEM_HEADERS, g.QUESTIONS, g.OFFERED_OPTIONS, g.OPTION_DESCRIPTIONS],
        sort_keys=True,
        separators=(",", ":"),
    )
    assert hashlib.sha256(blob.encode("utf-8")).hexdigest() == QUESTIONS_DIGEST


def test_the_value_questions_are_the_plans_verbatim_text() -> None:
    assert g.VALUE_ITEMS == tuple(EXPECTED_VALUE_ITEMS)
    for item, (header, title, body, options) in EXPECTED_VALUE_ITEMS.items():
        assert g.ITEM_HEADERS[item] == header, item
        assert g.ITEM_TITLES[item] == title, item
        assert g.QUESTIONS[item] == body + TAIL, item
        labels = tuple(label for label, _text in options)
        assert g.OFFERED_OPTIONS[item] == (*labels, NOT_RULING_NOW), item
        for label, description in options:
            assert g.OPTION_DESCRIPTIONS[item][label] == description, (item, label)


def test_every_offered_label_maps_to_a_contract_value(record: dict) -> None:
    rows = record["rows"]
    for item in g.ITEM_IDS:
        mapping = g.LABEL_TO_VALUE[item]
        assert set(mapping) == set(g.OFFERED_OPTIONS[item]), item
        assert mapping[NOT_RULING_NOW] == ev.NOT_RULED == "NOT_RULED", item
        # `Other`, an unasked item and free text are never mapped onto an option.
        for stray in ("Other", None, "Admit as proposed!", " 1", "1 "):
            assert g.mapped_value(item, stray) == ev.NOT_RULED, (item, stray)
    for item in g.CRITERION_ITEMS:
        assert g.LABEL_TO_VALUE[item]["Admit as proposed"] == "ADMITTED"
        assert g.LABEL_TO_VALUE[item]["Do not admit"] == "NOT_ADMITTED"
    for item in ("REVIEW_COUNT_010", "REVIEW_COUNT_039", "SAMPLE_SIZE_014", "LINK_MINIMUM_014"):
        for label in g.OFFERED_OPTIONS[item][:-1]:
            value = g.LABEL_TO_VALUE[item][label]
            assert type(value) is int and str(value) == label, (item, label)
    for item in ("TAG_PATTERN_013", "PATTERN_042"):
        for label in g.OFFERED_OPTIONS[item][:-1]:
            assert g.LABEL_TO_VALUE[item][label] == label, (item, label)
    for item in ("READING_013", "READING_014", "READING_039"):
        every, any_, _ = g.OFFERED_OPTIONS[item]
        assert g.LABEL_TO_VALUE[item][every] == "EVERY"
        assert g.LABEL_TO_VALUE[item][any_] == "ANY"
    # Every mapped value is one the evaluators accept for its value id.
    for item in g.VALUE_ITEMS:
        control = g.ITEM_TARGETS[item][0]
        for value in g.offered_values(item):
            values = {_criterion_item(control[-3:]): ev.ADMITTED, item: value}
            entry = g.criteria_from_values(values, rows)[control]
            assert ev._criteria_malformed(control, entry) is False, (item, value)


def test_items_target_exactly_the_sixteen_controls_and_their_value_ids(record: dict) -> None:
    assert g.CRITERION_ITEMS == tuple(_criterion_item(n) for n in CRITERION_CONTROLS)
    assert g.ASKED_CONTROLS == tuple(f"EMS-CTRL-{n}" for n in CRITERION_CONTROLS)
    assert dict(g.ITEM_TARGETS) == {**{i: None for i in g.CRITERION_ITEMS}, **EXPECTED_TARGETS}
    by_control: dict[str, set[str]] = {}
    for control, value_id in EXPECTED_TARGETS.values():
        by_control.setdefault(control, set()).add(value_id)
    assert by_control == {c: set(ids) for c, ids in ev.REQUIRED_VALUE_IDS.items()}
    for number in NOT_ASKED:
        control = f"EMS-CTRL-{number}"
        assert control not in g.ASKED_CONTROLS
        assert not any(number in item for item in g.ITEM_IDS)
        assert all(target is None or target[0] != control for target in g.ITEM_TARGETS.values())
        assert g.criteria_from_values({}, record["rows"]).get(control) is None
    criteria = g.criteria_from_values({}, record["rows"])
    assert tuple(criteria) == g.ASKED_CONTROLS
    for control, entry in criteria.items():
        assert entry["decision"] == ev.NOT_RULED
        assert set(entry["ruled_values"]) == set(ev.REQUIRED_VALUE_IDS.get(control, ()))
        assert set(entry["ruled_values"].values()) <= {ev.NOT_RULED}
    assert set(g.NOT_ASKED_CONTROLS) == {f"EMS-CTRL-{n}" for n in NOT_ASKED}


def test_the_packet_shows_the_questions_exactly_as_they_will_be_asked() -> None:
    section = g.packet_section(_packet_text(), "## Questions as they will be asked")
    for call_number, call in enumerate(g.ASK_CALLS, start=1):
        for item in call:
            block = f"### {item}\n\nHeader: {g.ITEM_HEADERS[item]}\nAsk call: {call_number}\n"
            assert block in section, item
            assert f"\nQuestion: {g.QUESTIONS[item]}\n" in section, item
            for label in g.OFFERED_OPTIONS[item]:
                line = f"- `{label}`: {g.OPTION_DESCRIPTIONS[item][label]}\n"
                assert line in section, (item, label)
    assert section.count("\nQuestion: ") == 25
    # The criterion question follows its template for every control.
    for number in CRITERION_CONTROLS:
        question = g.QUESTIONS[_criterion_item(number)]
        item = _criterion_item(number)
        assert question.startswith(f"{item} (D36-02): Is the proposed criterion for EMS-CTRL-")
        assert f"36-REVIEW-PACKET.md {SECTION} {item} states how Hayes reads it" in question


def _transform_disagreements(transform, rows: list, records: list, ruling: dict) -> list[str]:
    """Where `transform` and the evaluators' own criterion gate disagree, over every label
    combination of every criterion item and the value items its control depends on."""
    problems: list[str] = []
    by_control = {row["control_id"]: row for row in rows}
    for item in g.CRITERION_ITEMS:
        control = g.control_of(item)
        owned = g.value_items_of(control)
        axes = [g.OFFERED_OPTIONS[item]] + [g.OFFERED_OPTIONS[v] for v in owned]
        for labels in itertools.product(*axes):
            selections = dict(zip((item, *owned), labels, strict=True))
            criteria = g.criteria_from_values(g.values_from_selections(selections), rows)
            code = ev.criterion_availability_code(control, criteria[control])
            after = transform(rows, criteria)
            row = next(r for r in after if r["control_id"] == control)
            if code is None:
                ok = (
                    "CRITERIA_SOURCE" not in row["fork_dependencies"]
                    and row["proposal"] == by_control[control]["proposal"]
                )
            else:
                ok = row["proposal"] == {"kind": "UNSUPPORTED_REASON", "code": code}
            derived = d.derive(after, ruling, records)
            state = next(c for c in derived["controls"] if c["control_id"] == control)
            expected_reason = "FIXTURE_EVALUABLE_UNDER_RULING" if code is None else code
            ok = ok and state["fixture_evaluable"] == {
                "value": code is None,
                "reason": expected_reason,
            }
            if not ok:
                problems.append(f"{control} {labels} code {code}")
    return problems


def _always_strip(rows: list, criteria: object) -> list[dict]:
    """A planted wrong transform: every asked control is treated as available."""
    stripped = []
    for row in g.post_criteria_rows(rows, criteria):
        copied = dict(row)
        if row["control_id"] in g.ASKED_CONTROLS:
            copied["proposal"] = dict(
                next(r for r in rows if r["control_id"] == row["control_id"])["proposal"]
            )
            copied["fork_dependencies"] = [
                f for f in row["fork_dependencies"] if f != "CRITERIA_SOURCE"
            ]
        stripped.append(copied)
    return stripped


def test_post_criteria_rows_agree_with_criterion_availability(
    record: dict, ruling: dict, real_records: list[dict]
) -> None:
    rows = record["rows"]
    snapshot = json.dumps(rows, sort_keys=True)
    assert _transform_disagreements(g.post_criteria_rows, rows, real_records, ruling) == []
    assert json.dumps(rows, sort_keys=True) == snapshot
    # Planted control: a transform that ignores the gate is reported.
    assert _transform_disagreements(_always_strip, rows, real_records, ruling) != []
    # The 33 and the four recorded-reason rows.
    after = {row["control_id"]: row for row in g.post_criteria_rows(rows, {})}
    before = {row["control_id"]: row for row in rows}
    assert after["EMS-CTRL-033"]["proposal"] == {
        "kind": "UNSUPPORTED_REASON",
        "code": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
    }
    for number in ("030", "052", "062", "075"):
        assert after[f"EMS-CTRL-{number}"] == before[f"EMS-CTRL-{number}"]
    # Every gate code the evaluators have for an asked control is reached by some combination.
    consequences = g.item_consequences(rows, real_records, ruling)
    assert tuple(consequences) == g.CRITERION_ITEMS
    seen = {entry["criterion_gate_code"] for entries in consequences.values() for entry in entries}
    assert seen == {
        None,
        ev.CRITERION_NOT_ADMITTED,
        ev.CRITERION_NOT_DEVELOPER_RULED,
        ev.THRESHOLD_NOT_DEVELOPER_RULED,
        ev.READING_NOT_DEVELOPER_RULED,
        ev.PATTERN_NOT_DEVELOPER_RULED,
    }


def test_checkpoint_record_shape_unruled_and_ruled() -> None:
    text = _record_text()
    skeleton = g.render_checkpoint_skeleton()
    assert g.checkpoint_header(text) == g.checkpoint_header(skeleton)
    headings = [line for line in text.split("\n") if line.startswith("## ")]
    assert headings == [line for line in skeleton.split("\n") if line.startswith("## ")]
    assert len(headings) == 25
    assert g.asked_item_problems(text) == []
    variant = g.ruled_variant(
        skeleton, {"CRITERION_009": "Admit as proposed", "PATTERN_042": "Not ruling now"}
    )
    selections = g.ruled_selection(variant)
    assert selections["CRITERION_009"] == "Admit as proposed"
    assert selections["PATTERN_042"] == "Not ruling now"
    unruled = [i for i in g.ITEM_IDS if selections[i] is None]
    assert unruled == [i for i in g.ITEM_IDS if i not in ("CRITERION_009", "PATTERN_042")]
    problems = ruling_record_problems(variant)
    assert problems == sorted(f"RULING_SECTION_NOT_YET_RULED: {n}" for n in range(2, 25))
    assert g.asked_item_problems(variant) == []
    everything = g.ruled_variant(skeleton, {item: NOT_RULING_NOW for item in g.ITEM_IDS})
    assert ruling_record_problems(everything) == []
    assert g.asked_item_problems(everything) == []
    assert all(value is None for value in g.ruled_selection(skeleton).values())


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
        "D36-17",
        "D36-01",
        "2026-09-17",
        PINNED_DIGEST,
    ):
        assert statement in header, statement


def test_asked_item_check_fires_on_an_altered_question_or_label() -> None:
    skeleton = g.render_checkpoint_skeleton()
    base = g.ruled_variant(
        skeleton, {"CRITERION_009": "Admit as proposed", "REVIEW_COUNT_010": "2"}
    )
    assert g.asked_item_problems(base) == []
    question = g.QUESTIONS["CRITERION_009"]
    altered = base.replace(question, question.replace("Is the proposed", "Must the proposed"))
    assert altered != base
    assert g.asked_item_problems(altered) == [
        "CRITERION_009: recorded question does not match QUESTIONS"
    ]
    altered_label = base.replace("`Do not admit`", "`Decline`")
    assert altered_label != base
    assert g.asked_item_problems(altered_label) == [
        "CRITERION_009: recorded options do not match OFFERED_OPTIONS"
    ]
    value_question = g.QUESTIONS["REVIEW_COUNT_010"]
    altered_value = base.replace(value_question, value_question.replace("What", "Which", 1))
    assert altered_value != base
    assert g.asked_item_problems(altered_value) == [
        "REVIEW_COUNT_010: recorded question does not match QUESTIONS"
    ]


def test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other() -> None:
    skeleton = g.render_checkpoint_skeleton()
    unoffered = g.ruled_variant(skeleton, {"CRITERION_009": "Maybe"})
    assert g.asked_item_problems(unoffered) == [
        "CRITERION_009: selection 'Maybe' is not offered or Other"
    ]
    bare_other = g.ruled_variant(skeleton, {"CRITERION_009": "Other"})
    assert g.asked_item_problems(bare_other) == [
        "CRITERION_009: selection 'Other' without free-text notes"
    ]
    with_notes = g.ruled_variant(skeleton, {"CRITERION_009": "Other"}, {"CRITERION_009": "a note"})
    assert g.asked_item_problems(with_notes) == []
    for item in g.ITEM_IDS:
        for label in g.OFFERED_OPTIONS[item]:
            assert g.asked_item_problems(g.ruled_variant(skeleton, {item: label})) == []


def test_checkpoint_state_is_not_performed_until_a_ruling_exists() -> None:
    skeleton = g.render_checkpoint_skeleton()
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"
    ruled = g.ruled_variant(skeleton, {"CRITERION_009": "Not ruling now"})
    assert g.checkpoint_state(ruled) == "PERFORMED"
    assert g.ruled_selection(ruled)["CRITERION_009"] == "Not ruling now"
    assert len(g.ruled_selection(skeleton)) == 25
    assert g.checkpoint_state(re.sub(r"\r", "", skeleton)) == "NOT_PERFORMED"
