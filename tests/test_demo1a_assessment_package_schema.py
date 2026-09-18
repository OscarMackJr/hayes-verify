"""CONTRACT-03 assessment-package negative controls: the package carries the twelve required
root sections, embeds an exact copy of the target contract and the supported-control profile with
a canonical-JSON sha256 digest of each (D21-05, D21-05a), and every structural, identity and
provenance constraint has its own named negative control.

Every rejection test mutates a `copy.deepcopy` of the committed valid fixture by exactly one
targeted change -- never a hand-typed document -- so a passing test proves the SCHEMA (or
`package_semantic_problems`) rejects that mutation, not that some hand-built object was already
invalid. The positive control
(`test_the_valid_assessment_package_fixture_has_no_errors_or_semantic_problems`) is what makes
every rejection test meaningful.

Task 1's first three tests were observed RED (`package_semantic_problems` temporarily stubbed to
return `[]` unconditionally, before the real digest-recomputation body existed) before being made
GREEN; Task 2's load-bearing legs were observed RED against a working copy of
`schemas/demo1a_assessment_package.schema.json` with the root and `run_manifest`
`additionalProperties: false` and the `source` pattern removed by hand, then restored by hand
(override 2) -- see `21-RED-OBSERVATIONS.md` § 21-03 Task 1 and § 21-03 Task 2 for the quoted runs.

`test_condition_names_unknown_control_is_produced` exercises `CONDITION_NAMES_UNKNOWN_CONTROL`.
The plan names a dedicated small test for six of the sixteen semantic codes explicitly
(`EMBEDDED_PROFILE_SEMANTIC_PROBLEM`, `EVIDENCE_RECORD_ID_DUPLICATED`,
`EVIDENCE_SOURCE_CLASS_UNDECLARED`, `CONTROL_VERSION_DISAGREES_WITH_PROFILE`,
`PER_STATE_COUNTS_DISAGREE_WITH_RESULTS`, `PER_STATE_COUNT_NOT_AN_INTEGER`); none of the other
named scenario tests exercises `CONDITION_NAMES_UNKNOWN_CONTROL`, and
`test_every_semantic_problem_code_is_produced_by_a_named_test` (T-21-28) requires every one of
the sixteen declared codes to have a producing test, so this seventh dedicated small test is
added here, following the same naming convention as the other six.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_assessment_package_schema.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts as c

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCHEMA_DIR: Final[Path] = REPO_ROOT / "schemas"
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "assessment_package.valid.json"
)

# The sentinel parametrize case for "the key is absent entirely", mirroring
# `test_demo1a_target_contract_schema.py`'s own `_DELETE_KEY`.
_DELETE_KEY: Final[object] = object()

_TARGET_CONTRACT_FIXTURE_COMMIT: Final[str] = "0123456789abcdef0123456789abcdef01234567"


def _valid() -> dict:
    """A fresh `json.loads` of the committed valid fixture -- never a shared mutable object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


# ---------------------------------------------------------------------------------------------
# The positive control
# ---------------------------------------------------------------------------------------------


def test_the_valid_assessment_package_fixture_has_no_errors_or_semantic_problems() -> None:
    document = _valid()
    assert c.assessment_package_errors(document) == []
    assert c.package_semantic_problems(document) == []
    assert c.assessment_package_problems(document) == []


# ---------------------------------------------------------------------------------------------
# T-21-21/D21-05: a tampered embedded target contract fails its digest check
# ---------------------------------------------------------------------------------------------


def test_a_tampered_embedded_target_contract_fails_its_digest_check() -> None:
    document = _valid()
    document["target_binding"]["target_contract"]["repository"]["repository_name"] = (
        "demo1a-fixture-repository-tampered"
    )

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert len(problems) == 1, problems
    assert problems[0].startswith("EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: "), problems


def test_the_embedded_digest_check_is_load_bearing(monkeypatch) -> None:
    """With `demo1a_contracts.document_sha256` monkeypatched to always return the fixture's own
    recorded digest, the same tampered embedded copy yields no digest problem -- proving the
    rejection above fires because the digest is genuinely recomputed, not merely trusted."""
    document = _valid()
    recorded_digest = document["target_binding"]["target_contract_sha256"]
    document["target_binding"]["target_contract"]["repository"]["repository_name"] = (
        "demo1a-fixture-repository-tampered"
    )

    monkeypatch.setattr(c, "document_sha256", lambda _document: recorded_digest)

    problems = c.package_semantic_problems(document)
    assert not any(
        problem.startswith("EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: ") for problem in problems
    ), problems


def test_a_tampered_embedded_profile_fails_its_digest_check() -> None:
    document = _valid()
    document["authority_binding"]["supported_control_profile"]["profile_version"] = "0.1.1"

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert len(problems) == 1, problems
    assert problems[0].startswith("EMBEDDED_PROFILE_DIGEST_MISMATCH: "), problems


# ---------------------------------------------------------------------------------------------
# T-21-22/D21-05: a reordered embedded copy still matches its digest (one canonical form)
# ---------------------------------------------------------------------------------------------


def _reversed_order(node: object) -> object:
    """`node` rebuilt with every dict's key insertion order reversed, recursively. Values
    themselves are unchanged; only iteration order at each dict level differs -- mirrors
    `test_demo1a_target_contract_schema.py`'s own helper."""
    if isinstance(node, dict):
        return {key: _reversed_order(node[key]) for key in reversed(list(node.keys()))}
    if isinstance(node, list):
        return [_reversed_order(item) for item in node]
    return node


def test_an_embedded_copy_with_reordered_keys_still_matches_its_digest() -> None:
    document = _valid()
    document["target_binding"]["target_contract"] = _reversed_order(
        document["target_binding"]["target_contract"]
    )
    reordered_keys = list(document["target_binding"]["target_contract"].keys())
    assert reordered_keys != list(_valid()["target_binding"]["target_contract"].keys())

    assert c.assessment_package_errors(document) == []
    assert c.package_semantic_problems(document) == []


# ---------------------------------------------------------------------------------------------
# CONTRACT-03: the twelve required root sections
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "section",
    [
        "schema_version",
        "package_kind",
        "run_manifest",
        "target_binding",
        "authority_binding",
        "evidence_records",
        "control_results",
        "per_state_counts",
        "run_status",
        "unresolved_conditions",
        "human_review_conditions",
        "known_limitations",
    ],
)
def test_a_package_missing_any_required_section_is_rejected(section: str) -> None:
    document = _valid()
    del document[section]
    errors = c.assessment_package_errors(document)
    assert errors, section


# ---------------------------------------------------------------------------------------------
# T-21-23: run identity is structurally distinct from target identity (CONTRACT-03)
# ---------------------------------------------------------------------------------------------


def test_a_package_whose_run_id_equals_its_target_id_is_rejected() -> None:
    document = _valid()
    document["run_manifest"]["run_id"] = document["target_binding"]["target_id"]
    errors = c.assessment_package_errors(document)
    assert errors, "a run_id equal to the package's own target_id was accepted"
    assert all(error.startswith("$.run_manifest.run_id: ") for error in errors), errors


@pytest.mark.parametrize(
    "run_id_value",
    [_TARGET_CONTRACT_FIXTURE_COMMIT, "2026-09-17T00:00:00Z", "RUN-20260917T000000Z"],
    ids=["commit_sha_shaped", "bare_timestamp", "missing_hex_suffix"],
)
def test_a_run_id_shaped_as_a_commit_sha_or_a_bare_timestamp_is_rejected(
    run_id_value: str,
) -> None:
    document = _valid()
    document["run_manifest"]["run_id"] = run_id_value
    errors = c.assessment_package_errors(document)
    assert errors, run_id_value
    assert all(error.startswith("$.run_manifest.run_id: ") for error in errors), errors


# ---------------------------------------------------------------------------------------------
# The embedded copies are themselves schema-validated, not merely digest-checked
# ---------------------------------------------------------------------------------------------


def test_a_package_embedding_an_invalid_target_contract_is_rejected() -> None:
    document = _valid()
    document["target_binding"]["target_contract"]["repository"]["commit_sha"] = "main"
    errors = c.assessment_package_errors(document)
    assert errors, "an embedded target contract naming a branch was accepted"
    assert all(
        error.startswith("$.target_binding.target_contract") for error in errors
    ), errors


def test_a_package_embedding_an_invalid_profile_is_rejected() -> None:
    document = _valid()
    del document["authority_binding"]["supported_control_profile"]["approval"]
    errors = c.assessment_package_errors(document)
    assert errors, "an embedded profile with no approval block was accepted"


# ---------------------------------------------------------------------------------------------
# T-21-24: every v4.0 evidence record's source is fixture-marked
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "source_value",
    ["repository/README.md", "https://example.invalid/x", "fixture:", "fixture: spaced"],
    ids=["unmarked_path", "live_url", "empty_after_marker", "space_after_marker"],
)
def test_an_evidence_record_without_the_fixture_source_marker_is_rejected(
    source_value: str,
) -> None:
    document = _valid()
    document["evidence_records"][0]["source"] = source_value
    errors = c.assessment_package_errors(document)
    assert errors, source_value


@pytest.mark.parametrize(
    "field", ["source", "acquisition_method", "recorded_at_utc", "content_sha256"]
)
def test_an_evidence_record_missing_provenance_is_rejected(field: str) -> None:
    document = _valid()
    del document["evidence_records"][0][field]
    errors = c.assessment_package_errors(document)
    assert errors, field


# ---------------------------------------------------------------------------------------------
# T-21-25: a result citing evidence the package does not carry, or a binding disagreeing with
# its own embedded copy, is refused
# ---------------------------------------------------------------------------------------------


def test_a_result_citing_an_evidence_record_the_package_does_not_carry_is_refused() -> None:
    document = _valid()
    document["control_results"][0]["evidence_citations"] = ["EV-9999"]

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("EVIDENCE_CITATION_UNRESOLVED: ") for problem in problems
    ), problems


def test_a_target_binding_disagreeing_with_its_embedded_contract_is_refused() -> None:
    """The embedded contract's own `target_id` is changed (not `target_binding.target_id`
    itself), and `target_contract_sha256` is recomputed for the new embedded content -- so only
    the identity disagreement is reported, not also a digest mismatch (T-21-25)."""
    document = _valid()
    document["target_binding"]["target_contract"]["target_id"] = "TARGET-demo1a-other"
    document["target_binding"]["target_contract_sha256"] = c.document_sha256(
        document["target_binding"]["target_contract"]
    )

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("TARGET_ID_DISAGREES_WITH_EMBEDDED_CONTRACT: ") for problem in problems
    ), problems
    assert not any(
        problem.startswith("EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: ") for problem in problems
    ), problems


def test_an_authority_binding_disagreeing_with_its_embedded_profile_pin_is_refused() -> None:
    """The embedded profile's own `ems_pin.ems_commit` is changed (not
    `authority_binding.ems_commit` itself), and `supported_control_profile_sha256` is
    recomputed for the new embedded content -- so only the identity disagreement is reported."""
    document = _valid()
    document["authority_binding"]["supported_control_profile"]["ems_pin"]["ems_commit"] = (
        "2" * 40
    )
    document["authority_binding"]["supported_control_profile_sha256"] = c.document_sha256(
        document["authority_binding"]["supported_control_profile"]
    )

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("EMS_COMMIT_DISAGREES_WITH_EMBEDDED_PROFILE: ")
        for problem in problems
    ), problems
    assert not any(
        problem.startswith("EMBEDDED_PROFILE_DIGEST_MISMATCH: ") for problem in problems
    ), problems


# ---------------------------------------------------------------------------------------------
# Result-list hygiene: sorted/unique control_id, and every result's control known to the profile
# ---------------------------------------------------------------------------------------------


def test_an_unsorted_or_duplicated_result_list_is_refused() -> None:
    duplicate_document = _valid()
    duplicate_document["control_results"][1]["control_id"] = duplicate_document[
        "control_results"
    ][0]["control_id"]
    assert c.assessment_package_errors(duplicate_document) == []
    duplicate_problems = c.package_semantic_problems(duplicate_document)
    assert any(
        problem.startswith("CONTROL_RESULTS_NOT_SORTED_OR_UNIQUE: ")
        for problem in duplicate_problems
    ), duplicate_problems

    unsorted_document = _valid()
    unsorted_document["control_results"][0], unsorted_document["control_results"][1] = (
        unsorted_document["control_results"][1],
        unsorted_document["control_results"][0],
    )
    assert c.assessment_package_errors(unsorted_document) == []
    unsorted_problems = c.package_semantic_problems(unsorted_document)
    assert any(
        problem.startswith("CONTROL_RESULTS_NOT_SORTED_OR_UNIQUE: ")
        for problem in unsorted_problems
    ), unsorted_problems


def test_a_result_for_a_control_outside_the_profile_is_refused() -> None:
    document = _valid()
    # The last result (control 906) is replaced so ascending order is preserved -- isolating
    # CONTROL_RESULT_NOT_IN_PROFILE from CONTROL_RESULTS_NOT_SORTED_OR_UNIQUE.
    document["control_results"][-1]["control_id"] = "EMS-CTRL-907"

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("CONTROL_RESULT_NOT_IN_PROFILE: ") for problem in problems
    ), problems


# ---------------------------------------------------------------------------------------------
# D21-03/RESULT-04: every UNSUPPORTED/AUTHORITY_GAP result names an unresolved condition, and
# every HUMAN_REVIEW_REQUIRED result names a human-review condition
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "control_id", ["EMS-CTRL-903", "EMS-CTRL-905"], ids=["unsupported", "authority_gap"]
)
def test_an_unsupported_or_authority_gap_result_without_an_unresolved_condition_is_refused(
    control_id: str,
) -> None:
    document = _valid()
    document["unresolved_conditions"] = [
        condition
        for condition in document["unresolved_conditions"]
        if condition["control_id"] != control_id
    ]

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("UNRESOLVED_RESULT_WITHOUT_CONDITION: ") for problem in problems
    ), problems


def test_a_human_review_result_without_a_human_review_condition_is_refused() -> None:
    document = _valid()
    document["human_review_conditions"] = []

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("HUMAN_REVIEW_RESULT_WITHOUT_CONDITION: ") for problem in problems
    ), problems


def test_known_limitations_may_not_be_empty() -> None:
    document = _valid()
    document["known_limitations"] = []
    errors = c.assessment_package_errors(document)
    assert errors, "an empty known_limitations array was accepted"


# ---------------------------------------------------------------------------------------------
# T-21-26: an undeclared field is rejected everywhere
# ---------------------------------------------------------------------------------------------


def _dict_node_paths(document: object) -> list[tuple[object, ...]]:
    """Every dict node reachable from `document`, as a key/index-path tuple from the root (`()`
    for the root itself). Descends through both dict values and list items -- this package's
    shape carries objects inside arrays (`control_results`, `evidence_records`, ...), mirroring
    `test_demo1a_supported_control_profile_schema.py`'s own array-aware walker."""
    paths: list[tuple[object, ...]] = []

    def _walk(node: object, path: tuple[object, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, path + (key,))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _walk(item, path + (index,))

    _walk(document, ())
    return paths


def _inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    """A deep copy of `document` with `[key] = value` injected at `path` (a dict-key/list-index
    tuple)."""
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def test_every_object_level_rejects_an_undeclared_key() -> None:
    base = _valid()
    paths = _dict_node_paths(base)
    expected_count = c.canonical_json_bytes(base).count(b"{")
    assert len(paths) == expected_count, (len(paths), expected_count)

    for path in paths:
        mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
        errors = c.assessment_package_errors(mutated)
        assert errors, f"undeclared key accepted at {path or ('<root>',)}"


def _schema_object_nodes(schema: object) -> list[dict]:
    """Every dict node anywhere inside `schema` that carries `"type": "object"` -- narrowed to
    `"type": "object"` alone, not a bare `"properties" in node` match, matching the fix
    `test_demo1a_target_contract_schema.py` and `test_demo1a_supported_control_profile_schema.py`
    both already carry (21-02 Task 2, Rule 1 fix)."""
    nodes: list[dict] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("type") == "object":
                nodes.append(node)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(schema)
    return nodes


def test_every_object_schema_declares_additional_properties_false() -> None:
    schema = c.load_schema(c.ASSESSMENT_PACKAGE_SCHEMA_NAME)
    nodes = _schema_object_nodes(schema)
    assert len(nodes) >= 8, nodes
    for node in nodes:
        assert node.get("additionalProperties") is False, node


# ---------------------------------------------------------------------------------------------
# T-21-27: no new schema `$id` reclassifies DEMO-0 discovery component 11
# ---------------------------------------------------------------------------------------------


def test_no_contract_schema_id_names_result_or_evidence() -> None:
    for name in c.CONTRACT_SCHEMA_NAMES:
        schema_id = c.load_schema(name)["$id"]
        assert "result" not in schema_id, (name, schema_id)
        assert "evidence" not in schema_id, (name, schema_id)


# ---------------------------------------------------------------------------------------------
# T-21-28: the declared semantic-problem-code tuple is exact, and every code has a producing test
# ---------------------------------------------------------------------------------------------


def test_the_package_semantic_problem_codes_are_the_declared_tuple() -> None:
    assert c.PACKAGE_SEMANTIC_PROBLEM_CODES == (
        "EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH",
        "EMBEDDED_PROFILE_DIGEST_MISMATCH",
        "EMBEDDED_PROFILE_SEMANTIC_PROBLEM",
        "TARGET_ID_DISAGREES_WITH_EMBEDDED_CONTRACT",
        "EMS_COMMIT_DISAGREES_WITH_EMBEDDED_PROFILE",
        "EVIDENCE_RECORD_ID_DUPLICATED",
        "EVIDENCE_SOURCE_CLASS_UNDECLARED",
        "EVIDENCE_CITATION_UNRESOLVED",
        "CONTROL_RESULTS_NOT_SORTED_OR_UNIQUE",
        "CONTROL_RESULT_NOT_IN_PROFILE",
        "CONTROL_VERSION_DISAGREES_WITH_PROFILE",
        "CONDITION_NAMES_UNKNOWN_CONTROL",
        "UNRESOLVED_RESULT_WITHOUT_CONDITION",
        "HUMAN_REVIEW_RESULT_WITHOUT_CONDITION",
        "PER_STATE_COUNTS_DISAGREE_WITH_RESULTS",
        "PER_STATE_COUNT_NOT_AN_INTEGER",
    )


def test_embedded_profile_semantic_problem_is_produced() -> None:
    document = _valid()
    document["authority_binding"]["supported_control_profile"]["controls"][0][
        "evidence_source_classes"
    ] = ["UNDECLARED_CLASS_TOKEN"]
    document["authority_binding"]["supported_control_profile_sha256"] = c.document_sha256(
        document["authority_binding"]["supported_control_profile"]
    )

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("EMBEDDED_PROFILE_SEMANTIC_PROBLEM: ") for problem in problems
    ), problems


def test_evidence_record_id_duplicated_is_produced() -> None:
    document = _valid()
    document["evidence_records"].append(
        {
            "evidence_record_id": "EV-0001",
            "evidence_source_class": "FIXTURE_REPOSITORY_CONTENT",
            "source": "fixture:demo1a-fixture-repository/duplicate.md",
            "acquisition_method": "FIXTURE_FILE_READ",
            "recorded_at_utc": "2026-09-17T00:00:00Z",
            "content_sha256": "c" * 64,
        }
    )

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("EVIDENCE_RECORD_ID_DUPLICATED: ") for problem in problems
    ), problems


def test_evidence_source_class_undeclared_is_produced() -> None:
    document = _valid()
    document["evidence_records"][0]["evidence_source_class"] = "UNDECLARED_CLASS_TOKEN"

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("EVIDENCE_SOURCE_CLASS_UNDECLARED: ") for problem in problems
    ), problems


def test_control_version_disagrees_with_profile_is_produced() -> None:
    document = _valid()
    document["control_results"][0]["control_version"] = "2.0.0"

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("CONTROL_VERSION_DISAGREES_WITH_PROFILE: ") for problem in problems
    ), problems


def test_condition_names_unknown_control_is_produced() -> None:
    document = _valid()
    document["unresolved_conditions"].append(
        {
            "control_id": "EMS-CTRL-999",
            "condition_code": "FIXTURE_UNKNOWN_CONTROL_CITED",
            "detail": "Synthetic condition naming a control absent from control_results.",
        }
    )

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("CONDITION_NAMES_UNKNOWN_CONTROL: ") for problem in problems
    ), problems


def test_per_state_counts_disagree_with_results_is_produced() -> None:
    document = _valid()
    document["per_state_counts"]["PASS"] = 2

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("PER_STATE_COUNTS_DISAGREE_WITH_RESULTS: ") for problem in problems
    ), problems


def test_per_state_count_not_an_integer_is_produced() -> None:
    document = _valid()
    document["per_state_counts"]["PASS"] = 1.0

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert any(
        problem.startswith("PER_STATE_COUNT_NOT_AN_INTEGER: ") for problem in problems
    ), problems


# Every semantic-problem code exercised by a test above, by the code's own prefix -- collected as
# a plain tuple (declaration order matches PACKAGE_SEMANTIC_PROBLEM_CODES) so
# `test_every_semantic_problem_code_is_produced_by_a_named_test` can assert this set equals the
# declared tuple as a set, proving no code's check is dead (T-21-28).
_CODES_EXERCISED: Final[tuple[str, ...]] = (
    "EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH",  # test_a_tampered_embedded_target_contract_...
    "EMBEDDED_PROFILE_DIGEST_MISMATCH",  # test_a_tampered_embedded_profile_fails_its_digest_check
    "EMBEDDED_PROFILE_SEMANTIC_PROBLEM",  # test_embedded_profile_semantic_problem_is_produced
    "TARGET_ID_DISAGREES_WITH_EMBEDDED_CONTRACT",  # test_a_target_binding_disagreeing_...
    "EMS_COMMIT_DISAGREES_WITH_EMBEDDED_PROFILE",  # test_an_authority_binding_disagreeing_...
    "EVIDENCE_RECORD_ID_DUPLICATED",  # test_evidence_record_id_duplicated_is_produced
    "EVIDENCE_SOURCE_CLASS_UNDECLARED",  # test_evidence_source_class_undeclared_is_produced
    "EVIDENCE_CITATION_UNRESOLVED",  # test_a_result_citing_an_evidence_record_...
    "CONTROL_RESULTS_NOT_SORTED_OR_UNIQUE",  # test_an_unsorted_or_duplicated_result_list_...
    "CONTROL_RESULT_NOT_IN_PROFILE",  # test_a_result_for_a_control_outside_the_profile_...
    "CONTROL_VERSION_DISAGREES_WITH_PROFILE",  # test_control_version_disagrees_with_profile_...
    "CONDITION_NAMES_UNKNOWN_CONTROL",  # test_condition_names_unknown_control_is_produced
    "UNRESOLVED_RESULT_WITHOUT_CONDITION",  # test_an_unsupported_or_authority_gap_result_...
    "HUMAN_REVIEW_RESULT_WITHOUT_CONDITION",  # test_a_human_review_result_without_...
    "PER_STATE_COUNTS_DISAGREE_WITH_RESULTS",  # test_per_state_counts_disagree_with_results_...
    "PER_STATE_COUNT_NOT_AN_INTEGER",  # test_per_state_count_not_an_integer_is_produced
)


def test_every_semantic_problem_code_is_produced_by_a_named_test() -> None:
    assert set(_CODES_EXERCISED) == set(c.PACKAGE_SEMANTIC_PROBLEM_CODES)


# ---------------------------------------------------------------------------------------------
# CR-01 (21-10 Task 2): the package-side trailing-newline controls. Task 1 committed the shared
# guard, so this RED is the load-bearing leg, not a run against an unprotected committed schema
# (`21-04-PLAN.md`'s own `<objective>` established this same shape for RESULT-01 and RESULT-05):
# the same named control, run against a deep copy of `load_contract_schemas()` with that one
# guard deleted, observed accepting the invalid document.
#
# Two notes so neither reads as a surprise. First: the package embeds copies of the target
# contract and the profile together with their digests (D21-05); a mutation genuinely inside one
# of those embedded copies also trips `package_semantic_problems`'s own digest-mismatch check.
# None of the seven paths below sit inside an embedded copy -- they are package-level fields
# (`target_binding.target_id` is a sibling of the embedded `target_binding.target_contract`, not
# a field of it) -- and every one of the seven is rejected before `package_semantic_problems`
# ever runs (`assessment_package_problems` computes semantic problems only when the schema layer
# reports zero errors), so these controls assert on `assessment_package_errors`, the schema
# layer, deliberately and only. Second: `evidence_records[0].evidence_source_class` is also a
# semantically declared vocabulary token, checked again by `EVIDENCE_SOURCE_CLASS_UNDECLARED`
# elsewhere in this file (`test_evidence_source_class_undeclared_is_produced`) for an
# out-of-vocabulary value -- a different mutation from the trailing newline exercised here, at a
# different layer, which is the design and not a duplication.
# ---------------------------------------------------------------------------------------------


def _with_newline_at(document: dict, path: tuple[object, ...]) -> dict:
    """A deep copy of `document` with a newline appended to the string at `path` (a
    dict-key/list-index tuple), mirroring
    `test_demo1a_supported_control_profile_schema.py`'s own helper."""
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path[:-1]:
        target = target[segment]
    target[path[-1]] = target[path[-1]] + "\n"
    return mutated


def _json_path_prefix(path: tuple[object, ...]) -> str:
    """The `error.json_path` prefix `demo1a_contracts` produces for `path` -- `$` followed by
    `.key` for each string segment and `[index]` for each integer segment."""
    prefix = "$"
    for segment in path:
        prefix += f"[{segment}]" if isinstance(segment, int) else f".{segment}"
    return prefix


# `"evidence_record_source"` is a sentinel naming the inline `$defs.evidence_record.properties.
# source` node this schema itself carries (one of the two nodes `21-REVIEW.md` and the dispatch
# brief between them missed); every other name is a `$defs` entry in the shared defs schema.
_GUARD_LOCATIONS: Final[dict[str, tuple[str, tuple[str, ...]]]] = {
    "target_id": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "target_id")),
    "evidence_record_source": (
        c.ASSESSMENT_PACKAGE_SCHEMA_NAME,
        ("$defs", "evidence_record", "properties", "source"),
    ),
    "evidence_source_class": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "evidence_source_class")),
    "condition_code": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "condition_code")),
    "repository_relative_path": (
        c.CONTRACT_DEFS_SCHEMA_NAME,
        ("$defs", "repository_relative_path"),
    ),
    "binding_id": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "binding_id")),
    "semantic_version": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "semantic_version")),
}


def _weakened_guard(definition_name: str) -> dict[str, dict]:
    """A deep copy of `load_contract_schemas()` with the shared `no_control_characters` guard's
    `allOf` entry removed from the definition `_GUARD_LOCATIONS` names."""
    schema_name, path = _GUARD_LOCATIONS[definition_name]
    schemas = copy.deepcopy(c.load_contract_schemas())
    node = schemas[schema_name]
    for segment in path:
        node = node[segment]
    node.pop("allOf", None)
    return schemas


# control_results[5] (EMS-CTRL-906) is the fixture's one NOT_APPLICABLE result, the only one
# carrying a non-empty applicability_rule_citations array.
_PACKAGE_TRAILING_NEWLINE_CASES: Final[tuple[tuple[tuple[object, ...], str], ...]] = (
    (("target_binding", "target_id"), "target_id"),
    (("evidence_records", 0, "source"), "evidence_record_source"),
    (("evidence_records", 0, "evidence_source_class"), "evidence_source_class"),
    (("unresolved_conditions", 0, "condition_code"), "condition_code"),
    (
        ("control_results", 5, "applicability_rule_citations", 0, "path"),
        "repository_relative_path",
    ),
    (("control_results", 0, "provenance", "collector_id"), "binding_id"),
    (("control_results", 0, "control_version"), "semantic_version"),
)

_PACKAGE_TRAILING_NEWLINE_IDS: Final[tuple[str, ...]] = tuple(
    ".".join(str(segment) for segment in path)
    for path, _definition in _PACKAGE_TRAILING_NEWLINE_CASES
)


@pytest.mark.parametrize(
    ("path", "definition_name"), _PACKAGE_TRAILING_NEWLINE_CASES, ids=_PACKAGE_TRAILING_NEWLINE_IDS
)
def test_a_trailing_newline_in_a_pattern_only_package_field_is_rejected(
    path: tuple[object, ...], definition_name: str
) -> None:
    document = _with_newline_at(_valid(), path)
    errors = c.assessment_package_errors(document)
    assert errors, (path, definition_name)
    prefix = _json_path_prefix(path)
    assert any(error.startswith(f"{prefix}: ") for error in errors), errors


@pytest.mark.parametrize(
    ("path", "definition_name"), _PACKAGE_TRAILING_NEWLINE_CASES, ids=_PACKAGE_TRAILING_NEWLINE_IDS
)
def test_the_package_trailing_newline_guard_is_load_bearing(
    path: tuple[object, ...], definition_name: str
) -> None:
    """With the guard removed from the definition this field reaches, the same trailing-newline
    document validates with zero errors -- the RED for this task (21-04-PLAN.md's own precedent:
    the shared guard was committed by Task 1, so weakening an in-memory copy is how the rejection
    is proven load-bearing rather than merely declared)."""
    document = _with_newline_at(_valid(), path)
    weakened = _weakened_guard(definition_name)
    assert c.assessment_package_errors(document, schemas=weakened) == []


def test_the_unmutated_package_fixture_still_validates_with_zero_errors() -> None:
    """So the pair above cannot pass because the fixture itself broke."""
    assert c.assessment_package_errors(_valid()) == []
