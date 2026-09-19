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
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Final

import pytest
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
    ems_commit: str = resolution.CONFIRMED_EMS_PIN,
    record_path: str = _PHASE_TWENTY_THREE_RECORD_PATH,
    controls: list | None = None,
    name: str = "throwaway",
) -> tuple[dict, Path, str]:
    """A committed SYNTHETIC record carrying `selections` and the R1 digest of the profile's
    controls (`controls`, or the SYNTHETIC two), and a profile citing it. Returns
    `(profile, repo, commit)`."""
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


def test_a_profile_whose_controls_differ_from_the_ruled_digest_is_refused(tmp_path: Path) -> None:
    """T-23-33: a control altered, dropped or added after the ruling is refused; each still
    passes the Phase 21 gate."""
    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS)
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
    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS)
    document = _altered(profile, _set_evaluator)
    assert _refusal(document, repo, commit) == _DIGEST_CODE
    monkeypatch.setattr(gate, "_digest_as_ruled", lambda _profile, _text: True, raising=True)
    assert _refusal(document, repo, commit) is None


def test_a_question_without_the_selected_rule_digest_is_refused(tmp_path: Path) -> None:
    """T-23-33: M2 selects R1; a question carrying only R2's digest, R1's digest twice, or no
    digest at all is refused, and `ruled_rule_digests` reads each case exactly."""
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
        assert _refusal(profile, repo, commit) == _DIGEST_CODE, name

    carried = _synthetic_record(_APPROVING_SELECTIONS, m2_digests={"R1": digest, "R2P": "a" * 64})
    assert gate.ruled_rule_digests(carried) == {"R1": digest, "R2P": "a" * 64}


def test_a_control_or_profile_version_other_than_the_ruled_fill_is_refused(
    tmp_path: Path,
) -> None:
    """T-23-34 (D23-11): a `control_version` or `profile_version` other than `1.0.0` is refused.
    The digest excludes `control_version`, so the digest check does not see either change."""
    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS)
    for change in (_bump_control_version, _bump_profile_version):
        document = _altered(profile, change)
        assert _refusal(document, repo, commit) == _VERSION_CODE, change.__name__


def test_the_version_fill_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Override 30: `_version_fill_as_ruled` neutralised, and the fill refusal disappears."""
    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS)
    document = _altered(profile, _bump_profile_version)
    assert _refusal(document, repo, commit) == _VERSION_CODE
    monkeypatch.setattr(gate, "_version_fill_as_ruled", lambda _profile: True, raising=True)
    assert _refusal(document, repo, commit) is None


def test_root_source_classes_other_than_the_ruled_projection_are_refused(tmp_path: Path) -> None:
    """T-23-34 (D23-12): root classes carrying an unused vocabulary token, a used token outside
    the six-token vocabulary, or the used tokens out of sorted order, are refused. The controls
    and the ruled digest agree in every case, so only the class check can refuse."""
    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS)
    assert _refusal(_altered(profile, _add_unused_class), repo, commit) == _CLASSES_CODE

    outside = _classed_controls((_OUT_OF_VOCABULARY_CLASS, _OUT_OF_VOCABULARY_CLASS))
    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, controls=outside, name="outside"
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
        tmp_path, _APPROVING_SELECTIONS, controls=two, name="order"
    )
    profile["evidence_source_classes"] = ["EMS_PLATFORM_EVIDENCE", _SYNTHETIC_CLASS]
    assert _refusal(profile, repo, commit) is None
    profile["evidence_source_classes"] = [_SYNTHETIC_CLASS, "EMS_PLATFORM_EVIDENCE"]
    assert _refusal(profile, repo, commit) == _CLASSES_CODE


def test_the_source_class_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Override 30: `_source_classes_as_ruled` neutralised, and the class refusal disappears."""
    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS)
    document = _altered(profile, _add_unused_class)
    assert _refusal(document, repo, commit) == _CLASSES_CODE
    monkeypatch.setattr(gate, "_source_classes_as_ruled", lambda _profile: True, raising=True)
    assert _refusal(document, repo, commit) is None


def test_the_refusal_precedence_is_first_match_wins(tmp_path: Path) -> None:
    """T-23-38: the declared eight in order; a profile wrong in two ways reports the earlier
    code, and any Phase 21 code comes before every Phase 23 code."""
    assert gate.APPROVAL_GATE_REFUSAL_CODES == (
        "PROFILE_DOCUMENT_ABSENT",
        "PROFILE_DOCUMENT_UNREADABLE",
        "PROFILE_EMS_PIN_NOT_CONFIRMED",
        "PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE",
        "PROFILE_RULED_OPTION_NOT_APPROVING",
        "PROFILE_CONTROLS_DIGEST_NOT_AS_RULED",
        "PROFILE_VERSION_FILL_NOT_AS_RULED",
        "PROFILE_SOURCE_CLASSES_NOT_AS_RULED",
    )
    assert not set(gate.APPROVAL_GATE_REFUSAL_CODES) & set(phase21_gate.REFUSAL_CODES)

    profile, repo, commit = _consumable_case(
        tmp_path, _APPROVING_SELECTIONS, ems_commit=_ELSEWHERE_PIN, record_path=_OTHER_RECORD_PATH
    )
    assert _refusal(profile, repo, commit) == _PIN_CODE
    unschema = _altered(profile, lambda document: document.update({"approved_by": "someone"}))
    assert _refusal(unschema, repo, commit) == "PROFILE_SCHEMA_INVALID"

    profile, repo, commit = _consumable_case(
        tmp_path, _with("E1", "Reject"), record_path=_OTHER_RECORD_PATH, name="path_option"
    )
    assert _refusal(profile, repo, commit) == _PATH_CODE

    profile, repo, commit = _consumable_case(tmp_path, _with("E1", "Reject"), name="option")
    assert _refusal(_altered(profile, _set_evaluator), repo, commit) == _OPTION_CODE

    profile, repo, commit = _consumable_case(tmp_path, _APPROVING_SELECTIONS, name="later")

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
        assert gate._version_fill_as_ruled(profile), rule
        assert gate._source_classes_as_ruled(profile), rule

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

    assert len(gate.CAPABILITY_CONTROL_GATES) == 9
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
