"""Phase 36 close: the tests that fail if a phase-close finding returns.

T-36-33: a bundle whose problems value the evaluators cannot read in full is refused. T-36-145: a
ruling line is reported outside its ruling body whatever precedes its label. The criteria used here
are the test-only all-admitted set; they are not a developer ruling, and nothing here is a proposal
for any checkpoint item.
"""

from __future__ import annotations

import copy
import hashlib
import json

import demo3_criteria_builder as cb
import demo3_criteria_gate as g
import demo3_degraded_matrix as dm
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

REFUSED_MALFORMED = ("UNSUPPORTED", ("EVIDENCE_MALFORMED",))
REFUSED_MISSING = ("UNSUPPORTED", ("EVIDENCE_MISSING",))
_DELETE = object()

PROBLEMS_ROWS = (
    ("string_token", "READ_PATH_ABSENT", "malformed"),
    ("object", {"READ_PATH_ABSENT": True}, "malformed"),
    ("none", None, "malformed"),
    ("number", 7, "malformed"),
    ("true", True, "malformed"),
    ("deleted", _DELETE, "malformed"),
    ("non_string_member", [7], "malformed"),
    ("nested_member", [["READ_PATH_ABSENT"]], "malformed"),
    ("unknown_token", ["NOT_A_COLLECTOR_TOKEN"], "malformed"),
)
SAME_AS_CLEAN_ROWS = (("empty_list", []), ("empty_tuple", ()))
TOKEN_ROWS = (("list_token", ["READ_PATH_ABSENT"]), ("tuple_token", ("READ_PATH_ABSENT",)))
SLOT_ROWS = (
    ("slots_string", "x"),
    ("slots_object", {}),
    ("slots_none", None),
    ("slots_number", 7),
    ("slots_deleted", _DELETE),
    ("slots_non_object_member", [7]),
)
HOSTILE_OUTPUTS = (None, [], "text", 7, {}, {"classes": None})


def _clean() -> dict:
    return fx.clean_case(sc.all_admitted_test_criteria())


def _bundle_of(case: dict, control_id: str) -> dict:
    return collectors.collect_control_evidence(
        control_id, case["acquisition_output"], case["observed_content"]
    )


def _evaluate(bundle: object, case: dict, control_id: str) -> dict:
    return evaluators.evaluate_control(
        bundle, case["applicability"].get(control_id), case["criteria"].get(control_id)
    )


def _with(base: dict, key: str, value: object) -> dict:
    bundle = copy.deepcopy(base)
    if value is _DELETE:
        del bundle[key]
    else:
        bundle[key] = value
    return bundle


def _assert_pair(result: dict, expected: tuple, where: tuple) -> None:
    pair = (dm.outcome_of(result), dm.codes_of(result))
    assert pair == expected, (*where, pair, expected)
    assert result.get("input_problem") is None, (*where, result.get("input_problem"))


def _assert_shape(bundle: dict, where: tuple) -> None:
    assert type(bundle["problems"]) is list, (*where, bundle["problems"])
    assert type(bundle["slots"]) is list, (*where, bundle["slots"])
    for token in bundle["problems"]:
        assert token in collectors.COLLECTOR_PROBLEMS, (*where, token)


def test_a_bundle_whose_problems_is_not_a_list_is_refused() -> None:
    clean = _clean()
    bases = {control_id: _bundle_of(clean, control_id) for control_id in dm.CONTROL_IDS}
    baseline = {}
    for control_id, base in bases.items():
        result = _evaluate(copy.deepcopy(base), clean, control_id)
        baseline[control_id] = (dm.outcome_of(result), dm.codes_of(result))
        assert base["problems"] == [] and base["slots"] != [], control_id
    for label, value, _kind in PROBLEMS_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "problems", value), clean, control_id)
            _assert_pair(result, REFUSED_MALFORMED, (label, control_id))
    for label, value in SAME_AS_CLEAN_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "problems", value), clean, control_id)
            _assert_pair(result, baseline[control_id], (label, control_id))
    for label, value in TOKEN_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "problems", value), clean, control_id)
            _assert_pair(result, REFUSED_MALFORMED, (label, control_id))
    for label, value in SLOT_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "slots", value), clean, control_id)
            _assert_pair(result, REFUSED_MISSING, (label, control_id))
    for control_id in dm.CONTROL_IDS:
        both = _with(_with(bases[control_id], "slots", "x"), "problems", "READ_PATH_ABSENT")
        _assert_pair(_evaluate(both, clean, control_id), REFUSED_MISSING, ("both", control_id))
    for control_id in dm.CONTROL_IDS:
        _assert_shape(bases[control_id], ("clean", control_id))
    criteria = sc.all_admitted_test_criteria()
    for control_id, kind in dm.CONTROL_KIND_PAIRS:
        case = fx.degraded_case(control_id, kind, criteria)
        _assert_shape(_bundle_of(case, control_id), ("degraded", control_id, kind))
    for index, output in enumerate(HOSTILE_OUTPUTS):
        for control_id in dm.CONTROL_IDS:
            bundle = collectors.collect_control_evidence(
                control_id, output, clean["observed_content"]
            )
            _assert_shape(bundle, ("hostile", index, control_id))


K3_COMMIT = "1e27cfa3ee64f31d2134df396e3d5bd64db1ea63"
K3_SHA256 = "348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3"
_HEADER_PROBLEM = "record: ruling line outside every item's ruling body"


def _item_problem(item: str) -> str:
    return f"{item}: ruling line outside its ruling body"


def _insert_at(text: str, index: int, extra: list[str]) -> str:
    lines = text.split("\n")
    return "\n".join(lines[:index] + extra + lines[index:])


def _before_ruling_heading(text: str, item: str, extra: list[str]) -> str:
    start, end = g._item_blocks(text.split("\n"))[item]
    lines = text.split("\n")
    heading = next(i for i in range(start, end) if g._RULING_HEADING_RE.match(lines[i]))
    return _insert_at(text, heading, extra)


def _before_first_item(text: str, extra: list[str]) -> str:
    return _insert_at(text, g._item_blocks(text.split("\n"))[g.ITEM_IDS[0]][0], extra)


def _selected(text: str) -> dict:
    return {item: value for item, value in g.ruled_selection(text).items() if value is not None}


def _ruling_line_rows() -> list:
    skeleton = g.render_checkpoint_skeleton()
    lines = g._ruled_body("Do not admit", None).split("\n")
    option, notes, provenance = lines
    nbsp, bom = chr(0xA0), chr(0xFEFF)
    item = "CRITERION_009"
    unruled = ("NOT_PERFORMED", {})
    reported = ("PERFORMED", {})

    def line_before(prefix: str, text_line: str = option) -> str:
        return _before_ruling_heading(skeleton, item, [prefix + text_line])

    rows = [
        ("skeleton", skeleton, [], *unruled),
        (
            "inline_mention",
            _before_first_item(skeleton, ["See **Option selected (verbatim):** for the grammar."]),
            [],
            *unruled,
        ),
        (
            "lowercase_mention_after_a_word",
            _before_first_item(skeleton, ["the **provenance:** line names the session"]),
            [],
            *unruled,
        ),
        (
            "indented_label_inside_a_ruling_body",
            g.ruled_variant(
                skeleton, {item: "Other"}, {item: "first\n  **Provenance:** copied\nrest"}
            ),
            [f"{item}: ruling body carries a line outside its three-line grammar"],
            "PERFORMED",
            {item: "Other"},
        ),
        ("task_list_marker", line_before("- [x] "), [], *unruled),
    ]
    for label, prefix in (
        ("two_spaces", "  "),
        ("tab", "\t"),
        ("quote_marker", "> "),
        ("list_marker", "- "),
        ("numbered_list", "1. "),
        ("byte_order_mark", bom),
        ("no_break_space", nbsp),
    ):
        rows.append((label, line_before(prefix), [_item_problem(item)], *reported))
    for label, cased in (("lowercase_label", option.lower()), ("uppercase_label", option.upper())):
        rows.append((label, line_before("", cased), [_item_problem(item)], *reported))
    other = "CRITERION_010"
    rows.append(
        (
            "indented_body",
            _before_ruling_heading(skeleton, other, ["  " + each for each in lines] + [""]),
            [_item_problem(other)],
            *reported,
        )
    )
    rows.append(
        (
            "notes_indented_in_header",
            _before_first_item(skeleton, ["  " + notes]),
            [_HEADER_PROBLEM],
            *reported,
        )
    )
    rows.append(
        (
            "provenance_tab_before_heading",
            _before_ruling_heading(skeleton, "PATTERN_042", ["\t" + provenance]),
            [_item_problem("PATTERN_042")],
            *reported,
        )
    )
    rows.append(
        (
            "provenance_lowercase_in_header",
            _before_first_item(skeleton, [provenance.lower()]),
            [_HEADER_PROBLEM],
            *reported,
        )
    )
    return rows


def test_a_ruling_line_is_reported_whatever_precedes_its_label() -> None:
    record = json.loads(cb.RECORD_PATH.read_bytes())
    ruled = record["checkpoint"]["ruling_commit"]
    skeleton = g.render_checkpoint_skeleton()
    assert g.asked_item_problems(skeleton) == [], "skeleton"
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED", "skeleton"
    assert _selected(skeleton) == {}, "skeleton"
    at_k3 = cb.blob_bytes_at(K3_COMMIT, g.CHECKPOINT_RELATIVE_PATH)
    k3_text = at_k3.decode("utf-8")
    assert g.asked_item_problems(k3_text) == [], "record_at_k3"
    assert g.checkpoint_state(k3_text) == "NOT_PERFORMED", "record_at_k3"
    assert _selected(k3_text) == {}, "record_at_k3"
    assert hashlib.sha256(at_k3).hexdigest() == K3_SHA256, "record_at_k3"
    at_r = cb.blob_bytes_at(ruled, g.CHECKPOINT_RELATIVE_PATH)
    r_text = at_r.decode("utf-8")
    assert g.asked_item_problems(r_text) == [], "record_at_r"
    assert g.checkpoint_state(r_text) == "PERFORMED", "record_at_r"
    expected = {entry["item_id"]: entry["option_selected_verbatim"] for entry in record["items"]}
    assert len(expected) == 25 and _selected(r_text) == expected, "record_at_r"
    digest = hashlib.sha256(at_r).hexdigest()
    assert digest == record["checkpoint"]["sha256_at_ruling_commit"], "record_at_r"
    assert digest == hashlib.sha256(g.CHECKPOINT_PATH.read_bytes()).hexdigest(), "record_at_r"
    for label, text, problems, state, selections in _ruling_line_rows():
        assert g.asked_item_problems(text) == problems, label
        assert g.checkpoint_state(text) == state, label
        assert _selected(text) == selections, label
