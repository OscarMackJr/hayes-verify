"""PROFILE-01/02: the pure Phase 23 condition-map core, over synthetic data only.

Nothing in this file reads the real EMS pin or the real Hayes tree. D23-08 requires the membership
rule to be written down, as a named function, before the map is computed over real data; plan
23-02 is the first real computation, so every row here is built by hand, and the synthetic ids are
EMS-CTRL-901..907.

The sources dict `_synthetic_sources` builds carries exactly the keys DEMO-0's pure `_evaluate_*`
functions read (23-RESEARCH.md § Condition derivation), so conditions 1, 3, 4, 5, 6 and 7-10 go
through those functions unchanged. Condition 2 comes only from the resolver record the test hands
in (D23-02). `_synthetic_map` returns seven hand-built rows directly, without the evaluators, so
the six membership rules are observed against literal pre-registered sets.

Functions are reached through the module object (`conditions.owner_for`), never through a `from`
import of the function, so an in-memory rebinding by a scratch plugin is observed (override 30).

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_conditions.py
"""

from __future__ import annotations

import inspect
import random
import re
from typing import Final

import pytest

from hayes_verify import demo0_control_support_matrix as d0
from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_profile_conditions as conditions

_CATALOG_PATH: Final[str] = d0.PUBLISHED_EMS_SOURCE_PATHS[0]
_SCOPE_PATH: Final[str] = d0.PUBLISHED_EMS_SOURCE_PATHS[1]
_SCOPE_REGISTRY_PATH: Final[str] = d0.PUBLISHED_EMS_SOURCE_PATHS[2]
_ARCHIVE_PATH: Final[str] = d0.PUBLISHED_EMS_SOURCE_PATHS[3]

_SYNTHETIC_FAMILY: Final[str] = "synthetic_family"
_SYNTHETIC_EMS_COMMIT: Final[str] = "0" * 40
_SYNTHETIC_BLOB: Final[str] = "1" * 40

_EMS: Final[str] = "EMS_AUTHORITY"
_HAYES: Final[str] = "HAYES_BUILD"
_TARGET: Final[str] = "TARGET_GATE"

_HEX64: Final[re.Pattern[str]] = re.compile(r"^[0-9a-f]{64}$")


# ---------------------------------------------------------------------------------------------
# Synthetic builders (pure)
# ---------------------------------------------------------------------------------------------


def _ems_source(parsed: object) -> dict:
    return {"admitted": True, "refusal_reason": None, "parsed": parsed}


def _synthetic_sources(rows: tuple[tuple[str, str, str], ...]) -> dict:
    """A DEMO-0-shaped sources dict for `rows` of `(control_id, catalog evidence_authority,
    scope-registry evidence_authority)`.

    Every control has a matching name in the catalog and the wave2d scope (condition 1
    DEMONSTRATED) and the same `scope` in both scope-bearing documents, so condition 3 is
    DEMONSTRATED exactly when the two `evidence_authority` texts agree. Every registry row is
    `supported: true` with `implementation_state: "PLANNED"` and a header that agrees with the
    rows, so condition 5 is NOT_DEMONSTRATED; no rules file and no test module is admitted, so
    conditions 4 and 7-10 are NOT_DEMONSTRATED.
    """
    catalog = {
        "controls": [
            {
                "control_id": control_id,
                "control_name": f"Synthetic control {control_id}",
                "scope": "REPOSITORY",
                "evidence_authority": catalog_text,
            }
            for control_id, catalog_text, _ in rows
        ]
    }
    scope = {
        "controls": [
            {"control_id": control_id, "control_name": f"Synthetic control {control_id}"}
            for control_id, _, _ in rows
        ]
    }
    scope_registry = {
        "controls": [
            {
                "control_id": control_id,
                "scope": "REPOSITORY",
                "evidence_authority": registry_text,
            }
            for control_id, _, registry_text in rows
        ]
    }
    archive = {"controls": [{"control_id": control_id} for control_id, _, _ in rows]}
    registry_parsed = {
        "implementation_state_counts": {"PLANNED": len(rows)},
        "controls": {
            control_id: {
                "family": _SYNTHETIC_FAMILY,
                "supported": True,
                "implementation_state": "PLANNED",
            }
            for control_id, _, _ in rows
        },
    }
    code_entry = {"exists": True, "admitted": True, "refusal_reason": None}
    return {
        "ems_sources": {
            _CATALOG_PATH: _ems_source(catalog),
            _SCOPE_PATH: _ems_source(scope),
            _SCOPE_REGISTRY_PATH: _ems_source(scope_registry),
            _ARCHIVE_PATH: _ems_source(archive),
        },
        "registry": {
            "path": d0.PUBLISHED_REGISTRY_PATH,
            "admitted": True,
            "refusal_reason": None,
            "parsed": registry_parsed,
        },
        "registry_header_findings": d0.registry_header_findings(
            registry_parsed, source_path=d0.PUBLISHED_REGISTRY_PATH
        ),
        "evaluator_code": {
            "registry_module": {"path": "synthetic/registry_module.py", **code_entry},
            "package_init": {"path": "synthetic/__init__.py", **code_entry},
            "family_modules": {
                _SYNTHETIC_FAMILY: {"path": "synthetic/synthetic_family.py", **code_entry}
            },
        },
        "rules_files": {"by_family": {}, "published_paths": []},
        "test_evidence": {"by_family": {}},
    }


def _resolver_record(control_id: str, *, applicability: str, code: str) -> dict:
    return {
        "control_id": control_id,
        "applicability": applicability,
        "code": code,
        "applicability_rule_citations": [
            {"ems_commit": _SYNTHETIC_EMS_COMMIT, "path": _ARCHIVE_PATH, "blob": _SYNTHETIC_BLOB}
        ],
    }


def _unresolved_record(control_id: str) -> dict:
    return _resolver_record(
        control_id,
        applicability=resolution.APPLICABILITY_UNRESOLVED,
        code=resolution.EMS_NOT_APPLICABLE_RULE_ABSENT,
    )


_TRACER_ROWS: Final[tuple[tuple[str, str, str], ...]] = (
    ("EMS-CTRL-902", "Repository evidence", "Repository evidence"),
    ("EMS-CTRL-906", "Repository evidence", "Platform evidence"),
)
_TRACER_IDS: Final[tuple[str, ...]] = tuple(row[0] for row in _TRACER_ROWS)


def _tracer_map() -> tuple[dict, ...]:
    return conditions.condition_map_from_sources(
        control_ids=_TRACER_IDS,
        sources=_synthetic_sources(_TRACER_ROWS),
        resolver_records=tuple(_unresolved_record(control_id) for control_id in _TRACER_IDS),
    )


# One synthetic reason per (condition, status) the hand-built map uses.
_DEMONSTRATED_REASON: Final[dict[str, str]] = {
    "1": "IDENTITY_CONFIRMED",
    "2": "RESOLVED_APPLICABLE",
    "3": "EVIDENCE_AUTHORITY_AGREED",
    "4": "ROUTE_RULES_ENTRY_PRESENT",
    "5": "EVALUATOR_CONFIRMED",
    "6": "SYNTHETIC_TARGET_CLASS_DEFINED",
    "7": "NAMED_TEST_ADMITTED",
    "8": "NAMED_TEST_ADMITTED",
    "9": "NAMED_TEST_ADMITTED",
    "10": "NAMED_TEST_ADMITTED",
}
_NOT_DEMONSTRATED_REASON: Final[dict[str, str]] = {
    "2": "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "4": "ROUTE_NO_ADMITTED_RULES_FILE",
    "5": "REGISTRY_ROW_NOT_IMPLEMENTED",
    "6": "TARGET_CLASS_UNDEFINED",
    "7": "NO_ADMITTED_NAMED_TEST",
    "8": "NO_ADMITTED_NAMED_TEST",
    "9": "NO_ADMITTED_NAMED_TEST",
    "10": "NO_ADMITTED_NAMED_TEST",
}
_FAILED_REASON: Final[dict[str, str]] = {
    "3": "EVIDENCE_AUTHORITY_SOURCES_DISAGREE",
    "5": "REGISTRY_DECLARES_UNSUPPORTED",
}
_LITERAL_OWNER: Final[dict[str, str]] = {
    "1": _EMS,
    "2": _EMS,
    "3": _EMS,
    "4": _HAYES,
    "5": _HAYES,
    "6": _TARGET,
    "7": _HAYES,
    "8": _HAYES,
    "9": _HAYES,
    "10": _HAYES,
}
_ALL_KEYS: Final[tuple[str, ...]] = tuple(str(n) for n in range(1, 11))
_TYPICAL_GAPS: Final[tuple[str, ...]] = ("2", "4", "5", "6", "7", "8", "9", "10")

# (id, non-DEMONSTRATED keys, FAILED keys, catalog evidence_authority text): the plan's table.
_SYNTHETIC_MAP_SPEC: Final[tuple[tuple[str, tuple[str, ...], tuple[str, ...], str], ...]] = (
    ("EMS-CTRL-901", (), (), "Repository evidence"),
    ("EMS-CTRL-902", _TYPICAL_GAPS, (), "Repository evidence"),
    ("EMS-CTRL-903", _TYPICAL_GAPS, (), "Platform evidence"),
    ("EMS-CTRL-904", _TYPICAL_GAPS, (), "Service evidence"),
    ("EMS-CTRL-905", _TYPICAL_GAPS, ("5",), "Repository evidence"),
    ("EMS-CTRL-906", ("3", *_TYPICAL_GAPS), ("3",), "Repository evidence"),
    ("EMS-CTRL-907", ("4", "6"), (), "Repository evidence"),
)


def _cell(key: str, gaps: tuple[str, ...], failed: tuple[str, ...]) -> dict:
    if key in failed:
        return {
            "status": "FAILED",
            "reason_codes": [_FAILED_REASON[key]],
            "evidence": [f"synthetic:{key}"],
            "owner": _LITERAL_OWNER[key],
        }
    if key in gaps:
        return {
            "status": "NOT_DEMONSTRATED",
            "reason_codes": [_NOT_DEMONSTRATED_REASON[key]],
            "evidence": [f"synthetic:{key}"],
            "owner": _LITERAL_OWNER[key],
        }
    return {
        "status": "DEMONSTRATED",
        "reason_codes": [_DEMONSTRATED_REASON[key]],
        "evidence": [f"synthetic:{key}"],
        "owner": None,
    }


def _synthetic_map() -> tuple[dict, ...]:
    """The seven hand-built rows of the plan's table, built directly, with no evaluator called."""
    return tuple(
        {
            "control_id": control_id,
            "ems_evidence_authority": text,
            "conditions": {key: _cell(key, gaps, failed) for key in _ALL_KEYS},
        }
        for control_id, gaps, failed, text in _SYNTHETIC_MAP_SPEC
    )


# ---------------------------------------------------------------------------------------------
# Task 1 items
# ---------------------------------------------------------------------------------------------


def test_a_synthetic_source_set_flows_from_the_demo0_evaluators_to_a_candidate_digest() -> None:
    """The tracer: a two-control synthetic sources dict flows through DEMO-0's pure evaluators and
    one resolver record per control into map rows with owners, through the R1 rule, into candidate
    controls and the controls digest."""
    condition_map = _tracer_map()
    assert [row["control_id"] for row in condition_map] == list(_TRACER_IDS)

    first, second = condition_map
    assert first["ems_evidence_authority"] == "Repository evidence"
    first_cells = first["conditions"]
    assert list(first_cells) == list(_ALL_KEYS)
    assert first_cells["1"]["status"] == d0.DEMONSTRATED
    assert first_cells["1"]["reason_codes"] == [d0.IDENTITY_CONFIRMED]
    assert first_cells["1"]["owner"] is None
    assert first_cells["3"]["status"] == d0.DEMONSTRATED
    assert first_cells["3"]["reason_codes"] == [d0.EVIDENCE_AUTHORITY_AGREED]
    expected_gaps = {
        "2": ([resolution.EMS_NOT_APPLICABLE_RULE_ABSENT], _EMS),
        "4": ([d0.ROUTE_NO_ADMITTED_RULES_FILE], _HAYES),
        "5": ([d0.REGISTRY_ROW_NOT_IMPLEMENTED], _HAYES),
        "6": ([d0.TARGET_CLASS_UNDEFINED], _TARGET),
        "7": ([d0.NO_ADMITTED_NAMED_TEST], _HAYES),
        "8": ([d0.NO_ADMITTED_NAMED_TEST], _HAYES),
        "9": ([d0.NO_ADMITTED_NAMED_TEST], _HAYES),
        "10": ([d0.NO_ADMITTED_NAMED_TEST], _HAYES),
    }
    for key, (reasons, owner) in expected_gaps.items():
        cell = first_cells[key]
        assert cell["status"] == d0.NOT_DEMONSTRATED, key
        assert cell["reason_codes"] == reasons, key
        assert cell["owner"] == owner, key

    second_three = second["conditions"]["3"]
    assert second_three["status"] == d0.FAILED
    assert second_three["reason_codes"] == [d0.EVIDENCE_AUTHORITY_SOURCES_DISAGREE]
    assert second_three["owner"] == _EMS

    admitted = conditions.candidate_control_ids(condition_map, rule="R1")
    assert admitted == ("EMS-CTRL-902",)

    controls = conditions.candidate_controls(condition_map, rule="R1")
    assert [control["control_id"] for control in controls] == ["EMS-CTRL-902"]
    assert controls[0]["evidence_source_classes"] == ["EMS_REPOSITORY_EVIDENCE"]

    digest = conditions.profile_controls_digest(controls)
    assert _HEX64.match(digest), digest
    assert digest == contracts.document_sha256({"controls": controls})


def test_condition_two_follows_the_resolver_record_it_is_given() -> None:
    """D23-02: condition 2's status, reasons and evidence come only from the resolver record."""
    rows = (("EMS-CTRL-902", "Repository evidence", "Repository evidence"),)
    sources = _synthetic_sources(rows)

    unresolved = conditions.condition_map_from_sources(
        control_ids=("EMS-CTRL-902",),
        sources=sources,
        resolver_records=(_unresolved_record("EMS-CTRL-902"),),
    )[0]["conditions"]["2"]
    assert unresolved["status"] == d0.NOT_DEMONSTRATED
    assert unresolved["reason_codes"] == [resolution.EMS_NOT_APPLICABLE_RULE_ABSENT]
    assert unresolved["evidence"] == [
        f"{_SYNTHETIC_EMS_COMMIT}:{_ARCHIVE_PATH}:{_SYNTHETIC_BLOB}"
    ]
    assert unresolved["owner"] == _EMS

    other_code = conditions.condition_map_from_sources(
        control_ids=("EMS-CTRL-902",),
        sources=sources,
        resolver_records=(
            _resolver_record(
                "EMS-CTRL-902",
                applicability=resolution.APPLICABILITY_UNRESOLVED,
                code=resolution.TARGET_CLASSIFICATION_UNKNOWN,
            ),
        ),
    )[0]["conditions"]["2"]
    assert other_code["reason_codes"] == [resolution.TARGET_CLASSIFICATION_UNKNOWN]

    applicable = conditions.condition_map_from_sources(
        control_ids=("EMS-CTRL-902",),
        sources=sources,
        resolver_records=(
            _resolver_record(
                "EMS-CTRL-902",
                applicability=resolution.APPLICABLE,
                code=resolution.RESOLVED_APPLICABLE,
            ),
        ),
    )[0]["conditions"]["2"]
    assert applicable["status"] == d0.DEMONSTRATED
    assert applicable["reason_codes"] == [resolution.RESOLVED_APPLICABLE]
    assert applicable["owner"] is None

    with pytest.raises(conditions.ProfileConditionError):
        conditions.condition_map_from_sources(
            control_ids=("EMS-CTRL-902",), sources=sources, resolver_records=()
        )
    with pytest.raises(conditions.ProfileConditionError):
        conditions.condition_map_from_sources(
            control_ids=("EMS-CTRL-902",),
            sources=sources,
            resolver_records=(
                _unresolved_record("EMS-CTRL-902"),
                _unresolved_record("EMS-CTRL-902"),
            ),
        )


def test_the_pure_core_never_calls_demo0_condition_two_or_evaluate_conditions(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """D23-02, D23-06: with DEMO-0's own condition-2 function and its all-ten wrapper rebound to
    raise, the pure core still returns the same map."""
    baseline = _tracer_map()

    def _raiser(*args: object, **kwargs: object) -> dict:
        raise AssertionError("the Phase 23 core reached a forbidden DEMO-0 function")

    monkeypatch.setattr(d0, "_evaluate_applicability_condition", _raiser, raising=True)
    monkeypatch.setattr(d0, "evaluate_conditions", _raiser, raising=True)
    assert _tracer_map() == baseline


@pytest.mark.parametrize(
    ("rule", "expected"),
    [
        ("R0", {"901"}),
        ("R1", {"901", "902", "903", "904", "907"}),
        ("R2", {"901", "902", "903", "907"}),
        ("R2P", {"901", "902", "907"}),
        ("R3", {"901", "902", "903", "904", "905", "907"}),
        ("R4", {"901", "907"}),
    ],
)
def test_each_membership_rule_admits_its_pre_registered_synthetic_set(
    rule: str, expected: set[str]
) -> None:
    """D23-08: each rule admits exactly the set pre-registered in 23-01-PLAN.md, over the
    hand-built map, and returns it sorted."""
    admitted = conditions.candidate_control_ids(_synthetic_map(), rule=rule)
    assert admitted == tuple(sorted(f"EMS-CTRL-{suffix}" for suffix in expected))


def test_the_controls_digest_omits_control_version_and_ignores_key_order() -> None:
    """D23-10, D23-11: filling `control_version` after the ruling cannot move the ruled digest, and
    neither can the dict key order of any control."""
    controls = conditions.candidate_controls(_synthetic_map(), rule="R1")
    digest = conditions.profile_controls_digest(controls)
    assert digest == contracts.document_sha256({"controls": controls})

    versioned = [{**control, "control_version": "1.0.0"} for control in controls]
    assert conditions.profile_controls_digest(versioned) == digest

    reordered = [dict(reversed(list(control.items()))) for control in versioned]
    assert list(reordered[0]) != list(controls[0])
    assert conditions.profile_controls_digest(reordered) == digest


def test_candidate_controls_are_profiled_controls_once_a_version_is_filled() -> None:
    """D23-10, D23-12, D23-13, D23-14: the C2 `profiled_control` shape with `control_version`
    omitted, forward-declared Hayes binding ids, `UNSUPPORTED` and no triggers, sorted by id."""
    controls = conditions.candidate_controls(_synthetic_map(), rule="R1")
    ids = [control["control_id"] for control in controls]
    assert ids == sorted(ids)
    assert ids == ["EMS-CTRL-901", "EMS-CTRL-902", "EMS-CTRL-903", "EMS-CTRL-904", "EMS-CTRL-907"]

    expected_keys = {
        "control_id",
        "evidence_source_classes",
        "collector_id",
        "evaluator_id",
        "when_authority_absent",
        "human_review_triggers",
    }
    for control in controls:
        assert set(control) == expected_keys, control
        slug = control["control_id"].lower().replace("-", "_")
        assert control["collector_id"] == "hayes.collector." + slug
        assert control["evaluator_id"] == "hayes.evaluator." + slug
        assert not control["collector_id"].startswith("fixture.")
        assert not control["evaluator_id"].startswith("fixture.")
        assert control["when_authority_absent"] == "UNSUPPORTED"
        assert control["human_review_triggers"] == []
        errors = contracts.definition_errors(
            contracts.SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME,
            "profiled_control",
            {**control, "control_version": "1.0.0"},
        )
        assert errors == [], (control["control_id"], errors)

    classes = [control["evidence_source_classes"] for control in controls]
    assert classes == [
        ["EMS_REPOSITORY_EVIDENCE"],
        ["EMS_REPOSITORY_EVIDENCE"],
        ["EMS_PLATFORM_EVIDENCE"],
        ["EMS_SERVICE_EVIDENCE"],
        ["EMS_REPOSITORY_EVIDENCE"],
    ]


# ---------------------------------------------------------------------------------------------
# Task 2 items: owner closure, exclusion completeness, the rule's shape
# ---------------------------------------------------------------------------------------------


def test_every_non_demonstrated_condition_gets_exactly_one_owner_from_the_closed_vocabulary() -> (
    None
):
    """D23-07: every (condition, reason) pair in the closed per-condition sets maps to exactly one
    owner in the three-member vocabulary, DEMONSTRATED maps to `None`, condition 6 is owned by the
    target gate, and every non-DEMONSTRATED cell of the tracer map carries one owner."""
    known = conditions.KNOWN_NON_DEMONSTRATED_REASONS
    assert tuple(known) == d0.CONDITION_KEYS
    assert conditions.CONDITION_OWNERS == (_EMS, _HAYES, _TARGET)
    assert conditions.OWNER_BY_CONDITION == _LITERAL_OWNER
    assert conditions.OWNER_BY_CONDITION["6"] == _TARGET

    owners_seen: set[str] = set()
    for key, reasons in known.items():
        assert reasons, key
        for reason in sorted(reasons):
            for status in (d0.NOT_DEMONSTRATED, d0.FAILED):
                owner = conditions.owner_for(key, status, [reason])
                assert owner in conditions.CONDITION_OWNERS, (key, reason, owner)
                assert owner == _LITERAL_OWNER[key], (key, reason, owner)
                owners_seen.add(owner)
        assert conditions.owner_for(key, d0.DEMONSTRATED, []) is None
    assert owners_seen == set(conditions.CONDITION_OWNERS)

    for row in _tracer_map():
        for key, cell in row["conditions"].items():
            if cell["status"] == d0.DEMONSTRATED:
                assert cell["owner"] is None, (row["control_id"], key)
            else:
                assert cell["owner"] in conditions.CONDITION_OWNERS, (row["control_id"], key)


def test_an_unknown_reason_or_condition_raises_rather_than_defaulting() -> None:
    """D23-07: a reason the closed set does not name, or a condition key outside `"1"`..`"10"`,
    raises `ProfileConditionError`; nothing defaults to an owner."""
    with pytest.raises(conditions.ProfileConditionError):
        conditions.owner_for("4", d0.NOT_DEMONSTRATED, ["SYNTHETIC_UNKNOWN_REASON"])
    with pytest.raises(conditions.ProfileConditionError):
        conditions.owner_for("11", d0.NOT_DEMONSTRATED, [d0.NO_ADMITTED_NAMED_TEST])


def test_the_owner_reason_closure_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30: the real module raises on the planted reason; with `_reason_known` rebound to
    accept everything, the same call returns `HAYES_BUILD`, so the closure is what refuses."""
    with pytest.raises(conditions.ProfileConditionError):
        conditions.owner_for("4", d0.NOT_DEMONSTRATED, ["SYNTHETIC_UNKNOWN_REASON"])

    monkeypatch.setattr(
        conditions, "_reason_known", lambda condition_key, reason: True, raising=True
    )
    owner = conditions.owner_for("4", d0.NOT_DEMONSTRATED, ["SYNTHETIC_UNKNOWN_REASON"])
    assert owner == _HAYES


def test_the_membership_rule_is_mechanical_over_row_order() -> None:
    """D23-08: the same map always gives the same sorted candidate set, whatever the row order."""
    rows = list(_synthetic_map())
    assert conditions.MEMBERSHIP_RULES == ("R0", "R1", "R2", "R2P", "R3", "R4")
    for rule in conditions.MEMBERSHIP_RULES:
        expected = conditions.candidate_control_ids(rows, rule=rule)
        assert expected == tuple(sorted(expected)), rule
        assert conditions.candidate_control_ids(tuple(reversed(rows)), rule=rule) == expected
        for seed in range(5):
            shuffled = list(rows)
            random.Random(seed).shuffle(shuffled)
            assert conditions.candidate_control_ids(shuffled, rule=rule) == expected, (rule, seed)


def test_the_membership_rule_takes_only_the_map_and_a_closed_rule_id() -> None:
    """D23-08: the rule function's signature is exactly `(condition_map, *, rule)` with no
    defaults, so nothing but the map and a rule id can reach it; an id outside the closed six
    raises."""
    parameters = list(inspect.signature(conditions.candidate_control_ids).parameters.values())
    assert [(parameter.name, parameter.kind) for parameter in parameters] == [
        ("condition_map", inspect.Parameter.POSITIONAL_OR_KEYWORD),
        ("rule", inspect.Parameter.KEYWORD_ONLY),
    ]
    assert all(parameter.default is inspect.Parameter.empty for parameter in parameters)
    assert set(conditions.MEMBERSHIP_RULE_TEXT) == set(conditions.MEMBERSHIP_RULES)

    with pytest.raises(conditions.ProfileConditionError):
        conditions.candidate_control_ids(_synthetic_map(), rule="R5")
    with pytest.raises(conditions.ProfileConditionError):
        conditions.candidate_controls(_synthetic_map(), rule="R5")


def test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner() -> None:
    """D23-08: under R1 the synthetic map excludes 905 with eight blocking entries and 906 with
    nine, each naming condition, status and owner in declared order; under every rule the admitted
    and excluded ids partition the map, and each excluded control lists every blocker, never only
    the first."""
    excluded = conditions.excluded_controls(_synthetic_map(), rule="R1")
    assert [entry["control_id"] for entry in excluded] == ["EMS-CTRL-905", "EMS-CTRL-906"]
    by_id = {entry["control_id"]: entry for entry in excluded}
    for entry in excluded:
        assert set(entry) == {"control_id", "blocking_conditions"}

    expected_905 = [
        {
            "condition": key,
            "status": "FAILED" if key == "5" else "NOT_DEMONSTRATED",
            "owner": _LITERAL_OWNER[key],
        }
        for key in ("2", "4", "5", "6", "7", "8", "9", "10")
    ]
    expected_906 = [
        {
            "condition": key,
            "status": "FAILED" if key == "3" else "NOT_DEMONSTRATED",
            "owner": _LITERAL_OWNER[key],
        }
        for key in ("2", "3", "4", "5", "6", "7", "8", "9", "10")
    ]
    assert len(by_id["EMS-CTRL-905"]["blocking_conditions"]) == 8
    assert by_id["EMS-CTRL-905"]["blocking_conditions"] == expected_905
    assert len(by_id["EMS-CTRL-906"]["blocking_conditions"]) == 9
    assert by_id["EMS-CTRL-906"]["blocking_conditions"] == expected_906

    rows = {row["control_id"]: row for row in _synthetic_map()}
    for rule in conditions.MEMBERSHIP_RULES:
        admitted = set(conditions.candidate_control_ids(tuple(rows.values()), rule=rule))
        entries = conditions.excluded_controls(tuple(rows.values()), rule=rule)
        excluded_ids = [entry["control_id"] for entry in entries]
        assert excluded_ids == sorted(excluded_ids), rule
        assert admitted.isdisjoint(excluded_ids), rule
        assert admitted | set(excluded_ids) == set(rows), rule
        for entry in entries:
            cells = rows[entry["control_id"]]["conditions"]
            expected = [
                {"condition": key, "status": cell["status"], "owner": cell["owner"]}
                for key, cell in cells.items()
                if cell["status"] != "DEMONSTRATED"
            ]
            assert entry["blocking_conditions"] == expected, (rule, entry["control_id"])


def test_every_ems_evidence_authority_text_maps_to_one_schema_valid_class() -> None:
    """D23-12: the six catalog texts map to six distinct tokens, each a schema-valid
    `evidence_source_class`; an unknown text raises."""
    texts = (
        "Application evidence",
        "EMS evidence",
        "Organizational evidence",
        "Platform evidence",
        "Repository evidence",
        "Service evidence",
    )
    assert tuple(conditions.EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT) == texts
    tokens = [conditions.evidence_source_class_for(text) for text in texts]
    assert tokens == sorted(tokens)
    assert len(set(tokens)) == 6
    for text, token in zip(texts, tokens, strict=True):
        assert token == "EMS_" + text.upper().replace(" ", "_")
        errors = contracts.definition_errors(
            contracts.CONTRACT_DEFS_SCHEMA_NAME, "evidence_source_class", token
        )
        assert errors == [], (token, errors)

    for unknown in ("Unknown evidence", "repository evidence", None):
        with pytest.raises(conditions.ProfileConditionError):
            conditions.evidence_source_class_for(unknown)


def test_the_controls_digest_moves_when_any_ruled_field_moves() -> None:
    """D23-10, D23-16: changing any one of the six non-version keys of one control moves the
    digest the ruling binds."""
    controls = conditions.candidate_controls(_synthetic_map(), rule="R1")
    digest = conditions.profile_controls_digest(controls)
    changes = {
        "control_id": "EMS-CTRL-999",
        "evidence_source_classes": ["EMS_SERVICE_EVIDENCE"],
        "collector_id": "hayes.collector.other",
        "evaluator_id": "hayes.evaluator.other",
        "when_authority_absent": "HUMAN_REVIEW_REQUIRED",
        "human_review_triggers": ["SYNTHETIC_TRIGGER"],
    }
    assert set(changes) == set(controls[0])
    for key, value in changes.items():
        assert controls[0][key] != value, key
        moved = [{**controls[0], key: value}, *controls[1:]]
        assert conditions.profile_controls_digest(moved) != digest, key
