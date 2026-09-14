"""D19-12's no-ruling guard, content surface: the ruling-vocabulary sweep over every string in
the committed summary, its own non-vacuity leg, the writer's refusal on a detected ruling or a
self-contradicting status, and the schema-level proof that `next_gate_record` has no free-text
field a ruling could occupy (Phase 19 plan 19-01 Task 2, D19-01, T-19-01, T-19-02, T-19-04).

CLAUDE.md's rule: a mitigation must name the enforcing check, and a structural claim needs a
negative control proving it actually fires. `test_the_ruling_vocabulary_sweep_fires_on_an_injected_
ruling`'s RED observation, run before this test file existed, is recorded verbatim in
`.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md`.
"""

from __future__ import annotations

import copy
import json

import pytest

from hayes_verify import demo0_summary as m


def _committed_record() -> dict:
    return json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))


def test_no_string_in_the_committed_summary_carries_ruling_vocabulary() -> None:
    record = _committed_record()
    assert m.ruling_vocabulary_hits(record) == []


@pytest.mark.parametrize(
    "shape",
    ["nested_string", "list_element", "object_key"],
)
def test_the_ruling_vocabulary_sweep_fires_on_an_injected_ruling(shape: str) -> None:
    """Its own adjacent function, never inlined into the positive test above -- one case per
    container shape a ruling could be smuggled into."""
    record = copy.deepcopy(_committed_record())
    if shape == "nested_string":
        record["reconciliation_evidence"]["ems_identity"]["comparison"]["branch"][
            "phase_fifteen"
        ] = "approved"
    elif shape == "list_element":
        record["unsupported_for_demo"] = [*record["unsupported_for_demo"], "rejected"]
    elif shape == "object_key":
        record["reconciliation_evidence"]["ruled"] = "x"
    else:  # pragma: no cover - exhaustive via parametrize
        raise AssertionError(shape)

    hits = m.ruling_vocabulary_hits(record)
    assert hits != [], f"sweep did not fire for shape {shape!r}"


def test_the_ruling_vocabulary_is_exactly_the_declared_set() -> None:
    assert m.RULING_VOCABULARY == (
        "approved",
        "approve",
        "rejected",
        "reject",
        "accepted",
        "accept",
        "ruled",
        "signed-off",
        "sign-off",
    )


def test_the_writer_refuses_a_summary_carrying_ruling_vocabulary(tmp_path) -> None:
    record = copy.deepcopy(_committed_record())
    record["hayes_verify_branch"] = "approved"
    output_path = tmp_path / "summary.json"
    with pytest.raises(m.Demo0SummaryInvalidError):
        m.write_summary(record, output_path=output_path)
    assert not output_path.exists()


def test_the_writer_refuses_a_status_that_disagrees_with_its_own_counters(tmp_path) -> None:
    record = copy.deepcopy(_committed_record())
    record["DEMO_0_STATUS"] = "READY_FOR_SPECIFICATION"
    record["BLOCKING_REASON"] = None
    output_path = tmp_path / "summary.json"
    with pytest.raises(m.Demo0SummaryInvalidError):
        m.write_summary(record, output_path=output_path)
    assert not output_path.exists()


def _resolve_refs(node: object, schema: dict) -> object:
    if isinstance(node, dict):
        if "$ref" in node and node["$ref"].startswith("#/$defs/"):
            target = node["$ref"][len("#/$defs/") :]
            return _resolve_refs(schema["$defs"][target], schema)
        return {key: _resolve_refs(value, schema) for key, value in node.items()}
    if isinstance(node, list):
        return [_resolve_refs(item, schema) for item in node]
    return node


def test_the_next_gate_record_has_no_free_text_field() -> None:
    """Walks the schema subtree rooted at `next_gate_record` -- with every `$ref` resolved --
    and fails on any string-typed property lacking `const`, `enum` or `pattern` (D19-12's
    structural surface, made mechanical rather than merely read by eye)."""
    schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    resolved = _resolve_refs(schema["$defs"]["gate_record"], schema)

    offenders: list[str] = []

    def _walk(node: object, path: str) -> None:
        if not isinstance(node, dict):
            return
        node_type = node.get("type")
        is_string = node_type == "string" or (
            isinstance(node_type, list) and "string" in node_type
        )
        if is_string and not any(key in node for key in ("const", "enum", "pattern")):
            offenders.append(path)
        properties = node.get("properties")
        if isinstance(properties, dict):
            for prop_name, prop_schema in properties.items():
                _walk(prop_schema, f"{path}.{prop_name}")
        items = node.get("items")
        if isinstance(items, dict):
            _walk(items, f"{path}[]")

    _walk(resolved, "next_gate_record")
    assert offenders == [], offenders
