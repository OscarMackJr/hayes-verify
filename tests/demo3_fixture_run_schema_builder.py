"""Phase 37 fixture-run document schemas (D37-03, D37-05, D37-08). Not a test file.

Builds two closed schemas: the package schema, whose per-result definition is the `live_result`
variant of the evaluator-output builder (so a result stamped with the test-only marker is refused),
and the test-only artifact schema, whose per-result definition is a `test_only_result` variant that
admits only the test-only marker. Frozen definitions are taken from the evaluator-output builder,
never retyped. `sample_document` is a tests-side reference assembly used by the schema tests.

Writer (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_schemas>
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

import demo3_applicability_seam as seam
import demo3_criteria_builder as cb
import demo3_design_gate as gate
import demo3_evaluator_output_builder as eob
import demo3_field_measurement as m
import demo3_fixture_content as fx
import demo3_fixture_run_corpus as corpus
from demo3_evaluator_output_builder import _closed, _const, _nullable, _result_variant
from demo3_schema_checks import canonical_text

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
from hayes_verify import demo1a_applicability_resolution as resolution

PACKAGE_KIND: Final[str] = "DEMO3_FIXTURE_RUN_PACKAGE"
TEST_ONLY_ARTIFACT_KIND: Final[str] = "DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT"
SCHEMA_VERSION: Final[str] = "1"
FIXTURE_STATEMENT: Final[str] = (
    "This document was produced by a fixture run over committed fixtures. It is not a live "
    "assessment. It carries no aggregate score and no compliance claim."
)
TEST_ONLY_STATEMENT: Final[str] = (
    "This artifact was produced under the test-only applicability stand-in. It is not a package "
    "and it is not an assessment of any target."
)
PACKAGE_SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_PACKAGE.schema.json"
TEST_ONLY_SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json"
REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
PACKAGE_SCHEMA_PATH: Final[Path] = REPO_ROOT / PACKAGE_SCHEMA_RELATIVE_PATH
TEST_ONLY_SCHEMA_PATH: Final[Path] = REPO_ROOT / TEST_ONLY_SCHEMA_RELATIVE_PATH
PACKAGE_SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/fixture_run_package.schema.json"
TEST_ONLY_SCHEMA_ID: Final[str] = (
    "https://hayes-verify.example/demo3/fixture_run_test_only_artifact.schema.json"
)
TEST_ONLY_VARIANT: Final[str] = "test_only_result"
DESIGN_RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/PER_CONTROL_DESIGN_RECORD.json"
DESIGN_RULING_RELATIVE_PATH: Final[str] = "docs/demo3/DESIGN_RULING_RECORD.json"
CRITERIA_RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/CRITERIA_RULING_RECORD.json"
REGIMES: Final[tuple[str, ...]] = (evaluators.EMS_AUTHORITY, evaluators.TEST_ONLY_SEAM)

DIGEST_DEF: Final[str] = "digest_hex"
COMMIT_DEF: Final[str] = "commit_hex"
CAP_BASIS: Final[dict[str, str]] = {
    **eob.CAP_BASIS,
    "/$defs/" + DIGEST_DEF: (
        "MEASURED:ACCEPTANCE_PACKET:not_predicted.evidence_records[].content_sha256"
    ),
    "/$defs/" + COMMIT_DEF: "MEASURED:APPROVED_PROFILE:ems_pin.ems_commit",
}


def _digest() -> dict:
    return {"type": "string", "pattern": r"^[0-9a-f]{64}$"}


def _commit() -> dict:
    return {"type": "string", "pattern": r"^[0-9a-f]{40}$"}


def _ref(name: str) -> dict:
    return {"$ref": "#/$defs/" + name}


def _bindings() -> dict:
    return _closed(
        {
            "design_record": _closed(
                {"path": _const(DESIGN_RECORD_RELATIVE_PATH), "sha256": _ref(DIGEST_DEF)}
            ),
            "design_ruling_record": _closed(
                {
                    "path": _const(DESIGN_RULING_RELATIVE_PATH),
                    "sha256": _ref(DIGEST_DEF),
                    "ruling_commit": _ref(COMMIT_DEF),
                }
            ),
            "criteria_record": _closed(
                {
                    "path": _const(CRITERIA_RECORD_RELATIVE_PATH),
                    "sha256": _ref(DIGEST_DEF),
                    "ruling_commit": _ref(COMMIT_DEF),
                }
            ),
            "ems_pin": _ref(COMMIT_DEF),
            "fixture_corpus_sha256": _ref(DIGEST_DEF),
        }
    )


def _controls(variant_name: str) -> dict:
    item = _closed(
        {
            "control_id": _ref("control_id"),
            "evaluator_output": _ref(variant_name),
            "cited_records": {
                "type": "array",
                "items": _closed(
                    {
                        "evidence_record_id": _ref("evidence_record_id"),
                        "content_sha256": _ref(DIGEST_DEF),
                    }
                ),
            },
        }
    )
    order = [binding[0] for binding in collectors.CONTROL_BINDINGS]
    return {
        "type": "array",
        "items": item,
        "minItems": len(order),
        "maxItems": len(order),
        "allOf": [
            {"prefixItems": [{"properties": {"control_id": {"const": cid}}} for cid in order]}
        ],
    }


def _root(*, kind: str, variant_name: str, source_schema: dict, schema_id: str, test_only: bool):
    defs = eob.build_evaluator_output_schema()["$defs"]
    del defs[eob.FIXTURE_VARIANT]
    del defs[eob.LIVE_VARIANT]
    defs[variant_name] = _result_variant(source_schema)
    defs[DIGEST_DEF] = _digest()
    defs[COMMIT_DEF] = _commit()
    properties = {
        "record_kind": _const(kind),
        "schema_version": _const(SCHEMA_VERSION),
        "fixture_statement": _const(FIXTURE_STATEMENT),
        "bindings": _bindings(),
        "controls": _controls(variant_name),
    }
    if test_only:
        properties["test_only_statement"] = _const(TEST_ONLY_STATEMENT)
    schema = _closed(properties)
    schema["$schema"] = eob.DRAFT
    schema["$id"] = schema_id
    schema["$defs"] = defs
    return schema


def build_package_schema() -> dict:
    return _root(
        kind=PACKAGE_KIND,
        variant_name=eob.LIVE_VARIANT,
        source_schema=_nullable(_const(evaluators.EMS_AUTHORITY)),
        schema_id=PACKAGE_SCHEMA_ID,
        test_only=False,
    )


def build_test_only_artifact_schema() -> dict:
    return _root(
        kind=TEST_ONLY_ARTIFACT_KIND,
        variant_name=TEST_ONLY_VARIANT,
        source_schema=_const(evaluators.TEST_ONLY_SEAM),
        schema_id=TEST_ONLY_SCHEMA_ID,
        test_only=True,
    )


def write_schemas() -> None:
    PACKAGE_SCHEMA_PATH.write_bytes(canonical_text(build_package_schema()).encode("utf-8"))
    TEST_ONLY_SCHEMA_PATH.write_bytes(
        canonical_text(build_test_only_artifact_schema()).encode("utf-8")
    )


def _file_sha256(relative: str) -> str:
    return hashlib.sha256((REPO_ROOT / relative).read_bytes()).hexdigest()


def _ruling_commit(relative: str) -> str:
    record = json.loads((REPO_ROOT / relative).read_bytes().decode("utf-8"))
    return record["checkpoint"]["ruling_commit"]


def _record_digests(acquisition_output: dict) -> dict[str, str]:
    found: dict[str, str] = {}
    for held in acquisition_output["classes"].values():
        for record in held["records"]:
            found[record["evidence_record_id"]] = record["content_sha256"]
    return found


def sample_document(regime: str) -> dict:
    """A reference document for `regime`, assembled from the Phase 36 helpers over the clean
    fixture content under the ruled criteria."""
    if regime not in REGIMES:
        raise ValueError(f"unknown regime {regime!r}")
    criteria = cb.load_ruled_criteria()
    case = fx.build_case(content_overrides=corpus.clean_contents(), criteria=criteria)
    if regime == evaluators.EMS_AUTHORITY:
        profile = m.approved_profile(repository_root=m.REPO_ROOT)
        applicability = seam.ems_authority_records(gate.real_applicability_records(profile))
    else:
        applicability = case["applicability"]
    bundles = collectors.collect_every_control(case["acquisition_output"], case["observed_content"])
    wrappers = evaluators.evaluate_every_control(bundles, applicability, criteria)
    digests = _record_digests(case["acquisition_output"])
    controls = []
    for wrapper in wrappers:
        result = wrapper["control_result"]
        cited = [] if result is None else list(result["evidence_citations"])
        controls.append(
            {
                "control_id": wrapper["control_id"],
                "evaluator_output": wrapper,
                "cited_records": [
                    {"evidence_record_id": rid, "content_sha256": digests[rid]} for rid in cited
                ],
            }
        )
    real = regime == evaluators.EMS_AUTHORITY
    document = {
        "record_kind": PACKAGE_KIND if real else TEST_ONLY_ARTIFACT_KIND,
        "schema_version": SCHEMA_VERSION,
        "fixture_statement": FIXTURE_STATEMENT,
        "bindings": {
            "design_record": {
                "path": DESIGN_RECORD_RELATIVE_PATH,
                "sha256": _file_sha256(DESIGN_RECORD_RELATIVE_PATH),
            },
            "design_ruling_record": {
                "path": DESIGN_RULING_RELATIVE_PATH,
                "sha256": _file_sha256(DESIGN_RULING_RELATIVE_PATH),
                "ruling_commit": _ruling_commit(DESIGN_RULING_RELATIVE_PATH),
            },
            "criteria_record": {
                "path": CRITERIA_RECORD_RELATIVE_PATH,
                "sha256": _file_sha256(CRITERIA_RECORD_RELATIVE_PATH),
                "ruling_commit": _ruling_commit(CRITERIA_RECORD_RELATIVE_PATH),
            },
            "ems_pin": resolution.CONFIRMED_EMS_PIN,
            "fixture_corpus_sha256": corpus.corpus_sha256(corpus.build_clean_manifest()),
        },
        "controls": controls,
    }
    if not real:
        document["test_only_statement"] = TEST_ONLY_STATEMENT
    return document
