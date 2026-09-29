"""TRANSPORT-02: named tests (14 at 30-04, plus the Phase 30 review-fix additions) for
`src/hayes_verify/demo1b_live_platform_evidence_provider.py` (30-04).

Every test in this file runs only under the installed netblock, over the byte-pinned synthetic
corpus and in-memory mutations of it -- never a live response.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_platform_evidence_provider.py
"""

from __future__ import annotations

import ast
import inspect
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
from jsonschema import Draft202012Validator

from hayes_verify import demo1b_contracts
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_live_platform_evidence_provider as provider

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
THIS_TEST_FILE: Final[Path] = Path(__file__).resolve()

_POSITION_URLS: Final[dict[str, str]] = {
    "repository": transport.repository_url(),
    "commit": transport.commit_url(commit_sha=double.COMMIT_SHA),
    "tree": transport.tree_url(tree_sha=double.TREE_SHA),
    "blob": transport.blob_url(blob_sha=double.CI_BLOB_SHA),
}


def _result_with_override(url: str, reply: transport.RawReply) -> dict:
    fetch = double.RecordedFetch(overrides={url: reply})
    return provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()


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


def test_the_recorded_responses_yield_the_ctrl_022_and_ctrl_042_records() -> None:
    fetch = double.RecordedFetch()
    source = provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)
    result = source()
    assert result == {
        "records": (
            {
                "evidence_record_id": "EV-1001",
                "evidence_source_class": "EMS_PLATFORM_EVIDENCE",
                "source": "live_github_api:oscarmackjr-twg/RiskMVP:repository_metadata",
                "acquisition_method": "LIVE_GITHUB_REPOSITORY_METADATA_READ",
                "recorded_at_utc": double.FIXED_RETRIEVED_AT_UTC,
                "content_sha256": (
                    "16f0725fc52fee7e740146ffff8a1e333924c8a368e76ef9d423d3c449511e97"
                ),
            },
            {
                "evidence_record_id": "EV-1002",
                "evidence_source_class": "EMS_PLATFORM_EVIDENCE",
                "source": (
                    f"live_github_api:oscarmackjr-twg/RiskMVP@{double.COMMIT_SHA}:"
                    ".github/workflows/ci.yml"
                ),
                "acquisition_method": "LIVE_GITHUB_WORKFLOW_BLOB_READ",
                "recorded_at_utc": double.FIXED_RETRIEVED_AT_UTC,
                "content_sha256": (
                    "e45d04b5d5e680dddee0f9d9910b4fe8ad6fd6b82182871ccbbf893d6a2cead5"
                ),
            },
        ),
        "read_error": None,
    }
    assert len(fetch.urls) == 4


def test_the_envelope_keys_are_exactly_the_platform_seam_protocol() -> None:
    fetch = double.RecordedFetch()
    result = provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()
    pinned = {"records", "read_error"}
    assert set(result) == pinned
    assert _protocol_contract_keys(class_name="PlatformEvidenceProvider") == pinned


def test_ctrl_022_reads_only_the_ruled_repository_metadata_endpoint() -> None:
    fetch = double.RecordedFetch()
    provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()
    repository_url = transport.repository_url()
    assert fetch.urls.count(repository_url) == 1
    for url in fetch.urls:
        assert any(pattern.fullmatch(url) for pattern in transport.RULED_URL_PATTERNS), url


def test_ctrl_042_reads_workflow_files_through_commit_tree_blob() -> None:
    fetch = double.RecordedFetch()
    provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()
    assert fetch.urls == [
        transport.repository_url(),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
        transport.blob_url(blob_sha=double.CI_BLOB_SHA),
    ]


def test_ctrl_042_evidence_source_class_is_platform_not_repository() -> None:
    fetch = double.RecordedFetch()
    result = provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()
    assert provider.PLATFORM_EVIDENCE_SOURCE_CLASS == "EMS_PLATFORM_EVIDENCE"
    for record in result["records"]:
        assert record["evidence_source_class"] == "EMS_PLATFORM_EVIDENCE"


def test_an_absent_security_and_analysis_block_is_disclosed_not_an_error() -> None:
    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"] == transport.repository_url():
            del entry["body"]["security_and_analysis"]
    fetch = double.RecordedFetch(corpus)
    result = provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()
    assert result["read_error"] is None
    assert result["records"][0]["evidence_record_id"] == "EV-1001"


def test_only_workflow_yaml_files_directly_under_the_workflows_directory_are_read() -> None:
    corpus = double.deep_copy_corpus()
    def _entry(path: str, kind: str) -> dict:
        mode = "100644" if kind == "blob" else "040000"
        entry = {"path": path, "mode": mode, "type": kind, "sha": "e" * 40}
        if kind == "blob":
            entry["size"] = 0
        return entry

    extra_entries = (
        _entry(".github/workflows/sub/x.yml", "blob"),
        _entry(".github/workflows/README.md", "blob"),
        _entry(".github/ci.yml", "blob"),
        _entry("workflows/x.yml", "blob"),
        _entry(".github/workflows/y.yml", "tree"),
    )
    for entry in corpus["responses"]:
        if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA):
            entry["body"]["tree"].extend(extra_entries)
    fetch = double.RecordedFetch(corpus)
    result = provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()
    assert result["read_error"] is None
    fetched_blob_shas = {url.rsplit("/", 1)[-1] for url in fetch.urls if "/git/blobs/" in url}
    assert fetched_blob_shas == {double.CI_BLOB_SHA}


def test_every_record_validates_against_the_frozen_live_evidence_record_def() -> None:
    fetch = double.RecordedFetch()
    result = provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()

    schemas = demo1b_contracts.load_contract_schemas()
    registry = demo1b_contracts.build_registry(schemas)
    package_schema_id = schemas[demo1b_contracts.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME]["$id"]
    validator = Draft202012Validator(
        {"$ref": f"{package_schema_id}#/$defs/evidence_record"}, registry=registry
    )
    for record in result["records"]:
        assert list(validator.iter_errors(record)) == [], record

    # Positive control: a fixture:-sourced copy is refused, so the passes above are not vacuous.
    bad = dict(result["records"][0])
    bad["source"] = "fixture:" + bad["source"][len("live_github_api:") :]
    assert list(validator.iter_errors(bad)) != []


# -------------------------------------------------------------------------------------------
# 2. Acquisition-incomplete classification (TRANSPORT-05)
# -------------------------------------------------------------------------------------------


def test_acquisition_incomplete_rate_limit_forbidden_and_not_found_are_read_errors() -> None:
    cases = (
        (
            transport.RawReply(
                status=403, headers=(("X-RateLimit-Remaining", "0"),), body=b"{}", error=None
            ),
            "RateLimited: status=403, X-RateLimit-Remaining=0",
        ),
        (
            transport.RawReply(status=429, headers=(), body=b"{}", error=None),
            "RateLimited: status=429",
        ),
        (
            transport.RawReply(status=403, headers=(), body=b"{}", error=None),
            "Forbidden: status=403",
        ),
        (
            transport.RawReply(status=404, headers=(), body=b"{}", error=None),
            "NotFound: status=404",
        ),
    )
    for position, url in _POSITION_URLS.items():
        for reply, expected in cases:
            result = _result_with_override(url, reply)
            assert result["records"] == (), (position, expected)
            assert result["read_error"] == expected, (position, expected)


def test_acquisition_incomplete_truncated_tree_and_sha_drift_are_read_errors() -> None:
    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA):
            entry["body"]["truncated"] = True
    result = provider.LivePlatformEvidenceSource(
        fetch=double.RecordedFetch(corpus), commit_sha=double.COMMIT_SHA
    )()
    assert result["read_error"] == "PaginationTruncated: tree truncated"
    assert result["records"] == ()

    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"] == transport.commit_url(commit_sha=double.COMMIT_SHA):
            entry["body"]["sha"] = "b" * 40
    result = provider.LivePlatformEvidenceSource(
        fetch=double.RecordedFetch(corpus), commit_sha=double.COMMIT_SHA
    )()
    assert result["read_error"] == "TARGET_REF_MOVED: commit sha drift"
    assert result["records"] == ()


def test_each_failure_is_fetched_once_and_never_retried() -> None:
    reply = transport.RawReply(
        status=403, headers=(("X-RateLimit-Remaining", "0"),), body=b"{}", error=None
    )
    for position, url in _POSITION_URLS.items():
        fetch = double.RecordedFetch(overrides={url: reply})
        provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=double.COMMIT_SHA)()
        assert fetch.urls.count(url) == 1, position
        assert fetch.urls.index(url) == len(fetch.urls) - 1, position


def test_the_seam_never_raises_for_any_classified_failure() -> None:
    def refusing_fetch(url: str) -> transport.TransportResponse:
        raise transport.TransportRefusedError("TRANSPORT_PATH_REFUSED", detail="synthetic")

    result = provider.LivePlatformEvidenceSource(
        fetch=refusing_fetch, commit_sha=double.COMMIT_SHA
    )()
    assert result["read_error"] == "TransportRefused: TRANSPORT_PATH_REFUSED"

    def erroring_fetch(url: str) -> transport.TransportResponse:
        raise RuntimeError("github_" + "pat_a_token_shaped_message_that_must_never_leak")

    result = provider.LivePlatformEvidenceSource(
        fetch=erroring_fetch, commit_sha=double.COMMIT_SHA
    )()
    assert result["read_error"] == "ProviderFailure: RuntimeError"
    assert "github_pat" not in result["read_error"]


def test_the_seam_call_signature_is_zero_argument() -> None:
    source = provider.LivePlatformEvidenceSource(
        fetch=double.RecordedFetch(), commit_sha=double.COMMIT_SHA
    )
    call_signature = inspect.signature(source.__call__)
    assert list(call_signature.parameters) == []
    init_signature = inspect.signature(provider.LivePlatformEvidenceSource.__init__)
    for name, param in init_signature.parameters.items():
        if name == "self":
            continue
        assert param.kind == inspect.Parameter.KEYWORD_ONLY, name


def test_a_ref_name_or_short_sha_is_refused_at_construction() -> None:
    """CR-03 (Phase 30 review): the never-a-ref precondition, before any fetch -- a ref name, a
    39-character sha, an upper-case sha and a non-hex 40-character string are each refused at
    construction, and the refusal happens before the repository-metadata GET could be issued."""
    for bad_sha in (
        "main",
        "HEAD",
        double.COMMIT_SHA[:39],
        double.COMMIT_SHA + "0",
        double.COMMIT_SHA.upper(),
        "g" * 40,
        None,
    ):
        fetch = double.RecordedFetch()
        try:
            provider.LivePlatformEvidenceSource(
                fetch=fetch, commit_sha=bad_sha  # type: ignore[arg-type]
            )
        except provider.LivePlatformEvidencePreconditionError:
            pass
        else:
            raise AssertionError(f"constructed with a non-sha commit_sha: {bad_sha!r}")
        assert fetch.urls == [], bad_sha


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    assert provider.CAPABILITY_CONTROL_GATES, "empty tuple is a failure"
    tree = ast.parse(THIS_TEST_FILE.read_text(encoding="utf-8"))
    top_level_defs = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for capability, test_name in provider.CAPABILITY_CONTROL_GATES:
        assert test_name in top_level_defs, test_name
        assert hasattr(provider, capability.split(".")[0]), capability
