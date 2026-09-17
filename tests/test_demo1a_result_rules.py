"""RESULT-01..05, D21-02 and D21-06 result-rule negative controls over the assessment-package
schema.

RESULT-01's closed outcome enum and RESULT-05's closed objects already exist from 21-03 (the
shared `control_outcome` enum, `additionalProperties: false` throughout), so their RED is the
load-bearing leg alone: the same negative control run against a schema copy with that one
constraint removed, observed accepting the invalid document. RESULT-02, RESULT-04, D21-02 and
RESULT-03 are new `$defs.control_result` and root `allOf` conditionals this plan adds: their
tests are written first and run against 21-03's committed schema, which lacks them entirely, so
each rejection test fails for the real reason (no error at all is produced for a document its own
outcome should forbid), and each load-bearing test errors trying to remove a branch that does not
yet exist -- both are legitimate RED signals, quoted in `21-RED-OBSERVATIONS.md` under
`## 21-04 Task 1`. RESULT-03's own tests are appended by Task 2, run the same way against Task 1's
schema, and recorded under `## 21-04 Task 2`.

Every rejection test mutates a `copy.deepcopy` of the committed valid fixture by exactly one
targeted change -- never a hand-typed document -- and asserts both that the error list is
non-empty and that at least one entry's `json_path` starts `$.control_results[<index>]`, so a
rejection for an unrelated reason cannot pass it.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_result_rules.py tests/test_demo1a_assessment_package_schema.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts as c

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "assessment_package.valid.json"
)


def _valid() -> dict:
    """A fresh `json.loads` of the committed valid fixture -- never a shared mutable object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


def _result(document: dict, control_id: str) -> tuple[int, dict]:
    """The `(index, dict)` pair for the `control_results` entry whose `control_id` is
    `control_id`. The returned dict is the same object nested inside `document`, so mutating it
    mutates `document` in place."""
    for index, result in enumerate(document["control_results"]):
        if result["control_id"] == control_id:
            return index, result
    raise KeyError(control_id)


def _weakened_package(mutator) -> dict[str, dict]:
    """A deep copy of `load_contract_schemas()` with `mutator` applied, in place, to the package
    schema (`schemas[c.ASSESSMENT_PACKAGE_SCHEMA_NAME]`) -- the seam every load-bearing leg uses
    to prove a constraint is what makes its negative control fire, by removing it and observing
    the invalid document accepted."""
    schemas = copy.deepcopy(c.load_contract_schemas())
    mutator(schemas[c.ASSESSMENT_PACKAGE_SCHEMA_NAME])
    return schemas


# ---------------------------------------------------------------------------------------------
# RESULT-02: an evaluated PASS or FAIL citing zero evidence records is rejected
# ---------------------------------------------------------------------------------------------


def test_an_evaluated_pass_citing_zero_evidence_records_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-901")
    assert result["outcome"] == "PASS"
    result["evidence_citations"] = []

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_an_evaluated_fail_citing_zero_evidence_records_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-902")
    assert result["outcome"] == "FAIL"
    result["evidence_citations"] = []

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_the_evidence_citation_rule_is_load_bearing() -> None:
    """With the PASS/FAIL `allOf` branch removed from an in-memory copy of the package schema,
    the same evidence-free PASS validates with zero errors -- proving the rejection above fires
    because of that branch, not for some unrelated reason."""
    document = _valid()
    _, result = _result(document, "EMS-CTRL-901")
    result["evidence_citations"] = []

    weakened = _weakened_package(
        lambda package: package["$defs"]["control_result"]["allOf"].pop(0)
    )
    assert c.assessment_package_errors(document, schemas=weakened) == []


# ---------------------------------------------------------------------------------------------
# D21-02: a NOT_APPLICABLE citing no applicability rule source is rejected
# ---------------------------------------------------------------------------------------------


def test_a_not_applicable_citing_no_applicability_rule_source_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-906")
    assert result["outcome"] == "NOT_APPLICABLE"
    result["applicability_rule_citations"] = []

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_the_applicability_citation_rule_is_load_bearing() -> None:
    """With the NOT_APPLICABLE `allOf` branch removed from an in-memory copy of the package
    schema, the same uncited NOT_APPLICABLE validates with zero errors."""
    document = _valid()
    _, result = _result(document, "EMS-CTRL-906")
    result["applicability_rule_citations"] = []

    weakened = _weakened_package(
        lambda package: package["$defs"]["control_result"]["allOf"].pop(1)
    )
    assert c.assessment_package_errors(document, schemas=weakened) == []


# ---------------------------------------------------------------------------------------------
# RESULT-04/D21-03: AUTHORITY_GAP requires a closed reason; no other outcome may carry one
# ---------------------------------------------------------------------------------------------


def test_an_authority_gap_without_a_reason_code_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-905")
    assert result["outcome"] == "AUTHORITY_GAP"
    result["authority_gap_reason"] = None

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


@pytest.mark.parametrize(
    "control_id",
    ["EMS-CTRL-901", "EMS-CTRL-902", "EMS-CTRL-903", "EMS-CTRL-904", "EMS-CTRL-906"],
    ids=["PASS", "FAIL", "UNSUPPORTED", "HUMAN_REVIEW_REQUIRED", "NOT_APPLICABLE"],
)
def test_an_authority_gap_reason_on_any_other_outcome_is_rejected(control_id: str) -> None:
    document = _valid()
    index, result = _result(document, control_id)
    assert result["outcome"] != "AUTHORITY_GAP"
    result["authority_gap_reason"] = "EVIDENCE_AUTHORITY_MISSING"

    errors = c.assessment_package_errors(document)
    assert errors, control_id
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_the_authority_gap_reason_rule_is_load_bearing() -> None:
    """With the AUTHORITY_GAP `allOf` branch removed from an in-memory copy of the package
    schema, the same reason-free AUTHORITY_GAP validates with zero errors."""
    document = _valid()
    _, result = _result(document, "EMS-CTRL-905")
    result["authority_gap_reason"] = None

    weakened = _weakened_package(
        lambda package: package["$defs"]["control_result"]["allOf"].pop(2)
    )
    assert c.assessment_package_errors(document, schemas=weakened) == []


def test_the_authority_gap_reasons_distinguish_missing_from_disagreeing_sources() -> None:
    defs_schema = c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME)
    reasons = defs_schema["$defs"]["authority_gap_reason"]["enum"]
    assert reasons == [
        "EVIDENCE_AUTHORITY_MISSING",
        "EVIDENCE_AUTHORITY_SOURCES_DISAGREE",
        "EVIDENCE_AUTHORITY_CANDIDATE_ONLY",
    ]
    assert "EVIDENCE_AUTHORITY_MISSING" in reasons
    assert "EVIDENCE_AUTHORITY_SOURCES_DISAGREE" in reasons


# ---------------------------------------------------------------------------------------------
# RESULT-01: the closed outcome enum, no default branch
# ---------------------------------------------------------------------------------------------


def test_the_outcome_enum_is_exactly_the_six_demo0_tokens() -> None:
    defs_schema = c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME)
    assert defs_schema["$defs"]["control_outcome"]["enum"] == list(c.CONTROL_OUTCOMES)


@pytest.mark.parametrize(
    "bad_outcome",
    ["HUMAN_REVIEW", "PARTIAL", "MACHINE_READY", "pass", "", None, "UNKNOWN"],
    ids=["HUMAN_REVIEW", "PARTIAL", "MACHINE_READY", "lowercase_pass", "empty", "none", "UNKNOWN"],
)
def test_an_outcome_outside_the_closed_enum_is_rejected(bad_outcome: object) -> None:
    document = _valid()
    _, result = _result(document, "EMS-CTRL-901")
    result["outcome"] = bad_outcome

    errors = c.assessment_package_errors(document)
    assert errors, bad_outcome


def test_a_result_with_no_outcome_is_rejected() -> None:
    document = _valid()
    _, result = _result(document, "EMS-CTRL-901")
    del result["outcome"]

    errors = c.assessment_package_errors(document)
    assert errors


def test_every_outcome_token_has_its_own_conditional_branch() -> None:
    schema = c.load_schema(c.ASSESSMENT_PACKAGE_SCHEMA_NAME)
    blocks = schema["$defs"]["control_result"]["allOf"]

    covered: set[str] = set()
    for block in blocks:
        outcome_schema = block["if"]["properties"]["outcome"]
        if "const" in outcome_schema:
            covered.add(outcome_schema["const"])
        else:
            covered.update(outcome_schema["enum"])

    assert covered == set(c.CONTROL_OUTCOMES)


def test_the_outcome_enum_is_load_bearing() -> None:
    """With the shared `control_outcome` replaced by a bare `{"type": "string"}` in a copy of the
    defs schema, an outcome outside the closed enum (`PARTIAL`) validates with zero errors."""
    document = _valid()
    _, result = _result(document, "EMS-CTRL-901")
    result["outcome"] = "PARTIAL"

    schemas = copy.deepcopy(c.load_contract_schemas())
    schemas[c.CONTRACT_DEFS_SCHEMA_NAME]["$defs"]["control_outcome"] = {"type": "string"}
    assert c.assessment_package_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# RESULT-03/D21-04: the run-level terminal status, coupled to per_state_counts
# ---------------------------------------------------------------------------------------------


_CONTROL_IDS_IN_PROFILE_ORDER: Final[tuple[str, ...]] = (
    "EMS-CTRL-901",
    "EMS-CTRL-902",
    "EMS-CTRL-903",
    "EMS-CTRL-904",
    "EMS-CTRL-905",
    "EMS-CTRL-906",
)

# A schema-valid applicability rule citation, identical to the one the committed fixture's own
# NOT_APPLICABLE result (EMS-CTRL-906) already carries (synthetic, override 4).
_APPLICABILITY_CITATION: Final[dict] = {
    "blob": "1111111111111111111111111111111111111111",
    "ems_commit": "89abcdef0123456789abcdef0123456789abcdef",
    "path": "applicability/fixture-rule.json",
}


def _package_with_outcomes(outcomes: list) -> dict:
    """A schema- and semantic-consistent package built from the valid fixture, assigning
    `outcomes` in order to EMS-CTRL-901 onward (at most the six controls the embedded profile
    declares). Citations, reasons and conditions are set per outcome; `per_state_counts` is
    tallied to match. `run_status` is left exactly as the fixture's own value -- every caller
    sets it explicitly rather than relying on any derivation this helper might otherwise
    perform."""
    assert len(outcomes) <= len(_CONTROL_IDS_IN_PROFILE_ORDER), outcomes
    document = _valid()
    document["evidence_records"] = [
        {
            "acquisition_method": "FIXTURE_FILE_READ",
            "content_sha256": "a" * 64,
            "evidence_record_id": "EV-0001",
            "evidence_source_class": "FIXTURE_REPOSITORY_CONTENT",
            "recorded_at_utc": "2026-09-17T00:00:00Z",
            "source": "fixture:demo1a-fixture-repository/README.md",
        }
    ]

    control_results: list[dict] = []
    unresolved_conditions: list[dict] = []
    human_review_conditions: list[dict] = []
    tally = {outcome: 0 for outcome in c.CONTROL_OUTCOMES}

    for control_id, outcome in zip(_CONTROL_IDS_IN_PROFILE_ORDER, outcomes):
        control_results.append(
            {
                "applicability_rule_citations": (
                    [dict(_APPLICABILITY_CITATION)] if outcome == "NOT_APPLICABLE" else []
                ),
                "authority_gap_reason": (
                    "EVIDENCE_AUTHORITY_SOURCES_DISAGREE" if outcome == "AUTHORITY_GAP" else None
                ),
                "control_id": control_id,
                "control_version": "1.0.0",
                "evidence_citations": ["EV-0001"] if outcome in ("PASS", "FAIL") else [],
                "outcome": outcome,
                "provenance": {
                    "collector_id": "fixture.collector.repository_content",
                    "evaluator_id": "fixture.evaluator.file_presence",
                },
                "rationale": {
                    "condition_codes": [],
                    "summary": f"Fixture-built result for {control_id} with outcome {outcome}.",
                },
            }
        )
        tally[outcome] += 1
        if outcome in ("UNSUPPORTED", "AUTHORITY_GAP"):
            unresolved_conditions.append(
                {
                    "condition_code": "FIXTURE_AUTHORITY_ABSENT",
                    "control_id": control_id,
                    "detail": f"No fixture authority source was bound to {control_id}.",
                }
            )
        if outcome == "HUMAN_REVIEW_REQUIRED":
            human_review_conditions.append(
                {
                    "condition_code": "FIXTURE_REVIEW_TRIGGER",
                    "control_id": control_id,
                    "detail": f"The profile's human_review_triggers fired for {control_id}.",
                }
            )

    document["control_results"] = control_results
    document["unresolved_conditions"] = unresolved_conditions
    document["human_review_conditions"] = human_review_conditions
    document["per_state_counts"] = dict(tally)
    return document


def test_a_run_with_no_resolved_control_must_carry_the_no_resolution_status() -> None:
    document = _package_with_outcomes(["UNSUPPORTED", "HUMAN_REVIEW_REQUIRED", "AUTHORITY_GAP"])
    document["run_status"] = "NO_CONTROL_RESOLVED"
    assert c.assessment_package_errors(document) == []


@pytest.mark.parametrize("resolved_outcome", ["PASS", "FAIL", "NOT_APPLICABLE"])
def test_the_no_resolution_status_is_refused_when_any_control_resolved(
    resolved_outcome: str,
) -> None:
    document = _package_with_outcomes([resolved_outcome, "UNSUPPORTED", "AUTHORITY_GAP"])
    document["run_status"] = "NO_CONTROL_RESOLVED"

    errors = c.assessment_package_errors(document)
    assert errors, resolved_outcome


def test_a_fully_resolved_run_must_carry_the_all_resolved_status() -> None:
    document = _package_with_outcomes(["PASS", "FAIL", "NOT_APPLICABLE"])
    document["run_status"] = "ALL_SCOPED_CONTROLS_RESOLVED"
    assert c.assessment_package_errors(document) == []

    document["run_status"] = "SOME_SCOPED_CONTROLS_UNRESOLVED"
    errors = c.assessment_package_errors(document)
    assert errors

    document["run_status"] = "NO_CONTROL_RESOLVED"
    errors = c.assessment_package_errors(document)
    assert errors


def test_an_empty_control_result_set_is_a_no_resolution_run() -> None:
    document = _package_with_outcomes([])
    document["run_status"] = "NO_CONTROL_RESOLVED"
    assert c.assessment_package_errors(document) == []

    document["run_status"] = "SOME_SCOPED_CONTROLS_UNRESOLVED"
    errors = c.assessment_package_errors(document)
    assert errors

    document["run_status"] = "ALL_SCOPED_CONTROLS_RESOLVED"
    errors = c.assessment_package_errors(document)
    assert errors


def test_resolved_means_pass_fail_or_not_applicable() -> None:
    assert c.RESOLVED_OUTCOMES == frozenset({"PASS", "FAIL", "NOT_APPLICABLE"})
    defs_schema = c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME)
    description = defs_schema["$defs"]["run_status"]["description"]
    assert "Resolved means an outcome of PASS, FAIL or NOT_APPLICABLE." in description


def test_no_run_status_token_is_success_shaped() -> None:
    defs_schema = c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME)
    for token in defs_schema["$defs"]["run_status"]["enum"]:
        assert not c.is_success_shaped(token), token
    for token in c.RUN_STATUSES:
        assert not c.is_success_shaped(token), token


@pytest.mark.parametrize("token", ["RUN_COMPLETE", "ALL_CONTROLS_PASSED", "SUCCESS"])
def test_the_success_word_ban_fires_on_a_planted_token(token: str) -> None:
    assert c.is_success_shaped(token), token


def test_the_run_status_rule_is_load_bearing() -> None:
    """With the package's root `allOf` (the three run-status conditionals) removed from an
    in-memory copy of the schema, a zero-resolved package carrying `SOME_SCOPED_CONTROLS_UNRESOLVED`
    -- a status `NO_CONTROL_RESOLVED`'s own conditional would otherwise forbid -- validates with
    zero errors."""
    document = _package_with_outcomes([])
    document["run_status"] = "SOME_SCOPED_CONTROLS_UNRESOLVED"

    weakened = _weakened_package(lambda package: package.pop("allOf"))
    assert c.assessment_package_errors(document, schemas=weakened) == []


# ---------------------------------------------------------------------------------------------
# RESULT-05: per_state_counts only -- no aggregate score, grade or percentage field
# ---------------------------------------------------------------------------------------------


_BANNED_PROPERTY_SEGMENTS: Final[frozenset[str]] = frozenset(
    {
        "score",
        "scores",
        "grade",
        "grades",
        "percent",
        "percentage",
        "pct",
        "ratio",
        "rating",
        "rank",
        "ranking",
        "aggregate",
        "overall",
    }
)


def _property_names(schema: object) -> list[str]:
    """Every key named under any `properties` mapping anywhere inside `schema`."""
    names: list[str] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            properties = node.get("properties")
            if isinstance(properties, dict):
                names.extend(properties.keys())
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(schema)
    return names


@pytest.mark.parametrize(
    ("path", "key", "value"),
    [
        ((), "aggregate_score", 87),
        (("per_state_counts",), "percentage_pass", 50),
        (("control_results", 0), "grade", "A"),
        ((), "overall_rating", "good"),
    ],
    ids=["root_aggregate_score", "counts_percentage_pass", "result_grade", "root_overall_rating"],
)
def test_a_package_carrying_an_aggregate_score_grade_or_percentage_is_rejected(
    path: tuple, key: str, value: object
) -> None:
    document = _valid()
    target = document
    for segment in path:
        target = target[segment]
    target[key] = value

    errors = c.assessment_package_errors(document)
    assert errors, (path, key, value)


def test_no_contract_schema_declares_a_score_grade_or_percentage_property() -> None:
    for name in c.CONTRACT_SCHEMA_NAMES:
        schema = c.load_schema(name)
        for property_name in _property_names(schema):
            segments = set(property_name.split("_"))
            overlap = segments & _BANNED_PROPERTY_SEGMENTS
            assert not overlap, (name, property_name, overlap)


def test_the_score_property_ban_fires_on_a_planted_property() -> None:
    """A positive control proving `_property_names`/the banned-segment scan itself is
    non-vacuous: a planted `aggregate_score` property is found and does trip the ban."""
    schema = c.load_schema(c.ASSESSMENT_PACKAGE_SCHEMA_NAME)
    planted = copy.deepcopy(schema)
    planted["properties"]["aggregate_score"] = {"type": "integer"}

    names = _property_names(planted)
    assert "aggregate_score" in names
    segments = {"aggregate", "score"}
    assert segments & _BANNED_PROPERTY_SEGMENTS


def test_per_state_counts_carry_exactly_the_six_outcome_keys() -> None:
    schema = c.load_schema(c.ASSESSMENT_PACKAGE_SCHEMA_NAME)
    required = schema["$defs"]["per_state_counts"]["required"]
    assert set(required) == set(c.CONTROL_OUTCOMES)
    assert len(required) == 6


def test_per_state_counts_that_disagree_with_the_results_are_refused() -> None:
    document = _valid()
    document["per_state_counts"]["PASS"] = 2

    assert c.assessment_package_errors(document) == []
    problems = c.package_semantic_problems(document)
    assert any(p.startswith("PER_STATE_COUNTS_DISAGREE_WITH_RESULTS") for p in problems), problems


def test_a_float_valued_count_is_refused() -> None:
    document = _valid()
    document["per_state_counts"]["PASS"] = 2.0

    assert c.assessment_package_errors(document) == []
    problems = c.package_semantic_problems(document)
    assert any(p.startswith("PER_STATE_COUNT_NOT_AN_INTEGER") for p in problems), problems


def test_a_negative_count_is_rejected() -> None:
    document = _valid()
    document["per_state_counts"]["PASS"] = -1

    errors = c.assessment_package_errors(document)
    assert errors


def test_a_zero_count_is_accepted() -> None:
    document = _package_with_outcomes(["FAIL", "UNSUPPORTED"])
    document["run_status"] = "SOME_SCOPED_CONTROLS_UNRESOLVED"

    assert document["per_state_counts"]["PASS"] == 0
    assert c.assessment_package_errors(document) == []
    assert c.package_semantic_problems(document) == []


def test_the_undeclared_key_ban_on_the_package_root_is_load_bearing() -> None:
    document = _valid()
    document["aggregate_score"] = 87

    weakened = _weakened_package(lambda package: package.pop("additionalProperties", None))
    assert c.assessment_package_errors(document, schemas=weakened) == []


# ---------------------------------------------------------------------------------------------
# T-21-34: a vacuously true `if` never silently disables a conditional; D21-01/D21-06: no full
# outcome enum is ever restated outside the shared definition
# ---------------------------------------------------------------------------------------------


def _dereference_local(node: dict, schema: dict) -> dict:
    """Resolve a local `#/$defs/...` `$ref` within `schema`, one level."""
    ref = node.get("$ref", "")
    if not ref.startswith("#/$defs/"):
        return node
    pointer = ref[len("#/") :].split("/")
    target: object = schema
    for segment in pointer:
        target = target[segment]
    return target


def _properties_nodes_in_if_subtree(if_node: object, schema: dict) -> list[dict]:
    """Every dict inside `if_node`'s subtree -- following local `#/$defs/...` refs -- that
    carries a `properties` key."""
    nodes: list[dict] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            if "$ref" in node:
                _walk(_dereference_local(node, schema))
                return
            if "properties" in node:
                nodes.append(node)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(if_node)
    return nodes


def _all_allof_blocks(schema: object) -> list[list[dict]]:
    """Every `allOf` array anywhere in `schema` whose first entry carries an `if` key -- the
    conditional-coupling idiom this test targets, distinct from an `allOf` used only to combine a
    `$ref` with a sibling constraint (e.g. `authority_gap_reason`'s citation path shape)."""
    blocks: list[list[dict]] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            allof = node.get("allOf")
            if (
                isinstance(allof, list)
                and allof
                and isinstance(allof[0], dict)
                and "if" in allof[0]
            ):
                blocks.append(allof)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(schema)
    return blocks


def test_every_conditional_if_names_its_required_keys() -> None:
    visited = 0
    for name in c.CONTRACT_SCHEMA_NAMES:
        schema = c.load_schema(name)
        for allof in _all_allof_blocks(schema):
            for block in allof:
                if_node = block.get("if")
                if if_node is None:
                    continue
                for node in _properties_nodes_in_if_subtree(if_node, schema):
                    visited += 1
                    required = set(node.get("required", []))
                    property_keys = set(node["properties"].keys())
                    assert property_keys <= required, (name, node)

    assert visited >= 6, visited


def _contains_enum_array(node: object, target: list) -> bool:
    """True if `node` contains an actual `"enum": [...]` key anywhere whose value equals
    `target` -- narrowed to match only a genuine enum restatement, matching the fix
    `test_demo1a_supported_control_profile_schema.py` and `test_demo1a_target_contract_schema.py`
    both already carry (21-02/21-03 Rule 1 fix), duplicated here to keep this file's own helpers
    self-contained rather than importing across test modules."""
    if isinstance(node, dict):
        if node.get("enum") == target:
            return True
        return any(_contains_enum_array(value, target) for value in node.values())
    if isinstance(node, list):
        return any(_contains_enum_array(item, target) for item in node)
    return False


def test_every_full_outcome_enum_is_the_shared_definition() -> None:
    six = list(c.CONTROL_OUTCOMES)

    for name in c.CONTRACT_SCHEMA_NAMES:
        if name == c.CONTRACT_DEFS_SCHEMA_NAME:
            continue
        schema = c.load_schema(name)
        assert not _contains_enum_array(schema, six), name

    for name in c.CONTRACT_SCHEMA_NAMES:
        schema = c.load_schema(name)
        for allof in _all_allof_blocks(schema):
            for block in allof:
                if_node = block.get("if", {})
                outcome_schema = if_node.get("properties", {}).get("outcome")
                if outcome_schema is None:
                    continue
                tokens = (
                    [outcome_schema["const"]]
                    if "const" in outcome_schema
                    else outcome_schema.get("enum", [])
                )
                assert set(tokens) <= set(six), (name, tokens)
