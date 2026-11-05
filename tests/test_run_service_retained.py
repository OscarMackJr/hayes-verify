"""D45-01, D45-02, D45-05..07: stage 1 retains six responses and stage 2 verifies them purely.

What this proves.
* Stage 1 (`tests/run_service_retained_stage1.py`) drives the byte-pinned `make_fetch` with an
  injected `RecordedOpener` under the network block and retains `RESP-0001` to `RESP-0006` with
  their bodies (LIVE-01).
* The retained set digest is deterministic, is pinned to a literal, and moves when a byte of any of
  the four file kinds moves (D45-07, R45 Q1).
* Both digest equalities hold on a good set (D45-02): the stored body equals its recorded digest,
  and the decoded content hashes to the digest the fixture-run code derives from the stored
  record; the two digests are never equated.
* The hand-written base64 decoder agrees with the standard library, including on malformed input.
* Only S033, S039 and S042 are served from retained responses; every other record stays
  `FIXTURE_SUPPLIED` (D45-05), and no credential reaches the set.

What this does not prove. Refusals are `tests/test_run_service_retained_refusals.py`; the module's
purity is `tests/test_run_service_retained_closure.py`. Nothing here reaches a network: the corpus
is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30 synthetic corpus (its own
`$comment`: authored for fixture use only, never a live capture). The origin label
`RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and is
never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained.py
"""

from __future__ import annotations

import base64
import binascii
import hashlib
import json
import random
from pathlib import Path

import demo1b_recorded_github as double
import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as measurement
import pytest
import run_service_retained_stage1 as stage1

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as run_entry
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_retained as retained
from hayes_verify.aa4_run_record_sink import serialize_record

REPO_ROOT = Path(__file__).resolve().parent.parent

REPOSITORY_URL = "https://api.github.com/repos/oscarmackjr-twg/RiskMVP"
BLOB_URL = REPOSITORY_URL + "/git/blobs/c7dc17de37b9fdee9a4c9662acea8c1cc3a614b3"
RESPONSE_URLS = (
    REPOSITORY_URL,
    REPOSITORY_URL + "/commits/42aa362c76980a934fbaa470e603b48c7ef4b0b7",
    REPOSITORY_URL + "/git/trees/a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1?recursive=1",
    BLOB_URL,
    BLOB_URL,
    BLOB_URL,
)
ARTIFACT_IDS = ["RESP-0001", "RESP-0002", "RESP-0003", "RESP-0004", "RESP-0005", "RESP-0006"]
CI_TEXT = (
    "name: ci\non: [push]\njobs:\n  build:\n    runs-on: ubuntu-latest\n    steps:\n"
    "      - uses: actions/checkout@v4\n"
)
BASE_DIGEST = "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
RESP_0004_BODY_SHA256 = "56e756d37fe0c3342581da0a7671f451c5ba4739a35f8c5db66cc16423749429"
MATERIALISED_SHA256 = "cd3baac804730907ef6acc9455894090d94a837dba2613e5e50eb5a6a1578395"
INDEX_SHA256 = "e3b4c84bc8a449d5a3b9d25c708d64d8ecf0fce2a33508f640e4620e8790b3a7"
SET_SHA256 = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
PACKAGE_SHA256 = "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
RETAINED_IDS = ["EV-0017", "EV-0019", "EV-0020"]


def _sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _json_of(path: Path) -> object:
    return json.loads(path.read_bytes().decode("utf-8"))


@pytest.fixture(scope="module")
def real_records() -> dict:
    profile = measurement.approved_profile(repository_root=measurement.REPO_ROOT)
    return seam.ems_authority_records(gate.real_applicability_records(profile))


def test_stage_one_retains_every_response_with_its_content(tmp_path: Path) -> None:
    built = stage1.build_retained_set(tmp_path / "set")
    assert built["artifact_ids"] == ARTIFACT_IDS
    corpus = {entry["url"]: entry for entry in double.load_corpus()["responses"]}
    folder = tmp_path / "set" / "retained_responses"
    assert sorted(path.name for path in folder.iterdir()) == sorted(
        f"{artifact_id}.{kind}" for artifact_id in ARTIFACT_IDS for kind in ("body", "json")
    )
    for artifact_id, url in zip(ARTIFACT_IDS, RESPONSE_URLS):
        body = (folder / f"{artifact_id}.body").read_bytes()
        record = _json_of(folder / f"{artifact_id}.json")
        assert body == double.body_bytes(corpus[url]["body"])
        assert record["url"] == url
        assert record["body_sha256"] == hashlib.sha256(body).hexdigest()
        assert record["body_byte_count"] == len(body)
    requests = built["opener_requests"]
    assert [(method, url) for method, url, _auth in requests] == [
        ("GET", url) for url in RESPONSE_URLS
    ]
    assert all(authorization is not None for _method, _url, authorization in requests)


def test_the_retained_set_digest_is_deterministic_and_pinned(tmp_path: Path) -> None:
    first = stage1.build_retained_set(tmp_path / "one")["root"]
    second = stage1.build_retained_set(tmp_path / "two")["root"]
    assert retained.retained_set_sha256(first) == retained.retained_set_sha256(second)
    assert retained.retained_set_sha256(first) == SET_SHA256
    assert _sha256_of(first / "retained_index.json") == INDEX_SHA256
    assert _sha256_of(first / "materialised" / "manifest.json") == MATERIALISED_SHA256
    assert _sha256_of(second / "retained_index.json") == INDEX_SHA256
    assert _sha256_of(second / "materialised" / "manifest.json") == MATERIALISED_SHA256


def test_every_file_kind_changes_the_set_digest(tmp_path: Path) -> None:
    root = stage1.build_retained_set(tmp_path / "set")["root"]
    pristine = retained.retained_set_sha256(root)
    assert pristine == SET_SHA256
    for relative in (
        "retained_responses/RESP-0001.body",
        "retained_responses/RESP-0001.json",
        "retained_index.json",
        "materialised/manifest.json",
    ):
        path = root / relative
        original = path.read_bytes()
        path.write_bytes(original + b" ")
        try:
            assert retained.retained_set_sha256(root) != pristine, relative
        finally:
            path.write_bytes(original)
        assert retained.retained_set_sha256(root) == pristine, relative


def test_retained_body_digest_equals_stored_bytes(tmp_path: Path) -> None:
    root = stage1.build_retained_set(tmp_path / "set")["root"]
    folder = root / "retained_responses"
    for artifact_id in ARTIFACT_IDS:
        record = _json_of(folder / f"{artifact_id}.json")
        stored = (folder / f"{artifact_id}.body").read_bytes()
        assert hashlib.sha256(stored).hexdigest() == record["body_sha256"], artifact_id
    assert _json_of(folder / "RESP-0004.json")["body_sha256"] == RESP_0004_BODY_SHA256


def test_decoded_content_digest_equals_the_record(tmp_path: Path) -> None:
    built = stage1.build_retained_set(tmp_path / "set")
    root = built["root"]
    view = retained.verify_retained_set(root, built["base_manifest"])
    stored = _json_of(root / "materialised" / "manifest.json")
    by_id = {entry["evidence_record_id"]: entry for entry in stored["records"]}
    folder = root / "retained_responses"
    seen = 0
    for entry in view["origins"]:
        if entry["origin"] != "RETAINED_GITHUB_RESPONSE":
            continue
        seen += 1
        body = _json_of(folder / f"{entry['artifact_id']}.body")
        decoded = retained.decode_base64(body["content"])
        assert decoded is not None
        record_digest = fixture_run._plain_record(by_id[entry["evidence_record_id"]])
        assert hashlib.sha256(decoded).hexdigest() == record_digest["content_sha256"]
        assert decoded.decode("utf-8") == CI_TEXT
        provenance = _json_of(folder / f"{entry['artifact_id']}.json")
        assert hashlib.sha256(decoded).hexdigest() != provenance["body_sha256"]
    assert seen == 3


def _reference_decode(text: str) -> bytes | None:
    """The standard library's answer, with the re-encoding check that makes it strict."""
    joined = text.replace("\n", "")
    try:
        data = base64.b64decode(joined, validate=True)
    except (ValueError, binascii.Error):
        return None
    return data if base64.b64encode(data).decode("ascii") == joined else None


def test_the_base64_decoder_agrees_with_the_standard_library(tmp_path: Path) -> None:
    corpus = double.load_corpus()["responses"]
    contents = [
        entry["body"]["content"]
        for entry in corpus
        if isinstance(entry["body"], dict) and "content" in entry["body"]
    ]
    assert len(contents) == 2
    for content in contents:
        assert retained.decode_base64(content) == _reference_decode(content)
        assert retained.decode_base64(content) is not None
    generator = random.Random(45)
    encoded = []
    for _ in range(256):
        data = bytes(generator.randrange(256) for _ in range(generator.randrange(0, 201)))
        text = base64.b64encode(data).decode("ascii")
        assert retained.decode_base64(text) == data
        encoded.append(text)
    malformed = ["A", "AB", "ABC", "A===", "====", "QR==", "QUF=", "QQ=", "QQ==QQ==", "QQ=A"]
    accent = chr(0xE9)
    malformed += ["QU Fb", "QUFb\t", "QUF-", "QUF_", "QUF" + accent, chr(0xC0) * 4]
    malformed += ["QQ\n==", "Q\nQ=\n="]
    for text in encoded:
        if len(text) < 4:
            continue
        position = generator.randrange(len(text))
        for replacement in ("!", "=", "-", " ", accent):
            malformed.append(text[:position] + replacement + text[position + 1 :])
        malformed.append(text + "=")
        malformed.append(text[:-1])
    assert len(malformed) > 300
    refused = 0
    for text in malformed:
        expected = _reference_decode(text)
        assert retained.decode_base64(text) == expected, repr(text)
        refused += expected is None
    assert refused > 100
    assert retained.decode_base64("QQ==") == b"A"
    assert retained.decode_base64("QR==") is None
    assert retained.decode_base64("") == b""


def test_verify_returns_the_set_view(tmp_path: Path, real_records: dict) -> None:
    built = stage1.build_retained_set(tmp_path / "set")
    view = retained.verify_retained_set(built["root"], built["base_manifest"])
    assert view["retained_set_sha256"] == SET_SHA256
    assert view["materialised_manifest_sha256"] == MATERIALISED_SHA256
    assert view["target"] == {
        "repository_name": "oscarmackjr-twg/RiskMVP",
        "commit_sha": "42aa362c76980a934fbaa470e603b48c7ef4b0b7",
    }
    assert len(view["origins"]) == 24
    assert [
        entry["evidence_record_id"]
        for entry in view["origins"]
        if entry["origin"] == "RETAINED_GITHUB_RESPONSE"
    ] == RETAINED_IDS
    assert view["materialised_directory"] == built["root"] / "materialised"
    document = fixture_run.build_document(
        fixture_directory=view["materialised_directory"],
        applicability_records=real_records,
        repository_root=REPO_ROOT,
    )
    assert document["record_kind"] == "DEMO3_FIXTURE_RUN_PACKAGE"
    assert document["bindings"]["fixture_corpus_sha256"] == MATERIALISED_SHA256
    assert hashlib.sha256(serialize_record(document).encode("utf-8")).hexdigest() == PACKAGE_SHA256


def test_the_four_supplied_classes_and_the_other_blob_slots_stay_fixture_supplied(
    tmp_path: Path,
) -> None:
    built = stage1.build_retained_set(tmp_path / "set")
    view = retained.verify_retained_set(built["root"], built["base_manifest"])
    origins = {entry["evidence_record_id"]: entry for entry in view["origins"]}
    classes = {
        entry["evidence_record_id"]: entry["evidence_source_class"]
        for entry in built["base_manifest"]["supplied"]
    }
    assert classes == {
        "EV-0016": "EMS_SERVICE_EVIDENCE",
        "EV-0021": "EMS_ORGANIZATIONAL_EVIDENCE",
        "EV-0022": "EMS_APPLICATION_EVIDENCE",
        "EV-0023": "EMS_EMS_EVIDENCE",
    }
    for record_id in ("EV-0016", "EV-0021", "EV-0022", "EV-0023", "EV-0003", "EV-0009"):
        entry = origins[record_id]
        assert entry["origin"] == "FIXTURE_SUPPLIED", record_id
        assert entry["artifact_id"] is None and entry["body_sha256"] is None, record_id
        assert entry["fixture_corpus_sha256"] == BASE_DIGEST, record_id
    assert origins["EV-0003"]["slot_id"] == "S011_CODEOWNERS_BLOB"
    assert origins["EV-0009"]["slot_id"] == "S017_STANDARD_BLOB"
    stored = _json_of(view["materialised_directory"] / "manifest.json")
    assert stored["supplied"] == built["base_manifest"]["supplied"]
    retained_sources = {
        entry["evidence_record_id"]: entry["source"]
        for entry in stored["records"]
        if entry["source"].startswith("fixture:retained/")
    }
    assert retained_sources == {
        "EV-0017": "fixture:retained/s033_workflow_blob/RESP-0004",
        "EV-0019": "fixture:retained/s039_workflow_blob/RESP-0005",
        "EV-0020": "fixture:retained/s042_workflow_blob/RESP-0006",
    }


def test_no_token_reaches_the_retained_set(tmp_path: Path) -> None:
    root = stage1.build_retained_set(tmp_path / "set")["root"]
    forbidden = (
        double.SYNTHETIC_CLASSIC_TOKEN.encode("ascii"),
        ("gh" + "p_").encode("ascii"),
        ("github" + "_pat_").encode("ascii"),
        ("SYNTHETIC0NOT" + "0REAL0").encode("ascii"),
        ("Author" + "ization").encode("ascii"),
        b"Bearer",
    )
    files = [path for path in sorted(root.rglob("*")) if path.is_file()]
    assert len(files) == 14
    for path in files:
        data = path.read_bytes()
        for needle in forbidden:
            assert needle not in data, (path.name, needle[:4])


# ---------------------------------------------------------------------------------------------
# D49-11 (HRET-03): CR45-I1, CR45-I2 and CR45R3-I2
# ---------------------------------------------------------------------------------------------

DECODE_BASE64_NEWLINE_SENTENCE = (
    'A `\\n` is removed wherever it occurs, so `"QQ=\\n="` decodes and a text of only newlines'
    " decodes to empty bytes (CR45-I1)."
)


def _rewrite_index_version(root: Path, version: object) -> None:
    path = root / retained.INDEX_NAME
    index = json.loads(path.read_bytes().decode("utf-8"))
    index["schema_version"] = version
    path.write_bytes(chain.record_bytes(index))


def _index_cause(root: Path, base: dict) -> str | None:
    try:
        retained.verify_retained_set(root, base)
    except retained.RetainedSetRefusedError as refusal:
        return refusal.code
    return None


def test_decode_base64_accepts_a_newline_at_any_position() -> None:
    """CR45-I1, D49-11: a newline is removed at any position, and the docstring says so."""
    for text in ("QQ==", "QQ=\n=", "\nQQ==", "Q\nQ==", "QQ==\n"):
        assert retained.decode_base64(text) == b"A", repr(text)
    assert retained.decode_base64("\n\n\n") == b""
    assert DECODE_BASE64_NEWLINE_SENTENCE in " ".join(retained.decode_base64.__doc__.split())


def test_an_index_schema_version_must_be_the_int_one(tmp_path: Path) -> None:
    """CR45-I2, D49-11: an index `schema_version` of `true` or `1.0` (each `== 1`) is
    RETAINED_SET_UNREADABLE; the untouched set, with the int 1, verifies."""
    for name, version in (("true", True), ("float", 1.0)):
        built = stage1.build_retained_set(tmp_path / name)
        root, base = built["root"], built["base_manifest"]
        assert _index_cause(root, base) is None, name
        _rewrite_index_version(root, version)
        planted = json.loads((root / retained.INDEX_NAME).read_bytes().decode("utf-8"))
        assert planted["schema_version"] == 1 and type(planted["schema_version"]) is not int, name
        assert _index_cause(root, base) == "RETAINED_SET_UNREADABLE", name


def test_the_index_version_type_check_is_load_bearing(tmp_path: Path) -> None:
    """S9: with `_index_shape_ok` rebound to a wrapper that coerces a `== 1` version to the int 1
    before the real check, the `true` index verifies; restored, it is refused again."""
    built = stage1.build_retained_set(tmp_path / "set")
    root, base = built["root"], built["base_manifest"]
    _rewrite_index_version(root, True)
    assert _index_cause(root, base) == "RETAINED_SET_UNREADABLE"
    real = retained._index_shape_ok

    def coerced(index: object) -> bool:
        if type(index) is dict and index.get("schema_version") == 1:
            index = {**index, "schema_version": 1}
        return real(index)

    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(retained, "_index_shape_ok", coerced)
        assert _index_cause(root, base) is None
    finally:
        disarm.undo()
    assert _index_cause(root, base) == "RETAINED_SET_UNREADABLE"


def test_the_replay_docstring_limits_the_null_binding_rule() -> None:
    """CR45R3-I2, D49-11: the `replay` docstring scopes the null-binding rule to SEALED and FAILED.
    The BLOCKED evidence is `test_a_blocked_retained_replay_is_not_guarded`
    (`tests/test_run_service_retained_gaps_two.py`): a BLOCKED replay is unchanged."""
    assert "(SEALED and FAILED only)" in run_entry.replay.__doc__
