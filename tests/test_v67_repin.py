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
* SC3 / R67-03 (plan 67-07): one 2.0.3 pin governs control selection and applicability. The six
  live names derive from `EMS_PIN_2_0_3` by AST, a rebinding of the module source in memory moves
  both families together, and the WSPLIT-01 retirement record (R67-09) states the retirement.

The literals here are the ruled values of 67-CONTEXT.md, compared with the module's names; names
the module may not yet define are read with `getattr` only after an assertion that they exist.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest
from test_run_service_applicability_pin import _pinned_records, _wanted
from test_run_service_authorization import VALID_REQUEST

import hayes_verify.run_service_chain as chain
import hayes_verify.run_service_entry as entry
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


def record_problems(record: str, packet: str, n: int) -> list[str]:
    """The seven 67-03 § Record form predicates; an empty list means the record is well formed.
    CR71-IN-03 (R72-06): the dead `digest` parameter is gone. P6 is scoped to the record
    preamble per R72-06a: the one Source paragraph must lie in the lines before the first `## `
    heading."""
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
    # CR71-IN-03 (R72-06a): the Source paragraph belongs to the preamble before the first `## `.
    first_heading = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    preamble = lines[:first_heading]
    paragraph: list[str] = []
    for line in lines[starts[0] :] if starts else []:
        if not line.strip():
            break
        paragraph.append(line)
    if (
        len(starts) != 1
        or starts[0] >= len(preamble)
        or "AskUserQuestion" not in "\n".join(paragraph)
    ):
        problems.append(
            f"P6 the record has {len(starts)} Source paragraphs, the one is not in the preamble"
            " before the first '## ', or it lacks AskUserQuestion"
        )
    if n == 2:
        # IN67-02: the shown digest is compared with the approved constant, not the argument.
        approved = request_contract.APPROVED_PROFILE_DIGEST
        shown = _one(section, D_PREFIX)
        if approved not in packet or shown != f"{D_PREFIX}`{approved}`":
            problems.append("P7 the digest shown differs from the packet's measured digest")
    return problems


def _cases() -> list[tuple[int, str, str, str | None, str]]:
    cp2_packet = _text(CP2_PACKET_PATH)
    return [
        (1, _text(CP1_RECORD_PATH), _text(CP1_PACKET_PATH), None, CP1_SELECTION),
        (2, _text(CP2_RECORD_PATH), cp2_packet, _digest_shown(cp2_packet), CP2_SELECTION),
    ]


def test_the_phase_67_profile_choice_and_digest_approval_are_recorded_verbatim() -> None:
    for n, record, packet, _digest, selection in _cases():
        assert record_problems(record, packet, n) == [], n
        assert _selected(_section(record.split("\n"), n)) == f'"{selection}"', n
        assert record.count(f'{S_PREFIX}"{selection}"') == 1, n
    cp2_record = _text(CP2_RECORD_PATH)
    assert _digest_shown(cp2_record) == _digest_shown(_text(CP2_PACKET_PATH))


def _variants(n: int, record: str, packet: str, digest: str | None) -> dict[str, tuple[str, str]]:
    lines = record.split("\n")
    selected = _one(lines, S_PREFIX)
    assert selected is not None
    section = "\n".join(_section(lines, n))
    first_source = next(line for line in lines if line.startswith(SOURCE_PREFIX))
    variants = {
        "not_ruled": (record.replace(selected, S_PREFIX + NOT_RULED), packet),
        "label_not_offered": (record.replace(selected, S_PREFIX + '"Not an option"'), packet),
        "second_section": (record.rstrip("\n") + "\n\n" + section + "\n", packet),
        # IN67-02 P6: the first Source paragraph loses AskUserQuestion; a second one carries it.
        "second_source": (
            record.replace(first_source, first_source.replace("AskUserQuestion", "the tool"))
            .rstrip("\n")
            + "\n\n"
            + SOURCE_PREFIX
            + " AskUserQuestion.\n",
            packet,
        ),
        # CR71-IN-03 (R72-06a): the one Source paragraph leaves the preamble for after the section.
        "source_after_section": (
            record.replace(first_source + "\n", "", 1).rstrip("\n") + "\n\n" + first_source + "\n",
            packet,
        ),
    }
    if digest is not None:
        flipped = digest[:-1] + ("0" if digest[-1] != "0" else "1")
        variants["digest_one_off"] = (record.replace(f"`{digest}`", f"`{flipped}`"), packet)
        # IN67-02 P7: record and packet agree on a digest that is not the approved one.
        variants["unapproved_digest"] = (
            record.replace(f"`{digest}`", f"`{flipped}`"),
            packet.replace(f"`{digest}`", f"`{flipped}`"),
        )
    return variants


def test_the_checkpoint_record_check_is_load_bearing(
    capsys: pytest.CaptureFixture[str],
) -> None:
    counts: dict[str, int] = {}
    moved: list[tuple[int, str, str]] = []
    for n, record, packet, digest, _selection in _cases():
        assert record_problems(record, packet, n) == [], n
        for label, (variant, planted_packet) in _variants(n, record, packet, digest).items():
            assert (variant, planted_packet) != (record, packet), (n, label)
            counts[f"CP{n}:{label}"] = len(record_problems(variant, planted_packet, n))
            if label == "source_after_section":
                moved.append((n, variant, planted_packet))
    assert counts == {
        "CP1:not_ruled": 1,
        "CP1:label_not_offered": 1,
        "CP1:second_section": 1,
        "CP1:second_source": 1,
        # CR71-IN-03 (R72-06a): a Source paragraph outside the preamble fails P6.
        "CP1:source_after_section": 1,
        "CP2:not_ruled": 1,
        "CP2:label_not_offered": 1,
        "CP2:second_section": 1,
        "CP2:second_source": 1,
        "CP2:source_after_section": 1,
        "CP2:digest_one_off": 1,
        "CP2:unapproved_digest": 1,
    }
    assert [n for n, _variant, _packet in moved] == [1, 2]
    for n, variant, planted_packet in moved:
        with pytest.raises(AssertionError) as caught:
            assert record_problems(variant, planted_packet, n) == [], n
    with capsys.disabled():
        print(f"RED p6_scope {caught.type.__name__}")


def test_the_request_and_manifest_schemas_cite_the_2_0_3_pin() -> None:
    assert request_contract.EMS_PIN_2_0_3
    for path in (REQUEST_SCHEMA_PATH, MANIFEST_SCHEMA_PATH):
        text = _text(path)
        assert text == json.dumps(json.loads(text), indent=2, sort_keys=True) + "\n", path
        assert "EXPECTED_COUNTS_POST_CRITERIA" not in text, path
        comment = json.loads(text)["properties"]["ems_authority_pin"]["$comment"]
        assert "EMS_PIN_2_0_3" in comment, path
        assert "ems_v2_pin_split_retired_record.md" in comment, path


# ---------------------------------------------------------------------------------------------
# Plan 67-07 (SC3, R67-03, R67-09; D67-04, D67-08): one 2.0.3 pin governs control selection and
# applicability, and the committed record that retires WSPLIT-01.
# ---------------------------------------------------------------------------------------------

REQUEST_SOURCE_PATH: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "run_service_request.py"
RETIRED_RECORD_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "ems_v2" / "ems_v2_pin_split_retired_record.md"
)
HISTORY_RECORD: Final[str] = "docs/ems_v2/ems_v2_pin_split_record.md"
EVER01_RECORD: Final[str] = (
    ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/"
    "59-EVER01-RECORD.md"
)
P0: Final[str] = "bed63b0bfd852f8ff650ecaa330dcc268aa5b18d"
C67_R2: Final[str] = "e02f8faa8d1616d067b4b0473095ef56eed930fc"
C67_P: Final[str] = "321e9d0a4f41c13f6c511d1816d547e8911dfdf1"
PIN_SOURCE: Final[str] = "EMS_PIN_2_0_3"
# The six live names (R67-03), each with the index of EMS_PIN_2_0_3 it must read.
DERIVED_NAMES: Final[dict[str, int]] = {
    "AUTHORITY_PATH": 1,
    "CONFIRMED_EMS_COMMIT": 0,
    "CONFIRMED_AUTHORITY_BLOB": 2,
    "APPLICABILITY_EMS_COMMIT": 0,
    "APPLICABILITY_AUTHORITY_PATH": 1,
    "APPLICABILITY_AUTHORITY_BLOB": 2,
}
CONTROL_SELECTION_NAMES: Final[tuple[str, str, str]] = (
    "CONFIRMED_EMS_COMMIT",
    "AUTHORITY_PATH",
    "CONFIRMED_AUTHORITY_BLOB",
)
APPLICABILITY_FAMILY: Final[tuple[str, str, str]] = (
    "APPLICABILITY_EMS_COMMIT",
    "APPLICABILITY_AUTHORITY_PATH",
    "APPLICABILITY_AUTHORITY_BLOB",
)
PLANTED_TRIPLE: Final[tuple[str, str, str]] = (
    "0123456789abcdef0123456789abcdef01234567",
    "registry/planted_applicability_authority.json",
    "fedcba9876543210fedcba9876543210fedcba98",
)
RETIRED_HEADING: Final[str] = "# WSPLIT-01 retirement record (Phase 67)"
VERIFY_FIRST_HEADING: Final[str] = "## Verify-first condition"
SUPERSEDED_PROSE_HEADING: Final[str] = "## Superseded prose"


def _record_facts() -> tuple[str, ...]:
    """The `## Facts` lines of the retirement record, in order, from literals and the digest."""
    return (
        "retired: WSPLIT-01",
        "retired_by: v6.6 start ruling Q7; Phase 67",
        f"pin_commit: {NEW_COMMIT}",
        f"pin_path: {NEW_PATH}",
        f"pin_blob: {NEW_BLOB}",
        "pin_source: src/hayes_verify/run_service_request.py EMS_PIN_2_0_3",
        "governs: control selection (CONFIRMED_*, stage 2) and applicability (APPLICABILITY_*)",
        "profile: docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json",
        "profile_digest: " + request_contract.APPROVED_PROFILE_DIGEST,
        f"superseded_commit: {OLD_COMMIT}",
        f"superseded_path: {OLD_PATH}",
        f"superseded_blob: {OLD_BLOB}",
        "superseded_stop: SVC_EMS_PIN_SUPERSEDED",
        "demo1a_constants: unchanged at 62a8955 (DEMO-1A history, D67-04)",
        f"history_record: {HISTORY_RECORD} (unedited, D67-08)",
    )


def _assignments(tree: ast.Module) -> dict[str, list[ast.expr]]:
    """Every value assigned to a plain name anywhere in `tree`, by name."""
    found: dict[str, list[ast.expr]] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if node.value is not None:
                found.setdefault(node.target.id, []).append(node.value)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    found.setdefault(target.id, []).append(node.value)
    return found


def _is_pin_index(value: ast.expr, index: int) -> bool:
    return (
        isinstance(value, ast.Subscript)
        and isinstance(value.value, ast.Name)
        and value.value.id == PIN_SOURCE
        and isinstance(value.slice, ast.Constant)
        and type(value.slice.value) is int
        and value.slice.value == index
    )


def one_pin_problems(source: str) -> list[str]:
    """R67-03: `EMS_PIN_2_0_3` is assigned once, as a tuple of three strings, and each of the six
    live names is assigned once, as `EMS_PIN_2_0_3[i]`. One problem string per failed name."""
    assigned = _assignments(ast.parse(source))
    problems: list[str] = []
    pin = assigned.get(PIN_SOURCE, [])
    if not (
        len(pin) == 1
        and isinstance(pin[0], ast.Tuple)
        and len(pin[0].elts) == 3
        and all(
            isinstance(item, ast.Constant) and type(item.value) is str for item in pin[0].elts
        )
    ):
        problems.append(f"{PIN_SOURCE} is not assigned once as a tuple of three strings")
    for name, index in DERIVED_NAMES.items():
        values = assigned.get(name, [])
        if not (len(values) == 1 and _is_pin_index(values[0], index)):
            problems.append(f"{name} is not {PIN_SOURCE}[{index}]")
    return problems


def pin_string_counts(source: str) -> dict[str, int]:
    """How many string constants of `source` equal each 2.0.3 value."""
    nodes = [node for node in ast.walk(ast.parse(source)) if isinstance(node, ast.Constant)]
    return {
        value: sum(1 for node in nodes if node.value == value)
        for value in (NEW_COMMIT, NEW_PATH, NEW_BLOB)
    }


def _planted_namespace() -> dict:
    """The request module's source with the 2.0.3 triple replaced by `PLANTED_TRIPLE`, exec'd in
    a fresh namespace in memory; the imported module and every file are left as they are."""
    source = _text(REQUEST_SOURCE_PATH)
    for old, new in zip((NEW_COMMIT, NEW_PATH, NEW_BLOB), PLANTED_TRIPLE, strict=True):
        assert source.count(f'"{old}"') == 1, old
        source = source.replace(f'"{old}"', f'"{new}"')
    namespace: dict = {"__name__": "planted_run_service_request"}
    code = compile(source, "<planted run_service_request>", "exec")
    exec(code, namespace)  # noqa: S102 -- R67-03 rebinding leg, in memory only
    return namespace


def _superseded_citation() -> list[dict[str, str]]:
    return [
        {
            "blob": request_contract.SUPERSEDED_AUTHORITY_BLOB,
            "ems_commit": request_contract.SUPERSEDED_EMS_COMMIT,
            "path": request_contract.SUPERSEDED_AUTHORITY_PATH,
        }
    ]


def test_one_2_0_3_pin_governs_control_selection_and_applicability() -> None:
    """SC3 / R67-03: one source, read by both families. Leg 1 (AST): the six live names derive
    from `EMS_PIN_2_0_3` and each 2.0.3 string occurs once. Leg 2 (behaviour): a 2.0.3 request
    passes stage 2 and the entry's citation check accepts the 2.0.3 records and refuses the
    superseded set. Leg 3 (rebinding): a planted triple moves both families together."""
    source = _text(REQUEST_SOURCE_PATH)
    assert one_pin_problems(source) == []
    assert pin_string_counts(source) == {NEW_COMMIT: 1, NEW_PATH: 1, NEW_BLOB: 1}
    live = (NEW_COMMIT, NEW_PATH, NEW_BLOB)
    assert getattr(request_contract, PIN_SOURCE) == live
    assert tuple(getattr(request_contract, n) for n in CONTROL_SELECTION_NAMES) == live
    assert tuple(getattr(request_contract, n) for n in APPLICABILITY_FAMILY) == live
    # Leg 2: control selection (stage 2) and applicability (the entry's citation check).
    new_request = _request(NEW_COMMIT, NEW_PATH, NEW_BLOB)
    assert request_contract.check_profile_and_control_set(new_request) is None
    old_request = _request(OLD_COMMIT, NEW_PATH, NEW_BLOB)
    assert request_contract.check_profile_and_control_set(old_request) == SUPERSEDED
    assert _wanted() == [{"blob": NEW_BLOB, "ems_commit": NEW_COMMIT, "path": NEW_PATH}]
    records = _pinned_records()
    assert entry._pinned_records_bound(chain.record_bytes(records)) is True
    superseded = copy.deepcopy(records)
    for record in superseded.values():
        record["applicability_rule_citations"] = _superseded_citation()
    assert superseded != records
    assert entry._pinned_records_bound(chain.record_bytes(superseded)) is False
    # Leg 3: the module source with a planted triple, exec'd in memory.
    planted = _planted_namespace()
    assert planted[PIN_SOURCE] == PLANTED_TRIPLE
    assert tuple(planted[n] for n in CONTROL_SELECTION_NAMES) == PLANTED_TRIPLE
    assert tuple(planted[n] for n in APPLICABILITY_FAMILY) == PLANTED_TRIPLE
    planted_request = _request(*PLANTED_TRIPLE)
    assert planted["check_request"](planted_request) is None
    assert planted["check_profile_and_control_set"](planted_request) is None
    assert request_contract.check_profile_and_control_set(planted_request) == (
        "SVC_EMS_PIN_MISMATCH"
    )
    assert getattr(request_contract, PIN_SOURCE) == live


def test_the_one_pin_derivation_is_load_bearing() -> None:
    """One derived name re-literalised in an in-memory copy of the source gives exactly one AST
    problem, and its 2.0.3 string then occurs twice; nothing is written."""
    source = _text(REQUEST_SOURCE_PATH)
    assert one_pin_problems(source) == []
    derived = "CONFIRMED_EMS_COMMIT: Final[str] = EMS_PIN_2_0_3[0]"
    assert source.count(derived) == 1
    literal = source.replace(derived, f'CONFIRMED_EMS_COMMIT: Final[str] = "{NEW_COMMIT}"')
    assert literal != source
    assert one_pin_problems(literal) == ["CONFIRMED_EMS_COMMIT is not EMS_PIN_2_0_3[0]"]
    assert pin_string_counts(literal)[NEW_COMMIT] == 2
    assert one_pin_problems(source) == []


def _facts(text: str) -> list[str]:
    lines = text.split("\n")
    assert lines.count("## Facts") == 1, lines.count("## Facts")
    body: list[str] = []
    for line in lines[lines.index("## Facts") + 1 :]:
        if line.startswith(("## ", "# ")):
            break
        if line.strip():
            body.append(line)
    return body


def _history_blob(rev: str) -> bytes:
    return subprocess.run(
        ["git", "show", f"{rev}:{HISTORY_RECORD}"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        check=True,
    ).stdout


def test_the_wsplit_retirement_record_states_the_retirement() -> None:
    """SC3 / R67-09 / D67-08: the record's facts, in order; it cites checkpoint 2 and C67-P,
    keeps the verify-first condition with the EVER-01 record, and the history record is
    byte-unchanged since P0."""
    assert RETIRED_RECORD_PATH.is_file(), RETIRED_RECORD_PATH
    data = RETIRED_RECORD_PATH.read_bytes()
    assert b"\r" not in data
    text = data.decode("utf-8")
    lines = text.split("\n")
    assert lines[0] == RETIRED_HEADING
    assert _facts(text) == list(_record_facts())
    assert C67_R2 in text
    assert C67_P in text
    assert HISTORY_RECORD in text
    assert lines.count(VERIFY_FIRST_HEADING) == 1
    assert lines.count(SUPERSEDED_PROSE_HEADING) == 1
    assert EVER01_RECORD in text
    assert (REPO_ROOT / EVER01_RECORD).is_file()
    head = hashlib.sha256(_history_blob("HEAD")).hexdigest()
    assert head == hashlib.sha256(_history_blob(P0)).hexdigest()
    assert head == hashlib.sha256((REPO_ROOT / HISTORY_RECORD).read_bytes()).hexdigest()


# ---------------------------------------------------------------------------------------------
# Plan 67-14 (WR67-03; X67-23, X67-24, X67-25): the history record's enforced_by line names a
# test that 67-07 deleted; the retirement record discloses it, and this check keeps both true.
# ---------------------------------------------------------------------------------------------

DELETED_TEST: Final[str] = "test_each_pin_is_checked_in_its_own_place"
ENFORCED_BY_LINE: Final[str] = (
    "enforced_by: tests/test_run_service_entry_sources.py::" + DELETED_TEST
)
SUPERSEDING_TEST: Final[str] = "test_one_2_0_3_pin_governs_control_selection_and_applicability"
DISCLOSURE_TEST: Final[str] = "test_the_dangling_enforced_by_line_is_disclosed"
DANGLING_MARK: Final[str] = "Dangling enforcer (WR67-03, gap-closed under X67-23)."
REPIN_SOURCE_KEY: Final[str] = "tests/test_v67_repin.py"
PLANTED_SOURCE_KEY: Final[str] = "tests/fixtures/planted/test_planted.py"


def _defines(source: str, name: str) -> bool:
    """Whether `source` has a line `def <name>(` (leading spaces/tabs and `async ` allowed)."""
    pattern = r"^[ \t]*(?:async[ \t]+)?def[ \t]+" + re.escape(name) + r"[ \t]*\("
    return re.search(pattern, source, re.MULTILINE) is not None


def dangling_enforcer_problems(sources: dict[str, str], history: str, retired: str) -> list[str]:
    """WR67-03: no test source defines the deleted test, the history record carries the
    enforced_by line once, and the retirement record's superseded prose discloses it, naming the
    superseding test and this check, both of which `tests/test_v67_repin.py` defines."""
    problems: list[str] = []
    for path in sorted(sources):
        if _defines(sources[path], DELETED_TEST):
            problems.append(f"{path} defines {DELETED_TEST}")
    if history.split("\n").count(ENFORCED_BY_LINE) != 1:
        problems.append("the history record does not carry the enforced_by line once")
    lines = retired.split("\n")
    if lines.count(SUPERSEDED_PROSE_HEADING) != 1:
        problems.append("the retirement record has no single superseded-prose section")
        return problems
    prose = "\n".join(lines[lines.index(SUPERSEDED_PROSE_HEADING) + 1 :])
    phrases = (
        DANGLING_MARK,
        f"`{ENFORCED_BY_LINE}`",
        REPIN_SOURCE_KEY + "::" + SUPERSEDING_TEST,
        REPIN_SOURCE_KEY + "::" + DISCLOSURE_TEST,
    )
    for phrase in phrases:
        if phrase not in prose:
            problems.append(f"the superseded prose does not name {phrase}")
    repin = sources.get(REPIN_SOURCE_KEY, "")
    for name in (SUPERSEDING_TEST, DISCLOSURE_TEST):
        if not _defines(repin, name):
            problems.append(f"{REPIN_SOURCE_KEY} does not define {name}")
    return problems


def _test_sources() -> dict[str, str]:
    """Every top-level tests/*.py file (tracked or not) and every tracked tests/**/*.py file (a
    git pathspec `*` also matches `/`), by repository path, read from the working tree. A tracked
    path missing from the working tree raises (fail-closed)."""
    top = {"tests/" + path.name for path in sorted((REPO_ROOT / "tests").glob("*.py"))}
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--", "tests/*.py"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        check=True,
    ).stdout
    tracked = {item.decode("utf-8") for item in listed.split(b"\0") if item}
    return {
        path: (REPO_ROOT / path).read_bytes().decode("utf-8", "replace")
        for path in sorted(top | tracked)
    }


def _dangling_inputs() -> tuple[dict[str, str], str, str]:
    return _test_sources(), _text(REPO_ROOT / HISTORY_RECORD), _text(RETIRED_RECORD_PATH)


def test_the_dangling_enforced_by_line_is_disclosed() -> None:
    """WR67-03 (X67-24): the deleted test is absent everywhere under tests/, the history record
    keeps its enforced_by line once, and the retirement record discloses that line as dangling.
    The source set reaches nested tracked files below tests/fixtures/ (X67-25)."""
    sources, history, retired = _dangling_inputs()
    assert dangling_enforcer_problems(sources, history, retired) == []
    nested = [key for key in sources if key.startswith("tests/fixtures/") and key.count("/") >= 3]
    assert nested, sorted(sources)


def test_the_dangling_enforced_by_check_is_load_bearing() -> None:
    """Five planted in-memory variants of the real inputs each give exactly their one named
    problem; nothing is written."""
    sources, history, retired = _dangling_inputs()
    assert dangling_enforcer_problems(sources, history, retired) == []
    # 1: a nested planted source defines the deleted test (X67-25).
    assert PLANTED_SOURCE_KEY not in sources
    planted = dict(sources)
    planted[PLANTED_SOURCE_KEY] = f"def {DELETED_TEST}() -> None:\n    pass\n"
    assert dangling_enforcer_problems(planted, history, retired) == [
        f"{PLANTED_SOURCE_KEY} defines {DELETED_TEST}"
    ]
    # 2: the disclosure mark removed from the retirement record.
    assert retired.count(DANGLING_MARK) == 1
    unmarked = retired.replace(DANGLING_MARK, "")
    assert dangling_enforcer_problems(sources, history, unmarked) == [
        f"the superseded prose does not name {DANGLING_MARK}"
    ]
    # 3: the enforced_by line removed from the history record.
    assert history.split("\n").count(ENFORCED_BY_LINE) == 1
    no_line = "\n".join(line for line in history.split("\n") if line != ENFORCED_BY_LINE)
    assert dangling_enforcer_problems(sources, no_line, retired) == [
        "the history record does not carry the enforced_by line once"
    ]
    # 4: the superseding test's def line renamed in the repin source.
    superseding_def = f"def {SUPERSEDING_TEST}("
    assert sources[REPIN_SOURCE_KEY].count(superseding_def) == 1
    renamed = dict(sources)
    renamed[REPIN_SOURCE_KEY] = sources[REPIN_SOURCE_KEY].replace(
        superseding_def, f"def {SUPERSEDING_TEST}_renamed("
    )
    assert dangling_enforcer_problems(renamed, history, retired) == [
        f"{REPIN_SOURCE_KEY} does not define {SUPERSEDING_TEST}"
    ]
    # 5: the backticked enforced_by phrase removed from the disclosure (X67-24, X67-25).
    backticked = f"`{ENFORCED_BY_LINE}`"
    assert backticked in retired
    unnamed = retired.replace(backticked, "")
    assert dangling_enforcer_problems(sources, history, unnamed) == [
        f"the superseded prose does not name {backticked}"
    ]
