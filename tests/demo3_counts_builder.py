"""Expected-counts builder (34-08): not a test file.

Pre-registers the two counts after the DESIGN-03 ruling and before Phase 36. Every figure comes
from one call to `derive` over the frozen design record, the ruling record's ruling and the real
applicability records at the confirmed EMS pin; none is typed (D34-14..D34-16, D34-20).

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_outputs>
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import demo3_design_gate as g
import demo3_field_measurement as m
import demo3_schema_checks as checks

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo3_support_derivation as d

REPO_ROOT: Final[Path] = g.REPO_ROOT
RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS.json"
SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS.schema.json"
VIEW_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS.md"
RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS.json"
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS.schema.json"
VIEW_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS.md"
RULING_RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/DESIGN_RULING_RECORD.json"
AUTHORITY_PATH: Final[str] = "registry/archive_assessment_applicability_authority.json"
RESOLVER: Final[str] = "resolve_control_applicability"
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/expected_counts.schema.json"

COUNTS_STATEMENT: Final[str] = (
    "These figures are an expectation pre-registered before Phase 36, computed by the derivation "
    "from the frozen design record, the ruling record and real EMS applicability at the "
    "confirmed pin. They are not a measurement."
)

BLOCKED_DOWNSTREAM: Final[dict[str, str]] = {
    "SEAM": (
        "Phase 36 builds no test-only applicability seam, and EVAL-03 records the seam absent, "
        "until this is ruled."
    ),
    "CRITERIA_SOURCE": (
        "Phase 36 evaluators compare against no criterion until the criteria source is ruled."
    ),
    "NO_CRITERION_OUTCOME": (
        "Phase 36 fixes no outcome for a control with no admitted criterion until this is ruled."
    ),
    "VOCABULARY": (
        "Phase 36 evaluators and the Phase 37 package schema fix no outcome vocabulary until "
        "this is ruled."
    ),
    "PRESENCE_ONLY": (
        "Presence-only controls are not counted, and Phase 36 gives them no outcome beyond their "
        "recorded reason, until this is ruled."
    ),
    "EMS_ACQUISITION": "Phase 35 builds no EMS-class seam form (ACQ-04) until this is ruled.",
    "CTRL_033": (
        "Phase 36 builds no EMS-CTRL-033 evaluator beyond its recorded reason until this is ruled."
    ),
}


class RulingRecordAbsentError(ValueError):
    """The ruling record is absent or is not bound to the frozen design record."""


def _reason_list(counts: dict[str, int]) -> list[dict]:
    return [{"reason": reason, "count": counts[reason]} for reason in sorted(counts)]


def build_expected_counts(
    *,
    design_record: dict,
    design_record_sha256: str,
    ruling_record: dict | None,
    ruling_record_sha256: str,
    applicability_records: list[dict],
    authority_blob: str,
) -> dict:
    if ruling_record is None:
        raise RulingRecordAbsentError("no ruling record: the counts are not pre-registered")
    if ruling_record["design_record"]["sha256"] != design_record_sha256:
        raise RulingRecordAbsentError("the ruling record is bound to a different design record")
    rows = design_record["rows"]
    ruling = ruling_record["ruling"]
    derived = d.derive(rows, ruling, applicability_records)
    consequences = {
        entry["fork_id"]: entry for entry in d.fork_consequences(rows, applicability_records)
    }

    def _moves(fork: str) -> bool:
        return not g.moves_no_count(consequences[fork])

    return {
        "record_kind": "DEMO3_EXPECTED_COUNTS",
        "schema_version": "1",
        "statement": COUNTS_STATEMENT,
        "design_record": {"path": g.DESIGN_RECORD_RELATIVE_PATH, "sha256": design_record_sha256},
        "ruling_record": {
            "path": RULING_RECORD_RELATIVE_PATH,
            "sha256": ruling_record_sha256,
            "ruling_commit": ruling_record["checkpoint"]["ruling_commit"],
        },
        "applicability_basis": {
            "ems_pin": r.CONFIRMED_EMS_PIN,
            "authority_path": AUTHORITY_PATH,
            "authority_blob": authority_blob,
            "resolver": RESOLVER,
        },
        "defined_terms": design_record["defined_terms"],
        "controls": derived["controls"],
        "control_total": derived["control_total"],
        "fixture_evaluable_count": derived["fixture_evaluable_count"],
        "fixture_evaluable_complement": derived["fixture_evaluable_complement"],
        "live_reachable_count": derived["live_reachable_count"],
        "live_reachable_complement": derived["live_reachable_complement"],
        "fixture_evaluable_reason_counts": _reason_list(derived["fixture_evaluable_reason_counts"]),
        "live_reachable_reason_counts": _reason_list(derived["live_reachable_reason_counts"]),
        "ruled_forks": [
            {"fork_id": fork, "fork_value": ruling[fork], "moves_counts": _moves(fork)}
            for fork in d.FORK_IDS
            if ruling[fork] != d.NOT_RULED
        ],
        "open_forks": [
            {
                "fork_id": fork,
                "blocked_work": BLOCKED_DOWNSTREAM[fork],
                "moves_counts": _moves(fork),
            }
            for fork in d.FORK_IDS
            if ruling[fork] == d.NOT_RULED
        ],
    }


def build_inputs() -> dict:
    """The committed and real inputs `build_expected_counts` needs, read from this tree."""
    import json

    ruling_bytes = RULING_PATH.read_bytes()
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    documents = m.ems_documents_at_pin(ems_root=m.EMS_ROOT)
    return {
        "design_record": g.load_design_record(),
        "design_record_sha256": g.FROZEN_DESIGN_RECORD_SHA256,
        "ruling_record": json.loads(ruling_bytes),
        "ruling_record_sha256": _sha256(ruling_bytes),
        "applicability_records": g.real_applicability_records(profile),
        "authority_blob": documents[AUTHORITY_PATH][0],
    }


RULING_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "DESIGN_RULING_RECORD.json"


def _sha256(raw: bytes) -> str:
    import hashlib

    return hashlib.sha256(raw).hexdigest()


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


def _state_schema(reasons: list[str]) -> dict:
    return _object(
        {"reason": {"enum": sorted(reasons), "type": "string"}, "value": {"type": "boolean"}}
    )


def _reason_counts_schema(reasons: list[str]) -> dict:
    return {
        "items": _object(
            {
                "count": {"maximum": 21, "minimum": 0, "type": "integer"},
                "reason": {"enum": sorted(reasons), "type": "string"},
            }
        ),
        "type": "array",
    }


def build_counts_schema(record: dict) -> dict:
    commit, digest = {"pattern": r"^[0-9a-f]{40}$", "type": "string"}, {
        "pattern": r"^[0-9a-f]{64}$",
        "type": "string",
    }
    count = {"maximum": 21, "minimum": 0, "type": "integer"}
    fixture_reasons = sorted({c["fixture_evaluable"]["reason"] for c in record["controls"]})
    live_reasons = sorted({c["live_reachable"]["reason"] for c in record["controls"]})
    fork_enum = {"enum": list(d.FORK_IDS), "type": "string"}
    ruled_values = sorted({v for fork in d.FORK_IDS for v in d.ADMITTED_VALUES[fork]})
    properties = {
        "applicability_basis": _object(
            {
                "authority_blob": commit,
                "authority_path": {"const": AUTHORITY_PATH, "type": "string"},
                "ems_pin": commit,
                "resolver": {"const": RESOLVER, "type": "string"},
            }
        ),
        "control_total": {"const": 21, "type": "integer"},
        "controls": {
            "items": _object(
                {
                    "control_id": {"pattern": r"^EMS-CTRL-[0-9]{3}$", "type": "string"},
                    "fixture_evaluable": _state_schema(fixture_reasons),
                    "live_reachable": _state_schema(live_reasons),
                }
            ),
            "maxItems": 21,
            "minItems": 21,
            "type": "array",
        },
        "defined_terms": _object(
            {
                "fixture_evaluable": {"const": d.FIXTURE_EVALUABLE_DEFINITION, "type": "string"},
                "live_reachable": {"const": d.LIVE_REACHABLE_DEFINITION, "type": "string"},
            }
        ),
        "design_record": _object(
            {
                "path": {"const": g.DESIGN_RECORD_RELATIVE_PATH, "type": "string"},
                "sha256": digest,
            }
        ),
        "fixture_evaluable_complement": count,
        "fixture_evaluable_count": count,
        "fixture_evaluable_reason_counts": _reason_counts_schema(fixture_reasons),
        "live_reachable_complement": count,
        "live_reachable_count": count,
        "live_reachable_reason_counts": _reason_counts_schema(live_reasons),
        "open_forks": {
            "items": _object(
                {
                    "blocked_work": {"enum": sorted(BLOCKED_DOWNSTREAM.values()), "type": "string"},
                    "fork_id": fork_enum,
                    "moves_counts": {"type": "boolean"},
                }
            ),
            "maxItems": len(d.FORK_IDS),
            "type": "array",
            "uniqueItems": True,
        },
        "record_kind": {"const": "DEMO3_EXPECTED_COUNTS", "type": "string"},
        "ruled_forks": {
            "items": _object(
                {
                    "fork_id": fork_enum,
                    "fork_value": {"enum": ruled_values, "type": "string"},
                    "moves_counts": {"type": "boolean"},
                }
            ),
            "maxItems": len(d.FORK_IDS),
            "type": "array",
            "uniqueItems": True,
        },
        "ruling_record": _object(
            {
                "path": {"const": RULING_RECORD_RELATIVE_PATH, "type": "string"},
                "ruling_commit": commit,
                "sha256": digest,
            }
        ),
        "schema_version": {"const": "1", "type": "string"},
        "statement": {"const": COUNTS_STATEMENT, "type": "string"},
    }
    schema = _object(properties)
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


def render_expected_counts_markdown(record: dict) -> str:
    """The `.md` view: the only renderer, a function of `record` alone."""
    ruling = record["ruling_record"]
    lines = ["# DEMO-3 Expected Counts", "", record["statement"], ""]
    lines.extend(["## Bound inputs", ""])
    lines.append("- design record: " + record["design_record"]["sha256"])
    lines.append("- ruling record: " + ruling["sha256"])
    lines.append("- ruling commit: " + ruling["ruling_commit"])
    basis = record["applicability_basis"]
    lines.append("- EMS pin: " + basis["ems_pin"])
    lines.append("- authority blob: " + basis["authority_blob"])
    lines.extend(["", "## Counts", ""])
    total = str(record["control_total"])
    lines.append(
        "- fixture_evaluable: "
        + str(record["fixture_evaluable_count"])
        + " of "
        + total
        + " (complement "
        + str(record["fixture_evaluable_complement"])
        + ")"
    )
    lines.append(
        "- live_reachable: "
        + str(record["live_reachable_count"])
        + " of "
        + total
        + " (complement "
        + str(record["live_reachable_complement"])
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
    lines.extend(["", "## Ruled forks", ""])
    lines.extend(
        _table(
            ("fork", "value", "moves a count"),
            [
                [e["fork_id"], e["fork_value"], _yes_no(e["moves_counts"])]
                for e in record["ruled_forks"]
            ],
        )
    )
    lines.extend(
        [
            "",
            (
                "A fork whose entry reads false governs Phase 35 or Phase 36 work and changes "
                "neither count in this phase."
            ),
            "",
            "## Open forks",
            "",
        ]
    )
    if record["open_forks"]:
        lines.extend(
            _table(
                ("fork", "work it blocks", "moves a count"),
                [
                    [e["fork_id"], e["blocked_work"], _yes_no(e["moves_counts"])]
                    for e in record["open_forks"]
                ],
            )
        )
    else:
        lines.append("none")
    return "\n".join(lines) + "\n"


def markdown_problems(view_text: str, record: dict) -> list[str]:
    """`[]` when `view_text` is exactly the renderer's output; else the first differing line."""
    expected = render_expected_counts_markdown(record)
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
    record = build_expected_counts(**build_inputs())
    g.write_lf(RECORD_PATH, checks.canonical_text(record))
    g.write_lf(SCHEMA_PATH, checks.canonical_text(build_counts_schema(record)))
    g.write_lf(VIEW_PATH, render_expected_counts_markdown(record))
