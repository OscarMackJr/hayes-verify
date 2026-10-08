"""Post-criteria expected-counts builder (36-11): not a test file.

Pre-registers the two counts after the D36-01 criteria ruling and before Phase 37. Every figure
comes from one call to `derive` over the frozen design rows transformed by `post_criteria_rows`
under the ruled-criteria record, the DESIGN-03 ruling and the real applicability records at the
confirmed pin; none is typed (D36-06).

Writer (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_outputs>
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_criteria_gate as g
import demo3_design_gate as g34
import demo3_field_measurement as m
import demo3_schema_checks as checks

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo3_support_derivation as d

REPO_ROOT: Final[Path] = g.REPO_ROOT
RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json"
SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.schema.json"
VIEW_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.md"
RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS_POST_CRITERIA.json"
SCHEMA_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS_POST_CRITERIA.schema.json"
)
VIEW_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS_POST_CRITERIA.md"
PHASE_34_COUNTS_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS.json"
PHASE_34_COUNTS_SHA256: Final[str] = (
    "ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e"
)
DESIGN_RULING_RELATIVE_PATH: Final[str] = "docs/demo3/DESIGN_RULING_RECORD.json"
DESIGN_RULING_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "DESIGN_RULING_RECORD.json"
CRITERIA_RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/CRITERIA_RULING_RECORD.json"
CRITERIA_RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
AUTHORITY_PATH: Final[str] = "registry/archive_assessment_applicability_authority.json"
RESOLVER: Final[str] = "resolve_control_applicability"
TRANSFORM_FUNCTION: Final[str] = "post_criteria_rows"
SCHEMA_ID: Final[str] = (
    "https://hayes-verify.example/demo3/expected_counts_post_criteria.schema.json"
)

POST_CRITERIA_STATEMENT: Final[str] = (
    "These figures are an expectation pre-registered after the D36-01 criteria ruling and before "
    "Phase 37, computed by the derivation from the frozen design record transformed by the "
    "ruled-criteria record, the DESIGN-03 ruling and real EMS applicability at the confirmed pin. "
    "They are not a measurement."
)
TRANSFORM_STATEMENT: Final[str] = (
    "Each asked control whose ruled criterion is available loses the criteria-source dependency; "
    "each other asked control carries the code the evaluators emit, and EMS-CTRL-033 carries its "
    "ruled by-design reason."
)
COMPARE_LINE: Final[str] = (
    "Phase 37 compares its measured matrix against both this record and the unchanged "
    "docs/demo3/EXPECTED_COUNTS.json."
)

_CONTROL_OF_ITEM: Final = re.compile(r"^CRITERION_([0-9]{3})$")


class CriteriaRecordAbsentError(ValueError):
    """The criteria record is absent or is not bound to the frozen design record."""


def _reason_list(counts: dict[str, int]) -> list[dict]:
    return [{"reason": reason, "count": counts[reason]} for reason in sorted(counts)]


def _control_of(item_id: str) -> str:
    found = _CONTROL_OF_ITEM.match(item_id)
    return "EMS-CTRL-" + found.group(1) if found else ""


def build_post_criteria_counts(
    *,
    design_record: dict,
    design_record_sha256: str,
    design_ruling_record: dict,
    design_ruling_record_sha256: str,
    criteria_record: dict | None,
    criteria_record_sha256: str,
    applicability_records: list[dict],
    authority_blob: str,
    phase_34_counts_sha256: str,
) -> dict:
    if criteria_record is None:
        raise CriteriaRecordAbsentError("no criteria record: the counts are not pre-registered")
    if criteria_record["design_record"]["sha256"] != design_record_sha256:
        raise CriteriaRecordAbsentError("the criteria record is bound to a different design record")
    rows = g.post_criteria_rows(design_record["rows"], criteria_record["criteria"])
    derived = d.derive(rows, design_ruling_record["ruling"], applicability_records)
    return {
        "record_kind": "DEMO3_EXPECTED_COUNTS_POST_CRITERIA",
        "schema_version": "1",
        "statement": POST_CRITERIA_STATEMENT,
        "design_record": {"path": g.DESIGN_RECORD_RELATIVE_PATH, "sha256": design_record_sha256},
        "design_ruling_record": {
            "path": DESIGN_RULING_RELATIVE_PATH,
            "sha256": design_ruling_record_sha256,
            "ruling_commit": design_ruling_record["checkpoint"]["ruling_commit"],
        },
        "criteria_record": {
            "path": CRITERIA_RECORD_RELATIVE_PATH,
            "sha256": criteria_record_sha256,
            "ruling_commit": criteria_record["checkpoint"]["ruling_commit"],
        },
        "phase_34_counts": {
            "path": PHASE_34_COUNTS_RELATIVE_PATH,
            "sha256": phase_34_counts_sha256,
        },
        "applicability_basis": {
            "ems_pin": r.CONFIRMED_EMS_PIN,
            "authority_path": AUTHORITY_PATH,
            "authority_blob": authority_blob,
            "resolver": RESOLVER,
        },
        "transform": {"function": TRANSFORM_FUNCTION, "statement": TRANSFORM_STATEMENT},
        "controls": derived["controls"],
        "control_total": derived["control_total"],
        "fixture_evaluable_count": derived["fixture_evaluable_count"],
        "fixture_evaluable_complement": derived["fixture_evaluable_complement"],
        "live_reachable_count": derived["live_reachable_count"],
        "live_reachable_complement": derived["live_reachable_complement"],
        "fixture_evaluable_reason_counts": _reason_list(derived["fixture_evaluable_reason_counts"]),
        "live_reachable_reason_counts": _reason_list(derived["live_reachable_reason_counts"]),
        "open_items": [
            {"item_id": item, "control_id": _control_of(item)}
            for item in criteria_record["open_items"]
        ],
    }


def _sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def build_inputs() -> dict:
    """The committed and real inputs `build_post_criteria_counts` needs, read from this tree."""
    ruling_bytes = DESIGN_RULING_PATH.read_bytes()
    criteria_bytes = CRITERIA_RECORD_PATH.read_bytes()
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    documents = m.ems_documents_at_pin(ems_root=m.EMS_ROOT)
    return {
        "design_record": g.load_design_record(),
        "design_record_sha256": g.FROZEN_DESIGN_RECORD_SHA256,
        "design_ruling_record": json.loads(ruling_bytes),
        "design_ruling_record_sha256": _sha256(ruling_bytes),
        "criteria_record": json.loads(criteria_bytes),
        "criteria_record_sha256": _sha256(criteria_bytes),
        "applicability_records": g34.real_applicability_records(profile),
        "authority_blob": documents[AUTHORITY_PATH][0],
        "phase_34_counts_sha256": _sha256(
            (REPO_ROOT / PHASE_34_COUNTS_RELATIVE_PATH).read_bytes()
        ),
    }


# ---------------------------------------------------------------------------------------------
# Closed schema
# ---------------------------------------------------------------------------------------------


def _object(properties: dict) -> dict:
    return {
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def _blocking_reasons(forks: tuple[str, ...]) -> set[str]:
    found = set(g.ev.CRITERION_CODES) - {g.ev.RECORDED_REASON}
    found |= set(g.ev.RECORDED_REASONS.values())
    for fork in forks:
        found.add("FORK_NOT_RULED_" + fork)
        for value in d.ADMITTED_VALUES[fork]:
            if value not in d.ENABLING_VALUES[fork]:
                found.add(d._BLOCKING_REASON[value])
    return found


REASON_VOCABULARY: Final[dict[str, tuple[str, ...]]] = {
    "fixture_evaluable": tuple(
        sorted({d.FIXTURE_EVALUABLE_REASON} | _blocking_reasons(d.GATING_FORKS))
    ),
    "live_reachable": tuple(
        sorted(
            {d.LIVE_REACHABLE_REASON, d.APPLICABILITY_CODE_ABSENT}
            | set(r.RESOLUTION_CODES)
            | _blocking_reasons(d.LIVE_GATING_FORKS)
        )
    ),
}
_TRUE_REASON: Final[dict[str, str]] = {
    "fixture_evaluable": d.FIXTURE_EVALUABLE_REASON,
    "live_reachable": d.LIVE_REACHABLE_REASON,
}


def _state_schema(state: str) -> dict:
    schema = _object(
        {
            "reason": {"enum": sorted(REASON_VOCABULARY[state]), "type": "string"},
            "value": {"type": "boolean"},
        }
    )
    true_reason = _TRUE_REASON[state]
    schema["if"] = {"properties": {"value": {"const": True}}, "required": ["value"]}
    schema["then"] = {"properties": {"reason": {"const": true_reason}}}
    schema["else"] = {"properties": {"reason": {"not": {"const": true_reason}}}}
    return schema


def _reason_counts_schema(state: str) -> dict:
    return {
        "items": _object(
            {
                "count": {"maximum": 21, "minimum": 0, "type": "integer"},
                "reason": {"enum": sorted(REASON_VOCABULARY[state]), "type": "string"},
            }
        ),
        "type": "array",
    }


def _counts_coupling(state: str) -> dict:
    holds = {
        "properties": {
            state: {
                "properties": {"value": {"const": True}},
                "required": ["value"],
            }
        },
        "required": [state],
    }
    alternatives = [
        {
            "properties": {
                "controls": {"contains": holds, "maxContains": k, "minContains": k},
                state + "_complement": {"const": 21 - k},
                state + "_count": {"const": k},
            },
            "required": ["controls", state + "_complement", state + "_count"],
        }
        for k in range(22)
    ]
    return {"anyOf": alternatives}


def build_post_criteria_schema(record: dict) -> dict:
    commit = {"pattern": r"^[0-9a-f]{40}$", "type": "string"}
    digest = {"pattern": r"^[0-9a-f]{64}$", "type": "string"}
    count = {"maximum": 21, "minimum": 0, "type": "integer"}
    del record
    design_ids = [row["control_id"] for row in g.load_design_record()["rows"]]
    open_controls = sorted({""} | set(design_ids))

    def _path(value: str) -> dict:
        return {"const": value, "type": "string"}

    properties = {
        "applicability_basis": _object(
            {
                "authority_blob": commit,
                "authority_path": _path(AUTHORITY_PATH),
                "ems_pin": commit,
                "resolver": _path(RESOLVER),
            }
        ),
        "control_total": {"const": 21, "type": "integer"},
        "controls": {
            "items": _object(
                {
                    "control_id": {"pattern": r"^EMS-CTRL-[0-9]{3}$", "type": "string"},
                    "fixture_evaluable": _state_schema("fixture_evaluable"),
                    "live_reachable": _state_schema("live_reachable"),
                }
            ),
            "allOf": [
                {
                    "prefixItems": [
                        {"properties": {"control_id": {"const": cid}}} for cid in design_ids
                    ]
                }
            ],
            "maxItems": 21,
            "minItems": 21,
            "type": "array",
        },
        "criteria_record": _object(
            {
                "path": _path(CRITERIA_RECORD_RELATIVE_PATH),
                "ruling_commit": commit,
                "sha256": digest,
            }
        ),
        "design_record": _object(
            {"path": _path(g.DESIGN_RECORD_RELATIVE_PATH), "sha256": digest}
        ),
        "design_ruling_record": _object(
            {
                "path": _path(DESIGN_RULING_RELATIVE_PATH),
                "ruling_commit": commit,
                "sha256": digest,
            }
        ),
        "fixture_evaluable_complement": count,
        "fixture_evaluable_count": count,
        "fixture_evaluable_reason_counts": _reason_counts_schema("fixture_evaluable"),
        "live_reachable_complement": count,
        "live_reachable_count": count,
        "live_reachable_reason_counts": _reason_counts_schema("live_reachable"),
        "open_items": {
            "items": _object(
                {
                    "control_id": {"enum": open_controls, "type": "string"},
                    "item_id": {"enum": sorted(g.ITEM_IDS), "type": "string"},
                }
            ),
            "maxItems": len(g.ITEM_IDS),
            "type": "array",
            "uniqueItems": True,
        },
        "phase_34_counts": _object(
            {
                "path": _path(PHASE_34_COUNTS_RELATIVE_PATH),
                "sha256": {"const": PHASE_34_COUNTS_SHA256, "type": "string"},
            }
        ),
        "record_kind": _path("DEMO3_EXPECTED_COUNTS_POST_CRITERIA"),
        "schema_version": _path("1"),
        "statement": _path(POST_CRITERIA_STATEMENT),
        "transform": _object(
            {"function": _path(TRANSFORM_FUNCTION), "statement": _path(TRANSFORM_STATEMENT)}
        ),
    }
    schema = _object(properties)
    schema["allOf"] = [_counts_coupling("fixture_evaluable"), _counts_coupling("live_reachable")]
    schema["$id"] = SCHEMA_ID
    schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    return schema


# ---------------------------------------------------------------------------------------------
# Rendered view
# ---------------------------------------------------------------------------------------------


def _yes_no(value: bool) -> str:
    return "true" if value else "false"


def _table(header: tuple[str, ...], rows: list[list[str]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return lines


def render_post_criteria_markdown(record: dict) -> str:
    """The `.md` view: the only renderer, a function of `record` alone."""
    lines = ["# DEMO-3 Expected Counts After The Criteria Ruling", "", record["statement"], ""]
    lines.extend(["## Bound inputs", ""])
    lines.append("- design record: " + record["design_record"]["sha256"])
    lines.append("- design ruling record: " + record["design_ruling_record"]["sha256"])
    lines.append("- design ruling commit: " + record["design_ruling_record"]["ruling_commit"])
    lines.append("- criteria record: " + record["criteria_record"]["sha256"])
    lines.append("- criteria ruling commit: " + record["criteria_record"]["ruling_commit"])
    lines.append("- Phase 34 counts record: " + record["phase_34_counts"]["sha256"])
    basis = record["applicability_basis"]
    lines.append("- EMS pin: " + basis["ems_pin"])
    lines.append("- authority blob: " + basis["authority_blob"])
    lines.extend(["", "## Transform", "", record["transform"]["statement"]])
    lines.extend(["", "## Counts", ""])
    total = str(record["control_total"])
    for state in ("fixture_evaluable", "live_reachable"):
        lines.append(
            "- "
            + state
            + ": "
            + str(record[state + "_count"])
            + " of "
            + total
            + " (complement "
            + str(record[state + "_complement"])
            + ")"
        )
    lines.extend(["", "## Per control", ""])
    lines.extend(
        _table(
            ("control", "fixture_evaluable", "reason", "live_reachable", "reason"),
            [
                [
                    c["control_id"],
                    _yes_no(c["fixture_evaluable"]["value"]),
                    c["fixture_evaluable"]["reason"],
                    _yes_no(c["live_reachable"]["value"]),
                    c["live_reachable"]["reason"],
                ]
                for c in record["controls"]
            ],
        )
    )
    for title, key in (
        ("Fixture-evaluable reason counts", "fixture_evaluable_reason_counts"),
        ("Live-reachable reason counts", "live_reachable_reason_counts"),
    ):
        lines.extend(["", "## " + title, ""])
        lines.extend(
            _table(("reason", "count"), [[e["reason"], str(e["count"])] for e in record[key]])
        )
    lines.extend(["", "## Open items", ""])
    if record["open_items"]:
        lines.extend(
            _table(
                ("item", "control"),
                [[e["item_id"], e["control_id"] or "none"] for e in record["open_items"]],
            )
        )
    else:
        lines.append("none")
    lines.extend(["", COMPARE_LINE])
    return "\n".join(lines) + "\n"


def markdown_problems(view_text: str, record: dict) -> list[str]:
    """`[]` when `view_text` is exactly the renderer's output; else the first differing line."""
    expected = render_post_criteria_markdown(record)
    if view_text == expected:
        return []
    want_lines, got_lines = expected.split("\n"), view_text.split("\n")
    for index in range(max(len(want_lines), len(got_lines))):
        want = want_lines[index] if index < len(want_lines) else None
        got = got_lines[index] if index < len(got_lines) else None
        if want != got:
            return ["line " + str(index + 1) + ": expected " + repr(want) + ", got " + repr(got)]
    return []


def write_outputs() -> None:
    """Write the record, its schema and its view as LF-only UTF-8 bytes (S6)."""
    record = build_post_criteria_counts(**build_inputs())
    g.write_lf(RECORD_PATH, checks.canonical_text(record))
    g.write_lf(SCHEMA_PATH, checks.canonical_text(build_post_criteria_schema(record)))
    g.write_lf(VIEW_PATH, render_post_criteria_markdown(record))
