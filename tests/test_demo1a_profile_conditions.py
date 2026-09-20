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

import ast
import collections
import inspect
import random
import re
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo0_control_support_matrix as d0
from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_conditions as conditions

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"

# The Hayes commit conditions 4, 5 and 7-10 are read at (23-02-PLAN.md, research A4): the
# research commit. The module takes it as a required parameter and never resolves HEAD (D23-04).
HAYES_CONDITION_COMMIT: Final[str] = "23094e6877a3a12e81c5facfd2c1212563a38d11"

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


# ---------------------------------------------------------------------------------------------
# 23-02 Task 1 items: the pin binding, runtime condition 2, the real-pin map, strict loaders
# ---------------------------------------------------------------------------------------------

_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"

# The six reader functions a git read at the entry point would go through first.
_SPIED_READER_FUNCTIONS: Final[tuple[str, ...]] = (
    "walk_blobs",
    "read_commit",
    "read_tree",
    "read_blob_bytes",
    "repository_root_confirmed",
    "is_ancestor",
)


class _GitReadAttempted(Exception):
    """Raised by the reader spy the moment any git read is attempted. Deliberately not a
    `GitReadError`, so nothing in the module can catch it as a read failure."""


class _ReaderSpyCall:
    """One spied reader function: records its own name, then raises `_GitReadAttempted`."""

    def __init__(self, name: str, calls: list[str]) -> None:
        self.name = name
        self.calls = calls

    def __call__(self, *args: object, **kwargs: object) -> object:
        self.calls.append(self.name)
        raise _GitReadAttempted(self.name)


def _spy_on_reader(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """Rebind the six reader functions on the reader module to recorders; return the call list."""
    calls: list[str] = []
    for name in _SPIED_READER_FUNCTIONS:
        monkeypatch.setattr(reader, name, _ReaderSpyCall(name, calls), raising=True)
    return calls


def _call_entry(ems_commit: object) -> dict:
    return conditions.condition_map_at_confirmed_pin(
        ems_commit=ems_commit,
        ems_repository_root=EMS_ROOT,
        hayes_commit=HAYES_CONDITION_COMMIT,
        hayes_repository_root=REPO_ROOT,
    )


@pytest.fixture(scope="module")
def real_map() -> dict:
    """The one real computation of this file: the map at the confirmed pin and the pinned Hayes
    commit, shared by the read-only real-pin items."""
    return conditions.condition_map_at_confirmed_pin(
        ems_commit=resolution.CONFIRMED_EMS_PIN,
        ems_repository_root=EMS_ROOT,
        hayes_commit=HAYES_CONDITION_COMMIT,
        hayes_repository_root=REPO_ROOT,
    )


@pytest.mark.parametrize(
    "ems_commit",
    [
        "23094e6877a3a12e81c5facfd2c1212563a38d11",
        "62A8955DC28D9458CD1167FAD314926E057C31FC",
        "62a8955dc28d",
        "HEAD",
        "62a8955dc28d9458cd1167fad314926e057c31fc\n",
    ],
    ids=["hayes_commit", "upper", "abbreviated", "head", "trailing_newline"],
)
def test_the_condition_map_refuses_an_ems_commit_other_than_the_confirmed_pin(
    ems_commit: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D23-01, T-23-10: any EMS commit but the developer-confirmed pin is refused with
    `ProfileConditionPreconditionError` before any git read -- the reader spy records nothing."""
    assert ems_commit != resolution.CONFIRMED_EMS_PIN
    calls = _spy_on_reader(monkeypatch)
    with pytest.raises(conditions.ProfileConditionPreconditionError):
        _call_entry(ems_commit)
    assert calls == []


def test_the_confirmed_pin_refusal_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30: the real module refuses `HEAD` with zero reader calls; with
    `_require_confirmed_pin` rebound to a no-op, the same call reaches the reader, so the pin
    check is what stops it."""
    calls = _spy_on_reader(monkeypatch)
    with pytest.raises(conditions.ProfileConditionPreconditionError):
        _call_entry("HEAD")
    assert calls == []

    monkeypatch.setattr(
        conditions, "_require_confirmed_pin", lambda ems_commit: None, raising=True
    )
    with pytest.raises(_GitReadAttempted):
        _call_entry("HEAD")
    assert calls != []


def test_the_condition_map_entry_point_has_no_default_and_no_bypass_parameter() -> None:
    """D23-01: exactly four keyword-only parameters, none defaulted, no catch-all; an unknown
    keyword is a `TypeError`, so there is no bypass to pass."""
    parameters = list(
        inspect.signature(conditions.condition_map_at_confirmed_pin).parameters.values()
    )
    assert [(parameter.name, parameter.kind) for parameter in parameters] == [
        ("ems_commit", inspect.Parameter.KEYWORD_ONLY),
        ("ems_repository_root", inspect.Parameter.KEYWORD_ONLY),
        ("hayes_commit", inspect.Parameter.KEYWORD_ONLY),
        ("hayes_repository_root", inspect.Parameter.KEYWORD_ONLY),
    ]
    assert all(parameter.default is inspect.Parameter.empty for parameter in parameters)
    with pytest.raises(TypeError):
        conditions.condition_map_at_confirmed_pin(
            ems_commit=_PIN,
            ems_repository_root=EMS_ROOT,
            hayes_commit=HAYES_CONDITION_COMMIT,
            hayes_repository_root=REPO_ROOT,
            skip_pin_check=True,
        )


class _ResolverRecorder:
    """Stands in for `resolve_every_control`: records its keyword arguments and returns whatever
    records it currently holds."""

    def __init__(self, records: tuple[dict, ...]) -> None:
        self.records = records
        self.calls: list[dict] = []

    def __call__(self, **kwargs: object) -> tuple[dict, ...]:
        self.calls.append(dict(kwargs))
        return self.records


def _synthetic_ems_adapter_output(synthetic: dict) -> dict:
    return {
        path: {
            "path": path,
            "blob": _SYNTHETIC_BLOB,
            "sha256": "2" * 64,
            "classification": "PUBLISHED",
            **source,
        }
        for path, source in synthetic["ems_sources"].items()
    }


def _synthetic_hayes_adapter_output(synthetic: dict) -> dict:
    hayes = {key: value for key, value in synthetic.items() if key != "ems_sources"}
    hayes["provenance"] = {
        "registry_blob": _SYNTHETIC_BLOB,
        "rules_file_paths": [],
        "test_modules_importing_evaluator_families": [],
        "scan_errors": [],
    }
    return hayes


def test_condition_two_is_read_from_the_resolver_at_run_time(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """D23-02, T-23-11: with both adapters rebound to synthetic sources and the resolver rebound
    to a recorder, the recorder is called with the confirmed pin, and swapping the records it
    returns moves condition 2 of the map. No git read happens."""
    synthetic = _synthetic_sources(_TRACER_ROWS)
    ems_output = _synthetic_ems_adapter_output(synthetic)
    hayes_output = _synthetic_hayes_adapter_output(synthetic)
    monkeypatch.setattr(
        conditions,
        "_ems_sources_at_confirmed_pin",
        lambda *, ems_repository_root: ems_output,
        raising=True,
    )
    monkeypatch.setattr(
        conditions,
        "_hayes_sources_at",
        lambda *, hayes_commit, hayes_repository_root: hayes_output,
        raising=True,
    )
    recorder = _ResolverRecorder(tuple(_unresolved_record(cid) for cid in _TRACER_IDS))
    monkeypatch.setattr(resolution, "resolve_every_control", recorder, raising=True)
    calls = _spy_on_reader(monkeypatch)

    first = _call_entry(_PIN)
    assert len(recorder.calls) == 1
    assert recorder.calls[0]["ems_commit"] == resolution.CONFIRMED_EMS_PIN
    assert [row["control_id"] for row in first["rows"]] == list(_TRACER_IDS)
    first_two = first["rows"][0]["conditions"]["2"]
    assert first_two["status"] == d0.NOT_DEMONSTRATED
    assert first_two["reason_codes"] == [resolution.EMS_NOT_APPLICABLE_RULE_ABSENT]

    recorder.records = (
        _resolver_record(
            "EMS-CTRL-902", applicability=resolution.APPLICABLE, code=resolution.RESOLVED_APPLICABLE
        ),
        _unresolved_record("EMS-CTRL-906"),
    )
    second = _call_entry(_PIN)
    assert len(recorder.calls) == 2
    assert recorder.calls[1]["ems_commit"] == resolution.CONFIRMED_EMS_PIN
    second_two = second["rows"][0]["conditions"]["2"]
    assert second_two["status"] == d0.DEMONSTRATED
    assert second_two["reason_codes"] == [resolution.RESOLVED_APPLICABLE]
    assert second_two["owner"] is None
    assert second["rows"][1]["conditions"]["2"] == first["rows"][1]["conditions"]["2"]
    assert calls == []


def _resolver_code_literals(path: Path) -> list[str]:
    """Every string constant in `path` that is one of the resolver's `RESOLUTION_CODES`."""
    codes = set(resolution.RESOLUTION_CODES)
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value in codes
    ]


def test_the_module_carries_no_resolver_code_literal() -> None:
    """D23-02: no string constant in the module is one of the resolver's `RESOLUTION_CODES`, so
    condition 2 cannot be written as a literal. The same scan finds the codes in the resolver's
    own source, so a clean result is not a scan that can find nothing."""
    module_path = Path(conditions.__file__).resolve()
    assert module_path.is_relative_to(REPO_ROOT), module_path
    assert _resolver_code_literals(module_path) == []
    assert _resolver_code_literals(Path(resolution.__file__).resolve()) != []


# The pre-registered real-pin figures (23-02-PLAN.md objective; override 13 governs).
_EXPECTED_EMS_BLOBS: Final[dict[str, str]] = {
    "registry/control_catalog.yaml": "03c9faa44af37860fe268a74bcb4468e8bfd34c4",
    "registry/wave2d/scope.json": "c91ef2dec124ffdc39f64bde810dd635e4d4a365",
    "registry/control_scope_registry.yaml": "9e896688c58eedd9930f1f5a11acc48d14458934",
    "registry/archive_assessment_applicability_authority.json": (
        "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
    ),
}
_EXPECTED_STATUS_COUNTS: Final[dict[str, dict[str, int]]] = {
    "1": {"DEMONSTRATED": 80},
    "2": {"NOT_DEMONSTRATED": 80},
    "3": {"DEMONSTRATED": 66, "FAILED": 14},
    "4": {"NOT_DEMONSTRATED": 80},
    "5": {"FAILED": 56, "NOT_DEMONSTRATED": 24},
    "6": {"NOT_DEMONSTRATED": 80},
    "7": {"NOT_DEMONSTRATED": 80},
    "8": {"NOT_DEMONSTRATED": 80},
    "9": {"NOT_DEMONSTRATED": 80},
    "10": {"NOT_DEMONSTRATED": 80},
}
_EXPECTED_REASON_COUNTS: Final[dict[str, dict[str, int]]] = {
    "1": {"IDENTITY_CONFIRMED": 80},
    "2": {"EMS_NOT_APPLICABLE_RULE_ABSENT": 80},
    "3": {"EVIDENCE_AUTHORITY_AGREED": 66, "EVIDENCE_AUTHORITY_SOURCES_DISAGREE": 14},
    "4": {"ROUTE_NO_ADMITTED_RULES_FILE": 80},
    "5": {
        "REGISTRY_DECLARES_UNSUPPORTED": 56,
        "REGISTRY_HEADER_CONTRADICTS_ROWS": 24,
        "EVALUATOR_CODE_NOT_ADMITTED": 24,
        "EVALUATOR_FAMILY_MODULE_ABSENT": 24,
    },
    "6": {"TARGET_CLASS_UNDEFINED": 80},
    "7": {"NO_ADMITTED_NAMED_TEST": 80},
    "8": {"NO_ADMITTED_NAMED_TEST": 80},
    "9": {"NO_ADMITTED_NAMED_TEST": 80},
    "10": {"NO_ADMITTED_NAMED_TEST": 80},
}
_EXPECTED_CONDITION_THREE_FAILED: Final[tuple[str, ...]] = tuple(
    f"EMS-CTRL-{suffix}"
    for suffix in ("001", "002", "003", "004", "005", "006", "008", "016")
    + ("055", "056", "057", "058", "059", "060")
)
_EXPECTED_EMS_FACTS: Final[dict[str, object]] = {
    "catalog_version": "2A-1.0",
    "catalog_per_control_version_keys": 0,
    "catalog_classification_status_counts": {"PROVISIONAL": 80},
    "scope_registry_classification_status_counts": {"APPROVED": 80},
    "archive_declared_catalog_sha256": (
        "edd9b7c346159201f6d1444d69f439882cb771b4f576ed97969d90c1a4ccdaa7"
    ),
    "catalog_blob_sha256": "12bb1a9d2476e4b0208ff51f9296f51462395f01af8d0543ad3c7eae9f039477",
    "archive_classification_prerequisites": [
        [
            "production",
            "internet_exposed",
            "contains_customer_data",
            "ai_enabled",
            "owner",
            "tier",
            "service_criticality",
            "data_classification",
        ]
    ],
    "archive_unresolved_reason_counts": {
        "CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED": 80
    },
}


def _ids(*spans: tuple[int, int]) -> tuple[str, ...]:
    """`EMS-CTRL-` ids over inclusive numeric spans, sorted."""
    return tuple(
        sorted(f"EMS-CTRL-{n:03d}" for first, last in spans for n in range(first, last + 1))
    )


# rule: (size, members, digest, excluded controls, blocking entries over the excluded)
_RulePopulation = tuple[int, tuple[str, ...], str | None, int, int]
_EXPECTED_RULE_POPULATIONS: Final[dict[str, _RulePopulation]] = {
    "R0": (0, (), None, 80, 654),
    "R1": (
        21,
        _ids((9, 15), (17, 22), (30, 30), (33, 33), (39, 39), (42, 42), (52, 52), (62, 62))
        + _ids((75, 75), (79, 79)),
        "fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff",
        59,
        486,
    ),
    "R2": (
        17,
        _ids((9, 15), (17, 22), (33, 33), (39, 39), (42, 42), (79, 79)),
        "d58e48880b9cd55e3f8242ea0b77fa9ea6216fe05117cd79d064e1ca3ab92012",
        63,
        518,
    ),
    "R2P": (
        15,
        _ids((9, 15), (17, 21), (33, 33), (39, 39), (79, 79)),
        "f310d4172ded3287926f1ee6e8357dc9f130d2c972e5ba39e0ec825af0c28644",
        65,
        534,
    ),
    "R3": (
        66,
        tuple(
            cid for cid in _ids((1, 80)) if cid not in _EXPECTED_CONDITION_THREE_FAILED
        ),
        "67c1e7bc98643484aefaf0f12c0d2d40a55774d7d0064eb6b452aa82e2ad33d2",
        14,
        126,
    ),
    "R4": (0, (), None, 80, 654),
}


def test_the_real_pin_map_reproduces_the_pre_registered_figures(real_map: dict) -> None:
    """PROFILE-01, T-23-16: the map at the confirmed pin and the pinned Hayes commit reproduces
    every pre-registered figure of 23-02-PLAN.md's objective."""
    assert real_map["record_kind"] == "DEMO1A_PROFILE_CONDITION_MAP"
    assert real_map["ems_commit"] == _PIN
    assert real_map["hayes_commit"] == HAYES_CONDITION_COMMIT
    assert real_map["condition_keys"] == list(d0.CONDITION_KEYS)
    assert real_map["condition_owners"] == list(conditions.CONDITION_OWNERS)

    sources = real_map["ems_sources"]
    assert [source["path"] for source in sources] == list(d0.PUBLISHED_EMS_SOURCE_PATHS)
    assert {source["path"]: source["blob"] for source in sources} == _EXPECTED_EMS_BLOBS
    for source in sources:
        assert set(source) == {"path", "blob", "sha256", "admitted", "refusal_reason"}
        assert source["admitted"] is True, source
        assert source["refusal_reason"] is None, source
        assert _HEX64.match(source["sha256"]), source
    assert real_map["ems_facts"] == _EXPECTED_EMS_FACTS
    assert sources[0]["sha256"] == _EXPECTED_EMS_FACTS["catalog_blob_sha256"]

    hayes = real_map["hayes_sources"]
    assert hayes["rules_file_paths"] == []
    assert hayes["test_modules_importing_evaluator_families"] == []
    assert hayes["scan_errors"] == []
    assert re.fullmatch(r"[0-9a-f]{40}", hayes["registry_blob"]), hayes

    rows = real_map["rows"]
    assert [row["control_id"] for row in rows] == list(_ids((1, 80)))
    for key in d0.CONDITION_KEYS:
        statuses = collections.Counter(row["conditions"][key]["status"] for row in rows)
        reasons = collections.Counter(
            code for row in rows for code in row["conditions"][key]["reason_codes"]
        )
        assert dict(statuses) == _EXPECTED_STATUS_COUNTS[key], key
        assert dict(reasons) == _EXPECTED_REASON_COUNTS[key], key

    failed_three = tuple(
        row["control_id"] for row in rows if row["conditions"]["3"]["status"] == d0.FAILED
    )
    assert failed_three == _EXPECTED_CONDITION_THREE_FAILED

    cells = [cell for row in rows for cell in row["conditions"].values()]
    blocking = [cell for cell in cells if cell["status"] != d0.DEMONSTRATED]
    assert len(blocking) == 654
    assert dict(collections.Counter(cell["owner"] for cell in blocking)) == {
        "EMS_AUTHORITY": 94,
        "HAYES_BUILD": 480,
        "TARGET_GATE": 80,
    }
    ems_owned = collections.Counter(
        key
        for row in rows
        for key, cell in row["conditions"].items()
        if cell["status"] != d0.DEMONSTRATED and cell["owner"] == "EMS_AUTHORITY"
    )
    assert dict(ems_owned) == {"2": 80, "3": 14}

    archive_evidence = (
        f"{_PIN}:registry/archive_assessment_applicability_authority.json:"
        "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
    )
    for row in rows:
        assert row["conditions"]["2"]["evidence"] == [archive_evidence], row["control_id"]


def test_the_real_pin_membership_populations_are_the_pre_registered_figures(
    real_map: dict,
) -> None:
    """D23-08, T-23-16: each rule's size, members, controls digest and exclusion totals at the
    pin are the pre-registered ones. These are measured populations, never a choice."""
    rows = real_map["rows"]
    assert tuple(_EXPECTED_RULE_POPULATIONS) == conditions.MEMBERSHIP_RULES
    for rule, (size, members, digest, excluded, entries) in _EXPECTED_RULE_POPULATIONS.items():
        admitted = conditions.candidate_control_ids(rows, rule=rule)
        assert len(admitted) == size, rule
        assert admitted == members, rule
        controls = conditions.candidate_controls(rows, rule=rule)
        measured_digest = conditions.profile_controls_digest(controls) if controls else None
        assert measured_digest == digest, rule
        exclusions = conditions.excluded_controls(rows, rule=rule)
        assert len(exclusions) == excluded, rule
        assert sum(len(entry["blocking_conditions"]) for entry in exclusions) == entries, rule


def test_the_hayes_side_reads_committed_objects_only() -> None:
    """D23-03, D23-04, T-23-12: every evaluator-code entry's `exists` is membership in the blob
    map at the named Hayes commit, and none is admitted -- including evaluator files that are
    present on disk but untracked, which count as absent."""
    hayes = conditions._hayes_sources_at(
        hayes_commit=HAYES_CONDITION_COMMIT, hayes_repository_root=REPO_ROOT
    )
    blobs = reader.walk_blobs(HAYES_CONDITION_COMMIT, repository_root=REPO_ROOT)
    code = hayes["evaluator_code"]
    entries = [code["registry_module"], code["package_init"], *code["family_modules"].values()]
    assert len(entries) >= 3
    on_disk_but_absent = []
    for entry in entries:
        assert entry["exists"] is (entry["path"] in blobs), entry
        assert entry["admitted"] is False, entry
        if not entry["exists"] and (REPO_ROOT / entry["path"]).is_file():
            on_disk_but_absent.append(entry["path"])
    # The leg that makes the check meaningful: at least one evaluator file is on disk in this
    # working tree and still reads as absent at the commit.
    assert on_disk_but_absent != []
    assert hayes["registry"]["path"] == d0.PUBLISHED_REGISTRY_PATH
    assert hayes["registry"]["exists"] is (d0.PUBLISHED_REGISTRY_PATH in blobs)
    assert hayes["provenance"]["registry_blob"] == blobs[d0.PUBLISHED_REGISTRY_PATH][1]


def test_a_duplicate_key_in_an_ems_yaml_source_refuses_the_source() -> None:
    """Override 29, Pitfall 1, T-23-13: a repeated mapping key at the top level, in a nested
    mapping, or a repeated null key refuses the source; the same document without the repeat
    parses."""
    path = "registry/control_catalog.yaml"
    for raw in (
        b"a: 1\na: 2\n",
        b"controls:\n- control_id: X\n  control_id: Y\n",
        b"~: 1\nnull: 2\n",
    ):
        parsed, refusal = conditions._parsed_source(path, raw)
        assert parsed is None, raw
        assert refusal == f"EMS_SOURCE_NOT_STRICTLY_PARSEABLE: {path}", raw
    parsed, refusal = conditions._parsed_source(path, b"a: 1\nb: 2\n")
    assert (parsed, refusal) == ({"a": 1, "b": 2}, None)


def test_a_duplicate_member_or_non_standard_constant_in_a_json_source_refuses_the_source() -> (
    None
):
    """Override 29, GC-CR-01, T-23-13: a repeated member (also one repeated only through a
    `\\u0061` escape, and one in a nested object) or a `NaN`/`Infinity`/`-Infinity` constant
    raises; the same document without it parses. Through `_parsed_source` it refuses the
    source."""
    for raw in (
        b'{"a": 1, "a": 2}',
        b'{"a": 1, "\\u0061": 2}',
        b'{"outer": {"b": 1, "b": 1}}',
        b'{"a": NaN}',
        b'{"a": Infinity}',
        b'{"a": -Infinity}',
    ):
        with pytest.raises(ValueError):
            conditions.load_json_strictly(raw)
        path = "registry/wave2d/scope.json"
        assert conditions._parsed_source(path, raw) == (
            None,
            f"EMS_SOURCE_NOT_STRICTLY_PARSEABLE: {path}",
        )
    assert conditions.load_json_strictly(b'{"a": 1, "b": [1.5, null]}') == {
        "a": 1,
        "b": [1.5, None],
    }


def test_the_strict_yaml_duplicate_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30: the real loader refuses `a: 1\\na: 2\\n`; with `_repeated_mapping_key`
    rebound to find nothing, the same bytes read last-wins, so the check is what refuses."""
    with pytest.raises(ValueError):
        conditions.load_yaml_strictly(b"a: 1\na: 2\n")

    monkeypatch.setattr(
        conditions, "_repeated_mapping_key", lambda loader, node: None, raising=True
    )
    assert conditions.load_yaml_strictly(b"a: 1\na: 2\n") == {"a": 2}


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """Every `CAPABILITY_CONTROL_GATES` pair names a module attribute and a top-level test
    function of this file, found by `ast`, never by name lookup alone."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    test_names = {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    }
    gates = conditions.CAPABILITY_CONTROL_GATES
    assert len(gates) == 9
    assert len({control for control, _ in gates}) == len(gates)
    for control, gate in gates:
        assert hasattr(conditions, control), control
        assert gate in test_names, (control, gate)


# ---------------------------------------------------------------------------------------------
# 23-10 Task 1 items: condition 2 refuses an unrecognised token and a non-resolving reason (CR-02)
# ---------------------------------------------------------------------------------------------

# The three spellings the orchestrator and the planner each reproduced reading DEMONSTRATED before
# this fix: a token nobody declares, the empty string, and the unresolved token lower-cased. None
# of them is in the resolver's own `EXPECTED_APPLICABILITY_VOCABULARY`.
_UNRECOGNISED_APPLICABILITIES: Final[tuple[str, ...]] = (
    "SOMETHING_ELSE_ENTIRELY",
    "",
    "applicability_unresolved",
)

# A reason code that is a real resolver code but not one of the two resolving ones.
_NON_RESOLVING_CODE: Final[str] = resolution.EMS_CONTROL_ENTRY_ABSENT


def test_an_unknown_resolver_applicability_token_raises_rather_than_reading_demonstrated() -> None:
    """CR-02, T-23-86: condition 2 DEMONSTRATED is the authority-present claim 'applicability is
    resolved at the pin'. An applicability value outside the resolver's own declared vocabulary
    refuses, naming the token and the control id, instead of reading as authority present -- which
    is what a control whose EMS entry is absent used to do, unowned and with no evidence.

    The three recognised spellings are asserted unchanged in the same item, so the refusal is not
    bought by breaking the resolving or the unresolved path.
    """
    for token in _UNRECOGNISED_APPLICABILITIES:
        record = _resolver_record("EMS-CTRL-901", applicability=token, code=_NON_RESOLVING_CODE)
        with pytest.raises(conditions.ProfileConditionError) as caught:
            conditions._condition_two(record)
        message = str(caught.value)
        assert repr(token) in message, token
        assert "EMS-CTRL-901" in message, token

    # The same refusal on the public surface `condition_map_from_sources`, which is documented as
    # taking caller-supplied resolver records and is the reachable path of CR-02.
    rows = (("EMS-CTRL-902", "Repository evidence", "Repository evidence"),)
    with pytest.raises(conditions.ProfileConditionError):
        conditions.condition_map_from_sources(
            control_ids=("EMS-CTRL-902",),
            sources=_synthetic_sources(rows),
            resolver_records=(
                _resolver_record(
                    "EMS-CTRL-902",
                    applicability="SOMETHING_ELSE_ENTIRELY",
                    code=_NON_RESOLVING_CODE,
                ),
            ),
        )

    # Unchanged: each resolved token with its own resolving code still reads DEMONSTRATED with
    # that reason and its citations, and the unresolved token still reads NOT_DEMONSTRATED.
    for token, code in (
        (resolution.APPLICABLE, resolution.RESOLVED_APPLICABLE),
        (resolution.NOT_APPLICABLE, resolution.RESOLVED_NOT_APPLICABLE),
    ):
        cell = conditions._condition_two(
            _resolver_record("EMS-CTRL-901", applicability=token, code=code)
        )
        assert cell["status"] == d0.DEMONSTRATED, token
        assert cell["reason_codes"] == [code], token
        assert cell["evidence"] == [
            f"{_SYNTHETIC_EMS_COMMIT}:{_ARCHIVE_PATH}:{_SYNTHETIC_BLOB}"
        ], token

    unresolved = conditions._condition_two(_unresolved_record("EMS-CTRL-901"))
    assert unresolved["status"] == d0.NOT_DEMONSTRATED
    assert unresolved["reason_codes"] == [resolution.EMS_NOT_APPLICABLE_RULE_ABSENT]


def test_a_resolved_applicability_with_a_non_resolving_reason_raises() -> None:
    """CR-02 (the planner's increment on the review), T-23-87: `owner_for` validates the reason
    only on the non-DEMONSTRATED branch, so before this fix a **recognised** resolved token paired
    with a reason code saying the EMS entry is absent read DEMONSTRATED with the reason never
    checked. Both resolved tokens now refuse, naming the token and the code.
    """
    for token in (resolution.APPLICABLE, resolution.NOT_APPLICABLE):
        for code in (_NON_RESOLVING_CODE, resolution.EMS_NOT_APPLICABLE_RULE_ABSENT):
            record = _resolver_record("EMS-CTRL-901", applicability=token, code=code)
            with pytest.raises(conditions.ProfileConditionError) as caught:
                conditions._condition_two(record)
            message = str(caught.value)
            assert repr(token) in message, (token, code)
            assert repr(code) in message, (token, code)

    # The closed reason set on the unresolved branch is unchanged: a resolving code there still
    # raises through `owner_for`, which is the symmetric refusal that already worked.
    with pytest.raises(conditions.ProfileConditionError):
        conditions._with_owner(
            "2",
            conditions._condition_two(
                _resolver_record(
                    "EMS-CTRL-901",
                    applicability=resolution.APPLICABILITY_UNRESOLVED,
                    code=resolution.RESOLVED_APPLICABLE,
                )
            ),
        )


def test_the_condition_two_vocabulary_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Override 30, T-23-88: the real module refuses `SOMETHING_ELSE_ENTIRELY`; with the module's
    own recognition predicate rebound to accept everything, the same record reads DEMONSTRATED
    again -- the exact cell `23-REVIEW.md` reproduced. The record carries a resolving code, so the
    only thing between it and the authority-present branch is the vocabulary check.
    """
    record = _resolver_record(
        "EMS-CTRL-901",
        applicability="SOMETHING_ELSE_ENTIRELY",
        code=resolution.RESOLVED_APPLICABLE,
    )
    with pytest.raises(conditions.ProfileConditionError):
        conditions._condition_two(record)

    monkeypatch.setattr(
        conditions, "_applicability_recognised", lambda applicability: True, raising=True
    )
    neutralised = conditions._condition_two(record)
    assert neutralised["status"] == d0.DEMONSTRATED
    assert conditions._with_owner("2", neutralised)["owner"] is None


# ---------------------------------------------------------------------------------------------
# 23-10 Task 2 items: the row-owner invariant at the membership-rule boundary (WR-05)
# ---------------------------------------------------------------------------------------------

# 23-01-PLAN.md's pre-registered synthetic sets, restated so the row invariant is asserted to leave
# every admitted population exactly where it was. `::test_each_membership_rule_admits_its_pre_
# registered_synthetic_set` parametrises the same figures; they are repeated here rather than
# shared, so a single edit cannot move both at once.
_PRE_REGISTERED_SYNTHETIC_SETS: Final[dict[str, set[str]]] = {
    "R0": {"901"},
    "R1": {"901", "902", "903", "904", "907"},
    "R2": {"901", "902", "903", "907"},
    "R2P": {"901", "902", "907"},
    "R3": {"901", "902", "903", "904", "905", "907"},
    "R4": {"901", "907"},
}

_UNOWNED_ROW_ID: Final[str] = "EMS-CTRL-901"


def _row_with_planted_owner(condition_key: str, owner: object, *, status: str) -> dict:
    """One hand-built row whose `condition_key` cell carries `owner` at `status`, every other
    condition DEMONSTRATED and unowned. Without the planted cell every rule admits this row, so
    whatever a rule then does is the planted cell's doing and nothing else's."""
    row = {
        "control_id": _UNOWNED_ROW_ID,
        "ems_evidence_authority": "Repository evidence",
        "conditions": {key: _cell(key, (), ()) for key in _ALL_KEYS},
    }
    reason = (
        _DEMONSTRATED_REASON[condition_key]
        if status == "DEMONSTRATED"
        else _NOT_DEMONSTRATED_REASON[condition_key]
    )
    row["conditions"][condition_key] = {
        "status": status,
        "reason_codes": [reason],
        "evidence": [f"synthetic:{condition_key}"],
        "owner": owner,
    }
    return row


def test_a_row_whose_blocking_cell_has_no_owner_is_refused_by_every_rule() -> None:
    """WR-05, T-23-89: `_rule_four` asserts only that no blocking cell is owned by `EMS_AUTHORITY`,
    which an **unowned** blocking cell satisfies vacuously, so R4 admitted a control carrying a gap
    nobody is responsible for -- `23-REVIEW.md` reproduced `R4 -> ('EMS-CTRL-901',)` beside
    `R1 -> ()` and `R3 -> ()`.

    The invariant is enforced once, at the boundary every rule passes through, so no rule's
    meaning moves and no pinned rule text has to be reworded (override 39). Every entry point --
    `candidate_control_ids`, `excluded_controls` and `candidate_controls` -- refuses the row.
    """
    unowned = _row_with_planted_owner("4", None, status="NOT_DEMONSTRATED")
    assert conditions.row_owner_problems(unowned) == [
        f"{conditions.UNOWNED_BLOCKING_CONDITION}: {_UNOWNED_ROW_ID} condition 4"
    ]
    for rule in conditions.MEMBERSHIP_RULES:
        with pytest.raises(conditions.ProfileConditionError) as caught:
            conditions.candidate_control_ids((unowned,), rule=rule)
        message = str(caught.value)
        assert _UNOWNED_ROW_ID in message, rule
        assert "condition 4" in message, rule
        with pytest.raises(conditions.ProfileConditionError):
            conditions.excluded_controls((unowned,), rule=rule)
        with pytest.raises(conditions.ProfileConditionError):
            conditions.candidate_controls((unowned,), rule=rule)

    # An owner outside the closed vocabulary is refused the same way.
    outside = _row_with_planted_owner("4", "SOMEBODY_ELSE", status="NOT_DEMONSTRATED")
    assert conditions.row_owner_problems(outside) == [
        f"{conditions.UNOWNED_BLOCKING_CONDITION}: {_UNOWNED_ROW_ID} condition 4"
    ]
    with pytest.raises(conditions.ProfileConditionError):
        conditions.candidate_control_ids((outside,), rule="R4")

    # A list-valued owner on a blocking cell fires both problems: it is not a member of
    # `CONDITION_OWNERS` and it is not a scalar.
    listed_blocking = _row_with_planted_owner("4", [_HAYES], status="NOT_DEMONSTRATED")
    assert conditions.row_owner_problems(listed_blocking) == [
        f"{conditions.UNOWNED_BLOCKING_CONDITION}: {_UNOWNED_ROW_ID} condition 4",
        f"{conditions.OWNER_NOT_A_SCALAR}: {_UNOWNED_ROW_ID} condition 4",
    ]

    # A list-valued owner on a DEMONSTRATED cell is caught **only** by the second problem, because
    # the first filters on `status != DEMONSTRATED`. The pinned R1 and R3 texts say "exactly one
    # owner"; nothing pinned that a cell carries a scalar at all until this.
    listed_demonstrated = _row_with_planted_owner("4", [None], status="DEMONSTRATED")
    assert conditions.row_owner_problems(listed_demonstrated) == [
        f"{conditions.OWNER_NOT_A_SCALAR}: {_UNOWNED_ROW_ID} condition 4"
    ]
    with pytest.raises(conditions.ProfileConditionError):
        conditions.candidate_control_ids((listed_demonstrated,), rule="R0")

    # Every row the existing synthetic and tracer maps produce is admitted unchanged, and each
    # rule's synthetic population is exactly what plan 23-01 pre-registered.
    synthetic = _synthetic_map()
    for row in (*synthetic, *_tracer_map()):
        assert conditions.row_owner_problems(row) == [], row["control_id"]
    assert tuple(_PRE_REGISTERED_SYNTHETIC_SETS) == conditions.MEMBERSHIP_RULES
    for rule, expected in _PRE_REGISTERED_SYNTHETIC_SETS.items():
        assert conditions.candidate_control_ids(synthetic, rule=rule) == tuple(
            sorted(f"EMS-CTRL-{suffix}" for suffix in expected)
        ), rule


def test_the_row_owner_invariant_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30, T-23-89: the real module refuses the unowned row under R4; with the module's
    own row invariant rebound to a function that checks nothing, R4 admits it again and the other
    five rules still refuse it -- the exact behaviour `23-REVIEW.md` reproduced."""
    unowned = _row_with_planted_owner("4", None, status="NOT_DEMONSTRATED")
    with pytest.raises(conditions.ProfileConditionError):
        conditions.candidate_control_ids((unowned,), rule="R4")

    monkeypatch.setattr(conditions, "_require_owned_row", lambda row: None, raising=True)
    assert conditions.candidate_control_ids((unowned,), rule="R4") == (_UNOWNED_ROW_ID,)
    for rule in ("R0", "R1", "R2", "R2P", "R3"):
        assert conditions.candidate_control_ids((unowned,), rule=rule) == (), rule


# ---------------------------------------------------------------------------------------------
# WR-03 (plan 23-12): an unreadable EMS source refuses instead of reading empty.
#
# `_parsed_controls` returned `[]` for a source that was absent, unadmitted or not strictly
# parseable, with no distinction between "this source names no control" and "this source could
# not be read"; `_classification_inputs` compounded it, and the consequence landed in a sentence
# the developer reads: "the 0 classification inputs the EMS archive authority names ()".
#
# The guard is scoped to an empty mapping or an empty list and to nothing else. A numeric zero is
# NOT an empty reading: `catalog_per_control_version_keys` measures 0 at the confirmed pin and is
# the very gap `EMSREQ-CONTROL-VERSION` asks about.
# ---------------------------------------------------------------------------------------------

# The sentence WR-03 reproduced, which the two new guards make unreachable rather than reword.
_STARVED_FRAGMENT: Final[str] = (
    "the 0 classification inputs the EMS archive authority names ()"
)
# The facts `ems_facts` returned over four unadmitted sources, exactly as `23-REVIEW.md` and
# 23-12-PLAN.md's objective tabulate them: three `None`s, one numeric zero, three empty mappings
# and one empty list.
_ALL_EMPTY_FACTS: Final[dict[str, object]] = {
    "catalog_version": None,
    "catalog_per_control_version_keys": 0,
    "catalog_classification_status_counts": {},
    "scope_registry_classification_status_counts": {},
    "archive_declared_catalog_sha256": None,
    "catalog_blob_sha256": None,
    "archive_classification_prerequisites": [],
    "archive_unresolved_reason_counts": {},
}
_REQUIRED_FACT_SOURCES: Final[tuple[str, ...]] = (
    _CATALOG_PATH,
    _SCOPE_REGISTRY_PATH,
    _ARCHIVE_PATH,
)


def _unadmitted_source(path: str) -> dict:
    """A source the EMS classifier refused, in the shape an admitted one has."""
    return {
        "admitted": False,
        "refusal_reason": f"HAYES_SOURCE_NOT_ADMITTED: {path}",
        "parsed": None,
    }


def _fact_bearing_sources() -> dict[str, dict]:
    """Four admitted EMS sources carrying enough content that `ems_facts` reads a non-empty value
    for every key: a catalog with a version and a classification status, a scope registry with
    another status, and an archive naming two classification prerequisites."""
    catalog = {
        "version": "SYNTHETIC-1.0",
        "controls": [{"control_id": "EMS-CTRL-901", "classification_status": "PROVISIONAL"}],
    }
    scope_registry = {
        "controls": [{"control_id": "EMS-CTRL-901", "classification_status": "APPROVED"}]
    }
    archive = {
        "source_lineage": {"catalog_reference": {"sha256": "a" * 64}},
        "controls": [
            {
                "control_id": "EMS-CTRL-901",
                "classification_prerequisites": ["production", "owner"],
                "unresolved_reason": "SYNTHETIC_INPUTS_REQUIRED",
            }
        ],
    }
    sources = {
        _CATALOG_PATH: {**_ems_source(catalog), "sha256": "b" * 64},
        _SCOPE_PATH: _ems_source({"controls": []}),
        _SCOPE_REGISTRY_PATH: _ems_source(scope_registry),
        _ARCHIVE_PATH: _ems_source(archive),
    }
    return sources


def _synthetic_condition_map_record(facts: dict) -> dict:
    """A condition-map record carrying `facts` over the seven hand-built rows, enough for the
    D22-07 sentence and for nothing else."""
    return {
        "record_kind": "DEMO1A_PROFILE_CONDITION_MAP",
        "ems_commit": _SYNTHETIC_EMS_COMMIT,
        "ems_facts": dict(facts),
        "rows": list(_synthetic_map()),
    }


def test_an_unadmitted_ems_source_refuses_the_facts_rather_than_reading_empty() -> None:
    """WR-03, T-23-100: `ems_facts` refuses when a source a rendered fact depends on is absent or
    not admitted, naming the path and the source's own refusal reason, rather than returning the
    all-empty mapping a reader takes as "nothing further is needed".

    The scope document at index 1 of `PUBLISHED_EMS_SOURCE_PATHS` is deliberately not required:
    `ems_facts` reads nothing from it, and the all-admitted case must still return exactly the key
    set it returns today."""
    admitted = _fact_bearing_sources()
    baseline = conditions.ems_facts(admitted)
    assert set(baseline) == set(_ALL_EMPTY_FACTS)
    assert baseline["archive_classification_prerequisites"] == [["production", "owner"]]
    assert baseline["catalog_version"] == "SYNTHETIC-1.0"

    for path in _REQUIRED_FACT_SOURCES:
        starved = {**admitted, path: _unadmitted_source(path)}
        with pytest.raises(conditions.ProfileConditionError) as excinfo:
            conditions.ems_facts(starved)
        assert path in str(excinfo.value), (path, str(excinfo.value))
        assert f"HAYES_SOURCE_NOT_ADMITTED: {path}" in str(excinfo.value), path

        absent = {key: value for key, value in admitted.items() if key != path}
        with pytest.raises(conditions.ProfileConditionError) as absent_info:
            conditions.ems_facts(absent)
        assert path in str(absent_info.value), path
        assert "absent from the sources mapping" in str(absent_info.value), path

    without_scope = {
        key: value for key, value in admitted.items() if key != _SCOPE_PATH
    }
    assert conditions.ems_facts(without_scope) == baseline


def test_applicability_fact_refuses_a_facts_mapping_naming_no_classification_input(
    real_map: dict,
) -> None:
    """WR-03, T-23-100: a facts mapping naming no classification input is refused by BOTH
    renderers of the D22-07 sentence -- `applicability_fact` and `_hayes_contract_fact`, the
    second of which the request register emits -- rather than rendering it with a zero and an
    empty parenthesis. The register also refuses a record whose two `classification_status_counts`
    read `{}` against `{}` as though the two sources agreed.

    And the guard is scoped: `catalog_per_control_version_keys` measures the integer `0` at the
    confirmed pin and is the very gap `EMSREQ-CONTROL-VERSION` asks about, so the register still
    renders it."""
    facts = real_map["ems_facts"]
    candidate = conditions.candidate_record(real_map)
    names = [name for group in facts["archive_classification_prerequisites"] for name in group]
    assert len(names) == 8, names

    rendered = conditions.applicability_fact(real_map)
    assert f"the {len(names)} classification inputs" in rendered
    assert f"names ({', '.join(names)})" in rendered
    assert _STARVED_FRAGMENT not in rendered

    starved = {
        **real_map,
        "ems_facts": {**facts, "archive_classification_prerequisites": []},
    }
    try:
        sentence = conditions.applicability_fact(starved)
    except conditions.ProfileConditionError:
        pass
    else:
        pytest.fail(f"applicability_fact rendered: {sentence}")
    try:
        half = conditions._hayes_contract_fact(starved)
    except conditions.ProfileConditionError:
        pass
    else:
        pytest.fail(f"the register's own renderer rendered: {half}")
    with pytest.raises(conditions.ProfileConditionError):
        conditions.ems_authority_requests_markdown(starved, candidate)

    blind = {
        **real_map,
        "ems_facts": {
            **facts,
            "catalog_classification_status_counts": {},
            "scope_registry_classification_status_counts": {},
        },
    }
    with pytest.raises(conditions.ProfileConditionError):
        conditions.ems_authority_requests_markdown(blind, candidate)

    register = conditions.ems_authority_requests_markdown(real_map, candidate)
    assert facts["catalog_per_control_version_keys"] == 0
    assert "`catalog_per_control_version_keys`: `0`" in register
    assert _STARVED_FRAGMENT not in register


def test_the_unadmitted_source_refusal_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30, T-23-101: the real module refuses an unadmitted archive; with the module's own
    `_source_admitted` rebound to accept everything, `ems_facts` returns the all-empty mapping
    again -- and the sentence still refuses, because the classification-input guard is a second,
    independent control. Only when `_require_classification_inputs` is ALSO neutralised does the
    rendered sentence read the way `23-REVIEW.md` reproduced it."""
    admitted = _fact_bearing_sources()
    starved = {**admitted, _ARCHIVE_PATH: _unadmitted_source(_ARCHIVE_PATH)}
    try:
        read_empty = conditions.ems_facts(starved)
    except conditions.ProfileConditionError:
        pass
    else:
        rendered_now = conditions.applicability_fact(
            _synthetic_condition_map_record(read_empty)
        )
        pytest.fail(
            "an unadmitted archive read as empty rather than refusing, and the sentence renders: "
            + rendered_now[rendered_now.index("Resolving applicability") :]
        )

    monkeypatch.setattr(conditions, "_source_admitted", lambda _source: True, raising=True)
    all_unadmitted = {path: _unadmitted_source(path) for path in admitted}
    assert conditions.ems_facts(all_unadmitted) == _ALL_EMPTY_FACTS

    record = _synthetic_condition_map_record(_ALL_EMPTY_FACTS)
    with pytest.raises(conditions.ProfileConditionError):
        conditions.applicability_fact(record)

    monkeypatch.setattr(
        conditions, "_require_classification_inputs", lambda _facts: None, raising=True
    )
    rendered = conditions.applicability_fact(record)
    assert _STARVED_FRAGMENT in rendered, rendered
