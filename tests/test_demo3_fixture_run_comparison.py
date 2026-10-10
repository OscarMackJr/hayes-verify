"""Phase 37 plan 08, task 2: the comparison record, its schema and view, and the checks beside them
(D37-04, D37-12..D37-16, R37-P4).

The record under `docs/demo3/` sets the observed two-count matrix, read from the two sealed
documents, beside the Phase 34 and the post-criteria pre-registrations. These tests recompute every
figure and mark from the committed files, plant a difference in an in-memory copy to show it is
reported, and show each guard to be the thing that fails. No file under `docs/` is touched; every
write goes under `tmp_path`.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_comparison.py
"""

from __future__ import annotations

import ast
import builtins
import copy
import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path

import demo3_fixture_run_comparison_builder as b
import demo3_fixture_run_driver as driver
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

import hayes_verify.demo3_control_evaluators as evaluators

REPO_ROOT = Path(__file__).resolve().parent.parent
FIXTURE_EVALUABLE = "fixture_evaluable"
LIVE_REACHABLE = "live_reachable"
STATES = (FIXTURE_EVALUABLE, LIVE_REACHABLE)
PHASE_34_DIGEST = "ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e"
POST_CRITERIA_DIGEST = "8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229"
POST = "post_criteria_counts"
PHASE_34 = "phase_34_counts"
STATEMENT_TEXT = (
    "This record is a measurement on committed fixtures, set beside two pre-registered "
    "expectations. It carries no aggregate score and no compliance claim."
)
FIXTURE_REASON = "FIXTURE_EVALUABLE_UNDER_RULING"
NOT_APPLICABLE = "EMS_NOT_APPLICABLE_RULE_ABSENT"
PINNED_LIMITATIONS = (
    (
        "REAL_REPLY_SHAPES_UNVERIFIED_079_013",
        (
            "The fixture figures say nothing about real reply shapes for control 079 "
            "(files.security) and control 013 (conditions on the rulesets list)."
        ),
    ),
    (
        "SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075",
        "The fixtures for controls 030, 052, 062 and 075 are synthetic placeholders.",
    ),
    (
        "FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM",
        "fixture_evaluable depends on the test-only applicability seam.",
    ),
    (
        "CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042",
        (
            "The clean fixture content for controls 013 and 042 was written to the "
            "developer-ruled criteria values (R37-P4)."
        ),
    ),
)
PACKAGE_COMMAND_TEXT = (
    "./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher "
    "--fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3"
)
TEST_ONLY_COMMAND_TEXT = (
    "./.venv/Scripts/python.exe tests/demo3_fixture_run_driver.py "
    "--fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3"
)
_DIGEST = "MEASURED:ACCEPTANCE_RECORD:packet.sha256"
CAP_BASIS = {
    "/properties/inputs/properties/package/properties/sha256": _DIGEST,
    "/properties/inputs/properties/test_only_artifact/properties/sha256": _DIGEST,
    "/properties/mismatch_run/properties/document_sha256": _DIGEST,
    "/properties/mismatch_run/properties/fixture_corpus_sha256": _DIGEST,
}
# Words built from fragments so no Phase 37 file spells them as one token.
CLAIM_WORD = "compli" + "ant"
SCORE_KEY = "overall_" + "sco" + "re"
PERCENT_WORD = "50 per" + "cent"
PERCENT_SIGN = "50" + "%"


@lru_cache(maxsize=1)
def _fresh_mismatch_json() -> str:
    return json.dumps(b.mismatch_run())


def _cached_mismatch(fixture_directory=None) -> dict:
    return json.loads(_fresh_mismatch_json())


def _fast(mismatch: dict | None = None) -> pytest.MonkeyPatch:
    """A separate patch set that replaces only the mismatch run, so a test's own
    `monkeypatch.undo()` never disturbs it and a build stays quick."""
    patch = pytest.MonkeyPatch()
    value = _cached_mismatch() if mismatch is None else mismatch
    patch.setattr(b, "mismatch_run", lambda fixture_directory=None: copy.deepcopy(value))
    return patch


def _build(sources: dict | None = None, mismatch: dict | None = None) -> dict:
    patch = _fast(mismatch)
    try:
        return b.build_comparison(sources)
    finally:
        patch.undo()


def _raw(path: Path) -> bytes:
    return path.read_bytes()


def _record() -> dict:
    return json.loads(_raw(b.RECORD_PATH))


def _schema() -> dict:
    return json.loads(_raw(b.SCHEMA_PATH))


def _golden(path: Path) -> dict:
    return json.loads(_raw(path))


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _sha256(path: Path) -> str:
    return hashlib.sha256(_raw(path)).hexdigest()


def _planted_sources() -> tuple[dict, dict]:
    """Two source sets: a test-only artifact whose control 009 stopped, and a package whose
    control 013 got past applicability. Deep copies only."""
    seam = b.load_sources()
    artifact = copy.deepcopy(seam["test_only_artifact"][1])
    first = artifact["controls"][0]["evaluator_output"]["control_result"]
    first["outcome"] = evaluators.STOP_OUTCOME
    first["rationale"]["condition_codes"] = [evaluators.SHAPE_UNKNOWN]
    seam["test_only_artifact"] = (seam["test_only_artifact"][0], artifact)
    package_sources = b.load_sources()
    package = copy.deepcopy(package_sources["package"][1])
    reached = package["controls"][4]["evaluator_output"]["control_result"]
    assert package["controls"][4]["control_id"] == "EMS-CTRL-013"
    reached["rationale"]["condition_codes"] = [NOT_APPLICABLE]
    package_sources["package"] = (package_sources["package"][0], package)
    return seam, package_sources


def _result(outcome: str, codes: list[str], source: str) -> dict:
    return {
        "applicability_source": source,
        "control_result": {"outcome": outcome, "rationale": {"condition_codes": codes}},
    }


def test_matrix_is_derived_from_the_sealed_documents(monkeypatch: pytest.MonkeyPatch) -> None:
    package = _golden(driver.PACKAGE_GOLDEN_PATH)
    artifact = _golden(driver.TEST_ONLY_GOLDEN_PATH)
    record = _record()
    rows = b.observed_matrix(copy.deepcopy(package), copy.deepcopy(artifact))
    assert len(rows) == 21
    for row, control in zip(rows, record["controls"], strict=True):
        assert row["control_id"] == control["control_id"]
        assert {state: row[state] for state in STATES} == control["observed"]
    # No file is opened by the derivation; the spy is shown to fire on a loader.
    calls: list[object] = []
    real_open, real_read = builtins.open, Path.read_bytes
    monkeypatch.setattr(builtins, "open", lambda *a, **k: (calls.append(a), real_open(*a, **k))[1])
    monkeypatch.setattr(Path, "read_bytes", lambda self: (calls.append(self), real_read(self))[1])
    again = b.observed_matrix(copy.deepcopy(package), copy.deepcopy(artifact))
    monkeypatch.undo()
    assert calls == []
    assert again == rows
    monkeypatch.setattr(Path, "read_bytes", lambda self: (calls.append(self), real_read(self))[1])
    b.load_sources()
    monkeypatch.undo()
    assert len(calls) == 4
    # The derivation reads one name from the support module and nothing from the design rows.
    source = Path(b.__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    attributes = {
        node.attr
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == "demo3_support_derivation"
    }
    assert attributes == {"FIXTURE_EVALUABLE_REASON"}
    functions = {
        node.name: node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name in ("observed_matrix", "observed_reason")
    }
    assert sorted(functions) == ["observed_matrix", "observed_reason"]
    for name, node in functions.items():
        segment = ast.get_source_segment(source, node) or ""
        assert "PER_CONTROL_DESIGN_RECORD" not in segment, name
        assert "demo3_fixture_content" not in segment, name
        names = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
        attrs = {n.attr for n in ast.walk(node) if isinstance(n, ast.Attribute)}
        assert "open" not in names, name
        assert not attrs & {"read_bytes", "read_text", "open"}, name
    # Changing one result changes exactly that control's fixture_evaluable cell.
    changed = copy.deepcopy(artifact)
    target = changed["controls"][3]["evaluator_output"]["control_result"]
    target["outcome"] = evaluators.STOP_OUTCOME
    target["rationale"]["condition_codes"] = [evaluators.SHAPE_UNKNOWN]
    moved = b.observed_matrix(copy.deepcopy(package), changed)
    differing = [
        (one["control_id"], state)
        for one, two in zip(rows, moved, strict=True)
        for state in STATES
        if one[state] != two[state]
    ]
    assert differing == [(rows[3]["control_id"], FIXTURE_EVALUABLE)]
    assert moved[3][FIXTURE_EVALUABLE] == {"value": False, "reason": evaluators.SHAPE_UNKNOWN}


def test_a_planted_difference_is_reported() -> None:
    stopped, reached = _planted_sources()
    record = _build(stopped)
    cell = record["controls"][0]["against_post_criteria"][FIXTURE_EVALUABLE]
    assert cell["mark"] == b.DIFFER
    assert cell["expected_value"] is True
    pair = record["count_pairs"][1]
    assert (pair["count_name"], pair["expected_from"]) == (FIXTURE_EVALUABLE, POST)
    assert (pair["expected_count"], pair["observed_count"], pair["mark"]) == (16, 15, b.DIFFER)
    assert record["differ_marks"]["against_post_criteria"] >= 1
    record = _build(reached)
    live = record["controls"][4]["against_post_criteria"][LIVE_REACHABLE]
    assert live["mark"] == b.DIFFER
    assert record["controls"][4]["observed"][LIVE_REACHABLE]["value"] is True
    pair = record["count_pairs"][3]
    assert (pair["count_name"], pair["expected_from"]) == (LIVE_REACHABLE, POST)
    assert (pair["expected_count"], pair["observed_count"], pair["mark"]) == (0, 1, b.DIFFER)
    assert record["differ_marks"]["against_post_criteria"] >= 1
    clean = _build()
    assert clean["differ_marks"]["against_post_criteria"] == 0


def test_the_reason_rule_is_one_function(monkeypatch: pytest.MonkeyPatch) -> None:
    seam, ems = evaluators.TEST_ONLY_SEAM, evaluators.EMS_AUTHORITY
    matched, review = evaluators.CRITERION_MATCHED, evaluators.PRESENCE_OBSERVED_HUMAN_REVIEW
    mismatch, review_outcome = evaluators.FIELD_VALUE_MISMATCH, evaluators.HUMAN_REVIEW_REQUIRED
    not_invoked, stop = evaluators.EVALUATOR_NOT_INVOKED, evaluators.STOP_OUTCOME
    table = (
        (_result(evaluators.PASS, [matched], seam), seam, True, FIXTURE_REASON),
        (_result(evaluators.FAIL, [mismatch], seam), seam, True, FIXTURE_REASON),
        (_result(review_outcome, [review], seam), seam, True, FIXTURE_REASON),
        (
            _result(evaluators.STOP_OUTCOME, [evaluators.OWNER_ISSUED_RECORD_ONLY], seam),
            seam,
            False,
            evaluators.OWNER_ISSUED_RECORD_ONLY,
        ),
        (
            _result(stop, [evaluators.SHAPE_UNKNOWN, matched], seam),
            seam,
            False,
            evaluators.SHAPE_UNKNOWN,
        ),
        (
            _result(stop, [not_invoked, NOT_APPLICABLE], ems),
            ems,
            False,
            NOT_APPLICABLE,
        ),
        (
            _result(evaluators.PASS, [evaluators.CRITERION_MATCHED], ems),
            ems,
            True,
            evaluators.CRITERION_MATCHED,
        ),
        (
            _result(evaluators.PASS, [evaluators.CRITERION_MATCHED], seam),
            ems,
            False,
            evaluators.CRITERION_MATCHED,
        ),
    )
    assert len(table) >= 6
    for output, regime, value, reason in table:
        assert b.observed_reason(output, regime) == {"value": value, "reason": reason}
    with pytest.raises(ValueError):
        b.observed_reason(table[0][0], "NO_SUCH_REGIME")
    counted: list[str] = []
    real = b.observed_reason

    def spy(evaluator_output: dict, regime: str) -> dict:
        counted.append(regime)
        return real(evaluator_output, regime)

    monkeypatch.setattr(b, "observed_reason", spy)
    rows = b.observed_matrix(
        _golden(driver.PACKAGE_GOLDEN_PATH), _golden(driver.TEST_ONLY_GOLDEN_PATH)
    )
    monkeypatch.undo()
    assert len(rows) == 21
    assert len(counted) == 42
    assert counted.count(seam) == 21 and counted.count(ems) == 21


def _expected_cells(record: dict, source: dict, key: str) -> None:
    by_id = {c["control_id"]: c for c in source["controls"]}
    assert len(record["controls"]) == 21
    for control in record["controls"]:
        expected = by_id[control["control_id"]]
        for state in STATES:
            cell = control[key][state]
            observed = control["observed"][state]
            assert cell["expected_value"] == expected[state]["value"]
            assert cell["expected_reason"] == expected[state]["reason"]
            same = (expected[state]["value"], expected[state]["reason"]) == (
                observed["value"],
                observed["reason"],
            )
            assert cell["mark"] == (b.AGREE if same else b.DIFFER), (control["control_id"], state)


def test_observed_matrix_against_both_pre_registrations() -> None:
    record = _record()
    phase_34 = _golden(REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS.json")
    post = _golden(REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS_POST_CRITERIA.json")
    _expected_cells(record, phase_34, "against_phase_34")
    _expected_cells(record, post, "against_post_criteria")
    assert len(record["count_pairs"]) == 4
    order = (
        (FIXTURE_EVALUABLE, "phase_34_counts", phase_34),
        (FIXTURE_EVALUABLE, "post_criteria_counts", post),
        (LIVE_REACHABLE, "phase_34_counts", phase_34),
        (LIVE_REACHABLE, "post_criteria_counts", post),
    )
    for pair, (state, name, source) in zip(record["count_pairs"], order, strict=True):
        recount = sum(1 for c in record["controls"] if c["observed"][state]["value"])
        assert pair["count_name"] == state and pair["expected_from"] == name
        assert pair["observed_count"] == recount
        assert pair["expected_count"] == source[state + "_count"]
        assert pair["mark"] == (b.AGREE if recount == source[state + "_count"] else b.DIFFER)
    first = record["count_pairs"][0]
    assert first["expected_count"] == 0
    assert (first["observed_count"] != 0) == (first["mark"] == b.DIFFER)
    for key, name in (("against_phase_34", PHASE_34), ("against_post_criteria", POST)):
        cells = sum(1 for c in record["controls"] for s in STATES if c[key][s]["mark"] == b.DIFFER)
        pairs = sum(
            1 for p in record["count_pairs"] if p["expected_from"] == name and p["mark"] == b.DIFFER
        )
        assert record["differ_marks"][key] == cells + pairs


def test_the_post_criteria_agreement_is_as_recorded_at_execution() -> None:
    record = _record()
    assert record["differ_marks"]["against_post_criteria"] == 0
    marks = [p["mark"] for p in record["count_pairs"] if p["expected_from"] == POST]
    assert marks == [b.AGREE, b.AGREE]


def test_the_comparison_record_equals_a_fresh_build() -> None:
    raw = _raw(b.RECORD_PATH)
    assert b"\r" not in raw
    fresh = _build()
    assert raw == checks.canonical_text(fresh).encode("utf-8")
    flipped = copy.deepcopy(fresh)
    flipped["count_pairs"][0]["mark"] = b.AGREE
    assert raw != checks.canonical_text(flipped).encode("utf-8")
    flipped = copy.deepcopy(fresh)
    flipped["controls"][0]["against_phase_34"][FIXTURE_EVALUABLE]["mark"] = b.AGREE
    assert raw != checks.canonical_text(flipped).encode("utf-8")


def test_the_comparison_schema_is_closed_and_equals_its_builder() -> None:
    schema, record = _schema(), _record()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, record) == []
    assert schema == b.build_comparison_schema(record)
    assert _raw(b.SCHEMA_PATH) == checks.canonical_text(schema).encode("utf-8")
    assert schema["$id"].endswith("demo3/fixture_run_comparison.schema.json")
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    measurement = json.loads(_raw(REPO_ROOT / "docs" / "demo3" / "FIELD_LENGTH_MEASUREMENT.json"))
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    widened = copy.deepcopy(schema)
    node = widened["properties"]["mismatch_run"]["properties"]["document_sha256"]
    node["pattern"] = r"^[0-9a-f]{40}$"
    assert checks.cap_problems(widened, cap_basis=CAP_BASIS, measurement=measurement)
    paths = checks.dict_node_paths(record)
    assert len(paths) == 230
    for path in paths:
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"
    short = copy.deepcopy(record)
    del short["controls"][20]
    assert _errors(schema, short)
    reordered = copy.deepcopy(record)
    rows = reordered["controls"]
    rows[0], rows[1] = rows[1], rows[0]
    assert _errors(schema, reordered)
    pairs = copy.deepcopy(record)
    listed = pairs["count_pairs"]
    listed[0], listed[1] = listed[1], listed[0]
    assert _errors(schema, pairs)
    for place in (
        lambda d: d["count_pairs"][0],
        lambda d: d["controls"][0]["against_phase_34"][FIXTURE_EVALUABLE],
        lambda d: d["controls"][0]["against_post_criteria"][LIVE_REACHABLE],
    ):
        other = copy.deepcopy(record)
        place(other)["mark"] = "MAYBE"
        assert _errors(schema, other)
    foreign = copy.deepcopy(record)
    foreign["controls"][0]["observed"][FIXTURE_EVALUABLE]["reason"] = "INVENTED_REASON"
    assert _errors(schema, foreign)
    other = copy.deepcopy(record)
    other["inputs"]["phase_34_counts"]["sha256"] = "0" * 64
    assert _errors(schema, other)


def test_the_comparison_view_is_the_rendered_record() -> None:
    record = _record()
    raw = _raw(b.VIEW_PATH)
    assert b"\r" not in raw
    view = raw.decode("utf-8")
    assert view == b.render_comparison_markdown(record)
    assert b.markdown_problems(view, record) == []
    lines = view.split("\n")
    lines[2] = lines[2] + " altered"
    assert b.markdown_problems("\n".join(lines), record)
    assert b.markdown_problems(view + "extra\n", record)
    assert "- fixture_evaluable: 16 of 21" in lines
    assert "- live_reachable: 0 of 21" in lines
    for line in lines:
        if line.startswith("- ") and any(state in line for state in STATES):
            assert sum(1 for state in STATES if state in line) == 1, line
        assert not re.search(r"[0-9]\s*[+/]\s*[0-9]+\s*(=|of)", line), line


def test_limitation_codes_are_pinned() -> None:
    record, schema = _record(), _schema()
    pairs = tuple((x["code"], x["statement"]) for x in record["limitations"])
    assert pairs == PINNED_LIMITATIONS
    assert pairs == b.LIMITATIONS
    assert record["limitations"][3]["code"] == "CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042"
    short = copy.deepcopy(record)
    del short["limitations"][3]
    assert _errors(schema, short)
    longer = copy.deepcopy(record)
    longer["limitations"].append(copy.deepcopy(longer["limitations"][0]))
    assert _errors(schema, longer)
    swapped = copy.deepcopy(record)
    swapped["limitations"][0], swapped["limitations"][1] = (
        swapped["limitations"][1],
        swapped["limitations"][0],
    )
    assert _errors(schema, swapped)
    altered = copy.deepcopy(record)
    altered["limitations"][2]["statement"] = altered["limitations"][2]["statement"] + " Mostly."
    assert _errors(schema, altered)
    renamed = copy.deepcopy(record)
    renamed["limitations"][3]["code"] = "CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES"
    assert _errors(schema, renamed)


def _wording_plants(record: dict, view: str) -> tuple[dict, dict, str]:
    keyed = copy.deepcopy(record)
    keyed[SCORE_KEY] = 1
    sentence = copy.deepcopy(record)
    sentence["limitations"][0]["statement"] = "The fixture is " + CLAIM_WORD + "."
    shown = view + "The share is " + PERCENT_WORD + ".\n"
    return keyed, sentence, shown


def test_the_record_carries_no_score_or_compliance_wording() -> None:
    record, schema = _record(), _schema()
    view = _raw(b.VIEW_PATH).decode("utf-8")
    assert b.wording_problems(record) == []
    assert b.wording_problems(schema) == []
    assert b.wording_problems(view) == []
    keyed, sentence, shown = _wording_plants(record, view)
    assert b.wording_problems(keyed)
    assert b.wording_problems(sentence)
    assert b.wording_problems(shown)
    assert b.wording_problems(view + "The share is " + PERCENT_SIGN + ".\n")
    # The two disclaimer words occur only inside the pinned sentence.
    text = checks.canonical_text(record)
    assert record["statement"] == STATEMENT_TEXT == b.COMPARISON_STATEMENT
    assert _schema()["properties"]["statement"]["const"] == STATEMENT_TEXT
    stripped = text.replace(b.COMPARISON_STATEMENT, "")
    assert b.WORDING_PATTERN.search(stripped) is None
    assert b.WORDING_PATTERN.search(b.COMPARISON_STATEMENT) is not None


def test_the_wording_sweep_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    record = _record()
    view = _raw(b.VIEW_PATH).decode("utf-8")
    _keyed, sentence, shown = _wording_plants(record, view)
    assert b.wording_problems(sentence)
    monkeypatch.setattr(b, "WORDING_PATTERN", re.compile(r"(?!)"))
    assert b.wording_problems(sentence) == []
    assert b.wording_problems(shown) == []
    assert b.wording_problems(_wording_plants(record, view)[0]) == []
    monkeypatch.undo()
    assert b.wording_problems(sentence)
    assert b.wording_problems(shown)
    assert b.wording_problems(_wording_plants(record, view)[0])


def test_the_marking_function_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    stopped, reached = _planted_sources()

    def differs(record: dict) -> int:
        text = checks.canonical_text(record)
        return text.count('"' + b.DIFFER + '"')

    assert differs(_build(stopped)) >= 2
    assert differs(_build(reached)) >= 2
    monkeypatch.setattr(b, "mark_of", lambda expected, observed: b.AGREE)
    silent_stopped, silent_reached = _build(stopped), _build(reached)
    assert differs(silent_stopped) == 0
    assert differs(silent_reached) == 0
    assert silent_stopped["differ_marks"] == {"against_phase_34": 0, "against_post_criteria": 0}
    monkeypatch.undo()
    loud = _build(stopped)
    assert differs(loud) >= 2
    assert loud["differ_marks"]["against_post_criteria"] >= 1
    assert differs(_build(reached)) >= 2


def test_both_pre_registrations_are_byte_unchanged() -> None:
    docs = REPO_ROOT / "docs" / "demo3"
    assert _sha256(docs / "EXPECTED_COUNTS.json") == PHASE_34_DIGEST
    assert _sha256(docs / "EXPECTED_COUNTS_POST_CRITERIA.json") == POST_CRITERIA_DIGEST
    inputs = _record()["inputs"]
    assert set(inputs) == {"package", "test_only_artifact", PHASE_34, POST}
    for entry in inputs.values():
        assert entry["sha256"] == _sha256(REPO_ROOT / entry["path"]), entry["path"]
    assert inputs["phase_34_counts"]["sha256"] == PHASE_34_DIGEST
    assert inputs["post_criteria_counts"]["sha256"] == POST_CRITERIA_DIGEST


def test_the_mismatch_run_is_reported_and_not_counted(tmp_path: Path) -> None:
    record = _record()
    fresh = b.mismatch_run()
    assert record["mismatch_run"] == fresh
    assert [f["control_id"] for f in fresh["failing_controls"]] == [
        "EMS-CTRL-009",
        "EMS-CTRL-013",
        "EMS-CTRL-042",
    ]
    clean = json.loads(_raw(REPO_ROOT / "tests" / "demo3_run_fixtures" / "clean" / "manifest.json"))
    mismatch_manifest = REPO_ROOT / "tests" / "demo3_run_fixtures" / "mismatch" / "manifest.json"
    altered = json.loads(_raw(mismatch_manifest))
    clean_s009 = next(r for r in clean["records"] if r["slot_id"] == "S009_BRANCH_PROTECTION")
    target = next(r for r in altered["records"] if r["slot_id"] == "S009_BRANCH_PROTECTION")
    target["content_text"] = clean_s009["content_text"]
    directory = tmp_path / "altered"
    directory.mkdir()
    text = json.dumps(altered, indent=2, sort_keys=True) + "\n"
    (directory / "manifest.json").write_bytes(text.encode("utf-8"))
    moved = b.mismatch_run(fixture_directory=directory)
    assert moved != fresh
    assert [f["control_id"] for f in moved["failing_controls"]] == ["EMS-CTRL-013", "EMS-CTRL-042"]
    rebuilt = _build(mismatch=moved)
    assert rebuilt["mismatch_run"] == moved
    assert rebuilt["count_pairs"] == record["count_pairs"]
    assert rebuilt["controls"] == record["controls"]
    assert rebuilt["differ_marks"] == record["differ_marks"]
    for pair in record["count_pairs"]:
        assert pair["observed_count"] in (0, 16)


def test_the_record_names_the_commands_that_produced_the_goldens() -> None:
    commands = _record()["commands"]
    assert commands == {
        "package": driver.PACKAGE_COMMAND,
        "test_only_artifact": driver.TEST_ONLY_COMMAND,
    }
    literal = {"package": PACKAGE_COMMAND_TEXT, "test_only_artifact": TEST_ONLY_COMMAND_TEXT}
    assert commands == literal
    assert _build()["commands"] == literal
    for command in commands.values():
        assert command.startswith("./.venv/Scripts/python.exe ")
        assert "://" not in command
        for word in command.split():
            assert re.fullmatch(r"[A-Za-z0-9_]{32,}", word) is None, word
            assert ".." not in word and ":" not in word and not word.startswith("/"), word
            if "/" in word and not word.startswith("./.venv"):
                assert (REPO_ROOT / word).exists(), word


def test_a_post_criteria_difference_halts_before_any_write(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stopped, _reached = _planted_sources()
    halted = tmp_path / "halted"
    halted.mkdir()
    patch = _fast()
    try:
        with pytest.raises(b.PostCriteriaDifferenceError):
            b.write_outputs(directory=halted, sources=stopped)
        assert sorted(halted.iterdir()) == []
        monkeypatch.setattr(b, "post_criteria_difference", lambda record: False)
        loose = tmp_path / "loose"
        loose.mkdir()
        b.write_outputs(directory=loose, sources=stopped)
        assert len(sorted(loose.iterdir())) == 3
        monkeypatch.undo()
        again = tmp_path / "again"
        again.mkdir()
        with pytest.raises(b.PostCriteriaDifferenceError):
            b.write_outputs(directory=again, sources=stopped)
        assert sorted(again.iterdir()) == []
        fine = tmp_path / "fine"
        fine.mkdir()
        before = _sha256(b.RECORD_PATH)
        b.write_outputs(directory=fine)
    finally:
        patch.undo()
    assert (fine / "FIXTURE_RUN_COMPARISON.json").read_bytes() == _raw(b.RECORD_PATH)
    assert (fine / "FIXTURE_RUN_COMPARISON.schema.json").read_bytes() == _raw(b.SCHEMA_PATH)
    assert (fine / "FIXTURE_RUN_COMPARISON.md").read_bytes() == _raw(b.VIEW_PATH)
    assert _sha256(b.RECORD_PATH) == before
