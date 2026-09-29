"""TRANSPORT-06 and the retention half of TRANSPORT-04: 13 named tests for
`src/hayes_verify/demo1b_retained_response_writer.py` (30-05).

Every test in this file writes only under pytest's `tmp_path` (P30-H10), and drives the writer
over the byte-pinned synthetic corpus (`tests/demo1b_recorded_github.py`) or a frozen live
assessment-package fixture -- never a live response, never anything under `evidence/`.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_retained_response_writer.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest

from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_retained_response_writer as writer

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
THIS_TEST_FILE: Final[Path] = Path(__file__).resolve()
LIVE_PACKAGE_FIXTURE: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1b" / "contracts" / "live_assessment_package.valid.json"
)


def _load_live_package_fixture() -> dict:
    return json.loads(LIVE_PACKAGE_FIXTURE.read_text(encoding="utf-8"))


# -------------------------------------------------------------------------------------------
# 1. Retention shape (TRANSPORT-06)
# -------------------------------------------------------------------------------------------


def test_every_response_is_retained_with_its_provenance(tmp_path: Path) -> None:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)
    url = transport.repository_url()
    response = retaining(url)

    artifact_id = retaining.artifact_ids[0]
    retained_dir = tmp_path / writer.RETAINED_RESPONSES_DIRNAME
    record = json.loads((retained_dir / f"{artifact_id}.json").read_text(encoding="utf-8"))
    body_on_disk = (retained_dir / f"{artifact_id}.body").read_bytes()

    assert set(record) == set(writer.PROVENANCE_FIELDS)
    assert body_on_disk == response.body
    assert record["body_sha256"] == hashlib.sha256(response.body).hexdigest()
    assert record["body_byte_count"] == len(response.body)
    assert record["body_file"] == f"{artifact_id}.body"
    assert record["url"] == url == response.url
    assert record["status"] == response.status
    assert record["method"] == "GET"
    assert record["error"] == response.error
    assert record["retrieved_at_utc"] == response.retrieved_at_utc
    assert [tuple(pair) for pair in record["headers"]] == list(response.headers)


def test_the_retaining_fetch_retains_once_per_call_in_order(tmp_path: Path) -> None:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)
    urls = [
        transport.repository_url(),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
        transport.blob_url(blob_sha=double.README_BLOB_SHA),
        transport.blob_url(blob_sha=double.CI_BLOB_SHA),
    ]
    for url in urls:
        retaining(url)

    assert retaining.artifact_ids == [
        "RESP-0001",
        "RESP-0002",
        "RESP-0003",
        "RESP-0004",
        "RESP-0005",
    ]
    assert fetch.urls == urls

    retained_dir = tmp_path / writer.RETAINED_RESPONSES_DIRNAME
    recorded_urls = [
        json.loads((retained_dir / f"{artifact_id}.json").read_text(encoding="utf-8"))["url"]
        for artifact_id in retaining.artifact_ids
    ]
    assert recorded_urls == urls


def test_the_provenance_record_never_carries_the_request_or_a_token(tmp_path: Path) -> None:
    for index, token in enumerate(
        (double.SYNTHETIC_FINE_GRAINED_TOKEN, double.SYNTHETIC_CLASSIC_TOKEN)
    ):
        root = tmp_path / f"root-{index}"
        overrides = {
            transport.commit_url(commit_sha=double.COMMIT_SHA): transport.RawReply(
                status=401, headers=(), body=b"{}", error=None
            ),
            transport.tree_url(tree_sha=double.TREE_SHA): transport.RawReply(
                status=403, headers=(("X-RateLimit-Remaining", "0"),), body=b"{}", error=None
            ),
            transport.blob_url(blob_sha=double.README_BLOB_SHA): transport.RawReply(
                status=404, headers=(), body=b"{}", error=None
            ),
        }
        opener = double.RecordedOpener(overrides=overrides)
        fetch = transport.make_fetch(
            token_provider=lambda captured=token: captured, clock=double.fixed_clock, opener=opener
        )
        retaining = writer.RetainingFetch(fetch, root=root)
        for url in (
            transport.repository_url(),
            transport.commit_url(commit_sha=double.COMMIT_SHA),
            transport.tree_url(tree_sha=double.TREE_SHA),
            transport.blob_url(blob_sha=double.README_BLOB_SHA),
        ):
            retaining(url)

        for path in root.rglob("*"):
            if path.is_file():
                data = path.read_bytes()
                assert token.encode("ascii") not in data, path
                assert b"Bearer" not in data, path
                assert b"Authorization" not in data, path

        # Positive control: the opener actually saw the token injected, so the sweep above is
        # not vacuous.
        assert any(auth == f"Bearer {token}" for _method, _url, auth in opener.requests)


# -------------------------------------------------------------------------------------------
# 2. Confinement (P30-H14 (e))
# -------------------------------------------------------------------------------------------


def test_a_path_outside_the_root_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    outside = tmp_path.parent / "writer-outside-sibling"

    def fake_joined(root: Path, segments: tuple[str, ...]) -> Path:
        return outside / "x.json"

    monkeypatch.setattr(writer, "_joined_target", fake_joined)
    with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
        writer._confined_target(tmp_path, ("x.json",))
    assert excinfo.value.code == "PATH_OUTSIDE_ROOT"
    assert not outside.exists()


def test_a_malformed_segment_is_refused_before_any_filesystem_call(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls: list[Path] = []
    original_mkdir = Path.mkdir

    def recording_mkdir(self: Path, *args: object, **kwargs: object) -> None:
        calls.append(self)
        return original_mkdir(self, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(Path, "mkdir", recording_mkdir)
    for bad in ("", ".", "..", "/x", "C:x", "a/b", "a\\b", "a\x00"):
        with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
            writer._confined_target(tmp_path, (bad,))
        assert excinfo.value.code == "PATH_SEGMENT_MALFORMED"
    assert calls == []


def test_a_linked_component_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    original_is_symlink = Path.is_symlink

    def fake_is_symlink(self: Path) -> bool:
        if self.name == "retained_responses":
            return True
        return original_is_symlink(self)

    monkeypatch.setattr(Path, "is_symlink", fake_is_symlink)
    with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
        writer._confined_target(tmp_path, ("retained_responses", "RESP-0001.json"))
    assert excinfo.value.code == "PATH_IS_LINK"
    assert not (tmp_path / "retained_responses").exists()


def test_an_existing_artifact_is_never_overwritten(tmp_path: Path) -> None:
    target = tmp_path / "retained_responses" / "RESP-0001.body"
    target.parent.mkdir(parents=True)
    target.write_bytes(b"original bytes")
    with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
        writer._write_new_file(target, b"new bytes that must never land")
    assert excinfo.value.code == "ARTIFACT_ALREADY_EXISTS"
    assert target.read_bytes() == b"original bytes"


def test_a_retention_failure_is_raised_never_silent(tmp_path: Path) -> None:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)
    existing = tmp_path / writer.RETAINED_RESPONSES_DIRNAME / "RESP-0001.body"
    existing.parent.mkdir(parents=True)
    existing.write_bytes(b"pre-existing artifact")

    with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
        retaining(transport.repository_url())
    assert excinfo.value.code == "ARTIFACT_ALREADY_EXISTS"
    assert retaining.artifact_ids == []


def test_the_confinement_uses_parents_membership_never_a_string_prefix(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    sibling = Path(str(tmp_path) + "-evil")
    assert str(sibling).startswith(str(tmp_path))

    def fake_joined(root: Path, segments: tuple[str, ...]) -> Path:
        return sibling / "x.json"

    monkeypatch.setattr(writer, "_joined_target", fake_joined)
    with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
        writer._confined_target(tmp_path, ("x.json",))
    assert excinfo.value.code == "PATH_OUTSIDE_ROOT"
    assert not sibling.exists()


# -------------------------------------------------------------------------------------------
# 3. The live package (Q8, write-side half)
# -------------------------------------------------------------------------------------------


def test_write_live_package_refuses_an_invalid_package(tmp_path: Path) -> None:
    base = _load_live_package_fixture()

    bad_kind = copy.deepcopy(base)
    bad_kind["package_kind"] = "NOT_THE_RIGHT_KIND"
    with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
        writer.write_live_package(bad_kind, root=tmp_path)
    assert excinfo.value.code == "LIVE_PACKAGE_INVALID"
    assert not (tmp_path / writer.LIVE_PACKAGE_FILENAME).exists()

    bad_counts = copy.deepcopy(base)
    bad_counts["per_state_counts"]["PASS"] += 1
    with pytest.raises(writer.RetainedWriteRefusedError) as excinfo:
        writer.write_live_package(bad_counts, root=tmp_path)
    assert excinfo.value.code == "LIVE_PACKAGE_INVALID"
    assert not (tmp_path / writer.LIVE_PACKAGE_FILENAME).exists()


def test_write_live_package_writes_canonical_bytes(tmp_path: Path) -> None:
    package = _load_live_package_fixture()
    result = writer.write_live_package(package, root=tmp_path)

    target = tmp_path / writer.LIVE_PACKAGE_FILENAME
    data = target.read_bytes()
    expected = (json.dumps(package, indent=2, sort_keys=True) + "\n").encode("utf-8")
    assert data == expected
    assert b"\r" not in data
    assert result == {
        "relative_path": "package.json",
        "package_sha256": hashlib.sha256(expected).hexdigest(),
        "byte_count": len(expected),
    }


# -------------------------------------------------------------------------------------------
# 4. Pins and gates
# -------------------------------------------------------------------------------------------


def test_the_write_refusal_codes_are_the_pinned_tuple() -> None:
    assert writer.WRITE_REFUSAL_CODES == (
        "PATH_SEGMENT_MALFORMED",
        "PATH_OUTSIDE_ROOT",
        "PATH_IS_LINK",
        "ARTIFACT_ALREADY_EXISTS",
        "LIVE_PACKAGE_INVALID",
    )


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    assert writer.CAPABILITY_CONTROL_GATES, "empty tuple is a failure"
    tree = ast.parse(THIS_TEST_FILE.read_text(encoding="utf-8"))
    top_level_defs = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for capability, test_name in writer.CAPABILITY_CONTROL_GATES:
        assert test_name in top_level_defs, test_name
        assert hasattr(writer, capability.split(".")[0]), capability
