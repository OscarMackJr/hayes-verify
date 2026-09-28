"""Phase 29 code-review hardening of `src/hayes_verify/demo1b_contracts.py` (29-REVIEW.md).

These tests live in their own file, deliberately: `tests/test_demo1b_review_gate_record.py` pins
the exact set of top-level test functions in `tests/test_demo1b_contracts.py` and the two schema
test files to the rows of the approved `29-REVIEW-PACKET.md` constraint tables (31 and 20), so a
new test function in any of those three files would require editing the packet the developer
ruled on. Nothing here edits a schema or fixture: both stay byte-identical to their approved
blobs (`test_the_approved_contract_bytes_are_unchanged_since_the_approval_commit`).

- WR-03: `build_registry` refuses a repeated `$id`, and `load_contract_schemas` refuses a demo1b
  schema whose `$id` is not `SCHEMA_ID_PREFIX` followed by its own file name.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_contracts_hardening.py
"""

from __future__ import annotations

import copy

import pytest

from hayes_verify import demo1a_contracts
from hayes_verify import demo1b_contracts as c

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
