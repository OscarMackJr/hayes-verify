"""Pure derivation of each control's two evidence states under a recorded design ruling (DESIGN-02).

This module is pure: it imports only `__future__` and `typing`, reads no file, path, git object,
environment variable or network, and returns new data without mutating its inputs.

Two terms are defined here, before any evaluator exists, and the design record carries the same
text character for character.

Fixture-evaluable: a control is fixture-evaluable when, under the recorded design ruling, a
Phase 36 evaluator could compare fixture-supplied observed content against an admitted criterion
for it: its design row proposes a criterion rather than recording an unsupported reason, and every
gating design fork the row depends on is ruled to a value that admits it. A fork that is not ruled
never admits it.

Live-reachable: a control is live-reachable when real EMS applicability authority at the confirmed
pin resolves it as applicable, its design row proposes a criterion, and every gating design fork
the row depends on, other than the test-only applicability seam, is ruled to a value that admits
it. A fork that is not ruled never admits it. Live-reachable states what a live run could reach; it
authorizes no run.

`derive` gives every control one boolean and one reason code for each term. The ruling is a closed
typed input: each of the seven forks holds an admitted value or `NOT_RULED`. `NOT_RULED` is in no
enabling set, so leaving a fork unruled can never move a control toward evaluable. Live
reachability is computed from the applicability records passed in and is never a constant.
"""

from __future__ import annotations

from typing import Final, Mapping, Sequence  # noqa: UP035 -- the import closure is typing only

FIXTURE_EVALUABLE_DEFINITION: Final[str] = (
    "A control is fixture-evaluable when, under the recorded design ruling, a Phase 36 evaluator "
    "could compare fixture-supplied observed content against an admitted criterion for it: its "
    "design row proposes a criterion rather than recording an unsupported reason, and every "
    "gating design fork the row depends on is ruled to a value that admits it. A fork that is "
    "not ruled never admits it."
)

LIVE_REACHABLE_DEFINITION: Final[str] = (
    "A control is live-reachable when real EMS applicability authority at the confirmed pin "
    "resolves it as applicable, its design row proposes a criterion, and every gating design "
    "fork the row depends on, other than the test-only applicability seam, is ruled to a value "
    "that admits it. A fork that is not ruled never admits it. Live-reachable states what a "
    "live run could reach; it authorizes no run."
)

NOT_RULED: Final[str] = "NOT_RULED"

FORK_IDS: Final[tuple[str, ...]] = (
    "SEAM",
    "CRITERIA_SOURCE",
    "NO_CRITERION_OUTCOME",
    "VOCABULARY",
    "PRESENCE_ONLY",
    "EMS_ACQUISITION",
    "CTRL_033",
)

ADMITTED_VALUES: Final[Mapping[str, tuple[str, ...]]] = {
    "SEAM": ("ADMIT_TEST_ONLY_SEAM", "DO_NOT_ADMIT_SEAM"),
    "CRITERIA_SOURCE": ("DEVELOPER_RULED_CRITERIA", "HAYES_PROPOSED_CRITERIA"),
    "NO_CRITERION_OUTCOME": ("EMIT_UNSUPPORTED_OUTCOME", "EMIT_AUTHORITY_GAP_OUTCOME"),
    "VOCABULARY": ("SIX_TOKEN_CONTROL_OUTCOMES", "NO_PASS_EVIDENCE_VOCABULARY"),
    "PRESENCE_ONLY": (
        "PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW",
        "PRESENCE_ONLY_NOT_COUNTED",
    ),
    "EMS_ACQUISITION": ("SUPPLIED_DIGEST_BOUND_ARTIFACT", "EMS_SERVICE_CALL"),
    "CTRL_033": ("CTRL_033_UNSUPPORTED_BY_DESIGN", "CTRL_033_NARROWER_CLAIM"),
}

# A fork that changes what a control with no admitted criterion emits, not whether one is admitted.
NON_GATING_FORKS: Final[frozenset[str]] = frozenset({"NO_CRITERION_OUTCOME"})

# A gating fork admits a row only at these values; NOT_RULED is in none of them.
ENABLING_VALUES: Final[Mapping[str, frozenset[str]]] = {
    "SEAM": frozenset({"ADMIT_TEST_ONLY_SEAM"}),
    "CRITERIA_SOURCE": frozenset({"HAYES_PROPOSED_CRITERIA"}),
    "VOCABULARY": frozenset({"SIX_TOKEN_CONTROL_OUTCOMES", "NO_PASS_EVIDENCE_VOCABULARY"}),
    "PRESENCE_ONLY": frozenset({"PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW"}),
    "EMS_ACQUISITION": frozenset({"SUPPLIED_DIGEST_BOUND_ARTIFACT"}),
    "CTRL_033": frozenset({"CTRL_033_NARROWER_CLAIM"}),
}

GATING_FORKS: Final[tuple[str, ...]] = tuple(f for f in FORK_IDS if f not in NON_GATING_FORKS)
LIVE_GATING_FORKS: Final[tuple[str, ...]] = tuple(f for f in GATING_FORKS if f != "SEAM")

FIXTURE_EVALUABLE_REASON: Final[str] = "FIXTURE_EVALUABLE_UNDER_RULING"
LIVE_REACHABLE_REASON: Final[str] = "LIVE_REACHABLE_UNDER_RULING"
APPLICABILITY_CODE_ABSENT: Final[str] = "APPLICABILITY_CODE_ABSENT"

_BLOCKING_REASON: Final[Mapping[str, str]] = {
    "DO_NOT_ADMIT_SEAM": "SEAM_NOT_ADMITTED",
    "DEVELOPER_RULED_CRITERIA": "CRITERION_NOT_DEVELOPER_RULED",
    "PRESENCE_ONLY_NOT_COUNTED": "PRESENCE_ONLY_NOT_COUNTED",
    "EMS_SERVICE_CALL": "EMS_SERVICE_CALL_NOT_EXERCISABLE",
    "CTRL_033_UNSUPPORTED_BY_DESIGN": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
}

_CRITERION_KIND: Final[str] = "CRITERION"
_UNSUPPORTED_KIND: Final[str] = "UNSUPPORTED_REASON"
_APPLICABLE_TOKEN: Final[str] = "APPLICABLE"
_STATES: Final[tuple[str, str]] = ("fixture_evaluable", "live_reachable")


class DerivationInputError(ValueError):
    """A ruling, row or applicability record is not of the closed shape `derive` accepts."""


def all_not_ruled() -> dict[str, str]:
    """A fresh ruling with every fork at NOT_RULED."""
    return {fork: NOT_RULED for fork in FORK_IDS}


def validate_ruling(ruling: object) -> None:
    """Refuse any ruling that is not exactly one admitted value or NOT_RULED per fork."""
    if not isinstance(ruling, Mapping):
        raise DerivationInputError("ruling: not a mapping")
    missing = [fork for fork in FORK_IDS if fork not in ruling]
    extra = [str(key) for key in ruling if key not in FORK_IDS]
    if missing or extra:
        raise DerivationInputError(f"ruling: missing {missing} extra {extra}")
    for fork in FORK_IDS:
        if ruling[fork] not in ADMITTED_VALUES[fork] + (NOT_RULED,):
            raise DerivationInputError(f"ruling: unadmitted value for {fork}")


def _row_problems(rows: object) -> None:
    if isinstance(rows, (str, bytes)) or not isinstance(rows, Sequence):
        raise DerivationInputError("rows: not a sequence")
    seen: set[str] = set()
    for index, row in enumerate(rows):
        if not isinstance(row, Mapping):
            raise DerivationInputError(f"rows[{index}]: not a mapping")
        control_id = row.get("control_id")
        if not isinstance(control_id, str) or control_id in seen:
            raise DerivationInputError(f"rows[{index}]: control_id absent or duplicated")
        seen.add(control_id)
        proposal = row.get("proposal")
        if not isinstance(proposal, Mapping):
            raise DerivationInputError(f"{control_id}: proposal not a mapping")
        kind = proposal.get("kind")
        if kind not in (_CRITERION_KIND, _UNSUPPORTED_KIND):
            raise DerivationInputError(f"{control_id}: proposal.kind not admitted")
        if kind == _UNSUPPORTED_KIND and not isinstance(proposal.get("code"), str):
            raise DerivationInputError(f"{control_id}: proposal.code absent")
        dependencies = row.get("fork_dependencies")
        if not isinstance(dependencies, list) or any(d not in FORK_IDS for d in dependencies):
            raise DerivationInputError(f"{control_id}: fork_dependencies not known fork ids")


def _code_is_well_formed(code: str) -> bool:
    if not code or not ("A" <= code[0] <= "Z"):
        return False
    return all(("A" <= c <= "Z") or ("0" <= c <= "9") or c == "_" for c in code)


def _record_map(rows: Sequence[Mapping], records: object) -> dict[str, Mapping]:
    if isinstance(records, (str, bytes)) or not isinstance(records, Sequence):
        raise DerivationInputError("applicability_records: not a sequence")
    mapped: dict[str, Mapping] = {}
    for index, record in enumerate(records):
        if not isinstance(record, Mapping):
            raise DerivationInputError(f"applicability_records[{index}]: not a mapping")
        control_id = record.get("control_id")
        if not isinstance(control_id, str) or control_id in mapped:
            raise DerivationInputError(f"applicability_records[{index}]: control_id bad")
        if not isinstance(record.get("applicability"), str):
            raise DerivationInputError(f"{control_id}: applicability not a string")
        code = record.get("code")
        if code is not None and not (isinstance(code, str) and _code_is_well_formed(code)):
            raise DerivationInputError(f"{control_id}: code malformed")
        mapped[control_id] = record
    row_ids = [row["control_id"] for row in rows]
    if set(mapped) != set(row_ids):
        raise DerivationInputError("applicability_records: ids differ from row ids")
    return mapped


def _blocking_reason(row: Mapping, ruling: Mapping[str, str], forks: Sequence[str]) -> str | None:
    """The reason the first blocking gating fork gives, in FORK_IDS order, or None."""
    dependencies = row["fork_dependencies"]
    for fork in forks:
        if fork not in dependencies:
            continue
        value = ruling[fork]
        if value == NOT_RULED:
            return f"FORK_NOT_RULED_{fork}"
        if value not in ENABLING_VALUES[fork]:
            return _BLOCKING_REASON[value]
    return None


def _state(value: bool, reason: str) -> dict:
    return {"value": value, "reason": reason}


def _counts(reasons: Sequence[str]) -> dict[str, int]:
    return {reason: reasons.count(reason) for reason in sorted(set(reasons))}


def derive(
    rows: Sequence[Mapping], ruling: Mapping[str, str], applicability_records: Sequence[Mapping]
) -> dict:
    """Every control's fixture_evaluable and live_reachable state, each a boolean and a reason."""
    validate_ruling(ruling)
    _row_problems(rows)
    records = _record_map(rows, applicability_records)
    controls: list[dict] = []
    for row in rows:
        control_id = row["control_id"]
        proposal = row["proposal"]
        unsupported = proposal["kind"] == _UNSUPPORTED_KIND
        fixture_block = proposal["code"] if unsupported else None
        fixture_block = fixture_block or _blocking_reason(row, ruling, GATING_FORKS)
        fixture = (
            _state(False, fixture_block)
            if fixture_block
            else _state(True, FIXTURE_EVALUABLE_REASON)
        )
        record = records[control_id]
        live_block = None
        if record["applicability"] != _APPLICABLE_TOKEN:
            live_block = record.get("code") or APPLICABILITY_CODE_ABSENT
        elif unsupported:
            live_block = proposal["code"]
        else:
            live_block = _blocking_reason(row, ruling, LIVE_GATING_FORKS)
        live = _state(False, live_block) if live_block else _state(True, LIVE_REACHABLE_REASON)
        controls.append(
            {"control_id": control_id, "fixture_evaluable": fixture, "live_reachable": live}
        )
    total = len(controls)
    fixture_count = sum(1 for c in controls if c["fixture_evaluable"]["value"])
    live_count = sum(1 for c in controls if c["live_reachable"]["value"])
    return {
        "controls": controls,
        "control_total": total,
        "fixture_evaluable_count": fixture_count,
        "fixture_evaluable_complement": total - fixture_count,
        "live_reachable_count": live_count,
        "live_reachable_complement": total - live_count,
        "fixture_evaluable_reason_counts": _counts(
            [c["fixture_evaluable"]["reason"] for c in controls]
        ),
        "live_reachable_reason_counts": _counts([c["live_reachable"]["reason"] for c in controls]),
    }


def _permissive_value(fork: str) -> str:
    admitted = ADMITTED_VALUES[fork]
    if fork in NON_GATING_FORKS:
        return admitted[0]
    return next(value for value in admitted if value in ENABLING_VALUES[fork])


def _view(
    rows: Sequence[Mapping], records: Sequence[Mapping], fork: str, value: str, permissive: bool
) -> dict:
    ruling = {
        other: (_permissive_value(other) if permissive else NOT_RULED) for other in FORK_IDS
    }
    ruling[fork] = value
    return derive(rows, ruling, records)


def _figures(result: Mapping) -> dict[str, int]:
    return {
        "fixture_evaluable_count": result["fixture_evaluable_count"],
        "live_reachable_count": result["live_reachable_count"],
    }


def _moved(result: Mapping, reference: Mapping) -> list[str]:
    moved: list[str] = []
    for now, before in zip(result["controls"], reference["controls"]):
        if any(now[state]["value"] != before[state]["value"] for state in _STATES):
            moved.append(now["control_id"])
    return moved


def fork_consequences(rows: Sequence[Mapping], applicability_records: Sequence[Mapping]) -> list:
    """Per fork and value, the counts and the controls moved, each computed through `derive`.

    Both views are hypotheticals computed by `derive`, not rulings."""
    entries: list[dict] = []
    for fork in FORK_IDS:
        values: list[dict] = []
        reference = {
            permissive: _view(rows, applicability_records, fork, NOT_RULED, permissive)
            for permissive in (False, True)
        }
        for value in ADMITTED_VALUES[fork] + (NOT_RULED,):
            baseline = _view(rows, applicability_records, fork, value, False)
            permissive = _view(rows, applicability_records, fork, value, True)
            values.append(
                {
                    "value": value,
                    "baseline_view": _figures(baseline),
                    "permissive_view": _figures(permissive),
                    "moved_in_permissive_view": _moved(permissive, reference[True]),
                }
            )
        entries.append(
            {
                "fork_id": fork,
                "rows_depending": [
                    row["control_id"] for row in rows if fork in row["fork_dependencies"]
                ],
                "values": values,
            }
        )
    return entries
