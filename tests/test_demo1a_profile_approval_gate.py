"""PROFILE-02, D23-16 (as revised in 23-04-PLAN.md), D23-17, D23-19: the Phase 23 approval gate.

The Phase 21 gate proves a ruling was recorded, never what it says (accepted row T-21-18), and it
never checks the EMS pin. The first two items reproduce both gaps against the unchanged Phase 21
gate. The rest prove the Phase 23 gate closes them.

Every ruling record and profile in this file is SYNTHETIC: built in memory, committed only into a
throwaway repository under `tmp_path` through `_throwaway_git`, and never a developer ruling.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_approval_gate.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
from collections import Counter
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Final

import pytest
from test_demo1a_applicability_resolution import (
    _SYN_CONTROL_ID,
    _SYN_WHEN,
    _synthetic_control,
    _throwaway_applicability_repository,
)
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway
from test_demo1a_readonly_proof import _throwaway_git

from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify import demo1a_profile_conditions as conditions
from hayes_verify import demo1a_profile_consumption_gate as phase21_gate

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT
    / "tests"
    / "fixtures"
    / "demo1a"
    / "contracts"
    / "supported_control_profile.fixture_approved.json"
)

# Test-local literals, restated here rather than imported so the reproduction items run against
# the unchanged Phase 21 gate before the Phase 23 module exists (override 26).
_PHASE_TWENTY_THREE_RECORD_PATH: Final[str] = (
    ".planning/phases/23-supported-control-profile-its-approval-gate/"
    "23-CHECKPOINT-PROFILE-REVIEW.md"
)
_OTHER_RECORD_PATH: Final[str] = ".planning/phases/99-throwaway/99-CHECKPOINT-OTHER.md"
_ITEM_IDS: Final[tuple[str, ...]] = ("O6", "M1", "M2", "V1", "E1", "F1", "B1")
_NON_APPROVING_SELECTIONS: Final[dict[str, str]] = {
    "O6": "Reject: it excludes",
    "M1": "R0: empty",
    "M2": "Other",
    "V1": "No profile until EMS",
    "E1": "Reject",
    "F1": "Reject",
    "B1": "Reject",
}
_APPROVING_SELECTIONS: Final[dict[str, str]] = {
    "O6": "Accept: Phase 27 owns it",
    "M1": "A non-empty rule",
    "M2": "R1: 21 controls",
    "V1": "Hayes-local 1.0.0",
    "E1": "Approve",
    "F1": "Approve",
    "B1": "Approve",
}
_EM_DASH: Final[str] = "\u2014"
_ELSEWHERE_PIN: Final[str] = "1" * 40
_APPROVED_ON: Final[str] = "2026-09-19"
# The SYNTHETIC provenance line carries the word `on` followed by `_APPROVED_ON`, so a SYNTHETIC
# record's date and a SYNTHETIC profile's `approved_on` agree by construction and every case
# built here still reaches the refusal it reached before plan 23-11 bound the date. The SYNTHETIC
# marker and the "not a developer ruling" clause are unchanged: this is not a developer ruling
# and no test in this file reads one except the two legs that run against this repository.
_PROVENANCE: Final[str] = (
    "**Provenance:** SYNTHETIC -- built in memory on " + _APPROVED_ON + " by"
    " tests/test_demo1a_profile_approval_gate.py; not a developer ruling."
)
_SYNTHETIC_CLASS: Final[str] = "EMS_REPOSITORY_EVIDENCE"
# The module's real ruling-commit pin, captured at import time, before any test can rebind it.
# `_consumable_case` rebinds `gate.PROFILE_RULING_RECORD_COMMIT` to each SYNTHETIC deployment's own
# throwaway commit; the path-and-commit leg of `::test_the_refusal_precedence_is_first_match_wins`
# needs the real value back while it runs.
_REAL_RULING_RECORD_COMMIT: Final[str] = gate.PROFILE_RULING_RECORD_COMMIT


def _synthetic_controls(control_ids: tuple[str, ...] = ("EMS-CTRL-901", "EMS-CTRL-902")) -> list:
    """SYNTHETIC controls in the Phase 23 fill: one class, `hayes.` binding ids, `UNSUPPORTED`,
    no triggers, `control_version` `1.0.0`."""
    return [
        {
            "control_id": control_id,
            "control_version": "1.0.0",
            "evidence_source_classes": [_SYNTHETIC_CLASS],
            "collector_id": "hayes.collector." + conditions.binding_slug(control_id),
            "evaluator_id": "hayes.evaluator." + conditions.binding_slug(control_id),
            "when_authority_absent": "UNSUPPORTED",
            "human_review_triggers": [],
        }
        for control_id in control_ids
    ]


def _synthetic_digests() -> dict[str, str]:
    """The M2 question's digest line for the SYNTHETIC controls, under rule R1."""
    return {"R1": conditions.profile_controls_digest(_synthetic_controls())}


def _synthetic_record(
    selections: Mapping[str, str], *, m2_digests: Mapping[str, str] | None = None
) -> str:
    """A SYNTHETIC ruling record in the pinned grammar. An item absent from `selections` carries
    `NOT YET RULED` in its ruling body."""
    lines = ["# SYNTHETIC 23-CHECKPOINT-PROFILE-REVIEW", "", _PROVENANCE, ""]
    for item in _ITEM_IDS:
        question = f"**Question as asked:** SYNTHETIC question for {item}."
        if item == "M2" and m2_digests:
            question += "".join(f" {rule} sha256:{digest}" for rule, digest in m2_digests.items())
        lines += [f"## {item} {_EM_DASH} SYNTHETIC ITEM {item}", "", question, ""]
        lines += ["### Developer Ruling", ""]
        if item in selections:
            lines += [
                f'**Option selected (verbatim):** "{selections[item]}"',
                "",
                "**Notes:** none",
                "",
                _PROVENANCE,
                "",
            ]
        else:
            lines += ["NOT YET RULED", ""]
    return "\n".join(lines)


def _synthetic_profile(commit: str, *, ems_commit: str, record_path: str) -> dict:
    """A schema-valid SYNTHETIC profile citing `record_path` at `commit`."""
    return {
        "schema_version": "1.0.0",
        "profile_kind": "DEMO1A_SUPPORTED_CONTROL_PROFILE",
        "profile_id": "PROFILE-demo1a-supported-controls",
        "profile_version": "1.0.0",
        "ems_pin": {"ems_commit": ems_commit},
        "evidence_source_classes": [_SYNTHETIC_CLASS],
        "controls": _synthetic_controls(),
        "approval": {
            "approval_kind": "DEVELOPER_RULING_RECORD",
            "approved_on": _APPROVED_ON,
            "ruling_record": {"path": record_path, "commit": commit},
        },
    }


def _committed_record_repo(
    tmp_path: Path, text: str, *, record_path: str, name: str = "throwaway"
) -> tuple[Path, str]:
    """A throwaway repository `name` carrying `text` at `record_path` in one commit that
    `refs/heads/main` points at. Every git write goes through `_throwaway_git`."""
    repo = _init_throwaway(tmp_path, name)
    commit = _commit_files_in_throwaway(
        repo, {record_path: text}, tmp_path=tmp_path, message="add SYNTHETIC ruling record"
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(
        repo, "update-ref", "-m", "commit: add SYNTHETIC ruling record", "HEAD", commit,
        tmp_path=tmp_path,
    )
    return repo, commit


def _consumable_case(
    tmp_path: Path,
    selections: Mapping[str, str],
    *,
    monkeypatch: pytest.MonkeyPatch,
    ems_commit: str = resolution.CONFIRMED_EMS_PIN,
    record_path: str = _PHASE_TWENTY_THREE_RECORD_PATH,
    controls: list | None = None,
    name: str = "throwaway",
) -> tuple[dict, Path, str]:
    """A committed SYNTHETIC record carrying `selections` and the R1 digest of the profile's
    controls (`controls`, or the SYNTHETIC two), and a profile citing it. Returns
    `(profile, repo, commit)`.

    `monkeypatch` is required, keyword-only: a SYNTHETIC deployment's ruling commit is its own
    throwaway commit, never the commit the developer's selections were recorded in, so the
    module's `PROFILE_RULING_RECORD_COMMIT` is rebound to it before the case is returned.
    Teardown is per test function, and a test using several cases takes the pin of its most
    recent one. What proves the commit check actually fires is not any case built here but the
    three items that do not come through this helper --
    `::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused`,
    `::test_the_ruling_commit_check_is_load_bearing` and the path-and-commit leg of
    `::test_the_refusal_precedence_is_first_match_wins` -- each run against this repository and
    its real committed profile."""
    digests = (
        _synthetic_digests()
        if controls is None
        else {"R1": conditions.profile_controls_digest(controls)}
    )
    text = _synthetic_record(selections, m2_digests=digests)
    repo, commit = _committed_record_repo(tmp_path, text, record_path=record_path, name=name)
    profile = _synthetic_profile(commit, ems_commit=ems_commit, record_path=record_path)
    if controls is not None:
        profile["controls"] = copy.deepcopy(controls)
    monkeypatch.setattr(gate, "PROFILE_RULING_RECORD_COMMIT", commit, raising=True)
    return profile, repo, commit


# ---------------------------------------------------------------------------------------------
# The two Phase 21 gaps, reproduced against the unchanged Phase 21 gate
# ---------------------------------------------------------------------------------------------


def test_an_all_reject_ruling_record_passes_the_phase_21_gate(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-21-18, reproduced: every item selects a non-approving option, the record is fully ruled
    for the Phase 21 gate, and a schema-valid profile citing it is consumable there."""
    profile, repo, commit = _consumable_case(
        tmp_path, _NON_APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    text = _synthetic_record(_NON_APPROVING_SELECTIONS, m2_digests=_synthetic_digests())
    assert phase21_gate.ruling_record_problems(text) == []
    assert (
        phase21_gate.profile_consumption_refusal(
            profile, repository_root=repo, reachable_from=commit
        )
        is None
    )


def test_a_profile_pinned_to_another_ems_commit_passes_the_phase_21_gate(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The Phase 21 gate has no pin check: a profile pinned elsewhere, citing a fully approving
    record, is consumable there."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, ems_commit=_ELSEWHERE_PIN
    )
    assert profile["ems_pin"]["ems_commit"] != resolution.CONFIRMED_EMS_PIN
    assert (
        phase21_gate.profile_consumption_refusal(
            profile, repository_root=repo, reachable_from=commit
        )
        is None
    )


# ---------------------------------------------------------------------------------------------
# The Phase 23 gate: pin, record path and the seven ruled items (T-23-30..T-23-32, T-23-35)
# ---------------------------------------------------------------------------------------------

_OPTION_CODE: Final[str] = "PROFILE_RULED_OPTION_NOT_APPROVING"
_PIN_CODE: Final[str] = "PROFILE_EMS_PIN_NOT_CONFIRMED"
_PATH_CODE: Final[str] = "PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE"


def _refusal(profile: dict, repo: Path, commit: str) -> str | None:
    """The Phase 23 gate's answer, reached through the module object so a rebinding is seen."""
    return gate.approved_profile_refusal(profile, repository_root=repo, reachable_from=commit)


def _with(item: str, label: str) -> dict[str, str]:
    """The fully approving selections with `item` replaced by `label`."""
    selections = dict(_APPROVING_SELECTIONS)
    selections[item] = label
    return selections


def _edit_section(text: str, item: str, old: str, new: str) -> str:
    """`text` with the first `old` inside `item`'s section replaced by `new`."""
    heading = f"## {item} {_EM_DASH} "
    start = text.index(heading)
    end = text.find("\n## ", start + len(heading))
    end = len(text) if end == -1 else end
    section = text[start:end]
    assert old in section, (item, old)
    return text[:start] + section.replace(old, new, 1) + text[end:]


def test_a_fully_approving_ruling_passes_the_phase_23_gate(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The positive leg: every item approving, pinned, citing the Phase 23 record path. The
    test-local literals are also checked against the module's own."""
    assert _ITEM_IDS == gate.RULING_ITEM_IDS
    for item, label in _APPROVING_SELECTIONS.items():
        assert label in gate.APPROVING_OPTIONS[item], (item, label)
        assert _NON_APPROVING_SELECTIONS[item] not in gate.APPROVING_OPTIONS[item], item
    assert _PHASE_TWENTY_THREE_RECORD_PATH == gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH

    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    assert _refusal(profile, repo, commit) is None
    assert (
        gate.require_approved_profile(profile, repository_root=repo, reachable_from=commit)
        is profile
    )


def test_an_all_reject_ruling_record_is_refused_by_the_phase_23_gate(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-30: the reproduced gap, closed."""
    profile, repo, commit = _consumable_case(
        tmp_path, _NON_APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    assert (
        phase21_gate.profile_consumption_refusal(
            profile, repository_root=repo, reachable_from=commit
        )
        is None
    )
    assert _refusal(profile, repo, commit) == _OPTION_CODE
    with pytest.raises(gate.ProfileApprovalRefusedError) as excinfo:
        gate.require_approved_profile(profile, repository_root=repo, reachable_from=commit)
    assert excinfo.value.code == _OPTION_CODE


@pytest.mark.parametrize("item", ["O6", "M1", "M2", "V1", "E1", "F1", "B1"])
def test_a_non_approving_option_on_any_ruled_item_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, item: str
) -> None:
    """T-23-30, T-23-35 (D23-16 as revised): one non-approving item, the rest approving, is
    refused; M2's case is the free-text `Other`."""
    profile, repo, commit = _consumable_case(
        tmp_path, _with(item, _NON_APPROVING_SELECTIONS[item]), monkeypatch=monkeypatch
    )
    assert (
        phase21_gate.profile_consumption_refusal(
            profile, repository_root=repo, reachable_from=commit
        )
        is None
    )
    assert _refusal(profile, repo, commit) == _OPTION_CODE


def test_the_option_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Override 30: the real answer first, then `_option_approving` neutralised in the real
    module, and the refusal disappears."""
    profile, repo, commit = _consumable_case(
        tmp_path, _with("E1", "Reject"), monkeypatch=monkeypatch
    )
    assert _refusal(profile, repo, commit) == _OPTION_CODE
    monkeypatch.setattr(gate, "_option_approving", lambda _item, _label: True, raising=True)
    assert _refusal(profile, repo, commit) is None


def test_a_profile_pinned_to_another_ems_commit_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-31: the reproduced pin gap, closed."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, ems_commit=_ELSEWHERE_PIN
    )
    assert _refusal(profile, repo, commit) == _PIN_CODE


def test_the_pin_check_is_load_bearing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30: `_pin_confirmed` neutralised, and the pin refusal disappears."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, ems_commit=_ELSEWHERE_PIN
    )
    assert _refusal(profile, repo, commit) == _PIN_CODE
    monkeypatch.setattr(gate, "_pin_confirmed", lambda *_args: True, raising=True)
    assert _refusal(profile, repo, commit) is None


def test_a_profile_citing_another_ruling_record_path_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-32: a fully approving record at another `.planning/` path passes the Phase 21 gate and
    is refused here."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, record_path=_OTHER_RECORD_PATH
    )
    assert (
        phase21_gate.profile_consumption_refusal(
            profile, repository_root=repo, reachable_from=commit
        )
        is None
    )
    assert _refusal(profile, repo, commit) == _PATH_CODE


def test_the_record_path_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Override 30: `_record_path_is_phase_twenty_three` neutralised, and the path refusal
    disappears."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, record_path=_OTHER_RECORD_PATH
    )
    assert _refusal(profile, repo, commit) == _PATH_CODE
    monkeypatch.setattr(
        gate, "_record_path_is_phase_twenty_three", lambda *_args: True, raising=True
    )
    assert _refusal(profile, repo, commit) is None


def test_the_ruled_option_parser_reads_exactly_the_verbatim_selection() -> None:
    """T-23-35: labels read verbatim; an unruled item, two selection lines, a trailing space
    outside the quotes and a duplicated heading each read `None`; CRLF reads the same as LF."""
    approving = _synthetic_record(_APPROVING_SELECTIONS)
    assert gate.ruled_options(approving) == _APPROVING_SELECTIONS
    assert gate.ruled_options(approving.replace("\n", "\r\n")) == _APPROVING_SELECTIONS
    assert gate.ruled_options(_synthetic_record(_with("M2", "R2P: 15 controls")))["M2"] == (
        "R2P: 15 controls"
    )
    assert gate.ruled_options(_synthetic_record(_NON_APPROVING_SELECTIONS)) == (
        _NON_APPROVING_SELECTIONS
    )

    partial = {item: label for item, label in _APPROVING_SELECTIONS.items() if item != "F1"}
    assert gate.ruled_options(_synthetic_record(partial)) == {**partial, "F1": None}

    selection = '**Option selected (verbatim):** "Approve"'
    doubled = _edit_section(approving, "E1", selection, selection + "\n" + selection)
    assert gate.ruled_options(doubled) == {**_APPROVING_SELECTIONS, "E1": None}

    trailing = _edit_section(approving, "E1", selection, selection + " ")
    assert gate.ruled_options(trailing) == {**_APPROVING_SELECTIONS, "E1": None}

    duplicated = approving + (
        f"\n## E1 {_EM_DASH} SYNTHETIC ITEM E1\n\n### Developer Ruling\n\n{selection}\n"
    )
    assert gate.ruled_options(duplicated) == {**_APPROVING_SELECTIONS, "E1": None}

    assert gate.ruled_options("") == dict.fromkeys(_ITEM_IDS)


def test_a_fixture_marked_profile_is_refused_by_the_phase_23_gate() -> None:
    """T-23-36, D23-19: the committed fixture-marked profile is refused with the Phase 21 code,
    unchanged, before any Phase 23 check or git call."""
    fixture = conditions.load_json_strictly(FIXTURE_PATH.read_bytes())
    assert (
        gate.approved_profile_refusal(
            fixture, repository_root=REPO_ROOT, reachable_from=_ELSEWHERE_PIN
        )
        == "PROFILE_APPROVAL_IS_FIXTURE_MARKER"
    )


# ---------------------------------------------------------------------------------------------
# Digest, version fill and source classes (T-23-33, T-23-34); precedence, branch, projection,
# capability gates, C2 blob pins and the loader (T-23-37, T-23-38)
# ---------------------------------------------------------------------------------------------

_DIGEST_CODE: Final[str] = "PROFILE_CONTROLS_DIGEST_NOT_AS_RULED"
_VERSION_CODE: Final[str] = "PROFILE_VERSION_FILL_NOT_AS_RULED"
_CLASSES_CODE: Final[str] = "PROFILE_SOURCE_CLASSES_NOT_AS_RULED"
_UNUSED_VOCABULARY_CLASS: Final[str] = "EMS_SERVICE_EVIDENCE"
_OUT_OF_VOCABULARY_CLASS: Final[str] = "HAYES_LOCAL_EVIDENCE"
_CANDIDATE_PATH: Final[Path] = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_PROFILE_CANDIDATE.json"

# The C2-approved contract files and their git blob ids (D23-17; 23-04-PLAN.md's literals).
_C2_BLOB_IDS: Final[dict[str, str]] = {
    "schemas/demo1a_supported_control_profile.schema.json": (
        "645b68a7bd7a1bec0f0e3628330494c998c0a95d"
    ),
    "schemas/demo1a_contract_defs.schema.json": "7797a652217444611e2de46cb4ceaff2c74a5daa",
    "src/hayes_verify/demo1a_profile_consumption_gate.py": (
        "b8789686b4d3673af57be1e93d0b3feb702a679a"
    ),
}
_OUTCOME_TOKENS: Final[frozenset[str]] = frozenset(
    {"PASS", "FAIL", "UNSUPPORTED", "HUMAN_REVIEW_REQUIRED", "AUTHORITY_GAP", "NOT_APPLICABLE"}
)


def _altered(profile: dict, change: Callable[[dict], None]) -> dict:
    """A deep copy of `profile` with `change` applied to it."""
    document = copy.deepcopy(profile)
    change(document)
    return document


def _set_evaluator(document: dict) -> None:
    document["controls"][0]["evaluator_id"] = "hayes.evaluator.ems_ctrl_999"


def _drop_control(document: dict) -> None:
    document["controls"] = document["controls"][:1]


def _add_control(document: dict) -> None:
    document["controls"] = document["controls"] + _synthetic_controls(("EMS-CTRL-903",))


def _bump_profile_version(document: dict) -> None:
    document["profile_version"] = "2.0.0"


def _bump_control_version(document: dict) -> None:
    document["controls"][1]["control_version"] = "1.0.1"


def _add_unused_class(document: dict) -> None:
    document["evidence_source_classes"] = [_SYNTHETIC_CLASS, _UNUSED_VOCABULARY_CLASS]


def _classed_controls(classes: tuple[str, str]) -> list:
    """The SYNTHETIC controls with control 901 and 902 carrying `classes[0]` and `classes[1]`."""
    controls = _synthetic_controls()
    for control, token in zip(controls, classes, strict=True):
        control["evidence_source_classes"] = [token]
    return controls


def test_a_profile_whose_controls_differ_from_the_ruled_digest_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-33: a control altered, dropped or added after the ruling is refused; each still
    passes the Phase 21 gate."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    assert _refusal(profile, repo, commit) is None
    for change in (_set_evaluator, _drop_control, _add_control):
        document = _altered(profile, change)
        assert (
            phase21_gate.profile_consumption_refusal(
                document, repository_root=repo, reachable_from=commit
            )
            is None
        ), change.__name__
        assert _refusal(document, repo, commit) == _DIGEST_CODE, change.__name__


def test_the_digest_check_is_load_bearing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30: `_digest_as_ruled` neutralised, and the digest refusal disappears."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    document = _altered(profile, _set_evaluator)
    assert _refusal(document, repo, commit) == _DIGEST_CODE
    monkeypatch.setattr(gate, "_digest_as_ruled", lambda *_args: True, raising=True)
    assert _refusal(document, repo, commit) is None


def test_a_question_without_the_selected_rule_digest_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-33: M2 selects R1; a question carrying only R2's digest, R1's digest twice, or no
    digest at all is refused, and `ruled_rule_digests` reads each case exactly.

    This item builds its SYNTHETIC deployments directly rather than through `_consumable_case`,
    because each case needs its own record text, so it rebinds the module's ruling-commit pin
    itself, once per case, for the reason given in `_consumable_case`'s own docstring."""
    digest = _synthetic_digests()["R1"]
    cases = {
        "other_rule": ({"R2": digest}, {"R2": digest}),
        "twice": (None, {}),
        "absent": ({}, {}),
    }
    for name, (m2_digests, expected) in cases.items():
        text = _synthetic_record(_APPROVING_SELECTIONS, m2_digests=m2_digests)
        if name == "twice":
            text = text.replace(
                "SYNTHETIC question for M2.",
                f"SYNTHETIC question for M2. R1 sha256:{digest} R1 sha256:{digest}",
            )
        assert gate.ruled_rule_digests(text) == expected, name
        repo, commit = _committed_record_repo(
            tmp_path, text, record_path=_PHASE_TWENTY_THREE_RECORD_PATH, name=name
        )
        profile = _synthetic_profile(
            commit,
            ems_commit=resolution.CONFIRMED_EMS_PIN,
            record_path=_PHASE_TWENTY_THREE_RECORD_PATH,
        )
        monkeypatch.setattr(gate, "PROFILE_RULING_RECORD_COMMIT", commit, raising=True)
        assert _refusal(profile, repo, commit) == _DIGEST_CODE, name

    carried = _synthetic_record(_APPROVING_SELECTIONS, m2_digests={"R1": digest, "R2P": "a" * 64})
    assert gate.ruled_rule_digests(carried) == {"R1": digest, "R2P": "a" * 64}


def test_a_control_or_profile_version_other_than_the_ruled_fill_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-34 (D23-11): a `control_version` or `profile_version` other than `1.0.0` is refused.
    The digest excludes `control_version`, so the digest check does not see either change."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    for change in (_bump_control_version, _bump_profile_version):
        document = _altered(profile, change)
        assert _refusal(document, repo, commit) == _VERSION_CODE, change.__name__


def test_the_version_fill_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Override 30: `_version_fill_as_ruled` neutralised, and the fill refusal disappears."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    document = _altered(profile, _bump_profile_version)
    assert _refusal(document, repo, commit) == _VERSION_CODE
    monkeypatch.setattr(gate, "_version_fill_as_ruled", lambda *_args: True, raising=True)
    assert _refusal(document, repo, commit) is None


def test_root_source_classes_other_than_the_ruled_projection_are_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-34 (D23-12): root classes carrying an unused vocabulary token, a used token outside
    the six-token vocabulary, or the used tokens out of sorted order, are refused. The controls
    and the ruled digest agree in every case, so only the class check can refuse."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    assert _refusal(_altered(profile, _add_unused_class), repo, commit) == _CLASSES_CODE

    outside = _classed_controls((_OUT_OF_VOCABULARY_CLASS, _OUT_OF_VOCABULARY_CLASS))
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, controls=outside, name="outside"
    )
    profile["evidence_source_classes"] = [_OUT_OF_VOCABULARY_CLASS]
    assert (
        phase21_gate.profile_consumption_refusal(
            profile, repository_root=repo, reachable_from=commit
        )
        is None
    )
    assert _refusal(profile, repo, commit) == _CLASSES_CODE

    two = _classed_controls((_SYNTHETIC_CLASS, "EMS_PLATFORM_EVIDENCE"))
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, controls=two, name="order"
    )
    profile["evidence_source_classes"] = ["EMS_PLATFORM_EVIDENCE", _SYNTHETIC_CLASS]
    assert _refusal(profile, repo, commit) is None
    profile["evidence_source_classes"] = [_SYNTHETIC_CLASS, "EMS_PLATFORM_EVIDENCE"]
    assert _refusal(profile, repo, commit) == _CLASSES_CODE


def test_the_source_class_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Override 30: `_source_classes_as_ruled` neutralised, and the class refusal disappears."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch
    )
    document = _altered(profile, _add_unused_class)
    assert _refusal(document, repo, commit) == _CLASSES_CODE
    monkeypatch.setattr(gate, "_source_classes_as_ruled", lambda *_args: True, raising=True)
    assert _refusal(document, repo, commit) is None


def test_the_refusal_precedence_is_first_match_wins(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-23-38: the declared eleven in order; a profile wrong in two ways reports the earlier
    code, and any Phase 21 code comes before every Phase 23 code.

    The literal tuple below is deliberately literal: it is the human-readable statement of the
    order, written out so a reader sees it without running anything, and it must never become a
    tautology over whatever the module happens to declare."""
    assert gate.APPROVAL_GATE_REFUSAL_CODES == (
        "PROFILE_DOCUMENT_ABSENT",
        "PROFILE_DOCUMENT_UNREADABLE",
        "PROFILE_EMS_PIN_NOT_CONFIRMED",
        "PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE",
        "PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT",
        "PROFILE_ID_NOT_AS_RULED",
        "PROFILE_RULED_OPTION_NOT_APPROVING",
        "PROFILE_APPROVED_ON_NOT_AS_RULED",
        "PROFILE_CONTROLS_DIGEST_NOT_AS_RULED",
        "PROFILE_VERSION_FILL_NOT_AS_RULED",
        "PROFILE_SOURCE_CLASSES_NOT_AS_RULED",
    )
    assert not set(gate.APPROVAL_GATE_REFUSAL_CODES) & set(phase21_gate.REFUSAL_CODES)

    profile, repo, commit = _consumable_case(
        tmp_path,
        _APPROVING_SELECTIONS,
        monkeypatch=monkeypatch,
        ems_commit=_ELSEWHERE_PIN,
        record_path=_OTHER_RECORD_PATH,
    )
    assert _refusal(profile, repo, commit) == _PIN_CODE
    unschema = _altered(profile, lambda document: document.update({"approved_by": "someone"}))
    assert _refusal(unschema, repo, commit) == "PROFILE_SCHEMA_INVALID"

    profile, repo, commit = _consumable_case(
        tmp_path,
        _with("E1", "Reject"),
        monkeypatch=monkeypatch,
        record_path=_OTHER_RECORD_PATH,
        name="path_option",
    )
    assert _refusal(profile, repo, commit) == _PATH_CODE

    # Wrong in both the record path and the cited commit: the path code, which comes first. The
    # pin is put back to the module's real value, which `_consumable_case` has just rebound to the
    # throwaway commit above, so the commit check is genuinely armed for this leg.
    monkeypatch.setattr(
        gate, "PROFILE_RULING_RECORD_COMMIT", _REAL_RULING_RECORD_COMMIT, raising=True
    )
    assert commit != gate.PROFILE_RULING_RECORD_COMMIT
    # The chain predicates take `(profile, text)` since plan 23-11 Task 2; this one ignores
    # the text, and the leg is about the commit, so the empty string is the honest argument.
    assert not gate._record_commit_is_the_ruled_commit(profile, "")
    assert _refusal(profile, repo, commit) == _PATH_CODE

    profile, repo, commit = _consumable_case(
        tmp_path, _with("E1", "Reject"), monkeypatch=monkeypatch, name="option"
    )
    assert _refusal(_altered(profile, _set_evaluator), repo, commit) == _OPTION_CODE

    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, monkeypatch=monkeypatch, name="later"
    )

    def _digest_and_version(document: dict) -> None:
        _set_evaluator(document)
        _bump_profile_version(document)

    def _version_and_classes(document: dict) -> None:
        _bump_profile_version(document)
        _add_unused_class(document)

    assert _refusal(_altered(profile, _digest_and_version), repo, commit) == _DIGEST_CODE
    assert _refusal(_altered(profile, _version_and_classes), repo, commit) == _VERSION_CODE


def test_profile_branch_is_mechanical() -> None:
    """D23-09: the branch follows from the record's text alone."""
    digests = _synthetic_digests()
    approving = _synthetic_record(_APPROVING_SELECTIONS, m2_digests=digests)
    assert gate.profile_branch(approving) == "PROFILE_APPROVED"
    for item, label in (("M1", "R0: empty"), ("M1", "R4: empty"), ("O6", "Reject: it excludes")):
        record = _synthetic_record(_with(item, label), m2_digests=digests)
        assert gate.profile_branch(record) == "CANDIDATE_EMPTY", (item, label)
    assert gate.profile_branch(_synthetic_record(_NON_APPROVING_SELECTIONS)) == "CANDIDATE_EMPTY"
    assert gate.profile_branch(_synthetic_record(_with("E1", "Reject"))) == "PROFILE_NOT_APPROVED"
    assert gate.profile_branch(_synthetic_record(_with("M2", "Other"))) == "PROFILE_NOT_APPROVED"
    unruled = {item: label for item, label in _APPROVING_SELECTIONS.items() if item != "F1"}
    assert gate.profile_branch(_synthetic_record(unruled)) == "PROFILE_NOT_APPROVED"
    stray = approving + "\n## SYNTHETIC EXTRA\n\n### Developer Ruling\n\nNOT YET RULED\n"
    assert gate.ruled_options(stray) == _APPROVING_SELECTIONS
    assert gate.profile_branch(stray) == "PROFILE_NOT_APPROVED"


def test_the_approved_profile_projection_is_schema_valid_and_digest_equal() -> None:
    """D23-09, D23-10, T-23-38: each non-empty rule of the committed candidate projects to a
    schema- and semantically valid profile whose controls digest equals the candidate's; R0, R4,
    an unknown rule and a record that is not a candidate raise rather than pad."""
    candidate = conditions.load_json_strictly(_CANDIDATE_PATH.read_bytes())
    for rule in ("R1", "R2", "R2P", "R3"):
        entry = candidate["rules"][rule]
        profile = gate.approved_profile_from_candidate(
            candidate, rule=rule, ruling_record_commit=_ELSEWHERE_PIN, approved_on=_APPROVED_ON
        )
        assert contracts.supported_control_profile_problems(profile) == [], rule
        assert conditions.profile_controls_digest(profile["controls"]) == entry["controls_sha256"]
        assert len(profile["controls"]) == entry["member_count"], rule
        assert profile["profile_id"] == gate.PROFILE_ID
        assert profile["profile_version"] == gate.HAYES_PROFILE_LOCAL_VERSION == "1.0.0"
        assert {c["control_version"] for c in profile["controls"]} == {"1.0.0"}
        assert profile["ems_pin"] == {"ems_commit": resolution.CONFIRMED_EMS_PIN}
        assert profile["evidence_source_classes"] == entry["evidence_source_classes"]
        assert profile["approval"] == {
            "approval_kind": "DEVELOPER_RULING_RECORD",
            "approved_on": _APPROVED_ON,
            "ruling_record": {
                "path": gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH,
                "commit": _ELSEWHERE_PIN,
            },
        }
        assert gate._version_fill_as_ruled(profile, ""), rule
        assert gate._source_classes_as_ruled(profile, ""), rule

    for rule in ("R0", "R4", "R9"):
        with pytest.raises(gate.ProfileApprovalPreconditionError):
            gate.approved_profile_from_candidate(
                candidate, rule=rule, ruling_record_commit=_ELSEWHERE_PIN, approved_on=_APPROVED_ON
            )
    not_a_candidate = {**candidate, "record_kind": "DEMO1A_PROFILE_CONDITION_MAP"}
    with pytest.raises(gate.ProfileApprovalPreconditionError):
        gate.approved_profile_from_candidate(
            not_a_candidate,
            rule="R1",
            ruling_record_commit=_ELSEWHERE_PIN,
            approved_on=_APPROVED_ON,
        )


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """T-23-38: every control in `CAPABILITY_CONTROL_GATES` is a real attribute of the gate module
    and every gate a real top-level `def` in this file, found with `ast`; a planted pair whose
    gate does not exist is reported by the same computation."""
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    def _missing(pairs: tuple[tuple[str, str], ...]) -> list[tuple[str, str]]:
        return [
            (control, name)
            for control, name in pairs
            if not (hasattr(gate, control) and name in defined)
        ]

    assert len(gate.CAPABILITY_CONTROL_GATES) == 16
    assert _missing(gate.CAPABILITY_CONTROL_GATES) == []
    planted = (("ruled_options", "test_a_planted_gate_that_does_not_exist_in_this_file"),)
    assert _missing(planted) == list(planted)


def test_the_c2_approved_contract_files_are_byte_unchanged() -> None:
    """T-23-37, D23-17: the three C2-approved files carry their pinned blob ids at HEAD, read
    through the four-verb reader, and in the working tree, computed in process."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    for path, pinned in _C2_BLOB_IDS.items():
        assert blobs[path][1] == pinned, (path, blobs[path])
        data = (REPO_ROOT / path).read_bytes()
        working = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
        assert working == pinned, (path, working)


def _literal_offences(source: str) -> list[str]:
    """Every string constant in `source` equal to an outcome token or a resolver code."""
    forbidden = _OUTCOME_TOKENS | set(resolution.RESOLUTION_CODES)
    return sorted(
        node.value
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and node.value in forbidden
    )


def test_the_gate_module_carries_no_outcome_or_resolver_code_literal() -> None:
    """The gate decides consumability only: no outcome token and no resolver code is a string
    literal in it (AST). A planted source carrying two is reported by the same scan."""
    assert _literal_offences(Path(gate.__file__).read_text(encoding="utf-8")) == []
    planted = "A = '" + "UNSUPPORTED" + "'\nB = '" + resolution.RESOLUTION_CODES[0] + "'\n"
    assert _literal_offences(planted) == sorted(["UNSUPPORTED", resolution.RESOLUTION_CODES[0]])


def test_load_approved_profile_refuses_an_absent_or_non_strict_document(tmp_path: Path) -> None:
    """The loader: absent, a repeated member, a non-standard constant and non-UTF-8 bytes each
    refuse with a document code; a readable document goes through the gate."""
    root = tmp_path / "root"
    root.mkdir()
    with pytest.raises(gate.ProfileApprovalRefusedError) as excinfo:
        gate.load_approved_profile(repository_root=root, reachable_from=_ELSEWHERE_PIN)
    assert excinfo.value.code == "PROFILE_DOCUMENT_ABSENT"

    target = root / gate.APPROVED_PROFILE_PATH
    target.parent.mkdir(parents=True)
    for raw in (b'{"approval": 1, "approval": 2}', b'{"approval": NaN}', b'{"a": "\xff"}'):
        target.write_bytes(raw)
        with pytest.raises(gate.ProfileApprovalRefusedError) as excinfo:
            gate.load_approved_profile(repository_root=root, reachable_from=_ELSEWHERE_PIN)
        assert excinfo.value.code == "PROFILE_DOCUMENT_UNREADABLE", raw

    target.write_bytes(FIXTURE_PATH.read_bytes())
    with pytest.raises(gate.ProfileApprovalRefusedError) as excinfo:
        gate.load_approved_profile(repository_root=root, reachable_from=_ELSEWHERE_PIN)
    assert excinfo.value.code == "PROFILE_APPROVAL_IS_FIXTURE_MARKER"


# ---------------------------------------------------------------------------------------------
# 23-05: the authority-absent fallback (PROFILE-04, D23-14, D23-22; T-23-40..T-23-42) and the
# approved-profile state (D23-19; T-23-44)
# ---------------------------------------------------------------------------------------------

_FIXTURE_FALLBACKS: Final[dict[str, str]] = {
    "EMS-CTRL-901": "UNSUPPORTED",
    "EMS-CTRL-902": "HUMAN_REVIEW_REQUIRED",
    "EMS-CTRL-903": "UNSUPPORTED",
    "EMS-CTRL-904": "HUMAN_REVIEW_REQUIRED",
    "EMS-CTRL-905": "UNSUPPORTED",
    "EMS-CTRL-906": "HUMAN_REVIEW_REQUIRED",
}
_UNKNOWN_REASON: Final[str] = "SYNTHETIC_UNKNOWN_REASON"
_OUT_OF_SUBSET_VALUE: Final[str] = "PASS"


def _fallback_controls() -> list[dict]:
    """The R3 candidate controls of the committed candidate (a superset of R1, R2 and R2P), read
    strictly, then the fixture profile's six controls."""
    candidate = conditions.load_json_strictly(_CANDIDATE_PATH.read_bytes())
    fixture = conditions.load_json_strictly(FIXTURE_PATH.read_bytes())
    r3_ids = {control["control_id"] for control in candidate["rules"]["R3"]["controls"]}
    for rule in ("R1", "R2", "R2P"):
        rule_ids = {control["control_id"] for control in candidate["rules"][rule]["controls"]}
        assert rule_ids <= r3_ids, rule
    return list(candidate["rules"]["R3"]["controls"]) + list(fixture["controls"])


def _control_with(value: object) -> dict:
    """A SYNTHETIC profiled control whose `when_authority_absent` is `value`."""
    control = _synthetic_controls(("EMS-CTRL-901",))[0]
    control["when_authority_absent"] = value
    return control


def _approved_profile_state_problems(root: Path) -> list[str]:
    """What is wrong with the approved-profile state under `root`: nothing when no profile is at
    `APPROVED_PROFILE_PATH`; otherwise a problem unless the profile, read strictly, is a
    `DEVELOPER_RULING_RECORD` citing the Phase 23 record, and that record exists under `root` and
    derives `PROFILE_APPROVED`."""
    path = root / gate.APPROVED_PROFILE_PATH
    if not path.exists():
        return []
    try:
        profile = conditions.load_json_strictly(path.read_bytes())
    except (OSError, ValueError, RecursionError) as exc:
        return [f"profile unreadable: {type(exc).__name__}"]
    approval = profile.get("approval") if isinstance(profile, dict) else None
    approval = approval if isinstance(approval, dict) else {}
    problems: list[str] = []
    if approval.get("approval_kind") != "DEVELOPER_RULING_RECORD":
        problems.append(f"approval_kind {approval.get('approval_kind')!r}")
    record = approval.get("ruling_record")
    record_path = record.get("path") if isinstance(record, dict) else None
    if record_path != gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH:
        problems.append(f"ruling_record.path {record_path!r}")
        return problems
    record_file = root / record_path
    if not record_file.is_file():
        problems.append("the Phase 23 ruling record is absent")
        return problems
    branch = gate.profile_branch(record_file.read_text(encoding="utf-8"))
    if branch != gate.PROFILE_APPROVED:
        problems.append(f"the Phase 23 ruling record derives {branch}")
    return problems


def test_the_fallback_never_returns_pass_fail_or_not_applicable_for_any_control_and_reason(
) -> None:
    """PROFILE-04, T-23-40: for every candidate control of R3 and the fixture's six, and every
    authority-absent reason, the fallback returns the control's own `when_authority_absent`, never
    an outcome outside the C2 subset. 72 x 14 = 1008 evaluations: 966 and 42."""
    controls = _fallback_controls()
    assert len(controls) == 72
    fixture_values = {
        control["control_id"]: control["when_authority_absent"] for control in controls[66:]
    }
    assert fixture_values == _FIXTURE_FALLBACKS
    subset = set(gate.UNRESOLVED_FALLBACK_OUTCOMES)
    forbidden = set(contracts.CONTROL_OUTCOMES) - subset
    assert {"PASS", "FAIL", "NOT_APPLICABLE", "AUTHORITY_GAP"} == forbidden
    assert len(gate.AUTHORITY_ABSENT_REASONS) == 14

    tally: Counter[str] = Counter()
    for control in controls:
        for reason in gate.AUTHORITY_ABSENT_REASONS:
            outcome = gate.outcome_when_authority_absent(control, reason)
            assert outcome == control["when_authority_absent"], (control["control_id"], reason)
            assert outcome in subset and outcome not in forbidden, (control["control_id"], reason)
            tally[outcome] += 1
    assert sum(tally.values()) == 1008
    assert tally == {"UNSUPPORTED": 966, "HUMAN_REVIEW_REQUIRED": 42}


def test_an_authority_present_case_takes_a_different_branch(tmp_path: Path) -> None:
    """T-23-41: the real resolver over a D22-08 throwaway repository reaches both resolving codes,
    and the fallback returns `None` for each; the same control under the resolver's unresolved
    code returns its own fallback. The function is not constant."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    classifications = {
        resolution.RESOLVED_NOT_APPLICABLE: dict(_SYN_WHEN),
        resolution.RESOLVED_APPLICABLE: {
            **_SYN_WHEN,
            "production": resolution.CLASSIFICATION_KNOWN_TRUE,
        },
        resolution.TARGET_CLASSIFICATION_UNKNOWN: {
            **_SYN_WHEN,
            "production": resolution.CLASSIFICATION_UNKNOWN,
        },
    }
    control = _control_with("HUMAN_REVIEW_REQUIRED")
    for expected_code, classification in classifications.items():
        record = resolution.resolve_control_applicability(
            _SYN_CONTROL_ID,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=classification,
        )
        assert record["code"] == expected_code
        got = gate.outcome_when_authority_absent(control, record["code"])
        if expected_code in gate.AUTHORITY_PRESENT_REASONS:
            assert got is None, expected_code
        else:
            assert got == "HUMAN_REVIEW_REQUIRED", expected_code
    assert set(gate.AUTHORITY_PRESENT_REASONS) == {
        resolution.RESOLVED_NOT_APPLICABLE,
        resolution.RESOLVED_APPLICABLE,
    }


def test_an_unknown_reason_or_an_out_of_subset_value_raises() -> None:
    """T-23-40 (D23-14): an unknown reason raises; a control carrying any outcome outside the
    subset, or no `when_authority_absent` at all, raises rather than being defaulted."""
    control = _control_with("UNSUPPORTED")
    with pytest.raises(gate.AuthorityReasonUnknownError):
        gate.outcome_when_authority_absent(control, _UNKNOWN_REASON)
    forbidden = sorted(set(contracts.CONTROL_OUTCOMES) - set(gate.UNRESOLVED_FALLBACK_OUTCOMES))
    for value in forbidden:
        for reason in (gate.AUTHORITY_ABSENT_REASONS[0], gate.AUTHORITY_PRESENT_REASONS[0]):
            with pytest.raises(gate.ProfileApprovalPreconditionError):
                gate.outcome_when_authority_absent(_control_with(value), reason)
    missing = _control_with("UNSUPPORTED")
    del missing["when_authority_absent"]
    with pytest.raises(gate.ProfileApprovalPreconditionError):
        gate.outcome_when_authority_absent(missing, gate.AUTHORITY_ABSENT_REASONS[0])


def test_the_fallback_subset_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30: the real fallback raises for a control carrying `PASS`; with
    `_fallback_value_allowed` neutralised in the real module, it returns `PASS`."""
    control = _control_with(_OUT_OF_SUBSET_VALUE)
    reason = gate.AUTHORITY_ABSENT_REASONS[0]
    with pytest.raises(gate.ProfileApprovalPreconditionError):
        gate.outcome_when_authority_absent(control, reason)
    monkeypatch.setattr(gate, "_fallback_value_allowed", lambda _value: True, raising=True)
    assert gate.outcome_when_authority_absent(control, reason) == _OUT_OF_SUBSET_VALUE


def test_the_fallback_reasons_and_outcomes_are_derived_not_retyped() -> None:
    """T-23-42: the fourteen reasons are the resolver's `RESOLUTION_CODES` less the two resolving
    codes, in its order; the outcome subset is the C2 defs schema's own enum; neither is a literal
    in the gate module; the fallback and the reasons are declared capability controls."""
    present = (resolution.RESOLVED_NOT_APPLICABLE, resolution.RESOLVED_APPLICABLE)
    assert gate.AUTHORITY_PRESENT_REASONS == present
    assert gate.AUTHORITY_ABSENT_REASONS == tuple(
        code for code in resolution.RESOLUTION_CODES if code not in present
    )
    assert len(gate.AUTHORITY_ABSENT_REASONS) == 14
    defs = contracts.load_schema(contracts.CONTRACT_DEFS_SCHEMA_NAME)
    parts = defs["$defs"]["unresolved_fallback_outcome"]["allOf"]
    (enum,) = [part["enum"] for part in parts if "enum" in part]
    assert gate.UNRESOLVED_FALLBACK_OUTCOMES == tuple(enum)
    assert set(gate.UNRESOLVED_FALLBACK_OUTCOMES) < set(contracts.CONTROL_OUTCOMES)
    assert _literal_offences(Path(gate.__file__).read_text(encoding="utf-8")) == []
    pairs = set(gate.CAPABILITY_CONTROL_GATES)
    assert ("outcome_when_authority_absent", "test_the_fallback_subset_check_is_load_bearing") in (
        pairs
    )
    assert (
        "AUTHORITY_ABSENT_REASONS",
        "test_the_fallback_reasons_and_outcomes_are_derived_not_retyped",
    ) in pairs


def test_no_approved_profile_exists_unless_the_phase_23_record_approves_it() -> None:
    """D23-19, T-23-44: the approved-profile state in this repository has no problem; while the
    Phase 23 record does not derive `PROFILE_APPROVED`, no file is at `APPROVED_PROFILE_PATH`;
    once one is, the Phase 23 gate consumes it at HEAD."""
    assert _approved_profile_state_problems(REPO_ROOT) == []
    profile_path = REPO_ROOT / gate.APPROVED_PROFILE_PATH
    record_path = REPO_ROOT / gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH
    approved = record_path.is_file() and (
        gate.profile_branch(record_path.read_text(encoding="utf-8")) == gate.PROFILE_APPROVED
    )
    if not approved:
        assert not profile_path.exists()
        return
    if profile_path.exists():
        loaded = gate.load_approved_profile(
            repository_root=REPO_ROOT,
            reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
        )
        assert loaded == conditions.load_json_strictly(profile_path.read_bytes())


def test_an_approved_profile_if_present_is_the_projection_of_the_ruled_candidate() -> None:
    """D23-19, T-23-44: before the ruling the profile is absent and nothing is approved (the
    loader refuses with `PROFILE_DOCUMENT_ABSENT`); once written, it equals the projection of the
    committed candidate under the rule the Phase 23 record's M2 selected."""
    profile_path = REPO_ROOT / gate.APPROVED_PROFILE_PATH
    if not profile_path.exists():
        with pytest.raises(gate.ProfileApprovalRefusedError) as excinfo:
            gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=_ELSEWHERE_PIN)
        assert excinfo.value.code == "PROFILE_DOCUMENT_ABSENT"
        return
    profile = conditions.load_json_strictly(profile_path.read_bytes())
    text = (REPO_ROOT / gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH).read_text(encoding="utf-8")
    assert gate.profile_branch(text) == gate.PROFILE_APPROVED
    rule = gate.RULE_BY_M2_OPTION[gate.ruled_options(text)["M2"]]
    candidate = conditions.load_json_strictly(_CANDIDATE_PATH.read_bytes())
    expected = gate.approved_profile_from_candidate(
        candidate,
        rule=rule,
        ruling_record_commit=profile["approval"]["ruling_record"]["commit"],
        approved_on=profile["approval"]["approved_on"],
    )
    assert profile == expected


def test_the_approved_profile_state_check_fires_on_a_planted_profile(tmp_path: Path) -> None:
    """T-23-44: under `tmp_path` only, a fixture-marked profile at the approved path, and a
    developer-ruling profile beside a SYNTHETIC record whose M1 selects `R0: empty`, are each
    reported; the same profile beside a SYNTHETIC approving record, and an empty root, are not."""
    profile = _synthetic_profile(
        _ELSEWHERE_PIN,
        ems_commit=resolution.CONFIRMED_EMS_PIN,
        record_path=_PHASE_TWENTY_THREE_RECORD_PATH,
    )
    cases = {
        "fixture": (FIXTURE_PATH.read_bytes(), None),
        "empty_rule": (
            _json_bytes(profile),
            _synthetic_record(_with("M1", "R0: empty"), m2_digests=_synthetic_digests()),
        ),
        "approving": (
            _json_bytes(profile),
            _synthetic_record(_APPROVING_SELECTIONS, m2_digests=_synthetic_digests()),
        ),
    }
    found: dict[str, list[str]] = {}
    for name, (profile_bytes, record_text) in cases.items():
        root = tmp_path / name
        target = root / gate.APPROVED_PROFILE_PATH
        target.parent.mkdir(parents=True)
        target.write_bytes(profile_bytes)
        if record_text is not None:
            record_file = root / _PHASE_TWENTY_THREE_RECORD_PATH
            record_file.parent.mkdir(parents=True)
            record_file.write_text(record_text, encoding="utf-8")
        found[name] = _approved_profile_state_problems(root)
    assert found["fixture"], found
    assert found["empty_rule"] == ["the Phase 23 ruling record derives CANDIDATE_EMPTY"]
    assert found["approving"] == []
    empty_root = tmp_path / "empty_root"
    empty_root.mkdir()
    assert _approved_profile_state_problems(empty_root) == []


def _json_bytes(document: dict) -> bytes:
    """`document` as UTF-8 JSON bytes."""
    return json.dumps(document).encode("utf-8")


# ---------------------------------------------------------------------------------------------
# 23-09, CR-01: the ruling record's commit, pinned in the module (T-23-80, T-23-81, T-23-82)
#
# These two items are the only ones in this file that run against THIS repository and its real
# committed profile rather than a SYNTHETIC deployment under `tmp_path`, and neither uses
# `_consumable_case`. That is deliberate: every synthetic case rebinds the module's pin to its own
# throwaway ruling commit, so only these two (and the precedence leg below) observe the real pin.
# Neither item reviews the developer's ruling; each reads it and nothing more.
# ---------------------------------------------------------------------------------------------

_RULING_COMMIT_CODE: Final[str] = "PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT"


def _committed_profile() -> dict:
    """This repository's own committed approved profile, read strictly. Never altered on disk:
    every alteration below is applied to a deep copy."""
    return conditions.load_json_strictly((REPO_ROOT / gate.APPROVED_PROFILE_PATH).read_bytes())


def _citing(profile: dict, commit: str) -> dict:
    """A deep copy of `profile` whose `approval.ruling_record.commit` is `commit`."""
    return _altered(
        profile, lambda document: document["approval"]["ruling_record"].update({"commit": commit})
    )


def test_a_profile_citing_a_later_commit_of_the_same_record_is_refused() -> None:
    """CR-01 (T-23-80, T-23-82): the gate pinned the ruling record's path but not its commit, so
    a profile citing any later commit of the same record was consumed. The unaltered committed
    profile is still consumed at HEAD; a copy citing HEAD -- same path, later commit -- is
    refused `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT`. The module's pin is also asserted equal
    to the commit the committed document itself cites, so the pin cannot drift from the document
    it binds."""
    profile = _committed_profile()
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    assert profile["approval"]["ruling_record"]["path"] == (
        gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH
    )
    assert profile["approval"]["ruling_record"]["commit"] == gate.PROFILE_RULING_RECORD_COMMIT
    assert head != gate.PROFILE_RULING_RECORD_COMMIT
    assert (
        gate.approved_profile_refusal(profile, repository_root=REPO_ROOT, reachable_from=head)
        is None
    )
    later = _citing(profile, head)
    assert phase21_gate.profile_consumption_refusal(
        later, repository_root=REPO_ROOT, reachable_from=head
    ) is None
    assert (
        gate.approved_profile_refusal(later, repository_root=REPO_ROOT, reachable_from=head)
        == gate.PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT
        == _RULING_COMMIT_CODE
    )


def test_the_ruling_commit_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30 (T-23-81): the real refusal first, then `_record_commit_is_the_ruled_commit`
    neutralised in the real module, after which the same call is consumed. The predicate is
    resolved on the module at call time, so the rebinding is genuinely observed."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    later = _citing(_committed_profile(), head)
    assert (
        gate.approved_profile_refusal(later, repository_root=REPO_ROOT, reachable_from=head)
        == _RULING_COMMIT_CODE
    )
    monkeypatch.setattr(
        gate, "_record_commit_is_the_ruled_commit", lambda *_args: True, raising=True
    )
    assert (
        gate.approved_profile_refusal(later, repository_root=REPO_ROOT, reachable_from=head)
        is None
    )


# ---------------------------------------------------------------------------------------------
# 23-11 Task 1, WR-01: the profile's own identity, and the governance date it claims
#
# Like the two 23-09 items above, the legs over the real committed profile run against THIS
# repository rather than a SYNTHETIC deployment: only here are the module's real `PROFILE_ID` and
# the developer's real ruling record both in play. The three malformed-provenance legs are
# SYNTHETIC, committed into throwaway repositories under `tmp_path`, because the developer's own
# record is read and never edited (override 39; CLAUDE.md section Human checkpoints).
# ---------------------------------------------------------------------------------------------

_PROFILE_ID_CODE: Final[str] = "PROFILE_ID_NOT_AS_RULED"
_APPROVED_ON_CODE: Final[str] = "PROFILE_APPROVED_ON_NOT_AS_RULED"

# Alternatives to the ruled id, each matching the profile schema's own `profile_id` pattern, so
# the Phase 21 schema check passes and the refusal under test is genuinely the one reached.
_OTHER_PROFILE_IDS: Final[tuple[str, ...]] = (
    "PROFILE-not-the-ruled-one",
    "PROFILE-demo1a-supported-control",
    "PROFILE-demo1a-supported-controls-2",
)
# Dates the record does not carry: one long before the ruling commit, and the two days either
# side of the ruled date.
_OTHER_APPROVAL_DATES: Final[tuple[str, ...]] = ("1999-01-01", "2026-09-18", "2026-09-20")
# One SYNTHETIC provenance line carrying two dates at the word boundary after `on`.
_TWO_DATED_PROVENANCE: Final[str] = (
    "**Provenance:** SYNTHETIC -- built in memory on " + _APPROVED_ON + " and again on 2020-01-01"
    " by tests/test_demo1a_profile_approval_gate.py; not a developer ruling."
)


def _with_profile_id(profile: dict, profile_id: str) -> dict:
    """A deep copy of `profile` carrying `profile_id`."""
    return _altered(profile, lambda document: document.update({"profile_id": profile_id}))


def _with_approved_on(profile: dict, approved_on: str) -> dict:
    """A deep copy of `profile` whose `approval.approved_on` is `approved_on`."""
    return _altered(
        profile, lambda document: document["approval"].update({"approved_on": approved_on})
    )


def _case_over_record(
    tmp_path: Path, text: str, *, monkeypatch: pytest.MonkeyPatch, name: str
) -> tuple[dict, Path, str]:
    """A committed SYNTHETIC deployment over `text` exactly as given, and a profile citing it.

    `_consumable_case` builds the record itself; these legs need a record edited after it is
    built, so they commit the text they were handed and rebind the module's pin the same way."""
    repo, commit = _committed_record_repo(
        tmp_path, text, record_path=_PHASE_TWENTY_THREE_RECORD_PATH, name=name
    )
    profile = _synthetic_profile(
        commit,
        ems_commit=resolution.CONFIRMED_EMS_PIN,
        record_path=_PHASE_TWENTY_THREE_RECORD_PATH,
    )
    monkeypatch.setattr(gate, "PROFILE_RULING_RECORD_COMMIT", commit, raising=True)
    return profile, repo, commit


def test_a_profile_id_other_than_the_ruled_one_is_refused() -> None:
    """WR-01, T-23-92: `PROFILE_ID` was declared in the module and referenced only by the
    projection, never by a predicate the gate calls, so two documents carrying different ids and
    the same ruled controls were both consumable. The unaltered committed profile still passes;
    each schema-valid copy carrying another id passes the Phase 21 gate and is refused
    `PROFILE_ID_NOT_AS_RULED` here."""
    profile = _committed_profile()
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    assert profile["profile_id"] == gate.PROFILE_ID
    assert (
        gate.approved_profile_refusal(profile, repository_root=REPO_ROOT, reachable_from=head)
        is None
    )
    for other in _OTHER_PROFILE_IDS:
        document = _with_profile_id(profile, other)
        assert document["profile_id"] != gate.PROFILE_ID, other
        assert (
            phase21_gate.profile_consumption_refusal(
                document, repository_root=REPO_ROOT, reachable_from=head
            )
            is None
        ), other
        assert (
            gate.approved_profile_refusal(
                document, repository_root=REPO_ROOT, reachable_from=head
            )
            == gate.PROFILE_ID_NOT_AS_RULED
            == _PROFILE_ID_CODE
        ), other


def test_the_profile_id_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30 (T-23-92): the real refusal first, then `_profile_id_as_ruled` neutralised in
    the real module, after which the same call is consumed."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    document = _with_profile_id(_committed_profile(), _OTHER_PROFILE_IDS[0])
    assert (
        gate.approved_profile_refusal(document, repository_root=REPO_ROOT, reachable_from=head)
        == _PROFILE_ID_CODE
    )
    monkeypatch.setattr(gate, "_profile_id_as_ruled", lambda *_args: True, raising=True)
    assert (
        gate.approved_profile_refusal(document, repository_root=REPO_ROOT, reachable_from=head)
        is None
    )


def test_an_approved_on_other_than_the_record_date_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-01, T-23-93 and T-23-94: `approval.approved_on` was free text within the schema's date
    shape, including a date before the ruling commit. It is now the date M2's own provenance line
    carries in the record at the pinned commit.

    The committed profile's date and the record's agree already, so the unaltered profile still
    passes; each of three other dates is refused `PROFILE_APPROVED_ON_NOT_AS_RULED`. Three
    SYNTHETIC records then exercise the reader's refusal-rather-than-default discipline: an M2
    item with no provenance line, one with two, and one whose line carries two dates. In each the
    reader returns `None` and the gate refuses -- no date is supplied from outside the record."""
    profile = _committed_profile()
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    record_text = gate._ruling_record_text(profile, repository_root=REPO_ROOT)
    assert gate.approved_on_from_record(record_text) == profile["approval"]["approved_on"]
    assert (
        gate.approved_profile_refusal(profile, repository_root=REPO_ROOT, reachable_from=head)
        is None
    )
    for other in _OTHER_APPROVAL_DATES:
        document = _with_approved_on(profile, other)
        assert (
            phase21_gate.profile_consumption_refusal(
                document, repository_root=REPO_ROOT, reachable_from=head
            )
            is None
        ), other
        assert (
            gate.approved_profile_refusal(
                document, repository_root=REPO_ROOT, reachable_from=head
            )
            == gate.PROFILE_APPROVED_ON_NOT_AS_RULED
            == _APPROVED_ON_CODE
        ), other

    good = _synthetic_record(_APPROVING_SELECTIONS, m2_digests=_synthetic_digests())
    assert gate.approved_on_from_record(good) == _APPROVED_ON
    for name, replacement in (
        ("no_provenance", ""),
        ("two_provenance", _PROVENANCE + "\n" + _PROVENANCE),
        ("two_dates", _TWO_DATED_PROVENANCE),
    ):
        text = _edit_section(good, "M2", _PROVENANCE, replacement)
        assert gate.approved_on_from_record(text) is None, name
        synthetic, repo, commit = _case_over_record(
            tmp_path, text, monkeypatch=monkeypatch, name=name
        )
        assert _refusal(synthetic, repo, commit) == _APPROVED_ON_CODE, name


def test_the_approved_on_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30 (T-23-93): the real refusal first, then `_approved_on_as_ruled` neutralised in
    the real module, after which the same call is consumed."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    document = _with_approved_on(_committed_profile(), _OTHER_APPROVAL_DATES[0])
    assert (
        gate.approved_profile_refusal(document, repository_root=REPO_ROOT, reachable_from=head)
        == _APPROVED_ON_CODE
    )
    monkeypatch.setattr(gate, "_approved_on_as_ruled", lambda *_args: True, raising=True)
    assert (
        gate.approved_profile_refusal(document, repository_root=REPO_ROOT, reachable_from=head)
        is None
    )


# ---------------------------------------------------------------------------------------------
# 23-11 Task 2, IN-01: one declared order, enforced
#
# `APPROVAL_GATE_REFUSAL_CODES` was referenced nowhere in the module. Nothing derived the `if`
# chain from it, so the declared order and the enforced order could drift, and a code could be
# declared and wired nowhere -- the shape that
# `tests/test_demo1a_profile_consumption_gate.py`'s
# `::test_every_declared_capability_control_names_a_gate_that_exists` was written for in Phase 21.
# Both tuples now come from one `(code, predicate name)` list.
# ---------------------------------------------------------------------------------------------

# The two codes `load_approved_profile` raises and no chain predicate can.
_LOADER_CODES: Final[tuple[str, ...]] = (
    "PROFILE_DOCUMENT_ABSENT",
    "PROFILE_DOCUMENT_UNREADABLE",
)


def _reordered_checks(first: str, second: str) -> tuple[tuple[str, str], ...]:
    """`gate._APPROVAL_CHECKS` with the pairs carrying codes `first` and `second` exchanged: the
    same pairs, in a different order, so nothing but the order can explain a changed answer."""
    pairs = list(gate._APPROVAL_CHECKS)
    codes = [code for code, _name in pairs]
    left, right = codes.index(first), codes.index(second)
    pairs[left], pairs[right] = pairs[right], pairs[left]
    return tuple(pairs)


def test_the_declared_refusal_order_is_the_enforced_order(tmp_path: Path) -> None:
    """IN-01, T-23-95: the declared tuple is the two loader codes followed by the chain's codes,
    every chain predicate name is a real module attribute, the codes are distinct and each appears
    exactly once, the two loader codes are absent from the chain and raised only by
    `load_approved_profile` -- proved with `ast` over the module and exercised through the loader
    -- and a profile wrong in two ways reports the earlier code, for pairs drawn from different
    ends of the chain."""
    chain_codes = tuple(code for code, _name in gate._APPROVAL_CHECKS)
    assert len(gate._APPROVAL_CHECKS) == 9
    assert _LOADER_CODES == (gate.PROFILE_DOCUMENT_ABSENT, gate.PROFILE_DOCUMENT_UNREADABLE)
    assert gate.APPROVAL_GATE_REFUSAL_CODES == _LOADER_CODES + chain_codes

    assert len(set(gate.APPROVAL_GATE_REFUSAL_CODES)) == len(gate.APPROVAL_GATE_REFUSAL_CODES)
    assert Counter(chain_codes) == Counter(set(chain_codes))
    assert not set(_LOADER_CODES) & set(chain_codes)
    for code, name in gate._APPROVAL_CHECKS:
        # The constant is named exactly its own value, so this also catches a code declared in
        # the chain and nowhere else in the module.
        assert getattr(gate, code) == code, code
        assert callable(getattr(gate, name, None)), (code, name)

    module_tree = ast.parse(Path(gate.__file__).read_text(encoding="utf-8"))
    naming_loader_codes = sorted(
        node.name
        for node in module_tree.body
        if isinstance(node, ast.FunctionDef)
        and {inner.id for inner in ast.walk(node) if isinstance(inner, ast.Name)}
        & set(_LOADER_CODES)
    )
    assert naming_loader_codes == ["load_approved_profile"]

    root = tmp_path / "loader"
    root.mkdir()
    with pytest.raises(gate.ProfileApprovalRefusedError) as excinfo:
        gate.load_approved_profile(repository_root=root, reachable_from=_ELSEWHERE_PIN)
    assert excinfo.value.code == gate.PROFILE_DOCUMENT_ABSENT
    target = root / gate.APPROVED_PROFILE_PATH
    target.parent.mkdir(parents=True)
    target.write_bytes(b'{"approval": 1, "approval": 2}')
    with pytest.raises(gate.ProfileApprovalRefusedError) as excinfo:
        gate.load_approved_profile(repository_root=root, reachable_from=_ELSEWHERE_PIN)
    assert excinfo.value.code == gate.PROFILE_DOCUMENT_UNREADABLE

    profile = _committed_profile()
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    order = list(chain_codes)

    def _refusal_over(document: dict) -> str | None:
        return gate.approved_profile_refusal(
            document, repository_root=REPO_ROOT, reachable_from=head
        )

    # Opposite ends: the EMS pin, first in the chain, against the version fill, eighth.
    assert order.index(_PIN_CODE) == 0
    assert order.index(_PIN_CODE) < order.index(_VERSION_CODE)
    ends = _altered(
        profile, lambda document: document["ems_pin"].update({"ems_commit": _ELSEWHERE_PIN})
    )
    _bump_profile_version(ends)
    assert _refusal_over(ends) == _PIN_CODE

    # The middle: the profile id against the approval date.
    assert order.index(_PROFILE_ID_CODE) < order.index(_APPROVED_ON_CODE)
    middle = _with_approved_on(
        _with_profile_id(profile, _OTHER_PROFILE_IDS[0]), _OTHER_APPROVAL_DATES[0]
    )
    assert _refusal_over(middle) == _PROFILE_ID_CODE

    # The far end: the approval date against the version fill.
    assert order.index(_APPROVED_ON_CODE) < order.index(_VERSION_CODE)
    far = _with_approved_on(profile, _OTHER_APPROVAL_DATES[0])
    _bump_profile_version(far)
    assert _refusal_over(far) == _APPROVED_ON_CODE


def test_the_derived_chain_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30 (T-23-95, T-23-96): with `_APPROVAL_CHECKS` rebound on the module to the same
    nine pairs in an order that puts the later check first, the same doubly-wrong profile reports
    the other code.

    The chain must therefore read the tuple on the module at call time rather than close over it,
    which is the same property that keeps every existing load-bearing leg observing its own
    rebinding of a predicate."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    doubly_wrong = _with_approved_on(
        _with_profile_id(_committed_profile(), _OTHER_PROFILE_IDS[0]), _OTHER_APPROVAL_DATES[0]
    )
    assert (
        gate.approved_profile_refusal(
            doubly_wrong, repository_root=REPO_ROOT, reachable_from=head
        )
        == _PROFILE_ID_CODE
    )
    reordered = _reordered_checks(_PROFILE_ID_CODE, _APPROVED_ON_CODE)
    assert reordered != gate._APPROVAL_CHECKS
    assert sorted(reordered) == sorted(gate._APPROVAL_CHECKS)
    monkeypatch.setattr(gate, "_APPROVAL_CHECKS", reordered, raising=True)
    assert (
        gate.approved_profile_refusal(
            doubly_wrong, repository_root=REPO_ROOT, reachable_from=head
        )
        == _APPROVED_ON_CODE
    )


# ---------------------------------------------------------------------------------------------
# WR-02 (plan 23-12): the builder raises the error it documents, and checks the pin it projects.
#
# `approved_profile_from_candidate` documented `ProfileApprovalPreconditionError` and then indexed
# blindly, so four malformed shapes raised a bare `KeyError` instead; and it copied the
# candidate's `ems_commit` into the projected `ems_pin` with no check that it is the confirmed
# pin, which is the one place in Phase 23 that builds a profile from a pin it did not check.
# ---------------------------------------------------------------------------------------------


def _candidate_controls() -> list:
    """The SYNTHETIC controls in candidate shape: the profile fill without `control_version`,
    which the candidate record never carries and the projection fills in (D23-11)."""
    return [
        {key: value for key, value in control.items() if key != "control_version"}
        for control in _synthetic_controls()
    ]


def _synthetic_candidate(*, ems_commit: str) -> dict:
    """A well-formed SYNTHETIC candidate record pinned to `ems_commit`, carrying one non-empty
    rule entry in the committed record's shape."""
    controls = _candidate_controls()
    return {
        "record_kind": conditions.CANDIDATE_RECORD_KIND,
        "ems_commit": ems_commit,
        "rules": {
            "R1": {
                "controls": controls,
                "evidence_source_classes": [_SYNTHETIC_CLASS],
                "member_count": len(controls),
                "controls_sha256": conditions.profile_controls_digest(controls),
            }
        },
    }


def _malformed_candidates() -> dict[str, dict]:
    """The four malformed shapes `23-REVIEW.md` WR-02 reproduced, keyed by what is missing.

    Every shape but the last carries the confirmed pin, so each reaches the lookup it is about
    rather than stopping at the pin precondition."""
    kind = conditions.CANDIDATE_RECORD_KIND
    pin = resolution.CONFIRMED_EMS_PIN
    controls = _candidate_controls()
    return {
        "rules": {"record_kind": kind, "ems_commit": pin},
        "an entry for R1": {"record_kind": kind, "ems_commit": pin, "rules": {}},
        "a controls list": {"record_kind": kind, "ems_commit": pin, "rules": {"R1": {}}},
        "a controls list that is a list": {
            "record_kind": kind,
            "ems_commit": pin,
            "rules": {"R1": {"controls": {"EMS-CTRL-901": {}}}},
        },
        "ems_commit": {
            "record_kind": kind,
            "rules": {
                "R1": {"controls": controls, "evidence_source_classes": [_SYNTHETIC_CLASS]}
            },
        },
    }


def test_a_malformed_candidate_raises_the_documented_precondition_error() -> None:
    """WR-02, T-23-98: every malformed candidate the builder can be handed raises
    `ProfileApprovalPreconditionError`, the error its docstring documents, naming what is missing
    -- and never the bare `KeyError` the review reproduced, which a caller's refusal handling does
    not catch."""
    messages: dict[str, str] = {}
    for missing, candidate in _malformed_candidates().items():
        try:
            built = gate.approved_profile_from_candidate(
                candidate,
                rule="R1",
                ruling_record_commit=_REAL_RULING_RECORD_COMMIT,
                approved_on=_APPROVED_ON,
            )
        except gate.ProfileApprovalPreconditionError as exc:
            messages[missing] = str(exc)
        except KeyError as exc:
            pytest.fail(
                f"the candidate missing {missing} raised a bare KeyError {exc!r} where"
                " ProfileApprovalPreconditionError is documented"
            )
        else:
            pytest.fail(f"the candidate missing {missing} built {built!r}")

    assert set(messages) == set(_malformed_candidates())
    assert "rules" in messages["rules"]
    assert "R1" in messages["an entry for R1"]
    assert "controls" in messages["a controls list"]
    assert "controls" in messages["a controls list that is a list"]
    assert "ems_commit" in messages["ems_commit"]


def test_a_candidate_pinned_elsewhere_is_refused_before_anything_is_built() -> None:
    """WR-02, D23-01, T-23-99: a well-formed candidate pinned anywhere but
    `resolution.CONFIRMED_EMS_PIN` is refused before any projection is built, and the committed
    candidate -- which carries the confirmed pin -- still projects under all four non-empty rules
    with an unchanged controls digest."""
    elsewhere = _synthetic_candidate(ems_commit=_ELSEWHERE_PIN)
    try:
        built = gate.approved_profile_from_candidate(
            elsewhere,
            rule="R1",
            ruling_record_commit=_REAL_RULING_RECORD_COMMIT,
            approved_on=_APPROVED_ON,
        )
    except gate.ProfileApprovalPreconditionError as exc:
        assert _ELSEWHERE_PIN in str(exc), str(exc)
    else:
        pytest.fail(
            "a profile was built from a candidate pinned elsewhere: ems_pin"
            f" {built['ems_pin']!r}"
        )

    candidate = conditions.load_json_strictly(_CANDIDATE_PATH.read_bytes())
    assert candidate["ems_commit"] == resolution.CONFIRMED_EMS_PIN
    for rule in ("R1", "R2", "R2P", "R3"):
        profile = gate.approved_profile_from_candidate(
            candidate,
            rule=rule,
            ruling_record_commit=_REAL_RULING_RECORD_COMMIT,
            approved_on=_APPROVED_ON,
        )
        assert profile["ems_pin"] == {"ems_commit": resolution.CONFIRMED_EMS_PIN}, rule
        assert conditions.profile_controls_digest(profile["controls"]) == (
            candidate["rules"][rule]["controls_sha256"]
        ), rule


def test_the_candidate_pin_precondition_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30 (T-23-99): the real module refuses the elsewhere-pinned candidate; with the
    module's own `_candidate_pin_confirmed` rebound to accept everything, the same call projects
    again and its `ems_pin` carries the commit nobody confirmed -- the behaviour `23-REVIEW.md`
    reproduced."""
    elsewhere = _synthetic_candidate(ems_commit=_ELSEWHERE_PIN)
    with pytest.raises(gate.ProfileApprovalPreconditionError):
        gate.approved_profile_from_candidate(
            elsewhere,
            rule="R1",
            ruling_record_commit=_REAL_RULING_RECORD_COMMIT,
            approved_on=_APPROVED_ON,
        )
    monkeypatch.setattr(gate, "_candidate_pin_confirmed", lambda _candidate: True, raising=True)
    projected = gate.approved_profile_from_candidate(
        elsewhere,
        rule="R1",
        ruling_record_commit=_REAL_RULING_RECORD_COMMIT,
        approved_on=_APPROVED_ON,
    )
    assert projected["ems_pin"] == {"ems_commit": _ELSEWHERE_PIN}, projected["ems_pin"]
