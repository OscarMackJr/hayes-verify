"""Phase 29 code-review hardening of `src/hayes_verify/demo1b_contracts.py` (29-REVIEW.md).

These tests live in their own file, deliberately: `tests/test_demo1b_review_gate_record.py` pins
the exact set of top-level test functions in `tests/test_demo1b_contracts.py` and the two schema
test files to the rows of the approved `29-REVIEW-PACKET.md` constraint tables (31 and 20), so a
new test function in any of those three files would require editing the packet the developer
ruled on. Nothing here edits a schema or fixture: both stay byte-identical to their approved
blobs (`test_the_approved_contract_bytes_are_unchanged_since_the_approval_commit`).

- WR-03: `build_registry` refuses a repeated `$id`, and `load_contract_schemas` refuses a demo1b
  schema whose `$id` is not `SCHEMA_ID_PREFIX` followed by its own file name.
- WR-04: `live_package_semantic_problems` / `live_assessment_package_problems` give the live
  package the semantic layer demo1a's package already has (CONTRACT-03), by read-only delegation
  to `demo1a_contracts.package_semantic_problems`. The committed live fixture carries no problem;
  each of the review's three shape-valid probes is refused by name.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_contracts_hardening.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts
from hayes_verify import demo1b_contracts as c

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LIVE_PACKAGE_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1b" / "contracts" / "live_assessment_package.valid.json"
)

# ---------------------------------------------------------------------------------------------
# WR-03: no repeated $id in the registry; every demo1b $id pinned to its file name
# ---------------------------------------------------------------------------------------------


def test_every_demo1b_schema_id_is_pinned_to_its_file_name() -> None:
    assert c.SCHEMA_ID_PREFIX == "https://hayes-verify.local/schemas/"
    loaded = c.load_contract_schemas()
    for name in c.CONTRACT_SCHEMA_NAMES:
        assert c.load_schema(name)["$id"] == c.SCHEMA_ID_PREFIX + name, name
        assert loaded[name]["$id"] == c.SCHEMA_ID_PREFIX + name, name
    ids = [schema["$id"] for schema in loaded.values()]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize(
    "shadowed",
    [
        demo1a_contracts.TARGET_CONTRACT_SCHEMA_NAME,
        demo1a_contracts.CONTRACT_DEFS_SCHEMA_NAME,
        c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME,
    ],
)
def test_the_registry_refuses_a_repeated_schema_id(shadowed: str) -> None:
    """The review's own probe: the live target contract's `$id` set, in an in-memory copy, equal
    to another loaded schema's `$id` -- `build_registry` raises rather than letting one resource
    shadow the other. The unaltered set builds (positive leg)."""
    schemas = c.load_contract_schemas()
    c.build_registry(schemas)

    tampered = copy.deepcopy(schemas)
    tampered[c.LIVE_TARGET_CONTRACT_SCHEMA_NAME]["$id"] = schemas[shadowed]["$id"]
    with pytest.raises(ValueError, match="is carried by both"):
        c.build_registry(tampered)


@pytest.mark.parametrize(
    "wrong_id",
    [
        "https://hayes-verify.local/schemas/demo1a_target_contract.schema.json",
        "https://hayes-verify.local/schemas/" + "demo1b_live_assessment_package.schema.json",
        "https://hayes-verify.local/schemas/demo1b_live_target_contract.schema.json#",
        "https://example.invalid/schemas/demo1b_live_target_contract.schema.json",
        None,
    ],
)
def test_the_loader_refuses_a_demo1b_schema_whose_id_is_not_its_file_name(
    monkeypatch: pytest.MonkeyPatch, wrong_id: str | None
) -> None:
    """In memory only: `load_schema` is monkeypatched to return the committed live target
    schema with its `$id` replaced (or removed); `load_contract_schemas` raises. The committed
    schema file is never written."""
    real_load_schema = c.load_schema

    def tampered_load_schema(name: str) -> dict:
        schema = real_load_schema(name)
        if name == c.LIVE_TARGET_CONTRACT_SCHEMA_NAME:
            if wrong_id is None:
                del schema["$id"]
            else:
                schema["$id"] = wrong_id
        return schema

    monkeypatch.setattr(c, "load_schema", tampered_load_schema)
    with pytest.raises(ValueError, match="is not pinned to its file name"):
        c.load_contract_schemas()


# ---------------------------------------------------------------------------------------------
# WR-04: the live package's semantic layer, reused read-only from demo1a (CONTRACT-03)
# ---------------------------------------------------------------------------------------------


def _live_package() -> dict:
    """A fresh parse of the committed live package fixture on every call; never written."""
    return json.loads(LIVE_PACKAGE_FIXTURE_PATH.read_text(encoding="utf-8"))


def test_the_live_package_fixture_carries_no_semantic_problem() -> None:
    package = _live_package()
    assert c.live_assessment_package_errors(package) == []
    assert c.live_package_semantic_problems(package) == []
    assert c.live_assessment_package_problems(package) == []
    assert demo1a_contracts.package_semantic_problems(package) == []


def test_an_inflated_pass_count_in_a_live_package_is_a_semantic_problem() -> None:
    """The review's first probe: `per_state_counts.PASS` inflated by 5 is shape-valid, so only
    the semantic layer can refuse it."""
    package = _live_package()
    package["per_state_counts"]["PASS"] += 5
    assert c.live_assessment_package_errors(package) == []
    expected = ["PER_STATE_COUNTS_DISAGREE_WITH_RESULTS: ['PASS']"]
    assert c.live_package_semantic_problems(package) == expected
    assert c.live_assessment_package_problems(package) == expected


def test_a_live_target_id_disagreeing_with_the_embedded_contract_is_a_semantic_problem() -> None:
    """The review's second probe: `target_binding.target_id` changed away from the embedded live
    target contract's own `target_id`."""
    package = _live_package()
    embedded_id = package["target_binding"]["target_contract"]["target_id"]
    package["target_binding"]["target_id"] = "TARGET-something-else"
    assert c.live_assessment_package_errors(package) == []
    problems = c.live_package_semantic_problems(package)
    expected = (
        "TARGET_ID_DISAGREES_WITH_EMBEDDED_CONTRACT: target_binding.target_id="
        f"'TARGET-something-else', embedded target_contract.target_id={embedded_id!r}"
    )
    assert problems == [expected]
    assert c.live_assessment_package_problems(package) == problems


def test_a_wrong_live_target_contract_digest_is_a_semantic_problem() -> None:
    """The review's third probe: `target_binding.target_contract_sha256` set to `"0"*64`; the
    recomputed digest of the embedded live target contract is reported beside it."""
    package = _live_package()
    recomputed = demo1a_contracts.document_sha256(package["target_binding"]["target_contract"])
    package["target_binding"]["target_contract_sha256"] = "0" * 64
    assert c.live_assessment_package_errors(package) == []
    problems = c.live_package_semantic_problems(package)
    expected = (
        f"EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: declared {'0' * 64!r}, "
        f"recomputed {recomputed!r}"
    )
    assert problems == [expected]
    assert c.live_assessment_package_problems(package) == problems


def test_the_live_package_problems_report_schema_errors_before_semantics() -> None:
    """A schema-invalid live package returns its schema errors only; its semantic problems are
    not computed (the semantic layer assumes the schema-valid shape)."""
    package = _live_package()
    package["per_state_counts"]["PASS"] += 5
    package["undeclared_key"] = True
    problems = c.live_assessment_package_problems(package)
    assert problems == c.live_assessment_package_errors(package)
    assert problems != []
    assert not any(problem.startswith("PER_STATE_COUNTS") for problem in problems), problems


def test_the_live_semantic_layer_is_the_demo1a_layer_not_a_restatement(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Load-bearing leg: replacing `demo1a_contracts.package_semantic_problems` changes what the
    live entry point returns, so the delegation is real and no second copy of the checks exists
    to drift from CONTRACT-03."""
    sentinel = ["SENTINEL: delegated"]
    monkeypatch.setattr(demo1a_contracts, "package_semantic_problems", lambda package: sentinel)
    assert c.live_package_semantic_problems(_live_package()) is sentinel
