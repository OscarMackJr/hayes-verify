"""Phase 67: the run service is re-pinned to EMS 2.0.3 (DPIN-01, DPIN-02; R67-04, R67-05).

* DPIN-01 / R67-04: a request citing the superseded commit or blob with the v2 path is refused at
  stage 2 with `SVC_EMS_PIN_SUPERSEDED`; the full old triple is refused at stage 1 with
  `SVC_EMS_AUTHORITY_PATH_INVALID`. The superseded check is load-bearing: blinded in memory, the
  three stage-2 shapes fall through to `SVC_EMS_PIN_MISMATCH`.
* DPIN-02 / R67-05: `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` is the DEMO-1A
  profile with only `ems_pin.ems_commit` changed; its raw and canonical sha256 are the run
  service's `APPROVED_PROFILE_DIGEST` and the digest shown in the checkpoint-2 record.
* The request and manifest schemas pin the 2.0.3 authority (R67-04, D67-06).
* The two Phase 67 checkpoint records are in the 67-03 record form, and the record check is
  load-bearing over in-memory variants of the committed records.

The literals here are the ruled values of 67-CONTEXT.md, compared with the module's names; names
the module may not yet define are read with `getattr` only after an assertion that they exist.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import VALID_REQUEST

import hayes_verify.run_service_request as request_contract
from hayes_verify.demo1a_contracts import document_sha256

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PH67: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "67-full-2-0-3-re-pin-request-profile-ruled-outputs"
)
NEW_PROFILE_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "run_service" / "RUN_SERVICE_APPROVED_PROFILE_2_0_3.json"
)
DEMO1A_PROFILE_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"
)
REQUEST_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_request.schema.json"
MANIFEST_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_manifest.schema.json"
CP1_RECORD_PATH: Final[Path] = PH67 / "67-CHECKPOINT-1-FILE-CHOICE.md"
CP1_PACKET_PATH: Final[Path] = PH67 / "67-CP1-PACKET.md"
CP2_RECORD_PATH: Final[Path] = PH67 / "67-CHECKPOINT-2-DIGEST.md"
CP2_PACKET_PATH: Final[Path] = PH67 / "67-CP2-PACKET.md"

NEW_COMMIT: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
NEW_PATH: Final[str] = "registry/archive_assessment_applicability_authority_v2.json"
NEW_BLOB: Final[str] = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
OLD_COMMIT: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"
OLD_PATH: Final[str] = "registry/archive_assessment_applicability_authority.json"
OLD_BLOB: Final[str] = "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
DEMO1A_PROFILE_SHA256: Final[str] = (
    "347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74"
)

SUPERSEDED: Final[str] = "SVC_EMS_PIN_SUPERSEDED"
SUPERSEDED_ROW: Final[tuple[str, str]] = (SUPERSEDED, "_ems_pin_not_superseded")
CP1_SELECTION: Final[str] = "New profile file (Recommended)"
CP2_SELECTION: Final[str] = "Approve the digest (Recommended)"

Q_PREFIX: Final[str] = "**Question (verbatim):** "
O_PREFIX: Final[str] = "**Options offered, in order:** "
D_PREFIX: Final[str] = "**Digest shown:** "
S_PREFIX: Final[str] = "**Selected (verbatim):** "
SOURCE_PREFIX: Final[str] = "**Source.**"
NOT_RULED: Final[str] = "Not ruled."


def _text(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def _digest_shown(text: str) -> str:
    """The 64-hex digest of the one `**Digest shown:**` line of a CP2 packet or record."""
    lines = [line for line in text.split("\n") if line.startswith(D_PREFIX)]
    assert len(lines) == 1, lines
    value = lines[0][len(D_PREFIX) :]
    assert value.startswith("`") and value.endswith("`") and len(value) == 66, value
    return value[1:-1]


def _request(commit: str, path: str, blob: str) -> dict:
    request = copy.deepcopy(VALID_REQUEST)
    request["ems_authority_pin"] = {
        "ems_commit": commit,
        "authority_path": path,
        "authority_blob": blob,
    }
    request["profile_digest"] = _digest_shown(_text(CP2_RECORD_PATH))
    return request


def _stages_one_and_two(request: dict) -> str | None:
    """The first refusal of stage 1 then stage 2, as the existing `_stage_two_cases` run them."""
    code = request_contract.check_request(request)
    if code is not None:
        return code
    return request_contract.check_profile_and_control_set(request)


SUPERSEDED_SHAPES: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("old_commit_new_path", OLD_COMMIT, NEW_PATH, NEW_BLOB),
    ("old_blob_new_path", NEW_COMMIT, NEW_PATH, OLD_BLOB),
    ("old_commit_and_blob_new_path", OLD_COMMIT, NEW_PATH, OLD_BLOB),
)


def _shape_codes() -> dict[str, str | None]:
    return {
        label: _stages_one_and_two(_request(commit, path, blob))
        for label, commit, path, blob in SUPERSEDED_SHAPES
    }


def test_a_request_citing_the_superseded_commit_or_blob_is_refused_with_svc_ems_pin_superseded(
) -> None:
    """R67-04: the four shapes, each through stage 1 then stage 2."""
    found = _shape_codes()
    found["full_old_triple"] = _stages_one_and_two(_request(OLD_COMMIT, OLD_PATH, OLD_BLOB))
    assert found == {
        "old_commit_new_path": SUPERSEDED,
        "old_blob_new_path": SUPERSEDED,
        "old_commit_and_blob_new_path": SUPERSEDED,
        "full_old_triple": "SVC_EMS_AUTHORITY_PATH_INVALID",
    }


def test_the_superseded_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """D67-05: the row sits after the control-set row and before the generic comparison; with
    `_ems_pin_not_superseded` blinded in memory the three shapes give `SVC_EMS_PIN_MISMATCH`."""
    rows = list(request_contract._PROFILE_CHECKS)
    assert SUPERSEDED_ROW in rows, rows
    assert rows.index(SUPERSEDED_ROW) == rows.index(
        ("SVC_CONTROL_SET_MISMATCH", "_control_set_matches")
    ) + 1
    assert rows.index(SUPERSEDED_ROW) + 1 == rows.index(
        ("SVC_EMS_PIN_MISMATCH", "_ems_pin_matches")
    )
    assert getattr(request_contract, SUPERSEDED) == SUPERSEDED
    every = {label: SUPERSEDED for label, _c, _p, _b in SUPERSEDED_SHAPES}
    assert _shape_codes() == every
    monkeypatch.setattr(request_contract, "_ems_pin_not_superseded", lambda *_a: True)
    blinded = _shape_codes()
    monkeypatch.undo()
    assert blinded == {label: "SVC_EMS_PIN_MISMATCH" for label in every}
    assert _shape_codes() == every


def test_a_2_0_3_request_passes_both_stages() -> None:
    assert _stages_one_and_two(_request(NEW_COMMIT, NEW_PATH, NEW_BLOB)) is None


def test_the_run_service_profile_digest_equals_the_new_profile_file() -> None:
    """DPIN-02 / R67-05: raw sha256 == APPROVED_PROFILE_DIGEST == canonical == the digest shown."""
    assert NEW_PROFILE_PATH.is_file(), NEW_PROFILE_PATH
    data = NEW_PROFILE_PATH.read_bytes()
    approved = request_contract.APPROVED_PROFILE_DIGEST
    shown = _digest_shown(_text(CP2_RECORD_PATH))
    assert hashlib.sha256(data).hexdigest() == approved == shown
    profile = json.loads(data.decode("utf-8"))
    assert document_sha256(profile) == approved
    demo1a_bytes = DEMO1A_PROFILE_PATH.read_bytes()
    demo1a = json.loads(demo1a_bytes.decode("utf-8"))
    assert profile["ems_pin"]["ems_commit"] == request_contract.CONFIRMED_EMS_COMMIT
    expected = copy.deepcopy(demo1a)
    expected["ems_pin"]["ems_commit"] = request_contract.CONFIRMED_EMS_COMMIT
    assert profile == expected
    assert profile != demo1a
    assert hashlib.sha256(demo1a_bytes).hexdigest() != approved


def test_the_demo1a_profile_is_byte_unchanged_at_347364b8() -> None:
    data = DEMO1A_PROFILE_PATH.read_bytes()
    assert hashlib.sha256(data).hexdigest() == DEMO1A_PROFILE_SHA256


def test_the_request_and_manifest_schemas_pin_the_2_0_3_authority() -> None:
    """R67-04: the request schema pins only the path; D67-06: the manifest pins the triple and
    the approved digest."""
    request_pin = json.loads(_text(REQUEST_SCHEMA_PATH))["properties"]["ems_authority_pin"]
    pin_properties = request_pin["properties"]
    assert pin_properties["authority_path"]["const"] == NEW_PATH == request_contract.AUTHORITY_PATH
    for name in ("ems_commit", "authority_blob"):
        assert "const" not in pin_properties[name], name
        assert pin_properties[name]["pattern"] == "^[0-9a-f]{40}$", name
    manifest = json.loads(_text(MANIFEST_SCHEMA_PATH))["properties"]
    manifest_pin = manifest["ems_authority_pin"]["properties"]
    assert {name: manifest_pin[name]["const"] for name in sorted(manifest_pin)} == {
        "authority_blob": NEW_BLOB,
        "authority_path": NEW_PATH,
        "ems_commit": NEW_COMMIT,
    }
    shown = _digest_shown(_text(CP2_RECORD_PATH))
    assert manifest["profile_document_sha256"]["const"] == shown


# The 67-03 § Record form predicates (67-03-PLAN.md), one problem string per failed predicate.


def _section(lines: list[str], n: int) -> list[str]:
    head = f"## CP{n} -- "
    starts = [index for index, line in enumerate(lines) if line.startswith(head)]
    if not starts:
        return []
    end = len(lines)
    for index in range(starts[0] + 1, len(lines)):
        if lines[index].startswith("## ") or lines[index].startswith("# "):
            end = index
            break
    return lines[starts[0] : end]


def _one(lines: list[str], prefix: str) -> str | None:
    found = [line for line in lines if line.startswith(prefix)]
    return found[0] if len(found) == 1 else None


def _labels(options_line: str) -> list[str]:
    assert options_line.startswith(O_PREFIX) and options_line.endswith("."), options_line
    parts = options_line[len(O_PREFIX) : -1].split("; ")
    assert all(len(p) > 2 and p[0] == "`" and p[-1] == "`" for p in parts), parts
    return [part[1:-1] for part in parts]


def _selected(section: list[str]) -> str | None:
    line = _one(section, S_PREFIX)
    return None if line is None else line[len(S_PREFIX) :]


def record_problems(record: str, packet: str, n: int, digest: str | None = None) -> list[str]:
    """The seven 67-03 § Record form predicates; an empty list means the record is well formed."""
    packet_section = _section(packet.split("\n"), n)
    packet_question = _one(packet_section, Q_PREFIX)
    packet_options = _one(packet_section, O_PREFIX)
    assert packet_question is not None and packet_options is not None
    labels = _labels(packet_options)
    lines = record.split("\n")
    section = _section(lines, n)
    problems: list[str] = []
    heads = sum(1 for line in lines if line.startswith(f"## CP{n} -- "))
    if heads != 1:
        problems.append(f"P1 {heads} lines start '## CP{n} -- '")
    if _one(section, Q_PREFIX) != packet_question:
        problems.append("P2 question differs from the packet")
    if _one(section, O_PREFIX) != packet_options:
        problems.append("P3 options line differs from the packet")
    raw = _selected(section)
    if raw == NOT_RULED or any(NOT_RULED in line for line in section):
        problems.append("P5 not ruled")
    if raw != NOT_RULED and (raw is None or raw[1:-1] not in labels or raw != f'"{raw[1:-1]}"'):
        problems.append("P4 the selection is not an offered label")
    starts = [index for index, line in enumerate(lines) if line.startswith(SOURCE_PREFIX)]
    paragraph: list[str] = []
    for line in lines[starts[0] :] if starts else []:
        if not line.strip():
            break
        paragraph.append(line)
    if "AskUserQuestion" not in "\n".join(paragraph):
        problems.append("P6 the source paragraph lacks AskUserQuestion")
    if n == 2:
        shown = _one(section, D_PREFIX)
        if digest is None or digest not in packet or shown != f"{D_PREFIX}`{digest}`":
            problems.append("P7 the digest shown differs from the packet's measured digest")
    return problems


def _cases() -> list[tuple[int, str, str, str | None, str]]:
    cp2_packet = _text(CP2_PACKET_PATH)
    return [
        (1, _text(CP1_RECORD_PATH), _text(CP1_PACKET_PATH), None, CP1_SELECTION),
        (2, _text(CP2_RECORD_PATH), cp2_packet, _digest_shown(cp2_packet), CP2_SELECTION),
    ]


def test_the_phase_67_profile_choice_and_digest_approval_are_recorded_verbatim() -> None:
    for n, record, packet, digest, selection in _cases():
        assert record_problems(record, packet, n, digest) == [], n
        assert _selected(_section(record.split("\n"), n)) == f'"{selection}"', n
        assert record.count(f'{S_PREFIX}"{selection}"') == 1, n
    cp2_record = _text(CP2_RECORD_PATH)
    assert _digest_shown(cp2_record) == _digest_shown(_text(CP2_PACKET_PATH))


def _variants(n: int, record: str, digest: str | None) -> dict[str, str]:
    lines = record.split("\n")
    selected = _one(lines, S_PREFIX)
    assert selected is not None
    section = "\n".join(_section(lines, n))
    variants = {
        "not_ruled": record.replace(selected, S_PREFIX + NOT_RULED),
        "label_not_offered": record.replace(selected, S_PREFIX + '"Not an option"'),
        "second_section": record.rstrip("\n") + "\n\n" + section + "\n",
    }
    if digest is not None:
        flipped = digest[:-1] + ("0" if digest[-1] != "0" else "1")
        variants["digest_one_off"] = record.replace(f"`{digest}`", f"`{flipped}`")
    return variants


def test_the_checkpoint_record_check_is_load_bearing() -> None:
    counts: dict[str, int] = {}
    for n, record, packet, digest, _selection in _cases():
        assert record_problems(record, packet, n, digest) == [], n
        for label, variant in _variants(n, record, digest).items():
            assert variant != record, (n, label)
            counts[f"CP{n}:{label}"] = len(record_problems(variant, packet, n, digest))
    assert counts == {
        "CP1:not_ruled": 1,
        "CP1:label_not_offered": 1,
        "CP1:second_section": 1,
        "CP2:not_ruled": 1,
        "CP2:label_not_offered": 1,
        "CP2:second_section": 1,
        "CP2:digest_one_off": 1,
    }
