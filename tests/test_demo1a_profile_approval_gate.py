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

from collections.abc import Mapping
from pathlib import Path
from typing import Final

import pytest
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway
from test_demo1a_readonly_proof import _throwaway_git

from hayes_verify import demo1a_applicability_resolution as resolution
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
_PROVENANCE: Final[str] = (
    "**Provenance:** SYNTHETIC -- built in memory by tests/test_demo1a_profile_approval_gate.py;"
    " not a developer ruling."
)
_ELSEWHERE_PIN: Final[str] = "1" * 40
_APPROVED_ON: Final[str] = "2026-09-19"
_SYNTHETIC_CLASS: Final[str] = "EMS_REPOSITORY_EVIDENCE"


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


def _committed_record_repo(tmp_path: Path, text: str, *, record_path: str) -> tuple[Path, str]:
    """A throwaway repository carrying `text` at `record_path` in one commit that
    `refs/heads/main` points at. Every git write goes through `_throwaway_git`."""
    repo = _init_throwaway(tmp_path, "throwaway")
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
    ems_commit: str = resolution.CONFIRMED_EMS_PIN,
    record_path: str = _PHASE_TWENTY_THREE_RECORD_PATH,
) -> tuple[dict, Path, str]:
    """A committed SYNTHETIC record carrying `selections` and the R1 digest, and a profile citing
    it. Returns `(profile, repo, commit)`."""
    text = _synthetic_record(selections, m2_digests=_synthetic_digests())
    repo, commit = _committed_record_repo(tmp_path, text, record_path=record_path)
    profile = _synthetic_profile(commit, ems_commit=ems_commit, record_path=record_path)
    return profile, repo, commit


# ---------------------------------------------------------------------------------------------
# The two Phase 21 gaps, reproduced against the unchanged Phase 21 gate
# ---------------------------------------------------------------------------------------------


def test_an_all_reject_ruling_record_passes_the_phase_21_gate(tmp_path: Path) -> None:
    """T-21-18, reproduced: every item selects a non-approving option, the record is fully ruled
    for the Phase 21 gate, and a schema-valid profile citing it is consumable there."""
    profile, repo, commit = _consumable_case(tmp_path, _NON_APPROVING_SELECTIONS)
    text = _synthetic_record(_NON_APPROVING_SELECTIONS, m2_digests=_synthetic_digests())
    assert phase21_gate.ruling_record_problems(text) == []
    assert (
        phase21_gate.profile_consumption_refusal(
            profile, repository_root=repo, reachable_from=commit
        )
        is None
    )


def test_a_profile_pinned_to_another_ems_commit_passes_the_phase_21_gate(tmp_path: Path) -> None:
    """The Phase 21 gate has no pin check: a profile pinned elsewhere, citing a fully approving
    record, is consumable there."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, ems_commit=_ELSEWHERE_PIN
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


def test_a_fully_approving_ruling_passes_the_phase_23_gate(tmp_path: Path) -> None:
    """The positive leg: every item approving, pinned, citing the Phase 23 record path. The
    test-local literals are also checked against the module's own."""
    assert _ITEM_IDS == gate.RULING_ITEM_IDS
    for item, label in _APPROVING_SELECTIONS.items():
        assert label in gate.APPROVING_OPTIONS[item], (item, label)
        assert _NON_APPROVING_SELECTIONS[item] not in gate.APPROVING_OPTIONS[item], item
    assert _PHASE_TWENTY_THREE_RECORD_PATH == gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH

    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS)
    assert _refusal(profile, repo, commit) is None
    assert (
        gate.require_approved_profile(profile, repository_root=repo, reachable_from=commit)
        is profile
    )


def test_an_all_reject_ruling_record_is_refused_by_the_phase_23_gate(tmp_path: Path) -> None:
    """T-23-30: the reproduced gap, closed."""
    profile, repo, commit = _consumable_case(tmp_path, _NON_APPROVING_SELECTIONS)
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
def test_a_non_approving_option_on_any_ruled_item_is_refused(tmp_path: Path, item: str) -> None:
    """T-23-30, T-23-35 (D23-16 as revised): one non-approving item, the rest approving, is
    refused; M2's case is the free-text `Other`."""
    profile, repo, commit = _consumable_case(
        tmp_path, _with(item, _NON_APPROVING_SELECTIONS[item])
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
    profile, repo, commit = _consumable_case(tmp_path, _with("E1", "Reject"))
    assert _refusal(profile, repo, commit) == _OPTION_CODE
    monkeypatch.setattr(gate, "_option_approving", lambda _item, _label: True, raising=True)
    assert _refusal(profile, repo, commit) is None


def test_a_profile_pinned_to_another_ems_commit_is_refused(tmp_path: Path) -> None:
    """T-23-31: the reproduced pin gap, closed."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, ems_commit=_ELSEWHERE_PIN
    )
    assert _refusal(profile, repo, commit) == _PIN_CODE


def test_the_pin_check_is_load_bearing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Override 30: `_pin_confirmed` neutralised, and the pin refusal disappears."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, ems_commit=_ELSEWHERE_PIN
    )
    assert _refusal(profile, repo, commit) == _PIN_CODE
    monkeypatch.setattr(gate, "_pin_confirmed", lambda _profile: True, raising=True)
    assert _refusal(profile, repo, commit) is None


def test_a_profile_citing_another_ruling_record_path_is_refused(tmp_path: Path) -> None:
    """T-23-32: a fully approving record at another `.planning/` path passes the Phase 21 gate and
    is refused here."""
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, record_path=_OTHER_RECORD_PATH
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
        tmp_path, _APPROVING_SELECTIONS, record_path=_OTHER_RECORD_PATH
    )
    assert _refusal(profile, repo, commit) == _PATH_CODE
    monkeypatch.setattr(
        gate, "_record_path_is_phase_twenty_three", lambda _profile: True, raising=True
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
