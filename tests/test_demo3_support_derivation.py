"""DESIGN-02 tests: the pure derivation of fixture-evaluable and live-reachable (34-03).

The real 21 design rows are fed to `derive`. Applicability records are synthetic and built here
only. Nothing here is a developer ruling: every ruling is a hypothetical input to the function.
"""

from __future__ import annotations

import ast
import copy
import itertools
import json
import re
from pathlib import Path

import demo3_design_builder as b
import pytest

import hayes_verify.demo3_support_derivation as d
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES

REPO_ROOT = Path(__file__).resolve().parent.parent
RECORD = json.loads(
    (REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json").read_text(encoding="utf-8")
)
ROWS = RECORD["rows"]
MODULE_PATH = REPO_ROOT / "src" / "hayes_verify" / "demo3_support_derivation.py"
MODULE_SOURCE = MODULE_PATH.read_text(encoding="utf-8")

# Split so this file never holds either whole discovery token (the precedent at
# tests/test_demo1b_contracts.py: FORBIDDEN_TOKENS = ("live_" + "evaluat",)).
JOINED_STATE_TOKEN = "applicability" + "_state"
JOINED_FILE_TOKEN = "live_" + "evaluat"
REFUSING_CODE ="EMS_NOT_APPLICABLE_RULE_ABSENT"
ALL_RULINGS = [
    dict(zip(d.FORK_IDS, combination))
    for combination in itertools.product(
        *(d.ADMITTED_VALUES[f] + (d.NOT_RULED,) for f in d.FORK_IDS)
    )
]
PERMISSIVE = {
    "SEAM": "ADMIT_TEST_ONLY_SEAM",
    "CRITERIA_SOURCE": "HAYES_PROPOSED_CRITERIA",
    "NO_CRITERION_OUTCOME": "EMIT_UNSUPPORTED_OUTCOME",
    "VOCABULARY": "SIX_TOKEN_CONTROL_OUTCOMES",
    "PRESENCE_ONLY": "PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW",
    "EMS_ACQUISITION": "SUPPLIED_DIGEST_BOUND_ARTIFACT",
    "CTRL_033": "CTRL_033_NARROWER_CLAIM",
}
PINNED_ADMITTED_VALUES = {
    "SEAM": ("ADMIT_TEST_ONLY_SEAM", "DO_NOT_ADMIT_SEAM"),
    "CRITERIA_SOURCE": ("DEVELOPER_RULED_CRITERIA", "HAYES_PROPOSED_CRITERIA"),
    "NO_CRITERION_OUTCOME": ("EMIT_UNSUPPORTED_OUTCOME", "EMIT_AUTHORITY_GAP_OUTCOME"),
    "VOCABULARY": ("SIX_TOKEN_CONTROL_OUTCOMES", "NO_PASS_EVIDENCE_VOCABULARY"),
    "PRESENCE_ONLY": ("PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW", "PRESENCE_ONLY_NOT_COUNTED"),
    "EMS_ACQUISITION": ("SUPPLIED_DIGEST_BOUND_ARTIFACT", "EMS_SERVICE_CALL"),
    "CTRL_033": ("CTRL_033_UNSUPPORTED_BY_DESIGN", "CTRL_033_NARROWER_CLAIM"),
}
# The reasons a fixture state can carry over every ruling, and a live state over every ruling
# with every control APPLICABLE (the refusing records add only the passthrough code).
PINNED_FIXTURE_REASONS = frozenset(
    {
        "FIXTURE_EVALUABLE_UNDER_RULING",
        "EMS_ISSUED_RECORD_ONLY",
        "OWNER_ISSUED_RECORD_ONLY",
        "SHAPE_UNKNOWN",
        "FORK_NOT_RULED_SEAM",
        "FORK_NOT_RULED_CRITERIA_SOURCE",
        "FORK_NOT_RULED_VOCABULARY",
        "FORK_NOT_RULED_PRESENCE_ONLY",
        "FORK_NOT_RULED_CTRL_033",
        "SEAM_NOT_ADMITTED",
        "CRITERION_NOT_DEVELOPER_RULED",
        "PRESENCE_ONLY_NOT_COUNTED",
        "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
    }
)
PINNED_LIVE_REASONS = frozenset(
    {
        "LIVE_REACHABLE_UNDER_RULING",
        "EMS_ISSUED_RECORD_ONLY",
        "OWNER_ISSUED_RECORD_ONLY",
        "SHAPE_UNKNOWN",
        "FORK_NOT_RULED_CRITERIA_SOURCE",
        "FORK_NOT_RULED_VOCABULARY",
        "FORK_NOT_RULED_PRESENCE_ONLY",
        "FORK_NOT_RULED_CTRL_033",
        "CRITERION_NOT_DEVELOPER_RULED",
        "PRESENCE_ONLY_NOT_COUNTED",
        "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
    }
)


def refusing_records() -> list[dict]:
    return [
        {
            "control_id": row["control_id"],
            "applicability": "APPLICABILITY_UNRESOLVED",
            "code": REFUSING_CODE,
        }
        for row in ROWS
    ]


def applicable_records() -> list[dict]:
    return [{"control_id": row["control_id"], "applicability": "APPLICABLE"} for row in ROWS]


def values_of(result: dict, state: str) -> list[bool]:
    return [control[state]["value"] for control in result["controls"]]


def conservatism_problems(derive_fn) -> list[str]:
    """Every (ruling, fork) where replacing a ruled fork by NOT_RULED makes a state true."""
    records = applicable_records()
    problems: list[str] = []
    for ruling in ALL_RULINGS:
        ruled = derive_fn(ROWS, ruling, records)
        for fork in d.FORK_IDS:
            if ruling[fork] == d.NOT_RULED:
                continue
            relaxed = dict(ruling)
            relaxed[fork] = d.NOT_RULED
            result = derive_fn(ROWS, relaxed, records)
            for state in ("fixture_evaluable", "live_reachable"):
                for before, after in zip(values_of(ruled, state), values_of(result, state)):
                    if after and not before:
                        problems.append(f"{fork}:{state}")
    return problems


def mutant_treating_not_ruled_as_seam_admitted(rows, ruling, records):
    mutated = dict(ruling)
    if mutated["SEAM"] == d.NOT_RULED:
        mutated["SEAM"] = "ADMIT_TEST_ONLY_SEAM"
    return d.derive(rows, mutated, records)


def test_each_count_and_complement_sum_to_21():
    for records in (refusing_records(), applicable_records()):
        for ruling in ALL_RULINGS:
            result = d.derive(ROWS, ruling, records)
            assert result["control_total"] == 21
            assert result["fixture_evaluable_count"] + result["fixture_evaluable_complement"] == 21
            assert result["live_reachable_count"] + result["live_reachable_complement"] == 21
            assert sum(result["fixture_evaluable_reason_counts"].values()) == 21
            assert sum(result["live_reachable_reason_counts"].values()) == 21
            assert [c["control_id"] for c in result["controls"]] == [r["control_id"] for r in ROWS]


def test_not_ruled_resolves_conservatively():
    assert conservatism_problems(d.derive) == []
    planted = conservatism_problems(mutant_treating_not_ruled_as_seam_admitted)
    assert planted and all(item.startswith("SEAM:") for item in planted)
    unruled = d.derive(ROWS, d.all_not_ruled(), applicable_records())
    assert unruled["fixture_evaluable_count"] == 0
    assert unruled["live_reachable_count"] == 0


def test_live_reachable_moves_with_the_applicability_input():
    refused = d.derive(ROWS, PERMISSIVE, refusing_records())
    assert refused["live_reachable_count"] == 0
    assert {c["live_reachable"]["reason"] for c in refused["controls"]} == {REFUSING_CODE}
    chosen = next(
        row["control_id"]
        for row in ROWS
        if row["proposal"]["kind"] == "CRITERION"
        and not {"PRESENCE_ONLY", "CTRL_033"} & set(row["fork_dependencies"])
    )
    records = refusing_records()
    for record in records:
        if record["control_id"] == chosen:
            record["applicability"] = "APPLICABLE"
            record.pop("code")
    moved = d.derive(ROWS, PERMISSIVE, records)
    assert moved["live_reachable_count"] == 1
    states = {c["control_id"]: c["live_reachable"] for c in moved["controls"]}
    assert states[chosen] == {"value": True, "reason": "LIVE_REACHABLE_UNDER_RULING"}


def test_live_reachable_ignores_the_seam():
    records = applicable_records()
    for ruling in ALL_RULINGS:
        if ruling["SEAM"] != d.ADMITTED_VALUES["SEAM"][0]:
            continue
        base = d.derive(ROWS, ruling, records)
        for seam in d.ADMITTED_VALUES["SEAM"][1:] + (d.NOT_RULED,):
            other = d.derive(ROWS, {**ruling, "SEAM": seam}, records)
            assert [c["live_reachable"] for c in other["controls"]] == [
                c["live_reachable"] for c in base["controls"]
            ]


def test_derive_refuses_malformed_input():
    records = refusing_records()
    ruling = d.all_not_ruled()
    bad_rulings = [
        {k: v for k, v in ruling.items() if k != "SEAM"},
        {**ruling, "EXTRA_FORK": d.NOT_RULED},
        {**ruling, "SEAM": "ADMIT_EVERYTHING"},
        "not a mapping",
    ]
    for bad in bad_rulings:
        with pytest.raises(d.DerivationInputError):
            d.derive(ROWS, bad, records)
    bad_records = [
        records[1:],
        records + [copy.deepcopy(records[0])],
        records + [{"control_id": "EMS-CTRL-999", "applicability": "APPLICABLE"}],
        [{**records[0], "code": "lower case"}] + records[1:],
    ]
    for bad in bad_records:
        with pytest.raises(d.DerivationInputError):
            d.derive(ROWS, ruling, bad)
    unknown_kind = copy.deepcopy(ROWS)
    unknown_kind[0]["proposal"]["kind"] = "SOMETHING_ELSE"
    with pytest.raises(d.DerivationInputError):
        d.derive(unknown_kind, ruling, records)


def test_every_reason_is_in_the_pinned_set():
    fixture_reasons: set[str] = set()
    live_reasons: set[str] = set()
    for ruling in ALL_RULINGS:
        for records in (refusing_records(), applicable_records()):
            result = d.derive(ROWS, ruling, records)
            fixture_reasons |= set(result["fixture_evaluable_reason_counts"])
            live_reasons |= set(result["live_reachable_reason_counts"])
    assert fixture_reasons == PINNED_FIXTURE_REASONS
    assert live_reasons - {REFUSING_CODE} == PINNED_LIVE_REASONS


def test_fork_ids_values_and_definitions_equal_the_design_record():
    assert d.FORK_IDS == b.FORK_IDS == tuple(RECORD["fork_ids"])
    assert d.FIXTURE_EVALUABLE_DEFINITION == RECORD["defined_terms"]["fixture_evaluable"]
    assert d.LIVE_REACHABLE_DEFINITION == RECORD["defined_terms"]["live_reachable"]
    assert d.FIXTURE_EVALUABLE_DEFINITION == b.FIXTURE_EVALUABLE_DEFINITION
    assert d.LIVE_REACHABLE_DEFINITION == b.LIVE_REACHABLE_DEFINITION
    assert dict(d.ADMITTED_VALUES) == PINNED_ADMITTED_VALUES
    assert d.NOT_RULED == "NOT_RULED"


def test_fork_consequences_are_computed_by_derive():
    records = applicable_records()
    consequences = d.fork_consequences(ROWS, records)
    assert [entry["fork_id"] for entry in consequences] == list(d.FORK_IDS)
    for entry in consequences:
        fork = entry["fork_id"]
        assert entry["rows_depending"] == [
            r["control_id"] for r in ROWS if fork in r["fork_dependencies"]
        ]
        assert [v["value"] for v in entry["values"]] == [*PINNED_ADMITTED_VALUES[fork], "NOT_RULED"]
        for permissive in (False, True):
            reference = d.derive(
                ROWS, {**_ruling(permissive), fork: d.NOT_RULED}, records
            )
            for item in entry["values"]:
                result = d.derive(ROWS, {**_ruling(permissive), fork: item["value"]}, records)
                key = "permissive_view" if permissive else "baseline_view"
                assert item[key] == {
                    "fixture_evaluable_count": result["fixture_evaluable_count"],
                    "live_reachable_count": result["live_reachable_count"],
                }
                if permissive:
                    expected_moved = [
                        a["control_id"]
                        for a, r in zip(result["controls"], reference["controls"])
                        if a["fixture_evaluable"]["value"] != r["fixture_evaluable"]["value"]
                        or a["live_reachable"]["value"] != r["live_reachable"]["value"]
                    ]
                    assert item["moved_in_permissive_view"] == expected_moved
    for fork in ("EMS_ACQUISITION", "NO_CRITERION_OUTCOME"):
        entry = next(e for e in consequences if e["fork_id"] == fork)
        assert len({json.dumps(v["baseline_view"]) for v in entry["values"]}) == 1
        assert len({json.dumps(v["permissive_view"]) for v in entry["values"]}) == 1
        assert all(v["moved_in_permissive_view"] == [] for v in entry["values"])


def _ruling(permissive: bool) -> dict:
    return {f: (PERMISSIVE[f] if permissive else d.NOT_RULED) for f in d.FORK_IDS}


ALLOWED_IMPORT_ROOTS = {"__future__", "typing"}
FORBIDDEN_NAMES = {"open", "Path", "__import__", "eval", "exec", "read_text", "read_bytes"}


def import_problems(source: str) -> list[str]:
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            problems += [
                a.name for a in node.names if a.name.split(".")[0] not in ALLOWED_IMPORT_ROOTS
            ]
        elif isinstance(node, ast.ImportFrom) and (
            node.level or (node.module or "").split(".")[0] not in ALLOWED_IMPORT_ROOTS
        ):
            problems.append(node.module or ".")
    return problems


def reach_problems(source: str) -> list[str]:
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            problems.append(node.id)
        elif isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            problems.append(node.attr)
        elif (
            isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and ("DEMO_1A_APPROVED" in node.value or ".json" in node.value)
        ):
            problems.append(node.value)
    return problems


def non_docstring_strings(source: str) -> list[str]:
    tree = ast.parse(source)
    docstrings: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
            first = node.body[0] if node.body else None
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                docstrings.add(id(first.value))
    return [
        n.value
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docstrings
    ]


def outcome_token_problems(source: str) -> list[str]:
    return [s for s in non_docstring_strings(source) if s in CONTROL_OUTCOMES]


def test_demo3_derivation_imports_only_allowlist():
    assert import_problems(MODULE_SOURCE) == []
    for planted in (
        "import socket",
        "from pathlib import Path",
        "import subprocess",
        "import importlib",
        "from hayes_verify import demo1a_git_reader",
    ):
        assert import_problems(planted) != [], planted


def test_the_derivation_reads_no_file_and_names_no_profile():
    assert reach_problems(MODULE_SOURCE) == []
    assert reach_problems('open("x")') == ["open"]
    assert reach_problems('x = "docs/demo1a/DEMO_1A_APPROVED_PROFILE"') != []
    assert reach_problems('x = "profile.json"') != []
    assert reach_problems("y = p.read_text()") == ["read_text"]


def test_the_derivation_carries_no_outcome_or_discovery_token():
    assert outcome_token_problems(MODULE_SOURCE) == []
    assert outcome_token_problems('x = "PASS"') == ["PASS"]
    assert JOINED_STATE_TOKEN not in MODULE_SOURCE
    assert JOINED_STATE_TOKEN in "x = " + JOINED_STATE_TOKEN
    assert re.search(r"(?i)\bsupported\b", MODULE_SOURCE) is None
    assert re.search(r"(?i)\bsupported\b", "the supported set") is not None
    assert JOINED_FILE_TOKEN not in MODULE_PATH.name
    assert JOINED_FILE_TOKEN in "demo3_" + JOINED_FILE_TOKEN + "ion.py"


def test_derive_is_pure_and_deterministic():
    rows, records, ruling = copy.deepcopy(ROWS), applicable_records(), dict(PERMISSIVE)
    rows_before, records_before, ruling_before = (
        copy.deepcopy(rows),
        copy.deepcopy(records),
        copy.deepcopy(ruling),
    )
    first = d.derive(rows, ruling, records)
    second = d.derive(rows, ruling, records)
    assert first == second
    assert (rows, records, ruling) == (rows_before, records_before, ruling_before)
