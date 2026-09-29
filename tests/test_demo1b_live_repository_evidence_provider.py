"""TRANSPORT-01: 15 named tests for
`src/hayes_verify/demo1b_live_repository_evidence_provider.py` (30-04).

Every test in this file runs only under the installed netblock, over the byte-pinned synthetic
corpus and in-memory mutations of it -- never a live response.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_repository_evidence_provider.py
"""

from __future__ import annotations

import ast
import base64
import hashlib
import inspect
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1b_contracts
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_live_repository_evidence_provider as provider

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
THIS_TEST_FILE: Final[Path] = Path(__file__).resolve()

_POSITION_URLS: Final[dict[str, str]] = {
    "commit": transport.commit_url(commit_sha=double.COMMIT_SHA),
    "tree": transport.tree_url(tree_sha=double.TREE_SHA),
    "blob": transport.blob_url(blob_sha=double.README_BLOB_SHA),
}


def _rate_limited_403() -> transport.RawReply:
    return transport.RawReply(
        status=403, headers=(("X-RateLimit-Remaining", "0"),), body=b"{}", error=None
    )


def _rate_limited_429() -> transport.RawReply:
    return transport.RawReply(status=429, headers=(), body=b"{}", error=None)


def _result_with_override(url: str, reply: transport.RawReply) -> dict:
    fetch = double.RecordedFetch(overrides={url: reply})
    source = provider.LiveRepositoryEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )
    return source()


def _protocol_contract_keys(*, class_name: str) -> set[str]:
    """Reads (never edits) `demo1a_evidence_acquisition.py`'s own Protocol docstring and
    extracts the `Contract (read with .get(), copy nothing else):` key names."""
    source = (
        REPO_ROOT / "src" / "hayes_verify" / "demo1a_evidence_acquisition.py"
    ).read_text(encoding="utf-8")
    tree = ast.parse(source)
    doc = None
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.name == class_name:
            doc = ast.get_docstring(node)
    assert doc is not None, class_name
    lines = doc.splitlines()
    anchor = next(i for i, line in enumerate(lines) if line.strip().startswith("Contract (read"))
    keys: set[str] = set()
    for line in lines[anchor + 1 :]:
        stripped = line.strip()
        if not stripped:
            break
        head = stripped.split(":", 1)[0]
        if head.isidentifier():
            keys.add(head)
    return keys


# -------------------------------------------------------------------------------------------
# 1. Shape
# -------------------------------------------------------------------------------------------


def test_the_recorded_commit_tree_blob_walk_yields_the_fixture_shaped_envelope() -> None:
    fetch = double.RecordedFetch()
    source = provider.LiveRepositoryEvidenceSource(
        fetch=fetch,
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=("README.md", "docs/SECURITY.md"),
    )
    result = source()
    assert result == {
        "records": (
            {
                "evidence_record_id": "EV-0001",
                "evidence_source_class": "EMS_REPOSITORY_EVIDENCE",
                "source": (
                    f"live_github_api:oscarmackjr-twg/RiskMVP@{double.COMMIT_SHA}:README.md"
                ),
                "acquisition_method": "LIVE_GITHUB_COMMIT_TREE_BLOB_READ",
                "recorded_at_utc": double.FIXED_RETRIEVED_AT_UTC,
                "content_sha256": (
                    "6e7b74ad53182adc7a9f207247a2d4eeee40fc384a7413d2d1e02260037fc95a"
                ),
            },
        ),
        "missing_paths": ("docs/SECURITY.md",),
        "read_error": None,
        "commit_sha": double.COMMIT_SHA,
    }
    assert len(fetch.urls) == 3


def test_the_envelope_keys_are_exactly_the_repository_seam_protocol() -> None:
    fetch = double.RecordedFetch()
    source = provider.LiveRepositoryEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )
    result = source()
    pinned = {"records", "missing_paths", "read_error", "commit_sha"}
    assert set(result) == pinned
    assert _protocol_contract_keys(class_name="RepositoryEvidenceProvider") == pinned


def test_every_record_validates_against_the_frozen_live_evidence_record_def() -> None:
    fetch = double.RecordedFetch()
    source = provider.LiveRepositoryEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )
    result = source()
    record = result["records"][0]

    schemas = demo1b_contracts.load_contract_schemas()
    registry = demo1b_contracts.build_registry(schemas)
    package_schema_id = schemas[demo1b_contracts.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME]["$id"]
    # A $ref wrapper, absolute against the registry, so the def's own relative $refs into
    # demo1a_contract_defs.schema.json resolve against the right base (never a bare, base-less
    # sub-schema, which is unresolvable -- the $ref vacuity trap demo1b_contracts.py's own
    # docstring warns about).
    validator = Draft202012Validator(
        {"$ref": f"{package_schema_id}#/$defs/evidence_record"}, registry=registry
    )
    assert list(validator.iter_errors(record)) == []

    # Positive control: a fixture:-sourced copy is refused, so the pass above is not vacuous.
    bad = dict(record)
    bad["source"] = "fixture:" + bad["source"][len("live_github_api:") :]
    assert list(validator.iter_errors(bad)) != []


def test_the_walk_requests_commit_then_tree_then_blobs_and_never_a_ref() -> None:
    fetch = double.RecordedFetch()
    source = provider.LiveRepositoryEvidenceSource(
        fetch=fetch,
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=(".github/workflows/ci.yml", "README.md"),
    )
    source()
    assert fetch.urls == [
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
        transport.blob_url(blob_sha=double.CI_BLOB_SHA),
        transport.blob_url(blob_sha=double.README_BLOB_SHA),
    ]
    for url in fetch.urls:
        assert "/branches/" not in url
        assert "/refs/" not in url


def test_a_ref_name_or_short_sha_is_refused_at_construction() -> None:
    for bad_sha in ("main", "HEAD", double.COMMIT_SHA[:39], double.COMMIT_SHA.upper()):
        with pytest.raises(provider.LiveRepositoryEvidencePreconditionError):
            provider.LiveRepositoryEvidenceSource(
                fetch=double.RecordedFetch(), commit_sha=bad_sha, acquisition_paths=("README.md",)
            )
    bad_path_shapes: tuple[object, ...] = (
        None,
        ["README.md"],
        (),
        ("",),
        (123,),
        ("a", "a"),
        ("/etc/passwd",),
        ("a\\b",),
        ("a\x00b",),
        ("a/./b",),
        ("a/../b",),
        ("a//b",),
    )
    for bad_paths in bad_path_shapes:
        with pytest.raises(provider.LiveRepositoryEvidencePreconditionError):
            provider.LiveRepositoryEvidenceSource(
                fetch=double.RecordedFetch(),
                commit_sha=double.COMMIT_SHA,
                acquisition_paths=bad_paths,  # type: ignore[arg-type]
            )


# -------------------------------------------------------------------------------------------
# 2. Acquisition-incomplete classification (TRANSPORT-05)
# -------------------------------------------------------------------------------------------


def test_acquisition_incomplete_rate_limit_is_a_read_error_never_absence() -> None:
    for position, url in _POSITION_URLS.items():
        for reply, expected in (
            (_rate_limited_403(), "RateLimited: status=403, X-RateLimit-Remaining=0"),
            (_rate_limited_429(), "RateLimited: status=429"),
        ):
            result = _result_with_override(url, reply)
            assert result["records"] == (), (position, expected)
            assert result["missing_paths"] == (), (position, expected)
            assert result["read_error"] == expected, (position, expected)
            assert result["commit_sha"] == double.COMMIT_SHA


def test_acquisition_incomplete_forbidden_and_not_found_are_read_errors() -> None:
    forbidden = transport.RawReply(status=403, headers=(), body=b"{}", error=None)
    not_found = transport.RawReply(status=404, headers=(), body=b"{}", error=None)
    for url in _POSITION_URLS.values():
        for reply, expected in (
            (forbidden, "Forbidden: status=403"),
            (not_found, "NotFound: status=404"),
        ):
            result = _result_with_override(url, reply)
            assert result["read_error"] == expected
            assert result["records"] == ()
            assert result["missing_paths"] == ()

    unauthorized = transport.RawReply(status=401, headers=(), body=b"{}", error=None)
    result = _result_with_override(_POSITION_URLS["commit"], unauthorized)
    assert result["read_error"] == "Unauthorized: status=401"


def test_acquisition_incomplete_truncated_tree_is_a_read_error_never_missing_paths() -> None:
    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA):
            entry["body"]["truncated"] = True
            entry["body"]["tree"] = [t for t in entry["body"]["tree"] if t["path"] != "README.md"]
    fetch = double.RecordedFetch(corpus)
    source = provider.LiveRepositoryEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )
    result = source()
    assert result["read_error"] == "PaginationTruncated: tree truncated"
    assert result["missing_paths"] == ()
    assert result["records"] == ()


def test_acquisition_incomplete_tree_without_a_boolean_false_truncated_is_a_read_error() -> None:
    """CR-04 (Phase 30 review): only an explicit JSON `false` proves the listing complete. A tree
    body that omits `truncated`, or carries it as a string or `null`, is a read error -- never a
    trusted listing whose unlisted declared paths become `missing_paths`."""
    for label, mutate in (
        ("key absent", lambda body: body.pop("truncated")),
        ("string false", lambda body: body.__setitem__("truncated", "false")),
        ("null", lambda body: body.__setitem__("truncated", None)),
        ("zero", lambda body: body.__setitem__("truncated", 0)),
    ):
        corpus = double.deep_copy_corpus()
        for entry in corpus["responses"]:
            if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA):
                mutate(entry["body"])
                entry["body"]["tree"] = [
                    t for t in entry["body"]["tree"] if t["path"] != "README.md"
                ]
        fetch = double.RecordedFetch(corpus)
        result = provider.LiveRepositoryEvidenceSource(
            fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
        )()
        assert result["read_error"] == "PaginationTruncated: tree truncated", label
        assert result["missing_paths"] == (), label
        assert result["records"] == (), label
        assert fetch.urls == [
            transport.commit_url(commit_sha=double.COMMIT_SHA),
            transport.tree_url(tree_sha=double.TREE_SHA),
        ], label


def test_a_later_blob_failure_keeps_no_partial_records_and_no_missing_paths() -> None:
    """WR-06 (Phase 30 review): "no partial records" for the second and later blob. The first
    declared path (in sorted order) reads cleanly and a declared-but-absent path is noted
    before the failing blob, so a failure envelope that kept either would be visible here."""
    readme_url = transport.blob_url(blob_sha=double.README_BLOB_SHA)
    for reply, expected in (
        (_rate_limited_429(), "RateLimited: status=429"),
        (
            transport.RawReply(status=404, headers=(), body=b"{}", error=None),
            "NotFound: status=404",
        ),
    ):
        fetch = double.RecordedFetch(overrides={readme_url: reply})
        result = provider.LiveRepositoryEvidenceSource(
            fetch=fetch,
            commit_sha=double.COMMIT_SHA,
            acquisition_paths=(".github/workflows/ci.yml", "README.md", "MISSING.md"),
        )()
        assert result["read_error"] == expected
        assert result["records"] == ()
        assert result["missing_paths"] == ()
        assert fetch.urls[-2:] == [transport.blob_url(blob_sha=double.CI_BLOB_SHA), readme_url]


def test_acquisition_incomplete_sha_drift_is_a_target_ref_moved_read_error() -> None:
    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"] == transport.commit_url(commit_sha=double.COMMIT_SHA):
            entry["body"]["sha"] = "b" * 40
    result = provider.LiveRepositoryEvidenceSource(
        fetch=double.RecordedFetch(corpus),
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=("README.md",),
    )()
    assert result["read_error"] == "TARGET_REF_MOVED: commit sha drift"

    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA):
            entry["body"]["sha"] = "c" * 40
    result = provider.LiveRepositoryEvidenceSource(
        fetch=double.RecordedFetch(corpus),
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=("README.md",),
    )()
    assert result["read_error"] == "TARGET_REF_MOVED: tree sha drift"

    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"] == transport.blob_url(blob_sha=double.README_BLOB_SHA):
            entry["body"]["sha"] = "d" * 40
    result = provider.LiveRepositoryEvidenceSource(
        fetch=double.RecordedFetch(corpus),
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=("README.md",),
    )()
    assert result["read_error"] == "TARGET_REF_MOVED: blob sha drift"

    corpus = double.deep_copy_corpus()
    new_content = b"different content, still self-consistent, wrong sha\n"
    encoded = base64.b64encode(new_content).decode("ascii")
    wrapped = "".join(encoded[i : i + 60] + "\n" for i in range(0, len(encoded), 60))
    for entry in corpus["responses"]:
        if entry["url"] == transport.blob_url(blob_sha=double.README_BLOB_SHA):
            entry["body"]["content"] = wrapped
            entry["body"]["size"] = len(new_content)
    result = provider.LiveRepositoryEvidenceSource(
        fetch=double.RecordedFetch(corpus),
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=("README.md",),
    )()
    assert result["read_error"] == "TARGET_REF_MOVED: blob content does not hash to its sha"


def test_acquisition_incomplete_malformed_body_is_a_read_error() -> None:
    commit_url = _POSITION_URLS["commit"]
    non_json = transport.RawReply(status=200, headers=(), body=b"not json", error=None)
    assert _result_with_override(commit_url, non_json)["read_error"] == (
        "MalformedBody: not a JSON object"
    )

    json_array = transport.RawReply(status=200, headers=(), body=b"[]", error=None)
    assert _result_with_override(commit_url, json_array)["read_error"] == (
        "MalformedBody: not a JSON object"
    )

    blob_url = _POSITION_URLS["blob"]
    bad_encoding_body = {
        "sha": double.README_BLOB_SHA,
        "size": 10,
        "encoding": "utf-8",
        "content": "hello",
    }
    bad_encoding = transport.RawReply(
        status=200, headers=(), body=double.body_bytes(bad_encoding_body), error=None
    )
    assert _result_with_override(blob_url, bad_encoding)["read_error"] == (
        "MalformedBody: blob encoding"
    )

    content = b"hello world\n"
    encoded = base64.b64encode(content).decode("ascii")
    bad_size_body = {
        "sha": double.README_BLOB_SHA,
        "size": 99999,
        "encoding": "base64",
        "content": "".join(encoded[i : i + 60] + "\n" for i in range(0, len(encoded), 60)),
    }
    bad_size = transport.RawReply(
        status=200, headers=(), body=double.body_bytes(bad_size_body), error=None
    )
    assert _result_with_override(blob_url, bad_size)["read_error"] == "MalformedBody: blob size"


def test_each_failure_is_fetched_once_and_never_retried() -> None:
    for position, url in _POSITION_URLS.items():
        fetch = double.RecordedFetch(overrides={url: _rate_limited_403()})
        source = provider.LiveRepositoryEvidenceSource(
            fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
        )
        source()
        assert fetch.urls.count(url) == 1, position
        assert fetch.urls.index(url) == len(fetch.urls) - 1, position


def test_the_seam_never_raises_for_any_classified_failure() -> None:
    def refusing_fetch(url: str) -> transport.TransportResponse:
        raise transport.TransportRefusedError("TRANSPORT_PATH_REFUSED", detail="synthetic")

    result = provider.LiveRepositoryEvidenceSource(
        fetch=refusing_fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )()
    assert result["read_error"] == "TransportRefused: TRANSPORT_PATH_REFUSED"

    def erroring_fetch(url: str) -> transport.TransportResponse:
        raise RuntimeError("github_" + "pat_a_token_shaped_message_that_must_never_leak")

    result = provider.LiveRepositoryEvidenceSource(
        fetch=erroring_fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )()
    assert result["read_error"] == "ProviderFailure: RuntimeError"
    assert "github_pat" not in result["read_error"]


def test_the_digest_is_recomputed_from_the_bytes_read() -> None:
    corpus = double.deep_copy_corpus()
    new_content = b"synthetic content for the digest-recompute positive control\n"
    new_git_sha = hashlib.sha1(
        b"blob %d\x00" % len(new_content) + new_content, usedforsecurity=False
    ).hexdigest()
    encoded = base64.b64encode(new_content).decode("ascii")
    wrapped = "".join(encoded[i : i + 60] + "\n" for i in range(0, len(encoded), 60))
    corpus["responses"].append(
        {
            "url": transport.blob_url(blob_sha=new_git_sha),
            "status": 200,
            "headers": [],
            "body": {
                "sha": new_git_sha,
                "size": len(new_content),
                "encoding": "base64",
                "content": wrapped,
            },
        }
    )
    for entry in corpus["responses"]:
        if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA):
            for tree_entry in entry["body"]["tree"]:
                if tree_entry["path"] == "README.md":
                    tree_entry["sha"] = new_git_sha
                    tree_entry["size"] = len(new_content)

    fetch = double.RecordedFetch(corpus)
    source = provider.LiveRepositoryEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )
    result = source()
    record = result["records"][0]
    assert record["content_sha256"] == hashlib.sha256(new_content).hexdigest()
    assert record["content_sha256"] != new_git_sha


def test_the_seam_call_signature_is_zero_argument() -> None:
    source = provider.LiveRepositoryEvidenceSource(
        fetch=double.RecordedFetch(), commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )
    call_signature = inspect.signature(source.__call__)
    assert list(call_signature.parameters) == []
    init_signature = inspect.signature(provider.LiveRepositoryEvidenceSource.__init__)
    for name, param in init_signature.parameters.items():
        if name == "self":
            continue
        assert param.kind == inspect.Parameter.KEYWORD_ONLY, name


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    assert provider.CAPABILITY_CONTROL_GATES, "empty tuple is a failure"
    tree = ast.parse(THIS_TEST_FILE.read_text(encoding="utf-8"))
    top_level_defs = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for capability, test_name in provider.CAPABILITY_CONTROL_GATES:
        assert test_name in top_level_defs, test_name
        assert hasattr(provider, capability.split(".")[0]), capability
