"""Negative controls proving every D20-07 structural rule in
`schemas/demo1a_reconciliation_record.schema.json` actually fires (Phase 20 plan 20-02 Task 1,
T-20-15, T-20-16, T-20-19).

CLAUDE.md's own rule: a structural constraint is a mitigation only "with the negative control that
proves rejection fires". Every test here mutates a `copy.deepcopy` of the **committed** record by
exactly one targeted change -- never a hand-typed fixture -- so a passing test proves the SCHEMA
rejects that mutation, not that some hand-built object was already invalid.

`test_the_unmutated_committed_record_validates` is the positive control. Without it every rejection
test below could be passing because the schema rejects everything.

Shape copied from `tests/test_demo0_summary_schema.py`: the schema is loaded through
`demo1a_reconciliation.SCHEMA_PATH`, `Draft202012Validator.check_schema` runs at import so a
malformed schema fails at collection rather than inside a test, and the committed artifact is the
base record.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_reconciliation_schema.py
"""

from __future__ import annotations

import copy
import json
from typing import Final

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_reconciliation as m


def _schema() -> dict:
    return json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))


Draft202012Validator.check_schema(_schema())

_SCHEMA: Final[dict] = _schema()
_BASE_RECORD: Final[dict] = json.loads(m.RECORD_PATH.read_text(encoding="utf-8"))

# A 40-hex object name that is neither pinned commit: structurally well formed, so only the
# citation's `commit` enum can reject it.
_UNPINNED_COMMIT: Final[str] = "0" * 40


def _record() -> dict:
    return copy.deepcopy(_BASE_RECORD)


def _judged_row(record: dict) -> dict:
    """The first row carrying a judgement. Every judgement-level mutation below lands here, so the
    mutation is applied to a real authored judgement rather than to a synthetic one."""
    return next(row for row in record["rows"] if row["judgement"] is not None)


def _errors(record: dict) -> list[str]:
    return [
        f"{error.json_path}: {error.message}"
        for error in Draft202012Validator(_SCHEMA).iter_errors(record)
    ]


def _assert_rejected(record: dict) -> str:
    """Assert at least one `ValidationError`, and return the joined messages so a caller can name
    which constraint it expected to fire."""
    errors = _errors(record)
    assert errors, "the schema accepted the mutation"
    return " | ".join(errors)


# ---------------------------------------------------------------------------------------------
# The positive control
# ---------------------------------------------------------------------------------------------


def test_the_unmutated_committed_record_validates() -> None:
    assert _errors(_BASE_RECORD) == []


# ---------------------------------------------------------------------------------------------
# additionalProperties: false, at every object level (D20-07)
# ---------------------------------------------------------------------------------------------


def _inject_unknown_key(record: dict, level: str) -> None:
    if level == "root":
        record["surprise"] = 1
    elif level == "row":
        record["rows"][0]["surprise"] = 1
    elif level == "judgement":
        _judged_row(record)["judgement"]["surprise"] = 1
    elif level == "citation":
        _judged_row(record)["judgement"]["citations"][0]["surprise"] = 1
    else:  # pragma: no cover - a typo in the parametrization, not a behaviour
        raise AssertionError(f"unknown object level {level!r}")


@pytest.mark.parametrize("level", ["root", "row", "judgement", "citation"])
def test_an_unknown_key_is_rejected_at_every_object_level(level: str) -> None:
    record = _record()
    _inject_unknown_key(record, level)
    assert "surprise" in _assert_rejected(record)


# ---------------------------------------------------------------------------------------------
# A judgement's three mandatory carriers: rationale, citations, charter clause (D20-07)
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("mutation", "value"),
    [("absent", None), ("empty", ""), ("thirty-nine-characters", "x" * 39)],
    ids=["absent", "empty", "thirty-nine-characters"],
)
def test_a_judgement_without_a_rationale_is_rejected(mutation: str, value: str | None) -> None:
    record = _record()
    judgement = _judged_row(record)["judgement"]
    if mutation == "absent":
        del judgement["rationale"]
    else:
        judgement["rationale"] = value
    _assert_rejected(record)


@pytest.mark.parametrize("mutation", ["absent", "empty"])
def test_a_judgement_without_a_citation_is_rejected(mutation: str) -> None:
    record = _record()
    judgement = _judged_row(record)["judgement"]
    if mutation == "absent":
        del judgement["citations"]
    else:
        judgement["citations"] = []
    _assert_rejected(record)


@pytest.mark.parametrize("mutation", ["absent", "not-a-clause"])
def test_a_judgement_without_a_charter_clause_is_rejected(mutation: str) -> None:
    record = _record()
    judgement = _judged_row(record)["judgement"]
    if mutation == "absent":
        del judgement["charter_clause"]
    else:
        judgement["charter_clause"] = "not-a-clause"
    _assert_rejected(record)


# ---------------------------------------------------------------------------------------------
# A citation is a role-typed commit:path:blob triple on one of the two pinned commits (D20-07)
# ---------------------------------------------------------------------------------------------


def _break_citation(citation: dict, mutation: str) -> None:
    if mutation == "ten-character-commit":
        citation["commit"] = "ee9aa25545"
    elif mutation == "unpinned-forty-hex-commit":
        citation["commit"] = _UNPINNED_COMMIT
    elif mutation == "path-with-a-colon":
        citation["path"] = f"{citation['commit']}:{citation['path']}"
    elif mutation == "empty-path":
        citation["path"] = ""
    elif mutation == "ten-character-blob":
        citation["blob"] = citation["blob"][:10]
    elif mutation == "role-witness":
        citation["role"] = "witness"
    else:  # pragma: no cover - a typo in the parametrization, not a behaviour
        raise AssertionError(f"unknown citation mutation {mutation!r}")


@pytest.mark.parametrize(
    "mutation",
    [
        "ten-character-commit",
        "unpinned-forty-hex-commit",
        "path-with-a-colon",
        "empty-path",
        "ten-character-blob",
        "role-witness",
    ],
)
def test_a_citation_that_is_not_commit_path_blob_is_rejected(mutation: str) -> None:
    record = _record()
    # The judgement's own second citation is mutated where one exists, so the row-level
    # classified-artifact citation stays intact and only the citation constraint can fire.
    citations = _judged_row(record)["judgement"]["citations"]
    _break_citation(citations[-1], mutation)
    _assert_rejected(record)


# ---------------------------------------------------------------------------------------------
# The fifth state is derived, never judged (D20-05)
# ---------------------------------------------------------------------------------------------


def test_the_fifth_state_cannot_be_judged_as_a_technical_state() -> None:
    record = _record()
    _judged_row(record)["judgement"]["technical_state"] = m.BLOCKED_PENDING_AUTHORITY
    assert m.BLOCKED_PENDING_AUTHORITY in _assert_rejected(record)
    # Non-vacuity: the same slot accepts every state a judgement may actually carry.
    for state in m.TECHNICAL_STATES:
        accepted = _record()
        judged = _judged_row(accepted)
        judged["judgement"]["technical_state"] = state
        judged["outcome"]["final_state"] = state
        assert _errors(accepted) == [], state


# ---------------------------------------------------------------------------------------------
# An authority dependency carries its reason, and only then (D20-05)
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("mutation", ["true-with-a-null-reason", "false-with-a-string-reason"])
def test_an_authority_dependency_without_a_reason_is_rejected(mutation: str) -> None:
    record = _record()
    judgement = _judged_row(record)["judgement"]
    if mutation == "true-with-a-null-reason":
        judgement["depends_on_unheld_authority"] = True
        judgement["authority_dependency_reason"] = None
    else:
        judgement["depends_on_unheld_authority"] = False
        judgement["authority_dependency_reason"] = "a reason that should not be here at all"
    _assert_rejected(record)


# ---------------------------------------------------------------------------------------------
# No agent may record a developer review (CLAUDE.md, Human checkpoints)
# ---------------------------------------------------------------------------------------------


def test_the_record_cannot_claim_developer_review() -> None:
    record = _record()
    record["judgement_review_state"] = "REVIEWED_BY_DEVELOPER"
    assert "AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER" in _assert_rejected(record)


# ---------------------------------------------------------------------------------------------
# Record-level and row-level consistency the schema itself can carry
# ---------------------------------------------------------------------------------------------


def test_a_complete_record_with_unjudged_paths_is_rejected() -> None:
    """The contradiction is planted, never borrowed from how far judging happens to have got.

    Until plan 20-10 the committed record carried unjudged paths, so this test could mutate
    `record_status` to `COMPLETE` and let the existing unjudged list supply the contradiction.
    That precondition was a property of the phase's timetable rather than of the constraint under
    test, and it expired the moment the record reached 289 judged. The mutation now plants the
    unjudged path itself against the committed `COMPLETE` status, so the same schema conditional
    -- `record_status` `COMPLETE` implies `unjudged_paths` `maxItems` 0 -- is exercised whatever
    the record's judged count is, and no later wave can arm or disarm it.
    """
    record = _record()
    assert record["record_status"] == "COMPLETE", record["record_status"]
    assert record["unjudged_paths"] == [], record["unjudged_paths"]
    record["unjudged_paths"] = [_judged_row(record)["path"]]
    _assert_rejected(record)


def test_origin_status_fields_cannot_be_labelled_authoritative() -> None:
    record = _record()
    row = next(r for r in record["rows"] if r["origin_status_fields"])
    row["origin_status_authority"] = "AUTHORITATIVE"
    assert "NON_AUTHORITATIVE" in _assert_rejected(record)


def test_a_row_with_a_judgement_but_no_outcome_is_rejected() -> None:
    record = _record()
    _judged_row(record)["outcome"] = None
    _assert_rejected(record)


# ---------------------------------------------------------------------------------------------
# D20-08: an untracked or absent row cannot carry a branch_blob, and a tracked row cannot drop
# it (review WR-05, T-20-138)
# ---------------------------------------------------------------------------------------------


def test_an_untracked_row_cannot_carry_a_branch_blob() -> None:
    record = _record()
    row = next(
        r
        for r in record["rows"]
        if r["presence_class"] in ("UNTRACKED_SAME", "UNTRACKED_DIFF", "ABSENT")
    )
    assert row["branch_blob"] is None, row["presence_class"]
    row["branch_blob"] = row["origin_blob"]
    _assert_rejected(record)


def test_a_tracked_row_cannot_have_a_null_branch_blob() -> None:
    record = _record()
    row = next(
        r for r in record["rows"] if r["presence_class"] in ("TRACKED_SAME", "TRACKED_DIFF")
    )
    assert row["branch_blob"] is not None, row["presence_class"]
    row["branch_blob"] = None
    _assert_rejected(record)


# ---------------------------------------------------------------------------------------------
# A `prefix_suffix` group rule without a string suffix is rejected (U-03, review WR-06, T-20-136)
# ---------------------------------------------------------------------------------------------


def test_a_prefix_suffix_rule_without_a_string_suffix_is_rejected() -> None:
    rules = m.load_group_rules(m.GROUP_RULES_PATH)
    mutated = copy.deepcopy(rules)
    prefix_suffix_rules = [r for r in mutated["rules"] if r["match"] == "prefix_suffix"]
    assert prefix_suffix_rules, "the committed rules no longer carry a prefix_suffix rule"
    for rule in prefix_suffix_rules:
        rule["suffix"] = None
    validator = m._validator_for("population_group_rules")
    errors = list(validator.iter_errors(mutated))
    assert errors, "the schema accepted a prefix_suffix rule without a string suffix"


# ---------------------------------------------------------------------------------------------
# `uniqueItems` on `unjudged_paths` and `charter_clauses` (review IN-08, T-20-139)
# ---------------------------------------------------------------------------------------------


def test_a_repeated_unjudged_path_is_rejected() -> None:
    record = _record()
    record["record_status"] = "INCOMPLETE_JUDGEMENT"
    repeated_path = record["rows"][0]["path"]
    record["unjudged_paths"] = [repeated_path, repeated_path]
    _assert_rejected(record)


def test_a_repeated_charter_clause_is_rejected() -> None:
    record = _record()
    assert len(record["charter_clauses"]) == 14
    record["charter_clauses"][-1] = copy.deepcopy(record["charter_clauses"][0])
    assert len(record["charter_clauses"]) == 14
    _assert_rejected(record)
