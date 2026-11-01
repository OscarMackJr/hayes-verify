"""D44-18 / IDEM-05 / IDEM-06: the recovery decision table is total, load-bearing and never resumes
a consumed run, and the drift compare names the first changed binding (D44-10).

What this proves.
* `decide` returns a member of `ACTIONS` for every one of the 960 inputs of the seven domains,
  enumerated here with `itertools.product` (the test generates; the module may not), and refuses
  every malformed input instead of raising.
* A hand-written list of on-disk shapes, one per crash-matrix residue plus the ruled legacy rows
  (R44-08, R44-12) and four fallback shapes, returns its action; expected actions are spelt here as
  literals, never read from the module.
* Every action is reachable and every row of `RULES` decides some input; dropping any one row whose
  action is not the fallback's (an in-memory `monkeypatch` rebinding of `RULES`, then
  `monkeypatch.undo()`) changes at least one hand-written pair, and the three rows that decide
  what the fallback would (R2, R4, R7) are pinned to their literal tuples (R44-18).
* No input whose ledger names a run, or whose last state is after consumption, is resumed or
  started fresh (except a missing manifest, which starts fresh).
* `manifest_drift` compares exactly the manifest fields less `record_kind` and `run_id`, in the
  D44-10 order, and `missing_accept_states` returns only the accept events still missing.

What this does not prove. The entry's use of each action is plans 44-04, 44-05 and 44-07; the
crash residues themselves are built on disk by plans 44-08 and 44-09.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_recovery.py
"""

from __future__ import annotations

import itertools
import re
from typing import Final

import pytest

from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_recovery as recovery
from hayes_verify import run_service_terminal as terminal
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, is_success_shaped

BOOLEANS: Final[tuple[bool, ...]] = (False, True)
LAST_STATES: Final[tuple[str | None, ...]] = (
    None,
    "RECEIVED",
    "VALIDATED",
    "AUTHORIZED",
    "CONSUMED",
    "ACQUIRING",
    "EVALUATING",
    "SEALED",
    "BLOCKED",
    "FAILED",
)
LEDGER_VALUES: Final[tuple[str, ...]] = ("LEDGER_ABSENT", "LEDGER_THIS_RUN", "LEDGER_OTHER_RUN")
ACTION_NAMES: Final[tuple[str, ...]] = (
    "START_FRESH",
    "RESUME",
    "SEAL_BLOCKED_SPENT",
    "SEAL_FAILED_INTERRUPTED",
    "VERIFY_PACKAGE_THEN_SEAL",
    "FINISH_SEAL",
    "RETURN_DUPLICATE",
    "REFUSE_NOT_INTACT",
)
KEYS: Final[frozenset[str]] = frozenset(
    {
        "manifest_present",
        "chain_intact",
        "last_state",
        "ledger",
        "package_present",
        "terminal_present",
        "seal_intact",
    }
)
POST: Final[frozenset[str]] = frozenset({"CONSUMED", "ACQUIRING", "EVALUATING"})
FINAL: Final[frozenset[str]] = frozenset({"SEALED", "BLOCKED", "FAILED"})


def every_input() -> list[dict[str, object]]:
    """The full product of the seven domains, in a fixed order."""
    inputs: list[dict[str, object]] = []
    for values in itertools.product(
        BOOLEANS, BOOLEANS, LAST_STATES, LEDGER_VALUES, BOOLEANS, BOOLEANS, BOOLEANS
    ):
        manifest, chain_ok, last, ledger, package, terminal_ok, seal = values
        inputs.append(
            {
                "manifest_present": manifest,
                "chain_intact": chain_ok,
                "last_state": last,
                "ledger": ledger,
                "package_present": package,
                "terminal_present": terminal_ok,
                "seal_intact": seal,
            }
        )
    return inputs


def shape(**overrides: object) -> dict[str, object]:
    """An intact manifest and chain with no events, no ledger record, no package, no record."""
    state: dict[str, object] = {
        "manifest_present": True,
        "chain_intact": True,
        "last_state": None,
        "ledger": "LEDGER_ABSENT",
        "package_present": False,
        "terminal_present": False,
        "seal_intact": False,
    }
    state.update(overrides)
    return state


HAND_WRITTEN: Final[tuple[tuple[str, dict[str, object], str], ...]] = (
    ("fresh", shape(manifest_present=False), "START_FRESH"),
    ("manifest only", shape(), "RESUME"),
    ("received", shape(last_state="RECEIVED"), "RESUME"),
    ("validated", shape(last_state="VALIDATED"), "RESUME"),
    ("authorized", shape(last_state="AUTHORIZED"), "RESUME"),
    (
        "authorized, ledger this run",
        shape(last_state="AUTHORIZED", ledger="LEDGER_THIS_RUN"),
        "SEAL_FAILED_INTERRUPTED",
    ),
    (
        "consumed, ledger this run",
        shape(last_state="CONSUMED", ledger="LEDGER_THIS_RUN"),
        "SEAL_FAILED_INTERRUPTED",
    ),
    (
        "acquiring, ledger this run",
        shape(last_state="ACQUIRING", ledger="LEDGER_THIS_RUN"),
        "SEAL_FAILED_INTERRUPTED",
    ),
    (
        "evaluating, ledger this run",
        shape(last_state="EVALUATING", ledger="LEDGER_THIS_RUN"),
        "SEAL_FAILED_INTERRUPTED",
    ),
    (
        "evaluating with package",
        shape(last_state="EVALUATING", ledger="LEDGER_THIS_RUN", package_present=True),
        "VERIFY_PACKAGE_THEN_SEAL",
    ),
    (
        "terminal without final event at evaluating",
        shape(
            last_state="EVALUATING",
            ledger="LEDGER_THIS_RUN",
            package_present=True,
            terminal_present=True,
        ),
        "FINISH_SEAL",
    ),
    (
        "terminal without final event at authorized",
        shape(last_state="AUTHORIZED", ledger="LEDGER_OTHER_RUN", terminal_present=True),
        "FINISH_SEAL",
    ),
    (
        "sealed intact",
        shape(
            last_state="SEALED",
            ledger="LEDGER_THIS_RUN",
            package_present=True,
            terminal_present=True,
            seal_intact=True,
        ),
        "RETURN_DUPLICATE",
    ),
    (
        "blocked intact",
        shape(
            last_state="BLOCKED",
            ledger="LEDGER_OTHER_RUN",
            terminal_present=True,
            seal_intact=True,
        ),
        "RETURN_DUPLICATE",
    ),
    (
        "validated, ledger other run",
        shape(last_state="VALIDATED", ledger="LEDGER_OTHER_RUN"),
        "SEAL_BLOCKED_SPENT",
    ),
    (
        "manifest only, ledger other run",
        shape(ledger="LEDGER_OTHER_RUN"),
        "SEAL_BLOCKED_SPENT",
    ),
    (
        "legacy consumed, no ledger record (R44-08)",
        shape(last_state="CONSUMED"),
        "SEAL_FAILED_INTERRUPTED",
    ),
    (
        "legacy evaluating with package (R44-12)",
        shape(last_state="EVALUATING", package_present=True),
        "VERIFY_PACKAGE_THEN_SEAL",
    ),
    (
        "chain not intact",
        shape(chain_intact=False, last_state="SEALED", terminal_present=True, seal_intact=True),
        "REFUSE_NOT_INTACT",
    ),
    (
        "ledger this run at received",
        shape(last_state="RECEIVED", ledger="LEDGER_THIS_RUN"),
        "REFUSE_NOT_INTACT",
    ),
    (
        "ledger other run at consumed",
        shape(last_state="CONSUMED", ledger="LEDGER_OTHER_RUN"),
        "REFUSE_NOT_INTACT",
    ),
    (
        "package at authorized",
        shape(last_state="AUTHORIZED", package_present=True),
        "REFUSE_NOT_INTACT",
    ),
    (
        "sealed without an intact seal",
        shape(
            last_state="SEALED",
            ledger="LEDGER_THIS_RUN",
            package_present=True,
            terminal_present=True,
            seal_intact=False,
        ),
        "REFUSE_NOT_INTACT",
    ),
    (
        "failed without a terminal record",
        shape(last_state="FAILED", ledger="LEDGER_THIS_RUN", seal_intact=True),
        "REFUSE_NOT_INTACT",
    ),
)


def _row_index(rules: tuple[tuple[object, ...], ...], state: dict[str, object]) -> int | None:
    """This file's own first-match reading of a rules tuple, to find the row that decides."""
    values = (
        state["manifest_present"],
        state["chain_intact"],
        state["last_state"],
        state["ledger"],
        state["package_present"],
        state["terminal_present"],
        state["seal_intact"],
    )
    for index, row in enumerate(rules):
        matched = True
        for cell, value in zip(row[:7], values):
            if cell is None:
                continue
            if isinstance(cell, frozenset):
                matched = matched and value in cell
            else:
                matched = matched and cell is value
        if matched:
            return index
    return None


def test_the_decision_table_is_total_over_every_input() -> None:
    inputs = every_input()
    assert len(inputs) == 960
    for state in inputs:
        assert recovery.decide(state) in ACTION_NAMES, state


def test_the_hand_written_rows_return_their_action() -> None:
    assert len(HAND_WRITTEN) >= 24
    for label, state, action in HAND_WRITTEN:
        assert recovery.decide(state) == action, label


def test_every_action_is_reachable_and_every_rule_fires() -> None:
    inputs = every_input()
    reached = {recovery.decide(state) for state in inputs}
    assert reached == set(ACTION_NAMES)
    deciding = {_row_index(recovery.RULES, state) for state in inputs}
    assert set(range(len(recovery.RULES))) <= deciding
    assert len(recovery.RULES) == 11
    for state in inputs:
        index = _row_index(recovery.RULES, state)
        expected = "REFUSE_NOT_INTACT" if index is None else recovery.RULES[index][7]
        assert recovery.decide(state) == expected, state


def _changed_pairs() -> list[str]:
    return [label for label, state, action in HAND_WRITTEN if recovery.decide(state) != action]


def test_dropping_a_rule_changes_a_hand_written_row(monkeypatch: pytest.MonkeyPatch) -> None:
    """R44-18: every row whose action is not the fallback's is dropped in turn (eight rows)."""
    original = recovery.RULES
    assert _changed_pairs() == []
    dropped = 0
    for index in range(len(original)):
        if original[index][7] == "REFUSE_NOT_INTACT":
            continue
        monkeypatch.setattr(recovery, "RULES", original[:index] + original[index + 1 :])
        assert _changed_pairs() != [], f"row {index + 1} is not load-bearing"
        monkeypatch.undo()
        assert _changed_pairs() == []
        dropped += 1
    assert dropped == 8
    assert recovery.RULES is original


def test_the_fallback_equivalent_rows_are_pinned() -> None:
    """R44-18: R2, R4 and R7 decide what the fallback would, so each is pinned to its literal."""
    assert len(recovery.RULES) == 11
    assert recovery.RULES[1] == (True, False, None, None, None, None, None, "REFUSE_NOT_INTACT")
    assert recovery.RULES[3] == (
        True,
        True,
        frozenset({"SEALED", "BLOCKED", "FAILED"}),
        None,
        None,
        None,
        None,
        "REFUSE_NOT_INTACT",
    )
    assert recovery.RULES[6] == (True, True, None, None, True, False, None, "REFUSE_NOT_INTACT")


def test_a_malformed_decision_input_is_refused_not_raised() -> None:
    missing = shape()
    del missing["seal_intact"]
    extra = shape()
    extra["run_id"] = "x"
    malformed: list[object] = [
        None,
        [],
        ["manifest_present"],
        missing,
        extra,
        shape(last_state="PENDING"),
        shape(last_state=3),
        shape(ledger="ABSENT"),
        shape(manifest_present=1),
    ]
    for state in malformed:
        assert recovery.decide(state) == "REFUSE_NOT_INTACT", state


def test_no_rule_leads_to_a_second_consumption() -> None:
    for state in every_input():
        action = recovery.decide(state)
        spent = state["ledger"] in ("LEDGER_THIS_RUN", "LEDGER_OTHER_RUN")
        late = state["last_state"] in POST or state["last_state"] in FINAL
        if not (spent or late):
            continue
        assert action != "RESUME", state
        if state["manifest_present"]:
            assert action != "START_FRESH", state


def _manifest() -> dict[str, object]:
    return {
        "record_kind": "kind",
        "run_id": "run",
        "request_digest": "a" * 64,
        "request_record_sha256": "b" * 64,
        "authorization_record_sha256": "c" * 64,
        "profile_document_sha256": "d" * 64,
        "ems_authority_pin": {"commit": "e" * 40},
        "control_ids": ["CTRL-001"],
        "target_repository": "owner/name",
        "commit_sha": "f" * 40,
        "hayes_code_commit": "0" * 40,
        "fixture_corpus_sha256": "1" * 64,
    }


def test_manifest_drift_names_the_first_differing_binding() -> None:
    causes = (
        ("request_digest", "REQUEST_DIGEST"),
        ("request_record_sha256", "REQUEST_RECORD_SHA256"),
        ("authorization_record_sha256", "AUTHORIZATION_RECORD_SHA256"),
        ("profile_document_sha256", "PROFILE_DOCUMENT_SHA256"),
        ("ems_authority_pin", "EMS_AUTHORITY_PIN"),
        ("control_ids", "CONTROL_IDS"),
        ("target_repository", "TARGET_REPOSITORY"),
        ("commit_sha", "COMMIT_SHA"),
        ("hayes_code_commit", "HAYES_CODE_COMMIT"),
        ("fixture_corpus_sha256", "FIXTURE_CORPUS_SHA256"),
    )
    stored = _manifest()
    for binding, cause in causes:
        fresh = _manifest()
        fresh[binding] = "changed"
        assert recovery.manifest_drift(stored, fresh) == cause, binding
    fresh = _manifest()
    fresh["hayes_code_commit"] = "9" * 40
    fresh["request_record_sha256"] = "9" * 64
    assert recovery.manifest_drift(stored, fresh) == "REQUEST_RECORD_SHA256"
    assert recovery.manifest_drift(stored, _manifest()) is None
    fresh = _manifest()
    fresh["record_kind"] = "other"
    fresh["run_id"] = "other"
    assert recovery.manifest_drift(stored, fresh) is None
    for bad in (None, []):
        assert recovery.manifest_drift(bad, stored) == "REQUEST_DIGEST"
        assert recovery.manifest_drift(stored, bad) == "REQUEST_DIGEST"


def test_the_drift_bindings_are_the_manifest_fields_less_kind_and_run_id() -> None:
    bindings = recovery.DRIFT_BINDINGS
    assert set(bindings) == chain.MANIFEST_FIELDS - {"record_kind", "run_id"}
    assert len(bindings) == 11
    assert len(set(bindings)) == 11
    assert set(recovery.CAUSE_OF_BINDING) == set(bindings)
    for binding in bindings:
        cause = recovery.CAUSE_OF_BINDING[binding]
        assert cause == binding.upper()
        assert re.fullmatch(terminal.CAUSE_CODE_PATTERN, cause), cause
        assert not is_success_shaped(cause), cause
        assert cause not in CONTROL_OUTCOMES


def test_missing_accept_states_appends_only_what_is_missing() -> None:
    assert recovery.missing_accept_states(None) == ("RECEIVED", "VALIDATED", "AUTHORIZED")
    assert recovery.missing_accept_states("RECEIVED") == ("VALIDATED", "AUTHORIZED")
    assert recovery.missing_accept_states("VALIDATED") == ("AUTHORIZED",)
    for other in ("AUTHORIZED", "CONSUMED", "SEALED", "X", 7):
        assert recovery.missing_accept_states(other) == (), other


def test_the_recovery_names_equal_their_values() -> None:
    names = (*ACTION_NAMES, *LEDGER_VALUES)
    for name in names:
        assert getattr(recovery, name) == name
        assert re.fullmatch("[A-Z][A-Z0-9_]*", name), name
        assert not is_success_shaped(name), name
        assert name not in CONTROL_OUTCOMES
    assert recovery.ACTIONS == ACTION_NAMES
    assert len(set(recovery.ACTIONS)) == 8
    assert recovery.DECISION_KEYS == KEYS
    assert tuple(lifecycle.STATES) == LAST_STATES[1:]


RETAINED_A: Final[str] = "2" * 64
RETAINED_B: Final[str] = "3" * 64


def _drift_pair() -> tuple[dict[str, object], dict[str, object]]:
    stored = _manifest()
    fresh = _manifest()
    stored["retained_set_sha256"] = RETAINED_A
    fresh["retained_set_sha256"] = RETAINED_A
    return stored, fresh


def test_the_retained_set_binding_drifts_last() -> None:
    stored, fresh = _drift_pair()
    assert recovery.manifest_drift(stored, fresh) is None
    fresh["retained_set_sha256"] = RETAINED_B
    assert recovery.manifest_drift(stored, fresh) == "RETAINED_SET_SHA256"
    fresh["fixture_corpus_sha256"] = "9" * 64
    assert recovery.manifest_drift(stored, fresh) == "FIXTURE_CORPUS_SHA256"
    null_stored, null_fresh = _manifest(), _manifest()
    null_stored["retained_set_sha256"] = None
    null_fresh["retained_set_sha256"] = RETAINED_A
    assert recovery.manifest_drift(null_stored, null_fresh) == "RETAINED_SET_SHA256"
    assert recovery.DRIFT_BINDINGS[-1] == "retained_set_sha256"


def test_the_retained_set_drift_binding_is_load_bearing() -> None:
    stored, fresh = _drift_pair()
    fresh["retained_set_sha256"] = RETAINED_B
    assert recovery.manifest_drift(stored, fresh) == "RETAINED_SET_SHA256"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(recovery, "DRIFT_BINDINGS", recovery.DRIFT_BINDINGS[:-1])
        assert recovery.manifest_drift(stored, fresh) is None
    finally:
        patch.undo()
    assert recovery.manifest_drift(stored, fresh) == "RETAINED_SET_SHA256"
