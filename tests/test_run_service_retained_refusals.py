"""D45-02, D45-05, D45-06: every refusal of the retained path has its own code and its own proof.

What this proves.
* Each of the fourteen cause codes (`RETAINED_*`) is reached by a plant built in memory or under
  `tmp_path` from a fresh stage-1 set, and each plant is refused with exactly its code.
* A record presented as retained with no retained response is refused (SC2), a blob that is not
  UTF-8 is refused with its own code and never coerced (D45-02), a slot the written-down rule does
  not derive is refused (D45-05), and the acceptance target must equal the retained target
  (D45-06).
* Fourteen `test_<predicate>_is_load_bearing` tests (S10): the planted case is refused with its
  code; a second `pytest.MonkeyPatch()` rebinds the one predicate on the module to a function that
  returns True and the same case is not refused with that code; the patch is undone in `finally`
  and the case is refused again. No tracked file is edited to disarm anything.

What this does not prove. It does not judge the digests of a good set (that is
`tests/test_run_service_retained.py`) or the module's purity
(`tests/test_run_service_retained_closure.py`). The package in the binding test is the one field
the helper reads (`bindings.fixture_corpus_sha256`), not a built document. The corpus under every
plant is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30 synthetic corpus
(its own `$comment`: authored for fixture use only, never a live capture); the origin label
`RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and is
never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_refusals.py
"""

from __future__ import annotations

import base64
import copy
import hashlib
import itertools
import json
from collections.abc import Callable
from pathlib import Path

import pytest
import run_service_retained_stage1 as stage1
from test_run_service_store import _make_junction, _remove_registered_links

from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_retained as retained

CI_BLOB_SHA = "c7dc17de37b9fdee9a4c9662acea8c1cc3a614b3"
BASE_DIGEST = "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
MATERIALISED_SHA256 = "cd3baac804730907ef6acc9455894090d94a837dba2613e5e50eb5a6a1578395"
SET_SHA256 = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
GOOD_REQUEST = {
    "target_repository": "https://github.com/oscarmackjr-twg/RiskMVP",
    "commit_sha": "42aa362c76980a934fbaa470e603b48c7ef4b0b7",
}

_LINKS: list[Path] = []
_COUNTER = itertools.count(1)


@pytest.fixture(autouse=True)
def _remove_links():
    yield
    _remove_registered_links(_LINKS)


# ---------------------------------------------------------------------------------------------
# Plant helpers
# ---------------------------------------------------------------------------------------------


def _fresh(tmp_path: Path, name: str | None = None) -> tuple[Path, dict]:
    built = stage1.build_retained_set(tmp_path / (name or f"set-{next(_COUNTER)}"))
    return built["root"], built["base_manifest"]


def _cause(root: Path, base: dict) -> str | None:
    try:
        retained.verify_retained_set(root, base)
    except retained.RetainedSetRefusedError as refusal:
        return refusal.code
    return None


def _canonical(document: object) -> bytes:
    return chain.record_bytes(document)


def _load(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def _index_path(root: Path) -> Path:
    return root / "retained_index.json"


def _manifest_path(root: Path) -> Path:
    return root / "materialised" / "manifest.json"


def _reseal(root: Path, index: dict, materialised: dict) -> None:
    """Write a materialised manifest and an index that names its digest: a consistent plant."""
    data = _canonical(materialised)
    _manifest_path(root).write_bytes(data)
    index["materialised_manifest_sha256"] = hashlib.sha256(data).hexdigest()
    _index_path(root).write_bytes(_canonical(index))


def _entry(index: dict, record_id: str) -> dict:
    return next(item for item in index["records"] if item["evidence_record_id"] == record_id)


def _record(manifest: dict, record_id: str) -> dict:
    return next(item for item in manifest["records"] if item["evidence_record_id"] == record_id)


def _make_fixture_entry(index: dict, record_id: str) -> None:
    entry = _entry(index, record_id)
    entry["origin"] = "FIXTURE_SUPPLIED"
    entry["artifact_id"] = None
    entry["body_sha256"] = None
    entry["fixture_corpus_sha256"] = BASE_DIGEST


def _replace_body(root: Path, artifact_id: str, body: dict) -> str:
    """Replace one stored body and rewrite its provenance record to match; return the digest."""
    folder = root / "retained_responses"
    data = (json.dumps(body, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (folder / f"{artifact_id}.body").write_bytes(data)
    provenance = _load(folder / f"{artifact_id}.json")
    provenance["body_sha256"] = hashlib.sha256(data).hexdigest()
    provenance["body_byte_count"] = len(data)
    text = json.dumps(provenance, indent=2, sort_keys=True) + "\n"
    (folder / f"{artifact_id}.json").write_bytes(text.encode("utf-8"))
    return provenance["body_sha256"]


def _blob_body(content: bytes) -> dict:
    return {
        "content": base64.b64encode(content).decode("ascii"),
        "encoding": "base64",
        "sha": CI_BLOB_SHA,
        "size": len(content),
    }


# ---------------------------------------------------------------------------------------------
# Plants: each returns a zero-argument case that reports the cause the set is refused with
# ---------------------------------------------------------------------------------------------

Case = Callable[[], "str | None"]


def _plant_tampered_body(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    path = root / "retained_responses" / "RESP-0002.body"
    path.write_bytes(path.read_bytes() + b" ")
    return lambda: _cause(root, base)


def _plant_gap(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    (root / "retained_responses" / "RESP-0003.body").unlink()
    (root / "retained_responses" / "RESP-0003.json").unlink()
    return lambda: _cause(root, base)


def _plant_extra_file(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    (root / "extra.txt").write_bytes(b"x")
    return lambda: _cause(root, base)


def _plant_record_without_response(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    index = _load(_index_path(root))
    _entry(index, "EV-0017")["artifact_id"] = "RESP-0009"
    _index_path(root).write_bytes(_canonical(index))
    return lambda: _cause(root, base)


def _plant_unbound(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    index = _load(_index_path(root))
    materialised = _load(_manifest_path(root))
    _make_fixture_entry(index, "EV-0020")
    original = _record(base, "EV-0020")
    materialised["records"] = [
        copy.deepcopy(original) if item["evidence_record_id"] == "EV-0020" else item
        for item in materialised["records"]
    ]
    _reseal(root, index, materialised)
    return lambda: _cause(root, base)


def _plant_not_utf8(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    index = _load(_index_path(root))
    _entry(index, "EV-0017")["body_sha256"] = _replace_body(
        root, "RESP-0004", _blob_body(b"\xff\xfe")
    )
    _index_path(root).write_bytes(_canonical(index))
    return lambda: _cause(root, base)


def _plant_blob_sha(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    index = _load(_index_path(root))
    _entry(index, "EV-0017")["body_sha256"] = _replace_body(
        root, "RESP-0004", _blob_body(b"changed\n")
    )
    _index_path(root).write_bytes(_canonical(index))
    return lambda: _cause(root, base)


def _plant_slot_not_workflow(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    index = _load(_index_path(root))
    materialised = _load(_manifest_path(root))
    provenance = _load(root / "retained_responses" / "RESP-0004.json")
    ci_text = _record(materialised, "EV-0017")["content_text"]
    _make_fixture_entry(index, "EV-0017")
    materialised["records"] = [
        copy.deepcopy(_record(base, "EV-0017")) if item["evidence_record_id"] == "EV-0017" else item
        for item in materialised["records"]
    ]
    codeowners = _entry(index, "EV-0003")
    codeowners["origin"] = "RETAINED_GITHUB_RESPONSE"
    codeowners["artifact_id"] = "RESP-0004"
    codeowners["body_sha256"] = provenance["body_sha256"]
    codeowners["fixture_corpus_sha256"] = None
    stored = _record(materialised, "EV-0003")
    stored["content_text"] = ci_text
    stored["source"] = "fixture:retained/s011_codeowners_blob/RESP-0004"
    _reseal(root, index, materialised)
    return lambda: _cause(root, base)


def _plant_tree_path(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    body = _load(root / "retained_responses" / "RESP-0003.body")
    for node in body["tree"]:
        if node["path"] == ".github/workflows/ci.yml":
            node["path"] = "README.md"
    _replace_body(root, "RESP-0003", body)
    return lambda: _cause(root, base)


def _plant_changed_text(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    materialised = _load(_manifest_path(root))
    _record(materialised, "EV-0017")["content_text"] += "# edited\n"
    _manifest_path(root).write_bytes(_canonical(materialised))
    return lambda: _cause(root, base)


def _plant_unrelated_field(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    materialised = _load(_manifest_path(root))
    materialised["fixture_id"] = "DEMO3_FIXTURE_RUN_CLEAN_EDITED"
    _manifest_path(root).write_bytes(_canonical(materialised))
    return lambda: _cause(root, base)


def _plant_other_base(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    other = copy.deepcopy(base)
    other["fixture_id"] = "DEMO3_FIXTURE_RUN_CLEAN_OTHER"
    return lambda: _cause(root, other)


def _plant_stray_retained_source(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    materialised = _load(_manifest_path(root))
    _record(materialised, "EV-0003")["source"] = "fixture:retained/s011_codeowners_blob/RESP-0004"
    _manifest_path(root).write_bytes(_canonical(materialised))
    return lambda: _cause(root, base)


def _plant_foreign_target(tmp_path: Path) -> Case:
    root, base = _fresh(tmp_path)
    request = dict(GOOD_REQUEST, target_repository="https://github.com/oscarmackjr-twg/Other")
    return lambda: retained.acceptance_problem(root, base, request)


def _plant_wrong_set_digest(tmp_path: Path) -> Case:
    root, _base = _fresh(tmp_path)
    manifest = {"retained_set_sha256": "0" * 64, "fixture_corpus_sha256": BASE_DIGEST}
    package = {"bindings": {"fixture_corpus_sha256": MATERIALISED_SHA256}}
    return lambda: retained.package_binding_problem(manifest, package, root)


def _plant_wrong_package_binding(tmp_path: Path) -> Case:
    root, _base = _fresh(tmp_path)
    manifest = {"retained_set_sha256": SET_SHA256, "fixture_corpus_sha256": BASE_DIGEST}
    package = {"bindings": {"fixture_corpus_sha256": "1" * 64}}
    return lambda: retained.package_binding_problem(manifest, package, root)


# ---------------------------------------------------------------------------------------------
# One plant, one code
# ---------------------------------------------------------------------------------------------


def test_a_tampered_body_is_refused(tmp_path: Path) -> None:
    assert _plant_tampered_body(tmp_path)() == "RETAINED_BODY_DIGEST_MISMATCH"
    root, base = _fresh(tmp_path, "flipped")
    path = root / "retained_responses" / "RESP-0001.body"
    data = bytearray(path.read_bytes())
    data[10] = data[10] ^ 1
    path.write_bytes(bytes(data))
    assert _cause(root, base) == "RETAINED_BODY_DIGEST_MISMATCH"


def test_a_missing_response_pair_breaks_contiguity(tmp_path: Path) -> None:
    assert _plant_gap(tmp_path)() == "RETAINED_RESPONSE_NOT_CONTIGUOUS"
    root, base = _fresh(tmp_path, "half")
    (root / "retained_responses" / "RESP-0006.body").unlink()
    assert _cause(root, base) == "RETAINED_RESPONSE_NOT_CONTIGUOUS"
    with pytest.raises(retained.RetainedSetRefusedError) as raised:
        retained.retained_set_sha256(root)
    assert raised.value.code == "RETAINED_RESPONSE_NOT_CONTIGUOUS"


def test_an_extra_file_or_a_link_in_the_set_is_refused(tmp_path: Path) -> None:
    for place in ("", "retained_responses", "materialised"):
        root, base = _fresh(tmp_path, "extra_" + (place or "root"))
        (root / place / "extra.txt").write_bytes(b"x")
        assert _cause(root, base) == "RETAINED_SET_UNREADABLE", place
        with pytest.raises(retained.RetainedSetRefusedError) as raised:
            retained.retained_set_sha256(root)
        assert raised.value.code == "RETAINED_SET_UNREADABLE", place
    root, base = _fresh(tmp_path, "linked")
    moved = tmp_path / "moved_materialised"
    (root / "materialised").rename(moved)
    _make_junction(moved, root / "materialised", registry=_LINKS)
    assert _cause(root, base) == "RETAINED_SET_UNREADABLE"


def test_a_planted_record_with_no_retained_response_is_refused(tmp_path: Path) -> None:
    assert _plant_record_without_response(tmp_path)() == "RETAINED_RECORD_WITHOUT_RESPONSE"
    assert _plant_stray_retained_source(tmp_path)() == "RETAINED_RECORD_WITHOUT_RESPONSE"


def test_an_unbound_blob_response_is_refused(tmp_path: Path) -> None:
    assert _plant_unbound(tmp_path)() == "RETAINED_RESPONSE_UNBOUND"


def test_a_non_utf8_blob_is_refused_with_its_own_code(tmp_path: Path) -> None:
    assert _plant_not_utf8(tmp_path)() == "RETAINED_CONTENT_NOT_UTF8"
    assert base64.b64encode(b"\xff\xfe").decode("ascii") == "//4="


def test_a_blob_whose_sha_differs_is_refused(tmp_path: Path) -> None:
    assert _plant_blob_sha(tmp_path)() == "RETAINED_BLOB_SHA_MISMATCH"


def test_the_slot_derivation_is_written_down(tmp_path: Path) -> None:
    assert _plant_slot_not_workflow(tmp_path)() == "RETAINED_SLOT_NOT_DERIVED"
    assert _plant_tree_path(tmp_path)() == "RETAINED_SLOT_NOT_DERIVED"


def test_a_changed_materialised_record_is_refused(tmp_path: Path) -> None:
    assert _plant_changed_text(tmp_path)() == "RETAINED_CONTENT_DIGEST_MISMATCH"
    assert _plant_unrelated_field(tmp_path)() == "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
    assert _plant_other_base(tmp_path)() == "RETAINED_BASE_FIXTURE_DIFFERS"


def test_the_acceptance_target_must_equal_the_retained_target(tmp_path: Path) -> None:
    root, base = _fresh(tmp_path)
    assert retained.acceptance_problem(root, base, GOOD_REQUEST) is None
    url = GOOD_REQUEST["target_repository"]
    variants = (
        dict(GOOD_REQUEST, target_repository="https://github.com/oscarmackjr-twg/OtherRepository"),
        dict(GOOD_REQUEST, commit_sha="0" * 40),
        dict(GOOD_REQUEST, target_repository=url + "/"),
        dict(GOOD_REQUEST, target_repository=url + ".git"),
        dict(GOOD_REQUEST, target_repository="oscarmackjr-twg/RiskMVP"),
    )
    for request in variants:
        assert retained.acceptance_problem(root, base, request) == "RETAINED_TARGET_MISMATCH"
    assert retained.repository_name_of(url) == "oscarmackjr-twg/RiskMVP"
    assert retained.repository_name_of("oscarmackjr-twg/RiskMVP") is None
    assert retained.repository_name_of(url + ".git") is None
    assert retained.repository_name_of(42) is None
    tampered, other = _fresh(tmp_path, "tampered")
    path = tampered / "retained_responses" / "RESP-0002.body"
    path.write_bytes(path.read_bytes() + b" ")
    assert retained.acceptance_problem(tampered, other, GOOD_REQUEST) == (
        "RETAINED_BODY_DIGEST_MISMATCH"
    )
    assert retained.acceptance_problem(tampered, other, 42) == "RETAINED_BODY_DIGEST_MISMATCH"
    assert retained.acceptance_problem(root, base, 42) == "RETAINED_TARGET_MISMATCH"


def test_package_binding_problem_reads_the_outer_record(tmp_path: Path) -> None:
    root, _base = _fresh(tmp_path)
    package = {"bindings": {"fixture_corpus_sha256": MATERIALISED_SHA256}}
    absent = {"retained_set_sha256": None, "fixture_corpus_sha256": BASE_DIGEST}
    assert retained.package_binding_problem(absent, package, None) == "RETAINED_OUTER_RECORD_ABSENT"
    ordinary = {"bindings": {"fixture_corpus_sha256": BASE_DIGEST}}
    assert retained.package_binding_problem(absent, ordinary, None) is None
    bound = {"retained_set_sha256": SET_SHA256, "fixture_corpus_sha256": BASE_DIGEST}
    assert retained.package_binding_problem(bound, package, root) is None
    assert retained.package_binding_problem(bound, package, None) == "RETAINED_SET_BINDING_DIFFERS"
    other = {"retained_set_sha256": "0" * 64, "fixture_corpus_sha256": BASE_DIGEST}
    assert retained.package_binding_problem(other, package, root) == "RETAINED_SET_BINDING_DIFFERS"
    assert retained.package_binding_problem(bound, ordinary, root) == "RETAINED_SET_BINDING_DIFFERS"
    (root / "extra.txt").write_bytes(b"x")
    assert retained.package_binding_problem(bound, package, root) == "RETAINED_SET_UNREADABLE"


# ---------------------------------------------------------------------------------------------
# Load-bearing: refused, then disarmed in memory, then restored
# ---------------------------------------------------------------------------------------------


def test_body_digest_matches_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_tampered_body(tmp_path)
    assert case() == "RETAINED_BODY_DIGEST_MISMATCH"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_body_digest_matches", lambda *_a, **_k: True)
        assert case() != "RETAINED_BODY_DIGEST_MISMATCH"
    finally:
        patch.undo()
    assert case() == "RETAINED_BODY_DIGEST_MISMATCH"


def test_decodes_as_utf8_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_not_utf8(tmp_path)
    assert case() == "RETAINED_CONTENT_NOT_UTF8"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_decodes_as_utf8", lambda *_a, **_k: True)
        assert case() == "RETAINED_BLOB_SHA_MISMATCH"
    finally:
        patch.undo()
    assert case() == "RETAINED_CONTENT_NOT_UTF8"


def test_blob_sha_matches_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_blob_sha(tmp_path)
    assert case() == "RETAINED_BLOB_SHA_MISMATCH"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_blob_sha_matches", lambda *_a, **_k: True)
        assert case() == "RETAINED_CONTENT_DIGEST_MISMATCH"
    finally:
        patch.undo()
    assert case() == "RETAINED_BLOB_SHA_MISMATCH"


def test_record_has_response_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_record_without_response(tmp_path)
    assert case() == "RETAINED_RECORD_WITHOUT_RESPONSE"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_record_has_response", lambda *_a, **_k: True)
        assert case() == "RETAINED_RESPONSE_UNBOUND"
    finally:
        patch.undo()
    assert case() == "RETAINED_RECORD_WITHOUT_RESPONSE"


def test_slot_is_derived_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_slot_not_workflow(tmp_path)
    assert case() == "RETAINED_SLOT_NOT_DERIVED"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_slot_is_derived", lambda *_a, **_k: True)
        assert case() is None
    finally:
        patch.undo()
    assert case() == "RETAINED_SLOT_NOT_DERIVED"


def test_content_digest_matches_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_changed_text(tmp_path)
    assert case() == "RETAINED_CONTENT_DIGEST_MISMATCH"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_content_digest_matches", lambda *_a, **_k: True)
        assert case() == "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
    finally:
        patch.undo()
    assert case() == "RETAINED_CONTENT_DIGEST_MISMATCH"


def test_target_matches_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_foreign_target(tmp_path)
    assert case() == "RETAINED_TARGET_MISMATCH"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_target_matches", lambda *_a, **_k: True)
        assert case() is None
    finally:
        patch.undo()
    assert case() == "RETAINED_TARGET_MISMATCH"


def test_layout_is_exact_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_extra_file(tmp_path)
    assert case() == "RETAINED_SET_UNREADABLE"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_layout_is_exact", lambda *_a, **_k: True)
        assert case() is None
    finally:
        patch.undo()
    assert case() == "RETAINED_SET_UNREADABLE"


def test_responses_are_contiguous_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_gap(tmp_path)
    assert case() == "RETAINED_RESPONSE_NOT_CONTIGUOUS"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_responses_are_contiguous", lambda *_a, **_k: True)
        assert case() == "RETAINED_SET_UNREADABLE"
    finally:
        patch.undo()
    assert case() == "RETAINED_RESPONSE_NOT_CONTIGUOUS"


def test_response_is_bound_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_unbound(tmp_path)
    assert case() == "RETAINED_RESPONSE_UNBOUND"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_response_is_bound", lambda *_a, **_k: True)
        assert case() is None
    finally:
        patch.undo()
    assert case() == "RETAINED_RESPONSE_UNBOUND"


def test_base_fixture_matches_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_other_base(tmp_path)
    assert case() == "RETAINED_BASE_FIXTURE_DIFFERS"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_base_fixture_matches", lambda *_a, **_k: True)
        assert case() == "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
    finally:
        patch.undo()
    assert case() == "RETAINED_BASE_FIXTURE_DIFFERS"


def test_materialised_bytes_match_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_unrelated_field(tmp_path)
    assert case() == "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_materialised_bytes_match", lambda *_a, **_k: True)
        assert case() is None
    finally:
        patch.undo()
    assert case() == "RETAINED_MATERIALISED_MANIFEST_DIFFERS"


def test_set_digest_matches_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_wrong_set_digest(tmp_path)
    assert case() == "RETAINED_SET_BINDING_DIFFERS"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_set_digest_matches", lambda *_a, **_k: True)
        assert case() is None
    finally:
        patch.undo()
    assert case() == "RETAINED_SET_BINDING_DIFFERS"


def test_package_binding_matches_is_load_bearing(tmp_path: Path) -> None:
    case = _plant_wrong_package_binding(tmp_path)
    assert case() == "RETAINED_SET_BINDING_DIFFERS"
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(retained, "_package_binding_matches", lambda *_a, **_k: True)
        assert case() is None
    finally:
        patch.undo()
    assert case() == "RETAINED_SET_BINDING_DIFFERS"
