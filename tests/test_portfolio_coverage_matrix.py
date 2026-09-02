"""Behavioural gates for D9-01/D9-02/D9-03 and the B.2/B.3 refusal decisions (Task 2 of plan
09-02).

The module-scoped `envelopes` fixture below calls `read_all_streams()` exactly once per test
session for this file, mirroring `tests/test_stream_portfolio_reader.py`'s own precedent -- every
test that only needs to read the result shares that one real-git-backed call rather than
re-driving the object store per test. `matrix`, in turn, calls `build_coverage_matrix` on the real
three envelopes exactly once and asserts it is not `None` first, so a refusal cannot make any
downstream assertion in this file pass vacuously.
"""

from __future__ import annotations

import copy

import pytest

from hayes_verify import stream_adapter_aa4, stream_adapter_cpp3, stream_adapter_ruby
from hayes_verify.portfolio_coverage_matrix import (
    ENVELOPE_SCHEMA_VERSION,
    IDENTITY_LABELS,
    MODULE_NAME_BY_STREAM,
    STREAM_IDS,
    build_coverage_matrix,
)
from hayes_verify.stream_portfolio_reader import STREAM_IDS as READER_STREAM_IDS
from hayes_verify.stream_portfolio_reader import read_all_streams

_ADAPTER_BY_STREAM = {
    "aa4": stream_adapter_aa4,
    "ruby": stream_adapter_ruby,
    "cpp3": stream_adapter_cpp3,
}


@pytest.fixture(scope="module")
def envelopes() -> dict[str, dict]:
    aa4_envelope, ruby_envelope, cpp3_envelope = read_all_streams()
    return {"aa4": aa4_envelope, "ruby": ruby_envelope, "cpp3": cpp3_envelope}


@pytest.fixture(scope="module")
def matrix(envelopes) -> dict:
    built = build_coverage_matrix(envelopes["aa4"], envelopes["ruby"], envelopes["cpp3"])
    assert built is not None, "the real three envelopes must build a matrix, never refuse"
    return built


def test_the_matrix_reports_a_column_for_each_of_the_three_streams(matrix):
    assert set(matrix.keys()) == {"schema_version", "matrix_kind", "streams"}
    assert matrix["schema_version"] == "1.0.0"
    assert matrix["matrix_kind"] == "portfolio_coverage_matrix"
    assert set(matrix["streams"].keys()) == set(STREAM_IDS)


def test_every_cell_is_keyed_by_its_own_stream_and_carries_its_own_declared_by(matrix):
    declared_by_values = set()
    for stream_id, column in matrix["streams"].items():
        assert column["stream_id"] == stream_id
        for cell in column["cells"].values():
            assert cell["stream_id"] == stream_id
            assert cell["declared_by"] == MODULE_NAME_BY_STREAM[stream_id]
            declared_by_values.add(cell["declared_by"])
    assert declared_by_values == set(MODULE_NAME_BY_STREAM.values())


def test_the_three_streams_asymmetry_survives_the_matrix(matrix):
    """Measured (re-derived here, never copied from the plan): the three streams' citation counts,
    anchor durability, and at least one identity label's presence token differ from one another --
    the coverage matrix is not a uniform grid."""
    citations = {
        stream_id: matrix["streams"][stream_id]["cells"]["citations"]["value"]["pinned"]
        for stream_id in STREAM_IDS
    }
    assert citations["aa4"] != citations["ruby"]
    assert citations["aa4"] != citations["cpp3"]

    anchors = {
        stream_id: (
            matrix["streams"][stream_id]["cells"]["anchor_durability"]["value"][
                "reachable_from_ref"
            ],
            matrix["streams"][stream_id]["cells"]["anchor_durability"]["value"][
                "is_ancestor_of_head"
            ],
        )
        for stream_id in STREAM_IDS
    }
    assert anchors["aa4"] != anchors["ruby"]
    assert anchors["aa4"] != anchors["cpp3"]

    presence_by_stream = {
        stream_id: matrix["streams"][stream_id]["cells"]["identity_presence"]["value"]
        for stream_id in STREAM_IDS
    }
    differing = [
        label
        for label in IDENTITY_LABELS
        if len({presence_by_stream[stream_id][label] for stream_id in STREAM_IDS}) > 1
    ]
    assert differing, "expected at least one identity label to differ across the three streams"


def test_a_not_declared_identity_kind_is_distinguishable_from_a_declared_null_one(matrix):
    """The three-state presence vocabulary is preserved, not flattened to present/absent
    (D8-05/D9-01): both NOT_DECLARED and DECLARED_NULL are genuinely present somewhere in the real
    matrix, and no fourth token leaks through."""
    values_seen = {
        matrix["streams"][stream_id]["cells"]["identity_presence"]["value"][label]
        for stream_id in STREAM_IDS
        for label in IDENTITY_LABELS
    }
    assert "NOT_DECLARED" in values_seen
    assert "DECLARED_NULL" in values_seen
    assert values_seen <= {"DECLARED", "DECLARED_NULL", "NOT_DECLARED"}


@pytest.mark.parametrize(
    "case",
    ["none", "list", "string", "missing_stream_id", "wrong_stream_id"],
)
def test_a_malformed_envelope_is_refused_rather_than_raising(envelopes, case):
    if case == "none":
        malformed = None
    elif case == "list":
        malformed = ["not", "a", "dict"]
    elif case == "string":
        malformed = "not-a-dict-either"
    elif case == "missing_stream_id":
        malformed = copy.deepcopy(envelopes["aa4"])
        del malformed["stream_id"]
    else:
        assert case == "wrong_stream_id"
        malformed = copy.deepcopy(envelopes["ruby"])
        malformed["stream_id"] = "aa4"

    assert build_coverage_matrix(malformed, envelopes["ruby"], envelopes["cpp3"]) is None


def test_the_matrix_refuses_a_schema_version_that_has_drifted_from_1_1_0(envelopes):
    drifted = copy.deepcopy(envelopes["aa4"])
    assert drifted["schema_version"] == "1.1.0"
    drifted["schema_version"] = "1.0.9"
    assert build_coverage_matrix(drifted, envelopes["ruby"], envelopes["cpp3"]) is None


def test_the_matrix_tables_match_the_adapters():
    assert STREAM_IDS == READER_STREAM_IDS
    for stream_id, module_name in MODULE_NAME_BY_STREAM.items():
        adapter = _ADAPTER_BY_STREAM[stream_id]
        assert adapter.MODULE_NAME == module_name
        assert adapter.STREAM_ID == stream_id
        assert adapter.SCHEMA_VERSION == ENVELOPE_SCHEMA_VERSION
