"""PROFILE-01/02: the pure core of the Phase 23 supported-control derivation.

Scope (23-CONTEXT.md D23-01..D23-14; every one an agent decision made under `--auto`, not a
developer ruling):

- A per-control map of the ten spec section 7 conditions. Conditions 1, 3, 4, 5, 6 and 7-10 come
  from DEMO-0's own pure `_evaluate_*` functions, imported unchanged and called over an
  already-read sources mapping (D23-06). Condition 2 comes only from the Phase 22 resolver record
  the caller supplies (D23-02); DEMO-0's own condition-2 function and its all-ten wrapper are never
  called from here. Condition 2 is derived from a resolver record only when that record's
  applicability is a token the resolver itself declares and, on the resolved tokens, its reason is
  one of the resolver's two resolving codes; anything else refuses rather than reading as the
  authority-present claim DEMONSTRATED makes (CR-02).
- One owner per non-DEMONSTRATED cell, from a closed three-member vocabulary (D23-05, D23-07).
- Six pre-registered membership rules, each a mechanical predicate over one map row (D23-08). This
  module is committed before any real-data computation; which controls a rule admits at the pin is
  measured later, never chosen here, and no count is fixed in advance. Every rule sees only rows
  whose every non-DEMONSTRATED cell carries exactly one owner in `CONDITION_OWNERS`: a row that
  does not is refused at the boundary by `_require_owned_row`, so no rule can admit a control
  carrying a gap nobody is responsible for (WR-05;
  `::test_a_row_whose_blocking_cell_has_no_owner_is_refused_by_every_rule`).
- Candidate controls in the C2 `profiled_control` shape with `control_version` omitted, and the
  controls digest that omits `control_version` (D23-10..D23-14).

The core above is pure: `condition_map_from_sources` and everything after it performs no file,
git, process or network access over an already-read sources mapping.

The pin-bound entry point (plan 23-02) is `condition_map_at_confirmed_pin`:

- D23-01: it takes a required, defaultless `ems_commit` and refuses, before any git read, every
  value but the developer-confirmed pin, `demo1a_applicability_resolution.CONFIRMED_EMS_PIN`
  (imported, never retyped). The first caller of the Phase 22 resolver therefore cannot point it
  at another EMS commit.
- D23-02: condition 2 is read from `resolution.resolve_every_control` at the pin on every call.
- D23-03: EMS facts come only from committed objects at the pin, through the resolver's
  `classify_ems_source_at_pin` and the classifier's AUTH-02 admission; the EMS working tree is
  never read. A fact is rendered only from sources that were admitted, and an unreadable source
  refuses rather than rendering a zero: `ems_facts` requires the catalog, the scope registry and
  the archive admitted before it reads anything, and neither renderer of the D22-07 sentence will
  say that zero classification inputs are needed when the truth is that the archive authority
  could not be read (WR-03).
- D23-04: Hayes facts come only from committed objects at a caller-named Hayes commit (one blob
  walk), so a file on disk that the commit does not carry counts as absent. The module never
  resolves a HEAD itself.
- Every YAML and JSON document is parsed strictly: a repeated mapping key or object member, or a
  non-standard JSON constant, refuses the source (override 29; Phase 22's GC-CR-01 lesson).

Every git read goes through the four-verb `demo1a_git_reader`, reached as `reader.<function>` at
call time. No DEMO-0 loader is called; only DEMO-0's pure evaluators, pure helpers and constants
are referenced.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_conditions.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Final

import yaml

from hayes_verify import demo0_control_support_matrix as d0
from hayes_verify import demo0_source_classifier as classifier
from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader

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


# Condition 2's applicability vocabulary, taken from the Phase 22 resolver's own declarations and
# never retyped here as literals, so the derivation and the resolver cannot drift apart (CR-02).
# `_UNRESOLVED_APPLICABILITIES` is the complement of the two resolved tokens within the resolver's
# declared vocabulary, so a token added there arrives in exactly one of the two sets.
_RESOLVED_APPLICABILITIES: Final[frozenset[str]] = frozenset(
    {resolution.APPLICABLE, resolution.NOT_APPLICABLE}
)
_UNRESOLVED_APPLICABILITIES: Final[frozenset[str]] = (
    frozenset(resolution.EXPECTED_APPLICABILITY_VOCABULARY) - _RESOLVED_APPLICABILITIES
)
# The two reason codes a resolved applicability may carry: the resolver's own resolving codes,
# which are exactly the two `KNOWN_NON_DEMONSTRATED_REASONS["2"]` removes above.
_RESOLVING_REASON_CODES: Final[frozenset[str]] = frozenset(
    {resolution.RESOLVED_APPLICABLE, resolution.RESOLVED_NOT_APPLICABLE}
)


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


def _applicability_recognised(applicability: object) -> bool:
    """Whether a resolver record's applicability is one of the tokens the Phase 22 resolver itself
    declares in `EXPECTED_APPLICABILITY_VOCABULARY`. A module attribute, looked up through this
    module's globals at call time, so rebinding it is observed
    (`::test_the_condition_two_vocabulary_check_is_load_bearing`)."""
    return applicability in resolution.EXPECTED_APPLICABILITY_VOCABULARY


def _condition_two(record: Mapping) -> dict:
    # Condition 2 DEMONSTRATED is the claim "applicability is resolved at the pin" -- an
    # authority-present claim, and therefore the branch that must be hardest to reach. It is
    # reached only by a token the resolver itself declares (`_applicability_recognised`) that is
    # not an unresolved one, carrying one of the resolver's own two resolving reason codes.
    # Everything else refuses instead of defaulting to authority present (CR-02): before this,
    # the status was derived by negating a single token, so every value that was not
    # `APPLICABILITY_UNRESOLVED` -- recognised or not -- read as authority present, and
    # `owner_for` never checked the reason on that branch.
    #
    # The resolved branch is deliberately the complement of `_UNRESOLVED_APPLICABILITIES` within
    # the declared vocabulary rather than a direct test of `_RESOLVED_APPLICABILITIES`, so that
    # the vocabulary check is the only thing standing between an unrecognised token and the
    # authority-present branch. That is what makes the check observable when it is removed.
    applicability = record["applicability"]
    control_id = record.get("control_id")
    if not _applicability_recognised(applicability):
        raise ProfileConditionError(
            f"unknown resolver applicability {applicability!r} for {control_id!r}"
        )
    code = record["code"]
    if applicability in _UNRESOLVED_APPLICABILITIES:
        status = d0.NOT_DEMONSTRATED
    else:
        if code not in _RESOLVING_REASON_CODES:
            raise ProfileConditionError(
                f"resolved applicability {applicability!r} carries the non-resolving reason "
                f"{code!r} for {control_id!r}"
            )
        status = d0.DEMONSTRATED
    evidence = [
        f"{citation['ems_commit']}:{citation['path']}:{citation['blob']}"
        for citation in record["applicability_rule_citations"]
    ]
    return {"status": status, "reason_codes": [code], "evidence": evidence}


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


# Deliberately unchanged (WR-05, override 39). R4 asserts only that no blocking cell is owned by
# `EMS_AUTHORITY`, which an *unowned* blocking cell used to satisfy vacuously. The remedy is the
# row invariant below, enforced once at the boundary every rule passes through, not a rewrite
# here: `MEMBERSHIP_RULE_TEXT` is quoted verbatim in the committed candidate record and in
# `23-REVIEW-PACKET.md`, the document the developer read end to end before ruling, and a record of
# what was reviewed is never rewritten to suit a later fix. With `_require_owned_row` in place an
# unowned blocking cell never reaches any predicate, so R4's vacuity is closed without changing a
# rule the developer was shown, no recorded population can move, and the pinned R1 and R3 texts'
# "exactly one owner" is true of every row a rule ever sees.
def _rule_four(row: Mapping) -> bool:
    return all(
        cell["owner"] != EMS_AUTHORITY
        for _, cell in _cells(row)
        if cell["status"] in (d0.NOT_DEMONSTRATED, d0.FAILED)
    )


# The two ways a row can carry a gap nobody owns, named so a planted leg can assert exactly which
# one fired rather than merely that something did.
UNOWNED_BLOCKING_CONDITION: Final[str] = "UNOWNED_BLOCKING_CONDITION"
OWNER_NOT_A_SCALAR: Final[str] = "OWNER_NOT_A_SCALAR"


def row_owner_problems(row: Mapping) -> list[str]:
    """Every reason `row` is not fit for a membership rule to read, in `d0.CONDITION_KEYS` order.

    Pure over one row. A cell that is not DEMONSTRATED and whose owner is not a member of
    `CONDITION_OWNERS` is a gap nobody is responsible for. A cell whose owner is neither a `str`
    nor `None` -- DEMONSTRATED or not -- breaks the "exactly one owner" the pinned R1 and R3 texts
    describe, which held before only because a cell happened to carry a scalar; the DEMONSTRATED
    case is caught only here, because the first check filters on `status != DEMONSTRATED`.

    Proved to fire by `::test_a_row_whose_blocking_cell_has_no_owner_is_refused_by_every_rule`.
    """
    problems: list[str] = []
    control_id = row.get("control_id")
    for key, cell in _cells(row):
        owner = cell["owner"]
        if cell["status"] != d0.DEMONSTRATED and owner not in CONDITION_OWNERS:
            problems.append(f"{UNOWNED_BLOCKING_CONDITION}: {control_id} condition {key}")
        if owner is not None and not isinstance(owner, str):
            problems.append(f"{OWNER_NOT_A_SCALAR}: {control_id} condition {key}")
    return problems


def _require_owned_row(row: Mapping) -> None:
    """Refuse a row before any membership predicate reads it. A module attribute, looked up
    through this module's globals at call time, so rebinding it is observed
    (`::test_the_row_owner_invariant_is_load_bearing`)."""
    problems = row_owner_problems(row)
    if problems:
        raise ProfileConditionError("; ".join(problems))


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
    """The sorted ids of the rows `rule` admits. The predicate reads only the row.

    Every row is admitted to the rule boundary by `_require_owned_row` first, so no predicate can
    read a row carrying a non-DEMONSTRATED cell that no owner is responsible for (WR-05)."""
    _check_rule(rule)
    for row in condition_map:
        _require_owned_row(row)
    return tuple(sorted(row["control_id"] for row in condition_map if _admits(rule, row)))


def excluded_controls(condition_map: Sequence[Mapping], *, rule: str) -> tuple[dict, ...]:
    """Every row `rule` does not admit, in id order, naming every non-DEMONSTRATED condition with
    its status and owner in declared condition order -- never only the first (D23-08).

    The row invariant is enforced here too, before anything is reported, rather than relied upon
    from `candidate_control_ids` below (WR-05)."""
    for row in condition_map:
        _require_owned_row(row)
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


# ---------------------------------------------------------------------------------------------
# The pin binding (D23-01)
# ---------------------------------------------------------------------------------------------


class ProfileConditionPreconditionError(ValueError):
    """A caller argument that does not resolve -- an `ems_commit` other than the confirmed pin --
    or a repository that cannot be read. Distinct from `ProfileConditionError`, which refuses
    content that was read."""


def _require_confirmed_pin(ems_commit: object) -> None:
    """Raise unless `ems_commit` is a `str` equal to the confirmed pin. Called before any read."""
    if not isinstance(ems_commit, str) or ems_commit != resolution.CONFIRMED_EMS_PIN:
        raise ProfileConditionPreconditionError(
            f"ems_commit {ems_commit!r} is not the developer-confirmed EMS pin"
        )


# ---------------------------------------------------------------------------------------------
# Strict loaders (override 29; 23-RESEARCH.md Pitfall 1)
# ---------------------------------------------------------------------------------------------


class _NonInteroperableDocumentError(ValueError):
    """The bytes parse only under a lenient reader: a mapping repeats a key, an object repeats a
    member, or JSON text carries `NaN`, `Infinity` or `-Infinity`. A strict reader and a lenient
    one would read two different documents, so the bytes have no single reading."""


def _repeated_mapping_key(loader: yaml.SafeLoader, node: yaml.MappingNode) -> object | None:
    """The first key `node` repeats, after flattening merge keys, as its `repr` (so a repeated
    `null` key is still reported), or `None` when no key repeats."""
    loader.flatten_mapping(node)
    seen: list[object] = []
    for key_node, _value_node in node.value:
        key = loader.construct_object(key_node, deep=True)
        if key in seen:
            return repr(key)
        seen.append(key)
    return None


class _StrictSafeLoader(yaml.SafeLoader):
    """`yaml.SafeLoader` whose default mapping constructor refuses a repeated key."""


def _construct_strict_mapping(
    loader: yaml.SafeLoader, node: yaml.MappingNode, deep: bool = False
) -> dict:
    # `_repeated_mapping_key` is looked up on the module at call time, so a rebinding is observed.
    repeated = _repeated_mapping_key(loader, node)
    if repeated is not None:
        raise _NonInteroperableDocumentError(f"mapping key {repeated} is repeated")
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)


_StrictSafeLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_strict_mapping
)


def load_yaml_strictly(raw: bytes) -> object:
    """Parse UTF-8 YAML bytes with the safe loader, refusing any repeated mapping key at any
    depth (`_NonInteroperableDocumentError`)."""
    return yaml.load(raw.decode("utf-8"), Loader=_StrictSafeLoader)


def _refuse_repeated_members(pairs: list[tuple[str, object]]) -> dict:
    """`json.loads`'s `object_pairs_hook`: the members as a `dict`, raising the first time a name
    repeats in one object (restated from the Phase 22 resolver's private hook)."""
    document: dict = {}
    for name, value in pairs:
        if name in document:
            raise _NonInteroperableDocumentError(f"member {name!r} is repeated in one object")
        document[name] = value
    return document


def _refuse_json_constant(name: str) -> object:
    """`json.loads`'s `parse_constant`: RFC 8259 JSON has no `NaN`, `Infinity` or `-Infinity`."""
    raise _NonInteroperableDocumentError(f"non-standard JSON constant {name!r}")


def load_json_strictly(raw: bytes) -> object:
    """Parse UTF-8 JSON bytes, refusing a repeated member in any object and every non-standard
    constant (`_NonInteroperableDocumentError`)."""
    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=_refuse_repeated_members,
        parse_constant=_refuse_json_constant,
    )


_STRICT_PARSE_FAILURES: Final[tuple[type[Exception], ...]] = (
    _NonInteroperableDocumentError,
    yaml.YAMLError,
    ValueError,
    RecursionError,
)


def _parsed_source(path: str, raw: bytes) -> tuple[object | None, str | None]:
    """`(parsed, None)`, or `(None, "EMS_SOURCE_NOT_STRICTLY_PARSEABLE: <path>")` when the bytes
    have no single strict reading. YAML by suffix, JSON otherwise."""
    try:
        if path.endswith((".yaml", ".yml")):
            return load_yaml_strictly(raw), None
        return load_json_strictly(raw), None
    except _STRICT_PARSE_FAILURES:
        return None, f"EMS_SOURCE_NOT_STRICTLY_PARSEABLE: {path}"


# ---------------------------------------------------------------------------------------------
# The EMS adapter: committed objects at the confirmed pin only (D23-03)
# ---------------------------------------------------------------------------------------------


def _read_blob(blob: str, *, repository_root: Path) -> bytes:
    """One blob's bytes through the four-verb reader; a failed read is a precondition error."""
    try:
        return reader.read_blob_bytes(blob, repository_root=repository_root)
    except (reader.GitReadError, reader.MalformedObjectNameError) as exc:
        raise ProfileConditionPreconditionError(
            f"blob {blob!r} could not be read in {repository_root!r}"
        ) from exc


def _ems_sources_at_confirmed_pin(*, ems_repository_root: Path) -> dict[str, dict]:
    """Each of DEMO-0's four published EMS source paths, classified at the confirmed pin through
    the resolver's D22-01 adapter, admitted through AUTH-02, then read from its committed blob and
    parsed strictly -- exactly the resolver's own read pattern. There is no pin parameter."""
    pin = resolution.CONFIRMED_EMS_PIN
    sources: dict[str, dict] = {}
    for path in d0.PUBLISHED_EMS_SOURCE_PATHS:
        classified = resolution.classify_ems_source_at_pin(
            path, ems_commit=pin, ems_repository_root=ems_repository_root
        )
        if classified.get("reason") == classifier.SOURCE_READ_FAILED:
            raise ProfileConditionPreconditionError(
                f"the EMS tree at the confirmed pin could not be read in {ems_repository_root!r}"
            )
        admission = classifier.eligibility_authority_admission(
            classified["classification"], source_path=path
        )
        admitted = bool(admission["admitted"])
        refusal_reason = admission["refusal_reason"]
        blob = classified["blob"]
        digest: str | None = None
        parsed: object | None = None
        if admitted:
            raw = _read_blob(blob, repository_root=ems_repository_root)
            digest = hashlib.sha256(raw).hexdigest()
            parsed, refusal = _parsed_source(path, raw)
            if refusal is not None:
                admitted = False
                refusal_reason = refusal
        sources[path] = {
            "path": path,
            "blob": blob,
            "sha256": digest,
            "classification": classified["classification"],
            "admitted": admitted,
            "refusal_reason": refusal_reason,
            "parsed": parsed,
        }
    return sources


# ---------------------------------------------------------------------------------------------
# The Hayes adapter: committed objects at a caller-named commit only (D23-04)
# ---------------------------------------------------------------------------------------------

# DEMO-0's canonical rules-file path and its published rules-file shape, restated here as
# patterns over committed paths (DEMO-0 matches them against the working tree).
_CANONICAL_RULES_FILE: Final[re.Pattern[str]] = re.compile(
    r"^registry/([A-Za-z0-9_]+)_rules\.json$"
)
_ANY_RULES_FILE: Final[re.Pattern[str]] = re.compile(r"^registry/[^/]*_rules[^/]*\.json$")
_TOP_LEVEL_TEST_MODULE: Final[re.Pattern[str]] = re.compile(r"^tests/test_[^/]+\.py$")
_EVALUATOR_FAMILIES_PACKAGE: Final[str] = "hayes_verify.evaluator_families"


def _committed_entry(path: str, blobs: Mapping[str, tuple[str, str]]) -> dict:
    """A path's classification at the commit: `exists` and `tracked` are membership in the blob
    map, `modified` and `ignored` are `False` because no working copy is read."""
    tracked = path in blobs
    classified = classifier.classify_source(
        exists=tracked,
        tracked=tracked,
        modified=False,
        ignored=False,
        draft_named=classifier.is_draft_named(path),
        read_failed=False,
    )
    admission = classifier.eligibility_authority_admission(
        classified["classification"], source_path=path
    )
    return {
        "path": path,
        "exists": tracked,
        "classification": classified["classification"],
        "classification_reason": classified["reason"],
        "admitted": bool(admission["admitted"]),
        "refusal_reason": admission["refusal_reason"],
    }


def _admitted_json(
    entry: dict, blobs: Mapping[str, tuple[str, str]], *, repository_root: Path
) -> dict:
    """`entry` plus its strictly parsed committed content when admitted; a document with no
    single strict reading is refused, never read leniently."""
    if not entry["admitted"]:
        return {**entry, "parsed": None}
    raw = _read_blob(blobs[entry["path"]][1], repository_root=repository_root)
    try:
        return {**entry, "parsed": load_json_strictly(raw)}
    except _STRICT_PARSE_FAILURES:
        return {
            **entry,
            "admitted": False,
            "refusal_reason": f"HAYES_SOURCE_NOT_STRICTLY_PARSEABLE: {entry['path']}",
            "parsed": None,
        }


def _imported_evaluator_families(tree: ast.Module) -> set[str]:
    """The evaluator families a test module imports at top level (DEMO-0's matching logic)."""
    families: set[str] = set()
    prefix = _EVALUATOR_FAMILIES_PACKAGE + "."
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.startswith(prefix):
                families.add(node.module.rsplit(".", 1)[-1])
            elif node.module == _EVALUATOR_FAMILIES_PACKAGE:
                families.update(alias.name for alias in node.names)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith(prefix):
                    families.add(alias.name.rsplit(".", 1)[-1])
    return families


def _committed_test_evidence(
    blobs: Mapping[str, tuple[str, str]], *, repository_root: Path
) -> dict:
    """Every top-level `tests/test_*.py` blob at the commit, parsed with `ast`; a module importing
    an evaluator family contributes its sorted top-level `test_*` names under each family."""
    by_family: dict[str, list[dict]] = {}
    scan_errors: list[str] = []
    for path in sorted(p for p in blobs if _TOP_LEVEL_TEST_MODULE.fullmatch(p)):
        raw = _read_blob(blobs[path][1], repository_root=repository_root)
        try:
            tree = ast.parse(raw.decode("utf-8"))
        except (UnicodeDecodeError, SyntaxError, ValueError, RecursionError) as exc:
            scan_errors.append(f"{path}: {exc}")
            continue
        families = _imported_evaluator_families(tree)
        if not families:
            continue
        test_names = sorted(
            node.name
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
        )
        entry = _committed_entry(path, blobs)
        for family in sorted(families):
            by_family.setdefault(family, []).append(
                {
                    "path": path,
                    "classification": entry["classification"],
                    "classification_reason": entry["classification_reason"],
                    "admitted": entry["admitted"],
                    "test_names": test_names,
                }
            )
    return {"by_family": by_family, "scan_errors": sorted(scan_errors)}


def _hayes_sources_at(*, hayes_commit: str, hayes_repository_root: Path) -> dict:
    """The Hayes half of a DEMO-0-shaped sources mapping, read from committed objects at
    `hayes_commit` only (one blob walk): `registry`, `registry_header_findings`,
    `evaluator_code`, `rules_files`, `test_evidence`, plus `provenance`."""
    blobs = reader.walk_blobs(hayes_commit, repository_root=hayes_repository_root)

    registry_path = d0.PUBLISHED_REGISTRY_PATH
    registry = _admitted_json(
        _committed_entry(registry_path, blobs), blobs, repository_root=hayes_repository_root
    )
    registry_parsed = registry["parsed"]
    families: list[str] = []
    if isinstance(registry_parsed, dict) and isinstance(registry_parsed.get("controls"), dict):
        families = sorted(
            {
                row.get("family")
                for row in registry_parsed["controls"].values()
                if isinstance(row, dict) and isinstance(row.get("family"), str)
            }
        )
    evaluator_code = {
        "registry_module": _committed_entry(d0.EVALUATOR_REGISTRY_MODULE_PATH, blobs),
        "package_init": _committed_entry(f"{d0.EVALUATOR_FAMILIES_DIR}/__init__.py", blobs),
        "family_modules": {
            family: _committed_entry(f"{d0.EVALUATOR_FAMILIES_DIR}/{family}.py", blobs)
            for family in families
        },
    }

    by_family: dict[str, dict] = {}
    for path in sorted(blobs):
        match = _CANONICAL_RULES_FILE.fullmatch(path)
        if match is not None:
            by_family[match.group(1)] = _admitted_json(
                _committed_entry(path, blobs), blobs, repository_root=hayes_repository_root
            )
    rules_files = {
        "on_disk": [],
        "published_paths": sorted(p for p in blobs if _ANY_RULES_FILE.fullmatch(p)),
        "by_family": by_family,
    }
    test_evidence = _committed_test_evidence(blobs, repository_root=hayes_repository_root)

    registry_blob = blobs[registry_path][1] if registry_path in blobs else None
    return {
        "registry": registry,
        "registry_header_findings": d0.registry_header_findings(
            registry_parsed, source_path=registry_path
        ),
        "evaluator_code": evaluator_code,
        "rules_files": rules_files,
        "test_evidence": test_evidence,
        "provenance": {
            "registry_blob": registry_blob,
            "rules_file_paths": sorted(by_family[family]["path"] for family in by_family),
            "test_modules_importing_evaluator_families": sorted(
                {
                    entry["path"]
                    for entries in test_evidence["by_family"].values()
                    for entry in entries
                }
            ),
            "scan_errors": list(test_evidence["scan_errors"]),
        },
    }


# ---------------------------------------------------------------------------------------------
# EMS facts (recorded for the developer; never a condition input)
# ---------------------------------------------------------------------------------------------


def _source_admitted(source: object) -> bool:
    """`source` is a mapping whose `admitted` is true.

    Looked up on the module at call time, so
    `::test_the_unadmitted_source_refusal_is_load_bearing` observes its own rebinding."""
    return isinstance(source, Mapping) and bool(source.get("admitted"))


def _require_admitted_sources(
    ems_sources: Mapping[str, Mapping], paths: Sequence[str]
) -> None:
    """Refuse when any source in `paths` is absent from `ems_sources` or not admitted, naming each
    offending path with the source's own `refusal_reason` (WR-03).

    An unreadable source used to degrade to an empty reading, and a fact the developer reads was
    then written from it: "the 0 classification inputs the EMS archive authority names ()", which
    a reader takes as "there is nothing further needed". An unreadable authority is a governed
    stop, never a zero."""
    problems: list[str] = []
    for path in paths:
        if path not in ems_sources:
            problems.append(f"{path}: absent from the sources mapping")
            continue
        source = ems_sources[path]
        if not _source_admitted(source):
            reason = source.get("refusal_reason") if isinstance(source, Mapping) else None
            problems.append(f"{path}: {reason}")
    if problems:
        raise ProfileConditionError(
            "an EMS fact cannot be read from a source that was not admitted: "
            + "; ".join(problems)
        )


def _parsed_controls(source: Mapping | None) -> list[dict]:
    """The mapping entries of an admitted source's list-shaped `controls`, else `[]`.

    Left as it is (WR-03): `ems_facts` requires its sources admitted at the entry, so an empty
    return here now means only "this source names no control", which is what this docstring
    already claimed. The check is stated once, at the boundary, rather than duplicated per
    source."""
    if not isinstance(source, Mapping) or not source.get("admitted"):
        return []
    parsed = source.get("parsed")
    controls = parsed.get("controls") if isinstance(parsed, dict) else None
    if not isinstance(controls, list):
        return []
    return [entry for entry in controls if isinstance(entry, dict)]


def _string_counts(values: Iterable[object]) -> dict[str, int]:
    """Counts of the `str` values, sorted by value; anything else is not counted."""
    counted = Counter(value for value in values if isinstance(value, str))
    return {value: counted[value] for value in sorted(counted)}


def ems_facts(ems_sources: Mapping[str, Mapping]) -> dict:
    """Pure: the EMS-side facts the developer's ruling needs, read from the admitted sources.

    Every source a returned fact depends on must be admitted, or nothing is returned (WR-03). The
    scope document at index 1 of `PUBLISHED_EMS_SOURCE_PATHS` is deliberately **not** required:
    this function reads nothing from it, and requiring it would refuse a pin that is readable for
    every fact stated here."""
    catalog_path, _scope_path, scope_registry_path, archive_path = d0.PUBLISHED_EMS_SOURCE_PATHS
    _require_admitted_sources(ems_sources, (catalog_path, scope_registry_path, archive_path))
    catalog = ems_sources.get(catalog_path)
    archive = ems_sources.get(archive_path)
    catalog_parsed = catalog.get("parsed") if isinstance(catalog, Mapping) else None
    archive_parsed = archive.get("parsed") if isinstance(archive, Mapping) else None
    catalog_entries = _parsed_controls(catalog)
    archive_entries = _parsed_controls(archive)

    lineage = archive_parsed.get("source_lineage") if isinstance(archive_parsed, dict) else None
    reference = lineage.get("catalog_reference") if isinstance(lineage, dict) else None
    declared = reference.get("sha256") if isinstance(reference, dict) else None

    prerequisites = {
        tuple(entry["classification_prerequisites"])
        for entry in archive_entries
        if isinstance(entry.get("classification_prerequisites"), list)
        and all(isinstance(name, str) for name in entry["classification_prerequisites"])
    }
    return {
        "catalog_version": (
            catalog_parsed.get("version") if isinstance(catalog_parsed, dict) else None
        ),
        "catalog_per_control_version_keys": sum(
            1 for entry in catalog_entries for key in entry if "version" in str(key).lower()
        ),
        "catalog_classification_status_counts": _string_counts(
            entry.get("classification_status") for entry in catalog_entries
        ),
        "scope_registry_classification_status_counts": _string_counts(
            entry.get("classification_status")
            for entry in _parsed_controls(ems_sources.get(scope_registry_path))
        ),
        "archive_declared_catalog_sha256": declared if isinstance(declared, str) else None,
        "catalog_blob_sha256": catalog.get("sha256") if isinstance(catalog, Mapping) else None,
        "archive_classification_prerequisites": [list(names) for names in sorted(prerequisites)],
        "archive_unresolved_reason_counts": _string_counts(
            entry.get("unresolved_reason") for entry in archive_entries
        ),
    }


# ---------------------------------------------------------------------------------------------
# The entry point (D23-01..D23-04)
# ---------------------------------------------------------------------------------------------


def _catalog_control_ids(ems_sources: Mapping[str, Mapping]) -> tuple[str, ...]:
    """The catalog's control ids in document order; an unadmitted catalog, a missing id or a
    repeated id raises `ProfileConditionError`."""
    catalog_path = d0.PUBLISHED_EMS_SOURCE_PATHS[0]
    catalog = ems_sources[catalog_path]
    if not catalog["admitted"]:
        raise ProfileConditionError(
            f"the catalog {catalog_path} is not admitted: {catalog['refusal_reason']}"
        )
    parsed = catalog["parsed"]
    controls = parsed.get("controls") if isinstance(parsed, dict) else None
    if not isinstance(controls, list) or not controls:
        raise ProfileConditionError(f"the catalog {catalog_path} has no control list")
    ids: list[str] = []
    for entry in controls:
        control_id = entry.get("control_id") if isinstance(entry, dict) else None
        if not isinstance(control_id, str) or not control_id:
            raise ProfileConditionError(f"a catalog entry has no control_id: {entry!r}")
        if control_id in ids:
            raise ProfileConditionError(f"control_id {control_id!r} is repeated in the catalog")
        ids.append(control_id)
    return tuple(ids)


def condition_map_at_confirmed_pin(
    *,
    ems_commit: str,
    ems_repository_root: Path,
    hayes_commit: str,
    hayes_repository_root: Path,
) -> dict:
    """The ten-condition map of every catalog control at the developer-confirmed EMS pin, with
    Hayes facts read at `hayes_commit`. Any `ems_commit` but the pin raises
    `ProfileConditionPreconditionError` before any git read (D23-01)."""
    _require_confirmed_pin(ems_commit)
    ems_sources = _ems_sources_at_confirmed_pin(ems_repository_root=ems_repository_root)
    try:
        hayes_sources = _hayes_sources_at(
            hayes_commit=hayes_commit, hayes_repository_root=hayes_repository_root
        )
    except (reader.GitReadError, reader.MalformedObjectNameError) as exc:
        raise ProfileConditionPreconditionError(
            f"hayes_commit {hayes_commit!r} could not be read in {hayes_repository_root!r}"
        ) from exc
    try:
        records = resolution.resolve_every_control(
            ems_commit=resolution.CONFIRMED_EMS_PIN, ems_repository_root=ems_repository_root
        )
    except resolution.ApplicabilityPreconditionError as exc:
        raise ProfileConditionPreconditionError(
            f"the resolver could not read the confirmed pin in {ems_repository_root!r}"
        ) from exc
    uncited = resolution.uncited_resolutions(records)
    if uncited:
        raise ProfileConditionError(f"resolver records without a citation: {uncited!r}")

    control_ids = _catalog_control_ids(ems_sources)
    sources = {
        "ems_sources": ems_sources,
        **{key: value for key, value in hayes_sources.items() if key != "provenance"},
    }
    rows = condition_map_from_sources(
        control_ids=control_ids, sources=sources, resolver_records=records
    )
    return {
        "record_kind": "DEMO1A_PROFILE_CONDITION_MAP",
        "ems_commit": resolution.CONFIRMED_EMS_PIN,
        "hayes_commit": hayes_commit,
        "condition_keys": list(d0.CONDITION_KEYS),
        "condition_owners": list(CONDITION_OWNERS),
        "ems_sources": [
            {
                "path": source["path"],
                "blob": source["blob"],
                "sha256": source["sha256"],
                "admitted": source["admitted"],
                "refusal_reason": source["refusal_reason"],
            }
            for source in ems_sources.values()
        ],
        "hayes_sources": hayes_sources["provenance"],
        "ems_facts": ems_facts(ems_sources),
        "rows": list(rows),
    }


# Every capability of this module paired with the named test that proves it (checked by `ast`
# against real test names in `tests/test_demo1a_profile_conditions.py`).
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("condition_map_at_confirmed_pin", "test_the_confirmed_pin_refusal_is_load_bearing"),
    ("owner_for", "test_the_owner_reason_closure_is_load_bearing"),
    (
        "candidate_control_ids",
        "test_each_membership_rule_admits_its_pre_registered_synthetic_set",
    ),
    (
        "excluded_controls",
        "test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner",
    ),
    (
        "row_owner_problems",
        "test_a_row_whose_blocking_cell_has_no_owner_is_refused_by_every_rule",
    ),
    ("load_yaml_strictly", "test_the_strict_yaml_duplicate_check_is_load_bearing"),
    (
        "load_json_strictly",
        "test_a_duplicate_member_or_non_standard_constant_in_a_json_source_refuses_the_source",
    ),
    ("profile_controls_digest", "test_the_controls_digest_moves_when_any_ruled_field_moves"),
    ("ems_facts", "test_the_unadmitted_source_refusal_is_load_bearing"),
)


# ---------------------------------------------------------------------------------------------
# The candidate record (D23-08..D23-11, D23-20; plan 23-03)
# ---------------------------------------------------------------------------------------------

CANDIDATE_RECORD_KIND: Final[str] = "DEMO1A_PROFILE_CANDIDATE"
_CONDITION_MAP_RECORD_KIND: Final[str] = "DEMO1A_PROFILE_CONDITION_MAP"

_NOT_A_PROFILE: Final[str] = (
    "This is a candidate record under D23-10: it carries no approval, it is not a "
    "supported-control profile, and nothing may consume it as one."
)
_CONTROL_VERSION_NOTE: Final[str] = (
    "control_version is omitted from every candidate control and from every controls digest; "
    "EMS supplies no per-control version, and the field is filled only as the developer rules "
    "at item V1 (D23-11)."
)
_DIGEST_RULE: Final[str] = (
    "controls_sha256 is the sha256 of the canonical JSON (sort_keys=True, indent 2, one "
    "trailing newline) of {\"controls\": [...]} over the rule's candidate controls in control-id "
    "order with every control_version removed (profile_controls_digest)."
)
_SLUG_RULE: Final[str] = (
    "the control id lower-cased with each '-' replaced by '_' (EMS-CTRL-009 gives ems_ctrl_009)"
)
_EMPTY_CANDIDATE_NOTE: Final[str] = (
    "This rule admits no control at the pin. No schema-valid profile can exist for it, because "
    "the profile schema requires controls to be non-empty (minItems: 1), and no control is "
    "padded in to satisfy it (D23-09)."
)


def _require_condition_map(map_record: Mapping) -> None:
    if not isinstance(map_record, Mapping) or (
        map_record.get("record_kind") != _CONDITION_MAP_RECORD_KIND
    ):
        raise ProfileConditionError("not a DEMO1A_PROFILE_CONDITION_MAP record")


def _classification_input_names(facts: Mapping) -> list[str]:
    """The distinct classification input names the archive authority lists, in first-seen order.
    Reads only; it refuses nothing, so the guard below can be neutralised on its own."""
    names: list[str] = []
    for group in facts.get("archive_classification_prerequisites") or []:
        for name in group:
            if name not in names:
                names.append(name)
    return names


def _require_classification_inputs(facts: Mapping) -> None:
    """Refuse a facts mapping naming no classification input (WR-03).

    One check for both renderers of the D22-07 sentence: `applicability_fact` and
    `_hayes_contract_fact`, the second of which `ems_authority_requests_markdown` emits under
    `EMSREQ-APPLIC-RULES`. Guarding only the first would have covered one of two."""
    if not _classification_input_names(facts):
        raise ProfileConditionError(
            "the EMS archive authority names no classification input, so the D22-07 sentence "
            "would tell the developer that zero further inputs are needed when the truth is "
            "that the authority could not be read"
        )


def _classification_inputs(facts: Mapping) -> list[str]:
    """The distinct classification input names the archive authority lists, in first-seen order.

    Raises `ProfileConditionError` when it names none: `_require_classification_inputs` is looked
    up on the module at call time, so the leg observes its rebinding."""
    _require_classification_inputs(facts)
    return _classification_input_names(facts)


def applicability_fact(map_record: Mapping) -> str:
    """The D22-07 fact in full, built at run time from the map's rows and `ems_facts`: how many
    controls have condition 2 NOT_DEMONSTRATED, the resolver codes read from the cells, and the
    Hayes-side contract half (the classification inputs the C1 target contract cannot carry)."""
    _require_condition_map(map_record)
    rows = map_record["rows"]
    cells = [row["conditions"]["2"] for row in rows]
    unresolved = [cell for cell in cells if cell["status"] == d0.NOT_DEMONSTRATED]
    codes = Counter(code for cell in unresolved for code in cell["reason_codes"])
    code_text = ", ".join(f"{code} x{codes[code]}" for code in sorted(codes)) or "none"
    names = _classification_inputs(map_record["ems_facts"])
    if unresolved and set(codes) == {resolution.EMS_NOT_APPLICABLE_RULE_ABSENT}:
        rule_clause = "EMS carries no applicability rule at the pin for any of them."
    else:
        rule_clause = "The resolver codes above say why each of them is unresolved."
    return (
        f"{len(unresolved)} of {len(rows)} controls have condition 2 NOT_DEMONSTRATED at EMS "
        f"commit {map_record['ems_commit']}; the resolver codes read from the map's cells are "
        f"{code_text}. {rule_clause} Resolving applicability would also need the "
        f"{len(names)} classification inputs the EMS archive authority names "
        f"({', '.join(names)}), and the C1-approved target contract cannot carry them "
        "(additionalProperties: false). That second half is a Hayes-side contract fact, not an "
        "EMS ask; it is recorded here and not re-opened (D22-07, D23-20)."
    )


def _blocking_text(entry: Mapping) -> str:
    return "; ".join(
        f"{item['condition']} {item['status']} {item['owner']}"
        for item in entry["blocking_conditions"]
    )


def _candidate_rule(rows: Sequence[Mapping], rule: str) -> dict:
    members = list(candidate_control_ids(rows, rule=rule))
    controls = candidate_controls(rows, rule=rule)
    return {
        "text": MEMBERSHIP_RULE_TEXT[rule],
        "member_count": len(members),
        "members": members,
        "controls": controls,
        "controls_sha256": profile_controls_digest(controls) if controls else None,
        "evidence_source_classes": sorted(
            {token for control in controls for token in control["evidence_source_classes"]}
        ),
        "excluded": [
            {"control_id": entry["control_id"], "blocking": _blocking_text(entry)}
            for entry in excluded_controls(rows, rule=rule)
        ],
        "empty_candidate_note": None if controls else _EMPTY_CANDIDATE_NOTE,
    }


def candidate_record(map_record: Mapping) -> dict:
    """The candidate record over all six pre-registered rules (D23-08..D23-10): a record, never a
    profile -- no `approval`, no `control_version`. Pure over the committed map record."""
    _require_condition_map(map_record)
    rows = map_record["rows"]
    return {
        "record_kind": CANDIDATE_RECORD_KIND,
        "not_a_profile": _NOT_A_PROFILE,
        "ems_commit": map_record["ems_commit"],
        "hayes_commit": map_record["hayes_commit"],
        "condition_map_sha256": contracts.document_sha256(dict(map_record)),
        "applicability_fact": applicability_fact(map_record),
        "evidence_source_class_vocabulary": sorted(
            (
                {"ems_evidence_authority": text, "token": token}
                for text, token in EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT.items()
            ),
            key=lambda item: item["token"],
        ),
        "binding_ids": {
            "collector_id_prefix": COLLECTOR_ID_PREFIX,
            "evaluator_id_prefix": EVALUATOR_ID_PREFIX,
            "slug_rule": _SLUG_RULE,
        },
        "when_authority_absent_default": WHEN_AUTHORITY_ABSENT_DEFAULT,
        "human_review_triggers_default": [],
        "control_version_note": _CONTROL_VERSION_NOTE,
        "digest_rule": _DIGEST_RULE,
        "rules": {rule: _candidate_rule(rows, rule) for rule in MEMBERSHIP_RULES},
    }


# ---------------------------------------------------------------------------------------------
# The DEMO-0 cross-check (D23-06; plan 23-03). Pure: the caller reads DEMO-0's matrix and passes
# the parsed document and its label in; this module never names that artifact's path.
# ---------------------------------------------------------------------------------------------

_STATUS_LETTER: Final[dict[str, str]] = {
    d0.DEMONSTRATED: "D",
    d0.NOT_DEMONSTRATED: "N",
    d0.FAILED: "F",
}

# The pre-registered explanation of each expected reason-level divergence, keyed by condition.
_DIVERGENCE_EXPLANATIONS: Final[dict[str, str]] = {
    "2": (
        "The map's condition 2 is the Phase 22 resolver's record at the confirmed pin (D23-02); "
        "DEMO-0 ran its own condition-2 function over the working-tree classification. The two "
        "agree on the status and differ only in the reason codes."
    ),
    "5": (
        "The map reads Hayes at a commit, where the untracked evaluator family modules are "
        "absent, so the family module reads as absent (D23-04); DEMO-0's loader checked the "
        "working tree, where those files exist. The two agree on the status and differ only in "
        "the reason codes."
    ),
}
_UNEXPLAINED_DIVERGENCE: Final[str] = "NO PRE-REGISTERED EXPLANATION -- recorded as measured"


def _status_counts(statuses: Iterable[str]) -> str:
    counted = Counter(statuses)
    return "/".join(str(counted[status]) for status in _STATUS_LETTER)


def _demo0_cells_by_control(demo0_document: Mapping) -> dict[str, Mapping]:
    rows = demo0_document.get("rows") if isinstance(demo0_document, Mapping) else None
    if not isinstance(rows, list):
        raise ProfileConditionError("the DEMO-0 document carries no row list")
    cells: dict[str, Mapping] = {}
    for row in rows:
        control_id = row.get("control_id") if isinstance(row, Mapping) else None
        conditions_ = row.get("eligibility_conditions") if isinstance(row, Mapping) else None
        if not isinstance(control_id, str) or not isinstance(conditions_, Mapping):
            raise ProfileConditionError(f"a DEMO-0 row is malformed: {row!r}")
        if control_id in cells:
            raise ProfileConditionError(f"control_id {control_id!r} is repeated in DEMO-0")
        cells[control_id] = conditions_
    return cells


def _recorded(document: Mapping, key: str) -> str:
    value = document.get(key)
    return f"`{value}`" if isinstance(value, str) else "not recorded"


def crosscheck_markdown(
    map_record: Mapping, *, demo0_document: Mapping, demo0_label: str
) -> str:
    """The map beside DEMO-0, cell by cell: a cross-check, not authority. Every status shown for
    the map is the map's own; no disagreement is resolved toward DEMO-0 (D23-06)."""
    _require_condition_map(map_record)
    demo0_cells = _demo0_cells_by_control(demo0_document)
    rows = map_record["rows"]
    map_ids = [row["control_id"] for row in rows]
    if sorted(map_ids) != sorted(demo0_cells):
        raise ProfileConditionError("the map and the DEMO-0 document cover different controls")

    disagreements: list[tuple[str, str, str, str]] = []
    divergences: dict[tuple[str, tuple[str, ...], tuple[str, ...]], list[str]] = {}
    per_condition: dict[str, dict[str, list[str]]] = {
        key: {"map": [], "demo0": [], "disagree": []} for key in d0.CONDITION_KEYS
    }
    for row in rows:
        control_id = row["control_id"]
        for key in d0.CONDITION_KEYS:
            mine = row["conditions"][key]
            theirs = demo0_cells[control_id][key]
            per_condition[key]["map"].append(mine["status"])
            per_condition[key]["demo0"].append(theirs["status"])
            if mine["status"] != theirs["status"]:
                per_condition[key]["disagree"].append(control_id)
                disagreements.append((control_id, key, mine["status"], theirs["status"]))
            elif list(mine["reason_codes"]) != list(theirs["reason_codes"]):
                group = (key, tuple(theirs["reason_codes"]), tuple(mine["reason_codes"]))
                divergences.setdefault(group, []).append(control_id)

    cell_count = len(rows) * len(d0.CONDITION_KEYS)
    divergence_count = sum(len(ids) for ids in divergences.values())
    lines = [
        "# DEMO-1A profile condition map beside DEMO-0: a cross-check, not authority",
        "",
        (
            "This file is a cross-check, not authority. It sets the Phase 23 condition map "
            f"beside DEMO-0's control support matrix (`{demo0_label}`), cell by cell. Every map "
            "status shown here is the map's own derivation; DEMO-0 decides no status, and "
            "nothing here is resolved toward DEMO-0 (D23-06)."
        ),
        "",
        (
            f"- Map: EMS commit `{map_record['ems_commit']}`, Hayes commit "
            f"`{map_record['hayes_commit']}`, `document_sha256` "
            f"`{contracts.document_sha256(dict(map_record))}`."
        ),
        (
            f"- DEMO-0: `ems_commit` {_recorded(demo0_document, 'ems_commit')}; `hayes_commit` "
            f"{_recorded(demo0_document, 'hayes_commit')}; `hayes_verify_commit` "
            f"{_recorded(demo0_document, 'hayes_verify_commit')}."
        ),
        (
            f"- Cells compared: {cell_count} ({len(rows)} controls x "
            f"{len(d0.CONDITION_KEYS)} conditions)."
        ),
        f"- Status disagreements: {len(disagreements)}.",
        f"- Reason-level divergences (same status, different reason codes): {divergence_count}.",
        "",
        "## Status by condition",
        "",
        "Counts are DEMONSTRATED/NOT_DEMONSTRATED/FAILED.",
        "",
        "| condition | map D/N/F | DEMO-0 D/N/F | status disagreements |",
        "|---|---|---|---|",
    ]
    for key in d0.CONDITION_KEYS:
        counts = per_condition[key]
        lines.append(
            f"| {key} | {_status_counts(counts['map'])} | {_status_counts(counts['demo0'])} | "
            f"{len(counts['disagree'])} |"
        )
    lines += ["", "## Status disagreements", ""]
    if disagreements:
        lines += ["| control | condition | map status | DEMO-0 status |", "|---|---|---|---|"]
        lines += [
            f"| {control_id} | {key} | {mine} | {theirs} |"
            for control_id, key, mine, theirs in disagreements
        ]
    else:
        lines.append("none")
    lines += ["", "## Reason-level divergences", ""]
    if not divergences:
        lines.append("none")
    for (key, theirs, mine), ids in sorted(divergences.items()):
        lines += [
            f"### Condition {key}: {len(ids)} controls",
            "",
            f"- DEMO-0 reasons: {', '.join(f'`{code}`' for code in theirs)}",
            f"- Map reasons: {', '.join(f'`{code}`' for code in mine)}",
            f"- Explanation: {_DIVERGENCE_EXPLANATIONS.get(key, _UNEXPLAINED_DIVERGENCE)}",
            f"- Controls: {', '.join(ids)}",
            "",
        ]
    if divergences:
        lines.pop()
    lines += [
        "",
        "## Every cell",
        "",
        (
            "One letter per condition, conditions 1-10 in order: D DEMONSTRATED, "
            "N NOT_DEMONSTRATED, F FAILED."
        ),
        "",
        "| control | map 1-10 | DEMO-0 1-10 |",
        "|---|---|---|",
    ]
    for row in rows:
        control_id = row["control_id"]
        mine = "".join(
            _STATUS_LETTER[row["conditions"][key]["status"]] for key in d0.CONDITION_KEYS
        )
        theirs = "".join(
            _STATUS_LETTER.get(demo0_cells[control_id][key]["status"], "?")
            for key in d0.CONDITION_KEYS
        )
        lines.append(f"| {control_id} | {mine} | {theirs} |")
    lines += [
        "",
        (
            "No disagreement is resolved toward DEMO-0: every map status above is the "
            "committed map's own, and DEMO-0 is recorded beside it only."
        ),
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------
# The EMS authority request register (D23-20; plan 23-03). A request is a written ask: Hayes sets
# no EMS value, and transmitting a request is not Hayes's act.
# ---------------------------------------------------------------------------------------------

_EMS_CATALOG_PATH, _EMS_SCOPE_PATH, _EMS_SCOPE_REGISTRY_PATH, _EMS_ARCHIVE_PATH = (
    d0.PUBLISHED_EMS_SOURCE_PATHS
)
_DOCUMENT_LEVEL_CONTROL: Final[str] = "ALL CONTROLS"
_DOCUMENT_LEVEL_CONDITION: Final[str] = "none (informational; changes no condition)"
_CONTROL_VERSION_CONDITION: Final[str] = "profile field control_version"

EMS_AUTHORITY_REQUESTS: Final[dict[str, dict]] = {
    "EMSREQ-IDENTITY": {
        "gap": "The control's identity is not demonstrated by the admitted EMS identity sources.",
        "missing_authority": (
            "An EMS-published identity (control id and name) for the control, consistent across "
            "the catalog and the wave2d scope."
        ),
        "evidence_paths": (_EMS_CATALOG_PATH, _EMS_SCOPE_PATH),
        "facts": (),
    },
    "EMSREQ-APPLIC-RULES": {
        "gap": (
            "The EMS applicability authority carries no applicability rule for the control, so "
            "the Phase 22 resolver leaves its applicability unresolved."
        ),
        "missing_authority": (
            "An EMS-published not-applicable rule and its authority for the control, in a shape "
            "the Phase 22 resolver recognises."
        ),
        "evidence_paths": (_EMS_ARCHIVE_PATH,),
        "facts": ("archive_unresolved_reason_counts", "archive_classification_prerequisites"),
    },
    "EMSREQ-SCOPE-EVIDENCE": {
        "gap": (
            "The catalog and the scope registry disagree on the control's scope and evidence "
            "authority."
        ),
        "missing_authority": (
            "One EMS-authoritative scope and evidence authority for the control, agreed between "
            "the catalog and the scope registry."
        ),
        "evidence_paths": (_EMS_CATALOG_PATH, _EMS_SCOPE_REGISTRY_PATH),
        "facts": (),
    },
    "EMSREQ-CONTROL-VERSION": {
        "gap": (
            "EMS publishes no per-control version; the profile schema requires a semantic "
            "version for every profiled control."
        ),
        "missing_authority": "An EMS-published per-control semantic version (MAJOR.MINOR.PATCH).",
        "evidence_paths": (_EMS_CATALOG_PATH,),
        "facts": ("catalog_version", "catalog_per_control_version_keys"),
    },
    "EMSREQ-CATALOG-STATUS": {
        "gap": (
            "The catalog's classification_status and the scope registry's classification_status "
            "disagree. This is a request only: DEMO-0's condition-3 function never reads "
            "classification_status, and no condition changes."
        ),
        "missing_authority": "One EMS-authoritative classification status per control.",
        "evidence_paths": (_EMS_CATALOG_PATH, _EMS_SCOPE_REGISTRY_PATH),
        "facts": (
            "catalog_classification_status_counts",
            "scope_registry_classification_status_counts",
        ),
    },
    "EMSREQ-CATALOG-LINEAGE": {
        "gap": (
            "The applicability authority's declared catalog sha256 differs from the sha256 of "
            "the catalog blob at the pin. This is a request only, and no condition changes."
        ),
        "missing_authority": (
            "An applicability authority whose catalog lineage names the catalog at the pin, or "
            "an EMS statement of which catalog it was derived from."
        ),
        "evidence_paths": (_EMS_ARCHIVE_PATH, _EMS_CATALOG_PATH),
        "facts": ("archive_declared_catalog_sha256", "catalog_blob_sha256"),
    },
}

_REQUEST_BY_EMS_CONDITION: Final[dict[str, str]] = {
    "1": "EMSREQ-IDENTITY",
    "2": "EMSREQ-APPLIC-RULES",
    "3": "EMSREQ-SCOPE-EVIDENCE",
}
_REQUEST_ORDER: Final[tuple[str, ...]] = tuple(EMS_AUTHORITY_REQUESTS)


def _require_candidate_of(map_record: Mapping, candidate: Mapping) -> None:
    if not isinstance(candidate, Mapping) or candidate.get("record_kind") != CANDIDATE_RECORD_KIND:
        raise ProfileConditionError("not a DEMO1A_PROFILE_CANDIDATE record")
    if candidate.get("condition_map_sha256") != contracts.document_sha256(dict(map_record)):
        raise ProfileConditionError("the candidate was not derived from this condition map")


def _candidate_of(candidate: Mapping, control_id: str) -> list[str]:
    return [
        rule for rule in MEMBERSHIP_RULES if control_id in candidate["rules"][rule]["members"]
    ]


def ems_authority_request_rows(map_record: Mapping, candidate: Mapping) -> tuple[dict, ...]:
    """One row per control per EMS-owned non-DEMONSTRATED cell, one `EMSREQ-CONTROL-VERSION` row
    per control, and one document-level row each for the catalog status and lineage requests.
    Each row is `{"request_id", "control", "condition", "candidate_of"}`."""
    _require_condition_map(map_record)
    _require_candidate_of(map_record, candidate)
    rows: list[dict] = []
    for row in map_record["rows"]:
        control_id = row["control_id"]
        for key in d0.CONDITION_KEYS:
            cell = row["conditions"][key]
            if cell["status"] == d0.DEMONSTRATED or cell["owner"] != EMS_AUTHORITY:
                continue
            if key not in _REQUEST_BY_EMS_CONDITION:
                raise ProfileConditionError(f"no request id for EMS-owned condition {key}")
            rows.append(
                {
                    "request_id": _REQUEST_BY_EMS_CONDITION[key],
                    "control": control_id,
                    "condition": key,
                    "candidate_of": _candidate_of(candidate, control_id),
                }
            )
    rows.sort(key=lambda item: (_REQUEST_ORDER.index(item["request_id"]), item["control"]))
    rows += [
        {
            "request_id": "EMSREQ-CONTROL-VERSION",
            "control": control_id,
            "condition": _CONTROL_VERSION_CONDITION,
            "candidate_of": _candidate_of(candidate, control_id),
        }
        for control_id in sorted(row["control_id"] for row in map_record["rows"])
    ]
    rows += [
        {
            "request_id": request_id,
            "control": _DOCUMENT_LEVEL_CONTROL,
            "condition": _DOCUMENT_LEVEL_CONDITION,
            "candidate_of": [],
        }
        for request_id in ("EMSREQ-CATALOG-STATUS", "EMSREQ-CATALOG-LINEAGE")
    ]
    return tuple(rows)


def _hayes_contract_fact(map_record: Mapping) -> str:
    """The second half of the D22-07 fact: the Hayes-side contract fact, not an EMS ask."""
    names = _classification_inputs(map_record["ems_facts"])
    return (
        f"Resolving applicability would also need the {len(names)} classification inputs the "
        f"EMS archive authority names ({', '.join(names)}), and the C1-approved target contract "
        "cannot carry them (additionalProperties: false). That second half is a Hayes-side "
        "contract fact, not an EMS ask; it is recorded here and not re-opened (D22-07, D23-20)."
    )


def _require_rendered_facts(facts: Mapping, names: Sequence[str]) -> None:
    """Refuse when a fact the register is about to render is an **empty mapping or an empty
    list** (WR-03): `EMSREQ-CATALOG-STATUS` would otherwise render `{}` against `{}` as though
    the catalog and the scope registry agreed.

    Scoped to those two shapes and to nothing else. A numeric zero is **not** an empty reading:
    `catalog_per_control_version_keys` measures `0` at the confirmed pin and is the very gap
    `EMSREQ-CONTROL-VERSION` asks about, so refusing it would refuse the committed register. No
    rendered fact at the pin is an empty collection, so this guard cannot fire on real data."""
    empty = [
        name
        for name in names
        if isinstance(facts.get(name), (Mapping, list)) and not facts[name]
    ]
    if empty:
        raise ProfileConditionError(
            "an EMS fact this register renders reads empty, which a reader takes as agreement "
            "rather than as a source that could not be read: " + ", ".join(empty)
        )


def ems_authority_requests_markdown(map_record: Mapping, candidate: Mapping) -> str:
    """The request register: a header, then one section per request id that has a row, each with
    the gap, the missing authority, its evidence as `<ems_commit>:<path>:<blob>`, the relevant EMS
    facts and a row table. Blob ids are read from the map's `ems_sources`, never typed."""
    rows = ems_authority_request_rows(map_record, candidate)
    ems_commit = map_record["ems_commit"]
    blobs = {source["path"]: source["blob"] for source in map_record["ems_sources"]}
    facts = map_record["ems_facts"]
    present = [rid for rid in _REQUEST_ORDER if any(r["request_id"] == rid for r in rows)]
    lines = [
        "# DEMO-1A EMS authority requests",
        "",
        (
            "A request is a written ask. Hayes sets no EMS value anywhere, and this register "
            "sets none: each row asks EMS governance for an authority that is absent at the "
            "pin. Transmitting a request is not Hayes's act; whether and how this register is "
            "sent is open for the developer."
        ),
        "",
        f"- EMS commit (the confirmed pin): `{ems_commit}`",
        f"- Hayes commit (conditions 4, 5 and 7-10): `{map_record['hayes_commit']}`",
        f"- Condition map `document_sha256`: `{contracts.document_sha256(dict(map_record))}`",
        f"- Candidate record `condition_map_sha256`: `{candidate['condition_map_sha256']}`",
        f"- Rows: {len(rows)} under {len(present)} request ids",
    ]
    for request_id in present:
        request = EMS_AUTHORITY_REQUESTS[request_id]
        own = [row for row in rows if row["request_id"] == request_id]
        lines += [
            "",
            f"## {request_id}",
            "",
            f"- Gap: {request['gap']}",
            f"- Missing authority: {request['missing_authority']}",
            "- Evidence:",
        ]
        for path in request["evidence_paths"]:
            if path not in blobs:
                raise ProfileConditionError(f"the map records no blob for {path}")
            lines.append(f"  - `{ems_commit}:{path}:{blobs[path]}`")
        if request["facts"]:
            _require_rendered_facts(facts, request["facts"])
            lines.append("- EMS facts at the pin:")
            lines += [
                f"  - `{name}`: `{json.dumps(facts[name], sort_keys=True)}`"
                for name in request["facts"]
            ]
        lines.append(f"- Rows: {len(own)}")
        if request_id == "EMSREQ-APPLIC-RULES":
            lines += [
                "",
                "### Hayes-side contract fact (not an EMS ask)",
                "",
                _hayes_contract_fact(map_record),
            ]
        lines += ["", "| control | condition | candidate of |", "|---|---|---|"]
        lines += [
            f"| {row['control']} | {row['condition']} | "
            f"{', '.join(row['candidate_of']) or 'none'} |"
            for row in own
        ]
    lines.append("")
    return "\n".join(lines)
