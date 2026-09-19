"""PROFILE-01/02: the pure core of the Phase 23 supported-control derivation.

Scope (23-CONTEXT.md D23-01..D23-14; every one an agent decision made under `--auto`, not a
developer ruling):

- A per-control map of the ten spec section 7 conditions. Conditions 1, 3, 4, 5, 6 and 7-10 come
  from DEMO-0's own pure `_evaluate_*` functions, imported unchanged and called over an
  already-read sources mapping (D23-06). Condition 2 comes only from the Phase 22 resolver record
  the caller supplies (D23-02); DEMO-0's own condition-2 function and its all-ten wrapper are never
  called from here.
- One owner per non-DEMONSTRATED cell, from a closed three-member vocabulary (D23-05, D23-07).
- Six pre-registered membership rules, each a mechanical predicate over one map row (D23-08). This
  module is committed before any real-data computation; which controls a rule admits at the pin is
  measured later, never chosen here, and no count is fixed in advance.
- Candidate controls in the C2 `profiled_control` shape with `control_version` omitted, and the
  controls digest that omits `control_version` (D23-10..D23-14).

The module is pure: it performs no file, git, process or network access. Reading the pin is plan
23-02's job, and the sources mapping handed to `condition_map_from_sources` is already read.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_conditions.py
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import Final

from hayes_verify import demo0_control_support_matrix as d0
from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts

# ---------------------------------------------------------------------------------------------
# Owners (D23-05, D23-07)
# ---------------------------------------------------------------------------------------------

EMS_AUTHORITY: Final[str] = "EMS_AUTHORITY"
HAYES_BUILD: Final[str] = "HAYES_BUILD"
TARGET_GATE: Final[str] = "TARGET_GATE"
CONDITION_OWNERS: Final[tuple[str, ...]] = (EMS_AUTHORITY, HAYES_BUILD, TARGET_GATE)

# Conditions 1-3 are EMS authority, 6 is the Phase 27 target gate, the rest are Hayes build work.
OWNER_BY_CONDITION: Final[dict[str, str]] = {
    key: (
        EMS_AUTHORITY
        if key in ("1", "2", "3")
        else TARGET_GATE
        if key == "6"
        else HAYES_BUILD
    )
    for key in d0.CONDITION_KEYS
}


class ProfileConditionError(ValueError):
    """An unknown condition key, status or rule id, a missing or repeated resolver record, or an
    unknown evidence-authority text. Never defaulted."""


# The closed set of reasons each condition can carry when it is not DEMONSTRATED. Conditions 1 and
# 3-10 are built from DEMO-0's own imported constants, never retyped strings; condition 2 is every
# Phase 22 resolver code except the two resolving ones. A reason outside its condition's set never
# reaches an owner: `owner_for` raises (`::test_the_owner_reason_closure_is_load_bearing`).
KNOWN_NON_DEMONSTRATED_REASONS: Final[dict[str, frozenset[str]]] = {
    # `_evaluate_identity_condition`
    "1": frozenset(
        {d0.IDENTITY_SOURCE_NOT_ADMITTED, d0.IDENTITY_NAME_ABSENT, d0.IDENTITY_NAME_MISMATCH}
    ),
    # the Phase 22 resolver's `RESOLUTION_CODES`, less the two resolving members (D23-02)
    "2": frozenset(resolution.RESOLUTION_CODES)
    - {resolution.RESOLVED_NOT_APPLICABLE, resolution.RESOLVED_APPLICABLE},
    # `_evaluate_evidence_condition`
    "3": frozenset(
        {
            d0.EVIDENCE_AUTHORITY_SOURCE_NOT_ADMITTED,
            d0.EVIDENCE_AUTHORITY_ABSENT,
            d0.EVIDENCE_AUTHORITY_SOURCES_DISAGREE,
        }
    ),
    # `_evaluate_route_condition`
    "4": frozenset(
        {
            d0.ROUTE_FAMILY_UNKNOWN,
            d0.ROUTE_NO_ADMITTED_RULES_FILE,
            d0.ROUTE_NO_RULES_ENTRY,
            d0.ROUTE_RULES_ENTRY_UNSUPPORTED,
            d0.ROUTE_RULES_ENTRY_INCOMPLETE,
        }
    ),
    # `_evaluate_evaluator_condition`
    "5": frozenset(
        {
            d0.REGISTRY_SOURCE_NOT_ADMITTED,
            d0.REGISTRY_SOURCE_MALFORMED,
            d0.REGISTRY_ROW_ABSENT,
            d0.REGISTRY_DECLARES_UNSUPPORTED,
            d0.REGISTRY_ROW_NOT_IMPLEMENTED,
            d0.REGISTRY_HEADER_CONTRADICTS_ROWS,
            d0.EVALUATOR_CODE_NOT_ADMITTED,
            d0.EVALUATOR_FAMILY_MODULE_ABSENT,
        }
    ),
    # `_evaluate_target_technology_condition`
    "6": frozenset({d0.TARGET_CLASS_UNDEFINED}),
    # `_evaluate_test_evidence_condition`, conditions 7-10
    "7": frozenset({d0.NO_ADMITTED_NAMED_TEST}),
    "8": frozenset({d0.NO_ADMITTED_NAMED_TEST}),
    "9": frozenset({d0.NO_ADMITTED_NAMED_TEST}),
    "10": frozenset({d0.NO_ADMITTED_NAMED_TEST}),
}


def _reason_known(condition_key: str, reason: str) -> bool:
    """Whether `reason` is in the closed non-DEMONSTRATED set of `condition_key`."""
    return reason in KNOWN_NON_DEMONSTRATED_REASONS.get(condition_key, frozenset())


def owner_for(condition_key: str, status: str, reason_codes: Sequence[str]) -> str | None:
    """The one owner of a condition cell: `None` when it is DEMONSTRATED, otherwise the owner the
    condition key names. An unknown key or status, a non-DEMONSTRATED cell with no reason, or a
    reason outside the condition's closed set raises rather than defaulting."""
    if condition_key not in OWNER_BY_CONDITION:
        raise ProfileConditionError(f"unknown condition key: {condition_key!r}")
    if status not in d0.CONDITION_STATUSES:
        raise ProfileConditionError(f"unknown condition status: {status!r}")
    if status == d0.DEMONSTRATED:
        return None
    if not reason_codes:
        raise ProfileConditionError(f"condition {condition_key} is {status} with no reason")
    for reason in reason_codes:
        if not _reason_known(condition_key, reason):
            raise ProfileConditionError(
                f"unknown reason {reason!r} for condition {condition_key} ({status})"
            )
    return OWNER_BY_CONDITION[condition_key]


# ---------------------------------------------------------------------------------------------
# The condition map (D23-02, D23-06)
# ---------------------------------------------------------------------------------------------


def _resolver_record_for(control_id: str, resolver_records: Iterable[Mapping]) -> Mapping:
    matches = [record for record in resolver_records if record.get("control_id") == control_id]
    if len(matches) != 1:
        raise ProfileConditionError(
            f"expected exactly one resolver record for {control_id}, found {len(matches)}"
        )
    return matches[0]


def _condition_two(record: Mapping) -> dict:
    status = (
        d0.NOT_DEMONSTRATED
        if record["applicability"] == resolution.APPLICABILITY_UNRESOLVED
        else d0.DEMONSTRATED
    )
    evidence = [
        f"{citation['ems_commit']}:{citation['path']}:{citation['blob']}"
        for citation in record["applicability_rule_citations"]
    ]
    return {"status": status, "reason_codes": [record["code"]], "evidence": evidence}


def _with_owner(condition_key: str, evaluated: Mapping) -> dict:
    reason_codes = list(evaluated["reason_codes"])
    return {
        "status": evaluated["status"],
        "reason_codes": reason_codes,
        "evidence": list(evaluated["evidence"]),
        "owner": owner_for(condition_key, evaluated["status"], reason_codes),
    }


def condition_map_from_sources(
    *,
    control_ids: Sequence[str],
    sources: Mapping,
    resolver_records: Iterable[Mapping],
) -> tuple[dict, ...]:
    """One row per id, in the order given: `{"control_id", "ems_evidence_authority",
    "conditions"}`, where `conditions` maps `"1"`..`"10"` to `{"status", "reason_codes",
    "evidence", "owner"}`. Pure over an already-read sources mapping."""
    records = tuple(resolver_records)
    catalog_parsed = sources["ems_sources"][d0.PUBLISHED_EMS_SOURCE_PATHS[0]]["parsed"]
    rows: list[dict] = []
    for control_id in control_ids:
        entry = d0._entry_for(catalog_parsed, control_id)
        ems_evidence_authority = (
            entry.get("evidence_authority") if isinstance(entry, dict) else None
        )
        evaluated: dict[str, Mapping] = {
            "1": d0._evaluate_identity_condition(control_id, sources),
            "2": _condition_two(_resolver_record_for(control_id, records)),
            "3": d0._evaluate_evidence_condition(control_id, sources),
            "4": d0._evaluate_route_condition(control_id, sources),
            "5": d0._evaluate_evaluator_condition(control_id, sources),
            "6": d0._evaluate_target_technology_condition(control_id, sources),
        }
        for key in ("7", "8", "9", "10"):
            evaluated[key] = d0._evaluate_test_evidence_condition(key, control_id, sources)
        rows.append(
            {
                "control_id": control_id,
                "ems_evidence_authority": ems_evidence_authority,
                "conditions": {
                    key: _with_owner(key, evaluated[key]) for key in d0.CONDITION_KEYS
                },
            }
        )
    return tuple(rows)


# ---------------------------------------------------------------------------------------------
# The six membership rules (D23-08)
# ---------------------------------------------------------------------------------------------

MEMBERSHIP_RULES: Final[tuple[str, ...]] = ("R0", "R1", "R2", "R2P", "R3", "R4")

MEMBERSHIP_RULE_TEXT: Final[dict[str, str]] = {
    "R0": "all ten conditions are DEMONSTRATED",
    "R1": (
        "no condition is FAILED, and every NOT_DEMONSTRATED condition has exactly one owner in "
        "`CONDITION_OWNERS`"
    ),
    "R2": (
        "R1, and the catalog `evidence_authority` text is `Repository evidence` or "
        "`Platform evidence` (the kinds ACQUIRE-01 and ACQUIRE-02 name)"
    ),
    "R2P": "R1, and the catalog `evidence_authority` text is `Repository evidence`",
    "R3": (
        "every FAILED condition is condition 5, and every NOT_DEMONSTRATED condition has exactly "
        "one owner"
    ),
    "R4": "no NOT_DEMONSTRATED or FAILED condition is owned by EMS_AUTHORITY",
}

ACQUISITION_SCOPE_EVIDENCE_AUTHORITIES: Final[dict[str, frozenset[str]]] = {
    "R2": frozenset({"Repository evidence", "Platform evidence"}),
    "R2P": frozenset({"Repository evidence"}),
}


def _cells(row: Mapping) -> list[tuple[str, Mapping]]:
    return [(key, row["conditions"][key]) for key in d0.CONDITION_KEYS]


def _all_demonstrated(row: Mapping) -> bool:
    return all(cell["status"] == d0.DEMONSTRATED for _, cell in _cells(row))


def _not_demonstrated_owned(row: Mapping) -> bool:
    return all(
        cell["owner"] in CONDITION_OWNERS
        for _, cell in _cells(row)
        if cell["status"] == d0.NOT_DEMONSTRATED
    )


def _no_failed(row: Mapping) -> bool:
    return all(cell["status"] != d0.FAILED for _, cell in _cells(row))


def _rule_one(row: Mapping) -> bool:
    return _no_failed(row) and _not_demonstrated_owned(row)


def _rule_three(row: Mapping) -> bool:
    failed_only_five = all(
        key == "5" for key, cell in _cells(row) if cell["status"] == d0.FAILED
    )
    return failed_only_five and _not_demonstrated_owned(row)


def _rule_four(row: Mapping) -> bool:
    return all(
        cell["owner"] != EMS_AUTHORITY
        for _, cell in _cells(row)
        if cell["status"] in (d0.NOT_DEMONSTRATED, d0.FAILED)
    )


def _admits(rule: str, row: Mapping) -> bool:
    if rule == "R0":
        return _all_demonstrated(row)
    if rule == "R1":
        return _rule_one(row)
    if rule in ACQUISITION_SCOPE_EVIDENCE_AUTHORITIES:
        return (
            _rule_one(row)
            and row["ems_evidence_authority"] in ACQUISITION_SCOPE_EVIDENCE_AUTHORITIES[rule]
        )
    if rule == "R3":
        return _rule_three(row)
    if rule == "R4":
        return _rule_four(row)
    raise ProfileConditionError(f"unknown membership rule: {rule!r}")


def _check_rule(rule: str) -> None:
    if rule not in MEMBERSHIP_RULES:
        raise ProfileConditionError(f"unknown membership rule: {rule!r}")


def candidate_control_ids(condition_map: Sequence[Mapping], *, rule: str) -> tuple[str, ...]:
    """The sorted ids of the rows `rule` admits. The predicate reads only the row."""
    _check_rule(rule)
    return tuple(sorted(row["control_id"] for row in condition_map if _admits(rule, row)))


def excluded_controls(condition_map: Sequence[Mapping], *, rule: str) -> tuple[dict, ...]:
    """Every row `rule` does not admit, in id order, naming every non-DEMONSTRATED condition with
    its status and owner in declared condition order -- never only the first (D23-08)."""
    admitted = set(candidate_control_ids(condition_map, rule=rule))
    rows = sorted(
        (row for row in condition_map if row["control_id"] not in admitted),
        key=lambda row: row["control_id"],
    )
    return tuple(
        {
            "control_id": row["control_id"],
            "blocking_conditions": [
                {"condition": key, "status": cell["status"], "owner": cell["owner"]}
                for key, cell in _cells(row)
                if cell["status"] != d0.DEMONSTRATED
            ],
        }
        for row in rows
    )


# ---------------------------------------------------------------------------------------------
# Candidate controls and the controls digest (D23-10..D23-14)
# ---------------------------------------------------------------------------------------------

# The six catalog `evidence_authority` texts measured at the pin, each mapped by
# `"EMS_" + text.upper().replace(" ", "_")`, sorted by token (D23-12).
EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT: Final[dict[str, str]] = {
    "Application evidence": "EMS_APPLICATION_EVIDENCE",
    "EMS evidence": "EMS_EMS_EVIDENCE",
    "Organizational evidence": "EMS_ORGANIZATIONAL_EVIDENCE",
    "Platform evidence": "EMS_PLATFORM_EVIDENCE",
    "Repository evidence": "EMS_REPOSITORY_EVIDENCE",
    "Service evidence": "EMS_SERVICE_EVIDENCE",
}


def evidence_source_class_for(text: object) -> str:
    """The evidence-source class a catalog `evidence_authority` text maps to; an unknown text
    raises."""
    if not isinstance(text, str) or text not in EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT:
        raise ProfileConditionError(f"unknown EMS evidence_authority text: {text!r}")
    return EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT[text]


COLLECTOR_ID_PREFIX: Final[str] = "hayes.collector."
EVALUATOR_ID_PREFIX: Final[str] = "hayes.evaluator."
WHEN_AUTHORITY_ABSENT_DEFAULT: Final[str] = "UNSUPPORTED"


def binding_slug(control_id: str) -> str:
    """`EMS-CTRL-009` gives `ems_ctrl_009`."""
    return control_id.lower().replace("-", "_")


def candidate_controls(condition_map: Sequence[Mapping], *, rule: str) -> list[dict]:
    """One candidate control per admitted id, in id order, with exactly six keys and no
    `control_version` (D23-11: filled only after the ruling)."""
    admitted = set(candidate_control_ids(condition_map, rule=rule))
    rows = sorted(
        (row for row in condition_map if row["control_id"] in admitted),
        key=lambda row: row["control_id"],
    )
    return [
        {
            "control_id": row["control_id"],
            "evidence_source_classes": [evidence_source_class_for(row["ems_evidence_authority"])],
            "collector_id": COLLECTOR_ID_PREFIX + binding_slug(row["control_id"]),
            "evaluator_id": EVALUATOR_ID_PREFIX + binding_slug(row["control_id"]),
            "when_authority_absent": WHEN_AUTHORITY_ABSENT_DEFAULT,
            "human_review_triggers": [],
        }
        for row in rows
    ]


def profile_controls_digest(controls: Sequence[Mapping]) -> str:
    """sha256 over the D7 canonical form of `{"controls": [...]}` with every `control_version`
    removed, over the list in the order given."""
    return contracts.document_sha256(
        {
            "controls": [
                {key: value for key, value in control.items() if key != "control_version"}
                for control in controls
            ]
        }
    )
